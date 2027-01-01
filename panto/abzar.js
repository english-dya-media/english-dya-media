/* =====================================================================
   ابزارهای پایه: ریاضی، سازنده‌ی هندسه، متریال‌ها، حرکت‌های نرم
   (سازنده‌ی هندسه همان است که در بازی‌های قبلی بازی‌خونه هم هست)
   ===================================================================== */
'use strict';
const { PI, sin, cos, abs, min, max, hypot, atan2, floor, sqrt, exp, sign, round } = Math;
const TAU = PI * 2;
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const damp = (a, b, k, dt) => lerp(a, b, 1 - exp(-k * dt));
const pick = a => a[floor(Math.random() * a.length)];
const rng = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const fa = n => String(n).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]).replace('.', '٫');
const $ = id => document.getElementById(id);

const T3 = THREE;
const hexCache = {};
const C = h => hexCache[h] || (hexCache[h] = new T3.Color(h)); // sRGB → خطی

/* ---------- هندسه‌ی ادغام‌شده با رنگ رأس‌ها ---------- */
const _v = new T3.Vector3(), _n = new T3.Vector3(), _q = new T3.Quaternion(), _e = new T3.Euler(), _s = new T3.Vector3(), _nm = new T3.Matrix3();
const mat4 = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) =>
  new T3.Matrix4().compose(new T3.Vector3(x, y, z), _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ')), _s.set(sx, sy, sz));
const geoCache = {};
let LOD = 1; // کمتر از ۱: تکه‌های کم‌ضلع‌تر برای منظره‌های دور
const seg = (s, m) => LOD === 1 ? s : max(m, round(s * LOD));
const cached = (k, f) => geoCache[k] || (geoCache[k] = f());
const unitBox = () => cached('box', () => new T3.BoxGeometry(1, 1, 1));
function roundBox(w, h, d, r) {
  return cached(`rb${w.toFixed(3)},${h.toFixed(3)},${d.toFixed(3)},${r},${LOD}`, () => {
    // پنج تکه در هر ضلع: وسط تخت، لبه‌ها با زاویه‌ی ۲۲ و ۴۵ درجه گرد
    const s = LOD === 1 ? 5 : 3, g = new T3.BoxGeometry(1, 1, 1, s, s, s), p = g.attributes.position, n = g.attributes.normal;
    r = min(r, w / 2, h / 2, d / 2);
    const bx = w / 2 - r, by = h / 2 - r, bz = d / 2 - r, q = v => sign(v) * (abs(v) < .2 ? 0 : abs(v) < .4 ? .414 : 1);
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
      _n.set(q(x), q(y), q(z)).normalize();
      p.setXYZ(i, bx * sign(x) + _n.x * r, by * sign(y) + _n.y * r, bz * sign(z) + _n.z * r);
      n.setXYZ(i, _n.x, _n.y, _n.z);
    }
    return g;
  });
}
class Geo {
  constructor(st = 'plastic') { this.p = []; this.n = []; this.c = []; this.i = []; this.g = []; this.M = new T3.Matrix4(); this.ao = 0; this.st = st; }
  // f داخل دستگاه مختصات محلی اجرا می‌شود
  at(x, y, z, ry, f, s = 1) { const o = this.M; this.M = o.clone().multiply(mat4(x, y, z, 0, ry, 0, s)); f(this); this.M = o; return this; }
  tilt(x, y, z, rx, ry, rz, f, s = 1) { const o = this.M; this.M = o.clone().multiply(mat4(x, y, z, rx, ry, rz, s)); f(this); this.M = o; return this; }
  // o: عدد (سایه‌ی پایین) یا {ao, m: جنس}
  put(g, m, col, o) {
    const O = typeof o === 'object' && o || {}, ao = typeof o === 'number' ? o : O.ao || this.ao, as = O.m ? STUFF[O.m] : null, df = STUFF[this.st];
    const M = this.M.clone().multiply(m), P = g.attributes.position, N = g.attributes.normal, base = this.p.length / 3;
    _nm.getNormalMatrix(M);
    const fn = typeof col === 'function', c0 = fn ? null : C(col);
    for (let i = 0; i < P.count; i++) {
      const lx = P.getX(i), ly = P.getY(i), lz = P.getZ(i);
      _v.set(lx, ly, lz).applyMatrix4(M); _n.set(N.getX(i), N.getY(i), N.getZ(i)).applyMatrix3(_nm).normalize();
      const hx = fn ? col(lx, ly, lz, i) : col, c = fn ? C(hx) : c0, q = as || SHINE[hx] || df, k = ao ? lerp(1 - ao, 1, smooth(0, .7, _v.y)) : 1;
      this.p.push(_v.x, _v.y, _v.z); this.n.push(_n.x, _n.y, _n.z); this.c.push(c.r * k, c.g * k, c.b * k); this.g.push(q[0], q[1]);
    }
    const I = g.index;
    if (I) for (let i = 0; i < I.count; i++) this.i.push(base + I.getX(i));
    else for (let i = 0; i < P.count; i++) this.i.push(base + i);
    return this;
  }
  // جعبه: y یعنی کف جعبه. o: {r گردی گوشه، rx ry rz چرخش}
  box(c, w, h, d, x = 0, y = 0, z = 0, o = {}) {
    const m = mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, ...(o.r ? [1] : [w, h, d]));
    return this.put(o.r ? roundBox(w, h, d, o.r) : unitBox(), m, c, o);
  }
  cyl(c, r1, r2, h, x = 0, y = 0, z = 0, o = {}) {
    const s = seg(o.s || 18, 5), g = cached(`cy${r1},${r2},${h},${s},${o.open ? 1 : 0}`, () => new T3.CylinderGeometry(r1, r2, h, s, 1, !!o.open));
    return this.put(g, mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, 1, o.sz || 1), c, o);
  }
  ball(c, r, x = 0, y = 0, z = 0, o = {}) {
    const s = seg(o.s || 16, 6), g = cached(`sp${s}`, () => new T3.SphereGeometry(1, s, max(LOD === 1 ? 6 : 4, floor(s * .7))));
    return this.put(g, mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, r * (o.sx || 1), r * (o.sy || 1), r * (o.sz || 1)), c, o);
  }
  dome(c, r, x, y, z, o = {}) {
    const s = seg(o.s || 20, 7), g = cached(`dm${o.a || .5},${s}`, () => new T3.SphereGeometry(1, s, max(7, s >> 1), 0, TAU, 0, PI * (o.a || .5)));
    return this.put(g, mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, r * (o.sx || 1), r * (o.sy || 1), r * (o.sz || 1)), c, o);
  }
  cap(c, r, l, x = 0, y = 0, z = 0, o = {}) { // کپسول، مرکز در (x,y,z)
    const n = o.s || 0, g = cached(`cp${r},${l},${LOD},${n}`, () => n ? new T3.CapsuleGeometry(r, l, n < 7 ? 1 : 2, n) : LOD === 1 ? new T3.CapsuleGeometry(r, l, 5, 14) : new T3.CapsuleGeometry(r, l, 1, r < .06 ? 5 : 7));
    return this.put(g, mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, o.sy || 1, o.sz || 1), c, o);
  }
  torus(c, R, r, x = 0, y = 0, z = 0, o = {}) {
    const s = seg(o.s || 26, 8), g = cached(`to${R},${r},${o.arc || TAU},${s},${LOD}`, () => new T3.TorusGeometry(R, r, LOD === 1 ? 8 : 5, s, o.arc || TAU));
    return this.put(g, mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, o.sy || 1, o.sz || 1), c, o);
  }
  cone(c, r, h, x, y, z, o = {}) { return this.cyl(c, 0, r, h, x, y, z, o); }
  // جعبه‌ای که بالایش جمع می‌شود
  taper(c, w, h, d, tx, tz, x, y, z, o = {}) {
    const g = cached(`tp${tx},${tz},${o.ox || 0}`, () => { const q = new T3.BoxGeometry(1, 1, 1).toNonIndexed(), p = q.attributes.position; for (let i = 0; i < p.count; i++) if (p.getY(i) > 0) { p.setX(i, p.getX(i) * tx + (o.ox || 0)); p.setZ(i, p.getZ(i) * tz); } q.computeVertexNormals(); return q; });
    return this.put(g, mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, w, h, d), c, o);
  }
  // نیم‌رخ دورانی: pts = [[شعاع، ارتفاع]…]
  lathe(c, pts, x = 0, y = 0, z = 0, o = {}) { return this.put(cached('la' + pts.join('|') + seg(o.s || 24, 7), () => new T3.LatheGeometry(pts.map(p => new T3.Vector2(p[0], p[1])), seg(o.s || 24, 7))), mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, o.sy || 1, o.sz || 1), c, o); }
  // لوله از روی چند نقطه
  tube(c, pts, r, o = {}) { return this.put(new T3.TubeGeometry(new T3.CatmullRomCurve3(pts.map(p => new T3.Vector3(...p)), !!o.closed), seg(o.n || 24, 4), r, seg(o.s || 8, 4), !!o.closed), mat4(), c, o); }
  // شکل تخت با ضخامت: f(shape) مسیر را می‌کشد
  extrude(c, f, d, x = 0, y = 0, z = 0, o = {}) { const s = new T3.Shape(); f(s); const e = new T3.ExtrudeGeometry(s, { depth: d, bevelEnabled: !!o.bevel, bevelSize: o.bevel || 0, bevelThickness: o.bevel || 0, bevelSegments: LOD === 1 ? 2 : 1, curveSegments: LOD === 1 ? 12 : 5 }); return this.put(e, mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0), c, o); }
  // رویه‌ی خمیده: f(u, v) نقطه می‌دهد، c می‌تواند تابع رنگ (u, v) باشد
  sheet(nu, nv, f, c) {
    const g = new T3.BufferGeometry(), p = [], ix = [], uv = []; for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) { p.push(...f(i / nu, j / nv)); uv.push([i / nu, j / nv]); if (i < nu && j < nv) { const k = i * (nv + 1) + j; ix.push(k, k + nv + 1, k + 1, k + 1, k + nv + 1, k + nv + 2); } }
    g.setAttribute('position', new T3.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); return this.put(g, mat4(), typeof c === 'function' ? (x, y, z, i) => c(...uv[i]) : c);
  }
  /* رویه‌ی بسته با رنگ‌های تیز: هر خانه رنگ خودش را از c(u, v) وسطش می‌گیرد؛ رو به بیرون را خودش پیدا می‌کند (o.out وقتی رویه باز است: نقطه‌ای که پشتش است) */
  skin(nu, nv, f, c, o = {}) {
    const P = [], N = [], w = nv + 1, C0 = [0, 0, 0]; for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) { const p = f(i / nu, j / nv); P.push(p); for (let k = 0; k < 3; k++) C0[k] += p[k]; } const O = o.out || C0.map(v => v / P.length), at = (i, j) => P[clamp(i, 0, nu) * w + clamp(j, 0, nv)]; let vote = 0; const wrap = !o.out && hypot(...P[0].map((v, k) => v - P[nu * w][k])) < 1e-3;
    for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) { const a = wrap && i === 0 ? at(nu - 1, j) : at(i - 1, j), b = wrap && i === nu ? at(1, j) : at(i + 1, j), d = at(i, j - 1), e = at(i, j + 1), u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [e[0] - d[0], e[1] - d[1], e[2] - d[2]], n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = hypot(...n) || 1, p = at(i, j); N.push(l < 1e-6 || l === 1 && !(n[0] || n[1] || n[2]) ? null : n.map(q => q / l)); vote += (n[0] * (p[0] - O[0]) + n[1] * (p[1] - O[1]) + n[2] * (p[2] - O[2])) / l; }
    const s = vote < 0 ? -1 : 1; for (let i = 0; i < N.length; i++) if (!N[i]) { const v = P[i].map((q, k) => q - O[k]), l = hypot(...v) || 1; N[i] = v.map(q => q / l * s); } const pos = [], nor = [], ix = [], col = []; for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const k = pos.length / 3, q = typeof c === 'function' ? c((i + .5) / nu, (j + .5) / nv) : c; for (const [x, y] of [[i, j], [i + 1, j], [i, j + 1], [i + 1, j + 1]]) { pos.push(...P[x * w + y]); nor.push(...N[x * w + y].map(v => v * s)); col.push(q); } if (s > 0) ix.push(k, k + 1, k + 2, k + 2, k + 1, k + 3); else ix.push(k, k + 2, k + 1, k + 2, k + 3, k + 1); }
    const g = new T3.BufferGeometry(); g.setAttribute('position', new T3.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T3.Float32BufferAttribute(nor, 3)); g.setIndex(ix); return this.put(g, mat4(), typeof c === 'function' ? (x, y, z, i) => col[i] : c, o);
  }
  add(o) { const k = this.p.length / 3; for (const v of o.p) this.p.push(v); for (const v of o.n) this.n.push(v); for (const v of o.c) this.c.push(v); for (const v of o.g) this.g.push(v); for (const v of o.i) this.i.push(v + k); return this; }
  geometry() {
    const g = new T3.BufferGeometry();
    g.setAttribute('position', new T3.Float32BufferAttribute(this.p, 3));
    g.setAttribute('normal', new T3.Float32BufferAttribute(this.n, 3));
    g.setAttribute('color', new T3.Float32BufferAttribute(this.c, 3));
    g.setAttribute('aG', new T3.Float32BufferAttribute(this.g, 2));
    g.setIndex(this.p.length / 3 > 65535 ? new T3.Uint32BufferAttribute(this.i, 1) : new T3.Uint16BufferAttribute(this.i, 1));
    g.computeBoundingSphere();
    return g;
  }
  mesh(mat = M.vert, cast = true, recv = true) { const m = new T3.Mesh(this.geometry(), mat); m.castShadow = cast; m.receiveShadow = recv; return m; }
}
function canvasTex(w, h, draw, o = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 4;
  if (o.repeat) { t.wrapS = t.wrapT = T3.RepeatWrapping; t.repeat.set(...o.repeat); }
  return t;
}
/* صفحه‌ی نقش‌دار: دیوار (رو به z+) یا کف (رو به بالا) */
function panel(tex, w, h, x, y, z, o = {}) {
  const m = new T3.Mesh(new T3.PlaneGeometry(w, h), o.mat || lam({ map: tex, transparent: !!o.alpha, side: o.two ? T3.DoubleSide : T3.FrontSide }, { g: o.g, m: o.m }));
  m.position.set(x, y, z); m.rotation.set(o.floor ? -PI / 2 : o.rx || 0, o.ry || 0, o.rz || 0); m.receiveShadow = o.recv !== false; return m;
}

/* ---------- صحنه و متریال‌ها ---------- */
const scene = new T3.Scene();
const INK = '#35102c'; // خط دور
/* خط دور: همان شکل کمی بزرگ‌تر و پشت‌ورو؛ own یعنی رنگش تیره‌ی رنگ خود وسیله است */
const lineMat = (color, w, own) => { const m = new T3.MeshBasicMaterial({ color, side: T3.BackSide, vertexColors: !!own }); m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', `vec3 transformed = position + normal * ${w.toFixed(4)};`); if (own) s.fragmentShader = s.fragmentShader.replace('#include <color_fragment>', 'diffuseColor.rgb = mix( diffuseColor.rgb, vColor * vColor * .34, .62 );'); }; m.customProgramCacheKey = () => 'line' + w + !!own; return m; };
const M = {
  vert: lam({ vertexColors: true }),
  two: lam({ vertexColors: true, side: T3.DoubleSide }),
  glow: new T3.MeshBasicMaterial({ vertexColors: true }),
  line: lineMat(INK, .0105, 1), fat: lineMat(INK, .0115, 1), hot: lineMat('#ffffff', .05), hint: lineMat('#ffd21f', .06),
};
/* اسباب‌بازی: چیزی که می‌شود به آن دست زد؛ همیشه خط دور دارد. b شکل‌های اصلی، d جزئیات بی‌خط */
function toy(f, line = M.line, st) { // dispose: برای حافظه‌ی cached
  const b = new Geo(st), d = new Geo(st), g = new T3.Group(); f(b, d);
  const full = new Geo().add(b).add(d); g.fill = full.mesh(M.vert); g.line = new T3.Mesh(b.geometry(), line); g.base = line; g.add(g.fill, g.line);
  g.rotation.order = 'YXZ'; return g;
}
const mark = (g, mat) => { if (g && g.line) g.line.material = mat || g.base; };

/* ---------- حرکت‌های نرم ---------- */
const Tw = [];
const ease = { io: k => k * k * (3 - 2 * k), out: k => 1 - (1 - k) ** 3, in: k => k * k * k, lin: k => k, back: k => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, bounce: k => { const n = 7.5625, d = 2.75; return k < 1 / d ? n * k * k : k < 2 / d ? n * (k -= 1.5 / d) * k + .75 : k < 2.5 / d ? n * (k -= 2.25 / d) * k + .9375 : n * (k -= 2.625 / d) * k + .984375; } };
const tween = (d, f, e = ease.io) => new Promise(ok => { Tw.push({ t: 0, d, f, e, ok }); f(e(0), 0); });
const wait = d => tween(d, () => {});
function stepTweens(dt) { for (let i = 0; i < Tw.length; i++) { const w = Tw[i]; w.t += dt; const k = min(1, w.t / w.d); w.f(w.e(k), k); if (k >= 1) { Tw.splice(i--, 1); w.ok(); } } }
