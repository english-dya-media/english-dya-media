"""How do you tunnel through a mountain? Drill and blast in general terms, rock arch, bolts, sprayed concrete."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '22_mountain_tunnel'; SEED = 22; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (300, 350)
YL, YH, W, ZB, HT, RT, YP, F0, STEP = -12., 12., 12.4, -5., 4.4, 2.6, -6.4, 1.2, 2.8
def top(y): y = np.asarray(y, float); return np.where(y < YP, 0., 5.7 + 5.0 * np.exp(-((y - 4.2) / 4.6) ** 2) + .25 * np.sin(y * 1.4) + .5 * sms(6, 12, y))
LABELS = dict(rock=('Solid rock', ''), jumbo=('Drilling machine', 'navy'), holes=('Deep holes', 'or'), n1=('1', 'red'), n2=('2', 'or'), n3=('3', 'navy'), seq=('Middle first', 'red'), fan=('Fresh air', 'blue'), arch=('Rock arch', 'gr'), bolt=('Steel bolts', 'navy'), shot=('Sprayed concrete', ''), good=('Good rock: long steps', 'gr'), bad=('Broken rock: short steps', 'red'), car=('Rock out', 'or'))


def timeline(s):
    s.shot('A', (-6, 0, 2), 32, -33, 17); s.shot('B', (0, .6, 2.0), 20.8, -13, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)] + [(0, 3, 10.5)], 34, 985)
    t = s.say("This tunnel goes straight through solid rock. | How do you make one?", .5); s.head('', 'How do you tunnel<br>through a mountain?', 0, t + .2); s.ev(rew=t + .2)
    c = s.move('B', t + .2, 1.15); s.head('Step 1', 'Drill the face', c - .3); t = s.say("First, a machine drills a pattern of deep holes | into the rock face.", c - .1); s.ev(drill=s.cut(0) + .1); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Break it in order', t + .4); t = s.say("The holes are charged, and everyone leaves. | Then they fire a fraction of a second apart, | from the middle outward.", t + .45); s.ev(leave=s.cut(0) + .4, order=s.cut(1), blast=t + .15); s.heads[-1][3] = t + 1.2
    s.head('Step 3', 'Clear it', t + 1.3); t = s.say("Fans push in fresh air, | and loaders carry the broken rock out.", t + 1.35); s.ev(fan=s.cut(0), load=s.cut(1) - .2); s.heads[-1][3] = t + .5
    s.head('What holds it up?', 'The rock itself', t + .6); t = s.say("Now the tunnel has to hold itself up. | The rock around it works like an arch.", t + .7); s.ev(arch=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('Step 4', 'Help the arch', t + .4); t = s.say("Steel bolts and sprayed concrete | keep that arch together.", t + .45); s.ev(bolt=s.cut(0), shot=s.cut(0) + 1.0); s.heads[-1][3] = t + .3
    s.head('And again', 'Step by step', t + .4); t = s.say("Good rock means long steps. | Broken rock means short steps, | and more support.", t + .45); s.ev(good=s.cut(0), bad=s.cut(1)); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'The mountain carries<br>the mountain', c - .3); t = s.say("The mountain carries the mountain. | We only help it.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['drill'], 3.0, -39); [s.sound('rumble', s.E['blast'] + .16 * i, 1.6, g, k) for i, (g, k) in enumerate(((.30, 4), (.34, 5), (.42, 9)))]; s.sound('water', s.E['fan'], 2.0, -46); s.sound('drill', s.E['bolt'], .9, -43); s.sound('water', s.E['shot'], 1.4, -42)
    for k in ('order', 'arch', 'good', 'bad'): s.sound('pop', s.E[k], 620, -30)


def face_(t):
    """Position of the working face; it advances to the right."""
    if t < E['rew'] + .9: return mix(YH + .1, F0, ez(t, E['rew'], .8))
    return F0 + STEP * ez(t, E['blast'] + .32, .16) + 1.2 * 0 + (YH + .1 - F0 - STEP) * ez(t, E['end'] - .1, .9)
def supp(t):
    """End of the sprayed concrete."""
    if t < E['rew'] + .9: return mix(YH + .1, F0 - 1.6, ez(t, E['rew'], .8))
    return F0 - 1.6 + (STEP + .9) * ez(t, E['shot'], 1.3) + (YH + .8 - F0 - STEP) * ez(t, E['end'] - .1, .9)
def horse(r=0., n=26):
    """Half horseshoe profile (x, z), from the crown down to the floor; r shrinks it."""
    a = np.linspace(math.pi / 2, math.pi, n); R1 = RT - r; zc = HT - RT; return np.concatenate([np.stack([R1 * np.cos(a), zc + R1 * np.sin(a)], -1), [[-R1, zc * .5], [-R1 * .97, 0.]]])
def hx2(r=0.):
    """Whole outline of the cross-section (y, z) for the small diagram."""
    h = horse(r); return np.concatenate([h[::-1], (h * (-1, 1))[1:]])


def build():
    global sec, ys, bore, lin, floor, jumbo, drods, duct, muck, bolts, exc, trk, cars, wk, fz, fm, frame, slab, chunks
    ys = grid(YL, (YP,), YH, step=.45); ys = np.unique(np.round(np.concatenate([ys, np.arange(.4, 6., .2)]), 4)); RL, CL = lit('rock', .30), lit('conc', .34); T = top(ys); mt = [C['weath'], C['rock'], C['rock']]; snow = lambda x, y: np.where(y < YP, np.where(np.abs(x + 1.9) < 1.7, 1, 0), 0)
    sec = Sec('ground', ys, crv(), mt, [C['grass'], C['asph'], C['ice'], C['rock']], None, W=W, amp=0., seed=5, step=.5); X, Y = sec.X, sec.Y; dz = np.where(Y > YP, T[None] - (1 - np.exp(-((X + .0) / 9.) ** 2)) * .33 * T[None] + 1.15 * fbm(X * .42 + 3, Y * .42, 3, 7) * np.clip(-X / 2.2, 0, 1) * np.clip((Y - YP) / 1.5, 0, 1), 0.); sec.zz = dz; sec.gz = lambda x, y: float(dz[int(np.abs(sec.xs - x).argmin()), int(np.abs(ys - y).argmin())])
    zc_ = np.minimum(np.minimum(dz[:-1, :-1], dz[1:, 1:]), np.minimum(dz[1:, :-1], dz[:-1, 1:])).ravel(); st = (np.abs(dz[:-1, 1:] - dz[:-1, :-1]).ravel() > 2.); road = (sec.yc < YP) & (np.abs(sec.xc + 1.5) < 1.5); m = np.where(road, 1, np.where(zc_ > 9.0 + .5 * np.sin(sec.yc * 3 + sec.xc * 2), 2, np.where(st, 3, 0))); c = crv(); c[0] = np.zeros(len(ys)); sec.base = c; sec.set(c, dz=dz, topm=lambda x, y: m)
    for n, (a, b_, tp, zb) in enumerate(((YP + .15, YH - .02, lambda y: top(y) - .95, HT + .25), (YL + .02, YH - .02, lambda y: 0 * y - .45, ZB + .02))): rockface(f'rf{n}', a, b_, tp, zb, C['rock'], None, None, 71 + n, .16, .012, 90, 22)
    def shell(n, r, mt_, x=0.): h = horse(r); k = len(h); V = [(q[0] + x, y, q[1]) for y in (0, 1) for q in h]; return add(n, nmesh(n, V, [(i, i + 1, i + 1 + k, i + k) for i in range(k - 1)], [C[mt_]], None, True))
    bore, lin = shell('bore', 0, RL), shell('lin', .10, CL); floor = B().box((-RT / 2 + .01, .5, -.06), (RT, 1, .14), C[lit('asph', .2)]).build('floor'); slab = B().box((.02, .5, HT + .035), (.06, 1, .16), C['conc']).build('crown')
    h = horse(-.42); g = horse(.0); k = len(h); V = [(q[0], YP - e, q[1]) for e in (.30, 0) for P in (h, g) for q in P]; F = [(i, i + 1, i + 1 + k, i + k) for i in range(k - 1)] + [(k + i, k + i + 1, 3 * k + i + 1, 3 * k + i) for i in range(k - 1)] + [(i, i + 1, 2 * k + i + 1, 2 * k + i) for i in range(k - 1)]; frame = add('frame', nmesh('frame', V, F, [C['conc']])); frame.location.x = .02; add('mouth', nmesh('mouth', [(q[0], YP - .012, q[1]) for q in g] + [(0, YP - .012, 0)], [tuple(range(len(g) + 1))], [C['black']]))
    b = B(); P = M['orange']; b.box((-1.2, 0, 1.0), (3.6, 1.5, .9), P); b.box((-2.6, 0, 1.3), (.9, 1.6, 1.3), M['dark']); b.box((.2, .45, 1.75), (1.0, .8, 1.1), P); b.box((.25, .45, 1.95), (1.02, .84, .6), M['glass']); [b.cyl((x, s_ * .55, .42), (x, s_ * .85, .42), .42, M['rubber'], 18) for x in (-2.3, .1) for s_ in (-1, 1)]
    for y, z0, z1 in ((-.45, 1.3, 3.3), (0., 1.2, 2.2), (.35, 1.0, 1.0)): b.cyl((.5, y * .6, z0), (2.3, y, z1), .13, P, 12); b.box((3.0, y, z1), (3.2, .22, .22), C['yellow']); b.box((1.8, y, z1 + .2), (.7, .3, .3), M['dark'])
    jumbo = b.build('jumbo', None, .03); drods = [rod('dr', .06, M['steel'], 10) for _ in range(3)]; duct = B().cyl((0, 0, 0), (0, 1, 0), .34, C[lit('grout', .25)], 20).build('duct'); chunks = pebbles(34, ((-1.6, .10), (-2.2, .9), (.1, 1.5)), (.5, 1.05), 9, 'rock'); [o.__setitem__('p', tuple(o.location)) for o in chunks]; [o.__setitem__('z', o.location.z * max(.12, 1 - abs(o.location.y + .3) / 2.4)) for o in chunks]
    bolts = []
    for i, y in enumerate(np.arange(YP + .9, YH, 1.3)): o = B().cyl((.30, 0, HT), (.30, 0, HT + 2.5), .07, C['navy'], 10).cyl((.30, 0, HT - .02), (.30, 0, HT + .10), .20, C['steel'], 14).build('bolt'); o.location.y = y; bolts.append((o, y))
    exc = Excavator('exc', M['yellow']); trk = Tipper('trk', M['white'], M['blue']); cars = [toycar('c1', '#e8452f'), toycar('c2', '#f7f7f4', True)]; wk = [worker(f'w{k}', k) for k in range(2)]
    q = lambda z: (8.0 + .20 * z - .8, z), 0; fz = [extrude(f'fz{i}', [(8.0 + .2 * z0 - .85, z0), (8.0 + .2 * z0 + .85, z0), (8.0 + .2 * z1 + .85, z1 + (top(8.0 + .2 * z1 + .85) - z1 - .75 if i == 0 else 0)), (8.0 + .2 * z1 - .85, z1 + (top(8.0 + .2 * z1 - .85) - z1 - .75 if i == 0 else 0))], .26, -.1, 'fill') for i, (z0, z1) in enumerate(((HT, 9.), (ZB + .02, 0.)))]; fm = extrude('fm', [(7.15, 0), (8.85, 0), (8.0 + .2 * HT + .85, HT), (8.0 + .2 * HT - .85, HT)], .05, -.1, 'fill')
    for x, y, k, s_ in ((-6.0, -10.6, 'f', .8), (-9.4, -8.6, 'f', .95), (-10.8, -10.8, 'a', .7), (-4.6, -8.4, 's', .8), (-8.2, -4.4, 'f', .6), (-4.4, -4.8, 'f', .55), (-10.6, -2.2, 'f', .62), (-5.6, 10.6, 'f', .55), (-9.6, 9.6, 'f', .6), (-3.4, 8.9, 'f', .48), (-7.2, -1.6, 'f', .5)): plant(k, x, y, sec.gz(x, y), s_)


def crv(): T = top(ys); return [T, np.where(ys > YP, T - .8, -.3), np.full(len(ys), -.9), np.full(len(ys), ZB)]


def pose(t):
    F = face_(t); S = min(supp(t), F - .1); k = round(F, 3)
    if k != getattr(sec, 'key', None): sec.key = k; op = (ys > YP - .001) & (ys < F); sec.set(sec.base, dz=sec.zz, topm=None, gap=(np.where(op, HT, 0), np.where(op, 0., 0)))
    for o, y1 in ((bore, F), (floor, F), (lin, S), (slab, S)): y1 = min(y1, YH - .02); vis(o, y1 > YP + .1); o.location.y = YP; o.scale.y = max(.01, y1 - YP)
    lin.location.x = .004; bs = min(F0 - 1.4 + (STEP + .7) * ez(t, E['bolt'], .9), F) if E['rew'] + .9 < t < E['end'] else S + .2
    for i, (o, y) in enumerate(bolts): g = c01((bs - y) / .5) if not (y > F0 - 1.4) else pop(t, E['bolt'] + .22 * (y - F0 + 1.4), .3) if E['rew'] + .9 < t < E['end'] and y < bs + 9 and y < F0 + STEP - .2 else c01((bs - y) / .5) * (0 if E['rew'] + .9 < t < E['end'] else 1); vis(o, g > .03); o.scale = (1, 1, max(g, .03)); o.location.z = HT * (1 - max(g, .03))
    hk = t < E['rew'] + 1; back = 9.5 * ez(t, E['leave'], 1.5); kj = inout(t, E['drill'] - 1.0, E['leave'] + 1.6, .4, .3); jy = F0 - 4.95 - back; jumbo.location = (-1.0, jy, .02); jumbo.rotation_euler.z = math.pi / 2; kit.grow(jumbo, kj * .98)
    for i, o in enumerate(drods): z = (3.3, 2.2, 1.0)[i]; u = c01((t - E['drill'] - .15 - .2 * i) / 2.4) * (1 - ez(t, E['leave'] - .3, .3)); bar(o, (.0 + .06, jy + 4.4, z + .02), (.06, F0 - .1 + 2.7 * u, z + .02), kj > .9 and u > .01 and t < E['leave'] + .05)
    d1 = inout(t, E['fan'] - .9, E['end'], .4, .3); vis(duct, d1 > .03 and not hk); duct.location = (-1.25, YP - .8, HT - .72); duct.scale = (max(d1, .03), max(.1, F0 - 1.6 - YP + .8), max(d1, .03))
    b = ez(t, E['blast'] + .30, .35); lo = 1 - c01((t - E['load'] - .5) / 2.6)
    for i, o in enumerate(chunks): px_, py, pz = o['p']; g = b * c01(lo * 1.35 - i / 34 * .35); o.location = (px_ * 1.0, F0 + STEP - 1.6 + py * (.4 + .6 * b) + .4, o['z'] + .3 * math.sin(math.pi * b) + .05); kit.grow(o, o['s'] * g if t > E['blast'] + .3 else 0)
    e = inout(t, E['load'] - .3, E['load'] + 3.5, .35, .3)
    if e > .02: digging(exc, -1.1, F0 - 2.0, .03, math.pi / 2, (t - E['load']) * .8, 1, e * .44, .42)
    else: show(exc.root, False)
    v = E['load']; kt = inout(t, v - .1, v + 4.3, .35, .3); trk.pose(-1.3, -2.6 - 2.6 * ei(t, v + 2.9, 1.5), .03, -math.pi / 2, 0, .2 + .8 * c01((t - v) / 2.6), True); machine(trk.root, kt * .46)
    on = hk or t > E['end'] + .5
    for o, x, v_, y0 in ((cars[0], -1.0, 2.2, -9.), (cars[1], -1.9, -2.0, 6.)): u = y0 + v_ * (t if hk else t - E['end']); u = (u - YL) % (YH - YL) + YL; q = min(u - YL, YH - u); o.location = (x, u, .03); o.rotation_euler.z = math.copysign(math.pi / 2, v_); kit.grow(o, c01((q - 2.2) / .6) * ((1 - ez(t, E['rew'] - .1, .3)) if hk else ez(t, E['end'] + .5, .4)) * .92)
    for i, (o, x, y) in enumerate(((wk[0], -.45, -2.2), (wk[1], -.5, -.6))): kit.grow(o, 1.12 * inout(t, E['drill'] - .8, E['leave'] + .3, .35, .3) + 1.12 * inout(t, E['bolt'] - .8, E['end'], .35, .3)); o.location = (x, y - (0 if t > E['blast'] else back * .3), .04); o.rotation_euler.z = 1.4
    vis(fm, not hk and t < E['end'] + .1)


def card(p, a, cx=540, cy=1290):
    """Small view of the face from the front."""
    p.card(cx - 250, cy - 190, 500, 372, a); s_ = 62; return lambda q: np.stack([cx + np.asarray(q)[:, 0] * s_, cy + 145 - np.asarray(q)[:, 1] * s_], -1)
def holes():
    out = [(0, 1.9, 0)] + [(.42 * math.cos(q), 1.9 + .42 * math.sin(q), 0) for q in np.arange(.5, 6.6, math.pi / 2)] + [(1.25 * math.cos(q), 1.95 + 1.15 * math.sin(q), 1) for q in np.arange(0, 6.2, math.pi / 5)]; h = hx2(.28); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(h, axis=0).T))]); u = np.linspace(0, L[-1], 17); out += [(np.interp(q, L, h[:, 0]), np.interp(q, L, h[:, 1]), 2) for q in u]; return out + [(x, .28, 2) for x in (-1.4, -.5, .5, 1.4)]


def overlay(p):
    t = p.t; F = face_(t); RK, RKD = (.60, .65, .70), (.36, .40, .45)
    p.tg('rock', (6.2, 8.1), E['drill'] - .6, E['leave']); p.lab('jumbo', (.1, F0 - 5.0, 1.6), (-5.8, 8.3), E['drill'] - .3, E['leave'] + .2)
    a = fade(t, E['drill'] + .4, E['blast'] + .15, .3, .15)                  # pattern of holes
    if a > 0:
        m = card(p, a); p.poly(m(hx2(-.5)), RK, 1, None, 5, a); p.poly(m(hx2()), (.72, .76, .80), 1, NAVY, 5, a); H_ = holes(); n = len(H_); w = (t - E['order']) / .42
        for i, (x, z, g) in enumerate(H_):
            if t > E['drill'] + .5 + 2.2 * i / n: fired = t > E['order'] and (w % 4.6) > g + .2; c = (RED, OR, NAVY)[g] if t > E['order'] else NAVY; q = m([(x, z)])[0]; p.dot(q, 13 if fired else 9, c if fired or t < E['order'] else (.55, .60, .66), a, 3)
        p.tag('holes', (540, 1070), fade(t, E['drill'] + .6, E['order'] - .1), E['drill'] + .6); p.tag('seq', (540, 1070), fade(t, E['order'], E['blast'] + .1), E['order'])
    for i in range(3): p.dust(E['blast'] + .16 * i + .05, [(.2 - .3 * j, F0 + .2 + .85 * i + .2 * (j % 3), .7 + .75 * (j % 5)) for j in range(10)], 1.7, .7, 5 + i, 96, (.80, .81, .82))
    u = t - E['blast']
    if 0 < u < .55: [p.glow(p.S([F0 + STEP * v, F0 + STEP * v + .15, F0 + STEP * v - .1, F0 + STEP * v + .05], [0, 1.4, 2.9, HT]), RED, 6, max(0, 1 - abs(u - .16 * i - .1) * 5)) for i, v in enumerate((.25, .6, .95))]
    f = fade(t, E['fan'], E['arch'] - .8, .4, .4)
    if f > 0: [p.stream(p.S([-8.6, F0 - 1.9, F0 + .4 + .4 * i, F0 + STEP - .7 + .1 * i], [HT - .72, HT - .72, HT - .9 - .5 * i, HT - 1.2 - .8 * i], .1), 4, .42, 60, 6, (.35, .72, .95), f, .4 * i) for i in range(3)]
    p.lab('fan', (-.8, -2.6, HT - .72), (-4.6, 7.4), E['fan'] + .1, E['load'] + .7); p.tg('car', (-2.6, -1.9), E['load'] + .3, E['arch'] - .7)
    a = fade(t, E['arch'], E['good'] - .1, .3, .3)                           # the arch, bolts, sprayed concrete
    if a > 0:
        m = card(p, a); p.poly(m(hx2(-.95)), RK, 1, None, 5, a); p.poly(m(hx2()), (.20, .24, .29), 1, None, 5, a); g = eo(t, E['arch'] + .1, .9); h = m(hx2(-.52)); n = len(h) // 2; k = max(3, int((n - 2) * g)); p.curve(h[n:n + k], GR, 17, a, 2.3); p.curve(h[::-1][n:n + k], GR, 17, a, 2.3)
        o = hx2(); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(o, axis=0).T))]); e = hx2(-.95)
        for i, q in enumerate(np.linspace(.16, .84, 9) * L[-1]):
            r = eo(t, E['bolt'] + .07 * i, .3)
            if r > .02: a0 = np.array([np.interp(q, L, o[:, j]) for j in (0, 1)]); a1 = np.array([np.interp(q, L, e[:, j]) for j in (0, 1)]); d = (a1 - a0) / np.linalg.norm(a1 - a0); p.line(m([a0, a0 + d * 1.0 * r]), NAVY, 9, a, None, 5)
        r = eo(t, E['shot'], 1.0); r > .02 and p.line(m(o)[:max(2, int(len(o) * r))], (.90, .90, .87), 15, a, None, 4)
        p.tag('arch', (540, 1070), fade(t, E['arch'] + .3, E['bolt'] - .1), E['arch'] + .3)
    p.lab('bolt', (.4, F0 + .1, HT + 1.9), (-4.0, 8.2), E['bolt'] + .5, E['good'] - .1); p.lab('shot', (.1, F0 + .9, HT + .05), (6.7, 7.3), E['shot'] + .8, E['good'] - .1)
    a, b = E['good'], E['end'] + .1; p.ar((F + .05, 2.2), (F + 3.0, 2.2), a, b, GR, 24, .4); p.tg('good', (-.8, -2.0), a + .1, b); a = E['bad']; f = fade(t, a, b); [p.ar((7.35 + .62 * i, 2.2), (7.35 + .62 * i + .52, 2.2), a + .18 * i, b, RED, 15, .4, .3, 2.2) for i in range(3)]; p.tg('bad', (4.4, -3.6), a + .1, b)
