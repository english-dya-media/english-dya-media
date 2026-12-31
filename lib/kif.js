/* =====================================================================
   کیفِ سکه‌ی بازی‌خونه: یک کیف برای همه‌ی بازی‌ها
   همه‌ی بازی‌ها یک آدرس دارند، پس حافظه‌ی مرورگرشان یکی است. سکه فقط این‌جا نگه داشته می‌شود و
   هیچ بازی‌ای نباید عددِ خودش را جدا نگه دارد. چیزی به اینترنت فرستاده نمی‌شود.

   Kif.n                 چند سکه هست (Kif.n = 5 هم کار می‌کند)
   Kif.add(n)            سکه گرفت
   Kif.take(n)           سکه رفت؛ برمی‌گرداند چند تا واقعاً کم شد (زیر صفر نمی‌رود)
   Kif.on(f)             هر بار عوض شد: f(n, تغییر). تغییرِ ۰ یعنی در صفحه‌ی دیگری عوض شده
   Kif.by(بازی)          [چند تا از این بازی آمده، چند تا در آن رفته]
   Kif.pill(جا، f، نوشته)  شمارنده‌ی سکه؛ با زدنش f صدا زده می‌شود؛ Kif.win(n, x, y) و Kif.lose(n, x, y) سکه را با حرکت می‌آورند و می‌برند
                         (اگر شمارنده‌ای پیدا نیست: Kif.win(n, x, y, بازی، عنصری که سکه‌ها به آن بپرند))
   Kif.ledger(جا، f)      حسابِ سکه‌های یک دور، برای صفحه‌ی آخر هر بازی
   Kif.sheet(عنوان)       برگه‌ی کشویی با شمارنده؛ Kif.shop({…}) مغازه‌ای که روی همان برگه است
   Kif.play()             یک دور بازی شروع شد. صفحه‌ی اول بازی‌ها را به ترتیبِ همین می‌چیند: آخرین بازی اول. Kif.last(بازی) زمانش را می‌دهد، ۰ یعنی هنوز نه

   نرخ در همه‌ی بازی‌ها یکی است: یک دقیقه بازیِ آسان حدود ۱۰ تا ۱۵ سکه. جدولش در README است.
   ===================================================================== */
window.Kif = (() => {
  'use strict';
  const KEY = 'sekke-1', GIFT = 20, MAX = 999999, subs = new Set();
  const here = location.pathname.replace(/[^/]*$/, '').split('/').filter(Boolean).pop() || 'khane';
  let mem = null, raw = null, d = null; // mem فقط وقتی پر است که مرورگر اجازه‌ی ذخیره ندهد
  const get = k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, js = k => { try { return JSON.parse(get(k)) || null; } catch (e) { return null; } };
  const int = v => { v = Math.floor(Number(v)); return v > 0 ? Math.min(MAX, v) : 0; };

  /* سکه‌هایی که قبل از این کیف در هر بازی جدا جمع شده بود. سکه‌ی «مامان» ده برابرِ بقیه بود، قیمت‌هایش هم؛ هر دو یک‌دهم شد */
  function old() {
    const p = js('porharf-2') || js('porharf-1') || {}, m = js('maman-v3') || js('maman-v2') || {}, a = int(p.coins), b = Math.ceil(int(m.coins) / 10), t = Math.max(a, int(p.tot)), by = {};
    if (t) by.porharf = [t, t - a]; if (b) by.maman = [b, 0]; return { n: Math.max(GIFT, a + b), by };
  }
  const save = () => { raw = JSON.stringify(d); try { localStorage.setItem(KEY, raw); mem = null; } catch (e) { mem = raw; } };
  function read() {
    const s = mem === null ? get(KEY) : mem; if (d && s === raw) return d;
    let o = null; try { o = JSON.parse(s); } catch (e) {}
    if (o && typeof o === 'object') { d = { n: int(o.n), by: o.by && typeof o.by === 'object' ? o.by : {} }; raw = s; } else { d = old(); save(); }
    return d;
  }
  function change(k, g) {
    const o = read(), was = o.n; o.n = int(was + k); const r = o.n - was; if (!r) return 0;
    const b = Array.isArray(o.by[g]) ? o.by[g] : o.by[g] = [0, 0], i = r > 0 ? 0 : 1; b[i] = int(b[i]) + Math.abs(r); save(); subs.forEach(f => f(o.n, r)); return r;
  }
  /* در صفحه‌ی دیگری عوض شده، یا با دکمه‌ی برگشت به همین صفحه آمده */
  const look = () => { const was = raw; read(); if (raw !== was) subs.forEach(f => f(d.n, 0)); };
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) look(); }); addEventListener('pageshow', look); document.addEventListener('visibilitychange', () => { if (!document.hidden) look(); });

  /* آخرین باری که هر بازی شروع شده، جدا از سکه‌ها: { masoud: زمان، … } */
  const LAST = 'akhar-1', days = () => { const o = js(LAST); return o && typeof o === 'object' ? o : {}; };
  const play = (g = here) => { try { localStorage.setItem(LAST, JSON.stringify({ ...days(), [g]: Date.now() })); } catch (e) {} }, last = g => +days()[g] || 0;

  /* ---------- ظاهر ---------- */
  const fa = n => String(n).replace(/\d/g, c => '۰۱۲۳۴۵۶۷۸۹'[c]), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
  /* سکه‌ی دمپایی‌نشان؛ همان نقشِ lib/sekke.svg */
  const COIN = '<svg class="kif-c" viewBox="0 0 32 32" aria-hidden="true"><use href="#kif-coin"/></svg>';
  const SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="kif-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3a6"/><stop offset=".45" stop-color="#ffc928"/><stop offset="1" stop-color="#e08a00"/></linearGradient></defs><symbol id="kif-coin" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="#a85b00"/><circle cx="16" cy="15.2" r="14" fill="url(#kif-g)"/><circle cx="16" cy="15.2" r="10.6" fill="none" stroke="#c97a00" stroke-width="1.8"/><path d="M16 7.600c2.700 0 4 2 4 4.700 0 1.900-.6 3-.6 4.900 0 3.100-1.100 5.600-3.400 5.600s-3.400-2.500-3.400-5.600c0-1.900-.6-3-.6-4.900 0-2.700 1.300-4.700 4-4.700z" fill="#c97a00"/><path d="M12.200 13.700c.8-2.700 2.200-3.700 3.800-3.700s3 1 3.800 3.700c-1.200 1-2.400 1.400-3.800 1.400s-2.600-.4-3.800-1.400z" fill="#fff3a6"/><path d="M6.500 11.500a10 10 0 0 1 5-5.500" stroke="#fffbe0" stroke-width="2" stroke-linecap="round" fill="none"/></symbol></svg>';
  /* رنگ‌ها را هر بازی با متغیرهای --kif-… عوض می‌کند */
  const CSS = `
.kif-c{display:block;flex:none;width:1.25em;height:1.25em}
.kif{display:inline-flex;align-items:center;justify-content:center;flex:none;gap:6px;width:auto;min-width:76px;height:42px;padding:0 13px 0 8px;border:0;border-radius:99px;background:var(--kif-pill,#34122e);color:var(--kif-num,#ffe27a);font:400 25px/1 Lalezar,Vazirmatn,Tahoma,sans-serif;box-shadow:inset 0 -3px 0 #0000004d;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.kif b{font-weight:400;padding-top:4px;min-width:1.1em;text-align:center;font-variant-numeric:tabular-nums}.kif .kif-c{width:27px;height:27px}.kif span{margin-inline-start:3px;padding:3px 11px 5px;margin-inline-end:-7px;border-radius:99px;background:var(--kif-num,#ffe27a);color:var(--kif-pill-ink,#34122e);font-size:18px;line-height:1.35}
.kif.in{animation:kif-in .28s}.kif.out{animation:kif-out .5s}@keyframes kif-in{45%{transform:scale(1.16)}}@keyframes kif-out{0%,100%{transform:none}20%{transform:translateX(-6px) rotate(-3deg)}45%{transform:translateX(6px) rotate(3deg)}70%{transform:translateX(-4px)}}
.kif-f{position:fixed;left:0;top:0;z-index:60;width:26px;height:26px;margin:-13px 0 0 -13px;pointer-events:none}.kif-f .kif-c{width:100%;height:100%}
.kif-s{position:fixed;inset:0;z-index:40;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;background:var(--kif-dim,#1a0716b3);animation:kif-fade .2s;touch-action:none}@keyframes kif-fade{0%{opacity:0}}
.kif-s>div{position:relative;width:min(470px,100%);max-height:88vh;max-height:88svh;display:flex;flex-direction:column;border-radius:26px 26px 0 0;background:var(--kif-bg,#fff6dc);color:var(--kif-ink,#34122e);animation:kif-up .34s cubic-bezier(.2,.9,.3,1)}@keyframes kif-up{0%{transform:translateY(60%)}}
.kif-h{flex:none;display:flex;align-items:center;gap:12px;padding:13px 16px 10px;min-height:0}.kif-h h2{flex:1;margin:0;font:400 29px/1.15 Lalezar,Vazirmatn,Tahoma,sans-serif;text-align:right;color:inherit}
.kif-s .kif-x{flex:none;width:44px;height:44px;padding:0;border:0;border-radius:14px;background:#00000014;color:inherit;display:grid;place-items:center;cursor:pointer}.kif-s .kif-x svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round}
.kif-b{overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;touch-action:pan-y;padding:0 14px calc(18px + env(safe-area-inset-bottom,0px))}
.kif-b>p{margin:0 2px 10px;font:600 15px/1.65 Vazirmatn,Tahoma,sans-serif;text-align:right}.kif-b h3{margin:14px 2px 8px;font:400 21px/1.25 Lalezar,Vazirmatn,Tahoma,sans-serif;text-align:right}.kif-b h3:first-child{margin-top:0}
.kif-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}
.kif-g button{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;min-width:0;padding:7px 5px 8px;border:0;border-radius:16px;background:var(--kif-card,#fff);color:inherit;font:800 14px/1.35 Vazirmatn,Tahoma,sans-serif;text-align:center;box-shadow:inset 0 -3px 0 #0000001a;cursor:pointer;touch-action:pan-y;-webkit-tap-highlight-color:transparent}
.kif-g button>i{display:flex;justify-content:center;align-items:center;width:100%;height:84px;font-style:normal}.kif-g button>i>*{display:block;max-width:100%;height:100%;object-fit:contain}.kif-g button>span{display:block;min-height:19px;text-wrap:balance}.kif-g small{display:block;font:600 12.5px/1.4 Vazirmatn,Tahoma,sans-serif;opacity:.78;text-wrap:balance}
.kif-g em{margin-top:auto;display:inline-flex;align-items:center;gap:4px;min-height:29px;padding:1px 11px 2px 7px;border-radius:99px;background:var(--kif-pill,#34122e);color:var(--kif-num,#ffe27a);font:400 19px/1 Lalezar,Vazirmatn,Tahoma,sans-serif}.kif-g em .kif-c{width:20px;height:20px}
.kif-g .have em{background:#0000;color:inherit;padding-inline:4px;font-size:18px;text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1.5px}.kif-g .use{box-shadow:inset 0 0 0 3.500px var(--kif-acc,#ffc21a)}.kif-g .use em{background:var(--kif-acc,#ffc21a);color:var(--kif-acc-ink,var(--kif-ink,#34122e));padding-inline:12px;text-decoration:none}
.kif-g .far em{opacity:.55}.kif-g button:active{transform:translateY(2px)}.kif:focus-visible,.kif-s button:focus-visible{outline:3px solid var(--kif-acc,#ffc21a);outline-offset:2px}
.kif-t{position:absolute;left:14px;right:14px;bottom:calc(16px + env(safe-area-inset-bottom,0px));margin:auto;width:fit-content;max-width:calc(100% - 28px);padding:9px 17px 10px;border-radius:15px;background:var(--kif-pill,#34122e);color:#fff;font:700 15.5px/1.55 Vazirmatn,Tahoma,sans-serif;text-align:center;text-wrap:balance;pointer-events:none;opacity:0;transition:opacity .2s}.kif-t.on{opacity:1}
.kif-l{display:flex;align-items:center;gap:8px;padding:5px 12px 5px 5px;border-radius:11px;background:var(--kif-led,#fff0c9);color:var(--kif-ink,#34122e);font:700 14px/1.55 Vazirmatn,Tahoma,sans-serif;text-align:right}.kif-l p{flex:1;margin:0;display:flex;flex-wrap:wrap;gap:0 11px;min-width:0}.kif-l p span{white-space:nowrap}.kif-l p b{font-weight:900;font-size:16px;direction:ltr;unicode-bidi:isolate}.kif-l .y b{color:#17683a}.kif-l .n b{color:#b3261a}.kif-l .kif{flex:none;height:40px;font-size:22px}.kif-l .kif .kif-c{width:24px;height:24px}.kif-l .kif span{font-size:16px;padding-inline:9px}
@media (max-width:350px){.kif-l{font-size:13px}.kif-l p{gap:0 8px}.kif-g{gap:7px}.kif-g button{font-size:13px}.kif-g button>i{height:70px}}
@media (min-aspect-ratio:1/1){.kif-s{justify-content:center}.kif-s>div{border-radius:26px;width:min(620px,94vw);max-height:94vh;max-height:94svh}.kif-g{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (prefers-reduced-motion:reduce){.kif,.kif-s,.kif-s>div{animation:none!important}}`;
  let ready = false; const dress = () => { if (ready) return; ready = true; const s = el('style'); s.textContent = CSS; document.head.append(s); document.body.insertAdjacentHTML('afterbegin', SPRITE); };

  /* شمارنده‌ها: عدد وقتی بالا می‌رود که خودِ سکه‌ها برسند */
  const pills = []; let shown = 0, air = 0; const snd = { win() {}, lose() {} };
  const paint = () => { for (const p of pills) { p.children[1].textContent = fa(Math.round(shown)); p.setAttribute('aria-label', 'سکه‌هات: ' + fa(read().n) + (p.children[2] ? '، ' + p.children[2].textContent : '')); } };
  const sync = () => { air = 0; shown = read().n; paint(); }, kick = (p, c) => { p.classList.remove('in', 'out'); void p.offsetWidth; p.classList.add(c); };
  const seen = () => [...pills].reverse().find(p => { const r = p.getBoundingClientRect(); return r.width && r.bottom > 0 && r.top < innerHeight && getComputedStyle(p).visibility !== 'hidden'; });
  subs.add((n, k) => { if (!k || !air) { shown = n; paint(); } });
  function pill(host, tap, label) { dress(); const p = el('button', 'kif'); p.type = 'button'; p.innerHTML = COIN + '<b></b>'; if (label) p.append(el('span', '', label)); if (tap) p.onclick = tap; else { p.tabIndex = -1; p.style.cursor = 'default'; } host.append(p); pills.push(p); sync(); return p; }
  const flyer = () => { const e = el('div', 'kif-f'); e.innerHTML = COIN; document.body.append(e); return e; }, spread = s => (Math.random() - .5) * s;
  /* از نقطه‌ی x و y صفحه می‌پرند توی شمارنده */
  function win(n, x = innerWidth / 2, y = innerHeight / 2, g = here, to = null) {
    n = int(n); if (!n) return 0; const pl = seen(), p = pl || to, land = () => pl ? kick(p, 'in') : p.animate([{ scale: 1 }, { scale: 1.1 }, { scale: 1 }], 240), k = Math.min(9, n); if (!p || calm || document.hidden) { n = change(n, g); sync(); if (pl) kick(p, 'in'); snd.win(0); return n; }
    dress(); air += k; n = change(n, g); const r = (p.firstElementChild || p).getBoundingClientRect(), X = r.left + r.width / 2, Y = r.top + r.height / 2;
    for (let i = 0; i < k; i++) {
      const e = flyer(), a = x + spread(46), b = y + spread(36); e.animate([{ transform: `translate(${x}px,${y}px) scale(.2)`, opacity: 0 }, { transform: `translate(${a}px,${b - 26}px) scale(1.1)`, opacity: 1, offset: .28, easing: 'cubic-bezier(.5,0,.8,.6)' }, { transform: `translate(${X}px,${Y}px) scale(.85)`, opacity: 1 }], { duration: 640, delay: i * 55, fill: 'both' }).onfinish = () => { e.remove(); if (!air) return; air--; shown = air ? Math.min(read().n, shown + n / k) : read().n; paint(); land(); snd.win(i); };
    }
    return n;
  }
  /* از شمارنده می‌ریزند پایین؛ اگر x و y بدهی از همان‌جا */
  function lose(n, x, y, g = here) {
    n = -change(-int(n), g); sync(); if (!n) return 0; const p = seen(); snd.lose(n); if (p) kick(p, 'out'); if (calm || document.hidden || !p && x === undefined) return n;
    dress(); const r = p && p.getBoundingClientRect(), X = x === undefined ? r.left + r.width / 2 : x, Y = y === undefined ? r.top + r.height / 2 : y;
    for (let i = 0; i < Math.min(7, n); i++) { const e = flyer(), a = X + spread(130), up = 20 + Math.random() * 46; e.animate([{ transform: `translate(${X}px,${Y}px)`, opacity: 1 }, { transform: `translate(${(X + a) / 2}px,${Y - up}px) rotate(120deg)`, opacity: 1, offset: .35, easing: 'cubic-bezier(.4,0,1,.7)' }, { transform: `translate(${a}px,${Y + 210}px) rotate(340deg) scale(.8)`, opacity: 0 }], { duration: 860, delay: i * 45, fill: 'both' }).onfinish = () => e.remove(); }
    return n;
  }

  /* حسابِ یک دور بازی کنار شمارنده و راهِ مغازه: const draw = ledger(جا, f); draw([[۱۷, 'جمع کردی'], [-۳, 'پول گاز']]) */
  function ledger(host, tap) { dress(); const p = el('p'); host.classList.add('kif-l'); host.append(p); pill(host, tap, 'مغازه'); return (rows, none = 'این دور سکه‌ای جابه‌جا نشد') => { p.replaceChildren(); for (const [n, t] of rows) if (n) { const q = el('span', n > 0 ? 'y' : 'n'); q.append(el('b', '', (n > 0 ? '+' : '−') + fa(Math.abs(n))), ' ' + t); p.append(q); } if (!p.firstChild) p.textContent = none; }; }

  /* ---------- برگه‌ی کشویی: همه‌ی مغازه‌ها و قلکِ صفحه‌ی اول ---------- */
  function sheet(title, done) {
    dress(); const s = el('div', 'kif-s'), box = el('div'), h = el('div', 'kif-h'), x = el('button', 'kif-x'), body = el('div', 'kif-b'), t = el('p', 'kif-t'), root = document.documentElement, was = root.style.overflow, from = document.activeElement; let tt = 0;
    s.setAttribute('role', 'dialog'); s.setAttribute('aria-modal', 'true'); s.setAttribute('aria-label', title); t.setAttribute('role', 'status'); x.type = 'button'; x.setAttribute('aria-label', 'بستن'); x.innerHTML = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>';
    h.append(el('h2', '', title)); const p = pill(h); h.append(x); box.append(h, body, t); s.append(box); document.body.append(s); root.style.overflow = 'hidden'; sync();
    const key = e => { if (e.key === 'Escape') { e.stopPropagation(); close(); } }, close = () => { removeEventListener('keydown', key, true); pills.splice(pills.indexOf(p), 1); s.remove(); root.style.overflow = was; if (done) done(); if (from && from.isConnected) from.focus({ preventScroll: true }); };
    addEventListener('keydown', key, true); x.onclick = close; s.onclick = e => { if (e.target === s) close(); }; for (const k of ['pointerdown', 'pointerup', 'touchstart', 'touchmove']) s.addEventListener(k, e => e.stopPropagation(), { passive: true }); // بازیِ پشتِ برگه این لمس‌ها را نبیند
    return { el: s, body, close, say(m) { t.textContent = m; t.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('on'), 2300); } };
  }
  /* ---------- مغازه: o = { title, note, parts: [{ name, note, goods: [{ id, name, price, sub, pic }] }], have(id), use(id), tap(id, تازه), foot(id, use), done } ----------
     pic: نوشته‌ی HTML یا یک عنصر. have: خریده، use: همین الان استفاده می‌شود، tap: بعد از خرید یا زدن روی چیزی که دارد صدا زده می‌شود؛ اگر نوشته برگرداند نشان داده می‌شود.
     چیزِ مصرفی را هیچ‌وقت have نگو؛ هر بار از نو خریده می‌شود. */
  function shop(o) {
    const all = [], S = sheet(o.title, () => { off(); if (o.done) o.done(); }), B = S.body; if (o.note) B.append(el('p', '', o.note));
    const fill = () => { for (const [g, b] of all) { const have = o.have && o.have(g.id), use = o.use && o.use(g.id); b.className = (have ? 'have' : '') + (use ? ' use' : '') + (!have && read().n < g.price ? ' far' : ''); const f = b.lastChild; if (use || have) f.textContent = o.foot && o.foot(g.id, use) || (use ? 'انتخاب شد' : 'مالِ توئه'); else f.innerHTML = COIN + '<b style="font-weight:400;padding-top:3px">' + (g.price ? fa(g.price) : 'مجانی') + '</b>'; } };
    for (const q of o.parts) {
      if (q.name) B.append(el('h3', '', q.name)); if (q.note) B.append(el('p', '', q.note)); const G = el('div', 'kif-g'); B.append(G);
      for (const g of q.goods) {
        const b = el('button'), i = el('i'); b.type = 'button'; b.dataset.id = g.id; if (typeof g.pic === 'string') i.innerHTML = g.pic; else if (g.pic) i.append(g.pic); b.append(i, el('span', '', g.name)); if (g.sub) b.append(el('small', '', g.sub)); b.append(el('em')); all.push([g, b]); G.append(b);
        b.onclick = () => {
          const have = o.have && o.have(g.id), n = read().n;
          if (!have && n < g.price) { snd.lose(0); S.say(fa(g.price - n) + ' سکه‌ی دیگه لازم داری. تو هر کدوم از بازی‌ها جمع کنی همین‌جا حساب می‌شه.'); if (!calm) b.animate([{ translate: '0' }, { translate: '-7px' }, { translate: '7px' }, { translate: '0' }], { duration: 260 }); return; }
          if (!have && g.price) { lose(g.price); if (!calm) b.animate([{ scale: 1 }, { scale: 1.07 }, { scale: 1 }], { duration: 300 }); }
          const m = o.tap && o.tap(g.id, !have); if (typeof m === 'string') S.say(m); fill();
        };
      }
    }
    const off = Kif.on(fill); fill(); return { ...S, fill };
  }

  read();
  return { get n() { return read().n; }, set n(v) { if (Number.isFinite(+v)) change(int(v) - read().n, here); }, add: (k, g = here) => change(int(k), g), take: (k, g = here) => -change(-int(k), g), can: k => read().n >= k, by: g => (read().by[g] || [0, 0]).slice(), play, last, LAST, on(f) { subs.add(f); return () => subs.delete(f); }, here, KEY, GIFT, COIN, fa, snd, dress, pill, win, lose, sync, ledger, sheet, shop };
})();
