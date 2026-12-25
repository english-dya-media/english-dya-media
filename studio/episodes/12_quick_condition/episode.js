'use strict';
// Short 12 - Quick condition: upward seepage. Effective stress at depth z: s' = z (gamma' - i gamma_w); zero at ic = gamma' / gamma_w.
// The pit: average gradient along the wall, i = head / (down outside + up inside), the usual first estimate.
const k = require('../../lib/kit');
const { C, W, H, S, clamp, lerp, ramp, go, goOut, between, mat, box, say, tag, dim, rr, surface } = k;
const T = k.cues(__dirname), GSAT = 20, GW = 9.81, IC = (GSAT - GW) / GW, HEAD = 3, D1 = 4.5, D2 = 6, path_ = d => d + (d - HEAD), ig = d => HEAD / path_(d), F = d => IC / ig(d);
const BX = 330, BW = 440, Y0 = 960, Y1 = 1220, OV = 860, LS = Y1 - Y0; let G;                       // the sand box: sand from Y0 to Y1, overflow level OV
const ii = t => 0.62 * IC * go(t, T.c('L2', 0) + 0.3, 2.2) + 0.33 * IC * go(t, T.s.L3 + 0.2, 1.8) + 0.12 * IC * go(t, T.s.L4, 1.0);      // the gradient
const boil = t => go(t, T.c('L4') - 0.1, 1.4), ph = k.integ(t => 0.5 * ii(t), T.dur);
function init() { G = k.pack(BX + 6, Y0 - 240, BW - 12, 240 + LS - 8, 158, 11, 17, 5); const top = Math.min(...G.map(g => g.y - g.r)); G.forEach(g => { g.p = Math.sin(g.x * 7.3) * 3; g.f = clamp((Y1 - g.y) / LS); }); G.top = top; }
function lab(ctx, t, a) {
  const i = ii(t), b = boil(t), lv = OV - i * LS; ctx.save(); ctx.globalAlpha = a;
  ctx.fillStyle = '#B9DBF8'; ctx.fillRect(120, lv, 110, 1300 - lv); ctx.fillRect(120, 1246, 250, 54); ctx.fillRect(BX, OV, BW, 1300 - OV);
  for (let j = 0; j < 6; j++) k.flow(ctx, [[BX + 45 + j * 70, 1290], [BX + 45 + j * 70, OV + 20]], ramp(i, 0.05, 0.3), { v: 0, ph: ph(t) + j * 0.17, n: 3, l: 46, w: 6 });
  ctx.save(); ctx.beginPath(); ctx.rect(BX, OV - 60, BW, Y1 - OV + 60); ctx.clip(); G.forEach((g, q) => { const up = b * (26 + 62 * g.f), w = b * 9; k.grain(ctx, g.x + w * Math.sin(S.amb * 5 + g.p * 3), g.y - up + w * Math.cos(S.amb * 6 + g.p * 5), g.r, q); }); ctx.restore();
  ctx.fillStyle = '#7D8A96'; for (let x = BX + 8; x < BX + BW - 6; x += 26) ctx.fillRect(x, Y1 + 2, 14, 10);
  const sink = b * 150, wy = Math.min(G.top + 8, Y0 + 10) + sink; ctx.save(); ctx.translate(BX + BW / 2, wy); ctx.rotate(0.2 * b); k.block(ctx, 0, 0, 150, 92, 'weight', { size: 32 }); ctx.restore(); if (b > 0.05) { ctx.save(); ctx.beginPath(); ctx.rect(BX, OV - 60, BW, Y1 - OV + 60); ctx.clip(); G.filter((g, q) => q % 2 === 0 && Math.abs(g.x - BX - BW / 2) < 130 && g.y < Y0 + 150).forEach((g, q) => { ctx.globalAlpha = a * b; k.grain(ctx, g.x + 9 * Math.sin(S.amb * 5 + g.p), g.y - 30 * b, g.r, q); }); ctx.restore(); }
  ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(120, 560); ctx.lineTo(120, 1300); ctx.lineTo(BX + BW, 1300); ctx.lineTo(BX + BW, OV - 30); ctx.moveTo(230, 560); ctx.lineTo(230, 1246); ctx.lineTo(BX, 1246); ctx.lineTo(BX, OV - 30); ctx.stroke();
  const d = ramp(i, 0.08, 0.3); if (d > 0.01) { ctx.save(); ctx.globalAlpha *= d; ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.moveTo(230, lv); ctx.lineTo(300, lv); ctx.moveTo(240, OV); ctx.lineTo(BX, OV); ctx.stroke(); ctx.restore(); dim(ctx, 276, lv, 276, OV, '', d, { col: C.waterDeep }); }
  // what is left of the contact force between the grains
  const s = clamp(1 - i / IC), sx = 850; rr(ctx, sx, Y0, 52, LS, 8, '#EFE9DC', 4); ctx.fillStyle = C.eff; ctx.fillRect(sx + 3, Y1 - 3 - (LS - 6) * s, 46, (LS - 6) * s); say(ctx, '<m>σ′</m>', sx + 26, Y0 - 24, 44, 1, { align: 'center', color: C.eff }); say(ctx, 'grain', sx + 26, Y1 + 40, 27, 1, { align: 'center', color: C.soft }); say(ctx, 'contact', sx + 26, Y1 + 72, 27, 1, { align: 'center', color: C.soft });
  ctx.restore();
}
const YG = 850, M = 78, XL = 330, XR = 800;
function pit(ctx, t, a) {
  const d = lerp(D1, D2, go(t, T.c('L10') - 0.2, 1.4)), yb = YG + HEAD * M, yt = YG + d * M; ctx.save(); ctx.globalAlpha = a; k.sky(ctx);
  mat(ctx, 'sand', [[0, YG], [XL, YG], [XL, yb], [XR, yb], [XR, YG], [W, YG], [W, H], [0, H]]); k.wet(ctx, [[0, YG + 6], [XL, YG + 6], [XL, yb], [XR, yb], [XR, YG + 6], [W, YG + 6], [W, H], [0, H]], 0.34);
  surface(ctx, [[-10, YG], [XL - 20, YG]], { seed: 3 }); surface(ctx, [[XR + 20, YG], [W + 10, YG]], { seed: 4 }); surface(ctx, [[XL, yb], [XR, yb]], { grass: false }); k.wtMark(ctx, 120, YG + 8); k.wtMark(ctx, (XL + XR) / 2 + 130, yb + 4);
  for (const [x, q] of [[XL, 1], [XR, -1]]) for (const o of [26, 74]) k.flow(ctx, [[x - q * (o + 14), YG + 40], [x - q * (o + 8), yt - 20], [x - q * o * 0.6, yt + o * 0.7], [x + q * o * 0.6, yt + o * 0.7], [x + q * (o + 8), yt - 20], [x + q * (o + 14), yb + 12]], 1, { v: 0.16, n: 6, l: 40, w: 6 });
  for (const x of [XL, XR]) rr(ctx, x - 10, YG - 40, 20, yt - YG + 40, 3, k.STEEL, 3);
  k.house(ctx, 960, YG, { k: 0.8 });
  const e = goOut(t, T.s.L8 - 0.05); dim(ctx, XL + 120, YG, XL + 120, yb, '<b>3 m</b>', e, { size: 36, col: C.waterDeep }); if (e > 0.01) { ctx.save(); ctx.globalAlpha *= e; ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.moveTo(XL + 14, YG + 4); ctx.lineTo(XL + 170, YG + 4); ctx.stroke(); ctx.restore(); }
  const p = goOut(t, T.c('L8') - 0.1); dim(ctx, XL - 170, YG + 6, XL - 170, yt, `${d.toFixed(1)} m`, p, { size: 32 }); dim(ctx, XL + 190, yb, XL + 190, yt, `${(d - HEAD).toFixed(1)} m`, p, { size: 32, dx: 70 });
  const l = path_(d); say(ctx, `<m>i</m> = 3 m / ${l.toFixed(0)} m = <b>${ig(d).toFixed(2)}</b>`, 80, 580, 54, goOut(t, T.c('L8') + 0.5)); say(ctx, `<m>F</m> = <m>i</m><s>c</s> / <m>i</m> = ${IC.toFixed(2)} / ${ig(d).toFixed(2)} = <o>${F(d).toFixed(1)}</o>`, 80, 664, 54, goOut(t, T.s.L9 + 0.3)); tag(ctx, 565, 1440, 'average gradient along the wall: a first estimate', p, { size: 29 });
  ctx.restore();
}
function draw(ctx, t) {
  k.sky(ctx); ctx.fillStyle = '#E4D9C4'; ctx.fillRect(0, 1406, W, H); ctx.fillStyle = '#8C6B3A'; ctx.fillRect(0, 1403, W, 10); const p = go(t, T.s.L7 - 0.3, 0.6); if (p < 1) { ctx.save(); ctx.translate(0, 100); lab(ctx, t, 1); ctx.restore(); } if (p > 0) pit(ctx, t, p);
  const f = between(t, T.s.L5 + 0.1, T.s.L7 - 0.3); if (f > 0.01) { ctx.save(); ctx.globalAlpha = f; k.panel(ctx, 262, 560, 660, 210, 1); say(ctx, '<m>i</m><s>c</s> = <o><m>γ</m>′</o> / <b><m>γ</m><s>w</s></b>', 592, 646, 62, 1, { align: 'center' }); say(ctx, `(20 − 9.81) / 9.81 = <o>${IC.toFixed(2)}</o>`, 592, 730, 48, goOut(t, T.s.L6 + 0.1), { align: 'center' }); ctx.restore(); }
}
k.short({ dir: __dirname, T, chip: 'QUICK CONDITION', init, draw, info: () => ({ i_critical: +IC.toFixed(3), i_pit: ig(D1), F_pit: +F(D1).toFixed(2), i_deeper: +ig(D2).toFixed(3), F_deeper: +F(D2).toFixed(2) }), heads: {
  L0: ['Can <b>water</b> make', 'sand <o>float</o>?'], L1: ['Sand carries weight:', 'its <o>grains press</o> together.'], L2: ['Let <b>water rise</b> through it.', 'It pushes every grain up.'], L3: ['Steeper gradient:', 'the <o>grains press less</o>.'], L4: ['At the critical gradient', 'the <o>sand boils</o>.'], L5: ['The limit: <o>buoyant weight</o>', 'over <b>water weight</b>.'], L6: ['For <m>γ</m><s>sat</s> = 20 kN/m³', "it's <o>about 1</o>."], L7: ['A pit below the water', 'table: <b>water rises</b> into it.'], L8: ['<b>3 m of head</b> over', '6 m of path.'], L9: ['So the factor of safety', 'is <o>about 2</o>.'], L10: ['Want more? Make the', '<o>path longer</o>.'] } });
