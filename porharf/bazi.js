'use strict';
// شهر پرحرف: راه رفتن، حرف زدن با اهالی، لغت، دفترچه و کلاه‌ها، و حرف زدن با آدم‌های آنلاین.
// city.js شهر و آدمک‌ها را می‌سازد، ahali.js حرف‌هایشان است، gush/ گوش است (روی خود گوشی)، khat.js خط آنلاین.
(() => {
const $ = s => document.querySelector(s), fa = n => String(n).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]), wait = ms => new Promise(r => setTimeout(r, ms)), any = a => a[Math.floor(Math.random() * a.length)], rnd = n => Math.floor(Math.random() * n);
const now = () => performance.now(), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), TAU = Math.PI * 2, turn = a => ((a + Math.PI) % TAU + TAU) % TAU - Math.PI, ease = (dt, k) => 1 - Math.exp(-dt * k);
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; if (t === 'button') e.type = 'button'; return e };
const V3 = THREE.Vector3, G = City.ground, calm = matchMedia('(prefers-reduced-motion:reduce)').matches, TEST = location.hash === '#test', UA = navigator.userAgent;
const IOS = /iP(hone|ad|od)/.test(UA) || /Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1, DROID = /Android/i.test(UA), INAPP = /Instagram|FBAN|FBAV|FB_IAB|Line\/|musical_ly|TikTok|; wv\)/i.test(UA);

// ---- چیزهایی که روی همین گوشی می‌ماند
const KEY = 'porharf-1', ME = { n: '', l: [rnd(4), rnd(6), rnd(6), rnd(8), 0], own: [], coins: 0, done: [], lv: 0, seen: [], miss: [], cat: 0, spot: '', ok18: null, open: true, block: [], uid: '', mute: false, met: [], was: false, king: false };
try { ME.lv = clamp(JSON.parse(localStorage.getItem('pg.lv')) ?? 0, 0, 6) } catch {}
try { Object.assign(ME, JSON.parse(localStorage.getItem(KEY)) || {}) } catch {}
ME.uid ||= Khat.code(8);
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(ME)) } catch {} };
// شمارنده: هر گوشی یک بازیکن، هر گفت‌وگو یک دست. اسم یا مشخصاتی فرستاده نمی‌شود
const count = k => { try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/porharf-' + k + (TEST ? '-test' : ''), { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}) } catch {} };

// ================================================================ صدا
let AC = null, out, amb, still = null;
const session = k => { try { if (navigator.audioSession) navigator.audioSession.type = k } catch {} };
function ringer() { // آیفون در حالت بی‌صدا WebAudio را می‌بندد ولی صدای ویدیو را نه؛ یک صدای خالی پشت صحنه پخش می‌شود
  if (!IOS) return;
  if (!still) { const n = 48000, v = new DataView(new ArrayBuffer(44 + n)), w = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)) }; let b = '';
    w(0, 'RIFF'); v.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 48000, true); v.setUint32(28, 96000, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n, true);
    for (const x of new Uint8Array(v.buffer)) b += String.fromCharCode(x); still = new Audio('data:audio/wav;base64,' + btoa(b)); still.loop = true; still.setAttribute('playsinline', ''); still.setAttribute('x-webkit-airplay', 'deny') }
  if (still.paused) still.play().catch(() => {});
}
function ac() { // اولین بار باید با لمس کاربر صدا زده شود
  if (!AC) { session('playback'); ringer(); AC = new (window.AudioContext || window.webkitAudioContext)(); out = AC.createGain(); out.gain.value = ME.mute ? 0 : 1; const L = AC.createDynamicsCompressor(); L.threshold.value = -5; L.knee.value = 4; L.ratio.value = 14; L.attack.value = .003; L.release.value = .16; out.connect(L).connect(AC.destination); amb = AC.createGain(); amb.gain.value = 0; amb.connect(out) }
  if (AC.state !== 'running') AC.resume().catch(() => {}); if (still?.paused && !document.hidden) ringer(); return AC }
function tone(f, at, d, type, g, to, to2 = out) { const c = AC; if (!c) return; const o = c.createOscillator(), v = c.createGain(), t = c.currentTime + at; o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + d); v.gain.setValueAtTime(.0001, t); v.gain.linearRampToValueAtTime(g, t + .008); v.gain.exponentialRampToValueAtTime(.0006, t + d); o.connect(v).connect(to2); o.start(t); o.stop(t + d + .03) }
let NB; const noise = () => { if (!NB) { NB = AC.createBuffer(1, AC.sampleRate * 2, AC.sampleRate); const a = NB.getChannelData(0); for (let i = 0; i < a.length; i++) a[i] = Math.random() * 2 - 1 } const s = AC.createBufferSource(); s.buffer = NB; return s };
function hiss(d, f, g, type = 'bandpass') { if (!AC) return; const s = noise(), q = AC.createBiquadFilter(), v = AC.createGain(), t = AC.currentTime; q.type = type; q.frequency.value = f; v.gain.setValueAtTime(g, t); v.gain.exponentialRampToValueAtTime(.0006, t + d); s.connect(q).connect(v).connect(out); s.start(t, Math.random()); s.stop(t + d) }
const sfx = {
  coin: i => { tone(988, i * .09, .09, 'square', .045); tone(1319, i * .09 + .07, .22, 'square', .045) }, pop: () => tone(420, 0, .09, 'sine', .16, 760), good: () => { tone(523, 0, .12, 'triangle', .16); tone(784, .1, .22, 'triangle', .16) }, bad: () => tone(300, 0, .22, 'triangle', .14, 190),
  seal: () => { hiss(.12, 180, .8, 'lowpass'); tone(130, 0, .16, 'sine', .4, 60) }, step: () => hiss(.05, 900 + Math.random() * 500, .035), ring: () => { for (const t of [0, .16, .32]) tone(t === .16 ? 880 : 660, t, .15, 'sine', .16) },
  meow: () => { if (!AC) return; const o = AC.createOscillator(), q = AC.createBiquadFilter(), v = AC.createGain(), t = AC.currentTime; o.type = 'sawtooth'; o.frequency.setValueAtTime(520, t); o.frequency.linearRampToValueAtTime(830, t + .14); o.frequency.linearRampToValueAtTime(470, t + .55); q.type = 'bandpass'; q.Q.value = 3; q.frequency.setValueAtTime(900, t); q.frequency.linearRampToValueAtTime(1900, t + .2); q.frequency.linearRampToValueAtTime(800, t + .55); v.gain.setValueAtTime(.0001, t); v.gain.linearRampToValueAtTime(.22, t + .08); v.gain.exponentialRampToValueAtTime(.001, t + .6); o.connect(q).connect(v).connect(out); o.start(t); o.stop(t + .62) },
  party: () => [523, 659, 784, 1047, 1319].forEach((f, i) => tone(f, i * .1, .35, 'triangle', .15)) };
// حال‌وهوا: باد ملایم و چند نت آرام؛ وقت حرف زدن ساکت می‌شود
let wind = 0, beat = 0;
function mood(on) { if (!AC) return; const t = AC.currentTime; amb.gain.cancelScheduledValues(t); amb.gain.setTargetAtTime(on ? 1 : 0, t, on ? .8 : .12);
  if (!wind) { const s = noise(), q = AC.createBiquadFilter(), v = AC.createGain(), l = AC.createOscillator(), lg = AC.createGain(); s.loop = true; q.type = 'bandpass'; q.frequency.value = 360; q.Q.value = .5; v.gain.value = .022; l.frequency.value = .07; lg.gain.value = .012; l.connect(lg).connect(v.gain); s.connect(q).connect(v).connect(amb); s.start(); l.start(); wind = 1;
    const CH = [[146.8, 220, 277.2, 370], [123.5, 185, 246.9, 293.7], [98, 196, 246.9, 293.7], [110, 220, 277.2, 329.6]]; setInterval(() => { if (document.hidden || AC.state !== 'running' || M !== 'walk') return; const c = CH[(beat >> 4) % 4], n = beat % 16; if (n === 0) tone(c[0], 0, 2.6, 'sine', .07, 0, amb); if (Math.random() < (n % 2 ? .3 : .62)) { const f = any(c.slice(1)) * (Math.random() < .35 ? 2 : 1); tone(f, 0, 1.1, 'triangle', .03, 0, amb); tone(f * 2, 0, .5, 'sine', .012, 0, amb) } beat++ }, 340) } }

const CL = new Map;
function clip(u) { let p = CL.get(u); if (!p) { p = fetch(u).then(r => { if (!r.ok) throw Error(r.status); return r.arrayBuffer() }).then(b => new Promise((y, n) => { ac().decodeAudioData(b, y, n)?.catch?.(() => {}) })); p.catch(() => CL.delete(u)); CL.set(u, p); if (CL.size > 70) CL.delete(CL.keys().next().value) } return p }
const Say = { n: 0, src: null, man: null, an: null, done: null, buf: new Uint8Array(512),
  stop() { this.n++; const s = this.src; this.src = null; try { s?.stop() } catch {} if (this.man) this.man.st.talk = 0; this.man = null; const d = this.done; this.done = null; d?.() },
  async play(u, man, len = 20) { this.stop(); const id = this.n; let b = null; try { b = await Promise.race([clip(u), wait(7000).then(() => null)]) } catch {} if (id !== this.n) return; if (!b) return wait(500 + len * 55);
    const c = ac(), s = c.createBufferSource(); s.buffer = b; if (!this.an) { this.an = c.createAnalyser(); this.an.fftSize = 512; const g = c.createGain(); g.gain.value = 1.35; this.an.connect(g).connect(out) } s.connect(this.an); this.src = s; this.man = man; if (man) man.st.wave = 0;
    return new Promise(r => { this.done = r; s.onended = () => { if (id === this.n) this.stop() }; setTimeout(() => { if (id === this.n) this.stop() }, b.duration * 1000 + 1500); s.start() }) },
  tick() { if (this.src && this.man) { this.an.getByteTimeDomainData(this.buf); let e = 0; for (const v of this.buf) e += (v - 128) ** 2; this.man.st.talk = Math.min(1, Math.sqrt(e / 512) / 26) } } };
const voice = (o, k, len) => Say.play('seda/' + o.seda + '-' + k + '.mp3', o.man, len), prep = (o, ...k) => k.forEach(x => clip('seda/' + o.seda + '-' + x + '.mp3').catch(() => {})), wordClip = w => '../pasgardani/seda/' + w + '.mp3';

// ================================================================ میکروفون و گوش
function to16k(R) { // نرخ هر گوشی → ۱۶ کیلوهرتز، با فیلتر sinc
  const k = R / 16000, W = Math.ceil(12 * Math.max(1, k)), N = 64, c = .92 / Math.max(1, k), H = [];
  for (let f = 0; f <= N; f++) { const t = new Float32Array(2 * W); let s = 0; for (let i = 0; i < 2 * W; i++) { const x = i - W + 1 - f / N, a = Math.PI * c * x, w = Math.abs(x) < W ? .5 + .5 * Math.cos(Math.PI * x / W) : 0; s += t[i] = (a ? Math.sin(a) / a : 1) * w } for (let i = 0; i < 2 * W; i++) t[i] /= s; H.push(t) }
  let h = new Float32Array(2 * W), p = 0;
  return x => { const b = new Float32Array(h.length + x.length); b.set(h); b.set(x, h.length); const o = new Float32Array(Math.ceil(b.length / k) + 2); let n = 0; for (let i = Math.floor(p); i + 2 * W <= b.length; p += k, i = Math.floor(p)) { const t = H[Math.round((p - i) * N)]; let s = 0; for (let j = 0; j < 2 * W; j++) s += b[i + j] * t[j]; o[n++] = s } const d = Math.min(Math.floor(p), b.length); h = b.slice(d); p -= d; return o.subarray(0, n) } }
const Mic = { ms: null, C: null, on: null, why: '', off: 0, echo: false,
  async open(echo = false) { // با اهالی حذف اکو لازم نیست و روشنش صدای بازی را در گوشی‌ها کم و خفه می‌کند؛ با آدم واقعی لازم است
    clearTimeout(this.off); if (this.ms?.getAudioTracks()[0]?.readyState === 'live' && this.C.state !== 'closed' && this.echo === echo) { if (this.C.state !== 'running') this.C.resume().catch(() => {}); return true }
    this.shut(); if (!navigator.mediaDevices?.getUserMedia) { this.why = 'none'; return false }
    session('play-and-record');
    try { this.ms = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: echo, noiseSuppression: true, autoGainControl: true, channelCount: 1 } }) } catch (e) { this.why = e.name === 'NotAllowedError' || e.name === 'SecurityError' ? 'no' : 'none'; session('playback'); return false }
    this.echo = echo; const C = this.C = new (window.AudioContext || window.webkitAudioContext)(), src = C.createMediaStreamSource(this.ms), z = C.createGain(); z.gain.value = 0; z.connect(C.destination); if (C.state !== 'running') C.resume().catch(() => {});
    const rs = to16k(C.sampleRate), take = x => { if (!this.on) return; const y = rs(x); let e = 0; for (const v of y) e += v * v; this.on(y, Math.sqrt(e / (y.length || 1))) }; let node;
    try { await C.audioWorklet.addModule('mic.js'); node = new AudioWorkletNode(C, 'mic', { numberOfInputs: 1, numberOfOutputs: 1, outputChannelCount: [1], channelCount: 1, channelCountMode: 'explicit' }); node.port.onmessage = e => take(e.data) }
    catch { node = C.createScriptProcessor(1024, 1, 1); node.onaudioprocess = e => take(e.inputBuffer.getChannelData(0).slice()) }
    src.connect(node); node.connect(z); this.node = node; ac(); return true },
  async warm(echo) { // اگر اجازه از قبل هست، میکروفون قبل از اولین فشار آماده باشد تا اول جمله نیفتد
    if (!ME.mic) return; try { if ((await navigator.permissions.query({ name: 'microphone' })).state === 'granted' && S) await this.open(echo) } catch {} },
  shut() { if (!this.ms) return; for (const t of this.ms.getTracks()) t.stop(); this.C.close().catch(() => {}); this.ms = this.C = this.on = null; session('playback'); ringer() },
  rest() { clearTimeout(this.off); this.off = setTimeout(() => { if (!S || S.kind === 'list') this.shut() }, 15000) } };
const Ear = { st: 'off', p: 0, w: null, n: 0, jobs: new Map,
  load() { if (this.w) return; this.st = 'load'; this.p = 0; const dead = () => { this.st = 'dead'; this.w?.terminate(); this.w = null; for (const r of this.jobs.values()) r({ none: 1, fail: 1 }); this.jobs.clear(); mui() };
    try { this.w = new Worker('gush/gush.js') } catch { return dead() } this.w.onerror = dead;
    this.w.onmessage = ({ data: m }) => { if (m.t === 'load') { this.p = Math.round(m.p * 100); mui() } else if (m.t === 'ready') { this.st = 'on'; mui() } else if (m.t === 'heard') { this.jobs.get(m.id)?.(m); this.jobs.delete(m.id) } else if (m.t === 'fail') { if (m.at === 'load') dead(); else if (m.id) { this.jobs.get(m.id)?.({ none: 1, fail: 1 }); this.jobs.delete(m.id) } } };
    this.w.postMessage({ t: 'load', base: new URL('gush/', location.href).href }) },
  start() { this.w?.postMessage({ t: 'start' }) }, pcm(d) { this.w?.postMessage({ t: 'pcm', d }) }, drop() { this.w?.postMessage({ t: 'drop' }) },
  end(want, vs) { return new Promise(r => { if (this.st !== 'on') return r({ none: 1 }); const id = ++this.n; this.jobs.set(id, r); this.w.postMessage({ t: 'end', id, want, vs }) }) } };

// ---- کدام جواب گفته شد؟
const toks = t => String(t).toLowerCase().replace(/[’`]/g, "'").replace(/[^a-z' ]+/g, ' ').trim().split(/\s+/).filter(Boolean);
const near1 = (a, b) => { if (a === b) return true; if (Math.min(a.length, b.length) < 4 || Math.abs(a.length - b.length) > 1) return false; let i = 0, j = 0, e = 0; while (i < a.length && j < b.length) { if (a[i] === b[j]) { i++; j++ } else { if (++e > 1) return false; if (a.length > b.length) i++; else if (b.length > a.length) j++; else { i++; j++ } } } return e + a.length - i + b.length - j <= 1 };
const SMALL = new Set("a an the to of in on is it's i i'm my me you your do can please it and".split(' '));
const cover = (want, got) => { let s = 0, n = 0; for (const w of want) { const v = SMALL.has(w) ? .4 : 1; n += v; if (got.some(g => near1(w, g))) s += v } return n ? s / n : 0 };
const top1 = h => h.s.reduce((b, v, i) => v > h.s[b] ? i : b, 0);
function which(h, A, soft) { // شماره‌ی جواب، یا -1 یعنی معلوم نشد
  const b = top1(h), gap = (h.s[b] - h.lp) / h.n[b]; if (gap > (soft ? -4.2 : -3.2)) return b;
  const T = toks(h.text), c = A.map(a => cover(toks(a), T)), k = c.reduce((m, v, i) => v > c[m] ? i : m, 0), r = Math.max(...c.filter((_, i) => i !== k)); return c[k] >= (soft ? .5 : .62) && c[k] - r >= .2 ? k : -1 }
const like = (a, b) => { let p = Array.from({ length: b.length + 1 }, (_, i) => i); for (let i = 1; i <= a.length; i++) { const q = [i]; for (let j = 1; j <= b.length; j++) q[j] = Math.min(q[j - 1] + 1, p[j] + 1, p[j - 1] + (a[i - 1] !== b[j - 1])); p = q } return 1 - p[b.length] / Math.max(a.length, b.length, 1) };
function rightWord(h, W) { // >=0 درست، -1 نزدیک، -2 چیز دیگر
  const b = top1(h), gap = (h.s[b] - h.lp) / h.n[b], T = toks(h.text), t = T.join(''), sure = h.lp > -2 && gap < -1.5 && ALL.has(t) && W.every(w => like(t, w) < .5); // با اطمینان یک کلمه‌ی دیگر شنیده شد
  if (!sure && (gap > -3 || h.s[b] > Math.max(...h.vs) && gap > -6)) return b; const k = W.findIndex(w => T.includes(w)); return k >= 0 ? k : !sure && gap > -3.4 || like(t, W[0]) >= .45 ? -1 : -2 }

// ================================================================ لغت‌ها: همان بانک بازی پس‌گردنی
const LV = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'مخلوط'], ALL = new Set; let BK = null;
const bank = () => BK ||= Promise.all([fetch('../pasgardani/index.html').then(r => { if (!r.ok) throw Error(r.status); return r.text() }), fetch('gush/nashenas.json').then(r => r.json()).catch(() => ({ no: [], as: {} }))]).then(([t, X]) => {
  const L = [], by = new Map, no = new Set(X.no); let l = 0, k = ''; for (const r of /<script type="text\/plain" id="bank">([\s\S]*?)<\/script>/.exec(t)[1].split('\n')) { if (!r || r[0] === '~') continue; if (r[0] === '#') { const p = r.slice(1).split(' '); l = LV.indexOf(p[0]); k = p[1]; continue } for (const p of r.split('|')) { const [w, m] = p.split(':'), o = { w, m, l, k, as: X.as[w] || [] }; L.push(o); ALL.add(w); by.set(m, [...(by.get(m) || []), w]) } }
  return { all: L, ok: L.filter(o => !no.has(o.w)), by } }).catch(e => { BK = null; throw e });
async function deal(n) { const B = await bank(), P0 = B.ok.filter(o => ME.lv > 5 || o.l === ME.lv), seen = new Set(ME.seen), fresh = P0.filter(o => !seen.has(o.w)), F = fresh.length > n * 3 ? fresh : P0, out = [], old = P0.filter(o => ME.miss.includes(o.w)); if (n > 2 && old.length) out.push(any(old)); while (out.length < n) { const o = any(F); if (!out.includes(o)) out.push(o) } for (const o of out) o.alt = B.by.get(o.m).filter(w => w !== o.w); return out.sort(() => Math.random() - .5) }
async function decoys(o, n) { const B = await bank(), D = []; while (D.length < n) { const d = any(B.all); if (d.w !== o.w && !o.alt.includes(d.w) && !D.includes(d.w)) D.push(d.w) } return D }

// ================================================================ شهر و آدم‌ها
let M = 'load', S = null, Net = null; const mode = m => { M = m; document.body.dataset.m = m };
const city = City.init($('#c')), scene = city.scene, FLAT = !city.R;
const SHIRT = ['#ff5a4f', '#0e8c7f', '#8257d8', '#ffc531', '#58b7e8', '#ff7fa5', '#fffaf2', '#2b2f77'], PANT = ['#2b2f77', '#3b2f4a', '#ffc531', '#2b2f77', '#fffaf2', '#5a57c8', '#ff7fa5', '#58b7e8'], HATK = ['', ...Object.keys(City.HATS)], NEXT = [4, 6, 7, 8];
const look = l => ({ s: l[0], k: l[1], kc: l[2], t: SHIRT[l[3]], p: PANT[l[3]], h: HATK[l[4]] || null });
const put = o => { o.man.g.position.set(o.x, G(o.x, o.z) + (o.man.g.userData.lift || 0), o.z); o.man.g.rotation.y = o.ry };
const face = (o, a, dt, k = 7) => { o.ry = turn(o.ry + turn(a - o.ry) * ease(dt, k)) }, dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
const P = { x: 0, z: 11.6, ry: 0, v: 0, man: null, go: null, ph: 0 };
function dress(spin) { P.man?.free(); P.man = City.person(look(ME.l)); scene.add(P.man.g); put(P); if (spin && !calm) P.spin = 1 }
const PL = { mia: 'کافه', bruno: 'نونوایی', rosa: 'میوه‌فروشی', page: 'کتاب‌فروشی', olive: 'هتل', nora: 'مطب', kiko: 'رادیو', finn: 'سکان', dot: 'پارک', gus: 'ته شهر' };
const folk = AHALI.map((a, i) => { const s = City.spots[a.id], o = { ...a, kind: 'bot', no: i + 1, seda: a.id, x: s.x, z: s.z, ry: s.ry, ry0: s.ry, man: City.person(City.LOOKS[a.id]) }; put(o); scene.add(o.man.g); City.solids.push({ x: s.x, z: s.z, r: .4 }); return o }), who = id => folk.find(o => o.id === id);
const rov = ['rosa', 'kiko', 'nora', 'bruno', 'olive'].map((v, i) => { const a = i * 1.26 + .5, o = { kind: 'rov', id: 'r' + i, name: 'رهگذر', job: 'یه لغت ازت می‌پرسه', seda: v, x: Math.sin(a) * 19, z: Math.cos(a) * 19, ry: 0, v: 0, rest: i, to: null, man: City.person({ s: [1, 2, 3, 0, 2][i], k: [4, 1, 0, 5, 4][i], kc: [1, 4, 1, 2, 0][i], t: ['#58b7e8', '#ffc531', '#8257d8', '#5cc26f', '#ff7fa5'][i], p: ['#fffaf2', '#2b2f77', '#ffc531', '#4a3a2c', '#2b2f77'][i], h: [null, 'beret', null, null, 'straw'][i] }) }; City.push(o); put(o); scene.add(o.man.g); return o });
const peers = new Map, cat = { kind: 'cat', name: 'Pickle', x: 0, z: 0, ry: 0, on: false, man: null };
function badges() { for (const o of folk) { const k = ME.done.includes(o.id) ? 'abc' : '...'; if (o.bk === k) continue; if (o.badge) { o.badge.material.map.dispose(); o.man.g.remove(o.badge) } o.bk = k; o.badge = City.badge(k === 'abc' ? '#0b7a6f' : '#f0453a', k); o.badge.position.y = o.id === 'finn' || o.id === 'bruno' ? 3.05 : 2.85; o.man.g.add(o.badge) } for (const o of rov) if (!o.badge) { o.badge = City.badge('#2b2f77', '?'); o.badge.position.y = 2.95; o.badge.visible = false; o.man.g.add(o.badge) } }
const arrow = City.arrow(); arrow.visible = false; scene.add(arrow);
const ring = new THREE.Mesh(new THREE.RingGeometry(.42, .6, 28), new THREE.MeshBasicMaterial({ color: '#fffaf2', transparent: true, opacity: 0, depthWrite: false })); ring.rotation.x = -Math.PI / 2; scene.add(ring);
let goal = null; // فلش زرد به کجا اشاره کند

// رفتن به یک نقطه، با دور زدن ساختمان‌ها
function toward(o, tx, tz, v, dt) {
  const dx = tx - o.x, dz = tz - o.z, d = Math.hypot(dx, dz); if (d < .22) { o.v = 0; return true }
  let a = Math.atan2(dx, dz), hit = null, hd = 1e9; const ux = dx / d, uz = dz / d;
  for (const s of City.solids) { const sx = s.x - o.x, sz = s.z - o.z, D = Math.hypot(sx, sz), R = s.r + .56; if (D > R + 7) continue; if (Math.hypot(tx - s.x, tz - s.z) < R - .1) { if (D < R + .2) { o.v = 0; return true } continue } const al = sx * ux + sz * uz; if (al < 0 || al > d + R * .3 || Math.abs(sx * uz - sz * ux) > R - .03) continue; if (D - R < hd) { hd = D - R; hit = [Math.atan2(sx, sz), Math.asin(Math.min(1, R / D))] } }
  const t = now(); if (hit) { const e = turn(a - hit[0]); if (!o.side || t > (o.sideT || 0)) o.side = e >= 0 ? 1 : -1; o.sideT = t + 700; a = hit[0] + o.side * (hit[1] + .05) } else if (t > (o.sideT || 0)) o.side = 0;
  const px = o.x, pz = o.z; face(o, a, dt, 11); o.x += Math.sin(a) * v * dt; o.z += Math.cos(a) * v * dt; City.push(o); o.v = v;
  o.jam = (o.jam || 0) + dt; if (Math.hypot(o.x - px, o.z - pz) > v * dt * .35) o.jam = 0; if (o.jam > 1) { o.jam = 0; o.side = -(o.side || 1); o.sideT = t + 1400; o.jams = (o.jams || 0) + 1; if (o.jams > 4) { o.jams = 0; o.v = 0; return true } } return false }

const keys = new Set; let pt = null, two = null;
function walkMe(dt) {
  if (P.spin) { P.spin = Math.max(0, P.spin - dt * 1.7); P.ry = P.spin * TAU }
  let sx = 0, sy = 0; const free = M === 'walk';
  if (free && pt?.drag) { sx = (pt.x - pt.x0) / 52; sy = (pt.y - pt.y0) / 52 } else if (free && keys.size) { sx = keys.has('r') - keys.has('l'); sy = keys.has('d') - keys.has('u') }
  const m = Math.min(1, Math.hypot(sx, sy)); P.v = 0;
  if (m > .12) { const q = Math.hypot(sx, sy); sx /= q; sy /= q; P.go = null; const s = Math.sin(V.yaw), c = Math.cos(V.yaw), dx = s * sy + c * sx, dz = c * sy - s * sx; P.v = 6.4 * Math.min(1, m * 1.15); P.x += dx * P.v * dt; P.z += dz * P.v * dt; City.push(P); face(P, Math.atan2(dx, dz), dt, 12); V.yaw = turn(V.yaw - sx * m * dt * (keys.size && !pt ? 1.9 : 1.55)); P.moved = (P.moved || 0) + P.v * dt }
  else if (P.go) { const g = P.go; if (toward(P, g.x, g.z, g.v || 6.2, dt)) { P.go = null; P.v = 0; g.then?.() } else { P.moved = (P.moved || 0) + P.v * dt; if (free && !g.still) V.yaw = turn(V.yaw + turn(P.ry + Math.PI - V.yaw) * ease(dt, .9)) } }
  else if (S?.at && !P.spin) face(P, Math.atan2(S.at.x - P.x, S.at.z - P.z), dt);
  put(P); P.man.tick(dt, P.v); if (P.v > 1 && (P.ph += dt * P.v * .52) > 1) { P.ph = 0; sfx.step() }
}
function clearView() { // وقت حرف زدن هر کی جلوی دوربین است محو می‌شود
  const t = V.m === 'talk' && S?.at ? S.at : null, cx = V.p.x, cz = V.p.z; for (const o of [P, ...folk, ...rov, ...peers.values(), ...(cat.on ? [cat] : [])]) { let v = true; if (t && o !== t) { const dx = t.x - cx, dz = t.z - cz, L = Math.hypot(dx, dz) || 1, ax = o.x - cx, az = o.z - cz, al = (ax * dx + az * dz) / L, of = Math.abs(ax * dz - az * dx) / L; v = !(o === P && innerHeight > innerWidth || Math.hypot(ax, az) < 1.7 || al > 0 && al < L && of < (o === P ? .5 : 1.05)) } o.man.g.visible = v } }
function others(dt) {
  for (const o of folk) { const d = dist(o, P), on = S?.at === o; if (on || d < 9 && M === 'walk' && o.id !== 'gus') face(o, Math.atan2(P.x - o.x, P.z - o.z) + (on ? (S.sideC || 0) * (innerHeight > innerWidth ? .72 : .4) : 0), dt, 4); else face(o, o.ry0, dt, 2); if (d < 8 && !o.hi && M === 'walk') { o.hi = 1; o.man.st.wave = 1.7 } if (d > 20) o.hi = 0; put(o); o.man.tick(dt); if (o.badge) { o.badge.visible = !S; o.badge.position.y += ((o === goal ? 3.15 + Math.sin(now() / 170) * .14 : 2.9) - o.badge.position.y) * ease(dt, 6) } }
  for (const o of rov) { const on = S?.at === o; o.v = 0; o.badge && (o.badge.visible = o.ask && !S);
    if (on) face(o, Math.atan2(P.x - o.x, P.z - o.z), dt); else if (o.ask) { if (dist(o, P) < 2.5) { face(o, Math.atan2(P.x - o.x, P.z - o.z), dt); if (M === 'walk' && !S) quick(o) } else if (toward(o, P.x, P.z, 5.4, dt) || now() > o.ask) o.ask = 0 }
    else if (o.to) { if (toward(o, o.to.x, o.to.z, 2.1, dt)) { o.to = null; o.rest = 2 + Math.random() * 6 } } else if ((o.rest -= dt) < 0) { const q = any(City.plates), a = Math.random() * TAU, t = { x: q.x + Math.sin(a) * 9.6, z: q.z + Math.cos(a) * 9.6 }; City.push(t, .8); o.to = t }
    put(o); o.man.tick(dt, o.v) }
  for (const o of peers.values()) { const a = Math.min(1.3, (now() - o.t) / 1000), tx = o.d.p[0] + o.d.p[3] * a, tz = o.d.p[1] + o.d.p[4] * a, x0 = o.x, z0 = o.z, k = ease(dt, 7); o.x += (tx - o.x) * k; o.z += (tz - o.z) * k; const v = Math.hypot(o.x - x0, o.z - z0) / dt; if (S?.at === o) face(o, Math.atan2(P.x - o.x, P.z - o.z), dt); else face(o, v > .6 ? Math.atan2(o.x - x0, o.z - z0) : o.d.p[2], dt, 9); o.tag.visible = M === 'walk'; put(o); o.man.tick(dt, v > .25 ? v : 0) }
  if (cat.on) { if (ME.cat === 2) { const b = { x: P.x - Math.sin(P.ry) * 1.5 + Math.cos(P.ry) * .5, z: P.z - Math.cos(P.ry) * 1.5 - Math.sin(P.ry) * .5 }; cat.v = 0; if (dist(cat, b) > .7) toward(cat, b.x, b.z, clamp(dist(cat, b) * 2.2, 2, 7), dt) } else cat.v = 0; cat.man.g.position.set(cat.x, G(cat.x, cat.z), cat.z); cat.man.g.rotation.y = cat.ry; cat.man.tick(dt, cat.v || 0) }
  const show = goal && M === 'walk' && !S && dist(goal, P) > 5.5; arrow.visible = !!show; if (show) { const a = Math.atan2(goal.x - P.x, goal.z - P.z), r = 1.75 + Math.sin(now() / 200) * .14; arrow.position.set(P.x + Math.sin(a) * r, G(P.x, P.z) + .42, P.z + Math.cos(a) * r); arrow.rotation.y = a }
  if (ring.material.opacity > 0) { ring.material.opacity -= dt * 1.6; ring.scale.setScalar(1 + (1 - ring.material.opacity) * .5) }
}

// ================================================================ دوربین
const V = { yaw: 0, q: 1, off: 0, offT: 0, m: 'fly', t: 0, p: new V3(-96, 40, -142), a: new V3(-8, -10, -38), f: 46, snap: true };
const FLY = new THREE.CatmullRomCurve3([[-96, 40, -142], [-66, 38, -84], [-34, 27, -18], [-9, 11, 25], [.7, 6, 18]].map(p => new V3(...p))), LOOK = new THREE.CatmullRomCurve3([[-8, -10, -38], [-4, -4, -26], [0, 3, -8], [0, 6, 0], [0, 6.4, 6]].map(p => new V3(...p)));
const pt3 = new V3, at3 = new V3;
function shoot(dt) {
  const w = innerWidth, h = innerHeight, tall = h > w; let k = 6, f = tall ? 62 : 47, fog = 0;
  if (V.m === 'fly') { V.t = Math.min(1, V.t + dt / V.len); const e = V.t < .5 ? 2 * V.t * V.t : 1 - (2 - 2 * V.t) ** 2 / 2; FLY.getPoint(e, pt3); LOOK.getPoint(e, at3); if (tall) pt3.addScaledVector(pt3.clone().sub(at3), .55 * (1 - e)); f = 46 + (f - 46) * e; k = 99; fog = 1 - e; if (V.t >= 1) { V.m = 'face'; first() } }
  else if (V.m === 'face') { const y = G(P.x, P.z); pt3.set(P.x + .7, y + 1.75, P.z + 5.6); at3.set(P.x, y + 1.25, P.z); f = tall ? 48 : 34; k = 3.2 }
  else if (V.m === 'talk' && S?.at) { const o = S.at, g = G(o.x, o.z), a = Math.atan2(P.x - o.x, P.z - o.z), z = o.man.look?.z || 1, b = a + (S.sideC || .8); f = tall ? 58 : 42; const r = clamp(2.35 / (2 * Math.tan(f * Math.PI / 360) * Math.max(.25, 1 - V.offT * 2 / h)), 3.6, 6); pt3.set(o.x + Math.sin(b) * r, g + 1.5 + r * .16, o.z + Math.cos(b) * r); at3.set(o.x + Math.sin(a) * .3, g + 1.5 * z + (o.man.g.userData.lift || 0), o.z + Math.cos(a) * .3); k = 4.2 }
  else { const D = tall ? 9.4 : 8.6, sn = Math.sin(V.yaw), cs = Math.cos(V.yaw), g = G(P.x, P.z); let q = 1; for (const s of City.solids) if (s.r > 2.2) { const ex = s.x - P.x, ez = s.z - P.z, al = ex * sn + ez * cs, of = Math.abs(ex * cs - ez * sn), R = s.r + .6; if (al > 0 && of < R) { const t = al - Math.sqrt(R * R - of * of); if (t < D) q = Math.min(q, Math.max(.2, t / D)) } } V.q += (q - V.q) * ease(dt, q < V.q ? 10 : 2.2); const d = D * V.q; pt3.set(P.x + sn * d, Math.max(g + 2.5 + 2.9 * V.q, G(P.x + sn * d, P.z + cs * d) + 1.2), P.z + cs * d); at3.set(P.x - sn * 1.9, g + 1.75, P.z - cs * 1.9); k = V.soft > 0 ? 3.4 : 11; V.soft = Math.max(0, (V.soft || 0) - dt) }
  if (V.snap) { V.p.copy(pt3); V.a.copy(at3); V.f = f; V.snap = false } else { const e = ease(dt, k); V.p.lerp(pt3, e); V.a.lerp(at3, e); V.f += (f - V.f) * e }
  V.off += (V.offT - V.off) * ease(dt, 6); V.side = (V.side || 0) + ((V.sideT || 0) - (V.side || 0)) * ease(dt, 6); const c = city.cam; c.position.copy(V.p); c.lookAt(V.a); c.fov = V.f; c.aspect = w / h; c.setViewOffset(w, h, V.side, V.off, w, h); scene.fog.near = 60 + 110 * fog; scene.fog.far = 260 + 300 * fog;
}
let px = Math.min(devicePixelRatio || 1, 2), slow = 0, seenF = 0;
function size() { if (!city.R) return; city.R.setPixelRatio(px); city.R.setSize(innerWidth, innerHeight, false) }
function pace(ms) { if (ms > 100) return; slow += (ms - slow) * .04; if (++seenF > 90 && slow > 27 && px > .9) { px = Math.max(.9, px * .84); seenF = 20; slow = 18; size() } } // گوشی کند: تصویر ریزتر حساب می‌شود
let last = 0; function step(dt) { walkMe(dt); others(dt); Say.tick(); shoot(dt); clearView(); city.tick(dt) }
function loop(t) { requestAnimationFrame(loop); const ms = t - last; if (ms < (M === 'list' ? 60 : 14)) return; last = t; if (document.hidden) return; step(Math.min(.05, ms / 1000)); city.render(); pace(ms) }

// ================================================================ لمس و کلید
const cv = $('#c'), stick = $('#stick');
cv.addEventListener('pointerdown', e => { if (M === 'load') { V.len = .7; return } if (M !== 'walk') return; ac(); try { cv.setPointerCapture(e.pointerId) } catch {} if (!pt) pt = { id: e.pointerId, x0: e.clientX, y0: e.clientY, x: e.clientX, y: e.clientY, t: now(), drag: false }; else if (!two) two = { id: e.pointerId, x: e.clientX } });
cv.addEventListener('pointermove', e => {
  if (two?.id === e.pointerId) { V.yaw = turn(V.yaw - (e.clientX - two.x) * .008); two.x = e.clientX; return } if (pt?.id !== e.pointerId) return; pt.x = e.clientX; pt.y = e.clientY; let dx = pt.x - pt.x0, dy = pt.y - pt.y0; const d = Math.hypot(dx, dy); if (!pt.drag && d > 9) { pt.drag = true; stick.hidden = false } if (!pt.drag) return;
  if (d > 74) { pt.x0 += dx * (1 - 74 / d); pt.y0 += dy * (1 - 74 / d); dx = pt.x - pt.x0; dy = pt.y - pt.y0 } const q = Math.min(1, 50 / Math.hypot(dx, dy)); stick.style.left = pt.x0 + 'px'; stick.style.top = pt.y0 + 'px'; stick.firstElementChild.style.transform = `translate(${dx * q}px,${dy * q}px)` });
const lift0 = e => { if (two?.id === e.pointerId) { two = null; return } if (pt?.id !== e.pointerId) return; const p = pt; pt = null; stick.hidden = true; if (e.type === 'pointerup' && !p.drag && now() - p.t < 450 && M === 'walk') tapAt(p.x, p.y) };
for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) cv.addEventListener(t, lift0);
addEventListener('contextmenu', e => { if (e.target.tagName !== 'INPUT') e.preventDefault() });
const KM = { ArrowUp: 'u', ArrowDown: 'd', ArrowLeft: 'l', ArrowRight: 'r', KeyW: 'u', KeyS: 'd', KeyA: 'l', KeyD: 'r' };
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; if (KM[e.code] && M === 'walk') { keys.add(KM[e.code]); e.preventDefault() } else if (e.code === 'Space' && S && !e.repeat && document.activeElement !== $('#mic') && document.activeElement?.tagName !== 'BUTTON') { e.preventDefault(); press() } else if (e.code === 'Enter' && M === 'walk' && document.activeElement?.tagName !== 'BUTTON') $('#near').click(); else if (e.code === 'Escape') { if (!$('#list').hidden) closeList(); else if (S) $('#leave').click() } });
addEventListener('keyup', e => { keys.delete(KM[e.code]); if (e.code === 'Space' && S && document.activeElement !== $('#mic')) lift() }); addEventListener('blur', () => keys.clear());
const scr = o => { const v = pt3.set(o.x, G(o.x, o.z) + 1.4, o.z).project(city.cam); return v.z < 1 ? [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight] : null };
function tapAt(x, y) {
  let b = null, bd = 52; for (const o of [...folk, ...rov, ...peers.values(), ...(cat.on ? [cat] : [])]) { if (dist(o, P) > 45) continue; const s = scr(o); if (!s) continue; const d = Math.hypot(s[0] - x, s[1] - y); if (d < bd) { bd = d; b = o } } if (b) return go(b);
  const d = at3.set(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2, .5).unproject(city.cam).sub(city.cam.position).normalize(), o = city.cam.position; for (let t = 2; t < 110; t += .35) { const X = o.x + d.x * t, Z = o.z + d.z * t; if (o.y + d.y * t <= G(X, Z)) { if (!City.inside(X, Z, .95)) return; const g = City.push({ x: X, z: Z }); P.go = g; ring.position.set(g.x, G(g.x, g.z) + .06, g.z); ring.material.opacity = 1; ring.scale.setScalar(1); return } } }
function beside(o, r = 2.15) { // جای ایستادن روبه‌روی کسی
  let a = Math.atan2(P.x - o.x, P.z - o.z); if (o.ry0 !== undefined) a = o.ry0 + clamp(turn(a - o.ry0), -.9, .9); return City.push({ x: o.x + Math.sin(a) * r, z: o.z + Math.cos(a) * r }) }
function go(o) { const act = () => { if (o.kind === 'bot') visit(o); else if (o.kind === 'rov') quick(o); else if (o.kind === 'cat') pet(); else if (o.kind === 'peer') invite(o) }; if (o.kind === 'rov') { o.to = null; o.rest = 9 } if (dist(o, P) < 3.6) act(); else P.go = { ...beside(o), then: act } }

// ================================================================ نوشته‌ها و دکمه‌های روی شهر
let tt = 0; const toast = (t, ms = 2600) => { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), ms) };
const paint = () => { $('#coinN').textContent = fa(ME.coins); $('#bookN').textContent = fa(ME.done.length) + ' مهر از ' + fa(10); $('#snd').classList.toggle('mute', ME.mute) };
function pay(n, from) { // سکه‌ها می‌پرند بالا
  if (!n) return; ME.coins += n; save(); const a = (from || $('#mic')).getBoundingClientRect(), b = $('#coins').getBoundingClientRect(); for (let i = 0; i < Math.min(n, 6); i++) { sfx.coin(i); if (calm) continue; const e = el('div', 'fly'); e.style.left = a.left + Math.min(60, a.width / 2) + 'px'; e.style.top = a.top + a.height / 2 - 11 + 'px'; document.body.append(e); e.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${(b.left - a.left) * .4 + 30}px,${(b.top - a.top) * .7 - 40}px) scale(1.25)`, opacity: 1, offset: .55 }, { transform: `translate(${b.left + 8 - a.left - Math.min(60, a.width / 2)}px,${b.top + 12 - a.top - a.height / 2 + 11}px) scale(.8)`, opacity: 1 }], { duration: 620, delay: i * 90, easing: 'cubic-bezier(.4,0,.5,1)', fill: 'both' }).onfinish = () => { e.remove(); $('#coins').classList.remove('jump'); void $('#coins').offsetWidth; $('#coins').classList.add('jump') } } paint() }
let nr = null, tip0 = 0;
function hud() { // هر چند لحظه: کی نزدیک است؟
  if (M !== 'walk') return; nr = null; if (!S) { let bd = 9; const L = [...(cat.on && ME.cat === 1 ? [[cat, 4]] : []), ...folk.map(o => [o, 4.6]), ...[...peers.values()].map(o => [o, 4.6]), ...rov.map(o => [o, 3])]; for (const [o, r] of L) { const d = dist(o, P); if (d < r && d - r < bd) { bd = d - r - (o.kind === 'bot' ? 1 : 0); nr = o } } }
  const b = $('#near'), k = nr ? nr.kind + nr.name + (nr.d?.s ?? '') + (nr.d?.o ?? '') : ''; if (b.dataset.k !== k) { b.dataset.k = k; b.hidden = !nr; if (nr) { b.style.animation = 'none'; void b.offsetWidth; b.style.animation = ''; b.replaceChildren(...(nr.kind === 'cat' ? ['بیا پیکل!'] : nr.kind === 'rov' ? ['بذار یه لغت ازت بپرسه'] : [nr.kind === 'peer' && nr.d.s === 2 ? '' : 'حرف زدن با ', el('bdi', '', nr.name), nr.kind === 'peer' && nr.d.s === 2 ? ' داره حرف می‌زنه' : ''])) } }
  $('#book').hidden = !!S; const T = $('#tip'); if (!S && !P.moved) { T.hidden = false; T.textContent = matchMedia('(pointer:coarse)').matches ? 'انگشتت رو روی شهر بکش تا راه بری' : 'با کلیدهای جهت یا کشیدن موس راه برو'; tip0 = 0 } else if (!S && goal && P.moved < 26 && !ME.done.length) { T.hidden = false; T.textContent = 'فلش زرد رو بگیر؛ ' + goal.name + ' منتظرته' } else T.hidden = true; if (nr) T.hidden = true;
}
$('#near').onclick = () => { ac(); if (nr) go(nr) };
$('#snd').onclick = () => { ac(); ME.mute = !ME.mute; save(); out.gain.setTargetAtTime(ME.mute ? 0 : 1, AC.currentTime, .02); paint(); if (!ME.mute) sfx.pop() };
$('#coins').onclick = () => openBook(1); $('#book').onclick = () => openBook(); $('#who').onclick = () => openWho();

// ================================================================ برگه‌ی گفت‌وگو
const DEAD = Symbol('dead'), body = $('#body'), mic = $('#mic');
function sit(kind, o, more) { // شروع یک گفت‌وگو؛ با بستنش هر انتظاری تمام می‌شود
  S?.close(); const s = S = { kind, at: o, live: true, want: null, res: null, tok: 0, h: '', tap: sit.tap || false, ...more }; const dead = new Promise(r => s.kill = r);
  s.w = p => Promise.race([p, dead]).then(v => { if (!s.live) throw DEAD; return v });
  s.hear = q => { const t = ++s.tok; s.want = q; mui(); return s.w(new Promise(r => { s.res = v => { if (t !== s.tok) return; s.tok++; s.want = null; mui(); r(v) } })) };
  s.hint = t => { s.h = t; mui() }; s.line = (e, f, k) => { $('#tEn').textContent = e; $('#tFa').textContent = f || ''; $('#line').hidden = !e; s.k = k; $('#again').hidden = !k };
  s.close = () => { if (!s.live) return; s.live = false; s.tok++; S = null; stopRec(); s.kill(); s.bye?.(); $('#talk').hidden = true; body.replaceChildren(); V.offT = V.sideT = 0; V.soft = 1; if (kind !== 'quick') { V.m = 'walk'; V.yaw = turn(Math.atan2(V.p.x - P.x, V.p.z - P.z)); mode('walk') } mood(1); Mic.rest(); hud(); tell(1); if (Net) crowd() };
  $('#tName').textContent = o.kind === 'rov' ? 'رهگذر' : o.name; $('#tJob').textContent = o.kind === 'bot' ? o.job : ''; $('#talk').hidden = false; $('#foot').hidden = false; $('#near').hidden = true; $('#near').dataset.k = ''; body.replaceChildren(); s.line(''); $('#toast').classList.remove('on'); mood(0); mui();
  if (kind !== 'quick') { mode('talk'); P.go = { ...beside(o), v: 5, still: 1 }; const a = Math.atan2(P.x - o.x, P.z - o.z); s.sideC = turn(Math.atan2(V.p.x - o.x, V.p.z - o.z) - a) >= 0 ? .8 : -.8; V.m = 'talk' } Ear.load(); Mic.warm(kind === 'real'); tell(1); return s }
const flat = () => innerHeight < 480 && innerWidth > 640; // گوشی خوابیده: برگه می‌رود کنار صفحه
function room() { const e = M === 'start' ? $('#start') : $('#talk'), v = !e.hidden && (M === 'start' || S), f = flat(); V.offT = v && !f ? e.offsetHeight * (M === 'walk' ? .36 : .5) : 0; V.sideT = v && f ? e.offsetWidth / 2 : 0 } // شهر وسط جای خالی دیده شود
const RO = new ResizeObserver(room); RO.observe($('#talk')); RO.observe($('#start'));
$('#leave').onclick = () => { const s = S; if (!s) return; const o = s.at; s.close(); if (o.kind === 'bot' && s.kind === 'talk') voice(o, 'bye') };
$('#again').onclick = () => { if (S?.k) { ac(); S.k.w ? Say.play(wordClip(S.k.w), S.at.man) : voice(S.at, S.k) } };

// ---- دکمه‌ی میکروفون: نگه دار و بگو، یا یک بار بزن و بگو
let rs = 'idle', held = false, latched = false, rt0 = 0, spoke = 0, hush = 0, flo = .02;
function mui() { // حال دکمه و نوشته‌ی بالایش
  if (!S) return; const real = S.kind === 'real'; let d = 'ready', h = S.h;
  if (rs === 'rec') { d = 'rec'; h = latched ? 'بگو؛ تموم که شد خودم می‌فهمم' : 'گوشم با توئه. حرفت که تموم شد ول کن' } else if (rs === 'think') { d = 'think'; h = h || ' ' } else if (rs === 'open') { d = 'think'; h = 'اجازه‌ی میکروفون رو بده' }
  else if (real) { d = S.T.st === 'on' ? 'ready' : 'wait' } else if (S.tap) { d = 'wait' } else if (Ear.st === 'load') { d = 'load'; mic.style.setProperty('--p', Ear.p); h = 'گوشم داره باز می‌شه، ' + fa(Math.min(99, Ear.p)) + '٪' } else if (Ear.st === 'dead') { d = 'wait'; h = 'گوش شهر باز نشد. اینترنتت رو چک کن و دوباره بزن.' } else if (!S.want) d = 'wait';
  mic.dataset.s = d; $('#hint').textContent = h || ' '; const w = S.want, a = $('#alt'), k = $('#skip'); a.hidden = real || !w && !S.tap; a.textContent = S.tap ? 'می‌خوام خودم حرف بزنم' : 'الان نمی‌تونم حرف بزنم'; k.hidden = !w?.skip; if (w?.skip) k.textContent = w.skip }
const recv = { start() { Ear.start() }, pcm(x) { Ear.pcm(x) }, drop() { Ear.drop() }, end() { const s = S, w = s.want, t = s.tok; if (!w) { rs = 'idle'; return mui() } Ear.end(w.want, w.vs).then(h => { rs = 'idle'; if (S === s && s.tok === t && s.res) s.res(h); else mui() }) } };
async function press() {
  if (rs === 'rec') { if (latched) finish(); return } if (rs !== 'idle' || !S) return; ac(); const s = S, real = s.kind === 'real';
  if (real ? s.T.st !== 'on' : false) return; if (!real) { if (s.tap) { sit.tap = s.tap = false; s.retap?.(); s.hint(''); } if (Ear.st === 'dead') { Ear.load(); return mui() } }
  held = true; latched = false; const t = now(), fresh = !Mic.ms; rs = 'open'; if (fresh) mui(); if (!real) Say.stop(); const ok = await Mic.open(real); if (S !== s) { rs = 'idle'; return } if (!ok) { rs = 'idle'; mui(); return micHelp() } if (!ME.mic) { ME.mic = true; save(); $('.note')?.remove() }
  if (!real && (Ear.st !== 'on' || !s.want)) { rs = 'idle'; return mui() } if (!held && now() - t > 600) { rs = 'idle'; s.hint('حالا نگه دار و بگو'); return }
  latched = !held; rs = 'rec'; rt0 = now(); spoke = hush = 0; flo = .02; const H = real ? s.H : recv; H.start(); let lv = 0;
  Mic.on = (x, e) => { if (rs !== 'rec' && rs !== 'think') return; H.pcm(x.slice()); lv = Math.max(lv * .82, Math.min(1, e * 8)); mic.style.setProperty('--l', rs === 'rec' ? lv.toFixed(2) : 0); if (rs !== 'rec') return; const ms = x.length / 16; flo = Math.min(flo * 1.004 + 1e-5, Math.max(e, .0008)); if (e > Math.max(.011, flo * 3.4)) { spoke += ms; hush = 0 } else hush += ms; const T = now() - rt0; if (T > (s.want?.max || s.max || 9) * 1000 || latched && (spoke > 140 && hush > 1050 || spoke <= 140 && T > 6000)) finish() }; mui() }
function finish() { if (rs !== 'rec') return; rs = 'think'; mui(); const s = S; setTimeout(() => { Mic.on = null; mic.style.setProperty('--l', 0); if (S === s && s) (s.kind === 'real' ? s.H : recv).end(); else rs = 'idle' }, 230) }
function lift() { held = false; if (rs !== 'rec' || latched) return; if (now() - rt0 < 380) { latched = true; mui() } else finish() }
function stopRec() { if (rs === 'rec' || rs === 'think') { Mic.on = null; Ear.drop() } rs = 'idle'; held = latched = false; mic.style.setProperty('--l', 0); Say.stop() }
mic.addEventListener('pointerdown', e => { e.preventDefault(); try { mic.setPointerCapture(e.pointerId) } catch {} press() }); for (const t of ['pointerup', 'pointercancel']) mic.addEventListener(t, lift);
mic.addEventListener('keydown', e => { if ((e.code === 'Space' || e.code === 'Enter') && !e.repeat) { e.preventDefault(); press() } }); mic.addEventListener('keyup', e => { if (e.code === 'Space' || e.code === 'Enter') lift() });
$('#alt').onclick = () => { if (!S) return; ac(); sit.tap = S.tap = !S.tap; S.retap?.(); S.hint(S.tap ? 'با لمس جواب بده. سکه فقط برای حرف زدنه.' : 'نگه دار و بگو'); }; $('#skip').onclick = () => { ac(); S?.res?.({ skip: 1 }) };
async function micHelp() {
  const L = location.href.split('#')[0]; let t = 'میکروفون بسته‌ست', p = 'کنار آدرس بالای صفحه رو بزن، اجازه‌ی میکروفون (Microphone) رو باز کن و صفحه رو دوباره باز کن.', B = ['باشه، فعلاً با لمس جواب می‌دم'];
  if (Mic.why === 'none' && !INAPP) p = 'این مرورگر میکروفونی پیدا نکرد. بازی رو تو کروم یا سافاری باز کن.';
  if (INAPP) { t = 'این‌جا میکروفون کار نمی‌کنه'; p = DROID ? 'مرورگر داخل این برنامه نمی‌ذاره صدات رو بشنوم. بازی رو تو کروم باز کن.' : 'مرورگر داخل این برنامه نمی‌ذاره صدات رو بشنوم. دکمه‌ی ⋯ رو بزن و گزینه‌ی Open in browser رو انتخاب کن، یا لینک رو کپی کن و تو سافاری باز کن.'; B = [DROID ? 'باز کردن تو کروم' : 'کپی لینک', ...B] }
  const i = await ask(t, [p], B); if (INAPP && i === 0) { if (DROID) location.href = 'intent://' + L.replace(/^https?:\/\//, '') + '#Intent;scheme=https;package=com.android.chrome;end'; else { try { await navigator.clipboard.writeText(L); toast('لینک کپی شد. تو سافاری بازش کن.') } catch { toast(L, 6000) } } } else if (S && S.kind !== 'real') { sit.tap = S.tap = true; S.retap?.(); S.hint('با لمس جواب بده. سکه فقط برای حرف زدنه.') } }
function ask(t, P0, B) { const d = $('#ask'); if (ask.off) ask.off(-1); return new Promise(r => { ask.off = i => { ask.off = null; d.hidden = true; d.replaceChildren(); r(i) }; const b = el('div', 'sheet'), q = el('div', 'bt'); b.append(el('h2', '', t), ...P0.map(x => el('p', '', x)), q); B.forEach((x, i) => { const k = el('button', 'go' + (i ? ' c' : ''), x); k.onclick = () => { ac(); ask.off?.(i) }; q.append(k) }); d.replaceChildren(b); d.hidden = false; q.firstChild.focus({ preventScroll: true }) }) }

// ================================================================ گفت‌وگو با اهالی
const press3 = (s, L) => { const m = el('div', 'menu'); body.append(m); $('#foot').hidden = true; return new Promise(r => L.forEach(([t, v], i) => { const b = el('button', 'go' + (i ? ' c' : ''), t); b.onclick = () => { ac(); sfx.pop(); m.remove(); $('#foot').hidden = false; r(v) }; m.append(b) })) };
async function visit(o) {
  if (S?.kind === 'talk' && S.at === o) return; ac(); const s = sit('talk', o); if (goal === o) goal = null; count('dast'); let silent = false;
  try {
    let k = 'talk'; if (o.clue && ME.cat === 1) { await clue(s, o); silent = true; return } if (o.clue && ME.cat === 2) k = 'found'; else if (ME.done.includes(o.id)) { body.replaceChildren(); s.line(...o.again, 'again'); voice(o, 'again'); s.hint(''); k = await s.w(press3(s, [['ازم لغت بپرس', 'words'], ['دوباره حرف بزنیم', 'talk'], ['هیچی، خداحافظ', '']])) }
    while (k) { if (k === 'found') k = await found(s, o); else if (k === 'talk') k = await chat(s, o); else k = await drill(s, o) }
    if (k === null) silent = true; else { body.replaceChildren(); s.hint(''); s.line(...o.bye); await s.w(Promise.race([voice(o, 'bye'), wait(5000)])); await s.w(wait(250)) }
  } catch (e) { if (e !== DEAD) { console.error(e); toast('یه چیزی خراب شد. دوباره بیا جلو.') } } finally { s.close(); lead() } }
async function chat(s, o) {
  let got = 0;
  for (let i = 0; i < o.talk.length; i++) {
    const [q, f, A] = o.talk[i]; s.line(q, f, 'q' + i); s.hint(i || ME.done.length ? 'یکی رو انتخاب کن و بلند بگو' : 'نگه دار و یکی از این‌ها رو بلند بگو'); voice(o, 'q' + i, q.length); prep(o, 'r' + i + 0, 'r' + i + 1, 'r' + i + 2, i + 1 < o.talk.length ? 'q' + (i + 1) : 'f'); const k = await answers(s, o, A, i); got += k.n;
    await s.w(wait(k.n ? 620 : 250)); const a = A[k.i]; s.line(a[2], a[3], 'r' + i + k.i); s.hint(''); await s.w(voice(o, 'r' + i + k.i, a[2].length)); await s.w(wait(450)) }
  if (o.clue && ME.cat < 2) { if (ME.cat < 1) { ME.spot = any(Object.keys(o.clue)); ME.cat = 1; save(); hide() } await clue(s, o); return null }
  got += await freely(s, o); return finale(s, o, got) }
async function answers(s, o, A, t) { // سه جواب، از آسان به سخت. لمسِ جواب تلفظش را پخش می‌کند
  body.replaceChildren(); const R = A.map(([e, f], i) => { const b = el('button', 'ans'), x = el('b', '', e); x.lang = 'en'; b.append(el('span', 'st', '★'.repeat(i + 1)), x, el('span', 'f', f)); b.onclick = () => { ac(); if (s.tap) return s.res?.({ tap: i }); Say.play('seda/me-' + o.id + '-' + t + i + '.mp3', null, e.length); s.hint('حالا خودت بگو: نگه دار و تکرارش کن') }; body.append(b); return b }); if (!ME.mic && !s.tap) body.append(el('p', 'note', 'صدات از این گوشی بیرون نمی‌ره.')); let bad = 0;
  for (;;) { const h = await s.hear({ want: A.map(a => a[0]), max: 10 }); let i = -1, n = 0; if (h.tap !== undefined) i = h.tap; else if (h.none) { s.hint('چیزی نشنیدم. یه کم نزدیک‌تر و بلندتر بگو'); continue } else if ((i = which(h, A.map(a => a[0]), bad > 0)) >= 0) n = i + 1;
    if (i >= 0) { R.forEach((b, j) => b.classList.add(j === i ? 'ok' : 'no')); s.hint(n ? any(['آفرین!', 'همینه!', 'قشنگ گفتی!']) : ''); if (n) sfx.good(); pay(n, R[i]); return { i, n } }
    bad++; mic.classList.remove('nudge'); void mic.offsetWidth; mic.classList.add('nudge'); s.hint(bad > 2 ? 'روی یکی بزن تا بشنوی چطوری گفته می‌شه' : 'نفهمیدم کدوم رو گفتی. شمرده‌تر بگو'); await s.w(Promise.race([voice(o, bad % 2 ? 'huh1' : 'huh2'), wait(3500), new Promise(r => { const t0 = setInterval(() => { if (rs !== 'idle' || !s.live) { clearInterval(t0); r() } }, 60); setTimeout(() => clearInterval(t0), 3600) })])) } }
const tidy = t => { t = t.toLowerCase().replace(/\bi\b/g, 'I').replace(/\bi'/g, "I'"); return t.charAt(0).toUpperCase() + t.slice(1) };
async function freely(s, o) { // سؤال آزاد: هر چه بگوید قبول است
  const [q, f, K, D] = o.free; s.line(q, f, 'f'); const h0 = el('div', 'heard'); h0.append(el('small', '', 'جوابش با خودته. هر چی دوست داری به انگلیسی بگو، یکی دو جمله.')); body.replaceChildren(h0); s.hint('نگه دار و آزاد حرف بزن'); voice(o, 'f', q.length); K.forEach((_, i) => prep(o, 'f' + i)); prep(o, 'fx');
  let h; for (;;) { h = await s.hear({ want: [], free: 1, max: 16, skip: 'رد شو' }); if (h.skip) break; if (!h.none && h.text) break; s.hint('چیزی نشنیدم. یه کم نزدیک‌تر و بلندتر بگو') }
  let n = 0, r = D, k = 'fx'; if (!h.skip) { const T = toks(h.text), u = new Set(T).size; n = u > 7 ? 3 : u > 3 ? 2 : 1; const e = el('p', 'en', tidy(h.text)); e.lang = 'en'; h0.replaceChildren(el('small', '', 'این‌ها رو شنیدم:'), e); sfx.good(); pay(n, h0); s.hint(n > 2 ? 'چه جواب کاملی!' : n > 1 ? 'خوب گفتی!' : 'دفعه‌ی بعد یه جمله‌ی بلندتر بگو'); const i = K.findIndex(x => x[0].split(' ').some(w => T.includes(w))); if (i >= 0) { r = [K[i][1], K[i][2]]; k = 'f' + i } await s.w(wait(900)) }
  s.line(r[0], r[1], k); await s.w(voice(o, k, r[0].length)); await s.w(wait(500)); return n }
let PIC = null; const pics = () => PIC ||= FLAT ? {} : Object.fromEntries(City.photos(folk.map(o => City.LOOKS[o.id])).map((u, i) => [folk[i].id, u]));
async function finale(s, o, got) { // مهر این آدم توی دفترچه
  const first = !ME.done.includes(o.id); if (first) { ME.done.push(o.id); save(); badges(); paint() } s.line(''); const e = el('div', 'end'), t = el('div'), n = el('p', 'n'); n.append(got ? '+' + fa(got) : 'تموم شد'); if (got) n.append(el('span', 'coin')); if (first && pics()[o.id]) { const z = el('div', 'seal'), im = el('img'); im.src = pics()[o.id]; im.alt = ''; z.append(im); e.append(z); setTimeout(sfx.seal, calm ? 0 : 300) }
  t.append(n, el('p', '', first ? `مهر ${PL[o.id]} رو گرفتی، ${fa(ME.done.length)} از ۱۰.` : 'یه گپ دیگه هم زدی.')); e.append(t); body.replaceChildren(e); s.hint(''); if (ME.done.length === 10 && !ME.king) { ME.king = true; if (!ME.own.includes('crown')) ME.own.push('crown'); save(); setTimeout(sfx.party, 700); t.append(el('p', '', 'همه‌ی مهرها کامل شد! تاج شهر مال توئه؛ تو دفترچه بذارش سرت.')) } return s.w(press3(s, [['حالا ازم لغت بپرس', 'words'], ['خداحافظ', '']])) }

// ---- لغت: فارسی را می‌بیند، انگلیسی را می‌گوید
function card(s, w, i, n, R, open = 1, st = '') { const x = el('div', 'lt ' + st); if (st) x.textContent = w.w; else { x.append(w.w.slice(0, open)); for (let k = open; k < w.w.length; k++) x.append(el('i')) } x.setAttribute('aria-label', st ? w.w : `${fa(w.w.length)} حرف، با ${w.w[0]} شروع می‌شه`);
  const L = el('div', 'lv'); L.setAttribute('role', 'radiogroup'); L.setAttribute('aria-label', 'سطح کلمه‌ها'); LV.forEach((t, k) => { const b = el('button', '', t); b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', ME.lv === k); b.onclick = () => { if (ME.lv === k) return; ac(); ME.lv = k; save(); sfx.pop(); s.res?.({ lv: 1 }) }; L.append(b) }); const D = el('div', 'dots'); for (let k = 0; k < n; k++) D.append(el('i', R[k] === undefined ? k === i ? 'c' : '' : R[k] ? 'y' : 'n'));
  const four = el('div', 'four'); body.replaceChildren(...(s.kind === 'quick' ? [] : [L]), el('p', 'fa1', w.m), x, ...(n > 1 ? [D] : [])); s.retap = () => { four.remove(); if (s.tap && !st) decoys(w, 3).then(d => { if (!S || S !== s) return; four.replaceChildren(...[w.w, ...d].sort(() => Math.random() - .5).map(t => { const b = el('button', '', t); b.lang = 'en'; b.onclick = () => { ac(); s.res?.({ tapw: t }) }; return b })); body.append(four) }) }; s.retap() }
async function quiz(s, o, w, i, n, R) { // true درست، false غلط، 'lv' سطح عوض شد
  card(s, w, i, n, R); const q = OMUMI['ask' + (1 + i % 3)]; s.line(q[0], q[1], 'ask' + (1 + i % 3)); voice(o, 'ask' + (1 + i % 3)); s.hint('انگلیسی‌ش رو بگو'); const W = [w.w, ...w.as, ...w.alt], vs = await s.w(decoys(w, 14)); clip(wordClip(w.w)).catch(() => {}); let bad = 0, ok = false, by = '';
  for (;;) { const h = await s.hear({ want: W, vs, max: 6, skip: 'نمی‌دونم' }); if (h.lv) return 'lv'; if (h.skip) break; if (h.tapw) { ok = h.tapw === w.w; by = 'tap'; break } if (h.none) { s.hint('چیزی نشنیدم. یه کم بلندتر بگو'); continue }
    const k = rightWord(h, W); if (k >= 0) { ok = true; by = k > w.as.length ? W[k] : 'say'; break } if (++bad > 1) break; card(s, w, i, n, R, Math.min(2, w.w.length - 1)); s.hint(k === -1 ? 'خیلی نزدیک بود، یه بار دیگه' : 'درست نشنیدم. یه حرف دیگه هم نشونت دادم، دوباره بگو'); sfx.bad(); const u = k === -1 ? 'near' : 'huh1'; s.line(...OMUMI[u], u); await s.w(Promise.race([voice(o, u), wait(2600)])) }
  R[i] = ok; card(s, w, i, n, R, 0, ok ? 'ok' : 'no'); ME.seen.push(w.w); if (ME.seen.length > 260) ME.seen.splice(0, 60); ME.miss = ME.miss.filter(x => x !== w.w);
  if (ok) { sfx.good(); if (by !== 'tap') pay(bad ? 1 : 2, $('.lt')); const u = 'yes' + (1 + rnd(3)); s.line(...OMUMI[u], { w: w.w }); s.hint(by !== 'say' && by !== 'tap' ? `${by} هم درسته!` : ''); save(); await s.w(voice(o, u)); await s.w(Say.play(wordClip(w.w), null)); await s.w(wait(350)); return true }
  ME.miss.push(w.w); if (ME.miss.length > 80) ME.miss.shift(); save(); sfx.bad(); s.line(...OMUMI.no, { w: w.w }); s.hint(''); await s.w(voice(o, 'no')); await s.w(Say.play(wordClip(w.w), null)); if (s.tap) { await s.w(wait(900)); return false }
  s.hint('حالا تو تکرار کن'); const h = await s.hear({ want: [w.w, ...w.as], vs, max: 6, skip: 'بعدی' }); if (h.lv) return 'lv'; if (!h.skip && !h.none && rightWord(h, [w.w, ...w.as]) >= 0) { sfx.good(); s.hint('همینه!'); pay(1, $('.lt')); await s.w(wait(700)) } return false }
async function drill(s, o) {
  body.replaceChildren(); s.line(...OMUMI.word, 'word'); s.hint(''); let L; try { [L] = await s.w(Promise.all([deal(5), voice(o, 'word')])) } catch (e) { if (e === DEAD) throw e; s.line('', ''); s.hint('لغت‌ها نیومدن. اینترنتت رو چک کن.'); return s.w(press3(s, [['دوباره امتحان کن', 'words'], ['بی‌خیال', '']])) }
  const R = [], c0 = ME.coins; for (let i = 0; i < 5; i++) { const r = await quiz(s, o, L[i], i, 5, R); if (r === 'lv') { const N = await s.w(deal(5 - i)); L.splice(i, 5 - i, ...N); R.length = i; i-- } }
  const g = R.filter(Boolean).length, t = el('div', 'sum'); L.forEach((w, i) => { const d = el('div'), e = el('span', 'en ' + (R[i] ? 'y' : 'n'), w.w); e.lang = 'en'; d.append(el('span', '', w.m), e); d.onclick = () => { ac(); Say.play(wordClip(w.w), null) }; t.append(d) }); const e = el('div', 'end'), n = el('p', 'n', `${fa(g)} از ۵`); e.append(n); if (ME.coins > c0) { const m = el('p', 'n', '+' + fa(ME.coins - c0)); m.append(el('span', 'coin')); e.append(m) } body.replaceChildren(e, t); s.line(...OMUMI.done, 'done'); s.hint(''); if (g === 5) sfx.party(); voice(o, 'done'); return s.w(press3(s, [['پنج تای دیگه', 'words'], ['خداحافظ', '']])) }
async function quick(o) { // رهگذر جلویت را می‌گیرد و یک لغت می‌پرسد؛ می‌شود راهت را بکشی و بروی
  if (S) return; ac(); o.ask = 0; const s = sit('quick', o); askAt = now() + 80000; count('dast'); s.hint(''); const far = setInterval(() => { if (dist(o, P) > 8 && rs === 'idle') s.close() }, 300);
  try { s.line(...OMUMI.hey, 'hey'); const [[w]] = await s.w(Promise.all([deal(1), voice(o, 'hey')])), r = await quiz(s, o, w, 0, 1, []); if (r !== 'lv') { s.line(...OMUMI.thx, 'thx'); s.hint(''); o.man.st.wave = 1.6; await s.w(voice(o, 'thx')) } } catch (e) { if (e !== DEAD) console.error(e) } finally { clearInterval(far); s.close(); o.to = null; o.rest = 0; askAt = now() + 80000 } }
let askAt = 1e12;

// ---- گربه‌ی دات
const CATAT = { mia: [5.6, -5], bruno: [.8, -9.6], page: [6, -4.4], olive: [-5.2, -4.2], finn: [3.2, .6] };
function hide() { const o = who(ME.spot); if (!o) return; const [r, f] = CATAT[o.id], s = Math.sin(o.ry0), c = Math.cos(o.ry0); if (!cat.man) { cat.man = City.cat(); scene.add(cat.man.g) } Object.assign(cat, City.push({ x: o.x + s * f + c * r, z: o.z + c * f - s * r }, .5)); cat.ry = o.ry0; cat.on = true }
async function clue(s, o) { // شنیداری: فارسی‌اش پشت دکمه است
  const c = o.clue[ME.spot]; body.replaceChildren(); s.line(c[0], '', 'c-' + ME.spot); s.hint('خوب گوش کن؛ پیکل کجاست؟'); if (!cat.on) hide(); voice(o, 'c-' + ME.spot, c[0].length); prep(o, 'wait'); const k = await s.w(press3(s, [['فهمیدم، می‌رم پیداش کنم', 1], ['فارسی‌ش رو بگو', 2]])); if (k === 2) { $('#tFa').textContent = c[1]; await s.w(press3(s, [['می‌رم پیداش کنم', 1]])) } s.line(...o.wait, 'wait'); await s.w(voice(o, 'wait')); goal = null; toast('پیکل رو پیدا کن! یه گربه‌ی نارنجیه.', 4000) }
function pet() { if (ME.cat !== 1) return; ME.cat = 2; save(); sfx.meow(); goal = who('dot'); toast('پیکل رو پیدا کردی! ببرش پیش Dot.', 4000); hud() }
async function found(s, o) { s.line(...o.found, 'found'); body.replaceChildren(); s.hint(''); ME.cat = 3; save(); sfx.party(); cat.x = o.x + Math.cos(o.ry) * 1.1; cat.z = o.z - Math.sin(o.ry) * 1.1; pay(10, $('#tEn')); prep(o, 'f'); await s.w(voice(o, 'found')); await s.w(wait(500)); const g = await freely(s, o); return finale(s, o, g + 10) }
const lead = () => { // فلش زرد: نفر بعدی که هنوز باهاش حرف نزده‌ای
  if (S || goal) return; if (ME.cat === 1) return; if (ME.cat === 2) { goal = who('dot'); return } const L = folk.filter(o => !ME.done.includes(o.id)); if (L.length && ME.done.length < 3) goal = ME.done.length ? L.sort((a, b) => dist(a, P) - dist(b, P))[0] : folk[0] };

// ================================================================ دفترچه، کلاه‌ها، آنلاین‌ها
function openList(t) { if (S) S.close(); $('#lT').textContent = t; $('#in').replaceChildren(); $('#list').hidden = false; $('#in').scrollTop = 0; mode('list'); return $('#in') }
function closeList() { $('#list').hidden = true; if (M === 'list') mode('walk'); hud() } $('#lX').onclick = closeList; cv.addEventListener('pointerdown', () => { if (M === 'list') closeList() });
const HP = { k: '', u: [] };
function openBook(hat) {
  const I = openList('دفترچه‌ی شهر'), F = el('div', 'folk'); for (const o of folk) { const y = ME.done.includes(o.id), b = el('button', y ? 'y' : ''), p = el('span', 'ph'); if (pics()[o.id]) { const i = el('img'); i.src = pics()[o.id]; i.alt = ''; p.append(i) } else p.textContent = o.name[0]; b.append(p, el('bdi', '', o.name), el('small', '', PL[o.id])); b.setAttribute('aria-label', `${o.name}، ${PL[o.id]}${y ? '، مهر گرفتی' : ''}`); b.onclick = () => { ac(); sfx.pop(); closeList(); if (FLAT) return visit(o); goal = o; toast('فلش زرد رو بگیر تا برسی به ' + o.name) }; F.append(b) }
  I.append(el('p', '', ME.done.length ? `با ${fa(ME.done.length)} نفر از ۱۰ تا حرف زدی. روی هر کی بزنی، راهش رو نشونت می‌دم.` : 'با هر کی تا آخر حرف بزنی، مهرش رو می‌گیری. روی یکی بزن تا راهش رو نشونت بدم.'), F); const h = el('h3', '', 'کلاه‌فروشی'), H = el('div', 'hats'); h.style.display = 'flex'; h.style.justifyContent = 'space-between'; const m = el('span', 'pill'); m.style.height = '34px'; m.append(fa(ME.coins), el('span', 'coin')); h.append(m); I.append(h, H);
  const K = HATK.slice(1), hk = ME.l.slice(0, 4).join(); if (HP.k !== hk) { HP.k = hk; HP.u = FLAT ? [] : City.photos(K.map(k => ({ ...look(ME.l), h: k })), 144) } const U = HP.u; K.forEach((k, i) => { const [c, t] = City.HATS[k], own = c === 0 || ME.own.includes(k), on = ME.l[4] === i + 1, b = el('button', on ? 'on' : ''); if (U[i]) { const g = el('img'); g.src = U[i]; g.alt = ''; b.append(g) } b.append(el('b', '', t)); const p = el('span', '', on ? 'سرته' : own ? 'بذار سرت' : fa(c)); if (!own) p.append(el('span', 'coin')); b.append(p);
    b.onclick = () => { ac(); if (!own) { if (ME.coins < c) { sfx.bad(); return toast(`${fa(c - ME.coins)} سکه‌ی دیگه می‌خوای. با اهالی حرف بزن!`) } ME.coins -= c; ME.own.push(k); sfx.party() } else sfx.pop(); ME.l[4] = on ? 0 : i + 1; save(); dress(1); paint(); tell(1); const y = $('#in').scrollTop; openBook(); $('#in').scrollTop = y }; H.append(b) }); if (hat) h.scrollIntoView() }
function openWho() { const I = openList('کی تو شهره؟'), L = el('div', 'ppl'), n = peers.size, up = Net?.state() === 'on';
  I.append(el('p', '', !up ? 'هنوز به بقیه وصل نشدم. اینترنتت رو چک کن؛ خودم دوباره امتحان می‌کنم.' : n ? 'روی هر کی بزنی، راهش رو نشونت می‌دم. برسی کنارش می‌تونی دعوتش کنی حرف بزنین.' : 'الان فقط تو این‌جایی. تا یکی بیاد، با اهالی حرف بزن؛ یا یه دوست رو صدا کن که با هم حرف بزنین.')); for (const p of peers.values()) { const b = el('button'), i = el('i'); i.style.background = SHIRT[p.d.l[3]]; b.append(i, el('bdi', '', p.name), el('small', '', p.d.s === 2 ? 'با یکی حرف می‌زنه' : p.d.s === 1 && p.d.b ? 'پیش ' + folk[p.d.b - 1].name : 'داره می‌گرده')); b.onclick = () => { closeList(); if (FLAT) return invite(p); goal = p; toast('فلش زرد رو بگیر تا برسی به ' + p.name) }; L.append(b) }
  const w = el('button', 'sw'), v = ME.open && ME.ok18 !== false; w.setAttribute('role', 'switch'); w.setAttribute('aria-checked', v); w.append('بقیه می‌تونن به حرف زدن دعوتم کنن', el('i')); w.onclick = async () => { ac(); if (v) ME.open = false; else { if (ME.ok18 === false) ME.ok18 = null; ME.open = true; if (!await gate()) ME.open = false } save(); tell(1); openWho() }; const g = el('button', 'go', 'یه دوست رو صدا کن'); g.style.marginTop = '12px'; g.onclick = share; I.append(L, w, g) }
async function share() { ac(); const u = location.href.split('#')[0], t = 'بیا تو شهر پرحرف، با هم انگلیسی حرف بزنیم!'; if (navigator.share) { try { await navigator.share({ title: 'شهر پرحرف', text: t, url: u }); return } catch (e) { if (e.name === 'AbortError') return } } try { await navigator.clipboard.writeText(t + '\n' + u); toast('لینک کپی شد. بفرستش برای دوستت.') } catch { toast(u, 6000) } }

// ================================================================ آدم‌های آنلاین
let told = 0, tk = '';
function tell(now0) { // جای من و حالم به بقیه؛ وقتی کسی نیست فقط گاهی
  if (!Net) return; const t = now(), mv = P.v > .5 && M === 'walk', vx = mv ? Math.sin(P.ry) * P.v : 0, vz = mv ? Math.cos(P.ry) * P.v : 0, k = [mv, Math.round(P.ry * 3), M === 'talk'].join(); if (!now0 && (!peers.size || !(k !== tk && t - told > 280 || mv && t - told > 800))) return; tk = k; told = t; const r = v => Math.round(v * 10) / 10;
  Net.set({ n: ME.n || 'مسافر', l: ME.l, p: [r(P.x), r(P.z), r(P.ry), r(vx), r(vz)], s: S?.kind === 'real' ? 2 : S ? 1 : 0, o: ME.open && ME.ok18 !== false ? 1 : 0, b: S?.at?.no || 0 }, true) }
function crowd() { // هماهنگ کردن آدمک‌ها با کسانی که آنلاین‌اند
  const N = Net.peers(); for (const [i, p] of N) { let o = peers.get(i); const lk = p.d.l.join(); if (o && o !== S?.at && (o.lk !== lk || o.name !== p.d.n)) { o.man.free(); peers.delete(i); if (goal === o) goal = null; o = null } if (!o) { if (peers.size > 22) continue; o = { kind: 'peer', id: i, name: p.d.n, lk, d: p.d, t: now(), x: p.d.p[0], z: p.d.p[1], ry: p.d.p[2], man: City.person(look(p.d.l)) }; const g = o.tag = City.tag(o.name); g.position.y = 2.75; o.man.g.add(g); scene.add(o.man.g); peers.set(i, o); if (M === 'walk' && Net.warm) toast(o.name + ' اومد تو شهر') } o.d = p.d }
  for (const [i, o] of peers) if (!N.has(i) && o !== S?.at) { o.man.free(); peers.delete(i); if (goal === o) goal = null } const up = Net.state() === 'on'; $('#who').classList.toggle('up', up); $('#whoN').textContent = !up ? 'وصل می‌شم…' : peers.size ? fa(peers.size + 1) + ' نفر' : 'فقط تو'; $('#who').setAttribute('aria-label', 'آدم‌های آنلاین'); hud() }
function online() { Net = Khat.start(ME.uid, { change: () => Net && crowd(), moved: (i, d) => { const o = peers.get(i); if (o) { o.d = d; o.t = now() } if (o && o.name !== d.n) crowd() }, open: () => ME.open && ME.ok18 !== false && (M === 'walk' || M === 'list') && !S && $('#ask').hidden, ask: ringing }); for (const b of ME.block) Net.away.add(b); tell(1); crowd(); setTimeout(() => { Net.warm = true }, 5000); setInterval(tell, 140) }
async function gate() { if (ME.ok18) return true; if (ME.ok18 === false) { toast('حرف زدن با آدم‌های واقعی برای بالای ۱۸ ساله‌هاست. اهالی شهر منتظرتن!', 3600); return false }
  const i = await ask('حرف زدن با آدم‌های واقعی', ['این قسمت فقط برای ۱۸ سال به بالاست.', 'اون طرف خط یه غریبه‌ست: شماره، آدرس، آیدی و پول رد و بدل نکن.', 'هر وقت خواستی با ضربدر برو بیرون. «مسدود کن» هم همون‌جاست. شهر صداتون رو ضبط نمی‌کنه.'], ['۱۸ سالم شده، قبوله', 'زیر ۱۸ سالمه']); if (i < 0) return false; ME.ok18 = i === 0; save(); tell(1); if (i) toast('باشه. با اهالی شهر هر چقدر خواستی حرف بزن!', 3600); return i === 0 }
async function invite(o) { if (S) return; if (o.d.s === 2) return toast(o.name + ' داره با یکی دیگه حرف می‌زنه'); if (!o.d.o) return toast(o.name + ' الان دعوت قبول نمی‌کنه'); if (!await gate() || S) return; const T = Net.invite(o.id); if (!T) return toast('الان نشد. یه کم دیگه دوباره بزن.'); real(T, o) }
async function ringing(T) { // یکی زنگ زده
  const o = peers.get(T.peer), c = $('#call'), p = el('p'), d = el('div'), y = el('button', 'go', 'قبوله'), n = el('button', 'go c', 'الان نه'); if (!o) return T.end('no'); closeList(); p.append(el('bdi', '', o.name), ' می‌خواد باهات انگلیسی حرف بزنه.'); d.append(y, n); c.replaceChildren(p, d); c.hidden = false; const off = () => { c.hidden = true; clearInterval(r) }, r = setInterval(sfx.ring, 2200); sfx.ring(); try { navigator.vibrate?.(120) } catch {}
  T.on = k => { if (k === 'end') { off(); toast(o.name + ' منصرف شد') } }; n.onclick = () => { off(); T.on = null; T.end('no') }; y.onclick = async () => { ac(); off(); if (!await gate()) { T.on = null; return T.end('no') } if (T.st !== 'ring') return toast('دیر شد؛ ' + o.name + ' قطع کرد'); real(T, o); T.accept() } }
function real(T, o) { // دو نفر واقعی: نوبتی، نگه دار و حرف بزن
  const s = sit('real', o, { T, max: 24 }), seed = [...T.id].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7), D = KART.map((c, i) => [(Math.imul(seed ^ i * 2654435761, 1597334677) >>> 0) + i, c]).sort((a, b) => a[0] - b[0]).map(x => x[1]); let ci = 0, mine = 0, his = 0, paid = -1, burst = 0, no = 0, q = [], qn = 0, ad = { p: 0, i: 0 }, live = false; const c0 = ME.coins;
  $('#tJob').textContent = ''; s.line('', ''); body.replaceChildren(el('div', 'heard')); body.firstChild.append(el('small', '', T.role ? 'دارم وصل می‌شم…' : `منتظرم ${o.name} جواب بده…`)); s.hint(''); if (T.role === 0) count('dast');
  const st = el('div', 'live'), bar = el('span', 'bar'), txt = el('span', '', ''), sub = el('p', 'sub en'), two = el('div', 'two'), nx = el('button', '', 'کارت بعدی'), bl = el('button', '', 'مسدود کن'); for (const h of [.6, 1, .75, 1, .5]) { const i = el('i'); i.style.setProperty('--m', h); bar.append(i) } st.append(bar, txt); two.append(nx, bl); sub.lang = 'en';
  const deck = () => { const c = D[ci % D.length]; s.line(c[0], c[1]); mine = his = 0 }, both = () => { if (paid !== ci && mine > 2500 && his > 2500) { paid = ci; pay(5, st) } };
  const ready = () => { if (live) return; live = true; T.say({ card: ci }); deck(); body.replaceChildren(st, sub, two); txt.textContent = 'وصل شدین! یه سلام بکن.'; s.hint('نگه دار، حرف بزن، ول کن'); sfx.good(); const u = o.id.split('-')[0]; if (!ME.met.includes(u)) { ME.met.push(u); if (ME.met.length > 300) ME.met.shift(); save() } };
  nx.onclick = () => { ci++; deck(); T.say({ card: ci }); sfx.pop() }; bl.onclick = async () => { if (await ask('مسدودش کنم؟', [`دیگه ${o.name} رو نمی‌بینی و نمی‌تونه دعوتت کنه.`], ['مسدود کن', 'نه']) === 0) { ME.block.push(Net.block(o.id)); save(); s.close(); toast('مسدود شد') } };
  // فرستادن: تکه‌های ۲۰۰ میلی‌ثانیه‌ای
  const cut = end => { const all = new Float32Array(qn); let k = 0; for (const x of q) { all.set(x, k); k += x.length } let a = 0; while (qn - a >= 3200 || end && a < qn || end && !a && !qn) { const n = Math.min(3200, qn - a); T.voice(Khat.pack(all.subarray(a, a + n), burst, no++, end && a + n >= qn, ad)); a += n; if (end && a >= qn) break } q = a < qn ? [all.slice(a)] : []; qn -= Math.min(a, qn) };
  s.H = { start() { burst = burst + 1 & 255; no = 0; q = []; qn = 0; ad = { p: 0, i: 0 }; Pipe.duck(1); if (Ear.st === 'on') Ear.start(); T.say({ on: 1 }) }, pcm(x) { q.push(x); qn += x.length; mine += x.length / 16; if (qn >= 3200) cut(); if (Ear.st === 'on') Ear.pcm(x) }, end() { cut(true); Pipe.duck(0); rs = 'idle'; both(); mui(); if (Ear.st === 'on') Ear.end([], null).then(h => { if (h.text && S === s) { T.say({ tx: h.text.slice(0, 220) }); sub.textContent = tidy(h.text); txt.textContent = 'شنیده شد:' } }) } };
  T.on = (k, a, b) => { if (k === 'live') ready(); else if (k === 'voice') { const c = Khat.unpack(a); if (!c) return; ready(); his += c.x.length / 16; txt.textContent = o.name + ' داره حرف می‌زنه…'; Pipe.feed(c, b, T); if (c.last) { both(); setTimeout(() => { if (S === s && !Pipe.src.size) txt.textContent = 'نوبت توئه' }, 1500) } } else if (k === 'msg') { if (Number.isInteger(a.card) && a.card > ci && a.card < 500) { ci = a.card; deck() } if (a.on) { sub.textContent = ''; txt.textContent = o.name + ' داره حرف می‌زنه…' } if (typeof a.tx === 'string') { sub.textContent = tidy(a.tx.replace(/[^\p{L}' ]/gu, '').slice(0, 220)); if (txt.textContent.endsWith('…')) txt.textContent = o.name + ' گفت:' } }
    else if (k === 'end') { const w = { no: ' الان نمی‌تونه حرف بزنه', busy: ' الان سرش شلوغه', noanswer: ' جواب نداد', lost: ' قطع شد', bye: live ? ' خداحافظی کرد' : ' منصرف شد' }[a] || ' رفت'; if (S === s) { s.close(); toast(o.name + w + (ME.coins > c0 ? `. +${fa(ME.coins - c0)} سکه` : ''), 3600) } } };
  s.bye = () => { T.on = null; T.end('bye'); Pipe.stop() }; Pipe.start(o.man, bar); mui(); return s }
const Pipe = { src: new Set, man: null, bar: null, g: null, an: null, b: -1, no: 0, t: 0, W: new Map, late: 0, ask: false, b0: new Uint8Array(256), iv: 0,
  start(man, bar) { this.stop(); const c = ac(); this.man = man; this.bar = bar; this.b = -1; if (!this.g) { this.g = c.createGain(); this.an = c.createAnalyser(); this.an.fftSize = 256; this.g.connect(this.an).connect(out) } this.g.gain.value = 1.5; this.iv = setInterval(() => { this.run(); this.an.getByteTimeDomainData(this.b0); let e = 0; for (const v of this.b0) e += (v - 128) ** 2; const l = Math.min(1, Math.sqrt(e / 256) / 24); if (this.man) this.man.st.talk = l; for (const i of this.bar.children) i.style.setProperty('--v', (l * i.style.getPropertyValue('--m')).toFixed(2)) }, 70) },
  stop() { clearInterval(this.iv); for (const s of this.src) try { s.stop() } catch {} this.src.clear(); this.W.clear(); if (this.man) this.man.st.talk = 0; this.man = null },
  duck(v) { this.g?.gain.setTargetAtTime(v ? .25 : 1.5, AC.currentTime, .05) },
  feed(c, q, T) { if (c.burst !== this.b) { if (this.b >= 0 && (this.b - c.burst & 255) < 100) return; this.b = c.burst; this.no = 0; this.t = 0; this.W.clear(); this.late = 0; this.ask = false; this.q = q - c.no - 1 } if (c.no >= this.no) this.W.set(c.no, [c, q]); this.T = T; this.run() },
  run() { const k = AC; if (!this.W.size || !this.man) return; for (;;) { const w = this.W.get(this.no); if (!w) break; const [c, q] = w; this.W.delete(this.no); this.no++; this.late = 0; this.ask = false; this.q = q; if (!c.x.length) continue; const b = k.createBuffer(1, c.x.length, 16000), s = k.createBufferSource(); b.getChannelData(0).set(c.x); s.buffer = b; s.connect(this.g); if (this.t < k.currentTime + .02) this.t = k.currentTime + (c.last && c.no === 0 ? .03 : .3); s.start(this.t); this.t += b.duration; this.src.add(s); s.onended = () => this.src.delete(s) }
    if (!this.W.size) return; const n = now(); this.late ||= n; if (!this.ask && n - this.late > 450) { this.ask = true; this.T.say({ re: (this.q || 0) + 1 }) } if (n - this.late > 1500) { this.no = Math.min(...this.W.keys()); this.run() } } };

// ================================================================ شروع
const sw = () => { const L = ME.l, c = [City.SKIN[L[0]], '', City.HAIRC[L[2]], SHIRT[L[3]]]; for (const b of $('#dress').children) { const i = b.querySelector('i'); if (i) i.style.background = c[b.dataset.d] } };
function first() { if (M !== 'load') return; mode('start'); $('#start').hidden = false; room(); sw() }
$('#dress').onclick = e => { const b = e.target.closest('button'); if (!b) return; ac(); const d = +b.dataset.d; ME.l[d] = (ME.l[d] + 1) % NEXT[d]; if (d < 3 && ME.l[4]) ME.l[4] = 0; save(); dress(1); sw(); sfx.pop() };
$('#nm').value = ME.n; $('#nm').oninput = e => { ME.n = Khat.clean(e.target.value); save() }; $('#nm').onkeydown = e => { if (e.key === 'Enter') e.target.blur() };
$('#enter').onclick = () => { ac(); sfx.pop(); $('#nm').blur(); $('#nm').value = ME.n = Khat.clean($('#nm').value); if (!ME.was) { ME.was = true; count('bazikon') } save(); $('#start').hidden = true; V.offT = V.sideT = 0; V.m = 'walk'; V.soft = 2; V.yaw = 0; P.x = (Math.random() - .5) * 5; mode('walk'); mood(1); Ear.load(); bank().catch(() => {}); if (ME.cat === 1 || ME.cat === 2) hide(); lead(); askAt = now() + 45000; online(); hud(); setInterval(hud, 160); setTimeout(pics, 2500); if (FLAT) openBook() };
setInterval(() => { if (M !== 'walk' || S || document.hidden || now() < askAt || Ear.st !== 'on' || nr) return; askAt = now() + 30000; const o = [...rov].sort((a, b) => dist(a, P) - dist(b, P))[0]; o.ask = now() + 20000; o.to = null; sfx.pop(); toast('یکی داره میاد ازت لغت بپرسه!') }, 1000);
document.addEventListener('visibilitychange', () => { if (document.hidden) { still?.pause(); if (rs !== 'idle') stopRec(); mui(); AC?.suspend?.().catch(() => {}) } else if (AC) { AC.resume().catch(() => {}); ringer() } });
addEventListener('resize', () => { size(); room() }); cv.addEventListener('webglcontextlost', e => e.preventDefault()); cv.addEventListener('webglcontextrestored', () => { city.R.shadowMap.needsUpdate = true });
dress(); paint(); size(); V.len = calm ? .01 : ME.was ? 2.2 : 4.2;
const F = document.fonts; Promise.race([F ? Promise.all([F.load('40px Lalezar', 'A'), F.load('40px Lalezar', 'س'), F.load('600 40px Vazirmatn', 'س'), F.load('600 40px Vazirmatn', 'A')]) : 0, wait(2500)]).catch(() => {}).then(() => { city.resign(); badges(); $('#boot')?.remove(); if (FLAT) { V.t = 1; first() } requestAnimationFrame(t => { last = t; loop(t) }) });
if (FLAT) document.body.style.background = 'url(panjere.webp) 40% 0/auto 62% no-repeat, #f7d9e3';
if (FLAT) toast('این مرورگر شهر رو سه‌بعدی نشون نمی‌ده، ولی حرف زدن کار می‌کنه.', 6000);
if (TEST) window.SHAHR = { ME, P, V, folk, rov, peers, cat, City, city, Mic, Ear, Say, step, go, visit, quick, deal, bank, which, rightWord, get S() { return S }, get M() { return M }, get Net() { return Net }, get rs() { return rs }, set askAt(v) { askAt = v }, get goal() { return goal }, get AC() { return AC }, press, lift, toward, pipe: Pipe };
})();
