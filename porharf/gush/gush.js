'use strict';
// گوش شهر: تشخیص گفتار انگلیسی روی خود گوشی، بدون سرور. مدل: zipformer 3.3M از k2-fsa.
// پیام‌ها: load → ready؛ start، pcm (۱۶ کیلوهرتز)، end با جمله‌های مورد انتظار → heard
const SR=16000,WIN=400,HOP=160,FFT=512,MEL=80,CH=45,SH=32,EPS=1.1920929e-7;
const STATES=[...[[0,64,128,48,15],[1,32,128,48,15],[2,16,128,48,7],[3,8,256,96,7],[4,16,128,48,7],[5,32,128,48,15]].flatMap(([i,l,k,v,c])=>[['cached_key_'+i,[l,1,k]],['cached_nonlin_attn_'+i,[1,1,l,96]],['cached_val1_'+i,[l,1,v]],['cached_val2_'+i,[l,1,v]],['cached_conv1_'+i,[1,128,c]],['cached_conv2_'+i,[1,128,c]]]),['embed_states',[1,128,3,19]]];
let enc,dec,joi,PIECE,IDS,Q=Promise.resolve(),S=null;

// ---- ویژگی‌های صدا (همان fbank که مدل با آن آموزش دیده)
const win=Float32Array.from({length:WIN},(_,i)=>Math.pow(.5-.5*Math.cos(2*Math.PI*i/(WIN-1)),.85));
const mel=f=>1127*Math.log(1+f/700),BANK=(()=>{const lo=mel(20),d=(mel(SR/2-400)-lo)/(MEL+1),B=[];for(let b=0;b<MEL;b++){const l=lo+b*d,c=l+d,r=c+d,w=[];let f=-1;for(let i=0;i<FFT/2;i++){const m=mel(i*SR/FFT);if(m>l&&m<r){if(f<0)f=i;w.push(m<=c?(m-l)/(c-l):(r-m)/(r-c))}}B.push([f,Float32Array.from(w)])}return B})();
const rev=new Uint16Array(FFT),cs=new Float32Array(FFT/2),sn=new Float32Array(FFT/2);for(let i=0;i<FFT;i++){let r=0;for(let b=0;b<9;b++)if(i>>b&1)r|=256>>b;rev[i]=r}for(let i=0;i<FFT/2;i++){cs[i]=Math.cos(2*Math.PI*i/FFT);sn[i]=-Math.sin(2*Math.PI*i/FFT)}
const re=new Float32Array(FFT),im=new Float32Array(FFT),fr=new Float32Array(FFT);
function fbank(x,at,out,o){ // یک قاب از x که از at شروع می‌شود
  let m=0;for(let i=0;i<WIN;i++)m+=fr[i]=at+i<0?0:x[at+i]||0;m/=WIN;for(let i=0;i<WIN;i++)fr[i]-=m;
  for(let i=WIN-1;i>0;i--)fr[i]-=.97*fr[i-1];fr[0]-=.97*fr[0];for(let i=0;i<WIN;i++)fr[i]*=win[i];for(let i=WIN;i<FFT;i++)fr[i]=0;
  for(let i=0;i<FFT;i++){re[rev[i]]=fr[i];im[i]=0}
  for(let n=2;n<=FFT;n<<=1){const h=n>>1,s=FFT/n;for(let i=0;i<FFT;i+=n)for(let j=0,k=0;j<h;j++,k+=s){const a=i+j,b=a+h,tr=re[b]*cs[k]-im[b]*sn[k],ti=re[b]*sn[k]+im[b]*cs[k];re[b]=re[a]-tr;im[b]=im[a]-ti;re[a]+=tr;im[a]+=ti}}
  for(let b=0;b<MEL;b++){const[f,w]=BANK[b];let e=0;for(let i=0;i<w.length;i++){const k=f+i;e+=w[i]*(re[k]*re[k]+im[k]*im[k])}out[o+b]=Math.log(Math.max(e,EPS))}
}

// ---- جمله → تکه‌های مدل (sentencepiece unigram)
const N1=['OH','ONE','TWO','THREE','FOUR','FIVE','SIX','SEVEN','EIGHT','NINE','TEN','ELEVEN','TWELVE','THIRTEEN','FOURTEEN','FIFTEEN','SIXTEEN','SEVENTEEN','EIGHTEEN','NINETEEN'],N10=['','','TWENTY','THIRTY','FORTY','FIFTY','SIXTY','SEVENTY','EIGHTY','NINETY'],n2=n=>n<20?N1[n]:N10[n/10|0]+(n%10?' '+N1[n%10]:'');
const year=(_,a,b,s)=>{const x=n2(+a)+' '+(+b?(+b<10?'OH ':'')+n2(+b):'HUNDRED');return s?x.replace(/Y$/,'IES'):x}; // سال‌ها همان‌طور که گفته می‌شوند: 1602 یعنی sixteen oh two
const norm=t=>t.toUpperCase().replace(/\b(\d\d)(\d\d)(S?)\b/g,year).replace(/[’`]/g,"'").replace(/[^A-Z']+/g,' ').trim();
function ids(t){const s='▁'+norm(t).replace(/ /g,'▁'),n=s.length,B=new Float64Array(n+1).fill(-1e9),P=new Int32Array(n+1),K=new Int32Array(n+1);B[0]=0;
  for(let i=0;i<n;i++)if(B[i]>-1e8)for(let l=1;l<=16&&i+l<=n;l++){const k=IDS.get(s.substr(i,l));if(k!==undefined&&B[i]+PIECE[k][1]>B[i+l]){B[i+l]=B[i]+PIECE[k][1];P[i+l]=i;K[i+l]=k}}
  const o=[];for(let i=n;i>0;i=P[i])o.unshift(K[i]);return o}

// ---- شنیدن: صدا تکه‌تکه می‌رسد و همان موقع حساب می‌شود تا جواب معطلی نداشته باشد
const T=(d,s)=>new ort.Tensor('float32',d,s);
function begin(){const st={};for(const[n,s]of STATES)st[n]=T(new Float32Array(s.reduce((a,b)=>a*b)),s);st.processed_lens=new ort.Tensor('int64',new BigInt64Array(1),[1]);return{st,x:new Float32Array(SR*4),n:1600,f:0,F:new Float32Array(MEL*400),p:0,E:[],peak:0}}
function grow(a,n){if(a.length>=n)return a;const b=new Float32Array(Math.max(n,a.length*2));b.set(a);return b}
async function feed(s,pcm){
  s.x=grow(s.x,s.n+pcm.length);s.x.set(pcm,s.n);s.n+=pcm.length;
  while(HOP*s.f-120+WIN<=s.n){s.F=grow(s.F,(s.f+1)*MEL);fbank(s.x,HOP*s.f-120,s.F,s.f*MEL);s.f++}
  while(s.p+CH<=s.f){const r=await enc.run({x:T(s.F.slice(s.p*MEL,(s.p+CH)*MEL),[1,CH,MEL]),...s.st}),d=r.encoder_out.data,k=d.length/320;for(let i=0;i<k;i++)s.E.push(d.slice(i*320,(i+1)*320));for(const n in s.st)s.st[n]=r['new_'+n];s.p+=SH}
}
const DC=new Map;
async function ctx(list){ // خروجی decoder برای دو تکه‌ی آخر؛ کم و تکراری است، پس نگه می‌داریم
  const need=[...new Set(list)].filter(k=>!DC.has(k));if(need.length){const y=new BigInt64Array(need.length*2);need.forEach((k,i)=>{y[2*i]=BigInt(Math.floor(k/500));y[2*i+1]=BigInt(k%500)});const d=(await dec.run({y:new ort.Tensor('int64',y,[need.length,2])})).decoder_out.data;need.forEach((k,i)=>DC.set(k,d.slice(i*320,(i+1)*320)))}
  return list.map(k=>DC.get(k))}
const lse=(a,o,n)=>{let m=-1e9;for(let i=0;i<n;i++)if(a[o+i]>m)m=a[o+i];let s=0;for(let i=0;i<n;i++)s+=Math.exp(a[o+i]-m);return m+Math.log(s)};
const add=(a,b)=>a<b?b+Math.log1p(Math.exp(a-b)):a>-1e8?a+Math.log1p(Math.exp(b-a)):a;
async function score(E,y){ // احتمال اینکه دقیقاً همین گفته شده باشد، روی همه‌ی هم‌ترازی‌ها
  const U=y.length,k=[0,0,...y],D=await ctx(Array.from({length:U+1},(_,u)=>k[u]*500+k[u+1])),N=E.length,R=U+1,a=new Float64Array(R).fill(-1e9);a[0]=0;
  const step=Math.max(1,Math.floor(900/R));
  for(let t0=0;t0<N;t0+=step){const m=Math.min(step,N-t0),e=new Float32Array(m*R*320),d=new Float32Array(m*R*320);for(let t=0;t<m;t++)for(let u=0;u<R;u++){e.set(E[t0+t],(t*R+u)*320);d.set(D[u],(t*R+u)*320)}
    const L=(await joi.run({encoder_out:T(e,[m*R,320]),decoder_out:T(d,[m*R,320])})).logit.data;
    for(let t=0;t<m;t++)for(let u=0;u<R;u++){const o=(t*R+u)*500,z=lse(L,o,500);if(u<U)a[u+1]=add(a[u+1],a[u]+L[o+y[u]]-z);a[u]+=L[o]-z}}
  return a[U]}
async function greedy(E){const h=[0,0];let lp=0,[d]=await ctx([0]);
  for(const e of E)for(let j=0;;j++){const L=(await joi.run({encoder_out:T(e,[1,320]),decoder_out:T(d,[1,320])})).logit.data,z=lse(L,0,500);let b=0;for(let i=1;i<500;i++)if(L[i]>L[b])b=i;if(j>1)b=0;lp+=L[b]-z;if(!b)break;h.push(b);[d]=await ctx([h[h.length-2]*500+b])}
  return{text:h.slice(2).map(i=>PIECE[i][0]).join('').replace(/▁/g,' ').trim(),lp}}
function speech(s){ // از کجا تا کجا حرف زده شده (به قاب‌های encoder)
  const e=[];for(let i=8;i<s.f;i++){let m=0;for(let b=6;b<60;b++)m+=s.F[i*MEL+b];e.push(m/54)}const q=[...e].sort((a,b)=>a-b),hi=q[Math.floor(q.length*.97)],lo=Math.max(q[Math.floor(q.length*.12)],-13),th=lo+(hi-lo)*.35;let a=e.findIndex(v=>v>th),b=e.length-1;while(b>a&&e[b]<th)b--;
  return{a:Math.max(0,Math.floor((a+8)/4)-8),b:Math.min(s.E.length,Math.ceil((b+8)/4)+12),dur:(b-a)/100,loud:hi-lo}}

const get=async(u,on)=>{ // با حافظه‌ی خود مرورگر، تا دفعه‌ی بعد دوباره دانلود نشود
  let c;try{c=await caches.open('porharf-gush-1');const h=await c.match(u);if(h){const b=await h.arrayBuffer();on(b.byteLength);return b}}catch{}
  const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);let b;
  if(r.body?.getReader){const rd=r.body.getReader(),P=[];let n=0;for(;;){const{done,value}=await rd.read();if(done)break;P.push(value);n+=value.length;on(value.length)}b=new Uint8Array(n);let o=0;for(const p of P){b.set(p,o);o+=p.length}b=b.buffer}else{b=await r.arrayBuffer();on(b.byteLength)}
  try{await c?.put(u,new Response(b))}catch{}return b};
async function load(base){
  const F={'ort-wasm-simd.wasm':10551547,'encoder.onnx':4807159,'decoder.onnx':277985,'joiner.onnx':163380,'pieces.json':9000},tot=Object.values(F).reduce((a,b)=>a+b);let got=0,last=0;const on=n=>{got+=n;const p=Math.min(1,got/tot);if(p-last>.02){last=p;postMessage({t:'load',p})}};
  importScripts(base+'ort.wasm-core.min.js');const B=await Promise.all(Object.keys(F).map(f=>get(base+f,on)));
  ort.env.wasm.numThreads=1;ort.env.wasm.simd=true;ort.env.logLevel='error';ort.env.wasm.wasmPaths={'ort-wasm-simd.wasm':URL.createObjectURL(new Blob([B[0]],{type:'application/wasm'}))};
  const o={executionProviders:['wasm'],graphOptimizationLevel:'all'};enc=await ort.InferenceSession.create(B[1],o);dec=await ort.InferenceSession.create(B[2],o);joi=await ort.InferenceSession.create(B[3],o);
  PIECE=JSON.parse(new TextDecoder().decode(B[4]));IDS=new Map(PIECE.map((p,i)=>[p[0],i]));for(const k of['<blk>','<sos/eos>','<unk>'])IDS.delete(k);
  const s=begin();await feed(s,new Float32Array(SR/2)); // گرم کردن
}
async function end(m){
  const s=S;S=null;if(!s)return{t:'heard',id:m.id,none:1};const t0=performance.now();await feed(s,new Float32Array(SR*.6));const v=speech(s),E=s.E.slice(v.a,v.b);
  if(v.dur<.12||v.loud<1.6||E.length<3)return{t:'heard',id:m.id,none:1,dur:v.dur,loud:v.loud};
  const g=await greedy(E),r={t:'heard',id:m.id,text:g.text,lp:g.lp,dur:v.dur,loud:v.loud,s:[],n:[]};
  for(const w of m.want||[]){const y=ids(w);r.s.push(await score(E,y));r.n.push(y.length)}
  if(m.vs){r.vs=[];for(const w of m.vs)r.vs.push(await score(E,ids(w)))}
  r.ms=Math.round(performance.now()-t0);return r}
onmessage=e=>{const m=e.data;Q=Q.then(async()=>{
  if(m.t==='load'){await load(m.base);postMessage({t:'ready'})}
  else if(m.t==='start')S=begin();else if(m.t==='pcm'){if(S)await feed(S,m.d)}else if(m.t==='drop')S=null
  else if(m.t==='end')postMessage(await end(m));else if(m.t==='ids')postMessage({t:'ids',v:m.w.map(ids)})
}).catch(err=>postMessage({t:'fail',m:String(err&&err.message||err),at:m.t,id:m.id}))};
