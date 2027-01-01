/* =====================================================================
   صحنه‌ی تئاتر: دوربین، نور، ذره‌ها و پرده‌ی مخملی. دکورهای سه‌بعدی در dekor.js، موسیو و تماشاچی‌ها در adamha.js.
   کفِ صحنه y=0 است و رو به z+؛ موسیو روی z=0 می‌ایستد، لبه‌ی صحنه z=1.25، تماشاچی‌ها پایین‌تر و جلوتر، پشت به ما
   ===================================================================== */
let renderer = null, viewW = 1, viewH = 1, dpr = 1;
const canvas = $('c'), cam = new T3.PerspectiveCamera(40, 1, .25, 60), wide = () => viewW > viewH * 1.05;
const hemi = new T3.HemisphereLight('#ffe9dc', '#7a3a4a', 1.5), sun = new T3.DirectionalLight('#fff0d2', 2.6); scene.add(hemi, sun, sun.target); scene.background = new T3.Color('#1a0d1c');
sun.castShadow = true; sun.shadow.bias = -.0006; sun.shadow.normalBias = .025; sun.shadow.radius = 3; { const s = sun.shadow.camera; s.left = -3.4; s.right = 3.4; s.top = 3.6; s.bottom = -3; s.near = 1; s.far = 16; sun.shadow.mapSize.set(1280, 1280); }
const mixc = (a, b, t) => '#' + [1, 3, 5].map(i => round(lerp(parseInt(a.substr(i, 2), 16), parseInt(b.substr(i, 2), 16), t)).toString(16).padStart(2, '0')).join('');
const GLOW = new T3.MeshBasicMaterial({ vertexColors: true, fog: false });
M.siah = lineMat('#1c0f18', .0108); // خطِ دورِ موسیو: یک‌دست تیره؛ با خطِ هم‌رنگِ خودش، دستکشِ سفید مثلِ کاغذِ بریده می‌شد
const FAF = "Lalezar, Vazirmatn, Tahoma, sans-serif";
function khatt(g, t, x, y, s, c, o = {}) { const f = z => `${o.w || (o.f ? '' : '')} ${z}px ${o.f || FAF}`; g.save(); g.font = f(s); if (o.max) { const w = g.measureText(t).width; if (w > o.max) g.font = f(s * o.max / w); } g.textAlign = o.align || 'center'; g.textBaseline = 'middle'; g.direction = o.ltr ? 'ltr' : 'rtl'; if (o.line) { g.strokeStyle = o.line; g.lineWidth = o.lw || 14; g.lineJoin = 'round'; g.strokeText(t, x, y); } g.fillStyle = c; g.fillText(t, x, y); g.restore(); }

/* ---------- دوربین ---------- */
const Cam = { p: V3(0, 1.2, 7), t: V3(0, .9, 0), f: 40, gp: V3(0, 1.2, 7), gt: V3(0, .9, 0), gf: 40, k: 5, shake: 0 };
/* قاب: بلندیِ y0 روی z=0 در s0 ی صفحه بیفتد و y1 در s1 (۰ بالای صفحه)؛ اگر پهنا کم آمد، بالا باز می‌شود. x: کجای پهنا وسط باشد (۰ وسط) */
function kadr(o) {
  const a = viewW / viewH, D = o.D || 7, yc = o.yc || 1.15, hw = o.hw || 1, s0 = o.s0, s1 = o.s1; let y0 = o.y0 || 0, y1 = o.y1; { const ex = (y1 - y0) / (s0 - s1), need = hw * 2 / a; if (ex < need) y1 = y0 + need * (s0 - s1); } const a1 = Math.atan((y1 - yc) / D), a0 = Math.atan((y0 - yc) / D), q = P => Math.tan(a1 - P) * (1 - 2 * s0) - Math.tan(a0 - P) * (1 - 2 * s1); let lo = -.9, hi = .9; const f0 = q(lo); for (let i = 0; i < 46; i++) { const m = (lo + hi) / 2; if (q(m) * f0 > 0) lo = m; else hi = m; }
  const P = (lo + hi) / 2, k = abs(1 - 2 * s1) > abs(1 - 2 * s0) ? [a1, s1] : [a0, s0], T = abs(Math.tan(k[0] - P) / (1 - 2 * k[1])), sh = (o.x || 0) * T * a * D; return { p: V3(-sh, yc, D), t: V3(-sh, yc + Math.tan(P) * D, 0), f: Math.atan(T) * 360 / PI };
}
const setCam = (c, k = 5) => { Cam.gp.copy(c.p); Cam.gt.copy(c.t); Cam.gf = c.f; Cam.k = k; }, snapCam = c => { setCam(c); Cam.p.copy(c.p); Cam.t.copy(c.t); Cam.f = c.f; };
function placeCam(dt) { const k = 1 - exp(-Cam.k * dt), s = Cam.shake; Cam.p.lerp(Cam.gp, k); Cam.t.lerp(Cam.gt, k); Cam.f += (Cam.gf - Cam.f) * k; cam.position.copy(Cam.p); cam.position.x += s * .06 * sin(s * 73); cam.position.y += s * .05 * sin(s * 57 + 1); Cam.shake = max(0, s - dt * 2.2); cam.fov = Cam.f; cam.lookAt(Cam.t); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); }
const _sp = V3(); function toScreen(x, y, z) { _sp.set(x, y, z).project(cam); return { x: (_sp.x + 1) / 2 * viewW, y: (1 - _sp.y) / 2 * viewH }; }

/* ---------- ذره‌ها ---------- */
const CONF = ['#e2303a', '#ffc928', '#2f6fe0', '#2fa35c', '#ffffff', '#ff86ab'];
const FX = {
  N: 200, pool: [], n: 0, o: new T3.Object3D(),
  init() { this.m = new T3.InstancedMesh(new T3.IcosahedronGeometry(1, 1), new T3.MeshBasicMaterial({ transparent: true, opacity: .96, fog: false }), this.N); this.m.frustumCulled = false; for (let i = 0; i < this.N; i++) { this.pool.push({ t: 1, d: 1, x: 0, y: -9, z: 0, vx: 0, vy: 0, vz: 0, s: 0, g: 0, w: 0, k: 0, l: 0, gr: 0 }); this.m.setColorAt(i, C('#ffffff')); } scene.add(this.m); },
  put(x, y, z, vx, vy, vz, s, d, c, o = {}) { const i = this.n = (this.n + 1) % this.N; Object.assign(this.pool[i], { t: -(o.wait || 0), d, x, y, z, vx, vy, vz, s, g: o.g || 0, w: o.w || 0, k: o.flat || 0, l: o.long || 0, gr: o.grow || 0 }); if (this.m) { this.m.setColorAt(i, C(c)); this.m.instanceColor.needsUpdate = true; } },
  stars(x, y, z, n = 12, cs = ['#ffd21f', '#fff3a0', '#ff9f1c', '#ffffff'], v = 1) { for (let i = 0; i < n; i++) { const a = i / n * TAU + Math.random(); this.put(x, y, z, cos(a) * 1.5 * v, .8 + sin(a) * 1.5 * v, .7 * Math.random(), .025 + Math.random() * .03, .7, cs[i % cs.length], { g: 3 }); } },
  splat(x, y, z) { for (let i = 0; i < 22; i++) { const a = Math.random() * TAU, v = .6 + Math.random() * 1.7; this.put(x, y, z, cos(a) * v, sin(a) * v + .5, .3 + Math.random(), .025 + Math.random() * .04, .6, pick(['#e2303a', '#ff5a4a', '#b81f2a', '#ffd24a']), { g: 6 }); } },
  paper(n = 70, x = 0) { for (let i = 0; i < n; i++) this.put(x + (Math.random() - .5) * 3.6, 3.1 + Math.random(), .2 + Math.random() * 2.6, (Math.random() - .5) * .6, -.95 - Math.random() * .7, .1, .022 + Math.random() * .022, 3.4, CONF[i % 6], { wait: Math.random() * .8, w: 5, flat: 1 }); },
  step(dt) { if (!this.m) return; const o = this.o; for (let i = 0; i < this.N; i++) { const p = this.pool[i]; if (p.t < p.d) { p.t += dt; if (p.t > 0) { p.vy -= p.g * dt; p.x += (p.vx + p.w * .1 * sin(p.t * 6 + i)) * dt; p.y += p.vy * dt; p.z += p.vz * dt; } } const k = p.t / p.d, s = p.t <= 0 || k >= 1 ? 0 : p.s * (k < .12 ? k / .12 : p.gr ? (1 + k * p.gr) * (1 - k ** 3) : 1 - (k - .12) / .88 * .75); o.position.set(p.x, p.y, p.z); o.rotation.set(p.k ? p.t * 5 + i : 0, p.k ? i : 0, 0); o.scale.set(max(.0001, p.l ? s * .25 : s), max(.0001, p.l ? s * p.l : p.k ? s * .3 : s), max(.0001, p.l ? s * .25 : s)); o.updateMatrix(); this.m.setMatrixAt(i, o.matrix); } this.m.instanceMatrix.needsUpdate = true; },
};

/* ---------- نور ---------- */
Object.assign(Film.g, { bloom: .12, sat: 1.12, con: .12, vig: .26, exp: 1.06 }); const FILM0 = { ...Film.g };
function noor(k = 1) { const m = Saloon.mood || {}; Saloon.nk = k; hemi.color.set(m.hemi || '#ffe9dc'); hemi.groundColor.set(m.zir || '#8a4a58'); sun.color.set(m.sun || '#fff0d2'); hemi.intensity = lerp(.5, 2.15 * (m.h || 1), k); sun.intensity = lerp(.4, 2.9 * (m.s || 1), k); sun.position.set(-1.9, 4.6, 4.4); sun.target.position.set(0, .6, 0); Look.uShade.value.set('#6a2a4c'); }

/* ---------- سالن ---------- */
const QR = '#b51f2e', QR2 = '#7d1322', ZR = '#ffc83a', CHB = '#a8683a';
/* پرده‌ی چین‌دار رو به z+؛ n تا چین */
const chin = (g, x0, x1, y0, y1, z, n, o = {}) => g.sheet(n * 8, 3, (u, v) => [lerp(x0, x1, u), lerp(y0 + (o.wav ? .05 * abs(sin(u * n * PI)) : 0), y1, v), z + (o.a || .055) * sin(u * n * TAU) + (o.a || .055) * .3 * sin(u * n * TAU * 2 + 1)], (u, v) => { const s = sin(u * n * TAU); return v < .04 && o.zar ? ZR : mixc(o.c2 || QR2, o.c || QR, clamp(.5 + s * .62, 0, 1)); });
const Saloon = {
  init() {
    const g = this.g = new T3.Group(), b = new Geo('cloth'), w = new Geo('wood'), z = new Geo('gold'), L = new Geo('matte'); scene.add(g);
    /* کفِ تخته‌ای و لبه‌ی صحنه */ for (let i = 0; i < 15; i++) { const x = -2.8 + i * .4; w.box(['#b87646', '#a96a3c', '#c08050', '#9f6236'][i * 7 % 4], .392, .08, 4, x, -.08, -.72, { r: .006 }); } b.box('#3a1420', 6.2, 1.5, .1, 0, -1.56, 1.2); w.box('#7d4a2a', 6.2, .1, .12, 0, -.1, 1.27, { r: .03 }); z.box(ZR, 6.2, .03, .03, 0, -.13, 1.3); for (let i = 0; i < 7; i++) { const x = -2.4 + i * .8; z.box(ZR, .66, .02, .02, x, -.22, 1.26); z.box(ZR, .66, .02, .02, x, -.62, 1.26); for (const s of [-1, 1]) z.box(ZR, .02, .42, .02, x + s * .33, -.62, 1.26); z.ball(ZR, .06, x, -.41, 1.26, { sz: .4, s: 18 }); }
    /* چراغ‌های لبه */ for (let i = 0; i < 6; i++) { const x = -1.5 + i * .6; z.dome(ZR, .085, x, -.01, 1.24, { rx: .4, sy: .8, s: 16 }); L.ball('#fff2c0', .036, x, .012, 1.19, { s: 10 }); }
    /* قابِ طلاییِ صحنه */ for (const s of [-1, 1]) { w.box('#5d1020', .46, 4.6, .3, s * 2.36, -.2, 1.02, { r: .03 }); z.box(ZR, .05, 4.5, .05, s * 2.14, -.1, 1.18, { r: .02 }); z.box(ZR, .05, 4.5, .05, s * 2.56, -.1, 1.18, { r: .02 }); for (let i = 0; i < 12; i++) L.ball(i % 2 ? '#ffe08a' : '#fff4d0', .04, s * 2.35, .1 + i * .3, 1.2, { s: 10 }); }
    /* کتیبه‌ی بالا با شرابه؛ سایه‌اش موج‌موج روی دکور می‌افتاد، پس بی‌سایه است */ const kt = new Geo('cloth'); kt.sheet(90, 4, (u, v) => { const x = lerp(-2.3, 2.3, u), q = abs(sin(u * PI * 5)); return [x, lerp(2.62 - .3 * q, 3.9, v), 1.02 + .05 * sin(u * PI * 30)]; }, (u, v) => mixc(QR2, QR, clamp(.55 + .6 * sin(u * PI * 30), 0, 1))); for (let i = 0; i <= 90; i++) { const u = i / 90, q = abs(sin(u * PI * 5)); z.cap(ZR, .0135, .06, lerp(-2.3, 2.3, u), 2.6 - .3 * q, 1.06 + .05 * sin(u * PI * 30), { s: 6 }); }
    /* پرده‌های کناری پشتِ صحنه */ for (const s of [-1, 1]) chin(b, s < 0 ? -3.3 : 2.0, s < 0 ? -2.0 : 3.3, 0, 3.6, -.55, 5, { c: '#94192a', c2: '#571020' }); b.box('#22101e', 7, 4.5, .05, 0, -.2, -2.75);
    g.add(kt.mesh(M.two, false, true), b.mesh(M.two, true, true), w.mesh(M.vert, false, true), z.mesh(M.vert, false, true), L.mesh(GLOW, false, false));
    /* پرده‌ی جلو: دو لنگه که با اندازه‌ی x جمع و باز می‌شوند */ this.P = [-1, 1].map(s => { const q = new Geo('cloth'); chin(q, s < 0 ? 0 : -2.3, s < 0 ? 2.3 : 0, .0, 3.5, 0, 9, { a: .07, zar: 1, wav: 1 }); const m = q.mesh(M.two, true, true); m.position.set(s * 2.3, 0, .84); g.add(m); m.s = s; return m; }); this.k = 0; this.set(0);
    /* نورافکن */ const k = new T3.Mesh(new T3.CylinderGeometry(.16, 1.0, 4.4, 40, 1, true), new T3.ShaderMaterial({ transparent: true, depthWrite: false, side: T3.DoubleSide, blending: T3.AdditiveBlending, uniforms: { uA: { value: .16 } }, vertexShader: 'varying vec2 u; varying vec3 n, e; void main(){ u = uv; vec4 p = modelViewMatrix * vec4( position, 1. ); n = normalize( normalMatrix * normal ); e = normalize( - p.xyz ); gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec2 u; varying vec3 n, e; uniform float uA; void main(){ float r = pow( abs( dot( normalize( n ), normalize( e ) ) ), 2.2 ); gl_FragColor = vec4( vec3( 1., .88, .62 ) * r * uA * ( .18 + u.y * u.y ), 1. ); }' })); k.position.set(0, 2.1, -.1); k.renderOrder = 5; g.add(k); this.cone = k; const c = panel(canvasTex(128, 128, (q, W) => { const r = q.createRadialGradient(64, 64, 8, 64, 64, 64); r.addColorStop(0, 'rgba(255,232,170,.62)'); r.addColorStop(.72, 'rgba(255,214,130,.4)'); r.addColorStop(.8, 'rgba(255,200,110,0)'); q.fillStyle = r; q.fillRect(0, 0, W, W); }), 2.3, 1.9, 0, .006, .05, { floor: 1, mat: 0 }); c.material = new T3.MeshBasicMaterial({ map: c.material.map, transparent: true, depthWrite: false, blending: T3.AdditiveBlending }); c.renderOrder = 1; g.add(c); this.pool = c;
    /* دکورها در dekor.js ساخته می‌شوند */ this.D = {};
    /* بدهیِ تاریک بیرونِ صحنه */ const s = new Geo('matte'); s.box('#1c0c18', 14, .1, 9, 0, -1.66, 5); g.add(s.mesh(M.vert, false, true));
  },
  /* k: ۰ بسته، ۱ باز */
  set(k) { this.k = k; for (const m of this.P) { m.scale.x = lerp(1.06, .2, k); m.position.z = .84 - .1 * k; } },
  /* دستورِ تازه دستورِ قبلی را از کار می‌اندازد */ be(z, d) { const a = this.k, n = this.n = (this.n || 0) + 1; return tween(d, v => { if (n === this.n) this.set(lerp(a, z, v)); }); }, baz(d = 1.1) { return this.be(1, d); }, baste(d = .7) { return this.be(0, d); },
  /* دکور عوض می‌شود (پرده بسته باشد): بارِ اول ساخته می‌شود */
  dekor(id) { if (!DEK[id]) id = 'sahne'; if (this.now === id) return; if (this.D[this.now]) this.D[this.now].g.visible = false; this.now = id; const d = this.D[id] || (this.D[id] = new Dekor(id)); d.g.visible = true; this.Q = (this.Q || []).filter(x => x !== id).concat(id); while (this.Q.length > 3) { const x = this.Q.shift(); this.D[x].drop(); delete this.D[x]; } this.mood = d.mood; noor(this.nk === undefined ? 1 : this.nk); },
  step(dt) { const d = this.D[this.now]; if (d) d.step(dt); },
  spot(x) { this.cone.position.x = x; this.pool.position.x = x; },
};
