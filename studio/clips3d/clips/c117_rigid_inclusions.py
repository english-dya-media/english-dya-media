"""Rigid inclusions: soft ground, displacement columns down to firm ground, gravel cushion (load transfer platform), arching to the heads, soil takes a small part, thin floor."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['cush'] = flat('c_cush', '#cdbf9f', .95, .14, 1.6, 0, .4, 5.); C['col'] = flat('c_col', '#e2dfd7', .85, .05, .8)
else: from ov import *
FILE = '117_piles_that_dont_touch'; SEED = 117; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.6, 10.6, 12.4, -9.4; COL = np.arange(-7.5, 7.6, 2.5); TG, ZT, HW, DT = .85, -7.0, 8.4, .8
LABELS = dict(soft=('Soft ground', ''), firm=('Firm ground', ''), sink=('It sinks', 'red'), col=('Thin concrete columns', 'navy'), cush=('A cushion of gravel', 'or'), gap=("They don't touch", 'red'), arch=('Small arches', 'or'), much=('Columns: about 80%', 'navy'), few=('Soil: about 20%', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.3, 20.8), (0, -.9, 9.4), top=[(-5, 0, 5.6)], cy=1080)
    t = hook(s, "These columns carry a whole warehouse. | But look closely: | they don't even touch it.", "Columns that<br>don't touch")
    t = beat(s, t, 'The problem', 'Soft ground', "The ground is soft, and the building is wide. | Put it straight on top, | and it sinks.", 'B', soft=(0, .2), sink=(1, .3)); t = max(t, s.E['sink'] + 2.6)
    t = beat(s, t, 'Step 1', 'Thin, stiff columns', "So a drill pushes the soil aside, | and leaves a thin column of concrete behind. | Row after row, down to firm ground.", drill=(0, .3), col=(2, .2)); t = max(t, s.E['drill'] + 6.6)
    t = beat(s, t, 'Step 2', 'Now the trick', "Now comes the trick: | a cushion of gravel, packed tight. | Only then comes the floor.", cush=(1, -.5), floor=(2, .2)); t = max(t, s.E['floor'] + 1.7)
    t = beat(s, t, 'Inside the cushion', 'The load finds its way', "Inside the cushion, the stones lean on each other. | They form small arches, | and lead the load to the columns.", 'C', arch=(1, -.2), lead=(2, 0)); t = max(t, s.E['lead'] + 1.9)
    t = beat(s, t, 'And the soft soil?', 'It helps a little', "The soft soil still carries its part. | But so little that it hardly sinks.", much=(0, 0), few=(0, .8)); t = max(t, s.E['few'] + 3.0)
    close(s, t, "So the floor stays flat, | and it can be thin.", 'Not touching<br>is the trick')
    pops(s, 'soft sink col cush arch much few'); s.sound('rumble', s.E['sink'], 1.8, .40); s.sound('drill', s.E['drill'], 5.4, .26); s.sound('rumble', s.E['cush'], 2.4, .30)


def ss_(v): v = c01(v); return v * v * (3 - 2 * v)
def fr():
    """Which column the drill is at, how deep its tip is, how far the row is done."""
    if not ON('drill') or HK(.6): return -1, 0., 0.
    u = (NOW[0] - T_('drill')) / DT; n = int(u)
    if n > 6: return 7, 0., 7.
    f = u - n; d = ss_((f - .14) / .36) if f < .5 else 1 - ss_((f - .5) / .42); return n, d, u
def sinkv(): return 0. if HK(.6) or not ON('sink') or ON('drill') else .95 * Z('sink', 1.6) * (1 - Z('drill-.75', .5) if ON('drill-.75') else 1.)


def build():
    global G, cols, cu, seg, hl, fk, rig, au, rol, ppl
    ys = np.unique(np.concatenate([grid(YL, (-HW,), (HW,), YH, step=.35)])); G = Ground(ys, W, [lambda y: -6.3 + .13 * np.sin(y * .6)], ['clay', 'sand2'], ZB, surf=0., skin=.14, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < HW + .5) & (x > -9.8), 1, 0)); G.stones(20, lambda y, z: z > -6.3 or np.min(np.abs(COL - y)) < .5, (.12, .30), z1=-6.4)
    cols = [halfcyl(f'co{i}', .27, 'col', 20) for i in range(7)]; [o.location.__setitem__(slice(0, 2), (.012, float(y))) for o, y in zip(cols, COL)]
    cu = extrude2('cu', [(-9.0, .0), (9.0, 0), (8.75, TG), (-8.75, TG)], .010, -9.7, 'cush', 'cush'); e = np.linspace(-8.7, 8.7, 9); seg = [stonepack(f'sg{i}', ((-.22, .03), (a, b), (.03, TG - .03)), .19, ['stone', 'gravel', 'lime'], i + 3, .80) for i, (a, b) in enumerate(zip(e, e[1:]))]
    hl = empty('hl'); b = B(); b.box((-4.6, 0, .13), (9.2, 2 * HW, .26), C['conc']); [b.box((-4.6, s_ * (HW - .1), 2.35), (9.2, .2, 4.3), C['sky']) for s_ in (-1, 1)]; b.box((-9.1, 0, 2.35), (.2, 2 * HW, 4.3), C['cream']); r = np.random.default_rng(4); cl = [C[q] for q in ('wood', 'terra', 'white', 'yellow', 'wood')]
    for x in (-3.4, -6.4):
        for y in (-6.6, -4.2, 4.2, 6.6):
            [b.box((x + sx * .5, y + sy * 1.0, 1.75), (.08, .08, 3.1), C['blue']) for sx in (-1, 1) for sy in (-1, 1)]
            for z in (.42, 1.47, 2.52): b.box((x, y, z), (1.0, 2.0, .07), C['red']); [b.box((x, y - .62 + .62 * j, z + .04 + h / 2), (.7, .5, h), cl[int(r.integers(5))]) for j in range(3) for h in (float(r.uniform(.42, .74)),)]
    b.build('hb', hl); o = extrude2('rf', [(-HW - .3, 4.45), (HW + .3, 4.45), (HW + .3, 4.70), (0, 5.55), (-HW - .3, 4.70)], .06, -9.4, 'navy', 'slate'); o.parent = hl
    fk = B().box((0, 0, .55), (.8, 1.1, .7), C['yellow']).box((0, -.25, 1.35), (.7, .06, .06), C['black']).box((0, .62, 1.0), (.6, .08, 1.9), C['black']).box((0, 1.05, .42), (.6, .8, .08), C['black']).box((0, 1.08, .80), (.62, .68, .66), C['wood']); [fk.cyl((sx * .42 - .07, sy, .24), (sx * .42 + .07, sy, .24), .24, C['black'], 16) for sx in (-1, 1) for sy in (-.35, .38)]; fk = fk.build('fk', hl, .02); rig = rigonly('rg'); au = auger('au', .25, 1.7, 9.0); rol = Roller('rol'); ppl = people(3); G.plants('a -10.8 -9.8 .8, s -3.0 -9.9 .7, f -11.4 9.6 .9, s -4.4 9.9 .8')


def pose(t):
    out = Z('rew+.05', .45) if ON('rew+.05') else 0.; S = sinkv(); y = G.y_; pr = np.where(np.abs(y) < HW, 1., np.exp(-((np.abs(y) - HW) / .9) ** 2)); G.cut(-S * pr, sink=S * pr, key=round(S, 3)); n, d, u = fr(); hk = HK(.6)
    if hk: k, z, c = 1 - out, TG, 1 - out
    else: k = Z('rew+.7', .5) * (1 - Z('drill-.75', .5) if ON('drill-.75') else 1.) if not ON('drill') else (Z('floor', .7) if ON('floor') else 0.); z = TG if ON('drill') else 0.; c = Z('cush', 2.6) if ON('cush') else 0.
    axis_(hl, k, 2); [vis(o, k > .01) for o in hl.children]; hl.location = (0, 0, z - S); fk.location = (-1.6, .9 * math.sin(t * .8), .26); fk.rotation_euler.z = 0. if math.cos(t * .8) > 0 else 0.
    for i, o in enumerate(cols):
        if hk: zspan(o, ZT, mix(ZT, -.012, c), c > .02)
        else: zspan(o, ZT, -.012 if i < n else mix(-.02, ZT, d) if i == n and u - n > .5 else ZT, i < n or (i == n and u - n > .52))
    yscale(cu, c, -9.0); fy = -9.0 + 18. * c; [vis(o, -8.7 + 17.4 / 8 * (i + 1) < fy + (0 if c < .999 else 9)) for i, o in enumerate(seg)]
    kr = IO('drill-.35', 'cush-.7', .35, .4) if ON('drill-.35') and not hk else 0.; m = min(max(n, 0), 6); yr = COL[0] if n < 1 else mix(COL[m - 1], COL[m], ss_((u - n) / .14)) if n < 7 else COL[6]; rigpose(rig, -1.5, float(yr), 0., 0., .80 * kr); vis(au, kr > .9 and n < 7); au.location = (0., float(yr), mix(.12, ZT, d if n < 7 else 0.)); au.rotation_euler.z = -t * 9
    q = IO('cush-.1', 'floor-.5', .25, .35) if ON('cush-.1') and not hk else 0.; rol.pose(-2.4, min(fy - .9, 7.6) if c > .06 else -8.4, TG * c01(c * 9) + .01, math.pi / 2); machine(rol.root, .74 * q); rol.root.scale = (max(.74 * q, .004),) * 3
    put(ppl[0], -1.2, -9.7, 0, .7, 1.); put(ppl[1], -2.0, 9.6, 0, -.8, 1.); put(ppl[2], -1.0, -1.9, z + .26 - S, 1.1, 1. if k > .95 else 0.)


def overlay(p):
    t = p.t; X = .10; S = sinkv(); f = FD('sink', 'drill-.8')
    p.tg('soft', (0, -4.4), 'soft', 'drill-.5'); p.tg('firm', (-8.6, -8.0), 'col', 'floor+.9'); p.tg('sink', (0, 6.9 - S), 'sink+.2', 'drill-.8')
    if f > 0: [p.arrow(p.S(s_ * 9.5, 2.3 - S, X)[0], p.S(s_ * 9.5, .7 - S, X)[0], RED, 17, f) for s_ in (-1, 1)]
    p.lab('col', (.1, 2.5, -5.0), (5.4, -8.4), 'col', 'cush-.4'); p.tg('cush', (0, 2.6), 'cush+.4', 'floor-.1'); f = FD('arch-.7', 'end+.1') if ON('arch-.7') else 0.
    if f > 0: [p.arrow(p.S(v, TG + 1.25, X)[0], p.S(v, TG + .32, X)[0], NAVY, 8, f) for v in np.arange(-4.2, 4.3, .7)]
    f = FD('arch', 'end+.1')
    if f > 0:
        k = Z('arch', 1.0)
        for a, b in zip(COL[1:], COL[2:-1]):
            v = np.linspace(0, 1, 40); g = np.abs(v - .5) <= .5 * k + .001; q = p.S(a + .13 + (b - a - .26) * v[g], .05 + (TG - .20) * (1 - np.abs(2 * v[g] - 1) ** 2.4), X); p.line(q, OR, 11, f, None, 4)
            if ON('lead-.1'): h = len(q) // 2; [p.flow(w_, 6, .7, 7, RED, FD('lead-.1', 'end+.1')) for w_ in (q[h:], q[:h + 1][::-1])]
    p.tg('arch', (1.25, TG + 1.75), 'arch+.3', 'much-.5'); f = FD('lead', 'end+.1')
    if f > 0: k = Z('lead', .7); [p.arrow(p.S(v, -.35, X)[0], p.S(v, -.35 - 2.3 * max(.1, k), X)[0], RED, 24, f) for v in COL[2:5]]
    f = FD('few', 'end+.1')
    if f > 0: [p.arrow(p.S(v, -.25, X)[0], p.S(v, -.95, X)[0], GR, 9, f) for a in (-3.75, -1.25, 1.25, 3.75) for v in (a - .4, a + .4)]
    p.tg('much', (0, -3.35), 'much', 'end+.1'); p.lab('few', (.1, 1.65, -.92), (2.75, -4.7), 'few', 'end+.1'); p.lab('gap', (.1, -2.5, .06), (-2.6, -2.0), 'arch-1.9', 'arch-.1')
