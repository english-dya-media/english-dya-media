"""Deep geological repository: depth, old rock, copper capsule, swelling clay, backfilled tunnel, no guards."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['cop'] = flat('c_cop', '#d08048', .32, .05, 1., .55); C['bent'] = flat('c_bent', '#c4b08e', .9, .06, .9); C['bent2'] = flat('c_bent2', '#a08c6c', .9, .06, .9)
else: from ov import *
FILE = '70_waste_repository'; SEED = 70; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.4, 9.4, 11.4, -12.4; ZT, ZF, ZH = -6.6, -8.2, -11.0; HY = [-4.6, -1.6, 1.4, 4.4]; RH, RC, RB0 = .72, .36, .60; TL, TR_ = -7.2, 7.2
LABELS = dict(deep=('More than 400 m', 'navy'), wells=('Wells', 'blue'), ice=('Ice ages', 'blue'), old=('Rock, 2 billion years old', 'navy'), cop=('Copper capsule', 'or'), clay=('Special clay', 'navy'), seal=('Wet clay swells', 'gr'), fill=('Filled and closed', 'gr'), none=('No guards needed', 'gr'), fin=('Finland', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.6, 20.6), (.0, -8.4, 9.4), top=[(-6, 0, 3.6)], cy=1080); s.shot('E', (0, HY[1] + .1, -9.4), 4.4, 12, 7)
    t = hook(s, "This waste has to stay down here | for a hundred thousand years. | How do you build something for that long?", 'Safe for<br>100,000 years?')
    t = beat(s, t, 'First', 'Go deep', "First, you go deep: more than four hundred meters. | Deeper than any well, | and deeper than any ice age will reach.", 'B', deep=(0, .4), wells=(1, 0), ice=(2, .2))
    t = beat(s, t, 'The rock', 'Old and quiet', "The rock down there is almost two billion years old. | It has seen everything, | and it hardly moves.", old=(0, .4))
    t = beat(s, t, 'Barrier one', 'Copper', "The waste goes into a capsule of thick copper. | Without oxygen, | copper hardly rusts.", 'E', cop=(0, .3)); t = max(t, s.E['cop'] + 2.4)
    t = beat(s, t, 'Barrier two', 'Clay that swells', "Around it comes a special clay. | When water reaches it, it swells, | and seals every gap.", clay=(0, .2), swell=(1, .4), seal=(2, 0)); t = max(t, s.E['swell'] + 1.8)
    t = beat(s, t, 'Barrier three', 'Close the door', "Then the tunnel gets filled, | and closed for good.", 'C', fill=(0, .1)); t = max(t, s.E['fill'] + 2.8)
    t = beat(s, t, 'From then on', 'It guards itself', "From then on, nobody has to watch it. | No pumps, no power, no guards.", 'B', none=(1, 0))
    t = beat(s, t, 'The first one', 'In Finland', "Finland was the first country to build one. | Now others are watching closely.", fin=(0, .1))
    close(s, t, "Don't count on people for that long. | Count on the rock.", 'Count on<br>the rock')
    pops(s, 'deep old cop clay seal fill none fin'); s.sound('rumble', s.E['cop'], 1.6, .18); s.sound('water', s.E['swell'], 1.8, .18); s.sound('rumble', s.E['fill'], 2.6, .24)


def build():
    global G, bk, cap, ring, bf, sh, el, bld, ppl, wat
    ed = [v for y in HY for v in (y - RH, y + RH)] + [TL, TR_]; G = Ground(grid(YL, *walls(*ed), YH, step=.45), W, [-1.1, -2.6], ['soil', 'weath', 'rock'], ZB, skin=.24, tops=['grass']); G.stones(16, lambda y, z: -11.4 < z < -6.2 and abs(y) < 7.8, (.10, .24), z1=-3.2)
    bk = [slab('b1', TL, TR_, ZF, ZT + .02, C[lit('rock', .22)], -2.2, -2.4)] + [slab(f'b{k}', y - RH, y + RH, ZH, ZF + .02, C[lit('rock', .12)], -.95, -1.1) for k, y in enumerate(HY)]
    cap, ring = [], []
    for k, y in enumerate(HY):
        b = B(); b.cyl((0, 0, 0), (0, 0, 1.85), RC, C['cop'], 40); b.cyl((0, 0, 1.85), (0, 0, 1.93), RC * .86, C['cop'], 40); b.cyl((0, 0, -.07), (0, 0, 0), RC * .86, C['cop'], 40); cap.append(b.build('cap', None, .02))
        h = halftube('rg', RC + .015, RB0, C['bent'], 40); lo = halfcyl('rl', RB0, C['bent'], 40); hi = halfcyl('rh', RB0, C['bent'], 40); ring.append((h, lo, hi))
    bf = slab('bf', TL + .01, TR_ - .01, ZF + .005, ZT - .005, 'bent2', .02, -2.1); sh = [slab('s1', -8.55, -8.45, ZF, .3, 'conc2', .05, -1.4), slab('s2', -7.45, -7.35, ZF, .3, 'conc2', .05, -1.4), slab('s0', -8.45, -7.45, ZF, .02, C[lit('hole', .25)], .025, -.1), slab('dr', -7.36, TL + .02, ZF, ZT, 'hole', .03, -1.0)]; el = boxat('el', (0, 0, .55), (.5, .82, 1.1), 'yellow', .02)
    bld = tower('bld', 2.6, 2.4, 2.4, 'cream', 1, 2, 2, 'slate', 'conc', False, 'white', False); bld.location = (-1.6, -7.9, 0); ppl = people(3); wat = boxat('lk', (-4.2, 4.4, .012), (4.4, 4.6, .03), 'water', 0); G.plants('f -8.8 -4.4 1.1, f -9.8 -1.6 1.3, a -8.4 .6 .8, f -9.4 7.8 1.1, b -7.6 1.6 .7, s -1.6 -3.4 .7, f -10.0 3.4 1.2, s -1.4 7.9 .8, a -6.8 -5.6 .7')


def pose(t):
    y = G.y_; top = np.full(len(y), (ZT + ZF) / 2); bot = top.copy(); hk = HK(.5); f = 1. if hk else 0. if HK() or not ON('fill') else Z('fill', 2.6); ins = (y > TL + .001) & (y < TR_ - .001); top = np.where(ins, ZT, top); bot = np.where(ins, ZF, bot)
    for q in HY: m = (y > q - RH + .001) & (y < q + RH - .001); bot = np.where(m, ZH, bot)
    G.cut(None, gap=(top, bot), key='g'); vis(bf, f > .01); yscale(bf, f, TR_) if False else None; bf.scale.y = max(f, .01); y0 = bf.get('y0', None)
    if y0 is None: bf['y0'] = bf.location.y; y0 = bf['y0']
    bf.location.y = y0 + (1 - max(f, .01)) * (TR_ - .01 - y0) if abs(y0 - TL) < .3 else bf.location.y
    for k, q in enumerate(HY):
        e = 1. if hk else 0. if HK() or not ON('cop-.4') else c01(1.0) * Z(T_('cop') + .0 + .22 * abs(k - 1), 1.9); done = hk or e > 0; z = mix(ZF + .25, ZH + .55, e); vis(cap[k], done); cap[k].location = (.0, q, z)
        c = 1. if hk else 0. if HK() or not ON('clay') else Z(T_('clay') + .1 * abs(k - 1), 1.1); w = 1. if hk else 0. if HK() or not ON('swell') else Z('swell', 1.5); r = mix(1., (RH - .012) / RB0, w); h, lo, hi = ring[k]
        for o, (a, b_) in ((lo, (ZH + .01, ZH + .47)), (h, (ZH + .47, ZH + 2.48)), (hi, (ZH + 2.48, ZF - .02))):
            on = c > .02; vis(o, on); lift = (1 - c) * 2.2; zspan(o, a, a + (b_ - a) * c, on); o.location.y = q; o.scale.x = o.scale.y = r
    el.location = (-.45, -7.95, mix(ZF, -1.2, .5 + .5 * math.sin(t * .55))); vis(el, not hk)
    kp = 1. if not (hk or (ON('fill-.3') and not HK())) else 0.
    for i, (a, b_) in enumerate(((-1.2, -5.9), (-1.4, 2.9))): put(ppl[i], a, b_, ZF, .4 + 2 * i, .72 * kp)
    put(ppl[2], -.8, -5.4, 0, .3, .9 * (1 - (Z('none-.2', .5) if ON('none-.2') and not HK() else 0)))


def overlay(p):
    t = p.t; p.tg('deep', (8.0, -4.0), 'deep+.2', 'cop-.4'); f = FD('deep', 'cop-.4'); a, b = p.S(6.4, -.05, .1)[0], p.S(6.4, ZT, .1)[0]; m = (a + b) / 2; g = Z('deep', .8); p.arrow(m, mix(m, a, g), NAVY, 10, f, 2.2); p.arrow(m, mix(m, b, g), NAVY, 10, f, 2.2)
    f = FD('wells', 'old-.2'); g = Z('wells', .6); [p.line(p.S([y, y], [.1, -1.9 * g], .1), BLUE, 9, f) for y in (-4.8, -3.9)]; p.tg('wells', (-4.4, -2.6), 'wells+.2', 'old-.2'); f = FD('ice', 'old-.2'); p.line(p.S(np.linspace(-6.6, 5.8, 40), -3.4 + .10 * np.sin(np.linspace(0, 14, 40)), .1), BLUE, 7, f, (18, 14)); p.tg('ice', (-2.4, -4.05), 'ice+.2', 'old-.2')
    p.tg('old', (-2.4, -5.2), 'old', 'cop-.4'); p.lab('cop', (.36, HY[1], ZH + 1.6), (HY[1] + 1.35, -10.2), 'cop+1.7', 'clay-.2', .1); p.lab('clay', (.5, HY[1] - .45, ZH + 1.2), (HY[1] - 1.3, -8.9), 'clay+.6', 'seal-.1', .1)
    f = FD('swell', 'fill-.4')
    if f > 0:
        for z in (-10.5, -9.8, -9.1):
            for s_ in (-1, 1): p.ar((HY[1] + s_ * .42, z), (HY[1] + s_ * .74, z), 'swell+.1', 'fill-.4', GR, 11, .66)
        q = lambda s_: p.S([HY[1] + s_ * 1.7, HY[1] + s_ * 1.2, HY[1] + s_ * .74], [-10.9, -10.4, -10.1], .12); [p.flow(q(s_), 6, .5, 8, BLUE, f) for s_ in (-1, 1)]
    p.tg('seal', (HY[1] + .05, -11.4), 'seal', 'fill-.4'); p.tg('fill', (0, -5.5), 'fill+1.0', 'none-.2'); p.tg('none', (-2.0, 2.9), 'none+.1', 'fin-.1'); p.tg('fin', (0, 2.9), 'fin+.1', 'end')
