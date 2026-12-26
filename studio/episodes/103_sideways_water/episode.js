'use strict';
// Short 103 - Layered soil: sand 1e-4 m/s, clay films 1e-8 m/s, 95 / 5 %. kh = 0.95e-4, kv = 1 / (0.95/1e-4 + 0.05/1e-8) = 2.0e-7, ratio 476.
const k = require('../../lib/kit'); const { C, W, H, S, clamp, lerp, say, tag, badge, dim, stroke, al, rr } = k; const T = k.cues(__dirname), { on, g, o, past, A } = k.fx(T);
const YG = 760, NB = 7, BH = 118, FH = 12; const kh = 0.95e-4 + 0.05e-8, kv = 1 / (0.95 / 1e-4 + 0.05 / 1e-8);
function draw(ctx, t) {
  k.sky(ctx); k.mat(ctx, 'sand', k.box(-10, YG, W + 20, H)); const films = past('L2.1-.1') || !past('L1-.1') ? 1 : 1; for (let i = 1; i <= NB; i++) { const y = YG + i * BH; k.mat(ctx, 'clay', k.box(-10, y - FH / 2, W + 20, FH)); stroke(ctx, [[-10, y - FH / 2], [W + 10, y - FH / 2]], 'rgba(50,40,34,.75)', 4); stroke(ctx, [[-10, y + FH / 2], [W + 10, y + FH / 2]], 'rgba(50,40,34,.75)', 4); }
  k.surface(ctx, [[-10, YG], [W + 10, YG]], {});
  // question arrows
  const q = on('L0.0+.3', 'L1-.1'); k.big(ctx, 540, YG + 150, 540, YG + 420, C.water, q * o('L0.1-.1'), { w: 30, head: 80 }); k.big(ctx, 540, YG + 150, 830, YG + 150, C.water, q * o('L0.1+.5'), { w: 30, head: 80 }); badge(ctx, 540, YG + 150, '?', q, { size: 60 });
  // close-up of the layers
  const z = on('L1.1-.1', 'L3-.1'); if (z > 0.01) k.lens(ctx, 540, YG + 420, 330, z, () => { k.mat(ctx, 'sand', k.box(150, YG, 800, 900)); for (const y of [YG + 270, YG + 470, YG + 670]) { k.mat(ctx, 'clay', k.box(150, y - 26, 800, 52)); stroke(ctx, [[150, y - 26], [950, y - 26]], C.ink, 5); stroke(ctx, [[150, y + 26], [950, y + 26]], C.ink, 5); } }, { to: [540, YG + 420] });
  badge(ctx, 540, YG + 370, 'sand', on('L2-.1', 'L3-.1'), { size: 48 }); badge(ctx, 540, YG + 470, 'clay', on('L2.1-.1', 'L3-.1'), { size: 40, bg: k.STEEL });
  // drops going down, stopped at each film
  const dn = on('L3-.1', 'L5-.1') + on('L8-.1', 'L9-.1'); if (dn > 0.01) al(ctx, dn, () => { const t0 = past('L8-.1') ? A('L8-.1') : A('L3-.1'); for (let j = 0; j < 5; j++) { const x = 190 + j * 175; let u = Math.max(0, (t - t0) * 0.62 - j * 0.12), n = Math.floor(u), f = u - n; n = Math.min(n, NB - 1); f = u >= NB ? 1 : f; const y = YG + 24 + n * BH + (BH - 34) * Math.min(1, f / 0.35); k.drop(ctx, x, y, 24, 1); } });
  for (let i = 1; i <= NB; i++) k.big(ctx, 1010, YG + i * BH, 930, YG + i * BH, k.RED, on(`L4-.1+${(0.12 * i).toFixed(2)}`.replace('-.1+', '+'), 'L5-.1'), { w: 12, head: 34 });
  // sideways
  const sw = on('L5-.1', 'L6-.1') + on('L7-.1', 'L8-.1'); if (sw > 0.01) for (let i = 0; i < NB; i++) k.flow(ctx, [[-20, YG + (i + 0.52) * BH], [W + 20, YG + (i + 0.52) * BH]], sw, { n: 9, r: 11, phase: (t * 0.55 + i * 0.13) });
  if (sw > 0.01) k.big(ctx, 180, YG + 2.52 * BH, 900, YG + 2.52 * BH, C.water, sw, { w: 28, head: 78 });
  badge(ctx, 540, YG + 1.5 * BH, 'free way', on('L5.1-.1', 'L6-.1'), { size: 48, bg: k.GREEN });
  // numbers
  const m = on('L6-.1', 'L7-.1'); if (m > 0.01) { k.panel(ctx, 90, YG + 470, 900, 330, m); al(ctx, m, () => { const u = 780 * g('L6-.1', 1.2), v = 780 * 0.05 * g('L6.1-.1', 0.6); rr(ctx, 150, YG + 560, u * 0.95, 90, 0, '#E3CC92', 6); if (v > 1) rr(ctx, 150 + 741, YG + 560, v, 90, 0, '#8C7A6C', 6); }); say(ctx, '95 % sand', 150, YG + 730, 46, m); say(ctx, '5 % clay', 930, YG + 730, 46, o('L6.1-.1') * m, { align: 'right' }); }
  const p = on('L7-.1', 'L9-.1'); if (p > 0.01) { k.panel(ctx, 90, YG + 470, 900, 370, p); say(ctx, 'sideways', 150, YG + 560, 44, p); say(ctx, 'down', 150, YG + 716, 44, p); rr(ctx, 150, YG + 586, Math.max(2, 780 * g('L7-.1', 1.2)), 56, 10, C.water, 5); if (past('L8-.1')) { rr(ctx, 150, YG + 742, 7, 56, 2, k.RED, 3); say(ctx, '1 / 500', 190, YG + 788, 48, o('L8.1-.1'), { color: k.RED }); } }
  // leak: the layer comes out on a slope
  const lk = on('L9-.1', 'e10+3'); if (lk > 0.01) al(ctx, lk, () => { const y = YG + 1.52 * BH, X0 = 700, X1 = 1100, Y1 = YG + 2.45 * BH, xw = X0 + (X1 - X0) * (y - YG) / (Y1 - YG); ctx.save(); k.poly(ctx, [[X0, YG], [X1, Y1], [X1, YG - 200], [X0, YG - 200]]); ctx.clip(); k.sky(ctx); ctx.restore(); k.surface(ctx, [[X0 - 30, YG], [X0, YG], [X1, Y1]], {}); k.disc(ctx, 190, y, 44, k.STEEL); k.disc(ctx, 190, y, 28, C.water); k.big(ctx, 260, y, xw - 24, y, C.water, g('L9-.1', 1.4), { w: 26, head: 74 }); if (past('L9.0+.7')) { stroke(ctx, [[xw - 20, y - 14], [xw + 60, y + 34], [X1, Y1 - 12]], 'rgba(24,104,214,.7)', 22, { a: g('L9.0+.7', 0.8) }); } k.house(ctx, 190, YG, {}); });
  badge(ctx, 190, YG + 2.6 * BH, 'leak', on('L9.1-.1', 'L10-.1'), { size: 44, bg: k.RED }); badge(ctx, 900, YG + 10, 'wet spot', on('L9.0+.7', 'L10-.1'), { size: 44 });
  const e = on('L10-.1', 'e10+3'); badge(ctx, 540, YG + 3.6 * BH, 'sideways: fast', e, { size: 50, bg: k.GREEN }); badge(ctx, 540, YG + 4.6 * BH, 'down: slow', o('L10.1-.1'), { size: 50, bg: k.RED });
}
k.short({ dir: __dirname, T, brand: true, chip: 'WATER IN LAYERED SOIL', draw, info: () => ({ kh, kv, ratio: (kh / kv).toFixed(0) }), heads: {
  L0: ['Which way does water go:', '<o>down, or sideways?</o>'], L1: ['Look closely:', '<o>thin layers</o>'], L2: ['Bands of sand,', '<o>and films of clay</o>'], L3: ['On the way down:', '<o>across every film</o>'], L4: ['Each one is thin,', '<o>each one holds it up</o>.'], L5: ['Sideways:', '<o>nothing in the way</o>'], L6: ["Let's take 95 % sand", '<o>and 5 % clay</o>.'], L7: ['Sideways: almost', '<o>as fast as in sand</o>'], L8: ['Downward:', '<o>500 times slower</o>'], L9: ['So the wet spot can be', '<o>far away from the leak</o>.'], L10: ['Test both directions.', '<o>The ground knows.</o>'] } });
