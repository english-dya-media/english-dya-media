/* =====================================================================
   صدا: حرف‌ها از seda/seda-*.mp3، بقیه (افکت‌ها و موسیقی) با WebAudio ساخته می‌شود.
   موتورش همان موتورِ «عمو زنجیرباف» است. این فایل در «گل کوچیک» و «پانتومیم» یکی است؛
   صداها و آهنگ‌های خودِ هر بازی در sedaha.js است و از SFX.kit استفاده می‌کند

   آیفون دو تا دردسر دارد و این‌جا برای هر دو فکری شده:
   ۱. وقتی گوشی روی بی‌صداست WebAudio را می‌بندد ولی صدای مثلِ ویدیو را نه. پس حرف مامان با <audio> پخش می‌شود (tag)
      و یک سکوتِ تکراری (still) بقیه‌ی صداها را هم باز نگه می‌دارد.
   ۲. بعد از رفتن به یک برنامه‌ی دیگر، WebAudio می‌گوید «روشنم» ولی صدایی نمی‌دهد. پس با اولین لمسِ بعدش از نو ساخته می‌شود (sick).
   ===================================================================== */
const SFX = (() => {
  const AC = window.AudioContext || window.webkitAudioContext, OAC = window.OfflineAudioContext || window.webkitOfflineAudioContext;
  const APPLE = /Apple/.test(navigator.vendor || '') && (navigator.maxTouchPoints > 0 || /iP(hone|ad|od)/.test(navigator.userAgent + navigator.platform));
  let ac = null, dec = null, master, fx, mus, voc, nbuf, muted = false, held = false, solo = false, sick = false, playing = false, bar = 0, next = 0, tempo = 1, vol = 0, loops = {}, woke = 0;
  let way = APPLE ? 'tag' : 'ac', vs = null, said = null, later = null, left = 0; const VQ = /github\.io$/.test(location.hostname) ? '?v=' + SEDA_V : '', buf = {}, asked = {}, want = new Set(['omumi']), bad = [];
  const MUS = .58, EFF = 1.2, ms = () => performance.now(), oops = e => { const n = e && e.name || String(e); if (!bad.includes(n) && bad.length < 5) bad.push(n); };

  /* ---- رسیدن صداها: هر جا یک بسته. اگر نرسید یا گیر کرد، خودش چند بار دیگر می‌خواهد ---- */
  const decodeBy = (c, b) => new Promise((ok, no) => { const p = c.decodeAudioData(b, ok, no); if (p && p.catch) p.catch(no); });
  async function decode(b) { const k = b.slice(0); try { return await decodeBy(dec || (dec = new OAC(1, 1, 48000)), b); } catch (e) { oops(e); if (!ac) throw e; return decodeBy(ac, k); } } // بدون لمس هم باز می‌شود
  function load(room, n = 0) {
    want.add(room); if (asked[room]) return asked[room]; const ctl = window.AbortController ? new AbortController() : null, stop = setTimeout(() => ctl && ctl.abort(), 60000);
    const p = asked[room] = fetch('seda/seda-' + room + '.mp3' + VQ, ctl ? { signal: ctl.signal } : {}).then(r => { if (!r.ok) throw { name: 'H' + r.status }; return r.arrayBuffer(); }).then(decode).then(b => { clearTimeout(stop); if (asked[room] === p) arrived(room, b); }, e => { clearTimeout(stop); oops(e); if (asked[room] !== p) return; asked[room] = null; if (n < 6) setTimeout(() => { if (want.has(room) && !asked[room]) load(room, n + 1); }, 600 * 2 ** n); });
    return p;
  }
  function arrived(room, b) { buf[room] = b; const l = later; if (l && l.room === room) { later = null; if (ms() - l.t < 9000) S.voice(l.k, l.rate, false, room); } } // اسمی که بازیکن منتظرش بود

  /* ---- پخش مثل ویدیو ---- */
  function wav(x, sr) { // نمونه‌ها را فایل WAV می‌کند
    const n = x.length, b = new ArrayBuffer(44 + n * 2), v = new DataView(b), w = (o, t) => { for (let i = 0; i < t.length; i++) v.setUint8(o + i, t.charCodeAt(i)); }; w(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); w(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, sr, true); v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 2, true);
    const q = new Int16Array(b, 44); for (let i = 0; i < n; i++) q[i] = x[i] * 32767; return b;
  }
  const dataUrl = b => { const u = new Uint8Array(b); let t = ''; for (let i = 0; i < u.length; i += 8192) t += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return 'data:audio/wav;base64,' + btoa(t); };
  let noneUrl = ''; const nothing = () => noneUrl || (noneUrl = dataUrl(wav(Float32Array.from({ length: 24000 }, (_, i) => i % 7 ? 0 : 1 / 32000), 48000)));
  function player(src) { const a = new Audio(); a.setAttribute('playsinline', ''); a.setAttribute('x-webkit-airplay', 'deny'); a.disableRemotePlayback = true; a.preload = 'auto'; a.src = src; return a; }
  let still = null, tag = null, tagUrl = '', noBlob = false, noTag = false, lazy = 0; const frozen = () => held && !solo;
  function ringer(on) { // فقط با لمس صدا زده شود
    try { const s = navigator.audioSession, t = on ? 'playback' : 'auto'; if (s && s.type !== t) s.type = t; } catch (e) {}
    if (!APPLE && way !== 'tag') return; if (!on) { if (still) still.pause(); return; }
    if (APPLE && !still) { still = player(nothing()); still.loop = true; try { navigator.mediaSession.metadata = new MediaMetadata({ title: document.title }); } catch (e) {} }
    if (still && still.paused && !(tag && !tag.paused)) { const p = still.play(); if (p) p.catch(e => { if (e.name !== 'AbortError') oops(e); }); }
    if (way === 'tag' && !tag && !noTag) { const a = tag = player(nothing()), p = a.play(); if (p) p.catch(e => { if (e.name !== 'AbortError' && tag === a) { tag = null; oops(e); } }); } // همین یک لمس اجازه‌ی پخش‌های بعدی را هم می‌گیرد
  }
  /* بلندتر و یک‌دست‌تر، هم‌اندازه‌ی مسیر WebAudio که کمپرسور دارد */
  function loud(x) { const y = new Float32Array(x.length); let e = 0; for (let i = 0; i < x.length; i++) { const v = abs(x[i]) * 1.17; e += (v - e) * (v > e ? .02 : .00012); y[i] = clamp(x[i] * 1.8 * (e > .25 ? (e / .25) ** -.8 : 1), -.98, .98); } return y; }
  function byTag(x, sr, back) { // نشد؟ یک بار با data: و بعد از راه WebAudio
    const me = said, w = wav(loud(x), sr); let n = 0;
    const go2 = () => {
      const k = ++n, a = tag, u = noBlob ? dataUrl(w) : URL.createObjectURL(new Blob([w], { type: 'audio/wav' })), old = tagUrl; let over = false;
      const fail = e => { if (over || said !== me || n !== k) return; over = true; oops(e); a.pause(); if (e.name === 'NotAllowedError') { tag = null; return back(); } if (!noBlob) { noBlob = true; return go2(); } if (e.name !== 'Slow' || ++lazy > 2) { noTag = true; way = 'ac'; } back(); };
      tagUrl = noBlob ? '' : u; a.onplaying = () => { over = true; if (said === me) me.t0 = ms() - a.currentTime * 1000; }; a.onerror = () => fail({ name: 'Tag' + (a.error ? a.error.code : '') }); a.src = u; if (old) URL.revokeObjectURL(old);
      const p = a.play(); if (p) p.catch(e => { if (e.name !== 'AbortError') fail(e); }); setTimeout(() => { if (!frozen() && !(a.currentTime > 0)) fail({ name: 'Slow' }); }, 2500);
    }; go2();
  }
  function byAc(b, off, dur) { if (!ac) return; const t = now() + .01, s = ac.createBufferSource(); s.buffer = b; s.connect(voc); s.start(t, off, dur); vs = s; }

  /* ---- موتور افکت‌ها و موسیقی ---- */
  function build() {
    const old = ac, L = loops; let c; try { c = new AC(); } catch (e) { oops(e); return; } ac = c; sick = false; loops = {}; if (vs) vs = said = null; next = 0; lt = -1; woke = built = ms();
    if (old) { old.onstatechange = null; for (const k in L) try { L[k].stop(); } catch (e) {} try { const p = old.close(); if (p) p.catch(() => {}); } catch (e) {} if (still) { still.pause(); still = null; } }
    const comp = ac.createDynamicsCompressor(); comp.threshold.value = -12; comp.ratio.value = 5; comp.connect(ac.destination);
    master = ac.createGain(); master.gain.value = muted ? 0 : .9; master.connect(comp);
    fx = ac.createGain(); fx.gain.value = solo ? 0 : EFF; fx.connect(master); mus = ac.createGain(); mus.gain.value = playing && !solo ? vol : 0; mus.connect(master); voc = ac.createGain(); voc.gain.value = 1.3; voc.connect(master);
    nbuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = nbuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    ac.onstatechange = () => { if (ac === c && c.state === 'interrupted') sick = true; }; ringer(!muted); nudge(); for (const k in L) loop(k, true, L[k].mk);
  }
  function nudge() { const c = ac; woke = ms(); c.resume().catch(() => {}); setTimeout(() => { if (c === ac && !frozen() && !document.hidden && c.state !== 'running') sick = true; }, 900); } // بیدار نشد؟ لمس بعدی از نو می‌سازد
  const free = () => { if (held === 'page' && !document.hidden) S.hold(false, true); }; // صفحه برگشته ولی خبرش نرسیده
  function init() { free(); if (!AC || frozen()) return; if (!ac) { touched = ms(); build(); setInterval(tick, 60); } else wake(); } // فقط با لمس
  function wake(now9) { if (now9 !== true) free(); if (!ac || frozen() || document.hidden) return; touched = ms(); if (nap) doze(false); if (sick && (now9 === true || ms() - built > 3000)) return build(); if (!muted) ringer(true); if (ac.state !== 'running') nudge(); }
  let touched = 0, built = 0, nap = false; function doze(v) { nap = v; master.gain.setTargetAtTime(v || muted ? 0 : .9, now(), v ? 1.2 : .02); if (v && still) still.pause(); } // یک دقیقه کسی دست نزد: ساکت، تا توی جیب یا پشتِ صفحه‌ی دیگر نخواند
  for (const e of ['touchend', 'click', 'keydown']) addEventListener(e, wake, { capture: true, passive: true });
  document.addEventListener('visibilitychange', () => { if (document.hidden && APPLE) sick = true; });
  let lt = -1, lw = 0; function pulse() { if (!nap && ms() - touched > 60000) doze(true); if (frozen() || document.hidden || ac.state !== 'running') { lt = -1; return; } const t = ac.currentTime, w = ms(); if (t !== lt) { lt = t; lw = w; } else if (w - lw > 900) sick = true; } // ساعتِ صدا ایستاده یعنی صدا مرده
  const now = () => ac.currentTime, hz = n => 440 * 2 ** ((n - 69) / 12);
  const env = (g, t, a, p, d) => { g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(p, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + a + d); };
  function tone(f, t, d, o = {}) { const s = ac.createOscillator(), g = ac.createGain(); s.type = o.type || 'triangle'; s.frequency.setValueAtTime(f, t); if (o.to) s.frequency.exponentialRampToValueAtTime(o.to, t + d); env(g, t, o.a || .004, o.p || .2, d); let n = s; if (o.lp) { const q = ac.createBiquadFilter(); q.type = 'lowpass'; q.frequency.value = o.lp; s.connect(q); n = q; } n.connect(g); g.connect(o.out || fx); s.start(t); s.stop(t + d + (o.a || 0) + .05); }
  function noise(t, d, o = {}) { const s = ac.createBufferSource(), g = ac.createGain(), f = ac.createBiquadFilter(); s.buffer = nbuf; s.loop = true; f.type = o.type || 'bandpass'; f.frequency.setValueAtTime(o.f || 1000, t); if (o.to) f.frequency.exponentialRampToValueAtTime(o.to, t + d); f.Q.value = o.q || 1; env(g, t, o.a || .002, o.p || .2, d); s.connect(f); f.connect(g); g.connect(o.out || fx); s.start(t, Math.random() * .8); s.stop(t + d + (o.a || 0) + .05); }
  const go = f => (...a) => { if (ac && !muted && !frozen() && (ac.state === 'running' || ms() - woke < 1500)) try { f(now() + .005, ...a); } catch (e) { if (window.__TEST__) console.error('sfx', e.message, f.toString().slice(0, 80)); } };
  /* صداهای پیوسته: آب، تلویزیون */
  function loop(k, on, mk) { if (!ac) return; if (on && !loops[k]) { const g = ac.createGain(); g.gain.value = .0001; g.connect(fx); loops[k] = { g, mk, stop: mk(g) }; } if (loops[k]) { const L = loops[k]; L.g.gain.cancelScheduledValues(now()); L.g.gain.setTargetAtTime(on ? 1 : .0001, now(), .08); if (!on) { delete loops[k]; setTimeout(() => { try { L.stop(); } catch (e) {} L.g.disconnect(); }, 600); } } }
  const hiss = (f, q, p) => g => { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), v = ac.createGain(); s.buffer = nbuf; s.loop = true; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = q; v.gain.value = p; s.connect(b); b.connect(v); v.connect(g); s.start(); return () => s.stop(); };

  /* آروم‌تر یا تندتر گفتن بدون زیر و بم شدن صدا: تکه‌های کوتاه با هم‌پوشانی، هر تکه جایی که به قبلی بیشتر می‌خورد */
  const pace = new Map(); let here = 'kitchen';
  function paced(room, k, q, rate) {
    const id = room + k + rate.toFixed(2); if (pace.has(id)) return pace.get(id); const B = buf[room], sr = B.sampleRate, a = max(0, floor(q[0] * sr)), src = B.getChannelData(0).subarray(a, min(B.length, a + floor((q[1] + .06) * sr))), n = src.length, W = floor(sr * .032) & ~1, H = W >> 1, S = floor(sr * .009), m = floor(n / rate), out = (ac || dec).createBuffer(1, m + W, sr), y = out.getChannelData(0); let prev = 0;
    for (let o = 0; o < m; o += H) { let p = floor(o * rate); if (o) { let best = -1e9, bd = 0; for (let d = -S; d <= S; d += 4) { const z = p + d; if (z < 0 || z + W >= n || prev + H >= n) continue; let c = 0; for (let i = 0; i < H; i += 5) c += src[z + i] * src[prev + i]; if (c > best) { best = c; bd = d; } } p += bd; } p = clamp(p, 0, max(0, n - W - 1)); for (let i = 0; i < W && p + i < n; i++) y[o + i] += src[p + i] * (.5 - .5 * cos(TAU * i / W)); prev = p + H; }
    if (pace.size > 60) pace.delete(pace.keys().next().value); pace.set(id, out); return out;
  }

  /* ---- موسیقی: هر بازی آهنگ‌های خودش را در SONGS می‌گذارد: { bpm, خط‌ها: [آکورد, هشت نُت (۰ سکوت)] } ---- */
  const CH = { C: [48, 60, 64, 67], G: [43, 59, 62, 67], F: [41, 60, 65, 69], Am: [45, 60, 64, 69], Dm: [50, 57, 62, 65], Em: [40, 59, 64, 67], D: [50, 57, 62, 66], Bb: [46, 58, 62, 65], E: [40, 59, 64, 68] }; let song = null, songId = '';
  const box = (n, t, p, d = .5) => { tone(hz(n), t, d, { p, type: 'sine', out: mus }); tone(hz(n + 12), t, d * .6, { p: p * .35, type: 'sine', out: mus }); tone(hz(n + 19), t, d * .16, { p: p * .22, type: 'sine', out: mus }); };
  const pluck = (n, t, p, d = .22) => { tone(hz(n), t, d, { p, out: mus }); tone(hz(n + 12), t, d * .5, { p: p * .3, type: 'sine', out: mus }); };
  function tick() {
    pulse(); if (ac.state !== 'running' || !playing || frozen() || !song) return; if (next < now() - .4) next = now() + .1; const E = 30 / song.bpm / tempo;
    while (next < now() + .3) {
      const L = song.lines, [c, ...m] = L[bar % L.length], h = CH[c], t = next, two = floor(bar / L.length) % 2;
      if (song.play) { next += song.play({ t, E, h, m, c, two, bar, tone, noise, pluck, box, hz, mus }) || E * 8; bar++; continue; }
      if (song.kind === 'train') { // چی‌چی، چی‌چی: ریتمِ قطار
        for (let i = 0; i < 8; i++) { noise(t + i * E, .045, { f: i % 4 === 0 ? 2600 : 5200, q: .8, p: i % 4 === 0 ? .075 : .04, out: mus }); } tone(hz(h[0]), t, .2, { p: .3, out: mus, lp: 600 }); tone(hz(h[0] + 7), t + E * 2, .18, { p: .22, out: mus, lp: 600 }); tone(hz(h[0]), t + E * 4, .2, { p: .3, out: mus, lp: 600 }); tone(hz(h[0] + 7), t + E * 6, .18, { p: .22, out: mus, lp: 600 });
        for (const i of [1, 3, 5, 7]) for (const k of [1, 2, 3]) pluck(h[k], t + i * E, .042, .1); m.forEach((n, i) => { if (n) { pluck(n, t + i * E, .13, .28); if (two) tone(hz(n - 12), t + i * E, .2, { p: .05, type: 'square', lp: 1300, out: mus }); } });
      } else if (song.kind === 'shish') { // شش‌وهشت با تنبک و سنتور
        const dom = (d, p) => { tone(150, t + d * E, .16, { to: 62, p, type: 'sine', out: mus }); noise(t + d * E, .03, { f: 420, p: p * .5, out: mus }); }, bak = (d, p) => { noise(t + d * E, .035, { f: 2400, q: 1.6, p, out: mus }); tone(520, t + d * E, .03, { p: p * .5, type: 'triangle', out: mus }); }; dom(0, .3); bak(2, .1); bak(3, .16); bak(5, .1); if (two) bak(4, .05);
        tone(hz(h[0]), t, .34, { p: .17, out: mus, lp: 520 }); tone(hz(h[0] + 7), t + E * 3, .28, { p: .12, out: mus, lp: 520 }); [[2, 1], [3, 2], [5, 3]].forEach(([d, k]) => pluck(h[k], t + d * E, .036, .14)); m.forEach((n, i) => { if (n) { pluck(n, t + i * E, .12, .34); pluck(n, t + i * E + .055, .045, .2); } });
        next += E * 6; bar++; continue;
      } else { // جعبه‌ی موسیقی
        tone(hz(h[0]), t, .5, { p: .2, out: mus, lp: 520 }); tone(hz(h[0] + (c === 'Bb' ? 7 : 7)), t + E * 4, .4, { p: .13, out: mus, lp: 520 }); [1, 2, 3, 2].forEach((k, i) => pluck(h[k], t + (i * 2 + 1) * E, .036, .16)); m.forEach((n, i) => { if (n) box(n, t + i * E, .12, .7); }); if (two) for (const i of [2, 6]) noise(t + i * E, .04, { f: 6200, p: .022, out: mus });
      }
      next += E * 8; bar++;
    }
  }
  const every = (ms, f) => { const id = setInterval(() => { if (ac && ac.state === 'running') f(now() + .02); }, ms); return () => clearInterval(id); }, all = (...L) => () => L.forEach(f => f());
  const AMB = {
    sea: g => { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), v = ac.createGain(), l = ac.createOscillator(), d = ac.createGain(); s.buffer = nbuf; s.loop = true; b.type = 'lowpass'; b.frequency.value = 620; v.gain.value = .2; l.frequency.value = .16; d.gain.value = .13; l.connect(d); d.connect(v.gain); s.connect(b); b.connect(v); v.connect(g); s.start(); l.start(); return all(() => { s.stop(); l.stop(); }, every(5200, t => { for (let i = 0; i < 3; i++) tone(1500 + i * 60, t + i * .22, .16, { to: 1050, p: .022, type: 'sawtooth', lp: 2400, out: g, a: .03 }); })); },
    birds: g => all(hiss(900, .4, .03)(g), every(1700, t => { const f = 2600 + Math.random() * 1600; for (let i = 0, n = 2 + floor(Math.random() * 4); i < n; i++) tone(f, t + i * .11, .07, { to: f * (1.1 + Math.random() * .3), p: .035, type: 'sine', out: g }); })),
    hall: g => all(hiss(420, .5, .06)(g), every(9000, t => { [79, 76, 72].forEach((n, i) => tone(hz(n), t + i * .32, .7, { p: .06, type: 'sine', out: g })); })),
    drip: g => every(1900, t => { tone(1500, t, .05, { to: 620, p: .06, type: 'sine', out: g }); tone(1900, t + .09, .04, { to: 900, p: .03, type: 'sine', out: g }); }),
    city: g => all(hiss(210, .5, .12)(g), every(6400, t => { const f = 380 + Math.random() * 120; for (const k of [1, 1.26]) tone(f * k, t, .22, { p: .02, type: 'sawtooth', lp: 1200, out: g, a: .03 }); })),
    cabin: g => all(hiss(260, .5, .2)(g), hiss(900, .5, .03)(g)),
    wind: g => { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), v = ac.createGain(), l = ac.createOscillator(), d = ac.createGain(); s.buffer = nbuf; s.loop = true; b.type = 'bandpass'; b.frequency.value = 420; b.Q.value = 1.4; v.gain.value = .16; l.frequency.value = .11; d.gain.value = 190; l.connect(d); d.connect(b.frequency); s.connect(b); b.connect(v); v.connect(g); s.start(); l.start(); return () => { s.stop(); l.stop(); }; },
    crowd: g => all(hiss(760, .4, .085)(g), hiss(1500, .7, .03)(g), every(3900, t => noise(t, .9, { f: 1200, q: .6, p: .06, a: .3, out: g }))),
    space: g => { const L = [55, 82.5, 110.6].map(f => { const o = ac.createOscillator(), q = ac.createGain(); o.type = 'sine'; o.frequency.value = f; q.gain.value = .07; o.connect(q); q.connect(g); o.start(); return o; }), e = every(3100, t => { const n = [84, 88, 91, 95][floor(Math.random() * 4)]; tone(hz(n), t, 1.2, { p: .03, type: 'sine', out: g, a: .3 }); }); return () => { L.forEach(o => o.stop()); e(); }; },
    deep: g => all(hiss(180, .6, .2)(g), every(1500, t => { for (let i = 0, n = 2 + floor(Math.random() * 4); i < n; i++) tone(300 + i * 90, t + i * .09, .08, { to: 700 + i * 120, p: .035, type: 'sine', out: g }); })),
    spooky: g => all(hiss(300, 1.6, .12)(g), every(4700, t => { tone(196, t, 1.6, { to: 175, p: .05, type: 'sine', out: g, a: .5 }); tone(208, t + .1, 1.5, { to: 185, p: .035, type: 'sine', out: g, a: .5 }); })),
    night: g => all(hiss(300, .5, .03)(g), every(720, t => { for (let i = 0; i < 4; i++) tone(4300, t + i * .045, .03, { p: .013, type: 'sine', out: g }); })),
    kids: g => all(hiss(1200, .5, .022)(g), every(2600, t => { const f = 700 + Math.random() * 500; for (let i = 0; i < 4; i++) tone(f * (1 + .2 * sin(i * 2)), t + i * .13, .1, { to: f * 1.25, p: .014, type: 'sawtooth', lp: 1900, out: g }); })),
  };
  const S = {
    init, load, at(r) { here = r; }, get ac() { return ac; }, get muted() { return muted; }, get way() { return way; },
    ready: room => !!buf[room],
    /* فقط صدای همین چند جا در حافظه بماند */
    keep(ids) { want.clear(); for (const r of ['omumi', ...ids]) want.add(r); for (const r of Object.keys(asked)) if (!want.has(r)) { delete buf[r]; asked[r] = null; for (const k of [...pace.keys()]) if (k.startsWith(r)) pace.delete(k); } },
    /* خاموش و روشن کردنِ بلندگو، روی آیفون موتور صدا را هم از نو می‌سازد */
    mute(v) { const was = muted; muted = v; if (!ac) return; if (v) { S.hush(); ringer(false); } else if (was) { if (APPLE) sick = true; wake(true); } master.gain.setTargetAtTime(v ? 0 : .9, now(), .03); },
    /* v: درست یعنی بازی را نگه داشته، 'page' یعنی صفحه پنهان شده. touch یعنی همین حالا زیر دست بازیکن صدا زده شده و اجازه‌ی پخش داریم */
    hold(v, touch) {
      if (!held !== !v) { held = v; if (v) { left = ms(); if (tag) tag.pause(); if (still) still.pause(); } else if (said) said.t0 += ms() - left; } if (!ac) return; if (v) { ac.suspend().catch(() => {}); return; }
      if (touch) { wake(true); if (S.talking && way === 'tag' && tag && !vs) { const p = tag.play(); if (p) p.catch(() => {}); } } else if (!APPLE) ac.resume().catch(() => {}); else sick = true;
    },
    /* v بلندی نسبت به موسیقی بازی */
    music(on, sp = 1, v = 1, id) { if (id && id !== songId) { songId = id; song = SONGS[id]; bar = 0; next = 0; } else if (!song) { songId = Object.keys(SONGS)[0]; song = SONGS[songId]; } tempo = sp; vol = on ? MUS * v : 0; if (on && !playing && ac) next = max(next, now() + .1); playing = on; if (!ac || solo) return; mus.gain.cancelScheduledValues(now()); mus.gain.setTargetAtTime(vol, now(), on ? .4 : .12); },
    /* یک جمله‌ی ضبط‌شده؛ طولش به ثانیه برمی‌گردد (۰ یعنی صدا نیست). rate تندی حرف زدن، wait یعنی اگر هنوز نرسیده، تا رسید بگو */
    voice(k, rate = 1, wait = false, rm) { // rm: از کدام بسته (وقتی کلیدها در چند بسته یکی است)
      let room = rm && SEDA[rm] && SEDA[rm][k] ? rm : null; if (!room && !rm) for (const r of [here, 'omumi', ...Object.keys(SEDA)]) if (SEDA[r] && SEDA[r][k] && (!room || !buf[room] && buf[r])) room = r; if (!room) return 0; const q = SEDA[room][k], len = q[1] / rate; if (!ac) return 0; if (!buf[room]) { load(room); if (wait) later = { room, k, rate, t: ms() }; return 0; }
      S.hush(); if (muted) { said = { t0: ms(), len, x: [], sr: 1 }; return len; }
      try {
        const even = abs(rate - 1) < .02, B = even ? buf[room] : paced(room, k, q, rate), sr = B.sampleRate, off = even ? q[0] : 0, dur = even ? q[1] + .06 : B.duration, x = B.getChannelData(0).subarray(floor(off * sr), min(B.length, floor((off + dur) * sr))), t = now() + .01, back = () => { said.t0 = ms(); byAc(B, off, dur); };
        said = { t0: ms() + 20, len, x, sr }; const far = way === 'tag' && tag; if (far) { said.t0 += 60; byTag(x, sr, back); } else back(); if (playing && !solo) { mus.gain.cancelScheduledValues(t); mus.gain.setTargetAtTime(vol * .32, t, .05); mus.gain.setTargetAtTime(vol, t + len, .3); } return len + (far ? .14 : 0);
      } catch (e) { oops(e); said = null; return 0; }
    },
    hush() { later = null; if (vs) try { vs.stop(); } catch (e) {} vs = null; if (said && tag && !tag.paused) tag.pause(); said = null; },
    get level() { if (!said || muted || frozen()) return 0; const t = (ms() - said.t0) / 1000; if (t < 0 || t > said.len) return 0; const x = said.x; let m = 0; for (let i = floor(t * said.sr), e = min(x.length, i + 384); i < e; i += 3) m = max(m, abs(x[i])); return min(1, m * 2.7); }, // بلندی همین لحظه‌ی حرف، برای تکان دهان
    get pos() { return said ? ((frozen() ? left : ms()) - said.t0) / 1000 : 0; },
    get talking() { return !!said && (frozen() ? left : ms()) < said.t0 + said.len * 1000; },
    /* امتحان صدا: way راه پخش حرف‌ها؛ solo یعنی بقیه‌ی صداها ساکت */
    by(w) { way = w === 'ac' || noTag ? 'ac' : w === 'tag' ? 'tag' : APPLE ? 'tag' : 'ac'; }, other() { S.by(way === 'tag' ? 'ac' : 'tag'); S.hush(); if (ac) build(); },
    solo(v) { solo = v; S.hush(); if (!ac) return; if (v) wake(); else if (held) ac.suspend().catch(() => {}); fx.gain.setTargetAtTime(v ? 0 : EFF, now(), .03); mus.gain.cancelScheduledValues(now()); mus.gain.setTargetAtTime(v ? 0 : vol, now(), .05); },
    /* اگر باز هم صدا نبود، همین یک خط می‌گوید گیر کجاست */
    get code() { let as = '-'; try { if (navigator.audioSession) as = navigator.audioSession.type; } catch (e) {} return [way, ac ? ac.state.slice(0, 3) + round(ac.sampleRate / 1000) : 'none', 'c' + (ac && !sick ? 1 : 0), 's' + (still ? +!still.paused : '-'), 't' + (tag ? 1 : 0) + (noBlob ? 'd' : ''), 'as:' + as, 'v' + Object.keys(buf).length, ...bad].join(' '); },
    /* همه‌ی صداهای پیوسته قطع */
    quiet() { for (const k of Object.keys(loops)) if (!k.startsWith('amb')) loop(k, false); },
    /* صدای محیط هر جا: sea دریا، birds پرنده و باد، hall سالن، drip حموم، kids بچه‌ها */
    amb(k) { for (const q in AMB) if (q !== k) loop('amb' + q, false); if (!k || muted) return; loop('amb' + k, true, g => AMB[k](g)); },

    coin: go(t => { const f = 1 + Math.random() * .05; tone(1976 * f, t, .07, { p: .13, type: 'square', lp: 5200 }); tone(2637 * f, t + .045, .22, { p: .12, type: 'square', lp: 5200 }); }),
    fine: go(t => { [1568, 1318, 1046, 784].forEach((f, i) => tone(f, t + i * .07, .1, { p: .14, type: 'square', lp: 3000 })); noise(t + .1, .2, { f: 5200, q: 2, p: .14 }); }),
    buy: go(t => { noise(t, .05, { f: 3000, p: .5 }); tone(1318, t + .06, .1, { p: .2 }); for (const [d, n] of [[.12, 84], [.2, 88], [.28, 91], [.38, 96]]) tone(hz(n), t + d, .35, { p: .17 }); noise(t + .14, .3, { f: 6500, q: 3, p: .2 }); }),
    tapUi: go(t => { tone(620, t, .05, { to: 880, p: .16 }); }),
    click: go(t => { noise(t, .02, { f: 3200, p: .4 }); tone(900, t, .03, { p: .15 }); }),
    pop: go(t => { tone(380, t, .07, { to: 900, p: .16, type: 'sine' }); }),
    pop2: go((t, k = 0) => { const f = 1 + k * .08; tone(300 * f, t, .06, { to: 900 * f, p: .3, type: 'sine' }); noise(t, .025, { f: 2200, p: .3 }); }),
    bad: go(t => { tone(220, t, .22, { to: 150, p: .3, type: 'sawtooth', lp: 900 }); tone(208, t + .2, .32, { to: 120, p: .3, type: 'sawtooth', lp: 900 }); }),
    ding: go((t, k = 0) => { const n = 76 + [0, 2, 4, 7, 9, 12][min(5, k)]; tone(hz(n), t, .22, { p: .26 }); tone(hz(n + 7), t + .07, .3, { p: .22 }); }),
    gold: go(t => [76, 81, 85, 88].forEach((n, i) => tone(hz(n), t + i * .06, .35, { p: .2 }))),
    tick: go((t, hi) => { tone(hi ? 1300 : 1000, t, .035, { p: .16, type: 'square', lp: 2600 }); }),
    record: go(t => [67, 72, 76, 79, 76, 79, 84].forEach((n, i) => tone(hz(n), t + i * .1, .45, { p: .22 }))),
    stamp: go(t => { tone(130, t, .12, { to: 60, p: .8, type: 'sine' }); noise(t, .05, { f: 900, p: .5 }); }),
    levelup: go(t => { [60, 64, 67, 72].forEach((n, i) => tone(hz(n), t + i * .08, .2, { p: .22 })); }),
    boing: go(t => { tone(190, t, .09, { to: 420, p: .34, type: 'sine' }); tone(420, t + .08, .22, { to: 250, p: .2, type: 'sine' }); }),
    whoosh: go(t => noise(t, .34, { f: 500, to: 2600, q: 1.1, p: .5, a: .09 })),
    swish: go(t => { noise(t, .22, { f: 900, to: 2200, q: 1, p: .55, a: .06 }); }),
    land: go(t => { tone(170, t, .12, { to: 70, p: .5, type: 'sine' }); noise(t, .05, { f: 700, p: .28 }); }),
    twinkle: go((t, k = 0) => { [84, 88, 91, 96].forEach((n, i) => tone(hz(n + k), t + i * .06, .4, { p: .1, type: 'sine' })); }),
    tada: go(t => { [[0, 67, .1], [.11, 72, .1], [.22, 76, .12], [.36, 79, .55]].forEach(([d, n, l]) => { tone(hz(n), t + d, l, { p: .2, a: .01 }); tone(hz(n - 12), t + d, l, { p: .12, a: .01 }); tone(hz(n + 12), t + d, l * .7, { p: .07, type: 'sine' }); }); noise(t + .36, .5, { f: 7000, q: .6, p: .12 }); }),
    thud: go(t => { tone(130, t, .14, { to: 60, p: .55, type: 'sine' }); noise(t, .04, { f: 500, p: .3 }); }),
    magic: go(t => { [72, 76, 79, 84, 88, 91, 96].forEach((n, i) => tone(hz(n), t + i * .055, .4, { p: .12, type: 'sine' })); noise(t, .6, { f: 5200, to: 8500, q: 3, p: .14, a: .2 }); }),
    whistle: go(t => { for (let i = 0; i < 9; i++) tone(i % 2 ? 2700 : 2950, t + i * .035, .04, { p: .13, type: 'square', lp: 5200 }); }),
    giggle: go(t => { for (let i = 0; i < 7; i++) tone(820 + (i % 2) * 130 - i * 14, t + i * .085, .06, { to: 1040 - i * 14, p: .15, type: 'triangle', a: .008 }); }),
    splash: go(t => { noise(t, .5, { f: 1600, to: 600, q: .6, p: .6, a: .01 }); for (let i = 0; i < 5; i++) tone(500 + Math.random() * 500, t + .1 + i * .06, .07, { to: 1300, p: .1, type: 'sine' }); }),
    shutter: go(t => { noise(t, .03, { f: 3000, p: .8 }); noise(t + .09, .04, { f: 1800, p: .7 }); tone(2400, t + .1, .5, { to: 5200, p: .04, type: 'sine' }); }),
    bell: go(t => { for (let i = 0; i < 16; i++) tone(i % 2 ? 1760 : 1480, t + i * .055, .05, { p: .13, type: 'square', lp: 4200 }); }),
  };
  S.kit = { tone: (...a) => tone(...a), noise: (...a) => noise(...a), go, hz, every, all, hiss, loop, env, AMB, get ac() { return ac; }, get fx() { return fx; }, get now() { return now(); } };
  return S;
})();
