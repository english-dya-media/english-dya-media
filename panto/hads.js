/* =====================================================================
   حدسِ کلمه. موسیو حرف نمی‌زند، پس مثلِ فیلم‌های صامت تابلو بالا می‌گیرد: هر کلمه سه راهنماییِ نوشته دارد (klid.js)، انگلیسی و فارسی، از کلی به خیلی واضح.
   تابلو سه‌بعدی است و توی دستش، ولی نوشته‌اش متنِ خودِ صفحه است که هر لحظه روی تابلو می‌نشیند؛ پس همیشه تیز است و صفحه‌خوان هم می‌خواندش.
   ===================================================================== */
const Tablo = {
  W: 1.06, H: .7, Y: .67, Z: .34, on: false, y: 0, a: 0, s: 1, lz: 0, n: 0,
  mk() {
    const { W, H } = this, t = toy((b, d) => {
      b.box('#1c1020', W, H, .026, 0, -H / 2, 0, { r: .012 }); for (const s of [-1, 1]) { b.cap('#ffb92e', .02, W - .02, 0, s * H / 2, 0, { rz: PI / 2, s: 10, m: 'gold' }); b.cap('#ffb92e', .02, H - .02, s * W / 2, 0, 0, { s: 10, m: 'gold' }); }
      for (const x of [-1, 1]) for (const y of [-1, 1]) { b.ball('#ffb92e', .036, x * W / 2, y * H / 2, 0, { s: 14, m: 'gold' }); for (const z of [-1, 1]) { d.torus('#e8a93a', .045, .0045, x * (W / 2 - .035), y * (H / 2 - .035), z * .0135, { arc: PI / 2, rz: x > 0 ? (y > 0 ? PI : PI / 2) : y > 0 ? -PI / 2 : 0, s: 14 }); d.ball('#e8a93a', .008, x * (W / 2 - .044), y * (H / 2 - .044), z * .0135, { sz: .4, s: 8 }); } }
      for (const z of [-1, 1]) for (const s of [-1, 1]) { d.box('#e8a93a', W - .18, .005, .003, 0, s * (H / 2 - .036) - .0025, z * .0135); d.box('#e8a93a', .005, H - .18, .003, s * (W / 2 - .036), -H / 2 + .09, z * .0135); }
    }, M.fat); /* پشتش: علامتِ سؤال */
    const q = panel(canvasTex(640, 420, (g, w, h) => { const r = g.createRadialGradient(w / 2, h / 2, 20, w / 2, h / 2, w * .6); r.addColorStop(0, '#d8303f'); r.addColorStop(1, '#8a1222'); g.fillStyle = r; g.fillRect(0, 0, w, h); khatt(g, '؟', w / 2, h / 2 + 14, 330, '#fff3dc', { line: '#5d0c18', lw: 22 }); }), W - .13, H - .13, 0, 0, -.0145, { rx: PI }); q.material = new T3.MeshBasicMaterial({ map: q.material.map }); t.add(q); t.rotation.order = 'XYZ'; return t;
  },
  /* تابلو از هیچ پیدا می‌شود و پشتش (؟) رو به ماست */
  async biar() { if (!this.g) this.g = this.mk(); this.off(); this.on = true; const g = this.g; G.H.r.add(g); this.y = .2; this.a = PI; this.s = .01; g.visible = true; act(BT.posht, .25); setCam(kadrNow({ }), 4); await wait(.18); SFX.sheesheh(); FX.stars(0, this.Y + .2, .5, 14); await tween(.34, v => { this.s = max(.01, v); }, ease.back); },
  off() { this.on = false; this.n++; if (this.g && this.g.parent) this.g.parent.remove(this.g); const e = $('tab'); e.hidden = true; e.className = ''; },
  /* محتوای نوشته وقتی تابلو می‌چرخد عوض می‌شود. half: نیم‌دور (از ؟ به رو)، وگرنه یک دورِ کامل */
  async charkh(html, half, cl = '') {
    const n = ++this.n, e = $('tab'), a0 = half ? PI : 0, a1 = half ? TAU : TAU, y0 = this.y; e.className = 'off'; SFX.pop2(half ? 1 : 3); await tween(half ? .36 : .46, v => { if (n !== this.n) return; this.a = lerp(a0, a1, v); this.y = lerp(y0, 0, v) + (half ? 0 : .1 * sin(v * PI)); }); if (n !== this.n) return; this.a = 0; e.innerHTML = html; e.hidden = false; this.chin(); e.className = cl; void e.offsetWidth; e.className = (cl + ' in').trim();
  },
  /* پشتِ تابلو برای کلمه‌ی تازه: جلوی صورتش را هم می‌گیرد */
  async posht() { const n = ++this.n, e = $('tab'), y0 = this.y; if (abs(this.a - PI) < .01) return; e.className = 'off'; act(BT.posht, .2); SFX.pop2(0); await tween(.34, v => { if (n !== this.n) return; this.a = PI * v; this.y = lerp(y0, .2, v); }); },
  /* دوربین: تابلو و صورتِ موسیو بالای برگه */
  kadr(b, w) { const mini = viewH <= 700 && !wide(), c = wide() ? kadr({ y0: .26, y1: 1.48, s0: .96, s1: clamp(20 / viewH, .05, .2), hw: .67 / (1 - w), x: w ? -w : 0 }) : kadr({ y0: .285, y1: mini ? 1.43 : 1.52, s0: clamp((b - 9) / viewH, .3, .97), s1: clamp((mini ? 68 : 98) / viewH, .03, .4), hw: .6 }); this.pm = viewH / (2 * Math.tan(c.f * PI / 360)) / (c.p.z - this.Z - .02); this.chin(); return c; },
  /* اندازه‌ی نوشته از روی اندازه‌ی تابلو؛ اگر توی خطِ طلاییِ تابلو جا نشد کوچک‌تر (وسط‌چین است، پس سرریزِ بالا را scrollHeight نمی‌گوید و خودِ سطرها را اندازه می‌گیریم) */
  chin() {
    const e = $('tab'), w = this.W * this.pm, u = w / 16.4; if (!this.pm) return; e.style.width = round(w) + 'px'; e.style.height = round(this.H * this.pm) + 'px'; e.style.setProperty('--u', u.toFixed(2) + 'px'); if (e.hidden) return; if (e.classList.contains('nat')) { e.style.fontSize = u.toFixed(2) + 'px'; return; }
    const F = e.firstElementChild, L = e.lastElementChild; for (const k of [1.36, 1.26, 1.17, 1.08, 1, .93, .86, .8, .74]) { e.style.fontSize = (u * k).toFixed(2) + 'px'; if (!F || F.offsetTop >= .9 * u - 1 && L.offsetTop + L.offsetHeight <= e.clientHeight - .66 * u + 1 && e.scrollWidth <= e.clientWidth + 1) break; }
  },
  step(dt) {
    if (!this.on || !this.g || !this.g.parent) return; if (this.lz > 0) this.lz = max(0, this.lz - dt); const g = this.g, z = this.lz; g.position.set(z * .02 * sin(z * 60), this.Y + this.y, this.Z); g.rotation.set(this.a, 0, z * .05 * sin(z * 44)); g.scale.setScalar(this.s); const e = $('tab'); if (e.hidden) return; g.updateWorldMatrix(true, false); const p = _v.set(-this.W / 2, this.H / 2, .02).applyMatrix4(g.matrixWorld), A = toScreen(p.x, p.y, p.z), q = _v.set(this.W / 2, -this.H / 2, .02).applyMatrix4(g.matrixWorld), B = toScreen(q.x, q.y, q.z), w = e.offsetWidth || 1, h = e.offsetHeight || 1, k = (B.x - A.x) / w; e.style.transform = `translate(${((A.x + B.x) / 2 - w / 2).toFixed(1)}px,${((A.y + B.y) / 2 - h / 2).toFixed(1)}px) scale(${k.toFixed(4)})`;
  },
};
/* ژست‌های موسیو با تابلو: دست‌ها نسبت به زمین، روی دو لبه‌ی تابلو */
const _bt = (o = {}) => { const y = Tablo.Y + Tablo.y + .245; return { R: [-.575, y, .215, 'b'], L: [.575, y, .215, 'b'], rs: 'grip', ls: 'grip', rf: [.34, .12, 1], lf: [-.34, .12, 1], rn: [1, 0, -.34], ln: [-1, 0, -.34], re: [-.9, -.7, -.4], le: [.9, -.7, -.4], A: [-.1, 0, 0, 0, -.3], B: [.1, 0, 0, 0, .3], ...o }; };
const BT = {
  /* پشتِ تابلو قایم شده، گاهی یواشکی نگاه می‌کند */ posht: t => { const k = .5 + .5 * sin(t * 2.4 - 1.2); return _bt({ r: [.05, 0, .02 * sin(t * 2)], h: [.1 - .22 * k, .12 * sin(t * 1.7), .05 * sin(t * 2.1)], e: k > .55 ? 1.2 : 1, lk: [.25 * sin(t * 1.7), .2], br: [.7 * k, 0], m: 'smile' }); },
  /* نشان می‌دهد: یک نگاه به نوشته، یک نگاه به تو */ neshan: t => { const q = t % 4.2, k = smooth(.5, .8, q) * (1 - smooth(1.5, 1.8, q)); return _bt({ p: [.012 * sin(t * 1.3), .004 * sin(t * 2.6), 0], r: [.03, 0, .016 * sin(t * 1.3)], h: [.02 + .17 * k, .12 * sin(t * .8), .07 * sin(t * 1.1)], lk: [0, lerp(.12, -1, k)], br: [lerp(.55, .15, k), 0], e: 1, m: k > .5 ? 'flat' : 'smile' }); },
  /* راهنماییِ آخر: دیگه بگو! */ shoq: t => { const j = abs(sin(t * 5.2)), q = t % 3; return _bt({ y: .035 * j * (q < 1.5 ? 1 : 0), r: [.05, 0, .03 * sin(t * 5.2)], h: [.06 * sin(t * 10.4) * (q < 1.5 ? 1 : 0), .1 * sin(t * 1.3), .1 * sin(t * 2.6)], lk: [.1 * sin(t * 2), .1], br: [1, 0], e: 1.2, m: q < 1.5 ? 'open' : 'smile' }); },
  goje: t => { const o = HZ.goje(t); return _bt({ h: [o.h[0], .1 * sin(t * 24) * exp(-t * 3), .12], r: [-.1 * exp(-t * 2.4), 0, .05 * sin(t * 20) * exp(-t * 3)], e: o.e, m: o.m, br: o.br, lk: o.lk }); },
  shad: t => { const j = abs(sin(t * 6.4)) * (t < 2.2 ? 1 : .25); return _bt({ y: .1 * j, r: [0, 0, .035 * sin(t * 6.4)], h: [-.08, 0, .11 * sin(t * 6.4)], e: -1, m: 'open', br: [.7, 0], A: [-.1, .04 * j, -.03, .5 * j, -.3], B: [.1, .06 * j, .02, .5 * j, .3] }); },
};

/* ---------- کاشی‌های هر کلمه ---------- */
/* کلمه‌های خیلی بلند پاره‌پاره چیده می‌شوند */
const PARE = { firefighter: 'FIR EF IGH TER', hairdresser: 'HAI RDR ES SER', photographer: 'PHO TO GRA PHER', archaeologist: 'AR CHAE OLO GIST', pomegranate: 'PO MEG RAN ATE', watermelon: 'WA TER ME LON', heartbroken: 'HE ART BRO KEN', suspicious: 'SUS PI CI OUS', overwhelmed: 'OV ER WHEL MED', typewriter: 'TY PE WRI TER', toothbrush: 'TOO TH BR USH' };
const HSOAL = { kar: 'چه کاریه؟', heyvan: 'چه حیوونیه؟', shoghl: 'کیه؟', varzesh: 'چه ورزشیه؟', hes: 'چه حالیه؟', ghaza: 'چه خوراکی‌ایه؟', khane: 'چه وسیله‌ایه؟', safar: 'چی کار می‌کنه؟', madrese: 'چی کار می‌کنه؟', irani: 'چی کار می‌کنه؟', gir: 'چی شده؟', shakhs: 'کیه؟', phrasal: 'کدوم فعله؟', estelah: 'کدوم اصطلاحه؟' };
/* چینِ یک کلمه: harf (حرف‌حرف؛ یک یا دو کلمه‌ی کوتاه)، pare (پاره‌پاره)، kal (کلمه‌کلمه). pre: حرفِ تعریف */
function kashi(q, l) {
  const A = q.w.split(' '), pre = /^(an?|the)$/i.test(A[0]) && A.length > 1 ? A.shift() : '', W = A.length === 1 && /-/.test(A[0]) ? A[0].split('-') : A, L = W.join('').length, B = BASTE.find(b => b.id === q.b);
  if (W.length === 1 && PARE[W[0]]) { const T = PARE[W[0]].split(' '), E = shuffle(Object.entries(PARE).filter(([k]) => k !== W[0]).flatMap(([, v]) => v.split(' ')).filter(x => !T.includes(x))).slice(0, 2 + l); return { no: 'pare', pre, T, E, c: 'm', jay: n => jaKhali(T, n, 'm'), chand: `${faN(L)} حرف` }; }
  if (W.length <= 2 && L <= 9) { const T = [...W.join('').toUpperCase()], k = W.length > 1 ? W[0].length : 0, E = harfeEzafe(T.join(''), max(2, min(11 - T.length, [3, 3, 4][l]))), c = T.length > 7 ? 'n' : ''; return { no: 'harf', pre, T, E, c: '', jay: n => k ? `<span>${jaKhali(T.slice(0, k), n, c)}</span><span>${jaKhali(T.slice(k), n - k, c)}</span>` : jaKhali(T, n, c), chand: k ? `دو کلمه: ${faN(W[0].length)} و ${faN(W[1].length)} حرف` : `${faN(L)} حرف` }; }
  /* کلمه‌های اضافه آن‌قدر بلند نباشند که کاشی‌ها سه سطر شوند */
  const T = W, S = new Set(T.map(x => x.toLowerCase())), C = shuffle([...new Set(B.L.flatMap(x => x.w.split(/[ -]/)))].filter(x => x.length > 2 && !S.has(x.toLowerCase()) && !/^(the|and|your|that)$/.test(x))), pah = x => x.length * 9.4 + 40, n = max(2, min(4, 7 - T.length)), ja = 1.78 * ((wide() ? viewW * .46 : viewW) - 24), E = []; let j = T.reduce((n, x) => n + pah(x), 0);
  for (const x of C) if (E.length < n && j + pah(x) <= ja - (E.length ? 0 : 68)) { E.push(x); j += pah(x); } for (const x of C.slice().sort((a, b) => a.length - b.length)) if (E.length < 2 && !E.includes(x)) E.push(x);
  return { no: 'kal', pre, T, E, c: 'w', jay: n => jaKhali(T, n, 'w'), chand: `${faN(T.length)} کلمه` };
}

/* ---------- یک کلمه ---------- */
const LAMP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4M12 3a6.500 6.500 0 0 0-4 11.600c.700.600 1 1.200 1 2.400h6c0-1.200.300-1.800 1-2.400A6.500 6.500 0 0 0 12 3z"/></svg>';
/* نوشته‌ی تابلو: سه دکمه‌ی راهنمایی بالا، زیرش متن. c: کدام را نشان می‌دهد، top: تا کدام باز شده */
const klidHtml = (q, c, top) => `<div class="ch">${[0, 1, 2].map(i => `<button data-i="${i}" class="${i === c ? 'on' : i <= top ? 'baz' : ''}" aria-label="راهنماییِ ${faN(i + 1)}">${faN(i + 1)}</button>`).join('')}</div><p class="e" lang="en">${esc(q.r[c][0])}</p><p class="f">${q.r[c][1]}</p>`;
/* مثلِ soal: تعدادِ غلط‌ها را برمی‌گرداند یا 'end' */
function hads(q, S) {
  return new Promise(ok => {
    const P = $('pnl'), l = S.l, h = l + 2, x = { q, w: q.w, fa: q.fa, say: () => SFX.voice('w' + q.i, 1, true, q.b) }, k = kashi(q, l), tab = $('tab'); let c = 0, top = -1, wr = 0, kom = 0, done = false, busy = true, bede = null, idle = 0;
    P.innerHTML = `<div class="q"><p>${HSOAL[q.b]}<small>${k.chand}</small></p><button id="ghalam" class="rh"></button></div><div class="b"></div>`; P.hidden = false; P.className = 'in'; const B = P.lastElementChild, K = $('ghalam');
    const dok = () => { K.className = top < 2 ? 'rh' : ''; K.innerHTML = top < 2 ? `${LAMP}<span>راهنماییِ بعدی</span>` : `${QALAM}<span>${k.no === 'harf' ? 'یه حرف بده' : k.no === 'pare' ? 'یه تیکه بده' : 'یه کلمه بده'}</span> ${Kif.COIN}${faN(h)}`; };
    const rooye = async i => { if (done || busy || i === c && top >= i) return; busy = true; idle = 0; const nu = i > top, half = top < 0; c = i; top = max(top, i); dok(); act(c === 2 ? BT.shoq : BT.neshan, .25); await Tablo.charkh(klidHtml(q, c, top), half); if (nu && i) SFX.ding(i * 2); busy = false; };
    const no = () => { wr++; idle = 0; if (S.goje >= 2) done = true; ghalat(S, x, BT.goje, () => { if (!done) act(c === 2 ? BT.shoq : BT.neshan, .3); }).then(end => { if (end) { P.hidden = true; Tablo.off(); act(HZ.qam, .25); ok('end'); } }); Tablo.lz = .5; };
    const yes = () => { if (done) return; done = true; act(BT.shad, .15); dorost(x, wr, max(0, l + 1 + (top < 1 && !wr && !kom ? 1 : 0) - (wr || kom ? 1 : 0))); Tablo.charkh(`<div class="em">${q.em}</div>`, false, 'nat'); natije(P, `<h3><em>${esc(q.w)}</em></h3>`, q.fa, x.say).then(async () => { Mardom.feel(0); await Tablo.posht(); ok(wr); }); };
    bede = chide(B, k.T, shuffle([...k.T, ...k.E]), n => (k.pre ? `<b>${k.pre}</b>` : '') + k.jay(n), k.c, yes, no, () => done);
    K.onclick = () => { SFX.init(); if (done || busy) return; if (top < 2) return rooye(top + 1); if (komak(K, h, 'کمک گرفتن')) { kom++; idle = 0; SFX.sheesheh(); bede(); } }; tab.onclick = e => { const b = e.target.closest('[data-i]'); if (!b) return; SFX.init(); const i = +b.dataset.i; if (i > top + 1) return SFX.boing(); SFX.tapUi(); rooye(i); };
    dok(); (Tablo.on ? wait(.45) : Tablo.biar()).then(() => { busy = false; rooye(0); }); setCam(kadrNow(), 5); // تابلو فقط بارِ اول، یا بعدِ خریدنِ فرصت، از نو پیدا می‌شود
    /* خیلی فکر کرد: تابلو را تکان می‌دهد و دکمه‌ی راهنمایی چشمک می‌زند */ (async () => { while (!done && P.contains(B)) { await wait(1); if (done || !P.contains(B)) return; if (++idle > 9 && !busy) { idle = 0; Tablo.lz = .45; SFX.vasile('taq'); if (top < 2) K.animate([{ scale: 1 }, { scale: 1.1 }, { scale: 1 }], { duration: 380, iterations: 2 }); } } })();
  });
}
