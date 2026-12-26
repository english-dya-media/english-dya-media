"""How do you sink a tunnel in the sea? Immersed tube: float, ballast, rubber seal, water pressure closes the joint."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '23_immersed_tunnel'; SEED = 23; FLOOR = -9.; TITLE_FRONT = True
YL, YH, W, ZB = -12., 12., 13., -13.; HE, LE, WD = 3.0, 9.2, 4.2; ZT, ZE, ZS = -9.5, -9.2, -5.0; Y1 = -3.0; XE = .03
LABELS = dict(tube=('Concrete tube', ''), seal2=('Sealed ends', 'navy'), field=('Longer than a football field', ''), trench=('Trench in the seabed', 'or'), tank=('Water tanks', 'blue'), rub=('Rubber seal', 'red'), pump=('Water pumped out', 'blue'), sea=('The sea pushes', 'navy'), cover=('Sand and stone', 'or'))


def timeline(s):
    s.shot('A', (-6, 0, -4), 32, 34, 20); s.shot('B', (0, 0, -4.7), 21.2, 12, 8); s.shot('C', (0, 1.1, -5.0), 17.0, 10, 6)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1060)
    t = s.say("This tunnel wasn't drilled. | It was sunk.", .5); s.head('', 'How do you sink<br>a tunnel in the sea?', 0, t + .3)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('Step 1', 'Float it', c - .3); t = s.say("First come giant concrete tubes, | longer than a football field, | and sealed at both ends.", c - .1); s.ev(tube=s.cut(0) - .3, long=s.cut(1), seal=s.cut(2) - .1); t = s.say("Full of air, they float. | Boats tow them out to sea.", t + .4); s.ev(flo=s.cut(0)); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Sink it', t + .4); t = s.say("On the seabed, a trench is waiting.", t + .4); s.ev(trench=s.cut(0)); t = s.say("Water fills tanks inside the tube. | It gets just heavy enough, | and sinks slowly into place.", t + .4); s.ev(tank=s.cut(0) - .1, sink=s.cut(2) - .5); t = max(t, s.E['sink'] + 2.8); s.heads[-1][3] = t + .3
    c = s.move('C', t + .3, 1.0); s.head('Step 3', 'Close the joint', c - .5); t = s.say("A rubber seal touches the tube before it. | Then the water between them is pumped out,", c - .4); s.ev(touch=s.cut(0) + .5, pump=s.cut(1)); t = s.say("and the ocean itself | presses the joint shut.", t + .15); s.ev(press=s.cut(0) - .1); s.heads[-1][3] = t + .6
    c = s.move('B', t + .6, 1.0); s.head('Step 4', 'Cover it', c - .4); t = s.say("Sand and stone cover the tunnel, | and protect it from anchors.", c - .3); s.ev(cover=s.cut(0) - .1); s.heads[-1][3] = t + .3
    s.head('Step 5', 'Open the doors', t + .4); t = s.say("Open the walls between the tubes, | and drive through.", t + .45); s.ev(open=s.cut(0) + .2, drive=s.cut(1) - .2); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'Held shut<br>by the sea', c - .3); t = s.say("The sea that wants to get in | is what keeps it closed.", c - .25, False); s.end = t + 1.7
    s.sound('water', .3, 3.6, -44); s.sound('water', s.E['tank'], 2.6, -40); s.sound('water', s.E['sink'], 2.6, -42); s.sound('water', s.E['pump'], 2.2, -39); s.sound('rumble', s.E['press'] + .6, .9, .24); s.sound('rumble', s.E['cover'] + .2, 1.4, .22)
    for k in ('tube', 'seal', 'touch', 'open'): s.sound('pop', s.E[k], 620, -30)


def hk(t): return t < E['tube']
def len2(t): return 1 - ez(t, E['rew'] + .49, .25) if hk(t) else 1.                             # share of the length of tube 2 and 3 that is there
def len3(t): return 1 - ez(t, E['rew'] + .27, .26) if hk(t) else ez(t, E['cover'] - .9, .6)
def fillk(t): return 1 - ez(t, E['rew'] - .05, .38) if hk(t) else ez(t, E['cover'], 1.7)
def e2(t):
    """(left end y, bottom z) of the new tube."""
    if hk(t) or t > E['cover']: return Y1 + .06, ZE
    y = mix(13.5, .3, 1 - (1 - c01((t - E['tube']) / 3.4)) ** 2); y = mix(y, Y1 + 1.3, ez(t, E['sink'] - .3, 1.4)); y = mix(y, Y1 + .62, ez(t, E['touch'] - .5, .7)); y = mix(y, Y1 + .06, ez(t, E['press'] + .3, 1.0)); z = mix(-2.62, ZE, ez(t, E['sink'], 2.7)); return y, z + (.04 * math.sin(t * 1.8) if t < E['sink'] else 0)
def bed(y, k): y = np.asarray(y, float); land = np.interp(y, [YL, -10.4, -8.0], [1.0, .9, ZS]); op = np.where(y < -8.0, land, np.interp(y, [-8., -7.6, -6.4, Y1 - .002, Y1 + .002, YH], [ZS, ZS, ZE + HE + .02, ZE + HE + .02] + [ZE + HE + .02 if k > .002 else ZT] * 2)); fu = np.maximum(op, ZS + .12 * np.sin(y * 1.3)); w = np.clip((k * 20 - (y + 7)) / 2.2, 0, 1) if k < 1 else 1.; return op + (fu - op) * w


def build():
    global sec, ys, wat, tubes, doors, tanks, tw, tugs, ponts, cables, cars, gap, gask, gst, rocks
    ys = np.unique(np.round(np.concatenate([grid(YL, -10.4, -8., -5., YH, step=.45), [Y1 - .003, Y1 + .003]]), 4)); mt = [C['sand'], C['sand2'], C['clay']]; X_ = [0, 2, 4.6, 5.2, 6.0, 6.8, 7.6, 8.4, 9.2, 10, 11, W]; sec = Sec('ground', ys, crv(1), mt, [C['sand2'], C['grass']], lambda x, y: np.where(y < -10.0, 1, 0), W=W, amp=0., seed=5, xs=X_)
    wat = WaterBlock('sea', -9.7, YH - .004, lambda y: bed(y, 1) - .04, W - .02, 2); CL, CD = lit('conc', .22), lit('cream', .30); tubes = []
    for n, L in (('t1', Y1 - YL), ('t2', LE), ('t3', YH - (Y1 + .12 + LE) - .02)):
        b = B(); x = -WD / 2; [b.box((x, L / 2, z), (WD, L, .36), C[CL]) for z in (.18, HE - .18)]; b.box((-WD + .15, L / 2, HE / 2), (.3, L, HE - .6), C[CD]); b.box((x, L / 2, .42), (WD - .3, L, .12), C[lit('asph', .25)]); [b.box((-WD + .33, y, HE - .75), (.06, .9, .12), C[lit('ice', .9)]) for y in np.arange(.9, L, 1.8)]; [b.box((x, y, .49), (.10, .8, .02), C['line']) for y in np.arange(.8, L, 1.7)]; tubes.append(b.build(n))
    door = lambda: B().box((-WD / 2 + .02, 0, HE / 2), (WD - .04, .14, HE - .66), C[lit('red', .15)]).build('door'); doors = [door() for _ in range(3)]; tanks = [B().box((-1.5, 0, 1.0), (1.9, 2.1, .06), C['navy']).box((-.52, 0, .52), (.05, 2.1, .06), C['navy']).box((-.52, -1.05, .76), (.06, .06, .5), C['navy']).box((-.52, 1.05, .76), (.06, .06, .5), C['navy']).build('tank') for _ in range(2)]
    tw = [B().box((-1.3, 0, .5), (1.7, 2.0, 1.), C[lit('water', .25)]).build('tw') for _ in range(2)]; tugs = [tug('tug1'), tug('tug2', 'yellow')]; ponts = []
    for _ in range(2): b = B(); [b.box((s_ * 2.2 - 1.9, 0, .35), (1.0, 2.6, .9), C['orange'] if 'orange' in C else C['red']) for s_ in (-1, 1)]; b.box((-1.9, 0, 1.15), (5.4, 1.3, .7), C['yellow']); b.box((-1.9, 0, 1.75), (1.2, .9, .6), C['navy']); ponts.append(b.build('pont'))
    cables = [rod('cab', .05, C['black'], 8) for _ in range(4)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4')]; gap = B().box((-WD / 2 + .015, .5, .5), (WD, 1, 1), C['water']).build('gap'); gask = B().box((-WD / 2 + .04, 0, .18), (WD, .26, .30), C['red']).box((-WD / 2 + .04, 0, HE - .18), (WD, .26, .30), C['red']).build('gasket')
    rocks = pebbles(44, ((-.5, .10), (-6.6, 11.6), (0, 0)), (.42, .85), 7, 'rock'); [plant(k, x, y, .95, s_) for x, y, k, s_ in ((-3.2, -11.3, 'a', .5), (-7.4, -11.2, 'b', .5), (-11.4, -11.3, 'f', .55), (-5.4, -10.6, 's', .7))]; gst = stones(26, YL + .3, YH - .3, ZB + .4, ZT - .5, lambda y, z: True, None, (.14, .40), .9)


def crv(k): T = bed(ys, k); return [T, np.minimum(T, ZT), np.full(len(ys), -11.4) + .16 * np.sin(ys * .7), np.full(len(ys), ZB)]


def pose(t):
    k = fillk(t); q = round(k, 4)
    if q != getattr(sec, 'key', None):
        sec.key = q; c = crv(k); T = c[0].copy(); x = -sec.xs; u = sms(4.6, 9.2, x)[:, None]; full = np.maximum(bed(ys, 1), T); dz = T[None] * (1 - u) + full[None] * u; c[0] = np.zeros(len(ys)); op = (ys < Y1) | ((ys > Y1) & (k > .002)); sec.set(c, dz=dz, gap=(np.where(op, ZE + HE, ZT), np.where(op, ZE, ZT)))
    y2, z2 = e2(t); g2, g3 = len2(t), len3(t); on2 = g2 > .02; y3 = Y1 + .12 + LE
    H = ([(y2, y2 + LE * g2, z2, z2 + HE)] if on2 else []) + ([(y3, y3 + (YH - y3) * g3, ZE, ZE + HE)] if g3 > .02 else []); wat.set(0., lambda y: bed(y, k) - .04, H, round(k, 4))
    tubes[0].location = (XE, YL, ZE); tubes[1].location = (XE, y2, z2); vis(tubes[1], on2); tubes[1].scale = (1, max(g2, .02), 1); vis(tubes[2], g3 > .02); tubes[2].location = (XE, y3, ZE); tubes[2].scale = (1, max(g3, .02), 1)
    op = ez(t, E['open'], .7) if not hk(t) else 1.; sl = ez(t, E['seal'], .5) if t < E['sink'] else 1.
    for o, y, z, v in ((doors[0], Y1 - .10, ZE, 1 - op if not hk(t) else ez(t, E['rew'] + .3, .4)), (doors[1], y2 + .10, z2, sl * (1 - op) if t > E['tube'] and not hk(t) else 0), (doors[2], y2 + LE - .10, z2, sl * (1 - op) if t > E['tube'] and not hk(t) else 0)): vis(o, v > .02); o.location = (XE + .012, y, z + (HE / 2) * (1 - max(v, .02))); o.scale = (1, 1, max(v, .02))
    lv = ez(t, E['tank'], 2.4); tk = inout(t, E['tank'] - .4, E['open'] + .4, .4, .3)
    for i in range(2): y = y2 + (1.9, LE - 1.9)[i]; kit.grow(tanks[i], tk); tanks[i].location = (XE, y, z2 + .44); vis(tw[i], tk > .5 and lv > .02); tw[i].location = (XE - .05, y, z2 + .48); tw[i].scale = (1, 1, max(.02, .92 * lv))
    kp = inout(t, E['trench'] - .4, E['cover'] + .3, .4, .3) if not hk(t) else 0
    for i in range(2):
        y = y2 + (1.7, LE - 1.7)[i]; o = ponts[i]; kit.grow(o, kp * .9); o.location = (-.2, y, .02 + (.0 if t > E['sink'] else .30 * (1 - ez(t, E['sink'] - .1, .5)))); [bar(cables[2 * i + j], (x, y, .8), (x, y, z2 + HE), kp > .9 and z2 < -3.2) for j, x in enumerate((-.45, -3.4))]
    kt = inout(t, E['tube'], E['trench'] + .2, .3, .4) if not hk(t) else 0
    for o, dy in zip(tugs, (-3.4, LE + 3.4)): kit.grow(o, kt * .95); o.location = (-2.4, y2 + dy, -.30 + .04 * math.sin(t * 2.1 + dy)); o.rotation_euler.z = -math.pi / 2
    gy0, gy1 = Y1 + .01, y2 - .01; dr = ez(t, E['pump'], 2.0); vis(gap, False if hk(t) or t < E['touch'] or t > E['press'] + 1.2 or dr > .97 else True); gap.location = (XE - .02, gy0, ZE + .1); gap.scale = (1, max(gy1 - gy0, .01), max(.02, (HE - .2) * (1 - dr))); s_ = max(.3, min(1.9, (y2 - Y1) / .32)) if t > E['touch'] else 1; gask.location = (XE + .02, y2 - .13 * s_, z2); gask.scale = (1, s_, 1); vis(gask, t > E['seal'] and not hk(t) and t < E['cover'] + .5)
    for i, o in enumerate(rocks): y = o.location.y; w = c01((k * 20 - (y + 9)) / 1.2); kit.grow(o, o['s'] * w * (1 if y > -6.9 else 0)); o.location.z = float(bed(y, k)) + .10 + 1.6 * (1 - w)
    on = hk(t) or t > E['drive']
    for o, v, y0 in ((cars[0], 2.6, -10.), (cars[1], 2.6, -1.)): u = y0 + v * (t if hk(t) else t - E['drive']); u = (u - YL) % (YH - YL) + YL; m = min(u - YL, YH - u); o.location = (-1.5, u, ZE + .50); o.rotation_euler.z = math.pi / 2; kit.grow(o, .95 * c01((m - 2.0) / .6) * ((1 - ez(t, E['rew'] - .1, .3)) if hk(t) else ez(t, E['drive'], .4)))


def overlay(p):
    t = p.t; y2, z2 = e2(t)
    p.lab('tube', (.1, y2 + 3.0, z2 + HE - .15), (y2 + 1.6, 4.0), E['tube'] + 1.4, E['long'] + .1); p.tg('field', (min(3.8, y2 + 3.4), 3.4), E['long'] + .1, E['flo'])
    a, b = E['long'] + .1, E['flo']; f = fade(t, a, b)
    if f > 0: g = eo(t, a, .6); q = p.S([y2 + LE / 2 - LE / 2 * g, y2 + LE / 2 + LE / 2 * g], [1.6, 1.6], .3); m = q.mean(0); p.arrow(m, q[0], NAVY, 13, f); p.arrow(m, q[1], NAVY, 13, f)
    p.lab('seal2', (.15, y2 + .1, z2 + 1.4), (y2 - 2.9, -4.4), E['seal'] + .3, E['trench'] + .1)
    a, b = E['trench'], E['sink'] + .3; f = fade(t, a, b); y = np.linspace(-6.9, YH, 40); p.glow(p.S(y, bed(y, 0) + .03), OR, 8, f); p.tg('trench', (4.0, -7.6), a + .1, b)
    p.lab('tank', (.2, y2 + 1.9, z2 + .9), (y2 + 1.4, 4.2), E['tank'] + .4, E['sink'] + .5); p.ar((y2 + LE / 2, z2 - .5), (y2 + LE / 2, z2 - 2.6), E['sink'] + .1, E['sink'] + 1.9, NAVY, 24)
    p.lab('rub', (.2, y2 - .13, ZE + HE - .15), (-.4, -3.6), E['touch'] + .1, E['press'] + .4)
    f = fade(t, E['pump'] + .1, E['press'] + .4, .3, .3); q = p.S([Y1 + .25, Y1 + .1, Y1 - 1.8, Y1 - 5.], [ZE + .5, ZE + .75, ZE + .9, ZE + .9], .3); p.flow(q, 9, .5, 9, BLUE, f); p.lab('pump', (.2, Y1 - .9, ZE + .85), (-5.0, -10.8), E['pump'] + .2, E['press'] + .2)
    a, b = E['press'], E['cover'] - .3
    for z in (.45, 1.15, 1.85, 2.55): p.ar((y2 + LE + 2.5, ZE + z), (y2 + LE + .2, ZE + z), a, b, NAVY, 20, .3, .7)
    p.tg('sea', (7.4, -5.0), a + .2, b); p.tg('cover', (2.6, -3.7), E['cover'] + .7, E['open'] + .1)
