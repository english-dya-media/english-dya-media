// GeoWorks site3d kit: a small three.js stage for "how it is built" clips. Scenes are built in code and rendered frame by
// frame in headless Chromium (software WebGL), so everything here is deterministic: no clock, no Math.random.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { FXAAShader } from 'three/addons/shaders/FXAAShader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export { THREE, RoundedBoxGeometry };

// ---------- maths ----------
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, p) => a + (b - a) * p;
export const ramp = (t, a, b) => clamp((t - a) / (b - a));
export const smooth = p => { p = clamp(p); return p * p * (3 - 2 * p); };
export const eOut = p => 1 - Math.pow(1 - clamp(p), 3);
export const eIn = p => Math.pow(clamp(p), 3);
export const eInOut = p => { p = clamp(p); return p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
export const RAD = Math.PI / 180;
export function rng(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hash = (x, y) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
export function noise2(x, y) {                                     // value noise, -1..1
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  return lerp(lerp(hash(xi, yi), hash(xi + 1, yi), u), lerp(hash(xi, yi + 1), hash(xi + 1, yi + 1), u), v) * 2 - 1;
}
export function fbm(x, y, oct = 4) { let a = 0.5, f = 1, s = 0; for (let i = 0; i < oct; i++) { s += a * noise2(x * f + 31.7 * i, y * f - 17.3 * i); a *= 0.5; f *= 2.03; } return s; }

// ---------- the stage: renderer, camera, light, post-processing ----------
const TiltShader = {                                               // blur that grows towards the top and bottom of the frame (miniature look; the middle stays sharp)
  uniforms: { tDiffuse: { value: null }, dir: { value: new THREE.Vector2(1, 0) }, top: { value: new THREE.Vector2(0.6, 1.0) }, bottom: { value: new THREE.Vector2(0.16, 0.0) }, maxR: { value: 7 }, maxRb: { value: 4 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform vec2 dir, top, bottom; uniform float maxR, maxRb; varying vec2 vUv;
    void main(){ float kt = smoothstep(top.x, top.y, vUv.y), kb = smoothstep(bottom.x, bottom.y, vUv.y); float r = max(maxR * kt * kt, maxRb * kb);
      if (r < 0.35) { gl_FragColor = texture2D(tDiffuse, vUv); return; }
      vec4 s = vec4(0.0); float w = 0.0;
      for (int i = -7; i <= 7; i++) { float g = exp(-float(i * i) / 22.0); s += texture2D(tDiffuse, vUv + dir * (float(i) / 7.0) * r) * g; w += g; }
      gl_FragColor = s / w; }`,
};
const GradeShader = {                                              // after tone mapping: saturation, contrast, a tint (used for dusk and night) and a vignette
  uniforms: { tDiffuse: { value: null }, sat: { value: 1.08 }, contrast: { value: 1.05 }, vig: { value: 0.55 }, tint: { value: new THREE.Vector3(1, 1, 1) } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float sat, contrast, vig; uniform vec3 tint; varying vec2 vUv;
    void main(){ vec4 c = texture2D(tDiffuse, vUv); float l = dot(c.rgb, vec3(0.2126, 0.7152, 0.0722)); c.rgb = mix(vec3(l), c.rgb, sat);
      c.rgb = (c.rgb - 0.5) * contrast + 0.5; c.rgb *= tint; vec2 d = vUv - 0.5; c.rgb *= 1.0 - vig * dot(d, d);
      gl_FragColor = vec4(clamp(c.rgb, 0.0, 1.0), 1.0); }`,
};

export function makeStage({ W = 1080, H = 1920, scale = 1, fov = 20, shadow = 4096, ao = true, msaa = 0, aoScale = 0.5 } = {}) {
  const w = Math.round(W * scale), h = Math.round(H * scale);
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(w, h);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0; renderer.localClippingEnabled = true;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xb9d3ea);
  const camera = new THREE.PerspectiveCamera(fov, W / H, 20, 700);
  const hemi = new THREE.HemisphereLight(0xcfe3ff, 0x7d7458, 1.15); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xfff0d8, 3.1); sun.castShadow = true; sun.shadow.mapSize.set(shadow, shadow);
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.06; sun.shadow.radius = 2.2; scene.add(sun); scene.add(sun.target);
  const fill = new THREE.DirectionalLight(0xbfd4ff, 0.35); fill.position.set(60, 40, 120); scene.add(fill);   // a little light from the camera side, without shadows
  const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: msaa });
  const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(w, h);
  composer.addPass(new RenderPass(scene, camera));
  let gtao = null; const noAO = [];
  if (ao) {
    gtao = new GTAOPass(scene, camera, w, h); gtao.normalMaterial.side = THREE.DoubleSide; composer.addPass(gtao);
    gtao.setSize(Math.round(w * aoScale), Math.round(h * aoScale));   // occlusion is soft anyway: computed at reduced size
    gtao.updateGtaoMaterial({ radius: 0.85, distanceExponent: 1.6, thickness: 2.2, scale: 1.25, samples: 12, distanceFallOff: 1.0, screenSpaceRadius: false });
    gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 5, radiusExponent: 1.5, rings: 2, samples: 8 });
    gtao.blendIntensity = 0.85;
    const run = gtao.render.bind(gtao);                           // thin things (grass) are left out of the occlusion pass: they would blacken the ground under them
    gtao.render = (...a) => { for (const o of noAO) o.visible = false; run(...a); for (const o of noAO) o.visible = true; };
  }
  const tiltH = new ShaderPass(TiltShader), tiltV = new ShaderPass(TiltShader);
  tiltH.uniforms.dir.value.set(scale / w, 0); tiltV.uniforms.dir.value.set(0, scale / h);
  for (const p of [tiltH, tiltV]) { p.uniforms.maxR.value = 7.5 * scale; p.uniforms.maxRb.value = 4 * scale; composer.addPass(p); }
  composer.addPass(new OutputPass());
  if (!msaa) { const fxaa = new ShaderPass(FXAAShader); fxaa.material.uniforms.resolution.value.set(1 / w, 1 / h); composer.addPass(fxaa); }   // multisampling costs 40 % of a frame in software GL
  const grade = new ShaderPass(GradeShader); composer.addPass(grade);
  // the sun is given by its azimuth (from +z towards +x) and height above the horizon; its shadow box follows the look-at point
  function setSun(az, el, focus = new THREE.Vector3(), half = 60) {
    const d = new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el));
    sun.position.copy(focus).addScaledVector(d, 220); sun.target.position.copy(focus); sun.target.updateMatrixWorld();
    const c = sun.shadow.camera; c.left = -half; c.right = half; c.top = half; c.bottom = -half; c.near = 60; c.far = 420; c.updateProjectionMatrix();
  }
  return { W, H, w, h, scale, renderer, scene, camera, composer, hemi, sun, fill, gtao, grade, tilt: [tiltH, tiltV], noAO, setSun, render: () => composer.render() };
}

// ---------- textures painted on a 2D canvas ----------
export function canvasTexture(w, h, paint, { repeat = null, srgb = true } = {}) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; paint(cv.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(cv); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}
export function speckle(ctx, w, h, base, dots, rnd) {              // base colour plus random soft dots: [[colour, count, rMin, rMax, alpha], ...]
  ctx.fillStyle = base; ctx.fillRect(0, 0, w, h);
  for (const [colr, n, r0, r1, a] of dots) { ctx.fillStyle = colr; for (let i = 0; i < n; i++) { ctx.globalAlpha = a * (0.4 + 0.6 * rnd()); ctx.beginPath(); ctx.arc(rnd() * w, rnd() * h, lerp(r0, r1, rnd()), 0, 6.2832); ctx.fill(); } }
  ctx.globalAlpha = 1;
}

// ---------- geometry helpers ----------
const _v = new THREE.Vector3(), _u = new THREE.Vector3(), _w = new THREE.Vector3(), _n = new THREE.Vector3();
class Soup {                                                       // triangles with per-vertex normal and colour
  constructor() { this.p = []; this.n = []; this.c = []; }
  tri(a, b, c, na, nb, nc, col) { for (const [v, nn] of [[a, na], [b, nb], [c, nc]]) { this.p.push(v.x, v.y, v.z); this.n.push(nn.x, nn.y, nn.z); this.c.push(col.r, col.g, col.b); } }
  quad(a, b, c, d, na, nb, nc, nd, col) { this.tri(a, b, c, na, nb, nc, col); this.tri(a, c, d, na, nc, nd, col); }
  geometry() { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); return g; }
}
function trunk(S, rnd, { h, r0, r1, bend = 0, col, sides = 7, seg = 6 }) {
  const ring = i => { const y = h * i / seg, r = lerp(r0, r1, i / seg), bx = bend * Math.pow(i / seg, 2); return [...Array(sides)].map((_, j) => { const a = j / sides * 6.2832; return new THREE.Vector3(bx + r * Math.cos(a), y, r * Math.sin(a)); }); };
  for (let i = 0; i < seg; i++) {
    const A = ring(i), B = ring(i + 1);
    for (let j = 0; j < sides; j++) {
      const k = (j + 1) % sides, na = new THREE.Vector3(Math.cos(j / sides * 6.2832), 0, Math.sin(j / sides * 6.2832)), nb = new THREE.Vector3(Math.cos(k / sides * 6.2832), 0, Math.sin(k / sides * 6.2832));
      const c = col.clone().multiplyScalar(0.8 + 0.3 * rnd());
      S.quad(A[j], B[j], B[k], A[k], na, na, nb, nb, c);
    }
  }
}
function card(S, rnd, p, n, size, shade, col) {                    // one leaf card: a quad facing n, shaded with the soft normal `shade`
  _u.set(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).cross(n).normalize(); _w.crossVectors(n, _u).normalize();
  const a = p.clone().addScaledVector(_u, -size).addScaledVector(_w, -size), b = p.clone().addScaledVector(_u, size).addScaledVector(_w, -size * 0.9);
  const c = p.clone().addScaledVector(_u, size * 0.9).addScaledVector(_w, size), d = p.clone().addScaledVector(_u, -size).addScaledVector(_w, size * 0.85);
  S.quad(a, b, c, d, shade, shade, shade, shade, col);
}
// a broadleaf tree: bent trunk and a crown of leaf cards whose normals point away from the middle of the crown
export function leafTree(seed, { h = 9, crown = 3.0, bend = 0, green = 0x3f8a35 } = {}) {
  const rnd = rng(seed), S = new Soup(), th = h * 0.6;
  trunk(S, rnd, { h: th + crown * 0.3, r0: 0.12 + h * 0.022, r1: 0.06, bend, col: new THREE.Color(0x5c4631) });
  const mid = new THREE.Vector3(bend, th + crown * 0.45, 0), base = new THREE.Color(green), nC = 6 + Math.floor(rnd() * 3);
  for (let c = 0; c < nC; c++) {
    const a = rnd() * 6.2832, rr = crown * 0.52 * Math.sqrt(rnd()), cc = new THREE.Vector3(mid.x + rr * Math.cos(a), mid.y + crown * (rnd() - 0.42) * 0.62, rr * Math.sin(a)), cr = crown * (0.4 + 0.22 * rnd());
    for (let q = 0; q < 30; q++) {
      _n.set(rnd() * 2 - 1, rnd() * 1.6 - 0.55, rnd() * 2 - 1).normalize();
      const p = cc.clone().addScaledVector(_n, cr * (0.72 + 0.34 * rnd())), shade = p.clone().sub(mid).normalize().lerp(_n, 0.25).normalize();
      const up = clamp((p.y - (mid.y - crown * 0.6)) / (crown * 1.25)), k = (0.5 + 0.62 * up) * (0.88 + 0.24 * rnd());
      const col = base.clone().offsetHSL((rnd() - 0.5) * 0.035, (rnd() - 0.5) * 0.08, 0).multiplyScalar(k);
      card(S, rnd, p, _n.clone().lerp(new THREE.Vector3(0, 1, 0), 0.25 * rnd()).normalize(), 0.42 + 0.3 * rnd(), shade, col);
    }
  }
  return S.geometry();
}
// a spruce: tiers of drooping branch cards
export function conifer(seed, { h = 12, green = 0x2c6a3a } = {}) {
  const rnd = rng(seed), S = new Soup(), base = new THREE.Color(green), tiers = 9;
  trunk(S, rnd, { h: h * 0.96, r0: 0.1 + h * 0.014, r1: 0.03, col: new THREE.Color(0x4f3d2b), sides: 6, seg: 4 });
  for (let k = 0; k < tiers; k++) {
    const f = k / (tiers - 1), y = h * (0.2 + 0.78 * f), R = (h * 0.2) * Math.pow(1 - f, 0.85) + 0.25, m = 11 - Math.floor(f * 4), a0 = rnd() * 6.2832;
    for (let j = 0; j < m; j++) {
      const a = a0 + j / m * 6.2832 + (rnd() - 0.5) * 0.3, dx = Math.cos(a), dz = Math.sin(a), wd = R * 0.52 * (0.8 + 0.4 * rnd()), drop = R * (0.36 + 0.2 * rnd());
      const top = new THREE.Vector3(dx * 0.05, y + R * 0.3, dz * 0.05), tip = new THREE.Vector3(dx * R, y - drop, dz * R);
      const l = new THREE.Vector3(dx * R * 0.55 - dz * wd, y - drop * 0.35, dz * R * 0.55 + dx * wd), r = new THREE.Vector3(dx * R * 0.55 + dz * wd, y - drop * 0.35, dz * R * 0.55 - dx * wd);
      const n = new THREE.Vector3(dx * 0.75, 0.66, dz * 0.75).normalize(), col = base.clone().offsetHSL((rnd() - 0.5) * 0.03, 0, 0).multiplyScalar((0.62 + 0.5 * f) * (0.85 + 0.3 * rnd()));
      S.quad(top, l, tip, r, n, n, n, n, col);
    }
  }
  return S.geometry();
}
export function bush(seed, { r = 1.1, green = 0x4c8f3a } = {}) {
  const rnd = rng(seed), S = new Soup(), base = new THREE.Color(green), mid = new THREE.Vector3(0, r * 0.55, 0);
  for (let q = 0; q < 46; q++) {
    _n.set(rnd() * 2 - 1, rnd() * 1.3 - 0.2, rnd() * 2 - 1).normalize();
    const p = mid.clone().add(new THREE.Vector3(_n.x * r, _n.y * r * 0.7, _n.z * r).multiplyScalar(0.7 + 0.35 * rnd()));
    const col = base.clone().offsetHSL((rnd() - 0.5) * 0.04, 0, 0).multiplyScalar((0.55 + 0.55 * clamp(p.y / r)) * (0.88 + 0.24 * rnd()));
    card(S, rnd, p, _n.clone(), 0.3 + 0.2 * rnd(), p.clone().sub(mid).normalize(), col);
  }
  return S.geometry();
}
export function grassTuft(seed) {                                  // three blades; the normals point up so that grass is lit like the ground it stands on
  const rnd = rng(seed), S = new Soup(), up = new THREE.Vector3(0, 1, 0), white = new THREE.Color(1, 1, 1);
  for (let b = 0; b < 3; b++) {
    const a = rnd() * 6.2832, lean = 0.1 + 0.14 * rnd(), hh = 0.3 + 0.24 * rnd(), wd = 0.055, ox = (rnd() - 0.5) * 0.16, oz = (rnd() - 0.5) * 0.16, cx = Math.cos(a), sz = Math.sin(a);
    S.tri(new THREE.Vector3(ox - sz * wd, 0, oz + cx * wd), new THREE.Vector3(ox + sz * wd, 0, oz - cx * wd), new THREE.Vector3(ox + cx * lean, hh, oz + sz * lean), up, up, up, white.clone().multiplyScalar(0.8 + 0.25 * rnd()));
  }
  return S.geometry();
}
// Leaf cards and grass blades are seen from both sides but must be lit by the normal they were given (away from the middle of the
// crown, or straight up): three.js would flip it on back faces and half of the cards would come out black.
export function foliageMaterial(opts = {}) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, side: THREE.DoubleSide, ...opts });
  m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('normal *= faceDirection;', '')); };
  return m;
}
// many copies of one geometry: items = [{ x, y, z, ry, s, sy, rz, color }]
export function scatter(geo, mat, items, { cast = true, receive = true } = {}) {
  const m = new THREE.InstancedMesh(geo, mat, items.length), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), Sc = new THREE.Vector3(), col = new THREE.Color();
  items.forEach((it, i) => {
    E.set(it.rx || 0, it.ry || 0, it.rz || 0, 'ZYX'); Q.setFromEuler(E); P.set(it.x, it.y, it.z); const s = it.s == null ? 1 : it.s; Sc.set(s, s * (it.sy == null ? 1 : it.sy), s);
    M.compose(P, Q, Sc); m.setMatrixAt(i, M); m.setColorAt(i, col.set(it.color == null ? 0xffffff : it.color));
  });
  m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; m.castShadow = cast; m.receiveShadow = receive; m.frustumCulled = false;
  return m;
}

// ---------- parts for machines and people ----------
const MATS = new Map();
export function mat(color, { rough = 0.7, metal = 0, emissive = 0, flat = false, opacity = 1, side = THREE.FrontSide } = {}) {
  const key = [color, rough, metal, emissive, flat, opacity, side].join('|');
  if (!MATS.has(key)) MATS.set(key, new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, emissive, flatShading: flat, transparent: opacity < 1, opacity, side }));
  return MATS.get(key);
}
function finish(mesh, x, y, z, o) { mesh.position.set(x, y, z); if (o.rx) mesh.rotation.x = o.rx; if (o.ry) mesh.rotation.y = o.ry; if (o.rz) mesh.rotation.z = o.rz; mesh.castShadow = o.cast !== false; mesh.receiveShadow = true; return mesh; }
export function box(w, h, d, color, x = 0, y = 0, z = 0, o = {}) {  // rounded box centred on (x, y, z)
  const r = o.r == null ? Math.min(w, h, d) * 0.16 : o.r;
  return finish(new THREE.Mesh(r > 0 ? new RoundedBoxGeometry(w, h, d, 2, r) : new THREE.BoxGeometry(w, h, d), o.mat || mat(color, o)), x, y, z, o);
}
export function cyl(r0, r1, h, color, x = 0, y = 0, z = 0, o = {}) {   // cylinder along y, centred on (x, y, z); use rx / rz to lay it down
  return finish(new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, o.sides || 18, 1, !!o.open), o.mat || mat(color, o)), x, y, z, o);
}
export function group(...kids) { const g = new THREE.Group(); for (const k of kids.flat()) if (k) g.add(k); return g; }
// a site worker about 1.8 m tall, standing on y = 0
export function worker({ vest = 0xf26a1b, helmet = 0xf5f5f0, trousers = 0x27364a, skin = 0xd9a47c } = {}) {
  const g = group(
    box(0.15, 0.82, 0.19, trousers, -0.09, 0.41, 0, { r: 0.05 }), box(0.15, 0.82, 0.19, trousers, 0.09, 0.41, 0, { r: 0.05 }),
    box(0.42, 0.62, 0.25, vest, 0, 1.12, 0, { r: 0.09 }), box(0.43, 0.07, 0.26, 0xe9eef2, 0, 1.02, 0, { r: 0.02, rough: 0.4 }),
    box(0.11, 0.56, 0.13, vest, -0.27, 1.1, 0, { r: 0.045 }), box(0.11, 0.56, 0.13, vest, 0.27, 1.1, 0, { r: 0.045 }),
    cyl(0.055, 0.06, 0.1, skin, 0, 1.47, 0), finish(new THREE.Mesh(new THREE.SphereGeometry(0.125, 14, 10), mat(skin)), 0, 1.6, 0, {}),
    finish(new THREE.Mesh(new THREE.SphereGeometry(0.145, 14, 8, 0, 6.2832, 0, 1.75), mat(helmet, { rough: 0.35 })), 0, 1.635, 0, {}),
    cyl(0.165, 0.165, 0.02, helmet, 0, 1.63, 0.03, { rough: 0.35 }));
  return g;
}
export function cone(x, z, y = 0) { return group(box(0.36, 0.035, 0.36, 0x22262b, x, y + 0.018, z, { r: 0.01 }), cyl(0.03, 0.14, 0.52, 0xf0531a, x, y + 0.29, z), cyl(0.075, 0.1, 0.1, 0xf4f4f0, x, y + 0.33, z)); }
function wheel(r, wdt, x, y, z) { return group(cyl(r, r, wdt, 0x1c1f22, x, y, z, { rz: Math.PI / 2, rough: 0.9 }), cyl(r * 0.52, r * 0.52, wdt + 0.02, 0xb8bcc0, x, y, z, { rz: Math.PI / 2, rough: 0.4, metal: 0.4 })); }
// a pickup with a flat bed, about 5.4 m long, heading +z, standing on y = 0, origin under its middle
export function pickup({ body = 0xf3f3ee, cargo = null } = {}) {
  const g = group(
    box(1.9, 0.34, 5.3, 0x2a2e33, 0, 0.52, 0, { r: 0.08 }),
    box(1.9, 0.62, 1.7, body, 0, 0.98, 1.75, { r: 0.16 }), box(1.84, 0.62, 1.45, body, 0, 1.52, 0.72, { r: 0.2 }),
    box(1.7, 0.4, 0.06, 0x23394f, 0, 1.56, 1.42, { r: 0.02, rough: 0.15, metal: 0.3, rx: -0.42 }), box(1.86, 0.36, 1.1, 0x23394f, 0, 1.56, 0.7, { r: 0.05, rough: 0.15, metal: 0.3 }),
    box(1.94, 0.1, 2.8, 0x3a4047, 0, 0.78, -1.2, { r: 0.03 }), box(0.06, 0.4, 2.8, body, -0.95, 1.0, -1.2, { r: 0.02 }), box(0.06, 0.4, 2.8, body, 0.95, 1.0, -1.2, { r: 0.02 }), box(1.94, 0.4, 0.06, body, 0, 1.0, -2.6, { r: 0.02 }),
    box(0.3, 0.14, 0.06, 0xfff2c4, -0.62, 0.92, 2.6, { r: 0.02, emissive: 0x554422 }), box(0.3, 0.14, 0.06, 0xfff2c4, 0.62, 0.92, 2.6, { r: 0.02, emissive: 0x554422 }), box(1.96, 0.16, 0.14, 0x2a2e33, 0, 0.6, 2.62, { r: 0.04 }),
    wheel(0.4, 0.3, -0.9, 0.4, 1.7), wheel(0.4, 0.3, 0.9, 0.4, 1.7), wheel(0.4, 0.3, -0.9, 0.4, -1.6), wheel(0.4, 0.3, 0.9, 0.4, -1.6));
  if (cargo) g.add(cargo);
  return g;
}
// a small van, heading +z
export function van({ body = 0xf3f3ee, stripe = 0x2f6fd0 } = {}) {
  return group(
    box(1.9, 0.3, 4.9, 0x2a2e33, 0, 0.5, 0, { r: 0.08 }), box(1.92, 1.35, 3.3, body, 0, 1.28, -0.72, { r: 0.18 }), box(1.9, 0.75, 1.5, body, 0, 0.98, 1.62, { r: 0.2 }),
    box(1.78, 0.62, 0.06, 0x23394f, 0, 1.56, 1.12, { r: 0.02, rough: 0.15, metal: 0.3, rx: -0.5 }), box(1.94, 0.16, 3.2, stripe, 0, 1.05, -0.72, { r: 0.02 }),
    box(0.3, 0.14, 0.06, 0xfff2c4, -0.62, 0.95, 2.37, { r: 0.02, emissive: 0x554422 }), box(0.3, 0.14, 0.06, 0xfff2c4, 0.62, 0.95, 2.37, { r: 0.02, emissive: 0x554422 }),
    wheel(0.38, 0.28, -0.9, 0.38, 1.55), wheel(0.38, 0.28, 0.9, 0.38, 1.55), wheel(0.38, 0.28, -0.9, 0.38, -1.55), wheel(0.38, 0.28, 0.9, 0.38, -1.55));
}
