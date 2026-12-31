/* =====================================================================
   حرف‌ها: مسیرِ نوشتنِ ۵۲ شکل، بافتنِ کاموایی از روی همان مسیر، و حرفی که چشم و دست و پا دارد
   یک مسیر برای سه کار است: مدلِ سه‌بعدی، تمرینِ نوشتن (ترتیب و جهتِ خط‌ها) و نقشِ کارت‌ها
   خطِ کرسی y=۰ و بلندیِ حرفِ بزرگ ۱ است. | خطِ بعدی، ; ادامه‌ی همان خط
   L خطِ شکسته: x y x y …     A کمان: cx cy rx ry از تا (درجه، خلافِ ساعت مثبت)     C خمِ نرم از چند نقطه     D نقطه
   ===================================================================== */
const GLYPH = {
  A: 'L .46 1 .06 0|L .46 1 .86 0|L .19 .33 .73 .33', B: 'L .1 1 .1 0|L .1 1 .4 1;A .4 .77 .25 .23 90 -90;L .4 .54 .1 .54|L .1 .54 .42 .54;A .42 .27 .3 .27 90 -90;L .42 0 .1 0', C: 'A .5 .5 .43 .5 46 314', D: 'L .1 1 .1 0|L .1 1 .34 1;A .34 .5 .5 .5 90 -90;L .34 0 .1 0',
  E: 'L .12 1 .12 0|L .12 1 .74 1|L .12 .52 .64 .52|L .12 0 .74 0', F: 'L .12 1 .12 0|L .12 1 .74 1|L .12 .52 .62 .52', G: 'A .5 .5 .43 .5 46 350;L .923 .413 .923 .46 .56 .46', H: 'L .1 1 .1 0|L .8 1 .8 0|L .1 .52 .8 .52',
  I: 'L .38 1 .38 0|L .1 1 .66 1|L .1 0 .66 0', J: 'L .6 1 .6 .31;A .34 .31 .26 .31 0 -168|L .34 1 .86 1', K: 'L .1 1 .1 0|L .74 1 .15 .5 .78 0', L: 'L .12 1 .12 0 .72 0', M: 'L .1 1 .1 0|L .1 1 .52 .3 .94 1 .94 0', N: 'L .1 1 .1 0|L .1 1 .8 0 .8 1',
  O: 'A .5 .5 .43 .5 90 450', P: 'L .1 1 .1 0|L .1 1 .4 1;A .4 .73 .3 .27 90 -90;L .4 .46 .1 .46', Q: 'A .5 .5 .43 .5 90 450|L .6 .28 .96 -.08', R: 'L .1 1 .1 0|L .1 1 .4 1;A .4 .74 .29 .26 90 -90;L .4 .48 .1 .48|L .38 .48 .78 0', S: 'C .8 .82 .66 .96 .46 1 .25 .94 .15 .76 .25 .59 .47 .5 .7 .41 .81 .23 .69 .06 .44 0 .22 .05 .1 .2',
  T: 'L .44 1 .44 0|L .05 1 .83 1', U: 'L .1 1 .1 .36;A .46 .36 .36 .36 180 360;L .82 .36 .82 1', V: 'L .05 1 .45 0 .85 1', W: 'L .03 1 .3 0 .57 .74 .84 0 1.11 1', X: 'L .08 1 .8 0|L .8 1 .08 0', Y: 'L .05 1 .44 .5|L .83 1 .44 .5 .44 0', Z: 'L .1 1 .78 1 .08 0 .8 0',
  a: 'A .38 .31 .3 .31 38 398|L .68 .62 .68 0', b: 'L .1 1 .1 0|A .4 .31 .3 .31 180 -180', c: 'A .39 .31 .3 .31 46 314', d: 'A .38 .31 .3 .31 38 398|L .68 1 .68 0', e: 'L .1 .32 .68 .32;A .38 .31 .3 .31 2 314', f: 'A .52 .78 .22 .22 30 180;L .3 .78 .3 0|L .06 .58 .56 .58',
  g: 'A .38 .31 .3 .31 38 398|L .68 .62 .68 -.12;A .4 -.12 .28 .26 0 -158', h: 'L .1 1 .1 0|L .1 .3 .1 .34;A .38 .34 .28 .28 180 0;L .66 .34 .66 0', i: 'L .14 .62 .14 0|D .14 .92', j: 'L .42 .62 .42 -.12;A .19 -.12 .23 .25 0 -150|D .42 .92', k: 'L .1 1 .1 0|L .58 .62 .15 .3 .6 0', l: 'L .14 1 .14 0',
  m: 'L .1 .62 .1 0|A .31 .39 .21 .23 180 0;L .52 .39 .52 0|A .73 .39 .21 .23 180 0;L .94 .39 .94 0', n: 'L .1 .62 .1 0|A .38 .34 .28 .28 180 0;L .66 .34 .66 0', o: 'A .39 .31 .3 .31 90 450', p: 'L .1 .62 .1 -.4|A .4 .31 .3 .31 180 -180', q: 'A .38 .31 .3 .31 38 398|L .68 .62 .68 -.4 .86 -.24',
  r: 'L .1 .62 .1 0|A .38 .34 .28 .28 180 42', s: 'C .55 .5 .44 .6 .3 .62 .15 .57 .11 .45 .2 .36 .35 .3 .5 .23 .53 .12 .44 .02 .28 0 .13 .04 .05 .14', t: 'L .3 .94 .3 0|L .06 .62 .56 .62', u: 'L .1 .62 .1 .28;A .38 .28 .28 .28 180 360|L .66 .62 .66 0', v: 'L .06 .62 .35 0 .64 .62', w: 'L .05 .62 .25 0 .46 .5 .67 0 .87 .62',
  x: 'L .08 .62 .6 0|L .6 .62 .08 0', y: 'L .08 .62 .36 .04|L .64 .62 .2 -.38', z: 'L .08 .62 .58 .62 .06 0 .62 0',
};
/* جای صورت [x، y، فاصله‌ی چشم‌ها از وسط]: جایی که خودِ حرف زیرِ چشم‌ها باشد */
const RU = { A: [.46, .56, .13], B: [.33, .78, .12], C: [.2, .62, .12], D: [.22, .66, .12], E: [.24, .8, .12], F: [.24, .8, .12], G: [.2, .64, .12], H: [.45, .55, .13], I: [.38, .62, .12], J: [.6, .72, .12], K: [.2, .72, .12], L: [.14, .68, .12], M: [.52, .56, .13], N: [.42, .56, .13], O: [.5, .8, .13], P: [.34, .78, .12], Q: [.5, .8, .13], R: [.34, .78, .12], S: [.42, .84, .12], T: [.44, .78, .12], U: [.46, .2, .13], V: [.45, .3, .12], W: [.57, .56, .13], X: [.44, .56, .12], Y: [.44, .56, .12], Z: [.44, .54, .12],
  a: [.36, .4, .11], b: [.4, .4, .11], c: [.2, .42, .1], d: [.36, .4, .11], e: [.36, .46, .11], f: [.32, .74, .1], g: [.36, .4, .11], h: [.34, .5, .11], i: [.14, .4, .1], j: [.42, .4, .1], k: [.16, .5, .1], l: [.14, .66, .1], m: [.52, .44, .11], n: [.36, .46, .11], o: [.39, .42, .11], p: [.4, .4, .11], q: [.36, .4, .11], r: [.18, .48, .1], s: [.3, .48, .1], t: [.3, .54, .1], u: [.38, .2, .11], v: [.35, .22, .1], w: [.46, .36, .11], x: [.34, .38, .1], y: [.36, .34, .1], z: [.33, .4, .1] };
const BIG = [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'], SMALL = BIG.map(c => c.toLowerCase()), isBig = c => c < 'a';
/* رنگِ کاموای هر حرف: [اصلی، سایه‌دار]؛ هفت رنگ که پشتِ سرِ هم تکراری نشوند */
const KAMVA = [['#f2566c', '#b52f4c'], ['#ffb52e', '#cf7c0c'], ['#33b0a0', '#17786e'], ['#4f86ea', '#2b56b4'], ['#ff86ab', '#d04d7d'], ['#7fc24a', '#4a8a26'], ['#9a70de', '#6440a8']], rangOf = c => KAMVA[BIG.indexOf(c.toUpperCase()) % 7];
/* مسیر → تکه‌ها: هر خط فهرستی از تکه‌های نرم؛ سرِ گوشه‌ها تکه عوض می‌شود تا تیز بماند */
const _gl = {};
function glyph(c) {
  if (_gl[c]) return _gl[c]; let x0 = 9, x1 = -9; const S = GLYPH[c].split('|').map(st => {
    const parts = []; let dot = false; for (const sg of st.split(';')) {
      const [k, ...n] = sg.trim().split(/ +/), v = n.map(Number); if (k === 'D') { dot = true; parts.push([[v[0], v[1]], [v[0] + .002, v[1]]]); }
      else if (k === 'L') for (let i = 0; i + 3 < v.length; i += 2) { const a = [v[i], v[i + 1]], b = [v[i + 2], v[i + 3]], m = max(2, round(hypot(b[0] - a[0], b[1] - a[1]) / .04)); parts.push(Array.from({ length: m + 1 }, (_, j) => [lerp(a[0], b[0], j / m), lerp(a[1], b[1], j / m)])); }
      else if (k === 'A') { const [cx, cy, rx, ry, a, b] = v, m = max(6, round(abs(b - a) / 9)); parts.push(Array.from({ length: m + 1 }, (_, j) => { const t = lerp(a, b, j / m) * PI / 180; return [cx + cos(t) * rx, cy + sin(t) * ry]; })); }
      else { const q = new T3.CatmullRomCurve3(Array.from({ length: v.length / 2 }, (_, i) => new T3.Vector3(v[i * 2], v[i * 2 + 1], 0)), false, 'centripetal'); parts.push(q.getSpacedPoints(44).map(p => [p.x, p.y])); }
    } /* همه‌ی نقطه‌ها پشتِ هم با طولِ طی‌شده */
    const P = [], D = []; let d = 0; for (const p of parts) for (const q of p) { const l = P[P.length - 1]; if (l) { const e = hypot(q[0] - l[0], q[1] - l[1]); if (e < 1e-4) continue; d += e; } P.push(q); D.push(d); x0 = min(x0, q[0]); x1 = max(x1, q[0]); } return { parts, P, D, len: d, dot };
  }); return _gl[c] = { c, S, x0, x1, w: x1 - x0, mid: (x0 + x1) / 2, top: isBig(c) || 'bdfhklt'.includes(c) ? 1 : 'ij'.includes(c) ? .95 : .62, low: 'gjpqy'.includes(c) ? -.4 : 0 };
}
/* نقطه‌ی روی خط در فاصله‌ی d از اولش، با جهتِ حرکت */
function onLine(s, d) { const { P, D } = s; if (P.length < 2) return { x: P[0][0], y: P[0][1], a: 0 }; d = clamp(d, 0, s.len); let i = 1; while (i < D.length - 1 && D[i] < d) i++; const k = clamp((d - D[i - 1]) / (D[i] - D[i - 1] || 1), 0, 1), a = P[i - 1], b = P[i]; return { x: lerp(a[0], b[0], k), y: lerp(a[1], b[1], k), a: atan2(b[1] - a[1], b[0] - a[0]) }; }
/* نقشِ تختِ حرف برای کارت‌ها و دکمه‌ها */
const svgPath = c => glyph(c).S.map(s => 'M' + s.P.map(p => `${(p[0] * 100).toFixed(1)} ${(100 - p[1] * 100).toFixed(1)}`).join('L')).join('');
const harfSvg = (c, col = rangOf(c), w = 21) => { const g = glyph(c), d = svgPath(c), x = g.x0 * 100 - 16, W = g.w * 100 + 32; return `<svg class="hrf" viewBox="${x.toFixed(0)} -16 ${W.toFixed(0)} ${(132 - g.low * 100).toFixed(0)}" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${d}" stroke="${col[1]}" stroke-width="${w}" transform="translate(0 4)"/><path d="${d}" stroke="${col[0]}" stroke-width="${w}"/><path d="${d}" stroke="#ffffff8c" stroke-width="2.600" stroke-dasharray="7 7"/></g></svg>`; };

/* ---------- جنسِ بافتنی ----------
   aS جای هر نقطه روی بافت است: x دورِ لوله (ستون‌ها) و y در طول (ردیف‌ها). هر خانه یک «هفت» دارد، مثلِ بافتنیِ ساده */
function woolMat(o = {}) {
  const m = lam({ vertexColors: true, side: o.side || T3.FrontSide }, { st: 'cloth', key: 'wool' }), old = m.onBeforeCompile;
  m.onBeforeCompile = (s, r) => {
    old.call(m, s, r); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aS; varying vec2 vS;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvS = aS;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vS; float woolH;')
      .replace('#include <color_fragment>', `#include <color_fragment>
      { float ax = abs( fract( vS.x ) - .5 ) * 2., yy = fract( vS.y - ax * .62 ) - .5, d = length( vec2( ( ax - .5 ) * 1.02, yy * 1.18 ) ), fw = max( fwidth( vS.x ), fwidth( vS.y ) ), lod = clamp( 1.7 - fw * 2.4, 0., 1. );
        woolH = mix( .62, smoothstep( .6, .1, d ), lod ); float fib = .5 + .5 * sin( ( yy * 5. + ax * 3.2 ) * 6.2831 ); diffuseColor.rgb *= mix( .5, 1.13, woolH ) * ( 1. - .1 * fib * lod ); }`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec3 sx = dFdx( vViewPosition ), sy = dFdy( vViewPosition ), R1 = cross( sy, normal ), R2 = cross( normal, sx ); float dt = dot( sx, R1 ); vec3 gr = sign( dt ) * ( dFdx( woolH ) * R1 + dFdy( woolH ) * R2 ); normal = normalize( abs( dt ) * normal + ${(o.bump || .022).toFixed(4)} * gr ); }`)
      .replace('#include <envmap_fragment>', `{ float nv = saturate( dot( normalize( vViewPosition ), normal ) ); outgoingLight += diffuseColor.rgb * pow( 1. - nv, 2.2 ) * .5; }\n#include <envmap_fragment>`);
  }; return m;
}
/* سازنده‌ی هندسه‌ای که بافت هم دارد. st: اندازه‌ی هر دانه */
class Wool extends Geo {
  constructor(st = .062) { super('cloth'); this.s = []; this.cell = st; }
  put(g, m, col, o = {}) {
    const n0 = this.p.length / 3; super.put(g, m, col, o); const n = this.p.length / 3 - n0, U = g.attributes.uv, k = o.wl || [1, 1]; for (let i = 0; i < n; i++) this.s.push(U ? U.getX(i) * k[0] : 0, U ? U.getY(i) * k[1] + (k[2] || 0) : 0); return this;
  }
  /* دورِ لوله و طولش به دانه؛ دورش عددِ درست است تا سرِ هم بیاید */
  dor(r) { return max(4, round(TAU * r / this.cell / 1.12)); }
  tap(c, r, x, y, z, o = {}) { return this.ball(c, r, x, y, z, { s: o.s || 20, ...o, wl: [this.dor(r * (o.sx || 1)), max(3, round(PI * r * (o.sy || 1) / this.cell))] }); }
  rope(c, pts, r, o = {}) { const V = pts.map(p => new T3.Vector3(p[0], p[1], p[2] || 0)), cv = V.length > 2 ? new T3.CatmullRomCurve3(V, !!o.closed, 'centripetal') : new T3.LineCurve3(V[0], V[1]), l = cv.getLength(), g = new T3.TubeGeometry(cv, max(1, o.n || round(l / .05)), r, o.s || 14, !!o.closed), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getY(i), uv.getX(i)); return this.put(g, mat4(), c, { ...o, wl: [this.dor(r), l / this.cell, o.at || 0] }); }
  geometry() { const g = super.geometry(); g.setAttribute('aS', new T3.Float32BufferAttribute(this.s, 2)); return g; }
  mesh(mat = WOOL, cast = true, recv = true) { return super.mesh(mat, cast, recv); }
}
const WOOL = woolMat(), WR = .118; // کلفتیِ نخِ حرف‌ها
/* بدنه‌ی یک حرف */
function baft(w, c, col, r = WR) { for (const s of glyph(c).S) { let at = 0; for (const p of s.parts) { if (s.dot) { w.tap(col, r * 1.22, p[0][0], p[0][1], 0); continue; } w.rope(col, p, r, { at }); for (let i = 1; i < p.length; i++) at += hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]) / w.cell; } if (!s.dot) { const J = [s.parts[0][0], ...s.parts.map(p => p[p.length - 1])]; for (const [x, y] of J) w.tap(col, r * .995, x, y, 0, { s: 16 }); } } return w; }

/* ---------- حرفِ زنده ----------
   دست و پا جایی وصل می‌شوند که خودِ حرف آن‌جاست؛ برای همین از روی مسیر پیدا می‌شوند */
const _bd = {};
function badan(c) { // جای دست‌ها، پاها، بلندیِ پا
  if (_bd[c]) return _bd[c]; const g = glyph(c), P = g.S.flatMap(s => s.P), big = isBig(c), ay = big ? .44 : .3, at = (y, d) => P.filter(p => abs(p[1] - y) < d); let R = at(ay, .07); for (let d = .1; R.length < 2; d += .05) R = at(ay, d); const L = R.reduce((a, p) => p[0] < a[0] ? p : a), Q = R.reduce((a, p) => p[0] > a[0] ? p : a);
  const base = P.filter(p => p[1] < .1 && p[1] > -.12), xs = base.map(p => p[0]); let a = min(...xs), b = max(...xs); if (b - a < .24) { const m = (a + b) / 2; a = m - .1; b = m + .1; } else if (b - a > .56) { const m = (a + b) / 2; a = max(a + .02, m - .3); b = min(b - .02, m + .3); } const ll = max(big ? .2 : .17, -g.low + .1);
  return _bd[c] = { g, big, aL: [L[0] - WR * .7, L[1]], aR: [Q[0] + WR * .7, Q[1]], lx: [a, b], ll, up: ll + (g.low < 0 ? 0 : WR * .6), h: ll + g.top + WR * 2 };
}
/* ژست‌ها: a دست‌ها [چپ، راست] (۰ آویزان، ۱.۵۷ باز، ۳ بالا)، l پاها، y پرش، z کج شدن، q کشیدگی، m دهن، e پلک، f جلو و عقب */
const JEST = {
  idle: t => ({ a: [.35 + .08 * sin(t * 2.2), .35 + .08 * sin(t * 2.2 + 1)], q: 1 + .02 * sin(t * 2.6), z: .035 * sin(t * 1.3) }),
  hi: t => ({ a: [.4, 2.5 + .4 * sin(t * 10)], z: .07 * sin(t * 5), y: .03 * abs(sin(t * 5)), m: 1 }),
  yay: t => ({ a: [2.7 + .25 * sin(t * 14), 2.7 + .25 * sin(t * 14 + 1)], y: .22 * abs(sin(t * 7)), l: [.5 * sin(t * 14), -.5 * sin(t * 14)], z: .08 * sin(t * 7), m: 1, q: 1 + .05 * sin(t * 14) }),
  dance: t => ({ a: [1.6 + 1.1 * sin(t * 6), 1.6 - 1.1 * sin(t * 6)], y: .07 * abs(sin(t * 6)), l: [.5 * max(0, sin(t * 6)), .5 * max(0, -sin(t * 6))], z: .16 * sin(t * 6), m: .8 }),
  dast: t => ({ a: [1.45, 1.45], y: .08 * abs(sin(t * 5)), l: [.5 * sin(t * 10), -.5 * sin(t * 10)], z: .05 * sin(t * 5), m: .85 }),
  walk: t => ({ a: [.5 + .5 * sin(t * 11), .5 - .5 * sin(t * 11)], l: [.9 * sin(t * 11), -.9 * sin(t * 11)], y: .05 * abs(sin(t * 11)), z: .06 * sin(t * 11), m: .5 }),
  fly: t => ({ a: [2.9, 2.9], l: [.6 + .3 * sin(t * 20), .6 - .3 * sin(t * 20)], z: 0, m: 1, e: 1.15 }),
  shy: t => ({ a: [.3, .3], z: .1 * sin(t * 1.6), e: .75 + .25 * sin(t * 2), m: 0 }),
  sleep: t => ({ a: [.2, .2], z: .12, q: 1 + .03 * sin(t * 1.7), e: .04, m: .2 + .2 * sin(t * 1.7) }),
  sad: t => ({ a: [.12, .12], z: .05 * sin(t * 1.5), q: .96, e: .7, ab: 1 }),
  sing: t => ({ a: [1.2 + .3 * sin(t * 4), 1.2 + .3 * sin(t * 4 + PI)], z: .07 * sin(t * 4), y: .04 * abs(sin(t * 4)), m: .7 + .3 * sin(t * 9) }),
};
class Harf {
  constructor(c, o = {}) {
    const B = this.B = badan(c), col = o.col || rangOf(c), big = B.big, g = this.g = new T3.Group(), r = this.r = new T3.Group(), up = this.up = new T3.Group(); Object.assign(this, { c, big, col, mode: 'idle', t: Math.random() * 5, bl: 2, until: 0, talk: 0, joy: 0 }); g.add(r); r.add(up); r.rotation.order = 'YXZ'; const mid = B.g.mid;
    const P = cached('harf' + c, () => { const w = new Wool(); baft(w, c, rangOf(c)[0]); return { b: w.mesh(), dispose() {} }; }), b = this.body = P.b.clone(); up.add(b); up.position.set(-mid, B.up, 0);
    const K = big ? 1 : .82, limb = cached('dast' + col[1] + K, () => { const w = new Wool(.05); w.rope(col[1], [[0, 0, 0], [0, -.17 * K, 0]], .045, { s: 10 }); w.tap(col[1], .078 * K, 0, -.23 * K, 0, { s: 14 }); return { m: w.mesh(), dispose() {} }; }).m, leg = cached('pa' + col[1] + K + B.ll.toFixed(2), () => { const w = new Wool(.05), l = B.ll; w.rope(col[1], [[0, .06, 0], [0, -l + .06, 0]], .05, { s: 10 }); w.tap(col[1], .095 * K, 0, -l + .055, .05, { sy: .62, sz: 1.35, s: 14 }); return { m: w.mesh(), dispose() {} }; }).m;
    this.a = [[B.aL, 1], [B.aR, -1]].map(([[x, y], s]) => { const h = limb.clone(); h.position.set(x, y, 0); h.s = s; up.add(h); return h; }); this.l = B.lx.map(x => { const h = leg.clone(); h.position.set(x, .02 - (B.up - B.ll), 0); up.add(h); return h; });
    const [x, y, e] = RU[c], k = big ? 1 : .84, F = cached('ruy' + k + e, () => { const q = new Geo('wet'); for (const s of [-1, 1]) { q.ball('#ffffff', .098 * k, s * e, 0, 0, { sz: .55, s: 20 }); q.ball('#2a1a2e', .056 * k, s * e * .88, -.006, .044 * k, { sz: .45, s: 14 }); q.ball('#ffffff', .02 * k, s * e * .88 - .02 * k, .022 * k, .066 * k, { sz: .5, s: 8 }); } const sh = new Geo('hair'); for (const s of [-1, 1]) sh.torus('#2a1a2e', .062 * k, .014, s * e, 0, .03, { arc: PI, rz: PI, s: 14 }); const sm = new Geo('wet'); sm.torus('#2a1a2e', .062 * k, .0145, 0, 0, 0, { arc: PI, rz: PI, s: 16 }); const op = new Geo('wet'); laugh(op, 0, 0, .078 * k); const ch = new Geo('cloth'); for (const s of [-1, 1]) ch.ball('#ff9db0', .046 * k, s * (e + .075 * k), -.115 * k, -.012, { sz: .35, s: 12 }); const M9 = q => q.mesh(M.vert, false, false); return { eye: M9(q), shut: M9(sh), smile: M9(sm), open: M9(op), cheek: M9(ch), dispose() {} }; });
    const f = this.f = {}; const z = WR * .93; for (const [n, dy, dz] of [['eye', 0, 0], ['shut', 0, 0], ['smile', -.12 * k, .035], ['open', -.15 * k, .022], ['cheek', 0, .012]]) { const m = f[n] = F[n].clone(); m.position.set(x, y + dy, z + dz); up.add(m); } this.c0 = { a: [.35, .35], l: [0, 0], y: 0, z: 0, q: 1, m: 0, e: 1 }; this.parts = [b, ...this.a, ...this.l]; this.h = B.h; this.w = B.g.w + WR * 2; this.step(0);
  }
  go(m, d = 0) { if (this.mode !== m) this.t = Math.random() * .3; this.mode = m; this.until = d; return this; }
  step(dt) {
    this.t += dt; if (this.until > 0 && (this.until -= dt) <= 0) { this.until = 0; this.mode = this.rest || 'idle'; } const p = JEST[this.mode](this.t), c = this.c0, f = dt ? 1 - exp(-15 * dt) : 1, q = dt ? 1 - exp(-28 * dt) : 1, to = (o, k, v, w = f) => { o[k] += (v - o[k]) * w; }; to(c.a, 0, p.a[0]); to(c.a, 1, p.a[1]); const l = p.l || [0, 0]; to(c.l, 0, l[0], q); to(c.l, 1, l[1], q); to(c, 'y', p.y || 0, q); to(c, 'z', p.z || 0); to(c, 'q', p.q || 1, q); const e = p.e === undefined ? 1 : p.e; to(c, 'e', e, q); to(c, 'm', max(p.m || 0, this.talk > .04 ? .3 + this.talk * .9 : 0), q);
    this.a[0].rotation.z = -c.a[0]; this.a[1].rotation.z = c.a[1]; this.l[0].rotation.x = c.l[0]; this.l[1].rotation.x = c.l[1]; this.r.position.y = c.y + (this.hop || 0); this.r.rotation.z = c.z; this.r.rotation.y = this.ry || 0; this.r.scale.set(1 / sqrt(c.q), c.q, 1 / sqrt(c.q)); if ((this.bl -= dt) < -.12) this.bl = 1.4 + Math.random() * 3.6; const F = this.f, sh = c.e < .14; F.eye.visible = !sh; F.shut.visible = sh; F.eye.scale.set(1, this.bl < 0 ? .1 : c.e, 1); const op = c.m > .14; F.open.visible = op; F.smile.visible = !op; F.open.scale.set(.75 + .35 * c.m, max(.25, c.m) * 1.1, 1); F.smile.rotation.z = p.ab ? PI : 0;
  }
}
