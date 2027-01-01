/* =====================================================================
   آدم: بدنِ نرمِ عروسکی. به‌جای زاویه‌ی مفصل‌ها، جای مچِ دست‌ها و پاها داده می‌شود و آرنج و زانو خودشان پیدا می‌شوند.
   دست و پا لوله‌ی نرمی است که هر لحظه از نو کشیده می‌شود، پس آرنج نمی‌شکند و آستینِ راه‌راه هم با آن خم می‌شود.
   (این فایل در «گل کوچیک» و «پانتومیم» یکی است؛ اگر عوض شد در هر دو عوضش کن)

   کفِ زمین y=0، رو به z+، دستِ راستِ خودش x منفی. ژست یک تابع است: f(t) → {
     p: [x, y, z]                 جابه‌جاییِ لگن از حالتِ ایستاده (y منفی یعنی نشسته‌تر)
     r: [خم به جلو, چرخش, کج]      تنه. h: همین سه برای سر، نسبت به تنه
     R, L: [x, y, z, جا]           مچِ دستِ راست و چپ. جا: هیچی یعنی نسبت به لگن و همراهِ تنه، 'b' نسبت به زمین، 'h' نسبت به وسطِ سر
     rf, lf                       انگشت‌ها به کدام طرف (نگویی: ادامه‌ی ساعد). rn, ln کفِ دست به کدام طرف. هر دو در همان «جا»
     rs, ls                       شکلِ دست: open flat fist point pinch grip thumb two claw cup phone
     re, le                       آرنج به کدام طرف بیفتد
     A, B: [x, y, z, پنجه, چرخش]   پای راست و چپ؛ پنجه مثبت یعنی نوکِ پا پایین
     y, yaw                       پریدن و چرخیدنِ کلِ بدن
     fx                           کدام دست وقتِ جدا شدن سرِ جایش بماند: 'R' یا 'L'؛ 'n' یعنی کاری به برخوردشان نداشته باش (d.joda)
     e, lk, br, m                 چشم (۰ بسته تا ۱٫۳ گشاد، منفی یعنی خندان)، نگاه [x, y]، ابرو [بالا، اخم]، دهن
   } هر کدام نبود همان حالتِ آزاد است
   ===================================================================== */
const V3 = (x = 0, y = 0, z = 0) => new T3.Vector3(x, y, z), _X = V3(), _Y = V3(), _Z = V3(), _m4 = new T3.Matrix4();
const quat = (x, y, z) => new T3.Quaternion().setFromEuler(new T3.Euler(x, y, z, 'YXZ'));

/* ---------- دست: مچ در صفر، انگشت‌ها رو به پایین، کفِ دست به x+، شست جلو؛ دستِ چپ آینه‌ی همین است ---------- */
const HSH = (() => { const F = [1.45, 1.7, 0]; return { // خمِ بندِ اول و دوم و باز شدنِ سه انگشت، بعد شست
  open: [[.1, .1, .36], [.04, .08, 0], [.1, .1, -.36], 'out'], flat: [[.03, .04, .05], [.02, .03, 0], [.03, .04, -.05], 'side'], fist: [F, F, F, 'fold'], point: [[0, .02, .04], F, F, 'fold'],
  pinch: [[.62, .9, .05], [.5, .75, 0], [.36, .6, -.12], 'tip'], grip: [[.9, 1.25, .03], [.9, 1.25, 0], [.9, 1.25, -.03], 'wrap'], thumb: [F, F, F, 'up'], two: [[0, 0, .26], [0, 0, -.14], F, 'fold'],
  claw: [[.45, .8, .28], [.45, .8, 0], [.45, .8, -.28], 'out'], cup: [[.4, .5, .07], [.4, .5, 0], [.4, .5, -.07], 'side'], phone: [F, F, [0, .1, -.25], 'up'] }; })();
const SHAST = { out: [[.0, -.045, .05], [.02, -.07, .105], [.03, -.11, .145]], side: [[.01, -.04, .05], [.028, -.08, .078], [.032, -.122, .08]], fold: [[.03, -.045, .05], [.082, -.08, .05], [.096, -.108, .004]], tip: [[.02, -.04, .05], [.07, -.075, .074], [.098, -.126, .058]], wrap: [[.02, -.04, .05], [.082, -.055, .062], [.112, -.085, .034]], up: [[.005, -.05, .045], [.0, -.05, .105], [-.006, -.05, .162]] };
function dast(b, d, sh, c, o = {}) {
  const S = HSH[sh] || HSH.cup, st = { m: o.m || 'cloth' }, k = o.fat || 1; b.ball(c, .078, 0, -.072, 0, { sx: .64 * k, sy: 1.02, sz: .98, s: 20, ...st }); if (o.cuff !== 0) b.torus(o.cuff || c, .047, .02, 0, -.004, 0, { rx: PI / 2, s: 22, ...st });
  [.046, 0, -.046].forEach((z, i) => { const [a, e, sp] = S[i], l1 = .05, l2 = i === 1 ? .056 : .048, r = .0245 * k, p = [0, -.112, z], q = [p[0] + sin(a) * l1, p[1] - cos(a) * cos(sp) * l1, z + sin(sp) * l1], t = [q[0] + sin(a + e) * l2, q[1] - cos(a + e) * cos(sp) * l2, q[2] + sin(sp) * l2 * max(0, cos(a))]; b.tube(c, [p, q, t], r, { s: 9, n: 8, ...st }); b.ball(c, r, ...p, { s: 10, ...st }); b.ball(c, r, ...t, { s: 10, ...st }); if (a + e > 2) b.ball(c, r * 1.02, ...q, { s: 10, ...st }); });
  const T = SHAST[S[3]]; b.tube(c, T, .0265 * k, { s: 9, n: 8, ...st }); for (const p of [T[0], T[2]]) b.ball(c, .0265 * k, ...p, { s: 10, ...st });
  if (o.seam) for (const z of [.032, 0, -.032]) d.cap(o.seam, .0052, .032, -.049 * k, -.078, z, { s: 6 });
}

/* ---------- لوله‌ی نرم. prof: [[از, تا, کلفتی, کلفتی, رنگ, جنس]…] ---------- */
class Limb {
  constructor(prof, o = {}) {
    const R = this.R = [], K = this.K = o.k || 11; for (const [a, z, r0, r1, c, st] of prof) { const n = max(1, round((z - a) * (o.n || 14))); for (let i = 0; i <= n; i++) R.push([lerp(a, z, i / n), lerp(r0, r1, i / n), c, st]); }
    const N = R.length * (K + 1), g = this.geo = new T3.BufferGeometry(), col = [], aG = [], ix = []; this.P = new Float32Array(N * 3); this.Nn = new Float32Array(N * 3);
    R.forEach(([, , c, st], i) => { const q = C(c), s = STUFF[st || 'cloth']; for (let j = 0; j <= K; j++) { col.push(q.r, q.g, q.b); aG.push(s[0], s[1]); if (i < R.length - 1 && j < K) { const k = i * (K + 1) + j; ix.push(k, k + K + 1, k + 1, k + 1, k + K + 1, k + K + 2); } } });
    g.setAttribute('position', new T3.BufferAttribute(this.P, 3).setUsage(T3.DynamicDrawUsage)); g.setAttribute('normal', new T3.BufferAttribute(this.Nn, 3).setUsage(T3.DynamicDrawUsage)); g.setAttribute('color', new T3.Float32BufferAttribute(col, 3)); g.setAttribute('aG', new T3.Float32BufferAttribute(aG, 2)); g.setIndex(ix);
    this.fill = new T3.Mesh(g, M.vert); this.line = new T3.Mesh(g, o.line || M.fat); this.fill.castShadow = true; this.fill.receiveShadow = true; this.fill.frustumCulled = this.line.frustumCulled = false; this.bulge = o.bulge === undefined ? .8 : o.bulge;
  }
  /* S شانه، E آرنج، W مچ */
  set(S, E, W) {
    const { R, K, P, Nn } = this, mx = (S.x + W.x) / 2, my = (S.y + W.y) / 2, mz = (S.z + W.z) / 2, k = 1 + this.bulge, cx = mx + (E.x - mx) * k, cy = my + (E.y - my) * k, cz = mz + (E.z - mz) * k;
    _X.set(E.x - S.x, E.y - S.y, E.z - S.z); _Y.set(W.x - E.x, W.y - E.y, W.z - E.z); _Z.crossVectors(_X, _Y); if (_Z.lengthSq() < 1e-7) { _X.normalize(); _Z.set(0, 0, 1).addScaledVector(_X, -_X.z); if (_Z.lengthSq() < .05) _Z.set(1, 0, 0).addScaledVector(_X, -_X.x); } _Z.normalize(); const bx = _Z.x, by = _Z.y, bz = _Z.z; let o = 0;
    for (let i = 0; i < R.length; i++) {
      const u = R[i][0], r = R[i][1], v = 1 - u, a = v * v, b = 2 * u * v, c = u * u, x = a * S.x + b * cx + c * W.x, y = a * S.y + b * cy + c * W.y, z = a * S.z + b * cz + c * W.z; let tx = v * (cx - S.x) + u * (W.x - cx), ty = v * (cy - S.y) + u * (W.y - cy), tz = v * (cz - S.z) + u * (W.z - cz); const l = hypot(tx, ty, tz) || 1; tx /= l; ty /= l; tz /= l;
      const nx = by * tz - bz * ty, ny = bz * tx - bx * tz, nz = bx * ty - by * tx;
      for (let j = 0; j <= K; j++) { const h = j / K * TAU, q = cos(h), s = -sin(h), X = nx * q + bx * s, Y = ny * q + by * s, Z = nz * q + bz * s; Nn[o] = X; P[o++] = x + X * r; Nn[o] = Y; P[o++] = y + Y * r; Nn[o] = Z; P[o++] = z + Z * r; }
    }
    this.geo.attributes.position.needsUpdate = this.geo.attributes.normal.needsUpdate = true; this.tx = W.x - cx; this.ty = W.y - cy; this.tz = W.z - cz;
  }
}
/* آرنج یا زانو: دو استخوان به طولِ a و b، خم به طرفِ pole. اگر دور بود تا st برابر کش می‌آید */
function elbow(S, W, a, b, pole, E, st = 1.12) {
  let dx = W.x - S.x, dy = W.y - S.y, dz = W.z - S.z, L = hypot(dx, dy, dz) || 1e-4; const mx = (a + b) * st; if (L > mx) { const k = mx / L; W.set(S.x + dx * k, S.y + dy * k, S.z + dz * k); dx *= k; dy *= k; dz *= k; L = mx; } const l = min(L, (a + b) * .999), x = (a * a - b * b + l * l) / (2 * l), h = sqrt(max(0, a * a - x * x)), ux = dx / L, uy = dy / L, uz = dz / L;
  let px = pole.x, py = pole.y, pz = pole.z; const q = px * ux + py * uy + pz * uz; px -= q * ux; py -= q * uy; pz -= q * uz; const n = hypot(px, py, pz) || 1, k = x * L / l; return E.set(S.x + ux * k + px / n * h, S.y + uy * k + py / n * h, S.z + uz * k + pz / n * h);
}

/* ---------- دهن‌ها: وسط در صفر، رو به z+ ---------- */
const DAHAN = {
  smile: b => b.torus('#8a3040', .075, .0115, 0, .034, 0, { arc: PI * .74, rz: PI * 1.13, s: 20 }),
  sad: b => b.torus('#8a3040', .06, .0115, 0, -.055, 0, { arc: PI * .72, rz: PI * .14, s: 20 }),
  flat: b => b.cap('#8a3040', .0115, .075, 0, 0, 0, { rz: PI / 2 }),
  o: b => { b.ball('#5a1626', .034, 0, 0, 0, { sy: 1.25, sz: .3, s: 18 }); b.torus('#c85a62', .036, .009, 0, 0, .004, { sy: 1.25, s: 22 }); },
  open: b => { b.extrude('#5a1626', s => { s.moveTo(-.085, .03); s.quadraticCurveTo(0, .016, .085, .03); s.bezierCurveTo(.08, -.05, .045, -.085, 0, -.085); s.bezierCurveTo(-.045, -.085, -.08, -.05, -.085, .03); }, .012, 0, .018, -.008, { bevel: .004 }); b.box('#ffffff', .13, .024, .012, 0, .008, .008, { r: .005 }); b.ball('#f0707e', .038, 0, -.048, .004, { sx: 1.2, sy: .62, sz: .28, s: 14 }); },
  grit: b => { b.box('#5a1626', .15, .062, .014, 0, -.031, -.002, { r: .012 }); b.box('#ffffff', .136, .047, .014, 0, -.0235, .004, { r: .01 }); for (const x of [-.045, -.015, .015, .045]) b.box('#c9a7ae', .004, .046, .004, x, -.023, .012); b.box('#c9a7ae', .13, .004, .004, 0, -.002, .012); },
  wave: b => b.tube('#8a3040', [[-.07, 0, 0], [-.042, .015, .004], [-.014, -.012, .006], [.014, .014, .006], [.042, -.012, .004], [.07, .004, 0]], .0105, { n: 26, s: 8 }),
  tongue: b => { b.torus('#8a3040', .075, .0115, 0, .034, 0, { arc: PI * .74, rz: PI * 1.13, s: 20 }); b.ball('#f0707e', .034, .012, -.06, .008, { sx: .9, sy: 1.15, sz: .35, s: 14 }); },
  kiss: b => { b.ball('#d8505c', .026, 0, .008, .006, { sx: 1.1, sy: .6, sz: .8, s: 12 }); b.ball('#d8505c', .026, 0, -.016, .006, { sx: 1, sy: .6, sz: .8, s: 12 }); },
  puff: b => b.cap('#8a3040', .0115, .03, 0, 0, 0, { rz: PI / 2 }),
};

/* جعبه‌ی دورِ هر شکلِ دست: [جلوتر، دورتر از مچ، نیم‌کلفتی، نیم‌درازی، نیم‌پهنا]؛ برای این‌که دست‌ها توی هم و توی بدن نروند */
const HBOX = { open: [.006, .112, .038, .104, .084], flat: [.006, .112, .032, .104, .07], fist: [.026, .082, .06, .074, .068], point: [.026, .082, .06, .074, .068], pinch: [.034, .086, .062, .074, .068], grip: [.03, .084, .064, .074, .07], thumb: [.026, .082, .06, .074, .068], two: [.026, .09, .06, .08, .066], claw: [.022, .102, .056, .09, .08], cup: [.016, .104, .05, .092, .07], phone: [.026, .082, .06, .074, .07] };
/* کمترین بردارِ جدا کردنِ دو جعبه‌ی کج؛ n از اولی به دومی. اندازه را برمی‌گرداند (۰ یعنی به هم نخورده‌اند) */
const _ax = V3(), _dd = V3(), _nn = V3();
function joda2(A, B, n) { _dd.subVectors(B.c, A.c); let m = 1e9; const t = (x, w) => { const ra = A.e[0] * abs(A.a[0].dot(x)) + A.e[1] * abs(A.a[1].dot(x)) + A.e[2] * abs(A.a[2].dot(x)), rb = B.e[0] * abs(B.a[0].dot(x)) + B.e[1] * abs(B.a[1].dot(x)) + B.e[2] * abs(B.a[2].dot(x)), d = _dd.dot(x), o = ra + rb - abs(d); if (o <= 0) return true; if (o * w < m) { m = o * w; n.copy(x).multiplyScalar(d < 0 ? -1 : 1); n.o = o; } return false; }; for (let i = 0; i < 3; i++) if (t(A.a[i], 1) || t(B.a[i], 1)) return 0; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { _ax.crossVectors(A.a[i], B.a[j]); if (_ax.lengthSq() > 1e-3 && t(_ax.normalize(), 1.15)) return 0; } return n.o; }
/* نزدیک‌ترین نقطه‌ی جعبه به یک نقطه */
const _q1 = V3(), _q2 = V3(); function laab(A, P, o) { _q1.subVectors(P, A.c); o.copy(A.c); for (let i = 0; i < 3; i++) o.addScaledVector(A.a[i], clamp(_q1.dot(A.a[i]), -A.e[i], A.e[i])); return o; }

/* ---------- آدم ---------- */
const KL = { p: [0, 3], r: [3, 3], h: [6, 3], R: [9, 3], L: [12, 3], rf: [15, 3], lf: [18, 3], rn: [21, 3], ln: [24, 3], re: [27, 3], le: [30, 3], A: [33, 5], B: [38, 5], y: [43, 1], yaw: [44, 1], e: [45, 1], lk: [46, 2], br: [48, 2] }, KN = 50, Z0 = [0, 0, 0];
class Adam {
  /* d: اندازه‌ها و تکه‌ها؛ نمونه‌اش BACHE در «گل کوچیک» و موسیو در «پانتومیم» */
  constructor(d) {
    d = this.d = { hipY: .52, hipX: .085, shX: .17, shY: .36, arm: [.2, .2], leg: [.25, .25], ank: .07, neckY: .42, neckZ: 0, headY: .2, line: M.fat, stretch: 1.12, ...d }; const g = this.g = new T3.Group(), r = this.r = new T3.Group(); g.add(r); g.rotation.order = r.rotation.order = 'YXZ'; const mk = (f, to = r) => { const t = f ? toy(f, d.line) : new T3.Group(); to.add(t); return t; };
    this.hips = mk(d.hips); this.torso = mk(d.torso); this.neck = new T3.Group(); r.add(this.neck); this.head = mk(d.head, this.neck); this.top = new T3.Group(); this.neck.add(this.top);
    this.aR = new Limb(d.sleeve, { line: d.line }); this.aL = new Limb(d.sleeveL || d.sleeve, { line: d.line }); this.lR = new Limb(d.pants, { line: d.line, n: 12, bulge: .5 }); this.lL = new Limb(d.pantsL || d.pants, { line: d.line, n: 12, bulge: .5 }); for (const l of [this.aR, this.aL, this.lR, this.lL]) r.add(l.fill, l.line);
    this.hR = new T3.Group(); this.hL = new T3.Group(); this.hL.scale.x = -1; this.fR = mk(d.shoe); this.fL = new T3.Group(); { const t = mk(d.shoe, this.fL); t.scale.x = -1; } r.add(this.hR, this.hL, this.fL); this.hs = { R: '', L: '' }; this.hk = d.hk || 1; this.hR.scale.set(this.hk, this.hk, this.hk); this.hL.scale.set(-this.hk, this.hk, this.hk); this.fR.rotation.order = this.fL.rotation.order = 'YXZ';
    this.face(d.face || {}); this.t = 0; this.cur = new Float32Array(KN); this.from = new Float32Array(KN); this.nxt = new Float32Array(KN); this.w = 1; this.wd = .01; this.fn = () => ({}); this.P = {}; this.bl = 1 + Math.random() * 3; this.J = {}; for (const k of ['SR', 'SL', 'ER', 'EL', 'WR', 'WL', 'HR', 'HL', 'KR', 'KL', 'AR', 'AL', 'pel', 'che', 'hea']) this.J[k] = V3(); this.flat({}, this.cur); this.apply(this.cur, {}); this.talk = 0;
  }
  /* ---------- صورت ---------- */
  face(f) {
    const F = this.F = { f, mouths: {} }, [ex, ey, ez, er] = f.eye || [.088, .03, .2, .055], k = this.neck, G = (fn, st) => { const b = new Geo(st || 'wet'); fn(b); return b.mesh(M.vert, false, false); }; F.eyes = new T3.Group(); F.eyes.position.set(0, ey, ez); k.add(F.eyes);
    F.eyes.add(G(b => { for (const s of [-1, 1]) b.ball('#ffffff', er, s * ex, 0, 0, { sx: f.ew || .9, sy: 1.14, sz: .5, ry: s * .22, s: 20 }); })); F.pup = [1, -1].map(s => { const p = G(b => { b.ball(f.iris || '#3a2014', er * .6, 0, 0, 0, { sy: 1.1, sz: .42, s: 16 }); b.ball('#120a0e', er * .36, 0, 0, er * .1, { sy: 1.1, sz: .42, s: 12 }); b.ball('#ffffff', er * .19, er * .17, er * .25, er * .24, { sz: .5, s: 8 }); b.ball('#ffffff', er * .09, -er * .2, -er * .22, er * .24, { sz: .5, s: 6 }); }); p.position.set(s * ex, 0, er * .38); p.s = s; F.eyes.add(p); return p; });
    const arc = up => G(b => { for (const s of [-1, 1]) b.torus(f.lash || '#3a2028', er * .78, er * .17, s * ex, up ? -er * .3 : er * .25, er * .2, { arc: PI * .86, rz: (up ? PI * .07 : PI * 1.07), ry: s * .22, s: 18 }); }); F.shut = arc(0); F.glad = arc(1); for (const q of [F.shut, F.glad]) { q.position.set(0, ey, ez); k.add(q); }
    F.br = [1, -1].map(s => { const b = G(q => q.cap(f.brow || '#3a2418', f.bw || .0155, f.bl || .062, 0, 0, 0, { rz: PI / 2, sy: 1, sz: .8 }), 'hair'), h = new T3.Group(); h.position.set(s * (ex + .004), ey + er * 1.55, ez + .004); h.rotation.y = s * .28; h.y0 = h.position.y; h.s = s; h.add(b); k.add(h); return h; }); F.m = new T3.Group(); F.m.position.set(...(f.mouth || [0, -.1, .215])); F.m.rotation.x = f.mrx === undefined ? .12 : f.mrx; F.m.scale.setScalar(f.mk || 1); k.add(F.m); this.mouth('smile');
  }
  mouth(m) { const F = this.F; if (F.now === m) return; if (F.mouths[F.now]) F.mouths[F.now].visible = false; F.now = m; if (!F.mouths[m]) { F.mouths[m] = cached('dahan' + m, () => { const b = new Geo('wet'); (DAHAN[m] || DAHAN.smile)(b); const q = b.mesh(M.vert, false, false); q.dispose = () => {}; return q; }).clone(); F.m.add(F.mouths[m]); } F.mouths[m].visible = true; }
  hand(k, sh) { // شکلِ دست عوض شد
    if (this.hs[k] === sh) return; this.hs[k] = sh; const h = this['h' + k], d = this.d, key = 'dast' + (d.gid || d.glove + (d.gst || '')) + sh; for (const c of h.children.slice()) if (c.dst) h.remove(c); const t = cached(key, () => { const q = toy((b, e) => dast(b, e, sh, d.glove || '#ffffff', d.gloveO || {}), d.line); q.dispose = () => {}; return q; }).clone(); t.dst = 1; if (d.gk) { t.scale.setScalar(d.gk); t.position.y = -.01; } h.add(t);
  }
  /* ---------- ژست ← عدد ---------- */
  flat(p, o) {
    const d = this.d, P = p.p || Z0, r = p.r || Z0, h = p.h || Z0, px = P[0], py = d.hipY + P[1], pz = P[2], Qt = this.qt = quat(r[0], r[1], r[2]), Qh = Qt.clone().multiply(quat(h[0], h[1], h[2])), hc = V3(0, d.neckY, d.neckZ).applyQuaternion(Qt).add(V3(0, d.headY, 0).applyQuaternion(Qh)); hc.x += px; hc.y += py; hc.z += pz;
    const put = (k, v) => { const i = KL[k][0]; for (let j = 0; j < KL[k][1]; j++) o[i + j] = v[j] || 0; }, v = V3(), W = V3(), S = V3(), E = V3(), pl = V3(); put('p', P); put('r', r); put('h', h);
    for (const [K, s] of [['R', -1], ['L', 1]]) {
      const H = p[K] || [s * (d.shX + .075), d.shY - (d.arm[0] + d.arm[1]) * .93, .05], w = H[3] || '', to = (a, q) => { v.set(a[0], a[1], a[2]); if (w === 'h') v.applyQuaternion(Qh); else if (w !== 'b') v.applyQuaternion(Qt); if (q) { if (w === 'h') v.add(hc); else if (w !== 'b') { v.x += px; v.y += py; v.z += pz; } } return v; }, l = K.toLowerCase();
      W.copy(to(H, 1)); pl.copy(p[l + 'e'] ? to(p[l + 'e']) : v.set(s * .6, -.72, -.36).applyQuaternion(Qt)); put(l + 'e', [pl.x, pl.y, pl.z]); S.set(s * d.shX, d.shY, 0).applyQuaternion(Qt); S.x += px; S.y += py; S.z += pz; elbow(S, W, d.arm[0], d.arm[1], pl, E, d.stretch); put(K, [W.x, W.y, W.z]);
      const f = p[l + 'f'], n = p[l + 'n']; if (f) to(f).normalize(); else { const k = .8, cx = (S.x + W.x) / 2 * -k + E.x * (1 + k), cy = (S.y + W.y) / 2 * -k + E.y * (1 + k), cz = (S.z + W.z) / 2 * -k + E.z * (1 + k); v.set(W.x - cx, W.y - cy, W.z - cz).normalize(); } put(l + 'f', [v.x, v.y, v.z]); if (n) to(n); else v.set(-s, 0, .15).applyQuaternion(Qt); put(l + 'n', [v.x, v.y, v.z]);
    }
    put('A', p.A || [-d.hipX - .015, 0, .0, 0, -.24]); put('B', p.B || [d.hipX + .015, 0, .0, 0, .24]); o[43] = p.y || 0; o[44] = p.yaw || 0; o[45] = p.e === undefined ? 1 : p.e; put('lk', p.lk || Z0); put('br', p.br || Z0); return o;
  }
  /* ---------- مچ‌ها را آن‌قدر جابه‌جا می‌کند که دست‌ها از هم، از سر و از تنه بیرون بیایند ---------- */
  biroon(c, p, Qt, pel, kf) {
    const B = this.B || (this.B = { R: { c: V3(), a: [V3(), V3(), V3()], e: [0, 0, 0], w: V3() }, L: { c: V3(), a: [V3(), V3(), V3()], e: [0, 0, 0], w: V3() } }), of = this.of || (this.of = { R: V3(), L: V3() }), k = this.hk * (this.d.gk || 1), hea = this.J.hea, fx = p.fx || '', T0 = V3(0, .03, 0).applyQuaternion(Qt).add(pel), T1 = V3(0, .29, 0).applyQuaternion(Qt).add(pel), ud = V3().subVectors(T1, T0), ul = ud.lengthSq();
    for (const [K, s, i, f, n] of [['R', -1, 9, 15, 21], ['L', 1, 12, 18, 24]]) { const q = B[K], [X, Y, Z] = q.a, h = HBOX[p[K.toLowerCase() + 's'] || 'cup'] || HBOX.cup; Y.set(-c[f], -c[f + 1], -c[f + 2]).normalize(); X.set(c[n], c[n + 1], c[n + 2]); X.addScaledVector(Y, -X.dot(Y)); if (X.lengthSq() < 1e-4) { X.set(0, 1, .2); X.addScaledVector(Y, -X.dot(Y)); } X.normalize(); Z.crossVectors(X, Y); q.e[0] = h[2] * k; q.e[1] = h[3] * k; q.e[2] = h[4] * k; q.c.set(c[i], c[i + 1], c[i + 2]).addScaledVector(Y, -h[1] * k - .012).addScaledVector(X, h[0] * k); q.w.set(0, 0, 0); }
    const push = (q, v, l) => { q.c.addScaledVector(v, l); q.w.addScaledVector(v, l); }; const dor = n => { for (let it = 0; it < n; it++) {
      const o = joda2(B.R, B.L, _nn); if (o > .002) { const r = fx === 'R' ? 0 : fx === 'L' ? 1 : .5; push(B.R, _nn, -o * r); push(B.L, _nn, o * (1 - r)); }
      for (const K of ['R', 'L']) { const q = B[K]; laab(q, hea, _q2); let v = V3().subVectors(_q2, hea), l = v.length(); const R = .232; if (l < R) { if (l < .02) { v.subVectors(q.c, hea); l = v.length() || 1; push(q, v.multiplyScalar(1 / l), R); } else push(q, v.multiplyScalar(1 / l), R - l); }
        const t = clamp(V3().subVectors(q.c, T0).dot(ud) / ul, 0, 1), P = V3().copy(T0).addScaledVector(ud, t); laab(q, P, _q2); v = V3().subVectors(_q2, P); v.addScaledVector(ud, -v.dot(ud) / ul); l = v.length(); const z = abs(v.z) / (l || 1), Rt = .148 - .024 * z; if (l < Rt && _q2.y > T0.y - .06 && _q2.y < T1.y + .05) { if (l < .02) { v.set(0, 0, 1); l = 0; } else v.multiplyScalar(1 / l); push(q, v, Rt - l); } }
    } };
    /* نرم دنبالش می‌رود تا دست نپرد؛ ولی اگر هنوز توی هم‌اند همان لحظه بیرون می‌آیند */
    if (fx !== 'n') dor(4); for (const K of ['R', 'L']) { const q = B[K]; q.c.sub(q.w); of[K].lerp(q.w, kf); q.w.copy(of[K]); q.c.add(q.w); } if (fx !== 'n' && kf < 1) dor(3); for (const K of ['R', 'L']) of[K].copy(B[K].w); return of;
  }
  /* ---------- عدد ← بدن ---------- */
  apply(c, p, kf = 1) {
    const d = this.d, J = this.J, Qt = quat(c[3], c[4], c[5]), Qh = Qt.clone().multiply(quat(c[6], c[7], c[8])), pel = J.pel.set(c[0], d.hipY + c[1], c[2]), k = lerp(.45, 1, smooth(.7, 1.4, max(abs(c[3]), abs(c[5])))), Qp = quat(0, c[4] * .5, 0).slerp(Qt, k), F = this.F;
    this.r.position.y = c[43]; this.r.rotation.y = c[44]; this.hips.position.copy(pel); this.hips.quaternion.copy(Qp); this.torso.position.copy(pel); this.torso.quaternion.copy(Qt); this.neck.position.set(0, d.neckY, d.neckZ).applyQuaternion(Qt).add(pel); this.neck.quaternion.copy(Qh); { const o = V3(0, d.headY, 0).applyQuaternion(Qh); this.neck.position.add(o); J.hea.copy(this.neck.position); } J.che.set(0, d.shY * .7, 0).applyQuaternion(Qt).add(pel); const of = d.joda ? this.biroon(c, p, Qt, pel, kf) : null;
    for (const [K, s, i, f, n, e] of [['R', -1, 9, 15, 21, 27], ['L', 1, 12, 18, 24, 30]]) {
      const S = J['S' + K].set(s * d.shX, d.shY, 0).applyQuaternion(Qt).add(pel), W = J['W' + K].set(c[i], c[i + 1], c[i + 2]); if (of) W.add(of[K]); const E = elbow(S, W, d.arm[0], d.arm[1], _X.set(c[e], c[e + 1], c[e + 2]), J['E' + K], d.stretch), L = this['a' + K], h = this['h' + K]; L.set(S, E, W); h.position.copy(W);
      _Y.set(-c[f], -c[f + 1], -c[f + 2]).normalize(); _X.set(c[n], c[n + 1], c[n + 2]).multiplyScalar(s < 0 ? 1 : -1); _X.addScaledVector(_Y, -_X.dot(_Y)); if (_X.lengthSq() < 1e-4) { _X.set(0, 1, .2); _X.addScaledVector(_Y, -_X.dot(_Y)); } _X.normalize(); _Z.crossVectors(_X, _Y); h.quaternion.setFromRotationMatrix(_m4.makeBasis(_X, _Y, _Z)); J['H' + K].set(-_Y.x, -_Y.y, -_Y.z).multiplyScalar(.09 * this.hk).add(W); this.hand(K, p[K.toLowerCase() + 's'] || 'cup');
    }
    for (const [K, s, i] of [['R', -1, 33], ['L', 1, 38]]) { const S = J['S' + K === 'SR' ? 'kR' : 'kL'] || (J[K === 'R' ? 'kR' : 'kL'] = V3()); S.set(s * d.hipX, -.02, 0).applyQuaternion(Qp).add(pel); const W = J['A' + K].set(c[i], c[i + 1] + d.ank, c[i + 2]), y = c[i + 4], E = elbow(S, W, d.leg[0], d.leg[1], _X.set(sin(y * .8), .12, cos(y * .8)).applyQuaternion(k > .8 ? Qp : _q.identity()), J['K' + K], 1.06), f = this['f' + K]; this['l' + K].set(S, E, W); f.position.copy(W); f.rotation.set(c[i + 3], y, 0); }
    /* صورت */
    let e = c[45]; if (this.bl < 0 && e > .3) e = .06; const shut = abs(e) < .16, glad = e < -.16; F.eyes.visible = !shut && !glad; F.shut.visible = shut; F.glad.visible = glad; if (F.eyes.visible) F.eyes.scale.set(e > 1 ? 1 + (e - 1) * .6 : 1, e, 1); const er = (F.f.eye || [0, 0, 0, .055])[3]; for (const q of F.pup) { q.position.x = q.s * (F.f.eye || [.088])[0] + c[46] * er * .5; q.position.y = c[47] * er * .5; } for (const b of F.br) { b.position.y = b.y0 + c[48] * er * .9; b.rotation.z = -b.s * c[49] * .6 * -1; } this.mouth(this.talk > .1 ? (this.talk > .5 ? 'open' : 'o') : p.m || 'smile');
  }
  /* کارِ تازه: f تابعِ ژست، w زمانِ نرم رسیدن */
  go(f, w = .28, dur = 0) { this.from.set(this.cur); this.w = 0; this.wd = max(.01, w); this.fn = f; this.t = 0; this.until = dur; return this; }
  step(dt) {
    this.t += dt; if (this.until > 0 && this.t >= this.until && this.rest) this.go(this.rest, .3); if ((this.bl -= dt) < -.11) this.bl = 1.4 + Math.random() * 3.4; const p = this.P = this.fn(this.t, dt, this) || {}; this.flat(p, this.nxt); this.w = min(1, this.w + dt / this.wd); const k = this.w * this.w * (3 - 2 * this.w), a = this.from, b = this.nxt, c = this.cur;
    if (k >= 1) c.set(b); else for (let i = 0; i < KN; i++) c[i] = a[i] + (b[i] - a[i]) * k; this.apply(c, p, this.t <= dt ? 1 : 1 - exp(-dt * 18));
  }
  /* نقطه‌ی بدن در مختصاتِ جهان */
  at(k, o = V3()) { return this.r.localToWorld(o.copy(this.J[k])); }
  drop() { if (this.g.parent) this.g.parent.remove(this.g); for (const l of [this.aR, this.aL, this.lR, this.lL]) l.geo.dispose(); }
}
const mir = a => [-a[0], a[1], a[2], ...a.slice(3)]; // قرینه
