"""Old room-and-pillar coal mine: pillars thin in water, one breaks, load moves on, roof and ground sink in a wide bowl, houses at the edge crack; cure = fill with grout."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['coal'] = flat('c_coal', '#3a3f47', .8, .16, .8, 0, .35, 3.); C['groutl'] = flat('c_groutl', '#d9d2c2', .8, .05, .9)
else: from ov import *
FILE = '62_mine_subsidence'; SEED = 62; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.4, -9.0; ZT, ZF = -5.4, -7.0; PY = [-6.6, -4.4, -2.2, 0., 2.2, 4.4, 6.6]; M0 = 8.2
bowl = lambda y: np.exp(-(np.asarray(y, float) / 4.3) ** 2)
LABELS = dict(room=('Empty rooms', 'navy'), pil=('Pillars of coal', 'navy'), water=('Water', 'blue'), thin=('Thinner every year', 'or'), load=('More load', 'red'), old=('Ground before', 'navy'), mid=('Straight down', 'gr'), edge=('Stretched: cracks', 'red'), hole=('Boreholes', 'navy'), grout=('Grout', 'or'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 21.6), (.2, -5.0, 12.6), top=[(-4, 0, 5.4)], cy=1060)
    t = hook(s, "Nobody has worked down here | for eighty years. | So why is the village above sinking?", 'The old mine<br>under the village')
    t = beat(s, t, 'Long ago', 'Rooms and pillars', "Miners took out the coal, | and left pillars of it to hold up the roof.", 'B', room=(0, .2), pil=(1, .1))
    t = beat(s, t, 'Then', 'Water and time', "The mine closed, and water came in. | Year after year, the pillars got thinner.", 'C', water=(0, .6), thin=(1, .1)); t = max(t, s.E['thin'] + 2.4)
    t = beat(s, t, 'One day', 'A pillar breaks', "When one pillar breaks, | its neighbors have to carry more. | And then they break, too.", p1=(0, .3), load=(1, 0), p2=(2, -.1)); t = max(t, s.E['p2'] + 1.6)
    t = beat(s, t, 'At the surface', 'A wide bowl', "The roof comes down, | and the ground above follows. | It sinks into a wide, flat bowl.", 'B', sink=(0, .1), old=(1, 0)); t = max(t, s.E['sink'] + 2.8)
    t = beat(s, t, 'The worst place', 'The edge', "A house in the middle goes straight down. | A house at the edge gets stretched, | and cracks.", mid=(0, .2), edge=(1, -.1), crk=(1, .8))
    t = beat(s, t, 'The cure', 'Fill it up', "So you drill down to the old rooms, | and pump them full of grout.", drill=(0, .2), pump=(1, .1)); t = max(t, s.E['pump'] + 3.0)
    close(s, t, "What we take out of the ground, | the ground doesn't forget.", "The ground<br>doesn't forget")
    pops(s, 'room pil water old mid edge'); s.sound('rumble', s.E['p1'], 1.0, .35); s.sound('rumble', s.E['p2'], 1.4, .45, 5); s.sound('rumble', s.E['sink'], 2.4, .40, 4); s.sound('drill', s.E['drill'], 1.6, .14); s.sound('water', s.E['pump'], 2.6, .20)


def sag(): return 1. if HK(.6) else (0. if not ON('sink') else Z('sink', 2.6)) if not HK() else 1 - Z('rew+.6', .4)
def br(i):
    """How far pillar i is broken (0..1)."""
    if HK(): return 1. if abs(i - 3) < 3 else 0.
    return {0: Z('p1', .5), 1: Z('p2', .5), 2: Z('p2+.7', .5)}.get(abs(i - 3), 0.)


def build():
    global G, back_, pil, rub, wat, gr, hs, ppl, rigs, rods, ed
    ed = [-M0, M0]; G = Ground(grid(YL, *walls(*ed), YH, step=.4), W, [-1.5, -5.0 + .0, -7.4], ['soil', 'weath', 'rock', 'rock'], ZB, surf=0, skin=.28, tops=['grass']); G.stones(22, lambda y, z: z > -4.6 or abs(y) > 8.6, (.13, .34), z1=-1.9)
    back_ = slab('bk', -M0, M0, ZF - .05, ZT + .6, C[lit('coal', .12)], -3.3, -3.5); pil = [slab(f'pl{i}', y - .62, y + .62, ZF, ZT + .02, 'coal', .02, -3.2, 'c') for i, y in enumerate(PY)]
    rub = [pebbles(16, ((-1.6, .3), (y - .95, y + .95), (ZF + .05, ZF + .42)), (.10, .26), 60 + i, 'black') for i, y in enumerate(PY)]
    wat = slab('wa', -M0 + .01, M0 - .01, 0, 1, 'water', .012, -3.2); yy_ = np.linspace(-M0 + .01, M0 - .01, 90); gr = layer('gr', yy_, 0 * yy_ + ZF + .01, ZT - np.clip(1.42 * np.exp(-(yy_ / 5.2) ** 6), 0, 1.45), 'groutl', .04, -3.25)
    hs = [house('h0', 2.6, 2.9, 1.75, 'cream', 'roof'), house('h1', 2.4, 2.7, 1.65, 'terra', 'slate'), house('h2', 2.4, 2.6, 1.6, 'sage', 'roof'), house('h3', 2.2, 2.3, 1.5, 'cream', 'slate')]; ppl = people(2)
    rigs = [rigonly(f'rig{k}', M['yellow']) for k in range(2)]; rods = [rod(f'rd{k}', .09, C['steel']) for k in range(2)]; G.plants('a -9.4 -8.6 .7, f -8.6 8.8 1.0, s -2.0 -9.2 .9, b -9.8 2.0 .8, f -10.6 -5.4 1.2, t -2.2 8.8 .8, a -9.6 9.4 .65, f -10.4 5.8 1.1')


HY = [(0., -4.2), (4.7, -3.6), (-5.0, -4.4), (8.3, -5.4)]
def pose(t):
    y = G.y_; s = sag(); d = .95 * s * bowl(y); ins = (np.abs(y) < M0 - .001); r = np.clip(1.42 * s * np.exp(-(y / 5.2) ** 6), 0, 1.45); top = np.where(ins, np.minimum(ZT - r, ZT), ZT); bot = np.where(ins, ZF, ZT)
    G.cut(None, sink=d, gap=(top, np.minimum(bot, top)), key=round(s, 3))
    w = 0 if HK() else Z('water', 1.4); th = 0 if HK() else Z('thin', 2.2); f = 0 if HK() else Z('pump+.3', 2.8)
    zspan(wat, ZF + .01, ZF + .01 + .55 * w * (1 - .0 * f), w > .02 and f < .7); vis(gr, f > .01); gr.scale.z = max(f, .01); gr.location.z = ZF * (1 - max(f, .01))
    for i, o in enumerate(pil):
        k = br(i); hh = 1 - .72 * k; o.scale = (1, (1 - .46 * th * (1 if not HK() else 0) - (.46 if HK() else 0)) * (1 + .25 * k), hh); vis(o, True)
        for p in rub[i]: grow(p, p['s'] * k)
    for j, (yy, x) in enumerate(HY):
        z = float(np.interp(yy, y, -d)); sl = float(np.interp(yy + .9, y, -d) - np.interp(yy - .9, y, -d)) / 1.8; hs[j].location = (x, yy, z); hs[j].rotation_euler.x = math.atan(sl) * .9
    kr = 0 if HK() else IO('drill-.3', 'end+.1', .5, .5)
    for q, (rg, rr, yy) in enumerate(zip(rigs, rods, (-1.1 - 1.4, 1.1 + 1.0))):
        z = float(np.interp(yy, y, -d)); rigpose(rg, -.55, yy, z, math.pi / 2, .40 * kr); u = 0 if HK() else Z('drill', 1.5); bar(rr, (.05, yy, z + .5 * kr), (.05, yy, z - (z - ZT + .9) * u - .01), u > .02 and kr > .4)
    for i, (x, yy, h) in enumerate(((-1.0, -8.6, .4), (-.9, 6.6, 2.6))): put(ppl[i], x, yy, float(np.interp(yy, y, -d)), h, 1.0)


def overlay(p):
    t = p.t; e = lambda i: (PY[i] + PY[i + 1]) / 2
    p.lab('room', (.1, e(1), -6.2), (-6.6, 2.0), 'room+.1', 'water-.2'); p.lab('pil', (.1, PY[4], -6.3), (6.2, 2.0), 'pil+.1', 'water-.2'); p.tg('water', (e(2), -7.9), 'water+.4', 'p1-.2'); p.tg('thin', (PY[3], -4.55), 'thin+.2', 'p1-.2')
    f = FD('thin+.4', 'p1-.2')
    for i in (2, 3, 4):
        for s_ in (-1, 1): p.ar((PY[i] + s_ * 1.0, -6.0), (PY[i] + s_ * .42, -6.0), 'thin+.5', 'p1-.2', OR, 11)
    for i in (2, 4): p.ar((PY[i], -3.5), (PY[i], -5.2), 'load', 'sink-.2', RED, 20)
    p.tg('load', (0, -3.6), 'load+.2', 'sink-.2'); p.dust(p.t if False else T_('p1') + .25, [(.1, PY[3], ZF + .2)], 1.2, .8, 3, 34); p.dust(T_('p2') + .25, [(.1, PY[2], ZF + .2), (.1, PY[4], ZF + .2)], 1.2, .8, 4, 34); p.dust(T_('p2') + .95, [(.1, PY[1], ZF + .2), (.1, PY[5], ZF + .2)], 1.2, .8, 5, 34)
    f = FD('old', 'drill-.3'); p.line(p.S([-9.6, 9.6], [0, 0], .1), NAVY, 7, f, (24, 16)); p.tg('old', (-7.6, 1.2), 'old+.2', 'mid-.1')
    for yy in (-2.6, 0, 2.6): p.ar((yy, -1.9), (yy, -3.5), 'sink+.5', 'mid-.2', RED, 17)
    p.ar((0, 4.4), (0, 2.9), 'mid+.2', 'drill-.3', GR, 18); p.tg('mid', (0, 5.0), 'mid+.2', 'drill-.3'); p.ar((3.6, -1.5), (2.6, -1.8), 'edge+.1', 'drill-.3', RED, 16); p.ar((5.6, -1.0), (6.8, -.9), 'edge+.1', 'drill-.3', RED, 16); p.tg('edge', (6.0, 3.6), 'edge+.2', 'drill-.3')
    ck = lambda u, a: (p.crack(p.px([(-2.38, 4.45, .9), (-2.38, 4.7, .35), (-2.38, 4.5, -.05), (-2.38, 4.75, -.5)]), u, a, NAVY, 6), p.crack(p.px([(-2.38, 5.3, .85), (-2.38, 5.1, .4), (-2.38, 5.35, 0)]), u, a, NAVY, 5))
    if HK(.7): ck(1, 1 - Z('rew', .5))
    elif ON('crk'): ck(Z('crk', .9), 1)
    p.lab('hole', (-.2, 2.1, -3.4), (6.6, 3.6), 'drill+.6', 'end'); f = FD('pump', 'pump+3.4')
    for yy in (-2.5, 2.1): p.flow(p.S([yy, yy], [-1.2, ZT - .3], .1), 7, .5, 9, OR, f)
    p.tg('grout', (0, -7.9), 'pump+1.0', 'end')
