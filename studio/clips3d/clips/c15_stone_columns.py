"""How do you build on soft mud? Vibro stone columns: stiffness, confinement, drainage."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '15_stone_columns'; SEED = 15; FLOOR = -1.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, DB, RC = -10.2, 10.2, 13., -11.8, -8.2, .56; CY = [0., -3.2, 3.2, -6.4, 6.4]; NS = 8; TX = -6.2
l2 = lambda y: DB + .3 + .16 * np.sin(np.asarray(y) * .7 + 1)
LABELS = dict(clay=('Soft clay', ''), sand=('Dense sand', ''), sink=('Sinks', 'red'), probe=('Vibrating probe', 'navy'), out=('Stone pushed out', 'or'), col=('Stone column', 'navy'), big=('Big share', 'navy'), small=('Small share', ''), hold=('Clay holds it in', 'or'), wat=('Water gets out', 'blue'), blank=('Gravel layer', ''))


def timeline(s):
    s.shot('A', (-6, 0, -3), 30, 36, 21); s.shot('B', (0, 0, -2.3), 21.4, 13, 9); s.shot('C', (0, .1, -4.7), 12.6, 9, 6)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1050)
    t = s.say("Fill this tank, | and the soft clay under it gives way.", .5); s.ev(sink=s.cut(1) - .1); s.head('', 'How do you build<br>on soft mud?', 0, t + .3)
    s.ev(rew=t + .4); c = s.move('B', t + .3, 1.15); s.head('The idea', 'Stiffen it with stone', c - .3); t = s.say("You could dig all the clay out. | Or you can stiffen it, | with nothing but stone.", c - .1); s.ev(names=c - .1); s.heads[-1][3] = t + .3
    s.head('Step 1', 'Push in a probe', t + .4); t = s.say("A vibrating probe sinks into the ground.", t + .4); s.ev(probe=s.cut(0) - .3); s.heads[-1][3] = t + .5
    c = s.move('C', max(t + .1, s.E['probe'] + 2.2), 1.0); s.head('Step 2', 'Feed, lift, push', c - .4); t = s.say("Stones slide down to its tip. | The probe lifts a little, | then pushes back, | and forces the stone outward.", c - .4); s.ev(feed=s.cut(0) + .5, out=s.cut(3)); t = s.say("Again and again, | until a tight column reaches the surface.", t + .35); s.ev(top=t + .1); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.0); s.ev(more=c - .5); s.head('Why it works', 'Stone carries', c + .1); t = s.say("Stone is much stiffer than clay, | so it takes a big share of the weight.", c + 1.0); s.ev(blank=s.E['more'] + 1.3, load=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('Why it works', 'Clay squeezes back', t + .4); t = s.say("The clay squeezes back from the sides, | and holds the column together.", t + .45); s.ev(hold=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('Why it works', 'Water gets out', t + .4); t = s.say("And water escapes through the gaps in the stone, | so the clay gets stronger too.", t + .45); s.ev(wat=s.cut(0) + .2); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9); s.head('', 'Mud with<br>a skeleton', c - .3); t = s.say("The mud is still there. | It just got a skeleton.", c - .25, False); s.end = t + 1.7
    s.sound('rumble', s.E['sink'], 2.0, .30); s.sound('drill', s.E['probe'], s.E['top'] - s.E['probe'], -43); s.sound('drill', s.E['more'], 1.4, -43); s.sound('water', s.E['wat'], 2.6, -43)
    for k in ('probe', 'out', 'load', 'hold', 'wat'): s.sound('pop', s.E[k], 620, -30)


def cyc(t):
    """(tip depth, number of finished segments, progress of the running one)."""
    a, b = E['feed'], E['top']; n = c01((t - a) / (b - a)) * NS; i = min(NS - 1, int(n)); f = n - i; z0 = DB - .15 + 1.02 * i
    if t < a: return mix(6.5, DB - .15, ez(t, E['probe'] + .4, 2.3)), 0, 0.
    lift = ez(f, 0, .45); push = ez(f, .5, .35); return z0 + 1.62 * lift - .60 * push, i, push
def seg(t, c, i):
    """Width share of segment i of column c."""
    if t < E['probe']: return 0.
    if c == 0: _, n, f = cyc(t); return 1. if i < n or t > E['top'] else (f if i == n and t > E['feed'] else 0.)
    return pop(t, E['more'] + .16 * (c - 1) + .055 * i, .3)
def sink(t): return ez(t, E['sink'], 1.5) * (1 - ez(t, E['rew'] - .05, .4))
def bowl(y, x, s): return -s * .95 * np.exp(-((np.asarray(y) - .8) / 5.2) ** 4 - ((x - TX) / 6.6) ** 4)


def build():
    global sec, ys, tank, crane, probe, segs, tops, blank, gst, trk
    ys = grid(YL, YH, step=.4); mt = [C['topsoil'], C['clay'], C['sand']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['fill'], C['grass']], lambda x, y: np.where((np.abs(y) > 8.4) | (x < -11.8), 1, 0), W=W, amp=0., seed=5, step=.6)
    b = B(); b.cyl((0, 0, 0), (0, 0, 4.6), 4.7, C['white'], 64); b.cyl((0, 0, 4.6), (0, 0, 5.3), 4.75, C['conc'], 64, .35); b.cyl((0, 0, 0), (0, 0, .35), 4.95, C['conc2'], 64)
    for z in (1.6, 3.1, 4.5): b.cyl((0, 0, z), (0, 0, z + .10), 4.76, C['rail'], 64)
    b.cyl((0, 0, 2.05), (0, 0, 2.75), 4.755, C['red'], 64, cap=False)
    for k in range(26): q = -.9 + 1.5 * k / 25; b.box((5.05 * math.cos(q), 5.05 * math.sin(q), .4 + 4.1 * k / 25), (.75, .5, .07), C['steel'], Matrix.Rotation(q, 3, 'Z'))
    tank = b.build('tank'); crane = Crane('cr', M['yellow'], 11., 66); b = B(); b.cyl((0, 0, 0), (0, 0, .5), .03, C['red'], 20, .24); b.cyl((0, 0, .5), (0, 0, 3.0), .24, C['red'], 20); b.cyl((0, 0, 3.0), (0, 0, 3.2), .24, C['steel'], 20); b.cyl((0, 0, 3.2), (0, 0, 9.6), .19, C['navy'], 20); b.cyl((0, .30, .4), (0, .30, 9.4), .10, C['steel'], 12); [b.box((0, .16, z), (.12, .30, .10), C['steel']) for z in np.arange(1.2, 9.4, 1.6)]; probe = b.build('probe')
    r = np.random.default_rng(8); me = []; st_ = [rock_mesh(f'sr{k}', k + 80) for k in range(3)]
    for v in range(4):
        a = np.linspace(math.pi / 2, math.pi * 1.5, 19); b = B(); zz = np.linspace(-.02, 1.04, 6); rr = RC * (1 + .09 * np.sin(zz * 6 + v * 2) + .05 * r.normal(size=6)); V = [(q * math.cos(u), q * math.sin(u), z) for z, q in zip(zz, rr) for u in a]; n = len(a); b.raw(V, [(i * n + k, i * n + k + 1, (i + 1) * n + k + 1, (i + 1) * n + k) for i in range(5) for k in range(n - 1)], C['gravel'], True); b.raw([(0, s_ * q, z) for s_ in (-1, 1) for z, q in zip(zz, rr)], [(i, i + 1, i + 7, i + 6) for i in range(5)], C['gravel']); b.raw(V[-n:], [tuple(range(n))], C['gravel'])
        for k in range(17): m = st_[k % 3]; Q = np.array([list(w.co) for w in m.vertices]) * r.uniform(.26, .46) @ np.array(Matrix.Rotation(r.uniform(0, 6), 3, 'Z') @ Matrix.Rotation(r.uniform(0, 6), 3, 'Y')).T; Q += [r.uniform(-.02, .05), r.uniform(-RC * .80, RC * .80), .04 + (k + r.uniform(0, 1)) / 17]; b.raw(Q.tolist(), [tuple(p.vertices) for p in m.polygons], C['stone'] if k % 3 else C['rock'])
        me.append(b.mesh(f'seg{v}'))
    segs = [(add('seg', me[(c * 3 + i) % 4]), c, i) for c in range(5) for i in range(NS)]; tops = [(B().cyl((0, 0, -.05), (0, 0, .035), RC, C['gravel'], 22).build('top'), x, y) for x in (-3.0, -6.0, -9.0) for y in CY]; blank = B().box((-W / 2 + .7, 0, .22), (W - 1.4, 16.6, .44), C['gravel']).build('blank', None, .06); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-12.3, -9.2, 'a', .62), (-12.4, 9.0, 'f', .7), (-1.0, -9.5, 's', .7), (-1.4, 9.6, 't', .7), (-7.5, 9.5, 's', .6))]
    gst = stones(26, YL + .3, YH - .3, ZB + .4, DB - .3, lambda y, z: all(abs(y - c) > .9 for c in CY), None, (.14, .42), .9)


def crv(T): return [T, T - .30, np.minimum(T - .5, l2(ys)), np.full(len(ys), ZB)]


def pose(t):
    s = sink(t); k = round(s, 4)
    if k != getattr(sec, 'key', None): sec.key = k; dz = np.stack([bowl(ys, x, s) for x in sec.xs]); c = crv(dz[0]); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz)
    hk = t < E['rew'] + 1; g = 1 - ez(t, E['rew'], .5) if hk else pop(t, E['end'] + .05, .55); kit.grow(tank, g); tank.location = (TX, 0, -.82 * s if hk else .44); tank.rotation_euler = (-R(7) * s, 0, 0)
    z, _, _ = cyc(t); kr = inout(t, E['probe'] - .15, E['top'] + .5, .4, .35); crane.pose(-8.6, 0, .02, 0, kr * .92) if False else crane.pose(-5.6, 0, .02, 0, kr * .92); vis(probe, kr > .5 and t < E['top'] + .35); j = .022 * math.sin(t * 61); q = 1 - ez(t, E['top'], .35); probe.location = (.06, j, z + (3.0 * (1 - q) if t > E['top'] else 0)); probe.scale = (max(q, .02),) * 3 if t > E['top'] else (1, 1, 1); crane.hang((.06, j, z + 9.6), kr > .9 and t < E['top'])
    for o, c, i in segs: w = seg(t, c, i); vis(o, w > .02); o.scale = (max(.02, .30 + .70 * w), max(.02, .30 + .70 * w), 1.0); o.location = (.03, CY[c], DB - .12 + 1.02 * i)
    for i, (o, x, y) in enumerate(tops): u = pop(t, E['more'] + .7 + .03 * i, .3); kit.grow(o, u); o.location = (x, y, 0)
    b = ez(t, E['blank'], .7); vis(blank, b > .02); blank.scale = (1, max(.02, b), 1)


def overlay(p):
    t = p.t; z, n, f = cyc(t)
    p.tg('clay', (-7.6, -3.6), E['names'], E['feed'] - .6); p.tg('sand', (-7.5, -10.1), E['names'] + .15, E['feed'] - .6)
    a = fade(t, E['sink'] + .4, E['rew'] + .05)
    if a > 0: q = p.px([(-1.4, 4.6, 3.4), (-1.4, 4.6, 1.2)]); p.arrow(q[0], q[1], RED, 18, a); p.tag('sink', p.px([(-1.4, 4.7, 4.3)])[0], a, E['sink'] + .5)
    p.lab('probe', (.3, 0, max(-7.2, min(1.4, z + 1.8))), (4.6, .9 if z > -3 else -3.0), E['probe'] + 1.3, E['feed'] + .1)
    a = fade(t, E['feed'], E['top'], .2, .2)
    if a > 0:
        q = 1 - abs(2 * f - 1) if f > 0 else 0; zz = DB - .12 + 1.02 * n + .5
        for s_ in (-1, 1): p.arrow(*p.S([s_ * .62, s_ * (.62 + 1.1 * eo(f, .05, .5))], [zz, zz]), OR, 17, a * c01(q * 3)); p.arrow(*p.S([s_ * .62, s_ * (.62 + .9 * eo(f, .05, .5))], [zz - .55, zz - .75]), OR, 14, a * c01(q * 3))
        p.stream(p.S([.30, .30], [1.2, z + .5], .4), 7, 1.1, 16, 11, (.85, .76, .64), a)
    p.lab('out', (.1, 1.2, DB + 1.02 * n + .4), (3.7, max(-7.0, DB + 1.02 * n + 1.5)), E['out'], E['top'] - 1.2); p.lab('col', (.15, .45, -4.0), (3.7, -2.4), E['top'] - .7, E['more'] + .4)
    p.lab('blank', (.0, -5.0, .25), (-7.3, 2.2), E['blank'] + .5, E['load'] + .1)
    a, b = E['load'], E['hold'] - .1
    for c in CY: p.ar((c, 2.3), (c, .55), a, b, NAVY, 26, .1, .5, 2.2)
    for c in (-4.8, -1.6, 1.6, 4.8): p.ar((c, 1.5), (c, .55), a + .15, b, (.45, .55, .64), 11)
    p.tg('big', (0, 3.1), a + .3, b); p.tg('small', (4.8, 3.1), a + .45, b)
    a, b = E['hold'], E['wat'] - .1
    for c in CY:
        for zc in (-1.6, -3.4, -5.2, -7.0): [p.ar((c + s_ * 1.45, zc), (c + s_ * .68, zc), a, b, OR, 13) for s_ in (-1, 1)]
    p.tg('hold', (0, 1.6), a + .3, b)
    a = fade(t, E['wat'], E['end'] + .3, .4, .4)
    if a > 0:
        for c in CY:
            for i, zc in enumerate((-2.2, -4.3, -6.4)):
                for s_ in (-1, 1): q = [(c + s_ * 1.5, zc), (c + s_ * .7, zc), (c + s_ * .26, zc + .4), (c + s_ * .26, .5)]; p.flow(p.S([v[0] for v in q], [v[1] for v in q], .4), 4 + i, .30, 6, BLUE, a, True, .3 * i)
    p.tg('wat', (0, 1.6), E['wat'] + .3, E['end'] + .1)
