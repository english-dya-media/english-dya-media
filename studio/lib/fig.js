'use strict';
// Concept figures (static images) for the GeoWorks Page. Coordinates are 1080 x 1350 (4:5, the tall LinkedIn
// image); the file is written at twice that size. A figure is a module that calls figure({ dir, chip, title, draw }).
// Every text drawn with text / lines / label is recorded, and figure() fails when two texts overlap, a text crosses
// the edge of a card, leaves the page margins or sits on a drawing marked with keep().
const gw = require('./gw');
const fs = require('fs');
const path = require('path');
const { C, createCanvas, drawRich, mulberry32 } = gw;
const FW = 1080, FH = 1350, SCALE = 2, MX = 70, TOP = 290, FOOT = 1256;      // content lives in x MX..FW-MX, y TOP..FOOT
const boxes = [];

function reg(ctx, kind, x, y, w, h, name) {             // box in page coordinates under the current transform
  const m = ctx.getTransform();
  const p = [[x, y], [x + w, y], [x, y + h], [x + w, y + h]].map(([a, b]) => [(m.a * a + m.c * b + m.e) / SCALE, (m.b * a + m.d * b + m.f) / SCALE]);
  const xs = p.map(q => q[0]), ys = p.map(q => q[1]);
  const b = { kind, x: Math.min(...xs), y: Math.min(...ys), name: String(name).replace(/<[^>]+>/g, '').slice(0, 44) };
  b.w = Math.max(...xs) - b.x; b.h = Math.max(...ys) - b.y; boxes.push(b); return b;
}
// one line of rich text (same markup as the videos: <o> orange, <b> blue, <g> grey, <m> maths, <s> subscript)
function text(ctx, s, x, y, size, o = {}) {
  const r = drawRich(ctx, s, x, y, size, o);
  if (o.maxWidth && r.size < size * 0.9) console.log(`note: "${s.replace(/<[^>]+>/g, '')}" was shrunk to ${r.size.toFixed(1)} px to fit`);
  if (!o.free) reg(ctx, 'text', r.x0, y - r.size * 0.76, r.width + (o.spacing ? parseFloat(o.spacing) * s.length : 0), r.size, s);
  return r;
}
function lines(ctx, list, x, y, size, o = {}) { list.forEach((s, i) => text(ctx, s, x, y + i * (o.lh || size * 1.34), size, o)); return y + list.length * (o.lh || size * 1.34); }
// text on a rounded paper pill, for labels over a drawing
function label(ctx, x, y, s, size, o = {}) { const p = gw.pill(ctx, x, y, s, size, o); reg(ctx, 'text', p.left, y - p.h / 2, p.w, p.h, s); return p; }
// white card with a soft shadow, the container for a block of the figure
function card(ctx, x, y, w, h, o = {}) {
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.16)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 5;
  ctx.fillStyle = o.fill || C.paper; ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r == null ? 22 : o.r); ctx.fill(); ctx.restore();
  reg(ctx, 'card', x, y, w, h, 'card');
}
// small caps heading inside a card
function heading(ctx, s, x, y, o = {}) { return text(ctx, s, x, y, o.size || 20, Object.assign({ font: 'TB', color: C.soft, spacing: '2.5px' }, o)); }
// mark a drawing that no text may cover
function keep(ctx, x, y, w, h, name) { return reg(ctx, 'keep', x, y, w, h, name); }
// framed picture area: clips to a rounded box with a pale sky, runs draw, then strokes the frame
function scene(ctx, x, y, w, h, draw, o = {}) {
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, 28); ctx.clip();
  const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, o.sky0 || '#E3EEF6'); g.addColorStop(1, o.sky1 || '#F6F2EA'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  draw(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.35)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(x, y, w, h, 28); ctx.stroke();
}
// soil under the profile y = fn(x), from x0 to x1 down to bottom
function ground(ctx, fn, x0, x1, bottom, o = {}) {
  let top = bottom; for (let x = x0; x <= x1; x += 6) top = Math.min(top, fn(x));
  ctx.save(); ctx.beginPath(); ctx.moveTo(x0, fn(x0)); for (let x = x0; x < x1; x += 6) ctx.lineTo(x, fn(x)); ctx.lineTo(x1, fn(x1)); ctx.lineTo(x1, bottom); ctx.lineTo(x0, bottom); ctx.closePath();
  const g = ctx.createLinearGradient(0, top, 0, bottom); g.addColorStop(0, o.c0 || '#DFC38E'); g.addColorStop(1, o.c1 || '#CDAE76'); ctx.fillStyle = g; ctx.fill(); ctx.clip();
  const rnd = mulberry32(o.seed || 7);
  for (let i = 0; i < (o.speckles == null ? 900 : o.speckles); i++) { const x = x0 + rnd() * (x1 - x0), y = fn(x) + 8 + rnd() * Math.max(0, bottom - fn(x) - 8); ctx.fillStyle = rnd() < 0.6 ? 'rgba(150,112,58,0.4)' : 'rgba(250,236,204,0.6)'; ctx.beginPath(); ctx.arc(x, y, 1.2 + rnd() * 2.2, 0, 6.2832); ctx.fill(); }
  ctx.restore();
}
// ground line and grass on the profile; bare = [[xa, xb], ...] ranges left without grass
function surface(ctx, fn, x0, x1, o = {}) {
  ctx.save(); ctx.strokeStyle = '#54401F'; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(x0, fn(x0)); for (let x = x0; x < x1; x += 6) ctx.lineTo(x, fn(x)); ctx.lineTo(x1, fn(x1)); ctx.stroke();
  const rnd = mulberry32((o.seed || 7) + 1); ctx.lineCap = 'round'; ctx.lineWidth = 3;
  for (let x = x0 + 8; x < x1; x += 18 + rnd() * 20) { const h = 9 + rnd() * 12, lean = (rnd() - 0.5) * 8; if ((o.bare || []).some(([a, b]) => x > a && x < b)) continue; ctx.strokeStyle = rnd() < 0.5 ? C.grass : C.grass2; ctx.beginPath(); ctx.moveTo(x, fn(x) - 1); ctx.lineTo(x + lean, fn(x) - h); ctx.stroke(); }
  ctx.restore();
}
// chart axes; returns a function (u, v) -> [x, y] for u, v in 0..1
function axes(ctx, x, y, w, h, o = {}) {
  gw.arrow(ctx, x, y + h, x + w + 14, y + h, { w: 4, head: 14 }); gw.arrow(ctx, x, y + h, x, y - 14, { w: 4, head: 14 });
  if (o.xl) text(ctx, o.xl, x + w + 10, y + h + 34, o.size || 22, { font: 'TB', align: 'right' });
  if (o.yl) text(ctx, o.yl, x + 14, y - 2, o.size || 22, { font: 'TB' });
  return (u, v) => [x + u * w, y + h - v * h];
}
function check() {
  const bad = [], T = boxes.filter(b => b.kind === 'text'), K = boxes.filter(b => b.kind === 'keep'), Cd = boxes.filter(b => b.kind === 'card');
  const hit = (a, b, pad = 0) => a.x < b.x + b.w - pad && b.x < a.x + a.w - pad && a.y < b.y + b.h - pad && b.y < a.y + a.h - pad;
  const inside = (a, b, pad) => a.x >= b.x + pad && a.x + a.w <= b.x + b.w - pad && a.y >= b.y + pad && a.y + a.h <= b.y + b.h - pad;
  T.forEach((a, i) => {
    if (a.x < MX - 1 || a.x + a.w > FW - MX + 1 || a.y < 40 || a.y + a.h > FOOT + 1) bad.push(`outside the page margins: "${a.name}"`);
    T.slice(i + 1).forEach(b => { if (hit(a, b, 2)) bad.push(`texts overlap: "${a.name}" / "${b.name}"`); });
    K.forEach(k => { if (hit(a, k, 2)) bad.push(`text over a drawing: "${a.name}" over ${k.name}`); });
    Cd.forEach(c => { if (hit(a, c) && !inside(a, c, 10)) bad.push(`text crosses the edge of a card: "${a.name}"`); });
  });
  return bad;
}
function figure({ dir, chip, title, draw }) {
  boxes.length = 0;
  const cv = createCanvas(FW * SCALE, FH * SCALE), ctx = cv.getContext('2d'); ctx.scale(SCALE, SCALE);
  const g = ctx.createLinearGradient(0, 0, 0, FH); g.addColorStop(0, C.skyTop); g.addColorStop(1, '#F2EEE5'); ctx.fillStyle = g; ctx.fillRect(0, 0, FW, FH);
  ctx.save(); ctx.font = '24px TB'; ctx.letterSpacing = '4px'; const cw = ctx.measureText(chip).width;          // topic chip
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(MX, 62, cw + 40, 48, 24); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.textBaseline = 'alphabetic'; ctx.fillText(chip, MX + 20, 95); ctx.restore();
  if (title.length > 2) throw new Error('the title is one or two lines');
  title.forEach((s, i) => text(ctx, s, MX, 186 + i * 70, 58, { font: 'HD', maxWidth: FW - 2 * MX }));
  draw(ctx);
  ctx.strokeStyle = 'rgba(19,32,44,0.18)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(MX, 1272); ctx.lineTo(FW - MX, 1272); ctx.stroke();      // footer
  drawRich(ctx, 'Geo<o>Works</o>', MX, 1314, 34, { font: 'HD' });
  drawRich(ctx, 'geotechnical concepts, one figure at a time', FW - MX, 1312, 22, { font: 'TS', color: C.soft, align: 'right' });
  const out = path.join(dir, 'build'); fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'figure.png'), cv.toBuffer('image/png'));
  const pv = createCanvas(FW, FH); pv.getContext('2d').drawImage(cv, 0, 0, FW, FH);       // the same picture at normal size, for looking at
  fs.writeFileSync(path.join(out, 'preview.png'), pv.toBuffer('image/png'));
  const bad = check();
  console.log('figure ->', path.join(out, 'figure.png'), `${FW * SCALE}x${FH * SCALE}`, `(${boxes.filter(b => b.kind === 'text').length} texts checked)`);
  if (bad.length) { bad.forEach(b => console.log('LAYOUT: ' + b)); console.log('LAYOUT FAILED'); process.exitCode = 1; } else console.log('LAYOUT OK');
}
module.exports = Object.assign({}, gw, { FW, FH, MX, TOP, FOOT, text, lines, label, card, heading, keep, scene, ground, surface, axes, figure });
