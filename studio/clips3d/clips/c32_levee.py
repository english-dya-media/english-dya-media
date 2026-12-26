"""Three ways a river breaks a levee: overtopping, soaking and slump, underseepage with sand boils; sandbag ring; lasting fixes."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '32_levee'; SEED = 32; FLOOR = -2.2; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.6, -5.6; H = 3.4; CIR = (3.71, 5.79, 5.91); YT, YCR = 4.9, -1.7; RB = 6.3; LN, LF, LO = -.7, 2.75, 3.58
prof = lambda y: np.interp(y, [YL, -9.6, -8.4, -8.0, -2.6, -1.0, 4.4, YH], [-2.1, -2.1, 0, 0, H, H, 0, 0])
SEEP = [(-10.4, -1.7), (-9.4, -2.5), (-5, -3.0), (0, -2.9), (4.6, -2.4), (RB - .1, -1.5), (RB, -.5), (RB, .15)]
LABELS = dict(town=('Town', ''), riv=('River', 'blue'), over=('Over the top', 'red'), eat=('The back is eaten away', 'red'), soak=('Soaked soil', 'blue'), slump=('Slump', 'red'), under=('Water goes underneath', 'blue'), boil=('Sand boil', 'red'), ring=('Sandbag ring', 'navy'), back=('Pushes back', 'gr'), wide=('Wider', 'gr'), wall=('Cutoff wall', 'navy'), drain=('Drain', 'blue'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 31, 33, 20); s.shot('B', (0, 0, -.6), 22.4, 11, 9); s.shot('C', (0, 5.0, -.4), 12.6, 12, 12)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (3.4, ZB)], 34, 980)
    t = s.say("A levee is a wall of soil | between the river and the town. | A flood can break it in three ways.", .5); s.ev(rise=s.cut(1) - .4); s.head('', 'Three ways a river<br>breaks a levee', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('One', 'Over the top', c - .3); t = s.say("One. | The water runs over the top, | and eats the back of the levee away.", c); s.ev(over=s.cut(1) - .5, eat=s.cut(2) - .1); t = max(t, s.E['eat'] + 2.3); s.heads[-1][3] = t + .2
    s.ev(r1=t + .2); s.head('Two', 'Soaked through', t + .6); t = s.say("Two. | The flood stays for days. | The soil soaks up water, | gets weak, | and slumps.", t + .9); s.ev(soak=s.cut(1) - .2, slump=s.cut(4) - .1); t = max(t, s.E['slump'] + 1.4); s.heads[-1][3] = t + .2
    s.ev(r2=t + .2); s.head('Three', 'From below', t + .6); t = s.say("Three. | The water goes underneath, | and boils up behind the levee, | carrying sand with it.", t + .9); s.ev(under=s.cut(1) - .2, boil=s.cut(2), sand=s.cut(3) - .1); s.heads[-1][3] = t + .5
    c = s.move('C', t + .4, 1.0); s.head('First aid', 'A ring of sandbags', c - .4); t = s.say("That's why you see rings of sandbags. | They don't stop the water. | They let it rise, | until it pushes back.", c - .1); s.ev(ring=s.cut(0) + .2, up=s.cut(2) - .1, back=s.cut(3) - .1); s.heads[-1][3] = t + .5
    c = s.move('B', t + .5, 1.0); s.ev(r3=c - .9); s.head('The lasting fix', 'Wider, deeper, drier', c - .4); t = s.say("The lasting fix: | make it wider, | cut the water off below, | and drain the back.", c - .1); s.ev(wide=s.cut(1) - .1, wall=s.cut(2) - .1, drain=s.cut(3) - .1); s.heads[-1][3] = t + .6
    c = s.move('A', t + .6, 1.2); s.ev(end=c - .9); s.head('', 'One weak point<br>is enough', c - .3); t = s.say("The river only needs | one weak point.", c - .25, False); s.end = t + 1.8
    s.sound('water', s.E['rise'], 2.6, -36); s.sound('rain', .3, 4.6); s.sound('water', s.E['over'], 5.0, -34); s.sound('rumble', s.E['eat'] + .3, 1.8, .26); s.sound('rumble', s.E['slump'], 1.8, .40, 8); s.sound('water', s.E['under'], 5.0, -42); s.sound('water', s.E['up'], 1.8, -40); s.sound('rumble', s.E['wide'], .9, .2); s.sound('drill', s.E['wall'], 1.2, -42); s.sound('water', s.E['drain'], 2.0, -42)
    for k in ('over', 'soak', 'slump', 'boil', 'ring', 'back', 'wide', 'wall', 'drain'): s.sound('pop', s.E[k], 620, -30)


def level(t): return LN + (LF - LN) * ez(t, E['rise'], 2.2) + (LO - LF) * ez(t, E['over'] - .5, 1.0) * (1 - ez(t, E['r1'], .7))
def erode(t): return ez(t, E['eat'], 2.4) * (1 - ez(t, E['r1'], .6))
def slump(t): return ei(t, E['slump'], 1.0) * (1 - ez(t, E['r2'], .6))
def cutback(y, e): a = mix(4.3, -1.75, e); return np.where(y > a, np.minimum(prof(y), np.interp(y, [a, a + .5, 4.6, 6.0], [float(prof(a)), .45 - .2 * e, -.30 * e, 0])), prof(y)) if e > 0 else prof(y)
def wet(y, t):
    """Water line inside the levee as the flood soaks in."""
    u = ez(t, E['soak'], 3.6) * (1 - ez(t, E['r2'] + .2, .5)); L = level(t); a = float(np.interp(L, [0, H], [-8.0, -2.6])); b = mix(a + .3, 4.5, u); q = np.clip((np.asarray(y) - a) / (b - a), 0, 1); return np.minimum(prof(y) - .02, L - (L + .5) * q ** 1.7), u


def build():
    global slip, riv, sheet, ys, hs, plants, bags, rw, boil, wks, berm, wall, dr, pipe, gst, sy
    ys = np.unique(np.round(np.concatenate([grid(YL, -9.6, -8.4, -8.0, -2.6, -1.0, 4.4, YH, step=.35), np.arange(-1.9, 6.1, .16)]), 4)); mt = [C['topsoil'], C['soil'], C['clay2'], C['sand'], C['rock']]; tm = lambda x, y: np.where(y < -8.2, 1, np.where((y > -2.3) & (y < -1.2), 2, 0))
    slip = Slip(ys, prof, CIR, YCR, YT, W, ZB, mt, [C['grass'], C['sand2'], C['stone']], tm, lay=[lambda y: 0 * y - .02, lambda y: 0 * y - 1.25 + .05 * np.sin(y), lambda y: 0 * y - 3.9 + .12 * np.sin(y * .6)]); y = np.linspace(YL + .004, -2.4, 50); riv = Water('river', y, prof(y) - .05, W, level=LN)
    sy = np.linspace(-2.7, 8.4, 90); sheet = Sec('sheet', sy, [prof(sy) - .5, prof(sy) - .52], [C['water']], [C['water']], None, W=W - .02, amp=0., x0=.012, step=.7)
    hs = [house('h1', 3.6, 2.9, 2.4, 'cream', 'roof'), house('h2', 3.8, 2.9, 2.6, 'sage', 'slate')]; hs[0].location = (-2.9, 9.7, -.02); hs[1].location = (-8.6, 9.6, -.02); plants = [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-5.6, 10.6, 'a', .6), (-11.6, 10.6, 'f', .66), (-5.4, 8.7, 's', .7))]
    b = B(); r = np.random.default_rng(4)
    for k in range(4):
        n = 9
        for i in range(n + (0 if k % 2 else 1)):
            a = math.pi / 2 + math.pi * (i + (.5 if k % 2 else 0)) / n; b.box((1.32 * math.cos(a), 1.32 * math.sin(a), .13 + .23 * k), (.30, .46, .22), C['cream' if (i + k) % 2 else 'stone'], Matrix.Rotation(a + float(r.uniform(-.06, .06)), 3, 'Z'))
    bags = b.build('bags', None, .07); rw = halfcyl('rw', 1.17, 'water', 28); n = 15; V = [(q * math.cos(a), q * math.sin(a), z) for q, z in ((.82, 0), (.13, .40)) for a in np.linspace(math.pi / 2, math.pi * 1.5, n)]; boil = add('boil', nmesh('boil', V, [(i, i + 1, i + 1 + n, i + n) for i in range(n - 1)] + [tuple(range(n, 2 * n)), (0, n, 2 * n - 1, n - 1)], [C['sand']], None, [True] * (n - 1) + [False] * 2)); wks = [worker('w1', 1), worker('w2', 2)]
    berm = extrude2('berm', [(-1.02, H), (4.2, .02), (7.3, .02)], .03, -W + .02, 'fill', 'grass'); wall = B().box((-W / 2 + .03, 0, -.5), (W - .04, .30, 1), C['steel']).build('wall'); dr = extrude2('dr', [(6.7, -.95), (7.9, -.95), (7.9, .12), (6.7, .12)], .045, -W + .02, 'stone', 'stone'); pipe = B().cyl((.10, 7.3, -.55), (-.3, 7.3, -.55), .30, C['navy'], 24).cyl((.13, 7.3, -.55), (.09, 7.3, -.55), .20, C['blue'], 24).build('pipe')
    gst = stones(44, YL + .3, YH - .3, ZB + .4, 2.9, lambda y, z: z < float(prof(y)) - .5 and min(abs(z), abs(z + 1.25), abs(z + 3.9)) > .22 and not (abs(y + 1.8) < .3), None, (.12, .34), .9)


def pose(t):
    e = erode(t); s = slump(t); L = level(t)
    if e > 0:
        k = round(e, 4)
        if k != getattr(slip, 'ek', None):
            slip.ek = k; T = cutback(ys, e); c = slip.crv(False); f = 1 - sms(4.5, 8.5, -slip.sec.xs); base_ = prof(ys); dz = base_[None] + (T - base_)[None] * f[:, None]; q = np.minimum(T - .001, prof(ys) - .28); slip.sec.set([np.zeros(len(ys)), q] + [np.minimum(q - .001 * (i + 1), v) for i, v in enumerate(c[2:])], dz=dz, topm=lambda x, y: np.where((y > mix(4.3, -1.75, e)) & (y < 5.6) & (-x < 7.5), 1, np.where(y < -8.2, 1, np.where((y > -2.3) & (y < -1.2), 2, 0)))); slip.on = None
    elif getattr(slip, 'ek', None): slip.ek = None; slip.sec.set(slip.crv(False), dz=0., topm=slip.sec.tm); slip.on = False
    if e <= 0: slip.turn(.24 * s)
    riv.level(L); f = c01((t - E['over'] - .25) / 1.0); on = E['over'] + .25 < t < E['r1'] + .5; vis(sheet.o, on)
    if on: T = cutback(sy, e); front = mix(-1.0, 8.6, f); dn = 1 - ez(t, E['r1'], .45); z = T + np.where(sy < front, .085, -.4) - .5 * (1 - dn); X = -sheet.xs; q = 1 - sms(4.5, 8.5, X); P = prof(sy); dz = (P[None] + (T - P)[None] * q[:, None]) + np.where(sy < front, .085, -.4)[None] - .5 * (1 - dn); sheet.set([np.zeros(len(sy)), z - .05], dz=dz)
    a = ez(t, E['boil'], 1.6) * (1 - ez(t, E['r3'], .5)); kit.grow(boil, a); boil.location = (.02, RB, 0); u = ez(t, E['ring'], .9) * (1 - ez(t, E['r3'], .5)); axis_(bags, u); bags.location = (.0, RB, 0); w = .16 + .66 * ez(t, E['up'], 1.9); rw.location.x = .015; rw.location.y = RB; zspan(rw, .01, w * (1 - ez(t, E['r3'], .4)), t > E['ring'] + .7 and t < E['r3'] + .4)
    for o, (x, y, h_) in zip(wks, ((-2.6, RB - 1.7, .4), (-2.9, RB + 1.6, 2.6))): kit.grow(o, inout(t, E['ring'] - .3, E['r3'] + .3, .4, .4)); o.location = (x, y, max(0, float(prof(y)))); o.rotation_euler.z = h_
    axis_(berm, ez(t, E['wide'], 1.0)); k = ez(t, E['wall'], 1.2); wall.location = (0, -1.8, 3.1); vis(wall, k > .02); wall.scale.z = max(k, .02) * 7.4; k = ez(t, E['drain'], .7); axis_(dr, k); vis(pipe, k > .9)
    for o, y, z in gst:
        q = slip.pt(y, z) if s > 1e-3 and slip.inside(y, z) else (y, z); o.location = (0, float(q[0]), float(q[1])); vis(o, z < float(cutback(np.array([y]), e)[0]) - .3)


def overlay(p):
    t = p.t; e = erode(t); s = slump(t); L = level(t); p.rain(fade(t, .1, E['over'] - .6, .4, .6), (-9, .2, YL, YH), 8.2, lambda y: max(float(prof(y)), L if y < -2.6 else -9), 90, 3)
    f = fade(t, .9, E['over'] - 1.6, .4, .3); p.tag('riv', p.px([(-3, -9.2, 3.9)])[0], f, .9); p.tag('town', p.px([(-5, 8.6, 4.9)])[0], f, 1.2)
    f = fade(t, E['over'] + .3, E['r1'] + .2, .3, .3); y = np.linspace(-4.2, 8.4, 50); T = cutback(y, e); T = np.where(y < -2.4, L, T); g = c01((t - E['over'] - .25) / 1.0); n = max(3, int(50 * g)); [p.stream(p.S(y[:n], T[:n] + .06 + .05 * i, .1), 7, .55, 56, 7, (.93, .98, 1.), f, .33 * i) for i in range(2)]
    p.tg('over', (-3.6, 5.6), E['over'] + .4, E['eat'] + .2); p.lab('eat', (.1, mix(3.4, -.6, e), 1.0), (3.6, 5.3), E['eat'] + .3, E['r1'] + .1); f = fade(t, E['eat'] + .2, E['r1'] + .1); r = np.random.default_rng(3); a = mix(4.3, -1.75, e)
    for i in range(26): v = (t * .7 + r.uniform()) % 1; yy = a + .4 + v * 5; p.dot(p.S(yy, float(cutback(np.array([yy]), e)[0]) + .12 + .3 * math.sin(v * 3.1) * r.uniform(0, 1))[0], r.uniform(5, 9), (.62, .42, .26), f * min(1, v * 6, (1 - v) * 4), 2)
    y = np.linspace(-8., 5., 70); z, u = wet(y, t); f = fade(t, E['soak'], E['r2'] + .3, .3, .4) * (1 - .55 * s); m = z > -.04; m.sum() > 2 and p.water(y[m], z[m], f, 3.2, -.05, None, wave=0.); p.tg('soak', (-1.2, 1.3), E['soak'] + 1.4, E['slump'] + .1)
    an = np.linspace(YCR, YT, 50); f = fade(t, E['slump'] - .3, E['r2'] + .1, .3, .3); p.glow(p.S(an, CIR[1] - np.sqrt(np.maximum(CIR[2] ** 2 - (an - CIR[0]) ** 2, 0))), RED, 6, f); p.lab('slump', (.1, 3.6, 1.0), (4.6, 5.0), E['slump'] + .5, E['r2']); p.dust(E['slump'] + .3, [(-.4 - 1.3 * j, 4.9 - .4 * (j % 3), .3) for j in range(8)], 1.3, 1.2, 4, 52)
    blk = ez(t, E['wall'] + .4, .7); f = fade(t, E['under'], 1e9, .5) * (1 - blk) * (1 - .55 * ez(t, E['back'], .8) * (t < E['r3'])) * (1 - ez(t, E['end'], .5)); Q = np.array(SEEP); k = np.linspace(0, 7, 60)[:max(4, int(60 * eo(t, E['under'], 1.8)))]; q = p.S(np.interp(k, range(8), Q[:, 0]), np.interp(k, range(8), Q[:, 1])); [p.stream(q + (0, 13 * (i - 1)), 9, .20, 54, 8, (.13, .47, .80), f, .33 * i) for i in range(3)]
    p.lab('under', (.1, -.6, -2.9), (-5.4, -4.7), E['under'] + .7, E['ring'] - .4); p.lab('boil', (.1, RB, .4), (6.0, 3.6), E['boil'] + .3, E['ring'] + .1); f = fade(t, E['sand'], E['r3'] + .1, .4, .4) * (1 - .8 * ez(t, E['back'], 1.)); r = np.random.default_rng(8)
    for i in range(24): v = (t * .9 + r.uniform()) % 1; a, h = r.uniform(-1, 1), r.uniform(.5, 1.1); wl = 1 - .6 * ez(t, E['up'], 1.6); p.dot(p.S(RB + a * .75 * v, .35 + h * 4 * v * (1 - v) * .75 * wl)[0], r.uniform(4, 8), (.80, .62, .34), f * min(1, v * 8, (1 - v) * 5), 2)
    f = fade(t, E['boil'], E['r3'], .4, .4) * (1 - .7 * ez(t, E['back'], 1.)); [p.stream(p.S([RB + .1 * i, RB + .12 * i, RB + .3 * i], [-1.2, 0, .55]), 2, .9, 34, 6, (.35, .70, .95), f, .4 * i) for i in (-1, 0, 1)]
    p.lab('ring', (.1, RB + 1.35, .6), (8.4, 2.9), E['ring'] + .5, E['back'] - .1); p.ar((RB, 2.6), (RB, .98), E['back'], E['r3'] + .1, GR, 24); p.tg('back', (RB - .2, 3.2), E['back'] + .2, E['r3'] + .1)
    p.lab('wide', (.1, 4.6, .7), (5.2, 4.4), E['wide'] + .5, E['end']); p.lab('wall', (.2, -1.8, -1.9), (-6.4, -4.4), E['wall'] + .6, E['end']); p.lab('drain', (.2, 7.3, -.6), (7.6, -3.0), E['drain'] + .4, E['end']); f = fade(t, E['wall'] + .7, E['end'] + .3, .4, .4); k = np.linspace(0, 2.72, 20); q = p.S(np.interp(k, range(8), Q[:, 0]), np.interp(k, range(8), Q[:, 1])); p.stream(q, 4, .16, 50, 8, (.13, .47, .80), f)
    f = fade(t, E['drain'] + .4, E['end'] + .3, .4, .4); [p.stream(p.S([-.8, 3.0, 6.9, 7.3], [1.4 - .7 * i, .5 - .4 * i, -.35, -.55]), 4, .24, 44, 6, (.20, .56, .86), f, .4 * i) for i in range(2)]
