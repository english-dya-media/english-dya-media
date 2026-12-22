'use strict';
// Concept figure: the observational method. Facts used (checked on the web, 22 Dec 2026):
//   R. B. Peck, "Advantages and limitations of the observational method in applied soil mechanics", the ninth Rankine Lecture,
//     Geotechnique 19(2), 171-187, 1969 (ISSMGE heritage time capsule; Structurae; the list of Rankine Lectures); his abstract
//     credits Terzaghi with the method and says it works "provided the design can be modified as construction progresses"
//   his eight ingredients, here in other words: explore enough to know the general nature of the ground; judge the most probable
//     conditions and the most unfavourable deviations from them; design for the most probable conditions; choose the quantities to
//     observe and predict their values for the most probable conditions, and for the most unfavourable ones; choose in advance a
//     course of action or a change of design for every significant deviation that can be foreseen; measure and evaluate; change
//     the design to suit the real conditions (quoted alike by Schubert, TU Graz, "The development of the observational method",
//     and by O'Brien, Liew, Talby & Williamson, 21st ICSMGE, Vienna 2026; summarised alike in the Wikipedia article
//     "Observational method (geotechnics)"). The card gives them as four lines and says "after Peck (1969)".
//   starting from the most probable conditions is Peck's version; later guidance (CIRIA C185; O'Brien et al. 2026) usually starts
//     from a more cautious estimate (Hardy et al. 2018, Geotechnical Research 5(3)). The caption therefore says "in Peck's version".
//   limits: no use where the design cannot be altered during construction (Peck's abstract; ICE knowledge hub: "a non-starter";
//     O'Brien et al. 2026); the works must not be prone to sudden or progressive collapse (O'Brien et al. 2026; Peck's abstract:
//     progressive failure "may introduce a serious element of uncertainty"; Negro et al., 17th ICSMGE 2009, on brittle behaviour);
//     the observations must be reliable, must show the significant phenomena and be reported so that action is prompt (Peck's
//     abstract: "must be reliable, must reveal the significant phenomena"); Eurocode 7 asks that the response
//     of the instruments and of the analysis be fast enough for the way the system can evolve (O'Brien et al. 2026; SKB R-02-45)
//   the action for every unfavourable finding is chosen in advance (Peck's abstract; Schubert, quoting Peck: not doing so is
//     "the most serious blunder")
//   "trigger level": the usual word today for the reading at which the prepared action is taken, not Peck's (ICE knowledge hub;
//     O'Brien et al. 2026; Hardy et al. 2018); Eurocode 7 (EN 1997-1:2004, 2.7) asks for limits of acceptable behaviour, a
//     monitoring plan and a plan of contingency actions before construction starts (O'Brien et al. 2026; SKB R-02-45; Schubert)
//   anchors: the fixed (bond) length lies beyond the potential failure surface with a clear margin (Caltrans, "Ground anchor earth
//     retaining systems", Jan 2026: 5 ft or H/5 between the failure surface and the front of the bond zone)
//   An independent review re-checked every claim on the figure and in the caption against these sources on the same day.
//   The slope, the anchors and the curves are an invented example: schematic, nothing computed, no numbers on the figure.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, label, heading, keep, scene, ground, surface, arrow, figure } = f;
const SOILH = 'rgba(218,196,152,0.92)', STEEL = '#EEF1F3';

// ---------- the cut: a hillside, a 1:1 cut dug in three stages, the slip surface the finished cut could fail on ----------
const SY = 306, SH = 354, SB = SY + SH;
const H0 = 540, DIPH = 0.2087;                                                              // the hillside before the dig: its level at the left edge, and its gradient
const hill = x => (x <= 760 ? H0 - DIPH * (x - 70) : H0 - DIPH * 690 - 0.05 * (x - 760));
const TOE = { x: 236, y: 612 }, FL = [532, 572, 612];                                      // toe of the finished cut; the floor after each stage
const face = y => TOE.x + (TOE.y - y);                                                      // the cut face
const CRX = (TOE.x + TOE.y - H0 - DIPH * 70) / (1 - DIPH), CRY = hill(CRX);                 // its crest, where the face meets the hillside
const now = x => (x <= face(FL[1]) ? FL[1] : x <= CRX ? TOE.y - (x - TOE.x) : hill(x));     // the ground after stage 2
const A = { x: 850, y: hill(850) }, Q = { x: 520, y: 688 };
const slip = t => ({ x: (1 - t) * (1 - t) * A.x + 2 * t * (1 - t) * Q.x + t * t * TOE.x, y: (1 - t) * (1 - t) * A.y + 2 * t * (1 - t) * Q.y + t * t * TOE.y });
function slipY(x) { let lo = 0, hi = 1; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (slip(m).x > x) lo = m; else hi = m; } return slip(lo).y; }
const DIP = 15 * Math.PI / 180, AX = Math.cos(DIP), AY = Math.sin(DIP);                     // the anchors dip 15 degrees
function anchorAt(hy) {                                                                     // head on the face; the fixed length starts well beyond the slip surface
  const hx = face(hy); let lo = 0, hi = 500;
  for (let i = 0; i < 40; i++) { const s = (lo + hi) / 2; if (hy + s * AY < slipY(hx + s * AX)) lo = s; else hi = s; }
  return { hx, hy, cross: lo, b0: lo + 30, b1: lo + 114 };
}
const ANCH = [anchorAt(508), anchorAt(550)];
const XI = 730, XP = 626, IBOT = 630;                                                       // inclinometer and piezometer; the bottom of the inclinometer casing

function drawAnchor(ctx, a) {                                                               // dashed: designed, not installed
  const P = s => [a.hx + s * AX, a.hy + s * AY];
  ctx.save(); ctx.translate(...P(a.b0)); ctx.rotate(DIP); ctx.fillStyle = 'rgba(221,78,14,0.30)'; ctx.beginPath(); ctx.roundRect(0, -8, a.b1 - a.b0, 16, 8); ctx.fill(); ctx.restore();   // the fixed length, in stable ground
  ctx.save(); ctx.strokeStyle = C.eff; ctx.lineCap = 'butt'; ctx.lineWidth = 3.6; ctx.setLineDash([11, 7]); ctx.beginPath(); ctx.moveTo(...P(0)); ctx.lineTo(...P(a.b1 - 7)); ctx.stroke(); ctx.restore();
  ctx.save(); ctx.translate(a.hx, a.hy); ctx.rotate(DIP); ctx.fillStyle = C.paper; ctx.strokeStyle = C.eff; ctx.lineWidth = 2.8;         // the head plate
  ctx.beginPath(); ctx.rect(-7, -11, 7, 22); ctx.fill(); ctx.stroke(); ctx.restore();
}
function inclinometer(ctx) {
  const top = hill(XI) - 13, yp = slipY(XI) - 34;
  ctx.fillStyle = STEEL; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.6; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.rect(XI - 6, top, 12, IBOT - top); ctx.fill(); ctx.stroke();
  ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(19,32,44,0.55)'; for (let y = top + 22; y < IBOT - 6; y += 22) { ctx.beginPath(); ctx.moveTo(XI + 6, y); ctx.lineTo(XI + 13, y); ctx.stroke(); }
  ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 2.2; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(XI, top - 9); ctx.lineTo(XI, yp); ctx.stroke();      // the cable and the probe
  ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(XI, yp); ctx.lineTo(XI, yp + 30); ctx.stroke();
  ctx.fillStyle = C.waterDeep; ctx.beginPath(); ctx.arc(XI, top - 9, 5, 0, 6.2832); ctx.fill();
}
function piezometer(ctx) {
  const top = hill(XP) - 11, tip = slipY(XP) - 12, wl = top + 0.42 * (tip - top);
  ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.rect(XP - 4, top, 8, tip - top); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.water; ctx.fillRect(XP - 2.6, wl, 5.2, tip - wl);                                                                   // the water standing in the pipe
  ctx.fillStyle = C.waterDeep; ctx.beginPath(); ctx.roundRect(XP - 6.5, tip - 2, 13, 19, 4); ctx.fill();
}

// ---------- the readings: movement against time, three stages ----------
// Each stage starts at U0 and lasts 0.32 of the time axis; its movement comes fast at first and then dies out. Both predictions
// grow from stage to stage as the cut deepens. The readings stay between the two predictions, pass the trigger in stage 2 and,
// with the anchors in, add little in stage 3.
const U0 = [0.02, 0.34, 0.66], TAU = 0.075, TRIG = 0.347;                                 // the trigger is reached at one of the readings (u = 0.47)
const r = (u, i) => (u < U0[i] ? 0 : 1 - Math.exp(-(u - U0[i]) / TAU));
const sum = k => u => k[0] * r(u, 0) + k[1] * r(u, 1) + k[2] * r(u, 2);
const probable = sum([0.07, 0.09, 0.11]);                                                  // predicted for the most probable ground
const unfav = sum([0.21, 0.30, 0.36]);                                                     // predicted for the most unfavourable ground
const MEAS = [0.125, 0.27, 0.075], measured = sum(MEAS);
const UC = U0[1] - TAU * Math.log(1 - (TRIG - MEAS[0] * r(U0[1] + 0.1, 0)) / MEAS[1]);     // when the readings reach the trigger

figure({
  dir: __dirname, chip: 'DESIGN AND MONITORING',
  title: ['The observational method:', 'predict, measure, <o>adapt</o>'],
  draw(ctx) {
    // ---------- the cut slope, drawn after stage 2 ----------
    scene(ctx, MX, SY, FW - 2 * MX, SH, () => {
      ground(ctx, now, MX, FW - MX, SB, { seed: 23 });
      ctx.beginPath(); ctx.moveTo(TOE.x, TOE.y); ctx.lineTo(CRX, CRY); for (let x = CRX; x <= A.x; x += 6) ctx.lineTo(x, hill(x));            // the soil above the slip surface, a little darker
      for (let i = 0; i <= 60; i++) { const p = slip(i / 60); ctx.lineTo(p.x, p.y); } ctx.closePath(); ctx.fillStyle = 'rgba(150,104,48,0.28)'; ctx.fill();
      ctx.fillStyle = 'rgba(255,253,248,0.30)'; ctx.beginPath(); ctx.moveTo(MX, FL[1]); ctx.lineTo(face(FL[1]), FL[1]); ctx.lineTo(TOE.x, TOE.y); ctx.lineTo(MX, TOE.y); ctx.closePath(); ctx.fill();   // stage 3, still to dig
      ctx.strokeStyle = 'rgba(84,64,31,0.85)'; ctx.lineWidth = 3; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.moveTo(face(FL[1]), FL[1]); ctx.lineTo(TOE.x, TOE.y); ctx.lineTo(MX, TOE.y); ctx.stroke();
      ctx.strokeStyle = 'rgba(84,64,31,0.95)'; ctx.lineWidth = 4.5; ctx.setLineDash([13, 9]); ctx.beginPath(); for (let i = 0; i <= 60; i++) { const p = slip(i / 60); i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y); } ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = 'rgba(150,104,48,0.10)'; ctx.beginPath(); ctx.moveTo(MX, hill(MX)); ctx.lineTo(CRX, CRY); ctx.lineTo(face(FL[1]), FL[1]); ctx.lineTo(MX, FL[1]); ctx.closePath(); ctx.fill();      // the soil already taken out
      ctx.strokeStyle = 'rgba(84,64,31,0.6)'; ctx.lineWidth = 2.6; ctx.setLineDash([9, 7]); ctx.beginPath(); ctx.moveTo(MX, hill(MX)); ctx.lineTo(CRX, CRY); ctx.moveTo(70 + (H0 - FL[0]) / DIPH, FL[0]); ctx.lineTo(face(FL[0]), FL[0]); ctx.stroke(); ctx.setLineDash([]);
      surface(ctx, now, MX, FW - MX, { seed: 23, bare: [[MX, CRX + 8], [XP - 14, XP + 14], [XI - 16, XI + 16]] });
      ANCH.forEach(a => drawAnchor(ctx, a));
      piezometer(ctx); inclinometer(ctx);
    });
    keep(ctx, XI - 8, hill(XI) - 24, 22, IBOT - hill(XI) + 26, 'the inclinometer'); keep(ctx, XP - 7, hill(XP) - 12, 14, slipY(XP) - hill(XP) + 18, 'the piezometer');
    ANCH.forEach((a, i) => { for (let s = 0; s <= a.b1; s += 14) keep(ctx, a.hx + s * AX - 7, a.hy + s * AY - 8, 14, 16, 'anchor ' + (i + 1)); });
    heading(ctx, 'READY IF NEEDED', MX + 26, SY + 42, { color: C.eff }); text(ctx, '<o>anchors, designed in advance</o>', MX + 26, SY + 73, 22, { font: 'TB' });
    ctx.strokeStyle = C.eff; ctx.fillStyle = C.eff; ctx.lineWidth = 2.5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(272, SY + 86); ctx.lineTo(ANCH[0].hx - 9, ANCH[0].hy - 15); ctx.stroke(); ctx.beginPath(); ctx.arc(ANCH[0].hx - 9, ANCH[0].hy - 15, 4.5, 0, 6.2832); ctx.fill();
    ['stage 1', 'stage 2', 'stage 3 (next)'].forEach((s, i) => { const y = FL[i] - 12; text(ctx, s, face(y) - 18, y, 19, { font: 'TB', color: C.soft, align: 'right', halo: i === 2 ? SOILH : null, haloW: 5 }); });
    label(ctx, XI + 18, hill(XI) - 58, '<b>inclinometer</b>', 21, { font: 'TB', align: 'left', h: 36 });
    label(ctx, XP - 2, hill(XP) - 44, '<b>piezometer</b>', 21, { font: 'TB', align: 'right', h: 36 });
    const pl = slip(0.14); ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(806, SB - 110); ctx.lineTo(pl.x, pl.y); ctx.stroke(); ctx.beginPath(); ctx.arc(pl.x, pl.y, 4.5, 0, 6.2832); ctx.fill();
    text(ctx, 'potential slip surface', 770, SB - 86, 21, { font: 'TB', halo: SOILH, haloW: 6 });
    text(ctx, 'not to scale', 992, SB - 16, 19, { color: C.soft, align: 'right', halo: SOILH, haloW: 5 });

    // ---------- the readings against the predictions ----------
    const YC = SB + 18, HC = 332, X0 = 128, X1 = 968, YT = YC + 86, YB = YC + HC - 50;
    const PX = u => X0 + (X1 - X0) * u, PY = v => YB - (YB - YT) * v;
    card(ctx, MX, YC, FW - 2 * MX, HC);
    heading(ctx, 'INCLINOMETER READINGS', MX + 26, YC + 42);
    const curve = fn => { ctx.beginPath(); for (let u = U0[0]; u <= 1.0001; u += 0.004) (u > U0[0] ? ctx.lineTo(PX(u), PY(fn(u))) : ctx.moveTo(PX(u), PY(fn(u)))); };   // nothing moves before the dig starts
    curve(unfav); for (let u = 1; u >= U0[0]; u -= 0.004) ctx.lineTo(PX(u), PY(probable(u)));
    ctx.closePath(); ctx.fillStyle = 'rgba(19,32,44,0.055)'; ctx.fill();                                                               // the range foreseen
    ctx.strokeStyle = 'rgba(19,32,44,0.14)'; ctx.lineWidth = 2; U0.forEach(u => { ctx.beginPath(); ctx.moveTo(PX(u), YB); ctx.lineTo(PX(u), YB + 12); ctx.stroke(); });
    arrow(ctx, X0, YB, X1 + 16, YB, { w: 3.4, head: 13 }); arrow(ctx, X0, YB, X0, YT - 22, { w: 3.4, head: 13 });
    ctx.strokeStyle = C.soft; ctx.lineWidth = 3.2; ctx.lineCap = 'butt'; ctx.setLineDash([10, 7]); curve(probable); ctx.stroke(); curve(unfav); ctx.stroke();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 2.8; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(X0, PY(TRIG)); ctx.lineTo(PX(UC), PY(TRIG)); ctx.stroke();                   // the trigger, until it is used
    ctx.lineWidth = 2.4; ctx.setLineDash([6, 5]); ctx.beginPath(); ctx.moveTo(PX(UC), YB); ctx.lineTo(PX(UC), YT + 22); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = C.water; ctx.lineWidth = 3.4; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; curve(measured); ctx.stroke();
    for (let k = 0; k <= 32; k++) { const u = 0.02 + k * 0.03; if (Math.abs(u - UC) < 0.017) continue; ctx.fillStyle = C.water; ctx.strokeStyle = '#FFFDF8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(PX(u), PY(measured(u)), 5.2, 0, 6.2832); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = C.eff; ctx.strokeStyle = '#FFFDF8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(PX(UC), PY(TRIG), 9, 0, 6.2832); ctx.fill(); ctx.stroke();
    keep(ctx, PX(UC) - 10, PY(TRIG) - 10, 20, 20, 'the trigger point');
    text(ctx, 'movement', X0 + 14, YT - 8, 20, { font: 'TB' }); text(ctx, 'time', X1 + 12, YB + 30, 20, { font: 'TB', align: 'right' });
    ['stage 1', 'stage 2', 'stage 3'].forEach((s, i) => text(ctx, s, PX(U0[i] + 0.16), YB + 30, 19, { font: 'TB', color: C.soft, align: 'center' }));
    text(ctx, '<o>trigger level</o>', X0 + 16, PY(TRIG) - 10, 20, { font: 'TB' });
    lines(ctx, ['<o>trigger passed:</o>', '<o>the anchors go in</o>'], PX(UC) - 14, YT + 42, 21, { font: 'TB', align: 'right', lh: 28 });
    text(ctx, 'most unfavourable ground', X1 - 4, PY(unfav(1)) - 11, 20, { font: 'TB', color: C.soft, align: 'right' });
    text(ctx, 'most probable ground', X1 - 4, PY(probable(1)) + 34, 20, { font: 'TB', color: C.soft, align: 'right' });
    const LY = YC + 35;                                                                                                               // legend, right of the heading
    text(ctx, '<b>measured</b>', 984, YC + 42, 20, { font: 'TB', align: 'right' });
    ctx.strokeStyle = C.water; ctx.lineWidth = 3.4; ctx.beginPath(); ctx.moveTo(834, LY); ctx.lineTo(872, LY); ctx.stroke(); ctx.fillStyle = C.water; ctx.strokeStyle = '#FFFDF8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(853, LY, 5.2, 0, 6.2832); ctx.fill(); ctx.stroke();
    text(ctx, 'predicted before the dig', 806, YC + 42, 20, { font: 'TB', color: C.soft, align: 'right' });
    ctx.strokeStyle = C.soft; ctx.lineWidth = 3.2; ctx.lineCap = 'butt'; ctx.setLineDash([10, 7]); ctx.beginPath(); ctx.moveTo(516, LY); ctx.lineTo(558, LY); ctx.stroke(); ctx.setLineDash([]);

    // ---------- the method in four lines / when it can be used ----------
    const YD = YC + HC + 18, HD = 1248 - YD, X2 = MX + 480;
    card(ctx, MX, YD, 460, HD); card(ctx, X2, YD, 460, HD);
    heading(ctx, 'THE METHOD', MX + 28, YD + 44); text(ctx, 'after Peck (1969)', MX + 432, YD + 44, 19, { color: C.soft, align: 'right' });
    lines(ctx, ['design for the most probable ground', 'predict what the instruments will read', 'plan for each foreseeable deviation', 'measure, and adapt the design'], MX + 28, YD + 88, 22, { lh: 32, maxWidth: 404 });
    heading(ctx, 'USE IT ONLY IF', X2 + 28, YD + 44, { color: C.eff });
    lines(ctx, ['the design can change as you build', 'the ground warns before it fails', 'the instruments see what matters', 'readings arrive in time to act'], X2 + 28, YD + 88, 22, { lh: 32, maxWidth: 404 });
  },
});
