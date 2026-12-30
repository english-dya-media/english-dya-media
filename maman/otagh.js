/* =====================================================================
   اتاق‌ها. دیوارِ پشت z=0 است و z به طرف ما زیاد می‌شود؛ هر چیزی که می‌شود به آن دست زد یک zone دارد:
   box  جعبه‌ای در فضا که روی صفحه لمس می‌شود [x0,x1,y0,y1,z0,z1]
   set  روشن/باز شدن یا نشدن (با ضربه)، drop  چیزی که رویش رها شود، at  جای فرود
   ===================================================================== */
const dot = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); };
function flower(g, x, y, r, n, c1, c2, c3, a = 0) {
  g.save(); g.translate(x, y); g.rotate(a); for (let i = 0; i < n; i++) { g.rotate(TAU / n); g.fillStyle = c1; g.beginPath(); g.ellipse(0, -r * .62, r * .3, r * .42, 0, 0, TAU); g.fill(); }
  dot(g, 0, 0, r * .42, c2); dot(g, 0, 0, r * .2, c3); g.restore();
}
/* فرش لچک‌ترنج: یک‌چهارم زمینه کشیده و قرینه می‌شود */
function drawRug(g, w, h, p, seed) {
  const R = rng(seed), u = w / 100, fr = u * 2.6;
  g.fillStyle = p.cream; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(90,60,40,.55)'; g.lineWidth = u * .28; // ریشه‌ها
  for (let x = u * .5; x < w; x += u * 1.15) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, fr); g.moveTo(x, h - fr); g.lineTo(x, h); g.stroke(); }
  const band = (i, c) => { i *= u; g.fillStyle = c; g.fillRect(i, fr + i, w - 2 * i, h - 2 * fr - 2 * i); };
  band(0, p.field); band(1.4, p.gold); band(2, p.navy); band(5, p.gold); band(5.6, p.red); band(16.4, p.gold); band(17, p.navy); band(20, p.gold); band(20.6, p.field);
  // حاشیه‌ی باریک: گل‌های ریز
  const around = (ins, step, f) => {
    const x0 = ins * u, y0 = fr + ins * u, x1 = w - x0, y1 = h - y0;
    const nx = max(2, round((x1 - x0) / (step * u))), ny = max(2, round((y1 - y0) / (step * u)));
    for (let i = 0; i < nx; i++) { f(lerp(x0, x1, i / nx), y0, 0, i); f(lerp(x1, x0, i / nx), y1, PI, i); }
    for (let i = 0; i < ny; i++) { f(x1, lerp(y0, y1, i / ny), PI / 2, i); f(x0, lerp(y1, y0, i / ny), -PI / 2, i); }
  };
  around(3.5, 2.6, (x, y, a, i) => dot(g, x, y, u * .62, i % 2 ? p.cream : p.teal));
  around(18.5, 2.6, (x, y, a, i) => dot(g, x, y, u * .6, i % 2 ? p.gold : p.cream));
  around(11, 9.4, (x, y, a, i) => { // حاشیه‌ی اصلی: گل شاه‌عباسی و پیچک
    g.save(); g.translate(x, y); g.rotate(a);
    g.strokeStyle = p.gold; g.lineWidth = u * .5; g.beginPath(); g.moveTo(-u * 4.7, 0); g.bezierCurveTo(-u * 2, -u * 5, u * 2, u * 5, u * 4.7, 0); g.stroke(); g.restore();
    if (i % 2) flower(g, x, y, u * 3.7, 8, p.navy, p.gold, p.cream, a);
    else flower(g, x, y, u * 4.4, 10, p.cream, p.teal, p.red, a);
  });
  // زمینه
  const fx = 20.6 * u, fy = fr + 20.6 * u, fw = w - 2 * fx, fh = h - 2 * fy, q = document.createElement('canvas');
  q.width = Math.ceil(fw / 2); q.height = Math.ceil(fh / 2);
  const k = q.getContext('2d');
  const vine = (x, y, a, s, curl, n, col) => {
    k.strokeStyle = col; k.lineWidth = u * .42; k.lineCap = 'round'; k.beginPath(); k.moveTo(x, y);
    const pts = [];
    for (let i = 0; i < n; i++) { a += curl; curl *= 1.035; x += cos(a) * s; y += sin(a) * s; k.lineTo(x, y); if (i % 6 === 3) pts.push([x, y, a]); }
    k.stroke();
    pts.forEach(([X, Y, A], i) => { k.fillStyle = i % 2 ? p.teal : p.leaf; k.save(); k.translate(X, Y); k.rotate(A + (i % 2 ? 1 : -1)); k.beginPath(); k.ellipse(u * 1.2, 0, u * 1.35, u * .55, 0, 0, TAU); k.fill(); k.restore(); });
    return [x, y];
  };
  for (let i = 0; i < 15; i++) {
    const x = R() * q.width, y = R() * q.height, e = vine(x, y, R() * TAU, u * .8, (R() < .5 ? 1 : -1) * (.05 + R() * .05), 34, p.gold);
    flower(k, x, y, u * (2 + R() * 1.2), 7, i % 3 ? p.cream : p.pink, p.gold, p.red, R() * 3);
    flower(k, e[0], e[1], u * 1.7, 6, i % 2 ? p.teal : p.pink, p.cream, p.navy);
  }
  // لچک گوشه‌ها
  const lob = (c, cx, cy, rx, ry, n, amp, col, out) => {
    c.beginPath(); for (let i = 0; i <= 160; i++) { const a = i / 160 * TAU, r = 1 + amp * abs(cos(a * n / 2)); c.lineTo(cx + cos(a) * rx * r, cy + sin(a) * ry * r); }
    c.closePath(); c.fillStyle = col; c.fill(); if (out) { c.strokeStyle = out; c.lineWidth = u * .8; c.stroke(); }
  };
  lob(k, 0, 0, u * 17, u * 21, 16, .13, p.navy, p.gold); lob(k, 0, 0, u * 11, u * 14, 16, .12, p.teal, p.cream);
  for (let i = 0; i < 5; i++) { const a = (i + .5) / 5 * PI / 2; flower(k, cos(a) * u * 14.6, sin(a) * u * 18.2, u * 1.7, 7, p.cream, p.gold, p.red); }
  flower(k, u * 4.4, u * 5.4, u * 4, 9, p.cream, p.gold, p.red);
  for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) { g.save(); g.translate(sx > 0 ? fx : w - fx, sy > 0 ? fy : h - fy); g.scale(sx, sy); g.drawImage(q, 0, 0); g.restore(); }
  // ترنج وسط و سرترنج‌ها
  const cx = w / 2, cy = h / 2, mr = min(fw * .36, fh * .26);
  for (const s of [-1, 1]) {
    const y = cy + s * mr * 1.78;
    lob(g, cx, y, mr * .24, mr * .34, 8, .2, p.navy, p.gold); flower(g, cx, y, mr * .2, 8, p.cream, p.teal, p.red);
    g.strokeStyle = p.gold; g.lineWidth = u; g.beginPath(); g.moveTo(cx, cy + s * mr * 1.3); g.lineTo(cx, cy + s * mr * 1.5); g.stroke();
  }
  lob(g, cx, cy, mr, mr * 1.2, 16, .15, p.navy, p.gold);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; flower(g, cx + cos(a) * mr * .86, cy + sin(a) * mr * 1.03, u * 1.9, 6, i % 2 ? p.pink : p.cream, p.gold, p.red, a); }
  lob(g, cx, cy, mr * .66, mr * .8, 12, .14, p.teal, p.cream);
  lob(g, cx, cy, mr * .42, mr * .52, 8, .16, p.red, p.gold); flower(g, cx, cy, mr * .4, 12, p.cream, p.gold, p.navy);
  // تار و پود
  g.globalAlpha = .07; g.fillStyle = '#000'; for (let y = 0; y < h; y += 3) g.fillRect(0, y, w, 1); g.globalAlpha = 1;
}
const RUG1 = { field: '#9d1c30', red: '#8a1528', navy: '#1b2a55', cream: '#f1ddb6', gold: '#d59a3c', teal: '#2b8f93', leaf: '#557a49', pink: '#e58f86' };
/* پتوی پلنگی */
function drawBlanket(g, w, h) {
  g.fillStyle = '#7d1526'; g.fillRect(0, 0, w, h);
  const L0 = min(w, h), b = L0 * .034; g.strokeStyle = '#d9a24a'; g.lineWidth = b * .5; g.strokeRect(b * 1.6, b * 1.6, w - b * 3.2, h - b * 3.2);
  for (let i = 0; i < 18; i++) { const t = (i + .5) / 18; for (const [x, y] of [[t * w, b * 3.3], [t * w, h - b * 3.3], [b * 3.3, t * h], [w - b * 3.3, t * h]]) flower(g, x, y, b * 1.25, 6, i % 2 ? '#e8b7a0' : '#d9a24a', '#7d1526', '#f4dfc0'); }
  const m = b * 5.2, gr = g.createLinearGradient(0, m, 0, h - m); gr.addColorStop(0, '#e9cfa0'); gr.addColorStop(.55, '#c99455'); gr.addColorStop(1, '#6d7a3a');
  g.fillStyle = gr; g.fillRect(m, m, w - 2 * m, h - 2 * m); g.strokeStyle = '#4a1019'; g.lineWidth = b * .45; g.strokeRect(m, m, w - 2 * m, h - 2 * m);
  g.save(); g.beginPath(); g.rect(m, m, w - 2 * m, h - 2 * m); g.clip();
  const R = rng(5); g.fillStyle = '#51672f';
  for (let i = 0; i < 90; i++) { const x = m + R() * (w - 2 * m), y = h - m - R() * h * .16; g.beginPath(); g.moveTo(x - 5, h - m); g.quadraticCurveTo(x, y, x + R() * 20 - 10, y - 12); g.lineTo(x + 6, h - m); g.fill(); }
  for (const [x, y, r] of [[.24, .22, .07], [.78, .2, .08], [.2, .74, .075], [.82, .78, .085]]) flower(g, x * w, y * h, r * L0 * 1.25, 9, '#a92a3c', '#f0c25c', '#7d1526');
  // سر پلنگ
  const cx = w / 2, cy = h * .5, r = L0 * .245, fur = '#e58a2c', dark = '#2a1410';
  for (const s of [-1, 1]) { dot(g, cx + s * r * .78, cy - r * .78, r * .34, fur); dot(g, cx + s * r * .78, cy - r * .76, r * .19, dark); }
  g.fillStyle = fur; g.beginPath(); g.ellipse(cx, cy, r * 1.08, r, 0, 0, TAU); g.fill();
  g.fillStyle = '#fbead0'; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(cx + s * r * .3, cy + r * .42, r * .38, r * .32, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(cx + s * r * .44, cy - r * .3, r * .24, r * .2, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(cx + s * r * .92, cy + r * .3, r * .2, r * .34, s * .5, 0, TAU); g.fill(); }
  g.strokeStyle = dark; g.lineCap = 'round'; g.lineWidth = r * .085;
  const L = (a, b, c, d, e, f) => { g.beginPath(); g.moveTo(cx + a * r, cy + b * r); g.quadraticCurveTo(cx + c * r, cy + d * r, cx + e * r, cy + f * r); g.stroke(); };
  for (const s of [-1, 1]) { L(s * .16, -.95, s * .12, -.75, s * .2, -.58); L(s * .4, -.88, s * .34, -.72, s * .44, -.58); L(s * 1.02, -.12, s * .82, -.12, s * .72, -.02); L(s * 1.05, .14, s * .86, .1, s * .74, .16); L(s * .98, .42, s * .82, .36, s * .7, .4); }
  L(0, -.95, .02, -.75, 0, -.52);
  for (const s of [-1, 1]) { g.fillStyle = '#ffd84d'; g.beginPath(); g.ellipse(cx + s * r * .42, cy - r * .14, r * .17, r * .15, 0, 0, TAU); g.fill(); dot(g, cx + s * r * .42, cy - r * .13, r * .085, dark); dot(g, cx + s * r * .45, cy - r * .17, r * .03, '#fff'); }
  g.fillStyle = '#d96a6a'; g.beginPath(); g.moveTo(cx - r * .16, cy + r * .16); g.lineTo(cx + r * .16, cy + r * .16); g.lineTo(cx, cy + r * .34); g.fill();
  g.lineWidth = r * .05; L(0, .34, .02, .5, -.22, .54); L(0, .34, -.02, .5, .22, .54);
  g.lineWidth = r * .025; g.strokeStyle = '#fff7e8'; for (const s of [-1, 1]) for (const k of [-.06, .04, .14]) L(s * .5, .4 + k, s * .9, .36 + k * 1.6, s * 1.3, .42 + k * 3);
  g.restore();
}

const flat = c => lam({ color: c });

/* هر جا وقتی ساخته می‌شود که اولین بار واردش شویم. mood: نور و رنگ همان‌جا (MOOD در sahne.js)، tut: سه دستورِ یاد دادنِ بازی */
const ROOMS = [];
class Room {
  constructor(id, name, en, make, o = {}) { Object.assign(this, { id, name, en, make, zones: {}, anim: [], slots: [], built: false, mood: 'home' }, o); ROOMS.push(this); }
  build() { if (this.built) return this; this.built = true; this.g = new T3.Group(); this.g.visible = false; scene.add(this.g); this.b = new Geo(); this.make(this); return this; }
  /* جایی که مدتی به آن سر نزده‌ایم از حافظه‌ی گوشی پاک می‌شود و دفعه‌ی بعد از نو ساخته می‌شود */
  drop() { if (!this.built) return; scene.remove(this.g); this.g.traverse(m => { if (m.isInstancedMesh) m.dispose(); if (m.geometry) m.geometry.dispose(); const t = m.material; if (t && t.map) t.map.dispose(); if (t && t.isShaderMaterial) t.dispose(); }); Object.assign(this, { built: false, zones: {}, anim: [], slots: [], folks: [], g: null, b: null, reset: null, leave: null, hour: null, lit: null, items: [], kept: [] }); }
  zone(id, o) { const q = SPOTS[this.id] && SPOTS[this.id].Z[id]; if (q && !o.en) Object.assign(o, { en: q.en, fa: q.fa }); o.id = id; o.on = !!o.start; o.n = 0; this.zones[id] = o; return o; }
  toy(f, x = 0, y = 0, z = 0) { const t = toy(f); t.position.set(x, y, z); this.g.add(t); return t; }
  add(...m) { this.g.add(...m); return m[0]; }
  floor(tex, o = {}) { this.add(panel(tex, 24, 12, 0, 0, 6, { floor: 1 })); }
  wall(tex, h = 9) { this.add(panel(tex, 24, h, 0, h / 2, 0)); }
  done() { this.add(this.b.mesh(M.vert)); this.b = null; if (this.lit) { const m = this.add(new T3.Mesh(this.lit.geometry(), M.glow.clone())), q = [[.62, .82, 1], [1.5, 1.15, .7], [2.3, 1.75, .8]]; this.lit = null; this.anim.push(() => { const h = Look.uDay.value < .5 ? 2 : Look.uHour.value; m.material.color.setRGB(...q[h]); }); } }
}
/* منظره‌ی بیرون پنجره: آسمون، دماوند، خونه‌ها */
const viewTex = canvasTex(256, 192, (g, w, h) => {
  const s = g.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#5ec3f2'); s.addColorStop(1, '#d9f3ff'); g.fillStyle = s; g.fillRect(0, 0, w, h);
  g.fillStyle = '#7d9cc4'; g.beginPath(); g.moveTo(0, 150); g.lineTo(60, 112); g.lineTo(96, 128); g.lineTo(150, 40); g.lineTo(208, 122); g.lineTo(256, 104); g.lineTo(256, 192); g.lineTo(0, 192); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(150, 40); g.lineTo(176, 77); g.lineTo(164, 73); g.lineTo(154, 86); g.lineTo(142, 72); g.lineTo(126, 80); g.fill();
  for (const [x, y, r] of [[40, 42, 13], [56, 36, 17], [75, 43, 12], [214, 30, 10], [226, 25, 13], [240, 31, 9]]) dot(g, x, y, r, '#ffffff');
  for (const [x, y, w2, c] of [[0, 146, 62, '#e8a35c'], [58, 156, 54, '#f3c98a'], [108, 148, 60, '#d98a4e'], [164, 158, 46, '#f0bd78'], [206, 144, 60, '#e39a56']]) { g.fillStyle = c; g.fillRect(x, y, w2, 60); g.fillStyle = '#5b6f9c'; for (let i = 0; i < 3; i++) g.fillRect(x + 7 + i * 16, y + 10, 9, 13); }
});
const viewMat = new T3.MeshBasicMaterial({ map: viewTex });
/* شیشه‌ی پنجره */
const glassMat = new T3.MeshBasicMaterial({ color: '#d6f1ff', transparent: true, opacity: .36, depthWrite: false });
const waterMat = lam({ color: '#7fd4ff', transparent: true, opacity: .82, emissive: '#2a8fd0', emissiveIntensity: .35 }, { st: 'wet' });

/* ---------------------------------------------------------------------
   آشپزخونه
   --------------------------------------------------------------------- */
const kitchen = new Room('kitchen', 'آشپزخونه', 'The kitchen', R => {
  const b = R.b, TEAL = '#1f9c95', TEAL2 = '#45bdb3';
  // کف: کاشی سفید و فیروزه‌ای، دیوار: لیمویی با ردیف کاشی
  const tile = canvasTex(256, 256, (g, w) => { const s = w / 2; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const x = i * s, y = j * s; g.fillStyle = '#f7f6ec'; g.fillRect(x, y, s, s); g.save(); g.translate(x + s / 2, y + s / 2); g.fillStyle = '#35aaa3'; for (let k = 0; k < 4; k++) { g.rotate(PI / 2); g.beginPath(); g.moveTo(-s / 2, -s / 2); g.lineTo(-s * .16, -s / 2); g.lineTo(-s / 2, -s * .16); g.fill(); } g.rotate(PI / 4); g.fillStyle = '#ffc247'; g.fillRect(-s * .1, -s * .1, s * .2, s * .2); g.restore(); g.strokeStyle = 'rgba(60,90,90,.25)'; g.lineWidth = 2; g.strokeRect(x, y, s, s); } }, { repeat: [20, 10] });
  R.floor(tile);
  R.wall(canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#ffe9a6'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffe293'; g.fillRect(0, 0, w / 2, h); for (const [x, y, a] of [[64, 60, .4], [192, 124, -.5], [64, 188, -.3], [192, 252, .5], [192, -4, .5]]) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = '#ffc62e'; g.beginPath(); g.ellipse(0, 0, 17, 12, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(17, 0, 5, 4, 0, 0, TAU); g.fill(); g.fillStyle = '#fff0b0'; g.beginPath(); g.ellipse(-4, -4, 6, 3, 0, 0, TAU); g.fill(); g.fillStyle = '#7cc04e'; g.beginPath(); g.ellipse(-19, -9, 10, 5, -.6, 0, TAU); g.fill(); g.restore(); } }, { repeat: [14, 5.3] }));
  R.add(panel(canvasTex(512, 256, (g, w, h) => {
    const s = 64; for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { const k = (x / s + y / s) % 2; g.fillStyle = k ? '#ffffff' : '#eaf7f4'; g.fillRect(x, y, s, s); g.strokeStyle = '#bfded8'; g.lineWidth = 3; g.strokeRect(x, y, s, s); if ((x / s * 3 + y / s * 5) % 8 === 1) flower(g, x + s / 2, y + s / 2, 21, 6, '#ff7f9f', '#ffd14d', '#e2334d'); else if (!k) { dot(g, x + s / 2, y + s / 2, 5, '#35aaa3'); } }
  }, { repeat: [6, 1] }), 24, 1.75, 0, .875, .012)); b.box('#ffffff', 24, .07, .05, 0, 1.72, .02);

  /* یخچال */
  const fx = -1.72, fw = .98, fh = 2.12, fd = .78;
  b.box('#dfe9ea', fw, fh, .06, fx, 0, .1); b.box('#e9f1f1', .06, fh, fd, fx - fw / 2 + .03, 0, .45); b.box('#e9f1f1', .06, fh, fd, fx + fw / 2 - .03, 0, .45); b.box('#e9f1f1', fw, .06, fd, fx, fh - .06, .45); b.box('#cbd9dc', fw, .16, fd, fx, 0, .45);
  for (const y of [.62, 1.08, 1.54]) b.box('#bfe3f2', fw - .12, .03, fd - .12, fx, y, .44);
  b.cyl('#e2334d', .08, .08, .2, fx - .26, .65, .5); b.cyl('#ffffff', .085, .085, .03, fx - .26, .85, .5); b.ball('#ff8a1c', .1, fx - .02, .75, .5); b.ball('#ff8a1c', .1, fx + .17, .75, .5); b.ball('#ffa63a', .1, fx + .07, .9, .48);
  b.box('#7cc55f', .34, .16, .3, fx - .12, 1.11, .5, { r: .07 }); b.cyl('#8fd0ea', .07, .08, .26, fx + .26, 1.11, .52); b.cyl('#ffd52e', .1, .13, .14, fx - .2, 1.57, .5); b.box('#c98a4b', .28, .15, .26, fx + .18, 1.57, .5, { r: .05 }); b.box('#ff9fc4', .3, .2, .3, fx - .1, .17, .5, { r: .04 }); b.ball('#4faa3c', .13, fx + .25, .3, .5);
  const door = R.toy((q, d) => { q.box('#f7fbfa', fw + .03, fh - .15, .13, fw / 2, .16, 0, { r: .05 }); d.box('#cfdadd', fw - .02, .016, .012, fw / 2, 1.42, .068); q.box('#9fb0b8', .045, .42, .05, fw - .1, 1.52, .09, { r: .02 }); q.box('#9fb0b8', .045, .42, .05, fw - .1, .92, .09, { r: .02 }); for (const [x, y, c] of [[.24, 1.92, '#e2334d'], [.42, 1.78, '#2f7fe0'], [.3, .98, '#ffb52e'], [.62, 1.7, '#ff7fae']]) d.ball(c, .042, x, y, .07, { sz: .4, s: 10 }); d.box('#fff3a8', .2, .2, .01, .24, 1.68, .07, { rz: .06 }); d.box('#e2334d', .12, .014, .01, .24, 1.8, .076, { rz: .06 }); d.box('#8a7a3a', .13, .012, .01, .24, 1.75, .076, { rz: .06 }); d.box('#ffffff', fw - .08, fh - .22, .02, fw / 2, .19, -.07); }, fx - fw / 2, 0, fd + .1);
  const fridgeGlow = R.add(new T3.PointLight('#dff4ff', 0, 2.6, 1.6)); fridgeGlow.position.set(fx + .1, 1.2, 1.25);
  const swing = (k) => { door.rotation.y = -1.95 * k; fridgeGlow.intensity = 2.4 * k; };
  R.zone('fridge', { en: 'fridge', fa: 'یخچال', box: [fx - fw / 2, fx + fw / 2, .1, fh, .8, .95], toys: [door], at: [fx, 1.1, .5], sfx: ['fridgeOpen', 'fridgeShut'],
    set(v) { const a = this.k || 0; return tween(.35, k => { this.k = lerp(a, v ? 1 : 0, k); swing(this.k); }, v ? ease.back : ease.io); },
    async drop(it) { const was = this.on; if (!was) { SFX.fridgeOpen(); this.set(true); await wait(.14); } await R.toss(it, [fx - .05, 1.12, .55], .42, .6); it.visible = false; if (!was) { await wait(.12); await this.set(false); SFX.fridgeShut(); } } });

  /* کابینت، سینک، شیر آب */
  const cx = -.05, cw = 2.24, ch = .98, cd = .72;
  b.box(TEAL, cw, ch - .14, cd, cx, .1, cd / 2); b.box('#157a74', cw, .1, cd - .08, cx, 0, cd / 2 - .04); b.box('#fffaf0', cw + .06, .08, cd + .08, cx, ch - .06, cd / 2 + .02, { r: .025 });
  for (const X of [-.92, -.4]) { b.box(TEAL2, .47, .7, .03, X, .17, cd, { r: .012 }); b.box('#ffd24d', .035, .16, .04, X + (X < -.6 ? .17 : -.17), .52, cd + .03, { r: .014 }); }
  for (const y of [.14, .4]) { b.box(TEAL2, .9, .22, .03, .56, y, cd, { r: .012 }); b.box('#ffd24d', .2, .035, .04, .56, y + .1, cd + .03, { r: .014 }); }
  const sx = -.62; b.box('#aebcc6', .84, .03, .52, sx, ch + .005, .4, { r: .014 }); b.box('#6d7f8c', .7, .02, .38, sx, ch + .022, .41, { r: .009 }); b.box('#8d9eaa', .6, .012, .3, sx, ch + .036, .42);
  const tapT = R.toy((q, d) => { q.cyl('#d5dee6', .055, .07, .07, 0, 0, 0); q.tube('#d5dee6', [[0, .04, 0], [0, .34, 0], [0, .47, .07], [0, .47, .2], [0, .36, .25]], .036, { s: 12, n: 26 }); d.cyl('#8fa1ae', .03, .03, .012, 0, .345, .25); }, sx, ch, .17);
  const knob = R.toy((q, d) => { q.box('#e2334d', .19, .05, .05, 0, -.025, 0, { r: .022 }); q.box('#e2334d', .05, .05, .19, 0, -.025, 0, { r: .022 }); d.ball('#ffffff', .03, 0, .02, 0, { sy: .5 }); }, sx + .17, ch + .12, .17); b.cyl('#d5dee6', .03, .035, .1, sx + .17, ch, .17);
  const jet = new T3.Mesh(new T3.CylinderGeometry(.028, .04, .34, 12), waterMat); jet.position.set(sx, ch + .19, .42); jet.visible = false; const pool = new T3.Mesh(new T3.CylinderGeometry(.5, .5, .02, 30), waterMat); pool.scale.set(.66, 1, .36); pool.position.set(sx, ch + .05, .42); pool.visible = false; R.add(jet, pool);
  R.zone('water', { en: 'water', fa: 'آب', box: [sx - .16, sx + .3, ch, ch + .56, .15, .45], toys: [tapT, knob], pad: 6, sfx: ['tapOn', 'tapOff'],
    set(v) { const a = this.k || 0; if (v) { jet.visible = pool.visible = true; } SFX.water(v); return tween(.35, k => { this.k = lerp(a, v ? 1 : 0, k); knob.rotation.y = this.k * 2.4; jet.scale.set(this.k, 1, this.k); pool.scale.set(.66 * this.k + .001, 1, .36 * this.k + .001); }).then(() => { if (!this.on) jet.visible = pool.visible = false; }); } });
  R.anim.push(t => { if (jet.visible) { jet.scale.y = 1 + .05 * sin(t * 40); pool.position.y = ch + .05 + .006 * sin(t * 9); } });
  R.zone('sink', { en: 'sink', fa: 'سینک', tapTo: 'water', box: [sx - .46, sx + .46, ch - .05, ch + .5, .15, .75], toys: [tapT], at: [sx, ch + .1, .42],
    async drop(it) { await R.toss(it, [sx, ch + .1, .5], .4, .55, .8); jet.visible = pool.visible = true; jet.scale.set(1, 1, 1); pool.scale.set(.66, 1, .36); SFX.wash(); for (let i = 0; i < 9; i++) FX.bubble(sx + (Math.random() - .5) * .6, ch + .15, .45 + Math.random() * .2, i * .06); const y = it.position.y; await tween(.85, (k, q) => { it.rotation.y = q * TAU * 2; it.position.y = y + .06 * abs(sin(q * 16)); }); if (!R.zones.water.on) jet.visible = pool.visible = false; FX.stars(sx, ch + .4, .6, 6); await R.home(it); } });

  /* کشو */
  const dy = .68, drawer = R.toy((q, d) => { q.box('#ffb93b', .94, .24, .05, 0, 0, 0, { r: .022 }); q.box('#e08a12', .26, .045, .06, 0, .1, .04, { r: .02 }); d.box('#c98a3f', .84, .03, .56, 0, .03, -.3); d.box('#d99a4c', .03, .17, .56, -.42, .03, -.3); d.box('#d99a4c', .03, .17, .56, .42, .03, -.3); }, .56, dy, cd + .02);
  R.zone('drawer', { en: 'drawer', fa: 'کشو', box: [.07, 1.05, dy - .1, dy + .3, cd, cd + .3], toys: [drawer], at: [.56, dy + .1, cd + .2],
    async drop(it) { SFX.drawer(); await tween(.22, k => { drawer.position.z = cd + .02 + .44 * k; }, ease.out); await R.toss(it, [.56, dy + .1, cd + .24], .38, .6, .85); it.visible = false; SFX.clink(); await tween(.24, k => { drawer.position.z = cd + .02 + .44 * (1 - k); }, ease.in); SFX.thud(); } });
  // سماور و قوری روی کابینت
  b.at(.62, ch + .02, .36, 0, k => { k.cyl('#c98a1a', .13, .16, .06, 0, 0, 0); k.lathe('#ffc845', [[.05, .05], [.1, .07], [.2, .2], [.2, .34], [.13, .46], [.15, .49], [0, .5]], 0, 0, 0); k.cyl('#c98a1a', .02, .02, .12, 0, .13, .24, { rx: PI / 2 }); for (const s of [-1, 1]) k.torus('#c98a1a', .055, .016, s * .22, .29, 0, { ry: 0 }); k.ball('#ffffff', .12, 0, .6, 0, { sy: .82 }); k.cyl('#e2334d', .03, .05, .03, 0, .68, 0); k.tube('#ffffff', [[.09, .58, 0], [.17, .62, 0], [.2, .7, 0]], .022, { n: 8 }); for (let i = 0; i < 5; i++) k.ball('#e2334d', .022, sin(i * .5 - 1) * .115, .6, cos(i * .5 - 1) * .115, { s: 8 }); });
  b.cyl('#ff7a4a', .11, .08, .16, .98, ch + .02, .32); for (let i = 0; i < 9; i++) b.ball(i % 2 ? '#3f9a4b' : '#5cb85a', .075, .98 + cos(i * 2.4) * .09, ch + .26 + (i % 3) * .05, .32 + sin(i * 2.4) * .08, { s: 10 });

  /* پنجره */
  const wx = -.18, wy = 1.86, ww = 1.36, wh = .98; R.add(new T3.Mesh(new T3.PlaneGeometry(ww, wh), viewMat)).position.set(wx, wy + wh / 2, .02);
  b.box('#ffffff', ww + .2, .1, .16, wx, wy + wh, .06, { r: .02 }); b.box('#ffffff', ww + .34, .08, .26, wx, wy - .08, .11, { r: .025 }); for (const s of [-1, 1]) b.box('#ffffff', .1, wh, .14, wx + s * (ww / 2 + .05), wy, .06);
  const leaf = s => { const t = R.toy((q, d) => { const W = ww / 2; for (const x of [.035, W - .035]) q.box('#ffffff', .07, wh, .05, s * x, 0, 0, { r: .015 }); for (const y of [0, wh / 2 - .025, wh - .07]) q.box('#ffffff', W, y > 0 && y < .8 ? .05 : .07, .05, s * W / 2, y, 0, { r: .015 }); d.box('#ffb93b', .05, .05, .05, s * (W - .05), wh / 2 - .1, .04); }, wx - s * ww / 2, wy, .15); const g = new T3.Mesh(new T3.PlaneGeometry(ww / 2, wh), glassMat); g.position.set(s * ww / 4, wh / 2, 0); t.add(g); return t; }, wl = leaf(1), wr = leaf(-1);
  for (const s of [-1, 1]) { const t = R.toy(q => { q.sheet(14, 6, (u, v) => { const n = .3 * (1 - .35 * sin(v * PI)); return [s * (u - .5) * n, -v * (wh + .16), .035 * sin(u * PI * 5) + .02]; }, (u, v) => v > .9 ? '#ffffff' : floor(u * 5.99) % 2 ? '#ff8f8a' : '#ff6f6f'); }, wx + s * (ww / 2 + .02), wy + wh + .06, .22); t.fill.material = M.two; t.line.visible = false; R.anim.push(tt => { t.rotation.x = R.zones.window.on ? -.1 - .1 * sin(tt * 3 + s) : 0; t.rotation.z = R.zones.window.on ? s * .1 * (1 + sin(tt * 2.4)) : 0; }); }
  R.zone('window', { en: 'window', fa: 'پنجره', box: [wx - ww / 2 - .1, wx + ww / 2 + .1, wy - .05, wy + wh + .05, .1, .2], toys: [wl, wr], sfx: ['winOpen', 'winShut'],
    set(v) { const a = this.k || 0; if (v) FX.wind(wx, wy + .5, .4); return tween(.45, k => { this.k = lerp(a, v ? 1 : 0, k); wl.rotation.y = -2.1 * this.k; wr.rotation.y = 2.1 * this.k; }, v ? ease.back : ease.io); } });

  // ساعت دیواری
  b.cyl('#2f7fe0', .25, .25, .05, 1.0, 2.62 - .025, .04, { rx: PI / 2, s: 30 }); b.cyl('#ffffff', .2, .2, .02, 1.0, 2.62 - .01, .07, { rx: PI / 2, s: 30 }); for (let i = 0; i < 12; i++) b.box('#2a2028', .014, i % 3 ? .02 : .04, .01, 1.0 + sin(i * PI / 6) * .165, 2.62 + cos(i * PI / 6) * .165 - .015, .084, { rz: -i * PI / 6 }); b.box('#2a2028', .022, .1, .01, 1.0, 2.61, .088, { rz: .02 }); b.box('#2a2028', .018, .14, .01, 1.05, 2.555, .09, { rz: -2.0 }); b.ball('#e2334d', .022, 1.0, 2.62, .092, { sz: .5 });

  /* چراغ */
  lampPendant(R, -1.12, 2.42, 1.5, '#ff7a4a');

  /* سطل آشغال */
  const bx = -1.93, bz = 2.2, bin = R.toy((q, d) => { q.lathe('#5b6fd6', [[0, 0], [.27, 0], [.3, .04], [.33, .72], [.31, .74], [0, .74]], 0, 0, 0, { s: 28 }); d.torus('#8c9cf0', .318, .02, 0, .5, 0, { rx: PI / 2 }); d.torus('#8c9cf0', .3, .02, 0, .2, 0, { rx: PI / 2 }); d.box('#2f3a86', .16, .05, .14, 0, .02, .33, { r: .02 }); for (let i = 0; i < 3; i++) d.tilt(0, .36, .315, 0, 0, i * TAU / 3, k => { k.box('#ffffff', .1, .028, .01, 0, .055, 0, { r: .004 }); k.cone('#ffffff', .04, .05, .07, .043, 0, { rz: -PI / 2 - .4, s: 3, sz: .3 }); }); }, bx, 0, bz), lid = R.toy((q, d) => { q.dome('#7486ea', .345, 0, 0, .33, { sy: .32 }); q.cyl('#7486ea', .345, .345, .03, 0, -.02, .33); q.ball('#2f3a86', .045, 0, .12, .33); }, bx, .75, bz - .33);
  R.zone('bin', { en: 'trash can', fa: 'سطل آشغال', box: [bx - .36, bx + .36, 0, .92, bz, bz + .3], toys: [bin, lid], at: [bx, .8, bz],
    async drop(it) { SFX.squeak(); tween(.18, k => { lid.rotation.x = -1.5 * k; }, ease.out); await R.toss(it, [bx, .55, bz], .45, .75, .6); it.visible = false; SFX.bin(); await tween(.3, k => { lid.rotation.x = -1.5 * (1 - k); }, ease.bounce); FX.puff(bx, .85, bz + .1); } });

  /* میز با رومیزی چهارخونه */
  const tx = -.42, tz = 3.5, tw = 2.62, td = 1.84, th = .84;
  const cloth = canvasTex(512, 300, (g, w, h) => { const n = 14, s = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < 9; j++) { g.fillStyle = (i + j) % 2 ? '#ff5a4f' : '#fffaf0'; g.fillRect(i * s, j * s, s, s); } g.fillStyle = 'rgba(180,20,30,.12)'; for (let i = 0; i < n; i += 2) g.fillRect(i * s, 0, s, h); });
  b.box('#fffaf0', tw, .05, td, tx, th - .05, tz, { r: .024 }); R.add(panel(cloth, tw - .02, td - .02, tx, th + .004, tz, { floor: 1 }));
  R.add(panel(canvasTex(512, 64, (g, w, h) => { const n = 14, s = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) { g.fillStyle = (i + j) % 2 ? '#e8463c' : '#f3e8d6'; g.fillRect(i * s, j * s, s, s); } }), tw - .02, .27, tx, th - .14, tz + td / 2 + .004)); for (const X of [-1, 1]) for (const Z of [-1, 1]) b.cyl('#a5673a', .06, .045, th - .05, tx + X * (tw / 2 - .16), 0, tz + Z * (td / 2 - .16));
  R.slots = []; for (const z of [tz - .42, tz + .47]) for (let i = 0; i < 4; i++) R.slots.push([tx - .93 + i * .62, th, z]);
  R.reset = () => { drawer.position.z = cd + .02; lid.rotation.x = 0; jet.visible = pool.visible = false; };
  R.cat = [-1.5, 0, 5.35, .3]; R.dad = [1.5, .46, 3.75, -.28]; R.mom = [1.5, 1.32]; R.table = th;
  // قفسه‌ی بالا با شیشه‌ها و دیگ‌های مسی، ریسه‌ی سیر و فلفل
  for (const [y, X, W] of [[3.24, -.5, 3.3], [4.2, -.5, 3.3]]) { b.box('#c98a4b', W, .08, .42, X, y, .22, { r: .02, m: 'wood' }); for (const s of [-1, 1]) b.box('#a5673a', .07, .24, .34, X + s * (W / 2 - .3), y - .22, .18, { r: .02, m: 'wood' }); b.sheet(40, 2, (u, v) => [X - W / 2 + u * W, y - v * .13 * (.55 + .45 * abs(sin(u * PI * 12))), .438], (u, v) => v > .6 ? '#ff6f6f' : '#ffffff'); }
  { const q = rng(23), J = ['#e2334d', '#ff9a1c', '#5cb85a', '#8a3fd0', '#ffcf33', '#c9693f']; for (let i = 0; i < 8; i++) { const x = -1.95 + i * .27; b.lathe('#dff4fa', [[0, 0], [.095, 0], [.105, .03], [.105, .24], [.08, .28], [0, .28]], x, 3.32, .24, { s: 18, m: 'wet' }); b.lathe(J[i % 6], [[0, .02], [.09, .02], [.098, .05], [.098, .1 + q() * .12], [0, .11 + q() * .1]], x, 3.32, .245, { s: 16 }); b.cyl('#ffcf33', .086, .086, .06, x, 3.6, .24, { s: 18 }); } for (const [x, r] of [[.34, .16], [.72, .2]]) { b.lathe('#d9702c', [[0, 0], [r * .8, 0], [r, .05], [r * 1.02, .22], [r * .96, .22], [0, .05]], x, 3.32, .24, { s: 26, m: 'gold' }); for (const s of [-1, 1]) b.torus('#d9702c', .045, .015, x + s * (r + .03), 3.46, .24, { rx: PI / 2, s: 12, m: 'gold' }); }
    for (let i = 0; i < 4; i++) { b.tilt(-1.75 + i * .52, 4.5, .16, -.16, 0, 0, k => { k.cyl('#ffffff', .23, .23, .025, 0, 0, 0, { rx: PI / 2, s: 32, m: 'china' }); k.torus(['#2f7fe0', '#e2334d', '#20a69a', '#ff8a1c'][i], .19, .016, 0, .0125, .016, { s: 32 }); for (let j = 0; j < 6; j++) k.ball(['#2f7fe0', '#e2334d', '#20a69a', '#ff8a1c'][i], .03, cos(j * PI / 3) * .09, .0125 + sin(j * PI / 3) * .09, .016, { sz: .2, s: 8 }); }); } b.lathe('#2f9fb8', [[0, 0], [.13, 0], [.2, .14], [.16, .3], [.08, .4], [.1, .46], [0, .46]], .55, 4.28, .24, { s: 26, m: 'china' }); clump(b, .55, 4.9, .24, .2, 7, 5, LEAF);
    for (let i = 0; i < 9; i++) { b.ball(i % 2 ? '#fff6e8' : '#f3e4f0', .062, 1.42 + (i % 2 ? .045 : -.045), 3.74 - i * .085, .14, { sy: .9, s: 12 }); b.cap('#e2334d', .026, .11, 1.74 + (i % 2 ? .05 : -.05), 3.74 - i * .085, .13, { rz: i % 2 ? -.7 : .7 }); } for (const x of [1.42, 1.74]) b.tube('#8a5a32', [[x, 3.98, .06], [x, 3.8, .12], [x, 3.0, .12]], .012, { s: 5 }); }
  shaft(R, wx, wy + wh / 2, ww); let kt = 0; R.anim.push((t, dt) => { if ((kt -= dt) < 0) { kt = .5; FX.put(.62 + (Math.random() - .5) * .06, ch + .78, .42, .05, .28, .02, .06, 1.8, '#ffffff', { w: 2 }); } });
  // صندلی بابا
  b.at(1.52, 0, 3.5, -.28, k => { k.box('#e08a3a', .78, .1, .72, 0, .48, 0, { r: .045 }); k.box('#e08a3a', .78, .9, .1, 0, .5, -.36, { r: .045 }); for (const X of [-.32, .32]) for (const Z of [-.28, .28]) k.cyl('#a5673a', .045, .035, .5, X, 0, Z); });
  R.done();
}, { tut: ['window1', 'fish-cat', 'pot-head'] });

/* چراغ آویز؛ نور واقعی خانه را هم عوض می‌کند */
function lampPendant(R, x, y, z, c) {
  const t = R.toy((q, d) => { q.lathe(c, [[.07, .25], [.3, .0], [.33, .0], [.31, .05], [.1, .29], [.04, .3]], 0, 0, 0, { s: 28 }); d.torus('#fff3d0', .315, .018, 0, .01, 0, { rx: PI / 2 }); d.cyl('#5b3a2a', .012, .012, 9, 0, .3, 0, { s: 6 }); d.cyl('#5b3a2a', .05, .05, .08, 0, .28, 0); }, x, y, z);
  const bulb = new T3.Mesh(new T3.SphereGeometry(.13, 20, 14), new T3.MeshBasicMaterial({ color: '#fff6c0' })); bulb.position.y = .03; t.add(bulb);
  R.zone('light', { en: 'light', fa: 'چراغ', start: true, box: [x - .34, x + .34, y - .14, y + .4, z - .1, z + .1], toys: [t], pad: 8, sfx: ['click', 'click'],
    set(v) { bulb.material.color.set(v ? '#fff6c0' : '#8d8796'); t.vel = .5; return Light.go(v); } });
  R.anim.push((tt, dt) => { t.vel = (t.vel || 0) * (1 - 1.4 * dt); t.rotation.z = t.vel * sin(tt * 6); });
}

/* ---------------------------------------------------------------------
   هال
   --------------------------------------------------------------------- */
const living = new Room('living', 'هال', 'The living room', R => {
  const b = R.b, WOOD = '#a8622f', WOOD2 = '#c57c3f';
  R.floor(canvasTex(512, 512, (g, w) => { const n = 8, s = w / n, q = rng(3); for (let i = 0; i < n; i++) { let y = -q() * 200; while (y < w) { const l = 130 + q() * 150; g.fillStyle = `hsl(${27 + q() * 5} ${62 + q() * 8}% ${59 + q() * 9}%)`; g.fillRect(i * s, y, s, l); g.fillStyle = 'rgba(110,55,20,.35)'; g.fillRect(i * s, y, s, 3); y += l; } g.fillStyle = 'rgba(110,55,20,.3)'; g.fillRect(i * s, 0, 3, w); } }, { repeat: [5, 2.5] }));
  R.wall(canvasTex(256, 256, (g, w) => { // کاغذ دیواری بته‌جقه
    g.fillStyle = '#7fd3c8'; g.fillRect(0, 0, w, w); const bote = (x, y, a) => { g.save(); g.translate(x, y); g.rotate(a); for (const [k, c] of [[1, '#6ac4b8'], [.68, '#93e0d5'], [.36, '#6ac4b8']]) { g.fillStyle = c; g.beginPath(); g.moveTo(0, 44 * k); g.bezierCurveTo(34 * k, 40 * k, 36 * k, -4 * k, 8 * k, -34 * k); g.bezierCurveTo(-2 * k, -46 * k, -20 * k, -44 * k, -22 * k, -32 * k); g.bezierCurveTo(-10 * k, -34 * k, -4 * k, -22 * k, -14 * k, -6 * k); g.bezierCurveTo(-32 * k, 14 * k, -26 * k, 42 * k, 0, 44 * k); g.fill(); } g.restore(); };
    bote(64, 64, 0); bote(192, 192, 0); bote(192, 64, PI); bote(64, 192, PI);
  }, { repeat: [22, 8.25] }));
  b.box('#ffffff', 24, .16, .06, 0, 0, .03); b.box('#ffffff', 24, .05, .05, 0, .98, .03); R.add(panel(canvasTex(128, 128, (g, w) => { g.fillStyle = '#fff3dc'; g.fillRect(0, 0, w, w); g.strokeStyle = '#ecd9b8'; g.lineWidth = 6; g.strokeRect(14, 14, w - 28, w - 28); }, { repeat: [24, 1] }), 24, .84, 0, .57, .012));

  /* قفسه‌ی کتاب */
  const hx = -1.84, hw = .84, hh = 2.24, hd = .42, shelf = R.toy((q, d) => {
    for (const s of [-1, 1]) q.box(WOOD, .07, hh, hd, s * (hw / 2 - .035), 0, 0, { r: .014 }); q.box(WOOD, hw, .07, hd, 0, hh - .07, 0, { r: .014 }); q.box(WOOD, hw, .16, hd, 0, 0, 0, { r: .014 }); d.box('#7a4220', hw - .1, hh - .1, .03, 0, .05, -hd / 2 + .02); for (const y of [.62, 1.12, 1.64]) q.box(WOOD2, hw - .12, .05, hd - .03, 0, y, .01, { r: .01 });
    const q2 = rng(8), cs = ['#e2334d', '#2f7fe0', '#ffc52e', '#7b3fd0', '#20a69a', '#ff8a2e', '#fffaf0']; for (const [y, x0, x1] of [[.16, -.3, .3], [.67, -.32, .06], [1.69, -.3, .12]]) for (let x = x0; x < x1;) { const w = .055 + q2() * .045, h = .27 + q2() * .1; d.box(pick0(cs, q2), w, h, .24, x + w / 2, y, -.01, { r: .008, rz: q2() < .15 ? -.12 : 0 }); x += w + .008; }
    d.lathe('#ff7fae', [[0, 0], [.07, 0], [.1, .1], [.05, .2], [.07, .24], [0, .24]], .22, .67, 0); d.ball('#ffd52e', .07, .22, .96, 0, { s: 10 }); d.ball('#ffd52e', .06, .16, .91, .02, { s: 10 }); d.ball('#4faa3c', .05, .29, .9, 0, { s: 8 }); d.ball('#7fc4ff', .11, .24, 1.81, 0, { s: 14 }); d.cyl('#c98a1a', .06, .08, .04, .24, 1.69, 0);
  }, hx, 0, hd / 2 + .02);
  R.zone('shelf', { en: 'shelf', fa: 'قفسه', box: [hx - hw / 2, hx + hw / 2, .2, hh, hd, hd + .05], toys: [shelf], n: 0,
    async drop(it) { const x = hx - .18 + (this.n++ % 2) * .34; await R.toss(it, [x, 1.17, .3], .45, .5, .72); SFX.thud(); FX.puff(x, 1.25, .5, 5); R.keep(it); } });

  /* پنجره و پرده */
  const wx = -.6, wy = 1.42, ww = 1.12, wh = 1.12; R.add(new T3.Mesh(new T3.PlaneGeometry(ww, wh), viewMat)).position.set(wx, wy + wh / 2, .02);
  b.box('#ffffff', ww + .16, .08, .1, wx, wy + wh, .04, { r: .02 }); b.box('#ffffff', ww + .26, .07, .2, wx, wy - .07, .08, { r: .02 }); for (const s of [-1, 0, 1]) b.box('#ffffff', s ? .08 : .05, wh, .09, wx + s * (ww / 2 + .04), wy, .05); b.box('#ffffff', ww, .045, .09, wx, wy + .68, .05);
  b.cyl('#ffc845', .03, .03, 1.75, wx, 2.72 - .875, .2, { rz: PI / 2 }); for (const s of [-1, 1]) b.ball('#ffc845', .06, wx + s * .9, 2.72, .2);
  const cur = [-1, 1].map(s => { const t = R.toy((q, d) => { const W = .84, f = (u, v) => [-s * u * W, -v * 1.5, .05 * sin(u * PI * 9) * (1 - .3 * v) + .03]; q.sheet(46, 8, f, (u, v) => v > .9 ? '#ffc845' : v > .86 ? '#fff0c0' : '#d63a86'); }, wx + s * .85, 2.72, .2); t.fill.material = M.two; t.line.visible = false; return t; });
  const drape = k => cur.forEach(t => { t.scale.x = lerp(1.0, .34, k); }); // ۰ بسته، ۱ باز
  R.zone('curtains', { en: 'curtains', fa: 'پرده', start: true, box: [wx - .86, wx + .86, 1.24, 2.74, .2, .25], toys: cur, sfx: ['curtain', 'curtain'], k: 1,
    set(v) { const a = this.k; return tween(.55, k => { this.k = lerp(a, v ? 1 : 0, k); drape(this.k); }); } }); drape(1);
  R.anim.push(t => cur.forEach((c, i) => { c.rotation.z = .012 * sin(t * 1.3 + i * 2); }));

  /* بخاری: همون بخاریِ «فرار از دست مسعود» */
  const heat = new T3.Group(), flames = [];
  {
    const t = toy((q, d) => {
      const cream = '#f7e8c0', brown = '#7a4329'; for (const x of [-.52, .52]) d.box('#3b2a26', .1, .1, .32, x, 0, 0); q.box(cream, 1.32, .84, .4, 0, .09, 0, { r: .07 }); q.box(brown, 1.4, .07, .48, 0, .9, 0, { r: .03 }); d.box(brown, 1.36, .07, .43, 0, .07, 0, { r: .03 }); d.box('#231619', .92, .52, .06, -.14, .26, .185);
      for (let i = 0; i < 9; i++) d.box('#d9dce0', .02, .54, .02, -.56 + i * .105, .25, .238); d.box('#f0f2f4', .98, .035, .05, -.14, .24, .23); d.box('#f0f2f4', .98, .035, .05, -.14, .76, .23); d.box('#e6d5a8', .2, .52, .03, .5, .26, .195); d.box('#2f9c98', .13, .06, .02, .5, .66, .215); d.cyl('#2b1d1d', .075, .085, .07, .5, .425, .235, { rx: PI / 2 });
      q.cyl('#2c63b8', .15, .17, .17, -.36, .97, .02); q.dome('#2c63b8', .15, -.36, 1.13, .02, { sy: .5 }); d.ball('#1a1a22', .03, -.36, 1.23, .02); q.cyl('#2c63b8', .022, .035, .18, -.18, 1.03, .02, { rz: -.9 }); q.cyl('#f7f1e4', .13, .1, .025, .1, .97, .04); q.ball('#ff8a1f', .065, .05, 1.045, .03, { s: 12 }); q.ball('#ff9a2f', .06, .15, 1.04, .06, { s: 12 });
    }); heat.add(t); heat.toy = t;
    const fire = canvasTex(64, 112, (g, w, h) => { const q = g.createLinearGradient(0, h, 0, 0); q.addColorStop(0, '#fff2a0'); q.addColorStop(.22, '#ffb53a'); q.addColorStop(.6, '#ff6a1c'); q.addColorStop(1, '#c42a10'); g.fillStyle = q; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(90,14,6,.5)'; for (let y = 6; y < h; y += 13) for (let x = (y / 13 % 2 | 0) * 7 + 4; x < w; x += 14) { g.beginPath(); g.arc(x, y, 3.4, 0, TAU); g.fill(); } });
    for (let i = 0; i < 3; i++) { const m = new T3.Mesh(new T3.BoxGeometry(.25, .42, .05), new T3.MeshBasicMaterial({ map: fire, color: '#3a2420' })); m.position.set(-.45 + i * .31, .52, .2); heat.add(m); flames.push(m); }
    heat.position.set(wx, 0, .42); heat.scale.setScalar(.86); R.add(heat);
  }
  const heatGlow = R.add(new T3.PointLight('#ff8a3a', 0, 3.2, 1.5)); heatGlow.position.set(wx, .6, 1.2);
  R.zone('heater', { en: 'heater', fa: 'بخاری', box: [wx - .6, wx + .6, .05, 1.0, .6, .65], toys: [t0(heat)], sfx: ['ignite', 'off'],
    set(v) { return tween(.35, k => { const q = v ? k : 1 - k; for (const f of flames) f.material.color.setRGB(lerp(.045, 1, q), lerp(.018, 1, q), lerp(.014, 1, q)); heatGlow.intensity = 3 * q; }); } });
  R.anim.push(t => { if (R.zones.heater.on) heatGlow.intensity = 2.7 + .5 * sin(t * 13) + .3 * sin(t * 29); });

  /* تلویزیون */
  const vx = .57, tvS = R.toy((q, d) => { q.box(WOOD2, 1.16, .56, .46, 0, .06, 0, { r: .03 }); d.box(WOOD, .5, .4, .02, -.28, .14, .235); d.box(WOOD, .5, .4, .02, .28, .14, .235); d.ball('#ffd24d', .03, -.08, .34, .255); d.ball('#ffd24d', .03, .08, .34, .255); for (const s of [-1, 1]) q.cyl(WOOD, .04, .03, .08, s * .48, 0, 0); }, vx, 0, .3);
  const tvB = R.toy((q, d) => { q.box('#3b3350', 1.06, .78, .36, 0, 0, 0, { r: .07 }); d.box('#241d33', .78, .6, .02, -.09, .09, .175, { r: .008 }); for (const y of [.55, .4]) d.cyl('#ffc845', .05, .05, .04, .4, y - .02, .19, { rx: PI / 2, s: 16 }); for (let i = 0; i < 4; i++) d.box('#6a5f86', .13, .014, .02, .4, .14 + i * .04, .182); for (const s of [-1, 1]) q.cyl('#c9ced6', .012, .012, .5, s * .13, .76, -.05, { rz: -s * .5, s: 8 }); for (const s of [-1, 1]) q.ball('#ff5a4a', .032, s * .25, 1.23, -.05, { s: 10 }); }, vx, .62, .3);
  const tc = document.createElement('canvas'); tc.width = 128; tc.height = 96; const tg = tc.getContext('2d'), tvTex = new T3.CanvasTexture(tc); tvTex.colorSpace = T3.SRGBColorSpace; const scr = new T3.Mesh(new T3.PlaneGeometry(.72, .54), new T3.MeshBasicMaterial({ map: tvTex })); scr.position.set(vx - .09, 1.01, .492); R.add(scr);
  const tvDraw = t => { // کارتون: یک دمپایی که دنبال یک توپ می‌دود
    const g = tg, on = R.zones.tv.on; if (!on) { g.fillStyle = '#4a4468'; g.fillRect(0, 0, 128, 96); g.fillStyle = '#6a638c'; g.beginPath(); g.moveTo(16, 96); g.lineTo(52, 0); g.lineTo(76, 0); g.lineTo(40, 96); g.fill(); return tvTex.needsUpdate = true; }
    g.fillStyle = '#7fe0ff'; g.fillRect(0, 0, 128, 96); g.fillStyle = '#ffe14d'; g.beginPath(); g.arc(104, 20, 12, 0, TAU); g.fill(); g.fillStyle = '#58c25a'; g.fillRect(0, 66, 128, 30); g.fillStyle = '#48ab4c'; for (let i = 0; i < 6; i++) g.fillRect(((i * 26 - t * 46) % 156 + 156) % 156 - 26, 72, 12, 24);
    const y = 60 - abs(sin(t * 7)) * 20; g.fillStyle = '#e2334d'; g.beginPath(); g.arc(88, y, 11, 0, TAU); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(85, y - 3, 4, 0, TAU); g.arc(93, y - 3, 4, 0, TAU); g.fill(); g.fillStyle = '#000'; g.beginPath(); g.arc(84, y - 3, 2, 0, TAU); g.arc(92, y - 3, 2, 0, TAU); g.fill();
    g.save(); g.translate(38, 58 - abs(cos(t * 7)) * 14); g.rotate(.35 * sin(t * 7)); g.fillStyle = '#2d6be0'; g.beginPath(); g.ellipse(0, 6, 25, 9, 0, 0, TAU); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 7; g.beginPath(); g.arc(6, 3, 11, PI, 0); g.stroke(); g.restore(); tvTex.needsUpdate = true;
  };
  R.zone('tv', { en: 'TV', fa: 'تلویزیون', box: [vx - .54, vx + .54, .62, 1.42, .48, .5], toys: [tvB], sfx: ['tvOn', 'off'], set(v) { SFX.tv(v); tvDraw(0); return wait(.25); } }); tvDraw(0); let tvT = 0; R.anim.push((t, dt) => { if (R.zones.tv.on && (tvT += dt) > .066) { tvT = 0; tvDraw(t); } });

  /* مبل: رویش و زیرش دو جای جدا هستند */
  const ox = -.52, oz = 2.55, oc = '#ffb52e', oc2 = '#ffcb5e', sofa = R.toy((q, d) => {
    q.box(oc, 2.02, .24, .92, 0, .3, 0, { r: .07 }); q.box(oc, 2.02, .66, .26, 0, .34, -.36, { r: .11 }); for (const s of [-1, 1]) { q.box(oc2, .26, .52, .94, s * .98, .3, .01, { r: .11 }); q.box(oc2, .8, .17, .68, s * .425, .5, .09, { r: .07 }); for (const z of [-.34, .36]) q.cyl(WOOD, .05, .035, .32, s * .94, 0, z); }
    for (const s of [-1, 1]) for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const x = s * (.2 + i * .28), y = .62 + j * .2; for (let k = 0; k < 5; k++) d.ball('#e2334d', .022, x + cos(k * 1.257) * .032, y + sin(k * 1.257) * .032, -.225, { sz: .3, s: 7 }); d.ball('#fffaf0', .018, x, y, -.222, { sz: .4, s: 7 }); }
  }, ox, 0, oz);
  b.box('#7a3f22', 1.7, .01, .8, ox, .012, oz); // سایه‌ی زیر مبل
  const ring = (x, z, w, d) => { const m = new T3.Mesh(new T3.PlaneGeometry(w, d), new T3.MeshBasicMaterial({ map: canvasTex(256, 96, (g, W, H) => { g.strokeStyle = '#ffffff'; g.lineWidth = 12; g.setLineDash([26, 16]); g.beginPath(); g.roundRect ? g.roundRect(10, 10, W - 20, H - 20, 34) : g.rect(10, 10, W - 20, H - 20); g.stroke(); g.fillStyle = 'rgba(255,255,255,.35)'; g.fill(); }), transparent: true, depthWrite: false })); m.rotation.x = -PI / 2; m.position.set(x, .03, z); m.visible = false; m.renderOrder = 4; R.add(m); return m; };
  R.zone('sofa', { en: 'sofa', fa: 'مبل', box: [ox - 1.0, ox + 1.0, .52, 1.0, oz - .25, oz + .42], toys: [sofa], n: 0,
    async drop(it) { const x = ox - .45 + (this.n++ % 3) * .45; await R.toss(it, [x, .67, oz + .12], .42, .6, it.isCat ? 1 : .85); SFX.pouf(); tween(.3, k => { sofa.scale.y = 1 - .06 * sin(k * PI); }); R.keep(it); } });
  R.zone('under', { en: 'under the sofa', fa: 'زیر مبل', box: [ox - 1.0, ox + 1.0, 0, .3, oz + .46, oz + .72], toys: [], ring: ring(ox, oz + .62, 2.0, .42), n: 0, silent: true,
    async drop(it) { const x = ox - .4 + (this.n++ % 3) * .4; await R.toss(it, [x, .02, oz + .75], .32, .4, .75); SFX.swish(); await tween(.25, k => { it.position.z = oz + .75 - .62 * k; }); R.keep(it); } });

  /* تلفن روی میز کوچک */
  const px = .9, pz = 2.62; b.cyl(WOOD, .035, .035, .6, px, 0, pz); b.cyl(WOOD, .2, .23, .05, px, 0, pz); R.toy(q => { q.cyl(WOOD2, .32, .32, .06, 0, .58, 0, { s: 28 }); }, px, 0, pz); const lace = new Geo(); lace.cyl('#ffffff', .3, .3, .012, px, .64, pz, { s: 14 }); R.add(lace.mesh());
  const ph = R.toy((q, d) => { q.extrude('#e2334d', S => { S.moveTo(-.18, 0); S.lineTo(.2, 0); S.lineTo(.2, .045); S.lineTo(-.02, .2); S.lineTo(-.15, .2); S.lineTo(-.18, .16); S.closePath(); }, .4, .2, 0, 0, { ry: -PI / 2, bevel: .016 }); const n = [0, .82, .57], P = k => [0, .135 + n[1] * k, .092 + n[2] * k], T = (k, f) => d.tilt(...P(k), .607, 0, 0, f); T(.018, k => k.cyl('#ffffff', .115, .115, .016, 0, 0, 0, { s: 28 })); T(.036, k => { k.cyl('#e2334d', .046, .046, .012, 0, 0, 0, { s: 18 }); for (let i = 0; i < 9; i++) { const a = i / 10 * TAU + .3; k.cyl('#3a1a2a', .0165, .0165, .006, cos(a) * .08, 0, sin(a) * .08, { s: 10 }); } }); for (const X of [-.1, .1]) d.box('#b81f38', .05, .05, .06, X, .2, -.085, { r: .012 }); }, px, .65, pz), hs = R.toy(q => { q.tube('#e2334d', [[-.2, 0, 0], [-.12, .07, 0], [.12, .07, 0], [.2, 0, 0]], .036, { s: 10 }); for (const s of [-1, 1]) q.ball('#e2334d', .068, s * .2, -.01, 0, { sy: .75, s: 14 }); }, px, .89, pz);
  R.zone('phone', { en: 'phone', fa: 'تلفن', box: [px - .24, px + .24, .62, 1.05, pz, pz + .1], toys: [ph, hs], pad: 8, sfx: ['pick', 'pick'], ring: null,
    set(v) { R.ringing = false; return tween(.3, k => { const q = v ? k : 1 - k; hs.position.set(px + .02 * q, .89 + .42 * q, pz + .16 * q); hs.rotation.z = .9 * q; }).then(async () => { if (v) { SFX.hello(); await wait(1.1); await tween(.3, k => { hs.position.set(px + .02 * (1 - k), .89 + .42 * (1 - k), pz + .16 * (1 - k)); hs.rotation.z = .9 * (1 - k); }); this.on = false; } }); } });
  R.anim.push(t => { const r = R.ringing && (t % 1.6) < .95; hs.rotation.z = r ? .09 * sin(t * 52) : R.ringing ? 0 : hs.rotation.z; ph.rotation.z = r ? .03 * sin(t * 47) : 0; });

  /* چراغ و گلدون */
  lampPendant(R, -1.24, 2.5, 1.7, '#7b3fd0');
  const gx = -1.92, gz = 3.35, plant = R.toy((q, d) => { q.lathe('#e0703a', [[0, 0], [.19, 0], [.26, .34], [.29, .35], [.29, .43], [.25, .43], [0, .4]], 0, 0, 0, { s: 26 }); for (let i = 0; i < 5; i++) d.ball('#ffd52e', .03, sin(i * .62 - 1.24) * .235, .2, cos(i * .62 - 1.24) * .235, { sz: .5, s: 8 }); }, gx, 0, gz), leaves = R.toy((q, d) => { for (let i = 0; i < 11; i++) { const a = i * 2.4, k = .55 + (i % 4) * .16; q.tilt(0, 0, 0, 0, a, 0, z => { z.sheet(3, 10, (u, v) => { const w = .1 * sin(PI * min(1, v * 1.04)) * k * 1.5; return [(u - .5) * 2 * w, v * .95 * k - v * v * .25, .05 + v * v * .42 * k + abs(u - .5) * -.03]; }, (u, v) => i % 2 ? '#3fa653' : '#5fc46b'); }); } d.ball('#7a4a2a', .2, 0, 0, 0, { sy: .2 }); }, gx, .42, gz), blooms = R.toy((q, d) => { for (const [x, y, z, c] of [[-.12, .62, .26, '#ff6fa3'], [.16, .78, .2, '#ffd52e'], [.02, .95, .12, '#ff6fa3']]) { for (let k = 0; k < 5; k++) q.ball(c, .055, x + cos(k * 1.257) * .06, y + sin(k * 1.257) * .06, z, { sz: .5, s: 10 }); d.ball('#fff6d0', .04, x, y, z + .025, { s: 10 }); } }, gx, .42, gz); leaves.fill.material = M.two; blooms.scale.setScalar(.001); blooms.visible = false; leaves.scale.set(1, .8, 1);
  R.zone('plant', { en: 'plant', fa: 'گلدون', box: [gx - .34, gx + .34, 0, 1.3, gz, gz + .3], toys: [plant, leaves], at: [gx, .9, gz],
    async drop(it) { it.rotation.set(0, 0, 0); await R.toss(it, [gx + .5, .95, gz + .25], .35, .3, 1, true); await tween(.25, k => { it.rotation.z = .75 * k; }); SFX.wash(); for (let i = 0; i < 12; i++) FX.put(gx + .1 + Math.random() * .08, 1.12, gz + .3, -.35 - Math.random() * .3, .1, 0, .035, .5, '#7fd4ff', { g: 5, wait: i * .06 }); await wait(.6); blooms.visible = true; tween(.7, k => { leaves.scale.set(lerp(1, 1.12, k), lerp(.8, 1.1, k), lerp(1, 1.12, k)); blooms.scale.setScalar(max(.001, k)); }, ease.back); FX.stars(gx, 1.4, gz + .3, 6, ['#ff6fa3', '#ffd52e', '#ffffff']); await tween(.2, k => { it.rotation.z = .75 * (1 - k); }); await R.home(it); } });

  /* فرش؛ گوشه‌اش بلند می‌شود */
  const rx = -.2, rz = 4.6, rw = 3.12, rd = 2.2, rugT = canvasTex(1024, 644, (g, w, h) => { g.translate(w, 0); g.rotate(PI / 2); drawRug(g, h, w, RUG1, 11); }); const rugG = new T3.PlaneGeometry(rw, rd, 34, 22); rugG.rotateX(-PI / 2); const rugB = rugG.attributes.position.array.slice(), rugM = R.add(new T3.Mesh(rugG, lam({ map: rugT, side: T3.DoubleSide }, { st: 'cloth' }))); rugM.position.set(rx, .025, rz); rugM.receiveShadow = true;
  const lift = k => { const p = rugG.attributes.position; for (let i = 0; i < p.count; i++) { const x = rugB[i * 3], z = rugB[i * 3 + 2], q = max(0, (z - rd / 2 + .72 + (-x - rw / 2) * 1.0)); p.setXYZ(i, x + q * .55 * k, q * q * 1.35 * k + (q > 0 ? q * .3 * k : 0), z - q * .75 * k); } p.needsUpdate = true; rugG.computeVertexNormals(); };
  R.zone('carpet', { en: 'carpet', fa: 'فرش', box: [rx - rw / 2, rx - rw / 2 + .85, 0, .05, rz + rd / 2 - .6, rz + rd / 2 + .05], toys: [], ring: ring(rx - rw / 2 + .42, rz + rd / 2 - .28, .86, .56), hover: k => lift(k * .55),
    async drop(it) { await tween(.18, k => lift(.5 + .5 * k)); await R.toss(it, [rx - rw / 2 + .42, .03, rz + rd / 2 - .3], .34, .4, .8); await tween(.3, k => lift(1 - k)); SFX.swish(); it.visible = false; FX.puff(rx - rw / 2 + .4, .1, rz + rd / 2 - .1, 6, '#ffe6c0'); } });
  R.slots = []; for (const z of [4.0, 4.95]) for (let i = 0; i < 4; i++) R.slots.push([rx - 1.16 + i * .66 + (z > 4.5 ? .42 : 0), .03, z]); R.slots.splice(7, 1);
  // دیوار بالا: عکس‌های خانوادگی، ساعت پاندول‌دار و طاقچه
  const face = (g, x, y, r, hair, dress, o = {}) => { g.fillStyle = dress; g.beginPath(); g.ellipse(x, y + r * 1.75, r * 1.15, r * .95, 0, 0, TAU); g.fill(); dot(g, x, y, r, o.skin || '#ffd9bb'); g.fillStyle = hair; g.beginPath(); g.arc(x, y - r * .12, r * 1.05, PI * (o.bald ? .82 : 1.02), PI * (o.bald ? 1.18 : 1.98)); g.fill(); if (o.bald) { g.beginPath(); g.arc(x, y - r * .12, r * 1.05, -PI * .18, PI * .18); g.fill(); g.fillStyle = '#3a2822'; g.beginPath(); g.ellipse(x, y + r * .42, r * .5, r * .16, 0, 0, TAU); g.fill(); } if (o.crown) { g.fillStyle = '#ffc928'; g.beginPath(); g.moveTo(x - r * .5, y - r * .95); for (let k = 0; k < 7; k++) g.lineTo(x - r * .5 + k * r / 6, y - r * (k % 2 ? 1.25 : 1.6)); g.lineTo(x + r * .5, y - r * .95); g.fill(); } for (const s of [-1, 1]) { dot(g, x + s * r * .36, y, r * .13, '#1b1016'); dot(g, x + s * r * .6, y + r * .3, r * .17, 'rgba(255,120,110,.5)'); } if (!o.bald) { g.strokeStyle = '#d5203f'; g.lineWidth = r * .1; g.beginPath(); g.arc(x, y + r * .3, r * .28, .2, PI - .2); g.stroke(); } };
  const pic = (x, y, w, h, c, f) => { b.box(c, w + .16, h + .16, .06, x, y - h / 2 - .08, .04, { r: .03, m: 'gold' }); b.box('#fffaf0', w + .04, h + .04, .02, x, y - h / 2 - .02, .068, { r: .006, m: 'paper' }); R.add(panel(canvasTex(256, round(256 * h / w), f), w, h, x, y, .084, { g: .3 })); };
  pic(-.5, 3.78, 1.0, 1.0, '#ffcf33', (g, w, h) => { g.fillStyle = '#9fdcc8'; g.fillRect(0, 0, w, h); face(g, 172, 104, 40, '#5a2a18', '#e2334d', { crown: 1 }); face(g, 82, 116, 42, '#4a342c', '#fdfdf8', { bald: 1, skin: '#f0b88c' }); dot(g, 128, 222, 26, '#f0963a'); for (const s of [-1, 1]) { g.fillStyle = '#f0963a'; g.beginPath(); g.moveTo(128 + s * 24, 214); g.lineTo(128 + s * 22, 186); g.lineTo(128 + s * 5, 200); g.fill(); dot(g, 128 + s * 9, 218, 4, '#1b1016'); } });
  pic(-1.62, 3.5, .66, .84, '#ffcf33', (g, w, h) => { g.fillStyle = '#ffd9a0'; g.fillRect(0, 0, w, h); face(g, 128, 150, 66, '#b9b2ad', '#7a5fb0', {}); }); pic(-1.62, 4.62, .62, .56, '#d9702c', (g, w, h) => { const s = g.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#6fc6f2'); s.addColorStop(1, '#eafaff'); g.fillStyle = s; g.fillRect(0, 0, w, h); g.fillStyle = '#7d9cc4'; g.beginPath(); g.moveTo(0, h); g.lineTo(128, 46); g.lineTo(w, h); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(128, 46); g.lineTo(162, 96); g.lineTo(128, 84); g.lineTo(96, 96); g.fill(); g.fillStyle = '#5cb85a'; g.fillRect(0, h - 40, w, 40); });
  { const X = .78, Y = 4.05; b.box('#8a4a24', .56, 1.36, .2, X, Y - .98, .1, { r: .05, m: 'wood' }); b.taper('#a5673a', .66, .24, .24, .3, .8, X, Y + .38, .1, { m: 'wood' }); b.cyl('#fffaf0', .2, .2, .03, X, Y + .08 - .015, .2, { rx: PI / 2, s: 30 }); b.torus('#ffcf33', .21, .02, X, Y + .08, .215, { s: 30 }); for (let i = 0; i < 12; i++) b.box('#3a2218', .012, .03, .008, X + sin(i * PI / 6) * .165, Y + .065 + cos(i * PI / 6) * .165, .22, { rz: -i * PI / 6 }); b.box('#3a2218', .018, .1, .008, X + .03, Y + .06, .224, { rz: -.6 }); b.box('#3a2218', .014, .15, .008, X - .02, Y + .07, .226, { rz: .3 }); b.box('#3a1f12', .34, .72, .02, X, Y - .86, .196, { r: .02 }); const pn = R.toy(q => { q.cyl('#ffcf33', .012, .012, .52, 0, -.52, 0, { s: 6 }); q.ball('#ffcf33', .085, 0, -.54, 0, { sz: .3, s: 20 }); }, X, Y - .2, .22); R.anim.push(t => { pn.rotation.z = .22 * sin(t * 3.1); }); }
  b.box('#a5673a', 1.5, .07, .32, -.5, 2.9, .17, { r: .02, m: 'wood' }); for (const [x, c, h] of [[-1.05, '#2f9fb8', .3], [.06, '#e2334d', .26]]) { b.lathe(c, [[0, 0], [.07, 0], [.12, .1], [.09, h - .08], [.06, h - .04], [.08, h], [0, h]], x, 2.97, .2, { s: 22, m: 'china' }); for (let i = 0; i < 4; i++) bloom(b, x + (i - 1.5) * .06, 2.97 + h - .06, .2 + (i % 2) * .04, ['#ff7fae', '#ffd52e', '#ffffff'][i % 3], 1.5); } b.box('#c98a4b', .44, .26, .2, -.5, 2.97, .18, { r: .05, m: 'wood' }); b.cyl('#ffe3a0', .08, .08, .012, -.6, 3.1 - .006, .285, { rx: PI / 2, s: 22 }); for (const x of [-.42, -.35]) b.cyl('#ffcf33', .022, .022, .03, x, 3.06, .28, { rx: PI / 2, s: 12 });
  shaft(R, wx, wy + wh / 2, ww);
  R.reset = () => { blooms.visible = false; leaves.scale.set(1, .8, 1); lift(0); hs.position.set(px, .89, pz); hs.rotation.z = 0; sofa.scale.y = 1; };
  R.cat = [1.1, 0, 5.62, -.25]; R.dad = [1.52, .5, 4.0, -.28]; R.mom = [1.6, 1.3];
  R.toy((q, d) => { q.box(oc, .96, .34, .84, 0, .14, 0, { r: .1 }); q.box(oc, .96, 1.0, .24, 0, .2, -.38, { r: .11 }); for (const s of [-1, 1]) q.box(oc2, .2, .6, .84, s * .48, .12, .02, { r: .09 }); }, 1.52, 0, 3.75).rotation.y = -.28;
  R.done();
}, { tut: ['tv1', 'tea-dad', 'hat-head'] });
function pick0(a, q) { return a[floor(q() * a.length)]; }
function t0(g) { return g.toy; }

/* ---------------------------------------------------------------------
   اتاق خواب
   --------------------------------------------------------------------- */
const bedroom = new Room('bedroom', 'اتاق خواب', 'The bedroom', R => {
  const b = R.b;
  R.floor(canvasTex(256, 256, (g, w) => { g.fillStyle = '#ffd3a6'; g.fillRect(0, 0, w, w); const n = 4, s = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.save(); g.translate(i * s + s / 2, j * s + s / 2); g.rotate((i + j) % 2 ? 0 : PI / 2); for (let k = 0; k < 4; k++) { g.fillStyle = ['#ffcf9e', '#fbc48c', '#ffd8b0', '#f9c793'][k]; g.fillRect(-s / 2 + k * s / 4, -s / 2, s / 4 - 1.5, s - 1.5); } g.restore(); } }, { repeat: [12, 6] }));
  R.wall(canvasTex(256, 256, (g, w) => { g.fillStyle = '#8f8bf0'; g.fillRect(0, 0, w, w); const star = (x, y, r, c) => { g.fillStyle = c; g.beginPath(); for (let i = 0; i < 10; i++) { const a = i / 10 * TAU - PI / 2, q = i % 2 ? r * .46 : r; g.lineTo(x + cos(a) * q, y + sin(a) * q); } g.fill(); }; star(56, 60, 17, '#ffe27a'); star(186, 186, 17, '#ffe27a'); star(128, 128, 7, '#b9b6ff'); star(8, 200, 7, '#b9b6ff'); star(246, 18, 7, '#b9b6ff'); g.fillStyle = '#c9c6ff'; g.beginPath(); g.arc(190, 62, 19, 0, TAU); g.fill(); g.fillStyle = '#8f8bf0'; g.beginPath(); g.arc(199, 56, 16, 0, TAU); g.fill(); g.fillStyle = '#c9c6ff'; g.beginPath(); g.arc(60, 190, 19, 0, TAU); g.fill(); g.fillStyle = '#8f8bf0'; g.beginPath(); g.arc(69, 184, 16, 0, TAU); g.fill(); }, { repeat: [16, 6] }));
  b.box('#ffffff', 24, .18, .06, 0, 0, .03);

  /* در */
  const dx = -1.9, dw = .76, dh = 2.08; R.add(panel(canvasTex(128, 320, (g, w, h) => { g.fillStyle = '#fff0c4'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffe19a'; for (let i = 0; i < 5; i++) g.fillRect(i * 28, 0, 12, h); g.fillStyle = '#e08a4a'; g.fillRect(0, h - 74, w, 74); g.fillStyle = '#c9713a'; g.fillRect(0, h - 74, w, 8); g.fillStyle = '#8a4a2a'; g.fillRect(30, 60, 68, 78); g.fillStyle = '#7fd3f0'; g.fillRect(38, 68, 52, 62); g.fillStyle = '#e2334d'; g.beginPath(); g.arc(64, 118, 16, PI, 0); g.fill(); g.fillStyle = '#ffd9bb'; g.beginPath(); g.arc(64, 96, 10, 0, TAU); g.fill(); }), dw, dh, dx, dh / 2, .03, { mat: null }));
  for (const s of [-1, 1]) b.box('#fffaf0', .09, dh + .08, .14, dx + s * (dw / 2 + .04), 0, .07, { r: .02 }); b.box('#fffaf0', dw + .26, .11, .16, dx, dh, .08, { r: .02 });
  const dr = R.toy((q, d) => { q.box('#ff9a4a', dw - .02, dh - .03, .07, dw / 2, .015, 0, { r: .015 }); for (const [y, h] of [[.18, .7], [1.05, .82]]) { d.box('#e67f2f', dw - .24, h, .02, dw / 2, y, .03, { r: .008 }); d.box('#ffb270', dw - .34, h - .1, .02, dw / 2, y + .05, .036, { r: .008 }); } q.ball('#ffd24d', .055, dw - .1, .98, .075, { s: 14 }); }, dx - dw / 2, 0, .12);
  R.zone('door', { en: 'door', fa: 'در', box: [dx - dw / 2, dx + dw / 2, .1, dh, .12, .2], toys: [dr], sfx: ['creak', 'slam'], set(v) { const a = this.k || 0; return tween(.45, k => { this.k = lerp(a, v ? 1 : 0, k); dr.rotation.y = -1.75 * this.k; }, v ? ease.back : ease.in).then(() => { if (!v) Cam.shake = max(Cam.shake, .12); }); } });

  /* کمد */
  const mx = -.9, mw = 1.0, mh = 2.12, md = .56, W1 = '#ff8fb8', W2 = '#ffb3d0';
  b.box('#b9527f', mw - .06, mh - .1, .03, mx, .06, .05); for (const s of [-1, 1]) b.box(W1, .06, mh, md, mx + s * (mw / 2 - .03), 0, md / 2 + .02); b.box(W1, mw + .08, .1, md + .08, mx, mh, md / 2 + .04, { r: .03 }); b.box(W1, mw, .12, md, mx, 0, md / 2 + .02); b.box('#d9709c', mw - .1, .05, md - .06, mx, .58, md / 2);
  b.cyl('#e8edf2', .02, .02, mw - .1, mx, 1.86 - (mw - .1) / 2, .3, { rz: PI / 2, s: 8 }); ['#2f7fe0', '#20a69a', '#ffc52e', '#7b3fd0'].forEach((c, i) => { const x = mx - .32 + i * .21; b.taper(c, .17, .62 + (i % 2) * .16, .3, .6, .8, x, 1.12 - (i % 2) * .16, .3); b.torus('#e8edf2', .03, .008, x, 1.83, .3, { s: 10 }); }); b.box('#ffd9a0', .34, .2, .3, mx - .22, .12, .3, { r: .03 }); b.box('#8fd0ea', .3, .26, .3, mx + .2, .12, .3, { r: .03 }); b.box('#ffffff', .4, .1, .3, mx - .15, .63, .3, { r: .04 }); b.box('#ffe27a', .36, .09, .28, mx - .15, .73, .3, { r: .04 });
  const wd = [-1, 1].map(s => R.toy((q, d) => { const w = mw / 2; q.box(W1, w - .012, mh - .16, .06, -s * w / 2, .1, 0, { r: .02 }); d.box(W2, w - .14, mh - .42, .02, -s * w / 2, .22, .026, { r: .01 }); q.ball('#ffd24d', .045, -s * (w - .09), 1.0, .06, { s: 12 }); d.extrude('#ffffff', S => { S.moveTo(0, -.09); S.bezierCurveTo(-.17, .03, -.08, .15, 0, .07); S.bezierCurveTo(.08, .15, .17, .03, 0, -.09); }, .01, -s * w / 2, 1.5, .034); }, mx + s * mw / 2, 0, md + .06));
  R.zone('closet', { en: 'closet', fa: 'کمد', box: [mx - mw / 2, mx + mw / 2, .1, mh, md, md + .08], toys: wd, sfx: ['creak', 'thud'], n: 0,
    set(v) { const a = this.k || 0; return tween(.4, k => { this.k = lerp(a, v ? 1 : 0, k); wd[0].rotation.y = -2.0 * this.k; wd[1].rotation.y = 2.0 * this.k; }, v ? ease.back : ease.io); },
    async drop(it) { const was = this.on; if (!was) { SFX.creak(); this.set(true); await wait(.16); } await R.toss(it, [mx + .1, .95, .5], .42, .6, .8); it.visible = false; if (!was) { await wait(.1); await this.set(false); SFX.thud(); } } });

  /* تخت با پتوی پلنگی */
  const ex = .42, ew = 1.36, ez0 = .16, ez1 = 2.75, ey = .62, bed = R.toy((q, d) => { const L = ez1 - ez0, zc = (ez0 + ez1) / 2; q.box('#c9713a', ew + .08, .2, L, 0, .32, zc, { r: .04 }); q.box('#c9713a', ew + .14, 1.22, .12, 0, .1, ez0, { r: .055 }); q.box('#c9713a', ew + .14, .52, .1, 0, .22, ez1, { r: .045 }); for (const s of [-1, 1]) { q.cyl('#a5572a', .06, .045, .3, s * (ew / 2 - .02), 0, ez1); q.ball('#ffd24d', .07, s * (ew / 2 + .03), 1.36, ez0, { s: 14 }); q.ball('#ffd24d', .06, s * (ew / 2 + .03), .78, ez1, { s: 14 }); } d.box('#e8955a', ew - .2, .5, .03, 0, .72, ez0 + .06, { r: .01 }); d.box('#e8955a', ew - .2, .22, .03, 0, .38, ez1 + .05, { r: .01 }); }, ex, 0, 0);
  const matt = new Geo(); matt.box('#fffaf0', ew - .02, .2, ez1 - ez0 - .14, ex, .46, (ez0 + ez1) / 2, { r: .07 }); R.add(matt.mesh()); b.box('#6b3a5a', ew - .1, .012, ez1 - ez0 - .1, ex, .008, (ez0 + ez1) / 2);
  const qw = ew + .1, qd = 1.72, qg = new T3.PlaneGeometry(qw, qd, 30, 34); qg.rotateX(-PI / 2); const qb = qg.attributes.position.array.slice(), quilt = R.add(new T3.Mesh(qg, lam({ map: canvasTex(512, 640, drawBlanket), side: T3.DoubleSide }, { st: 'cloth' }))); quilt.position.set(ex, .67, 1.8); quilt.castShadow = quilt.receiveShadow = true;
  const mess = k => { const p = qg.attributes.position; for (let i = 0; i < p.count; i++) { const x = qb[i * 3], z = qb[i * 3 + 2], e = max(0, abs(x) - ew / 2 + .03), n1 = sin(x * 7 + z * 5) * .06 + sin(x * 3 - z * 9 + 1) * .07 + .1, X = x * .78 + .16 + .12 * sin(z * 4), Z = z * .62 - .1 + .1 * sin(x * 5), Y = max(.0, n1) + .05; const nY = -e * 1.6 + .02 + .012 * sin(z * 12) * (abs(x) < .6 ? 1 : 0), nX = x - sign(x) * e * .8; p.setXYZ(i, lerp(nX, X, k), lerp(nY, Y, k), lerp(z, Z, k)); } p.needsUpdate = true; qg.computeVertexNormals(); quilt.rotation.y = .3 * k; };
  mess(1);
  R.zone('bed', { en: 'bed', fa: 'تخت', box: [ex - ew / 2, ex + ew / 2, .55, .9, ez0 + .2, ez1 - .05], toys: [bed], sfx: ['swish', 'swish'], n: 0,
    set(v) { const a = this.k || 0; return tween(.6, k => { this.k = lerp(a, v ? 1 : 0, k); mess(1 - this.k); }).then(() => { if (v) FX.stars(ex, 1.0, 1.9, 7); }); },
    async drop(it) { const i = this.n++ % 3; await R.toss(it, [ex + [0, -.32, .34][i], .7, [.55, 1.35, 1.6][i]], .45, .7, .95); SFX.pouf(); FX.puff(it.position.x, .85, it.position.z + .2, 5); R.keep(it); } });
  const ring = (x, z, w, d) => { const m = new T3.Mesh(new T3.PlaneGeometry(w, d), new T3.MeshBasicMaterial({ map: canvasTex(256, 96, (g, W, H) => { g.strokeStyle = '#ffffff'; g.lineWidth = 12; g.setLineDash([26, 16]); g.beginPath(); g.roundRect ? g.roundRect(10, 10, W - 20, H - 20, 34) : g.rect(10, 10, W - 20, H - 20); g.stroke(); g.fillStyle = 'rgba(255,255,255,.4)'; g.fill(); }), transparent: true, depthWrite: false })); m.rotation.x = -PI / 2; m.position.set(x, .03, z); m.visible = false; m.renderOrder = 4; R.add(m); return m; };
  R.zone('underbed', { en: 'under the bed', fa: 'زیر تخت', box: [ex - ew / 2 + .02, ex + ew / 2 - .02, 0, .3, ez1 + .06, ez1 + .34], toys: [], ring: ring(ex, ez1 + .24, ew - .04, .42), n: 0, silent: true,
    async drop(it) { const x = ex - .3 + (this.n++ % 3) * .3; await R.toss(it, [x, .02, ez1 + .32], .34, .4, .72); SFX.swish(); await tween(.25, k => { it.position.z = ez1 + .32 - .62 * k; }); R.keep(it); } });

  /* ساعت زنگ‌دار روی چهارپایه */
  const ax = -1.88, az = 2.35; R.toy((q, d) => { q.cyl('#20a69a', .32, .32, .09, 0, .42, 0, { s: 28 }); for (let i = 0; i < 3; i++) { const a = i / 3 * TAU + .5; q.cyl('#a5673a', .035, .03, .44, cos(a) * .2, 0, sin(a) * .2, {}); } d.cyl('#fff6d8', .25, .25, .015, 0, .505, 0, { s: 14 }); }, ax, 0, az);
  const al = R.toy((q, d) => { q.cyl('#e2334d', .235, .235, .15, 0, .29 - .075, 0, { rx: PI / 2, s: 34 }); d.cyl('#ffffff', .19, .19, .02, 0, .29 - .01, .078, { rx: PI / 2, s: 32 }); for (let i = 0; i < 12; i++) d.box('#2a2028', .016, i % 3 ? .02 : .045, .01, sin(i * PI / 6) * .155, .29 + cos(i * PI / 6) * .155 - .016, .092, { rz: -i * PI / 6 }); d.box('#2a2028', .024, .11, .01, 0, .285, .096, { rz: 0 }); d.box('#2a2028', .02, .14, .01, .055, .25, .098, { rz: -1.9 }); d.ball('#e2334d', .026, 0, .29, .1, { sz: .5 }); for (const s of [-1, 1]) { q.dome('#ffc845', .1, s * .15, .5, 0, { rz: -s * .5, s: 18 }); q.cyl('#8a6a2a', .025, .02, .1, s * .13, .0, 0, { rz: s * .4 }); } q.box('#8a6a2a', .02, .1, .02, 0, .51, 0); q.ball('#8a6a2a', .035, 0, .61, 0, { s: 10 }); }, ax, .5, az);
  R.zone('alarm', { en: 'alarm clock', fa: 'ساعت زنگ‌دار', box: [ax - .27, ax + .27, .5, 1.12, az, az + .1], toys: [al], pad: 6, sfx: ['click', 'click'], set(v) { R.ringing = v; return wait(.2); } });
  R.anim.push(t => { const r = R.ringing; al.rotation.z = r ? .13 * sin(t * 44) : 0; al.position.y = .5 + (r ? .05 * abs(sin(t * 22)) : 0); });

  /* سبد لباس */
  const kx = -1.88, kz = 3.75, bask = R.toy((q, d) => { q.lathe('#e8b25a', [[0, 0], [.27, 0], [.34, .5], [.36, .5], [.36, .56], [.32, .56], [.3, .5], [0, .46]], 0, 0, 0, { s: 30 }); for (let j = 0; j < 5; j++) for (let i = 0; i < 22; i++) { const a = (i + (j % 2) / 2) / 22 * TAU, r = .275 + j * .0136 + .004; d.box('#c98a34', .05, .045, .02, sin(a) * r, .05 + j * .09, cos(a) * r, { ry: a, r: .008 }); } for (const s of [-1, 1]) q.torus('#c98a34', .07, .02, s * .36, .5, 0, { arc: PI, s: 14 }); d.ball('#2f7fe0', .16, -.08, .5, .02, { sy: .5 }); d.ball('#ffd52e', .13, .14, .5, -.03, { sy: .6 }); }, kx, 0, kz);
  R.zone('basket', { en: 'basket', fa: 'سبد', box: [kx - .37, kx + .37, 0, .75, kz, kz + .33], toys: [bask], n: 0,
    async drop(it) { await R.toss(it, [kx + (this.n++ % 2 ? .1 : -.1), .46, kz + .05], .42, .8, .62); SFX.pouf(); tween(.3, k => { bask.scale.set(1 + .07 * sin(k * PI), 1 - .1 * sin(k * PI), 1 + .07 * sin(k * PI)); }); R.keep(it); } });

  /* کوله‌پشتی */
  const cx2 = -1.42, cz2 = 5.25, bag = R.toy((q, d) => { q.box('#2f7fe0', .62, .66, .34, 0, 0, 0, { r: .12 }); q.box('#ffc52e', .46, .3, .12, 0, .07, .19, { r: .05 }); d.box('#e0a010', .36, .03, .13, 0, .27, .196, { r: .01 }); for (const s of [-1, 1]) { q.box('#1f5fb8', .1, .34, .2, s * .33, .06, 0, { r: .045 }); d.box('#ffc52e', .05, .12, .03, s * .15, .42, .175, { r: .01 }); } q.torus('#1f5fb8', .07, .024, 0, .68, -.08, { arc: PI, s: 14 }); d.ball('#ffffff', .05, 0, .2, .255, { sz: .4, s: 12 }); }, cx2, 0, cz2), flap = R.toy((q, d) => { q.box('#1f5fb8', .64, .07, .36, 0, -.035, .17, { r: .033 }); q.box('#1f5fb8', .5, .16, .06, 0, -.17, .35, { r: .028 }); d.ball('#ffc52e', .04, 0, -.12, .385, { sz: .5, s: 12 }); }, cx2, .67, cz2 - .17);
  R.zone('bag', { en: 'bag', fa: 'کیف', box: [cx2 - .4, cx2 + .4, 0, .85, cz2, cz2 + .2], toys: [bag, flap],
    async drop(it) { SFX.zip(); await tween(.18, k => { flap.rotation.x = -1.9 * k; }, ease.out); await R.toss(it, [cx2, .45, cz2], .4, .8, .6); it.visible = false; tween(.25, k => { bag.scale.set(1 + .08 * sin(k * PI), 1 - .08 * sin(k * PI), 1); }); await tween(.25, k => { flap.rotation.x = -1.9 * (1 - k); }, ease.in); SFX.thud(); } });

  lampPendant(R, -1.36, 2.5, 1.55, '#ffc52e');
  // قالیچه‌ی گرد، تابلو
  R.add(panel(canvasTex(512, 512, (g, w) => { const c = w / 2; for (const [r, k] of [[1, '#ffffff'], [.96, '#ff6f9f'], [.8, '#ffd3e2'], [.74, '#ffb52e'], [.6, '#fff3d0'], [.54, '#20a69a'], [.34, '#c9f2ec'], [.28, '#ff6f9f']]) dot(g, c, c, c * r, k); for (let i = 0; i < 18; i++) { const a = i / 18 * TAU; flower(g, c + cos(a) * c * .88, c + sin(a) * c * .88, 17, 5, '#ffffff', '#ffd52e', '#e2334d', a); } for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; dot(g, c + cos(a) * c * .67, c + sin(a) * c * .67, 9, '#e2334d'); } }), 3.3, 2.7, -.2, .02, 4.45, { floor: 1, alpha: 1 }));
  b.box('#ffffff', .62, .48, .04, .42, 1.72, .02, { r: .012 }); b.box('#7fd3f0', .52, .38, .02, .42, 1.77, .035); b.ball('#ffe14d', .06, .56, 2.05, .046, { sz: .2 }); b.cone('#58c25a', .17, .2, .34, 1.77, .05, { sz: .1, s: 3 }); b.cone('#48ab4c', .13, .15, .52, 1.77, .052, { sz: .1, s: 3 });
  R.slots = [[-1.1, .03, 3.62], [-.5, .03, 3.62], [.1, .03, 3.62], [.68, .03, 3.62], [-.72, .03, 4.62], [-.12, .03, 4.62], [.48, .03, 4.66]];
  // ریسه‌ی چراغ، قفسه‌ی اسباب‌بازی، ماه و سیاره‌های آویزان
  const lamps = []; for (const [x0, x1, y, dip] of [[-2.6, -.2, 3.7, .45], [-.2, 2.6, 3.7, .45]]) { b.tube('#4a3f7a', Array.from({ length: 9 }, (_, i) => [lerp(x0, x1, i / 8), y - dip * sin(i / 8 * PI), .1]), .01, { s: 5, n: 30 }); for (let i = 1; i < 8; i++) { const m = new T3.Mesh(cached('fairy', () => new T3.SphereGeometry(.052, 14, 10)), new T3.MeshBasicMaterial()); m.position.set(lerp(x0, x1, i / 8), y - dip * sin(i / 8 * PI) - .07, .12); m.scale.y = 1.35; m.c = [[2.6, 1.7, .5], [2.4, .6, 1.1], [.6, 1.6, 2.6], [1, 2.4, .9]][lamps.length % 4]; lamps.push(m); R.g.add(m); } }
  R.anim.push(t => { lamps.forEach((m, i) => { const k = .62 + .38 * sin(t * 2.2 + i * 1.7); m.material.color.setRGB(m.c[0] * k, m.c[1] * k, m.c[2] * k); }); });
  b.box('#ffffff', 1.5, .07, .34, .3, 2.86, .18, { r: .02 }); b.at(-.2, 2.93, .2, .3, k => { k.box('#e2334d', .4, .13, .2, 0, .06, 0, { r: .05 }); k.box('#e2334d', .22, .12, .18, -.02, .16, 0, { r: .05 }); k.box('#bfe9ff', .23, .08, .16, -.02, .175, .012, { r: .03, m: 'wet' }); for (const x of [-.12, .12]) k.cyl('#2b2733', .055, .055, .22, x, -.05, 0, { rx: PI / 2, s: 16 }); }); b.at(.32, 2.93, .2, 0, k => { ['#ffc52e', '#2f7fe0', '#4faa3c'].forEach((c, i) => k.box(c, .15, .15, .15, i === 2 ? .02 : -.09 + i * .18, i === 2 ? .15 : 0, 0, { r: .02, ry: i * .3 })); }); b.at(.82, 2.93, .2, -.2, k => { k.box('#8fa7bd', .2, .2, .14, 0, .08, 0, { r: .03 }); k.box('#8fa7bd', .16, .13, .13, 0, .3, 0, { r: .03 }); for (const s of [-1, 1]) { k.ball('#ffd52e', .025, s * .04, .37, .068, { s: 8 }); k.box('#5b6f8a', .05, .09, .07, s * .055, 0, 0, { r: .015 }); k.box('#5b6f8a', .04, .15, .05, s * .13, .1, 0, { r: .015 }); } k.cyl('#e2334d', .008, .008, .08, 0, .43, 0, { s: 5 }); k.ball('#e2334d', .02, 0, .52, 0, { s: 8 }); });
  { const g = new T3.Group(); g.position.set(-.9, 4.5, .9); R.g.add(g); const P = [['#ffd86b', .2, 0, -.55, 1], ['#ff8a5c', .13, .42, -.38], ['#6fc6f2', .15, -.42, -.42], ['#c98af0', .1, .2, -.75], ['#8dd97a', .11, -.22, -.8]]; for (const [c, r, x, y, moon] of P) { const t = toy(q => { if (moon) q.extrude(c, s => { s.absarc(0, 0, r, -1.9, 1.9, false); s.absarc(r * .62, 0, r * .92, 2.35, -2.35, true); s.closePath(); }, .06, 0, 0, -.03, { bevel: .015 }); else { q.ball(c, r, 0, 0, 0, { s: 20 }); if (r > .14) q.torus('#fff0c0', r * 1.45, .016, 0, 0, 0, { rx: 1.25, s: 28 }); } q.cyl('#4a3f7a', .006, .006, 3, 0, r * .9, 0, { s: 4 }); }); t.position.set(x, y, 0); t.line.visible = false; g.add(t); R.anim.push(tt => { t.position.y = y + .05 * sin(tt * 1.2 + x * 9); t.rotation.y = tt * .5 + x; }); } R.anim.push(tt => { g.rotation.y = .5 * sin(tt * .3); }); }
  R.reset = () => { flap.rotation.x = 0; bag.scale.set(1, 1, 1); bask.scale.set(1, 1, 1); };
  R.cat = null; R.dad = [1.52, .36, 4.05, -.28]; R.mom = [1.56, 1.32];
  R.toy((q, d) => { q.ball('#20a69a', .62, 0, .3, 0, { sy: .56, s: 26 }); q.ball('#20a69a', .5, 0, .62, -.32, { sy: .95, sz: .5, s: 24 }); }, 1.52, 0, 3.8);
  R.done();
}, { tut: ['door1', 'pillow-bed', 'socks-head'] });
