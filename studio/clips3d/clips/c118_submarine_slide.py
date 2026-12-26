"""Submarine landslide: river mud builds up at the shelf edge, very gentle slope, weak mud full of water, earthquake, slide, turbidity current, cables cut (Grand Banks 1929), tsunami, mapping the sea floor."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['mud'] = flat('c_mud', '#a08c72', .95, .12, .6, 0, .35, 2.5); C['cl2'] = flat('c_cl2', '#bda483', 1., .18, .55, 0, .3, 2.)
else: from ov import *
FILE = '118_slides_under_the_sea'; SEED = 118; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.2, 11.2, 12.4, -9.8; Y1, Y2, HS = -3.0, 3.6, 1.45; CB = [6.4, 7.5, 8.6, 9.7]
def sst(v): v = np.clip(v, 0, 1); return v * v * (3 - 2 * v)
def bed0(y): y = np.asarray(y, float); return 1.15 - 2.6 / (1 + np.exp(-(y + 8.5) * 2.6)) - 5.4 * (.55 * sst((y + 3.6) / 9.8) + .45 * np.clip((y + 3.0) / 8.6, 0, 1)) + .05 * np.sin(y * 1.7)
def bmp(y, a=Y1, b=Y2): v = np.clip((np.asarray(y, float) - a) / (b - a), 0, 1); return np.sin(math.pi * v) ** .8
LABELS = dict(river=('River mud', 'or'), edge=('Layer by layer', 'or'), ang=('Often only 1 to 3 degrees', 'navy'), steep=('Drawn much steeper', 'a'), weak=('Weak mud, full of water', 'blue'), quake=('Earthquake', 'red'), go=('It lets go', 'red'), cloud=('Mud cloud: up to 100 km/h', 'red'), cab=('Undersea cables', 'navy'), wave=('Tsunami', 'red'), map=('Sonar', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -3.4, 22.0), (2.6, -4.4, 16.4), top=[(-6, -9, 3)], cy=1080)
    t = hook(s, "The biggest landslides on Earth | are ones nobody sees. | They happen under the sea.", 'Slides<br>under the sea')
    t = beat(s, t, 'Where?', 'At the edge of the shelf', "Rivers carry mud into the sea. | It piles up at the edge, | layer by layer, for thousands of years.", 'B', river=(0, .2), edge=(1, .4)); t = max(t, s.E['edge'] + 2.6)
    t = beat(s, t, 'The strange part', 'It is almost flat', "The slope is often gentler than a wheelchair ramp. | But the mud is full of water, | and very weak.", ang=(0, .3), weak=(1, 0)); t = max(t, s.E['weak'] + 2.0)
    t = beat(s, t, 'Then', 'One push is enough', "Then the ground shakes, | and a whole piece of the slope lets go.", quake=(0, 0), go=(1, .2)); t = max(t, s.E['go'] + 1.4)
    t = beat(s, t, 'On its way down', 'It turns into a cloud', "It mixes with water, and gets faster and faster. | In nineteen twenty-nine, near Newfoundland, | such a cloud cut twelve cables on the sea floor.", 'C', cloud=(0, .2), cut=(2, .1)); t = max(t, s.E['cut'] + 3.2)
    t = beat(s, t, 'And above', 'The sea moves, too', "And when the sea floor moves, | the water above moves with it. | That can become a tsunami.", 'B', wave=(1, 0)); t = max(t, s.E['wave'] + 3.9)
    close(s, t, "So before you put anything down there, | you map the sea floor.", 'First the map,<br>then the cable'); s.ev(sonar=s.cut(0, .5))
    pops(s, 'river edge ang weak quake go cloud wave'); s.sound('water', s.E['river'], 3.0, .22); s.sound('rumble', s.E['quake'], 2.4, .75, 5); s.sound('rumble', s.E['go'], 3.4, .55, 8); s.sound('rumble', s.E['cloud'], 5.2, .42, 3); s.sound('water', s.E['wave'], 3.8, .50)


def tau():
    """Seconds of sliding (the slide waits a little between 'go' and the cloud)."""
    if HK(): return 6.0 + 0. * NOW[0] if False else 1.15 + .5 * math.sin(NOW[0] * .7) * 0 + min(NOW[0] * .25, .9)
    if not ON('go'): return 0.
    a = min(NOW[0] - T_('go'), 1.5) * .55
    if not ON('cloud'): return a
    c, d = T_('cloud'), T_('cut'); a = U0(); return a + (1.72 - a) * (NOW[0] - c) / (d - c) if NOW[0] < d else 1.72 + (NOW[0] - d) * .62
def U0(): return min(T_('cloud') - T_('go'), 1.5) * .55
def ends(u): return mix(Y1, 6.4, sst(u / 5.0)), Y2 + 9.2 * float(np.clip(u / 4.4, 0, 9)) ** 1.35
def gone(u): return c01(u / .12)
def bedn(y, u): return bed0(y) - HS * bmp(y) * gone(u)
def grown(): return 1. if HK() else .25 + .75 * Z('edge-.6', 2.2) if ON('edge-.6') else .25
def cutat(y): return T_('cut') + (((y - Y2) / 9.2) ** (1 / 1.35) * 4.4 - 1.72) / .62
def seatop(y, t):
    y = np.asarray(y, float); z = .035 * np.sin(y * 1.6 + t * 1.5)
    if ON('wave-.3') and not ON('end+.8'):
        u = max(0., NOW[0] - T_('wave-.3')); a = c01(u / .5) * (1 - Z('end', .8)); v = c01(u / 3.5); yl = mix(1.6, -9.4, v ** .85); yr = 1.6 + 4.2 * u; A = mix(.35, 1.30, v ** 2) * (1 - c01((u - 3.5) / 1.6) * .8); z = z + a * (A * np.exp(-((y - yl) / mix(1.9, 1.1, v)) ** 2) + .34 * np.exp(-((y - yr) / 1.9) ** 2) - .30 * np.exp(-((y - 1.6) / 2.4) ** 2) * (1 - v))
    return z


NS = 72
def slab_(u):
    """Points of the moving mud: y stations, bottom and top."""
    a, b = ends(u); v = np.linspace(0, 1, NS); y = a + (b - a) * v; h0 = HS * bmp(y); c = c01((u - .35) / 1.2); A = 6.2 * (1 + 1.5 * c01((u - .5) / 2.5)); hh = A / (b - a) * (np.sin(math.pi * v ** 1.6) ** .75) * (1 + c * (.12 * np.sin(15 * v + 4 * u) + .05 * np.sin(33 * v - 6 * u))); st = c01((u - 5.2) / 2.0); hh = mix(hh, .30 * np.sin(math.pi * v) ** .4, st); top = mix(bed0(y), bedn(y, u) + hh, sst(u / .7)); lo = bedn(y, u) - .02; return np.minimum(y, YH - .006), lo, np.maximum(top, lo + .001)


def build():
    global G, sea, sl, shp, hs, sv, trs
    ys = np.unique(np.concatenate([grid(YL, YH, step=.30)])); G = Ground(ys, W, [lambda y: bed0(y) - .55 - 1.9 * np.exp(-((np.asarray(y) + 1.6) / 4.2) ** 2) - .15, lambda y: bed0(y) - 3.4 - .2 * np.sin(np.asarray(y) * .5)], ['mud', 'clay2', 'rock'], ZB, surf=bed0, skin=.0, tops=['sand2', 'grass'], topm=lambda x, y: np.where(y < -8.95, 1, 0)); G.stones(18, lambda y, z: z > bed0(y) - 3.6, (.12, .32), z1=-4.)
    y = np.linspace(-10.7, YH - .004, 100); sea = Water('sea', y, bed0(y), W - .02, amp=.06, level=0.); q, lo, hi = slab_(.0); n = NS; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; sl = Dyn('sl', np.concatenate([np.stack([np.full(n, .014), q, lo], -1), np.stack([np.full(n, .014), q, hi], -1)]), F, [C['cl2']])
    shp = ship('shp', 4.6, 1.5, 'navy'); hs = [house(f'hs{i}', 2.0, 1.7, 1.2, w_, 'roof') for i, w_ in enumerate(('cream', 'white', 'terra'))]; sv = ship('sv', 3.4, 1.3, 'red', False); G.plants('t -5.0 -10.4 .6, s -1.6 -10.9 .5, t -10.6 -10.3 .7')


def pose(t):
    u = tau(); g = grown(); y = G.y_; T = bedn(y, u) - (1 - g) * 1.15 * np.exp(-((y + 1.2) / 3.1) ** 2) * np.clip((y + 7.4) / 1.5, 0, 1); G.cut(T, key=(round(u, 3), round(g, 3))); ty = sea.ys; top = seatop(ty, t); T2 = bedn(ty, u) - (1 - g) * 1.15 * np.exp(-((ty + 1.2) / 3.1) ** 2) * np.clip((ty + 7.4) / 1.5, 0, 1); sea.set([top, np.minimum(T2, top - .01)])
    q, lo, hi = slab_(u); vis(sl.o, u > .004); sl.set(np.concatenate([np.stack([np.full(NS, .014), q, lo], -1), np.stack([np.full(NS, .014), q, hi], -1)]))
    ys_ = 3.6; z = float(seatop(np.array([ys_]), t)[0]); dz = float(seatop(np.array([ys_ + .8]), t)[0] - seatop(np.array([ys_ - .8]), t)[0]) / 1.6; shp.location = (-7.6, ys_, z + .30); shp.rotation_euler = (0, 0, math.pi / 2 - .35); shp.rotation_euler.y = -dz * .6; grow(shp, .85)
    for o, (x, yy) in zip(hs, ((-3.2, -10.0), (-6.4, -9.9), (-9.4, -10.1))): o.location = (x, yy, float(bed0(yy)) - .05); grow(o, .62)
    k = Z('sonar', .6) if ON('sonar') else 0.; sv.location = (-1.4, mix(-3.4, 1.2, Z('sonar', 6.)), .26 + .04 * math.sin(t * 1.4)); sv.rotation_euler.z = math.pi / 2; grow(sv, .9 * k)


def overlay(p):
    t = p.t; X = .06; u = tau(); f = FD('river', 'ang-.4')
    if f > 0 and not HK():
        y = np.linspace(-11.0, -2.0, 60); z = np.where(y < -8.6, bed0(y) + .10, -.35 - .10 * (y + 8.6)); p.flow(p.S(y, z, X), 26, .16, 7.5, OR, f)
        for i in range(9): v = -6.2 + 1.0 * i; p.flow(p.S([v, v + .25, v + .5], [-.55, mix(-.5, float(bed0(v + .25)), .5), float(bed0(v + .5)) - .1], X), 5, .30, 6, OR, FD('edge-.8', 'ang-.4') if ON('edge-.8') else f * .6, ph=.13 * i)
    p.tg('river', (-7.9, 2.6), 'river', 'ang-.4'); p.tg('edge', (-1.4, -4.7), 'edge+.6', 'ang-.4'); f = FD('ang', 'quake-.3')
    if f > 0: p.line(p.S([-3.2, 7.2], [bed0(-3.2) + .10, bed0(-3.2) + .10], X), WH, 6, f, (18, 14), 0); p.line(p.S(np.linspace(-3.0, 5.6, 40), bed0(np.linspace(-3.0, 5.6, 40)) + .06, X), YEL if 'YEL' in globals() else OR, 9, f, None, 3)
    p.tg('ang', (3.6, -1.0) if False else (5.2, -.95), 'ang+.2', 'quake-.3'); p.tg('steep', (6.6, -7.9) if False else (6.6, -8.7), 'ang+.4', 'quake-.3'); p.tg('weak', (-2.2, -5.0), 'weak', 'go-.1'); f = FD('weak-.2', 'go')
    if f > 0:
        r = np.random.default_rng(4)
        for _ in range(34):
            y = float(r.uniform(-4.6, 4.0)); z = float(bed0(y)) - .25 - float(r.uniform(0, 1.3)); p.dot(p.S(y, z, X)[0], 5.5, (.35, .62, .90), f * .9)
    f = FD('quake', 'cloud-.2')
    if f > 0: p.waves((X, 2.2, -8.6), f, RED, r=430, sp=.7, n=4)
    p.tg('quake', (2.2, -8.6), 'quake', 'cloud-.3'); p.tg('go', (4.8, -1.6) if False else (3.4, -.9), 'go', 'cloud-.3'); a, b = ends(u); f = FD('go', 'cloud-.1')
    if f > 0: v = np.linspace(-.6, 3.4, 20); p.curve(p.S(v, bed0(v) + .55, X), RED, 15, f, 2.5)
    p.tg('cloud', (4.2, -1.2), 'cloud+.3', 'cut'); f = FD('cloud-.6', 'wave-.6') if ON('cloud-.6') else 0.
    if HK(): f = 0.
    if f > 0:
        for i, y in enumerate(CB):
            q = p.S(y, float(bed0(y)) + .10, X)[0]; p.dot(q, 17, WH, f); p.dot(q, 12, NAVY, f); tc = cutat(y)
            if t > tc: p.cross(q + np.array([0, -74]), 26 * pop(t, tc), f)
    p.tg('cab', (8.4, -8.75), 'cloud-.4', 'wave-.6'); [p.dust(T_('cloud') + .8 * k, [(X, min(ends(tau_at(p, k))[1], 10.6), float(bed0(min(ends(tau_at(p, k))[1], 10.6))) + .9)], 1.4, .9, k + 3, 60, (.80, .70, .55)) for k in range(12) if ON('cloud')]
    p.tg('wave', (-5.6, 2.9), 'wave+1.4', 'end'); f = FD('wave', 'end')
    if f > 0 and ON('wave+.3'): v = c01((NOW[0] - T_('wave-.3')) / 3.5); y0 = mix(1.6, -9.4, v ** .85); (p.arrow(p.S(y0 + 2.2, 1.75, X)[0], p.S(y0 + .2, 1.75, X)[0], RED, 16, f * c01((1 - v) * 6)))
    f = FD('sonar+.4', 'never') if False else (Z('sonar+.4', .5) if ON('sonar+.4') else 0.)
    if f > 0:
        y = mix(-3.4, 1.2, Z('sonar', 6.)); a_ = y - 2.0; b_ = y + 2.0; v = np.linspace(a_, b_, 14); p.poly(np.concatenate([p.S([y], [-.1], X), p.S(v, bedn(v, u) + .02, X)]), BLUE if False else (.75, .92, 1.), .42 * f, WH, 3, f)


def tau_at(p, k): c, d, x = T_('cloud'), T_('cut'), T_('cloud') + .8 * k; a = U0(); return a + (1.72 - a) * (x - c) / (d - c) if x < d else 1.72 + (x - d) * .62
