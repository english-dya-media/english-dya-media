// Clip 02 - Standard penetration test, a narrated lesson: a drill rig over a borehole in a flat field, seen as a block with a
// cut face through the borehole. A 63.5 kg hammer falls 760 mm onto the rods, each blow drives the split-spoon sampler a
// little further into the sand below the borehole, and the blows are counted for three steps of 150 mm.
// World units are metres: x to the right, y up, z towards the camera; the cut face is the plane z = 0, the borehole at x = 0.
// Every time comes from build/timing.json (the narration), so the picture follows the voice.
import * as K from '/lib/stage.js';
import * as M from '/lib/machines.js';
const { THREE, clamp, lerp, ramp, smooth, eOut, eIn, eInOut, RAD, rng, noise2, fbm, mat, box, cyl, group } = K;

export const FPS = 30;
// ---------- the test (ASTM D1586, ISO 22476-3): the picture and the 2D layer both read these ----------
const HAMMER_KG = 63.5, DROP = 0.76, STEP = 0.15, BLOWS = [4, 7, 9], DEPTH = 4.5;   // hammer, its fall (m), one counted step (m), blows in each step, depth of the test (m)
const CLASSES = [['very loose', 0, 4], ['loose', 4, 10], ['medium dense', 10, 30], ['dense', 30, 50], ['very dense', 50, 70]];   // sand, by N (Terzaghi and Peck); the last class has no upper end
const LOG = [[1.5, 6], [3.0, 11]];                                 // the tests already done higher up in this borehole: depth (m), N (example values)
const BEAT = 0.5, HIT = 0.42;                                      // one blow every half second; the hammer lands 0.42 s into its beat
const PAD = { x0: -3.4, x1: 7.2, z0: -9.0 }, CLAY = 1.4;           // the working pad; the base of the clay (m), sand below

// ---------- the ground: a flat field ----------
const trackX = z => 2.0 + 1.6 * Math.sin((z - PAD.z0) * 0.05);
const hNat = (x, z) => 0.22 * fbm(x * 0.05 + 3.1, z * 0.05 - 1.7, 3) + 0.06 * fbm(x * 0.21, z * 0.21, 2) + 0.05 * Math.max(0, -z - 16);
const padW = (x, z) => Math.min(smooth(ramp(x, PAD.x0 - 2.2, PAD.x0)), 1 - smooth(ramp(x, PAD.x1, PAD.x1 + 2.6))) * (1 - smooth(ramp(-z, -PAD.z0, -PAD.z0 + 2.8)));
const trackW = (x, z) => (z > PAD.z0 + 2 ? 0 : 1 - smooth(ramp(Math.abs(x - trackX(z)), 1.7, 3.6)));
function ground(x, z) { let h = hNat(x, z); const tw = trackW(x, z); if (tw > 0) h = lerp(h, hNat(trackX(z), z), tw); return lerp(h, 0, padW(x, z)); }

function makeTerrain() {
  const x0 = -24, x1 = 30, z0 = -60, z1 = 0, nx = 216, nz = 130, pos = [], col = [], uv = [], idx = [], c = new THREE.Color();   // 0.25 m columns: the same as the cut face
  const GL = new THREE.Color(0x74ad49), GD = new THREE.Color(0x4f8f39), DRY = new THREE.Color(0x9bb257), GRAVEL = new THREE.Color(0xc2b9a6), SOIL = new THREE.Color(0x9c7b56), RUT = new THREE.Color(0x7d6447);
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) {
    const x = lerp(x0, x1, i / nx), z = lerp(z0, z1, Math.pow(j / nz, 0.8)), y = ground(x, z);
    pos.push(x, y, z); uv.push(x / 7, z / 7);
    c.copy(GD).lerp(GL, clamp(0.5 + 0.9 * fbm(x * 0.09, z * 0.09, 3))); c.lerp(DRY, 0.55 * smooth(ramp(fbm(x * 0.05 + 9, z * 0.05 + 4, 2), 0.05, 0.4)));
    const pw = padW(x, z), tw = trackW(x, z), dx = Math.abs(x - trackX(z));
    if (tw > 0) { c.lerp(SOIL, smooth(ramp(tw, 0.25, 0.75))); c.lerp(RUT, 0.7 * tw * Math.max(0, 1 - Math.abs(dx - 0.85) / 0.4)); }
    if (pw > 0) { c.lerp(SOIL, smooth(ramp(pw, 0.08, 0.45))); c.lerp(GRAVEL, smooth(ramp(pw, 0.5, 0.9))); }
    c.multiplyScalar(0.92 + 0.16 * noise2(x * 1.7, z * 1.7)); col.push(c.r, c.g, c.b);
  }
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + 1, d = a + nx + 1, e = d + 1; idx.push(a, d, b, b, d, e); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  const rnd = rng(5), detail = K.canvasTexture(512, 512, (ctx, w, h) => K.speckle(ctx, w, h, '#f4f4f0', [['#ffffff', 2600, 1, 4, 0.5], ['#cfcfc4', 2600, 1, 5, 0.45], ['#b3b3a6', 500, 2, 7, 0.3]], rnd), { repeat: [1, 1] });
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, map: detail, roughness: 1 })); m.receiveShadow = true; m.castShadow = true; return m;
}

// The cut face, painted like a geological section: topsoil, a stiff clay with its dashes, then sand with its stipple.
const SEC = { x0: -6, x1: 11, y0: -17, y1: 2, k: 100 };             // what the painted texture covers, px per metre
const b1 = x => -CLAY + 0.12 * Math.sin(x * 0.55) + 0.07 * Math.sin(x * 1.3 + 1);
function sectionTexture() {
  const w = (SEC.x1 - SEC.x0) * SEC.k, h = (SEC.y1 - SEC.y0) * SEC.k, X = x => (x - SEC.x0) * SEC.k, Y = y => (SEC.y1 - y) * SEC.k, rnd = rng(77), m = SEC.k, LX = SEC.x1 - SEC.x0, LY = SEC.y1 - SEC.y0;
  const rx = () => lerp(SEC.x0, SEC.x1, rnd()), ry = () => lerp(SEC.y0, SEC.y1, rnd());
  return K.canvasTexture(w, h, ctx => {
    const blob = (x, y, a, b, rot) => { ctx.beginPath(); ctx.ellipse(X(x), Y(y), a * m, b * m, rot, 0, 6.2832); ctx.fill(); };
    ctx.fillStyle = '#9a8368'; ctx.fillRect(0, 0, w, h);                                       // clay
    ctx.fillStyle = '#dcc891'; ctx.beginPath(); ctx.moveTo(0, h); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(b1(x))); ctx.lineTo(w, h); ctx.closePath(); ctx.fill();   // sand
    // sand: faint beds, then the stipple that says "sand" on every section, and a few pebbles
    for (let i = 0; i < LX * LY * 0.5; i++) { const x = rx(), y = ry(); if (y > b1(x) - 0.2) continue; ctx.globalAlpha = 0.07 + 0.08 * rnd(); ctx.fillStyle = rnd() < 0.5 ? '#f0e2b4' : '#b9a268'; blob(x, y, 0.5 + 1.6 * rnd(), 0.05 + 0.1 * rnd(), (rnd() - 0.5) * 0.08); }
    for (let i = 0; i < LX * LY * 95; i++) { const x = rx(), y = ry(); if (y > b1(x) - 0.03) continue; ctx.globalAlpha = 0.35 + 0.4 * rnd(); ctx.fillStyle = rnd() < 0.6 ? '#8a7446' : '#f7ecc8'; blob(x, y, 0.008 + 0.012 * rnd(), 0.008 + 0.012 * rnd(), 0); }
    ctx.lineWidth = 0.012 * m; ctx.strokeStyle = 'rgba(90,72,40,0.5)';
    for (let i = 0; i < LX * LY * 0.9; i++) { const x = rx(), y = ry(); if (y > b1(x) - 0.1) continue; const r = 0.02 + 0.045 * rnd() * rnd(); ctx.globalAlpha = 0.85; ctx.fillStyle = ['#b9a98a', '#d9ceb4', '#9c8c6e'][Math.floor(rnd() * 3)];
      ctx.beginPath(); ctx.ellipse(X(x), Y(y), r * (1 + rnd()) * m, r * m, rnd() * 3.14, 0, 6.2832); ctx.fill(); ctx.stroke(); }
    // clay: mottling and short dashes
    for (let i = 0; i < LX * 30; i++) { const x = rx(), y = -rnd() * (CLAY + 0.2); if (y < b1(x) + 0.05) continue; ctx.globalAlpha = 0.1 + 0.1 * rnd(); ctx.fillStyle = rnd() < 0.5 ? '#b09a7c' : '#7d6a53'; blob(x, y, 0.3 + 0.7 * rnd(), 0.07 + 0.14 * rnd(), 0); }
    ctx.globalAlpha = 0.55; ctx.strokeStyle = '#5b4a39'; ctx.lineWidth = 0.035 * m; ctx.lineCap = 'round';
    for (let i = 0; i < LX * 26; i++) { const x = rx(), y = -0.25 - rnd() * (CLAY - 0.1); if (y < b1(x) + 0.12) continue; const l = (0.18 + 0.26 * rnd()) * m; ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(X(x) + l, Y(y)); ctx.stroke(); }
    ctx.globalAlpha = 0.6; ctx.strokeStyle = '#5a4630'; ctx.lineWidth = 0.05 * m; ctx.beginPath(); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(b1(x))); ctx.stroke();
    // topsoil along the real surface, crushed stone under the pad, a few roots
    const top = x => ground(x, 0);
    ctx.globalAlpha = 1; ctx.fillStyle = '#4b3a28'; ctx.beginPath(); for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += 0.125) ctx.lineTo(X(x), Y(top(x)) - 4);
    for (let x = SEC.x1; x >= SEC.x0 - 1e-6; x -= 0.125) ctx.lineTo(X(x), Y(top(x) - lerp(0.3 + 0.05 * Math.sin(x * 1.7), 0.08, smooth(ramp(padW(x, 0), 0.35, 0.75))))); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#b9b09e'; ctx.beginPath(); for (let x = PAD.x0 - 0.6; x <= PAD.x1 + 0.8; x += 0.125) ctx.lineTo(X(x), Y(top(x)) - 4);
    for (let x = PAD.x1 + 0.8; x >= PAD.x0 - 0.6; x -= 0.125) ctx.lineTo(X(x), Y(top(x) - 0.22 * smooth(ramp(padW(x, 0), 0.3, 0.8)))); ctx.closePath(); ctx.fill();
    for (let i = 0; i < 1100; i++) { const x = lerp(PAD.x0 - 0.3, PAD.x1 + 0.4, rnd()), y = top(x) - 0.02 - 0.17 * rnd() * smooth(ramp(padW(x, 0), 0.3, 0.8)); if (padW(x, 0) < 0.45) continue;
      ctx.globalAlpha = 0.75; ctx.fillStyle = ['#d8d2c4', '#a39b8a', '#8f8778', '#c9c2b2'][Math.floor(rnd() * 4)]; blob(x, y, 0.016 + 0.03 * rnd(), 0.012 + 0.018 * rnd(), rnd() * 3.14); }
    ctx.strokeStyle = '#3d2e1e'; ctx.lineCap = 'round';
    for (let i = 0; i < LX * 4; i++) { const x = rx(); if (padW(x, 0) > 0.3) continue; let px = X(x), py = Y(top(x) - 0.25); ctx.globalAlpha = 0.5; ctx.lineWidth = (0.02 + 0.025 * rnd()) * m; ctx.beginPath(); ctx.moveTo(px, py);
      for (let k = 0; k < 5; k++) { px += (rnd() - 0.5) * 0.3 * m; py += (0.1 + 0.2 * rnd()) * m; ctx.lineTo(px, py); } ctx.stroke(); }
    const gr = ctx.createLinearGradient(0, Y(-1), 0, Y(-13)); gr.addColorStop(0, 'rgba(30,26,20,0)'); gr.addColorStop(1, 'rgba(30,26,20,0.5)'); ctx.globalAlpha = 1; ctx.fillStyle = gr; ctx.fillRect(0, 0, w, h);   // darker with depth
  });
}
function faceStrip(top, bottom, tex, step = 0.25) {
  const pos = [], uv = [], idx = []; let n = 0;
  for (let x = SEC.x0; x <= SEC.x1 + 1e-6; x += step, n++) for (const y of [top(x), bottom(x)]) { pos.push(x, y, 0); uv.push((x - SEC.x0) / (SEC.x1 - SEC.x0), (y - SEC.y0) / (SEC.y1 - SEC.y0)); }
  for (let i = 0; i < n - 1; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: tex, roughness: 1 })); m.receiveShadow = true; return m;
}

// ---------- plants ----------
const PLANTS = {                                                   // [kind, x, z, scale]: kinds 0-3 broadleaf, 4-6 spruce; young trees whose crowns stay in the picture
  trees: [[1, -5.2, -5.4, 0.5], [2, -4.4, -9.6, 0.5], [0, -7.4, -8.2, 0.62], [3, -1.6, -12.4, 0.42], [5, -6.4, -12.6, 0.42], [2, 9.6, -6.2, 0.5], [0, 8.2, -11.5, 0.5], [6, 5.4, -13.4, 0.4]],
  bushes: [[-4.3, -2.0, 0.9], [-5.3, -3.6, 1.1], [-3.9, -7.4, 0.8], [8.6, -2.4, 0.9], [9.4, -4.4, 0.8], [-2.6, -10.8, 0.8], [7.6, -8.4, 0.9], [-6.2, -1.2, 0.7]],
};
function makePlants(root, grassK = 1) {
  const rnd = rng(2025), leafMat = K.foliageMaterial();
  const kinds = [
    [K.leafTree(11, { h: 9.5, crown: 3.3, green: 0x418b36 }), []], [K.leafTree(12, { h: 11, crown: 3.8, green: 0x4a9440 }), []], [K.leafTree(13, { h: 8, crown: 2.9, green: 0x5a9c3c }), []], [K.leafTree(14, { h: 10, crown: 3.4, green: 0x39803a }), []],
    [K.conifer(21, { h: 13 }), []], [K.conifer(22, { h: 15.5, green: 0x2a6338 }), []], [K.conifer(23, { h: 11, green: 0x34724a }), []], [K.bush(31), []], [K.bush(32, { r: 0.8, green: 0x5d9b45 }), []],
  ];
  const tint = () => new THREE.Color().setHSL(0.27 + 0.05 * (rnd() - 0.5), 0.12 * rnd(), 0.86 + 0.14 * rnd()).getHex();
  const clear = (x, z, r) => Math.hypot((x - 1.9) / (8.5 + r), (z + 4.5) / (9.5 + r)) < 1 || Math.abs(x - trackX(z)) < 4.0 + r && z < PAD.z0 + 3;
  const put = (k, x, z, s) => kinds[k][1].push({ x, y: ground(x, z) - 0.08, z, ry: rnd() * 6.28, s, sy: 0.9 + 0.25 * rnd(), color: tint() });
  for (let gz = -44; gz < 0; gz += 4.1) for (let gx = -22; gx < 28; gx += 4.1) {
    const x = gx + rnd() * 4.1, z = gz + rnd() * 4.1; if (z > -3.2 || clear(x, z, 1.5)) continue;
    if (rnd() > Math.max(smooth(ramp(-x, 9, 13)) * 0.85, smooth(ramp(-z, 17, 25)) * 0.9, smooth(ramp(x, 13, 17)) * 0.7, 0.05)) continue;
    put(noise2(x * 0.06 + 5, z * 0.06) > 0.12 || rnd() < 0.15 ? 4 + Math.floor(rnd() * 3) : Math.floor(rnd() * 4), x, z, 0.8 + 0.4 * rnd());
  }
  for (const [k, x, z, s2] of PLANTS.trees) put(k, x, z, s2);
  for (const [x, z, s2] of PLANTS.bushes) put(7 + (Math.round(x * 7) & 1), x, z, s2);
  for (let i = 0; i < 70; i++) { const x = lerp(-14, 20, rnd()), z = -3 - 30 * rnd(); if (clear(x, z, 0.6)) continue; put(7 + (i % 2), x, z, 0.6 + 0.7 * rnd()); }
  for (const [geo, items] of kinds) if (items.length) root.add(K.scatter(geo, leafMat, items));
  const tufts = [], G1 = new THREE.Color(0x86bd4f), G2 = new THREE.Color(0x5c9c3d), DRY = new THREE.Color(0xb7c165), c = new THREE.Color();
  for (let i = 0; i < 125000 * grassK; i++) {
    const z = -26 * Math.pow(rnd(), 1.2), x = lerp(-9, 15, rnd()); if (padW(x, z) > 0.1 || trackW(x, z) > 0.3) continue;
    c.copy(G2).lerp(G1, rnd()).lerp(DRY, 0.6 * smooth(ramp(fbm(x * 0.05 + 9, z * 0.05 + 4, 2), 0.05, 0.4)) * rnd());
    tufts.push({ x, y: ground(x, z) - 0.02, z, ry: rnd() * 6.28, s: 0.8 + 1.0 * rnd(), color: c.getHex() });
  }
  const grassMat = K.foliageMaterial({ roughness: 1 }), grass = K.scatter(K.grassTuft(3), grassMat, tufts, { cast: false }); root.add(grass);
  return { leafMat, grassMat, grass };
}

export async function build({ scale = 1, ao = true, msaa = 0, aoScale = 0.5, shadow = 4096, grass = 1, cam = null } = {}) {
  const TIM = await (await fetch(new URL('./build/timing.json', import.meta.url))).json(), cue = k => TIM.cues[k], end = k => TIM.ends[k], DURATION = TIM.dur;
  // ---- the story, from the narration ----
  const RAISED = 2.5, T_LOWER = [cue('L1') + 0.1, end('L1') - 0.15];           // the string hangs 2.5 m up at first and is lowered to the bottom while the test is named
  const T_RAISE = [cue('L2') + 0.45, cue('L2') + 1.75];                        // the hammer is lifted to its drop height, slowly, and held there while it is explained
  const hits = []; BLOWS.forEach((n, s) => { const t0 = TIM.marks['step' + (s + 1)][0]; for (let k = 0; k < n; k++) hits.push({ t: +(t0 + k * BEAT + HIT).toFixed(4), step: s, adv: STEP / n }); });
  function liftAt(t) {                                                         // height of the hammer above the anvil (m)
    if (t < hits[0].t - 0.2) return DROP * eInOut(ramp(t, T_RAISE[0], T_RAISE[1]));
    for (let i = 0; i < hits.length; i++) {
      const h = hits[i], next = hits[i + 1];
      if (t < h.t) return DROP * (1 - Math.pow(ramp(t, h.t - 0.2, h.t), 2));             // falling
      if (!next || t < next.t - 0.42) return 0;                                          // resting on the anvil
      if (t < next.t - 0.2) return DROP * eOut(ramp(t, next.t - 0.42, next.t - 0.2));    // lifted again
    }
    return 0;
  }
  const penAt = t => hits.reduce((p, h) => p + h.adv * smooth(ramp(t, h.t, h.t + 0.07)), 0);          // how far the sampler has been driven (m)
  const countAt = t => BLOWS.map((_, s) => hits.filter(h => h.step === s && t >= h.t).length);

  const st = K.makeStage({ scale, ao, msaa, aoScale, shadow, fov: 17.6 }), { scene, camera } = st;
  for (const p of st.tilt) p.uniforms.top.value.set(0.78, 1.0);
  st.fill.intensity = 0.6;
  const CAM = cam ? cam.split(',').map(Number) : [20, 30, 62, 2.24, -1.28];                           // yaw, pitch (degrees), distance, and the point looked at (x, y) on the cut face
  const target = new THREE.Vector3(CAM[3], CAM[4], 0), yaw = CAM[0] * RAD, pitch = CAM[1] * RAD, dist = CAM[2];
  camera.position.set(target.x + dist * Math.sin(yaw) * Math.cos(pitch), target.y + dist * Math.sin(pitch), target.z + dist * Math.cos(yaw) * Math.cos(pitch)); camera.lookAt(target); camera.updateMatrixWorld();

  scene.add(makeTerrain()); scene.add(faceStrip(x => ground(x, 0), () => SEC.y0, sectionTexture()));
  const plants = makePlants(scene, grass); st.noAO.push(plants.grass);
  const rnd = rng(9);
  const gravel = K.canvasTexture(1024, 1024, (ctx, w, h) => {
    K.speckle(ctx, w, h, '#c4bcaa', [['#dcd6c8', 5200, 1.5, 4.5, 0.9], ['#a59d8c', 4200, 1.5, 5, 0.8], ['#8f8778', 1500, 2, 5, 0.6], ['#efe9dc', 1200, 1, 3, 0.8]], rnd);
    ctx.strokeStyle = 'rgba(95,84,66,0.3)'; ctx.lineWidth = 46; ctx.lineCap = 'round';
    for (const x of [0.27, 0.44]) { ctx.beginPath(); ctx.moveTo(w * (x + 0.2), 0); ctx.bezierCurveTo(w * (x + 0.2), h * 0.4, w * (x + 0.04), h * 0.6, w * x, h * 0.84); ctx.stroke(); }
    ctx.globalCompositeOperation = 'destination-in';
    const fade = (x0, y0, x1, y1) => { const e = ctx.createLinearGradient(x0, y0, x1, y1); e.addColorStop(0, 'rgba(0,0,0,0)'); e.addColorStop(1, 'rgba(0,0,0,1)'); ctx.fillStyle = e; ctx.fillRect(0, 0, w, h); };
    fade(0, 0, w * 0.1, 0); fade(w, 0, w * 0.9, 0); fade(0, 0, 0, h * 0.12);
  });
  const padMesh = new THREE.Mesh(new THREE.PlaneGeometry(PAD.x1 - PAD.x0 + 1.6, -PAD.z0 + 1.4, 1, 1).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: gravel, roughness: 1, transparent: true }));
  padMesh.position.set((PAD.x0 + PAD.x1) / 2, 0.012, (PAD.z0 - 1.4) / 2); padMesh.receiveShadow = true; scene.add(padMesh);

  // ---- on the pad ----
  const site = new THREE.Group(); scene.add(site);
  const add = (o, x = 0, y = 0, z = 0, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; site.add(o); return o; };
  const rig = add(M.drillRig()); rig.head.visible = false; rig.mast.rotation.x = 0;                  // the rotary head is not used for this test
  add(K.pickup({ cargo: group(...[0, 1, 2, 3].map(i => cyl(0.05, 0.05, 2.8, 0x59616a, -0.5 + i * 0.3, 0.9, -1.2, { rx: Math.PI / 2, metal: 0.4, rough: 0.4 }))) }), 5.1, 0, -6.4, -0.5);
  add(group(box(1.5, 0.05, 0.7, 0x8a6a45, 0, 0.78, 0, { r: 0.01 }), ...[[-0.68, -0.3], [0.68, -0.3], [-0.68, 0.3], [0.68, 0.3]].map(([x, z]) => box(0.05, 0.78, 0.05, 0x2e3338, x, 0.39, z, { r: 0.01 })),
    ...[0, 1, 2, 3].map(i => cyl(0.06, 0.06, 0.16, 0xe9eef2, -0.5 + i * 0.3, 0.88, 0.05, { rough: 0.3 })), ...[0, 1, 2, 3].map(i => cyl(0.062, 0.062, 0.03, 0x2f6fd0, -0.5 + i * 0.3, 0.97, 0.05))), 3.3, 0, -2.6, -0.2);   // the table with the sample jars
  add(group(box(1.1, 0.12, 0.42, 0x8a6a45, 0, 0.06, 0, { r: 0.02 }), box(1.1, 0.12, 0.42, 0x9a7a52, 0.05, 0.19, 0.02, { r: 0.02 })), 4.6, 0, -1.9, 0.3);                                                    // sample boxes
  for (const [x, z] of [[-3.1, -0.5], [6.6, -0.5], [-3.1, -8.2], [6.8, -8.3]]) add(K.cone(0, 0), x, 0, z);
  const crew = { driller: K.worker(), helper: K.worker({ vest: 0xd8e22a }), logger: K.worker({ vest: 0xd8e22a, helmet: 0xffffff, trousers: 0x3a3f45 }) };
  const POS = { driller: [-1.45, -1.35, 1.2], helper: [1.15, -0.55, -1.9], logger: [1.85, -1.45, -1.0] };
  for (const [k, w] of Object.entries(crew)) { site.add(w); w.position.set(POS[k][0], 0, POS[k][1]); w.rotation.y = POS[k][2]; }

  // ---- the test string: sampler, rods, anvil, the guide and the hammer on it; a dark strip for the borehole ----
  const STEEL = 0xd5dade, ROD = 0x9aa3ab, A0 = 2.0, GUIDE = 1.35, HAM = 0.4;                          // the anvil stands 2 m above the ground once the sampler is at the bottom
  const hole = new THREE.Mesh(new THREE.PlaneGeometry(0.5, DEPTH).translate(0, -DEPTH / 2, 0.012), new THREE.MeshStandardMaterial({ color: 0x33291f, roughness: 1 })); hole.receiveShadow = true; scene.add(hole);
  const string = new THREE.Group(); scene.add(string);               // its origin is the tip of the sampler
  const SAMP = 0.75, rodLen = DEPTH + A0 - SAMP;
  string.add(cyl(0.11, 0.15, 0.1, 0x8d949b, 0, 0.05, 0, { metal: 0.5, rough: 0.35 }), cyl(0.15, 0.15, SAMP - 0.18, STEEL, 0, 0.1 + (SAMP - 0.18) / 2, 0, { metal: 0.35, rough: 0.35 }), cyl(0.1, 0.15, 0.08, 0x8d949b, 0, SAMP - 0.04, 0, { metal: 0.5, rough: 0.35 }),
    box(0.012, SAMP - 0.2, 0.31, 0x7d858d, 0, 0.1 + (SAMP - 0.2) / 2, 0, { r: 0 }),                                                                  // the split of the split spoon
    cyl(0.045, 0.045, rodLen, ROD, 0, SAMP + rodLen / 2, 0, { metal: 0.4, rough: 0.4 }), ...[1.5, 3.0, 4.5].map(y => cyl(0.062, 0.062, 0.12, 0x444b52, 0, SAMP + y, 0, { metal: 0.4 })),
    cyl(0.13, 0.13, 0.16, 0x30363c, 0, DEPTH + A0 - 0.08, 0, { metal: 0.5, rough: 0.4 }), cyl(0.03, 0.03, GUIDE, 0x8d949b, 0, DEPTH + A0 + GUIDE / 2, 0, { metal: 0.5, rough: 0.35 }), cyl(0.07, 0.07, 0.05, 0x30363c, 0, DEPTH + A0 + GUIDE, 0));
  const hammer = group(cyl(0.2, 0.2, HAM, 0xf26a1b, 0, 0, 0, { rough: 0.45 }), cyl(0.205, 0.205, 0.05, 0x2e3338, 0, HAM / 2 - 0.06, 0), cyl(0.205, 0.205, 0.05, 0x2e3338, 0, -HAM / 2 + 0.06, 0)); string.add(hammer);
  const rope = cyl(0.014, 0.014, 1, 0x1f2326, 0, 0, 0.0); scene.add(rope);

  const sway = (w, k, t) => { w.position.x = POS[k][0] + 0.03 * Math.sin(t * 1.1 + POS[k][2] * 3); w.position.z = POS[k][1] + 0.025 * Math.sin(t * 0.8 + POS[k][0]); w.rotation.y = POS[k][2] + 0.12 * Math.sin(t * 0.6 + POS[k][1]); };
  let S = {};
  function update(t) {
    const p = t / DURATION;
    st.setSun(lerp(-50, -26, p) * RAD, (47 + 6 * Math.sin(Math.PI * p)) * RAD, new THREE.Vector3(2, 0, -6), 22);
    st.sun.intensity = 3.0 * (1 - 0.14 * smooth(ramp(fbm(t * 0.35 + 7.3, 1.7, 2), 0.0, 0.3))); st.hemi.intensity = 1.55;
    const raised = RAISED * (1 - eInOut(ramp(t, T_LOWER[0], T_LOWER[1]))), pen = penAt(t), lift = liftAt(t), tip = -DEPTH - pen + raised;
    string.position.set(0, tip, 0); hammer.position.y = DEPTH + A0 + HAM / 2 + lift;
    const top = tip + DEPTH + A0 + HAM + lift, crown = 6.75; rope.scale.y = Math.max(0.05, crown - top); rope.position.set(0, (crown + top) / 2, 0);
    for (const [k, w] of Object.entries(crew)) sway(w, k, t);
    S = { t, raised, pen, lift, counts: countAt(t), blows: hits.filter(h => t >= h.t).length };
  }
  const P = new THREE.Vector3(), project = (x, y, z) => { P.set(x, y, z).project(camera); return [+((P.x * 0.5 + 0.5) * 1080).toFixed(1), +((0.5 - P.y * 0.5) * 1920).toFixed(1)]; };
  return {
    duration: DURATION, fps: FPS,
    meta: { HAMMER_KG, DROP, STEP, BLOWS, DEPTH, CLASSES, LOG, CLAY, BEAT, HIT, A0, HAM, hits, T_LOWER, T_RAISE, timing: TIM },
    shot(t, q) { update(t); st.render(); return st.renderer.domElement.toDataURL('image/jpeg', q); },
    state(t) { update(t); return this.anchors(); },
    anchors() {
      const tip = -DEPTH - S.pen + S.raised, anvil = tip + DEPTH + A0;
      return { st: S, collar: project(0, 0, 0.03), bottom: project(0, -DEPTH, 0.03), tip: project(0, tip, 0.03), anvil: project(0, anvil, 0.2), hammer: project(0, anvil + HAM / 2 + S.lift, 0.2),
        mast: project(0, 6.9, -0.3), clay: [-3, 5].map(x => project(x, b1(x), 0)), surf: project(-3, ground(-3, 0), 0), logger: project(1.85, 1.9, -1.45), table: project(3.3, 1.1, -2.6),
        pxPerM: project(0, -1, 0.03)[1] - project(0, 0, 0.03)[1], pxPerMx: project(1, 0, 0.03)[0] - project(0, 0, 0.03)[0] };
    },
  };
}
