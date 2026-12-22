'use strict';
// Short 08 - Bearing capacity: how much pressure the ground under a footing can take before it fails in shear.
// General shear failure (dense sand, stiff clay): a wedge of soil goes down with the footing, pushes the soil beside it
// sideways through two zones of radial shear, and that soil lifts two passive zones: the ground beside the footing heaves.
// Three things resist, and the bearing capacity equation adds them up (strip footing, vertical central load):
//   q_u = c' N_c + q N_q + 1/2 gamma B N_gamma
// cohesion along the slip surface, the surcharge q = gamma D of the soil above the level of the base, and the weight of
// the soil below it. The factors depend on the friction angle only:
//   N_q = e^(pi tan phi') tan^2(45 + phi'/2)  (Prandtl 1921, Reissner 1924),   N_c = (N_q - 1) cot phi',
//   N_gamma = 2 (N_q + 1) tan phi'  (Vesic 1973; other authors give other values, so the one used is named on screen).
// Example: B = 2 m, D = 1 m, sand with phi' = 30 deg, gamma = 18 kN/m3, c' = 0, no groundwater:
//   N_q = 18.40, N_gamma = 22.40, q = 18 kPa, q N_q = 331 kPa, 1/2 gamma B N_gamma = 403 kPa, q_u = 734 kPa, and 245 kPa
//   with a factor of safety of 3 on that (gross) pressure.
// The slip surface is drawn to scale for phi' = 30 deg, as in Prandtl's mechanism, which is the one these factors belong to:
// a wedge with base angles of 45 + phi'/2, two fans bounded by the logarithmic spirals r = r0 e^(theta tan phi') that turn
// through 90 deg about the edges of the footing, and two passive wedges that meet the level of the base at 45 - phi'/2.
// The soil above that level is only a load on it, as the theory assumes. How far the soil moves is not part of the theory:
// the movement shown is an incompressible flow inside that slip surface (a stream function, see vel), drawn larger than life.
// Read on 22 Dec 2026: a university course text after Das, Principles of Foundation Engineering (general shear in dense
// sand or stiff clay, soil pushed up on both sides; triangular zone, radial shear zones bounded by logarithmic spirals,
// Rankine passive zones; Terzaghi's wedge angle phi' replaced by 45 + phi'/2; soil above the base replaced by the surcharge
// q = gamma D_f; q_all = q_u / FS with FS of 3 or more); S. van Baars, "100 years of Prandtl's wedge" (zones, the spiral,
// N_q after Reissner 1924, N_c after Prandtl, N_gamma after Meyerhof 1963, Brinch Hansen 1970, Vesic 1973, and the equation
// first written in this form by Terzaghi 1943); a lecture table after Vesic (phi = 30 deg: N_c 30.14, N_q 18.40, N_gamma 22.40).
// An independent review recomputed every number and the slip surface, checked the facts against its own sources and looked
// at every frame of the finished file. It found no error; its remarks are applied: general shear failure is named with the
// factors on screen and as an assumption in the caption (it is the mode of dense sand, and a sand with phi' = 30 deg is on
// the loose side, where less is reached; textbook examples assume it all the same), the caption says that most other
// formulas give an N_gamma of 15 to 20, the note "movement exaggerated" follows the settlement, the third of the bar that
// is designed for has its own colour, subscripts are italic, and the readout is called the bearing pressure.
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eInOut, mulberry32, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const RAD = Math.PI / 180;
const PHI = 30, B = 2, D = 1, GAMMA = 18, COH = 0, FS = 3;         // friction angle (deg), width and depth of the strip footing (m), unit weight (kN/m3), c' (kPa), factor of safety
const TANP = Math.tan(PHI * RAD);
const NQ = Math.exp(Math.PI * TANP) * Math.pow(Math.tan((45 + PHI / 2) * RAD), 2);   // Prandtl, Reissner
const NC = (NQ - 1) / TANP;                                        // Prandtl (not needed here: c' = 0)
const NG = 2 * (NQ + 1) * TANP;                                    // Vesic
const Q = GAMMA * D;                                               // surcharge at the level of the base (kPa)
const QC = COH * NC, QQ = Q * NQ, QG = 0.5 * GAMMA * B * NG;       // the three terms (kPa)
const QU = QC + QQ + QG, QALL = QU / FS;                           // ultimate pressure, and the pressure to design for
const r0 = v => String(Math.round(v)), f1 = v => v.toFixed(1);

// ---------- the slip surface (metres; x from the centre of the footing, z down from the level of its base) ----------
const ALPHA = (45 + PHI / 2) * RAD, TH3 = (45 - PHI / 2) * RAD, HB = B / 2;
const R0 = HB / Math.cos(ALPHA), R1 = R0 * Math.exp(Math.PI / 2 * TANP);   // the spiral about the edge of the footing: first and last radius
const L3 = 2 * R1 * Math.cos(TH3), XOUT = HB + L3, APEX = HB * Math.tan(ALPHA);   // top of a passive wedge, where the slip surface comes out, depth of the wedge
const ZMAX = R0 * Math.exp((Math.PI / 4 + PHI * RAD / 2) * TANP) * Math.cos(PHI * RAD);   // deepest point of the spiral
const SPIRAL = Array.from({ length: 49 }, (_, i) => { const b = ALPHA + Math.PI / 2 * i / 48, r = R0 * Math.exp((b - ALPHA) * TANP); return [HB - r * Math.cos(b), r * Math.sin(b)]; });
const WEDGE = [[-HB, 0], [HB, 0], [0, APEX]], FAN = [[HB, 0], ...SPIRAL], PASSIVE = [[HB, 0], SPIRAL[48], [XOUT, 0]];
const OUTER = [[XOUT, 0], ...SPIRAL.slice().reverse()];             // right-hand side, from the outcrop down to the tip of the wedge

// ---------- how the soil moves (schematic) ----------
// Per unit settlement of the footing. Polar coordinates about the edge of the footing: b from the base towards the centre,
// through straight down, to the base outside; Rb(b) is the distance to the slip surface (or to the centre line under the
// footing). The stream function psi = HB (1 - r / Rb)^p is zero on the slip surface, so nothing crosses it, and
// equals x under the footing (p = 1), so the wedge goes down with the footing as one block. p rises to PMAX across the fan,
// which puts most of the heave next to the footing. Above the level of the base the soil rides on what is below it.
const PMAX = 2.6, EPS = 1e-4, ZERO = [0, 0], DOWN = [0, 1];
const Rb = b => (b <= ALPHA ? HB / Math.cos(b) : b <= ALPHA + Math.PI / 2 ? R0 * Math.exp((b - ALPHA) * TANP) : L3 / (Math.sin(b) / Math.tan(TH3) - Math.cos(b)));
const pOf = b => { const s = clamp((b - ALPHA) / (Math.PI / 2)); return 1 + (PMAX - 1) * s * s * (3 - 2 * s); };
function psi(ax, z) {
  const X = ax - HB, r = Math.hypot(X, z); if (r < 1e-9) return HB;
  const b = Math.atan2(z, -X), rho = r / Rb(b);
  return rho >= 1 ? 0 : HB * Math.pow(1 - rho, pOf(b));
}
function vel(x, z) {                                               // [sideways, down]
  const ax = Math.abs(x), sg = x < 0 ? -1 : 1;
  if (ax >= XOUT || z > ZMAX) return ZERO;
  if (z < 0) {
    if (ax <= HB) return DOWN;                                     // the footing, and the backfill on it
    const f = HB * PMAX * Math.pow(1 - (ax - HB) / L3, PMAX - 1) / L3;   // heave at the top of the passive wedge below
    return [sg * f / Math.tan(TH3), -f];
  }
  const zl = Math.max(0, z - EPS), xl = Math.max(0, ax - EPS);
  return [-sg * (psi(ax, z + EPS) - psi(ax, zl)) / (z + EPS - zl), (psi(ax + EPS, z) - psi(xl, z)) / (ax + EPS - xl)];
}
// The slip surface goes down with the footing, so at a settlement s the field is vel(x, z - s).
function back(x, z, d) {                                           // where the soil now at (x, z) was before the footing went down by d
  if (d <= 0) return [x, z];
  const n = Math.ceil(d / 0.04), h = d / n;
  for (let k = n; k > 0; k--) {
    const s = k * h, a = vel(x, z - s), b = vel(x - a[0] * h / 2, z - a[1] * h / 2 - (s - h / 2));
    x -= b[0] * h; z -= b[1] * h;
  }
  return [x, z];
}
function fwd(x, z, d) {                                            // where the soil that was at (x, z) is after it (used by info only)
  if (d <= 0) return [x, z];
  const n = Math.ceil(d / 0.04), h = d / n;
  for (let k = 0; k < n; k++) {
    const s = k * h, a = vel(x, z - s), b = vel(x + a[0] * h / 2, z + a[1] * h / 2 - (s + h / 2));
    x += b[0] * h; z += b[1] * h;
  }
  return [x, z];
}

// ---------- story ----------
// 0-3.8 the question | -8.6 the wedge | -14.2 soil shoved aside, the ground heaves | -21.4 three things resist |
// -26.8 the example | -30.0 no cohesion | -34.0 soil above the base | -37.4 soil below | -42.0 the sum, and failure | design
const T_PUSH = 4.3, T_SIDE = 8.6, T_RES = 14.2, T_EX = 21.4, T_C0 = 26.8, T_Q = 30.0, T_G = 34.0, T_SUM = 37.4, T_SAFE = 42.0, T_FIN = 47.6;
const T_SINK = [T_PUSH + 0.7, T_PUSH + 3.3], T_WEDGE = T_PUSH + 1.5;                       // the first push; the wedge is pointed out
const T_ZOOM = [T_SIDE + 0.1, T_SIDE + 1.4], T_MECH = T_SIDE + 0.9, T_FAIL = [T_SIDE + 1.7, T_SIDE + 4.1], T_HEAVE = T_SIDE + 3.5;
const T_REW = [T_RES + 0.1, T_RES + 0.8], T_TERM = [T_RES + 1.75, T_RES + 2.7, T_RES + 4.4];   // back to the footing at rest; the three terms
const T_AGAIN = [T_SUM + 1.5, T_SUM + 3.1], T_THIRD = T_SAFE + 0.5, T_BACK = [T_SAFE + 2.0, T_SAFE + 2.8];   // the failure once more; a third of the bar; back to rest
const T_SUMS = [0.5, 0.6, 0.4], T_VAL = [1.9, 1.6, 1.1];             // after its line begins: when a term's arithmetic and its result appear
const D1 = 0.15, DM = 0.76;                                         // settlement shown after the first push and at failure (m, larger than life)
function settleAt(t) {
  let d;
  if (t < T_RES) d = D1 * eInOut(ramp(t, T_SINK[0], T_SINK[1])) + (DM - D1) * eInOut(ramp(t, T_FAIL[0], T_FAIL[1]));
  else if (t < T_SUM) d = DM * (1 - eInOut(ramp(t, T_REW[0], T_REW[1])));
  else d = DM * eInOut(ramp(t, T_AGAIN[0], T_AGAIN[1])) * (1 - eInOut(ramp(t, T_BACK[0], T_BACK[1])));
  return Math.round(d * 500) / 500;
}
function loadAt(t) {                                                // pressure on the soil as a fraction of the pressure at failure
  if (t < T_PUSH) return lerp(0.3, 0.5, eInOut(ramp(t, 0.4, 3.2)));
  if (t < T_RES) return lerp(0.5, 0.8, eInOut(ramp(t, T_PUSH + 0.2, T_PUSH + 2.6))) + 0.2 * eInOut(ramp(t, T_ZOOM[1] - 0.2, T_FAIL[0] + 0.5));
  if (t < T_SUM) return lerp(1, 1 / FS, eInOut(ramp(t, T_REW[0], T_REW[1])));
  return t < T_BACK[0] ? lerp(1 / FS, 1, eInOut(ramp(t, T_SUM + 0.5, T_AGAIN[0] + 0.3))) : lerp(1, 1 / FS, eInOut(ramp(t, T_BACK[0], T_BACK[1])));
}
// 1 while the ground is failing on screen, 0 while the footing is looked at at rest
const failW = t => (t < T_SUM ? 1 - ramp(t, T_RES, T_RES + 0.6) : ramp(t, T_SUM + 1.0, T_SUM + 1.5) * (1 - ramp(t, T_BACK[0], T_BACK[0] + 0.6)));

// ---------- the picture ----------
const YG = 1080, CX = 540, NEAR = 100, FAR = 50;                    // ground surface, centre line, px per metre close up and in the wide view
const TF = 0.5, SW = 0.5, HS = 1.6;                                 // thickness of the footing, thickness of the wall on it, height of the wall above the ground (m)
const HALO = 'rgba(255,253,248,0.95)', CONC = '#C9CDD2', AMB = '#F0AB55', AMBT = '#A85F0A';
function camAt(t) { const p = eInOut(ramp(t, T_ZOOM[0], T_ZOOM[1])); return { p, Z: NEAR * Math.pow(FAR / NEAR, p) }; }
const sx = (cam, x) => CX + x * cam.Z, sy = (cam, z, d = 0) => YG + (z + D + d) * cam.Z;

// The ground is painted once at 100 px per metre, with marker bands like the coloured sand layers of a model test.
// When the footing has gone down, the part around it is redrawn pixel by pixel from where each bit of soil came from.
const HR = 100, GW = 2160, SY = 100, GX0 = GW / 2, GH = SY + 1740, NS = 8;
const RM = Math.ceil((XOUT + 0.12) * HR / NS) * NS, RI0 = GX0 - RM, RW = 2 * RM, RH = Math.ceil((SY + (D + ZMAX + DM + 0.12) * HR) / NS) * NS;
const NXN = RW / NS + 1, NZN = RH / NS + 1, NDX = new Float32Array(NXN * NZN), NDZ = new Float32Array(NXN * NZN);
let GHI, SRC, WHI, WCTX, OUT, WARPED = -1;
function paintGround() {
  const cv = createCanvas(GW, GH), g = cv.getContext('2d'), rnd = mulberry32(83);
  g.fillStyle = C.skyBot; g.fillRect(0, 0, GW, SY);
  const gr = g.createLinearGradient(0, SY, 0, GH); gr.addColorStop(0, '#EEDCA8'); gr.addColorStop(1, '#E3CD92'); g.fillStyle = gr; g.fillRect(0, SY, GW, GH - SY);
  for (let i = 0; i < GW * (GH - SY) / 1500; i++) {                  // grains
    const x = rnd() * GW, y = SY + 8 + rnd() * (GH - SY - 12), r = 2 + rnd() * 3.4;
    g.fillStyle = rnd() < 0.62 ? `rgba(150,112,58,${0.28 + rnd() * 0.3})` : `rgba(250,236,204,${0.45 + rnd() * 0.35})`;
    g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill();
  }
  g.fillStyle = 'rgba(126,92,46,0.36)';                              // marker bands every half metre
  for (let m = 0.25; SY + m * HR < GH; m += 0.5) g.fillRect(0, SY + m * HR - 3.5, GW, 7);
  g.beginPath(); g.moveTo(0, SY); g.lineTo(GW, SY);                  // topsoil
  for (let x = GW; x >= 0; x -= 12) g.lineTo(x, SY + 15 + 4 * Math.sin(x / 61) + 3 * Math.sin(x / 23 + 1));
  g.closePath(); g.fillStyle = 'rgba(134,100,52,0.78)'; g.fill();
  g.strokeStyle = '#54401F'; g.lineWidth = 9; g.beginPath(); g.moveTo(0, SY); g.lineTo(GW, SY); g.stroke();
  g.lineCap = 'round'; g.lineWidth = 5;                              // grass, except on the backfill around the wall
  for (let x = 14; x < GW; x += 38 + rnd() * 44) for (let j = -1; j <= 1; j++) {
    const h = 15 + rnd() * 21, lean = (rnd() - 0.5) * 20 + j * 7, c = rnd() < 0.5 ? C.grass : C.grass2;
    if (Math.abs(x - GX0) < (HB + 0.25) * HR) continue;
    g.strokeStyle = c; g.beginPath(); g.moveTo(x + j * 8, SY - 2); g.quadraticCurveTo(x + j * 8 + lean * 0.2, SY - h * 0.6, x + j * 8 + lean, SY - h); g.stroke();
  }
  return cv;
}
function init() {
  GHI = paintGround(); SRC = GHI.getContext('2d').getImageData(0, 0, GW, GH);
  WHI = createCanvas(RW, RH); WCTX = WHI.getContext('2d'); OUT = WCTX.createImageData(RW, RH);
}
function warp(d) {                                                  // the region around the footing after a settlement d
  if (d === WARPED) return;
  const mid = RM / NS;
  for (let b = 0; b < NZN; b++) for (let a = mid; a < NXN; a++) {    // right half; the left half mirrors it
    const x = (a - mid) * NS / HR, z = (b * NS - SY) / HR - D, s = back(x, z, d), n = b * NXN;
    NDX[n + a] = (x - s[0]) * HR; NDZ[n + a] = (z - s[1]) * HR; NDX[n + 2 * mid - a] = -NDX[n + a]; NDZ[n + 2 * mid - a] = NDZ[n + a];
  }
  const out = OUT.data, src = SRC.data, row = GW * 4;
  for (let j = 0; j < RH; j++) {
    const b = Math.min(NZN - 2, (j / NS) | 0), fz = j / NS - b, n0 = b * NXN;
    for (let i = 0; i < RW; i++) {
      const a = Math.min(NXN - 2, (i / NS) | 0), fx = i / NS - a, n = n0 + a;
      const dx = (NDX[n] * (1 - fx) + NDX[n + 1] * fx) * (1 - fz) + (NDX[n + NXN] * (1 - fx) + NDX[n + NXN + 1] * fx) * fz;
      const dz = (NDZ[n] * (1 - fx) + NDZ[n + 1] * fx) * (1 - fz) + (NDZ[n + NXN] * (1 - fx) + NDZ[n + NXN + 1] * fx) * fz;
      const px = Math.min(GW - 1.001, Math.max(0, RI0 + i - dx)), py = Math.min(GH - 1.001, Math.max(0, j - dz));
      const x0 = px | 0, y0 = py | 0, tx = px - x0, ty = py - y0, p = (y0 * GW + x0) * 4, q = p + row, o = (j * RW + i) * 4;
      const w00 = (1 - tx) * (1 - ty), w10 = tx * (1 - ty), w01 = (1 - tx) * ty, w11 = tx * ty;
      out[o] = src[p] * w00 + src[p + 4] * w10 + src[q] * w01 + src[q + 4] * w11;
      out[o + 1] = src[p + 1] * w00 + src[p + 5] * w10 + src[q + 1] * w01 + src[q + 5] * w11;
      out[o + 2] = src[p + 2] * w00 + src[p + 6] * w10 + src[q + 2] * w01 + src[q + 6] * w11;
      out[o + 3] = 255;
    }
  }
  WCTX.putImageData(OUT, 0, 0); WARPED = d;
}
function drawGround(ctx, cam, d) {
  const sky = ctx.createLinearGradient(0, 0, 0, YG); sky.addColorStop(0, C.skyTop); sky.addColorStop(1, C.skyBot);
  ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
  const k = cam.Z / HR, ox = CX - GX0 * k, oy = YG - SY * k;
  ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(GHI, ox, oy, GW * k, GH * k);
  if (d > 0) { warp(d); ctx.drawImage(WHI, ox + RI0 * k, oy, RW * k, RH * k); }
}

// ---------- the footing, its wall and the load ----------
function drawFooting(ctx, cam, d) {
  const P = (x, z) => [sx(cam, x), sy(cam, z, d)];
  const pts = [P(-HB, 0), P(HB, 0), P(HB, -TF), P(SW / 2, -TF), P(SW / 2, -D - HS), P(-SW / 2, -D - HS), P(-SW / 2, -TF), P(-HB, -TF)];
  ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.closePath();
  ctx.fillStyle = CONC; ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = lerp(5, 4, cam.p); ctx.lineJoin = 'round'; ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(sx(cam, -HB) + 5, sy(cam, -TF, d) + 4, (B * cam.Z - 10), 3.5);
}
function loadGeom(t, cam, d) {                                      // the arrow on top of the wall
  const lv = loadAt(t), f = lerp(1, 0.64, cam.p), top = sy(cam, -D - HS, d), bob = 3 * Math.sin(S.amb * 3.1) * f;
  return { lv, top, y1: top - 12 * f + bob, len: (72 + 112 * lv) * f, w: (15 + 9 * lv) * f, head: (38 + 16 * lv) * f };
}
function drawLoad(ctx, t, cam, d) {
  const g = loadGeom(t, cam, d);
  arrow(ctx, CX, g.y1 - g.len, CX, g.y1, { w: g.w, head: g.head, color: C.ink, outline: HALO, outlineW: 5 });
}

// ---------- the slip surface and its zones (they go down with the footing) ----------
function trace(ctx, cam, d, pts, sg = 1, start = true) {
  pts.forEach(([x, z], i) => { const X = sx(cam, sg * x), Y = sy(cam, z, d); if (i || !start) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); });
}
function outline(ctx, cam, d) { ctx.beginPath(); trace(ctx, cam, d, OUTER, 1); trace(ctx, cam, d, OUTER.slice().reverse(), -1, false); }   // the whole slip surface
function drawMech(ctx, t, cam, d) {
  const wa = vis(t, T_WEDGE, null, 0.5).a, ma = vis(t, T_MECH, null, 0.7).a, fw = failW(t); if (wa < 0.01) return;
  const la = lerp(0.6, 1, fw), k = lerp(1, 0.82, cam.p);
  ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const tint = (pts, sg, a) => { if (a < 0.01) return; ctx.beginPath(); trace(ctx, cam, d, pts, sg); ctx.closePath(); ctx.fillStyle = `rgba(221,78,14,${a.toFixed(3)})`; ctx.fill(); };
  tint(WEDGE, 1, 0.36 * wa * fw);
  for (const sg of [-1, 1]) { tint(FAN, sg, 0.23 * ma * fw); tint(PASSIVE, sg, 0.13 * ma * fw); }
  ctx.globalAlpha = ma * la;                                        // zone boundaries inside, then the slip surface
  ctx.strokeStyle = 'rgba(19,32,44,0.75)'; ctx.lineWidth = 2.6 * k;
  ctx.beginPath(); for (const sg of [-1, 1]) trace(ctx, cam, d, [[HB, 0], SPIRAL[48]], sg); ctx.stroke();
  for (const [col, wd] of [[HALO, 9.5 * k], [C.ink, 5 * k]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; outline(ctx, cam, d); ctx.stroke(); }
  ctx.globalAlpha = wa * la;                                        // the sides of the wedge
  for (const [col, wd] of [[HALO, 8.5 * k], [C.ink, 4.4 * k]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath(); trace(ctx, cam, d, [[-HB, 0], [0, APEX], [HB, 0]]); ctx.stroke(); }
  ctx.restore();
}
const flowPt = (deg, rho) => { const b = deg * RAD, r = rho * Rb(b); return [HB - r * Math.cos(b), r * Math.sin(b)]; };
const FLOWS = [[0, 0.56], flowPt(104, 0.5), flowPt(167, 0.42)];     // one arrow in the wedge, one in each fan, one in each passive wedge
function drawFlow(ctx, t, cam, d) {
  const fw = failW(t), a0 = vis(t, T_WEDGE + 0.3, null).a * fw, a1 = vis(t, T_FAIL[0] - 0.3, null).a * fw; if (a0 < 0.01) return;
  const len = lerp(70, 50, cam.p), sl = 5 * Math.sin(S.amb * 4.2);
  FLOWS.forEach(([x, z], i) => {
    for (const sg of i ? [-1, 1] : [1]) {
      const v = vel(sg * x, z), n = Math.hypot(v[0], v[1]), ux = v[0] / n, uy = v[1] / n, X = sx(cam, sg * x) + ux * sl, Y = sy(cam, z, d) + uy * sl;
      arrow(ctx, X - ux * len / 2, Y - uy * len / 2, X + ux * len / 2, Y + uy * len / 2, { w: lerp(10, 7.5, cam.p), head: lerp(28, 21, cam.p), color: C.ink, outline: HALO, outlineW: 4, alpha: i ? a1 : a0 });
    }
  });
}

// ---------- what each term of the equation stands for, shown on the footing at rest ----------
const termA = (t, i) => Math.max(vis(t, T_TERM[i], T_EX - 0.05).a, vis(t, [T_C0, T_Q, T_G][i] + 0.3, [T_Q, T_G, T_SUM][i] - 0.05).a);
function drawBody(ctx, t, cam) {                                    // the soil below the level of the base, inside the slip surface
  const a = termA(t, 2); if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha = a; outline(ctx, cam, 0); ctx.closePath(); ctx.fillStyle = 'rgba(221,78,14,0.34)'; ctx.fill(); ctx.restore();
}
function drawOver(ctx, t, cam) {                                    // the soil above the level of the base: a load on the passive wedges
  const a = termA(t, 1); if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha = a;
  for (const sg of [-1, 1]) {
    const xa = sx(cam, sg * HB), xb = sx(cam, sg * XOUT), ya = sy(cam, -D), yb = sy(cam, 0);
    ctx.fillStyle = 'rgba(240,160,60,0.5)'; ctx.fillRect(Math.min(xa, xb), ya, Math.abs(xb - xa), yb - ya);
    ctx.strokeStyle = HALO; ctx.lineWidth = 6; ctx.strokeRect(Math.min(xa, xb), ya, Math.abs(xb - xa), yb - ya);
    ctx.strokeStyle = AMBT; ctx.lineWidth = 3; ctx.strokeRect(Math.min(xa, xb), ya, Math.abs(xb - xa), yb - ya);
    for (let i = 0; i < 5; i++) {
      const x = lerp(xa, xb, 0.1 + 0.2 * i), dy = 2 * Math.sin(S.amb * 3.4 + i), keep = sg > 0 && i < 2 ? 1 - vis(t, T_EX + 2.0, T_SUM).a : 1;   // room for the depth label
      if (keep > 0.01) arrow(ctx, x, ya + 9 + dy, x, yb - 5 + dy, { w: 5.5, head: 15, color: C.ink, outline: HALO, outlineW: 3, alpha: keep });
    }
  }
  ctx.restore();
}
function drawSlip(ctx, t, cam) {                                    // cohesion acts along the slip surface
  const a = termA(t, 0); if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha = a * (0.8 + 0.2 * Math.sin(S.amb * 5)); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  for (const [col, wd] of [[HALO, 15], [C.soft, 8]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; outline(ctx, cam, 0); ctx.stroke(); }
  ctx.restore();
}

// ---------- labels ----------
function leader(ctx, x1, y1, x2, y2, alpha) {
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'round';
  for (const [col, wd] of [[HALO, 7], [C.ink, 3]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); }
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x2, y2, 5, 0, 6.2832); ctx.fill(); ctx.restore();
}
function dim(ctx, x0, y0, x1, y1, alpha, tick = 10) {               // a dimension line, level or upright
  const up = Math.abs(x1 - x0) < 1;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'round';
  for (const [col, wd] of [[HALO, 9], [C.ink, 3.5]]) {
    ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1);
    if (up) { ctx.moveTo(x0 - tick, y0); ctx.lineTo(x0 + tick, y0); ctx.moveTo(x0 - tick, y1); ctx.lineTo(x0 + tick, y1); }
    else { ctx.moveTo(x0, y0 - tick); ctx.lineTo(x0, y0 + tick); ctx.moveTo(x1, y0 - tick); ctx.lineTo(x1, y0 + tick); }
    ctx.stroke();
  }
  ctx.restore();
}
function drawLabels(ctx, t, cam, d) {
  const near = 1 - ramp(cam.p, 0, 0.3), wide = ramp(cam.p, 0.85, 1), yb = sy(cam, 0), g = loadGeom(t, cam, d);
  if (near > 0.01) {                                               // close up: the question and the wedge
    ctx.save(); ctx.globalAlpha = near;
    const hook = 1 - ramp(t, 3.4, 3.9), fv = vis(t, -0.5, T_SIDE - 0.1).a, wv = vis(t, T_WEDGE + 0.4, T_SIDE - 0.1).a, yf = sy(cam, -TF / 2, d);
    if (hook > 0.01) drawRich(ctx, '<o>?</o>', CX, yb + 176, 210, { font: 'HD', align: 'center', alpha: hook * (0.82 + 0.18 * Math.sin(S.amb * 2.5)), halo: HALO, haloW: 16 });
    leader(ctx, 318, yf, sx(cam, -HB) - 4, yf, fv); pill(ctx, 250, yf, 'footing', 32, { h: 52, alpha: fv });
    pill(ctx, CX + 44, g.y1 - g.len * 0.55, 'load', 34, { font: 'TB', align: 'left', h: 54, alpha: fv });
    if (wv > 0.01) { const zw = 0.9, yw = sy(cam, zw, d); leader(ctx, 716, yw, sx(cam, HB * (1 - zw / APEX)) + 8, yw, wv); pill(ctx, 716, yw, '<o>wedge of soil</o>', 32, { font: 'TB', align: 'left', h: 52, alpha: wv }); }
    ctx.restore();
  }
  pill(ctx, 80, YG + 362, 'movement exaggerated', 30, { align: 'left', h: 48, padX: 16, color: C.soft, alpha: clamp(d / 0.06) });
  if (wide < 0.01) return;
  ctx.save(); ctx.globalAlpha = wide;
  const hv = vis(t, T_HEAVE, T_RES - 0.05);                          // the ground beside the footing comes up
  if (hv.a > 0.01) for (const sg of [-1, 1]) {
    const x = CX + sg * 200, bob = 3 * Math.sin(S.amb * 3.6);
    arrow(ctx, x, YG - 20 + bob, x, YG - 62 + bob, { w: 8, head: 22, color: C.eff, outline: HALO, outlineW: 4, alpha: hv.a });
    pill(ctx, x, YG - 96, '<o>heave</o>', 32, { font: 'TB', h: 52, alpha: hv.a });
  }
  const ybm = yb + ZMAX * cam.Z;                                    // the three things that resist
  const v1 = vis(t, T_TERM[0] + 0.25, T_EX - 0.05).a, v2 = vis(t, T_TERM[1] + 0.25, T_EX - 0.05).a, v3 = vis(t, T_TERM[2] + 0.25, T_EX - 0.05).a;
  if (v1 > 0.01) { leader(ctx, 286, ybm + 46, 286, sy(cam, SPIRAL[44][1]) + 3, v1); pill(ctx, 286, ybm + 70, 'cohesion on the slip surface', 30, { h: 50, alpha: v1 }); }
  if (v2 > 0.01) pill(ctx, 80, YG - 54, 'soil above the base', 30, { align: 'left', h: 50, color: AMBT, font: 'TB', alpha: v2 });
  if (v3 > 0.01) { leader(ctx, 770, ybm + 46, 770, yb + 96, v3); pill(ctx, 770, ybm + 70, '<o>soil below the base</o>', 30, { font: 'TB', h: 50, alpha: v3 }); }
  const bv = vis(t, T_EX + 0.9, T_SUM - 0.05).a, dv = vis(t, T_EX + 2.2, T_SUM - 0.05).a;   // the example: width, depth, the sand
  if (bv > 0.01) { dim(ctx, sx(cam, -HB), yb + 14, sx(cam, HB), yb + 14, bv); pill(ctx, CX, yb + 52, `<m>B</m> = ${B} m`, 30, { font: 'TB', h: 46, padX: 14, alpha: bv }); }
  if (dv > 0.01) { const x = sx(cam, HB) + 24; dim(ctx, x, YG, x, yb, dv); pill(ctx, x + 18, (YG + yb) / 2, `<m>D</m> = ${D} m`, 30, { font: 'TB', align: 'left', h: 44, padX: 14, alpha: dv }); }
  pill(ctx, 80, YG + 274, `sand: <o><m>φ′</m> = ${PHI}°</o>, <m>γ</m> = ${GAMMA} kN/m³, <m>c′</m> = ${COH}, no groundwater`, 30, { align: 'left', h: 50, alpha: vis(t, T_EX + 3.4, T_SUM - 0.05).a });
  pill(ctx, 80, YG + 332, `general shear: <m>N</m><s><m>q</m></s> = ${f1(NQ)}, <m>N</m><s><m>γ</m></s> = ${f1(NG)} (Vesić)`, 30, { align: 'left', h: 50, alpha: vis(t, T_EX + 4.4, T_SUM - 0.05).a });
  pill(ctx, 80, YG - 54, `<m>q</m> = <m>γ D</m> = ${Q} kPa`, 30, { font: 'TB', align: 'left', h: 50, color: AMBT, alpha: vis(t, T_Q + 0.4, T_G - 0.05).a });
  const rv = vis(t, T_SUM + 0.3, null);                             // the pressure on the soil, in kPa
  if (rv.a > 0.01) {
    const ym = g.y1 - g.len * 0.5;
    drawRich(ctx, 'bearing pressure', CX + 30, ym - 46, 30, { font: 'TS', color: C.soft, alpha: rv.a });
    pill(ctx, CX + 30, ym, `${Math.round(g.lv * QU)} kPa`, 40, { font: 'TB', align: 'left', h: 60, alpha: rv.a });
  }
  ctx.restore();
}

// ---------- the equation, its three terms and the bar ----------
const FY = 524, FSZ = 64, TX = [272, 478, 770], PX = [378, 591], LHS = 190;
const TERMS = ['<m>c′N</m><s><m>c</m></s>', '<m>q N</m><s><m>q</m></s>', '½ <m>γ B N</m><s><m>γ</m></s>'], TCOL = [C.soft, AMBT, C.eff];
const NAMES = [['cohesion'], ['soil above', 'the base'], ['soil below', 'the base']];
const SUMS = [`<m>c′</m> = ${COH}`, `${Q} kPa × ${f1(NQ)}`, `½ × ${GAMMA} × ${B} × ${f1(NG)}`], VALS = [r0(QC), r0(QQ), r0(QG)];
const BX = 90, BW = 800, BY = FY + 132, BH = 66, BK = BW / QU;
function drawMath(ctx, t) {
  if (t < T_RES) return;
  drawRich(ctx, '<m>q</m><s><m>u</m></s><p>  =</p>', LHS, FY, FSZ, { font: 'TB', align: 'right', alpha: vis(t, T_RES + 0.6, null).a });
  const zero = eInOut(ramp(t, T_C0 + 1.3, T_C0 + 1.9));
  TERMS.forEach((s, i) => {
    const v = vis(t, T_TERM[i], null); if (v.a < 0.01) return;
    const r = drawRich(ctx, s, TX[i], FY + v.dy * 0.5, FSZ, { font: 'TB', align: 'center', alpha: v.a * (i ? 1 : 1 - 0.55 * zero) });
    if (i) drawRich(ctx, '<p>+</p>', PX[i - 1], FY + v.dy * 0.5, FSZ, { font: 'TB', align: 'center', alpha: v.a });
    else if (zero > 0) { ctx.save(); ctx.strokeStyle = C.soft; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(r.x0 - 8, FY - 18); ctx.lineTo(r.x0 - 8 + (r.width + 16) * zero, FY - 18); ctx.stroke(); ctx.restore(); }
    NAMES[i].forEach((s2, k) => drawRich(ctx, s2, TX[i], FY + 50 + 36 * k, 30, { font: 'TB', align: 'center', color: TCOL[i], alpha: vis(t, T_TERM[i] + 0.25 + 0.08 * k, T_EX - 0.05).a }));
    const ts = [T_C0, T_Q, T_G][i], a = vis(t, ts + T_SUMS[i], null), n = vis(t, ts + T_VAL[i], null);   // the arithmetic, then the result
    drawRich(ctx, SUMS[i], TX[i], FY + 111 + a.dy * 0.4, 30, { font: 'TS', align: 'center', color: C.soft, alpha: a.a });
    const rn = drawRich(ctx, VALS[i], TX[i], FY + 70 + n.dy * 0.4, 54, { font: 'TB', align: 'center', color: TCOL[i], alpha: n.a });
    if (i) drawRich(ctx, '<p>+</p>', PX[i - 1], FY + 68 + n.dy * 0.4, 54, { font: 'TB', align: 'center', color: C.soft, alpha: n.a });
    if (i === 2) drawRich(ctx, 'kPa', rn.x0 + rn.width + 12, FY + 70 + n.dy * 0.4, 34, { font: 'TB', color: C.soft, alpha: n.a });
  });
  // the bar: the terms stacked to scale
  const w1 = QQ * BK * eOut(ramp(t, T_Q + T_VAL[1] + 0.1, T_Q + T_VAL[1] + 0.9)), w2 = QG * BK * eOut(ramp(t, T_G + T_VAL[2] + 0.1, T_G + T_VAL[2] + 0.9)); if (w1 < 1) return;
  const safe = eInOut(ramp(t, T_THIRD, T_THIRD + 0.7)), wa = QALL * BK, res = vis(t, T_BACK[0], null);
  ctx.save();
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6; ctx.fillStyle = AMB; ctx.beginPath(); ctx.roundRect(BX, BY, w1 + w2, BH, 14); ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.roundRect(BX, BY, w1 + w2, BH, 14); ctx.clip();
  ctx.fillStyle = AMB; ctx.fillRect(BX, BY, w1, BH); ctx.fillStyle = C.eff; ctx.fillRect(BX + w1, BY, w2, BH);
  if (w2 > 3) { ctx.fillStyle = C.paper; ctx.fillRect(BX + w1 - 2, BY, 4, BH); }
  if (safe > 0) { ctx.fillStyle = `rgba(248,244,235,${(0.66 * safe).toFixed(3)})`; ctx.fillRect(BX + wa, BY, BW, BH); ctx.fillStyle = `rgba(59,75,94,${safe.toFixed(3)})`; ctx.fillRect(BX, BY, wa, BH); }
  ctx.restore();
  const la = 1 - ramp(t, T_THIRD - 0.1, T_THIRD + 0.3);
  drawRich(ctx, 'soil above the base', BX + QQ * BK / 2, BY + BH / 2 + 11, 30, { font: 'TB', align: 'center', alpha: ramp(w1, QQ * BK * 0.9, QQ * BK) * la });
  drawRich(ctx, '<w>soil below the base</w>', BX + QQ * BK + QG * BK / 2, BY + BH / 2 + 11, 30, { font: 'TB', align: 'center', alpha: ramp(w2, QG * BK * 0.9, QG * BK) * la });
  if (safe > 0) {                                                   // a third of it
    ctx.globalAlpha = safe; ctx.strokeStyle = C.ink; ctx.lineWidth = 4.5; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.roundRect(BX, BY, wa, BH, [14, 0, 0, 14]); ctx.stroke();
    drawRich(ctx, `<w>${r0(QALL)} kPa</w>`, BX + wa / 2, BY + BH / 2 + 14, 40, { font: 'TB', align: 'center', alpha: res.a }); ctx.globalAlpha = 1;
  }
  const sv = vis(t, T_SUM + 0.5, null);                             // the sum
  if (sv.a > 0.01) {
    ctx.save(); ctx.globalAlpha = sv.a; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round'; const yl = BY + BH + 18;
    ctx.beginPath(); ctx.moveTo(BX, yl); ctx.lineTo(BX + BW, yl); ctx.moveTo(BX, yl - 11); ctx.lineTo(BX, yl + 11); ctx.moveTo(BX + BW, yl - 11); ctx.lineTo(BX + BW, yl + 11); ctx.stroke(); ctx.restore();
    const yt = BY + BH + 70;
    drawRich(ctx, `<m>q</m><s><m>u</m></s> = <o>${r0(QU)} kPa</o>`, BX + BW / 2, yt + sv.dy * 0.4, 48, { font: 'TB', align: 'center', alpha: sv.a * (1 - ramp(t, T_THIRD, T_THIRD + 0.3)) });
    const lhs = `${r0(QU)} ÷ ${FS} = `, rhs = `<o>${r0(QALL)} kPa</o>`, x0 = BX + BW / 2 - layoutRich(ctx, lhs + rhs, 48, 'TB').width / 2;   // the division, then its result
    const dl = drawRich(ctx, lhs, x0, yt, 48, { font: 'TB', alpha: ramp(t, T_THIRD + 0.3, T_THIRD + 0.7) });
    drawRich(ctx, rhs, x0 + dl.width, yt + res.dy * 0.4, 48, { font: 'TB', alpha: res.a });
  }
  ctx.restore();
}

// ---------- headlines ----------
const HEADS = [                                                     // [lines, in, out, size]
  [['How much load can soil', 'take <o>before it fails</o>?'], -0.8, 3.95, 78],
  [['Push a footing hard enough,', 'and a <o>wedge of soil</o>', 'is forced down with it.'], T_PUSH, T_SIDE - 0.05, 64],
  [['The wedge shoves the soil', 'aside, and the ground', '<o>heaves up</o> on both sides.'], T_SIDE, T_RES - 0.05, 64],
  [['<o>Three things</o>', 'hold it back:'], T_RES, T_EX - 0.05, 64],
  [[`A strip footing ${B} m wide,`, `${D} m deep. Sand, <o><m>φ′</m> = ${PHI}°</o>.`], T_EX, T_C0 - 0.05, 64],
  [['No cohesion, so the', 'first term is <o>zero</o>.'], T_C0, T_Q - 0.05, 64],
  [['The soil above the base', `adds <o>${r0(QQ)} kPa</o>.`], T_Q, T_G - 0.05, 64],
  [['The soil below adds', `<o>${r0(QG)} kPa</o>.`], T_G, T_SUM - 0.05, 64],
  [['Together, the ground', `fails at <o>${r0(QU)} kPa</o>.`], T_SUM, T_SAFE - 0.05, 64],
  [[`Divide by a safety factor of ${FS}`], T_SAFE, null, 64],
  [[`and design for <o>${r0(QALL)} kPa</o>.`], T_BACK[0] - 0.1, null, 64, 420],
];
function sceneText(ctx, t) {
  HEADS.forEach(([lines, a, b, size, y], i) => headline(ctx, t, lines, a, b, i ? { y: y || 338, size, lh: 82 } : { y: 352, size }));
  const tv = vis(t, T_FAIL[1] - 0.1, T_RES - 0.05);
  if (tv.a > 0.005) drawRich(ctx, '<g>= general shear failure</g>', 80, 584 + tv.dy * 0.5, 42, { font: 'TB', alpha: tv.a });
}

function draw(ctx, t) {
  const cam = camAt(t), d = settleAt(t);
  drawGround(ctx, cam, d);
  drawBody(ctx, t, cam); drawOver(ctx, t, cam);
  drawMech(ctx, t, cam, d); drawSlip(ctx, t, cam);
  drawFooting(ctx, cam, d); drawLoad(ctx, t, cam, d); drawFlow(ctx, t, cam, d);
  drawLabels(ctx, t, cam, d); drawMath(ctx, t);
  gw.chip(ctx, t, 'BEARING CAPACITY');
  sceneText(ctx, t);
}

function info() {
  const mctx = createCanvas(8, 8).getContext('2d'), wid = (s, size, font) => +layoutRich(mctx, s, size, font).width.toFixed(0);
  const div = (x, z) => { const h = 1e-3; return (vel(x + h, z)[0] - vel(x - h, z)[0] + vel(x, z + h)[1] - vel(x, z - h)[1]) / (2 * h); };
  let heave = 0; for (let i = 0; i < 2000; i++) heave -= vel(HB + (i + 0.5) / 2000 * L3, -0.01)[1] * L3 / 2000;   // soil that comes up beside the footing, per unit settlement
  const up = [0.05, 1, 2, 4, 6, 8].map(dx => +(-(fwd(HB + dx, -D, DM)[1] + D)).toFixed(3));
  return {
    inputs: { phi_deg: PHI, B_m: B, D_m: D, gamma_kN_m3: GAMMA, c_kPa: COH, factor_of_safety: FS },
    factors: { Nq: +NQ.toFixed(4), Nc: +NC.toFixed(4), Ngamma_Vesic: +NG.toFixed(4), shown: `Nq = ${f1(NQ)}, Ngamma = ${f1(NG)}`,
      other_Ngamma_for_comparison: { Meyerhof_1963: +((NQ - 1) * Math.tan(1.4 * PHI * RAD)).toFixed(2), Hansen_1970: +(1.5 * (NQ - 1) * TANP).toFixed(2), EC7: +(2 * (NQ - 1) * TANP).toFixed(2) } },
    terms_kPa: { surcharge_q: Q, cohesion_c_Nc: +QC.toFixed(3), surcharge_q_Nq: +QQ.toFixed(3), weight_half_gamma_B_Ngamma: +QG.toFixed(3), q_ult: +QU.toFixed(3), q_design: +QALL.toFixed(3) },
    shown: { terms: VALS, q_ult: r0(QU), q_design: r0(QALL), sums: SUMS,
      rounded_terms_add_up: +VALS[0] + +VALS[1] + +VALS[2] === Math.round(QU), shown_factors_give_shown_terms: Math.round(Q * +f1(NQ)) === +VALS[1] && Math.round(0.5 * GAMMA * B * +f1(NG)) === +VALS[2],
      shown_total_over_FS: Math.round(Math.round(QU) / FS) === Math.round(QALL) },
    slip_surface_m: { wedge_base_angle_deg: ALPHA / RAD, wedge_depth: +APEX.toFixed(3), spiral_r0: +R0.toFixed(3), spiral_r1: +R1.toFixed(3), passive_angle_deg: TH3 / RAD, passive_top_length: +L3.toFixed(3),
      half_width_at_base_level: +XOUT.toFixed(3), half_width_over_B: +(XOUT / B).toFixed(3), deepest_point_below_base: +ZMAX.toFixed(3), deepest_over_B: +(ZMAX / B).toFixed(3),
      end_of_spiral: SPIRAL[48].map(v => +v.toFixed(3)), slope_of_last_stretch_deg: +(Math.atan2(SPIRAL[48][1], XOUT - SPIRAL[48][0]) / RAD).toFixed(3) },
    movement_drawn: { settlement_m: [D1, DM], times_the_width: +(DM / B).toFixed(2), velocity_in_the_wedge: vel(0.3, 0.4), divergence_at_points: [[1.5, 1], [3, 1.5], [6, 0.8], [0.5, 1.2]].map(p => +div(p[0], p[1]).toExponential(1)),
      soil_coming_up_per_side_over_half_width_going_down: +(heave / HB).toFixed(4), heave_of_the_surface_m_at_distance_from_the_edge: up },
    layout: { headline_widths_px: HEADS.map(([lines, , , size]) => lines.map(s => wid(s, size, 'HD'))), must_stay_below: 860,
      term_spans: TERMS.map((s, i) => { const w = wid(s, FSZ, 'TB'); return [TX[i] - w / 2, TX[i] + w / 2]; }), name_spans: NAMES.map((l, i) => { const w = Math.max(...l.map(s => wid(s, 30, 'TB'))); return [TX[i] - w / 2, TX[i] + w / 2]; }),
      sum_spans: SUMS.map((s, i) => { const w = wid(s, 30, 'TS'); return [TX[i] - w / 2, TX[i] + w / 2]; }), bar_px: [+(QQ * BK).toFixed(1), +(QG * BK).toFixed(1), +(QALL * BK).toFixed(1)],
      wide_view_px: { slip_surface_from_x: CX - XOUT * FAR, to_x: CX + XOUT * FAR, base_y: YG + D * FAR, deepest_y: +(YG + (D + ZMAX) * FAR).toFixed(0), deepest_y_after_failure: +(YG + (D + ZMAX + DM) * FAR).toFixed(0) } },
  };
}

gw.run({ dir: __dirname, cuts: [0, 3.8, T_SIDE, T_RES, T_EX, T_C0, T_Q, T_G, T_SUM, T_SAFE, T_FIN], init, draw, info });
