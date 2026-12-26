'use strict';
// Short 102 - Laterally loaded piles (Broms 1964): a short pile turns as a rigid body about a point near 70 % of its depth, the soil fails first; a long pile bends, a hinge forms a few metres down.
const k = require('../../lib/kit'); const { C, W, H, S, clamp, lerp, say, tag, badge, dim, stroke, al, rr } = k; const T = k.cues(__dirname), { on, g, o, past, A } = k.fx(T);
const YG = 850, XA = 285, XB = 770, HA = 170, LA = 330, LB = 760, PV = 235, LAM = 170;
function thick(ctx, P, w, fill) { stroke(ctx, P, C.ink, w + 12); stroke(ctx, P, fill, w); }
function draw(ctx, t) {
  k.sky(ctx); k.mat(ctx, 'soil', k.box(-10, YG, W + 20, H)); k.surface(ctx, [[-10, YG], [W + 10, YG]], { bare: [[XA - 120, XA + 120], [XB - 120, XB + 120]] });
  const th = (past('L9-.1') ? 4 : past('L5-.1') ? lerp(13, 4, g('L5-.1', 0.8)) : past('L4-.1') ? lerp(5, 13, g('L4-.1', 1.6)) : 5 * g('L2-.1', 1.4) + (past('L0.0+.4') && !past('L1-.1') ? 1.2 * Math.sin((t - A('L0.0+.4')) * 3) : 0)) * Math.PI / 180;
  const Am = past('L10-.1') ? 30 : past('L9-.1') ? lerp(66, 16, g('L9.1-.1', 1)) : past('L8-.1') ? lerp(30, 66, g('L8-.1', 1.6)) : 30 * g('L6-.1', 1.4) + (past('L0.0+.4') && !past('L1-.1') ? 6 * Math.sin((t - A('L0.0+.4')) * 3) : 0), fold = past('L9-.1') ? 1 - g('L9.1-.1', 0.8) : g('L8-.1', 1.2);
  const fL = past('L10-.1') || past('L9-.1') || !past('L2-.1') ? 1 : past('L5-.1') ? 1 - 0.72 * g('L5-.1', 0.5) : 1, fR = !past('L2-.1') ? 1 : past('L5-.1') ? 0.28 + 0.72 * g('L5-.1', 0.5) : 1 - 0.72 * g('L2-.1', 0.5);
  // short post
  al(ctx, fL, () => {
    const ex = 150 * g('L9.0-.1', 1.1) * (past('L9-.1') ? 1 : 0), R = (x, y) => { const dx = x - XA, dy = y - (YG + PV); return [XA + dx * Math.cos(th) - dy * Math.sin(th), YG + PV + dx * Math.sin(th) + dy * Math.cos(th)]; };
    const P = [R(XA, YG - HA), R(XA, YG + LA + ex)], gap = R(XA - 23, YG); if (th > 0.01) k.shape(ctx, [[XA - 23, YG], gap, R(XA - 23, YG + PV * 0.8)], '#2C2118', 0); thick(ctx, P, 44, '#C9A06A');
    const sf = on('L3-.1', 'L5-.1'); for (let i = 0; i < 3; i++) { const y = YG + 40 + i * 54, q = R(XA + 26, y); k.big(ctx, q[0] + 118 - i * 26, q[1], q[0] + 14, q[1], k.GREEN, sf, { w: 13, head: 36 }); } const tq = R(XA - 26, YG + LA - 22); k.big(ctx, tq[0] - 108, tq[1], tq[0] - 14, tq[1], k.GREEN, on('L3.1-.1', 'L5-.1'), { w: 13, head: 36 });
    const pv = on('L2.1-.1', 'L5-.1'); k.disc(ctx, XA, YG + PV, 13, k.RED, pv); k.ring(ctx, XA, YG + PV, 32, k.RED, pv, 6);
    const hv = on('L4-.1', 'L5-.1'); if (hv > 0.01) al(ctx, hv, () => { const u = g('L4.1-.1', 1); const xs = R(XA + 28, YG)[0]; k.shape(ctx, [[xs, YG + 2], [xs + 14, YG - 40 * u], [xs + 90, YG - 28 * u], [xs + 170, YG + 2]], '#B98F5E', 5); stroke(ctx, [[R(XA + 28, YG + 170)[0], YG + 170], [xs + 90, YG + 96], [xs + 172, YG]], k.RED, 7, { dash: [18, 14] }); });
    const top = R(XA, YG - HA + 28); k.big(ctx, top[0] - 190, top[1], top[0] - 30, top[1], k.RED, past('L4-.1') && !past('L5-.1') ? 1 : 0.95, { w: past('L4-.1') && !past('L5-.1') ? 26 : 18, head: past('L4-.1') && !past('L5-.1') ? 66 : 48 });
    if (ex > 4) badge(ctx, XA - 10, YG + LA + ex + 80, 'deeper', on('L9.0+.3', 'L10-.1'), { size: 44, bg: k.GREEN });
  });
  // long pile
  al(ctx, fR, () => {
    const hz = 175, xc = z => z < 0 ? Am * (1 - z / LAM) : Am * Math.exp(-z / LAM) * Math.cos(z / LAM), xf = z => z < hz ? 1.35 * Am * (hz - z) / hz * 1.0 : 0, X = z => XB + lerp(xc(z), xf(z), fold), P = []; for (let z = -HA; z <= LB; z += 12) P.push([X(z), YG + z]); const wd = 40 + 26 * (past('L9-.1') ? g('L9.1-.1', 1) : 0);
    if (Am > 2) { const Q = []; for (let z = 0; z <= 180; z += 12) Q.push([X(z) - wd / 2, YG + z]); k.shape(ctx, [[XB - wd / 2, YG], ...Q, [XB - wd / 2, YG + 180]], '#2C2118', 0); } thick(ctx, P, wd, '#AEB9C2');
    k.big(ctx, X(-HA + 28) - 196, YG - HA + 28, X(-HA + 28) - 32, YG - HA + 28, k.RED, 0.95, { w: past('L8-.1') && !past('L9-.1') ? 26 : 18, head: past('L8-.1') && !past('L9-.1') ? 66 : 48 });
    const h = on('L5.1-.1', 'L6-.1'); for (let i = 0; i < 4; i++) for (const d of [-1, 1]) k.big(ctx, XB + d * 118, YG + 430 + i * 88, XB + d * 34, YG + 430 + i * 88, k.GREEN, h, { w: 12, head: 34 });
    const m = on('L6.1-.1', 'L7-.1'); dim(ctx, XB + 130, YG, XB + 130, YG + 270, '', m); badge(ctx, XB + 190, YG + 135, '3 m', m, { size: 42 });
    const f = on('L8.1-.1', 'L9-.1'); k.ring(ctx, X(hz), YG + hz, 56, k.RED, f, 9); badge(ctx, XB - 170, YG + hz, 'it folds', f, { size: 44, bg: k.RED });
    const n = on('L7-.1', 'L8-.1'); badge(ctx, XB - 190, YG + 560, 'no movement', n, { size: 38, bg: k.STEEL }); badge(ctx, XB, YG + LB - 60, 'thicker', on('L9.1+.4', 'L10-.1'), { size: 44, bg: k.GREEN });
  });
  const l1 = on('L1.1-.1', 'L2-.1'); dim(ctx, XA + 110, YG, XA + 110, YG + LA, '3 m', l1, { size: 48 }); dim(ctx, XB + 130, YG, XB + 130, YG + LB, '12 m', l1, { size: 48 });
  const nm = on('L10-.1', 'e10+3'); badge(ctx, XA, YG + LA + 250, 'it turns', nm, { size: 52, bg: k.RED }); badge(ctx, XB - 190, YG + 300, 'it bends', o('L10.1-.1'), { size: 52, bg: k.RED });
}
k.short({ dir: __dirname, T, brand: true, chip: 'PILES PUSHED SIDEWAYS', draw, info: () => ({ pivot: (PV / LA).toFixed(2) }), heads: {
  L0: ['Push a post sideways.', '<o>What happens below?</o>'], L1: ['It depends on one thing:', '<o>how long it is</o>'], L2: ['A short post stays straight', '<o>and turns</o>.'], L3: ['Pushes in front,', '<o>kicks back at the bottom</o>'], L4: ['Push harder:', '<o>the soil gives up first</o>'], L5: ['A long pile', "<o>can't turn</o>."], L6: ['So it bends:', '<o>only the upper meters</o>'], L7: ['Below that,', '<o>it feels nothing</o>.'], L8: ['Push harder here:', '<o>the pile folds</o>'], L9: ['Short: go deeper.', '<o>Long: go thicker.</o>'], L10: ['Does it turn,', '<o>or does it bend?</o>'] } });
