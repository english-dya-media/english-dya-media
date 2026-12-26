"""Soil bioengineering: rain erosion on bare soil, leaves, roots, suction, brush layers of living branches, limit of the root depth."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['root'] = flat('c_root', '#e6cfa6', .8, .06, 2.); C['twig'] = flat('c_twig', '#8a5a34', .9, .10, 2.); C['bare'] = flat('c_bare', '#b98a5c', .95, .14, 1.2)
else: from ov import *
FILE = '96_plants_hold_a_slope'; SEED = 96; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 12.4, -7.2; TOE, CREST, HH = -5.4, 4.6, 5.6
def surf(y): u = np.clip((np.asarray(y, float) - TOE) / (CREST - TOE), 0, 1); return HH * (.86 * u + .14 * u * u * (3 - 2 * u))
def slp(y): return math.atan(float(surf(y + .05) - surf(y - .05)) / .1)
LABELS = dict(wash=('Soil washes away', 'red'), chan=('Small channels', 'red'), leaf=('Leaves catch the drops', 'gr'), slow=('Grass slows the water', 'gr'), roots=('Roots hold it together', 'or'), drink=('And they drink', 'blue'), brush=('Living branches', 'gr'), spring=('In spring, they grow', 'gr'), deep=('A deep slide', 'red'), lim=('1 to 2 meters', 'navy'), help=('Drains or anchors', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.4, .2, 15.6, -13, 8), (.3, 1.2, 9.0, -13, 8), top=[(-4, 7, 8.6), (-9, 7, 9.4)], cy=1080, az=-34)
    t = hook(s, "No steel, no concrete. | This slope is held by plants. | Can that really work?", 'Can plants<br>hold a slope?')
    t = beat(s, t, 'Bare soil', 'The rain takes it away', "Bare soil has no protection. | Every raindrop knocks grains loose, | and soon, small channels cut into the slope.", 'B', rain=(0, .2), wash=(1, 0), chan=(2, 0)); t = max(t, s.E['chan'] + 2.0)
    t = beat(s, t, 'What leaves do', 'They catch the rain', "Leaves catch the drops. | Grass slows the water down, | and the soil stays where it is.", 'C', leaf=(0, 0), slow=(1, 0)); t = max(t, s.E['slow'] + 2.0)
    t = beat(s, t, 'What roots do', 'They sew the soil together', "Below, thousands of thin roots sew the soil together. | And they drink. | Drier soil is stronger.", roots=(0, .2), drink=(1, 0)); t = max(t, s.E['drink'] + 2.2)
    t = beat(s, t, 'Builders help', 'They plant living branches', "Builders use that. | They lay living branches into the slope, layer by layer. | In spring, they grow roots of their own.", 'B', brush=(1, 0), spring=(2, 0)); t = max(t, s.E['spring'] + 2.6)
    t = beat(s, t, 'The limit', 'One or two meters', "But roots only reach one or two meters down. | A deep slide passes right below them. | There, you need drains, or anchors.", lim=(0, .4), deep=(1, 0), help=(2, .3)); t = max(t, s.E['help'] + 1.8)
    close(s, t, "Plants can't stop a mountain. | But they hold on to the first handful of soil.", 'They hold the<br>first handful')
    pops(s, 'wash chan leaf slow roots drink brush spring deep lim help'); s.sound('rain', s.E['rain'] - .2, 6.0, .34); s.sound('rain', s.E['leaf'] - .3, 4.2, .22); s.sound('rumble', s.E['deep'], 1.6, .34)


def green():                                                                          # 1 = planted, 0 = bare
    if HK(.0): return 1.
    if HK(.9): return 1 - Z('rew', .7)
    if ON('brush-.7'): return max(1 - Z('brush-.7', .5), Z('spring+.3', 2.0) if ON('spring+.3') else 0.)
    return Z('leaf-.9', 1.0) if ON('leaf-.9') else 0.
def rutt(): return Z('chan-.5', 2.2) * (1 - (Z('leaf-1.0', .8) if ON('leaf-1.0') else 0.)) if ON('chan-.5') and not HK() else 0.
def grow_(): return 1. if HK(.0) else (1 - Z('rew', .6) if HK(.9) else (.62 * Z('roots-.1', 1.6) * (1 - Z('brush-.7', .5)) if ON('roots-.1') else 0.) + (.9 * Z('spring', 2.0) if ON('spring') else 0.))
BR = [-3.7, -2.0, -.3, 1.4, 3.1]


def build():
    global G, pl, tuf, rts, brs, ppl, shoots
    ys = grid(YL, (TOE,), (CREST,), YH, step=.22); xs = np.unique(np.concatenate([np.arange(0, W, .28), [W]])); G = Ground(ys, W, [lambda y: surf(y) - 2.7 + .1 * np.sin(y), lambda y: .55 * surf(y) - 5.2 + .1 * np.sin(y * .7)], ['soil', 'soil2', 'rock'], ZB, surf=surf, skin=.0, tops=['grass', 'bare'], topm=None, xs=xs); G.stones(26, lambda y, z: z > surf(y) - 1.9, (.10, .30), z1=-1.9)
    pl = G.plants('t -.9 -4.2 .72, s -2.6 -3.0 .9, t -.8 -1.4 .85, s -4.6 -1.8 1.0, t -2.2 -.2 .9, s -.9 1.0 .85, t -6.6 -.4 1.0, s -3.4 1.6 1.0, t -1.2 2.7 .9, s -7.6 2.0 1.1, t -5.2 3.2 1.0, s -9.4 -2.6 1.1, t -10.6 1.2 1.1, a -2.6 6.4 1.0, a -8.6 6.0 1.2, f -5.6 8.4 1.1, b -11.0 7.8 1.0'); [o.__setitem__('s0', float(o.scale.x)) for o in pl]
    r = np.random.default_rng(3); b = B(); tf = []
    for k in range(3):
        b = B(); [b.cyl((r.uniform(-.09, .09), r.uniform(-.09, .09), 0), (r.uniform(-.24, .24), r.uniform(-.24, .24), r.uniform(.22, .40)), .022, C['grass'], 5, .004) for _ in range(15)]; tf.append(b.mesh(f'tf{k}'))
    tuf = []
    for i in range(330): y = float(r.uniform(TOE - .4, CREST + .4)); x = float(-r.uniform(.02, 1.) ** 1.6 * 11.8 - .05); o = add('tf', tf[i % 3]); o.location = (x, y, float(surf(y)) - .02); o.rotation_euler = (slp(y) * .6, 0, r.uniform(0, 6)); o['s0'] = float(r.uniform(.7, 1.25)); tuf.append(o)
    rts = []
    for y0, L in [(q, 1.0) for q in np.arange(-4.7, 4.4, .62)] + [(6.4, 1.7)]:
        o = B(); th = slp(y0)
        for j in range(6): a = math.radians(-90 + r.uniform(-62, 62)); P = [np.array([0., 0.])]; [P.append(P[-1] + .30 * L * np.array([math.cos(a + e), math.sin(a + e)])) for e in r.uniform(-.55, .55, 4)]; [o.cyl((.0, *P[i]), (.0, *P[i + 1]), .040 * L * (1 - .2 * i), C['root'], 6, .040 * L * (1 - .2 * (i + 1))) for i in range(4)]
        q = o.build('rt'); q.location = (.03, y0, float(surf(y0)) - .03); q['i'] = len(rts); rts.append(q)
    brs = []; shoots = []
    for i, y in enumerate(BR):
        o = B(); [o.cyl((-.10 - .26 * k + r.uniform(-.06, .06), -.42, .06), (-.10 - .26 * k + r.uniform(-.06, .06), 1.75, -.30 + r.uniform(-.05, .05)), .045, C['twig'], 7, .03) for k in range(44)]; q = o.build(f'br{i}'); q.location = (.05, y, float(surf(y))); brs.append(q)
        o = B(); [o.ball((-.1 - .52 * k + r.uniform(-.1, .1), -.50 + r.uniform(-.08, .08), .20 + r.uniform(-.05, .08)), (.24, .22, .22), C['grass' if k % 2 else 'sage'] if 'sage' in C else C['grass'], 10, 7) for k in range(22)]; q = o.build(f'sh{i}'); q.location = (0, y, float(surf(y))); shoots.append(q)
        o = B(); [o.cyl((.0, .1 + .28 * k, -.02 - .05 * k), (.0, .1 + .28 * k + r.uniform(-.16, .16), -.50 - r.uniform(0, .45)), .026, C['root'], 6, .008) for k in range(6)]; q = o.build(f'bt{i}'); q.location = (.06, y, float(surf(y))); q['i'] = i; q['bt'] = 1; rts.append(q)
    ppl = people(3)


def pose(t):
    g, u, k = green(), rutt(), grow_(); X, Y = G.X, G.Y; m = np.clip((Y - TOE) / 1.2, 0, 1) * np.clip((CREST + .3 - Y) / 1.2, 0, 1); ph = X * 3.6 + .55 * np.sin(Y * 1.1 + X * .4) + .3 * np.sin(Y * 2.3); dz = -.62 * u * m * np.clip(np.sin(ph), 0, 1) ** 1.6 * (.75 + .25 * np.sin(X * 1.3 + 2)); dz = dz - dz[0][None] * 0; T = surf(G.y_) + dz[0]
    G.cut(T, dz=dz - dz[0][None], key=(round(u, 3), g > .5), topm=(lambda x, y: np.where((y > TOE) & (y < CREST + .2), 0 if g > .5 else 1, 0)))
    for o in pl: grow(o, o['s0'] * (g if TOE - .2 < o.location.y < CREST + .3 else 1.))
    for o in tuf: grow(o, o['s0'] * g)
    for o in rts: b = 'bt' in o.keys(); q = (1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (Z(f'spring+{.12 * o["i"]:.2f}', 1.1) if ON('spring') else 0.))) if b else k; grow(o, q)
    for i, (o, h) in enumerate(zip(brs, shoots)): a = f'brush+{.35 * i:.2f}'; q = 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (Z(a, .55) if ON(a) else 0.)); vis(o, q > .02); o.location.x = .05 + 2.2 * (1 - q) * 0; o.location.y = BR[i] - 1.9 * (1 - q); o.location.z = float(surf(BR[i])) + .25 * (1 - q); s_ = 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (Z(f'spring+{.12 * i:.2f}', .9) if ON('spring') else 0.)); grow(h, s_)
    on = ON('brush-.4', 'end') and not HK(); put(ppl[0], -1.8, -6.6, 0, 1.4, 1.); put(ppl[1], -4.2, 5.6, float(surf(5.6)), -.6, 1.); put(ppl[2], -2.6, -6.9, 0, .8, 1. if on else 0)


def overlay(p):
    t = p.t; X = .08; f = FD('rain-.2', 'roots-.8'); a = math.atan(HH / (CREST - TOE))
    if f > 0: r = np.random.default_rng(2); [p.line(p.S([y, y - .05], [z, z + .45], .0), BLUE, 4, .7 * f, None, 0) for y, q in zip(r.uniform(YL, YH, 80), r.uniform(0, 1, 80)) for z in [float(surf(y)) + 7.5 * (1 - (q + t * 1.5) % 1)] if z < 8.2]
    f = FD('wash', 'leaf-1.0')
    if f > 0: v = np.linspace(CREST - .3, TOE - 1.6, 24); [p.flow(p.S(v, surf(v) + .10 + .07 * k, X), 16, .24, 9, (.58, .36, .20), f, ph=.4 * k) for k in range(2)]
    p.tg('wash', (-4.6, 3.6), 'wash+.1', 'chan+.2'); p.tg('chan', (-4.6, 3.6), 'chan+.3', 'leaf-1.0'); p.lab('leaf', (-.5, 2.7, float(surf(2.7)) + .7), (-1.2, 5.0), 'leaf', 'roots-.8'); f = FD('slow', 'roots-.8')
    if f > 0: v = np.linspace(CREST - .3, TOE - .6, 24); p.flow(p.S(v, surf(v) + .12, X), 11, .07, 8, BLUE, f)
    p.tg('slow', (2.5, -.5), 'slow', 'roots-.8'); p.tg('roots', (2.4, -.8), 'roots+.3', 'brush-1.0'); f = FD('drink', 'brush-1.0')
    if f > 0: [p.flow(p.S([y + .5, y + .15, y, y - .05], [float(surf(y)) - 1.5, float(surf(y)) - .8, float(surf(y)) + .1, float(surf(y)) + 1.3], X), 7, .45, 7, BLUE, f, ph=.3 * i) for i, y in enumerate((-2.8, -.9, 1.0, 2.9))]
    p.tg('drink', (-2.4, 4.6), 'drink', 'brush-1.0'); p.lab('brush', (.1, BR[2] - .3, float(surf(BR[2])) + .05), (-4.4, 4.6), 'brush+.6', 'spring+.2'); p.tg('spring', (-4.6, 4.6), 'spring+.3', 'lim-.6'); f = FD('lim', 'end+.2')
    if f > 0: v = np.linspace(TOE + .2, CREST + 1.2, 30); p.line(p.S(v, surf(v) - 1.35, X), GR, 7, f, (16, 11), 3)
    p.tg('lim', (6.2, 2.4), 'lim+.2', 'end+.2'); f = FD('deep', 'end+.2')
    if f > 0: v = np.linspace(0, 1, 40) * Z('deep', 1.2); y = mix(7.4, TOE - 1.3, v); z = mix(float(surf(7.4)), 0, v) - 11.0 * v * (1 - v) * .92; q = p.S(y, z, X); p.curve(q, RED, 13, f, 2.6) if len(q) > 3 and Z('deep', 1.2) > .1 else None
    p.tg('deep', (-1.6, -3.4), 'deep+.3', 'end+.2'); f = FD('help', 'end+.2')
    if f > 0: [p.line(p.S([y0, y0 + 6.2 * Z('help', .8)], [float(surf(y0)) - .05, float(surf(y0)) - .05 - 1.5 * Z('help', .8)], X), NAVY, 9, f, None, 3) for y0 in (-3.0, -.6)]
    p.tg('help', (5.6, -1.9), 'help+.4', 'end+.2')
