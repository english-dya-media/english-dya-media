'use strict';
// Short 03 - Liquefaction: loose saturated sand is shaken, the pore pressure rises by the effective stress
// that was there before the earthquake, the grains lose contact and the strength is gone.
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eSine, eBack, mulberry32, mix, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
// Point A is 5 m deep (100 px = 1 m) in saturated sand; the water table is at the ground surface.
const YG = 900, PXM = 100, DEPTH = 5, XA = 220, YA = YG + DEPTH * PXM;
const GAMMA_SAT = 19, GAMMA_W = 9.81;
const SIG = GAMMA_SAT * DEPTH, U0 = GAMMA_W * DEPTH, EFF0 = SIG - U0;      // kPa, before the earthquake
// ru = excess pore pressure / effective stress before the earthquake: 0 at rest, 1 = liquefied
function stresses(ru) {
  const du = clamp(ru) * EFF0, u = U0 + du, sigR = Math.round(SIG), uR = Math.round(u);
  return { sig: SIG, u0: U0, du, u, eff: SIG - u, ru: du / EFF0, sigR, uR, effR: sigR - uR, duR: uR - Math.round(U0) };
}

// ---------- story ----------
// 0-3.8 hook | 3.8-21.2 the grain model in a panel | 21.2-36.6 worked example | 36.6-45 consequence
const TW = 27.4, TG = 29.2;                           // example: when the water part and the grain part are named
const ruEx = t => ramp(t, 31.6, 35.2);                // example: shaking builds the excess pore pressure
function state(t) {                                   // what the site is doing
  if (t < 21.2) {                                     // teaser in the hook; reset behind the model panel
    const k = 1 - ramp(t, 4.5, 5.1);
    return { shake: ramp(t, 0.5, 1.0) * k, ru: eSine(ramp(t, 0.8, 2.6)) * k, sink: eInOut(ramp(t, 1.5, 3.7)) * k };
  }
  return { shake: ramp(t, 31.3, 31.9) * (1 - 0.6 * ramp(t, 41.0, 43.6)), ru: ruEx(t), sink: 0.1 * eInOut(ramp(t, 34.6, 36.2)) + 0.9 * eInOut(ramp(t, 40.0, 43.4)) };
}
// the grain model: shaking, pressure ratio, grains afloat
const shakeM = t => ramp(t, 8.3, 8.8);
const prM = t => (t < 15.6 ? 0.78 * eSine(ramp(t, 11.7, 15.3)) : lerp(0.78, 1, eSine(ramp(t, 15.9, 17.0))));
const lqM = t => eInOut(ramp(t, 17.0, 18.2));

const shakeX = k => k * (6.5 * Math.sin(S.amb * 24) + 2.5 * Math.sin(S.amb * 39 + 1));
const ripple = (x, k) => k * (3.2 * Math.sin(x / 68 + S.amb * 2.1) + 1.8 * Math.sin(x / 29 - S.amb * 1.5));

// ---------- grain packing for the magnified view ----------
// Grains are dropped one by one into the lowest stable pocket (touching two supports, no overlaps), then a
// surcharge is pushed down through the supports with simple statics to get the force chains (as in Short 01).
const WIN = { x0: 200, x1: 880, y0: 816, y1: 1250 };
const WCX = (WIN.x0 + WIN.x1) / 2, WCY = (WIN.y0 + WIN.y1) / 2, WA = (WIN.x1 - WIN.x0) / 2, WB = (WIN.y1 - WIN.y0) / 2;
function makePacking() {
  const rnd = mulberry32(2027), L = WA + 70, FY = WB + 56, rm = 41, grains = [], EPS = 1e-4;
  const overlaps = (x, y, r, skipA, skipB) => {
    for (let k = 0; k < grains.length; k++) { if (k === skipA || k === skipB) continue; const g = grains[k]; if (Math.hypot(g.x - x, g.y - y) < r + g.r - EPS) return true; }
    return false;
  };
  const FLOOR = { wall: true, nx: 0, ny: -1 }, LEFT = { wall: true, nx: 1, ny: 0 }, RIGHT = { wall: true, nx: -1, ny: 0 };
  for (let guard = 0; guard < 500; guard++) {
    const r = rm * (0.66 + 0.62 * rnd()), cand = [];
    const add = (x, y, s1, s2, a, b) => { if (x < -L + r - EPS || x > L - r + EPS || y > FY - r + EPS) return; if (!overlaps(x, y, r, a, b)) cand.push({ x, y, sup: [s1, s2] }); };
    add(-L + r, FY - r, FLOOR, LEFT, -1, -1); add(L - r, FY - r, FLOOR, RIGHT, -1, -1);
    for (let j = 0; j < grains.length; j++) {
      const g = grains[j], rr = r + g.r;
      let dy = (FY - r) - g.y, q = rr * rr - dy * dy;                   // floor + grain
      if (q >= 0) { const sx = Math.sqrt(q); add(g.x - sx, FY - r, FLOOR, { j }, j, -1); add(g.x + sx, FY - r, FLOOR, { j }, j, -1); }
      for (const [wx, wl] of [[-L + r, LEFT], [L - r, RIGHT]]) {        // wall + grain
        const dx = wx - g.x; q = rr * rr - dx * dx; if (q >= 0) add(wx, g.y - Math.sqrt(q), wl, { j }, j, -1);
      }
      for (let i = 0; i < j; i++) {                                     // grain + grain pocket
        const h = grains[i], Ri = r + h.r, Rj = rr, dx = g.x - h.x, dyy = g.y - h.y, d = Math.hypot(dx, dyy);
        if (d > Ri + Rj || d < Math.abs(Ri - Rj) || d < 1e-6) continue;
        const a = (Ri * Ri - Rj * Rj + d * d) / (2 * d), hh = Ri * Ri - a * a; if (hh < 0) continue;
        const bx = h.x + a * dx / d, by = h.y + a * dyy / d, s = Math.sqrt(hh);
        for (const sg of [1, -1]) {
          const x = bx + sg * s * (-dyy / d), y = by + sg * s * (dx / d);
          if (y >= by) continue;                                         // must sit above the pair
          if ((x - h.x) * (x - g.x) > 0) continue;                       // and between them
          add(x, y, { j: i }, { j }, i, j);
        }
      }
    }
    if (!cand.length) break;
    cand.sort((p, q) => q.y - p.y);
    const c = cand[0];
    if (c.y < -WB - 200) break;                                          // window is covered, with layers to spare
    grains.push({ x: c.x, y: c.y, r, c: Math.floor(rnd() * C.grain.length), sup: c.sup, ph: rnd() * 6.2832 });
  }
  const n = grains.length, contacts = [], carries = new Array(n).fill(false);
  for (const g of grains) for (const s of g.sup) if (!s.wall) carries[s.j] = true;
  const F = grains.map((g, k) => ({ x: 0, y: 0.02 * (g.r / rm) ** 2 + (carries[k] ? 0 : g.r / rm) }));
  for (let k = n - 1; k >= 0; k--) {
    const g = grains[k], nrm = g.sup.map(s => { if (s.wall) return { x: s.nx, y: s.ny }; const h = grains[s.j], d = Math.hypot(g.x - h.x, g.y - h.y); return { x: (g.x - h.x) / d, y: (g.y - h.y) / d }; });
    const [n1, n2] = nrm, det = n1.x * n2.y - n2.x * n1.y, Rx = -F[k].x, Ry = -F[k].y;
    let a, b;
    if (Math.abs(det) < 1e-6) { a = b = Math.hypot(Rx, Ry) / 2; }
    else { a = (Rx * n2.y - n2.x * Ry) / det; b = (n1.x * Ry - Rx * n1.y) / det; }
    if (a < 0) { a = 0; b = Math.max(0, Rx * n2.x + Ry * n2.y); }
    if (b < 0) { b = 0; a = Math.max(0, Rx * n1.x + Ry * n1.y); }
    [a, b].forEach((f, m) => { const s = g.sup[m]; if (s.wall) return; F[s.j].x -= f * nrm[m].x; F[s.j].y -= f * nrm[m].y; contacts.push({ i: k, j: s.j, f }); });
  }
  const inWin = contacts.filter(c => { const a = grains[c.i], b = grains[c.j]; return Math.abs((a.x + b.x) / 2) < WA + 30 && Math.abs((a.y + b.y) / 2) < WB + 30; });
  const fs_ = inWin.map(c => c.f).sort((p, q) => p - q), fref = fs_[Math.floor(fs_.length * 0.9)] || 1;
  for (const c of inWin) c.s = Math.pow(clamp(c.f / fref, 0, 1.2), 0.7);
  // largest pores -> where the pore-pressure arrows go
  const cand = [];
  for (let y = -WB + 44; y <= WB - 44; y += 5) for (let x = -WA + 44; x <= WA - 44; x += 5) {
    if (x < -WA + 290 && y < -WB + 120) continue;                        // the "shaking" tag sits in this corner
    let c = 1e9; for (const g of grains) { const d = Math.hypot(g.x - x, g.y - y) - g.r; if (d < c) c = d; }
    if (c > 6) cand.push({ x, y, c });
  }
  cand.sort((p, q) => q.c - p.c);
  const pores = [];
  for (const p of cand) { if (pores.length >= 12) break; if (pores.every(q => Math.hypot(q.x - p.x, q.y - p.y) > 112)) pores.push(p); }
  for (const p of pores) {
    p.dirs = grains.map((g, k) => ({ k, g, d: Math.hypot(g.x - p.x, g.y - p.y) - g.r })).sort((a, b) => a.d - b.d).slice(0, 3)
      .map(o => { const dx = o.g.x - p.x, dy = o.g.y - p.y, d = Math.hypot(dx, dy); return { ux: dx / d, uy: dy / d, gap: o.d }; });
  }
  let minGap = 1e9; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) minGap = Math.min(minGap, Math.hypot(grains[i].x - grains[j].x, grains[i].y - grains[j].y) - grains[i].r - grains[j].r);
  const shown = []; grains.forEach((g, k) => { if (Math.abs(g.x) - g.r < WA + 40 && Math.abs(g.y) - g.r < WB + 40) shown.push(k); });
  return { all: grains, shown, contacts: inWin, pores, minGap };
}
function renderGrain(a, rnd) {
  const s = Math.ceil(a.r) + 3, cv = createCanvas(s * 2, s * 2), g = cv.getContext('2d'), r = a.r;
  g.translate(s, s);
  g.fillStyle = C.grain[a.c]; g.beginPath(); g.arc(0, 0, r - 0.6, 0, 6.2832); g.fill();
  g.save(); g.beginPath(); g.arc(0, 0, r - 0.6, 0, 6.2832); g.clip();
  g.fillStyle = 'rgba(120,84,36,0.16)'; g.beginPath(); g.arc(r * 0.22, r * 0.26, r * 0.98, 0, 6.2832); g.arc(-r * 0.1, -r * 0.12, r * 0.95, 0, 6.2832, true); g.fill('evenodd');
  g.fillStyle = 'rgba(255,248,228,0.34)'; g.beginPath(); g.ellipse(-r * 0.34, -r * 0.36, r * 0.26, r * 0.16, -0.7, 0, 6.2832); g.fill();
  for (let k = 0; k < 5; k++) { const an = rnd() * 6.28, rr = rnd() * r * 0.8; g.fillStyle = 'rgba(130,96,48,0.28)'; g.beginPath(); g.arc(Math.cos(an) * rr, Math.sin(an) * rr, 1.6 + rnd() * 1.6, 0, 6.2832); g.fill(); }
  g.restore();
  g.strokeStyle = C.grainEdge; g.lineWidth = 2.6; g.beginPath(); g.arc(0, 0, r - 1.3, 0, 6.2832); g.stroke();
  return cv;
}

let BG, PACK, SPR;
function init() {
  BG = gw.makeGround({ yg: YG, strata: [{ to: H, kind: 'sand' }], seed: 31 });
  PACK = makePacking(); const rnd = mulberry32(5); SPR = PACK.all.map(g => renderGrain(g, rnd));
}

// ---------- the site: ground, water, building ----------
const BLD = { x: 742, w: 236, h: 190, sink: 80, tilt: 0.165 };
function drawGround(ctx, t, o) {
  ctx.drawImage(BG, 0, 0);
  const liq = ramp(o.ru, 0.8, 1), sx = shakeX(o.shake);
  if (o.shake > 0.003 || liq > 0.003) {                 // the ground moves with the shaking; liquefied sand wobbles
    for (let y = YG - 40; y < H; y += 16) {
      const dx = sx + liq * 8 * ramp(y, YG + 30, YG + 240) * Math.sin(y / 74 - S.amb * 2.2);
      ctx.drawImage(BG, 0, y, W, 16, dx - 18, y, W + 36, 16);
    }
  }
  // pore water: the water table is at the ground surface
  const yW = YG + 8, k = 0.3 + 0.7 * o.shake;
  ctx.beginPath(); ctx.moveTo(0, yW + ripple(0, k));
  for (let x = 12; x <= W + 12; x += 12) ctx.lineTo(x, yW + ripple(x, k));
  ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.closePath();
  ctx.fillStyle = `rgba(24,104,214,${lerp(0.36, 0.56, o.ru).toFixed(3)})`; ctx.fill();
  ctx.beginPath(); ctx.moveTo(0, yW + ripple(0, k));
  for (let x = 12; x <= W + 12; x += 12) ctx.lineTo(x, yW + ripple(x, k));
  ctx.strokeStyle = C.water; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.stroke();
  // water table symbol
  const wx = 330, wy = yW + ripple(wx, k);
  ctx.fillStyle = C.water; ctx.strokeStyle = C.paper; ctx.lineWidth = 3; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(wx - 22, wy - 46); ctx.lineTo(wx + 22, wy - 46); ctx.lineTo(wx, wy - 10); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(255,253,248,0.9)'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(wx - 15, wy + 15); ctx.lineTo(wx + 15, wy + 15); ctx.moveTo(wx - 8, wy + 27); ctx.lineTo(wx + 8, wy + 27); ctx.stroke();
}
function drawBuilding(ctx, o) {
  const s = o.sink, w = BLD.w, h = BLD.h;
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, YG - 2); ctx.clip();
  ctx.translate(BLD.x + shakeX(o.shake), YG + s * BLD.sink); ctx.rotate(s * BLD.tilt + o.shake * (1 - s) * 0.012 * Math.sin(S.amb * 24 + 0.8));
  ctx.fillStyle = '#F1ECE2'; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.rect(-w / 2, -h, w, h + 60); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(-w / 2 - 12, -h - 14, w + 24, 20, 4); ctx.fill();          // roof slab
  ctx.strokeStyle = 'rgba(19,32,44,0.28)'; ctx.lineWidth = 3;
  for (const y of [-h * 2 / 3, -h / 3]) { ctx.beginPath(); ctx.moveTo(-w / 2 + 4, y); ctx.lineTo(w / 2 - 4, y); ctx.stroke(); }
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
  for (let i = 0; i < 3; i++) for (const x of [-74, 0, 74]) {
    const y = -h + 16 + i * (h / 3);
    if (i === 2 && x === 0) { ctx.fillStyle = '#3B4B5E'; ctx.beginPath(); ctx.rect(-21, y - 4, 42, h / 3 - 12); ctx.fill(); ctx.stroke(); continue; }   // door
    ctx.fillStyle = '#A9C1D6'; ctx.beginPath(); ctx.rect(x - 21, y, 42, 32); ctx.fill(); ctx.stroke();
  }
  ctx.restore();
}
// a tag with two arrows that move with the shaking
function shakeTag(ctx, x, y, a, k) {
  if (a < 0.01) return;
  const d = shakeX(k) * 2.2;
  for (const sg of [-1, 1]) arrow(ctx, x + d + sg * 24, y + 62, x + d + sg * 150, y + 62, { w: 9, head: 26, color: C.ink, outline: 'rgba(255,253,248,0.95)', outlineW: 5, alpha: a });
  pill(ctx, x, y, '<w>earthquake shaking</w>', 32, { font: 'TB', bg: C.ink, h: 56, alpha: a });
}
// point A, the inputs and the hand calculation on the section
function drawSite(ctx, t) {
  const hk = vis(t, 0.3, 3.95);
  if (hk.a > 0.01) pill(ctx, 180, YG + 70, 'loose, saturated sand', 32, { align: 'left', h: 54, alpha: hk.a });
  shakeTag(ctx, 560, 1150, vis(t, 0.7, 3.95).a, state(t).shake);
  if (t < 21) return;
  const am = eOut(ramp(t, 21.5, 22.1));
  if (am > 0.01) {
    ctx.save(); ctx.globalAlpha = am;
    ctx.strokeStyle = 'rgba(19,32,44,0.5)'; ctx.lineWidth = 3; ctx.setLineDash([11, 11]);
    ctx.beginPath(); ctx.moveTo(128, YA); ctx.lineTo(640, YA); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(128, YG + 6); ctx.lineTo(128, YA); ctx.moveTo(114, YG + 6); ctx.lineTo(142, YG + 6); ctx.moveTo(114, YA); ctx.lineTo(142, YA); ctx.stroke();
    pill(ctx, 128, (YG + YA) / 2, '5 m', 34, { font: 'TB', padX: 16, h: 58 });
    const pa = ramp(t, 21.6, 21.8) * (1 - 0.4 * ramp(t, 24.8, 25.4)) * (1 - ramp(t, 30.7, 31.1)), pulse = S.amb % 1.1 / 1.1;   // real clock: a hold must not freeze it
    if (pa > 0.01) { ctx.strokeStyle = `rgba(221,78,14,${(0.8 * pa * (1 - pulse)).toFixed(3)})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(XA, YA, 26 + pulse * 46, 0, 6.2832); ctx.stroke(); }
    ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(XA, YA, 26, 0, 6.2832); ctx.fill(); ctx.stroke();
    drawRich(ctx, 'A', XA, YA + 11, 30, { font: 'TB', align: 'center' });
    ctx.restore();
  }
  pill(ctx, 362, YG - 38, '<b>water table</b>', 32, { align: 'left', h: 52, alpha: vis(t, 22.5, 31.1).a });
  pill(ctx, 180, YG + 70, 'loose sand, <m>γ</m><s>sat</s> = 19 kN/m³', 32, { align: 'left', h: 54, alpha: vis(t, 23.0, null).a });
  const calc = [['<m>σ</m> = 19 × 5 = 95 kPa', 25.9], ['<b><m>u</m> = 9.81 × 5 = 49 kPa</b>', TW + 0.15], ['<o><m>σ′</m> = 95 − 49 = 46 kPa</o>', TG + 0.15]];
  calc.forEach(([s, tIn], i) => { const v = vis(t, tIn, 31.2 + i * 0.06); pill(ctx, 300, 1075 + i * 84 + v.dy * 0.5, s, 36, { align: 'left', h: 62, alpha: v.a }); });
  shakeTag(ctx, 560, 1110, vis(t, 31.4, null).a, state(t).shake);
  // strength of the liquefied sand
  const sv = vis(t, 37.0, null);
  if (sv.a > 0.01) {
    ctx.save(); ctx.globalAlpha = sv.a; ctx.translate(0, sv.dy);
    ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
    ctx.fillStyle = C.paper; ctx.beginPath(); ctx.roundRect(300, 1232, 560, 138, 30); ctx.fill(); ctx.restore();
    drawRich(ctx, 'shear strength of the sand, <m>c′</m> = 0', 330, 1280, 30, { font: 'TS', color: C.soft });
    drawRich(ctx, '<m>τ</m><s>f</s> = <o><m>σ′</m></o> tan <m>φ′</m> = <o>0</o>', 330, 1340, 50, { font: 'TB' });
    ctx.restore();
  }
}

// ---------- the grain model ----------
function drawModel(ctx, t) {
  const p = eOut(ramp(t, 3.8, 4.5)) * (1 - eIn(ramp(t, 20.6, 21.2))); if (p < 0.002) return;
  ctx.fillStyle = `rgba(246,242,233,${0.6 * p})`; ctx.fillRect(0, YG - 90, W, H - YG + 90);
  const pr = prM(t), lq = lqM(t), sh = shakeM(t);
  ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(150, 690, 780, 810, 44); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(150, 690, 780, 810, 44); ctx.stroke();
  // the load from above
  const bob = (3 + 3 * sh) * Math.sin(S.amb * (3 + 6 * sh));
  for (const x of [300, 420, 540, 660, 780]) arrow(ctx, x, 774 + bob, x, 808 + bob, { w: 8, head: 20 });
  pill(ctx, WCX, 738, '<w>weight of the ground above</w>', 30, { font: 'TB', bg: C.ink, h: 54, shadow: false });
  // the magnified sand
  const jx = sh * (4.5 * Math.sin(S.amb * 24) + 1.5 * Math.sin(S.amb * 39 + 1)) * (1 - 0.4 * lq);
  const pos = PACK.all.map(g => {
    const own = sh * (1 - 0.7 * lq), dil = 1 + 0.06 * lq;
    return [g.x * dil + jx + own * 1.5 * Math.sin(S.amb * 31 + g.ph) + lq * 2 * Math.sin(S.amb * 1.9 + g.ph * 3),
      g.y * dil + own * 1.2 * Math.sin(S.amb * 27 + g.ph * 2) + lq * 2 * Math.cos(S.amb * 1.5 + g.ph * 5)];
  });
  ctx.save(); ctx.beginPath(); ctx.roundRect(WIN.x0, WIN.y0, WA * 2, WB * 2, 22); ctx.clip();
  ctx.fillStyle = mix('#C2DFF8', '#3F86DE', pr); ctx.fillRect(WIN.x0, WIN.y0, WA * 2, WB * 2);
  ctx.translate(WCX, WCY);
  for (const k of PACK.shown) ctx.drawImage(SPR[k], pos[k][0] - SPR[k].width / 2, pos[k][1] - SPR[k].height / 2);
  // contact forces: they thin out as the water takes over
  const front = lerp(-WB - 60, WB + 80, ramp(t, 5.0, 6.1)), kEff = (1 - pr) * (1 - 0.12 * sh * (0.5 + 0.5 * Math.sin(S.amb * 24 + 2)));
  ctx.lineCap = 'round'; ctx.strokeStyle = C.eff;
  if (kEff > 0.004) for (const c of PACK.contacts) {
    const a = pos[c.i], b = pos[c.j], al = clamp((front - (a[1] + b[1]) / 2) / 70); if (al <= 0 || c.s < 0.04) continue;
    ctx.globalAlpha = p * al * 0.93 * clamp(kEff * 5);
    ctx.lineWidth = (2.5 + 15 * c.s) * Math.max(kEff, 0.12);
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
  }
  ctx.globalAlpha = p;
  // pore pressure pushing on the grains
  const pa = ramp(pr, 0.02, 0.22);
  if (pa > 0.01) PACK.pores.forEach((po, i) => {
    const grow = lerp(0.5, 1.12, pr) * (0.86 + 0.14 * Math.sin(S.amb * 5 + i * 1.7));
    for (const dr of po.dirs) {
      const L1 = (dr.gap + 19) * grow + 6;
      arrow(ctx, po.x + jx + dr.ux * 2, po.y + dr.uy * 2, po.x + jx + dr.ux * L1, po.y + dr.uy * L1, { w: 5.5, head: 15, color: C.waterDeep, outline: 'rgba(255,253,248,0.95)', outlineW: 4, alpha: pa });
    }
    ctx.fillStyle = C.waterDeep; ctx.globalAlpha = p * pa; ctx.beginPath(); ctx.arc(po.x + jx, po.y, 5, 0, 6.2832); ctx.fill(); ctx.globalAlpha = p;
  });
  ctx.restore();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(WIN.x0, WIN.y0, WA * 2, WB * 2, 22); ctx.stroke();
  const st = vis(t, 8.3, null);
  if (st.a > 0.01) pill(ctx, WIN.x0 + 18 + 1.6 * jx, WIN.y0 + 46, '<w>← shaking →</w>', 30, { font: 'TB', bg: C.ink, align: 'left', h: 54, alpha: st.a });
  // who carries the load: grains or water
  const bx = WIN.x0, by = 1312, bw = WA * 2, bh = 72, wW = bw * (U0 + pr * EFF0) / SIG, gW = bw - wW;
  drawRich(ctx, 'who carries that weight?', bx, by - 17, 30, { font: 'TB', color: C.soft });
  ctx.save(); ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 14); ctx.clip();
  ctx.fillStyle = C.water; ctx.fillRect(bx, by, bw, bh); ctx.fillStyle = C.eff; ctx.fillRect(bx, by, gW, bh);
  if (gW > 3) { ctx.fillStyle = C.paper; ctx.fillRect(bx + gW - 2, by, 4, bh); }
  ctx.restore();
  if (gW > 130) drawRich(ctx, '<w>grains</w>', bx + gW / 2, by + bh / 2 + 12, 34, { font: 'TB', align: 'center', alpha: ramp(gW, 130, 190) });
  drawRich(ctx, '<w>water</w>', bx + gW + wW / 2, by + bh / 2 + 12, 34, { font: 'TB', align: 'center' });
  // legend
  ctx.strokeStyle = C.eff; ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(206, 1442); ctx.lineTo(250, 1442); ctx.stroke();
  drawRich(ctx, '<o>= contact force</o>', 268, 1453, 30, { font: 'TB' });
  ctx.fillStyle = mix('#C2DFF8', '#3F86DE', pr); ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(588, 1427, 30, 30, 7); ctx.fill(); ctx.stroke();
  drawRich(ctx, '<b>= pore water</b>', 632, 1453, 30, { font: 'TB' });
  ctx.restore();
}

// ---------- the bar: who carries the 95 kPa ----------
function drawBar(ctx, t) {
  const v = vis(t, 25.3, null, 0.5); if (v.a < 0.005) return;
  const s = stresses(ruEx(t)), K = 8.4, x0 = 90, y0 = 516 + v.dy * 0.5, h = 84, grow = eOut(ramp(t, 25.4, 26.0));
  const tot = SIG * K * grow, eW = s.eff * K * grow, uW = tot - eW, aW = vis(t, TW, null).a, aG = vis(t, TG, null).a;
  ctx.save(); ctx.globalAlpha = v.a;
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7;
  ctx.fillStyle = '#3B4B5E'; ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 16); ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 16); ctx.clip();
  ctx.globalAlpha = v.a * aW; ctx.fillStyle = C.water; ctx.fillRect(x0 + eW, y0, uW + 2, h);
  ctx.globalAlpha = v.a * aG; ctx.fillStyle = C.eff; ctx.fillRect(x0, y0, eW, h);
  ctx.globalAlpha = v.a * Math.max(aW, aG); if (eW > 3) { ctx.fillStyle = C.paper; ctx.fillRect(x0 + eW - 2, y0, 4, h); }
  ctx.restore();
  if (eW > 150) drawRich(ctx, '<w>grains</w>', x0 + eW / 2, y0 + h / 2 + 13, 36, { font: 'TB', align: 'center', alpha: aG * ramp(eW, 150, 210) });
  drawRich(ctx, '<w>water</w>', x0 + eW + uW / 2, y0 + h / 2 + 13, 36, { font: 'TB', align: 'center', alpha: aW });
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x0, y0 - 22); ctx.lineTo(x0 + tot, y0 - 22); ctx.moveTo(x0, y0 - 34); ctx.lineTo(x0, y0 - 10); ctx.moveTo(x0 + tot, y0 - 34); ctx.lineTo(x0 + tot, y0 - 10); ctx.stroke();
  drawRich(ctx, `total stress  <m>σ</m> = ${s.sigR} kPa`, x0 + Math.max(tot, 520) / 2, y0 - 42, 36, { font: 'TB', align: 'center' });
  // readouts
  const zero = eBack(ramp(t, 35.25, 35.75));
  drawRich(ctx, `<o><m>σ′</m> = ${s.effR} kPa</o>`, x0, y0 + h + 62, 52 * (1 + 0.14 * Math.sin(Math.PI * clamp(zero))), { font: 'TB', alpha: aG });
  const ur = drawRich(ctx, `<b><m>u</m> = ${s.uR} kPa</b>`, x0 + SIG * K, y0 + h + 62, 52, { font: 'TB', align: 'right', alpha: aW });
  const bd = eBack(ramp(t, 31.8, 32.3));
  if (bd > 0.01) { ctx.save(); ctx.translate(ur.x0 - 104, y0 + h + 44); ctx.scale(bd, bd); pill(ctx, 0, 0, `<w>+${s.duR} kPa</w>`, 32, { font: 'TB', bg: C.water, shadow: false, h: 58 }); ctx.restore(); }
  ctx.restore();
}

// ---------- scenes ----------
function tagLine(ctx, t, tIn, tOut, col, text) {
  const v = vis(t, tIn, tOut); if (v.a < 0.005) return;
  if (col === 'o') { ctx.save(); ctx.globalAlpha = v.a; ctx.strokeStyle = C.eff; ctx.lineWidth = 15; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(90, 506 + v.dy); ctx.lineTo(142, 506 + v.dy); ctx.stroke(); ctx.restore(); }
  else arrow(ctx, 88, 506 + v.dy, 146, 506 + v.dy, { w: 9, head: 24, color: C.waterDeep, alpha: v.a });
  drawRich(ctx, `<${col}>${text}</${col}>`, 170, 524 + v.dy, 50, { font: 'TB', alpha: v.a });
}
function sceneHook(ctx, t) {
  headline(ctx, t, ['Why can <o>solid ground</o>', 'turn to <b>liquid</b>', 'in an earthquake?'], -0.8, 3.95, { size: 84, y: 352 });
}
function sceneModel(ctx, t) {
  drawModel(ctx, t);
  headline(ctx, t, ['Loose wet sand carries', 'load at <o>grain contacts</o>.'], 4.3, 8.0, { y: 338 });
  headline(ctx, t, ['Shaking makes the grains', 'try to <o>pack tighter</o>.'], 8.05, 11.25, { y: 338 });
  headline(ctx, t, ['But the water cannot', 'escape in seconds.'], 11.3, 15.55, { y: 338 });
  tagLine(ctx, t, 13.4, 15.55, 'b', '= pore pressure rises');
  headline(ctx, t, ['<b>Water carries it all.</b>', '<o>Grains lose contact.</o>'], 15.6, 19.25, { y: 338 });
  headline(ctx, t, ["That's", '<b>liquefaction.</b>'], 19.3, 21.1, { y: 352, size: 100 });
}
function sceneExample(ctx, t) {
  headline(ctx, t, ['Point A is 5 m down.', 'Water table at the surface.'], 21.3, 25.15, { y: 330, size: 68, lh: 82 });
  headline(ctx, t, ['Total stress: 95 kPa.', '<b>Water 49</b>, <o>grains 46</o>.'], 25.2, 30.95, { y: 330, size: 68, lh: 82 });
  headline(ctx, t, ['Shaking adds <b>46 kPa</b>', 'of pore pressure.'], 31.0, 34.0, { y: 330, size: 68, lh: 82 });
  headline(ctx, t, ['<o>Effective stress</o>', '<o>falls to zero.</o>'], 34.05, 36.55, { y: 330, size: 68, lh: 82 });
  headline(ctx, t, ['No effective stress,', '<o>no strength.</o>'], 36.6, 39.55, { y: 330, size: 68, lh: 82 });
  headline(ctx, t, ['Sand flows like a liquid.', '<o>Buildings sink and tilt.</o>'], 39.6, null, { y: 330, size: 68, lh: 82 });
  drawBar(ctx, t);
}

function draw(ctx, t) {
  const o = state(t);
  drawGround(ctx, t, o); drawBuilding(ctx, o); drawSite(ctx, t);
  gw.chip(ctx, t, 'LIQUEFACTION');
  sceneHook(ctx, t); sceneModel(ctx, t); sceneExample(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, 11.3, 21.2, 31.0, 36.6, 45.0], init, draw,
  info: () => ({ inputs: { depth_m: DEPTH, gamma_sat: GAMMA_SAT, gamma_w: GAMMA_W, water_table: 'at the surface' },
    before: stresses(0), liquefied: stresses(1), water_share_before: +(U0 / SIG).toFixed(3),
    grains: PACK.shown.length, contacts: PACK.contacts.length, pores: PACK.pores.length, minGap: PACK.minGap }) });
