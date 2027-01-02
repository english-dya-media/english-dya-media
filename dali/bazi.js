/* =====================================================================
   بازی. هر جا سه دور دارد (dor.js) و هر دور سه بازیِ کوچک، بعدش غذای موشی و رقص. دورِ یک:
   ۱ دالی!     شش چیز زیر شش پوشش؛ هر کدام را بزنی می‌پرد بیرون و اسمش گفته می‌شود
   ۲ کو؟       همه پیدا هستند؛ موشی می‌پرسد «Where's the cow?» و بچه باید بزند
   ۳ قایم‌موشک  دوباره قایم می‌شوند؛ باید یادش باشد کی کجاست. آخرش موشی گرسنه می‌شود
   غلط زدن جریمه ندارد: چیزی که زده اسم خودش را می‌گوید و دوباره پرسیده می‌شود.
   همه‌ی زمان‌ها با tween و wait می‌گذرند؛ خالی کردن Tw هر کار نیمه‌تمامی را برای همیشه لغو می‌کند
   ===================================================================== */
const HOSTED = /github\.io$/.test(location.hostname), TEST = location.hash === '#test';
const Store = {
  k: 'dali-1', st: {}, w: {}, hat: '', own: [], muted: false, way: '', low: 0, limit: 20, day: '', sec: 0, plays: 0, count: 0,
  load() { try { const o = JSON.parse(localStorage.getItem(this.k)); if (o) for (const q of KEYS) if (q in o) this[q] = o[q]; } catch (e) {} const d = new Date(), t = d.getFullYear() + '-' + d.getMonth() + '-' + d.getDate(); if (this.day !== t) { this.day = t; this.sec = 0; } },
  save() { try { localStorage.setItem(this.k, JSON.stringify(Object.fromEntries(KEYS.map(q => [q, this[q]])))); } catch (e) {} },
}, KEYS = ['st', 'w', 'hat', 'own', 'muted', 'way', 'low', 'limit', 'day', 'sec', 'plays', 'count'];
const Count = {
  hit(k) { if (!HOSTED) return; if (TEST) k += '-test'; try { fetch('https://abacus.jasoncameron.dev/hit/english-dya-media.github.io/dali-' + k, { mode: 'no-cors', cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true }).catch(() => {}); } catch (e) {} },
  round() { if (Kif.play) Kif.play(); this.hit('dast'); if (!Store.count) { Store.count = 1; Store.save(); this.hit('bazikon'); } },
};
const buzz = p => { try { if (navigator.vibrate) navigator.vibrate(p); } catch (e) {} };
const G = { st: 'menu', paused: false, now: 0, j: null, s: 1, spots: [], tap: null, quiet: 0, hint: null, chain: 0, step: 0, joy: 0, cover: false, slept: false };
const POS = id => JAHA.findIndex(j => j.id === id), PACK = id => 'aks/' + id + '.webp';
let R = null; const host = new Mooshi(); scene.add(host.g);

/* صدای خود چیزها وقتی پیدا می‌شوند */
const VOX = { cat: 'meow', dog: 'woof', rabbit: 'boing', bird: 'tweet', fish: 'splash', turtle: 'boing', cow: 'moo', sheep: 'baa', horse: 'clop', duck: 'quack', chicken: 'cluck', donkey: 'donkey', apple: 'crunch', carrot: 'crunch', cucumber: 'crunch', lion: 'roar', elephant: 'elephant', monkey: 'ape', giraffe: 'crunch', bear: 'growl', zebra: 'clop', whale: 'splash', octopus: 'bubbles', crab: 'snap', dolphin: 'squeal', shark: 'snap', bee: 'buzz', ladybug: 'buzz', snail: 'boing', frog: 'ribbit', car: 'vroom', bus: 'honk', truck: 'horn', train: 'choo', plane: 'jet', boat: 'horn', ball: 'boing', doll: 'giggle', robot: 'robo', blocks: 'knock', kite: 'whoosh', drum: 'drum', guitar: 'strum', piano: 'piano', bell: 'bell2', trumpet: 'fanfare', whistle: 'whistle', clock: 'tick2', door: 'knock', lamp: 'click', bed: 'snorez', baby: 'giggle', sister: 'giggle', milk: 'sip', tea: 'sip', sun: 'gold', cloud: 'wind', rainbow: 'magic', rocket: 'blast', candle: 'blow', balloon: 'squeak', present: 'ribbon', soap: 'bubbles', shampoo: 'bubbles', sponge: 'splash', toothbrush: 'wash', comb: 'rustle', towel: 'rustle', scissors: 'snip', book: 'rustle', pencil: 'rustle', brush: 'plop', glue: 'plop', penguin: 'squeal', coin: 'coin', bag: 'click', onion: 'cry', c_red: 'plop', c_blue: 'plop', c_yellow: 'plop', c_green: 'plop', c_orange: 'plop', c_pink: 'plop', n1: 'tweet', n2: 'tweet', n3: 'tweet', n4: 'tweet', n5: 'tweet', n6: 'tweet', a_jump: 'boing', a_run: 'clop', a_dance: 'ribbon', a_sleep: 'snorez', a_clap: 'knock', a_spin: 'whoosh', f_happy: 'giggle', f_sad: 'cry', f_angry: 'grr', f_sleepy: 'snorez', f_scared: 'eek', f_hungry: 'munch', spoon: 'sip', fork: 'bell2', plate: 'bell2', cup: 'sip', pot: 'bubbles', fridge: 'click', tiger: 'roar', panda: 'munch', crocodile: 'snap', hippo: 'splash', snake: 'rustle', kangaroo: 'boing', parrot: 'tweet', owl: 'tweet', flamingo: 'splash', peacock: 'magic', swan: 'splash', chick: 'tweet', bucket: 'plop', shovel: 'rustle', shell: 'splash', sandcastle: 'plop', astronaut: 'robo', alien: 'robo', planet: 'magic', earth: 'magic', ufo: 'whoosh', telescope: 'twinkle', doctor: 'giggle', chef: 'munch', firefighter: 'whistle', police: 'whistle', teacher: 'bell2', king: 'fanfare', queen: 'fanfare', princess: 'magic', dragon: 'roar', crown: 'gold', treasure: 'gold', d_big: 'roar', d_small: 'tweet', d_tall: 'growl', d_strong: 'grr', d_old: 'growl', d_fast: 'whoosh', soccer: 'boing', basketball: 'boing', racket: 'whoosh', skateboard: 'whoosh', medal: 'gold', trophy: 'fanfare', slide: 'whoosh', swing: 'whoosh', seesaw: 'boing', tree: 'rustle', bench: 'knock', scooter: 'whoosh', hammer: 'knock', helmet: 'knock', brick: 'knock', digger: 'vroom', ladder: 'knock', saw: 'rustle', wx_sunny: 'gold', wx_rainy: 'splash', wx_windy: 'wind', wx_snowy: 'twinkle', wx_cloudy: 'wind', wx_stormy: 'drum', pillow: 'plop', blanket: 'rustle', pajamas: 'rustle', slippers: 'squeak', alarm: 'bell2', toothpaste: 'plop', cookie: 'crunch', choc: 'munch', lollipop: 'pop2', popcorn: 'pop2', juice: 'sip', pancakes: 'munch', rice: 'munch', soup: 'sip', kebab: 'munch', salad: 'crunch', pizza: 'munch', water: 'sip', pineapple: 'crunch', peach: 'crunch', lemon: 'squeak', pear: 'crunch', cherry: 'pop2', pomegranate: 'crunch', fox: 'woof', squirrel: 'squeal', deer: 'clop', hedgehog: 'rustle', mushroom: 'pop2', leaf: 'wind', tent: 'rustle', fire: 'wind', flashlight: 'click', map: 'rustle', backpack: 'click', bottle: 'sip', suitcase: 'click', ticket: 'rustle', passport: 'rustle', camera: 'click', helicopter: 'jet', taxi: 'honk', firetruck: 'horn', ambulance: 'horn', policecar: 'horn', tractor: 'vroom', motorcycle: 'vroom', bike: 'bell2', nurse: 'giggle', bandage: 'rustle', medicine: 'plop', thermometer: 'twinkle', stethoscope: 'drum', tooth: 'twinkle', a_eat: 'munch', a_drink: 'sip', a_read: 'rustle', a_sing: 'fanfare', a_paint: 'plop', a_swim: 'splash', c_purple: 'plop', c_black: 'plop', c_white: 'plop', c_brown: 'plop', c_gray: 'plop', c_gold: 'gold', n7: 'blow', n8: 'blow', n9: 'blow', n10: 'blow', n11: 'blow', n12: 'blow', p_in: 'tweet', p_on: 'tweet', p_under: 'tweet', p_behind: 'tweet', p_next: 'tweet', p_between: 'tweet', head: 'boing', cheeks: 'giggle', whiskers: 'sneeze', arms: 'whoosh', tail: 'whoosh', toes: 'drum', eyes: 'twinkle', nose: 'sneeze', ears: 'boing', mouth: 'pop2', hands: 'knock', tummy: 'giggle', feet: 'drum' };
const vox = id => { const f = SFX[VOX[id.startsWith('l_') ? HARFI[id[2]] : id] || 'twinkle']; if (f) f(); };

/* ---------- نوشته و صدا ---------- */
const UI = {
  word(en, fa, c = '') { const e = $('en'), w = $('word'); e.textContent = en; e.className = en.length > 22 ? 'xl' : en.length > 13 ? 'long' : ''; $('fa').textContent = fa; w.className = c; },
  hide() { $('word').classList.add('off'); }, talk(v) { $('word').classList.toggle('talk', v); },
  dots(n, k) { $('dots').innerHTML = Array.from({ length: n }, (_, i) => `<i class="${i < k ? 'on' : i === k ? 'now' : ''}${i === k - 1 ? ' up' : ''}"></i>`).join(''); $('dots').hidden = !n; },
  pop(t, en) { const e = document.createElement('div'); e.textContent = t; if (en) e.className = 'en'; else if (t.length > 8) e.style.fontSize = `min(${(150 / t.length).toFixed(1)}vw,96px)`; $('pop').append(e); setTimeout(() => e.remove(), 1600); },
  hand(p) { const h = $('hand'); if (!p) return h.classList.remove('on'); h.style.transform = `translate(${p.x}px,${p.y}px)`; h.classList.add('on'); },
  mute(v) { Store.muted = v; Store.save(); SFX.mute(v); document.querySelectorAll('.mute').forEach(b => { b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>' + (v ? '<path d="M16 9.500l5 5M21 9.500l-5 5"/>' : '<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.300a8 8 0 0 1 0 11.400"/>') + '</svg>'; b.setAttribute('aria-label', v ? 'روشن کردن صدا' : 'قطع صدا'); b.style.color = v ? '#e2334d' : ''; }); },
};
/* یک جمله می‌گوید و تا تمام شدنش صبر می‌کند */
const say = async (k, gap = .12, min0 = .55) => { const n = SFX.voice(k, 1, true); await wait(max(min0, n) + gap); return n; };
const harf = (k, gap) => say(k + floor(Math.random() * HARF[k].length), gap);
const words = w => { const j = G.j, k = w[4] || j.k || 'the'; return { id: w[0], en: w[1], fa: w[2], k, T: JOMLE(w[1], k, w[5]), Q: FAQ(w[0], w[2], k) }; };
const label = (w, c = '') => UI.word(w[5] ? Cap(w[5]) + '!' : Cap(w[1]), w[2], c);
/* آخرین چیزی که گفته، برای دکمه‌ی بلندگو */
let again = null; const ask = (k, en, fa) => { UI.word(en, fa, 'ask'); again = () => SFX.voice(k, 1, true); return say(k); };

/* ---------- چیزها و پوشش‌ها ---------- */
class Spot {
  constructor(i, w) {
    const [x, y, z] = L.S[i]; Object.assign(this, { i, w, x, y, z, open: false, found: false, hop: 0, wob: 0, peek: 0, joy: 0, mid: .66, k: 1 }); this.g = new T3.Group(); this.g.position.set(x, y, z); scene.add(this.g);
    const t = this.thing = thing(w[0], L.size); t.visible = false; this.g.add(t); this.P = POOSH[PLACE[G.j.id][0]]; const mk = p => toy((b, d) => this.P.f(b, d, i, p), M.fat); this.cov = new T3.Group(); this.full = mk(); this.cov.add(this.full); if (this.P.go === 'crack') { this.low = mk('low'); this.top = mk('top'); this.low.visible = this.top.visible = false; this.g.add(this.low, this.top); } this.g.add(this.cov); this.rest = Math.random() * 6;
  }
  get at() { return toScreen(this.x, this.y + this.mid, this.z); }
  async show(quick) { // می‌پرد بیرون
    if (this.open) return; this.open = true; const c = this.cov, t = this.thing, P = this.P, z = this.z; t.visible = true; t.scale.setScalar(.01); this.peek = 0;
    const cs = [CL6[this.i % 6], '#ffffff', '#ffd21f']; if (P.go === 'up') { tween(.6, (k, u) => { c.position.y = 3.4 * ease.out(u); c.rotation.z = (this.x > 0 ? -1 : 1) * 1.2 * u; c.scale.setScalar(max(.01, 1 - u ** 4)); }, ease.lin).then(() => { c.visible = false; }); SFX.whoosh(); }
    else if (P.go === 'pop') { SFX.pop2(this.i); tween(.12, k => c.scale.setScalar(1 + .14 * k)).then(() => { c.visible = false; FX.burst(this.x, this.y + .5, z + .3, { bush: ['#5cb84a', '#8fd05a', '#ff7fae'], cloud: ['#ffffff', '#e6f0ff'], foam: ['#ffffff', '#d6f0ff', '#ffe6f4'], igloo: ['#ffffff', '#cfe6ff'], tulip: ['#ff7fae', '#ffd21f', '#ffffff'], ...TARKESH }[PLACE[G.j.id][0]] || cs, 18); }); }
    else { SFX.crunch(); c.visible = false; this.low.visible = this.top.visible = true; tween(.7, (k, u) => { this.top.position.set((this.x > 0 ? -1 : 1) * .5 * u, 2.6 * ease.out(u) - 1.6 * u * u, 0); this.top.rotation.z = 2.4 * u; this.top.scale.setScalar(max(.01, 1 - u ** 4)); this.low.scale.set(1 + .1 * u, max(.01, 1 - u), 1 + .1 * u); }, ease.lin).then(() => { this.low.visible = this.top.visible = false; }); }
    await wait(quick ? .02 : .1); FX.stars(this.x, this.y + .6, z + .4, 10); const D = .62; tween(D, (k, u) => { const e = min(1, u / .45), y = sin(min(1, u * 1.05) * PI) * .95; t.position.y = y; const q = u > .82 ? 1 - .16 * sin((u - .82) / .18 * PI) : 1 + .1 * sin(u * PI); t.scale.set(e / sqrt(q), e * q, e / sqrt(q)); }, ease.lin).then(() => { t.position.y = 0; t.scale.setScalar(1); SFX.land(); }); this.joy = 1.6;
  }
  async hide(d = 0) { // پوشش از آسمان می‌افتد رویش
    if (d) await wait(d); this.open = false; const c = this.cov, t = this.thing; c.visible = true; c.rotation.set(0, 0, 0); c.position.set(0, 6, 0); c.scale.setScalar(1); SFX.whoosh(); await tween(.55, k => { c.position.y = 6 * (1 - k); }, ease.bounce); t.visible = false; SFX.land(); FX.puff(this.x, this.y + .1, this.z + .7, 6); }
  /* یک نگاه: پوشش کمی بالا می‌رود */
  async look(d = .9) { if (this.open || this.busy) return; this.busy = true; const c = this.cov, t = this.thing; t.visible = true; t.scale.setScalar(.94); const up = k => { c.position.y = .62 * k; c.rotation.x = -.42 * k; c.position.z = -.25 * k; }; await tween(.2, up, ease.back); await wait(d); await tween(.18, k => up(1 - k)); if (!this.open) t.visible = false; this.busy = false; }
  jump(n = 1, h = .55) { this.joy = max(this.joy, .5 * n + .5); return tween(.42 * n, (k, u) => { this.thing.position.y = h * abs(sin(u * PI * n)); }, ease.lin).then(() => { this.thing.position.y = 0; }); }
  shake() { return tween(.4, (k, u) => { this.g.rotation.z = .14 * sin(u * 26) * (1 - u); }, ease.lin); }
  step(dt) {
    const t = G.now; this.joy = max(0, this.joy - dt); this.thing.joy = damp(this.thing.joy, this.joy > 0 ? 1 : 0, 9, dt); if (this.thing.live) this.thing.live.joy = this.thing.joy; if (this.thing.visible) this.thing.step(t, dt);
    if (!this.open && this.cov.visible) { if ((this.rest -= dt) < 0) { this.rest = 2.2 + Math.random() * 6; this.wob = .7; } if (this.wob > 0) { this.wob -= dt; const k = max(0, this.wob / .7), q = sin(this.wob * 34) * k; this.full.rotation.z = .07 * q; this.full.scale.set(1 + .03 * q, 1 - .04 * q, 1 + .03 * q); } }
    else if (this.wob > 0) { this.wob -= dt; this.thing.rotation.z = .16 * sin(this.wob * 16) * min(1, this.wob * 2); if (this.wob <= 0) this.thing.rotation.z = 0; }
  }
  drop() { scene.remove(this.g); for (const q of [this.full, this.low, this.top]) if (q) { q.fill.geometry.dispose(); q.line.geometry.dispose(); } }
}
/* بدنِ موشی: به جای شش چیز، هفت جای بدن. at نقطه‌ها روی خودش */
const BODY = {
  eyes: m => [[m.J.neck, .135, .25, .34], [m.J.neck, -.135, .25, .34]], nose: m => [[m.J.neck, 0, .155, .4]], ears: m => [[m.J.eL, 0, .17, .05], [m.J.eR, 0, .17, .05]], mouth: m => [[m.J.neck, 0, .03, .38]],
  hands: m => [[m.J.aL, 0, -.21, .05], [m.J.aR, 0, -.21, .05]], tummy: m => [[m.J.hip, 0, .17, .3]], feet: m => [[m.J.lL, 0, -.1, .16], [m.J.lR, 0, -.1, .16]],
  head: m => [[m.J.neck, 0, .46, .16]], cheeks: m => [[m.J.neck, .245, .07, .3], [m.J.neck, -.245, .07, .3]], whiskers: m => [[m.J.neck, .4, .1, .27], [m.J.neck, -.4, .1, .27]], arms: m => [[m.J.aL, .02, -.06, .06], [m.J.aR, .02, -.06, .06]], tail: m => [[m.J.tail, .35, .3, -.12]], toes: m => [[m.J.lL, 0, -.1, .2], [m.J.lR, 0, -.1, .2]],
};
class Part {
  constructor(i, w) { Object.assign(this, { i, w, open: true, found: false, joy: 0, wob: 0 }); this.pts = BODY[w[0]](host).map(([o, x, y, z]) => ({ o, v: new T3.Vector3(x, y, z) })); this.marks = this.pts.map(() => { const m = new T3.Mesh(cached('mk', () => new T3.SphereGeometry(.045, 14, 10)), new T3.MeshBasicMaterial({ color: '#ffe14d', depthTest: false, transparent: true })); m.visible = false; m.renderOrder = 8; scene.add(m); return m; }); this.mud = null; }
  world(k = 0) { const p = this.pts[k]; return p.o.localToWorld(_v.copy(p.v)); }
  get at() { const v = this.world(); return toScreen(v.x, v.y, v.z); }
  near(x, y) { let d = 1e9; for (let k = 0; k < this.pts.length; k++) { const v = this.world(k), s = toScreen(v.x, v.y, v.z); d = min(d, hypot(s.x - x, s.y - y)); } return d; }
  act() { const id = this.w[0]; if (id === 'nose') host.sn = .9; if (id === 'ears') host.wig = 1.4; if (id === 'eyes') { host.bl = -.05; setTimeout(() => { host.bl = 0; }, 260); } host.go({ mouth: 'boo', hands: 'clap', tummy: 'happy', feet: 'dance', nose: 'boo', eyes: 'happy', ears: 'happy', head: 'happy', cheeks: 'boo', whiskers: 'boo', arms: 'yay', tail: 'spin', toes: 'dance' }[id], id === 'tail' ? .9 : 1.3); if (id === 'whiskers') host.sn = .9; }
  dirt(on, cs) { if (on && !this.mud) { this.mud = this.pts.map((p, n) => { const c1 = cs ? cs[(this.i + n) % cs.length] : '#8a5a38', m = cached('mudG' + c1, () => { const q = toy((b, d) => { b.st = d.st = 'matte'; for (const [x, y, r] of [[0, 0, .1], [.09, .04, .06], [-.08, .05, .055], [.03, -.09, .05], [-.06, -.07, .045]]) b.ball(c1, r, x, y, 0, { sz: .35, s: 12 }); d.ball(mixc(c1, '#ffffff', .35), .03, -.03, .03, .03, { sz: .4, s: 8 }); }); q.dispose = () => {}; return q; }).clone(); m.position.copy(p.v); m.scale.setScalar(/eyes|cheeks|whiskers/.test(this.w[0]) ? .55 : .8); m.position.z += .01; p.o.add(m); return m; }); } if (!on && this.mud) { for (const m of this.mud) m.parent.remove(m); this.mud = null; } }
  async show() {} jump() { this.act(); return wait(.6); } shake() { this.act(); return wait(.3); } async hide() {} async look() {}
  step() { this.marks.forEach((m, k) => { m.visible = !!this.lit; if (this.lit) { m.position.copy(this.world(k)); m.scale.setScalar(1 + .35 * sin(G.now * 6)); } }); }
  drop() { this.dirt(false); for (const m of this.marks) { scene.remove(m); m.material.dispose(); } }
}
const isBody = () => G.j && G.j.k === 'my';
function clear() { for (const s of G.spots) s.drop(); G.spots = []; G.only = G.extra = null; vasayel(); if (G.food) { for (const f of G.food) scene.remove(f.g); G.food = null; } }

/* ---------- جای تازه ---------- */
function frame(kind) { // قابِ دوربین برای هر حالت
  const pts = [], box = (x0, x1, y0, y1, z) => pts.push([x0, y0, z], [x1, y0, z], [x0, y1, z], [x1, y1, z]), wide = viewW > viewH * 1.05, top = parseFloat(getComputedStyle($('hud')).paddingTop) || 10, bot = 14 + (parseFloat(getComputedStyle($('foot')).paddingBottom) || 16) - 16; let r = [12, top + (wide ? 76 : 148), viewW - 12, viewH - bot], p = .36;
  if (kind === 'feed') { box(-1.55, 1.55, 0, 2.05, 4.2); box(-1.5, 1.5, 0, .1, 6.1); if (wide) r = [viewW * .2, top + 70, viewW * .8, viewH - bot]; p = .22; }
  else if (kind === 'spell') { const [mx, , mz, ms] = L.m; box(wide ? -1 : -1.45, wide ? 1 : 1.3, 0, 1.75, 1.6); if (wide) box(mx - .5, mx + .5, 0, 1.15 * ms, mz); r[3] = viewH - bot - (wide ? 84 : viewH < 641 ? 134 : 168); p = .2; }
  else if (kind === 'menu') { const y = isBody() ? 0 : 0; box(-1.25, 1.25, y, 1.7, 4.4); r = wide ? [viewW * .06, viewH * .16, viewW * .5, viewH * .95] : [viewW * .06, viewH * .4, viewW * .94, viewH - 268]; p = .13; if (!wide && viewH < 641) r = [viewW * .1, viewH * .36, viewW * .9, viewH - 214]; }
  else if (isBody()) { box(-1.75, 1.75, 0, 3.55, .9); if (wide) r = [viewW * .2, top + 70, viewW * .8, viewH - 46]; else r[3] = viewH - bot - 22; p = .1; }
  else { const S = L.S, s = L.size / 1.32; const hh = G.j.k === 'num' || G.j.k === 'sham' ? 1.8 : 1.46; for (const [x, y, z] of S) box(x - .74 * s, x + .74 * s, y, y + hh * s, z); const [mx, my, mz, ms] = L.m; box(mx - .62 * ms, mx + .62 * ms, my, my + 1.15 * ms, mz + .25); if (kind === 'box') box(mx - .75, mx + .75, 0, .5, mz + (wide ? 1.6 : 1.3)); if (wide) r[3] = viewH - 40; }
  return fitCam(pts, r, p, kind === 'box' || kind === 'menu' && wide);
}
function place(kind) { const [x, y, z, s] = L.m; host.face = 0; if (kind === 'feed') { host.g.position.set(0, 0, 4.0); host.g.scale.setScalar(1.45); } else if (kind === 'menu') { host.g.position.set(0, 0, 4.2); host.g.scale.setScalar(1.45); } else if (isBody()) { host.g.position.set(0, .16, .7); host.g.scale.setScalar(2.85); } else { host.g.position.set(x, y, z); host.g.scale.setScalar(s); } }
function enter(j) {
  clear(); purge(new Set([...j.w.flatMap(w => [w[0], w[0].startsWith('l_') ? HARFI[w[0][2]] : '']), ...GHAZA.map(f => f[0])])); L = viewW > viewH * 1.05 ? LAY.wide : LAY.tall; G.j = j; if (R) R.drop(); const [, mood = 'home', amb = ''] = PLACE[j.id]; setMood(mood); R = new Ja(j.id); R.amb = amb; scene.add(R.g); SFX.keep([j.id, G.ahead]); SFX.at(j.id); SFX.load(j.id);
  const ws = isBody() ? j.w : shuffle(j.w); G.spots = ws.map((w, i) => isBody() ? new Part(i, w) : new Spot(i, w)); G.other = false;
}
const nextOf = id => nextUp(id) || pick(JAHA.filter(j => j.id !== id)), fresh = () => nextUp() || pick(JAHA);

/* ---------- لمس ---------- */
function hitAt(x, y) {
  if (G.food) { let b = null, d = 1e9; for (const f of G.food) { const p = toScreen(f.x, f.y + .35, f.z), q = hypot(p.x - x, p.y - y); if (q < d) { d = q; b = f; } } return d < viewW * .2 + 40 ? b : null; }
  let b = null, d = 1e9; for (const s of G.only || G.spots) { if (s.gone || s.hid) continue; let q; if (s instanceof Part) q = s.near(x, y); else { const p = s.at; q = hypot(p.x - x, (p.y - y) * .9) / s.k; } if (q < d) { d = q; b = s; } }
  const u = toScreen(1, 1, 1).x - toScreen(0, 1, 1).x; return d < (isBody() ? max(46, u * .42) : max(60, u * 1.12)) ? b : null;
}
function onDown(e) {
  if (G.paused || e.button > 0) return; SFX.init(); const x = e.clientX, y = e.clientY; if (G.st === 'menu') { host.go('happy', .9); SFX.giggle(); return; } if (G.st !== 'play') return; G.quiet = 0; UI.hand(null);
  if (!isBody() && !G.food) { const m = host.g.position, p = toScreen(m.x, m.y + .75 * host.g.scale.x, m.z); const s = hitAt(x, y), dh = hypot(p.x - x, p.y - y), ds = s ? hypot(s.at.x - x, s.at.y - y) : 1e9; if (dh < ds && dh < 90) { host.go('happy', .8); SFX.giggle(); return; } }
  const s = hitAt(x, y); if (s && G.tap) { const f = G.tap; f(s); } else if (s && s.shake) { s.wob = .5; SFX.tapUi(); } else FX.puff(0, -9, 0, 1);
}
const tapped = () => new Promise(ok => { G.tap = s => { G.tap = null; ok(s); }; });
/* هر چند ثانیه سکوت یک راهنمایی بیشتر: f(1), f(2), … */
const idle = f => { G.quiet = 0; G.hintN = 0; G.hint = f; };
function stepIdle(dt) { if (G.st !== 'play' || !G.hint || !G.tap || SFX.talking) return; G.quiet += dt; if (G.quiet > (G.hintN ? 4.2 : 3.4)) { G.quiet = 0; G.hint(++G.hintN); } }

/* ---------- مرحله‌ی ۱: دالی! ---------- */
async function discover() {
  const S = G.spots, body = isBody(); let left = S.length; UI.dots(left, 0); UI.word(G.j.en, G.j.fa); if (body) for (const s of S) s.lit = true; const c0 = ++G.chain;
  (async () => { host.go('ask'); await say('say'); if (c0 !== G.chain) return; if (!body) host.go('cover'); await wait(.3); if (c0 !== G.chain) return; host.go(body ? 'point' : 'ask', 2.4); await harf('tap', 0); })(); await wait(.5);
  idle(n => { const s = pick(S.filter(q => body ? q.lit : !q.open)); if (!s) return; if (n > 1) UI.hand(s.at); s.wob = .7; SFX.rustle(); if (n % 2 === 0) harf('tap'); host.go('ask', 1.6); });
  while (left) {
    const s = await tapped(); const c = ++G.chain; if (body ? !s.lit : s.open) { s.jump(1); vox(s.w[0]); label(s.w); again = () => SFX.voice(s.w[0] + '-w', 1, true); const n = SFX.voice(s.w[0] + '-w', 1, true); void n; continue; }
    left--; if (window.Mamur) Mamur.kard('dali'); if (body) { s.lit = false; s.act(); FX.stars(...s.world().toArray(), 8); SFX.pop2(6 - left); } else { s.show(); host.go('boo', 1.2); } buzz(12); UI.dots(S.length, S.length - left); label(s.w); await wait(.2); again = () => SFX.voice(s.w[0] + '-w', 1, true); await say(s.w[0] + '-x', .02, .7); teach(s, c);
    if (!left) { await until(() => !G.teach, 6); } }
  G.hint = null; await wait(.2); host.go('yay', 2.2); FX.paper(); SFX.tada(); for (const s of S) if (s instanceof Spot) s.jump(2); if (Kif.on) gain(2, 0, 2.2, 2); await harf('yay', .2);
}
/* بعد از اسم: صدای خودش، یک جمله‌ی بامزه و باز اسمش؛ با ضربه‌ی بعدی قطع می‌شود */
async function teach(s, c) { G.teach = true; const ok = () => c === G.chain; vox(s.w[0]); await wait(.62); if (ok()) { s.joy = 1.2; if (s instanceof Part) s.act(); await say(s.w[0] + '-f', .16); } if (ok()) { await say(s.w[0] + '-w', .1); } if (ok()) G.teach = false; }
const until = (f, t = 5) => new Promise(ok => { const go = () => { if (f() || t <= 0) return ok(); t -= .1; wait(.1).then(go); }; go(); });
const gain = (n, x, y, z) => { const p = toScreen(x, y, z); Kif.win(n, p.x, p.y); };
function learned(w, first) { const o = Store.w[w[0]] || (Store.w[w[0]] = [0, 0]); o[0]++; if (first) o[1]++; Store.save(); }

/* ---------- مرحله‌ی ۲: کو؟ ---------- */
async function find() {
  const S = G.spots, Q = shuffle(S), body = isBody(); UI.dots(Q.length, 0); UI.hide(); host.go('ear', 1.8); await harf('find');
  for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; host.go('ask'); await ask(id + '-q', W.T[0], W.Q);
    idle(k => { host.go('ask', 2); if (k === 1 && n > 1) return void SFX.voice(id + '-q', 1, true); t.wob = .9; if (body) t.act(); else t.jump(1, .35); if (k > 1) UI.hand(t.at); SFX.voice(id + '-q', 1, true); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; }
      miss++; s.shake(); SFX.bad2 ? SFX.bad2() : SFX.boing(); label(s.w); host.go('idle'); await say(s.w[0] + '-n', .18); if (miss > 1) { t.wob = 1.2; if (!body) t.jump(1, .4); UI.hand(t.at); } host.go('ask'); await ask(id + '-q', W.T[0], W.Q); } }
  await cheer();
}
async function right(s, W, k, n) { G.chain++; if (window.Mamur) Mamur.kard('dali'); const v = s instanceof Part ? s.world() : { x: s.x, y: s.y + .8, z: s.z + .4 }; host.go('clap', 1.5); s.jump(2, .6); if (s instanceof Part) s.act(); FX.stars(v.x, v.y, v.z, 14); FX.hearts(v.x, v.y + .3, v.z); SFX.ding(min(5, k - 1)); buzz(18); gain(1, v.x, v.y, v.z); UI.word(W.T[2], W.fa, 'good'); UI.dots(n, k); await say(s.w[0] + '-y', .06); vox(s.w[0]); await wait(.5); if (k % 3 === 0 && k < n) await harf('good', .05); }
async function cheer(quiet) { G.hint = null; host.go('yay', 2.4); FX.paper(); SFX.tada(); for (const s of G.spots) if (s instanceof Spot && !s.gone && !s.hid) s.jump(2); if (!quiet) gain(2, 0, 2.2, 2); else gain(1, 0, 2.2, 2); await harf('good', .3); }

/* ---------- مرحله‌ی ۳: قایم‌موشک ---------- */
async function seek() {
  const S = G.spots, body = isBody(); UI.hide(); UI.dots(S.length, 0); host.go('cover'); await harf('hide', 0);
  if (body) { for (const s of S) s.dirt(true); SFX.splat(); await wait(.4); } else await Promise.all(S.map((s, i) => s.hide(i * .13))); await wait(.15); host.go('boo', 1); await harf('ready');
  const Q = shuffle(S); for (let n = 0; n < Q.length; n++) {
    const t = G.want = Q[n], W = words(t.w), id = W.id; let miss = 0; if (n === 3 && !body) await swap(S); host.go('point'); await ask(id + '-r', W.T[1], W.Q);
    idle(k => { host.go('ask', 2); if (body) { t.act(); if (k > 1) UI.hand(t.at); } else { t.wob = .9; vox(id); if (k > 1) t.look(1); if (k > 2) UI.hand(t.at); } SFX.voice(id + '-r', 1, true); });
    while (true) {
      const s = await tapped(); if (s === t) { UI.hand(null); G.hint = null; if (body) { s.dirt(false); SFX.bubbles(); const v = s.world(); for (let i = 0; i < 9; i++) FX.put(v.x + (Math.random() - .5) * .5, v.y, v.z + .1, (Math.random() - .5) * .6, .7 + Math.random() * .6, .3, .07 + Math.random() * .06, 1, pick(['#ffffff', '#d8f3ff', '#bfe9ff']), { w: 3 }); } else { s.show(true); await wait(.28); } await right(s, W, n + 1, Q.length); learned(t.w, !miss); break; }
      if (s.open && !body) { s.jump(1); label(s.w); await say(s.w[0] + '-w'); await ask(id + '-r', W.T[1], W.Q); continue; } miss++; SFX.boing(); label(s.w); if (body) s.act(); else { s.look(1.1); await wait(.2); } await say(s.w[0] + '-n', .25); if (miss > 1) { if (body) UI.hand(t.at); else { t.look(1.1); vox(id); await wait(.5); } } host.go('point'); await ask(id + '-r', W.T[1], W.Q); } }
  await cheer();
}
/* دو تا از پوشش‌ها جایشان را با هم عوض می‌کنند، آرام که چشم دنبالش برود */
async function swap(S) {
  const C = shuffle(S.filter(s => !s.open)); if (C.length < 2) return; const [a, b] = C; host.go('boo', 1.6); SFX.whoosh(); a.look(.5); b.look(.5); await wait(1.05); const A = [a.x, a.y, a.z], B = [b.x, b.y, b.z];
  await tween(1.15, (k, u) => { const h = sin(u * PI); a.g.position.set(lerp(A[0], B[0], k), lerp(A[1], B[1], k) + h * 1.0, lerp(A[2], B[2], k) + h * 1.1); b.g.position.set(lerp(B[0], A[0], k), lerp(B[1], A[1], k) + h * .35, lerp(B[2], A[2], k) - h * .5); }); [a.x, a.y, a.z] = B; [b.x, b.y, b.z] = A; SFX.land(); }

/* ---------- موشی گرسنه است: هر خوراکی یک سکه ---------- */
async function feed() {
  UI.hide(); UI.dots(0, 0); for (const s of G.spots) s.g && (s.g.visible = false); Cam.goal = frame('feed'); const p0 = host.g.position.clone(), s0 = host.g.scale.x; place('feed'); const p1 = host.g.position.clone(), s1 = host.g.scale.x; host.g.position.copy(p0); await tween(.5, k => { host.g.position.lerpVectors(p0, p1, k); host.g.scale.setScalar(lerp(s0, s1, k)); }); host.go('hungry'); await harf('hungry');
  let last = ''; for (let n = 0; n < 2; n++) {
    const F = shuffle(GHAZA).filter(f => f[0] !== last).slice(0, 3), t = F[floor(Math.random() * 3)]; last = t[0]; G.food = F.map((f, i) => { const g = new T3.Group(), pl = cached('plate', () => { const q = toy((b, d) => { b.lathe('#ffffff', [[0, 0], [.3, 0], [.46, .06], [.47, .08], [.3, .04], [0, .04]], 0, 0, 0, { s: 36, m: 'china' }); d.torus('#ff6f96', .4, .014, 0, .062, 0, { rx: PI / 2, s: 36 }); }); q.dispose = () => {}; return q; }).clone(), o = thing(f[0], .74); o.position.y = .05; g.add(pl, o); const x = (i - 1) * 1.02; g.position.set(x, 0, 5.55); scene.add(g); return { f, g, o, x, y: 0, z: 5.55, step: dt => o.step(G.now, dt) }; });
    SFX.pop2(); await tween(.4, k => { for (const f of G.food) f.g.scale.setScalar(max(.01, k)); }, ease.back); const T = G.want = G.food.find(f => f.f === t), en = `Can I have ${t[1]}, please?`; host.go('hungry'); await ask('g-' + t[0], en, 'می‌شه ' + t[2] + ' بدی؟'); let miss = 0;
    const bob = f => tween(.5, (k, u) => { f.g.position.y = .3 * sin(u * PI); }, ease.lin); idle(k => { bob(T); if (k > 1) UI.hand(toScreen(T.x, .35, T.z)); SFX.voice('g-' + t[0], 1, true); });
    while (true) {
      const s = await tapped(); if (s === T) { G.hint = null; UI.hand(null); if (Kif.n > 0) Kif.lose(1); const a = s.g.position.clone(); host.go('boo'); await tween(.42, (k, u) => { s.o.position.set(lerp(0, -a.x, k), .05 + lerp(0, 1.05, k) + sin(u * PI) * .5, lerp(0, -1.12, k)); s.o.scale.setScalar(1 - .45 * k); }); host.go('eat', 1.7); SFX.munch(); tween(.7, k => s.o.scale.setScalar(max(.001, .55 * (1 - k)))); for (let i = 0; i < 8; i++) FX.put((Math.random() - .5) * .3, 1.05, 4.7, (Math.random() - .5) * 1.1, .8 + Math.random(), .5, .035, .6, pick(['#ffd21f', '#ff8a2e', '#ffffff']), { g: 5, wait: Math.random() * .6 }); await wait(1.0); host.go('happy', 1.5); FX.hearts(0, 1.6, 4.6); UI.word('Yum, yum!', 'به‌به!', 'good'); await harf('yum'); break; }
      miss++; bob(s); host.go('sad', .9); SFX.boing(); await harf('nofood', .15); if (miss > 1) UI.hand(toScreen(T.x, .35, T.z)); host.go('hungry'); await ask('g-' + t[0], en, 'می‌شه ' + t[2] + ' بدی؟'); }
    await tween(.25, k => { for (const f of G.food) f.g.scale.setScalar(max(.01, 1 - k)); }); for (const f of G.food) scene.remove(f.g); G.food = null; }
  UI.hide();
}
/* آخرش: همه با هم می‌رقصند و هر کدام اسمش را می‌گوید */
async function party() {
  const body = isBody(); if (!body && G.other) shesh(); Cam.goal = null; Cam.base = frame('play'); for (const s of G.spots) if (s.g) s.g.visible = true; place('play'); SFX.music(true, 1, .8, 'dance'); host.go('dance'); await harf('dance', 0); G.joy = 1; FX.paper(); const S = [...G.spots].sort((a, b) => a.w === b.w ? 0 : G.j.w.indexOf(a.w) - G.j.w.indexOf(b.w));
  for (const s of S) { label(s.w, 'good'); s.jump(1, .7); if (s instanceof Part) { s.lit = true; s.joy = 1; } await say(s.w[0] + '-x', .1, .82); if (s instanceof Part) s.lit = false; } FX.paper(); host.go('dance', 1.2); await wait(.5); G.joy = 0;
}

/* ---------- گرداننده ---------- */
const STAGE = { discover, find, seek };
async function loaded(id) { if (SFX.ready(id) && SFX.ready('omumi')) return; $('wait').hidden = false; let n = 0; while (!(SFX.ready(id) && SFX.ready('omumi')) && n++ < 90) await wait(.1); $('wait').hidden = true; }
function wipe() { Tw.length = 0; kashi(null); G.tap = G.hint = G.next = null; G.chain++; G.teach = false; G.joy = 0; SFX.hush(); UI.hide(); UI.hand(null); $('wait').hidden = true; for (const id of ['hud', 'pause', 'start', 'end', 'album', 'sleep']) $(id).hidden = true; $('pop').replaceChildren(); Cam.goal = null; G.cover = false; for (const s of G.spots) if (s.g) { s.g.visible = true; s.g.rotation.z = 0; } }
/* r دور است: ۰ تا ۲، و ۳ یعنی «هر چی شد» وقتی هر سه ستاره‌ی این‌جا گرفته شده. from از کدام بازیِ دور شروع شود */
async function play(j, from = 0, r = -1) {
  wipe(); G.st = 'play'; SFX.init(); Count.round(); G.ahead = nextOf(j.id).id; enter(j); const dn = min(DOR, dorOf(j.id)); if (r < 0) r = dn; let s = from || (r < DOR && r === dn ? stOf(j.id) % 3 + 1 : 1); const B = G.B = bazihaye(j, r); G.r = r; let first = true, nu = false; const body = isBody(); if (!body && !(r === 0 && s === 1)) { if (STAGE[B[s - 1]]) shesh(); else { chin(() => []); G.other = true; } }
  Cam.base = frame('play'); place('play'); Object.assign(Cam.cur || {}, { ...Cam.base, d: Cam.base.d * 1.25 }); $('hud').hidden = false; Kif.sync(); UI.dots(0, 0); host.rest = 'idle'; host.go('hi', 1.4); SFX.music(true, 1, .42, 'play'); await loaded(j.id); SFX.load(G.ahead); await wait(.25);
  for (; s <= 3; s++) {
    const g = B[s - 1]; G.s = s; UI.pop(ESM[g]); SFX.twinkle(); if (!body && STAGE[g] && g !== 'discover' && G.other) shesh(); await wait(g === 'discover' ? .7 : .9); G.other = !STAGE[g]; await (STAGE[g] || BAZIHA[g])(); G.only = G.extra = G.hint = null;
    if (r < DOR && r * 3 + s > stOf(j.id)) { Store.st[j.id] = r * 3 + s; nu = s === 3; } Store.plays++; Store.save(); first = false; if (s < 3) await wait(.3); }
  void first; await feed(); await party(); G.first = nu; finish(j);
}
const STAR = '<svg viewBox="0 0 24 24"><path d="M12 1.800l3 6.500 7.100.900-5.200 4.900 1.300 7L12 17.700 5.800 21.100l1.300-7L1.900 9.200 9 8.300z" stroke-linejoin="round"/></svg>';
const stars = (n, d) => [1, 2, 3].map(k => STAR.replace('<svg', `<svg class="${k <= n ? 'on' : ''}"` + (d ? ` style="--d:${.5 + k * .25}s"` : ''))).join('');
function finish(j) {
  G.st = 'over'; UI.hide(); $('hud').hidden = true; host.rest = 'dance'; host.go('yay', 2.5); SFX.music(true, 1, .5, 'dance'); const n = nextOf(j.id), st = min(DOR, dorOf(j.id)); $('stick').src = PACK(j.id); $('stick').alt = 'برچسبِ ' + j.fa; $('eS').innerHTML = stars(st, 1); $('eN').firstElementChild.src = PACK(n.id); $('eN').onclick = () => { SFX.init(); SFX.tapUi(); rest() || play(n); }; $('eR').onclick = () => { SFX.tapUi(); rest() || play(j, 1, G.r); }; $('end').hidden = false; const won = G.first; if (G.first) { G.first = false; Kif.win(5); } SFX.ribbon(); for (let k = 1; k < 4; k++) wait(.5 + k * .25).then(() => SFX.ding(k * 2)); wait(.4).then(() => won ? harf('star' + st, 1.2) : harf('stick', 1.4)).then(() => harf('next')); SFX.load(n.id);
}
/* وقتِ بازی تمام شده؟ موشی خوابش می‌گیرد */
function rest() { if (!Store.limit || Store.sec < Store.limit * 60) return false; wipe(); G.st = 'sleep'; host.rest = 'sleep'; place('menu'); for (const s of G.spots) if (s.g) s.g.visible = false; Cam.goal = frame('menu'); host.go('sleep'); $('slT').textContent = fa(round(Store.sec / 60)) + ' دقیقه بازی کرده. برای امروز بسه؟'; $('sleep').hidden = false; SFX.music(true, .8, .3, 'menu'); harf('sleepy'); return true; }
function menu() {
  wipe(); G.st = 'menu'; G.ahead = ''; const j = Store.last && Store.last !== G.j?.id ? fresh() : fresh(); enter(j); host.rest = 'hi'; host.go('hi'); place('menu'); for (const s of G.spots) if (s instanceof Part) s.lit = false; Cam.base = frame('menu'); Cam.cur = null; placeCam(0); $('start').hidden = false; Kif.sync(); SFX.music(true, 1, .5, 'menu'); SFX.load('omumi');
}
function pause(v) { if (v && G.st !== 'play') return; G.paused = v; $('pause').hidden = !v; SFX.hold(v, !v); }

/* ---------- آلبوم ---------- */
let back = 'start'; const album = {
  open(from) { back = from; G.cover = true; $(from).hidden = true; $('album').hidden = false; $('grid').replaceChildren(...JAHA.map(j => { const b = document.createElement('button'), m = new Image(), t = document.createElement('b'), e = document.createElement('span'), s = document.createElement('div'); m.src = PACK(j.id); m.alt = ''; m.loading = 'lazy'; t.textContent = j.fa; e.textContent = j.en; e.lang = 'en'; s.className = 'st'; s.innerHTML = stars(min(DOR, dorOf(j.id))); b.append(m, t, e, s); if (j === fresh()) b.className = 'now'; b.onclick = () => { SFX.init(); SFX.tapUi(); G.cover = false; play(j); }; return b; })); const n = $('grid').querySelector('.now'); if (n) n.scrollIntoView({ block: 'center' }); $('alN').textContent = fa(setareh()) + ' از ' + fa(JAHA.length * DOR); harf('pick'); },
  close() { G.cover = false; $('album').hidden = true; $(back).hidden = false; },
};

/* ---------- کمد: عکسِ هر کلاه از خود موشی گرفته می‌شود ---------- */
const shots = {};
function snapHats() {
  if (shots.crown) return; const s = new T3.Scene(), c = new T3.PerspectiveCamera(24, 1, .1, 20), m = new Mooshi(), h = new T3.HemisphereLight('#ffffff', '#d8b09c', 2.2), u = new T3.DirectionalLight('#fff0d2', 2.4); u.position.set(-2, 4, 5); s.add(h, u, m.g); m.go('happy'); for (let i = 0; i < 30; i++) m.step(.03); m.go('idle'); for (let i = 0; i < 30; i++) m.step(.03); c.position.set(0, 1.0, 3.3); c.lookAt(0, .92, 0); const N = 220, q = document.createElement('canvas'), pr = renderer.getPixelRatio(); q.width = q.height = N; renderer.setPixelRatio(1); renderer.setSize(N, N, false); renderer.setRenderTarget(null); renderer.setClearColor(0, 0);
  for (const k of [{ id: '' }, ...KOLAH]) { m.face = k.to ? 2.6 : 0; m.step(.001); wearHat(m, k.id); renderer.clear(); renderer.render(s, c); const g = q.getContext('2d'); g.clearRect(0, 0, N, N); g.drawImage(renderer.domElement, 0, 0); shots[k.id || 'none'] = q.toDataURL('image/webp', .85); } renderer.setPixelRatio(pr); renderer.setSize(viewW, viewH, false); Film.size(); Film.draw();
}
function shop() {
  snapHats(); const pic = id => `<img src="${shots[id]}" alt="">`; Kif.shop({ title: 'کمد موشی', note: 'برای موشی کلاه بخر. با سکه‌های همه‌ی بازی‌ها می‌شه.', parts: [{ goods: [{ id: 'none', name: 'بدون کلاه', price: 0, pic: pic('none') }, ...KOLAH.map(k => ({ id: k.id, name: k.name, price: k.price, pic: pic(k.id) }))] }],
    have: id => id === 'none' || Store.own.includes(id), use: id => (Store.hat || 'none') === id, tap(id, fresh) { if (fresh) { Store.own.push(id); SFX.buy(); } else SFX.pop2(); Store.hat = id === 'none' ? '' : id; Store.save(); wearHat(host, Store.hat); host.go('happy', 1.5); if (fresh) return 'مبارک موشی باشه!'; } });
}

/* ---------- برگه‌ی بزرگ‌ترها ---------- */
function parents() {
  const S = Kif.sheet('برای بزرگ‌ترها'), B = S.body, el = (t, x, c) => { const e = document.createElement(t); if (x) e.textContent = x; if (c) e.className = c; return e; }; B.classList.add('par'); if (window.Pej) { const q = el('div', '', 'pej'); q.dataset.pej = 'dali'; B.append(q); Pej.fill(q); }
  const seen = JAHA.flatMap(j => j.w.filter(w => Store.w[w[0]]).map(w => [j, w])), good = seen.filter(([, w]) => Store.w[w[0]][1] > 1); B.append(el('h3', 'چی یاد گرفته؟'), el('p', seen.length ? fa(seen.length) + ' کلمه رو پیدا کرده و ' + fa(good.length) + ' تاش رو چند بار بدون کمک (سبزها). بزن تا بشنوی:' : 'هنوز بازی نکرده. اسمِ هر چیز اول گفته می‌شه، بعد ازش می‌پرسن؛ غلط زدن هم جریمه نداره.'));
  if (seen.length) { const c = el('div', '', 'chips'); for (const [j, w] of seen.slice(-60)) { const b = el('button', w[1], good.some(g => g[1] === w) ? 'got' : ''); b.append(el('small', w[2])); b.onclick = () => { SFX.init(); SFX.load(j.id); SFX.at(j.id); SFX.voice(w[0] + '-w', 1, true); }; c.append(b); } B.append(c); }
  B.append(el('h3', 'وقتِ بازیِ هر روز'), el('p', 'بعدش موشی خوابش می‌گیره. امروز ' + fa(round(Store.sec / 60)) + ' دقیقه بازی شده.')); const g = el('div', '', 'seg'); for (const [v, t] of [[10, '۱۰ دقیقه'], [20, '۲۰ دقیقه'], [30, '۳۰ دقیقه'], [0, 'آزاد']]) { const b = el('button', t); b.setAttribute('aria-pressed', Store.limit === v); b.onclick = () => { Store.limit = v; Store.save(); SFX.tapUi(); for (const q of g.children) q.setAttribute('aria-pressed', q === b); }; g.append(b); } B.append(g);
  B.append(el('h3', 'صدا')); const r = el('div', '', 'row'), t1 = el('button', 'امتحان صدا'), t2 = el('button', 'صدا نمیاد؟ از راه دیگه'); t1.onclick = () => { SFX.init(); if (Store.muted) UI.mute(false); SFX.voice('hello0', 1, true); }; t2.onclick = () => { SFX.init(); if (Store.muted) UI.mute(false); SFX.other(); Store.way = SFX.way; Store.save(); SFX.voice('hello0', 1, true); }; r.append(t1, t2); B.append(r);
}

/* ---------- حلقه ---------- */
let slow = 0, low = 0, lastT = 0, ambT = 0;
function ambient(dt) { if (!R || (ambT -= dt) > 0) return; const y = 3 + Math.random() * 3, x = (Math.random() - .5) * 6, z = -2 + Math.random() * 5; ambT = .5; if (R.amb === 'snow') { ambT = .09; FX.put(x, 6.5, z, .1, -1.1 - Math.random() * .5, 0, .035 + Math.random() * .03, 5.5, '#ffffff', { w: 2 }); } else if (R.amb === 'bubble') { ambT = .4; FX.put(x, 0, z, 0, .7 + Math.random() * .5, 0, .05 + Math.random() * .06, 5, pick(['#d8f6ff', '#ffffff']), { w: 2 }); } else if (R.amb === 'leaf') { ambT = 1.1; FX.put(x, 6, z, .4, -.8, 0, .06, 6, pick(['#a8d85a', '#ffd86a', '#ffb0c8']), { w: 6, flat: 1 }); } else if (R.amb === 'petal') { ambT = .45; FX.put(x, 6, z, .3, -.8, 0, .06, 6, pick(['#ffb8d0', '#ffffff', '#ff9fc0']), { w: 6, flat: 1 }); } else if (R.amb === 'spark') { ambT = .7; FX.put(x, y, -2.4, 0, .1, 0, .045, 1.6, pick(['#fff3a0', '#ffffff']), {}); } }
function step(dt) {
  G.now += dt; stepTweens(dt); stepIdle(dt); if (G.st === 'play') { Store.sec += dt; } host.talk = SFX.level; UI.talk(SFX.talking); host.step(dt); if (G.extra) G.extra(dt); for (const s of G.spots) { if (G.joy) { s.joy = .3; if (s.thing) s.thing.position.y = max(s.thing.position.y, .12 * abs(sin(G.now * 6.9 + s.i))); } s.step(dt); } if (G.food) for (const f of G.food) f.step(dt); for (const f of R.anim) f(G.now, dt); ambient(dt); FX.step(dt); Look.uTime.value = G.now; placeCam(dt);
}
function loop(now) {
  requestAnimationFrame(loop); const ms = now - lastT; lastT = now; if (document.hidden || window.__MANUAL__) return; let dt = min(.1, max(0, ms / 1000)); if (!G.paused) while (dt > 0) { const h = min(dt, .034); step(h); dt -= h; } if (G.cover) { slow = 0; return; } Film.draw();
  if (ms > 34 && ms < 200) slow++; else slow = max(0, slow - 1); if (slow > 60 && low < 3) { slow = 0; lighter(low + 1); Store.low = low; Store.save(); }
}
function lighter(k) { low = k; dpr = min(devicePixelRatio || 1, [2, 1.5, 1.2, 1][k]); if (k >= 2) { sun.shadow.mapSize.set(768, 768); if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; } } if (k >= 3) sun.castShadow = false; Film.drop(k); resize(); }
function resize() { viewW = innerWidth; viewH = innerHeight; if (!renderer) return; renderer.setPixelRatio(dpr); renderer.setSize(viewW, viewH, false); Film.size(); cam.aspect = viewW / viewH; cam.updateProjectionMatrix(); }
function reflow() { // چرخیدن گوشی: وسط بازی جای چیزها عوض می‌شود
  resize(); const n = viewW > viewH * 1.05 ? LAY.wide : LAY.tall; if (n !== L && G.j) { if (G.st === 'menu') return menu(); if (G.st === 'play') { const j = G.j; return play(j, G.s, G.r); } L = n; } if (G.st === 'menu' || G.st === 'sleep') { Cam.base = frame('menu'); Cam.goal = null; } else if (G.food) Cam.goal = frame('feed'); else Cam.base = frame('play'); Cam.cur = null; }
/* دکمه‌های «نگه دار» */
function holdable(b, f) { let t = 0; const off = () => { clearTimeout(t); b.classList.remove('on'); }; b.addEventListener('pointerdown', e => { SFX.init(); b.classList.add('on'); clearTimeout(t); t = setTimeout(() => { off(); SFX.tapUi(); f(e); }, 900); }); for (const e of ['pointerup', 'pointerleave', 'pointercancel']) b.addEventListener(e, off); b.addEventListener('click', e => { e.preventDefault(); if (e.detail === 0) f(e); }); b.addEventListener('contextmenu', e => e.preventDefault()); }
function boot() {
  Store.load(); $('home').style.visibility = HOSTED ? '' : 'hidden'; const go = $('go'), fail = () => { const h = document.querySelector('#start h2'); if (h) h.textContent = 'گرافیکِ گوشی باز نشد؛ دوباره بزن'; go.disabled = false; go.onclick = () => location.reload(); }; Kif.pill($('purse')); Kif.pill($('purse2')); Kif.snd.win = () => SFX.coin(); Kif.snd.lose = n => n ? SFX.fine() : SFX.boing();
  try { renderer = new T3.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__TEST__ }); } catch (e) { return fail(); } renderer.shadowMap.enabled = true; renderer.shadowMap.type = T3.PCFSoftShadowMap; dpr = min(devicePixelRatio || 1, 2); canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); wipe(); $('start').hidden = false; fail(); });
  FX.init(); Film.init(); resize(); const weak = (navigator.deviceMemory || 8) <= 3 || (navigator.hardwareConcurrency || 8) <= 4; if (Store.low && Store.plays % 9 === 8) Store.low--; lighter(TEST ? 0 : max(Store.low, weak ? 1 : 0)); UI.mute(Store.muted); if (Store.way) SFX.by(Store.way); wearHat(host, Store.hat); menu(); go.disabled = false;
  let rt = 0; addEventListener('resize', () => { clearTimeout(rt); resize(); rt = setTimeout(reflow, 160); }); canvas.addEventListener('pointerdown', onDown); for (const t of ['touchstart', 'touchmove']) document.addEventListener(t, e => { if (!e.target.closest('button,a,.scr,.kif-s')) e.preventDefault(); }, { passive: false }); document.addEventListener('contextmenu', e => e.preventDefault()); document.addEventListener('gesturestart', e => e.preventDefault());
  const on = (id, f) => { $(id).onclick = () => { SFX.init(); SFX.tapUi(); f(); }; }; on('go', async () => { if (G.st !== 'menu') return; if (rest()) return; const j = G.j; G.st = 'go'; host.go('yay'); if (SFX.ready('omumi')) { const n = SFX.voice(Store.plays ? 'again0' : 'hello0'); await wait(max(.7, n + .1)); } play(j); });
  on('bAlbum', () => album.open('start')); on('alX', () => album.close()); on('eA', () => album.open('end')); on('bPause', () => pause(true)); on('pG', () => pause(false)); on('pH', () => { G.paused = false; SFX.hold(false, true); menu(); }); on('slH', menu); $('say').onclick = () => { SFX.init(); if (again) again(); };
  holdable($('bShop'), shop); holdable($('bPar'), parents); if (window.Khoroj) Khoroj.tap = () => { SFX.init(); SFX.tapUi(); }; holdable($('slG'), () => { Store.sec = 0; Store.save(); menu(); }); document.querySelectorAll('.mute').forEach(b => { b.onclick = () => { SFX.init(); UI.mute(!Store.muted); if (!Store.muted) SFX.voice('peek0', 1, true); }; });
  document.addEventListener('visibilitychange', () => { Store.save(); if (document.hidden) { if (G.st === 'play') pause(true); if (!G.paused) SFX.hold('page'); } else if (!G.paused) SFX.hold(false); }); addEventListener('keydown', e => { if (e.key === 'Escape') pause(!G.paused); });
  requestAnimationFrame(t => { lastT = t; loop(t); }); if (TEST || window.__TEST__) window.DALI = { stages: { ...STAGE, ...BAZIHA }, bazihaye, SEQ, nextUp, dorOf, chin, shesh, G, Store, SFX, UI, Cam, Film, FX, host, play, menu, step, enter, frame, JAHA, PLACE, L: () => L, hitAt, toScreen, R: () => R, wearHat, shop, parents, album, rest, finish, onDown, info: () => ({ ...renderer.info.render, geo: renderer.info.memory.geometries, tex: renderer.info.memory.textures }) };
}
boot();
