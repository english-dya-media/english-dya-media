#!/usr/bin/env node
// Render a site3d clip in headless Chromium (software WebGL).
//   node lib/shoot.js <clip dir> still <t1,t2,...> [--scale 0.5] [--noao]     -> <clip>/build/still_<t>.jpg
//   node lib/shoot.js <clip dir> sheet <t1,t2,...> <out.jpg> [--scale 0.4]    -> contact sheet, up to 6 per row
//   node lib/shoot.js <clip dir> frames [first last]                          -> <clip>/build/frames/f_00000.jpg ..., build/anchors.json
//   node lib/shoot.js <clip dir> anchors                                      -> build/anchors.json only (no drawing); every call writes build/meta.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
(async () => {
  const argv = process.argv.slice(2), flag = n => { const i = argv.indexOf(n); if (i < 0) return null; const v = argv[i + 1]; argv.splice(i, 2); return v; };
  const noao = argv.includes('--noao'); if (noao) argv.splice(argv.indexOf('--noao'), 1);
  const scaleArg = flag('--scale'), extra = flag('--q') || '', [clipArg, cmd, a, b] = argv, clip = path.relative(ROOT, path.resolve(clipArg)), B = path.join(ROOT, clip, 'build');
  const scale = +(scaleArg || (cmd === 'sheet' ? 0.4 : 1));
  fs.mkdirSync(B, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--use-gl=angle', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl'] });
  const page = await browser.newPage({ viewport: { width: Math.round(1080 * scale), height: Math.round(1920 * scale) } });
  page.on('console', m => { const t = m.text(); if (!/GPU stall|GL Driver Message/.test(t)) console.log('page:', t); });
  page.on('pageerror', e => console.log('page error:', e.message));
  await page.route('http://site.local/**', r => {
    const f = path.join(ROOT, decodeURIComponent(new URL(r.request().url()).pathname));
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.fulfill({ status: 404, body: 'not found' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), contentType: TYPES[path.extname(f)] || 'application/octet-stream' });
  });
  const t0 = Date.now();
  await page.goto(`http://site.local/lib/page.html?clip=${encodeURIComponent(clip)}&scale=${scale}&ao=${noao ? 0 : 1}${extra ? '&' + extra : ''}`);
  await page.waitForFunction('window.ready === true || window.failed', null, { timeout: 300000 });
  const failed = await page.evaluate('window.failed'); if (failed) throw new Error(failed);
  const meta = await page.evaluate('({ duration: SITE.duration, fps: SITE.fps })');
  fs.writeFileSync(path.join(B, 'meta.json'), JSON.stringify(await page.evaluate('({ duration: SITE.duration, fps: SITE.fps, ...SITE.meta })')));
  console.log(`scene built in ${((Date.now() - t0) / 1000).toFixed(1)} s; ${meta.duration} s at ${meta.fps} fps`);
  const shot = async (t, q = 0.93) => Buffer.from((await page.evaluate(([t, q]) => SITE.shot(t, q), [t, q])).split(',')[1], 'base64');
  if (cmd === 'still') {
    for (const lab of a.split(',')) { const t1 = Date.now(); fs.writeFileSync(path.join(B, `still_${lab}.jpg`), await shot(+lab)); console.log(`still ${lab}: ${Date.now() - t1} ms`); }
  } else if (cmd === 'sheet') {
    const { createCanvas, loadImage } = require('@napi-rs/canvas');
    const labs = a.split(','), cols = Math.min(6, labs.length), rows = Math.ceil(labs.length / cols), cw = Math.round(1080 * scale), ch = Math.round(1920 * scale);
    const sh = createCanvas(cols * cw, rows * ch), g = sh.getContext('2d');
    for (let k = 0; k < labs.length; k++) {
      const im = await loadImage(await shot(+labs[k], 0.9)), x = (k % cols) * cw, y = Math.floor(k / cols) * ch; g.drawImage(im, x, y, cw, ch);
      g.fillStyle = 'rgba(0,0,0,0.72)'; g.fillRect(x, y, 150, 32); g.fillStyle = '#fff'; g.font = '22px sans-serif'; g.fillText(`t=${labs[k]}s`, x + 8, y + 23);
    }
    fs.writeFileSync(path.resolve(b), sh.toBuffer('image/jpeg', 90)); console.log('sheet ->', b);
  } else if (cmd === 'frames') {
    const total = Math.round(meta.duration * meta.fps), dir = path.join(B, 'frames'); fs.mkdirSync(dir, { recursive: true });   // frames: all, "first last", or a list "45,180,300"
    const list = a == null ? [...Array(total).keys()] : a.includes(',') || b == null ? a.split(',').map(Number) : [...Array(+b - +a + 1).keys()].map(i => i + +a);
    const af = path.join(B, 'anchors.json'), anchors = fs.existsSync(af) ? JSON.parse(fs.readFileSync(af, 'utf8')) : {};
    const t1 = Date.now(); let n = 0;
    for (const f of list) {
      fs.writeFileSync(path.join(dir, `f_${String(f).padStart(5, '0')}.jpg`), await shot(f / meta.fps, 0.95));
      anchors[f] = await page.evaluate('SITE.anchors()');
      if (++n % 30 === 0 || n === list.length) console.log(`frame ${f} (${n} of ${list.length}, ${((Date.now() - t1) / n / 1000).toFixed(2)} s per frame)`);
    }
    fs.writeFileSync(af, JSON.stringify(anchors));
  } else if (cmd === 'anchors') {                     // state and screen anchors of every frame, without drawing anything
    const total = Math.round(meta.duration * meta.fps);
    const all = await page.evaluate(([n, fps]) => { const o = {}; for (let f = 0; f < n; f++) o[f] = SITE.state(f / fps); return o; }, [total, meta.fps]);
    fs.writeFileSync(path.join(B, 'anchors.json'), JSON.stringify(all)); console.log(`anchors of ${total} frames -> build/anchors.json`);
  } else throw new Error('usage: shoot.js <clip dir> still|sheet|frames|anchors ...');
  await browser.close();
})().catch(e => { console.error(String(e && e.stack || e).slice(0, 3000)); process.exit(1); });
