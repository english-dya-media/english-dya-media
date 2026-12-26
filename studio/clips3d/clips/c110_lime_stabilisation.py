"""Lime stabilisation: wet clay with ruts, quicklime spread, mixed in, drinks water and heats, crumbs grow together, rolled, hard after days."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['wetc'] = flat('c_wetc', '#7a563b', .75, .16, 1.2); C['lime'] = flat('c_lime2', '#f3f1ea', .95, .05, 2.); C['mixd'] = flat('c_mixd', '#b8a285', .95, .18, 2.2); C['cmpd'] = flat('c_cmpd', '#c9bba2', .9, .08, 1.4)
else: from ov import *
FILE = '110_road_out_of_clay'; SEED = 110; FLOOR = -.5; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -8.6, 8.6, 13.0, -5.0; HW, DM = 4.3, 1.0
LABELS = dict(rut=('Deep ruts', 'red'), lime=('Quicklime', 'navy'), pct=('Only 2 to 4 %', 'gr'), mixr=('Mix it in', 'or'), dep=('40 cm', ''), hot=('It drinks the water', 'blue'), warm=('and gets hot', 'red'), crumb=('Clay turns into crumbs', 'or'), glue=('They grow together', 'gr'), roll=('Pack it', 'or'), hard=('Hard after a few days', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.4, 14.6), (0, -.9, 9.8), top=[(-4, 0, 3.6)], cy=1075)
    t = hook(s, "After every rain, this road is mud. | You could dig it all out, and bring gravel. | Or you could bake it.", 'Baking a road<br>out of clay')
    t = beat(s, t, 'The problem', 'Clay drinks water', "Wet clay is soft. | Every truck leaves deep ruts.", 'B', rut=(1, 0)); t = max(t, s.E['rut'] + 1.7)
    t = beat(s, t, 'Step 1', 'White powder', "So a truck spreads a white powder: | quicklime. | Just a few percent.", lime=(0, 0), pct=(2, 0)); t = max(t, s.E['lime'] + 3.8, s.E['pct'] + 1.6)
    t = beat(s, t, 'Step 2', 'Mix it in', "Then a big machine mixes it into the clay, | about forty centimeters deep.", mixr=(0, 0), dep=(1, .4)); t = max(t, s.E['mixr'] + 4.0, s.E['dep'] + 1.4)
    t = beat(s, t, 'Inside the clay', 'It drinks, and it sticks', "The lime drinks up the water, and gets really hot. | The clay turns into crumbs. | And then, the crumbs slowly grow together.", 'C', hot=(0, .1), warm=(0, 1.7), crumb=(1, 0), glue=(2, .2)); t = max(t, s.E['glue'] + 2.2)
    t = beat(s, t, 'Step 3', 'Roll it, and wait', "Now the roller packs it. | And after a few days, | it's almost as hard as weak concrete.", 'B', roll=(0, -.2), hard=(1, .2)); t = max(t, s.E['roll'] + 3.6, s.E['hard'] + 1.8)
    close(s, t, "No gravel came, and no soil went away. | The road was already there.", 'The road was<br>already there')
    pops(s, 'rut lime pct mixr dep hot warm crumb glue roll hard'); s.sound('rain', .2, 2.6, .26); s.sound('rumble', s.E['lime'], 3.4, .30); s.sound('drill', s.E['mixr'], 3.4, .30); s.sound('water', s.E['hot'], 2.2, .24); s.sound('rumble', s.E['roll'], 3.2, .42, 3)


def prog(e, d=3.3): return -W - 3 + (W + 5.4) * c01((NOW[0] - T_(e)) / d) if ON(e) and not HK() else -99.      # x of the machine
def front(e, d=3.3):                                                                  # everything behind this x is done
    return min(.01, prog(e, d) - 1.6) if ON(e) and not HK() else -99.


def build():
    global G, trk, mxr, rol, ppl, tl, car, G0
    ys = np.unique(np.concatenate([grid(YL, (HW,), (-HW,), YH, step=.45), np.arange(-2.6, 2.65, .13)])); xs = np.unique(np.concatenate([np.arange(0, W, .45), [W]])); G = Ground(ys, W, [lambda y: -2.6 + .12 * np.sin(y * .8)], ['wetc', 'clay2'], ZB, surf=0., skin=0., tops=['grass', 'wetc', 'lime', 'mixd', 'cmpd'], topm=None, xs=xs); G.stones(14, lambda y, z: z > -1.6, (.10, .24), z1=-1.6)
    tl = slab('tl', -HW, HW, -DM, 0., 'mixd', .012, -W + .1, 'b' if False else ''); trk = Tipper('trk', M['white'], C['blue']); b = B(); b.box((.4, 0, 1.55), (4.4, 2.5, 1.2), M['orange']).box((1.3, 0, 2.6), (1.5, 2.0, 1.1), M['glass']).box((1.3, 0, 3.2), (1.8, 2.3, .14), M['orange']).box((-1.5, 0, .75), (1.7, 3.0, 1.2), M['dark']); [b.cyl((x, s_ * 1.0, .72), (x, s_ * 1.5, .72), .72, M['black'], 24).cyl((x, s_ * 1.5, .72), (x, s_ * 1.54, .72), .36, M['yellow'], 16) for x in (1.9, -3.1) for s_ in (-1, 1)]; b.box((-2.8, 0, 1.3), (1.4, 1.6, .5), M['orange']); mxr = b.build('mxr', None, .05); rol = Roller('rol'); ppl = people(2); car = toycar('car', '#e8452f')
    G.plants('a -10.6 -7.0 1.0, f -5.2 7.4 1.0, s -2.4 -7.2 .9, a -11.6 6.8 .9, t -7.4 -6.6 .9')


def pose(t):
    X, Y = G.X, G.Y; x1, x2, x3 = front('lime'), front('mixr'), front('roll'); rt = .46 * (1. if HK() or not ON('rut-.2') else 1.); mixd = X < x2 + .02; cp = X < x3 + .02; ru = rt * (np.exp(-((np.abs(Y) - 1.25) / .30) ** 2) * (1 + .18 * np.sin(X * 1.9 + Y)) - .30 * np.exp(-((np.abs(Y) - 1.85) / .28) ** 2)); dz = np.where(np.abs(Y) < HW, np.where(cp, -.14, np.where(mixd, .05 + .05 * np.sin(X * 5.1 + 3 * Y) * np.sin(Y * 4.3), -ru)), 0.); T = dz[0]
    G.cut(T, dz=dz - T[None], key=(round(x1, 2), round(x2, 2), round(x3, 2)), topm=lambda x, y: np.where(np.abs(y) > HW, 0, np.where(x < x3, 4, np.where(x < x2, 3, np.where((x < x1) & (np.abs(y) < 3.4), 2, 1)))))
    k = x2 > -.05; vis(tl, k); tl.scale.z = (DM + (-.01 if x3 < -.05 else -.17)) / DM; tl.location.z = -DM; 
    for o, e, h in ((trk.root, 'lime', 0.), (mxr, 'mixr', 0.), (rol.root, 'roll', 0.)):
        x = prog(e); s_ = c01((x + W - .5) / 2.4) * c01((-1.2 - x) / 2.2) if x > -90 else 0.
        if o is rol.root: rol.pose(x, .9 * math.sin(t * 1.1) * 0 + 0., -.12 if x > -90 else 0, 0.); machine(rol.root, .95 * s_)
        elif o is trk.root: o.location = (x, 0, .02); machine(o, .62 * s_)
        else: o.location = (x, 0, -.02); grow(o, .95 * s_)
    dr_ = 1. if HK() else (POP('end+.1', .5) if ON('end+.1') else 0.); xx = -6.6 + .25 * math.sin(t * 3) * (1 if HK() else 0) if HK() else -9.6 + ((NOW[0] - T_('end')) * 3.0); drive(car, min(xx, -1.6) if not HK() else xx, 0., (-.40 if HK() else -.12), W, 0., 1.35 * dr_ * ((1 - Z('rew', .3)) if HK() else 1.), 2.0); put(ppl[0], -1.6, -5.6, 0, .9, 1.); put(ppl[1], -3.6, 5.6, 0, -.9, 1.)


def overlay(p):
    t = p.t; X = .06; f = FD('rut', 'lime-.4')
    if f > 0: [p.arrow(p.S(s_ * 1.25, 1.3, X)[0], p.S(s_ * 1.25, -.1, X)[0], RED, 17, f) for s_ in (-1, 1)]
    if HK() or ON('rew', 'lime-.8'): r = np.random.default_rng(2); a = 1 - Z('rew+.6', .8) if ON('rew+.6') else 1.; [p.line(p.S([v, v - .05], [z, z + .42], .0), BLUE, 4, .7 * a, None, 0) for v, u in zip(r.uniform(YL, YH, 70), r.uniform(0, 1, 70)) for z in [7.4 * (1 - (u + t * 1.6) % 1) + .1]]
    p.tg('rut', (0, 2.0), 'rut+.1', 'lime-.4'); p.tg('lime', (0, -1.8), 'lime+.6', 'pct'); p.tg('pct', (0, -1.8), 'pct+.1', 'mixr-.4'); p.tg('mixr', (0, -2.0), 'mixr+.4', 'dep'); f = FD('dep', 'hot-.8')
    if f > 0: p.arrow(p.S(-5.0, -.02, X)[0], p.S(-5.0, -DM, X)[0], NAVY, 8, f); p.arrow(p.S(-5.0, -DM, X)[0], p.S(-5.0, -.02, X)[0], NAVY, 8, f); p.line(p.S([-HW, HW], [-DM, -DM], X), NAVY, 6, f, (15, 10), 3)
    p.tg('dep', (-6.4, -.5), 'dep', 'hot-.8'); f = FD('hot-.4', 'roll-.8')
    if f > 0:
        cx, cy, R = 540., 1130., 250.; p.poly(np.stack([cx + (R + 12) * np.cos(np.linspace(0, 2 * math.pi, 60)), cy + (R + 12) * np.sin(np.linspace(0, 2 * math.pi, 60))], -1), WH, 1., NAVY, 6, f); h = Z('warm', 1.6) if ON('warm') else 0.; bgc = tuple(mix(a, b, h * (1 - (Z('glue', 1.) if ON('glue') else 0.) * .6)) for a, b in zip((.80, .70, .60), (.96, .74, .55))); p.poly(np.stack([cx + R * np.cos(np.linspace(0, 2 * math.pi, 60)), cy + R * np.sin(np.linspace(0, 2 * math.pi, 60))], -1), bgc, 1., None, 0, f)
        r = np.random.default_rng(6); k = Z('crumb', 1.4) if ON('crumb') else 0.; g = Z('glue', 1.8) if ON('glue') else 0.; cs = np.array([[0, 0], [-120, -90], [110, -110], [130, 60], [-10, 140], [-140, 70], [10, -170]]) * 1.0; n = 84; a0 = r.uniform(0, 2 * math.pi, n); r0 = R * .90 * np.sqrt(r.uniform(0, 1, n)); an = r.uniform(0, math.pi, n); m = r.integers(0, len(cs), n)
        for i in range(n):
            q = np.array([r0[i] * math.cos(a0[i]), r0[i] * math.sin(a0[i])]); c = cs[m[i]] * (1 - .16 * g) + np.array([math.cos(a0[i]), math.sin(a0[i])]) * 44 * math.sqrt((i % 9) / 9.); q = mix(q, c, k); d = np.array([math.cos(an[i]), math.sin(an[i])]) * 21; q = q + np.array([cx, cy]); p.line([q - d, q + d], (.42, .27, .17), 11, f, None, 0)
        w = 1 - (Z('hot', 2.0) if ON('hot') else 0.); [p.dot((cx + R * .88 * math.sqrt(u) * math.cos(v), cy + R * .88 * math.sqrt(u) * math.sin(v)), 11 * (1 - .9 * (1 - w)), BLUE, f * w) for u, v in zip(r.uniform(0, 1, 60), r.uniform(0, 6.283, 60))]
        [p.dot((cx + R * .80 * math.cos(v + .3 * j), cy + R * .80 * math.sin(v) * (.3 + .1 * j)), 17, WH, f * (1 - k * .5)) for j, v in enumerate(np.linspace(0, 6.0, 7))]
        if g > 0: [p.line([np.array([cx, cy]) + cs[i] * (1 - .16 * g), np.array([cx, cy]) + mix(cs[i], cs[j], g) * (1 - .16 * g)], GR, 15, f, None, 4) for i, j in ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (2, 3), (4, 5), (1, 6), (2, 6), (3, 4), (5, 1))]
        for k_, a, b_ in (('hot', 'hot', 'crumb'), ('warm', 'warm', 'crumb'), ('crumb', 'crumb', 'glue'), ('glue', 'glue', 'roll-.8')): p.tag(k_, (540, 818 if k_ != 'warm' else 1408), FD(a, b_), T_(a)) if ON(a) else None
    p.tg('roll', (0, -2.0), 'roll+.4', 'hard'); p.tg('hard', (0, -2.0), 'hard+.1', 'end+.2')
