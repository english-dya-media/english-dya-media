"""How does a tunnel boring machine work? Long section through an earth-pressure shield."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '21_tunnel_boring_machine'; SEED = 21; FLOOR = -1.; TITLE_FRONT = True; TOPFADE = (298, 346)
YL, YH, W, ZB, ZC = -12., 12., 12.4, -14.2, -7.9; RE, RL, RI = 2.62, 2.40, 2.06; RW = 1.5; LS = 7.2; YC = 4.6
l1 = lambda y: -3.0 + .2 * np.sin(np.asarray(y) * .5 + 1); l2 = lambda y: -12.4 + .2 * np.sin(np.asarray(y) * .6)
LABELS = dict(wheel=('Cutting wheel', 'navy'), cham=('Soil chamber', 'or'), hold=('Holds the face', 'gr'), screw=('Screw', 'navy'), belt=('Conveyor belt', ''), fast=('Too fast: it sinks', 'red'), slow=('Too slow: it rises', 'or'), seg=('Concrete segment', ''), arm=('Robot arm', 'navy'), jack=('Jacks push', 'red'), go=('One step forward', 'gr'), grout=('Grout', 'or'))


def timeline(s):
    s.shot('A', (-6, 0, -4), 32, 33, 20); s.shot('B', (0, .9, -5.0), 21.0, 12, 7); s.shot('C', (0, 1.2, -6.4), 14.4, 11, 6)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1090)
    t = s.say("This machine eats the ground in front, | and builds a tunnel behind it.", .5); s.ev(go0=.35, ring0=t - .5); s.head('', 'How does a tunnel<br>boring machine work?', 0, t + .3)
    c = s.move('B', t + .3, 1.15); s.head('At the front', 'A wheel scrapes', c - .3); t = s.say("At the front, a big wheel turns, | and scrapes the soil off the face.", c - .1); s.ev(wheel=s.cut(0), names=s.cut(0)); s.heads[-1][3] = t + .3
    s.head('Behind it', 'Soil holds the face', t + .4); t = s.say("The soil fills a chamber behind the wheel. | Its pressure holds the face up.", t + .45); s.ev(cham=s.cut(0) + .2, hold=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('The balance', 'Out as fast as in', t + .4); t = s.say("A screw takes the soil out, | exactly as fast as the wheel brings it in.", t + .45); s.ev(screw=s.cut(0)); t = s.say("Too fast, and the street above sinks. | Too slow, and it rises.", t + .4); s.ev(fast=s.cut(0) + .1, slow=s.cut(1) + .1); s.ev(calm=t + .5); s.heads[-1][3] = t + .5
    c = s.move('C', t + .5, 1.0); s.ev(go1=c - .7); s.head('At the back', 'It builds the tunnel', c - .4); t = s.say("Inside the shield, | an arm sets concrete segments, | one by one, | until they close a ring.", c - .1); s.ev(arm=s.cut(1) - .2); s.ev(seg=s.E['arm'] + .3); t = max(t, s.E['seg'] + 3.1); s.ev(ring=t - .3); s.heads[-1][3] = t + .3
    s.head('One step', 'It pushes off the ring', t + .4); t = s.say("Then jacks push against that ring, | and the machine moves one step forward.", t + .45); s.ev(jack=s.cut(0) + .1, go2=s.cut(1) - .1); t = s.say("Behind the shield, | grout fills the thin gap around the ring.", max(t + .4, s.E['go2'] + 1.6)); s.ev(grout=s.cut(0)); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'A factory that<br>crawls underground', c - .3); t = s.say("It is a factory | that crawls through the earth.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['go0'], 3.2, -40); s.sound('drill', s.E['wheel'], 8.0, -45); s.sound('rumble', s.E['fast'], 1.3, .22); s.sound('drill', s.E['go2'], 1.8, -41); s.sound('water', s.E['grout'], 1.6, -44)
    for k in ('cham', 'screw', 'jack', 'grout'): s.sound('pop', s.E[k], 620, -30)
    for i in range(4): s.sound('pop', s.E['seg'] + .75 * i + .55, 330, -30)


def face_(t): return 2.6 + RW * (ez(t, E['go0'], 3.2) + ez(t, E['go1'], 1.5) + ez(t, E['go2'], 1.7) + ez(t, E['end'] + .6, 2.4) * .0)
def nring(t): return 0 + (t > E['ring0'] + .9) + (t > E['ring'] + .1)                    # rings finished since the start
def yr(t): return 2.6 - 4.9 + RW * nring(t)
def segk(t, i):
    """Progress of segment i of the ring being built."""
    if t < E['go1']: return ez(t, E['ring0'] + .16 * i, .3)
    return ez(t, E['seg'] + .75 * i, .6)
def bump(t): return -.85 * ez(t, E['fast'], .8) * (1 - ez(t, E['slow'] - .1, .7)) + .62 * ez(t, E['slow'], .8) * (1 - ez(t, E['calm'], .7))
def surf(y, t): return bump(t) * np.exp(-((np.asarray(y) - YC) / 2.3) ** 2)
def yspan(o, y0, y1, on=True): on = on and y1 - y0 > .02; vis(o, on); o.location.y = y0; o.scale.z = max(y1 - y0, .01)


def build():
    global sec, ys, rings, shield, wheel, teeth, cham, bulk, motors, tubeo, helix, belt, jacks, rods, pieces, arm, grt, tail, cars, gst, wk, PSI
    ys = grid(YL, -2., 1.0, 8.4, YH, step=.45); ys = np.unique(np.round(np.concatenate([ys, np.arange(1.6, 8.2, .2)]), 4)); mt = [C['asph'], C['fill'], C['clay'], C['rock']]; sec = Sec('ground', ys, crv(0. * ys), mt, [C['pav'], C['asph'], C['grass']], lambda x, y: np.where(np.abs(y - YC) < 2.3, 1, np.where(y > 8.6, 2, 0)), W=W, amp=0., seed=5, step=.7)
    LN, LD = lit('conc', .30), lit('conc2', .30); Q = -math.pi / 2; flat_ = lambda o: (setattr(o.rotation_euler, 'x', Q), setattr(o.location, 'z', ZC), o)[2]; rings = [flat_(halftube(f'ring{k}', RI, RL, LN if k % 2 else LD)) for k in range(12)]; shield = flat_(halftube('shield', RE - .13, RE + .03, 'navy')); wheel = flat_(halfcyl('wheel', RE + .05, 'yellow', 34)); cham = flat_(halfcyl('cham', RE - .13, 'soil2', 30)); bulk = flat_(halfcyl('bulk', RE - .12, 'steel', 30)); grt = flat_(halftube('grout', RL + .01, RE + .02, 'grout')); [setattr(o.location, 'x', .012) for o in (*rings, shield, cham, bulk, grt)]; wheel.location.x = .02
    b = B(); [b.box((0, 0, 0), (.20, .26, .30), C['steel'])]; m = b.mesh('tooth'); teeth = [add('tooth', m) for _ in range(9)]; b = B(); [b.cyl((x, 0, z), (x, -1.15, z), .36, C['red'], 18) for x, z in ((-.45, 1.35), (-1.55, .35), (-.55, -.45))]; [b.cyl((x, -1.15, z), (x, -1.3, z), .28, C['black'], 18) for x, z in ((-.45, 1.35), (-1.55, .35), (-.55, -.45))]; motors = b.build('motors'); motors.location.z = ZC
    P0, P1 = Vector((0, -1.5, -1.70)), Vector((0, -7.0, .85)); d = (P1 - P0).normalized(); PSI = math.atan2(-d.y, d.z); LSC = (P1 - P0).length; tubeo = halftube('screwtube', .44, .52, 'sky'); tubeo.scale.z = LSC; helix = auger('helix', .42, LSC, 0.); helix['L'] = LSC
    b = B(); b.box((0, -8, 0), (.95, 16, .10), C['black']); [b.cyl((-.5, y, -.14), (.5, y, -.14), .09, C['steel'], 10) for y in np.arange(-.4, -15.8, -1.2)]; [b.box((x, -8, -.22), (.07, 16, .12), C['yellow']) for x in (-.52, .52)]; belt = b.build('belt')
    AJ = [math.radians(q) for q in (92, 135, 180, 225, 268)]; jacks = B(); [jacks.cyl((2.22 * math.cos(q), -3.2, 2.22 * math.sin(q)), (2.22 * math.cos(q), -4.6, 2.22 * math.sin(q)), .19, C['red'], 16) for q in AJ]; jacks = jacks.build('jacks'); rods = [(rod('jrod', .10, C['rail'], 12), q) for q in AJ]; pieces = []
    for i in range(4):
        a = np.radians(np.linspace(270 - 45 * i, 270 - 45 * (i + 1), 9)); V = [(r * math.cos(q), y, r * math.sin(q)) for y in (0.02, RW - .02) for r in (RI, RL) for q in a]; n = 9; F = []
        for k in range(8): F += [(k, k + 1, k + 1 + 2 * n, k + 2 * n), (n + k, 3 * n + k, 3 * n + k + 1, n + k + 1), (k, n + k, n + k + 1, k + 1), (2 * n + k, 2 * n + k + 1, 3 * n + k + 1, 3 * n + k)]
        F += [(0, 2 * n, 3 * n, n), (n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1)]; o = add('piece', nmesh('piece', V, F, [C[LN if i % 2 else LD]])); o.location.z = ZC; pieces.append(o)
    b = B(); b.box((0, 0, .85), (.34, .30, 1.7), C['yellow']); b.box((0, 0, 1.72), (.8, .34, .16), C['navy']); b.cyl((0, -.3, 0), (0, .3, 0), .34, C['navy'], 20); arm = b.build('arm'); cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; wk = [worker(f'w{k}', k) for k in range(2)]
    for o, x, y in ((tower('t1', 5.0, 4.6, 4.8, 'terra', 2, 3, 3, shop=True, hut=False), -3.2, -8.6), (tower('t2', 5.0, 4.6, 5.8, 'sky', 3, 3, 3, hut=False), -9.0, -8.6), (house('h1', 4.4, 3.6, 2.7, 'cream', 'roof'), -3.4, -2.2)): o.location = (x, y, 0)
    [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-9.8, -3.0, 'a', .7), (-2.2, 10.4, 'b', .72), (-6.4, 10.8, 'a', .66), (-10.4, 10.4, 'f', .7), (-1.0, 8.9, 's', .7))]; dashes(YC, W, .02); gst = stones(44, YL + .3, YH - .3, ZB + .4, -.9, lambda y, z: abs(z - float(l1(y))) > .3 and abs(z - float(l2(y))) > .3 and abs(z - ZC) > RE + .4, None, (.14, .40), .9)


def crv(T): return [T, T - .26, np.minimum(T - .3, l1(ys) + .55 * T), l2(ys), np.full(len(ys), ZB)]


def pose(t):
    F = face_(t); R0 = yr(t); u = bump(t); k = round(F, 3), round(u, 3)
    if k != getattr(sec, 'key', None):
        sec.key = k; T = surf(ys, t); c = crv(T); c[0] = np.zeros(len(ys)); op = ys < F - .28; sec.set(c, dz=np.repeat(T[None], sec.nx, 0), gap=(np.where(op, ZC + RE, ZC), np.where(op, ZC - RE, ZC)))
    for i, o in enumerate(rings): y1 = R0 - RW * i; yspan(o, max(YL, y1 - RW + .025), y1, y1 > YL + .1)
    yspan(shield, F - LS, F - .55); yspan(wheel, F - .55, F + .06); yspan(cham, F - 1.95, F - .55); yspan(bulk, F - 2.12, F - 1.95); yspan(grt, YL, F - LS - .02); motors.location.y = F - 2.1; w = t * .9
    for i, o in enumerate(teeth): q = ((i + .55 * (min(t, 4.5) + min(max(t - E['wheel'] + .3, 0), E['calm'] - E['wheel'] + .3) + min(max(t - E['go2'], 0), 1.8))) % 9) / 9; z = RE * .97 * (1 - 2 * q); o.location = (.05, F + .16, ZC + z); s_ = min(1, (1 - abs(1 - 2 * q)) * 8); kit.grow(o, s_)
    P0 = Vector((-.10, F - 1.5, ZC - 1.70)); m = Matrix.Translation(P0) @ Matrix.Rotation(PSI, 4, 'X'); tubeo.matrix_world = m @ Matrix.Diagonal((1, 1, helix['L'], 1)); helix.matrix_world = m @ Matrix.Rotation(-5.2 * (min(max(t - E['screw'], 0), E['calm'] - E['screw'])), 4, 'Z'); belt.location = (-.55, F - 6.7, ZC + .15); belt.scale.y = (F - 6.7 - YL - .1) / 16
    jacks.location = (.0, F, ZC); st_ = F - 4.6
    build_ = (E['arm'] - .2 < t < E['ring'] + .35); yend = R0 if not build_ else mix(R0, st_ - .25, ez(t, E['arm'] - .2, .5) * (1 - ez(t, E['ring'] + .05, .3)))
    if t < E['go1'] and t > E['ring0'] - .3: yend = mix(R0, st_ - .25, ez(t, E['ring0'] - .3, .25)) if t < E['ring0'] + .9 else R0
    for o, q in rods: bar(o, (2.22 * math.cos(q), yend, ZC + 2.22 * math.sin(q)), (2.22 * math.cos(q), st_ + .05, ZC + 2.22 * math.sin(q)))
    bl = (E['ring0'] <= t < E['ring0'] + .9) or (E['seg'] - .1 <= t < E['ring'] + .1); y0 = R0
    for i, o in enumerate(pieces): v = segk(t, i); vis(o, bl and v > .03); a = math.radians(247.5 - 45 * i); r_ = -.75 * (1 - v); o.location = (.012 + r_ * math.cos(a), y0, ZC + r_ * math.sin(a))
    ka = inout(t, E['arm'] - .1, E['ring'] + .3, .3, .3); kit.grow(arm, ka); i = min(3, max(0, int((t - E['seg'] + .15) / .75))); f = c01(((t - E['seg'] + .15) / .75 - i) / .35) if t > E['seg'] - .15 else 0; a0 = 247.5 - 45 * max(0, i - 1) if i > 0 else 285; a = math.radians(mix(a0, 247.5 - 45 * i, f * f * (3 - 2 * f))); arm.location = (-.05, y0 + RW / 2, ZC); arm.rotation_euler = (0, math.pi / 2 - a, 0); arm.scale.z = ka * (.80 + .22 * segk(t, i)) if ka > .01 else .004
    for o, x0, v, y in ((cars[0], -9., 1.7, YC + 1.0), (cars[1], -3.5, -1.6, YC - 1.0)): drive(o, x0 + v * (t % 6.2) if v > 0 else -W + ((x0 + W + v * t) % W), y, .02 + float(surf(y, t)), W, 0 if v > 0 else math.pi, 1, 2.5)
    for i, (o, x, dy) in enumerate(((wk[0], -1.1, -8.4), (wk[1], -1.3, -10.6))): o.location = (x, F + dy, ZC - 1.75); o.rotation_euler.z = 1.2 * i + 1.0; vis(o, F + dy > YL + .6); 


def overlay(p):
    t = p.t; F = face_(t); BR = (.52, .33, .19)
    f = fade(t, E['wheel'] - .2, E['calm'] + .1)
    for i, z in enumerate((-1.9, -.95, 0., .95, 1.9)): p.flow(p.S([F + .75, F + .2, F - .4, F - 1.5], [ZC + z * 1.05, ZC + z, ZC + z * .95, ZC + z * .75 - .2]), 4, .42, 8, BR, f, True, .27 * i)
    p.lab('wheel', (.1, F - .25, ZC + 1.7), (F + 2.4, ZC + 4.0), E['wheel'] + .1, E['cham'] + .1); p.lab('cham', (.1, F - 1.3, ZC - 1.0), (F + 1.2, ZC - 4.0), E['cham'], E['calm'] - .1)
    a, b = E['hold'], E['screw'] + .3
    for z in (-1.7, -.6, .6, 1.7): p.ar((F - .9, ZC + z), (F + .95, ZC + z), a, b, GR, 17); p.ar((F + 2.9, ZC + z), (F + 1.15, ZC + z), a - .3, b, RED, 14)
    p.tg('hold', (F + 1.6, ZC + 3.4), a + .2, b)
    f = fade(t, E['screw'], E['calm'] + .1, .3, .3); q = p.S([F - 1.4, F - 1.75, F - 6.6, F - 7.1, F - 7.2, -9, YL], [ZC - 1.4, ZC - 1.62, ZC + .62, ZC + .85, ZC + .42, ZC + .36, ZC + .36], .1); p.flow(q, 17, .16, 9, BR, f)
    p.lab('screw', (.4, F - 4.2, ZC - .45), (F - 7.0, ZC - 3.7), E['screw'] + .1, E['calm'] - .1); p.lab('belt', (.1, F - 9.6, ZC + .4), (F - 11.2, ZC + 3.6), E['screw'] + .9, E['calm'] - .1)
    for k, a, b, s_, c in (('fast', E['fast'] + .3, E['slow'], -1, RED), ('slow', E['slow'] + .35, E['calm'] + .2, 1, OR)):
        z = float(surf(YC, t)); [p.ar((y, z + (.35 if s_ > 0 else 2.1)), (y, z + (2.0 if s_ > 0 else .45)), a, b, c, 20) for y in (YC - 1.5, YC + 1.5)]; p.tg(k, (YC + .2, 3.4), a + .1, b); y = np.linspace(YC - 5, YC + 5, 40); g = fade(t, a, b); p.line(p.S(y, 0 * y + .03), WH, 5, g, (14, 11), 0)
    p.lab('arm', (.2, yr(t) + .75, ZC + .1), (F - 1.2, ZC + 3.9) if False else (yr(t) + 4.6, ZC - 3.6), E['arm'] + .2, E['ring']); p.lab('seg', (.1, yr(t) + .7, ZC - RL + .15), (yr(t) - 1.6, ZC - 4.0), E['seg'] + .4, E['ring'])
    a, b = E['jack'], E['grout'] + .1; f = fade(t, a, b); y1 = yr(t)
    for z in (2.2, -2.2): q = p.S([y1 + .75, y1 - .95], [ZC + z * .78, ZC + z * .78], .2); p.arrow(q[0], mix(q[0], q[1], eo(t, a, .5)), RED, 18, f)
    p.tg('jack', (y1 - 1.7, ZC + .1), a + .15, b); f = fade(t, E['go2'], b); q = p.S([F - 4.2, F - .6], [ZC + 3.25] * 2); p.arrow(q[0], mix(q[0], q[1], eo(t, E['go2'], .5)), GR, 24, f); p.tg('go', (F - 2.6, ZC + 4.25), E['go2'] + .1, b)
    p.lab('grout', (.1, F - LS - .9, ZC + (RL + RE) / 2), (F - LS + .8, ZC + 4.0), E['grout'] + .1, E['end'] + .1)
