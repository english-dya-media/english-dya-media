/* =====================================================================
   بازی: مامان دستور می‌دهد، بازیکن با ضربه یا کشیدن انجامش می‌دهد؛ اشتباه یا دیر = دمپایی
   همه‌ی زمان‌ها با tween و wait می‌گذرند، پس توقف بازی همه‌چیز را نگه می‌دارد
   و خالی کردن Tw هر کار نیمه‌تمامی را برای همیشه لغو می‌کند
   ===================================================================== */
const PAGE = '@english_dya', HOSTED = /github\.io$/.test(location.hostname), TEST = location.hash === '#test';
const LIVES = 3;
/* stage شماره‌ی مرحله و size تعداد دستورهایش، won و fined سکه‌های گرفته و جریمه‌شده، bribes جون‌های خریده، home جای پشتِ صفحه‌ی اول، cover یعنی نقشه روی صحنه است */
const G = { st: 'menu', paused: false, now: 0, stage: 1, size: 8, cover: false, n: 0, done: 0, gold: 0, streak: 0, top: 0, won: 0, fined: 0, bribes: 0, lives: LIVES, hints: 3, cmd: null, answer: null, left: 0, total: 1, rev: 0, shown: true, misses: [], queue: [], used: new Set(), last: [], coach: false, clean: true, home: null };
let R = null;

/* شمارنده: هر گوشی یک بازیکن، هر بار بازی یک دست. اسم یا مشخصاتی فرستاده نمی‌شود */
const Count = {
  hit(k) { if (!HOSTED) return; if (TEST) k += '-test'; try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/maman-' + k, { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} },
  round() { Kif.play(); this.hit('dast'); if (!Store.count) { Store.count = 1; Store.save(); this.hit('bazikon'); } },
};
const buzz = p => { try { if (navigator.vibrate) navigator.vibrate(p); } catch (e) {} };

/* ---------- نوشته‌ها روی صفحه ---------- */
const ICON = {
  on: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.300a8 8 0 0 1 0 11.400"/></svg>',
  off: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M16 9.500l5 5M21 9.500l-5 5"/></svg>',
  slip: '<svg viewBox="0 0 32 44"><path d="M16 2.500c7 0 10.500 5 10.500 12.500 0 5-1.600 8-1.600 13 0 8-2.900 13.500-8.900 13.500S7.100 36 7.100 28c0-5-1.600-8-1.600-13C5.500 7.500 9 2.500 16 2.500z" fill="#2d6be0" stroke="#35102c" stroke-width="3"/><path d="M6.200 17.500C8 10.500 12 8 16 8s8 2.500 9.800 9.500c-3 2.600-6 3.700-9.800 3.700s-6.800-1.100-9.800-3.700z" fill="#fff" stroke="#35102c" stroke-width="2.600" stroke-linejoin="round"/></svg>',
};
const UI = {
  bub(on) { $('bub').classList.toggle('off', !on); },
  tone(c) { const b = $('bub'); b.classList.remove('good', 'bad', 'no', 'note'); if (c) b.classList.add(c); },
  note(t) { this.tone('note'); $('wave').hidden = true; $('en').hidden = true; $('fa').textContent = t; this.bub(true); },
  /* lines: متن‌های انگلیسی (برای دستور دو مرحله‌ای دو تا)؛ hide یعنی فعلاً فقط صدا */
  text(lines, faText = '', hide = false) {
    const e = $('en'); e.replaceChildren(...lines.map((t, i) => { const p = document.createElement('p'); if (lines.length > 1) { const k = document.createElement('i'); k.textContent = i ? 'Then:' : 'First:'; p.append(k); } p.append(t); return p; }));
    e.classList.toggle('long', lines.length > 1 || lines[0].length > 28); $('fa').textContent = faText; $('wave').hidden = !hide; e.hidden = hide;
  },
  fa(t) { $('fa').textContent = t; },
  bar(k, show = true) { $('bar').style.visibility = show ? '' : 'hidden'; const b = $('bar').firstChild; b.style.transform = `scaleX(${clamp(k, 0, 1)})`; b.style.background = k > .55 ? '#2fb36a' : k > .28 ? '#ffb01f' : '#e2334d'; },
  toast(t) { const e = $('toast'); e.classList.remove('on'); e.textContent = t; void e.offsetWidth; e.classList.add('on'); },
  pop(x, y, t, c = '', top = 70) { const e = document.createElement('div'); e.className = 'pop ' + c; e.textContent = t; $('talk').append(e); const w = e.offsetWidth; e.style.left = clamp(x - w / 2, 8, max(8, viewW - w - 8)) + 'px'; e.style.top = clamp(y - 24, top, viewH - 70) + 'px'; setTimeout(() => e.remove(), 2100); },
  popAt(p, t, c) { const s = toScreen(...p); this.pop(s.x, s.y, t, c); },
  lives() { $('lives').innerHTML = Array.from({ length: LIVES }, (_, i) => ICON.slip.replace('<svg', `<svg class="${i < G.lives ? '' : 'x'}"`)).join(''); },
  dots(k) { $('dots').innerHTML = Array.from({ length: G.size }, (_, i) => `<i class="${i < k ? 'on' : i === k ? 'now' : ''}"></i>`).join(''); },
  hints() { const b = $('ask'), p = hintPrice(); b.firstChild.textContent = fa(p || G.hints); b.children[1].toggleAttribute('hidden', !p); b.classList.toggle('pay', !!p); b.classList.toggle('no', G.hinted || p > Store.coins); if (!b.hidden) this.layout(); },
  mute(v) { Store.muted = v; Store.save(); SFX.mute(v); document.querySelectorAll('.mute').forEach(b => { b.innerHTML = v ? ICON.off : ICON.on; b.classList.toggle('off', v); b.setAttribute('aria-label', v ? 'روشن کردن صدا' : 'قطع صدا'); }); if (v && G.answer) reveal(); },
  veil(t, en, n) { const v = $('veil'); v.textContent = ''; if (n) { const u = document.createElement('u'); u.textContent = 'مرحله‌ی ' + fa(n); v.append(u); } v.append(t || ''); if (en) { const e = document.createElement('em'); e.textContent = en; v.append(e); } v.classList.add('on'); return wait(.42); },
  /* سه کارت سطح؛ شماره‌ی سطح، تعداد دمپایی‌هاست. زیرش ستاره‌هایی که گرفته */
  levels() {
    const w = $('lv'); if (!w.children.length) for (const k in LV) { const b = document.createElement('button'); b.dataset.l = k; b.setAttribute('role', 'radio'); b.innerHTML = `<i>${ICON.slip.repeat(k)}</i><b>${LV[k].fa}</b><small></small>`; b.onclick = () => { SFX.init(); SFX.ding(k * 2 - 2); if (Store.lvl === +k) return; Store.lvl = +k; Store.save(); this.levels(); soon(); Light.use(R.mood, Store.lvl - 1); if (R.hour) R.hour(Look.uHour.value); }; w.append(b); }
    for (const b of w.children) { const k = +b.dataset.l; b.setAttribute('aria-checked', k === Store.lvl); b.lastChild.innerHTML = STAR + '<span>' + fa(Way.sum(k)) + '</span>'; } const l = Store.lvl, L = LV[l], n = L ? Way.open(l) : 0, all = L && Way.done(l) >= STAGES, go = $('go'); $('lvT').textContent = L ? all ? 'هر ۵۰ مرحله رو بردی! هر کدوم رو خواستی از نقشه دوباره بازی کن.' : L.sub : 'هر چی مامان به انگلیسی گفت زود انجام بده، وگرنه دمپایی! اول سطحت رو انتخاب کن.'; go.disabled = !L; go.firstElementChild.textContent = !L ? 'سطحت کدومه؟' : all ? 'نقشه‌ی مرحله‌ها' : 'شروع مرحله‌ی ' + fa(n); go.lastElementChild.textContent = L && !all ? Way.room(l, n).name : '';
  },
  unveil() { $('veil').classList.remove('on'); return wait(.3); },
  /* حباب بابا */
  dad(t, d = 2.2) { let e = this.de; if (!e) { e = this.de = document.createElement('div'); $('talk').append(e); } e.className = 'dad'; e.textContent = t; this.dt = d; this.placeDad(); requestAnimationFrame(() => e.classList.add('on')); },
  placeDad() { const e = this.de; if (!e) return; const h = Dad.top(), p = toScreen(h.x, h.y, h.z), w = e.offsetWidth, x = clamp(p.x - w / 2, 8, viewW - w - 8); e.style.transform = `translate(${x | 0}px,${(p.y - e.offsetHeight - 14) | 0}px)`; e.style.setProperty('--tx', clamp(p.x - x, 20, w - 20) + 'px'); },
  frame(dt) {
    if (this.dt > 0) { this.dt -= dt; if (this.dt <= 0) this.de.classList.remove('on'); else this.placeDad(); }
    if (!$('wave').hidden && !$('bub').classList.contains('off')) { const l = SFX.level; [...$('wave').querySelectorAll('b')].forEach((b, i) => { b.style.height = 8 + 32 * (l ? l * (.5 + .5 * abs(sin(G.now * 13 + i * 1.7))) : .1 + .08 * sin(G.now * 5 + i)) + 'px'; }); }
  },
  layout() { // جای نوک حباب زیر سر مامان و دکمه‌ی کمک روی لبه‌ی پایین روزنامه‌ی بابا
    const m = toScreen(R.mom[0], 2.6, R.mom[1]), r = $('bub').getBoundingClientRect(); if (r.width) $('bub').style.setProperty('--tail', clamp(m.x - $('bub').offsetLeft, 40, $('bub').offsetWidth - 40) + 'px');
    const p = toScreen(R.dad[0] - .05, .4, R.dad[2] + .7), a = $('ask'), w = a.offsetWidth || 128; a.style.left = clamp(p.x - w / 2, 8, viewW - w - 10) + 'px'; a.style.top = clamp(p.y - 25, 100, viewH - 56) + 'px';
  },
};
/* دستِ راهنما */
const Hand = {
  at(x, y) { $('hand').style.transform = `translate(${x}px,${y}px)`; }, show(v) { $('hand').classList.toggle('on', v); },
};

/* ---------- مامان ---------- */
const HIP = { aL: [.1, 0, .85], fL: [-.25, 0, -1.8], aR: [.1, 0, -.85], fR: [-.25, 0, 1.8] };
const Mom = {
  mode: 'idle', t: 0, anger: 0, until: 0,
  go(m, d = 0) { this.mode = m; this.t = 0; this.until = d; },
  step(dt) {
    this.t += dt; if (this.until && this.t > this.until) { this.mode = 'idle'; this.until = 0; this.t = 0; }
    const t = G.now, a = this.anger, lv = SFX.level, talk = SFX.talking, m = this.mode; let p, k = 9, slip = false, by = 0;
    let e = 1, b = 0, an = .22, mo = .55, mx = 1;
    if (m === 'sleep') { p = { torso: [.12, 0, .05 * sin(t * 1.5)], head: [.38 + .05 * sin(t * 1.5), .1, .28], aL: [0, 0, .12], aR: [0, 0, -.12] }; k = 4; e = .06; an = -.12; mo = .4 + .35 * max(0, sin(t * 1.5)); b = -.2; }
    else if (m === 'menu') { const s = sin(t * 5.2); p = { ...HIP, aR: [-2.35 + .16 * s, 0, -.42], fR: [-.45 + .16 * s, 0, 0], torso: [0, .06 * sin(t * 1.3), .03 * sin(t * 1.6)], head: [.02, .08 * sin(t * .9), .05 * sin(t * 1.3)] }; slip = true; an = .3; }
    else if (m === 'windup') { p = { ...HIP, torso: [-.16, -.45, 0], aR: [-2.95, 0, -.35], fR: [-.95, 0, 0], head: [0, .4, 0] }; k = 16; slip = true; an = .5; e = 1.12; mo = 1.7; by = -.03; }
    else if (m === 'throw') { p = { ...HIP, torso: [.42, .42, 0], aR: [-1.15, 0, .2], fR: [-.1, 0, 0], head: [-.25, -.3, 0] }; k = 26; an = .5; mo = 1.9; }
    else if (m === 'happy') { const j = abs(sin(this.t * 8)); p = { aL: [-2.5, 0, .55], fL: [-.4, 0, 0], aR: [-2.5, 0, -.55], fR: [-.4, 0, 0], torso: [0, 0, .06 * sin(this.t * 8)] }; by = .1 * j; k = 14; an = -.18; b = .5; mo = 1.3; mx = 1.15; }
    else if (m === 'good') { p = { ...HIP, aR: [-1.45, 0, -.3], fR: [-1.25, 0, .1], torso: [.04, .1, 0], head: [.1 * sin(this.t * 9), 0, .06] }; k = 13; an = -.14; b = .35; mo = .9; mx = 1.2; }
    else if (m === 'wake') { p = { aL: [-2.7, 0, .7], aR: [-2.7, 0, -.7], torso: [-.12, 0, 0], head: [-.15, 0, 0] }; k = 8; e = this.t > .5 ? 1.15 : .1; mo = 1.8; an = -.1; b = .5; }
    else if (a > .66) { const s = sin(t * 21) * (a - .5) * .3; p = { ...HIP, aR: [-2.55 + s, 0, -.42], fR: [-.5 + s, 0, 0], torso: [.05, -.08, 0], head: [.05, 0, s * .3] }; slip = true; an = .46; e = 1.1; }
    else if (talk) { p = { ...HIP, aR: [-1.05 + .3 * sin(t * 9), 0, -.42], fR: [-.85 + .25 * sin(t * 9 + 1), 0, 0], torso: [.03 * sin(t * 6), .07 * sin(t * 3), 0], head: [.06 * sin(t * 9), .06 * sin(t * 4), 0] }; k = 11; }
    else if (a > .34) { p = { aL: [-.75, 0, .1], fL: [-1.5, 0, -1.25], aR: [-.75, 0, -.1], fR: [-1.5, 0, 1.25], torso: [0, .08 * sin(t * 2), 0], head: [.06, .1 * sin(t * 2.2), .04], lR: [-.12, 0, -.08], sR: [.12 + .18 * max(0, sin(t * 15)), 0, 0] }; an = .36; }
    else p = { ...HIP, torso: [0, .04 * sin(t * 1.2), .025 * sin(t * 1.7)], head: [0, .09 * sin(t * .8), .04 * sin(t * 1.1)] };
    if (talk && m !== 'sleep') { mo = .35 + 2.1 * lv; mx = 1 + .15 * lv; }
    p.by = by + .008 * sin(t * 2.4); mom.look(e, b, an, mo, mx); mom.pose(p, k, dt); mom.slip.visible = slip;
    const red = m === 'windup' || m === 'throw' ? 1 : m === 'sleep' || m === 'happy' || m === 'good' || m === 'menu' ? 0 : smooth(.3, 1, a) * .85; RED.value = damp(RED.value, red, 7, dt);
  },
  /* یک جمله از SAYS */
  say(kind, show = true) { const l = pick(SAYS[kind]), len = SFX.voice(l[0]); if (show) { UI.tone(''); UI.text([l[1]], l[2]); UI.bar(0, false); UI.bub(true); } return max(len, .9); },
};

/* ---------- بابا: روزنامه می‌خواند، معنی را یواشکی می‌گوید و هر چیزی روی سرش جا می‌شود ---------- */
const Dad = {
  q: 0, goal: 0, t: 0, stack: [], h: 0, nod: 0,
  zone: { id: 'dad', en: 'Dad', fa: 'بابا', toys: Object.values(dad.J).filter(j => j.fill) },
  place() { const d = R.dad, s = 1.2; dad.g.scale.setScalar(s); dad.g.position.set(d[0], d[1] - .5 * s + .12, d[2]); dad.g.rotation.y = d[3]; const x = d[0], z = d[2]; this.zone.box = [x - .5, x + .46, .25, 1.95, z - .1, z + .55]; },
  top() { const v = new T3.Vector3(0, .47 + this.h, 0); dad.J.head.localToWorld(v); return v; },
  look(d = 1.6) { this.goal = 1; this.t = d; },
  step(dt) {
    if (this.t > 0 && (this.t -= dt) <= 0) this.goal = 0; this.q = damp(this.q, this.goal, 9, dt); const q = this.q, t = G.now; this.nod = damp(this.nod, 0, 3, dt);
    news.position.set(0, lerp(.34, -.02, q), .5); news.rotation.x = lerp(-.12, -.7, q) + .015 * sin(t * 1.4);
    dad.look(1, this.stack.length ? .3 : 0, 0, this.t > 0 ? .6 + .7 * abs(sin(t * 11)) : .3); dad.pose({ lL: [-1.5, .12, 0], lR: [-1.5, -.12, 0], sL: [1.5], sR: [1.5], aL: [lerp(-.95, -.6, q), 0, .5], fL: [-.62, 0, -.12], aR: [lerp(-.95, -.6, q), 0, -.5], fR: [-.62, 0, .12], head: [lerp(.12, -.12, q) + this.nod * sin(t * 20) * .3, .06 * sin(t * .7), .03 * sin(t * 1.1)] }, 10, dt);
    this.stack.forEach((s, i) => { s.rotation.z = s.rz + (.02 + i * .018) * sin(t * 2.3 + i * .6) + this.nod * .2 * sin(t * 18); });
  },
  /* چیزی روی سرش */
  wear(it) {
    const s = .8 / 1.2, y0 = .425, t = it.toy; dad.J.head.add(it); it.rotation.set(0, 0, 0); it.scale.setScalar(s); it.rz = (this.stack.length % 2 ? .09 : -.09); let hgt;
    if (it.kind === 'pot') { it.scale.set(1.02, .82, 1.02); it.rotation.x = PI; it.position.set(0, .56 + this.h, -.01); it.rz = .06; hgt = .16; }
    else if (it.kind === 'bucket') { it.scale.setScalar(.86); it.rotation.x = PI; it.position.set(0, .82 + this.h, -.01); it.rz = .07; hgt = .4; }
    else if (it.kind === 'hat') { it.scale.setScalar(.86); it.position.set(0, .375 + this.h, -.01); hgt = .22; }
    else if (it.kind === 'helmet') { it.toy.rotation.x = 0; it.toy.position.y = 0; it.scale.setScalar(1.02); it.position.set(0, .25 + this.h, -.01); it.rz = .04; hgt = .2; }
    else if (it.kind === 'crown') { it.toy.rotation.x = 0; it.toy.position.y = 0; it.scale.setScalar(.84); it.position.set(0, .37 + this.h, -.01); hgt = .2; }
    else if (it.lay) { t.rotation.x = -PI / 2; t.position.y = .05; it.position.set(0, y0 + this.h + .015, .02); hgt = .075; }
    else { t.position.y = 0; it.position.set(0, y0 + this.h, .02); hgt = it.tall * s * (it.kind === 'pillow' || it.kind === 'cushion' ? .6 : .92); if (it.kind === 'pillow' || it.kind === 'cushion') { it.rotation.x = -.9; it.position.y -= .05; } }
    it.keepX = it.rotation.x; this.h += hgt; this.stack.push(it); this.nod = 1;
  },
  drop() { for (const s of this.stack) dad.J.head.remove(s); this.stack = []; this.h = 0; },
  async tumble() { SFX.bin(); SFX.clink(); const p = this.top(); FX.puff(p.x, p.y, p.z + .2, 10); this.drop(); this.nod = 1; },
};
const DAD_HEAD = ['ای بابا! چرا رو سر من؟!', 'من که حرفی نزدم!', 'یا خدا! این چیه؟!', 'باشه، هر چی مامان بگه!', 'یکی یکی لطفاً!'];

/* ---------- گربه ---------- */
const Cat = {
  zone: { id: 'cat', en: 'cat', fa: 'گربه', toys: [cat.body, cat.head, cat.tail] }, it: { kind: 'cat', isCat: true, position: cat.g.position, scale: cat.g.scale, rotation: cat.g.rotation, tall: .85, wide: .6, toy: cat.head }, worn: [], jump: 0,
  place() { this.on = !!R.cat; cat.g.visible = this.on; for (const w of this.worn) w.parent.remove(w); this.worn = []; if (!this.on) return; const c = R.cat; cat.g.position.set(c[0], c[1], c[2]); cat.g.rotation.set(0, c[3], 0); cat.g.scale.setScalar(1.35); this.it.home = [c[0], c[1], c[2]]; this.it.state = 'home'; this.box(); },
  box() { const p = cat.g.position; this.zone.box = [p.x - .36, p.x + .36, p.y, p.y + .95, p.z, p.z + .2]; },
  hop() { this.jump = 1; }, step(dt) { if (!this.on) return; cat.step(dt); if (this.jump > 0) { this.jump = max(0, this.jump - dt * 2.4); cat.head.position.y = .4 + .1 * abs(sin(this.jump * PI * 2)); cat.body.scale.y *= 1 + .12 * sin(this.jump * PI * 3); } else cat.head.position.y = .4; },
  wear(it) { cat.head.add(it); it.rotation.set(0, 0, 0); if (it.kind !== 'glasses') { const h = it.kind === 'helmet'; if (it.lay) { it.toy.rotation.x = 0; it.toy.position.y = 0; } it.scale.setScalar(h ? .78 : it.kind === 'hat' ? .6 : .62); it.position.set(h ? 0 : .02, h ? .12 : .235, -.01); it.rotation.z = h ? 0 : -.12; } else { it.toy.rotation.x = 0; it.toy.position.y = 0; it.scale.setScalar(.56); it.position.set(0, .13, .185); } this.worn.push(it); },
};
scene.add(mom.g, dad.g, cat.g);
/* کلاه شیشه‌ای برای ماه و زیر دریا */
const bowls = [[mom.J.head, .5, .16, .045], [dad.J.head, .37, .17, .08], [cat.head, .3, .1, .07]].map(([h, r, y, a]) => { const m = new T3.Mesh(new T3.SphereGeometry(r, 28, 20), new T3.MeshBasicMaterial({ color: '#cfefff', transparent: true, opacity: a, depthWrite: false })), k = new T3.Mesh(new T3.TorusGeometry(r * .62, r * .09, 10, 34), M.vert.clone ? lam({ color: '#cfd8e2' }, { st: 'steel' }) : null), g = new T3.Group(), hi = new T3.Mesh(new T3.SphereGeometry(r * .12, 10, 8), new T3.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .8, depthWrite: false })); k.rotation.x = PI / 2; k.position.y = -r * .78; hi.scale.set(1.5, 1, .3); hi.position.set(-r * .52, r * .5, r * .66); hi.rotation.z = .7; m.renderOrder = 4; hi.renderOrder = 5; g.add(m, k, hi); g.position.y = y; g.visible = false; h.add(g); return g; });

/* ---------- وسیله‌های هر اتاق ---------- */
for (const r of ROOMS) { r.items = []; r.pool = [...new Set(CMDS[r.id].filter(c => c[3][0] === 'put' && c[3][1] !== 'cat').map(c => c[3][1]))]; }
Object.assign(Room.prototype, {
  toss(it, to, d = .4, arc = .5, s = 1, keep = false) { const a = { x: it.position.x, y: it.position.y, z: it.position.z }, s0 = it.scale.x, rz = it.rotation.z, ry = it.rotation.y; return tween(d, (k, q) => { it.position.set(lerp(a.x, to[0], k), lerp(a.y, to[1], k) + sin(q * PI) * arc, lerp(a.z, to[2], k)); it.scale.setScalar(lerp(s0, s * (it.isCat ? 1.35 : 1), k)); if (!keep) { it.rotation.z = rz * (1 - k) + sin(q * PI) * .5; it.rotation.y = ry * (1 - k); } }); },
  async home(it, d = .32) { if (!it.home) return; await this.toss(it, it.home, d, .35, 1); it.state = 'home'; it.scale.setScalar(it.isCat ? 1.35 : 1); it.rotation.set(0, it.isCat ? R.cat[3] : 0, 0); },
  keep(it) { it.state = 'kept'; this.kept.push(it); if (this.kept.length > 7) { const o = this.kept.shift(); if (!o.isCat) this.g.remove(o); } },
  free() { return this.slots.findIndex((_, i) => !this.items.some(x => x.slot === i)); },
  spawn(id, slot = this.free(), pop = true) { if (slot < 0) return null; const it = makeItem(id), s = this.slots[slot]; it.home = s; it.slot = slot; it.state = 'home'; it.position.set(...s); this.g.add(it); this.items.push(it); if (pop) { SFX.pop(); tween(.32, k => it.scale.setScalar(max(.01, k)), ease.back); } return it; },
  gone(it) { this.items = this.items.filter(x => x !== it); if (it.state !== 'kept' && it.parent === this.g) this.g.remove(it); },
  find(id) { return id === 'cat' ? Cat.it : this.items.find(x => x.kind === id && x.state === 'home'); },
});

let lately = []; // چند جای آخر
function enterRoom(r, hour = 0) {
  SFX.water(false); SFX.tv(false); SFX.quiet(); if (R) { R.g.visible = false; for (const it of R.items) R.g.remove(it); for (const it of R.kept || []) if (!it.isCat) R.g.remove(it); if (R.leave) R.leave(); }
  R = r; R.build(); lately = [r, ...lately.filter(x => x !== r)]; while (lately.length > 3) lately.pop().drop(); SFX.keep([r.id, G.ahead]); SFX.at(r.id); Light.use(r.mood, hour); for (const m of R.folks || []) m.bare(); if (R.hour) R.hour(Look.uHour.value); R.items = []; R.kept = []; R.ringing = R.knocking = false; R.g.visible = true; if (R.reset) R.reset();
  for (const id in R.zones) { const z = R.zones[id]; z.n = 0; z.on = z.start !== undefined ? z.start : false; if (z.set && !z.once && id !== 'alarm') z.set(z.on); mark2(z); } for (let i = 0; i < 40; i++) stepTweens(.05);
  G.used.clear(); G.last = []; Dad.place(); Cat.place(); for (const m of bowls) m.visible = !!R.glass; if (G.st !== 'menu') placeCam(0); mom.g.position.set(R.mom[0], .02, R.mom[1]); mom.g.rotation.y = -.1;
  const ids = shuffle(R.pool); for (let i = 0; i < R.slots.length && i < ids.length; i++) R.spawn(ids[i], i, false); UI.layout();
}
const mark2 = (z, m) => { for (const t of z.toys || []) mark(t, m); if (z.ring) z.ring.visible = !!m; };

/* ---------- انتخاب دستور ---------- */
const deck = r => [...CMDS[r.id], ...CMDS.omumi.filter(c => c[3][1] === '*' || r.zones[c[3][1]])];
const byKey = {}; for (const k in CMDS) for (const c of CMDS[k]) byKey[k + ':' + c[0]] = c;
function valid(c) {
  const [k, a, b] = c[3];
  if (k === 'set') { const z = R.zones[a]; if (!z) return false; if (z.once || a === 'alarm' || a === 'phone') return true; return !!z.on !== !!b; }
  if (k === 'put') { if (a === 'cat') return Cat.on && Cat.it.state === 'home'; if (b === 'cat') return Cat.on && !Cat.worn.some(w => w.kind === a); return true; }
  if (a === '*') return true; const z = R.zones[a]; return z ? !z.on : R.pool.includes(a) || a === 'cake';
}
const topic = c => c[3].slice(1).filter(x => typeof x === 'string');
/* سختی: سطحِ انتخابی و شماره‌ی مرحله؛ دو دستورِ اولِ هر مرحله ساده‌اند */
function level() { const q = Way.level(Store.lvl || 1, G.stage); if (G.n < 3) q.two = q.no = 0; return q; }
function choose(L, not = []) {
  const due = G.queue.findIndex(q => q.at <= G.n && valid(q.c) && !not.includes(q.c)); if (due >= 0) return G.queue.splice(due, 1)[0].c;
  const pool = deck(R).filter(c => c[4] <= L.lev && valid(c) && !not.includes(c) && !G.used.has(c[0]) && !topic(c).some(t => t !== 'dad' && t !== 'cat' && G.last.includes(t)));
  const r = Math.random(), want = r < L.no && !not.length ? 'no' : r < .42 ? 'set' : 'put'; let p = pool.filter(c => c[3][0] === want); if (!p.length) p = pool.filter(c => c[3][0] !== 'no'); if (!p.length) { G.used.clear(); p = deck(R).filter(c => valid(c) && c[3][0] !== 'no' && !not.includes(c)); }
  if (G.n < 3 && Store.lvl < 3) { const e = p.filter(c => c[4] === 1); if (e.length) p = e; } // اول کار، ساده‌ترها
  const strange = p.filter(c => c[4] === 3); if (strange.length && G.n > 2 && Math.random() < .38) p = strange; return pick(p);
}
/* چیزی که دستور لازم دارد باید روی میز باشد */
function prepare(c) {
  const [k, a] = c[3]; if (k === 'put' && a !== 'cat' && !R.find(a) || k === 'no' && ITEMS[a] && !R.find(a)) { let s = R.free(); if (s < 0) { const out = pick(R.items.filter(x => x.state === 'home' && !G.steps.some(q => topic(q).includes(x.kind)))); s = out.slot; R.gone(out); } R.spawn(a, s); }
  if (a === 'phone' && R.zones.phone) R.ringing = true; if (a === 'alarm') { R.zones.alarm.on = true; R.ringing = true; } if (k === 'no' && a === 'door') R.knocking = true;
}
function refill() { while (R.items.length < min(R.slots.length, 6 + Store.lvl)) { const have = new Set(R.items.map(x => x.kind)), ids = R.pool.filter(x => !have.has(x) && !Dad.stack.some(s => s.kind === x) && !Cat.worn.some(s => s.kind === x)); if (!ids.length || R.free() < 0) break; R.spawn(pick(ids)); } }

/* ---------- انجام کارها ---------- */
async function doSet(z, v) {
  z.on = v; if (z.sfx) SFX[z.sfx[v ? 0 : 1]](); if (z.id === 'phone') R.ringing = false; await z.set(v); if (z.once) z.on = false;
}
async function doPut(it, to, how) {
  if (!it.isCat) { it.state = 'busy'; R.items = R.items.filter(x => x !== it); }
  if (to === 'dad') {
    Dad.look(2.4);
    if (how === 'head') { if (Dad.stack.length > 3) await Dad.tumble(); const p = Dad.top(); await R.toss(it, [p.x, p.y + .05, p.z + .02], .42, .55, .8); R.g.remove(it); Dad.wear(it); SFX.thud(); FX.puff(p.x, p.y + .05, p.z + .2, 5); const l = pick(DAD_HEAD); UI.dad(l, 2); SFX.mumble(l); await wait(.35); return; }
    const p = dad.g.position; await R.toss(it, [p.x - .06, 1.42, p.z + .62], .42, .5, .82); const l = DAD_GIVE[it.kind] || 'دستت درد نکنه!';
    if (it.kind === 'glasses') { R.g.remove(it); dad.J.head.add(it); it.toy.rotation.x = 0; it.toy.position.y = 0; it.rotation.set(0, 0, 0); it.scale.setScalar(.6); it.position.set(0, .205, .235); if (Dad.specs) dad.J.head.remove(Dad.specs); Dad.specs = it; SFX.gold(); }
    else { [SFX.swish, SFX.crunch, SFX.sip][DAD_EAT[it.kind] || 0](); const y = it.position.y; tween(.55, k => { it.scale.setScalar(.82 * (1 - k * .999)); it.position.y = y - .18 * k; it.rotation.z = .4 * sin(k * 20); }).then(() => R.g.remove(it)); FX.heart(p.x, 1.75 + Dad.h, p.z + .4); }
    UI.dad(l, 2); setTimeout(() => SFX.mumble(l), 350); await wait(.6); return;
  }
  if (to === 'cat') {
    const c = cat.g.position; if (CAT_WEARS.has(it.kind)) { await R.toss(it, [c.x, c.y + .85, c.z + .1], .4, .5, .8); R.g.remove(it); Cat.wear(it); Cat.hop(); SFX.meow(); FX.stars(c.x, c.y + 1, c.z + .4, 7); return wait(.3); }
    if (it.kind === 'ball') { await R.toss(it, [c.x - .5, .03, c.z + .25], .4, .6, .85); Cat.hop(); SFX.meow(); const x = it.position.x, dir = c.x > 0 ? -1 : 1; tween(.9, (k, q) => { it.position.x = x + dir * 2.9 * k; it.position.y = .03 + .35 * abs(sin(q * 9)) * (1 - q); it.rotation.z = -dir * k * 9; it.scale.setScalar(.85 * (1 - .98 * smooth(.7, 1, q))); }, ease.lin).then(() => R.g.remove(it)); return wait(.45); }
    await R.toss(it, [c.x, c.y + .42, c.z + .42], .4, .5, .72); Cat.hop(); SFX.meow(); SFX.crunch(); FX.heart(c.x, c.y + 1.0, c.z + .3); tween(.5, k => { it.scale.setScalar(.72 * (1 - k * .999)); it.position.x = c.x + .04 * sin(k * 40); }).then(() => R.g.remove(it)); return wait(.5);
  }
  const z = R.zones[to]; it.state = 'busy'; await z.drop(it); if (it.isCat) { if (it.state !== 'home') it.state = 'kept'; Cat.box(); Cat.hop(); SFX.purr(); } else if (it.state === 'home') R.items.push(it); else if (!it.visible) R.g.remove(it);
}
function wiggle(z, it) { const L = it ? [it.toy || it] : (z.toys || []); for (const t of L) { const r = t.rotation.z; tween(.4, (k, q) => { t.rotation.z = r + .14 * sin(q * 18) * (1 - q); }, ease.lin); } }
/* اسمش را می‌گوید (بدون جریمه) */
function nameOf(z, it) { const I = it ? (it.isCat ? Cat.zone : ITEMS[it.kind]) : z; return { key: 'n:' + (it ? it.kind : z.id), en: I.en, fa: I.fa }; }

/* ---------- لمس ---------- */
const Drag = { it: null, id: -1, over: null };
function pxm(x, y, z) { const a = toScreen(x, y, z), b = toScreen(x + 1, y, z); return abs(b.x - a.x); }
function itemAt(x, y) {
  let best = null, bd = 1; const L = R.items.filter(i => i.state === 'home'); if (Cat.on && Cat.it.state === 'home' && G.st === 'play') L.push(Cat.it);
  for (const it of L) { const p = it.position, s = toScreen(p.x, p.y + it.tall * .45, p.z), r = max(25, pxm(p.x, p.y, p.z) * max(it.wide, it.tall) * .52 + 5), d = hypot(x - s.x, y - s.y) / r; if (d < bd) { bd = d; best = it; } } return best;
}
function zoneAt(x, y, ok, pad = 0) {
  let best = null, bd = 1e9; const L = Object.values(R.zones); L.push(Dad.zone); if (Cat.on) { Cat.box(); L.push(Cat.zone); }
  for (const z of L) { if (!ok(z)) continue; const r = rectOf(z.box, (z.pad || 0) + pad); if (x < r.x0 || x > r.x1 || y < r.y0 || y > r.y1) continue; const w = r.x1 - r.x0, h = r.y1 - r.y0, d = hypot((x - (r.x0 + r.x1) / 2) / w, (y - (r.y0 + r.y1) / 2) / h) * sqrt(w * h); if (d < bd) { bd = d; best = z; } } return best;
}
const canDrop = it => z => !!z.drop || z === Dad.zone || (z === Cat.zone && !it.isCat);
function down(e) {
  SFX.init(); if (G.paused || Drag.it || (G.st !== 'play' && G.st !== 'learn' && G.st !== 'menu')) return; const x = e.clientX, y = e.clientY;
  if (G.st === 'menu') { if (!SFX.talking) { Mom.say(pick(['good', 'wrong', 'hurry']), false); } return; }
  const it = itemAt(x, y); Drag.x0 = x; Drag.y0 = y; Drag.id = e.pointerId; Drag.moved = false; Drag.tap = null; Drag.early = !G.shown;
  if (G.st === 'learn') { const z = it ? null : zoneAt(x, y, z => !z.silent); if (it || z) teach(z, it); return; }
  if (!G.answer) return; const c = G.cmd[3];
  if (c[0] === 'no') { const z = it ? null : zoneAt(x, y, () => true); if (c[1] === '*' || it && it.kind === c[1] || z && z.id === c[1]) finish('dont'); else if (it || z) wiggle(z, it); return; }
  if (it) { Drag.it = it; Drag.off = e.pointerType === 'touch' ? 30 : 6; try { canvas.setPointerCapture(e.pointerId); } catch (x) {} } else { Drag.tap = zoneAt(x, y, z => !!z.set, 4) || zoneAt(x, y, () => true, 4); if (Drag.tap && Drag.tap.tapTo) Drag.tap = R.zones[Drag.tap.tapTo]; }
}
function move(e) {
  const it = Drag.it; if (!it || e.pointerId !== Drag.id) return; const x = e.clientX, y = e.clientY;
  if (!Drag.moved) { if (hypot(x - Drag.x0, y - Drag.y0) < 9) return; Drag.moved = true; it.state = 'held'; SFX.lift(); if (it.isCat) SFX.meow(); mark(it.toy, M.hot); const h = it.home; Drag.depth = _p.set(h[0], h[1] + .3, h[2]).applyMatrix4(cam.matrixWorldInverse).z * .93; }
  Drag.px = x; Drag.py = y; hover(x, y);
}
function hover(x, y) {
  const it = Drag.it, yy = y - Drag.off, z = zoneAt(x, yy, canDrop(it)) || zoneAt(x, y, canDrop(it)); if (z !== Drag.over) { if (Drag.over) { mark2(Drag.over); if (Drag.over.hover) Drag.over.hover(0); } Drag.over = z; if (z) { mark2(z, M.hot); SFX.peek(); if (z.hover) z.hover(1); } }
}
function holdStep(dt) { // وسیله زیر انگشت، کمی بالاتر تا دیده شود
  const it = Drag.it; if (!it || !Drag.moved) return; const d = -Drag.depth, h = Math.tan(cam.fov * PI / 360) * d, nx = Drag.px / viewW * 2 - 1, ny = 1 - (Drag.py - Drag.off) / viewH * 2; _p.set(nx * h * cam.aspect, ny * h - it.tall * .4, -d).applyMatrix4(cam.matrixWorld);
  const p = it.position, f = 1 - exp(-26 * dt), vx = _p.x - p.x; p.x += vx * f; p.y += (_p.y - p.y) * f; p.z += (_p.z - p.z) * f; it.rotation.z = damp(it.rotation.z, clamp(-vx * 1.6, -.6, .6), 12, dt); it.scale.setScalar(damp(it.scale.x, (it.isCat ? 1.35 : 1) * 1.12, 12, dt));
}
function letGo() { const it = Drag.it, z = Drag.over; if (it) mark(it.toy); if (z) { mark2(z); if (z.hover) z.hover(0); } Drag.it = Drag.over = null; return [it, z]; }
/* جای درستِ همین دستور؛ اگر چند چیز روی صفحه روی هم افتاده باشند، شک به نفع بازیکن است */
function wanted(x, y, put) { if (!G.answer || !G.cmd) return null; const [k, a, to] = G.cmd[3]; if (k !== (put ? 'put' : 'set')) return null; const z = put ? to === 'head' || to === 'dad' ? Dad.zone : to === 'cat' ? Cat.zone : R.zones[to] : R.zones[a]; if (!z || put && (!Drag.it || Drag.it.kind !== a)) return null; const r = rectOf(z.box, z.pad || 0); return x > r.x0 && x < r.x1 && y > r.y0 && y < r.y1 ? z : null; }
function up(e) {
  if (e.pointerId !== Drag.id) return; const x = e.clientX, y = e.clientY, tap = Drag.tap; Drag.id = -1; Drag.tap = null;
  if (Drag.it) {
    if (!Drag.moved) { const [it] = letGo(), w = wanted(x, y); if (w) return act({ k: 'set', id: w.id, z: w }); if (G.answer) { const n = nameOf(null, it); if (!SFX.talking) SFX.voice(n.key); wiggle(null, it); } return; } // ضربه روی وسیله: فقط اسمش
    hover(x, y); const w = wanted(x, y - Drag.off, 1) || wanted(x, y, 1), q = letGo(), it = q[0], z = w || q[1]; let far = !!w || hypot(x - Drag.x0, y - Drag.y0) > 16;
    if (z && !w) { const r = rectOf(z.box), cx = (r.x0 + r.x1) / 2, cy = (r.y0 + r.y1) / 2; if (Drag.x0 > r.x0 && Drag.x0 < r.x1 && Drag.y0 > r.y0 && Drag.y0 < r.y1) far = hypot(Drag.x0 - cx, Drag.y0 - cy) - hypot(x - cx, y - Drag.off - cy) > 12; } // وسیله‌ای که از اول جلوی سطل بوده، باید واقعاً به طرفش برود
    if (!z || !far || !G.answer || e.type === 'pointercancel') { SFX.drop(); it.state = 'busy'; R.home(it); return; } act({ k: 'put', id: it.kind, to: z.id, it, z }); return;
  }
  if (tap && G.answer && hypot(x - Drag.x0, y - Drag.y0) < 24) { const w = wanted(x, y); if (w) return act({ k: 'set', id: w.id, z: w }); if (tap === Dad.zone) return hint(); if (tap.set) act({ k: 'set', id: tap.id, z: tap }); else { if (tap === Cat.zone) { Cat.hop(); SFX.meow(); } wiggle(tap); if (!SFX.talking && !tap.silent) SFX.voice('n:' + tap.id); } }
}
/* داوری */
function act(a) {
  const c = G.cmd[3], [k, x, to] = c, T = to === 'head' ? 'dad' : to;
  if (a.k === 'set') {
    if (k === 'set' && a.id === x) { finish('ok', () => doSet(a.z, !!to)); return; }
    if (k === 'put' && (a.id === to || a.id === 'water' && to === 'sink' || a.id === 'bed' && to === 'underbed' || R.zones[to] && R.zones[to].via === a.id)) { doSet(a.z, !a.z.on); return; } // در یخچال را اول باز کردن اشکالی ندارد
    wiggle(a.z); finish('bad', null, a); return;
  }
  if (k === 'put' && a.id === x && a.to === T) { finish('ok', () => doPut(a.it, a.to, to === 'head' ? 'head' : 'give')); return; }
  a.it.state = 'busy'; R.home(a.it); finish('bad', null, a);
}
function finish(r, run = null, a = null) { const f = G.answer; if (!f) return; if (Drag.it) { const [it] = letGo(); it.state = 'busy'; R.home(it); } if (r === 'bad' && G.coach) { SFX.bad(); G.nudge = 1; return; } G.answer = null; f({ r, run, a }); }

/* ---------- نوشته‌ی دستور کِی دیده شود ---------- */
function reveal() { if (G.shown) return; G.shown = true; $('wave').hidden = true; $('en').hidden = false; }
const hintPrice = () => G.hints > 0 ? 0 : 2 * Lv().x;
function hint() {
  if (!G.answer || G.hinted || G.coach) return; const c = hintPrice(), d = R.dad; if (c > Store.coins) { UI.dad('سکه نداری که! خودت گوش کن!', 1.8); SFX.mumble('سکه نداری که خودت گوش کن'); Dad.look(1.6); return; }
  if (c) Purse.lose(c, [d[0], 1.1, d[2] + .5], false); else G.hints--; G.hinted = true; G.used3 = true; const t = 'میگه: ' + G.steps.map(c => c[2].replace(/[.]$/, '')).join('، بعد '); Dad.look(3.2); UI.dad(t, 3.4); SFX.mumble(t); G.left = min(G.total, G.left + 3); reveal(); UI.hints();
}
function askAgain() { if (!G.answer || !G.say) return; SFX.init(); G.say(); }

/* ---------- یک دستور ---------- */
async function speak(list, rate) { // همه‌ی تکه‌ها را پشت هم می‌گوید؛ اگر وسطش جواب داده شد قطع می‌شود
  const id = G.sid = (G.sid || 0) + 1, two = list.length > 1; for (let i = 0; i < list.length; i++) { if (two) { const l = SFX.voice(i ? 'then' : 'first', rate); if (l) await wait(l + .06); if (G.sid !== id || !G.answer) return 0; } const l = SFX.voice(list[i][0], rate); if (!l) reveal(); await wait(l ? l + (i < list.length - 1 ? .22 : 0) : .4); if (G.sid !== id || !G.answer) return 0; } return 1;
}
async function ordeal(L) {
  const first = choose(L), [k] = first[3]; G.steps = [first];
  if (k !== 'no' && Math.random() < L.two && !G.coach) { const b = choose(L, deck(R).filter(c => c[3][0] === 'no' || topic(c).some(t => topic(first).includes(t)))); if (b && b !== first) G.steps.push(b); }
  for (const c of G.steps) prepare(c); await wait(.22); refill();
  const two = G.steps.length > 1; G.cmd = first; G.step = 0; G.hinted = false; G.used3 = false; G.shown = false; G.nudge = 0; UI.hints(); UI.tone(k === 'no' ? 'no' : ''); const newNo = k === 'no' && !Store.seen.no; if (newNo) Store.seen.no = 1; if (two && !Store.seen.two) { Store.seen.two = 1; UI.toast('دو تا کار، به ترتیب!'); } UI.text(G.steps.map(c => c[1]), G.coach || newNo ? first[2] : '', !G.coach && !Store.muted && !newNo); if (newNo) G.shown = true; if (G.coach || Store.muted) G.shown = true; UI.bub(true); UI.bar(1, !G.coach); Mom.anger = 0; Mom.go('idle');
  const T = k === 'no' ? (first[3][1] === '*' ? 3.4 : 4.2) : L.T + (two ? 4.5 : 0); G.total = G.left = T; G.hold = true; G.hurried = false;
  let res; const wants = () => new Promise(ok => { G.answer = ok; }); let p = wants();
  G.say = () => speak(G.steps.slice(G.step), L.rate).then(ok => { if (ok && G.hold) { G.hold = false; G.rev = L.rev; } }); G.say();
  if (G.coach) coach(first); $('ask').hidden = k === 'no' || G.coach; UI.layout();
  for (;;) { res = await p; if (res.r === 'ok' && G.step < G.steps.length - 1) { // مرحله‌ی اول دستور دوتایی
      const go = res.run; $('en').children[G.step].classList.add('ok'); SFX.ding(0); G.step++; G.cmd = G.steps[G.step]; p = wants(); go(); continue; } break; }
  Hand.show(false); G.coachT = null; $('ask').hidden = true; R.knocking = false; if (first[3][1] === 'phone' && k === 'no') R.ringing = false; return { ...res, gold: res.r === 'ok' && Drag.early && !G.used3 && k !== 'no', c: G.cmd }; // گوش طلایی: پیش از دیدن نوشته دست به کار شده
}
/* زمان دستور */
function stepRound(dt) {
  if (!G.answer || G.st !== 'play') return; if (!G.shown && !G.hold) { G.rev -= dt; if (G.rev <= 0) reveal(); } if (G.coach) { return; }
  const no = G.cmd[3][0] === 'no'; if (G.hold && !no && G.steps.length < 2) dt *= .35; else if (G.hold) dt = 0; if (Drag.it && Drag.moved) dt *= .5; G.left -= dt; const q = G.left / G.total; UI.bar(q); if (!no) { Mom.anger = 1 - q; if (q < .45 && !G.hurried && !SFX.talking) { G.hurried = true; const l = pick(SAYS.hurry); SFX.voice(l[0]); } const s = Math.ceil(G.left); if (G.left < 3 && s !== G.tk) { G.tk = s; SFX.tick(s < 2); } }
  if (G.left <= 0) finish(no ? 'ok' : 'late');
}
/* راهنمای بار اول: دست نشان می‌دهد چه‌کار کند */
function coach(c) {
  const [k, a, to] = c[3]; G.coachT = 0; const spot = b => { const r = rectOf(b); return [(r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2]; }, zt = to === 'head' || to === 'dad' ? Dad.zone : to === 'cat' ? Cat.zone : R.zones[to];
  G.coachF = t => { const it = k === 'put' ? R.find(a) : null, z = k === 'set' ? R.zones[a] : zt; if (k === 'put' && !it) return Hand.show(false); mark2(z, M.hint); if (it && !Drag.moved) mark(it.toy, M.hint); if (k === 'set') { const [x, y] = spot(z.box), q = (t % 1.1) / 1.1; Hand.at(x, y + 16 * abs(sin(q * PI))); } else { const p = it.position, s = toScreen(p.x, p.y + .2, p.z), [x, y] = spot(z.box), q = clamp(((t % 2) / 2 - .15) / .6, 0, 1), e = ease.io(q); Hand.at(lerp(s.x, x, e), lerp(s.y, y, e)); } Hand.show(!Drag.moved); };
  G.coachOff = () => { mark2(k === 'set' ? R.zones[a] : zt); const it = R.find(a); if (it) mark(it.toy); };
}

/* ---------- دمپایی ---------- */
const fly = new T3.Group(); fly.visible = false; scene.add(fly);
const _e2 = new T3.Euler(), _q2 = new T3.Quaternion();
/* چسبیده به شیشه‌ی گوشی: هر چه دوربین بلرزد، دمپایی سر جایش روی صفحه می‌ماند */
function stick(s) { fly.position.set(s.x, s.y, -s.d).applyMatrix4(cam.matrixWorld); fly.quaternion.copy(cam.quaternion).multiply(_q2.setFromEuler(_e2.set(-PI / 2, 0, s.roll, 'ZXY'))); }
async function slap(last) {
  Mom.go('windup'); SFX.creak(); await wait(.42); const a = new T3.Vector3(), end = { x: 0, y: last ? 0 : .02, d: last ? .7 : 1.15, roll: last ? .1 : .24 }, W = ARMS[Store.arm] || ARMS.slipper, big = W.thing ? last ? 1.3 : 1.25 : last ? 4.1 : 1.6, q0 = new T3.Quaternion(), to = new T3.Vector3(), qe = new T3.Quaternion(); mom.slip.getWorldPosition(a); Mom.go('throw'); SFX.whoosh(); fly.visible = true;
  await tween(last ? .62 : .46, (k, q) => { stick(end); to.copy(fly.position); qe.copy(fly.quaternion); fly.position.lerpVectors(a, to, k); fly.position.y += sin(q * PI) * .5; q0.setFromEuler(_e2.set(q * 15, q * 5, 0)); fly.quaternion.copy(q0).slerp(qe, smooth(.6, 1, q)); fly.scale.setScalar(lerp(1.9, big, k)); }, ease.in);
  const A = W; fly.stick = end; SFX[A.sfx](); if (A.goo) goo(A.goo); if (last) SFX.big(); buzz(last ? [90, 40, 160] : 90); Cam.shake = last ? 1.4 : 1; const F = $('flash'); F.style.transition = 'none'; F.style.opacity = .85; requestAnimationFrame(() => requestAnimationFrame(() => { F.style.transition = 'opacity .35s'; F.style.opacity = 0; })); UI.pop(viewW / 2, viewH * .36, A.say, 'slap'); Mom.go('idle'); Mom.anger = .5;
  tween(.22, (k, q) => { fly.scale.setScalar(big * (1 + .16 * sin(q * PI))); }); await wait(last ? 1.0 : .5); if (!last) return unstick();
}
async function unstick() { const e = fly.stick, y = e.y, r = e.roll; SFX.slide(); await tween(.55, k => { e.y = y - 1.25 * k; e.roll = r + .3 * k; }, ease.in); fly.visible = false; fly.stick = null; }
/* خامه‌ی کیک روی شیشه */
function goo(c) { const e = document.createElement('div'); e.innerHTML = `<svg viewBox="0 0 200 200" style="position:absolute;left:50%;top:42%;width:min(92vw,560px);translate:-50% -50%"><path fill="${c}" d="M100 22c14-20 34 2 30 20 20-14 40 4 26 22 26-4 32 22 12 32 24 8 16 36-8 32 10 14 0 30-14 26l-2 34c0 10-14 10-14 0l-2-24c-8 10-20 8-24 0l-3 44c0 12-16 12-16 0l-3-46c-10 12-26 6-26-6-20 8-34-12-20-26-26 0-28-26-6-32-18-14-4-36 16-28-10-22 14-36 28-22 0-18 16-32 26-26z"/></svg>`; $('talk').append(e); e.animate([{ opacity: 1, transform: 'scale(.3)' }, { opacity: 1, transform: 'scale(1)', offset: .08 }, { opacity: 1, transform: 'translateY(20px)', offset: .6 }, { opacity: 0, transform: 'translateY(120px)' }], { duration: 2000 }).onfinish = () => e.remove(); }
/* بعد از اشتباه: معنی و انجام درستش */
async function correct(c) {
  const [k, a, to] = c[3]; UI.tone('bad'); UI.text([c[1]], c[2]); UI.bar(0, false); UI.bub(true); const l = SFX.voice(c[0]); if (k === 'no') return wait(max(1.7, l + .6));
  const z = k === 'set' ? R.zones[a] : to === 'head' || to === 'dad' ? Dad.zone : to === 'cat' ? Cat.zone : R.zones[to], it = k === 'put' ? R.find(a) : null, spot = b => { const r = rectOf(b); return [(r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2]; }, [x, y] = spot(z.box); mark2(z, M.hint);
  if (it) { mark(it.toy, M.hint); const s = toScreen(it.position.x, it.position.y + .2, it.position.z); Hand.at(s.x, s.y); Hand.show(true); await wait(.5); await tween(.7, e => { Hand.at(lerp(s.x, x, e), lerp(s.y, y, e)); }); mark(it.toy); mark2(z); const j = doPut(it, to === 'head' ? 'dad' : to, to === 'head' ? 'head' : 'give'); await wait(.2); Hand.show(false); await j; }
  else if (k === 'put') await wait(.8);
  else { Hand.at(x, y + 18); Hand.show(true); await wait(.55); await tween(.25, e => Hand.at(x, y + 18 - 18 * sin(e * PI))); mark2(z); await doSet(z, !!to); Hand.show(false); }
  await wait(max(.7, l - 1.4));
}

/* ---------- جریان بازی ---------- */
const POCKET = () => [mom.g.position.x - .1, 1.25, mom.g.position.z + .45];
/* جایی که کار انجام شد؛ سکه‌ها از همان‌جا می‌پرند */
function spotOf(c) { const [k, a, to] = c[3]; if (k === 'no') return [mom.g.position.x - .4, 1.7, mom.g.position.z + .6]; const z = k === 'set' ? R.zones[a] : to === 'head' || to === 'dad' ? Dad.zone : to === 'cat' ? Cat.zone : R.zones[to], b = z.box; return [(b[0] + b[1]) / 2, (b[2] + b[3]) / 2, b[5] + .15]; }
async function voiceReady(r) { const ok = () => Store.muted || SFX.ready(r.id) && SFX.ready('omumi'); let k = 0; for (let t = 0; t < 30 && !ok(); t += .2) { const q = t < .7 ? 0 : t < 9 ? 1 : 2; if (q > k) { k = q; UI.veil(q < 2 ? 'صدای مامان تو راهه…' : 'اینترنتت کنده! یه کم دیگه صبر کن…'); } await wait(.2); } if (!ok()) UI.toast('صدا نرسید؛ فعلاً بخون!'); }
/* یک مرحله از اول تا آخر. درست یعنی همه‌ی دستورها تمام شد، غلط یعنی جون‌ها ته کشید */
async function orders(r) {
  G.st = 'play'; Mom.anger = 0; SFX.music(true, 1 + G.stage * .003 + (Store.lvl - 1) * .05); SFX.amb(r.amb);
  const kind = SAYS[r.id] ? r.id : 'wake'; Mom.go('wake', 1.1); await wait(Mom.say(kind) + .35);
  const x = Lv().x, tut = !Store.tut ? (r.tut || []).filter(t => byKey[r.id + ':' + t]) : [];
  for (let j = 0; j < G.size; j++) {
    UI.dots(j); G.n++; const L = level(); if (tut.length) { const c = byKey[r.id + ':' + tut.shift()]; G.coach = true; G.queue.unshift({ c, at: 0 }); } else if (G.coach) { G.coach = false; Store.tut = 1; Store.save(); UI.bub(false); UI.toast('حالا نوبتِ خودته!'); SFX.level(); await wait(1.3); }
    const wasCoach = G.coach, res = await ordeal(L), c = res.c, key = c[0]; if (G.coachOff) { G.coachOff(); G.coachOff = null; } G.used.add(key); G.last = topic(c);
    if (res.r === 'ok') {
      if (window.Mamur) Mamur.kard('dastur'); const no = c[3][0] === 'no', at = spotOf(c), job = res.run ? res.run() : null; G.done++; G.streak++; G.top = max(G.top, G.streak); reveal(); UI.tone('good'); UI.fa(G.steps.map(q => q[2]).join(' ')); UI.bar(0, false); if (G.steps.length > 1) $('en').lastChild.classList.add('ok');
      Mom.anger = 0; const hero = G.streak % 5 === 0; Mom.go(hero ? 'happy' : 'good', hero ? 1.5 : .9); Purse.win(x * (res.gold ? 2 : 1) * G.steps.length, at);
      if (res.gold) { G.gold++; SFX.gold(); UI.pop(viewW * .5, viewH * .4, 'گوش طلایی!', 'gold'); if (!Store.seen.gold) { Store.seen.gold = 1; Store.save(); setTimeout(() => { UI.dad('گوش طلایی یعنی قبل از دیدنِ نوشته، فقط با گوش دادن فهمیدی! سکه‌ش هم دو برابره.', 3.8); Dad.look(3); SFX.mumble('گوش طلایی یعنی فقط با گوش دادن فهمیدی'); }, 900); } } else SFX.ding(G.streak % 6);
      if (hero) { UI.toast(fa(G.streak) + ' تا پشت سر هم!'); const m = R.mom; FX.stars(m[0] - .5, 2.6, m[1] + .6, 14); Purse.win(x, POCKET(), 'جایزه'); }
      if (job) await job; if (hero || no || Math.random() < .3 && !wasCoach) { const l = pick(SAYS.good), len = SFX.voice(l[0]); UI.text([l[1]], l[2]); await wait(max(.75, len + .1)); } else await wait(.16);
      follow(key);
    } else {
      G.streak = 0; G.wrong++; G.lives--; if (!G.misses.some(m => m[0] === key)) G.misses.push(c); R.ringing = false; const z = R.zones[c[3][1]]; if (res.r === 'dont' && z && z.oops) z.oops(); const said = pick(SAYS[res.r === 'late' ? 'late' : res.r === 'dont' ? 'dont' : 'wrong']); UI.tone('bad'); UI.text([said[1]], said[2]); UI.bar(0, false); SFX.bad(); Mom.anger = 1; await wait(.12); const len = SFX.voice(said[0]); await wait(max(.5, len - .3)); const last = G.lives <= 0; await slap(last); UI.lives();
      const fine = Purse.lose(x, POCKET()); if (fine && !Store.seen.fine) { Store.seen.fine = 1; Store.save(); UI.toast('جریمه شدی!'); await wait(.9); }
      if (last) { if (!await bribe()) return false; await unstick(); const l = SAYS.okay[0], n = SFX.voice(l[0]); UI.tone(''); UI.text([l[1]], l[2]); UI.bub(true); await wait(max(1, n)); }
      await correct(c); G.queue.push({ c, at: G.n + 3 }); R.ringing = false;
    }
    UI.bub(false); await wait(.14);
  }
  UI.dots(G.size); return true;
}
/* جون‌ها تمام شد: اگر سکه داری، دل مامان را به دست بیاور */
async function bribe() {
  const c = 6 * Lv().x * (G.bribes + 1); if (Store.coins < c) return false; UI.bub(false); $('brN').textContent = 'با ' + fa(c) + ' سکه ادامه بده'; $('bribe').hidden = false; const y = await new Promise(ok => { G.deal = ok; }); G.deal = null; $('bribe').hidden = true; if (!y) return false;
  Purse.lose(c, POCKET(), false); SFX.buy(); G.bribes++; G.lives = 1; UI.lives(); Mom.go('good', 1.2); Mom.anger = 0; await wait(.5); return true;
}
/* کاری که باز/روشن شد، کمی بعد باید بسته/خاموش شود */
function follow(key) { const m = /^(\w+)([01])$/.exec(key); if (!m) return; const k = m[1] + (m[2] === '1' ? '0' : '1'), c = byKey[R.id + ':' + k] || byKey['omumi:' + k]; if (c && (m[1] === 'light' && m[2] === '0' || Math.random() < .75)) G.queue.push({ c, at: G.n + 2 + floor(Math.random() * 2) }); }
/* شروع مرحله‌ی n از سطح l */
async function stage(l, n) {
  if (Ear.first(() => stage(l, n))) return; const r = Way.room(l, n), next = n < STAGES ? Way.room(l, n + 1) : null; Tw.length = 0; clean(); Object.assign(G, { st: 'intro', drill: false, stage: n, size: Way.size(n), n: 0, done: 0, gold: 0, streak: 0, top: 0, won: 0, fined: 0, bribes: 0, wrong: 0, lives: LIVES, hints: Lv().hints, misses: [], queue: [], coach: false, answer: null, ahead: next && next.id }); if (Dad.specs) { dad.J.head.remove(Dad.specs); Dad.specs = null; }
  Store.plays++; Store.save(); Count.round(); await UI.veil(r.name, r.en, n); for (const id of ['start', 'end', 'map']) $(id).hidden = true; G.cover = false; Cam.goal = null; Film.g.dof = 0; SFX.music(false); SFX.load('omumi'); SFX.load(r.id);
  enterRoom(r, l - 1); Object.assign(Cam.cur, Cam.base); placeCam(0); $('hud').hidden = false; Purse.sync(); UI.lives(); UI.dots(0); await voiceReady(r); if (next) SFX.load(next.id); if (!Store.seen[r.id]) await learn(r); else { Mom.go('idle'); await wait(.25); await UI.unveil(); }
  if (await orders(r)) { // مرحله تمام شد
    const s = G.bribes ? 1 : max(1, 3 - G.wrong), W = Way.win(l, n, s), m = [0, 1.7, 3], y = SAYS.win; G.st = 'intro'; UI.toast('بردی!'); SFX.record(); Mom.go('happy', 2.2); FX.stars(0, 2, 3, 14); if (W.coins) Purse.win(W.coins, m, W.first ? 'جایزه' : 'ستاره‌ی تازه'); const v = pick(y); UI.tone('good'); UI.text([v[1]], v[2]); UI.bar(0, false); UI.bub(true); wait(.25).then(() => SFX.voice(v[0])); await wait(2.3); if (W.gift) { G.st = 'intro'; Purse.win(W.gift, m); } over(s, W);
  } else over(0);
}
/* همه‌ی کارهای نیمه‌تمام و چیزهای روی صفحه پاک می‌شود */
function clean() { letGo(); G.answer = G.wake = null; G.coach = false; G.coachF = null; G.deal = null; SFX.hush(); Dad.drop(); Coin3.clear(); fly.visible = false; fly.stick = null; for (const m of marks) m.e.remove(); marks = []; for (const id of ['hud', 'pause', 'learn', 'story', 'ask', 'bribe', 'shop']) $(id).hidden = true; $('hud').classList.remove('bare'); UI.bub(false); UI.dt = 0; if (UI.de) UI.de.classList.remove('on'); Hand.show(false); if (Light.k < 1) Light.set(1); }
/* مامان خواب است: به هر چیز دست بزنی اسمش را می‌شنوی */
let seen = new Set(), marks = [];
async function learn(r, label = 'بیدارش کن!') {
  const woke = new Promise(ok => { G.wake = ok; }); G.st = 'learn'; seen = new Set(); Mom.go('sleep'); $('learn').hidden = false; $('lGo').firstChild.textContent = label; Cam.goal = { y: Cam.base.y - .82, d: Cam.base.d * 1.05 }; UI.note('هیس! مامان خوابه. به وسایل دست بزن تا اسمشون رو یاد بگیری'); $('ask').hidden = true; $('hud').hidden = false; $('hud').classList.add('bare');
  marks = [...Object.values(r.zones).filter(z => !z.silent), Dad.zone, ...(Cat.on ? [Cat.zone] : []), ...r.items].map(o => { const e = document.createElement('div'); e.className = 'dotq'; $('talk').append(e); return { o, e }; }); placeMarks(); lText(); await UI.unveil();
  await woke; G.wake = null; for (const m of marks) m.e.remove(); marks = []; $('learn').hidden = true; $('hud').classList.remove('bare'); Store.seen[r.id] = 1; Store.save(); Cam.goal = null; UI.bub(false);
}
function lText() { $('lT').textContent = seen.size ? fa(seen.size) + ' از ' + fa(marks.length) + ' اسم' : ''; }
function placeMarks() { for (const { o, e } of marks) { let s; if (o.box) { const r = rectOf(o.box); s = { x: (r.x0 + r.x1) / 2, y: (r.y0 + r.y1) / 2 }; } else s = toScreen(o.position.x, o.position.y + o.tall * .5, o.position.z); e.style.translate = `${s.x}px ${s.y}px`; } }
function teach(z, it) {
  const n = nameOf(z, it), o = z || it, len = SFX.voice(n.key, min(1, Lv().rate), true); UI.tone(''); UI.text([n.en], n.fa); UI.bar(0, false); UI.bub(true); G.say = () => SFX.voice(n.key, min(1, Lv().rate)); wiggle(z, it); if (o === Cat.zone) Cat.hop(); if (!len) SFX.pop(); if (Store.muted && !seen.size) UI.toast('صدا خاموشه!'); seen.add(n.key); const m = marks.find(m => m.o === o); if (m) m.e.remove(); lText(); if (seen.size === marks.length) { SFX.record(); UI.toast('همه رو بلدی!'); }
}
async function practice(r) { // تمرین: فقط اسمِ وسیله‌های یک جا، بدون امتیاز
  if (Ear.first(() => practice(r))) return; SFX.music(false); Tw.length = 0; clean(); G.st = 'intro'; G.drill = true; G.ahead = ''; Cam.goal = null; Film.g.dof = 0; SFX.load('omumi'); SFX.load(r.id); await UI.veil(r.name, r.en); for (const id of ['start', 'end', 'map']) $(id).hidden = true; G.cover = false; enterRoom(r, max(0, Store.lvl - 1)); Object.assign(Cam.cur, Cam.base); await voiceReady(r); await learn(r, 'یه جای دیگه'); await UI.veil(''); clean(); G.st = 'menu'; Atlas.open('start', 'learn'); UI.unveil();
}
/* صدای مرحله‌ی بعد از همین حالا بیاید */
function soon() { SFX.load('omumi').then(() => { const l = Store.lvl; if (G.st === 'menu' && LV[l] && Way.done(l) < STAGES) SFX.load(Way.room(l, Way.open(l)).id); }); }
/* fresh: یک جای تازه */
function menu(fresh = true) {
  Tw.length = 0; clean(); G.st = 'menu'; G.cover = G.drill = false; G.ahead = ''; SFX.music(true, .94, .5); SFX.amb(''); Purse.sync(); if (fresh || !G.home) G.home = Order.next(); enterRoom(G.home, max(0, Store.lvl - 1)); soon();
  for (const id of ['end', 'map']) $(id).hidden = true; $('start').hidden = false; UI.levels(); menuPose(); Mom.go('menu'); Mom.anger = 0; Cam.goal = menuCam(); Object.assign(Cam.cur, Cam.base, Cam.goal); $('veil').classList.remove('on'); blurBack();
}
const blurBack = () => Object.assign(Film.g, { dof: .8, near: Cam.goal.d + .9, far: Cam.goal.d + 3.4 });
/* صفحه‌ی اول: مامان جلو، بابا از پشت روزنامه سرک می‌کشد */
function menuPose() { for (const it of R.items) it.visible = false; if (viewW > viewH) return; dad.g.position.set(R.dad[0] - .04, .46 - .6 + .12 - .36, 3.9); dad.g.rotation.y = -.3; if (R.pose) R.pose(true); }
const menuCam = () => { const m = R.mom[0], z = R.mom[1]; return viewW > viewH ? { x: m + min(1.5, 1.05 * viewW / viewH / 1.6), y: 1.62, z, d: 5.3, pitch: .08 } : { x: m - .56, y: .8 - clamp((viewH - 740) / 104, 0, 1) * .2, z, d: clamp(3.5 / (viewW / viewH), 6, 7.8) + clamp((780 - viewH) / 100, 0, 1.4) * .75, pitch: .12 }; };
/* نتیجه‌ی مرحله. s ستاره‌ها (صفر یعنی باخت)، W جایزه‌ها */
function over(s, W = { coins: 0, gift: 0 }) {
  const l = Store.lvl, n = G.stage, r = R, last = n >= STAGES, more = s && !last, E = $('end'); G.st = 'over'; SFX.music(false); SFX.water(false); SFX.tv(false); SFX.quiet(); SFX.amb(''); R.ringing = false; $('hud').hidden = true; $('ask').hidden = true; UI.bub(false); fly.visible = false; fly.stick = null; Cam.goal = { ...menuCam(), pitch: .2 }; if (viewW <= viewH) { Cam.goal.x = R.mom[0] - .1; Cam.goal.y -= .4; } dad.g.position.y -= .4; Mom.go('menu'); blurBack();
  E.classList.toggle('lost', !s); $('eT').textContent = s ? last ? 'سطح ' + LV[l].fa + ' رو تموم کردی!' : 'مرحله‌ی ' + fa(n) + ' رو بردی!' : 'این دفعه مامان برد!'; $('eP').textContent = s ? [, 'با دو تا غلط. برای سه ستاره دوباره بازی کن.', 'فقط یه غلط داشتی!', 'بدون حتی یه غلط!'][s] : fa(G.done) + ' تا از ' + fa(G.size) + ' تا کار رو انجام دادی.'; if (s === 1 && G.bribes) $('eP').textContent = 'با جونِ خریده شده. برای سه ستاره دوباره بازی کن.';
  $('eStars').innerHTML = [1, 2, 3].map(k => STAR.replace('<svg', `<svg class="${k <= s ? 'on' : ''}" style="--d:${.35 + k * .28}s"`)).join(''); for (let k = 1; k <= s; k++) wait(.45 + k * .28).then(() => SFX.ding(k * 2));
  $('eL').textContent = 'سطح ' + LV[l].fa; $('eL').style.setProperty('--k', LV[l].color); $('eR').textContent = 'مرحله‌ی ' + fa(n) + '، ' + r.name; $('cIn').textContent = fa(G.won); $('cOut').textContent = fa(G.fined); $('eG').hidden = !W.gift; if (W.gift) $('eGn').textContent = 'جایزه‌ی ' + fa(n) + ' مرحله: ' + fa(W.gift) + ' سکه'; Purse.sync();
  const ul = $('eW').lastElementChild, L = G.misses.slice(-3).reverse(); $('eW').hidden = !L.length; $('eW').firstElementChild.textContent = 'اینا رو اشتباه زدی. بزن دوباره بشنو:';
  ul.replaceChildren(...L.map(c => { const li = document.createElement('li'), b = document.createElement('button'), d = document.createElement('div'), e = document.createElement('em'), s = document.createElement('small'); b.innerHTML = ICON.on; b.firstChild.style.color = '#e2334d'; e.textContent = c[1]; e.lang = 'en'; s.textContent = c[2]; d.append(e, s); b.append(d); b.onclick = () => { SFX.init(); SFX.voice(c[0], min(1, Lv().rate)); }; li.append(b); return li; }));
  const a = $('again'); a.firstElementChild.textContent = more ? 'مرحله‌ی ' + fa(n + 1) : s ? 'نقشه‌ی مرحله‌ها' : 'دوباره امتحان کن'; a.lastElementChild.textContent = more ? Way.room(l, n + 1).name : ''; $('bRe').hidden = !s; G.next = () => more ? stage(l, n + 1) : s ? Atlas.open('end') : stage(l, n); $('bStory').hidden = !Way.done(l);
  E.hidden = false; const p = E.firstElementChild; p.scrollTop = 0; p.style.animation = 'none'; void p.offsetWidth; p.style.animation = ''; if (!s) { SFX.big(); wait(.5).then(() => { const q = pick(SAYS.lose); SFX.voice(q[0]); }); } else if (W.gift) wait(1.6).then(() => { SFX.life(); const q = SAYS.gift[0]; SFX.voice(q[0]); });
}
/* kho: برای سؤالِ خروج می‌ایستد، بی صفحه‌ی مکث */
function pause(v, kho) { if (v && G.st !== 'play' && G.st !== 'learn') return; if (v) { $('pT').textContent = G.drill ? R.name : 'مرحله‌ی ' + fa(G.stage) + '، ' + R.name; $('pRe').hidden = !!G.drill; } if (v === G.paused) return; G.paused = v; $('pause').hidden = !v || !!kho; if (v) { if (Drag.it) { const [it] = letGo(); it.state = 'busy'; R.home(it); } SFX.hold(true); } else SFX.hold(false, true); }

/* ---------- بازی با گوش دادن است: پیش از اولین بار، یک «صبح بخیر» از مامان ---------- */
const Ear = {
  f: null, n: 0, id: 0,
  /* اگر هنوز نگفته که می‌شنود، اول می‌پرسد و بعد ادامه می‌دهد */
  first(f) { if (Store.ear || Store.muted) return false; this.ask(f); return true; },
  ask(f = null) { this.f = f; this.n = 0; if (Store.muted) UI.mute(false); SFX.solo(true); $('ear').hidden = false; this.play(); },
  play(again) { if (this.n > 1 || this.n && !again) SFX.other(); this.paint(); const n = SFX.voice('salam', 1, true) || SFX.voice('morning'), id = ++this.id, b = $('erS'); b.classList.remove('on'); void b.offsetWidth; b.classList.add('on'); setTimeout(() => { if (id === this.id) b.classList.remove('on'); }, max(1.7, n) * 1000); },
  no() { if (this.n > 1) { UI.mute(true); return this.done(false); } this.n++; this.play(); },
  done(ok) { this.id++; $('ear').hidden = true; if (ok) { Store.ear = 1; Store.way = SFX.way; Store.save(); } SFX.solo(false); const f = this.f; this.f = null; if (f) f(); },
  paint() {
    const n = this.n; $('erT').textContent = ['صدای مامان میاد؟', 'حالا چی؟', 'صدا نمیاد؟ اینا رو ببین'][n]; $('erP').textContent = ['این بازی با گوش دادنه. صدای گوشیت رو زیاد کن و گوش بده:', 'این بار از یه راه دیگه پخشش کردم:', ''][n]; $('erP').hidden = $('erE').hidden = n > 1; $('erL').hidden = $('erC').hidden = n < 2; $('erN').textContent = n < 2 ? 'نه، چیزی نشنیدم' : 'بی‌صدا بازی می‌کنم'; $('erC').textContent = n < 2 ? '' : 'code: ' + SFX.code; if (n > 1) setTimeout(() => { $('erC').textContent = 'code: ' + SFX.code; }, 1200);
  },
};

/* ---------- عکس استوری: خود مامان با دمپایی، رکورد و آیدی پیج ---------- */
const Story = {
  blob: null, k: '', url: '', dl: null, busy: false,
  async shot(n, l) {
    const W = 1080, H = 1920, c = document.createElement('canvas'), g = c.getContext('2d'); c.width = W; c.height = H; try { await Promise.all([document.fonts.load('250px Lalezar', 'پیشِ مامانِ انگلیسیم رسیدم به مرحله‌ی از هر رو بردم ستاره سطح آسون متوسط سخت تو پسِ برمیای۰۱۲۳۴۵۶۷۸۹؟!،'), document.fonts.load('900 60px Vazirmatn', PAGE), document.fonts.load('700 40px Vazirmatn', 'لینک بازی')]); } catch (e) {}
    // خود صحنه یک بار با اندازه‌ی استوری کشیده می‌شود
    const keep = { ...Cam.cur }, go = Cam.goal, pr = renderer.getPixelRatio(), vw = viewW, vh = viewH, f = { ...Film.g }, cv = cat.g.visible, dp = dad.g.position.clone(), dr = dad.g.rotation.y, hid = R.items.filter(it => it.visible); for (const it of hid) it.visible = false; cat.g.visible = false; dad.g.position.set(1.48, R.dad[1] - .6 + .12 - .1, 3.95); dad.g.rotation.y = -.16; Mom.go('menu'); for (let i = 0; i < 40; i++) Mom.step(.03); RED.value = .25;
    renderer.setPixelRatio(1); renderer.setSize(W, H, false); Film.size(); cam.aspect = W / H; cam.updateProjectionMatrix(); Cam.goal = null; Object.assign(Cam.cur, { x: R.mom[0] - .14, y: 1.78, z: 1.3, d: 5.5, pitch: .06 }); { const q = Cam.cur; cam.position.set(q.x, q.y + sin(q.pitch) * q.d, q.z + cos(q.pitch) * q.d); cam.lookAt(q.x, q.y, q.z); cam.updateMatrixWorld(); } Object.assign(Film.g, { dof: .8, near: 6.4, far: 9 }); Film.draw(); g.drawImage(renderer.domElement, 0, 0, W, H);
    dad.g.position.copy(dp); dad.g.rotation.y = dr; cat.g.visible = cv; for (const it of hid) it.visible = true; viewW = vw; viewH = vh; dpr = pr; Cam.goal = go; Object.assign(Cam.cur, keep); Object.assign(Film.g, f); renderer.setPixelRatio(pr); renderer.setSize(vw, vh, false); Film.size(); cam.aspect = vw / vh; cam.updateProjectionMatrix(); placeCam(); Film.draw();
    const A = 'Lalezar, Vazirmatn, Tahoma, sans-serif', B = 'Vazirmatn, Tahoma, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
    const put = (s, x, y, f, col, st, w, dir = 'rtl') => { g.font = f; g.direction = dir; if (st) { g.strokeStyle = st; g.lineWidth = w; g.strokeText(s, x, y); } g.fillStyle = col; g.fillText(s, x, y); }, box = (x, y, w, h, r, col) => { g.fillStyle = col; g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.fill(); };
    const s1 = g.createLinearGradient(0, 0, 0, 760); s1.addColorStop(0, '#e2334d'); s1.addColorStop(.72, '#e2334dcc'); s1.addColorStop(1, '#e2334d00'); g.fillStyle = s1; g.fillRect(0, 0, W, 760); const s2 = g.createLinearGradient(0, 1420, 0, H); s2.addColorStop(0, '#35102c00'); s2.addColorStop(.26, '#35102ce0'); s2.addColorStop(1, '#35102c'); g.fillStyle = s2; g.fillRect(0, 1420, W, H - 1420);
    const all = n >= STAGES, T = fa(n); g.save(); g.translate(W / 2, 330); g.rotate(-.05); g.font = '250px ' + A; const w = max(330, g.measureText(T).width + 150); box(-w / 2, -112, w, 256, 64, '#8c1730'); box(-w / 2, -130, w, 256, 64, '#ffffff'); put(T, 0, 86, '250px ' + A, '#e2334d'); g.restore();
    put(all ? 'پیشِ مامانِ انگلیسیم، هر' : 'پیشِ مامانِ انگلیسیم رسیدم به مرحله‌ی', W / 2, 168, (all ? 84 : 68) + 'px ' + A, '#fff'); put(all ? 'مرحله رو بردم!' : 'از ۵۰ تا!', W / 2, 580, '96px ' + A, '#fff', '#8c1730', 18); { const t = 'سطح ' + LV[l].fa + '، ' + fa(Way.sum(l)) + ' ستاره'; g.font = '60px ' + A; const w = g.measureText(t).width + 90; box(W / 2 - w / 2, 622, w, 92, 46, LV[l].color); put(t, W / 2, 690, '60px ' + A, '#fff'); } put('تو از پسِ مامان برمیای؟', W / 2, 1610, '100px ' + A, '#ffe14d');
    g.font = '900 60px ' + B; const q = g.measureText(PAGE).width + 96; box(W / 2 - q / 2, 1652, q, 108, 40, '#fff'); put(PAGE, W / 2, 1726, '900 60px ' + B, '#e2334d', null, 0, 'ltr'); put('لینک بازی توی بیوی پیج', W / 2, 1822, '700 40px ' + B, '#ffffffe6');
    return new Promise((ok, no) => c.toBlob(b => b ? ok(b) : no(new Error('blob')), 'image/jpeg', .92));
  },
  file() { return new File([this.blob], 'maman-record.jpg', { type: 'image/jpeg' }); },
  can() { try { return !!(this.dl || navigator.canShare && navigator.canShare({ files: [this.file()] })); } catch (e) { return !!this.dl; } },
  tip(k) { const p = $('stTip'); p.textContent = k === 'done' ? 'حالا توی اینستاگرام استوریش کن و پیج رو تگ کن: ' : k === 'hold' ? 'انگشتت رو روی عکس نگه دار و ذخیره‌اش کن. بعد استوریش کن و پیج رو تگ کن: ' : 'استوریش کن و پیج رو هم تگ کن: '; const b = document.createElement('bdi'); b.textContent = PAGE; p.append(b); },
  async open() { if (this.busy) return; this.busy = true; const l = Store.lvl || 1, n = Way.done(l) >= STAGES ? STAGES : Way.open(l), k = l + ':' + n + ':' + Way.sum(l) + R.id + Store.arm; try { if (!this.blob || this.k !== k) { this.blob = await this.shot(n, l); this.k = k; if (this.url) URL.revokeObjectURL(this.url); this.url = URL.createObjectURL(this.blob); } $('stImg').src = this.url; const c = this.can(); $('stGo').hidden = !c; this.tip(c ? '' : 'hold'); $('story').hidden = false; } catch (e) { if (TEST) console.error(e); UI.toast('عکس ساخته نشد، دوباره بزن'); } this.busy = false; },
  async send() { if (this.busy) return; this.busy = true; let r = 'hold'; const f = this.file(); try { let st = 0; if (navigator.canShare && navigator.canShare({ files: [f] })) try { await navigator.share({ files: [f] }); st = 1; } catch (e) { if (e.name === 'AbortError') st = 2; } if (!st && this.dl) try { await this.dl.save({ filename: 'maman-record.jpg', data: this.blob }); st = 1; } catch (e) { if (e.code === 'declined' || e.code === 'rate_limited') st = 2; else this.dl = null; } r = st === 1 ? 'done' : st === 2 ? '' : 'hold'; } catch (e) {} if (r === 'hold') $('stGo').hidden = true; this.tip(r); this.busy = false; },
  async init() { try { if (window.claude && claude.use) this.dl = await claude.use('downloads'); } catch (e) {} },
};

/* ---------- حلقه ---------- */
let ringT = 0, zzT = 0, slow = 0, low = 0, lastT = 0;
function step(dt) {
  G.now += dt; stepTweens(dt); stepRound(dt); if (G.coachF && G.coach && G.answer) { G.coachT += dt; G.coachF(G.coachT); }
  holdStep(dt); Mom.step(dt); Dad.step(dt); Cat.step(dt); for (const f of R.anim) f(G.now, dt); FX.step(dt); UI.frame(dt); Look.uTime.value = G.now;
  if (G.st === 'menu' && Cam.goal) { const g = menuCam(); Cam.goal.x = g.x + .16 * sin(G.now * .5); Cam.goal.pitch = g.pitch + .02 * sin(G.now * .37); } placeCam(dt); Coin3.step(dt); if (fly.stick) stick(fly.stick);
  if (R.ringing && (ringT -= dt) <= 0) { ringT = R.zones.alarm ? 1.05 : 1.6; if (R.zones.alarm) SFX.bell(); else SFX.phone(); } if (R.knocking && (ringT -= dt) <= 0) { ringT = 1.3; SFX.knock(); Cam.shake = max(Cam.shake, .08); const z = R.zones.door; wiggle(z); }
  if (marks.length) placeMarks(); if (G.st === 'learn' && (zzT -= dt) <= 0) { zzT = 2.9; if (!SFX.talking) SFX.snore(); UI.popAt([R.mom[0] - .3, 2.7, R.mom[1]], 'خُرررپُف', 'zz'); }
}
function loop(now) {
  requestAnimationFrame(loop); const ms = now - lastT; lastT = now; if (document.hidden || window.__MANUAL__) return; let dt = min(.1, max(0, ms / 1000)); if (!G.paused) { while (dt > 0) { const h = min(dt, .034); step(h); dt -= h; } } if (G.cover) { slow = 0; return; } Film.draw();
  if (ms > 34 && ms < 200) slow++; else slow = max(0, slow - 1); if (slow > 60 && low < 3) { slow = 0; lighter(low + 1); Store.low = low; Store.save(); } // گوشی ضعیف: کیفیت کمتر، بازی روان
}
/* پله‌ی کیفیت: ۰ کامل، ۳ سبک‌ترین. گوشی دفعه‌ی بعد از همان پله‌ی مناسبش شروع می‌کند */
function lighter(k) { low = k; dpr = min(devicePixelRatio || 1, [2, 1.5, 1.2, 1][k]); if (k >= 2) { sun.shadow.mapSize.set(768, 768); if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; } } if (k >= 3) sun.castShadow = false; Film.drop(k); resize(); }
function boot() {
  document.querySelectorAll('[data-khoroj]').forEach(e => { e.hidden = !HOSTED; }); if (HOSTED && window.Khoroj) { Khoroj.tap = () => { SFX.init(); SFX.tapUi(); }; Khoroj.hold = v => pause(v, true); Khoroj.ask = () => G.st === 'play' || G.st === 'intro' && !$('hud').hidden ? 'بعداً باید این مرحله رو از اول بری.' : ''; }
  if (HOSTED && window.Pej) { document.querySelectorAll('.pej').forEach(e => { e.hidden = false; }); Pej.tap = () => { SFX.init(); SFX.tapUi(); }; Kif.snd.win = () => SFX.coin(); Pej.pay = (n, x, y) => { Kif.win(n, x, y, 'pej', [...document.querySelectorAll('.bank')].find(b => b.getClientRects().length)?.parentNode); setTimeout(() => Purse.sync(), 760); }; } // پیش از گرافیک، تا اگر سه‌بعدی باز نشد هم راه برگشت باشد
  Store.load(); const go = $('go'), fail = t => { go.disabled = false; go.firstElementChild.textContent = t; go.onclick = () => location.reload(); };
  try { renderer = new T3.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__TEST__ }); } catch (e) { return fail('گرافیک گوشی باز نشد؛ دوباره بزن'); }
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = T3.PCFSoftShadowMap; dpr = min(devicePixelRatio || 1, 2); canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); fail('دوباره باز کن'); $('start').hidden = false; }); FX.init(); Film.init(); Coin3.init(); resize(); { const weak = (navigator.deviceMemory || 8) <= 3 || (navigator.hardwareConcurrency || 8) <= 4; if (Store.low && Store.plays % 4 === 3) Store.low--; lighter(TEST ? 0 : max(Store.low, weak ? 1 : 0)); } addEventListener('resize', () => { resize(); if (G.st === 'menu') { Cam.goal = menuCam(); Object.assign(Cam.cur, Cam.base, Cam.goal); blurBack(); } if (!$('map').hidden) { Atlas.build(); Atlas.paint(); } UI.layout(); placeMarks(); });
  UI.mute(Store.muted); UI.lives(); setArm(Store.arm); if (Store.way) SFX.by(Store.way); menu(); Story.init();
  canvas.addEventListener('pointerdown', down); canvas.addEventListener('pointermove', move); canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  for (const t of ['touchstart', 'touchmove']) document.addEventListener(t, e => { if (!e.target.closest('button,a,.paper,#wares,#road,#stImg,#erC')) e.preventDefault(); }, { passive: false }); document.addEventListener('contextmenu', e => { if (e.target.id !== 'stImg') e.preventDefault(); }); document.addEventListener('gesturestart', e => e.preventDefault());
  const on = (id, f) => { $(id).onclick = () => { SFX.init(); SFX.tapUi(); f(); }; };
  document.querySelectorAll('.mute').forEach(b => { b.onclick = () => { SFX.init(); UI.mute(!Store.muted); if (!Store.muted && G.st === 'menu') SFX.voice('salam'); }; });
  const start = () => { if (!LV[Store.lvl] || G.st !== 'menu') return; Way.done(Store.lvl) >= STAGES ? Atlas.open('start') : stage(Store.lvl, Way.open(Store.lvl)); }; on('go', start); on('again', () => G.st === 'over' && G.next()); on('bRe', () => G.st === 'over' && stage(Store.lvl, G.stage)); on('bMap', () => Atlas.open('start')); on('bMap2', () => Atlas.open('end')); on('mX', () => Atlas.close()); on('bShop', () => Shop.open('start')); on('bShop2', () => Shop.open('end')); on('shX', () => Shop.close()); on('brY', () => G.deal && G.deal(1)); on('brX', () => G.deal && G.deal(0)); on('bLearn', () => Atlas.open('start', 'learn')); on('lGo', () => G.wake && G.wake()); on('bPause', () => pause(true)); on('pGo', () => pause(false)); on('pHome', () => { G.paused = false; SFX.hold(false, true); menu(); }); on('pRe', () => { G.paused = false; SFX.hold(false, true); stage(Store.lvl, G.stage); }); on('pMap', () => { const d = G.drill; G.paused = false; SFX.hold(false, true); menu(false); Atlas.open('start', d ? 'learn' : 'play'); }); on('bStory', () => Story.open()); on('stGo', () => Story.send()); on('stBack', () => { $('story').hidden = true; }); on('pEar', () => Ear.ask()); $('erS').onclick = () => Ear.play(true); $('erY').onclick = () => Ear.done(true); $('erN').onclick = () => Ear.no();
  $('say').onclick = askAgain; $('ask').onclick = () => { SFX.init(); hint(); };
  document.addEventListener('visibilitychange', () => { if (document.hidden) { pause(true); if (!G.paused) SFX.hold('page'); } else if (!G.paused) SFX.hold(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' || e.key === 'p') pause(!G.paused); if (e.key === ' ' && G.answer) { e.preventDefault(); askAgain(); } if (e.key === 'h') hint(); });
  requestAnimationFrame(t => { lastT = t; loop(t); }); if (TEST) window.MAMAN = { draw: () => Film.draw(), info: () => ({ ...renderer.info.render, geo: renderer.info.memory.geometries, tex: renderer.info.memory.textures }), Tw, FX, Film, Light, MOOD, Look, Coin3, Purse, Shop, Order, LV, ARMS, ITEMS, SAYS, scene, cam, setArm, Hand, doPut, correct, Way, Atlas, ROAD, Ear, stage, practice, G, Mom, Dad, Cat, Store, Story, SFX, UI, Cam, ROOMS, CMDS, byKey, get R() { return R; }, step, act, finish, hint, menu, enterRoom, rectOf, toScreen, itemAt, zoneAt, valid, Drag, over };
}
document.fonts.load('40px Lalezar', 'مامان انگلیسی شد!').catch(() => {}).then(() => { try { redrawNews(); } catch (e) {} }); boot();
