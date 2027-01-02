/* =====================================================================
   تبلیغات: برگه‌ای که با زدنِ تابلوی «تبلیغات» در صفحه‌ی اول باز می‌شود
   هر امکان یک خط در LIST است: id نامِ عکسش در tabligh/ (۴۰۰×۳۲۰؛ اولی پهن است: ۱۰۸۰×۶۰۸)، t عنوان، d توضیح، alt شرحِ عکس.
   یک خط کم یا زیاد شود بقیه‌اش خودش درست می‌شود. @نام در توضیح خودش چپ به راست می‌شود.

   ارتباط فقط تلگرام است: TG. همین آیدی روی بیلبوردِ خالیِ shahr/ و در عکسِ banner.webp هم هست؛ با هم عوض شوند.
   هر چه علامت بخورد در پیام نوشته می‌شود، تا صاحبِ بازی از اول بداند چه می‌خواهند (t.me/…?text=، جدولِ core.telegram.org/api/links).
   نشانیِ مستقیمِ همین برگه، برای فرستادن به کسی که تبلیغ می‌خواهد: ‎…/english-dya-media/#tabligh
   بالای برگه راهِ تبلیغ با سکه هم هست (lib/tablo.js): کوچک، خودکار و بی‌پول. تبلیغِ جدی‌تر همین پیامِ تلگرام است.
   شمارنده‌ها: khane-tabligh زدنِ تابلو، khane-tabligh-payam زدنِ دکمه‌ی پیام
   ===================================================================== */
{
  const TG = 'Salar_khaiiat', LIST = [
    { id: 'banner', t: 'بنر داخل بازی', d: 'بیلبورد، پارچه‌نوشته یا نقاشی دیواری تو خیابون‌های بازی. فقط عکس یا لوگوتون رو بفرستین.', alt: 'بیلبوردِ زردِ «محل تبلیغ شما» کنار میدونِ شهر؛ مردم جلوش بالا و پایین می‌پرن' },
    { id: 'story', t: 'استوری پیج', d: 'استوری با لینک خودتون تو پیج @english_dya.', alt: 'یه استوری که کارگرِ بازی توش تابلوی «تبلیغ شما» رو بالا گرفته' },
    { id: 'safhe', t: 'بنر صفحه‌ی اول', d: 'بالای همین صفحه، قبل از همه‌ی بازی‌ها.', alt: 'بنرِ «بنر شما» زیر اسم بازی‌خونه و بالای بازی‌ها' },
    { id: 'maghaze', t: 'مغازه به اسم شما', d: 'یه مغازه تو بازار بازی، با اسم و رنگ خودتون.', alt: 'مغازه‌ای تو بازار با تابلوی «مغازه‌ی شما»' },
    { id: 'jayeze', t: 'بازدید پیج با جایزه', d: 'دکمه‌ی پیجتون میاد تو بازی؛ هر کی بهش سر بزنه سکه می‌گیره.', alt: 'دکمه‌ی «پیج شما» که ازش سکه می‌ریزه توی قلک' },
  ];
  const CSS = `
.tbl .kif{display:none}.tbl .kif-b{padding-bottom:14px}.tbl .kif-b>p{text-wrap:pretty}.tbl .kif-t{bottom:calc(92px + env(safe-area-inset-bottom,0px))}
.tb-l{display:grid;gap:10px}
.tb-l button{position:relative;display:grid;grid-template-columns:128px minmax(0,1fr);grid-template-rows:1fr auto auto 1fr;column-gap:14px;width:100%;padding:8px;border:0;border-radius:14px;background:#fff;color:inherit;font:500 14.5px/1.65 Vazirmatn,Tahoma,sans-serif;text-align:right;box-shadow:inset 0 -3px 0 #0000001a;cursor:pointer;touch-action:pan-y;-webkit-tap-highlight-color:transparent}
.tb-l img{grid-area:1/1/5/2;align-self:center;display:block;width:100%;height:auto;aspect-ratio:5/4;border-radius:9px;object-fit:cover;background:#cfd4ee}
.tb-l b{grid-area:2/2;font:400 21px/1.3 var(--disp)}.tb-l span{grid-area:3/2;text-wrap:pretty}.tb-l bdi{font-weight:700;white-space:nowrap}
.tb-l button:first-child{grid-template:auto auto auto/minmax(0,1fr);padding-bottom:12px}.tb-l button:first-child img{grid-area:1/1;aspect-ratio:16/9}.tb-l button:first-child b{grid-area:2/1;margin:9px 5px 0;font-size:25px}.tb-l button:first-child span{grid-area:3/1;margin-inline:5px;font-size:15px}.tb-l button:first-child i{grid-area:2/1;margin-top:9px}
.tb-l i{grid-area:2/2;justify-self:end;align-self:center;width:28px;height:28px;margin-inline-end:4px;border-radius:50%;box-shadow:inset 0 0 0 2.500px #14162e59;display:grid;place-items:center}.tb-l b{padding-inline-end:38px}.tb-l i svg{width:19px;height:19px;fill:none;stroke:#fff;stroke-width:3.600;stroke-linecap:round;stroke-linejoin:round;visibility:hidden}
.tb-l [aria-pressed=true]{box-shadow:inset 0 0 0 3.500px var(--plate)}.tb-l [aria-pressed=true] i{background:var(--plate);box-shadow:none}.tb-l [aria-pressed=true] svg{visibility:visible}.tb-l button:active{transform:translateY(1px)}
.tb-c{display:flex;align-items:center;gap:11px;width:100%;min-height:58px;margin:0 0 11px;padding:7px 14px 9px;border:0;border-radius:14px;background:var(--lamp);color:inherit;box-shadow:inset 0 -4px 0 var(--lamp2);font:800 15px/1.55 Vazirmatn,Tahoma,sans-serif;text-align:right;cursor:pointer;touch-action:manipulation}.tb-c .kif-c{width:34px;height:34px}.tb-c b{display:block;font:400 21px/1.25 var(--disp)}
.tb-f{flex:none;display:flex;gap:9px;padding:11px 14px calc(13px + env(safe-area-inset-bottom,0px));border-top:2px solid #14162e1f}
.tb-f a{flex:1;display:flex;align-items:center;justify-content:center;gap:12px;min-height:60px;padding:4px 10px 8px;border-radius:16px;background:var(--ink);color:var(--lamp);box-shadow:inset 0 -5px 0 #0000004d;font:400 24px/1.15 var(--disp);text-decoration:none;text-align:center;touch-action:manipulation}.tb-f a svg{flex:none;width:30px;height:30px}.tb-f a bdi{display:block;font:700 13.500px/1.4 Vazirmatn,Tahoma,sans-serif;color:#fff}
.tb-f button{flex:none;min-width:84px;border:0;border-radius:16px;padding:0 12px 4px;background:#fff;color:inherit;box-shadow:inset 0 -5px 0 #0000001a;font:800 14.500px/1.4 Vazirmatn,Tahoma,sans-serif;cursor:pointer;touch-action:manipulation}.tb-f a:active,.tb-f button:active{transform:translateY(2px)}
.tb-f a:focus-visible{outline:3px solid var(--plate);outline-offset:2px;border-radius:16px}
@media (max-width:350px){.tb-l button{grid-template-columns:104px minmax(0,1fr);column-gap:11px}.tb-l b{font-size:19px}.tb-f a{font-size:21px;gap:8px}.tb-f button{min-width:70px;padding-inline:8px}}`;
  const ad = document.getElementById('ad'), el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  const pic = o => `tabligh/${o.id}.webp`, sel = new Set(), web = () => `https://t.me/${TG}?text=` + encodeURIComponent('سلام، برای تبلیغ تو بازی‌خونه پیام می‌دم.\n' + (sel.size ? 'می‌خوام: ' + LIST.filter(o => sel.has(o.id)).map(o => o.t).join('، ') + '\n' : '') + 'پیج یا سایتم: ');
  let S = null, mine = false, styled = false; // mine: این برگه خودش یک قدم به تاریخچه‌ی مرورگر اضافه کرده، پس دکمه‌ی برگشتِ گوشی هم می‌بنددش

  function open(push) {
    if (S) return; if (!styled) { styled = true; document.head.append(el('style', '', CSS)); } mine = push; if (push) history.pushState(null, '', '#tabligh');
    const s = S = Kif.sheet('تبلیغ تو بازی‌خونه', () => { S = null; if (location.hash !== '#tabligh') return; if (mine) history.back(); else history.replaceState(null, '', location.pathname); });
    const L = el('div', 'tb-l'), F = el('div', 'tb-f'), go = el('a'), cp = el('button', '', 'کپی آیدی'), id = el('bdi', '', '@' + TG), w = el('span', '', 'پیام تو تلگرام'); s.el.classList.add('tbl');
    LIST.forEach((o, i) => {
      const b = el('button'), m = new Image(...(i ? [400, 320] : [1080, 608])), d = el('span'), k = el('i'); b.type = 'button'; m.src = pic(o); m.alt = o.alt; k.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.500l4.700 4.700L19 7.500"/></svg>';
      for (const p of o.d.split(/(@\w+)/)) if (p[0] === '@') { const h = el('bdi', '', p); h.dir = 'ltr'; d.append(h); } else d.append(p);
      b.setAttribute('aria-pressed', sel.has(o.id)); b.append(m, el('b', '', o.t), d, k); L.append(b); b.onclick = () => { if (!sel.delete(o.id)) sel.add(o.id); b.setAttribute('aria-pressed', sel.has(o.id)); go.href = web(); };
    });
    s.body.append(el('p', '', 'هر کدوم رو می‌خواین علامت بزنین؛ تو پیامتون نوشته می‌شه. قیمت و زمانش رو تو تلگرام هماهنگ می‌کنیم.'), L);
    if (window.Tablo) { const c = el('button', 'tb-c'), x = el('span', '', 'تبلیغِ پیجت رو خودت بذار، همین الان'); c.type = 'button'; c.innerHTML = Kif.COIN; x.prepend(el('b', '', 'سکه داری؟')); c.append(x); c.onclick = () => { const had = mine; history.replaceState(null, '', '#agahi'); s.close(); Tablo.open(had ? 'ja' : false); }; s.body.prepend(c); } // تبلیغِ کوچکِ بازیکن‌ها با سکه: lib/tablo.js
    id.dir = 'ltr'; w.append(id); go.innerHTML = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.500 3 2 6.700 2 11.300c0 2.600 1.500 4.900 3.700 6.400L5 21.500l4.300-2.200c.9.200 1.800.3 2.700.3 5.500 0 10-3.700 10-8.300S17.500 3 12 3z"/></svg>'; go.append(w); go.href = web(); go.target = '_blank'; go.rel = 'noopener'; go.onclick = () => hit('tabligh-payam');
    cp.type = 'button'; cp.onclick = async () => { try { await navigator.clipboard.writeText('@' + TG); s.say('آیدی کپی شد.'); } catch (e) { s.say('آیدی تلگرام: \u2066@' + TG + '\u2069'); } };
    F.append(go, cp); s.el.firstChild.append(F);
  }

  ad.setAttribute('aria-haspopup', 'dialog'); ad.onclick = e => { e.preventDefault(); hit('tabligh'); open(true); };
  addEventListener('popstate', () => { if (location.hash === '#tabligh') open(false); else if (S) S.close(); });
  if (location.hash === '#tabligh') open(false);
  // عکس‌ها (روی هم ۱۳۰ کیلوبایت) همین که تابلو به چشم آمد می‌آیند، تا برگه خالی باز نشود
  if ('IntersectionObserver' in window) { const o = new IntersectionObserver(e => { if (!e.some(x => x.isIntersecting)) return; o.disconnect(); for (const x of LIST) new Image().src = pic(x); }); o.observe(ad); }
}
