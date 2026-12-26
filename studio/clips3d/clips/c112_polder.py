"""Polder: dike round a lake, pumped dry, ditches and seepage, peat shrinks and the land sinks, higher water level slows it down."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['peat'] = flat('c_peat', '#5b4636', .95, .16, 1.4); C['cowb'] = flat('c_cowb', '#2a2c30', .7); C['cowp'] = flat('c_cowp', '#e8b7a6', .7)
else: from ov import *
FILE = '112_land_below_the_sea'; SEED = 112; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.4, 11.4, 12.4, -5.4; LV, HD = 3.3, 4.7; D0, D1, D2, D3 = -8.6, -3.9, -2.5, 1.6; DT = [4.4, 9.0]
def dike(y): y = np.asarray(y, float); return np.interp(y, [-11.5, D0, D1, D2, D3, 11.5], [-1.7, -1.7, HD, HD, 0, 0])
def ditch(y): y = np.asarray(y, float); return sum(np.clip(1.0 - np.abs(y - d) / .75, 0, .72) / .72 for d in DT)
LABELS = dict(sea=('The sea', 'blue'), dike=('Dike', 'or'), clay=('Clay outside', ''), sand=('Sand inside', ''), pump=('Pump it out', 'blue'), ditch=('Ditches', 'blue'), seep=('Water seeps in', 'red'), peat=('Peat', ''), sink=('It sinks', 'red'), post=('The old level', 'navy'), wet=('Keep it wet', 'gr'), m4=('4 m below the sea', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .3, 21.4), (5.2, -.4, 11.6), top=[(-4, -3, 5.4), (-5, 3, 5.6)], cy=1075)
    t = hook(s, "These cows stand four meters below the sea. | And their feet are dry. | How does that work?", 'Land below<br>the sea')
    t = beat(s, t, 'Step 1', 'A dike all around', "First, you build a dike around a piece of water. | Clay on the outside, | sand on the inside.", 'B', dike=(0, .2), clay=(1, 0), sand=(2, 0)); t = max(t, s.E['sand'] + 1.7)
    t = beat(s, t, 'Step 2', 'Pump it empty', "Then you pump it empty, over the dike. | A few hundred years ago, windmills did that. | It took them years.", pump=(0, 0), mill=(1, 0)); t = max(t, s.E['mill'] + 2.8)
    t = beat(s, t, 'Step 3', 'Keep it dry', "Ditches collect the rain, | and the water that seeps in below the dike. | So the pumps can never stop.", ditch=(0, 0), seep=(1, 0)); t = max(t, s.E['seep'] + 3.0)
    t = beat(s, t, 'The price', 'The land sinks', "But much of this land is peat. When it's dry, it slowly turns into air. | So the land sinks, up to a centimeter every year.", 'C', peat=(0, .3), sink=(1, 0), post=(1, 1.6)); t = max(t, s.E['post'] + 2.6)
    t = beat(s, t, 'Today', 'Not too dry', "So today, the water in the ditches is often kept higher. | Wet peat stays. | And the land sinks more slowly.", wet=(0, .5)); t = max(t, s.E['wet'] + 3.2)
    close(s, t, "The sea is very patient. | It just waits behind the dike.", 'The sea waits<br>behind the dike')
    pops(s, 'dike clay sand pump ditch seep peat sink post wet'); s.sound('water', .3, 3.4, .22); s.sound('rumble', s.E['dike'], 1.8, .34); s.sound('water', s.E['pump'], 5.0, .30); s.sound('water', s.E['seep'], 2.6, .22)


def dk(): return 1. if HK(.0) else (1 - Z('rew+.5', .6) if HK(1.2) else (Z('dike', 1.6) if ON('dike') else 0.))
def lev():                                                                            # water level on the land side
    if HK(1.2): return mix(-.62, LV, Z('rew', .9))
    v = mix(LV, -.62, Z('pump+.2', 4.6)) if ON('pump+.2') else LV; return v + (.34 * Z('wet', 1.4) if ON('wet') else 0.)
def sk(): return 0. if HK() else (.95 * Z('sink', 3.6) if ON('sink') else 0.) * (1 if not ON('end-.4') else 1.)
def dry(): return 1. if HK(.3) else (1. if ON('ditch-1.0') else 0.)


def cow(name):
    b = B(); w, k = C['white'], C['cowb']; b.box((0, 0, 1.0), (1.55, .62, .74), w).box((-.2, 0, 1.12), (.62, .66, .58), k).box((.98, 0, 1.35), (.56, .38, .40), k).box((1.27, 0, 1.27), (.16, .30, .24), C['cowp']).box((.52, 0, 1.26), (.5, .5, .42), w); [b.box((x, y, .34), (.17, .17, .68), w) for x in (-.6, .6) for y in (-.2, .2)]; b.box((-.8, 0, .95), (.06, .06, .7), k).box((-.42, 0, .62), (.34, .30, .16), C['cowp']); return b.build(name, None, .06)


def build():
    global G, sea, lnd, cl, cows, mil, sail, ppl, post, bt, sun
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.array([D0, D1, D2, D3]), np.arange(3.4, 10.1, .18)])); lb = lambda y: np.where(np.asarray(y) > -1.0, 0., np.minimum(dike(y), -.0)); G = Ground(ys, W, [lambda y: np.where(np.asarray(y, float) < D0 + 1.7 / (HD + 1.7) * (D1 - D0), np.minimum(dike(y), -.0), 0.), lambda y: -1.55 + .08 * np.sin(np.asarray(y) * .8), lambda y: -3.3 + .12 * np.sin(np.asarray(y) * .5)], ['sand', 'peat', 'clay2', 'sand2'], ZB, surf=dike, skin=.0, tops=['grass', 'sand', 'peat'], topm=None); G.stones(8, lambda y, z: True and z > -3.6, (.08, .2), z1=-3.6)
    sea = Water('sea', np.linspace(YL + .004, D1 + .2, 50), dike(np.linspace(YL, D1 + .2, 50)), W - .02, amp=.08, level=LV); lnd = Water('lnd', np.linspace(D1, YH - .004, 90), dike(np.linspace(D1, YH, 90)), W - .02, x0=-.008, amp=.05, level=LV); u = np.linspace(D0 + .02, D1 + .3, 24); cl = layer('cl', u, dike(u) - .55, dike(u) + .015, 'clay', .02, -W + .04, 'grass'); cows = [cow(f'cow{i}') for i in range(4)]; ppl = people(1)
    b = B(); b.cyl((0, 0, 0), (0, 0, 3.0), 1.15, C['brick'], 8, .74).cyl((0, 0, 3.0), (0, 0, 3.75), .80, C['wood'], 12, .34).box((.98, 0, .62), (.12, .62, 1.2), C['green']); [b.box((.92 - .1 * k, 0, 1.7 + .7 * k), (.10, .34, .40), C['white']) for k in (0, 1)]; mil = b.build('mil', None, .02); mil.location = (-4.4, 2.8, 0); b = B(); b.cyl((-.5, 0, 0), (.22, 0, 0), .12, C['wood'], 12)
    for k in range(4): a = math.pi / 2 * k; d, e = np.array([0, math.cos(a), math.sin(a)]), np.array([0, -math.sin(a), math.cos(a)]); b.cyl(tuple(np.array([.2, 0, 0]) + d * .1), tuple(np.array([.2, 0, 0]) + d * 2.55), .06, C['wood'], 6); V = [np.array([.2, 0, 0]) + d * r_ + e * w_ for r_, w_ in ((.55, .06), (2.5, .06), (2.5, .58), (.55, .58))]; b.raw([tuple(v) for v in V] + [tuple(v + np.array([.03, 0, 0])) for v in V], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], C['white'])
    sail = b.build('sail'); sail.location = (-3.55, 2.8, 3.35); post = B().cyl((0, 0, -3.2), (0, 0, 1.15), .11, C['white'], 14); [post.cyl((0, 0, z), (0, 0, z + .14), .125, C['red'], 14) for z in (.0, .42, .84)]; post = post.build('post'); post.location = (-.02, 6.7, 0); bt = barge('bt', 2.2, .9, .5, 'red'); G.plants('t -9.6 6.4 .8, s -7.6 10.6 .9')


def pose(t):
    y = G.y_; k, L, s_ = dk(), lev(), sk(); D = dike(y); T = np.where((y > D0) & (y < D3), -1.7 + (D + 1.7) * k if False else np.where(D > np.interp(y, [D0, D0 + 1.2], [-1.7, 0]), np.interp(y, [D0, D0 + 1.2], [-1.7, 0]) + (D - np.interp(y, [D0, D0 + 1.2], [-1.7, 0])) * k, D), D); dc = 1. if HK() or ON('pump-1.0') else 0.; T = T - .85 * ditch(y) * dc; q = np.where(y > D3 - .4, s_ * np.clip((y - D3 + .4) / 2., 0, 1), 0.)
    G.cut(T, sink=q, key=(round(k, 3), round(s_, 3), dc), topm=lambda x, yy: np.where((yy > D0) & (yy < D3) & (k < .9), 1, np.where(yy < D0 + 1, 1, 0)))
    sea.level(LV + .03 * math.sin(t * 1.6)); yl = lnd.ys; bot = np.interp(yl, y, T - q); vis(lnd.o, True); lnd.level(L - s_ * .9 + .02 * math.sin(t * 1.8), bot); c = 1. if HK(.4) else (Z('clay-.1', .7) if ON('clay-.1') else 0.); vis(cl.o if hasattr(cl, 'o') else cl, c > .3)
    a = (-1 if HK() else 1); m = 1. if HK(.3) else (POP('mill-.1', .7) if ON('mill-.1') else 0.); grow(mil, m); grow(sail, m); lx = -s_ * .0; mil.location.z = -q[np.searchsorted(y, 2.8)]; sail.location.z = 3.35 + mil.location.z; sail.rotation_euler.x = -t * 1.3
    d = 1. if HK(.2) else (Z('ditch-.9', .6) if ON('ditch-.9') else 0.)
    for i, (o, (x, v, h)) in enumerate(zip(cows, ((-1.6, 6.6 if False else 5.9, 2.6), (-3.4, 7.8, .3), (-6.8, 6.4, 1.2), (-2.2, 10.4, 3.4)))): z = float(np.interp(v, y, T - q)); put(o, x, v, z, h + .12 * math.sin(t * .6 + i), .92 * d); o.rotation_euler.y = 0
    vis(post, ON('ditch-.9') or HK(.2)); put(ppl[0], -2.0, -3.2, HD, .9, 1. if k > .98 else 0.); bt.location = (-5.6, -9.4, LV - .14 + .04 * math.sin(t * 1.4)); bt.rotation_euler = (.03 * math.sin(t * 1.2), 0, 1.3)


def overlay(p):
    t = p.t; X = .10; L, s_ = lev(), sk()
    if HK(): a = 1 - Z('rew', .3); p.line(p.S([D1, YH - .1], [LV, LV], X), BLUE, 6, a, (18, 12), 3); p.arrow(p.S(5.6, .1, X)[0], p.S(5.6, LV - .1, X)[0], RED, 14, a); p.tag('m4', p.S(7.9, 2.0, X)[0], a, None)
    p.tg('dike', (-3.2, 6.3), 'dike+.8', 'pump-.5'); p.lab('clay', (X, -6.0, 1.75), (-7.6, 5.4), 'clay', 'pump-.5'); p.tg('sand', (-2.6, 1.4), 'sand', 'pump-.5'); f = FD('pump+.1', 'peat-1.0')
    if f > 0: p.flow(p.S([2.8, 1.9, -1.4, -3.2, -4.6, -6.0], [max(L, -.5), 1.4, HD + .5, HD + .8, HD - .3, LV + .1], .1), 20, .42 * (1 if not ON('ditch') else .5), 10, BLUE, f)
    p.tg('pump', (6.6, 4.9), 'pump', 'mill+2.6'); p.lab('ditch', (X, DT[0], -.6), (4.4, 2.8), 'ditch', 'peat-1.0'); f = FD('seep', 'peat-1.0')
    if f > 0: [p.flow(p.S([-9.6 + 1.2 * k, -6.4, -1.6, 2.4, DT[0]], [-1.9, -2.7 - .7 * k, -3.0 - .8 * k, -2.0 - .5 * k, -.9], X), 18, .20, 8, BLUE, f, ph=.4 * k) for k in range(2)]
    p.tg('seep', (-1.6, -2.2) if False else (-2.2, -4.3), 'seep+.3', 'peat-1.0'); p.tg('peat', (7.0, -1.1 - s_), 'peat', 'end+.1'); p.tg('sink', (7.4, 2.7), 'sink+.2', 'wet-.3'); [p.ar((y, 1.9), (y, .35 - s_), 'sink', 'wet-.3', RED, 16, X) for y in (3.0, 7.9)]; f = FD('post', 'end+.1')
    if f > 0: p.line(p.S([1.8, 10.6], [.0, .0], X), NAVY, 5, f, (14, 10), 3)
    p.tg('post', (3.6, .62), 'post', 'wet'); p.lab('wet', (X, DT[0], L - s_ * .9 - .05), (3.4, 2.6), 'wet', 'end+.1')
