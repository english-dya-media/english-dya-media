'use strict';
// Short 02 - Consolidation: why clay keeps settling, the spring-and-water model, and time ~ (drainage path)^2.
const gw = require('../../lib/gw');
const { W, H, C, S, clamp, lerp, ramp, eOut, eIn, eInOut, eBack, mix, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
// Clay 4 m thick (100 px = 1 m), cv = 2 m2/year, added stress 100 kPa. Terzaghi one-dimensional consolidation.
const YG = 900, CT = 1010, CB = 1410, SMAX = 28;      // ground surface, clay top, clay bottom, settlement shown (px, exaggerated)
const CV = 2, T90 = 0.848, DQ = 100;
const terms = fn => { let s = 0; for (let m = 0; m < 60; m++) s += fn(Math.PI * (2 * m + 1) / 2); return s; };
const Uavg = Tv => (Tv <= 0 ? 0 : 1 - terms(M => 2 / (M * M) * Math.exp(-M * M * Tv)));               // average degree of consolidation
const uAt = (z, Tv) => (Tv <= 0 ? 1 : clamp(terms(M => 2 / M * Math.sin(M * z) * Math.exp(-M * M * Tv))));   // u/u0 at z = depth / drainage path
const t90 = d => T90 * d * d / CV;

// what the ground is doing at story time t
function state(t) {
  const o = { d: 2, yrs: 0, rock: 0, load: 0, t0: 0, drains: 0, glow: 1 };
  if (t < 3.8) { o.load = 1; o.t0 = -9; o.yrs = 3.0 * ramp(t, 1.0, 3.7); }
  else if (t < 20.2) { const k = 1 - ramp(t, 4.5, 5.1); o.load = k; o.t0 = -9; o.yrs = 3.0 * k; }            // reset behind the model panel
  else if (t < 33.0) { o.load = 1; o.t0 = 20.5; o.yrs = t90(2) * ramp(t, 23.0, 29.0); }
  else if (t < 43.0) {
    o.load = 1; o.t0 = -9; o.rock = eInOut(ramp(t, 33.3, 34.1)); o.d = lerp(2, 4, eInOut(ramp(t, 34.2, 34.9)));
    o.yrs = t < 35.0 ? t90(2) * (1 - eInOut(ramp(t, 33.3, 34.1))) : t90(4) * ramp(t, 36.0, 40.0);
  } else { o.load = 1; o.t0 = -9; o.rock = 1 - eInOut(ramp(t, 43.1, 43.9)); o.d = 4; o.yrs = t90(4); o.drains = eOut(ramp(t, 46.4, 47.4)); o.glow = 1 - ramp(t, 43.0, 43.4); }
  o.Tv = CV * o.yrs / (o.d * o.d); o.U = t >= 43.0 ? lerp(0.9, 1, o.drains) : Uavg(o.Tv);
  o.s = SMAX * o.U * (t >= 4.5 && t < 20.2 ? o.load : 1);
  return o;
}

let BG, BGR;
function init() {
  const top = [{ to: CT, kind: 'sand' }, { to: CB, kind: 'clay' }];
  BG = gw.makeGround({ yg: YG, strata: [...top, { to: H, kind: 'sand' }], seed: 21 });
  BGR = gw.makeGround({ yg: YG, strata: [...top, { to: H, kind: 'rock' }], seed: 21 });
}

// ---------- the ground section ----------
function drawGround(ctx, t, o) {
  const s = o.s, top = CT + s;
  ctx.drawImage(BG, 0, 0);
  if (o.rock > 0.01) { ctx.globalAlpha = o.rock; ctx.drawImage(BGR, 0, CB, W, H - CB, 0, CB, W, H - CB); ctx.globalAlpha = 1; }
  // excess pore pressure still in the clay (true isochrones, shown as colour)
  if (o.load > 0.5 && t >= o.t0 + 0.5 && o.glow > 0.01) {
    const single = o.d > 3, hgt = CB - top, n = 44;
    for (let i = 0; i < n; i++) {
      const f = (i + 0.5) / n, z = single ? f : Math.min(f, 1 - f) * 2, u = uAt(z, o.Tv);
      ctx.fillStyle = `rgba(43,123,224,${(0.6 * u * o.glow * ramp(t, o.t0 + 0.5, o.t0 + 0.9)).toFixed(3)})`;
      ctx.fillRect(0, top + f * hgt - hgt / n / 2, W, hgt / n + 0.6);
    }
  }
  // ground surface and top sand ride down as the clay compresses
  ctx.drawImage(BG, 0, YG - 60, W, CT - YG + 60, 0, YG - 60 + s, W, CT - YG + 60);
  ctx.strokeStyle = 'rgba(70,52,28,0.6)'; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(0, top); ctx.lineTo(W, top); ctx.stroke();
  // vertical drains (takeaway)
  if (o.drains > 0.01) {
    ctx.save(); ctx.globalAlpha = o.drains;
    for (let x = 330; x <= 930; x += 200) {
      const y1 = lerp(top - 30, CB, o.drains);
      ctx.fillStyle = 'rgba(255,253,248,0.95)'; ctx.fillRect(x - 9, top - 30, 18, y1 - top + 30);
      ctx.strokeStyle = C.water; ctx.lineWidth = 4; ctx.setLineDash([12, 9]); ctx.lineDashOffset = S.amb * 40;
      ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, top - 30); ctx.stroke(); ctx.setLineDash([]);
    }
    ctx.restore();
  }
  // water on the move
  const flow = o.load > 0.5 && o.yrs > 0 ? clamp((1 - o.U) * 1.7) * o.glow : 0, mid = (top + CB) / 2;
  if (o.drains > 0.3) {
    for (let k = 0; k < 8; k++) {
      const xd = 330 + 200 * Math.floor(k / 2), dir = k % 2 ? 1 : -1, f = (S.amb * 0.5 + k * 0.29) % 1, y = top + 90 + ((k * 137) % 260);
      const x = xd + dir * lerp(86, 24, f); if (x < 30 || x > W - 30) continue;
      arrow(ctx, x, y, x - dir * 40, y, { w: 7, head: 20, color: C.waterDeep, outline: 'rgba(255,253,248,0.95)', outlineW: 4, alpha: Math.sin(Math.PI * f) * o.drains });
    }
  } else if (flow > 0.02) {
    for (let k = 0; k < 14; k++) {
      const x = 300 + (k % 7) * 100 + (k >= 7 ? 50 : 0), f = (S.amb * 0.3 + k * 0.173) % 1, up = o.d > 3 || k < 7;
      const ya = o.d > 3 ? CB - 40 : mid + (up ? -26 : 26), yb = up ? top + 62 : CB - 62, y = lerp(ya, yb, f);
      arrow(ctx, x, y, x, y + (up ? -56 : 56), { w: 8, head: 22, color: C.waterDeep, outline: 'rgba(255,253,248,0.95)', outlineW: 5, alpha: Math.sin(Math.PI * f) * Math.min(1, 0.25 + flow) });
    }
  }
  // the new fill, sitting on the moving surface
  if (o.load > 0.01) {
    const p = ramp(t, o.t0, o.t0 + 0.5), y = YG + s - 260 * (1 - eOut(p)), a = o.load * ramp(t, o.t0, o.t0 + 0.15);
    ctx.save(); ctx.globalAlpha = a;
    ctx.beginPath(); ctx.moveTo(200, y); ctx.lineTo(258, y - 72); ctx.lineTo(742, y - 72); ctx.lineTo(800, y); ctx.closePath();
    ctx.fillStyle = '#7C6A55'; ctx.fill(); ctx.strokeStyle = '#3E3226'; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.stroke();
    drawRich(ctx, '<w>new fill: +100 kPa</w>', 500, y - 24, 32, { font: 'TB', align: 'center' });
    ctx.restore();
    if (s > 1.5 && a > 0.9) {                 // where the surface used to be
      ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([10, 9]);
      ctx.beginPath(); ctx.moveTo(812, YG); ctx.lineTo(1062, YG); ctx.stroke(); ctx.setLineDash([]);
      pill(ctx, 1040, YG - 44, 'settlement', 30, { font: 'TB', align: 'right', alpha: ramp(s, 1.5, 6) * (1 - ramp(t, 43.0, 43.4)), h: 52 });
    }
  }
}
function drawLabels(ctx, t, o) {
  const a = eOut(ramp(t, -0.5, 0)) * (1 - eOut(ramp(t, 3.8, 4.3)) * (1 - ramp(t, 19.8, 20.3))), top = CT + o.s; if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha = a;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(128, top + 4); ctx.lineTo(128, CB - 4); ctx.moveTo(114, top + 4); ctx.lineTo(142, top + 4); ctx.moveTo(114, CB - 4); ctx.lineTo(142, CB - 4); ctx.stroke();
  pill(ctx, 128, (top + CB) / 2, '4 m', 34, { font: 'TB', padX: 16, h: 58 });
  pill(ctx, 180, YG + 60 + o.s, 'sand', 30, { align: 'left', h: 50 });
  pill(ctx, 180, top + 58, 'clay', 30, { align: 'left', h: 50 });
  if (o.rock < 0.5) pill(ctx, 180, CB + 56, 'sand', 30, { align: 'left', h: 50, alpha: 1 - 2 * o.rock });
  else pill(ctx, 180, CB + 56, 'rock: no drainage', 30, { align: 'left', h: 50, alpha: 2 * o.rock - 1 });
  ctx.restore();
}
function timer(ctx, o, x, y, size, alpha) {
  pill(ctx, x, y, `time: <o>${o.yrs.toFixed(1)} years</o>`, size, { font: 'TB', alpha });
}
// drainage path, cv and the result on the section (scenes with the worked example)
function drawExample(ctx, t) {
  const v = vis(t, 20.9, 42.9); if (v.a < 0.01) return;
  const o = state(t), top = CT + o.s, dpx = lerp((CB - top) / 2, CB - top, (o.d - 2) / 2);
  pill(ctx, 930, YG + 60 + o.s, '<m>c</m><s>v</s> = 2 m²/year', 32, { align: 'right', h: 54, alpha: v.a * vis(t, 21.05, null).a });
  const da = v.a * vis(t, 21.55, null).a;
  if (da > 0.01) {
    ctx.save(); ctx.globalAlpha = da; ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(968, top + 6); ctx.lineTo(968, top + dpx - 6); ctx.moveTo(954, top + 6); ctx.lineTo(982, top + 6); ctx.moveTo(954, top + dpx - 6); ctx.lineTo(982, top + dpx - 6); ctx.stroke(); ctx.restore();
    pill(ctx, 946, top + dpx / 2, `<b>drainage path <m>d</m> = ${o.d.toFixed(o.d % 1 > 0.04 && o.d % 1 < 0.96 ? 1 : 0)} m</b>`, 32, { align: 'right', h: 56, alpha: da });
  }
  timer(ctx, o, 716, 1462, 44, v.a * vis(t, 22.4, null).a);
  for (const [a, b, d] of [[29.1, 33.0, 2], [40.1, 42.9, 4]]) {
    const f = vis(t, a, b);
    if (f.a > 0.01) pill(ctx, 540, 1326 + f.dy, `<m>t</m><s>90</s> = 0.848 <b><m>d</m></b>² / <m>c</m><s>v</s> = <o>${t90(d).toFixed(1)} years</o>`, 40, { font: 'TB', alpha: f.a, h: 76 });
  }
}
// who carries the added load: grains (orange) or water (blue)
function drawBar(ctx, t) {
  const v = vis(t, 20.9, 42.95, 0.5); if (v.a < 0.005) return;
  const o = state(t), K = 8.4, x0 = 90, y0 = 590 + v.dy * 0.5, h = 84, grow = eOut(ramp(t, 21.0, 21.5));
  const eff = Math.round(DQ * o.U), u = DQ - eff, eW = DQ * o.U * K * grow, tot = DQ * K * grow, uW = tot - eW;
  ctx.save(); ctx.globalAlpha = v.a;
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7;
  ctx.fillStyle = C.water; ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 16); ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.roundRect(x0, y0, Math.max(tot, 2), h, 16); ctx.clip();
  ctx.fillStyle = C.eff; ctx.fillRect(x0, y0, eW, h);
  if (eW > 3) { ctx.fillStyle = C.paper; ctx.fillRect(x0 + eW - 2, y0, 4, h); }
  ctx.restore();
  if (eW > 110) drawRich(ctx, '<w><m>σ′</m></w>', x0 + eW / 2, y0 + h / 2 + 18, 52, { align: 'center', alpha: ramp(eW, 110, 180) });
  if (uW > 70) drawRich(ctx, '<w><m>u</m></w>', x0 + eW + uW / 2, y0 + h / 2 + 16, 52, { align: 'center', alpha: ramp(uW, 70, 130) });
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x0, y0 - 22); ctx.lineTo(x0 + tot, y0 - 22); ctx.moveTo(x0, y0 - 34); ctx.lineTo(x0, y0 - 10); ctx.moveTo(x0 + tot, y0 - 34); ctx.lineTo(x0 + tot, y0 - 10); ctx.stroke();
  drawRich(ctx, 'added load: 100 kPa', x0 + Math.max(tot, 420) / 2, y0 - 42, 36, { font: 'TB', align: 'center' });
  drawRich(ctx, 'carried by the grains', x0, y0 + h + 42, 30, { font: 'TS', color: C.eff });
  const ev = drawRich(ctx, `<o>${eff} kPa</o>`, x0, y0 + h + 100, 54, { font: 'TB' });
  drawRich(ctx, 'still in the water', x0 + DQ * K, y0 + h + 42, 30, { font: 'TS', color: C.blueText, align: 'right' });
  drawRich(ctx, `<b>${u} kPa</b>`, x0 + DQ * K, y0 + h + 100, 54, { font: 'TB', align: 'right' });
  for (const [a, b] of [[29.2, 33.0], [40.2, 42.9]]) {
    const bd = eBack(ramp(t, a, a + 0.5)) * (1 - ramp(t, b - 0.2, b));
    if (bd > 0.01) { ctx.save(); ctx.translate(ev.x0 + ev.width + 150, y0 + h + 82); ctx.scale(bd, bd); pill(ctx, 0, 0, '<w>90% done</w>', 34, { font: 'TB', bg: C.eff, shadow: false, h: 60 }); ctx.restore(); }
  }
  ctx.restore();
}

// ---------- the spring-and-water model ----------
function drawModel(ctx, t) {
  const p = eOut(ramp(t, 3.8, 4.5)) * (1 - eIn(ramp(t, 19.6, 20.2))); if (p < 0.002) return;
  ctx.fillStyle = `rgba(246,242,233,${0.6 * p})`; ctx.fillRect(0, YG - 90, W, H - YG + 90);
  // pressure in the water (0..1) and how far the piston has come down (0..1)
  const tau = 4 * ramp(t, 12.4, 16.4), rest = ramp(t, 16.4, 16.9);
  const pr = t < 12.4 ? eOut(ramp(t, 8.85, 9.25)) : Math.exp(-0.9 * tau) * (1 - rest), comp = t < 12.4 ? 0 : 1 - pr;
  const yp = 990 + 110 * comp, cxL = 400, cxR = 740, base = 1400, xm = 570;
  ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(150, 690, 780, 810, 44); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(150, 690, 780, 810, 44); ctx.stroke();
  // water
  ctx.fillStyle = mix('#B5D8F7', '#4F98E6', pr); ctx.fillRect(cxL, yp + 36, cxR - cxL, base - yp - 36);
  // outlet with a slow leak
  ctx.fillStyle = C.ink; ctx.fillRect(cxR, 1158, 70, 26);
  ctx.fillStyle = mix('#B5D8F7', '#4F98E6', pr); ctx.fillRect(cxR, 1165, 62, 12);
  if (t > 12.4 && pr > 0.03) for (let k = 0; k < 9; k++) {
    const f = (S.amb * 1.1 + k / 9) % 1;
    ctx.globalAlpha = p * clamp(pr * 1.6) * (1 - f * 0.7); ctx.fillStyle = C.water;
    ctx.beginPath(); ctx.ellipse(816 + 26 * f, 1180 + 244 * f * f, 6, 9, 0, 0, 6.2832); ctx.fill();
  }
  ctx.globalAlpha = p;
  if (comp > 0.02) { ctx.fillStyle = 'rgba(79,152,230,0.85)'; ctx.beginPath(); ctx.ellipse(846, 1436, 18 + 50 * comp, 5 + 5 * comp, 0, 0, 6.2832); ctx.fill(); }
  // spring
  ctx.strokeStyle = C.eff; ctx.lineWidth = 13; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(xm, base - 4);
  const n = 12, y0 = base - 22, y1 = yp + 58; ctx.lineTo(xm, y0);
  for (let i = 1; i < n; i++) ctx.lineTo(xm + (i % 2 ? 78 : -78), lerp(y0, y1, i / n));
  ctx.lineTo(xm, y1); ctx.lineTo(xm, yp + 36); ctx.stroke();
  // cylinder, piston, load
  ctx.strokeStyle = C.ink; ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(cxL - 5, 860); ctx.lineTo(cxL - 5, base + 5); ctx.lineTo(cxR + 5, base + 5); ctx.lineTo(cxR + 5, 860); ctx.stroke();
  ctx.fillStyle = '#3B4B5E'; ctx.beginPath(); ctx.roundRect(cxL + 1, yp, cxR - cxL - 2, 36, 6); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(cxL + 8, yp + 5, cxR - cxL - 16, 6);
  const wa = ramp(t, 8.2, 8.35);
  if (wa > 0.01) {
    const f = ramp(t, 8.3, 8.85), yw = yp - 170 * (1 - f * f);
    ctx.globalAlpha = p * wa; ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(xm - 125, yw - 118, 250, 118, 12); ctx.fill();
    drawRich(ctx, '<w>LOAD</w>', xm, yw - 44, 42, { font: 'TB', align: 'center', spacing: '4px' }); ctx.globalAlpha = p;
  }
  // pressure gauge on the water
  const gx = 264, gy = 1262, gr = 76;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(gx + gr, gy + 30); ctx.lineTo(cxL - 8, gy + 30); ctx.stroke();
  ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(gx, gy, gr, 0, 6.2832); ctx.fill(); ctx.lineWidth = 6; ctx.stroke();
  const a0 = Math.PI * 0.8, sweep = Math.PI * 1.4;
  ctx.strokeStyle = 'rgba(19,32,44,0.18)'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(gx, gy, gr - 20, a0, a0 + sweep); ctx.stroke();
  if (pr > 0.005) { ctx.strokeStyle = C.water; ctx.beginPath(); ctx.arc(gx, gy, gr - 20, a0, a0 + sweep * pr); ctx.stroke(); }
  const an = a0 + sweep * pr + 0.03 * Math.sin(S.amb * 9) * pr;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + Math.cos(an) * (gr - 26), gy + Math.sin(an) * (gr - 26)); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(gx, gy, 9, 0, 6.2832); ctx.fill();
  drawRich(ctx, 'water pressure', gx, gy + gr + 42, 26, { font: 'TB', color: C.blueText, align: 'center' });
  // how far it settled
  const sd = vis(t, 17.3, 19.7);
  if (sd.a > 0.01 && comp > 0.5) {
    ctx.globalAlpha = p * sd.a; ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 3; ctx.setLineDash([10, 9]);
    ctx.beginPath(); ctx.moveTo(196, 990); ctx.lineTo(cxR, 990); ctx.stroke(); ctx.setLineDash([]);
    arrow(ctx, 352, 994, 352, yp - 2, { w: 6, head: 18, alpha: 1 }); ctx.globalAlpha = p;
    pill(ctx, 276, 938, 'settlement', 30, { font: 'TB', h: 52, alpha: sd.a });
  }
  // legend
  ctx.strokeStyle = C.eff; ctx.lineWidth = 9; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(196, 1480); ctx.lineTo(208, 1462); ctx.lineTo(224, 1484); ctx.lineTo(240, 1462); ctx.lineTo(252, 1480); ctx.stroke();
  drawRich(ctx, '<o>spring = soil grains</o>', 268, 1482, 28, { font: 'TB' });
  ctx.fillStyle = C.water; ctx.beginPath(); ctx.roundRect(590, 1458, 30, 30, 7); ctx.fill();
  drawRich(ctx, '<b>water = pore water</b>', 632, 1482, 28, { font: 'TB' });
  ctx.restore();
}

// ---------- scenes ----------
function sceneHook(ctx, t, o) {
  headline(ctx, t, ['Why does clay keep', 'settling <o>for years</o>?'], -0.8, 4.1, { size: 84, y: 352 });
  timer(ctx, o, 540, 690, 54, vis(t, 0.9, 4.1).a);
}
function tagLine(ctx, t, tIn, tOut, col, text) {
  const v = vis(t, tIn, tOut); if (v.a < 0.005) return;
  if (col === 'o') { ctx.save(); ctx.globalAlpha = v.a; ctx.strokeStyle = C.eff; ctx.lineWidth = 15; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(90, 506 + v.dy); ctx.lineTo(142, 506 + v.dy); ctx.stroke(); ctx.restore(); }
  else arrow(ctx, 88, 506 + v.dy, 146, 506 + v.dy, { w: 9, head: 24, color: C.waterDeep, alpha: v.a });
  drawRich(ctx, `<${col}>${text}</${col}>`, 170, 524 + v.dy, 50, { font: 'TB', alpha: v.a });
}
function sceneModel(ctx, t) {
  drawModel(ctx, t);
  headline(ctx, t, ['Picture clay as a spring', 'in a cylinder of water.'], 4.3, 8.0, { y: 338 });
  headline(ctx, t, ['Add a load. At first', 'the water carries it all.'], 8.05, 12.0, { y: 338 });
  tagLine(ctx, t, 9.6, 12.0, 'b', '= excess pore pressure');
  headline(ctx, t, ['The water leaks out slowly.', 'The spring takes over.'], 12.05, 17.0, { y: 338 });
  tagLine(ctx, t, 14.6, 17.0, 'o', '= effective stress rises');
  headline(ctx, t, ['That slow squeeze is', '<o>consolidation</o>.'], 17.05, 19.9, { y: 338 });
}
function sceneExample(ctx, t) {
  headline(ctx, t, ['A 4 m clay layer drains', 'to sand above and below.'], 20.3, 22.33, { y: 338, size: 68 });
  headline(ctx, t, ['90% of the settlement', 'takes about <o>1.7 years</o>.'], 22.38, 32.9, { y: 338, size: 68 });
  headline(ctx, t, ['Now put rock under the clay.', 'Water has twice as far to go.'], 33.1, 35.3, { y: 338, size: 68 });
  headline(ctx, t, ['Same clay.', '<o>Four times longer.</o>'], 35.35, 42.9, { y: 338, size: 68 });
  drawBar(ctx, t); drawExample(ctx, t);
}
function sceneEnd(ctx, t) {
  const v = vis(t, 43.2, null, 0.5);
  if (v.a > 0.005) {
    const r = drawRich(ctx, '<m>t</m><p>  =  </p><m>T</m><s>v</s><p> </p><b><m>d</m>²</b><p>  /  </p><m>c</m><s>v</s>', 540, 420 + v.dy, 128, { font: 'TB', alpha: v.a, align: 'center' });
    [['time', C.ink, 0], ['drainage path', C.blueText, 5]].forEach(([txt, col, si], i) => {
      const cv = vis(t, 43.55 + i * 0.12, null), sg = r.segs[si];
      if (cv.a > 0.005) drawRich(ctx, txt, r.x0 + sg.x + sg.w / 2 + (si ? 22 : 0), 486 + cv.dy * 0.5, 31, { font: 'TS', color: col, alpha: cv.a, align: 'center' });
    });
  }
  const items = [['<w>path × 2</w>', C.water], ['<w>time × 4</w>', C.ink]], size = 50, padX = 34, gap = 80;
  const ws = items.map(([s]) => layoutRich(ctx, s, size, 'TB').width + padX * 2);
  let x = 540 - (ws[0] + ws[1] + gap) / 2;
  items.forEach(([s, bg], i) => {
    const pv = vis(t, 44.6 + i * 0.5, null, 0.4);
    if (pv.a > 0.005) { pill(ctx, x, 612 + pv.dy, s, size, { font: 'TB', bg, align: 'left', padX, h: 92, alpha: pv.a }); if (i) arrow(ctx, x - gap + 14, 612, x - 14, 612, { w: 6, head: 18, color: C.soft, alpha: pv.a }); }
    x += ws[i] + gap;
  });
  headline(ctx, t, ["That's why engineers add", 'drains to soft clay.'], 46.4, null, { y: 742, size: 60, x: 540, align: 'center' });
}

function draw(ctx, t) {
  const o = state(t);
  drawGround(ctx, t, o); drawLabels(ctx, t, o);
  gw.chip(ctx, t, 'CONSOLIDATION');
  sceneHook(ctx, t, o); sceneModel(ctx, t); sceneExample(ctx, t); sceneEnd(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, 20.2, 33.0, 43.0, 49.0], init, draw,
  info: () => ({ U_at_T90: +Uavg(T90).toFixed(4), t90_double_drained_years: +t90(2).toFixed(3), t90_single_drained_years: +t90(4).toFixed(3), ratio: t90(4) / t90(2),
    U_check: [0.197, 0.848].map(T => +Uavg(T).toFixed(3)), u_mid_at_T90: +uAt(1, T90).toFixed(3) }) });
