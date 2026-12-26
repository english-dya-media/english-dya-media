"""How can a pile of soil hold back a lake? Zoned earth dam: clay core, rockfill shells, sand filter, drain, riprap, spillway."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['rfill'] = flat('c_rfill', '#a8a294', .95, .16, 1.6, 0, .4, 5.)
else: from ov import *
FILE = '31_earth_dam'; SEED = 31; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.8, 11.8, 13., -4.6; H = 6.5; TU, TD = -9.0, 8.8; LN, LX = 5.0, 5.85; ZK = 3.5
prof = lambda y: np.interp(y, [YL, TU, -1.0, 1.0, TD, YH], [0, 0, H, H, 0, 0]); half = lambda z: .55 + 1.35 * (5.9 - z) / 5.9
SP = (-9.0, -11.6)                                                             # spillway between these x
LABELS = dict(core=('Clay core', 'or'), slow=('Water crawls', 'blue'), sh=('Heavy rock', 'navy'), crack=('Crack', 'red'), leak=('Grains washed out', 'red'), fil=('Sand filter', 'gr'), stuck=('Grains get stuck', 'gr'), plug=('Leak stopped', 'gr'), drain=('Gravel drain', 'navy'), out=('Clean water', 'blue'), rip=('Stones break the waves', 'navy'), spill=('Spillway', 'navy'))


def timeline(s):
    s.shot('A', (-6, 0, 1), 31, 34, 20); s.shot('B', (0, 0, 1.0), 22.6, 12, 8); s.shot('C', (0, 1.3, 3.0), 9.6, 9, 5)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (H + 1.5 if abs(y) < 3 else 0, ZB)], 34, 960)
    t = s.say("This dam is just soil and rock. | So why doesn't the lake run through it?", .5); t = max(t, 4.0); s.head('', 'How can a pile of soil<br>hold back a lake?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('In the middle', 'A core of clay', c - .3); t = s.say("In the middle stands a core of clay. | Water crawls through it so slowly | that it hardly leaks.", c - .1); s.ev(core=s.cut(0) + .5, slow=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('On both sides', 'Heavy rock', t + .4); t = s.say("Heavy rock on both sides | holds it in place.", t + .45); s.ev(sh=s.cut(0) - .1); s.heads[-1][3] = t + .3
    c = s.move('C', t + .3, 1.1); s.head('The danger', 'Clay can crack', c - .4); t = s.say("But clay can crack | when the dam settles or shakes. | Then a small leak carries grains away, | and grows.", c - .1); s.ev(crack=s.cut(0) + .2, leak=s.cut(2) - .1, big=s.cut(3) - .1); t = max(t, s.E['big'] + 1.1); s.heads[-1][3] = t + .3
    s.head('The rescue', 'A thin layer of sand', t + .4); t = s.say("That's why a thin layer of sand | stands behind the core. | Water passes. | The clay grains get stuck, | and the leak plugs itself.", t + .45); s.ev(fil=s.cut(0) + .2, passes=s.cut(2), stuck=s.cut(3) - .1, plug=s.cut(4) + .3); t = max(t, s.E['plug'] + 1.0); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.1); s.head('The way out', 'A gravel drain', c - .4); t = s.say("Behind it, a gravel drain | leads the water out, clean and safe.", c - .1); s.ev(drain=s.cut(0) - .1, out=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('On the face', 'Stones', t + .4); t = s.say("On the lake side, | stones break the waves.", t + .45); s.ev(rip=s.cut(0)); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(flood=c - .8); s.head('In a flood', 'Never over the top', c - .4); t = s.say("And a spillway carries the floods, | because water must never run over the top.", c - .1); s.ev(spill=s.cut(0) + .2); s.heads[-1][3] = t + .5
    s.ev(end=t + .3); s.head('', 'One thin layer<br>of sand', t + .6); t = s.say("And the layer that saves the dam | is one of the thinnest.", t + .65, False); s.end = t + 1.7
    s.sound('water', .3, 3.4, -42); s.sound('rumble', s.E['crack'], 1.2, .34, 7); s.sound('water', s.E['leak'], s.E['plug'] - s.E['leak'] + .3, -36); s.sound('rumble', s.E['fil'] + .1, .9, .18); s.sound('water', s.E['out'], 3.0, -42); s.sound('water', s.E['flood'] + .4, 6.0, -36)
    for k in ('core', 'sh', 'crack', 'fil', 'stuck', 'drain', 'rip', 'spill'): s.sound('pop', s.E[k], 620, -30)


def lake(t): return mix(LN, LX, ez(t, E['flood'], 2.0))
CR = np.array([(-1.12, ZK + .10), (-.75, ZK - .05), (-.35, ZK + .09), (.05, ZK - .07), (.45, ZK + .06), (.8, ZK - .06), (1.10, ZK)])
def pipe(t):
    """Opening of the leak: 0 closed, 1 wide."""
    return (.16 * ez(t, E['crack'], .6) + .34 * ez(t, E['leak'], 1.4) + .50 * ez(t, E['big'], 1.3)) * (1 - ez(t, E['plug'], 1.0)) if t < E['plug'] + 1.1 else 0.


def build():
    global sec, core, fil, dr, bl, lk, rip, cars, chw, gst
    ys = grid(YL, TU, -1.0, 1.0, TD, YH, step=.4); T = prof(ys); tm = lambda x, y: np.where(np.abs(y) < .72, 2, np.where((y > -9.0) & (y < -.95), 1, 0)); sec = Sec('dam', ys, [T, np.minimum(T, 0) - .002 * (T < .01), np.full(len(ys), ZB)], [C['rfill'], C['rock']], [C['grass'], C['stone'], C['asph']], tm, W=W, amp=0., seed=5, step=.7)
    core = extrude2('core', [(-half(-1.1), -1.1), (half(-1.1), -1.1), (half(0), 0), (.55, 5.9), (-.55, 5.9), (-half(0), 0)], .02, -.5, 'soil', 'soil')
    F, G = .42, .55; fil = extrude2('fil', [(half(0), 0), (half(0) + F, 0), (.55 + F, 5.9), (.55, 5.9)], .035, -.5, 'sand', 'sand'); dr = extrude2('dr', [(half(0) + F, 0), (half(0) + F + G, 0), (.55 + F + G, 5.7), (.55 + F, 5.7)], .034, -.5, 'white', 'white'); bl = extrude2('bl', [(0, 0), (TD + .05 - half(0) - F, 0), (TD - .45 - half(0) - F, .42), (0, .42)], .036, -W + .02, 'white', 'white'); bl.location.y = half(0) + F
    y = np.linspace(YL + .004, -1.6, 50); lk = Water('lake', y, prof(y) - .05, W, level=LN); rip = pebbles(150, ((-W + .4, .15), (0, 1), (0, 0)), (.5, .95), 7, 'rock')
    for o in rip: u = o.location.y; o.location.y = mix(-3.6, -1.2, u); o.location.z = float(prof(o.location.y)) + .10
    s0, s1 = SP; Y = np.linspace(.9, TD + 1.2, 24); Z = np.maximum(prof(Y), 0); up = lambda d: [(a, b + d) for a, b in zip(Y, Z)]; extrude2('ch', up(.16) + up(-.2)[::-1], s0, s1, 'conc', 'conc'); [extrude2('cw', up(.72) + up(-.2)[::-1], q, q - .22, 'conc2', 'conc2') for q in (s0 + .11, s1 + .11)]; chw = extrude2('sw', [(-1.3, LX - H + float(prof(1)) + .32 - .1)] * 0 + up(.40) + up(.14)[::-1], s0 - .12, s1 + .12, 'water', 'water')
    b = B(); [b.box((x, -.1, H + .55), (.3, 2.4, 1.5), C['conc']) for x in (s0 + .02, (s0 + s1) / 2, s1 - .02)]; b.box(((s0 + s1) / 2, .55, H + 1.42), (s0 - s1 + .3, 1.1, .22), C['conc2']); b.build('gate'); cars = [toycar('c1', '#e8452f')]
    for x, y, k, s_ in ((-3.6, 10.6, 'a', .62), (-7.0, 10.9, 'f', .66), (-1.2, 10.2, 's', .8)): plant(k, x, y, 0, s_)
    inz = lambda y, z: z < float(prof(y)) - .45 and z > .55 and abs(y) > float(half(z)) + (1.55 if y > 0 else .35); gst = stones(150, TU + .6, TD - .6, .5, H - .6, inz, C['stone'], (.30, .72), .72) + stones(26, YL + .3, YH - .3, ZB + .4, -.7, lambda y, z: abs(y) > 2.8 or z < -1.6, None, (.14, .42), .9)


def pose(t):
    lk.level(lake(t)); k = ez(t, E['fil'], 1.1); axis_(fil, k); k = ez(t, E['drain'], 1.0); axis_(dr, k); yscale(bl, ez(t, E['drain'] + .5, .9), half(0) + .42)
    if k > 0: bl.location.y = half(0) + .42
    axis_(chw, 1.); vis(chw, t > E['flood'] + 1.0); chw.location.z = -.40 * (1 - ez(t, E['flood'] + 1.0, .8)); W_r = SP[0]
    for o in cars: u = 1.2 + (1.55 * t) % 11.4; o.location = (-(u) + .3, 0, H + .02); o.rotation_euler.z = math.pi; kit.grow(o, c01((u - 1.2) / .6) * c01((9.0 - u) / .7) * .82)


def overlay(p):
    t = p.t; f = fade(t, E['core'], E['sh'] + .2, .4, .4); q = p.S([-half(0), half(0), .55, -.55], [0, 0, 5.9, 5.9]); p.poly(q, OR, .28, OR, 7, f); p.lab('core', (.1, 0, 4.4), (5.2, 8.0), E['core'] + .1, E['sh'] + .2)
    f = fade(t, E['slow'], E['sh'] + .1, .4, .3); [p.stream(p.S([-half(z) - 2.2, -half(z)], [z, z]), 3, .32, 44, 6, (.20, .56, .86), f, i * .4) or p.stream(p.S([-half(z), half(z)], [z, z - .5]), 2, .05, 26, 5, (.20, .56, .86), f, i * .3) for i, z in enumerate((.9, 2.0, 3.1, 4.2))]; p.lab('slow', (.1, -.2, 1.7), (6.2, 5.6), E['slow'] + .2, E['sh'])
    f = fade(t, E['sh'], E['crack'] - .5, .4, .4)
    for q in ([(TU, 0), (-half(0), 0), (-.62, 5.7), (-1.0, H)], [(half(0), 0), (TD, 0), (1.0, H), (.62, 5.7)]): p.poly(p.S([a for a, _ in q], [b for _, b in q]), NAVY, .20, NAVY, 6, f)
    p.ar((-6.6, .9), (-2.4, .9), E['sh'] + .1, E['crack'] - .5, NAVY, 26); p.ar((6.6, .9), (2.4, .9), E['sh'] + .1, E['crack'] - .5, NAVY, 26); p.tg('sh', (-4.0, -1.3), E['sh'] + .2, E['crack'] - .5); p.tg('sh', (4.4, -1.3), E['sh'] + .2, E['crack'] - .5)
    g = pipe(t); on = fade(t, E['crack'], E['drain'] - .4, .15, .4); c = p.S(CR[:, 0], CR[:, 1]); k = np.linspace(0, len(c) - 1, 40)[:max(2, int(40 * eo(t, E['crack'], .7)))]; c = np.stack([np.interp(k, range(len(c)), c[:, i]) for i in (0, 1)], -1); w = 9 + 52 * g; z_ = p.z
    if t > E['crack']:
        p.line(c, (.23, .16, .11), w + 9, on * (1 if g > .01 else .55), None, 0); g > .1 and p.line(c, (.24, .58, .86), w * .78, on * fade(t, E['leak'] - .3, 1e9), None, 0)
        s_ = fade(t, E['leak'] - .2, E['plug'] + .7, .4, .5); P = p.S([-2.6, -1.12, -.4, .4, 1.10, 1.8, 2.6, 3.4], [ZK + .55, ZK + .08, ZK, ZK, ZK, ZK - .25, ZK - .9, ZK - 1.9]); p.stream(P, 9, .30, 60, 8, (.90, .97, 1.), s_)
        r = np.random.default_rng(6); n = 34; L = 3.4                         # clay grains carried by the leak
        for i in range(n):
            v = (t * .36 + r.uniform()) % 1; a, b, sz = r.uniform(-1, 1), r.uniform(.55, 1.), r.uniform(6, 11); y = mix(-.7, 3.6, v); fl_ = t > E['fil'] + .5; stop = half(ZK) + .06; f = fade(t, E['leak'], E['plug'] + .4, .5, .5)
            if fl_ and y > stop: continue
            z = ZK + a * (.05 + .20 * g) * (1 if y < 1.1 else 1 + (y - 1.1) * .8) - (.36 * max(0, y - 1.1) ** 1.5); p.dot(p.S(y, z)[0], sz * .9, (.62, .38, .20), f * min(1, v * 8, (1 - v) * 6), 2.5)
        f = fade(t, E['stuck'], E['drain'] - .3, .3, .4)                       # and held at the face of the sand
        for i in range(46): u = c01((t - E['stuck'] - .035 * i) / .2); a = r.uniform(-1, 1) * (.10 + .011 * i); u > 0 and p.dot(p.S(half(ZK) - .03 - abs(r.normal()) * .09, ZK + a)[0], r.uniform(7, 11), (.62, .38, .20), f * u, 2.5)
    p.lab('crack', (.1, -.35, ZK + .05), (-2.0, 1.4), E['crack'] + .4, E['leak'] + .2); p.lab('leak', (.1, 2.0, ZK - .35), (3.7, 5.3), E['leak'] + .3, E['fil'] + .1)
    f = fade(t, E['fil'] + .5, E['drain'] - .3, .4, .4)                        # sand grains drawn on the thin layer
    if f > 0:
        r = np.random.default_rng(9)
        for z in np.arange(.08, 5.80, .105):
            for j in range(4): y = half(z) + .055 + .104 * (j + .5 * (int(z / .105) % 2) * .9) + r.uniform(-.01, .01); y < half(z) + .41 and p.dot(p.S(y, z + r.uniform(-.015, .015))[0], 5.6, (.98, .90, .62), f, 2.0)
    p.lab('fil', (.1, half(5.0) + .2, 5.0), (3.4, 5.9), E['fil'] + .6, E['drain'] - .3); s_ = fade(t, E['passes'], E['drain'] - .3, .3, .4); [p.stream(p.S([half(ZK) - .1, half(ZK) + .6, half(ZK) + 1.4, half(ZK) + 2.0], [ZK + d, ZK + d * 1.4, ZK - .5 + d * 2, ZK - 1.5 + d * 2]), 4, .42, 46, 7, (.35, .70, .95), s_ * (1 - .75 * ez(t, E['plug'], 1.)), .3 * i) for i, d in enumerate((-.12, 0, .12))]
    p.lab('stuck', (.1, half(ZK) - .05, ZK - .22), (-1.9, 1.3), E['stuck'] + .3, E['plug'] + .4); f = fade(t, E['plug'] + .5, E['drain'] - .4); p.check(p.S(-2.3, 4.9)[0], 34 * pop(t, E['plug'] + .5), f); p.tg('plug', (-2.0, 5.6), E['plug'] + .6, E['drain'] - .4)
    p.lab('drain', (.1, half(3.6) + .75, 3.6), (6.0, 7.2), E['drain'] + .5, E['rip'] + .2); f = fade(t, E['out'], E['flood'] + .3, .4, .4); D = p.S([half(4.4) + .7, half(2.0) + .72, half(.4) + .80, half(0) + 1.8, TD + .1, TD + 1.6], [4.4, 2.0, .45, .20, .16, .03], .06); p.stream(D, 10, .22, 44, 8, (.18, .55, .88), f); p.lab('out', (.1, 7.4, .2), (8.0, -1.6), E['out'] + .4, E['rip'] + .3)
    p.lab('rip', (-1.0, -2.4, float(prof(-2.4)) + .3), (-5.6, 8.2), E['rip'] + .2, E['flood'] + .1); f = fade(t, E['rip'], E['flood'] + .4, .4, .4)
    if f > 0:
        for k in range(3): u = (t * .5 + k / 3) % 1; y0 = mix(-8.5, float(np.interp(LN, [0, H], [TU, -1.0])) + .1, u); v = np.linspace(-.55, .55, 9); p.line(p.S(y0 + v, LN + .02 + .20 * np.cos(v * 2.8) * (1 - .3 * u), .12), (.93, .98, 1.), 8, f * min(1, u * 5, (1 - u) * 4), None, 0)
    f = fade(t, E['flood'] + 1.3, 1e9, .5); xm = (SP[0] + SP[1]) / 2; [p.stream(p.px(np.stack([np.full(12, xm + d), np.linspace(1.0, TD + .8, 12), np.maximum(prof(np.linspace(1.0, TD + .8, 12)), 0) + .46], -1)), 5, .75, 40, 5, (.93, .98, 1.), f, .3 * i) for i, d in enumerate((-.8, 0, .8))]
    f = fade(t, E['spill'] + .2, E['end'] + .1); q = (xm, 3.4, float(prof(3.4)) + .4); f > 0 and p.label('spill', q, p.px([(xm, 6.4, 8.8)])[0], f, E['spill'] + .2)
    f = fade(t, E['end'] + .5, 1e9, .5); q = p.S([half(0), half(0) + .42, .97, .55], [0, 0, 5.9, 5.9]); p.poly(q, YEL, .55 + .25 * math.sin(t * 5), WH, 7, f); p.lab('fil', (.1, half(3.0) + .2, 3.0), (6.4, 9.0), E['end'] + .7, 1e9)
