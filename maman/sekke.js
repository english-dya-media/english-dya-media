/* =====================================================================
   حافظه‌ی گوشی، سطح‌ها، سکه‌ها، نوبتِ جاها و مغازه
   ===================================================================== */
/* سطح‌ها. rate تندی حرف مامان، T زمان هر دستور و min کمترینش در مرحله‌ی ۵۰، rev چند ثانیه بعد از حرفش نوشته بیاید (۹۹ یعنی نیاید)،
   two و no احتمال دستور دوتایی و «دست نزن» در اولین و آخرین مرحله، hints کمک مجانی، x ضریب سکه.
   سکه‌ها در کیفِ مشترکِ همه‌ی بازی‌هاست (lib/kif.js)؛ نرخ‌ها با بقیه‌ی بازی‌ها جور شده، جدولش در README است */
const LV = {
  1: { fa: 'آسون', sub: 'مامان آروم حرف می‌زنه، نوشته‌ش هم زود میاد و وقتت زیاده.', color: '#1f9c95', rate: .86, T: 13, min: 9, rev: .5, two: [0, .2], no: [.06, .14], hints: 3, x: 1 },
  2: { fa: 'متوسط', sub: 'مامان عادی حرف می‌زنه، نوشته‌ش دیرتر میاد و گاهی دو تا کار با هم می‌خواد.', color: '#f0930f', rate: 1, T: 10.5, min: 6.8, rev: 2.1, two: [.16, .42], no: [.12, .18], hints: 2, x: 2 },
  3: { fa: 'سخت', sub: 'مامان تند حرف می‌زنه و نوشته‌ای در کار نیست. فقط گوش کن!', color: '#e2334d', rate: 1.13, T: 8.6, min: 5.4, rev: 99, two: [.36, .6], no: [.16, .21], hints: 1, x: 3 },
};
const Store = {
  /* st: ستاره‌ی هر مرحله، یک رشته‌ی رقم برای هر سطح. ear: یک بار گفته که صدای مامان را می‌شنود، way: از کدام راه */
  key: 'maman-v3', v: 4, ear: 0, way: '', get coins() { return Kif.n; }, set coins(n) { Kif.n = n; }, lvl: 0, st: { 1: '', 2: '', 3: '' }, plays: 0, muted: false, seen: {}, tut: 0, count: 0, bag: [], last: '', own: ['slipper'], arm: 'slipper', low: 0,
  load() {
    try {
      const d = JSON.parse(localStorage.getItem(this.key) || localStorage.getItem('maman-v2') || 'null') || {}, n = (v, q) => Number.isFinite(v) && v >= 0 ? Math.floor(v) : q, L = v => Array.isArray(v) ? v.filter(x => typeof x === 'string') : []; // وسیله‌های نسخه‌ی قبلی می‌مانند
      this.lvl = LV[d.lvl] ? d.lvl : 0; for (const k in LV) { const q = /^[1-3]{0,50}/.exec(String(d.st && d.st[k] || '')); this.st[k] = q ? q[0] : ''; } this.plays = n(d.plays, 0); this.muted = !!d.muted && d.v >= 4; this.ear = d.ear ? 1 : 0; this.way = d.way === 'ac' || d.way === 'tag' ? d.way : ''; this.seen = d.seen && typeof d.seen === 'object' ? d.seen : {}; this.tut = n(d.tut, 0); this.count = n(d.count, 0); this.bag = L(d.bag); this.last = String(d.last || '');
      this.own = ['slipper', ...L(d.own).filter(a => a !== 'slipper' && ARMS[a])]; this.arm = this.own.includes(d.arm) ? d.arm : 'slipper'; this.low = min(3, n(d.low, 0));
    } catch (e) {}
  },
  save() { try { const { v, ear, way, lvl, st, plays, muted, seen, tut, count, bag, last, own, arm, low } = this; localStorage.setItem(this.key, JSON.stringify({ v, ear, way, lvl, st, plays, muted, seen, tut, count, bag, last, own, arm, low })); } catch (e) {} },
};
const Lv = () => LV[Store.lvl] || LV[1];

/* صفحه‌ی اول هر بار در یک جای دیگر باز می‌شود: همه‌ی جاها یک دور می‌آیند و بعد از نو بُر می‌خورند */
const Order = {
  next() { let bag = Store.bag.filter(id => ROOMS.some(r => r.id === id)); if (!bag.length) bag = shuffle(ROOMS.map(r => r.id)); if (bag.length > 1 && bag[0] === Store.last) bag.push(bag.shift()); const id = bag.shift(); Store.bag = bag; Store.last = id; Store.save(); return ROOMS.find(r => r.id === id); },
};

/* کیف سکه: شمارنده وقتی بالا می‌رود که خودِ سکه‌ها برسند */
const Purse = {
  shown: 0, left: 0,
  paint() { $('coinN').textContent = fa(this.shown); document.querySelectorAll('.bank').forEach(b => { b.textContent = fa(Store.coins); }); },
  sync() { this.shown = Store.coins; this.left = 0; this.paint(); },
  kick(c) { const e = $('purse'); e.classList.remove('hit', 'cut'); void e.offsetWidth; e.classList.add(c); },
  win(n, at, label = '') {
    if (!n) return; Store.coins += n; G.won += n; Store.save(); const k = clamp(n, 1, 12), per = n / k; this.left += k;
    Coin3.fly(k, at, false, () => { this.left--; this.shown = this.left <= 0 ? Store.coins : min(Store.coins, this.shown + per); $('coinN').textContent = fa(round(this.shown)); this.kick('hit'); SFX.coin(); });
    const p = toScreen(...at); UI.pop(p.x, p.y - 46, (label ? label + ' ' : '') + '+' + fa(n), 'win');
  },
  /* جریمه یا خرج؛ to جایی که سکه‌ها می‌روند. برمی‌گرداند چند تا کم شد */
  lose(n, to, fine = true) {
    n = min(n, Store.coins); if (n <= 0) return 0; Store.coins -= n; if (fine) G.fined += n; Store.save(); this.left = 0; this.shown = Store.coins; this.paint(); this.kick('cut'); SFX.fine(); Coin3.fly(clamp(n, 1, 9), to, true); const r = $('purse').getBoundingClientRect(); if (r.width) UI.pop(r.right + 42, r.top + 28, '−' + fa(n), 'fine', 4); return n;
  },
};
Kif.on((n, k) => { if (!k && !Purse.left) Purse.sync(); }); // در بازی دیگری جمع یا خرج شده

/* ---------- مغازه: چیزی که مامان پرت می‌کند ---------- */
const slipperOf = c => { const t = toy((b, d) => { slipperShape(b, d, c); for (let i = 0; i < 9; i++) { if (i === 3 || i === 4) continue; const z = -.155 + i * .041, w = [.07, .1, .1, 0, 0, .12, .145, .145, .1][i]; for (const s of [-1, 1]) d.box(c.dk, w / 2, .01, .011, s * w / 4, -.007, z, { ry: s * .3, r: .004 }); } }, M.fat), m = panel(cached('mom' + c.txt, () => canvasTex(256, 128, (g, w, h) => { g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(w / 2, h / 2, w / 2 - 6, h / 2 - 6, 0, 0, TAU); g.fill(); g.fillStyle = c.txt; g.font = '900 78px Vazirmatn, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('MOM', w / 2, h / 2 + 4); })), .1, .05, 0, -.0095, -.01, { alpha: 1 }); m.rotation.set(PI / 2, 0, 0); m.castShadow = false; t.add(m); return t; };
/* وسیله‌ی معمولی: رویش به طرف ما، سرش به طرف بیرونِ دست */
const thingOf = (id, s = .46, rz = 0) => { const it = makeItem(id), t = it.toy, g = new T3.Group(), q = new T3.Group(); t.rotation.x = 0; t.position.set(0, 0, 0); t.updateMatrixWorld(true); const b = new T3.Box3().setFromObject(t), c = b.getCenter(new T3.Vector3()), k = s / max(b.max.x - b.min.x, b.max.y - b.min.y); t.position.set(-c.x, -c.y, -c.z); q.rotation.z = rz; q.add(t); g.rotation.x = PI / 2; g.scale.setScalar(k); g.add(q); const o = new T3.Group(); o.add(g); return o; };
const ARMS = {
  slipper: { fa: 'دمپایی', en: 'slipper', price: 0, say: 'شَتَرَق!', sfx: 'smack', mk: () => slipperOf(SLIP.blue) },
  fluffy: { fa: 'دمپایی پشمالو', en: 'fluffy slipper', price: 15, say: 'پَرپَر!', sfx: 'pouf', mk: () => slipperOf(SLIP.pink) },
  pillow: { fa: 'بالش', en: 'pillow', price: 25, say: 'پُففف!', sfx: 'pouf', thing: 1, mk: () => thingOf('pillow', .56) },
  shoe: { fa: 'کفش', en: 'shoe', price: 35, say: 'تَق!', sfx: 'smack', thing: 1, mk: () => thingOf('shoe', .5, .5) },
  fish: { fa: 'ماهی', en: 'fish', price: 50, say: 'شِلِپ!', sfx: 'splat', thing: 1, mk: () => thingOf('fish', .6, 1.2) },
  pot: { fa: 'قابلمه', en: 'pot', price: 70, say: 'دَنگ!', sfx: 'clang', thing: 1, mk: () => thingOf('pot', .5) },
  tiger: { fa: 'دمپایی پلنگی', en: 'leopard slipper', price: 90, say: 'خِررر!', sfx: 'smack', mk: () => slipperOf(SLIP.tiger) },
  cake: { fa: 'کیک', en: 'cake', price: 120, say: 'شِلِپ!', sfx: 'splat', goo: '#fff4e4', thing: 1, mk: () => thingOf('cake', .5) },
  gold: { fa: 'دمپایی طلا', en: 'golden slipper', price: 250, say: 'دینگ!', sfx: 'clang', mk: () => slipperOf(SLIP.gold) },
};
/* عکس سه‌بعدی یک وسیله روی یک canvas کوچک */
const Thumb = {
  draw(cv, obj, o = {}) {
    const W = 232, H = 208; if (!this.s) { this.s = new T3.Scene(); const h = new T3.HemisphereLight('#ffffff', '#e0b8a0', 2.3), d = new T3.DirectionalLight('#fff4e0', 2.6); d.position.set(-2.5, 4, 5); this.s.add(h, d); this.c = new T3.PerspectiveCamera(26, W / H, .1, 20); this.rt = new T3.WebGLRenderTarget(W, H, { samples: 4 }); this.px = new Uint8Array(W * H * 4); }
    const g = new T3.Group(); g.add(obj); g.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ'); this.s.add(g); g.updateMatrixWorld(true); const b = new T3.Box3().setFromObject(g), c = b.getCenter(new T3.Vector3()), r = b.getBoundingSphere(new T3.Sphere()).radius * (o.k || .84); this.c.position.set(c.x, c.y + r * .7, c.z + r / Math.tan(13 * PI / 180)); this.c.lookAt(c); this.c.updateMatrixWorld();
    const a = renderer.getClearAlpha(), k = renderer.getClearColor(new T3.Color()); renderer.setClearColor(0, 0); renderer.setRenderTarget(this.rt); renderer.render(this.s, this.c); renderer.readRenderTargetPixels(this.rt, 0, 0, W, H, this.px); renderer.setRenderTarget(null); renderer.setClearColor(k, a); this.s.remove(g);
    const x = cv.getContext('2d'), im = x.createImageData(W, H), L = this.lut || (this.lut = Uint8ClampedArray.from({ length: 256 }, (_, i) => { const v = i / 255; return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); })); for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) { const s = ((H - 1 - y) * W + i) * 4, t = (y * W + i) * 4, al = this.px[s + 3]; for (let q = 0; q < 3; q++) im.data[t + q] = al ? L[min(255, round(this.px[s + q] * 255 / al))] : 0; im.data[t + 3] = al; } cv.width = W; cv.height = H; x.putImageData(im, 0, 0);
  },
};
const Shop = {
  from: 'start',
  open(from) { this.from = from; $(from).hidden = true; $('shop').hidden = false; $('wares').scrollTop = 0; this.fill(); },
  close() { $('shop').hidden = true; $(this.from).hidden = false; Purse.sync(); },
  fill() {
    Purse.sync(); const w = $('wares'), first = !w.children.length;
    for (const id in ARMS) {
      const A = ARMS[id]; let b = w.querySelector(`[data-a="${id}"]`);
      if (first) { b = document.createElement('button'); b.dataset.a = id; b.innerHTML = `<canvas></canvas><b>${A.fa}</b><em lang="en">${A.en}</em><span></span>`; w.append(b); b.onclick = () => this.tap(id, b); try { Thumb.draw(b.firstChild, A.mk(), A.thing ? { rx: -1.32, ry: -.4, k: .7 } : { rx: .82, ry: .5, k: .62 }); } catch (e) { if (TEST) console.error(e); } }
      const own = Store.own.includes(id), use = Store.arm === id, far = !own && Store.coins < A.price; b.className = (own ? 'own' : '') + (use ? ' use' : '') + (far ? ' far' : ''); b.lastChild.innerHTML = use ? '<u>دست مامانه</u>' : own ? '<u>بده دستش</u>' : `<svg class="ci"><use href="#coin"/></svg><u>${fa(A.price)}</u>`;
    }
  },
  tap(id, b) {
    const A = ARMS[id]; if (Store.arm === id) { SFX[A.sfx](); return; }
    if (!Store.own.includes(id)) { if (Store.coins < A.price) { SFX.bad(); UI.toast(fa(A.price - Store.coins) + ' سکه‌ی دیگه لازم داری'); b.animate([{ translate: '0' }, { translate: '-7px' }, { translate: '7px' }, { translate: '0' }], { duration: 260 }); return; } Store.coins -= A.price; Store.own.push(id); SFX.buy(); UI.toast(A.say); } else SFX[A.sfx]();
    Store.arm = id; Store.save(); setArm(id); this.fill();
  },
};
/* مدل را هم به دست مامان می‌دهد و هم به چیزی که به صفحه می‌خورد */
function setArm(id) { const A = ARMS[id] || ARMS.slipper; for (const g of [mom.slip, fly]) { g.clear(); g.add(A.mk()); } }
