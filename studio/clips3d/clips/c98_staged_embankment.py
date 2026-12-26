"""Embankment on soft clay: too fast it slides; in steps, with drains, waiting for the pore pressure to drop before the next layer."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['softc'] = flat('c_softc', '#8b99ab', .95, .12, .6); C['bank'] = flat('c_bank', '#c08a55', .95, .14, 1.4)
else: from ov import *
FILE = '98_building_slowly_on_mud'; SEED = 98; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.4, -9.4; HF, CR, M_ = 4.8, 3.1, 1.35; ZC = -7.2; YS = 1.1; DY = np.arange(-6.4, 6.5, 1.6)
def bank(y, h=HF): return np.clip((CR + M_ * HF - np.abs(np.asarray(y, float))) / M_, 0, h)
LABELS = dict(soft=('Soft clay', ''), slide=('Too much at once', 'red'), s1=('Layer 1', 'or'), wait=('Now wait', 'navy'), water=('Water leaves', 'blue'), dr=('Drains', 'navy'), strong=('The clay gets stronger', 'gr'), sens=('Water pressure sensor', 'navy'), load=('Water pressure', 'a'), tm=('Time', 'a'), go=('Ready for the next layer', 'gr'), s2=('Layer 2', 'or'), s3=('Layer 3', 'or'), s4=('Layer 4', 'or'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.6, 21.8), (.6, -2.9, 12.4), top=[(-3, 0, 6.4)], cy=1080)
    t = hook(s, "This bank is heavier than the ground can carry. | And still, it stands. | The trick is patience.", 'Building slowly<br>on mud')
    t = beat(s, t, 'Too fast', 'The ground gives way', "If you build it all at once, | the soft clay squeezes out to the side, | and the whole bank slides.", 'B', soft=(0, .1), fast=(0, 0), slide=(1, .2)); t = max(t, s.E['slide'] + 3.0)
    t = beat(s, t, 'Step by step', 'Only one layer', "So you build just one layer. | Then you stop, | and you wait.", s1=(0, 0), wait=(2, 0)); t = max(t, s.E['wait'] + 1.4)
    t = beat(s, t, 'Below the bank', 'Water leaves the clay', "Under the weight, water slowly leaves the clay. | Drains show it the short way out. | The clay sinks a little, and gets stronger.", 'C', water=(0, .4), dr=(1, -.1), strong=(2, .4)); t = max(t, s.E['strong'] + 2.0)
    t = beat(s, t, 'Who decides?', 'Not the calendar', "A small sensor measures the water pressure. | When it has dropped, | the next layer can go on.", sens=(0, .1), go=(1, .2), s2=(2, 0)); t = max(t, s.E['s2'] + 2.0)
    t = beat(s, t, 'Again and again', 'Up to full height', "Layer by layer, the bank grows. | And each time, the clay is ready for it.", 'B', s3=(0, 0), s4=(1, 0)); t = max(t, s.E['s4'] + 2.2)
    close(s, t, "Nobody added anything to the clay. | It only needed time.", 'It only<br>needed time')
    pops(s, 'soft slide s1 wait water dr strong sens go s2 s3 s4'); s.sound('rumble', s.E['slide'], 2.4, .75); [s.sound('rumble', s.E[k], 1.6, .30) for k in ('fast', 's1', 's2', 's3', 's4')]; s.sound('water', s.E['water'], 3.4, .20)


def hgt():
    if HK(1.): return HF * (1 - Z('rew', .8))
    if ON('fast', 's1-.7'): return HF * Z('fast', 1.4) * (1 - Z('s1-1.3', .6))
    return HF / 4 * sum(Z(k, 1.5) if ON(k) else 0. for k in ('s1', 's2', 's3', 's4'))
def slid(): return Z('slide', 1.7) * (1 - Z('s1-1.3', .6)) if ON('slide', 's1-.6') and not HK() else 0.
def sett():
    if HK(1.): return 1.1 * (1 - Z('rew', .8))
    return (.35 * Z('water', 3.5) if ON('water') else 0.) + (.30 * Z('s3', 4.) if ON('s3') else 0.) + (.40 * Z('s4', 4.) if ON('s4') else 0.)
def drn(): return 1. if HK(.0) else (1 - Z('rew', .6) if HK(1.) else (Z('dr-.3', 1.0) if ON('dr-.3') else 0.))
def press(t):
    """Pore pressure at the sensor (0..1): up with every layer, then down."""
    v = 0.
    for k, a in (('s1', 1.), ('s2', .85), ('s3', .75), ('s4', .7)):
        if ON(k): d = t - T_(k); v += a * c01(d / 1.4) * math.exp(-max(0, d - 1.4) / (2.2 if k == 's1' else 1.8))
    return v


def build():
    global G, dr_, sn, ppl, rol, tip, car, wk
    ys = np.unique(np.concatenate([grid(YL, (.7,), YH, step=.45), np.arange(-10, 10.05, .3)])); G = Ground(ys, W, [0., lambda y: ZC + .12 * np.sin(y * .6)], ['bank', 'softc', 'sand'], ZB, surf=bank, skin=.0, tops=['grass', 'bank', 'asph'], topm=lambda x, y: np.where(np.abs(y) < CR + M_ * HF + .05, 1, 0)); G.stones(14, lambda y, z: z > ZC - .4, (.10, .26), z1=-7.8)
    dr_ = [rod(f'd{i}', .075, C['white'], 10) for i in range(len(DY))]; sn = B().cyl((0, 0, 0), (0, 0, .62), .15, C['red'], 18).cyl((0, 0, -.16), (0, 0, 0), .03, C['steel'], 18, .15).build('sn', None, .02); wk = rod('wk', .03, C['black'], 8); ppl = people(3); rol = Roller('rol'); car = Traffic(W, (-1.1, 3.0, 0, '#e8452f'), (1.1, -2.6, 5, '#2f7fc4', True)); G.plants('a -10.2 -10.4 .8, f -8.2 10.8 .9, s -3.0 10.7 .8, s -4.6 -10.8 .7')


def pose(t):
    y, h, s_, q = G.y_, hgt(), slid(), sett(); B_ = bank(y, h); base = q * np.exp(-(y / 5.6) ** 4) * 1.0; d = np.where(y > .7, 2.5 * np.exp(-((y - .7) / 3.4) ** 2), 0.) - 1.7 * np.exp(-((y - 9.6) / 1.5) ** 2); sk = base + s_ * d; road = h > HF - .02 and (HK(.0) or ON('s4+1.6')) and s_ < .01
    G.cut(B_, sink=sk, key=(round(h, 3), round(s_, 3), round(q, 3), road), topm=lambda x, yy: np.where(np.abs(yy) < CR - .5, 2 if road else (1 if h > .02 else 0), np.where(np.abs(yy) < CR + M_ * HF + .05, 1 if h > .02 else 0, 0)))
    n = drn(); top = lambda v: -q * math.exp(-(v / 5.6) ** 4)
    for i, (o, v) in enumerate(zip(dr_, DY)): u = c01(n * 1.6 - .07 * i); bar(o, (.03, v, top(v)), (.03, v, top(v) + (ZC - .1) * max(u, .01) - .0), u > .02)
    a = 1. if ON('sens-.1') or HK(.4) else 0.; sn.location = (.12, YS - .3, -3.5 - q * .5); grow(sn, 1.5 * (POP('sens-.1') if ON('sens-.1') else a)); bar(wk, (.10, YS - .3, -2.7), (.10, YS - .3, top(YS) + h), a > .5)
    put(ppl[0], -1.6, -10.4, 0, 1.2, 1.); put(ppl[1], -4.4, -9.9, 0, .6, 1.); put(ppl[2], -2.0, 9.9 if not s_ else 11.0, 0, -1.0, 1.)
    ts = [T_(k) for k in ('fast', 's1', 's2', 's3', 's4')]; w = next((t - v for v in ts if v <= t < v + 1.75), None)
    k = min(1, w / .25, (1.75 - w) / .25) if w is not None and not HK() else 0.; rol.pose(-3.4 + 2.4 * math.cos((w or 0) * 2.2), .2, float(np.interp(.2, y, B_ - sk)) + .02, 0.); machine(rol.root, .85 * max(0, k))
    car.run(HF - q + .02, .92 if road else 0.)


def overlay(p):
    t = p.t; X = .10; q = sett(); p.tg('soft', (-8.4, -3.4), 'soft', 's1-1.0'); f = FD('slide', 's1-1.2')
    if f > 0: v = np.linspace(math.radians(188), math.radians(352), 60); k = Z('slide', 1.3); n = max(3, int(60 * k)); p.curve(p.S(5.0 + 4.4 * np.cos(v), 1.2 + 6.6 * np.sin(v), X)[:n], RED, 13, f, 2.6)
    p.tg('slide', (5.4, 4.9), 'slide+.3', 's1-1.2'); [p.lab(k, (X, 3.6, HF / 4 * (i + .5) - .1 - .3 * i), (4.7, 3.15) if k == 's2' else (8.2, 4.4), k, b) for i, (k, b) in enumerate((('s1', 'water-.8'), ('s2', 's3-.7'), ('s3', 's4-.1'), ('s4', 'end+.1')))]; p.tg('wait', (-7.4, 3.0), 'wait', 'water-.8'); f = FD('water-.1', 'sens-.5')
    if f > 0:
        if not ON('dr'): [p.flow(p.S([v, v], [-4.4, -.1 - q], X), 8, .16, 8, BLUE, f * (1 - Z('dr-.4', .4)), ph=.21 * i) for i, v in enumerate(np.arange(-4.6, 4.8, 1.5))]
        else: [p.flow(p.S([v + sg * .78, v + sg * .12, v, v], [z, z, z + .5, .25 - q], X), 10, .34, 8, BLUE, f, ph=.17 * i + .4 * j) for i, v in enumerate(DY[1:-1]) for j, (z, sg) in enumerate(((-5.6, 1), (-3.2, -1)))]
    p.tg('water', (-3.6, -7.95), 'water+.2', 'dr+.1'); p.lab('dr', (.1, DY[5], -6.4), (3.6, -8.1), 'dr+.3', 'sens-.5'); f = FD('strong', 'sens-.5')
    if f > 0: u = .5 + .5 * math.sin(t * 5); p.poly(p.S([-6.2, 6.2, 6.2, -6.2], [-.3 - q, -.3 - q, ZC + .1, ZC + .1], X), GR, .12 + .08 * u, None, 0, f)
    p.tg('strong', (-2.6, -8.1), 'strong', 'sens-.5'); p.lab('sens', (.2, YS - .3, -3.2 - q * .5), (-1.6, -1.6), 'sens+.1', 's3-.8'); f = FD('sens+.2', 's3-.9')
    if f > 0:
        G_ = p.plot(560, 1010, 470, 410, f, 'tm', 'load'); e = .52 * Z('sens+.3', 2.3) + (.48 * Z('s2', 3.2) if ON('s2') else 0.); v = np.linspace(0, max(e, .01), 140); c = np.array([_pr(u) for u in v]); p.line(G_(v, c), RED, 9, f, None, 0); p.line(G_([0, 1], [.30] * 2), GR, 5, f, (14, 10), 0); p.dot(G_(v[-1], c[-1]), 13, RED, f)
    p.tag('go', (812, 1150), FD('go', 's2+.2'), T_('go')) if ON('go') else None


def _pr(x):
    return .92 * c01(x / .06) * math.exp(-max(0, x - .06) / .26) if x < .52 else .16 + .66 * c01((x - .52) / .06) * math.exp(-max(0, x - .58) / .30) - .04 * c01((x - .52) / .4)
