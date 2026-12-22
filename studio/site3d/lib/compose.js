#!/usr/bin/env node
// Put the 2D layer of a site3d clip (captions, tags, charts: <clip>/overlay.js) on its rendered frames.
//   node lib/compose.js <clip dir> still <f1,f2,...>         -> build/comp_<f>.png
//   node lib/compose.js <clip dir> sheet <f1,f2,...> <out>   -> contact sheet (jpg), up to 6 per row
//   node lib/compose.js <clip dir> video [out.mp4]           -> build/video.mp4, picture only
// Each picture is the rendered frame blended with its two neighbours (1:2:1), which gives moving things the ghosting of a
// time-lapse and leaves everything that stands still untouched. The 2D layer is drawn on top, sharp.
'use strict';
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const gw = require('../../lib/gw.js'); const { loadImage } = require('@napi-rs/canvas');
const { W, H, createCanvas } = gw;
(async () => {
  const [clipArg, cmd, a, b] = process.argv.slice(2), clip = path.resolve(clipArg), B = path.join(clip, 'build');
  const meta = JSON.parse(fs.readFileSync(path.join(B, 'meta.json'), 'utf8')), anchors = JSON.parse(fs.readFileSync(path.join(B, 'anchors.json'), 'utf8'));
  const total = Math.round(meta.duration * meta.fps), overlay = require(path.join(clip, 'overlay.js')); overlay.init(meta, anchors, total);
  const file = f => path.join(B, 'frames', `f_${String(f).padStart(5, '0')}.jpg`), cache = new Map();
  const img = async f => { if (f < 0 || f >= total || !fs.existsSync(file(f))) return null; if (!cache.has(f)) { cache.set(f, await loadImage(file(f))); for (const k of cache.keys()) if (k < f - 3) cache.delete(k); } return cache.get(f); };
  const cv = createCanvas(W, H), ctx = cv.getContext('2d');
  async function frame(f, strict) {
    const cur = await img(f), prev = await img(f - 1), next = await img(f + 1);
    if (!cur && strict) throw new Error('frame not rendered: ' + f);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#5b6570'; ctx.fillRect(0, 0, W, H);
    if (cur) {                                               // 0.25 previous + 0.5 this + 0.25 next
      ctx.drawImage(prev || cur, 0, 0, W, H); ctx.globalAlpha = 2 / 3; ctx.drawImage(cur, 0, 0, W, H); ctx.globalAlpha = 1 / 4; ctx.drawImage(next || cur, 0, 0, W, H); ctx.globalAlpha = 1;
    }
    ctx.save(); overlay.draw(ctx, f, f / meta.fps, anchors[f]); ctx.restore();
  }
  if (cmd === 'still') {
    for (const f of a.split(',').map(Number)) { await frame(f, false); fs.writeFileSync(path.join(B, `comp_${f}.png`), cv.toBuffer('image/png')); }
  } else if (cmd === 'sheet') {
    const fl = a.split(',').map(Number), cols = Math.min(6, fl.length), rows = Math.ceil(fl.length / cols), cw = 432, ch = 768, sh = createCanvas(cols * cw, rows * ch), g = sh.getContext('2d');
    for (let k = 0; k < fl.length; k++) {
      await frame(fl[k], false); const x = (k % cols) * cw, y = Math.floor(k / cols) * ch; g.drawImage(cv, x, y, cw, ch);
      g.fillStyle = 'rgba(0,0,0,0.72)'; g.fillRect(x, y, 170, 32); g.fillStyle = '#fff'; g.font = '21px TB'; g.fillText(`f${fl[k]}  ${(fl[k] / meta.fps).toFixed(2)}s`, x + 8, y + 23);
    }
    fs.writeFileSync(path.resolve(b), sh.toBuffer('image/jpeg', 90)); console.log('sheet ->', b);
  } else if (cmd === 'video') {
    const out = path.resolve(a || path.join(B, 'video.mp4')), tmp = out.replace(/\.mp4$/, '.part.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pixel_format', 'rgba', '-video_size', `${W}x${H}`, '-framerate', String(meta.fps), '-i', 'pipe:0',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-r', String(meta.fps), tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((res, rej) => ff.on('exit', code => (code === 0 ? res() : rej(new Error('ffmpeg exit ' + code)))));
    for (let f = 0; f < total; f++) { await frame(f, true); if (!ff.stdin.write(cv.data())) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await done; fs.renameSync(tmp, out); console.log(`${total} frames -> ${out}`);
  } else throw new Error('usage: compose.js <clip dir> still|sheet|video ...');
})().catch(e => { console.error(String(e && e.stack || e).slice(0, 3000)); process.exit(1); });
