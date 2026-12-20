'use strict';
// Concept figure: the slope stabilisation toolbox. No numbers on the figure. Facts used (checked on the web, 20 Dec 2026):
//   a remedy works by reducing the driving forces or by increasing the resisting forces; factor of safety = resisting / driving
//     (Popescu & Sasahara, "Engineering measures for landslide disaster mitigation", with the IUGS WG/L list of remedial measures)
//   reshape: soil removed from the head lowers the driving force, a berm or fill on the toe adds resistance
//     (USGS Fact Sheet 2004-3072; Kansas Geological Survey PIC 13; FEMA P-2181 fact sheet 5.3)
//   position matters: "excavation of slope or its toe" and "loading of slope or its crest" are listed causes of landslides (USGS FS 2004-3072)
//   drain: surface and subsurface drains lower the water table and the pore pressure; drainage is the most widely used remedy
//     (Popescu & Sasahara; USDA NRCS "Landslides": one of the most common approaches)
//   support: walls, piles, anchors, soil nails; piles and the fixed length of anchors sit in stable ground below the slip surface
//     (KGS PIC 13; JICA guideline on ground anchors for landslides; FEMA P-2181)
//   surface: vegetation limits infiltration and erosion and roots reinforce shallow soil, with little effect on deep-seated slides
//     (Popescu & Sasahara; NRCS; FEMA P-2181); stone armour protects a toe against stream erosion (USGS lists toe erosion as a cause;
//     Minnesota Stormwater Manual on riprap)
//   most repairs combine two or more of these families (Popescu & Sasahara)
const f = require('../../lib/fig');
const { C, MX, card, text, lines, heading, ground, surface, arrow, mulberry32, figure } = f;

// each sketch is drawn in a 742 x 413 frame (the slope sits DY lower than its coordinates) and shown at 62 %, so the four panels share one slope
const VW = 742, VH = 395, DY = 18, PW = 460, K = PW / VW, PICH = Math.round((VH + DY) * K), CARDH = PICH + 112;
const gy = x => (x <= 130 ? 300 : x <= 510 ? 300 - 0.5 * (x - 130) : 110 - 0.04 * (x - 510));
const A = [545, gy(545)], B = [150, gy(150)], Q = [270, 400];                              // slip surface: head, toe, control point
const slip = t => [(1 - t) * (1 - t) * A[0] + 2 * t * (1 - t) * Q[0] + t * t * B[0], (1 - t) * (1 - t) * A[1] + 2 * t * (1 - t) * Q[1] + t * t * B[1]];
const SKY = 'rgba(240,244,246,0.92)', SOIL = 'rgba(222,198,150,0.92)', WHITE = 'rgba(255,253,248,0.95)', GREY = '#C9D3DC';

function disc(ctx, x, y, n) {
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.25)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3; ctx.fillStyle = C.eff; ctx.beginPath(); ctx.arc(x, y, 18, 0, 6.2832); ctx.fill(); ctx.restore();
  text(ctx, String(n), x, y + 8, 23, { font: 'TB', color: '#fff', align: 'center' });
}
function slipLine(ctx, t0 = 0, t1 = 1) {
  ctx.save(); ctx.strokeStyle = 'rgba(84,64,31,0.95)'; ctx.lineWidth = 6; ctx.setLineDash([17, 12]); ctx.beginPath();
  for (let i = 0; i <= 60; i++) { const [x, y] = slip(t0 + (t1 - t0) * i / 60); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
  ctx.stroke(); ctx.restore();
}
function mass(ctx, fn, t0 = 0) {                          // the soil above the slip surface, a little darker
  const x1 = slip(t0)[0]; ctx.beginPath(); ctx.moveTo(B[0], fn(B[0]));
  for (let x = B[0]; x < x1; x += 5) ctx.lineTo(x, fn(x));
  for (let i = 0; i <= 50; i++) { const [x, y] = slip(t0 + (1 - t0) * i / 50); ctx.lineTo(x, y); }
  ctx.closePath(); ctx.fillStyle = 'rgba(150,104,48,0.30)'; ctx.fill();
}
const path = (ctx, pts, close) => { ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); if (close) ctx.closePath(); };

// ---------- 1 reshape: soil off the head, a berm on the toe ----------
const BENCH = 175, XB = 130 + (300 - BENCH) / 0.5, XE = 518, XC = 660;                   // the new bench (XB to XE) and where the cut, at 1:2 like the slope, meets the old ground
const g1 = x => (x <= 30 ? 300 : x <= 90 ? 300 - 0.75 * (x - 30) : x <= 220 ? 255 : x <= XB ? gy(x) : x <= XE ? BENCH : x <= XC ? BENCH - (x - XE) * (BENCH - gy(XC)) / (XC - XE) : gy(x));
let T1 = 0; while (slip(T1)[1] < BENCH) T1 += 0.001;         // where the slip surface meets the new bench
function reshape(ctx) {
  ground(ctx, g1, 0, VW, VH, { seed: 21, speckles: 420 });
  mass(ctx, x => (x < 220 ? gy(x) : g1(x)), T1);
  path(ctx, [[30, 300], [90, 255], [220, 255], [130, 300]], true); ctx.fillStyle = 'rgba(221,78,14,0.34)'; ctx.fill();             // the berm: soil added
  const cut = () => { ctx.beginPath(); ctx.moveTo(XB, BENCH); for (let x = XB + 5; x <= XC; x += 5) ctx.lineTo(x, gy(x)); ctx.lineTo(XE, BENCH); ctx.closePath(); };
  cut(); ctx.fillStyle = 'rgba(221,78,14,0.10)'; ctx.fill();                                                                        // the soil taken away
  ctx.save(); cut(); ctx.clip(); ctx.strokeStyle = 'rgba(221,78,14,0.45)'; ctx.lineWidth = 3;
  for (let x = 300; x < 720; x += 17) { ctx.beginPath(); ctx.moveTo(x, 180); ctx.lineTo(x + 80, 100); ctx.stroke(); } ctx.restore();
  slipLine(ctx, T1, 1);
  ctx.strokeStyle = 'rgba(84,64,31,0.6)'; ctx.lineWidth = 3.5; ctx.setLineDash([9, 8]); path(ctx, [[134, 298], [220, 255]]); ctx.stroke();                  // the old ground under the berm
  ctx.strokeStyle = C.eff; ctx.lineWidth = 5; ctx.setLineDash([13, 10]); ctx.beginPath(); ctx.moveTo(XB, BENCH); for (let x = XB + 5; x <= XC; x += 5) ctx.lineTo(x, gy(x)); ctx.stroke(); ctx.setLineDash([]);   // the old ground line
  surface(ctx, g1, 0, VW, { seed: 21, bare: [[24, 226], [XB - 6, XC + 8]] });
  ctx.strokeStyle = C.eff; ctx.lineWidth = 7; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; path(ctx, [[30, 300], [90, 255], [220, 255]]); ctx.stroke();
  arrow(ctx, 500, 158, 500, 56, { w: 9, head: 26, color: C.eff, outline: WHITE, outlineW: 6 });
  arrow(ctx, 150, 172, 150, 243, { w: 9, head: 26, color: C.eff, outline: WHITE, outlineW: 6 });
}

// ---------- 2 drain: a lower water table ----------
const g2 = x => gy(x) + 20 * Math.max(0, Math.min(1, (x - 586) / 9, (646 - x) / 9));        // with a ditch behind the crest
const wt0 = x => 300 - 0.44 * Math.max(0, x - 130) + 0.0003 * Math.pow(Math.max(0, x - 130), 2), wt1 = x => 300 - 0.16 * Math.max(0, x - 130);
const DR = [[190, gy(190) + 3], [612, 232]];                                                // the drilled drain, rising gently into the slope
function drain(ctx) {
  ground(ctx, g2, 0, VW, VH, { seed: 22, speckles: 420 });
  mass(ctx, gy);
  ctx.save(); ctx.beginPath(); ctx.moveTo(0, g2(0)); for (let x = 0; x <= VW; x += 4) ctx.lineTo(x, g2(x)); ctx.lineTo(VW, VH); ctx.lineTo(0, VH); ctx.closePath(); ctx.clip();   // water, inside the ground only
  ctx.beginPath(); ctx.moveTo(0, wt1(0)); for (let x = 0; x <= VW; x += 6) ctx.lineTo(x, wt1(x)); ctx.lineTo(VW, VH); ctx.lineTo(0, VH); ctx.closePath(); ctx.fillStyle = 'rgba(43,123,224,0.11)'; ctx.fill();
  const r2 = mulberry32(42); ctx.strokeStyle = 'rgba(21,83,182,0.5)'; ctx.lineWidth = 3.2; ctx.lineCap = 'round';
  for (let i = 0; i < 230; i++) { const x = r2() * VW, y = 200 + r2() * 180; if (y < wt1(x) + 12 || (x > 336 && y > 296)) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 15, y); ctx.stroke(); }
  const line = (fn, dash) => { ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 5.5; ctx.setLineDash(dash); ctx.beginPath(); ctx.moveTo(132, fn(132)); for (let x = 132; x <= VW; x += 6) ctx.lineTo(x, fn(x)); ctx.stroke(); ctx.setLineDash([]); };
  line(wt0, [16, 12]); line(wt1, []);
  ctx.restore();
  slipLine(ctx);
  ctx.lineCap = 'butt'; ctx.strokeStyle = C.ink; ctx.lineWidth = 12; path(ctx, DR); ctx.stroke(); ctx.strokeStyle = '#DCEBFA'; ctx.lineWidth = 5.5; path(ctx, [[DR[0][0] - 1, DR[0][1]], DR[1]]); ctx.stroke();
  surface(ctx, g2, 0, VW, { seed: 22, bare: [[578, 654]] });
  path(ctx, [[590, gy(590) + 6], [596, gy(596) + 17], [636, gy(636) + 17], [642, gy(642) + 6]], true); ctx.fillStyle = C.water; ctx.fill();                  // water in the ditch
  ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; path(ctx, [[586, gy(586)], [595, gy(595) + 20], [637, gy(637) + 20], [646, gy(646)]]); ctx.stroke();
  ctx.fillStyle = C.water; for (const [x, y, r] of [[177, 263, 7], [160, 272, 6.5], [143, 281, 6]]) { ctx.beginPath(); ctx.moveTo(x, y - r * 2); ctx.quadraticCurveTo(x + r * 1.5, y, x, y + r); ctx.quadraticCurveTo(x - r * 1.5, y, x, y - r * 2); ctx.fill(); }   // the drain runs
  arrow(ctx, 668, wt0(668) + 9, 668, wt1(668) - 9, { w: 9, head: 24, color: C.waterDeep, outline: WHITE, outlineW: 5 });
}

// ---------- 3 support: a wall, piles and anchors that reach stable ground ----------
const g3 = x => (x < 136 ? 300 : x <= 230 ? 250 : gy(x));                                   // a wall at the toe with level backfill behind it
const ANG = 25 * Math.PI / 180, HEADS = [400, 455];
function support(ctx) {
  ground(ctx, g3, 0, VW, VH, { seed: 23, speckles: 420 });
  mass(ctx, g3);
  slipLine(ctx);
  surface(ctx, g3, 0, VW, { seed: 23, bare: [[100, 160]] });
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (const hx of HEADS) {                                                                  // anchors: free length through the slide, fixed length beyond the slip surface
    const hy = gy(hx), p = s => [hx + Math.cos(ANG) * s, hy + Math.sin(ANG) * s];
    ctx.strokeStyle = C.ink; ctx.lineWidth = 5; path(ctx, [p(0), p(132)]); ctx.stroke();
    ctx.strokeStyle = C.ink; ctx.lineWidth = 17; path(ctx, [p(134), p(228)]); ctx.stroke(); ctx.strokeStyle = C.eff; ctx.lineWidth = 10; path(ctx, [p(134), p(228)]); ctx.stroke();
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(ANG); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(-9, -17, 10, 34, 3); ctx.fill(); ctx.restore();
  }
  ctx.fillStyle = GREY; ctx.strokeStyle = C.ink; ctx.lineWidth = 5;
  ctx.beginPath(); ctx.rect(322, gy(331) - 9, 18, 378 - gy(331) + 9); ctx.fill(); ctx.stroke();                                                               // a pile
  path(ctx, [[122, 243], [146, 243], [154, 326], [106, 326]], true); ctx.fill(); ctx.stroke();                                                                 // the wall
}

// ---------- 4 protect the surface: plants on the slope, stone on the toe ----------
const g4 = x => (x <= 100 ? 338 : x <= 170 ? 338 - (x - 100) * (338 - gy(170)) / 70 : gy(x));   // a stream at the toe
const smooth = p => { p = Math.max(0, Math.min(1, p)); return p * p * (3 - 2 * p); };
const shallow = x => gy(x) + 44 * smooth((x - 228) / 60) * smooth((566 - x) / 60);          // a shallow slip surface, in the root zone
function tree(ctx, x, s = 1) {
  const y = gy(x); ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.lineCap = 'round';
  ctx.strokeStyle = '#6B4A22'; ctx.lineWidth = 4.5;                                           // roots
  for (const [ex, ey, cx, cy] of [[-52, 40, -30, 10], [-26, 64, -18, 28], [4, 72, 6, 30], [30, 60, 20, 26], [54, 34, 34, 8]]) { ctx.beginPath(); ctx.moveTo(0, 2); ctx.quadraticCurveTo(cx, cy, ex, ey); ctx.stroke(); }
  ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, 4); ctx.lineTo(0, -50); ctx.stroke();                                                                     // trunk
  for (const [cx, cy, r, col] of [[-22, -62, 25, C.grass2], [22, -62, 25, C.grass2], [0, -84, 33, C.grass], [-8, -66, 20, C.grass]]) { ctx.fillStyle = col; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.fill(); }
  ctx.restore();
}
function protect(ctx) {
  const rr = mulberry32(44); ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(43,123,224,0.5)'; ctx.lineWidth = 4;                                                // rain
  for (let i = 0; i < 46; i++) { const x = 20 + rr() * 700, y = 14 + rr() * 250; if (y > g4(x) - 40 || (x < 236 && y > 150 && y < 250)) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 7, y + 22); ctx.stroke(); }
  ground(ctx, g4, 0, VW, VH, { seed: 24, speckles: 420 });
  path(ctx, [[0, 314], [129, 314], [100, 338], [0, 338]], true); ctx.fillStyle = 'rgba(43,123,224,0.62)'; ctx.fill();                                           // the stream
  ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 4; path(ctx, [[0, 314], [126, 314]]); ctx.stroke();
  ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 3; for (const [x, y, l] of [[18, 324, 26], [62, 329, 20]]) { path(ctx, [[x, y], [x + l, y]]); ctx.stroke(); }
  ctx.strokeStyle = 'rgba(84,64,31,0.95)'; ctx.lineWidth = 5; ctx.setLineDash([14, 10]); ctx.beginPath(); for (let x = 228; x <= 566; x += 4) (x === 228 ? ctx.moveTo(x, shallow(x)) : ctx.lineTo(x, shallow(x))); ctx.stroke(); ctx.setLineDash([]);
  surface(ctx, g4, 0, VW, { seed: 24, bare: [[0, 232]] });
  for (const [x, s] of [[292, 0.78], [382, 0.84], [472, 0.8], [640, 0.8]]) tree(ctx, x, s);
  const rs = mulberry32(8);                                                                   // stone armour along the bank
  for (let x = 88; x <= 222; x += 15.5) { const y = g4(x) - 4 + (rs() - 0.5) * 4; ctx.save(); ctx.translate(x, y); ctx.rotate((rs() - 0.5) * 0.9); ctx.fillStyle = rs() < 0.5 ? '#B4BCC4' : '#A3ABB3'; ctx.strokeStyle = 'rgba(50,58,66,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(0, 0, 12 + rs() * 4, 8.5 + rs() * 3, 0, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.restore(); }
}

function panel(ctx, px, py, n, title, sub, draw, labels) {
  card(ctx, px, py, PW, CARDH);
  ctx.save(); ctx.beginPath(); ctx.roundRect(px, py, PW, PICH, [22, 22, 0, 0]); ctx.clip();
  const g = ctx.createLinearGradient(0, py, 0, py + PICH); g.addColorStop(0, '#E3EEF6'); g.addColorStop(1, '#F6F2EA'); ctx.fillStyle = g; ctx.fillRect(px, py, PW, PICH);
  ctx.translate(px, py); ctx.scale(K, K); ctx.translate(0, DY); draw(ctx); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.22)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(px, py + PICH); ctx.lineTo(px + PW, py + PICH); ctx.stroke();
  const P = (vx, vy) => [px + vx * K, py + (vy + DY) * K];
  labels({
    P,
    lab: (s, vx, vy, o = {}) => text(ctx, s, ...P(vx, vy), 20, Object.assign({ font: 'TB', halo: SKY, haloW: 6 }, o)),
    lead: (a, b) => { const p = P(...a), q = P(...b); ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(...p); ctx.lineTo(...q); ctx.stroke(); ctx.beginPath(); ctx.arc(q[0], q[1], 4.5, 0, 6.2832); ctx.fill(); },
  });
  disc(ctx, px + 44, py + PICH + 40, n);
  text(ctx, title, px + 76, py + PICH + 50, 28, { font: 'TB' });
  text(ctx, sub, px + 26, py + PICH + 88, 21, { color: C.soft, maxWidth: PW - 52 });
}

figure({
  dir: __dirname, chip: 'STABILISING SLOPES',
  title: ['The slope stabilisation toolbox:', '<o>four ways</o> to stop a slide'],
  draw(ctx) {
    const X1 = MX, X2 = MX + 480, Y1 = 306, Y2 = Y1 + CARDH + 20;
    panel(ctx, X1, Y1, 1, 'Reshape', 'less weight driving, more resisting', reshape, ({ lab, lead }) => {
      lab('<o>soil removed</o>', 478, 70, { align: 'right' }); lab('<o>berm added</o>', 28, 156);
      lab('slip surface', 430, 352, { halo: SOIL, haloW: 7 }); lead([424, 340], slip(0.5));
    });
    panel(ctx, X2, Y1, 2, 'Drain', 'lower pore pressure, more strength', drain, ({ P, lab, lead }) => {
      lab('ditch', 566, 62); lab('drilled drain', 26, 214); lead([192, 226], [240, 268]);
      const a = lab('<b>water table before</b>', 722, 332, { align: 'right', halo: SOIL, haloW: 7 }), [, ya] = P(0, 332), [, yb] = P(0, 374);
      lab('<b>after</b>', (a.x0 - X2) / K, 374, { halo: SOIL, haloW: 7 });
      ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3.5; ctx.setLineDash([9, 7]); ctx.beginPath(); ctx.moveTo(a.x0 - 52, ya - 7); ctx.lineTo(a.x0 - 10, ya - 7); ctx.stroke(); ctx.setLineDash([]); ctx.beginPath(); ctx.moveTo(a.x0 - 52, yb - 7); ctx.lineTo(a.x0 - 10, yb - 7); ctx.stroke();
    });
    panel(ctx, X1, Y2, 3, 'Support', 'adds force that resists the slide', support, ({ lab }) => {
      lab('wall', 30, 232); lab('pile', 262, 176); lab('anchors', 318, 112); lab('stable ground', 470, 350, { halo: SOIL, haloW: 7 });
    });
    panel(ctx, X2, Y2, 4, 'Protect the surface', 'limits erosion and shallow slides', protect, ({ lab, lead }) => {
      lab('rock armour', 24, 222); lead([118, 234], [150, 290]); lab('roots bind the top layer', 722, 330, { align: 'right', halo: SOIL, haloW: 7 }); lead([508, 298], [493, 166]);
    });
    // ---------- what they share, and three things to know ----------
    const Y3 = Y2 + CARDH + 20, H3 = 1248 - Y3;
    card(ctx, X1, Y3, PW, H3); card(ctx, X2, Y3, PW, H3);
    heading(ctx, 'THE FACTOR OF SAFETY', X1 + 26, Y3 + 39);
    text(ctx, 'FS<p> = </p>resisting<p> / </p><o>driving</o>', X1 + 26, Y3 + 84, 34, { font: 'TB', maxWidth: PW - 52 });
    lines(ctx, ['All four lower what drives the slide,', 'or raise what resists it.'], X1 + 26, Y3 + 121, 21, { color: C.soft, lh: 27, maxWidth: PW - 52 });
    heading(ctx, 'GOOD TO KNOW', X2 + 26, Y3 + 39);
    ['Drainage is used most often.', 'Never cut the toe or load the head.', 'Plants hold only shallow soil.'].forEach((t, i) => {
      const y = Y3 + 76 + i * 32; ctx.fillStyle = C.eff; ctx.beginPath(); ctx.arc(X2 + 32, y - 8, 5, 0, 6.2832); ctx.fill();
      text(ctx, t, X2 + 48, y, 23, { maxWidth: PW - 74 });
    });
  },
});
