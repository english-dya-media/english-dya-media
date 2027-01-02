/* =====================================================================
   سه دور برای هر جا. دورِ یک در bazi.js است (دالی، کو؟، قایم‌موشک)؛ دورهای دو و سه از این بازی‌های کوچک ساخته می‌شوند:
   bubble  حباب و بادکنک: چیزی که موشی می‌گوید را بترکان          shadow  سایه‌ها: از روی شکل بشناس
   count   با هم می‌شمریم                                          size    بزرگ یا کوچولو؟
   pairs   دو تای مثلِ هم را پیدا کن                                tidy    اسباب‌ها را بگذار توی جعبه
   missing چشم‌ها بسته… کی نیست؟                                    jabe    توی جعبه‌ی جادویی چیه؟
   read    کلمه را بخوان و پیدایش کن                                spell   حرف‌ها را به ترتیب بچین
   wash و wake برای بدنِ موشی: شستنِ رنگ‌ها، بیدار کردنِ موشی
   ترتیب: هر جا که تازه یاد گرفته می‌شود چند قدم بعد دوباره برمی‌گردد (مرورِ فاصله‌دار)
   ===================================================================== */
const DOR = 3, SEQ = (() => { const A = [], N = JAHA.length; for (let i = 0; i < N + 9; i++) { if (i < N) A.push([i, 0]); if (i >= 3 && i - 3 < N) A.push([i - 3, 1]); if (i >= 9) A.push([i - 9, 2]); } return A; })();
const stOf = id => Store.st[id] || 0, dorOf = id => floor(stOf(id) / 3), setareh = () => JAHA.reduce((a, j) => a + min(DOR, dorOf(j.id)), 0);
/* قدمِ بعدیِ بازی؛ not جایی که همین حالا بازی شد */
const nextUp = not => { for (const [i, r] of SEQ) { const j = JAHA[i]; if (dorOf(j.id) <= r && j.id !== not) return j; } return null; };
const BIYEK = j => j.k === 'num' || j.k === 'sham' || j.k === 'who' || j.k === 'abc' || j.k === 'wx' || j.k === 'prep' || j.id === 'feelings';
/* کلمه‌هایی که با حرف‌ها چیده می‌شوند */
const harfi = j => j.k === 'abc' || j.k === 'prep' ? [] : j.w.filter(w => /^[A-Za-z]{2,8}$/.test(w[1]));
const NIST = { read: j => j.k === 'abc' || j.k === 'prep', spell: j => harfi(j).length < 3, shadow: j => BIYEK(j) || j.k === 'one', count: j => SHOMAR(j).length < 2, size: j => BIYEK(j) || j.k === 'one' || j.k === 'adj', jabe: j => BIYEK(j) || j.k === 'one' || j.k === 'adj' };
const BAZI2 = [['bubble', 'read', 'count'], ['jabe', 'read', 'count'], ['shadow', 'read', 'missing']], BAZI3 = [['size', 'spell', 'tidy'], ['pairs', 'spell', 'size'], ['tidy', 'spell', 'jabe']];
function bazihaye(j, r) {
  const ok = g => !NIST[g] || !NIST[g](j); if (r === 0) return ['discover', 'find', 'seek']; if (j.k === 'my') return r === 1 ? ['find', 'read', 'wake'] : r === 2 ? ['wash', 'read', 'wake'] : shuffle(['find', 'wash', 'wake', 'seek', 'read']).slice(0, 3);
  if (r >= DOR) return shuffle(['bubble', 'shadow', 'count', 'size', 'pairs', 'tidy', 'missing', 'jabe', 'find', 'seek', 'read', 'read', 'spell', 'spell'].filter(ok)).filter((g, i, a) => a.indexOf(g) === i).slice(0, 3);
  const O = []; for (const g of [...(r === 1 ? BAZI2 : BAZI3)[POS(j.id) % 3], ...(r === 1 ? ['bubble', 'missing', 'tidy', 'pairs'] : ['pairs', 'tidy', 'missing', 'bubble'])]) if (ok(g) && !O.includes(g) && O.length < 3) O.push(g); return O;
}
const ESM = { discover: 'دالی!', find: 'کو؟ کو؟', seek: 'قایم‌موشک!', bubble: 'حباب‌بازی!', shadow: 'سایه‌ها!', count: 'بشمار!', size: 'بزرگ یا کوچولو؟', pairs: 'دو تای مثلِ هم!', tidy: 'جمع کنیم!', missing: 'کی نیست؟', jabe: 'جعبه‌ی جادویی!', read: 'بخون!', spell: 'حرف‌ها رو بچین!', wash: 'بشور بشور!', wake: 'موشی خوابه!' };

/* ---------- چیدنِ دوباره ---------- */
function chin(f) { for (const s of G.spots) s.drop(); G.only = null; G.spots = f(); return G.spots; }
/* همان شش چیز، سرِ جای خودشان روی پله‌ها */
const shesh = (open = true) => chin(() => shuffle(G.j.w).map((w, i) => { const s = new Spot(i, w); if (open) baz(s); return s; }));
const baz = s => { s.open = true; s.thing.visible = true; s.cov.visible = false; return s; };
const pide = async (S, d = .07) => { await Promise.all(S.map(async (s, i) => { s.g.scale.setScalar(.001); await wait(i * d); SFX.pop2(i % 6); await tween(.34, k => s.g.scale.setScalar(max(.001, k)), ease.back); })); };
/* چیز را با یک قوس می‌برد به جای تازه */
const bebar = (s, x, y, z, d = .7, h = 1.2, k1 = 1) => { const a = [s.x, s.y, s.z], k0 = s.g.scale.x; return tween(d, (k, u) => { s.x = lerp(a[0], x, k); s.y = lerp(a[1], y, k) + h * sin(u * PI); s.z = lerp(a[2], z, k); s.g.position.set(s.x, s.y, s.z); s.g.scale.setScalar(lerp(k0, k1, k)); }).then(() => { s.x = x; s.y = y; s.z = z; s.g.position.set(x, y, z); }); };
const tall = () => L === LAY.tall;

/* ---------- حباب و بادکنک ---------- */
const HOBAB = () => cached('hobabM', () => { const m = new T3.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: { value: 0 } }, vertexShader: 'varying vec3 vN,vP;void main(){vN=normalize(normalMatrix*normal);vec4 q=modelViewMatrix*vec4(position,1.);vP=q.xyz;gl_Position=projectionMatrix*q;}', fragmentShader: 'varying vec3 vN,vP;uniform float uT;void main(){float f=1.-abs(dot(normalize(vN),normalize(-vP)));vec3 c=mix(vec3(.72,.94,1.),mix(vec3(1.,.72,.92),vec3(.7,1.,.86),.5+.5*sin(vN.y*5.+uT*1.6+vN.x*3.)),f);float h=smoothstep(.93,.98,dot(normalize(vN),normalize(vec3(-.45,.6,.66))))*.9;gl_FragColor=vec4(mix(c,vec3(1.),h),clamp(.1+.85*pow(f,2.2)+h,0.,1.));}' }); return { m, dispose() {} }; }).m;
function hobabBesaz(s, i, bad) {
  const g = new T3.Group(); if (bad) { const c = CL6[i % 6], t = toy((b, d) => { b.ball(c, .5, 0, 2.05, 0, { sy: 1.16, s: 26, m: 'wet' }); b.cone(c, .08, .1, 0, 1.41, 0, { s: 12 }); b.tube('#ffffff', [[0, 1.42, 0], [.05, 1.25, 0], [0, 1.05, 0]], .014, { s: 5, n: 8 }); d.ball('#ffffff', .1, -.19, 2.28, .36, { sy: 1.5, sz: .4, rz: .5, s: 12 }); }, M.fat); g.add(t); s.bad = t; }
  else { const m = new T3.Mesh(cached('hobabG', () => new T3.SphereGeometry(.84, 30, 22)), HOBAB()); m.position.y = .5; m.renderOrder = 6; g.add(m); } s.g.add(g); s.hob = g; const d0 = s.drop.bind(s); s.drop = () => { if (s.bad) { s.bad.fill.geometry.dispose(); s.bad.line.geometry.dispose(); } d0(); };
}
async function bubble() {
  const bad = POS(G.j.id) % 2 === 1, T = tall(), P = T ? [[-1.02, .55], [1.02, .75], [-1.02, 1.85], [1.02, 2.05], [-1.02, 3.15], [1.02, 3.3]] : [[-2.5, .55], [0, .7], [2.5, .5], [-2.5, 2.05], [0, 2.2], [2.5, 2.0]], K = bad ? .62 : .78;
  UI.hide(); const S = chin(() => shuffle(G.j.w).map((w, i) => { const s = baz(new Spot(i, w)); s.home = [s.x, s.y, s.z]; s.fly = [P[i][0], P[i][1] - (bad ? .3 : 0), T ? .7 : .4]; s.k = 1.15; s.mid = bad ? .95 : .5; s.g.scale.setScalar(K); hobabBesaz(s, i, bad); return s; }));
  let on = true; const M0 = G.now; G.extra = dt => { HOBAB().uniforms.uT.value = G.now; for (const s of S) if (s.fly) { const t = G.now - M0, u = min(1, t / 1.6), e = 1 - (1 - u) ** 3, i = s.i; s.x = s.fly[0] + .16 * sin(t * .8 + i * 1.7); s.y = lerp(-2.6 - i * .5, s.fly[1], e) + .17 * sin(t * 1.05 + i * 2.1); s.z = s.fly[2]; s.g.position.set(s.x, s.y, s.z); s.g.rotation.z = .07 * sin(t * 1.3 + i); } }; void on;
  UI.dots(S.length, 0); SFX.bubbles(); host.go('yay', 1.8); await harf(bad ? 'badkonak' : 'hobab', .2);
  const Q = shuffle(S); for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; host.go('point'); await ask(id + '-r', W.T[1], W.Q);
    idle(k => { host.go('ask', 2); t.wob = 1; if (k > 1) UI.hand(t.at); SFX.voice(id + '-r', 1, true); });
    while (true) {
      const s = await tapped(); if (!s.fly) { s.jump(1); label(s.w); await say(s.w[0] + '-w'); continue; }
      if (s === t) { UI.hand(null); G.hint = null; SFX.pop2(n); s.hob.visible = false; FX.burst(s.x, s.y + .5, s.z + .4, bad ? [CL6[s.i % 6], '#ffffff', '#ffd21f'] : ['#ffffff', '#bfeaff', '#ffd6f0', '#d6ffe8'], 18); s.fly = null; s.g.rotation.z = 0; s.k = 1; s.mid = .66; SFX.whoosh(); await bebar(s, ...s.home, .6, .8, 1); SFX.land(); await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; }
      miss++; s.shake(); SFX.boing(); label(s.w); await say(s.w[0] + '-n', .16); if (miss > 1) { t.wob = 1.2; UI.hand(t.at); } host.go('point'); await ask(id + '-r', W.T[1], W.Q); } }
  G.extra = null; await cheer();
}

/* ---------- سایه‌ها ---------- */
const SAYE = () => cached('sayeM', () => ({ m: new T3.MeshBasicMaterial({ color: '#43356b' }), dispose() {} })).m;
const tarik = (s, on) => s.thing.traverse(o => { if (!o.isMesh) return; if (on && !o.m0) { o.m0 = o.material; o.material = SAYE(); } else if (!on && o.m0) { o.material = o.m0; o.m0 = null; } });
async function shadow() {
  UI.hide(); const S = shesh(); for (const s of S) tarik(s, true); UI.dots(S.length, 0); host.go('ask', 2); await Promise.all([pide(S), harf('saye', .15)]);
  const Q = shuffle(S); for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; const nur = async (q, d = .5) => { if (!q.m1) { q.m1 = 1; tarik(q, false); SFX.twinkle(); await wait(d); if (!q.found) tarik(q, true); q.m1 = 0; } }; host.go('ask'); await ask(id + '-q', W.T[0], W.Q);
    idle(k => { host.go('ask', 2); t.wob = .9; vox(id); if (k > 1) nur(t); if (k > 2) UI.hand(t.at); SFX.voice(id + '-q', 1, true); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; s.found = true; tarik(s, false); FX.stars(s.x, s.y + .6, s.z + .4, 12); SFX.magic ? SFX.magic() : SFX.twinkle(); await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; }
      if (s.found) { s.jump(1); label(s.w); await say(s.w[0] + '-w'); continue; } miss++; SFX.boing(); label(s.w); nur(s, 1.1); await say(s.w[0] + '-n', .2); if (miss > 1) { nur(t, .8); UI.hand(t.at); } host.go('ask'); await ask(id + '-q', W.T[0], W.Q); } }
  await cheer();
}

/* ---------- شمردن ---------- */
async function count() {
  const J = shuffle(SHOMAR(G.j)).slice(0, 2); UI.hide(); let first = true;
  for (const c of J) {
    const n = c.n, T = tall(), I = T ? { 3: [0, 1, 2], 4: [0, 1, 2, 3], 5: [0, 1, 2, 3, 4] }[n] : { 3: [0, 1, 2], 4: [0, 2, 3, 5], 5: [0, 1, 2, 3, 5] }[n], S = chin(() => I.map(i => baz(new Spot(i, c.w)))); UI.dots(n, 0); host.go('ask', 2); await Promise.all([pide(S, .1), harf('count', .1)]); label(c.w); if (first) first = false;
    let k = 0; idle(q => { const s = S.find(e => !e.found); if (!s) return; s.wob = .9; host.go('point', 1.6); if (q > 1) UI.hand(s.at); if (q % 2 === 0) harf('count'); });
    while (k < n) {
      const s = await tapped(); if (s.found) { s.jump(1, .3); continue; } s.found = true; k++; if (window.Mamur) Mamur.kard('dali'); UI.hand(null); G.quiet = 0; buzz(12); SFX.ding(min(5, k - 1)); s.jump(1, .7); FX.stars(s.x, s.y + .8, s.z + .4, 7); s.joy = 1; UI.dots(n, k); UI.word(NUM[k] + '!', fa(k), 'good'); SFX.hush && 0; shomareh(s, k); again = () => SFX.voice('no' + k, 1, true); await say('no' + k, .02, .5); }
    G.hint = null; host.go('clap', 1.8); for (const s of S) s.jump(2, .5); UI.word(c.en, fa(n) + ' تا ' + c.w[2], 'good'); again = () => SFX.voice(c.w[0] + '-p', 1, true); gain(1, 0, 2, 2); await say(c.w[0] + '-p', .25); learned(c.w, true); await wait(.3);
  }
  await cheer(true);
}
/* شماره‌ی کوچک بالای چیزی که شمرده شد */
function shomareh(s, k) { const m = new T3.Mesh(cached('numG', () => new T3.CircleGeometry(.23, 30)), new T3.MeshBasicMaterial({ map: numTex(k), transparent: true, depthTest: false })); m.renderOrder = 7; m.position.set(.42, 1.3, .3); s.g.add(m); tween(.35, q => m.scale.setScalar(max(.01, q * 1.2)), ease.back); }

/* ---------- بزرگ یا کوچولو ---------- */
async function size() {
  UI.hide(); UI.dots(4, 0); await harf('size', .1); const W4 = shuffle(G.j.w).slice(0, 4); let last = 0, run = 0;
  for (let n = 0; n < 4; n++) {
    const w = W4[n]; let big = Math.random() < .5; if (n && big === last && ++run > 1) { big = !big; run = 0; } last = big; const side = Math.random() < .5 ? 1 : -1, T = tall(), X = T ? 1.0 : 1.9, S = chin(() => [1, -1].map((q, i) => { const s = baz(new Spot(i, w)), B = q === 1; s.big = B; s.x = side * q * X; s.y = 0; s.z = T ? 1.4 : 1.2; s.g.position.set(s.x, s.y, s.z); s.fac = B ? (T ? 1.28 : 1.5) : .6; s.mid = B ? .8 : .42; s.k = B ? 1.3 : .95; return s; }));
    host.go('ask'); SFX.pop2(n); tween(.4, k => { for (const s of S) s.g.scale.setScalar(max(.001, k * s.fac)); }, ease.back); label(w); await say(w[0] + '-x', .15); const t = G.want = S.find(s => s.big === big), key = big ? 'big' : 'little', q = floor(Math.random() * 2); let miss = 0; const en = HARF[key][q], fa0 = big ? 'کدوم بزرگه؟' : 'کدوم کوچولوئه؟'; host.go('ask'); await ask(key + q, en, fa0);
    idle(k => { host.go('ask', 2); t.wob = .9; t.jump(1, .35); if (k > 1) UI.hand(t.at); SFX.voice(key + q, 1, true); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; G.chain++; host.go('clap', 1.5); s.jump(2, .6); FX.stars(s.x, s.y + s.mid + .4, s.z + .5, 14); FX.hearts(s.x, s.y + 1.1, s.z + .4); SFX.ding(min(5, n)); buzz(18); gain(1, s.x, s.y + .8, s.z); UI.word(big ? 'Yes! Big!' : 'Yes! Little!', big ? 'بزرگ' : 'کوچولو', 'good'); UI.dots(4, n + 1); await say(key + 'y0', .1); vox(w[0]); await wait(.4); break; }
      miss++; s.shake(); SFX.boing(); UI.word(s.big ? 'Big' : 'Little', s.big ? 'بزرگ' : 'کوچولو'); await say((s.big ? 'big' : 'little') + 'n0', .18); if (miss > 1) UI.hand(t.at); host.go('ask'); await ask(key + q, en, fa0); }
  }
  await cheer(true);
}

/* ---------- دو تای مثلِ هم ---------- */
async function pairs() {
  UI.hide(); const W3 = shuffle(G.j.w).slice(0, 3), S = chin(() => shuffle([...W3, ...W3]).map((w, i) => baz(new Spot(i, w)))); UI.dots(3, 0); host.go('ear', 1.6); await Promise.all([pide(S), harf('pairs', .3)]); await wait(.5); host.go('cover'); await Promise.all(S.map((s, i) => s.hide(i * .1))); host.go('boo', 1); let done = 0, tries = 0;
  while (done < 3) {
    let a = null, b = null; again = () => harf('pairs'); idle(k => { const o = S.filter(s => !s.found && !s.open), c = a ? o.find(s => s.w === a.w) : pick(o); if (!c) return; host.go('ask', 1.8); c.wob = .9; if (k > 1) { c.look(.8); if (a) UI.hand(c.at); } if (k % 2 === 0) harf('pairs'); });
    while (!b) { const s = await tapped(); if (s.open) { s.jump(1, .3); label(s.w); SFX.voice(s.w[0] + '-w', 1, true); continue; } UI.hand(null); s.show(true); label(s.w); await wait(.25); vox(s.w[0]); await say(s.w[0] + '-x', .05, .5); if (a) b = s; else a = s; }
    G.hint = null; tries++;
    if (a.w === b.w) { a.found = b.found = true; done++; a.jump(2, .6); b.jump(2, .6); host.go('clap', 1.6); for (const s of [a, b]) { FX.stars(s.x, s.y + .8, s.z + .4, 10); FX.hearts(s.x, s.y + 1.1, s.z + .4); } SFX.ding(done * 2 - 1); gain(1, (a.x + b.x) / 2, (a.y + b.y) / 2 + .8, (a.z + b.z) / 2); UI.dots(3, done); label(a.w, 'good'); learned(a.w, tries < 6); await harf('same', .15); await say(a.w[0] + '-w', .1); }
    else { host.go('ask', 1.4); SFX.boing(); await harf('notsame', .1); await Promise.all([a.hide(), b.hide(.1)]); }
  }
  await cheer(true);
}

/* ---------- جمع کردن توی جعبه ---------- */
function sandoogh() {
  const t = toy((b, d) => { const c = '#5ab8f4', w = 1.7, h = .8, l = 1.0; for (const s of [-1, 1]) { b.box(c, .09, h, l, s * w / 2, 0, 0, { r: .03 }); b.box(c, w, h, .09, 0, 0, s * l / 2, { r: .03 }); } b.box(mixc(c, '#1a2050', .3), w, .05, l, 0, 0, 0, {}); b.box('#ffffff', w + .16, .1, .16, 0, h - .03, l / 2, { r: .04 }); b.box('#ffffff', w + .16, .1, .16, 0, h - .03, -l / 2, { r: .04 }); for (const s of [-1, 1]) b.box('#ffffff', .16, .1, l + .1, s * w / 2, h - .03, 0, { r: .04 }); for (const [x, sh, q] of [[-.52, 'star', '#ffd21f'], [0, 'heart', '#ff6f8f'], [.52, 'circle', '#8fe07a']]) d.tilt(x, .38, l / 2 + .05, 0, 0, 0, k => k.extrude(q, shapeP[sh], .03, 0, 0, 0, { bevel: .01 }), .42); }, M.fat); t.userData.own = 1; return t;
}
async function tidy() {
  UI.hide(); const S = shesh(), T = tall(), B = sandoogh(), [mx, , mz, ms] = L.m, bx = T ? 0 : mx + .1, bz = mz + (T ? .75 : 1.0); B.scale.setScalar(T ? .78 : 1); B.position.set(bx, 0, bz); scene.add(B); G.props = [B]; Cam.goal = frame('box'); UI.dots(S.length, 0); host.go('yay', 1.6); tween(.4, k => B.scale.setScalar(max(.01, k * (T ? .78 : 1))), ease.back); await Promise.all([pide(S), harf('tidy', .15)]); void ms;
  const Q = shuffle(S); for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; host.go('point'); await ask(id + '-r', W.T[1], W.Q);
    idle(k => { host.go('ask', 2); t.wob = .9; t.jump(1, .35); if (k > 1) UI.hand(t.at); SFX.voice(id + '-r', 1, true); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; G.chain++; s.found = true; G.only = S.filter(q => !q.found); SFX.whoosh(); UI.word(W.T[2], W.fa, 'good'); host.go('yay', 1.2); const v = say(s.w[0] + '-y', .06); await bebar(s, bx, .5, bz, .75, 1.7, .34); SFX.land(); s.thing.visible = false; tween(.3, (k, u) => { B.scale.y = (T ? .78 : 1) * (1 - .14 * sin(u * PI)); }, ease.lin); FX.stars(bx, .9, bz + .3, 10); SFX.ding(min(5, n)); buzz(16); gain(1, bx, 1, bz); UI.dots(Q.length, n + 1); learned(t.w, !miss); await v; if (n === 1 || n === 3) await harf('inbox', .05); break; }
      miss++; s.shake(); SFX.boing(); label(s.w); await say(s.w[0] + '-n', .16); if (miss > 1) UI.hand(t.at); host.go('point'); await ask(id + '-r', W.T[1], W.Q); } }
  G.hint = null; G.only = null; host.go('clap', 1.6); await harf('clean', .1); await cheer(true); await tween(.3, k => B.scale.setScalar(max(.001, 1 - k))); vasayel(); Cam.goal = null;
}
const vasayel = () => { if (G.props) { for (const p of G.props) { scene.remove(p); if (p.userData.own) { p.fill.geometry.dispose(); p.line.geometry.dispose(); } } G.props = null; } };

/* ---------- کی نیست؟ ---------- */
async function missing() {
  UI.hide(); UI.dots(3, 0); const T = tall(), up = T ? [2, 3, 4, 5] : [3, 4, 5], m0 = L.m, front = T ? [[-1.2, 0, 2.5], [0, 0, 2.9], [1.2, 0, 2.5]] : [[-1.6, 0, 1.9], [.35, 0, 1.9], [2.3, 0, 1.9]]; let last = '';
  for (let n = 0; n < 3; n++) {
    const Wd = shuffle(G.j.w), here = Wd.slice(0, up.length), rest = Wd.slice(up.length); if (here[0][0] === last) here.push(here.shift()); const S = chin(() => shuffle(here).map((w, i) => baz(new Spot(up[i], w)))); place('play'); host.go('hi', 1.2); await pide(S); for (const s of S) { label(s.w); s.jump(1, .3); await say(s.w[0] + '-x', .02, .5); } UI.hide(); host.go('cover'); await harf('close', 0); await Promise.all(S.map((s, i) => s.hide(i * .08))); await wait(.35);
    const t = S.find(s => s.w === here[0]); last = t.w[0]; host.go('boo', 1); harf('open', 0); SFX.magic ? SFX.magic() : SFX.twinkle(); await Promise.all(S.map(async s => { if (s === t) { s.gone = true; s.thing.visible = false; s.open = true; SFX.whoosh(); await tween(.5, (k, u) => { s.cov.position.y = 3.4 * k; s.cov.scale.setScalar(max(.01, 1 - u ** 4)); }); s.cov.visible = false; FX.puff(s.x, s.y + .5, s.z + .3, 10); } else await s.show(true); })); await wait(.45);
    host.g.position.set(t.x, t.y, t.z + .1); host.g.scale.setScalar(T ? .95 : 1.05); FX.puff(t.x, t.y + .4, t.z + .4, 8); host.go('ask'); const O = shuffle([t.w, ...rest.slice(0, 2)]).map((w, i) => { const s = baz(new Spot(0, w)); [s.x, s.y, s.z] = front[i]; s.g.position.set(s.x, s.y, s.z); s.fac = T ? .84 : .95; s.k = .95; s.mid = .56; s.opt = true; return s; }); G.spots.push(...O); G.only = O; tween(.4, k => { for (const s of O) s.g.scale.setScalar(max(.001, k * s.fac)); }, ease.back); SFX.pop2(n);
    const R1 = O.find(s => s.w === t.w), W = words(t.w); G.want = R1; let miss = 0; const q = floor(Math.random() * 2); await ask('miss' + q, HARF.miss[q], 'کی نیست؟'); idle(k => { host.go('ask', 2); R1.wob = .9; vox(t.w[0]); if (k > 1) UI.hand(R1.at); SFX.voice('miss' + q, 1, true); });
    while (true) {
      const s = await tapped(); if (s === R1) { UI.hand(null); G.hint = null; G.only = null; for (const o of O) if (o !== R1) tween(.3, k => o.g.scale.setScalar(max(.001, o.fac * (1 - k)))); place('play'); SFX.whoosh(); await bebar(s, t.x, t.y, t.z, .7, 1, 1); s.k = 1; SFX.land(); await right(s, W, n + 1, 3); learned(t.w, !miss); break; }
      miss++; s.shake(); SFX.boing(); label(s.w); await say(s.w[0] + '-n', .18); if (miss > 1) UI.hand(R1.at); host.go('ask'); await ask('miss' + q, HARF.miss[q], 'کی نیست؟'); }
    await wait(.25);
  }
  void m0; place('play'); await cheer(true);
}

/* ---------- جعبه‌ی جادویی ---------- */
async function jabe() {
  UI.hide(); UI.dots(4, 0); const T = tall(), B = sandoogh(), z = T ? 1.9 : 1.5, top = T ? [[-1.22, 1.02, .05], [0, 1.02, .05], [1.22, 1.02, .05]] : [[-2.3, 1.12, -.65], [0, 1.12, -.65], [2.3, 1.12, -.65]]; chin(() => []); B.position.set(0, 0, z); B.scale.setScalar(.01); scene.add(B); G.props = [B]; tween(.4, k => B.scale.setScalar(max(.01, k)), ease.back); host.go('ask'); await harf('jabe', .1); const Q = shuffle(G.j.w).slice(0, 4);
  for (let n = 0; n < 4; n++) {
    const w = Q[n], O3 = shuffle([w, ...shuffle(G.j.w.filter(q => q !== w)).slice(0, 2)]), S = chin(() => { const A = O3.map((q, i) => { const s = baz(new Spot(0, q)); [s.x, s.y, s.z] = top[i]; s.g.position.set(s.x, s.y, s.z); s.fac = T ? .78 : 1; s.k = T ? .86 : 1; s.mid = .5; return s; }), h = baz(new Spot(0, w)); h.x = 0; h.y = -.55; h.z = z; h.g.position.set(0, h.y, z); h.g.scale.setScalar(.82); h.hid = true; h.thing.visible = false; return [...A, h]; }); const H = S[3], O = S.slice(0, 3); G.only = O; tween(.35, k => { for (const s of O) s.g.scale.setScalar(max(.001, k * s.fac)); }, ease.back); SFX.pop2(n);
    /* چیزِ توی جعبه یک لحظه سرک می‌کشد */
    const sarak = async () => { if (H.up || H.done) return; H.up = true; H.thing.visible = true; tween(.5, (k, u) => { B.rotation.z = .05 * sin(u * 30) * (1 - u); }, ease.lin); vox(w[0]); await wait(.3); await tween(.28, k => { H.g.position.y = lerp(-.55, .34, k); }, ease.back); await wait(.85); if (!H.done) { await tween(.25, k => { H.g.position.y = lerp(.34, -.55, k); }); H.thing.visible = false; } H.up = false; };
    const R1 = O.find(s => s.w === w), W = words(w); G.want = R1; let miss = 0; const q = floor(Math.random() * 2); host.go('ear'); await Promise.all([sarak(), n ? wait(.4) : wait(.2)]); await ask('jabe' + q, HARF.jabe[q], 'توی جعبه چیه؟');
    idle(k => { host.go('ask', 2); sarak(); if (k > 1) { R1.wob = .9; UI.hand(R1.at); } SFX.voice('jabe' + q, 1, true); });
    while (true) {
      const s = await tapped(); if (s === R1) { UI.hand(null); G.hint = null; H.done = true; await until(() => !H.up, 1.2); H.thing.visible = true; SFX.whoosh(); FX.stars(0, 1.2, z + .3, 14); H.y = 0; await tween(.45, (k, u) => { H.g.position.y = lerp(-.4, 1.0, k); H.g.scale.setScalar(lerp(.8, .95, k)); }, ease.back); H.y = 1.0; await right(R1, W, n + 1, 4); learned(w, !miss); break; }
      miss++; s.shake(); SFX.boing(); label(s.w); await say(s.w[0] + '-n', .14); await sarak(); if (miss > 1) UI.hand(R1.at); host.go('ask'); await ask('jabe' + q, HARF.jabe[q], 'توی جعبه چیه؟'); }
    await wait(.15);
  }
  G.only = null; await cheer(true); vasayel();
}

/* ---------- بدنِ موشی: شستن و بیدار کردن ---------- */
async function wash() {
  const S = G.spots, cs = pick([['#ff7fae', '#ffd21f', '#5ab8f4'], ['#ffffff', '#eaf6ff', '#d8ecff'], ['#8fd84a', '#5cb84a', '#c4f08a']]); UI.hide(); UI.dots(S.length, 0); host.go('cover'); await harf('hide', 0); for (const s of S) s.dirt(true, cs); SFX.splat(); host.go('boo', 1); await wait(.6); const Q = shuffle(S);
  for (let n = 0; n < Q.length; n++) { const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; host.go('point', 1.2); await ask(id + '-r', W.T[1], W.Q); idle(k => { t.act(); if (k > 1) UI.hand(t.at); SFX.voice(id + '-r', 1, true); });
    while (true) { const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; s.dirt(false); SFX.wash ? SFX.wash() : SFX.bubbles(); hobabcheh(s); await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; } miss++; SFX.boing(); label(s.w); s.act(); await say(s.w[0] + '-n', .2); if (miss > 1) UI.hand(t.at); await ask(id + '-r', W.T[1], W.Q); } }
  await cheer();
}
const hobabcheh = s => { const v = s.world(); for (let i = 0; i < 9; i++) FX.put(v.x + (Math.random() - .5) * .5, v.y, v.z + .1, (Math.random() - .5) * .6, .7 + Math.random() * .6, .3, .07 + Math.random() * .06, 1, pick(['#ffffff', '#d8f3ff', '#bfe9ff']), { w: 3 }); };
async function wake() {
  const S = G.spots; UI.hide(); UI.dots(5, 0); host.rest = 'sleep'; host.go('sleep'); SFX.snorez(); await harf('sleeping', .1); const seen = new Set(); idle(k => { const s = pick(S.filter(q => !seen.has(q))); if (!s) return; s.lit = true; wait(1.6).then(() => { s.lit = false; }); if (k > 1) UI.hand(s.at); if (k % 2 === 0) harf('sleeping'); });
  while (seen.size < 5) { const s = await tapped(); UI.hand(null); s.lit = false; const nu = !seen.has(s); seen.add(s); if (nu) { UI.dots(5, seen.size); gainIf(); } vox(s.w[0]); SFX.giggle(); FX.hearts(...s.world().toArray()); label(s.w); again = () => SFX.voice(s.w[0] + '-w', 1, true); host.go(seen.size % 2 ? 'sleepy' : 'boo', .9); await say(s.w[0] + '-x', .08, .7); }
  G.hint = null; host.rest = 'idle'; host.go('yay', 2); SFX.tada(); await harf('wake', .1); await cheer(true);
}
const gainIf = () => gain(1, 0, 2.2, 1.6);
/* ---------- بخون: کلمه نوشته می‌شود ولی گفته نمی‌شود؛ بلندگو و دو بار اشتباه کمک می‌کنند ---------- */
async function read() {
  const body = isBody(), S = body ? G.spots : shesh(); UI.hide(); UI.dots(5, 0); host.go('ask', 2); await Promise.all([body ? wait(.1) : pide(S), harf('read', .15)]); const Q = shuffle(S).slice(0, 5);
  for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id, plate = () => { UI.word(W.en, 'بخون و پیداش کن', 'ask big'); again = () => SFX.voice(id + '-w', 1, true); }; let miss = 0; host.go('ask'); plate(); SFX.pop2(n); await wait(.45);
    idle(k => { host.go('ask', 2); if (k < 2) return; t.wob = 1; SFX.voice(id + '-w', 1, true); if (body) t.act(); if (k > 2) UI.hand(t.at); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; }
      miss++; s.shake(); SFX.boing(); label(s.w); await say(s.w[0] + '-n', .35); host.go('ask'); plate(); if (miss > 1) { await say(id + '-w', .1); t.wob = 1.2; UI.hand(t.at); } } }
  await cheer();
}
/* ---------- حرف‌ها را بچین: چیز وسط می‌ایستد و حرف‌هایش پایینِ صفحه قاطی‌اند ---------- */
const kashi = L => { const e = $('harfa'); e.hidden = !L; e.replaceChildren(...(L || [])); };
async function spell() {
  UI.hide(); UI.dots(3, 0); Cam.goal = frame('spell'); host.go('ask', 2); chin(() => []); const p0 = host.g.position.clone(), s0 = host.g.scale.x, T = tall(), ja = (x, z, k) => { const a = host.g.position.clone(), k0 = host.g.scale.x; return tween(.5, (u, t) => { host.g.position.set(lerp(a.x, x, u), .35 * sin(t * PI), lerp(a.z, z, u)); host.g.scale.setScalar(lerp(k0, k, u)); }); }; if (T) ja(-.98, 2.15, .8); const Q = shuffle(harfi(G.j)).slice(0, 3).sort((a, b) => a[1].length - b[1].length); await harf('spell', .1);
  for (let n = 0; n < 3; n++) {
    const w = Q[n], id = w[0], C1 = w[1].toLowerCase().split(''), more = shuffle([...'aeioubcdfghklmnprstwy'].filter(c => !C1.includes(c))).slice(0, C1.length > 6 ? 1 : 2), [s] = chin(() => { const q = baz(new Spot(0, w)); q.x = T ? .4 : 0; q.y = 0; q.z = T ? 1.5 : 1.2; q.g.position.set(q.x, q.y, q.z); return [q]; }); let k = 0, miss = 0, go;
    tween(.4, u => s.g.scale.setScalar(max(.001, u * (T ? 1.35 : 1.2))), ease.back); SFX.pop2(n); const show = c => { UI.word(w[1], w[2], c); if (k < C1.length) $('en').innerHTML = C1.map((q, i) => i < k ? q : `<i class="${i === k ? 'now' : ''}"></i>`).join(''); again = () => SFX.voice(id + '-w', 1, true); }; show('ask big'); await say(id + '-w', .15); vox(id);
    const done = new Promise(ok => { go = ok; }), L = shuffle([...C1, ...more]).map((c, i) => { const b = document.createElement('button'); b.textContent = c; b.lang = 'en'; b.style.setProperty('--c', CL6[i % 6]); b.style.animationDelay = i * .04 + 's'; b.onclick = () => { if (b.used || G.paused || k >= C1.length) return; SFX.init(); G.quiet = 0; UI.hand(null); for (const q of L) q.classList.remove('hint'); if (c === C1[k]) { b.used = true; b.className = 'used'; k++; miss = 0; buzz(12); SFX.ding(min(5, k - 1)); SFX.voice('L-' + c, 1, true); s.jump(1, .22); show(k < C1.length ? 'ask big' : 'good big'); if (k === C1.length) go(); } else { miss++; b.classList.remove('na'); void b.offsetWidth; b.classList.add('na'); SFX.boing(); SFX.voice('L-' + c, 1, true); if (miss > 1) badi(); } }; return b; });
    const next = () => L.find(b => !b.used && b.textContent === C1[k]), badi = () => { const b = next(); if (b) b.classList.add('hint'); }; G.next = next; kashi(L); G.tap = () => { G.tap = q => G.tap0(q); s.jump(1, .3); SFX.voice(id + '-w', 1, true); }; G.tap0 = () => { s.jump(1, .3); SFX.voice(id + '-w', 1, true); }; G.tap = q => { const f = G.tap; G.tap0(q); G.tap = f; };
    idle(q => { host.go('ask', 2); if (q === 1) SFX.voice(id + '-w', 1, true); else { badi(); SFX.voice('L-' + C1[k], 1, true); } }); await done; G.hint = G.tap = null; await wait(.55); kashi(null); host.go('clap', 1.6); s.jump(2, .6); FX.stars(s.x, s.y + 1, s.z + .4, 14); FX.hearts(s.x, s.y + 1.3, s.z + .4); gain(1, s.x, 1, s.z); UI.dots(3, n + 1); label(w, 'good'); learned(w, true); await say(id + '-x', .1); vox(id); await wait(.5); tween(.2, u => s.g.scale.setScalar(max(.001, 1.3 * (1 - u)))); await wait(.2);
  }
  Cam.goal = G.next = null; if (T) ja(p0.x, p0.z, s0); await cheer(true);
}
const BAZIHA = { bubble, shadow, count, size, pairs, tidy, missing, jabe, read, spell, wash, wake };
