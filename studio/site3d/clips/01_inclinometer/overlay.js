'use strict';
// The 2D layer of clip 01: step captions, tags that follow things in the scene, the casing seen from above and the profile chart.
// Every number shown comes from the scene (build/meta.json and the per-frame state in build/anchors.json); none is typed in here.
const gw = require('../../../lib/gw.js');
const { clamp, lerp, ramp, eOut, eIn } = gw;
const smooth = p => { p = clamp(p); return p * p * (3 - 2 * p); };
const INK = '19,32,44', ORANGE = '#FF8B3D', WHITE = '#FFFFFF', SOFT = '#CBD3DB', CREAM = '#F1E9D2';
const READ = 0.5;                                                  // metres between readings: the wheelbase of the probe
const CHIP = 'INSTALLING AN INCLINOMETER';
const CAP = { cx: 540, top: 1306, h: 184, padX: 46, title: 54, sub: 33 };
const CH = { left: 598, right: 932, top: 600, x0: 686, pxmm: 6.3 };   // the chart: its depth axis is the borehole's own, on screen
let M, AN, N, STEPS, F0, LAYER_T, EVERY;

function init(meta, anchors, total) {
  M = meta; AN = anchors; N = total; F0 = anchors[0]; EVERY = M.WEEKS / M.VISITS.length;
  STEPS = [
    { t0: 0, n: 0, title: 'This slope is creeping', sub: 'How deep does the slide go?' },
    { t0: M.T.drill, n: 1, title: 'Drill a borehole', sub: 'through the slide, into stable ground' },
    { t0: M.T.casing, n: 2, title: 'Lower the grooved casing', sub: 'one pair of grooves facing downslope' },
    { t0: M.T.grout, n: 3, title: 'Grout it in place', sub: 'cement-bentonite grout, from the bottom up' },
    { t0: M.T.survey, n: 4, title: 'Take the baseline survey', sub: `once the grout has set: read every ${READ} m` },
    { t0: M.T.weeks, n: 5, title: 'Come back and repeat', sub: `same depths, every ${EVERY} weeks` },
    { t0: M.T.profile, n: 6, title: 'Read the profile', sub: 'the kink marks the slip surface' },
  ];
  const reach = z => { for (let f = 0; f < N; f++) if (AN[f].st.dug >= z) return f / M.fps; return 1e9; };   // when the auger gets there
  LAYER_T = { colluvium: reach(0.5), clay: reach(M.LAYERS.colluvium + 0.4), rock: reach(M.LAYERS.rock + 0.4) };
}

// ---------- small tools ----------
const fade = (t, a, b, dIn = 0.3, dOut = 0.25) => eOut(ramp(t, a, a + dIn)) * (b == null ? 1 : 1 - eIn(ramp(t, b - dOut, b)));
const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
const along = (list, z) => { const u = clamp(z / 0.5, 0, list.length - 1), i = Math.min(list.length - 2, Math.floor(u)), f = u - i; return [lerp(list[i][0], list[i + 1][0], f), lerp(list[i][1], list[i + 1][1], f)]; };
const rides = z => smooth((M.SLIP + M.ZH - z) / (2 * M.ZH));        // share of the movement at depth z: 1 above the shear band, 0 below (as in the scene)
function panel(ctx, x, y, w, h, r, opacity = 0.87) {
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
  ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4; ctx.fillStyle = `rgba(${INK},0.9)`; rr(ctx, left, y - h / 2, w, h, h / 2); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.fillStyle = o.color || WHITE; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  if (o.fixed) { let cx = left + padX + (tw - wOf(str)); for (const c of str) { const cw = /\d/.test(c) ? dw : ctx.measureText(c).width; ctx.fillText(c, cx + (cw - ctx.measureText(c).width) / 2, y + size * 0.36); cx += cw; } }
  else ctx.fillText(str, left + padX, y + size * 0.36);
  ctx.restore();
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
function inkPill(ctx, str, x, y, alignRight, a, dot) {             // like the chip of the Shorts
  ctx.save(); ctx.globalAlpha *= a; ctx.font = '26px TB'; ctx.letterSpacing = '4px';
  const w = ctx.measureText(str).width + 44 + (dot ? 26 : 0), left = alignRight ? x - w : x;
  ctx.fillStyle = `rgb(${INK})`; rr(ctx, left, y, w, 52, 26); ctx.fill();
  if (dot) { ctx.fillStyle = ORANGE; ctx.beginPath(); ctx.arc(left + 31, y + 26, 7, 0, 6.2832); ctx.fill(); }
  ctx.fillStyle = WHITE; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.fillText(str, left + 22 + (dot ? 26 : 0), y + 36); ctx.restore();
}

// ---------- the caption: step number, title, one line of detail, progress ----------
function capWidth(ctx, s) {
  ctx.font = `${CAP.title}px HD`; const tw = ctx.measureText(s.title).width + (s.n ? ctx.measureText(String(s.n)).width + 22 : 0);
  ctx.font = `${CAP.sub}px TS`; return Math.min(820, Math.max(tw, ctx.measureText(s.sub).width, 444) + 2 * CAP.padX);
}
function caption(ctx, t) {
  let k = 0; while (k + 1 < STEPS.length && t >= STEPS[k + 1].t0) k++;
  const s = STEPS[k], next = STEPS[k + 1], prev = STEPS[k - 1], tEnd = next ? next.t0 : M.duration;
  let w = capWidth(ctx, s);
  if (prev && t < s.t0 + 0.3) w = lerp((capWidth(ctx, prev) + w) / 2, w, eOut(ramp(t, s.t0, s.t0 + 0.3)));
  if (next && t > next.t0 - 0.2) w = lerp(w, (w + capWidth(ctx, next)) / 2, eIn(ramp(t, next.t0 - 0.2, next.t0)));
  const y = CAP.top; panel(ctx, CAP.cx - w / 2, y, w, CAP.h, 30);
  const aIn = prev ? eOut(ramp(t, s.t0, s.t0 + 0.3)) : 1, aOut = next ? 1 - eIn(ramp(t, next.t0 - 0.2, next.t0)) : 1, dy = (1 - aIn) * 14 - (1 - aOut) * 8;
  ctx.save(); ctx.globalAlpha = aIn * aOut; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  ctx.font = `${CAP.title}px HD`; const nw = s.n ? ctx.measureText(String(s.n)).width + 22 : 0, tx = CAP.cx - (nw + ctx.measureText(s.title).width) / 2;
  if (s.n) { ctx.fillStyle = ORANGE; ctx.fillText(String(s.n), tx, y + 70 + dy); }
  ctx.fillStyle = WHITE; ctx.fillText(s.title, tx + nw, y + 70 + dy);
  ctx.font = `${CAP.sub}px TS`; ctx.fillStyle = SOFT; ctx.textAlign = 'center'; ctx.fillText(s.sub, CAP.cx, y + 118 + dy);
  ctx.restore();
  const n = STEPS.length - 1, dw = 64, gap = 12, x0 = CAP.cx - (n * dw + (n - 1) * gap) / 2, yd = y + 146;   // one dash per step; the dash of the step in hand fills as it goes
  for (let i = 1; i <= n; i++) {
    const xi = x0 + (i - 1) * (dw + gap), fill = i < s.n ? 1 : i === s.n ? ramp(t, s.t0, tEnd - 0.2) : 0;
    ctx.fillStyle = 'rgba(255,255,255,0.24)'; rr(ctx, xi, yd, dw, 7, 3.5); ctx.fill();
    if (fill > 0) { ctx.fillStyle = ORANGE; rr(ctx, xi, yd, Math.max(7, dw * fill), 7, 3.5); ctx.fill(); }
  }
}

// ---------- what is written on the ground ----------
function layers(ctx, t, A) {
  const dx = A.surf[0][0] - F0.surf[0][0], dy = A.surf[0][1] - F0.surf[0][1], y1 = F0.b1[0][1], y2 = F0.b2[0][1];   // the colluvium rides on the slide, and its name with it
  label(ctx, 'colluvium', 92 + dx, y1 - 84 + dy, 30, { alpha: fade(t, LAYER_T.colluvium) });
  label(ctx, 'clay', 92, (y1 + y2) / 2 + 22, 30, { alpha: fade(t, LAYER_T.clay) });
  label(ctx, 'weathered', 92, y2 + 96, 30, { alpha: fade(t, LAYER_T.rock) }); label(ctx, 'rock', 92, y2 + 132, 30, { alpha: fade(t, LAYER_T.rock) });   // on two lines: the tag of the probe passes to the right of it
}
function intro(ctx, t, A) {
  const a = 1 - eIn(ramp(t, M.T.drill - 0.45, M.T.drill - 0.15)); if (a <= 0) return;
  const p = [A.pole[0] - 21, A.pole[1] + 139]; tag(ctx, 'leaning pole', p[0] - 62, p[1], { align: 'right', alpha: a, to: p });
  // the question: a slip surface that has not been found yet wanders up and down, with its depth as an open dimension
  const zq = 5.6 + 3.1 * Math.sin(t * 2.1 + 0.6), [xb, yq] = along(F0.fixed, zq), k = (A.slip[1] - A.slipL[1]) / (A.slip[0] - A.slipL[0]), yL = x => yq + k * (x - xb);
  const x = 716, y0 = A.collar[1] + 26, y1 = yL(x) - 8;
  ctx.save(); ctx.globalAlpha = a; dashed(ctx, -10, yL(-10), 1090, yL(1090), ORANGE, 5, [20, 13]); dashed(ctx, x, y0 + 14, x, y1 - 14, WHITE, 4, [14, 11]);
  for (const [yy, sg] of [[y0, 1], [y1, -1]]) { ctx.fillStyle = WHITE; ctx.strokeStyle = `rgba(${INK},0.5)`; ctx.lineWidth = 3; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(x, yy); ctx.lineTo(x - 12, yy + 22 * sg); ctx.lineTo(x + 12, yy + 22 * sg); ctx.closePath(); ctx.stroke(); ctx.fill(); }
  ctx.restore();
  label(ctx, 'slip surface?', 262, yL(262) - 16, 31, { rot: Math.atan(k), align: 'center', color: ORANGE, alpha: a, halo: `rgba(${INK},0.85)` });
  tag(ctx, '? m', x, (y0 + y1) / 2, { alpha: a, size: 34 });
}
function drilling(ctx, t, A) {
  const dug = A.st.dug; if (!(dug > 0.05) || t > M.T.casing + 0.25) return;
  const a = eOut(ramp(dug, 0.05, 0.6)) * (1 - eIn(ramp(t, M.T.casing, M.T.casing + 0.25))), tip = along(A.axis, dug);
  tag(ctx, (dug >= M.HOLE - 0.005 ? M.HOLE.toFixed(1) : dug.toFixed(1)) + ' m', tip[0] + 60, tip[1], { align: 'left', alpha: a, to: [tip[0] + 22, tip[1]], fixed: '00.0 m' });
}
function casing(ctx, t, A) {
  const a = fade(t, M.T.casing + 0.4, M.T.grout - 0.05); if (a <= 0) return;
  tag(ctx, 'casing sections', A.rack[0] - 92, A.rack[1] + 84, { alpha: a, to: [A.rack[0] - 8, A.rack[1] + 18] });
  // the casing seen from above: four grooves, one pair on the line of the expected movement
  const x = 660, y = 790, w = 238, h = 250, cx = x + 112, cy = y + 128, R = 52, wall = 10, from = along(A.axis, 2.0);
  ctx.save(); ctx.globalAlpha = a;
  leader(ctx, x + 4, y + 96, from[0] + 16, from[1], false); ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(from[0], from[1], 16, 0, 6.2832); ctx.stroke();
  panel(ctx, x, y, w, h, 22, 0.9);
  ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillText('seen from above', x + w / 2, y + 44);
  ctx.strokeStyle = CREAM; ctx.lineWidth = wall; ctx.beginPath(); ctx.arc(cx, cy, R - wall / 2, 0, 6.2832); ctx.stroke();
  for (let i = 0; i < 4; i++) { ctx.save(); ctx.translate(cx, cy); ctx.rotate(i * Math.PI / 2);
    ctx.fillStyle = CREAM; rr(ctx, R - wall - 1, -11, wall + 9, 22, 4); ctx.fill(); ctx.fillStyle = i % 2 === 0 ? ORANGE : `rgb(${INK})`; ctx.fillRect(R - wall - 2, -5, wall + 4, 10); ctx.restore(); }
  ctx.strokeStyle = ORANGE; ctx.lineWidth = 4; ctx.setLineDash([9, 7]); ctx.beginPath(); ctx.moveTo(cx - R + wall + 6, cy); ctx.lineTo(cx + R - wall - 6, cy); ctx.stroke(); ctx.setLineDash([]);
  gw.arrow(ctx, cx + R + 12, cy, cx + R + 54, cy, { w: 6, color: ORANGE, head: 19 });
  ctx.font = '27px TS'; ctx.fillStyle = WHITE; ctx.fillText('downslope', x + w / 2, y + h - 24);
  ctx.restore();
}
function grouting(ctx, t, A) {
  const a = fade(t, M.T.grout + 0.3, M.T_CLEAR + 0.25); if (a <= 0) return;
  tag(ctx, 'grout mixer', A.plant[0], A.plant[1] - 60, { alpha: a, to: [A.plant[0], A.plant[1] - 4] });
  const tp = along(A.axis, 2.2); tag(ctx, 'tremie pipe', tp[0] - 60, tp[1], { align: 'right', alpha: a, to: [tp[0] - 13, tp[1]] });   // the pipe runs down the upslope side of the casing
  if (A.st.grout > 0.002) { const p = along(A.axis, M.HOLE * (1 - A.st.grout)); tag(ctx, 'grout', p[0] + 64, p[1], { align: 'left', alpha: a * eOut(ramp(A.st.grout, 0.002, 0.06)), to: [p[0] + 19, p[1]] }); }
}
function probing(ctx, t, A) {
  if (!A.probe || t > M.T_UP[1] + 0.2) return;
  tag(ctx, 'probe', A.probe[0] - 60, A.probe[1], { align: 'right', alpha: fade(t, M.T_DOWN[0], M.T_UP[1] + 0.1, 0.2, 0.15), to: [A.probe[0] - 17, A.probe[1]] });
}

// ---------- the chart: displacement against depth, drawn beside the borehole on the same depth scale ----------
function chart(ctx, t, A) {
  const a = eOut(ramp(t, M.T_DOWN[0] - 0.6, M.T_DOWN[0] - 0.15)); if (a <= 0) return;
  const Y = z => along(F0.fixed, z)[1], X = mm => CH.x0 + mm * CH.pxmm, bottom = Y(M.HOLE) + 20, zs = [...Array(Math.round(M.HOLE / READ) + 1)].map((_, i) => i * READ);
  const final = eOut(ramp(t, M.T.profile + 0.25, M.T.profile + 0.75));
  ctx.save(); ctx.globalAlpha = a; ctx.translate((1 - a) * 26, 0);
  panel(ctx, CH.left, CH.top, CH.right - CH.left, bottom - CH.top, 22, 0.9);
  ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'center';
  ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.fillText('displacement, mm', (CH.x0 + CH.right) / 2 - 12, CH.top + 42);
  ctx.save(); ctx.translate(CH.left + 30, Y(3)); ctx.rotate(-Math.PI / 2); ctx.fillText('depth, m', 0, 0); ctx.restore();
  for (let k = 0; k <= M.VISITS.length; k++) {                     // one vertical line and one figure per survey: the readings above the slip surface
    const mm = M.MOVE_MM * k / M.VISITS.length, hot = final > 0 && k === M.VISITS.length;
    ctx.strokeStyle = `rgba(255,255,255,${k ? 0.13 : 0.3})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(X(mm), Y(0) - 8); ctx.lineTo(X(mm), Y(M.HOLE)); ctx.stroke();
    ctx.font = '26px TB'; ctx.fillStyle = hot ? ORANGE : WHITE; ctx.fillText(String(mm), X(mm), Y(0) - 17);
  }
  ctx.textAlign = 'right';
  for (let z = 0; z <= M.HOLE; z += 2) {
    ctx.strokeStyle = 'rgba(255,255,255,0.13)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(CH.x0 - 8, Y(z)); ctx.lineTo(X(M.MOVE_MM) + 8, Y(z)); ctx.stroke();
    if (z > 0) { ctx.font = '26px TB'; ctx.fillStyle = WHITE; ctx.fillText(String(z), CH.x0 - 16, Y(z) + 9); }
  }
  // surveys: the baseline, then one profile per visit; each point appears as the probe is pulled up past it
  const COLS = [WHITE, '#FFD9BA', '#FFB57E', ORANGE];
  const surveys = [{ t0: M.T_UP[0], t1: M.T_UP[1], k: 0 }, ...M.VISITS.map((v, i) => ({ t0: v + 0.35 * M.VISIT, t1: v + M.VISIT, k: i + 1 }))];
  for (const s of surveys) {
    if (t < s.t0) continue;
    const top = M.HOLE * (1 - ramp(t, s.t0, s.t1)), mmAt = z => M.MOVE_MM * s.k / M.VISITS.length * rides(z), pts = zs.filter(z => z >= top - 1e-6);
    ctx.strokeStyle = COLS[s.k]; ctx.lineWidth = s.k === M.VISITS.length ? 5 : 3.5; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath();
    for (let z = M.HOLE; z >= top - 1e-6; z -= 0.1) ctx.lineTo(X(mmAt(z)), Y(z)); ctx.stroke();
    ctx.fillStyle = COLS[s.k]; for (const z of pts) { ctx.beginPath(); ctx.arc(X(mmAt(z)), Y(z), s.k ? 3.6 : 3.2, 0, 6.2832); ctx.fill(); }
    const la = eOut(ramp(t, s.t1 - 0.05, s.t1 + 0.3));
    if (la > 0) { ctx.save(); ctx.globalAlpha *= la; ctx.translate(X(mmAt(0)) + 25, Y(2.15)); ctx.rotate(-Math.PI / 2); ctx.font = '28px TS'; ctx.textAlign = 'center'; ctx.fillStyle = COLS[s.k]; ctx.fillText(`week ${EVERY * s.k}`, 0, 0); ctx.restore(); }
  }
  if (final > 0) {                                                 // the kink
    ctx.globalAlpha = a * final; dashed(ctx, CH.left + 10, Y(M.SLIP), CH.right - 10, Y(M.SLIP), ORANGE, 4, [13, 9], false);
    ctx.font = '26px TS'; ctx.textAlign = 'right'; ctx.fillStyle = ORANGE; ctx.fillText('slip surface', CH.right - 16, Y(M.SLIP) + 34);
    ctx.fillStyle = `rgb(${INK})`; ctx.fillRect(CH.x0 - 52, Y(M.SLIP) - 15, 40, 30); ctx.font = '26px TB'; ctx.fillStyle = ORANGE; ctx.fillText(String(M.SLIP), CH.x0 - 16, Y(M.SLIP) + 9);
  }
  ctx.restore();
}
function reveal(ctx, t, A) {
  const mv = fade(t, M.T_MOVE[0] + 0.5), [x0, y0] = A.slipL, [x1, y1] = A.slip, k = (y1 - y0) / (x1 - x0), rot = Math.atan(k), yAt = x => y1 + k * (x - x1);
  if (mv > 0) {                                                    // the slide is moving: an arrow along the dip, and a word about the scale
    const bx = 196, by = yAt(bx) - 118 + (A.surf[0][1] - F0.surf[0][1]);
    gw.arrow(ctx, bx, by, bx + 128 * Math.cos(rot), by + 128 * Math.sin(rot), { w: 9, color: WHITE, outline: `rgba(${INK},0.6)`, outlineW: 5, head: 26, alpha: mv });
    tag(ctx, `movement drawn ×${M.EXAG}`, x1 - 40, y1 + 150, { align: 'right', alpha: mv });
  }
  const a = eOut(ramp(t, M.T.profile + 0.25, M.T.profile + 0.85)); if (a <= 0) return;
  ctx.save(); ctx.beginPath(); ctx.rect(x1 - (x1 + 20) * a, 0, (x1 + 20) * a + (CH.left - 12 - x1) * a, 1920); ctx.clip();   // the line grows out of the kink
  dashed(ctx, -10, yAt(-10), CH.left - 12, yAt(CH.left - 12), ORANGE, 5, [20, 13]); ctx.restore();
  label(ctx, 'slip surface', 262, yAt(262) - 16, 31, { rot, align: 'center', color: ORANGE, alpha: eOut(ramp(t, M.T.profile + 0.6, M.T.profile + 1.0)), halo: `rgba(${INK},0.85)` });
  ctx.save(); ctx.globalAlpha = a; dashed(ctx, A.axis[2 * M.SLIP][0] + 30, y1, CH.left, y1, WHITE, 3, [4, 8], false); ctx.restore();   // same depth on the chart
}
function clock(ctx, t) {
  const a = eOut(ramp(t, M.T_DOWN[0] - 0.7, M.T_DOWN[0] - 0.3)); if (a <= 0) return;   // week 0 is the baseline; the count steps on with every visit
  inkPill(ctx, `WEEK ${EVERY * M.VISITS.filter(v => t >= v - 0.12).length}`, 940, 190, true, a, true);
}

function draw(ctx, f, t, A) {
  layers(ctx, t, A); intro(ctx, t, A); drilling(ctx, t, A); casing(ctx, t, A); grouting(ctx, t, A); reveal(ctx, t, A); probing(ctx, t, A); chart(ctx, t, A);
  caption(ctx, t); inkPill(ctx, CHIP, 80, 190, false, 1, false); clock(ctx, t);
}
module.exports = { init, draw };
