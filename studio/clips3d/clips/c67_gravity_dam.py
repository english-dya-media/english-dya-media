"""Uplift under a gravity dam: weight, water push, water in the cracks of the rock, grout curtain, drains into a gallery, daily measurements."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '67_gravity_dam'; SEED = 67; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, WL, HC = -10.2, 10.2, 12.4, -6.2, 6.3, 7.2; U0, D0 = -2.6, 3.7; GY0, GY1, GZ0, GZ1 = -1.85, -.75, .55, 2.05
dn = lambda y: 6.35 - (y + 1.3) * (6.35 / (D0 + 1.3))
LABELS = dict(w=('Its weight', 'navy'), push=('The lake pushes', 'red'), crack=('Cracks in the rock', 'or'), up=('Water pushes up', 'red'), light=('A third lighter', 'red'), cur=('Cement curtain', 'gr'), drain=('Drains', 'blue'), gal=('Tunnel in the dam', 'navy'), meas=('Every drop is measured', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.0, 21.4), (.3, -.6, 10.6), top=[(-6, -2, HC + .6)], cy=1060)
    t = hook(s, "This dam weighs as much | as a thousand jumbo jets. | And still, water can lift it.", 'Can water<br>lift a dam?')
    t = beat(s, t, 'What holds it', 'Just its weight', "A concrete dam like this | holds back the whole lake | with nothing but its weight.", 'B', w=(0, .3), push=(1, -.1))
    t = beat(s, t, 'But', 'A secret path', "But rock has cracks. | Under the dam, lake water squeezes in, | and pushes up.", 'C', crack=(0, .3), up=(2, 0)); t = max(t, s.E['up'] + 1.4)
    t = beat(s, t, 'And then', 'It gets lighter', "The dam doesn't float away. | But it loses a third of its weight. | And its weight is all it has.", 'B', light=(1, .1))
    t = beat(s, t, 'A hard lesson', '1895', "In eighteen ninety-five, a dam in France broke. | Its builders had not counted this push.", old=(0, 0))
    t = beat(s, t, 'The cure', 'A curtain', "So today, a row of deep holes | is filled with cement. | A curtain against the water.", 'C', cur=(0, .3)); t = max(t, s.E['cur'] + 2.4)
    t = beat(s, t, 'And', 'A way out', "What still gets through | runs up the drains, | into a small tunnel inside the dam.", drain=(0, .3), gal=(2, 0))
    t = beat(s, t, 'Every day', 'Count the drops', "Someone walks through it, | and measures how much water comes.", walk=(0, .1), meas=(1, .1))
    close(s, t, "Don't fight the water. | Show it the way out.", 'Show the water<br>the way out')
    pops(s, 'w push crack up light cur drain gal meas'); s.sound('water', s.E['push'], 2.0, .16); s.sound('water', s.E['crack'], 2.6, .14); s.sound('rumble', s.E['old'], 1.4, .25); s.sound('drill', s.E['cur'], 2.0, .13); s.sound('water', s.E['drain'], 3.0, .14)


def build():
    global G, lake, riv, cur, dr, tr, wk, lamp_, ppl, ed
    G = Ground(grid(YL, (U0,), (D0,), YH, step=.45), W, [-3.4], ['rock', 'rock'], ZB, surf=lambda y: np.where(y < U0, 0, np.where(y > D0, -.05, 0)), skin=lambda y: np.where(y > D0 + 1.6, .22, .02), tops=['rock', 'grass'], topm=lambda x, y: np.where(y > D0 + 2.6, 1, 0)); G.stones(14, None, (.10, .24), z1=-1.2)
    full = [(U0, -.1), (D0, -.1), (D0, 0), (-1.3, 6.35), (-1.3, HC), (U0, HC)]; extrude('db', full, -W, -1.7, 'conc')
    for n, q in dict(l=[(U0, -.1), (GY0, -.1), (GY0, HC), (U0, HC)], b=[(GY0, -.1), (GY1, -.1), (GY1, GZ0), (GY0, GZ0)], a=[(GY0, GZ1), (GY1, GZ1), (GY1, dn(GY1)), (-1.3, 6.35), (-1.3, HC), (GY0, HC)], r=[(GY1, -.1), (D0, -.1), (D0, 0), (GY1, dn(GY1))]).items(): extrude('d' + n, q, -1.72, .02, 'conc')
    y = np.linspace(YL + .004, U0 - .01, 30); lake = Water('lake', y, 0 * y - .02, W, level=WL, amp=.05); y = np.linspace(D0 + .02, YH - .004, 24); riv = Water('riv', y, 0 * y - .08, W, level=.34, amp=.04)
    cur = slab('cu', -2.42, -2.18, -4.9, -.02, 'grout', .035, -W, 't'); dr = [rod(f'dr{k}', .085, C['white'], 14) for k in range(4)]; wk = people(1)[0]; b = B(); [b.box((-.25 - .7 * k, (GY0 + GY1) / 2, GZ1 - .06), (.30, .22, .06), C['white']) for k in range(2)]; b.build('lamps')
    b = B(); [b.box((-W / 2, y_, HC + .20), (W, .07, .40), C['conc2']) for y_ in (U0 + .06, -1.36)]; b.build('rail'); tr = Traffic(W, (-1.95, 1.8, 2.0, '#e4472e'), (-1.95, 1.8, 9.0, '#f1e3c6', True)); G.plants('f -9.4 8.4 1.0, a -8.0 9.6 .7, f -10.8 9.6 1.2, b -5.4 9.5 .7, s -3.0 9.4 .8, f -11.2 7.2 1.0')


def pose(t):
    tr.run(HC + .02, 1., size=.62); k = 1. if HK(.6) else 0. if HK() or not ON('cur') else Z('cur', 2.0); axis_(cur, k); d = 1. if HK(.6) else 0. if HK() or not ON('drain-.3') else Z('drain-.3', .8)
    for i, o in enumerate(dr): bar(o, (.05 - 1.5 * 0, -1.3 + .0, GZ0) if i == 0 else (-3.2 * i, -1.3, GZ0), (.05 if i == 0 else -3.2 * i, -1.3, GZ0 - (GZ0 + 4.0) * d), d > .02 and i == 0)
    w = 0 if HK() else IO('walk-.1', 'end+4', .4, .3); u = 0 if HK() else c01((t - T_('walk')) / 6.0); put(wk, mix(-1.5, -.25, min(1, u * 1.6)), -1.3, GZ0, 0., .66 * w)
    if hasattr(lake, 'level'): lake.level(WL + .03 * math.sin(t * 1.4)); riv.level(.30)


CR = [((-2.6, -.10), (-1.2, -.42), (.4, -.30), (2.0, -.52), (3.7, -.12)), ((-3.4, -.05), (-2.2, -1.2), (-.6, -1.6), (1.4, -1.2), (3.2, -1.7), (4.6, -1.1)), ((-4.6, -.05), (-3.4, -2.2), (-1.0, -2.9), (1.8, -2.5))]
def overlay(p):
    t = p.t; p.tg('w', (1.0, 1.1), 'w', 'crack-.2'); [p.ar((y, 5.0 - .9 * (y + 1.4)), (y, 3.4 - .9 * (y + 1.4)), 'w', 'crack-.3', NAVY, 22) for y in (-.6,)]; p.ar((.6, 3.0), (.6, 1.8), 'w', 'crack-.3', NAVY, 22)
    for z, L in ((5.2, .8), (3.6, 1.5), (2.0, 2.2), (.6, 2.8)): p.ar((U0 - .15 - L, z), (U0 - .1, z), 'push', 'crack-.3', RED, 17)
    p.tg('push', (-6.7, 5.2), 'push+.2', 'crack-.3')
    a = FD('crack-.1', 'end+.2'); g = Z('crack', 1.4)
    for i, q in enumerate(CR): p.crack(p.S([c[0] for c in q], [c[1] for c in q], .06), c01(g * 1.4 - .2 * i), a, NAVY, 5 if i else 6)
    a = FD('crack+.7', 'cur+1.0'); q = CR[0]; p.flow(p.S([c[0] for c in q], [c[1] for c in q], .08), 20, .28, 9, BLUE, a); q = CR[1]; p.flow(p.S([c[0] for c in q], [c[1] for c in q], .08), 16, .22, 8, BLUE, a)
    p.tg('crack', (1.4, -3.4), 'crack+.2', 'up-.2')
    for y, L in ((-2.2, 1.7), (-1.1, 1.4), (0, 1.1), (1.1, .85), (2.2, .6), (3.2, .42)): p.ar((y, -.35 - L), (y, -.28), 'up', 'cur-.3', RED, 17)
    p.tg('up', (1.6, -2.9), 'up+.2', 'light-.1'); p.tg('light', (1.0, 1.3), 'light', 'cur-.3'); p.lab('cur', (.1, -2.3, -3.9), (-5.2, -5.0), 'cur+.6', 'drain-.2'); p.tg('drain', (1.0, -3.4), 'drain+.2', 'end-.1'); a = FD('drain+.3', 'end+.3'); p.flow(p.S([-1.3, -1.3], [-3.8, GZ0], .16), 10, .45, 9, BLUE, a); a2 = FD('drain', 'end+.2'); q = CR[1]; p.flow(p.S([-2.0, -1.65, -1.35], [-1.25, -1.35, -1.42], .1), 4, .4, 7, BLUE, a2)
    p.lab('gal', (.1, GY1 + .02, 1.7), (3.6, 3.2), 'gal', 'meas-.2'); p.tg('meas', (3.6, 3.6), 'meas', 'end')
