'use strict';
// GeoWorks studio library: canvas, fonts, palette, drawing helpers, timing and the render CLI
// shared by every Short. An episode is a module that calls run({ dir, cuts, init, draw, info }).
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1920, FPS = 30;
const FONTS = path.join(__dirname, '..', 'fonts');
// HD headlines, TS / TB running text, MA italic maths (variables such as sigma, u, tau)
for (const [file, name] of [['InterDisplay-Bold.otf', 'HD'], ['Inter-SemiBold.otf', 'TS'], ['Inter-Bold.otf', 'TB'], ['texgyrepagella-bolditalic.otf', 'MA']]) {
  if (!GlobalFonts.registerFromPath(path.join(FONTS, file), name)) throw new Error('font missing: ' + file);
}

const C = {
  ink: '#13202C', soft: '#4D5B69', faint: '#8B97A2',
  skyTop: '#F8F4EB', skyBot: '#E7EFF2', paper: '#FFFDF8',
  grass: '#5C9A47', grass2: '#467F36',
  water: '#2B7BE0', waterDeep: '#1553B6', blueText: '#1B62C9',
  eff: '#DD4E0E',
  grain: ['#E6CA96', '#DDBB7E', '#D3AD6C', '#EBD3A6', '#D9B988'], grainEdge: '#8C6B3A',
};
const COL = { o: C.eff, b: C.blueText, g: C.soft, k: C.ink, w: '#FFFFFF' };

// Real clock in seconds. Ambient motion (ripples, bobbing, pulses) must use S.amb, never the story time t,
// so that holds added for the narration never look frozen.
const S = { amb: 0 };

// ---------- math helpers ----------
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, p) => a + (b - a) * p;
const ramp = (t, a, b) => clamp((t - a) / (b - a));
const eOut = p => 1 - Math.pow(1 - p, 3);
const eIn = p => p * p * p;
const eInOut = p => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const eSine = p => 0.5 - 0.5 * Math.cos(Math.PI * p);
const eBack = p => { const c1 = 1.1, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function hex2rgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function mix(a, b, p) { const A = hex2rgb(a), B = hex2rgb(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], p))).join(',')})`; }
// element entering at tIn, fully gone at tOut
function vis(t, tIn, tOut, dIn = 0.45, dOut = 0.28) {
  const pi = eOut(ramp(t, tIn, tIn + dIn));
  const po = tOut == null ? 0 : eIn(ramp(t, tOut - dOut, tOut));
  return { a: pi * (1 - po), dy: (1 - pi) * 34 - po * 22 };
}

// ---------- rich text ----------
// <o> orange, <b> blue, <g> grey, <w> white, <m> math italic, <s> subscript
function parseMarkup(str) {
  const out = []; const re = /<\/?([a-z])>|[^<]+/g; let m;
  const st = { color: null, math: false, sub: false, op: false };
  while ((m = re.exec(str))) {
    if (m[0][0] === '<') {
      const close = m[0][1] === '/', tag = m[1];
      if (tag === 'm') st.math = !close; else if (tag === 's') st.sub = !close; else if (tag === 'p') st.op = !close; else st.color = close ? null : tag;
    } else out.push({ text: m[0], color: st.color, math: st.math, sub: st.sub, op: st.op });
  }
  return out;
}
function layoutRich(ctx, str, size, font) {
  const segs = parseMarkup(str); let x = 0;
  for (const s of segs) {
    const sz = s.sub ? size * 0.6 : (s.math ? size * 1.08 : (s.op ? size * 0.72 : size));
    s.font = `${sz}px ${s.math ? 'MA' : (s.sub || s.op ? 'TS' : font)}`;
    ctx.font = s.font;
    // measure with sentinels so leading/trailing spaces count
    s.w = ctx.measureText('|' + s.text + '|').width - ctx.measureText('||').width;
    s.x = x; s.dy = s.sub ? size * 0.17 : (s.op ? -size * 0.035 : 0); x += s.w + (s.math ? size * 0.03 : 0);
  }
  return { segs, width: x };
}
function drawRich(ctx, str, x, y, size, o = {}) {
  const font = o.font || 'TS';
  let L = layoutRich(ctx, str, size, font);
  if (o.maxWidth && L.width > o.maxWidth) { size *= o.maxWidth / L.width; L = layoutRich(ctx, str, size, font); }
  let x0 = x; if (o.align === 'center') x0 = x - L.width / 2; else if (o.align === 'right') x0 = x - L.width;
  ctx.save(); ctx.globalAlpha *= (o.alpha == null ? 1 : o.alpha); ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  if (o.spacing) ctx.letterSpacing = o.spacing;
  for (const s of L.segs) {
    ctx.font = s.font;
    if (o.halo) { ctx.lineJoin = 'round'; ctx.lineWidth = o.haloW || 8; ctx.strokeStyle = o.halo; ctx.strokeText(s.text, x0 + s.x, y + s.dy); }
    ctx.fillStyle = s.color ? COL[s.color] : (o.color || C.ink);
    ctx.fillText(s.text, x0 + s.x, y + s.dy);
  }
  ctx.restore();
  return { x0, width: L.width, size, segs: L.segs };
}
function pill(ctx, x, y, str, size, o = {}) {
  if (o.alpha != null && o.alpha <= 0.003) return { left: x, w: 0, h: 0 };   // nothing to draw (a shadow would still show)
  const font = o.font || 'TS';
  const L = layoutRich(ctx, str, size, font);
  const padX = o.padX == null ? size * 0.6 : o.padX, hgt = o.h == null ? size * 1.8 : o.h;
  const w = L.width + padX * 2;
  let left = x - w / 2; if (o.align === 'left') left = x; else if (o.align === 'right') left = x - w;
  ctx.save(); ctx.globalAlpha *= (o.alpha == null ? 1 : o.alpha);
  if (o.shadow !== false) { ctx.shadowColor = 'rgba(20,30,45,0.20)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 5; }
  ctx.fillStyle = o.bg || C.paper; ctx.beginPath(); ctx.roundRect(left, y - hgt / 2, w, hgt, o.radius == null ? hgt / 2 : o.radius); ctx.fill();
  ctx.restore();
  drawRich(ctx, str, left + padX, y + size * 0.35, size, { font, color: o.color || C.ink, alpha: o.alpha });
  return { left, w, h: hgt };
}
function arrow(ctx, x1, y1, x2, y2, o = {}) {
  const w = o.w || 6, color = o.color || C.ink;
  const ang = Math.atan2(y2 - y1, x2 - x1), len = Math.hypot(x2 - x1, y2 - y1);
  const hl = Math.min(o.head || w * 3.2, len * 0.75);
  const bx = x2 - Math.cos(ang) * hl * 0.8, by = y2 - Math.sin(ang) * hl * 0.8;
  const body = (col, extra) => {
    ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = w + extra; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(bx, by); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - Math.cos(ang - 0.48) * hl * 1.15, y2 - Math.sin(ang - 0.48) * hl * 1.15);
    ctx.lineTo(x2 - Math.cos(ang + 0.48) * hl * 1.15, y2 - Math.sin(ang + 0.48) * hl * 1.15);
    ctx.closePath(); ctx.fill(); if (extra) { ctx.lineWidth = extra; ctx.stroke(); }
  };
  ctx.save(); ctx.globalAlpha *= (o.alpha == null ? 1 : o.alpha);
  if (o.outline) body(o.outline, o.outlineW || 5);
  body(color, 0);
  ctx.restore();
}

// ---------- text blocks ----------
function headline(ctx, t, lines, tIn, tOut, o = {}) {
  const size = o.size || 72, y0 = o.y || 340, lh = o.lh || size * 1.24;
  lines.forEach((ln, i) => {
    const v = vis(t, tIn + i * 0.12, tOut);
    if (v.a > 0.005) drawRich(ctx, ln, o.x == null ? 80 : o.x, y0 + i * lh + v.dy, size, { font: 'HD', alpha: v.a, maxWidth: o.maxWidth || 900, align: o.align });
  });
}

// Small dark label at the top left, on every frame: the topic of the Short.
function chip(ctx, t, label) {
  const a = eOut(ramp(t, -0.6, -0.2)); if (a < 0.01) return;
  ctx.save(); ctx.globalAlpha = a;
  ctx.font = '26px TB'; ctx.letterSpacing = '4px';
  const w = ctx.measureText(label).width;
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.roundRect(80, 190, w + 44, 52, 26); ctx.fill();
  ctx.fillStyle = '#FFFFFF'; ctx.textBaseline = 'alphabetic'; ctx.fillText(label, 102, 226);
  ctx.restore();
}

// Static sky + layered ground. strata: [{ to: bottom y in px, kind: 'soil' | 'sand' | 'clay' | 'rock' }], top one starts at yg.
function makeGround({ yg, strata = [{ to: H, kind: 'soil' }], seed = 11, grass = true, topsoil = true }) {
  const cv = createCanvas(W, H), g = cv.getContext('2d'), rnd = mulberry32(seed);
  const sky = g.createLinearGradient(0, 0, 0, yg); sky.addColorStop(0, C.skyTop); sky.addColorStop(1, C.skyBot);
  g.fillStyle = sky; g.fillRect(0, 0, W, yg);
  const FILL = { soil: ['#DFC38E', '#CDAE76'], sand: ['#EEDCA8', '#E3CD92'], clay: ['#B7A48F', '#A5917C'], rock: ['#A3A8AE', '#8F959C'] };
  let y0 = yg;
  for (const st of strata) {
    const y1 = Math.min(st.to, H), [ca, cb] = FILL[st.kind];
    const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, ca); gr.addColorStop(1, cb);
    g.fillStyle = gr; g.fillRect(0, y0, W, y1 - y0);
    const area = W * (y1 - y0);
    if (st.kind === 'soil' || st.kind === 'sand') {
      for (let i = 0; i < area / 370; i++) {
        const x = rnd() * W, y = y0 + 5 + rnd() * (y1 - y0 - 8), r = (st.kind === 'sand' ? 1.0 : 1.2) + rnd() * (st.kind === 'sand' ? 1.8 : 2.6);
        g.fillStyle = rnd() < 0.62 ? `rgba(150,112,58,${0.28 + rnd() * 0.3})` : `rgba(250,236,204,${0.45 + rnd() * 0.35})`;
        g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill();
      }
      if (st.kind === 'soil') for (let i = 0; i < area / 8500; i++) {
        const x = rnd() * W, y = y0 + 34 + rnd() * Math.max(1, y1 - y0 - 44), rx = 6 + rnd() * 9, ry = 4 + rnd() * 5;
        g.save(); g.translate(x, y); g.rotate(rnd() * 3.14);
        g.fillStyle = rnd() < 0.5 ? 'rgba(196,160,104,0.95)' : 'rgba(232,212,170,0.95)';
        g.strokeStyle = 'rgba(120,88,46,0.45)'; g.lineWidth = 1.6;
        g.beginPath(); g.ellipse(0, 0, rx, ry, 0, 0, 6.2832); g.fill(); g.stroke(); g.restore();
      }
    } else if (st.kind === 'clay') {           // short horizontal dashes: the usual clay hatch
      g.strokeStyle = 'rgba(88,70,54,0.42)'; g.lineWidth = 3; g.lineCap = 'round';
      for (let i = 0; i < area / 2600; i++) {
        const x = rnd() * W, y = y0 + 14 + rnd() * Math.max(1, y1 - y0 - 28), l = 16 + rnd() * 26;
        g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y); g.stroke();
      }
    } else {                                    // rock: joints
      g.strokeStyle = 'rgba(60,66,74,0.55)'; g.lineWidth = 3; g.lineCap = 'round'; g.lineJoin = 'round';
      for (let x = 30; x < W; x += 110 + rnd() * 110) {
        g.beginPath(); let px = x, py = y0 + 4; g.moveTo(px, py);
        while (py < y1) { px += (rnd() - 0.5) * 90; py += 50 + rnd() * 70; g.lineTo(px, Math.min(py, y1)); }
        g.stroke();
      }
      for (let y = y0 + 70 + rnd() * 40; y < y1; y += 120 + rnd() * 80) { g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= W; x += 90) g.lineTo(x, y + (rnd() - 0.5) * 26); g.stroke(); }
    }
    if (y0 > yg) { g.strokeStyle = 'rgba(70,52,28,0.6)'; g.lineWidth = 3.5; g.beginPath(); g.moveTo(0, y0); g.lineTo(W, y0); g.stroke(); }
    y0 = y1;
  }
  if (topsoil) {
    g.beginPath(); g.moveTo(0, yg); g.lineTo(W, yg);
    for (let x = W; x >= 0; x -= 8) g.lineTo(x, yg + 24 + 6 * Math.sin(x / 37) + 4 * Math.sin(x / 13 + 1));
    g.closePath(); g.fillStyle = 'rgba(134,100,52,0.78)'; g.fill();
  }
  g.strokeStyle = '#54401F'; g.lineWidth = 6; g.beginPath(); g.moveTo(0, yg); g.lineTo(W, yg); g.stroke();
  if (grass) {
    g.lineCap = 'round';
    for (let x = 8; x < W; x += 20 + rnd() * 22) for (let j = -1; j <= 1; j++) {
      const h = 12 + rnd() * 16, lean = (rnd() - 0.5) * 14 + j * 5;
      g.strokeStyle = rnd() < 0.5 ? C.grass : C.grass2; g.lineWidth = 3.4;
      g.beginPath(); g.moveTo(x + j * 5, yg - 1); g.quadraticCurveTo(x + j * 5 + lean * 0.2, yg - h * 0.6, x + j * 5 + lean, yg - h); g.stroke();
    }
  }
  return cv;
}

// ---------- timing + render CLI ----------
// The animation is authored on a "story" clock. build/warp.json (made by lib/timeline.py from the narration clips)
// maps real time to story time with holds and mild stretches, so every beat lasts as long as its voice-over line.
function run(ep) {
  const warpFile = path.join(ep.dir, 'build', 'warp.json');
  const end = ep.cuts[ep.cuts.length - 1];
  const WARP = fs.existsSync(warpFile) ? JSON.parse(fs.readFileSync(warpFile, 'utf8')).segments : [[0, end, 0, end]];
  const storyAt = tr => { for (const [s0, s1, r0, r1] of WARP) if (tr < r1) return s0 + (s1 - s0) * Math.max(0, tr - r0) / (r1 - r0); return WARP[WARP.length - 1][1]; };
  const realAt = ts => { for (const [s0, s1, r0, r1] of WARP) if (ts <= s1) return r0 + (r1 - r0) * (ts - s0) / (s1 - s0); return WARP[WARP.length - 1][3]; };
  const CUTS = ep.cuts.map(realAt), frames = CUTS.map(c => Math.round(c * FPS));
  const frame = (ctx, tr) => { S.amb = tr; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ep.draw(ctx, storyAt(tr)); };
  async function renderScene(i, out) {
    const f0 = frames[i], f1 = frames[i + 1], tmp = out.replace(/\.mp4$/, '.part.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pixel_format', 'rgba', '-video_size', `${W}x${H}`, '-framerate', String(FPS), '-i', 'pipe:0',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-r', String(FPS), tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((res, rej) => ff.on('exit', code => (code === 0 ? res() : rej(new Error('ffmpeg exit ' + code)))));
    const cv = createCanvas(W, H), ctx = cv.getContext('2d');
    for (let f = f0; f < f1; f++) { frame(ctx, f / FPS); if (!ff.stdin.write(cv.data())) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await done; fs.renameSync(tmp, out);
    console.log(`scene ${i}: frames ${f0}-${f1 - 1} -> ${out}`);
  }
  (async () => {
    const args = process.argv.slice(2), story = args.includes('--story'), [cmd, a, b] = args.filter(x => x !== '--story');
    if (ep.init) ep.init(); if (ep.wait) await ep.wait;
    const cv = createCanvas(W, H), ctx = cv.getContext('2d');
    const times = s => s.split(',').map(Number).map(v => (story ? realAt(v) : v));
    if (b) fs.mkdirSync(path.dirname(path.resolve(b)), { recursive: true });
    if (cmd === 'still') {                       // still <t1,t2,...> <out with %>   full-size PNGs
      a.split(',').forEach((lab, k) => { frame(ctx, times(a)[k]); fs.writeFileSync(b.replace('%', lab), cv.toBuffer('image/png')); });
    } else if (cmd === 'sheet') {                // sheet <t1,t2,...> <out.png>      contact sheet, up to 6 per row
      const ts = times(a), labs = a.split(','), cols = Math.min(6, ts.length), rows = Math.ceil(ts.length / cols), cw = 432, ch = 768;
      const sh = createCanvas(cols * cw, rows * ch), g = sh.getContext('2d');
      ts.forEach((tr, k) => {
        frame(ctx, tr); const x = (k % cols) * cw, y = Math.floor(k / cols) * ch; g.drawImage(cv, x, y, cw, ch);
        g.fillStyle = 'rgba(0,0,0,0.72)'; g.fillRect(x, y, 190, 34); g.fillStyle = '#fff'; g.font = '22px TB'; g.fillText((story ? 'story ' : 't=') + labs[k] + 's', x + 8, y + 25);
        g.strokeStyle = '#000'; g.lineWidth = 1; g.strokeRect(x + 0.5, y + 0.5, cw - 1, ch - 1);
      });
      fs.writeFileSync(b, sh.toBuffer('image/png'));
    } else if (cmd === 'scene') await renderScene(parseInt(a, 10), b);
    else if (cmd === 'frames') console.log(JSON.stringify({ scenes: frames.length - 1, frames, total: frames[frames.length - 1], seconds: CUTS[CUTS.length - 1], warped: fs.existsSync(warpFile) }));
    else if (cmd === 'info') console.log(JSON.stringify(ep.info ? ep.info() : {}, null, 1));
    else { console.error('usage: node episode.js still|sheet|scene|frames|info ...'); process.exit(2); }
  })().catch(e => { console.error(e); process.exit(1); });
}

module.exports = { W, H, FPS, C, COL, S, createCanvas, clamp, lerp, ramp, eOut, eIn, eInOut, eSine, eBack, mulberry32, hex2rgb, mix, vis,
  parseMarkup, layoutRich, drawRich, pill, arrow, headline, chip, makeGround, run };
