/* =====================================================================
   گرداننده. هر حرف سه دور دارد و هر دور مثلِ شعرِ عمو زنجیرباف جلو می‌رود:
   بافتی؟ (نوشتن) ← یکی‌دو بازی ← نخودچی کیشمیش ← با صدای چی؟ (زنجیر)
   دورِ ۰ حرفِ بزرگ و کلمه‌هایش، دورِ ۱ حرفِ کوچک، دورِ ۲ صدا و ترتیب؛ دورِ ۳ یعنی «هر چی شد»، وقتی هر سه ستاره گرفته شده
   همه‌ی زمان‌ها با tween و wait می‌گذرند؛ خالی کردن Tw هر کار نیمه‌تمامی را برای همیشه لغو می‌کند
   ===================================================================== */
const HOSTED = /github\.io$/.test(location.hostname), TEST = location.hash === '#test', DOR = 3;
const Store = {
  k: 'zanjir-1', st: {}, w: {}, now: null, hat: 'namad', sab: 'tab', own: [], muted: false, way: '', low: 0, limit: 20, day: '', sec: 0, plays: 0, count: 0,
  load() { try { const o = JSON.parse(localStorage.getItem(this.k)); if (o) for (const q of KEYS) if (q in o) this[q] = o[q]; } catch (e) {} const d = new Date(), t = d.getFullYear() + '-' + d.getMonth() + '-' + d.getDate(); if (this.day !== t) { this.day = t; this.sec = 0; } },
  save() { try { localStorage.setItem(this.k, JSON.stringify(Object.fromEntries(KEYS.map(q => [q, this[q]])))); } catch (e) {} },
}, KEYS = ['st', 'w', 'now', 'hat', 'sab', 'own', 'muted', 'way', 'low', 'limit', 'day', 'sec', 'plays', 'count'];
const Count = {
  hit(k) { if (!HOSTED) return; if (TEST) k += '-test'; try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/zanjir-' + k, { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} },
  round() { if (Kif.play) Kif.play(); this.hit('dast'); if (!Store.count) { Store.count = 1; Store.save(); this.hit('bazikon'); } },
};
const buzz = p => { try { if (navigator.vibrate) navigator.vibrate(p); } catch (e) {} };
const G = { st: 'menu', paused: false, now: 0, c: 'A', r: 0, s: 0, ham: ['A'], S: [], live: [], box: new T3.Group(), yar: null, tap: null, drag: null, quiet: 0, hint: null, hintN: 0, mouth: '', talker: null, cover: false };
let R = null, again = null; const amoo = new Amoo(); scene.add(amoo.g, G.box);
/* صدای خودِ چیزها */
const VOX = { cat: 'meow', dog: 'woof', rabbit: 'boing', fish: 'splash', turtle: 'boing', cow: 'moo', horse: 'neigh', duck: 'quack', lion: 'roar', elephant: 'elephant', monkey: 'ape', bear: 'growl', zebra: 'clop', whale: 'splash', octopus: 'bubbles', ladybug: 'buzz', frog: 'ribbit', car: 'vroom', bus: 'honk', van: 'honk', ball: 'boing', doll: 'giggle', robot: 'robo', kite: 'whoosh', guitar: 'strum', violin: 'strum', present: 'ribbon', soap: 'bubbles', tiger: 'roar', panda: 'munch', crocodile: 'snap', snake: 'rustle', kangaroo: 'boing', astronaut: 'robo', king: 'fanfare', queen: 'fanfare', rocket: 'blast', goat: 'baa', dinosaur: 'roar', fire: 'wind', rainbow: 'magic', sun: 'gold', star: 'twinkle', moon: 'twinkle', heart: 'twinkle', key: 'clink', juice: 'sip', milk: 'sip', tea: 'sip', apple: 'crunch', carrot: 'crunch', cake: 'munch', donut: 'munch', pizza: 'munch', icecream: 'sip', watermelon: 'crunch', watch: 'tick2', window: 'winOpen', volcano: 'blast', pig: 'growl', penguin: 'squeal', unicorn: 'magic', nose: 'sneeze', foot: 'drum', hand: 'knock', nurse: 'giggle', mom: 'giggle', jellyfish: 'bubbles', umbrella2: 'splash', butterfly: 'twinkle', zipper: 'zip', yoyo: 'boing', worm: 'squeak', spider: 'rustle', ant: 'rustle', egg: 'pop2', balloon: 'squeak' };

/* ---------- نوشته و صدا ---------- */
const UI = {
  put(h, fa, c = '') { $('en').innerHTML = h; $('fa').textContent = fa || ''; $('fa').hidden = !fa; $('word').className = 'felt ' + c; this.hid = null; },
  harf(c, fa, k = '') { this.put(harfSvg(c), fa, 'hr ' + k); }, jofti(c) { this.put(harfSvg(big(c)) + harfSvg(small(c)), '', 'hr good'); },
  soal(c) { this.put('<i class="q">?</i>', 'گوش کن!', 'hr ask'); this.hid = c; }, reveal() { if (this.hid) this.harf(this.hid, '', 'ask'); },
  kalame(w, c, k = '') { const e = w[1], i = w[3] === 'x' ? e.length - 1 : 0, s = x => x.replace(/&/g, '&amp;'), t = [e.slice(0, i), e[i], e.slice(i + 1)]; if (!i) t[1] = t[1].toUpperCase(); else t[0] = Cap(t[0]); this.put(`<b class="kl${e.length > 9 ? ' long' : ''}">${s(t[0])}<u style="color:${rangOf(c)[0]}">${t[1]}</u>${s(t[2])}</b>`, w[2], k); },
  word(t, fa, k = '') { const b = document.createElement('b'); b.textContent = t; b.className = 'kl'; this.put('', fa, k); $('en').append(b); },
  hide() { $('word').classList.add('off'); this.hid = null; }, talk(v) { if (v !== this._t) { this._t = v; $('word').classList.toggle('talk', v); } },
  dots(n, k) { $('dots').innerHTML = Array.from({ length: n }, (_, i) => `<i class="${i < k ? 'on' : i === k ? 'now' : ''}${i === k - 1 ? ' up' : ''}"></i>`).join(''); $('dots').style.visibility = n ? '' : 'hidden'; },
  pop(t) { const e = document.createElement('div'); e.textContent = t; e.style.fontSize = `min(${(150 / max(5, t.length)).toFixed(1)}vw,110px,17vh)`; $('pop').append(e); setTimeout(() => e.remove(), 1900); },
  hand(p) { const h = $('hand'); if (!p) return h.classList.remove('on'); h.style.transform = `translate(${p.x}px,${p.y}px)`; h.classList.add('on'); },
  mute(v) { Store.muted = v; Store.save(); SFX.mute(v); document.querySelectorAll('.mute').forEach(b => { b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>' + (v ? '<path d="M16 9.500l5 5M21 9.500l-5 5"/>' : '<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.300a8 8 0 0 1 0 11.400"/>') + '</svg>'; b.setAttribute('aria-label', v ? 'روشن کردن صدا' : 'قطع صدا'); b.style.color = v ? '#e2334d' : ''; }); },
};
const Cap = s => s[0].toUpperCase() + s.slice(1);
/* چه کسی این را می‌گوید؟ a عمو، y حرفِ همراه، z کوچولو، h مامانِ حرف، b بز */
const WHOSE = k => { const m = k.match(/^([a-z]+)(\d)$/); if (m && HARF[m[1]]) return HARF[m[1]][+m[2]][0]; const p = k.split('-')[0]; return ['q', 'r', 'y', 'p', 'w', 'tb', 'ts', 'hv'].includes(p) ? 'a' : p === 'g' ? 'b' : 'y'; };
/* یک جمله می‌گوید و تا تمام شدنش صبر می‌کند */
const say = async (k, gap = .12, min0 = .5) => { G.mouth = WHOSE(k); const n = SFX.voice(k, 1, true); await wait(max(min0, n) + gap); return n; };
const harf = (k, gap) => say(k + floor(Math.random() * HARF[k].length), gap);
const gain = (n, x, y, z) => { const p = toScreen(x, y, z); Kif.win(n, p.x, p.y); };
function yad(c, first) { const o = Store.w[c] || (Store.w[c] = [0, 0]); o[0]++; if (first) o[1]++; Store.save(); }

/* ---------- جای عمو و حرفِ همراه، و قابِ دوربین ---------- */
const JAHA = {
  tall: { menu: [[0, 0, 2.0, 1.5], [0, 0, 0, 1]], baf: [[-.98, 0, 1.35, 1.08], [.84, 0, 1.5, 1.05]], baf2: [[-.98, 0, 1.35, 1.08], [1.12, 0, 1.75, .98]], part: [[-.98, 0, 2.95, .95], [.55, 0, 3.0, .95]], baba: [[-.86, 0, 2.3, 1.02], [.86, 0, 2.35, .98]], nokhod: [[-.88, 0, .35, 1.15], [.86, 0, .35, 1.1]], maman: [[-1.12, 0, 1.45, .92], [.62, 0, 1.75, 1.0]], seda: [[-.8, 0, 1.7, 1.08], [.78, 0, 1.8, 1.02]], badi: [[0, 1.5, -1.75, 1.3], [1, 0, 1, 1]], boz: [[-.86, 0, 2.5, 1.02], [.86, 0, 2.55, .98]], kaf: [[-1.2, 0, 1.3, .9], [1, 0, 1, 1]], bad: [[-.95, 0, 1.75, .95], [.95, 0, 1.8, .92]], lili: [[1.1, 0, 3.55, .8], [-.1, 0, 4.0, .74]], zanjir: [[0, 0, .1, .95], [0, 0, 2, 1]] },
  wide: { menu: [[0, 0, 2.0, 1.5], [0, 0, 0, 1]], baf: [[-2.15, 0, .7, 1.5], [-1.0, 0, 1.3, 1.1]], baf2: [[-2.15, 0, .7, 1.5], [-.2, 0, 1.9, .95]], part: [[-2.6, 0, 2.2, 1.2], [-1.3, 0, 2.5, 1.0]], baba: [[-2.75, 0, .4, 1.25], [3.1, 0, .6, 1.15]], nokhod: [[-1.4, 0, .6, 1.35], [1.4, 0, .6, 1.3]], maman: [[-2.5, 0, 1.3, 1.15], [.9, 0, 1.8, 1.02]], seda: [[-2.7, 0, 1.2, 1.2], [3.0, 0, 1.3, 1.1]], badi: [[-2.6, 0, 1.3, 1.15], [1, 0, 1, 1]], boz: [[-2.6, 0, .4, 1.2], [3.5, 0, .5, 1.05]], kaf: [[-1.75, 0, .9, 1.35], [1, 0, 1, 1]], bad: [[-3.3, 0, 1.0, 1.25], [3.3, 0, 1.1, 1.15]], lili: [[-2.9, 0, 1.0, 1.1], [-2.35, 0, 3.0, .85]], zanjir: [[0, 0, .1, 1.0], [0, 0, 2, 1]] },
}, JA = k => { const L = JAHA[wide() ? 'wide' : 'tall'][k] || JAHA.tall.menu; return k === 'baf' && G.r === 2 && !wide() ? [L[0], [.22, 0, 1.35, 1.0]] : L; };
/* [نیم‌پهنا، پایین، بالا، z، زاویه]؛ در حالتِ خوابیده: [چپ، راست، پایین، بالا، z، زاویه] */
const QAB = {
  tall: { menu: [1.35, 0, 1.95, 2.2, .13], baf: [1.63, 0, 4.42, .5, .09], part: [1.6, 0, 4.05, 1.0, .1], baba: [1.62, 0, 3.75, .9, .15], nokhod: [1.5, 0, 1.75, 1.3, .2], maman: [1.6, 0, 3.1, .3, .12], seda: [1.6, 0, 2.95, .3, .12], badi: [1.62, 0, 3.0, .4, .13], boz: [1.62, 0, 3.55, .9, .14], kaf: [1.58, 0, 3.2, .6, .1], bad: [1.6, 0, 4.9, 1.0, .06], lili: [1.5, 0, 0, 0, .66], zanjir: [1.62, 0, 2.95, .5, .22], avaz: [1.62, 0, 5.1, .2, .06], sleep: [1.35, 0, 1.95, 2.2, .13] },
  wide: { menu: [-1.5, 1.5, 0, 2.0, 2.2, .1], baf: [-2.95, 2.65, 0, 3.42, .4, .06], part: [-3.2, 3.2, 0, 2.95, .8, .1], baba: [-3.3, 3.6, 0, 2.3, 1.0, .13], nokhod: [-2.2, 2.2, 0, 1.95, 1.0, .16], maman: [-3.0, 2.9, 0, 2.85, .3, .1], seda: [-3.2, 3.5, 0, 2.55, .3, .1], badi: [-3.1, 2.9, 0, 2.85, .3, .1], boz: [-3.1, 4.0, 0, 2.5, 1.0, .12], kaf: [-2.5, 2.6, 0, 2.75, .6, .1], bad: [-3.8, 3.8, 0, 3.9, 1.0, .06], lili: [-3.2, 3.8, 0, 0, 0, .5], zanjir: [-3.0, 3.9, 0, 1.95, .5, .2], avaz: [-3.6, 3.6, 0, 3.6, .2, .05], sleep: [-1.5, 1.5, 0, 2.0, 2.2, .1] },
};
function frame(k) {
  const W = wide(), q = QAB[W ? 'wide' : 'tall'][k], top = parseFloat(getComputedStyle($('hud')).paddingTop) || 10, bot = 14 + (parseFloat(getComputedStyle($('foot')).paddingBottom) || 16) - 16, pts = []; const [x0, x1, y0, y1, z, p] = !q ? [0, 0, 0, 0, 0, 0] : W ? q : [-q[0], ...q]; let r = W ? [viewW * .03, top + 74, viewW * .97, viewH - 16] : [10, top + 146, viewW - 10, viewH - bot];
  for (const x of [x0, x1]) for (const y of [y0, y1]) pts.push([x, y, z]); if (k === 'lili') { pts.length = 0; for (const x of [x0, x1]) pts.push([x, 0, W ? 3.4 : 4.0], [x, W ? 1.3 : 1.0, W ? .3 : -1.5]); } if (!W && { baba: 1, boz: 1, badi: 1 }[k]) pts.push([-1.2, 0, 2.9], [1.2, 0, 2.9]); if (!W && { baf: 1, part: 1, bad: 1 }[k]) pts.push([0, 0, { baf: 1.75, part: 3.25, bad: 2.0 }[k]]); if (W && { baba: 2.15, nokhod: 2.7, part: 2.65, boz: 2.7, badi: 2.4, seda: 1.9, maman: 2.2 }[k]) pts.push([0, 0, { baba: 2.15, nokhod: 2.7, part: 2.65, boz: 2.7, badi: 2.4, seda: 1.9, maman: 2.2 }[k]]); if (k === 'avaz') pts.push(W ? [-3.4, 0, 1.75] : [-1.2, 0, 2.2]); if (k === 'zanjir') for (const x of [-1, 1]) pts.push([x * (W ? 2.2 : 1.1), 0, 1.95]);
  if (k === 'over') return fitCam([[-1.35, 0, 2.2], [1.35, 0, 2.2], [-1.35, 1.95, 2.2], [1.35, 1.95, 2.2]], W ? [viewW * .05, viewH * .2, viewW * .5, viewH * .95] : [viewW * .06, viewH * .41, viewW * .94, viewH * .745], .13); if (k === 'menu' || k === 'sleep') { const b = document.querySelector('#foot').getBoundingClientRect(), h = document.querySelector('#start h2').getBoundingClientRect(); r = W ? [viewW * .05, viewH * .2, viewW * .5, viewH * .95] : k === 'menu' && b.height ? [viewW * .06, h.bottom + 8, viewW * .94, b.top - 4] : [viewW * .06, viewH * .3, viewW * .94, viewH * .72]; }
  if (!W && { nokhod: 1, zanjir: 1 }[k]) r[1] += (r[3] - r[1]) * .16; return fitCam(pts, r, p);
}
/* عمو و همراهش به جای این بازی می‌پرند و دوربین قابِ تازه می‌گیرد */
async function place(k, quick) {
  const [a, yr] = JA(k); Cam.goal = null; Cam.base = frame(k); amoo.face = 0; const m = (g, [x, y, z, s], d) => { if (quick) { g.position.set(x, y, z); g.scale.setScalar(s); return; } const p = g.position.clone(), s0 = g.scale.x; return tween(d, (u, t) => { g.position.set(lerp(p.x, x, u), lerp(p.y, y, u) + .45 * abs(sin(t * PI * 2)) * (abs(p.x - x) + abs(p.z - z) > .3 ? 1 : 0), lerp(p.z, z, u)); g.scale.setScalar(lerp(s0, s, u)); }, ease.io); };
  if (G.yar && k !== 'baf') { G.yar.g.visible = true; m(G.yar.g, yr, .7); } await m(amoo.g, a, .7); if (quick) { Cam.cur = null; placeCam(0); }
}
/* پاک کردنِ صحنه‌ی یک بازی */
function clear() { const keep = new Set(); for (const k in geoCache) { const c = geoCache[k]; if (c.traverse) c.traverse(o => o.geometry && keep.add(o.geometry)); else for (const v of Object.values(c)) if (v && v.traverse) v.traverse(o => o.geometry && keep.add(o.geometry)); else if (v && v.isBufferGeometry) keep.add(v); } G.box.traverse(o => { if (o.geometry && !keep.has(o.geometry)) o.geometry.dispose(); if (o.material && o.material.map && !o.keep) { o.material.map.dispose(); o.material.dispose(); } }); G.box.clear(); G.live.length = 0; G.S = []; G.tap = G.drag = G.hint = G.talker = G.test = null; UI.hand(null); }

/* ---------- لمس ---------- */
const px1 = p => abs(toScreen(p.x + .5, p.y, p.z).x - toScreen(p.x - .5, p.y, p.z).x);
function hitAt(x, y) { let b = null, d = 1; for (const s of G.S) { if (s.gone || !s.at) continue; const p = s.at(), q = toScreen(p.x, p.y, p.z), e = hypot(q.x - x, q.y - y) / ((s.r0 || .5) * px1(p) * 1.12 + 18); if (e < d) { d = e; b = s; } } return b; }
function onDown(e) {
  if (G.paused || e.button > 0) return; SFX.init(); const x = e.clientX, y = e.clientY, m = amoo.g.position, s0 = amoo.g.scale.x, p = toScreen(m.x, m.y + .7 * s0, m.z), near = hypot(p.x - x, p.y - y) < .55 * s0 * px1(m); if (G.st === 'menu') { amoo.go('khande', 1.2); amoo.tab = .8; SFX.giggle(); return; } if (G.st !== 'play' && G.st !== 'avaz') return; G.quiet = 0; if (!G.drag) UI.hand(null);
  if (G.drag) { G.pid = e.pointerId; G.drag.down(x, y); if (near && !(G.drag.on)) { amoo.tab = .5; } return; } const s = hitAt(x, y); if (s && G.tap) { const f = G.tap; G.tap = null; f(s); } else if (near) { amoo.go('khande', .9); amoo.tab = .7; SFX.giggle(); } else if (s && s.go) { s.go('yay', .7); SFX.tapUi(); } else { const q = onPlane(x, y, 2.5); FX.stars(q.x, q.y, 2.5, 4); }
}
const onMove = e => { if (!G.paused && G.drag && G.pid === e.pointerId && G.drag.move) G.drag.move(e.clientX, e.clientY); }, onUp = e => { if (G.pid === e.pointerId) { G.pid = -1; if (G.drag && G.drag.up) G.drag.up(); } };
const tapped = () => new Promise(ok => { G.tap = ok; });
/* هر چند ثانیه سکوت یک راهنمایی بیشتر: f(1), f(2), … */
const idle = f => { G.quiet = 0; G.hintN = 0; G.hint = f; };
function stepIdle(dt) { if (G.st !== 'play' || !G.hint || !(G.tap || G.drag) || SFX.talking) return; G.quiet += dt; if (G.quiet > (G.hintN ? 4.4 : 3.8)) { G.quiet = 0; G.hint(++G.hintN); } }

/* ---------- دور و ترتیب ---------- */
/* حرفِ تازه، بعد مرورِ دو تا قبل و چهار تا قبل: A۱ B۱ C۱ A۲ D۱ B۲ E۱ C۲ A۳ … */
const SEQ = []; for (let k = 0; k < 30; k++) for (const [d, r] of [[0, 0], [2, 1], [4, 2]]) if (k - d >= 0 && k - d < 26) SEQ.push([ALEF[k - d], r]);
const dorOf = c => min(DOR, Store.st[c] || 0), nextUp = no => { const q = SEQ.find(([c, r]) => c !== no && dorOf(c) === r); return q ? q[0] : null; }, nextOf = c => nextUp(c) || pick(ALEF.filter(x => x !== c)), fresh = () => Store.now ? Store.now[0] : nextUp() || pick(ALEF), setareh = () => ALEF.reduce((n, c) => n + dorOf(c), 0);
const BARNAME = (c, r) => { const o = SHOMARE(c) % 2; if (r === 0) return ['baf', 'part', 'baba', 'nokhod', 'zanjir']; if (r === 1) return ['baf', 'maman', o ? 'boz' : 'kaf', 'nokhod', 'zanjir']; if (r === 2) return ['baf', 'seda', o ? 'bad' : 'lili', 'badi', 'nokhod', 'zanjir']; const L = shuffle(['part', 'maman', 'boz', 'kaf', 'seda', 'bad', 'lili', 'baba', 'badi']); return ['baf', ...L.slice(0, 3), 'nokhod', 'zanjir']; };
const ESM = { baf: 'زنجیرِ منو بافتی؟', part: 'پشتِ کوه انداختی؟', baba: 'بابا اومده!', nokhod: 'نخودچی کیشمیش!', zanjir: 'همه دست به دست!', maman: 'مامانم کو؟', boz: 'بزبزی گشنشه!', kaf: '', seda: 'صداش چیه؟', bad: '', lili: '', badi: 'بعدی کیه؟' };
function enter(c, r) {
  clear(); if (G.yar) { scene.remove(G.yar.g); G.yar = null; } const o1 = digar(c, 1)[0], o = [o1, digar(c, 1, o1 + (HAMSEDA[o1] || ''))[0]], th = FASLHA[(SHOMARE(c) + (r % 3) * 3) % FASLHA.length]; G.c = c; G.r = r; G.ham = [c, ...o.map(big)]; purge(new Set([...G.ham.flatMap(x => KALAME[x].map(w => w[0])), 'goat', 'dad', 'sheep']), 30); if (R) R.drop(); R = new Donya(th); scene.add(R.g); G.live.length = 0;
}
const packs = () => G.ham.map(small);
async function loaded(L) { const ok = () => L.every(k => SFX.ready(k)); if (ok()) return; $('wait').hidden = false; let n = 0; while (!ok() && n++ < 90) await wait(.1); $('wait').hidden = true; }
function wipe() { Tw.length = 0; clear(); SFX.hush(); UI.hide(); UI.hand(null); $('wait').hidden = true; for (const id of ['hud', 'pause', 'start', 'end', 'album', 'sleep']) $(id).hidden = true; $('pop').replaceChildren(); Cam.goal = null; G.cover = false; amoo.rest = 'idle'; amoo.g.visible = true; amoo.g.position.y = 0; G.st = 'x'; }
async function play(c, r = -1, from = -1) {
  wipe(); G.st = 'play'; SFX.init(); Count.round(); const dn = dorOf(c); if (r < 0) r = dn; if (from < 0) from = Store.now && Store.now[0] === c && Store.now[1] === r ? Store.now[2] : 0; enter(c, r); const B = G.B = window.__B__ || BARNAME(c, r); if (from >= B.length) from = 0; G.ahead = nextOf(c); SFX.keep([...packs(), small(G.ahead)]); SFX.at(small(c)); for (const k of packs()) SFX.load(k);
  $('hud').hidden = false; Kif.sync(); UI.dots(0, 0); if (from) { G.yar = new Harf(r === 1 ? small(c) : c); scene.add(G.yar.g); } await place(B[from], true); Object.assign(Cam.cur, { d: Cam.base.d * 1.25 }); amoo.go('hi', 1.4); SFX.music(true, 1, .42, 'play'); await loaded([small(c), 'omumi']); wait(1).then(() => SFX.load(small(G.ahead)));
  for (let s = from; s < B.length; s++) { const g = B[s]; G.s = s; Store.now = [c, r, s]; Store.save(); if (s > from) await place(g); UI.hide(); if (ESM[g]) UI.pop(ESM[g]); SFX.twinkle(); await wait(ESM[g] ? .55 : .2); await loaded(packs()); await BAZIHA[g](); clear(); UI.dots(0, 0); amoo.rest = 'idle'; amoo.g.position.y = 0; if (G.yar) G.yar.g.visible = true; Store.plays++; await wait(.15); }
  const nu = r < DOR && r === dorOf(c); if (nu) Store.st[c] = r + 1; Store.now = null; Store.save(); finish(c, nu);
}
const STAR = '<svg viewBox="0 0 24 24"><path d="M12 1.800l3 6.500 7.100.900-5.200 4.900 1.300 7L12 17.700 5.800 21.100l1.300-7L1.900 9.200 9 8.300z" stroke-linejoin="round"/></svg>';
const stars = (n, d) => [1, 2, 3].map(k => STAR.replace('<svg', `<svg class="${k <= n ? 'on' : ''}"` + (d ? ` style="--d:${.5 + k * .25}s"` : ''))).join('');
function finish(c, nu) {
  G.st = 'over'; UI.hide(); $('hud').hidden = true; amoo.rest = 'dast'; amoo.go('yay', 2.5); const [a] = JA('menu'); amoo.g.position.set(a[0], 0, a[2]); amoo.g.scale.setScalar(a[3]); if (G.yar) G.yar.g.visible = false; Cam.base = frame('over'); SFX.music(true, 1, .5, 'dance'); const n = G.ahead === c ? nextOf(c) : G.ahead, st = dorOf(c); $('stick').innerHTML = harfSvg(c) + harfSvg(small(c)); $('eS').innerHTML = stars(st, 1); $('eP').innerHTML = harfSvg(dorOf(n) === 1 ? small(n) : n); $('eN').onclick = () => { SFX.init(); SFX.tapUi(); rest() || play(n); }; $('eR').onclick = () => { SFX.init(); SFX.tapUi(); rest() || play(c, G.r, 0); }; $('end').hidden = false; if (nu) Kif.win(5); FX.paper(); SFX.ribbon(); for (let k = 1; k < 4; k++) wait(.5 + k * .25).then(() => SFX.ding(k * 2)); wait(.4).then(() => nu ? harf('star' + st, 1) : harf('bravo', 1)).then(() => harf('next')); SFX.load(small(n));
}
/* وقتِ بازی تمام شده؟ عمو خوابش می‌گیرد */
function rest() { if (!Store.limit || Store.sec < Store.limit * 60) return false; wipe(); G.st = 'sleep'; amoo.rest = 'sleep'; if (G.yar) G.yar.g.visible = false; place('sleep', true); amoo.go('sleep'); $('slT').textContent = fa(round(Store.sec / 60)) + ' دقیقه بازی کرده. برای امروز بسه؟'; $('sleep').hidden = false; SFX.music(true, .8, .3, 'menu'); harf('sleepy'); return true; }
function menu() {
  wipe(); G.st = 'menu'; const c = fresh(); enter(c, dorOf(c)); amoo.rest = 'hi'; amoo.go('hi'); $('start').hidden = false; place('menu', true); const H = c === 'A' ? ['A', 'B'] : [ALEF[SHOMARE(c) - 1], c]; [[-1.02, 1.55, .82], [1.02, 1.55, .82]].forEach(([x, z, s], i) => { const h = harfi(H[i], x, 0, z, s); h.go('dast'); h.rest = 'dast'; }); Kif.sync(); SFX.music(true, 1, .5, 'menu'); SFX.load('omumi'); const n = Store.now && dorOf(c) === Store.now[1] ? Store.now[0] : c; $('goC').innerHTML = harfSvg(n);
}
function pause(v) { if (v && G.st !== 'play' && G.st !== 'avaz') return; G.paused = v; $('pause').hidden = !v; SFX.hold(v, !v); }

/* ---------- زنجیرِ من: همه‌ی حرف‌ها و ستاره‌هایشان ---------- */
let back = 'start'; const album = {
  open(from) { back = from; G.cover = true; $(from).hidden = true; $('album').hidden = false; const f = fresh(); $('grid').replaceChildren(...ALEF.map(c => { const b = document.createElement('button'), s = document.createElement('div'); b.innerHTML = '<span>' + harfSvg(c) + harfSvg(small(c)) + '</span>'; b.setAttribute('aria-label', c); s.className = 'st'; s.innerHTML = stars(dorOf(c)); b.append(s); b.className = (c === f ? 'now ' : '') + (dorOf(c) ? 'did' : ''); b.onclick = () => { SFX.init(); SFX.tapUi(); G.cover = false; SFX.voice('n-' + c, 1, true); if (rest()) return; play(c); }; return b; })); const n = $('grid').querySelector('.now'); if (n) n.scrollIntoView({ block: 'center' }); $('alN').textContent = fa(setareh()) + ' از ' + fa(ALEF.length * DOR); G.mouth = 'a'; SFX.voice('pick' + floor(Math.random() * 2), 1, true); },
  close() { G.cover = false; $('album').hidden = true; $(back).hidden = false; },
};

/* ---------- سبیل‌فروشی ---------- */
const shots = {}, daram = id => Store.own.includes(id) || id === 'namad' || id === 'tab';
function snaps() {
  if (shots.taj) return; const s = new T3.Scene(), c = new T3.PerspectiveCamera(24, 1, .1, 20), m = new Amoo(), h = new T3.HemisphereLight('#ffffff', '#d8b09c', 2.2), u = new T3.DirectionalLight('#fff0d2', 2.4); u.position.set(-2, 4, 5); s.add(h, u, m.g); for (let i = 0; i < 30; i++) m.step(.03); const N = 220, q = document.createElement('canvas'), pr = renderer.getPixelRatio(); q.width = q.height = N; renderer.setPixelRatio(1); renderer.setSize(N, N, false); renderer.setRenderTarget(null); renderer.setClearColor(0, 0); const g = q.getContext('2d');
  const shot = id => { m.step(.001); renderer.clear(); renderer.render(s, c); g.clearRect(0, 0, N, N); g.drawImage(renderer.domElement, 0, 0); shots[id] = q.toDataURL('image/webp', .85); }; c.position.set(0, .86, 2.15); c.lookAt(0, .8, 0); for (const k of SABIL) { m.sabil(k.id); shot(k.id); } m.sabil(Store.sab); c.position.set(0, 1.12, 3.1); c.lookAt(0, 1.02, 0); for (const k of KOLAHA) { m.kolah(k.id); shot(k.id); } renderer.setPixelRatio(pr); renderer.setSize(viewW, viewH, false); Film.size(); Film.draw();
}
function shop() {
  snaps(); const card = k => ({ id: k.id, name: k.name, price: k.price, pic: `<img src="${shots[k.id]}" alt="">` }), sb = id => SABIL.some(k => k.id === id); Kif.shop({ title: 'سبیل‌فروشی', note: 'برای عمو سبیل و کلاه بخر. با سکه‌های همه‌ی بازی‌ها می‌شه.', parts: [{ title: 'سبیل', goods: SABIL.map(card) }, { title: 'کلاه', goods: KOLAHA.map(card) }],
    have: daram, use: id => id === (sb(id) ? Store.sab : Store.hat), tap(id, fr) { if (fr) { Store.own.push(id); SFX.buy(); } else SFX.pop2(); if (sb(id)) { Store.sab = id; amoo.sabil(id); amoo.tab = 1; } else { Store.hat = id; amoo.kolah(id); } Store.save(); amoo.go('khande', 1.5); if (fr) return 'مبارکِ عمو باشه!'; } });
}

/* ---------- برگه‌ی بزرگ‌ترها ---------- */
function parents() {
  const S = Kif.sheet('برای بزرگ‌ترها'), B = S.body, el = (t, x, c) => { const e = document.createElement(t); if (x) e.textContent = x; if (c) e.className = c; return e; }; B.classList.add('par'); if (window.Pej) { const q = el('div', '', 'pej'); q.dataset.pej = 'zanjir'; B.append(q); Pej.fill(q); }
  const good = c => (Store.w[c] || [0, 0])[1] > 3, n = ALEF.filter(c => dorOf(c)).length, g = ALEF.filter(good).length; B.append(el('h3', 'چی یاد گرفته؟'), el('p', n ? fa(n) + ' حرف رو بازی کرده و ' + fa(g) + ' تاش رو چند بار بدونِ کمک شناخته (سبزها). بزن تا اسم و صداش رو بشنوی:' : 'هر حرف سه دور داره: اول شکلِ بزرگ و کلمه‌هاش، بعد شکلِ کوچیک، بعد صدا و ترتیبش. غلط زدن جریمه نداره. بزن تا اسم و صداش رو بشنوی:'));
  const t = el('div', '', 'alf'); for (const c of ALEF) { const b = el('button', '', good(c) ? 'got' : dorOf(c) ? 'did' : ''), s = el('span'); s.innerHTML = harfSvg(c) + harfSvg(small(c)); b.append(s, el('small', 'اسم: ' + NAMFA[c]), el('small', 'صدا: ' + AVAFA[c])); b.onclick = async () => { SFX.init(); SFX.load(small(c)); const d = SFX.voice('n-' + c, 1, true); setTimeout(() => SFX.voice('s-' + c, 1, true), (d + .35) * 1000); }; t.append(b); } B.append(t, el('p', 'اسمِ حرف با صداش فرق داره: اسمِ B «بی»ـه، ولی توی ball صدای «ب» می‌ده.'));
  B.append(el('h3', 'وقتِ بازیِ هر روز'), el('p', 'بعدش عمو خوابش می‌گیره. امروز ' + fa(round(Store.sec / 60)) + ' دقیقه بازی شده.')); const q = el('div', '', 'seg'); for (const [v, x] of [[10, '۱۰ دقیقه'], [20, '۲۰ دقیقه'], [30, '۳۰ دقیقه'], [0, 'آزاد']]) { const b = el('button', x); b.setAttribute('aria-pressed', Store.limit === v); b.onclick = () => { Store.limit = v; Store.save(); SFX.tapUi(); for (const e of q.children) e.setAttribute('aria-pressed', e === b); }; q.append(b); } B.append(q);
  B.append(el('h3', 'صدا')); const r = el('div', '', 'row'), t1 = el('button', 'امتحان صدا'), t2 = el('button', 'صدا نمیاد؟ از راه دیگه'); t1.onclick = () => { SFX.init(); if (Store.muted) UI.mute(false); SFX.voice('hello0', 1, true); }; t2.onclick = () => { SFX.init(); if (Store.muted) UI.mute(false); SFX.other(); Store.way = SFX.way; Store.save(); SFX.voice('hello0', 1, true); }; r.append(t1, t2); B.append(r);
}

/* ---------- حلقه ---------- */
let slow = 0, low = 0, lastT = 0, ambT = 0;
function ambient(dt) { if (!R || (ambT -= dt) > 0) return; const y = 3 + Math.random() * 3, x = (Math.random() - .5) * 7, z = -4 + Math.random() * 5; ambT = .5; if (R.amb === 'snow') { ambT = .1; FX.put(x, 7, z, .1, -1.1 - Math.random() * .5, 0, .035 + Math.random() * .03, 6, '#ffffff', { w: 2 }); } else if (R.amb === 'bubble') { ambT = .5; FX.put(x, 0, z - 2, 0, .7 + Math.random() * .5, 0, .05 + Math.random() * .06, 5, pick(['#d8f6ff', '#ffffff']), { w: 2 }); } else if (R.amb === 'leaf') { ambT = .7; FX.put(x, 6.5, z, .4, -.9, 0, .075, 7, pick(['#e2502e', '#f0a52e', '#e8c03a']), { w: 6, flat: 1 }); } else if (R.amb === 'petal') { ambT = .7; FX.put(x, 6.5, z, .3, -.8, 0, .06, 7, pick(['#ffb8d0', '#ffffff', '#ff9fc0']), { w: 6, flat: 1 }); } else if (R.amb === 'spark') { ambT = .6; FX.put(x, y, -4, 0, .1, 0, .045, 1.6, pick(['#fff3a0', '#ffffff']), {}); } }
function step(dt) {
  G.now += dt; stepTweens(dt); stepIdle(dt); if (G.st === 'play' || G.st === 'avaz') Store.sec += dt; const m = SFX.talking ? G.mouth : '', v = m ? SFX.level : 0; UI.talk(!!m); amoo.talk = m === 'a' ? v : 0; if (G.yar) { G.yar.talk = m && m !== 'a' && !G.talker ? v : 0; G.yar.step(dt); } if (G.talker) G.talker.talk = m && m !== 'a' ? v : 0; amoo.step(dt); for (let i = 0; i < G.live.length; i++) G.live[i](dt); for (const f of R.anim) f(G.now, dt); ambient(dt); FX.step(dt); Look.uTime.value = G.now; placeCam(dt);
}
function loop(now) {
  requestAnimationFrame(loop); const ms = now - lastT; lastT = now; if (document.hidden || window.__MANUAL__) return; let dt = min(.1, max(0, ms / 1000)); if (!G.paused) while (dt > 0) { const h = min(dt, .034); step(h); dt -= h; } if (G.cover) { slow = 0; return; } Film.draw();
  if (ms > 34 && ms < 200) slow++; else slow = max(0, slow - 1); if (slow > 60 && low < 3) { slow = 0; lighter(low + 1); Store.low = low; Store.save(); }
}
function lighter(k) { low = k; dpr = min(devicePixelRatio || 1, [2, 1.5, 1.2, 1][k]); if (k >= 2) { sun.shadow.mapSize.set(768, 768); if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; } } if (k >= 3) sun.castShadow = false; Film.drop(k); resize(); }
function resize() { viewW = innerWidth; viewH = innerHeight; if (!renderer) return; renderer.setPixelRatio(dpr); renderer.setSize(viewW, viewH, false); Film.size(); cam.aspect = viewW / viewH; cam.updateProjectionMatrix(); }
let wasWide = null; function reflow() { resize(); const w = wide(); if (w !== wasWide && wasWide !== null) { wasWide = w; if (G.st === 'menu') return menu(); if (G.st === 'play') return play(G.c, G.r, G.s); if (G.st === 'avaz') return avaz(); } wasWide = w; if (G.st === 'play') Cam.base = frame(G.B[G.s]); else if (G.st === 'avaz') Cam.base = frame('avaz'); else Cam.base = frame(G.st === 'menu' ? 'menu' : G.st === 'over' ? 'over' : 'sleep'); Cam.cur = null; }
/* دکمه‌های «نگه دار» */
function holdable(b, f) { let t = 0; const off = () => { clearTimeout(t); b.classList.remove('on'); }; b.addEventListener('pointerdown', e => { SFX.init(); b.classList.add('on'); clearTimeout(t); t = setTimeout(() => { off(); SFX.tapUi(); f(e); }, 900); }); for (const e of ['pointerup', 'pointerleave', 'pointercancel']) b.addEventListener(e, off); b.addEventListener('click', e => { e.preventDefault(); if (e.detail === 0) f(e); }); b.addEventListener('contextmenu', e => e.preventDefault()); }
function boot() {
  Store.load(); $('home').style.visibility = HOSTED ? '' : 'hidden'; const go = $('go'), fail = () => { const h = document.querySelector('#start h2'); if (h) h.textContent = 'گرافیکِ گوشی باز نشد؛ دوباره بزن'; go.disabled = false; go.onclick = () => location.reload(); }; Kif.pill($('purse')); Kif.pill($('purse2')); Kif.snd.win = () => SFX.coin(); Kif.snd.lose = n => n ? SFX.fine() : SFX.boing(); $('ttl').innerHTML = [...'ABC'].map(c => harfSvg(c)).join('');
  try { renderer = new T3.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__TEST__ }); } catch (e) { return fail(); } renderer.shadowMap.enabled = true; renderer.shadowMap.type = T3.PCFSoftShadowMap; dpr = min(devicePixelRatio || 1, 2); canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); wipe(); $('start').hidden = false; fail(); });
  FX.init(); Film.init(); resize(); wasWide = wide(); const weak = (navigator.deviceMemory || 8) <= 3 || (navigator.hardwareConcurrency || 8) <= 4; if (Store.low && Store.plays % 9 === 8) Store.low--; lighter(TEST ? 0 : max(Store.low, weak ? 1 : 0)); UI.mute(Store.muted); if (Store.way) SFX.by(Store.way); amoo.sabil(Store.sab); amoo.kolah(Store.hat); menu(); go.disabled = false;
  let rt = 0; addEventListener('resize', () => { clearTimeout(rt); resize(); rt = setTimeout(reflow, 160); }); canvas.addEventListener('pointerdown', onDown); addEventListener('pointermove', onMove); addEventListener('pointerup', onUp); addEventListener('pointercancel', onUp); for (const t of ['touchstart', 'touchmove']) document.addEventListener(t, e => { if (!e.target.closest('button,a,.scr,.kif-s')) e.preventDefault(); }, { passive: false }); document.addEventListener('contextmenu', e => e.preventDefault()); document.addEventListener('gesturestart', e => e.preventDefault());
  const on = (id, f) => { $(id).onclick = () => { SFX.init(); SFX.tapUi(); f(); }; }; on('go', async () => { if (G.st !== 'menu') return; if (rest()) return; const c = fresh(); G.st = 'go'; amoo.go('yay'); if (SFX.ready('omumi')) { G.mouth = 'a'; const n = SFX.voice((Store.plays ? 'again' : 'hello') + floor(Math.random() * 2)); await wait(max(.7, n + .1)); } play(c); });
  on('bAlbum', () => album.open('start')); on('alX', () => album.close()); on('eA', () => album.open('end')); on('bAvaz', () => rest() || avaz()); on('bPause', () => pause(true)); on('pG', () => pause(false)); on('pH', () => { G.paused = false; SFX.hold(false, true); menu(); }); on('slH', menu); on('eH', menu); $('say').onclick = () => { SFX.init(); if (again) again(); };
  holdable($('bShop'), shop); holdable($('bPar'), parents); if (window.Khoroj) Khoroj.tap = () => { SFX.init(); SFX.tapUi(); }; holdable($('slG'), () => { Store.sec = 0; Store.save(); menu(); }); document.querySelectorAll('.mute').forEach(b => { b.onclick = () => { SFX.init(); UI.mute(!Store.muted); if (!Store.muted) { G.mouth = 'a'; SFX.voice('bravo0', 1, true); } }; });
  document.addEventListener('visibilitychange', () => { Store.save(); if (document.hidden) { if (G.st === 'play' || G.st === 'avaz') pause(true); if (!G.paused) SFX.hold('page'); } else if (!G.paused) SFX.hold(false); }); addEventListener('keydown', e => { if (e.key === 'Escape') pause(!G.paused); });
  requestAnimationFrame(t => { lastT = t; loop(t); }); if (TEST || window.__TEST__) window.ZANJ = { G, Store, SFX, UI, Cam, Film, FX, amoo, play, menu, step, enter, frame, place, clear, BAZIHA, BARNAME, SEQ, nextUp, dorOf, hitAt, toScreen, toS, shop, parents, album, rest, finish, onDown, avaz, R: () => R, info: () => ({ ...renderer.info.render, geo: renderer.info.memory.geometries, tex: renderer.info.memory.textures }) };
}
boot();
