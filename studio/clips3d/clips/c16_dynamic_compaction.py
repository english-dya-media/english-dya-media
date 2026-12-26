"""Why drop 20 tonnes on the ground? Dynamic compaction of loose sand."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '16_dynamic_compaction'; SEED = 16; FLOOR = -2.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, DS = -10.4, 10.4, 13.4, -12.4, -10.4; G = [(0., 0.), (0., -5.2), (0., 5.2), (-4.3, -5.2), (-4.3, 0.), (-4.3, 5.2)]; DD = (.95, 1.52, 1.86, 2.04, 2.12); CX = -8.7
l2 = lambda y: DS + .16 * np.sin(np.asarray(y) * .6 + 1)
LABELS = dict(loose=('Loose sand', ''), gaps=('Full of gaps', 'red'), dense=('Dense', 'gr'), wt=('20 tonnes', 'navy'), shock=('Shock wave', 'red'), blows=('Blows', 'a'), sink=('Sinks by', 'a'), form=('<div class=m><em>D</em> ≈ ½ √<span style="border-top:4px solid #16324f;padding:2px 6px 0">&nbsp;<em>W</em> · <em>H</em>&nbsp;</span></div><span class=o>20 tonnes</span> × <span class=u>20 meters</span> of drop<br><span class=g>reaches about 10 meters deep</span>', 'f'), deep=('About 10 m', 'gr'), sen=('Sensor', 'blue'), n1=('1', 'a'), n2=('2', 'a'), n3=('3', 'a'), n4=('4', 'a'), n5=('5', 'a'))


def timeline(s):
    s.shot('A', (-6, 0, -3), 30, 36, 20); s.shot('B', (0, 0, -2.5), 21.4, 13, 9)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1080)
    t = s.say("A crane lifts twenty tonnes of steel, | and lets go. | On purpose.", .5); s.ev(b0=s.cut(1) + .55); s.head('', 'Why drop 20 tonnes<br>on the ground?', 0, t + .3)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('The problem', 'Loose sand', c - .3); t = s.say("Loose sand is full of gaps. | Build on it, and it sinks.", c - .1); s.ev(names=c - .1, lens=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('The trick', 'Shake it tight', t + .4); t = s.say("Every blow sends a shock through the ground, | and the grains jump closer together.", t + .5); s.ev(b1=s.cut(0) + .7); s.heads[-1][3] = t + .4
    s.head('When to stop?', 'Watch the hole', t + .5); t = s.say("The hole gets deeper, | but each time by less. | When it almost stops, | the sand is dense.", t + .7); s.ev(b2=max(s.cut(0) + .15, s.E['b1'] + 2.0)); s.ev(b3=s.E['b2'] + 1.55, b4=s.E['b2'] + 3.1, b5=s.E['b2'] + 4.65); t = max(t, s.E['b5'] + .3); s.ev(done=t - .1); s.heads[-1][3] = t + .5
    s.ev(sum=t + .5); s.head('How deep?', 'Weight and height', t + .6); t = s.say("How deep does it work? | Twenty tonnes from twenty meters | reaches about ten meters down.", t + .7); s.ev(form=s.cut(1) - .1, deep=s.cut(2)); s.heads[-1][3] = t + .5
    s.ev(grid=t + .5); s.head('Then', 'Point by point', t + .6); t = s.say("Then the crane moves on, | point by point, | in a grid.", t + .7); s.ev(b6=s.E['grid'] + 1.25, b7=s.E['grid'] + 3.0); s.heads[-1][3] = t + .3
    s.head('Take care', 'Neighbors feel it', t + .4); t = s.say("The shaking can crack buildings nearby, | so sensors watch them.", max(t + .5, s.E['b7'] - .6)); s.ev(sen=s.cut(1) - .3); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9); s.head('', 'Crude, loud,<br>and it works', c - .3); t = s.say("It is crude, and it is loud. | But it works.", c - .25, False); s.ev(b8=t + .45); s.end = t + 2.0
    for k, g in (('b0', .42), ('b1', .40), ('b2', .38), ('b3', .36), ('b4', .34), ('b5', .34), ('b6', .34), ('b7', .34)): s.sound('rumble', s.E[k], 1.4, g, 9)
    s.sound('rumble', s.E['b8'], 1.4, .34, 6)
    for k in ('lens', 'form', 'sen'): s.sound('pop', s.E[k], 620, -30)


def BL(): return [(E['b0'], 0), (E['b1'], 0), (E['b2'], 0), (E['b3'], 0), (E['b4'], 0), (E['b5'], 0), (E['b6'], 1), (E['b7'], 2), (E['b8'], 2)]
def depths(t):
    """Crater depth at every grid point."""
    d = np.zeros(6); f = lambda t0: ez(t, t0, .10)
    if t < E['rew'] + 1: d[0] = 1.1 * f(E['b0']) * (1 - ez(t, E['rew'], .8)); return d
    e = [E[k] for k in ('b1', 'b2', 'b3', 'b4', 'b5')]; d[0] = sum((b - a) * f(u) for u, a, b in zip(e, (0, *DD), DD)); d[1] = 1.7 * f(E['b6']); d[2] = 1.7 * f(E['b7']) + .25 * f(E['b8'])
    for i in (3, 4, 5): d[i] = 1.7 * ez(t, E['grid'] + 1.4 + .55 * (i - 3), .25)
    return d
def wt(t):
    """(y of the rope, height of the weight's underside)."""
    y = 0. if t < E['grid'] else mix(0., G[1][1], ez(t, E['grid'] + .05, .75)) if t < E['b6'] + .5 else mix(G[1][1], G[2][1], ez(t, E['b6'] + .55, .85)); hi = 5.0; b = BL(); z = hi; d = depths(t)
    for i, (u, g) in enumerate(b):
        r0 = u + .28
        if u - .52 <= t < u: z = mix(hi, -float(depths(u - .02)[g]) , ((t - u + .52) / .52) ** 2)
        elif u <= t < r0: z = -float(d[g])
        elif r0 <= t < r0 + .75: z = mix(-float(d[g]), hi, ez(t, r0, .75))
    return y, z
def crat(r, d): r = np.asarray(r, float); return -d * (1 - sms(1.05, 1.25 + .62 * max(d, .01), r)) + .10 * d * np.exp(-((r - 1.6 - .62 * d) / .42) ** 2)


def build():
    global sec, ys, crane, weight, hs, sen, gst, fl
    ys = grid(YL, YH, step=.2); mt = [C['sand'], C['sand'], C['clay']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['sand2'], C['grass']], lambda x, y: np.where((np.abs(y) > 9.3) | (x < -12.2), 1, 0), W=W, amp=0., seed=5, xs=list(np.arange(0, 7.2, .3)) + list(np.arange(7.6, W, .8)) + [W])
    crane = Crane('cr', M['yellow'], 11.5, 45); b = B(); b.cyl((0, 0, 0), (0, 0, .22), 1.02, C['steel'], 8, 1.18); b.cyl((0, 0, .22), (0, 0, 1.30), 1.18, C['navy'], 8); b.cyl((0, 0, .62), (0, 0, .92), 1.20, C['red'], 8); b.cyl((0, 0, 1.30), (0, 0, 1.50), 1.18, C['navy'], 8, .95); b.cyl((0, 0, 1.5), (0, 0, 1.85), .14, C['steel'], 12); weight = b.build('weight')
    hs = house('hs', 4.0, 3.8, 2.8, 'cream', 'roof'); hs.location = (-10.9, 7.6, 0); sen = B().box((0, 0, 0), (.18, .42, .42), C['blue']).box((.10, 0, 0), (.04, .22, .22), C['white']).build('sen'); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-12.8, -9.5, 'a', .66), (-12.9, -5.8, 's', .8), (-12.9, 4.2, 't', .8), (-6.5, 9.9, 's', .7), (-7.0, -9.9, 't', .7))]
    gst = stones(18, YL + .3, YH - .3, ZB + .4, DS - .4, lambda y, z: True, None, (.14, .36), .9)


def crv(T): return [T, np.minimum(T - .02, -.6 + T * 0) if False else T - .02, np.minimum(T - .5, l2(ys)), np.full(len(ys), ZB)]


def pose(t):
    d = depths(t); k = tuple(np.round(d, 3))
    if k != getattr(sec, 'key', None):
        sec.key = k; X, Y = np.meshgrid(sec.xs, ys, indexing='ij'); dz = np.zeros(X.shape)
        for (x, y), q in zip(G, d):
            if q > .001: dz += crat(np.hypot(X - x, Y - y), q)
        c = crv(dz[0]); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz)
    y, z = wt(t); crane.pose(CX, y, .02, 0, .9); weight.location = (.0, y, z); weight.rotation_euler.z = .2; crane.hang((0, y, z + 1.8))
    kit.grow(sen, pop(t, E['sen'], .4)); sen.location = (-8.85, 6.55, 1.75)


def overlay(p):
    t = p.t; d = depths(t); q = sum(w * ez(t, E[k], .18) for k, w in (('b1', .34), ('b2', .28), ('b3', .18), ('b4', .12), ('b5', .08)))
    p.tg('loose', (-7.9, -1.6), E['names'], E['b2']); p.lab('wt', (1.0, .9, max(1.5, wt(t)[1] + .8)), (4.9, 5.6), E['b1'] - 1.0 if t > 5 else .9, E['b1'] + 1.2 if t > 5 else E['b0'] - .4, 1.0)
    for u, g in BL():                                                       # shock and dust of every blow
        yc = G[g][1]; v = t - u
        if 0 < v < 1.0:
            for j in range(3):
                r_ = (v - .11 * j) * 9.5
                if r_ > .8: an = np.linspace(math.pi * 1.06, math.pi * 1.94, 40); p.line(p.S(yc + r_ * np.cos(an), -float(d[g]) + .4 + r_ * np.sin(an)), RED, 7, .8 * (1 - v) ** 1.3, None, 0)
        p.dust(u, [(-.4 + .9 * math.cos(a_) * 1.8, yc + 2.0 * math.sin(a_), .1) for a_ in np.arange(0, 6.2, .52)], 1.2, 1.7, 3 + g, 58, (.93, .84, .66))
    a = fade(t, E['b1'] + .3, E['grid'] + .1, .4, .3) * c01(q * 2)          # the ground below gets denser
    if a > 0: an = np.linspace(math.pi, 2 * math.pi, 40); w, h = 1.5 + 1.9 * q, 9.9 * q ** .75; Y, Z = w * np.cos(an), -float(d[0]) + .1 + (h - d[0]) * np.sin(an); p.poly(p.S(Y, np.maximum(Z, DS + .1)), (.70, .47, .20), .34, None, 5, a)
    a = fade(t, E['lens'], E['sum'] + .1, .3, .3); sh = sum(math.exp(-5 * (t - u)) for u, g in BL() if 0 < t - u < 1); at = p.S(1.0, -3.6)[0]; lens(p, (842, 1290), 150, a * pop(t, E['lens'], .4) if t < E['lens'] + .4 else a, q, sh, at=at); p.tag('gaps', (842, 1105), fade(t, E['lens'] + .4, E['b1'] + .1), E['lens'] + .4); p.tag('dense', (842, 1105), fade(t, E['done'] - .6, E['sum'] + .1), E['done'] - .6)
    a = fade(t, E['b2'] - .2, E['sum'] + .1, .3, .3)                         # settlement per blow
    if a > 0:
        f = p.plot(60, 1085, 440, 350, a, 'blows', 'sink')
        for i, (k, v) in enumerate(zip(('b1', 'b2', 'b3', 'b4', 'b5'), np.diff((0, *DD)))): h_ = v / .95 * .92 * eo(t, E[k], .3); x0, x1 = .06 + .19 * i, .20 + .19 * i; h_ > .005 and p.poly(f([x0, x1, x1, x0], [0, 0, h_, h_]), OR if i < 4 else GR, 1, None, 4, a)
    a = fade(t, E['form'], E['grid'] + .1); p.tag('form', (330, 1310), a, E['form'])
    a = fade(t, E['deep'], E['grid'] + .1)
    if a > 0: g = eo(t, E['deep'], .7); p.arrow(*p.S([3.9, 3.9], [-.1, mix(-.1, DS + .2, g)]), GR, 16, a); p.tag('deep', p.S(6.3, -4.2)[0], a, E['deep'] + .3)
    a = fade(t, E['sen'] + .1, E['end'] + .2); p.waves((-8.7, 6.55, 1.75), a, BLUE, 75); p.lab('sen', (-8.7, 6.55, 1.75), (4.2, 4.0), E['sen'] + .1, E['end'] + .2, -8.7) if False else p.tag('sen', p.px([(-8.7, 6.4, 5.6)])[0], a, E['sen'] + .1)
