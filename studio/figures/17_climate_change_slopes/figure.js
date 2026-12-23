'use strict';
// Concept figure: climate change and slopes. Qualitative, one number. Facts used (checked on the web, 23 Dec 2026):
//   near-surface air can hold about 7 % more water vapour for each 1 degC of warming (IPCC AR6 WGI, 2021: chapter 8 executive
//     summary, FAQ 8.2, FAQ 11.1), and at the global scale extreme daily precipitation events are projected to intensify by
//     about 7 % for each 1 degC of global warming (AR6 WGI SPM B.2.4); heavy precipitation has become more frequent and more
//     intense since the 1950s over most land with enough data (SPM A.3.2). The report is cited as "IPCC, 2021" (its own SPM).
//   an intense burst of rain can trigger widespread shallow landsliding once the ground is wet (USGS, "Rainfall and landslides
//     in southern California"); most rainfall-induced landslides are shallow and fast, and many turn into debris flows (USGS,
//     "Overview of rainfall-induced landslides"); where severe rain increases, more of them are expected (Gariano & Guzzetti,
//     "Landslides in a changing climate", Earth-Science Reviews 162, 227-252, 2016)
//   "Permafrost thaw and glacier retreat have decreased the stability of high-mountain slopes" (IPCC SROCC, SPM A.1.3, high
//     confidence); rock fall has become more frequent within zones of degrading permafrost, and glacier retreat has destabilised
//     the debris and rock slopes next to the ice (SROCC chapter 2, 2.3.2.1.1, both high confidence); ice-filled rock joints lose
//     shear strength as they warm (Davies, Hamza & Harris, Permafrost and Periglacial Processes 12, 137-144, 2001; Mamot et
//     al., The Cryosphere 12, 3333-3353, 2018; Pfluger et al., Earth Surface Dynamics 13, 41-70, 2025). How much a glacier
//     "supports" a rock wall is debated, so the figure says only that the walls lose strength and stability.
//   "A warmer climate will intensify very wet and very dry weather and climate events and seasons" (AR6 WGI SPM B.3.2);
//     clay soils crack as they dry, and the cracks let rain bypass the soil and infiltrate fast as preferential flow, which can
//     build pore pressure up quickly (Luo et al., Hydrology and Earth System Sciences 27, 783-808, 2023; Dijkstra & Dixon,
//     QJEGH 43(4), 371-385, 2010; Briggs et al., Transportation Geotechnics, 2023: more infiltration in an extreme rainfall
//     after a dry summer than after a wetter one). Connected cracks can also drain a slope, hence "can" on the figure.
//   not the same everywhere: the effect depends on the region and on the type of landslide (IPCC AR6 WGI SPM C.2.4: low
//     confidence in most regions in future changes of landslides), and where the climate turns drier some deep-seated slides
//     are expected to slow down (Gariano & Guzzetti 2016; Coe, Geology 40(4), 323-326, 2012); deep-seated movement "is usually
//     triggered by cumulative rainfall during long periods (weeks to years)" (USGS Fact Sheet 2005-3107), as the caption says
//   An independent review re-checked every claim on the figure and in the caption on the web on the same day.
//   The mountainside is an invented section: schematic, not to scale, nothing computed.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, heading, keep, scene, ground, surface, arrow, mulberry32, figure } = f;
const SKYH = 'rgba(236,242,246,0.92)', ROCKH = 'rgba(170,178,190,0.92)', FROZENH = 'rgba(206,218,236,0.92)', SOILH = 'rgba(218,196,152,0.92)', WHITE = 'rgba(255,253,248,0.95)';

// ---------- one mountainside: summit, rock wall, a cirque with its glacier, a steep soil-covered slope, the valley, a gentle clay slope ----------
const SY = 306, SH = 492, SB = SY + SH, X0 = MX, X1 = FW - MX;
const SUM = [196, 350], WALL = [296, 488], LIP = [440, 548], FOOT = [668, 716], VAL = [712, 718], END = [1010, 590];
const smooth = p => { p = Math.max(0, Math.min(1, p)); return p * p * (3 - 2 * p); };
const lin = (x, a, b) => a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]);
function T0(x) {                                                             // the ground before the slide
  if (x <= SUM[0]) return SUM[1] + (SUM[0] - x) * 0.95;
  if (x <= WALL[0]) return lin(x, SUM, WALL) + 9 * smooth((x - 204) / 5) * (1 - smooth((x - 223) / 6));     // with the niche the rock fall left
  if (x <= LIP[0]) { const s = (x - WALL[0]) / (LIP[0] - WALL[0]); return WALL[1] + (LIP[1] - WALL[1]) * s + 28 * Math.sin(Math.PI * s); }
  if (x <= FOOT[0]) return lin(x, LIP, FOOT);
  if (x <= VAL[0]) return lin(x, FOOT, VAL) + 11 * smooth((x - 676) / 6) * (1 - smooth((x - 700) / 6));      // the stream bed
  return lin(x, VAL, END);
}
const MANTLE = 34;                                                           // soil on the steep slope, measured vertically
const rock = x => (x <= LIP[0] ? T0(x) : x <= FOOT[0] ? T0(x) + MANTLE * smooth((x - LIP[0]) / 30) : FOOT[1] + MANTLE + (x - FOOT[0]) * 1.5);
const SC = [514, 574, 600];                                                  // the scar of the shallow slide: head, where it thins, where it ends
const scar = x => MANTLE * smooth((x - SC[0]) / 6) * (1 - smooth((x - SC[1]) / (SC[2] - SC[1])));
const G = x => T0(x) + scar(x);                                              // the ground now
const wallX = y => SUM[0] + (y - SUM[1]) * (WALL[0] - SUM[0]) / (WALL[1] - SUM[1]);
const bez = (A, Q, B) => t => [(1 - t) * (1 - t) * A[0] + 2 * t * (1 - t) * Q[0] + t * t * B[0], (1 - t) * (1 - t) * A[1] + 2 * t * (1 - t) * Q[1] + t * t * B[1]];
const ICE0 = bez([wallX(398), 398], [376, 418], [448, T0(448)]);             // the ice surface before
const ICE1 = bez([wallX(466), 466], [350, 488], [404, T0(404)]);             // and now: thinner, and its front further back
const CRACKS = [770, 820, 870, 920, 970];
const DEPTH = 68, slipD = x => DEPTH * smooth((x - 724) / 70);               // a potential slip surface under the clay slope
const D2 = [606, 572], D3 = [920, 568];                                      // where the discs of the slide and of the cracks sit

function disc(ctx, x, y, n) {
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.25)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3; ctx.fillStyle = C.eff; ctx.beginPath(); ctx.arc(x, y, 18, 0, 6.2832); ctx.fill(); ctx.restore();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y, 18, 0, 6.2832); ctx.stroke();
  text(ctx, String(n), x, y + 8, 23, { font: 'TB', color: '#fff', align: 'center' });
}
const trace = (ctx, fn, a, b, step = 4) => { for (let x = a; x < b; x += step) ctx.lineTo(x, fn(x)); ctx.lineTo(b, fn(b)); };
const curve = (ctx, bz, a = 0, b = 1) => { for (let i = 0; i <= 40; i++) ctx.lineTo(...bz(a + (b - a) * i / 40)); };
function conifer(ctx, x, h) {
  const y = G(x); ctx.strokeStyle = '#6B4A22'; ctx.lineWidth = 3.6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y + 2); ctx.lineTo(x, y - h * 0.4); ctx.stroke();
  [[0.18, 0.66, 0.36, C.grass2], [0.46, 1, 0.27, C.grass]].forEach(([a, b, w, col]) => { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x - h * w, y - h * a); ctx.lineTo(x, y - h * b); ctx.lineTo(x + h * w, y - h * a); ctx.closePath(); ctx.fill(); });
}

function mountain(ctx) {
  // heavy rain under the cloud
  const rr = mulberry32(17); ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(43,123,224,0.5)'; ctx.lineWidth = 3;
  for (let i = 0; i < 320; i++) {
    const x = 508 + rr() * 506, y = 388 + rr() * 330;
    if (y > G(x) - 26 || Math.hypot(x - 3 - D2[0], y + 9 - D2[1]) < 32 || Math.hypot(x - 3 - D3[0], y + 9 - D3[1]) < 32) continue;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 6, y + 19); ctx.stroke();
  }
  for (const [cx, cy, r] of [[530, 366, 30], [566, 350, 40], [620, 358, 38], [678, 344, 44], [738, 356, 38], [796, 346, 42], [854, 358, 36], [910, 346, 42], [968, 356, 38], [1010, 350, 36], [640, 376, 32], [770, 378, 32], [890, 378, 32]]) { ctx.fillStyle = '#AEBAC5'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.fill(); }
  // soil (the mantle on the steep slope, the valley, the clay slope), then rock on top of it
  ground(ctx, G, 420, X1, SB, { seed: 17, speckles: 1100 });
  ground(ctx, rock, X0, 700, SB, { seed: 18, c0: '#BCC2C8', c1: '#9AA1A8', speckles: 0 });
  ctx.save(); ctx.beginPath(); ctx.moveTo(X0, rock(X0)); trace(ctx, rock, X0, 700); ctx.lineTo(700, SB + 60); ctx.lineTo(X0, SB + 60); ctx.closePath(); ctx.clip();
  const pf = ctx.createRadialGradient(176, 404, 40, 176, 404, 236); pf.addColorStop(0, 'rgba(43,123,224,0.30)'); pf.addColorStop(0.55, 'rgba(43,123,224,0.20)'); pf.addColorStop(1, 'rgba(43,123,224,0)');
  ctx.fillStyle = pf; ctx.fillRect(X0, SY, 400, 340);                                                                                                                      // frozen rock
  const rj = mulberry32(5); ctx.strokeStyle = 'rgba(52,60,70,0.22)'; ctx.lineWidth = 2.2; ctx.lineCap = 'round';                                                           // joints
  for (let k = -4; k < 14; k++) { const x = 30 + k * 58 + rj() * 14; ctx.setLineDash([50 + rj() * 50, 14 + rj() * 12]); ctx.lineDashOffset = rj() * 60; ctx.beginPath(); ctx.moveTo(x, 320); ctx.lineTo(x + 190, 840); ctx.stroke(); }
  for (let k = 0; k < 10; k++) { const y = 380 + k * 52 + rj() * 14; ctx.setLineDash([60 + rj() * 60, 14 + rj() * 12]); ctx.lineDashOffset = rj() * 60; ctx.beginPath(); ctx.moveTo(50, y + 40); ctx.lineTo(740, y - 26); ctx.stroke(); }
  ctx.setLineDash([]); ctx.restore();
  // the glacier: what has gone, and what is left
  const a0 = ICE0(0), a1 = ICE1(0), s1 = ICE1(1), s0 = ICE0(1);
  ctx.beginPath(); ctx.moveTo(...a0); curve(ctx, ICE0); for (let x = s0[0]; x > s1[0]; x -= 4) ctx.lineTo(x, T0(x)); curve(ctx, ICE1, 1, 0); ctx.closePath(); ctx.fillStyle = 'rgba(120,176,232,0.13)'; ctx.fill();
  const gi = ctx.createLinearGradient(0, 462, 0, 556); gi.addColorStop(0, '#F3F8FC'); gi.addColorStop(1, '#CFE3F5');
  ctx.beginPath(); ctx.moveTo(...a1); curve(ctx, ICE1); for (let x = s1[0]; x > a1[0]; x -= 4) ctx.lineTo(x, T0(x)); ctx.closePath(); ctx.fillStyle = gi; ctx.fill();
  ctx.strokeStyle = 'rgba(21,83,182,0.35)'; ctx.lineWidth = 2; for (const t of [0.26, 0.44, 0.62, 0.8]) { const [x, y] = ICE1(t); ctx.beginPath(); ctx.moveTo(x, y + 2); ctx.lineTo(x - 4, y + 15); ctx.stroke(); }   // crevasses
  ctx.beginPath(); for (let x = 205; x <= 229; x += 1.5) ctx.lineTo(x, T0(x)); for (let x = 229; x >= 205; x -= 1.5) ctx.lineTo(x - 5, T0(x) + 6); ctx.closePath(); ctx.fillStyle = '#EAD9C2'; ctx.fill();   // the fresh face of the niche
  ctx.strokeStyle = '#3B444E'; ctx.lineWidth = 4.5; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(X0, T0(X0)); trace(ctx, T0, X0, LIP[0] + 6, 2); ctx.stroke();       // the rock outline
  ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(...a1); curve(ctx, ICE1); ctx.stroke();
  ctx.strokeStyle = C.water; ctx.lineWidth = 3.4; ctx.setLineDash([11, 8]); ctx.beginPath(); ctx.moveTo(...a0); curve(ctx, ICE0); ctx.stroke(); ctx.setLineDash([]);
  // the clay slope: water arriving at depth, a potential slip surface, the drying cracks
  ctx.save(); ctx.beginPath(); ctx.moveTo(724, G(724)); trace(ctx, G, 724, X1); ctx.lineTo(X1, SB); ctx.lineTo(724, SB); ctx.closePath(); ctx.clip();
  ctx.beginPath(); ctx.moveTo(744, G(744) + slipD(744) - 6); for (let x = 744; x <= X1; x += 6) ctx.lineTo(x, G(x) + slipD(x) - 24 * smooth((x - 744) / 40)); for (let x = X1; x >= 744; x -= 6) ctx.lineTo(x, G(x) + slipD(x) + 1); ctx.closePath(); ctx.fillStyle = 'rgba(104,170,246,0.55)'; ctx.fill();
  const rw = mulberry32(31); ctx.strokeStyle = 'rgba(21,83,182,0.6)'; ctx.lineWidth = 2.5; ctx.lineCap = 'round';
  for (let i = 0; i < 50; i++) { const x = 770 + rw() * 236, y = G(x) + slipD(x) - 20 + rw() * 15; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 10, y - 4.3); ctx.stroke(); }
  ctx.strokeStyle = 'rgba(84,64,31,0.95)'; ctx.lineWidth = 4.5; ctx.setLineDash([13, 9]); ctx.beginPath(); ctx.moveTo(724, G(724)); for (let x = 724; x <= X1; x += 5) ctx.lineTo(x, G(x) + slipD(x)); ctx.stroke(); ctx.setLineDash([]);
  ctx.restore();
  const rc = mulberry32(12);
  for (const x of CRACKS) { const y = G(x), d = 44 + rc() * 6, j = (rc() - 0.5) * 9; ctx.beginPath(); ctx.moveTo(x - 6.5, y - 1); ctx.lineTo(x - 2 + j * 0.5, y + d * 0.55); ctx.lineTo(x + j, y + d); ctx.lineTo(x + 2.5 + j * 0.5, y + d * 0.5); ctx.lineTo(x + 6.5, y - 1); ctx.closePath(); ctx.fillStyle = '#35280F'; ctx.fill(); }
  // the debris of the slide, on its way to the stream
  const L0 = 610, L1 = 677, top = x => G(x) - 25 * Math.pow(Math.sin(Math.PI * (x - L0) / (L1 - L0)), 0.55) - 2.5 * Math.sin((x - L0) / 4.5);
  ctx.beginPath(); ctx.moveTo(L0, G(L0)); for (let x = L0 + 2; x < L1; x += 3) ctx.lineTo(x, top(x)); for (let x = L1; x >= L0; x -= 4) ctx.lineTo(x, G(x)); ctx.closePath(); ctx.fillStyle = '#A27A47'; ctx.fill(); ctx.strokeStyle = '#54401F'; ctx.lineWidth = 3; ctx.lineJoin = 'round'; ctx.stroke();
  for (const [x, dy, r, c] of [[627, 10, 5.5, '#B4BCC4'], [642, 13, 4.5, '#C4CAD0'], [655, 12, 6.5, '#B4BCC4'], [668, 9, 4.5, '#C4CAD0']]) { ctx.fillStyle = c; ctx.strokeStyle = 'rgba(50,58,66,0.9)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, G(x) - dy, r, 0, 6.2832); ctx.fill(); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(677, 720); for (let x = 677; x <= 708; x += 2) ctx.lineTo(x, Math.max(720, T0(x))); ctx.lineTo(708, 720); ctx.closePath(); ctx.fillStyle = C.water; ctx.fill();   // the stream
  surface(ctx, G, LIP[0] + 4, X1, { seed: 17, bare: [[SC[0] - 4, 714]].concat(CRACKS.map(x => [x - 13, x + 13])) });
  ctx.beginPath(); ctx.moveTo(SC[0], T0(SC[0])); trace(ctx, T0, SC[0], SC[2]); for (let x = SC[2]; x >= SC[0]; x -= 3) ctx.lineTo(x, G(x)); ctx.closePath(); ctx.fillStyle = 'rgba(221,78,14,0.13)'; ctx.fill();   // the soil that slid away
  ctx.strokeStyle = C.eff; ctx.lineWidth = 3.2; ctx.setLineDash([9, 7]); ctx.beginPath(); ctx.moveTo(SC[0], T0(SC[0])); trace(ctx, T0, SC[0], SC[2]); ctx.stroke(); ctx.setLineDash([]);
  conifer(ctx, 474, 36); conifer(ctx, 498, 32);
  // rock fall: blocks on their way down from the niche high on the frozen wall, and on the ice
  for (const [x, y, s, a, k] of [[241, 380, 9, 0.5, 0.7], [262, 419, 8, 1.3, 1.2], [278, 445, 9, 0.2, 0.8], [308, 470, 8, 0.9, 1.1], [331, 483, 6, 0.3, 0.9]]) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = '#A9B0B7'; ctx.strokeStyle = '#3B444E'; ctx.lineWidth = 2.4; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(-s, -s * 0.5 * k); ctx.lineTo(-s * 0.1, -s); ctx.lineTo(s * 0.9, -s * 0.4 * k); ctx.lineTo(s, s * 0.5); ctx.lineTo(-s * 0.4, s * k * 0.9); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
  arrow(ctx, 270, 374, 308, 434, { w: 7, head: 20, color: C.eff, outline: WHITE, outlineW: 5 });
  arrow(ctx, 546, T0(546) - 40, 630, T0(630) - 40, { w: 8, head: 22, color: C.eff, outline: WHITE, outlineW: 5 });                                                        // the slide runs out
  for (const x of [CRACKS[0], CRACKS[2], CRACKS[4]]) arrow(ctx, x, G(x) - 44, x, G(x) + 16, { w: 6, head: 16, color: C.water, outline: WHITE, outlineW: 4 });             // rain into the cracks
}

figure({
  dir: __dirname, chip: 'CLIMATE AND SLOPES',
  title: ['Three ways a warmer climate', '<o>can destabilise slopes</o>'],
  draw(ctx) {
    scene(ctx, X0, SY, X1 - X0, SH, () => mountain(ctx));
    for (const [x, y] of [[241, 380], [262, 419], [278, 445], [308, 470], [331, 483], [274, 380], [284, 396], [294, 412], [304, 428]]) keep(ctx, x - 11, y - 11, 22, 22, 'the rock fall'); for (let x = 546; x <= 630; x += 14) keep(ctx, x - 9, T0(x) - 52, 18, 24, 'the slide arrow');
    disc(ctx, 310, 350, 1); disc(ctx, D2[0], D2[1], 2); disc(ctx, D3[0], D3[1], 3);
    text(ctx, '<b>glacier before</b>', 336, 410, 21, { font: 'TB', halo: SKYH, haloW: 6 });
    lines(ctx, ['thawing', 'permafrost'], 118, 458, 21, { font: 'TB', color: '#0E3C88', lh: 27, halo: FROZENH, haloW: 6 });
    const pl = [812, G(812) + slipD(812)]; ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(pl[0] + 5, 762); ctx.lineTo(pl[0], pl[1]); ctx.stroke(); ctx.beginPath(); ctx.arc(pl[0], pl[1], 4.5, 0, 6.2832); ctx.fill();
    text(ctx, 'potential slip surface', 764, 783, 21, { font: 'TB', halo: SOILH, haloW: 6 });
    text(ctx, 'clay slope', 890, 744, 21, { font: 'TB', halo: SOILH, haloW: 6 });
    text(ctx, 'not to scale', 84, SB - 16, 19, { color: '#323E4A', halo: ROCKH, haloW: 5 });

    // ---------- the three ways ----------
    const AY = SB + 18, AH = 206;
    [['Thawing peaks', ['<b>Permafrost</b> thaws and', '<b>glaciers</b> retreat. Rock', 'walls lose strength and', 'stability: <o>more rockfall</o>.']],
      ['Heavier rain', ['Rain comes in <b>heavier</b>', '<b>bursts</b>, which can set', 'off <o>shallow slides</o> and', '<o>debris flows</o>.']],
      ['Dry, then wet', ['Dry spells crack clay.', '<b>Heavy rain</b> then runs', 'down the cracks: <o>pore</o>', '<o>pressure can rise fast</o>.']]].forEach(([head, body], i) => {
      const x = MX + i * 320;
      card(ctx, x, AY, 300, AH); disc(ctx, x + 40, AY + 42, i + 1);
      text(ctx, head, x + 70, AY + 51, 26, { font: 'TB', maxWidth: 210 });
      lines(ctx, body, x + 26, AY + 96, 21, { lh: 28, maxWidth: 254 });
    });

    // ---------- one number, one caution ----------
    const BY = AY + AH + 18, BH = 1248 - BY, X2 = MX + 480;
    card(ctx, MX, BY, 460, BH); card(ctx, X2, BY, 460, BH);
    heading(ctx, 'WHY THE RAIN GETS HEAVIER', MX + 28, BY + 47);
    text(ctx, 'about <o>7% per °C</o>', MX + 28, BY + 107, 46, { font: 'HD', maxWidth: 404 });
    lines(ctx, ['more water vapour in warmer air', 'feeds heavier downpours (IPCC, 2021)'], MX + 28, BY + 143, 21, { color: C.soft, lh: 28, maxWidth: 404 });
    heading(ctx, 'NOT THE SAME EVERYWHERE', X2 + 28, BY + 47, { color: C.eff });
    lines(ctx, ['It depends on the region and the', 'type of landslide. Where the', 'climate turns drier overall, some', 'deep-seated slides may slow down.'], X2 + 28, BY + 88, 22, { lh: 30, maxWidth: 404 });
  },
});
