'use strict';
// Short 15 - Compaction: dry density against water content (Proctor). rho_d = rho / (1 + w); zero air voids: Gs / (1 + w Gs).
const k = require('../../lib/kit');
const { C, W, H, S, clamp, lerp, ramp, go, goOut, between, mat, say, tag, dim, rr, surface, plot } = k;
const T = k.cues(__dirname), WOPT = 12, RHO = 2.05, RD = RHO / (1 + WOPT / 100), RD2 = Math.round(RD * 100) / 100, R95 = 0.95 * RD2, GS = 2.7, SITE = 1.71;
const curve = w => RD - (w < WOPT ? 0.0034 : 0.0041) * (w - WOPT) ** 2, zav = w => GS / (1 + w / 100 * GS); let G;
const YG = 1400, PX = 130, PY = 548, PW = 820, PH = 470;
function init() { G = k.pack(PX + 14, PY - 260, PW - 28, PH + 250, 132, 25, 40, 8, 500); G = G.filter(g => g.y - g.r > PY - 60); }
const roll = k.integ(t => (t < T.s.L5 ? 1 : 0), T.dur);
function site(ctx, t) {
  ctx.save(); k.sky(ctx); const u = (roll(t) * 130 + 620) % 1500, x = t > T.s.L9 - 0.3 ? lerp(1300, 300, go(t, T.s.L9 - 0.2, 3.4)) : t > T.s.L5 ? 1500 : 1290 - u, h0 = 74, h1 = 48;
  mat(ctx, 'soil', k.box(0, YG, W, H - YG)); mat(ctx, 'fill', [[0, YG - h0], [Math.max(0, x - 164), YG - h0], [Math.max(0, x - 104), YG - h1], [W, YG - h1], [W, YG], [0, YG]].filter((p, i) => true), { seed: 4 }); surface(ctx, [[0, YG - h0], [Math.max(0, x - 164), YG - h0], [Math.max(0, x - 104), YG - h1], [W + 5, YG - h1]], { grass: false }); ctx.strokeStyle = k.SURF; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, YG); ctx.lineTo(W, YG); ctx.stroke();
  k.roller(ctx, x, YG - h1, { w: -roll(t) * 2.1 }); tag(ctx, 860, 1462, 'compacted layer', 1 - ramp(t, T.s.L5 - 0.4, T.s.L5), { size: 32 }); ctx.restore();
}
function micro(ctx, t) {
  const a = goOut(t, T.s.L1 - 0.05) * (1 - ramp(t, T.s.L5 - 0.4, T.s.L5 - 0.1)); if (a < 0.01) return;
  const dense = go(t, T.c('L1', 0) + 0.4, 2.0) - go(t, T.s.L2 - 0.1, 0.6) + go(t, T.c('L3') - 0.2, 1.3) - go(t, T.s.L4, 1.0) * 0.85, damp = go(t, T.s.L3, 0.9), wt = go(t, T.s.L4, 1.1), q = 1 + 0.26 * (1 - clamp(dense)), jam = between(t, T.c('L2') - 0.1, T.s.L3);
  k.panel(ctx, PX, PY, PW, PH, a); ctx.save(); ctx.globalAlpha = a; ctx.beginPath(); ctx.roundRect(PX + 3, PY + 3, PW - 6, PH - 6, 33); ctx.clip(); if (wt > 0.01) { ctx.fillStyle = `rgba(127,184,242,${wt})`; ctx.fillRect(PX, PY, PW, PH); }
  const bot = PY + PH - 10, cx = PX + PW / 2; G.forEach((g, i) => { const n = Math.sin(i * 12.9) * 5 * (q - 1) * 4, x = cx + (g.x - cx) * (1 + (q - 1) * 0.35) + n + jam * 2.5 * Math.sin(S.amb * 34 + i), y = bot - (bot - g.y) * q; if (damp > 0.01) { ctx.strokeStyle = `rgba(43,123,224,${0.95 * damp})`; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(x, y, g.r + 2, 0, 6.2832); ctx.stroke(); } k.grain(ctx, x, y, g.r - 1, i); });
  ctx.restore(); const lab = (s, a0, b0) => tag(ctx, cx, PY + PH, s, between(t, a0, b0) * a, { size: 38 }); lab('air out', T.s.L1 + 0.8, T.s.L2); lab('too dry: grains jam', T.s.L2 + 0.2, T.s.L3); lab('<o>damp: dense</o>', T.c('L3'), T.s.L4); lab('<b>too wet: water in the way</b>', T.s.L4 + 0.3, T.s.L5);
  const p = between(t, T.s.L1 + 0.2, T.s.L2 - 0.2) + between(t, T.c('L3') - 0.2, T.s.L4 - 0.2); if (p > 0.01) for (const x of [cx - 230, cx, cx + 230]) k.big(ctx, x, PY - 6, x, PY + 84 + 6 * Math.sin(S.amb * 6), C.ink, p * a, { w: 11, head: 34 });
}
function chart(ctx, t) {
  const a = goOut(t, T.s.L5 - 0.15, 0.6); if (a < 0.01) return; const p = plot(ctx, { x: 190, y: 690, w: 720, h: 430, xr: [4, 22], yr: [1.5, 1.95], a, xt: [5, 10, 12, 15, 20], yt: [1.5, 1.6, 1.7, 1.8, 1.9], yg: [1.6, 1.7, 1.8, 1.9], xl: 'water content (%)', yl: 'dry density (t/m³)', yldx: 110, size: 30 });
  p.line(zav, goOut(t, T.s.L5 + 2.4, 0.9), { r: [15.7, 22], col: C.water, w: 5, dash: [14, 10] }); say(ctx, '<b>no air left</b>', p.X(16.9), p.Y(1.895), 28, goOut(t, T.s.L5 + 2.9) * a); const c = go(t, T.s.L5 + 0.7, 1.9); p.line(curve, c, { r: [5, 20.4], w: 9 }); [6, 9, 12, 15, 18].forEach((w, i) => p.dot(w, curve(w), 13, C.ink, goOut(t, T.s.L5 + 0.1 + i * 0.13)));
  const q = goOut(t, T.s.L6); if (q > 0.01) { p.line([[12, 1.5], [12, RD]], q, { col: C.ink, w: 4, dash: [12, 9] }); p.dot(12, RD, 19, C.eff, q); tag(ctx, p.X(12), p.Y(RD) - 56, '<o>peak at 12 %</o>', q * (1 - ramp(t, T.s.L7 - 0.2, T.s.L7)), { size: 36 }); }
  const f = between(t, T.s.L7, T.s.L8 - 0.05); say(ctx, `2.05 / 1.12 = <o>${RD.toFixed(2)} t/m³</o>`, 80, 574, 62, f * goOut(t, T.c('L7'))); if (f > 0.01) tag(ctx, p.X(12), p.Y(RD) - 56, `<o>${RD.toFixed(2)}</o>`, f * goOut(t, T.c('L7') + 0.8), { size: 42 });
  const l = goOut(t, T.s.L8 + 0.3); if (l > 0.01) { ctx.fillStyle = `rgba(78,154,74,${0.16 * l})`; ctx.fillRect(p.X(4), p.Y(RD), p.X(22) - p.X(4), p.Y(R95) - p.Y(RD)); p.line([[4, R95], [22, R95]], go(t, T.s.L8 + 0.3, 0.9), { col: k.GREEN, w: 6, dash: [16, 10] }); tag(ctx, p.X(18.9), p.Y(R95) + 40, `95 % = ${R95.toFixed(2)}`, l, { size: 32 }); say(ctx, `0.95 × ${RD2.toFixed(2)} = <o>${R95.toFixed(2)} t/m³</o>`, 80, 574, 56, between(t, T.s.L9 - 0.1, T.s.L10)); }
  const s = between(t, T.c('L9') - 0.1, T.s.L10 - 0.1); if (s > 0.01) { p.dot(9.2, SITE, 18, k.RED, s); tag(ctx, p.X(9.6), p.Y(SITE) + 46, 'site: 1.71 → roll again', s, { size: 32 }); }
  const z = goOut(t, T.s.L10); if (z > 0.01) { tag(ctx, p.X(7.0), p.Y(1.58), 'too dry', z, { size: 34 }); tag(ctx, p.X(18.6), p.Y(1.58), '<b>too wet</b>', z, { size: 34 }); tag(ctx, p.X(12), p.Y(1.655), '<o>just damp enough</o>', goOut(t, T.c('L10') - 0.1), { size: 38 }); }
}
function draw(ctx, t) { site(ctx, t); micro(ctx, t); chart(ctx, t); if (t < T.s.L1) { const a = 1 - ramp(t, T.s.L1 - 0.4, T.s.L1 - 0.1); for (let i = 0; i < 9; i++) { const f = (S.amb * 0.9 + i / 9) % 1; k.drop(ctx, 150 + (i * 97) % 760, 760 + f * 540, 13, a * Math.sin(Math.PI * f)); } } }
k.short({ dir: __dirname, T, chip: 'COMPACTION', init, draw, info: () => ({ dry_density: +RD.toFixed(3), target95: +R95.toFixed(3), zero_air_at_12: +zav(12).toFixed(3) }), heads: {
  L0: ['Why do builders <b>add water</b>', 'before they compact soil?'], L1: ['A roller squeezes', 'the <o>air out</o>.'], L2: ['Too dry:', 'the grains <o>jam</o>.'], L3: ['A little water', 'helps them <o>slide</o>.'], L4: ['Too much water', '<b>takes up the space</b>.'], L5: ['Test it in the lab:', 'a curve <o>with a peak</o>.'], L6: ['Here the peak is', 'at <o>12 % water</o>.'], L7: ['Take the water away:', 'the <o>dry density</o>.'], L8: ['On site, engineers often', 'ask for <o>95 %</o> of that.'], L9: ['Below it,', 'the <o>roller goes again</o>.'], L10: ['Not dry, not wet.', '<o>Just damp enough.</o>'] } });
