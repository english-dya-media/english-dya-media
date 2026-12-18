'use strict';
// Concept figure: from rain to failure. Facts used (textbook soil mechanics, no numbers on the figure):
//   effective stress  sigma' = sigma - u  (Terzaghi);  shear strength  tau_f = c' + sigma' tan(phi')  (Mohr-Coulomb)
//   factor of safety = shear strength / shear stress on the slip surface; rain raises u (or removes suction), the load barely changes
//   water needs time to move through the soil, so the lowest factor of safety can come after the rain has peaked
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, label, heading, keep, scene, ground, surface, axes, arrow, mulberry32, figure } = f;
const gy = x => (x <= 230 ? 720 : x <= 810 ? 720 - 0.5 * (x - 230) : 430 - 0.05 * (x - 810));
const wt0 = x => 720 - 0.16 * Math.max(0, x - 230), wt1 = x => 720 - 0.34 * Math.max(0, x - 230);   // water table before / after the rain
const A = [740, gy(740)], B = [290, gy(290)], Q = [430, gy(430) + 215];                              // slip surface: head, toe, control point
const slip = t => [(1 - t) * (1 - t) * A[0] + 2 * t * (1 - t) * Q[0] + t * t * B[0], (1 - t) * (1 - t) * A[1] + 2 * t * (1 - t) * Q[1] + t * t * B[1]];
function disc(ctx, x, y, n) {
  ctx.save(); ctx.shadowColor = 'rgba(20,30,45,0.25)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3; ctx.fillStyle = C.eff; ctx.beginPath(); ctx.arc(x, y, 18, 0, 6.2832); ctx.fill(); ctx.restore();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y, 18, 0, 6.2832); ctx.stroke();
  text(ctx, String(n), x, y + 8, 23, { font: 'TB', color: '#fff', align: 'center' });
}

figure({
  dir: __dirname, chip: 'WATER AND SLOPES',
  title: ['From rain to failure:', 'what water does <o>inside a slope</o>'],
  draw(ctx) {
    // ---------- the slope in the rain ----------
    scene(ctx, MX, 306, FW - 2 * MX, 484, () => {
      const rnd = mulberry32(9);
      ctx.lineCap = 'round'; ctx.strokeStyle = 'rgba(43,123,224,0.55)'; ctx.lineWidth = 3;                     // rain
      for (let i = 0; i < 150; i++) { const x = 180 + rnd() * 780, y = 372 + rnd() * 300; if (y > gy(x) - 26) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 5, y + 16); ctx.stroke(); }
      for (const [cx, cy, r] of [[330, 352, 34], [376, 336, 44], [432, 344, 40], [486, 332, 46], [544, 346, 38], [596, 352, 30], [640, 340, 36], [700, 350, 32], [460, 362, 40], [560, 364, 34]]) { ctx.fillStyle = '#B9C4CE'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.fill(); }
      ground(ctx, gy, MX, FW - MX, 790, { seed: 9 });
      ctx.beginPath(); ctx.moveTo(B[0], B[1]); for (let x = B[0]; x <= A[0]; x += 6) ctx.lineTo(x, gy(x)); ctx.lineTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.closePath(); ctx.fillStyle = 'rgba(150,104,48,0.30)'; ctx.fill();
      ctx.save(); ctx.beginPath(); ctx.moveTo(MX, gy(MX)); for (let x = MX; x <= FW - MX; x += 6) ctx.lineTo(x, gy(x)); ctx.lineTo(FW - MX, 790); ctx.lineTo(MX, 790); ctx.closePath(); ctx.clip();   // water, inside the ground only
      const band = (fn, col) => { ctx.beginPath(); ctx.moveTo(MX, fn(MX)); for (let x = MX; x <= FW - MX; x += 6) ctx.lineTo(x, fn(x)); ctx.lineTo(FW - MX, 790); ctx.lineTo(MX, 790); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); };
      band(wt1, 'rgba(43,123,224,0.09)');
      const r2 = mulberry32(19); ctx.strokeStyle = 'rgba(21,83,182,0.5)'; ctx.lineWidth = 2.5; ctx.lineCap = 'round';                                              // water in the pores
      for (let i = 0; i < 620; i++) { const x = MX + r2() * (FW - 2 * MX), y = 400 + r2() * 390; if (y < wt1(x) + 10) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 11, y); ctx.stroke(); }
      const line = (fn, dash) => { ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 4; ctx.setLineDash(dash); ctx.beginPath(); ctx.moveTo(232, fn(232)); for (let x = 232; x <= FW - MX; x += 6) ctx.lineTo(x, fn(x)); ctx.stroke(); ctx.setLineDash([]); };
      line(wt0, [12, 9]); line(wt1, []);
      ctx.restore();
      ctx.strokeStyle = 'rgba(84,64,31,0.95)'; ctx.lineWidth = 5; ctx.setLineDash([13, 9]); ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.quadraticCurveTo(Q[0], Q[1], B[0], B[1]); ctx.stroke(); ctx.setLineDash([]);
      surface(ctx, gy, MX, FW - MX, { seed: 9 });
      for (const x of [430, 530, 630]) arrow(ctx, x, gy(x) + 12, x, gy(x) + 50, { w: 6, head: 17, color: C.water, outline: 'rgba(255,253,248,0.9)', outlineW: 4 });      // infiltration
      arrow(ctx, 900, wt0(900) - 8, 900, wt1(900) + 10, { w: 7, head: 20, color: C.waterDeep, outline: 'rgba(255,253,248,0.9)', outlineW: 4 });                         // the water table rises
    });
    disc(ctx, 584, gy(584) + 40, 1); disc(ctx, 944, (wt0(900) + wt1(900)) / 2, 2);
    const p3 = slip(0.40), p4 = slip(0.68); disc(ctx, p3[0], p3[1], 3); disc(ctx, p4[0], p4[1], 4);
    ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; const pl = slip(0.84); ctx.beginPath(); ctx.moveTo(pl[0] - 16, 758); ctx.lineTo(pl[0], pl[1]); ctx.stroke(); ctx.beginPath(); ctx.arc(pl[0], pl[1], 5, 0, 6.2832); ctx.fill();
    text(ctx, 'potential slip surface', pl[0] - 22, 772, 21, { font: 'TB', align: 'right', halo: 'rgba(214,196,160,0.9)', haloW: 6 });
    ctx.strokeStyle = C.waterDeep; ctx.lineWidth = 4; ctx.setLineDash([12, 9]); ctx.beginPath(); ctx.moveTo(660, 716); ctx.lineTo(712, 716); ctx.stroke(); ctx.setLineDash([]); ctx.beginPath(); ctx.moveTo(660, 750); ctx.lineTo(712, 750); ctx.stroke();
    text(ctx, '<b>water table before</b>', 724, 723, 21, { font: 'TB', halo: 'rgba(222,203,160,0.92)', haloW: 7 }); text(ctx, '<b>after the rain</b>', 724, 757, 21, { font: 'TB', halo: 'rgba(222,203,160,0.92)', haloW: 7 });
    // ---------- the chain ----------
    const steps = [['Rain soaks in', ['the pores fill', 'with water']], ['Pore pressure up', ['<m>u</m> rises on the', 'slip surface']], ['Grains press less', ['effective stress', '<m>σ′</m><p> = </p><m>σ</m><p> − </p><m>u</m> falls']], ['Strength drops', ['<m>τ</m><s>f</s><p> = </p><m>c′</m><p> + </p><m>σ′</m> tan <m>φ′</m>', 'falls with it']]];
    steps.forEach(([head, sub], i) => {
      const x = MX + i * 240, y = 812;
      card(ctx, x, y, 220, 160); disc(ctx, x + 36, y + 38, i + 1);
      text(ctx, head, x + 20, y + 86, 23, { font: 'TB', maxWidth: 184 });
      lines(ctx, sub, x + 20, y + 115, 20, { color: C.soft, lh: 26, maxWidth: 184 });
      if (i < 3) { ctx.fillStyle = C.eff; ctx.beginPath(); ctx.moveTo(x + 224, y + 68); ctx.lineTo(x + 237, y + 80); ctx.lineTo(x + 224, y + 92); ctx.closePath(); ctx.fill(); }
    });
    // ---------- factor of safety in a storm ----------
    card(ctx, MX, 992, 460, 256); card(ctx, MX + 480, 992, 460, 256);
    heading(ctx, 'FACTOR OF SAFETY IN A STORM', MX + 26, 1030, { size: 18 });
    const P = axes(ctx, 112, 1058, 376, 138, { xl: 'time', yl: 'FS' });
    const smooth = p => { p = Math.max(0, Math.min(1, p)); return p * p * (3 - 2 * p); }, fs = u => 0.70 - 0.56 * smooth((u - 0.15) / 0.58);
    ctx.fillStyle = 'rgba(43,123,224,0.75)';                                  // rain bars hang from the top of the chart
    for (let k = 0; k < 12; k++) { const u = 0.15 + k * 0.031, hgt = 26 * Math.exp(-Math.pow((u - 0.31) / 0.11, 2)); const [x, y] = P(u, 1); ctx.fillRect(x, y, 8, hgt + 2); }
    text(ctx, '<b>rain</b>', P(0.15 + 12 * 0.031, 1)[0] + 16, 1078, 20, { font: 'TB' });
    ctx.strokeStyle = 'rgba(19,32,44,0.45)'; ctx.lineWidth = 2.5; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(...P(0, 0.3)); ctx.lineTo(...P(1, 0.3)); ctx.stroke(); ctx.setLineDash([]);
    text(ctx, 'FS = 1', P(1, 0.3)[0], P(1, 0.3)[1] - 9, 20, { font: 'TB', color: C.soft, align: 'right' });
    let uf = 0.15; while (fs(uf) > 0.3) uf += 0.002;                           // where the curve reaches FS = 1
    ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); for (let u = 0; u <= uf; u += 0.01) { const [x, y] = P(u, fs(u)); u ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.lineTo(...P(uf, 0.3)); ctx.stroke();
    const pf = P(uf, 0.3); ctx.fillStyle = C.eff; ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(pf[0], pf[1], 9, 0, 6.2832); ctx.fill(); ctx.stroke();
    text(ctx, '<o>failure</o>', pf[0] + 18, pf[1] - 12, 21, { font: 'TB' }); text(ctx, 'after the rain has peaked', pf[0] - 60, pf[1] + 28, 19, { color: C.soft });
    heading(ctx, 'WHAT THE RAIN CHANGES', MX + 506, 1030, { size: 18 });
    lines(ctx, ['The load barely changes.', 'The <o>strength</o> does.'], MX + 506, 1076, 24, { lh: 34, maxWidth: 404 });
    text(ctx, 'FS<p> = </p><o>strength</o><p> / </p>load', MX + 506, 1166, 34, { font: 'TB', maxWidth: 404 });
    lines(ctx, ['When FS reaches 1,', 'the slope starts to slide.'], MX + 506, 1204, 21, { color: C.soft, lh: 28, maxWidth: 404 });
  },
});
