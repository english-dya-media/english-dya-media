/* =====================================================================
   نصب بازی‌خونه روی گوشی، تکه‌ی دوم؛ تکه‌ی اول (Nasb) بالای index.html است
   اندروید و کامپیوتر: پنجره‌ی نصبِ خودِ مرورگر با همان یک لمس باز می‌شود (beforeinstallprompt).
     کروم‌های قبل از ۱۳۳ این رویداد را چند ثانیه بعد از اولین لمس می‌دهند؛ تا آن موقع راهِ منوی مرورگر نشان داده می‌شود.
   آیفون: اپل به هیچ سایتی اجازه‌ی نصب با یک لمس نمی‌دهد. برگه‌ای باز می‌شود با همان دکمه‌هایی که در نسخه‌ی خودِ کاربر هست.
   داخل اینستاگرام، تلگرام و…: آن‌جا نصب نمی‌شود، پس اول صفحه در مرورگر اصلی باز می‌شود.

   برنامه‌ی نصب‌شده‌ی آیفون و مرورگرِ داخل اینستاگرام حافظه‌ی جدا دارند. سکه‌ها و رکوردها فشرده می‌شوند و در نشانی، بعد از #،
   همراه می‌روند؛ آن بخش از نشانی به هیچ سروری فرستاده نمی‌شود. روی اندروید حافظه‌ی برنامه و مرورگر یکی است.
   ===================================================================== */
{
  const ua = navigator.userAgent, root = document.documentElement, btn = document.getElementById('nasb'), page = location.origin + location.pathname, base = location.pathname + (location.hash === '#test' ? '#test' : ''), $e = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  const droid = /Android/i.test(ua), inApp = /Instagram|Barcelona|FBAN|FBAV|FB_IAB|Line\/|musical_ly|TikTok|Snapchat|Twitter|Telegram|MicroMessenger|LinkedInApp|GSA\/|; wv\)/i.test(ua) || 'TelegramWebviewProxy' in window || Nasb.ios && !/Safari\//.test(ua);
  const ls = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) {} return null; };

  /* ---------- چیزهایی که همراه می‌رود ---------- */
  let kit = '';
  async function pack() {
    try {
      const d = {}; for (const k of Object.keys(localStorage)) if (!/^khane-(amar|amad|nasb)/.test(k) && localStorage[k].length < 2e4) d[k] = localStorage[k];
      let b = new TextEncoder().encode(JSON.stringify({ t: Date.now(), d })), z = 0; if (window.CompressionStream) try { b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer()); z = 1; } catch (e) {}
      let s = ''; for (const c of b) s += String.fromCharCode(c); kit = '#bia=' + (inApp ? 'b' : 'a') + z + btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    } catch (e) { kit = inApp ? '#nasb' : ''; }
  }

  /* ---------- شکل‌ها ---------- */
  const G = {
    share: '<svg viewBox="0 0 24 24"><path d="M12 15V3.500M8 7l4-4 4 4M8 10.500H5.500V21h13V10.500H16"/></svg>', plus: '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.500v7M8.500 12h7"/></svg>',
    lines: '<svg viewBox="0 0 24 24"><path d="M4.500 7h15M4.500 12h15M4.500 17h9"/></svg>', dots: '<svg viewBox="0 0 24 24" class="f"><circle cx="5" cy="12" r="2.200"/><circle cx="12" cy="12" r="2.200"/><circle cx="19" cy="12" r="2.200"/></svg>',
    vdots: '<svg viewBox="0 0 24 24" class="f"><circle cx="12" cy="5" r="2.200"/><circle cx="12" cy="12" r="2.200"/><circle cx="12" cy="19" r="2.200"/></svg>', tabs: '<svg viewBox="0 0 24 24"><rect x="4" y="8" width="12" height="12" rx="3"/><path d="M8.500 4.500H17A2.500 2.500 0 0 1 19.500 7v8.500"/></svg>', back: '<svg viewBox="0 0 24 24"><path d="M14.500 5.500 8 12l6.500 6.500"/></svg>', fwd: '<svg viewBox="0 0 24 24"><path d="M9.500 5.500 16 12l-6.500 6.500"/></svg>', book: '<svg viewBox="0 0 24 24"><path d="M12 6.500C10 5 7 4.500 3.500 5v13.500C7 18 10 18.500 12 20c2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500V20"/></svg>', open: '<svg viewBox="0 0 24 24"><path d="M13.500 4.500h6v6M19.500 4.500 11 13M10 5.500H5.500v13h13V14"/></svg>'
  };
  /* نوار مرورگر؛ دکمه‌ای که باید زده شود روشن است. چیدمانش همیشه چپ به راست است */
  const bar = (...k) => { const b = $e('div', 'br'); b.dir = 'ltr'; for (const x of k) { const i = $e('i', x[0] === '!' ? 'on' : x === 'url' ? 'u' : ''); if (x === 'url') i.textContent = 'github.io'; else i.innerHTML = G[x.replace('!', '')]; b.append(i); } return b; };
  /* یک قدم: [شکل، نوشته‌ی دکمه همان‌طور که در گوشی هست، توضیح، توضیح ریز] */
  const steps = list => { const o = $e('ol', 'st'); for (const [pic, en, fa, tip] of list) { const l = $e('li'), t = $e('div'); if (en) for (const x of [].concat(en)) { const b = $e('bdi', 'en'); if (G[pic]) b.innerHTML = G[pic]; b.append(x); if (/[a-z]/i.test(x)) b.dir = 'ltr'; t.append(b); } if (fa) t.append($e('p', '', fa)); if (typeof pic !== 'string' && pic) t.append(pic); if (tip) t.append($e('small', '', tip)); l.append(t); o.append(l); } return o; };
  const open = (title, done) => { const s = Kif.sheet(title, done); s.el.classList.add('nsb'); return s; };
  const face = t => { const d = $e('div', 'fc'), i = new Image(68, 68); i.src = 'icon-192.png'; i.alt = ''; d.append(i, $e('p', '', t)); return d; };
  const copy = s => { const b = $e('button', 'cp', 'لینک رو کپی کن'); b.type = 'button'; b.onclick = async () => { try { await navigator.clipboard.writeText(page); s.say('کپی شد. تو مرورگرت بچسبونش.'); } catch (e) { s.say(page.replace('https://', '')); } }; return b; };

  /* ---------- آیفون ---------- */
  function apple() {
    const v = +(/Version\/(\d+)/.exec(ua) || [])[1] || 0, chrome = /CriOS/.test(ua), other = /FxiOS|EdgiOS|OPiOS|OPT\/|DuckDuckGo|Ddg\//.test(ua), pad = !/iP(hone|od)/.test(ua);
    const s = open('نصب روی گوشی', () => history.replaceState(null, '', base)); if (kit) history.replaceState(null, '', location.pathname + kit);
    if (!document.querySelector('link[rel=manifest]')) document.head.append(Object.assign($e('link'), { rel: 'manifest', href: 'manifest-iphone.webmanifest' }));
    const first = chrome ? [bar('url', '!share'), '', 'بالای صفحه، کنار آدرس، این رو بزن:'] : other ? ['share', 'Share', 'تو منوی مرورگرت پیداش کن.'] : pad ? [bar('back', 'url', '!share'), '', 'بالای صفحه این رو بزن:'] : v > 26 ? [bar('!lines', 'url', 'tabs'), '', 'پایین صفحه، سمت چپِ آدرس، این رو بزن:'] : v === 26 ? [bar('back', 'url', '!dots'), '', 'پایین صفحه، سمت راستِ آدرس، این رو بزن:'] : [bar('back', 'fwd', '!share', 'book', 'tabs'), '', 'پایین صفحه این رو بزن:'];
    s.body.append(face('اپل اجازه‌ی نصب با یه لمس رو به هیچ سایتی نمی‌ده. این‌ها رو به ترتیب بزن:'), steps([first, ...(!chrome && !other && !pad && v > 25 ? [['share', 'Share', '', 'خودش پایین صفحه بود؟ از همین شروع کن.']] : []), ['plus', 'Add to Home Screen', '', 'نبود؟ لیست رو بکش بالا یا View More رو بزن.'], ['', 'Add', 'بالای صفحه، سمت راست. تموم!', 'اگه Open as Web App رو دیدی، روشن بمونه.']]));
  }

  /* ---------- اندروید، وقتی مرورگر پنجره‌ی نصب را نداده ---------- */
  const FA = /^fa/i.test(navigator.language); // نوشته‌های منو به زبانِ خودِ گوشی؛ از ترجمه‌ی رسمیِ کروم برداشته شده
  const hand = () => /Firefox\//.test(ua) ? steps([[bar('url', '!vdots'), '', 'کنار آدرس این رو بزن:'], ['', 'More', ''], ['', 'Add app to Home screen', '']]) : steps([[bar('url', '!vdots'), '', 'بالای صفحه این رو بزن:'], ['', FA ? ['نصب و ایجاد میان‌بر', 'افزودن به صفحه اصلی'] : ['Install and create shortcut', 'Add to Home screen'], '', 'هر کدوم که بود.'], ['', FA ? 'نصب' : 'Install', '']]);
  // tap: همین الان دکمه زده شده؛ اگر رویداد تا چند ثانیه برسد پنجره‌ی نصب خودش باز می‌شود. رویداد بعد از کامل شدنِ صفحه می‌آید، پس روی اینترنت کند صبر لازم است
  function sheet(tap) {
    let t = 0, over = false; const s = open('نصب روی گوشی', () => { over = true; Nasb.on = null; clearTimeout(t); }), go = $e('button', 'go'), box = $e('div'); go.type = 'button'; s.body.append(box);
    const face1 = () => { go.disabled = !Nasb.ev; go.textContent = Nasb.ev ? 'نصب کن' : 'یه لحظه…'; box.replaceChildren(face('آیکونش میاد کنار اپ‌هات و تمام‌صفحه باز می‌شه.'), go); };
    const last = () => { if (!over && !Nasb.ev) box.replaceChildren(face('از منوی مرورگرت نصبش کن:'), hand()); }, arm = () => { if (!over) t = setTimeout(last, 3500); };
    Nasb.on = () => { clearTimeout(t); if (tap && navigator.userActivation && navigator.userActivation.isActive) { s.close(); ask(); } else face1(); };
    go.onclick = async () => { if (await ask()) s.close(); }; face1(); if (!Nasb.ev) { if (/Firefox\//.test(ua)) last(); else if (document.readyState === 'complete') arm(); else addEventListener('load', arm, { once: true }); }
  }

  /* ---------- داخل اینستاگرام و بقیه ---------- */
  /* راهِ بیرون رفتن از هر برنامه (جدولِ github.com/shalanah/inapp-debugger، ۲۷ دسامبر ۲۰۲۶). فقط وسطِ یک لمس کار می‌کند؛ برای تیک‌تاک و توییترِ آیفون راهی نیست */
  function way() {
    const u = page + kit; if (droid) return 'intent://' + u.replace(/^https?:\/\//, '') + '#Intent;scheme=' + location.protocol.slice(0, -1) + ';end';
    const own = /Barcelona/i.test(ua) ? 'barcelona' : /Instagram/i.test(ua) ? 'instagram' : /Messenger/i.test(ua) && !/MicroMessenger/i.test(ua) ? 'fb-messenger' : '';
    return own ? own + '://extbrowser/?url=' + encodeURIComponent(u) : /musical_ly|TikTok|Twitter|Snapchat|MicroMessenger/i.test(ua) ? '' : 'x-safari-' + u;
  }
  const leave = () => { const w = way(); if (!w) return; if (w[0] === 'x' && /FBA[NV]|FB_IAB/.test(ua)) window.open(w); else location.href = w; };
  function inside() {
    const s = open('اول تو مرورگر بازش کن', () => history.replaceState(null, '', base)), out = way(); history.replaceState(null, '', location.pathname + kit);
    if (out) { const b = $e('button', 'go', 'باز کردن تو مرورگر'); b.type = 'button'; b.onclick = leave; s.body.append(face('از داخل این برنامه نمی‌شه نصب کرد. تو مرورگر باز می‌شه و همون‌جا نصبش می‌کنی. اگه اجازه خواست، قبول کن.'), b, $e('h3', '', 'باز نشد؟')); } else s.body.append(face('از داخل این برنامه نمی‌شه نصب کرد. این‌ها رو به ترتیب بزن:'));
    s.body.append(steps([[bar('url', '!dots'), '', 'بالای صفحه این رو بزن:'], ['open', 'Open in external browser', '', 'شاید نوشته باشه Open in ' + (droid ? 'Chrome' : 'Safari') + '.'], ['', '', 'صفحه که باز شد، «نصب روی گوشی» رو بزن.']]), copy(s));
  }

  /* ---------- پنجره‌ی نصبِ خودِ مرورگر ---------- */
  async function ask() {
    const e = Nasb.ev; if (!e) return false; Nasb.ev = null; // اگر رد کند، مرورگر خودش رویداد تازه می‌فرستد
    try { e.prompt(); if ((await e.userChoice).outcome === 'accepted') { done(); return true; } } catch (x) { Nasb.ev = Nasb.ev || e; sheet(); }
    return false;
  }
  const shod = $e('p', 'shod'); shod.setAttribute('role', 'status');
  const hide = () => root.classList.remove('nasbi');
  function done() { hide(); Nasb.ev = null; ls('khane-nasbshod', '1'); shod.textContent = droid ? 'نصب شد! آیکونش میاد رو صفحه‌ی گوشیت.' : 'نصب شد!'; document.querySelector('.roof').append(shod); setTimeout(() => shod.remove(), 9000); }

  if (Nasb.app) { if (!ls('khane-nasb')) { ls('khane-nasb', '1'); hit('nasb'); } } else {
    if (Nasb.ios || inApp) {
      pack(); Kif.on(pack); btn.addEventListener('pointerdown', pack); // با دکمه‌ی برگشت از یک بازی آمده: آیفون نشانی را فقط یک بار از مانیفست برمی‌دارد، پس صفحه از نو باز شود
      addEventListener('pageshow', e => { if (!e.persisted) return; if (Nasb.ios && document.querySelector('link[rel=manifest]')) location.reload(); else pack(); });
    }
    btn.onclick = () => {
      if (inApp) { inside(); leave(); return; } if (Nasb.ios) return void pack().then(apple);
      if (Nasb.ev) ask(); else sheet(true);
    };
    addEventListener('appinstalled', done);
    // رویداد فقط وقتی می‌آید که نصب نباشد؛ پس اگر برنامه را پاک کرده باشد دکمه برمی‌گردد. روی کامپیوتر هم دکمه با همین رویداد پیدا می‌شود
    const offer = () => { if (!droid) btn.lastChild.textContent = 'نصب'; ls('khane-nasbshod', ''); root.classList.add('nasbi'); }; if (Nasb.ev) offer(); addEventListener('beforeinstallprompt', offer);
    if (!Nasb.ios && navigator.getInstalledRelatedApps) navigator.getInstalledRelatedApps().then(a => { if (a.length) { hide(); ls('khane-nasbshod', '1'); } }).catch(() => {});
    if (location.hash === '#nasb') { history.replaceState(null, '', base); if (!inApp) { if (Nasb.ios) pack().then(apple); else if (droid) sheet(); } }
  }
  if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
}
