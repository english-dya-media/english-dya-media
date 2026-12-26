"""Why is a trench so dangerous? Relaxation, crack, slab, trench box."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '11_trench_collapse'; SEED = 11; FLOOR = -3.7
YL, YH, W, ZB, D, TW = -8.6, 8.6, 11., -7.6, 3.6, 1.0; YC, YM, ZC = 2.35, 1.62, -1.55; XS = -4.6; FY = -4.55; ARM = 2.25
l1 = lambda y: -2.3 + .14 * np.sin(np.asarray(y) * .9 + 1); l2 = lambda y: -5.6 + .16 * np.sin(np.asarray(y) * .8)
LABELS = dict(gone=('Support is gone', 'red'), crack=('Crack', 'red'), slab=('Slab', 'red'), m3=('1 m³ of soil', 'or'), t1=('about 1.8 tonnes', ''), car=('Small car', 'navy'), t2=('about 1 tonne', ''), slope=('Safe slope', 'gr'), box=('Steel trench box', 'navy'), keep=('Keep clear', 'red'), lad=('Ladder', 'gr'))


def timeline(s):
    s.shot('A', (-5, 0, -3), 24, 36, 23); s.shot('B', (0, .15, -1.75), 13.4, 15, 9); s.shot('S', (0, -3.9, .1), 11.6, 14, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1010)
    t = s.say("This trench has stood for an hour. | It can fail in a second.", .5); s.ev(boom=s.cut(1) + .35); s.head('', 'Why is a trench<br>so dangerous?', 0, t + .45)
    s.ev(rew=t + .5); c = s.move('B', t + .5, 1.1); s.head('The cause', 'The support is gone', c - .3); t = s.say("When you dig, | you take away the soil | that held the walls up.", c - .1); s.ev(take=s.cut(1) - .1, hold=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('First sign', 'A crack behind the edge', t + .4); t = s.say("The ground relaxes, | and a crack opens behind the edge.", t + .4); s.ev(crack=s.cut(1) - .1); t = s.say("Then a slab breaks off, | with almost no warning.", t + .4); s.ev(slab=s.cut(0) + .45); s.heads[-1][3] = t + .3
    s.ev(clear=t + .35); c = s.move('S', t + .3, 1.0); s.head('How heavy?', 'Heavier than a car', c - .4); t = s.say("One cubic meter of soil | weighs more than a small car.", c - .2); s.ev(cube=s.cut(0) - .3, tip=s.cut(1) + .1); s.heads[-1][3] = t + .5
    c = s.move('B', t + .5, 1.0); s.ev(off=c - .9); s.head('The fix', 'Slope it or shield it', c - .3); t = s.say("So cut the sides back to a safe slope. | Or put in a steel box, | and work inside it.", c - .1); s.ev(slope=s.cut(0) + .5, box=s.cut(1) - .35, men=s.cut(2) + .05); s.heads[-1][3] = t + .3
    s.head('And always', 'Keep the edge clear', t + .4); t = s.say("Keep the soil pile and the machines | away from the edge. | And always leave a ladder close by.", t + .45); s.ev(keep=s.cut(0) - .1, away=s.cut(1) - .1, lad=s.cut(2) + .1); s.heads[-1][3] = t + .35
    c = s.move('A', t + .35, 1.2); s.ev(end=c - .9); s.head('', 'First the box.<br>Then the people.', c - .3); t = s.say("First the box. | Then the people.", c - .2, False); s.end = t + 1.8
    s.sound('rumble', s.E['boom'], 1.8, .42, 12); s.sound('rumble', s.E['slab'], 1.8, .36, 9)
    for k in ('crack', 'cube', 'slope', 'box', 'lad'): s.sound('pop', s.E[k], 620, -30)
    s.sound('rumble', s.E['tip'] + .25, .8, .22)


def fall(t):
    """(slab slide 0..1, rubble 0..1) of the running collapse."""
    for a, b in ((E['boom'], E['rew'] + .15), (E['slab'], E['clear'] + .1)):
        if a <= t < b + .8: k = 1 - ez(t, b, .7); return ei(t, a, .62), ez(t, a + .28, .55) * k, k
    return 0., 0., 0.
def cutk(t): return ez(t, E['slope'], .9) * (1 - ez(t, E['box'] - .55, .7))


def build():
    global sec, ys, slab, rub, box, men, pipe, pile, exc, lad, gst, plank, wed, cube, car, scar, dash, carB, bits
    ys = grid(YL, -4.6, -3.0, (-TW,), (TW,), YC, 3.0, 4.6, YH, step=.16); ys = np.unique(np.round(np.concatenate([ys, [YC - .003, YC + .003]]), 4)); mt = [C['topsoil'], C['soil'], C['soil2'], C['clay']]
    sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['grass'], C['fill'], C['soil2'], C['pav'], C['asph']], topm, W=W, amp=0., seed=5, step=.4); q = [(TW, 0), (YC, 0), (YC, ZC), (YM, -2.55), (TW, -3.2)]; slab = extrude('slab', q, .015, XS, 'soil2', .05); y = np.linspace(-TW + .01, YC - .02, 26); rub = Sec('rubble', y, [0 * y - 2., 0 * y - D - .02], [C['fill']], [C['fill']], None, W=-XS - .2, amp=.18, seed=9, x0=.02, step=.3); b = B()
    for s_ in (-1, 1): b.box((-2.35, s_ * .85, 1.35), (4.7, .10, 2.7), C['steel']); [b.box((x, s_ * .785, 1.35), (.12, .05, 2.66), C['navy']) for x in np.arange(-.25, -4.6, -1.05)]
    for x in (-.35, -4.3): [b.cyl((x, -.80, z), (x, .80, z), .075, C['yellow'], 14) for z in (.95, 2.3)]
    box = b.build('box', None, .015); men = [worker(f'm{k}', k) for k in range(2)]; b = B(); b.cyl((0, 0, .33), (-W + .6, 0, .33), .30, C['conc'], 26); b.cyl((.012, 0, .33), (.0, 0, .33), .22, C['hole'], 26); pipe = b.build('pipe')
    pile = heap('pile', 5.0, 2.5, 1.35, 'fill'); exc = Excavator('exc', M['yellow']); lad = ladder('lad', 4.6); gst = stones(40, YL + .3, YH - .3, ZB + .5, -.5, lambda y, z: abs(z - float(l1(y))) > .25 and abs(z - float(l2(y))) > .25, None, (.10, .30), .7)
    b = B(); b.box((0, 0, 0), (1.5, 2 * ARM + 2.6, .13), C['wood']); plank = b.build('plank', None, .02); wed = extrude('wedge', [(-.55, 0), (.55, 0), (.06, .72), (-.06, .72)], .7, -.7, 'red', .03); wed.location = (-1.3, FY, 0); cube = B().box((0, 0, .5), (1., 1., 1.), C['soil2']).build('cube', None, .05); car = toycar('small', '#2f7fc4'); car.scale = (.80,) * 3
    h = house('house', 4.2, 4.0, 2.7, 'cream', 'roof'); h.location = (-8.1, -5.9, 0); dash = dashes(6.7, W); carB = toycar('carB', '#e8452f'); [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-4.4, -7.7, 'a', .55), (-10.2, -3.0, 'c', .5), (-5.0, -4.9, 's', .5), (-6.0, -2.5, 't', .5))]; r = np.random.default_rng(4); bits = pebbles(18, ((-3.6, -.1), (-.6, 1.6), (0, 0)), (.16, .42), 5, 'fill')


def crv(T): T = np.broadcast_to(T, (len(ys),)); return [T, np.minimum(T, -.26), np.minimum(T, l1(ys)), np.minimum(T, l2(ys)), np.full(len(ys), ZB)]
def topm(x, y): return np.where(np.abs(y) < TW + .01, 2, np.where(y > 5.0, np.where(y < 8.3, 4, 0), np.where(y > 4.6, 3, 0)))
def prof(t, x0=True):
    """Ground line across the trench."""
    a = np.abs(ys); w = max(.002, 3.6 * cutk(t)); T = np.where(a < TW + w, -D + np.clip((a - TW) / w, 0, 1) * D, 0.); return np.minimum(T, 0)


def pose(t):
    sl, ru, k = fall(t); ck = cutk(t); key = (round(ck, 4), sl > .001 or ru > .001, round(k, 3))
    if key != getattr(sec, 'key', None):
        sec.key = key; T = prof(t); dz = np.repeat(T[None], sec.nx, 0)
        if key[1]: sc_ = np.where((ys > TW) & (ys < YC), np.interp(ys, [TW, YM, YC], [-3.2, -2.55, ZC]), 9.); m = sec.xs > XS; dz[m] = np.minimum(dz[m], sc_ * np.where(sc_ < 5, k, 1)[None]) if k > 0 else dz[m]
        c = crv(dz[0]); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz, topm=(lambda x, y: np.where((np.abs(y) < TW + 3.6 * ck) & (ck > .01), 2, np.where((y > TW) & (y < YC) & (x > XS) & key[1], 2, topm(x, y)))))
    on = 0 < sl and k > .98 and ru < .72; vis(slab, on); slab.location = (0, -.62 * sl, -1.35 * sl); slab.rotation_euler.x = .30 * sl
    vis(rub.o, ru > .02)
    if ru > .02:
        kk = (round(ru, 3),)
        if kk != getattr(rub, 'key', None): rub.key = kk; y = rub.ys; top = np.interp(y, [-TW, -.2, .8, YC], [-2.45, -2.15, -1.9, -1.72]); top = -D + (top + D) * ru; base = np.where(y < TW, -D, np.interp(y, [TW, YM, YC], [-3.2, -2.55, ZC])) - .02; rub.set([np.maximum(top, base + .02), base])
    for i, o in enumerate(bits): x, y, _ = o.location; kit.grow(o, o['s'] * c01((ru - .45) / .3)); o.location.z = float(np.interp(y, [-TW, -.2, .8, YC], [-2.45, -2.15, -1.9, -1.72])) - .02 + .1 * (i % 3 == 0)
    g = pop(t, E['cube'], .45) * (1 - ez(t, E['off'], .5)); tl_ = mix(-.17, .17, ez(t, E['tip'], .75)) + .025 * math.sin(max(0, t - E['tip'] - .7) * 11) * math.exp(-3 * max(0, t - E['tip'] - .7)) * (t > E['tip'] + .7)
    for o, y0, z0, k_ in ((plank, 0, .78, 1.), (cube, ARM, .85, 1.), (car, -ARM, .85, .80)):
        kit.grow(o, k_ * g); o.location = (-1.3, FY + y0 * math.cos(tl_) + (z0 - .72) * math.sin(tl_), .72 - y0 * math.sin(tl_) + (z0 - .72) * math.cos(tl_)); o.rotation_euler = (-tl_, 0, math.pi / 2 if o is car else 0) if o is not car else (0, 0, 0)
    car.rotation_euler = (Matrix.Rotation(-tl_, 3, 'X') @ Matrix.Rotation(math.pi / 2, 3, 'Z')).to_euler(); kit.grow(wed, g)
    b = pop(t, E['box'], .3); vis(box, b > .02); box.location = (.02, 0, -D + .02 + 6.0 * (1 - ez(t, E['box'], .85))); kit.grow(pipe, max(1 - ez(t, E['take'] - .45, .4), pop(t, E['men'] - .2, .35) * (t > E['box']))); pipe.location = (.03, 0, -D + .02)
    for i, (o, x, y) in enumerate(((men[0], -1.3, .38), (men[1], -3.0, -.34))): kit.grow(o, pop(t, E['men'] + .15 * i, .35)); o.location = (x, y, -D + .62); o.rotation_euler.z = .4 if i else -.2
    u = ez(t, E['away'], .9); pg = 1 - ez(t, E['boom'], .35) if t < E['rew'] else ez(t, E['rew'] + .3, .5) * (1 - ez(t, E['slab'], .35)) if t < E['off'] else ez(t, E['box'] + .5, .45); pile.location = (-3.4, mix(2.28, 3.5, u), 0); kit.grow(pile, pg)
    e = pop(t, E['box'] + .55, .4) if t > E['box'] else 0; exc.pose(-9.0, mix(2.45, 3.55, u), .02, 0, 0, -.62, 1.25, .5); machine(exc.root, e * .78)
    kit.grow(lad, pop(t, E['lad'], .4)); lad.location = (-4.95, .30, -D + .02); lad.rotation_euler = (-.10, 0, 0)
    drive(carB, -10.5 + 1.7 * (t % 9.), 6.0, .02, W, 0, 1, 2.4)
    for o, y, z in gst: h_ = abs(y) < TW + 3.6 * ck * c01((z + D) / D + .02) + .12 and z > -D - .15; vis(o, not h_ and not (key[1] and TW - .1 < y < YC + .1 and z > np.interp(y, [TW, YM, YC], [-3.2, -2.55, ZC]) - .15))


def overlay(p):
    t = p.t; a0, a1 = E['take'], E['crack'] + .2
    a = fade(t, a0, a1, .3, .3)                                              # the soil that is no longer there
    if a > 0: q = p.S([-TW, TW, TW, -TW], [0, 0, -D, -D]); p.poly(q, WH, .28, NAVY, 5, a, (16, 12)); 
    for z in (-.8, -1.9, -3.0):
        for s_ in (-1, 1): w = .55 + .16 * -z; p.ar((s_ * (TW + .15 + w), z), (s_ * (TW - .08), z), E['hold'], a1, RED, 13)
    p.tg('gone', (0, 1.05), E['hold'] + .15, a1)
    a = fade(t, E['crack'], E['slab'] + .12); u = eo(t, E['crack'], .7); q = p.S([YC, YC + .10, YC - .06, YC + .05, YC], [.02, -.42, -.80, -1.2, ZC]); p.crack(q, u, a, RED, 9); p.lab('crack', (.1, YC, -.55), (4.4, 1.6), E['crack'] + .1, E['slab'] + .1)
    a = fade(t, E['crack'] + .6, E['slab'] + .3); p.poly(p.S([TW, YC, YC, YM, TW], [0, 0, ZC, -2.55, -3.2]), RED, .20, None, 5, a)
    for e in ('boom', 'slab'): p.dust(E[e] + .25, [(-.2 - .8 * j, -.4 + .4 * (j % 5), -2.3) for j in range(9)], 1.7, 1.9, 4, 60); p.dust(E[e] + .1, [(-.3 - 1.0 * j, YC, .05) for j in range(5)], 1.3, .9, 7, 44)
    p.lab('slab', (.1, 1.2, -2.0), (4.3, -.9), E['slab'] + .3, E['clear'] + .1)
    a, b = E['cube'] + .3, E['off'] + .05; h = -.75 * ez(t, E['tip'], .75); p.tg('m3', (FY + ARM + .1, 4.0 + h), a, b, -1.3); p.tg('t1', (FY + ARM + .1, 3.3 + h), a + .15, b, -1.3); p.tg('car', (FY - ARM + .25, 3.4 - h), a, b, -1.3); p.tg('t2', (FY - ARM + .25, 2.7 - h), a + .15, b, -1.3)
    a, b = E['slope'] + .5, E['box'] - .35; [p.ar((s_ * 4.3, .35), (s_ * 1.4, -2.55), a, b, GR, 13) for s_ in ()]; al = fade(t, a, b)
    if al > 0: [p.glow(p.S([s_ * (TW + 3.6), s_ * TW], [0, -D]), GR, 8, al) for s_ in (-1, 1)]
    p.tg('slope', (0, 1.0), a, b); p.lab('box', (.05, .62, -2.2), (4.2, -3.3), E['box'] + .75, E['keep'])
    a = fade(t, E['keep'], E['end']); 
    if a > 0: p.poly(p.S([TW, 2.2, 2.2, TW], [.02, .02, .02, .02], np.array([0, 0, -10, -10])), RED, .34, None, 4, a * (.75 + .25 * math.sin(t * 6)))
    p.lab('keep', (0, 1.6, .02), (-3.4, 1.5), E['keep'] + .1, E['lad'] + .1); p.lab('lad', (-4.8, .25, .7), (-2.9, 2.6), E['lad'] + .1, E['end'] + .1)
