"""Why does soft ground shake harder? Site effects: slower and taller waves, resonance of the layer, double resonance, measuring wave speed."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['sclay'] = flat('c_sclay', '#b3937b', .95, .10, .5, 0, .25, 2.)
else: from ov import *
from scipy.interpolate import PchipInterpolator as PC
FILE = '34_soft_ground_shakes_harder'; SEED = 34; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.6, -8.8; _rt = PC([-13, -4.2, -2.6, -.8, 1.6, 5, 13], [0, 0, -1.4, -4.2, -6.2, -6.7, -6.6]); rt = lambda y: _rt(np.asarray(y, float)); BA, BB, BLOW, BTALL = -7.6, 5.4, 1.5, 9.3; HB, HT = 7.2, 9.6; FR = 1.05; SEN = [2.0 + 1.5 * k for k in range(6)]; SRC = .2
LABELS = dict(rock=('Rock', 'navy'), clay=('Soft clay', 'or'), fast=('Fast', 'navy'), slow=('Slow', 'or'), tall=('Taller waves', 'red'), rhy=('Its own rhythm', 'or'), more=('More and more', 'red'), low=('Barely', 'gr'), mid=('Same rhythm', 'red'), hi=('A little', 'gr'), mex=('Mexico City, 1985', 'navy'), lake=('Old lake bed', 'or'), sen=('Wave speed', 'blue'), px=('Time', 'a'), py=('Shaking', 'a'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 19); s.shot('B', (0, 0, -.4), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (7.2, ZB)], 34, 1000)
    t = s.say("Same earthquake. Same building. | One stands on rock, | one on soft clay.", .5); s.ev(q1=.45, a=s.cut(1), b=s.cut(2)); t = max(t, 4.4); s.head('', 'Why does soft ground<br>shake harder?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('The waves', 'Slower and taller', c - .3); t = s.say("Waves race through rock. | In soft clay, they slow down, | and they grow taller, | like a sea wave near the beach.", c - .1); s.ev(wave=c - .6, fast=s.cut(0) + .2, slow=s.cut(1) + .1, tall=s.cut(2)); s.heads[-1][3] = t + .4
    s.head('The rhythm', 'Like a swing', t + .5); t = s.say("Soft ground also has its own rhythm, | like a swing. | Push it at the right moment, | and it moves more and more.", t + .55); s.ev(res=s.cut(0), push=s.cut(2) - .1); s.heads[-1][3] = t + .4
    s.head('The worst case', 'Same rhythm twice', t + .5); t = s.say("The worst case | is a building with the same rhythm as the ground. | Every push adds to the last.", t + .55); s.ev(worst=s.cut(0) - .1, same=s.cut(1) + .4); t = max(t, s.E['same'] + 3); s.heads[-1][3] = t + .4
    s.head('It happened', 'Hundreds of km away', t + .5); t = s.say("In 1985, an earthquake far out on the coast | hit Mexico City hard, | because much of the city stands on an old lake bed.", t + .55); s.ev(mex=s.cut(0), lake=s.cut(2)); s.heads[-1][3] = t + .4
    s.ev(calm=t + .2); s.head('Before you design', 'Measure the ground', t + .5); t = s.say("So before they design a building, | engineers measure how fast waves | travel through the ground.", t + .55); s.ev(sen=s.cut(0) + .1, hit=s.cut(1)); t = max(t, s.E['hit'] + 2.4); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9, q2=c - .2); s.head('', 'The ground makes<br>the difference', c - .3); t = s.say("The earthquake is the same. | The ground makes the difference.", c - .2, False); s.end = t + 1.8
    for k in range(4): s.sound('rumble', s.E['q1'] + .85 * k, 1.5, .34, 5 if k < 3 else 0)
    n = int((s.E['calm'] - s.E['push']) / .95)
    for k in range(n): s.sound('rumble', s.E['push'] + .95 * k, 1.4, .10 + .20 * min(1, k / 4), 0)
    s.sound('rumble', s.E['hit'], .7, .4); s.sound('rumble', s.E['q2'], 2.4, .30, 5)
    for k in ('fast', 'slow', 'tall', 'res', 'worst', 'same', 'mex', 'lake', 'sen'): s.sound('pop', s.E[k], 620, -30)


def env(t): return max(fade(t, E['q1'], E['wave'] - .2, .4, .6), .50 * fade(t, E['wave'], E['res'] + .2, .5, .6), (.22 + 1.0 * ez(t, E['push'], 2.8)) * fade(t, E['res'], E['calm'] + .5, .6, .9), .9 * fade(t, E['q2'], 1e9, .6))
def sw(t, d=0.): return math.sin(2 * math.pi * FR * t - d)
def ground(t, on_clay): return env(t) * (.20 if on_clay else .05) * sw(t)
def sway(t, b):
    """Sideways bending of the roofs: on rock, twin on clay, low house, tall tower."""
    e = env(t)
    if b == 'A': return .10 * e * sw(t, .5)
    if b == 'B': return (.52 + .30 * ez(t, E['same'], 1.6) * (t < E['calm'] + 1)) * e * sw(t, 1.1) * (1 if t > E['push'] or t < E['wave'] else .7)
    return (.05 if b == 'L' else .22) * e * (sw(t, .3) if b == 'L' else math.sin(2 * math.pi * FR * .55 * t))
def crk(t): return max(ez(t, E['q1'] + 1.9, 1.) * (1 - ez(t, E['wave'] - .4, .6)), ez(t, E['same'] + 1.0, 1.4) * (1 - ez(t, E['calm'], .6)))


def build():
    global sec, T, low, tall, trees, sens, wk, gst
    ys = grid(YL, -4.2, -2.6, -.8, 1.6, YH, step=.35); n = len(ys); r_ = rt(ys); tm = lambda x, y: np.where((y < -4.4 + .5 * np.sin(x * 2)) & (fbm(x * .8, y * .8, 2, 6) > .12), 1, 0); sec = Sec('ground', ys, [np.zeros(n), np.minimum(-.05, np.maximum(-.28, r_ - .05)), np.minimum(r_, -.06), np.full(n, ZB)], [C['topsoil'], C['sclay'], C['rock']], [C['grass'], C['rock']], tm, W=W, amp=0., seed=5, step=.7)
    sec.set([np.zeros(n), np.minimum(-.05, np.maximum(-.28, r_ - .05)), np.minimum(r_, -.06), np.full(n, ZB)]); T = {}
    for k, y in (('A', BA), ('B', BB)): o = tower('t' + k, 3.4, 3.2, HB, 'cream', 5, 3, 3, shop=True); o.location = (-2.9, y, -.02); T[k] = (Bend(o, HB), y)
    lw = house('low', 2.9, 2.5, 2.0, 'sage', 'roof'); lw.location = (-2.6, BLOW, -.02); T['L'] = (Bend(lw, 3.0), BLOW); tl_ = tower('tall', 2.9, 2.5, HT, 'sky', 8, 2, 2, hut=False); tl_.location = (-3.4, BTALL, -.02); T['H'] = (Bend(tl_, HT), BTALL); trees = [(plant(k, x, y, 0, s_), y) for x, y, k, s_ in ((-1.4, -10.7, 'f', .6), (-8.8, -10.2, 'f', .7), (-9.6, -5.4, 'f', .66), (-1.2, -3.6, 's', .8), (-9.4, 2.2, 'a', .66), (-9.8, 7.2, 'a', .6), (-1.0, 3.2, 'b', .4), (-10.4, 10.6, 'f', .6))]
    sens = []
    for y in SEN: b = B(); b.cyl((0, 0, 0), (0, 0, .16), .20, C['orange'] if 'orange' in C else C['red'], 18); b.cyl((0, 0, .16), (0, 0, .30), .09, C['navy'], 14); o = b.build('sen'); o.location = (-.3, y, 0); sens.append(o)
    wk = worker('wk', 1); gst = stones(46, YL + .3, YH - .3, ZB + .4, -.6, lambda y, z: z < float(rt(y)) - .5, None, (.18, .5), .9)


def pose(t):
    for k, (b, y) in T.items():
        c = k != 'A'; b.set(sway(t, k)); b.o.location.y = y + ground(t, c)
        if k in 'LH': kit.grow(b.o, pop(t, E['worst'] + (.15 if k == 'H' else 0), .5) * (1 - ez(t, E['calm'], .5) + ez(t, E['q2'] - .1, .5)))
    for o, y in trees: o.rotation_euler.x = -(.012 if y < -2 else .045) * env(t) * sw(t, .8); o.location.y = y + ground(t, y > -2)
    g = lambda d: inout(t, E['sen'] + d, E['end'] + .3, .35, .4); [kit.grow(o, 1.25 * g(.08 * i)) for i, o in enumerate(sens)]; kit.grow(wk, g(0)); wk.location = (-.9, SRC - .55, 0); wk.rotation_euler.z = .9


def overlay(p):
    t = p.t; f = fade(t, E['a'], E['wave']); p.tag('rock', p.S(-7.4, -2.2)[0], f, E['a']); f = fade(t, E['b'], E['wave']); p.tag('clay', p.S(5.6, -2.6)[0], f, E['b'])
    f = max(fade(t, E['q1'] + .2, E['wave'] + .1, .4, .3), fade(t, E['wave'] + .2, E['res'] + .3, .5, .4)); e = 1.; z = np.linspace(ZB + .15, -.1, 160)      # shear waves climbing up
    if f > 0:
        for i, y0 in enumerate((-9.6, -7.0, -4.6, 1.2, 4.0, 6.8, 9.6)):
            r = float(rt(y0)); s_ = np.where(z > r, 1., 0.); h = np.clip((z - r) / 1.2, 0, 1); ph = np.where(z < r, (z - ZB) / 1.15, (r - ZB) / 1.15 + (z - r) / .30); A = .13 + .27 * h * h * (3 - 2 * h); u = A * np.sin(2 * math.pi * FR * t * .9 - ph); q = p.S(y0 + u, z, .08); k = z <= r + .02; p.line(q[k], (.13, .24, .38), 6, f, None, 4); (~k).sum() > 2 and p.line(q[~k], OR if t < E['tall'] else mix(np.array(OR), np.array(RED), ez(t, E['tall'], .6)), 8, f, None, 4)
    p.ar((-10.4, -7.4), (-10.4, -2.6), E['fast'], E['res'], NAVY, 24); p.tg('fast', (-8.6, -7.5), E['fast'] + .1, E['res']); p.ar((2.6, -5.0), (2.6, -3.4), E['slow'], E['res'], OR, 24); p.tg('slow', (5.4, -7.6), E['slow'] + .1, E['res']); p.tg('tall', (5.4, -.9), E['tall'] + .1, E['res'])
    f = fade(t, E['res'], E['calm'] + .5, .5, .5)                               # the whole layer swings
    if f > 0:
        A = 1.05 * env(t)
        for y0 in np.arange(-.2, 11.2, 1.45):
            r = float(rt(y0)); v = np.linspace(r, -.1, 40); m = np.sin(math.pi / 2 * (v - r) / (-.1 - r)) ** 1.0 * c01(-r / 5.) ** 1.; p.line(p.S(y0 + A * sw(t) * m * .75, v, .08), WH, 6, f * .95, None, 0)
    p.tg('rhy', (5.2, -7.7), E['res'] + .2, E['worst'] + .1); f = fade(t, E['push'], E['worst'] + .2); v = max(0., sw(t)); p.arrow(*p.S([-1.6, -.2 + .4 * v], [-7.5, -7.5]), RED, 26, f * (.25 + .75 * v))
    f = fade(t, E['res'] + .5, E['worst'] + .2, .4, .3)
    if f > 0:
        g = p.plot(320, 404, 392, 290, f, 'px', 'py'); T1 = E['push'] + 2.7; u = np.linspace(0, c01((t - E['res'] - .5) / (T1 - E['res'] - .5)), 220); tt = E['res'] + .5 + u * (T1 - E['res'] - .5); y = np.array([.5 + .45 * (.14 + .86 * ez(k, E['push'], 2.6)) * sw(k) for k in tt]); p.line(g(u, y), RED, 6.5, f, None, 0)
    p.tg('low', (BLOW - .3, 5.0), E['worst'] + .7, E['mex']); p.tg('hi', (BTALL - .7, 11.3), E['worst'] + .8, E['mex']); p.tg('mid', (BB - .7, 9.7), E['same'], E['mex'])
    k = crk(t); xf = -1.12; yb = BB + ground(t, True); s_ = sway(t, 'B'); fx = lambda dy, z: p.px([(xf, yb + dy + s_ * (z / HB) ** 1.25, z)])[0]        # cracks on the front of the twin
    if k > 0:
        for (a, za, b, zb_) in ((-1.4, 2.3, 1.3, 4.3), (1.4, 2.2, -1.2, 4.5), (-1.3, 4.6, .9, 6.2)): m = [(0, 0), (.22, .14), (.41, .52), (.60, .52), (.80, .90), (1, 1)]; q = [fx(mix(a, b, u), mix(za, zb_, v)) for u, v in m]; p.crack(q, k, min(1, k * 3), RED, 7)
    f = fade(t, E['mex'], E['calm']); p.tag('mex', p.px([(-2.9, -6.6, 10.2)])[0], f, E['mex']); p.tg('lake', (5.6, -7.7), E['lake'], E['calm'])
    a = (t - E['hit']) / 2.0; f = fade(t, E['hit'], E['end'] + .1, .1, .4)
    if f > 0:
        p.ring((-.3, SRC, .1), f * (1 - c01(a)), 40)
        for j in range(3):
            r = 9.6 * (a - .13 * j)
            if .1 < r < 11: th = np.linspace(.03, math.pi * .93, 60); y, zz = SRC + r * np.cos(th), -r * np.sin(th) * .82; k = (zz > rt(y)) & (y < YH) & (y > -2.4); q = p.S(y, zz); k.sum() > 3 and p.line(q[k], BLUE, 8 - 2 * j, f * (1 - r / 12), None, 4)
        for i, y in enumerate(SEN): d = a * 9.6 - (y - SRC); d > 0 and p.waves((-.3, y, .3), f * max(0, 1 - d / 5), BLUE, 46, 1.6, 1)
    p.tg('sen', (5.2, 3.2) if False else (-1.9, 2.9), E['hit'] + .4, E['end'])
