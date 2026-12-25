'use strict';
// Concept figure: the rainfall intensity-duration threshold. Facts used (checked on the web, 25 Dec 2026):
//   N. Caine, "The rainfall intensity-duration control of shallow landslides and debris flows", Geografiska Annaler, Series A,
//     Physical Geography 62 (1-2), 23-27, 1980 (Taylor & Francis record; the abstract as two indexes copy it): the rainfall
//     intensities and durations noted in the literature as having triggered shallow landslides and debris flows fit a general
//     threshold I = 14.82 D^-0.39, "a limiting threshold for this type of slope instability", and a limit of this form fits best
//     for time periods "between 10 minutes and 10 days". Hence the time axis of the chart: 10 minutes to 10 days, no further.
//   I is the mean rainfall intensity in mm/h and D the duration in hours; the line rests on 73 events worldwide (Guzzetti,
//     Peruccacci, Rossi & Stark, "Rainfall thresholds for the initiation of landslides in central and southern Europe",
//     Meteorology and Atmospheric Physics 98, 239-267, 2007, manuscript copy of CNR IRPI: "based on only 73 events worldwide",
//     listed as a global threshold for shallow landslides and debris flows; Vennari et al., Natural Hazards and Earth System
//     Sciences 14, 317-330, 2014: 73 intensity-duration conditions collected globally; Brunetti et al., NHESS 10, 447-458, 2010,
//     table 1: I = 14.82 D^-0.39 with I in mm/h and D in h).
//   what a threshold of this kind is: "the lower bound of known rainfall conditions that resulted in landslides", and below
//     Caine's line "landslide activity is unlikely" (Vennari et al. 2014); a threshold marks the conditions that, when reached or
//     exceeded, are likely to trigger landslides (Guzzetti et al. 2007; Brunetti et al. 2010). The figure says "possible" above
//     the line and "unlikely" below it, and "drawn under past rain events" for the lower bound.
//   limits: local and regional thresholds cannot easily be exported to other areas, because morphology, lithology, weather and
//     climate differ (Guzzetti et al. 2007); the wetness of the ground before the rain is only indirectly accounted for, and
//     the approach "suffers from many false positives" (Bogaard & Greco, NHESS 18, 31-39, 2018); where rain passes the
//     thresholds used for Seattle, the chance of a landslide is 10 % to 70 % (USGS, overview of rainfall-induced landslides).
//     Hence three of the four lines of the last card, and the hollow dots above the line.
//   the fourth line, "a 2008 update drew it much lower": Guzzetti, Peruccacci, Rossi & Stark, "The rainfall intensity-duration
//     control of shallow landslides and debris flows: an update", Landslides 5, 3-17, 2008 (abstract, Springer): a database of
//     2,626 rainfall events, and global thresholds "significantly lower" than Caine's. Its general global line, I = 2.2 D^-0.44
//     (Brunetti et al. 2010, table 1), gives 2.2 mm/h at 1 hour and 0.54 mm/h at 1 day: 6 to 9 times below Caine's between
//     10 minutes and 10 days. That equation is not on the figure; the caption gives the number of events.
//   the caption also says: many warning systems compare measured and forecast rainfall with thresholds (Guzzetti et al.,
//     "Geographical landslide early warning systems", Earth-Science Reviews 200, 102973, 2020: "Most LEWSs exploit thresholds";
//     the systems of Umbria and Tuscany compare measured and forecast rainfall with them).
//   The two readings are computed below from Caine's equation and were checked by hand: D = 1 h gives I = 14.82 mm/h, shown as
//     15 mm/h and 15 mm in total; D = 24 h gives 14.82 x 24^-0.39 = 14.82 x 0.2895 = 4.29 mm/h, shown as 4.3 mm/h, and
//     4.29 x 24 = 103 mm in total. The caption gives the same values.
//   The dots are invented for the picture, and both the figure ("illustrative points, not data") and the caption say so: they
//     are not Caine's data, nor anybody's. Filled dots (rain events with landslides) all lie above the line, hollow ones (events
//     without) on both sides. They are kept believable: no dot is more than 6 times above the line or stands for more than
//     1500 mm of rain, and no event without landslides is more than 3 times above the line.
//   An independent review re-checked every claim, number, name and date on the figure, in the caption and in the alt text
//     against its own web sources on the same day, recomputed the two readings and measured the ticks, the line, the markers
//     and the dots in the rendered file. It found nothing wrong and asked for four improvements, all made: the caption now
//     says that the points are invented, the last card is a bulleted list with the 2008 update in it, and two dots that stood
//     for an unbelievable amount of rain without landslides are gone (hence the limits above). A second pass on the corrected
//     file found nothing left to change. Its one optional remark, more room between a dot and the label "landslides unlikely",
//     was taken up afterwards and the dots were counted again from the generator: 34 filled, 1.19 to 5.86 times the line and
//     at most 1012 mm; 7 hollow above the line, 1.81 to 2.61 times it; 17 hollow below.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, heading, keep, scene, ground, arrow, mulberry32, figure } = f;

// ---------- the threshold: Caine (1980), I in mm/h, D in hours ----------
const ALPHA = 14.82, BETA = 0.39, thr = D => ALPHA * Math.pow(D, -BETA);
const D0 = 10 / 60, D1 = 240;                                               // 10 minutes to 10 days
const X0 = 190, X1 = 950, YT = 376, YB = 752;                               // the plot: 100 mm/h at YT, 1 mm/h at YB
const L = Math.log10, SPAN = L(D1) - L(D0);
const lx = D => X0 + (L(D) - L(D0)) / SPAN * (X1 - X0), ly = I => YB - L(I) / 2 * (YB - YT);
const Dx = x => Math.pow(10, L(D0) + (x - X0) / (X1 - X0) * SPAN), lineY = x => ly(thr(Dx(x)));       // the line on the page
const Iy = y => Math.pow(10, (YB - y) / (YB - YT) * 2);                     // the intensity at a height on the page
const READ = [{ D: 1, name: '1 hour' }, { D: 24, name: '1 day' }].map(r => Object.assign(r, { I: thr(r.D), E: thr(r.D) * r.D, x: lx(r.D), y: ly(thr(r.D)) }));
const TOTAL = READ.map(r => `${Math.round(r.E)} mm in total`);
if (require.main === module) READ.forEach(r => console.log(`on the line: D = ${r.D} h -> I = ${r.I.toFixed(3)} mm/h (shown ${r.I.toPrecision(2)}), total ${r.E.toFixed(1)} mm`));

// ---------- the illustrative rain events ----------
function events(avoid) {
  const rnd = mulberry32(10), P = [];
  const free = (x, y) => x > X0 + 12 && x < X1 - 8 && y > YT + 12 && y < YB - 12 && P.every(p => Math.hypot(p.x - x, p.y - y) > 21)
    && avoid.every(([ax, ay, aw, ah]) => x < ax - 11 || x > ax + aw + 11 || y < ay - 11 || y > ay + ah + 11);
  // the dots are invented, but they stay believable: at most k times the line, and at most 1500 mm of rain in one event
  const add = (x, y, hit, k = 6) => { if (!free(x, y) || Iy(y) > k * thr(Dx(x)) || Iy(y) * Dx(x) > 1500) return false; P.push({ x, y, hit }); return true; };
  // with landslides: all of them above the line, the lowest ones just above it
  [0.045, 0.13, 0.33, 0.44, 0.56, 0.79, 0.885, 0.965].forEach(u => { const x = X0 + u * (X1 - X0); add(x, lineY(x) - 14 - rnd() * 4, true); });
  for (let n = 0, k = 0; n < 26 && k < 6000; k++) { const x = X0 + rnd() * (X1 - X0), room = lineY(x) - YT; if (add(x, lineY(x) - 15 - Math.pow(rnd(), 1.7) * Math.min(room - 28, 200), true)) n++; }
  // without landslides: a few above the line, most of them below it
  for (let n = 0, k = 0; n < 7 && k < 6000; k++) { const x = X0 + rnd() * (X1 - X0), room = lineY(x) - YT; if (add(x, lineY(x) - 26 - rnd() * Math.min(room - 40, 170), false, 3)) n++; }
  for (let n = 0, k = 0; n < 17 && k < 6000; k++) { const x = X0 + rnd() * (X1 - X0), room = YB - lineY(x); if (add(x, lineY(x) + 22 + rnd() * (room - 36), false)) n++; }
  P.forEach(p => { if (p.hit && p.y > lineY(p.x) - 9) throw new Error('a rain event with landslides is not above the line'); });
  return P;
}
// rain that sets off a shallow slide, for the card that says what the line is: (x, y) = top left corner
function vignette(ctx, x, y, w, h) {
  const toe = y + h - 22, gy = q => (q <= x + 30 ? toe : q <= x + 100 ? toe - 0.74 * (q - x - 30) : toe - 51.8 - 0.05 * (q - x - 100));
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, 14); ctx.clip();
  const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#CDD8E2'); g.addColorStop(1, '#F4F0E8'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  const rnd = mulberry32(31); ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(43,123,224,0.8)'; ctx.lineWidth = 2.6;                      // rain
  for (let i = 0; i < 80; i++) { const qx = x + 6 + rnd() * (w - 6), qy = y + 34 + rnd() * (h - 40); if (qy > gy(qx) - 16) continue; ctx.beginPath(); ctx.moveTo(qx, qy); ctx.lineTo(qx - 4, qy + 13); ctx.stroke(); }
  for (const [cx, cy, r] of [[12, 16, 17], [36, 10, 21], [62, 15, 20], [88, 9, 22], [112, 16, 18]]) { ctx.fillStyle = '#8D99A5'; ctx.beginPath(); ctx.arc(x + cx, y + cy, r, 0, 6.2832); ctx.fill(); }
  ground(ctx, gy, x, x + w, y + h, { seed: 10, speckles: 150 });
  const a = x + 60, b = x + 96, t = 9;                                                                                                   // the thin slab that let go
  ctx.beginPath(); ctx.moveTo(a, gy(a)); ctx.lineTo(b, gy(b)); ctx.lineTo(b - 2, gy(b) + t); ctx.lineTo(a + 5, gy(a) + t); ctx.closePath(); ctx.fillStyle = 'rgba(112,76,32,0.62)'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(x + 4, toe + 1); ctx.quadraticCurveTo(x + 22, toe - 20, x + 44, gy(x + 44) - 9); ctx.quadraticCurveTo(x + 56, gy(x + 56) - 8, x + 62, gy(x + 62)); ctx.lineTo(x + 30, toe + 1); ctx.closePath();      // where it came to rest
  ctx.fillStyle = '#B98E52'; ctx.fill(); ctx.strokeStyle = 'rgba(84,64,31,0.75)'; ctx.lineWidth = 2; ctx.stroke();
  ctx.strokeStyle = '#54401F'; ctx.lineWidth = 3.4; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(x, gy(x)); for (let q = x; q <= x + w; q += 3) ctx.lineTo(q, gy(q)); ctx.stroke();
  ctx.lineWidth = 2.6; for (let q = x + 104, k = 0; q < x + w; q += 9, k++) { ctx.strokeStyle = k % 2 ? C.grass : C.grass2; ctx.beginPath(); ctx.moveTo(q, gy(q) - 1); ctx.lineTo(q + 2, gy(q) - 10); ctx.stroke(); }
  const d = [-1 / Math.hypot(1, 0.74), 0.74 / Math.hypot(1, 0.74)], a0 = [x + 100, gy(x + 100) - 16];
  arrow(ctx, a0[0], a0[1], a0[0] + d[0] * 50, a0[1] + d[1] * 50, { w: 5.5, head: 16, color: C.eff, outline: 'rgba(255,253,248,0.95)', outlineW: 4 });
  ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(x, y, w, h, 14); ctx.stroke();
  keep(ctx, x, y, w, h, 'the small slope');
}
function dot(ctx, x, y, hit) {
  ctx.save(); ctx.beginPath(); ctx.arc(x, y, hit ? 6.5 : 5.5, 0, 6.2832);
  if (hit) { ctx.fillStyle = C.water; ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.fill(); ctx.stroke(); }
  else { ctx.fillStyle = C.paper; ctx.strokeStyle = C.faint; ctx.lineWidth = 2.8; ctx.fill(); ctx.stroke(); }
  ctx.restore();
}
function disc(ctx, x, y, n, r = 17) {             // numbered marker, the same on the chart and in the card
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.28)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3; ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.restore();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.stroke();
  text(ctx, String(n), x, y + r * 0.44, r * 1.3, { font: 'TB', color: '#fff', align: 'center', free: true });      // the disc itself is marked with keep()
  keep(ctx, x - r, y - r, 2 * r, 2 * r, 'a numbered marker');
}

figure({
  dir: __dirname, chip: 'RAINFALL THRESHOLDS',
  title: ['How much rain does it take', 'to <o>trigger a landslide</o>?'],
  draw(ctx) {
    const width = (s, size, font) => f.layoutRich(ctx, s, size, font).width;
    const ang = Math.atan2(lineY(X1) - lineY(X0), X1 - X0);
    // ---------- the chart ----------
    scene(ctx, MX, 306, FW - 2 * MX, 540, () => {
      ctx.beginPath(); ctx.moveTo(X0, lineY(X0)); ctx.lineTo(X1, lineY(X1)); ctx.lineTo(X1, YT); ctx.lineTo(X0, YT); ctx.closePath(); ctx.fillStyle = 'rgba(221,78,14,0.085)'; ctx.fill();      // above the line
      ctx.strokeStyle = 'rgba(19,32,44,0.11)'; ctx.lineWidth = 2;
      for (const D of [1, 6, 24, D1]) { ctx.beginPath(); ctx.moveTo(lx(D), YT); ctx.lineTo(lx(D), YB); ctx.stroke(); }
      for (const I of [10, 100]) { ctx.beginPath(); ctx.moveTo(X0, ly(I)); ctx.lineTo(X1, ly(I)); ctx.stroke(); }
    }, { sky0: C.paper, sky1: '#FAF6EC' });
    // labels of the two sides, the name of the line: measured first, so that the dots can stay clear of them
    const LP = { s: 'landslides <o>possible</o>', x: X1 - 18, y: YT + 48, size: 27 }, LU = { s: 'landslides unlikely', x: (READ[0].x + READ[1].x) / 2, y: YB - 26, size: 27 };
    const TH = { s: '<o>threshold</o>', x: 544, size: 24 }, thw = width(TH.s, TH.size, 'TB'), thc = [TH.x - Math.sin(ang) * 32, lineY(TH.x) + Math.cos(ang) * 32];
    const wP = width(LP.s, LP.size, 'TB'), wU = width(LU.s, LU.size, 'TB'), PAD = 24;                 // a dot right beside a label would read as a letter, one just above it as an accent
    const avoid = [[LP.x - wP - PAD, LP.y - LP.size, wP + 2 * PAD, LP.size * 1.3], [LU.x - wU / 2 - PAD, LU.y - LU.size - 12, wU + 2 * PAD, LU.size * 1.3 + 12],
      [thc[0] - thw / 2 * Math.cos(ang) - 14, thc[1] - thw / 2 * Math.sin(ang) - 22, thw * Math.cos(ang) + 28, thw * Math.sin(ang) + 44]]
      .concat(READ.map(r => [r.x - 19, r.y - 19, 38, 38]), READ.map(r => [r.x - 3, r.y, 6, YB - r.y]));
    const P = events(avoid);
    P.filter(p => !p.hit).forEach(p => dot(ctx, p.x, p.y, false)); P.filter(p => p.hit).forEach(p => dot(ctx, p.x, p.y, true));
    ctx.save(); ctx.beginPath(); ctx.rect(X0, YT, X1 - X0, YB - YT); ctx.clip();                                                                    // the threshold, cut off at the two ends of the plot
    ctx.strokeStyle = C.eff; ctx.lineWidth = 6.5; ctx.beginPath(); ctx.moveTo(X0 - 20, lineY(X0 - 20)); ctx.lineTo(X1 + 20, lineY(X1 + 20)); ctx.stroke(); ctx.restore();
    ctx.save(); ctx.strokeStyle = 'rgba(19,32,44,0.5)'; ctx.lineWidth = 2.2; ctx.setLineDash([7, 6]); READ.forEach(r => { ctx.beginPath(); ctx.moveTo(r.x, r.y + 20); ctx.lineTo(r.x, YB); ctx.stroke(); }); ctx.restore();      // from each reading down to its duration
    // axes, ticks
    arrow(ctx, X0, YB, X1 + 34, YB, { w: 4, head: 14 }); arrow(ctx, X0, YB, X0, YT - 36, { w: 4, head: 14 });
    ctx.strokeStyle = C.ink; ctx.lineCap = 'butt';
    for (let dec = 1; dec <= 10; dec *= 10) for (let k = 1; k <= 10; k++) { const I = dec * k; if (I > 100) continue; const big = k === 1 || k === 10; ctx.lineWidth = big ? 3.5 : 2; ctx.beginPath(); ctx.moveTo(X0 - (big ? 10 : 6), ly(I)); ctx.lineTo(X0, ly(I)); ctx.stroke(); }
    for (const I of [1, 10, 100]) text(ctx, String(I), X0 - 18, ly(I) + 8, 22, { font: 'TB', align: 'right' });
    [[D0, '10 min'], [1, '1 hour'], [6, '6 hours'], [24, '1 day'], [D1, '10 days']].forEach(([D, s]) => {
      ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(lx(D), YB); ctx.lineTo(lx(D), YB + 10); ctx.stroke();
      text(ctx, s, lx(D), YB + 38, 22, { font: 'TB', align: 'center' });
    });
    text(ctx, 'mean intensity <m>I</m> (mm/h)', X0 + 16, YT - 16, 22, { font: 'TB' });
    text(ctx, 'how long it rains, <m>D</m>', X1 + 34, YB + 76, 22, { font: 'TB', align: 'right' });
    text(ctx, 'illustrative points, not data · log scales', X0 - 30, YB + 76, 19, { color: C.soft });
    // legend
    const lg = [['rain events with landslides', true], ['without', false]], lw = lg.map(([s]) => width(s, 21, 'TS'));
    let qx = X1 + 34 - (lw[0] + lw[1] + 2 * 22 + 30);
    lg.forEach(([s, hit], i) => { dot(ctx, qx + 8, YT - 23, hit); text(ctx, s, qx + 22, YT - 16, 21, { color: hit ? C.blueText : C.soft }); qx += 22 + lw[i] + 30; });
    // the two sides, the line, the two readings
    text(ctx, LP.s, LP.x, LP.y, LP.size, { font: 'TB', align: 'right' });
    text(ctx, LU.s, LU.x, LU.y, LU.size, { font: 'TB', align: 'center' });
    ctx.save(); ctx.translate(thc[0], thc[1]); ctx.rotate(ang); text(ctx, TH.s, 0, 8, TH.size, { font: 'TB', align: 'center' }); ctx.restore();
    READ.forEach((r, i) => disc(ctx, r.x, r.y, i + 1));
    P.forEach(p => keep(ctx, p.x - 7, p.y - 7, 14, 14, p.hit ? 'a rain event with landslides' : 'a rain event without'));

    // ---------- the line, and two readings of it ----------
    const Y1 = 864, H1 = 176;
    card(ctx, MX, Y1, 460, H1); card(ctx, MX + 480, Y1, 460, H1);
    heading(ctx, 'CAINE’S LINE (1980)', MX + 28, Y1 + 40);
    const f1 = text(ctx, '<m>I</m><p> = </p>14.82<p> </p><m>D</m>', MX + 28, Y1 + 97, 44, { font: 'TB' });
    text(ctx, '−0.39', f1.x0 + f1.width - 2, Y1 + 97 - 20, 27, { font: 'TB' });
    lines(ctx, ['<m>I</m> in mm/h, <m>D</m> in hours', 'from 73 events worldwide'], MX + 28, Y1 + 131, 21, { color: C.soft, lh: 27, maxWidth: 404 });
    heading(ctx, 'READING THE LINE', MX + 508, Y1 + 40);
    text(ctx, 'Longer rain needs less intensity:', MX + 508, Y1 + 78, 23, { maxWidth: 404 });
    READ.forEach((r, i) => {
      const y = Y1 + 118 + i * 36;
      disc(ctx, MX + 523, y - 8, i + 1, 15);
      text(ctx, r.name, MX + 548, y, 23, { font: 'TB' });
      text(ctx, `<o>${r.I.toPrecision(2)} mm/h</o>`, MX + 638, y, 23, { font: 'TB' });
      text(ctx, TOTAL[i], MX + 762, y, 21, { color: C.soft });
    });

    // ---------- what it is, what to keep in mind ----------
    const Y2 = 1058, H2 = 190;
    card(ctx, MX, Y2, 460, H2); card(ctx, MX + 480, Y2, 460, H2);
    heading(ctx, 'WHAT IT IS', MX + 28, Y2 + 40, { color: C.grass2 });
    lines(ctx, ['Empirical: drawn under', 'past rain events with', 'shallow landslides', 'and debris flows.'], MX + 28, Y2 + 78, 23, { lh: 31, maxWidth: 262 });
    vignette(ctx, MX + 460 - 26 - 126, Y2 + 24, 126, 142);
    heading(ctx, 'KEEP IN MIND', MX + 508, Y2 + 40, { color: C.eff });
    lines(ctx, ['• A 2008 update drew it much lower', '• Every region needs its own line', '• Blind to how wet the ground was', '• Above it: possible, not certain'], MX + 508, Y2 + 78, 23, { lh: 31, maxWidth: 404 });
  },
});
