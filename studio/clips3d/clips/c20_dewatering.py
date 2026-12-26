"""How do you dig below groundwater? Wells, drawdown, neighbours, recharge, uplift."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '20_dewatering'; SEED = 20; FLOOR = -6.2; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, H, YP, XE = -11.6, 11.6, 13., -13.4, 6.0, 3.9, -9.6; ZW, YWL, YR = -2.1, 5.5, 7.1; HS = 9.4
l2 = lambda y: -11.4 + .18 * np.sin(np.asarray(y) * .6 + 1)
LABELS = dict(wt=('Water table', 'blue'), sand=('Wet sand', ''), well=('Pumped well', 'navy'), cone=('Pulled down', 'blue'), dry=('Dry pit', 'gr'), sett=('Settles', 'red'), rech=('Recharge well', 'gr'), up=('Water lifts', 'blue'), flt=('Floats!', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -4), 32, 34, 20); s.shot('B', (0, .3, -3.6), 23.4, 12, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1090)
    t = s.say("Dig a hole here, | and it turns into a lake.", .5); s.ev(dig0=.25, fill=s.cut(1) - .15); t = max(t, 3.6); s.head('', 'How do you dig<br>below groundwater?', 0, t + .3)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('The problem', 'Water in every gap', c - .3); t = s.say("Below this line, | every gap in the sand is full of water.", c - .1); s.ev(wt=s.cut(0)); s.heads[-1][3] = t + .3
    s.head('Step 1', 'Wells first', t + .4); t = s.say("So wells are drilled around the pit, | deeper than the pit itself.", t + .45); s.ev(well=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Pull the water down', t + .4); t = s.say("Pumps run day and night, | and the water table bends down | around every well.", t + .45); s.ev(pump=s.cut(0) + .3); t = s.say("Where the cones join, | the pit stays dry.", t + .4); s.ev(join=s.cut(0), dig=s.cut(0) - .1, dry=s.cut(1) + .5); s.heads[-1][3] = max(t, s.E['dig'] + 2.2) + .2; t = s.heads[-1][3]
    s.head('Next door', 'The ground settles', t + .1); t = s.say("But next door, | the ground loses the water that helped carry it, | and settles.", t + .15); s.ev(sett=s.cut(1) + .2); s.heads[-1][3] = t + .3
    s.head('The fix', 'Give some water back', t + .4); t = s.say("So some of the water goes back, | through wells between the pit and the houses.", t + .45); s.ev(rech=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('One more thing', "Don't stop too soon", t + .4); t = s.say("And the pumps can't stop | until the building is heavy enough. | Or it floats.", t + .45); s.ev(box=s.cut(0) - .3, stop=s.cut(1) + .3, flt=s.cut(2) - .1); s.heads[-1][3] = t + .7
    s.ev(heavy=t + .7); c = s.move('A', t + .7, 1.2); s.ev(end=c - .9); s.head('', 'First the water,<br>then the soil', c - .3); t = s.say("First move the water. | Then move the soil.", c - .25, False); s.end = t + 1.7
    s.sound('water', s.E['fill'], 1.8, -36); s.sound('drill', s.E['well'], 1.4, -43); s.sound('water', s.E['pump'], 5.0, -44); s.sound('drill', s.E['dig'], 2.0, -44); s.sound('water', s.E['stop'], 2.4, -39)
    for k in ('wt', 'well', 'rech', 'sett', 'flt'): s.sound('pop', s.E[k], 620, -30)


def depth(t):
    if t < E['rew'] + 1: return H * ez(t, E['dig0'], 1.5) * (1 - ez(t, E['rew'], .85))
    return H * ez(t, E['dig'], 1.9)
def draw(t):
    """(drawdown share, recharge share)."""
    return ez(t, E['pump'], 2.6) * (1 - .93 * ez(t, E['stop'], 1.3)), ez(t, E['rech'] + .6, 1.4) * (1 - ez(t, E['stop'], 1.3))
def zwt(y, t):
    """Level of the water table along the section."""
    a, b = draw(t); y = np.asarray(y, float); s = 2.62 * sum(np.maximum(0, np.log(14.5 / np.sqrt((y - q) ** 2 + 1.0))) for q in (-YWL, YWL)); return ZW - a * s + b * a * 4.0 * np.exp(-((y - YR - 1.1) / 1.75) ** 2) + b * a * 2.2 * sms(9, 11, y)
def lift(t): return 1.05 * ez(t, E['flt'], .9) * (1 - ez(t, E['heavy'], .7))
def sett(t): return .55 * ez(t, E['sett'], 1.5)


def build():
    global sec, ys, pw, wells, rwell, hs, exc, box, bld, sheet, gst, wk, pipes, rpipe
    ys = grid(YL, (-YP,), (YP,), YH, step=.45); mt = [C['topsoil'], C['sand'], C['clay']]; SL = lit('sand2', .18); sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['grass'], C[SL], C['pav']], lambda x, y: np.where((np.abs(y) < YP) & (x > XE), 1, np.where(np.abs(y) < 6.4, 2, 0)), W=W, amp=0., seed=5, xs=list(np.arange(0, -XE - .1, .8)) + [-XE - .003, -XE + .003] + list(np.arange(-XE + .8, W, .8)) + [W])
    pw = Water('pit', np.linspace(-YP, YP, 24), np.full(24, -H), -XE - .01, level=-H + .1); b = B()
    for s_ in (-1, 1): [b.box((-.31 - .62 * k, s_ * (YP + .06 + .05 * (k % 2)), -3.55), (.60, .14, 7.6), C['steel'] if k % 2 else C['navy']) for k in range(15)]
    sheet = b.build('sheet'); wells = []; pipes = []
    for s_ in (-1, 1):
        b = B(); b.cyl((0, 0, -10.4), (0, 0, .55), .17, C['navy'], 16); [b.cyl((0, 0, z), (0, 0, z + .16), .20, C['blue'], 16) for z in np.arange(-10.2, -7.2, .34)]; [(b.cyl((-3.6 * k, 0, 0), (-3.6 * k, 0, .55), .17, C['navy'], 14), b.box((-3.6 * k, 0, .72), (.55, .5, .42), C['red'])) for k in range(4)]; o = b.build('well'); o.location = (.02, s_ * YWL, 0); wells.append(o)
        P = rug([(0, s_ * YWL, .75), (0, s_ * (YWL + .5), .72), (-.1, s_ * 8.0, .22), (-.1, s_ * 11.4, .16)] if s_ < 0 else [(-10.8, YWL, .75), (-11.4, YWL - .4, .5), (-11.8, 0, .2), (-11.8, -11.4, .16)], 30); pipes.append(tube('pipe', P, .11, 'blue'))
    b = B(); b.cyl((0, 0, -8.6), (0, 0, .5), .16, C['green'], 16); [b.cyl((0, 0, z), (0, 0, z + .16), .19, C['white'], 16) for z in np.arange(-8.4, -4.6, .34)]; [(b.cyl((-3.6 * k, 0, 0), (-3.6 * k, 0, .5), .16, C['green'], 14), b.box((-3.6 * k, 0, .6), (.44, .40, .3), C['green'])) for k in range(4)]; rwell = b.build('rwell'); rwell.location = (.02, YR, 0)
    rpipe = tube('rpipe', rug([(0, YWL, .95), (0, YWL + .5, 1.25), (0, YR - .4, 1.15), (0, YR, .62)], 24), .09, 'blue'); hs = [house('h1', 4.6, 3.8, 2.7, 'cream', 'roof'), house('h2', 4.4, 3.8, 2.6, 'sage', 'slate')]; exc = Excavator('exc', M['yellow']); b = B(); L = -XE - .5
    b.box((-L / 2, 0, .32), (L, 2 * YP - .3, .64), C[lit('conc', .15)]); [b.box((-L / 2, s_ * (YP - .37), 3.0), (L, .44, 6.0), C[lit('conc', .15)]) for s_ in (-1, 1)]; b.box((-L + .2, 0, 3.0), (.4, 2 * YP - .4, 6.), C[lit('conc2', .2)]); box = b.build('box'); bld = tower('bld', 8.6, 7.2, 5.4, 'sky', 2, 4, 4, shop=True, hut=False); wk = worker('wk', 1)
    for x, y, k, s_ in ((-10.6, -9.2, 'a', .7), (-4.2, -10.4, 'c', .6), (-1.4, -9.0, 's', .7), (-7.8, -8.0, 't', .7), (-12.2, 3.0, 'f', .6)): plant(k, x, y, 0, s_)
    gst = stones(24, YL + .3, YH - .3, ZB + .4, -.9, lambda y, z: abs(z - float(l2(y))) > .3 and not (abs(y) < YP + .3 and z > -H - .4) and abs(abs(y) - YWL) > .5 and abs(y - YR) > .5, None, (.12, .30), 1.2)


def crv(T): return [T, T - .26, np.minimum(T - .3, l2(ys)), np.full(len(ys), ZB)]


def pose(t):
    D = depth(t); s = sett(t); k = round(D, 3), round(s, 3)
    if k != getattr(sec, 'key', None):
        sec.key = k; T = np.where(np.abs(ys) < YP, -D, 0.); st_ = -s * sms(7.2, 9.3, ys); dz = np.repeat(st_[None], sec.nx, 0); dz[sec.xs > XE] += T; c = crv(T + st_); c[0] = np.zeros(len(ys)); c[1] = np.where((np.abs(ys) < YP) & (D > .02), T - .002, c[1]); sec.set(c, dz=dz)
    early = t < E['rew'] + 1; lv = mix(-H + .05, ZW, ez(t, E['fill'], 1.5)) if early else (mix(-H - .1, -H + .05 + 1.0 * lift(t) / 1.05, 1) if lift(t) > .02 else -H - 1); vis(pw.o, (early and D > 1.0 and t > E['fill'] and lv > -D + .04) or lift(t) > .03); early and pw.level(min(lv, 0), np.full(24, -D + .01)); (not early) and lift(t) > .03 and pw.level(lv, np.full(24, -H + .01))
    vis(sheet, True) if early or t > E['well'] else vis(sheet, False); q = (1 - ez(t, E['rew'] + .1, .7)) if early else ez(t, E['well'] + .5, .8); vis(sheet, q > .02); sheet.location.z = 7.9 * (1 - q) if False else 0; sheet.scale.z = max(q, .02)
    w = ez(t, E['well'], 1.1)
    for i, o in enumerate(wells): vis(o, w > .02); o.scale = (1, 1, max(w, .02))
    [vis(o, t > E['pump'] - .2) for o in pipes]; r = ez(t, E['rech'], .8); vis(rwell, r > .02); rwell.scale = (1, 1, max(r, .02)); vis(rpipe, t > E['rech'] + .6)
    e = inout(t, .15, 2.1, .3, .3) if early else inout(t, E['dig'] - .15, E['dig'] + 2.3, .35, .3)
    if e > .02: digging(exc, -4.8, .9, -D + .02, math.pi, (t - (E['dig0'] if early else E['dig'])) * .7, 1, e * .72)
    else: show(exc.root, False)
    b = ez(t, E['box'], 1.0); vis(box, b > .02); box.location = (.04, 0, -H + .02 + lift(t)); box.scale.z = max(b, .02); g = ez(t, E['heavy'] + .5, .8); vis(bld, g > .02); bld.location = (-4.7, 0, .03); bld.scale = (1, 1, max(g, .02))
    th = R(4.2) * s / .55
    for o, x, dy in ((hs[0], -3.4, 0), (hs[1], -9.6, .1)): o.location = (x, HS + dy, -.72 * s); o.rotation_euler.x = 0 + th * .8
    kit.grow(wk, 1.15 * inout(t, E['dig'] + 2.1, E['box'], .35, .3)); wk.location = (-1.2, -1.2, -H + .03)


def overlay(p):
    t = p.t; D = depth(t); a, b = draw(t); lf = lift(t)
    f = fade(t, E['wt'] - .3, E['end'] + .4, .5, .5)
    if f > 0:
        y = np.linspace(YL, YH, 90); z = zwt(y, t); inp = np.abs(y) < YP + .15
        if lf > .02 or (D > 1.5 and a < .9): [p.water(y[m], z[m], f, 7.5, -11.3, None, .10, .03, .85) for m in (y < -YP - .1, y > YP + .1)]; D > 1.5 and lf > .02 and None
        else: p.water(y, z, f, 7.5, -11.3, None, .10, .03 * (1 - a) + .01, .85)
        q = p.S(-9.7, float(zwt(-9.7, t)))[0]; p.poly([(q[0] - 21, q[1] - 40), (q[0] + 21, q[1] - 40), (q[0], q[1] - 7)], WH, 1, BLUE, 5, f)
    p.tg('wt', (-8.1, ZW + 1.0), E['wt'], E['pump'] + .3); p.tg('sand', (-8.0, -6.4), E['wt'] + .5, E['pump'] + .3); p.lab('well', (.2, YWL, -8.6), (8.6, -9.6), E['well'] + .7, E['pump'] + .6)
    f = fade(t, E['pump'], E['stop'] + .2, .5, .4)
    if f > 0:
        for s_ in (-1, 1): p.flow(p.S([s_ * YWL] * 2, [-9.6, .5], .3), 9, .30, 6, (.62, .85, 1.), f); [p.stream(p.S([s_ * YWL + u * 2.9, s_ * YWL + u * .3], [z, -8.7], .1), 3, .45, 40, 5, BLUE, f * .8, .3 * i) for i, (u, z) in enumerate(((-1, -9.6), (1, -9.6), (-1, -10.6), (1, -10.6)))]
    y = np.linspace(YL, YH, 90); g = fade(t, E['pump'] + .4, E['rech'], .5, .4); p.line(p.S(y, 0 * y + ZW), BLUE, 5, g, (16, 12), 3); f = fade(t, E['pump'] + .8, E['dig'] + .4)
    for q in (-1.3, 1.3): p.ar((q, ZW - .3), (q, -5.0), E['pump'] + .8, E['dig'] + .3, BLUE, 18)
    p.tg('cone', (0, ZW + .95), E['pump'] + 1.0, E['dig'] + .2); p.tg('dry', (.6, -2.3), E['dry'], E['box'])
    p.ar((HS, -1.2), (HS, -3.0), E['sett'], E['rech'] + .6, RED, 20); p.tg('sett', (HS - .3, -4.0), E['sett'] + .2, E['rech'] + .4)
    p.lab('rech', (.2, YR, -6.4), (8.6, -9.6), E['rech'] + .6, E['stop'] + .3); f = fade(t, E['rech'] + .8, E['stop'] + .2, .4, .4)
    if f > 0: p.flow(p.S([YR] * 2, [.4, -7.6], .3), 7, .30, 6, (.62, .85, 1.), f); [p.stream(p.S([YR, YR + 2.6 * s_], [-6.4 + .5 * i, -6.8 + .9 * i], .1), 3, .45, 38, 5, BLUE, f * .8, .4 * i) for i in (0, 1, 2) for s_ in (1,)]
    for q in (-2.6, 0, 2.6): p.ar((q, -8.3), (q, -6.35 + .9 * lf), E['stop'] + .3, E['heavy'] + .5, BLUE, 20)
    p.tg('up', (0, -9.2), E['stop'] + .5, E['heavy'] + .4); p.tg('flt', (0, 1.9), E['flt'] + .1, E['heavy'] + .2)
