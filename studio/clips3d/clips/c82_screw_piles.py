"""Screw piles: steel shaft with one or two plates, turned into the ground by a small machine, torque tells the strength, plate pushes on the soil below or lifts the soil above, no concrete, no waste, unscrew again."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '82_screw_piles'; SEED = 82; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.0; Z1 = -4.4; DP, RH, LP = 7.6, .95, 9.4; PIT = .55; HY = [-3.6, 0., 3.6]
LABELS = dict(plate=('Steel plate', 'navy'), shaft=('Steel tube', 'navy'), turn=('Turned in, not hammered', 'or'), soft=('Soft', ''), firm=('Firm', ''), tq=('Harder to turn', 'or'), ok=('Strong enough', 'gr'), down=('Pushes on the soil below', 'gr'), up=('Holds against pulling, too', 'gr'), noc=('No concrete', 'gr'), now=('Ready right away', 'gr'), light=('Lighthouses, 1838', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.2, 12.6), (0, -6.2, 8.4), top=[(-1, 0, 7.4)], cy=1090); s.shot('D', (0, 0, 3.3), 8.6, 30, 13)
    t = hook(s, "You can screw a foundation into the ground, | like a screw into wood.", 'A foundation<br>you screw in', wait=1.2)
    t = beat(s, t, 'The pile', 'A tube with a plate', "It's a steel tube | with a round plate at the bottom, | bent like one turn of a screw.", 'D', shaft=(0, .2), plate=(1, 0)); t = max(t, s.E['plate'] + 1.8)
    t = beat(s, t, 'Going down', 'Just turn it', "A small machine turns it, | and the plate pulls itself down. | No hammering, no shaking.", 'A', turn=(0, .1)); t = max(t, s.E['turn'] + 4.4)
    t = beat(s, t, 'The sign', 'Harder to turn', "The harder it gets to turn, | the stronger the ground. | So the machine tells you | when it's deep enough.", 'B', tq=(0, .2), ok=(3, 0)); t = max(t, s.E['ok'] + 1.2)
    t = beat(s, t, 'How it holds', 'The plate does the work', "The load goes down to the plate, | and the plate pushes on the ground below. | It also holds when something pulls.", 'C', down=(1, 0), up=(2, 0)); t = max(t, s.E['up'] + 2.2)
    t = beat(s, t, 'And then', 'No waiting', "There's no concrete that has to harden. | You can build on it the same day.", 'A', noc=(0, .2), now=(1, 0)); t = max(t, s.E['now'] + 1.8)
    close(s, t, "And when nobody needs it anymore? | You just turn it the other way.", 'Not needed?<br>Turn it back.')
    pops(s, 'plate shaft tq ok down up noc now'); s.sound('drill', .4, 3.6, .14); s.sound('drill', s.E['turn'], 4.2, .18); s.sound('drill', s.E['tq'], 2.2, .20); s.sound('drill', s.E['end'] + .8, 1.8, .16)


def tip():
    """Depth of the tip of the middle pile."""
    t = NOW[0]
    if HK(.2): return .4 + 6.6 * c01(t / (T_('rew') + .1))
    if not ON('turn'): return mix(7.0, -1.9, Z('rew+.2', .8))
    if not ON('tq'): return mix(-1.9, 5.0, c01((t - T_('turn')) / 4.4))
    if not ON('down-.5') and not ON('ok'): return mix(5.0, DP, c01((t - T_('tq')) / (T_('ok') - T_('tq'))) ** .8)
    if ON('end+.6'): return DP - 2.6 * Z('end+.6', 2.6)
    return DP


def helix(b, z0, r, mat, n=40, th=.11):
    """One turn of a screw plate around the shaft."""
    A = np.linspace(0, 2 * math.pi, n + 1)
    for a0, a1 in zip(A[:-1], A[1:]):
        P = []; q0, q1 = z0 + PIT * a0 / (2 * math.pi), z0 + PIT * a1 / (2 * math.pi); V = [(.16 * math.cos(a0), .16 * math.sin(a0), q0), (r * math.cos(a0), r * math.sin(a0), q0), (r * math.cos(a1), r * math.sin(a1), q1), (.16 * math.cos(a1), .16 * math.sin(a1), q1)]; V = V + [(x, y, z + th) for x, y, z in V]; b.raw(V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat)


def build():
    global G, pl, ex, hd, hs, side, ppl, slot
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(Z1)], ['fill', 'sand2'], ZB, tops=['grass', 'pav'], topm=lambda x, y: 0 * x); G.stones(34, lambda y, z: min(abs(y - q) for q in HY) < 1.3, (.12, .34)); pl = []
    for i in range(3): b = B(); b.cyl((0, 0, .0), (0, 0, LP), .17, M['galv'], 18); b.cyl((0, 0, -.35), (0, 0, 0), .02, M['galv'], 18, .17); helix(b, .35, RH, C['steel']); b.cyl((0, 0, LP), (0, 0, LP + .12), .30, C['yellow'], 18); pl.append(b.build(f'pl{i}'))
    slot = [B().box((.004, 0, -.5), (.02, .42, 1), C['soil2']).build(f'sl{i}') for i in range(3)]; ex = Excavator('ex', M['orange']); hd = B().cyl((0, 0, 0), (0, 0, .8), .36, C['navy'], 24).cyl((0, 0, .8), (0, 0, 1.0), .16, C['steel'], 16).build('hd'); hs = B(); hs.box((-3.3, 0, .28), (7.2, 9.4, .34), C['wood2'] if 'wood2' in C else C['terra']); hs = hs.build('deck'); side = house('hs', 5.0, 7.6, 2.6, 'cream', 'roof'); ppl = people(2)
    for q in ('a -10.4 -8.6 .8', 'f -10.8 -5.8 .8', 's -4.6 8.9 .8', 't -9.8 8.8 .6', 's -2.6 -9.0 .7'): x = q.split(); plant(x[0], float(x[1]), float(x[2]), 0, float(x[3]))


def pose(t):
    d = tip(); G.cut(None, key=0); fin = POP('now-.2', .6) * (1 - Z('end+.0', .5)) if not HK() else 0.; oth = 1. if (ON('noc-.6') and not HK()) else 0.
    for i, o in enumerate(pl):
        q = d if i == 1 else DP; vis(o, i == 1 or oth > 0); o.location = (.05, HY[i], -q); o.rotation_euler.z = -2 * math.pi * q / PIT + .6; h = max(0, q - .5); axis_(slot[i], h); slot[i].location.y = HY[i]; vis(slot[i], (i == 1 or oth > 0) and h > .05)
    k = 1. if HK(.1) else (1 - Z('rew+.1', .3) if HK(.6) else (IO('turn-.6', 'down-.6', .4, .4) + (POP('end+.3', .4) if ON('end+.3') else 0.))); top = LP - d; grow(hd, k); hd.location = (.05, 0, top + .1); digging(ex, -2.2, 3.6, .02, -2.4, .8 + 0 * t, 1, .68 * k); put(ppl[0], -1.0, -3.0, .02, .5, 1.1 * (1. if HK(.1) or ON('turn-.4', 'down-.6') else 0.)); put(ppl[1], -3.6, -4.8, .02, .4, 1.1 * (1. if HK(.1) or ON('turn-.4', 'down-.6') else 0.))
    z = LP - DP + .12; grow(hs, fin); hs.location = (0, 0, z); grow(side, fin); side.location = (-3.6, 0, z + .45)


def overlay(p):
    t = p.t; d = tip(); X = .5; p.lab('shaft', (.2, .1, -d + 3.6), (2.7, 6.3), 'shaft', 'turn-.8'); p.lab('plate', (.6, .6, -d + .7), (2.7, 3.7), 'plate', 'turn-.8'); f = FD('turn', 'ok', .3) if not HK() else FD(.4, 'rew')
    if f > 0:
        a = np.linspace(-.6, 4.4, 30) - t * 3.; q = p.px([(.05 + .95 * math.cos(u), .95 * math.sin(u), min(1.9, LP - d - .5)) for u in a[::-1]]); p.curve(q, OR, 11, f, 2.6)
    p.tg('turn', (-4.6, 4.8), 'turn+.5', 'tq-.4'); p.tg('soft', (-6.0, -2.4), 'turn+.4', 'ok-.2'); p.tg('firm', (-6.0, -7.4), 'turn+.4', 'ok-.2'); f = FD('tq', 'down-.6')
    if f > 0:
        x0, y0, h = 905, 1010, 470; u = c01((d - 1.0) / 6.6); v = .22 + .10 * c01(d / 4.0) if d < 4.6 else .32 + .62 * c01((d - 4.6) / (DP - 4.6)); p.card(x0 - 52, y0 - h - 34, 104, h + 68, f); p.card(x0 - 26, y0 - h, 52, h, f, 14, (.88, .90, .93), 1.); p.card(x0 - 26, y0 - h * v, 52, h * v, f, 14, GR if v > .9 else OR, 1.); p.line(np.array([[x0 - 44, y0 - h * .9], [x0 + 44, y0 - h * .9]]), NAVY, 6, f, None, 3)
    p.tag('tq', (870, 1090), FD('tq+.2', 'ok-.1'), T_('tq+.2')); p.tag('ok', (870, 1090), FD('ok', 'down-.6'), T_('ok')); zt = -DP + .5
    p.ar((0, -2.3), (0, -5.2), 'down-.8', 'up-.1', RED, 24, X); [p.ar((y, zt - .2), (y, zt - 1.7), 'down', 'up-.1', GR, 18, X) for y in (-.75, 0, .75)]; p.tg('down', (0, zt - 2.4), 'down+.2', 'up-.1'); p.ar((0, -5.2), (0, -2.3), 'up', 'noc-.6', RED, 24, X); [p.ar((y, zt + 2.0), (y, zt + .5), 'up+.2', 'noc-.6', GR, 18, X) for y in (-.75, .75)]; p.tg('up', (0, zt - 2.4), 'up+.2', 'noc-.6')
    p.tg('noc', (-4.6, 9.5), 'noc', 'end'); p.tg('now', (3.4, 8.2), 'now+.2', 'end')
