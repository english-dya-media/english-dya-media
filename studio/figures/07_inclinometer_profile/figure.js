'use strict';
// Concept figure: how an inclinometer builds a profile. Facts used (checked on the web, 21 Dec 2026):
//   a casing with internal grooves is installed in a borehole, the grooves in line with the expected movement; a probe guided by
//     wheels in the grooves measures the inclination of the casing (ASTM D6230-21e1, section 4.1; TRB E-Circular E-C129)
//   one reading per interval, the interval being the distance between the probe's wheels: 0.5 m or 2 ft
//     (geoengineer.org, "Slope inclinometers"; TRB E-C129; Mikkelsen & DiBiagio, FMGM 2015: "0.5 m, 1 m or 2 ft")
//   sideways offset of an interval of length L tilted by theta from the vertical: L sin(theta)
//     (geoengineer.org: S = L sin(theta); an instrument maker's training page: D = L x sin(theta); Zhang et al. 2018, Sensors 18(1):224)
//   the offsets are added from the bottom of the casing upwards, and the bottom is assumed to be fixed
//     (TRB Special Report 176, chapter 5: "the bottom is assumed to be fixed in position and inclination"; TRB E-C129; geoengineer.org)
//   movement = the difference between a later survey and the initial one (ASTM D6230: "Successive surveys compared with an initial
//     survey give differences in position"; TRB E-C129)
//   on the plot of a landslide the profile stays close to vertical over most of the depth and moves only across the basal shear
//     zone (TRB E-C129); "the developing kink in the curve" is what to look for (TRB SR 176); repeated surveys give the location,
//     magnitude, direction and rate of the movement (TRB SR 176)
//   the casing has to reach ground that does not move: at least 3 m below the zone of movement, 6 m recommended
//     (TRB E-C129; TRB SR 176: about 6 m or more; geoengineer.org: 3 to 6 m); if the bottom moves, the summed movements are too small
//   systematic reading errors add up in proportion to the number of intervals, random ones with its square root
//     (TRB E-C129; Ghasemi & Mirghasemi, GeoSt.John's 2019)
//   An independent review re-checked every point against ASTM D6230-21, TRB E-C129 and TRB SR 176 (chapter 5) on the same day.
//   The bend of the casing and the plot are schematic and exaggerated: nothing is computed and there are no numbers on the figure.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, label, heading, keep, scene, ground, surface, arrow, figure } = f;
const SY = 306, SH = 540, XM = 590;                               // the scene; left of XM the ground, right of it the plot
const XC = 345, D = 44, HW = 11;                                    // the casing at the first survey, how far the slide carried its top (exaggerated), half its width
const YT = 446, YB = 806, N = 15, DY = (YB - YT) / N;              // highest and lowest reading, number of intervals
const KA = 6, KB = 10;                                             // the casing bends between readings KA and KB, counted from the bottom
const node = k => YB - k * DY;
const sm = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
const part = y => sm((node(KA) - y) / (node(KA) - node(KB)));      // share of the movement at depth y: 0 below the shear zone, 1 above it
const xc = y => XC + D * part(y);                                  // centre line of the casing now
const YS = (node(KA) + node(KB)) / 2;                              // the slip surface where the casing crosses it
const gy = x => YT + 0.10 * (x - XC), ys = x => YS + 0.10 * (x - XC);   // ground surface and slip surface, dipping to the right
const X0 = 650, TOT = 220, px = k => X0 + TOT * part(node(k));     // the plot: zero line and the total movement as plotted
const WHITE = 'rgba(255,253,248,0.95)', SOILH = 'rgba(214,190,144,0.92)', ROCKH = 'rgba(196,184,163,0.94)', PAPER = '#FBF8F1', STEEL = '#EEF1F3';

function lead(ctx, x1, y1, x2, y2, dot = true) {
  ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  if (dot) { ctx.beginPath(); ctx.arc(x2, y2, 4.5, 0, 6.2832); ctx.fill(); }
}
function casing(ctx) {
  const top0 = 428, top = top0 + 0.10 * D, bot = YB + 10;                                                                      // both tops stand equally high above the sloping ground
  ctx.fillStyle = 'rgba(255,253,248,0.55)'; ctx.fillRect(XC - HW, top0, 2 * HW, node(KA) - top0);                              // where it stood at the first survey
  ctx.strokeStyle = 'rgba(19,32,44,0.8)'; ctx.lineWidth = 2.4; ctx.setLineDash([7, 6]);
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(XC + s * HW, top0); ctx.lineTo(XC + s * HW, node(KA)); ctx.stroke(); }
  ctx.setLineDash([]);
  const M = 200, yy = i => top + (bot - top) * i / M, wall = () => { ctx.beginPath(); for (let i = 0; i <= M; i++) (i ? ctx.lineTo(xc(yy(i)) - HW, yy(i)) : ctx.moveTo(xc(yy(i)) - HW, yy(i))); for (let i = M; i >= 0; i--) ctx.lineTo(xc(yy(i)) + HW, yy(i)); };
  wall(); ctx.closePath(); ctx.fillStyle = STEEL; ctx.fill();                                                                    // the casing now
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3.2; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; wall(); ctx.stroke();
  ctx.lineWidth = 2.2; ctx.strokeStyle = 'rgba(19,32,44,0.6)';                                                                   // one reading per interval
  for (let k = 0; k <= N; k++) { const y = node(k); ctx.beginPath(); ctx.moveTo(xc(y) + HW, y); ctx.lineTo(xc(y) + HW + 9, y); ctx.stroke(); }
  const p0 = node(KA + 1), p1 = node(KA + 2), rx = 512, ry = gy(rx) - 19;                                                       // the probe, one interval long and tilted with the casing; its cable and the reel
  ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(xc(p1), p1); for (let y = p1; y >= top; y -= 2) ctx.lineTo(xc(y), y);
  ctx.bezierCurveTo(xc(top), top - 30, rx - 40, ry - 34, rx - 12, ry - 10); ctx.stroke();
  ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(xc(p0 - 5), p0 - 5); ctx.lineTo(xc(p1 + 5), p1 + 5); ctx.stroke();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(rx - 13, gy(rx - 13)); ctx.lineTo(rx, ry); ctx.lineTo(rx + 13, gy(rx + 13)); ctx.stroke();
  ctx.fillStyle = '#C9D3DC'; ctx.beginPath(); ctx.arc(rx, ry, 15, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(rx, ry, 4, 0, 6.2832); ctx.fill();
}

figure({
  dir: __dirname, chip: 'MONITORING AT DEPTH',
  title: ['How an inclinometer turns tilt', 'into a <o>movement profile</o>'],
  draw(ctx) {
    // ---------- the casing in the ground, and the plot of its survey ----------
    scene(ctx, MX, SY, FW - 2 * MX, SH, () => {
      ground(ctx, gy, MX, XM, SY + SH, { seed: 7, speckles: 520 });
      ctx.beginPath(); ctx.moveTo(MX, gy(MX)); ctx.lineTo(XM, gy(XM)); ctx.lineTo(XM, ys(XM)); ctx.lineTo(MX, ys(MX)); ctx.closePath(); ctx.fillStyle = 'rgba(150,104,48,0.24)'; ctx.fill();   // the moving mass
      ground(ctx, ys, MX, XM, SY + SH, { seed: 11, speckles: 380, c0: '#CDC1AB', c1: '#B6A890' });                                                                                    // stable ground
      ctx.strokeStyle = 'rgba(84,64,31,0.9)'; ctx.lineWidth = 4.5; ctx.setLineDash([13, 9]); ctx.beginPath(); ctx.moveTo(MX, ys(MX)); ctx.lineTo(XM, ys(XM)); ctx.stroke(); ctx.setLineDash([]);
      surface(ctx, gy, MX, XM, { seed: 7, bare: [[XC - 24, 542]] });
      ctx.fillStyle = PAPER; ctx.fillRect(XM, SY, FW - MX - XM, SH);                                                                                                                  // the plot panel
      casing(ctx);
      arrow(ctx, 116, 504, 252, 517.6, { w: 9, head: 27, color: C.eff, outline: WHITE, outlineW: 5 });                                                                                // the slide moves
      ctx.strokeStyle = 'rgba(19,32,44,0.5)'; ctx.lineWidth = 2.2; ctx.setLineDash([7, 6]); ctx.beginPath(); ctx.moveTo(xc(YS) + HW + 14, YS); ctx.lineTo(px(8) - 12, YS); ctx.stroke(); ctx.setLineDash([]);   // same depth on both sides
      arrow(ctx, X0, YT - 14, X0, YB + 30, { w: 3, head: 12 }); arrow(ctx, X0, YT - 14, 988, YT - 14, { w: 3, head: 12 });                                                           // axes: depth down, movement to the right
      ctx.strokeStyle = C.eff; ctx.lineWidth = 4.5; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); for (let k = 0; k <= N; k++) (k ? ctx.lineTo(px(k), node(k)) : ctx.moveTo(px(k), node(k))); ctx.stroke();
      for (let k = 0; k <= N; k++) { ctx.fillStyle = '#FFFDF8'; ctx.strokeStyle = C.eff; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(px(k), node(k), 5.2, 0, 6.2832); ctx.fill(); ctx.stroke(); }
      arrow(ctx, X0 + 16, 518, X0 + TOT - 9, 518, { w: 3, head: 11 }); arrow(ctx, X0 + TOT - 16, 518, X0 + 5, 518, { w: 3, head: 11 });
      ctx.strokeStyle = 'rgba(19,32,44,0.35)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(XM, SY); ctx.lineTo(XM, SY + SH); ctx.stroke();
    });
    keep(ctx, XC - HW - 2, 432, D + 2 * HW + 14, YB - 420, 'the casing'); keep(ctx, 495, 424, 34, 42, 'the cable reel');
    keep(ctx, X0 - 6, YT - 8, 14, YB - YT + 16, 'the zero line'); keep(ctx, px(N) - 8, YT - 8, 16, node(KB) - YT + 8, 'the profile');
    heading(ctx, 'IN THE GROUND', MX + 26, SY + 42); text(ctx, 'the casing bends with the slide', MX + 26, SY + 72, 21, { color: C.soft });
    heading(ctx, 'ON THE PLOT', XM + 26, SY + 42); text(ctx, 'change since the first survey', XM + 26, SY + 72, 21, { color: C.soft });
    label(ctx, XC - HW - 12, 470, 'first survey', 21, { font: 'TB', align: 'right', h: 36 });
    label(ctx, XC + D + HW + 22, 486, '<o>now</o>', 21, { font: 'TB', align: 'left', h: 36 });
    label(ctx, 106, 562, '<o>moving ground</o>', 22, { font: 'TB', align: 'left', h: 40 });
    lead(ctx, 322, 650, xc(630) - HW - 2, 632, false); label(ctx, 322, 654, '<b>probe</b>', 21, { font: 'TB', align: 'right', h: 36 });
    lead(ctx, 470, 664, 486, ys(486)); text(ctx, 'slip surface', 436, 686, 21, { font: 'TB', halo: ROCKH, haloW: 6 });
    text(ctx, 'stable ground', 112, 812, 23, { font: 'TB', halo: ROCKH, haloW: 7 });
    text(ctx, 'not to scale', XM - 16, 832, 19, { color: C.soft, align: 'right', halo: ROCKH, haloW: 5 });
    ctx.save(); ctx.translate(X0 - 24, 726); ctx.rotate(-Math.PI / 2); text(ctx, 'depth', 0, 7, 20, { font: 'TB', color: C.soft, align: 'center' }); ctx.restore();
    text(ctx, 'sideways movement', 988, YT - 28, 20, { font: 'TB', color: C.soft, align: 'right' });
    text(ctx, '<o>ground movement</o>', X0 + TOT / 2 + 1, 504, 21, { font: 'TB', align: 'center' });
    lead(ctx, 786, 664, px(8) + 7, YS + 8, false); lines(ctx, ['the <o>kink</o> marks', 'the slip surface'], 792, 680, 22, { font: 'TB', lh: 29 });
    lead(ctx, 694, 785, X0 + 9, YB - 3, false); text(ctx, 'fixed bottom', 702, 790, 21, { font: 'TB' });
    // ---------- one reading / the sum ----------
    const YA = SY + SH + 20, HA = 210, YC = YA + HA + 20, HC = 1248 - YC, X1 = MX, X2 = MX + 480;
    card(ctx, X1, YA, 460, HA); card(ctx, X2, YA, 460, HA);
    const B = { x: 126, y: YA + 186 }, TH = 27 * Math.PI / 180, L = 126, T = { x: B.x + L * Math.sin(TH), y: B.y - L * Math.cos(TH) };   // the probe over one interval
    const ux = Math.sin(TH), uy = -Math.cos(TH), nx = Math.cos(TH), ny = Math.sin(TH), YD = T.y - 26;
    ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 2.2; ctx.setLineDash([7, 6]); ctx.beginPath(); ctx.moveTo(B.x, B.y); ctx.lineTo(B.x, YD - 10); ctx.moveTo(T.x, T.y - 10); ctx.lineTo(T.x, YD - 10); ctx.stroke(); ctx.setLineDash([]);   // the vertical through each end
    ctx.strokeStyle = C.blueText; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(B.x, B.y, 56, -Math.PI / 2, -Math.PI / 2 + TH); ctx.stroke();
    ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 13; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(B.x + ux * 4, B.y + uy * 4); ctx.lineTo(T.x - ux * 4, T.y - uy * 4); ctx.stroke();
    for (const P of [B, T]) for (const s of [-1, 1]) { ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(P.x + s * nx * 11, P.y + s * ny * 11, 6.5, 0, 6.2832); ctx.fill(); ctx.fillStyle = '#C9D3DC'; ctx.beginPath(); ctx.arc(P.x + s * nx * 11, P.y + s * ny * 11, 2.4, 0, 6.2832); ctx.fill(); }
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2.2; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(B.x + nx * 28, B.y + ny * 28); ctx.lineTo(T.x + nx * 28, T.y + ny * 28);                    // its length
    for (const P of [B, T]) { ctx.moveTo(P.x + nx * 22, P.y + ny * 22); ctx.lineTo(P.x + nx * 34, P.y + ny * 34); } ctx.stroke();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(B.x, YD); ctx.lineTo(T.x, YD); ctx.moveTo(B.x, YD - 8); ctx.lineTo(B.x, YD + 8); ctx.moveTo(T.x, YD - 8); ctx.lineTo(T.x, YD + 8); ctx.stroke();   // its offset
    for (let t = 0; t <= 1.001; t += 0.1) keep(ctx, B.x + (T.x - B.x) * t - 7, B.y + (T.y - B.y) * t - 7, 14, 14, 'the probe');
    keep(ctx, B.x - 4, YD - 9, T.x - B.x + 8, 18, 'the offset bar');
    text(ctx, '<o><m>d</m></o>', (B.x + T.x) / 2, YD - 14, 26, { align: 'center' });
    text(ctx, '<b><m>θ</m></b>', B.x + 78 * Math.sin(TH / 2) - 3, B.y - 78 * Math.cos(TH / 2) + 8, 24, { align: 'center' });
    text(ctx, '<m>L</m>', (B.x + T.x) / 2 + nx * 46, (B.y + T.y) / 2 + ny * 46 + 9, 26, { align: 'center' });
    const XA = X1 + 196;
    heading(ctx, 'ONE READING', XA, YA + 40);
    text(ctx, '<o><m>d</m></o><p> = </p><m>L</m> sin <b><m>θ</m></b>', XA, YA + 98, 46, { font: 'TB' });
    [['<b><m>θ</m></b>', 'tilt of the probe'], ['<m>L</m>', 'its wheel spacing'], ['<o><m>d</m></o>', 'sideways offset']].forEach(([sym, what], i) => {
      text(ctx, sym, XA, YA + 136 + i * 28, 23); text(ctx, what, XA + 34, YA + 136 + i * 28, 21, { color: C.soft, maxWidth: 218 });
    });
    const S0 = { x: X2 + 54, y: YA + 186 }, LS = 34, OFF = [0, 24, 44, 24].map(a => a * Math.PI / 180), pts = [[S0.x, S0.y]];           // a short casing: four intervals of the same length, each with its own tilt
    OFF.forEach(a => pts.push([pts[pts.length - 1][0] + LS * Math.sin(a), pts[pts.length - 1][1] - LS * Math.cos(a)]));
    const top = pts[pts.length - 1], YSUM = top[1] - 20;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(S0.x - 20, S0.y + 5); ctx.lineTo(S0.x + 20, S0.y + 5); ctx.stroke();   // the fixed bottom
    ctx.lineWidth = 2.2; for (let x = S0.x - 16; x <= S0.x + 20; x += 9) { ctx.beginPath(); ctx.moveTo(x, S0.y + 7); ctx.lineTo(x - 8, S0.y + 16); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 2.2; ctx.setLineDash([7, 6]); ctx.beginPath(); ctx.moveTo(S0.x, S0.y); ctx.lineTo(S0.x, YSUM - 8); ctx.moveTo(top[0], top[1] - 9); ctx.lineTo(top[0], YSUM - 8); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = 'rgba(221,78,14,0.6)'; ctx.lineWidth = 2; ctx.setLineDash([4, 4]);                                                // each interval's offset starts where the one below ended
    pts.forEach((p, i) => { if (i && OFF[i - 1] && pts[i - 1][0] > S0.x) { ctx.beginPath(); ctx.moveTo(pts[i - 1][0], pts[i - 1][1]); ctx.lineTo(pts[i - 1][0], p[1]); ctx.stroke(); } });
    ctx.setLineDash([]); ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.lineCap = 'butt';
    pts.forEach((p, i) => { if (i && OFF[i - 1]) { ctx.beginPath(); ctx.moveTo(pts[i - 1][0], p[1]); ctx.lineTo(p[0], p[1]); ctx.stroke(); } });
    ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.stroke();
    pts.forEach(p => { ctx.fillStyle = '#FFFDF8'; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.arc(p[0], p[1], 4.6, 0, 6.2832); ctx.fill(); ctx.stroke(); });
    arrow(ctx, S0.x + 12, YSUM, top[0] - 2, YSUM, { w: 3, head: 10, color: C.eff }); arrow(ctx, top[0] - 12, YSUM, S0.x + 2, YSUM, { w: 3, head: 10, color: C.eff });
    keep(ctx, S0.x - 22, YSUM - 7, top[0] - S0.x + 30, S0.y - YSUM + 26, 'the stacked intervals');
    text(ctx, '<o>Σ</o><p> </p><o><m>d</m></o>', (S0.x + top[0]) / 2, YSUM - 13, 24, { font: 'TB', align: 'center' });
    const XB = X2 + 172;
    heading(ctx, 'ADD THEM UP', XB, YA + 40);
    lines(ctx, ['Summed from the fixed', 'bottom up, the <o>offsets</o>', 'give the casing’s shape.'], XB, YA + 92, 24, { lh: 34, maxWidth: 268 });
    // ---------- what it shows / what to keep in mind ----------
    card(ctx, X1, YC, 460, HC); card(ctx, X2, YC, 460, HC);
    heading(ctx, 'IT SHOWS', X1 + 28, YC + 40, { color: C.grass2 });
    lines(ctx, ['where the slip surface is', 'how far and how fast the slide moves'], X1 + 28, YC + 82, 24, { lh: 34, maxWidth: 404 });
    heading(ctx, 'KEEP IN MIND', X2 + 28, YC + 40, { color: C.eff });
    lines(ctx, ['the casing must reach stable ground', 'reading errors add up too'], X2 + 28, YC + 82, 24, { lh: 34, maxWidth: 404 });
  },
});
