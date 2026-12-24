'use strict';
// Concept figure: the inverse velocity method. Facts used (checked on the web, 24 Dec 2026):
//   T. Fukuzono, "A method to predict the time of slope failure caused by rainfall using the inverse number of velocity of
//     surface displacement", Landslides (J. Japan Landslide Society) 22(2), 8-13, 1985 (J-STAGE, with its English abstract; the
//     GEOLIS record of the Geological Survey of Japan), and "A new method for predicting the failure time of a slope", Proc. 4th
//     Int. Conf. and Field Workshop on Landslides, Tokyo, 145-150, 1985 (as listed by Carla et al. 2017 and Dick et al. 2015).
//     From his abstract: large slope models of loam and sand were brought to failure by artificial rain; just before failure
//     d2x/dt2 = a (dx/dt)^alpha; integrated for alpha > 1,  1/v = [a (alpha - 1)]^(1/(alpha - 1)) (tr - t)^(1/(alpha - 1));
//     the curve of 1/v against t is "linear if alpha = 2, convex if alpha > 2 and concave if 1 < alpha < 2" (convex = bowing
//     upwards: for alpha > 2 the exponent is below 1); "Usually, alpha took 1.5 to 2.2 in range in the experiments" (hence
//     "usually" on the card); the failure time is read where 1/v reaches zero. The same integrated equation is quoted
//     by Cabrejo-Lievano (Slope Stability 2013, ACG, 483-497). 1985 is the year of the paper, not of the tests: the loam-slope
//     rain tests had already been reported by Fukuzono & Terashima (Report of the National Research Center for Disaster
//     Prevention 29, 103-122, 1982; GEOLIS and NIED records), so the card and the caption say what he reported in 1985.
//   with alpha = 2 it becomes 1/v = a (tf - t): a straight line that reaches zero at tf. B. Voight, "A relation to describe
//     rate-dependent material failure", Science 243, 200-203, 1989 (the paper itself, UCL Hazard Centre copy): the same law for
//     any measurable quantity, and for alpha = 2 the time remaining is 1 / (A x rate); inverse-rate plots are nearly linear for
//     alpha near 2 and failure is read where the line meets the time axis; metals, ice, concrete, polymers, rock and soil; he
//     credits Fukuzono for slopes. His first paper on it: "A method for prediction of volcanic eruptions", Nature 332, 125-130,
//     1988 (nature.com). Voight is named neither on the figure nor in the caption.
//   limits (Intrieri, Carla & Gigli, "Forecasting the time of failure of landslides at slope-scale: a literature review",
//     Earth-Science Reviews 2019; Carla et al., Landslides 14, 517-534, 2017): the method assumes accelerating movement, and a
//     slope that slows down or finds a new equilibrium breaks the forecast; inverse velocity amplifies noise, most when the
//     velocity is small, so the readings are smoothed first; outside changes such as rain (Carla et al. also list groundwater,
//     snowmelt and human activity) change the trend; it assumes an infinite velocity at failure, which no real slope reaches
//     (Carla et al.: "obviously not verified"; Cabrejo-Lievano: collapses came before the inverse velocity reached zero;
//     Voight 1989: failure at a finite rate).
//   a straight-line fit, fitted again as new readings come in: Rose & Hungr, Int. J. Rock Mech. Min. Sci. 44, 308-320, 2007,
//     as reported by Intrieri et al. 2019 and by Dick et al., Canadian Geotechnical Journal 2015; Rose & Hungr name
//     precipitation, ongoing excavation and blasting among the causes of a change of trend (their paper, preprint copy).
//   the three small charts are Fukuzono's three cases, 1 < alpha < 2, alpha = 2 and alpha > 2, drawn with 1.5, 2 and 3.
//   An independent review re-checked every claim, formula and number on the figure, in the caption and in the alt text against
//     its own web sources on the same day, re-derived the integral, and measured the plotted points, the fitted line and the
//     small charts in the rendered file; its corrections are in, and a second, fresh pass on the corrected file found
//     nothing left to fix.
//   The readings are an invented example, computed here: velocities that follow dv/dt = A v^2 exactly, with a little scatter
//     added, their inverses, and a least-squares line through the inverses. No units, no numbers on the axes, no real slope.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, heading, keep, scene, ground, axes, arrow, mulberry32, figure } = f;

// ---------- the example. Time u runs from 0 to 1 along the axis; velocity 1 = the top of the upper chart ----------
const TF = 0.84, N = 15, U0 = 0.05, DU = 0.04, UL = U0 + (N - 1) * DU;       // failure built in at 0.84; 15 readings at equal intervals, the last at 0.61
const K = 0.36 * (TF - UL);                                                   // v = K / (TF - u), the alpha = 2 law; the last reading at 36 % of the chart height
const rnd = mulberry32(5);
const R = Array.from({ length: N }, (_, i) => { const u = U0 + i * DU, v = K / (TF - u) + (rnd() - 0.5) * 0.012; return { u, v, w: 1 / v }; });
const mean = a => a.reduce((s, x) => s + x, 0) / a.length, um = mean(R.map(r => r.u)), wm = mean(R.map(r => r.w));
const M = R.reduce((s, r) => s + (r.u - um) * (r.w - wm), 0) / R.reduce((s, r) => s + (r.u - um) ** 2, 0), B0 = wm - M * um;      // least squares: 1/v = M u + B0
const UF = -B0 / M;                                                           // the forecast: where the fitted line reaches zero
const WTOP = (M * U0 + B0) / 0.8;                                             // the lower chart is scaled so that the line starts at 80 % of its height
const CX = 150, CW = 770, TY = 366, TH = 156, BY = 596, BH = 186;             // the two charts share the time axis
const X = u => CX + u * CW, YT = v => TY + TH * (1 - v), YB = w => BY + BH * (1 - w / WTOP);
if (require.main === module) console.log(`example: built-in failure time ${TF}, fitted line reaches zero at ${UF.toFixed(4)}; 1/v = ${M.toFixed(3)} u + ${B0.toFixed(3)} (exact: ${(-1 / K).toFixed(3)} u + ${(TF / K).toFixed(3)})`);

// pieces of text on one baseline, each with its own size: [[string, size, options], ...]; the maths alpha is small, so it is set larger.
// { raw: true } draws the string as it is: the markup of text() cannot hold a "<". A raw piece is marked with keep().
function row(ctx, parts, x, y, o = {}) {
  const font = p => (p[2] && p[2].font) || o.font || 'TS', raw = p => p[2] && p[2].raw;
  const W = parts.map(p => { if (!raw(p)) return f.layoutRich(ctx, p[0], p[1], font(p)).width; ctx.save(); ctx.font = `${p[1]}px ${font(p)}`; const w = ctx.measureText('|' + p[0] + '|').width - ctx.measureText('||').width; ctx.restore(); return w; });
  const all = W.reduce((a, b) => a + b, 0);
  let x0 = x - (o.align === 'center' ? all / 2 : o.align === 'right' ? all : 0);
  parts.forEach((p, i) => {
    if (raw(p)) { ctx.save(); ctx.font = `${p[1]}px ${font(p)}`; ctx.fillStyle = o.color || C.ink; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.fillText(p[0], x0, y); ctx.restore(); keep(ctx, x0, y - p[1] * 0.76, W[i], p[1], 'a sign'); }
    else text(ctx, p[0], x0, y, p[1], Object.assign({}, o, p[2], { align: 'left' }));
    x0 += W[i];
  });
  return all;
}
// a small slope with a moving mass, to say what the curves belong to: (x, y) = top left corner
function slope(ctx, x, y, w, h) {
  const gy = q => (q <= x + 26 ? y + h - 20 : q <= x + 146 ? y + h - 20 - 0.5 * (q - x - 26) : y + h - 80 - 0.06 * (q - x - 146));
  const A = [x + 134, gy(x + 134)], B = [x + 40, gy(x + 40)], Q = [x + 72, gy(x + 72) + 40];              // the slip surface: head, toe, control point
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, 14); ctx.clip();
  const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#E3EEF6'); g.addColorStop(1, '#F6F2EA'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  ground(ctx, gy, x, x + w, y + h, { seed: 5, speckles: 130 });
  ctx.beginPath(); ctx.moveTo(B[0], B[1]); for (let q = B[0]; q <= A[0]; q += 4) ctx.lineTo(q, gy(q)); ctx.lineTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.closePath(); ctx.fillStyle = 'rgba(150,104,48,0.36)'; ctx.fill();
  ctx.strokeStyle = 'rgba(84,64,31,0.9)'; ctx.lineWidth = 2.5; ctx.setLineDash([7, 5]); ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.stroke(); ctx.setLineDash([]);
  ctx.strokeStyle = '#54401F'; ctx.lineWidth = 3.5; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(x, gy(x)); for (let q = x; q <= x + w; q += 4) ctx.lineTo(q, gy(q)); ctx.stroke();
  const a0 = [x + 122, gy(x + 122) - 15], d = [-2 / Math.hypot(2, 1), 1 / Math.hypot(2, 1)];                // movement, down the slope
  arrow(ctx, a0[0], a0[1], a0[0] + d[0] * 62, a0[1] + d[1] * 62, { w: 5.5, head: 17, color: C.eff, outline: 'rgba(255,253,248,0.95)', outlineW: 4 });
  ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(x, y, w, h, 14); ctx.stroke();
  keep(ctx, x, y, w, h, 'the small slope');
}

figure({
  dir: __dirname, chip: 'LANDSLIDE FORECASTING',
  title: ['Inverse velocity: forecasting', 'when a <o>slope will fail</o>'],
  draw(ctx) {
    const path = (pts, col, w, dash) => { ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = dash ? 'butt' : 'round'; ctx.lineJoin = 'round'; ctx.setLineDash(dash || []); ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore(); };
    const dot = (x, y, r, col) => { ctx.save(); ctx.fillStyle = col; ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.restore(); };
    const xl = X(UL), xf = X(UF), yAxis = BY + BH;
    // ---------- the two charts ----------
    scene(ctx, MX, 306, FW - 2 * MX, 532, () => {
      ctx.fillStyle = 'rgba(221,78,14,0.075)'; ctx.fillRect(xl, TY - 12, xf - xl, yAxis - TY + 12);                 // the stretch of time that is forecast
    }, { sky0: C.paper, sky1: '#FAF6EC' });
    path([[xf, yAxis - 11], [xf, TY - 12]], C.eff, 2.5, [9, 7]);                                                    // the forecast time of failure, through both charts (drawn upwards, so that a whole dash leaves the dot)
    // upper chart: velocity
    axes(ctx, CX, TY, CW, TH, { yl: 'velocity <m>v</m>' });
    const vf = u => 1 / (M * u + B0), uAt = v => (1 / v - B0) / M, GAP = 10 / CW;                                                  // the fitted line, turned back into a velocity
    const seg = (a, b, fn, Y) => { const p = []; for (let k = 0; k <= 60; k++) { const u = a + (b - a) * k / 60; p.push([X(u), Y(fn(u))]); } return p; };
    path(seg(U0, UL, vf, YT), C.ink, 4.5);
    path(seg(UL + GAP, uAt(0.84), vf, YT), C.eff, 4.5, [11, 8]);                                                    // the dashes start clear of the last reading
    arrow(ctx, X(uAt(0.84)), YT(0.84), X(uAt(1.02)), YT(1.02), { w: 4.5, head: 15, color: C.eff });
    R.forEach(r => dot(X(r.u), YT(r.v), 6.5, C.water));
    slope(ctx, 180, 386, 176, 96);
    text(ctx, 'the slope speeds up:', 374, 420, 22, { font: 'TB' });
    text(ctx, '<o>when will it fail?</o>', 374, 451, 22, { font: 'TB' });
    // between the charts: what is measured, what is forecast
    text(ctx, '<b>readings so far</b>', (X(U0) + xl) / 2, 558, 22, { font: 'TB', align: 'center' });
    text(ctx, '<o>forecast</o>', (xl + xf) / 2, 558, 22, { font: 'TB', align: 'center' });
    // lower chart: the same readings, inverted
    axes(ctx, CX, BY, CW, BH, { xl: 'time', yl: 'inverse velocity 1<p> / </p><m>v</m>' });
    const wf = u => M * u + B0;
    path([[X(U0), YB(wf(U0))], [xl, YB(wf(UL))]], C.ink, 4.5);
    path([[X(UL + GAP), YB(wf(UL + GAP))], [xf, yAxis]], C.eff, 4.5, [11, 8]);
    R.forEach(r => dot(X(r.u), YB(r.w), 6.5, C.water));
    dot(xf, yAxis, 9.5, C.eff);
    lines(ctx, ['<o>extend the</o>', '<o>line to zero</o>'], (xl + xf) / 2, BY + 36, 22, { font: 'TB', align: 'center', lh: 29 });
    lines(ctx, ['<o>forecast time</o>', '<o>of failure <m>t</m><s>f</s></o>'], xf + 14, yAxis - 62, 22, { font: 'TB', lh: 29 });
    text(ctx, '0', CX - 12, yAxis + 8, 22, { font: 'TB', align: 'right' });
    text(ctx, 'schematic', CX, yAxis + 34, 19, { color: C.soft });
    R.forEach(r => { keep(ctx, X(r.u) - 7, YT(r.v) - 7, 14, 14, 'a reading (velocity)'); keep(ctx, X(r.u) - 7, YB(r.w) - 7, 14, 14, 'a reading (inverse velocity)'); });
    for (let k = 0; k <= 12; k++) { const u = UL + (UF - UL) * k / 12; keep(ctx, X(u) - 4, YB(wf(u)) - 4, 8, 8, 'the extended line'); }
    keep(ctx, xf - 4, TY - 12, 8, yAxis - TY + 12, 'the forecast time');

    // ---------- why a straight line ----------
    const Y1 = 858, H1 = 208;
    card(ctx, MX, Y1, 460, H1); card(ctx, MX + 480, Y1, 460, H1);
    heading(ctx, 'WHY A STRAIGHT LINE?', MX + 28, Y1 + 40);
    lines(ctx, ['Near failure, acceleration', 'grows with velocity:'], MX + 28, Y1 + 78, 23, { lh: 30, maxWidth: 404 });
    const f1 = text(ctx, '<m>dv</m><p> / </p><m>dt</m><p> = </p><m>A v</m>', MX + 28, Y1 + 150, 31, { font: 'TB' });
    text(ctx, '<m>α</m>', f1.x0 + f1.width + 3, Y1 + 150 - 14, 25, { font: 'TB' });
    row(ctx, [['<m>A</m>', 23], [', ', 21], ['<m>α</m>', 25], [': constants', 21]], MX + 432, Y1 + 150, { color: C.soft, align: 'right' });
    row(ctx, [['with ', 21], ['<m>α</m>', 25], [' = 2:', 21]], MX + 28, Y1 + 188, { color: C.soft });
    text(ctx, '1<p> / </p><m>v</m><p> = </p><m>A</m><p> </p>(<m>t</m><s>f</s><p> − </p><m>t</m>)', MX + 160, Y1 + 188, 27, { font: 'TB', maxWidth: 270 });

    // ---------- not always straight ----------
    heading(ctx, 'NOT ALWAYS STRAIGHT', MX + 508, Y1 + 40);
    const AL = ['<m>α</m>', 26], LT = [' < ', 21, { raw: true }], GT = [' > ', 21, { raw: true }];
    [[[['1', 21], LT, AL, LT, ['2', 21]], 2, C.ink], [[AL, [' = 2', 21]], 1, C.eff], [[AL, GT, ['2', 21]], 0.5, C.ink]].forEach(([lab, n, col], k) => {
      const x0 = MX + 508 + k * 143, y0 = Y1 + 62, w = 104, h = 66, P = (s, g) => [x0 + s * w, y0 + h - g * h];       // drawn with alpha = 1.5, 2 and 3: the exponent 1 / (alpha - 1) is 2, 1 and 0.5
      path([[x0, y0 - 6], [x0, y0 + h], [x0 + w + 8, y0 + h]], 'rgba(19,32,44,0.55)', 3);
      const p = []; for (let s = 0; s <= 1.0001; s += 0.02) p.push(P(0.04 + 0.86 * s, 0.88 * Math.pow(1 - s, n)));
      path(p, col, 4.5); dot(...P(0.9, 0), 5.5, C.eff);
      keep(ctx, x0 - 4, y0 - 8, w + 16, h + 14, 'a small chart');
      row(ctx, lab, x0 + w / 2, y0 + h + 31, { font: 'TB', align: 'center', color: col });
    });
    row(ctx, [['Fukuzono (1985): ', 21], ['<m>α</m>', 25], [' usually 1.5 to 2.2', 21]], MX + 508, Y1 + 190, { color: C.soft });

    // ---------- needs / keep in mind ----------
    const Y2 = 1084, H2 = 164;
    card(ctx, MX, Y2, 460, H2); card(ctx, MX + 480, Y2, 460, H2);
    heading(ctx, 'IT NEEDS', MX + 28, Y2 + 40, { color: C.grass2 });
    lines(ctx, ['a slope that keeps accelerating', 'smoothed velocity readings', 'a new fit with every reading'], MX + 28, Y2 + 78, 23, { lh: 32, maxWidth: 404 });
    heading(ctx, 'KEEP IN MIND', MX + 508, Y2 + 40, { color: C.eff });
    lines(ctx, ['1<p> / </p><m>v</m> magnifies noise', 'rain or excavation can alter the trend', 'the slope can fail before 1<p> / </p><m>v</m><p> = </p>0'], MX + 508, Y2 + 78, 23, { lh: 32, maxWidth: 404 });
  },
});
