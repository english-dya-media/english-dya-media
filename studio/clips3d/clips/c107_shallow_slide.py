"""Shallow landslide: thin soil on smooth rock, rain fills it from below, it loses its grip, turns into mud; ditch, nails and net."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['mudd'] = flat('c_mudd', '#8a6243', .9, .20, 1.4)
else: from ov import *
FILE = '107_skin_of_the_hill'; SEED = 107; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -4.6; HS = 1.15; A0, B0 = -6.6, 1.4
def rock(y): y = np.asarray(y, float); return np.interp(y, [-11.1, -8.6, 3.6, 5.4, 11.1], [8.3, 7.6, .35, -.35, -.55])
def surf0(y): return rock(y) + HS + np.where(np.asarray(y, float) > 5, 0., 0.)
LABELS = dict(soil=('1 to 2 m of soil', ''), rockk=('Smooth rock', 'navy'), stop=('The rock stops the water', 'navy'), fill=('It fills up from below', 'blue'), heavy=('Heavy', 'red'), lift=('Water lifts it', 'blue'), grip=('No more grip', 'red'), mud=('Fast mud', 'red'), ditch=('A ditch at the top', 'blue'), nail=('Nails and a net', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.2, 2.2, 18.6), (-2.6, 4.6, 9.6), top=[(-3, -10, 11.4), (-8, -10, 11.6)], cy=1080, el=20)
    t = hook(s, "It rained for two days. | Then, in one night, | the skin of this hill slipped off.", 'When the skin<br>of the hill slips')
    t = beat(s, t, 'What is the skin?', 'Soil on smooth rock', "On many hills, there's only a thin layer of soil, | lying on smooth rock. | Like a blanket on a slide.", 'C', soil=(0, .5), rockk=(1, 0)); t = max(t, s.E['rockk'] + 2.2)
    t = beat(s, t, 'When it rains', 'The water has no way out', "The rain goes into the soil. | But the rock stops it. | So the soil fills up with water, from below.", rain=(0, -.2), stop=(1, 0), fill=(2, 0)); t = max(t, s.E['fill'] + 2.4)
    t = beat(s, t, 'And then', 'It loses its grip', "The soil gets heavy, and the water lifts it a little. | It presses less and less on the rock, | until it can't hold on anymore.", heavy=(0, .1), lift=(0, 1.6), grip=(2, 0), slip=(2, .5)); t = max(t, s.E['slip'] + 1.4)
    t = beat(s, t, 'On the way down', 'Soil turns into mud', "On its way down, it breaks up, and turns into fast mud. | It can reach a house within seconds.", 'B', mud=(0, .2)); t = max(t, s.E['mud'] + 4.4)
    t = beat(s, t, 'What helps', 'Drain it, hold it', "A ditch at the top keeps the water out. | And steel nails with a strong net | hold the soil on the rock.", ditch=(0, 0), nail=(1, 0)); t = max(t, s.E['nail'] + 2.8)
    close(s, t, "The mountain didn't move. | Only its top meter did.", 'One meter of soil<br>is enough')
    pops(s, 'soil rockk stop fill heavy lift grip mud ditch nail'); s.sound('rain', .2, 3.6, .30); s.sound('rain', s.E['rain'], 5.6, .32); s.sound('rumble', s.E['slip'], 3.8, .80); s.sound('water', s.E['mud'], 3.0, .30); s.sound('drill', s.E['nail'], 1.6, .26)


def slip():
    if HK(1.): return 1 - Z('rew', .9)
    if not ON('slip'): return 0.
    u = c01((NOW[0] - T_('slip')) / 3.4); q = u ** 1.7 * (1.6 - .6 * u); return q * (1 - (Z('ditch-1.3', .8) if ON('ditch-1.3') else 0.))
def wet(): return 0. if HK() or not ON('fill-.4') or ON('ditch-1.0') else .82 * Z('fill-.4', 2.6)
def sect(y, x):
    """Height of the ground for all grid points."""
    q = slip(); y = np.asarray(y, float); w = 1 - sms(7.4, 9.0, -np.asarray(x, float)); a, b = A0 + 9.6 * q, B0 + .4 + 7.2 * q; h = HS * (B0 - A0) / (b - a) * (1 + .5 * q); e = .10 + 1.0 * q; m = h * np.clip((y - a) / e, 0, 1) * (1 - sms(b - mix(2.8, 1.3, q), b, y)) * (1 + .16 * q * np.sin(y * 4.1 + x * 2.3) * np.sin(x * 1.7)); m = np.maximum(m, 0); s0 = surf0(y); zone = (y > A0) * (1 - sms(B0 - 2.4, B0 + .4, y)); g = c01(q * 60)
    return s0 - g * w * (zone * HS * .97 - m) if q > 0 else s0 + 0 * y


def build():
    global G, hs, car, nl, net, ppl, pl, dt
    ys = np.unique(np.concatenate([grid(YL, (A0,), (B0,), YH, step=.45), np.arange(-9.2, 10.2, .22)])); xs = np.unique(np.concatenate([np.arange(0, 9.6, .45), grid(9.6, W, step=.6)])); G = Ground(ys, W, [rock, lambda y: rock(y) - 3.2], ['soil', 'rock', 'slate'], ZB, surf=lambda y: surf0(y) + 3., skin=0., tops=['grass', 'rock', 'mudd', 'asph'], topm=None, xs=xs); G.stones(26, lambda y, z: z > rock(y) - .3, (.12, .34), z1=-4.2)
    hs = house('hs', 3.4, 3.0, 2.0, 'cream', 'roof'); hs.location = (-2.6, 9.0, float(surf0(9.))); car = toycar('car', '#2f7fc4'); ppl = people(2); pl = G.plants('a -10.6 -9.8 .9, f -1.6 -9.9 .8, f -4.6 -9.4 .9, s -1.2 -4.6 .9, t -3.4 -2.4 .9, s -5.6 -5.0 1.0, a -4.4 .2 .7, t -2.0 -.6 .8, s -6.6 -1.2 1.0, f -10.8 -5.4 .9, a -11.0 -1.4 .9, f -10.4 2.4 .8, s -8.6 9.8 .9', surf0); [o.__setitem__('y0', float(o.location.y)) for o in pl]; [o.__setitem__('s0', float(o.scale.x)) for o in pl]
    th = math.atan2(float(rock(-6) - rock(0)), 6.); nl = []
    for i, y in enumerate(np.linspace(-5.9, .7, 5)):
        for k in range(6): b = B(); d = (-math.sin(th), -math.cos(th)); b.cyl((0, 0, .10), (0, 2.3 * d[0], 2.3 * d[1]), .055, M['steel'], 8).box((0, 0, .06), (.42, .42, .07), M['steel']); o = b.build('nl'); o.location = (.06 - 1.5 * k if k == 0 else -1.5 * k, float(y), float(surf0(y))); o['d'] = .10 * i + .04 * k; nl.append(o)
    b = B(); yy = np.linspace(-6.4, 1.2, 17); [b.cyl((x, u, float(surf0(u)) + .07), (x, v, float(surf0(v)) + .07), .022, M['galv'], 5) for x in np.arange(-.05, -8.4, -.42) for u, v in ((yy[0], yy[-1]),)]; [b.cyl((-.02, u, float(surf0(u)) + .07), (-8.4, u, float(surf0(u)) + .07), .022, M['galv'], 5) for u in yy]; net = b.build('net'); dt = slab('dt', -8.0, -7.45, float(surf0(-7.7)) - .42, float(surf0(-7.7)) - .16, 'water', .01, -W + .1)


def pose(t):
    q = slip(); d = Z('ditch-.1', .7) if ON('ditch-.1') and not HK() else 0.; Z_ = sect(G.Y, G.X); Z_ = Z_ - d * .62 * ((G.Y > -8.02) & (G.Y < -7.42)); T = Z_[0]; mv = q > .003; a, b = A0 + 9.6 * q, B0 + 7.6 * q
    G.cut(T, dz=Z_ - T[None], key=(round(q, 4), round(d, 2)), topm=lambda x, y: np.where(mv & (x > -8.2) & (y > A0) & (y < max(B0, a)) & (y < a + .2), 1, np.where(mv & (x > -8.2) & (y > a) & (y < b), 2 if q > .12 else 0, np.where((y > 5.6) & (y < 7.0), 3, 0))))
    for o in pl:
        y0 = o['y0']; in_ = A0 < y0 < B0 and o.location.x > -8.0
        if in_ and mv: u = (y0 - A0) / (B0 - A0); y = a + (b - a) * u; o.location.y = y; o.location.z = float(sect(y, o.location.x)) - .15; o.rotation_euler.x = -1.3 * c01(q * 2.2) * (1 if u > .5 else -1); grow(o, o['s0'] * (1 - .35 * q))
        elif in_: o.location.y = y0; o.location.z = float(surf0(y0)); o.rotation_euler.x = 0; grow(o, o['s0'])
    car.location = (-5.4, 6.3 + .9 * q * 0, float(surf0(6.3)) + .02 + .55 * c01(q * 4 - 2.6)); car.rotation_euler = (.24 * c01(q * 4 - 2.6), .12 * c01(q * 4 - 2.6), math.pi); hs.rotation_euler.x = -.05 * c01(q * 6 - 5)
    n = 0. if HK() or not ON('nail-.2') else 1.
    for o in nl: grow(o, Z(f'nail+{o["d"]:.2f}', .5) if n and ON(f'nail+{o["d"]:.2f}') else 0.)
    vis(net, n and ON('nail+.9')); net.location.z = .5 * (1 - Z('nail+.9', .5)) if n else 0.; vis(dt, d > .6); put(ppl[0], -1.0, 7.9, float(surf0(7.9)) + (.0 if q < .5 else 9), 1.2, 1. if q < .3 else 0.); put(ppl[1], -1.4, -8.6, float(surf0(-8.6)), .4, 1. if ON('ditch-.4') else 0.)


def overlay(p):
    t = p.t; X = .03; w = wet(); q = slip(); f = (FD('rain-.2', 'mud+1.0') if not HK() else 1 - Z('rew', .4)); r = np.random.default_rng(2)
    if f > 0: [p.line(p.S([v, v - .05], [z, z + .45], .0), BLUE, 4, .7 * f, None, 0) for v, u in zip(r.uniform(YL, YH, 80), r.uniform(0, 1, 80)) for z in [float(surf0(v)) + 8.5 * (1 - (u + t * 1.5) % 1)] if z < 11.5]
    if w > .02 and q < .02: y = np.linspace(YL + .02, 5.4, 60); h = HS * w * np.clip((y + 11.5) / 3, .3, 1); p.poly(np.concatenate([p.S(y, rock(y) + h, X), p.S(y[::-1], rock(y[::-1]), X)]), (.16, .50, .88), .55, None, 0, 1.); p.line(p.S(y, rock(y) + h, X), BLUE, 5, 1., None, 3)
    p.lab('soil', (X, -3.6, float(rock(-3.6)) + .6), (-1.4, 7.8), 'soil', 'stop-.1'); p.tg('rockk', (-3.6, 2.6), 'rockk', 'stop-.1'); f = FD('stop', 'heavy-.8')
    if f > 0: [p.flow(p.S([y, y + .1, y + 1.2, y + 2.4], [float(surf0(y)) + .1, float(rock(y)) + .2, float(rock(y + 1.2)) + .16, float(rock(y + 2.4)) + .16], X), 9, .32, 8, BLUE, f * (1 - w * .6), ph=.3 * i) for i, y in enumerate((-6.4, -4.4, -2.4, -.4))]
    p.tg('stop', (-3.4, 2.6), 'stop', 'fill+.2'); p.tg('fill', (-3.4, 2.6), 'fill+.3', 'heavy-.6'); [p.ar((y, float(surf0(y)) + 1.5), (y, float(surf0(y)) + .15), 'heavy', 'grip', RED, 17, X) for y in (-5.2, -3.0, -.8)]; p.tg('heavy', (-.4, 6.6), 'heavy', 'lift+.1'); [p.ar((y - .55, float(rock(y)) - 1.0), (y + .0, float(rock(y)) + .05), 'lift', 'slip', BLUE, 15, X) for y in (-5.0, -2.8, -.6)]
    p.tg('lift', (-3.4, 2.3), 'lift+.2', 'grip'); p.tg('grip', (-3.4, 2.3), 'grip+.1', 'mud-.5'); f = FD('grip', 'mud-.4')
    if f > 0: y = np.linspace(A0, B0, 30); p.line(p.S(y, rock(y) + .02, X), RED, 13, f, None, 4)
    p.tg('mud', (1.6, 5.6), 'mud', 'ditch-1.2'); f = FD('mud', 'mud+2.6')
    if f > 0: p.arrow(p.S(-2.6, 5.9, X)[0], p.S(2.2, 3.1, X)[0], RED, 24, f)
    f = FD('ditch+.2', 'end+.5')
    if f > 0: a, b = p.px([(-.2, -7.7, float(surf0(-7.7)) - .1), (-11.8, -7.7, float(surf0(-7.7)) - .1)]); p.flow(np.array([b, mix(b, a, .5), a]), 12, .30, 7, WH, f)
    p.lab('ditch', (-.2, -7.7, float(surf0(-7.7)) - .1), (-4.4, 10.2), 'ditch+.2', 'end+.3'); p.tg('nail', (-3.6, 2.4), 'nail+.6', 'end+.3')
