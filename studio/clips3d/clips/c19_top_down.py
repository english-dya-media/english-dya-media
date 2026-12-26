"""Can you build up and down at once? Top-down construction."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '19_top_down'; SEED = 19; FLOOR = -9.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11., 11., 13.2, -14.; YW, TH, XE = 6.4, .7, -12.; BF = [0., -3.2, -6.4, -9.6]; FH = 2.95; OY0, OY1, OX = 3.0, 5.2, -3.3; CY = (-2.6, 2.2)
l1 = lambda y: -4.4 + .2 * np.sin(np.asarray(y) * .5 + 1); l2 = lambda y: -11.2 + .2 * np.sin(np.asarray(y) * .6)
LABELS = dict(open=('Open pit for months', 'red'), wall=('Concrete wall', ''), col=('Steel column', 'navy'), pile=('Deep pile', ''), slab=('Ground floor', 'navy'), hole=('Soil comes out here', 'or'), prop=('The floor is the prop', 'gr'), up=('Up', 'gr'), down=('Down', 'or'), push=('Soil push', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -2), 32, 34, 20); s.shot('B', (0, 0, -2.5), 24.2, 12, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1130)
    t = s.say("This tower is growing. | So is its basement. | At the same time.", .5); s.ev(both=s.cut(1) - .1); s.head('', 'Can you build up<br>and down at once?', 0, t + .3)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('The usual way', 'Down first, then up', c - .3); t = s.say("Normally, you dig to the bottom first, | and only then build up.", c - .1); s.ev(usual=s.cut(0)); s.heads[-1][3] = t + .3
    s.ev(back=t + .3); s.head('Top-down, step 1', 'Walls and columns', t + .5); t = s.say("Top-down turns that around. | First the walls go in, | and steel columns, standing in deep piles.", t + .6); s.ev(wall=s.cut(1) - .1, col=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Cast the ground floor', t + .4); t = s.say("Then the ground floor is cast, | right on the soil.", t + .45); s.ev(slab=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('Step 3', 'Dig under it', t + .4); t = s.say("Now dig underneath it. | The soil leaves through a hole in the floor.", t + .45); s.ev(dig=s.cut(0) - .1, hole=s.cut(1)); t = max(t, s.E['dig'] + 3.4); s.heads[-1][3] = t + .3
    s.head('The trick', 'Floors are props', t + .4); t = s.say("Each new floor props the walls apart, | so there is no need for struts.", t + .45); s.ev(prop=s.cut(0) - .1); s.heads[-1][3] = t + .3
    s.head('And meanwhile', 'The tower rises', t + .4); t = s.say("One floor down, | one floor up, | again and again.", t + .45); s.ev(d2=s.cut(0) - .1, u1=s.cut(1) - .1); s.ev(b2=s.E['d2'] + 1.5, d3=s.E['d2'] + 2.2, u2=s.E['u1'] + 1.5, b3=s.E['d2'] + 3.8, u3=s.E['u1'] + 3.0); t = max(t, s.E['b3'] + .7); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'Up and down<br>at the same time', c - .3); t = s.say("The tower above | doesn't wait for the basement below.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['wall'], 1.4, -43); s.sound('drill', s.E['dig'], 3.0, -43); s.sound('drill', s.E['d2'], 3.6, -44)
    for k in ('both', 'col', 'slab', 'prop', 'u1', 'u2', 'u3', 'b2'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['rew'] + .9
def dep(t):
    if hk(t): return mix(6.4, 9.6, ez(t, E['both'], 1.4))
    if t < E['back'] + 1: return 9.6 * (1 - ez(t, E['back'], .9))
    return 3.2 * ez(t, E['dig'], 2.6) + 3.2 * ez(t, E['d2'], 1.3) + 3.2 * ez(t, E['d3'], 1.4)
def g0(t): return 1 - ez(t, E['rew'], .5)
def base(t, i):
    """Basement floor i (0 = ground floor)."""
    if hk(t): return g0(t) if i < 3 else 0.
    return ez(t, E['slab'], .9) if i == 0 else ez(t, (0, E['prop'], E['b2'], E['b3'])[i], .7)
def storey(t, j):
    if hk(t): return g0(t) if j < 3 else pop(t, E['both'] + .1, .5) * g0(t)
    return pop(t, E[f'u{j}'], .5)
def wallk(t): return 1. if t < E['back'] + .1 else 1 - ez(t, E['back'], .6) if t < E['back'] + .8 else ez(t, E['wall'], 1.1)
def colk(t): return g0(t) if hk(t) else ez(t, E['col'], 1.0)


def build():
    global sec, ys, walls, floors, bsm, cols, piles, struts, exc, trk, skip, rope, gantry, gst, wk
    CL, WL, SL = lit('conc', .22), lit('conc2', .22), lit('soil2', .30); ys = grid(YL, (-YW,), (YW,), YH, step=.45); mt = [C['pav'], C['fill'], C['soil'], C['clay']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['pav'], C[SL], C['grass']], lambda x, y: np.where((np.abs(y) < YW) & (x > XE), 1, 0), W=W, amp=0., seed=5, xs=list(np.arange(0, 11.9, .8)) + [-XE - .003, -XE + .003, W])
    b = B(); [b.box((XE / 2 + .02, s_ * (YW + TH / 2), .5), (-XE, TH, 1), C[WL]) for s_ in (-1, 1)]; b.box((XE - TH / 2 + .02, 0, .5), (TH, 2 * YW + 2 * TH, 1), C[WL]); walls = b.build('walls'); floors = []; bsm = []; X = (-.32, -4.3, -8.2, -11.6)
    for j in range(3):
        b = B(); b.box((-5.95, 0, FH - .15), (11.9, 2 * YW - .2, .30), C['conc']); [b.box((x, y, (FH - .3) / 2), (.40, .40, FH - .3), C[WL]) for x in X for y in (-5.9, *CY, 5.9)]; b.box((-11.85, 0, FH / 2 - .1), (.12, 2 * YW - .4, FH - .3), C[lit('cream', .38)])
        for k in range(5): b.box((-11.76, -4.9 + 2.45 * k, FH * .52), (.10, 1.4, 1.35), C[lit('sky', .30)])
        for y in (-YW + .12, YW - .12): b.box((-5.95, y, .55), (11.6, .10, .9), C['sky']); b.box((-5.95, y, 1.75), (11.6, .06, 1.5), C['glass']) if False else None
        o = b.build('storey'); o.location.z = FH * j + .02; floors.append(o)
    for i, z in enumerate(BF):
        b = B(); h = .42 if i < 3 else .8
        if i < 3: b.box((XE / 2, (-YW + OY0) / 2, 0), (-XE, OY0 + YW, h), C[CL]); b.box((XE / 2, (OY1 + YW) / 2, 0), (-XE, YW - OY1, h), C[CL]); b.box(((OX + XE) / 2, (OY0 + OY1) / 2, 0), (OX - XE, OY1 - OY0, h), C[CL])
        else: b.box((XE / 2, 0, 0), (-XE, 2 * YW, h), C[CL])
        o = b.build('bfloor'); o.location = (.035, 0, z - h / 2 + .045); bsm.append(o)
    b = B(); [b.box((x + .20, y, 0.5), (.34, .34, 1), C['navy']) for x in X[:3] for y in CY]; cols = b.build('cols'); b = B(); [b.cyl((x + .20, y, 0), (x + .20, y, 1), .62, C['conc'], 24) for x in X[:3] for y in CY]; piles = b.build('piles'); b = B()
    for z in (-2.4, -6.0): [b.cyl((x, -YW + .1, z), (x, YW - .1, z), .24, C['yellow'], 16) for x in (-.4, -4.4, -8.6)]; [b.box((XE / 2, s_ * (YW - .16), z), (-XE, .3, .5), C['yellow']) for s_ in (-1, 1)]
    struts = b.build('struts'); exc = Excavator('exc', M['yellow']); trk = Tipper('trk', M['white'], M['orange']); skip = B().prism([(-.7, .75), (-.5, 0), (.5, 0), (.7, .75)], -.6, .6, C['red']).ball((0, 0, .72), (.62, .54, .30), C['soil2'], 14, 6).build('skip'); rope = rod('rope', .035, M['black'], 6); b = B(); b.box((-3.6, 4.1, 2.35), (8.4, .22, .28), C['yellow']); [b.box((x, 4.1 + s_ * 1.35, 1.15), (.16, .16, 2.3), C['yellow']) for x in (.35, -3.55) for s_ in (-1, 1)]; [b.box((x, 4.1, 2.25), (.16, 2.86, .18), C['yellow']) for x in (.35, -3.55)]; gantry = b.build('gantry')
    for o, x, y in ((tower('n1', 4.6, 3.2, 5.2, 'terra', 2, 3, 2, hut=False, shop=True), -2.8, -9.1), (tower('n2', 5.0, 3.2, 7.4, 'sky', 3, 3, 2, hut=False), -9.0, -9.2), (tower('n3', 4.8, 3.2, 6.2, 'brick', 3, 3, 2, hut=False, shop=True), -3.4, 9.2), (tower('n4', 4.6, 3.2, 4.4, 'cream', 2, 3, 2, hut=False), -9.4, 9.2)): o.location = (x, y, 0)
    gst = stones(42, YL + .3, YH - .3, ZB + .4, -.9, lambda y, z: abs(z - float(l1(y))) > .3 and abs(z - float(l2(y))) > .3 and abs(abs(y) - YW - TH / 2) > .7, None, (.14, .40), .9); wk = [worker(f'w{k}', k) for k in range(3)]


def crv(T): return [T, T - .28, np.minimum(T - .28, l1(ys)), np.minimum(T - .28, l2(ys)), np.full(len(ys), ZB)]


def pose(t):
    D = dep(t); k = round(D, 3)
    if k != getattr(sec, 'key', None):
        sec.key = k; in_ = np.abs(ys) < YW; T = np.where(in_, -D, 0.); dz = np.zeros((sec.nx, sec.n)); dz[sec.xs > XE] = T; c = crv(T); c[0] = np.zeros(len(ys)); c[1] = np.where(in_ & (D > .02), T - .002, c[1]); sec.set(c, dz=dz); [vis(o, not (abs(y) < YW + .1 and z > -D - .3)) for o, y, z in gst]
    w = wallk(t); zspan(walls, -12.6 * w, .02, w > .02); ck = colk(t); zspan(cols, -9.7 * ck - .3, .0, ck > .02); zspan(piles, -9.7 - 3.6 * ck, -9.7, ck > .05); vis(piles, ck > .05)
    for i, o in enumerate(bsm): a = base(t, i); yscale(o, a)
    for j, o in enumerate(floors): a = storey(t, j + 1); vis(o, a > .02); o.scale = (1, max(a, .02) if hk(t) and t > E['rew'] else 1, max(a, .02))
    a = ez(t, E['rew'] + .35, .5) * (1 - ez(t, E['back'] - .05, .35)); yscale(struts, a)
    # excavator below the floor, skip through the hole
    for q0, q1, k_ in ((E['dig'] + .35, E['dig'] + 3.1, 0), (E['d2'] + .15, E['d2'] + 1.5, 1), (E['d3'] + .1, E['d3'] + 1.7, 2)):
        if q0 - .1 < t < q1 + .4: e = inout(t, q0, q1 + .3, .3, .25); break
    else: e = 0.
    if e > .02: digging(exc, -5.4, -1.2, -D + .02, math.pi / 2 - .2, (t - E['dig']) * .7, 1, e * .52)
    else: show(exc.root, False)
    g = inout(t, E['dig'] - .1, E['end'] + .2, .4, .3) if not hk(t) else 0.; kit.grow(gantry, g); kt = inout(t, E['dig'], E['end'] + .1, .4, .3) if not hk(t) else 0; trk.pose(-7.9, 4.2, .03, 0, 0, .5 * c01((t - E['dig'] - 1.6) / 2)); machine(trk.root, kt * .60)
    on = E['dig'] + .6 < t < E['b3'] and not hk(t); u = (t - E['dig'] - .6) / 1.7; f = u % 1; z = mix(-D + .1, 1.0, ez(f, .08, .5)) if f < .75 else 1.0; x = mix(-1.5, -7.6, ez(f, .55, .3)) if f < .9 else -7.6; q = (1 - ez(f, .88, .1)) * c01(f * 12); vis(skip, on and q > .03); skip.scale = (max(q, .03) * .9,) * 3; skip.location = (x, 4.1, z); bar(rope, (x, 4.1, 2.3), (x, 4.1, z + .8 * .9), on and q > .5)
    for i, (o, x, y, z, a, b) in enumerate(((wk[0], -.7, -4.2, 0, E['slab'] + .6, E['end'] + 9), (wk[1], -1.2, .3, BF[1], E['prop'] + .6, E['end'] + 9), (wk[2], -.8, -4.4, FH, E['u1'] + .6, E['end'] + 9))): kit.grow(o, 1.1 * pop(t, a, .35) if t > E['back'] else 0); o.location = (x, y, z + .03); o.rotation_euler.z = .5 * i


def overlay(p):
    t = p.t; D = dep(t)
    p.tg('open', (0, -4.2), E['usual'] + .3, E['back'] + .1)
    p.lab('wall', (.1, -YW - .35, -5.6), (-8.6, -7.4), E['wall'] + .6, E['dig'] - .1); p.lab('col', (.4, CY[1] + .0, -6.2), (4.6, -7.6), E['col'] + .7, E['dig'] - .1); p.lab('pile', (.6, CY[0], -11.4), (-6.2, -12.6), E['col'] + .8, E['dig'] - .1)
    p.lab('slab', (.1, -1.0, -.1), (-1.2, 2.1), E['slab'] + .6, E['dig'] + .1); p.lab('hole', (.0, 4.1, -.1), (6.6, 4.3), E['hole'] - .1, E['prop'])
    a, b = E['prop'] + .4, E['d2'] - .1
    for z in (-1.1, -2.1, -3.1, -4.4, -5.6): w = .9 + .20 * -z; p.ar((-YW - TH - .1 - w, z), (-YW - TH - .08, z), a, b, RED, 14); p.ar((YW + TH + .1 + w, z), (YW + TH + .08, z), a, b, RED, 14)
    f = fade(t, a + .4, b)
    if f > 0: q = p.S([-YW + .1, YW - .1], [BF[1] - .2] * 2, .1); g = eo(t, a + .4, .6); m = q.mean(0); p.glow([mix(m, q[0], g), mix(m, q[1], g)], GR, 10, f * .9)
    p.tg('prop', (-1.6, -4.4), a + .5, b)
    a, b = E['u1'] - .1, E['end'] + .1; f = fade(t, E['d2'], b, .3, .3); p.tag('down', p.S(-9.0, -10.0)[0], f, E['d2'] + .1); q = p.S([-9.0, -9.0], [-6.6, -9.0]); p.arrow(q[0], q[1], OR, 20, f); f = fade(t, a, b, .3, .3); q = p.S([8.0, 8.0], [8.4, 10.3], -1.); p.arrow(q[0], q[1], GR, 20, f * 0); p.tg('up', (0, FH * (1 + ez(t, E['u2'], .5) + ez(t, E['u3'], .5)) + .9), a + .2, b)
