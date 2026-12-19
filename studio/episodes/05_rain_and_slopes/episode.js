'use strict';
// Short 05 - Rain and slopes: why slopes fail after rain and not in the dry season.
// Long uniform (infinite) slope, c' = 0, seepage parallel to the slope, water table at a height m x (slab depth) above
// the slip surface, one unit weight for the slab. On the slip surface: sigma = gamma z cos2(beta),
// u = m gamma_w z cos2(beta), tau = gamma z sin(beta) cos(beta), so
//   FoS = (1 - m gamma_w / gamma_sat) tan(phi') / tan(beta).
// m = 0 is the dry slope of Short 04 (1.34); m = 1, water table at the surface, is (gamma' / gamma_sat) tan(phi') / tan(beta).
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eSine, mulberry32, vis, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const RAD = Math.PI / 180, BETA = 25, PHI = 32, GSAT = 20, GWAT = 9.81;       // slope and friction angle (degrees), unit weights (kN/m3); c' = 0
const B = BETA * RAD, TANPHI = Math.tan(PHI * RAD);
const share = m => clamp(m) * GWAT / GSAT;                                    // pore pressure / total normal stress on the slip surface
const drive = Math.sin(B);                                                    // driving force on a slice of weight 1: W sin(beta)
const resist = m => Math.cos(B) * (1 - share(m)) * TANPHI;                    // the friction it can get: (W cos(beta) - U) tan(phi')
const fos = m => resist(m) / drive;
const FDRY = fos(0), M1 = (1 - 1 / FDRY) * GSAT / GWAT;                       // M1: the water level at which the factor of safety passes 1
const ZONE = { red: '#D2402A', amber: '#E8A93A', green: '#4E9A4A' };
const f2 = v => v.toFixed(2);

// ---------- story ----------
// 0-3.8 hook | 3.8-20.2 one slice of the slope (panel) | 20.2-40.95 the slope: dry, then the water table at the surface | 40.95-45.5 the same slope with drains
// The water table is given as w = its height above the slip surface / slab depth (below the slip surface when negative).
const W0 = -3.0, WH = -0.9, WD = -0.2;                                        // dry season (deep); start of the hook; kept by the drains
const T_EX = 20.2, T_DRY = 24.05, T_RAIN = 27.65, T_SLIP = 29.4, T_TOP = 33.4, T_PORE = 31.05, T_FALL = 35.45, T_GO = 38.0, T_STOP = 40.6, T_FIX = 40.95, T_END = 45.5;
const T_CROSS = T_SLIP + (T_TOP - T_SLIP) * Math.acos(1 - 2 * M1) / Math.PI;  // story time at which the factor of safety passes 1
function wAt(t) {                                                             // the slope left to itself
  if (t < 4.4) return lerp(WH, -0.25, eInOut(ramp(t, -0.6, 3.7)));           // hook: rain, and the water table on its way up
  if (t < 20) return lerp(-0.25, W0, eInOut(ramp(t, 4.4, 6.4)));             // back to the dry season behind the panel
  if (t < T_SLIP) return lerp(W0, 0, eInOut(ramp(t, T_RAIN + 0.1, T_SLIP)));
  return eSine(ramp(t, T_SLIP, T_TOP));                                       // through the slab, up to the surface
}
const wFix = t => lerp(1, WD, eInOut(ramp(t, T_FIX + 0.55, T_FIX + 2.4)));    // the drained slope: the water drains out
const rainAt = t => (t < 10 ? 1 - ramp(t, 3.8, 4.8) : ramp(t, T_RAIN, T_RAIN + 0.6));
const mGauge = t => clamp(t < T_FIX + 0.55 ? wAt(t) : wFix(t));              // what the gauge reads
const SMAX = 118, SCREEP = 15;                                                // how far the slab goes, and how far it creeps before it runs (px)
function slideAt(t) {                                                         // creep from the moment FoS < 1 (constant acceleration), then the slide
  if (t <= T_CROSS) return 0;
  const vc = 2 * SCREEP / (T_GO - T_CROSS);
  if (t < T_GO) { const p = (t - T_CROSS) / (T_GO - T_CROSS); return SCREEP * p * p; }
  const tm = T_STOP - T_GO, q = ramp(t, T_GO, T_STOP), vm = (SMAX - SCREEP - tm * vc / 2) / (tm * 8 / 15);
  return SCREEP + tm * (vc * (q - q * q / 2) + 16 * vm * (q ** 3 / 3 - q ** 4 / 2 + q ** 5 / 5));
}
const waver = () => 1.15 + 0.25 * Math.sin(S.amb * 1.7) + 0.04 * Math.sin(S.amb * 4.3);       // needle before the answer is known
const needleAt = t => (t < 10 ? waver() : lerp(waver(), fos(mGauge(t)), eInOut(ramp(t, T_DRY + 0.85, T_DRY + 1.65))));

// ---------- the slope ----------
const XT = 170, YT = 1400, XC = 900, DS = 100, XI0 = 34;                      // toe, crest x, slab depth, where the slip surface comes out
const UX = Math.cos(B), UY = -Math.sin(B), NX = Math.sin(B), NY = Math.cos(B), LS = (XC - XT) / UX, YC = YT - (XC - XT) * Math.tan(B), X1 = LS - 36;
const P = (xi, eta) => [XT + xi * UX + eta * NX, YT + xi * UY + eta * NY];     // xi up the slope from the toe, eta into the ground
const SLIP = Array.from({ length: 61 }, (_, k) => { const xi = lerp(XI0, X1, k / 60); return [xi, DS * Math.min(eSine(clamp((xi - XI0) / 150)), clamp((X1 - xi) / 44))]; });
const SURF = '#54401F', BAND = 'rgba(134,100,52,0.5)', HALO = 'rgba(255,253,248,0.95)';
let SKY, TEX, TUFTS, DROPS, MODEL;
function init() {
  SKY = createCanvas(W, H); const g = SKY.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 900);
  gr.addColorStop(0, C.skyTop); gr.addColorStop(1, C.skyBot); g.fillStyle = gr; g.fillRect(0, 0, W, 900); g.fillStyle = C.skyBot; g.fillRect(0, 900, W, H - 900);
  TEX = gw.makeGround({ yg: 860, strata: [{ to: H, kind: 'sand' }], seed: 41, grass: false, topsoil: false });
  const rnd = mulberry32(7); TUFTS = [];
  for (let x = 8; x < W; x += 20 + rnd() * 22) for (let j = -1; j <= 1; j++) TUFTS.push({ x: x + j * 5, h: 12 + rnd() * 16, lean: (rnd() - 0.5) * 14 + j * 5, c: rnd() < 0.5 ? C.grass : C.grass2 });
  const r2 = mulberry32(19); DROPS = Array.from({ length: 130 }, () => ({ x: r2() * (W + 330), ph: r2(), v: 1500 + 600 * r2(), l: 28 + 18 * r2(), a: 0.2 + 0.26 * r2() }));
  MODEL = modelGround();
}
const path = (ctx, pts) => { ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); };
function rpill(ctx, xi, eta, str, size, o = {}) {                             // a label lying along the slope
  if (o.alpha != null && o.alpha <= 0.003) return;
  const [x, y] = P(xi, eta); ctx.save(); ctx.translate(x, y); ctx.rotate(-B); pill(ctx, 0, 0, str, size, o); ctx.restore();
}
function rain(ctx, k) {                                                       // on the real clock
  ctx.save(); ctx.lineCap = 'round'; ctx.lineWidth = 3;
  for (const d of DROPS) {
    const y = ((d.ph + S.amb * d.v / 1560) % 1) * 1560 - 60, x = d.x - (y + 60) * 0.19;
    ctx.strokeStyle = `rgba(43,123,224,${(d.a * k).toFixed(3)})`;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + d.l * 0.187, y - d.l * 0.982); ctx.stroke();
  }
  ctx.restore();
}
function tableMark(ctx, x, y, a) {                                            // the usual water-table symbol, sitting on the line
  if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = C.water; ctx.strokeStyle = C.paper; ctx.lineWidth = 3; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x - 22, y - 44); ctx.lineTo(x + 22, y - 44); ctx.lineTo(x, y - 8); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = HALO; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x - 15, y + 15); ctx.lineTo(x + 15, y + 15); ctx.moveTo(x - 8, y + 27); ctx.lineTo(x + 8, y + 27); ctx.stroke(); ctx.restore();
}
// One state of the site: o.w water table, o.s how far the slab has slid (px), o.rain 0..1, o.fix = the drained slope.
function drawSite(ctx, t, o) {
  const { w, s } = o, m = clamp(w), dv = (1 - w) * DS / UX, dl = Math.max(dv, 7);
  const wt = k => [[-10, YT + k], [XT, YT + k], [XC, YC + k], [W + 10, YC + k]];       // the ground profile moved down by k
  const water = () => {                                                       // everything below the water table, and the line itself
    path(ctx, [...wt(dv), [W + 10, H], [-10, H]]); ctx.closePath(); ctx.fillStyle = 'rgba(24,104,214,0.42)'; ctx.fill();
    ctx.strokeStyle = C.water; ctx.lineWidth = 6; ctx.lineJoin = 'round'; path(ctx, wt(dl)); ctx.stroke();
  };
  ctx.drawImage(SKY, 0, 0);
  if (o.rain > 0.01) rain(ctx, o.rain);
  // the slab that can slide (drawn first: where it runs into the ground at the toe, the ground hides it)
  const top = [P(XI0 - s, 0), P(X1 - s, 0)], under = SLIP.map(([xi, d]) => P(xi - s, d)).reverse();
  ctx.save(); path(ctx, [...top, ...under]); ctx.closePath(); ctx.clip();
  ctx.drawImage(TEX, -s * UX, -s * UY);
  ctx.fillStyle = 'rgba(255,247,224,0.2)'; ctx.fillRect(0, 0, W, H);
  ctx.lineWidth = 46; ctx.strokeStyle = BAND; path(ctx, top); ctx.stroke();
  water();                                                                    // its water goes with it: the water table is parallel to the slope
  ctx.restore();
  ctx.lineWidth = 6; ctx.strokeStyle = SURF; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; path(ctx, s > 1 ? [...top, under[0], under[1]] : top); ctx.stroke();
  // the ground that stays
  const scar = SLIP.map(([xi, d]) => P(xi, d)), left = [[-10, YT], [XT, YT], P(XI0, 0)], right = [P(X1, 0), [XC, YC], [W + 10, YC]];
  ctx.save(); path(ctx, [...left, ...scar, ...right, [W + 10, H], [-10, H]]); ctx.closePath(); ctx.clip();
  ctx.drawImage(TEX, 0, 0);
  ctx.lineWidth = 46; ctx.strokeStyle = BAND; path(ctx, left); ctx.stroke(); path(ctx, right); ctx.stroke();
  water();
  ctx.restore();
  ctx.lineWidth = 6; ctx.strokeStyle = SURF; ctx.lineCap = 'round'; path(ctx, left); ctx.stroke(); path(ctx, right); ctx.stroke();
  // grass on the flat ground
  ctx.lineCap = 'round'; ctx.lineWidth = 3.4;
  for (const f of TUFTS) {
    if (f.x > XT - 8 && f.x < XC + 12) continue; const y = f.x < XT ? YT : YC;
    ctx.strokeStyle = f.c; ctx.beginPath(); ctx.moveTo(f.x, y - 1); ctx.quadraticCurveTo(f.x + f.lean * 0.2, y - f.h * 0.6, f.x + f.lean, y - f.h); ctx.stroke();
  }
  // where the slab has left: the bare slip surface; where it still sits: a dashed line
  const ex = X1 - s, bare = SLIP.filter(([xi]) => xi >= ex - 34).map(([xi, d]) => P(xi, d));
  if (s > 1 && bare.length > 1) { ctx.lineWidth = 5; ctx.strokeStyle = SURF; path(ctx, [...bare, P(X1, 0)]); ctx.stroke(); }
  const cov = SLIP.filter(([xi]) => xi < ex - 26 && xi > XI0 + 6).map(([xi, d]) => P(xi, d));
  if (cov.length > 1) {
    ctx.save(); ctx.globalAlpha = 1 - 0.55 * ramp(s, 0, 30); ctx.lineWidth = 5; ctx.strokeStyle = C.paper; ctx.setLineDash([16, 13]); ctx.lineDashOffset = t < 4.6 ? S.amb * 26 : 0;
    path(ctx, cov); ctx.stroke(); ctx.restore();
  }
  // the soil that has come down piles up at the toe
  if (s > 0.5) {
    const L1 = 24 + 0.9 * s, hm = Math.min(50, 5 + 0.42 * s), xr = XT + 64, yr = YT - 64 * Math.tan(B);
    const heap = () => { ctx.beginPath(); ctx.moveTo(XT - L1, YT); ctx.bezierCurveTo(XT - L1 + 8, YT - hm * 1.2, XT - L1 * 0.45, YT - hm * 1.3, xr, yr); };
    ctx.save(); heap(); ctx.lineTo(xr, YT + 4); ctx.lineTo(XT - L1, YT + 4); ctx.closePath(); ctx.clip();
    ctx.drawImage(TEX, -s * 0.5, -60); ctx.fillStyle = 'rgba(255,247,224,0.2)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = `rgba(24,104,214,${(0.42 * m).toFixed(3)})`; ctx.fillRect(0, 0, W, H); ctx.restore();
    ctx.lineWidth = 6; ctx.strokeStyle = SURF; heap(); ctx.stroke();
  }
  if (o.fix) drawDrains(ctx, t, o);
  // water moving down the slope inside the slab, just above the slip surface
  const fa = o.fix ? 0 : ramp(w, 0.3, 0.62) * (1 - ramp(s, 10, 40));
  if (fa > 0.01) for (let k = 0; k < 5; k++) {
    const f = (S.amb * 0.13 + k / 5) % 1, xi = lerp(710, 190, f) - s;
    arrow(ctx, ...P(xi, DS - 18), ...P(xi - 40, DS - 18), { w: 6, head: 17, color: C.waterDeep, outline: HALO, outlineW: 3.5, alpha: Math.sin(Math.PI * f) * fa });
  }
  const [mx, my] = P(730, 0); if (!o.fix) tableMark(ctx, mx, my + dl, 1 - ramp(s, 2, 14));     // rides up with the water table
  annotate(ctx, t, o);
}
// three pipes drilled up into the slope from its face, through the slip surface; what they collect runs out at the face
function drawDrains(ctx, t, o) {
  const run = ramp(o.w, WD, 0.6), ca = Math.cos(8 * RAD), sa = Math.sin(8 * RAD), L = 440;
  ctx.save(); ctx.lineCap = 'butt';
  for (const xi of [50, 210, 370]) {
    const [xa, ya] = P(xi, 0), x0 = xa - 20 * ca, y0 = ya + 20 * sa, x1 = xa + L * ca, y1 = ya - L * sa;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 15; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.strokeStyle = C.paper; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(x0 - 2, y0 + 0.3); ctx.lineTo(x1 - 3, y1 + 0.4); ctx.stroke();
    ctx.strokeStyle = C.water; ctx.lineWidth = 4; ctx.setLineDash([13, 10]); ctx.lineDashOffset = S.amb * 46;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1 - 6, y1 + 0.8); ctx.stroke(); ctx.setLineDash([]);
    for (let k = 0; k < 4; k++) {                                              // the water it lets out, running down the face
      const f = (S.amb * 1.3 + k / 4 + xi * 0.013) % 1, d = 8 + 84 * f * f;
      ctx.globalAlpha = (0.35 + 0.65 * run) * (1 - f * f); ctx.fillStyle = C.water;
      ctx.beginPath(); ctx.ellipse(x0 - 4 - d * UX, y0 + 9 + d * -UY, 5.5, 8, 0, 0, 6.2832); ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  ctx.restore();
}
// labels, angles and the two forces on the slab
function annotate(ctx, t, o) {
  const { w, s } = o, m = clamp(w);
  if (!o.fix && t < 5) {
    const hk = vis(t, 0.3, 3.95);
    rpill(ctx, 0.45 * LS, DS * 0.5, 'possible slip surface', 30, { h: 50, alpha: hk.a });
    rpill(ctx, 0.6 * LS, (1 - w) * DS + 40, '<b>water table ↑</b>', 32, { font: 'TB', h: 52, alpha: vis(t, 0.45, 3.95).a });
  }
  if (t < T_EX - 1) return;
  const av = vis(t, T_EX + 0.7, null);
  if (av.a > 0.01) {                                              // slope angle at the toe
    ctx.save(); ctx.globalAlpha = av.a * 0.75; ctx.strokeStyle = C.ink; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
    ctx.setLineDash([11, 10]); ctx.beginPath(); ctx.moveTo(XT + 4, YT); ctx.lineTo(XT + 204, YT); ctx.stroke(); ctx.setLineDash([]);
    ctx.beginPath(); ctx.arc(XT, YT, 176, -B, 0); ctx.stroke(); ctx.restore();
    pill(ctx, XT + 24, YT + 42, `<m>β</m> = ${BETA}°`, 34, { font: 'TB', align: 'left', h: 54, alpha: av.a });
  }
  pill(ctx, 936, YT + 42, `<o><m>φ′</m> = ${PHI}°</o>, <m>c′</m> = 0, <m>γ</m><s>sat</s> = ${GSAT} kN/m³`, 30, { align: 'right', h: 54, alpha: vis(t, T_EX + 2.0, null).a });
  if (!o.fix) {
    rpill(ctx, 0.5 * LS, DS + 38, 'slip surface', 30, { h: 50, alpha: vis(t, T_EX + 1.0, T_RAIN + 0.6).a });
    rpill(ctx, 0.7 * LS, DS + 38, '<b>← flow parallel to the slope</b>', 30, { h: 50, alpha: vis(t, T_PORE + 0.6, null).a * (1 - ramp(s, 20, 60)) });
  } else { pill(ctx, 318, 1218, '<b>drains</b>', 32, { font: 'TB', h: 54, alpha: vis(t, T_FIX + 0.6, null).a }); return; }
  // tug of war along the slope, to scale (forces on a slice of weight 1)
  const tv = vis(t, T_DRY + 0.9, null).a * (1 - ramp(s, 8, 44)), gr = eOut(ramp(t, T_DRY + 0.9, T_DRY + 1.6));
  if (tv > 0.01) {
    const xm = 0.5 * LS - s, K = 420, Ld = K * drive * gr, Lr = K * resist(m) * gr, Lr0 = K * resist(0), out = { outline: HALO, outlineW: 5, w: 12, head: 30, alpha: tv };
    const pu = 3.5 * Math.sin(S.amb * 3.2), pr = 3.5 * Math.sin(S.amb * 3.2 + 2.2), pct = Math.round(100 * share(m));
    if (Lr0 - Lr > 16) {                                          // what the friction was when dry
      ctx.save(); ctx.globalAlpha = 0.55 * tv; ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.setLineDash([3, 12]);
      path(ctx, [P(xm + 14 + Lr + 14, DS * 0.5), P(xm + 14 + Lr0, DS * 0.5)]); ctx.stroke(); ctx.setLineDash([]);
      path(ctx, [P(xm + 14 + Lr0, DS * 0.5 - 15), P(xm + 14 + Lr0, DS * 0.5 + 15)]); ctx.stroke(); ctx.restore();
    }
    arrow(ctx, ...P(xm - 14 - pu, DS * 0.5), ...P(xm - 14 - pu - Ld, DS * 0.5), { ...out, color: C.ink });
    arrow(ctx, ...P(xm + 14 + pr, DS * 0.5), ...P(xm + 14 + pr + Lr, DS * 0.5), { ...out, color: C.eff });
    rpill(ctx, xm - 118, -38, 'driving', 30, { font: 'TB', h: 50, alpha: tv });
    rpill(ctx, xm + 78, -38, '<o>resisting</o>', 30, { font: 'TB', h: 50, alpha: tv });
    rpill(ctx, xm + 229, -38, `<w>−${pct}%</w>`, 30, { font: 'TB', h: 50, bg: C.eff, alpha: tv * ramp(share(m), 0.012, 0.06) });
  }
}

// ---------- the gauge ----------
const DIAL = { x: 540, y: 808, R: 258 }, ang = f => Math.PI * (1 + clamp((f - 0.5) / 1.2, 0, 1));    // 0.5 at the left, 1.7 at the right
function drawDial(ctx, t) {
  const a = (1 - ramp(t, 3.8, 4.2)) + ramp(t, T_EX - 0.1, T_EX + 0.4); if (a < 0.005) return;
  const { x, y, R } = DIAL, rb = R - 98, f = needleAt(t), at = (th, r) => [x + r * Math.cos(th), y + r * Math.sin(th)];
  ctx.save(); ctx.globalAlpha = a;
  const plate = () => { ctx.beginPath(); ctx.arc(x, y, R, Math.PI, 2 * Math.PI); ctx.lineTo(x + R, y + 42); ctx.arcTo(x + R, y + 64, x + R - 22, y + 64, 22); ctx.lineTo(x - R + 22, y + 64); ctx.arcTo(x - R, y + 64, x - R, y + 42, 22); ctx.closePath(); };
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 8; ctx.fillStyle = C.paper; plate(); ctx.fill(); ctx.restore();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; plate(); ctx.stroke();
  ctx.lineWidth = 38; ctx.lineCap = 'butt';
  for (const [f0, f1, col] of [[0.5, 1.0, ZONE.red], [1.0, 1.3, ZONE.amber], [1.3, 1.7, ZONE.green]]) { ctx.strokeStyle = col; ctx.beginPath(); ctx.arc(x, y, rb, ang(f0), ang(f1)); ctx.stroke(); }
  ctx.lineCap = 'round';
  for (let k = 0; k <= 12; k++) {                                  // ticks every 0.1, labels where it matters
    const th = ang(0.5 + k / 10), major = k === 5 || k === 8 || k === 10;
    if (k === 5 || k === 8) { ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(...at(th, rb - 20)); ctx.lineTo(...at(th, rb + 20)); ctx.stroke(); }
    if (k > 0 && k < 12) { ctx.strokeStyle = C.ink; ctx.lineWidth = major ? 5 : 3; ctx.beginPath(); ctx.moveTo(...at(th, rb + 25)); ctx.lineTo(...at(th, rb + (major ? 36 : 33))); ctx.stroke(); }
  }
  for (const [fv, lab] of [[1.0, '1.0'], [1.3, '1.3'], [1.5, '1.5']]) { const q = at(ang(fv), R - 31); drawRich(ctx, lab, q[0], q[1] + 12, 34, { font: 'TB', align: 'center' }); }
  drawRich(ctx, 'slides', x - R + 24, y + 42, 30, { font: 'TB', color: ZONE.red });
  drawRich(ctx, 'safe', x + R - 24, y + 42, 30, { font: 'TB', color: ZONE.green, align: 'right' });
  const th = ang(f) + 0.008 * Math.sin(S.amb * 9);
  ctx.strokeStyle = C.ink; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(...at(th + Math.PI, 26)); ctx.lineTo(...at(th, rb - 26)); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 20, 0, 6.2832); ctx.fill(); ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(x, y, 7, 0, 6.2832); ctx.fill();
  drawRich(ctx, 'FACTOR OF SAFETY', x, y - R - 20, 26, { font: 'TB', color: C.soft, align: 'center', spacing: '4px' });
  ctx.restore();
  // the number behind the needle: dry, then with the share of the load that the water carries
  const rv = vis(t, T_DRY + 1.2, null); if (rv.a < 0.01) return;
  const m = mGauge(t), wet = ramp(t, T_SLIP - 0.15, T_SLIP + 0.15), py = y + 120 + rv.dy * 0.4;
  if (wet < 1) pill(ctx, x, py, `tan ${PHI}° ÷ tan ${BETA}° = <o>${f2(FDRY)}</o>`, 44, { font: 'TB', h: 74, alpha: rv.a * (1 - wet) });
  const sh = Math.round(100 * share(m)) / 100, fd = Math.round(100 * FDRY) / 100;      // the product of the two numbers as they are shown
  if (wet > 0) pill(ctx, x, py, `(1 − <b>${f2(sh)}</b>) × ${f2(fd)} = <o>${f2((1 - sh) * fd)}</o>`, 44, { font: 'TB', h: 74, alpha: rv.a * wet });
}

// ---------- the model: one slice of a long slope ----------
// A gentler slope than the example (17 degrees), so that the slice still holds, just, with the water table at the
// surface and the whole mechanism can be shown: friction falls by 49 %, the pull does not change.
const BETA_M = 17, BM = BETA_M * RAD, MC = Math.cos(BM), MS = Math.sin(BM), MODEL_M = 1;
const driveM = MS, resistM = m => MC * (1 - share(m)) * TANPHI, fosM = m => resistM(m) / driveM;
const MX0 = 190, MX1 = 890, MY0 = 1190, MT = 190, MD = 115, MK = 410, MXA = 190, MXB = 440;   // slip surface from (MX0, MY0); soil above it and ground shown below it (px, normal to the slope); force scale; the slice
const MLP = (MX1 - MX0) / MC, MRISE = (MX1 - MX0) * Math.tan(BM), MTV = MT / MC, MDV = MD / MC;
const MBAND = [[MX0, MY0 + MDV], [MX1, MY0 + MDV - MRISE], [MX1, MY0 - MTV - MRISE], [MX0, MY0 - MTV]];
const MP = (x, y) => [MX0 + x * MC + y * MS, MY0 - x * MS + y * MC];              // x along the slip surface, y into the ground
const hModel = t => (t < 13.3 ? lerp(-(MD + 14), 0, eInOut(ramp(t, 12.4, 13.3))) : MODEL_M * MT * (1 - (1 - ramp(t, 13.3, 19.0)) ** 2));   // water table above the slip surface (px): quickly at first, then more slowly
function modelGround() {                                                       // the part that never changes, drawn once
  const cv = createCanvas(W, H), g = cv.getContext('2d'), rnd = mulberry32(31);
  const poly = pts => { g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.closePath(); };
  poly(MBAND); g.fillStyle = '#F0E3BF'; g.fill();                                                                          // the soil above the slip surface
  poly([MBAND[0], MBAND[1], [MX1, MY0 - MRISE], [MX0, MY0]]); g.fillStyle = '#E3CE9E'; g.fill();                           // the ground below it
  g.save(); poly(MBAND); g.clip();
  for (let k = 0; k < 620; k++) { g.fillStyle = `rgba(130,96,48,${(0.14 + 0.16 * rnd()).toFixed(3)})`; g.beginPath(); g.arc(MX0 + rnd() * (MX1 - MX0), MY0 + MDV - rnd() * (MRISE + MTV + MDV), 1.3 + rnd() * 2, 0, 6.2832); g.fill(); }
  g.restore();
  g.save(); g.translate(MX0, MY0); g.rotate(-BM);                               // the slice we look at
  g.fillStyle = '#D9B988'; g.beginPath(); g.roundRect(MXA, -MT, MXB - MXA, MT, 8); g.fill();
  g.fillStyle = 'rgba(130,96,48,0.3)';
  for (let k = 0; k < 120; k++) { g.beginPath(); g.arc(MXA + 12 + rnd() * (MXB - MXA - 24), -MT + 10 + rnd() * (MT - 20), 1.4 + rnd() * 2, 0, 6.2832); g.fill(); }
  g.restore();
  return cv;
}
function drawModel(ctx, t) {
  const p = eOut(ramp(t, 3.8, 4.5)) * (1 - eIn(ramp(t, 19.6, 20.2))); if (p < 0.002) return;
  ctx.fillStyle = `rgba(246,242,233,${0.6 * p})`; ctx.fillRect(0, 960, W, H - 960);
  const h = hModel(t), m = clamp(h / MT);
  ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(150, 740, 780, 760, 44); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(150, 740, 780, 760, 44); ctx.stroke();
  ctx.drawImage(MODEL, 0, 0);
  drawRich(ctx, 'one slice of a long, uniform slope', 196, 808, 30, { font: 'TS', color: C.soft });
  // the water table, parallel to the slope
  ctx.save(); path(ctx, MBAND); ctx.closePath(); ctx.clip(); ctx.translate(MX0, MY0); ctx.rotate(-BM);
  ctx.fillStyle = 'rgba(24,104,214,0.30)'; ctx.fillRect(-300, -h, 1500, 900);
  const hl = Math.min(h, MT - 7); ctx.strokeStyle = C.water; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-300, -hl); ctx.lineTo(1200, -hl); ctx.stroke();
  ctx.restore();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round'; path(ctx, MBAND); ctx.closePath(); ctx.stroke();
  // slope angle, under the lower corner
  const [cx, cy] = MBAND[0];
  ctx.save(); ctx.strokeStyle = C.soft; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
  ctx.setLineDash([11, 10]); ctx.beginPath(); ctx.moveTo(cx + 6, cy); ctx.lineTo(cx + 230, cy); ctx.stroke(); ctx.setLineDash([]);
  ctx.beginPath(); ctx.arc(cx, cy, 150, -BM, 0); ctx.stroke(); ctx.restore();
  drawRich(ctx, '<m>β</m>', cx + 196 * Math.cos(BM / 2), cy - 196 * Math.sin(BM / 2) + 16, 44, { align: 'center', color: C.soft });
  // in the slope's own axes: slip surface, slice, forces
  ctx.save(); ctx.translate(MX0, MY0); ctx.rotate(-BM);
  ctx.strokeStyle = 'rgba(19,32,44,0.8)'; ctx.lineWidth = 4; ctx.lineCap = 'butt'; ctx.setLineDash([15, 11]); ctx.beginPath(); ctx.moveTo(4, 0); ctx.lineTo(MLP - 2, 0); ctx.stroke(); ctx.setLineDash([]);
  ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(MXA, -MT, MXB - MXA, MT, 8); ctx.stroke();
  const sl = vis(t, 9.7, null);
  if (sl.a > 0.01) drawRich(ctx, 'slip surface', 96, 40, 30, { font: 'TS', color: C.soft, align: 'center', alpha: sl.a });
  // grains pressing on the slip surface (orange) and water pressure pushing back (blue), to the same scale
  const gs = eOut(ramp(t, 8.7, 9.5)), LN = 150, lu = LN * share(m), small = { w: 9, head: 23, outline: HALO, outlineW: 4 };
  for (const dx of [38, 98, 158]) {
    const x = MXA + dx, ln = LN * (1 - share(m)) * gs;
    if (ln > 4) arrow(ctx, x, -9 - ln, x, -9, { ...small, color: C.eff });
    if (lu > 5) arrow(ctx, x, 9 + lu, x, 9, { ...small, color: C.waterDeep });
  }
  // the pull downhill and the friction, to scale (forces on a slice of weight 1)
  const out = { outline: HALO, outlineW: 5, w: 13, head: 32 }, Ld = MK * driveM * eOut(ramp(t, 4.9, 5.7)), Lr = MK * resistM(m) * eOut(ramp(t, 6.5, 7.3)), Lr0 = MK * resistM(0);
  const pu = 4 * Math.sin(S.amb * 3.2), pr = 4 * Math.sin(S.amb * 3.2 + 2.2), gh = vis(t, 15.0, null).a;
  if (gh > 0.01 && Lr0 - Lr > 14) {                                // what the friction was before the water came
    ctx.save(); ctx.globalAlpha *= 0.6 * gh; ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.setLineDash([3, 12]);
    ctx.beginPath(); ctx.moveTo(MXB + 12 + Lr + 14, -20); ctx.lineTo(MXB + 12 + Lr0, -20); ctx.stroke(); ctx.setLineDash([]);
    ctx.beginPath(); ctx.moveTo(MXB + 12 + Lr0, -35); ctx.lineTo(MXB + 12 + Lr0, -5); ctx.stroke(); ctx.restore();
  }
  if (Ld > 2) arrow(ctx, MXA - 12 - pu, -MT + 48, MXA - 12 - pu - Ld, -MT + 48, { ...out, color: C.ink });
  if (Lr > 2) arrow(ctx, MXB + 12 + pr, -20, MXB + 12 + pr + Lr, -20, { ...out, color: C.eff });
  ctx.restore();
  const halo = { halo: 'rgba(252,249,242,0.92)', haloW: 10, align: 'center' };
  if (gs > 0.01) { const q = MP(MXA + 208, -62); drawRich(ctx, '<o><m>σ′</m></o>', q[0], q[1] + 16, 52, { ...halo, alpha: gs }); }
  if (lu > 5) { const q = MP(MXA + 208, 50); drawRich(ctx, '<b><m>u</m></b>', q[0], q[1] + 13, 52, { ...halo, alpha: ramp(lu, 5, 18) }); }
  // the two relations behind it
  const ra = vis(t, 10.1, null), rb = vis(t, 14.4, null);
  if (ra.a > 0.01) {
    const r = drawRich(ctx, 'friction = <o><m>σ′</m></o> tan <m>φ′</m>', 212, 1384 + ra.dy * 0.4, 42, { font: 'TB', alpha: ra.a });
    drawRich(ctx, 'with <m>c′</m> = 0', r.x0 + r.width + 30, 1382 + ra.dy * 0.4, 30, { font: 'TS', color: C.soft, alpha: ra.a });
  }
  if (rb.a > 0.01) {
    const r = drawRich(ctx, '<o><m>σ′</m></o> = <m>σ</m> − <b><m>u</m></b>', 212, 1456 + rb.dy * 0.4, 42, { font: 'TB', alpha: rb.a });
    drawRich(ctx, 'grains = total − water', r.x0 + r.width + 30, 1454 + rb.dy * 0.4, 30, { font: 'TS', color: C.soft, alpha: rb.a });
  }
  ctx.restore();
}

// ---------- scenes ----------
function tagLine(ctx, t, tIn, tOut, col, text) {
  const v = vis(t, tIn, tOut); if (v.a < 0.005) return;
  if (col === 'o') arrow(ctx, 117, 478 + v.dy, 117, 534 + v.dy, { w: 9, head: 24, color: C.eff, alpha: v.a });
  else arrow(ctx, 117, 534 + v.dy, 117, 478 + v.dy, { w: 9, head: 24, color: C.waterDeep, alpha: v.a });
  drawRich(ctx, `<${col}>${text}</${col}>`, 170, 524 + v.dy, 50, { font: 'TB', alpha: v.a });
}
function sceneHook(ctx, t) {
  headline(ctx, t, ['Why do slopes fail', 'after <b>rain</b>?'], -0.8, 3.95, { size: 84, y: 352 });
}
function sceneModel(ctx, t) {
  drawModel(ctx, t);
  const o = { y: 338, size: 66, lh: 84, maxWidth: 860 };
  headline(ctx, t, ['Weight pulls soil downhill.', '<o>Friction</o> holds it back.'], 4.3, 8.0, o);
  headline(ctx, t, ['Friction comes from grains', 'pressing on the slip surface.'], 8.05, 12.0, o);
  tagLine(ctx, t, 9.5, 12.0, 'o', '= effective stress <m>σ′</m>');
  headline(ctx, t, ['Rain raises the <b>water table</b>.', 'Water carries part of the load.'], 12.05, 16.0, o);
  tagLine(ctx, t, 13.9, 16.0, 'b', '= pore pressure <m>u</m>');
  headline(ctx, t, ['Grains press less:', '<o>less friction</o>. Same pull.'], 16.05, 19.9, o);
}
function sceneExample(ctx, t) {
  const o = { y: 330, size: 68, lh: 82, maxWidth: 860 };
  headline(ctx, t, [`A ${BETA}° slope in sand,`, `friction angle <o>${PHI}°</o>.`], T_EX + 0.1, T_DRY - 0.05, o);
  headline(ctx, t, ['Dry season:', `factor of safety <o>${f2(FDRY)}</o>.`], T_DRY, T_RAIN - 0.05, o);
  headline(ctx, t, ['Rain raises the water table', 'to the surface.'], T_RAIN, T_PORE - 0.05, o);
  headline(ctx, t, ['Water pressure carries', `<b>${Math.round(100 * share(1))}%</b> of the load.`], T_PORE, T_FALL - 0.05, o);
  const d = vis(t, T_PORE + 1.2, T_FALL - 0.05);
  if (d.a > 0.005) drawRich(ctx, `<b><m>u</m></b> ÷ <m>σ</m> = <m>γ</m><s>w</s> ÷ <m>γ</m><s>sat</s> = ${GWAT} ÷ ${GSAT} = <b>${f2(share(1))}</b>`, 80, 476 + d.dy * 0.5, 34, { font: 'TB', color: C.soft, alpha: d.a });
  headline(ctx, t, [`Factor of safety: <o>${f2(fos(1))}</o>.`, 'Below 1, the slope slides.'], T_FALL, T_FIX - 0.05, o);
  headline(ctx, t, ["That's why engineers", '<b>drain</b> slopes.'], T_FIX, null, o);
}

function draw(ctx, t) {
  const wipe = eInOut(ramp(t, T_FIX + 0.1, T_FIX + 0.95)), xw = lerp(-30, W + 30, wipe);
  if (wipe < 1) drawSite(ctx, t, { w: wAt(t), s: slideAt(t), rain: rainAt(t), fix: false });
  if (wipe > 0) {                                                  // the same slope and the same rain, this time with drains
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, xw, H); ctx.clip();
    drawSite(ctx, t, { w: wFix(t), s: 0, rain: 1, fix: true }); ctx.restore();
    if (wipe < 1) { ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.35)'; ctx.shadowBlur = 18; ctx.fillStyle = C.paper; ctx.beginPath(); ctx.roundRect(xw - 4, 1000, 8, H, 4); ctx.fill(); ctx.restore(); }
  }
  gw.chip(ctx, t, 'RAIN AND SLOPES');
  drawDial(ctx, t); sceneHook(ctx, t); sceneModel(ctx, t); sceneExample(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, 12.05, T_EX, T_RAIN, T_FALL, T_FIX, T_END], init, draw,
  info: () => ({
    inputs: { beta_deg: BETA, phi_deg: PHI, c: 0, gamma_sat: GSAT, gamma_w: GWAT, seepage: 'parallel to the slope' },
    tan_phi: +TANPHI.toFixed(5), tan_beta: +Math.tan(B).toFixed(5), gamma_sub: +(GSAT - GWAT).toFixed(2),
    dry: { u_over_sigma: share(0), driving_per_W: +drive.toFixed(4), resisting_per_W: +resist(0).toFixed(4), FoS: +fos(0).toFixed(4), shown: f2(fos(0)) },
    water_table_at_surface: { u_over_sigma: +share(1).toFixed(4), shown_share: f2(share(1)), shown_percent: Math.round(100 * share(1)), driving_per_W: +drive.toFixed(4), resisting_per_W: +resist(1).toFixed(4), FoS: +fos(1).toFixed(4), shown: f2(fos(1)), readout: `(1 - ${f2(share(1))}) x ${f2(FDRY)} = ${f2(fos(1))}`, product_of_the_shown_numbers: +((1 - Math.round(100 * share(1)) / 100) * Math.round(100 * FDRY) / 100).toFixed(4) },
    FoS_is_1_when_water_is_at: +M1.toFixed(4), check_FoS_there: +fos(M1).toFixed(6), story_time_of_that: +T_CROSS.toFixed(3),
    panel: { beta_deg: BETA_M, driving_per_W: +driveM.toFixed(4), resisting_dry: +resistM(0).toFixed(4), FoS_dry: +fosM(0).toFixed(4), highest_water: MODEL_M, u_over_sigma: +share(MODEL_M).toFixed(4), resisting_wet: +resistM(MODEL_M).toFixed(4), FoS_wet: +fosM(MODEL_M).toFixed(4) },
    drained: { m: clamp(WD), FoS: +fos(clamp(WD)).toFixed(4), shown: f2(fos(clamp(WD))) },
    slide_px: [T_CROSS, T_GO, T_STOP].map(x => +slideAt(x).toFixed(2)) }) });
