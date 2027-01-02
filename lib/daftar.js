/* =====================================================================
   دفترِ لغت: کلمه‌هایی که در هر کدام از بازی‌ها غلط گفته، یک‌جا
   بازی‌ها این کلمه‌ها را دوباره می‌پرسند. هر کلمه سه بار باید درست گفته شود، هر بار با فاصله‌ی بیشتر (همان روز، فردا، سه روز بعد)،
   تا خط بخورد؛ یک غلط دوباره از اول. همه‌چیز در همین مرورگر می‌ماند (daftar-1).
   صفحه‌ی اول دفتر را نشان می‌دهد (lib/takhte.js) و «پس‌گردنی» با ‎#daftar فقط از روی همین می‌پرسد.

   Daftar.miss('bridge', 'پل')   غلط گفت. فقط تک‌کلمه نگه داشته می‌شود؛ a و an و the از اولش برداشته می‌شود
   Daftar.ok('bridge')           درست گفت. اگر در دفتر نباشد یا هنوز وقتش نشده باشد هیچ کاری نمی‌کند؛ برمی‌گرداند '' یا 'ok' یا 'yad' (یاد گرفت و خط خورد)
   Daftar.due(n)                 کلمه‌هایی که الان وقتِ پرسیدنشان است، سخت‌ترها اول: [{ w, f, n, m }]
   Daftar.has('bridge')          الان وقتِ پرسیدنِ این یکی هست؟
   Daftar.all()                  همه، برای نشان دادن. n تا حالا چند بار درست، m چند بار غلط، at کی دوباره (میلی‌ثانیه)
   Daftar.drop('bridge')         خودش می‌گوید بلد است
   ===================================================================== */
window.Daftar = (() => {
  'use strict';
  const KEY = 'daftar-1', MAX = 150, MIN = 6e4, FASELE = [1, 20 * 60, 72 * 60], subs = new Set(); // FASELE: دقیقه تا پرسیدنِ بعدی، بعد از ۰ و ۱ و ۲ بار درست گفتن. بیشتر از MAX کلمه نگه نمی‌دارد تا آیفون هم بتواند همراهِ بقیه ببردش (lib/nasb.js)
  const int = v => Number.isFinite(+v) && v > 0 ? Math.floor(v) : 0, now = () => Math.floor(Date.now() / MIN), tidy = s => String(s).replace(/[<>&"'`]/g, '').slice(0, 60);
  const bare = s => String(s || '').trim().replace(/^(an?|the)\s+/i, ''), key = s => { const w = bare(s).toLowerCase(); return /^[a-z][a-z-]{1,23}$/.test(w) ? w : ''; };
  let mem = null;
  /* w: { کلمه: [فارسی، چند بار درست، دقیقه‌ی پرسیدنِ بعدی، چند بار غلط، شکلِ درستش اگر حرفِ بزرگ دارد (Monday)] }، y: چند تا یاد گرفته */
  function read() { let o = null; try { o = JSON.parse(mem || localStorage.getItem(KEY)); } catch (e) {} const w = {}; if (o && o.w && typeof o.w === 'object') for (const k in o.w) { const a = o.w[k]; if (key(k) === k && Array.isArray(a) && typeof a[0] === 'string') w[k] = [tidy(a[0]), Math.min(2, int(a[1])), int(a[2]), int(a[3]), ...(key(a[4]) === k ? [a[4]] : [])]; } return { w, y: int(o && o.y) }; }
  function write(o) { const s = JSON.stringify(o); try { localStorage.setItem(KEY, s); mem = null; } catch (e) { mem = s; } subs.forEach(f => f()); }
  const list = o => Object.keys(o.w).map(k => { const a = o.w[k]; return { w: a[4] || k, f: a[0], n: a[1], at: a[2] * MIN, m: a[3] }; });
  const safe = f => (...a) => { try { return f(...a); } catch (e) { return ''; } }; // هیچ بازی‌ای نباید به خاطرِ دفتر بایستد

  function miss(s, f) {
    const k = key(s); if (!k || !f) return ''; const o = read(), a = o.w[k]; o.w[k] = [tidy(a ? a[0] : f), 0, now() + FASELE[0], (a ? a[3] : 0) + 1, ...(bare(s) !== k ? [bare(s)] : [])];
    const K = Object.keys(o.w); if (K.length > MAX) { K.sort((p, q) => o.w[q][1] - o.w[p][1] || o.w[p][3] - o.w[q][3] || o.w[p][2] - o.w[q][2]); delete o.w[K.find(q => q !== k)]; } // جا نیست: آن که به یاد گرفتن نزدیک‌تر است می‌رود
    write(o); return k;
  }
  function ok(s) {
    const k = key(s), o = k && read(), a = o && o.w[k]; if (!a || a[2] > now()) return ''; a[1]++; const yad = a[1] >= FASELE.length; if (yad) { delete o.w[k]; o.y++; } else a[2] = now() + FASELE[a[1]];
    write(o); if (window.Mamur) { Mamur.kard('daftar'); if (yad) Mamur.note(`«\u2066${k}\u2069» رو یاد گرفتی! از دفترت خط خورد.`, 1); } return yad ? 'yad' : 'ok';
  }
  const due = (n = MAX) => { const t = Date.now(); return list(read()).filter(e => e.at <= t).sort((a, b) => b.m - a.m || a.at - b.at).slice(0, n); };
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) subs.forEach(f => f()); });
  return {
    miss: safe(miss), ok: safe(ok), due: (...a) => safe(due)(...a) || [], has: safe(s => { const a = read().w[key(s)]; return !!a && a[2] <= now(); }),
    all: () => safe(() => list(read()).sort((a, b) => a.at - b.at || b.m - a.m))() || [], get yad() { return read().y; }, drop: safe(s => { const o = read(), k = key(s); if (o.w[k]) { delete o.w[k]; o.y++; write(o); } }), key, on(f) { subs.add(f); return () => subs.delete(f); },
  };
})();
