"""Why does a slope fail when the lake goes down? Rapid drawdown: lost support, trapped pore water, slow lowering, rock drain."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '28_rapid_drawdown'; SEED = 28; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.6, -6.4; HC, YA, YB = 7.0, -4.6, 5.4; YC, ZC, RS = -.9, 7.34, 8.51; YT, YCR = -5.17, 7.6; LF, LO = 5.3, .95; NI = np.array([.573, -.819])
surf = lambda y: np.interp(y, [YL, YA, YB, YH], [0, 0, HC, HC + .25]) + .10 * np.sin(np.asarray(y) * 1.7) * sms(YA, YA + 1, y)
face = lambda z: YA + z / HC * (YB - YA)
LABELS = dict(lean=('Support', 'gr'), soak=('Water in every gap', 'blue'), gone=('Support gone', 'red'), stay=('Still full', 'blue'), push=('Pushes from inside', 'red'), slow=('Day by day', 'gr'), rip=('Rock layer', 'navy'), out=('Water gets out', 'blue'), px=('Time', 'a'), lk=("<span style='color:#1f7fc4'>Lake</span>", 'a'), inn=("<span style='color:#d9791a'>Slope</span>", 'a'))


def timeline(s):
    s.shot('A', (-6, 0, 1), 31, 33, 19); s.shot('B', (0, 0, 1.6), 22.4, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HC + 2 if y > 0 else 0, ZB)], 34, 960)
    t = s.say("They emptied the lake. | Then the hillside fell in.", .5); s.ev(d0=.55, go0=s.cut(1) + .45); t = max(t, s.E['go0'] + 1.4); s.head('', 'Why did the slope<br>fall into the lake?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('A full lake', 'It holds the slope up', c - .3); t = s.say("A full lake leans on the slope, | and helps to hold it up.", c - .1); s.ev(lean=s.cut(0) + .3); s.heads[-1][3] = t + .3
    s.head('Inside the slope', 'Water in every gap', t + .4); t = s.say("But water fills the slope too, | every gap between the grains.", t + .45); s.ev(soak=s.cut(0) + .2, gap=s.cut(1) - .2); s.heads[-1][3] = t + .3
    s.head('Too fast', 'Only the lake leaves', t + .4); t = s.say("Now the lake drops fast. | The support is gone, | but the water inside | has no time to leave.", t + .45); s.ev(drop=s.cut(0) + .3, gone=s.cut(1), stay=s.cut(2)); t = s.say("It pushes from within, | and the slope slides.", t + .4); s.ev(push=s.cut(0), go=s.cut(1) + .2); t = max(t, s.E['go'] + 1.5); s.heads[-1][3] = t + .2
    s.ev(back=t + .3); s.head('The rule', 'Slowly', t + .6); t = s.say("So lakes are lowered slowly, | a little every day, | and the slope drains with them.", t + 1.0); s.ev(slow=s.cut(0) + .2); t = max(t, s.E['slow'] + 3.6); s.heads[-1][3] = t + .3
    s.head('On the face', 'A layer of rock', t + .4); t = s.say("A layer of rock on the face | lets the water out, | and keeps the soil in.", t + .45); s.ev(rip=s.cut(0) - .1, out=s.cut(1) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'The water<br>left behind', c - .3); t = s.say("The danger isn't the water in the lake. | It's the water left behind.", c - .25, False); s.end = t + 1.7
    s.sound('water', s.E['d0'], 2.0, -34); s.sound('rumble', s.E['go0'], 2.2, .42, 10); s.sound('water', s.E['go0'] + .5, 1.6, -34); s.sound('water', s.E['drop'], 2.2, -34); s.sound('rumble', s.E['go'], 2.2, .40, 9); s.sound('water', s.E['go'] + .6, 1.6, -34); s.sound('water', s.E['slow'], 3.6, -42); s.sound('rumble', s.E['rip'] + .1, 1.2, .2); s.sound('water', s.E['out'], 2.6, -42)
    for k in ('lean', 'soak', 'gone', 'stay', 'push', 'slow', 'rip'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + 1.1
def lake(t): return LF - (LF - LO) * (ez(t, E['d0'], 1.7) * (1 - ez(t, E['rew'] + .1, .95)) if hk(t) else max(ez(t, E['drop'], 1.5) * (1 - ez(t, E['back'], .9)), ez(t, E['slow'], 3.5)))
def inner(t): return LF - .5 * ez(t, E['drop'] + .3, 4) * (1 - ez(t, E['back'], .7)) if t < E['slow'] else LF - (LF - LO - 1.15) * ez(t, E['slow'] + .15, 3.7)
def slide(t): return ei(t, E['go0'], 1.15) * (1 - ez(t, E['rew'], .8)) if hk(t) else ei(t, E['go'], 1.3) * (1 - ez(t, E['back'], .7))
def table(y, t): L, I = lake(t), inner(t); return np.minimum(surf(y) - .02, L + (I - L) * (1 - np.exp(-np.maximum(0, y - face(L)) / 2.2)))


def build():
    global slip, lk, hs, plants, rip, rocks, boat, cars, gst
    mt = [C['topsoil'], C['soil'], C['clay']]; tm = lambda x, y: np.where(y < face(LF) - .1, 2, np.where((y > 8.3) & (y < 11.0), 1, 0)); slip = Slip(grid(YL, YA, YB, YH, step=.35), surf, (YC, ZC, RS), YT, YCR, W, ZB, mt, [C['grass'], C['asph'], C['soil2']], tm); y = np.linspace(YL + .004, 4.4, 60); lk = Water('lake', y, surf(y) - .05, W, level=LF)
    hs = house('hs', 4.2, 3.4, 2.6, 'cream', 'roof'); slip.ride(hs, -5.6, 5.75); plants = []
    for x, y, k, s_ in ((-1.3, 4.6, 'a', .55), (-9.8, 5.0, 'f', .75), (-1.2, 7.1, 's', .8), (-11.4, 6.6, 'a', .6)): plants.append(slip.ride(plant(k, x, y, 0, s_), x, y))
    [plant(k, x, y, float(surf(y)), s_) for x, y, k, s_ in ((-12.0, 8.0, 'f', .7), (-6.6, 8.0, 's', .7))]
    N = [-.573 * .62, .819 * .62]; q = float(surf(3.2)); rip = extrude2('rip', [(YA - 1.1, -.03), (YA + .05, -.03), (0, float(surf(0)) - .04), (3.2, q - .04), (3.2 + N[0], q + N[1]), (N[0], float(surf(0)) + N[1]), (YA - .55, .44)], .04, -W + .02, 'gravel', 'rock'); rocks = pebbles(120, ((-W + .4, .16), (0, 1), (0, 0)), (.42, .85), 7, 'rock'); [o.__setitem__('u', o.location.y) for o in rocks]
    boat = sailboat(); boat.rotation_euler.z = math.pi / 2 - .25; cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; dashes(9.65, W, HC + .27)
    gst = stones(48, YL + .3, YH - .3, ZB + .4, HC - .8, lambda y, z: z < float(surf(y)) - .7 and abs(z + 2.6) > .3, None, (.14, .42), .9)


def pose(t):
    s = slide(t); th = -.17 * s; slip.turn(th); L = lake(t); lk.level(L)
    for o in [hs] + plants: o.rotation_euler.x = .05 * s
    k = 0. if hk(t) else ez(t, E['rip'], 1.3); vis(rip, k > .02); k = max(k, .02); rip.scale = (1, k, k); rip.location.y = (YA - 1.1) * (1 - k)
    for i, o in enumerate(rocks): u = o['u']; y = mix(YA - .6, 2.9, u); a = c01((k * 1.15 - u) / .12) if k > .03 else 0.; o.location.y = y; o.location.z = float(surf(max(y, YA))) + .44 + 2.2 * (1 - a) ** 2; kit.grow(o, o['s'] * a)
    boat.location = (-4.6, -2.7 + .08 * math.sin(t * 1.1), L - .12 + .04 * math.sin(t * 2.1)); boat.rotation_euler.x = .03 * math.sin(t * 1.7); kit.grow(boat, .82)
    for o, x0, v, y in ((cars[0], -10., 1.8, 10.3), (cars[1], -2.6, -1.7, 9.0)): u = (x0 + v * t + W) % W - W; drive(o, u, y, HC + .26, W, 0 if v > 0 else math.pi, 1., 2.4)
    for o, y, z in gst: q = slip.pt(y, z) if s > 1e-3 and slip.inside(y, z) else (y, z); o.location = (0, q[0], q[1])


def overlay(p):
    t = p.t; s = slide(t); th = -.17 * s; c_, s_ = math.cos(th), math.sin(th); y = np.linspace(YL + .05, YH, 90); f = max(fade(t, E['soak'], E['go'] + .3, .7, .4), fade(t, E['back'] + .5, E['end'] + .6, .6, .5)); z = table(y, t); L = lake(t)
    p.water(y, z, f * .95, 8.5, ZB + .3, None, wave=0., ln=False); v = np.linspace(face(L), YH, 60); f > .01 and p.water(v, table(v, t), f, .02, ZB, 48, wave=0.)
    a = np.linspace(YT, YCR, 70); f = fade(t, E['go0'], E['rew'] + .2) * .9 + fade(t, E['go'] - .5, E['back'] + .1, .4, .3); arc = ZC - np.sqrt(np.maximum(RS ** 2 - (a - YC) ** 2, 0)); f > 0 and p.glow(p.S(a, arc), RED, 7, min(1, f))
    f = fade(t, E['lean'], E['stay'] + .4, .4, .3)                              # the lake pushes against the face, less and less as it drops
    for i, z0 in enumerate((.75, 1.9, 3.05, 4.2)):
        h = L - z0
        if h > .2: q = np.array([face(z0), z0]); r = q - NI * (.55 + .5 * h) * eo(t, E['lean'] + .12 * i, .6); u = p.S([r[0], q[0] - NI[0] * .12], [r[1], q[1] - NI[1] * .12]); p.arrow(u[0], u[1], BLUE, 17, f * c01((h - .2) / .4))
    p.tg('lean', (-8.2, 2.6), E['lean'] + .3, E['drop'] + .3); p.tg('soak', (6.5, 3.7), E['soak'] + .4, E['drop'] + .2); f = fade(t, E['gap'], E['drop'] + .1, .3, .3); lens(p, (850, 1216), 128, f, .35, 0, at=p.S(3.4, 2.4)[0], water=1.)
    p.tg('gone', (-7.4, 3.3), E['gone'], E['go'] + .1); p.tg('stay', (7.4, 3.2), E['stay'], E['go'] + .1); f = fade(t, E['push'], E['go'] + .7, .3, .4)
    for i, z0 in enumerate((1.3, 2.6, 3.9)): q = np.array([face(z0), z0]); r = q + NI * 2.3; u = p.S([r[0], q[0] - NI[0] * .55], [r[1], q[1] - NI[1] * .55]); p.arrow(u[0], mix(u[0], u[1], eo(t, E['push'] + .1 * i, .5)), RED, 20, f)
    p.lab('push', (.1, face(1.3) + NI[0] * 1.5, 1.3 + NI[1] * 1.5), (4.6, -2.0), E['push'] + .1, E['go'] + .3)
    for e in ('go0', 'go'): p.dust(E[e] + .5, [(-.4 - 1.2 * j, -5.8 + .5 * (j % 3), .9) for j in range(9)], 1.4, 1.6, 4, 60, (.86, .94, .98)); p.dust(E[e] + .2, [(-.4 - 1.4 * j, YCR - .1, HC - .3) for j in range(6)], 1.4, 1.0, 7, 48)
    f = max(fade(t, E['drop'] - .3, E['back'], .35, .3), fade(t, E['back'] + .5, E['end'], .35, .3))      # lake level against water level in the slope
    if f > 0:
        g = p.plot(54, 440, 372, 300, f, 'px'); a, b = (E['drop'] - .2, E['go'] + .4) if t < E['back'] + .3 else (E['slow'] - .2, E['slow'] + 4.2); q = np.linspace(a, max(a + .05, min(t, b)), 40); u = (q - a) / (b - a); A = g(u, [(lake(k) - .3) / 5.4 for k in q]); D = g(u, [(inner(k) - .3) / 5.4 + .02 for k in q]); p.poly(np.vstack([A, D[::-1]]), RED if t < E['back'] + .3 else GR, .28, None, 4, f); p.line(A, BLUE, 8, f, None, 0); p.line(D, OR, 8, f, None, 0); p.tag('lk', (238, 610) if t < E['back'] + .3 else (176, 645), f); p.tag('inn', (128 + 226, 472), f)
    p.tg('slow', (-7.6, 3.0), E['slow'] + .3, E['rip']); p.lab('rip', (.2, -1.6, 2.5), (-6.6, 3.7), E['rip'] + .6, E['end']); f = fade(t, E['out'], E['end'] + .4, .4, .4)
    for i, (y0, z0, y1, z1) in enumerate(((5.0, 1.4, -2.6, 1.25), (4.2, .5, -3.1, .75), (3.0, -.5, -3.6, .35))): p.stream(p.S([y0, mix(y0, y1, .5), y1, y1 - 1.1], [z0, mix(z0, z1, .4), z1, z1 - .15]), 5, .30, 44, 6, (.86, .96, 1.), f, .3 * i)
    p.lab('out', (.2, -3.2, .9), (-7.2, -1.6), E['out'] + .2, E['end'])
