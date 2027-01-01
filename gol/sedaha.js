/* =====================================================================
   صداهای «گل کوچیک»: توپِ پلاستیکی، تیرک، تور، کوچه و همسایه؛ و آهنگ‌ها. موتورش در seda.js است
   ===================================================================== */
{
  const { tone, noise, go, hz, every, all, hiss, loop, AMB } = SFX.kit, rnd = (a, b) => a + Math.random() * (b - a);
  const caw = (g, t, f, n, d, p = .03) => { for (let i = 0; i < n; i++) tone(f * rnd(.95, 1.05), t + i * d, d * .6, { to: f * rnd(1.1, 1.35), p, type: 'sine', out: g }); };
  Object.assign(AMB, {
    koocheh: g => all(hiss(240, .5, .07)(g), every(2100, t => caw(g, t, rnd(2500, 3900), 2 + floor(rnd(0, 4)), .1, .028)), every(9000, t => { for (const k of [1, 1.26]) tone(rnd(380, 460) * k, t, .16, { p: .013, type: 'sawtooth', lp: 900, out: g, a: .03 }); })),
    madrese: g => all(hiss(1100, .5, .02)(g), every(1700, t => { const f = rnd(650, 1100); for (let i = 0; i < 4; i++) tone(f * (1 + .2 * sin(i * 2)), t + i * .12, .09, { to: f * 1.25, p: .012, type: 'sawtooth', lp: 1800, out: g }); }), every(3300, t => caw(g, t, rnd(2700, 3600), 3, .1, .02))),
    bam: g => all(hiss(300, .6, .09)(g), every(3600, t => { for (const d of [0, .28, .62]) tone(330, t + d, .22, { to: 285, p: .045, type: 'sine', out: g, a: .05 }); }), every(8000, t => caw(g, t, 1900, 5, .09, .016))),
    kahgel: g => all(hiss(420, 1, .07)(g), every(4700, t => { for (const d of [0, .34, .6]) tone(410, t + d, .24, { to: 350, p: .05, type: 'sine', out: g, a: .05 }); }), every(260, t => tone(4600, t, .05, { p: .006, type: 'sine', out: g }))),
    baran: g => all(hiss(2600, .4, .085)(g), hiss(700, .6, .07)(g), every(230, t => tone(rnd(900, 2200), t, .04, { to: rnd(400, 800), p: rnd(.008, .03), type: 'sine', out: g })), every(5200, t => { for (const d of [0, .3]) for (let i = 0; i < 4; i++) tone(210 + i * 22, t + d + i * .03, .03, { p: .07, type: 'sawtooth', lp: 900, out: g }); })),
    barf: g => all(AMB.wind(g), every(7000, t => { [84, 88, 91].forEach((n, i) => tone(hz(n), t + i * .2, .8, { p: .012, type: 'sine', out: g })); })),
    hayat: g => all(hiss(260, .5, .03)(g), every(640, t => { for (let i = 0; i < 4; i++) tone(4300, t + i * .045, .03, { p: .016, type: 'sine', out: g }); }), every(1100, t => tone(rnd(600, 900), t, .07, { to: 1400, p: .022, type: 'sine', out: g }))),
  });
  Object.assign(SFX, {
    /* توپِ پلاستیکی: تو خالی و زنگ‌دار */
    shoot: go((t, k = .6) => { tone(lerp(300, 400, k), t, .1, { to: 120, p: .55 + k * .3, type: 'sine' }); tone(880, t, .035, { to: 420, p: .2, type: 'triangle' }); noise(t, .035, { f: 1700, q: .7, p: .5 + k * .5 }); noise(t + .02, .22, { f: 700, to: 2300, q: 1.2, p: .1 + .3 * k, a: .05 }); }),
    tap: go((t, s = 3) => { const k = min(1, s / 8); tone(330 + k * 90, t, .07, { to: 170, p: .1 + .32 * k, type: 'sine' }); noise(t, .02, { f: 1500, p: .05 + .2 * k }); }),
    tirak: go(t => { noise(t, .03, { f: 3200, p: .8 }); for (const [f, p, d] of [[612, .3, .9], [1490, .26, .7], [2380, .18, .5], [3620, .1, .3]]) tone(f, t, d, { p, type: 'sine' }); }),
    toor: go((t, s = 8) => { noise(t, .26, { f: 3600, to: 1500, q: .6, p: .3 + s * .03, a: .012 }); noise(t + .05, .3, { f: 900, to: 400, q: .7, p: .18 }); }),
    begir: go(t => { noise(t, .06, { f: 900, q: .7, p: .9 }); tone(210, t, .1, { to: 90, p: .5, type: 'sine' }); noise(t + .01, .03, { f: 3400, p: .3 }); }),
    jomiat: go(t => { noise(t, 1.5, { f: 1500, to: 1100, q: .5, p: .42, a: .12 }); noise(t, 1.2, { f: 700, q: .6, p: .25, a: .1 }); for (let i = 0; i < 20; i++) { const f = rnd(420, 980); tone(f, t + rnd(0, .5), rnd(.3, .8), { to: f * rnd(1.05, 1.35), p: .032, type: 'sawtooth', lp: 2300, a: .06 }); } for (const [d, l] of [[.35, .1], [.5, .1], [.68, .1], [.78, .1], [.88, .22]]) for (const f of [466, 587]) tone(f, t + d, l, { p: .075, type: 'sawtooth', lp: 1700, a: .012 }); }),
    vaay: go(t => { noise(t, .9, { f: 900, to: 420, q: .7, p: .28, a: .1 }); for (let i = 0; i < 11; i++) { const f = rnd(330, 620); tone(f, t + rnd(0, .12), rnd(.5, .8), { to: f * .62, p: .035, type: 'sawtooth', lp: 1500, a: .08 }); } }),
    kafzani: go(t => { [0, .24, .48, .6, .72, .96, 1.08, 1.2, 1.32, 1.56, 1.68].forEach(d => { for (let i = 0; i < 3; i++) noise(t + d + rnd(0, .02), .03, { f: rnd(1500, 2400), q: 1.2, p: .35 }); }); }),
    shishe: go(t => { noise(t, .07, { f: 4200, q: .5, p: 1.1 }); for (let i = 0; i < 13; i++) tone(rnd(2200, 6200), t + .02 + i * rnd(.02, .05), rnd(.08, .3), { p: rnd(.03, .1), type: 'sine' }); noise(t + .18, .5, { f: 6500, q: 1.5, p: .22 }); }),
    boshqab: go(t => { noise(t, .05, { f: 3000, q: .6, p: .9 }); for (let i = 0; i < 9; i++) tone(rnd(1500, 3900), t + .01 + i * .032, rnd(.06, .18), { p: rnd(.05, .13), type: 'triangle' }); }),
    tarak: go(t => { noise(t, .09, { f: 1600, q: .35, p: 1.7 }); tone(420, t, .1, { to: 60, p: .95, type: 'sine' }); noise(t + .09, .75, { f: 3400, to: 900, q: 2.4, p: .28, a: .03 }); tone(1500, t + .1, .7, { to: 260, p: .06, type: 'sawtooth', lp: 2400 }); }),
    pat: go(t => { noise(t, .09, { f: 420, q: .7, p: .8 }); tone(140, t, .1, { to: 70, p: .35, type: 'sine' }); }),
    oftad: go(t => { tone(1500, t, .34, { to: 420, p: .09, type: 'sine' }); for (const d of [.42, .56, .66]) { noise(t + d, .05, { f: 800, p: .5 }); tone(260, t + d, .07, { to: 120, p: .3, type: 'sine' }); } tone(980, t + .44, .3, { p: .09, type: 'triangle' }); }),
    /* دویدن و «بزن قدش» */ qadam: go((t, k) => { noise(t, .045, { f: k ? 520 : 640, q: .8, p: .3 }); tone(k ? 128 : 144, t, .05, { to: 70, p: .16, type: 'sine' }); }), qad: go(t => { noise(t, .03, { f: 2100, q: .8, p: 1 }); noise(t + .004, .09, { f: 1050, q: .7, p: .5 }); tone(330, t, .05, { to: 150, p: .22, type: 'sine' }); }),
    meow: go(t => { tone(620, t, .16, { to: 980, p: .2, type: 'sawtooth', lp: 2200, a: .04 }); tone(980, t + .16, .28, { to: 520, p: .2, type: 'sawtooth', lp: 2000, a: .02 }); }), quack: go(t => { for (const d of [0, .17, .34]) tone(430, t + d, .12, { to: 290, p: .28, type: 'sawtooth', lp: 1500 }); }),
    shotor: go(t => { for (let i = 0; i < 9; i++) tone(118 + 24 * sin(i * 1.3), t + i * .085, .1, { p: .3, type: 'sawtooth', lp: 620, a: .015 }); }), leh: go(t => { noise(t, .2, { f: 620, to: 260, q: .6, p: 1.1 }); tone(230, t, .14, { to: 70, p: .5, type: 'sine' }); for (let i = 0; i < 4; i++) tone(rnd(400, 900), t + .1 + i * .06, .05, { to: 220, p: .14, type: 'sine' }); }),
    bogh: go(t => { for (const d of [0, .2]) for (const f of [392, 494]) tone(f, t + d, d ? .3 : .12, { p: .16, type: 'sawtooth', lp: 1700, a: .01 }); }), rakht: go(t => { noise(t, .2, { f: 700, to: 300, q: .7, p: .8 }); }), jabe: go(t => { noise(t, .06, { f: 700, p: .8 }); tone(230, t, .1, { to: 120, p: .4 }); }), zange: go(t => { for (let i = 0; i < 16; i++) tone(i % 2 ? 1760 : 1480, t + i * .05, .05, { p: .1, type: 'square', lp: 4200 }); }),
    motor(v) { loop('motor', v && !SFX.muted, g => { const ac = SFX.kit.ac, o = ac.createOscillator(), f = ac.createBiquadFilter(), q = ac.createGain(), l = ac.createOscillator(), d = ac.createGain(), h = hiss(320, .8, .07)(g); o.type = 'sawtooth'; o.frequency.value = 74; f.type = 'lowpass'; f.frequency.value = 520; q.gain.value = .1; l.frequency.value = 13; d.gain.value = .05; l.connect(d); d.connect(q.gain); o.connect(f); f.connect(q); q.connect(g); o.start(); l.start(); return () => { o.stop(); l.stop(); h(); }; }); },
    fireghat: go((t, k) => { noise(t, .05, { f: 800 + k * 300, p: .2 }); }), safar: go(t => { noise(t, .4, { f: 300, to: 2400, q: .9, p: .5, a: .16 }); tone(196, t + .3, .16, { to: 90, p: .5, type: 'sine' }); noise(t + .31, .04, { f: 1100, p: .5 }); }),
  });
}
/* آهنگ‌ها، همه شش‌وهشت. هر خط یک میزان: [آکورد، شش نُت]؛ صفر یعنی سکوت */
const SONGS = {
  menu: { bpm: 126, kind: 'shish', lines: [['Am', 76, 0, 77, 76, 0, 74], ['Am', 72, 0, 74, 76, 0, 0], ['Dm', 77, 0, 79, 77, 0, 76], ['E', 74, 0, 76, 71, 0, 0], ['Am', 76, 0, 77, 76, 0, 74], ['F', 72, 0, 74, 77, 0, 0], ['E', 76, 0, 74, 72, 0, 71], ['Am', 69, 0, 0, 69, 0, 0], ['C', 79, 0, 79, 81, 0, 79], ['G', 77, 0, 76, 74, 0, 0], ['F', 77, 0, 77, 79, 0, 77], ['C', 76, 0, 74, 72, 0, 0], ['Dm', 74, 0, 76, 77, 0, 74], ['Am', 76, 0, 74, 72, 0, 69], ['E', 71, 0, 72, 74, 0, 71], ['Am', 69, 0, 76, 69, 0, 0]] },
  play: { bpm: 112, kind: 'shish', lines: [['Am', 0, 0, 0, 69, 0, 72], ['Am', 71, 0, 0, 0, 0, 0], ['G', 0, 0, 0, 67, 0, 71], ['Am', 69, 0, 0, 0, 0, 0], ['F', 0, 0, 0, 72, 0, 74], ['C', 76, 0, 0, 0, 0, 0], ['E', 0, 0, 0, 74, 0, 71], ['Am', 69, 0, 0, 0, 0, 0]] },
  jam: { bpm: 138, kind: 'shish', lines: [['Am', 81, 0, 80, 81, 0, 76], ['Dm', 77, 0, 76, 74, 0, 0], ['E', 76, 0, 74, 71, 0, 68], ['Am', 69, 0, 71, 72, 0, 0], ['Am', 81, 0, 80, 81, 0, 84], ['Dm', 81, 0, 79, 77, 0, 0], ['E', 76, 0, 77, 76, 0, 71], ['Am', 69, 0, 69, 69, 0, 0]] },
};
