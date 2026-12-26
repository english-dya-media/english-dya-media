"""How do you stop falling rocks? Frost wedging, scaling, bolts, drape mesh, flexible barrier."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '26_rockfall'; SEED = 26; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.8, -5.0; BX, NY, NZ = -.95, -.75, 1.9
PY = [YL, -7.1, -6.9, -5.55, -5.0, -4.35, -3.75, -3.0, -2.55, -1.2, .9, 6.4, 8.4, 9.6, YH]; PZ = [10.0, 9.6, 8.1, 7.9, 5.2, 5.0, 2.7, 2.4, .9, .15, 0., 0., -1.5, -2.2, -2.2]
prof = lambda y: np.interp(y, PY, PZ)
A0 = [(0., -6.25, 9.05), (.72, -4.72, 5.95), (1.22, -3.35, 3.35), (1.95, 2.3, .75), (2.45, 5.2, .75)]; HOP = [.5, .55, 1.0, .5]
LABELS = dict(rock=('As heavy as a car', 'navy'), wat=('Water in the crack', 'blue'), ice=('Ice pushes', 'red'), fast=('Faster and faster', 'red'), loose=('Loose blocks off', 'or'), bolt=('Steel bolts', 'navy'), mesh=('Steel mesh', 'navy'), net=('Flexible net', 'gr'), give=('It gives way, and holds', 'gr'))


def timeline(s):
    s.shot('A', (-6, 0, 2), 32, 36, 18); s.shot('C', (0, -5.6, 8.55), 9.6, 14, 8); s.shot('B', (0, 0, 3.0), 22.8, 20, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (11.0 if y < 0 else -2, ZB)], 34, 960)
    t = s.say("This rock weighs as much as a car. | And the road is right below.", .5); s.ev(f0=s.cut(1) + .1); t = max(t, s.E['f0'] + 2.7); s.head('', 'How do you stop<br>falling rocks?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('C', t + .2, 1.15); s.head('How it starts', 'Water and frost', c - .3); t = s.say("Water runs into the cracks, | freezes and expands, | and wedges the rock loose.", c - .1); s.ev(wat=s.cut(0) + .2, ice=s.cut(1)); s.heads[-1][3] = t + .4
    c = s.move('B', t + .4, 1.05); s.head('Then', 'It picks up speed', c - .3); t = s.say("Then it falls, | bounces, | and within seconds it is as fast as a car on the highway.", c - .1); s.ev(f1=s.cut(0) + .15); t = max(t, s.E['f1'] + 2.6); s.heads[-1][3] = t + .3
    s.ev(clean=t + .3); s.head('Layer 1', 'Clean and bolt', t + .5); t = s.say("So engineers work in layers. | First, they pry off the loose blocks, | and bolt the big ones to the mountain.", t + .6); s.ev(scale=s.cut(1), bolt=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Layer 2', 'Hang a curtain', t + .4); t = s.say("Then they hang steel mesh over the face, | so small stones slide down behind it.", t + .45); s.ev(mesh=s.cut(0) + .3, peb=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Layer 3', 'Catch the rest', t + .4); t = s.say("And for the ones that still come, | a flexible net.", t + .45); s.ev(net=s.cut(1) - .5); s.ev(f2=t + .1); t = s.say("A stiff wall would crack. | A net gives way, slows the rock, | and holds.", t + .5); s.ev(give=s.cut(1)); t = max(t, s.E['f2'] + 2.8); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'Choose where<br>it lands', c - .3); t = s.say("You can't stop every rock from falling. | But you can choose where it lands.", c - .25, False); s.end = t + 1.7
    for k, d in (('f0', .72), ('f0', 1.22), ('f0', 1.95), ('f1', .72), ('f1', 1.22), ('f1', 1.95), ('f2', .72), ('f2', 1.22)): s.sound('rumble', s.E[k] + d, .8, .34 if d < 1.9 else .44, 0 if d < 1.9 else 9)
    s.sound('rumble', s.E['f2'] + 1.62, .8, .26); s.sound('water', s.E['wat'], 1.6, -44); s.sound('drill', s.E['bolt'], 1.0, -42)
    for k in ('ice', 'bolt', 'mesh', 'net'): s.sound('pop', s.E[k], 620, -30)


def fly(u, net=False):
    """Boulder position u seconds after it breaks loose (y, z, spin); net = it ends in the barrier."""
    K = A0[:3] + [(1.62, NY - .1, NZ)] if net else A0
    if u <= 0: return A0[0][1], A0[0][2], 0.
    for i, (a, b) in enumerate(zip(K, K[1:])):
        if u < b[0]:
            f = (u - a[0]) / (b[0] - a[0]); h = HOP[i] if not (net and i == 2) else .5; g = f if i else f ** 1.7; return mix(a[1], b[1], f ** (1.5 if i == 0 else 1)), mix(a[2], b[2], g ** 1.25) + h * 4 * f * (1 - f) * (i > 0), -4.2 * u
    if net: v = u - 1.62; k = 1.75 * (1 - math.exp(-3.2 * v)) * (1 + .22 * math.exp(-2.4 * v) * math.sin(9 * v)); return NY - .1 + k, NZ - .75 * (1 - math.exp(-1.5 * v)), -4.2 * 1.62 - .5 * (1 - math.exp(-3 * v))
    v = min(1, (u - K[-1][0]) / .8); return K[-1][1] + 1.0 * (1 - (1 - v) ** 2), .75, -4.2 * K[-1][0] - 1.4 * (1 - (1 - v) ** 2)
def now(t):
    """Which fall is on: (seconds since start, net?, visible scale)."""
    if t < E['rew'] + .6: return t - E['f0'], False, 1 - ez(t, E['rew'], .35)
    if t < E['clean'] + .5: return t - E['f1'], False, 1 - ez(t, E['clean'], .35)
    return t - E['f2'], True, 1.


def build():
    global sec, ys, rock, slabs, bolts, drape, pbl, posts, net, NV, wk, cars, gst, fir_, notch
    ys = np.unique(np.round(np.concatenate([grid(YL, -7.3, YH, step=.45), np.linspace(-7.3, 1.2, 74)]), 4)); mt = [C['rock'], C['rock'], C['clay2']]; r = np.random.default_rng(4); sec = Sec('ground', ys, crv(), mt, [C['grass'], C['asph'], C['rock'], C['gravel'], C['water']], None, W=W, amp=0., seed=5, step=.45); X, Y = sec.X, sec.Y; sh = 1.05 * fbm(X * .42 + 3, Y * .20, 3, 7) * np.clip(-X / 1.8, 0, 1); dz = prof(Y + sh * ((Y < 1.5) & (Y > -9.5))); st = np.abs(np.diff(dz, axis=1))[:-1].ravel() > .22; yc = sec.yc
    m = np.where((yc > 1.2) & (yc < 5.8), 1, np.where(yc > 8.8, 4, np.where((yc > -7.0) & (yc < -2.4) & st, 2, np.where((yc > -7.0) & (yc < -2.4), 0, np.where((yc >= -2.4) & (yc < .6), 3, 0))))); c = crv(); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz, topm=lambda x, y: m); sec.zz = dz; sec.sh = sh
    rockface('rf', YL + .02, YH - .02, lambda y: np.minimum(prof(y) - .25, 9.4), ZB + .02, C['rock'], None, None, 71, .17, .012, 110, 40); b = B(); q = rock_mesh('bg', 91); V = np.array([list(v.co) for v in q.vertices]); b.raw((V * 2.1 * np.array([1., 1.0, 1.35])).tolist(), [tuple(p.vertices) for p in q.polygons], C['stone']); rock = b.build('boulder')
    slabs = pebbles(7, ((-1.2, -.2), (-5.6, -3.2), (0, 0)), (.55, .85), 6, 'lime'); bolts = [B().cyl((0, -2.3, -.5), (0, .05, 0), .075, C['navy'], 10).cyl((0, .0, 0), (0, .16, .035), .24, C['steel'], 14).build('bolt') for _ in range(12)]; P_ = [(-.35, -6.35, 8.55), (-.35, -5.05, 6.6), (-.35, -3.85, 4.0), (-3.0, -5.0, 6.4), (-3.2, -3.9, 4.0), (-5.6, -5.0, 6.5), (-5.8, -3.8, 3.9), (-8.2, -5.0, 6.4), (-8.4, -3.8, 4.0), (-10.8, -5.0, 6.5), (-10.9, -3.9, 4.0), (-5.6, -6.3, 8.6)]; [setattr(o, 'location', (x, y - float(np.interp(-x, -sec.xs, sh[:, int(np.abs(ys - y).argmin())])), z)) for o, (x, y, z) in zip(bolts, P_)]
    K = np.array([(-7.6, 9.75), (-6.75, 9.0), (-5.35, 8.0), (-4.78, 5.4), (-4.15, 5.05), (-3.55, 2.9), (-2.8, 2.45), (-2.3, .95)]); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(K, axis=0).T))]); nr = 22; s_ = np.linspace(0, L[-1], nr + 1); yy, zz = np.interp(s_, L, K[:, 0]) + .22, np.interp(s_, L, K[:, 1]) + .16; xg = np.arange(-.05, -W + .3, -.62); g = lambda x, i: (x, yy[i] - float(np.interp(-x, -sec.xs, sh[:, int(np.abs(ys - yy[i]).argmin())])) * (yy[i] > -6.9), zz[i]); drape = []
    for i in range(nr):
        b = B(); [b.cyl(g(x, i), g(x, i + 1), .032, C['steel'], 5) for x in xg]; [b.cyl(g(x0, i + 1), g(x1, i + 1), .032, C['steel'], 5) for x0, x1 in zip(xg, xg[1:])]; drape.append(b.build('drape'))
    pbl = [(o, k) for k, o in enumerate(pebbles(9, ((-.4, -.05), (0, 0), (0, 0)), (.26, .42), 8, 'stone'))]; b = B()
    for x in (-.15, -3.4, -6.6, -9.8, -12.5): b.cyl((x, NY, .15), (x, NY + .55, 3.9), .11, C['navy'], 12); b.box((x, NY, .12), (.5, .5, .14), C['steel']); b.cyl((x, NY + .55, 3.85), (x, NY - 2.0, .9), .03, C['black'], 6)
    posts = b.build('posts'); V, F = [], []; xs_ = np.arange(-.15, -12.51, -.38); zs_ = np.linspace(.35, 3.8, 11)
    def rib(A_, B_, w):
        n0 = len(V); V.extend([tuple(np.array(A_) - w), tuple(np.array(A_) + w), tuple(np.array(B_) + w), tuple(np.array(B_) - w)]); F.append((n0, n0 + 1, n0 + 2, n0 + 3))
    pt = lambda x, z: (x, NY + .55 * (z - .15) / 3.75, z)
    for x in xs_: [rib(pt(x, a), pt(x, b_), np.array([.04, 0, 0])) for a, b_ in zip(zs_, zs_[1:])]
    for z in zs_: [rib(pt(a, z), pt(b_, z), np.array([0, 0, .04])) for a, b_ in zip(xs_, xs_[1:])]
    NV = np.array(V); net = Dyn('net', NV, F, [C['green']]); wk = [worker(f'w{k}', k) for k in range(2)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; dashes(3.5, W, .02); fence('rail', -W + .3, -.2, 6.15, 0, .7, 'rail')
    for x, y, k, s_ in ((-2.6, -9.4, 'f', .62), (-6.0, -9.8, 'f', .74), (-9.6, -9.0, 'f', .66), (-11.8, -10.4, 'f', .7), (-4.4, -8.3, 's', .7), (-1.0, -10.6, 'a', .5), (-7.8, 7.4, 's', .6), (-2.2, 7.5, 't', .6)): plant(k, x, y, sec.z(x, y), s_)


def crv(): T = prof(ys); return [T, T - .30, np.minimum(T - .6, -3.4 + .2 * np.sin(ys * .6)), np.full(len(ys), ZB)]


def pose(t):
    u, nt, k = now(t); y, z, sp = fly(u, nt); wd = .16 * ez(t, E['ice'], 1.0) if E['rew'] + .6 < t < E['clean'] else 0.; show_ = t < E['rew'] + .5 or E['rew'] + .6 < t; kit.grow(rock, k * (ez(t, E['rew'] + .6, .3) if E['rew'] + .5 < t < E['wat'] else ez(t, E['clean'] + .55, .3) if t > E['clean'] + .4 else 1)); rock.location = (BX, y + wd * (u <= 0) + (wd if 0 < u < .3 else 0), z); rock.rotation_euler = (sp - .05 * (wd > 0) * (u <= 0), .2, .3)
    if t > E['clean'] + .4 and t < E['f2']: rock.location = (BX, A0[0][1], A0[0][2]); rock.rotation_euler = (0, .2, .3)
    for i, o in enumerate(slabs):
        y0 = (-5.25, -4.05, -3.3, -5.0, -4.2, -3.4, -5.3)[i]; z0 = float(prof(y0)) + .22; x0 = (-.35, -.6, -.4, -2.4, -3.2, -2.2, -4.6)[i]; v = t - E['scale'] - .16 * i; f = c01(v / .95); on = E['clean'] + .1 < t; o.location = (x0, y0 + (-.9 - y0 + .12 * i) * f, mix(z0, .35, f ** 1.8) + .7 * 4 * f * (1 - f) * .4); o.rotation_euler.x = -5 * f; kit.grow(o, o['s'] * (pop(t, E['clean'] + .1, .3) if v < 0 else 1 - c01((v - 1.3) / .4)) if on else 0)
    for i, o in enumerate(bolts): kit.grow(o, pop(t, E['bolt'] + .07 * i, .3) if t > E['clean'] else 0)
    for i, o in enumerate(drape): vis(o, t > E['mesh'] + .055 * i)
    K = np.array([(-6.6, 8.6), (-5.25, 7.7), (-4.75, 5.3), (-4.05, 4.8), (-3.55, 2.75), (-2.75, 2.3), (-2.2, .75)]); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(K, axis=0).T))])
    for o, i in pbl: f = c01((t - E['peb'] - .16 * i) / 1.5) ** 1.3; q = f * (L[-1] - .10 * (i % 4)); o.location = (-.12 - .10 * (i % 3), float(np.interp(q, L, K[:, 0])) + .06 + (.16 * (i % 5) if f > .98 else 0) * 0, float(np.interp(q, L, K[:, 1])) + .10 + (.18 * (i // 4) if f >= 1 else 0)); o.rotation_euler.x = -9 * f; kit.grow(o, o['s'] * c01(f * 12))
    p = pop(t, E['net'], .5); vis(posts, p > .02); posts.scale = (1, 1, max(p, .02)); vis(net.o, p > .9); v = t - E['f2'] - 1.62; A = 0.; zr = NZ
    if v > -.12: q0 = fly(max(1.62 + v, 0), True); A = max(0, q0[0] - NY + .86); zr = q0[1]
    q = NV.copy(); g = np.exp(-(np.abs(NV[:, 0] - BX) / 1.75) ** 3 - (np.abs(NV[:, 2] - zr) / 1.55) ** 3) * np.clip((3.95 - NV[:, 2]) / .5, 0, 1); q[:, 1] += np.maximum(0, A) * g; q[:, 2] -= .12 * max(0, A) * g; net.set(q)
    for i, (o, x, y_) in enumerate(((wk[0], -3.4, -7.6), (wk[1], -8.2, -7.7))): kit.grow(o, 1.1 * inout(t, E['clean'] + .1 + .1 * i, E['f2'] - .4, .35, .3)); o.location = (x, y_, 9.72); o.rotation_euler.z = .3
    on = t > E['f2'] + 2.4 or t < E['f0'] - .2
    for o, x0, v_, y_ in ((cars[0], -10.4, 1.9, 2.4), (cars[1], -2.6, -1.8, 4.6)): x = (x0 + v_ * (t if t < 8 else t - E['f2'])) % W - W; drive(o, x, y_, .02, W, 0 if v_ > 0 else math.pi, (1 - ez(t, E['f0'] - .45, .3)) if t < 8 else ez(t, E['f2'] + 2.5, .4), 2.4)


def overlay(p):
    t = p.t; u, nt, k = now(t); y, z, _ = fly(u, nt)
    p.lab('rock', (BX + .9, A0[0][1], A0[0][2]), (-1.2, 10.6), .6, E['f0'] + .1)
    f = fade(t, E['wat'], E['f1'] - .2, .3, .3); w = .05 + .20 * ez(t, E['ice'], 1.0); g = eo(t, E['wat'], .9)
    if f > 0:
        Z = np.linspace(9.55, 9.55 - 1.55 * g, 16); yc = -7.10 + .05 * np.sin(Z * 7); wd = w * np.clip((Z - 7.7) / 1.8, .15, 1); q = np.vstack([p.S(yc - .03, Z, .12), p.S((yc + wd + .10)[::-1], Z[::-1], .12)]); i_ = ez(t, E['ice'], .6); p.poly(q, tuple(mix(a, b, i_) for a, b in zip(BLUE, (.93, .97, 1.))), .98, NAVY, 4, f); p.flow(p.S([-8.8, -7.9, -7.15], [9.9, 9.8, 9.55], .1), 5, .5, 8, BLUE, f * (1 - i_))
    p.lab('wat', (.12, -7.05, 8.9), (-8.4, 7.2), E['wat'] + .3, E['ice'] - .05); a, b = E['ice'] + .1, E['f1'] - .3; [p.ar((-7.0 + .1, zz), (-7.0 + 1.0, zz), a, b, RED, 17, .9) for zz in (8.5, 9.1)]; p.tg('ice', (-4.4, 9.9), a + .1, b)
    for e, n in (('f0', False), ('f1', False), ('f2', True)):
        for i, q in enumerate(A0[1:4] if not n else A0[1:3]): p.dust(E[e] + q[0], [(BX + .2 * j, q[1] + .3 * (j - 1), q[2] - .8) for j in range(4)], .9 if i < 2 else 1.5, .7 if i < 2 else 1.5, 3 + i, 44 if i < 2 else 84, (.82, .82, .80))
        v = t - E[e]
        if .05 < v < 3.2: m = np.array([fly(x, n)[:2] for x in np.linspace(0, min(v, 2.45 if not n else 1.6), 60)]); p.line(p.S(m[:, 0], m[:, 1], BX), WH, 6, .95 * c01((3.2 - v) / .5), (4, 15), 0)
    p.tg('fast', (-.4, 5.6), E['f1'] + 1.0, E['clean'] + .1); p.tg('loose', (1.6, 5.2), E['scale'] + .3, E['bolt'] + .2); p.lab('bolt', (.2, -3.75, 4.0), (1.7, 6.6), E['bolt'] + .5, E['mesh'] + .2); p.lab('mesh', (.1, -4.55, 5.4), (1.4, 7.4), E['mesh'] + .9, E['net'] + .1)
    p.lab('net', (-.1, NY + .5, 3.6), (4.6, 5.6), E['net'] + .5, E['f2'] + 1.5); p.lab('give', (BX, NY + 1.3, 1.6), (6.0, 4.6), E['f2'] + 1.9, E['end'] + .2)
