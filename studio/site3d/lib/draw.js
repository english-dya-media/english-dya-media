'use strict';
// Drawing tools for the 2D layer of site3d clips (node canvas, on top of the rendered frames): dark panels, pills with
// leaders, haloed labels, and the caption block of narrated lessons. Fonts and easing come from the studio's gw.js.
const gw = require('../../lib/gw.js');
const { clamp, lerp, ramp, eOut, eIn } = gw;
const INK = '19,32,44', ORANGE = '#FF8B3D', WHITE = '#FFFFFF', SOFT = '#CBD3DB', CREAM = '#F1E9D2';
const smooth = p => { p = clamp(p); return p * p * (3 - 2 * p); };
const fade = (t, a, b, dIn = 0.3, dOut = 0.25) => eOut(ramp(t, a, a + dIn)) * (b == null ? 1 : 1 - eIn(ramp(t, b - dOut, b)));
const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
function panel(ctx, x, y, w, h, r = 22, opacity = 0.88) {         // a dark translucent card
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.38)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 8; ctx.fillStyle = `rgba(${INK},${opacity})`; rr(ctx, x, y, w, h, r); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.strokeStyle = 'rgba(255,255,255,0.11)'; ctx.lineWidth = 2; rr(ctx, x + 1, y + 1, w - 2, h - 2, r - 1); ctx.stroke(); ctx.restore();
}
function leader(ctx, x0, y0, x1, y1, dot = true) {                 // a white line with a dark edge, ending in a dot
  ctx.save(); ctx.lineCap = 'round';
  ctx.strokeStyle = `rgba(${INK},0.55)`; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
  ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
  if (dot) { ctx.fillStyle = `rgba(${INK},0.6)`; ctx.beginPath(); ctx.arc(x1, y1, 10, 0, 6.2832); ctx.fill(); ctx.fillStyle = WHITE; ctx.beginPath(); ctx.arc(x1, y1, 7.5, 0, 6.2832); ctx.fill();
    ctx.fillStyle = ORANGE; ctx.beginPath(); ctx.arc(x1, y1, 4.2, 0, 6.2832); ctx.fill(); }
  ctx.restore();
}
// a dark pill with white text at (x, y): its centre, or its left / right end with o.align; o.to = [x, y] adds a leader;
// o.fixed = a template such as '00.0 m' keeps the pill and its digits from jumping while a number runs
function tag(ctx, str, x, y, o = {}) {
  const a = o.alpha == null ? 1 : o.alpha; if (a < 0.01) return;
  const size = o.size || 30; ctx.save(); ctx.globalAlpha *= a; ctx.font = `${size}px TS`;
  const dw = ctx.measureText('0').width, wOf = s => [...s].reduce((w, c) => w + (/\d/.test(c) && o.fixed ? dw : ctx.measureText(c).width), 0);
  const tw = o.fixed ? wOf(o.fixed) : ctx.measureText(str).width, padX = size * 0.6, h = Math.round(size * 1.7), w = tw + 2 * padX;
  const left = o.align === 'left' ? x : o.align === 'right' ? x - w : x - w / 2;
  if (o.to) leader(ctx, clamp(o.to[0], left + h / 2, left + w - h / 2), y, o.to[0], o.to[1]);
  ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4; ctx.fillStyle = o.bg || `rgba(${INK},0.9)`; rr(ctx, left, y - h / 2, w, h, h / 2); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.fillStyle = o.color || WHITE; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  if (o.fixed) { let cx = left + padX + (tw - wOf(str)); for (const c of str) { const cw = /\d/.test(c) ? dw : ctx.measureText(c).width; ctx.fillText(c, cx + (cw - ctx.measureText(c).width) / 2, y + size * 0.36); cx += cw; } }
  else ctx.fillText(str, left + padX, y + size * 0.36);
  ctx.restore(); return { left, w, h };
}
function label(ctx, str, x, y, size, o = {}) {                     // text with a dark halo, for writing on the ground
  const a = o.alpha == null ? 1 : o.alpha; if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha *= a; ctx.font = `${size}px ${o.font || 'TS'}`; ctx.textAlign = o.align || 'left'; ctx.textBaseline = 'alphabetic';
  if (o.rot) { ctx.translate(x, y); ctx.rotate(o.rot); x = 0; y = 0; }
  ctx.lineJoin = 'round'; ctx.lineWidth = o.haloW || size * 0.3; ctx.strokeStyle = o.halo || `rgba(${INK},0.7)`; ctx.strokeText(str, x, y);
  ctx.fillStyle = o.color || WHITE; ctx.fillText(str, x, y); ctx.restore();
}
function dashed(ctx, x0, y0, x1, y1, color, w, dash, edge = true) {
  ctx.save(); ctx.lineCap = 'butt'; ctx.setLineDash(dash);
  if (edge) { ctx.strokeStyle = `rgba(${INK},0.5)`; ctx.lineWidth = w + 4; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); }
  ctx.strokeStyle = color; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.restore();
}
function inkPill(ctx, str, x, y, alignRight = false, a = 1, dot = false) {   // like the chip of the Shorts
  ctx.save(); ctx.globalAlpha *= a; ctx.font = '26px TB'; ctx.letterSpacing = '4px';
  const w = ctx.measureText(str).width + 44 + (dot ? 26 : 0), left = alignRight ? x - w : x;
  ctx.fillStyle = `rgb(${INK})`; rr(ctx, left, y, w, 52, 26); ctx.fill();
  if (dot) { ctx.fillStyle = ORANGE; ctx.beginPath(); ctx.arc(left + 31, y + 26, 7, 0, 6.2832); ctx.fill(); }
  ctx.fillStyle = WHITE; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.fillText(str, left + 22 + (dot ? 26 : 0), y + 36); ctx.restore();
}
// one line of text in which *starred* words are orange; returns its width (draws nothing when o.measure is set)
function rich(ctx, str, x, y, size, o = {}) {
  const font = o.font || 'TS', parts = str.split('*').map((s, i) => ({ s, hot: i % 2 === 1 })).filter(p => p.s);
  ctx.save(); ctx.font = `${size}px ${font}`; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  const w = parts.reduce((a, p) => a + ctx.measureText(p.s).width, 0);
  if (!o.measure) { let cx = o.align === 'center' ? x - w / 2 : o.align === 'right' ? x - w : x; ctx.globalAlpha *= o.alpha == null ? 1 : o.alpha;
    for (const p of parts) { ctx.fillStyle = p.hot ? (o.hot || ORANGE) : (o.color || WHITE); ctx.fillText(p.s, cx, y); cx += ctx.measureText(p.s).width; } }
  ctx.restore(); return w;
}
// The caption block of a narrated lesson: what the voice is saying, in one or two large lines ("|" breaks the line,
// *stars* mark the words to notice). lines = [{ t0, text, size }] in order of time; the block resizes from one to the next.
function captions(ctx, t, lines, o = {}) {
  const cx = o.cx || 540, bottom = o.bottom || 1490, padX = 44, maxW = o.maxW || 820;
  let k = 0; while (k + 1 < lines.length && t >= lines[k + 1].t0) k++;
  const cur = lines[k], next = lines[k + 1], prev = lines[k - 1];
  const dims = L => { const size = L.size || 44, rows = L.text.split('|'), w = Math.min(maxW, Math.max(...rows.map(r => rich(ctx, r, 0, 0, size, { measure: true, font: L.font || 'HD' }))) + 2 * padX), h = rows.length * size * 1.28 + 44; return { size, rows, w, h }; };
  const d = dims(cur); let w = d.w, h = d.h;
  if (prev && t < cur.t0 + 0.28) { const p = dims(prev), e = eOut(ramp(t, cur.t0, cur.t0 + 0.28)); w = lerp((p.w + w) / 2, w, e); h = lerp((p.h + h) / 2, h, e); }
  if (next && t > next.t0 - 0.18) { const n = dims(next), e = eIn(ramp(t, next.t0 - 0.18, next.t0)); w = lerp(w, (w + n.w) / 2, e); h = lerp(h, (h + n.h) / 2, e); }
  panel(ctx, cx - w / 2, bottom - h, w, h, 28, 0.9);
  const aIn = prev ? eOut(ramp(t, cur.t0, cur.t0 + 0.28)) : 1, aOut = next ? 1 - eIn(ramp(t, next.t0 - 0.18, next.t0)) : 1, dy = (1 - aIn) * 12;
  d.rows.forEach((r, i) => rich(ctx, r, cx, bottom - d.h + 22 + d.size * 0.98 + i * d.size * 1.28 + dy, d.size, { align: 'center', alpha: aIn * aOut, font: cur.font || 'HD' }));
  return { top: bottom - h, w };
}
module.exports = { gw, INK, ORANGE, WHITE, SOFT, CREAM, smooth, fade, rr, panel, leader, tag, label, dashed, inkPill, rich, captions };
