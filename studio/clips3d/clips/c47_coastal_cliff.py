"""Why does a sea cliff move back? Waves cut a notch, the overhang falls, the sea clears the blocks away; rock armour, beach, set-back."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['chalk'] = flat('c_chalk', '#e9e2cf', .95, .10, .5, 0, .2, 2.)
else: from ov import *
FILE = '47_coastal_cliff'; SEED = 47; FLOOR = -.6; TITLE_FRONT = True
YL, YH, W, ZB, HC = -11.4, 11.2, 12.4, -5.2, 6.0; EG = (-4.3, -1.9, .5)
bed0 = lambda y: np.interp(y, [YL, -6.5, -4.4, .5, 12], [-3.0, -2.0, -.55, -.35, -.35])
LABELS = dict(notch=('Notch', 'red'), wave=('Waves', 'blue'), over=('No support', 'red'), pile=('Short protection', 'or'), rain=('Rain soaks in', 'blue'), crack=('Cracks open', 'red'), arm=('Big rocks', 'navy'), beach=('Wide beach', 'or'), back=('Build further back', 'gr'), ago=('Long ago', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .5, 22.0), (-2.4, 1.9, 13.0), top=[(-W, YH, HC + 5), (0, YH, HC)], cy=1000)
    t = hook(s, "This house once stood far from the sea. | The house never moved. | The cliff did.", 'Why does the cliff<br>move back?')
    t = beat(s, t, 'At the foot', 'Waves dig', "It starts at the foot. | Waves hit the rock day and night, | and slowly cut a notch.", 'C', ago=(0, -.4), wave=(1, 0), notch=(2, -.9))
    t = beat(s, t, 'Above it', 'Nothing below', "The rock above loses its support, | and one day, it falls.", over=(0, .3), fall=(1, .2)); t = max(t, s.E['fall'] + 1.5)
    t = beat(s, t, 'The fallen rock', 'A short rest', "The broken rock protects the foot, | but only for a while. | The sea carries it away, | and starts again.", 'B', pile=(0, .1), clear=(2, 0), n2=(3, 0), fall2=(3, 1.3)); t = max(t, s.E['fall2'] + 1.6)
    t = beat(s, t, 'From above', 'Rain helps', "Rain helps from above. | It soaks in, opens cracks, | and makes the cliff heavier.", rain=(0, .1), crack=(1, .3), clear2=(2, 0))
    t = beat(s, t, 'What helps', 'Break the waves', "Big rocks at the foot | break the waves before they hit. | A wide beach does the same.", arm=(0, .1), beach=(2, 0))
    t = beat(s, t, 'But', 'Nothing lasts forever', "But nothing stops the sea forever. | Often, the best answer | is to build further back.", back=(1, .2))
    close(s, t, "The sea has time. | Leave it some room.", 'Leave the sea<br>some room')
    s.sound('water', .3, 5.0, -38); s.sound('water', s.E['wave'], 6.0, -36); s.sound('rumble', s.E['fall'], 2.0, .55, 10); s.sound('rumble', s.E['fall2'], 2.0, .5, 8); s.sound('rain', s.E['rain'], 3.8); s.sound('water', s.E['arm'], 5., -38); pops(s, 'notch over pile arm beach back')


def back(): return Z('rew+.1', 1.0)
def notch(i):
    if i == 0: return 1.55 * Z('notch', 1.6) if not HK(1.1) else 0
    return 1.55 * Z('n2', 1.3) if i == 1 else 0
def fell(i): return (1 - back()) * 1.0 if HK(1.1) else ZI(('fall', 'fall2')[i], .95) if ON(('fall', 'fall2')[i]) else 0.
def gone(i): return 1. if HK(.2) else 0. if HK(1.1) else Z(('clear', 'clear2')[i], 1.5)
def edge():
    """Where the standing cliff begins (for the water and the ground)."""
    return 2 if HK(.6) else 0 if not ON('fall') else 1 if not ON('fall2') else 2


def build():
    global G, sea, sl, pcs, hs, hs2, arm, beach, tr
    ys = grid(YL, (EG[0],), (EG[1],), (EG[2],), YH, step=.4); G = Ground(ys, W, [], ['chalk'], ZB, surf=lambda y: np.where(y > EG[2], HC, bed0(y)), skin=lambda y: np.where(y > EG[2], .28, .03), tops=['grass', 'sand', 'chalk'], topm=lambda x, y: np.where(y < EG[2], 1, 0)); y = np.linspace(YL + .004, EG[2] + .3, 70); sea = Water('sea', y, bed0(y) - .02, W, level=0., amp=.10); sl = []; pcs = []; r = np.random.default_rng(5)
    for i in (0, 1):
        a, b = EG[i], EG[i + 1]; base_ = layer(f'sb{i}', [a, b], [-.62, -.52], [1.0, 1.0], 'chalk', .012, -W + .01); S = Soft(base_); sl.append(S); P = []
        for yy, z0, z1, g in ((0, 1.0, 3.3, 0), (0, 3.3, HC, 1), (1, 1.0, 2.6, 0), (1, 2.6, 4.4, 0), (1, 4.4, HC, 1)):
            m = (a + b) / 2; y0, y1 = (a, m) if yy == 0 else (m, b); xs = [0.0, -W * .34, -W * .67, -W + .01]
            for q0, q1 in zip(xs, xs[1:]):
                o = B().box((0, 0, 0), (abs(q1 - q0) - .002, y1 - y0 - .002, z1 - z0 - .002), C['chalk']).build('pc'); c = ((q0 + q1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
                if g: e = B().box((0, 0, (z1 - z0) / 2 - .13), (abs(q1 - q0), y1 - y0 + .01, .28), C['grass']).build('pg', o); e.location.x = .004
                P.append((o, c, r.uniform(-1, 1, 4)))
        pcs.append(P)
    hs = house('hs', 5.2, 5.0, 2.7, 'cream', 'roof'); hs.location = (-3.3, 4.0, HC); hs2 = house('hs2', 4.6, 4.4, 2.5, 'sage', 'slate'); arm = pebbles(120, ((-W + .4, .1), (-2.9, .35), (0, 0)), (.75, 1.35), 4, 'rock')
    for o in arm: y = o.location.y; o.location.z = float(bed0(y)) + .15 + 1.5 * c01((y + 2.9) / 3.0) * np.random.default_rng(int(abs(y) * 999)).uniform(.2, 1)
    y = np.linspace(-9.0, EG[2] + .01, 40); beach = layer('beach', y, bed0(y) - .02, np.maximum(bed0(y), np.interp(y, [-9.0, -5.5, -2.0, .6], [-2.6, -.3, .55, .95])), 'sand', .004, -W + .005, 'sand'); G.plants('a -9.6 7.4 .6, f -10.6 9.6 .7, s -7.2 1.4 .7, t -9.8 1.9 .7, a -10.4 3.8 .5'); G.stones(16, lambda y, z: y < EG[2] + .4, (.12, .3), mat=C['stone'])


def pose(t):
    e = edge(); T = bed0(G.y_); G.cut(np.where(G.y_ > EG[2], HC, np.minimum(T, -.2) if False else T))
    for i in (0, 1):
        here = (1 - fell(i)) if HK(1.1) else 1 - (1 if ON(('fall', 'fall2')[i]) else 0); f = fell(i); g = gone(i); vis(sl[i].o, (not HK(.5) if HK(1.1) else True) and not ON(('clear+.6', 'clear2+.6')[i])); n = notch(i); a, b = EG[i], EG[i + 1]
        def mv(V, a=a, n=n): q = np.abs(V[:, 1] - a) < .01; hi = V[:, 2] > .5; V[q & hi, 1] += n * .9; V[q & ~hi, 1] += n * .15; return V
        sl[i].move(mv)
        for o, c, r in pcs[i]:
            k = f; land = float(bed0(c[1] - 1.8 - .5 * r[0])) + .45 + .28 * max(0, c[2] - 2.4) * .55; dy = -(1.6 + .42 * max(0, c[2] - 1.5) + .4 * r[1]) * k; z = c[2] + (land - c[2]) * k * k; o.location = (c[0] + .3 * r[2] * k, c[1] + dy, z); o.rotation_euler = (.9 * r[3] * k + .55 * k, .15 * r[0] * k, .3 * r[1] * k); kk = (1 - g) if ON(('fall', 'fall2')[i]) else (1 if not HK(.35) else 0)
            if HK(1.1) and i < 2: o.location = c; o.rotation_euler = (0, 0, 0); kk = pop(NOW[0], T_(f'rew+{.35 + .22 * (1 - i):.2f}'), .35)
            grow(o, kk); o.children and vis(o.children[0], kk > .02)
    u = 0 if HK(1.1) else 1.; put(hs2, -4.0, 8.5, HC, 0, POP('back+.5', .6) if u else 0); grow(hs, 1 - Z('back', .5) if u else 1); a = Z('arm', .9) * u
    for i, o in enumerate(arm): grow(o, o['s'] * c01(a * 1.8 - .8 * i / len(arm)))
    b = Z('beach', 1.2) * u; vis(beach, b > .02); beach.location.z = -1.2 * (1 - b)


def overlay(p):
    t = p.t; e = EG[edge()]; f = 1.; sh = -7.2 + .6 * math.sin(t)
    for k in range(4):                                                             # waves running to the foot
        u = (t * .34 + k / 4) % 1; y0 = mix(YL + .6, min(e, -.2) - .3, u); v = np.linspace(-.6, .6, 9); p.line(p.S(y0 + v, .03 + .24 * (1 + .5 * u) * np.cos(v * 2.5), .12), (.93, .98, 1.), 8, min(1, u * 5, (1 - u) * 6), None, 0)
        if u > .9: p.dust(t - (u - .9) / .34, [(x, e + .1, .4) for x in (.1, -.5)], .7, .9, k, 40, (.90, .96, 1.))
    p.ar((-8.4, .9), (-5.0, .9), 'wave', 'over', BLUE, 22); p.tg('wave', (-7.0, 2.0), 'wave+.1', 'over'); p.lab('notch', (.1, EG[0] + .8, .8), (-6.3, 4.4), 'notch+1.0', 'fall')
    p.ars([((y, 4.6), (y, 2.6)) for y in (-3.8, -2.7)], 'over', 'fall', RED, 18); p.dust(T_('fall') + .55, [(x, -5.2 + .5 * i, .2) for i, x in enumerate((0, -.6, -2, -3, -4, -6))], 1.6, 1.6, 3, 70, (.93, .91, .84)); p.dust(T_('fall2') + .55, [(x, -2.8 + .5 * i, .2) for i, x in enumerate((0, -.6, -2, -3, -4, -6))], 1.6, 1.6, 4, 60, (.93, .91, .84)); p.lab('pile', (.1, -4.9, .4), (-7.2, 4.2), 'pile+.2', 'clear+.4')
    p.rain(FD('rain', 'arm-.2', .4, .4), (-W + .5, .2, .6, YH - .3), 9.8, lambda q: HC, 80); f = FD('rain+.6', 'arm-.2', .4, .4); [p.flow(p.S([y, y + .1, y - .1], [HC - .2, 4.6, 2.8], .1), 4, .3, 6.5, BLUE, f, True, .3 * i) for i, y in enumerate((1.4, 3.0, 4.6, 6.2, 7.8))]; p.tg('rain', (6.6, 3.0), 'rain+.4', 'arm-.3')
    f = FD('crack', 'arm-.1', .1, .3); p.crack(p.S([1.5, 1.35, 1.6, 1.4, 1.55], [HC, 5.2, 4.4, 3.6, 3.0]), eo(t, T_('crack'), .8), f, NAVY, 9); p.lab('crack', (.1, 1.45, 4.0), (-2.4, 7.0), 'crack+.5', 'arm-.2')
    p.lab('arm', (.1, -1.0, .8), (-4.6, 4.6), 'arm+.5', 'beach'); p.tg('beach', (-4.0, 2.6), 'beach+.6', 'back-.1'); a = FD('back+.3', 'end+.1'); p.curve(p.S(np.linspace(2.4, 7.4, 20), HC + 3.4 + 1.6 * np.sin(np.linspace(0, math.pi, 20)), -1), GR, 18, a); p.tg('back', (4.8, 3.4), 'back+.3', 'end+.1')
