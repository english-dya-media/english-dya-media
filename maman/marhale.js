/* =====================================================================
   مرحله‌ها: هر سطح ۵۰ مرحله، هر مرحله یک جای دیگر؛ و نقشه‌ی فرشی مرحله‌ها
   ===================================================================== */
const STAGES = 50, GIFT = 10;
/* ترتیب جاها در هر سطح. ستاره‌های بازیکن به شماره‌ی مرحله بسته است، پس این ترتیب دیگر نباید عوض شود */
const ROAD = {
  1: 'kitchen living bedroom bath yard street bakery shop park party school toys library barber clothes restaurant pool gym cinema funfair picnic farm zoo forest roof post bank hospital garage stadium bazaar site museum hotel airport plane beach ship deep circus train desert snow yalda ghost castle space concert nowruz wedding',
  2: 'bakery street garage zoo bedroom restaurant beach library kitchen circus hospital farm clothes train living pool post desert barber stadium bath hotel forest bank toys snow school roof museum concert shop ship yard cinema site picnic airport gym bazaar funfair plane deep yalda park party ghost nowruz wedding space castle',
  3: 'shop park barber snow living post funfair airport forest cinema bank kitchen beach toys train yalda bedroom zoo gym restaurant library picnic ship clothes museum street bath concert farm castle hospital roof bakery school desert stadium hotel yard wedding deep site bazaar pool plane circus garage ghost nowruz party space',
};
for (const l in ROAD) ROAD[l] = ROAD[l].split(' ');
/* نشانه‌ی هر جا روی نقشه */
const EMB = { kitchen: 'pot', living: 'tea', bedroom: 'pillow', bath: 'duck', yard: 'watermelon', street: 'toycar', bakery: 'bread', shop: 'cheese', park: 'icecream', party: 'cake', school: 'pencil', toys: 'robot', library: 'book', barber: 'scissors', clothes: 'shirt', restaurant: 'pizza', pool: 'ring', gym: 'dumbbell', cinema: 'popcorn', funfair: 'balloon', picnic: 'kebab', farm: 'corn', zoo: 'banana', forest: 'honey', roof: 'kite', post: 'letter', bank: 'coin', hospital: 'pills', garage: 'wrench', stadium: 'ball', bazaar: 'nuts', site: 'brick', museum: 'bone', hotel: 'keys', airport: 'suitcase', plane: 'passport', beach: 'bucket', ship: 'map', deep: 'fish', circus: 'partyhat', train: 'ticket', desert: 'umbrella', snow: 'scarf', yalda: 'pomegranate', ghost: 'spider', castle: 'crown', space: 'rocket', concert: 'guitar', nowruz: 'sprouts', wedding: 'band' };

const Way = {
  room: (l, n) => ROOMS.find(r => r.id === ROAD[l][n - 1]),
  done: l => Store.st[l].length, stars: (l, n) => +(Store.st[l][n - 1] || 0), sum: l => [...Store.st[l]].reduce((a, c) => a + +c, 0),
  /* بالاترین مرحله‌ی باز؛ همین مرحله‌ای است که دکمه‌ی شروع می‌برد */
  open: l => min(STAGES, Store.st[l].length + 1),
  /* چند دستور دارد: از ۸ تا ۱۲ */
  size: n => 8 + floor((n - 1) / 12.25),
  /* سختیِ همین مرحله: هر چه جلوتر، وقت کمتر، نوشته دیرتر، دستور دوتایی و «دست نزن» بیشتر */
  level(l, n) { const L = LV[l], k = (n - 1) / (STAGES - 1); return { T: lerp(L.T, L.min, k ** .8), rev: L.rev + (L.rev < 90 ? 1.5 * k : 0), lev: l === 1 ? n <= 8 ? 1 : n <= 20 ? 2 : 3 : l === 2 && n <= 6 ? 2 : 3, two: l === 1 && n < 12 ? 0 : lerp(...L.two, k), no: l === 1 && n < 3 ? 0 : lerp(...L.no, k), rate: L.rate * (1 + .08 * k) }; },
  /* نتیجه را می‌نویسد؛ سکه‌ی جایزه را برمی‌گرداند */
  win(l, n, s) { const was = this.stars(l, n), a = [...Store.st[l]], x = LV[l].x, first = !was; if (first && n !== a.length + 1) return { first: false, more: 0, coins: 0, gift: 0 }; a[n - 1] = max(was, s); Store.st[l] = a.join(''); const more = max(0, s - was), gift = first && n % GIFT === 0 ? (n === STAGES ? 500 : 100) * x : 0; Store.save(); return { first, more, coins: more * 15 * x + (first ? 20 * x : 0), gift }; },
};

/* ---------- نقشه: یک گلیم دراز که مرحله‌ها ترنج‌های آن‌اند ---------- */
const STAR = '<svg viewBox="0 0 24 24"><path d="M12 1.800l3.100 6.500 7.100.900-5.200 4.900 1.300 7.100L12 17.700l-6.300 3.500L7 14.100 1.800 9.200l7.100-.900z"/></svg>', LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"><rect x="4.500" y="10.500" width="15" height="10.500" rx="3" fill="currentColor" stroke="none"/><path d="M8 10.500V7.500a4 4 0 0 1 8 0v3"/></svg>', GIFTI = '<svg viewBox="0 0 24 24"><rect x="3" y="9" width="18" height="12.500" rx="2" fill="#ffd52e"/><rect x="2" y="6.500" width="20" height="5" rx="1.500" fill="#ffe98a"/><path d="M10 6.500h4v15h-4z" fill="#e2334d"/><path d="M12 6.500C8 6.500 5.500 5 6.500 3.200S11 2.500 12 6.500c1-4 4.500-5 5.500-3.300S16 6.500 12 6.500z" fill="none" stroke="#e2334d" stroke-width="2"/></svg>';
/* نقش گلیم؛ یک تکه که پشت هم تکرار می‌شود */
function drawKilim(g, w, h) {
  const B = 58, q = rng(4), F = '#8f1a31', N = '#1b2a55', K = '#f6e3bd', A = '#e0a043', T = '#1f7f82'; g.fillStyle = F; g.fillRect(0, 0, w, h);
  g.fillStyle = '#a02440'; for (let j = -1; j < 5; j++) for (let i = -1; i < 7; i++) { const x = i * w / 5 + (j % 2 ? w / 10 : 0), y = j * h / 4; g.beginPath(); g.moveTo(x, y - h / 8); g.lineTo(x + w / 10, y); g.lineTo(x, y + h / 8); g.lineTo(x - w / 10, y); g.fill(); }
  for (let j = 0; j < 5; j++) for (let i = 0; i < 6; i++) { const x = i * w / 5 + (j % 2 ? w / 10 : 0), y = j * h / 4; g.globalAlpha = .5; flower(g, x, y, 15, 8, (i + j) % 2 ? A : '#e58f86', F, K); g.globalAlpha = 1; }
  for (const s of [0, 1]) { const X = v => s ? w - v : v, R = (a, b, c) => { g.fillStyle = c; g.fillRect(min(X(a), X(b)), 0, b - a, h); }; R(0, B, N); R(0, 7, K); R(7, 11, F); R(B, B + 6, K); R(B + 6, B + 11, T); for (let k = 0; k < 6; k++) { const y = (k + .5) * h / 6, x = X(34); flower(g, x, y, 19, 8, k % 2 ? '#d5455a' : A, K, N); g.fillStyle = T; for (const e of [-1, 1]) { g.beginPath(); g.moveTo(x, y + e * h / 12 - 7); g.lineTo(x + 9, y + e * h / 12); g.lineTo(x, y + e * h / 12 + 7); g.lineTo(x - 9, y + e * h / 12); g.fill(); } } g.fillStyle = K; for (let k = 0; k < 24; k++) { g.beginPath(); const y = (k + .5) * h / 24, x = X(B + 11); g.moveTo(x, y - 5); g.lineTo(x + (s ? -7 : 7), y); g.lineTo(x, y + 5); g.fill(); } }
  g.globalAlpha = .07; for (let y = 0; y < h; y += 3) { g.fillStyle = y % 2 ? '#000' : '#fff'; g.fillRect(0, y, w, 1); } g.globalAlpha = .05; for (let i = 0; i < 1400; i++) { g.fillStyle = q() < .5 ? '#000' : '#fff'; g.fillRect(q() * w, q() * h, 3, 1); } g.globalAlpha = 1;
}
/* ترنجِ دندانه‌دار */
const shamse = (r, n = 12, k = .07) => { let d = ''; for (let i = 0; i <= n * 8; i++) { const a = i / (n * 8) * TAU, q = r * (1 - k + k * abs(cos(a * n / 2)) * 2 - k); d += (i ? 'L' : 'M') + (50 + q * sin(a)).toFixed(1) + ' ' + (50 - q * cos(a)).toFixed(1); } return d + 'Z'; };
const Atlas = {
  mode: 'play', l: 1, from: 'start', size: '', shots: {}, nodes: [],
  open(from = 'start', mode = 'play') { this.from = from; this.mode = mode; this.l = LV[Store.lvl] ? Store.lvl : 1; $('start').hidden = $('end').hidden = true; $('map').hidden = false; G.cover = true; Purse.sync(); this.build(); this.paint(); this.focus(); },
  close() { $('map').hidden = true; G.cover = false; if (this.obs) this.obs.disconnect(); if (this.from === 'end') { $('end').hidden = false; Purse.sync(); } else menu(false); },
  tab(l) { if (l === this.l) return; this.l = l; if (this.mode === 'play') { Store.lvl = l; Store.save(); } this.paint(); this.focus(); },
  /* جای هر ترنج: ردیف‌های مارپیچ، از راست شروع می‌شود */
  build() {
    const road = $('road'), W = min(road.clientWidth || viewW, 760), C = W < 520 ? 3 : 5, k = W + ':' + C; if (this.size === k && this.nodes.length) return; this.size = k; const P = W < 520 ? 30 : 46, cw = (W - 2 * P) / C, H = W < 520 ? 136 : 146, S = min(96, cw * .92), rug = $('rug'), rows = Math.ceil(STAGES / C), top = 58; rug.style.width = W + 'px'; rug.style.height = top * 2 + rows * H + 'px'; rug.replaceChildren(); this.H = H; this.top = top;
    { const cv = document.createElement('canvas'), s = 2; cv.width = W * s; cv.height = round(W * .62) * s; const g = cv.getContext('2d'), u = cv.width / 780; g.scale(u, u); drawKilim(g, 780, cv.height / u); let url = ''; try { url = cv.toDataURL('image/jpeg', .86); } catch (e) {} rug.style.backgroundImage = `url(${url})`; rug.style.backgroundSize = `100% ${round(W * .62)}px`; }
    this.pos = Array.from({ length: STAGES }, (_, i) => { const r = floor(i / C), q = i % C, x = r % 2 ? q : C - 1 - q; return [P + (x + .5) * cw, top + (r + .5) * H - 8 + (C === 3 ? (q === 1 ? 9 : 0) : 7 * sin(q * 2))]; });
    let d = ''; this.pos.forEach(([x, y], i) => { if (!i) { d += `M${x} ${y}`; return; } const [a, b] = this.pos[i - 1]; d += i % C ? ` Q${(a + x) / 2} ${(b + y) / 2 + 10} ${x} ${y}` : ` C${a + (floor(i / C) % 2 ? -1 : 1) * cw * .46} ${b + H * .4} ${x + (floor(i / C) % 2 ? -1 : 1) * cw * .46} ${y - H * .4} ${x} ${y}`; });
    const sv = document.createElement('div'); sv.id = 'trail'; sv.innerHTML = `<svg width="${W}" height="${top * 2 + rows * H}"><path d="${d}" stroke="#4a0c1c" stroke-width="15"/><path d="${d}" stroke="#f6e3bd" stroke-width="9"/><path d="${d}" stroke="#c9434f" stroke-width="3.500" stroke-dasharray="7 8"/><path id="gone" d="${d}" stroke="#ffc928" stroke-width="9"/></svg>`; rug.append(sv); this.line = $('gone'); this.len = this.line.getTotalLength(); this.at = this.pos.map(([x, y], i) => i ? this.near(x, y, i / (STAGES - 1)) : 0);
    this.nodes = this.pos.map(([x, y], i) => { const b = document.createElement('button'); b.className = 'st'; b.style.cssText = `left:${(x - S / 2).toFixed(1)}px;top:${(y - S / 2).toFixed(1)}px;width:${S}px;height:${S}px`; b.innerHTML = `<svg class="tr" viewBox="0 0 100 100"><path d="${shamse(50)}" class="t1"/><path d="${shamse(45.5)}" class="t2"/><path d="${shamse(40)}" class="t3"/></svg><canvas width="232" height="208"></canvas><u></u><s></s><b></b><i></i>`; b.onclick = () => this.tap(i + 1, b); rug.append(b); return b; });
  },
  near(x, y, u) { let a = 0, bd = 1e9; const L = this.len; for (let k = -40; k <= 40; k++) { const s = clamp(u * L + k * L / 1200, 0, L), p = this.line.getPointAtLength(s), d = hypot(p.x - x, p.y - y); if (d < bd) { bd = d; a = s; } } return a; },
  paint() {
    const l = this.l, all = this.mode === 'learn', op = Way.open(l), dn = Way.done(l); $('map').dataset.l = l; $('mT').textContent = all ? 'تمرین کلمه‌ها' : 'نقشه‌ی مرحله‌ها'; $('mP').textContent = all ? 'هر جا رو بزن، اسمِ وسیله‌هاش رو یاد بگیر. همه بازن.' : fa(Way.sum(l)) + ' از ۱۵۰ ستاره';
    const tb = $('mTabs'); if (!tb.children.length) for (const k in LV) { const b = document.createElement('button'); b.dataset.l = k; b.setAttribute('role', 'tab'); b.innerHTML = `<b>${LV[k].fa}</b><small></small>`; b.onclick = () => { SFX.init(); SFX.ding(k * 2 - 2); this.tab(+k); }; tb.append(b); } tb.hidden = all; for (const b of tb.children) { b.setAttribute('aria-selected', +b.dataset.l === l); b.lastChild.textContent = fa(Way.done(b.dataset.l)) + '/۵۰'; }
    this.line.style.strokeDasharray = all ? 'none' : `${dn ? this.at[min(dn, STAGES - 1)] : 0} ${this.len + 9}`; const now = all ? 0 : dn < STAGES ? op : 0;
    this.nodes.forEach((b, i) => { const n = i + 1, r = Way.room(l, n), s = Way.stars(l, n), st = all || s ? 'done' : n === op ? 'now' : 'lock'; b.className = 'st ' + st + (n === now ? ' pin' : ''); b.children[2].innerHTML = st === 'lock' ? LOCK : ''; b.children[3].innerHTML = !all && n % GIFT === 0 && !s ? GIFTI : ''; b.children[4].textContent = fa(n); b.children[5].innerHTML = `<em>${r.name}</em>` + (all || !s ? '' : `<span>${[1, 2, 3].map(k => STAR.replace('<svg', `<svg class="${k <= s ? 'on' : ''}"`)).join('')}</span>`); b.setAttribute('aria-label', `مرحله‌ی ${fa(n)}، ${r.name}${st === 'lock' ? '، قفل' : s ? '، ' + fa(s) + ' ستاره' : ''}`); b.dataset.i = EMB[r.id]; b.dataset.p = ''; });
    /* عکس نشانه‌ها فقط وقتی به صفحه می‌رسند، هر بار یکی */
    if (this.obs) this.obs.disconnect(); this.todo = []; this.obs = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting && !e.target.dataset.p) { e.target.dataset.p = 1; this.todo.push(e.target); } this.pump(); }, { root: $('road'), rootMargin: '260px 0px' }); for (const b of this.nodes) this.obs.observe(b);
  },
  pump() { if (this.busy || !this.todo.length) return; this.busy = true; requestAnimationFrame(() => { const t0 = performance.now(); while (this.todo.length && performance.now() - t0 < 9) this.shot(this.todo.shift()); this.busy = false; this.pump(); }); },
  shot(b) { const id = b.dataset.i, cv = b.children[1]; try { let k = this.shots[id]; if (!k) { k = this.shots[id] = document.createElement('canvas'); Thumb.draw(k, thingOf(id, .5, { umbrella: .5, pencil: .5, wrench: .5, guitar: .5, dumbbell: .3, scissors: .3, bone: .4 }[id] || 0), { rx: -1.32, ry: -.34, k: .78 }); } const g = cv.getContext('2d'); g.clearRect(0, 0, 232, 208); g.drawImage(k, 0, 0); } catch (e) { if (TEST) console.error(e); } },
  focus() { const i = this.mode === 'learn' ? 0 : Way.open(this.l) - 1, y = this.pos[i][1], r = $('road'); r.scrollTop = max(0, y - r.clientHeight * .42); },
  tap(n, b) {
    SFX.init(); const l = this.l; if (this.mode === 'learn') { SFX.tapUi(); practice(Way.room(l, n)); return; }
    if (n > Way.open(l)) { SFX.bad(); UI.toast('اول مرحله‌ی ' + fa(Way.open(l)) + ' رو ببر!'); b.animate([{ translate: '0' }, { translate: '-6px' }, { translate: '6px' }, { translate: '0' }], { duration: 260 }); return; }
    SFX.tapUi(); Store.lvl = l; Store.save(); stage(l, n);
  },
};
