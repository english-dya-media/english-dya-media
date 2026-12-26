"""Two parallel tunnels: load around the first, pillar between them, settlement bowls add up, first tunnel squeezed, distance rule, grout and props, sensors."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '71_twin_tunnels'; SEED = 71; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, R0, ZC, Y1 = -10.2, 10.2, 12.4, -9.8, 2.05, -5.7, -4.1
YF, YN = 4.1, .62                                     # second tunnel: with room, and too close
LABELS = dict(one=('First tunnel', 'navy'), two=('Second tunnel', 'navy'), pil=('Carries both loads', 'red'), bowl=('Two bowls add up', 'red'), sq=('Squeezed', 'red'), dist=('One tunnel width', 'gr'), gr=('Grout', 'or'), prop=('Props', 'gr'), sens=('Sensors', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.5, 21.4), (-1.7, -5.2, 10.8), top=[(-5, 0, 4.6)], cy=1060)
    t = hook(s, "Two tunnels, side by side. | The second one is always the harder one. | Why?", 'Two tunnels,<br>one ground')
    t = beat(s, t, 'The first one', 'The load goes around', "The first tunnel is alone. | The load above it simply goes around, | on both sides.", 'B', one=(0, .1), flow=(1, 0))
    t = beat(s, t, 'The second one', 'Between them', "Then the second one comes. | Now the ground in between | has to carry both loads.", two=(0, .2), pil=(2, -.1)); t = max(t, s.E['pil'] + 1.4)
    t = beat(s, t, 'At the surface', 'A deeper bowl', "Up at the street, every tunnel leaves a bowl. | The two add up.", bowl=(0, .3), add=(1, 0)); t = max(t, s.E['add'] + 1.4)
    t = beat(s, t, 'Too close?', 'The first one bends', "And if they're too close, | the first tunnel gets squeezed out of shape.", 'C', near=(0, 0), sq=(1, .1)); t = max(t, s.E['sq'] + 1.8)
    t = beat(s, t, 'The rule', 'Keep your distance', "So engineers like to leave space: | at least one tunnel width.", 'B', dist=(0, .2)); t = max(t, s.E['dist'] + 1.6)
    t = beat(s, t, 'No room?', 'Help the ground', "In a narrow street, that's not possible. | Then the ground in between gets grout, | and the first tunnel gets props.", 'C', near2=(0, .2), gr=(1, 0), prop=(2, 0))
    t = beat(s, t, 'And', 'Never blind', "Sensors watch the first tunnel | day and night, | until the second one has passed.", 'B', sens=(0, .1))
    close(s, t, "Down there, | you're never alone.", 'You are never<br>alone down there')
    pops(s, 'one two pil bowl sq dist gr prop sens'); s.sound('drill', s.E['two'], 2.0, .12); s.sound('rumble', s.E['two'], 1.6, .26); s.sound('rumble', s.E['add'], 1.4, .24); s.sound('rumble', s.E['near'], 1.2, .3); s.sound('rumble', s.E['sq'], 1.4, .26); s.sound('water', s.E['gr'], 1.6, .14)


def st():
    """(place of tunnel 2, its size 0..1, squeeze of tunnel 1, settlement 1 and 2)."""
    if HK(.55): return YF, 1., 0., 1., 1.
    if HK() or not ON('two'): return YF, 0., 0., 1., 0.
    if not ON('near'): k = Z('two', 1.6); return YF, k, 0., 1., k
    if not ON('dist-.6'): return mix(YF, YN, Z('near', 1.1)), 1., Z('sq-.1', 1.1), 1., 1. + .5 * Z('near', 1.1)
    if not ON('near2'): u = Z('dist-.55', .9); return mix(YN, YF, u), 1., 1 - u, 1., 1.5 - .5 * u
    u = Z('near2', 1.1); return mix(YF, YN, u), 1., 0., 1., 1.


def build():
    global G, b1, b2, hs, tr, props, gro, ppl, fl, sn, y0s
    G = Ground(np.unique(np.concatenate([grid(YL, YH, step=.45), np.arange(-6.6, 6.6, .15)])), W, [-1.5, -3.0], ['fill', 'sand', 'clay'], ZB, skin=.2, tops=['pav', 'asph'], topm=lambda x, y: np.where((x < -5.6) & (x > -9.0), 1, 0)); G.stones(18, lambda y, z: abs(z - ZC) > 2.9, (.12, .28), z1=-.9)
    b1 = bore('b1', R0 - .26, W - .6, 'conc2', 60, 'hole', R0, .02); b2 = bore('b2', R0 - .26, W - .6, 'conc2', 60, 'hole', R0, .03)
    y0s = [-7.6, -3.4, .4, 4.2, 8.0]; hs = [tower(f'h{i}', 4.2, 3.1, h, w, f, 2, 3, 'slate', 'conc', i % 2 == 0, 'white', False) for i, (h, w, f) in enumerate(((3.4, 'cream', 2), (4.6, 'terra', 3), (3.2, 'sage', 2), (4.4, 'cream', 3), (3.2, 'terra', 2)))]
    tr = TrafficY(YL, YH, (-6.5, 2.0, 2.0, '#e4472e'), (-8.1, -1.8, 9.0, '#f1e3c6', True)); props = [B().cyl((0, 0, -1.74), (0, 0, 1.74), .15, C['yellow'], 16).build('p1'), B().cyl((0, -1.74, 0), (0, 1.74, 0), .15, C['yellow'], 16).build('p2')]; v = np.linspace(-1.75, 1.75, 23); gro = extrude('gro', list(zip(Y1 + np.sqrt(R0 ** 2 - v ** 2) - .01, ZC + v)) + list(zip(YN - np.sqrt(R0 ** 2 - v[::-1] ** 2) + .01, ZC + v[::-1])), -5.0, .018, 'grout'); ppl = people(1); fl = boxat('fl', (-W / 2 + .4, 0, 0), (W - 1.4, 2.6, .12), 'conc', 0); sn = [boxat('sn', (0, 0, 0), (.16, .24, .24), 'green', .02) for _ in range(5)]


def ell_(ys, *K):
    t, b = np.zeros(len(ys)), np.zeros(len(ys))
    for y, z, ry, rz in K: m = np.abs(ys - y) < ry - 1e-4; h = rz * np.sqrt(np.maximum(1 - ((ys[m] - y) / ry) ** 2, 0)); t[m], b[m] = z + h, z - h
    return t, b
bowl = lambda y, c, a: a * np.exp(-((np.asarray(y, float) - c) / 3.1) ** 2)
def pose(t):
    y2, k2, q, a1, a2 = st(); s = lambda y: .30 * (bowl(y, Y1, a1) + bowl(y, y2, a2 * 1.18)); r2 = R0 * max(k2, 0); e = .15 * q
    gap = ell_(G.y_, (Y1 + .22 * q, ZC, R0 * (1 + e), R0 * (1 - e)), *([(y2, ZC, r2, r2)] if r2 > .05 else [])); G.cut(None, sink=lambda y: s(y), gap=gap, key=(round(y2, 3), round(k2, 3), round(a2, 3), round(q, 3)))
    b1.location = (0, Y1 + .22 * q, ZC); b1.scale = (1, 1 + e, 1 - e); vis(b2, k2 > .05); b2.location = (0, y2, ZC); b2.scale = (1, max(k2, .02), max(k2, .02))
    for o, y0 in zip(hs, y0s): z = -float(s(y0)); sl = -float(s(y0 + .8) - s(y0 - .8)) / 1.6; o.location = (-3.2, y0, z); o.rotation_euler.x = math.atan(sl) * 1.6
    tr.run(lambda y: -s(y) + .01, 1.); kp = 0. if HK() or not ON('prop') else IO('prop', 'end+9', .4, .1)
    for o in props: grow(o, kp); o.location = (-.10, Y1, ZC)
    g = 0. if HK() or not ON('gr') else Z('gr', 1.2); m0, m1 = Y1 + R0 + .02, y2 - R0 - .02; vis(gro, g > .02); gro.scale = (1, 1, max(g, .02)); gro.location = (0, 0, ZC * (1 - max(g, .02)))
    fl.location.z = 0; fl.location = (0, Y1, ZC - 1.30); vis(fl, q < .02 and kp < .02); put(ppl[0], -1.1, Y1 + .2, ZC - 1.24, .4, 1. if kp < .02 and q < .02 else 0)
    for i, o in enumerate(sn): th = math.radians(20 + 35 * i); w = 0. if HK() or not ON('sens') else POP(T_('sens') + .1 * i, .3); grow(o, w); o.location = (.04, Y1 + (R0 - .36) * math.cos(th), ZC + (R0 - .36) * math.sin(th))


def overlay(p):
    t = p.t; y2, k2, q, a1, a2 = st(); p.tg('one', (Y1, -8.6), 'one+.2', 'pil-.2'); p.tg('two', (y2 + .4, -8.6), 'two+.8', 'pil-.2')
    a = FD('flow', 'two-.1')
    if a > 0:
        for s_ in (-1, 1):
            for w in (.5, 1.3): v = np.linspace(-1.6, -8.9, 40); u = (v - ZC) / 2.3; p.flow(p.S(Y1 + s_ * (w + (2.75 - w * .55) * np.exp(-u ** 2)), v, .1), 12, .32, 9, OR, a)
    a = FD('pil-.1', 'bowl-.2'); m = (Y1 + y2) / 2; p.ars([((m - .75, -1.9), (m - .3, -3.5)), ((m + .75, -1.9), (m + .3, -3.5))], 'pil-.1', 'bowl-.2', RED, 22); w = y2 - R0 - (Y1 + R0); p.poly(p.S([m - w / 2, m + w / 2, m + w / 2, m - w / 2], [ZC + 1.5, ZC + 1.5, ZC - 1.5, ZC - 1.5], .06), RED, .34, None, 0, a) if a > 0 else None; p.tg('pil', (m, ZC - 2.9), 'pil+.2', 'bowl-.2')
    a = FD('bowl', 'near-.2'); y = np.linspace(-9.8, 9.8, 60); p.line(p.S(y, 0 * y + .0, .12), NAVY, 5, a, (18, 12)); z = lambda c, k: -.30 * bowl(y, c, k); [p.line(p.S(y, 3.4 * z(c, k) - 1.0 * 0, .12), OR, 7, a) for c, k in ((Y1, 1.), (y2, 1.18))]; b = FD('add', 'near-.2'); p.line(p.S(y, 3.4 * (z(Y1, 1.) + z(y2, 1.18)), .12), RED, 11, b); p.tg('bowl', (0, -2.9), 'add+.2', 'near-.2')
    p.ar((y2 - R0 + .0, ZC), (Y1 + R0 - .2, ZC), 'sq', 'dist-.7', RED, 20) if False else None; [p.ar((Y1 + .2, ZC + s_ * 3.4), (Y1 + .2, ZC + s_ * 2.0), 'sq', 'dist-.7', RED, 20) for s_ in (-1, 1)]; p.tg('sq', (Y1 + .2, ZC), 'sq+.2', 'dist-.7')
    a = FD('dist+.5', 'near2-.1'); m0, m1 = p.S(Y1 + R0, ZC, .12)[0], p.S(YF - R0, ZC, .12)[0]; mm = (m0 + m1) / 2; p.arrow(mm, m0, GR, 13, a, 2.2); p.arrow(mm, m1, GR, 13, a, 2.2); p.tg('dist', (0, ZC + 3.0), 'dist+.6', 'near2-.1')
    p.lab('gr', (.1, (Y1 + y2) / 2, ZC + 1.5), (.9, -2.1), 'gr+.4', 'sens-.1'); p.lab('prop', (.1, Y1 - .9, ZC), (-6.0, -2.1), 'prop+.3', 'sens-.1'); p.tg('sens', (Y1, ZC + 3.0), 'sens+.4', 'end')
    if ON('sens') and not HK(): a = FD('sens+.4', 'end+.2'); [p.waves((.1, Y1 + (R0 - .36) * math.cos(math.radians(20 + 35 * i)), ZC + (R0 - .36) * math.sin(math.radians(20 + 35 * i))), a, GR, 34, .9, 1) for i in (0, 2, 4)]
