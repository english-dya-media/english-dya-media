'use strict';
// Short 11 - Darcy's law: v = k i, with v the flow through a unit area (the water between the grains moves faster, v / n).
const k = require('../../lib/kit');
const { C, W, H, S, clamp, lerp, ramp, go, goOut, between, mat, box, say, tag, dim, rr } = k;
const T = k.cues(__dirname), KS = 1e-4, KC = 1e-9, I = 0.5, VS = KS * I * 86400, VC = KC * I * 31557600 * 1000, RATIO = KS / KC;   // m/day, litres/year per m2
const XA = 316, XB = 796, YT0 = 1250, YT1 = 1380, YR = 1180, LEN = XB - XA, YBASE = 1420;
const drop = t => lerp(120, 240, go(t, T.s.L3, 1.0)), clayAt = t => go(t, T.s.L7 - 0.1, 0.9);       // difference in level (px); 240 px over 480 px = one half
const ph = k.integ(t => drop(t) / 240 * 0.34 * lerp(1, 0.035, clayAt(t)), T.dur);
function tank(ctx, x, w, y0, lev) { ctx.fillStyle = '#B9DBF8'; ctx.fillRect(x, lev, w, YBASE - lev); ctx.strokeStyle = C.water; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x, lev + 3 * Math.sin(S.amb * 2)); ctx.quadraticCurveTo(x + w / 2, lev - 3 * Math.sin(S.amb * 2), x + w, lev + 3 * Math.sin(S.amb * 2 + 1)); ctx.stroke(); ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, YBASE); ctx.lineTo(x + w, YBASE); ctx.lineTo(x + w, y0); ctx.stroke(); }
function draw(ctx, t) {
  k.sky(ctx); ctx.fillStyle = '#E4D9C4'; ctx.fillRect(0, YBASE + 6, W, H); ctx.fillStyle = '#8C6B3A'; ctx.fillRect(0, YBASE + 3, W, 12);
  const lv = YR - drop(t), c = clayAt(t), up = (a, b, d) => between(t, a, b, d);
  tank(ctx, 126, 180, 880, lv); tank(ctx, 806, 150, 1110, YR);
  rr(ctx, XA - 14, YT0 - 8, LEN + 28, YT1 - YT0 + 16, 6, '#B9DBF8', 0); mat(ctx, 'sand', box(XA, YT0, LEN, YT1 - YT0)); if (c > 0) mat(ctx, 'clay', box(XA, YT0, LEN, YT1 - YT0), { a: c });
  ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(XA - 14, YT0 - 8); ctx.lineTo(XB + 14, YT0 - 8); ctx.moveTo(XA - 14, YT1 + 8); ctx.lineTo(XB + 14, YT1 + 8); ctx.stroke();
  for (let j = 0; j < 3; j++) k.flow(ctx, [[XA - 60, YT0 + 28 + j * 37], [XB + 60, YT0 + 28 + j * 37]], 1, { v: 0, ph: ph(t) + j * 0.13, n: 5, l: 44, w: 6 });
  tag(ctx, (XA + XB) / 2, YT0 + 65, 'sand', up(T.s.L1 + 0.5, T.s.L3), { size: 36 }); tag(ctx, (XA + XB) / 2, YT0 + 65, c > 0.5 ? 'clay' : 'sand', goOut(t, T.s.L6) * (c > 0.5 ? c * 2 - 1 : 1 - 2 * c), { size: 36 });
  // difference in level and length
  const g = goOut(t, T.c('L2') - 0.1); if (g > 0.01) { ctx.save(); ctx.globalAlpha = g; ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3.5; ctx.setLineDash([12, 9]); ctx.beginPath(); ctx.moveTo(306, lv); ctx.lineTo(700, lv); ctx.moveTo(560, YR); ctx.lineTo(806, YR); ctx.stroke(); ctx.restore(); dim(ctx, 640, lv, 640, YR, '<b>drop Δ<m>h</m></b>', g, { col: C.waterDeep, size: 32, dx: 110 }); dim(ctx, XA, YT1 + 62, XB, YT1 + 62, 'length <m>L</m>', g, { size: 32 }); }
  say(ctx, 'gradient <m>i</m> = <b>Δ<m>h</m></b> / <m>L</m>', 80, 590, 52, up(T.c('L2') + 1.0, T.s.L4), { maxWidth: 860 });
  k.badge(ctx, 700, 590, '× 2', ramp(t, T.c('L3') - 0.1, T.c('L3') + 0.35) * (1 - ramp(t, T.s.L4 - 0.3, T.s.L4)), { size: 56, bg: C.water });
  const f = up(T.s.L4 + 0.1, T.s.L5); if (f > 0.01) { const r = say(ctx, '<m>v</m><p> = </p><m>k</m><p> · </p><m>i</m>', 510, 610, 110, f, { align: 'center' }); [['flow velocity', 0], ['permeability', 2], ['gradient', 4]].forEach(([s, j], q) => { const g_ = r.segs[j]; say(ctx, s, r.x0 + g_.x + g_.w / 2 + (q - 1) * 96, 676, 32, f * goOut(t, T.c('L4') + q * 0.35), { align: 'center', color: C.soft }); }); }
  // the example
  tag(ctx, 640, 590, '<m>i</m> = 0.5, through 1 m² of soil', up(T.s.L5 + 0.2, T.s.L6), { size: 42 });
  const e = 1 - ramp(t, T.s.L9 - 0.3, T.s.L9 - 0.05), row = (y, name, kk, val, t0, t1) => { const a = goOut(t, t0) * e; say(ctx, `<g>${name}</g>  <m>k</m> = ${kk} m/s`, 80, y, 36, a); say(ctx, val, 80, y + 72, 66, a * goOut(t, t1)); };
  row(575, 'sand', '10⁻⁴', `<b>${VS.toFixed(1)} m³ a day</b>`, T.s.L6 - 0.05, T.c('L6') - 0.05); row(727, 'clay', '10⁻⁹', `<b>${Math.round(VC)} litres a year</b>`, T.s.L7 - 0.05, T.c('L7') - 0.05);
  k.badge(ctx, 770, 668, '÷ 100,000', ramp(t, T.s.L8 + 0.4, T.s.L8 + 0.9) * e, { size: 44 });
  // the range of permeability
  const q = goOut(t, T.s.L9 - 0.05); if (q > 0.01) {
    const x0 = 90, x1 = 930, y = 670, X = p => x0 + (x1 - x0) * -p / 11; ctx.save(); ctx.globalAlpha = q;
    for (const [a, b, col, s] of [[0, -2, '#B9B2A3', 'gravel'], [-2, -5, '#E6CA96', 'sand'], [-5, -9, '#CDBB97', 'silt'], [-9, -11, '#A5917C', 'clay']]) { const p = go(t, T.s.L9 - a * 0.13, 0.5); ctx.fillStyle = col; ctx.fillRect(X(a), y, (X(b) - X(a)) * p, 74); say(ctx, s, (X(a) + X(b)) / 2, y + 49, 34, p, { align: 'center' }); }
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.strokeRect(x0, y, x1 - x0, 74); for (const [p, s] of [[0, '1'], [-2, '10⁻²'], [-5, '10⁻⁵'], [-9, '10⁻⁹'], [-11, '10⁻¹¹']]) say(ctx, s, X(p), y + 112, 27, 1, { align: p ? (p === -11 ? 'right' : 'center') : 'left', color: C.soft, font: 'TS' }); say(ctx, 'typical permeability <m>k</m>, m/s', x0, y - 22, 30, 1, { color: C.soft }); ctx.restore();
  }
}
k.short({ dir: __dirname, T, chip: "DARCY'S LAW", draw, info: () => ({ sand_m3_per_day_per_m2: +VS.toFixed(2), clay_litres_per_year_per_m2: +VC.toFixed(1), ratio: RATIO }), heads: {
  L0: ['How fast does water', 'move <o>through soil</o>?'], L1: ['A tube of sand between', 'two <b>tanks of water</b>.'], L2: ['The higher tank', 'pushes water through.'], L3: ['Double the drop, and', 'the <b>flow doubles</b>.'], L4: ["That's <b>Darcy's law</b>:"], L5: ['Take a gradient', 'of <o>one half</o>.'], L6: ['Clean sand lets through', '<b>4.3 m³ a day</b>.'], L7: ['Clay, same gradient:', '<b>16 litres a year</b>.'], L8: ['That is <o>100,000 times</o>', 'less.'], L9: ['Few properties in', 'engineering <o>vary that much</o>.'], L10: ['<o>Sand</o> drains in minutes.', '<o>Clay</o> takes years.'] } });
