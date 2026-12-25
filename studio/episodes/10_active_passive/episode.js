'use strict';
// Short 10 - Active and passive earth pressure (Rankine): smooth vertical wall, level ground, dry sand, c' = 0.
//   Ka = tan2(45 - phi/2), Kp = tan2(45 + phi/2) = 1 / Ka; thrust P = 0.5 K gamma H2 per metre of wall.
//   The failure planes stand at 45 + phi/2 (active) and 45 - phi/2 (passive) to the horizontal.
const k = require('../../lib/kit');
const { C, W, H, S, clamp, lerp, ramp, go, goOut, between, mat, surface, press, big, say, tag, dim, arrow } = k;
const T = k.cues(__dirname), RAD = Math.PI / 180;
const PHI = 30, GAM = 18, HW = 4, KA = Math.tan((45 - PHI / 2) * RAD) ** 2, KP = Math.tan((45 + PHI / 2) * RAD) ** 2, PA = 0.5 * KA * GAM * HW * HW, PP = 0.5 * KP * GAM * HW * HW;
const X0 = 270, YG = 880, YB = 1280, TA = Math.tan((45 + PHI / 2) * RAD), TP = Math.tan((45 - PHI / 2) * RAD), HP = YB - YG, KPX = 1.62;   // wall face, ground levels; KPX = px per kPa

function wall(t) {                                                             // sideways movement of the wall in px (- away from the sand)
  const a = go(t, T.c('L2', 0) + 0.2, 1.5) - go(t, T.s.L4 - 0.1, 0.6), p = go(t, T.c('L4', 0) + 0.7, 2.0) - go(t, T.s.L6 - 0.1, 0.8), h = Math.sin(clamp(t / 3.2) * 6.2832) * 9 * (1 - ramp(t, T.s.L1 - 0.4, T.s.L1));
  const a7 = go(t, T.s.L7, 0.8) - go(t, T.s.L8 - 0.2, 0.6), p8 = go(t, T.s.L8 + 0.4, 0.9) - go(t, T.s.L10 - 0.3, 0.6);
  return { d: -26 * (a + a7) + 44 * (p + p8) + h, act: a + a7 > 0.001 || t < T.c('L4', 0) + 0.65 || (t >= T.s.L6 + 0.6 && t < T.s.L8 + 0.35) };
}
function site(ctx, t) {
  const { d, act } = wall(t), tn = act ? TA : TP, w = HP / tn, dy = act ? -d * tn : -d * tn, xw = X0 + d;
  k.sky(ctx);
  const wedge = [[X0, YB], [X0 + w, YG], [X0, YG]].map(([x, y]) => [x + d, y + dy]);
  mat(ctx, 'sand', [[X0 - 60, YB + 2], [X0, YB], [X0 + w, YG], [W, YG], [W, H], [X0 - 60, H]], {});
  surface(ctx, [[X0 + w, YG], [W + 10, YG]], { seed: 3 });
  const hot = act ? between(t, T.c('L2') - 0.1, T.s.L4) + between(t, T.s.L7, T.s.L8) : between(t, T.c('L4') - 0.1, T.s.L6 - 0.1) + between(t, T.s.L8 + 0.4, T.s.L10);
  mat(ctx, 'sand', wedge, { dx: d, dy, tint: `rgba(221,78,14,${(0.2 * clamp(hot)).toFixed(3)})` });
  if (Math.abs(d) > 2 || hot > 0.05) { ctx.save(); ctx.strokeStyle = k.SURF; ctx.lineWidth = 5; ctx.setLineDash([16, 12]); ctx.globalAlpha = clamp(hot + 0.3); ctx.beginPath(); ctx.moveTo(X0, YB); ctx.lineTo(X0 + w, YG); ctx.stroke(); ctx.restore(); }
  surface(ctx, [[xw, YG + dy], [X0 + w + d, YG + dy]], { seed: 4 });
  mat(ctx, 'sand', [[0, YB], [X0 + 30, YB], [X0 + 30, H], [0, H]], {}); surface(ctx, [[-10, YB], [X0 - 30, YB]], { seed: 6 });
  k.rr(ctx, xw - 34, YG - 26, 34, HP + 26 + 46, 4, k.CONC, 5);                   // the wall
}
function draw(ctx, t) {
  site(ctx, t); const { d } = wall(t), xw = X0 + d, up = (a, b) => between(t, a, b);
  // hook: hold back or push in
  const h = 1 - ramp(t, T.s.L1 - 0.4, T.s.L1 - 0.1); if (h > 0) { big(ctx, xw + 150, 1120, xw + 20, 1120, C.eff, h * ramp(t, -0.5, 0)); big(ctx, xw - 235, 1120, xw - 48, 1120, C.ink, h * ramp(t, -0.5, 0)); tag(ctx, xw + 250, 1120, 'sand pushes', h, { size: 34 }); tag(ctx, 150, 1046, 'you push', h, { size: 34 }); }
  press(ctx, xw, YG, YB, 0, 0.5 * GAM * HW * KPX, 1, C.eff, up(T.c('L1') - 0.1, T.c('L2') + 0.6), { n: 5 });
  // active, then passive, drawn to the same scale
  press(ctx, xw, YG, YB, 0, KA * GAM * HW * KPX, 1, C.eff, up(T.s.L3 + 0.1, T.s.L4) + up(T.s.L7 + 0.6, T.s.L8), { n: 4, fill: 0.5 });
  tag(ctx, xw + 175, YB - 60, '<o>active</o>', up(T.s.L3 + 1.2, T.s.L4), { size: 40 });
  press(ctx, xw, YG, YB, 0, KP * GAM * HW * KPX, 1, C.eff, up(T.s.L5 + 0.1, T.s.L6) + up(T.s.L8 + 0.8, T.s.L10), { n: 5, fill: 0.34 });
  tag(ctx, xw + 520, YB - 60, '<o>passive</o>', up(T.s.L5 + 1.4, T.s.L6), { size: 40 });
  big(ctx, xw - 190, 980, xw - 46, 980, C.ink, up(T.c('L4', 0) + 0.3, T.s.L6 - 0.2) + up(T.s.L8 + 0.4, T.s.L10));
  big(ctx, xw - 46, 980, xw - 150, 980, C.soft, up(T.c('L2', 0) + 0.1, T.s.L4 - 0.1), { w: 9, head: 28 });
  // the example
  const e = up(T.s.L6 - 0.05, T.s.L10); dim(ctx, 118, YG, 118, YB, '4 m', e, { size: 36, dy: 70 }); tag(ctx, 690, 1360, "dry sand: <o><m>φ</m>′ = 30°</o>, <m>γ</m> = 18 kN/m³, <m>c</m>′ = 0", up(T.c('L6') - 0.2, T.s.L10), { size: 31 }); tag(ctx, 690, 1428, 'smooth vertical wall, level ground', up(T.c('L6') + 0.2, T.s.L10), { size: 28 });
  const row = (y, name, K, P, t0, t1) => { const a = goOut(t, t0) * (1 - ramp(t, T.s.L10 - 0.4, T.s.L10 - 0.1)); if (a < 0.01) return; say(ctx, name, 80, y, 40, a); say(ctx, `<m>K</m> = ${K}`, 300, y, 40, a, { color: C.soft }); const p = go(t, t1, 1.0); k.bar(ctx, 80, y + 24, 58, [[P * p, C.eff, '']], 1.42, a); say(ctx, `<o>${Math.round(P * p)} kN/m</o>`, 80 + P * p * 1.42 + 22, y + 68, 46, a * ramp(p, 0.05, 0.2)); };
  row(560, 'active', '1/3', PA, T.s.L7 + 0.2, T.c('L7') + 0.1); row(692, 'passive', '3', PP, T.s.L8 + 0.2, T.c('L8') + 0.1);
  k.badge(ctx, 860, 540, '× 9', ramp(t, T.c('L9') - 0.1, T.c('L9') + 0.4) * (1 - ramp(t, T.s.L10 - 0.4, T.s.L10 - 0.1)), { size: 64 });
  // takeaway: the soil in front of the toe
  const z = go(t, T.s.L10 - 0.2, 0.8); if (z > 0.01) {
    ctx.save(); ctx.globalAlpha = z; k.sky(ctx); const g = 1180, xf = 500;
    mat(ctx, 'sand', [[xf, 800], [W, 800], [W, H], [0, H], [0, g], [xf - 60, g], [xf - 60, 1400], [xf, 1400]], {}); mat(ctx, 'sand', [[xf - 60, g], [xf, g], [xf, 1420], [xf - 60, 1420]], {});
    surface(ctx, [[xf, 800], [W + 10, 800]], { seed: 3 }); surface(ctx, [[-10, g], [xf - 34, g]], { seed: 6 }); k.rr(ctx, xf - 34, 774, 34, 640, 4, k.CONC, 5);
    press(ctx, xf, 800, 1400, 0, 150, 1, C.eff, 1, { n: 5, fill: 0.3 }); press(ctx, xf - 34, g, 1400, 0, 250, -1, C.grass2, goOut(t, T.s.L10 + 0.5), { n: 3, fill: 0.3, w: 6 });
    tag(ctx, 250, 1450, 'soil in front pushes back', goOut(t, T.s.L10 + 0.8), { size: 32 }); const x = goOut(t, T.c('L10') - 0.1); k.excavator(ctx, 190, g, { k: 1.05, boom: 0.35, stick: 1.35, a: x });
    if (x > 0.02) { ctx.strokeStyle = k.RED; ctx.lineWidth = 20; ctx.lineCap = 'round'; ctx.globalAlpha = x; ctx.beginPath(); ctx.moveTo(110, g - 180); ctx.lineTo(300, g - 10); ctx.moveTo(300, g - 180); ctx.lineTo(110, g - 10); ctx.stroke(); } ctx.restore();
  }
}
k.short({ dir: __dirname, T, chip: 'EARTH PRESSURE', draw, info: () => ({ Ka: +KA.toFixed(4), Kp: +KP.toFixed(4), Pa_kN_per_m: +PA.toFixed(1), Pp_kN_per_m: +PP.toFixed(1), ratio: +(PP / PA).toFixed(2), wedge_width_active_m: +(HW / TA).toFixed(2), wedge_width_passive_m: +(HW / TP).toFixed(2) }), heads: {
  L0: ['Why is soil easier to <o>hold</o>', '<o>back</o> than to <o>push into</o>?'], L1: ['Sand behind a wall', '<o>leans on it</o>.'], L2: ['Let the wall give way:', 'a <o>small wedge</o> slides down.'], L3: ['The push drops to its', 'lowest value: <o>active</o>.'],
  L4: ['Force the wall into the sand:', 'a <o>bigger wedge</o> must rise.'], L5: ['Resistance climbs to its', 'highest value: <o>passive</o>.'], L6: ['A 4 m wall and dry sand', 'with <o><m>φ</m>′ = 30°</o>.'], L7: ['Active: <o>one third</o> of', 'the vertical stress.'], L8: ['Passive: <o>three times</o>', 'the vertical stress.'], L9: ['Same sand, same wall:', '<o>nine times more</o>.'], L10: ['Soil in front of a wall is', 'precious. <o>Never dig it away.</o>'] } });
