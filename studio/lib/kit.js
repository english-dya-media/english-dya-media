'use strict';
// Building blocks on top of gw.js, so that a Short is a page of code instead of a book. An episode made with the kit runs on
// the real clock (no story time): lib/auto.py speaks narration.json, writes the start, end and phrase times of every line to
// build/cues.json, and the drawing asks for them: T.s.L3, T.e.L3, T.c('L3', 1).
//   node episode.js lines build/s.png     one frame per spoken line (at 88 % of the line): look at it before finishing
const gw = require('./gw');
const fs = require('fs');
const path = require('path');
const { W, H, C, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eBack, mulberry32, vis, drawRich, layoutRich, pill, arrow, headline } = gw;
const SURF = '#54401F', HALO = 'rgba(255,253,248,0.95)', RED = '#D2402A', AMBER = '#E8A93A', GREEN = '#4E9A4A', STEEL = '#3B4B5E', CONC = '#C9CED2';

// ---------- time ----------
function cues(dir) {
  const f = path.join(dir, 'build', 'cues.json'), n = JSON.parse(fs.readFileSync(path.join(dir, 'narration.json'), 'utf8'));
  let q;
  if (fs.existsSync(f)) q = JSON.parse(fs.readFileSync(f, 'utf8'));
  else { q = { start: {}, end: {}, cuts: {}, order: Object.keys(n.lines) }; let t = 0.25; for (const k of q.order) { q.start[k] = t; t += n.lines[k].split(' ').length / 2.6; q.end[k] = t; t += 0.4; } q.dur = t + 1.4; }   // a guess until the voice exists
  const T = { s: q.start, e: q.end, order: q.order, dur: q.dur };
  T.c = (L, k = 1) => (k === 0 ? T.s[L] : (q.cuts[L] || [])[k - 1] || lerp(T.s[L], T.e[L], k / ((q.cuts[L] || []).length + 2)));   // start of phrase k of line L ('|' in narration.json)
  T.on = (t, a, b) => t >= T.s[a] - 0.12 && t < (b ? T.s[b] - 0.12 : T.dur + 1);
  T.next = L => { const i = q.order.indexOf(L); return i + 1 < q.order.length ? T.s[q.order[i + 1]] : T.dur; };
  return T;
}
const go = (t, a, d = 0.7) => eInOut(ramp(t, a, a + d));                        // eased 0..1 from time a
const goOut = (t, a, d = 0.5) => eOut(ramp(t, a, a + d));
function integ(v, dur, dt = 0.02) {                                             // integral of a speed v(t) from 0: a phase for flow() that never jumps
  const q = [0]; for (let i = 1; i <= dur / dt + 2; i++) q.push(q[i - 1] + v((i - 0.5) * dt) * dt); return t => { const x = clamp(t / dt, 0, q.length - 2), i = Math.floor(x); return lerp(q[i], q[i + 1], x - i); };
}
const between = (t, a, b, d = 0.35) => eOut(ramp(t, a, a + d)) * (1 - ramp(t, b - 0.25, b));   // on from a to b

// ---------- an episode ----------
// heads: { L0: ['line one', 'line two'], ... }: a headline comes in with its line and stays until the next one
function short({ dir, chip, heads = {}, init, draw, info, size = 68, y = 338, T, brand = false }) {
  const keys = Object.keys(heads), H0 = keys.map((k, i) => {
    const h = Array.isArray(heads[k]) ? { l: heads[k] } : heads[k], tIn = h.at == null ? T.s[k.split('.')[0]] - 0.12 : h.at;
    return Object.assign({}, h, { tIn: i ? tIn : -0.8 });
  });
  H0.forEach((h, i) => { h.tOut = h.until != null ? h.until : i + 1 < H0.length ? H0[i + 1].tIn + 0.05 : null; });
  const n = 6, marks = [0]; for (let i = 1; i < n; i++) { const w = T.dur * i / n; let b = w, d = 9; for (const L of T.order) { const x = T.s[L] - 0.15; if (Math.abs(x - w) < d && x > marks[marks.length - 1] + 2) { d = Math.abs(x - w); b = x; } } marks.push(b); } marks.push(T.dur);
  const cuts = marks.filter((v, i) => i === 0 || v > marks[i - 1] + 0.5);
  if (process.argv[2] === 'lines') {
    const ts = T.order.map(L => (T.s[L] + 0.88 * (T.e[L] - T.s[L])).toFixed(2)); ts.push((T.dur - 0.4).toFixed(2)); process.argv.splice(2, 2, 'sheet', ts.join(','), process.argv[3] || 'build/lines.png');
  }
  gw.run({ dir, cuts, init, info, wait: LOGO.decode ? LOGO.decode().catch(() => 0) : new Promise(r => setTimeout(r, 80)), draw: (ctx, t) => {
    NOW.t = t; draw(ctx, t); if (brand) logo(ctx);
    gw.chip(ctx, t, chip);
    H0.forEach((h, i) => headline(ctx, t, h.l, h.tIn, h.tOut, { size: h.size || (i ? size : Math.max(size, 78)), y: h.y || (i ? y : 350), lh: h.lh }));
  } });
}

// ---------- surfaces ----------
const cache = {};
function tex(kind, seed = 3) {                                                  // full-page sheet of a material
  const key = kind + seed; if (cache[key]) return cache[key];
  if (['soil', 'sand', 'clay', 'rock'].includes(kind)) return (cache[key] = gw.makeGround({ yg: 0, strata: [{ to: H, kind }], seed, grass: false, topsoil: false }));
  const cv = createCanvas(W, H), g = cv.getContext('2d'), r = mulberry32(seed), base = { gravel: '#D9D3C6', concrete: '#CDD2D5', silt: '#CDBB97', peat: '#8A7355', water: '#8CC0F0', fill: '#C2A878' }[kind] || '#DDD';
  g.fillStyle = base; g.fillRect(0, 0, W, H);
  if (kind === 'gravel') for (let i = 0; i < 5200; i++) { const x = r() * W, y = r() * H, a = 9 + r() * 13; g.save(); g.translate(x, y); g.rotate(r() * 3); g.fillStyle = ['#B9B2A3', '#A59E90', '#CFC8B8', '#8F897C'][i % 4]; g.strokeStyle = 'rgba(60,55,45,0.55)'; g.lineWidth = 2; g.beginPath(); g.ellipse(0, 0, a, a * 0.72, 0, 0, 6.2832); g.fill(); g.stroke(); g.restore(); }
  else if (kind === 'concrete') for (let i = 0; i < 5200; i++) { g.fillStyle = r() < 0.5 ? 'rgba(120,128,134,0.35)' : 'rgba(255,255,255,0.5)'; g.beginPath(); g.arc(r() * W, r() * H, 1 + r() * 2.4, 0, 6.2832); g.fill(); }
  else if (kind === 'water') { const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, '#9CCBF4'); q.addColorStop(1, '#5B9FE4'); g.fillStyle = q; g.fillRect(0, 0, W, H); }
  else for (let i = 0; i < 6000; i++) { g.fillStyle = r() < 0.6 ? 'rgba(90,70,40,0.28)' : 'rgba(255,245,220,0.4)'; g.beginPath(); g.arc(r() * W, r() * H, 1 + r() * (kind === 'fill' ? 3.4 : 1.8), 0, 6.2832); g.fill(); }
  return (cache[key] = cv);
}
function poly(ctx, pts, close = true) { ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); if (close) ctx.closePath(); }
// textured polygon; o: dx, dy move the material with the shape, tint = colour laid over it, a = opacity, line = outline colour
function mat(ctx, kind, pts, o = {}) {
  if (o.a != null && o.a < 0.01) return;
  ctx.save(); ctx.globalAlpha *= o.a == null ? 1 : o.a; poly(ctx, pts); ctx.save(); ctx.clip(); ctx.drawImage(tex(kind, o.seed), o.dx || 0, o.dy || 0);
  if ((o.dy || 0) > 0) ctx.drawImage(tex(kind, o.seed), o.dx || 0, (o.dy || 0) - H); if ((o.dy || 0) < 0) ctx.drawImage(tex(kind, o.seed), o.dx || 0, (o.dy || 0) + H);
  if ((o.dx || 0) > 0) ctx.drawImage(tex(kind, o.seed), o.dx - W, o.dy || 0); if ((o.dx || 0) < 0) ctx.drawImage(tex(kind, o.seed), o.dx + W, o.dy || 0);
  if (o.tint) { ctx.fillStyle = o.tint; ctx.fillRect(0, 0, W, H); } ctx.restore();
  if (o.line) { ctx.strokeStyle = o.line; ctx.lineWidth = o.lw || 4; ctx.lineJoin = 'round'; poly(ctx, pts); ctx.stroke(); } ctx.restore();
}
const box = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
const wet = (ctx, pts, a = 0.42) => { if (a < 0.01) return; ctx.fillStyle = `rgba(24,104,214,${a.toFixed(3)})`; poly(ctx, pts); ctx.fill(); };
function sky(ctx) { if (!cache.sky) { const cv = createCanvas(W, H), g = cv.getContext('2d'), q = g.createLinearGradient(0, 0, 0, 900); q.addColorStop(0, C.skyTop); q.addColorStop(1, C.skyBot); g.fillStyle = q; g.fillRect(0, 0, W, H); cache.sky = cv; } ctx.drawImage(cache.sky, 0, 0); }
function veil(ctx, a, y = 0) { if (a > 0.004) { ctx.fillStyle = `rgba(247,243,235,${a.toFixed(3)})`; ctx.fillRect(0, y, W, H - y); } }
function panel(ctx, x, y, w, h, a = 1, o = {}) {                                 // paper card, a = opacity (slides up a little while it appears)
  if (a < 0.004) return; ctx.save(); ctx.globalAlpha *= a;
  ctx.save(); ctx.shadowColor = 'rgba(15,25,40,0.26)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 12; ctx.fillStyle = o.bg || '#FCF9F2'; ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r || 36); ctx.fill(); ctx.restore();
  ctx.strokeStyle = 'rgba(19,32,44,0.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x, y, w, h, o.r || 36); ctx.stroke();
  if (o.title) drawRich(ctx, o.title, x + 36, y + 54, 30, { font: 'TB', color: C.soft, maxWidth: w - 72 });
  ctx.restore();
}
function surface(ctx, pts, o = {}) {                                             // ground line with tufts of grass along a polyline
  ctx.save(); ctx.strokeStyle = SURF; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; poly(ctx, pts, false); ctx.stroke();
  if (o.grass !== false) { const r = mulberry32(o.seed || 5); ctx.lineWidth = 3.4;
    for (let i = 1; i < pts.length; i++) { const [xa, ya] = pts[i - 1], [xb, yb] = pts[i], n = Math.abs(xb - xa) / 30; for (let k = 0; k < n; k++) { const f = (k + r()) / n, x = lerp(xa, xb, f), y = lerp(ya, yb, f); for (let j = -1; j <= 1; j++) { const h = 11 + r() * 15, l = (r() - 0.5) * 12 + j * 5; if ((o.bare || []).some(([p, q]) => x > p && x < q)) continue; ctx.strokeStyle = r() < 0.5 ? C.grass : C.grass2; ctx.beginPath(); ctx.moveTo(x + j * 5, y - 1); ctx.quadraticCurveTo(x + j * 5 + l * 0.2, y - h * 0.6, x + j * 5 + l, y - h); ctx.stroke(); } } } }
  ctx.restore();
}

// ---------- labels ----------
const tag = (ctx, x, y, s, a = 1, o = {}) => pill(ctx, x, y, s, o.size || 32, Object.assign({ font: 'TB', alpha: a }, o));
function wtMark(ctx, x, y, a = 1) {                                             // water-table symbol standing on the line y
  if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = C.water; ctx.strokeStyle = C.paper; ctx.lineWidth = 3; ctx.lineJoin = 'round';
  poly(ctx, [[x - 22, y - 42], [x + 22, y - 42], [x, y - 7]]); ctx.fill(); ctx.stroke(); ctx.strokeStyle = HALO; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x - 15, y + 14); ctx.lineTo(x + 15, y + 14); ctx.moveTo(x - 8, y + 26); ctx.lineTo(x + 8, y + 26); ctx.stroke(); ctx.restore();
}
function dim(ctx, x1, y1, x2, y2, s, a = 1, o = {}) {                            // dimension line with end ticks and a label
  if (a < 0.01) return; const an = Math.atan2(y2 - y1, x2 - x1), nx = -Math.sin(an) * 13, ny = Math.cos(an) * 13, col = o.col || C.ink;
  ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round';
  for (const [c, w] of [[HALO, 10], [col, 4.5]]) { ctx.strokeStyle = c; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.moveTo(x1 - nx, y1 - ny); ctx.lineTo(x1 + nx, y1 + ny); ctx.moveTo(x2 - nx, y2 - ny); ctx.lineTo(x2 + nx, y2 + ny); ctx.stroke(); }
  ctx.restore(); if (s) tag(ctx, (x1 + x2) / 2 + (o.dx || 0), (y1 + y2) / 2 + (o.dy || 0), s, a, { size: o.size || 32, align: o.align, padX: 16, h: (o.size || 32) * 1.7, color: o.col });
}
function lead(ctx, px, py, lx, ly, s, a = 1, o = {}) {                           // label with a leader line to the point (px, py)
  if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = 'round';
  for (const [c, w] of [[HALO, 8], [o.line || C.ink, 3.5]]) { ctx.strokeStyle = c; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(lx, ly); ctx.stroke(); }
  ctx.fillStyle = o.line || C.ink; ctx.beginPath(); ctx.arc(px, py, 7, 0, 6.2832); ctx.fill(); ctx.restore(); tag(ctx, lx, ly, s, a, Object.assign({ size: 30, h: 52 }, o));
}
const say = (ctx, s, x, y, size, a = 1, o = {}) => { if (a > 0.005) return drawRich(ctx, s, x, y, size, Object.assign({ font: 'TB', alpha: a }, o)); };
function badge(ctx, x, y, s, p, o = {}) { const k = eBack(clamp(p)); if (k < 0.02) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); pill(ctx, 0, 0, `<w>${s}</w>`, o.size || 40, { font: 'TB', bg: o.bg || C.eff, h: (o.size || 40) * 1.8 }); ctx.restore(); }

// ---------- forces and stresses ----------
// stress on a vertical line from y0 to y1, p0 and p1 = widths in px; dir = side on which it is drawn (+1 right); arrows point to the line
function press(ctx, x, y0, y1, p0, p1, dir, col, a = 1, o = {}) {
  if (a < 0.01 || Math.max(p0, p1) < 1) return; ctx.save(); ctx.globalAlpha *= a; const at = y => lerp(p0, p1, (y - y0) / (y1 - y0));
  ctx.globalAlpha *= 1; ctx.fillStyle = col; ctx.save(); ctx.globalAlpha *= o.fill == null ? 0.22 : o.fill; poly(ctx, [[x, y0], [x + dir * p0, y0], [x + dir * p1, y1], [x, y1]]); ctx.fill(); ctx.restore();
  ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x + dir * p0, y0); ctx.lineTo(x + dir * p1, y1); ctx.stroke(); const n = o.n || 5;
  for (let k = 0; k < n; k++) { const y = lerp(y0, y1, (k + 0.7) / n), w = at(y); if (w > 22) arrow(ctx, x + dir * w, y, x + dir * 5, y, { w: o.w || 5, head: 17, color: col }); } ctx.restore();
}
const big = (ctx, x1, y1, x2, y2, col, a = 1, o = {}) => { if (a > 0.01 && Math.hypot(x2 - x1, y2 - y1) > 6) arrow(ctx, x1, y1, x2, y2, Object.assign({ w: 13, head: 40, color: col, outline: HALO, outlineW: 6, alpha: a }, o)); };
function gauge(ctx, x, y, f, a = 1, o = {}) {                                    // factor of safety dial, centre of the arc at (x, y)
  if (a < 0.005) return; const R = o.R || 210, k = R / 258, rb = R - 98 * k, ang = v => Math.PI * (1 + clamp((v - 0.5) / 1.2)), at = (th, r) => [x + r * Math.cos(th), y + r * Math.sin(th)];
  ctx.save(); ctx.globalAlpha *= a; const plate = () => { ctx.beginPath(); ctx.arc(x, y, R, Math.PI, 2 * Math.PI); ctx.lineTo(x + R, y + 62 * k); ctx.lineTo(x - R, y + 62 * k); ctx.closePath(); };
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7; ctx.fillStyle = C.paper; plate(); ctx.fill(); ctx.restore(); ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineJoin = 'round'; plate(); ctx.stroke();
  ctx.lineWidth = 38 * k; for (const [p, q, c] of [[0.5, 1, RED], [1, 1.3, AMBER], [1.3, 1.7, GREEN]]) { ctx.strokeStyle = c; ctx.beginPath(); ctx.arc(x, y, rb, ang(p), ang(q)); ctx.stroke(); }
  for (const [v, s] of [[1, '1.0'], [1.3, '1.3'], [1.5, '1.5']]) { const q = at(ang(v), R - 32 * k); drawRich(ctx, s, q[0], q[1] + 11 * k, 34 * k, { font: 'TB', align: 'center' }); }
  drawRich(ctx, o.bad || 'fails', x - R + 20 * k, y + 42 * k, 30 * k, { font: 'TB', color: RED }); drawRich(ctx, o.good || 'safe', x + R - 20 * k, y + 42 * k, 30 * k, { font: 'TB', color: GREEN, align: 'right' });
  const th = ang(f) + 0.008 * Math.sin(S.amb * 9); ctx.lineCap = 'round'; ctx.strokeStyle = C.ink; ctx.lineWidth = 10 * k; ctx.beginPath(); ctx.moveTo(...at(th + Math.PI, 24 * k)); ctx.lineTo(...at(th, rb - 24 * k)); ctx.stroke(); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 19 * k, 0, 6.2832); ctx.fill();
  drawRich(ctx, 'FACTOR OF SAFETY', x, y - R - 18, 24, { font: 'TB', color: C.soft, align: 'center', spacing: '3px' }); if (o.value !== false) tag(ctx, x, y + 62 * k + 50, `<o>${f.toFixed(2)}</o>`, 1, { size: 46, h: 76 }); ctx.restore();
}

// ---------- charts ----------
// axes in a box; xr, yr = ranges (yr[0] at the bottom; give [max, min] for depth downwards); returns mapping and line()
function plot(ctx, o) {
  const { x, y, w, h, xr, yr } = o, X = v => x + w * (v - xr[0]) / (xr[1] - xr[0]), Y = v => y + h - h * (v - yr[0]) / (yr[1] - yr[0]), a = o.a == null ? 1 : o.a; const fs_ = o.size || 26;
  if (a > 0.005) { ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = 'rgba(19,32,44,0.14)'; ctx.lineWidth = 2; for (const v of o.xg || []) { ctx.beginPath(); ctx.moveTo(X(v), y); ctx.lineTo(X(v), y + h); ctx.stroke(); } for (const v of o.yg || []) { ctx.beginPath(); ctx.moveTo(x, Y(v)); ctx.lineTo(x + w, Y(v)); ctx.stroke(); }
    const y0 = o.top ? y : y + h; ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; arrow(ctx, x, y0, x + w + 22, y0, { w: 4.5, head: 16 }); if (o.top) arrow(ctx, x, y, x, y + h + 22, { w: 4.5, head: 16 }); else arrow(ctx, x, y + h, x, y - 22, { w: 4.5, head: 16 });
    for (const v of o.xt || []) { const [q, s] = Array.isArray(v) ? v : [v, String(v)]; drawRich(ctx, s, X(q), o.top ? y - 14 : y + h + 36, fs_, { font: 'TS', align: 'center' }); } for (const v of o.yt || []) { const [q, s] = Array.isArray(v) ? v : [v, String(v)]; drawRich(ctx, s, x - 14, Y(q) + 9, fs_, { font: 'TS', align: 'right' }); }
    if (o.xl) drawRich(ctx, o.xl, x + w + 10, o.top ? y - 48 : y + h + 74, fs_ + 2, { font: 'TB', align: 'right' }); if (o.yl) drawRich(ctx, o.yl, x - (o.yldx || 0), o.top ? y + h + 54 : y - 40, fs_ + 2, { font: 'TB' }); ctx.restore(); }
  // line: pts = [[x, y], ...] in data units or a function of x; p = share drawn
  const line = (pts, p = 1, q = {}) => { if (p <= 0.001 || a < 0.005) return null; if (typeof pts === 'function') { const f = pts, r = q.r || xr; pts = Array.from({ length: 121 }, (_, i) => { const v = lerp(r[0], r[1], i / 120); return [v, f(v)]; }); }
    const P = pts.map(d => [X(d[0]), Y(d[1])]), L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const end = L[L.length - 1] * clamp(p); ctx.save(); ctx.globalAlpha *= a * (q.a == null ? 1 : q.a); ctx.strokeStyle = q.col || C.eff; ctx.lineWidth = q.w || 7; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; if (q.dash) ctx.setLineDash(q.dash);
    ctx.beginPath(); ctx.moveTo(...P[0]); let tip = P[0]; for (let i = 1; i < P.length; i++) { if (L[i] <= end) { ctx.lineTo(...P[i]); tip = P[i]; } else { const f = (end - L[i - 1]) / Math.max(1e-9, L[i] - L[i - 1]); tip = [lerp(P[i - 1][0], P[i][0], f), lerp(P[i - 1][1], P[i][1], f)]; ctx.lineTo(...tip); break; } } ctx.stroke(); ctx.restore(); return tip; };
  const dot = (vx, vy, r = 11, col = C.eff, al = 1) => { if (al < 0.01) return; ctx.save(); ctx.globalAlpha *= a * al; ctx.fillStyle = col; ctx.strokeStyle = C.paper; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(X(vx), Y(vy), r, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.restore(); };
  return { X, Y, line, dot };
}
// horizontal bar of parts [[value, colour, label], ...]; k = px per unit
function bar(ctx, x, y, h, parts, k, a = 1, o = {}) {
  if (a < 0.01) return x; ctx.save(); ctx.globalAlpha *= a; const tot = parts.reduce((s, p) => s + p[0], 0) * k; ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.2)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 6; ctx.fillStyle = C.paper; ctx.beginPath(); ctx.roundRect(x, y, Math.max(tot, 2), h, 14); ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, Math.max(tot, 2), h, 14); ctx.clip(); let q = x; for (const [v, c] of parts) { ctx.fillStyle = c; ctx.fillRect(q, y, v * k + 0.5, h); q += v * k; } ctx.restore(); q = x;
  for (const [v, , s] of parts) { if (s && v * k > 60) drawRich(ctx, s, q + v * k / 2, y + h / 2 + 11, o.size || 32, { font: 'TB', align: 'center', maxWidth: v * k - 16 }); q += v * k; } ctx.restore(); return x + tot;
}

// ---------- grains ----------
// n circles dropped into a box and settled under gravity (deterministic); returns [{x, y, r}]
function pack(x, y, w, h, n, r0, r1, seed = 1, it = 420) {
  const R = mulberry32(seed), G = Array.from({ length: n }, () => ({ x: x + R() * w, y: y + R() * h, r: r0 + (r1 - r0) * R() })), g = (r0 + r1) * 0.05;
  for (let k = 0; k < it; k++) { for (const a of G) a.y += g * (1 - k / it) + 0.15; for (let s = 0; s < 3; s++) { for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const a = G[i], b = G[j], dx = b.x - a.x, dy = b.y - a.y, m = a.r + b.r; if (Math.abs(dx) > m || Math.abs(dy) > m) continue; const d = Math.hypot(dx, dy) || 0.01; if (d < m) { const q = (m - d) / 2 / d; a.x -= dx * q; a.y -= dy * q; b.x += dx * q; b.y += dy * q; } }
    for (const a of G) { a.x = clamp(a.x, x + a.r, x + w - a.r); a.y = Math.min(a.y, y + h - a.r); } } }
  return G;
}
function grain(ctx, x, y, r, i = 0, o = {}) {
  ctx.fillStyle = o.col || C.grain[i % 5]; ctx.strokeStyle = o.edge || C.grainEdge; ctx.lineWidth = o.lw || Math.max(2, r * 0.09); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.stroke();
  if (r > 13) { ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.beginPath(); ctx.ellipse(x - r * 0.3, y - r * 0.36, r * 0.32, r * 0.2, -0.6, 0, 6.2832); ctx.fill(); }
}
const grains = (ctx, G, o) => G.forEach((g, i) => grain(ctx, g.x, g.y, g.r, i, o));

// ---------- things ----------
const shape = (ctx, pts, fill, lw = 4, col = C.ink) => { poly(ctx, pts); ctx.fillStyle = fill; ctx.fill(); if (lw) { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); } };
const rr = (ctx, x, y, w, h, r, fill, lw = 4, col = C.ink) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (lw) { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke(); } };
const at = (ctx, x, y, o, f) => { ctx.save(); ctx.translate(x, y); if (o && o.rot) ctx.rotate(o.rot); if (o && o.k) ctx.scale(o.k * (o.flip ? -1 : 1), o.k); if (o && o.a != null) ctx.globalAlpha *= o.a; f(); ctx.restore(); };
const building = (ctx, x, y, w, h, fl, o = {}) => at(ctx, x, y, o, () => {        // (x, y) = middle of the base
  rr(ctx, -w / 2, -h, w, h, 3, o.col || '#F1ECE2', 5); rr(ctx, -w / 2 - 10, -h - 14, w + 20, 18, 4, C.ink, 0); const n = Math.max(2, Math.round(w / 74)), fh = h / fl;
  for (let i = 0; i < fl; i++) for (let j = 0; j < n; j++) { const cx = -w / 2 + w * (j + 0.5) / n, cy = -h + fh * i + fh * 0.24; if (i === fl - 1 && j === Math.floor(n / 2) && n % 2) rr(ctx, cx - 18, cy - 4, 36, fh - fh * 0.24 + 4, 2, STEEL, 3); else rr(ctx, cx - 18, cy, 36, Math.min(34, fh * 0.5), 2, '#A9C1D6', 3); }
  if (fl > 1) { ctx.strokeStyle = 'rgba(19,32,44,0.25)'; ctx.lineWidth = 3; for (let i = 1; i < fl; i++) { ctx.beginPath(); ctx.moveTo(-w / 2 + 4, -h + fh * i); ctx.lineTo(w / 2 - 4, -h + fh * i); ctx.stroke(); } } });
const house = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { rr(ctx, -80, -92, 160, 92, 2, o.col || '#F6EFDF', 5); shape(ctx, [[-102, -90], [0, -164], [102, -90]], o.roof || '#C4552F', 5); rr(ctx, -52, -66, 38, 34, 2, '#A9C1D6', 3); rr(ctx, 18, -70, 34, 70, 2, STEEL, 3); });
const tree = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { rr(ctx, -8, -60, 16, 60, 2, '#7A5A34', 3); for (const [a, b, r, c] of [[-30, -92, 36, '#5C9A47'], [30, -96, 36, '#5C9A47'], [0, -126, 44, '#6BAA54']]) { ctx.fillStyle = c; ctx.strokeStyle = '#2F5E27'; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(a, b, r, 0, 6.2832); ctx.fill(); ctx.stroke(); } ctx.fillStyle = '#6BAA54'; ctx.beginPath(); ctx.arc(0, -100, 34, 0, 6.2832); ctx.fill(); });
const person = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { ctx.lineCap = 'round'; ctx.strokeStyle = STEEL; ctx.lineWidth = 13; ctx.beginPath(); ctx.moveTo(-8, -46); ctx.lineTo(-11, -5); ctx.moveTo(8, -46); ctx.lineTo(11, -5); ctx.stroke(); rr(ctx, -19, -98, 38, 56, 12, o.vest || '#F08A24', 3); ctx.strokeStyle = o.vest || '#F08A24'; ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(-19, -88); ctx.lineTo(-30, -56); ctx.moveTo(19, -88); ctx.lineTo(o.point ? 48 : 30, o.point ? -92 : -56); ctx.stroke(); ctx.fillStyle = '#F2C9A0'; ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, -114, 15, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#FFD23C'; ctx.beginPath(); ctx.arc(0, -117, 17, Math.PI, 0); ctx.closePath(); ctx.fill(); ctx.stroke(); });
const wheel = (ctx, x, y, r, rot = 0) => { ctx.fillStyle = '#22303C'; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.fillStyle = '#AEB9C2'; ctx.beginPath(); ctx.arc(x, y, r * 0.5, 0, 6.2832); ctx.fill(); ctx.strokeStyle = '#22303C'; ctx.lineWidth = r * 0.12; for (let k = 0; k < 3; k++) { const q = rot + k * Math.PI / 3; ctx.beginPath(); ctx.moveTo(x - r * 0.45 * Math.cos(q), y - r * 0.45 * Math.sin(q)); ctx.lineTo(x + r * 0.45 * Math.cos(q), y + r * 0.45 * Math.sin(q)); ctx.stroke(); } };
const car = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { ctx.beginPath(); ctx.moveTo(-78, -20); ctx.lineTo(-76, -44); ctx.quadraticCurveTo(-60, -50, -46, -50); ctx.lineTo(-26, -80); ctx.lineTo(26, -80); ctx.lineTo(48, -50); ctx.quadraticCurveTo(76, -46, 80, -20); ctx.closePath(); ctx.fillStyle = o.col || '#D2402A'; ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.stroke(); shape(ctx, [[-34, -50], [-20, -72], [-3, -72], [-3, -50]], '#A9C1D6', 3); shape(ctx, [[5, -50], [5, -72], [22, -72], [36, -50]], '#A9C1D6', 3); wheel(ctx, -44, -18, 18, o.w); wheel(ctx, 46, -18, 18, o.w); });
const truck = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { rr(ctx, -150, -128, 190, 92, 6, o.col || '#2F7FC4', 4); rr(ctx, 48, -112, 78, 76, 10, '#F2B441', 4); shape(ctx, [[84, -102], [112, -102], [120, -72], [84, -72]], '#A9C1D6', 3); rr(ctx, -152, -40, 280, 14, 3, C.ink, 0); for (const q of [-112, -66, 88]) wheel(ctx, q, -22, 22, o.w); if (o.label) drawRich(ctx, `<w>${o.label}</w>`, -55, -70, 34, { font: 'TB', align: 'center' }); });
const excavator = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { const b = o.boom == null ? 0.5 : o.boom; rr(ctx, -92, -34, 170, 34, 17, '#22303C', 0); for (let k = 0; k < 5; k++) { ctx.fillStyle = '#7D8A96'; ctx.beginPath(); ctx.arc(-72 + k * 33, -17, 9, 0, 6.2832); ctx.fill(); } rr(ctx, -88, -104, 122, 66, 8, '#F2A81D', 4); rr(ctx, -10, -146, 56, 76, 8, '#F2A81D', 4); rr(ctx, 0, -138, 38, 40, 4, '#A9C1D6', 3); ctx.strokeStyle = C.ink; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const p0 = [44, -84], p1 = [44 + 112 * Math.cos(b), -84 - 112 * Math.sin(b)], q = o.stick == null ? 1.1 : o.stick, p2 = [p1[0] + 104 * Math.cos(q), p1[1] + 104 * Math.sin(q)]; for (const [c, w] of [[C.ink, 24], ['#F2A81D', 16]]) { ctx.strokeStyle = c; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(...p0); ctx.lineTo(...p1); ctx.lineTo(...p2); ctx.stroke(); } at(ctx, p2[0], p2[1], { rot: o.bucket || 0 }, () => shape(ctx, [[-20, -8], [18, -8], [24, 22], [6, 40], [-18, 30]], STEEL, 4)); });
const roller = (ctx, x, y, o = {}) => at(ctx, x, y, o, () => { rr(ctx, -60, -150, 150, 70, 10, '#F2A81D', 4); rr(ctx, -20, -214, 78, 70, 6, '#F2A81D', 4); rr(ctx, -10, -206, 56, 44, 4, '#A9C1D6', 3); ctx.strokeStyle = C.ink; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(-60, -110); ctx.lineTo(-104, -62); ctx.stroke(); wheel(ctx, 56, -46, 46, o.w); ctx.fillStyle = '#7D8A96'; ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(-104, -62, 62, 0, 6.2832); ctx.fill(); ctx.stroke(); ctx.lineWidth = 4; for (let q = 0; q < 3; q++) { const a = (o.w || 0) + q * Math.PI / 3; ctx.beginPath(); ctx.moveTo(-104 - 44 * Math.cos(a), -62 - 44 * Math.sin(a)); ctx.lineTo(-104 + 44 * Math.cos(a), -62 + 44 * Math.sin(a)); ctx.stroke(); } });
const drop = (ctx, x, y, r, a = 1) => { if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = C.water; ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y - r * 1.7); ctx.bezierCurveTo(x + r * 0.5, y - r * 0.8, x + r, y - r * 0.2, x + r, y + r * 0.2); ctx.arc(x, y + r * 0.2, r, 0, Math.PI); ctx.bezierCurveTo(x - r, y - r * 0.2, x - r * 0.5, y - r * 0.8, x, y - r * 1.7); ctx.fill(); ctx.stroke(); ctx.restore(); };
const spring = (ctx, x, y0, y1, w = 60, n = 9, col = C.eff, lw = 10) => { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y0); const a = lerp(y0, y1, 0.08), b = lerp(y0, y1, 0.92); ctx.lineTo(x, a); for (let i = 1; i < n; i++) ctx.lineTo(x + (i % 2 ? w / 2 : -w / 2), lerp(a, b, i / n)); ctx.lineTo(x, b); ctx.lineTo(x, y1); ctx.stroke(); };
const block = (ctx, x, y, w, h, s, o = {}) => { rr(ctx, x - w / 2, y - h, w, h, 10, o.col || C.ink, 0); drawRich(ctx, `<w>${s}</w>`, x, y - h / 2 + 13, o.size || 36, { font: 'TB', align: 'center', maxWidth: w - 20 }); };   // a load, (x, y) = middle of its base
function rain(ctx, a = 1, y1 = 900, seed = 19) { if (a < 0.01) return; const k = 'rain' + seed; if (!cache[k]) { const r = mulberry32(seed); cache[k] = Array.from({ length: 110 }, () => [r() * (W + 200), r(), 1300 + 500 * r(), 26 + 16 * r(), 0.22 + 0.24 * r()]); } ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, y1); ctx.clip(); ctx.lineCap = 'round'; ctx.lineWidth = 3; for (const [x0, ph, v, l, al] of cache[k]) { const y = ((ph + S.amb * v / 1500) % 1) * 1500 - 60, x = x0 - y * 0.16; ctx.strokeStyle = `rgba(43,123,224,${(al * a).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + l * 0.16, y - l); ctx.stroke(); } ctx.restore(); }
// dots or short arrows running along a polyline: water on its way (n marks, v = lengths per second)
function flow(ctx, pts, a = 1, o = {}) {
  if (a < 0.01) return; const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); const tot = L[L.length - 1], n = o.n || Math.max(2, Math.round(tot / 110));
  const P = s => { s = clamp(s, 0, tot); let i = 1; while (i < L.length - 1 && L[i] < s) i++; const f = (s - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1]); return [lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)]; };
  for (let k = 0; k < n; k++) { const f = (S.amb * (o.v || 0.25) + k / n + (o.ph || 0)) % 1, q = Math.min(1, Math.sin(Math.PI * f) * 2.2) * a; if (o.dots) { const p = P(f * tot); ctx.save(); ctx.globalAlpha *= q; ctx.fillStyle = o.col || C.waterDeep; ctx.beginPath(); ctx.arc(p[0], p[1], o.r || 7, 0, 6.2832); ctx.fill(); ctx.restore(); } else { const l = o.l || 46, p = P(f * (tot - l)), r = P(f * (tot - l) + l); arrow(ctx, p[0], p[1], r[0], r[1], { w: o.w || 7, head: 20, color: o.col || C.waterDeep, outline: HALO, outlineW: 4, alpha: q }); } }
}
const table = (ctx, y, col = '#E3DAC9') => { ctx.fillStyle = col; ctx.fillRect(0, y, W, H - y); ctx.strokeStyle = '#8A6B45'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); };   // a table top to stand things on
function lens(ctx, x, y, r, a, f, o = {}) {                                       // round close-up: f draws in page coordinates and is cut to the circle; o.to = point it shows
  if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; if (o.to) { ctx.strokeStyle = C.ink; ctx.lineWidth = 5; const d = Math.hypot(o.to[0] - x, o.to[1] - y); ctx.beginPath(); ctx.moveTo(x + (o.to[0] - x) * r / d, y + (o.to[1] - y) * r / d); ctx.lineTo(...o.to); ctx.stroke(); }
  ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fillStyle = o.bg || '#FCF9F2'; ctx.fill(); ctx.clip(); f(); ctx.restore(); ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.stroke(); ctx.restore();
}
// ---------- short forms (Shorts 50 on) ----------
// const { A, on, g, o } = k.fx(T): times are written 'L3' (start of line 3), 'L3.1' (its second phrase), 'e3' (end of line 3), all with an optional '+.4' or '-.2'
const NOW = { t: 0 };
function fx(T) {
  const mem = {}, A = q => { if (typeof q === 'number') return q; if (mem[q] != null) return mem[q]; const m = /^(L|e)(\d+)(?:\.(\d+))?([+-][\d.]+)?$/.exec(q); if (!m) throw new Error('time ' + q); const L = 'L' + m[2]; return (mem[q] = (m[1] === 'e' ? T.e[L] : T.c(L, +(m[3] || 0))) + (+m[4] || 0)); };
  return { A, on: (a, b = 1e6, d = 0.35) => between(NOW.t, A(a), A(b), d), g: (a, d = 0.7) => go(NOW.t, A(a), d), o: (a, d = 0.5) => goOut(NOW.t, A(a), d), lin: (a, b) => ramp(NOW.t, A(a), A(b)), past: a => NOW.t >= A(a) };
}
// sky and layers: strata = [[kind, y of its underside, tint], ...]; o.grass = tufts, o.bare = [[x0, x1], ...]
function ground(ctx, yg, strata = [['soil', H]], o = {}) { if (o.sky !== false) sky(ctx); let y = yg; strata.forEach(([kind, to, tint], i) => { mat(ctx, kind, box(0, y, W, to - y + 1), { tint, seed: 3 + i }); if (i) { ctx.strokeStyle = 'rgba(60,40,20,0.45)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } y = to; }); if (o.line !== false) surface(ctx, [[-10, yg], [W + 10, yg]], { seed: o.seed || 5, bare: o.bare, grass: o.grass }); }
const al = (ctx, a, f) => { if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= clamp(a); f(); ctx.restore(); };                                // draw with an opacity
const stroke = (ctx, pts, col = C.ink, w = 6, o = {}) => { if (o.a != null && o.a < 0.01) return; ctx.save(); ctx.globalAlpha *= o.a == null ? 1 : o.a; ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineJoin = 'round'; ctx.lineCap = o.cap || 'round'; if (o.dash) ctx.setLineDash(o.dash); if (o.halo) { ctx.save(); ctx.strokeStyle = HALO; ctx.lineWidth = w + 7; poly(ctx, pts, !!o.close); ctx.stroke(); ctx.restore(); } poly(ctx, pts, !!o.close); ctx.stroke(); ctx.restore(); };
const disc = (ctx, x, y, r, col, a = 1, lw = 0) => { if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); if (lw) { ctx.strokeStyle = C.ink; ctx.lineWidth = lw; ctx.stroke(); } ctx.restore(); };
const ring = (ctx, x, y, r, col, a = 1, w = 8) => { if (a < 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); ctx.arc(x, y, r + 3 * Math.sin(S.amb * 5), 0, 6.2832); ctx.stroke(); ctx.restore(); };
const curve = (f, x0, x1, n = 40) => Array.from({ length: n + 1 }, (_, i) => { const x = lerp(x0, x1, i / n); return [x, f(x)]; });          // points of y = f(x)
const jar = (ctx, x, y, w, h, a = 1) => al(ctx, a, () => { ctx.strokeStyle = STEEL; ctx.lineWidth = 9; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; poly(ctx, [[x, y], [x, y + h - 26], [x + 26, y + h], [x + w - 26, y + h], [x + w, y + h - 26], [x + w, y]], false); ctx.stroke(); ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x + 22, y + 30); ctx.lineTo(x + 22, y + h - 60); ctx.stroke(); });   // glass jar, open at the top
const LOGO = new (require('@napi-rs/canvas').Image)(); LOGO.src = fs.readFileSync(path.join(__dirname, 'logo84.png'));
const logo = ctx => { if (LOGO.width) ctx.drawImage(LOGO, 80, 72); };
module.exports = Object.assign({}, gw, { NOW, fx, ground, al, stroke, disc, ring, curve, jar, logo, SURF, HALO, RED, AMBER, GREEN, STEEL, CONC, cues, go, goOut, between, integ, short, tex, poly, mat, box, wet, sky, veil, panel, surface, tag, wtMark, dim, lead, say, badge, press, big, gauge, plot, bar, pack, grain, grains, shape, rr, at, building, house, tree, person, wheel, car, truck, excavator, roller, drop, spring, block, rain, flow, table, lens });
