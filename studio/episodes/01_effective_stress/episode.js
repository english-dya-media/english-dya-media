'use strict';
// Short 01 - Effective stress. The reference episode: read this before writing a new one.
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eSine, eBack, mulberry32, mix, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- geometry ----------
const YG = 900, PXM = 100, XA = 220, YA = YG + 5 * PXM;
const LENS = { x: 575, y: 1105, r: 355 };

// ---------- the worked example ----------
// Point A is 5 m deep. Water table depth dw (m below ground), 0 <= dw <= 5.
const GAMMA = 18, GAMMA_SAT = 20, GAMMA_W = 9.81, TANPHI = Math.tan(30 * Math.PI / 180);
function stresses(dw) {
  const d = clamp(dw, 0, 5);
  const sig = GAMMA * d + GAMMA_SAT * (5 - d);
  const u = GAMMA_W * (5 - d);
  const sigR = Math.round(sig), uR = Math.round(u);
  return { sig, u, eff: sig - u, sigR, uR, effR: sigR - uR };
}
function dwAt(t) {
  if (t < 3.4) return lerp(9, 5, eInOut(ramp(t, 0, 3.4)));
  if (t < 15.6) return 5;
  if (t < 22.0) return lerp(5, 0, eSine(ramp(t, 15.6, 22.0)));
  return 0;
}

// ---------- grain packing for the magnified view ----------
// Grains are dropped one by one into the lowest stable pocket (touching two supports, no overlaps),
// then a surcharge is pushed down through the supports with simple statics to get the force chains.
function makePacking() {
  const rnd = mulberry32(2026), R = LENS.r, L = R + 70, rm = 48, grains = [], EPS = 1e-4;
  const overlaps = (x, y, r, skipA, skipB) => {
    for (let k = 0; k < grains.length; k++) { if (k === skipA || k === skipB) continue; const g = grains[k]; if (Math.hypot(g.x - x, g.y - y) < r + g.r - EPS) return true; }
    return false;
  };
  const FLOOR = { wall: true, nx: 0, ny: -1 }, LEFT = { wall: true, nx: 1, ny: 0 }, RIGHT = { wall: true, nx: -1, ny: 0 };
  for (let guard = 0; guard < 400; guard++) {
    const r = rm * (0.66 + 0.62 * rnd()), cand = [];
    const add = (x, y, s1, s2, a, b) => { if (x < -L + r - EPS || x > L - r + EPS || y > L - r + EPS) return; if (!overlaps(x, y, r, a, b)) cand.push({ x, y, sup: [s1, s2] }); };
    add(-L + r, L - r, FLOOR, LEFT, -1, -1); add(L - r, L - r, FLOOR, RIGHT, -1, -1);
    for (let j = 0; j < grains.length; j++) {
      const g = grains[j], rr = r + g.r;
      let dy = (L - r) - g.y, q = rr * rr - dy * dy;                    // floor + grain
      if (q >= 0) { const sx = Math.sqrt(q); add(g.x - sx, L - r, FLOOR, { j }, j, -1); add(g.x + sx, L - r, FLOOR, { j }, j, -1); }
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
    if (c.y < -R - 210) break;                                           // lens is covered, with layers to spare
    grains.push({ x: c.x, y: c.y, r, c: Math.floor(rnd() * C.grain.length), sup: c.sup });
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
  const inLens = contacts.filter(c => { const a = grains[c.i], b = grains[c.j]; return Math.hypot((a.x + b.x) / 2, (a.y + b.y) / 2) < R + 30; });
  const fs_ = inLens.map(c => c.f).sort((p, q) => p - q), fref = fs_[Math.floor(fs_.length * 0.9)] || 1;
  for (const c of inLens) c.s = Math.pow(clamp(c.f / fref, 0, 1.2), 0.7);
  // largest pores -> where the pore-pressure arrows go
  const cand = [];
  for (let y = -R + 50; y <= R - 50; y += 5) for (let x = -R + 50; x <= R - 50; x += 5) {
    if (Math.hypot(x, y) > R - 60) continue;
    let c = 1e9; for (const g of grains) { const d = Math.hypot(g.x - x, g.y - y) - g.r; if (d < c) c = d; }
    if (c > 7) cand.push({ x, y, c });
  }
  cand.sort((p, q) => q.c - p.c);
  const pores = [];
  for (const p of cand) { if (pores.length >= 14) break; if (pores.every(q => Math.hypot(q.x - p.x, q.y - p.y) > 118)) pores.push(p); }
  for (const p of pores) {
    p.dirs = grains.map(g => ({ g, d: Math.hypot(g.x - p.x, g.y - p.y) - g.r })).sort((a, b) => a.d - b.d).slice(0, 3)
      .map(o => { const dx = o.g.x - p.x, dy = o.g.y - p.y, d = Math.hypot(dx, dy); return { ux: dx / d, uy: dy / d, gap: o.d }; });
  }
  let minGap = 1e9; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) minGap = Math.min(minGap, Math.hypot(grains[i].x - grains[j].x, grains[i].y - grains[j].y) - grains[i].r - grains[j].r);
  return { grains: grains.filter(g => Math.hypot(g.x, g.y) - g.r < R + 8), all: grains, contacts: inLens, pores, minGap, top: Math.min(...grains.map(g => g.y - g.r)) };
}
function renderGrains(pack) {
  const S = LENS.r + 12, cv = createCanvas(S * 2, S * 2), g = cv.getContext('2d'), rnd = mulberry32(5);
  g.translate(S, S);
  for (const a of pack.grains) {
    g.fillStyle = C.grain[a.c]; g.beginPath(); g.arc(a.x, a.y, a.r - 0.6, 0, 6.2832); g.fill();
    g.save(); g.beginPath(); g.arc(a.x, a.y, a.r - 0.6, 0, 6.2832); g.clip();
    g.fillStyle = 'rgba(120,84,36,0.16)'; g.beginPath(); g.arc(a.x + a.r * 0.22, a.y + a.r * 0.26, a.r * 0.98, 0, 6.2832); g.arc(a.x - a.r * 0.1, a.y - a.r * 0.12, a.r * 0.95, 0, 6.2832, true); g.fill('evenodd');
    g.fillStyle = 'rgba(255,248,228,0.34)'; g.beginPath(); g.ellipse(a.x - a.r * 0.34, a.y - a.r * 0.36, a.r * 0.26, a.r * 0.16, -0.7, 0, 6.2832); g.fill();
    for (let k = 0; k < 5; k++) { const an = rnd() * 6.28, rr = rnd() * a.r * 0.8; g.fillStyle = 'rgba(130,96,48,0.28)'; g.beginPath(); g.arc(a.x + Math.cos(an) * rr, a.y + Math.sin(an) * rr, 1.6 + rnd() * 1.6, 0, 6.2832); g.fill(); }
    g.restore();
    g.strokeStyle = C.grainEdge; g.lineWidth = 2.6; g.beginPath(); g.arc(a.x, a.y, a.r - 1.3, 0, 6.2832); g.stroke();
  }
  return cv;
}

let BG, PACK, GRAINS;
function init() { BG = gw.makeGround({ yg: YG }); PACK = makePacking(); GRAINS = renderGrains(PACK); }

// ---------- ground section (dynamic parts) ----------
const ripple = (x, _t, k) => k * (3.2 * Math.sin(x / 68 + S.amb * 2.1) + 1.8 * Math.sin(x / 29 - S.amb * 1.5));
function drawSection(ctx, t) {
  const dw = dwAt(t), yW = YG + dw * PXM, k = clamp(dw / 0.4, 0.25, 1);
  ctx.beginPath(); ctx.moveTo(0, yW + ripple(0, t, k));
  for (let x = 12; x <= W + 12; x += 12) ctx.lineTo(x, yW + ripple(x, t, k));
  ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.closePath();
  ctx.fillStyle = 'rgba(24,104,214,0.45)'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(0, yW + ripple(0, t, k));
  for (let x = 12; x <= W + 12; x += 12) ctx.lineTo(x, yW + ripple(x, t, k));
  ctx.strokeStyle = C.water; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.stroke();
  // water table symbol
  const sx = 890, sy = yW + ripple(sx, t, k);
  ctx.fillStyle = C.water; ctx.strokeStyle = C.paper; ctx.lineWidth = 3; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(sx - 22, sy - 44); ctx.lineTo(sx + 22, sy - 44); ctx.lineTo(sx, sy - 8); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(255,253,248,0.9)'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(sx - 15, sy + 15); ctx.lineTo(sx + 15, sy + 15); ctx.moveTo(sx - 8, sy + 27); ctx.lineTo(sx + 8, sy + 27); ctx.stroke();
  // "water table" tag during the hook
  const wt = vis(t, 0.45, 3.95);
  if (wt.a > 0.01) pill(ctx, 668, yW - 62, '<b>water table ↑</b>', 38, { alpha: wt.a });

  // point A, depth dimension, level line
  const am = eOut(ramp(t, 1.9, 2.5));
  if (am > 0.01) {
    ctx.save(); ctx.globalAlpha = am;
    ctx.strokeStyle = 'rgba(19,32,44,0.5)'; ctx.lineWidth = 3; ctx.setLineDash([11, 11]);
    ctx.beginPath(); ctx.moveTo(128, YA); ctx.lineTo(640, YA); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(128, YG + 6); ctx.lineTo(128, YA); ctx.moveTo(114, YG + 6); ctx.lineTo(142, YG + 6); ctx.moveTo(114, YA); ctx.lineTo(142, YA); ctx.stroke();
    pill(ctx, 128, (YG + YA) / 2, '5 m', 34, { font: 'TB', padX: 16, h: 58 });
    const pulse = t > 14.5 && t < 16.3 ? (t - 14.5) % 0.9 / 0.9 : -1;
    if (pulse >= 0) { ctx.strokeStyle = `rgba(221,78,14,${0.8 * (1 - pulse)})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(XA, YA, 26 + pulse * 46, 0, 6.2832); ctx.stroke(); }
    ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(XA, YA, 26, 0, 6.2832); ctx.fill(); ctx.stroke();
    drawRich(ctx, 'A', XA, YA + 11, 30, { font: 'TB', align: 'center' });
    ctx.restore();
  }
  // unit weights + height of water above A (macro scene)
  const lab = vis(t, 14.7, 27.3);
  if (lab.a > 0.01) {
    const up = lab.a * clamp((yW - 1052) / 70);
    if (up > 0.01) pill(ctx, 740, 1000, '<m>γ</m> = 18 kN/m³', 36, { alpha: up });
    pill(ctx, 740, 1468, '<m>γ</m><s>sat</s> = 20 kN/m³', 36, { alpha: lab.a });
    const hw = 5 - dw, ha = lab.a * ramp(hw, 0.15, 0.55);
    if (ha > 0.01) {
      ctx.save(); ctx.globalAlpha = ha; ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const yT = yW + 6;
      ctx.beginPath(); ctx.moveTo(372, yT); ctx.lineTo(372, YA); ctx.moveTo(358, yT); ctx.lineTo(386, yT); ctx.moveTo(358, YA); ctx.lineTo(386, YA); ctx.stroke();
      ctx.restore();
      pill(ctx, 398, (yW + YA) / 2, `<b><m>h</m><s>w</s> = ${hw.toFixed(1)} m</b>`, 36, { alpha: ha, align: 'left' });
    }
  }
}

// ---------- magnified grain view ----------
function drawLens(ctx, t) {
  const p = eBack(ramp(t, 3.6, 4.5)) * (1 - eIn(ramp(t, 13.65, 14.2)));
  if (p < 0.002) return;
  const cx = lerp(XA, LENS.x, p), cy = lerp(YA, LENS.y, p), r = Math.max(1, lerp(26, LENS.r, p)), s = r / LENS.r, R = LENS.r;
  // dim the section behind
  ctx.fillStyle = `rgba(246,242,233,${0.5 * clamp(p)})`; ctx.fillRect(0, YG - 40, W, H - YG + 40);
  // call-out from A
  const d = Math.hypot(cx - XA, cy - YA);
  if (d > r + 4) {
    const th = Math.atan2(cy - YA, cx - XA), al = Math.acos(r / d);
    ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 3.5; ctx.beginPath();
    for (const sg of [1, -1]) { ctx.moveTo(XA, YA); ctx.lineTo(cx + r * Math.cos(th + Math.PI + sg * al), cy + r * Math.sin(th + Math.PI + sg * al)); }
    ctx.stroke();
    ctx.fillStyle = C.paper; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(XA, YA, 26, 0, 6.2832); ctx.fill(); ctx.stroke();
    drawRich(ctx, 'A', XA, YA + 11, 30, { font: 'TB', align: 'center' });
  }
  ctx.save();
  ctx.shadowColor = 'rgba(15,25,40,0.35)'; ctx.shadowBlur = 46; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.fill();
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.clip();
  ctx.translate(cx, cy); ctx.scale(s, s);
  // pore water
  const fill = eInOut(ramp(t, 7.7, 9.1)), pu = eInOut(ramp(t, 9.12, 10.5));
  if (fill > 0) {
    const yl = lerp(R + 14, -R - 14, fill);
    ctx.beginPath(); ctx.moveTo(-R - 10, yl);
    for (let x = -R - 10; x <= R + 10; x += 14) ctx.lineTo(x, yl + 6 * Math.sin(x / 38 + S.amb * 3.2));
    ctx.lineTo(R + 10, R + 20); ctx.lineTo(-R - 10, R + 20); ctx.closePath();
    ctx.fillStyle = mix('#B5D8F7', '#4F98E6', pu); ctx.fill();
  }
  ctx.drawImage(GRAINS, -R - 12, -R - 12);
  // force chains through the contacts
  const front = lerp(-R - 60, R + 80, ramp(t, 4.7, 5.8)), kEff = lerp(1, 51 / 90, pu);
  ctx.lineCap = 'round'; ctx.strokeStyle = C.eff;
  for (const c of PACK.contacts) {
    const a = PACK.all[c.i], b = PACK.all[c.j], ym = (a.y + b.y) / 2;
    const al = clamp((front - ym) / 70); if (al <= 0) continue;
    if (c.s < 0.04) continue;
    ctx.globalAlpha = al * 0.93;
    ctx.lineWidth = (2.5 + 16 * c.s) * kEff;
    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
  }
  ctx.globalAlpha = 1;
  // pore pressure arrows
  const pa = eOut(ramp(t, 9.12, 9.7));
  if (pa > 0.01) {
    PACK.pores.forEach((po, i) => {
      const beat = 0.86 + 0.14 * Math.sin(S.amb * 5 + i * 1.7), grow = lerp(0.55, 1, pu) * beat;
      for (const dr of po.dirs) {
        const L0 = 2, L1 = (dr.gap + 19) * grow + 6;
        arrow(ctx, po.x + dr.ux * L0, po.y + dr.uy * L0, po.x + dr.ux * L1, po.y + dr.uy * L1, { w: 5.5, head: 15, color: C.waterDeep, outline: 'rgba(255,253,248,0.95)', outlineW: 4, alpha: pa });
      }
      ctx.fillStyle = C.waterDeep; ctx.globalAlpha = pa; ctx.beginPath(); ctx.arc(po.x, po.y, 5, 0, 6.2832); ctx.fill(); ctx.globalAlpha = 1;
    });
  }
  ctx.restore();
  // rim
  ctx.strokeStyle = C.paper; ctx.lineWidth = 12 * Math.max(s, 0.4); ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.stroke();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(cx, cy, r + 6 * Math.max(s, 0.4), 0, 6.2832); ctx.stroke();
  // total stress arriving from above
  const la = vis(t, 4.6, 13.7);
  if (la.a > 0.01) {
    const bob = 4 * Math.sin(S.amb * 3);
    for (const dx of [-165, -55, 55, 165]) {
      const yArc = LENS.y - Math.sqrt(R * R - dx * dx);
      arrow(ctx, LENS.x + dx, yArc - 84 + bob, LENS.x + dx, yArc - 16 + bob, { w: 9, head: 24, alpha: la.a });
    }
    pill(ctx, LENS.x, LENS.y - R - 128 + la.dy * 0.4, 'total stress <m>σ</m>', 36, { alpha: la.a, bg: C.ink, color: '#FFFFFF' });
  }
}


function equation(ctx, t, x, y, size, tIn, tOut, align) {
  const v = vis(t, tIn, tOut, 0.5); if (v.a < 0.005) return;
  const r = drawRich(ctx, '<o><m>σ′</m></o><p>  =  </p><m>σ</m><p>  −  </p><b><m>u</m></b>', x, y + v.dy, size, { font: 'TB', alpha: v.a, align });
  const caps = [['effective', C.eff, 0], ['total', C.ink, 2], ['pore pressure', C.blueText, 4]];
  caps.forEach(([txt, col, si], i) => {
    const cv = vis(t, tIn + 0.35 + i * 0.12, tOut);
    const sg = r.segs[si];
    if (cv.a > 0.005) drawRich(ctx, txt, r.x0 + sg.x + sg.w / 2, y + size * 0.42 + cv.dy * 0.5, size * 0.21, { font: 'TS', color: col, alpha: cv.a, align: 'center' });
  });
}

function sceneHook(ctx, t) {
  headline(ctx, t, ['Why does soil', 'get <o>weaker</o> when the', '<b>water table</b> rises?'], -0.8, 3.95, { size: 84, y: 352 });
}
function sceneMicro(ctx, t) {
  drawLens(ctx, t);
  headline(ctx, t, ['Grains pass the load', 'through their contacts.'], 4.35, 7.6, { y: 338 });
  let v = vis(t, 5.85, 7.6);
  if (v.a > 0.005) {
    ctx.save(); ctx.globalAlpha = v.a; ctx.strokeStyle = C.eff; ctx.lineWidth = 15; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(90, 506 + v.dy); ctx.lineTo(142, 506 + v.dy); ctx.stroke(); ctx.restore();
    drawRich(ctx, '<o>= effective stress <m>σ′</m></o>', 170, 524 + v.dy, 52, { font: 'TB', alpha: v.a });
  }
  headline(ctx, t, ['Water in the pores', 'pushes back.'], 7.65, 10.9, { y: 338 });
  v = vis(t, 9.12, 10.9);
  if (v.a > 0.005) {
    arrow(ctx, 88, 506 + v.dy, 146, 506 + v.dy, { w: 9, head: 24, color: C.waterDeep, alpha: v.a });
    drawRich(ctx, '<b>= pore pressure <m>u</m></b>', 170, 524 + v.dy, 52, { font: 'TB', alpha: v.a });
  }
  v = vis(t, 10.95, 13.8);
  if (v.a > 0.005) drawRich(ctx, "TERZAGHI'S PRINCIPLE", 82, 310 + v.dy, 28, { font: 'TB', color: C.soft, alpha: v.a, spacing: '4px' });
  equation(ctx, t, 80, 462, 150, 11.05, 13.8, 'left');
}
function sceneMacro(ctx, t) {
  headline(ctx, t, ['Now let the water table', 'rise above point A.'], 14.35, 22.3, { y: 340 });
  headline(ctx, t, ['Total stress went up.', '<o>Effective stress fell 43%.</o>'], 22.35, 27.3, { y: 340 });
  const v = vis(t, 14.45, 27.35, 0.5); if (v.a < 0.005) return;
  const s = stresses(dwAt(t)), K = 8.4, x0 = 90, y0 = 578 + v.dy * 0.5, h = 112, grow = eOut(ramp(t, 14.5, 15.35));
  const eW = s.eff * K * grow, uW = s.u * K * grow, tot = eW + uW;
  ctx.save(); ctx.globalAlpha = v.a;
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7;
  ctx.fillStyle = C.eff; ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 18); ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 18); ctx.clip();
  ctx.fillStyle = C.water; ctx.fillRect(x0 + eW, y0, uW + 2, h);
  if (uW > 3) { ctx.fillStyle = C.paper; ctx.fillRect(x0 + eW - 2, y0, 4, h); }
  ctx.restore();
  if (eW > 120) drawRich(ctx, '<w><m>σ′</m></w>', x0 + eW / 2, y0 + h / 2 + 22, 64, { align: 'center', alpha: ramp(eW, 120, 200) });
  if (uW > 70) drawRich(ctx, '<w><m>u</m></w>', x0 + eW + uW / 2, y0 + h / 2 + 20, 64, { align: 'center', alpha: ramp(uW, 70, 140) });
  // total stress bracket
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x0, y0 - 24); ctx.lineTo(x0 + tot, y0 - 24); ctx.moveTo(x0, y0 - 36); ctx.lineTo(x0, y0 - 12); ctx.moveTo(x0 + tot, y0 - 36); ctx.lineTo(x0 + tot, y0 - 12); ctx.stroke();
  drawRich(ctx, `total stress  <m>σ</m> = ${s.sigR} kPa`, x0 + Math.max(tot, 520) / 2, y0 - 46, 38, { font: 'TB', align: 'center' });
  // readouts
  drawRich(ctx, 'effective stress', x0, y0 + h + 50, 30, { font: 'TS', color: C.eff });
  const ev = drawRich(ctx, `<o><m>σ′</m> = ${s.effR} kPa</o>`, x0, y0 + h + 112, 56, { font: 'TB' });
  const xr = x0 + Math.max(tot, 90 * K);
  drawRich(ctx, 'pore pressure', xr, y0 + h + 50, 30, { font: 'TS', color: C.blueText, align: 'right' });
  drawRich(ctx, `<b><m>u</m> = ${s.uR} kPa</b>`, xr, y0 + h + 112, 56, { font: 'TB', align: 'right' });
  const bd = eBack(ramp(t, 23.6, 24.1));
  if (bd > 0.01) {
    ctx.save(); ctx.translate(ev.x0 + ev.width + 92, y0 + h + 93); ctx.scale(bd, bd);
    pill(ctx, 0, 0, '<w>−43%</w>', 36, { font: 'TB', bg: C.eff, shadow: false, h: 62 }); ctx.restore();
  }
  ctx.restore();
}
function sceneStrength(ctx, t) {
  headline(ctx, t, ['Soil strength depends on <o><m>σ′</m></o>'], 27.5, 32.5, { y: 336, size: 68 });
  headline(ctx, t, ['Same soil. <o>43% weaker.</o>'], 32.55, 35.8, { y: 336, size: 76 });
  let v = vis(t, 27.85, 35.8);
  if (v.a > 0.005) {
    const r = drawRich(ctx, '<m>τ</m><s>f</s> = <m>c′</m> + <o><m>σ′</m></o> tan <m>φ′</m>', 80, 436 + v.dy, 58, { font: 'TB', alpha: v.a });
    drawRich(ctx, 'with <m>c′</m> = 0', r.x0 + r.width + 36, 434 + v.dy, 34, { font: 'TS', color: C.soft, alpha: v.a });
  }
  const cv = vis(t, 27.9, 35.85, 0.5); if (cv.a < 0.005) return;
  const ox = 190, oy = 820, K = 5.6;
  ctx.save(); ctx.globalAlpha = cv.a;
  const ax = eOut(ramp(t, 27.9, 28.6));
  arrow(ctx, ox, oy, ox + 600 * ax + 1, oy, { w: 5, head: 18 });
  arrow(ctx, ox, oy, ox, oy - 330 * ax - 1, { w: 5, head: 18 });
  if (ax > 0.9) {
    drawRich(ctx, '<o><m>σ′</m></o> (kPa)', ox + 618, oy + 12, 32, { font: 'TS', color: C.soft });
    drawRich(ctx, '<m>τ</m><s>f</s> (kPa)', ox + 22, oy - 314, 32, { font: 'TS', color: C.soft });
  }
  const ln = eInOut(ramp(t, 28.4, 29.2));
  if (ln > 0) {
    ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox + 560 * ln, oy - 560 * TANPHI * ln); ctx.stroke();
  }
  const an = vis(t, 29.0, null);
  if (an.a > 0.01) {
    ctx.save(); ctx.globalAlpha *= an.a; ctx.strokeStyle = C.soft; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(ox, oy, 96, -Math.PI / 6, 0); ctx.stroke();
    drawRich(ctx, '<m>φ′</m> = 30°', ox + 112, oy - 16, 30, { font: 'TS', color: C.soft });
    ctx.restore();
  }
  const pp = vis(t, 29.25, null, 0.35);
  if (pp.a > 0.01) {
    const mv = eInOut(ramp(t, 30.2, 32.2)), se = lerp(90, 50.95, mv), tau = se * TANPHI;
    const px = ox + se * K, py = oy - tau * K, p0x = ox + 90 * K, p0y = oy - 90 * TANPHI * K;
    ctx.save(); ctx.globalAlpha *= pp.a;
    if (mv > 0.02) {           // ghost of the starting state
      ctx.globalAlpha *= 0.45; ctx.setLineDash([8, 9]); ctx.lineWidth = 3;
      ctx.strokeStyle = C.eff; ctx.beginPath(); ctx.moveTo(p0x, p0y); ctx.lineTo(p0x, oy); ctx.stroke();
      ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(p0x, p0y); ctx.lineTo(ox, p0y); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = C.paper; ctx.strokeStyle = C.eff; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(p0x, p0y, 12, 0, 6.2832); ctx.fill(); ctx.stroke();
      ctx.globalAlpha /= 0.45;
      const ga = ramp(mv, 0.25, 0.6) * 0.55;
      drawRich(ctx, '<o>90</o>', p0x, oy + 44, 32, { font: 'TB', align: 'center', alpha: ga });
      drawRich(ctx, '52', ox - 16, p0y + 11, 32, { font: 'TB', align: 'right', alpha: ga });
    }
    ctx.setLineDash([8, 9]); ctx.lineWidth = 3.5;
    ctx.strokeStyle = C.eff; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, oy); ctx.stroke();
    ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(ox, py); ctx.stroke(); ctx.setLineDash([]);
    drawRich(ctx, `<o>${Math.round(se)}</o>`, px, oy + 44, 36, { font: 'TB', align: 'center' });
    drawRich(ctx, `${Math.round(tau)}`, ox - 16, py + 12, 36, { font: 'TB', align: 'right' });
    const pop = eBack(ramp(t, 29.25, 29.65));
    ctx.fillStyle = C.eff; ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(px, py, 16 * pop, 0, 6.2832); ctx.fill(); ctx.stroke();
    pill(ctx, px + 30, py + 54, `<m>τ</m><s>f</s> = ${Math.round(tau)} kPa`, 38, { font: 'TB', align: 'left' });
    ctx.restore();
  }
  ctx.restore();
}
function sceneEnd(ctx, t) {
  equation(ctx, t, 540, 420, 150, 36.15, null, 'center');
  const items = [['<w><m>u</m> ↑</w>', C.water], ['<w><m>σ′</m> ↓</w>', C.eff], ['<w>strength ↓</w>', C.ink]];
  const size = 50, padX = 34, gap = 74; ctx.font = `${size}px TB`;
  const ws = items.map(([s]) => layoutRich(ctx, s, size, 'TB').width + padX * 2);
  let x = 540 - (ws.reduce((a, b) => a + b, 0) + gap * 2) / 2;
  items.forEach(([s, bg], i) => {
    const v = vis(t, 37.2 + i * 0.5, null, 0.4);
    if (v.a > 0.005) {
      pill(ctx, x, 612 + v.dy, s, size, { font: 'TB', bg, align: 'left', padX, h: 92, alpha: v.a });
      if (i > 0) arrow(ctx, x - gap + 14, 612, x - 14, 612, { w: 6, head: 18, color: C.soft, alpha: v.a });
    }
    x += ws[i] + gap;
  });
  headline(ctx, t, ["That's why slopes fail", 'after heavy rain.'], 38.9, null, { y: 756, size: 60, x: 540, align: 'center' });
}

function draw(ctx, t) {
  ctx.drawImage(BG, 0, 0);
  drawSection(ctx, t);
  gw.chip(ctx, t, 'EFFECTIVE STRESS');
  sceneHook(ctx, t); sceneMicro(ctx, t); sceneMacro(ctx, t); sceneStrength(ctx, t); sceneEnd(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.6, 14.2, 27.4, 36.0, 42.0], init, draw,
  info: () => ({ grains: PACK.grains.length, minGap: PACK.minGap, start: stresses(5), end: stresses(0), tau0: 90 * TANPHI, tau1: 50.95 * TANPHI }) });
