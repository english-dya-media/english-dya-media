// Clip 01 - Installing an inclinometer: a hillside that creeps, seen as a block with a cut face along the dip of the slope.
// A borehole is drilled through the slide into stable ground, a grooved casing is lowered and grouted in, a first survey is
// taken, and weeks later the casing has bent at the slip surface. World units are metres: x points downslope (to the right),
// y up, z towards the camera; the cut face is the plane z = 0 and the borehole is at x = 0 on it.
import * as K from '/lib/stage.js';
import * as M from '/lib/machines.js';
const { THREE, clamp, lerp, ramp, smooth, eOut, eIn, eInOut, RAD, rng, noise2, fbm, mat, box, cyl, group } = K;

export const FPS = 30, DURATION = 28.8;
const BETA = 16 * RAD, TAN = Math.tan(BETA), COS = Math.cos(BETA), SIN = Math.sin(BETA);   // the slope
const PAD = { x0: -4.4, x1: 5.0, z0: -9.5 };                       // the levelled drilling pad (y = 0) around the borehole
const HOLE = 11, SLIP = 6;                                         // depth of the borehole and of the slip surface at the borehole (m)
const MOVE_MM = 30, WEEKS = 6, EXAG = 15;                          // what the inclinometer will measure: 30 mm sideways in 6 weeks; drawn 15 times larger so that it shows
const D_MAX = EXAG * MOVE_MM / 1000 / COS;                         // movement along the slip surface as drawn (m): its horizontal part is EXAG x MOVE_MM
const LAYERS = { colluvium: SLIP, rock: 9 };                       // depth of the layer boundaries at the borehole (m): the colluvium slides on the clay

// ---------- the ground ----------
const trackX = z => -1.2 + 2.6 * Math.sin((z - PAD.z0) * 0.036);   // centre line of the access track
function hNat(x, z) {
  const far = smooth(ramp(-z, 22, 80));
  return -TAN * x + (0.3 + 1.7 * far) * fbm(x * 0.03 + 3.1, z * 0.03 - 1.7, 3) + 0.08 * fbm(x * 0.21, z * 0.21, 2) + 0.1 * Math.max(0, -z - 30);
}
const padW = (x, z) => Math.min(smooth(ramp(x, PAD.x0 - 2.8, PAD.x0)), 1 - smooth(ramp(x, PAD.x1, PAD.x1 + 3.4))) * (1 - smooth(ramp(-z, -PAD.z0, -PAD.z0 + 3.2)));
const trackW = (x, z) => (z > PAD.z0 + 2 ? 0 : 1 - smooth(ramp(Math.abs(x - trackX(z)), 1.7, 3.9)));
function ground(x, z) {
  let h = hNat(x, z); const tw = trackW(x, z); if (tw > 0) h = lerp(h, hNat(trackX(z), z), tw);
  return lerp(h, 0, padW(x, z));
}
const slipY = x => -SLIP - TAN * x;                                // the slip surface on the cut face

function makeTerrain() {
  const x0 = -42, x1 = 30, z0 = -72, z1 = 0, nx = 288, nz = 150, pos = [], col = [], uv = [], idx = [], c = new THREE.Color();   // 0.25 m columns: the same as the cut face
  const GL = new THREE.Color(0x74ad49), GD = new THREE.Color(0x4f8f39), DRY = new THREE.Color(0x9bb257), GRAVEL = new THREE.Color(0xc2b9a6), SOIL = new THREE.Color(0x9c7b56), RUT = new THREE.Color(0x7d6447);
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) {
    const x = lerp(x0, x1, i / nx), z = lerp(z0, z1, Math.pow(j / nz, 0.8)), y = ground(x, z);   // denser rows near the cut face
    pos.push(x, y, z); uv.push(x / 7, z / 7);
    c.copy(GD).lerp(GL, clamp(0.5 + 0.9 * fbm(x * 0.09, z * 0.09, 3))); c.lerp(DRY, 0.55 * smooth(ramp(fbm(x * 0.05 + 9, z * 0.05 + 4, 2), 0.05, 0.4)));
    const pw = padW(x, z), tw = trackW(x, z), dx = Math.abs(x - trackX(z));
    if (tw > 0) { c.lerp(SOIL, smooth(ramp(tw, 0.25, 0.75))); c.lerp(RUT, 0.7 * tw * Math.max(0, 1 - Math.abs(dx - 0.85) / 0.4)); }
    if (pw > 0) { c.lerp(SOIL, smooth(ramp(pw, 0.08, 0.45))); c.lerp(GRAVEL, smooth(ramp(pw, 0.5, 0.9))); }
    c.multiplyScalar(0.92 + 0.16 * noise2(x * 1.7, z * 1.7));
    col.push(c.r, c.g, c.b);
  }
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + 1, d = a + nx + 1, e = d + 1; idx.push(a, d, b, b, d, e); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  const rnd = rng(5), detail = K.canvasTexture(512, 512, (ctx, w, h) => K.speckle(ctx, w, h, '#f4f4f0', [['#ffffff', 2600, 1, 4, 0.5], ['#cfcfc4', 2600, 1, 5, 0.45], ['#b3b3a6', 500, 2, 7, 0.3]], rnd), { repeat: [1, 1] });
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, map: detail, roughness: 1 })); m.receiveShadow = true; m.castShadow = true;
  return m;
}

// The cut face, painted like a geological section: topsoil, colluvium with stones, clay, weathered rock. Layers dip with the slope.
const SEC = { x0: -12, x1: 12, y0: -31, y1: 6, k: 80 };            // what the painted texture covers, px per metre
const b1 = x => -TAN * x - LAYERS.colluvium;                        // the base of the colluvium is the slip surface: a plane
const b2 = x => -TAN * x - LAYERS.rock + 0.45 * Math.sin(x * 0.23 + 2) + 0.22 * Math.sin(x * 0.71);
function sectionTexture() {
  const w = (SEC.x1 - SEC.x0) * SEC.k, h = (SEC.y1 - SEC.y0) * SEC.k, X = x => (x - SEC.x0) * SEC.k, Y = y => (SEC.y1 - y) * SEC.k, rnd = rng(77), m = SEC.k, LX = SEC.x1 - SEC.x0, LY = SEC.y1 - SEC.y0;
  const rx = () => lerp(SEC.x0, SEC.x1, rnd()), ry = () => lerp(SEC.y0, SEC.y1, rnd());
  return K.canvasTexture(w, h, ctx => {
    const below = (f, colr) => { ctx.fillStyle = colr; ctx.beginPath(); ctx.moveTo(0, h); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(f(x))); ctx.lineTo(w, h); ctx.closePath(); ctx.fill(); };
    const blob = (x, y, a, b, rot) => { ctx.beginPath(); ctx.ellipse(X(x), Y(y), a * m, b * m, rot, 0, 6.2832); ctx.fill(); };
    ctx.fillStyle = '#b28d5f'; ctx.fillRect(0, 0, w, h);                                       // colluvium
    below(b1, '#8d927f'); below(b2, '#8b9098');                                                // clay, rock
    // colluvium: blotches and stones
    for (let i = 0; i < LX * LAYERS.colluvium * 9; i++) { const x = rx(), y = -TAN * x - 0.3 - rnd() * (LAYERS.colluvium - 0.2); if (y < b1(x) + 0.05) continue;
      ctx.globalAlpha = 0.1 + 0.12 * rnd(); ctx.fillStyle = rnd() < 0.5 ? '#c9a878' : '#946f47'; blob(x, y, 0.3 + 0.9 * rnd(), 0.12 + 0.3 * rnd(), BETA + (rnd() - 0.5) * 0.4); }
    ctx.lineWidth = 0.03 * m; ctx.strokeStyle = 'rgba(60,44,28,0.55)';
    for (let i = 0; i < LX * LAYERS.colluvium * 4.6; i++) { const x = rx(), y = -TAN * x - 0.5 - rnd() * (LAYERS.colluvium - 0.55); if (y < b1(x) + 0.15) continue;
      const r = 0.05 + 0.2 * rnd() * rnd(); ctx.globalAlpha = 0.9; ctx.fillStyle = ['#8a7a68', '#a39683', '#6f6557', '#bfb29c'][Math.floor(rnd() * 4)];
      ctx.beginPath(); ctx.ellipse(X(x), Y(y), r * (1 + rnd()) * m, r * m, rnd() * 3.14, 0, 6.2832); ctx.fill(); ctx.stroke(); }
    // clay: mottling and the usual short dashes, parallel to the dip
    for (let i = 0; i < LX * LY * 0.9; i++) { const x = rx(), y = ry(); if (y > b1(x) - 0.1 || y < b2(x) + 0.1) continue;
      ctx.globalAlpha = 0.08 + 0.1 * rnd(); ctx.fillStyle = rnd() < 0.5 ? '#a3a892' : '#74796a'; blob(x, y, 0.4 + 1.2 * rnd(), 0.12 + 0.25 * rnd(), BETA); }
    ctx.globalAlpha = 0.5; ctx.strokeStyle = '#4f5548'; ctx.lineWidth = 0.065 * m; ctx.lineCap = 'round';
    for (let i = 0; i < LX * LY * 1.1; i++) { const x = rx(), y = ry(); if (y > b1(x) - 0.25 || y < b2(x) + 0.25) continue;
      const l = (0.35 + 0.5 * rnd()) * m; ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(X(x) + l * COS, Y(y) + l * SIN); ctx.stroke(); }
    // rock: bedding that dips with the slope, steep joints, more broken and stained near its top
    ctx.lineCap = 'butt';
    for (let d = LAYERS.rock + 0.4; d < LY + 8; d += 0.55 + 0.9 * rnd()) { ctx.globalAlpha = 0.28 + 0.3 * rnd(); ctx.strokeStyle = '#4d535b'; ctx.lineWidth = (0.05 + 0.06 * rnd()) * m; ctx.beginPath();
      for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.25) { const y = -TAN * x - d + 0.16 * Math.sin(x * 0.6 + d) + 0.1 * noise2(x * 0.8, d * 3); if (y < b2(x) - 0.1) ctx.lineTo(X(x), Y(y)); else ctx.moveTo(X(x), Y(y)); } ctx.stroke(); }
    for (let i = 0; i < LX * 6; i++) { const x = rx(), y0 = b2(x) - 0.1 - rnd() * 20, len = 0.5 + 2.2 * rnd(), sl = (rnd() - 0.5) * 0.5 + 0.28;
      ctx.globalAlpha = 0.22 + 0.3 * rnd(); ctx.strokeStyle = '#4d535b'; ctx.lineWidth = (0.035 + 0.05 * rnd()) * m; ctx.beginPath(); ctx.moveTo(X(x), Y(y0)); ctx.lineTo(X(x + sl * len), Y(y0 - len)); ctx.stroke(); }
    for (let i = 0; i < LX * 13; i++) { const x = rx(), y = b2(x) - rnd() * rnd() * 3.2; ctx.globalAlpha = 0.1 + 0.12 * rnd(); ctx.fillStyle = '#9a8468'; blob(x, y, 0.3 + 0.9 * rnd(), 0.12 + 0.25 * rnd(), BETA); }
    // the layer boundaries
    ctx.globalAlpha = 0.55; ctx.strokeStyle = '#463623'; ctx.lineWidth = 0.09 * m;
    for (const f of [b1, b2]) { ctx.beginPath(); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(f(x))); ctx.stroke(); }
    // topsoil along the real surface (with the pad), gravel under the pad, a few roots
    const top = x => ground(x, 0);
    ctx.globalAlpha = 1; ctx.fillStyle = '#4b3a28'; ctx.beginPath(); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(top(x)) - 4);
    for (let x = SEC.x1; x >= SEC.x0 - 1e-6; x -= 0.125) ctx.lineTo(X(x), Y(top(x) - lerp(0.42 + 0.08 * Math.sin(x * 1.7), 0.1, smooth(ramp(padW(x, 0), 0.35, 0.75))))); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#b9b09e'; ctx.beginPath(); for (let x = PAD.x0 - 0.6; x <= PAD.x1 + 0.8; x += 0.125) ctx.lineTo(X(x), Y(top(x)) - 4);
    for (let x = PAD.x1 + 0.8; x >= PAD.x0 - 0.6; x -= 0.125) ctx.lineTo(X(x), Y(top(x) - 0.26 * smooth(ramp(padW(x, 0), 0.3, 0.8)))); ctx.closePath(); ctx.fill();
    for (let i = 0; i < 900; i++) { const x = lerp(PAD.x0 - 0.3, PAD.x1 + 0.4, rnd()), y = top(x) - 0.03 - 0.2 * rnd() * smooth(ramp(padW(x, 0), 0.3, 0.8)); if (padW(x, 0) < 0.45) continue;   // crushed stone
      ctx.globalAlpha = 0.75; ctx.fillStyle = ['#d8d2c4', '#a39b8a', '#8f8778', '#c9c2b2'][Math.floor(rnd() * 4)]; blob(x, y, 0.02 + 0.035 * rnd(), 0.015 + 0.02 * rnd(), rnd() * 3.14); }
    ctx.strokeStyle = '#3d2e1e'; ctx.lineCap = 'round';
    for (let i = 0; i < LX * 4; i++) { const x = rx(); if (padW(x, 0) > 0.3) continue; let px = X(x), py = Y(top(x) - 0.35); ctx.globalAlpha = 0.5; ctx.lineWidth = (0.035 + 0.035 * rnd()) * m; ctx.beginPath(); ctx.moveTo(px, py);
      for (let k = 0; k < 5; k++) { px += (rnd() - 0.5) * 0.4 * m; py += (0.15 + 0.3 * rnd()) * m; ctx.lineTo(px, py); } ctx.stroke(); }
    // darker with depth
    const gr = ctx.createLinearGradient(0, Y(1), 0, Y(-24)); gr.addColorStop(0, 'rgba(20,24,30,0)'); gr.addColorStop(1, 'rgba(20,24,30,0.3)'); ctx.globalAlpha = 1; ctx.fillStyle = gr; ctx.fillRect(0, 0, w, h);
  });
}
function faceStrip(top, bottom, tex, x0 = SEC.x0, x1 = SEC.x1, step = 0.25) {   // a piece of the cut face between two curves y(x)
  const pos = [], uv = [], idx = []; let n = 0;
  for (let x = x0; x <= x1 + 1e-6; x += step, n++) for (const y of [top(x), bottom(x)]) { pos.push(x, y, 0); uv.push((x - SEC.x0) / (SEC.x1 - SEC.x0), (y - SEC.y0) / (SEC.y1 - SEC.y0)); }
  for (let i = 0; i < n - 1; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: tex, roughness: 1 })); m.receiveShadow = true; return m;
}

// ---------- plants ----------
const PLANTS = {                                                   // [kind, x, z, scale, turn]: kinds 0-3 broadleaf, 4-6 spruce, 7 bent broadleaf
  trees: [[1, -10.4, -4.4, 0.74], [2, -8.9, -8.4, 0.62], [0, -12.6, -9.5, 0.9], [7, -7.4, -11.6, 0.6, 0], [7, -7.3, -4.9, 0.5, 0.1], [3, 8.0, -3.4, 0.5], [7, 4.4, -13.8, 0.62, -0.15], [2, 7.2, -15.6, 0.7], [5, 9.6, -9.4, 0.5], [6, -9.8, -13.6, 0.55]],
  bushes: [[-6.6, -3.4, 0.9], [-7.9, -5.6, 1.2], [-6.3, -8.1, 0.8], [6.9, -6.3, 0.9], [7.6, -4.6, 0.7], [5.9, -11.2, 1.0], [-5.6, -11.9, 0.9], [8.6, -1.9, 0.8], [-8.9, -3.3, 0.7]],
};
function makePlants(upper, grassK = 1) {
  const rnd = rng(2024), leafMat = K.foliageMaterial();
  const kinds = [
    [K.leafTree(11, { h: 9.5, crown: 3.3, green: 0x418b36 }), []], [K.leafTree(12, { h: 11, crown: 3.8, green: 0x4a9440 }), []], [K.leafTree(13, { h: 8, crown: 2.9, green: 0x5a9c3c }), []], [K.leafTree(14, { h: 10, crown: 3.4, green: 0x39803a }), []],
    [K.conifer(21, { h: 13 }), []], [K.conifer(22, { h: 15.5, green: 0x2a6338 }), []], [K.conifer(23, { h: 11, green: 0x34724a }), []],
    [K.leafTree(15, { h: 8.5, crown: 3.0, bend: 1.5, green: 0x4a9440 }), []], [K.bush(31), []], [K.bush(32, { r: 0.8, green: 0x5d9b45 }), []],
  ];
  const tint = () => new THREE.Color().setHSL(0.27 + 0.05 * (rnd() - 0.5), 0.12 * rnd(), 0.86 + 0.14 * rnd()).getHex();
  const clear = (x, z, r) => Math.hypot((x - 0.3) / (9.5 + r), (z + 4.5) / (10.5 + r)) < 1 || Math.abs(x - trackX(z)) < 4.2 + r && z < PAD.z0 + 3;
  const put = (k, x, z, s, extra = {}) => kinds[k][1].push({ x, y: ground(x, z) - 0.08, z, ry: rnd() * 6.28, s, sy: 0.9 + 0.25 * rnd(), color: tint(), ...extra });
  for (let gz = -48; gz < 0; gz += 4.1) for (let gx = -40; gx < 28; gx += 4.1) {
    const x = gx + rnd() * 4.1, z = gz + rnd() * 4.1; if (z > -3.2 || clear(x, z, 1.5)) continue;
    const forest = Math.max(smooth(ramp(-x, 10, 15)) * 0.9, smooth(ramp(-z, 21, 30)) * 0.92, smooth(ramp(x, 12, 17)) * 0.7, 0.04);
    if (rnd() > forest) continue;
    const con = noise2(x * 0.06 + 5, z * 0.06) > 0.12 || rnd() < 0.15;
    put(con ? 4 + Math.floor(rnd() * 3) : Math.floor(rnd() * 4), x, z, 0.85 + 0.4 * rnd());
  }
  // trees placed by hand around the clearing: young ones whose crowns stay in the picture; the bent ones lean downslope, as trees on creeping ground do
  for (const [k, x, z, s2, ry] of PLANTS.trees) put(k, x, z, s2, ry == null ? {} : { ry });
  for (const [x, z, s2] of PLANTS.bushes) put(8 + (Math.round(x * 7) & 1), x, z, s2);
  for (let i = 0; i < 90; i++) { const x = lerp(-30, 26, rnd()), z = -3 - 44 * rnd(); if (clear(x, z, 0.6)) continue; put(8 + (i % 2), x, z, 0.7 + 0.8 * rnd()); }
  for (const [geo, items] of kinds) if (items.length) upper.add(K.scatter(geo, leafMat, items));
  // grass
  const tufts = [], G1 = new THREE.Color(0x86bd4f), G2 = new THREE.Color(0x5c9c3d), DRY = new THREE.Color(0xb7c165), c = new THREE.Color();
  for (let i = 0; i < 125000 * grassK; i++) {
    const z = -32 * Math.pow(rnd(), 1.2), x = lerp(-13, 12, rnd()); if (padW(x, z) > 0.1 || trackW(x, z) > 0.3) continue;
    c.copy(G2).lerp(G1, rnd()).lerp(DRY, 0.6 * smooth(ramp(fbm(x * 0.05 + 9, z * 0.05 + 4, 2), 0.05, 0.4)) * rnd());
    tufts.push({ x, y: ground(x, z) - 0.02, z, ry: rnd() * 6.28, s: 0.9 + 1.2 * rnd(), color: c.getHex() });
  }
  const grassMat = K.foliageMaterial({ roughness: 1 });
  const grass = K.scatter(K.grassTuft(3), grassMat, tufts, { cast: false }); upper.add(grass);
  // stones
  const rocks = []; for (let i = 0; i < 46; i++) { const x = lerp(-13, 12, rnd()), z = -30 * rnd(); if (padW(x, z) > 0.02 || trackW(x, z) > 0.02) continue; rocks.push({ x, y: ground(x, z) + 0.02, z, ry: rnd() * 6.28, rx: rnd(), s: 0.12 + 0.26 * rnd() * rnd(), sy: 0.6, color: [0xa9a59c, 0x8f8c84, 0xbdb8ac][i % 3] }); }
  upper.add(K.scatter(new THREE.IcosahedronGeometry(1, 0), mat(0xffffff, { rough: 0.95, flat: true }), rocks));
  return { leafMat, grassMat, grass };
}

// ---------- the story (seconds) ----------
// 0-3 the slope | 3-8 drilling | 8-12.2 the casing | 12.2-16.2 grouting, the site is cleared (all in one day) | 16.2-20.2 the first survey |
// 20.2-24.2 weeks pass, the slope moves, three more surveys | 24.2-28.8 the profile
export const T = { drill: 3.0, casing: 8.0, grout: 12.2, survey: 16.2, weeks: 20.2, profile: 24.2, end: DURATION };
const ROD = 2.2, N_ROD = Math.round(HOLE / ROD), T_DRILL0 = 4.75, T_DRILL1 = 7.35;      // drilling: five 2.2 m rods
const SECTIONS = [3, 3, 3, 2.5], STICK = 0.5, T_CAS0 = 8.3, CYC = 0.75;   // casing: sections coupled on one by one; it ends 0.5 m above the ground
const T_GROUT0 = 12.75, T_GROUT1 = 15.0, T_CLEAR = 15.0;
const T_VAN = [16.95, 17.5], T_DOWN = [17.6, 18.1], T_UP = [18.2, 19.85];   // first survey, days after the grouting: the van arrives; probe to the bottom, then up, read every 0.5 m
const T_MOVE = [20.5, 23.95], VISIT = 0.5, VISITS = [1, 2, 3].map(k => T_MOVE[0] + k * (T_MOVE[1] - T_MOVE[0]) / 3 - VISIT);   // steady creep; each repeat survey ends at one, two, three thirds of it
const DAYS = [[0, 3], [3, 16.2], [16.2, 16.55], [16.55, 16.9], [16.9, 20.2], [20.2, 20.9], [20.9, 22.05], [22.05, 23.2], [23.2, DURATION + 4]];   // the sun crosses the sky once in each: staking out, the installation (one day), two days for the grout to set, the baseline, then the weeks

function drillAt(t) {                                              // depth of the auger tip (m), height of the rotary head above ground (m), spin
  const u = ramp(t, T_DRILL0, T_DRILL1) * N_ROD, k = Math.min(N_ROD - 1, Math.floor(u)), f = u - k;
  if (t < T_DRILL0) return { depth: 0, head: lerp(5.2, 3.9, smooth(ramp(t, T_DRILL0 - 0.35, T_DRILL0))), spin: 0 };
  if (t <= T_DRILL1) { const g = smooth(ramp(f, 0.12, 1)); return { depth: (k + g) * ROD, head: 3.9 - g * ROD, spin: t * 14 }; }
  const out = eInOut(ramp(t, T_DRILL1 + 0.1, T.casing - 0.1));     // the string is pulled out again
  return { depth: HOLE * (1 - out) - 0.4 * out, head: lerp(1.7, 5.2, out), spin: t * 14 * (1 - out) };
}
function casingAt(t) {                                             // y of the bottom of the casing string and of its top
  let yb = STICK, len = 0;
  for (let k = 0; k < SECTIONS.length; k++) {
    const u = (t - T_CAS0 - k * CYC) / CYC; if (u <= 0) break;
    len += SECTIONS[k]; yb -= SECTIONS[k] * eInOut(ramp(u, 0.4, 1));   // a section is coupled on top, then the string is lowered by its length
  }
  return { yb, top: yb + len, started: t > T_CAS0 };
}
const groutAt = t => lerp(-HOLE, -0.12, smooth(ramp(t, T_GROUT0, T_GROUT1)));
const moveAt = t => D_MAX * ramp(t, T_MOVE[0], T_MOVE[1]);
function probeAt(t) {                                              // depth of the probe (m) or null when it is not in the casing
  if (t >= T_DOWN[0] && t < T_UP[1] + 0.1) return t < T_DOWN[1] ? HOLE * eInOut(ramp(t, T_DOWN[0], T_DOWN[1])) : HOLE * (1 - ramp(t, T_UP[0], T_UP[1]));
  for (const v of VISITS) if (t >= v && t < v + VISIT) { const f = (t - v) / VISIT; return HOLE * (f < 0.35 ? eInOut(f / 0.35) : 1 - (f - 0.35) / 0.65); }
  return null;
}
const ZH = 0.9;                                                    // half-thickness of the band in which the casing bends (m)
const rides = y => smooth((y + SLIP + ZH) / (2 * ZH));             // how much of the movement a point of the borehole at height y takes part in (0 below the slip surface, 1 above)

export async function build({ scale = 1, ao = true, msaa = 0, aoScale = 0.5, shadow = 4096, grass = 1, cam = null } = {}) {
  const st = K.makeStage({ scale, ao, msaa, aoScale, shadow, fov: 17.6 }), { scene, camera } = st;
  for (const p of st.tilt) p.uniforms.top.value.set(0.74, 1.0);   // the top of the mast stays sharp
  st.fill.intensity = 0.6;                                         // the sides of the trees that face the camera are often in shade
  scene.fog = new THREE.Fog(0xcfdfee, 128, 330);
  const CAM = cam ? cam.split(',').map(Number) : [20, 30, 103.4, 1.2, -4.6];                        // yaw, pitch (degrees), distance, and the point looked at (x, y) on the cut face
  const target = new THREE.Vector3(CAM[3], CAM[4], 0), yaw = CAM[0] * RAD, pitch = CAM[1] * RAD, dist = CAM[2];
  camera.position.set(target.x + dist * Math.sin(yaw) * Math.cos(pitch), target.y + dist * Math.sin(pitch), target.z + dist * Math.cos(yaw) * Math.cos(pitch)); camera.lookAt(target); camera.updateMatrixWorld();

  const upper = new THREE.Group(); scene.add(upper);               // everything above the slip surface rides on this group
  upper.add(makeTerrain());
  const tex = sectionTexture();
  upper.add(faceStrip(x => ground(x, 0), slipY, tex));
  scene.add(faceStrip(slipY, () => SEC.y0, tex));
  const plants = makePlants(upper, grass); st.noAO.push(plants.grass);

  // ---- the pad: gravel, and what stands on it ----
  const rnd = rng(9);
  const gravel = K.canvasTexture(1024, 1024, (ctx, w, h) => {
    K.speckle(ctx, w, h, '#c4bcaa', [['#dcd6c8', 5200, 1.5, 4.5, 0.9], ['#a59d8c', 4200, 1.5, 5, 0.8], ['#8f8778', 1500, 2, 5, 0.6], ['#efe9dc', 1200, 1, 3, 0.8]], rnd);
    ctx.strokeStyle = 'rgba(95,84,66,0.33)'; ctx.lineWidth = 46; ctx.lineCap = 'round';                       // track marks
    for (const x of [0.33, 0.52]) { ctx.beginPath(); ctx.moveTo(w * x, 0); ctx.bezierCurveTo(w * x, h * 0.4, w * (x + 0.07), h * 0.6, w * (x + 0.08), h * 0.86); ctx.stroke(); }
    ctx.globalCompositeOperation = 'destination-in';                                                       // soft edges on three sides; the fourth is the cut face
    const fade = (x0, y0, x1, y1) => { const e = ctx.createLinearGradient(x0, y0, x1, y1); e.addColorStop(0, 'rgba(0,0,0,0)'); e.addColorStop(1, 'rgba(0,0,0,1)'); ctx.fillStyle = e; ctx.fillRect(0, 0, w, h); };
    fade(0, 0, w * 0.1, 0); fade(w, 0, w * 0.9, 0); fade(0, 0, 0, h * 0.12);
  });
  const padMesh = new THREE.Mesh(new THREE.PlaneGeometry(PAD.x1 - PAD.x0 + 1.6, -PAD.z0 + 1.4, 1, 1).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: gravel, roughness: 1, transparent: true }));
  padMesh.position.set((PAD.x0 + PAD.x1) / 2, 0.012, (PAD.z0 - 1.4) / 2); padMesh.receiveShadow = true; upper.add(padMesh);

  const site = new THREE.Group(); upper.add(site);
  const add = (o, x = 0, y = 0, z = 0, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; site.add(o); return o; };
  const rig = add(M.drillRig());
  const aug = M.auger(); scene.add(aug);
  const winch = cyl(0.02, 0.02, 1, 0x1f2326, 0, 0, 0.05); site.add(winch);
  const hang = cyl(0.15, 0.15, 1, 0xefe6cc, 0, 0, 0, { rough: 0.55 }); site.add(hang);
  const stick = add(cyl(0.15, 0.15, STICK, 0xefe6cc, 0, 0, 0, { rough: 0.55 }), 0, STICK / 2, 0);
  const lid = cyl(0.27, 0.27, 0.07, 0x2e3338, 0, 0.92, 0), opened = group(cyl(0.2, 0.2, 0.02, 0x15181b, 0, 0.895, 0), cyl(0.15, 0.15, 0.05, 0xefe6cc, 0, 0.915, 0), cyl(0.11, 0.11, 0.052, 0x15181b, 0, 0.917, 0));
  const cover = add(group(box(1.1, 0.14, 1.1, 0xc9ccd0, 0, 0.07, -0.25, { r: 0.03 }), cyl(0.24, 0.24, 0.78, 0xf2b01e, 0, 0.5, 0, { rough: 0.45 }), lid, opened));
  const lead = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[1.25, 0.74, -0.85], [0.9, 0.5, -0.62], [0.45, 0.62, -0.3], [0.05, 0.98, -0.03], [0, 0.9, 0]].map(p => new THREE.Vector3(...p))), 32, 0.024, 6), mat(0x16191c, { rough: 0.6 }));
  lead.castShadow = true; site.add(lead);                          // the cable from the reel to the top of the casing
  const spoil = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 10, 0, 6.2832, 0, 1.5708), mat(0x8a6a48, { rough: 1 })); spoil.castShadow = true; spoil.receiveShadow = true; add(spoil, 2.5, 0, -1.5);
  const flagPin = add(M.flag(), 0, 0, 0.05, 0.5);
  const truck = add(K.pickup({ cargo: group(...[0, 1, 2, 3, 4, 5].map(i => cyl(0.085, 0.085, 2.9, 0xefe6cc, -0.55 + (i % 3) * 0.26, 1.0 + Math.floor(i / 3) * 0.19, -1.2, { rx: Math.PI / 2, rough: 0.55 }))) }));
  const vanCar = add(K.van()), VAN = [2.5, -7.5];                  // where the survey van parks
  const plant = add(M.groutPlant(), 3.55, 0, -4.9, -0.25), tote = add(M.ibc(), 4.15, 0, -7.4, 0.2), sacks = add(M.bags(), 2.0, 0, -7.0, -0.15);
  const rackG = add(group(box(0.1, 0.55, 0.9, 0x2e3338, -4.0, 0.28, -2.35, { r: 0.02 }), box(0.1, 0.55, 0.9, 0x2e3338, -2.2, 0.28, -2.35, { r: 0.02 })));
  const rackPipes = SECTIONS.map((len, i) => { const m = cyl(0.15, 0.15, Math.min(len, 3), 0xefe6cc, -3.1, 0.7 + Math.floor(i / 3) * 0.3, -2.05 - (i % 3) * 0.32, { rz: Math.PI / 2, rough: 0.55 }); rackG.add(m); return m; });
  const hose = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[3.1, 0.55, -4.2], [2.7, 0.12, -3.3], [1.9, 0.08, -2.2], [1.5, 0.08, -1.2], [0.6, 0.1, -0.6], [0.0, 0.5, -0.34], [-0.2, 0.5, -0.1], [-0.2, 0.15, 0.03]].map(p => new THREE.Vector3(...p))), 48, 0.05, 8), mat(0x1e2226, { rough: 0.6 }));
  hose.castShadow = true; site.add(hose);
  const cones = [[-4.2, -0.5], [4.7, -0.5], [-4.2, -8.6], [4.8, -8.7]].map(([x, z]) => add(K.cone(0, 0), x, 0, z));
  const reelKit = add(M.reel(), 1.25, 0, -0.85, 0.4);
  const POLE = [2.9, -11.7]; { const pl = M.pole(6.6); pl.position.set(POLE[0], ground(...POLE) - 0.3, POLE[1]); pl.rotation.z = -8 * RAD; pl.rotation.y = 0.5; upper.add(pl); }
  const crew = { driller: K.worker(), a: K.worker(), b: K.worker({ vest: 0xd8e22a }), eng: K.worker({ vest: 0xd8e22a, helmet: 0xffffff, trousers: 0x3a3f45 }), tech: K.worker({ vest: 0xf26a1b, helmet: 0x2f6fd0 }), mate: K.worker({ vest: 0xd8e22a }) };
  for (const w of Object.values(crew)) site.add(w);

  // ---- in the cut face: the hole, the grout, the casing seen in section, the probe ----
  const strip = (w, color, z) => {                                   // a ribbon that follows the borehole as the ground moves
    const n = 80, pos = new Float32Array((n + 1) * 6), idx = []; for (let i = 0; i < n; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(idx);
    const clipLo = new THREE.Plane(new THREE.Vector3(0, 1, 0), 99), clipHi = new THREE.Plane(new THREE.Vector3(0, -1, 0), 99);
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color, roughness: 0.9, clippingPlanes: [clipLo, clipHi] })); m.frustumCulled = false; m.receiveShadow = true; scene.add(m);
    m.shape = (d, off = 0) => { for (let i = 0; i <= n; i++) { const y = -HOLE * (1 - i / n), k = rides(y), cx = k * d * COS + off, cy = y - k * d * SIN; pos.set([cx - w / 2, cy, z, cx + w / 2, cy, z], i * 6); } g.attributes.position.needsUpdate = true; g.computeVertexNormals(); };
    m.window = (lo, hi) => { clipLo.constant = -lo; clipHi.constant = hi; };      // only the part between two heights is drawn
    return m;
  };
  const sHole = strip(0.5, 0x3b302a, 0.012), sGrout = strip(0.5, 0x9da1a3, 0.018), sEdge = strip(0.3, 0x9c927a, 0.024), sCasing = strip(0.21, 0xf3ecd6, 0.03), sTremie = strip(0.05, 0x1e2226, 0.034);
  const probe = group(cyl(0.062, 0.062, 0.62, 0x1e4fa8, 0, 0, 0, { rough: 0.35, metal: 0.4 }), cyl(0.066, 0.066, 0.07, 0xc9ced3, 0, 0.3, 0, { metal: 0.6, rough: 0.3 }), cyl(0.066, 0.066, 0.07, 0xc9ced3, 0, -0.3, 0, { metal: 0.6, rough: 0.3 }),
    box(0.2, 0.05, 0.05, 0x23272b, 0, 0.2, 0.02, { r: 0.02 }), box(0.2, 0.05, 0.05, 0x23272b, 0, -0.2, 0.02, { r: 0.02 }));
  scene.add(probe); const cable = cyl(0.014, 0.014, 1, 0x16191c, 0, 0, 0); scene.add(cable);

  const tmp = new THREE.Vector3(), hashT = (i, n) => { const v = Math.sin(i * 127.1 + n * 311.7) * 43758.5453; return v - Math.floor(v); };
  const place = (w, x, z, ry, t, wobble = 0.22, kneel = false) => {    // a worker, shuffling a little as people do in a time-lapse
    const k = Math.floor(t * 4.2), j = w.id * 7.3; w.visible = true; w.position.set(x + (hashT(k, j) - 0.5) * wobble * 2, 0, z + (hashT(k, j + 3) - 0.5) * wobble * 2); w.rotation.y = ry + (hashT(k, j + 5) - 0.5) * 0.9; w.scale.y = kneel ? 0.74 : 1; };
  const drive = (o, t, t0, t1, z0, zEnd, xEnd, back = false, turned = false) => {      // along the access track onto the pad (or away again when back is set: reversing, or nose first if it has turned round)
    const p = back ? 1 - eIn(ramp(t, t0, t1)) : eOut(ramp(t, t0, t1)), z = lerp(z0, zEnd, p), x = lerp(trackX(z), xEnd, smooth(ramp(z, -17, zEnd - 0.5)));
    o.position.set(x, ground(x, Math.min(z, -1.5)), z); const dz = 0.4, x2 = lerp(trackX(z + dz), xEnd, smooth(ramp(z + dz, -17, zEnd - 0.5))); o.rotation.y = Math.atan2(x2 - x, dz) + (turned ? Math.PI : 0); o.visible = p > 0.001;
  };
  let S = {};
  function update(t) {
    // the sun crosses the sky once per stage; a short dusk separates the days
    const day = DAYS.find(([a, b]) => t >= a && t < b) || DAYS[DAYS.length - 1], p0 = (t - day[0]) / (day[1] - day[0]), p = day[0] === 0 ? lerp(0.32, 1, p0) : p0, dusk = Math.min(smooth(ramp(p0, 0, 0.3 / (day[1] - day[0]))), 1 - smooth(ramp(p0, 1 - 0.3 / (day[1] - day[0]), 1)));
    st.setSun(lerp(-58, -14, p) * RAD, (33 + 21 * Math.sin(Math.PI * Math.pow(p, 0.9))) * RAD, new THREE.Vector3(0, 0, -9), 31);
    const cloud = 1 - 0.2 * smooth(ramp(fbm(t * 0.8 + 7.3, 1.7, 2), -0.05, 0.3));                       // a cloud passes now and then
    const lightK = t < 0.25 ? 1 : lerp(0.2, 1, dusk); st.sun.intensity = 3.0 * lightK * cloud * (0.8 + 0.2 * Math.sin(Math.PI * p)); st.hemi.intensity = 1.55 * lerp(0.42, 1, lightK);
    st.sun.color.setHex(0xfff0d8).lerp(new THREE.Color(0xffb37a), 0.55 * (1 - Math.sin(Math.PI * p)) * (t < 0.25 ? 0.4 : 1));
    st.grade.uniforms.tint.value.set(lerp(0.72, 1, lightK), lerp(0.82, 1, lightK), lerp(1.08, 1, lightK));
    // the seasons turn a little while the weeks pass
    const fall = smooth(ramp(t, T.weeks + 0.3, T.profile - 0.4)); plants.leafMat.color.setRGB(1 + 0.16 * fall, 1 - 0.03 * fall, 1 - 0.34 * fall); plants.grassMat.color.setRGB(1 + 0.1 * fall, 1 - 0.02 * fall, 1 - 0.3 * fall);

    const d = moveAt(t); upper.position.set(d * COS, -d * SIN, 0);
    const since = t - (T.drill + 1.0), onSite = since >= 0 && t < T_CLEAR + 0.75, dr = drillAt(t), cs = casingAt(t), gl = groutAt(t);
    // the rig: arrives, raises its mast, drills, lowers the casing with its winch, leaves
    if (t < T_CLEAR + 0.35) drive(rig, t, T.drill + 0.05, T.drill + 1.0, -86, 0, 0); else drive(rig, t, T_CLEAR + 0.35, T_CLEAR + 1.15, -86, 0, 0, true);
    rig.visible = t > T.drill + 0.05 && t < T_CLEAR + 1.15;
    const up = t < T_CLEAR ? eInOut(ramp(t, T.drill + 1.0, T.drill + 1.6)) : 1 - eInOut(ramp(t, T_CLEAR, T_CLEAR + 0.33)); rig.mast.rotation.x = -80 * RAD * (1 - up);
    rig.head.position.y = (t < T.casing ? dr.head : 5.2) - rig.pivotY;
    aug.visible = t > T_DRILL0 - 0.4 && t < T.casing - 0.05 && up > 0.99; aug.position.set(0, -dr.depth, 0); aug.rotation.y = -dr.spin; aug.clip.constant = dr.head - 0.3;
    const dug = t < T_DRILL0 ? 0 : Math.max(...[0], t <= T_DRILL1 ? dr.depth : HOLE);
    spoil.visible = dug > 0.2 && t < T_CLEAR + 0.8; spoil.scale.set(0.35 + 0.55 * dug / HOLE, 0.12 + 0.3 * dug / HOLE, 0.35 + 0.5 * dug / HOLE);
    flagPin.visible = t < T.drill + 0.9;
    // the casing: above ground as pipe sections on the winch, below ground in section
    const lowering = cs.started && t < T_CAS0 + SECTIONS.length * CYC + 0.05, yTop = cs.top, y0 = Math.max(cs.yb, 0.02);
    hang.visible = lowering && yTop - y0 > 0.05; if (hang.visible) { hang.scale.y = yTop - y0; hang.position.set(0, (yTop + y0) / 2, 0); }
    winch.visible = lowering; if (lowering) { const yc = 6.75; winch.scale.y = Math.max(0.05, yc - yTop); winch.position.y = (yc + yTop) / 2; }
    stick.visible = !lowering && cs.started && t < T_CLEAR + 0.2; cover.visible = t >= T_CLEAR + 0.2;
    const used = cs.started ? Math.min(SECTIONS.length, Math.floor((t - T_CAS0) / CYC + 0.999)) : 0; rackPipes.forEach((m, i) => { m.visible = i >= used; });
    [plant, tote, sacks, rackG, ...cones].forEach((o, i) => { const dt = [0.15, 0.3, 0.45, 0.35, 0.1, 0.2, 0.5, 0.6][i]; o.visible = since >= dt && t < T_CLEAR + 0.72 - dt * 0.5; });
    plant.paddle.rotation.y = t >= T_GROUT0 - 0.3 && t < T_GROUT1 ? t * 16 : 0;
    hose.visible = t >= T_GROUT0 - 0.35 && t < T_GROUT1 + 0.15;
    // vehicles
    if (t < T_CLEAR + 0.5) drive(truck, t, T.drill + 0.35, T.drill + 1.25, -92, -5.5, -3.15); else drive(truck, t, T_CLEAR + 0.5, T_CLEAR + 1.2, -92, -5.5, -3.15, true, true);
    truck.visible = truck.visible && t < T_CLEAR + 1.2;
    const visit = VISITS.find((v, i) => t >= v - 0.12 && (t < v + VISIT + 0.12 || i === VISITS.length - 1)), surveying = (t >= T_VAN[1] && t < T_UP[1] + 0.25) || visit != null;
    if (t < T_UP[1] + 0.25) drive(vanCar, t, T_VAN[0], T_VAN[1], -92, VAN[1], VAN[0]); else if (t < VISITS[0] - 0.12) drive(vanCar, t, T_UP[1] + 0.25, T_UP[1] + 0.95, -92, VAN[1], VAN[0], true, true); else { vanCar.position.set(VAN[0], 0, VAN[1]); vanCar.rotation.y = 0.12; vanCar.visible = visit != null; }
    // people
    for (const w of Object.values(crew)) w.visible = false;
    if (onSite) {
      const cyc = cs.started ? Math.floor((t - T_CAS0) / CYC) : 0, atHole = lowering && ((t - T_CAS0) / CYC) % 1 > 0.3;
      place(crew.driller, -1.45, -1.35, 1.2, t, 0.1);
      if (t < T.casing) { if (since >= 0.15) place(crew.a, 1.45, -0.75, -1.9, t); if (since >= 0.45) place(crew.b, -2.95, -1.15, 0.4, t, 0.15); }
      else if (t < T.grout) { place(crew.a, atHole ? -0.85 : -2.6, atHole ? -0.45 : -1.25, atHole ? 1.4 : 2.4, t, 0.12); place(crew.b, atHole ? 0.85 : (cyc % 2 ? -3.4 : 0.9), atHole ? -0.45 : (cyc % 2 ? -1.3 : -0.9), -1.4, t, 0.12); }
      else { place(crew.a, 0.95, -0.7, -1.7, t, 0.12); place(crew.b, 2.55, -4.05, 1.2, t, 0.15); }
      if (since >= 0.3) place(crew.eng, 1.9, -3.1, -0.5, t, 0.3);
    }
    if (surveying) { place(crew.tech, 0.72, -0.42, -1.3, t, 0.05, true); place(crew.mate, -0.95, -0.95, 1.1, t, 0.1); }
    if (t < T.drill + 0.3) { place(crew.eng, 0.85, -0.75, -1.1, t, 0.07); place(crew.mate, -1.0, -1.25, 0.9, t, 0.12); }   // the spot is staked out
    reelKit.visible = lead.visible = opened.visible = surveying; if (surveying) lid.position.set(-0.42, 0.175, -0.52); else lid.position.set(0, 0.92, 0);
    // below ground
    const settled = t >= T_GROUT1;
    for (const s2 of [sHole, sGrout, sEdge, sCasing, sTremie]) s2.shape(d, s2 === sTremie ? -0.2 : 0);
    sHole.visible = dug > 0.01; sHole.window(-dug, 0.02);
    const inHole = cs.started && cs.yb < 0; sCasing.visible = sEdge.visible = inHole; sCasing.window(cs.yb, 1); sEdge.window(cs.yb, 1);
    sGrout.visible = t >= T_GROUT0; sGrout.window(-HOLE - 1, gl - d * SIN);
    sTremie.visible = t >= T_GROUT0 - 0.35 && t < T_GROUT1 + 0.15; sTremie.window(-HOLE + 0.25, 1);
    const pd = probeAt(t); probe.visible = cable.visible = pd != null;
    if (pd != null) { const y = -pd + 0.35, k = rides(y), px = k * d * COS, py = y - k * d * SIN, topY = STICK + 0.25 - d * SIN, topX = d * COS; probe.position.set(px, py, 0.075);
      cable.position.set((px + topX) / 2, (py + 0.3 + topY) / 2, 0.075); cable.scale.y = Math.max(0.05, topY - py - 0.3); cable.rotation.z = Math.atan2(-(topX - px), topY - py - 0.3); }
    S = { t, d, dug, casing: inHole ? Math.min(HOLE, -cs.yb) : 0, grout: t >= T_GROUT0 ? clamp((gl + HOLE) / HOLE) : 0, probe: pd, settled, fall, stage: t < T.drill ? 0 : t < T.casing ? 1 : t < T.grout ? 2 : t < T.survey ? 3 : t < T.weeks ? 4 : t < T.profile ? 5 : 6 };
  }
  const P = new THREE.Vector3();
  const project = (x, y, z) => { P.set(x, y, z).project(camera); return [+((P.x * 0.5 + 0.5) * 1080).toFixed(1), +((0.5 - P.y * 0.5) * 1920).toFixed(1)]; };
  const hole = y => { const k = rides(y), d = S.d || 0; return project(k * d * COS, y - k * d * SIN, 0.03); };   // a point of the borehole axis that was at height y
  return {
    duration: DURATION, fps: FPS, meta: { T, HOLE, SLIP, D_MAX, MOVE_MM, WEEKS, EXAG, LAYERS, ZH, VISIT, VISITS, T_VAN, T_UP, T_DOWN, T_MOVE, T_DRILL0, T_DRILL1, T_CAS0, CYC, SECTIONS, STICK, T_GROUT0, T_GROUT1, T_CLEAR, DAYS, beta: BETA / RAD },
    shot(t, q) { update(t); st.render(); return st.renderer.domElement.toDataURL('image/jpeg', q); },
    state(t) { update(t); return this.anchors(); },
    anchors() {
      const d = S.d || 0, up = (x, y, z) => project(x + d * COS, y - d * SIN, z);                          // a point that rides on the slide
      return { st: S, collar: hole(0), top: hole(STICK), bottom: hole(-HOLE), slip: project(0, -SLIP, 0.03), slipL: project(-11, slipY(-11), 0.03), slipR: project(11, slipY(11), 0.03),
        axis: [...Array(2 * HOLE + 1)].map((_, i) => hole(-i * 0.5)), fixed: [...Array(2 * HOLE + 1)].map((_, i) => project(0, -i * 0.5, 0.03)), probe: S.probe == null ? null : hole(-S.probe + 0.35),
        b1: [-7, 6].map(x => project(x, b1(x), 0)), b2: [-7, 6].map(x => project(x, b2(x), 0)), surf: [-7, 6].map(x => up(x, ground(x, 0), 0)),
        rig: up(0, 6.95, -0.1), rack: up(-3.1, 1.1, -2.2), plant: up(3.45, 2.1, -5.3), cover: up(0, 1.0, 0), van: up(VAN[0], 2.3, VAN[1]), reel: up(1.25, 0.8, -0.85), flag: up(0.1, 1.15, 0.05),
        pole: up(POLE[0] + 0.85, ground(...POLE) + 6.1, POLE[1]), crown: up(0, 7.0, 0),
        mPerPx: 1 / Math.hypot(project(1, 0, 0)[0] - project(0, 0, 0)[0], project(1, 0, 0)[1] - project(0, 0, 0)[1]), pxPerMDown: project(0, -1, 0)[1] - project(0, 0, 0)[1] };
    },
  };
}
