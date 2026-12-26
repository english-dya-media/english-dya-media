"""How do you speed up decades of settlement? Vertical drains and preloading."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '08_vertical_drains_and_preloading'; SEED = 8; FLOOR = -1.8
YL, YH, W, ZB, ZC = -11.6, 11.6, 13., -13.8, -11.0; BL = .55; DY = [round(-7.5 + 1.5 * k, 2) for k in range(11)]; HR, HS = 1.7, 4.3; PD = .275
base = lambda y: ZC + .16 * np.sin(np.asarray(y) * .6 + 1) + .08 * np.sin(np.asarray(y) * 1.9)
LABELS = dict(clay=('Soft clay', ''), sand=('Sand', ''), long=('Long way out', 'red'), pd=('Plastic drain', 'blue'), gap=('1 to 2 m apart', ''), short=('Short way out', 'gr'), sur=('Temporary fill', 'or'), plate=('Settlement plate', 'navy'), slow=('<span style="color:#5f7386">Without drains</span>', 'a'), fast=('<span style="color:#1f7fc4">With drains</span>', 'a'), axt=('Time', 'a'), axs=('Settlement', 'a'), path=('Path', 'a'), wait=('Wait', 'a'), eq=('<div class=m><em>t</em> ∝ <em>H</em><sup style="font-size:34px">2</sup></div>', 'f'), off=('Extra soil off', 'or'),
              **{f'y{k}': (f'Year {k}', 'chip navy') for k in (1, 5, 10, 15, 20, 25, 30)})


def timeline(s):
    s.shot('A', (-6, 0, -3), 32, 36, 20); s.shot('B', (0, .3, -3.2), 20.0, 13, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1010)
    t = s.say("Soft clay is full of water. | Load it, and it can sink for decades.", .5); s.head('', 'How do you speed up<br>decades of settlement?', 0, t + .3); s.ev(sink=s.cut(1) - .1, sunk=t + .15)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('Why so slow?', 'Water must get out', c - .3); t = s.say("Clay only settles as water squeezes out, | and in a thick layer, | that is a long way.", c - .15); s.ev(names=c - .1, flow=s.cut(0) + .5, long=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('The rule', 'Path squared', t + .4); t = s.say("Double the path, | and you wait four times longer.", t + .45); s.ev(rule=s.cut(0) - .1, dbl=s.cut(0) + .35, four=s.cut(1) + .35); s.heads[-1][3] = t + .35
    s.head('Step 1', 'Add shortcuts', t + .5); t = s.say("So engineers add shortcuts. | Thin plastic drains, | pushed in every meter or two.", t + .55); s.ev(rig=s.cut(0) - .1, d0=s.cut(0) + .7, pd=s.cut(1), more=s.cut(2) - .2); s.ev(done=s.E['more'] + 2.95); t = s.say("Now the water moves sideways, just a short way, | then straight up.", max(t + .4, s.E['done'] - .5)); s.ev(side=s.cut(0) + .3, short=s.cut(0) + 1.0, up=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Overload it', t + .4); t = s.say("Then comes a temporary hill of soil, | heavier than the future road.", t + .5); s.ev(load=s.cut(0) + .1); s.heads[-1][3] = t + .3
    s.head('The result', 'Months, not decades', t + .4); s.ev(chart=t + .3, run=t + .55); t = s.say("What took decades, | now takes months.", t + .6); s.ev(stop=t + .4); s.heads[-1][3] = t + .9
    s.head('Step 3', 'Remove and build', t + 1.0); t = s.say("When the settlement stops, | take the extra soil away, | and build the road.", t + 1.05); s.ev(plate=s.cut(0), off=s.cut(1), road=s.cut(2)); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.25); s.ev(end=c - .9); s.head('', 'Give the water<br>a way out', c - .3); t = s.say("Don't fight the water. | Give it a way out.", c - .3, False); s.end = t + 1.7
    s.sound('rumble', s.E['sink'], 1.6, .16); s.sound('drill', s.E['d0'], .8, -40); s.sound('drill', s.E['more'], 2.0, -42); s.sound('rumble', s.E['load'], 1.8, .18)
    for k in ('long', 'dbl', 'four', 'pd', 'short', 'plate', 'road'): s.sound('pop', s.E[k], 620, -30)


def S0(t): return .95 * ez(t, E['sink'], E['sunk'] - E['sink']) * (1 - ez(t, E['rew'], .8)) if t < E['rew'] + 1 else 0.
def S1(t): return 0. if t < E['load'] else 1.75 * (.16 * ez(t, E['load'] + .3, 1.6) + .84 * (1 - math.exp(-3.4 * c01((t - E['run']) / 2.4))) / (1 - math.exp(-3.4)) * (t > E['run']))
def dish(y): y = np.abs(np.asarray(y, float)); return 1 - sms(5.2, 10.4, y)
def hill(t):
    """Height of the fill above the original ground: road bank, surcharge, road bank."""
    if t < E['rew'] + 1: return HR * (1 - ez(t, E['rew'], .8))
    return HS * ez(t, E['load'], 1.7) - (HS - HR) * ez(t, E['off'], .9)
def drain(t, i): return 0. if t < E['d0'] else (ez(t, E['d0'], .9) if i == 0 else ez(t, E['more'] + PD * (i - 1), .32))
def rigy(t): u = (t - E['more'] + .22) / PD; k = 0 if u <= 0 else min(10., u); i = int(k); f = k - i; return DY[min(10, i)] + (DY[min(10, i + 1)] - DY[min(10, i)]) * ez(f, 0, .55)


def build():
    global sec, emb, ys, ey, drains, rig, mand, tabs, plates, dash, cars, green, specks, exc
    ys = np.unique(np.round(np.concatenate([np.arange(YL, YH, .4), [YH]]), 3)); n = len(ys); sec = Sec('ground', ys, crv(0.), [C['sand'], C['clay'], C['sand2']], [C['sand'], C['grass']], lambda x, y: np.where(np.abs(y) > 9.4, 1, 0), W=W, amp=.05, seed=5, flat=lambda y: np.clip(np.abs(y) - 9.4, 0, 1))
    ey = np.unique(np.round(np.concatenate([np.linspace(-9.2, 9.2, 60), [-3.4, 3.4]]), 3)); emb = Sec('bank', ey, [0 * ey + 1, 0 * ey], [C['fill']], [C['fill'], C['asph'], C['gravel']], None, W=W, amp=.05, seed=9, flat=lambda y: np.clip((np.abs(y) - 3.6) / .6, .15, 1), x0=.012); drains = []
    for y in DY: o = boxat('drain', (0, 0, -.5), (.05, .15, 1.), 'blue'); drains.append(o)
    b = B(); [b.box((-1.5 * k, y, .16), (.05, .16, .44), C['blue']) for k in range(1, 9) for y in DY]; tabs = b.build('tabs'); rig = PileRig(); rig.root.scale = (.52,) * 3; [show(c_, False) for c_ in (rig.k, rig.rot)]; mand = B().box((0, 0, -.5), (.12, .26, 1.), C['steel']).build('mandrel'); plates = []
    for x, y in ((-1.0, 0.), (-6.0, 2.2), (-6.0, -2.2)):
        b = B(); b.box((0, 0, .06), (.9, .9, .10), C['steel']); [b.cyl((0, 0, .1 + .55 * k), (0, 0, .1 + .55 * (k + 1)), .075, C['red'] if k % 2 else C['white'], 12) for k in range(10)]; o = b.build('plate'); o.location = (x, y, 0); plates.append(o)
    dash = [boxat('dash', (0, 0, .02), (1.4, .15, .03), 'line') for _ in range(5)] + [boxat('edge', (-W / 2, y, .02), (W, .13, .03), 'line') for y in (-3.0, 3.0)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#f7f7f4', True)]; exc = Excavator('exc', M['yellow'])
    for x, y, k, s_ in ((-1.6, -10.7, 'a', .62), (-5.6, -10.8, 'c', .56), (-9.6, -10.6, 'b', .62), (-12.2, -10.8, 'f', .6), (-3.6, -10.2, 's', .6), (-2.4, 10.7, 'b', .62), (-6.4, 10.8, 'a', .6), (-10.4, 10.6, 'c', .56), (-4.4, 10.3, 't', .6), (-.7, 10.4, 's', .6)): plant(k, x, y, 0, s_)
    specks = stones(46, YL + .3, YH - .3, -10.6, -1.0, lambda y, z: z > float(base(y)) + .4 and all(abs(y - q) > .3 for q in DY), C['clay2'], (.12, .34), .8); stones(16, YL + .3, YH - .3, -13.5, -11.4, lambda y, z: z < float(base(y)) - .3, None, (.12, .32), .8, 9)


def crv(s): d = -s * dish(ys); return [d * 0 if s == 0 else d, d - BL, base(ys), np.full(len(ys), ZB)]


def pose(t):
    s = S0(t) + S1(t); h = hill(t); hook = t < E['rew'] + 1; fin = 1 - ez(t, E['rew'], .5) if hook else ez(t, E['road'] - .1, .7); key = (round(s, 4), round(h, 4), round(fin, 3))
    if key != getattr(sec, 'key', None):
        sec.key = key; c = crv(s); wob = (.10 * np.sin(sec.X * 1.1) * s / .95) if hook else 0.; sec.set([np.zeros(len(ys))] + c[1:], dz=np.repeat((-s * dish(ys))[None], sec.nx, 0)); T = np.minimum(h, np.clip((9.1 - np.abs(ey)) / 1.55, 0, 9)) * (h > .02); b_ = -s * dish(ey); road = lambda x, y: np.where((np.abs(y) < 3.4) & (fin > .5), 1, 0)
        emb.set([np.maximum(T - (s if hook else 0) * dish(ey), b_ + .02) if h > .02 else b_ - .05, b_ - .06], topm=road); emb.d.set(emb.geo()); vis(emb.o, h > .03)
        for o, y, z in specks: o.location.z = z - s * float(dish(y)) * np.clip((z - ZC) / (0 - ZC), 0, 1)
    top = h - (S0(t) if hook else 0.)
    for i, o in enumerate(drains): g = drain(t, i); z0 = .22 - s * float(dish(DY[i])); vis(o, g > .01); o.scale.z = max(.01, (z0 - ZC - .1) * (g if t < E['done'] + .5 else 1)); o.location = (.02, DY[i], z0)
    q = ez(t, E['done'] - .35, .4) * (1 - ez(t, E['load'] + .05, .5)); vis(tabs, q > .02 and not hook); tabs.scale.z = max(.02, q)
    ko = inout(t, E['rig'], E['done'] + .4); on = ko > .02; show(rig.root, False)
    if on:
        y = rigy(t); [show(c_, True) for c_ in rig.root.children]; vis(rig.root.children[0], True); [show(c_, False) for c_ in (rig.k, rig.rot)]; rig.root.location = (-2.03, y, .02); rig.root.scale = (.44 * ko,) * 3; rig.root.rotation_euler.z = 0
    k = 0 if not on else (math.sin(math.pi * c01((t - E['d0']) / 1.5)) if t < E['more'] else math.sin(math.pi * ((max(0, t - E['more']) / PD) % 1)) * (t < E['done'])); mand.location = (.05, rigy(t) if on else 0, 3.7); vis(mand, ko > .85 and t < E['done'] + .2); mand.scale.z = 3.4 + (abs(ZC) + .1) * k
    for i, o in enumerate(plates): a = pop(t, E['load'] - .15 + .08 * i, .4) * (1 - ez(t, E['road'] - .3, .4)) if not hook else 0; kit.grow(o, a); o.location.z = .02 - s
    for k_, o in enumerate(dash): x, y = (-1.3 - 2.7 * k_, 0.) if k_ < 5 else (0, 0); o.location = (x, y, top + .012); vis(o, fin > .6)
    for o, x0, y, v, a in ((cars[0], -10.6, 1.5, 1.25, 0.), (cars[1], -3.6, -1.5, -1.25, math.pi)): u = t if hook else max(0, t - E['end']) + 1.; x = x0 + v * u; d = abs(x + W / 2) - (W / 2 - 2.8); o.location = (x, y, top + .03); o.rotation_euler.z = a; kit.grow(o, fin * (1 - c01(d / .7)))
    e = inout(t, E['off'] - .4, E['road'] + .15)
    if e > .02: digging(exc, -6.6, -1.4, hill(t) + .02, -.4, (t - E['off']) * .8, 1, e)
    else: show(exc.root, False)


def overlay(p):
    t = p.t; s = S0(t) + S1(t); r = np.random.default_rng(5)
    if E['sink'] < t < E['rew'] + .15:                                      # the years go by
        u = ez(t, E['sink'], E['sunk'] - E['sink']); n = [1, 5, 10, 15, 20, 25, 30][min(6, int(u * 6.99))]; p.tag(f'y{n}', (540, 505), fade(t, E['sink'], E['rew'] + .15, .2, .2)); q = p.S([-9.6, 9.6], [HR, HR], -.2)
    a = fade(t, E['names'], E['rig'] + .1, .35, .3); p.tag('clay', p.S(-8.3, -3.4)[0], a, E['names']); p.tag('sand', p.S(-8.9, -12.05)[0], a, E['names'] + .15)
    b = fade(t, E['names'], E['chart'] + 1.2, .4, 1.)                       # water in the clay
    if b > 0: [p.dot(p.S(y, z - s * float(dish(y)) * (1 + z / 11) + .06 * math.sin(t * 2 + k))[0], 5.5, BLUE, b * .85, 2) for k, (y, z) in enumerate(zip(r.uniform(-9.5, 9.5, 74), r.uniform(-10.6, -.9, 74)))]
    a = fade(t, E['flow'], E['rig'] + .1, .3, .3)
    if a > 0:
        g = eo(t, E['flow'], 1.0)
        for y0 in (-5.2, -1.7, 1.8, 5.3): p.arrow(*p.S([y0, y0], [-5.2, -5.2 + 4.3 * g]), BLUE, 16, a); p.arrow(*p.S([y0, y0], [-6.0, -6.0 - 4.5 * g]), BLUE, 16, a)
        c = fade(t, E['long'], E['rule']); q = p.S(8.3, [-.6, ZC + .1]); p.line(q, RED, 7, c, None, 4); [p.line([(x - 22, y), (x + 22, y)], RED, 7, c, None, 4) for x, y in q]; p.tag('long', p.S(6.9, -5.7)[0], c, E['long'])
    a = fade(t, E['rule'], E['rig'], .3, .25)                               # twice the path, four times the wait
    if a > 0:
        x0, y0 = 250, 395; p.card(x0, y0, 580, 262, a); p.tag('path', (x0 + 125, y0 + 34), a); p.tag('wait', (x0 + 395, y0 + 34), a)
        for k, (n1, n2, at) in enumerate(((1, 1, E['rule'] + .1), (2, 4, E['dbl']))):
            for j in range(n1): g = pop(t, at + .12 * j, .35); w = 62 * g; p.card(x0 + 125 - 35 * n1 + 70 * j + 35 - w / 2, y0 + 66 + 92 * k + 35 - w / 2, w, w, a, 12 * g, BLUE, 1.)
            for j in range(n2): g = pop(t, (at + .15 if k == 0 else E['four'] + .12 * j), .35); w = 62 * g; p.card(x0 + 395 - 35 * n2 + 70 * j + 35 - w / 2, y0 + 66 + 92 * k + 35 - w / 2, w, w, a, 12 * g, RED, 1.)
            p.arrow((x0 + 212, y0 + 101 + 92 * k), (x0 + 246, y0 + 101 + 92 * k), NAVY, 9, a * c01((t - at) / .3))
    p.label('pd', (.1, DY[0], -4.6), p.S(-3.6, -6.6)[0], fade(t, E['pd'], E['side'] - .1), E['pd'])
    a = fade(t, E['done'] - .5, E['side'] + .3); q = p.S([DY[8], DY[9]], [-3.2, -3.2]); p.arrow(q.mean(0), q[1], NAVY, 9, a); p.arrow(q.mean(0), q[0], NAVY, 9, a); p.tag('gap', p.S(5.2, -4.3)[0], a, E['done'] - .5)
    a = fade(t, E['side'], E['off'], .4, .4) * (1 - .75 * ez(t, E['stop'] - .4, .6))   # sideways to a drain, then up
    if a > 0:
        for i, y in enumerate(DY[:-1]):
            for j, z in enumerate((-2.6, -4.9, -7.2, -9.5)):
                for s_, yy in ((1, DY[i + 1]), (-1, y)): z_ = z - s * float(dish(y)) * (1 + z / 11); v = (t * 1.0 + .37 * i + .23 * j) % 1; m = y + .75; p.dot(p.S(m + s_ * .66 * v, z_)[0], 6, BLUE, a * min(1, v * 5, (1 - v) * 5), 2)
        c = a * fade(t, E['up'] - .1, 1e9); [p.flow(p.S([y, y], [ZC + .5, .1 - s * float(dish(y))], .14), 6, .5, 6.5, WH, c, False) for y in DY]
        if t < E['load']: [p.arrow(*p.S([y, y], [.35, .35 + 1.05 * eo(t, E['up'], .5)]), BLUE, 12, fade(t, E['up'], E['load'])) for y in DY[1::2]]
    p.tag('short', p.S(0, -5.9)[0], fade(t, E['short'], E['load']), E['short'])
    a = fade(t, E['load'] + .7, E['chart'] - .05); p.label('sur', (.1, -3.0, 2.6), p.S(-6.9, 4.6)[0], a, E['load'] + .7); a = fade(t, E['load'] + 1.0, E['off'], .3, .3); g = eo(t, E['load'] + 1.0, .5); [p.arrow(*p.S([y0, y0], [3.2 - s, 3.2 - s - 2.2 * g]), NAVY, 20, a) for y0 in (-2.6, 0, 2.6)]
    a = fade(t, E['chart'], E['off'] + .1, .3, .25)                         # settlement against time
    if a > 0:
        X0, Y0, w, h = 640, 408, 372, 226; p.card(566, 356, 484, 344, a); p.tag('axs', (594, 520), a, None, True); p.tag('axt', (966, 664), a); p.line([(X0, Y0 + h), (X0, Y0), (X0 + w, Y0)], NAVY, 5, a, None, 0); u = np.linspace(0, 1, 70); m = max(2, int(70 * c01((t - E['run']) / 2.4)))
        q1 = [(X0 + w * v, Y0 + h * .84 * (1 - math.exp(-7 * v))) for v in u][:m]; q2 = [(X0 + w * v, Y0 + h * .34 * v ** .6) for v in u][:m]; p.line(q2, (.45, .53, .60), 8, a, None, 0); p.line(q1, BLUE, 9, a, None, 0); p.tag('slow', (X0 + 262, Y0 + 104), fade(t, E['run'] + .9, E['off']), E['run'] + .9); p.tag('fast', (X0 + 196, Y0 + h * .84 + 32), fade(t, E['run'] + .5, E['off']), E['run'] + .5); p.check((X0 + w - 6, Y0 + h * .84), 20 * pop(t, E['stop'], .35), a * (t > E['stop']))
    a = fade(t, E['run'], E['off'], .3, .3)
    if a > 0: q = p.S([-10.0, -10.0], [0, -s]); p.line(p.S([-10.8, -4.6], [.02, .02]), WH, 5, a, (14, 11), 0)
    p.label('plate', (-1.0, 0, 4.7 - s), p.S(-5.6, 5.9)[0], fade(t, E['plate'], E['road'] - .1), E['plate'])
