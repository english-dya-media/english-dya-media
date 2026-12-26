"""Why does the hill move when you dig? Toe support, driving and resisting parts, repair."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '25_cutting_the_toe'; SEED = 25; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.6, -6.4; HC, YA, YB = 7.0, -4.6, 5.4; YC, ZC, RS = -.9, 7.34, 8.51; YT, YCUT, YCR = -5.17, -1.9, 7.6
surf = lambda y: np.interp(y, [YL, YA, YB, YH], [0, 0, HC, HC + .25]) + .10 * np.sin(np.asarray(y) * 1.7) * sms(YA, YA + 1, y)
arc = lambda y: ZC - np.sqrt(np.maximum(RS ** 2 - (np.asarray(y, float) - YC) ** 2, 0))
LABELS = dict(drive=('This part pushes', 'red'), hold=('This part holds', 'gr'), toe=('The toe: the brake', 'gr'), gone=('Brake gone', 'red'), crack=('Crack', 'red'), lean=('Trees lean', 'or'), b1=('Push', 'a'), b2=('Hold', 'a'), berm=('Weight on the toe', 'gr'), top=('Less at the top', 'navy'), drain=('Drain', 'blue'))


def timeline(s):
    s.shot('A', (-6, 0, 1), 31, 33, 19); s.shot('B', (0, 0, 1.6), 22.4, 11, 6)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HC + 2 if y > 0 else 0, ZB)], 34, 960)
    t = s.say("This hill stood for a thousand years. | One road cut brought it down.", .5); s.ev(c0=s.cut(0) + .9, go0=s.cut(1) + .75); t = max(t, s.E['go0'] + 1.3); s.head('', 'Why does the hill<br>move when you dig?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Inside a slope', 'Push and hold', c - .3); t = s.say("Inside a slope, the upper part pushes down. | The lower part holds it back.", c - .1); s.ev(push=s.cut(0) + .3, hold=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('The bottom', 'It is the brake', t + .4); t = s.say("The soil at the bottom is called the toe. | It is the brake.", t + .45); s.ev(toe=s.cut(0) + .6); s.heads[-1][3] = t + .3
    s.head('One cut', 'The brake is gone', t + .4); t = s.say("Cut it away for a road or a house, | and the brake is gone. | The push stays the same.", t + .45); s.ev(cut=s.cut(0) - .1, gone=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Warning signs', 'Look at the top', t + .4); t = s.say("First, a crack opens at the top. | Trees lean. | Then the whole hillside moves.", t + .45); s.ev(crack=s.cut(0) + .3, lean=s.cut(1) - .1, go=s.cut(2) + .2); t = max(t, s.E['go'] + 1.5); s.heads[-1][3] = t + .2
    s.ev(back=t + .3); s.head('The repair', 'Do the opposite', t + .6); t = s.say("The repair does the opposite. | Put weight back on the toe, | take some off the top, | and let the water out.", t + .8); s.ev(berm=s.cut(1) - .1, trim=s.cut(2) - .1, drain=s.cut(3) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'What is it<br>holding up?', c - .3); t = s.say("Before you dig at the bottom, | ask what it is holding up.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['c0'] - .3, 1.2, -42); s.sound('rumble', s.E['go0'], 2.2, .42, 10); s.sound('drill', s.E['cut'], 2.2, -42); s.sound('rumble', s.E['go'], 2.2, .40, 9); s.sound('rumble', s.E['berm'] + .2, 1.0, .22); s.sound('water', s.E['drain'], 2.4, -42)
    for k in ('push', 'hold', 'toe', 'crack', 'berm', 'trim', 'drain'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + 1
def cutk(t): return ez(t, E['c0'], .9) * (1 - ez(t, E['rew'] + .1, .8)) if hk(t) else ez(t, E['cut'], 2.0)
def slide(t): return ei(t, E['go0'], 1.15) * (1 - ez(t, E['rew'], .8)) if hk(t) else .07 * ez(t, E['crack'], 1.2) * (1 - ez(t, E['back'], .7)) + .93 * ei(t, E['go'], 1.3) * (1 - ez(t, E['back'], .7))
def trim(t): return 0. if hk(t) else ez(t, E['trim'], .9)
def prof(y, t):
    """Ground line before any sliding: cut at the toe, trimmed at the top."""
    y = np.asarray(y, float); z = surf(y); c = cutk(t); z = np.where((y > YA - .2) & (y < YCUT), z * (1 - c), z); k = trim(t); return np.where(y > 2.2, np.minimum(z, mix(z, np.interp(y, [2.2, 3.0, 8.0, 8.8, 13], [5.0, 5.05, 5.1, HC + .1, HC + .2]), k)), z)


def build():
    global sec, mass, ys, ym, hs, plants, berm, pipes, exc, cars, gst, fen, rocks
    ys = grid(YL, YA, (YCUT,), YB, YH, step=.35); mt = [C['topsoil'], C['soil'], C['clay']]; tm = lambda x, y: np.where((y < -6.0) & (y > -9.2), 1, 0); sec = Sec('ground', ys, crv(0., 0), mt, [C['grass'], C['asph'], C['soil2'], C['fill']], tm, W=W, amp=0., seed=5, step=.7)
    ym = np.unique(np.round(np.concatenate([np.linspace(YT, YCR, 62), [YCUT - .003, YCUT + .003]]), 4)); mass = Sec('mass', ym - YC, mcrv(0.), [C['topsoil'], C['soil']], [C['grass'], C['soil2'], C['fill']], None, W=W - .02, amp=0., seed=5, step=.7, x0=.012); mass.o.location = (0, YC, ZC); hs = house('hs', 4.4, 3.8, 2.7, 'cream', 'roof'); plants = []
    def ride(o, x, y, th=0.): o.parent = mass.o; o.location = (x, y - YC, float(surf(y)) - ZC); return o
    ride(hs, -5.8, 5.55); hs['y'] = 5.55
    for x, y, k, s_ in ((-1.4, 3.2, 'f', .62), (-3.6, 1.6, 'f', .74), (-9.6, 2.6, 'f', .8), (-7.4, .4, 'a', .6), (-1.5, .2, 's', .8), (-10.6, -.6, 'f', .6), (-4.6, -1.0, 't', .8), (-1.2, 6.4, 'b', .5)): o = plant(k, x, y, 0, s_); ride(o, x, y); o['y'] = y; plants.append(o)
    [plant(k, x, y, float(surf(y)), s_) for x, y, k, s_ in ((-3.0, 9.8, 'a', .66), (-8.6, 9.6, 'f', .8), (-11.6, 10.4, 'c', .6), (-3.4, -10.6, 'a', .6), (-8.8, -10.5, 'b', .62), (-11.8, -10.8, 's', .8))]
    berm = extrude2('berm', [(-5.9, 0), (YCUT + .04, 0), (YCUT + .04, 2.0), (-1.0, 2.75), (-1.9, 2.95), (-3.6, 2.4)], .04, -W + .02, 'gravel', 'rock'); rocks = pebbles(60, ((-W + .4, .16), (-5.6, -1.2), (0, 0)), (.55, 1.1), 7, 'rock'); pipes = [rod('pipe', .13, C['white'], 14) for _ in range(5)]; exc = Excavator('exc', M['yellow']); cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; dashes(-7.6, W, .02)
    gst = stones(48, YL + .3, YH - .3, ZB + .4, HC - .8, lambda y, z: z < float(surf(y)) - .7 and abs(z + 2.6) > .3, None, (.14, .42), .9); [o.__setitem__('m', int(YT < y < YCR and z > float(arc(y)) + .25)) for o, y, z in gst]


def crv(t, on): z = prof(ys, t); a = np.where((ys > YT) & (ys < YCR), np.minimum(arc(ys), z), z) if on else z; return [a, np.where(a < z - .02, a - .001, a - .28), np.minimum(a - .3, -2.6 + .22 * np.sin(ys * .5)), np.full(len(ys), ZB)]
def mcrv(t): z = prof(ym, t); b = np.minimum(arc(ym), z - .005); return [z - ZC, np.maximum(z - .28, b) - ZC, b - ZC]


def pose(t):
    c, s, k = cutk(t), slide(t), trim(t); on = s > .0005; key = round(c, 4), round(k, 3), on
    if key != getattr(sec, 'key', None):
        sec.key = key; q = crv(t, on); T = q[0].copy(); q[0] = np.zeros(len(ys)); sec.set(q, dz=np.repeat(T[None], sec.nx, 0), topm=lambda x, y: np.where((y > YA - .3) & (y < YCUT + .02) & (c > .02), 2, np.where((y < -6.0) & (y > -9.2), 1, np.where((k > .02) & (y > 2.4) & (y < 8.6), 3, 0)))); m = mcrv(t); T = m[0].copy(); m[0] = np.zeros(len(ym)); yq = mass.yc + YC; mass.set(m, dz=np.repeat(T[None], mass.nx, 0), topm=lambda x, y: np.where((y + YC < YCUT + .02) & (c > .02), 1, np.where((k > .02) & (y + YC > 2.4), 2, 0)))
    th = -.17 * s; vis(mass.o, on); mass.o.rotation_euler.x = th; lean = 0 if hk(t) else ez(t, E['lean'], .8) * (1 - ez(t, E['back'], .6)); g = 1 - ez(t, E['trim'] - .35, .35) if not hk(t) else 1
    for o in [hs] + plants:
        y = o['y']; z = float(prof(y, t)); o.location.z = z - ZC; o.location.y = y - YC; q = g if y > 2.2 else 1; sc_ = o['s'] if 's' in o else 1.
        if y < YCUT + .6 and c > .3: q = min(q, 1 - c01((c - .3) / .3))
        kit.grow(o, sc_ * q); o.rotation_euler.x = (.16 + .05 * math.sin(y * 9)) * (lean if o is not hs else lean * .22) + .05 * s
    b = 0. if hk(t) else ez(t, E['berm'], 1.0); vis(berm, b > .02); berm.scale = (1, 1, max(b, .02))
    for i, o in enumerate(rocks): y = o.location.y; u = c01((t - E['berm'] - .25 - .012 * i) / .45) if not hk(t) else 0; vis(o, u > 0); o.location.z = float(np.interp(y, [-5.9, -3.6, -1.9, -1.0], [.05, 2.4, 2.95, 2.75])) + 3.2 * (1 - u) ** 2; o.scale = (o['s'],) * 3
    d = 0. if hk(t) else ez(t, E['drain'], .8)
    for i, o in enumerate(pipes): x = .06 - 2.9 * i; a = (x, -4.9, 1.05); bar(o, a, (x, mix(-4.9, 4.6, d), mix(1.05, 2.3, d)), d > .02)
    e = inout(t, E['c0'] - .3, E['c0'] + 1.0, .3, .25) if hk(t) else inout(t, E['cut'] - .35, E['cut'] + 2.3, .4, .3)
    if e > .02: digging(exc, -4.4, -7.4, .02, math.pi / 2 + .15, (t - (E['c0'] if hk(t) else E['cut'])) * .75, 1, e * .82, .25)
    else: show(exc.root, False)
    stop = hk(t) and t > E['c0'] - .4
    for o, x0, v, y in ((cars[0], -10., 1.8, -6.8), (cars[1], -2.6, -1.7, -8.4)): on_ = 1 if t > E['end'] - 1 else 0; u = (x0 + v * t + W) % W - W; drive(o, u, y, .02, W, 0 if v > 0 else math.pi, (1 - ez(t, E['c0'] - .5, .3)) if hk(t) else ez(t, E['end'] - .2, .4), 2.4)
    R_ = Matrix.Rotation(th, 3, 'X')
    for o, y, z in gst: q = R_ @ Vector((0, y - YC, z - ZC)) if o['m'] else None; o.location = (0, YC + q.y, ZC + q.z) if q else (0, y, z); vis(o, z < float(prof(y, t)) - .35)


def overlay(p):
    t = p.t; s = slide(t); th = -.17 * s; c_, s_ = math.cos(th), math.sin(th); rot = lambda y, z: (YC + (np.asarray(y) - YC) * c_ - (np.asarray(z) - ZC) * s_, ZC + (np.asarray(y) - YC) * s_ + (np.asarray(z) - ZC) * c_)
    f = max(fade(t, E['push'] - .2, E['back'] + .2, .4, .3), fade(t, E['go0'], E['rew'] + .2) * .9); y = np.linspace(YT, YCR, 70); p.line(p.S(y, arc(y)), WH, 5, f, (16, 12), 0) if s < .02 else p.glow(p.S(y, arc(y)), RED, 7, f)
    for a, y0, y1, col in ((E['push'], YC + .1, YCR, RED), (E['hold'], YT, YC - .1, GR)):
        f = fade(t, a, E['cut'] + .2, .4, .4); v = np.linspace(y0, y1, 40); f > 0 and p.poly(np.vstack([p.S(v, surf(v)), p.S(v[::-1], arc(v[::-1]))]), col, .26, None, 5, f)
    an = np.linspace(.92, .30, 24); q = p.S(YC + (RS - 1.6) * np.sin(an), ZC - (RS - 1.6) * np.cos(an)); f = fade(t, E['push'], E['toe'] + .1); p.curve(q[:max(3, int(24 * eo(t, E['push'], .7)))], RED, 22, f); f = fade(t, E['hold'], E['toe'] + .1); an = np.linspace(-.36, -.02, 16); q = p.S(YC + (RS - 1.0) * np.sin(an), ZC - (RS - 1.0) * np.cos(an)); p.curve(q[:max(3, int(16 * eo(t, E['hold'], .6)))], GR, 20, f)
    p.tg('drive', (3.4, 9.0), E['push'] + .2, E['toe'] + .1); p.tg('hold', (-5.0, 3.5), E['hold'] + .2, E['toe'] + .1)
    f = fade(t, E['toe'], E['cut'] + .5, .3, .4); v = np.linspace(YA - .2, YCUT, 20); p.poly(np.vstack([p.S(v, surf(v)), p.S([YCUT, YA - .2], [0, 0])]), GR, .55, GR, 6, f); p.lab('toe', (.1, -2.7, .8), (-6.0, 3.6), E['toe'], E['cut'] + .4); p.lab('gone', (.1, -2.6, .15), (-6.0, 3.0), E['gone'], E['crack'] + .1)
    f = fade(t, E['push'] + .5, E['end'], .4, .3)                             # push against hold
    if f > 0:
        h = 1.25 * (1 - .36 * cutk(t)) if t > E['rew'] + 1 else 1.25; h += .35 * ez(t, E['berm'] + .2, .9) + .12 * ez(t, E['drain'] + .2, .9); d = 1.0 - .16 * trim(t); p.card(54, 450, 270, 330, f); ok = h > d
        for i, (n, v, col) in enumerate((('b1', d, RED), ('b2', h, GR))): x = 124 + 122 * i; H = 205 * v / 1.4; p.poly([(x - 36, 712), (x + 36, 712), (x + 36, 712 - H), (x - 36, 712 - H)], col, 1, None, 4, f); p.tag(n, (x, 748), f)
        y0 = 712 - 205 * d / 1.4; p.line([(76, y0), (302, y0)], NAVY, 4, f, (10, 8), 0)
    f = fade(t, E['crack'], E['go'] + .3); a, b = rot(YCR, surf(YCR)); p.crack(p.S([YCR + .04, YCR - .08, YCR + .06, YCR - .12, YCR - .2], [HC + .15, HC - .45, HC - 1.0, HC - 1.6, HC - 2.2]), eo(t, E['crack'], .8), f, RED, 10); p.lab('crack', (.1, YCR, HC - .8), (8.6, 9.7), E['crack'] + .1, E['go'] + .2); p.tg('lean', (1.0, 8.9), E['lean'], E['go'] + .3)
    for e in ('go0', 'go'): p.dust(E[e] + .35, [(-.4 - 1.2 * j, -5.4 + .5 * (j % 3), .4) for j in range(9)], 1.7, 1.6, 4, 64); p.dust(E[e] + .2, [(-.4 - 1.4 * j, YCR - .1, HC - .3) for j in range(6)], 1.4, 1.0, 7, 48)
    f = fade(t, E['go'] + .1, E['back'] + .1); an = np.linspace(.75, .2, 24); p.curve(p.S(YC + (RS - 2.2) * np.sin(an), ZC - (RS - 2.2) * np.cos(an)), RED, 24, f)
    p.ar((-3.4, 5.3), (-3.4, 3.4), E['berm'] + .4, E['end'], GR, 22); p.lab('berm', (.2, -3.4, 1.1), (-6.6, -2.2), E['berm'] + .4, E['end']); p.ar((5.6, 5.5), (5.6, 7.5), E['trim'] + .4, E['end'], NAVY, 22); p.tg('top', (5.6, 8.3), E['trim'] + .5, E['end'])
    f = fade(t, E['drain'] + .4, E['end'] + .4, .4, .4); p.flow(p.S([4.4, -4.9, -5.4, -5.6], [2.28, 1.05, .6, .05], .3), 11, .38, 8, BLUE, f); [p.stream(p.S([4.4 - 2.2 * i, 3.4 - 2.2 * i], [3.9 - .3 * i, 2.35 - .3 * i], .1), 2, .5, 36, 5, BLUE, f, .4 * i) for i in range(3)]; p.lab('drain', (.2, 2.4, 2.0), (4.6, .2), E['drain'] + .4, E['end'])
