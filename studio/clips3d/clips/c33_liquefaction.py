"""Why do buildings sink in an earthquake? Liquefaction: grain contacts, pore water takes the load, sinking and floating, sand boils, cures."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '33_liquefaction'; SEED = 33; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.6, 12.6, -9.6; CR, SB = -1.0, -7.1; BY, MY, TY = -5.6, 2.6, 7.9; PB = (-7.2, -5.6, -4.0); GD = (5.4, 6.5, 9.4, 10.5)
LABELS = dict(sand=('Loose, wet sand', 'or'), hard=('Solid ground', 'navy'), load=('Grain to grain', 'or'), wat=('Water in the way', 'blue'), liq=('Like a liquid', 'red'), sink=('Heavy: sinks', 'red'), flt=('Light: floats', 'blue'), boil=('Sand and water', 'red'), pack=('Packed tight', 'gr'), way=('A way out for water', 'blue'), pile=('Deep piles', 'navy'))
QK = ('q1', 'q2', 'q3', 'q4')


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 19); s.shot('B', (0, 0, -1.6), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (6.5 if y < 0 else 2, ZB)], 34, 990)
    t = s.say("The building didn't break. | The ground under it turned to liquid.", .5); s.ev(q1=.55); t = max(t, 3.9); s.head('', 'Why do buildings sink<br>in an earthquake?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Before', 'Grains carry the load', c - .3); t = s.say("Wet, loose sand is grains and water. | The grains touch, | and pass the load down, grain to grain.", c - .1); s.ev(lens=s.cut(0) + .3, load=s.cut(2) - .2); s.heads[-1][3] = t + .3
    s.head('Shaking', 'Water is in the way', t + .4); t = s.say("Then the ground shakes. | The grains try to pack closer, | but water is in the way.", t + .45); s.ev(q2=s.cut(0) + .5, wat=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('For a moment', 'Sand becomes liquid', t + .4); t = s.say("For a moment, the water carries everything. | The grains float, | and the sand behaves like a thick liquid.", t + .45); s.ev(flo=s.cut(1) - .2, liq=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('What happens', 'Heavy sinks, light floats', t + .4); t = s.say("Heavy things sink. | Light things, like buried tanks and pipes, | float up. | Sand and water burst out of the ground.", t + .45); s.ev(q3=s.cut(0) - .2, sink=s.cut(0), up=s.cut(1) + .3, boil=s.cut(3)); t = max(t, s.E['boil'] + 2.0); s.heads[-1][3] = t + .3
    s.ev(clean=t + .3); s.head('The cure', 'Before the building', t + .7); t = s.say("You can prevent it. | Pack the sand tight, | give the water a way out, | or stand on solid ground below.", t + 1.0); s.ev(pack=s.cut(1) - .1, way=s.cut(2) - .1, pile=s.cut(3) - .1); s.heads[-1][3] = t + .6
    c = s.move('A', t + .6, 1.2); s.ev(end=c - .9, q4=c); s.head('', 'Check what<br>you stand on', c - .3); t = s.say("The building was strong. | The ground wasn't.", c - .1, False); s.end = t + 1.8
    for q, n in (('q1', 3), ('q2', 4), ('q3', 4), ('q4', 2)):
        for k in range(n): s.sound('rumble', s.E[q] + .8 * k, 1.5, .34 if q != 'q4' else .26, 8 if q != 'q4' else 6)
    s.sound('water', s.E['boil'], 2.6, -34); s.sound('drill', s.E['pack'], 1.4, -44); s.sound('water', s.E['way'], 1.8, -42); s.sound('drill', s.E['pile'], 1.2, -44)
    for k in ('lens', 'load', 'wat', 'liq', 'sink', 'up', 'boil', 'pack', 'way', 'pile'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + 1.
def back(t): return 1 - (ez(t, E['rew'], .8) if hk(t) else ez(t, E['clean'], .8))
def sink(t): return (ez(t, E['q1'] + .3, 2.5) if hk(t) else .16 * ez(t, E['q2'], 3) + .84 * ez(t, E['sink'], 2.4)) * back(t)
def rise(t): return (ez(t, E['q1'] + .5, 2.4) if hk(t) else ez(t, E['up'], 2.2)) * back(t)
def quake(t): return max(fade(t, E[k], E[k] + d, .15, .6) for k, d in (('q1', 2.6), ('q2', 3.4), ('q3', 3.4), ('q4', 1.8)))


def build():
    global sec, bld, tank, mh, car, lamps, cones, piles, gd, gst, plants
    ys = grid(YL, YH, step=.4); mt = [C['topsoil'], C['soil'], C['sand'], C['rock']]; tm = lambda x, y: np.where((y > .9) & (y < 4.3), 1, np.where(((y > .3) & (y < .9)) | ((y > 4.3) & (y < 4.9)), 2, 0)); n = len(ys); sec = Sec('ground', ys, [np.zeros(n), np.full(n, -.28), np.full(n, CR), SB + .16 * np.sin(ys * .6), np.full(n, ZB)], mt, [C['grass'], C['asph'], C['pav']], tm, W=W, amp=0., seed=5, step=.7); dashes(MY, W, .02, 4, 2.8, -2.6)
    bld = tower('bld', 4.4, 4.2, 6.6, 'terra', 4, 3, 3, shop=True); n2 = tower('n2', 3.8, 2.6, 3.6, 'sky', 2, 2, 2, hut=False); n2.location = (-10.2, -9.9, 0); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-2.2, -10.2, 'a', .62), (-1.0, -8.9, 's', .7), (-9.6, 6.6, 'a', .66), (-11.2, 10.2, 'f', .7), (-7.0, 10.4, 'a', .55), (-10.6, -3.0, 'f', .6))]
    b = B(); b.cyl((.05, 0, 0), (-4.4, 0, 0), 1.05, C['steel'], 40); b.cyl((.09, 0, 0), (.04, 0, 0), .88, C['white'], 40); b.cyl((-1.2, 0, .9), (-1.2, 0, 1.5), .22, C['steel'], 16); [b.cyl((x, 0, 0), (x - .1, 0, 0), 1.09, C['navy'], 40) for x in (-.5, -2.2, -3.9)]; tank = b.build('tank'); b = B(); b.cyl((-.62, 0, -2.6), (-.62, 0, 0), .60, C['conc2'], 28); b.cyl((-.62, 0, -.02), (-.62, 0, .06), .46, C['steel'], 24); mh = b.build('mh'); car = toycar('car', '#e8452f'); lamps = [lamp(-1.0, .55, 0, 1)]
    cones = []
    for i, (x, y, r) in enumerate(((-.9, -1.2, .85), (-2.4, 5.3, .7), (-4.8, 9.6, .9), (-6.4, -1.8, .8))): b = B(); b.cyl((0, 0, -.02), (0, 0, .42 * r / .8), r, C['sand2'], 24, .12); o = b.build(f'co{i}'); o.location = (x, y, 0); cones.append(o)
    piles = [halfcyl(f'pl{i}', .30, 'conc', 20) for i in range(3)]; gd = [halfcyl(f'gd{i}', .30, 'stone', 20) for i in range(len(GD))]
    gst = stones(30, YL + .3, YH - .3, ZB + .4, SB - .5, lambda y, z: True, None, (.18, .5), .9)


def pose(t):
    s, r = sink(t), rise(t); q = quake(t); sh = .05 * q * math.sin(t * 38); bld.location = (-3.0, BY + sh * 1.4 + .25 * s, -1.25 * s); bld.rotation_euler.x = -.155 * s + .012 * q * math.sin(t * 31)
    tank.location = (.0, TY, -2.75 + 2.35 * r); tank.rotation_euler.x = .10 * r; tank.rotation_euler.y = -.03 * r; mh.location = (0, MY, .02 + .95 * r); mh.rotation_euler.x = .07 * r
    car.location = (-4.6, 1.75 + sh, .02 - .42 * s); car.rotation_euler = (.07 * s, .10 * s, 0); u = sink(t)
    for o in lamps: o.rotation_euler.x = .16 * s + .02 * q * math.sin(t * 27); o.location.z = -.3 * s
    for i, o in enumerate(cones): kit.grow(o, (ez(t, E['q1'] + 1.2 + .2 * i, 1.4) if hk(t) else ez(t, E['boil'] + .15 * i, 1.6)) * back(t))
    k = ez(t, E['pile'], 1.1)
    for i, o in enumerate(piles): o.location.x = .03; o.location.y = PB[i]; zspan(o, mix(-.02, SB - 1.5, k), -.02, k > .02)
    for i, o in enumerate(gd): k = ez(t, E['way'] + .12 * i, .9); o.location.x = .03; o.location.y = GD[i]; zspan(o, mix(0, SB + .2, k), .015, k > .02)


def overlay(p):
    t = p.t; q = quake(t); f = 0. if hk(t) else fade(t, E['lens'] - .1, E['load'] + .8, .4, .4); y0, y1 = YL, YH; p.poly(p.S([y0, y1, y1, y0], [CR, CR, SB, SB]), OR, .22, None, 5, f); p.tg('sand', (-7.4, -6.2), E['lens'], E['q2']); p.tg('hard', (-7.4, -8.5), E['lens'] + .3, E['q2'])
    f = max(fade(t, E['q1'] + .3, E['rew'] + .2, .6, .4), fade(t, E['flo'], E['clean'] + .3, .6, .5))      # the sand moves like a liquid
    if f > 0:
        y = np.linspace(YL, YH, 90); p.poly(p.S([y0, y1, y1, y0], [CR, CR, SB, SB], .04), (.16, .50, .84), .34, None, 5, f)
        for k in range(5): z = CR - .8 - 1.15 * k; p.line(p.S(y, z + .20 * np.sin(y * 1.1 + t * 2.6 + k * 1.3) + .08 * np.sin(y * 2.7 - t * 3.5)), (.80, .92, 1.), 5, f * .75, None, 0)
    p.line(p.S([y0, y1], [CR - .1, CR - .1]), BLUE, 5, fade(t, E['lens'], E['end'], .4, .4), None, 3)
    f = fade(t, E['lens'], E['sink'] - .3, .35, .3); xy, R_ = (822, 596), 178                            # the grains, up close
    if f > 0: fl_ = ez(t, E['flo'], .8); d = .12 * ez(t, E['q2'], .8); at = p.S(4.6, -4.0)[0]; lens(p, xy, R_, f, d * (1 - fl_), quake(t) * .9, at=at, water=.45 + .55 * ez(t, E['wat'], .7), spread=fl_ * 1.5, n=7); chains(p, xy, R_, f * fade(t, E['load'], E['wat'] + .1, .4, .5), 0, 7)
    f = fade(t, E['load'], E['wat'] + .1); [p.arrow((xy[0] + d, xy[1] - R_ - 74), (xy[0] + d, xy[1] - R_ - 16), OR, 16, f) for d in (-62, 0, 62)]; p.tag('load', (xy[0], xy[1] + R_ + 42), f, E['load'] + .2); f = fade(t, E['wat'], E['flo'] + .1); p.tag('wat', (xy[0], xy[1] + R_ + 42), f, E['wat']); f = fade(t, E['liq'], E['sink'] - .2); p.tag('liq', (xy[0], xy[1] + R_ + 42), f, E['liq'])
    f = fade(t, E['wat'] + .2, E['sink'] - .2)
    for i in range(6): a = i * 1.047 + .3; v = np.array([math.cos(a), math.sin(a)]); p.arrow(np.array(xy) + v * R_ * .28, np.array(xy) + v * R_ * (.62 + .06 * math.sin(t * 6)), BLUE, 13, f)
    if not hk(t): p.ar((BY, 9.4), (BY + .3, 7.2), E['sink'] + .1, E['clean'], RED, 26); p.tg('sink', (BY + 4.4, 7.4), E['sink'] + .2, E['clean']); p.ar((TY, 1.9), (TY, 4.1), E['up'] + .3, E['clean'], BLUE, 26); p.ar((MY, 2.2), (MY, 4.1), E['up'] + .3, E['clean'], BLUE, 26); p.tg('flt', (5.4, 5.2), E['up'] + .4, E['clean'])
    f = max(fade(t, E['q1'] + 1.2, E['rew'] + .1, .4, .3), fade(t, E['boil'], E['clean'] + .1, .3, .4)); r = np.random.default_rng(4)
    if f > 0:
        for x, y, k in ((-.9, -1.2, 1.), (-2.4, 5.3, .85), (-4.8, 9.6, .9), (-6.4, -1.8, .8)):
            for i in range(20): v = (t * 1.0 + r.uniform()) % 1; a, h = r.uniform(-1, 1), r.uniform(.6, 1.1); p.dot(p.px([(x, y + a * 1.1 * v * k, .4 + h * 4 * v * (1 - v) * 1.7 * k)])[0], r.uniform(4.5, 8.5), ((.30, .60, .88), (.80, .62, .34))[i % 2], f * min(1, v * 8, (1 - v) * 5), 2)
    p.lab('boil', (.1, -1.2, .15), (-1.2, -2.7), E['boil'] + .3, E['clean'])
    f = fade(t, E['pack'], 1e9, .5) * (1 - .0 * ez(t, E['end'], .4)); k = eo(t, E['pack'], 1.2)           # cure 1: dense sand
    if f > 0:
        a, b = -2.2, 4.7; p.poly(p.S([a, b, b, a], [CR - .02, CR - .02, SB, SB], .05), (.70, .48, .20), .42 * k, (.55, .38, .16), 4, f); r = np.random.default_rng(7)
        for i in range(17):
            for j in range(15): y, z = a + .30 + .40 * i + .20 * (j % 2), CR - .30 - .395 * j; y < b - .2 and c01(k * 1.6 - .6 * j / 15) > .5 and p.dot(p.S(y, z, .06)[0], 5.2 * p.z * (1 if t < E['end'] else .82), (.98, .88, .62), f * .85, 0)
    p.lab('pack', (.1, 1.2, -6.5), (1.4, -8.6), E['pack'] + .4, E['end']); p.lab('way', (.1, GD[1], -.6), (6.6, 6.2), E['way'] + .5, E['end']); f = fade(t, E['way'] + .5, E['end'] + 3.2, .4, .4); [p.stream(p.S([g, g], [SB + .6, .4], .4), 4, .55, 48, 7, (.18, .55, .90), f, .3 * i) for i, g in enumerate(GD)]
    p.lab('pile', (.1, PB[1], -7.9), (-7.6, -8.9), E['pile'] + .6, E['end'])
