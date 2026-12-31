/* =====================================================================
   خروج: دکمه‌ای که در همه‌ی بازی‌ها یک شکل و یک جاست و به بازی‌خونه برمی‌گرداند
   برنامه‌ی نصب‌شده دکمه‌ی برگشتِ مرورگر ندارد؛ صفحه‌ای که این دکمه را نداشته باشد بن‌بست است.
   رنگش رنگِ خودِ بازی‌خونه است (شب و پنجره‌ی روشن)، تا در هر بازی همان دکمه باشد. جایش گوشه‌ی بالا راست.

   <a data-khoroj href="../">خروج</a>        همین‌جا شکل می‌گیرد. کلاسِ pahn: کشیده، برای کنارِ دکمه‌ی بزرگِ صفحه‌ی آخر
   <a data-khoroj="alan" href="../">خروج</a>  بی‌سؤال می‌رود، برای جایی که بازیکن خودش بازی را نگه داشته (صفحه‌ی مکث)
   <a data-khoroj="negah" href="../">خروج</a> باید نگهش داشت تا برود، برای بازیِ خردسالان که به همه‌چیز می‌زنند؛ با یک ضربه فقط می‌گوید «نگه دار»

   بازی این‌ها را می‌دهد، هر کدام لازم بود:
   Khoroj.ask = () => نوشته   اگر رفتن چیزی را خراب می‌کند بگوید چه؛ آن‌وقت اول می‌پرسد. خالی یعنی یک‌راست برود
   Khoroj.hold = v => …       تا سؤال باز است بازی بایستد (true) و بعدش راه بیفتد (false)
   Khoroj.menu = f            در سؤال یک راهِ سوم هم باشد: صفحه‌ی اولِ همین بازی
   Khoroj.go = f              درست پیش از رفتن (مثلاً ذخیره‌ی رکورد)؛ Khoroj.tap = f صدای دکمه
   رنگِ سؤال از همان متغیرهای --kif-… است که هر بازی برای مغازه‌اش داده (lib/kif.js)
   ===================================================================== */
window.Khoroj = (() => {
  'use strict';
  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.800 1.900 11.300c-.6.500-.2 1.500.6 1.500h2.300v7c0 .8.600 1.400 1.400 1.400h11.600c.8 0 1.400-.6 1.400-1.400v-7h2.300c.8 0 1.200-1 .6-1.500z" fill="currentColor"/><path d="M9.700 21.200v-5.500a2.300 2.300 0 0 1 4.600 0v5.500z" fill="var(--kh)"/></svg>';
  const CSS = `
[data-khoroj],.kho-s .y{--kh:#1d2264;--kh2:#0f1238;background:var(--kh);color:#ffd43b;box-shadow:inset 0 -3px 0 var(--kh2),0 0 0 1.5px #ffffff4d;text-decoration:none;text-align:center;touch-action:manipulation;-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none;user-select:none;-webkit-user-select:none}
[data-khoroj]{flex:none;display:grid;justify-items:center;align-content:center;gap:0;width:50px;height:50px;padding:0 0 3px;border-radius:15px;font:800 12.5px/1.3 Vazirmatn,Tahoma,sans-serif;pointer-events:auto}[data-khoroj][hidden]{display:none}
[data-khoroj] svg{display:block;width:24px;height:24px}[data-khoroj]:active,.kho-s .r>*:active{transform:translateY(2px)}
[data-khoroj].pahn{display:flex;align-items:center;justify-content:center;gap:8px;width:auto;height:auto;min-height:50px;padding:0 15px 5px;border-radius:20px;box-shadow:inset 0 -5px 0 var(--kh2),0 0 0 1.5px #ffffff4d;font:400 24px/1 Lalezar,Vazirmatn,Tahoma,sans-serif}[data-khoroj].pahn svg{width:27px;height:27px;margin-bottom:2px}
[data-khoroj=negah]{background-image:linear-gradient(#ffd43b80,#ffd43b80);background-repeat:no-repeat;background-position:0 100%;background-size:100% 0;cursor:pointer}[data-khoroj=negah].por{background-size:100% 100%;transition:background-size .9s linear}
.kho-t{position:fixed;z-index:81;padding:6px 14px 8px;border-radius:14px;background:#1d2264;color:#ffd43b;font:800 15.5px/1.6 Vazirmatn,Tahoma,sans-serif;direction:rtl;white-space:nowrap;pointer-events:none;box-shadow:0 0 0 1.5px #ffffff4d;animation:kho-u .26s cubic-bezier(.2,1.4,.4,1)}
[data-khoroj]:focus-visible,.kho-s :focus-visible{outline:3px solid #ffd43b;outline-offset:2px}
.kho-s{position:fixed;inset:0;z-index:80;display:grid;place-items:center;padding:20px;background:var(--kif-dim,#1a0716cc);direction:rtl;touch-action:none;animation:kho-f .18s}@keyframes kho-f{0%{opacity:0}}
.kho-s>div{width:min(350px,100%);padding:19px 17px 17px;border-radius:26px;background:var(--kif-bg,#fff6dc);color:var(--kif-ink,#34122e);text-align:center;animation:kho-u .26s cubic-bezier(.2,1.4,.4,1)}@keyframes kho-u{0%{transform:scale(.88)}}
.kho-s h2{margin:0;font:400 31px/1.2 Lalezar,Vazirmatn,Tahoma,sans-serif;color:inherit}.kho-s p{margin:5px 0 16px;font:700 16px/1.65 Vazirmatn,Tahoma,sans-serif;text-wrap:balance}
.kho-s .r{display:grid;grid-template-columns:1fr 1fr;gap:10px}.kho-s .r>*{display:flex;align-items:center;justify-content:center;gap:8px;min-height:60px;margin:0;padding:0 8px 6px;border:0;border-radius:17px;font:400 23px/1.1 Lalezar,Vazirmatn,Tahoma,sans-serif;box-shadow:inset 0 -5px 0 #00000038;cursor:pointer;touch-action:manipulation}
.kho-s .y svg{flex:none;width:26px;height:26px}.kho-s .n{background:var(--kif-acc,#ffc21a);color:var(--kif-acc-ink,var(--kif-ink,#34122e))}
.kho-s .m{display:block;margin:11px auto -7px;padding:8px 14px;border:0;background:none;color:inherit;font:700 15px/1.4 Vazirmatn,Tahoma,sans-serif;text-decoration:underline;text-underline-offset:5px;cursor:pointer;touch-action:manipulation}
@media (prefers-reduced-motion:reduce){.kho-s,.kho-s>div,.kho-t{animation:none}}`;
  const me = { ask: null, hold: null, menu: null, go: null, tap: null, fill }, el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; if (t === 'button') e.type = 'button'; return e; };
  let box = null, off = 0, tip = null;

  /* رفتن: اگر صفحه‌ی قبلی خودِ بازی‌خونه است همان برمی‌گردد، وگرنه بازی‌خونه جای این صفحه را می‌گیرد؛
     تا دکمه‌ی برگشتِ گوشی از بازی‌خونه دوباره آدم را توی بازی نیندازد */
  function leave(to) {
    if (off) return; if (me.go) me.go();
    const cut = u => String(u).split(/[?#]/)[0], n = window.navigation, p = n && n.currentEntry && n.entries()[n.currentEntry.index - 1], back = p && cut(p.url) === cut(to), go = () => location.replace(to);
    off = setTimeout(() => { off = 0; if (back) go(); }, 1500); if (back) history.back(); else go();
  }
  addEventListener('pagehide', () => { clearTimeout(off); off = 0; }); const press = (e, to) => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); leave(to); };
  function shut(on) { if (!box) return; removeEventListener('keydown', key, true); box.remove(); box = null; if (on && me.hold) me.hold(false); }
  function key(e) { e.stopPropagation(); if (e.key === 'Escape') shut(true); }
  function ask(text, href) {
    if (box) return; if (me.hold) me.hold(true); const s = box = el('div', 'kho-s'), c = el('div'), r = el('div', 'r'), y = el('a', 'y'), n = el('button', 'n', 'ادامه می‌دم'), h = el('h2', '', 'خروج از بازی؟');
    s.setAttribute('role', 'alertdialog'); s.setAttribute('aria-modal', 'true'); s.setAttribute('aria-label', 'خروج از بازی؟ ' + text); y.href = href; y.innerHTML = ICON; y.append('خروج'); y.onclick = e => press(e, y.href); n.onclick = () => shut(true); s.onclick = e => { if (e.target === s) shut(true); };
    r.append(y, n); c.append(h, el('p', '', text), r); if (me.menu) { const m = el('button', 'm', 'صفحه‌ی اول همین بازی'); m.onclick = () => { shut(false); me.menu(); }; c.append(m); }
    for (const k of ['pointerdown', 'pointerup', 'touchstart', 'touchmove', 'mousedown']) s.addEventListener(k, e => e.stopPropagation(), { passive: true }); // بازیِ پشتِ سؤال این لمس‌ها را نبیند
    s.append(c); document.body.append(s); addEventListener('keydown', key, true); n.focus({ preventScroll: true });
  }
  function hold(a, to) { // لینکش برداشته می‌شود، تا گوشی با نگه داشتن پیش‌نمایشِ صفحه را باز نکند
    let t = 0; const stop = () => { clearTimeout(t); t = 0; a.classList.remove('por'); };
    a.removeAttribute('href'); a.tabIndex = 0; a.setAttribute('role', 'button'); a.setAttribute('aria-label', 'خروج، برگشت به بازی‌خونه. نگه دار');
    a.addEventListener('pointerdown', () => { if (me.tap) me.tap(); stop(); a.classList.add('por'); t = setTimeout(() => { stop(); leave(to); }, 900); });
    a.addEventListener('pointerup', () => { if (!t) return; stop(); if (tip) tip.remove(); const r = a.getBoundingClientRect(), e = tip = el('div', 'kho-t', 'نگه دار تا بری بیرون'); e.setAttribute('role', 'status'); e.style.top = r.bottom + 9 + 'px'; e.style.right = innerWidth - r.right + 'px'; document.body.append(e); setTimeout(() => e.remove(), 1800); });
    for (const k of ['pointerleave', 'pointercancel']) a.addEventListener(k, stop); a.addEventListener('contextmenu', e => e.preventDefault());
    a.addEventListener('click', e => { if (e.detail === 0) leave(to); }); a.addEventListener('keydown', e => { if (e.key === 'Enter') leave(to); });
  }
  function fill(a) {
    a.innerHTML = ICON; a.append('خروج'); a.setAttribute('aria-label', 'خروج، برگشت به بازی‌خونه'); a.draggable = false; if (a.dataset.khoroj === 'negah') return hold(a, a.href);
    a.addEventListener('click', e => { if (me.tap) me.tap(); const t = a.dataset.khoroj !== 'alan' && me.ask && me.ask(); if (t) { e.preventDefault(); ask(t, a.href); } else press(e, a.href); });
  }
  const st = el('style'), now = () => document.querySelectorAll('[data-khoroj]').forEach(a => { if (!a.querySelector('svg')) fill(a); }); st.textContent = CSS; document.head.prepend(st); // اولِ head، تا هر بازی بتواند جایش را بدهد
  now(); document.addEventListener('DOMContentLoaded', now); return me;
})();
