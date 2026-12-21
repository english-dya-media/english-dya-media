'use strict';
// Short 07 - Plate load test: how the stiffness of the ground under a slab is measured, and why the answer depends on size.
// The ground under a slab is often modelled as a bed of springs (Winkler); their stiffness per unit area is the modulus of
// subgrade reaction, k_s = pressure / settlement (kN/m3). A plate load test measures it: a jack pushes a rigid steel plate
// into the ground against a reaction load, in steps, and a dial gauge on an independent reference beam reads the
// settlement. Here a 300 mm plate has settled 3.0 mm under 150 kPa: k_s = 150 kPa / 3.0 mm = 50 kPa/mm = 50 MN/m3.
// The plate only stresses the ground just below it: under the centre of a uniformly loaded circle of radius a (Boussinesq)
// the vertical stress is q [1 - (1 + (a/z)^2)^(-3/2)], which has fallen to 10 % of q at z = 1.85 diameters. A loaded area
// ten times wider stresses soil ten times deeper, and on uniform elastic ground it settles ten times more under the same
// pressure (s = q B (1 - nu^2) I / E, same I for the same shape), so its modulus is ten times lower: k_s is not a property
// of the soil alone.
// Read on 21 Dec 2026: DIN 18134 (loading plate, hydraulic jack, reaction such as a loaded truck, settlement measured from
// a frame whose supports stand clear of the plate, load applied in stages, k_s = sigma0 / s); the circle formula as eq. 3.13
// of the open textbook "Fundamentals of Foundation Engineering"; k_s = q / settlement as the Winkler spring constant and an
// influence depth of about twice the width (Terzaghi, Peck & Mesri 1996, quoted in a course text); k_s = E / (B (1 - nu^2) ...)
// (Bowles; Meyerhof & Baike, listed in a review paper); STRUCTURE magazine, "Subgrade modulus revisited" (k_s is not a soil
// property; Terzaghi 1955 scaled plate values by the size of the footing: clay k_s = k_1 B_1 / B, which is the uniform elastic
// case shown here, and sand k_s = k_1 ((B + B_1) / 2B)^2, a drop by a factor of 3.3 for B = 3 m, quoted in the caption).
// An independent review recomputed every number and checked the set-up against DIN 18134 and ASTM D1196: the supports of the
// reference beam must stand clear of the plate and of the reaction supports, so here they are outside the picture.
const gw = require('../../lib/gw');
const { H, C, S, clamp, lerp, ramp, eOut, eInOut, vis, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const D_PLATE = 0.3;                                               // diameter of the steel plate (m)
const STEPS = [[50, 0.9], [100, 1.9], [150, 3.0]];                 // the test: pressure under the plate (kPa), settlement read at the end of the step (mm)
const [Q, S_PLATE] = STEPS[STEPS.length - 1];                      // the last step is the one evaluated
const modulus = (q, s) => q / s;                                   // kPa per mm, which is MN/m3: 1 kPa/mm = 1 kN/m2 / 0.001 m = 1000 kN/m3
const KS_PLATE = modulus(Q, S_PLATE);
const LOAD = Q * Math.PI * D_PLATE * D_PLATE / 4;                  // force on the plate at that step (kN)
const RATIO = 10, B_FOOT = +(D_PLATE * RATIO).toFixed(6);          // a footing of the same shape, ten times wider (m)
// Uniform elastic ground: under a given pressure the settlement is proportional to the width of the loaded area.
const S_FOOT = S_PLATE * RATIO, KS_FOOT = modulus(Q, S_FOOT);
// The pressure bulb: vertical stress below a uniformly loaded circle (Boussinesq), as a fraction of the pressure on it.
const onAxis = zD => 1 - Math.pow(1 + 0.25 / (zD * zD), -1.5);     // under the centre, zD diameters down
const depthOf = f => 0.5 / Math.sqrt(Math.pow(1 - f, -2 / 3) - 1); // depth (in diameters) at which it has fallen to the fraction f
const EDGE = 0.1, ZB = depthOf(EDGE);                              // the bulb is drawn down to 10 % of the pressure
function stress(rD, zD) {                                          // rD diameters from the axis: point loads summed over the circle
  const n = zD < 0.12 ? 120 : 44, m = zD < 0.12 ? 120 : 44; let sum = 0;
  for (let i = 0; i < n; i++) {
    const rho = (i + 0.5) * 0.5 / n;
    for (let j = 0; j < m; j++) sum += rho / Math.pow(rho * rho + rD * rD - 2 * rho * rD * Math.cos((j + 0.5) * Math.PI / m) + zD * zD, 2.5);
  }
  return 3 * zD * zD * zD / (2 * Math.PI) * sum * (0.5 / n) * (Math.PI / m) * 2;
}
const LEVELS = [EDGE, 0.2, 0.4, 0.6, 0.8];
let ISO;                                                           // one contour per level: [[r, z], ...] from the edge of the load round to the axis (in diameters)
function contours() {
  ISO = LEVELS.map(f => {
    const zb = depthOf(f), n = 34, pts = [[0.5, 0]];
    for (let i = 1; i < n; i++) {
      const z = zb * i / n; let a = 0, b = 2.5;
      for (let k = 0; k < 24; k++) { const r = (a + b) / 2; if (stress(r, z) > f) a = r; else b = r; }
      pts.push([(a + b) / 2, z]);
    }
    const [rl, zl] = pts[pts.length - 1];                          // near the axis the outline is almost level: follow it inwards
    for (let j = 1; j < 9; j++) {
      const r = rl * (1 - j / 9); let a = zl, b = zb;
      for (let k = 0; k < 24; k++) { const z = (a + b) / 2; if (stress(r, z) > f) a = z; else b = z; }
      pts.push([r, (a + b) / 2]);
    }
    return [...pts, [0, zb]];
  });
}
const f1 = v => v.toFixed(1), MM = Math.round(D_PLATE * 1000), PCT = Math.round(EDGE * 100);
const fk = v => (Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toFixed(1));

// ---------- story ----------
// 0-3.8 the question | -8.05 a bed of springs | -13.65 the modulus | -19.05 the test | -21.95 the dial gauge | -27.5 loading in steps |
// -31.4 the result | -35.5 what the plate loads | -40.1 a footing ten times wider | -45.5 its settlement and its modulus | the takeaway
const T_SPR = 4.3, T_DEF = 8.05, T_FORM = 11.05, T_RIG = 13.65, T_JACK = 15.3, T_DIAL = 19.05, T_LOAD = 21.95, T_KS = 27.5, T_BULB = 31.4,
  T_WIDE = 35.5, T_GROW = 37.5, T_SET = 40.1, T_SINK = 41.3, T_KSF = 42.8, T_END = 45.5, T_FIN = 50.5;
const ST = [[0.1, 0.3, 0.8], [0.85, 0.3, 1.55], [1.6, 0.4, 3.8]].map(([a, up, end]) => [T_LOAD + a, up, T_LOAD + end]);   // each step: the pressure starts to rise, for how long, the reading is taken
const T_READ = ST[ST.length - 1][2];                               // the last reading is in
function testAt(t) {                                               // pressure under the plate (kPa), its settlement (mm), readings taken so far
  let q = 0, s = 0, done = 0;
  STEPS.forEach(([qk, sk], k) => {
    const [q0, s0] = k ? STEPS[k - 1] : [0, 0], [t0, up, t1] = ST[k], a = eInOut(ramp(t, t0, t0 + up));
    q += (qk - q0) * a; s += (sk - s0) * (0.5 * a + 0.5 * eOut(ramp(t, t0 + up, t1))); if (t >= t1) done = k + 1;   // half of the settlement comes as the pressure rises, the rest while it is held
  });
  return { q, s, done };
}

// ---------- the picture ----------
const YG = 920;                                                    // ground surface
const NEAR = 400, FAR = 100, CX_N = 540, CX_F = 236, XF_FAR = 640; // px per metre and the plate's x, close up and in the wide view; the footing's x in the wide view
const X_FOOT = (XF_FAR - CX_F) / FAR;                              // the footing stands this far to the right of the plate (m)
const EX_N = 6, EX_F = 3.2;                                        // settlement as drawn, px per mm in close-up units (15 and 8 times larger than life)
function camAt(t) { const p = eInOut(ramp(t, T_WIDE + 0.1, T_WIDE + 1.3)), Z = NEAR * Math.pow(FAR / NEAR, p); return { p, Z, k: Z / NEAR, cx: lerp(CX_N, CX_F, p) }; }
const HALO = 'rgba(255,253,248,0.95)', CONC = '#C9CDD2', STEEL = '#3B4B5E';
let BG;
function init() {
  BG = gw.makeGround({ yg: YG, strata: [{ to: H, kind: 'soil' }], seed: 71, grass: false, topsoil: false });
  contours();
}
function card(ctx, x, y, w, h, r = 26) {
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.28)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 9; ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.stroke();
}
function dim(ctx, x, y0, y1, alpha, tick = 14) {                   // a vertical dimension line
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'round';
  for (const [wd, col] of [[10, HALO], [4, C.ink]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y1); ctx.moveTo(x - tick, y0); ctx.lineTo(x + tick, y0); ctx.moveTo(x - tick, y1); ctx.lineTo(x + tick, y1); ctx.stroke(); }
  ctx.restore();
}
function leader(ctx, x1, y1, x2, y2, alpha) {
  ctx.save(); ctx.globalAlpha *= alpha; ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 3; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.beginPath(); ctx.arc(x2, y2, 5, 0, 6.2832); ctx.fill(); ctx.restore();
}

// ---------- the pressure bulbs ----------
function drawBulb(ctx, x, d, alpha, grow = 1) {                    // below a load d px wide, centred on x
  if (alpha < 0.01 || grow <= 0) return;
  ctx.save(); ctx.globalAlpha *= alpha;
  if (grow < 1) { ctx.beginPath(); ctx.arc(x, YG, lerp(0.4, 1.9, grow) * d, 0, 6.2832); ctx.clip(); }
  ISO.forEach((pts, i) => {
    ctx.beginPath(); pts.forEach(([r, z], k) => (k ? ctx.lineTo(x + r * d, YG + z * d) : ctx.moveTo(x + r * d, YG + z * d)));
    for (let k = pts.length - 2; k >= 0; k--) ctx.lineTo(x - pts[k][0] * d, YG + pts[k][1] * d);
    ctx.closePath(); ctx.fillStyle = i ? 'rgba(221,78,14,0.17)' : 'rgba(232,96,24,0.26)'; ctx.fill();
    if (!i || d > 90) { ctx.strokeStyle = i ? 'rgba(170,52,6,0.42)' : C.eff; ctx.lineWidth = (i ? 2.2 : 4) * clamp(d / 110, 0.55, 1.3); ctx.lineJoin = 'round'; ctx.stroke(); }
  });
  ctx.restore();
}
function drawBulbs(ctx, t, cam) {
  drawBulb(ctx, cam.cx, D_PLATE * cam.Z, vis(t, T_BULB + 0.3, null, 0.8).a);
  if (t > T_GROW) drawBulb(ctx, cam.cx + X_FOOT * cam.Z, B_FOOT * cam.Z, 1, eInOut(ramp(t, T_GROW + 0.2, T_GROW + 1.7)));
}

// ---------- the question, and the model: a slab on a bed of springs ----------
const SLAB = { x0: 220, x1: 860, th: 42 }, BASE = YG + 290, S_SLAB = 34, NSPR = 8;
function slabAt(t) {
  const beat = 0.5 - 0.5 * Math.cos(S.amb * 2.5), hook = 1 - ramp(t, 3.4, 3.9), on = eInOut(ramp(t, T_SPR + 0.9, T_SPR + 1.7));
  return { beat, hook, on, dy: 9 * beat * hook + S_SLAB * on };
}
function spring(ctx, x, y0, y1) {
  const a = y0 + 16, b = y1 - 16, n = 7;
  ctx.strokeStyle = C.eff; ctx.lineWidth = 10; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, a);
  for (let i = 0; i < n; i++) ctx.lineTo(x + (i % 2 ? -27 : 27), lerp(a, b, (i + 0.5) / n));
  ctx.lineTo(x, b); ctx.lineTo(x, y1); ctx.stroke();
}
function drawSlab(ctx, t) {
  const out = 1 - ramp(t, T_RIG - 0.05, T_RIG + 0.3); if (out < 0.01) return;
  const st = slabAt(t), top = YG - SLAB.th + st.dy, m = vis(t, T_SPR, null, 0.5).a;
  ctx.save(); ctx.globalAlpha = out;
  if (st.hook > 0.01) drawRich(ctx, '<o>?</o>', 540, 1330, 300, { font: 'HD', align: 'center', alpha: st.hook * (0.82 + 0.18 * Math.sin(S.amb * 2.5)), halo: HALO, haloW: 16 });
  if (m > 0.01) {                                                  // the model: springs in place of the ground
    ctx.save(); ctx.globalAlpha *= m;
    ctx.fillStyle = 'rgba(252,249,242,0.96)'; ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(150, YG - 3, 780, BASE - YG + 52, 12); ctx.fill(); ctx.stroke();
    for (let i = 0; i < NSPR; i++) spring(ctx, lerp(SLAB.x0 + 44, SLAB.x1 - 44, i / (NSPR - 1)), YG + st.dy, BASE);
    ctx.strokeStyle = C.ink; ctx.lineCap = 'butt'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(190, BASE + 3); ctx.lineTo(890, BASE + 3); ctx.stroke();
    ctx.lineWidth = 3; ctx.beginPath(); for (let x = 214; x <= 890; x += 28) { ctx.moveTo(x, BASE + 7); ctx.lineTo(x - 16, BASE + 27); } ctx.stroke();
    ctx.restore();
  }
  const sa = vis(t, T_DEF + 0.9, null).a * st.on;                  // where the slab stood, and how far it has gone down
  if (sa > 0.01) {
    ctx.save(); ctx.globalAlpha *= sa; ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([10, 9]);
    ctx.beginPath(); ctx.moveTo(90, YG - SLAB.th); ctx.lineTo(SLAB.x0 + 24, YG - SLAB.th); ctx.stroke(); ctx.restore();
    arrow(ctx, SLAB.x0 - 30, YG - SLAB.th + 1, SLAB.x0 - 30, top - 1, { w: 6, head: 16, color: C.blueText, alpha: sa });
    pill(ctx, 84, YG - SLAB.th - 38, '<b>settlement</b>', 30, { font: 'TB', align: 'left', h: 50, padX: 14, alpha: sa });
  }
  if (st.hook > 0.01) {                                            // what the slab carries, while the question is asked
    ctx.save(); ctx.globalAlpha *= st.hook; ctx.strokeStyle = C.ink; ctx.lineJoin = 'round';
    [[292, 2], [478, 3], [664, 2]].forEach(([x, n], k) => {
      ctx.fillStyle = '#6B4A2B'; ctx.fillRect(x - 6, top - 12, 136, 10);
      for (let i = 0; i < n; i++) {
        const y = top - 12 - (i + 1) * 76, bx = x + (i % 2 ? 6 : 0);
        ctx.fillStyle = (i + k) % 2 ? '#DDB57C' : '#C99A5B'; ctx.lineWidth = 4; ctx.beginPath(); ctx.rect(bx, y, 118, 74); ctx.fill(); ctx.stroke();
        ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(bx + 12, y + 12); ctx.lineTo(bx + 106, y + 62); ctx.moveTo(bx + 106, y + 12); ctx.lineTo(bx + 12, y + 62); ctx.stroke();
      }
    });
    ctx.restore();
  }
  ctx.fillStyle = CONC; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.rect(SLAB.x0, top, SLAB.x1 - SLAB.x0, SLAB.th); ctx.fill(); ctx.stroke();
  drawRich(ctx, 'slab', (SLAB.x0 + SLAB.x1) / 2, top + 32, 30, { font: 'TB', align: 'center' });
  const la = vis(t, T_SPR + 0.75, null, 0.35).a;                   // in the model the load is a pressure
  if (la > 0.01) for (let i = 0; i < 5; i++) {
    const x = (SLAB.x0 + SLAB.x1) / 2 + (i - 2) * 110, lift = 3 * Math.sin(S.amb * 3 + i);
    arrow(ctx, x, top - 100 - lift, x, top - 10 - lift, { w: 11, head: 28, outline: HALO, outlineW: 4, alpha: la });
  }
  pill(ctx, (SLAB.x0 + SLAB.x1) / 2, top - 144, 'pressure', 34, { font: 'TB', h: 54, alpha: vis(t, T_DEF + 0.3, null).a * st.on });
  ctx.restore();
}
function drawFormula(ctx, t) {                                     // modulus of subgrade reaction = pressure / settlement
  const v = vis(t, T_FORM, T_RIG - 0.05, 0.5); if (v.a < 0.01) return;
  const y = 534 + v.dy, fx = 654;
  ctx.save(); ctx.globalAlpha = v.a; card(ctx, 170, y, 740, 196, 30); ctx.restore();
  drawRich(ctx, '<o><m>k</m><s>s</s></o><p>  =</p>', 236, y + 128, 112, { font: 'TB', alpha: v.a });
  const pa = vis(t, T_FORM + 0.2, T_RIG - 0.05).a, ba = vis(t, T_FORM + 0.45, T_RIG - 0.05).a, sa = vis(t, T_FORM + 0.7, T_RIG - 0.05).a;
  drawRich(ctx, 'pressure', fx, y + 80, 60, { font: 'TB', align: 'center', alpha: pa });
  ctx.save(); ctx.globalAlpha = ba; ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(fx - 180, y + 104); ctx.lineTo(fx + 180, y + 104); ctx.stroke(); ctx.restore();
  drawRich(ctx, '<b>settlement</b>', fx, y + 164, 60, { font: 'TB', align: 'center', alpha: sa });
}

// ---------- the plate load test (drawn close up; the wide view shows it four times smaller) ----------
function drawRig(ctx, t, cam) {
  if (t < T_RIG) return;
  const T = testAt(t), sp = T.s * lerp(EX_N, EX_F, cam.p);         // how far the plate is drawn below the surface
  ctx.save(); ctx.translate(cam.cx, YG); ctx.scale(cam.k, cam.k); ctx.translate(-CX_N, -YG); ctx.lineJoin = 'round';
  const meas = 1 - ramp(cam.p, 0, 0.45), rb = vis(t, T_DIAL + 0.1, null, 0.5);
  if (rb.a * meas > 0.01) {                                        // the reference beam: independent of the loading frame, it passes behind the cribs and the jack;
    ctx.save(); ctx.globalAlpha = rb.a * meas;                     // its supports stand outside the picture, clear of the plate and of the reaction supports
    ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(-400, 842, 2400, 12); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  const ra = vis(t, T_RIG + 0.45, null, 0.5);                      // the reaction: a beam weighed down by blocks, on timber cribs clear of the plate
  if (ra.a > 0.01) {
    ctx.save(); ctx.globalAlpha = ra.a; ctx.translate(0, -ra.dy);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
    for (const x of [40, 980]) for (let i = 0; i < 5; i++) { ctx.fillStyle = i % 2 ? '#B98B55' : '#A47743'; ctx.beginPath(); ctx.rect(x + (i % 2 ? 0 : 7), 720 + i * 40, 60 - (i % 2 ? 0 : 14), 40); ctx.fill(); ctx.stroke(); }
    ctx.lineWidth = 4;
    for (const x of [115, 405, 695]) { ctx.fillStyle = '#BFC5CB'; ctx.beginPath(); ctx.roundRect(x, 576, 270, 88, 6); ctx.fill(); ctx.stroke(); ctx.fillStyle = 'rgba(19,32,44,0.16)'; ctx.fillRect(x + 4, 646, 262, 14); }
    ctx.fillStyle = '#2B3540'; ctx.beginPath(); ctx.rect(30, 664, 1020, 56); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.2)'; ctx.fillRect(30, 672, 1020, 5); ctx.fillRect(30, 707, 1020, 5);
    if (cam.p < 0.3) drawRich(ctx, 'reaction load', 540, 631, 32, { font: 'TB', align: 'center', alpha: 1 - ramp(cam.p, 0, 0.3) });
    ctx.restore();
  }
  const pa = vis(t, T_RIG + 0.1, null, 0.4), py = 898 + sp - pa.dy * 1.6;   // the plate
  ctx.save(); ctx.globalAlpha = pa.a; ctx.fillStyle = STEEL; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(480, py, 120, 22); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(486, py + 4, 108, 4); ctx.restore();
  const ja = vis(t, T_JACK, null, 0.4);                            // the jack between the plate and the beam
  if (ja.a > 0.01) {
    const bt = 802 + sp, rt = lerp(bt - 16, 720, eOut(ramp(t, T_JACK + 0.45, T_JACK + 0.95)));
    ctx.save(); ctx.globalAlpha = ja.a; ctx.strokeStyle = C.ink;
    ctx.fillStyle = '#D5DADF'; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(527, rt + 4, 26, bt - rt); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(517, rt, 46, 10, 3); ctx.fill();
    ctx.fillStyle = '#66727F'; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(510, bt, 60, 88, 7); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(518, bt + 8, 7, 70);
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(498, 888 + sp, 84, 11, 3); ctx.fill();
    ctx.restore();
    const pu = vis(t, T_JACK + 1.0, T_DIAL - 0.2).a;               // it pushes the plate down (and the beam up)
    if (pu > 0.01) for (const x of [470, 610]) { const b = 5 * Math.sin(S.amb * 4.2); arrow(ctx, x, 800 + b, x, 884 + b, { w: 10, head: 26, outline: HALO, outlineW: 4, alpha: pu }); }
  }
  const dg = vis(t, T_DIAL + 0.6, null, 0.4);                      // the dial gauge: fixed to the beam, its plunger resting on the plate
  if (dg.a * meas > 0.01) {
    ctx.save(); ctx.globalAlpha = dg.a * meas;
    ctx.strokeStyle = '#8B97A2'; ctx.lineWidth = 5; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(590, 856); ctx.lineTo(590, 895 + sp); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(590, 894 + sp, 4.5, 0, 6.2832); ctx.fill();
    ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(590, 798); ctx.lineTo(590, 842); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(577, 835, 26, 26, 5); ctx.fill();
    ctx.fillStyle = C.paper; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(590, 768, 32, 0, 6.2832); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 2.5; ctx.beginPath(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; ctx.moveTo(590 + 22 * Math.cos(a), 768 + 22 * Math.sin(a)); ctx.lineTo(590 + 27 * Math.cos(a), 768 + 27 * Math.sin(a)); } ctx.stroke();
    const an = -Math.PI / 2 + 2 * Math.PI * T.s / 3.6;
    ctx.strokeStyle = C.water; ctx.lineWidth = 4.5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(590, 768); ctx.lineTo(590 + 23 * Math.cos(an), 768 + 23 * Math.sin(an)); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(590, 768, 4.5, 0, 6.2832); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

// ---------- the load-settlement curve ----------
const CH = { x: 150, y: 1034, w: 780, h: 406, ox: 350, oy: 1372, sx: 140, sy: 1.6 };
const chX = s => CH.ox + s * CH.sx, chY = q => CH.oy - q * CH.sy;
function smooth(ctx, P) {
  ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]);
  for (let i = 0; i < P.length - 1; i++) {
    const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(P.length - 1, i + 2)];
    ctx.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
}
function drawChart(ctx, t, T) {
  const v = vis(t, T_DIAL + 2.0, T_BULB + 0.05, 0.5); if (v.a < 0.01) return;
  const xe = chX(S_PLATE), ye = chY(Q);
  ctx.save(); ctx.globalAlpha *= v.a; ctx.translate(0, v.dy);
  card(ctx, CH.x, CH.y, CH.w, CH.h);
  arrow(ctx, CH.ox, CH.oy, CH.ox, CH.y + 34, { w: 4, head: 16 }); arrow(ctx, CH.ox, CH.oy, CH.x + CH.w - 34, CH.oy, { w: 4, head: 16 });
  ctx.save(); ctx.translate(196, 1222); ctx.rotate(-Math.PI / 2); drawRich(ctx, 'pressure', 0, 0, 30, { font: 'TS', color: C.soft, align: 'center' }); ctx.restore();
  drawRich(ctx, 'settlement', CH.ox + 12, CH.oy + 44, 30, { font: 'TS', color: C.soft });
  if (t > ST[0][0]) {                                              // the path of the test: pressure up, then the plate goes on settling
    ctx.strokeStyle = 'rgba(19,32,44,0.3)'; ctx.lineWidth = 3; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(chX(0), chY(0));
    for (let u = ST[0][0]; u < Math.min(t, T_READ); u += 0.025) { const P = testAt(u); ctx.lineTo(chX(P.s), chY(P.q)); }
    ctx.lineTo(chX(T.s), chY(T.q)); ctx.stroke();
  }
  const pts = [[chX(0), chY(0)], ...STEPS.slice(0, T.done).map(([q, s]) => [chX(s), chY(q)])];   // the readings, one per step
  if (pts.length > 1) { ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineCap = 'round'; smooth(ctx, pts); ctx.stroke(); }
  const fv = vis(t, T_READ + 0.1, null);
  if (fv.a > 0.01) {                                               // the last reading, read off on both axes
    ctx.save(); ctx.globalAlpha *= fv.a; ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 3; ctx.setLineDash([9, 8]);
    ctx.beginPath(); ctx.moveTo(CH.ox, ye); ctx.lineTo(xe, ye); ctx.lineTo(xe, CH.oy); ctx.stroke(); ctx.restore();
    drawRich(ctx, `${Q} kPa`, CH.ox - 14, ye + 11, 30, { font: 'TB', align: 'right', alpha: fv.a });
    drawRich(ctx, `<b>${f1(S_PLATE)} mm</b>`, xe, CH.oy + 44, 30, { font: 'TB', align: 'center', alpha: fv.a });
  }
  const sv = eInOut(ramp(t, T_KS + 0.3, T_KS + 1.0));              // the modulus: the slope of the line to that reading
  if (sv > 0) {
    ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(chX(0), chY(0)); ctx.lineTo(lerp(chX(0), xe, 1.1 * sv), lerp(chY(0), ye, 1.1 * sv)); ctx.stroke();
    ctx.save(); ctx.translate(lerp(chX(0), xe, 0.6), lerp(chY(0), ye, 0.6)); ctx.rotate(Math.atan2(ye - chY(0), xe - chX(0)));
    drawRich(ctx, `<o>slope = ${fk(KS_PLATE)} kPa/mm</o>`, 0, 43, 31, { font: 'TB', align: 'center', alpha: vis(t, T_KS + 0.9, null).a }); ctx.restore();
  }
  pts.forEach((p, i) => { if (i) { ctx.fillStyle = i === STEPS.length ? C.eff : C.ink; ctx.beginPath(); ctx.arc(p[0], p[1], i === STEPS.length ? 11 : 9, 0, 6.2832); ctx.fill(); } });
  if (t > ST[0][0] && t < T_READ) { ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(chX(T.s), chY(T.q), 8, 0, 6.2832); ctx.fill(); ctx.stroke(); }
  ctx.restore();
}

// ---------- labels and readouts of the close-up ----------
function drawNear(ctx, t, cam) {
  const near = 1 - ramp(t, T_WIDE - 0.3, T_WIDE + 0.05); if (t < T_RIG || near < 0.01) return;
  const T = testAt(t);
  ctx.save(); ctx.globalAlpha = near;
  const jv = vis(t, T_JACK + 0.5, T_DIAL - 0.2);
  if (jv.a > 0.01) { leader(ctx, 420, 846, 504, 846, jv.a); pill(ctx, 420, 846, 'jack', 32, { align: 'right', h: 52, alpha: jv.a }); }
  const pv = vis(t, T_JACK + 1.2, T_BULB + 0.05);
  if (pv.a > 0.01) {
    ctx.save(); ctx.globalAlpha *= pv.a; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(482, 954); ctx.lineTo(598, 954); ctx.moveTo(482, 942); ctx.lineTo(482, 966); ctx.moveTo(598, 942); ctx.lineTo(598, 966); ctx.stroke(); ctx.restore();
    pill(ctx, 540, 998, `steel plate, ${MM} mm`, 30, { h: 50, alpha: pv.a });
  }
  pill(ctx, 120, 888, 'reference beam', 30, { align: 'left', h: 48, alpha: vis(t, T_DIAL + 0.5, T_DIAL + 1.9).a });
  const dv = vis(t, T_DIAL + 0.9, null);                           // what the dial gauge reads
  if (dv.a > 0.01) {
    leader(ctx, 716, 800, 626, 778, dv.a);
    drawRich(ctx, 'dial gauge', 806, 754, 30, { font: 'TS', color: C.soft, align: 'center', alpha: dv.a });
    pill(ctx, 806, 806, `<b>${f1(T.s)} mm</b>`, 40, { font: 'TB', h: 60, alpha: dv.a });
  }
  const qv = vis(t, T_DIAL + 2.2, null);                           // the pressure under the plate: the force of the jack over its area
  if (qv.a > 0.01) {
    leader(ctx, 352, 806, 506, 830, qv.a);
    drawRich(ctx, 'plate pressure', 262, 754, 30, { font: 'TS', color: C.soft, align: 'center', alpha: qv.a });
    pill(ctx, 262, 806, `${Math.round(T.q)} kPa`, 40, { font: 'TB', h: 60, alpha: qv.a });
  }
  drawChart(ctx, t, T);
  const bv = vis(t, T_BULB + 1.2, null), nv = vis(t, T_BULB + 1.5, null), zb = ZB * D_PLATE * NEAR;   // how deep the plate reaches
  if (bv.a > 0.01) {
    dim(ctx, 706, YG + 5, YG + zb, bv.a);
    pill(ctx, 730, YG + zb / 2, `≈ ${f1(ZB * D_PLATE)} m`, 36, { font: 'TB', align: 'left', h: 58, alpha: bv.a });
    drawRich(ctx, '<o>pressure bulb</o>', 540, YG + zb + 66, 40, { font: 'TB', align: 'center', alpha: nv.a, halo: HALO, haloW: 10 });
    drawRich(ctx, `added stress above ${PCT}% of the plate pressure`, 540, YG + zb + 114, 32, { font: 'TS', align: 'center', alpha: nv.a, halo: HALO, haloW: 9 });
  }
  ctx.restore();
}

// ---------- the wide view: the plate beside a footing ten times wider ----------
function drawFooting(ctx, t, cam) {
  const a = ramp(cam.p, 0.2, 0.6); if (a < 0.01) return;
  const f = cam.Z / FAR, x = cam.cx + X_FOOT * cam.Z, w = B_FOOT * cam.Z, hgt = 56 * f;
  const sink = S_FOOT * EX_F * FAR / NEAR * eInOut(ramp(t, T_SINK, T_SINK + 0.9)), top = YG - hgt + sink * f, on = vis(t, T_GROW, null, 0.35).a;
  ctx.save(); ctx.globalAlpha = a;
  if (sink > 0.5) {                                                // where it stood
    ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([9, 8]); ctx.beginPath();
    for (const sg of [-1, 1]) { ctx.moveTo(x + sg * (w / 2 + 34), YG - hgt); ctx.lineTo(x + sg * (w / 2 - 12), YG - hgt); }
    ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.fillStyle = CONC; ctx.strokeStyle = C.ink; ctx.lineWidth = 5 * Math.min(f, 1.5); ctx.lineJoin = 'round'; ctx.beginPath(); ctx.rect(x - w / 2, top, w, hgt); ctx.fill(); ctx.stroke();
  drawRich(ctx, 'footing', x, top + 39 * f, 32 * f, { font: 'TB', align: 'center' });
  if (on > 0.01) for (let i = 0; i < 5; i++) { const ax = x + (i - 2) * w * 0.2, b = 3 * Math.sin(S.amb * 3 + i); arrow(ctx, ax, top - 58 + b, ax, top - 9 + b, { w: 9, head: 22, outline: HALO, outlineW: 4, alpha: on }); }
  ctx.restore();
}
function drawWide(ctx, t, cam) {
  const wide = ramp(cam.p, 0.85, 1); if (wide < 0.01) return;
  ctx.save(); ctx.globalAlpha = wide;
  const dv = vis(t, T_GROW + 1.5, null).a, zp = ZB * D_PLATE * FAR, zf = ZB * B_FOOT * FAR, xd = XF_FAR + B_FOOT * FAR / 2 + 26;
  if (dv > 0.01) {                                                 // how deep the two bulbs reach
    dim(ctx, CX_F + 40, YG + 4, YG + zp, dv, 8);
    pill(ctx, CX_F + 60, YG + zp / 2 + 8, `≈ ${f1(ZB * D_PLATE)} m`, 32, { font: 'TB', align: 'left', h: 50, alpha: dv });
    ctx.save(); ctx.globalAlpha *= dv; ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 3; ctx.setLineDash([9, 8]); ctx.beginPath(); ctx.moveTo(XF_FAR + 8, YG + zf); ctx.lineTo(xd - 18, YG + zf); ctx.stroke(); ctx.restore();
    dim(ctx, xd, YG + 4, YG + zf, dv);
    pill(ctx, xd, YG + zf * 0.6, `≈ ${(ZB * B_FOOT).toFixed(0)} m`, 38, { font: 'TB', h: 62, alpha: dv });
  }
  const cv = vis(t, T_WIDE + 1.35, null, 0.5);                     // the two cases side by side
  [[CX_F, `plate, ${D_PLATE} m`, `at ${Q} kPa`, f1(S_PLATE), KS_PLATE], [XF_FAR, `footing, ${B_FOOT} m`, `same shape, ${Q} kPa`, fk(S_FOOT), KS_FOOT]].forEach(([x, title, pr, sv, kv], i) => {
    if (cv.a < 0.01) return;
    ctx.save(); ctx.globalAlpha *= cv.a; ctx.translate(0, cv.dy);
    if (!i) leader(ctx, x, 784, x, 828, 1);
    card(ctx, x - 170, 562, 340, 222, 24); drawRich(ctx, title, x, 608, 34, { font: 'TB', align: 'center' });
    ctx.restore();
    drawRich(ctx, `<g>${pr}</g>`, x, 654, 30, { font: 'TS', align: 'center', alpha: vis(t, T_GROW + 0.3 + 0.1 * i, null).a });
    drawRich(ctx, `settles <b>${sv} mm</b>`, x, 704, 34, { font: 'TB', align: 'center', alpha: vis(t, T_SINK + 0.25 + 0.35 * i, null).a });
    drawRich(ctx, `<o><m>k</m><s>s</s> = ${fk(kv)} MN/m³</o>`, x, 756, 36, { font: 'TB', align: 'center', alpha: vis(t, T_KSF + 0.1 + 0.4 * i, null).a });
  });
  ctx.restore();
}

// ---------- scenes ----------
function note(ctx, t, tIn, tOut, text, y, size) {
  const v = vis(t, tIn, tOut); if (v.a > 0.005) drawRich(ctx, text, 80, y + v.dy * 0.5, size, { font: 'TB', alpha: v.a });
}
function sceneText(ctx, t) {
  const o = { y: 338, size: 66, lh: 84 }, o2 = { ...o, y: o.y + o.lh }, o3 = { ...o, y: o.y + 2 * o.lh };
  headline(ctx, t, ['How <o>stiff</o> is the ground', 'under a slab?'], -0.8, 3.95, { size: 82, y: 352 });
  headline(ctx, t, ['Engineers model the ground', 'as a <o>bed of springs</o>.'], T_SPR, T_DEF - 0.05, o);
  headline(ctx, t, ['Their stiffness is the modulus', 'of <o>subgrade reaction</o>:'], T_DEF, T_RIG - 0.05, { ...o, size: 63 });
  headline(ctx, t, ['A <o>plate load test</o> measures it:'], T_RIG, T_DIAL - 0.05, { ...o, size: 64 });
  headline(ctx, t, ['a jack pushes a steel plate', 'into the ground.'], T_JACK - 0.1, T_DIAL - 0.05, { ...o2, size: 64 });
  headline(ctx, t, ['A dial gauge reads', 'the <b>settlement</b>.'], T_DIAL, T_LOAD - 0.05, o);
  headline(ctx, t, [`${Q} kPa sinks the plate`, `by <b>${f1(S_PLATE)} mm</b>.`], T_LOAD, T_KS - 0.05, o);
  note(ctx, t, T_LOAD + 0.3, T_KS - 0.05, `<g>${MM} mm plate, loaded in steps</g>`, 512, 40);
  headline(ctx, t, ['So the modulus is', `<o>${fk(KS_PLATE)} kPa per mm</o>.`], T_KS, T_BULB - 0.05, o);
  note(ctx, t, T_KS + 0.5, T_BULB - 0.05, `<g>= ${Q} kPa ÷ ${f1(S_PLATE)} mm =</g> <o>${fk(KS_PLATE)} MN/m³</o>`, 512, 42);
  headline(ctx, t, ['But this small plate only loads', 'the ground <o>just below it</o>.'], T_BULB, T_WIDE - 0.05, { ...o, size: 63 });
  headline(ctx, t, [`A footing <o>${RATIO}× wider</o>`], T_WIDE, T_SET - 0.05, o);
  headline(ctx, t, [`loads soil <o>${RATIO}× deeper</o>.`], T_GROW - 0.1, T_SET - 0.05, o2);
  headline(ctx, t, ['On uniform elastic ground,'], T_SET, T_END - 0.05, o);
  headline(ctx, t, [`it settles <b>${RATIO}× more</b>, so its`], T_SINK - 0.1, T_END - 0.05, o2);
  headline(ctx, t, [`modulus drops to <o>${fk(KS_FOOT)} MN/m³</o>.`], T_KSF - 0.1, T_END - 0.05, o3);
  headline(ctx, t, ['It depends on the <o>size</o>', 'of the loaded area,', 'not just the soil.'], T_END, null, o);
  pill(ctx, 80, 1474, 'settlement exaggerated', 30, { align: 'left', h: 48, padX: 16, color: C.soft, alpha: vis(t, ST[0][0] + 0.4, null).a });
}

function draw(ctx, t) {
  const cam = camAt(t);
  ctx.drawImage(BG, 0, 0);
  drawBulbs(ctx, t, cam);
  drawSlab(ctx, t); drawFormula(ctx, t);
  drawRig(ctx, t, cam); drawFooting(ctx, t, cam);
  drawNear(ctx, t, cam); drawWide(ctx, t, cam);
  gw.chip(ctx, t, 'PLATE LOAD TEST');
  sceneText(ctx, t);
}

const NU = 0.3, E_PLATE = Math.PI / 4 * Q * D_PLATE * (1 - NU * NU) / (S_PLATE / 1000);   // check only: the modulus a rigid circular plate on an elastic half-space would imply (kPa)
gw.run({ dir: __dirname, cuts: [0, 3.8, T_DEF, T_RIG, T_DIAL, T_LOAD, T_KS, T_BULB, T_WIDE, T_SET, T_END, T_FIN], init, draw,
  info: () => ({
    inputs: { plate_diameter_m: D_PLATE, steps_kPa_mm: STEPS, footing_width_m: B_FOOT, footing_to_plate_width: RATIO, bulb_drawn_down_to_fraction_of_pressure: EDGE },
    plate: { area_m2: +(Math.PI * D_PLATE * D_PLATE / 4).toFixed(5), load_at_last_step_kN: +LOAD.toFixed(3), pressure_kPa: Q, settlement_mm: S_PLATE,
      modulus_kN_per_m3: +(Q / (S_PLATE / 1000)).toFixed(1), modulus_MN_per_m3: +KS_PLATE.toFixed(4), shown: `${fk(KS_PLATE)} kPa per mm = ${fk(KS_PLATE)} MN/m3`,
      secant_modulus_at_each_step_MN_per_m3: STEPS.map(([q, s]) => +modulus(q, s).toFixed(2)) },
    bulb: { depth_over_width_where_stress_is_10_percent: +ZB.toFixed(4), check_on_axis_at_that_depth: +onAxis(ZB).toFixed(6), numerical_sum_at_that_depth: +stress(0, ZB).toFixed(4),
      under_the_edge_at_small_depth: +stress(0.5, 0.02).toFixed(3), widest_half_width_over_width: ISO ? +Math.max(...ISO[0].map(p => p[0])).toFixed(3) : null,
      plate_depth_m: +(ZB * D_PLATE).toFixed(3), footing_depth_m: +(ZB * B_FOOT).toFixed(3), shown: [`${f1(ZB * D_PLATE)} m`, `${(ZB * B_FOOT).toFixed(0)} m`] },
    footing_on_uniform_elastic_ground: { pressure_kPa: Q, settlement_mm: S_FOOT, modulus_MN_per_m3: +KS_FOOT.toFixed(4), shown: `${fk(S_FOOT)} mm, ${fk(KS_FOOT)} MN/m3`,
      check_rigid_circle_nu_0_3: { implied_E_MPa: +(E_PLATE / 1000).toFixed(2), footing_settlement_mm: +(Math.PI / 4 * Q * B_FOOT * (1 - NU * NU) / E_PLATE * 1000).toFixed(3) } },
    terzaghi_1955_factor_by_which_the_plate_modulus_drops: { clay_B_over_B1: +(B_FOOT / D_PLATE).toFixed(3), sand_2B_over_B_plus_B1_squared: +Math.pow(2 * B_FOOT / (B_FOOT + D_PLATE), 2).toFixed(3) },
    drawn: { close_up_px_per_m: NEAR, wide_px_per_m: FAR, settlement_px_per_mm_close_up: EX_N, times_larger_than_life_close_up: EX_N / (NEAR / 1000), times_larger_than_life_wide: EX_F * FAR / NEAR / (FAR / 1000),
      footing_sinks_px: S_FOOT * EX_F * FAR / NEAR, plate_sinks_px_in_wide_view: S_PLATE * EX_F * FAR / NEAR } }) });
