"""How do you give an old house new legs? Underpinning with micropiles: weak soil under one corner, drilling through the footing, bar and grout, crossed pairs."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['weak'] = flat('c_weak', '#8c6a4c', .95, .15, .8, 0, .3, 3.); C['old'] = flat('c_old', '#ecdcbb', .9, .07, .8)
else: from ov import *
FILE = '39_micropiles'; SEED = 39; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 11.6, -8.6; YF = 4.2; DP = 5.2
P1, P2 = ((-6.05, 2.5), (-4.36, -.72), (-1.22, -6.7)), ((-2.42, 2.38), (-4.05, -.72), (-7.18, -6.7))          # (behind the drill, through the footing, tip)
weak = lambda y: np.interp(y, [YL, -9.6, -7.6, -5.0, -2.8, -.4, 1.4, YH], [-1.6, -2.0, -3.6, -4.5, -4.2, -2.4, -1.45, -1.35])
LABELS = dict(sink=('Sinking', 'red'), weak=('Weak soil', 'red'), firm=('Firm ground', 'gr'), foot=('Old footing', ''), drill=('Through the footing', 'navy'), bar=('Steel bar', 'navy'), grout=('Cement grout', 'or'), plate=('Dinner plate', 'a'), pile=('Micropile', 'a'), cars=('Dozens of cars', 'gr'), pair=('Crossed legs', 'gr'), it=('Italy, 1950s', 'navy'), skip=('Past the weak soil', 'gr'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 18); s.shot('B', (0, 0, -.5), 22.4, 11, 8); s.shot('C', (0, -4.0, -1.2), 13.8, 9, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (7.2 if abs(y) < 3 else 0, ZB)], 34, 980)
    t = s.say("This house has stood for a hundred years. | Now one corner is sinking.", .5); s.ev(sink=s.cut(1) - .1); t = max(t, 4.2); s.head('', 'How do you give<br>an old house new legs?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('The problem', 'A weak corner', c - .3); t = s.say("Its footings are shallow, | and under this corner, the soil is weak. | Firm ground lies deeper.", c - .1); s.ev(foot=s.cut(0) + .2, weak=s.cut(1) + .2, firm=s.cut(2)); s.heads[-1][3] = t + .3
    c = s.move('C', t + .3, 1.1); s.head('The idea', 'Straight through', c - .4); t = s.say("So a small drill goes | right through the old footing, | from the yard, | or even from inside a room.", c - .1); s.ev(d1=s.cut(0) + .1, d2=s.cut(3) - .5); t = max(t, s.E['d2'] + 2.2); s.heads[-1][3] = t + .3
    s.head('New legs', 'Steel and cement', t + .4); t = s.say("A steel bar goes in, | and cement fills the hole.", t + .45); s.ev(bar=s.cut(0), grt=s.cut(1) - .1); t = max(t, s.E['grt'] + 1.5); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.1); s.head('How strong?', 'Thin but mighty', c - .4); t = s.say("Each leg is no wider than a dinner plate, | yet it can carry dozens of cars.", c - .1); s.ev(plate=s.cut(0) + .2, cars=s.cut(1) + .3); s.heads[-1][3] = t + .5
    s.head('Where from?', 'Italy, 1950s', t + .6); t = s.say("Engineers in Italy invented them in the nineteen fifties, | to save old buildings.", t + .65); s.ev(it=s.cut(0) + .3, pair=s.cut(1) - .2); s.heads[-1][3] = t + .4
    s.head('The result', 'It stops sinking', t + .5); t = s.say("Now the weight goes past the weak soil, | into firm ground.", t + .55); s.ev(load=s.cut(0) + .2, tip=s.cut(1)); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'New legs for<br>an old house', c - .3); t = s.say("New legs, | for an old house.", c - .15, False); s.end = t + 1.8
    s.sound('rumble', s.E['sink'] - .2, 2.0, .26); s.sound('drill', s.E['d1'] + .2, 2.4, -40); s.sound('drill', s.E['d2'] + .1, 2.2, -42); s.sound('rumble', s.E['bar'], .8, .16); s.sound('water', s.E['grt'], 1.6, -42)
    for k in ('sink', 'foot', 'weak', 'firm', 'bar', 'plate', 'cars', 'it', 'load', 'tip'): s.sound('pop', s.E[k], 620, -30)


def S_(t): return .16 + .38 * ez(t, E['sink'] - .3, 2.2) + .05 * c01((t - E['weak']) / 14) * (1 if t < E['load'] else 1)
def drop(y, t): return -S_(min(t, E['load'])) * np.clip((.3 - np.asarray(y, float)) / 4.5, 0, 1.2) ** 1.5
def ground(y, t): y = np.asarray(y, float); return -.45 * S_(min(t, E['load'])) * np.exp(-((y + 4.3) / 1.3) ** 2)
def along(P, u):
    """Point on a drill path; u = 0 at the drill, 1 at the tip."""
    a, m, b = [np.array(q) for q in P]; L1, L2 = np.linalg.norm(m - a), np.linalg.norm(b - m); d = u * (L1 + L2); return a + (m - a) * d / L1 if d < L1 else m + (b - m) * (d - L1) / L2


def build():
    global sec, hs, co, foot, rigs, hole, stl, grt, wk, gst
    ys = np.linspace(YL, YH, 100); sec = Sec('ground', ys, crv(1., ys), [C['topsoil'], C['weak'], C['clay2']], [C['grass']], None, W=W, amp=0., seed=5, step=.7)
    b = B(); xm = -DP / 2
    for y, w in ((-YF, .42), (0, .24), (YF, .42)): b.box((xm, y, 2.55), (DP, w, 5.1), C['old'])
    b.box((-DP + .1, 0, 2.55), (.22, 2 * YF, 5.1), C[lit('white', .42)]); [b.box((xm, 0, z), (DP - .04, 2 * YF - .06, .20), C[lit('wood', .16)]) for z in (.12, 2.62, 5.12)]
    for s_ in (-1, 1): e, r = (s_ * 4.95, 4.72), (0, 7.05); b.prism([], 0, 0, C['roof']) if False else None; V = [(x, y, z) for x in (-DP - .35, .30) for y, z in (e, r, (r[0], r[1] + .30), (e[0], e[1] + .30))]; b.raw(V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)] if s_ > 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (1, 5, 4, 0), (2, 6, 5, 1), (3, 7, 6, 2), (0, 4, 7, 3)], C['roof'])
    b.raw([(-DP + .1, -4.2, 5.1), (-DP + .1, 4.2, 5.1), (-DP + .1, 0, 7.05)], [(0, 1, 2)], C[lit('white', .42)]); b.box((-3.4, 2.3, 6.7), (.75, .75, 1.9), C['brick'])
    for y in (-2.1, 2.1):
        for z in (1.5, 4.0): b.box((-DP + .23, y, z), (.06, 1.5, 1.3), C['old']); b.box((-DP + .27, y, z), (.06, 1.2, 1.0), C[lit('sky', .5)])
    for x in (-1.5, -3.6):
        for z in (1.5, 4.0): b.box((x, YF + .23, z), (1.1, .08, 1.3), C['white']); b.box((x, YF + .27, z), (.9, .08, 1.1), C['glass']); [b.box((x + s_ * .82, YF + .25, z), (.42, .07, 1.3), C['green']) for s_ in (-1, 1)]
    b.box((-3.4, 2.4, .62), (1.5, 2.3, .55), C[lit('blue', .2)]); b.box((-4.1, 2.4, 1.1), (.35, 2.3, .9), C[lit('blue', .2)]); b.box((-3.5, -2.2, 3.02), (2.0, 1.9, .5), C[lit('red', .2)]); b.box((-4.5, -2.2, 3.3), (.18, 1.9, 1.0), C['wood']); b.box((-2.6, -2.2, 3.30), (.0 + .5, 1.7, .16), C['white']); b.cyl((-3.6, 2.1, 2.7), (-3.6, 2.1, 3.5), .07, C['wood'], 10); b.cyl((-3.6, 2.1, 3.5), (-3.6, 2.1, 3.6), .75, C['wood'], 24); b.cyl((-4.2, .8, .2), (-4.2, .8, 1.7), .05, C['slate'], 8); b.cyl((-4.2, .8, 1.6), (-4.2, .8, 2.1), .32, C['yellow'], 18, .18)
    hs = b.build('old', None, .02); hs.location.x = .025; c = np.empty(len(hs.data.vertices) * 3, np.float32); hs.data.vertices.foreach_get('co', c); co = c.reshape(-1, 3).copy(); foot = []
    for y, w in ((-YF, 1.5), (0, 1.0), (YF, 1.5)): q = B(); q.box((xm + .04, 0, -.22), (DP, w * .52, .5), C['conc2']); q.box((xm + .05, 0, -.80), (DP + .02, w, .74), C['stone']); o = q.build('ft', None, .03); o['y'] = y; foot.append(o)
    rigs = [AnchorRig('r1'), AnchorRig('r2')]; hole = [rod(f'ho{i}', .17, C['steel'], 14) for i in range(2)]; stl = [rod(f'st{i}', .06, C['rebar'], 10) for i in range(2)]; grt = [rod(f'gr{i}', .185, C['conc'], 18) for i in range(2)]; wk = worker('w1', 1)
    for x, y, k, s_ in ((-8.8, -8.4, 'a', .72), (-10.0, 6.6, 'f', .76), (-2.6, 9.6, 'a', .66), (-1.0, 7.6, 's', .8), (-8.6, 10.2, 'c', .6), (-9.8, -3.6, 'f', .7)): plant(k, x, y, 0, s_)
    gst = stones(40, YL + .3, YH - .3, ZB + .4, -1.9, lambda y, z: z < float(weak(y)) - .35, None, (.14, .42), .9)


def crv(t, ys): T = ground(ys, t) if t > .3 else 0 * ys; return [T, T - .26, np.minimum(T - .3, weak(ys)), np.full(len(ys), ZB)]


def pose(t):
    ys = sec.ys; s = round(S_(min(t, E['load'])), 4)
    if s != getattr(sec, 'key', None):
        sec.key = s; sec.set(crv(t, ys)); c = co.copy(); d = drop(c[:, 1], t); c[:, 1] += d * c[:, 2] * .05; c[:, 2] += d; hs.data.vertices.foreach_set('co', c.ravel()); hs.data.update(); [o.__setattr__('location', (0, o['y'], float(drop(o['y'], t)))) for o in foot]
    for i, (P, e, q, h, k, dz) in enumerate(((P1, 'd1', rigs[0], math.pi / 2, .62, 0.), (P2, 'd2', rigs[1], -math.pi / 2, .46, .22))):
        u = ez(t, E[e] + .25, 1.9 if i else 2.2); out = ez(t, E['bar'] - .55, .65); a, b = along(P, .02), along(P, max(.03, u * (1 - out))); on = inout(t, E[e] - .5, E['bar'] + .05, .45, .4); bar(hole[i], (.09, *a), (.09, *b), u * (1 - out) > .035); an = math.atan2(P[1][1] - P[2][1], abs(P[2][0] - P[1][0])); y0 = P[0][0] - math.copysign(.62 if i == 0 else .36, P[2][0] - P[1][0]); q.pose(-1.0 if i == 0 else -.95, y0, dz + (float(drop(y0, t)) if i else 0), h, an); machine(q.root, on * k)
        v = ez(t, E['bar'] + .12 * i, .9); a = along(P, .30); bar(stl[i], (.27, *a), (.27, *along(P, mix(.30, .985, v))), v > .02); g = ez(t, E['grt'] + .1 * i, 1.4); bar(grt[i], (.07, *along(P, 1.)), (.07, *along(P, mix(1., .33, g))), g > .02)
    kit.grow(wk, inout(t, E['d1'] - .4, E['bar'] + .6, .4, .4)); wk.location = (-2.4, -9.2, 0); wk.rotation_euler.z = 1.2


def caricon(p, x, y, s_, col, a):
    c = p.c; c.set_source_rgba(*col, a); path(c, [(x - s_, y), (x - s_, y - .42 * s_), (x - .62 * s_, y - .50 * s_), (x - .34 * s_, y - .92 * s_), (x + .36 * s_, y - .92 * s_), (x + .66 * s_, y - .48 * s_), (x + s_, y - .38 * s_), (x + s_, y)], True); c.fill(); [p.dot((x + k * s_ * .56, y), s_ * .20, NAVY, a, 1.5) for k in (-1, 1)]


def overlay(p):
    t = p.t; dl = float(drop(-YF, t)); f = max(fade(t, E['sink'] - .1, E['foot'], .3, .3), fade(t, E['foot'], E['d1'] - .4, .3, .3)); p.ar((-6.2, 3.6), (-6.2, 1.5), E['sink'], E['d1'] - .4, RED, 26); p.tg('sink', (-7.6, 4.5), E['sink'] + .1, E['d1'] - .4)
    k = c01((S_(min(t, E['load'])) - .15) / .35); o = lambda y, z: p.px([(-DP + .32, y, z + float(drop(y, t)))])[0]                # crack in the back wall, stepping up from the corner
    for q in (((-3.3, .3), (-2.9, .9), (-3.0, 1.0), (-2.5, 1.75), (-2.6, 1.9), (-1.9, 2.5)), ((-3.1, 2.8), (-2.7, 3.3), (-2.8, 3.45), (-1.2, 4.6), (-.7, 5.0))): p.crack([o(*r) for r in q], max(.05, k), .3 + .7 * k, (.45, .14, .08), 5 + 4 * k)
    p.lab('foot', (.2, -YF + .3, -.8 + dl), (-1.0, -3.0) if False else (2.0, -2.9), E['foot'], E['d1'] - .3); p.lab('weak', (.1, -5.6, -2.9), (-8.6, -5.4), E['weak'], E['d1'] - .3); p.tg('firm', (5.4, -6.2), E['firm'], E['d1'] - .3); f = fade(t, E['weak'], E['d1'] - .1, .4, .4); y = np.linspace(-9.4, .6, 40); p.poly(np.vstack([p.S(y, np.minimum(ground(y, t) - .28, 0)), p.S(y[::-1], weak(y[::-1]))]), RED, .20, None, 5, f)
    p.lab('drill', (.3, -4.35, -.8 + dl), (-1.2, -2.6), E['d1'] + 1.2, E['bar'] - .2); r = np.random.default_rng(6)
    for i, (P, e) in enumerate(((P1, 'd1'), (P2, 'd2'))):
        a = fade(t, E[e] + .4, E[e] + 2.5, .3, .4); u = ez(t, E[e] + .25, 1.9 if i else 2.2)
        for j in range(8): w = (t * .9 + r.uniform()) % 1; q = along(P, mix(u, .34, w)); a > 0 and u > .4 and p.dot(p.S(q[0] + r.uniform(-.05, .05), q[1], .3)[0], r.uniform(5, 8), (.70, .55, .40), a * min(1, w * 6, (1 - w) * 6), 2)
        a = fade(t, E[e] + .3, E[e] + 2.4, .2, .3); q = along(P, u); p.ring((.3, float(q[0]), float(q[1])), a, 26, OR, 6)
    q = along(P1, .72); p.lab('bar', (.3, float(q[0]), float(q[1])), (.2, -2.7), E['bar'] + .5, E['grt'] + .8); q = along(P2, .74); p.lab('grout', (.3, float(q[0]), float(q[1])), (-8.4, -2.6), E['grt'] + .5, E['plate'] - .7)
    f = fade(t, E['plate'], E['it'] + .1, .3, .3)
    if f > 0:
        p.card(684, 392, 372, 226, f); p.dot((786, 488), 58, (.93, .94, .95), f, 0); c = p.c; [(c.new_path(), c.arc(786, 488, rr, 0, 6.2832), c.set_source_rgba(*NAVY, f), c.set_line_width(w), c.stroke()) for rr, w in ((58, 5), (38, 3))]; p.dot((968, 488), 48 * pop(t, E['plate'] + .2), (.76, .75, .72), f, 0); [p.dot((968, 488), rr, cc, f, 0) for rr, cc in ((15, (.64, .32, .17)),)]; p.tag('plate', (790, 580), f); p.tag('pile', (968, 580), f); f2 = f * fade(t, E['cars'], 1e9, .3)
        if f2 > 0:
            p.card(700, 640, 340, 250, f2)
            for i in range(24): k = c01((t - E['cars'] - .035 * i) / .2); caricon(p, 745 + 50 * (i % 6), 690 + 42 * (i // 6), 21 * k + .01, ((.89, .28, .18), (.18, .50, .77), (.95, .70, .15), (.14, .60, .38))[(i * 7) % 4], f2 * k)
            p.tag('cars', (870, 858), f2, E['cars'] + .5)
    f = fade(t, E['it'], E['load'] - .1); k = pop(t, E['it']); [p.poly([(x0, 440), (x0 + 62 * k, 440), (x0 + 62 * k, 440 + 124 * k), (x0, 440 + 124 * k)], cc, 1, None, 4, f) for x0, cc in ((148, (.0, .55, .27)), (148 + 62 * k, (.97, .97, .96)), (148 + 124 * k, (.80, .13, .16)))]; p.tag('it', (242, 612), f, E['it']); f = fade(t, E['pair'], E['load'] + .2, .3, .3); [p.glow(p.S([P[1][0], P[2][0]], [P[1][1], P[2][1]], .2), YEL, 7, f * .8) for P in (P1, P2)]; p.tg('pair', (-4.2, -7.7), E['pair'] + .2, E['load'] + .1)
    f = fade(t, E['load'], E['end'] + .4, .4, .4); p.arrow(*p.S([-YF, -YF], [4.4, .1], .2), OR, 24, f * (t < E['end'] + .4))
    for i, P in enumerate((P1, P2)): q = np.array([along(P, u) for u in np.linspace(.36, 1, 20)]); p.stream(p.S(q[:, 0], q[:, 1], .32), 5, .5, 50, 9, (1., .72, .22), f, .4 * i); a = fade(t, E['tip'] + .1 * i, E['end'] + .2); u = np.array(P[2]) - P[1]; u = u / np.linalg.norm(u); q = np.array(P[2]) + .12 * u; r = np.array(P[2]) + 1.15 * u; p.arrow(*p.S([q[0], r[0]], [q[1], r[1]], .2), OR, 20, a)
    p.lab('skip', (.3, *along(P1, .62)), (2.4, -3.4), E['load'] + .6, E['end']); p.check(p.S(-7.0, 5.2)[0], 36 * pop(t, E['tip'] + .5), fade(t, E['tip'] + .5, E['end']))
