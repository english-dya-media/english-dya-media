'use strict';
// Short 13 - Flow net under one sheet pile in a layer of thickness TL on an impervious base, drawn from the exact solution.
// zeta = tanh(pi z / 2 TL), eta = sqrt(zeta2 + b2), b = tan(pi s / 2 TL); then eta = b sn(w, m) with m = sin2(pi s / 2 TL), where
// Re w = head (-K .. K) and Im w = stream function (0 on the wall .. K' on the base), so q / (k H) = K' / 2K = Nf / Nd.
// The wall depth s is chosen so that K' / 2K = 4 / 12.
const k = require('../../lib/kit');
const { C, W, H, S, clamp, lerp, ramp, go, goOut, between, mat, say, tag, dim, rr, surface } = k;
const T = k.cues(__dirname), NF = 4, ND = 12, KP = 1e-5, HEAD = 6, QS = KP * HEAD * NF / ND, QD = QS * 86400;
const agm = (a, b) => { for (let i = 0; i < 30; i++) [a, b] = [(a + b) / 2, Math.sqrt(a * b)]; return a; }, KK = m => Math.PI / 2 / agm(1, Math.sqrt(1 - m));
let M = 0.5; for (let lo = 0.5, hi = 0.999999, i = 0; i < 80; i++) { M = (lo + hi) / 2; if (KK(1 - M) / KK(M) > 2 * NF / ND) lo = M; else hi = M; }
const K = KK(M), K1 = KK(1 - M), SR = 2 / Math.PI * Math.asin(Math.sqrt(M)), B = Math.tan(Math.PI * SR / 2);          // SR = s / TL
function jac(u, m) { const a = [1], c = [Math.sqrt(m)]; let b = Math.sqrt(1 - m), n = 0; while (Math.abs(c[n]) > 1e-13 && n < 25) { const an = (a[n] + b) / 2, cn = (a[n] - b) / 2; b = Math.sqrt(a[n] * b); a.push(an); c.push(cn); n++; } let p = 2 ** n * a[n] * u; for (let i = n; i > 0; i--) p = (p + Math.asin(clamp(c[i] / a[i] * Math.sin(p), -1, 1))) / 2; const s = Math.sin(p); return [s, Math.cos(p), Math.sqrt(1 - m * s * s)]; }
const X0 = 500, YG = 880, TL = 500, HW = 235;                                                  // wall line, ground, layer thickness, 6 m of head (px)
function pt(u, v) {                                                                            // u = head (-K..K, high side at -K), v = stream (0..K1) -> page
  const [s, c, d] = jac(u, M), [s1, c1, d1] = jac(v, 1 - M), q = 1 - d * d * s1 * s1, er = B * s * d1 / q, ei = B * c * d * s1 * c1 / q;       // eta
  let zr = er * er - ei * ei - B * B, zi = 2 * er * ei; const r = Math.hypot(zr, zi); let a = Math.sqrt((r + zr) / 2), b = Math.sqrt(Math.max(0, (r - zr) / 2)); if (u < 0) a = -a;   // zeta = sqrt(eta2 - b2), upper half plane
  const nr = 1 + a, ni = b, dr = 1 - a, di = -b, l = Math.log(Math.hypot(nr, ni) / Math.hypot(dr, di)) / 2, th = (Math.atan2(ni, nr) - Math.atan2(di, dr)) / 2; return [X0 + 2 * TL / Math.PI * l, YG + 2 * TL / Math.PI * th];
}
const head = j => lerp(-K, K, clamp(j / ND, 1e-6, 1 - 1e-6)), str = i => lerp(0, K1, clamp(i / NF, 1e-6, 1 - 1e-6)); let FL, EQ;
function init() { FL = Array.from({ length: NF + 1 }, (_, i) => Array.from({ length: 97 }, (_, q) => pt(head(ND * q / 96), str(i)))); EQ = Array.from({ length: ND + 1 }, (_, j) => Array.from({ length: 41 }, (_, q) => pt(head(j), str(NF * q / 40)))); }
const cell = (i, j) => { const P = [], n = 8; for (let q = 0; q <= n; q++) P.push(pt(head(j + q / n), str(i))); for (let q = 1; q <= n; q++) P.push(pt(head(j + 1), str(i + q / n))); for (let q = 1; q <= n; q++) P.push(pt(head(j + 1 - q / n), str(i + 1))); for (let q = 1; q < n; q++) P.push(pt(head(j), str(i + 1 - q / n))); return P; };
const part = (ctx, P, p, col, w, dash) => { if (p <= 0.01) return; const n = Math.max(2, Math.round(P.length * p)); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineJoin = 'round'; if (dash) ctx.setLineDash(dash); k.poly(ctx, P.slice(0, n), false); ctx.stroke(); ctx.setLineDash([]); };
function draw(ctx, t) {
  k.sky(ctx); const ys = YG + SR * TL, up = (a, b, d) => between(t, a, b, d);
  ctx.fillStyle = 'rgba(43,123,224,0.42)'; ctx.fillRect(0, YG - HW, X0, HW); ctx.strokeStyle = C.water; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, YG - HW); ctx.lineTo(X0, YG - HW); ctx.stroke();
  mat(ctx, 'sand', k.box(0, YG, W, TL)); k.wet(ctx, k.box(0, YG, W, TL), 0.2); mat(ctx, 'rock', k.box(0, YG + TL, W, H - YG - TL)); surface(ctx, [[-10, YG], [W + 10, YG]], { grass: false }); ctx.strokeStyle = k.SURF; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, YG + TL); ctx.lineTo(W, YG + TL); ctx.stroke();
  k.wtMark(ctx, 110, YG - HW); k.wtMark(ctx, 930, YG + 2); tag(ctx, 160, YG + TL + 56, 'no flow through the base', between(t, T.s.L1, T.s.L6), { size: 29, align: 'left' });
  // channels and drops being counted, dangerous cells
  const n = clamp((t - T.c('L5') + 0.1) / 0.28, 0, NF + 1), m = clamp((t - T.c('L5') - 1.3) / 0.13, 0, ND + 1), off = 1 - ramp(t, T.s.L8 - 0.4, T.s.L8 - 0.1);
  const sq = up(T.s.L4 + 0.2, T.s.L5); if (sq > 0.01) for (const [i, j] of [[2, 3], [3, 7], [1, 9]]) { ctx.fillStyle = `rgba(221,78,14,${0.5 * sq})`; k.poly(ctx, cell(i, j)); ctx.fill(); }
  for (let i = 0; i < NF; i++) { const a = clamp(n - i) * off; if (a > 0.01) { ctx.fillStyle = `rgba(43,123,224,${(i % 2 ? 0.36 : 0.18) * a})`; k.poly(ctx, [...FL[i], ...[...FL[i + 1]].reverse()]); ctx.fill(); } }
  const dg = goOut(t, T.c('L8') - 0.1); if (dg > 0.01) { for (const j of [4, 5, 6, 7]) { ctx.fillStyle = `rgba(221,78,14,${0.42 * dg})`; k.poly(ctx, cell(0, j)); ctx.fill(); } ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.globalAlpha = dg * (1 - ramp(t, T.s.L9 - 0.3, T.s.L9)); ctx.beginPath(); ctx.arc(X0, ys + 4, 62 + 4 * Math.sin(S.amb * 5), 0, 6.2832); ctx.stroke(); ctx.globalAlpha = 1; const e2 = goOut(t, T.c('L9') - 0.2); for (const j of [8, 9, 10, 11]) if (e2 > 0.01) { ctx.fillStyle = `rgba(221,78,14,${(0.55 + 0.15 * Math.sin(S.amb * 5)) * e2})`; k.poly(ctx, cell(0, j)); ctx.fill(); } }
  FL.forEach((P, i) => { if (i && i < NF) part(ctx, P, go(t, T.c('L2') + (i - 1) * 0.3 - 0.4, 1.2), C.waterDeep, 6); }); EQ.forEach((P, j) => { if (j && j < ND) part(ctx, P, go(t, T.c('L3', 0) + 0.7 + j * 0.12, 0.7), C.ink, 3.5, [11, 8]); });
  if (t < T.c('L2')) { const a = 1 - ramp(t, T.s.L2 - 0.1, T.s.L2 + 0.4); FL.forEach((P, i) => { if (i < NF) k.flow(ctx, pathMid(i), a, { v: 0.14, n: 5, l: 50 }); }); }
  rr(ctx, X0 - 11, YG - HW - 46, 22, ys - YG + HW + 46, 3, k.STEEL, 3); dim(ctx, 760, YG - HW, 760, YG, '<b>6 m</b>', goOut(t, T.s.L7 - 0.1) * off, { col: C.waterDeep, size: 34 });
  if (t > T.s.L7 - 0.2) { ctx.save(); ctx.globalAlpha = goOut(t, T.s.L7 - 0.1) * off; ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3; ctx.setLineDash([12, 9]); ctx.beginPath(); ctx.moveTo(X0 + 12, YG - HW); ctx.lineTo(800, YG - HW); ctx.stroke(); ctx.restore(); }
  tag(ctx, 830, YG + 70, '<b>flow lines</b>', up(T.c('L2') + 0.3, T.s.L3), { size: 32 }); tag(ctx, 800, YG + 70, 'equal head', up(T.s.L3 + 1.2, T.s.L4), { size: 32 });
  for (let i = 0; i < NF; i++) { const p = pt(head(2.5), str(i + 0.5)); if (n > i + 0.3 && off > 0.01) say(ctx, `<w>${i + 1}</w>`, p[0], p[1] + 14, 38, clamp((n - i) * 2) * off, { align: 'center', halo: C.waterDeep, haloW: 9 }); }
  for (let j = 0; j < ND; j++) { const p = pt(head(j + 0.5), str(NF)); if (m > j + 0.3 && off > 0.01) say(ctx, String(j + 1), clamp(p[0], 60, W - 60), YG + TL - 14 - 0, 27, clamp((m - j) * 2) * off, { align: 'center', halo: k.HALO, haloW: 7 }); }
  const u = goOut(t, T.s.L9 + 0.1); if (u > 0.01) { k.big(ctx, X0 + 62, YG + 150, X0 + 62, YG - 40, C.waterDeep, u); tag(ctx, 740, YG - 90, '<o>weak spot</o>', u, { size: 38 }); }
  const f = up(T.s.L6 - 0.05, T.s.L8); say(ctx, '<m>q</m> = <m>k</m> · <m>H</m> · <m>N</m><s>f</s> / <m>N</m><s>d</s>', 540, 550, 62, f, { align: 'left', maxWidth: 400 }); say(ctx, `= <b>${QD.toFixed(1)} m³ a day</b>`, 540, 626, 46, up(T.s.L7 + 1.2, T.s.L8), { maxWidth: 400 }); tag(ctx, 540, 1470, '<m>k</m> = 10⁻⁵ m/s, <m>H</m> = 6 m, <m>N</m><s>f</s> = 4, <m>N</m><s>d</s> = 12', up(T.s.L7, T.s.L8), { size: 30 });
}
const pm = {}; function pathMid(i) { return (pm[i] = pm[i] || Array.from({ length: 49 }, (_, q) => pt(head(ND * (0.02 + 0.96 * q / 48)), str(i + 0.5)))); }
k.short({ dir: __dirname, T, chip: 'FLOW NETS', init, draw, info: () => ({ K: +K.toFixed(4), K1: +K1.toFixed(4), Nf_over_Nd: +(K1 / 2 / K).toFixed(4), wall_depth_over_layer: +SR.toFixed(3), q_m3_per_s_per_m: +QS.toExponential(2), q_m3_per_day_per_m: +QD.toFixed(2), check_toe: pt(0, 1e-9).map(v => +v.toFixed(1)), toe: +(YG + SR * TL).toFixed(1) }), heads: {
  L0: ['How much water leaks', 'under a <o>sheet pile wall</o>?'], L1: ['Water runs around the toe,', 'from high side to low side.'], L2: ['Draw its paths:', 'the <b>flow lines</b>.'], L3: ['Then lines of equal head.', 'They cross at <o>right angles</o>.'], L4: ['Nearly square cells:', "that's a <o>flow net</o>."], L5: ['Now just count: <b>4 channels</b>,', '<o>12 equal drops</o>.'], L6: ['Flow = permeability ×', 'head × <o>4/12</o>.'], L7: ['<b>1.7 m³ a day</b> for every', 'metre of wall.'], L8: ['Small cells mean', 'a <o>steep gradient</o>.'], L9: ['The steepest water rises', '<o>right beside the wall</o>.'], L10: ['One drawing: the <b>leak</b>', 'and the <o>weak spot</o>.'] } });
