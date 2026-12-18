'use strict';
// Concept figure: InSAR in one picture. Facts used (checked 18 Dec 2026):
//   phase shift = 4*pi*d_LOS / lambda (two-way path), so one fringe (2*pi) = lambda / 2
//   Sentinel-1: C-band, 5.405 GHz -> lambda = 299792458 / 5.405e9 = 5.55 cm -> one fringe = 2.77 cm, about 2.8 cm
//   Sentinel-1 repeat cycle: 12 days for one satellite, 6 days with two (Copernicus SentiWiki, S1 mission, orbit)
//   the radar senses only the component of movement along its line of sight; near-polar orbit -> almost blind to north-south motion
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, label, heading, keep, scene, ground, surface, arrow, figure } = f;
const LAMBDA_CM = 29979245800 / 5.405e9, FRINGE_CM = LAMBDA_CM / 2;
const INC = 35 * Math.PI / 180;                                        // look angle from the vertical
const U = { x: -Math.sin(INC), y: Math.cos(INC) };                     // line of sight, from the satellite to the ground
const SL = { x: -2 / Math.hypot(2, 1), y: 1 / Math.hypot(2, 1) };      // downslope direction of the 1:2 slope
const gy = x => (x <= 250 ? 790 : x <= 800 ? 790 - 0.5 * (x - 250) : 515 - 0.1 * (x - 800));

function house(ctx, x, y, ghost) {              // (x, y) = middle of the base
  ctx.save(); ctx.translate(x, y); if (ghost) { ctx.globalAlpha = 0.6; ctx.setLineDash([7, 6]); }
  ctx.lineWidth = 4; ctx.strokeStyle = C.ink; ctx.lineJoin = 'round'; ctx.fillStyle = ghost ? 'rgba(255,253,248,0.45)' : C.paper;
  ctx.beginPath(); ctx.rect(-27, -40, 54, 40); ctx.fill(); ctx.stroke();
  ctx.fillStyle = ghost ? 'rgba(221,78,14,0.22)' : C.eff; ctx.beginPath(); ctx.moveTo(-36, -40); ctx.lineTo(0, -70); ctx.lineTo(36, -40); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.restore();
}
function satellite(ctx, x, y) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12);
  for (const sx of [-1, 1]) {
    ctx.fillStyle = '#2F6FC4'; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(sx * 30, -15, sx * 78, 30); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 2;
    for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(sx * (30 + k * 19.5), -15); ctx.lineTo(sx * (30 + k * 19.5), 15); ctx.stroke(); }
  }
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(-30, -24, 60, 48, 8); ctx.fill();
  ctx.fillStyle = '#C9D3DC'; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-46, 26, 92, 14, 4); ctx.fill(); ctx.stroke();
  ctx.restore();
}

figure({
  dir: __dirname, chip: 'MONITORING FROM SPACE',
  title: ['InSAR: how a satellite sees', 'a slope move by <o>millimetres</o>'],
  draw(ctx) {
    // ---------- the scene ----------
    const T = { x: 555, y: gy(555) - 14 }, S = { x: T.x - U.x * 300, y: T.y - U.y * 300 };      // where the beam lands, and the antenna
    scene(ctx, MX, 306, FW - 2 * MX, 548, () => {
      ground(ctx, gy, MX, FW - MX, 854, { seed: 27 });
      const A = [730, gy(730)], B = [340, gy(340)], Q = [500, gy(500) + 175];                    // the moving mass and its slip surface
      ctx.beginPath(); ctx.moveTo(B[0], B[1]); for (let x = B[0]; x <= A[0]; x += 6) ctx.lineTo(x, gy(x)); ctx.lineTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.closePath();
      ctx.fillStyle = 'rgba(150,104,48,0.36)'; ctx.fill();
      ctx.strokeStyle = 'rgba(84,64,31,0.85)'; ctx.lineWidth = 4; ctx.setLineDash([12, 9]); ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.stroke(); ctx.setLineDash([]);
      surface(ctx, gy, MX, FW - MX, { seed: 27, bare: [[462, 660]] });
      ctx.beginPath(); ctx.moveTo(S.x - 26, S.y); ctx.lineTo(470, gy(470)); ctx.lineTo(650, gy(650)); ctx.lineTo(S.x + 26, S.y); ctx.closePath();       // radar beam
      ctx.fillStyle = 'rgba(43,123,224,0.13)'; ctx.fill(); ctx.strokeStyle = 'rgba(43,123,224,0.55)'; ctx.lineWidth = 2.5; ctx.setLineDash([9, 7]); ctx.stroke(); ctx.setLineDash([]);
      house(ctx, 590, gy(590), true); house(ctx, 520, gy(520), false);
      const a0 = { x: 604, y: gy(604) + 30 };
      arrow(ctx, a0.x, a0.y, a0.x + SL.x * 92, a0.y + SL.y * 92, { w: 7, head: 22, color: C.eff, outline: 'rgba(255,253,248,0.95)', outlineW: 5 });
      satellite(ctx, S.x, S.y - 28);
    });
    keep(ctx, 484, gy(520) - 72, 142, 110, 'the houses'); keep(ctx, S.x - 112, S.y - 62, 224, 80, 'the satellite');
    ctx.save(); ctx.translate(S.x + (T.x - S.x) * 0.36, S.y + (T.y - S.y) * 0.36); ctx.rotate(Math.atan2(U.y, U.x) + Math.PI);
    text(ctx, '<b>line of sight</b>', 0, 8, 24, { font: 'TB', align: 'center', halo: 'rgba(255,253,248,0.9)', haloW: 7 }); ctx.restore();
    lines(ctx, ['two passes,', '6 or 12 days apart'], 992, 434, 22, { font: 'TB', align: 'right', lh: 30, halo: 'rgba(240,244,246,0.9)', haloW: 6 });
    label(ctx, 560, 820, '<o>the slope moved between the two passes</o>', 24, { font: 'TB', h: 46 });
    ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(700, 736); ctx.lineTo(626, 679); ctx.stroke(); ctx.beginPath(); ctx.arc(626, 679, 5, 0, 6.2832); ctx.fill();
    text(ctx, 'slip surface', 708, 746, 21, { font: 'TB', halo: 'rgba(223,195,142,0.9)', haloW: 6 });
    text(ctx, 'not to scale', 992, 840, 19, { color: C.soft, align: 'right' });
    // the two echoes, compared
    card(ctx, 92, 328, 348, 238);
    heading(ctx, 'THE TWO ECHOES', 114, 364);
    ctx.lineCap = 'round'; ctx.lineWidth = 5;
    ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(114, 386); ctx.lineTo(146, 386); ctx.stroke(); text(ctx, 'pass 1', 156, 393, 20, { font: 'TB' });
    ctx.strokeStyle = C.eff; ctx.beginPath(); ctx.moveTo(250, 386); ctx.lineTo(282, 386); ctx.stroke(); text(ctx, '<o>pass 2</o>', 292, 393, 20, { font: 'TB' });
    const WL = 120, PH = 1.9, wave = (ph, col) => { ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.beginPath(); for (let x = 0; x <= 304; x += 3) { const y = 446 - 30 * Math.sin((x / WL) * 6.2832 - ph); x ? ctx.lineTo(114 + x, y) : ctx.moveTo(114 + x, y); } ctx.stroke(); };
    wave(0, C.ink); wave(PH, C.eff);
    const x1 = 114 + WL * 0.25, x2 = 114 + WL * (0.25 + PH / 6.2832);
    ctx.strokeStyle = 'rgba(19,32,44,0.5)'; ctx.lineWidth = 2; ctx.setLineDash([5, 5]); ctx.beginPath(); ctx.moveTo(x1, 410); ctx.lineTo(x1, 500); ctx.moveTo(x2, 410); ctx.lineTo(x2, 500); ctx.stroke(); ctx.setLineDash([]);
    arrow(ctx, x1 + 3, 494, x2 - 3, 494, { w: 3.5, head: 11 }); arrow(ctx, x2 - 3, 494, x1 + 3, 494, { w: 3.5, head: 11 });
    text(ctx, 'phase shift Δ<m>φ</m><p> = </p>4π<p> </p><m>d</m><s>LOS</s><p> / </p><m>λ</m>', 266, 542, 26, { font: 'TB', align: 'center', maxWidth: 304 });
    // ---------- what it measures / one fringe ----------
    card(ctx, MX, 874, 460, 176); card(ctx, MX + 480, 874, 460, 176);
    const O = { x: 222, y: 904 }, m = { x: SL.x * 120, y: SL.y * 120 }, k = m.x * U.x + m.y * U.y;
    ctx.strokeStyle = 'rgba(43,123,224,0.5)'; ctx.lineWidth = 2.5; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(O.x - U.x * 14, O.y - U.y * 14); ctx.lineTo(O.x + U.x * 142, O.y + U.y * 142); ctx.stroke();
    ctx.strokeStyle = 'rgba(19,32,44,0.4)'; ctx.beginPath(); ctx.moveTo(O.x + m.x, O.y + m.y); ctx.lineTo(O.x + U.x * k, O.y + U.y * k); ctx.stroke(); ctx.setLineDash([]);
    arrow(ctx, O.x, O.y, O.x + m.x, O.y + m.y, { w: 7, head: 20, color: C.eff });
    arrow(ctx, O.x, O.y, O.x + U.x * k, O.y + U.y * k, { w: 7, head: 20, color: C.waterDeep });
    keep(ctx, 100, 892, 132, 136, 'the two arrows');
    heading(ctx, 'IT MEASURES', 250, 916);
    lines(ctx, ['only the part of the', '<o>movement</o> along its', '<b>line of sight</b>'], 250, 956, 24, { lh: 32, maxWidth: 258 });
    const cx = MX + 480 + 84, cy = 962;                                 // two colour cycles = two fringes
    for (let r = 58; r > 0; r -= 1.5) { ctx.fillStyle = `hsl(${((r / 29) * 360) % 360}, 80%, 56%)`; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.fill(); }
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(cx, cy, 58, 0, 6.2832); ctx.stroke();
    keep(ctx, cx - 60, cy - 60, 120, 120, 'the fringes');
    heading(ctx, 'ONE COLOUR FRINGE', 716, 916);
    text(ctx, `<o>${FRINGE_CM.toFixed(1)} cm</o>`, 716, 972, 50, { font: 'HD' });
    lines(ctx, ['= half the wavelength', `(Sentinel-1: ${LAMBDA_CM.toFixed(2)} cm)`], 716, 1004, 21, { color: C.soft, lh: 27, maxWidth: 270 });
    // ---------- good at / blind to ----------
    card(ctx, MX, 1068, 460, 180); card(ctx, MX + 480, 1068, 460, 180);
    heading(ctx, 'GOOD AT', MX + 28, 1110, { color: C.grass2 });
    lines(ctx, ['slow slopes, down to mm per year', 'wide areas, no sensors on site', 'an archive going back years'], MX + 28, 1150, 23, { lh: 32, maxWidth: 404 });
    heading(ctx, 'BLIND TO', MX + 508, 1110, { color: C.eff });
    lines(ctx, ['fast movement (the phase wraps)', 'dense vegetation and snow', 'north–south movement'], MX + 508, 1150, 23, { lh: 32, maxWidth: 404 });
  },
});
