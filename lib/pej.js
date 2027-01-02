/* =====================================================================
   پیج‌های اینستاگرام: دکمه‌های فالو برای همه‌ی بازی‌ها، از یک جا
   پیجِ تازه یا عوض شدنِ نامِ یک پیج فقط یک خط در LIST است؛ همه‌ی بازی‌ها، صفحه‌ی اول و amar.html از همین می‌خوانند.

   <div class="pej" data-pej="masoud"></div>
        دکمه‌ها کنار هم همین‌جا می‌آیند. data-pej نامِ بازی است، برای شمارنده. هر چه بالاتر از این فایل باشد همان لحظه پر می‌شود، بقیه آخرِ صفحه
   Pej.fill(جا)      همان دکمه‌ها در جایی که بعداً ساخته شده (data-pej داشته باشد)
   Pej.tap = f       اگر بازی بخواهد با زدنِ دکمه کاری هم بکند (مثلاً صدا)؛ f(پیج)
   رنگ‌ها را هر بازی خودش می‌دهد: --pej زمینه، --pej2 لبه‌ی پایین، --pej-ink نوشته. کلاسِ mini برای جاهای تنگ است

   هدیه: هر کس به هر پیج سر بزند یک بار ۵۰ سکه می‌گیرد؛ یک بار برای همه‌ی بازی‌ها روی هم، چون کیف هم یکی است (lib/kif.js باید قبل از این فایل باشد).
   هیچ صفحه‌ای نمی‌تواند بفهمد کسی واقعاً فالو کرده یا نه. پس سکه برای سر زدن است، و فقط زدنِ دکمه شمرده می‌شود: <بازی>-follow و <بازی>-follow-play
   Pej.pay = (n, x, y) => …   پرداخت؛ بازی با این صدا یا جای پریدنِ سکه‌ها را عوض می‌کند. خودش Kif.win است
   Pej.say = (نوشته، جا) => … پیامِ تشکر؛ Pej.free = () => …  الان وقتِ دادنِ هدیه هست؟ (خودش: وقتی دکمه‌ها جلوی چشم باشند)
   Pej.link(a, نام)           لینکِ یک پیجِ دیگر را روی a می‌گذارد، طوری که در برنامه‌ی اینستاگرام باز شود
   Pej.left()                 پیج‌هایی که هنوز به آن‌ها سر نزده؛ Pej.going() یعنی رفته و هنوز برنگشته
   ===================================================================== */
window.Pej = (() => {
  'use strict';
  const LIST = [
    { id: 'english_dya', k: 'follow' },
    { id: 'playenglishh', k: 'follow-play' },
  ];
  const WORD = 'فالو کن', AGAIN = 'دوباره بزن', HD = 50, fa = n => String(n).replace(/\d/g, c => '۰۱۲۳۴۵۶۷۸۹'[c]);
  const ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="9.5" cy="7.5" r="4.3"/><path d="M1.500 20.500c0-4.300 3.500-6.900 8-6.900s8 2.600 8 6.900z"/><path d="M19.500 5.200v6.600M16.200 8.500h6.600" stroke="currentColor" stroke-width="2.500" stroke-linecap="round"/></svg>';
  const CSS = `
.pej{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;direction:rtl}.pej[hidden]{display:none}
.pej a{position:relative;display:flex;align-items:center;justify-content:center;gap:7px;min-height:48px;padding:3px 4px 5px;border-radius:15px;background:var(--pej,#fff);color:var(--pej-ink,#2a1016);box-shadow:inset 0 -4px 0 var(--pej2,#00000026);font:400 19px/1.15 Lalezar,Vazirmatn,Tahoma,sans-serif;text-align:center;text-decoration:none;white-space:nowrap;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.pej a:active{transform:translateY(2px)}.pej a>svg{display:block;flex:none;width:25px;height:25px}.pej bdi{display:block;font:800 13px/1.3 Vazirmatn,Tahoma,sans-serif}
.pej.mini{gap:6px}.pej.mini a{gap:4px;font-size:18px}.pej.mini a>svg{width:19px;height:19px}.pej.mini bdi{font-size:12.5px;letter-spacing:-.1px}
.pej i{position:absolute;left:-5px;top:-11px;display:flex;align-items:center;gap:2px;height:18px;padding:0 3px 1px 6px;border-radius:99px;background:#34122e;color:#ffe27a;font:800 11.5px/1 Vazirmatn,Tahoma,sans-serif;pointer-events:none}.pej i svg{display:block;width:13px;height:13px}.pej i b{direction:ltr;font-weight:800;padding-top:2px}.pej .did i{display:none}
.pej-t{position:fixed;z-index:70;margin:0;width:max-content;max-width:calc(100vw - 24px);padding:9px 16px 10px;border-radius:15px;background:#34122e;color:#fff6dc;font:700 15px/1.55 Vazirmatn,Tahoma,sans-serif;text-align:center;text-wrap:balance;direction:rtl;pointer-events:none;box-shadow:0 5px 18px #0000004d}
@media (max-width:389px){.pej.mini a>svg{display:none}}@media (max-width:339px){.pej a{gap:4px}.pej a>svg{width:21px;height:21px}.pej.mini bdi{font-size:12px;letter-spacing:-.3px}}`;

  /* نشانی. مرورگرهای واقعی نشانیِ معمولی را خودشان به برنامه‌ی اینستاگرام می‌دهند. ولی بیشترِ بازیکن‌ها از بیوی پیج می‌آیند، یعنی داخلِ پنجره‌ی خودِ اینستاگرام؛
     آن‌جا، در برنامه‌های دیگر و در برنامه‌ی نصب‌شده‌ی آیفون، نشانیِ معمولی یک صفحه‌ی بی‌ورود باز می‌کند که نمی‌شود با آن فالو کرد. پس خودِ برنامه صدا زده می‌شود */
  const ua = navigator.userAgent, droid = /Android/i.test(ua), ios = !droid && (/iP(hone|ad|od)/.test(ua) || navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const inApp = /Instagram|Barcelona|FBAN|FBAV|FB_IAB|Line\/|musical_ly|TikTok|Snapchat|Twitter|Telegram|MicroMessenger|LinkedInApp|GSA\/|; wv\)/i.test(ua) || 'TelegramWebviewProxy' in window || ios && !/Safari\//.test(ua); // همان فهرستِ lib/nasb.js
  const url = p => `https://www.instagram.com/${p.id}/`;
  const app = p => !inApp ? '' : ios ? 'instagram://user?username=' + p.id : droid ? `intent://instagram.com/_u/${p.id}/#Intent;scheme=https;package=com.instagram.android;S.browser_fallback_url=${encodeURIComponent(url(p))};end` : '';

  // شمارنده مثلِ بقیه‌ی شمارنده‌هاست؛ اسم یا مشخصاتی فرستاده نمی‌شود
  const hit = k => { try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/' + k + (/test$/.test(location.hash) ? '-test' : ''), { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} };
  const me = { LIST, HD, fill, note, left, going, link, tap: null, pay: (n, x, y) => Kif.win(n, x, y, 'pej'), say: note, free: () => boxes().length > 0 };

  /* ---------- هدیه‌ی سر زدن. sar: کی به کدام پیج سر زده؛ raft: کی رفته و هنوز برنگشته ---------- */
  const KEY = 'pej-1', ob = v => v && typeof v === 'object' ? v : {}, js = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }; let mem = null, old = null; // mem فقط وقتی مرورگر اجازه‌ی ذخیره ندهد
  function read() {
    let d = mem || js(KEY); if (!d) { if (!old) { const o = ob(js('porharf-2')); old = { sar: { ...(o.fol && { english_dya: o.fol }), ...ob(o.sar) }, raft: ob(o.raft) }; } d = old; } // قبلاً فقط شهر پرحرف این هدیه را داشت
    return { sar: { ...ob(d.sar) }, raft: { ...ob(d.raft) } };
  }
  const write = d => { try { localStorage.setItem(KEY, JSON.stringify(d)); mem = null; } catch (e) { mem = d; } };
  function left() { const d = read(); return LIST.filter(p => !d.sar[p.id]); }
  function going() { const d = read(); return LIST.find(p => d.raft[p.id] && !d.sar[p.id]); }
  function boxes() { return [...document.querySelectorAll('[data-pej]')].filter(b => { const r = b.getBoundingClientRect(); return r.width && r.bottom > 0 && r.top < innerHeight && getComputedStyle(b).visibility !== 'hidden'; }); }
  let away = Date.now(), tick = 0, up = false; const gone = () => { away = Date.now(); }; addEventListener('pagehide', gone); addEventListener('blur', gone); document.addEventListener('visibilitychange', () => { if (document.hidden) gone(); }); // آخرین باری که بازی از جلوی چشم رفت
  function back() {
    const p = going(); if (!p) return watch(); const d = read(), t = +d.raft[p.id] || 0, n = Date.now() - t, was = away >= t;
    if (document.hidden || n >= 0 && n < (was ? 1500 : 8000) || !(me.free() || up && was)) return; // گوشی خبر نداد که صفحه عوض شده؟ شاید اینستاگرام باز نشده و باید دوباره بزند؛ کمی بیشتر صبر
    // up: دکمه در همین صفحه زده شده. پس همین که برگشت، حتی اگر دورِ بعد خودش شروع شده باشد (شهر خانوما)
    delete d.raft[p.id]; d.sar[p.id] = Date.now(); write(d); const b = boxes()[0], a = b && b.children[LIST.indexOf(p)], r = b && b.getBoundingClientRect(), q = a && a.getBoundingClientRect(); draw(); watch();
    me.pay(HD, q ? q.left + q.width / 2 : innerWidth / 2, q ? q.top + q.height / 2 : innerHeight / 2); me.say(was ? `مرسی که به پیج سر زدی! این هم ${fa(HD)} سکه.` : `این هم ${fa(HD)} سکه، هدیه‌ی پیج!`, r);
  }
  function watch() { clearInterval(tick); tick = going() ? setInterval(back, 400) : 0; }
  function draw(all = document.querySelectorAll('[data-pej]')) { const d = read(); for (const b of all) LIST.forEach((p, i) => { const a = b.children[i], did = !!d.sar[p.id]; if (!a) return; a.classList.toggle('did', did); if (did || !window.Kif) a.removeAttribute('aria-label'); else a.setAttribute('aria-label', `فالو کن @${p.id}، برای سر زدن ${fa(HD)} سکه هدیه داری`); }); }
  /* پیامِ کوچک، زیرِ دکمه‌ها (یا هر جای دیگر: r) و اگر جا نبود بالایشان؛ روی شمارنده‌ی سکه نمی‌افتد */
  function note(m, r) {
    const e = document.createElement('p'); e.className = 'pej-t'; e.setAttribute('role', 'status'); document.body.append(e); e.textContent = m; const w = e.offsetWidth, h = e.offsetHeight, x = Math.max(12, Math.min(innerWidth - w - 12, (r ? r.left + r.width / 2 : innerWidth / 2) - w / 2)); let y = !r ? 84 : r.bottom + h + 22 < innerHeight ? r.bottom + 12 : r.top - h - 16;
    const k = [...document.querySelectorAll('.kif')].map(q => q.getBoundingClientRect()).find(q => q.width && q.bottom > y && q.top < y + h && q.right > x && q.left < x + w); if (k) y = k.top > h + 20 ? k.top - h - 10 : k.bottom + 10; e.style.left = x + 'px'; e.style.top = y + 'px';
    e.animate([{ opacity: 0 }, { opacity: 1, offset: .05 }, { opacity: 1, offset: .93 }, { opacity: 0 }], 4200).onfinish = () => e.remove();
  }
  let undo = null; document.addEventListener('visibilitychange', () => { if (document.hidden && undo) undo(); });

  function button(box, p) {
    const a = document.createElement('a'), t = document.createElement('span'), w = document.createTextNode(WORD), n = document.createElement('bdi'), to = app(p);
    const web = () => { a.href = url(p); a.target = '_blank'; a.rel = 'noopener'; };
    n.dir = 'ltr'; n.textContent = '@' + p.id; t.append(w, n); a.innerHTML = ICON; a.append(t); if (window.Kif) { const i = document.createElement('i'); i.setAttribute('aria-hidden', 'true'); i.innerHTML = Kif.COIN + '<b>+' + fa(HD) + '</b>'; a.append(i); } if (to) a.href = to; else web();
    a.addEventListener('click', () => {
      if (undo && w.data === AGAIN) { setTimeout(undo, 400); return; } // بارِ دوم: نشانیِ معمولی
      if (undo) undo(); hit(box.dataset.pej + '-' + p.k); if (me.tap) me.tap(p); { const d = read(); if (window.Kif && !d.sar[p.id]) { d.raft[p.id] = Date.now(); write(d); up = true; watch(); } } if (!to) return;
      // برنامه باز نشد؟ خودش جایی نمی‌رود، چون شاید گوشی دارد اجازه می‌پرسد؛ فقط بارِ بعد نشانیِ معمولی باز می‌شود
      const at = Date.now(); let k = setTimeout(() => { if (document.hidden || Date.now() - at > 3000) return; web(); w.data = AGAIN; k = setTimeout(() => undo && undo(), 9000); }, 1800);
      undo = () => { clearTimeout(k); undo = null; w.data = WORD; a.href = to; a.removeAttribute('target'); };
    });
    return a;
  }
  /* لینکِ پیجِ هر کسِ دیگر (تبلیغِ بازیکن‌ها، lib/tablo.js): همان راه‌ها، بی‌هدیه و بی‌شمارنده؛ اگر برنامه باز نشد بارِ دوم نشانیِ معمولی است */
  function link(a, id) { const p = { id }, to = app(p), web = () => { a.href = url(p); a.target = '_blank'; }; if (!to) return web(); a.href = to; a.addEventListener('click', () => setTimeout(() => { if (!document.hidden) web(); }, 1800)); }
  function fill(box) { box.replaceChildren(...LIST.map(p => button(box, p))); draw([box]); }

  const s = document.createElement('style'), now = () => document.querySelectorAll('[data-pej]:empty').forEach(fill); s.textContent = CSS; document.head.prepend(s); // اولِ head، تا استایلِ هر بازی بتواند عوضش کند
  if (window.Kif) { Kif.dress(); watch(); addEventListener('storage', () => { draw(); watch(); }); addEventListener('pageshow', () => { draw(); watch(); }); }
  now(); document.addEventListener('DOMContentLoaded', now);
  return me;
})();
