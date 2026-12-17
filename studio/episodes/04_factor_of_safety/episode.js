'use strict';
// Short 04 - Factor of safety of a slope: resisting / driving. Dry sand, c' = 0, long uniform (infinite) slope:
// FoS = tan(phi') / tan(beta). A block on a plane explains it, then one slope is steepened until it slides.
const gw = require('../../lib/gw');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eSine, eBack, mulberry32, mix, vis, layoutRich, drawRich, pill, arrow, headline } = gw;

// ---------- the worked example ----------
const RAD = Math.PI / 180, PHI = 32;                                  // friction angle of the dry sand in degrees; c' = 0
const drive = beta => Math.sin(beta * RAD);                           // driving force on a block of weight 1: W sin(beta)
const resist = beta => Math.cos(beta * RAD) * Math.tan(PHI * RAD);    // most friction it can get: W cos(beta) tan(phi')
const fos = beta => resist(beta) / drive(beta);                       // = tan(phi') / tan(beta)
const ZONE = { red: '#D2402A', amber: '#E8A93A', green: '#4E9A4A' };

// ---------- story ----------
// 0-3.8 hook | 3.8-24.6 block on a plane (panel) | 24.6-41 the slope at 25, 30 and 32 degrees | 41-45 what engineers ask for
const betaAt = t => (t < 36.6 ? lerp(25, 30, eInOut(ramp(t, 33.0, 34.8))) : lerp(30, 32, eInOut(ramp(t, 37.0, 38.2))));   // slope angle on the site
const slideAt = t => { const p = ramp(t, 38.4, 40.4); return p * p * (3 - 2 * p) * (0.35 + 0.65 * p); };                  // 0..1, how far the slab has gone
const betaM = t => 25 + 5 * (eInOut(ramp(t, 19.9, 21.5)) - eInOut(ramp(t, 22.1, 23.7)));                                  // the plane in the panel tilts and comes back
const waver = () => 1.22 + 0.27 * Math.sin(S.amb * 1.7) + 0.04 * Math.sin(S.amb * 4.3);                                   // needle before the answer is known
const needleAt = t => lerp(waver(), fos(betaAt(t)), eInOut(ramp(t, 28.5, 29.3)));

// ---------- the slope ----------
const XT = 170, YT = 1400, XC = 900, DS = 62, XI0 = 34;              // toe, crest x, slab thickness, where the slip surface comes out
function geom(beta) { const b = beta * RAD; return { b, ux: Math.cos(b), uy: -Math.sin(b), nx: Math.sin(b), ny: Math.cos(b), Ls: (XC - XT) / Math.cos(b), yc: YT - (XC - XT) * Math.tan(b) }; }
const P = (g, xi, eta) => [XT + xi * g.ux + eta * g.nx, YT + xi * g.uy + eta * g.ny];     // xi up the slope from the toe, eta into the ground
function slip(g) {                                                    // the slip surface: parallel to the slope, coming out near toe and crest
  const x1 = g.Ls - 36, pts = [];
  for (let k = 0; k <= 60; k++) { const xi = lerp(XI0, x1, k / 60); pts.push([xi, DS * Math.min(eSine(clamp((xi - XI0) / 100)), clamp((x1 - xi) / 30))]); }
  return { x1, pts };
}
let SKY, TEX, TUFTS;
function init() {
  SKY = createCanvas(W, H); const g = SKY.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 900);
  gr.addColorStop(0, C.skyTop); gr.addColorStop(1, C.skyBot); g.fillStyle = gr; g.fillRect(0, 0, W, 900); g.fillStyle = C.skyBot; g.fillRect(0, 900, W, H - 900);
  TEX = gw.makeGround({ yg: 860, strata: [{ to: H, kind: 'sand' }], seed: 41, grass: false, topsoil: false });
  const rnd = mulberry32(7); TUFTS = [];
  for (let x = 8; x < W; x += 20 + rnd() * 22) for (let j = -1; j <= 1; j++) TUFTS.push({ x: x + j * 5, h: 12 + rnd() * 16, lean: (rnd() - 0.5) * 14 + j * 5, c: rnd() < 0.5 ? C.grass : C.grass2 });
}
function drawSlope(ctx, t) {
  const beta = betaAt(t), g = geom(beta), sl = slip(g), s = slideAt(t) * 118, SURF = '#54401F', BAND = 'rgba(134,100,52,0.5)';
  ctx.drawImage(SKY, 0, 0);
  const line = pts => { ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); };
  // the slab that can slide (drawn first: where it runs into the ground at the toe, the ground hides it)
  const top = [P(g, XI0 - s, 0), P(g, sl.x1 - s, 0)], under = sl.pts.map(([xi, d]) => P(g, xi - s, d)).reverse();
  ctx.save(); line([...top, ...under]); ctx.closePath(); ctx.clip();
  ctx.drawImage(TEX, -s * g.ux, -s * g.uy);
  ctx.fillStyle = 'rgba(255,247,224,0.2)'; ctx.fillRect(0, 0, W, H);
  ctx.lineWidth = 46; ctx.strokeStyle = BAND; line(top); ctx.stroke();
  ctx.restore();
  ctx.lineWidth = 6; ctx.strokeStyle = SURF; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; line(s > 1 ? [...top, under[0], under[1]] : top); ctx.stroke();
  // the ground that stays
  const scar = sl.pts.map(([xi, d]) => P(g, xi, d)), left = [[-10, YT], [XT, YT], P(g, XI0, 0)], right = [P(g, sl.x1, 0), [XC, g.yc], [W + 10, g.yc]];
  ctx.save(); line([...left, ...scar, ...right, [W + 10, H], [-10, H]]); ctx.closePath(); ctx.clip();
  ctx.drawImage(TEX, 0, 0);
  ctx.lineWidth = 46; ctx.strokeStyle = BAND; line(left); ctx.stroke(); line(right); ctx.stroke();
  ctx.restore();
  ctx.lineWidth = 6; ctx.strokeStyle = SURF; line(left); ctx.stroke(); line(right); ctx.stroke();
  // grass on the flat ground
  ctx.lineCap = 'round'; ctx.lineWidth = 3.4;
  for (const f of TUFTS) {
    if (f.x > XT - 8 && f.x < XC + 12) continue; const y = f.x < XT ? YT : g.yc;
    ctx.strokeStyle = f.c; ctx.beginPath(); ctx.moveTo(f.x, y - 1); ctx.quadraticCurveTo(f.x + f.lean * 0.2, y - f.h * 0.6, f.x + f.lean, y - f.h); ctx.stroke();
  }
  // where the slab has left: the bare slip surface; where it still sits: a dashed line
  const ex = sl.x1 - s, bare = sl.pts.filter(([xi]) => xi >= ex - 34).map(([xi, d]) => P(g, xi, d));
  if (s > 1 && bare.length > 1) { ctx.lineWidth = 5; ctx.strokeStyle = SURF; line([...bare, P(g, sl.x1, 0)]); ctx.stroke(); }
  const cov = sl.pts.filter(([xi, d]) => xi < ex - 26 && xi > XI0 + 6).map(([xi, d]) => P(g, xi, d));
  if (cov.length > 1) {
    ctx.save(); ctx.globalAlpha = 1 - 0.55 * ramp(s, 0, 30); ctx.lineWidth = 5; ctx.strokeStyle = C.paper; ctx.setLineDash([16, 13]); ctx.lineDashOffset = t < 4.6 ? S.amb * 26 : 0;
    line(cov); ctx.stroke(); ctx.restore();
  }
  // the soil that has come down piles up at the toe
  if (s > 0.5) {
    const L1 = 24 + 0.9 * s, hm = Math.min(50, 5 + 0.42 * s), xr = XT + 64, yr = YT - 64 * Math.tan(g.b);
    const heap = () => { ctx.beginPath(); ctx.moveTo(XT - L1, YT); ctx.bezierCurveTo(XT - L1 + 8, YT - hm * 1.2, XT - L1 * 0.45, YT - hm * 1.3, xr, yr); };
    ctx.save(); heap(); ctx.lineTo(xr, YT + 4); ctx.lineTo(XT - L1, YT + 4); ctx.closePath(); ctx.clip();
    ctx.drawImage(TEX, -s * 0.5, -60); ctx.fillStyle = 'rgba(255,247,224,0.2)'; ctx.fillRect(0, 0, W, H); ctx.restore();
    ctx.lineWidth = 6; ctx.strokeStyle = SURF; heap(); ctx.stroke();
  }
  return { beta, g, sl, s };
}
// the slope angle, the soil, and the two forces on the slab
function drawSite(ctx, t, o) {
  const { beta, g, s } = o;
  const hk = vis(t, 0.3, 3.95);
  if (hk.a > 0.01) pill(ctx, ...P(g, 0.52 * g.Ls, DS + 58), 'possible slip surface', 32, { h: 54, alpha: hk.a });
  if (t < 24) return;
  const av = vis(t, 28.0, null);
  if (av.a > 0.01) {                                              // slope angle at the toe
    ctx.save(); ctx.globalAlpha = av.a * 0.75; ctx.strokeStyle = C.ink; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
    ctx.setLineDash([11, 10]); ctx.beginPath(); ctx.moveTo(XT + 4, YT); ctx.lineTo(XT + 204, YT); ctx.stroke(); ctx.setLineDash([]);
    ctx.beginPath(); ctx.arc(XT, YT, 176, -g.b, 0); ctx.stroke(); ctx.restore();
    pill(ctx, XT + 24, YT + 42, `<m>β</m> = ${beta.toFixed(beta % 1 > 0.04 && beta % 1 < 0.96 ? 1 : 0)}°`, 34, { font: 'TB', align: 'left', h: 54, alpha: av.a });
  }
  pill(ctx, 936, YT + 42, `dry sand: <o><m>φ′</m> = ${PHI}°</o>, <m>c′</m> = 0`, 32, { align: 'right', h: 54, alpha: vis(t, 25.5, null).a });
  const tv = { a: vis(t, 28.55, null).a * (1 - ramp(s, 3, 34)) }, gr = eOut(ramp(t, 28.55, 29.25));
  if (tv.a > 0.01) {                                              // tug of war along the slope, to scale
    const xm = 0.5 * g.Ls - s, K = 420, Ld = K * drive(beta) * gr, Lr = K * resist(beta) * gr, out = { outline: 'rgba(255,253,248,0.95)', outlineW: 5, w: 12, head: 30, alpha: tv.a };
    const pu = 3.5 * Math.sin(S.amb * 3.2), pr = 3.5 * Math.sin(S.amb * 3.2 + 2.2);
    arrow(ctx, ...P(g, xm - 14 - pu, DS * 0.5), ...P(g, xm - 14 - pu - Ld, DS * 0.5), { ...out, color: C.ink });
    arrow(ctx, ...P(g, xm + 14 + pr, DS * 0.5), ...P(g, xm + 14 + pr + Lr, DS * 0.5), { ...out, color: C.eff });
    pill(ctx, ...P(g, xm - 12 - K * drive(beta) / 2, -50), 'driving', 32, { font: 'TB', h: 52, alpha: tv.a });
    pill(ctx, ...P(g, xm + 12 + K * resist(beta) / 2, -50), '<o>resisting</o>', 32, { font: 'TB', h: 52, alpha: tv.a });
  }
}

// ---------- the gauge ----------
const DIAL = { x: 540, y: 808, R: 258 }, ang = f => Math.PI * (1 + clamp((f - 0.7) / 1.0, 0, 1));    // 0.7 at the left, 1.7 at the right
function drawDial(ctx, t) {
  const a = (1 - ramp(t, 3.8, 4.2)) + ramp(t, 24.5, 25.0); if (a < 0.005) return;
  const { x, y, R } = DIAL, rb = R - 98, f = needleAt(t), at = (th, r) => [x + r * Math.cos(th), y + r * Math.sin(th)];
  ctx.save(); ctx.globalAlpha = a;
  const plate = () => { ctx.beginPath(); ctx.arc(x, y, R, Math.PI, 2 * Math.PI); ctx.lineTo(x + R, y + 42); ctx.arcTo(x + R, y + 64, x + R - 22, y + 64, 22); ctx.lineTo(x - R + 22, y + 64); ctx.arcTo(x - R, y + 64, x - R, y + 42, 22); ctx.closePath(); };
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 8; ctx.fillStyle = C.paper; plate(); ctx.fill(); ctx.restore();
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; plate(); ctx.stroke();
  ctx.lineWidth = 38; ctx.lineCap = 'butt';
  for (const [f0, f1, col] of [[0.7, 1.0, ZONE.red], [1.0, 1.3, ZONE.amber], [1.3, 1.7, ZONE.green]]) { ctx.strokeStyle = col; ctx.beginPath(); ctx.arc(x, y, rb, ang(f0), ang(f1)); ctx.stroke(); }
  const hi = eOut(ramp(t, 41.7, 42.3));                            // what engineers ask for: 1.3 to 1.5
  if (hi > 0.01) {
    ctx.save(); ctx.globalAlpha = a * hi; ctx.strokeStyle = C.ink; ctx.lineWidth = 52; ctx.beginPath(); ctx.arc(x, y, rb, ang(1.3), ang(1.5)); ctx.stroke();
    ctx.strokeStyle = mix(ZONE.green, '#93D68E', 0.5 + 0.5 * Math.sin(S.amb * 5)); ctx.lineWidth = 40; ctx.beginPath(); ctx.arc(x, y, rb, ang(1.3) + 0.026, ang(1.5) - 0.026); ctx.stroke(); ctx.restore();
  }
  ctx.lineCap = 'round';
  for (let k = 0; k <= 10; k++) {                                  // ticks every 0.1, labels where it matters
    const fv = 0.7 + k / 10, th = ang(fv), major = k === 3 || k === 6 || k === 8;
    if (k === 3 || k === 6) { ctx.strokeStyle = C.paper; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(...at(th, rb - 20)); ctx.lineTo(...at(th, rb + 20)); ctx.stroke(); }
    if (k > 0 && k < 10) { ctx.strokeStyle = C.ink; ctx.lineWidth = major ? 5 : 3; ctx.beginPath(); ctx.moveTo(...at(th, rb + 25)); ctx.lineTo(...at(th, rb + (major ? 36 : 33))); ctx.stroke(); }
  }
  for (const [fv, lab] of [[1.0, '1.0'], [1.3, '1.3'], [1.5, '1.5']]) { const q = at(ang(fv), R - 31); drawRich(ctx, lab, q[0], q[1] + 12, 34, { font: 'TB', align: 'center' }); }
  drawRich(ctx, 'slides', x - R + 24, y + 42, 30, { font: 'TB', color: ZONE.red });
  drawRich(ctx, 'safe', x + R - 24, y + 42, 30, { font: 'TB', color: ZONE.green, align: 'right' });
  const th = ang(f) + 0.008 * Math.sin(S.amb * 9);
  ctx.strokeStyle = C.ink; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(...at(th + Math.PI, 26)); ctx.lineTo(...at(th, rb - 26)); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 20, 0, 6.2832); ctx.fill(); ctx.fillStyle = C.paper; ctx.beginPath(); ctx.arc(x, y, 7, 0, 6.2832); ctx.fill();
  drawRich(ctx, 'FACTOR OF SAFETY', x, y - R - 20, 26, { font: 'TB', color: C.soft, align: 'center', spacing: '4px' });
  ctx.restore();
  const rv = vis(t, 29.2, null);
  if (rv.a > 0.01) { const b = betaAt(t); pill(ctx, x, y + 120 + rv.dy * 0.4, `tan ${PHI}° ÷ tan ${b.toFixed(b % 1 > 0.04 && b % 1 < 0.96 ? 1 : 0)}° = <o>${fos(b).toFixed(2)}</o>`, 44, { font: 'TB', h: 74, alpha: rv.a }); }
}

// ---------- the model: a block on a plane ----------
function drawModel(ctx, t) {
  const p = eOut(ramp(t, 3.8, 4.5)) * (1 - eIn(ramp(t, 24.0, 24.6))); if (p < 0.002) return;
  ctx.fillStyle = `rgba(246,242,233,${0.6 * p})`; ctx.fillRect(0, 900, W, H - 900);
  const beta = betaM(t), b = beta * RAD, x0 = 205, x1 = 875, yb = 1238, K = 400;
  ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (1 - p) * 40);
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.3)'; ctx.shadowBlur = 44; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FCF9F2'; ctx.beginPath(); ctx.roundRect(150, 800, 780, 700, 44); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(150, 800, 780, 700, 44); ctx.stroke();
  // the plane
  ctx.fillStyle = '#EAD9AE'; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x0, yb); ctx.lineTo(x1, yb); ctx.lineTo(x1, yb - (x1 - x0) * Math.tan(b)); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = C.soft; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(x0, yb, 128, -b, 0); ctx.stroke();
  drawRich(ctx, '<m>β</m>', x0 + 172 * Math.cos(b / 2), yb - 172 * Math.sin(b / 2) + 13, 46, { align: 'center', color: C.soft });
  // the block, in the plane's own axes
  const along = 0.46 * (x1 - x0) / Math.cos(b), bw = 210, bh = 122, Ld = K * drive(beta) * eOut(ramp(t, 7.7, 8.5)), Lr = K * resist(beta) * eOut(ramp(t, 11.5, 12.4));
  ctx.save(); ctx.translate(x0 + along * Math.cos(b), yb - along * Math.sin(b)); ctx.rotate(-b);
  ctx.fillStyle = '#D9B988'; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-bw / 2, -bh - 2.5, bw, bh, 8); ctx.fill(); ctx.stroke();
  const rnd = mulberry32(3); ctx.fillStyle = 'rgba(130,96,48,0.3)';
  for (let k = 0; k < 46; k++) { ctx.beginPath(); ctx.arc(-bw / 2 + 12 + rnd() * (bw - 24), -bh + 10 + rnd() * (bh - 22), 1.4 + rnd() * 2, 0, 6.2832); ctx.fill(); }
  const out = { outline: 'rgba(255,253,248,0.95)', outlineW: 5, w: 13, head: 32 };
  const pu = 4 * Math.sin(S.amb * 3.2), pr = 4 * Math.sin(S.amb * 3.2 + 2.2);     // a slow tug, on the real clock
  if (Ld > 2) arrow(ctx, -bw / 2 - 12 - pu, -bh / 2, -bw / 2 - 12 - pu - Ld, -bh / 2, { ...out, color: C.ink });
  if (Lr > 2) arrow(ctx, bw / 2 + 12 + pr, -16, bw / 2 + 12 + pr + Lr, -16, { ...out, color: C.eff });
  ctx.restore();
  const cx = x0 + along * Math.cos(b) - (bh / 2 + 2) * Math.sin(b), cy = yb - along * Math.sin(b) - (bh / 2 + 2) * Math.cos(b);
  drawRich(ctx, 'weight <m>W</m>', cx, cy + 14, 38, { font: 'TB', align: 'center' });
  // what the two arrows are
  const d = vis(t, 8.6, null), r = vis(t, 12.5, null);
  if (d.a > 0.01) { arrow(ctx, 276, 1338, 216, 1338, { w: 11, head: 28, color: C.ink, alpha: d.a }); drawRich(ctx, 'driving = <m>W</m> sin <m>β</m>', 300, 1352, 40, { font: 'TB', alpha: d.a }); }
  if (r.a > 0.01) { arrow(ctx, 216, 1422, 276, 1422, { w: 11, head: 28, color: C.eff, alpha: r.a }); drawRich(ctx, '<o>resisting = <m>W</m> cos <m>β</m> tan <m>φ′</m></o>', 300, 1436, 40, { font: 'TB', alpha: r.a }); }
  ctx.restore();
}

// ---------- scenes ----------
function tagLine(ctx, t, tIn, tOut, col, text) {
  const v = vis(t, tIn, tOut); if (v.a < 0.005) return;
  if (col === 'o') arrow(ctx, 88, 506 + v.dy, 146, 506 + v.dy, { w: 9, head: 24, color: C.eff, alpha: v.a });
  else arrow(ctx, 146, 506 + v.dy, 88, 506 + v.dy, { w: 9, head: 24, color: C.ink, alpha: v.a });
  drawRich(ctx, col === 'o' ? `<o>${text}</o>` : text, 170, 524 + v.dy, 50, { font: 'TB', alpha: v.a });
}
function sceneHook(ctx, t) {
  headline(ctx, t, ['How close is this', 'slope to <o>sliding</o>?'], -0.8, 3.95, { size: 84, y: 352 });
}
function sceneModel(ctx, t) {
  drawModel(ctx, t);
  headline(ctx, t, ['Picture a block of soil', 'resting on a slope.'], 4.3, 7.2, { y: 338 });
  headline(ctx, t, ['Its weight pulls it', 'downhill.'], 7.25, 11.0, { y: 338 });
  tagLine(ctx, t, 8.6, 11.0, 'k', '= driving force');
  headline(ctx, t, ['Friction holds it back,', 'up to a limit.'], 11.05, 15.2, { y: 338 });
  tagLine(ctx, t, 12.5, 15.2, 'o', '= resisting force');
  headline(ctx, t, ['Factor of safety'], 15.25, 18.9, { y: 330, size: 64 });
  let v = vis(t, 15.37, 18.9);
  if (v.a > 0.005) drawRich(ctx, '<p>=  </p><o>resisting</o><p>  ÷  </p>driving', 80, 432 + v.dy, 84, { font: 'HD', alpha: v.a });
  headline(ctx, t, ['For dry sand, that is'], 18.95, 24.4, { y: 330, size: 64 });
  v = vis(t, 19.07, 24.4);
  if (v.a > 0.005) {
    const r = drawRich(ctx, '<o>tan </o><o><m>φ′</m></o><p>  ÷  </p>tan <m>β</m>', 80, 436 + v.dy, 92, { font: 'HD', alpha: v.a });
    const mid = (i, j) => r.x0 + (r.segs[i].x + r.segs[j].x + r.segs[j].w) / 2, c = vis(t, 19.45, 24.4);
    drawRich(ctx, 'friction angle', mid(0, 1), 500 + c.dy * 0.5, 30, { font: 'TS', color: C.eff, alpha: c.a, align: 'center' });
    drawRich(ctx, 'slope angle', mid(3, 4), 500 + c.dy * 0.5, 30, { font: 'TS', alpha: c.a, align: 'center' });
    const n = vis(t, 19.8, 24.4);
    drawRich(ctx, 'no water, <m>c′</m> = 0, long uniform slope', 80, 584 + n.dy * 0.5, 32, { font: 'TS', color: C.soft, alpha: n.a });
  }
}
function sceneExample(ctx, t) {
  const o = { y: 330, size: 68, lh: 82 };
  headline(ctx, t, ['Take a friction angle', 'of <o>32°</o>.'], 24.8, 27.6, o);
  headline(ctx, t, ['A 25° slope:', 'factor of safety <o>1.34</o>.'], 27.65, 32.6, o);
  headline(ctx, t, ['Steepen it to 30°:', 'it drops to <o>1.08</o>.'], 32.65, 36.6, o);
  headline(ctx, t, ['At 32° it reaches <o>1.00</o>.', 'The slope slides.'], 36.65, 41.0, o);
  headline(ctx, t, ['Engineers usually ask', 'for <o>1.3 to 1.5</o>.'], 41.05, null, o);
}

function draw(ctx, t) {
  const o = drawSlope(ctx, t); drawSite(ctx, t, o);
  gw.chip(ctx, t, 'FACTOR OF SAFETY');
  drawDial(ctx, t); sceneHook(ctx, t); sceneModel(ctx, t); sceneExample(ctx, t);
}

gw.run({ dir: __dirname, cuts: [0, 3.8, 15.25, 24.6, 32.65, 36.65, 45.0], init, draw,
  info: () => ({ phi_deg: PHI, tan_phi: +Math.tan(PHI * RAD).toFixed(5),
    slopes: [25, 30, 32].map(b => ({ beta_deg: b, tan_beta: +Math.tan(b * RAD).toFixed(5), driving_per_W: +drive(b).toFixed(4), resisting_per_W: +resist(b).toFixed(4), FoS: +fos(b).toFixed(4), shown: fos(b).toFixed(2) })) }) });
