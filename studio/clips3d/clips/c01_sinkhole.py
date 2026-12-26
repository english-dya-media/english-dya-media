"""How does a sinkhole open overnight?"""
from base import *
if SIDE == '3d': from kit import *
else: from ov import *
FILE = '01_sinkhole'; SEED = 1; FLOOR = -4.6
YL, YH, W, ZB, YC = -11., 11., 15., -14.2, .6
rh = lambda y: -7.7 + .32 * np.sin(np.asarray(y) * .7 + 1) + .16 * np.sin(np.asarray(y) * 1.9) - 1.0 * np.exp(-((np.asarray(y) - YC) / 1.5) ** 2)
RX, RR, DP = -2.6, 3.8, 3.3                                             # crater centre (x), radius, depth
LABELS = dict(hollow=('Hollow', 'red'), up=('The hollow grows', ''), lime=('Limestone', ''), soil=('Soil', ''), crack=('Cracks in the rock', 'blue'), wash=('Soil washes down', 'or'), arch=('Soil arch', 'red'), pipe=('Leaking pipe', 'blue'), thin=('Thinner', 'navy'), s1=('Small dips', 'red'), s2=('New cracks', 'red'), s3=('Doors that stick', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 37, 24); s.shot('B', (0, YC - .2, -3.6), 18.2, 13, 7); s.shot('C', (-1.5, .5, -1.2), 20.5, 27, 31)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1010)
    t = s.say("This street looks solid. | It isn't.", .5); s.ev(car=.0, wow=s.cut(1))
    s.head('', 'How does a sinkhole<br>open overnight?', 0, t + .25); c = s.move('B', t + .25, 1.15); s.ev(rew=t + .25)
    s.head('The cause', 'Water and limestone', c - .2, 1e9); t = s.say("It starts in the limestone below. | Slowly, water dissolves it | along its cracks.", c - .1); s.ev(diss=s.cut(1), crack=s.cut(2))
    t = s.say("Now the soil above has a way down. | Water washes it into the gap, | grain by grain.", t + .35); s.ev(wash=s.cut(1)); s.heads[-1][3] = t + .2
    s.head('Out of sight', 'The hollow grows', t + .3); t = s.say("The hollow grows upward. | But the surface still looks fine, | because the soil bridges over it, | like an arch.", t + .4); s.ev(grow=s.cut(0), arch=s.cut(2))
    t = s.say("Every rainstorm, | every leaking pipe, | makes that arch thinner.", t + .35); s.ev(rain=s.cut(0) - .2, leak=s.cut(1), thin=s.cut(2)); s.heads[-1][3] = t + .2
    c = s.move('C', t + .15, 1.1); t = s.say("Until one day, | it can't carry its own weight.", c - .55); s.ev(crk=c - .1, fall=t + .30)
    s.head('Then, overnight', 'It collapses', s.E['fall'] + .25); t = s.say("The collapse takes seconds. | The hole took years.", s.E['fall'] + 1.55); s.heads[-1][3] = t + .3
    s.ev(back=t + .45); c = s.move('A', t + .45, 1.25); s.head('Before it opened', 'The early signs', c - .3); t = s.say("So watch for the early signs. | Small dips. | New cracks. | Doors that stick.", c - .35); s.ev(s1=s.cut(1), s2=s.cut(2), s3=s.cut(3)); s.heads[-1][3] = t + .25
    s.ev(ask=t + .3); s.head('', 'Would you<br>have noticed?', t + .3); t = s.say("Would you have noticed?", t + .4, False); s.end = t + 1.5
    s.sound('rumble', s.E['fall'], 2.4, .42, 11); s.sound('rain', s.E['rain'], s.E['crk'] - s.E['rain']); s.sound('water', s.E['leak'], 3., -42)
    for k in ('crack', 'arch', 'thin', 's1', 's2', 's3'): s.sound('pop', s.E[k], 620, -30)


def grow(t):
    """Size of the hollow, 0..1; it starts (and ends) close to breaking through, like the opening shot."""
    k = 1 - ez(t, E['rew'], .95) if t < E['rew'] + 1 else 0; g = .30 * ez(t, E['wash'], 3.) + .34 * ez(t, E['grow'], 4.6) + .26 * ez(t, E['rain'] + .5, 4.) + .10 * ez(t, E['crk'], 2.); return max(.90 * k, g)
def fell(t): return ei(t, E['fall'], .85) * (1 - ez(t, E['back'], 1.1))
def rock(t): return max(1 - ez(t, E['rew'], .95) if t < E['rew'] + 1 else 0, ez(t, E['diss'], 2.6))
def dip(t): return max(1 - ez(t, E['rew'], .9) if t < E['rew'] + 1 else 0, ez(t, E['thin'], 1.6))
def dome(t): g = grow(t); return 3.45 * g ** .62, 7.75 * g ** .95           # half width, height above the rock


def build():
    global sec, face, ys, xs, car, van, slabs, dash, cracks, cloud, pipe, heap, hs, plug, puddle
    ys = np.unique(np.round(np.concatenate([np.arange(YL, -4.4, .35), np.arange(-4.4, 5.6, .115), np.arange(5.6, YH, .35), [-3.6, 4.6, YH]]), 3)); xs = np.unique(np.round(np.concatenate([[0, .12], np.arange(.3, 7.2, .2), np.arange(7.2, W, .6), [W]]), 3))
    hs = curves(np.zeros(len(ys))); mt = [C['asph'], C['gravel'], C['topsoil'], C['soil'], C['lime']]
    sec = Sec('ground', ys, hs, mt, [C['grass'], C['asph'], C['soil2'], C['pav']], topm(0), W=W, amp=.09, seed=4, flat=lambda y: np.clip((np.abs(y - .5) - 5.9) / 1.2, 0, 1), front=False, xs=xs)
    face = Face('face', ys, [sec.T[0]] + hs[1:], mt, [2, 2, 2, 64, 34], rock=(4,), inner=[C['asph'], C['gravel'], C['topsoil'], C['void'], C['cave']]); b = B()
    for y in (-4.35, 5.35): b.box((-W / 2 + .02, y, .02), (W, 1.5, .20), C['pav'])
    for y in (-3.55, 4.55): b.box((-W / 2 + .03, y, .0), (W, .16, .22), C['conc2'])
    b.build('kerb'); dash = []
    for k in range(6): o = boxat('dash', (0, 0, .015), (1.5, .16, .03), 'line'); o.location = (-1.2 - 2.6 * k, .5, 0); dash.append(o)
    house('house', 5.2, 4.6, 3.6, 'cream', 'roof').location = (-3.6, -8.0, -.02); tower('shop', 4.6, 4.2, 4.9, 'terra', 2, 2, 2).location = (-10.8, -8.2, -.02); tower('flats', 5.0, 3.8, 5.0, 'sky', 2, 2, 2).location = (-10.6, 8.8, -.02)
    for x, y, k, s_ in ((-2.0, 8.6, 'a', .82), (-5.4, 9.4, 'b', .8), (-14.2, 7.2, 'f', .7), (-7.0, -10.2, 'f', .62), (-14.2, -10.2, 'c', .7), (-.9, 10.2, 's', .7), (-.9, -10.2, 't', .75), (-3.8, 7.3, 't', .7), (-7.2, 7.2, 's', .7)): plant(k, x, y, 0, s_)
    lamp(-1.4, 5.55, .1, -1); lamp(-9.6, 5.55, .1, -1); lamp(-6.6, -4.6, .1, 1)
    car = toycar('car', '#e8452f'); van = toycar('van', '#f7f7f4'); cloud = cloudobj(); a = np.linspace(0, 6.283, 40)[:-1]; q = 1 + .16 * np.sin(a * 2 + 1) + .09 * np.sin(a * 5); puddle = B().raw([(1.0 * math.cos(i) * j, .78 * math.sin(i) * j, 0) for i, j in zip(a, q)], [tuple(range(39))], C['water']).build('puddle'); puddle.location = (-1.35, .15, -.115); pipe = B().cyl((.10, 0, 0), (-W, 0, 0), .36, C['blue'], 26).cyl((.13, 0, 0), (.0, 0, 0), .27, C['hole'], 26).build('pipe'); pipe.location = (0, 3.9, -1.75)
    r = np.random.default_rng(4); stones(34, YL + .4, YH - .4, -7.2, -1.2, lambda y, z: z > float(rh(y)) + .5 and not (abs(y - YC) < 4.2) and not (2.9 < y < 4.9 and z > -2.6)); slabs = []
    for k in range(13):
        a = k * 2.4 + .4; q = RR * math.sqrt((k + .7) / 13.2) * .95; x, y = RX + q * math.cos(a), YC + q * math.sin(a)
        if x > -.3 or not -3.3 < y < 4.3: continue
        n = r.integers(5, 7); w = [(r.uniform(.55, .95) * math.cos(i * 6.283 / n), r.uniform(.55, .95) * math.sin(i * 6.283 / n)) for i in range(n)]; o = B().raw([(p, u, 0) for p, u in w] + [(p, u, -.24) for p, u in w], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], C['asph']).build('slab'); o['x'], o['y'], o['a'] = x, y, r.uniform(.25, .75); slabs.append(o)
    heap = B().ball((0, 0, 0), (1.3, 1.25, 1.), C['soil2'], 22, 9, True).build('heap'); plug = B().box((-.9, 0, 0), (1.6, 1.25, 4.2), C['soil2']).build('plug', None, .3); plug.location = (-.12, YC, -9.9); cracks = []
    for rr, a0, a1 in ((2.55, 1.9, 3.3), (3.2, -1.2, .35), (2.0, 3.6, 4.6), (3.3, 2.3, 2.9)):
        a = np.linspace(a0, a1, 26); q = rr + .16 * vnoise(a * 9, a * 0, 7); x, y = RX + q * np.cos(a), YC + q * np.sin(a); w = .085 * np.sin(np.linspace(.15, 3.0, 26)); nx, ny = np.cos(a), np.sin(a); z = -.20 * np.exp(-(q / 2.3) ** 2) + .035
        k = [i for i in range(26) if x[i] < -.05]
        if len(k) < 3: continue
        V = [(x[i] + s_ * nx[i] * w[i], y[i] + s_ * ny[i] * w[i], z[i]) for i in k for s_ in (-1, 1)]; cracks.append(add('crack', nmesh('crack', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(k) - 1)], [C['hole']])))


def curves(top): y = ys; rd = (y > -3.62) & (y < 4.62); g = np.where(rd | (np.abs(y - .5) < 5.6), 0, .42); a = np.where(rd, .24, 0); return [top, top - a, top - a - np.where(rd, .34, 0), top - a - np.where(rd, .34, 0) - g, rh(y), np.full(len(y), ZB)]
def topm(k): return lambda x, y: np.where((k > .03) & (np.hypot(x - RX, y - YC) < RR * (.80 + .22 * k)) & (np.abs(y - .5) < 4.1), 2, np.where(np.abs(y - .5) < 4.1, 1, np.where(np.abs(y - .5) < 5.6, 3, 0)))
def dzf(X, Y, k, d): a = np.arctan2(Y - YC, X - RX); r = np.hypot(X - RX, Y - YC) / (1 + .07 * np.sin(a * 3 + 1) + .05 * np.sin(a * 7)); return -DP * k * (1 - sms(RR * .55, RR * (.90 + .1 * k), r)) - .20 * d * (1 - k) * np.exp(-(r / 2.3) ** 2)


def pose(t):
    k, d, g, rk = fell(t), dip(t), grow(t), rock(t); key = tuple(round(v, 4) for v in (k, d, g, rk))
    if key != getattr(sec, 'key', None):
        sec.key = key; dz = dzf(sec.X, sec.Y, k, d); T = dz[0]; cv = curves(np.zeros(len(ys))); cv = [np.minimum(c + (np.minimum(T, 0) if i < 4 and k < .02 else 0), T) if i else T for i, c in enumerate(cv)]; sec.set(cv, dz=dz, topm=topm(k)); sec.cv[0] = np.zeros(len(ys)); sec.d.set(sec.geo()); a, h = dome(t); q = max(0., 1 - 1.25 * k); w = .10 + .42 * rk
        def void(Y, Z, r): u = ell(Y, Z, YC, float(rh(YC)) + .9, a * q, (h - .9) * q, 4.6 * q * min(1, a / 2.6)); v = join(ell(Y, Z, YC - .5, -11.7, 2.5 * rk, 1.25 * rk, 3.0 * rk), ell(Y, Z, YC, -9.8, w * rk, 2.0, 2.0 * rk)); return np.where(r, v[0], u[0]), np.where(r, v[1], u[1])
        face.set([sec.T[0]] + cv[1:], void if rk > .02 or g > .01 else None)
    zc = lambda x, y: sec.z(x, y); on = t > E['rew'] and t < E['back'] + 1.; vis(cloud, False); s_ = pop(t, E['rain'] - .3) * (1 - ez(t, E['crk'] - .5, .5)); grow_(cloud, .74 * s_); cloud.location = (-4.5, -.9, 4.9)
    u = t - E['car']; van.location = (-3. - 4.2 * u, -1.5, .02); van.rotation_euler.z = math.pi; grow_(van, 1 - ez(u, 2.0, .3))
    cx, cy = -3.7, 2.2; car.location = (cx + 1.0 * k, cy - 1.5 * k, .02 - (DP - .42) * k - .1 * d * (1 - k)); car.rotation_euler = (R(9) * k, R(-19) * k, math.pi + R(16) * k)
    for o in dash: o.location.z = zc(o.location.x, .5) + (0 if k < .02 else -.05); vis(o, k < .02 or math.hypot(o.location.x - RX, .5 - YC) > RR * 1.05 + .8)
    for i, o in enumerate(slabs): x, y, a = o['x'], o['y'], o['a']; q = min(1, k * 1.0); vis(o, k > .015); an = math.atan2(y - YC, x - RX); o.location = (x + .3 * q * math.cos(an), y, zc(x, y) + .16 + .10 * q); o.rotation_euler = (a * q * math.sin(an) * 1.0, -a * q * math.cos(an), i * 1.3)
    for i, o in enumerate(cracks): vis(o, (d > .25 + .15 * i) and k < .01)
    hp = rk * min(1, .15 + g * 1.1); heap.location = (-.9, YC - .4, -12.92); heap.scale = (max(.01, hp), max(.01, hp + .75 * k), max(.01, hp + 1.1 * k)); vis(heap, hp > .05 and g > .02); vis(plug, k > .55); vis(puddle, d > .6 and k < .01)


grow_ = globals().get('grow_', None)
if SIDE == '3d': import kit; grow_ = kit.grow


CR = [[(.62, -8.6), (.5, -9.3), (.72, -10.1), (.3, -10.9)], [(-3.9, -7.75), (-3.6, -8.6), (-2.9, -9.5), (-2.75, -10.6), (-2.2, -11.4)], [(5.0, -7.9), (4.5, -8.7), (3.4, -9.6), (3.1, -10.6), (2.0, -11.5)], [(-7.2, -8.0), (-6.7, -9.4), (-6.9, -10.6), (-6.3, -11.8)], [(8.2, -7.8), (7.9, -9.2), (7.2, -10.2), (7.4, -11.6)]]
def outline(t, e=0., th=np.linspace(-.12, math.pi + .12, 60)): a, h = dome(t); z0 = float(rh(YC)) + .9; return YC + (a + e) * np.cos(th), z0 + (h - .9 + e) * np.sin(th)


def overlay(p):
    t = p.t; g = grow(t); B_ = E['rew']
    a = fade(t, E['wow'], B_ + .1, .25, .3)                                 # hook: the hollow under the street
    if a > 0: y, z = outline(t); q = p.S(y, z); p.glow(q, RED, 9, a * (.75 + .25 * math.sin(t * 9))); p.tag('hollow', p.S(YC, -3.9)[0] + (0, 66), a, E['wow'])
    a = fade(t, B_ + 1.1, E['grow'] - .2, .3, .3); p.tag('soil', p.S(-5.9, -3.4)[0], a, B_ + 1.1); p.tag('lime', p.S(-5.4, -12.2)[0], a, B_ + 1.25)
    a = fade(t, E['diss'] - .3, E['wash'] + .6, .4, .4)                      # water finds the cracks
    for i, c in enumerate(CR): q = p.S([y for y, _ in c], [z for _, z in c]); u = eo(t, E['diss'] + .12 * i, 1.0); n = max(2, int(u * 24)); w = np.linspace(0, len(q) - 1, 24)[:n]; q = np.stack([np.interp(w, range(len(q)), q[:, k]) for k in (0, 1)], 1); p.line(q, BLUE, 5 if i else 0.1, a * (u > .02) * (1 if i else 0), None, 3)
    for i, (y0, y1) in enumerate(((-1.6, .3), (.6, .6), (3.0, 1.0), (-5.2, -3.9), (6.0, 5.0), (-7.8, -7.2), (8.6, 8.2))): z = np.linspace(-.9, float(rh(y1)), 14); p.flow(p.S(np.linspace(y0, y1, 14) + .18 * np.sin(z * 2 + i), z), 7, .22, 6.5, BLUE, a)
    p.label('crack', (.1, 3.2, -10.3), p.S(6.3, -10.75)[0], fade(t, E['crack'], E['wash'] - .1), E['crack'])
    a = fade(t, E['wash'] + .3, E['arch'] + .4, .4, .5)                      # grains fall through the throat
    if a > 0:
        ay, h = dome(t); top = float(rh(YC)) + h
        for i, dy in enumerate((-.62, -.3, 0, .33, .66)): y = [YC + dy * ay * .8, YC + dy * ay * .55, YC + dy * .35, YC + dy * .3, YC - .3 + dy * 1.1]; z = [top - abs(dy) * h * .42 - .1, top - h * .55, -8.6, -10.6, -12.3]; p.flow(p.S(y, z), 6, .42 + .03 * i, 7.5, SOIL, a)
        b = fade(t, E['wash'] + .5, E['grow'] + .1); p.label('wash', (.1, YC + .35, -9.4), p.S(5.2, -9.9)[0], b, E['wash'] + .5)
    a = fade(t, E['grow'] + .9, E['arch'] - .1); p.tag('up', p.S(YC, float(rh(YC)) + dome(t)[1] * .42)[0], a, E['grow'] + .9); q0, q1 = p.S(YC, [float(rh(YC)) + dome(t)[1] * .55, float(rh(YC)) + dome(t)[1] * .86]); p.arrow(q0, q1, WH, 13, a * .95)
    a = fade(t, E['arch'], E['crk'] + .2, .3, .3); th = 1 - .55 * ez(t, E['thin'], 1.6)   # the arch carries the road
    if a > 0:
        u = eo(t, E['arch'], .9)
        for s_ in (1, -1): v = np.linspace(math.pi / 2 - s_ * .10, math.pi / 2 - s_ * (.12 + 1.42 * u), 30); y, z = outline(t, .62, v); p.curve(p.S(y, np.minimum(z, -.78)), RED, 19 * th, a)
        p.tag('arch', p.S(YC - dome(t)[0] - 1.9, -3.6)[0], fade(t, E['arch'] + .3, E['leak'] - .1), E['arch'] + .3)
    r = fade(t, E['rain'], E['crk'] - .2, .5, .4); p.rain(r, (-7., -2., -3.7, 2.1), 4.2, lambda y: .15, 75)
    a = fade(t, E['leak'], E['crk'] - .1); ay, h = dome(t)
    if a > 0:
        for i, (y0, y1) in enumerate(((3.7, YC + ay * .76), (3.9, YC + ay * .92), (4.1, YC + ay * 1.0))): z1 = float(rh(YC)) + h * (.62 - .16 * i); p.flow(p.S(np.linspace(y0, y1, 8), np.linspace(-2.15, z1, 8)), 6, .5, 7, BLUE, a)
        p.label('pipe', (.15, 3.9, -1.75), p.S(6.9, -3.6)[0], a, E['leak'])
    a = fade(t, E['thin'], E['crk'] + .1); top = float(rh(YC)) + h
    if a > 0: q0, q1 = p.S(-6.0, [-.1, top]); p.line([q0, q1], NAVY, 6, a, None, 4); [p.line([(q[0] - 24, q[1]), (q[0] + 24, q[1])], NAVY, 6, a, None, 4) for q in (q0, q1)]; p.line([(q1[0] + 24, q1[1]), p.S(YC - .5, top)[0]], NAVY, 3.5, a * .8, (10, 10), 0); p.tag('thin', (q0[0], q1[1] + 58), a, E['thin'])
    a = fade(t, E['crk'] + .5, E['fall'] + .1, .2, .1)                       # the roof starts to break
    if a > 0:
        ay, h = dome(t); u = eo(t, E['crk'] + .5, 1.6)
        for y0, y1, s_ in ((-1.5, -2.6, 3), (.2, .5, 5), (2.0, 3.1, 8), (-.6, -1.0, 11)): z = np.linspace(outline(t)[1].max() - .012 * (y0 - YC) ** 2 * h, -.1, 9); y = np.linspace(y0, y1, 9) + .16 * vn(z * 3, s_); n = max(2, int(9 * u)); p.line(p.S(y, z)[:n], RED, 6.5, a, None, 3)
    p.dust(E['fall'] + .35, [(RX + 2.8 * math.cos(k), YC + 3. * math.sin(k), -.6) for k in np.arange(0, 6.3, .42)], 2.0, 2.6, 2, 62); p.dust(E['fall'] + .15, [(-.3, YC + k, -1.2) for k in np.arange(-3, 3.1, .8)], 1.6, 1.8, 5, 50)
    a = fade(t, E['fall'] + .9, E['back'] + .1, .4, .2)
    if a > 0: y, z = outline(E['fall'] - .01); q = p.S(y, z); m = np.array([zz < -DP * (1 - sms(RR * .55, RR, abs(yy - YC))) - .5 for yy, zz in zip(y, z)]); i = np.nonzero(~m)[0]; [p.line(g, WH, 6, a * .95, (16, 13), 0) for g in ((q[:i[0]], q[i[-1] + 1:]) if len(i) else (q,))]
    for n, k, at, xy in (('s1', 's1', (-1.3, .3, -.1), (470, 505)), ('s2', 's2', CK, (800, 590)), ('s3', 's3', (-.98, -6.8, 1.2), (235, 1010))): p.label(n, at, xy, fade(t, E[k], E['ask'] - .05), E[k])


def vn(z, s): return np.sin(z * 1.7 + s) + .6 * np.sin(z * 4.1 + s * 2)
CK = (RX + 2.0 * math.cos(4.1), YC + 2.0 * math.sin(4.1), -.05)
