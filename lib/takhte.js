/* =====================================================================
   تابلوی مأموریتِ امروز و دفترِ لغت در صفحه‌ی اول
   منطقِ مأموریت‌ها در lib/mamur.js و منطقِ دفتر در lib/daftar.js است؛ این‌جا فقط نشان دادن، و دادنِ سکه‌ی مأموریت‌هایی که در بازی‌ها انجام شده.
   تابلو برای کسی است که دستِ‌کم یک بار بازی کرده؛ تازه‌وارد اول باید خودِ بازی‌ها را ببیند. دفتر هم تا کلمه‌ای در آن نباشد پیدا نیست.
   ===================================================================== */
{
  const B = document.getElementById('takhte'), N = document.getElementById('daftar'), pig = document.getElementById('gholak'), fa = Kif.fa;
  const $e = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; if (t === 'button') e.type = 'button'; return e; }, wait = ms => new Promise(r => setTimeout(r, ms)), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const MARK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.500 12.800l5 5L20 6.800" fill="none" stroke="currentColor" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"/></svg>', TURN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 5v5h-5M4 19v-5h5"/><path d="M19.300 10A8 8 0 0 0 5.500 7.500M4.700 14a8 8 0 0 0 13.800 2.500"/></svg>';
  const BOX = o => `<svg class="sn" viewBox="0 0 48 42" aria-hidden="true">${o ? '<path d="M6 17 9 4.500Q10 2 12.500 2h23Q38 2 39 4.500L42 17z" fill="#8a4a1f"/><path d="M10.500 15 12.500 6h23l2 9z" fill="#5b2f15"/><path d="M9 20q6-9 15-9t15 9z" fill="#ffd43b"/>' : '<path d="M5 20V13Q5 4 14 4h20q9 0 9 9v7z" fill="#b5672c"/><path d="M5 20V13Q5 4 14 4h3v16zM31 4h3q9 0 9 9v7H31z" fill="#8a4a1f"/>'}<rect x="4" y="19" width="40" height="20" rx="3" fill="#b5672c"/><path d="M4 22q0-3 3-3h10v20H7q-3 0-3-3zM31 19h10q3 0 3 3v14q0 3-3 3H31z" fill="#8a4a1f"/><path d="M4 24h40" stroke="#ffd43b" stroke-width="2.500"/><rect x="19" y="18" width="10" height="12" rx="2.500" fill="#ffd43b"/><path d="M24 22.500v3.500" stroke="#5b2f15" stroke-width="2.500" stroke-linecap="round"/></svg>`;

  /* ---------- تابلو ---------- */
  let busy = false, pick = false; // pick: دارد انتخاب می‌کند کدام را عوض کند
  const played = () => ITEMS.some(g => Kif.last(g.dir));
  function draw() {
    if (!played()) { B.hidden = true; return; } const v = Mamur.see(), h = $e('div', 'hd'), t = $e('h2', '', v.all ? 'مأموریتِ امروز تموم شد!' : pick ? 'کدوم رو عوض کنم؟' : 'مأموریتِ امروز'); B.hidden = false; B.className = v.all ? 'tamam' : pick ? 'pick' : ''; h.append(t);
    if (!v.all && v.sw && v.L.some(m => !m.n)) { const s = $e('button', 'sw'); s.innerHTML = TURN; s.setAttribute('aria-label', pick ? 'بی‌خیال' : 'یکی رو عوض کن'); s.setAttribute('aria-pressed', pick); s.onclick = () => { pick = !pick; draw(); }; h.append(s); }
    const L = v.all && v.L.every(m => m.s === 2) ? [] : v.L.map((m, i) => {
      const a = $e(pick ? 'button' : 'a', 'mr' + (m.s ? ' ok' : '') + (m.n && !m.s ? ' nim' : '')), g = ITEMS.find(q => q.dir === m.g), p = new Image(), c = $e('span', 'c'), x = $e('span', 'x'); if (!g) return null; a.dataset.i = i; p.src = g.dir + '/' + g.img; p.alt = ''; x.append($e('b', '', m.x), $e('small', '', m.s ? 'انجام شد' : m.n ? `${fa(m.n)} از ${fa(m.t)}` : g.title));
      if (m.s) c.innerHTML = MARK; else if (pick) c.innerHTML = m.n ? '' : TURN; else { c.innerHTML = Kif.COIN; c.prepend($e('b', '', '+' + fa(Mamur.HAR))); }
      const u = $e('i', 'u'); u.style.width = (m.s ? 100 : m.n / m.t * 100) + '%'; a.append(p, x, c, u); if (pick) { a.disabled = !!(m.n || m.s); a.onclick = () => { pick = false; Mamur.swap(i); draw(); const q = B.querySelector(`[data-i="${i}"]`); if (q && !calm) q.animate([{ transform: 'rotateX(90deg)' }, { transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,1.4,.4,1)' }); }; } else a.href = m.to; return a;
    }).filter(Boolean);
    const f = $e('div', 'ft'), s = $e('p'), D = $e('span', 'dt'), k = (v.roz - 1) % 7; f.innerHTML = BOX(v.baz); s.append(v.baz ? `صندوقچه‌ی فردا: ${fa(v.farda)} سکه` : `هر سه تا: ${fa(v.sandoq)} سکه‌ی دیگه`); for (let i = 0; i < 7; i++) D.append($e('i', i < k || i === k && v.all ? 'on' : i === k ? 'now' : '')); D.setAttribute('role', 'img'); D.setAttribute('aria-label', `روزِ ${fa(v.roz)} پشتِ سرِ هم`); f.append(s, D);
    B.replaceChildren(h, ...L, f);
  }
  /* از بازی برگشته: سکه‌ی هر مأموریتی که انجام شده از روی تابلو می‌پرد توی قلک، یکی‌یکی؛ آخرش صندوقچه */
  async function pay() {
    if (busy || document.hidden || !played()) return; busy = true; try {
      const fly = (n, e) => { const r = e.getBoundingClientRect(); Kif.win(n, r.left + r.width / 2, r.top + r.height / 2, 'mamur', pig); }, old = Mamur.owed(); if (old) { await wait(500); fly(old, pig); Mamur.note(`${fa(old)} سکه از مأموریت‌های دیروزت مونده بود؛ این هم مالِ خودت.`, 1); await wait(900); }
      for (let i = 0; i < 3; i++) { const e = B.querySelector(`[data-i="${i}"]`); if (!e || Mamur.see().L[i].s !== 1) continue; await wait(450); const n = Mamur.take(i); if (!n) continue; fly(n, e.querySelector('.c')); if (!calm) e.animate([{ scale: 1 }, { scale: 1.04 }, { scale: 1 }], { duration: 300 }); await wait(850); }
      if (B.querySelector('.sn')) { await wait(200); const n = Mamur.open(); if (n) { const s = B.querySelector('.sn'), w = calm ? null : s.animate([{ rotate: '0deg' }, { rotate: '-9deg' }, { rotate: '9deg' }, { rotate: '-9deg' }, { rotate: '0deg' }], { duration: 480 }); if (w) await w.finished.catch(() => {}); s.outerHTML = BOX(true); fly(n, B.querySelector('.sn')); Mamur.note(`صندوقچه باز شد: ${fa(n)} سکه! ${Mamur.see().roz > 1 ? `${fa(Mamur.see().roz)} روز پشتِ سرِ هم!` : 'فردا هم بیا، بیشتر می‌شه.'}`, 1); await wait(1700); } }
    } catch (e) {} busy = false; draw();
  }

  /* ---------- دفتر ---------- */
  const JELD = '<svg viewBox="0 0 64 60" aria-hidden="true"><path d="M12 5h42q4 0 4 4v42q0 4-4 4H12z" fill="#0f4f9a"/><path d="M10 3h42q4 0 4 4v42q0 4-4 4H10z" fill="#1767c4"/><path d="M10 3h7v50h-7q-4 0-4-4V7q0-4 4-4z" fill="#d01c35"/><rect x="23" y="12" width="26" height="17" rx="2.500" fill="#fff"/><path d="M27 18h18M27 23h11" stroke="#1767c4" stroke-width="2.400" stroke-linecap="round"/><path d="M44 36v22l-4-3.600-4 3.600V36z" fill="#ffd43b"/><path d="M4 13h9M4 23h9M4 33h9M4 43h9" stroke="#e8ecf7" stroke-width="3" stroke-linecap="round"/></svg>';
  const SPK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 19V5L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>';
  N.innerHTML = `<span class="j">${JELD}<b></b></span><span class="t">دفترِ لغت</span>`; const num = N.querySelector('.j b');
  function jeld() { const n = Daftar.all().length, d = Daftar.due().length; N.hidden = !n && !Daftar.yad; N.parentNode.classList.toggle('ba', !N.hidden); num.textContent = fa(d); num.hidden = !d; N.setAttribute('aria-label', `دفترِ لغت، ${fa(n)} کلمه` + (d ? `، ${fa(d)} تا وقتِ پرسیدنشونه` : '')); }
  let au = null; function hear(w) { // همان صداهای «پس‌گردنی»؛ کلمه‌ای که صدا ندارد را خودِ گوشی می‌خواند
    try { speechSynthesis.cancel(); } catch (e) {} if (au) au.pause(); const phone = () => { try { const u = new SpeechSynthesisUtterance(w); u.lang = 'en-US'; u.rate = .85; speechSynthesis.speak(u); } catch (e) {} }; let said = false; const no = () => { if (!said) { said = true; phone(); } }; au = new Audio('pasgardani/seda/' + encodeURIComponent(w) + '.mp3'); au.onerror = no; au.play().catch(e => { if (e.name !== 'AbortError') no(); });
  }
  const when = at => { const h = (at - Date.now()) / 36e5; return h <= 0 ? 'الان وقتشه' : h < 1 ? 'یه کم دیگه' : h < 24 ? `${fa(Math.ceil(h))} ساعتِ دیگه` : `${fa(Math.round(h / 24))} روزِ دیگه`; };
  function open() {
    const S = Kif.sheet('دفترِ لغت', () => { try { speechSynthesis.cancel(); } catch (e) {} if (au) au.pause(); off(); }), b = S.body; S.el.classList.add('dft');
    const fill = () => {
      const A = Daftar.all(), d = Daftar.due().length, y = Daftar.yad, top = b.scrollTop; b.replaceChildren(); b.append($e('p', '', A.length ? 'کلمه‌هایی که توی بازی‌ها غلط گفتی. هر کدوم رو سه بار، با چند روز فاصله، درست بگی خط می‌خوره.' : 'الان هیچ کلمه‌ای توش نیست. هر کلمه‌ای که توی بازی‌ها غلط بگی، میاد این‌جا.') );
      if (d) { const g = $e('a', 'go', d > 1 ? `این ${fa(d)} تا رو ازم بپرس` : 'همین یکی رو ازم بپرس'); g.href = 'pasgardani/#daftar'; b.append(g); } else if (A.length) b.append($e('p', 'hi', `امروز چیزی برای پرسیدن نمونده. بعدی: ${when(A[0].at)}.`));
      const L = $e('ul'); for (const w of A) { const l = $e('li'), s = $e('button', 'sp'), e = $e('bdi', '', w.w), t = $e('span', 'tx'), n = $e('span', 'nq'), x = $e('button', 'xx'); e.lang = 'en'; e.dir = 'ltr'; s.innerHTML = SPK; s.setAttribute('aria-label', 'تلفظِ ' + w.w); s.onclick = () => hear(w.w); t.append(e, $e('span', 'f', w.f)); for (let i = 0; i < 3; i++) n.append($e('i', i < w.n ? 'on' : '')); n.append($e('small', '', when(w.at))); x.textContent = 'بلدم'; x.setAttribute('aria-label', `${w.w} رو بلدم، از دفتر خط بزن`); x.onclick = () => { Daftar.drop(w.w); S.say(`«\u2066${w.w}\u2069» خط خورد.`); }; l.append(s, t, n, x); L.append(l); } b.append(L);
      if (y) b.append($e('p', 'nb', `تا الان ${fa(y)} کلمه خط خورده.`)); b.scrollTop = top;
    }, off = Daftar.on(fill); fill();
  }
  N.onclick = open;

  const all = () => { draw(); jeld(); pay(); };
  Mamur.on(() => { if (!busy) all(); }); Daftar.on(jeld); addEventListener('pageshow', e => { if (e.persisted) { pick = false; all(); } }); document.addEventListener('visibilitychange', () => { if (!document.hidden) all(); }); addEventListener('storage', e => { if (e.key === Kif.LAST) draw(); });
  all();
}
