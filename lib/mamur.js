/* =====================================================================
   مأموریتِ روزانه: هر روز سه کارِ کوچک از سه بازیِ مختلف
   هر گوشی مأموریت‌های خودش را دارد: یکی از بازی‌هایی که تازه بازی کرده، یکی از بازی‌ای که هنوز نرفته، یکی شانسی.
   همه‌چیز در همین مرورگر است (mamur-1) و به اینترنت فرستاده نمی‌شود؛ فقط وقتی هر سه تا تمام شد یک شمارنده زیاد می‌شود (khane-mamur).
   تابلویش در صفحه‌ی اول است (lib/takhte.js) و سکه هم همان‌جا داده می‌شود، تا آدم برگردد و مأموریتِ بعدی را ببیند.
   lib/kif.js باید قبل از این فایل باشد.

   بازی فقط خبر می‌دهد که چه شد؛ اگر مأموریتِ امروز نباشد هیچ اتفاقی نمی‌افتد:
   Mamur.kard('gol')        یک بار دیگر این کار شد (kard('gol', 3) یعنی سه بار)
   Mamur.ta('saniye', 31)   در همین دور تا این‌جا رسید
   Mamur.today()            مأموریتِ امروزِ همین بازی که هنوز مانده، یا خالی
   Mamur.note(نوشته)        پیامِ کوچکِ بالای صفحه. جایش را بازی با متغیرِ --mam عوض می‌کند

   مأموریتِ تازه یک خط در BANK است:
   g بازی، k همان اسمی که بازی با kard یا ta می‌فرستد، t سه اندازه (آسان، بعد از سه روز پشتِ سرِ هم، بعد از شش روز)،
   x نوشته‌اش (# جای عدد)، y نوشته وقتی عدد یک است
   ===================================================================== */
window.Mamur = (() => {
  'use strict';
  const BANK = [
    { g: 'masoud', k: 'saniye', t: [20, 30, 40], x: 'یه بار # ثانیه دووم بیار' },
    { g: 'masoud', k: 'sekke', t: [6, 10, 15], x: '# تا سکه از توی راه بردار' },
    { g: 'pasgardani', k: 'kalame', t: [8, 12, 16], x: 'معنی # تا کلمه رو بگو' },
    { g: 'pasgardani', k: 'bord', t: [1, 1, 2], x: '# تا مسابقه رو ببر', y: 'یه مسابقه رو ببر' },
    { g: 'porharf', k: 'dorost', t: [4, 6, 8], x: 'توی دکون‌ها # تا درست بگو' },
    { g: 'porharf', k: 'gap', t: [1, 2, 2], x: 'با # نفر از اهالی گپ بزن', y: 'با یکی از اهالی گپ بزن' },
    { g: 'shahr', k: 'zarbe', t: [8, 12, 16], x: '# تا کارگرِ فراری رو بزن' },
    { g: 'maman', k: 'dastur', t: [6, 8, 12], x: 'به # تا حرفِ مامان گوش کن' },
    { g: 'hoohoo', k: 'vagon', t: [8, 12, 16], x: '# تا واگنِ درست رو بگیر' },
    { g: 'panto', k: 'hads', t: [4, 6, 8], x: '# تا حدسِ درست بزن' },
    { g: 'gol', k: 'gol', t: [3, 4, 5], x: '# تا گل بزن' },
    { g: 'gol', k: 'mahar', t: [2, 3, 4], x: 'توی دروازه # تا توپ رو بگیر' },
    { g: 'dali', k: 'dali', t: [6, 9, 12], x: '# تا چیزِ قایم‌شده پیدا کن' },
    { g: 'zanjir', k: 'harf', t: [5, 8, 10], x: '# تا حرف پیدا کن' },
    { g: 'pasgardani', k: 'daftar', t: [5, 5, 8], x: 'از دفترت # تا کلمه رو بگو', go: '#daftar' }, // کلمه‌ها از lib/daftar.js؛ در هر بازی‌ای درست بگوید حساب است
  ];
  const KEY = 'mamur-1', HAR = 10, SANDOQ = [10, 15, 20, 25, 30, 40, 60]; // سکه‌ی هر مأموریت، و صندوقچه‌ی هر روزِ پشتِ سرِ هم (روزِ هفتم بیشترین، بعد از اول)
  const KID = ['dali', 'zanjir'], SADE = ['dali', 'zanjir', 'hoohoo']; // بازیِ بچه‌ها فقط برای گوشی‌ای که بچه‌ها با آن بازی می‌کنند
  const here = Kif.here, subs = new Set(), fa = Kif.fa, int = v => Number.isFinite(+v) && v > 0 ? Math.floor(v) : 0, one = a => a[Math.floor(Math.random() * a.length)], mix = a => a.map(v => [Math.random(), v]).sort((a, b) => a[0] - b[0]).map(v => v[1]);
  const roz = k => { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + k); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  const lineOf = m => BANK.find(q => q.g === m.g && q.k === m.k), text = m => { const q = lineOf(m); return m.t === 1 && q.y || q.x.replace('#', fa(m.t)); };
  let mem = null; // فقط وقتی مرورگر اجازه‌ی ذخیره ندهد
  const write = o => { const s = JSON.stringify(o); try { localStorage.setItem(KEY, s); mem = null; } catch (e) { mem = s; } };

  /* d روز، L مأموریت‌ها (g بازی، k کار، t چند تا، n تا حالا چند تا، s: ۰ مانده، ۱ انجام شد، ۲ سکه‌اش داده شد)، ch صندوقچه داده شد، st چند روز پشتِ سرِ هم، ld آخرین روزِ کامل، sw امروز یکی را عوض کرده، ow سکه‌ای که دیروز نگرفته */
  const good = L => (Array.isArray(L) ? L : []).filter(m => m && lineOf(m) && int(m.t)).slice(0, 3).map(m => ({ g: m.g, k: m.k, t: int(m.t), n: Math.min(int(m.t), int(m.n)), s: [0, 1, 2].includes(m.s) ? m.s : 0 }));
  const gift = st => SANDOQ[(Math.max(1, st) - 1) % SANDOQ.length];
  function read() {
    let o = null; try { o = JSON.parse(mem || localStorage.getItem(KEY)); } catch (e) {} if (!o || typeof o !== 'object') o = {}; const L = good(o.L), day = roz(0);
    if (o.d === day && L.length === 3) return { d: day, L, ch: o.ch ? 1 : 0, st: int(o.st), ld: String(o.ld || ''), sw: o.sw ? 1 : 0, ow: int(o.ow) };
    const un = L.filter(m => m.s === 1).length * HAR + (L.length === 3 && L.every(m => m.s) && !o.ch ? gift(int(o.st)) : 0), n = { d: day, L: [], ch: 0, st: o.ld === roz(-1) || o.ld === day ? int(o.st) : 0, ld: String(o.ld || ''), sw: 0, ow: int(o.ow) + un };
    n.L = deal(n.st, L.map(m => m.g + m.k)); write(n); return n;
  }
  const last = g => g === here ? Date.now() : Kif.last(g);
  const size = (q, st) => q.t[Math.min(2, Math.floor(st / 3))];
  function make(g, st, not) { const A = BANK.filter(q => q.g === g && q.k !== 'daftar'), q = one(A.filter(q => !not.includes(q.g + q.k))) || one(A); return { g, k: q.k, t: size(q, st), n: 0, s: 0 }; }
  function games() { const now = Date.now(), A = [...new Set(BANK.map(q => q.g))], P = A.filter(last); return P.length && P.every(g => KID.includes(g)) ? SADE : A.filter(g => !KID.includes(g) || now - last(g) < 12096e5); }
  function deal(st, not) {
    const G = mix(games()), old = G.filter(last).sort((a, b) => last(b) - last(a)), out = [], put = g => { if (g && !out.includes(g) && out.length < 3) out.push(g); };
    put(one(old.slice(0, 3))); put(G.find(g => !last(g))); G.forEach(put); const L = out.map(g => make(g, st, not));
    if (window.Daftar && !not.includes('pasgardanidaftar') && Daftar.due().length >= 8 && Math.random() < .6) { const q = BANK.find(q => q.k === 'daftar'), i = L.findIndex(m => m.g === q.g); L[i < 0 ? 2 : i] = { g: q.g, k: q.k, t: size(q, st), n: 0, s: 0 }; }
    return L;
  }

  /* ---------- خبر از بازی‌ها ---------- */
  function kard(k, n = 1, top = false) {
    try {
      const o = read(); let ch = false; for (const m of o.L) if (m.k === k && !m.s && (m.g === here || k === 'daftar')) {
        const v = Math.min(m.t, top ? Math.max(m.n, int(n)) : m.n + int(n)); if (v === m.n) continue; m.n = v; ch = true; if (v < m.t) continue; m.s = 1;
        const all = o.L.every(q => q.s); if (all && o.ld !== o.d) { o.st++; o.ld = o.d; hit(); } note(all ? 'هر سه مأموریتِ امروز انجام شد! صندوقچه‌ت توی صفحه‌ی اوله.' : `مأموریت انجام شد! ${fa(HAR)} سکه‌ت توی صفحه‌ی اوله.`, 1);
      }
      if (ch) { write(o); subs.forEach(f => f()); }
    } catch (e) {} // هیچ بازی‌ای نباید به خاطرِ مأموریت بایستد
  }
  const hit = () => { try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/khane-mamur' + (/test$/.test(location.hash) ? '-test' : ''), { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} };
  function today() { try { const m = read().L.find(m => m.g === here && !m.s); return m ? text(m) + (m.n ? ` (تا الان ${fa(m.n)})` : '') : ''; } catch (e) { return ''; } }
  /* اولین دوری که در این صفحه شروع می‌شود، مأموریتِ امروزِ همین بازی را یادش می‌اندازد؛ بازی‌ای که خودش جای بهتری برایش دارد Mamur.quiet را روشن می‌کند */
  { const play = Kif.play; let said = false; Kif.play = g => { play(g); if (said || me.quiet) return; said = true; const t = today(); if (t) setTimeout(() => note('مأموریتِ امروز: ' + t), 1100); }; }

  /* ---------- پیامِ بالای صفحه ---------- */
  const CSS = `.mam-t{position:fixed;z-index:75;left:0;right:0;top:calc(min(var(--mam,76px),26vh) + env(safe-area-inset-top,0px));margin:auto;display:flex;align-items:center;gap:9px;width:max-content;max-width:min(380px,calc(100vw - 28px));padding:8px 15px 9px 17px;border-radius:16px;background:#1d2264;color:#fff;font:700 15px/1.55 Vazirmatn,Tahoma,sans-serif;text-align:right;text-wrap:balance;direction:rtl;pointer-events:none;box-shadow:0 0 0 2px #ffd43b,0 8px 22px #0000004d}.mam-t svg{flex:none;width:26px;height:26px}`;
  const OK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#ffd43b"/><path d="M6.500 12.500l3.800 3.800 7.400-8" fill="none" stroke="#1d2264" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>', FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.500v19" stroke="#fff" stroke-width="2.600" stroke-linecap="round"/><path d="M6 3.500h13.500l-3.500 4.500 3.500 4.500H6z" fill="#ffd43b"/></svg>';
  let css = false, box = null; const Q = [];
  function note(t, ok) { Q.push([t, ok]); if (Q.length > 3) Q.splice(1, 1); if (!box) next(); }
  function next() {
    const q = Q.shift(); if (!q) { box = null; return; } if (!css) { css = true; const s = document.createElement('style'); s.textContent = CSS; document.head.append(s); }
    const e = box = document.createElement('div'), p = document.createElement('span'); e.className = 'mam-t'; e.setAttribute('role', 'status'); e.innerHTML = q[1] ? OK : FLAG; p.textContent = q[0]; e.append(p); document.body.append(e);
    const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, far = calm ? 'none' : 'translateY(-22px) scale(.94)'; e.animate([{ opacity: 0, transform: far }, { opacity: 1, transform: 'none', offset: .07 }, { opacity: 1, transform: 'none', offset: .93 }, { opacity: 0, transform: far }], { duration: q[1] ? 3800 : 3200 }).onfinish = () => { e.remove(); next(); };
  }

  /* ---------- برای تابلوی صفحه‌ی اول ---------- */
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) subs.forEach(f => f()); });
  const me = {
    HAR, quiet: false, today, kard, ta: (k, n) => kard(k, n, true), note, text, on(f) { subs.add(f); return () => subs.delete(f); },
    /* roz: امروز چندمین روزِ پشتِ سرِ هم است (چه تمامش کرده باشد چه نه)، sandoq و farda: صندوقچه‌ی امروز و فردا چند سکه دارد، baz: باز شده، sw: هنوز می‌شود یکی را عوض کرد */
    see() { const o = read(), all = o.L.every(m => m.s), n = all ? o.st : o.st + 1; return { L: o.L.map(m => ({ ...m, x: text(m), to: m.g + '/' + (lineOf(m).go || '') })), all, roz: n, sandoq: gift(n), farda: gift(n + 1), baz: !!o.ch, sw: !o.sw }; },
    /* سکه‌ی یک مأموریت، صندوقچه، و چیزی که از دیروز مانده؛ هر کدام فقط یک بار داده می‌شود و ۰ یعنی چیزی نیست */
    take(i) { const o = read(), m = o.L[i]; if (!m || m.s !== 1) return 0; m.s = 2; write(o); return HAR; },
    open() { const o = read(); if (o.ch || !o.L.every(m => m.s)) return 0; o.ch = 1; write(o); return gift(o.st); },
    owed() { const o = read(), n = o.ow; if (n) { o.ow = 0; write(o); } return n; },
    /* روزی یک بار می‌شود یکی را که هنوز شروع نشده عوض کرد؛ مثلاً وقتی آن بازی روی این گوشی باز نمی‌شود */
    swap(i) { const o = read(), m = o.L[i]; if (o.sw || !m || m.s || m.n) return false; const not = o.L.map(q => q.g), G = mix(games().filter(g => !not.includes(g))); if (!G.length) return false; o.L[i] = make(G[0], o.st, []); o.sw = 1; write(o); return true; },
  };
  return me;
})();
