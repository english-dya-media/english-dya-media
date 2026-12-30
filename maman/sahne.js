/* =====================================================================
   صحنه: دوربین، نور، ذره‌ها و جلوه‌ها
   ===================================================================== */
let renderer = null, viewW = 1, viewH = 1, dpr = 1;
scene.background = new T3.Color('#ffc64d');
const canvas = $('c'), cam = new T3.PerspectiveCamera(46, 1, .2, 60);
const hemi = new T3.HemisphereLight('#ffffff', '#c9a08c', 2.05), sun = new T3.DirectionalLight('#fff0d2', 2.35);
scene.add(hemi, sun, sun.target); sun.castShadow = true; sun.position.set(-4.2, 8.5, 9.5); sun.target.position.set(0, 0, 2.4); sun.shadow.bias = -.0007; sun.shadow.normalBias = .035; sun.shadow.radius = 3.4;
{ const s = sun.shadow.camera; s.left = -5.5; s.right = 5.5; s.top = 5.2; s.bottom = -4.6; s.near = 2; s.far = 24; sun.shadow.mapSize.set(1536, 1536); }

/* حال‌وهوای هر جا: نور آسمون، نور زمین، آفتاب، شدت‌ها، رنگ پشت صحنه و پرداخت آخر تصویر */
const MOOD = {
  home: { sky: '#ffffff', ground: '#d8b09c', sun: '#fff0d2', hi: 2.05, si: 2.45, at: [-4.2, 8.5, 9.5], bg: '#ffc64d', film: {} },
  day: { sky: '#e4f2ff', ground: '#d9c08e', sun: '#fff0cc', hi: 2.0, si: 3.0, at: [-5.2, 8.6, 7.4], bg: '#8fd3f7', film: { bloom: .13, sat: 1.12, vig: .1 } },
  sea: { sky: '#dff3ff', ground: '#f0d9a6', sun: '#fff3d0', hi: 2.05, si: 3.1, at: [-5.4, 8.8, 6.4], bg: '#7fd0f5', film: { bloom: .15, sat: 1.12, vig: .08 } },
  dusk: { sky: '#ffd9c9', ground: '#b58a9a', sun: '#ffc27a', hi: 1.75, si: 3.0, at: [-7.2, 5.4, 7.2], bg: '#ffab7a', film: { bloom: .2, sat: 1.14, vig: .16, tint: [1.03, .99, .97] } },
  snowy: { sky: '#eaf4ff', ground: '#c4d6ee', sun: '#fff6e6', hi: 1.85, si: 2.2, at: [-5.6, 7.4, 7.2], bg: '#cfe6f7', film: { bloom: .1, sat: 1.14, vig: .1 } },
  moon: { sky: '#cfd6ff', ground: '#8a86b0', sun: '#fff6e6', hi: 1.7, si: 2.9, at: [-5.8, 7.4, 7], bg: '#140f3a', film: { bloom: .2, sat: 1.12, vig: .2 } },
  spooky: { sky: '#c4b4ff', ground: '#6a4a8a', sun: '#d2dcff', hi: 1.75, si: 2.1, at: [-5.4, 7.6, 7.4], bg: '#2a1a4a', film: { bloom: .24, sat: 1.14, vig: .24, tint: [1, .98, 1.04] } },
  deep: { sky: '#c4f4ff', ground: '#4a8aa8', sun: '#eaffff', hi: 1.9, si: 2.3, at: [-3.2, 9.4, 6.6], bg: '#1f8fc4', film: { bloom: .18, sat: 1.14, vig: .2, tint: [.93, 1.02, 1.06] } },
  yalda: { sky: '#ffe4cc', ground: '#a8685a', sun: '#ffd6a0', hi: 1.75, si: 2.2, at: [-4.2, 8.5, 9.5], bg: '#8a2f3a', film: { bloom: .2, sat: 1.12, vig: .24 } },
  cool: { sky: '#eef8ff', ground: '#a9c4ce', sun: '#fff6e6', hi: 1.8, si: 2.5, at: [-3.6, 9, 9], bg: '#bfe6ee', film: { bloom: .12, sat: 1.1, vig: .14 } },
  hall: { sky: '#f2f7ff', ground: '#b9b3bd', sun: '#fff6e4', hi: 2.1, si: 2.35, at: [-4.4, 8.6, 8.4], bg: '#bcd9ee', film: { bloom: .13, sat: 1.08, vig: .13 } },
  party: { sky: '#fff0fb', ground: '#c79ab8', sun: '#ffe9cf', hi: 1.95, si: 2.3, at: [-4.2, 8.5, 9.5], bg: '#ff9ec4', film: { bloom: .2, sat: 1.12, vig: .18 } },
};
/* ساعتِ روز: سطح آسون روز است، متوسط غروب، سخت شب با نور چراغ. out بیرون خانه، in جاهای سقف‌دار */
const HOUR = [null,
  { out: { sky: '#ffc9b4', ground: '#a4748c', sun: '#ffa956', hi: 1.72, si: 2.95, at: [-7.6, 5.0, 6.8], bg: '#ff9d72', film: { bloom: .2, sat: 1.14, vig: .17, tint: [1.04, .985, .96] } }, in: { sky: '#ffdfc6', ground: '#b48484', sun: '#ffb870', hi: 1.8, si: 2.4, at: [-6.4, 6.2, 8.2], bg: '#ffb27a', film: { bloom: .18, sat: 1.1, vig: .2, tint: [1.03, .99, .965] } } },
  { out: { sky: '#8c9cff', ground: '#403a7c', sun: '#ffdcb0', hi: 1.36, si: 1.85, at: [-3.2, 7.2, 9.0], bg: '#1d1f52', film: { bloom: .26, sat: 1.12, vig: .26, tint: [.97, .975, 1.06] } }, in: { sky: '#c9c2ff', ground: '#6a4a78', sun: '#ffd7a0', hi: 1.45, si: 2.0, at: [-3.0, 8.0, 9.2], bg: '#2a2358', film: { bloom: .24, sat: 1.12, vig: .28, tint: [1.01, .985, 1.02] } } }];
const FIXED = new Set(['moon', 'spooky', 'deep', 'yalda']), OUTSIDE = new Set(['day', 'sea', 'snowy', 'dusk']);
const moodAt = (name, h) => { const a = MOOD[name] || MOOD.home; if (!h || FIXED.has(name)) return a; const out = OUTSIDE.has(name), b = HOUR[h][out ? 'out' : 'in'], t = out ? .88 : .8, c = k => '#' + new T3.Color(a[k]).lerp(new T3.Color(b[k]), t).getHexString(), f = { ...FILM0, ...a.film }, F = {}; for (const k in b.film) F[k] = Array.isArray(b.film[k]) ? b.film[k] : lerp(f[k], b.film[k], .8); return { sky: c('sky'), ground: c('ground'), sun: c('sun'), bg: c('bg'), hi: lerp(a.hi, b.hi, t), si: lerp(a.si, b.si, t), at: a.at.map((v, i) => lerp(v, b.at[i], t)), film: { ...a.film, ...F } }; };
const FILM0 = { ...Film.g };
/* چراغ خونه: خاموش که بشود شب آبی می‌شود، ولی چیزها هنوز دیده می‌شوند */
const Light = {
  k: 1, m: MOOD.home, night: [new T3.Color('#6f86ff'), new T3.Color('#2c1f66'), new T3.Color('#9fb4ff')],
  /* hour: صفر روز، یک غروب، دو شب */
  use(name, hour = 0) { const h = FIXED.has(name) ? 0 : hour, m = this.m = moodAt(name, h), dof = Film.g.dof; Look.uHour.value = h; viewMat.color.set(['#ffffff', '#ffab84', '#4f5fae'][h]); Object.assign(Film.g, FILM0, m.film, { dof, near: Film.g.near, far: Film.g.far }); sun.position.set(...m.at); scene.background.set(m.bg); this.set(this.k); },
  set(k) { this.k = k; const m = this.m, n = this.night; hemi.color.lerpColors(n[0], C(m.sky), k); hemi.groundColor.lerpColors(n[1], C(m.ground), k); sun.color.lerpColors(n[2], C(m.sun), k); hemi.intensity = lerp(1.1, m.hi, k); sun.intensity = lerp(.4, m.si, k); Film.g.bloom = lerp(.3, (m.film.bloom || FILM0.bloom), k); Look.uDay.value = k; },
  go(v) { const a = this.k; return tween(.3, k => this.set(lerp(a, v ? 1 : 0, k))); },
};

/* دوربین: عرض اتاق همیشه کامل دیده می‌شود و زاویه طوری حساب می‌شود که از زیر حباب حرف تا پایین صفحه پر باشد.
   shake لرزش، goal نزدیک شدن به یک نقطه */
const Cam = { base: { x: 0, y: 1.3, z: 2.4, d: 11, pitch: .45 }, cur: null, goal: null, shake: 0, top: 190, W: 4.62, zb: 5.75 };
function solveCam() {
  const side = viewW > viewH * 1.15 && viewH < 560; const safe = (id, k, less) => max(0, (parseFloat(getComputedStyle($(id))[k]) || 0) - less), sat = safe('hud', 'paddingTop', 10), sab = safe('learn', 'bottom', 12); Cam.top = (side ? 16 : viewH <= 620 ? 168 : 190) + sat; // گوشیِ خوابیده: حباب کنار است و اتاق همه‌ی ارتفاع را می‌گیرد
  const a = viewW / viewH, T = Math.tan(cam.fov * PI / 360), B = Cam.base, yt = 1 - 2 * Cam.top / viewH, yb = -.95 + 2 * sab / viewH;
  const scr = (y, z, cy, d, p) => ((y - cy) * cos(p) - (z - B.z) * sin(p)) / (d - (y - cy) * sin(p) - (z - B.z) * cos(p)) / T; // جای یک نقطه روی صفحه، ۱- تا ۱
  const fit = (d, p) => { let lo = -2, hi = 6; for (let i = 0; i < 30; i++) { const m = (lo + hi) / 2; if (scr(0, Cam.zb, m, d, p) > yb) lo = m; else hi = m; } return (lo + hi) / 2; };
  let d = Cam.W / (2 * T * a), p = .56, cy = fit(d, p); const up = () => scr(2.98, 0, cy, d, p);
  for (; p > (side ? .52 : .36) && up() > yt; p -= .01) cy = fit(d, p); // صفحه‌ی کوتاه: نگاه صاف‌تر
  for (let i = 0; i < 80 && up() > yt; i++) { d *= 1.02; cy = fit(d, p); } // هنوز جا نشد: عقب‌تر
  Object.assign(B, { x: side ? -2 * T * a * d * .172 : 0, y: cy, d, pitch: p }); if (!Cam.cur) Cam.cur = { ...B };
}
function placeCam(dt = 0) {
  const c = Cam.cur, g = Cam.goal ? { ...Cam.base, ...Cam.goal } : Cam.base, f = 1 - exp(-5 * dt); for (const k in Cam.base) c[k] = dt ? lerp(c[k], g[k], f) : g[k];
  const s = Cam.shake, ox = s * .2 * sin(s * 71), oy = s * .2 * sin(s * 53 + 1); Cam.shake = max(0, s - dt * 1.9);
  cam.position.set(c.x + ox, c.y + sin(c.pitch) * c.d + oy, c.z + cos(c.pitch) * c.d); cam.lookAt(c.x + ox, c.y + oy, c.z); cam.updateMatrixWorld();
}
function resize() { viewW = innerWidth; viewH = innerHeight; if (!renderer) return; renderer.setPixelRatio(dpr); renderer.setSize(viewW, viewH, false); Film.size(); cam.aspect = viewW / viewH; cam.updateProjectionMatrix(); solveCam(); placeCam(); }
const _p = new T3.Vector3();
function toScreen(x, y, z) { _p.set(x, y, z).project(cam); return { x: (_p.x + 1) / 2 * viewW, y: (1 - _p.y) / 2 * viewH }; }
/* مستطیل روی صفحه برای یک جعبه‌ی فضایی */
function rectOf(b, pad = 0) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const x of [b[0], b[1]]) for (const y of [b[2], b[3]]) for (const z of [b[4], b[5]]) { const p = toScreen(x, y, z); x0 = min(x0, p.x); y0 = min(y0, p.y); x1 = max(x1, p.x); y1 = max(y1, p.y); } return { x0: x0 - pad, y0: y0 - pad, x1: x1 + pad, y1: y1 + pad }; }

/* ذره‌ها: حباب، ستاره، گرد و خاک، باد. هر ذره یک گوی کوچک است که از استخر برداشته می‌شود */
const FX = {
  pool: [], n: 0, tmp: new T3.Object3D(),
  init() { const g = new T3.IcosahedronGeometry(1, 1); this.m = new T3.InstancedMesh(g, new T3.MeshBasicMaterial({ transparent: true, opacity: .95 }), 90); this.m.frustumCulled = false; this.m.count = 90; for (let i = 0; i < 90; i++) { this.pool.push({ t: 1, d: 1, x: 0, y: -9, z: 0, vx: 0, vy: 0, vz: 0, s: 0, g: 0, w: 0 }); this.m.setColorAt(i, C('#ffffff')); } scene.add(this.m); },
  put(x, y, z, vx, vy, vz, s, d, c, o = {}) { const i = this.n = (this.n + 1) % 90, p = this.pool[i]; Object.assign(p, { t: -(o.wait || 0), d, x, y, z, vx, vy, vz, s, g: o.g || 0, w: o.w || 0, grow: o.grow || 0 }); if (this.m) { this.m.setColorAt(i, C(c)); this.m.instanceColor.needsUpdate = true; } },
  bubble(x, y, z, w = 0) { this.put(x, y, z, (Math.random() - .5) * .3, .5 + Math.random() * .4, .1, .05 + Math.random() * .05, .9, pick(['#ffffff', '#d8f3ff', '#bfe9ff']), { wait: w, w: 3 }); },
  puff(x, y, z, n = 7, c = '#fff6e6') { for (let i = 0; i < n; i++) { const a = i / n * TAU; this.put(x, y, z, cos(a) * .9, .5 + Math.random() * .4, .3 + sin(a) * .5, .07 + Math.random() * .05, .5, c, { g: 1 }); } },
  stars(x, y, z, n = 8, cs = ['#ffd21f', '#fff3a0', '#ff9f1c', '#ffffff']) { for (let i = 0; i < n; i++) { const a = i / n * TAU + Math.random(); this.put(x, y, z, cos(a) * 1.5, 1.3 + sin(a) * 1.3, .5, .05 + Math.random() * .04, .7, cs[i % cs.length], { g: 3.4 }); } },
  wind(x, y, z) { for (let i = 0; i < 9; i++) this.put(x + (Math.random() - .5) * 1.1, y + (Math.random() - .5) * .8, z, (Math.random() - .5) * .8, -.15, 2.4 + Math.random() * 1.4, .035, 1, pick(['#ffffff', '#cfefff', '#8fd06a']), { wait: i * .05, w: 5 }); },
  heart(x, y, z) { for (let i = 0; i < 5; i++) this.put(x + (i - 2) * .12, y, z, (i - 2) * .16, .9 + (i % 2) * .3, .1, .05, .9, pick(['#ff5a7f', '#ff9fc0']), { wait: i * .06, w: 3 }); },
  step(dt) {
    if (!this.m) return; const o = this.tmp; for (let i = 0; i < 90; i++) { const p = this.pool[i]; if (p.t < p.d) { p.t += dt; if (p.t > 0) { p.vy -= p.g * dt; p.x += (p.vx + p.w * .12 * sin(p.t * 7 + i)) * dt; p.y += p.vy * dt; p.z += p.vz * dt; } } const k = p.t / p.d, s = p.t <= 0 || k >= 1 ? 0 : p.s * (k < .2 ? k / .2 : 1 - (k - .2) / .8 * .85); o.position.set(p.x, p.y, p.z); o.scale.setScalar(max(.0001, s)); o.updateMatrix(); this.m.setMatrixAt(i, o.matrix); } this.m.instanceMatrix.needsUpdate = true;
  },
};

/* سکه‌های واقعی: از جای کار می‌پرند بیرون و می‌روند توی شمارنده؛ جریمه که باشد از شمارنده می‌روند توی جیب مامان */
const Coin3 = {
  n: 28, L: [], i: 0, d: 2.3, tmp: new T3.Object3D(),
  shape(b) { const G = '#ffc928', H = '#ffcf33'; b.lathe(G, [[0, -.018], [.088, -.018], [.094, -.032], [.112, -.034], [.122, -.024], [.122, .024], [.112, .034], [.094, .032], [.088, .018], [0, .018]], 0, 0, 0, { rx: PI / 2, s: 30 }); for (const s of [-1, 1]) b.tilt(0, 0, s * .014, s * PI / 2, 0, 0, k => sole(k, H, .37, .014, 0)); },
  init() { const b = new Geo('gold'); this.shape(b); const m = this.m = new T3.InstancedMesh(b.geometry(), M.vert, this.n); m.frustumCulled = false; m.castShadow = false; scene.add(m); for (let i = 0; i < this.n; i++) this.L.push({ t: 1, d: 1, on: false }); this.step(0); },
  /* نقطه‌ی روبه‌روی شمارنده، نزدیک شیشه */
  hud(v) { const r = $('purse').getBoundingClientRect(), x = r.width ? r.left + 22 : viewW / 2, y = r.width ? r.top + r.height / 2 : 40, h = Math.tan(cam.fov * PI / 360) * this.d; return v.set((x / viewW * 2 - 1) * h * cam.aspect, (1 - y / viewH * 2) * h, -this.d).applyMatrix4(cam.matrixWorld); },
  fly(n, p, out, hit) { for (let k = 0; k < n; k++) { const c = this.L[this.i = (this.i + 1) % this.n], a = Math.random() * TAU; Object.assign(c, { on: true, t: -k * .055, out, hit, p: [...p], v: [cos(a) * (.5 + Math.random() * .7), 2.2 + Math.random() * 1.1, .5 + sin(a) * .6], s: 9 + Math.random() * 7, r: Math.random() * TAU }); } },
  clear() { for (const c of this.L) c.on = false; },
  step(dt) {
    if (!this.m) return; const o = this.tmp, H = _s2, A = .42, D = .95; this.hud(H);
    this.L.forEach((c, i) => {
      let s = 0; if (c.on) { c.t += dt; const t = c.t; if (t > 0) {
        const [x, y, z] = c.p; if (!c.out) { const u = min(t, A), px = x + c.v[0] * u, py = max(.08, y + c.v[1] * u - 4.2 * u * u), pz = z + c.v[2] * u, k = clamp((t - A) / (D - A), 0, 1), e = k * k * (3 - 2 * k) * k ** .35; o.position.set(lerp(px, H.x, e), lerp(py, H.y, e), lerp(pz, H.z, e)); s = lerp(1.15, .17, e) * min(1, t / .1); }
        else { const k = clamp(t / .7, 0, 1), e = 1 - (1 - k) ** 2; o.position.set(lerp(H.x, x, e), lerp(H.y, y, e) + sin(k * PI) * .5, lerp(H.z, z, e)); s = lerp(.17, .95, e) * (k > .86 ? (1 - k) / .14 : 1); }
        o.rotation.set(.5 * sin(t * 5 + c.r), c.r + t * c.s, 0); if (t >= (c.out ? .7 : D)) { c.on = false; s = 0; if (c.hit) c.hit(); } } }
      if (s <= 0) o.position.set(0, -50, 0); o.scale.setScalar(max(.0001, s)); o.updateMatrix(); this.m.setMatrixAt(i, o.matrix);
    }); this.m.instanceMatrix.needsUpdate = true;
  },
};
const _s2 = new T3.Vector3();
