'use strict';
// Short 06 - Inclinometer: how a landslide that moves deep underground is seen from the surface.
// A grooved casing is grouted into a borehole that reaches stable ground. A probe measures the tilt of the casing over
// its own length L = 0.5 m, every 0.5 m. An interval tilted by theta from the vertical is offset sideways by
// L sin(theta); the offsets, added from the fixed bottom upwards, give the shape of the casing, and its change since
// the first survey is the (horizontal) movement of the ground. Here the casing was vertical at the first survey, so
// the change of an interval is its own L sin(theta).
// Read on 20 Dec 2026 against geoengineer.org/education/instrumentation/slope-inclinometers (S = L sin(theta), wheels
// 0.5 m apart, readings every 0.5 m, grouted casing 3-6 m below the moving zone, tilts accumulated from a stable
// base) and a readout manual's theory page (four orthogonal grooves, change against the initial survey); an
// independent review also checked it against TRB E-Circular E-C129. Nothing here goes beyond the manual probe method.
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, mulberry32, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const RAD = Math.PI / 180;
const L_MM = 500;                                                  // length of the probe between its wheels = reading interval (0.5 m)
const TILT = [0, 0.4, 1.0, 0.4, 0];                                // tilt of five intervals in a row across the slip surface, lowest first (degrees)
const shiftOf = th => L_MM * Math.sin(th * RAD);                   // sideways offset of one interval (mm)
const SHIFT = TILT.map(shiftOf), L_M = L_MM / 1000;
const CUM = SHIFT.reduce((a, v) => [...a, a[a.length - 1] + v], [0]);   // offset of each reading point from the line of the stable bottom (mm)
const TOTAL = CUM[CUM.length - 1];
const Z_SLIP = 20, Z_BOT = 25;                                     // depth of the slip surface and of the borehole (m)
const NI = TILT.length, CHANGED = TILT.map((th, k) => (th > 0 ? k : -1)).filter(k => k >= 0);
const f1 = v => v.toFixed(1);

// ---------- story ----------
// 0-3.8 the question | -8.05 the borehole and the casing | -12.05 the slope moves | -16.75 zoom: the probe is read |
// -23.4 one tilted interval | -39.45 the example: readings, offsets, their sum | -48.05 the profile, and the next surveys
const T_DRILL = 4.45, T_CASE = 5.3, T_GROUT = 6.2, T_MOVE = 8.3, T_ZOOM = 12.05, T_TRI = 16.75, T_EX = T_TRI + 6.65, T_CALC = T_EX + 5.6, T_SUM = T_CALC + 5.25, T_SITE = T_SUM + 5.2, T_RATE = T_SITE + 3.6, T_END = T_RATE + 5.0;
const T_READ = [0, T_EX + 1.9, T_EX + 3.0, T_EX + 3.65, 0], T_SHIFT = [0, T_CALC + 0.7, T_CALC + 1.67, T_CALC + 2.95, 0];   // when each reading and each offset comes up (as they are spoken)

// ---------- the site ----------
const BETA = 14 * RAD, CB = Math.cos(BETA), SB = Math.sin(BETA), TB = Math.tan(BETA);   // the slope in the picture (no number of the example depends on it)
const XB = 640, YC = 880, PXM = 22, ZH = 1.5;                    // borehole, its top, pixels per metre, half-length of the bend as drawn (m)
const surf = x => YC + (x - XB) * TB, slipY = x => surf(x) + Z_SLIP * PXM;
const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const S_HOOK = 14, S_BEND = 36, S_STEP = 12;                       // how far the ground is shown to move (px): during the question, once the casing is in, between later surveys
function slideAt(t) {
  return S_HOOK * ramp(t, -0.6, 3.8) + S_BEND * eInOut(ramp(t, T_MOVE, T_MOVE + 2.0))
    + S_STEP * (eInOut(ramp(t, T_RATE + 0.4, T_RATE + 1.4)) + eInOut(ramp(t, T_RATE + 1.9, T_RATE + 2.9)));
}
const bendAt = t => slideAt(t) - S_HOOK;                           // how far the ground has carried the upper part of the casing (px)
const HALO = 'rgba(255,253,248,0.95)', GROUT = '#C9CDD2', STEEL = '#3B4B5E';
let SKY, SOIL, ROCK, TUFTS;
function init() {
  SKY = createCanvas(W, H); const g = SKY.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 1100);
  gr.addColorStop(0, C.skyTop); gr.addColorStop(1, C.skyBot); g.fillStyle = gr; g.fillRect(0, 0, W, H);
  SOIL = gw.makeGround({ yg: 700, strata: [{ to: H, kind: 'soil' }], seed: 61, grass: false, topsoil: false });
  ROCK = gw.makeGround({ yg: 700, strata: [{ to: H, kind: 'rock' }], seed: 62, grass: false, topsoil: false });
  const rnd = mulberry32(9); TUFTS = [];
  for (let x = -110; x < W + 20; x += 20 + rnd() * 22) for (let j = -1; j <= 1; j++) TUFTS.push({ x: x + j * 5, h: 12 + rnd() * 16, lean: (rnd() - 0.5) * 14 + j * 5, c: rnd() < 0.5 ? C.grass : C.grass2 });
}
const path = (ctx, pts) => { ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); };
function house(ctx, x, y) {                                        // its uphill corner at (x, y)
  const w = 130, hw = 62, hr = 46;
  ctx.save(); ctx.lineJoin = 'round'; ctx.strokeStyle = C.ink; ctx.lineWidth = 4;
  ctx.fillStyle = '#7C6A55'; path(ctx, [[x, y], [x + w, y], [x + w, y + w * TB + 3]]); ctx.closePath(); ctx.fill();          // footing, down to the slope
  ctx.fillStyle = C.paper; ctx.beginPath(); ctx.rect(x, y - hw, w, hw); ctx.fill(); ctx.stroke();
  ctx.fillStyle = STEEL; path(ctx, [[x - 13, y - hw], [x + w / 2, y - hw - hr], [x + w + 13, y - hw]]); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillRect(x + 22, y - 42, 24, 42);
  ctx.fillStyle = '#A9CBEE'; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(x + 74, y - 45, 34, 26); ctx.fill(); ctx.stroke();
  ctx.restore();
}
function tree(ctx, x, y, k) {
  ctx.save(); ctx.fillStyle = '#6B4A2B'; ctx.fillRect(x - 6 * k, y - 56 * k, 12 * k, 60 * k);
  for (const [dx, dy, r, c] of [[-23, -80, 30, C.grass2], [23, -84, 32, C.grass2], [0, -116, 36, C.grass], [0, -74, 30, C.grass]]) { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x + dx * k, y + dy * k, r * k, 0, 6.2832); ctx.fill(); }
  ctx.restore();
}
function rpill(ctx, x, str, size, o = {}) {                        // a label lying on the slip surface
  if (o.alpha != null && o.alpha <= 0.003) return;
  ctx.save(); ctx.translate(x, slipY(x)); ctx.rotate(BETA); pill(ctx, 0, 0, str, size, o); ctx.restore();
}
// the borehole: a point of its axis at depth z (m), when the ground above the slip surface has moved by b (px)
const boreP = (z, b) => { const w = 1 - smooth((z - (Z_SLIP - ZH)) / (2 * ZH)); return [XB + b * CB * w, YC + z * PXM + b * SB * w]; };
function boreLine(ctx, b, z0, z1, wd, col) {
  if (z1 <= z0) return; const pts = []; for (let z = z0; z < z1; z += 0.25) pts.push(boreP(z, b)); pts.push(boreP(z1, b));
  ctx.strokeStyle = col; ctx.lineWidth = wd; path(ctx, pts); ctx.stroke();
}
function drawBore(ctx, t) {
  const zd = Z_BOT * eInOut(ramp(t, T_DRILL, T_DRILL + 0.8)); if (zd < 0.05) return;
  const b = bendAt(t), g = ramp(t, T_GROUT, T_GROUT + 0.6), zc = (Z_BOT + 0.6) * eInOut(ramp(t, T_CASE, T_CASE + 0.8)) - 0.9;
  ctx.save(); ctx.lineCap = 'butt'; ctx.lineJoin = 'round';
  boreLine(ctx, b, 0, zd, 30, '#2B3540');                                                                // the hole
  if (g > 0) { ctx.globalAlpha = g; boreLine(ctx, b, 0, Z_BOT, 30, '#59636E'); boreLine(ctx, b, 0.06, Z_BOT - 0.12, 24, GROUT); ctx.globalAlpha = 1; }   // grout around the casing
  if (zc > -0.85) { boreLine(ctx, b, -0.9, zc, 15, C.ink); boreLine(ctx, b, -0.75, zc - 0.15, 8, C.paper); }   // the casing, lowered in
  if (b > 1) {                                                                                           // where it stood before the ground moved
    ctx.globalAlpha = 0.6 * ramp(b, 1, 9); ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.setLineDash([9, 8]);
    ctx.beginPath(); ctx.moveTo(XB, YC + 4); ctx.lineTo(XB, YC + (Z_SLIP - ZH) * PXM); ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.restore();
}
function drawSite(ctx, t) {
  const s = slideAt(t), dx = s * CB, dy = s * SB, xl = -20, xr = W + 20, za = 1 - zoomAt(t);
  ctx.drawImage(SKY, 0, 0);
  ctx.save(); path(ctx, [[xl, slipY(xl)], [xr, slipY(xr)], [xr, H], [xl, H]]); ctx.closePath(); ctx.clip(); ctx.drawImage(ROCK, 0, 0); ctx.restore();          // stable ground
  ctx.save(); path(ctx, [[xl, surf(xl)], [xr, surf(xr)], [xr, slipY(xr)], [xl, slipY(xl)]]); ctx.closePath(); ctx.clip();                                  // the ground that moves
  ctx.drawImage(SOIL, dx - 80, dy - 60, W + 80, H);                                                      // the texture rides along (drawn 80 px wider, so the left edge stays covered)
  ctx.lineWidth = 46; ctx.strokeStyle = 'rgba(134,100,52,0.5)'; path(ctx, [[xl, surf(xl)], [xr, surf(xr)]]); ctx.stroke();
  ctx.restore();
  ctx.strokeStyle = '#54401F'; ctx.lineWidth = 6; ctx.lineCap = 'round'; path(ctx, [[xl, surf(xl)], [xr, surf(xr)]]); ctx.stroke();
  ctx.lineWidth = 3.4;                                                                                    // grass, house and trees ride on the moving ground
  for (const f of TUFTS) {
    if (f.x > 140 && f.x < 292) continue; const x = f.x + dx, y = surf(x);
    ctx.strokeStyle = f.c; ctx.beginPath(); ctx.moveTo(x, y - 1); ctx.quadraticCurveTo(x + f.lean * 0.2, y - f.h * 0.6, x + f.lean, y - f.h); ctx.stroke();
  }
  house(ctx, 150 + dx, surf(150 + dx)); tree(ctx, 400 + dx, surf(400 + dx), 1); tree(ctx, 1012 + dx, surf(1012 + dx), 0.86);
  // the slip surface
  ctx.strokeStyle = 'rgba(70,52,28,0.6)'; ctx.lineWidth = 3.5; path(ctx, [[xl, slipY(xl)], [xr, slipY(xr)]]); ctx.stroke();
  ctx.save(); ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.lineCap = 'butt'; ctx.setLineDash([16, 13]); ctx.lineDashOffset = -s; path(ctx, [[xl, slipY(xl)], [xr, slipY(xr)]]); ctx.stroke(); ctx.restore();
  // the ground above it is on the move: slow arrows, on the real clock
  if (za > 0.01) for (const [k, x0, run] of [[0, 96, 150], [1, 330, 110], [2, 770, 96]]) {
    const f = (S.amb * 0.17 + k * 0.37) % 1, x = x0 + run * f, y = surf(x) + 0.78 * Z_SLIP * PXM;
    arrow(ctx, x, y, x + 72 * CB, y + 72 * SB, { w: 9, head: 24, color: C.eff, outline: HALO, outlineW: 4, alpha: Math.sin(Math.PI * f) * za });
  }
  drawBore(ctx, t);
  siteLabels(ctx, t, za);
  topView(ctx, t);
  drawPlot(ctx, t);
}
function siteLabels(ctx, t, za) {
  if (za < 0.01) return;
  const b = bendAt(t), early = t < T_ZOOM + 1;
  if (early) {                                                    // depth of the slip surface
    const v = vis(t, -0.5, T_ZOOM - 0.2), x = 540, y0 = surf(x) + 5, y1 = slipY(x) - 4;
    if (v.a > 0.01) {
      ctx.save(); ctx.globalAlpha = v.a; ctx.lineCap = 'round';
      for (const [wd, col] of [[10, HALO], [4, C.ink]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y1); ctx.moveTo(x - 14, y0); ctx.lineTo(x + 14, y0); ctx.moveTo(x - 14, y1); ctx.lineTo(x + 14, y1); ctx.stroke(); }
      ctx.restore();
      pill(ctx, x, (y0 + y1) / 2, `${Z_SLIP} m`, 34, { font: 'TB', padX: 16, h: 58, alpha: v.a });
    }
    pill(ctx, 110, 905, 'moving ground', 30, { align: 'left', h: 50, alpha: vis(t, T_DRILL - 0.1, T_ZOOM - 0.2).a });
    pill(ctx, 110, 1312, 'stable ground', 30, { align: 'left', h: 50, alpha: vis(t, T_DRILL + 0.1, T_ZOOM - 0.2).a });
    const kv = vis(t, T_MOVE + 1.0, T_ZOOM - 0.2);
    if (kv.a > 0.01) {                                             // where it bends
      const [kx, ky] = boreP(Z_SLIP, b);
      ctx.save(); ctx.globalAlpha = kv.a; ctx.strokeStyle = C.eff; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(kx, ky, 50 + 4 * Math.sin(S.amb * 3.2), 0, 6.2832); ctx.stroke(); ctx.restore();
    }
  }
  rpill(ctx, 838, 'slip surface', 30, { h: 50, padX: 14, alpha: za * vis(t, -0.3, null).a });
  const ex = early ? vis(t, T_MOVE + 0.3, T_ZOOM - 0.2).a : vis(t, T_SITE + 0.3, null).a;
  pill(ctx, 940, 1474, early ? 'movement exaggerated' : 'bend exaggerated', 30, { align: 'right', h: 48, padX: 16, color: C.soft, alpha: ex * za });
}
// the casing seen from above: four grooves that guide the wheels of the probe
function topView(ctx, t) {
  const v = vis(t, T_CASE + 0.5, T_ZOOM - 0.2); if (v.a < 0.01) return;
  const x = 790, y = 672 + v.dy, R = 84, b = bendAt(t), hx = XB + 5 + b * CB, hy = YC - 22 + b * SB, lx = hx - x, ly = hy - y, ll = Math.hypot(lx, ly);   // (hx, hy): the head of the casing, which rides with the ground
  ctx.save(); ctx.globalAlpha = v.a;
  ctx.strokeStyle = 'rgba(19,32,44,0.45)'; ctx.lineWidth = 3; ctx.setLineDash([7, 7]); ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(x + lx / ll * (R + 16), y + ly / ll * (R + 16)); ctx.stroke(); ctx.setLineDash([]);
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7; ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(x, y, R + 14, 0, 6.2832); ctx.fill(); ctx.restore();
  ctx.fillStyle = GROUT; ctx.strokeStyle = '#59636E'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x, y, R, 0, 6.2832); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 54, 0, 6.2832); ctx.fill();
  for (let k = 0; k < 4; k++) { ctx.save(); ctx.translate(x, y); ctx.rotate(k * Math.PI / 2); ctx.beginPath(); ctx.roundRect(40, -13, 28, 26, 5); ctx.fill(); ctx.restore(); }
  ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(x, y, 45, 0, 6.2832); ctx.fill();
  for (let k = 0; k < 4; k++) { ctx.save(); ctx.translate(x, y); ctx.rotate(k * Math.PI / 2); ctx.fillRect(36, -7, 25, 14); ctx.restore(); }
  for (const [txt, dy, r, ang, tIn] of [['casing', -22, 54, 200, T_CASE + 0.5], ['grout', 34, 69, 160, T_GROUT + 0.2]]) {   // what the two rings are
    const a = vis(t, tIn, null).a, px = x + r * Math.cos(ang * RAD), py = y + r * Math.sin(ang * RAD); if (a < 0.01) continue;
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - R - 22, y + dy); ctx.lineTo(px, py); ctx.stroke();
    ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(px, py, 5, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.restore();
    drawRich(ctx, txt, x - R - 30, y + dy + 10, 30, { font: 'TS', align: 'right', alpha: a, halo: HALO, haloW: 8 });
  }
  ctx.restore();
  ['top view:', '4 grooves'].forEach((w, i) => drawRich(ctx, w, x + 18, y + R + 54 + 38 * i, 30, { font: 'TS', align: 'center', alpha: v.a, halo: HALO, haloW: 8 }));   // a little to the right, clear of the leader
}
// ---------- the profile: sideways movement against depth, on the depth scale of the borehole ----------
const PC = { x: 120, y: 858, w: 420, h: 632 }, PAX = 228, PZ0 = 262, KP = 150 / S_BEND;      // card, depth axis, zero line, px of plot per px of bend
const yz = z => YC + z * PXM;
function drawPlot(ctx, t) {
  const v = vis(t, T_SITE + 0.15, null, 0.5); if (v.a < 0.01) return;
  const b = bendAt(t);
  ctx.save(); ctx.globalAlpha = v.a; ctx.translate(0, v.dy);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10; ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(PC.x, PC.y, PC.w, PC.h, 26); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(PC.x, PC.y, PC.w, PC.h, 26); ctx.stroke();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(PAX, yz(0)); ctx.lineTo(PAX, yz(Z_BOT));
  for (const z of [0, 10, 20]) { ctx.moveTo(PAX - 10, yz(z)); ctx.lineTo(PAX, yz(z)); }
  ctx.stroke();
  for (const z of [0, 10, 20]) drawRich(ctx, `${z} m`, PAX - 18, yz(z) + 11, 30, { font: 'TS', align: 'right' });
  ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 3.5; ctx.setLineDash([10, 9]); ctx.beginPath(); ctx.moveTo(PZ0, yz(0)); ctx.lineTo(PZ0, yz(Z_BOT)); ctx.stroke(); ctx.setLineDash([]);   // first survey
  ctx.save(); ctx.translate(PZ0 + 36, 1286); ctx.rotate(-Math.PI / 2); drawRich(ctx, 'first survey', 0, 0, 30, { font: 'TS', color: C.soft }); ctx.restore();
  drawRich(ctx, 'sideways movement', 142, 1472, 30, { font: 'TS', color: C.soft });
  arrow(ctx, 452, 1462, 512, 1462, { w: 5, head: 16, color: C.soft });
  const line = (step, grow, alpha) => {                            // one survey: zero in the stable ground, a step across the slip surface
    const pts = [[PZ0, yz(Z_BOT)], [PZ0, yz(Z_SLIP + 0.75)], ...CHANGED.map((k, i) => [PZ0 + step * CUM[k + 1] / TOTAL, yz(Z_SLIP + 0.25 - 0.5 * i)]), [PZ0 + step, yz(0)]];
    ctx.save(); ctx.globalAlpha *= alpha; ctx.beginPath(); ctx.rect(PC.x, lerp(yz(Z_BOT), yz(0), grow) - 4, PC.w, 600); ctx.clip();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; path(ctx, pts); ctx.stroke(); ctx.restore();
  };
  const grow = eInOut(ramp(t, T_SITE + 0.7, T_SITE + 1.7));
  for (const sb of [S_BEND, S_BEND + S_STEP]) if (b > sb + 0.3) line(sb * KP, 1, 0.42);   // the surveys before the latest one
  if (grow > 0.004) line(b * KP, grow, 1);
  const lv = vis(t, T_SITE + 1.8, null);
  if (lv.a > 0.01) {                                               // the step of the survey in the example
    const y = 1075, x1 = PZ0 + S_BEND * KP;
    arrow(ctx, PZ0 + 34, y, PZ0 + 7, y, { w: 5, head: 15, color: C.eff, alpha: lv.a }); arrow(ctx, x1 - 34, y, x1 - 7, y, { w: 5, head: 15, color: C.eff, alpha: lv.a });
    drawRich(ctx, `<o>${f1(TOTAL)} mm</o>`, (PZ0 + x1) / 2, y - 22, 32, { font: 'TB', align: 'center', alpha: lv.a });
  }
  ctx.restore();
  const cv = vis(t, T_SITE + 2.0, null);
  if (cv.a > 0.01) {                                               // the step is at the depth of the slip surface
    const [kx, ky] = boreP(Z_SLIP, b);
    ctx.save(); ctx.globalAlpha = cv.a * v.a; ctx.lineCap = 'butt';
    for (const [wd, col, dash] of [[8, HALO, []], [3.5, C.ink, [10, 8]]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.setLineDash(dash); ctx.beginPath(); ctx.moveTo(PZ0 + b * KP + 16, yz(Z_SLIP)); ctx.lineTo(kx - 26, yz(Z_SLIP)); ctx.stroke(); }
    ctx.setLineDash([]); ctx.strokeStyle = C.eff; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(kx, ky, 50 + 4 * Math.sin(S.amb * 3.2), 0, 6.2832); ctx.stroke(); ctx.restore();
  }
}

// ---------- zoom: the casing where it crosses the slip surface ----------
const EXAG = 20;                                                   // the tilts are drawn this many times larger than they are
const CARD = [150, 630, 780, 870], SX0 = 180, SX1 = 570, SY0 = 770, SY1 = 1474, PX0 = 360, PY0 = 1456, HI = 126, PSC = 1.25;   // card, the strip of ground, lowest reading point, one interval (px)
const NODE = TILT.reduce((a, th) => { const [x, y] = a[a.length - 1], q = th * EXAG * RAD; return [...a, [x + HI * Math.sin(q), y - HI * Math.cos(q)]]; }, [[PX0, PY0]]);
const ROWY = TILT.map((_, k) => (NODE[k][1] + NODE[k + 1][1]) / 2), TOPX = NODE[NI][0], XT = 644, XS = 818, YTOT = 726;   // rows of the table, its two columns, the line of the total
function axisAt(s) {                                               // the axis of the casing, s px above the lowest reading point
  if (s <= 0) return [PX0, PY0 - s];
  if (s >= NI * HI) return [TOPX, NODE[NI][1] - (s - NI * HI)];
  const k = Math.floor(s / HI), f = s / HI - k; return [lerp(NODE[k][0], NODE[k + 1][0], f), lerp(NODE[k][1], NODE[k + 1][1], f)];
}
const zoomAt = t => eOut(ramp(t, T_ZOOM - 0.25, T_ZOOM + 0.45)) * (1 - eIn(ramp(t, T_SITE - 0.55, T_SITE + 0.05)));
// the probe is lowered to the bottom, then pulled up and read at every interval
const T_STOP = T_ZOOM + 1.15, STEP = 0.62, DWELL = 0.38;
function probeAt(t) {                                              // its lower wheels, in intervals above the lowest reading point
  if (t < T_ZOOM + 0.4 || t > T_STOP + 4 * STEP + DWELL + 0.75) return null;
  if (t < T_STOP) return lerp(5.7, 0, eInOut(ramp(t, T_ZOOM + 0.4, T_STOP - 0.05)));
  const k = Math.min(NI - 1, Math.floor((t - T_STOP) / STEP)), u = t - T_STOP - k * STEP;
  if (k === NI - 1) return k + 2.4 * eIn(ramp(u, DWELL, DWELL + 0.75));
  return k + eInOut(ramp(u, DWELL, STEP));
}
function readingAt(t) {                                            // the last interval read (its value stays on the readout until the next stop)
  if (t < T_STOP) return null;
  const k = Math.min(NI - 1, Math.floor((t - T_STOP) / STEP));
  return { k, a: ramp(t - T_STOP - k * STEP, 0, 0.1) };
}
function drawProbe(ctx, ax, ay, bx, by, sc) {                      // from its lower wheels (a) to its upper wheels (b)
  const len = Math.hypot(bx - ax, by - ay);
  ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax));
  ctx.fillStyle = STEEL; ctx.beginPath(); ctx.roundRect(-15 * sc, -9 * sc, len + 30 * sc, 18 * sc, 9 * sc); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.28)'; ctx.fillRect(-6 * sc, -5 * sc, len + 12 * sc, 4 * sc);
  for (const x of [0, len]) {                                      // a sprung arm with a wheel on each wall
    ctx.strokeStyle = C.ink; ctx.lineWidth = 6 * sc; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - 7 * sc, -15 * sc); ctx.lineTo(x + 7 * sc, 15 * sc); ctx.stroke();
    for (const sg of [-1, 1]) { ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x + sg * 7 * sc, sg * 15 * sc, 8 * sc, 0, 6.2832); ctx.fill(); ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(x + sg * 7 * sc, sg * 15 * sc, 3 * sc, 0, 6.2832); ctx.fill(); }
  }
  ctx.restore();
}
function drawZoom(ctx, t) {
  const p = zoomAt(t); if (p < 0.002) return;
  ctx.fillStyle = `rgba(246,242,233,${0.6 * p})`; ctx.fillRect(0, 600, W, H - 600);
  const [cx, cy, cw, ch] = CARD;
  ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 14; ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(cx, cy, cw, ch, 44); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(cx, cy, cw, ch, 44); ctx.stroke();
  drawRich(ctx, `zoom · tilts drawn ${EXAG}× larger`, 196, 678, 30, { font: 'TS', color: C.soft });
  // the strip of ground: stable below the slip surface, moving above it
  const ym = (NODE[1][1] + NODE[NI - 1][1]) / 2, xm = (NODE[1][0] + NODE[NI - 1][0]) / 2, sl = x => ym + (x - xm) * TB;
  const casing = () => { ctx.beginPath(); ctx.moveTo(PX0, SY1 + 30); NODE.forEach(q => ctx.lineTo(q[0], q[1])); ctx.lineTo(TOPX, SY0 - 30); };
  ctx.save(); ctx.beginPath(); ctx.roundRect(SX0, SY0, SX1 - SX0, SY1 - SY0, 18); ctx.clip();
  ctx.drawImage(ROCK, 0, 0);
  ctx.save(); path(ctx, [[SX0, sl(SX0)], [SX1, sl(SX1)], [SX1, SY0], [SX0, SY0]]); ctx.closePath(); ctx.clip(); ctx.drawImage(SOIL, 0, 0); ctx.restore();
  ctx.strokeStyle = 'rgba(70,52,28,0.6)'; ctx.lineWidth = 3.5; path(ctx, [[SX0, sl(SX0)], [SX1, sl(SX1)]]); ctx.stroke();
  ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.setLineDash([16, 13]); path(ctx, [[SX0, sl(SX0)], [SX1, sl(SX1)]]); ctx.stroke(); ctx.setLineDash([]);
  ctx.lineJoin = 'round'; ctx.lineCap = 'butt';
  for (const [wd, col] of [[132, '#59636E'], [124, GROUT], [70, C.ink], [56, C.paper]]) { ctx.strokeStyle = col; ctx.lineWidth = wd; casing(); ctx.stroke(); }
  NODE.forEach((q, k) => {                                         // the reading points, 0.5 m apart
    const a = ((k > 0 ? TILT[k - 1] : 0) + (k < NI ? TILT[k] : 0)) / 2 * EXAG * RAD, ux = Math.cos(a), uy = Math.sin(a);
    ctx.strokeStyle = 'rgba(19,32,44,0.4)'; ctx.lineWidth = 3; ctx.setLineDash([6, 5]); ctx.beginPath(); ctx.moveTo(q[0] - 28 * ux, q[1] - 28 * uy); ctx.lineTo(q[0] + 28 * ux, q[1] + 28 * uy); ctx.stroke(); ctx.setLineDash([]);
  });
  const fs = vis(t, T_EX + 0.2, null).a;                           // the axis at the first survey: vertical
  if (fs > 0.01) { ctx.save(); ctx.globalAlpha *= 0.7 * fs; ctx.strokeStyle = C.ink; ctx.lineWidth = 3.5; ctx.setLineDash([10, 9]); ctx.beginPath(); ctx.moveTo(PX0, SY1); ctx.lineTo(PX0, SY0); ctx.stroke(); ctx.restore(); }
  const sg = sumAt(t);                                             // the axis now, added up from the bottom
  if (sg > 0.001) {
    ctx.save(); ctx.beginPath(); ctx.rect(SX0, lerp(SY1, SY0, sg), SX1 - SX0, 800); ctx.clip();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.lineJoin = 'round'; casing(); ctx.stroke(); ctx.restore();
  }
  const pp = probeAt(t);
  if (pp != null) {
    const a = axisAt(pp * HI), b = axisAt((pp + 1) * HI);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineJoin = 'round'; path(ctx, [b, ...NODE.filter(q => q[1] < b[1] - 1), [TOPX, SY0 - 30]]); ctx.stroke();   // its cable
    drawProbe(ctx, a[0], a[1], b[0], b[1], PSC);
  }
  ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(SX0, SY0, SX1 - SX0, SY1 - SY0, 18); ctx.stroke();
  // what is what in the strip
  pill(ctx, 256, 812, 'moving', 30, { h: 48, padX: 14 });
  const bob = 4 * Math.sin(S.amb * 3.2);
  arrow(ctx, 206 + bob, 868, 314 + bob, 868, { w: 10, head: 26, color: C.eff, outline: HALO, outlineW: 4 });
  pill(ctx, 496, 1318, 'stable', 30, { h: 48, padX: 14 });
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(240, NODE[1][1] + 5); ctx.lineTo(240, NODE[0][1] - 5); ctx.moveTo(227, NODE[1][1] + 5); ctx.lineTo(253, NODE[1][1] + 5); ctx.moveTo(227, NODE[0][1] - 5); ctx.lineTo(253, NODE[0][1] - 5); ctx.stroke();
  pill(ctx, 240, ROWY[0], `${L_M} m`, 30, { font: 'TB', h: 48, padX: 10 });
  // the reading of the interval where the probe has stopped
  const dv = vis(t, T_ZOOM + 0.5, T_TRI - 0.05);
  if (dv.a > 0.01) {                                               // the readout at the surface, on the cable of the probe
    const rd = pp != null ? readingAt(t) : null, [bx, by, bw, bh] = [606, 792, 300, 100];
    ctx.save(); ctx.globalAlpha *= dv.a;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineJoin = 'round'; path(ctx, [[TOPX, SY0], [TOPX, 742], [bx + bw / 2, 742], [bx + bw / 2, by]]); ctx.stroke();
    ctx.fillStyle = C.paper; ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 22); ctx.fill(); ctx.lineWidth = 5; ctx.stroke();
    drawRich(ctx, 'tilt', bx + 30, by + 65, 40, { font: 'TS', color: C.soft });
    if (rd && rd.a > 0.01) drawRich(ctx, `<b>${f1(TILT[rd.k])}°</b>`, bx + bw - 30, by + 69, 56, { font: 'TB', align: 'right', alpha: rd.a });
    ctx.restore();
  }
  drawBigProbe(ctx, t);
  drawTable(ctx, t);
  ctx.restore();
}
// the probe on its own, enlarged: upright while it is introduced, then tilted to show what one reading means
const BP = { x: 652, y: 1362, len: 400 };
function drawBigProbe(ctx, t) {
  const v = vis(t, T_ZOOM + 0.9, T_EX - 0.05); if (v.a < 0.01) return;
  const q = TILT[2] * EXAG * RAD * eInOut(ramp(t, T_TRI + 0.6, T_TRI + 2.4)), bx = BP.x + BP.len * Math.sin(q), by = BP.y - BP.len * Math.cos(q);
  ctx.save(); ctx.globalAlpha *= v.a;
  const pl = ramp(t, T_TRI + 0.05, T_TRI + 0.4);
  if (pl > 0.01) {                                                 // the vertical through its lower wheels
    ctx.save(); ctx.globalAlpha *= pl; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.setLineDash([11, 10]); ctx.beginPath(); ctx.moveTo(BP.x, BP.y); ctx.lineTo(BP.x, BP.y - BP.len + 14); ctx.stroke(); ctx.setLineDash([]);
    ctx.translate(BP.x - 16, BP.y - 96); ctx.rotate(-Math.PI / 2); drawRich(ctx, 'vertical', 0, 0, 30, { font: 'TS', color: C.soft }); ctx.restore();
  }
  drawProbe(ctx, BP.x, BP.y, bx, by, 1.5);
  pill(ctx, 716, 1292, `<m>L</m> = ${L_M} m`, 34, { font: 'TB', align: 'left', h: 58, padX: 16 });
  [['wheels run', 978], ['in the grooves', 1016], ['tilt sensor', 1128], ['inside', 1166]].forEach(([w, y]) => drawRich(ctx, w, 704, y, 30, { font: 'TS', color: C.soft, alpha: 1 - ramp(t, T_TRI - 0.3, T_TRI) }));
  if (q > 0.02) {                                                  // its tilt, and the offset between its two ends
    const ta = ramp(q, 0.02, 0.12), la = vis(t, T_TRI + 3.85, null).a, yd = by - 44;
    ctx.save(); ctx.globalAlpha *= ta;
    ctx.strokeStyle = C.blueText; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(BP.x, BP.y, 250, -Math.PI / 2, -Math.PI / 2 + q); ctx.stroke();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(bx, by - 26); ctx.lineTo(bx, yd - 16); ctx.moveTo(BP.x, yd - 16); ctx.lineTo(BP.x, yd + 16); ctx.stroke();
    ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(BP.x, yd); ctx.lineTo(bx, yd); ctx.stroke();
    ctx.restore();
    const th = vis(t, T_TRI + 1.7, null).a;
    if (th > 0.01) drawRich(ctx, '<b><m>θ</m></b>', BP.x + 292 * Math.sin(q * 0.5), BP.y - 292 * Math.cos(q * 0.5) + 14, 54, { align: 'center', alpha: th });
    if (la > 0.01) drawRich(ctx, '<o><m>L</m> sin <m>θ</m></o>', (BP.x + bx) / 2, yd - 30, 50, { font: 'TB', align: 'center', alpha: la });
  }
  ctx.restore();
}
// how far up the casing the offsets have been added (0..1 of the strip), and the total so far
const sumAt = t => ramp(t, T_SUM + 0.3, T_SUM + 2.9);
function drawTable(ctx, t) {
  if (t < T_EX) return;
  const sg = sumAt(t), ys = lerp(SY1, SY0, sg), out = T_SITE + 0.2;
  // the total: a line that climbs from the stable bottom through the offsets
  if (sg > 0.001) {
    const y0 = ROWY[1] + 62, yc = Math.max(YTOT + 38, Math.min(y0, ys));
    if (yc < y0 - 2) { ctx.save(); ctx.strokeStyle = C.eff; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(XS, y0); ctx.lineTo(XS, yc); ctx.stroke(); ctx.restore(); }
  }
  for (let k = 0; k < NI; k++) {
    const moved = TILT[k] > 0, v = vis(t, moved ? T_READ[k] : T_EX + 0.3 + 0.1 * k, out);
    if (v.a < 0.01) continue;
    if (moved) {
      const [qx] = axisAt((k + 0.5) * HI);
      ctx.save(); ctx.globalAlpha *= v.a; ctx.strokeStyle = C.blueText; ctx.lineWidth = 4; ctx.setLineDash([3, 9]); ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(qx + 42, ROWY[k]); ctx.lineTo(XT - 64, ROWY[k]); ctx.stroke(); ctx.restore();
    }
    pill(ctx, XT, ROWY[k] + v.dy * 0.4, moved ? `<b>${f1(TILT[k])}°</b>` : `<g>${f1(TILT[k])}°</g>`, 38, { font: 'TB', h: 64, padX: 20, alpha: v.a });
    const w = vis(t, T_SHIFT[k], out);
    if (moved && w.a > 0.01) pill(ctx, XS, ROWY[k] + w.dy * 0.4, `<o>+${f1(SHIFT[k])} mm</o>`, 36, { font: 'TB', h: 64, padX: 20, alpha: w.a });
  }
  const done = CHANGED.filter(k => ys <= ROWY[k]).length, tv = ramp(sg, 0.12, 0.2);
  if (tv > 0.01) pill(ctx, 800, YTOT, `<w>${f1(CUM[CHANGED[0] + done])} mm</w>`, 46, { font: 'TB', bg: C.eff, h: 76, padX: 28, alpha: tv });
  const dv = vis(t, T_SUM + 2.9, null);
  if (dv.a > 0.01) {                                               // the same total in the picture: from the first axis to the axis now
    arrow(ctx, PX0 + 34, YTOT, PX0 + 6, YTOT, { w: 6, head: 17, color: C.eff, alpha: dv.a }); arrow(ctx, TOPX - 34, YTOT, TOPX - 6, YTOT, { w: 6, head: 17, color: C.eff, alpha: dv.a });
    ctx.save(); ctx.globalAlpha *= dv.a; ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(PX0, YTOT - 20); ctx.lineTo(PX0, SY0 - 4); ctx.moveTo(TOPX, YTOT - 20); ctx.lineTo(TOPX, SY0 - 4); ctx.stroke();
    ctx.setLineDash([3, 10]); ctx.beginPath(); ctx.moveTo(TOPX + 16, YTOT); ctx.lineTo(668, YTOT); ctx.stroke(); ctx.restore();
  }
  const f = vis(t, T_EX + 0.4, null);
  if (f.a > 0.01) drawRich(ctx, 'first survey', PX0 - 14, YTOT + 28, 30, { font: 'TS', color: C.soft, align: 'right', alpha: f.a });
}

// ---------- scenes ----------
function note(ctx, t, tIn, tOut, text, y, size) {
  const v = vis(t, tIn, tOut); if (v.a > 0.005) drawRich(ctx, text, 80, y + v.dy * 0.5, size, { font: 'TB', alpha: v.a });
}
function sceneText(ctx, t) {
  const o = { y: 338, size: 66, lh: 84 };
  headline(ctx, t, ['How do we see', 'a landslide moving', `<o>${Z_SLIP} m underground</o>?`], -0.8, 3.95, { size: 80, y: 330, lh: 98 });
  headline(ctx, t, ['A grooved casing is grouted', 'into a borehole.'], 4.3, 8.0, o);
  const g = vis(t, 7.0, 8.0);
  if (g.a > 0.005) { arrow(ctx, 104, 482 + g.dy, 104, 536 + g.dy, { w: 9, head: 24, alpha: g.a }); drawRich(ctx, 'down into stable ground', 146, 524 + g.dy, 50, { font: 'TB', alpha: g.a }); }
  headline(ctx, t, ['When the slope moves,', 'the casing <o>bends with it</o>.'], 8.05, T_ZOOM - 0.05, { ...o, size: 68 });
  headline(ctx, t, ['An inclinometer probe', 'measures the tilt of the', `casing every <b>${L_M} m</b>.`], T_ZOOM, T_TRI - 0.05, o);
  headline(ctx, t, [`A tilted ${L_M} m interval`, 'shifts the casing <o>sideways</o>:'], T_TRI, T_EX - 0.05, o);
  note(ctx, t, T_TRI + 3.85, T_EX - 0.05, '<o>length × sine of the tilt</o>', 524, 50);
  headline(ctx, t, ['Three readings changed:', CHANGED.map(k => `<b>${f1(TILT[k])}°</b>`).join(', ').replace(/, ([^,]*)$/, ' and $1') + '.'], T_EX, T_CALC - 0.05, o);
  note(ctx, t, T_EX + 0.5, T_CALC - 0.05, '<g>since the first survey, when the casing was vertical</g>', 506, 32);
  headline(ctx, t, [`That is <o>${f1(SHIFT[1])}</o>, <o>${f1(SHIFT[2])}</o> and`, `<o>${f1(SHIFT[3])} mm</o> sideways.`], T_CALC, T_SUM - 0.05, o);
  [1, 2].forEach((k, i) => note(ctx, t, T_SHIFT[k] - 0.1, T_SUM - 0.05, `<g>${L_MM} mm × sin ${f1(TILT[k])}° =</g> <o>${f1(SHIFT[k])} mm</o>`, 506 + 50 * i, 36));
  headline(ctx, t, ['Add them up from the', 'stable bottom:'], T_SUM, T_SITE - 0.05, o);
  const tv = vis(t, T_SUM + 1.95, T_SITE - 0.05);
  if (tv.a > 0.005) drawRich(ctx, `<o>${f1(TOTAL)} mm</o>.`, 80 + layoutRich(ctx, 'stable bottom: ', o.size, 'HD').width, o.y + o.lh + tv.dy, o.size, { font: 'HD', alpha: tv.a });
  note(ctx, t, T_SUM + 2.0, T_SITE - 0.05, `${CHANGED.map(k => f1(SHIFT[k])).join(' + ')} = <o>${f1(TOTAL)} mm</o>`, 520, 46);
  headline(ctx, t, ['The kink marks', 'the <o>slip surface</o>.'], T_SITE, T_RATE - 0.05, { ...o, size: 72, lh: 90 });
  headline(ctx, t, ['Repeat the survey to see', '<o>how fast it moves</o>.'], T_RATE, null, o);
}

function draw(ctx, t) {
  drawSite(ctx, t);
  drawZoom(ctx, t);
  gw.chip(ctx, t, 'INCLINOMETER');
  sceneText(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, T_ZOOM - 0.3, T_EX, T_SUM, T_SITE - 0.6, T_END], init, draw,
  info: () => ({
    inputs: { probe_length_mm: L_MM, tilt_deg_lowest_first: TILT, first_survey: 'casing vertical', slip_surface_depth_m: Z_SLIP, borehole_depth_m: Z_BOT },
    shift_mm: SHIFT.map(v => +v.toFixed(4)), shown_shift: SHIFT.map(f1),
    running_total_mm: CUM.map(v => +v.toFixed(4)), shown_running_total: CUM.map(f1),
    total_mm: +TOTAL.toFixed(4), shown_total: f1(TOTAL),
    sum_of_the_shown_parts: +CHANGED.reduce((a, k) => a + +f1(SHIFT[k]), 0).toFixed(1),
    small_angle_check_mm: +(L_MM * TILT.reduce((a, v) => a + v, 0) * RAD).toFixed(4),
    drawn: { tilts_times: EXAG, zoom_px_per_interval: HI, zoom_total_px: +(TOPX - PX0).toFixed(1), site_px_per_m: PXM, site_bend_px: [S_BEND, S_BEND + S_STEP, S_BEND + 2 * S_STEP], plot_px_per_mm: +(S_BEND * KP / TOTAL).toFixed(3) } }) });
