"""How does a pile carry a building? Friction, tip, load transfer and downdrag."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '05_how_piles_work'; SEED = 5; FLOOR = -1.
YL, YH, W, ZB = -10.4, 10.4, 13., -14.2; ZT, TIP, SAND = -.9, -11.6, -9.3; PY = [-4.4, 0.]; RP = .55; BC = -2.2; NP = -7.9
sand = lambda y: SAND + .22 * np.sin(np.asarray(y) * .7 + .6) + .10 * np.sin(np.asarray(y) * 1.9)
LABELS = dict(clay=('Soft clay', ''), dense=('Dense sand', ''), load=('Load', 'navy'), fric=('Friction', 'gr'), tip=('Tip resistance', 'or'), fill=('New fill', 'or'), sett=('Clay settles', 'red'), flip=('Friction pulls down', 'red'), up=('Friction holds', 'gr'), np_=('Neutral plane', 'navy'),
              axl=('Load in the pile', 'a'), axd=('Depth', 'a'), less=('Less and less', 'navy'), more=('More load!', 'red'), axf=('Force', 'a'), axs=('Settlement', 'a'), cf=('Friction', 'gr'), ct=('Tip', 'or'), mm=('a few mm', ''), late=('much later', ''))


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 36, 21); s.shot('B', (0, 1.5, -5.3), 19.4, 11, 6)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1030)
    t = s.say("This building stands on soft clay. | So why doesn't it sink?", .5); s.head('', 'How does a pile<br>carry a building?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('One', 'Friction', c - .3); t = s.say("A pile carries load in two ways. | First, friction, | all along its sides.", c - .2); s.ev(names=c - .1, load=s.cut(0) + .2, fric=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Two', 'The tip', t + .4); t = s.say("Second, the tip, | resting on a strong layer.", t + .5); s.ev(tip=s.cut(0) + .3, dense=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Inside the pile', 'Follow the load', t + .4); t = s.say("Follow the load down. | Friction takes a little at every meter, | so less and less reaches the tip.", t + .5); s.ev(chart=s.cut(0) - .1, run=s.cut(1) - .1, less=s.cut(2) + .1); s.heads[-1][3] = t + .5
    s.head('Who works first?', 'Friction', t + .6); s.ev(swap=t + .45); t = s.say("Friction wakes up first, | after just a few millimeters. | The tip needs much more movement.", t + .7); s.ev(cf=s.cut(0) + .2, mm=s.cut(1) + .1, ct=s.cut(2)); s.heads[-1][3] = t + .4
    s.head('The trap', 'When soil pulls down', t + .55); s.ev(off=t + .4); t = s.say("But if the soft clay settles more than the pile, | friction flips, | and drags the pile down.", t + .7); s.ev(fill=s.cut(0) - .1, sett=s.cut(0) + 1.05, flip=s.cut(1) - .1, drag=s.cut(2)); s.heads[-1][3] = t + .7
    c = s.move('A', t + .75, 1.25); s.ev(end=c - .9); s.head('', 'Hold it up,<br>or pull it down', c - .3); t = s.say("The same soil can hold a pile up, | or pull it down.", c - .3, False); s.end = t + 1.7
    for k in ('load', 'fric', 'tip', 'chart', 'less', 'cf', 'ct', 'flip', 'drag'): s.sound('pop', s.E[k], 620, -30)
    s.sound('rumble', s.E['sett'], 1.8, .16)


def fillk(t): return ez(t, E['fill'], .8) * (1 - ez(t, E['end'] - .1, .8))
def settle(t): return .85 * ez(t, E['sett'], 1.6) * (1 - ez(t, E['end'] - .1, .8))


def build():
    global sec, ys, fl, fr, gst, piles, green, carA, carB
    ys = np.unique(np.round(np.concatenate([np.arange(YL, YH, .4), [YH]]), 3)); sec = Sec('ground', ys, crv(np.zeros(len(ys)), 0), [C['topsoil'], C['clay'], C['sand']], [C['grass'], C['pav']], lambda x, y: np.where((y > -6.9) & (y < 6.4), 1, 0), W=W, amp=.06, seed=5, flat=lambda y: np.clip(np.maximum(-7.2 - y, y - 6.7), 0, 1))
    y1, y2 = np.linspace(YL, -6.6, 12), np.linspace(2.4, YH, 20); fl, fr = (Sec(n, y, [0 * y + 1, 0 * y], [C['fill']], [C['fill']], None, W=W, amp=.05, seed=8, x0=.01) for n, y in (('fillL', y1), ('fillR', y2)))
    B().box((-4.6, BC, -.44), (9.24, 7.7, .92), C['conc']).build('raft', None, .03); tower('bld', 8.0, 6.9, 4.6, 'terra', 4, 3, 3, shop=True, hut=False).location = (-4.8, BC, 0)
    pm = B().cyl((0, 0, TIP), (0, 0, ZT + .1), RP, C['conc'], 30).mesh('pile'); piles = []
    for y in PY: o = add('pile', pm); o.location = (.0, y, 0); piles.append(o)
    green = [(plant(k, x, y, 0, s_), y) for x, y, k, s_ in ((-1.6, -8.8, 'a', .66), (-5.0, -9.4, 'f', .6), (-8.4, -8.4, 'b', .66), (-11.6, -9.2, 'c', .6), (-1.6, 8.6, 'b', .7), (-5.2, 9.2, 'a', .72), (-8.8, 8.4, 'c', .62), (-11.8, 9.2, 'f', .66), (-3.4, 7.4, 's', .7), (-10.4, 7.2, 't', .7))]; carA = toycar('carA', '#e8452f')
    gst = stones(30, YL + .3, YH - .3, -8.9, -1.0, lambda y, z: z > float(sand(y)) + .4 and all(abs(y - q) > 1.1 for q in PY), C['clay2'], (.16, .42)); stones(16, YL + .3, YH - .3, -13.7, -9.8, lambda y, z: z < float(sand(y)) - .4 and all(abs(y - q) > 1.1 for q in PY) and z > -13.7, None, (.16, .4), 1., 9)


def crv(top, s): e = (ys < -6.9) | (ys > 6.4); g = np.where(e, .38, .0); return [top, top - g - .16 * ~e, sand(ys), np.full(len(ys), ZB)]


def pose(t):
    s, f = settle(t), fillk(t); key = (round(s, 4), round(f, 4))
    if key != getattr(sec, 'key', None):
        sec.key = key; T = np.full(len(ys), -s); sec.set(crv(np.zeros(len(ys)), s)[:1] + [crv(T, s)[1]] + crv(T, s)[2:], dz=-s)
        for b_ in (fl, fr): h = .95 * f; b_.set([np.full(b_.n, max(h, .0) - s - (.03 if h < .02 else 0)), np.full(b_.n, -s - .04)]); vis(b_.o, h > .02)
        for o, y, z in gst: o.location.z = z - s * (1 + z / 9.6)
        for o, y in green: o.location.z = -.06 - s + .95 * f
    carA.location = (-4.6, 4.4, .02 - s + .95 * f); carA.rotation_euler.z = math.pi; kit.grow(carA, 1 - ez(t, E['fill'] - .5, .4) + ez(t, E['end'] + .4, .4))


def N(z, drag=0.):
    """Share of the load still in the pile at depth z; drag = 1 with the clay hanging on it."""
    d = ZT - np.asarray(z, float); a = 1 - .50 * np.clip(d / (ZT - SAND), 0, 1) - .20 * np.clip((SAND - np.asarray(z)) / (SAND - TIP), 0, 1); b = np.interp(z, [TIP, SAND, NP, ZT], [.62, 1.12, 1.36, 1.]); return a + (b - a) * drag
def heat(v): v = c01(v); return tuple(mix(np.array([.98, .80, .25]), np.array([.86, .22, .12]), v))


def overlay(p):
    t = p.t; bx = dict(x=692, y=560, w=356, h=0)
    a = fade(t, E['names'], E['chart'] - .1, .35, .3); p.tag('clay', p.S(7.9, -2.4)[0], a, E['names']); p.tag('dense', p.S(7.4, -12.6)[0], fade(t, E['names'] + .15, E['chart'] - .1), E['names'] + .15)
    if E['dense'] < t < E['chart']: q = p.S(np.linspace(YL, YH, 30), sand(np.linspace(YL, YH, 30))); p.glow(q, OR, 8, fade(t, E['dense'], E['dense'] + 1.6, .3, .5))
    a = fade(t, E['load'], E['end']); g = eo(t, E['load'], .5); q = p.S([BC, BC], [4.0, 4.0 - 2.6 * g], -.4); p.arrow(q[0], q[1], NAVY, 34, a); p.tag('load', p.S(BC, 4.1, -.4)[0], a, E['load'])
    dr = ez(t, E['flip'], .7); a = fade(t, E['fric'], E['end'], .2, .3); H0 = PY[1]
    if a > 0:                                                              # friction along the pile
        for i, z in enumerate(np.arange(-2.0, TIP + .6, -1.72)):
            g = eo(t, E['fric'] + .08 * i, .45); dn = z > NP and dr > .5; L_ = (1.15 if z > SAND else 1.4) * g * abs(1 - 2 * dr if z > NP else 1.); col = RED if dn else GR
            for s_ in (-1, 1): x = H0 + s_ * (RP + .52); q = p.S([x, x], [z - L_ / 2, z + L_ / 2] if not dn else [z + L_ / 2, z - L_ / 2]); p.arrow(q[0], q[1], col, 17, a, 2.4)
        p.label('fric', (.2, H0 + 1.3, -5.4), p.S(4.9, -5.4)[0], fade(t, E['fric'] + .3, E['chart'] - .1), E['fric'] + .3); p.label('flip', (.2, H0 - 1.3, -3.7), p.S(-5.4, -3.7)[0], fade(t, E['flip'] + .5, E['end']), E['flip'] + .5); p.label('up', (.2, H0 - 1.3, -10.2), p.S(-5.2, -10.6)[0], fade(t, E['flip'] + .8, E['end']), E['flip'] + .8)
    a = fade(t, E['tip'], E['end'], .2, .3); g = eo(t, E['tip'], .5); q = p.S([H0, H0], [TIP - 2.1, TIP - 2.1 + 1.95 * g]); p.arrow(q[0], q[1], OR, 32, a); p.label('tip', (.2, H0 - .6, TIP - .9), p.S(-5.0, -12.6)[0], fade(t, E['tip'] + .2, E['off']), E['tip'] + .2)
    k = fade(t, E['run'], E['end'], .3, .3)                                # colour of the pile = load left in it
    if k > 0:
        z = np.linspace(ZT, TIP, 44); m = c01((t - E['run']) / 1.9) * 43 if t < E['run'] + 2 else 43; v = N(z, dr)
        for y0 in PY[1:]:
            A, B_ = p.S(y0 - RP * .82, z, RP * .3), p.S(y0 + RP * .82, z, RP * .3)
            for i in range(min(42, int(m)) + 1): p.poly([A[i], B_[i], B_[i + 1] + (0, 1), A[i + 1] + (0, 1)], heat((v[i] - .28) / .95), .93, None, 1, k)
    a1, a2 = fade(t, E['chart'], E['swap'], .3, .25), fade(t, E['drag'] - .3, E['end'], .3, .25); a = max(a1, a2)
    if a > 0:                                                              # load against depth, level with the pile
        y0, y1 = p.S(7, ZT)[0][1], p.S(7, TIP)[0][1]; X0, WX = 742, 270; p.card(690, y0 - 96, 372, y1 - y0 + 140, a); p.tag('axl', (880, y0 - 62), a); p.tag('axd', (716, (y0 + y1) / 2), a, None, True); p.line([(X0, y0 - 22), (X0, y1 + 18)], NAVY, 4, a, None, 0); p.line([(X0, y0 - 22), (X0 + WX + 26, y0 - 22)], NAVY, 4, a, None, 0)
        z = np.linspace(ZT, TIP, 60); d = 1. if a2 > 0 else 0.; Y = np.interp(z, [TIP, ZT], [y1, y0]); base = [(X0 + WX * .70 * v, y) for v, y in zip(N(z), Y)]; m = max(2, int(60 * (c01((t - E['run']) / 1.9) if a1 > 0 else 1)))
        if a2 > 0: g = eo(t, E['drag'] - .1, .8); new = [(X0 + WX * .70 * mix(u, v, g), y) for u, v, y in zip(N(z), N(z, 1.), Y)]; p.poly(new + base[::-1], RED, .20, None, 1, a); p.line(base, (.55, .62, .68), 5, a, (12, 10), 0); p.line(new, RED, 9, a, None, 0); yn = np.interp(NP, [TIP, ZT], [y1, y0]); b = fade(t, E['drag'] + .5, E['end']); p.line([p.S(H0 + .6, NP)[0], (X0 + WX + 14, yn)], NAVY, 4, b, (12, 9), 0); p.tag('np_', (900, y1 - 14), b, E['drag'] + .5); p.line([(X0 + WX * .95, yn), (930, y1 - 40)], NAVY, 3, b, None, 0); p.tag('more', (912, y0 + 96), fade(t, E['drag'] + .25, E['end']), E['drag'] + .25)
        elif t > E['run']: p.poly([(X0, Y[0])] + base[:m] + [(X0, Y[m - 1])], OR, .22, None, 1, a); p.line(base[:m], RED, 9, a, None, 0); p.dot(base[m - 1], 12, RED, a, 4); p.tag('less', (936, y1 - 50), fade(t, E['less'], E['swap']), E['less'])
    a = fade(t, E['swap'] + .1, E['off'], .3, .25)                          # which part works first
    if a > 0:
        X0, Y0, w, h = 700, 1130, 324, 420; p.card(652, Y0 - h - 60, 408, h + 130, a); p.tag('axf', (742, Y0 - h - 26), a); p.tag('axs', (930, Y0 + 40), a); p.line([(X0, Y0 - h), (X0, Y0), (X0 + w, Y0)], NAVY, 5, a, None, 0); u = np.linspace(0, 1, 60); f1, f2 = 1 - np.exp(-u * 14), .92 * (u ** .75) * 1.0
        m1, m2 = c01((t - E['cf']) / 1.7), c01((t - E['cf'] - .2) / 4.2); q1 = [(X0 + w * a_, Y0 - h * .62 * b_) for a_, b_ in zip(u, f1)][:max(2, int(60 * m1))]; q2 = [(X0 + w * a_, Y0 - h * .92 * b_) for a_, b_ in zip(u, f2)][:max(2, int(60 * m2))]
        p.line(q2, OR, 9, a * (t > E['cf'] + .2), None, 0); p.line(q1, GR, 9, a * (t > E['cf']), None, 0); b = fade(t, E['mm'], E['off']); p.line([(X0 + w * .20, Y0 - h * .60), (X0 + w * .20, Y0)], NAVY, 4, b, (10, 9), 0); p.tag('mm', (X0 + w * .20 + 62, Y0 - 34), b, E['mm']); p.tag('cf', (X0 + 200, Y0 - h * .62 + 46), fade(t, E['cf'] + .7, E['off']), E['cf'] + .7); p.tag('ct', (X0 + 236, Y0 - h * .93), fade(t, E['ct'], E['off']), E['ct'])
    a = fade(t, E['fill'] + .4, E['drag'] - .3); p.label('fill', (.1, 4.0, .45 - settle(t)), p.S(5.2, 2.9)[0], a, E['fill'] + .4)
    a = fade(t, E['sett'], E['flip'] + .6, .3, .4); g = eo(t, E['sett'], 1.2)
    for y0, z in ((-8.4, -1.5), (3.6, -1.5), (6.0, -1.5), (8.4, -1.5)): q = p.S([y0, y0], [z, z - 2.0 * g]); p.arrow(q[0], q[1], RED, 17, a)
    p.tag('sett', p.S(6.2, -4.5)[0], fade(t, E['sett'] + .2, E['drag'] - .3), E['sett'] + .2)
