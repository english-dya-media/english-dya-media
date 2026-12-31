/* =====================================================================
   نقش‌ها: فرش، گل، کف و دیوار. از بازیِ مامان آمده
   ===================================================================== */
const dot = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); };
function flower(g, x, y, r, n, c1, c2, c3, a = 0) {
  g.save(); g.translate(x, y); g.rotate(a); for (let i = 0; i < n; i++) { g.rotate(TAU / n); g.fillStyle = c1; g.beginPath(); g.ellipse(0, -r * .62, r * .3, r * .42, 0, 0, TAU); g.fill(); }
  dot(g, 0, 0, r * .42, c2); dot(g, 0, 0, r * .2, c3); g.restore();
}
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
const speck = (g, w, h, n, cs, s0, s1, al, q) => { g.globalAlpha = al; for (let i = 0; i < n; i++) { g.fillStyle = cs[i % cs.length]; g.fillRect(q() * w, q() * h, s0 + q() * s1, s0 + q() * s1 * .8); } g.globalAlpha = 1; };
const FA = (px, f = 'Lalezar') => f === 'Lalezar' ? `${px}px Lalezar, Vazirmatn, Tahoma, sans-serif` : `900 ${px}px Vazirmatn, Arial, sans-serif`;

const GR = {
  tile: [(g, w, a, c) => { const s = w / 2; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { g.fillStyle = (i + j) % 2 ? a : c; g.fillRect(i * s, j * s, s, s); g.fillStyle = '#ffffff2e'; g.fillRect(i * s + 6, j * s + 6, s - 12, 14); g.strokeStyle = 'rgba(50,40,60,.22)'; g.lineWidth = 5; g.strokeRect(i * s, j * s, s, s); } }, [24, 11], .45],
  wood: [(g, w, a, c, q) => { const n = 8, s = w / n; for (let i = 0; i < n; i++) { let y = -q() * 200; while (y < w) { const h = 150 + q() * 130; g.fillStyle = mixc(a, c, q()); g.fillRect(i * s, y, s, h); g.strokeStyle = 'rgba(70,35,20,.34)'; g.lineWidth = 2.5; g.strokeRect(i * s, y, s, h); g.strokeStyle = 'rgba(80,40,20,.13)'; for (let k = 0; k < 4; k++) { const x = i * s + 8 + q() * (s - 16); g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 6, y + h * .3, x - 6, y + h * .6, x + 2, y + h); g.stroke(); } y += h; } } }, [7, 3.5], .4],
  marble: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); g.lineCap = 'round'; for (let i = 0; i < 16; i++) { let x = q() * w, y = q() * w, t = q() * TAU; g.strokeStyle = c; g.globalAlpha = .12 + q() * .22; g.lineWidth = 1 + q() * 5; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 9; k++) { t += (q() - .5) * .9; x += cos(t) * 34; y += sin(t) * 34; g.lineTo(x, y); } g.stroke(); } g.globalAlpha = 1; g.strokeStyle = mixc(a, c, .5); g.lineWidth = 3; g.strokeRect(0, 0, w, w); g.strokeRect(w / 2, 0, w / 2, w); g.strokeRect(0, w / 2, w, w / 2); }, [9, 4.5], .66],
  stone: [(g, w, a, c, q) => { g.fillStyle = mixc(c, '#3a2a30', .25); g.fillRect(0, 0, w, w); const n = 6, s = w / n; for (let j = 0; j < n; j++) for (let i = -1; i < n; i++) { const x = i * s + (j % 2 ? s / 2 : 0), k = 5; g.fillStyle = mixc(a, c, q()); for (const X of [x, x + w]) { g.beginPath(); g.roundRect ? g.roundRect(X + k, j * s + k, s - 2 * k, s - 2 * k, 20) : g.rect(X + k, j * s + k, s - 2 * k, s - 2 * k); g.fill(); } g.fillStyle = '#ffffff22'; g.fillRect(x + 16, j * s + 12, s - 34, 7); } }, [9, 4.5], .22],
  carpet: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); g.fillStyle = c; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const x = i * 128 + (j % 2 ? 64 : 0) + 32, y = j * 128 + 64; for (const X of [x, x - w]) { g.save(); g.translate(X, y); g.rotate(PI / 4); g.fillRect(-26, -26, 52, 52); g.fillStyle = a; g.fillRect(-15, -15, 30, 30); g.fillStyle = c; g.fillRect(-6, -6, 12, 12); g.restore(); } } speck(g, w, w, 2600, ['#ffffff', '#000000'], 1, 3, .07, q); }, [8, 4], 0],
  grass: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); const L = [c, mixc(a, '#ffffaa', .35), mixc(c, '#1a4a1a', .2), mixc(a, '#ffff88', .2)]; for (let i = 0; i < 2600; i++) { const x = q() * w, y = q() * w; g.strokeStyle = L[i % 4]; g.lineWidth = 1.4 + q() * 1.6; g.globalAlpha = .5; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + q() * 6 - 3, y - 6, x + q() * 14 - 7, y - 9 - q() * 9); g.stroke(); } g.globalAlpha = 1; }, [7, 3.5], 0],
  sand: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); speck(g, w, w, 5000, [c, mixc(a, '#ffffff', .5), mixc(c, '#8a5a30', .25), mixc(a, '#fff4d8', .7)], 1, 2.4, .5, q); g.globalAlpha = .22; g.strokeStyle = mixc(c, '#8a5a20', .3); g.lineWidth = 5; for (let i = 0; i < 9; i++) { g.beginPath(); for (let x = 0; x <= w; x += 16) g.lineTo(x, i * 57 + 20 + 9 * sin(x / w * TAU * 2 + i)); g.stroke(); } g.globalAlpha = 1; }, [7, 3.6], 0],
  snow: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); for (let i = 0; i < 40; i++) { g.fillStyle = c; g.globalAlpha = .1 + q() * .14; g.beginPath(); g.ellipse(q() * w, q() * w, 30 + q() * 70, 10 + q() * 22, q(), 0, TAU); g.fill(); } g.globalAlpha = 1; speck(g, w, w, 500, ['#ffffff', '#cfe6ff'], 2, 2, .8, q); }, [5, 2.5], .3],
  road: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); speck(g, w, w, 5200, [c, mixc(a, '#ffffff', .25), mixc(a, '#000000', .3)], 1, 2.6, .4, q); }, [8, 4], .16],
  moon: [(g, w, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, w); speck(g, w, w, 4200, [c, mixc(a, '#ffffff', .4)], 1, 3, .35, q); for (let i = 0; i < 15; i++) { const r = 10 + q() * 34, x = r + q() * (w - 2 * r), y = r + q() * (w - 2 * r); g.globalAlpha = .55; g.fillStyle = mixc(a, '#ffffff', .45); g.beginPath(); g.ellipse(x, y + 4, r, r * .8, 0, 0, TAU); g.fill(); g.fillStyle = c; g.beginPath(); g.ellipse(x, y, r * .9, r * .7, 0, 0, TAU); g.fill(); } g.globalAlpha = 1; }, [5, 2.5], .05],
  hex: [(g, w, a, c) => { g.fillStyle = mixc(a, '#40303a', .35); g.fillRect(0, 0, w, w); const r = 48, dx = w / 6, dy = w / 7; for (let j = -1; j < 9; j++) for (let i = -1; i < 8; i++) { const x = i * dx + (j % 2 ? dx / 2 : 0), y = j * dy; g.fillStyle = ((i % 3 + 3) % 3 + (j % 2 ? 1 : 0)) % 3 === 0 ? c : a; g.beginPath(); for (let k = 0; k < 6; k++) { const t = PI / 6 + k * PI / 3; g.lineTo(x + cos(t) * r * .95, y + sin(t) * r * .88); } g.fill(); } }, [9, 4.5], .55],
};
const WL = {
  stripe: [(g, w, h, a, c) => { g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = c; for (let i = 0; i < 4; i += 2) g.fillRect(i * w / 4, 0, w / 4, h); g.fillStyle = '#ffffff30'; for (let i = 0; i < 4; i++) g.fillRect(i * w / 4, 0, 4, h); }, [16, 5.5]],
  dots: [(g, w, h, a, c) => { g.fillStyle = a; g.fillRect(0, 0, w, h); for (const [x, y] of [[64, 64], [192, 192]]) { dot(g, x, y, 22, c); dot(g, x - 6, y - 7, 6, '#ffffff66'); } dot(g, 192, 64, 8, c); dot(g, 64, 192, 8, c); }, [16, 6]],
  diamond: [(g, w, h, a, c) => { g.fillStyle = a; g.fillRect(0, 0, w, h); for (const [x, y, s] of [[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1], [w / 2, h / 2, 1]]) { g.fillStyle = c; g.beginPath(); g.moveTo(x, y - 74); g.lineTo(x + 56, y); g.lineTo(x, y + 74); g.lineTo(x - 56, y); g.fill(); g.strokeStyle = '#ffffff55'; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y - 48 * s); g.lineTo(x + 36, y); g.lineTo(x, y + 48); g.lineTo(x - 36, y); g.closePath(); g.stroke(); } }, [20, 7.5]],
  brick: [(g, w, h, a, c, q) => { g.fillStyle = mixc(a, '#fff0dc', .55); g.fillRect(0, 0, w, h); for (let r = 0; r < 8; r++) for (let i = -1; i < 4; i++) { g.fillStyle = mixc(a, c, q()); const x = i * 64 + (r % 2 ? 32 : 0); g.fillRect(x + 2, r * 32 + 2, 60, 28); g.fillStyle = '#ffffff24'; g.fillRect(x + 2, r * 32 + 2, 60, 5); } }, [11, 4]],
  block: [(g, w, h, a, c, q) => { g.fillStyle = mixc(c, '#1a1a2a', .35); g.fillRect(0, 0, w, h); for (let r = 0; r < 4; r++) for (let i = -1; i < 3; i++) { g.fillStyle = mixc(a, c, q()); const x = i * 128 + (r % 2 ? 64 : 0); g.fillRect(x + 4, r * 64 + 4, 120, 56); g.fillStyle = '#ffffff22'; g.fillRect(x + 4, r * 64 + 4, 120, 7); } }, [9, 3.4]],
  plank: [(g, w, h, a, c, q) => { for (let i = 0; i < 5; i++) { g.fillStyle = mixc(a, c, q()); g.fillRect(0, i * h / 5, w, h / 5); g.fillStyle = 'rgba(50,25,15,.4)'; g.fillRect(0, i * h / 5, w, 4); g.strokeStyle = 'rgba(60,30,15,.16)'; g.lineWidth = 2; for (let k = 0; k < 3; k++) { const y = i * h / 5 + 12 + q() * 32; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + 5, w * .6, y - 5, w, y); g.stroke(); } } }, [8, 5]],
  tile: [(g, w, h, a, c) => { const s = 64; for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { g.fillStyle = (x / s * 3 + y / s) % 5 === 0 ? c : a; g.fillRect(x, y, s, s); g.strokeStyle = mixc(a, '#6a7a8a', .35); g.lineWidth = 4; g.strokeRect(x, y, s, s); g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(x + 8, y + 8, 26, 6); } }, [12, 5]],
  star: [(g, w, h, a, c) => { g.fillStyle = a; g.fillRect(0, 0, w, h); for (const [x, y, r] of [[60, 64, 24], [188, 192, 24], [190, 60, 9], [60, 190, 9]]) { g.fillStyle = c; g.beginPath(); for (let i = 0; i < 10; i++) { const t = i * PI / 5 - PI / 2, k = i % 2 ? r * .44 : r; g.lineTo(x + cos(t) * k, y + sin(t) * k); } g.fill(); } }, [16, 6]],
  flower: [(g, w, h, a, c) => { g.fillStyle = a; g.fillRect(0, 0, w, h); for (const [x, y, r] of [[64, 64, 42], [192, 192, 42]]) flower(g, x, y, r, 8, c, mixc(c, '#ffffff', .5), a, x); for (const [x, y] of [[192, 64], [64, 192]]) flower(g, x, y, 18, 6, mixc(a, c, .5), c, a); }, [24, 9]],
  plain: [(g, w, h, a, c, q) => { g.fillStyle = a; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { g.fillStyle = c; g.globalAlpha = .05 + q() * .06; g.beginPath(); g.ellipse(q() * w, q() * h, 20 + q() * 60, 10 + q() * 26, q() * 3, 0, TAU); g.fill(); } g.globalAlpha = 1; }, [8, 3]],
};
