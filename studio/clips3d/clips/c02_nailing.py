"""What holds up a vertical cut? Soil nailing."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '02_soil_nailing'; SEED = 2; FLOOR = -8.2
YL, YH, W, ZB, H = -13., 10., 14., -13.6, 8.; NZ = [-1., -3., -5., -7.]; AN, LN = math.radians(15), 7.2; ND = (0, -math.cos(AN), -math.sin(AN)); XN = [.05] + [-1.1 - 2.2 * k for k in range(6)]; TS = math.tan(math.radians(60)); YT = -H / TS
rk = lambda y: -11.0 + .30 * np.sin(np.asarray(y) * .8 + 2) + .14 * np.sin(np.asarray(y) * 2.1)
LABELS = dict(lift=('1 to 2 m', ''), wedge=('Sliding wedge', 'red'), hole=('Drilled hole', ''), bar_=('Steel bar', 'navy'), grout=('Grout', 'or'), mesh=('Steel mesh', 'navy'), shot=('Sprayed concrete', ''), plate=('Plate and nut', 'or'), stable=('Stable ground', 'gr'), drain=('Drain', 'blue'), pull=('Tension', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 40, 21); s.shot('B', (0, -1.2, -.5), 14.2, 25, 12); s.shot('C', (0, -2.6, -3.0), 17.8, 15, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (-H if y > 0 else 0, ZB)], 34, 1010)
    t = s.say("This wall is a vertical cut in soil. | So what is holding it up?", .5); s.head('', 'What holds up<br>a vertical cut?', 0, t + .2)
    c = s.move('C', t + .2, 1.15); s.head('Without support', 'It slides', c - .2); t = s.say("Take the support away, | and a wedge of soil slides out.", c - .25); s.ev(off=s.cut(0) + .15, slide=s.cut(1) + .15); s.heads[-1][3] = t + .75
    t += .75; s.ev(rew=t); c = s.move('B', t, 1.2); s.head('Top down', 'One step at a time', c - .3); t = s.say("So the wall is never cut all at once. | It's built from the top down, | one step at a time.", c - .75); s.ev(dig=s.cut(1) - .1); s.heads[-1][3] = t + .2
    s.head('Step 1', 'Nail', t + .3); t = s.say("First, drill a hole, | slide in a steel bar, | and fill the hole with grout. | That's a soil nail.", t + .4); s.ev(hole=s.cut(0) + .35, bar=s.cut(1) + .05, grout=s.cut(2) + .1, row=s.cut(3)); s.heads[-1][3] = t + .25
    s.head('Step 2', 'Spray', t + .35); t = s.say("Then steel mesh, | sprayed concrete, | and a plate on every nail.", t + .45); s.ev(mesh=s.cut(0) + .2, shot=s.cut(1), plate=s.cut(2) + .1); s.heads[-1][3] = t + .3
    c = s.move('C', t + .3, 1.1); s.head('Step 3', 'Repeat', c - .4); t = s.say("Now dig the next step, and repeat, | all the way to the bottom.", c - .65); s.ev(rep=c - .45); s.ev(repd=max(t + .2, s.E['rep'] + 3.7)); s.heads[-1][3] = s.E['repd'] + .1
    s.head('How it works', 'Stitched together', s.E['repd'] + .2); t = s.say("The nails reach past the wedge | and stitch it to the stable ground behind.", s.E['repd'] + .2); s.ev(wedge=s.cut(0) + .3, stable=s.cut(1) + .4); s.heads[-1][3] = t + .3
    s.head('The trick', 'Nobody pulls them tight', t + .4); t = s.say("Unlike anchors, | nobody pulls them tight. | They start working | when the soil moves a little.", t + .45); s.ev(move=s.cut(2) + .2, pull=s.cut(3)); s.heads[-1][3] = t + .3
    s.head('Behind the face', 'Drains', t + .4); t = s.say("And drains behind the face | let the water out.", t + .5); s.ev(drain=s.cut(0) + .2, out=s.cut(1)); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.3); s.ev(end=c - .9); s.head('', 'Dig. Nail. Spray.<br>Repeat.', c - .35); t = s.say("Dig, nail, spray. | Repeat to the bottom.", c - .3, False); s.end = t + 1.7
    s.sound('rumble', s.E['slide'], 1.6, .26); s.sound('drill', s.E['hole'], 1.3, -38); s.sound('water', s.E['shot'], 1.3, -41); s.sound('drill', s.E['rep'] + .6, 2.8, -42); s.sound('water', s.E['out'], 2.2, -43)
    for k in ('bar', 'mesh', 'plate', 'stable', 'pull', 'drain'): s.sound('pop', s.E[k], 620, -30)


def done(t): return t < E['rew'] - 5 or t > E['repd']
def lift(t):
    """Depth of the cut."""
    if t < E['rew'] + 1.: return H * (1 - ez(t, E['rew'], .95))
    d = 2. * ez(t, E['dig'] + .1, 1.9)
    for i in range(3): d += 2. * ez(t, E['rep'] + 1.2 * i, .55)
    return d
def stage(t, i):
    """Hole, bar, grout, mesh, concrete, plate of row i (0..1 each)."""
    if t < E['rew'] + .5: k = 1 - ez(t, E['off'] + .06 * (3 - i), .5); return (k,) * 6
    if i == 0: return eo(t, E['hole'], 1.25), eo(t, E['bar'], .9), ez(t, E['grout'], 1.1), ez(t, E['mesh'], .7), ez(t, E['shot'], 1.35), pop(t, E['plate'], .4)
    a = E['rep'] + 1.2 * (i - 1) + .42; return eo(t, a, .3), eo(t, a + .10, .3), ez(t, a + .2, .35), ez(t, a + .36, .2), ez(t, a + .42, .34), pop(t, a + .66, .3)
def slip(t):
    """Slide of the wedge along its base, metres."""
    if t < E['rew'] + 1: return 2.3 * ei(t, E['slide'], 1.0) * (1 - ez(t, E['rew'], .7))
    return .16 * ez(t, E['move'], .8) * (1 - ez(t, E['end'], .3))
def nailp(z, s): return np.array([0, .12, z + .03]) + np.array(ND) * s


def build():
    global sec, wed, ys, wy, rows, car, road, rig, exc, wk, tr, gst, cars, tra, dr
    ys = np.unique(np.round(np.concatenate([np.arange(YL, -.3, .4), [-.2, -.004, 0.], np.arange(.4, YH, .5), [YH, YT]]), 3)); n = len(ys); mt = [C['topsoil'], C['soil'], C['soil2'], C['rock']]
    sec = Sec('ground', ys, crv(np.zeros(n)), mt, [C['grass'], C['soil2'], C['pav'], C['soil']], topm, W=W, amp=.08, seed=6, flat=lambda y: np.where(y < -.3, np.clip((-6.5 - y) / 1.5, 0, 1), .35))
    wy = np.linspace(YT, -.004, 24); wed = Sec('wedge', wy, [0 * wy, 0 * wy - .001, -(wy - YT) * TS], [C['soil'], C['soil']], [C['pav'], C['soil']], None, W=W, amp=0., seed=6)
    rockface('rf', YL, YH, rk, ZB, C['rock'], amp=.26)
    house('house', 5.4, 4.8, 3.6, 'cream', 'slate').location = (-3.9, -9.8, -.02); tower('blk', 4.8, 4.2, 4.6, 'sage', 2, 2, 2).location = (-10.6, -9.9, -.02)
    for x, y, k, s_ in ((-7.3, -11.6, 'f', .62), (-13.2, -7.0, 't', .8), (-.9, -12.0, 's', .7), (-.8, -6.9, 't', .6), (-7.4, -7.1, 's', .7)): plant(k, x, y, 0, s_)
    b = B()
    for zz in (.5, .95): b.box((-W / 2, -.55, zz), (W, .06, .09), C['rail'])
    for x in np.arange(-.3, -W, -1.9): b.box((x, -.55, .48), (.08, .08, .96), C['rail'])
    rail = b.build('rail'); rail.parent = wed.o; car = toycar('car', '#e8452f'); car.parent = wed.o; car.location = (-4.4, -2.5, .03); lp = lamp(-8.6, -1.2, 0, -1); lp.parent = wed.o; rows = []
    for i, z in enumerate(NZ):
        zt, zb = -2. * i, -2. * i - 2; r = dict(z=z, hole=flatstrip('hole', .46, 'hole', .03), grout=flatstrip('grout', .46, 'grout', .05), bar=rod('nbar', .075, C['steel'])); b = B()
        for q in np.arange(zt - .15, zb, -.36): b.box((-W / 2, 0, q), (W - .1, .035, .04), C['steel'])
        for x in np.arange(-.12, -W, -.36): b.box((x, 0, (zt + zb) / 2), (.04, .035, 2.), C['steel'])
        r['mesh'] = b.build('mesh'); r['mesh'].location = (0, .05, 0); r['shot'] = B().box((-W / 2, .13, (zt + zb) / 2), (W, .24, 2.), C['conc']).build('shot'); r['shot'].location = (.045, 0, 0); r['heads'] = []; r['weep'] = B().cyl((0, .02, 0), (0, .55, -.06), .075, C['blue'], 12)
        for j, x in enumerate(XN): b = B(); b.box((0, .29, 0), (.56, .07, .56), C['steel']); b.cyl((0, .30, 0), (0, .50, 0), .13, C['grout'], 6); h = b.build('head', None, .012); h.location = (x if j else .10, 0, z); r['heads'].append(h)
        b = B(); [b.cyl((x, .1, 0), (x, .62, -.07), .085, C['blue'], 12) for x in np.arange(-2.2, -W, -2.2)]; r['weep'] = b.build('weep'); r['weep'].location = (0, 0, zb + .42); rows.append(r)
    road = B().box((-W / 2, 5., 0), (W - .02, 6.6, .10), C['asph']).box((-W / 2, 1.15, .03), (W - .02, 1.1, .16), C['pav'])
    for k in range(5): road.box((-1.4 - 2.9 * k, 5., .055), (1.5, .16, .02), C['line'])
    road = road.build('road'); road.location = (.012, 0, -H + .05); cars = toycar('carb', '#2f7fc4'); tra = toycar('carc', '#f7f7f4', True); dr = B().box((0, -.13, -.5), (.05, .20, 1.), C['blue']).build('drainstrip'); dr.scale.z = 1; rig = AnchorRig(); exc = Excavator('exc', M['yellow']); wk = [worker(f'wk{k}', k) for k in range(3)]
    gst = stones(40, YL + .4, YH - .4, -10.4, -.9, lambda y, z: z > float(rk(y)) + .6 and not any(abs((z - q) - (y - .1) * math.tan(AN)) < .62 and -LN - .4 < y < .5 for q in NZ) and abs(y) > .55 and (y > 0) == (z < -H - .4 or y > 0))


def crv(top): g = np.where(ys < -5.6, .42, 0); return [top, top - g, np.full(len(ys), -8.6) + .25 * np.sin(ys * .9), rk(ys), np.full(len(ys), ZB)]
def topm(x, y): return np.where(y > -.21, 1, np.where(y > -5.6, 2, 0))


def pose(t):
    D, sl = lift(t), slip(t); bare = t < E['rew'] + 1.; on = sl > .001; fin = max(1 - ez(t, E['off'], .5), ez(t, E['end'], .5))
    k = (round(D, 4), on)
    if k != getattr(sec, 'key', None):
        sec.key = k; T = np.where(ys >= 0, -D, 0.)
        if on: T = np.where((ys > YT) & (ys < 0), -(ys - YT) * TS, T)
        dz = np.broadcast_to(np.where(ys >= 0, -D, np.where(on & (ys > YT), -(ys - YT) * TS, 0.)), sec.X.shape); c0 = crv(np.zeros(len(ys))); c0[0] = np.zeros(len(ys)); T0 = np.where(ys < 0, 0., T); cv = [c0[0]] + [np.minimum(c, T) for c in c0[1:]]; sec.nz0 = getattr(sec, 'nz0', sec.nz); sec.nz = sec.nz0 * (1. if D > .05 else 0.) if False else sec.nz0; sec.set(cv, dz=dz, topm=(lambda x, y: np.where(on & (y > YT) & (y < -.003), 3, topm(x, y))))
    vis(wed.o, on); wed.o.location = (-.014 if bare else .006, sl * .5, -sl * .866)
    for o in wed.o.children: o.hide_render = False
    for i, r in enumerate(rows):
        a = stage(t, i); p0 = nailp(r['z'], 0); p1 = nailp(r['z'], LN); dy = np.array([0, sl * .5, -sl * .866]) * (0 if bare else 1)
        strip(r['hole'], p0 + (.012, 0, 0), p1 + (.012, 0, 0), a[0], a[0] > .01); strip(r['grout'], p1 + (.02, 0, 0), p0 + (.02, 0, 0), a[2], a[2] > .01); bar(r['bar'], p0 + dy + np.array(ND) * -.30 + (.06, 0, 0), p0 + np.array(ND) * LN * .985 * a[1] + (.06, 0, 0), a[1] > .02)
        vis(r['mesh'], a[3] > .02 and a[4] < .999); r['mesh'].scale = (max(.01, a[3]), 1, 1); vis(r['shot'], a[4] > .004); r['shot'].scale = (max(.004, a[4]), 1, 1)
        for j, h in enumerate(r['heads']): s_ = a[5] if t < E['rew'] + 1 or i else pop(t, E['plate'] + .07 * j, .35); kit.grow(h, s_)
        vis(r['weep'], a[4] > .98 and i in (1, 3))
    dq = 1 - ez(t, E['off'], .5) if t < E['rew'] else ez(t, E['drain'], .8); vis(dr, dq > .01); dr.scale.z = max(.01, 7.6 * dq); dr.location = (.03, 0, -.25); vis(road, fin > .02); road.location.z = -H + .05 - .5 * (1 - fin); u = max(0, t - E['end'])
    vis(cars, fin > .3); vis(tra, fin > .3); cars.location = (-3.0 - 1.3 * min(t, 6) if t < 9 else -10.5 + 5.5 * eo(u, .2, 3.5), 6.6 if t < 9 else 3.4, -H + .10); cars.rotation_euler.z = math.pi if t < 9 else 0; tra.location = (-11.2, 3.4 if t < 9 else 6.6, -H + .10); tra.rotation_euler.z = 0 if t < 9 else math.pi; kit.grow(cars, min(1, fin * 1.2)); kit.grow(tra, min(1, fin * 1.2))
    w1, w2 = (E['dig'] - .35, E['hole'] - .22), (E['rep'] - .2, E['repd'] - .15); k1, k2 = inout(t, *w1), inout(t, *w2); floor = -D
    if k1 + k2 > .02: w = k1 > k2; digging(exc, -5.2, 4.7, floor + .02, -1.25 + (0 if w else .2), (t - E['dig']) * .55 if w else (t - E['rep']) * .85, 1, max(k1, k2))
    else: show(exc.root, False)
    kr = inout(t, E['hole'] - .22, E['mesh'] + .1); rg = kr > .02; rig.pose(-1.12, 3.95, floor + .02, -math.pi / 2, AN); machine(rig.root, kr)
    P = [(-3.6, 2.3, .4), (-2.2, 5.2, 2.6), (-8.4, 2.4, 1.2)]
    for i, o in enumerate(wk): kit.grow(o, max(inout(t, E['mesh'] - .1 + .1 * i, E['rep'] - .05) if i < 2 else 0, inout(t, E['hole'] - .2, E['mesh'] + (.1 if i > 1 else 9)) * (t < E['mesh'] + .2) if i > 0 else 0)); x, y, a = P[i]; o.location = (x if not (E['shot'] < t < E['rep'] and i == 0) else -1.0 - 9 * ez(t, E['shot'], 1.35), y, floor + .02); o.rotation_euler.z = -math.pi / 2 + a * .4
    for o, y, z in gst: vis(o, not (y > 0 and z > -D - .35) and not (on and y > YT and y < 0 and z > -(y - YT) * TS - .3))


def nl(p, i, a, b, dy=(0, 0), n=2): z = NZ[i]; u = np.linspace(a, b, n); P = np.array([nailp(z, q) for q in u]); return p.S(P[:, 1] + dy[0], P[:, 2] + dy[1], .18)
def cross_s(z): """Length along a nail where it leaves the wedge."""; y0, z0 = .12, z + .03; return (y0 + (z0 + H) / TS) / (math.cos(AN) + math.sin(AN) / TS)


def overlay(p):
    t = p.t; sl = slip(t); dy = (sl * .5, -sl * .866)
    a = fade(t, E['slide'] - .25, E['rew'] + .1, .3, .2)                    # the wedge that wants to go
    if a > 0: p.poly(p.S([YT + dy[0], dy[0], dy[0], 0], [dy[1], dy[1], -H, -H]), RED, .26, None, 5, a); p.glow(p.S([YT, 0], [0, -H]), RED, 8, a); q = p.S(np.array([-2.6, -1.35]) + dy[0], np.array([-2.0, -4.2]) + dy[1]); p.arrow(q[0], q[1], RED, 17, a); p.tag('wedge', p.S(-7.2, -4.6)[0], a, E['slide'] - .2)
    a = fade(t, E['dig'] + 1.5, E['hole'] + .1)                             # height of one step
    if a > 0: q = p.S(-.75, [-.05, -2.]); p.line(q, NAVY, 6, a, None, 4); [p.line([(x - 22, y), (x + 22, y)], NAVY, 6, a, None, 4) for x, y in q]; p.tag('lift', (q[0][0] - 190, q.mean(0)[1]), a, E['dig'] + 1.5)
    off = E['mesh'] + .05
    p.label('hole', nailp(-1, 5.9) + (.2, 0, 0), p.S(-8.0, -.75)[0], fade(t, E['hole'] + .5, off), E['hole'] + .5); p.label('bar_', nailp(-1, 3.9) + (.2, 0, 0), p.S(-3.4, -4.6)[0], fade(t, E['bar'] + .3, off), E['bar'] + .3); p.label('grout', nailp(-1, 5.4) + (.2, 0, -.16), p.S(-6.7, -4.6)[0], fade(t, E['grout'] + .4, off), E['grout'] + .4)
    a = fade(t, E['row'], off, .3, .3); p.glow(nl(p, 0, 0, LN), OR, 10, a * (.55 + .25 * math.sin(t * 7)))
    if E['shot'] < t < E['shot'] + 1.45: x = -1.0 - 9 * ez(t, E['shot'], 1.35); p.dust(t - .5, [(x, .35, -1 + k) for k in (-.55, -.2, .2, .55)], 1.4, .1, int(t * 15), 24, (.78, .77, .74)); q = p.px([(x, 2.0, -.75), (x, .35, -1.0)]); [p.line([q[0], q[1] + (0, d)], (.72, .71, .68), 7, .5, None, 0) for d in (-34, -12, 12, 34)]
    off = E['rep'] - .3
    p.label('mesh', (-7.7, .1, -.9), p.S(5.2, 3.2)[0], fade(t, E['mesh'] + .15, E['shot'] + 1.1), E['mesh'] + .15); p.label('shot', (-.02, .3, -1.7), p.S(-5.4, -4.4)[0], fade(t, E['shot'] + .3, off), E['shot'] + .3); p.label('plate', (-1.1, .45, -1.0), p.S(5.0, -3.8)[0], fade(t, E['plate'] + .2, off), E['plate'] + .2)
    a = fade(t, E['wedge'], E['drain'] - .2, .4, .3)                        # how it works
    if a > 0:
        u = eo(t, E['wedge'], .8); q = p.S(np.array([0, YT * u]), np.array([-H, -H + H * u])); p.poly(p.S([YT + dy[0], dy[0], dy[0], 0], [dy[1], dy[1], -H, -H]), RED, .22, None, 5, a * u); p.line(q, RED, 8, a, (20, 14), 4); p.tag('wedge', p.S(3.6, .2)[0], fade(t, E['wedge'] + .4, E['move'] - .2), E['wedge'] + .4)
        for i, z in enumerate(NZ):
            s_ = cross_s(z); g = eo(t, E['stable'] + .1 * i, .7) * a; p.glow(nl(p, i, s_ + .15, s_ + .15 + (LN - s_ - .15) * min(1, g + .001)), GR, 9, g * fade(t, E['stable'], E['pull'] + .1, .2, .4))
        p.tag('stable', p.S(-9.6, -3.8)[0], fade(t, E['stable'] + .3, E['drain'] - .2), E['stable'] + .3)
        g = fade(t, E['pull'], E['drain'] - .2, .35, .3)
        for i, z in enumerate(NZ):
            s_ = cross_s(z); L_ = min(LN - s_, 3.6) * eo(t, E['pull'] + .08 * i, .6); r_ = min(s_ - .25, 3.0) * eo(t, E['pull'] + .08 * i, .6); q = nl(p, i, s_ + .35, s_ + .35 + L_); p.arrow(q[0], q[1], GR, 13, g)
            if r_ > .8: q = nl(p, i, s_ - .25, s_ - .25 - r_, dy); p.arrow(q[0], q[1], RED, 13, g)
        p.tag('pull', p.S(3.4, -2.9)[0], g, E['pull'] + .2)
    a = fade(t, E['move'], E['pull'] + .5, .25, .3); q = p.S(np.array([-2.9, -2.1]), np.array([.55, -.85])); p.arrow(q[0], q[1], RED, 15, a)
    a = fade(t, E['drain'], E['end'] + .3, .4, .3)                          # water
    if a > 0:
        for i, z in enumerate((-1.9, -4.0, -6.0, -7.4)): y = np.linspace(-10.5, -.2, 16); p.flow(p.S(y, z + .055 * -(y + .2) + .12 * np.sin(y * 1.3 + i)), 9, .20, 6.5, BLUE, a)
        b = a * fade(t, E['out'] - .2, 1e9); [p.flow(np.vstack([p.S(-.13, [z + 1.7, z]), p.S([.5, .9, 1.05, 1.1], [z - .06, z - .25, z - .8, max(-H, z - 1.6)])]), 6, .55, 7, BLUE, b) for z in (-3.58, -7.58)]
        p.label('drain', (.12, -.13, -2.6), p.S(3.6, -1.2)[0], a, E['drain'])
    for i in range(3): p.dust(E['rep'] + 1.2 * i + .15, [(-1.5 - 2.2 * k, 1.5 + (k % 3) * 1.5, -2. - 2 * i) for k in range(6)], 1.0, 1.0, i, 34)
    p.dust(E['slide'] + .35, [(-.2 - 1.8 * k, .8 + .3 * (k % 2), -H + .2) for k in range(8)], 1.5, 1.4, 4, 50)
