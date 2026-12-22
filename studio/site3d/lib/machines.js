// Site machines and equipment for the site3d kit, built from boxes and cylinders. Units are metres; every object stands on y = 0.
import * as K from '/lib/stage.js';
const { THREE, box, cyl, group, mat } = K;
const YEL = 0xf2b01e, DARK = 0x2e3338, STEEL = 0x9aa3ab, BLUE = 0x2f6fd0, RUBBER = 0x24272b;

// A compact crawler drill rig. Its origin is the borehole axis at ground level; the rig stands behind it (towards -z).
// rig.mast pivots between lying back over the engine (rotation.x = -80 deg) and upright (0); rig.head slides on the mast.
export function drillRig() {
  const body = group(
    box(0.5, 0.58, 3.6, RUBBER, -0.86, 0.31, -2.85, { r: 0.22, rough: 0.9 }), box(0.5, 0.58, 3.6, RUBBER, 0.86, 0.31, -2.85, { r: 0.22, rough: 0.9 }),
    ...[-1, 1].flatMap(sx => [-4.2, -3.5, -2.85, -2.2, -1.5].map(z => cyl(0.19, 0.19, 0.56, 0x50565c, sx * 0.86, 0.31, z, { rz: Math.PI / 2, rough: 0.5, metal: 0.3 }))),
    box(1.3, 0.34, 3.2, DARK, 0, 0.74, -2.85, { r: 0.08 }),
    box(1.54, 1.0, 1.9, YEL, 0, 1.4, -3.6, { r: 0.14, rough: 0.5 }), box(1.58, 0.52, 0.06, 0x202428, 0, 1.42, -4.57, { r: 0.02 }),
    box(0.06, 0.56, 1.2, 0x202428, 0.78, 1.5, -3.6, { r: 0.02 }), box(0.06, 0.56, 1.2, 0x202428, -0.78, 1.5, -3.6, { r: 0.02 }),
    box(1.34, 0.46, 1.2, YEL, 0, 1.13, -2.0, { r: 0.1, rough: 0.5 }),
    box(0.5, 0.9, 0.56, DARK, -1.0, 1.36, -1.55, { r: 0.06 }), box(0.5, 0.06, 0.4, STEEL, -1.0, 1.84, -1.5, { r: 0.02, rx: -0.5, metal: 0.4, rough: 0.4 }),
    cyl(0.07, 0.07, 0.6, 0x3a3f45, 0.55, 2.15, -4.1), box(0.3, 0.9, 0.3, DARK, 0, 1.3, -0.95, { r: 0.05 }),
    cyl(0.07, 0.07, 0.75, STEEL, -0.95, 0.42, -0.62, { metal: 0.5, rough: 0.35 }), cyl(0.07, 0.07, 0.75, STEEL, 0.95, 0.42, -0.62, { metal: 0.5, rough: 0.35 }),
    box(0.42, 0.06, 0.42, DARK, -0.95, 0.04, -0.62, { r: 0.02 }), box(0.42, 0.06, 0.42, DARK, 0.95, 0.04, -0.62, { r: 0.02 }));
  const mast = new THREE.Group(); mast.position.set(0, 1.62, -0.95);                 // the pivot
  mast.add(
    box(0.38, 6.6, 0.34, DARK, 0, 1.86, 0.58, { r: 0.05 }), box(0.07, 6.3, 0.05, STEEL, -0.13, 1.86, 0.775, { r: 0.01, metal: 0.5, rough: 0.35 }), box(0.07, 6.3, 0.05, STEEL, 0.13, 1.86, 0.775, { r: 0.01, metal: 0.5, rough: 0.35 }),
    box(0.56, 0.32, 0.72, YEL, 0, 5.2, 0.74, { r: 0.07, rough: 0.5 }), cyl(0.17, 0.17, 0.08, STEEL, 0, 5.2, 1.0, { rz: Math.PI / 2, metal: 0.5, rough: 0.35 }),
    box(0.52, 0.14, 0.6, DARK, 0, -1.5, 0.62, { r: 0.03 }),
    cyl(0.055, 0.055, 2.3, STEEL, -0.27, 1.0, 0.25, { rx: -0.42, metal: 0.6, rough: 0.3 }), cyl(0.055, 0.055, 2.3, STEEL, 0.27, 1.0, 0.25, { rx: -0.42, metal: 0.6, rough: 0.3 }));
  const head = group(box(0.64, 0.62, 0.52, BLUE, 0, 0, 0.9, { r: 0.1, rough: 0.45 }), box(0.4, 0.3, 0.3, 0x1d4f9c, 0, 0.42, 0.9, { r: 0.06 }), cyl(0.15, 0.15, 0.34, 0x3a4148, 0, -0.44, 0.95, { metal: 0.5, rough: 0.4 }));
  mast.add(head);                                                   // head.position.y is its height above the pivot; the drill string hangs from z = 0.95 in mast space, i.e. z = 0 in rig space
  const rig = group(body, mast); rig.mast = mast; rig.head = head; rig.pivotY = 1.62;
  return rig;
}

// A continuous-flight auger string: the tip is at y = 0 and it reaches up by `length`.
export function auger(length = 19, r = 0.22, pitch = 0.42) {
  const pos = [], idx = [], n = Math.round(length / pitch * 14);
  for (let i = 0; i <= n; i++) { const a = i / 14 * 6.2832, y = i / 14 * pitch; pos.push(0.05 * Math.cos(a), y, 0.05 * Math.sin(a), r * Math.cos(a), y - 0.03, r * Math.sin(a)); }
  for (let i = 0; i < n; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  const clip = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0);    // nothing is drawn above y = clip.constant
  const m1 = new THREE.MeshStandardMaterial({ color: 0xb9c0c6, roughness: 0.5, metalness: 0.25, side: THREE.DoubleSide, clippingPlanes: [clip] });
  const m2 = new THREE.MeshStandardMaterial({ color: 0x8a9299, roughness: 0.5, metalness: 0.25, clippingPlanes: [clip] });
  const flights = new THREE.Mesh(g, m1), rod = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, length, 12), m2); rod.position.y = length / 2;
  const tip = new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.34, 10), m2); tip.rotation.x = Math.PI; tip.position.y = -0.1;
  for (const m of [flights, rod, tip]) { m.castShadow = true; m.receiveShadow = true; }
  const a = group(flights, rod, tip); a.clip = clip; return a;
}

// A grout plant on a skid: mixer, holding tank and pump. Origin under its middle; about 1.7 m x 2.6 m.
export function groutPlant() {
  const paddle = group(box(0.06, 0.5, 0.06, STEEL, 0, 1.62, 0, { r: 0.01, metal: 0.5 }), box(0.34, 0.2, 0.3, 0xe8641c, 0, 1.92, 0, { r: 0.05 }));
  const g = group(
    box(1.7, 0.14, 2.6, DARK, 0, 0.1, 0, { r: 0.04 }), cyl(0.56, 0.5, 1.05, 0xc9ced3, -0.2, 0.72, -0.55, { rough: 0.45, metal: 0.3 }), cyl(0.58, 0.58, 0.05, 0x8d949b, -0.2, 1.26, -0.55, { metal: 0.3 }),
    cyl(0.46, 0.42, 0.8, 0xc9ced3, 0.25, 0.6, 0.62, { rough: 0.45, metal: 0.3 }), box(0.66, 0.5, 0.56, 0xe8641c, -0.42, 0.44, 0.72, { r: 0.07 }), box(0.3, 0.7, 0.14, DARK, 0.62, 0.75, -0.2, { r: 0.03 }),
    cyl(0.05, 0.05, 0.5, STEEL, -0.42, 0.9, 0.72, { metal: 0.5 }));
  paddle.position.set(-0.2, 0, -0.55); g.add(paddle); g.paddle = paddle; return g;
}
export function ibc() {                                             // a 1000 litre water container in its cage, on a pallet
  return group(box(1.2, 0.14, 1.0, 0x8a6a45, 0, 0.07, 0, { r: 0.02 }), box(1.1, 1.0, 0.92, 0xeef3f6, 0, 0.66, 0, { r: 0.08, rough: 0.35 }),
    ...[0.38, 0.66, 0.94].map(y => box(1.16, 0.035, 0.98, 0x9aa3ab, 0, y, 0, { r: 0.01, metal: 0.4 })), ...[-0.4, 0, 0.4].map(x => box(0.035, 1.0, 0.98, 0x9aa3ab, x, 0.66, 0, { r: 0.01, metal: 0.4 })),
    cyl(0.09, 0.09, 0.06, 0x2a2e33, 0, 1.19, 0));
}
export function bags(nx = 3, ny = 3) {                              // a stack of cement bags on a pallet
  const g = group(box(1.3, 0.14, 1.0, 0x8a6a45, 0, 0.07, 0, { r: 0.02 }));
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) g.add(box(0.4, 0.15, 0.62, j % 2 ? 0xcfc8b8 : 0xd9d2c2, (i - (nx - 1) / 2) * 0.42, 0.22 + j * 0.155, (j % 2 ? 0.05 : -0.05), { r: 0.05, ry: j % 2 ? 0.06 : -0.04 }));
  return g;
}
export function pole(h = 8.5) {                                     // a wooden utility pole with a crossarm
  return group(cyl(0.1, 0.135, h, 0x6b5238, 0, h / 2, 0, { sides: 10, rough: 0.9 }), box(1.7, 0.1, 0.11, 0x5c4630, 0, h - 0.55, 0, { r: 0.02 }),
    ...[-0.7, 0, 0.7].map(x => cyl(0.045, 0.045, 0.14, 0xd9dde0, x, h - 0.43, 0, { rough: 0.3 })));
}
export function flag(color = 0xe23b2e) { return group(cyl(0.018, 0.018, 1.1, 0xf4f4f0, 0, 0.55, 0), box(0.34, 0.2, 0.012, color, 0.18, 0.98, 0, { r: 0, side: THREE.DoubleSide })); }
// the survey kit: a cable reel on a small stand
export function reel() {
  return group(box(0.5, 0.05, 0.4, DARK, 0, 0.03, 0, { r: 0.01 }), box(0.04, 0.5, 0.04, DARK, -0.2, 0.28, 0, { r: 0.01 }), box(0.04, 0.5, 0.04, DARK, 0.2, 0.28, 0, { r: 0.01 }),
    cyl(0.27, 0.27, 0.05, 0x2f6fd0, -0.14, 0.5, 0, { rz: Math.PI / 2 }), cyl(0.27, 0.27, 0.05, 0x2f6fd0, 0.14, 0.5, 0, { rz: Math.PI / 2 }), cyl(0.2, 0.2, 0.24, 0xf2b01e, 0, 0.5, 0, { rz: Math.PI / 2 }));
}
