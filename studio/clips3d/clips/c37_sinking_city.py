"""Why are some cities sinking? Groundwater pumping: lower pore pressure, clay layers squeeze, uneven settlement, little rebound, pumping less."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '37_sinking_city'; SEED = 37; FLOOR = -2.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.4, -9.6; Z = (-1.0, -3.2, -4.7, -6.8, -8.2); SH = (.95, .55, .50, .04, 0.); WY, SL, SMAX = 2.0, -.32, 1.75; YW = -7.35; PZ, YBR = -.62, 5.1
p0 = lambda y: np.interp(y, [YL, -9.4, -7.75, -7.6, YH], [-2.6, -2.4, -1.5, 0, 0]); bowl = lambda y: .52 + .48 * np.exp(-((np.asarray(y, float) - WY) / 4.6) ** 2)
LABELS = dict(pipe=('Old well', 'navy'), was=('The ground was here', 'red'), sand=('Sand full of water', 'blue'), clay=('Soft clay', 'or'), help=('Water carries too', 'blue'), sq=('Squeezed', 'red'), ten=('More than 10 cm a year', 'red'), brk=('Broken pipe', 'red'), crk=('Cracks', 'red'), sl=('Sea level', 'blue'), back=('Barely moves', 'or'), tok=('Tokyo', 'gr'), px=('Time', 'a'), py=('Sinking', 'a'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 19); s.shot('B', (0, 0, -1.9), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (6.4 if y > 0 else 2, ZB)], 34, 1000)
    t = s.say("This pipe didn't rise. | The city around it sank.", .5); s.ev(s0=.6, was=s.cut(1) + .5); t = max(t, 4.1); s.head('', 'Why are some<br>cities sinking?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Below the city', 'Sand, clay and water', c - .3); t = s.say("Under many cities lies sand full of water, | between layers of soft clay. | The water helps carry the weight.", c - .1); s.ev(full=s.cut(0) + .5, clay=s.cut(1) - .1, help=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('The cause', 'We pump it out', t + .4); t = s.say("Pump the water out, | and the soil has to carry more. | The clay layers squeeze together, | and the ground goes down.", t + .45); s.ev(pump=s.cut(0) + .1, more=s.cut(1), sq=s.cut(2) - .3); s.heads[-1][3] = t + .3
    s.head('How fast?', 'Centimeters a year', t + .4); t = s.say("In some cities, | by more than ten centimeters a year.", t + .45); s.ev(ten=s.cut(1) - .2); s.heads[-1][3] = t + .4
    s.head('Never even', 'Things break', t + .5); t = s.say("And never evenly. | Pipes break, walls crack, | and the sea stands higher than the street.", t + .55); s.ev(brk=s.cut(1) - .1, crk=s.cut(1) + .8, sea=s.cut(2) - .1); s.heads[-1][3] = t + .4
    s.head('No way back', 'It stays down', t + .5); t = s.say("Even when the water comes back, | most of the clay never swells up again.", t + .55); s.ev(ret=s.cut(0) + .2, back=s.cut(1)); s.heads[-1][3] = t + .4
    s.head('The cure', 'Pump less', t + .5); t = s.say("So the only real cure | is to pump less. | Tokyo did, | and the sinking almost stopped.", t + .55); s.ev(cure=s.cut(0), tok=s.cut(2) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'Not too heavy.<br>Too empty.', c - .3); t = s.say("The city isn't too heavy. | The ground is too empty.", c - .25, False); s.end = t + 1.8
    s.sound('rumble', s.E['s0'], 3.0, .26); s.sound('water', s.E['pump'], 4.5, -38); s.sound('rumble', s.E['sq'], 3.6, .24); s.sound('water', s.E['brk'] + .1, 3.0, -34); s.sound('rumble', s.E['crk'], .8, .3, 5); s.sound('water', s.E['ret'], 2.6, -40)
    for k in ('was', 'full', 'clay', 'help', 'sq', 'ten', 'brk', 'crk', 'sea', 'back', 'tok'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + 1.
def settle(t): return SMAX * (ez(t, E['s0'], 2.9) * (1 - ez(t, E['rew'], .9)) if hk(t) else (.66 * ez(t, E['sq'], 3.4) + .34 * ez(t, E['ten'] - .3, 3.0)) * (1 - .07 * ez(t, E['back'] - .3, 1.4)))
def pumping(t): return 0. if hk(t) else ez(t, E['pump'], .8) * (1 - ez(t, E['ret'] - .4, .6))
def full(t): return (1 - .8 * ez(t, E['s0'], 2.4) * (1 - ez(t, E['rew'], .7))) if hk(t) else 1 - .82 * ez(t, E['pump'] + .2, 3.6) * (1 - .9 * ez(t, E['ret'], 1.6))
def layer(k, y, t): return Z[k] + .13 * np.sin(np.asarray(y) * .55 + k) - SH[k] * settle(t) * bowl(y)
def top(y, t): return p0(y) - settle(t) * bowl(y)


def build():
    global sec, sea, B_, wall, well, wkr, car, pp, plants, gst, lampo
    ys = grid(YL, -9.4, -7.75, (-7.6,), YH, step=.38); tm = lambda x, y: np.where(y < -7.6, 2, np.where((y > -2.0) & (y < .4), 1, np.where(((y > -2.5) & (y < .9)) | (y < -6.6), 3, 0))); sec = Sec('ground', ys, crv(0., ys), [C['topsoil'], C['soil'], C['clay2'], C['sand'], C['clay2'], C['sand'], C['rock']], [C['grass'], C['asph'], C['sand2'], C['pav']], tm, W=W, amp=0., seed=5, step=.7)
    y = np.linspace(YL + .004, -7.62, 22); sea = Water('sea', y, p0(y) - 2.2, W, level=SL); B_ = []
    for o, x, y, sy in ((tower('b1', 4.2, 3.4, 4.6, 'terra', 3, 3, 2, shop=True), -3.0, -4.6, 3.4), (tower('b2', 4.4, 3.4, 6.6, 'sky', 5, 3, 3, hut=False), -3.6, 6.5, 3.4), (house('b3', 3.4, 3.0, 2.4, 'cream', 'roof'), -3.0, 10.0, 3.0), (tower('b4', 3.8, 4.0, 5.4, 'cream', 4, 2, 3, hut=False), -9.8, 2.2, 4.), (house('b5', 3.4, 3.2, 2.5, 'sage', 'slate'), -9.6, -4.8, 3.2)): o['x'], o['y'], o['sy'] = x, y, sy; B_.append(o)
    wall = B().box((-W / 2, 0, .5), (W - .02, .42, 1), C['conc']).build('wall'); b = B(); b.cyl((0, 0, -8.6), (0, 0, .75), .30, C['yellow'], 24); b.cyl((0, 0, .75), (0, 0, .92), .46, C['navy'], 24); b.cyl((0, 0, .9), (0, 0, 1.35), .24, C['blue'], 20); b.cyl((0, 0, 1.12), (0, 1.0, 1.12), .15, C['blue'], 16); b.cyl((0, 1.0, 1.12), (0, 1.0, .86), .15, C['blue'], 16); [b.cyl((.0, -.34 * math.cos(q), 1.55 + .34 * math.sin(q)), (.0, -.34 * math.cos(q + .7), 1.55 + .34 * math.sin(q + .7)), .05, C['red'], 8) for q in np.arange(9) * .7]; b.cyl((0, 0, 1.3), (0, 0, 1.6), .06, C['navy'], 8); well = b.build('well'); well.location = (.06, WY, 0)
    wkr = worker('wk', 1); car = toycar('c1', '#e8452f'); pp = [rod(f'pp{i}', .13, C['blue'], 14) for i in range(2)]; plants = [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-1.0, 3.9, 's', .8), (-7.0, 9.4, 'a', .62), (-6.6, 3.8, 'a', .55), (-1.2, 8.4, 'b', .42), (-11.2, 6.6, 'f', .7), (-6.4, -5.2, 'a', .55))]
    for o in plants: o['x'], o['y'] = o.location.x, o.location.y
    gst = stones(20, YL + .3, YH - .3, ZB + .3, Z[4] - .25, lambda y, z: abs(y - WY) > .6, None, (.16, .42), .9)


def crv(t, ys): T = top(ys, t) if t > .5 else p0(ys); L = [layer(k, ys, max(t, .5)) for k in range(5)]; return [T, T - .26, *[np.minimum(T - .3 - .002 * k, q) for k, q in enumerate(L)], np.full(len(ys), ZB)]


def pose(t):
    ys = sec.ys; s = settle(t)
    if round(s, 4) != getattr(sec, 'key', None): sec.key = round(s, 4); sec.set(crv(t, ys))
    sl = lambda y: (float(top(y + .5, t)) - float(top(y - .5, t)))
    for o in B_: y = o['y']; a = (float(top(y + o['sy'] / 2, t)) - float(top(y - o['sy'] / 2, t))) / o['sy'] * 1.1; o.location = (o['x'], y, min(float(top(y - o['sy'] / 2, t)), float(top(y + o['sy'] / 2, t))) - .02 + abs(a) * o['sy'] * .3); o.rotation_euler.x = a
    for o in plants: o.location.z = float(top(o['y'], t))
    z0 = float(top(YW, t)); zt = .72 + z0 + (1.05 * ez(t, E['sea'], 1.0) if not hk(t) else 0.); wall.location = (0, YW, z0 - 1.0); wall.scale.z = zt - z0 + 1.0; yk = WY + 1.9; wkr.location = (-.8, yk, float(top(yk, t))); wkr.rotation_euler.z = 2.6
    u = (-15.6 + 1.9 * t + 4 * W) % W - W; drive(car, u, -.8, float(top(-.8, t)) + .02, W, 0, 1., 2.4)
    bk = 0. if hk(t) else ez(t, E['brk'], .4); f = lambda y: float(top(y, t)) + PZ; x = .07
    bar(pp[0], (x, -6.6, f(-6.6)), (x, YBR, f(YBR) - .20 * bk)); bar(pp[1], (x, YBR + .10 * bk, f(YBR) + .22 * bk), (x, 11.3, f(11.3)))


def overlay(p):
    t = p.t; s = settle(t); F = full(t); y = np.linspace(YL + .02, YH, 80); a = max(.55, fade(t, E['full'] - .4, 1e9, .5))
    for k in (1, 3): [p.poly(np.vstack([p.S(q, layer(k, q, t)), p.S(q[::-1], layer(k + 1, q[::-1], t))]), (.13, .47, .83), .52 * F * a, None, 5, 1.) for q in (np.linspace(YL + .02, WY - .38, 50), np.linspace(WY + .27, YH, 50))]
    g = lambda q: float(top(q, t)); f = fade(t, E['was'], E['rew'] + .2); f > 0 and (p.line(p.px([(.1, WY - 2.8, 0), (.1, WY + 2.8, 0)]), RED, 6, f, (14, 10), 0), p.label('was', (.1, WY + 2.3, 0), p.px([(.1, WY + 6.0, 5.6)])[0], f, E['was']), p.arrow(*p.px([(.1, WY - 1.5, -.05), (.1, WY - 1.5, g(WY - 1.5) + .1)]), RED, 18, f))
    p.tg('sand', (-5.2, -4.0), E['full'], E['pump'] + .4); p.tg('sand', (-5.2, -7.5), E['full'] + .1, E['pump'] + .4); p.tg('clay', (7.7, -2.2), E['clay'], E['sq']); p.tg('clay', (7.7, -5.8), E['clay'] + .1, E['sq']); [p.ar((q, -4.4), (q, -3.4), E['help'], E['pump'] + .5, BLUE, 22) for q in (-.2, 4.0, 5.6, 7.2)]; p.tg('help', (.6, -2.15), E['help'] + .1, E['pump'] + .4)
    f = pumping(t)                                                             # water runs to the well and out of it
    if f > .02:
        for k in (1, 3):
            for i, (r, d) in enumerate(((-1, .30), (-1, .70), (1, .30), (1, .70))): v = np.array([r * 8.6, r * 4.5, r * .4]) + WY; m = lambda q: mix(layer(k, q, t), layer(k + 1, q, t), d); p.stream(p.S(v, m(v)), 6, .26, 50, 7, (.86, .95, 1.), f, .3 * i)
        p.stream(p.S([WY, WY], [-7.8, .8], .5), 7, .55, 56, 9, (.55, .80, 1.), f); p.stream(p.S([WY + 1.0, WY + 1.12, WY + 1.2], [.82, .0, g(WY + 1.2) + .1], .2), 3, 1.1, 44, 10, (.25, .62, .93), f)
    for k in (0, 2):                                                          # clay layers squeezed from both sides
        for q in (-4.6, -1.8, 5.8, 8.6): A, B = float(layer(k, q, t)), float(layer(k + 1, q, t)); p.ar((q, A + .62), (q, A - .10), E['sq'] + .1, E['brk'], RED, 17); p.ar((q, B - .62), (q, B + .10), E['sq'] + .1, E['brk'], RED, 17)
        p.tg('sq', (-3.2, float(layer(k, -3.2, t) + layer(k + 1, -3.2, t)) / 2), E['sq'] + .4, E['brk'])
    f = fade(t, E['sq'] - .6, E['brk'] + .1, .35, .3); xy = (846, 560); swell(p, xy, 150, f, .85 * (1 - ez(t, E['sq'], 2.6)), p.S(5.6, float(layer(2, 5.6, t)) - .7)[0]); v = fade(t, E['sq'], E['ten'] + .1); [p.arrow((xy[0], xy[1] + q * 206), (xy[0], xy[1] + q * 104), RED, 20, v) for q in (-1, 1)]
    p.tag('ten', (330, 500), fade(t, E['ten'], E['brk'] + .1), E['ten']); k = f_ = fade(t, E['brk'] + .2, E['ret'] + .3, .2, .5); r = np.random.default_rng(4); zb = g(YBR) + PZ
    for i in range(26): v = (t * 1.1 + r.uniform()) % 1; q, h = r.uniform(-1, 1), r.uniform(.6, 1.1); k > 0 and p.dot(p.S(YBR + q * .9 * v, zb + h * 4 * v * (1 - v) * 1.7)[0], r.uniform(5, 9), (.25, .62, .93), k * min(1, v * 8, (1 - v) * 5), 2)
    p.lab('brk', (.1, YBR, zb), (6.8, -3.4), E['brk'] + .2, E['ret'] + .1); k = 0. if hk(t) else ez(t, E['crk'], .9); f = fade(t, E['crk'], E['end'] + .6)
    if k > 0:
        for (yb, xf, h, a_) in ((-4.6, -.88, 4.6, .5), (6.5, -1.38, 6.6, -.4)): o = lambda u, z: p.px([(xf, yb + u, g(yb) + z)])[0]; p.crack([o(a_ * 3 * u - a_, mix(1.0, h * .82, v)) for u, v in ((0, 0), (.22, .18), (.38, .47), (.55, .52), (.78, .86), (1, 1))], k, f, RED, 7)
    p.tg('crk', (-4.6, 6.0), E['crk'] + .3, E['ret']); f = fade(t, E['sea'], E['ret'] + .2, .4, .3); p.line(p.S([YW + .3, YH], [SL, SL], .3), BLUE, 6, f, (16, 11), 0); p.tg('sl', (8.6, .6), E['sea'] + .3, E['ret'] + .1)
    p.tg('back', (-5.2, -2.4), E['back'], E['cure'] + .1); [p.ar((q, -3.0 - .5), (q, -3.0 + .5), E['ret'] + .3, E['cure'], BLUE, 20) for q in (-1.0, 4.6, 8.4)]
    f = fade(t, E['cure'], E['end'], .4, .3)
    if f > 0: G = p.plot(330, 410, 420, 330, f, 'px', 'py'); T1 = E['tok'] + 2.2; u = np.linspace(0, c01((t - E['cure'] - .1) / (T1 - E['cure'] - .1)), 80); q = np.where(u < .5, .92 - 1.25 * u, .92 - .625 - .20 * (1 - np.exp(-(u - .5) / .12))); p.line(G(u, q), RED if u[-1] < .5 else GR, 9, f, None, 0); m = u <= .5; p.line(G(u[m], q[m]), RED, 9, f, None, 0) if m.sum() > 1 else None; p.tag('tok', (622, 560), f * fade(t, E['tok'], 1e9), E['tok'])
