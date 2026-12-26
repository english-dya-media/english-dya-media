"""Why do roads get bumps in winter? Frost heave: suction, ice lenses, spring thaw, trapped water, clean gravel."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['snow'] = flat('c_snow', '#f4f8fb', .9, .03, .5); C['ice2'] = flat('c_ice2', '#a9dcf5', .16, .08, 1.2)
else: from ov import *
FILE = '35_frost_heave'; SEED = 35; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.0, -8.4; D = (-1.45, -2.05, -2.7, -3.4); AT = (.17, .25, .31, .36); WL = -5.3; XR = -5.0; DK = [-10.2 + 2.9 * k for k in range(8)]
shp = lambda y: np.clip(1 - (np.asarray(y, float) / 4.9) ** 2, 0, 1) ** 1.35 * (1 + .10 * np.sin(np.asarray(y, float) * 2.3 + 1))
LABELS = dict(silt=('Fine soil', 'or'), wat=('Water', 'a'), icep=('Ice: +9%', 'a'), only=('Only this much', 'gr'), suck=('Pulled up', 'blue'), ice=('Pure ice', 'blue'), wt=('Water level', 'blue'), lift=('The road rises', 'red'), trap=('Trapped water', 'blue'), still=('Still frozen', 'navy'), brk=('Broken', 'red'), grav=('Clean gravel', 'gr'), stop=('Water stops here', 'blue'), aut=('Autumn', 'or'), win=('Winter', 'blue'), spr=('Spring', 'gr'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 19); s.shot('B', (0, 0, -1.6), 22.0, 11, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (3.4, ZB)], 34, 960)
    t = s.say("This road was flat in autumn. | Winter raised it like bread.", .5); s.ev(w0=1.2); t = max(t, 4.5); s.head('', 'Why do roads get<br>bumps in winter?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Not the reason', 'Ice expands', c - .3); t = s.say("Water grows by about nine percent | when it freezes. | That alone can't do this.", c - .1); s.ev(exp=s.cut(0) + .2, frz=s.cut(1) - .3, only=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('The real reason', 'The ice drinks', t + .4); t = s.say("The trick is suction. | As frost moves down, | fine soil pulls water up, like a paper towel, | and feeds a layer of pure ice.", t + .45); s.ev(suck=s.cut(0) + .4, ice=s.cut(3) - .5); s.heads[-1][3] = t + .3
    s.head('All winter', 'Layer after layer', t + .4); t = s.say("Layer after layer, | the ice lifts the road.", t + .45); s.ev(more=s.cut(0), lift=s.cut(1) - .1); t = max(t, s.E['more'] + 3.2); s.heads[-1][3] = t + .3
    s.head('Spring', 'Now it gets worse', t + .4); t = s.say("In spring, it melts from the top. | The water is trapped above the frozen ground, | and the road floats on mud. | One heavy truck is enough.", t + .45); s.ev(thaw=s.cut(0) + .2, trap=s.cut(1), trk=s.cut(3) - .5); t = max(t, s.E['trk'] + 2.5); s.heads[-1][3] = t + .3
    s.ev(fix=t + .3); s.head('The cure', 'Clean gravel', t + .7); t = s.say("The cure is simple. | A thick layer of clean gravel. | Water can't climb through it.", t + .9); s.ev(grav=s.cut(1) - .2, stop=s.cut(2) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9, w2=c - .7); s.head('', 'No water,<br>no bump', c - .3); t = s.say("No water, | no ice, | no bump.", c - .15, False); s.end = t + 1.9
    s.sound('rumble', s.E['w0'] + .4, 2.2, .14); s.sound('water', s.E['suck'], 4.5, -44); s.sound('rumble', s.E['more'], 2.6, .16); s.sound('water', s.E['thaw'], 4.0, -38); s.sound('rumble', s.E['trk'] + .2, 2.4, .28); s.sound('rumble', s.E['trk'] + 1.35, .9, .40, 9); s.sound('rumble', s.E['grav'], 1.2, .24)
    for k in ('exp', 'only', 'suck', 'ice', 'lift', 'trap', 'grav', 'stop'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + 1.
def lens_(t):
    """Thickness share of the four ice layers."""
    if hk(t): b = 1 - ez(t, E['rew'], .8); return [ez(t, E['w0'] + .3 + .35 * i, 1.6) * b for i in range(4)]
    g = [ez(t, E['ice'], 1.6)] + [ez(t, E['more'] + .55 * i, 1.7) for i in range(3)]; m = 1 - ez(t, E['fix'], .7); th = zthaw(t); return [v * m * (1 - c01((d + .35 - th) / .5)) for v, d in zip(g, D)]
def zfrost(t):
    if hk(t): return -3.6 * ez(t, E['w0'], 2.6) * (1 - ez(t, E['rew'], .7))
    if t < E['fix'] + .8: return (-.9 * ez(t, E['frz'], 1.0) - .75 * ez(t, E['suck'], 3.2) - 2.0 * ez(t, E['more'] - .1, 3.3)) * (1 - ez(t, E['fix'], .7))
    return -2.6 * ez(t, E['w2'], 2.0)
def zthaw(t): return 0. if hk(t) else -2.45 * ez(t, E['thaw'], 2.6) * (1 - ez(t, E['fix'] + .5, .2)) if t < E['fix'] + .8 else 0.
def up(y, t, d=0.): return sum(a * g for a, g, k in zip(AT, lens_(t), D) if k <= d + .001) * shp(y) if any(k <= d for k in D) else 0 * np.asarray(y, float)
def gone(t): return 0. if hk(t) else ez(t, E['trk'] + 1.25, .5) * (1 - ez(t, E['fix'], .6))
def road(y, t): y = np.asarray(y, float); return up(y, t) + .05 * shp(y) * c01(-zfrost(t) / 1.) - gone(t) * (.34 * np.exp(-((y - .1) / .8) ** 2) + .20 * np.exp(-((y - 2.2) / .6) ** 2) + .16 * np.exp(-((y + 1.9) / .6) ** 2))
def base_(t): return mix(.95, 3.15, ez(t, E['grav'], 1.3))
def snow(t): return ez(t, E['w0'] - .2, 1.6) * (1 - ez(t, E['rew'], .8)) if hk(t) else max(ez(t, E['exp'], 1.4) * (1 - ez(t, E['thaw'], 2.0)), ez(t, E['w2'], 1.8))
def cary(t):
    """Vehicles along the road: (which, y)."""
    out = []; e = t - (E['w0'] + .9); out.append(('car', -14 + 7.2 * e, t < E['rew'] + .5)); out.append(('trk', -16.5 + 10.5 * (t - E['trk']), E['trk'] - .2 < t < E['trk'] + 3.4)); out.append(('car2', 15 - 6.4 * (t - E['end'] - .2), t > E['end'])); return out


def build():
    global sec, ice, cars, trk, dk, plants, gst, rnd, by
    ys = np.linspace(YL, YH, 118); rnd = None; sec = Sec('ground', ys, crv(0., ys), [C['asph'], C['gravel'], C['soil'], C['sand']], [C['grass'], C['asph'], C['pav'], C['snow']], None, W=W, amp=0., seed=5, step=.5); r = np.random.default_rng(3); rnd = r.uniform(0, 1, sec.nT) * .55 + .45 * np.clip(.5 + fbm(sec.xc * .5, sec.yc * .5, 2, 4), 0, 1)
    y = np.linspace(-4.85, 4.85, 70); ice = [Dyn(f'ice{i}', np.zeros((210, 3)), [(j * 70 + i_, (j + 1) * 70 + i_, (j + 1) * 70 + i_ + 1, j * 70 + i_ + 1) for j in (0, 1) for i_ in range(69)], [C['ice2']]) for i in range(4)]; by = y
    cars = dict(car=toycar('c1', '#e8452f'), car2=toycar('c2', '#2f7fc4', True)); trk = Tipper('trk', M['blue'], M['orange']); dk = []
    for k in DK: b = B(); b.box((0, 0, .025), (.14, 1.5, .04), C['line']); dk.append(b.build('dk'))
    plants = [(plant(k, x, y, 0, s_), y) for x, y, k, s_ in ((-7.4, -9.4, 'f', .72), (-10.2, -6.4, 'f', .8), (-7.8, -3.4, 'f', .62), (-10.6, .6, 'f', .76), (-7.2, 4.2, 'f', .6), (-10.0, 7.0, 'f', .8), (-7.6, 9.6, 'f', .7))]; hs = house('hs', 3.6, 3.2, 2.4, 'cream', 'roof'); hs.location = (-9.6, 3.6, -.02)
    gst = stones(44, YL + .3, YH - .3, ZB + .4, -4.1, lambda y, z: abs(z + 6.4) > .25, None, (.14, .42), .9)


def crv(t, ys): T = road(ys, t); g = gone(t); gb = base_(t) if t > 1 else .95; return [T, T - .34, np.minimum(T - .4, -gb + up(ys, t)), np.full(len(ys), -6.4) + .14 * np.sin(ys * .6), np.full(len(ys), ZB)]


def pose(t):
    ys = sec.ys; L = lens_(t); k = (*[round(v, 3) for v in L], round(gone(t), 3), round(base_(t), 3), round(snow(t), 2), round(zfrost(t), 2))
    if k != getattr(sec, 'key', None):
        sec.key = k; c = crv(t, ys); T = c[0].copy(); c[0] = np.zeros(len(ys)); f = 1 - .75 * sms(5.6, 9.0, -sec.xs); s_ = snow(t); sec.set(c, dz=T[None] * f[:, None], topm=lambda x, y: np.where(x > XR, 1, np.where(x > XR - .5, 2, np.where(rnd < s_ * 1.02, 3, 0))))
    for i, o in enumerate(ice):
        th = AT[i] * L[i] * shp(by); vis(o.o, L[i] > .015)
        if L[i] > .015: b = D[i] + sum(AT[j] * L[j] for j in range(i + 1, 4)) * shp(by); o.set(np.concatenate([np.stack([np.full(70, x), by, z], -1) for x, z in ((.03, b), (.05, b + th * .5), (.03, b + th))]))
    for o, y in zip(dk, DK): a = float(road(y + .4, t) - road(y - .4, t)) / .8; o.location = (-2.5, y, float(road(y, t))); o.rotation_euler.x = math.atan(a)
    for o, y in plants: kit.grow(o, o['s']); o.location.z = float(up(y, t)) * .25
    for n, y, on in cary(t):
        L_ = 2.6 if n == 'trk' else 1.3; g = c01((11.4 - L_ - abs(y)) / .8) if on else 0.; zf, zr = float(road(y + L_, t)), float(road(y - L_, t)); a = math.atan2(zf - zr, 2 * L_); z = (zf + zr) / 2
        if n == 'trk': trk.pose(-1.7, y, z - .02, math.pi / 2, 0, .9); trk.root.rotation_euler = (0, -a, math.pi / 2); machine(trk.root, .80 * g)
        else: o = cars[n]; h = 1 if n == 'car' else -1; o.location = (-1.5 if n == 'car' else -3.6, y, z); o.rotation_euler = (0, -a * h, math.pi / 2 * h); kit.grow(o, g)


def overlay(p):
    t = p.t; s = snow(t); n = 90
    if s > .02:                                                                # snow
        r = np.random.default_rng(3); x, y, ph, k = r.uniform(-W, 1, n), r.uniform(YL, YH, n), r.uniform(0, 1, n), r.uniform(.8, 1.2, n); u = (ph + t * .20 * k) % 1; P = p.px(np.stack([x, y + .4 * np.sin(t * .9 + ph * 20), 7.6 * (1 - u)], -1)); [p.dot(P[i], 5.5 * k[i], (1, 1, 1), min(1, s * 1.4) * min(1, u[i] * 8, (1 - u[i]) * 8) * .95, 1.) for i in range(n)]
    y = np.linspace(YL + .02, YH, 90); zf, th = zfrost(t), zthaw(t); T = road(y, t)
    if zf < -.05:                                                              # frozen zone, dashed front
        a = T if th > -.05 else th + up(y, t, th); b = zf + up(y, t, zf); f = 1.; p.poly(np.vstack([p.S(y, a), p.S(y[::-1], b[::-1])]), (.70, .90, 1.), .42, None, 5, f); p.line(p.S(y, b), WH, 5, f, (16, 12), 0)
        if th < -.05: p.poly(np.vstack([p.S(y, T - .36), p.S(y[::-1], a[::-1])]), (.16, .42, .72), .40 * c01(-th / 1.2), None, 5, f)
    if not hk(t):
        wz = np.full(90, WL); p.water(y, wz, fade(t, E['suck'] - .6, 1e9, .5), 3.2, ZB + .2, 10, wave=.04); p.tg('silt', (-8.6, -4.5), E['suck'] - .3, E['thaw']); f = fade(t, E['suck'], E['thaw'] + .1, .4, .4); [p.stream(p.S([a, a * .97, a * .94], [WL, (WL + zf) / 2, zf - .10]), 3, .55, 40, 7, (.18, .52, .88), f, .37 * i) for i, a in enumerate(np.linspace(-4.6, 4.6, 12))]
        for i, a in enumerate((-3.2, 0, 3.2)): v = (t * .8 + i / 3) % 1; q = p.S([a, a], [WL + .2, mix(WL + .5, zf - .2, .4 + .6 * v)]); p.arrow(q[0], q[1], BLUE, 15, fade(t, E['suck'] + .1, E['more'] + .4) * .9)
    p.lab('suck', (.1, 3.2, WL + .9), (7.4, -4.2), E['suck'] + .3, E['more'] + .2); q = lens_(t); p.lab('ice', (.1, -1.2, D[0] + .12 + sum(AT[j] * q[j] for j in range(1, 4))), (-7.4, 1.9), E['ice'] + .7, E['thaw'])
    f = fade(t, E['exp'], E['suck'] + .1, .3, .3)                             # nine percent, drawn to scale
    if f > 0: g = .09 * ez(t, E['frz'], .8); p.card(310, 404, 460, 300, f); p.poly([(372, 640), (512, 640), (512, 500), (372, 500)], (.24, .58, .86), 1, None, 4, f); H = 140 * (1 + g); p.poly([(568, 640), (708, 640), (708, 640 - H), (568, 640 - H)], (.70, .89, .98), 1, BLUE, 5, f); p.line([(360, 500), (722, 500)], NAVY, 4, f, (10, 8), 0); p.tag('wat', (442, 672), f); p.tag('icep', (638, 672), f)
    p.lab('only', (.1, 0, .06), (5.6, 2.4), E['only'], E['suck'] + .1); p.ar((0, 1.5), (0, 3.3), E['lift'], E['thaw'], RED, 28); p.tg('lift', (4.4, 3.3), E['lift'] + .1, E['thaw'])
    p.tg('trap', (-6.8, -1.15), E['trap'] + .1, E['fix']); p.lab('still', (.1, 6.6, -2.95), (7.0, -4.4), E['trap'] + .5, E['fix']); f = fade(t, E['trap'], E['fix'] + .2, .5, .3); r = np.random.default_rng(5)
    for i in range(36): a, b, c = r.uniform(-9, 10), r.uniform(-2.1, -.6), r.uniform(0, 6); z = b + .10 * math.sin(t * 1.6 + c) + float(up(a, t, b)) * .8; p.dot(p.S(a + .15 * math.sin(t * .9 + c), z)[0], r.uniform(4, 8), (.30, .64, .93), f, 1.5)
    k = gone(t)
    if k > .02:
        for a, w in ((-1.9, .20), (-.35, .28), (.55, .26), (2.2, .20)): z = float(road(a, t)); p.crack(p.S([a, a + .10, a - .06, a + .04], [z + .02, z - .13, z - .26, z - .44]), k, k, (.10, .10, .12), 8)
        p.dust(E['trk'] + 1.3, [(-.3 - 1.3 * j, .2 + 2.0 * (j % 3 - 1), .3) for j in range(6)], 1.2, 1.4, 4, 48, (.55, .60, .66))
    p.lab('brk', (.1, .1, float(road(.1, t))), (4.6, 3.6), E['trk'] + 1.6, E['fix'])
    f = fade(t, E['grav'] + .4, E['end'] + 1e9, .5); b = -base_(t); p.lab('grav', (.1, -4.2, -2.0), (-7.2, 2.4), E['grav'] + .7, E['end']); f = fade(t, E['stop'], E['w2'] + .4, .4, .4)
    if f > 0: [p.stream(p.S([a, a], [WL, b - .12]), 2, .5, 40, 7, (.18, .52, .88), f, .37 * i) for i, a in enumerate(np.linspace(-9, 9.4, 13))]; [p.cross(p.S(a, b - .05)[0], 20 * pop(t, E['stop'] + .3 + .1 * i), f) for i, a in enumerate((-5.4, 0, 5.4))]
    p.lab('stop', (.1, 5.4, b - .1), (6.6, -4.5), E['stop'] + .5, E['end'])
