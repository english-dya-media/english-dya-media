"""Digging on the Moon: sharp grains, loose on top but very dense below, one sixth of the weight, counter-rotating drums, a blanket of soil over the station."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['m1'] = flat('c_m1', '#cfcdc8', .98, .10, 1.2, 0, .45, 6.); C['m2'] = flat('c_m2', '#a5a4a2', .98, .12, .9, 0, .4, 4.); C['m3'] = flat('c_m3', '#74777e', .95, .14, .5, 0, .3, 2.); C['topsoil'] = C['m1']; C['mst'] = flat('c_mst', '#8b8a88', .95, .12, 1.4); C['gold'] = flat('c_gold', '#d9a23a', .3, 0, 1, .5); C['sea'] = flat('c_sea', '#3f86c6', .6); C['land'] = flat('c_land', '#6fa35a', .8)
else: from ov import *
FILE = '129_digging_on_the_moon'; SEED = 129; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.4, -5.8; HY, HZ, HR, HO = 4.6, 1.55, 1.72, 1.86; YD = -5.6
CR = [(-6.2, -7.6, 1.7, .55), (-9.4, .4, 2.1, .60), (-5.2, 8.6, 1.4, .42), (-3.2, -1.6, .8, .24), (-7.6, 3.6, .7, .22), (-10.6, -4.4, 1.0, .3)]
LABELS = dict(earth=('On Earth', ''), moon=('On the Moon', 'red'), loose=('Loose', ''), dense=('Extremely dense', 'navy'), stuck=('The drill is stuck', 'red'), six=('Only 1/6 of the weight', 'or'), lift=('It lifts itself', 'red'), drum=('Two drums', 'navy'), zero=('The forces cancel out', 'gr'), rad=('Radiation, small meteorites', 'red'), blan=('2 to 3 m of soil', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .2, 20.4), (-5.4, -.2, 9.4), top=[(-10, 4, 8.6)], cy=1080)
    s.shot('F', (.6, 0., -.2), 11.6, -14, 6) if False else None
    t = hook(s, "One day, someone will dig a foundation on the Moon. | The ground up there looks like harmless dust. | But it's full of surprises.", 'Digging<br>on the Moon')
    t = beat(s, t, 'Surprise one', 'Sharp as glass', "There's no wind and no rain up there, so nothing ever rounds the grains. | The dust is full of tiny, sharp splinters. | They wear out seals and gloves.", 'B', earth=(0, 1.2), moon=(1, 0)); t = max(t, s.E['moon'] + 4.4)
    t = beat(s, t, 'Surprise two', 'Suddenly hard', "On top, it's loose. | But just half a meter down, it's packed extremely tight. | The Apollo astronauts even got a drill stuck in it.", 'C', loose=(0, 0), dense=(1, .3), stuck=(2, 1.0)); t = max(t, s.E['stuck'] + 2.4)
    t = beat(s, t, 'Surprise three', 'Too light to dig', "And everything weighs only a sixth. | So when an excavator pushes its bucket into the ground, | it lifts itself up.", 'B', six=(0, .3), press=(1, .6), lift=(2, 0)); t = max(t, s.E['lift'] + 2.4)
    t = beat(s, t, 'The trick', 'Two drums', "So a digger for the Moon has a drum at each end. | They turn against each other, | and their forces cancel out.", drum=(0, .4), zero=(2, 0)); t = max(t, s.E['zero'] + 2.4)
    t = beat(s, t, 'What for?', 'A blanket of soil', "And what's it for? A blanket for the Moon station. | Two or three meters of soil keep out radiation and small meteorites.", blan=(0, 1.6), rad=(1, .8)); t = max(t, s.E['rad'] + 3.4)
    close(s, t, "To live on the Moon, you need rockets. | And someone who understands soil.", 'The Moon needs<br>soil engineers')
    pops(s, 'earth moon loose dense stuck six lift drum zero blan rad'); s.sound('drill', s.E['dense'], 2.2, .28); s.sound('rumble', s.E['stuck'], .8, .40); s.sound('rumble', s.E['press'], 1.6, .30); s.sound('drill', s.E['drum'], 4.6, .16); s.sound('rumble', s.E['blan'], 2.4, .28)


def astronaut(name):
    w = C['white']; b = B(); b.box((0, 0, .92), (.42, .50, .62), w).ball((0, 0, 1.46), .27, w, 20, 14).box((-.33, 0, 1.0), (.28, .48, .74), w).box((.20, 0, 1.0), (.06, .26, .16), C['slate']); b.ball((.10, 0, 1.47), .215, C['gold'], 18, 12)
    for s_ in (-1, 1): b.cyl((0, s_ * .14, 0), (0, s_ * .14, .64), .125, w, 12).box((.06, s_ * .14, .06), (.34, .20, .12), C['slate']).cyl((0, s_ * .28, 1.14), (.30, s_ * .30, .86), .085, w, 10).ball((.34, s_ * .30, .84), .09, C['slate'], 10, 6)
    return b.build(name, None, .02)
def blk(): return 1. if HK(.5) else (Z('blan-.2', 3.2) if ON('blan-.2') else 0.)
def mound(y): y = np.asarray(y, float); u = np.clip((np.abs(y - HY) - 1.0) / 3.5, 0, 1); return 4.75 * (1 - u * u * (3 - 2 * u))


def build():
    global G, hb, hs, ast, dr, ex, rob, dm, wh, rg, ea, fl
    ys = np.unique(np.concatenate([grid(YL, YH, step=.30), HY + cosy(-HR, HR, 41)])); G = Ground(ys, W, [lambda y: -.55 + .06 * np.sin(y * .9), lambda y: -4.0 + .22 * np.sin(y * .5)], ['m1', 'm2', 'm3'], ZB, surf=0., skin=0., tops=['m1'], topm=None, xs=np.unique(np.concatenate([np.arange(0, 12.4, .35), [12.4]])))
    X, Y = G.X, G.Y; dz = np.zeros(X.shape)
    for cx, cy, r, d in CR: q = np.hypot(X - cx, Y - cy) / r; dz += np.where(q < 1, -d * (1 - q ** 2) + .22 * d * 4 * q ** 6, .22 * d * 4 * np.exp(-((q - 1) / .28) ** 1.0 * 1.0) * (q >= 1))
    G.crz = dz * np.clip(-X / .8, 0, 1); G.stones(26, lambda y, z: z > -.8 or abs(y - YD) < .8, (.14, .42), z1=-.9, mat=C['mst'])
    hb = bore('hb', HR, 8.6, 'white', 56, face='sky', r1=HO); hs = bore('hs', HO, 8.6, 'white', 56); [setattr(o, 'location', (.014, HY, HZ)) for o in (hb, hs)]; b = B(); b.box((-4.3, 0, -HR * .62), (8.5, 2 * HR * .78, .10), C['conc2']); [b.box((-1.6 - 2.2 * i, HR * .55, -HR * .62 + .55), (1.2, .5, .9), C['blue']).box((-1.6 - 2.2 * i, HR * .53, -HR * .62 + 1.25), (.8, .08, .5), M['glass']) for i in range(3)]; b.box((-2.2, -HR * .5, -HR * .62 + .45), (1.8, .6, .10), C['white']); fl = b.build('fl'); fl.location = (0, HY, HZ); ast = [astronaut(f'as{i}') for i in range(3)]; dr = B().cyl((0, 0, 0), (0, 0, 3.4), .07, M['steel'], 14).box((0, 0, 3.5), (.34, .34, .42), C['red']).cyl((0, -.42, 3.45), (0, .42, 3.45), .05, C['black'], 8).build('dr'); ex = Excavator('ex', M['yellow'])
    rob = empty('rob'); b = B(); b.box((0, 0, .78), (1.1, 1.9, .34), C['white']).box((0, 0, 1.05), (.9, 1.3, .22), C['gold']).box((0, 0, 1.75), (.9, .06, .9), C['navy']).cyl((0, 0, 1.1), (0, 0, 1.4), .04, C['steel'], 8); [b.box((s_ * .30, q * 1.35, .78), (.12, 1.2, .14), C['slate']) for s_ in (-1, 1) for q in (-1, 1)]; b.build('rb', rob, .03); wh = []
    for sx in (-1, 1):
        for q in (-1, 1): o = B().cyl((-.13, 0, 0), (.13, 0, 0), .42, C['slate'], 22); [o.box((0, .42 * math.cos(v), .42 * math.sin(v)), (.26, .07, .07), C['steel']) for v in np.linspace(0, 2 * math.pi, 10)[:-1]]; o = o.build(f'wh{sx}{q}', rob); o.location = (sx * .72, q * .62, .42); wh.append(o)
    dm = []
    for q in (-1, 1): o = B().cyl((-.62, 0, 0), (.62, 0, 0), .52, C['red'], 28); [o.box((x, .56 * math.cos(v), .56 * math.sin(v)), (.30, .20, .20), C['yellow']) for x in (-.4, 0, .4) for v in np.linspace(0, 2 * math.pi, 7)[:-1] + x * 1.2]; o = o.build(f'dm{q}', rob, .015); o.location = (0, q * 1.98, .40); dm.append(o)
    ea = B().ball((0, 0, 0), 1.05, C['sea'], 32, 20); r = np.random.default_rng(5); [ea.ball(tuple(np.array(v) / np.linalg.norm(v) * .74), .40, C[c], 14, 8) for v, c in (((1, .2, .5), 'land'), ((1, -.5, -.1), 'land'), ((1, .7, -.4), 'land'), ((.8, -.2, 1.), 'white'), ((.9, .1, -1.), 'white'), ((1, .75, .35), 'white'))]; ea = ea.build('ea'); ea.location = (-11.6, -3.6, 9.4) if False else (-11.8, -6.6, 8.2)


def arm(k, zt, th):
    """Excavator at (-1.7, -4.4) looking to +y, pitched up by th about its rear; the boom is turned until the bucket pin is at height zt."""
    L_ = 2.4 * k; ex.pose(-1.7, -4.4 - L_ + L_ * math.cos(th), L_ * math.sin(th), math.pi / 2, 0., .1, 1.15, .55, False); ex.root.rotation_euler = (0, -th, math.pi / 2); machine(ex.root, k); b0, b1 = -.5, 1.2
    if k < .5: ex.boom.rotation_euler.y = -.2; return
    for _ in range(16):
        b = (b0 + b1) / 2; ex.boom.rotation_euler.y = b; bpy.context.view_layer.update(); z = ex.bucket.matrix_world.translation.z
        if z > zt: b0 = b
        else: b1 = b
def pose(t):
    k = blk(); y = G.y_; T = mound(y) * k; gt, gb = circgap(y, (HY, HZ, HR)); c_ = gt <= gb; on = T > gb + .02
    top = np.where(c_, T, np.maximum(T, 0)); inside = ~c_
    if k > .01: g1 = np.where(inside, np.minimum(gt, np.maximum(T, gb)), HZ); g2 = np.where(inside, gb, HZ); G.cut(T, gap=(g1, np.minimum(g2, g1)), dz=G.crz * (1 - np.clip(mound(G.Y) / 2., 0, 1) * k), key=round(k, 3))
    else: G.cut(None, gap=(np.full(len(y), -9.), np.full(len(y), -9.)), dz=G.crz, key=0)
    vis(hs, True); q = 1. if HK() else 0.; put(ast[2], -1.6, HY - .3, HZ - HR * .62 + .05, .3, 1.05)
    s_ = ON('loose-.8') and not ON('six-.9') and not HK(); d = 2.9 * Z('dense-.3', 2.6) if ON('dense-.3') else 0.; st_ = ON('stuck-.1'); wob = .05 * math.sin(t * 22) * (1 if st_ and t - T_('stuck') < 2.6 else 0) if s_ else 0.; vis(dr, s_ or HK(.5)); dr.location = (-.0 + .02, YD, -.05 - d + wob if s_ else -2.6); dr.rotation_euler.z = -(min(t, T_('stuck')) * 9 if s_ and d > .02 else 0.); hz = -d + 3.45; put(ast[0], -.62 if s_ else -1.6, YD + .55 if s_ else YD + .7, max(-.02, 0.), -2.3 if s_ else -1.2, 1.12); put(ast[1], -1.9, YD - 1.5, 0, .6, 1.08 if s_ or HK(.5) else 0.)
    e = IO('six-.5', 'drum-.7', .4, .35) if ON('six-.5') and not HK() else 0.; pr = Z('press', 1.4) if ON('press') else 0.; li = Z('lift-.3', 1.0) if ON('lift-.3') else 0.; j = li * (1 + .06 * math.sin(t * 5))
    if e > .01:
        arm(.78 * e, mix(1.75, .62, pr), math.radians(15) * j)
    else: grow(ex.root, 0.)
    r_ = IO('drum-.4', 'end+9', .4, .4) if ON('drum-.4') and not HK() else (1. if HK(.5) else 0.); vis(rob, r_ > .02); yr = -2.6 if not HK() else -1.6; rob.location = (-1.5, yr, -.10 if r_ else 0.); rob.scale = (max(1.12 * r_, .004),) * 3; [vis(c, r_ > .02) for c in rob.children]; w = t * 5.
    for o, q_ in zip(dm, (-1, 1)): o.rotation_euler.x = q_ * w
    for o in wh: o.rotation_euler.x = .1 * math.sin(t)


def splinter(r, R):
    """Sharp grain with 5 to 7 corners."""
    n = int(r.integers(5, 8)); a = np.sort(r.uniform(0, 2 * math.pi, n)); q = R * r.uniform(.42, 1.15, n); return np.stack([np.cos(a) * q, np.sin(a) * q], -1)
def overlay(p):
    t = p.t; X = .10; f = FD('earth-.4', 'loose-1.0') if ON('earth-.4') else 0.
    if f > 0:
        for j, (n, c, on) in enumerate((('earth', (300., 960.), 'earth-.2'), ('moon', (780., 960.), 'moon-.4'))):
            g = min(f, Z(on, .5)) if ON(on) else 0.
            if g <= 0: continue
            R = 212.; c = np.array(c); lens(p, c[0], c[1], R, g, (.90, .93, .96)); cc = p.c; cc.save(); cc.new_path(); cc.arc(c[0], c[1], R - 6, 0, 6.2832); cc.clip(); r = np.random.default_rng(4 + j); s_ = 76.
            for a in range(-4, 5):
                for b in range(-4, 5):
                    q = c + (b * s_ + (a % 2) * s_ / 2, a * s_ * .87) + r.uniform(-5, 5, 2)
                    if np.linalg.norm(q - c) > R + 40: r.uniform(0, 1, 3); continue
                    if j == 0: p.dot(q, 35, (.60, .48, .27), g); p.dot(q, 31.5, (.90, .75, .47), g)
                    else: P = q + splinter(r, 45.); v = float(r.uniform(.50, .74)); p.poly(P, (v, v, v + .02), 1., (.25, .27, .31), 4, g)
            cc.restore(); p.tag(n, c + (0, R + 36), g, T_(on) + .2)
    p.tg('loose', (YD + 2.6, -.27), 'loose', 'six-1.0'); p.tg('dense', (YD + 2.4, -2.1), 'dense+.5', 'six-1.0'); p.tg('stuck', (YD - 1.3 if False else -7.0, -4.3), 'stuck', 'six-1.0'); f = FD('stuck', 'six-1.0')
    if f > 0: p.cross(p.S(YD - .75, -2.7, X)[0], 34 * pop(t, T_('stuck')), f)
    p.tg('six', (-2.6, 5.4), 'six', 'lift'); f = FD('press', 'drum-.8')
    if f > 0: b = p.S(-.9, .9, .4)[0]; p.arrow(p.S(.55, 2.3, X)[0], p.S(.55, .55, X)[0], RED, 17, f * (1 - FD('lift', 1e9)))
    p.tg('lift', (-2.6, 5.4), 'lift+.1', 'drum-.8'); f = FD('lift', 'drum-.8')
    if f > 0: p.arrow(p.S(-2.2, .15, X)[0], p.S(-2.2, 2.5, X)[0], RED, 19, f)
    yr = -2.6; p.tg('drum', (yr, 3.5), 'drum+.3', 'zero'); f = FD('drum+.6', 'blan-.7') if ON('drum+.6') and not HK() else 0.
    if f > 0:
        for s_ in (-1, 1): c = p.px([(-.7, yr + s_ * 2.22, .36)])[0]; v = np.linspace(.2, 2.6, 24) + (0 if s_ > 0 else 0); a_ = v if s_ < 0 else math.pi - v; q = c + 72 * np.stack([np.cos(-a_), np.sin(-a_)], -1); p.curve(q, WH if False else OR, 12, f, 2.5); p.dust(T_('drum+.6') + 0 * s_, [(.1, yr + s_ * 2.3, .1)], .1, .1, 3, 5) if False else None
        for i in range(26): u = (t * .9 + i / 26) % 1; s_ = 1 if i % 2 else -1; q = p.px([(-.4, yr + s_ * (1.8 - .5 * u + .1 * (i % 4)), .30 + 1.0 * u - 1.1 * u * u)])[0]; p.dot(q, 5.5, (.55, .55, .56), f * (1 - u) * .9)
    p.tg('zero', (yr, 3.5), 'zero+.1', 'blan-.7'); f = FD('zero', 'blan-.7')
    if f > 0: p.arrow(p.S(yr - 3.7, -1.0, X)[0], p.S(yr - .5, -1.0, X)[0], GR, 17, f); p.arrow(p.S(yr + 3.7, -1.0, X)[0], p.S(yr + .5, -1.0, X)[0], GR, 17, f)
    p.lab('blan', (.1, HY - 1.0, 3.9 * blk()), (-1.2, 6.2), 'blan+1.4', 'end+.1'); f = FD('rad', 'end+.1')
    if f > 0:
        for i, q in enumerate((HY - 2.6, HY - 1.2, HY + .2, HY + 1.6, HY + 3.0)): u = (t * .8 + i * .37) % 1; e = float(mound(q)); a_, b_ = p.S(q + 1.5, e + 4.2, X)[0], p.S(q, e + .05, X)[0]; p.arrow(mix(a_, b_, .10), b_, RED, 10, f * .95); (p.dot(b_, 10 + 16 * u, (.95, .62, .20), f * (1 - u)))
    p.tg('rad', (5.0, 8.8), 'rad+.2', 'end+.1')
