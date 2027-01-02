/* =====================================================================
   تبلیغ با سکه: هر بازیکن با سکه‌هایش پیج یا کانالش را برای چند روز تبلیغ می‌کند
   همان لحظه که می‌خرد برای همه پیدا می‌شود و سرِ وقت خودش برداشته می‌شود؛ هیچ‌کس لازم نیست کاری بکند.
   سرور نداریم: فهرست روی رله‌های عمومی و گوشیِ بازیکن‌هاست (lib/rele.js) و هر گوشی خودش ساعت را نگاه می‌کند.
   lib/kif.js و lib/rele.js باید قبل از این فایل باشند. خرید و تابلوی صفحه‌ی اول در lib/tablo.js است؛ شهرها فقط بیلبورد دارند.

   GHEYMAT  [روز، سکه]     JA  چند تبلیغ هم‌زمان     GOZ  چند گوشی گزارش بدهند خودش برای همه برداشته می‌شود
   MASDOOD  پیج و کانال‌هایی که هیچ‌وقت نشان داده نمی‌شوند؛ برای برداشتنِ یک تبلیغِ بد نامش را همین‌جا بنویس
   SABET    تبلیغی که صاحبِ بازی خودش فروخته؛ با همان شکل، بی‌سکه، و سرِ وقت برداشته می‌شود

   متنِ آزاد عمداً نیست: تبلیغ بدونِ تأییدِ کسی روی سایت می‌رود، پس فقط نامِ پیج را می‌نویسند و جمله را از MOZU برمی‌دارند.
   MOZU فقط از آخر زیاد می‌شود (هم موضوع، هم جمله‌ها)، چون در فهرست با شماره‌شان نوشته می‌شوند.

   برای امتحان: آدرسی که آخرش test باشد (#test) فهرستِ جدای خودش را دارد و کسی نمی‌بیندش؛ با ‎#arzoon-test قیمت‌ها هم یک‌صدم است.

   Agahi.open()                 وصل شو، فهرست را بگیر و قطع کن؛ Agahi.stay(true) یعنی وصل بمان (تا وقتی برگه‌ی خرید باز است)
   Agahi.list()                 تبلیغ‌هایی که الان روی تابلو هستند، به ترتیبِ خرید
   Agahi.on(f)                  چیزی عوض شد (تازه آمد، وقتش تمام شد، برداشته شد)
   Agahi.buy({ k, h, m, j, d })  خرید؛ پاسخ '' یعنی شد، وگرنه نامِ اشکال (nam، dari، tekrar، por، kam، net)
   Agahi.bilbord(T3, w, h, {…})  تخته‌ی سه‌بعدی برای شهرها؛ خودش نوبتی عوض می‌شود و وقتی تبلیغی نیست پیدا نیست (یا خالی کشیده می‌شود)
   ===================================================================== */
window.Agahi = window.Rele && (() => {
  'use strict';
  const GHEYMAT = /arzoon-test$/.test(location.hash) ? [[1, 3], [3, 7], [7, 14]] : [[1, 300], [3, 700], [7, 1400]], JA = 6, GOZ = 3, MASDOOD = [], ROOZ = 1440;
  const SABET = [
    // { k: 0, h: 'shop_name', m: 0, j: 1, az: '2027-01-10T12:00+01:00', d: 7 },   k: ۰ اینستاگرام، ۱ تلگرام. m: شماره‌ی موضوع، j: شماره‌ی جمله، az: از کی، d: چند روز
  ];
  const MOZU = [
    { t: 'فروشگاه', c: '#c2255c', l: '#d43c72', i: 'M5.500 8.500h13l1 11.500h-15zM9 11V7.500a3 3 0 0 1 6 0V11', s: ['جنسِ خوب، قیمتِ خوب', 'ارسال به همه‌جا داریم', 'بیا، تخفیف داریم!'] },
    { t: 'خوراکی', c: '#c8440a', l: '#dc5a20', i: 'M4 11c0-4 3.500-6 8-6s8 2 8 6zM3.500 14.500h17M5 18h14c0 1.500-1 2-2.500 2h-9C6 20 5 19.500 5 18z', s: ['خوشمزه‌ست، امتحان کن!', 'سفارش می‌گیریم', 'گشنه‌ای؟ بیا این‌جا'] },
    { t: 'آموزش', c: '#1767c4', l: '#2c7bd6', i: 'M12 7C9.500 5 6.500 5 3.500 6v12c3-1 6-1 8.500 1 2.500-2 5.500-2 8.500-1V6c-3-1-6-1-8.500 1zM12 7v12', s: ['هر روز یه چیزِ تازه', 'یاد گرفتن این‌جا آسونه', 'کلاسِ تازه شروع شده'] },
    { t: 'هنر', c: '#7b3fb8', l: '#8d53c9', i: 'M12 3.500a8.500 8.500 0 1 0 0 17c1.600 0 1.900-1.200 1.400-2.300-.6-1.400.3-2.500 1.700-2.500h2.400a3.300 3.300 0 0 0 3.300-3.300C20.800 7 17 3.500 12 3.500zM7.700 11.500h.01M10.500 7.800h.01M15 8.200h.01', s: ['کارهای دستم رو ببین', 'سفارش می‌گیرم', 'هر هفته یه کارِ تازه'] },
    { t: 'عکس و سفر', c: '#0b7285', l: '#1b8598', i: 'M4 8h3.500L9 5.500h6L16.500 8H20v11H4zM12 16.500a3.300 3.300 0 1 0 0-6.600 3.300 3.300 0 0 0 0 6.600z', s: ['عکس‌هام رو ببین', 'بیا بریم سفر!', 'جاهایی که ندیدی'] },
    { t: 'سرگرمی', c: '#a85d00', l: '#bb7010', i: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM7.500 13.500h9c-.5 2.700-2.300 4-4.500 4s-4-1.300-4.500-4zM8.700 9.300h.01M15.300 9.300h.01', s: ['بیا یه کم بخندیم!', 'هر روز یه چیزِ بامزه', 'حوصله‌ت سر رفته؟ بیا'] },
    { t: 'ورزش', c: '#2b7a3b', l: '#3a8d4b', i: 'M3 10v4M6 7.500v9M18 7.500v9M21 10v4M6 12h12', s: ['بیا با هم تمرین کنیم', 'تنبلی بسه، بزن بریم!', 'از امروز شروع کن'] },
    { t: 'موسیقی', c: '#5a3bbd', l: '#6d4fd0', i: 'M9 17.500V6l10-2v11.500M9 17.500a2.500 2.500 0 1 1-5 0 2.500 2.500 0 0 1 5 0zM19 15.500a2.500 2.500 0 1 1-5 0 2.500 2.500 0 0 1 5 0z', s: ['آهنگ‌هام رو گوش کن', 'صداش رو زیاد کن!', 'هر هفته یه آهنگِ تازه'] },
    { t: 'حیوون‌ها', c: '#865733', l: '#996843', i: 'M12 12.500c2.600 0 5 2.600 5 5 0 2-1.400 2.700-2.700 2.300-1.500-.4-3.100-.4-4.600 0C8.400 20.200 7 19.500 7 17.500c0-2.400 2.400-5 5-5zM4.600 11.800h.01M9 6.800h.01M15 6.800h.01M19.400 11.800h.01', s: ['ببین چقدر بامزه‌ست!', 'حیوون دوست داری؟ بیا', 'پشمالوها منتظرتن'], b: 1 },
    { t: 'مد و زیبایی', c: '#9c1f6e', l: '#b03583', i: 'M12 9V7.500c1.300-.3 2-1.100 2-2.100a2 2 0 0 0-4 0M12 9l8.600 6.300c1 .8.500 2.200-.8 2.200H4.200c-1.300 0-1.800-1.400-.8-2.200z', s: ['خوش‌تیپ شو!', 'وقت بگیر و بیا', 'مدل‌های تازه رسید'] },
    { t: 'خدمات', c: '#3a506b', l: '#4c6380', i: 'M4 8.500h16V19H4zM9 8.500V6h6v2.500M4 13h16M12 12v2.200', s: ['کارت رو راه می‌ندازیم', 'پیام بده، زود جواب می‌دیم', 'کارِ تمیز، سرِ وقت'] },
    { t: 'پیجِ خودم', c: '#cc2f5e', l: '#dc4674', i: 'M12 20C6 16 3.500 12.700 3.500 9.300A4.300 4.300 0 0 1 12 7.500a4.300 4.300 0 0 1 8.500 1.800C20.500 12.700 18 16 12 20z', s: ['پیجِ خودمه، یه سر بزن!', 'فالو کنی، خوشحال می‌شم', 'تازه‌کارم، هوام رو داشته باش'] },
  ];
  const TEST = /test$/.test(location.hash) ? '-test' : '', KEY = 'agahi-1' + TEST, ID = /^[a-z0-9]{8}$/, fns = new Set(), fa = Kif.fa, int = Number.isInteger;

  /* ---------- نامِ پیج یا کانال: از هر شکلی که بنویسند (با @، یا کلِ لینک)؛ خالی یعنی درست نیست ---------- */
  const RESERV = ['reel', 'reels', 'stories', 'explore', 'accounts', 'direct', 'tv', 'joinchat', 'share', 'proxy', 'socks', 'addstickers', 'addemoji', 'addlist', 'login', 'setlanguage', 'invoice', 'contact'];
  /* چیزهایی که روی تابلوی بازی‌خونه جا ندارند: زشت، و شرط‌بندی */
  const ZESHT = /porn|xxx|nude|onlyfan|escort|hentai|fuck|bitch|nigg|koskesh|jende|sighe|siqeh|seks|casino|kazino|poker|enfejar|shartband|betforward|betcart|betball|1xbet|(^|[._\d])(kos|kir|koon|kun|dick|cock|pussy|bet)([._\d]|$)/;
  const bad = h => MASDOOD.includes(h) || ZESHT.test(h) || h.replace(/unisex|essex|sussex/g, '').includes('sex');
  const tamiz = s => String(s || '').replace(/[\u200c-\u200f\u202a-\u202e\u2066-\u2069\s]/g, '').replace(/[\u06f0-\u06f9\u0660-\u0669]/g, c => c.charCodeAt(0) & 15);
  function nam(k, s) {
    s = tamiz(s); const u = /(?:instagram\.com|instagr\.am|t\.me|telegram\.me)\/(?:s\/)?@?([a-z0-9._]+)/i.exec(s); s = (u ? u[1] : s.replace(/^@+/, '')).toLowerCase();
    return (k ? /^[a-z][a-z0-9_]{3,31}$/.test(s) : /^[a-z0-9._]{2,30}$/.test(s) && !/^\.|\.$|\.\./.test(s) && /[a-z0-9]/.test(s)) && !RESERV.includes(s) ? s : '';
  }
  const nowe = s => /(t\.me|telegram\.me)\//i.test(s) ? 1 : /(instagram\.com|instagr\.am)\//i.test(s) ? 0 : -1; // لینکِ کدام؟

  /* ---------- حافظه‌ی این گوشی: l نسخه‌ی فهرست، my آخرین تبلیغِ خودم، dar خریدی که هنوز معلوم نیست رسیده، no چیزهایی که گزارش داده‌ام ---------- */
  let mem = null, l = [], off = 0, tick = 0;
  function st() { let o = null; try { o = JSON.parse(mem || localStorage.getItem(KEY)); } catch (e) {} return o && typeof o === 'object' ? o : {}; }
  function put(p) { const s = JSON.stringify({ ...st(), ...p }); try { localStorage.setItem(KEY, s); mem = null; } catch (e) { mem = s; } }
  const now = () => Date.now() + off, min = () => Math.floor(now() / 6e4);
  /* ساعتِ گوشی اگر خیلی غلط باشد تبلیغ‌ها بی‌وقت می‌آیند و می‌روند؛ پس با ساعتِ خودِ سایت جور می‌شود */
  async function saat() { try { const r = await fetch(location.pathname + '?saat=' + Date.now().toString(36), { method: 'HEAD', cache: 'no-store' }), d = Date.parse(r.headers.get('date')); off = d && Math.abs(d - Date.now()) > 9e5 ? d - Date.now() : 0; return !!d; } catch (e) { return false; } }

  /* ---------- فهرست. هر ردیف: [شناسه، ۰ یا ۱، نام، موضوع، جمله، دقیقه‌ی شروع، چند روز، گوشیِ خریدار، مهر، گوشی‌هایی که گزارش داده‌اند] ---------- */
  const mohr = a => { let h = 2166136261, g = 5381; for (const c of a.slice(0, 8).join('|') + '|آگهی') { const k = c.codePointAt(0); h = Math.imul(h ^ k, 16777619); g = Math.imul(g, 33) + k | 0; } return (h >>> 0).toString(36) + (g >>> 0).toString(36); };
  const end = e => e[5] + e[6] * ROOZ, rep = L => [...new Set((Array.isArray(L) ? L : []).filter(q => typeof q === 'string' && ID.test(q)))].sort().slice(0, GOZ);
  const ok = e => Array.isArray(e) && typeof e[0] === 'string' && ID.test(e[0]) && (e[1] === 0 || e[1] === 1) && typeof e[2] === 'string' && nam(e[1], e[2]) === e[2] && int(e[3]) && !!MOZU[e[3]] && int(e[4]) && !!MOZU[e[3]].s[e[4]]
    && int(e[5]) && e[5] > 29e6 && e[5] <= min() + 20 && GHEYMAT.some(q => q[0] === e[6]) && end(e) > min() && typeof e[7] === 'string' && ID.test(e[7]) && e[8] === mohr(e);
  const cur = () => JSON.stringify(l), tell = () => { clearTimeout(tick); const E = l.filter(ok).map(e => end(e) * 6e4 - now()); if (E.length) tick = setTimeout(tell, Math.min(2e9, Math.max(1000, Math.min(...E) + 500))); fns.forEach(f => f()); }; // وقتِ یکی که تمام شد، همه خبر می‌شوند و از تابلو می‌رود
  function merge(x) {
    const m = new Map(); for (const e of [...l, ...x]) { if (!ok(e)) continue; const a = e.slice(0, 9), q = m.get(a[0]), b = q && q.slice(0, 9); m.set(a[0], [...(b && JSON.stringify(b) < JSON.stringify(a) ? b : a), rep([...(q ? q[9] : []), ...rep(e[9])])]); }
    l = [...m.values()].sort((a, b) => a[5] - b[5] || (a[0] < b[0] ? -1 : 1)).slice(0, 40); if (JSON.stringify(st().l || []) !== cur()) put({ l });
  }
  const R = Rele('bazikhoone/agahi/1' + TEST, { cur, tell, got(x) { x = x.filter(ok).map(e => [...e.slice(0, 9), rep(e[9])]); merge(x); return JSON.stringify(x); } });

  /* چیزی که نشان داده می‌شود. ta: تا کی (میلی‌ثانیه) */
  const pack = e => ({ id: e[0], k: e[1], h: e[2], m: e[3], j: e[4], ta: end(e) * 6e4, mine: e[7] === Rele.id(), goz: e[9].length >= GOZ });
  function list() {
    const H = new Set(), P = new Set(), no = st().no || [], out = []; for (const s of SABET) { const a = Date.parse(s.az); if (now() >= a && now() < a + s.d * 864e5) { H.add(s.k + s.h); out.push({ id: 'sabet' + s.h, k: s.k, h: s.h, m: s.m, j: s.j, ta: a + s.d * 864e5, mine: false, goz: false }); } }
    for (const e of l) { if (!ok(e) || bad(e[2]) || e[9].length >= GOZ || no.includes(e[0]) || H.has(e[1] + e[2]) || P.has(e[7])) continue; H.add(e[1] + e[2]); P.add(e[7]); if (out.length < 12) out.push(pack(e)); } return out;
  }
  const busy = () => list().filter(a => !a.id.startsWith('sabet')); // جای تبلیغ‌های سکه‌ای با تبلیغ‌های صاحبِ بازی پر نمی‌شود

  /* ---------- وصل شدن: چند ثانیه وصل می‌شود، فهرست را می‌گیرد و قطع می‌کند؛ ده دقیقه بعد (یا وقتی به صفحه برگشت) دوباره ---------- */
  let hold = false, t1 = 0, t2 = 0, last = 0;
  function open() {
    if (!last) { merge(Array.isArray(st().l) ? st().l : []); tell(); document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - last > 18e4) open(); }); }
    last = Date.now(); R.open(); saat().then(() => tell()); settle(); clearTimeout(t1); clearTimeout(t2); t1 = setTimeout(() => { if (!hold) R.close(); }, 15000); t2 = setTimeout(() => { if (!document.hidden) open(); }, 6e5);
  }
  function stay(v) { hold = v; if (v) open(); else { clearTimeout(t1); t1 = setTimeout(() => { if (!hold) R.close(); }, 15000); } }
  const wait = ms => new Promise(r => setTimeout(r, ms)), until = async (f, ms) => { for (let t = 0; t < ms; t += 150) { if (f()) return true; await wait(150); } return f(); };
  const hit = k => { try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/' + k + TEST, { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} };

  /* وسطِ خرید صفحه بسته شده؟ اگر تبلیغ رسیده، مالِ اوست؛ اگر نه، سکه‌اش برمی‌گردد */
  let buying = false;
  async function settle() {
    const d = st().dar; if (!d || buying) return; buying = true; try {
      if (!await until(() => R.ready, 9000)) return; await until(() => R.has(d.e[0]), 4000); if (R.has(d.e[0])) { put({ dar: null, my: d.e }); } else { l = l.filter(e => e[0] !== d.e[0]); put({ dar: null, l }); Kif.add(d.p, 'agahi'); } tell();
    } finally { buying = false; }
  }
  /* خرید. سکه اول برداشته می‌شود و اگر هیچ رله‌ای تبلیغ را پس نداد (یعنی به کسی نرسید) همان‌جا برمی‌گردد */
  async function buy({ k, h, m, j, d }, lose = p => Kif.take(p, 'agahi'), back = p => Kif.add(p, 'agahi')) {
    h = nam(k, h); const q = GHEYMAT.find(q => q[0] === d); if (!h || bad(h) || !q || !MOZU[m] || !MOZU[m].s[j]) return 'nam'; if (Kif.n < q[1]) return 'kam'; if (buying) return 'net'; buying = true;
    try {
      stay(true); if (!await until(() => R.ready, 9000) || !await saat()) return 'net'; const L = busy(); if (mine() && mine().ta > now() && !mine().goz) return 'dari'; if (L.some(a => a.k === k && a.h === h)) return 'tekrar'; if (L.length >= JA) return 'por'; if (Kif.n < q[1]) return 'kam';
      const e = [Math.random().toString(36).slice(2).padEnd(8, '0').slice(0, 8), k, h, m, j, min(), d, Rele.id()]; e.push(mohr(e), []); put({ dar: { e, p: q[1] } }); lose(q[1]); merge([e]); R.later(10);
      if (!await until(() => R.has(e[0]), 12000)) { l = l.filter(a => a[0] !== e[0]); put({ dar: null, l }); back(q[1]); tell(); return 'net'; }
      put({ dar: null, my: e }); hit('khane-agahi-kharid'); tell(); return '';
    } finally { buying = false; }
  }
  /* آخرین تبلیغِ خودم، حتی وقتی تمام شده یا برداشته شده */
  function mine() { const e = st().my; if (!Array.isArray(e) || !MOZU[e[3]]) return null; const q = l.find(a => a[0] === e[0]); return { ...pack(q || [...e.slice(0, 9), rep(e[9])]), mine: true }; }
  function report(id) { const e = l.find(a => a[0] === id); put({ no: [...(st().no || []).slice(-30), id] }); if (e) { stay(true); merge([[...e.slice(0, 9), rep([...e[9], Rele.id()])]]); R.later(200); setTimeout(() => stay(false), 8000); } tell(); }
  async function clicks(id) { try { const r = await fetch('https://abacus.jasoncameron.dev/get/english-dya-media.github.io/agahi-' + id + TEST, { cache: 'no-store', credentials: 'omit' }); return r.ok ? (await r.json()).value : r.status === 404 ? 0 : null; } catch (e) { return null; } }

  /* ---------- نقاشیِ تبلیغ روی بیلبورد (نسبتِ ۲ به ۱) ---------- */
  const LF = 'Lalezar, Vazirmatn, Tahoma, sans-serif', VF = 'Vazirmatn, Tahoma, sans-serif';
  function rr(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
  function text(g, s, x, y, f, max, font, c, dir, st) { g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = dir; for (;; f *= .95) { g.font = font.replace('#', f + 'px'); if (g.measureText(s).width <= max || f < 9) break; } if (st) { g.lineJoin = 'round'; g.strokeStyle = st; g.lineWidth = f * .16; g.strokeText(s, x, y); } g.fillStyle = c; g.fillText(s, x, y); }
  function draw(g, w, h, a) {
    const z = w / 768, m = MOZU[a.m]; g.save(); g.setTransform(z, 0, 0, z, 0, 0); g.fillStyle = m.c; g.fillRect(0, 0, 768, 384); g.fillStyle = m.l; for (let i = 0; i < 18; i++) { const t = i / 18 * 6.2832; g.beginPath(); g.moveTo(618, 192); g.arc(618, 192, 900, t, t + .1745); g.fill(); }
    g.fillStyle = '#00000038'; g.beginPath(); g.arc(618, 202, 112, 0, 6.2832); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(618, 192, 112, 0, 6.2832); g.fill(); g.save(); g.translate(618 - 78, 192 - 78); g.scale(6.5, 6.5); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = m.c; g.lineWidth = m.b ? 2.6 : 2; g.stroke(new Path2D(m.i)); g.restore();
    text(g, m.s[a.j], 262, 128, 92, 450, `# ${LF}`, '#fff', 'rtl', '#0000004d'); g.fillStyle = '#00000038'; rr(g, 40, 226, 444, 88, 30); g.fill(); g.fillStyle = '#fff'; rr(g, 40, 218, 444, 88, 30); g.fill(); text(g, '@' + a.h, 262, 264, 54, 404, `900 # ${VF}`, m.c, 'ltr');
    text(g, a.k ? 'کانال تلگرام' : 'پیج اینستاگرام', 262, 340, 27, 300, `800 # ${VF}`, '#fff', 'rtl'); g.strokeStyle = '#fff'; g.lineWidth = 8; rr(g, 14, 14, 740, 356, 20); g.stroke(); g.fillStyle = '#fff'; rr(g, 14, 14, 92, 40, 14); g.fill(); text(g, 'تبلیغ', 60, 35, 25, 76, `800 # ${VF}`, m.c, 'rtl'); g.restore();
  }
  /* تابلوی خالی: راهِ خریدن را نشان می‌دهد */
  function jaye(g, w) {
    const z = w / 768, I = '#14162e'; g.save(); g.setTransform(z, 0, 0, z, 0, 0); g.fillStyle = '#ffd43b'; g.fillRect(0, 0, 768, 384); g.fillStyle = '#ffdf6b'; for (let i = -6; i < 16; i++) { g.beginPath(); g.moveTo(i * 76, 384); g.lineTo(i * 76 + 38, 384); g.lineTo(i * 76 + 238, 0); g.lineTo(i * 76 + 200, 0); g.fill(); }
    g.strokeStyle = I; g.lineWidth = 9; g.setLineDash([32, 19]); rr(g, 26, 26, 716, 332, 18); g.stroke(); g.setLineDash([]); text(g, 'جای تبلیغِ تو!', 384, 138, 148, 620, `# ${LF}`, '#fff', 'rtl', '#a8173a'); g.fillStyle = I; rr(g, 84, 230, 600, 86, 28); g.fill(); text(g, `با ${fa(GHEYMAT[0][1])} سکه، از صفحه‌ی اولِ بازی‌خونه`, 384, 275, 40, 548, `800 # ${VF}`, '#ffe27a', 'rtl'); g.restore();
  }
  /* هر ۱۴ ثانیه یکی. sir: هر دور یک نوبت هم کنار می‌رود تا چیزی که زیرش هست دیده شود؛ khali: وقتی تبلیغی نیست (و هر دور یک نوبت) تابلوی خالی کشیده شود؛ posht: پشتش هم دیده شود */
  function bilbord(T3, w, h, { px = 768, sir = false, khali = false, posht = 0 } = {}) {
    const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = px; c.height = Math.round(px * h / w); const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 4; const b = new T3.Mesh(new T3.PlaneGeometry(w, h), new T3.MeshBasicMaterial({ map: t })); b.visible = false; let i = Math.floor(Math.random() * 12), was = ''; if (posht) { const k = b.clone(); k.rotation.y = Math.PI; k.position.z = -posht; k.visible = true; b.add(k); }
    async function next() { const L = list(), n = L.length + (sir || khali ? 1 : 0), a = L.length && L[i++ % n] || null, key = a ? a.id : khali ? 'khali' : ''; if (key === was) return; was = key; if (!key) { b.visible = false; return; } try { await Promise.all([document.fonts.load('40px Lalezar', 'پیج'), document.fonts.load('900 40px Vazirmatn', '@' + (a ? a.h : '')), document.fonts.load('800 24px Vazirmatn', 'تبلیغ')]); } catch (e) {} if (was !== key) return; if (a) draw(g, c.width, c.height, a); else jaye(g, c.width); t.needsUpdate = true; b.visible = true; }
    fns.add(() => { const L = list(); if (!L.some(a => a.id === was) && (L.length || was)) next(); }); setInterval(() => { if (!document.hidden) next(); }, 14000); next(); open(); return b;
  }

  return { GHEYMAT, JA, MOZU, list, busy, mine, buy, report, clicks, nam, nowe, bad, now, open, stay, hit, draw, bilbord, on(f) { fns.add(f); return () => fns.delete(f); }, get ready() { return R.ready; } };
})();
