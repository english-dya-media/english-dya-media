"""How do you watch a mountain that moves? Satellite radar, robotic total station, tube through the slip, pore pressure, acceleration."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '30_slope_monitoring'; SEED = 30; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (300, 372)
YL, YH, W, ZB = -11.6, 11.6, 12.6, -6.4; HC = 7.0; YC, ZC, RS = .9, 7.34, 8.51; YT, YCR = 5.17, -7.6; Y0, YP = -1.4, 2.0; MIR = ((-1.0, -4.0), (-3.4, -1.9), (-1.2, .2), (-4.6, 1.5), (-1.6, 3.0)); TS = (-1.6, 10.1)
surf = lambda y: np.interp(y, [YL, -5.4, 4.6, YH], [HC + .25, HC, 0, 0]) + .10 * np.sin(np.asarray(y) * 1.7) * (1 - sms(3.6, 4.6, y))
arc = lambda y: ZC - np.sqrt(np.maximum(RS ** 2 - (np.asarray(y, float) - YC) ** 2, 0))
def rot(y, z, th): c, s = math.cos(th), math.sin(th); return YC + (np.asarray(y) - YC) * c - (np.asarray(z) - ZC) * s, ZC + (np.asarray(y) - YC) * s + (np.asarray(z) - ZC) * c
LABELS = dict(mm=('A few mm a month', 'red'), sat=('Radar satellite', 'navy'), mov=('Moving', 'red'), sta=('Stable', 'gr'), rob=('Robot', 'navy'), mir=('Mirrors', ''), tube=('Tube', 'navy'), kink=('It bends here', 'red'), pz=('Water pressure', 'blue'), st=('Steady', 'gr'), up=('Speeding up', 'red'), px=('Time', 'a'), py=('Movement', 'a'), close=('Road closed', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, 1), 31, 33, 19); s.shot('B', (0, 0, 1.8), 22.4, 13, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HC + 2 if y < 0 else 0, ZB)], 34, 960)
    t = s.say("This mountain moves a few millimeters a month. | Nobody can see it.", .5); s.ev(mm=1.1); t = max(t, 4.0); s.head('', 'How do you watch<br>a moving mountain?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('From space', 'Radar pictures', c - .3); t = s.say("Satellites can. | They compare radar pictures, month after month, | and find the ground that moved.", c - .1); s.ev(sat=c - .3, map=s.cut(2) - .1); s.heads[-1][3] = t + .5
    s.head('On the slope', 'A robot and mirrors', t + .6); t = s.say("On site, a robot measures mirrors on the slope, | day and night, | to the millimeter.", t + .65); s.ev(rob=s.cut(0), mir=s.cut(0) + .7); s.heads[-1][3] = t + .4
    s.head('Underground', 'How deep does it go?', t + .5); t = s.say("But how deep does it go? | A tube through the slope has the answer. | It bends exactly where the ground slides.", t + .55); s.ev(tube=s.cut(1) - .2, bend=s.cut(2) - .1); t = max(t, s.E['bend'] + 2.2); s.heads[-1][3] = t + .3
    s.head('Water', 'After heavy rain', t + .4); t = s.say("Another sensor watches the water. | After heavy rain, many slopes speed up.", t + .45); s.ev(pz=s.cut(0) + .1, rain=s.cut(1) - .2); s.heads[-1][3] = t + .4
    s.head('The big question', 'How fast?', t + .5); t = s.say("So don't just ask how far it moved. | Ask how fast. | Is it steady, | or speeding up?", t + .55); s.ev(plot=s.cut(1) - .2, steady=s.cut(2) - .1, up=s.cut(3) - .1); t = s.say("When the curve bends up, | the road closes, | before the slope comes down.", t + .45); s.ev(close=s.cut(1) - .2, slide=s.cut(2) + .5); t = max(t, s.E['slide'] + 1.5); s.heads[-1][3] = t + .3
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9); s.head('', 'Watch<br>the speed', c - .3); t = s.say("Steady gives you time. | Speeding up gives you a warning.", c - .25, False); s.end = t + 1.7
    s.sound('rumble', .9, 2.4, .16); s.sound('drill', s.E['tube'] + .1, 1.5, -44); s.sound('rain', s.E['rain'], 4.5); s.sound('rumble', s.E['slide'], 2.2, .42, 10); s.sound('rumble', s.E['bend'], 1.4, .16)
    for k in ('mm', 'sat', 'map', 'mir', 'bend', 'pz', 'steady', 'up', 'close'): s.sound('pop', s.E[k], 620, -30)
    for k in range(3): s.sound('pop', s.E['close'] + .35 + .35 * k, 980, -28)


def turn(t): return .014 * ez(t, .8, 3.2) + .010 * ez(t, E['sat'], 8) + .048 * ez(t, E['bend'], 1.7) + .012 * ez(t, E['rain'], 4) + .030 * ei(t, E['up'], 3.6) + .10 * ei(t, E['slide'], 1.25)
def th0(): return turn(E['tube'] + .5)
def wt(y, t): return np.minimum(surf(y) - .12, np.interp(y, [YL, -5, 0, 4.6, YH], [2.9, 2.2, .3, -.9, -1.0]) + 1.25 * ez(t, E['rain'] + .2, 2.2) * np.interp(y, [YL, 0, 4.6, YH], [1, 1, .55, .5]))
def satpos(t):
    for k in (0, 1):
        u = (t - E['sat'] - 1.95 * k) / 1.75
        if 0 < u < 1: return k, -14.8 + 29.6 * u
    return None


def build():
    global slip, rides, ts, mirs, sat, tb, pzr, cars, barr, gst, siren, hs
    mt = [C['topsoil'], C['soil'], C['clay']]; tm = lambda x, y: np.where((y > 5.9) & (y < 8.3), 1, np.where((fbm(x * .8, y * .8, 2, 6) > .36) & (y < 4) & (y > -5), 2, 0)); slip = Slip(grid(YL, -5.4, 4.6, YH, step=.35), surf, (YC, ZC, RS), YCR, YT, W, ZB, mt, [C['grass'], C['asph'], C['rock']], tm)
    rides = [slip.ride(plant(k, x, y, 0, s_), x, y) for x, y, k, s_ in ((-2.2, -6.4, 'f', .62), (-6.2, -5.9, 'f', .72), (-10.4, -6.6, 'f', .66), (-8.6, -3.4, 'f', .7), (-6.6, -.6, 's', .9), (-10.8, .4, 'f', .62), (-8.4, 2.6, 'b', .6), (-6.0, 3.6, 's', .8))]; [plant(k, x, y, float(surf(y)), s_) for x, y, k, s_ in ((-3.6, -9.6, 'f', .72), (-8.4, -9.8, 'f', .66), (-1.2, -8.9, 's', .8), (-11.6, -10.4, 'a', .55), (-11.4, 10.6, 'a', .62), (-3.4, 10.9, 'b', .4))]
    mirs = []
    for i, (x, y) in enumerate(MIR): b = B(); b.cyl((0, 0, -.1), (0, 0, 1.05), .05, C['rail'], 8); b.cyl((0, -.05, 1.25), (0, .12, 1.2), .24, C['navy'], 18); b.cyl((0, .11, 1.2), (0, .15, 1.19), .17, C['blue'], 18); mirs.append(slip.ride(b.build(f'mi{i}'), x, y))
    b = B(); [b.cyl((.62 * math.cos(q), .62 * math.sin(q), 0), (0, 0, 1.45), .05, C['yellow'], 8) for q in (.4, 2.5, 4.6)]; b.cyl((0, 0, 1.45), (0, 0, 1.56), .22, C['navy'], 16); b.box((0, 0, 1.86), (.34, .40, .62), C['blue']); b.cyl((0, -.36, 1.92), (0, .22, 1.92), .14, C['navy'], 16); ts = b.build('ts', None, .02)
    b = B(); b.box((0, 0, 0), (.9, 1.0, 1.0), C['yellow']); [b.box((0, s_ * 1.75, .08), (.06, 2.1, .85), C['blue']) for s_ in (-1, 1)]; [b.box((.04, s_ * (1.05 + .7 * k), .08), (.03, .05, .85), C['white']) for s_ in (-1, 1) for k in range(3)]; b.cyl((0, 0, -.55), (0, 0, -.8), .5, C['white'], 24, .16); b.cyl((0, 0, -.5), (0, 0, -.6), .1, C['navy'], 10); sat = b.build('sat', None, .02)
    tb = [rod(f'tb{i}', .15, C['yellow'], 16) for i in range(3)]; pzr = [rod('pz1', .07, C['navy'], 10), rod('pz2', .17, C['blue'], 14)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; dashes(7.1, W, .02); hs = house('hs', 3.8, 2.8, 2.4, 'cream', 'roof'); hs.location = (-7.4, 10.0, -.02); hs.rotation_euler.z = math.pi
    barr = []
    for x in (-.9, -11.6): b = B(); b.box((x, 5.65, .55), (.26, .26, 1.1), C['navy']); b.build('bp'); b = B(); [b.box((0, .3 + .5 * k, 0), (.09, .5, .20), C['red' if k % 2 else 'white']) for k in range(6)]; o = b.build('ba'); o.location = (x, 5.65, 1.0); barr.append(o)
    gst = stones(48, YL + .3, YH - .3, ZB + .4, HC - .8, lambda y, z: z < float(surf(y)) - .7 and abs(z + 2.6) > .3 and abs(y - Y0) > .5 and abs(y - YP) > .45, None, (.14, .42), .9)


def pose(t):
    th = turn(t); slip.turn(th); [o.__setattr__('rotation_euler', (-.4 * th, 0, o.rotation_euler.z)) for o in rides]
    kit.grow(ts, pop(t, E['rob'], .5)); ts.location = (TS[0], TS[1], 0); [kit.grow(o, pop(t, E['mir'] + .10 * i, .4)) for i, o in enumerate(mirs)]
    q = satpos(t); vis(sat, q is not None); q and sat.location.__setitem__(slice(0, 3), (-1.2, q[1], 11.0)); sat.rotation_euler.x = .12
    d = ez(t, E['tube'], 1.3); dth = th - th0(); zs = float(arc(Y0)); zt = float(surf(Y0)) + .4; zb = mix(zt, -5.3, d); a = rot(Y0, zt, dth); m = rot(Y0, max(zb, zs + .35), dth); bar(tb[0], (.05, float(m[0]), float(m[1])), (.05, float(a[0]), float(a[1])), d > .02); lo = zb < zs - .36; bar(tb[2], (.05, Y0, zb), (.05, Y0, zs - .35), lo); bar(tb[1], (.05, Y0, max(zb, zs - .36)), (.05, float(m[0]), float(m[1]) + .01), zb < zs + .34)
    d = ez(t, E['pz'], .9); z1 = float(surf(YP)) + .25; z0 = mix(z1, -.55, d); P = [slip.pt(YP, z) for z in (z1, z0, z0 - .55)]; bar(pzr[0], (.05, *P[1]), (.05, *P[0]), d > .02); bar(pzr[1], (.06, *P[2]), (.06, *P[1]), d > .9)
    cl = ez(t, E['close'], .7); [setattr(o, 'rotation_euler', (R(88) * (1 - cl), 0, 0)) for o in barr]
    for o, x0, v, y in ((cars[0], -10., 1.9, 7.65), (cars[1], -2.6, -1.8, 6.5)): u = (x0 + v * t + W) % W - W; drive(o, u, y, .02, W, 0 if v > 0 else math.pi, 1 - ez(t, E['close'] - .5, .5), 2.4)
    for o, y, z in gst: q = slip.pt(y, z) if slip.inside(y, z) else (y, z); o.location = (0, float(q[0]), float(q[1]))


def overlay(p):
    t = p.t; th = turn(t); an = np.linspace(-.78, -.18, 24); f = fade(t, E['mm'], E['sat'] - .1, .4, .3); q = p.px(np.stack([np.full(24, -2.), YC + (RS - 1.) * np.sin(an) * 1.0, np.interp(YC + (RS - 1.) * np.sin(an), np.linspace(YL, YH, 200), surf(np.linspace(YL, YH, 200))) + 1.0], -1)); p.curve(q[:max(3, int(24 * eo(t, E['mm'], 1.0)))], RED, 20, f); p.tag('mm', p.px([(-2, 5.4, 9.0)])[0], f, E['mm'] + .2)
    s = satpos(t)
    if s:                                                                      # radar beam under the satellite
        k, y = s; f = c01((11.6 - abs(y)) / 1.5); A = p.px([(-1.2, y, 10.0)])[0]; g = [p.px([(-1.2, np.clip(y + d, YL, YH), float(surf(np.clip(y + d, YL, YH))))])[0] for d in (-1.5, 1.5)]; p.poly([A, *g], (BLUE, OR)[k], .30, None, 4, f)
        for i in range(4): v = ((t * 1.3 + i / 4) % 1); p.line([mix(A, g[0], v), mix(A, g[1], v)], (BLUE, OR)[k], 5, f * (1 - v * .5), None, 0)
        p.tag('sat', p.px([(-1.2, np.clip(y, -7.4, 7.4), 12.35)])[0], f * fade(t, E['sat'], E['map'] + 1.5), None)
    f = fade(t, E['map'], E['rob'] + .6, .3, .4)
    if f > 0:
        r = np.random.default_rng(5); n = 0
        for y in np.linspace(-10.9, 11.1, 23):
            for x in np.arange(-.7, -9.5, -1.7): n += 1; yy, xx = y + r.uniform(-.3, .3), x + r.uniform(-.5, .3); k = c01((t - E['map'] - .02 * n * .35) / .25); m = min(yy - YCR, YT - yy); col = RED if m > 1.6 else OR if m > 0 else GR; k > 0 and p.dot(p.px([(xx, yy, float(surf(yy)) + .12)])[0], 8.5 * k, col, f, 2.5)
    p.tg('mov', (-.2, 6.0), E['map'] + .6, E['rob'] + .5); p.tg('sta', (8.4, 2.6), E['map'] + .9, E['rob'] + .5)
    f = fade(t, E['mir'] + .6, E['tube'] + .2, .3, .4); H = p.px([(TS[0], TS[1] - .3, 1.92)])[0]
    for i, (x, y) in enumerate(MIR): z = rot(y, float(surf(y)) + 1.2, th); v = (t * .55 + i * .2) % 1; a = f * (.35 + .65 * max(0, 1 - abs(v - .5) * 4)); M_ = p.px([(x, float(z[0]) + .15, float(z[1]))])[0]; p.line([H, M_], RED, 4.5, a, None, 0); p.dot(mix(H, M_, (t * 1.6 + i * .37) % 1), 7, RED, f, 2)
    p.lab('rob', (TS[0], TS[1], 2.3), (8.7, 4.9), E['rob'] + .3, E['tube'] + .2); p.lab('mir', (MIR[1][0], MIR[1][1], float(surf(MIR[1][1])) + 1.4), (.8, 7.8), E['mir'] + .5, E['tube'] + .2)
    p.lab('tube', (.2, Y0, 1.4), (-6.2, .4), E['tube'] + .5, E['bend'] + .3); a = np.linspace(YCR, YT, 70); f = fade(t, E['bend'] + .4, E['end'] + .3, .5, .4); k = max(3, int(70 * eo(t, E['bend'] + .4, 1.2))); i0 = int(70 * (Y0 - YCR) / (YT - YCR)); lo, hi = int(i0 * (1 - eo(t, E['bend'] + .4, 1.2))), int(i0 + (70 - i0) * eo(t, E['bend'] + .4, 1.2)); p.glow(p.S(a[lo:max(lo + 2, hi)], arc(a[lo:max(lo + 2, hi)])), RED, 6, f)
    m = rot(Y0, float(arc(Y0)), (th - th0()) * .5); f = fade(t, E['bend'] + .3, E['pz'] + .1); p.ring((.2, float(m[0]), float(m[1])), f, 46); p.lab('kink', (.2, float(m[0]) + .5, float(m[1]) - .5), (4.4, -4.2), E['bend'] + .5, E['pz'])
    y = np.linspace(YL + .05, YH, 80); p.water(y, wt(y, t), fade(t, E['pz'] + .3, E['up'] + .6, .5, .6), 5.5, ZB + .3, 8, wave=.04); P = rot(YP, -.8, th); f = fade(t, E['pz'] + .9, E['plot'] + .2); p.waves((.2, float(P[0]), float(P[1])), f, BLUE, 74); p.lab('pz', (.2, float(P[0]) + .1, float(P[1]) - .2), (6.4, -3.4), E['pz'] + .9, E['plot'] + .1)
    p.rain(fade(t, E['rain'], E['up'] - .2, .4, .6), (-8, .2, YL, YH), 12.2, lambda y: float(surf(y)), 100, 3)
    f = fade(t, E['plot'], E['end'] + .1, .4, .3)
    if f > 0:
        g = p.plot(566, 392, 470, 372, f, 'px', 'py'); u = np.linspace(0, .58, 40) * max(.02, eo(t, E['steady'] - .3, 1.4)); p.line(g(u, .03 + .42 * u), GR, 10, f, None, 0); a = fade(t, E['steady'] + .5, E['up'] + .3); p.tag('st', g(.42, .47), f * a)
        k = c01((t - E['up']) / 3.2); v = np.linspace(.58, .58 + .40 * k, 50); c = lambda v: .03 + .42 * v + .60 * ((v - .58) / .40) ** 2.6; p.line(g(v, c(v)), RED, 11, f * (k > 0), None, 0); k > 0 and p.dot(g(v[-1], c(v[-1])), 11, RED, f); p.tag('up', g(.42, .80), f * fade(t, E['up'] + .2, 1e9), E['up'] + .2)
    p.lab('close', (-.9, 6.8, 1.0), (7.5, 3.4), E['close'] + .4, E['end']); p.dust(E['slide'] + .4, [(-.4 - 1.2 * j, 5.6 - .5 * (j % 3), .5) for j in range(9)], 1.7, 1.6, 4, 64); p.dust(E['slide'] + .2, [(-.4 - 1.4 * j, YCR + .1, HC - .3) for j in range(6)], 1.4, 1.0, 7, 48)
