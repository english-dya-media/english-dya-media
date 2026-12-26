"""How can solid ground turn into liquid? Quick clay: marine clay, leached salt, collapse, retrogressive slide, lime-cement columns."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['qc'] = flat('c_qc', '#8496a8', .22, .12, .9)
else: from ov import *
FILE = '29_quick_clay'; SEED = 29; FLOOR = -2.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.6, -6.6; BD = [-8.1, -4.0, -1.6, .8, 3.2, 5.8]; DY = [-3.0, -3.3, -3.3, -2.8, -1.9]; DZ = [1.25, 1.65, 1.5, 1.7, 1.3]; TH = [.15, -.13, .12, -.16, .13]; RL = -.95
surf = lambda y: np.interp(y, [YL, -8.1, -6.3, YH], [-2.4, -2.4, 1.1, 2.17]); base_ = lambda y: np.interp(y, [YL, -8.1, -6.3, 5.8, YH], [-2.42, -2.42, -2.15, -1.75, -1.75]); COL = [-5.5 + 1.28 * k for k in range(9)]
LABELS = dict(salt=('Salt', 'or'), sea=('Old seabed', 'navy'), rise=('The land rises', 'gr'), wash=('Rain washes the salt out', 'blue'), qc=('Quick clay', 'red'), solid=('Looks solid', ''), small=('One small slide', 'red'), back=('It eats its way back', 'red'), drill=('Sample', 'navy'), lime=('Lime and cement', 'gr'), rock=('Protected bank', 'navy'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 20); s.shot('B', (0, 0, -.5), 22.4, 11, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (3.6 if y > 0 else 0, ZB)], 34, 980)
    t = s.say("This ground held houses for generations. | Then, in minutes, it turned to liquid.", .5); s.ev(go0=s.cut(1) - .2); t = max(t, s.E['go0'] + 3.0); s.head('', 'How can solid ground<br>turn into liquid?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Long ago', 'Mud in the sea', c - .3); t = s.say("This clay settled in the sea, long ago. | Salt helped its tiny plates stand up, | like a house of cards.", c + .1); s.ev(sea=c - .5, lens=s.cut(1) - .2); s.heads[-1][3] = t + .3
    s.head('Then', 'The salt washed out', t + .4); t = s.say("Then the land rose, | and for thousands of years, | rain washed the salt away.", t + .45); s.ev(rise=s.cut(0) + .1, rain=s.cut(1) - .1, wash=s.cut(2) - .1); s.heads[-1][3] = t + .4
    s.head('Today', 'It looks solid', t + .5); t = s.say("It still looks solid. | But shake the cards, | and they fall into their own water.", t + .55); s.ev(solid=s.cut(0) - .3, shake=s.cut(1), fall=s.cut(2)); t = max(t, s.E['fall'] + 1.8); s.heads[-1][3] = t + .3
    s.head('The slide', 'Slice by slice', t + .4); t = s.say("One small slide at the river is enough. | It frees the next slice, | and the next. | It can eat back hundreds of meters.", t + .45); s.ev(s0=s.cut(0) + .5, s1=s.cut(1) + .3, s2=s.cut(2) + .1, s3=s.cut(3) + .1, s4=s.cut(3) + .9); t = max(t, s.E['s4'] + 1.7); s.heads[-1][3] = t + .3
    s.ev(back=t + .3); s.head('Find it', 'Before you build', t + .7); t = s.say("So engineers drill first, | and test the clay in the lab.", t + 1.1); s.ev(rig=s.cut(0) - .2, lab=s.cut(1) - .2); s.heads[-1][3] = t + .4
    s.head('Fix it', 'Make it solid for good', t + .5); t = s.say("Mixed with lime and cement, | it turns hard. | And rocks protect the river bank.", t + .55); s.ev(lime=s.cut(0) - .1, rock=s.cut(2) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'Until something<br>disturbs it', c - .3); t = s.say("Solid ground, | until something disturbs it.", c - .2, False); s.end = t + 1.8
    for e in ('s0', 's1', 's2', 's3', 's4'): s.sound('rumble', s.E[e], 1.5, .34, 6 if e in ('s0', 's4') else 0)
    s.sound('rumble', s.E['go0'], 2.8, .42, 9); s.sound('water', s.E['sea'], 3.4, -38); s.sound('water', s.E['rise'], 1.8, -40); s.sound('rain', s.E['rain'], 3.4); s.sound('drill', s.E['rig'] + .3, 2.2, -44); s.sound('drill', s.E['lime'], 2.4, -44); s.sound('rumble', s.E['rock'] + .1, .9, .2); s.sound('water', s.E['fall'], 1.4, -40)
    for k in ('lens', 'rise', 'wash', 'fall', 'lab', 'lime', 'rock'): s.sound('pop', s.E[k], 620, -30)


if SIDE == '3d':
    class Mud(Sec):
        """Liquid clay; the part that has not failed yet hides behind the cut face."""
        act = -99.
        def geo(s): V = super().geo(); m = (V[:, 1] > s.act) & (V[:, 0] > -.01); V[m, 0] = -.05; return V


def hk(t): return t < E['rew'] + 1.0
def prog(t): return [ez(t, E['go0'] + .36 * i, 1.35) * (1 - ez(t, E['rew'], .8)) if hk(t) else ez(t, E[f's{i}'], 1.6) * (1 - ez(t, E['back'], .8)) for i in range(5)]
def sea(t): return RL + 4.9 * ez(t, E['sea'] - .3, 1.0) * (1 - ez(t, E['rise'], 1.9))
def isea(t): return E['sea'] - .3 < t < E['rise'] + 1.9
def life(t): return 1 - ez(t, E['rew'] + .3, .5) + ez(t, E['solid'] - .3, .6)                     # houses and trees are not there in the old times


def build():
    global sec, ys, mud, my, blocks, hs, plants, riv, sw, rig, rods, cols, tops, rocks, gst, tri
    ys = grid(YL, (BD[0],), -6.3, (BD[1],), (BD[2],), (BD[3],), (BD[4],), (BD[5],), YH, step=.4); sec = Sec('ground', ys, crv([0] * 5), [C['topsoil'], C['soil'], C['clay'], C['rock']], [C['grass'], C['clay'], C['soil2']], topm([0] * 5), W=W, amp=0., seed=5, step=.7)
    my = np.linspace(YL + .004, BD[5] - .004, 76); mud = Mud('mud', my, [base_(my), base_(my) - .01], [C['qc']], [C['qc']], None, W=W - .01, amp=.05, seed=8, x0=.02, step=.6); blocks = []; r = np.random.default_rng(3)
    for i in range(5):
        a, b = BD[i], BD[i + 1]; v = [-7.2, -6.3, b] if i == 0 else [a, b]; yc = (a + b) / 2; zc = float(base_(yc)) + .8; top = [float(surf(y)) for y in v]; bs = [max(z - 1.55, float(base_(y)) + DZ[i] + .28) for y, z in zip(v, top)]; row = []
        for k in range(3):
            o = B(); x0, x1 = (-.012 if k == 0 else 4.2 * k + .02), 4.2 * (k + 1) - .02
            for d0, d1, m in ((0, .25, 'grass'), (.25, 1.2, 'soil'), (1.2, 99, 'clay')): U = [(y - yc, max(z - d0, q) - zc) for y, z, q in zip(v, top, bs)]; D = [(y - yc, max(z - d1, q) - zc) for y, z, q in zip(v, top, bs)]; o.prism(U + D[::-1], x0, x1, C['topsoil' if m == 'grass' else m])
            n = [(y - yc, z - zc) for y, z in zip(v, top)]; [o.raw([(p_[0], x0, p_[1] + .004), (q[0], x0, q[1] + .004), (q[0], x1, q[1] + .004), (p_[0], x1, p_[1] + .004)], [(0, 1, 2, 3)], C['soil2' if i == 0 and h == 0 else 'grass']) for h, (p_, q) in enumerate(zip(n, n[1:]))]
            o = o.build(f'bl{i}{k}'); o.location = (0, yc, zc); o.rotation_euler.z = math.pi / 2; e = empty(f'be{i}{k}'); e.location = (0, yc, zc); o.parent = e; o.location = (0, 0, 0); row.append((e, o, yc, zc, r.uniform(-.05, .05), r.uniform(-.35, .35) if k else 0., r.uniform(-.25, .15) if k else 0.))
        blocks.append(row)
    def ride(o, i, k, x, y): e, _, yc, zc, *_ = blocks[i][k]; o.parent = e; o.location = (x, y - yc, float(surf(y)) - zc - .02); return o
    hs = [ride(house('h1', 3.6, 3.1, 2.4, 'cream', 'roof'), 4, 1, -6.3, 4.5), house('h2', 3.8, 3.2, 2.5, 'sage', 'slate')]; hs[1].location = (-4.2, 8.9, float(surf(8.9)) - .04); plants = [ride(plant(k, x, y, 0, s_), i, j, x, y) for i, j, x, y, k, s_ in ((1, 0, -1.6, -2.9, 'a', .55), (1, 1, -6.4, -2.7, 'f', .62), (2, 0, -2.6, -.3, 's', .8), (2, 2, -10.4, -.4, 'a', .6), (3, 0, -1.2, 2.1, 'f', .6), (3, 1, -6.8, 1.9, 'c', .4), (0, 1, -5.6, -5.3, 's', .8), (4, 0, -1.4, 4.6, 't', .7), (4, 2, -10.6, 4.5, 'f', .66))]
    plants += [plant(k, x, y, float(surf(y)), s_) for x, y, k, s_ in ((-1.2, 10.4, 'a', .55), (-9.8, 8.4, 'a', .6), (-11.0, 10.8, 'f', .66), (-1.0, 6.9, 'b', .5))]
    y = np.linspace(YL + .004, -6.7, 24); riv = Water('river', y, surf(y) - .05, W, level=RL); y = np.linspace(YL + .004, YH - .004, 60); sw = Water('sea', y, surf(y) - .05, W, level=RL)
    b = B(); [b.cyl((1.1 * math.cos(q), 1.1 * math.sin(q), 0), (0, 0, 3.6), .07, C['red'], 8) for q in (math.pi / 2, math.pi / 2 + 2.1, math.pi / 2 + 4.2)]; b.cyl((0, 0, 3.4), (0, 0, 3.9), .16, C['navy'], 12); b.box((-1.7, .5, .55), (1.3, 1.0, 1.0), C['navy']); tri = b.build('tri'); rods = rod('drod', .075, C['rail'], 10); rig = worker('w', 1); cols = [halfcyl(f'col{i}', .43, 'conc2', 20) for i in range(len(COL))]
    b = B(); [b.cyl((-1.2 - 1.45 * j, y + (.6 if j % 2 else 0), float(surf(y)) - .1), (-1.2 - 1.45 * j, y + (.6 if j % 2 else 0), float(surf(y + .3)) + .05), .42, C['conc'], 20) for j in range(8) for y in COL if y + .6 < 5.6 and not (-8.6 < -1.2 - 1.45 * j < -4 and y > 2.4)]; tops = b.build('tops'); rocks = pebbles(110, ((-W + .4, .14), (-8.9, -6.2), (0, 0)), (.6, 1.1), 7, 'rock')
    gst = stones(26, YL + .3, YH - .3, ZB + .4, -4.9, lambda y, z: True, None, (.16, .46), .9)


def crv(q): T = surf(ys).copy(); [T.__setitem__((ys >= BD[i]) & (ys <= BD[i + 1]), base_(ys)[(ys >= BD[i]) & (ys <= BD[i + 1])]) for i in range(5) if q[i] > 1e-4]; s_ = surf(ys); return [T, np.minimum(T, s_ - .25), np.minimum(T, s_ - 1.2), np.minimum(T - .01, -4.55 + .16 * np.sin(ys * .7)), np.full(len(ys), ZB)]
def topm(q): return lambda x, y: np.where(y < -6.35, 2, np.where(sum(((y > BD[i]) & (y < BD[i + 1])) * float(q[i] > 1e-4) for i in range(5)) > 0, 1, 0))


def pose(t):
    q = prog(t); k = tuple(v > 1e-4 for v in q)
    if k != getattr(sec, 'key', None): sec.key = k; sec.set(crv(q), topm=topm(q))
    if (k3 := tuple(round(v, 3) for v in q)) != getattr(mud, 'key', None):
        mud.key = k3; b = base_(my) - .03; front = BD[0] + 1.2 - 5.0 * q[0]; T = np.interp(my, [YL, -7, 5.8], [-.85, -.5, .1]) + .07 * np.sin(my * 2.3); z = b + (T - b) * q[0] * sms(front - 1.0, front + .5, my) * (my < BD[0] + .01)
        for i in range(5): z = np.where((my > BD[i]) & (my <= BD[i + 1]) & (q[i] > 1e-4), mix(np.maximum(surf(my) - .02 - 1.36 * sms(-7.2, -6.2, my), b), T, ez(q[i], 0, .8)), z)
        mud.act = max([BD[i + 1] for i in range(5) if q[i] > 1e-4] or [-99.]); mud.set([z, b - .01]); vis(mud.o, q[0] > 1e-4)
    for i, row in enumerate(blocks):
        for e, o, yc, zc, a, b, c in row: u = q[i]; vis(o, u > 1e-4); e.location = (0, yc + (DY[i] + b) * u, zc - (DZ[i] + c) * u ** .8); e.rotation_euler.x = (TH[i] + a) * u
    g = life(t); [kit.grow(o, g if o in hs else o['s'] * g) for o in hs + plants]; s = isea(t); vis(sw.o, s); vis(riv.o, not s); s and sw.level(sea(t))
    a = inout(t, E['rig'], E['lime'] + .1, .4, .35); y0 = -.6; kit.grow(tri, a); tri.location = (-.55, y0, float(surf(y0))); kit.grow(rig, a); rig.location = (-1.0, y0 + 1.9, float(surf(y0 + 1.9))); rig.rotation_euler.z = -1.6; d = ez(t, E['rig'] + .35, 1.6) * (1 - ez(t, E['lime'] - .3, .4)); bar(rods, (.03, y0, float(surf(y0)) + 3.4 * a), (.03, y0, float(surf(y0)) + .3 - 5.6 * d), a > .9)
    for i, o in enumerate(cols): u = ez(t, E['lime'] + .12 * i, .9); y = COL[i]; o.location.x = .03; o.location.y = y; z1 = float(surf(y)) - .02 if y > -6.3 else 0; zspan(o, mix(z1, -4.35, u), z1, u > .02)
    vis(tops, t > E['lime'] + .3); tops.location.z = -.12 * (1 - ez(t, E['lime'] + .3, 1.0))
    for i, o in enumerate(rocks): y = o.location.y; u = c01((t - E['rock'] - .006 * i) / .45); o.location.z = float(surf(y)) + .10 + 3.0 * (1 - u) ** 2; kit.grow(o, o['s'] * u)
    [vis(o, True) for o, _, _ in gst]


def overlay(p):
    t = p.t; q = prog(t); f = fade(t, E['sea'] + .4, E['rise'] + .5, .5, .4); L = sea(t)
    if f > 0:                                                                   # mud sinking to the seabed
        r = np.random.default_rng(2); n = 110; y, ph, k, x = r.uniform(YL + .3, YH - .3, n), r.uniform(0, 1, n), r.uniform(.7, 1.2, n), r.uniform(-1.5, .1, n); u = (ph + t * .22 * k) % 1; s_ = surf(y); z = L - .15 - (L - .15 - s_) * u; P = p.px(np.stack([x + .1, y + .15 * np.sin(t + ph * 9), z], -1)); [p.dot(P[i], 5.2, (.40, .48, .56), f * min(1, u[i] * 7, (1 - u[i]) * 7) * .95, 0) for i in range(n) if z[i] < L - .3]
    p.tg('sea', (6.8, 1.0), E['sea'] + .9, E['rise'] + .2); f = fade(t, E['rise'] + .1, E['rain'] + .5, .3, .4); [p.ar((y, -5.9), (y, -3.4), E['rise'] + .1 * i, E['rain'] + .5, GR, 26) for i, y in enumerate((-4.6, 0, 4.6))]; p.tg('rise', (-7.6, -4.9), E['rise'] + .3, E['rain'] + .4)
    p.rain(fade(t, E['rain'], E['solid'] + .1, .5, .5), (-7, .2, YL, YH), 8.6, lambda y: max(float(surf(y)), RL), 110, 3); f = fade(t, E['wash'] - .2, E['solid'] + .3, .4, .4); [p.stream(p.S([y, y - .5, y - 1.6, y - 3.2], [surf(y) - .3, -.8, -2.6, -4.0]), 3, .42, 46, 6, (.20, .56, .86), f, .37 * i) for i, y in enumerate(np.arange(-4.2, 11, 1.7))]; p.tg('wash', (5.0, -1.4), E['wash'] + .2, E['solid'] + .1)
    f = max(fade(t, E['lens'], E['s0'] - .5, .35, .3), fade(t, E['lab'], E['lime'] - .1, .35, .3)); u = p.t < E['back']; salt = 1 - ez(t, E['wash'], 2.2); sh = fade(t, E['shake'], E['fall'] + .5, .2, .3) * 1.; fall = ez(t, E['fall'], 1.3) if u else ez(t, E['lab'] + .7, 1.2); cards(p, (236, 612) if u else (862, 612), 172, f, salt if u else 0., fall, p.S(-2.4 if u else -.6, -1.6 if u else -2.8)[0], stir=sh if u else fade(t, E['lab'] + .4, E['lab'] + 1.4))
    f = fade(t, E['lens'] + .4, E['wash'] + .3); f > 0 and (p.line([(420, 520), (352, 552)], NAVY, 4, f, None, 4), p.tag('salt', (478, 505), f, E['lens'] + .4)); p.tg('solid', (3.6, -1.2), E['solid'] + .1, E['fall']); f = fade(t, E['fall'] + .4, E['s0'] - .3); p.tag('qc', (236, 836), f, E['fall'] + .4); f = fade(t, E['lab'] + .8, E['lime'] - .1); p.tag('qc', (862, 836), f, E['lab'] + .8)
    p.lab('small', (.1, -6.0, .3), (-7.4, 3.0), E['s0'] + .1, E['s1'] + .3)
    if not hk(t):
        f = fade(t, E['s1'], E['back'] + .1, .4, .3); y1 = BD[1] + sum((BD[i + 1] - BD[i]) * q[i] for i in range(1, 5)); p.arrow(*p.S([-5.6, y1], [6.5, 6.5]), RED, 24, f); p.tg('back', (-2.4, 7.85), E['s2'], E['back'] + .1)
    for e, i in [(E['go0'] + .36 * k, k) for k in range(5)] + [(E[f's{k}'], k) for k in range(5)]: p.dust(e + .3, [(-.4 - 1.5 * j, BD[i + 1] - .3, .9) for j in range(6)], 1.2, 1.1, 4 + i, 46)
    p.tg('drill', (2.6, -3.4), E['rig'] + 1.7, E['lime']); p.lab('lime', (.1, COL[6], -1.6), (7.0, -3.2), E['lime'] + .7, E['end']); p.lab('rock', (.1, -7.2, -.3), (-7.6, 2.8), E['rock'] + .4, E['end'])
