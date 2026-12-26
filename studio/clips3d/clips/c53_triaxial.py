"""How do you squeeze soil until it breaks? Triaxial test: membrane, cell pressure, piston, shear plane, Mohr circles."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['latex'] = flat('c_latex', '#dcb793', .55); C['cell'] = flat('c_cell', '#cfe3ee', .2)
else: from ov import *
FILE = '53_triaxial_test'; SEED = 53; FLOOR = -.3; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 12.0, -7.6; Z0, HS, RS, RCL, ZT = 1.0, 4.3, 1.02, 2.35, 6.9; XA = -2.7
LABELS = dict(ten=('From 10 m down', 'navy'), samp=('Soil sample', 'or'), skin=('Rubber skin', 'navy'), cell=('Water under pressure', 'blue'), pist=('Piston', 'navy'), short=('Shorter and wider', 'or'), plane=('It breaks here', 'red'), more=('More pressure around it', 'blue'), stronger=('Carries more', 'gr'), x=('Pressure', 'a'), y=('Strength', 'a'), c=('Cohesion', 'or'), phi=('Friction', 'gr'), r1=('Test 1', ''), r2=('Test 2', ''), r3=('Test 3', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.6, 17.6), (0, 3.9, 9.8), top=[(XA, 0, 9.6)], cy=1080)
    t = hook(s, "This piece of soil came from ten meters down. | To learn how strong it is, | we have to break it.", 'How do you squeeze<br>soil until it breaks?', ten=(0, .3))
    t = beat(s, t, 'First', 'A rubber skin', "First, it gets a thin rubber skin, | so no water can get in.", 'C', skin=(0, .3))
    t = beat(s, t, 'Then', 'Back under pressure', "Then the chamber is filled with water. | The water presses from all sides, | just like the ground did.", cell=(0, .1), press=(1, 0))
    t = beat(s, t, 'Now', 'Push from above', "Now a piston pushes slowly from above. | The soil gets shorter, | and wider.", push=(0, .1), short=(1, 0)); s.ev(brk=t + .55)
    t = beat(s, t, 'Until', 'It breaks', "Until it breaks, | along a slanted plane.", plane=(1, -.1)); s.E['brk'] = s.cut(0) + .25; t += .5
    t = beat(s, t, 'Again', 'More pressure', "Then the test is repeated, | with more pressure all around. | And look: squeezed harder, | the soil carries more.", 'B', again=(0, 0), more=(1, 0), strong=(3, 0))
    t = beat(s, t, 'The result', 'Two numbers', "Three tests give us two numbers: | cohesion, and friction. | Every slope, wall, and foundation | is designed with them.", res=(0, 0), num=(1, 0), phi=(1, .75))
    close(s, t, "To trust the ground, | break a small piece of it first.", 'Break a little,<br>trust the rest')
    s.sound('water', s.E['cell'], 2.2, -40); s.sound('drill', s.E['push'], 3.0, -46); s.sound('rumble', s.E['brk'], .8, .30); pops(s, 'ten skin press plane more strong num phi')


def round2(): return NOW[0] >= T_('again') if not HK() else False
def eps():
    """Shortening of the sample, bulge, slip along the plane."""
    if HK(): return 0., 0., 0.
    if not round2(): return .10 * ez(NOW[0], T_('push') + .3, T_('brk') - T_('push') - .3), 1.0 * ez(NOW[0], T_('push') + .3, T_('brk') - T_('push') - .3), .62 * ZI('brk', .5)
    u = ez(NOW[0], T_('more') + .6, 3.0) * (1 - Z('end', .5)); return .07 * u, .7 * u, 0.
def water(): return (1. if HK(-1) else 0) if HK() else (Z('cell', 1.5) * (1 - Z('again-.5', .5)) if not round2() else Z('again+.1', 1.0))
def press(): return 0 if HK() else FD('press', 'again-.4', .4, .3) + 1.55 * FD('more', 'res+.2', .4, .3)


def build():
    global G, smp, skn, wat, pist, cap, tube_
    ys = grid(YL, YH, step=.4); G = Ground(ys, W, [wave(-2.6), wave(-5.4, .12)], ['soil', 'soil2', 'clay'], ZB, tops=['grass', 'pav'], topm=lambda x, y: np.where(np.hypot(x - XA, y) < 4.6, 1, 0))
    def cyl(n, r, h, mat, nz=46, seg=56):
        a = np.linspace(0, 2 * math.pi, seg, endpoint=False); V = [(r * math.cos(q), r * math.sin(q), z) for z in np.linspace(0, h, nz) for q in a]; F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(nz - 1) for k in range(seg)]; m = len(F); F += [tuple(range((nz - 1) * seg, nz * seg))]; o = add(n, nmesh(n, V, F, [C[mat]], None, [True] * m + [False])); o.location = (XA, 0, Z0); return o
    smp = Soft(cyl('smp', RS, HS, 'soil2')); skn = Soft(cyl('skn', RS + .05, HS, 'latex')); b = B(); b.cyl((XA, 0, .02), (XA, 0, .55), 2.9, C['steel'], 60); b.cyl((XA, 0, .5), (XA, 0, Z0), RS + .10, C['rail'], 48); b.cyl((XA, 0, ZT), (XA, 0, ZT + .42), 2.9, C['steel'], 60); b.cyl((XA, 0, ZT + .4), (XA, 0, ZT + .8), .6, C['rail'], 30)
    [b.cyl((XA + 2.62 * math.cos(q), 2.62 * math.sin(q), .5), (XA + 2.62 * math.cos(q), 2.62 * math.sin(q), ZT), .10, C['rail'], 14) for q in np.arange(math.pi * .52, math.pi * 1.5, .60)]; [b.cyl((XA + .4, s_ * 2.66, .5), (XA + .4, s_ * 2.66, ZT), .10, C['rail'], 14) for s_ in (-1, 1)]
    [b.box((XA, s_ * 3.6, 5.0), (.55, .55, 10.0), C['navy']) for s_ in (-1, 1)]; b.box((XA, 0, 9.75), (.9, 7.9, .7), C['navy']); b.cyl((XA, 0, 8.9), (XA, 0, 9.5), .55, C['yellow'], 30); b.build('frame', None, .03); cw = halftube('cw', RCL, RCL + .12, 'cell', 50); cw.location = (XA - .02, 0, .5); cw.scale.z = ZT - .5; wat = halfcyl('wat', RCL - .01, 'water', 50); wat.location = (XA - .04, 0, .5)
    cap = B().cyl((0, 0, 0), (0, 0, .34), RS + .08, C['rail'], 48).build('cap'); pist = B().cyl((0, 0, .3), (0, 0, 4.6), .24, C['steel'], 24).build('pist', cap); b = B(); b.cyl((.0, 7.0, -6.2), (.0, 7.0, .5), .26, C['rail'], 20); b.cyl((.0, 7.0, .45), (.0, 7.0, .62), .4, C['navy'], 20); b.build('bh'); b = B(); b.cyl((.03, 7.0, -6.2), (.03, 7.0, -5.2), .30, C['grout'], 20); b.build('bs')
    G.plants('a -10.4 -8.4 .7, f -10.0 -6.0 .6, s -7.2 8.8 .7, a -10.6 7.4 .6, t -4.2 -8.6 .7'); G.stones(24, lambda y, z: abs(y - 7) < .9, (.14, .38)); w = people(1); put(w[0], -2.4, -6.2, .02, 1.0, 1.25)


def shape(V, r):
    e, bl, sl = eps(); u = V[:, 2] / HS; g = 1 + .17 * bl * (1 - (2 * u - 1) ** 2) + .5 * e; V[:, 0] *= g; V[:, 1] *= g; V[:, 2] *= 1 - e
    if sl > 0: zc = HS * (1 - e) * .50; d = V[:, 2] - zc - V[:, 1] * 1.65; k = np.clip(d / .10, 0, 1); V[:, 1] -= .52 * sl * k; V[:, 2] -= .52 * 1.35 * sl * k
    return V


def pose(t):
    e, bl, sl = eps(); smp.move(lambda V: shape(V, 0)); skn.move(lambda V: shape(V, 1)); k = (1 - Z('rew', .4)) if HK() else Z('skin', .9); vis(skn.o, k > .02); skn.o.scale = (1, 1, max(k, .02)); vis(smp.o, k < .99); w = water(); zspan(wat, .5, .5 + (ZT - .5) * w, w > .02)
    lift = 0 if HK(.2) else (1.35 * Z('rew+.1', .6) * (1 - Z('cell-.5', .5))); cap.location = (XA, -.52 * sl, Z0 + HS * (1 - e) - .70 * sl + lift)


def overlay(p):
    t = p.t; e, bl, sl = eps(); X = XA + RS; p.lab('ten', (.3, 7.0, -5.7), (3.4, -4.4), 'ten', 'rew+.3'); p.lab('skin', (X, .5, 2.4), (3.6, 1.0), 'skin+.5', 'cell+.1', X); p.tg('cell', (0, .15), 'cell+.5', 'push', X); q = press(); g = min(1.6, q)
    for i, z in enumerate(np.linspace(1.5, 4.9, 5)): [p.arrow(*p.S([s_ * 2.25, s_ * (2.25 - .95 * min(1, g))], [z, z], X), BLUE, 15 + 5 * (g > 1.1), min(1, q)) for s_ in (-1, 1)]
    p.ar((0, 8.75), (0, 7.75), 'push', 'plane+.3', RED, 26, X + .3); p.lab('pist', (X, .2, 6.4), (3.3, 7.9), 'push+.3', 'plane'); p.tg('short', (0, .15), 'short', 'brk', X)
    f = FD('brk+.1', 'again-.3', .1, .3); y = np.array([-1.15, 1.1]); z = Z0 + HS * (1 - e) * .5 + y * 1.65; p.line(p.S(y - .10, z, X), RED, 10, f); p.lab('plane', (X, .45, Z0 + HS * .45 + .72), (3.5, 5.4), 'plane', 'again-.3', X)
    p.tg('more', (0, -.9), 'more+.1', 'res', X); f = FD('strong-.5', 'res'); p.arrow(*p.S([0, 0], [8.9, 7.2], X + .3), RED, 40, f, 1.9); p.tg('stronger', (4.3, 7.9), 'strong', 'res', X)
    a = FD('res', 'end+.1', .3, .3)                                              # three circles and the line that touches them
    if a > 0:
        m = p.plot(150, 1010, 780, 430, a, 'x', 'y'); asp = (780 - 88) / (430 - 92); ph = .36; c0 = .13
        for i, (s3, n) in enumerate(((.06, 'r1'), (.19, 'r2'), (.40, 'r3'))):
            r = (c0 / asp * math.cos(ph) + s3 * math.sin(ph)) / (1 - math.sin(ph)); u = eo(t, T_('res') + .3 + .35 * i, .5); th = np.linspace(0, math.pi * u, 40); u > .02 and p.line(m(s3 + r - r * np.cos(th), r * np.sin(th) * asp), (BLUE, NAVY, OR)[i], 8, a, None, 0)
        g = eo(t, T_('num') - .1, .7); x = np.linspace(0, .98 * g, 20); g > .02 and p.line(m(x, c0 + x * asp * math.tan(ph)), RED, 8, a, None, 0); f = a * FD('num', 1e9); q = m([0, 0], [0, c0]); p.line(q + (10, 0), OR, 14, f, None, 0); p.tag('c', (300, 1330), f, T_('num')) if False else p.tag('c', tuple(q[1] + (112, -84)), f, T_('num')); f = a * FD('phi', 1e9); p.tag('phi', tuple(m([.62], [.90])[0] + (0, -4)), f, T_('phi'))
