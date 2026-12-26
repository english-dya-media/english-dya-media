"""What holds a wind turbine in the sea? Monopile: size, driving, bubble curtain, wind and waves, sand reaction both ways, scour protection."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['pile'] = flat('c_pile', '#e0a93a', .5, .05, .8)
else: from ov import *
FILE = '40_offshore_monopile'; SEED = 40; FLOOR = -4.2; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.4, -11.0; SB, TIP, RP, PV = -3.6, -8.7, .74, -6.9; TOPP = 1.0; LP = TOPP - TIP; HUB = 7.1; NB = 17; DB = .44; BR = 4.0; BGY = -5.6
hole = lambda y, k: -1.05 * k * np.exp(-((np.asarray(y, float)) / 1.75) ** 2) + .16 * k * np.exp(-((np.abs(np.asarray(y, float)) - 3.4) / .8) ** 2)
LABELS = dict(tube=('One steel tube', 'navy'), wide=('10 m', 'red'), deep=('30 m', 'navy'), noise=('Noise', 'red'), bub=('Air bubbles', 'blue'), wind=('Wind', 'navy'), wave=('Waves', 'blue'), mil=('Millions of pushes', 'red'), r1=('Sand pushes back', 'gr'), r2=('The other way', 'gr'), scour=('Water digs here', 'red'), rock=('Heavy stones', 'navy'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 17); s.shot('C', (-.6, BGY + .5, 1.3), 9.4, 16, 11); s.shot('B', (0, 0, -1.2), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HUB + 2.2 if abs(y) < 3 else 0, ZB)], 34, 960)
    t = s.say("This turbine is as tall as a skyscraper. | One steel tube holds it up.", .5); s.ev(tube=s.cut(1) - .1); t = max(t, 4.4); s.head('', 'What holds a turbine<br>in the sea?', 0, t + .2)
    s.ev(rew=t + .1); c = s.move('C', t + .2, 1.2); s.head('The tube', 'Ten meters wide', c - .3); t = s.say("It can be ten meters wide. | You could drive a bus through it.", c - .1); s.ev(wide=s.cut(0) + .2, bus=s.cut(1) - .3); t = max(t, s.E['bus'] + 2.6); s.heads[-1][3] = t + .2
    c = s.move('B', t + .2, 1.15); s.head('The hammer', 'Into the seabed', c - .4); s.ev(ham=c + .1); t = s.say("A giant hammer drives it | about thirty meters into the seabed.", c - .1); s.ev(deep=s.cut(1) + .3); t = s.say("A ring of air bubbles | keeps the noise away from whales and dolphins.", t + .5); s.ev(bub=s.cut(0) - .1); s.heads[-1][3] = t + .3
    s.ev(up=max(t + .1, c + .1 + NB * DB + .3)); t = s.E['up'] + .9; s.head('The real problem', 'Not the weight', t - .2); t = s.say("The weight is not the problem. | Wind and waves are. | They push sideways, | millions of times.", t); s.ev(wind=s.cut(1) - .2, mil=s.cut(3) - .1); s.heads[-1][3] = t + .4
    s.head('The answer', 'The sand pushes back', t + .5); t = s.say("So the tube leans a little, | and the sand pushes back. | One way near the top, | the other way near the tip.", t + .55); s.ev(lean=s.cut(0) + .2, r1=s.cut(2) - .1, r2=s.cut(3) - .1); s.heads[-1][3] = t + .5
    s.head('One more enemy', 'Fast water', t + .6); t = s.say("Fast water digs around the tube, | so heavy stones protect the sand.", t + .65); s.ev(scour=s.cut(0) + .2, rock=s.cut(1)); t = max(t, s.E['rock'] + 1.4); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'The seabed<br>answers', c - .3); t = s.say("The wind pushes. | The seabed answers.", c - .15, False); s.end = t + 1.9
    s.sound('water', .3, 3.8, -44); s.sound('rumble', s.E['bus'] + .2, 1.8, .16); [s.sound('rumble', s.E['ham'] + DB * i, .30, .42, 4) for i in range(NB)]; s.sound('water', s.E['bub'], 3.0, -42); s.sound('water', s.E['wind'], 5.0, -40); s.sound('water', s.E['scour'], 2.4, -40); s.sound('rumble', s.E['rock'] + .2, 1.0, .26)
    for k in ('tube', 'wide', 'deep', 'bub', 'wind', 'mil', 'r1', 'r2', 'scour', 'rock'): s.sound('pop', s.E[k], 620, -30)


def driven(t): i = np.arange(NB); w = 1. / (1 + .08 * i); return float(sum(w[k] * ez(t, E['ham'] + DB * k, .11) for k in i) / w.sum())
def tip(t): return TIP if t < E['rew'] + 1 or t > E['up'] else mix(SB, TIP, driven(t))
def alive(t): return 1 - ez(t, E['rew'], .55) if t < E['rew'] + 1 else pop(t, E['up'] + .1, .8) if t > E['up'] else 0.
def lean(t):
    g = .55 * math.sin(t * 2.4) + .25 * math.sin(t * 3.9 + 1)
    return math.radians(1.0) * (.35 + .4 * g) if t < E["rew"] + 1 else math.radians(2.6) * ez(t, E['wind'], 1.2) * (.75 + .25 * g) * (1 - .45 * ez(t, E['scour'], .8))
def dug(t): return ez(t, E['scour'] + .1, 2.0) * (1 - .55 * ez(t, E['rock'], 1.2))


def pipe_(name, r0, r1, L, mat, seg=56):
    a = np.linspace(0, 2 * math.pi, seg, endpoint=False); V = [(x, r * math.cos(q), r * math.sin(q)) for r in (r1, r0) for x in (0, -L) for q in a]; F = []; sm_ = []; n = seg
    for i in range(n): j = (i + 1) % n; F += [(i, n + i, n + j, j), (2 * n + i, 2 * n + j, 3 * n + j, 3 * n + i), (i, j, 2 * n + j, 2 * n + i), (n + i, 3 * n + i, 3 * n + j, n + j)]; sm_ += [True, True, False, False]
    return add(name, nmesh(name, V, F, [C[mat]], None, sm_))


def build():
    global sec, sea, root, pl, tb, rot_, ham, jack, cr, bg, tl, bus, wh, rocks, far, gst
    ys = np.unique(np.round(np.concatenate([np.linspace(YL, YH, 60), np.linspace(-4.5, 4.5, 60)]), 4)); sec = Sec('ground', ys, crv(0.), [C['sand2'], C['sand'], C['clay2']], [C['sand2']], None, W=W, amp=0., seed=5, step=.6); y = np.linspace(YL + .004, YH - .004, 90); sea = Water('sea', y, 0 * y + SB - .05, W, level=0., amp=.08)
    root = empty('root'); root.location = (0, 0, PV); b = B(); b.cyl((0, 0, 0), (0, 0, LP), RP, C['pile'], 48); [b.cyl((0, 0, z), (0, 0, z + .07), RP + .02, C['steel'], 48) for z in (LP - 1.2, LP - 3.4, LP - 5.6, LP - 7.8)]; pl = b.build('pile', root); b = B(); b.cyl((0, 0, TOPP - .5), (0, 0, TOPP + .7), RP + .06, C['yellow'], 44); b.cyl((0, 0, TOPP + .62), (0, 0, TOPP + .74), RP + .55, C['navy'], 44); b.cyl((0, 0, TOPP + .7), (0, 0, HUB - .2), .46, C['white'], 36, .27)
    [b.cyl(((RP + .5) * math.cos(q), (RP + .5) * math.sin(q), TOPP + .7), ((RP + .5) * math.cos(q), (RP + .5) * math.sin(q), TOPP + 1.05), .025, C['yellow'], 6) for q in np.arange(14) * math.pi / 7]; tb = b.build('tb', root); b = B(); yaw = R(-42); u = Vector((math.cos(yaw), math.sin(yaw), 0)); b.box((-.35, 0, 0), (1.5, .62, .62), C['white']); nac = b.build('nac', tb, .08); nac.location = (0, 0, HUB); nac.rotation_euler.z = yaw
    b = B(); b.ball((.05, 0, 0), (.36, .28, .28), C['white'], 20, 12)
    for k in range(3): q = 2 * math.pi * k / 3; d = lambda r: (.08, r * math.sin(q), r * math.cos(q)); b.cyl(d(.15), d(.9), .13, C['white'], 12, .17); b.cyl(d(.9), d(3.5), .17, C['white'], 12, .045)
    rot_ = b.build('rotor', tb); rot_.location = (.62 * u.x, .62 * u.y, HUB); far = []
    for x, y, k in ((-9.4, -7.6, .62), (-10.2, 6.6, .58)):
        e = empty('fe'); e.location = (x, y, 0); q = B(); q.cyl((0, 0, -.4), (0, 0, 1.2), .62, C['yellow'], 24); q.cyl((0, 0, 1.2), (0, 0, HUB), .44, C['white'], 24, .26); q.box((0, 0, HUB), (1.2, .6, .6), C['white']); q.build('ft', e); r_ = add('fr', rot_.data); r_.parent = e; r_.location = (.62 * u.x, .62 * u.y, HUB); e.scale = (k,) * 3; far.append((e, r_, k))
    b = B(); b.cyl((0, 0, 0), (0, 0, .35), RP + .12, C['navy'], 40); b.cyl((0, 0, .35), (0, 0, 1.75), .60, C['orange'] if 'orange' in C else C['red'], 36); b.cyl((0, 0, 1.75), (0, 0, 1.95), .36, C['navy'], 28); ham = b.build('ham', None, .03); b = B(); b.box((-4.8, 6.4, 1.75), (6.6, 4.6, .8), C['navy']); b.box((-4.8, 6.4, 2.18), (6.5, 4.5, .10), C['conc2']); [b.cyl((x, y, SB), (x, y, 5.2), .17, C['steel'], 14) for x in (-2.0, -7.6) for y in (4.6, 8.2)]; b.box((-6.6, 7.4, 2.9), (1.8, 1.8, 1.4), C['white']); jack = b.build('jack', None, .03); cr = Crane('cr', M['yellow'], 11.5, 53)
    bg = barge('bg', 8.6, 3.5, 1.0, 'navy', 'conc2'); tl = pipe_('tl', RP - .045, RP, 6.4, 'pile'); b = B(); b.box((0, 0, .50), (1.55, .46, .80), C['red']); [b.box((0, s_ * .232, z), (1.3, .012, .20), C['glass']) for s_ in (-1, 1) for z in (.42, .74)]; [b.box((.778, 0, z), (.012, .38, .20), C['glass']) for z in (.44, .74)]; [b.box((.779, s_ * .15, .20), (.02, .08, .06), C['line']) for s_ in (-1, 1)]; [b.cyl((x, s_ * .17, .10), (x, s_ * .245, .10), .10, M['rubber'], 16) for x in (-.5, .5) for s_ in (-1, 1)]; bus = b.build('bus', None, .02)
    b = B(); b.ball((0, 0, 0), (1.45, .60, .58), C['slate'], 30, 18); b.ball((.18, 0, -.16), (1.22, .52, .48), C['white'], 26, 16); b.cyl((-1.05, 0, .04), (-2.15, 0, .36), .36, C['slate'], 18, .10); [b.ball((-2.3, s_ * .34, .42), (.26, .42, .07), C['slate'], 16, 8) for s_ in (-1, 1)]; [b.ball((.15, s_ * .60, -.28), (.34, .22, .06), C['slate'], 14, 8) for s_ in (-1, 1)]; b.ball((-.35, 0, .55), (.24, .06, .20), C['slate'], 14, 8); [b.ball((.98, s_ * .44, .02), (.055, .05, .055), C['black'], 10, 6) for s_ in (-1, 1)]; wh = [b.build('wh', None), None]; wh[1] = add('wh2', wh[0].data)
    rocks = pebbles(120, ((-3.4, .30), (-3.4, 3.4), (0, 0)), (.55, 1.05), 7, 'rock'); gst = stones(26, YL + .3, YH - .3, ZB + .4, -8.4, lambda y, z: abs(y) > 1.6, None, (.16, .46), .9)


def crv(k): T = SB + hole(sec.ys if 'sec' in globals() else np.unique(np.round(np.concatenate([np.linspace(YL, YH, 60), np.linspace(-4.5, 4.5, 60)]), 4)), k); y = np.zeros_like(T); return [T, np.minimum(T - .05, SB - .55), y - 8.0, y + ZB]


def pose(t):
    k = round(dug(t), 3) if t > E['rew'] + 1 else 0.
    if k != getattr(sec, 'key', None): sec.key = k; f = np.exp(-(np.maximum(0, -sec.xs - .4) / 1.9) ** 2); c = crv(k); T = c[0].copy(); c[0] = np.zeros(sec.n); sec.set(c, dz=(SB + (T - SB)[None] * f[:, None])); sea.level(0., SB + hole(sea.ys, k) - .05)
    a = alive(t); th = lean(t); root.rotation_euler.x = -th; con = E['rew'] + 1 < t <= E['up']; pl.location.z = tip(t) - PV; pl.scale = (1, 1, 1); vis(pl, a > .02 if t < E['rew'] + 1 else t > E['ham'] - .75)
    if t < E['rew'] + 1: kit.grow(pl, a)
    elif con: kit.grow(pl, pop(t, E['ham'] - .7, .5)); pl.location.z = tip(t) - PV + .0
    tb.location.z = -PV; [vis(o, a > .02) for o in [tb, rot_] + [q for q in tb.children]]; tb.scale = (max(a, .01),) * 3; tb.location.z = -PV + (TOPP - .5) * (1 - a); rot_.rotation_euler = (t * (1.5 + .9 * (ez(t, E['wind'], 1.5) if t > E['rew'] + 1 else .3)), 0, R(-42))
    for e, r_, k_ in far: r_.rotation_euler = (t * 1.7 + k_ * 9, 0, R(-42))
    on = pop(t, E['ham'] - .6, .5) * (1 - ez(t, E['up'] - .1, .5)) if con or t < E['up'] + .6 and t > E['ham'] - 1 else 0.; u = (t - E['ham']) / DB; f = u - math.floor(u) if 0 <= u < NB else 0.; hop = .55 * math.sin(math.pi * f) ** 1. if 0 <= u < NB - 1 else .0; kit.grow(ham, on); ham.location = (0, 0, tip(t) + LP - .1 + hop); kit.grow(jack, on); cr.pose(-3.3, 6.0, 2.24, math.atan2(-6.0, 3.3), .9 * on); cr.hang((0, 0, tip(t) + LP + 1.8 + hop), on > .9)
    g = inout(t, E['rew'] + .35, E['ham'] - .8, .5, .45); bz = -.42 + .03 * math.sin(t * 1.8); kit.grow(bg, g); bg.location = (-4.55, BGY, bz); kit.grow(tl, g); tl.location = (-.9, BGY, bz + 1.05 + RP); q = ez(t, E['bus'], 2.4); kit.grow(bus, g if t > E['rew'] + .9 else 0.); bus.location = (mix(-6.0, -1.35, q), BGY, bz + 1.05 + .10 + (.0 if q < .86 else -.045 * c01((q - .86) / .05)))
    for i, o in enumerate(wh): v = 0. if t < E['rew'] + 1 else inout(t, E['ham'] - .4, E['up'] + .3, .5, .5); kit.grow(o, v * (.62 if i == 0 else .44)); o.location = (.30, -8.9 + .5 * math.sin(t * .5) + 1.9 * i, -1.5 - .85 * i + .10 * math.sin(t * 1.3 + i)); o.rotation_euler = (0, -.05 * math.sin(t * 1.3 + i), math.pi / 2 - .30)
    for i, o in enumerate(rocks): x, y = o.location.x, o.location.y; r = math.hypot(x, y); h_ = t < E['rew'] + 1; u = 1. if h_ else c01((t - E['rock'] - .006 * i) / .5); z = SB + float(hole(r, k)) + .10; o.location.z = z + 2.6 * (1 - u) ** 2; kit.grow(o, o['s'] * u * (r > RP + .15) * (1 - ez(t, E['rew'], .6) if h_ else 1))


def overlay(p):
    t = p.t; th = lean(t); on = t > E['rew'] + 1; r_ = lambda y, z: (y * math.cos(th) + (z - PV) * math.sin(th), PV - y * math.sin(th) + (z - PV) * math.cos(th)); A = .10 + (.16 * ez(t, E['wind'], 1.5) if on else .05); there = alive(t) > .3 or E['ham'] - .5 < t <= E['up'] + .5; g_ = r_(0, 0)[0]
    for y in ((np.linspace(YL + .02, g_ - RP - .02, 60), np.linspace(g_ + RP + .06, YH, 60)) if there else (np.linspace(YL + .02, YH, 120),)): w = A * np.sin(y * 1.15 - t * 2.6) + .4 * A * np.sin(y * 2.3 - t * 3.7); p.poly(np.vstack([p.S(y, w), p.S(y[::-1], 0 * y - .34)]), (.24, .585, .83), 1., None, 5, 1.); p.line(p.S(y, w), (.93, .98, 1.), 6, .95, None, 0)
    f = fade(t, E['tube'], E['rew'] + .3); f > 0 and (p.glow(p.S([-RP - .06, -RP - .06], [TIP, .5], .3), RED, 5, f), p.glow(p.S([RP + .06, RP + .06], [TIP, .5], .3), RED, 5, f)); p.lab('tube', (.7, 0, -5.6), (6.4, -8.2), E['tube'], E['rew'] + .2)
    f = fade(t, E['wide'], E['ham'] - .9); zc = -.42 + 1.05 + RP; q = p.px([(-.86, BGY - RP, zc + RP + .32), (-.86, BGY + RP, zc + RP + .32)]); f > 0 and (p.arrow((q[0] + q[1]) / 2, q[0], RED, 12, f), p.arrow((q[0] + q[1]) / 2, q[1], RED, 12, f), [p.line([(e[0], e[1] - 26), (e[0], e[1] + 40)], RED, 6, f, None, 4) for e in q], p.tag('wide', (q[0] + q[1]) / 2 - (0, 58), f, E['wide']))
    f = fade(t, E['deep'], E['up'] + .3); z1 = tip(t); p.arrow(*p.S([2.3, 2.3], [SB, min(z1, SB - .3)], .1), NAVY, 14, f); p.tag('deep', p.S(3.7, (SB + z1) / 2)[0], f, E['deep'])
    u = (t - E['ham']) / DB; bb = ez(t, E['bub'], .7)                              # noise rings from every blow; bubbles stop them
    if -.2 < u < NB + 2:
        c = p.c
        for i in range(max(0, int(u) - 3), min(NB, int(u) + 1)):
            v = (u - i) * DB; lim = BR + .1 if t - v > E['bub'] else 11.; r = .9 + 7.0 * v; a = c01((lim - r) / 1.2) * c01(1.5 - v)
            if a > .02 and r < lim:
                for s_ in (-1, 1): an = np.linspace(-.62, .62, 24); yy = s_ * r * np.cos(an); zz = -1.9 + r * np.sin(an) * .75; m = (zz < -.25) & (zz > SB + .1); m.sum() > 2 and p.line(p.S(yy[m], zz[m], .3), RED, 7, a * .9, None, 3)
    p.tg('noise', (4.6, -1.8), E['ham'] + .9, E['bub'] + .1); f = fade(t, E['bub'], E['up'] + .5, .4, .5); r = np.random.default_rng(3)
    if f > 0:
        for s_ in (-1, 1):
            for i in range(46): v = (t * .55 * r.uniform(.8, 1.2) + r.uniform()) % 1; p.dot(p.S(s_ * BR + r.uniform(-.24, .24) + .10 * math.sin(v * 9 + i), SB + (0 - SB) * v, .2)[0], r.uniform(4, 9), (.93, .98, 1.), f * min(1, v * 9, (1 - v) * 7) * .95, 1.5)
        for i in range(60): a = r.uniform(.12, .88) * math.pi; v = (t * .5 + r.uniform()) % 1; p.dot(p.px([(-BR * math.sin(a), BR * math.cos(a), .02 + .10 * math.sin(v * 6))])[0], r.uniform(3, 6), (.95, .99, 1.), f * .8 * (1 - v), 1)
    p.lab('bub', (.2, BR, -2.6), (7.6, -1.7), E['bub'] + .3, E['up'] + .2)
    f = max(fade(t, .4, E['rew'] + .1, .5, .4) * .8, fade(t, E['wind'], 1e9, .5)); [p.stream(p.px(np.stack([np.full(20, -1. - .7 * i), np.linspace(-13, 13, 20), 3.6 + 1.05 * i + .18 * np.sin(np.linspace(0, 7, 20) + i)], -1)), 3, .34, 120, 6, (1, 1, 1), f * .9, .37 * i) for i in range(6)]
    top = r_(0, HUB); p.ar((top[0] - 6.4, HUB + .1), (top[0] - 3.2, HUB + .1), E['wind'], E['scour'], NAVY, 30); p.tg('wind', (-5.6, HUB + 1.35), E['wind'] + .1, E['scour']); p.ar((-4.4, -.9), (-1.5, -.9), E['wind'] + .4, E['scour'], BLUE, 28); p.tg('wave', (-5.2, -2.2), E['wind'] + .5, E['scour']); p.tag('mil', (800, 470), fade(t, E['mil'], E['lean'] + .6), E['mil'])
    f = fade(t, E['lean'], E['scour'], .4, .3); p.line(p.S([0, 0], [TIP - .1, HUB], .9), WH, 5, f, (16, 12), 3)
    for i, (z, L) in enumerate(((-4.0, 1.5), (-4.7, 1.9), (-5.4, 1.5), (-6.1, .9))): a = r_(RP, z)[0] + .08; p.ar((a + L, z), (a, z), E['r1'] + .07 * i, E['scour'], GR, 22)
    for i, (z, L) in enumerate(((-7.6, .9), (-8.3, 1.4))): a = r_(-RP, z)[0] - .08; p.ar((a - L, z), (a, z), E['r2'] + .07 * i, E['scour'], GR, 22)
    p.tg('r1', (6.5, -4.7), E['r1'] + .1, E['scour']); p.tg('r2', (-5.9, -8.0), E['r2'] + .1, E['scour']); f = fade(t, E['scour'], E['end'], .4, .4)
    for i, s_ in enumerate((-1, 1)): an = np.linspace(0, 1, 24); q = p.S(s_ * (.95 + 1.5 * an ** 1.3), SB + .9 - 1.25 * np.sin(an * math.pi * .72) * (1 - .3 * an), .35); p.stream(q, 3, 1.1, 60, 8, (.93, .98, 1.), f * (1 - .6 * ez(t, E['rock'], 1.)), .4 * i)
    p.lab('scour', (.3, 1.35, SB - .5), (6.0, -5.6), E['scour'] + .7, E['rock'] + .1); p.lab('rock', (.3, -2.0, SB + .1), (-6.2, -5.4), E['rock'] + .6, E['end'])
