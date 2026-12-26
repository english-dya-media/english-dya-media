"""Why does the street sink above a tunnel? Tail gap, settlement trough, grouting."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '06_tunnel_settlement'; SEED = 6; FLOOR = -1.2
YL, YH, W, ZB = -12., 12., 14., -15.6; ZC, RE, RO, RI = -8.9, 3.25, 2.86, 2.48; IY = 4.6; SM = 1.05
LABELS = dict(tbm=('Tunnel boring machine', 'navy'), gap=('Gap', 'red'), lin=('Tunnel lining', ''), clo=('Ground moves in', 'red'), tr=('Settlement bowl', 'red'), nts=('Exaggerated', ''), less=('Sinks less', 'navy'), more=('Sinks more', 'red'), crk=('Cracks', 'red'), gro=('Grout', 'or'), sen=('Sensors', 'blue'))
l1 = lambda y: -4.6 + .22 * np.sin(np.asarray(y) * .6 + 1); l2 = lambda y: -13.4 + .25 * np.sin(np.asarray(y) * .7)


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 36, 21); s.shot('B', (0, .2, -4.1), 20.4, 13, 7); s.shot('S', (0, -3.4, -2.0), 17.2, 22, 11)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1020)
    t = s.say("A tunnel passes under this street, | and the street sinks. | Only by millimeters. | But why?", .5); s.head('', 'Why does the street<br>sink above a tunnel?', 0, t + .2); s.ev(sink=s.cut(1) - .1)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('The cause', 'A thin gap', c - .3); s.ev(bore=c - .25); t = s.say("The machine cuts a hole | slightly bigger than the tunnel | it leaves behind.", c + .1); s.ev(gone=s.cut(1) - .1, gap=s.cut(2) - .3); t = s.say("Leave that gap empty, | and the ground closes it.", t + .4); s.ev(close=s.cut(1) - .1); s.heads[-1][3] = t + .3
    s.head('At the surface', 'A wide, shallow bowl', t + .4); t = s.say("The movement spreads upward, | and the surface becomes | a wide, shallow bowl.", t + .45); s.ev(spread=s.cut(0) + .1, bowl=s.cut(1) - .1); s.heads[-1][3] = t + .45
    c = s.move('S', t + .4, 1.05); s.head('Who suffers?', 'Buildings on the slope', c - .5); t = s.say("Buildings on the slope suffer most. | One side sinks more than the other, | and that is what cracks walls.", c - .35); s.ev(diff=s.cut(1), crk=s.cut(2)); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.05); s.ev(heal=t + .3); s.head('The fix', 'Fill the gap first', c - .4); t = s.say("So while the machine moves, | it pumps grout into that gap, | before the ground can close it.", c - .2); s.ev(grout=s.cut(1) - .05); s.heads[-1][3] = t + .35
    s.head('Keep watching', 'Day and night', t + .5); t = s.say("And sensors watch the street and the buildings, | day and night.", t + .55); s.ev(sens=s.cut(0) + .2); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.25); s.ev(end=c - .9); s.head('', 'Nobody above<br>should notice', c - .3); t = s.say("The best tunnel | is the one nobody above ever notices.", c - .3, False); s.end = t + 1.6
    s.sound('rumble', s.E['sink'], 1.8, .20); s.sound('drill', s.E['bore'], 2.2, -38); s.sound('rumble', s.E['close'], 1.8, .18); s.sound('water', s.E['grout'], 2.0, -42)
    for k in ('gap', 'bowl', 'diff', 'crk', 'grout', 'sens'): s.sound('pop', s.E[k], 620, -30)


def amp(t):
    """Depth of the bowl (exaggerated)."""
    if t < E['rew'] + 1: return SM * .8 * ez(t, E['sink'], 1.3) * (1 - ez(t, E['rew'], .9))
    return SM * (.28 * ez(t, E['close'], 1.0) + .72 * ez(t, E['bowl'], 1.5)) * (1 - ez(t, E['heal'], 1.0))
def hole(t):
    if t < E['rew'] + .9: return (RO + .02) * (1 - ez(t, E['rew'], .8))
    return RE * ez(t, E['bore'], .55) - (RE - RO - .02) * ez(t, E['close'], 1.0) * (1 - ez(t, E['heal'], .9))
def sz(y, z, S): y = np.asarray(y, float); i = IY * np.clip((ZC - np.asarray(z, float)) / ZC, .32, 1.); return -S * np.minimum(IY / i, 1.6) * np.exp(-y ** 2 / 2 / i ** 2)
def slope(y, S): return S * y / IY ** 2 * math.exp(-y * y / 2 / IY ** 2)


def build():
    global sec, face, ys, lin, train, head, gsec, items, cars, gst, dash, stn, dark
    ys = np.unique(np.round(np.concatenate([np.arange(YL, -4., .4), np.arange(-4., 4.01, .14), np.arange(4., YH, .4), [YH]]), 3)); mt = [C['asph'], C['soil'], C['clay'], C['rock']]
    sec = Sec('ground', ys, crv(0.), mt, [C['grass'], C['asph'], C['pav']], lambda x, y: np.where(np.abs(y) < 3.3, 1, np.where(np.abs(y) < 5.0, 2, 0)), W=W, amp=.06, seed=5, flat=lambda y: np.clip((np.abs(y) - 5.4), 0, 1), front=False); face = Face('face', ys, [sec.T[0]] + crv(0.)[1:], mt, [2, 26, 58, 8], rock=(3,), inner=[C['asph'], C['void'], C['clay2'], C['rock']], amp=.2)
    n = 60; a = np.linspace(0, 2 * math.pi, n + 1); b = B(); cs = [(math.sin(q), -math.cos(q)) for q in a]
    for i in range(n):
        (s0, c0), (s1, c1) = cs[i], cs[i + 1]; b.raw([(.03, RO * s0, RO * c0), (.03, RI * s0, RI * c0), (.03, RI * s1, RI * c1), (.03, RO * s1, RO * c1)], [(0, 1, 2, 3)[::-1]], C['conc'])
        for k in range(10): x0, x1 = .03 - 1.38 * k, .03 - 1.38 * (k + 1); b.raw([(x0, RI * s0, RI * c0), (x1, RI * s0, RI * c0), (x1, RI * s1, RI * c1), (x0, RI * s1, RI * c1)], [(0, 1, 2, 3)], C['conc'] if k % 2 else C['conc2'], True)
        b.raw([(.03, RO * s0, RO * c0), (.03, RO * s1, RO * c1), (-W, RO * s1, RO * c1), (-W, RO * s0, RO * c0)], [(0, 1, 2, 3)], C['conc2'], True)
    for q in np.arange(.3, 6.28, 6.283 / 6): b.box((.035, (RO + RI) / 2 * math.sin(q), -(RO + RI) / 2 * math.cos(q)), (.03, .05, RO - RI - .02), C['slate'], Matrix.Rotation(q, 3, 'X'))
    lin = b.build('lining'); lin.location = (0, 0, ZC); dark = B().cyl((-W + .2, 0, ZC), (-W + .1, 0, ZC), RI + .05, C['hole'], 40).build('dark'); b = B()
    b.box((-W / 2 + .02, 0, -2.02), (W, 2.9, .30), C['conc2']); [b.box((-W / 2 + .02, y, -1.80), (W, .12, .16), C['steel']) for y in (-.72, .72)]; b.prism([(-W + 1, -1.7), (-W + 1, 1.35), (-1.7, 1.35), (-1.15, .7), (-1.0, -1.7)], -1.32, 1.32, C['white']); b.box((-1.22, 0, .30), (.42, 2.1, .95), C['glass'], Matrix.Rotation(-.18, 3, 'Y')); b.box((-1.02, 0, -1.05), (.10, 2.66, .34), C['red'])
    for y in (-.85, .85): b.cyl((-1.0, y, -.62), (-.93, y, -.62), .17, C['yellow'], 16)
    train = b.build('train', None, .05); train.location = (0, 0, ZC); b = B(); b.cyl((-.55, 0, 0), (.16, 0, 0), RE - .06, C['navy'], 56)
    for k in range(6):
        q = k * math.pi / 3; m = Matrix.Rotation(q, 3, 'X'); b.box(m @ Vector((.20, 0, 1.75)), (.14, .62, 2.5), C['yellow'], m); b.box(m @ Vector((.18, .80, 2.0)), (.06, .52, 1.7), C['hole'], m)
        for r_ in (1.0, 1.7, 2.4, 2.95): p_ = m @ Vector((.26, 0, r_)); b.cyl(p_, p_ + Vector((.16, 0, 0)), .19, M['steel'], 14)
    b.cyl((.1, 0, 0), (.42, 0, 0), .72, C['yellow'], 30); b.cyl((.4, 0, 0), (.5, 0, 0), .34, M['steel'], 20); b.raw([((.17), (RE - .16) * math.sin(q), (RE - .16) * math.cos(q)) for q in a[:-1]] + [(.17, (RE - .40) * math.sin(q), (RE - .40) * math.cos(q)) for q in a[:-1]], [(i, (i + 1) % n, (i + 1) % n + n, i + n)[::-1] for i in range(n)], M['mast']); head = b.build('head', None, .012); head.location = (.05, 0, ZC); gsec = []
    for i in range(30):
        for s_ in (-1, 1): q0, q1 = [math.pi * j / 30 * s_ for j in (i, i + 1.02)]; V = [(.02, r_ * math.sin(q), -r_ * math.cos(q)) for q, r_ in ((q0, RO - .01), (q1, RO - .01), (q1, RE + .02), (q0, RE + .02))]; o = add('gs', nmesh('gs', V + [(-1.2, y, z) for _, y, z in V], [(0, 1, 2, 3)], [C['grout']])); o.location = (0, 0, ZC); gsec.append((o, i))
    items = []; put_ = lambda o, x, y, z=0., tilt=True: items.append((o, x, y, z, tilt))
    put_(tower('flat', 5.4, 5.0, 5.6, 'terra', 3, 3, 3, shop=True, hut=False), -3.7, -8.2); put_(tower('off', 5.2, 5.0, 7.0, 'sky', 3, 3, 4, hut=False), -10.4, -8.3); put_(house('house', 5.0, 4.4, 3.3, 'cream', 'roof'), -4.0, 8.4)
    for x, y, k, s_ in ((-8.4, 7.4, 'a', .72), (-11.2, 9.2, 'c', .66), (-12.6, 6.6, 'b', .6), (-.9, 11.0, 's', .7), (-8.0, 10.6, 'f', .66), (-.8, 6.0, 't', .6)): put_(plant(k, x, y, 0, s_), x, y, -.06)
    put_(lamp(0, 0, 0, 1), -7.2, -3.9, .0); put_(lamp(0, 0, 0, -1), -2.0, 3.9, .0); put_(lamp(0, 0, 0, -1), -11.0, 3.9, .0); dash = [boxat('dash', (0, 0, .02), (1.5, .15, .03), 'line') for _ in range(5)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#f7f7f4', True)]
    gst = stones(40, YL + .4, YH - .4, -12.6, -.9, lambda y, z: abs(z - float(l1(y))) > .4 and math.hypot(y, z - ZC) > RE + .7, None, (.15, .42)); [setattr(o.material_slots[0], 'link', 'OBJECT') or setattr(o.material_slots[0], 'material', C['clay2']) for o, y, z in gst if z < float(l1(y))]
    stn = [B().box((0, 0, 0), (.16, .30, .30), C['blue']).box((.09, 0, 0), (.04, .17, .17), C['white']).build('sensor') for _ in PTS]


PTS = [(-.95, -10.2, 4.6), (-.95, -6.2, 4.6), (-.95, -8.2, 2.4), (-1.5, 9.8, 2.9), (-1.5, 7.0, 2.9)]            # on the facades


def crv(S): z0 = np.zeros(len(ys)); rd = np.abs(ys) < 5.0; f = lambda c: c + sz(ys, c, S); return [z0 + sz(ys, z0, S), z0 + sz(ys, z0, S) - np.where(rd, .26, .0), f(l1(ys)), l2(ys), np.full(len(ys), ZB)]


def pose(t):
    S, Rh = amp(t), hole(t); key = (round(S, 4), round(Rh, 4)); hook, fin = t < E['rew'] + .8, t > E['end']
    if key != getattr(sec, 'key', None):
        sec.key = key; c = crv(S); sec.set([np.zeros(len(ys))] + c[1:], dz=np.repeat(c[0][None], sec.nx, 0)); void = (lambda Y, Z, r: ((lambda q: (q, np.where(q < 1, 13.4, 0.)))(np.hypot(Y, Z - ZC) / Rh))) if Rh > .05 else None; face.set([sec.T[0]] + c[1:], void)
        for o, y, z in gst: o.location.z = z + float(sz(y, z, S)) * (z > ZC)
    for o, x, y, z, tl_ in items: th = slope(y, S); o.location = (x, y, z + float(sz(y, 0, S))); o.rotation_euler.x = math.atan(th)
    for k, o in enumerate(dash): o.location = (-1.4 - 2.8 * k, 0, float(sz(0, 0, S)))
    w = 1 - ez(t, E['rew'], .4) if hook else (1. if t > E['gone'] else 0.); vis(lin, w > .5); vis(dark, w > .5); k = 1 - ez(t, E['rew'], .35) if hook else ez(t, E['end'] - .2, .5); vis(train, k > .03); train.location.x = -9 * (1 - k) if not hook else -9 * (1 - k)
    a = ez(t, E['bore'], .5) * (1 - ez(t, E['gone'], .55)); kit.grow(head, a); head.rotation_euler.x = 1.7 * (t - E['bore']) if a > 0 else 0; head.location.x = .05 + .25 * a
    g = c01((t - E['grout']) / 1.7) * (t > E['grout']); [vis(o, g * 30 > i) for o, i in gsec]
    for o, x0, y, v, h in ((cars[0], -10.8, 1.6, 1.5, 0.), (cars[1], -4.2, -1.6, -1.5, math.pi)): u = t if t < E['rew'] + 1 else max(0, t - E['end']) + 2; x = x0 + v * u; d = abs(x + W / 2) - (W / 2 - 2.9); o.location = (x, y, .02 + float(sz(y, 0, S))); o.rotation_euler = (math.atan(slope(y, S)) * (1 if h == 0 else -1), 0, h); kit.grow(o, (1 - c01(d / .7)) * (1 if t < E['rew'] + 1 else ez(t, E['rew'] + 1, .4)))
    for o, (x, y, z) in zip(stn, PTS): kit.grow(o, 1.25 * pop(t, E['sens'] + .1, .4)); o.location = (x, y, z)


def overlay(p):
    t = p.t; S, Rh = amp(t), hole(t); cr = lambda r, a: p.S(r * np.sin(a), ZC - r * np.cos(a), .16)
    p.tag('tbm', p.S(0, ZC + RE + .95)[0], fade(t, E['bore'] + .4, E['gone'] + .1), E['bore'] + .4)
    a = fade(t, E['gone'] + .5, E['spread']); p.label('lin', (.1, -2.0, ZC - 1.85), p.S(-6.6, -12.6)[0], a, E['gone'] + .5)
    a = fade(t, E['gap'], E['close'] + .35); r = (RE + RO) / 2; p.glow(cr(r, np.linspace(0, 6.283, 90)), RED, 12, a * (.75 + .25 * math.sin(t * 9))); p.label('gap', (.16, r * math.sin(2.2), ZC - r * math.cos(2.2)), p.S(7.0, -5.6)[0], a, E['gap'])
    a = fade(t, E['close'] + .1, E['spread'] + .6, .25, .4); g = eo(t, E['close'] + .1, .7)
    for q in np.arange(.3, 6.2, 6.283 / 12): p.arrow(*[cr(v, q)[0] for v in (RO + 2.0, RO + 2.0 - 1.75 * g)], RED, 14, a)
    p.tag('clo', p.S(6.9, -11.4)[0], a, E['close'] + .2)
    a = fade(t, E['spread'], E['bowl'] + 1.4, .3, .5)
    if a > 0:
        for y0 in (-2.2, 0, 2.2): u = eo(t, E['spread'], 1.1); q = p.S(y0 * np.linspace(.62, 1.35, 12), np.linspace(-1.2, ZC + RO + .5, 12)); m = max(2, int(12 * u)); p.curve(q[:m], RED, 15, a)
    a = max(fade(t, E['sink'] + .3, E['rew'] + .1, .4, .2), fade(t, E['bowl'], E['heal'] + .2, .4, .3)); y = np.linspace(YL, YH, 70)
    if a > 0: p.line(p.S(y, 0 * y + .02), WH, 6, a, (17, 13), 0); p.glow(p.S(y, sz(y, 0, S)), RED, 8, a)
    b = fade(t, E['bowl'] + .5, E['diff'] - .3); p.label('tr', (.1, 1.4, float(sz(1.4, 0, S))), p.S(6.6, -3.0)[0], b * (t < E['diff']), E['bowl'] + .5); p.tag('nts', p.S(6.6, -4.3)[0], fade(t, E['bowl'] + .8, E['diff'] - .3), E['bowl'] + .8)
    a = fade(t, E['diff'], E['heal'] + .1)
    if a > 0:
        g = eo(t, E['diff'], .6)
        for y0, k, n in ((-10.3, .75, 'less'), (-5.9, 1.9, 'more')): z = float(sz(y0, 0, S)) - .35; q = p.S([y0, y0], [z, z - k * g]); p.arrow(q[0], q[1], RED if n == 'more' else NAVY, 20, a); p.tag(n, p.S(y0 + (.4 if n == 'less' else .2), z - k - .75)[0], a, E['diff'] + .2)
    a = fade(t, E['crk'], E['heal'] + .1)
    if a > 0:
        x0, y0, th = -.95, -8.2, math.atan(slope(-8.2, S)); u = eo(t, E['crk'], .9)
        for pts in (((-.9, .2), (-.45, .9), (-.75, 1.5), (-.2, 2.3), (-.45, 2.9), (.1, 3.7)), ((1.3, 1.9), (1.05, 2.6), (1.45, 3.3), (1.2, 4.1), (1.6, 5.2))):
            Y = np.array([q for q, _ in pts]); Z = np.array([q for _, q in pts]); w = np.linspace(0, len(Y) - 1, 30); w = w[:max(2, int(30 * u))]; Y, Z = np.interp(w, range(len(pts)), Y), np.interp(w, range(len(pts)), Z); p.line(p.S(y0 + Y * math.cos(th) - Z * math.sin(th), float(sz(y0, 0, S)) + Y * math.sin(th) + Z * math.cos(th), x0), RED, 7, a, None, 4)
        p.tag('crk', p.S(-8.6, 6.6, x0)[0], fade(t, E['crk'] + .3, E['heal'] + .1), E['crk'] + .3)
    a = fade(t, E['grout'] + .3, E['sens'] - .1); r = (RE + RO) / 2; p.label('gro', (.16, r * math.sin(2.2), ZC - r * math.cos(2.2)), p.S(7.0, -5.6)[0], a, E['grout'] + .3)
    a = fade(t, E['sens'] + .2, E['end'] + .2)
    if a > 0:
        for i, (x, y, z) in enumerate(PTS):
            q = p.px([(x + .1, y, z)])[0]; u = (t * .9 + i * .21) % 1
            for v in (u, (u + .5) % 1): c = p.c; c.new_path(); c.arc(q[0], q[1], 12 + 52 * v, 0, 6.2832); c.set_source_rgba(*BLUE, a * (1 - v) * .9); c.set_line_width(5); c.stroke()
        p.tag('sen', p.S(-.2, 5.2, -1.)[0], a, E['sens'] + .2)
