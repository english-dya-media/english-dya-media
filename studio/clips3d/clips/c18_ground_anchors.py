"""What holds a wall with no props? Prestressed ground anchors."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '18_ground_anchors'; SEED = 18; FLOOR = -8.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, H = -13.2, 9.2, 13., -13., 8.4; T0 = .55; ZA = [-2.1, -4.7, -7.1]; PT = [3.3, 5.9, H]; AN = R_ = math.radians(20); CA, SA = math.cos(AN), math.sin(AN); LF, LT = 6.6, 12.0; YW = -4.75
l1 = lambda y: -3.4 + .2 * np.sin(np.asarray(y) * .5 + 1); l2 = lambda y: -10.6 + .2 * np.sin(np.asarray(y) * .6)
LABELS = dict(push=('Soil push', 'red'), slip=('Wants to slide', 'red'), stab=('Stable ground', 'gr'), rod=('Drill rod', 'navy'), strand=('Steel strands', 'navy'), grout=('Grout', 'or'), fix=('Grips the ground', 'gr'), free=('Free to stretch', 'blue'), jack=('Jack', 'red'), pull=('Pulled tight', 'navy'), test=('Test load', 'red'), work=('Working load', 'gr'), load=('Load', 'a'), time=('Time', 'a'))
def along(i, s, x=.05): return (x, T0 + .25 - s * CA, ZA[i] - s * SA)


def timeline(s):
    s.shot('A', (-6, 0, -4), 31, 32, 21); s.shot('B', (0, -2.0, -4.2), 22.4, 12, 7); s.shot('C', (0, -3.0, -3.3), 15.2, 12, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1080)
    t = s.say("This pit has no props. | So what stops the wall from falling in?", .5); s.head('', 'What holds a wall<br>with no props?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('The load', 'Soil pushes', c - .3); t = s.say("The soil behind it pushes, | harder with depth.", c - .1); s.ev(push=s.cut(0) - .1); s.heads[-1][3] = t + .3
    s.head('Step 1', 'Drill past the wedge', t + .4); t = s.say("The answer hides behind the wall. | Drill a long, sloping hole, | past the soil that wants to slide.", t + .45); s.ev(wedge=s.cut(0), drill=s.cut(1) - .2, past=s.cut(2)); t = max(t, s.E['drill'] + 2.6); s.heads[-1][3] = t + .3
    c = s.move('C', t + .25, 1.0); s.head('Step 2', 'Grout the far end', c - .5); t = s.say("Slide in steel strands, | and grout only the far end.", c - .4); s.ev(strand=s.cut(0) - .1, grout=s.cut(1)); t = s.say("That end grips stable ground. | The rest stays free, | and stretches like a spring.", t + .5); s.ev(fix=s.cut(0), free=s.cut(1), spring=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Step 3', 'Pull it tight', t + .4); t = s.say("When the grout is hard, | a jack pulls the strands tight, | and locks them against the wall.", t + .45); s.ev(jack=s.cut(0), pull=s.cut(1), lock=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Step 3', 'And test it', t + .4); t = s.say("Every anchor is tested, | with more load than it will carry in service.", t + .45); s.ev(test=s.cut(0)); s.heads[-1][3] = t + .4
    c = s.move('B', t + .4, 1.0); s.ev(dig=c - .5); s.head('Step 4', 'Dig deeper, repeat', c - .4); t = s.say("Then dig deeper, | and do it again.", c - .2); s.ev(d2=s.E['dig'] + 2.4); t = max(t, s.E['dig'] + 4.9); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', "It doesn't wait<br>for the soil", c - .3); t = s.say("A nail waits for the soil to move. | An anchor doesn't.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['drill'], 2.4, -41); s.sound('water', s.E['grout'], 1.6, -43); s.sound('drill', s.E['dig'], 3.6, -44)
    for k in ('push', 'strand', 'fix', 'jack', 'pull', 'test'): s.sound('pop', s.E[k], 620, -30)


def pit(t):
    if t < E['rew'] + 1: return mix(H, PT[0], ez(t, E['rew'], .9))
    return PT[0] + (PT[1] - PT[0]) * ez(t, E['dig'], 1.3) + (PT[2] - PT[1]) * ez(t, E['d2'], 1.3)
def anc(t, i):
    """Growth of anchor row i: (rod out, strands, grout, locked)."""
    if t < E['rew'] + .9: k = 1 - ez(t, E['rew'] + .08 * i, .5); return 0, k, k, k > .5
    if i == 0: return ez(t, E['drill'], 2.3), ez(t, E['strand'], 1.0), ez(t, E['grout'], 1.4), t > E['lock']
    a = E[('dig', 'd2')[i - 1]] + 1.1; return ez(t, a, .5), ez(t, a + .35, .5), ez(t, a + .6, .5), t > a + 1.0


def build():
    global sec, ys, wall, waler, rows, rig, exc, jack, twr, gst, wk, heads, car
    ys = grid(YL, (-.003,), (T0 + .003,), YH, step=.45); mt = [C['pav'], C['fill'], C['soil'], C['clay']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['pav'], C['soil2'], C['asph'], C['grass']], lambda x, y: np.where(y > T0, 1, np.where((y < -1.2) & (y > -4.4), 2, np.where(y < -12.2, 3, 0))), W=W, amp=0., seed=5, step=.8)
    b = B(); b.box((-W / 2 + .025, T0 / 2, -5.6), (W, T0, 11.6), C['conc']); [b.box((-2.4 * k + .6, T0 / 2, -5.6), (.05, T0 + .04, 11.5), C['conc2']) for k in range(1, 6)]; wall = b.build('wall'); rows = []; heads = []
    for i, z in enumerate(ZA):
        w = B().box((-W / 2 + .03, T0 + .16, 0), (W, .30, .46), C['navy']).build('waler'); w.location.z = z; b = B()
        for k in range(5): m = Matrix.Rotation(-AN, 3, 'X'); b.box((-.02 - 2.6 * k, T0 + .36, 0), (.62, .12, .62), C['steel'], m); b.cyl((-.02 - 2.6 * k, T0 + .36, .02), (-.02 - 2.6 * k, T0 + .36 + .34 * CA, .02 + .34 * SA), .17, C['yellow'], 16)
        h = b.build('heads'); h.location.z = z; g = rod('gr', .30, C['grout'], 18); f = rod('free', .115, C['blue'], 14); st_ = rod('strand', .065, C['white'], 10); d = rod('drill', .10, M['steel'], 14); rows.append((w, h, g, f, st_, d))
    rig = AnchorRig(); exc = Excavator('exc', M['yellow']); b = B(); b.cyl((0, 0, 0), (0, 0, 1.15), .30, C['red'], 22); b.cyl((0, 0, -.12), (0, 0, 0), .36, C['steel'], 22); b.cyl((0, 0, 1.15), (0, 0, 1.75), .17, C['steel'], 18); b.cyl((0, 0, 1.75), (0, 0, 1.95), .24, C['yellow'], 18); jack = b.build('jack'); twr = tower('twr', 5.2, 5.4, 4.5, 'terra', 2, 3, 3, shop=True, hut=False); twr.location = (-4.4, -8.4, 0); car = toycar('car', '#e8452f')
    t2 = tower('tw2', 4.6, 4.6, 5.6, 'cream', 3, 2, 3, hut=False); t2.location = (-10.2, -9.0, 0); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-1.0, -12.6, 'a', .5), (-7.6, -12.6, 'c', .5), (-11.6, -12.7, 's', .7))]; fence('fen', -W + .4, -.3, -.5, 0, 1.0, 'red'); wk = [worker(f'w{k}', k) for k in range(2)]
    gst = stones(46, YL + .3, YH - .3, ZB + .4, -.9, lambda y, z: abs(z - float(l1(y))) > .3 and abs(z - float(l2(y))) > .3 and not (-.4 < y < T0 + .4) and all(abs((z - q) - (y - T0) * math.tan(AN)) > .62 for q in ZA), None, (.14, .40), .9)


def crv(T): return [T, T - .28, np.minimum(T - .28, l1(ys)), np.minimum(T - .28, l2(ys)), np.full(len(ys), ZB)]


def pose(t):
    D = pit(t); k = round(D, 3)
    if k != getattr(sec, 'key', None):
        sec.key = k; T = np.where(ys > T0, -D, 0.); dz = np.repeat(T[None], sec.nx, 0); c = crv(T); c[0] = np.zeros(len(ys)); c[1] = np.where(ys > T0, T - .002, c[1]); sec.set(c, dz=dz); [vis(o, not (y > T0 and z > -D - .3)) for o, y, z in gst]
    for i, (w, h, g, f, st_, d) in enumerate(rows):
        r, s_, gk, lk = anc(t, i); on = s_ > .02; wk_ = (1 if t > E['drill'] - .6 else 0) if i == 0 else (1 if r > .01 else 0); hk = t < E['rew'] + .9; q = s_ if hk else pop(t, E['drill'] - .6, .4) if i == 0 else pop(t, E[('dig', 'd2')[i - 1]] + 1.0, .35); vis(w, q > .02); w.scale = (1, max(q, .02), max(q, .02)); w.location.y = (T0 + .01) * (1 - max(q, .02)); vis(h, lk or (i == 0 and t > E['jack'])); h.scale = (1, 1, 1)
        rr = r if not (on and s_ > .9) else 0; bar(d, along(i, -1.6 if i == 0 else 0), along(i, LT * r), r > .02 and s_ < .98 and not hk); L = LT * s_; bar(st_, along(i, -.7 if not lk else -.35, .13), along(i, L, .13), on); bar(f, along(i, .1), along(i, min(L, LF)), on and L > .3); bar(g, along(i, LF), along(i, LF + (LT - LF) * gk), gk > .02)
    kr = inout(t, E['drill'] - .7, E['strand'] + .1, .4, .35); rig.pose(-1.12, T0 + 3.75, -PT[0] + .02, -math.pi / 2, AN); machine(rig.root, kr * .92)
    kj = pop(t, E['jack'] + .1, .4) * (1 - ez(t, E['dig'] - .2, .35)); st = .40 * ez(t, E['pull'], .9); q = Vector(along(0, -.72 - st, .02)); vis(jack, kj > .02); jack.scale = (kj,) * 3; jack.location = along(0, -.40, .02); jack.rotation_euler = (-(math.pi / 2 - AN), 0, 0); jack.scale.z = kj * (1 + .22 * st / .4)
    ke = inout(t, E['dig'] - .3, E['d2'] + 1.5, .4, .35)
    if ke > .02: digging(exc, -6.6, 5.6, -D + .02, math.pi, (t - E['dig']) * .62, 1, ke * .85)
    else: show(exc.root, False)
    for i, (o, x, y) in enumerate(zip(wk, (-.9, -2.6), (T0 + 2.3, T0 + 5.2))): kit.grow(o, 1.15 * inout(t, E['strand'] - .1 + .15 * i, E['dig'] - .2, .35, .3)); o.location = (x, y, -PT[0] + .02); o.rotation_euler.z = math.pi * (1.1 if i else 1.0) - math.pi / 2 * 0 + math.pi / 2
    drive(car, -10.5 + 1.8 * (t % 5.4), -2.8, .02, W, 0, 1, 2.4)


def overlay(p):
    t = p.t; D = pit(t); a, b = E['push'], E['wedge'] + .4
    f = fade(t, E['push'], b, .3, .3)
    if f > 0:
        for z in np.arange(-.7, -PT[0] - .05, -.95): w = .7 + .42 * -z; p.ar((-.15 - w, z), (-.12, z), a, b, RED, 14)
    p.tg('push', (-3.6, .95), a + .2, E['wedge'] + .2)
    a, b = E['wedge'], E['lock']; f = fade(t, a, b, .4, .4)
    if f > 0: p.poly(p.S([YW, 0, 0], [0, 0, -H]), RED, .17, None, 5, f); q = p.S([YW, 0], [0, -H]); p.line(q, RED, 7, f, (20, 13), 0)
    p.tg('slip', (-2.2, -1.15), a + .2, E['strand'] - .2); p.tg('stab', (-9.4, -8.6), E['past'], E['strand'] + .4); p.lab('rod', (.1, T0 - 3.0, ZA[0] - 3.2 * math.tan(AN)), (-7.4, -1.6), E['drill'] + 1.0, E['strand'] - .1)
    p.lab('strand', along(0, 3.4), (-5.6, -.9), E['strand'] + .7, E['fix']); p.lab('grout', along(0, 9.4), (-6.8, -7.4), E['grout'] + .6, E['fix'])
    a, b = E['fix'], E['jack'] - .1; p.lab('fix', along(0, 9.4), (-6.8, -7.4), a, b); f = fade(t, a, b)
    if f > 0:
        for s_ in np.arange(7.4, 11.9, 1.1):
            for e in (-1, 1): q = np.array(along(0, s_))[1:] + e * 1.15 * np.array([-SA, CA]) * -1; r = np.array(along(0, s_))[1:] + e * .36 * np.array([-SA, CA]) * -1; v = p.S([q[0], r[0]], [q[1], r[1]]); p.arrow(v[0], mix(v[0], v[1], eo(t, a, .5)), GR, 14, f, 2.4)
    a = E['free']; f = fade(t, a, E['test'] - .1)
    if f > 0:
        st = .30 * ez(t, E['spring'], .5) * math.sin(max(0, t - E['spring']) * 5) if t < E['pull'] else .55 * ez(t, E['pull'], .9); s_ = np.linspace(.4, LF - .1, 150); n = 11; ph = 2 * math.pi * n * (s_ - .4) / (LF - .5); am = .30; Y = T0 + .25 - s_ * CA; Z = ZA[0] - s_ * SA; k = 1 + 0 * st; q = p.S(Y - SA * am * np.sin(ph + 0), Z + CA * am * np.sin(ph), .16); p.line(q, BLUE, 7, f, None, 4)
    p.lab('free', along(0, 3.4), (-5.4, -.8), a + .1, E['jack'] + .2); p.lab('jack', (.1, T0 + 1.35, ZA[0] + .45), (2.9, .4), E['jack'] + .4, E['test'] - .1)
    a, b = E['pull'], E['test'] - .1; f = fade(t, a, b); u = np.array(along(0, -2.5)); v = np.array(along(0, -4.3)); q = p.S([u[1], v[1]], [u[2], v[2]], .3); p.arrow(q[0], mix(q[0], q[1], eo(t, a, .6)), RED, 20, f)
    a, b = E['lock'], E['test'] - .1
    for z in (-.9, -1.75, -2.6): p.ar((T0 + 1.5 if False else T0 + .95, z + .28), (T0 + .05, z), a, b, NAVY, 0.01)
    a = fade(t, E['test'], E['dig'] + .1)                                    # load test
    if a > 0:
        g = p.plot(560, 1010, 450, 400, a, 'time', 'load'); T_ = [0, .12, .16, .30, .34, .48, .52, .66, .70, .84, .88, 1.]; L_ = [0, .27, .27, .5, .5, .72, .72, .95, .95, .62, .62, .62]; u = eo(t, E['test'] + .2, 2.4); m = np.linspace(0, u, 70); p.line(g([0, 1], [.62, .62]), GR, 5, a, (14, 10), 0); p.line(g(m, np.interp(m, T_, L_)), RED, 9, a, None, 4); q = g(.30, .72 + .08); p.tag('work', g(.66, .34)[()], a * c01((u - .1) * 5)); p.tag('test', g(.62, 1.10)[()], a * c01((u - .6) * 6))
