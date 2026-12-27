"""Why is there a bump at the bridge? Embankment settles, piled bridge stays; approach slab, preloading."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '52_bump_at_the_bridge'; SEED = 52; FLOOR = -.8; TITLE_FRONT = True
YL, YH, W, ZB, H, YA = -11.6, 11.4, 12.4, -9.6, 3.2, .9; S0 = .85; LS = 4.6; RX0, RX1 = .03, -7.8
def sag(y): y = np.asarray(y, float); return np.where(y < YA, .72 + .28 * np.exp(-((y - YA) / 1.7) ** 2), 0) * np.where(y > -11.5, 1, 1)
LABELS = dict(stay=('Stays where it is', 'gr'), pile=('Piles in firm ground', 'navy'), bank=('Bank of soil', ''), clay=('Soft clay', ''), sink=('Sinks', 'red'), step=('The bump', 'red'), comp=('Hard to compact', 'or'), slab_=('Hinged slab', 'navy'), ramp=('Gentle ramp', 'gr'), first=('Settle first', 'gr'), firm=('Firm ground', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .2, 21.6), (-.6, 1.5, 11.0), top=[(-W, YL, H + 2)], cy=1040)
    t = hook(s, "You know this bump. | You drive onto a bridge, | and there it is.", 'Why is there a bump<br>at the bridge?')
    t = beat(s, t, 'The bridge', 'It stays', "The bridge stands on piles, | deep in firm ground. | It hardly moves at all.", 'B', pile=(0, .3), stay=(2, 0))
    t = beat(s, t, 'The road', 'It sinks', "But the road in front of it lies on a bank of soil. | And below that, soft clay | slowly gives way.", bank=(0, .5), clay=(1, 0), sink=(2, -.2)); t = max(t, s.E['sink'] + 1.6)
    t = beat(s, t, 'So', 'A step grows', "The road goes down, | the bridge stays up, | and between them, a step grows.", 'C', step=(2, .1))
    t = beat(s, t, 'And also', 'A bad corner', "And right behind the wall of the bridge, | big rollers can't reach the soil. | So it settles even more.", comp=(0, .4))
    t = beat(s, t, 'The trick', 'A hinged slab', "That's why many bridges hide a slab below the road. | One end rests on the bridge, | the other goes down with the soil. | The step becomes a ramp.", slab=(0, .4), hinge=(1, 0), ramp=(3, 0))
    t = beat(s, t, 'Better still', 'Settle first', "Better still, build the bank months earlier, | and let it settle | before the road goes on.", 'B', first=(0, .3), new=(2, -.1))
    close(s, t, "The bridge isn't too high. | The road came down.", 'The road<br>came down')
    s.sound('rumble', s.E['sink'], 1.6, .22); pops(s, 'pile stay bank clay step comp slab ramp first')


def sett():
    if HK(): return S0 * (1 - Z('rew+.2', .8))
    return S0 * Z('sink', 1.7) * (1 - Z('first+.2', .7)) + .10 * Z('new', 1.) * 0
def slabk(): return 0 if HK() else Z('slab', .7) * (1 - Z('first', .4))
def road(y):
    """Surface of the road and the deck."""
    y = np.asarray(y, float); s = sett(); z = H - s * sag(y); k = 0 if HK() else Z('slab+.5', .8) * (1 - Z('first', .4)); e = H - s * float(sag(YA - LS)); r = np.where((y > YA - LS) & (y < YA), H + (e - H) * (YA - y) / LS, z); return np.where(y > YA, H, z + (r - z) * k)


def build():
    global G, rd, lines, deck, sl, tr, piles, heapk, exc
    ys = grid(YL, (YA,), (YA + 1.4,), 4.6, YH, step=.35); G = Ground(ys, W, [lambda y: np.where(y < YA, 0. + .10 * np.sin(y * .7), -.4), wave(-5.6)], ['fill', 'clay', 'sand'], ZB, surf=lambda y: np.interp(y, [YL, YA - .001, YA + .001, YA + 1.4, 3.6, 5.2, 9.4, 12], [H, H, -.2, -.25, -.5, -1.7, -1.7, -1.2]), skin=lambda y: np.where(y < YA, .20, .28), tops=['grass', 'asph'], topm=None)
    y = np.linspace(YL, YA - .02, 60); rd = Soft(layer('road', y, 0 * y - .05, 0 * y + .10, 'asph2', RX0, RX1, 'asph')); b = B(); [b.box(((RX0 + RX1) / 2 + .25, q, .115), (.16, 1.3, .03), C['line']) for q in np.arange(-10.6, .2, 2.6)]; [b.box((x, q, .115), (.12, .9, .03), C['line']) for q in np.arange(YL + .5, YA, .9) for x in (-.35, RX1 + .35)]; lines = Soft(b.build('ln'))
    b = B(); L = YH - YA; b.box(((RX0 + RX1) / 2, YA + L / 2, H - .28), (abs(RX1) + .4, L, .62), C['conc']); b.box(((RX0 + RX1) / 2, YA + L / 2, H + .055), (abs(RX1), L, .08), C['asph']); [b.box((x, YA + L / 2, H - .95), (.7, L - 1.2, .8), C['conc2']) for x in (-.6, -4, -7.2)]; [b.box((x, YA + L / 2, H + .50), (.14, L, .10), C['rail']) for x in (RX1 - .05,)]; [b.box((RX1 - .05, q, H + .25), (.10, .10, .55), C['rail']) for q in np.arange(YA + .4, YH, 1.3)]; [b.box(((RX0 + RX1) / 2 + .25, q, H + .11), (.16, 1.3, .03), C['line']) for q in np.arange(2.6, 11, 2.6)]; deck = b.build('deck', None, .03)
    slab('ab', YA, YA + 1.3, -.9, H - .62, 'conc2', .04, -8.4); slab('cap', YA - .5, YA + 1.9, -1.7, -.9, 'conc', .045, -8.4); piles = [pilerow(f'pl{i}', y, .30, -8.6, -1.6, 8.2, 2.6, 'conc') for i, y in enumerate((YA - .05, YA + 1.4))]; y = np.linspace(3.9, 11.39, 40); Water('riv', y, np.interp(y, [3.6, 5.2, 9.4, 12], [-.5, -1.7, -1.7, -1.2]) - .03, W, level=-.85); sl = B().box((RX1 / 2, -LS / 2, -.17), (abs(RX1) - .2, LS, .34), C['conc']).build('sl'); tr = TrafficY(YL, YH, (-2.3, 3.6, 0., '#e8452f'), (-5.6, -3.1, 7., '#2f7fc4', True))
    G.plants('a -10.6 -9.4 .6, f -9.6 -5.6 .5, s -11.0 -2.4 .7, t -9.4 1.8 .5'); G.stones(30, lambda y, z: abs(y - YA - .6) < 2.0 or z > -.8, (.14, .38)); heapk = pebbles(16, ((-7, .06), (-1.6, YA - .1), (.4, H - .5)), (.16, .34), 8, 'fill')


def pose(t):
    s = sett(); G.cut(sink=(lambda y: s * sag(y)) if s > .002 else 0.); f = lambda y: road(y) - H; g = 1 if t < T_('first+.1') or HK() else Z('new', .7); vis(rd.o, g > .02); vis(lines.o, g > .5); rd.bend(lambda y: f(y) + H); lines.bend(lambda y: f(y) + H); rd.o.scale = (1, max(g, .02), 1); rd.o.location.y = YL * (1 - max(g, .02))
    k = slabk(); vis(sl, k > .02); th = 0 if HK() else math.atan2(H - float(road(YA - LS)), LS) * Z('slab+.5', .8); sl.location = (.05, YA, H - .10); sl.rotation_euler.x = th; sl.scale = (1, max(k, .02), 1); q = 1 if HK() else (1 - Z('first-.2', .3)) + Z('new+.7', .4) * (t > T_('first+1')); tr.run(0., min(1, q), size=1.02); hb = 1.15; rs = lambda y: float(np.mean(road(y + np.linspace(-.42, .42, 11))))
    for o, x, v, u0 in tr.c:                                                                # front and rear wheels follow the road one after the other: the car tips over the step
        d = 1 if v > 0 else -1; y = o.location.y; zf, zr = rs(y + d * hb), rs(y - d * hb); o.location.z = (zf + zr) / 2 + .11; o.rotation_euler.y = -math.atan2(zf - zr, 2 * hb)
    for o in heapk: grow(o, 0)


def overlay(p):
    t = p.t; s = sett(); p.lab('pile', (.1, YA + 1.4, -5.0), (6.2, -4.0), 'pile', 'bank'); p.tg('firm', (-6.8, -7.8), 'pile+.4', 'step-.6'); p.ok((6.4, 5.0), 'stay', 'bank', True, 36); p.tg('stay', (6.4, 6.3), 'stay+.1', 'bank'); p.tg('bank', (-7.0, 1.6), 'bank', 'step-.6'); p.tg('clay', (-7.0, -3.2), 'clay', 'step-.6')
    f = FD('sink', 'step-.6', .2, .3); [p.arrow(*p.S([y, y], [-.9 - s, -2.4 - s * 1.6]), RED, 19, f) for y in (-9.2, -4.6, -2.4, -.4)]; p.tg('sink', (-2.0, 1.0), 'sink+.3', 'step-.6'); y = np.linspace(YL, YA, 30); p.line(p.S(y, 0 * y + H), WH, 5, FD('sink', 'slab-.2') + 0, (16, 13), 0)
    f = FD('step', 'comp', .2, .3); p.arrow(*p.S([YA - .3, YA - .3], [H, H - s]), RED, 14, f, 1.8) if s > .5 else None; p.ring((.1, YA, H - .35), FD('step-.1', 'comp+.3'), 74, RED, 9); p.tg('step', (-1.9, 5.0), 'step+.1', 'comp+.1'); f = FD('comp', 'slab-.1'); q = p.S([YA - 1.9, YA - .02, YA - .02, YA - .9], [H - s * 1.0 - .25, H - s - .3, .1, .1]); p.poly(q, OR, .45, OR, 6, f, (18, 12)); p.lab('comp', (.1, YA - .8, 1.4), (-3.8, .2), 'comp+.1', 'slab-.1')
    p.lab('slab_', (.1, YA - 2.4, float(road(YA - 2.4)) - .15), (-3.4, .6), 'slab+.4', 'first-.2'); p.ring((.1, YA + .02, H - .15), FD('hinge', 'ramp+.3'), 36, NAVY, 8); y = np.linspace(YA - LS - .6, YA + .6, 20); p.curve(p.S(y, road(y) + .75), GR, 18, FD('ramp', 'first-.2')); p.tg('ramp', (YA - 2.0, 5.2), 'ramp+.1', 'first-.2')
    p.ars([((y, 5.6), (y, 3.6)) for y in (-9.0, -6.0, -3.0)], 'first+.3', 'new', NAVY, 20); p.tg('first', (-5.8, 6.6), 'first+.4', 'end')
