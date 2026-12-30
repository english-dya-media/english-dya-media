/* =====================================================================
   اهل خونه: مامان (که از امروز صبح انگلیسی شده)، بابا با زیرپیرهن و پیژامه و روزنامه، گربه
   قرارداد مفصل‌ها: رو به z+، بازوی منفی یعنی جلو، زانوی مثبت یعنی خم
   ===================================================================== */
const JOINTS = ['torso', 'head', 'aL', 'fL', 'aR', 'fR', 'lL', 'sL', 'lR', 'sR'];
const RED = { value: 0 }; // سرخی صورت مامان: ۰ تا ۱
const SKIN_MOM = '#ffd9bb';
const momMat = (() => { const m = new T3.MeshLambertMaterial({ vertexColors: true }), k = C(SKIN_MOM); m.onBeforeCompile = s => { s.uniforms.uRed = RED; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uRed;').replace('#include <color_fragment>', `#include <color_fragment>\n diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.93,.07,.035), uRed * (1. - smoothstep(.05,.16,distance(vColor, vec3(${k.r.toFixed(4)},${k.g.toFixed(4)},${k.b.toFixed(4)})))));`); }; return look(m, { key: 'mom' }); })();

class Actor {
  constructor(D, mat = M.vert) {
    const J = this.J = {}, P = { torso: 'hips', head: 'torso', aL: 'torso', aR: 'torso', fL: 'aL', fR: 'aR', lL: 'hips', lR: 'hips', sL: 'lL', sR: 'lR', eyes: 'head', brow: 'head', mouth: 'head' };
    const at = { torso: [0, 0, 0], head: [0, D.neckY, 0], aL: [D.shX, D.shY, 0], aR: [-D.shX, D.shY, 0], fL: [0, -D.armL, 0], fR: [0, -D.armL, 0], lL: [D.legX, 0, 0], lR: [-D.legX, 0, 0], sL: [0, -D.legL, 0], sR: [0, -D.legL, 0], eyes: D.eyesAt, brow: D.browAt, mouth: D.mouthAt };
    const F = { torso: D.torso, head: D.head, aL: (b, d) => D.arm(b, d, 1), aR: (b, d) => D.arm(b, d, -1), fL: (b, d) => D.fore(b, d, 1), fR: (b, d) => D.fore(b, d, -1), lL: (b, d) => D.leg(b, d, 1), lR: (b, d) => D.leg(b, d, -1), sL: (b, d) => D.shin(b, d, 1), sR: (b, d) => D.shin(b, d, -1), eyes: D.eyes, brow: D.brow, mouth: D.mouth };
    this.g = new T3.Group(); this.g.rotation.order = 'YXZ'; J.hips = new T3.Group(); J.hips.position.y = D.hipY; this.g.add(J.hips); this.hipY = D.hipY;
    const ST = { torso: 'cloth', aL: 'cloth', aR: 'cloth', lL: 'cloth', lR: 'cloth', eyes: 'wet', mouth: 'wet', brow: 'hair' }; for (const k in P) { const t = toy(F[k], M.fat, ST[k]); t.position.set(...at[k]); J[P[k]].add(t); J[k] = t; if (mat !== M.vert) t.fill.material = mat; if (k === 'eyes' || k === 'brow' || k === 'mouth') { t.line.visible = false; t.fill.castShadow = false; } }
    this.g.scale.setScalar(D.scale || 1); this.browY = D.browAt[1]; this.t = Math.random() * 9; this.blink = 2; this.cur = { by: 0 }; for (const j of JOINTS) this.cur[j] = [0, 0, 0];
    this.face = { e: 1, b: 0, a: 0, m: 1, mx: 1 }; this.tf = { ...this.face }; this.tilt = [0, 0, 0];
  }
  pose(p, k, dt) {
    const f = dt > 0 ? 1 - exp(-k * dt) : 1, c = this.cur, J = this.J;
    for (const j of JOINTS) { const a = c[j], q = p[j]; for (let i = 0; i < 3; i++) a[i] += ((q ? q[i] || 0 : 0) - a[i]) * f; J[j].rotation.set(a[0], a[1], a[2]); }
    c.by += ((p.by || 0) - c.by) * f; J.hips.position.y = this.hipY + c.by;
    const q = this.face, T = this.tf, h = dt > 0 ? 1 - exp(-15 * dt) : 1; for (const i in q) q[i] += (T[i] - q[i]) * h;
    if ((this.blink -= dt) < -.11) this.blink = 1.6 + Math.random() * 3.4;
    J.eyes.scale.set(1, max(.07, q.e * (this.blink < 0 ? .1 : 1)), 1); J.brow.position.y = this.browY + q.b * .04; J.mouth.scale.set(q.mx, max(.14, q.m), 1);
    if (this.brows) for (const s of [0, 1]) this.brows[s].rotation.z = (s ? 1 : -1) * q.a;
  }
  look(e = 1, b = 0, a = 0, m = 1, mx = 1) { Object.assign(this.tf, { e, b, a, m, mx }); }
}

/* ---------- دمپایی: ستاره‌ی همه‌ی بازی‌ها ---------- */
/* کفِ دمپایی: دور پا [نیم‌عرض چپ و راست در طول]، با لبه‌ی گرد و نرمال‌های نرم تا خط دورش تمیز بماند */
const FOOT = (() => { const c = new T3.CatmullRomCurve3([[0, -.19], [.05, -.176], [.068, -.12], [.06, -.04], [.068, .03], [.09, .1], [.078, .165], [.035, .197], [-.012, .2], [-.055, .185], [-.084, .135], [-.084, .07], [-.064, .0], [-.058, -.06], [-.066, -.125], [-.048, -.177]].map(p => new T3.Vector3(p[0], p[1], 0)), true, 'centripetal'), n = 48, P = c.getSpacedPoints(n).slice(0, n); return P.map((p, i) => { const a = P[(i + n - 1) % n], b = P[(i + 1) % n], l = hypot(b.x - a.x, b.y - a.y); return [p.x, p.y, (b.y - a.y) / l, -(b.x - a.x) / l]; }); })();
function sole(b, c, k, h, y) {
  const g = cached('sole' + k + h, () => { const n = FOOT.length, r = min(h / 2, .016), R = [[0, h, 0, 1], ...[0, .5, 1].map(t => [1, h - r + r * cos(t * PI / 2), sin(t * PI / 2), cos(t * PI / 2)]), ...[0, .5, 1].map(t => [1, r - r * sin(t * PI / 2), cos(t * PI / 2), -sin(t * PI / 2)]), [0, 0, 0, -1]], p = [], q = [], ix = []; R.forEach(([on, yy, nr, ny]) => FOOT.forEach(([x, z, nx, nz]) => { const e = on ? -r + r * nr : 0, s = on ? 1 : .02; p.push(x * k * s + nx * e, yy, z * k * s + nz * e); q.push(nx * nr, ny, nz * nr); })); for (let j = 0; j < R.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + (i + 1) % n; ix.push(a, b, a + n, b, b + n, a + n); } const G = new T3.BufferGeometry(); G.setAttribute('position', new T3.Float32BufferAttribute(p, 3)); G.setAttribute('normal', new T3.Float32BufferAttribute(q, 3)); G.setIndex(ix); return G; });
  return b.put(g, mat4(0, y, 0), c);
}
/* رنگ‌های دمپایی: a تنه، in کف، st بند، ln خط، dt نقطه‌ها، dk آج، txt نوشته */
const SLIP = {
  blue: { a: '#2d6be0', in: '#4f8af5', st: '#ffffff', ln: '#ffffff', dt: '#1f4fae', dk: '#1b48a4', txt: '#e2334d' },
  pink: { a: '#ff7fb4', in: '#ffb3d2', st: '#ffffff', ln: '#fff0f7', dt: '#e25a96', dk: '#d9508c', txt: '#e25a96', fur: 1 },
  tiger: { a: '#f0a030', in: '#ffd08a', st: '#ffdca0', ln: '#5a2a10', dt: '#5a2a10', dk: '#8a4a14', txt: '#5a2a10', spots: 1 },
  gold: { a: '#ffcf33', in: '#ffe58a', st: '#ffc928', ln: '#ffcf33', dt: '#a86a00', dk: '#c98a1a', txt: '#a86a00', gem: 1 },
};
const slipperShape = (b, d, c = SLIP.blue) => {
  sole(b, c.a, 1, .05, 0); sole(d, c.ln, 1.05, .014, .016); sole(d, c.in, .82, .004, .049);
  b.torus(c.st, .078, .03, 0, .042, .075, { arc: PI, sz: 2.1, s: 24 }); for (let i = 0; i < 6; i++) d.ball(c.dt, .0085, -.02 + (i % 2) * .04, .054, -.14 + floor(i / 2) * .045, { sy: .4, s: 6 });
  if (c.fur) for (let i = 0; i < 46; i++) { const a = (i % 9) / 8 * PI, z = .028 + floor(i / 9) * .024; b.ball(i % 3 ? '#ffffff' : '#ffe3f0', .023 + (i * 7 % 5) * .002, cos(a) * .088, .046 + sin(a) * .088, z, { s: 8, m: 'cloth' }); }
  if (c.spots) for (let i = 0; i < 16; i++) { const a = .25 + (i * 2.4) % 2.6, z = .035 + (i % 4) * .027; d.ball(c.dt, .012 + (i % 3) * .003, cos(a) * .1, .042 + sin(a) * .1, z, { s: 7, sy: .8 }); }
  if (c.gem) { b.ball('#e2334d', .026, 0, .15, .078, { sy: .7, s: 12, m: 'wet' }); for (const x of [-.05, .05]) b.ball('#2f7fe0', .016, x, .132, .078, { s: 10, m: 'wet' }); }
};

/* ---------- مامان ---------- */
const ROL = '#ff6fae', HAIR = '#5a2a18';
function unionJack(u, v) { // رنگ پیش‌بند در نقطه‌ی (u, v)
  const x = (u - .5) * 2, y = (v - .5) * 2, ax = abs(x), ay = abs(y), dg = abs(ax - ay);
  if (ax < .13 || ay < .13) return '#e01f3d'; if (ax < .25 || ay < .25) return '#fffaf2'; if (dg < .075) return '#e01f3d'; if (dg < .2) return '#fffaf2'; return '#22409c';
}
const mom = new Actor({
  scale: 1.5, hipY: .6, neckY: .5, shX: .205, shY: .4, armL: .18, legX: .088, legL: .29, eyesAt: [0, .185, .2], browAt: [0, .28, .222], mouthAt: [0, .068, .232],
  torso: (b, d) => {
    const R = '#e2334d', len = .5, sk = y => lerp(.37, .188, clamp((y + .37) / .5, 0, 1));
    b.ball(R, .222, 0, .21, 0, { sy: 1.14, sz: .82, s: 24 }); b.cyl(R, .188, .37, len, 0, .13 - len, 0, { s: 30 }); b.torus('#fffaf2', .366, .018, 0, -.36, 0, { rx: PI / 2, s: 30 });
    for (let i = 0; i < 34; i++) { const a = i * 2.4, y = -.31 + (i % 6) * .085; if (cos(a) > .5 && y < .16) continue; d.ball('#ffffff', .023, sin(a) * sk(y) * .985, y, cos(a) * sk(y) * .985, { sz: .6, s: 8, ry: a }); }
    for (const [x, y] of [[-.13, .27], [.13, .27], [-.17, .16], [.17, .16]]) d.ball('#ffffff', .021, x, y, .15, { s: 8 });
    // پیش‌بند با پرچم انگلیس
    d.sheet(40, 34, (u, v) => { const a = (u - .5) * 1.28, y = lerp(-.33, .1, v), r = sk(y) + .013; return [sin(a) * r, y, cos(a) * r]; }, unionJack);
    b.sheet(18, 2, (u, v) => { const a = (u - .5) * 1.36, y = -.335 - .03 * v, r = sk(y) + .02; return [sin(a) * r, y + .012 * abs(sin(u * PI * 8)), cos(a) * r]; }, '#fffaf2');
    d.torus('#fffaf2', .194, .02, 0, .125, 0, { rx: PI / 2, sy: .94 });
    for (const s of [-1, 1]) { b.ball('#fffaf2', .075, s * .075, .392, .1, { sx: 1.1, sy: .5, sz: .62, rz: -s * .35, rx: .5, s: 14 }); } d.ball('#ffcf33', .022, 0, .372, .165, { s: 10 });
    b.cyl(SKIN_MOM, .068, .076, .1, 0, .4, 0, { s: 14 });
  },
  head: (b, d) => {
    b.ball(SKIN_MOM, .255, 0, .185, 0, { sy: .97, s: 32 });
    for (const s of [-1, 1]) { b.ball(SKIN_MOM, .043, s * .25, .165, 0, { s: 12 }); d.ball('#ffffff', .024, s * .272, .105, .01, { s: 10 }); d.ball('#ff8f86', .044, s * .17, .1, .188, { sz: .4, sy: .66, s: 12 }); }
    d.ball('#ee9f7f', .022, 0, .128, .254, { s: 10 });
    b.dome(HAIR, .284, 0, .2, -.026, { a: .54, rx: -.44, s: 30 }); b.ball(HAIR, .21, 0, .1, -.13, { sy: 1.05, s: 18 });
    for (const s of [-1, 1]) b.ball(HAIR, .1, s * .15, .335, .13, { sx: 1.35, sy: .56, rz: -s * .55, s: 14 });
    // بیگودی‌ها
    const roller = (x, y, z, ry, w) => b.tilt(x, y, z, 0, ry, PI / 2, k => { k.cyl(ROL, .068, .068, w, 0, -w / 2, 0, { s: 18 }); k.cyl(HAIR, .074, .074, w * .5, 0, -w * .25, 0, { s: 18 }); for (const e of [-1, 1]) k.torus('#ffa6cd', .066, .014, 0, e * w / 2, 0, { rx: PI / 2, s: 16 }); });
    roller(0, .452, .085, 0, .24); for (const s of [-1, 1]) { roller(s * .2, .37, .04, s * -.7, .17); roller(s * .245, .2, -.07, s * -1.15, .15); }
    // تاج کوچیک
    b.tilt(.035, .49, -.055, -.16, 0, -.16, k => { k.cyl('#ffc928', .115, .1, .075, 0, 0, 0, { s: 20 }); for (let i = 0; i < 7; i++) { const a = i / 7 * TAU; k.cone('#ffc928', .036, .1, sin(a) * .1, .06, cos(a) * .1, { s: 8 }); k.ball(i % 2 ? '#e2334d' : '#3f7be0', .02, sin(a) * .104, .168, cos(a) * .104, { s: 8 }); } k.ball('#d92b4b', .092, 0, .06, 0, { sy: .75, s: 14 }); });
  },
  eyes: (b, d) => { for (const s of [-1, 1]) { d.ball('#ffffff', .064, s * .097, 0, .022, { sx: .94, sy: 1.22, sz: .5, s: 18 }); d.ball('#3f7a3a', .042, s * .09, -.004, .046, { sy: 1.15, sz: .45, s: 16 }); d.ball('#160c10', .027, s * .089, -.004, .06, { sy: 1.15, sz: .4, s: 12 }); d.ball('#ffffff', .013, s * .089 + .014, .021, .069, { sz: .5, s: 8 }); d.torus('#1c0f16', .066, .012, s * .097, .004, .03, { arc: PI, sy: 1.12, rx: -.12, s: 16 }); d.box('#1c0f16', .012, .042, .012, s * .165, .012, .012, { rz: -s * .95 }); d.box('#1c0f16', .011, .036, .012, s * .154, .042, .018, { rz: -s * .6 }); } },
  brow: () => {},
  mouth: (b, d) => { d.ball('#d5203f', .038, 0, 0, 0, { sx: 1.3, sy: .72, sz: .5, s: 16 }); d.ball('#5c0c1a', .026, 0, -.001, .009, { sx: 1.3, sy: .62, sz: .5, s: 14 }); d.box('#ffffff', .04, .009, .01, 0, .006, .017, { r: .003 }); },
  arm: b => { b.ball('#e2334d', .088, 0, -.03, 0, { s: 14 }); b.cap(SKIN_MOM, .056, .1, 0, -.1, 0); },
  fore: (b, d) => { b.cap(SKIN_MOM, .052, .09, 0, -.065, 0); b.ball(SKIN_MOM, .062, 0, -.175, 0, { s: 14 }); d.torus('#ffcf33', .056, .01, 0, -.125, 0, { rx: PI / 2, s: 16 }); },
  leg: b => { b.cap(SKIN_MOM, .074, .16, 0, -.13, 0); },
  shin: (b, d) => { b.cap(SKIN_MOM, .066, .14, 0, -.1, 0); b.ball(SKIN_MOM, .07, 0, -.255, .035, { sy: .6, sz: 1.5, s: 14 }); b.tilt(0, -.335, .045, 0, 0, 0, k => sole(k, '#2d6be0', .95, .045, 0)); d.tilt(0, -.335, .045, 0, 0, 0, k => sole(k, '#ffffff', 1, .013, .014)); b.torus('#ffffff', .072, .026, 0, -.29, .11, { arc: PI, sz: 2, s: 14 }); },
}, momMat);
mom.brows = [-1, 1].map(s => { const t = toy((b, d) => d.box('#3b1a10', .1, .024, .022, 0, -.012, 0, { r: .01 })); t.position.set(s * .098, 0, .004); t.rotation.order = 'YXZ'; t.rotation.y = s * .3; mom.J.brow.add(t); return t; });
mom.slip = new T3.Group(); mom.slip.position.set(0, -.36, .02); mom.slip.rotation.set(PI / 2 - .12, 0, PI); mom.slip.scale.setScalar(1.35); mom.slip.visible = false; mom.J.fR.add(mom.slip);

/* ---------- بابا ---------- */
const SKIN_DAD = '#f0b88c';
const stripes = (x, y, z, i) => (floor((x + 1) * 5) % 2 ? '#4f7fd0' : '#e9f0fb');
const pajama = (b, r, l, y) => { const n = 12, g = cached('pj' + r + l, () => new T3.CapsuleGeometry(r, l, 5, 24)); b.put(g, mat4(0, y, 0), (x, yy, z) => (floor((atan2(x, z) / TAU + 1) * n + .25) % 2 ? '#3f72c9' : '#eef3fc')); };
const dad = new Actor({
  scale: 1.42, hipY: .5, neckY: .53, shX: .262, shY: .42, armL: .2, legX: .125, legL: .27, eyesAt: [0, .21, .205], browAt: [0, .305, .222], mouthAt: [0, .05, .226],
  torso: (b, d) => {
    b.ball('#fdfdf8', .272, 0, .22, .012, { sy: 1.14, sz: .92, s: 24 }); b.ball('#fdfdf8', .235, 0, .1, .06, { sz: .98, s: 22 }); b.cyl('#3f72c9', .238, .225, .12, 0, -.08, 0, { s: 24 }); d.torus('#ffffff', .236, .02, 0, .035, .005, { rx: PI / 2 });
    b.ball(SKIN_DAD, .17, 0, .41, .015, { sy: .55, sz: .85, s: 18 }); for (const s of [-1, 1]) d.box('#fdfdf8', .06, .13, .2, s * .115, .37, .02, { r: .02, rz: s * .25 });
    d.ball('#5b4338', .035, 0, .385, .148, { sz: .4, s: 8 }); d.ball('#5b4338', .025, .035, .37, .155, { sz: .4, s: 8 }); d.ball('#5b4338', .025, -.035, .37, .155, { sz: .4, s: 8 });
  },
  head: (b, d) => {
    b.ball(SKIN_DAD, .247, 0, .2, 0, { s: 28 }); d.ball(SKIN_DAD, .19, 0, .09, .035, { sx: 1.1, sy: .8, s: 20 }); b.ball('#e08a66', .06, 0, .155, .252, { sy: .95, s: 14 });
    for (const s of [-1, 1]) { b.ball(SKIN_DAD, .053, s * .243, .19, 0, { s: 12 }); d.ball('#f08a74', .036, s * .152, .12, .19, { sz: .4, sy: .7, s: 10 }); b.ball('#4a342c', .088, s * .205, .2, -.075, { sy: 1.15, s: 12 }); }
    b.ball('#4a342c', .15, 0, .16, -.145, { s: 14 }); for (const x of [-.035, 0, .035]) d.cyl('#4a342c', .007, .007, .1, x, .425, 0, { rz: x * 7, s: 6 });
    for (const s of [-1, 1]) { b.ball('#3a2822', .078, s * .062, .098, .228, { sy: .5, sz: .62, rz: s * -.28, s: 14 }); }
  },
  eyes: (b, d) => { for (const s of [-1, 1]) { d.ball('#ffffff', .055, s * .083, 0, .012, { sy: 1.2, sz: .55, s: 16 }); d.ball('#1b1016', .026, s * .078, -.004, .038, { sy: 1.2, sz: .5, s: 10 }); d.ball('#ffffff', .009, s * .078 + .009, .014, .051, { s: 6 }); } },
  brow: (b, d) => { for (const s of [-1, 1]) d.box('#3a2822', .1, .032, .03, s * .085, -.012, .012, { rz: s * -.2, ry: s * .3, r: .012 }); },
  mouth: (b, d) => { d.ball('#6b1420', .034, 0, 0, .004, { sx: 1.15, sy: .62, sz: .5, s: 12 }); },
  arm: b => { b.cap(SKIN_DAD, .076, .11, 0, -.095, 0); }, fore: b => { b.cap(SKIN_DAD, .066, .1, 0, -.08, 0); b.ball(SKIN_DAD, .072, 0, -.205, 0, { s: 14 }); },
  leg: b => pajama(b, .108, .15, -.12), shin: (b, d) => { pajama(b, .096, .13, -.1); b.ball(SKIN_DAD, .08, 0, -.235, .05, { sy: .62, sz: 1.5, s: 12 }); b.box('#8a5a32', .16, .04, .3, 0, -.3, .06, { r: .018 }); b.torus('#a56c3c', .076, .03, 0, -.265, .11, { arc: PI, sz: 2, s: 12 }); },
});
/* روزنامه */
const newsDraw = (g, w, h) => {
  g.fillStyle = '#f7f3e6'; g.fillRect(0, 0, w, h); const S = () => { g.fillStyle = '#3a3440'; };
  g.direction = 'rtl'; g.textAlign = 'center'; S(); g.fillRect(16, 74, w - 32, 4); g.fillStyle = '#b3202f'; g.font = '50px Lalezar, Vazirmatn, Tahoma, sans-serif'; g.fillText('روزنامه‌ی خونه', w / 2, 58);
  S(); g.font = '66px Lalezar, Vazirmatn, Tahoma, sans-serif'; g.fillText('مامان انگلیسی شد!', w / 2, 150);
  g.fillStyle = '#d9d2c0'; g.fillRect(26, 178, 190, 150); g.fillStyle = '#e2334d'; g.beginPath(); g.arc(121, 330, 62, PI, 0); g.fill(); g.fillStyle = '#ffd9bb'; g.beginPath(); g.arc(121, 250, 40, 0, TAU); g.fill(); g.fillStyle = '#5a2a18'; g.beginPath(); g.arc(121, 240, 42, PI, 0); g.fill(); g.fillStyle = '#ffc928'; g.fillRect(94, 184, 54, 18); g.fillStyle = '#d9d2c0'; g.fillRect(26, 328, 190, 60);
  g.fillStyle = '#a49c93'; for (let i = 0; i < 11; i++) g.fillRect(236, 184 + i * 17, 250 - (i % 4 === 3 ? 90 : i % 3 * 12), 7); for (let i = 0; i < 2; i++) g.fillRect(26, 344 + i * 17, 190 - i * 50, 7);
};
const newsTex = canvasTex(512, 384, newsDraw), redrawNews = () => { newsDraw(newsTex.image.getContext('2d'), 512, 384); newsTex.needsUpdate = true; }; // دوباره، وقتی فونت رسید
const news = new T3.Group();
{
  const W = .92, H = .66, mk = (tex, back) => { const g = new T3.PlaneGeometry(W, H, 12, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i); p.setZ(i, (-abs(x) * .32 + .03 * sin(abs(x) * 9)) - (back ? .006 : 0)); } g.computeVertexNormals(); const m = new T3.Mesh(g, lam(tex ? { map: tex } : { color: '#eae4d3', side: T3.BackSide }, { st: 'paper' })); m.castShadow = !back; return m; };
  news.add(mk(newsTex), mk(null, 1)); const e = new Geo(); e.sheet(12, 1, (u, v) => { const x = (u - .5) * W; return [x, (v - .5) * H, -abs(x) * .32 + .03 * sin(abs(x) * 9) - .012]; }, INK); const o = new T3.Mesh(e.geometry(), new T3.MeshBasicMaterial({ color: INK, side: T3.DoubleSide })); o.scale.set(1.035, 1.05, 1); o.position.z = -.006; news.add(o);
}
news.position.set(0, .34, .5); news.rotation.x = -.12; dad.J.torso.add(news);

/* ---------- گربه: نشسته، رو به ما ---------- */
const cat = (() => {
  const O = '#f0963a', W = '#fff1de', S = '#c96a1c', g = new T3.Group();
  const body = toy((b, d) => { b.ball(O, .2, 0, .2, -.02, { sy: 1.18, sz: .95, s: 20 }); b.ball(W, .13, 0, .2, .1, { sy: 1.15, sz: .8, s: 16 }); for (const s of [-1, 1]) { b.ball(O, .1, s * .13, .09, .06, { sz: 1.3, s: 14 }); b.ball(W, .055, s * .075, .035, .19, { sz: 1.3, sy: .75, s: 12 }); } for (const y of [.2, .29, .38]) d.torus(S, .165 - (y - .2) * .2, .014, 0, y, -.045, { rx: PI / 2, arc: PI, rz: PI, s: 14 }); });
  const head = toy((b, d) => { b.ball(O, .19, 0, .1, 0, { sx: 1.1, sy: .95, s: 22 }); for (const s of [-1, 1]) { b.cone(O, .075, .14, s * .115, .21, -.01, { rz: -s * .28, s: 10 }); d.cone('#ffb9a6', .045, .09, s * .113, .215, .025, { rz: -s * .28, s: 8 }); d.ball('#1b1016', .032, s * .078, .125, .162, { sy: 1.25, sz: .5, s: 12 }); d.ball('#ffffff', .012, s * .078 + .01, .143, .177, { s: 6 }); b.ball(W, .058, s * .04, .05, .165, { sy: .8, s: 12 }); for (const k of [-1, 0, 1]) d.box('#ffffff', .11, .006, .006, s * .16, .055 + k * .024, .165, { rz: s * k * .18, ry: s * .35 }); d.box(S, .075, .016, .012, s * .15, .14 + .0, .118, { rz: s * .25, ry: s * .9 }); } d.ball('#e2556a', .022, 0, .082, .21, { sy: .75, s: 10 }); for (const x of [-.045, 0, .045]) d.box(S, .02, .07, .012, x, .22 - abs(x) * .3, .125, { rx: -.75, r: .005 }); });
  const tail = toy(b => { b.tube(O, [[0, 0, 0], [.1, .02, -.08], [.22, .1, -.06], [.24, .24, 0], [.18, .3, .03]], .042, { s: 10 }); b.ball(W, .046, .178, .305, .032, { s: 12 }); });
  head.position.set(0, .4, .05); tail.position.set(.1, .06, -.13); g.add(body, head, tail); g.scale.setScalar(1.35); g.rotation.order = 'YXZ';
  return { g, body, head, tail, t: 0, hop: 0, step(dt) { this.t += dt; tail.rotation.set(0, .25 * sin(this.t * 2.1), .22 * sin(this.t * 2.6)); head.rotation.z = .07 * sin(this.t * .9); head.rotation.x = .04 * sin(this.t * 1.7); body.scale.y = 1 + .018 * sin(this.t * 2.4); } };
})();
