/* =====================================================================
   صحنه‌ی «دالی موشه»: دوربین، نور، ذره‌ها، پله‌هایی که قایم‌شده‌ها رویش‌اند
   ===================================================================== */
let renderer = null, viewW = 1, viewH = 1, dpr = 1;
const canvas = $('c'), cam = new T3.PerspectiveCamera(30, 1, .5, 70);
const hemi = new T3.HemisphereLight('#ffffff', '#d8b09c', 2.05), sun = new T3.DirectionalLight('#fff0d2', 2.5); scene.add(hemi, sun, sun.target);
sun.castShadow = true; sun.position.set(-4.4, 9.5, 9); sun.target.position.set(0, .8, .3); sun.shadow.bias = -.0007; sun.shadow.normalBias = .035; sun.shadow.radius = 3.4; { const s = sun.shadow.camera; s.left = -5.4; s.right = 5.4; s.top = 6; s.bottom = -5; s.near = 2; s.far = 26; sun.shadow.mapSize.set(1536, 1536); }
const MOOD = {
  home: { sky: '#ffffff', ground: '#dcb8a4', sun: '#fff0d2', hi: 2.05, si: 2.4, bg: '#ffc64d', film: {} }, day: { sky: '#e8f4ff', ground: '#dcc692', sun: '#fff0cc', hi: 2.0, si: 2.9, bg: '#8fd3f7', film: { bloom: .13, sat: 1.12, vig: .1 } },
  deep: { sky: '#c8f6ff', ground: '#5a9ab8', sun: '#eaffff', hi: 2.0, si: 2.3, bg: '#1f8fc4', film: { bloom: .18, sat: 1.12, vig: .18, tint: [.95, 1.02, 1.05] } }, snowy: { sky: '#eef6ff', ground: '#c8d8ee', sun: '#fff6e6', hi: 1.9, si: 2.2, bg: '#cfe6f7', film: { bloom: .1, sat: 1.13, vig: .1 } },
  cool: { sky: '#f2faff', ground: '#b4ccd4', sun: '#fff6e6', hi: 1.95, si: 2.35, bg: '#bfe6ee', film: { bloom: .12, sat: 1.1, vig: .12 } }, party: { sky: '#fff2fb', ground: '#cba0bc', sun: '#ffe9cf', hi: 2.0, si: 2.3, bg: '#ff9ec4', film: { bloom: .18, sat: 1.12, vig: .16 } },
  night: { sky: '#dfe0ff', ground: '#9a8fc8', sun: '#fff2da', hi: 1.85, si: 2.4, bg: '#3a3a8a', film: { bloom: .22, sat: 1.12, vig: .18 } }, stage: { sky: '#fff0e4', ground: '#b0705c', sun: '#ffe2b0', hi: 1.8, si: 2.6, bg: '#8a1f33', film: { bloom: .2, sat: 1.12, vig: .24 } },
};
const FILM0 = { ...Film.g };
const setMood = n => { const m = MOOD[n]; hemi.color.set(m.sky); hemi.groundColor.set(m.ground); sun.color.set(m.sun); hemi.intensity = m.hi; sun.intensity = m.si; scene.background = new T3.Color(m.bg); Object.assign(Film.g, FILM0, m.film, { dof: Film.g.dof, near: Film.g.near, far: Film.g.far }); };

/* جای شش چیز. گوشیِ ایستاده: سه پله‌ی دوتایی؛ خوابیده: دو پله‌ی سه‌تایی */
const LAY = {
  tall: { Y: [0, 1.02, 2.04], F: [9, 1.02, -1.0], back: -3.4, S: [[-1.12, 0, 2.02], [1.12, 0, 2.02], [-1.12, 1.02, .0], [1.12, 1.02, .0], [-1.12, 2.04, -2.02], [1.12, 2.04, -2.02]], m: [0, 0, 4.3, 1.12], size: 1.32 },
  wide: { Y: [0, 1.12], F: [9, .55], back: -2.4, S: [[-2.3, 0, 1.75], [0, 0, 1.75], [2.3, 0, 1.75], [-2.3, 1.12, -.65], [0, 1.12, -.65], [2.3, 1.12, -.65]], m: [-4.35, 0, 2.3, 1.75], size: 1.42 },
};
let L = LAY.tall;
/* دوربین: این نقطه‌ها باید توی قابِ آزادِ صفحه جا شوند */
const Cam = { base: { x: 0, y: 1.6, z: 0, d: 14, p: .36 }, cur: null, goal: null, shake: 0 };
function fitCam(pts, r, p, ex) { // r: [چپ، بالا، راست، پایین] به پیکسل
  const T = Math.tan(cam.fov * PI / 360), a = viewW / viewH, X = v => (v / viewW * 2 - 1) * a * T, Y = v => (1 - v / viewH * 2) * T, x0 = X(r[0]), x1 = X(r[2]), y1 = Y(r[1]), y0 = Y(r[3]), c = cos(p), s = sin(p); let best = null;
  for (let d = 6; d < 60; d *= 1.012) { let l = 1e9, R = -1e9, b = 1e9, t = -1e9; for (const [x, y, z] of pts) { const v = y * c - z * s, w = d - (y * s + z * c), q = x / w, u = v / w; l = min(l, q); R = max(R, q); b = min(b, u); t = max(t, u); } if (R - l <= x1 - x0 && t - b <= y1 - y0) { const cy = (b + t) / 2 - (y0 + y1) / 2, cx = (l + R) / 2 - (x0 + x1) / 2; best = { x: cx * d, y: cy * d * c, z: -cy * d * s, d, p }; break; } }
  if (ex && best) for (let i = 0; i < 40; i++) { // دقیق: چیزهای نزدیک بیشتر جابه‌جا می‌شوند، پس چند بار اندازه می‌گیرد و جا باز می‌کند
    let l = 1e9, R = -1e9, b = 1e9, t = -1e9; const k = best, up = k.y / c; for (const [x, y, z] of pts) { const v = y * c - z * s - up, w = k.d - (y * s + z * c), q = (x - k.x) / w, u = v / w; l = min(l, q); R = max(R, q); b = min(b, u); t = max(t, u); }
    if (R - l > x1 - x0 || t - b > y1 - y0) k.d *= 1.012; const U = up + ((b + t) / 2 - (y0 + y1) / 2) * k.d * .8; k.x += ((l + R) / 2 - (x0 + x1) / 2) * k.d * .8; k.y = U * c; k.z = -U * s;
  }
  return best || { x: 0, y: 1.6, z: 0, d: 20, p };
}
function placeCam(dt = 0) {
  if (!Cam.cur) Cam.cur = { ...Cam.base }; const c = Cam.cur, g = Cam.goal || Cam.base, f = dt ? 1 - exp(-4.2 * dt) : 1; for (const k in Cam.base) c[k] += (g[k] - c[k]) * f; const s = Cam.shake, ox = s * .2 * sin(s * 71), oy = s * .2 * sin(s * 53 + 1); Cam.shake = max(0, s - dt * 1.9);
  cam.position.set(c.x + ox, c.y + sin(c.p) * c.d + oy, c.z + cos(c.p) * c.d); cam.rotation.set(-c.p, 0, 0); cam.updateMatrixWorld();
}
const _p = new T3.Vector3(); function toScreen(x, y, z) { _p.set(x, y, z).project(cam); return { x: (_p.x + 1) / 2 * viewW, y: (1 - _p.y) / 2 * viewH }; }

/* ذره‌ها */
const FX = {
  N: 130, pool: [], n: 0, o: new T3.Object3D(),
  init() { this.m = new T3.InstancedMesh(new T3.IcosahedronGeometry(1, 1), new T3.MeshBasicMaterial({ transparent: true, opacity: .95 }), this.N); this.m.frustumCulled = false; for (let i = 0; i < this.N; i++) { this.pool.push({ t: 1, d: 1, x: 0, y: -9, z: 0, vx: 0, vy: 0, vz: 0, s: 0, g: 0, w: 0 }); this.m.setColorAt(i, C('#ffffff')); } scene.add(this.m); },
  put(x, y, z, vx, vy, vz, s, d, c, o = {}) { const i = this.n = (this.n + 1) % this.N; Object.assign(this.pool[i], { t: -(o.wait || 0), d, x, y, z, vx, vy, vz, s, g: o.g || 0, w: o.w || 0, k: o.flat || 0 }); if (this.m) { this.m.setColorAt(i, C(c)); this.m.instanceColor.needsUpdate = true; } },
  puff(x, y, z, n = 9, c = '#ffffff') { for (let i = 0; i < n; i++) { const a = i / n * TAU; this.put(x, y, z, cos(a) * 1.3, .5 + Math.random() * .6, .4 + sin(a) * .8, .1 + Math.random() * .07, .55, c, { g: 1 }); } },
  stars(x, y, z, n = 10, cs = ['#ffd21f', '#fff3a0', '#ff9f1c', '#ffffff']) { for (let i = 0; i < n; i++) { const a = i / n * TAU + Math.random(); this.put(x, y, z, cos(a) * 2, 1.9 + sin(a) * 1.7, .6, .055 + Math.random() * .05, .8, cs[i % cs.length], { g: 4 }); } },
  burst(x, y, z, cs, n = 16) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, u = Math.random(); this.put(x + cos(a) * .4, y + u * .8, z + sin(a) * .3, cos(a) * (1.4 + u), 1.2 + u * 1.8, .6 + sin(a), .1 + Math.random() * .12, .75, cs[i % cs.length], { g: 5 }); } },
  hearts(x, y, z) { for (let i = 0; i < 7; i++) this.put(x + (i - 3) * .14, y, z, (i - 3) * .2, 1.2 + (i % 2) * .5, .1, .07, 1.1, pick(['#ff5a7f', '#ff9fc0', '#ffd21f']), { wait: i * .05, w: 3 }); },
  paper(n = 60) { for (let i = 0; i < n; i++) this.put((Math.random() - .5) * 5, 5.4 + Math.random() * 1.5, (Math.random() - .3) * 4, (Math.random() - .5) * .8, -1.7 - Math.random(), .2, .05 + Math.random() * .045, 3, CL6[i % 6], { wait: Math.random() * .8, w: 6, flat: 1 }); },
  step(dt) { if (!this.m) return; const o = this.o; for (let i = 0; i < this.N; i++) { const p = this.pool[i]; if (p.t < p.d) { p.t += dt; if (p.t > 0) { p.vy -= p.g * dt; p.x += (p.vx + p.w * .14 * sin(p.t * 6 + i)) * dt; p.y += p.vy * dt; p.z += p.vz * dt; } } const k = p.t / p.d, s = p.t <= 0 || k >= 1 ? 0 : p.s * (k < .15 ? k / .15 : 1 - (k - .15) / .85 * .75); o.position.set(p.x, p.y, p.z); o.rotation.set(p.k ? p.t * 5 + i : 0, p.k ? i : 0, 0); o.scale.set(max(.0001, s), max(.0001, p.k ? s * .3 : s), max(.0001, s)); o.updateMatrix(); this.m.setMatrixAt(i, o.matrix); } this.m.instanceMatrix.needsUpdate = true; },
};

/* ---------- ابزارِ پس‌زمینه ---------- */
class Ja {
  constructor(id) { this.id = id; this.g = new T3.Group(); this.b = new Geo('matte'); this.n = new Geo('matte'); this.anim = []; this.tex = []; this.mood = 'home'; this.amb = ''; const f = BG[id] || BG.pets; f(this, this.b, this.n); const a = this.b.mesh(M.vert, true, true), q = this.n.mesh(M.vert, false, true); this.g.add(a, q); }
  drop() { scene.remove(this.g); this.g.traverse(o => { if (o.geometry && !o.keep) o.geometry.dispose(); if (o.material && o.material.map) { o.material.map.dispose(); o.material.dispose(); } }); }
  add(o) { this.g.add(o); return o; }
  sky(top, mid, low, o = {}) { const m = new T3.Mesh(new T3.PlaneGeometry(o.w || 80, o.h || 46), new T3.MeshBasicMaterial({ map: canvasTex(8, 256, (g, w, h) => { const q = g.createLinearGradient(0, h * (o.y0 || .18), 0, h * (o.y1 || .8)); q.addColorStop(0, top); q.addColorStop(.55, mid); q.addColorStop(1, low); g.fillStyle = q; g.fillRect(0, 0, w, h); }) })); m.position.set(0, 3, -16); return this.add(m); }
  floor(kind, a, c, o = {}) { const [f, , gl] = GR[kind], t = canvasTex(512, 512, (g, w) => f(g, w, a, c, rng(o.seed || 7)), { repeat: [o.r || 5, (o.r || 5) * .45] }); const m = panel(t, 34, 15, 0, 0, 4, { floor: 1, g: gl }); return this.add(m); }
  wall(kind, a, c, o = {}) { const [f, rep] = WL[kind]; return this.add(panel(canvasTex(256, 256, (g, w, h) => f(g, w, h, a, c, rng(5)), { repeat: o.rep || [rep[0] * 1.2, rep[1] * 1.25] }), 34, 13, 0, 6.5, L.back - .02)); }
  paint(w, h, W, H, x, y, z, f, o = {}) { return this.add(panel(canvasTex(W, H, f), w, h, x, y, z, o)); }
  /* پله‌ها: رویه با نقشِ kind و لبه‌ای که edge(b, d, k, zf, y, h) تزیینش می‌کند */
  steps(kind, a, c, front, edge, o = {}) {
    const { Y, F, back } = L; for (let k = 1; k < Y.length; k++) { const zf = F[k], h = Y[k] - Y[k - 1]; this.b.box(front, 34, h, zf - back, 0, Y[k - 1], (zf + back) / 2, { r: o.r || .03, m: o.m || 'matte' }); const [f, , gl] = GR[kind]; const dz = zf - back; this.add(panel(canvasTex(512, 512, (g, w) => f(g, w, a, c, rng(3 + k)), { repeat: [o.rep || 6, dz / 34 * (o.rep || 6)] }), 34, dz - .04, 0, Y[k] + .004, (zf + back) / 2 - .02, { floor: 1, g: o.g === undefined ? gl : o.g })); if (edge) edge(this.b, this.n, k, zf, Y[k], h); }
  }
}
const along = (w, st, f) => { const n = round(w / st); for (let i = 0; i <= n; i++) f(-w / 2 + i * st, i); };
/* لبه‌ها */
const EDGE = {
  grass: (c1 = '#8fd05a', c2 = '#6db63e') => (b, d, k, z, y, h) => { const q = rng(k * 7); along(17, .3, (x, i) => { b.ball(i % 2 ? c1 : c2, .2 + q() * .07, x + q() * .1, y - .03, z - .04, { sy: .5, sz: .75, s: 10 }); if (i % 2) b.ball(c2, .12 + q() * .05, x, y - .17, z - .02, { sy: 1.1, sz: .5, s: 8 }); }); along(17, 1.1, (x, i) => { const X = x + q() * .7; d.ball(['#c9a070', '#a57a4a', '#d9b88a'][i % 3], .07 + q() * .06, X, y - h * (.45 + q() * .3), z, { sz: .4, s: 9 }); }); },
  scallop: (c1, c2, r = .22) => (b, d, k, z, y) => { b.box(c1, 34, .07, .1, 0, y - .06, z - .02, { r: .03, m: 'cloth' }); along(18, r * 1.7, (x, i) => { b.ball(i % 2 ? c1 : c2, r, x, y - .06, z, { sz: .22, sy: 1.15, s: 16, m: 'cloth' }); d.ball(i % 2 ? c2 : c1, r * .28, x, y - .16, z + .05, { sz: .3, s: 9, m: 'cloth' }); }); },
  snow: () => (b, d, k, z, y, h) => { const q = rng(k * 5); along(17, .26, (x, i) => { const l = .06 + q() * .3; b.cap('#ffffff', .13, l, x, y - .05 - l / 2, z - .02, { sz: .8, m: 'cloth' }); if (i % 5 === 0) d.cone('#d8f0ff', .045, .3 + q() * .15, x + .1, y - .5, z + .03, { rx: PI, s: 8, m: 'wet' }); }); },
  board: (c, knob) => (b, d, k, z, y, h) => { b.box(mixc(c, '#ffffff', .3), 34, .1, .12, 0, y - .1, z - .02, { r: .03, m: 'wood' }); along(18, 2.24, x => { b.box(mixc(c, '#ffffff', .16), 2.1, h - .24, .05, x, y - h + .07, z, { r: .03, m: 'wood' }); if (knob) for (const s of [-1, 1]) d.ball(knob, .075, x + s * .5, y - h * .55, z + .07, { s: 14, m: 'brass' }); }); },
  crate: c => (b, d, k, z, y, h) => { for (let i = 0; i < 3; i++) b.box(mixc(c, '#ffffff', .06 + i * .08), 34, h * .26, .08, 0, y - h + .05 + i * h * .31, z, { r: .025, m: 'wood' }); along(18, 1.12, x => { b.box(mixc(c, '#3a1a10', .15), .12, h - .04, .12, x, y - h + .02, z + .01, { r: .02, m: 'wood' }); for (const v of [.2, .5, .8]) d.ball('#7a5a40', .022, x, y - h + h * v, z + .075, { s: 6 }); }); },
  curb: () => (b, d, k, z, y) => { along(18, .5, (x, i) => b.box(i % 2 ? '#ffd21f' : '#2f2b38', .5, .16, .16, x, y - .15, z - .03, { r: .02 })); },
  rock: (cs, ex) => (b, d, k, z, y, h) => { const q = rng(k * 11); along(18, .42, (x, i) => { b.ball(cs[i % cs.length], .27 + q() * .12, x + q() * .15, y - .1 - q() * .1, z - .08, { sy: .8, sz: .7, s: 14 }); b.ball(cs[(i + 1) % cs.length], .3 + q() * .1, x + .2, y - h * .62, z - .1, { sz: .6, s: 14 }); }); if (ex) ex(b, d, k, z, y, h, q); },
  cloud: () => (b, d, k, z, y, h) => { const q = rng(k * 3); along(18, .42, (x, i) => { b.ball(i % 3 ? '#ffffff' : '#f0f6ff', .34 + q() * .16, x, y - .22, z - .05, { sy: .85, s: 16, m: 'cloth' }); b.ball('#ffffff', .4 + q() * .1, x + .2, y - h * .78, z - .1, { sy: .8, s: 14, m: 'cloth' }); }); },
  bulbs: (c = '#ffcf33') => (b, d, k, z, y) => { b.box(c, 34, .12, .1, 0, y - .13, z, { r: .04, m: 'brass' }); along(18, .42, (x, i) => d.ball(['#fff6c0', '#ffd9a0'][i % 2], .055, x, y - .07, z + .06, { s: 10, m: 'wet' })); },
  tiles: (c1, c2) => (b, d, k, z, y, h) => { b.box('#ffffff', 34, .08, .12, 0, y - .08, z - .02, { r: .03 }); along(18, .34, (x, i) => { for (let j = 0; j < 2; j++) b.box((i + j) % 2 ? c1 : c2, .32, h * .4, .03, x, y - h + .05 + j * h * .43, z, { r: .012, m: 'china' }); }); },
  rainbow: () => (b, d, k, z, y, h) => { along(18, 1.12, (x, i) => b.box(CL6[(i + k * 2) % 6], 1.1, h - .02, .06, x, y - h + .01, z, { r: .03 })); b.box('#ffffff', 34, .09, .12, 0, y - .09, z - .01, { r: .03 }); },
  fringe: (c1, c2) => (b, d, k, z, y) => { b.box(c1, 34, .2, .06, 0, y - .2, z, { r: .02, m: 'cloth' }); along(18, .2, (x, i) => { d.ball(c2, .05, x, y - .1, z + .035, { sz: .3, s: 8 }); b.cap(i % 2 ? c2 : '#fff3dc', .018, .13, x, y - .28, z, { m: 'cloth' }); }); },
};
/* تکه‌های منظره */
const hill = (n, x, z, r, c, sy = .8) => n.ball(c, r, x, -r * .3, z, { sy, s: 36 });
const treeAt = (b, x, y, z, s, c = '#5cb84a') => { b.cyl('#8a5a34', .1 * s, .14 * s, 1 * s, x, y, z, { s: 10, m: 'wood' }); for (const [dx, dy, r] of [[0, 1.5, .62], [-.42, 1.15, .46], [.42, 1.15, .46], [0, 1.02, .5]]) b.ball(mixc(c, '#ffffaa', dy > 1.3 ? .16 : 0), r * s, x + dx * s, y + dy * s, z, { s: 18, m: 'leaf' }); };
const pine = (b, x, y, z, s, snow) => { b.cyl('#7a4a2a', .09 * s, .12 * s, .5 * s, x, y, z, { s: 9, m: 'wood' }); for (let i = 0; i < 3; i++) { b.cone(snow ? '#3f8a6a' : '#3f9a54', (.62 - i * .14) * s, .72 * s, x, y + (.35 + i * .42) * s, z, { s: 16, m: 'leaf' }); if (snow) b.cone('#ffffff', (.46 - i * .12) * s, .42 * s, x, y + (.67 + i * .43) * s, z, { s: 14, m: 'cloth' }); } };
const cloudAt = (n, x, y, z, s) => { for (const [dx, dy, r] of [[0, 0, .6], [-.62, -.12, .42], [.64, -.1, .44], [-.28, .3, .42], [.3, .28, .4]]) n.ball('#ffffff', r * s, x + dx * s, y + dy * s, z, { sz: .5, s: 16, m: 'cloth' }); };
const fence = (b, z, y, c = '#ffffff', st = .5) => { along(18, st, x => { b.box(c, .26, .8, .07, x, y, z, { r: .03, m: 'wood' }); b.cone(c, .185, .2, x, y + .78, z, { s: 4, ry: PI / 4, sz: .3, m: 'wood' }); }); for (const h of [.22, .55]) b.box(c, 18, .1, .05, 0, y + h, z - .04, { m: 'wood' }); };
const bunting = (b, y0, y1, z, cs = CL6) => { let px = -4.6, py = y0; for (let i = 1; i <= 18; i++) { const u = i / 18, x = -4.6 + 9.2 * u, y = y0 - (y0 - y1) * sin(u * PI) ** 1 * 1; b.tube('#ffffff', [[px, py, z], [(px + x) / 2, (py + y) / 2, z], [x, y, z]], .014, { s: 5, n: 3 }); const c = cs[i % cs.length]; b.tilt((px + x) / 2, (py + y) / 2, z + .01, 0, 0, atan2(y - py, x - px), k => k.extrude(c, s => { s.moveTo(-.2, 0); s.lineTo(.2, 0); s.lineTo(0, -.4); s.closePath(); }, .02, 0, 0, 0, { m: 'cloth' })); px = x; py = y; } };
const balloonAt = (b, x, y, z, c, s = 1) => { b.ball(c, .36 * s, x, y, z, { sy: 1.18, s: 22, m: 'wet' }); b.cone(c, .07 * s, .09 * s, x, y - .5 * s, z, { s: 10 }); b.tube('#ffffff', [[x, y - .5 * s, z], [x + .08 * s, y - .9 * s, z], [x - .05 * s, y - 1.4 * s, z]], .011, { s: 5, n: 8 }); };
const frameAt = (R, x, y, w, h, f, c = '#ffc928') => { R.b.box(c, w + .18, h + .18, .08, x, y - h / 2 - .09, L.back + .05, { r: .03, m: 'wood' }); R.paint(w, h, 256, round(256 * h / w), x, y, L.back + .1, f); };
const windowAt = (R, x, y, w, h, o = {}) => { R.paint(w, h, 256, round(256 * h / w), x, y, L.back + .04, (g, W, H) => { const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, o.t || '#7accf8'); q.addColorStop(1, o.l || '#e0f6ff'); g.fillStyle = q; g.fillRect(0, 0, W, H); for (const [a, b2, r] of [[.25, .3, 22], [.36, .26, 28], [.48, .31, 20], [.7, .52, 16], [.78, .49, 21]]) dot(g, a * W, b2 * H, r, '#ffffff'); g.fillStyle = o.hill || '#8fd06a'; g.beginPath(); g.ellipse(W * .3, H * 1.05, W * .55, H * .3, 0, 0, TAU); g.fill(); g.fillStyle = o.hill2 || '#74bf50'; g.beginPath(); g.ellipse(W * .85, H * 1.08, W * .5, H * .3, 0, 0, TAU); g.fill(); }); const c = o.c || '#ffffff', z = L.back + .08; R.b.box(c, w + .24, .12, .12, x, y + h / 2, z, { r: .03 }); R.b.box(c, w + .4, .13, .26, x, y - h / 2 - .1, z + .06, { r: .04 }); for (const s of [-1, 0, 1]) R.b.box(c, s ? .12 : .06, h, .1, x + s * (w / 2 + .05), y - h / 2, z, { r: .02 }); R.b.box(c, w, .06, .08, x, y - .03, z); if (o.cur) for (const s of [-1, 1]) R.b.skin(14, 8, (u, v) => [x + s * (w / 2 + .3 - u * (w * .34) * (.35 + .65 * v ** 2)), y - h / 2 - .1 + v * (h + .3), z + .16 + .05 * sin(u * 22)], u => floor(u * 7) % 2 ? o.cur : mixc(o.cur, '#ffffff', .35), { out: [x, y, z - 5] }); };
const tulips = (b, x, y, z, c, s = 1) => { b.cap('#4faa3c', .03 * s, .5 * s, x, y + .28 * s, z); b.ball(c, .15 * s, x, y + .64 * s, z, { sy: 1.25, s: 14 }); for (const k of [-1, 1]) { b.cone(c, .09 * s, .16 * s, x + k * .07 * s, y + .68 * s, z, { rz: -k * .2, s: 10 }); b.ball('#4faa3c', .14 * s, x + k * .11 * s, y + .22 * s, z, { sx: .4, sy: 1.4, sz: .3, rz: -k * .5, s: 10 }); } };
const daisy = (b, x, y, z, c, s = 1, h = .7) => { b.cap('#4faa3c', .035 * s, h * s, x, y + h * s / 2, z); for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; b.ball(c, .13 * s, x + cos(a) * .19 * s, y + h * s + .1 * s + sin(a) * .19 * s, z, { sz: .4, s: 10 }); } b.ball(c === '#ffd21f' ? '#a8602a' : '#ffd21f', .13 * s, x, y + h * s + .1 * s, z + .05, { sz: .6, s: 14 }); };
