'use strict';
// The 2D layer of clip 02 (standard penetration test): captions that follow the voice, the borehole log of the hook, the
// hammer and the sampler drawn large beside the scene, the blow counters, and the scale that gives N its meaning.
// Every number shown comes from the scene (build/meta.json and the per-frame state); none is typed in here.
const D = require('../../lib/draw.js');
const { gw, INK, ORANGE, WHITE, SOFT, fade, rr, panel, leader, tag, label, dashed, inkPill, rich, captions } = D;
const { clamp, lerp, ramp, eOut, eIn } = gw;
const CHIP = 'STANDARD PENETRATION TEST', STEEL = '#D5DADE', SAND = '#DCC891', SAND_D = '#8A7446', HOLE = '#2B231B';
const HAM = { x: 600, y: 290, w: 340, h: 452, k: 300 };            // the hammer, drawn large: k = px per metre
const SAM = { x: 560, y: 792, w: 380, h: 500, k: 620 };            // the sampler, drawn large
const LOGC = { x: 590, y: 300, w: 350 };                           // the borehole log of the hook
const SCA = { x: 80, y: 290, w: 860, h: 320 };                     // the scale: sand by N
let M, T, cue, end, mark, LINES, NVAL, CLASS, DOTS;
const mm = m => Math.round(m * 1000);

function init(meta) {
  M = meta; T = M.timing; cue = k => T.cues[k]; end = k => T.ends[k]; mark = n => T.marks[n];
  const B = M.BLOWS; NVAL = B[1] + B[2]; CLASS = M.CLASSES.find(c => NVAL >= c[1] && NVAL < c[2]);
  LINES = [
    { t0: 0, text: `What does *N = ${NVAL}* mean|on a borehole log?` },
    { t0: cue('L1'), text: 'It comes from the|*standard penetration test*' },
    { t0: cue('L2'), text: `A *${M.HAMMER_KG} kg* hammer|falls *${mm(M.DROP)} mm*` },
    { t0: cue('L3'), text: 'Each blow drives a hollow sampler|into the soil below the borehole', size: 40 },
    { t0: cue('L4'), text: `We count the blows for|three steps of *${mm(M.STEP)} mm*` },
    ...[0, 1, 2].map(s => ({ t0: mark('step' + (s + 1))[0], step: s, text: '' })),
    { t0: cue('L8'), text: 'The first step only seats|the sampler: *not counted*' },
    { t0: cue('L9'), text: `*N = ${B[1]} + ${B[2]} = ${NVAL}*`, size: 76 },
    { t0: cue('L10'), text: `In sand, N from ${CLASS[1]} to ${CLASS[2]}|means *${CLASS[0]}*` },
    { t0: cue('L11'), text: 'More blows:|*denser, stronger ground*' },
  ];
  const rnd = gw.mulberry32(41); DOTS = [...Array(520)].map(() => [rnd(), rnd(), 1.2 + 2.2 * rnd(), rnd() < 0.6]);   // the stipple of the sand in the large view
}

// ---------- the hook: a borehole log with one number to explain ----------
function logCard(ctx, t, A) {
  const a = 1 - eIn(ramp(t, cue('L1') - 0.45, cue('L1') - 0.1)); if (a <= 0) return;
  const { x, y, w } = LOGC, rows = [...M.LOG, [M.DEPTH, NVAL]], rh = 88, h = 84 + rows.length * rh + 14, yr = k => y + 84 + k * rh, k0 = rows.length - 1, pulse = 0.5 + 0.5 * Math.sin(t * 5.2);
  ctx.save(); ctx.globalAlpha = a;
  const b = A.bottom; dashed(ctx, x + 6, yr(k0) + rh / 2, b[0] + 30, b[1], WHITE, 3, [5, 8]);                 // this row is that depth in the borehole
  ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(b[0], b[1], 26 + 4 * pulse, 0, 6.2832); ctx.stroke();
  panel(ctx, x, y, w, h, 22, 0.92);
  ctx.textBaseline = 'alphabetic'; ctx.font = '26px TB'; ctx.letterSpacing = '3px'; ctx.fillStyle = SOFT; ctx.textAlign = 'left'; ctx.fillText('BOREHOLE LOG', x + 28, y + 44); ctx.letterSpacing = '0px';
  ctx.font = '27px TS'; ctx.fillText('depth', x + 28, y + 76); ctx.textAlign = 'center'; ctx.fillText('N', x + w - 110, y + 76);
  rows.forEach(([d, n], k) => {
    const hot = k === k0, yy = yr(k);
    ctx.strokeStyle = 'rgba(255,255,255,0.14)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x + 20, yy); ctx.lineTo(x + w - 20, yy); ctx.stroke();
    if (hot) { ctx.fillStyle = 'rgba(255,139,61,0.16)'; rr(ctx, x + 12, yy + 8, w - 24, rh - 14, 14); ctx.fill(); ctx.strokeStyle = ORANGE; ctx.lineWidth = 3; rr(ctx, x + 12, yy + 8, w - 24, rh - 14, 14); ctx.stroke(); }
    ctx.textAlign = 'left'; ctx.font = '34px TS'; ctx.fillStyle = hot ? WHITE : SOFT; ctx.fillText(`${d.toFixed(1)} m`, x + 30, yy + 58);
    ctx.textAlign = 'center'; ctx.font = hot ? '52px HD' : '38px TB'; ctx.fillStyle = hot ? ORANGE : WHITE; ctx.fillText(String(n), x + w - 110, yy + (hot ? 64 : 58));
    if (hot) { ctx.fillStyle = ORANGE; ctx.beginPath(); ctx.arc(x + w - 44, yy + rh / 2 + 2, 21 + 2.5 * pulse, 0, 6.2832); ctx.fill(); ctx.fillStyle = `rgb(${INK})`; ctx.font = '32px HD'; ctx.fillText('?', x + w - 44, yy + rh / 2 + 14); }
  });
  ctx.restore();
  tag(ctx, `${M.DEPTH} m deep`, b[0] - 46, b[1], { align: 'right', alpha: a });
}

// ---------- the hammer, drawn large ----------
function hammerView(ctx, t, A) {
  const a = fade(t, cue('L2') - 0.25, cue('L9') - 0.05); if (a <= 0) return;
  const { x, y, w, h, k } = HAM, cx = x + 128, ya = y + h - 92, lift = A.st.lift, hw = 150, hh = 86, yb = ya - lift * k;
  ctx.save(); ctx.globalAlpha = a;
  const p = A.hammer; leader(ctx, x + 4, y + h - 150, p[0] + 40, p[1], false); ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(p[0], p[1], 40, 0, 6.2832); ctx.stroke();
  panel(ctx, x, y, w, h, 22, 0.92);
  ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('the hammer', x + 24, y + 42);
  ctx.strokeStyle = '#8D949B'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx, y + 64); ctx.lineTo(cx, ya); ctx.stroke();           // the guide
  ctx.strokeStyle = '#9AA3AB'; ctx.lineWidth = 15; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(cx, ya + 30); ctx.lineTo(cx, y + h - 6); ctx.stroke();    // the rods go on down
  ctx.fillStyle = '#58616B'; rr(ctx, cx - 62, ya, 124, 32, 6); ctx.fill(); ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.textAlign = 'left'; ctx.fillText('anvil', cx + 72, ya + 25);
  ctx.fillStyle = '#F26A1B'; rr(ctx, cx - hw / 2, yb - hh, hw, hh, 10); ctx.fill(); ctx.fillStyle = 'rgba(0,0,0,0.22)'; ctx.fillRect(cx - hw / 2, yb - hh + 10, hw, 9); ctx.fillRect(cx - hw / 2, yb - 19, hw, 9);
  ctx.font = '31px TB'; ctx.fillStyle = WHITE; ctx.textAlign = 'center'; ctx.fillText(`${M.HAMMER_KG} kg`, cx, yb - hh / 2 + 11);
  const da = eOut(ramp(t, M.T_RAISE[0] + 0.5, M.T_RAISE[1] + 0.2));                                           // the drop: shown once the hammer has been lifted to it
  if (da > 0) { const xd = cx + hw / 2 + 34, y0 = ya - M.DROP * k; ctx.globalAlpha = a * da; ctx.strokeStyle = WHITE; ctx.fillStyle = WHITE; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(xd, y0 + 12); ctx.lineTo(xd, ya - 12); ctx.stroke(); for (const [yy, s] of [[y0, 1], [ya, -1]]) { ctx.beginPath(); ctx.moveTo(xd, yy); ctx.lineTo(xd - 9, yy + 17 * s); ctx.lineTo(xd + 9, yy + 17 * s); ctx.closePath(); ctx.fill(); }
    ctx.setLineDash([6, 7]); ctx.beginPath(); ctx.moveTo(cx + hw / 2 + 6, y0); ctx.lineTo(xd + 14, y0); ctx.stroke(); ctx.setLineDash([]);
    ctx.save(); ctx.translate(xd + 40, (y0 + ya) / 2); ctx.rotate(-Math.PI / 2); ctx.font = '31px TB'; ctx.textAlign = 'center'; ctx.fillStyle = ORANGE; ctx.fillText(`${mm(M.DROP)} mm`, 0, 0); ctx.restore(); ctx.globalAlpha = a; }
  const hit = M.hits.find(q => t >= q.t && t < q.t + 0.16);                                                  // a flash at each blow
  if (hit) { const u = (t - hit.t) / 0.16; ctx.strokeStyle = `rgba(255,255,255,${1 - u})`; ctx.lineWidth = 5; ctx.lineCap = 'round';
    for (const sgn of [-1, 1]) for (const ang of [0.15, 0.55, 0.95]) { const r0 = 74 + 26 * u, r1 = r0 + 22; ctx.beginPath(); ctx.moveTo(cx + sgn * r0 * Math.cos(ang), ya - r0 * Math.sin(ang) + 6); ctx.lineTo(cx + sgn * r1 * Math.cos(ang), ya - r1 * Math.sin(ang) + 6); ctx.stroke(); } }
  ctx.restore();
}

// ---------- the sampler, drawn large, with its three steps and their counters ----------
function samplerView(ctx, t, A) {
  const a = fade(t, cue('L3') - 0.25); if (a <= 0) return;
  const { x, y, w, h, k } = SAM, xc = x + 214, yh = y + 128, pen = A.st.pen, tip = yh + pen * k, band = M.STEP * k, counts = A.st.counts;
  const steps = eOut(ramp(t, cue('L4') + 0.2, cue('L4') + 0.8)), seat = eOut(ramp(t, cue('L8') + 0.2, cue('L8') + 0.7)), sum = eOut(ramp(t, cue('L9') + 0.1, cue('L9') + 0.6));
  const active = [0, 1, 2].map(s => t >= mark('step' + (s + 1))[0] && t < (s < 2 ? mark('step' + (s + 2))[0] : cue('L8')));
  ctx.save(); ctx.globalAlpha = a;
  const p = A.tip; leader(ctx, x + 4, y + 150, p[0] + 34, p[1] - 28, false); ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(p[0], p[1] - 30, 42, 0, 6.2832); ctx.stroke();
  panel(ctx, x, y, w, h, 22, 0.92);
  ctx.save(); rr(ctx, x + 14, y + 58, w - 28, h - 72, 14); ctx.clip();
  ctx.fillStyle = SAND; ctx.fillRect(x, y, w, h); for (const [u, v, r, dark] of DOTS) { ctx.fillStyle = dark ? 'rgba(138,116,70,0.6)' : 'rgba(247,236,200,0.8)'; ctx.beginPath(); ctx.arc(x + 14 + u * (w - 28), y + 58 + v * (h - 72), r, 0, 6.2832); ctx.fill(); }
  ctx.fillStyle = HOLE; ctx.fillRect(xc - 74, y, 148, yh - y);                                               // the borehole ends here
  if (steps > 0) for (let s = 0; s < 3; s++) {                                                               // the three steps
    const y0 = yh + s * band, hot = active[s] || (sum > 0 && s > 0);
    ctx.globalAlpha = a * steps; ctx.fillStyle = s === 0 && seat > 0 ? `rgba(${INK},${0.42 * seat})` : hot ? 'rgba(255,139,61,0.2)' : 'rgba(255,255,255,0.0)'; ctx.fillRect(x, y0, w, band);
    dashed(ctx, x + 14, y0 + band, x + w - 14, y0 + band, `rgba(${INK},0.75)`, 3, [10, 7], false); if (s === 0) dashed(ctx, x + 14, y0, x + w - 14, y0, `rgba(${INK},0.75)`, 3, [10, 7], false);
  }
  ctx.globalAlpha = a;
  const sw = 66, wall = 12;                                                                                  // the sampler: a tube with a cutting shoe; the soil it cuts stays inside it
  for (const sgn of [-1, 1]) { const xo = xc + sgn * sw / 2, xi = xo - sgn * wall; ctx.fillStyle = STEEL; ctx.beginPath(); ctx.moveTo(xo, y); ctx.lineTo(xo, tip - 26); ctx.lineTo(xi + sgn * 1, tip); ctx.lineTo(xi, tip - 30); ctx.lineTo(xi, y); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#59616A'; ctx.lineWidth = 2.5; ctx.stroke(); }
  M.hits.forEach(q => { if (t < q.t) return; const d = M.hits.filter(r => r.t <= q.t).reduce((s2, r) => s2 + r.adv, 0), yy = yh + d * k;      // one tick for every blow
    ctx.strokeStyle = active[q.step] ? ORANGE : `rgba(${INK},0.8)`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(xc + sw / 2 + 5, yy); ctx.lineTo(xc + sw / 2 + 24, yy); ctx.stroke(); });
  ctx.restore();
  ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText('the sampler', x + 24, y + 42);
  if (steps > 0) { ctx.globalAlpha = a * steps; ctx.textAlign = 'center'; ctx.fillText('blows', x + w - 62, y + 42);
    for (let s = 0; s < 3; s++) {
      const yc = yh + (s + 0.5) * band, dim = s === 0 && seat > 0, hot = active[s] || (sum > 0 && s > 0);
      ctx.fillStyle = dim ? 'rgba(255,255,255,0.45)' : hot ? ORANGE : `rgb(${INK})`; ctx.beginPath(); ctx.arc(x + 44, yc, 19, 0, 6.2832); ctx.fill();
      ctx.font = '25px TB'; ctx.fillStyle = hot && !dim ? `rgb(${INK})` : WHITE; ctx.textAlign = 'center'; ctx.fillText(String(s + 1), x + 44, yc + 9);
      ctx.font = '27px TS'; ctx.fillStyle = `rgba(${INK},0.92)`; ctx.textAlign = 'left'; ctx.fillText(dim ? 'seating' : `${mm(M.STEP)} mm`, x + 70, yc + 9);
      const bx = x + w - 62; ctx.fillStyle = `rgba(${INK},0.88)`; rr(ctx, bx - 38, yc - 34, 76, 68, 14); ctx.fill();                              // the counter of this step
      ctx.font = '50px HD'; ctx.textAlign = 'center'; ctx.fillStyle = dim ? 'rgba(255,255,255,0.4)' : hot ? ORANGE : WHITE; ctx.fillText(String(counts[s]), bx, yc + 18);
      if (dim) { ctx.strokeStyle = 'rgba(255,255,255,0.75)'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(bx - 28, yc + 22); ctx.lineTo(bx - 28 + 56 * seat, yc + 22 - 44 * seat); ctx.stroke(); }
    }
    if (sum > 0) { ctx.globalAlpha = a * sum; const xb = x + w - 16, y0 = yh + band + 10, y1 = yh + 3 * band - 10; ctx.strokeStyle = ORANGE; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(xb - 8, y0); ctx.lineTo(xb, y0); ctx.lineTo(xb, y1); ctx.lineTo(xb - 8, y1); ctx.stroke(); }
  }
  ctx.restore();
}

// ---------- what the number means: sand by N ----------
function scale(ctx, t, A) {
  const a = fade(t, cue('L10') - 0.2); if (a <= 0) return;
  const { x, y, w, h } = SCA, n = M.CLASSES.length, x0 = x + 30, cw = (w - 60) / n, yb = y + 118, bh = 68, more = eOut(ramp(t, cue('L11') + 0.1, cue('L11') + 0.7));
  const X = v => { const k = Math.max(0, M.CLASSES.findIndex(c => v >= c[1] && v < c[2])), c = M.CLASSES[k]; return x0 + (k + (v - c[1]) / (c[2] - c[1])) * cw; };
  ctx.save(); ctx.globalAlpha = a; ctx.translate(0, (1 - a) * -18);
  panel(ctx, x, y, w, h, 22, 0.92); ctx.textBaseline = 'alphabetic';
  ctx.font = '27px TS'; ctx.fillStyle = SOFT; ctx.textAlign = 'left'; ctx.fillText('sand, judged by N', x + 30, y + 42);
  M.CLASSES.forEach((c, k) => {
    const hot = c === CLASS, xx = x0 + k * cw; ctx.fillStyle = hot ? ORANGE : `rgba(255,255,255,${0.1 + 0.05 * k})`; rr(ctx, xx + 3, yb, cw - 6, bh, 10); ctx.fill();
    const words = c[0].split(' '); ctx.font = '25px TB'; ctx.textAlign = 'center'; ctx.fillStyle = hot ? `rgb(${INK})` : WHITE; words.forEach((wd, i) => ctx.fillText(wd, xx + cw / 2, yb + bh / 2 + 9 + (i - (words.length - 1) / 2) * 27));
    ctx.font = '26px TB'; ctx.fillStyle = WHITE; ctx.fillText(String(c[1]), xx + (k ? 0 : 8), yb + bh + 36);
  });
  const mark1 = (v, str, big, al) => { const xm = X(v); ctx.globalAlpha = a * al; ctx.fillStyle = big ? ORANGE : WHITE; ctx.beginPath(); ctx.moveTo(xm, yb - 3); ctx.lineTo(xm - 11, yb - 21); ctx.lineTo(xm + 11, yb - 21); ctx.closePath(); ctx.fill();
    ctx.font = big ? '30px HD' : '25px TS'; const tw = ctx.measureText(str).width + 28, ph = big ? 44 : 38; rr(ctx, xm - tw / 2, yb - 21 - ph, tw, ph, ph / 2); ctx.fill(); ctx.fillStyle = `rgb(${INK})`; ctx.textAlign = 'center'; ctx.fillText(str, xm, yb - 21 - ph / 2 + (big ? 11 : 9)); };
  if (more > 0) { ctx.globalAlpha = a * more; const ya = yb + bh + 74, xa0 = x0 + 8, xa1 = x0 + (n * cw - 8) * more;                    // more blows: denser, stronger
    gw.arrow(ctx, xa0, ya, xa1, ya, { w: 7, color: ORANGE, head: 24 }); ctx.font = '27px TS'; ctx.fillStyle = WHITE; ctx.textAlign = 'left'; ctx.fillText('more blows', xa0, ya + 40); ctx.textAlign = 'right'; ctx.globalAlpha = a * eOut(ramp(more, 0.6, 1)); ctx.fillText('denser, stronger', x0 + n * cw - 8, ya + 40); }
  mark1(NVAL, `N = ${NVAL}`, true, 1);
  ctx.restore();
}

function draw(ctx, f, t, A) {
  const c0 = A.clay[0]; label(ctx, 'clay', 52, c0[1] - 34, 31); label(ctx, 'sand', 52, c0[1] + 78, 31);
  logCard(ctx, t, A); hammerView(ctx, t, A); samplerView(ctx, t, A); scale(ctx, t, A);
  for (const L of LINES) if (L.step != null) { const n = A.st.counts[L.step]; L.text = `Step ${L.step + 1}: *${n} blow${n === 1 ? '' : 's'}*`; }
  captions(ctx, t, LINES); inkPill(ctx, CHIP, 80, 190);
}
module.exports = { init, draw };
