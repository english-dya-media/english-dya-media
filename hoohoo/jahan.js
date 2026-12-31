/* =====================================================================
   جهانِ «هوهو چی‌چی»: دوربین، نور، خمیدگیِ زمین، آسمان، ریل‌ها، ذره‌ها
   قطار همیشه سرِ جایش (z = 0) است و جهان به طرفش می‌آید. رو به جلو یعنی z منفی
   ===================================================================== */
LOD = .74; let renderer = null, viewW = 1, viewH = 1, dpr = 1;
const canvas = $('c'), cam = new T3.PerspectiveCamera(50, 1, .4, 300), LW = 2.3, VOID = new T3.Vector2(0, 0);

/* زمین کمی خم است: چیزهای دور پایین می‌روند و پیچِ ریل هم همین‌جاست. سایه‌ها با زمینِ صاف حساب می‌شوند */
const BEND = { value: new T3.Vector2(0, .0017) }, B0 = 9; Look.uBend = BEND;
{
  const K = T3.ShaderChunk, old = K.project_vertex; T3.ShaderLib.depth.vertexShader = T3.ShaderLib.depth.vertexShader.replace('#include <project_vertex>', old); K.common += '\nuniform vec2 uBend;\n';
  K.project_vertex = old.replace('mvPosition = modelViewMatrix * mvPosition;', `vec4 wq = modelMatrix * mvPosition; float bz = max( 0., - wq.z - ${B0.toFixed(1)} ); wq.x += bz * bz * uBend.x; wq.y -= bz * bz * uBend.y; mvPosition = viewMatrix * wq;`);
  T3.Material.prototype.onBeforeCompile = function (s) { s.uniforms.uBend = BEND; }; for (const m of [M.line, M.fat, M.hot, M.hint]) { const f = m.onBeforeCompile; m.onBeforeCompile = s => { s.uniforms.uBend = BEND; f(s); }; }
}
const flat = m => { const f = Object.prototype.hasOwnProperty.call(m, 'onBeforeCompile') ? m.onBeforeCompile : null; m.onBeforeCompile = (s, r) => { if (f) f(s, r); s.uniforms.uBend = { value: VOID }; }; return m; };
const _p = new T3.Vector3(); function toScreen(x, y, z) { const b = max(0, -z - B0); _p.set(x + b * b * BEND.value.x, y - b * b * BEND.value.y, z).project(cam); return { x: (_p.x + 1) / 2 * viewW, y: (1 - _p.y) / 2 * viewH }; }

/* ---------- نور: پنج ساعتِ روز، هر مرحله‌ی شهر یکی ---------- */
const hemi = new T3.HemisphereLight('#ffffff', '#d8c09c', 2), sun = new T3.DirectionalLight('#fff0d2', 2.6); scene.add(hemi, sun, sun.target);
sun.castShadow = true; sun.shadow.bias = -.0006; sun.shadow.normalBias = .04; sun.shadow.radius = 3; { const s = sun.shadow.camera; s.left = -11; s.right = 11; s.top = 17; s.bottom = -13; s.near = 2; s.far = 62; sun.shadow.mapSize.set(1536, 1536); }
const SAAT = [
  { fa: 'صبح', top: '#5db4f2', mid: '#9fd8fa', low: '#ffeecb', fog: '#dcebee', sun: '#ffefc8', si: 2.7, sky: '#eaf6ff', gr: '#cfbf98', hi: 1.95, at: [-13, 17, 5], disc: ['#fff6cf', .62, 26, 9], film: { bloom: .11, sat: 1.12, vig: .12 } },
  { fa: 'ظهر', top: '#2f97ec', mid: '#7cc8f7', low: '#d9f2ff', fog: '#d5edf9', sun: '#fff8e4', si: 3.0, sky: '#eef7ff', gr: '#cdbf96', hi: 2.05, at: [-8, 21, 7], disc: ['#fffbe6', .4, 62, 9], film: { bloom: .1, sat: 1.13, vig: .1 } },
  { fa: 'عصر', top: '#3f94e0', mid: '#8fcdf2', low: '#ffe9c0', fog: '#f2e4ca', sun: '#ffd99c', si: 2.9, sky: '#fff2e0', gr: '#d3a97c', hi: 1.8, at: [-16, 12, 6], disc: ['#fff0b8', .57, 17, 12], film: { bloom: .15, sat: 1.12, vig: .15, tint: [1.02, 1, .96] } },
  { fa: 'غروب', top: '#5257b4', mid: '#ff8d79', low: '#ffd18c', fog: '#f0a58c', sun: '#ffb27c', si: 2.5, sky: '#ffdcd8', gr: '#a8788c', hi: 1.75, at: [-17, 9, 3], disc: ['#ffe08a', .53, 9, 15], film: { bloom: .2, sat: 1.12, vig: .18, tint: [1.03, .98, 1] } },
  { fa: 'شب', top: '#0f1444', mid: '#2b3484', low: '#6a62b8', fog: '#443f8c', sun: '#c3ceff', si: 1.75, sky: '#a8b2ff', gr: '#4c4a90', hi: 1.5, at: [-10, 18, 6], disc: ['#fff8dc', .58, 34, 7], night: 1, film: { bloom: .3, sat: 1.15, vig: .22, tint: [.97, .98, 1.05] } },
];
const FILM0 = { ...Film.g };
let NIGHT = 0; const lampMat = new T3.MeshBasicMaterial({ vertexColors: true }); // پنجره‌ها و چراغ‌ها: روز خاموش، شب روشن
/* کوه‌های دور: h(a) بلندی در زاویه‌ی a؛ bands = [[از، تا، رنگ]…] نسبت به بلندی */
function ridge(G, R, y0, h, bands, n = 220) {
  const at = (i, f) => { const a = i / n * TAU, H = h(a) * .74; return [sin(a) * R, y0 + H * f, cos(a) * R]; };
  for (const [f0, f1, c, z = 0] of bands) for (let i = 0; i < n; i++) { const a = i / n * TAU, sl = h((i + 1) / n * TAU) - h(a), k = 1 + .09 * Math.tanh(sl * 1.6), e = j => z ? z * sin(j * 1.9) * sin(j * .7 + 1) : 0, q = [at(i, f0 && f0 + e(i)), at(i + 1, f0 && f0 + e(i + 1)), at(i, f1 < 1 ? f1 + e(i) : 1), at(i + 1, f1 < 1 ? f1 + e(i + 1) : 1)], o = G.p.length / 3, C0 = C(c); for (const p of q) { G.p.push(...p); G.c.push(C0.r * k, C0.g * k, C0.b * k); } G.i.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); }
}
const waves = (seed, base, amps) => { const q = rng(seed), P = amps.map(() => q() * TAU); return a => max(0, base + amps.reduce((s, [k, v], i) => s + v * sin(a * k + P[i]), 0)); }; // k عددِ صحیح تا دورش به هم برسد
const peak = (a0, w, h) => a => { const d = abs(((a - a0 + PI * 3) % TAU) - PI) / w; return d < 1 ? h * (1 - d) ** 1.15 : 0; };
const Sky = {
  g: new T3.Group(), init() { scene.add(this.g); this.g.renderOrder = -9; },
  set(sh, k) {
    const t = SAAT[k], g = this.g, S = SHAHRHA[sh], mx = (c, v = .5) => mixc(c, t.fog, v); while (g.children.length) { const o = g.children[0]; g.remove(o); o.geometry.dispose(); if (o.material.map) o.material.map.dispose(); o.material.dispose(); }
    NIGHT = t.night || 0; lampMat.color.set(NIGHT ? '#ffffff' : '#8d8d99'); hemi.color.set(t.sky); hemi.groundColor.set(S.bounce && !NIGHT ? mixc(t.gr, S.bounce, .5) : t.gr); hemi.intensity = t.hi; sun.color.set(t.sun); sun.intensity = t.si; this.at = t.at; scene.background = new T3.Color(t.top); scene.fog = new T3.Fog(t.fog, 46, 128); Object.assign(Film.g, FILM0, { con: .12 }, t.film); Look.uRim.value.set(NIGHT ? '#aab6ff' : '#ffe9d8');
    const basic = o => flat(new T3.MeshBasicMaterial({ fog: false, depthWrite: false, ...o })), put = (m, z) => { m.renderOrder = z; m.frustumCulled = false; g.add(m); return m; };
    const tex = canvasTex(4, 512, (c, w, h) => { const q = c.createLinearGradient(0, 0, 0, h), Y = v => clamp(.5 - v / 180, 0, 1); q.addColorStop(0, t.top); q.addColorStop(Y(70), mixc(t.top, t.mid, .3)); q.addColorStop(Y(12), t.mid); q.addColorStop(Y(1), t.low); q.addColorStop(Y(-10), t.fog); q.addColorStop(1, t.fog); c.fillStyle = q; c.fillRect(0, 0, w, h); });
    put(new T3.Mesh(new T3.CylinderGeometry(215, 215, 430, 40, 1, true), basic({ map: tex, side: T3.BackSide })), -9);
    if (t.night) { const p = [], q = rng(4); for (let i = 0; i < 420; i++) { const a = q() * TAU, e = .04 + q() * .9; p.push(sin(a) * cos(e) * 200, sin(e) * 200, cos(a) * cos(e) * 200); } const G = new T3.BufferGeometry(); G.setAttribute('position', new T3.Float32BufferAttribute(p, 3)); put(new T3.Points(G, flat(new T3.PointsMaterial({ color: '#fff8e0', size: 2.4 * dpr, sizeAttenuation: false, fog: false, depthWrite: false, transparent: true, opacity: .9 }))), -8); }
    const [dc, du, dy, dr] = t.disc, da = du * TAU, dm = new T3.Mesh(new T3.PlaneGeometry(dr * 7, dr * 7), basic({ transparent: true, map: canvasTex(256, 256, (c, w) => { const q = c.createRadialGradient(128, 128, 4, 128, 128, 126), h = C(dc).getStyle(); q.addColorStop(0, dc); q.addColorStop(.275, dc); q.addColorStop(.29, h.replace('rgb', 'rgba').replace(')', ',.42)')); q.addColorStop(1, h.replace('rgb', 'rgba').replace(')', ',0)')); c.fillStyle = q; c.fillRect(0, 0, w, w); if (t.night) { c.fillStyle = '#e6dcb4'; for (const [x, y, r] of [[112, 112, 7], [140, 134, 9], [122, 148, 5]]) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); } } }) })); dm.position.set(sin(da) * 190, dy, cos(da) * 190); dm.lookAt(0, 0, 0); put(dm, -7);
    const G = { p: [], c: [], i: [] }; S.kuh((R, y, h, bands, n) => ridge(G, R, y, h, bands.map(([a, b, c, z]) => [a, b, mx(NIGHT ? mixc(c, '#1a1c5a', .55) : k === 3 ? mixc(c, '#8a4a7a', .25) : c, clamp((R - 130) / 150, .1, .5)), z]), n)); const B = new T3.BufferGeometry(); B.setAttribute('position', new T3.Float32BufferAttribute(G.p, 3)); B.setAttribute('color', new T3.Float32BufferAttribute(G.c, 3)); B.setIndex(G.i); put(new T3.Mesh(B, basic({ vertexColors: true, side: T3.DoubleSide })), -5);
    const cl = new Geo('cloth'), q = rng(sh.length * 7 + k), L0 = LOD; LOD = .62; if (!S.clear) for (let i = 0; i < 13; i++) { const a = i / 13 * TAU + q() * .3, y = 26 + q() * 34, s = 4 + q() * 5; for (const [dx, dy2, r] of [[0, 0, 1], [-1.05, -.2, .68], [1.1, -.16, .72], [-.45, .46, .7], [.5, .42, .66]]) cl.ball(NIGHT ? '#5058a8' : k === 3 ? '#ffc0ac' : k === 2 ? '#fff0d4' : '#ffffff', r * s, sin(a) * 170 + cos(a) * dx * s * 1.1, y + dy2 * s, cos(a) * 170 - sin(a) * dx * s * 1.1, { sy: .62, s: 14 }); } LOD = L0; if (cl.p.length) { this.cl = put(new T3.Mesh(cl.geometry(), basic({ vertexColors: true, transparent: true, opacity: NIGHT ? .5 : .92 })), -4); } else this.cl = null;
  },
  step(dt) { this.g.position.set(cam.position.x, cam.position.y * .5, cam.position.z); if (this.cl) this.cl.rotation.y += dt * .004; const [x, y, z] = this.at; sun.target.position.set(W.x * .5, 0, -4); sun.position.set(W.x * .5 + x, y, -4 + z); },
};

/* ---------- زمین و ریل ---------- */
const Road = {
  g: new T3.Group(),
  init() {
    scene.add(this.g); const seg = (w, d, nz, x, y) => { const p = new T3.PlaneGeometry(w, d, w > 60 ? 6 : 1, nz); p.rotateX(-PI / 2); p.translate(x, y, -d / 2 + 26); return p; };
    this.land = new T3.Mesh(seg(260, 176, 88, 0, -.34), lam({}, { g: .04 })); this.land.receiveShadow = true; this.g.add(this.land);
    const stone = canvasTex(256, 256, (g, w) => { g.fillStyle = '#b3a79f'; g.fillRect(0, 0, w, w); const q = rng(9); for (let i = 0; i < 1500; i++) { const x = q() * w, y = q() * w, r = 2 + q() * 3.6; g.fillStyle = ['#c2b7ae', '#a1958d', '#cfc5bb', '#ab9e95', '#b9ada3'][i % 5]; for (const [a, b] of [[0, 0], [w, 0], [-w, 0], [0, w], [0, -w]]) { g.beginPath(); g.ellipse(x + a, y + b, r, r * .75, q() * 3, 0, TAU); g.fill(); } } }, { repeat: [1, 1] }); this.stone = stone;
    const P = [], U = [], I = [], X = [[-4.7, -.36], [-3.6, .02], [3.6, .02], [4.7, -.36]], nz = 88; for (let i = 0; i <= nz; i++) for (const [x, y] of X) { const z = 26 - i * 2; P.push(x, y, z); U.push(x / 2.6, z / 2.6); } for (let i = 0; i < nz; i++) for (let j = 0; j < 3; j++) { const k = i * 4 + j; I.push(k, k + 1, k + 4, k + 1, k + 5, k + 4); } const G = new T3.BufferGeometry(); G.setAttribute('position', new T3.Float32BufferAttribute(P, 3)); G.setAttribute('uv', new T3.Float32BufferAttribute(U, 2)); G.setIndex(I); G.computeVertexNormals(); this.bed = new T3.Mesh(G, lam({ map: stone }, { g: .05 })); this.bed.receiveShadow = true; this.g.add(this.bed);
    const o = new T3.Object3D(), tie = (r, from, N) => { const w = new Geo('wood'); w.box('#8a5a3c', 1.72, .1, .3, 0, .01, 0, r ? { r: .03 } : {}); for (const s of [-1, 1]) w.box('#5d6470', .2, .03, .16, s * .54, .1, 0); const m = new T3.InstancedMesh(w.geometry(), M.vert, N * 3); m.receiveShadow = true; m.frustumCulled = false; for (let i = 0; i < N; i++) for (let l = 0; l < 3; l++) { o.position.set((l - 1) * LW, 0, from - i); o.updateMatrix(); m.setMatrixAt(i * 3 + l, o.matrix); } return m; };
    this.st = new T3.Group(); this.st.add(tie(1, 12, 34), tie(0, -22, 110)); this.g.add(this.st);
    const rail = new Geo('steel'); for (let l = 0; l < 3; l++) for (const s of [-1, 1]) for (const [w, h, y, c] of [[.075, .1, .1, '#8f9cab'], [.1, .045, .19, '#dfe6ee']]) { const g = new T3.BoxGeometry(w, h, 170, 1, 1, 85); rail.put(g, mat4((l - 1) * LW + s * .54, y + h / 2, -62), c, { m: 'steel' }); } const r = rail.mesh(M.vert, false, true); r.frustumCulled = false; this.g.add(r);
  },
  set(kind, a, c, m = 9) { const [f, , gl] = GR[kind], t = this.land.material.map; if (t) t.dispose(); const x = canvasTex(512, 512, (g, w) => f(g, w, a, c, rng(5)), { repeat: [260 / m, 176 / m] }); this.land.material.map = x; this.land.material.needsUpdate = true; this.m = m; if (this.land.material.look) this.land.material.look.uG.value.set(gl * .3, 0); },
  step() { const d = W.dist; this.land.material.map.offset.y = (d / this.m) % 1; this.stone.offset.y = -(d / 2.6) % 1; this.st.position.z = d % 1; BEND.value.x = W.curve; },
};

/* ---------- ذره‌ها: roll یعنی با زمین به عقب می‌رود ---------- */
const FX = {
  N: 170, pool: [], n: 0, o: new T3.Object3D(),
  init() { this.m = new T3.InstancedMesh(new T3.SphereGeometry(1, 14, 9), new T3.MeshBasicMaterial({ transparent: true, opacity: .94 }), this.N); this.m.frustumCulled = false; for (let i = 0; i < this.N; i++) { this.pool.push({ t: 1, d: 1, x: 0, y: -9, z: 0, vx: 0, vy: 0, vz: 0, s: 0, g: 0, w: 0 }); this.m.setColorAt(i, C('#ffffff')); } scene.add(this.m); },
  put(x, y, z, vx, vy, vz, s, d, c, o = {}) { const i = this.n = (this.n + 1) % this.N; Object.assign(this.pool[i], { c: C(c), t: -(o.wait || 0), d, x, y, z, vx, vy, vz, s, g: o.g || 0, w: o.w || 0, k: o.flat || 0, r: o.roll === undefined ? 1 : o.roll, up: o.grow || 0 }); },
  puff(x, y, z, n = 9, c = '#ffffff', s = 1) { for (let i = 0; i < n; i++) { const a = i / n * TAU; this.put(x, y, z, cos(a) * 1.7 * s, .6 + Math.random() * .8, sin(a) * 1.3 * s, (.13 + Math.random() * .1) * s, .6, c, { g: 1 }); } },
  stars(x, y, z, n = 12, cs = ['#ffd21f', '#fff3a0', '#ff9f1c', '#ffffff']) { for (let i = 0; i < n; i++) { const a = i / n * TAU + Math.random(); this.put(x, y, z, cos(a) * 2.6, 2.4 + sin(a) * 2, sin(a) * 1.2, .07 + Math.random() * .06, .85, cs[i % cs.length], { g: 5, roll: .4 }); } },
  hearts(x, y, z) { for (let i = 0; i < 7; i++) this.put(x + (i - 3) * .18, y, z, (i - 3) * .2, 1.3 + (i % 2) * .5, 0, .08, 1.1, pick(['#ff5a7f', '#ff9fc0', '#ffd21f']), { wait: i * .05, w: 3, roll: 0 }); },
  paper(n = 60, x = 0, z = 0, w = 7) { for (let i = 0; i < n; i++) this.put(x + (Math.random() - .5) * w, 6 + Math.random() * 2.5, z + (Math.random() - .5) * w, (Math.random() - .5) * .8, -1.9 - Math.random(), .2, .065 + Math.random() * .05, 3.4, CL6[i % 6], { wait: Math.random() * .9, w: 6, flat: 1, roll: 0 }); },
  step(dt) { const o = this.o; let n = 0; for (let i = 0; i < this.N; i++) { const p = this.pool[i]; if (p.t >= p.d) continue; { p.t += dt; if (p.t > 0) { p.vy -= p.g * dt; p.x += (p.vx + p.w * .14 * sin(p.t * 6 + i)) * dt; p.y += p.vy * dt; p.z += (p.vz + p.r * W.v) * dt; } } const k = p.t / p.d, s = p.t <= 0 || k >= 1 ? 0 : p.s * (p.up ? (1 + k * p.up) * min(1, (1 - k) * 2.2) : k < .15 ? k / .15 : 1 - (k - .15) / .85 * .75); if (!s) continue; const nr = smooth(3, 6.5, hypot(p.x - cam.position.x, p.y - cam.position.y, p.z - cam.position.z)); o.position.set(p.x, p.y, p.z); o.rotation.set(p.k ? p.t * 5 + i : 0, p.k ? i : 0, 0); o.scale.set(max(.0001, s * nr), max(.0001, (p.k ? s * .3 : s) * nr), max(.0001, s * nr)); o.updateMatrix(); this.m.setMatrixAt(n, o.matrix); this.m.setColorAt(n++, p.c); } this.m.count = n; this.m.instanceMatrix.needsUpdate = true; this.m.instanceColor.needsUpdate = true; },
};

/* ---------- دوربین: هر نما یک جا و یک نگاه ---------- */
const Cam = {
  p: new T3.Vector3(0, 6, 9), l: new T3.Vector3(0, 1, -7), f: 50, shake: 0, view: 'menu', k: 5, gp: new T3.Vector3(), gl: new T3.Vector3(), gf: 50,
  go(v, k = 3.2, now) { this.view = v; this.k = k; if (now) { this.aim(); this.p.copy(this.gp); this.l.copy(this.gl); this.f = this.gf; } },
  aim() { const wide = viewW > viewH * 1.05, a = viewW / viewH; VIEW[this.view](this.gp, this.gl, wide, a, this); },
  step(dt) { this.gf = 50; this.aim(); const q = 1 - exp(-this.k * dt), s = this.shake; this.p.lerp(this.gp, q); this.l.lerp(this.gl, q); this.f += (this.gf - this.f) * q; this.shake = max(0, s - dt * 1.8); cam.position.copy(this.p); cam.position.x += s * .2 * sin(s * 71); cam.position.y += s * .22 * sin(s * 53 + 1); if (abs(cam.fov - this.f) > .01) { cam.fov = this.f; cam.updateProjectionMatrix(); } cam.lookAt(this.l); cam.updateMatrixWorld(); },
};
/* چند متر در پهنا باید پیدا باشد → فاصله */
const span = (m, wide, f = 50) => m / 2 / (Math.tan(f * PI / 360) * (viewW / viewH));
