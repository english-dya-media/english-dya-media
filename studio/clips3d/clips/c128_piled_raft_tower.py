"""Piled raft of a skyscraper: raft alone sinks and may lean, piles alone need many, both share the load, shaft friction in weak rock, longer piles in the middle for even settlement (Burj Khalifa: 3.7 m raft, about 190 piles, 50 m)."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['wr1'] = flat('c_wr1', '#e0c594', .95, .12, .7, 0, .35, 3.); C['wr2'] = flat('c_wr2', '#cdb189', .95, .12, .7, 0, .35, 3.); C['wr3'] = flat('c_wr3', '#b9a184', .95, .12, .7, 0, .35, 3.)
else: from ov import *
FILE = '128_what_holds_a_skyscraper'; SEED = 128; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -13.0; RW, RZ0, RZ1 = 4.5, -1.55, -.25; PY = np.linspace(-3.9, 3.9, 7); PX = np.linspace(-3.9, 3.9, 13)
LABELS = dict(raft=('Concrete plate', 'navy'), thick=('3.7 m thick', ''), sink=('It sinks too much', 'red'), lean=('And it could lean', 'red'), many=('Far too many piles', 'red'), pt=('The plate takes a part', 'or'), pl=('The piles take the rest', 'red'), fric=('Held by the sides', 'gr'), len_=('50 m', 'navy'), long=('Longer in the middle', 'gr'), even=('It sinks evenly', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.2, 20.4), (0, -6.6, 11.6), top=[(-1, 0, 13.6)], cy=1080)
    t = hook(s, "The tallest building in the world | has no hard rock below it, only weak sandstone. | So what holds it up?", 'What holds<br>a skyscraper?')
    t = beat(s, t, 'First idea', 'One thick plate', "A thick concrete plate spreads the weight. | But alone, it would sink too much. | And a tower must never lean.", 'B', raft=(0, .3), sink=(1, 0), lean=(2, 0)); t = max(t, s.E['lean'] + 2.2)
    t = beat(s, t, 'Second idea', 'Only piles', "Piles go down deep. | But if they had to carry everything, | you'd need far too many of them.", piles=(0, .1), many=(2, 0)); t = max(t, s.E['many'] + 1.8)
    t = beat(s, t, 'The answer', 'Both together', "So both work together. | The plate presses on the ground and takes a part of the load, | and the piles take the rest.", both=(0, 0), pt=(1, .4), pl=(2, 0)); t = max(t, s.E['pl'] + 2.0)
    t = beat(s, t, 'And the piles?', 'Held by their sides', "The piles don't stand on anything hard, either. | The ground holds them by their sides, | all along fifty meters.", 'C', fric=(1, 0), len_=(2, 0)); t = max(t, s.E['len_'] + 1.9)
    t = beat(s, t, 'One more trick', 'Longer in the middle', "In the middle, the ground would sink the most. | So for many towers, the piles there are longer. | Then everything sinks evenly.", 'B', bowl_=(0, .4), long=(1, .4), even=(2, 0)); t = max(t, s.E['even'] + 1.9)
    close(s, t, "Every tower sinks a little. | The art is to let it sink straight.", 'It may sink.<br>But straight.')
    pops(s, 'raft sink lean many pt pl fric len_ long even'); s.sound('rumble', s.E['sink'], 1.8, .50); s.sound('drill', s.E['piles'], 1.8, .28); s.sound('rumble', s.E['both'], 1.0, .28); s.sound('drill', s.E['long'], 1.2, .24)


def sk():
    """(settlement, lean in degrees)."""
    if HK(.4) or not ON('sink-.2') or ON('piles-.2'): return 0., 0.
    e = 1 - (Z('piles-.7', .5) if ON('piles-.7') else 0.); return 1.05 * Z('sink-.2', 1.8) * e, 3.4 * (Z('lean-.1', 1.2) if ON('lean-.1') else 0.) * e
def pcount():
    """Lengths of the 13 pile places."""
    L = np.zeros(13); m = np.arange(13) % 2 == 0
    if HK(.4): k = 1 - (Z('rew+.05', .3) if ON('rew+.05') else 0.); L[m] = 8.4 * k; return L
    if ON('piles'):
        k = Z('piles', 1.6); q = 1. if not ON('both') else 1 - Z('both', .5); L[m] = 8.4 * k; L[~m] = 8.4 * k * q
        if ON('long'): c = 1 - np.abs(np.linspace(-1, 1, 13)); L[m] = 8.4 + (Z('long', 1.4) * (2.4 * c[m] - 1.0))
    return L
def bw():
    if not ON('bowl_') or HK(): return 0.
    return Z('bowl_', 1.0) * (1 - (Z('even-.2', 1.0) if ON('even-.2') else 0.))


def build():
    global G, tw, rf, ps, ppl, tr
    ys = np.unique(np.concatenate([grid(YL, (-RW - .3,), (RW + .3,), YH, step=.38)])); G = Ground(ys, W, [lambda y: -1.9 + .1 * np.sin(y * .7), lambda y: -5.0 + .16 * np.sin(y * .5), lambda y: -8.6 + .16 * np.sin(y * .4 + 1)], ['sand', 'wr1', 'wr2', 'wr3'], ZB, surf=0., skin=.10, tops=['pav', 'grass'], topm=lambda x, y: np.where(np.abs(y) > 7.4, 1, 0)); G.stones(22, lambda y, z: abs(y) < RW + .4, (.10, .30), z1=-2.)
    tw = empty('tw'); z = 0.
    for i, (w_, n, c) in enumerate(((6.4, 3, 4), (5.0, 4, 3), (3.7, 4, 3), (2.5, 3, 2))): o = tower(f't{i}', w_ * .8, w_, n * .98, ('sky', 'white', 'sky', 'white')[i], n, max(2, c - 1), c, 'conc2', hut=False); o.parent = tw; o.location = (-3.2, 0, z); z += n * .98 + .26
    sp = B().cyl((-3.2, 0, z - .1), (-3.2, 0, z + 2.6), .16, C['white'], 14, .03).build('sp', tw); rf = slab('rf', -RW, RW, RZ0, RZ1, 'conc', .02, -7.8); rf.parent = tw; tw.location = (0, 0, RZ1); rf.location = (0, -RW, RZ0 - RZ1); ps = [halfcyl(f'pi{i}', .17, 'conc2', 18) for i in range(13)]; [o.location.__setitem__(slice(0, 2), (.016, float(y))) for o, y in zip(ps, PX)]; ppl = people(2); tr = Traffic(W, (8.4, 1., 0., '#e4472e')) if False else None; G.plants('a -3.0 -8.8 .9, t -7.2 -9.0 1.0, a -5.6 8.8 .9, s -1.8 8.6 .8, f -11.2 9.0 1.0')


def pose(t):
    s_, a = sk(); th = math.radians(a); tw.location = (0, 0, RZ1 - s_); tw.rotation_euler.x = -th; y = G.y_; pr = np.where(np.abs(y) < RW, 1. , np.exp(-((np.abs(y) - RW) / 1.2) ** 2)); b = bw() * .62 * np.exp(-(y / 3.0) ** 2); S = s_ * pr + np.where(np.abs(y) < RW, y * math.tan(th), 0.) * (s_ > 0) * 0 + b * 0; G.cut(-S, sink=S, key=(round(s_, 3), round(a, 2))); L = pcount(); h = -.02 if False else RZ0 + .01
    for i, o in enumerate(ps): zspan(o, h - max(L[i], .01), h, L[i] > .05)
    put(ppl[0], -1.2, -6.2, 0, .8, 1.); put(ppl[1], -2.4, 6.4, 0, -.8, 1.)


def overlay(p):
    t = p.t; X = .10; s_, a = sk(); L = pcount(); th = math.radians(a)
    p.lab('raft', (.1, -2.6, -.9 - s_), (-6.6, -3.2), 'raft', 'sink+.1'); p.tg('sink', (0, -3.6 - s_ * .5), 'sink+.3', 'piles-.6'); p.tg('lean', (6.6, 4.4), 'lean+.2', 'piles-.6'); f = FD('sink', 'piles-.6')
    if f > 0: [p.arrow(p.S(s2 * (RW + 1.4), 1.0, X)[0], p.S(s2 * (RW + 1.4), -1.0, X)[0], RED, 17, f) for s2 in (-1, 1)]
    f = FD('lean', 'piles-.6')
    if f > 0: p.line(p.S([0, 0], [-.2, 7.0], X), WH, 7, f, (16, 12), 0); v = np.linspace(.02, .24, 12); p.curve(p.S(6.6 * np.sin(v), 6.6 * np.cos(v), X), RED, 14, f, 2.5)
    p.tg('many', (0, -11.2), 'many', 'both-.2'); f = FD('piles+1.4', 'both-.1') if ON('piles+1.4') and not HK() else 0.
    if f > 0: [p.arrow(p.S(q, -2.2, X)[0], p.S(q, -4.0, X)[0], RED, 9, f) for q in PX]
    f = FD('pt', 'fric-1.6')
    if f > 0: [p.arrow(p.S(q, RZ0 - 1.15, X)[0], p.S(q, RZ0 - .06, X)[0], OR, 14, f) for q in (PX[1::2])]
    p.tg('pt', (0, -.92), 'pt', 'fric-1.6'); f = FD('pl', 'fric-1.6')
    if f > 0: [p.arrow(p.S(q, -3.4, X)[0], p.S(q, -6.6, X)[0], RED, 17, f) for q in PX[::2]]
    p.tg('pl', (0, -7.8), 'pl', 'fric-1.6'); f = FD('fric', 'bowl_-1.0')
    if f > 0:
        for q in PX[::2]:
            for z in np.arange(-3.0, -9.2, -1.25): [p.arrow(p.S(q + s2 * .33, z - .42, X)[0], p.S(q + s2 * .33, z + .38, X)[0], GR, 9, f) for s2 in (-1, 1)]
    p.tg('fric', (0, -10.9), 'fric+.1', 'bowl_-1.0'); f = FD('len_', 'bowl_-1.0')
    if f > 0: q = 4.95; p.arrow(p.S(q, -5.4, X)[0], p.S(q, RZ0 - .05, X)[0], NAVY, 9, f); p.arrow(p.S(q, -6.2, X)[0], p.S(q, RZ0 - 8.35, X)[0], NAVY, 9, f)
    p.tg('len_', (4.95, -5.8), 'len_', 'bowl_-1.0'); f = FD('bowl_', 'end+.1')
    if f > 0: v = np.linspace(-RW - 1.6, RW + 1.6, 60); b = bw(); d = .5 + 1.35 * b * np.exp(-(v / 2.9) ** 2) + .25 * (1 - b); p.line(p.S(v, RZ0 - d, X), RED if b > .5 else GR, 10, f, None, 3); (p.arrow(p.S(0, RZ0 - .3, X)[0], p.S(0, RZ0 - 1.75, X)[0], RED, 15, f * c01(b * 2 - .6)) if b > .3 else None)
    p.tg('long', (0, -11.95), 'long+.4', 'end+.1'); p.tg('even', (0, 2.4) if False else (6.4, -3.4), 'even+.3', 'end+.1')
