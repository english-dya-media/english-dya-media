"""Railway ballast: spreads the wheel load, locks the sleepers, drains, works as a spring, wears and is tamped."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['bal'] = flat('c_bal', '#a7a9ab', .92, .18, 2.); C['bal2'] = flat('c_bal2', '#8f9296', .92, .18, 2.); C['tie'] = flat('c_tie', '#d5d1c6', .85, .08, 1.)
else: from ov import *
FILE = '103_why_railways_lie_on_stones'; SEED = 103; FLOOR = -.5; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.0, 9.0, 12.4, -5.6; ZS, ZT, HT, GA, LT = .55, 2.05, .46, 1.75, 2.75; K_ = 1.62
def form(y): y = np.asarray(y, float); return np.interp(np.abs(y), [0, 6.0, 7.6, 9.1], [ZS + .16, ZS - .14, -.4, -.4])
LABELS = dict(wheel=('10 tons on every wheel', 'red'), spread=('Spread out', 'gr'), lock=('Stones lock together', 'gr'), hot=('Hot rails push', 'red'), stay=('Nothing moves', 'gr'), rain=('Water runs away', 'blue'), spring=('Like a mattress', 'gr'), dust=('Dust fills the gaps', 'or'), sink=('The track sinks', 'red'), lift=('Lift, and shake', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .7, 13.8), (0, .9, 9.2), top=[(-3, 0, 7.8), (-10, 0, 7.8)], cy=1070)
    t = hook(s, "Under almost every railway, there's a bed of rough stones. | Not sand, not concrete. | Why?", 'Why do railways<br>lie on stones?')
    t = beat(s, t, 'Job 1', 'Spread the load', "One wheel presses down with ten tons. | The stones pass it on, from one to the next, | until the soil below can carry it.", 'B', wheel=(0, .2), spread=(1, 0)); t = max(t, s.E['spread'] + 2.6)
    t = beat(s, t, 'Job 2', 'Hold the track', "Sharp stones lock into each other. | So the track can't move sideways, | not even in summer, when the rails want to grow.", 'C', lock=(0, .2), hot=(2, 0), stay=(2, 1.4)); t = max(t, s.E['stay'] + 1.6)
    t = beat(s, t, 'Job 3', 'Let the water out', "Rain runs right through, | and away to the side. | In mud, the track would sink.", 'B', rain=(0, 0)); t = max(t, s.E['rain'] + 3.6)
    t = beat(s, t, 'Job 4', 'Give a little', "And the stones give a little under every wheel, | like a hard mattress. | That's good for the rails, and for the train.", spring=(0, .2)); t = max(t, s.E['spring'] + 3.4)
    t = beat(s, t, 'But', 'They wear out', "But every train grinds them a bit. | Dust fills the gaps, and the track sinks. | So a machine lifts it, and shakes stones back under the sleepers.", 'C', dust=(1, 0), sink=(1, .9), lift=(2, 0)); t = max(t, s.E['lift'] + 3.4)
    close(s, t, "It looks like a pile of stones. | It's really a very clever machine.", 'Not just<br>a pile of stones')
    pops(s, 'wheel spread lock hot stay rain spring dust sink lift'); s.sound('rumble', .4, 3.0, .34); s.sound('rumble', s.E['wheel'] - .4, 2.6, .40); s.sound('rain', s.E['rain'], 3.4, .32); s.sound('rumble', s.E['spring'], 3.0, .40, 3); s.sound('rumble', s.E['lift'] + .4, 2.4, .36, 7)


def there():                                                                          # a train stands / runs over the front
    if HK(): return 1. - Z('rew', .6) if HK(1.) else 1.
    return max(IO('wheel-.8', 'lock-1.0', .5, .5) if ON('wheel-.8') else 0., IO('spring-.6', 'dust-.8', .5, .5) if ON('spring-.6') else 0., POP('end+.2', .6) if ON('end+.2') else 0.)
def down():
    a = .09 * abs(math.sin((NOW[0] - T_('spring')) * 2.6)) * (IO('spring', 'dust-.9', .3, .4) if ON('spring') and not HK() else 0.); return a + (.24 * Z('sink-.4', 1.0) * (1 - Z('lift+.2', 1.4)) if ON('sink-.4') and not HK() else 0.)


def build():
    global G, bed_, trk, cars, tine, ppl
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.array([-7.6, -6, 6, 7.6])])); G = Ground(ys, W, [lambda y: form(y) - .55, -2.6], ['gravel', 'soil', 'clay2'], ZB, surf=form, skin=.0, tops=['grass', 'gravel'], topm=lambda x, y: np.where(np.abs(y) < 7.4, 1, 0)); G.stones(16, lambda y, z: False, (.10, .26), z1=-1.2)
    bed_ = []; hs = [(ZS + .06, ZS + .50, 4.9), (ZS + .50, ZS + .95, 4.35), (ZS + .95, ZT - .06, 3.8)]
    for k, (a, b, w) in enumerate(hs): bed_ += [stonepack(f'bd{k}{s_}', ((-W + .1, .10), ((-w, .02) if s_ < 0 else (.02, w)), (a, b)), .235, ['bal', 'bal2', 'stone'], 5 + 3 * k + s_, 1.5) for s_ in (-1, 1)]
    bed_ += [stonepack(f'sh{s_}', ((-W + .1, .10), ((-3.75, -LT - .05) if s_ < 0 else (LT + .05, 3.75)), (ZT - .06, ZT + HT - .12)), .235, ['bal', 'bal2', 'stone'], 40 + s_, 1.5) for s_ in (-1, 1)]
    b = B(); [b.box((-.24 - 1.12 * k, 0, ZT + HT / 2), (.52, 2 * LT, HT), C['tie']) for k in range(11)]
    for s_ in (-1, 1): [b.box((-W / 2 + .05, s_ * GA, ZT + HT + q), (W, w, h), C['steel']) for q, w, h in ((.05, .52, .10), (.21, .13, .28), (.41, .26, .15))]; [b.box((-.24 - 1.12 * k, s_ * GA + d, ZT + HT + .06), (.34, .16, .14), C['red']) for k in range(11) for d in (-.36, .36)]
    trk = b.build('trk', None, .015); cars = [traincar(f'cr{i}', '#d8432e', 5.6, i == 0) for i in range(2)]; tine = B(); [tine.box((0, s_ * .52 + d, .9), (.10, .13, 2.0), C['yellow']).box((0, s_ * .52 + d * .8, -.12), (.12, .34, .14), C['yellow']) for s_ in (0,) for d in (-.55, .55)]; tine.box((0, 0, 1.95), (.5, 1.7, .5), C['yellow']).box((0, 0, 2.5), (.3, .5, .9), C['navy']); tb = tine.build('tine', None, .02); vis(tb, 0); tine = [again(tb, f'tn{i}') for i in range(2)]; ppl = people(2); G.plants('s -4.0 -8.4 .8, a -9.6 -8.5 .7, s -7.0 8.4 .9')


def pose(t):
    d, th = down(), there(); trk.location.z = -d; run = (t * 5.0) if HK() or ON('end') else 0.
    for i, o in enumerate(cars): x = -.35 - 2.8 * K_ - i * (5.6 * K_ + .5); o.location = (x + .03 * math.sin(t * 9), 0, ZT + HT + .47 - d - .33 * 0); o.rotation_euler.z = 0; grow(o, K_ * .86 * th if i == 0 or x > -W else 0); vis(o, th > .02 and x - 2.6 * K_ > -W - 1.2)
    k = IO('lift-.4', 'end+.1', .5, .4) if ON('lift-.4') and not HK() else 0.; q = Z('lift+.4', .7) if ON('lift+.4') else 0.; sh_ = .06 * math.sin(t * 60) * (1 if ON('lift+1.0') else 0)
    for o, s_ in zip(tine, (-1, 1)): grow(o, k); o.location = (.16, s_ * GA + sh_, mix(3.6, ZT - .55, q)); o.rotation_euler.x = 0
    put(ppl[0], -2.0, -6.4, float(form(-6.4)) + .1, 1.0, 1.); put(ppl[1], -3.6, 6.4, float(form(6.4)) + .1, -.9, 1.)


def overlay(p):
    t = p.t; X = .16; d = down(); top = ZT + HT + .5; f = FD('wheel', 'lock-.8')
    if f > 0: [p.arrow(p.S(s_ * GA, top + 2.3, X)[0], p.S(s_ * GA, top + .1, X)[0], RED, 26, f) for s_ in (-1, 1)]
    p.tg('wheel', (0, 6.9), 'wheel+.1', 'lock-.8'); f = FD('spread-.1', 'lock-.8')
    if f > 0:
        k = Z('spread', 1.6); r = np.random.default_rng(1)
        for i, y0 in enumerate(np.linspace(-2.5, 2.5, 7)): y1 = y0 * 1.95; q = np.stack([mix(y0, y1, np.linspace(0, 1, 7)) + r.uniform(-.13, .13, 7), np.linspace(ZT, ZS - .1, 7)], -1); n = max(2, int(2 + 5 * k)); p.curve(p.S(q[:n, 0], q[:n, 1], X), GR, 11, f, 2.5) if n > 2 else None
        [p.arrow(p.S(y, ZS - .30, X)[0], p.S(y, ZS - .85 * 1.0, X)[0], GR, 9, f * c01(k * 2 - 1)) for y in np.linspace(-5.2, 5.2, 9)]
    p.tg('spread', (0, -1.5), 'spread+.3', 'lock-.8'); p.tg('lock', (0, -.9), 'lock+.2', 'rain-.8'); f = FD('lock', 'rain-.8')
    if f > 0: [p.ring((X, y, z), f * (.55 + .45 * math.sin(t * 4 + i)), 26, GR, 6) for i, (y, z) in enumerate(((-3.3, ZT + .1), (3.3, ZT + .1), (-2.0, 1.55), (.2, 1.6), (2.2, 1.55)))]
    p.ar((-1.0, top + .9), (1.6, top + .9), 'hot', 'rain-.8', RED, 24, X); p.tg('hot', (0, 5.4), 'hot', 'rain-.8'); [p.ar((LT + 2.1, ZT + .2), (LT + .12, ZT + .2), 'stay', 'rain-.8', GR, 20, X) for _ in (0,)]; p.tg('stay', (0, 4.6), 'stay', 'rain-.8') if False else None; f = FD('rain-.1', 'spring-.8')
    if f > 0:
        r = np.random.default_rng(2); [p.line(p.S([v, v - .05], [z, z + .42], .0), BLUE, 4, .7 * f, None, 0) for v, q in zip(r.uniform(YL, YH, 70), r.uniform(0, 1, 70)) for z in [ZT + .4 + 6.0 * (1 - (q + t * 1.6) % 1)]]
        for s_ in (-1, 1): [p.flow(p.S([s_ * a, s_ * a, s_ * (a + 1.6), s_ * 6.6, s_ * 8.4], [ZT + .5, ZS + .35, ZS + .12, ZS - .14, -.3], X), 14, .34, 8, BLUE, f, ph=.37 * i) for i, a in enumerate((.5, 2.2, 3.6))]
    p.tg('rain', (0, -1.1), 'rain+.5', 'spring-.8'); p.tg('spring', (0, -.9), 'spring+.2', 'dust-.9'); f = FD('spring+.2', 'dust-.9')
    if f > 0: z0 = ZS + .1; n = 9; [p.line(p.S(y + .30 * np.where(np.arange(n) % 2, 1, -1) * (np.minimum(np.arange(n), n - 1 - np.arange(n)) > 1), np.linspace(z0, ZT - .05 - d, n), X), GR, 9, f, None, 4) for y in (-GA, GA)]
    f = FD('dust-.1', 'lift+1.4')
    if f > 0: k = Z('dust', 1.6) * (1 - (Z('lift+.6', 1.2) if ON('lift+.6') else 0.)); p.poly(p.S([-4.9, 4.9, 4.9 - .9, -4.9 + .9], [ZS + .05, ZS + .05, ZS + .1 + .95 * k, ZS + .1 + .95 * k], X), (.55, .38, .22), .62 * k, None, 0, f)
    p.tg('dust', (0, -.9), 'dust+.2', 'lift'); p.tg('sink', (0, 5.0), 'sink', 'lift-.1'); [p.ar((y, top + 1.5), (y, top + .3), 'sink', 'lift-.2', RED, 18, X) for y in (-GA, GA)]; p.tg('lift', (0, -.9), 'lift+.5', 'end+.2'); [p.ar((y, top + .5), (y, top + 1.8), 'lift+.1', 'end', GR, 20, X) for y in (0.,)]
