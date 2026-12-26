"""How do you dig a basement beside a building? Diaphragm walls and struts."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '03_deep_excavation'; SEED = 3; FLOOR = -8.6
YL, YH, W, ZB, H = -13.2, 12.2, 14., -15.6, 8.4; LB, LF, RF, RB = -3.9, -3.1, 6.3, 7.1; ZW = -13.; SZ = [-1.2, -4.0, -6.8]; SX = [-.75, -4.9, -9.0, -13.1]; AS = math.radians(50); TS = math.tan(AS); CA, SA = math.cos(AS), math.sin(AS); YT = LF - H / TS; PN = 3.0
zc = lambda y: -10.2 + .25 * np.sin(np.asarray(y) * .7 + 1)
LABELS = dict(**{'in': ('Soil slides in', 'red')}, slurry=('Heavy slurry', 'or'), cage=('Steel cage', 'navy'), conc=('Concrete', ''), wall=('Concrete wall', ''), strut=('Steel strut', 'navy'), slab=('Thick slab', 'navy'), bend=('Walls bend in', 'red'), settle=('Ground settles', 'red'), push=('Soil push', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 38, 22); s.shot('B', (0, -.6, -3.2), 22.8, 17, 9); s.shot('T', (0, -3.2, -.9), 18.6, 21, 10)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1010)
    t = s.say("The building needs the ground. | The new basement needs a hole.", .5); s.head('', 'How do you dig<br>beside a building?', 0, t + .2); s.ev(off=t + .25)
    c = s.move('B', t + .2, 1.15); s.head('Without walls', 'Everything moves', c - .25); t = s.say("Just dig, | and the ground slides in, | and takes the building with it.", c - .1); s.ev(slide=s.cut(1) + .1); s.heads[-1][3] = t + .5
    s.ev(rew=t + .55); s.head('Step 1', 'Walls first', t + .75); t = s.say("So the walls go in first, | from the surface, | before any digging.", t + .85); s.heads[-1][3] = t + .15
    c = s.move('T', t + .1, 1.0); s.head('Step 1', 'Dig a narrow trench', c - .75); t = s.say("A narrow trench, | full of heavy slurry, | so it can't cave in.", c - .3); s.ev(trench=s.cut(0) - .1, slurry=s.cut(1) + .1); s.heads[-1][3] = t + .25
    s.head('Step 1', 'Cage and concrete', t + .35); t = s.say("A steel cage goes in. | Then concrete, from the bottom up, | pushes the slurry out.", max(t + .4, s.E['trench'] + 3.3)); s.ev(cage=s.cut(0), pour=s.cut(1) + .1); s.heads[-1][3] = t + .5
    s.ev(rest=t + .25); c = s.move('B', t + .45, 1.1); s.head('Step 2', 'Dig and brace', c - .3); t = s.say("Now dig, | one level at a time. | And at every level, | brace the walls with steel struts.", c - .1); s.ev(dig=s.cut(0) + .1); s.ev(deep=s.E['dig'] + 5.6); t = max(t, s.E['deep'] - .1); s.heads[-1][3] = t + .3
    s.head('Why struts?', 'Without them', t + .4); t = s.say("Without them, | the walls bend in, | and the ground behind settles.", t + .45); s.ev(out=s.cut(0) + .1, bend=s.cut(1), settle=s.cut(2) + .2); s.ev(back=t + .45); s.heads[-1][3] = t + .5
    s.head('Step 3', 'Close the box', t + .75); t = s.say("At the bottom, | a thick slab locks it all in place.", t + 1.0); s.ev(slab=s.cut(1) - .1); s.heads[-1][3] = t + .35
    c = s.move('A', t + .35, 1.25); s.ev(end=c - .9); s.head('', 'Dig. Brace.<br>Dig again.', c - .3); t = s.say("Dig, brace, dig again. | The building hardly notices.", c - .25, False); s.end = t + 1.7
    s.sound('rumble', s.E['slide'], 2., .34, 7); s.sound('drill', s.E['trench'], 2.4, -41); s.sound('water', s.E['pour'], 2.0, -41); s.sound('drill', s.E['dig'], 5.2, -43)
    for k in ('slurry', 'cage', 'bend', 'settle', 'slab'): s.sound('pop', s.E[k], 620, -30)


def rewound(t): return t < E['rew'] + 1.
def depth(t):
    if rewound(t): return H * (1 - ez(t, E['rew'], .9))
    return sum(2.8 * ez(t, E['dig'] + 1.85 * i, 1.15) for i in range(3))
def slip(t): return 2.1 * ei(t, E['slide'], 1.15) * (1 - ez(t, E['rew'], .7)) if rewound(t) else 0.
def walls(t): """(height share, length share) of the walls."""; k = 1 - ez(t, E['off'], .7); return (k, 1.) if rewound(t) else (ez(t, E['pour'], 1.9), ez(t, E['rest'], 1.0))
def strut(t, i):
    if rewound(t): return 1 - ez(t, E['off'] + .05 * i, .45)
    return pop(t, E['dig'] + 1.85 * i + 1.15, .45) * (1 - ez(t, E['out'] + .06 * i, .35) + ez(t, E['back'] + .08 * i, .4) * (t > E['back']))
def bendk(t): return ez(t, E['bend'], 1.0) * (1 - ez(t, E['back'], .55)) if not rewound(t) else 0.
def bulge(z): return 1.05 * np.exp(-((np.asarray(z) + 6.4) / 3.6) ** 2)
def trough(y): y = np.asarray(y, float); return .62 * np.exp(-((y - LB + 2.4) / 2.6) ** 2) + .52 * np.exp(-((y - RB - 2.4) / 2.6) ** 2) * (y > 0)


class Wall:
    """Diaphragm wall that can grow and bend; the ground behind follows."""
    def __init__(s, name, yb, yf, sgn):
        s.yb, s.yf, s.sg = yb, yf, sgn; s.z = np.linspace(ZW, .12, 34); n = len(s.z); s.xk = [0.] + [q for k in range(1, 5) for q in (-PN * k + .04, -PN * k - .04)] + [-W]; m = len(s.xk); F = []; mi = []; i = np.arange(n - 1)
        q = lambda a, b, j: np.stack([a * n + j, b * n + j, b * n + j + 1, a * n + j + 1], 1); cols = [0, 1] + list(range(2, 2 + m)) + [2 + m, 3 + m]
        F += [q(0, 1, i)]; mi += [0] * (n - 1)                                 # section face: back line 0, front line 1
        for k in range(m - 1): F += [q(2 + k, 3 + k, i)]; mi += [2 if k % 2 else 0] * (n - 1)
        F += [q(2 + m, 3 + m, i)]; mi += [1] * (n - 1); F = np.concatenate(F).tolist(); a, b, c, d = 1 * n - 1, 2 * n - 1, (2 + m) * n - 1, (5 + m) * n - 1; F.append((a, b, c, d)); mi.append(0); s.m = m; s.n = n; s.d = Dyn(name, s.geo(1, 1, 0), F, [C['conc'], C['soil'], C['conc2']], mi); s.o = s.d.o
        import bmesh
    def geo(s, h, l, k):
        z = ZW + (s.z - ZW) * h; u = s.sg * k * bulge(z); X = lambda x, y, zz=z: np.stack([np.full(s.n, x), np.broadcast_to(y, (s.n,)), zz], -1); e = -(PN + (W - PN) * l); b, f = s.yb + u, s.yf + u
        return np.concatenate([X(.02, b), X(.02, f)] + [X(.02 + max(x, e), f) for x in s.xk] + [X(.012, s.yb), X(.012, b), X(e, b)])
    def set(s, h, l, k): vis(s.o, h > .01); s.d.set(s.geo(max(h, .01), l, k))


class Grab:
    """Crawler crane with a trench grab."""
    def __init__(s):
        s.root = r = empty('gr'); P = M['orange']; b = B(); tracks(b, 4.6, 3.0, .7, .95); b.box((0, 0, .7), (2.4, 2.2, .5), M['dark']); b.box((-.9, 0, 1.75), (4.2, 2.7, 1.3), P); b.box((-2.7, 0, 1.8), (.9, 2.9, 1.5), M['dark']); b.box((.75, -.95, 1.95), (1.4, .95, 1.6), P); b.box((.8, -.95, 2.15), (1.42, .98, .85), M['glass'])
        for y in (-.42, .42): b.cyl((1.1, y, 1.5), (6.0, y * .45, 8.5), .10, P, 10)
        for k in range(9): u, v = k / 9, (k + .5) / 9; b.cyl((1.1 + 4.9 * u, -.42 + .23 * u, 1.5 + 7.0 * u), (1.1 + 4.9 * v, .42 - .23 * v, 1.5 + 7.0 * v), .05, P, 6); b.cyl((1.1 + 4.9 * v, .42 - .23 * v, 1.5 + 7.0 * v), (1.1 + 4.9 * (k + 1) / 9, -.42 + .23 * (k + 1) / 9, 1.5 + 7.0 * (k + 1) / 9), .05, P, 6)
        b.cyl((-2.2, 0, 2.4), (6.0, 0, 8.6), .035, M['black'], 6); b.cyl((6.05, -.25, 8.5), (6.05, .25, 8.5), .42, M['steel'], 18); b.build('grm', r, .03); s.cable = rod('cable', .04, M['black'], 8)
        b = B(); b.box((0, 0, 3.1), (.62, 2.5, 3.4), M['mast']); b.box((0, 0, 3.1), (.70, .5, 3.5), P); b.box((0, 0, 1.2), (.66, 2.6, .5), M['dark'])
        for y in (-.68, .68): b.box((0, y, .55), (.64, 1.25, 1.0), M['steel'])
        s.g = b.build('grab', None, .03); s.g.rotation_euler.z = math.pi / 2
    def pose(s, x, y, z): s.root.location = (x, y, 0.02); s.root.rotation_euler.z = -math.pi / 2; s.g.location = (x, y - 6.4, z); bar(s.cable, (x, y - 6.4, z + 4.7), (x, y - 6.4, 8.3))
    def scale(s, k): machine(s.root, k); kit.grow(s.g, k); vis(s.cable, k > .9)


def build():
    global sec, wed, ys, wl, wr, grab, slur, cage, struts, slab, exc, old, old2, dep, carA, carB, gst, lp
    ys = np.unique(np.round(np.concatenate([np.arange(YL, LB, .45), np.arange(LF + .4, RF, .5), np.arange(RB + .3, YH, .45), [YL, LB - .003, LB, LF - .003, LF, RF, RF + .003, RB, RB + .003, YH, YT]]), 3)); n = len(ys); mt = [C['pav'], C['soil'], C['sand']]
    sec = Sec('ground', ys, crv(np.zeros(n)), mt, [C['pav'], C['soil2'], C['grass'], C['asph'], C['soil']], topm, W=W, amp=0., seed=6)
    wy = np.linspace(YT, LF, 26); wed = Sec('wedge', wy, [0 * wy, 0 * wy - .3, -(wy - YT) * TS], [C['pav'], C['soil']], [C['pav'], C['soil']], None, W=W, amp=0.); wl, wr = Wall('wallL', LB, LF, 1), Wall('wallR', RB, RF, -1); grab = Grab()
    old = tower('old', 5.6, 6.2, 7.4, 'brick', 3, 3, 3, shop=True); old2 = tower('old2', 5.4, 5.6, 5.4, 'cream', 2, 3, 3); slur = B().box((-PN / 2 - .16, 0, .5), (PN - .3, LF - LB - .02, 1), C['slurry']).build('slurry'); b = B()
    for y in np.linspace(-.29, .29, 4):
        for x in np.linspace(-.12, -PN + .2, 8): b.cyl((x, y, 0), (x, y, 12.2), .042, C['rebar'], 6) if abs(y) > .2 or x > -.2 else None
    for z in np.arange(.2, 12.2, .42): [b.box((-PN / 2 + .04, y, z), (PN - .3, .05, .05), C['rebar']) for y in (-.31, .31)]; b.box((-.10, 0, z), (.05, .64, .05), C['rebar'])
    cage = b.build('cage'); struts = []
    for i, z in enumerate(SZ):
        b = B(); [b.cyl((x, LF + .45, 0), (x, RF - .45, 0), .27, C['yellow'], 20) for x in SX]
        for x in SX: b.cyl((x, LF + .30, 0), (x, LF + .75, 0), .34, C['steel'], 20); b.cyl((x, RF - .75, 0), (x, RF - .30, 0), .34, C['steel'], 20)
        for y in (LF + .17, RF - .17): b.box((-W / 2 + .02, y, 0), (W, .34, .55), C['navy'])
        o = b.build('strut'); o.location.z = z; struts.append(o)
    slab = B().box((-W / 2, (LF + RF) / 2, 0), (W, RF - LF - .02, 1.1), C['conc']).build('slab'); slab.location = (.03, 0, -H + .55); exc = Excavator('exc', M['yellow']); carA = toycar('carA', '#e8452f'); carB = toycar('carB', '#f7f7f4', True)
    for x, y, k, s_ in ((-1.0, 11.4, 's', .8), (-5.2, 11.3, 'a', .66), (-9.4, 11.3, 'b', .66), (-13.2, 11.3, 'a', .6)): plant(k, x, y, 0, s_)
    m = B(); [m.box((-1.4 - 2.8 * k, 9.0, .02), (1.5, .14, .03), C['line']) for k in range(5)]; m.build('dash'); b = B(); b.box((-W / 2 + .02, 7.42, .05), (W, .55, .16), C['conc2']); b.build('kerb')
    gst = stones(46, YL + .4, YH - .4, -14.9, -.9, lambda y, z: abs(z - float(zc(y))) > .5 and not (LB - .5 < y < LF + .5) and not (RF - .5 < y < RB + .5), None, (.18, .5))


def crv(top): return [top, top - .3 * (ys < LB) - .22 * (ys > RB), zc(ys), np.full(len(ys), ZB)]
def topm(x, y): return np.where((y > LB) & (y < RB), 1, np.where(y > 10.6, 2, np.where(y > 7.6, 3, 0)))


def pose(t):
    D, sl, k = depth(t), slip(t), bendk(t); h, l = walls(t); tr = 0. if rewound(t) else 13. * ez(t, E['trench'], 2.9); on = sl > .001; key = (round(D, 3), on, round(k, 4), round(tr, 3) if t < E['rest'] + 1.2 else -1)
    if key != getattr(sec, 'key', None):
        sec.key = key; pit = (ys >= LF) & (ys <= RF); T = np.where(pit, -D, 0.); st_ = -trough(ys) * k * ((ys < LB) | (ys > RB)); T = T + st_
        if on: T = np.where((ys > YT) & (ys < LF), -(ys - YT) * TS, T)
        dz = np.repeat(T[None], sec.nx, 0)
        if tr > 0:
            m = (ys >= LB) & (ys <= LF - .001); dz[:, m] = np.where((sec.xs > -PN)[:, None], -tr, -tr if l > .5 else 0.) if t < E['rest'] + 1 else -13.
        T0 = dz[0]; c = crv(np.zeros(len(ys))); c[0] = np.zeros(len(ys)); sec.set([c[0], np.minimum(c[1] + st_, T0), np.minimum(c[2] + .35 * st_, T0), c[3]], dz=dz, topm=(lambda x, y: np.where(on & (y > YT) & (y < LF), 4, topm(x, y))))
    vis(wed.o, on); wed.o.location = (-.014, sl * CA, -sl * SA); wl.set(h, l, k); wr.set(h * (l if not rewound(t) else 1) if not rewound(t) else h, l, k)
    th = -R(16.5) * (sl / 2.1) ** 1.1 - R(3.2) * k; pv = YT
    for o, x, y in ((old, -3.6, -8.9), (old2, -10.6, -9.2)): q = Matrix.Rotation(th, 3, 'X') @ Vector((0, y - pv, 0)); o.location = (x, pv + q.y + .25 * sl * CA, q.z - .04 - .22 * k - .06 * sl); o.rotation_euler.x = th
    kg = inout(t, E['trench'] - .55, E['cage'] - .12); a = kg > .02
    if a: u = c01((t - E['trench']) / 3.0); up = (.5 - .5 * math.cos(6.283 * 2.5 * u)) if 0 < u < 1 else (0 if u <= 0 else 1); grab.pose(-1.5, -3.5 + 6.4, mix(1.0, -max(0, tr) + .1, 1 - up) if t > E['trench'] else 1.0)
    grab.scale(kg)
    s_ = 0 if rewound(t) else c01(tr / 1.); top = -.25; ctop = ZW + 13.1 * h; vis(slur, s_ > .02 and ctop < -.3 and not rewound(t)); slur.location = (-.05, (LB + LF) / 2, max(-tr, ctop - .05)); slur.scale.z = max(.01, top - max(-tr, ctop - .05))
    vis(cage, E['cage'] - .5 < t < E['rest'] + .1 and not rewound(t)); u = c01((t - E['cage'] + .5) / 1.75); cage.location = (.045, (LB + LF) / 2, mix(16.5, ZW + .3, 1 - (1 - u) ** 2.2))
    for i, o in enumerate(struts): g = strut(t, i); vis(o, g > .02); o.scale = (1, max(.02, min(1., g)), 1); o.location.y = (LF + RF) / 2 * (1 - o.scale.y)
    g = 1 - ez(t, E['off'], .5) if rewound(t) else ez(t, E['slab'], 1.3); vis(slab, g > .01); slab.scale = (max(.01, g), 1, 1)
    w = inout(t, E['dig'] - .2, E['deep'] - .25)
    if w > .02: digging(exc, -6.8, 2.2, -D + .02, -2.4, (t - E['dig']) * .62, 1, w)
    else: show(exc.root, False)
    u = max(0, t); carA.location = (-4.2 - 1.6 * min(u, 5.5), 9.9, .02); carA.rotation_euler.z = math.pi; kit.grow(carA, 1 - ez(t, 4.8, .5) if t < 7 else pop(t, E['rest'], .4)); carB.location = (-10.8 + (0 if t < 9 else 1.2 * max(0, t - E['slab'] - 1.)), 8.25, .02)
    for o, y, z in gst: vis(o, not (LF < y < RF and z > -D - .35) and not (on and YT < y < LF and z > -(y - YT) * TS - .3))


def overlay(p):
    t = p.t; sl = slip(t); k = bendk(t); dy = (sl * CA, -sl * SA) if E else 0
    a = fade(t, E['slide'] - .3, E['rew'] + .1, .3, .2)                     # an open cut fails
    if a > 0: p.poly(p.S([YT + dy[0], LF + dy[0], LF + dy[0], LF], [dy[1], dy[1], -H, -H]), RED, .20, None, 5, a); p.glow(p.S([YT, LF], [0, -H]), RED, 8, a); q = p.S(np.array([-6.0, -4.3]) + dy[0], np.array([-2.0, -4.1]) + dy[1]); p.arrow(q[0], q[1], RED, 18, a); p.tag('in', p.S(1.7, -2.3)[0], fade(t, E['slide'] + .35, E['rew'] + .1), E['slide'] + .35)
    a = fade(t, E['slurry'], E['cage'] - .05)                               # slurry holds the trench open
    if a > 0:
        p.label('slurry', (-.1, -3.5, -2.2), p.S(-8.2, -2.0)[0], a, E['slurry']); g = eo(t, E['slurry'] + .25, .5)
        tr = 13. * ez(t, E['trench'], 2.9)
        for z in (-3.8, -6.0, -8.2, -10.4):
            g = c01((tr + z - .3) / 1.) * eo(t, E['slurry'] + .25, .5); w = .55 + .055 * -z
            [p.arrow(*p.S([y0, y0 + s_ * w * g], [z, z]), OR, 11, a, 2.4) for y0, s_ in ((LB - .12, -1), (LF + .12, 1))]
    p.label('cage', (.1, -3.3, -1.7), p.S(.6, -3.2)[0], fade(t, E['cage'] + .45, E['rest'] + .15), E['cage'] + .45)
    a = fade(t, E['pour'] + .2, E['rest'] + .15)
    if a > 0: z = ZW + 13 * walls(t)[0]; p.label('conc', (.1, -3.6, max(ZW + .6, z - 1.0)), p.S(-7.8, -9.2)[0], a, E['pour'] + .2); q = p.S(LF + .75, [z - 2.4, z - .2]); p.arrow(q[0], q[1], GR, 14, a * (z < -1.4)); p.flow(p.S([-3.5, -3.3, -2.2, -.4, .6], [-.3, .25, .42, .3, .12], -.6), 9, .55, 8, (.64, .60, .52), a)
    p.label('strut', (-.5, 1.6, SZ[0] + .1), p.S(2.6, 3.0)[0], fade(t, E['dig'] + 1.55, E['out']), E['dig'] + 1.55)
    a = fade(t, E['dig'] + 2.9, E['settle'] + .1, .4, .3)                      # earth pressure on both walls
    if a > 0:
        D = depth(t); g = eo(t, E['dig'] + 2.9, .7)
        for z in np.arange(-1.4, -max(D, 1.5) - .1, -1.55): w = (.75 + .23 * -z) * g; u = float(bulge(z)) * k * .0; [p.arrow(*p.S([y0 - s_ * w, y0], [z, z]), RED, 12, a, 2.4) for y0, s_ in ((LB - .10 + u, 1), (RB + .10 - u, -1))]
        p.tag('push', p.S(-9.7, -5.4)[0], fade(t, E['dig'] + 3.1, E['out'] + .1), E['dig'] + 3.1)
    p.label('bend', (.1, LF + .9, -6.2), p.S(1.6, -3.2)[0], fade(t, E['bend'] + .35, E['back'] + .1), E['bend'] + .35); p.label('settle', (.1, -6.4, -.65), p.S(-9.0, -2.6)[0], fade(t, E['settle'], E['back'] + .1), E['settle'])
    a = fade(t, E['settle'], E['back'] + .1); y = np.linspace(-11.5, LB, 30); p.line(p.S(y, 0 * y + .02), WH, 5, a, (14, 11), 0)
    p.label('slab', (.12, 1.6, -H + .55), p.S(1.6, -11.6)[0], fade(t, E['slab'] + .35, E['end'] + .4), E['slab'] + .35)
    p.dust(E['slide'] + .4, [(-.2 - 1.8 * j, LF + .8 + .3 * (j % 2), -H + .2) for j in range(8)], 1.6, 1.6, 4, 60); p.dust(E['slide'] + .25, [(-.4 - 1.2 * j, YT + .3, .1) for j in range(5)], 1.4, 1.2, 7, 50)
    for i in range(3): p.dust(E['dig'] + 1.85 * i + .3, [(-2. - 2.0 * j, -1.5 + (j % 3) * 2.2, -2.6 * i - 2.) for j in range(6)], 1.1, 1.0, i, 34)
