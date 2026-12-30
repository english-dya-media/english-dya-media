/* =====================================================================
   پیج‌های اینستاگرام: دکمه‌های فالو برای همه‌ی بازی‌ها، از یک جا
   پیجِ تازه یا عوض شدنِ نامِ یک پیج فقط یک خط در LIST است؛ همه‌ی بازی‌ها، صفحه‌ی اول و amar.html از همین می‌خوانند.

   <div class="pej" data-pej="masoud"></div>
        دکمه‌ها کنار هم همین‌جا می‌آیند. data-pej نامِ بازی است، برای شمارنده. هر چه بالاتر از این فایل باشد همان لحظه پر می‌شود، بقیه آخرِ صفحه
   Pej.fill(جا)      همان دکمه‌ها در جایی که بعداً ساخته شده (data-pej داشته باشد)
   Pej.tap = f       اگر بازی بخواهد با زدنِ دکمه کاری هم بکند (مثلاً صدا)؛ f(پیج)
   رنگ‌ها را هر بازی خودش می‌دهد: --pej زمینه، --pej2 لبه‌ی پایین، --pej-ink نوشته. کلاسِ mini برای جاهای تنگ است

   هیچ صفحه‌ای نمی‌تواند بفهمد کسی واقعاً فالو کرده یا نه؛ فقط زدنِ دکمه شمرده می‌شود: <بازی>-follow و <بازی>-follow-play
   ===================================================================== */
window.Pej = (() => {
  'use strict';
  const LIST = [
    { id: 'english_dya', k: 'follow' },
    { id: 'playenglishh', k: 'follow-play' },
  ];
  const WORD = 'فالو کن', AGAIN = 'دوباره بزن';
  const ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="9.5" cy="7.5" r="4.3"/><path d="M1.500 20.500c0-4.300 3.500-6.900 8-6.900s8 2.600 8 6.900z"/><path d="M19.500 5.200v6.600M16.200 8.500h6.600" stroke="currentColor" stroke-width="2.500" stroke-linecap="round"/></svg>';
  const CSS = `
.pej{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;direction:rtl}.pej[hidden]{display:none}
.pej a{display:flex;align-items:center;justify-content:center;gap:7px;min-height:48px;padding:3px 4px 5px;border-radius:15px;background:var(--pej,#fff);color:var(--pej-ink,#2a1016);box-shadow:inset 0 -4px 0 var(--pej2,#00000026);font:400 19px/1.15 Lalezar,Vazirmatn,Tahoma,sans-serif;text-align:center;text-decoration:none;white-space:nowrap;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.pej a:active{transform:translateY(2px)}.pej svg{display:block;flex:none;width:25px;height:25px}.pej bdi{display:block;font:800 13px/1.3 Vazirmatn,Tahoma,sans-serif}
.pej.mini{gap:6px}.pej.mini a{gap:4px;font-size:18px}.pej.mini svg{width:19px;height:19px}.pej.mini bdi{font-size:12.5px;letter-spacing:-.1px}
@media (max-width:389px){.pej.mini svg{display:none}}@media (max-width:339px){.pej a{gap:4px}.pej svg{width:21px;height:21px}.pej.mini bdi{font-size:12px;letter-spacing:-.3px}}`;

  /* نشانی. مرورگرهای واقعی نشانیِ معمولی را خودشان به برنامه‌ی اینستاگرام می‌دهند. ولی بیشترِ بازیکن‌ها از بیوی پیج می‌آیند، یعنی داخلِ پنجره‌ی خودِ اینستاگرام؛
     آن‌جا، در برنامه‌های دیگر و در برنامه‌ی نصب‌شده‌ی آیفون، نشانیِ معمولی یک صفحه‌ی بی‌ورود باز می‌کند که نمی‌شود با آن فالو کرد. پس خودِ برنامه صدا زده می‌شود */
  const ua = navigator.userAgent, droid = /Android/i.test(ua), ios = !droid && (/iP(hone|ad|od)/.test(ua) || navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const inApp = /Instagram|Barcelona|FBAN|FBAV|FB_IAB|Line\/|musical_ly|TikTok|Snapchat|Twitter|Telegram|MicroMessenger|LinkedInApp|GSA\/|; wv\)/i.test(ua) || 'TelegramWebviewProxy' in window || ios && !/Safari\//.test(ua); // همان فهرستِ lib/nasb.js
  const url = p => `https://www.instagram.com/${p.id}/`;
  const app = p => !inApp ? '' : ios ? 'instagram://user?username=' + p.id : droid ? `intent://instagram.com/_u/${p.id}/#Intent;scheme=https;package=com.instagram.android;S.browser_fallback_url=${encodeURIComponent(url(p))};end` : '';

  // شمارنده مثلِ بقیه‌ی شمارنده‌هاست؛ اسم یا مشخصاتی فرستاده نمی‌شود
  const hit = k => { try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/' + k + (location.hash === '#test' ? '-test' : ''), { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} };
  const me = { LIST, fill, tap: null };
  let undo = null; document.addEventListener('visibilitychange', () => { if (document.hidden && undo) undo(); });

  function button(box, p) {
    const a = document.createElement('a'), t = document.createElement('span'), w = document.createTextNode(WORD), n = document.createElement('bdi'), to = app(p);
    const web = () => { a.href = url(p); a.target = '_blank'; a.rel = 'noopener'; };
    n.dir = 'ltr'; n.textContent = '@' + p.id; t.append(w, n); a.innerHTML = ICON; a.append(t); if (to) a.href = to; else web();
    a.addEventListener('click', () => {
      if (undo && w.data === AGAIN) { setTimeout(undo, 400); return; } // بارِ دوم: نشانیِ معمولی
      if (undo) undo(); hit(box.dataset.pej + '-' + p.k); if (me.tap) me.tap(p); if (!to) return;
      // برنامه باز نشد؟ خودش جایی نمی‌رود، چون شاید گوشی دارد اجازه می‌پرسد؛ فقط بارِ بعد نشانیِ معمولی باز می‌شود
      const at = Date.now(); let k = setTimeout(() => { if (document.hidden || Date.now() - at > 3000) return; web(); w.data = AGAIN; k = setTimeout(() => undo && undo(), 9000); }, 1800);
      undo = () => { clearTimeout(k); undo = null; w.data = WORD; a.href = to; a.removeAttribute('target'); };
    });
    return a;
  }
  function fill(box) { box.replaceChildren(...LIST.map(p => button(box, p))); }

  const s = document.createElement('style'), now = () => document.querySelectorAll('[data-pej]:empty').forEach(fill); s.textContent = CSS; document.head.prepend(s); // اولِ head، تا استایلِ هر بازی بتواند عوضش کند
  now(); document.addEventListener('DOMContentLoaded', now);
  return me;
})();
