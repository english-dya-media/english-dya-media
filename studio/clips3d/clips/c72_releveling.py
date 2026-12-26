"""Lifting a tilted house: soft clay on one side, small jacks or grout, piles down to firm ground, lift in millimetres, level, fixed."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '72_releveling'; SEED = 72; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 12.0, -9.4; HB, TILT, FT = 6.4, .085, -.85; PY = [-2.75, -.95, .95, 2.75]; YS = [2.75, .95, -.95, -2.75]
firm = lambda y: -7.0 + .15 * np.sin(np.asarray(y, float) * .5); soft = lambda y: np.interp(y, [-10, -2.6, 3.5, 10], [-1.5, -1.9, -6.2, -6.6])
LABELS = dict(clay=('Soft clay', 'or'), firm=('Firm ground', 'gr'), tilt=('It sinks here', 'red'), pit=('Small pits', 'navy'), pile=('Steel piles', 'navy'), jack=('Jacks', 'or'), mm=('Millimeter by millimeter', 'gr'), lev=('Level again', 'gr'), fix=('Concrete', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 19.6), (.3, -2.6, 10.4), top=[(-3, 0, 6.6)], cy=1070)
    t = hook(s, "This house was leaning for years. | Now a few steel tubes | are lifting it back up.", 'Can you lift<br>a sinking house?')
    t = beat(s, t, 'What happened', 'One soft side', "On the left, the ground is firm. | On the right, there's soft clay. | So the house sank, but only on one side.", 'B', clay=(1, 0), tilt=(2, 0))
    t = beat(s, t, 'Step 1', 'Dig small pits', "First, workers dig small pits | next to the footing.", 'C', pit=(0, .3)); t = max(t, s.E['pit'] + 1.6)
    t = beat(s, t, 'Step 2', 'Push piles down', "Then a jack pushes steel tubes into the ground, | piece by piece, | using the weight of the house itself.", pile=(0, .2)); t = max(t, s.E['pile'] + 3.4)
    t = beat(s, t, 'How deep?', 'To firm ground', "They go down past the soft clay, | until they stand on firm ground.", 'B', firm=(1, 0))
    t = beat(s, t, 'Step 3', 'Lift', "Now all the jacks push together, | a millimeter at a time. | A computer keeps them in step.", 'C', jack=(0, .1), lift=(0, .5), mm=(1, .1)); t = max(t, s.E['lift'] + 4.4)
    t = beat(s, t, 'And then', 'Lock it', "When the house is level, | the gap gets filled with concrete.", 'B', lev=(0, .1), fix=(1, 0)); t = max(t, s.E['fix'] + 1.6)
    close(s, t, "The house was never broken. | It just stood on the wrong ground.", 'Give it<br>better ground')
    pops(s, 'clay tilt pit firm jack lev fix'); s.sound('drill', s.E['pit'], 1.2, .12); s.sound('rumble', s.E['pile'], 3.2, .24); s.sound('rumble', s.E['lift'], 4.2, .18)


def lean():
    if HK(.55): return .25
    if HK() or not ON('lift'): return 1.
    return 1 - Z('lift', 4.2)
def pd(): return 1. if HK(.55) else 0. if HK() or not ON('pile') else sum(Z(T_('pile') + .15 + .8 * k, .6) for k in range(4)) / 4
def pitk(): return 1. if HK(.55) else 0. if HK() or not ON('pit') else Z('pit', 1.1) * (1 - Z('fix+.2', 1.0) if ON('fix') else 1)


def build():
    global G, root, tubes, jk, conc, ppl, hs, ft, br
    ed = [v for y in PY[2:] for v in (y - .42, y + .42)]; G = Ground(np.unique(np.concatenate([grid(YL, *walls(*ed), YH, step=.36)])), W, [soft, firm], ['sand2', 'clay', 'rock'], ZB, skin=.24, tops=['grass']); G.stones(20, lambda y, z: z < -1.6, (.12, .3), z1=-1.4)
    root = empty('house'); hs = tower('hs', 4.6, HB, 4.6, 'cream', 2, 2, 4, 'roof', 'conc', False, 'white', False); hs.parent = root; hs.location = (-2.65, 0, 0); ft = B().box((-2.6, 0, FT / 2), (5.0, HB + .5, -FT), C['conc']).build('ft'); ft.parent = root
    rf = extrude('rf', [(-HB / 2 - .45, 4.6), (HB / 2 + .45, 4.6), (0, 6.5)], -5.2, -.12, 'roof'); rf.parent = root
    tubes = [rod(f'tu{k}', .17, C['steel'], 20) for k in range(4)]; jk = []
    for k in range(4): b = B(); b.box((0, 0, -.06), (.52, .50, .12), C['yellow']); b.cyl((0, 0, -.62), (0, 0, -.12), .15, M['galv'], 18); b.cyl((0, 0, -.74), (0, 0, -.50), .22, C['yellow'], 18); jk.append(b.build('jk'))
    [slab(f'bk{k}', y - 1.7, y + .43, -3.3, FT + .2, C[lit('soil2', .10)], -1.24, -1.4) for k, y in enumerate(PY[2:])]; conc = [slab(f'co{k}', y - .40, y + .40, -2.3, FT - .02, 'conc2', .05, -1.2) for k, y in enumerate(PY[2:])]; ppl = people(2); G.plants('f -9.4 -8.0 1.1, a -8.2 -6.0 .75, f -10.6 6.2 1.2, b -8.8 8.6 .8, s -2.4 -7.6 .8, t -1.8 8.6 .8, f -10.2 -3.6 1.0')


def edge(y): return -TILT * (np.asarray(y, float) + HB / 2) * lean()
def pose(t):
    L = lean(); th = -TILT * L; root.rotation_euler.x = th; root.location = (0, -HB / 2 * (1 - math.cos(th)), -HB / 2 * 0 + math.sin(-HB / 2 * 0) - TILT * L * HB / 2)
    q = pitk(); y = G.y_; dip = -TILT * L * np.where(np.abs(y) < HB / 2 + .3, y + HB / 2, np.where(y > 0, HB * np.exp(-(np.maximum(y - HB / 2, 0) / 1.3) ** 2), 0)); T = dip.copy()
    top = np.full(len(y), -1.6); bot = top.copy()
    for c in PY[2:]:
        m = (y > c - .42 + .001) & (y < c + .42 - .001); top = np.where(m, dip + FT + .02, top); bot = np.where(m, dip + FT + .02 - 1.55 * q, bot)
    G.cut(T, gap=(top, bot) if q > .01 else None, key=(round(L, 4), round(q, 3)))
    d = pd()
    for k, yy in enumerate(PY):
        e = float(edge(yy)); right = yy > 0; on = d > .01 and right and (HK(.55) or not HK()); zt = -TILT * (yy + HB / 2) + FT - .66 if not HK(.55) else -TILT * .25 * (yy + HB / 2) + FT - .66
        bar(tubes[k], (.16, yy, float(firm(yy)) * 1.0 - .35 + (1 - d) * (zt - float(firm(yy)) + .35)), (.16, yy, zt), on); jon = on and d > .05; vis(jk[k], jon); jk[k].location = (.16, yy, e + FT); jk[k].scale = (1, 1, 1)
        if jon: bar(tubes[k], (.16, yy, float(firm(yy)) - .35 + (1 - d) * (zt - float(firm(yy)) + .35)), (.16, yy, e + FT - .60), True)
    c = 0. if HK() or not ON('fix') else Z('fix', 1.2)
    for o, yy in zip(conc, PY[2:]): vis(o, c > .02); o.scale = (1, 1, max(c, .02))
    put(ppl[0], -.9, 4.6, float(np.interp(4.6, y, T)), 2.9, 1.); put(ppl[1], -1.4, -4.6, 0, .4, 1.)


def overlay(p):
    t = p.t; p.tg('clay', (5.6, -4.0), 'clay+.1', 'pit-.2'); p.tg('tilt', (6.6, 2.4), 'tilt+.3', 'pit-.2'); p.ar((3.4, 1.0 + 5.4), (3.4, 4.6 + .2), 'tilt', 'pit-.3', RED, 24); f = FD('tilt', 'pit-.2'); p.line(p.S([-5.0, 5.2], [0, 0], .14), NAVY, 6, f, (20, 13))
    p.lab('pit', (.1, .95, -1.7), (-2.6, -3.0), 'pit+.6', 'pile-.2'); p.lab('pile', (.2, .95, -4.4), (-2.6, -5.0), 'pile+1.2', 'jack-.2'); p.tg('firm', (-3.4, -8.3), 'firm', 'jack-.2'); f = FD('firm', 'jack-.2'); [p.ring((.2, y, float(firm(y)) - .2), f, 44, GR, 8) for y in PY[2:]]
    f = FD('jack', 'lev-.2'); p.lab('jack', (.3, 2.75, -1.75), (5.0, -3.2), 'jack+.1', 'lev-.2')
    for y in PY[2:]: z = float(edge(y)); p.ar((y + .55, z - 1.9), (y + .55, z - .95), 'lift', 'lev-.2', GR, 16)
    p.tg('mm', (-2.9, -3.6), 'mm', 'lev-.2'); p.tg('lev', (0, 7.6), 'lev', 'end'); f = FD('lev', 'end'); p.line(p.S([-4.6, 4.6], [4.62, 4.62], .14), GR, 8, f, (24, 14)); p.lab('fix', (.1, 2.75, -1.5), (5.8, -3.4), 'fix+.4', 'end')
