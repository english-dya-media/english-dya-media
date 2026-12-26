"""How do you save a leaning tower? Pisa: softer clay on one side, lean moves the load, soil extraction from below the high side."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['marb'] = flat('c_marb', '#f0e9da', .8, .05, .8); C['marb2'] = flat('c_marb2', '#d9cfba', .85, .05, .8); C['silt'] = flat('c_silt', '#c8a877', .95, .11, .8, 0, .3, 3.)
else: from ov import *
FILE = '38_leaning_tower'; SEED = 38; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.4, -9.0; XT, RF, DF, HT = -2.55, 2.55, 1.35, 9.9; T1, T0 = math.radians(6.4), math.radians(4.0); DR = (((-9.6, .35), (-2.35, -2.75)), ((-8.4, .35), (-1.75, -2.45)), ((-10.6, .35), (-2.95, -3.15)))
l1 = lambda y: -3.5 + .18 * np.sin(np.asarray(y) * .5 + 1)
LABELS = dict(soft=('Softer here', 'red'), firm=('Firmer here', 'gr'), load=('The weight moves over', 'red'), pull=('Pull? It could break', 'navy'), dig=('Dig here? It falls', 'navy'), high=('High side', 'gr'), drill=('Thin drills', 'navy'), out=('Soil comes out', 'or'), close=('The gap closes', 'gr'), half=('Back by half a degree', 'gr'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 18); s.shot('B', (0, 0, -.2), 22.4, 10, 7); s.shot('C', (0, -3.4, -1.0), 14.6, 10, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HT + .4 if abs(y) < 3 else 0, ZB)], 34, 960)
    t = s.say("The Tower of Pisa leaned a little more every year. | One day it would have fallen.", .5); s.ev(lean=.5); t = max(t, 4.2); s.head('', 'How do you save<br>a leaning tower?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('Why it leans', 'One side is softer', c - .3); t = s.say("Under one side, | the ground was softer. | So the tower tilted, | and the tilt pushed even more weight that way.", c - .1); s.ev(soft=s.cut(0) + .2, tilt=s.cut(2) - .1, load=s.cut(3) - .1); s.heads[-1][3] = t + .4
    s.head('What not to do', "Don't pull, don't dig", t + .5); t = s.say("You can't pull it straight. | It could break. | And digging on the low side would bring it down.", t + .55); s.ev(pull=s.cut(0) + .1, x1=s.cut(1) - .1, dig=s.cut(2) + .1, x2=s.cut(2) + 1.3, wrong=t + .35); s.heads[-1][3] = t + .4
    c = s.move('C', t + .3, 1.1); s.head('The strange idea', 'Dig under the high side', c - .4); t = s.say("So engineers did something strange. | They took soil away | from under the high side.", c - .1); s.ev(high=s.cut(0) + .5, drill=s.cut(1) - .3); s.heads[-1][3] = t + .3
    s.head('A little at a time', 'Thin slanted drills', t + .4); t = s.say("Thin slanted drills | pulled out a little soil at a time, | and the ground slowly closed each gap.", t + .45); s.ev(cav=s.cut(1) - .1, shut=s.cut(2)); t = max(t, s.E['shut'] + 1.5); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.1); s.head('It worked', 'It turned back', c - .4); t = s.say("The tower settled on that side, | and turned back by about half a degree.", c - .1); s.ev(turn=s.cut(0) + .1, half=s.cut(1) + .4); t = max(t, s.E['turn'] + 2.9); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'Still leaning.<br>Now safe.', c - .3); t = s.say("They didn't push the tower up. | They let the other side down.", c - .25, False); s.end = t + 1.8
    s.sound('rumble', s.E['lean'] + .3, 2.8, .18); s.sound('rumble', s.E['tilt'], 2.4, .22); s.sound('drill', s.E['drill'] + .2, 2.4, -42); s.sound('drill', s.E['cav'], 2.0, -44); s.sound('rumble', s.E['shut'] + .2, 1.2, .2); s.sound('rumble', s.E['turn'], 2.8, .22)
    for k in ('soft', 'load', 'x1', 'x2', 'high', 'drill', 'half'): s.sound('pop', s.E[k], 620, -30)


def lean(t):
    if t < E['soft']: return mix(math.radians(4.6), T1, ez(t, E['lean'], 3.2)) * (1 - ez(t, E['soft'] - 1.0, .9))
    return T1 * ez(t, E['tilt'], 3.2) - .10 * T1 * ez(t, E['shut'], 1.6) - (.9 * T1 - T0) * ez(t, E['turn'], 2.8)
def body(y, z, th): return y * math.cos(th) + z * math.sin(th), -y * math.sin(th) + z * math.cos(th)        # tower coordinates (from the middle of its base) to section
def foot(y, z, t): th = lean(t); a, b = body(y, z, th); return a, b - DF - .10 * th / T1 - .16 * c01((T1 - th) / T1) * (t > E['shut'])
def ground(y, t): y = np.asarray(y, float); th = lean(t); return -.32 * th / T1 * np.exp(-((y - 3.4) / 1.5) ** 2) - .10 * ez(t, E['shut'], 3) * np.exp(-((y + 3.6) / 1.6) ** 2)
def rods(t, i): return ez(t, E['drill'] + .35 * i, 1.7) * (1 - ez(t, E['turn'] - .5, .7))


def build():
    global sec, tw, rig, dr, wk, gst, plants
    ys = np.linspace(YL, YH, 100); tm = lambda x, y: np.where((y - 0) ** 2 + (x - XT) ** 2 < 3.75 ** 2, 1, 0); sec = Sec('ground', ys, crv(0., ys), [C['topsoil'], C['silt'], C['clay2'], C['sand']], [C['grass'], C['pav']], tm, W=W, amp=0., seed=5, step=.4)
    b = B(); c = lambda z0, z1, r, m, n=40: b.cyl((0, 0, z0), (0, 0, z1), r, C[m], n); z = DF; b.box((-XT / 2 + .02, 0, DF / 2 - .02), (-XT + .02, 2 * RF, DF - .04), C['marb2']); c(0, DF, RF, 'marb2', 48); c(z, z + .3, 2.35, 'marb2', 48); c(z, z + 1.95, 2.05, 'marb', 48)
    for k in range(15): a = 2 * math.pi * k / 15; b.cyl((2.05 * math.cos(a), 2.05 * math.sin(a), z), (2.05 * math.cos(a), 2.05 * math.sin(a), z + 1.8), .09, C['marb2'], 8)
    z += 1.95; c(z - .06, z + .12, 2.28, 'marb2', 48); z += .12
    for l in range(6):
        c(z, z + .92, 1.62, 'marb2', 40)
        for k in range(22): a = 2 * math.pi * (k + .5 * (l % 2)) / 22; q = (2.02 * math.cos(a), 2.02 * math.sin(a)); b.cyl((*q, z), (*q, z + .74), .062, C['marb'], 7)
        c(z + .74, z + .92, 2.12, 'marb', 48); c(z + .92, z + 1.0, 2.26, 'marb2', 48); z += 1.0
    c(z, z + 1.15, 1.42, 'marb', 36); c(z + 1.15, z + 1.32, 1.58, 'marb2', 36)
    for k in range(10): a = 2 * math.pi * k / 10; b.box((1.40 * math.cos(a), 1.40 * math.sin(a), z + .58), (.16, .42, .72), C['slate'], Matrix.Rotation(a, 3, 'Z'))
    tw = b.build('tower'); rig = AnchorRig(); dr = [rod(f'dr{i}', .11, C['steel'], 12) for i in range(3)]; wk = [worker('w1', 1), worker('w2', 2), worker('w3', 3)]
    plants = [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-9.4, -8.6, 'c', .72), (-10.6, -5.4, 'c', .62), (-9.8, 5.6, 'c', .72), (-10.4, 8.8, 'a', .7), (-3.2, 9.4, 'c', .62), (-6.4, 10.4, 's', .8))]; gst = stones(30, YL + .3, YH - .3, ZB + .4, -7.9, lambda y, z: True, None, (.14, .40), .9)


def crv(t, ys): T = ground(ys, t) if t > .3 else 0 * ys; return [T, T - .26, np.minimum(T - .3, l1(ys)), np.full(len(ys), -7.5) + .15 * np.sin(ys * .6), np.full(len(ys), ZB)]


def pose(t):
    ys = sec.ys; k = tuple(np.round(ground(ys[::9], t), 3))
    if k != getattr(sec, 'key', None): sec.key = k; sec.set(crv(t, ys))
    a, b = foot(0, 0, t); tw.location = (XT, a, b); tw.rotation_euler.x = -lean(t); on = inout(t, E['drill'] - .6, E['turn'] - .1, .45, .4); q = DR[1]; an = math.atan2(q[0][1] - q[1][1], q[1][0] - q[0][0]); rig.pose(-1.25, -9.0, .02, math.pi / 2, an); machine(rig.root, on * .80)
    for i, o in enumerate(dr): u = rods(t, i); p, q = np.array(DR[i][0]), np.array(DR[i][1]); e = mix(p, q, u); bar(o, (.07, *p), (.07, *e), u > .02)
    for o, (x, y, h) in zip(wk, ((-3.0, -6.6, .6), (-4.2, -10.4, 1.2), (-2.4, 5.2, 2.6))): kit.grow(o, 1. if o is wk[2] else on); o.location = (x, y, float(ground(y, t))); o.rotation_euler.z = h


def overlay(p):
    t = p.t; th = lean(t); S = lambda y, z, x=.10: p.S(*foot(y, z, t), x)[0]
    f = fade(t, E['soft'], E['pull'] + .1, .5, .4); an = np.linspace(0, 2 * math.pi, 50); p.poly(p.S(2.6 + 2.3 * np.cos(an), -2.55 + .92 * np.sin(an)), RED, .38, WH, 4, f, (14, 10)); p.lab('soft', (.1, 3.0, -2.6), (7.4, -4.4), E['soft'] + .2, E['pull'] + .1); p.lab('firm', (.1, -2.8, -2.6), (-7.4, -4.4), E['soft'] + .5, E['pull'] + .1)
    f = fade(t, E['tilt'], E['pull'] + .1, .4, .3)
    for i in range(7): y = -2.25 + .75 * i; L = .45 + (.28 + .34 * (y / 2.25)) * 1.3 * th / T1 + .35; u = np.array([foot(y, -.10, t), foot(y, -.10 - L, t)]); q = p.S(u[:, 0], u[:, 1]); p.arrow(q[0], q[1], mix(np.array(OR), np.array(RED), c01((y + 2.2) / 4.4)), 15, f)
    f = fade(t, E['load'], E['pull'] + .1, .4, .3); g = foot(0, DF + 4.6, t); p.dot(p.S(*g, .3)[0], 13, RED, f); p.line(p.S([g[0], g[0]], [g[1], .05], .3), RED, 6, f, (15, 11)); p.arrow(*p.S([g[0], g[0]], [.9, -.9], .3), RED, 20, f); p.tag('load', p.S(5.9, 6.6)[0], f, E['load'] + .1)
    f = fade(t, E['pull'], E['dig'] + .2, .3, .3); a = foot(-2.0, DF + 6.2, t); q = p.S([-10.8, a[0]], [.4, a[1]], .3); p.line(q, NAVY, 9, f * eo(t, E['pull'], .5)); p.arrow(mix(q[1], q[0], .12), mix(q[1], q[0], .44), NAVY, 20, f); p.cross(mix(q[1], q[0], .62), 40 * pop(t, E['x1']), f * (t > E['x1'])); p.tag('pull', p.S(-7.0, 8.9)[0], f, E['x1'])
    f = fade(t, E['dig'], E['wrong'], .3, .3); p.poly(p.S([2.9, 7.0, 6.4, 3.3], [0, 0, -2.2, -2.2]), WH, .35, NAVY, 5, f, (14, 10)); p.arrow(*p.S([4.9, 4.9], [2.9, .2]), NAVY, 26, f); p.cross(p.S(4.9, -1.1)[0], 46 * pop(t, E['x2']), f * (t > E['x2'])); p.tag('dig', p.S(6.6, 3.9)[0], f, E['dig'] + .2)
    p.tg('high', (-5.2, 2.6), E['high'], E['cav']); p.ar((-3.0, 1.5), (-3.0, -.55), E['high'] + .2, E['cav'], GR, 22) if False else None; p.lab('drill', (.1, -6.4, -1.0), (-8.2, -3.6), E['drill'] + .8, E['turn'] - .4)
    for i in range(3):                                                         # small gaps under the high side open, soil runs up the drill, gaps close
        a, b = np.array(DR[i][0]), np.array(DR[i][1]); u = b - a; u = u / np.linalg.norm(u); k = ez(t, E['cav'] + .25 * i, 1.0) * (1 - ez(t, E['shut'] + .2 * i, 1.3)); f = fade(t, E['cav'], E['turn'] + .2)
        if k > .02: an = np.linspace(0, 2 * math.pi, 40); m = np.array([-u[1], u[0]]); q = b + .35 * u; P = q[None] + (np.cos(an) * .85 * (.4 + .6 * k))[:, None] * u + (np.sin(an) * .30 * k)[:, None] * m; p.poly(p.S(P[:, 0], P[:, 1]), (.20, .13, .08), .92, WH, 3, f)
        v = fade(t, E['cav'] + .2 * i, E['shut'] + .5, .3, .4); r = np.random.default_rng(3 + i)
        for j in range(9): w = (t * .55 + r.uniform()) % 1; q = mix(b, a, w); v > 0 and p.dot(p.S(q[0], q[1] + r.uniform(-.05, .05), .22)[0], r.uniform(6, 10), (.79, .62, .38), v * min(1, w * 7, (1 - w) * 7), 2)
    p.lab('out', (.2, -8.6, .3), (-7.2, 3.6), E['cav'] + .4, E['shut'] + .2); p.lab('close', (.1, -2.0, -2.7), (.6, -4.9), E['shut'] + .5, E['turn'] - .4); [p.ar((q, -1.55), (q, -2.15), E['shut'] + .4, E['turn'] - .3, GR, 17) for q in (-2.6, -1.7, -.9)]
    f = fade(t, E['turn'] + .3, E['end'], .4, .3)
    if f > 0: a0 = foot(0, DF + HT - 1.2, E['turn']); g = foot(0, DF, t); R_ = 9.6; an = np.linspace(T1 * 1.35, T0 * .25, 20) + .02; q = p.S(g[0] + R_ * np.sin(an) + .5, g[1] + R_ * np.cos(an), .2); k = max(4, int(20 * eo(t, E['turn'] + .3, 1.6))); p.curve(q[:k], GR, 20, f); p.ar((-3.6, 2.4), (-3.6, .25), E['turn'], E['end'], GR, 26)
    p.tg('half', (-5.4, 9.2), E['half'], E['end'])
