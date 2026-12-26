"""How do you cast a pile in the ground? Casing, auger, slurry, cage, tremie concrete."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '12_bored_pile'; SEED = 12; FLOOR = -1.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, RP, D, ZT = -9.6, 9.6, 12., -12.6, .82, 10.3, -3.3; RK = .50
l1 = lambda y: -2.9 + .18 * np.sin(np.asarray(y) * .7 + 1); l2 = lambda y: -8.3 + .2 * np.sin(np.asarray(y) * .6 + 2)
LABELS = dict(loose=('Loose soil', ''), sand=('Wet sand', ''), stiff=('Stiff ground', ''), case=('Steel casing', 'navy'), aug=('Auger', 'navy'), slur=('Heavy slurry', 'or'), dirt=('Loose soil', 'red'), cage=('Steel cage', 'navy'), pipe=('Concrete pipe', 'navy'), conc=('Fresh concrete', ''), out=('Slurry out', 'or'), wt=('Water level', 'blue'), deep=('Pipe stays buried', 'gr'))


def timeline(s):
    s.shot('A', (-5, 0, -3), 28, 36, 21); s.shot('B', (0, 0, -2.75), 19.8, 14, 7); s.shot('C', (0, .2, -5.75), 14.2, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1050)
    t = s.say("This pile was never hammered in. | It was poured, | right where it stands.", .5); s.head('', 'How do you cast<br>a pile in the ground?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Step 1', 'A steel casing', c - .3); t = s.say("First, a steel tube goes in. | It holds the loose soil near the surface.", c - .1); s.ev(case=s.cut(0) + .15); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Drill', t + .4); t = s.say("Then an auger drills down, | and brings the soil up, | bite by bite.", t + .45); s.ev(drill=s.cut(0) - .25); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Keep it open', t + .4); t = s.say("Below the water, | heavy slurry fills the hole, | and keeps the walls from caving in.", t + .45); s.ev(slur=s.cut(1) - .35); s.ev(deep=s.E['drill'] + 6.2); t = max(t, s.E['deep']); s.heads[-1][3] = t + .3
    c = s.move('C', t + .25, 1.0); s.head('Step 3', 'Clean the bottom', c - .5); t = s.say("At the bottom, the hole is cleaned. | Loose soil there | means settlement later.", c - .35); s.ev(dirt=s.cut(0) - .5, clean=s.cut(2) + .1); s.heads[-1][3] = t + .3
    s.head('Step 4', 'Steel, then concrete', t + .4); t = s.say("Next, the steel cage.", t + .4); s.ev(cage=s.cut(0) - .25); t = s.say("Then a long pipe goes down to the bottom, | and concrete fills the hole from below.", t + .35); s.ev(trem=s.cut(0), pour=s.cut(1) - .1); t = s.say("It lifts the slurry out, | and the pipe always stays buried | in fresh concrete.", t + .35); s.ev(lift=s.cut(0), bury=s.cut(1)); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.0); s.ev(full=c - .1); s.head('Step 5', 'Build on it', c - .4); t = s.say("Pull the tube out, | let it harden, | and the column goes on top.", c - .2); s.ev(pull=s.cut(0) + .5, col=s.cut(2) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'Only as good<br>as the hole', c - .3); t = s.say("A pile is only as good | as the hole it was poured in.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['case'], 1.2, -42); s.sound('drill', s.E['drill'], 6.0, -42); s.sound('water', s.E['slur'], 1.6, -42); s.sound('water', s.E['pour'], 4.4, -43)
    for k in ('case', 'dirt', 'cage', 'trem', 'col'): s.sound('pop', s.E[k], 620, -30)


BITE = (2.1, 4.1, 6.3, 8.5, D)
def cyc(t):
    """(hole depth, auger tip, soil on the auger) while drilling."""
    if t < E['drill']: return 0., 1.4, 0.
    u = (t - E['drill']) / 1.22; i = int(u); f = u - i
    if i >= 5: return D, 1.4, 0.
    a, b = (0., *BITE)[i], BITE[i]; e = lambda q: q * q * (3 - 2 * q)
    if f < .34: return a, mix(1.4, -a, e(f / .34)), 0.
    if f < .56: k = (f - .34) / .22; return mix(a, b, k), -mix(a, b, k), k
    if f < .92: return b, mix(-b, 1.4, e((f - .56) / .36)), 1.
    return b, 1.4, 1 - (f - .92) / .08
def conc(t): return -D + D * (.52 * ez(t, E['pour'], E['full'] - E['pour'] - 1.2) + .48 * ez(t, E['full'] - 1.9, 1.9)) if t > E['pour'] else -D


def build():
    global sec, ys, wall, slur, con, cas, aug, stem, spoil, rig, cage, trem, funnel, dirt, bucket, cols, deck, carA, carB, heapo, mixr, gst, wk, pilef
    ys = grid(YL, -3., (-RP,), (RP,), 3., YH, step=.4); mt = [C['topsoil'], C['soil'], C['sand'], C['clay']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['grass'], C['fill'], C['soil2']], topm, W=W, amp=0., seed=5, xs=[0, .4, RP, RP + .02, 1.6, 2.4] + list(np.arange(3.2, W, .8)) + [W])
    wall = halfcyl('wall', RP, 'void', 28, True); slur = halfcyl('slurry', RP - .01, 'slurry'); con = halfcyl('concrete', RP - .005, 'conc'); cas = halftube('casing', RP - .02, RP + .13, 'steel'); aug = auger('auger', RP - .10, 1.7, .1); stem = rod('stem', .13, M['steel'], 14); spoil = B().cyl((0, 0, .12), (0, 0, 1.62), RP - .14, C['fill'], 20).build('spoil'); rig = rigonly()
    cage = cage_round('cage', RP - .17, D - .35, 9, -.02); trem = rod('tremie', .15, C['navy'], 18); b = B(); b.cyl((0, 0, 0), (0, 0, .75), .15, C['navy'], 20, .55); b.cyl((0, 0, .73), (0, 0, .78), .58, C['navy'], 20); funnel = b.build('funnel'); dirt = pebbles(16, ((-.62, -.02), (-.62, .62), (-D + .02, -D + .30)), (.14, .34), 5, 'fill'); b = B(); b.cyl((0, 0, 0), (0, 0, 1.1), RP - .08, C['navy'], 24); b.cyl((0, 0, 1.1), (0, 0, 13), .12, M['steel'], 12); bucket = b.build('bucket')
    cols = []; b = B(); b.box((0, 0, -.25), (1.9, 2.3, .8), C['conc2']); b.cyl((0, 0, 0), (0, 0, 3.5), .55, C['conc'], 30); b.prism([(-.7, 3.1), (-.7, 3.9), (.7, 3.9), (.7, 3.1)], -2.6, 2.6, C['conc']); c0 = b.mesh('col'); [cols.append(add('col', c0)) for _ in range(2)]; pile0 = 0
    for o, x in zip(cols, (-1.2, -8.8)): o.location = (x, 0, 0)
    b = B(); b.raw([(x, y, z) for x in (.02, -W) for y, z in ((-3.7, 4.55), (-2.4, 3.95), (2.4, 3.95), (3.7, 4.55), (3.7, 4.85), (-3.7, 4.85))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, i + 6, (i + 1) % 6 + 6, (i + 1) % 6) for i in range(6)], C['conc']); b.box((-W / 2 + .01, 0, 4.90), (W, 6.4, .10), C['asph']); [b.box((-W / 2 + .01, s_ * 3.45, 5.15), (W, .18, .62), C['conc2']) for s_ in (-1, 1)]; [b.box((-1.4 - 2.8 * k, 0, 4.965), (1.5, .14, .03), C['line']) for k in range(4)]; deck = b.build('deck'); deck.location = (0, 0, 0)
    carA = toycar('carA', '#e8452f'); carB = toycar('carB', '#2f7fc4', True); heapo = heap('heap', 4.2, 3.4, 1.7, 'fill', 6); mixr = Mixer(); wk = [worker(f'w{k}', k) for k in range(2)]; [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-10.6, -8.8, 'a', .6), (-7.6, -9.0, 'c', .5), (-11.0, 7.6, 'b', .8), (-7.4, 8.6, 'f', .7), (-2.0, 8.9, 's', .7), (-2.4, -8.9, 't', .7))]
    gst = stones(46, YL + .3, YH - .3, ZB + .5, -.6, lambda y, z: abs(y) > RP + .5 and abs(z - float(l1(y))) > .3 and abs(z - float(l2(y))) > .3, None, (.14, .42), .9)


def crv(T): T = np.broadcast_to(T, (len(ys),)); return [T, np.minimum(T, -.28), np.minimum(T, l1(ys)), np.minimum(T, l2(ys)), np.full(len(ys), ZB)]
def topm(x, y): return np.where((np.abs(y) < RP + .01) & (x > -RP - .03), 2, np.where((np.abs(y) < 5.2) & (x > -7.), 1, 0))


def pose(t):
    hook = t < E['rew'] + .9; d, tip, load = cyc(t); d = 0. if hook or t > E['pull'] + .7 else d; hole = d > .02
    if round(d, 3) != getattr(sec, 'key', None):
        sec.key = round(d, 3); T = np.where((ys > -RP) & (ys < RP), -d, 0.); dz = np.zeros((sec.nx, sec.n)); dz[sec.xs > -RP - .01] = T; c = crv(T); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz)
    zspan(wall, -d, 0, hole); wall.location.x = .0
    kc = conc(t); fin = t > E['pour']; r_ = 1 - ez(t, E['rew'], .5) if hook else 1.; zspan(con, -D, kc if fin else 0., (hook and r_ > .02) or fin); con.scale.x = con.scale.y = max(r_, .01); con.location.x = .02 if not hole else .004
    sl = ez(t, E['slur'], .9); top = -.35; zspan(slur, max(-d, kc if fin else -99), mix(-d, top, sl), hole and sl > .01 and t < E['full'] + .1); slur.location.x = -.012
    k = ez(t, E['case'], .9); up = ez(t, E['pull'], .9); vis(cas, E['case'] <= t < E['pull'] + .95); q = 1 - ez(t, E['pull'] + .6, .35); cas.location = (.03, 0, mix(6.4, -4.2, k) + 7.2 * up + 2.3 * (1 - q)); cas.scale = (max(q, .01), max(q, .01), 4.7 * max(q, .01))
    ka = inout(t, E['drill'] - .4, E['deep'] + .25, .35, .3); kr = inout(t, E['case'] - .45, E['deep'] + .5, .4, .35); rigpose(rig, -.35, 2.30, .02, -math.pi / 2, kr * RK); on = ka > .5; vis(aug, on); bar(stem, (0, 0, tip + 1.7), (0, 0, 7.1), on); aug.location = (0, 0, tip); aug.rotation_euler.z = t * 7; vis(spoil, on and load > .03); spoil.location = (0, 0, tip); spoil.scale.z = max(.05, min(1, load))
    kit.grow(heapo, (.25 + .75 * c01((t - E['drill']) / 6.)) * c01((t - E['drill'] - .9) / .5) * (1 - ez(t, E['cage'], .5))); heapo.location = (-4.4, -3.6, 0)
    u = E['clean']; bk = E['dirt'] + .6 < t < u + 1.3; bz = mix(9., -D + .32, ez(t, E['dirt'] + .6, max(.4, u - E['dirt'] - .7))) + 12.5 * ez(t, u + .25, 1.0); vis(bucket, bk); bucket.location = (0, 0, bz); bucket.rotation_euler.z = t * 3
    for o in dirt: x, y, _ = o.location; kit.grow(o, o['s'] * pop(t, E['dirt'], .4) * (1 - ez(t, u + .05, .3))); o.location.x = min(-.02, x)
    vis(cage, E['cage'] <= t < E['pull'] + 3 and kc < -.6); cage.location = (-.03, 0, mix(8., -D + .25, 1 - (1 - c01((t - E['cage']) / 1.15)) ** 2.4))
    zb = max(-D + .25, kc - 1.4) if fin else mix(7., -D + .25, 1 - (1 - c01((t - E['trem']) / 1.3)) ** 2.2); tr = E['trem'] <= t < E['full'] + .5; q = 1 - ez(t, E['full'], .45); up_ = 3.2 * (1 - q); bar(trem, (0, 0, zb + up_), (0, 0, max(1.15, zb + (D + 1.4 if not fin else 0)) + up_), tr and q > .05); trem.scale.x = trem.scale.y = max(q, .05); kit.grow(funnel, q if tr else 0); funnel.location = (0, 0, max(1.13, zb + (D + 1.38 if not fin else 0)) + up_)
    g = 1 - ez(t, E['rew'], .55) if hook else ez(t, E['col'], .7)
    for o in cols: axis_(o, g)
    g2 = 1 - ez(t, E['rew'] - .05, .45) if hook else pop(t, E['col'] + .55, .45); vis(deck, g2 > .02); deck.scale = (1, max(.02, g2), 1); deck.location.z = 0
    for o, y, v, x0 in ((carA, 1.7, 1.6, -9.), (carB, -1.7, -1.6, -3.5)): x = x0 + v * ((t if hook else t - E['end'] + 1.) % 6); drive(o, x, y, 4.96, W, 0 if v > 0 else math.pi, (1 - ez(t, E['rew'] - .1, .3)) if hook else ez(t, E['col'] + .9, .4), 2.4)
    m = inout(t, E['full'] - 1.2, E['pull'] + .4, .4, .35); mixr.pose(-2.4, -4.6, .02, -math.pi / 2); machine(mixr.root, m * .72); mixr.drum.rotation_euler.x = t * 2
    for i, (o, x, y) in enumerate(((wk[0], -.6, -2.4), (wk[1], -2.2, 4.9))): kit.grow(o, 1.15 * inout(t, E['case'] - .1 + .2 * i, E['col'], .35, .3)); o.location = (x, y, .02); o.rotation_euler.z = 1.2 - 2.4 * i


def overlay(p):
    t = p.t; d, tip, _ = cyc(t); kc = conc(t)
    a = fade(t, E['slur'] - .9, E['dirt'] - .2, .4, .3); y = np.concatenate([np.linspace(YL, -RP - .14, 26)]); y2 = np.linspace(RP + .14, YH, 26)
    for q, sy in ((y, 5), (y2, 20)): p.water(q, np.full(len(q), ZT), a, 5.0, -8.1, sy if sy == 20 else None, .10, .04, .8)
    p.tg('wt', (6.6, ZT + .75), E['slur'] - .7, E['dirt'] - .3)
    a, b = E['case'] + .1, E['slur'] - .9; p.tg('loose', (-7.2, -1.55), a, b); p.tg('sand', (-7.2, -5.6), a + .12, b); p.tg('stiff', (-7.0, -10.3), a + .24, E['dirt'] - .4)
    p.lab('case', (.1, -RP - .05, -2.2), (-4.6, 1.6), E['case'] + .75, E['drill'] + .4); p.lab('aug', (.1, 0, 2.5), (-4.4, 3.4), E['drill'] + .3, E['drill'] + 2.4)
    a = fade(t, E['slur'] + .5, E['deep'] + .2)
    if a > 0:
        p.lab('slur', (0, .3, -3.9), (5.0, -6.2), E['slur'] + .5, E['deep'] + .2)
        for z in np.arange(-4.7, -d + .1, -1.15): g = eo(t, E['slur'] + .7, .6) * c01((d + z) / .6); w = .55 + .075 * -z; [p.arrow(*p.S([s_ * (RP - .02), s_ * (RP - .02 + w * g)], [z, z]), OR, 12, a, 2.4) for s_ in (-1, 1)]
    p.lab('dirt', (.1, .35, -D + .2), (3.1, -9.0), E['dirt'] + .3, E['clean'] + .3); p.lab('cage', (.05, -RP + .2, -8.4), (-3.0, -6.9), E['cage'] + .55, E['pour'])
    p.lab('pipe', (.1, .12, -6.7), (3.2, -5.4), E['trem'] + .7, E['lift'] + .1); p.lab('conc', (.1, -.4, max(-D + .2, kc - .6)), (-3.1, -9.6), E['pour'] + .5, E['full'] - .3)
    a = fade(t, E['lift'], E['full'] - .2); q = p.S([-.52, -.52], [kc + .3, kc + 1.6], .05); p.arrow(q[0], q[1], OR, 13, a); q = p.S([.52, .52], [kc + .3, kc + 1.6], .05); p.arrow(q[0], q[1], OR, 13, a); p.lab('out', (.05, .5, kc + .95), (3.2, max(-7.6, kc + 1.4)), E['lift'] + .1, E['bury'] + .05)
    p.lab('deep', (.1, .1, max(-D + .3, kc - .9)), (3.1, max(-9.9, kc - 1.6)), E['bury'] + .1, E['full'] - .9)
