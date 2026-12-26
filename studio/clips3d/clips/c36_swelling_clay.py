"""Why does this house crack every summer? Expansive clay: swell and shrink, damp middle, dry edges, tree roots, piers below the active zone."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['bclay'] = flat('c_bclay', '#a5795a', .95, .11, .6, 0, .3, 2.)
else: from ov import *
FILE = '36_swelling_clay'; SEED = 36; FLOOR = -.6; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.4, -7.4; ZA = -3.3; HH, HY, HW = 3.0, 3.9, 8.6; XF = -1.6; PR = (-3.9, -1.3, 1.3, 3.9); TR = 8.4
LABELS = dict(wet=('Drinks and grows', 'blue'), dry=('Dries and shrinks', 'or'), damp=('Stays damp', 'blue'), edge=('Dry edge', 'or'), zone=('This zone moves', 'red'), still=('Never moves', 'gr'), root=('Thirsty roots', 'red'), pier=('Deep piers', 'navy'), pave=('Paved edge', 'gr'), up=('Pushed up again', 'blue'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 19); s.shot('B', (0, 0, -.9), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (5.6 if abs(y) < 9 else 0, ZB)], 34, 1000)
    t = s.say("This crack opens every summer, | and closes every winter.", .5); s.ev(s1=.6, w1=s.cut(1) + .1); t = max(t, s.E['w1'] + 1.7); s.head('', 'Why does this house<br>crack every summer?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('The ground', 'It drinks', c - .3); t = s.say("The house stands on swelling clay. | When it drinks, it grows. | When it dries, it shrinks.", c - .1); s.ev(lens=s.cut(0) + .4, wet=s.cut(1), dry=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Summer', 'The edges dry out', t + .4); t = s.say("Under the middle of the house, | the clay stays damp. | At the edges, the sun dries it out, | and the corners sink.", t + .45); s.ev(damp=s.cut(1) - .5, sun=s.cut(2)); t = max(t, s.E['sun'] + 2.4); s.heads[-1][3] = t + .3
    s.head('Even worse', 'A thirsty tree', t + .4); t = s.say("A big tree makes it worse. | On a hot day, its roots can drink | hundreds of liters.", t + .45); s.ev(tree=s.cut(0) + .3); t = max(t, s.E['tree'] + 2.6); s.heads[-1][3] = t + .3
    s.head('Winter', 'The clay swells back', t + .4); t = s.say("Then the rain comes back. | The clay swells, | and pushes the corners up again.", t + .45); s.ev(rain=s.cut(0) + .1, up=s.cut(2) - .1); t = max(t, s.E['rain'] + 2.6); s.heads[-1][3] = t + .3
    s.head('The cure', 'Go below it', t + .4); t = s.say("So stand on something deeper, | below the zone that moves. | And keep the moisture steady, | all year round.", t + .45); s.ev(pier=s.cut(0) + .2, zone=s.cut(1) - .1, pave=s.cut(2) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9, s2=c - .6); s.head('', 'Thirsty<br>ground', c - .3); t = s.say("The house isn't getting old. | The ground is getting thirsty.", c - .2, False); s.end = t + 1.8
    s.sound('rumble', s.E['s1'] + .4, 1.3, .16); s.sound('rain', s.E['w1'], 2.2); s.sound('water', s.E['wet'], 1.4, -42); s.sound('rumble', s.E['sun'] + .5, 1.5, .20); s.sound('rumble', s.E['tree'] + .9, 1.4, .18); s.sound('rain', s.E['rain'], 3.6); s.sound('drill', s.E['pier'], 1.8, -44); s.sound('rumble', s.E['pave'], .7, .2)
    for k in ('lens', 'wet', 'dry', 'damp', 'tree', 'pier', 'pave'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['w1'] + 2.
def edge(t): return ez(t, E['s1'], 1.7) * (1 - ez(t, E['w1'], 1.5)) if hk(t) else max(ez(t, E['sun'], 2.0) * (1 - ez(t, E['rain'] + .2, 2.2)), .85 * ez(t, E['s2'], 2.0))
def tree_(t): return 0. if hk(t) else ez(t, E['tree'] + .5, 1.8) * (1 - ez(t, E['rain'] + .2, 2.2))
def dryness(y, t): y = np.asarray(y, float); return np.clip(edge(t) * sms(1.9, 4.7, np.abs(y)) * (1 - .45 * ez(t, E['pave'], .5) * (np.abs(y) < 6.2)) + .9 * tree_(t) * np.exp(-((y - 6.2) / 2.7) ** 2), 0, 1.6)
def wetness(t): return (ez(t, E['w1'], 1.2) * (1 - ez(t, E['w1'] + 1.3, .65)) if hk(t) else fade(t, E['rain'], E['s2'], .8, .8))
def top(y, t): return -.46 * dryness(y, t) + .05 * wetness(t) * sms(1.9, 4.7, np.abs(np.asarray(y, float)))
def held(t): return ez(t, E['pier'] + .9, .6)
def corners(t): k = 1 - held(t); return float(top(-HY, t)) * k, float(top(HY, t)) * k
def gap(t): a, b = corners(t); return max(0., -(a + b) * .62)


def build():
    global sec, hs, co, foot, piers, tree, cloud, pave, gst, slab
    ys = np.linspace(YL, YH, 110); n = len(ys); tm = lambda x, y: np.where((np.abs(y) < 1.0) & (x > XF), 1, 0); sec = Sec('ground', ys, crv(0., ys), [C['topsoil'], C['bclay'], C['clay2']], [C['grass'], C['pav']], tm, W=W, amp=0., seed=5, step=.6)
    hs = house('hs', 5.6, HW, HH, 'cream', 'roof'); hs.location = (XF - 2.8, 0, .02); c = np.empty(len(hs.data.vertices) * 3, np.float32); hs.data.vertices.foreach_get('co', c); co = c.reshape(-1, 3)
    slab = extrude2('slab', [(-4.5, -.32), (4.5, -.32), (4.5, .04), (-4.5, .04)], .02, -7.6, 'conc', 'conc'); slab.location.z = 0; foot = []
    for s_ in (-1, 1): b = B(); b.box((-3.7, 0, -.62), (7.6, .95, .70), C['conc2']); o = b.build('ft'); foot.append(o)
    piers = [halfcyl(f'p{i}', .34, 'conc', 22) for i in range(4)]; tree = plant('a', -4.6, TR, 0, 1.42); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-9.6, -8.6, 'a', .72), (-3.0, -8.6, 's', .9), (-1.4, -10.2, 'b', .45), (-10.8, 10.4, 'f', .7), (-1.3, 5.8, 's', .7))]
    cloud = [cloudobj() for _ in range(2)]; pave = []
    for s_ in (-1, 1): o = B().box((-3.8, 0, 0), (7.4, 1.7, .16), C['pav']).build('pv'); pave.append(o)
    gst = stones(34, YL + .3, YH - .3, ZB + .4, ZA - .4, lambda y, z: min(abs(y - q) for q in PR) > .55, None, (.12, .36), .9)


def crv(t, ys): T = top(ys, t) if t > .5 else 0 * ys; return [T, T - .26, np.full(len(ys), ZA) + .10 * np.sin(ys * .7), np.full(len(ys), ZB)]


def pose(t):
    ys = sec.ys; k = tuple(np.round(top(ys[::9], t), 3))
    if k != getattr(sec, 'key', None): sec.key = k; sec.set(crv(t, ys))
    a, b = corners(t); q = (round(a, 4), round(b, 4))
    if q != getattr(pose, 'q', None):
        pose.q = q; c = co.copy(); y = c[:, 1]; u = np.clip(np.abs(y) / HY, 0, 1.25); d = np.where(y < 0, a, b); c[:, 2] += d * u ** 1.6; c[:, 1] += np.where(y < 0, a, -b) * c[:, 2] / HH * .55 * np.minimum(1, np.abs(y) / .5); hs.data.vertices.foreach_set('co', c.ravel()); hs.data.update()
    for o, s_, d in zip(foot, (-1, 1), (a, b)): o.location = (.04, s_ * HY, d); o.rotation_euler.x = .10 * d * -s_
    slab.rotation_euler.x = 0; slab.location.z = -.02 + min(a, b) * .12
    for i, o in enumerate(piers): k = ez(t, E['pier'] + .12 * i, 1.1); o.location.x = .05; o.location.y = PR[i]; zspan(o, mix(-.3, -5.9, k), -.3, k > .02)
    for i, o in enumerate(cloud): w = wetness(t); kit.grow(o, .66 * w); o.location = (-5.4 - 1.6 * i, -5.2 + 10.2 * i, 9.6 + .5 * i)
    for o, s_ in zip(pave, (-1, 1)): k = pop(t, E['pave'], .5); kit.grow(o, k); o.location = (-.02, s_ * 5.4, .05 + float(top(s_ * 5.4, t)))
    tree.location.z = float(top(TR, t)) * .6


def overlay(p):
    t = p.t; w = wetness(t); p.rain(w, (-9, .2, YL, YH), 8.9, lambda y: 0. if abs(y) > 4.6 else 4.2, 100, 3); sun(p, (884, 470), 56, max(fade(t, E['s1'] - .2, E['w1'] + .3, .4, .4), fade(t, E['sun'] - .2, E['rain'] + .2, .4, .4), fade(t, E['s2'], 1e9, .6)) if not (E['lens'] < t < E['damp']) else 0.)
    f = max(fade(t, .4, E['lens'] + .2, .4, .4), fade(t, E['damp'], E['end'] + .8, .5, .5)); c = p.c; N = 150; ys = np.linspace(YL + .01, YH, N + 1); T = top(ys, t); d = dryness(ys, t); c.set_antialias(cairo.ANTIALIAS_NONE)      # damp and dry clay
    if f > .01:
        A = p.S(ys, T - .26, .07); B_ = p.S(ys, np.full(N + 1, ZA) + .10 * np.sin(ys * .7), .07); wet = np.maximum(1 - d * 1.15, 0) * (.62 + .38 * np.maximum(w, np.clip(1.6 - np.abs(ys) / 3.4, 0, 1)))
        for i in range(N): u = float((wet[i] + wet[i + 1]) / 2); g = cairo.LinearGradient(A[i][0], A[i][1], B_[i][0], B_[i][1]); col = mix(np.array((.98, .86, .56)), np.array((.13, .42, .74)), u); al = mix(.62, .50, u) * f; g.add_color_stop_rgba(0, *col, al); g.add_color_stop_rgba(.7, *col, al * .75); g.add_color_stop_rgba(1, *col, al * .25); path(c, [A[i], A[i + 1], B_[i + 1], B_[i]], True); c.set_source(g); c.fill()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT); r = np.random.default_rng(6)
    if f > .01:                                                                # concrete stays grey under the tint
        for i, y in enumerate(PR):
            k = ez(t, E['pier'] + .12 * i, 1.1); zb = mix(-.3, -5.9, k); z = np.array([-.3, max(zb, ZA - .06)]); k > .02 and p.poly(p.S([y - .33, y + .33, y + .33, y - .33], [z[0], z[0], z[1], z[1]], .08), (.80, .785, .75), f)
        for s_, d_ in zip((-1, 1), corners(t)): y = s_ * HY; p.poly(p.S([y - .47, y + .47, y + .47, y - .47], [d_ - .28, d_ - .28, d_ - .97, d_ - .97], .08), (.73, .72, .69), f)
    for i in range(17):                                                       # shrinkage cracks in the dry parts
        y = -11 + 1.36 * i + r.uniform(-.4, .4); L = r.uniform(.8, 1.9); k = c01((float(dryness(y, t)) - .35) / .5); z = float(top(y, t)); j = r.uniform(-.12, .12, 4)
        if k > .02 and abs(y) > 4.9: p.line(p.S([y, y + j[0], y + j[1], y + j[2]], [z, z - .3 * L, z - .65 * L, z - L * k - .02]), (.30, .19, .11), 6.5 * k, .9 * k * f, None, 0)
    g = gap(t)
    if g > .02:                                                                # the crack in the front wall, wide at the top
        zt = 5.6; Z = np.array([.35, 1.1, 1.75, 2.5, 3.2, 4.0, 4.8, 5.7]); jg = np.array([0, .16, -.10, .14, -.12, .12, -.06, .05]); w_ = g * (.05 + .30 * (Z / zt) ** 1.2); n = 8 if True else 0; q = np.vstack([p.S(jg - w_, Z, XF + .06), p.S((jg + w_)[::-1], Z[::-1], XF + .06)]); p.poly(q, (.17, .13, .12), 1., (.17, .13, .12), 3, min(1, g * 12))
    f = fade(t, E['lens'], E['damp'] + .2, .35, .3); k = ez(t, E['wet'], 1.2) * (1 - ez(t, E['dry'] + .1, 1.2)); xy = (232, 610); swell(p, xy, 172, f, k, p.S(-6.2, -1.5)[0])
    for u, a, b, col in ((1, E['wet'] + .2, E['dry'], BLUE), (-1, E['dry'] + .2, E['damp'], OR)):
        v = fade(t, a, b + .1); v > 0 and [p.arrow((xy[0], xy[1] + s_ * (120 if u > 0 else 232)), (xy[0], xy[1] + s_ * (226 if u > 0 else 126)), col, 22, v) for s_ in (-1, 1)]
    f = fade(t, E['wet'] + .1, E['dry'] + .1); p.tag('wet', (590, 470), f, E['wet'] + .1); f = fade(t, E['dry'] + .1, E['damp']); p.tag('dry', (590, 470), f, E['dry'] + .1)
    p.tg('damp', (0, -1.7), E['damp'] + .2, E['pier'] - .1); p.tg('edge', (-8.0, -2.4), E['sun'] + .8, E['rain'] + .2); [p.ar((s_ * 5.4, 1.5), (s_ * 5.4, .2), E['sun'] + .5, E['rain'] + .2, OR, 24) for s_ in (-1, 1)]
    f = fade(t, E['tree'], E['rain'] + .5, .4, .5); R0 = [((TR - .1, 0), (TR - 1.0, -.7), (TR - 2.6, -1.3), (TR - 4.4, -1.6)), ((TR, 0), (TR - .5, -1.2), (TR - 1.7, -2.3), (TR - 2.6, -2.9)), ((TR + .1, 0), (TR + .4, -1.2), (TR + .2, -2.2), (TR + .5, -3.0)), ((TR + .2, 0), (TR + 1.1, -.8), (TR + 2.0, -1.5), (TR + 2.7, -1.8))]
    for i, q in enumerate(R0): u = eo(t, E['tree'] + .1, 1.2); v = np.linspace(0, 3 * u, 30); P = p.S(np.interp(v, range(4), [a for a, _ in q]), np.interp(v, range(4), [b for _, b in q]) + float(top(TR, t)), .12); [p.line(P[a:a + 9], (.42, .27, .15), 15 - 3.4 * k_, f, None, 0) for k_, a in enumerate(range(0, 30, 8))]; u > .9 and p.stream(P[::-1], 3, .5, 36, 6, (.45, .78, 1.), f, .3 * i)
    p.lab('root', (.14, TR - 2.4, -1.3), (6.6, -4.6), E['tree'] + .8, E['rain'] + .2); [p.ar((s_ * HY, -2.7), (s_ * HY, -1.1), E['up'], E['pier'], BLUE, 26) for s_ in (-1, 1)]; p.tg('up', (0, -3.9), E['up'] + .2, E['pier'])
    f = fade(t, E['zone'], E['end'] + .1); p.line(p.S(ys, np.full(N + 1, ZA) + .10 * np.sin(ys * .7), .1), WH, 6, f, (18, 13), 0); p.tg('zone', (-7.1, -2.2), E['zone'] + .1, E['end']); p.tg('still', (-7.1, -4.6), E['zone'] + .4, E['end']); p.lab('pier', (.2, PR[2] + .1, -4.6), (5.6, -5.6), E['pier'] + .9, E['end']); p.lab('pave', (-1.0, 5.6, .15), (7.2, 3.0), E['pave'] + .4, E['end'])
