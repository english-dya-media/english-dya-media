"""Why do these trees bend? Soil creep: seasonal heave and settlement, displacement with depth, sabre-shaped trunks, other signs."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '57_leaning_trees'; SEED = 57; FLOOR = -4.; TITLE_FRONT = True
YL, YH, W, ZB, TA, DS = -10.6, 10.6, 12.4, -8.2, math.tan(math.radians(23)), 1.9
def surf(y): y = np.asarray(y, float); return np.interp(y, [YL, -7.4, 8.4, 11], [-3.5, -3.3, -3.3 + 15.8 * TA, -3.3 + 15.8 * TA + .5])
rock = lambda y: surf(y) - DS * np.interp(y, [YL, -6, 11], [.75, 1, 1.05]) + .12 * np.sin(np.asarray(y) * .8)
N_ = np.array([-math.sin(math.radians(23)), math.cos(math.radians(23))]); TR = [(-1.6, -4.4, 5.2), (-3.8, -.2, 5.6), (-1.2, 3.2, 5.0), (-6.4, 2.6, 5.4), (-6.8, -3.4, 5.0), (-9.8, .6, 5.6), (-9.6, 5.6, 5.0)]
LABELS = dict(creep=('Creeps a few mm a year', 'or'), firm=('Firm ground', ''), swell=('Swells: out', 'blue'), drop=('Dries: down', 'or'), light=('Grows to the light', 'gr'), tip=('Tips downhill', 'red'), sabre=('Bent like a sabre', 'navy'), fence=('Leaning fence', 'navy'), wall=('Cracked wall', 'red'), pole=('Leaning pole', 'navy'), fast=('Speeding up?', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.1, 21.4), (-1.0, 1.0, 9.4), top=[(-W, YH, 9.5), (0, YH, 5)], cy=1040)
    t = hook(s, "All these trees lean the same way. | No storm did this. | The ground did.", 'Why do these<br>trees bend?')
    t = beat(s, t, 'Very slowly', 'The soil crawls', "On many slopes, the top layer of soil | creeps downhill, | a few millimeters every year.", 'B', firm=(0, .4), creep=(1, 0))
    t = beat(s, t, 'But why?', 'Out, and down', "When the soil gets wet or freezes, | it swells straight out from the slope. | When it dries or thaws, | it drops straight down.", 'C', swell=(1, 0), drop=(3, 0))
    t = beat(s, t, 'Again and again', 'A tiny step', "Every cycle leaves it | a tiny step further down.", cyc=(0, -.2)); t += .9
    t = beat(s, t, 'The tree', 'It looks for light', "So the young tree tips over, | but it keeps growing upward. | Year by year, its trunk becomes a curve.", 'B', tip=(0, .2), light=(1, 0), sabre=(2, .3)); t += .4
    t = beat(s, t, 'Other signs', 'Look around', "Leaning fences and poles, | and cracked garden walls, | tell the same story.", fence=(0, 0), pole=(0, .7), wall=(1, .1))
    t = beat(s, t, 'Is it dangerous?', 'Watch the speed', "Creep is slow, and usually harmless. | But if it speeds up, | take it seriously.", fast=(1, 0))
    close(s, t, "These trees have been measuring the slope | for fifty years.", 'Trees keep<br>the record')
    pops(s, 'firm creep swell drop tip light sabre fence pole wall fast'); s.sound('rumble', s.E['fast'], 1.4, .22)


def cre():
    """0 = straight, 1 = the state of today."""
    if HK(): return 1 - Z('rew+.1', .9)
    return .30 * Z('creep', 2.2) + .70 * Z('tip', 3.6) + .12 * Z('fast', 1.4)
def young(): return 1. - .42 * Z('rew+.1', .9) if HK() else .58 + .42 * Z('light', 2.6)
def breath():
    """Swelling normal to the slope, steps downhill (zoomed view)."""
    if HK(): return 0., 0.
    a = Z('swell', .9) - Z('drop', .8); n = 0; c = T_('cyc')
    for i in range(3): a += ez(NOW[0], c + .75 * i, .32) - ez(NOW[0], c + .75 * i + .36, .32); n += ez(NOW[0], c + .75 * i + .36, .32)
    return a, Z('drop', .8) + n


def build():
    global G, trees, fen, poles, wl, hs
    ys = grid(YL, YH, step=.32); G = Ground(ys, W, [rock], ['soil', 'rock'], ZB, surf=surf, topm=None)
    trees = []
    for i, (x, y, h) in enumerate(TR):
        b = B(); n = 26; zz = np.linspace(-.5, h * .72, n); [b.cyl((0, 0, a), (0, 0, c), mix(.17, .09, k / n), C['bark'], 12, mix(.17, .09, (k + 1) / n), cap=False) for k, (a, c) in enumerate(zip(zz, zz[1:]))]; r = np.random.default_rng(i)
        for q, rr, zq in ((0, 0, .80), (.6, .20, .62), (2.5, .22, .66), (4.4, .20, .60), (5.4, .12, .72)): b.ball((h * rr * math.cos(q), h * rr * math.sin(q), h * zq), h * .20, C[('leaf', 'leaf2')[i % 2]], 18, 11)
        o = b.build('tree'); o.location = (x, y, float(surf(y)) - .02); trees.append((o, Soft(o), y, h))
    fen = []; [fen.append((B().box((0, 0, .45), (.13, .13, 1.3), C['wood']).build('fp'), x)) for x in np.arange(-.3, -W + .3, -1.35)]; fr = B(); [fr.box((-W / 2 + .1, 0, z), (W - .6, .06, .11), C['wood']) for z in (.5, .9)]; fen.append((fr.build('fr'), 0)); poles = []
    for x in (-3.0, -10.4): b = B(); b.cyl((0, 0, -.4), (0, 0, 5.4), .13, C['bark'], 12, .09); b.box((0, 0, 4.9), (.12, 1.7, .12), C['bark']); [b.cyl((0, q, 4.95), (0, q, 5.15), .06, C['white'], 8) for q in (-.7, 0, .7)]; o = b.build('pole'); poles.append((o, x))
    wl = slab('wl', -7.3, -6.8, -4.4, -1.9, 'stone', .04, -W + .02); hs = house('hs', 4.4, 4.2, 2.3, 'cream', 'roof'); hs.location = (-6.2, -.0, 0); vis(hs, True); hs.location = (-7.0, -9.0 + .4, -3.42); G.stones(26, lambda y, z: False, (.14, .42)); G.plants('s -2.4 7.4 .7, t -5.0 6.6 .7, s -11.0 -5.4 .6, a -10.4 -9.4 .4')


def pose(t):
    k = cre(); a, n = breath(); d = np.array([-math.cos(math.radians(23)), -math.sin(math.radians(23))]); G.cut(lambda y: surf(y) + .16 * a * np.interp(y, [YL, -7.2, -6.6, 11], [0, 0, 1, 1])); g = young()
    for o, S, y, h in trees: S.move(lambda V: (V.__setitem__((slice(None), 1), V[:, 1] - 1.55 * k * (1 - np.exp(-np.clip(V[:, 2], 0, None) / 1.05)) - .10 * k * np.clip(V[:, 2], 0, None)), V)[1]); o.scale = (g,) * 3; y1 = y - .34 * k - .04 * n; o.location.y = y1; o.location.z = float(surf(y1)) - .02 + .16 * a
    for o, x in fen: y = 5.9 - .3 * k; o.location = (x, y, float(surf(y)) - .05); o.rotation_euler.x = .40 * k
    for i, (o, x) in enumerate(poles): y = (8.0, 7.6)[i] - .2 * k; o.location = (x, y, float(surf(y)) - .05); o.rotation_euler.x = (.20, .13)[i] * k
    wl.rotation_euler.x = .10 * k; wl.location.y = -7.3 - .10 * k


def overlay(p):
    t = p.t; k = cre(); a, n = breath(); y = np.linspace(-6.4, YH, 40); f = FD('creep', 'swell-.8', .4, .3); p.tg('firm', (5.6, -1.4), 'firm', 'swell-.8'); g = .5 + .5 * math.sin(t * 2)
    for y0 in (-4.6, .4, 5.4): z0 = float(surf(y0)) - .85; p.arrow(*p.S([y0 + .9, y0 - .7], [z0 + .9 * TA, z0 - .7 * TA]), OR, 19, f)
    p.tg('creep', (-5.0, 3.6), 'creep+.2', 'swell-.8')
    if (f := FD('swell-.9', 'tip-.4', .4, .4)) > 0:                                 # grains that ride up and down
        for j, y0 in enumerate((-4.2, -2.6, -1.0, .6, 2.2)):
            P0 = np.array([y0, float(surf(y0)) - .28]); st = np.array([-.30, -.30 * TA]); q = P0 + st * n + N_ * .62 * a; tr = [P0 + st * i for i in range(5)]
            path_ = [];
            for i in range(int(min(4, math.ceil(n + (a > .02) - 1e-6)))): path_ += [tr[i], tr[i] + N_ * .62]
            path_ += [q]; len(path_) > 1 and p.line(p.S(*np.array(path_).T), WH, 5, f * .9, (9, 9), 0); p.dot(p.S(*q)[0], 15, (.55, .33, .18), f, 5)
    for y0 in (-3.4, 1.4): z0 = float(surf(y0)); q = np.array([y0, z0 + .15]); p.ar(tuple(q), tuple(q + N_ * 1.6), 'swell', 'drop-.1', BLUE, 19); p.ar((y0 - .5, z0 + 1.7), (y0 - .5, z0 + .1), 'drop', 'cyc-.1', OR, 19)
    p.tg('swell', (-3.2, 3.9), 'swell+.1', 'drop-.1'); p.tg('drop', (-3.2, 3.9), 'drop+.1', 'cyc'); d = np.array([-math.cos(math.radians(23)), -math.sin(math.radians(23))]); q = np.array([1.6, float(surf(1.6)) - 1.15]); p.ar(tuple(q), tuple(q + 3.6 * d), 'cyc+.2', 'tip-.4', RED, 24, .1, 2.0)
    x, y1, h = -1.6, -4.4 - .34 * k, 5.2; z1 = float(surf(y1)); X = x + .3; p.ar((y1 + 1.5, z1 + 2.8), (y1 - .3, z1 + 2.8), 'tip', 'light+.2', RED, 18, X); p.tg('tip', (y1 + 3.6, z1 + 3.0), 'tip+.1', 'light', X); p.ar((y1 - 3.3, z1 + 2.6), (y1 - 3.3, z1 + 5.0), 'light', 'fence-.2', GR, 20, X); p.tg('light', (y1 - 1.8, z1 + 6.6), 'light+.1', 'sabre+.1', X); u = np.linspace(0, h * .62, 20) * young(); f = FD('sabre', 'fence-.1'); p.glow(p.S(y1 - 1.55 * k * young() * (1 - np.exp(-u / 1.05 / young())) - .1 * k * u, z1 + u, X), RED, 9, f); p.tg('sabre', (y1 - .6, z1 + 6.9), 'sabre+.2', 'fence-.1', X)
    p.lab('fence', (0, 5.5, float(surf(5.5)) + .8), (2.6, 7.2), 'fence', 'fast-.2'); p.lab('pole', (-3, 7.0, float(surf(7.6)) + 4.2), (6.0, 9.6), 'pole', 'fast-.2'); f = FD('wall', 'fast', .1, .3); p.crack(p.S([-7.2, -7.0, -7.35, -7.1], [-1.95, -2.5, -3.0, -3.7], .1), eo(t, T_('wall'), .5), f, NAVY, 8); p.lab('wall', (.1, -7.0, -2.4), (-6.8, .8), 'wall+.2', 'fast-.1')
    [p.ar((y0 + 1.2, float(surf(y0)) - .7 + 1.2 * TA), (y0 - 1.4, float(surf(y0)) - .7 - 1.4 * TA), 'fast', 'end+.1', RED, 26) for y0 in (-3.4, 2.4)]; p.tg('fast', (-4.8, 4.2), 'fast+.1', 'end+.1')
