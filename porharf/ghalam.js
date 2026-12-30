'use strict';
// قلم سه‌بعدی: همه‌ی شکل‌ها در چند مش بزرگ با رنگ روی رأس‌ها و شماره‌ی بافت جمع می‌شوند.
// هسته‌اش همان Geo بازی «فرار از دست مسعود» است، به‌اضافه‌ی بافت و درخشش.
window.Ghalam = (() => {
const T = THREE, { PI, sin, cos, abs, min, max, floor, sign, hypot } = Math, TAU = PI * 2, L = Naghsh.L;
let QF = 1; const quality = v => { const o = QF; if (v !== undefined) QF = v; return o }, sg = v => QF === 1 ? v : max(5, Math.round(v * QF)); // ظرافت شکل‌های گرد
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, smooth = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v) };
const hexC = {}, C = h => h.isColor ? h : hexC[h] || (hexC[h] = new T.Color(h));
const _v = new T.Vector3, _l = new T.Vector3, _n = new T.Vector3, _k = new T.Vector3, _q = new T.Quaternion, _e = new T.Euler, _s = new T.Vector3, _w = new T.Matrix3, _x = new T.Matrix3;
const mat4 = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) => new T.Matrix4().compose(new T.Vector3(x, y, z), _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ')), _s.set(sx, sy, sz));
const gc = {}, cached = (k, f) => gc[k] || (gc[k] = f()), unitBox = () => cached('box', () => new T.BoxGeometry(1, 1, 1)), unitPl = () => cached('pl', () => new T.PlaneGeometry(1, 1));
function roundBox(w, h, d, r) { return cached(`rb${QF < 1 ? 'l' : ''}${w.toFixed(3)},${h.toFixed(3)},${d.toFixed(3)},${r}`, () => { const s = QF < 1 || max(w, h, d) < .35 ? 2 : 3, g = new T.BoxGeometry(1, 1, 1, s, s, s), p = g.attributes.position, n = g.attributes.normal, u = new T.Vector3; r = min(r, w / 2, h / 2, d / 2); const bx = w / 2 - r, by = h / 2 - r, bz = d / 2 - r, hs = .5 / s; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); u.set(x - sign(x) * hs, y - sign(y) * hs, z - sign(z) * hs).normalize(); p.setXYZ(i, bx * sign(x) + u.x * r, by * sign(y) + u.y * r, bz * sign(z) + u.z * r); n.setXYZ(i, u.x, u.y, u.z) } return g }) }

/* طاق ایرانی: شانه‌ی پر و نوک تیز. نقطه‌ها از پایین چپ تا پایین راست */
function archPts(w, sp, ap, n = 8, foot = 0) { const a = w / 2, h = ap - sp, P = [[-a, foot]]; const B = t => { const u = 1 - t; return [-a * (u * u * u + 3 * u * u * t) - a * .56 * 3 * u * t * t, sp * u * u * u + (sp + h * .56) * 3 * u * u * t + (ap - h * .13) * 3 * u * t * t + ap * t * t * t] }; for (let i = 0; i <= n; i++) P.push(B(i / n)); for (let i = n - 1; i >= 0; i--) { const [x, y] = B(i / n); P.push([-x, y]) } P.push([a, foot]); return P }
const pathOf = (pts, K = T.Shape) => { const s = new K; pts.forEach(([x, y], i) => i ? s.lineTo(x, y) : s.moveTo(x, y)); s.closePath?.(); return s };
const rectShape = (x0, y0, x1, y1) => pathOf([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]);
const key = a => a.map(v => typeof v === 'number' ? v.toFixed(3) : v).join();
const wallArch = (W, H, w, sp, ap, y0 = 0) => cached('wa' + key([W, H, w, sp, ap, y0]), () => new T.ShapeGeometry(pathOf([[W / 2, y0], [W / 2, H], [-W / 2, H], [-W / 2, y0], ...archPts(w, sp, ap, 8, y0)]))); // دیوار با سوراخ طاق
const archFill = (w, sp, ap, y0 = 0) => cached('af' + key([w, sp, ap, y0]), () => { const g = new T.ShapeGeometry(pathOf(archPts(w, sp, ap, 8, y0))), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + .5, (p.getY(i) - y0) / (ap - y0)); return g });
const archRing = (w, sp, ap, t, d) => cached('ar' + key([w, sp, ap, t, d]), () => new T.ExtrudeGeometry(pathOf([...archPts(w + 2 * t, sp, ap + t * 1.15), ...archPts(w, sp, ap).reverse()]), { depth: d, bevelEnabled: false, curveSegments: 1 })); // قاب دور طاق
const archIn = (w, sp, ap, d) => cached('ai' + key([w, sp, ap, d]), () => { const P = archPts(w, sp, ap), p = [], n = [], u = [], ix = []; let l = 0; for (let i = 0; i < P.length; i++) { const a = P[max(0, i - 1)], b = P[min(P.length - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], k = hypot(dx, dy) || 1; if (i) l += hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); for (const z of [0, -d]) { p.push(P[i][0], P[i][1], z); n.push(dy / k, -dx / k, 0); u.push(l, -z) } if (i) { const q = i * 2; ix.push(q - 2, q, q - 1, q - 1, q, q + 1) } } const g = new T.BufferGeometry; g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(ix); return g }); // سقف و جرز داخل طاق

class Geo {
  constructor() { this.p = []; this.n = []; this.c = []; this.t = []; this.i = []; this.M = new T.Matrix4 }
  at(x, y, z, ry, f, s = 1) { const o = this.M; this.M = o.clone().multiply(mat4(x, y, z, 0, ry, 0, s)); f(this); this.M = o; return this }
  pushZ(z) { this.K = this.M; this.M = this.M.clone().multiply(mat4(0, 0, z)); return this }
  popZ() { this.M = this.K }
  pos(x, y, z) { return new T.Vector3(x, y, z).applyMatrix4(this.M) }
  // o: l نام بافت، s کاشی در متر، rect [u0,v0,u1,v1] از بافت، k [تکرار افقی، عمودی] برای شکل‌های گرد، glow، ao
  put(g, m, col, o = {}) {
    const W = this.M.clone().multiply(m), P = g.attributes.position, N = g.attributes.normal, U = g.attributes.uv, base = this.p.length / 3, lay = o.l ? L[o.l] : 0, s = o.s || .8, glow = o.glow || 0, r = o.rect, k = o.k, ao = o.ao || 0; if (lay === undefined) throw Error('layer ' + o.l);
    _w.getNormalMatrix(W); _x.getNormalMatrix(m); const fn = typeof col === 'function', c0 = fn ? null : C(col || '#ffffff');
    for (let i = 0; i < P.count; i++) {
      _l.set(P.getX(i), P.getY(i), P.getZ(i)); const lx = _l.x, ly = _l.y, lz = _l.z; _n.set(N.getX(i), N.getY(i), N.getZ(i)); _k.copy(_n).applyMatrix3(_x).normalize(); _n.applyMatrix3(_w).normalize(); _l.applyMatrix4(m); _v.copy(_l).applyMatrix4(this.M);
      const c = fn ? C(col(lx, ly, lz, _n, _v)) : c0, q = ao ? lerp(1 - ao, 1, smooth(0, o.aoh || .9, _v.y)) : 1; let u = 0, v = 0;
      if (lay) { if (r) { u = lerp(r[0], r[2], U.getX(i)); v = lerp(r[3], r[1], U.getY(i)) } else if (k) { u = U.getX(i) * k[0]; v = -U.getY(i) * k[1] } else { const ax = abs(_k.x), ay = abs(_k.y), az = abs(_k.z); if (ay > ax && ay > az) { u = _l.x * s; v = _l.z * s } else if (ax > az) { u = -_l.z * s * sign(_k.x); v = -_l.y * s } else { u = _l.x * s * sign(_k.z || 1); v = -_l.y * s } } }
      this.p.push(_v.x, _v.y, _v.z); this.n.push(_n.x, _n.y, _n.z); this.c.push(c.r * q, c.g * q, c.b * q); this.t.push(u, v, lay, glow) }
    const I = g.index, flip = W.determinant() < 0; const tri = (a, b, c) => flip ? this.i.push(a, c, b) : this.i.push(a, b, c); if (I) for (let i = 0; i < I.count; i += 3) tri(base + I.getX(i), base + I.getX(i + 1), base + I.getX(i + 2)); else for (let i = 0; i < P.count; i += 3) tri(base + i, base + i + 1, base + i + 2); return this }
  box(c, w, h, d, x = 0, y = 0, z = 0, o = {}) { return this.put(o.r ? roundBox(w, h, d, o.r) : unitBox(), mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, ...(o.r ? [1] : [w, h, d])), c, o) }
  cyl(c, r1, r2, h, x = 0, y = 0, z = 0, o = {}) { const s = sg(o.sg || 12); return this.put(cached(`cy${r1},${r2},${h},${s},${o.open ? 1 : 0}`, () => new T.CylinderGeometry(r1, r2, h, s, 1, !!o.open)), mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, 1, o.sz || 1), c, o) }
  ball(c, r, x = 0, y = 0, z = 0, o = {}) { const s = sg(o.sg || 12); return this.put(cached(`sp${s}`, () => { if (s < 6) { const g = new T.IcosahedronGeometry(1, 0), n = g.attributes.normal, p = g.attributes.position; for (let i = 0; i < p.count; i++) n.setXYZ(i, p.getX(i), p.getY(i), p.getZ(i)); return g } return new T.SphereGeometry(1, s, s < 8 ? 4 : max(5, floor(s * .7))) }), mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, r * (o.sx || 1), r * (o.sy || 1), r * (o.sz || 1)), c, o) }
  dome(c, r, x, y, z, o = {}) { const s = sg(o.sg || 16); return this.put(cached(`dm${o.a || .5}${s}`, () => new T.SphereGeometry(1, s, max(3, s >> 1), 0, TAU, 0, PI * (o.a || .5))), mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, r * (o.sx || 1), r * (o.sy || 1), r * (o.sz || 1)), c, o) }
  cap(c, r, l, x = 0, y = 0, z = 0, o = {}) { return this.put(cached(`cp${r},${l},${QF}`, () => new T.CapsuleGeometry(r, l, QF < 1 ? 2 : 3, QF < 1 ? 6 : 9)), mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, o.sy || 1, o.sz || 1), c, o) }
  torus(c, R, r, x = 0, y = 0, z = 0, o = {}) { const s = sg(o.sg || 16), q = QF < 1 ? 4 : o.rs || 6; return this.put(cached(`to${R},${r},${o.arc || TAU},${s},${q}`, () => new T.TorusGeometry(R, r, q, s, o.arc || TAU)), mat4(x, y, z, o.rx || 0, o.ry || 0, o.rz || 0, o.sx || 1, o.sy || 1, o.sz || 1), c, o) }
  cone(c, r, h, x, y, z, o = {}) { return this.cyl(c, 0, r, h, x, y, z, o) }
  lathe(c, k, pts, x, y, z, o = {}) { const s = sg(o.sg || 24); return this.put(cached('la' + k + s, () => new T.LatheGeometry(pts.map(p => new T.Vector2(p[0], p[1])), s)), mat4(x, y, z, 0, 0, 0, o.sc || 1), c, o) }
  taper(c, w, h, d, tx, tz, x, y, z, o = {}) { const g = cached(`tp${tx},${tz},${o.ox || 0}`, () => { const q = new T.BoxGeometry(1, 1, 1).toNonIndexed(), p = q.attributes.position; for (let i = 0; i < p.count; i++) if (p.getY(i) > 0) { p.setX(i, p.getX(i) * tx + (o.ox || 0)); p.setZ(i, p.getZ(i) * tz) } q.computeVertexNormals(); return q }); return this.put(g, mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, w, h, d), c, o) }
  // کارت تصویر (رو به z+)، y کف کارت است؛ up=0 یعنی خوابیده روی زمین
  card(rect, w, h, x, y, z, o = {}) { const [l, ...r] = rect, lay = o.flat ? mat4(x, y, z, -PI / 2, o.ry || 0, 0, w, h, 1) : mat4(x, y + h / 2, z, o.rx || 0, o.ry || 0, o.rz || 0, w, h, 1); return this.put(unitPl(), lay, o.c || '#ffffff', { l, rect: r, glow: o.glow, ao: o.ao }) }
  arch(c, W, H, w, sp, ap, z, o = {}) { return this.put(wallArch(W, H, w, sp, ap, o.y0 || 0), mat4(o.x || 0, o.y || 0, z), c, o) }
  ring(c, w, sp, ap, t, d, z, o = {}) { return this.put(archRing(w, sp, ap, t, d), mat4(o.x || 0, o.y || 0, z), c, o) }
  vault(c, w, sp, ap, d, z, o = {}) { return this.put(archIn(w, sp, ap, d), mat4(o.x || 0, o.y || 0, z), c, { ...o, k: o.l ? [o.s || .8, o.s || .8] : 0 }) }
  fill(c, w, sp, ap, z, o = {}) { return this.put(archFill(w, sp, ap, o.y0 || 0), mat4(o.x || 0, o.y || 0, z), c, o) }
  merge(o, m) { const W = this.M.clone().multiply(m), b = this.p.length / 3, flip = W.determinant() < 0; _w.getNormalMatrix(W); for (let i = 0; i < o.p.length; i += 3) { _v.set(o.p[i], o.p[i + 1], o.p[i + 2]).applyMatrix4(W); _n.set(o.n[i], o.n[i + 1], o.n[i + 2]).applyMatrix3(_w).normalize(); this.p.push(_v.x, _v.y, _v.z); this.n.push(_n.x, _n.y, _n.z); this.c.push(o.c[i], o.c[i + 1], o.c[i + 2]) } for (const v of o.t) this.t.push(v); for (let i = 0; i < o.i.length; i += 3) { const [x, y, z] = [o.i[i] + b, o.i[i + 1] + b, o.i[i + 2] + b]; flip ? this.i.push(x, z, y) : this.i.push(x, y, z) } return this }
  geometry() { const g = new T.BufferGeometry; g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(this.c, 3)); g.setAttribute('aT', new T.Float32BufferAttribute(this.t, 4)); g.setIndex(this.p.length / 3 > 65535 ? new T.Uint32BufferAttribute(this.i, 1) : new T.Uint16BufferAttribute(this.i, 1)); g.computeBoundingSphere(); return g }
  // نقشه بریده می‌شود تا فقط تکه‌های جلوی دوربین کشیده شوند
  tiles(size, f) { const Q = {}, P = this.p; for (let i = 0; i < this.i.length; i += 3) { const a = this.i[i] * 3, b = this.i[i + 1] * 3, c = this.i[i + 2] * 3, k = floor((P[a] + P[b] + P[c]) / 3 / size) + '|' + floor((P[a + 2] + P[b + 2] + P[c + 2]) / 3 / size); (Q[k] ||= []).push(this.i[i], this.i[i + 1], this.i[i + 2]) } for (const k in Q) { const g = new Geo, m = new Map; for (const v of Q[k]) { let n = m.get(v); if (n === undefined) { n = g.p.length / 3; m.set(v, n); for (let j = 0; j < 3; j++) { g.p.push(P[v * 3 + j]); g.n.push(this.n[v * 3 + j]); g.c.push(this.c[v * 3 + j]) } for (let j = 0; j < 4; j++) g.t.push(this.t[v * 4 + j]) } g.i.push(n) } f(g) } }
  mesh(mat) { return new T.Mesh(this.geometry(), mat) }
}
// متریال شهر: رنگ رأس × بافت آرایه‌ای + درخشش (پنجره‌ها، چراغ‌ها، داخل مغازه‌ها)
const near = { value: 0 }; // هر چیزی که خیلی به دوربین نزدیک است کم‌رنگ شود (۰ خاموش)
const DOTS = 'ivec2 q = ivec2(gl_FragCoord.xy) & 3; float b = float(((q.x ^ q.y) & 1) * 8 + (q.y & 1) * 4 + (((q.x ^ q.y) >> 1) & 1) * 2 + (q.y >> 1)) / 16.;';
function material(tex) { const m = new T.MeshLambertMaterial({ vertexColors: true }); m.onBeforeCompile = s => { s.uniforms.uTex = { value: tex }; s.uniforms.uNear = near;
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aT; varying vec4 vT;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvT = aT;');
  s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2DArray uTex; uniform float uNear; varying vec4 vT;').replace('#include <map_fragment>', 'float d = length(vViewPosition); bool far = vT.w > 1.5 || (vT.w < -.5 && vT.w > -1.5); if (far || d < 3.9 * uNear) { ' + DOTS + ' if ((far ? smoothstep(5.5, 10.5, d) : mix(1.1, smoothstep(2.3, 3.9, d), uNear)) <= b + .02) discard; }\nif (vT.z > .5) diffuseColor.rgb *= texture(uTex, vec3(vT.xy, floor(vT.z + .5))).rgb;').replace('#include <opaque_fragment>', 'outgoingLight = mix(outgoingLight, diffuseColor.rgb * 1.12, clamp(vT.w, 0., 1.));\n#include <opaque_fragment>') }; return m }
return { quality, Geo, near, DOTS, material, mat4, cached, archPts, C, clamp, lerp, smooth, TAU, roundBox };
})();
