/* =====================================================================
   صدا: حرف‌های مامان از seda-*.mp3، بقیه (افکت‌ها و موسیقی) همین‌جا با WebAudio ساخته می‌شود

   آیفون دو تا دردسر دارد و این‌جا برای هر دو فکری شده:
   ۱. وقتی گوشی روی بی‌صداست WebAudio را می‌بندد ولی صدای مثلِ ویدیو را نه. پس حرف مامان با <audio> پخش می‌شود (tag)
      و یک سکوتِ تکراری (still) بقیه‌ی صداها را هم باز نگه می‌دارد.
   ۲. بعد از رفتن به یک برنامه‌ی دیگر، WebAudio می‌گوید «روشنم» ولی صدایی نمی‌دهد. پس با اولین لمسِ بعدش از نو ساخته می‌شود (sick).
   ===================================================================== */
const SFX = (() => {
  const AC = window.AudioContext || window.webkitAudioContext, OAC = window.OfflineAudioContext || window.webkitOfflineAudioContext;
  const APPLE = /Apple/.test(navigator.vendor || '') && (navigator.maxTouchPoints > 0 || /iP(hone|ad|od)/.test(navigator.userAgent + navigator.platform));
  let ac = null, dec = null, master, fx, mus, voc, nbuf, muted = false, held = false, solo = false, sick = false, playing = false, bar = 0, next = 0, tempo = 1, vol = 0, loops = {}, woke = 0;
  let way = APPLE ? 'tag' : 'ac', vs = null, said = null, later = null, left = 0; const VQ = /github\.io$/.test(location.hostname) ? '?v=' + SEDA_V : '', buf = {}, asked = {}, want = new Set(['omumi', 'salam']), bad = [];
  const MUS = .58, EFF = 1.2, ms = () => performance.now(), oops = e => { const n = e && e.name || String(e); if (!bad.includes(n) && bad.length < 5) bad.push(n); };

  /* ---- رسیدن صداها: هر جا یک بسته. اگر نرسید یا گیر کرد، خودش چند بار دیگر می‌خواهد ---- */
  const decodeBy = (c, b) => new Promise((ok, no) => { const p = c.decodeAudioData(b, ok, no); if (p && p.catch) p.catch(no); });
  async function decode(b) { const k = b.slice(0); try { return await decodeBy(dec || (dec = new OAC(1, 1, 48000)), b); } catch (e) { oops(e); if (!ac) throw e; return decodeBy(ac, k); } } // بدون لمس هم باز می‌شود
  function load(room, n = 0) {
    want.add(room); if (asked[room]) return asked[room]; const ctl = window.AbortController ? new AbortController() : null, stop = setTimeout(() => ctl && ctl.abort(), 60000);
    const p = asked[room] = fetch('seda-' + room + '.mp3' + VQ, ctl ? { signal: ctl.signal } : {}).then(r => { if (!r.ok) throw { name: 'H' + r.status }; return r.arrayBuffer(); }).then(decode).then(b => { clearTimeout(stop); if (asked[room] === p) arrived(room, b); }, e => { clearTimeout(stop); oops(e); if (asked[room] !== p) return; asked[room] = null; if (n < 6) setTimeout(() => { if (want.has(room) && !asked[room]) load(room, n + 1); }, 600 * 2 ** n); });
    return p;
  }
  function arrived(room, b) { buf[room] = b; const l = later; if (l && l.room === room) { later = null; if (ms() - l.t < 9000) S.voice(l.k, l.rate); } } // اسمی که بازیکن منتظرش بود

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
    if (APPLE && !still) { still = player(nothing()); still.loop = true; try { navigator.mediaSession.metadata = new MediaMetadata({ title: 'مامان انگلیسی شده' }); } catch (e) {} }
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

  /* ---- موسیقی: پیتزیکاتوی شیطون، ۲/۴ ---- */
  const CH = { C: [36, 43, 60, 64, 67], G: [31, 38, 59, 62, 65], F: [41, 36, 60, 65, 69], D: [38, 33, 60, 62, 66], A: [33, 40, 60, 64, 69] };
  const SONG = [ // آکورد و ملودی چهارتایی (۰ یعنی سکوت)
    ['C', 76, 0, 79, 0], ['C', 76, 77, 78, 79], ['G', 83, 0, 81, 79], ['G', 77, 0, 74, 0], ['G', 74, 77, 81, 0], ['G', 83, 81, 77, 74], ['C', 76, 0, 72, 0], ['C', 67, 0, 0, 70],
    ['F', 81, 0, 84, 0], ['F', 81, 79, 77, 0], ['C', 79, 0, 76, 0], ['A', 72, 74, 75, 76], ['D', 78, 0, 81, 0], ['G', 79, 77, 74, 71], ['C', 72, 0, 76, 79], ['C', 84, 0, 0, 0]];
  const pluck = (n, t, p, d = .22) => { tone(hz(n), t, d, { p, out: mus }); tone(hz(n + 12), t, d * .5, { p: p * .35, type: 'sine', out: mus }); };
  function tick() {
    pulse(); if (ac.state !== 'running' || !playing || frozen()) return; if (next < now() - .4) next = now() + .1; const E = .235 / tempo;
    while (next < now() + .3) {
      const [c, ...m] = SONG[bar % 16], h = CH[c], t = next, two = bar % 32 >= 16;
      tone(hz(h[0] + 12), t, .2, { p: .3, out: mus, lp: 700 }); tone(hz(h[1] + 12), t + E * 2, .2, { p: .26, out: mus, lp: 700 }); for (const k of [2, 3, 4]) { pluck(h[k], t + E, .05, .1); pluck(h[k], t + E * 3, .05, .1); }
      m.forEach((n, i) => { if (!n) return; const T = t + i * E; pluck(n, T, .15); if (two) tone(hz(n - 12), T, .16, { p: .09, type: 'square', lp: 1300, out: mus }); });
      noise(t + E, .03, { f: 5200, p: .035, out: mus }); noise(t + E * 3, .03, { f: 5200, p: .035, out: mus }); next += E * 4; bar++;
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
  try { const t = atob(SALAM), u = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) u[i] = t.charCodeAt(i); asked.salam = decode(u.buffer).then(b => arrived('salam', b), oops); } catch (e) { oops(e); }
  const S = {
    init, load, at(r) { here = r; }, get ac() { return ac; }, get muted() { return muted; }, get way() { return way; },
    ready: room => !!buf[room],
    /* فقط صدای همین چند جا در حافظه بماند */
    keep(ids) { want.clear(); for (const r of ['omumi', 'salam', ...ids]) want.add(r); for (const r of Object.keys(asked)) if (!want.has(r)) { delete buf[r]; asked[r] = null; for (const k of [...pace.keys()]) if (k.startsWith(r)) pace.delete(k); } },
    /* خاموش و روشن کردنِ بلندگو، روی آیفون موتور صدا را هم از نو می‌سازد */
    mute(v) { const was = muted; muted = v; if (!ac) return; if (v) { S.hush(); ringer(false); } else if (was) { if (APPLE) sick = true; wake(true); } master.gain.setTargetAtTime(v ? 0 : .9, now(), .03); },
    /* v: درست یعنی بازی را نگه داشته، 'page' یعنی صفحه پنهان شده. touch یعنی همین حالا زیر دست بازیکن صدا زده شده و اجازه‌ی پخش داریم */
    hold(v, touch) {
      if (!held !== !v) { held = v; if (v) { left = ms(); if (tag) tag.pause(); if (still) still.pause(); } else if (said) said.t0 += ms() - left; } if (!ac) return; if (v) { ac.suspend().catch(() => {}); return; }
      if (touch) { wake(true); if (S.talking && way === 'tag' && tag && !vs) { const p = tag.play(); if (p) p.catch(() => {}); } } else if (!APPLE) ac.resume().catch(() => {}); else sick = true;
    },
    /* v بلندی نسبت به موسیقی بازی */
    music(on, sp = 1, v = 1) { tempo = sp; vol = on ? MUS * v : 0; if (on && !playing && ac) next = max(next, now() + .1); playing = on; if (!ac || solo) return; mus.gain.cancelScheduledValues(now()); mus.gain.setTargetAtTime(vol, now(), on ? .4 : .12); },
    /* یک جمله‌ی ضبط‌شده؛ طولش به ثانیه برمی‌گردد (۰ یعنی صدا نیست). rate تندی حرف زدن، wait یعنی اگر هنوز نرسیده، تا رسید بگو */
    voice(k, rate = 1, wait = false) {
      let room = null; for (const r of [here, 'omumi', ...Object.keys(SEDA)]) if (SEDA[r] && SEDA[r][k] && (!room || !buf[room] && buf[r])) room = r; if (!room) return 0; const q = SEDA[room][k], len = q[1] / rate; if (!ac) return 0; if (!buf[room]) { load(room); if (wait) later = { room, k, rate, t: ms() }; return 0; }
      S.hush(); if (muted) { said = { t0: ms(), len, x: [], sr: 1 }; return len; }
      try {
        const even = abs(rate - 1) < .02, B = even ? buf[room] : paced(room, k, q, rate), sr = B.sampleRate, off = even ? q[0] : 0, dur = even ? q[1] + .06 : B.duration, x = B.getChannelData(0).subarray(floor(off * sr), min(B.length, floor((off + dur) * sr))), t = now() + .01, back = () => { said.t0 = ms(); byAc(B, off, dur); };
        said = { t0: ms() + 20, len, x, sr }; const far = way === 'tag' && tag; if (far) { said.t0 += 60; byTag(x, sr, back); } else back(); if (playing && !solo) { mus.gain.cancelScheduledValues(t); mus.gain.setTargetAtTime(vol * .32, t, .05); mus.gain.setTargetAtTime(vol, t + len, .3); } return len + (far ? .14 : 0);
      } catch (e) { oops(e); said = null; return 0; }
    },
    hush() { later = null; if (vs) try { vs.stop(); } catch (e) {} vs = null; if (said && tag && !tag.paused) tag.pause(); said = null; },
    get level() { if (!said || muted || frozen()) return 0; const t = (ms() - said.t0) / 1000; if (t < 0 || t > said.len) return 0; const x = said.x; let m = 0; for (let i = floor(t * said.sr), e = min(x.length, i + 384); i < e; i += 3) m = max(m, abs(x[i])); return min(1, m * 2.7); }, // بلندی همین لحظه‌ی حرف، برای تکان دهان
    get talking() { return !!said && (frozen() ? left : ms()) < said.t0 + said.len * 1000; },
    /* امتحان صدا: way راه پخش حرف‌ها؛ solo یعنی بقیه‌ی صداها ساکت */
    by(w) { way = w === 'ac' || noTag ? 'ac' : w === 'tag' ? 'tag' : APPLE ? 'tag' : 'ac'; }, other() { S.by(way === 'tag' ? 'ac' : 'tag'); S.hush(); if (ac) build(); },
    solo(v) { solo = v; S.hush(); if (!ac) return; if (v) wake(); else if (held) ac.suspend().catch(() => {}); fx.gain.setTargetAtTime(v ? 0 : EFF, now(), .03); mus.gain.cancelScheduledValues(now()); mus.gain.setTargetAtTime(v ? 0 : vol, now(), .05); },
    /* اگر باز هم صدا نبود، همین یک خط می‌گوید گیر کجاست */
    get code() { let as = '-'; try { if (navigator.audioSession) as = navigator.audioSession.type; } catch (e) {} return [way, ac ? ac.state.slice(0, 3) + round(ac.sampleRate / 1000) : 'none', 'c' + (ac && !sick ? 1 : 0), 's' + (still ? +!still.paused : '-'), 't' + (tag ? 1 : 0) + (noBlob ? 'd' : ''), 'as:' + as, 'v' + Object.keys(buf).length, ...bad].join(' '); },
    hello() { S.voice('hello'); },
    /* همه‌ی صداهای پیوسته قطع */
    quiet() { for (const k of Object.keys(loops)) if (!k.startsWith('amb')) loop(k, false); },
    /* صدای محیط هر جا: sea دریا، birds پرنده و باد، hall سالن، drip حموم، kids بچه‌ها */
    amb(k) { for (const q in AMB) if (q !== k) loop('amb' + q, false); if (!k || muted) return; loop('amb' + k, true, g => AMB[k](g)); },

    coin: go(t => { const f = 1 + Math.random() * .05; tone(1976 * f, t, .07, { p: .13, type: 'square', lp: 5200 }); tone(2637 * f, t + .045, .22, { p: .12, type: 'square', lp: 5200 }); }),
    fine: go(t => { [1568, 1318, 1046, 784].forEach((f, i) => tone(f, t + i * .07, .1, { p: .14, type: 'square', lp: 3000 })); noise(t + .1, .2, { f: 5200, q: 2, p: .14 }); }),
    buy: go(t => { noise(t, .05, { f: 3000, p: .5 }); tone(1318, t + .06, .1, { p: .2 }); for (const [d, n] of [[.12, 84], [.2, 88], [.28, 91], [.38, 96]]) tone(hz(n), t + d, .35, { p: .17 }); noise(t + .14, .3, { f: 6500, q: 3, p: .2 }); }),
    splat: go(t => { noise(t, .16, { f: 700, to: 260, q: .7, p: 1.1 }); tone(260, t, .16, { to: 70, p: .6, type: 'sine' }); for (let i = 0; i < 4; i++) tone(500 + Math.random() * 500, t + .12 + i * .07, .05, { to: 220, p: .16, type: 'sine' }); }),
    hum(v) { loop('hum', v && !muted, g => { const a = hiss(240, 1.2, .16)(g), o = ac.createOscillator(), q = ac.createGain(); o.type = 'triangle'; o.frequency.value = 96; q.gain.value = .05; o.connect(q); q.connect(g); o.start(); return () => { a(); o.stop(); }; }); }, clang2: go(t => { tone(1400, t, .25, { p: .16, type: 'sine' }); tone(2100, t + .02, .2, { p: .1, type: 'sine' }); noise(t, .05, { f: 900, p: .4 }); }), dingdong: go(t => { for (const [d, f] of [[0, 2093], [.0, 4186], [.22, 2093]]) tone(f, t + d, .9, { p: .18, type: 'sine' }); }),
    flush: go(t => { noise(t, 1.5, { f: 900, to: 260, q: .7, p: .5, a: .12 }); tone(300, t + .1, 1.1, { to: 90, p: .15, type: 'sine', a: .1 }); for (let i = 0; i < 5; i++) tone(260 - i * 20, t + 1.05 + i * .1, .08, { to: 120, p: .25, type: 'sine' }); }),
    plop: go(t => { tone(420, t, .1, { to: 130, p: .5, type: 'sine' }); tone(700, t + .09, .1, { to: 1500, p: .16, type: 'sine' }); noise(t, .3, { f: 1500, to: 700, q: .7, p: .5 }); }), pow: go(t => { noise(t, .07, { f: 1800, q: .4, p: 1.3 }); tone(300, t, .09, { to: 60, p: .7, type: 'sine' }); }),
    clang: go(t => { noise(t, .05, { f: 2600, q: .6, p: .8 }); for (const [f, p, d] of [[523, .32, 1], [1187, .24, .8], [1873, .18, .6], [2790, .12, .4]]) tone(f, t, d, { p, type: 'sine' }); }),
    click: go(t => { noise(t, .02, { f: 3200, p: .4 }); tone(900, t, .03, { p: .15 }); }),
    tapUi: go(t => { tone(620, t, .05, { to: 880, p: .16 }); }),
    peek: go(t => { tone(880, t, .06, { p: .1, type: 'sine' }); }),
    lift: go(t => { tone(420, t, .09, { to: 700, p: .18, type: 'sine' }); }),
    drop: go(t => { tone(300, t, .1, { to: 160, p: .25, type: 'sine' }); noise(t, .04, { f: 600, p: .2 }); }),
    fridgeOpen: go(t => { noise(t, .09, { f: 420, p: .7 }); tone(150, t, .12, { to: 90, p: .3, type: 'sine' }); tone(1400, t + .07, .3, { p: .04, type: 'sine' }); }),
    fridgeShut: go(t => { tone(110, t, .16, { to: 50, p: .7, type: 'sine' }); noise(t, .07, { f: 500, p: .5 }); }),
    winOpen: go(t => { tone(520, t, .18, { to: 760, p: .12, type: 'sawtooth', lp: 1500 }); noise(t + .1, .9, { f: 600, to: 1500, q: .7, p: .4, a: .25 }); for (const [d, f] of [[.5, 2600], [.62, 3100], [.8, 2800]]) tone(f, t + d, .08, { to: f * 1.25, p: .09, type: 'sine' }); }),
    winShut: go(t => { tone(700, t, .14, { to: 480, p: .07, type: 'sawtooth', lp: 1500 }); noise(t + .28, .06, { f: 900, p: .6 }); tone(160, t + .28, .1, { to: 90, p: .4, type: 'sine' }); }),
    tapOn: go(t => { tone(900, t, .1, { to: 1300, p: .14, type: 'square', lp: 2200 }); }), tapOff: go(t => { tone(1300, t, .1, { to: 850, p: .14, type: 'square', lp: 2200 }); for (const d of [.35, .7]) tone(1500, t + d, .06, { to: 700, p: .12, type: 'sine' }); }),
    water(v) { loop('water', v && !muted, g => { const a = hiss(2600, .5, .11)(g), b = hiss(700, .7, .1)(g); return () => { a(); b(); }; }); },
    wash: go(t => { noise(t, .9, { f: 2400, q: .6, p: .3, a: .05 }); for (let i = 0; i < 7; i++) tone(500 + Math.random() * 900, t + .1 + i * .11, .07, { to: 1100 + Math.random() * 900, p: .1, type: 'sine' }); }),
    drawer: go(t => { noise(t, .22, { f: 500, to: 900, q: .8, p: 1, a: .03 }); }), clink: go(t => { for (const [d, f] of [[0, 3100], [.05, 4200], [.12, 3600]]) tone(f, t + d, .16, { p: .17, type: 'sine' }); }),
    thud: go(t => { tone(130, t, .14, { to: 60, p: .55, type: 'sine' }); noise(t, .04, { f: 500, p: .3 }); }), squeak: go(t => { tone(800, t, .14, { to: 1500, p: .07, type: 'sawtooth', lp: 2500 }); }),
    bin: go(t => { noise(t, .12, { f: 700, q: 2, p: .5 }); tone(200, t, .12, { to: 110, p: .35 }); noise(t + .22, .06, { f: 1500, q: 2, p: .4 }); tone(420, t + .22, .14, { p: .12 }); }),
    curtain: go(t => { noise(t, .42, { f: 2400, to: 1200, q: 1.2, p: .45, a: .08 }); for (let i = 0; i < 6; i++) tone(2400 + i * 120, t + i * .06, .03, { p: .03, type: 'sine' }); }),
    ignite: go(t => { for (let i = 0; i < 2; i++) { noise(t + i * .1, .02, { f: 4200, q: 3, p: .5 }); tone(1500, t + i * .1, .02, { p: .08, type: 'square' }); } noise(t + .24, .7, { f: 260, to: 900, q: .6, p: .9, a: .06 }); }), off: go(t => { noise(t, .03, { f: 1800, p: .5 }); tone(240, t, .09, { to: 120, p: .3 }); }),
    tvOn: go(t => { noise(t, .02, { f: 2600, p: .5 }); tone(6000, t, .18, { to: 9000, p: .03, type: 'sine' }); }),
    tv(v) { loop('tv', v && !muted, g => { let i = 0; const M = [72, 76, 79, 76, 77, 74, 71, 74], id = setInterval(() => { if (!ac || ac.state !== 'running') return; tone(hz(M[i++ % 8]), now() + .02, .1, { p: .07, type: 'square', lp: 1800, out: g }); }, 210); return () => clearInterval(id); }); },
    beat(v) { loop('beat', v && !muted, g => { let i = 0; const M = [69, 0, 72, 69, 76, 0, 74, 72, 69, 0, 72, 69, 67, 64, 67, 0]; return every(180, t => { const k = i++ % 16; if (k % 4 === 0) tone(120, t, .12, { to: 45, p: .19, type: 'sine', out: g }); if (k % 4 === 2) noise(t, .05, { f: 5200, p: .06, out: g }); if (M[k]) tone(hz(M[k]), t, .13, { p: .045, type: 'square', lp: 2200, out: g }); if (k % 2 === 0) tone(hz(k < 8 ? 45 : 43), t, .12, { p: .075, type: 'sawtooth', lp: 500, out: g }); }); }); },
    pick: go(t => { noise(t, .04, { f: 1500, p: .4 }); tone(700, t, .05, { p: .1 }); }), pouf: go(t => { noise(t, .28, { f: 420, to: 180, q: .6, p: 1.1, a: .02 }); }), swish: go(t => { noise(t, .22, { f: 900, to: 2200, q: 1, p: .55, a: .06 }); }),
    creak: go(t => { for (let i = 0; i < 7; i++) tone(210 + i * 26 + Math.random() * 20, t + i * .05, .05, { p: .13, type: 'sawtooth', lp: 1300 }); }), slam: go(t => { noise(t, .12, { f: 500, p: .75 }); tone(95, t, .26, { to: 42, p: .65, type: 'sine' }); }),
    zip: go(t => { noise(t, .2, { f: 1800, to: 4200, q: 4, p: .9, a: .02 }); }),
    whoosh: go(t => noise(t, .4, { f: 400, to: 2600, q: 1.4, p: .6, a: .12 })), smack: go(t => { noise(t, .11, { f: 1800, q: .6, p: .95 }); noise(t + .004, .05, { f: 5200, q: .5, p: .55 }); tone(180, t, .22, { to: 60, p: .6, type: 'sine' }); }),
    slide: go(t => { tone(1500, t, .5, { to: 500, p: .13, type: 'sawtooth', lp: 1900, a: .05 }); }), big: go(t => { tone(90, t, .7, { to: 28, p: .6, type: 'sine' }); noise(t, .5, { f: 220, q: .5, p: .7 }); noise(t, .08, { f: 2600, q: .5, p: .6 }); }),
    meow: go(t => { tone(620, t, .16, { to: 980, p: .24, type: 'sawtooth', lp: 2200, a: .04 }); tone(980, t + .16, .28, { to: 520, p: .24, type: 'sawtooth', lp: 2000, a: .02 }); }), purr: go(t => { for (let i = 0; i < 9; i++) noise(t + i * .055, .04, { f: 200, q: 1.4, p: 1.3 }); }),
    ding: go((t, k = 0) => { const n = 76 + [0, 2, 4, 7, 9, 12][min(5, k)]; tone(hz(n), t, .22, { p: .26 }); tone(hz(n + 7), t + .07, .3, { p: .22 }); }), gold: go(t => [76, 81, 85, 88].forEach((n, i) => tone(hz(n), t + i * .06, .35, { p: .2 }))),
    pop: go(t => { tone(380, t, .07, { to: 900, p: .16, type: 'sine' }); }), bad: go(t => { tone(220, t, .22, { to: 150, p: .3, type: 'sawtooth', lp: 900 }); tone(208, t + .2, .32, { to: 120, p: .3, type: 'sawtooth', lp: 900 }); }),
    crunch: go(t => { for (let i = 0; i < 4; i++) noise(t + i * .15, .07, { f: 1500 + Math.random() * 900, q: 1.5, p: .8 }); }), sip: go(t => { noise(t, .4, { f: 900, to: 2400, q: 5, p: .4, a: .1 }); tone(300, t + .5, .1, { to: 200, p: .15, type: 'sine' }); }),
    tick: go((t, hi) => { tone(hi ? 1300 : 1000, t, .035, { p: .16, type: 'square', lp: 2600 }); }), knock: go(t => { for (const d of [0, .17, .34]) { noise(t + d, .04, { f: 500, p: .9 }); tone(150, t + d, .07, { to: 90, p: .6, type: 'sine' }); } }),
    bell: go(t => { for (let i = 0; i < 16; i++) tone(i % 2 ? 1760 : 1480, t + i * .055, .05, { p: .13, type: 'square', lp: 4200 }); }), phone: go(t => { for (let i = 0; i < 18; i++) tone(i % 2 ? 1100 : 1320, t + i * .05, .05, { p: .14 }); }),
    level: go(t => { [60, 64, 67, 72].forEach((n, i) => tone(hz(n), t + i * .08, .2, { p: .22 })); }), life: go(t => { [72, 76, 79, 84, 88].forEach((n, i) => tone(hz(n), t + i * .07, .3, { p: .2, type: 'sine' })); }), record: go(t => [67, 72, 76, 79, 76, 79, 84].forEach((n, i) => tone(hz(n), t + i * .1, .45, { p: .22 }))), stamp: go(t => { tone(130, t, .12, { to: 60, p: .8, type: 'sine' }); noise(t, .05, { f: 900, p: .5 }); }),
    snore: go(t => { noise(t, .9, { f: 210, to: 330, q: 3, p: .9, a: .45 }); tone(1100, t + 1.15, .5, { to: 700, p: .035, type: 'sine', a: .1 }); }),
    /* حیوون‌ها */
    woof: go(t => { for (const d of [0, .2]) { tone(420, t + d, .1, { to: 190, p: .4, type: 'sawtooth', lp: 1200 }); noise(t + d, .07, { f: 700, p: .35 }); } }), donkey: go(t => { for (const d of [0, .52]) { tone(700, t + d, .2, { to: 950, p: .16, type: 'sawtooth', lp: 2200, a: .04 }); tone(420, t + d + .22, .26, { to: 260, p: .22, type: 'sawtooth', lp: 1300 }); } }), moo: go(t => { tone(170, t, .85, { to: 128, p: .4, type: 'sawtooth', lp: 620, a: .12 }); }), roar: go(t => { tone(120, t, .8, { to: 66, p: .4, type: 'sawtooth', lp: 520, a: .1 }); noise(t, .8, { f: 300, to: 160, q: .7, p: .9, a: .12 }); }), growl: go(t => { tone(105, t, .5, { to: 70, p: .32, type: 'sawtooth', lp: 420, a: .06 }); noise(t, .5, { f: 240, q: .8, p: .5, a: .06 }); }),
    ape: go(t => { [420, 420, 760, 820, 760].forEach((f, i) => tone(f, t + i * .13, .1, { to: f * 1.25, p: .2, type: 'sawtooth', lp: 1700, a: .02 })); }), elephant: go(t => { tone(480, t, .25, { to: 940, p: .16, type: 'sawtooth', lp: 2700, a: .04 }); tone(940, t + .25, .45, { to: 700, p: .16, type: 'sawtooth', lp: 2700, a: .01 }); }), cluck: go(t => { for (const [d, f] of [[0, 760], [.12, 760], [.24, 800], [.38, 1250]]) tone(f, t + d, .09, { to: f * .7, p: .18, type: 'sawtooth', lp: 2300 }); }), seal: go(t => { for (const d of [0, .22, .44]) tone(330, t + d, .13, { to: 240, p: .28, type: 'sawtooth', lp: 1500 }); }), squeal: go(t => { for (let i = 0; i < 4; i++) tone(2100, t + i * .08, .05, { to: 2900, p: .09, type: 'sine' }); }), parrot: go(t => { [900, 1300, 1050].forEach((f, i) => tone(f, t + i * .13, .11, { to: f * 1.3, p: .13, type: 'sawtooth', lp: 3600 })); }), coo: go(t => { for (const d of [0, .3]) tone(330, t + d, .22, { to: 280, p: .2, type: 'sine', a: .05 }); }),
    motorUp: go(t => { tone(70, t, .8, { to: 130, p: .2, type: 'sawtooth', lp: 700, a: .05 }); noise(t, .8, { f: 500, q: .8, p: .25, a: .05 }); }), motorDown: go(t => { tone(130, t, .8, { to: 66, p: .2, type: 'sawtooth', lp: 700, a: .05 }); noise(t + .7, .1, { f: 600, p: .5 }); }),
    /* ساز و بوق و سر و صدا */
    drum: go(t => { tone(150, t, .3, { to: 55, p: .9, type: 'sine' }); noise(t, .06, { f: 900, p: .4 }); }), kit: go(t => { [0, .16, .24, .4, .48, .56, .64].forEach((d, i) => { if (i % 3 === 0) tone(120, t + d, .14, { to: 48, p: .7, type: 'sine' }); else noise(t + d, .09, { f: i % 2 ? 1900 : 700, q: .7, p: .7 }); }); noise(t + .8, .7, { f: 6500, q: .6, p: .4 }); tone(110, t + .8, .2, { to: 45, p: .7, type: 'sine' }); }), piano: go(t => { [60, 64, 67, 72, 76, 72, 79].forEach((n, i) => { tone(hz(n), t + i * .11, .5, { p: .2 }); tone(hz(n) * 2, t + i * .11, .25, { p: .06, type: 'sine' }); }); }),
    toot: go(t => { for (const [d, l] of [[0, .16], [.22, .34]]) for (const f of [698, 880]) tone(f, t + d, l, { p: .13, type: 'square', lp: 2200, a: .02 }); }), honk: go(t => { for (const d of [0, .2]) for (const f of [392, 494]) tone(f, t + d, d ? .34 : .12, { p: .2, type: 'sawtooth', lp: 1700, a: .01 }); }), trainhorn: go(t => { for (const [d, l] of [[0, .3], [.42, .8]]) for (const f of [311, 370, 466]) tone(f, t + d, l, { p: .15, type: 'sawtooth', lp: 1500, a: .05 }); }), fanfare: go(t => { [[0, 67, .1], [.13, 67, .1], [.26, 72, .14], [.44, 76, .14], [.62, 79, .5]].forEach(([d, n, l]) => { tone(hz(n), t + d, l, { p: .17, type: 'sawtooth', lp: 2600, a: .02 }); tone(hz(n - 5), t + d, l, { p: .08, type: 'sawtooth', lp: 2000, a: .02 }); }); }), whistle: go(t => { for (let i = 0; i < 9; i++) tone(i % 2 ? 2700 : 2950, t + i * .035, .04, { p: .13, type: 'square', lp: 5200 }); }),
    snip: go(t => { for (let i = 0; i < 4; i++) { noise(t + i * .2, .04, { f: 5200, q: 3, p: .5 }); tone(2600, t + i * .2 + .04, .05, { p: .07, type: 'sine' }); } }), boom: go(t => { noise(t, .6, { f: 260, to: 90, q: .4, p: 1.5 }); tone(100, t, .6, { to: 26, p: .95, type: 'sine' }); noise(t, .05, { f: 2400, p: .8 }); }), cheer: go(t => { noise(t, 1.3, { f: 1300, to: 1000, q: .5, p: .4, a: .2 }); for (let i = 0; i < 10; i++) tone(600 + Math.random() * 700, t + Math.random() * .7, .25, { to: 900 + Math.random() * 500, p: .03, type: 'sawtooth', lp: 2200, a: .05 }); }), shutter: go(t => { noise(t, .03, { f: 3000, p: .8 }); noise(t + .09, .04, { f: 1800, p: .7 }); tone(2400, t + .1, .5, { to: 5200, p: .04, type: 'sine' }); }), magic: go(t => { [72, 76, 79, 84, 88, 91, 96].forEach((n, i) => tone(hz(n), t + i * .055, .4, { p: .12, type: 'sine' })); noise(t, .6, { f: 5200, to: 8500, q: 3, p: .14, a: .2 }); }), boo: go(t => { tone(420, t, .7, { to: 210, p: .26, type: 'sine', a: .12 }); tone(424, t, .7, { to: 205, p: .18, type: 'triangle', a: .12 }); }), cackle: go(t => { for (let i = 0; i < 6; i++) tone(820 - i * 45, t + i * .1, .07, { to: 600 - i * 30, p: .16, type: 'sawtooth', lp: 2600 }); }),
    blast: go(t => { noise(t, 2.2, { f: 320, to: 1500, q: .5, p: 1, a: .3 }); tone(60, t, 1.8, { to: 180, p: .4, type: 'sawtooth', lp: 400, a: .3 }); }), chain: go(t => { for (let i = 0; i < 8; i++) { noise(t + i * .07, .03, { f: 2600 + (i % 2) * 900, q: 3, p: .5 }); tone(1100 + (i % 3) * 160, t + i * .07, .05, { p: .05, type: 'square' }); } }), keysT: go(t => { for (let i = 0; i < 7; i++) noise(t + i * .07 + Math.random() * .02, .02, { f: 2800 + Math.random() * 900, p: .4 }); }), bang: go(t => { tone(110, t, .12, { to: 50, p: .7, type: 'sine' }); for (const [f, p] of [[1760, .2], [2640, .12], [3520, .07]]) tone(f, t + .2, 1.1, { p, type: 'sine' }); }), beep: go(t => { tone(1040, t, .09, { p: .16, type: 'square', lp: 3000 }); tone(1390, t + .11, .14, { p: .16, type: 'square', lp: 3000 }); }), robo: go(t => { [520, 780, 640, 980].forEach((f, i) => tone(f, t + i * .09, .07, { p: .12, type: 'square', lp: 2600 })); }),
    siren(v) { loop('siren', v && !muted, g => { const o = ac.createOscillator(), l = ac.createOscillator(), d = ac.createGain(), q = ac.createGain(); o.type = 'triangle'; o.frequency.value = 880; l.frequency.value = 1.6; d.gain.value = 260; q.gain.value = .07; l.connect(d); d.connect(o.frequency); o.connect(q); q.connect(g); o.start(); l.start(); return () => { o.stop(); l.stop(); }; }); }, motor(v) { loop('motor', v && !muted, g => { const o = ac.createOscillator(), f = ac.createBiquadFilter(), q = ac.createGain(), l = ac.createOscillator(), d = ac.createGain(), h = hiss(320, .8, .1)(g); o.type = 'sawtooth'; o.frequency.value = 58; f.type = 'lowpass'; f.frequency.value = 420; q.gain.value = .13; l.frequency.value = 11; d.gain.value = .06; l.connect(d); d.connect(q.gain); o.connect(f); f.connect(q); q.connect(g); o.start(); l.start(); return () => { o.stop(); l.stop(); h(); }; }); }, fair(v) { loop('fair', v && !muted, g => { let i = 0; const M = [72, 76, 79, 76, 74, 77, 81, 77, 71, 74, 79, 74, 72, 76, 79, 84]; return every(210, t => { const k = i++ % 16; tone(hz(M[k]), t, .15, { p: .06, type: 'square', lp: 2600, out: g }); if (k % 3 === 0) tone(hz([48, 53, 43, 48][floor(k / 4)]), t, .14, { p: .08, type: 'triangle', out: g }); }); }); },
    /* غرغرِ بامزه‌ی بابا پشت روزنامه */
    mumble: go((t, text = '') => { const n = clamp(floor(text.length / 2.6), 3, 12); for (let i = 0; i < n; i++) { const T = t + i * .085, f = 118 * (1 + .2 * sin(i * 2.3)), s = ac.createOscillator(), g = ac.createGain(); s.type = 'sawtooth'; s.frequency.setValueAtTime(f, T); s.frequency.linearRampToValueAtTime(f * .88, T + .07); env(g, T, .012, 1.5, .066); const F = pick([[420, 900], [350, 1100], [500, 800], [300, 1300]]); for (const [q, p] of [[F[0], 1], [F[1], .4]]) { const b = ac.createBiquadFilter(); b.type = 'bandpass'; b.frequency.value = q; b.Q.value = 6; const h = ac.createGain(); h.gain.value = p; s.connect(b); b.connect(h); h.connect(g); } g.connect(fx); s.start(T); s.stop(T + .1); } }),
  };
  return S;
})();
