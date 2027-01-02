/* =====================================================================
   مهمونی: یک نفر گوشی را روی پیشانی می‌گذارد و بقیه کلمه را ادا درمی‌آورند (pish)، یا گوشی دستِ بازیگر است (dast)؛
   «توضیح» هم هست: به‌جای ادا، به انگلیسی توضیح می‌دهند.
   سر را پایین بیاوری یعنی درست گفتم، بالا ببری یعنی رد. گوشیِ بی‌حسگر: نیمه‌ی راستِ صفحه درست، نیمه‌ی چپ رد.
   نوبت‌ها: amade ← adad (۳ ۲ ۱) ← nobat ← natije ← تیمِ بعد … ← sakoo
   ===================================================================== */
window.Mehmooni = (() => {
  const TIM = [['تیمِ قرمز', '#c4202f'], ['تیمِ آبی', '#1f5fae'], ['تیمِ سبز', '#1f7a4a'], ['تیمِ بنفش', '#6a3aa0']], SAT = ['آسون', 'متوسط', 'سخت', 'قاطی'], P = { b: null, on: false, rot: 0, hold: false };
  const price = b => b.ghey, mine = b => !b.ghey || Store.own.includes('b-' + b.id), bar = () => Store.bar;

  /* ---------- حسگرِ گوشی: u چقدر صفحه رو به سقف است (۱) یا رو به زمین (-۱)؛ teta بالای دنیا کدام طرفِ گوشی است ---------- */
  const Hes = {
    ok: false, on: false, u: 0, teta: 0, arm: false, n: 0,
    f(e) { if (e.beta === null || e.gamma === null) return; const b = e.beta * PI / 180, g = e.gamma * PI / 180, H = Hes; H.n++; H.ok = true; H.u = cos(b) * cos(g); H.x = -cos(b) * sin(g); H.y = sin(b); H.teta = atan2(H.x, H.y) * 180 / PI; },
    async ask() { // روی آیفون باید همین زیرِ دستِ بازیکن پرسیده شود
      const D = window.DeviceOrientationEvent; if (!D) return false; try { if (D.requestPermission) { const r = await D.requestPermission(); if (r !== 'granted') return false; } } catch (e) { return false; }
      if (!this.on) { addEventListener('deviceorientation', this.f); this.on = true; } const t0 = performance.now(); this.n = 0; while (performance.now() - t0 < 900 && !this.n) await new Promise(r => setTimeout(r, 60)); return this.ok = this.n > 0;
    },
    off() { if (this.on) { removeEventListener('deviceorientation', this.f); this.on = false; } },
    /* صفحه نسبت به چشمِ تماشاچی چند ربع چرخیده؟ خودِ مرورگر شاید قبلاً چرخانده باشد */
    rot() { const a = screen.orientation && typeof screen.orientation.angle === 'number' ? screen.orientation.angle : +window.orientation || 0; return ((round((this.teta - a) / 90) * 90) % 360 + 360) % 360; },
  };
  let lock = null; async function bidar(v) { try { if (v) { if (navigator.wakeLock && !lock) { lock = await navigator.wakeLock.request('screen'); lock.addEventListener('release', () => { lock = null; }); } } else if (lock) { const l = lock; lock = null; await l.release(); } } catch (e) { lock = null; } }

  /* ---------- بسته‌ها ---------- */
  const GHATI = { id: 'ghati', name: 'قاطی‌پاتی', rang: '#2a1522', mim: 67, lahze: 2.2, ghey: 0 }, words = b => b.id === 'ghati' ? BASTE.filter(mine).flatMap(q => q.L) : b.L;
  function baste(from) {
    UI.hide(); G.st = 'list'; G.cover = true; $('bst').hidden = false; $('bsL').replaceChildren(...[GHATI, ...BASTE].map(b => { const e = document.createElement('button'), o = mine(b); e.innerHTML = `<div class="im" style="--c:${b.rang}"><img alt="" style="opacity:0;transition:opacity .2s"></div>${o ? '' : `<span class="pr">${Kif.COIN}${faN(price(b))}</span>`}<b>${b.name}</b><small>${b.id === 'ghati' ? 'از همه‌ی بسته‌های باز' : faN(b.L.length) + ' کلمه'}</small>`; e.onclick = () => { SFX.init(); SFX.tapUi(); if (mine(b)) return tanzim(b); kharid(b); }; axe(e.querySelector('img'), () => mimPic(b.mim, b.lahze)); return e; }));
  }
  async function kharid(b) { if (Kif.n < b.ghey) { SFX.boing(); $('dH').textContent = 'سکه‌ات کمه'; $('dP').textContent = `«${b.name}» ${faN(b.ghey)} تا سکه می‌خواد و ${faN(Kif.n)} تا داری. مرحله‌های تنهایی رو بازی کن، زود جمع می‌شه.`; $('dY').innerHTML = '<span>بریم تنهایی</span>'; $('dT').style.visibility = 'hidden'; $('dN').textContent = 'باشه'; $('deal').hidden = false; $('dY').onclick = () => { $('deal').hidden = true; $('dT').style.visibility = ''; edame('nm'); }; $('dN').onclick = () => { $('deal').hidden = true; $('dT').style.visibility = ''; }; return; } if (await deal(`«${b.name}» رو باز کنم؟`, `${faN(b.L.length)} کلمه و عبارتِ تازه. مثلاً: ${b.L[1].fa}، ${b.L[16].fa}، ${b.L[30].fa}.`, b.ghey, 0, 'باز کن', 'بعداً')) { Kif.lose(b.ghey); Store.own.push('b-' + b.id); Store.save(); SFX.buy(); baste(); tanzim(b); } }

  /* ---------- تنظیم ---------- */
  function tanzim(b) {
    P.b = b; const o = bar(); $('tnz').hidden = false; $('tnz').querySelector('.im').style.setProperty('--c', b.rang); $('tnz').querySelector('img').src = mimPic(b.mim, b.lahze); $('tT').textContent = b.name; $('tS').textContent = `${faN(words(b).length)} کلمه`; const R = [['بازی', 'j', [['mim', 'گوشی روی پیشونی'], ['dast', 'دستِ بازیگر'], ['tozih', 'توضیح به انگلیسی']]], ['چند تیم؟', 't', [[1, 'بی‌تیم'], [2, 'دو'], [3, 'سه'], [4, 'چهار']]], ['هر نوبت', 's', [[60, '۶۰ ثانیه'], [90, '۹۰'], [120, '۱۲۰']]], ['کلمه‌ها', 'l', SAT.map((t, i) => [i, t])]];
    const dr = () => { $('tG').replaceChildren(...R.map(([n, k, L]) => { const d = document.createElement('div'); d.className = 'sg'; const s = document.createElement('span'), q = document.createElement('div'); s.textContent = n; q.append(...L.map(([v, t]) => { const e = document.createElement('button'); e.textContent = t; e.className = o[k] === v ? 'on' : ''; e.setAttribute('aria-pressed', o[k] === v); e.onclick = () => { SFX.init(); SFX.tapUi(); o[k] = v; Store.save(); dr(); }; return e; })); d.append(s, q); return d; })); }; dr(); SFX.load('omumi'); if (b.id !== 'ghati') SFX.load(b.id);
  }
  function start() { const o = bar(), b = P.b; wipe(); led0(); Count.round(); G.st = 'party'; G.last = () => { P.b = b; start(); }; P.T = o.t; P.R = o.t > 1 ? 2 : 1; P.r = 0; P.i = 0; P.sc = Array(o.t).fill(0); P.used = new Set(); P.all = []; G.cover = true; SFX.music(true, 1, .3, 'menu'); amade(); }
  /* از ته برداشته می‌شود: اول کلمه‌های همان سطح، بعد بقیه‌ی بسته؛ تا بسته تمام نشده هیچ کلمه‌ای برای تیمِ بعدی تکراری نیست */
  function bag() { const l = bar().l, A = words(P.b); let k = A.filter(q => !P.used.has(q.w)); if (k.length < 12) { P.used.clear(); k = A; } const mal = q => l === 3 || q.l === l; return [...shuffle(k.filter(q => !mal(q))), ...shuffle(k.filter(mal))]; }

  /* ---------- آماده شدن ---------- */
  const IC = { down: '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#12805f"/><path d="M24 11v23M14 25l10 10 10-10" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', up: '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#d8641a"/><path d="M24 37V14M14 23l10-10 10 10" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', mask: '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#fff4ea"/><ellipse cx="17" cy="20" rx="3" ry="4.500" fill="#2a1522"/><ellipse cx="31" cy="20" rx="3" ry="4.500" fill="#2a1522"/><path d="M15 31q9 7 18 0" stroke="#c4202f" stroke-width="3.600" fill="none" stroke-linecap="round"/></svg>', say: '<svg viewBox="0 0 48 48"><path d="M6 10h36v22H24L13 42V32H6z" fill="#fff4ea" stroke="#fff4ea" stroke-width="4" stroke-linejoin="round"/><path d="M14 18h20M14 25h13" stroke="#c4202f" stroke-width="3.600" stroke-linecap="round"/></svg>', chs: '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#fff4ea"/><path d="M8 24s6-10 16-10 16 10 16 10-6 10-16 10S8 24 8 24z" fill="none" stroke="#2a1522" stroke-width="3.400"/><circle cx="24" cy="24" r="5.500" fill="#c4202f"/></svg>' };
  function amade() {
    const o = bar(), t = P.T > 1 ? TIM[P.i] : null, E = $('amd'), d = o.j === 'dast', li = (i, s) => `<li>${IC[i]}<span>${s}</span></li>`; UI.hide(); P.off = false; $('home').style.display = ''; E.className = ''; E.style.setProperty('--c', t ? t[1] : P.b.rang === '#2a1522' ? '#7d1322' : P.b.rang); E.hidden = false; const first = P.r === 0 && P.i === 0;
    E.innerHTML = `<img alt="" src="${d ? mimPic(68, 1) : pishPic()}"><h2>${t ? 'نوبتِ ' + t[0] : 'آماده‌این؟'}</h2><ol>${d ? li('chs', 'بازیگر کلمه رو می‌بینه؛ فقط خودش!') + li('mask', 'بدونِ حرف و صدا ادا درمیاره، بقیه به انگلیسی می‌گن.') : li('say', 'یه نفر گوشی رو افقی می‌ذاره روی پیشونیش، صفحه‌اش رو به بقیه.') + (o.j === 'tozih' ? li('mask', 'بقیه به انگلیسی توضیح می‌دن، بی‌اون‌که خودِ کلمه رو بگن.') : li('mask', 'بقیه بی‌صدا ادا درمیارن، اون به انگلیسی حدس می‌زنه.')) + li('down', 'درست گفت، سرش رو بیاره پایین.') + li('up', 'بلد نبود، سرش رو ببره بالا تا رد بشه.')}</ol><button class="big">${first ? 'شروع' : 'آماده‌ایم'}</button>`; if (t) SFX.voice('nobat' + P.i, 1, true);
    E.querySelector('.big').onclick = async () => { SFX.init(); SFX.tapUi(); if (d) { Hes.ok = false; return adad(); } const q = Hes.ask(); pishooni('ask'); const ok = await q; if (G.st !== 'party' || P.w !== 'ask') return; if (ok) P.w = 'pish'; else adad(); };
  }
  /* صبر تا گوشی واقعاً روی پیشانی برود: صفحه عمودی بماند. ask یعنی هنوز منتظرِ اجازه‌ی حسگریم؛ دکمه در هر دو حال بازی را راه می‌اندازد، چون بعضی اپ‌ها هیچ‌وقت جواب نمی‌دهند */
  function pishooni(w = 'pish') { const E = $('amd'); E.className = 'sb'; E.innerHTML = '<h2>گوشی رو بذار روی پیشونیت</h2><p>صفحه‌اش رو به بقیه باشه. خودش می‌شماره.</p><button class="btn" style="margin-top:3vh">شروع نشد؟ بزن این‌جا</button>'; E.querySelector('button').onclick = () => { SFX.init(); if (P.w === 'pish' || P.w === 'ask') adad(); }; $('home').style.display = 'none'; P.wt = 0; P.w = w; }
  async function adad() { const E = $('amd'), k = $('home'); k.style.display = 'none'; P.w = ''; E.className = 'sb'; E.hidden = false; P.rot = Hes.ok ? Hes.rot() : 0; for (const n of [3, 2, 1]) { E.innerHTML = `<div class="sh3" style="rotate:${P.rot}deg;animation:an .25s">${faN(n)}</div>`; SFX.se(0); if (bar().j !== 'dast') buzz(30); await wait(.8); } SFX.se(1); nobat(); }

  /* ---------- یک نوبت ---------- */
  function nobat() {
    const o = bar(); UI.hide(); $('home').style.display = 'none'; P.on = true; P.hold = false; P.L = []; P.q = bag(); P.t = o.s; P.d = o.j === 'dast'; P.arm = false; P.rad = 0; $('krt').hidden = false; $('krt').className = ''; bidar(true); SFX.music(true, 1, .16, 'tond'); if (P.b.id === 'ghati') for (const b of BASTE) if (mine(b)) SFX.load(b.id); next();
  }
  function next() { P.c = P.q.pop() || bag()[0]; P.used.add(P.c.w); P.w = 'bazi'; $('krt').className = P.t <= 10 ? 'hot' : ''; const b = BASTE.find(q => q.id === P.c.b) || P.b; $('krt').style.setProperty('--c', P.T > 1 ? TIM[P.i][1] : b.rang); kart(`<div class="w">${esc(P.c.w)}</div><div class="f">${P.c.fa}</div>`); }
  /* کارت را می‌کشد و اندازه‌ی نوشته را پیدا می‌کند؛ از آن طرفِ اتاق هم خوانده شود */
  function kart(html, kl) {
    const E = $('krt'), c = E.querySelector('.ch'), r = P.d ? 0 : P.rot, side = r % 180 !== 0, w = side ? viewH : viewW, h = side ? viewW : viewH, got = P.L.filter(x => x.ok).length; c.style.cssText = `width:${w}px;height:${h}px;rotate:${r}deg`; c.innerHTML = kl ? `<div class="kl"><div>${html}</div></div>` : `<div class="tm"><b>${faN(Math.ceil(P.t))}</b><i>${faN(got)} تا</i></div>${html}` + (P.d || Hes.ok ? '' : '<div class="lp"><span>این نیمه: درست گفت</span><span>این نیمه: رد</span></div>'); c.style.paddingBottom = P.d ? '120px' : ''; const tm = c.querySelector('.tm'); if (tm) tm.style.cssText = r === 0 ? 'padding-left:78px' : r === 270 ? 'padding-right:78px' : ''; /* جای دکمه‌ی توقف */ const W = c.querySelector('.w'); if (W) { W.style.maxWidth = w * .95 + 'px'; let lo = 18, hi = min(h * .5, w * .34); for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2; W.style.fontSize = m + 'px'; const fa = W.nextElementSibling; fa.style.fontSize = clamp(m * .42, 20, 54) + 'px'; if (W.offsetHeight + fa.offsetHeight < h * (P.d ? .48 : side ? .7 : .56) && !long(W, w * .93)) lo = m; else hi = m; } W.style.fontSize = lo + 'px'; W.nextElementSibling.style.fontSize = clamp(lo * .42, 20, 54) + 'px'; }
    let d = E.querySelector('.do'); if (P.d && !kl) { if (!d) { d = document.createElement('div'); d.className = 'do'; d.innerHTML = '<button>رد</button><button>گفتن!</button>'; d.firstElementChild.onclick = () => { SFX.init(); javab(false); }; d.lastElementChild.onclick = () => { SFX.init(); javab(true); }; E.append(d); } d.hidden = false; } else if (d) d.hidden = true;
  }
  /* بلندترین کلمه‌ی عبارت در یک خط جا می‌شود؟ */
  const mes = document.createElement('canvas').getContext('2d'); function long(W, w) { const s = parseFloat(W.style.fontSize); mes.font = `900 ${s}px Vazirmatn, system-ui, sans-serif`; return Math.max(...W.textContent.split(' ').map(t => mes.measureText(t).width)) * 1.05 > w; }
  const goo = q => SFX.voice('w' + q.i, 1, false, q.b);
  async function javab(ok) {
    if (P.w !== 'bazi') return; P.w = 'vasat'; const q = P.c; P.L.push({ q, ok }); if (ok && window.Mamur) Mamur.kard('hads'); $('krt').className = ok ? 'y' : 'n'; buzz(ok ? [40, 30, 40] : 90); ok ? SFX.dorost() : SFX.rad(); if (!ok) P.rad++; kart(`${ok ? 'درسته!' : 'رد شد'}<br><span style="font:900 .5em/1.2 Vazirmatn,system-ui,sans-serif;direction:ltr;unicode-bidi:isolate">${esc(q.w)}</span>`, 1); await wait(.12); goo(q); await wait(.95); if (P.on && P.w === 'vasat') next();
  }
  function tamam() { P.on = false; P.w = ''; if (P.c && !P.L.some(x => x.q === P.c)) P.L.push({ q: P.c, ok: false, na: 1 }); SFX.hush(); SFX.tamam(); buzz([80, 60, 80, 60, 160]); SFX.voice('vaght', 1, true); $('krt').className = 'n'; kart('وقت تمومه!', 1); bidar(false); wait(1.7).then(() => natije()); }

  /* ---------- نتیجه‌ی نوبت: هر کلمه را می‌شود شنید؛ اگر دعوا شد، علامت را می‌شود عوض کرد ---------- */
  function natije() {
    const o = bar(), t = P.T > 1 ? TIM[P.i] : null; UI.hide(); G.st = 'party'; $('nat').hidden = false; $('nat').style.setProperty('--c', t ? t[1] : '#7d1322'); SFX.music(true, 1, .3, 'menu'); const cnt = () => P.L.filter(x => x.ok).length, hd = () => { $('nH').innerHTML = (t ? esc(t[0]) + ': ' : '') + `<i>${faN(cnt())}</i> تا درست!`; $('nP').textContent = P.L.length ? 'روی هر کلمه بزن تا بشنویش. اگه سرش دعوا شد، علامتش رو عوض کن.' : ''; }; hd();
    $('nL').replaceChildren(...P.L.map(x => { const d = document.createElement('div'); d.innerHTML = `<button class="ic" aria-label="عوض کردنِ نتیجه"></button><button class="tx"><b>${esc(x.q.w)}</b><span>${x.q.fa}</span></button><button class="sp" aria-label="بگو">${SPK}</button>`; const ic = d.firstElementChild, dr = () => { ic.innerHTML = x.ok ? YES : NO; ic.className = 'ic' + (x.ok ? '' : ' n'); }; dr(); ic.onclick = () => { SFX.init(); x.ok = !x.ok; SFX.pop2(x.ok ? 3 : 0); dr(); hd(); }; for (const e of [d.children[1], d.children[2]]) e.onclick = () => { SFX.init(); SFX.hush(); goo(x.q); }; return d; })); $('nL').scrollTop = 0; const last = P.r === P.R - 1 && P.i === P.T - 1; if (cnt()) SFX.tada(); else SFX.bad();
    $('nG').textContent = last ? (P.T > 1 ? 'کی برد؟' : 'تمام') : 'نوبتِ ' + TIM[(P.i + 1) % P.T][0]; $('nG').onclick = () => { SFX.init(); SFX.tapUi(); const n = cnt(), rd = P.L.filter(x => !x.ok && !x.na).length; P.sc[P.i] += n; gain(min(10, n), viewW / 2, viewH * .5); if (rd > 2) pay(min(5, rd - 2), 'رد کردن'); P.all.push(...P.L); if (last) return sakoo(); if (++P.i >= P.T) { P.i = 0; P.r++; } amade(); };
  }

  /* ---------- سکو ---------- */
  async function sakoo() {
    UI.hide(); G.st = 'over'; G.cover = false; const S = P.sc.map((s, i) => [P.T > 1 ? TIM[i][0] : 'همه با هم', s, P.T > 1 ? TIM[i][1] : '#c4202f', i]).sort((a, b) => b[1] - a[1]), eq = P.T > 1 && S[0][1] === S[1][1]; $('skl').hidden = false; $('skH').textContent = P.T === 1 ? (S[0][1] >= 8 ? 'ترکوندین!' : S[0][1] ? 'خسته نباشین!' : 'این دفعه نشد!') : eq ? 'مساوی شد!' : S[0][0] + ' برد!'; $('skL').replaceChildren(...S.map(([n, s, c]) => { const d = document.createElement('div'); d.style.setProperty('--c', c); d.innerHTML = `<b>${n}</b><i>${faN(s)}</i>`; return d; })); ledger($('skK')); P.S = S; clearV(); G.H.g.visible = true; Saloon.set(1); Saloon.dekor('khande'); snapCam(kadrNow({ top: 80 })); act(HZ.yes, .1); Mardom.feel(1); SFX.kaf(2.6); SFX.record(); FX.paper(90); golha(5); if (P.T > 1) SFX.voice(eq ? 'mosavi' : 'bord' + S[0][3], 1, true); else if (S[0][1]) gooyande(BRV); wait(5).then(() => { act(HZ.tazim, .3); return wait(1.8); }).then(() => { act(HZ.aram, .3); Mardom.feel(0); });
  }

  return {
    get on() { return P.on; },
    init(on) { on('bMeh', () => baste()); on('bsX', () => menu()); on('tX', () => { $('tnz').hidden = true; }); on('tGo', start); on('skG', start); on('skB', () => baste()); on('skX', () => menu()); on('skA', () => aks({ tm: P.S.map(([n, s, c]) => [n, s, c]), eq: P.T > 1 && P.S[0][1] === P.S[1][1], ds: P.b.name })); on('kP', () => this.pause(!P.hold)); $('krt').addEventListener('pointerdown', e => { if (!P.on || P.d || Hes.ok || P.hold || e.target.closest('button')) return; SFX.init(); const r = P.rot % 180 !== 0; javab(r ? (P.rot === 90 ? e.clientY > viewH / 2 : e.clientY < viewH / 2) : e.clientX > viewW / 2); }); },
    /* وسطِ نوبت صفحه عوض شد یا دکمه‌ی توقف: همان‌جا نگه می‌دارد */
    pause(v) { if (!P.on) return; P.hold = v; if (v) { $('pause').hidden = false; const E = $('pause'), g = $('pG'), old = g.onclick; G.paused = true; SFX.hold(true); g.onclick = () => { g.onclick = old; G.paused = false; P.hold = false; E.hidden = true; SFX.hold(false, true); bidar(true); }; } },
    off() { P.on = false; P.w = ''; P.hold = false; Hes.off(); bidar(false); $('home').style.display = ''; },
    fit() { if (P.on && P.w === 'bazi') kart(`<div class="w">${esc(P.c.w)}</div><div class="f">${P.c.fa}</div>`); },
    step(dt) {
      if (P.w === 'pish') { if (abs(Hes.u) < .42) { P.wt += dt; if (P.wt > .8) adad(); } else P.wt = 0; return; } if (!P.on || P.hold) return; const b = Math.ceil(P.t); P.t = max(0, P.t - dt); if (Math.ceil(P.t) !== b) { const e = $('krt').querySelector('.tm b'); if (e) e.textContent = faN(Math.ceil(P.t)); if (P.t <= 10 && P.w === 'bazi') $('krt').classList.add('hot'); if (P.t < 6) SFX.tick(P.t < 3); } if (P.t <= 0) return tamam();
      if (Hes.ok && !P.d) { const u = Hes.u; if (abs(u) < .32) { P.arm = true; const r = Hes.rot(); if (r !== P.rot) { P.rt = (P.rt || 0) + dt; if (P.rt > .45) { P.rot = r; P.rt = 0; if (P.w === 'bazi') this.fit(); } } else P.rt = 0; } else if (P.arm && P.w === 'bazi' && abs(u) > .56) { P.arm = false; javab(u < 0); } }
    },
    _: { P, Hes, baste, tanzim, start, amade, nobat, javab, tamam, natije, sakoo },
  };
})();
