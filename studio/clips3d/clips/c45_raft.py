"""One foundation for the whole building: single footings settle apart, a raft spreads the load, bridges soft spots, and a basement balances the weight."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '45_raft_foundation'; SEED = 45; FLOOR = -4.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.8, 10.8, 12.4, -10.4; COLS = (-5.2, -2.6, 0, 2.6, 5.2); NF, HF = 6, 1.35; DW = (.10, .95, .28, .70, .05); BD = 3.0
LABELS = dict(foot=('One footing per column', 'navy'), soft=('Soft ground', ''), un=('Uneven sinking', 'red'), raft_=('One thick slab', 'navy'), less=('Less pressure', 'gr'), hole=('Soft spot', 'red'), bridge=('The slab bridges it', 'gr'), out=('Soil out', 'or'), inn=('Building in', 'navy'), bal=('In balance', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.4, 21.4), (0, -1.6, 15.2), top=[(-4, 0, 9)], cy=1060)
    t = hook(s, "Soft ground, a heavy building, | and not a single pile below it. | How does it stand?", 'Why build on<br>one giant slab?')
    t = beat(s, t, 'The usual way', 'Many small feet', "Usually, every column gets its own footing. | But on soft ground, | each one sinks by its own amount.", 'B', foot=(0, .2), sink=(2, -.5)); t = max(t, s.E['sink'] + 1.7)
    t = beat(s, t, 'And then', 'The frame bends', "The frame bends with them, | and the walls crack.", bend=(0, 0), crack=(1, -.1))
    t = beat(s, t, 'The idea', 'One thick slab', "So all the columns stand | on one thick slab of concrete. | It's called a raft.", raft=(1, -.4), name=(2, 0))
    t = beat(s, t, 'Why it helps', 'Spread the load', "The weight spreads over the whole area, | so the ground feels much less pressure.", 'C', spread=(0, .3), less=(1, .2))
    t = beat(s, t, 'And more', 'It bridges', "And where the ground is softer, | the stiff slab simply bridges over.", hole=(0, .2), bridge=(1, 0))
    t = beat(s, t, 'The best trick', 'Dig first', "But here's the best trick. | Dig a basement first, | and take soil away before the building adds weight.", 'B', dig=(1, -.1), add=(2, 1.0)); t = max(t, s.E['add'] + 1.6)
    t = beat(s, t, 'In balance', 'Out and in', "If both weigh the same, | the ground below hardly notices.", bal=(0, .1))
    close(s, t, "A ship floats on the water it pushes aside. | This building floats on the soil it replaced.", 'A building<br>that floats')
    pops(s, 'foot raft less hole dig bal'); s.sound('rumble', s.E['sink'], 1.6, .30); s.sound('rumble', s.E['crack'], .7, .22)


def mode():
    """0 basement building, 1 single footings, 2 raft at the surface."""
    return 0 if HK(.6) or ON('add-.05') else 1 if ON('rew', 'raft') else 2
def sunk(): return 0 if HK() else Z('sink', 1.7) * (1 - Z('raft-.35', .4))
def w_(y): return np.interp(y, (-5.7,) + COLS + (5.7,), (DW[0],) + DW + (DW[-1],)) if False else __import__('scipy.interpolate', fromlist=['x']).PchipInterpolator((-6.2,) + COLS + (6.2,), (DW[0],) + DW + (DW[-1],))(np.clip(y, -6.2, 6.2))
def pitd(): return BD * (1 - Z('rew', .5)) if HK() else BD * Z('dig', 1.4)


def build():
    global G, fr, frs, feet, raft, base_, hole, exc, base2, tr
    ys = grid(YL, (-5.95,), (5.95,), YH, step=.35); G = Ground(ys, W, [wave(-7.6)], ['clay', 'sand'], ZB, tops=['grass', 'fill', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 5.96) & (x > -8.6), 1, np.where(np.abs(y) < 7.4, 2, 0)), xs=[0, .12] + list(np.arange(.8, 8.4, .8)) + [8.4, 8.41] + list(np.arange(9.2, W, .8)) + [W])
    fr = frame3('fr', COLS, NF, -8.0, HF, walls=[(f, i) for f in range(NF) for i in range(4) if (f + i) % 2 == 0 or f == 0]); frs = Soft(fr); feet = [slab(f'ft{i}', y - .62, y + .62, -.62, 0, 'conc2', .03, -8.2, 'ct') for i, y in enumerate(COLS)]
    raft = slab('raft', -5.95, 5.95, -.75, 0, 'conc2', .035, -8.3, 't'); base_ = frame3('bs', COLS, 2, -8.0, 1.5); b = B(); [b.box((-4.1, s_ * 5.82, 1.5), (8.3, .26, 3.0), C['conc2']) for s_ in (-1, 1)]; b.box((-8.2, 0, 1.5), (.24, 11.6, 3.0), C[lit('conc2', .2)]); base2 = b.build('bw')
    a = np.linspace(0, 2 * math.pi, 40, endpoint=False); hole = add('hole', nmesh('hole', [(0, math.cos(q), math.sin(q)) for q in a], [tuple(range(40))], [C['clay2'] if False else C['slurry']])); exc = Excavator('exc', M['yellow']); G.plants('a -10.6 -9.4 .7, f -9.0 -8.6 .6, s -4.6 -9.2 .7, a -10.8 9.4 .6, s -5.8 9.0 .7'); G.stones(34, lambda y, z: z > -1.2 or (abs(y) < 6.4 and z > -4.3) or math.hypot(y - 2.4, z + 2.5) < 2.2, (.14, .40)); tr = people(2)


def pose(t):
    m = mode(); s, d = sunk(), pitd(); G.cut(pit(G.y_, (-5.95, 5.95, d)) if d > .01 else None, sink=(lambda y: s * w_(y) * np.where(np.abs(y) < 6.2, 1, np.clip((7.6 - np.abs(y)) / 1.4, 0, 1))) if s > .005 else 0., dz=None)
    dn = pop(NOW[0], T_('rew') + .65, .6) if ON('rew', 'raft-.5') else 1.
    up = (1 - Z('rew', .6)) if HK(.62) else dn * (1 - Z('raft-.34', .34)) if m == 1 else (POP('raft+.15', .6) * (1 - Z('dig-.35', .4))) if m == 2 else Z('add', 1.5)
    vis(fr, up > .02); fr.scale = (1, 1, max(up, .02)); fr.location.z = .0; frs.bend((lambda y: -s * w_(y)) if s > .003 else None)
    for i, o in enumerate(feet): vis(o, m == 1 and up > .3); o.location.z = -.02 - s * DW[i]
    k = 0 if m == 1 else 1; r = k * (Z('raft-.1', .5) if m == 2 else 1); z = -d if m == 0 or ON('dig') else 0; r *= 1 if m == 0 or t < T_('dig-.35') else 1 - Z('dig-.35', .3); r = max(r, Z('add-.3', .4)) if not HK() else (1 - Z('rew', .5)) if HK() else r; vis(raft, r > .02); raft.scale = (1, max(r, .02), 1); raft.location.z = (z if ON('dig-.05') or HK() else 0) + (.75 if d > .5 else 0) - .01
    b = (1 - Z('rew', .5)) if HK() else Z('add-.1', .6) if m == 0 else 0
    for o in (base_, base2): vis(o, b > .02 and d > .3); o.scale = (1, 1, max(b, .02)); o.location.z = -d + .75 - (.75 if o is base2 else .75) + .0
    g = 0 if HK() else IO('hole', 'dig-.4', .5, .3); vis(hole, g > .02); hole.location = (.03, 2.4, -2.55); hole.scale = (1, 2.0 * max(g, .02), 1.35 * max(g, .02))
    e = 0 if HK() else IO('dig-.2', 'add-.1'); digging(exc, -2.6, .8, .02 - d, 2.8, (t - T_('dig')) * .8, 1, e * .56, .4); [put(o, -.7 - 1.0 * i, -8.0 + 16.0 * i, .02, 1.2 - 2.4 * i, 1.1) for i, o in enumerate(tr)]


def overlay(p):
    t = p.t; s = sunk(); p.lab('foot', (.1, -2.6, -.35), (-6.6, -2.4), 'foot', 'sink+.2'); p.tg('soft', (5.4, -5.6), 'foot+.3', 'raft-.2'); f = FD('sink', 'raft-.4', .2, .2)
    for i, y in enumerate(COLS): DW[i] > .2 and p.arrow(*p.S([y, y], [-1.0 - DW[i] * s, -1.0 - DW[i] * s - 1.7 * DW[i] * eo(t, T_('sink') + .2, .6) - .3]), RED, 17, f)
    p.tg('un', (0, -4.2), 'sink+.5', 'raft-.3')
    if (f := FD('crack', 'raft-.4', .1, .2)) > 0:
        for i, (y, f0) in enumerate(((-3.9, 0), (-3.9, 2), (1.3, 1), (3.9, 2), (1.3, 3))): z0 = (f0 + .1) * HF - s * float(w_(y)); p.crack(p.S([y - .9, y - .3, y - .1, y + .5, y + .9], [z0 + 1.0, z0 + .75, z0 + .45, z0 + .35, z0], .02), eo(t, T_('crack') + .1 * i, .6), f, NAVY, 6)
    p.lab('raft_', (.1, 3.6, -.38), (6.0, -2.6), 'raft+.6', 'spread+.2'); a, b = 'spread', 'dig-.2'; [p.ar((y, -.95), (y, -2.15), 'spread+.1', 'hole', GR, 15) for y in np.linspace(-5.4, 5.4, 9)]; p.tg('less', (0, -3.1), 'less', 'hole')
    p.lab('hole', (.1, 2.4, -2.9), (4.6, -5.4), 'hole+.3', 'dig-.3'); f = FD('bridge', 'dig-.2'); y = np.linspace(-1.2, 6.0, 26); p.curve(p.S(np.linspace(2.4, -.6, 16), -1.05 - .0 * np.linspace(0, 1, 16) - .9 * np.linspace(0, 1, 16) ** 2), GR, 15, f); p.curve(p.S(np.linspace(2.4, 5.4, 16), -1.05 - .9 * np.linspace(0, 1, 16) ** 2), GR, 15, f); p.tg('bridge', (-3.4, -3.6), 'bridge+.1', 'dig-.3')
    p.ar((-1.6, -1.6), (-1.6, 2.2), 'dig+.2', 'add+.3', OR, 34, .1, .8); p.tg('out', (-1.6, 3.4), 'dig+.4', 'add+.2'); p.ar((-7.6, 6.6), (-7.6, 2.6), 'bal-.6', 'end+.1', NAVY, 30); p.tg('inn', (-7.4, 7.5), 'bal-.5', 'end+.1'); p.ar((7.8, -1.8), (7.8, 2.2), 'bal-.3', 'end+.1', OR, 30); p.tg('out', (7.6, 3.2), 'bal-.2', 'end+.1'); p.tg('bal', (0, -4.6), 'bal+.4', 'end+.1')
