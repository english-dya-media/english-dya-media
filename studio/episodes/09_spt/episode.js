'use strict';
// Short 09 - Standard penetration test (SPT): what the N value on a borehole log is, and what it says about the ground.
// A split-spoon sampler (a thick-walled tube, 51 mm outside, 35 mm inside) is lowered on drill rods to the bottom of a
// borehole and driven 450 mm into the soil by a 63.5 kg hammer that falls 760 mm onto an anvil at the top of the rods.
// The blows are counted for three steps of 150 mm. The first step is the seating drive: it goes through soil disturbed by
// the drilling; its blows are recorded but left out. N is the number of blows for the other two steps, 300 mm in all.
// Example: test at 4.5 m, blows 4, 7 and 9, so N = 7 + 9 = 16. In sand, N from 10 to 30 is described as medium dense
// (very loose 0-4, loose 4-10, medium dense 10-30, dense 30-50, very dense over 50; after Terzaghi and Peck).
// Every blow has the same potential energy, 63.5 kg x 9.81 m/s2 x 0.76 m = 473 J, which is why the count measures the soil.
// Real hammers deliver only part of it (roughly 45 % to 80 %, depending on the type), so before N goes into design it is
// corrected to 60 % of the free-fall energy (N60) and, in sand, often for the overburden pressure at the depth of the test
// as well: said in the caption and, for the energy, in a note at the end.
// The picture: on the left the top of the borehole with rods, anvil, guide rod and hammer at 0.36 px per mm; on the right a
// card that holds, in turn, the borehole log of the question, a close-up of the sampler at the bottom of the borehole drawn
// three times larger (1.08 px per mm, so each blow can be seen), and the table of density terms. Within a step every blow
// drives the sampler the same distance (150 mm / blows of that step); real blows differ a little, only their number per step
// is recorded.
// Read on 23 Dec 2026: ISO 22476-3 (scope, 3 and 4.4: a hammer of 63,5 kg falling 760 mm onto an anvil or drive head; N is
// the number of blows for a test drive of 300 mm following the seating drive; energy ratio = actual over theoretical energy);
// the open textbook "Fundamentals of Foundation Engineering", 1.5 (ASTM D1586: 140 lb / 63.5 kg, 30 in / 760 mm, 2 in
// split-barrel sampler, 450 mm in 150 mm intervals, N = blows of the last 300 mm, the first 150 mm disregarded because of
// the disturbance by boring); geoengineer.org, SPT (the first 150 mm is the "seating drive" and does not count; hammer
// efficiency 30 to 90 %; N60; efficiencies after Seed et al. 1985 and Skempton 1986 as tabled by Das: US safety hammer 60 %,
// US donut hammer 45 %); a state DOT study of automatic hammers (350 ft-lb theoretical, about 82 % delivered); the density
// terms as tabled in the TxDOT Geotechnical Manual (uncorrected N) and in USACE EM 1110-2-2504, "after Terzaghi and Peck (1948)".
// An independent review recomputed every number, checked the facts against its own sources (ISO 22476-3, 5.3: the blows of the
// seating drive "shall be recorded"; ASTM D1586; FHWA-NHI-06-088; EN 1997-2) and looked at the frames of the finished file. It
// found no error; its remarks are applied: the seating blows are "left out" (they are counted and recorded, only not part of
// N), the counts stay on screen for a second after the last blow, nothing stands still for long (what is being talked about
// glows on the real clock), the close-up says that it is three times larger and the borehole has a break mark, the energy of a
// blow comes with the 760 mm, the first fall takes its real 0.39 s, and the caption speaks of the overburden pressure. A
// second pass confirmed the changes.
const gw = require('../../lib/gw');
const { H, C, S, clamp, lerp, ramp, eOut, eInOut, mulberry32, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const HAMMER_KG = 63.5, DROP_MM = 760, G = 9.81;                   // the standard hammer, its fall, gravity (m/s2)
const STEP_MM = 150, BLOWS = [4, 7, 9], DEPTH_M = 4.5;             // one step of the drive (mm); the blows counted in each of the three steps; depth of the test (m)
const DRIVE_MM = STEP_MM * BLOWS.length;                           // the sampler is driven 450 mm in all
const nValue = b => b[1] + b[2];                                   // N: the blows of the second and third step (the first is the seating drive)
const N = nValue(BLOWS), COUNTED_MM = STEP_MM * (BLOWS.length - 1);   // 16 blows for the last 300 mm
const E_BLOW = HAMMER_KG * G * DROP_MM / 1000;                     // potential energy of one blow in free fall (J)
const CLASSES = [['very loose', 0, 4], ['loose', 4, 10], ['medium dense', 10, 30], ['dense', 30, 50], ['very dense', 50, Infinity]];   // sand, by N (after Terzaghi and Peck)
const CLS = CLASSES.findIndex(([, a, b]) => N >= a && N < b);      // the class of the example
const LOG = [[1.5, [2, 3, 4]], [3.0, [3, 5, 6]], [DEPTH_M, BLOWS], [6.0, [6, 10, 12]]];   // the borehole log of the question: depth (m) and blows of each test (example values)
const SAMPLER = { od: 51, id: 35, shoe: 60, taper: 30 }, ROD_MM = 44, BORE_MM = 100;   // as drawn (mm): split-spoon sampler, drill rods, borehole
const HAMMER = { w: 250, h: 210 }, ANVIL = { w: 170, h: 60 }, STICK0 = 560;            // as drawn (mm): hammer, anvil, and how far the anvil stands above the ground before the drive
const rangeOf = ([, a, b]) => (b === Infinity ? `over ${a}` : `${a} – ${b}`);

// ---------- story ----------
// 0-3.8 the question, on a borehole log | -7.4 the test | -13.6 the sampler and its three steps | -21.5 the hammer, and the first blow |
// -32.3 the count, step by step | -36.3 the seating drive | -41.3 N | -45.8 what it means in sand | the takeaway
const T_SPT = 4.3, T_SAMP = 7.4, T_STEPS = 10.0, T_HAM = 13.6, T_KG = 15.3, T_MM = 17.6, T_DROP = 20.5, T_CNT = 21.5, T_S2 = 24.3, T_S3 = 27.6,
  T_SEAT = 32.3, T_OUT = 34.3, T_N = 36.3, T_SUM = 38.3, T_SAND = 41.3, T_ROW = 42.7, T_END = 45.8, T_NOTE = 47.6, T_FIN = 51.3;
// The blows: when each one lands, the step it belongs to, and the length of its lift-and-fall cycle. The first is shown slowly and
// falls in real time; the others are a time-lapse.
const FALL_S = Math.sqrt(2 * DROP_MM / 1000 / G);                   // time of a free fall over 760 mm (s)
const HITS = [{ t: T_DROP + FALL_S, step: 0, cyc: 0 }];
for (let i = 1; i < BLOWS[0]; i++) HITS.push({ t: T_CNT + 0.45 + 0.55 * i, step: 0, cyc: 0.55 });
for (let i = 0; i < BLOWS[1]; i++) HITS.push({ t: T_S2 + 0.6 + 0.36 * i, step: 1, cyc: 0.36 });
for (let i = 0; i < BLOWS[2]; i++) HITS.push({ t: T_S3 + 0.5 + 0.32 * i, step: 2, cyc: 0.32 });
function rigAt(t) {                                                // penetration of the sampler (mm), blows counted in each step, lift of the hammer (mm), time since the last blow
  let pen = 0, last = -9, step = 0; const cnt = BLOWS.map(() => 0);
  for (const h of HITS) if (t >= h.t) { pen += STEP_MM / BLOWS[h.step] * eOut(ramp(t, h.t, h.t + 0.1)); cnt[h.step]++; last = h.t; step = h.step; }
  const nx = HITS.find(h => t < h.t); let lift = 0;
  if (nx && !nx.cyc) lift = t < T_DROP ? DROP_MM * eInOut(ramp(t, T_HAM + 0.4, T_HAM + 1.2)) : DROP_MM * (1 - Math.pow(ramp(t, T_DROP, nx.t), 2));
  else if (nx) { const t1 = nx.t - Math.min(0.16, nx.cyc * 0.42); lift = t < t1 ? DROP_MM * eInOut(ramp(t, nx.t - nx.cyc + 0.05, t1)) : DROP_MM * (1 - Math.pow(ramp(t, t1, nx.t), 2)); }
  return { pen, cnt, lift, age: t - last, step };
}

// ---------- the picture ----------
const YG = 1090, KS = 0.36, XR = 215;                              // ground surface (px), px per mm at the surface, axis of the rods
const MAST = { x: 147, top: 472, r: 15 }, WINCH = { x: 105, y: YG - 42, r: 19 };   // the mast beside the rods with its pulley, and the winch that lifts the hammer
const CARD = { x: 500, y: 600, w: 440, h: 890 };                   // the card on the right
const KC = 1.08, XB = CARD.x + 140, YB = 930, VTOP = CARD.y + 64;  // close-up: px per mm, axis of the borehole, its bottom, top of the view
const MAG = Math.round(KC / KS * 100) / 100;                       // how many times larger the close-up is drawn
const CELL = { x: CARD.x + 216, w: 212 }, STEP_PX = STEP_MM * KC;  // the counters beside the three steps
const BREAK_Y = 1262;                                              // where the borehole is drawn broken
const NOTE_X = 196;                                                // notes under the headline start to the right of the mast
const HALO = 'rgba(255,253,248,0.95)', STEEL = '#3B4B5E', STEELD = '#2B3540', RODC = '#9AA5AF', AIR = '#F3EDDF';
let BG, SAND;
function init() {
  BG = gw.makeGround({ yg: YG, strata: [{ to: H, kind: 'sand' }], seed: 93 });
  SAND = gw.makeGround({ yg: 0, strata: [{ to: H, kind: 'sand' }], seed: 47, grass: false, topsoil: false });
}
function card(ctx, x, y, w, h, r = 26) {
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.28)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 9; ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.stroke();
}
function leader(ctx, x1, y1, x2, y2, alpha) {
  ctx.save(); ctx.globalAlpha *= alpha; ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 3; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.beginPath(); ctx.arc(x2, y2, 5, 0, 6.2832); ctx.fill(); ctx.restore();
}
function dim(ctx, x, y0, y1, alpha, color = C.ink, tick = 12, w = 4) {   // a vertical dimension line
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'butt'; ctx.strokeStyle = color; ctx.lineWidth = w;
  ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y1); ctx.moveTo(x - tick, y0); ctx.lineTo(x + tick, y0); ctx.moveTo(x - tick, y1); ctx.lineTo(x + tick, y1); ctx.stroke(); ctx.restore();
}
function vtext(ctx, str, x, y, size, o) {                          // text read from below, centred on (x, y)
  ctx.save(); ctx.translate(x, y); ctx.rotate(-Math.PI / 2); drawRich(ctx, str, 0, size * 0.35, size, { align: 'center', ...o }); ctx.restore();
}

// ---------- at the surface: borehole, rods, anvil, guide rod, hammer ----------
function drawRig(ctx, t, R) {
  const ya = YG - (STICK0 - R.pen) * KS, ah = ANVIL.h * KS, bw = BORE_MM * KS / 2, rw = ROD_MM * KS / 2;   // top of the anvil
  const hb = ya - R.lift * KS, hw = HAMMER.w * KS, hh = HAMMER.h * KS, px = MAST.x + 7, py = MAST.top + 6;   // bottom of the hammer; the pulley
  ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.fillStyle = '#B9C1C9'; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.rect(MAST.x - 7, MAST.top, 14, YG - MAST.top); ctx.fill(); ctx.stroke();   // the mast
  ctx.fillStyle = '#66727F'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(WINCH.x - 33, WINCH.y - 34, 66, 76, 7); ctx.fill(); ctx.stroke();                          // the winch
  ctx.fillStyle = STEELD; ctx.fillRect(WINCH.x - 42, YG - 8, 104, 9);
  ctx.strokeStyle = '#6E5A3E'; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(WINCH.x + WINCH.r - 2, WINCH.y); ctx.lineTo(px - MAST.r, py); ctx.moveTo(px + MAST.r, py); ctx.lineTo(XR - hw / 2 + 12, hb - hh - 4); ctx.stroke();   // the rope
  ctx.fillStyle = '#D5DADF'; ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
  for (const [x, y, r] of [[WINCH.x, WINCH.y, WINCH.r], [px, py, MAST.r]]) { ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.stroke(); }
  ctx.fillStyle = C.ink; for (const [x, y] of [[WINCH.x, WINCH.y], [px, py]]) { ctx.beginPath(); ctx.arc(x, y, 5, 0, 6.2832); ctx.fill(); }
  ctx.lineCap = 'butt';
  ctx.fillStyle = AIR; ctx.fillRect(XR - bw, YG - 3, 2 * bw, H - YG + 3);                                  // the borehole
  ctx.strokeStyle = 'rgba(70,52,28,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(XR - bw, YG); ctx.lineTo(XR - bw, H); ctx.moveTo(XR + bw, YG); ctx.lineTo(XR + bw, H); ctx.stroke();
  ctx.fillStyle = STEELD; for (const sg of [-1, 1]) ctx.fillRect(XR + sg * (bw + 3) - 3, YG - 12, 6, 40);   // a short casing at the top
  ctx.fillStyle = RODC; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.rect(XR - rw, ya + ah - 2, 2 * rw, H - ya); ctx.fill(); ctx.stroke();   // drill rods
  ctx.fillStyle = STEEL; for (let d = 330; ya + ah + d * KS < H; d += 1500) ctx.fillRect(XR - rw - 3, ya + ah + d * KS - 7, 2 * rw + 6, 14);                    // their couplings
  ctx.drawImage(BG, XR - 48, BREAK_Y - 13, 96, 26, XR - 48, BREAK_Y - 13, 96, 26);                             // a break: the borehole is much deeper than this picture shows
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.lineJoin = 'miter';
  for (const dy of [-14, 14]) { ctx.beginPath(); ctx.moveTo(XR - 46, BREAK_Y + dy + 6); ctx.lineTo(XR - 13, BREAK_Y + dy - 5); ctx.lineTo(XR + 6, BREAK_Y + dy + 10); ctx.lineTo(XR + 15, BREAK_Y + dy - 10); ctx.lineTo(XR + 46, BREAK_Y + dy + 4); ctx.stroke(); }
  ctx.lineJoin = 'round';
  const gt = ya - (DROP_MM + HAMMER.h + 50) * KS;                                                          // guide rod
  ctx.fillStyle = '#C9CED4'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.rect(XR - 5, gt, 10, ya - gt); ctx.fill(); ctx.stroke();
  ctx.fillStyle = STEELD; ctx.beginPath(); ctx.roundRect(XR - 13, gt - 9, 26, 11, 3); ctx.fill();
  ctx.beginPath(); ctx.roundRect(XR - ANVIL.w * KS / 2, ya, ANVIL.w * KS, ah, 4); ctx.fill();              // anvil
  ctx.fillStyle = STEEL; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(XR - hw / 2, hb - hh, hw, hh, 9); ctx.fill(); ctx.stroke();   // hammer
  ctx.fillStyle = 'rgba(255,255,255,0.2)'; ctx.fillRect(XR - hw / 2 + 9, hb - hh + 9, 8, hh - 18);
  ctx.fillStyle = C.ink; ctx.fillRect(XR - hw / 2 + 7, hb - hh - 7, 10, 7);
  const hg = vis(t, T_KG - 0.2, T_DROP, 0.4, 0.12).a;                                                      // a glow while it is introduced
  if (hg > 0.01) { ctx.save(); ctx.globalAlpha = hg * (0.45 + 0.3 * Math.sin(S.amb * 4.2)); ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.beginPath(); ctx.roundRect(XR - hw / 2 - 8, hb - hh - 8, hw + 16, hh + 16, 15); ctx.stroke(); ctx.restore(); }
  if (R.age >= 0 && R.age < 0.13) {                                                                        // the blow
    ctx.globalAlpha = 1 - R.age / 0.13; ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath();
    for (const sg of [-1, 1]) for (const dy of [-0.55, 0, 0.55]) { const x0 = XR + sg * (hw / 2 + 8), y0 = ya + 2; ctx.moveTo(x0 + sg * 6, y0 + 6 * dy); ctx.lineTo(x0 + sg * 26, y0 + 26 * dy); }
    ctx.stroke();
  }
  ctx.restore();
  return { ya, hb, hh, hw };
}
function drawRigLabels(ctx, t, R, g) {
  const v = vis(t, T_SPT + 0.5, T_HAM - 0.1);                      // what is what
  if (v.a > 0.01) {
    [['hammer', g.hb - g.hh / 2, XR + g.hw / 2 + 2], ['drill rods', YG - 62, XR + 10], ['borehole', YG + 96, XR + 19]].forEach(([s, y, x], i) => {
      const w = vis(t, T_SPT + 0.5 + 0.15 * i, T_HAM - 0.1);
      if (w.a > 0.01) { leader(ctx, 300, y, x, y, w.a); pill(ctx, 296, y, s, 30, { align: 'left', h: 50, padX: 14, alpha: w.a }); }
    });
  }
  const kv = vis(t, T_KG, T_DROP + 0.05, 0.45, 0.15);             // the standard blow: mass and fall
  if (kv.a > 0.01) { const y = g.ya - DROP_MM * KS - g.hh / 2; leader(ctx, 300, y, XR + g.hw / 2 + 2, y, kv.a); pill(ctx, 296, y, `<o>${HAMMER_KG} kg</o>`, 36, { font: 'TB', align: 'left', h: 58, padX: 15, alpha: kv.a }); }
  const mv = vis(t, T_MM, T_DROP + 0.05, 0.45, 0.15);
  if (mv.a > 0.01) {
    dim(ctx, 290, g.ya, g.ya - DROP_MM * KS, mv.a);
    pill(ctx, 306, g.ya - DROP_MM * KS / 2 + 12, `<o>${DROP_MM} mm</o>`, 36, { font: 'TB', align: 'left', h: 58, padX: 15, alpha: mv.a });
  }
}

// ---------- the card: borehole log, close-up of the sampler, density terms ----------
function drawLog(ctx, t, a) {
  if (a < 0.01) return;
  const x = CARD.x, top = CARD.y + 150, bot = CARD.y + CARD.h - 40, k = (bot - top) / 7, sx = x + 152, sw = 84;   // 7 m of borehole
  ctx.save(); ctx.globalAlpha *= a;
  drawRich(ctx, 'Borehole log', x + 28, CARD.y + 58, 38, { font: 'TB' });
  drawRich(ctx, 'depth', x + 132, CARD.y + 118, 30, { color: C.soft, align: 'right' }); drawRich(ctx, 'soil', sx + sw / 2, CARD.y + 118, 30, { color: C.soft, align: 'center' });
  drawRich(ctx, 'SPT', x + 268, CARD.y + 118, 30, { color: C.soft });
  ctx.save(); ctx.beginPath(); ctx.rect(sx, top, sw, bot - top); ctx.clip(); ctx.drawImage(SAND, 120, 300, sw, bot - top, sx, top, sw, bot - top);
  ctx.fillStyle = 'rgba(134,100,52,0.85)'; ctx.fillRect(sx, top, sw, 0.3 * k); ctx.restore();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.strokeRect(sx, top, sw, bot - top);
  vtext(ctx, 'sand', sx + sw / 2 - 2, top + 2.3 * k, 30, { font: 'TB', halo: 'rgba(238,220,168,0.9)', haloW: 8 });
  LOG.forEach(([d, b]) => {
    const y = top + d * k, on = b === BLOWS;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx - 12, y); ctx.lineTo(sx, y); ctx.stroke();
    drawRich(ctx, `${d.toFixed(1)} m`, x + 132, y + 11, 30, { font: 'TB', align: 'right' });
    ctx.fillStyle = C.ink; ctx.fillRect(sx + sw - 14, y, 14, DRIVE_MM / 1000 * k);                         // the 450 mm of the test
    if (on) {
      const p = 0.5 + 0.5 * Math.sin(S.amb * 4.2);
      ctx.save(); ctx.fillStyle = 'rgba(221,78,14,0.10)'; ctx.strokeStyle = C.eff; ctx.lineWidth = 5 + 2 * p; ctx.beginPath(); ctx.roundRect(x + 252, y - 36, 174, 72, 36); ctx.fill(); ctx.stroke(); ctx.restore();
    }
    drawRich(ctx, on ? `<o><m>N</m> = ${nValue(b)}</o>` : `<m>N</m> = ${nValue(b)}`, x + 339, y + 15, on ? 44 : 38, { font: 'TB', align: 'center', alpha: on ? 1 : 0.55 });
  });
  ctx.restore();
}
function cellAt(i) { return { x: CELL.x, y: YB + i * STEP_PX + 8, w: CELL.w, h: STEP_PX - 16 }; }
function drawClose(ctx, t, R, a) {
  if (a < 0.01) return;
  const x0 = CARD.x + 3, x1 = CARD.x + CARD.w - 3, y1 = CARD.y + CARD.h - 3, tip = YB + R.pen * KC;
  const BW = BORE_MM * KC / 2, RO = SAMPLER.od * KC / 2, RI = SAMPLER.id * KC / 2;
  ctx.save(); ctx.globalAlpha *= a;
  drawRich(ctx, `${MAG}× close-up · ${DEPTH_M} m down`, CARD.x + 26, CARD.y + 43, 30, { color: C.soft });
  ctx.save(); ctx.beginPath(); ctx.roundRect(x0, VTOP, x1 - x0, y1 - VTOP, [0, 0, 23, 23]); ctx.clip();
  ctx.drawImage(SAND, 300, 500, x1 - x0, y1 - VTOP, x0, VTOP, x1 - x0, y1 - VTOP);                         // the soil
  ctx.fillStyle = AIR; ctx.fillRect(XB - BW, VTOP, 2 * BW, YB - VTOP);                                     // the borehole
  ctx.strokeStyle = 'rgba(70,52,28,0.85)'; ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(XB - BW, VTOP); ctx.lineTo(XB - BW, YB); ctx.lineTo(XB + BW, YB); ctx.lineTo(XB + BW, VTOP); ctx.stroke();
  for (let i = 1; i <= BLOWS.length; i++) {                                                               // the three steps
    const v = vis(t, T_STEPS + 0.45 * (i - 1), null, 0.4); if (v.a < 0.01) continue;
    ctx.save(); ctx.globalAlpha *= v.a; ctx.strokeStyle = 'rgba(19,32,44,0.7)'; ctx.lineWidth = 3; ctx.setLineDash([10, 9]);
    ctx.beginPath(); ctx.moveTo(CARD.x + 44, YB + i * STEP_PX); ctx.lineTo(CELL.x - 6, YB + i * STEP_PX); ctx.stroke(); ctx.restore();
  }
  const seated = ramp(t, T_OUT, T_OUT + 0.5);                                                     // the seating step is set aside
  if (seated > 0.01) { ctx.fillStyle = `rgba(252,249,242,${(0.55 * seated).toFixed(3)})`; ctx.fillRect(x0, YB + 2, x1 - x0, STEP_PX - 3); }
  if (tip > YB + 0.5) { ctx.fillStyle = 'rgba(221,78,14,0.26)'; ctx.fillRect(XB - RI, YB, 2 * RI, tip - YB); }   // the soil that has entered the sampler
  ctx.fillStyle = '#E2DAC8'; ctx.fillRect(XB - RI, VTOP, 2 * RI, YB - VTOP);                               // its bore, still empty above
  ctx.strokeStyle = 'rgba(70,52,28,0.85)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(XB - RI, YB); ctx.lineTo(XB + RI, YB); ctx.stroke();
  const glow = vis(t, T_SAMP + 0.3, T_STEPS - 0.1).a;                                                     // a glow while it is introduced
  if (glow > 0.01) { ctx.save(); ctx.globalAlpha *= glow * (0.45 + 0.3 * Math.sin(S.amb * 4.2)); ctx.strokeStyle = C.eff; ctx.lineWidth = 9; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(XB - RO - 7, VTOP); ctx.lineTo(XB - RO - 7, tip - SAMPLER.taper * KC + 2); ctx.lineTo(XB - RI - 3, tip + 9); ctx.lineTo(XB + RI + 3, tip + 9); ctx.lineTo(XB + RO + 7, tip - SAMPLER.taper * KC + 2); ctx.lineTo(XB + RO + 7, VTOP); ctx.stroke(); ctx.restore(); }
  for (const sg of [-1, 1]) {                                                                             // its walls, with the driving shoe
    ctx.beginPath(); ctx.moveTo(XB + sg * RO, VTOP - 8); ctx.lineTo(XB + sg * RO, tip - SAMPLER.taper * KC); ctx.lineTo(XB + sg * RI, tip); ctx.lineTo(XB + sg * RI, VTOP - 8); ctx.closePath();
    ctx.fillStyle = STEEL; ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5; ctx.stroke();
    ctx.fillStyle = STEELD; ctx.beginPath(); ctx.moveTo(XB + sg * RO, tip - SAMPLER.shoe * KC); ctx.lineTo(XB + sg * RO, tip - SAMPLER.taper * KC); ctx.lineTo(XB + sg * RI, tip); ctx.lineTo(XB + sg * RI, tip - SAMPLER.shoe * KC); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  ctx.restore();
  // the three steps: their length on the left, their blows on the right
  const nv = vis(t, T_N + 0.55, null), gone = ramp(t, T_N + 0.2, T_N + 0.5);
  for (let i = 0; i < BLOWS.length; i++) {
    const v = vis(t, T_STEPS + 0.45 * i, null, 0.4), ya = YB + i * STEP_PX, yb = ya + STEP_PX, c = cellAt(i);
    const seat = i === 0 ? ramp(t, T_OUT, T_OUT + 0.5) : 0, sum = i > 0 ? ramp(t, T_N + 0.2, T_N + 0.7) : 0;
    if (v.a < 0.01) continue;
    const da = v.a * (i > 0 ? 1 - gone : 1);
    dim(ctx, CARD.x + 58, ya, yb, da, seat > 0.5 ? C.faint : C.ink);
    vtext(ctx, `${STEP_MM} mm`, CARD.x + 28, (ya + yb) / 2, 30, { font: 'TB', alpha: da, color: seat > 0.5 ? C.faint : C.ink });
    const cv = vis(t, T_STEPS + 1.5 + 0.12 * i, null, 0.4); if (cv.a < 0.01) continue;                     // the counter
    ctx.save(); ctx.globalAlpha *= cv.a; ctx.translate(0, cv.dy * 0.4);
    ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.2)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4;
    ctx.fillStyle = sum > 0 ? gw.mix('#FFFDF8', C.eff, sum) : (seat > 0 ? gw.mix('#FFFDF8', '#E9E3D6', seat) : C.paper); ctx.beginPath(); ctx.roundRect(c.x, c.y, c.w, c.h, 22); ctx.fill(); ctx.restore();
    ctx.strokeStyle = sum > 0.5 ? C.eff : 'rgba(19,32,44,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(c.x, c.y, c.w, c.h, 22); ctx.stroke();
    const n = R.cnt[i], live = R.step === i && R.age >= 0 && R.age < 0.16 && n > 0, sc = live ? 1 + 0.2 * (1 - R.age / 0.16) : 1;
    const col = sum > 0.5 ? '#FFFFFF' : (seat > 0.5 ? C.faint : (n ? C.ink : C.faint)), tcol = sum > 0.5 ? '#FFFFFF' : (seat > 0.5 ? C.faint : C.soft), by = c.y + c.h / 2 + 30 - 24 * seat;
    ctx.save(); ctx.translate(c.x + 64, by); ctx.scale(sc, sc); const r = drawRich(ctx, String(n), 0, 0, 88, { font: 'HD', align: 'center', color: col }); ctx.restore();
    drawRich(ctx, n === 1 ? 'blow' : 'blows', c.x + 108, by - 18, 32, { color: tcol });
    if (seat > 0.01) {                                             // struck out, with the reason
      ctx.save(); ctx.globalAlpha *= seat; ctx.strokeStyle = C.soft; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(c.x + 26, by - 20); ctx.lineTo(c.x + c.w - 16, by - 38); ctx.stroke(); ctx.restore();
      drawRich(ctx, 'left out', c.x + c.w / 2, c.y + c.h - 18, 30, { font: 'TB', color: C.soft, align: 'center', alpha: seat });
    }
    ctx.restore();
  }
  if (nv.a > 0.01) {                                               // N: the blows of the last 300 mm
    dim(ctx, CARD.x + 58, YB + STEP_PX, YB + 3 * STEP_PX, nv.a, C.eff, 12, 5);
    vtext(ctx, `<o>last ${COUNTED_MM} mm</o>`, CARD.x + 28, YB + 2 * STEP_PX, 32, { font: 'TB', alpha: nv.a });
  }
  const sv = vis(t, T_SAMP + 0.5, T_N + 0.2);                      // the sampler, named
  if (sv.a > 0.01) {
    leader(ctx, CELL.x + 2, YB - 164, XB + RO + 2, YB - 164, sv.a);
    drawRich(ctx, 'split-spoon', CELL.x + 14, YB - 170, 30, { font: 'TB', alpha: sv.a }); drawRich(ctx, 'sampler', CELL.x + 14, YB - 132, 30, { font: 'TB', alpha: sv.a });
  }
  const rv = vis(t, T_SUM, null);                                  // the result
  if (rv.a > 0.01) {
    const pl = pill(ctx, CELL.x + CELL.w / 2, YB - 138 + rv.dy * 0.5, `<w><m>N</m> = ${N}</w>`, 50, { font: 'TB', bg: C.eff, h: 84, padX: 22, alpha: rv.a });
    ctx.save(); ctx.globalAlpha *= rv.a * (0.3 + 0.3 * Math.sin(S.amb * 4.2)); ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(pl.left - 8, YB - 138 - pl.h / 2 - 8, pl.w + 16, pl.h + 16, pl.h / 2 + 8); ctx.stroke(); ctx.restore();   // it breathes while the line is spoken
  }
  ctx.restore();
}
const ROWH = 142, TTOP = CARD.y + 140;
function grains(ctx, x, y, s, i) {                                 // the same grains, packed more and more closely
  const rnd = mulberry32(31 + i), r = 11.5, f = [1.5, 1.34, 1.2, 1.09, 1.0][i], a = 2 * r * f, jit = (f - 1) * r * 1.1;
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, s, s, 14); ctx.fillStyle = '#F6EFDE'; ctx.fill(); ctx.clip();
  for (let row = -1; row * a * 0.866 < s + a; row++) for (let col = -1; col * a < s + a; col++) {
    const gx = x + col * a + (row % 2 ? a / 2 : 0) + (rnd() - 0.5) * 2 * jit, gy = y + row * a * 0.866 + (rnd() - 0.5) * 2 * jit;
    ctx.fillStyle = C.grain[Math.floor(rnd() * C.grain.length)]; ctx.strokeStyle = C.grainEdge; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.arc(gx, gy, r * (0.74 + 0.26 * rnd()), 0, 6.2832); ctx.fill(); ctx.stroke();
  }
  ctx.restore(); ctx.strokeStyle = 'rgba(19,32,44,0.75)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(x, y, s, s, 14); ctx.stroke();
}
function drawTable(ctx, t, a) {
  if (a < 0.01) return;
  const x = CARD.x;
  ctx.save(); ctx.globalAlpha *= a;
  drawRich(ctx, 'Sand, by its <m>N</m> value', x + 28, CARD.y + 58, 36, { font: 'TB' });
  drawRich(ctx, 'after Terzaghi & Peck', x + 28, CARD.y + 102, 30, { color: C.soft });
  CLASSES.forEach((cl, i) => {
    const y = TTOP + i * ROWH, on = i === CLS, v = vis(t, T_SAND + 0.5 + 0.1 * i, null), hl = on ? eOut(ramp(t, T_ROW, T_ROW + 0.5)) : 0;
    if (v.a < 0.01) return;
    ctx.save(); ctx.globalAlpha *= v.a;
    if (i) { ctx.strokeStyle = 'rgba(19,32,44,0.22)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x + 50, y); ctx.lineTo(x + CARD.w - 22, y); ctx.stroke(); }
    if (hl > 0.01) {
      ctx.save(); ctx.globalAlpha *= hl; ctx.fillStyle = C.eff; ctx.beginPath(); ctx.roundRect(x + 46, y + 7, CARD.w - 60, ROWH - 14, 20); ctx.fill();
      ctx.globalAlpha *= 0.28 + 0.28 * Math.sin(S.amb * 4.2); ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(x + 40, y + 1, CARD.w - 48, ROWH - 2, 25); ctx.stroke(); ctx.restore();
    }
    const col = hl > 0.5 ? '#FFFFFF' : C.ink;
    drawRich(ctx, rangeOf(cl), x + 62, y + 62, 42, { font: 'TB', color: col });
    drawRich(ctx, cl[0], x + 62, y + 108, 34, { font: 'TB', color: hl > 0.5 ? '#FFFFFF' : C.soft });
    grains(ctx, x + CARD.w - 22 - 100, y + 21, 100, i);
    ctx.restore();
  });
  const av = eInOut(ramp(t, T_END + 0.3, T_END + 1.3));            // more blows, denser sand
  if (av > 0.01) arrow(ctx, x + 26, TTOP + 16, x + 26, lerp(TTOP + 60, TTOP + CLASSES.length * ROWH - 12, av), { w: 7, head: 24, color: C.eff, alpha: clamp(av * 4) });
  ctx.restore();
  const mv = vis(t, T_ROW + 0.2, null);                            // where the example falls
  if (mv.a > 0.01) {
    const y = TTOP + CLS * ROWH + ROWH / 2;
    pill(ctx, CARD.x - 44, y + mv.dy * 0.4, `<o><m>N</m> = ${N}</o>`, 44, { font: 'TB', align: 'right', h: 72, padX: 20, alpha: mv.a * a });
    const nx = 3 * Math.sin(S.amb * 4.2); arrow(ctx, CARD.x - 38 + nx, y, CARD.x - 6 + nx, y, { w: 6, head: 18, color: C.eff, alpha: mv.a * a });
  }
}
function drawCard(ctx, t, R) {
  const a = eOut(ramp(t, -0.7, -0.25)); if (a < 0.01) return;
  const close = ramp(t, T_SPT, T_SPT + 0.6) * (1 - ramp(t, T_SAND - 0.1, T_SAND + 0.35));
  if (close > 0.01) {                                              // what the card shows is down the borehole
    ctx.save(); ctx.globalAlpha = close * a; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.setLineDash([9, 9]); ctx.lineDashOffset = -S.amb * 24;
    ctx.beginPath(); ctx.moveTo(XR + 24, 1330); ctx.lineTo(CARD.x - 30, 1330); ctx.stroke(); ctx.restore();
    arrow(ctx, CARD.x - 34, 1330, CARD.x - 6, 1330, { w: 3, head: 18, alpha: close * a });
  }
  ctx.save(); ctx.globalAlpha = a; card(ctx, CARD.x, CARD.y, CARD.w, CARD.h);
  drawLog(ctx, t, 1 - ramp(t, T_SPT - 0.35, T_SPT + 0.15));
  drawClose(ctx, t, R, close);
  ctx.restore();
  drawTable(ctx, t, ramp(t, T_SAND + 0.25, T_SAND + 0.8));
}

// ---------- scenes ----------
function note(ctx, t, tIn, tOut, text, x, y, size) {
  const v = vis(t, tIn, tOut); if (v.a > 0.005) drawRich(ctx, text, x, y + v.dy * 0.5, size, { font: 'TB', alpha: v.a });
}
function sceneText(ctx, t, R) {
  const o = { y: 338, size: 66, lh: 84, maxWidth: 860 }, o2 = { ...o, y: o.y + o.lh };
  headline(ctx, t, [`What does <o><m>N</m> = ${N}</o> mean`, 'on a borehole log?'], -0.8, T_SPT - 0.35, { size: 76, y: 340, lh: 92, maxWidth: 860 });
  headline(ctx, t, ['It comes from the <o>standard</o>', '<o>penetration test</o> (SPT).'], T_SPT, T_SAMP - 0.05, o);
  headline(ctx, t, ['A <o>hollow sampler</o> is driven', 'into the soil below a borehole.'], T_SAMP, T_STEPS - 0.05, { ...o, size: 63 });
  headline(ctx, t, ['It goes down in <o>three steps</o>', `of <o>${STEP_MM} mm</o>.`], T_STEPS, T_HAM - 0.05, o);
  headline(ctx, t, ['Every blow is the same:'], T_HAM, T_CNT - 0.05, o);
  headline(ctx, t, [`<o>${HAMMER_KG} kg</o>`], T_KG - 0.1, T_CNT - 0.05, o2);
  const kw = layoutRich(ctx, `${HAMMER_KG} kg`, 66, 'HD').width, mv = vis(t, T_MM - 0.1, T_CNT - 0.05);
  if (mv.a > 0.005) drawRich(ctx, ` falling <o>${DROP_MM} mm</o>.`, 80 + kw, o2.y + mv.dy, 66, { font: 'HD', alpha: mv.a });
  note(ctx, t, T_MM + 0.3, T_CNT - 0.05, `energy per blow: <o>${Math.round(E_BLOW)} J</o> <g>(free fall)</g>`, 300, 506, 34);
  headline(ctx, t, ['Count the blows'], T_CNT, T_SEAT - 0.05, o);
  const p = 'for each step: ', w0 = layoutRich(ctx, p, 66, 'HD').width; let x = 80 + w0;
  const fv = vis(t, T_CNT + 0.12, T_SEAT - 0.05); if (fv.a > 0.005) drawRich(ctx, p, 80, o2.y + fv.dy, 66, { font: 'HD', alpha: fv.a });
  BLOWS.forEach((b, i) => {                                         // each count is written when its step is complete
    const last = HITS.filter(h => h.step === i).pop().t, v = vis(t, last + 0.05, T_SEAT - 0.05), s = `<o>${b}</o>${i < BLOWS.length - 1 ? ', ' : '.'}`;
    if (v.a > 0.005) drawRich(ctx, s, x, o2.y + v.dy, 66, { font: 'HD', alpha: v.a });
    x += layoutRich(ctx, s, 66, 'HD').width;
  });
  headline(ctx, t, ['The first step only seats', 'the sampler: <g>left out</g>.'], T_SEAT, T_N - 0.05, o);
  headline(ctx, t, ['<o><m>N</m></o> is the sum of the other'], T_N, T_SAND - 0.05, o);
  headline(ctx, t, [`two: <o>${BLOWS[1]} + ${BLOWS[2]} = ${N}</o>.`], T_SUM - 0.1, T_SAND - 0.05, o2);
  headline(ctx, t, [`In sand, ${CLASSES[CLS][1]} to ${CLASSES[CLS][2]} means`, `<o>${CLASSES[CLS][0]}</o>.`], T_SAND, T_END - 0.05, o);
  headline(ctx, t, ['More blows mean', '<o>denser or stiffer</o> ground.'], T_END, null, o);
  note(ctx, t, T_NOTE, null, '<g>Before design, <m>N</m> is corrected for the</g>', NOTE_X, 512, 36);
  note(ctx, t, T_NOTE + 0.12, null, '<g>energy the hammer delivers (<m>N</m><s>60</s>).</g>', NOTE_X, 558, 36);
}

function draw(ctx, t) {
  const R = rigAt(t);
  ctx.drawImage(BG, 0, 0);
  const g = drawRig(ctx, t, R);
  drawCard(ctx, t, R);
  drawRigLabels(ctx, t, R, g);
  gw.chip(ctx, t, 'STANDARD PENETRATION TEST');
  sceneText(ctx, t, R);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, T_SAMP, T_HAM, T_CNT, T_S2, T_S3, T_SEAT, T_N, T_SAND, T_END, T_FIN], init, draw,
  info: () => ({
    inputs: { hammer_kg: HAMMER_KG, drop_mm: DROP_MM, g_m_s2: G, step_mm: STEP_MM, blows_per_step: BLOWS, depth_m: DEPTH_M },
    drive: { steps: BLOWS.length, total_mm: DRIVE_MM, counted_mm: COUNTED_MM, blows_in_all: HITS.length, seating_blows_left_out_of_N: BLOWS[0] },
    N: { value: N, shown: `N = ${BLOWS[1]} + ${BLOWS[2]} = ${N}`, blows_per_metre_of_the_counted_drive: +(N / (COUNTED_MM / 1000)).toFixed(2) },
    energy_per_blow_free_fall_J: +E_BLOW.toFixed(3), energy_shown: `${Math.round(E_BLOW)} J`, free_fall_time_s: +FALL_S.toFixed(4),
    sand_by_N: { classes: CLASSES.map(c => `${rangeOf(c)}: ${c[0]}`), example: `${N} -> ${CLASSES[CLS][0]} (${CLASSES[CLS][1]} to ${CLASSES[CLS][2]})` },
    borehole_log: LOG.map(([d, b]) => ({ depth_m: d, blows: b, N: nValue(b) })),
    average_advance_per_blow_mm: BLOWS.map(b => +(STEP_MM / b).toFixed(2)),
    blows_land_at_story_s: HITS.map(h => +h.t.toFixed(2)), penetration_at_the_end_mm: +rigAt(T_FIN).pen.toFixed(3), counts_at_the_end: rigAt(T_FIN).cnt,
    drawn: { surface_px_per_mm: KS, close_up_px_per_mm: KC, close_up_magnification: MAG, sampler_mm: SAMPLER, rods_mm: ROD_MM, borehole_mm: BORE_MM, hammer_mm: HAMMER,
      drop_px: DROP_MM * KS, step_px_close_up: STEP_PX, anvil_above_ground_mm: [STICK0, STICK0 - DRIVE_MM] } }) });
