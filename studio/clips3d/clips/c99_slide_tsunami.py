"""Tafjord 1934: rock slide into a fjord, wave up to 60 m, villages hit; today cracks are measured, acceleration gives time to leave."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['cliff'] = flat('c_cliff', '#8a929c', .95, .16, .8); C['cliff2'] = flat('c_cliff2', '#737b86', .95, .16, .8)
else: from ov import *
FILE = '99_wave_without_an_earthquake'; SEED = 99; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.6, 11.2, 12.4, -8.6; ZV = 1.0; XB = -7.4
KY = np.array([-11.7, -10.2, -8.6, -6.2, -4.0, -2.6, -.4, 2.4, 5.2, 6.7, 7.3, 8.0, 11.3]); KZ = np.array([10.4, 10.2, 8.8, 5.2, .9, -2.6, -6.0, -6.6, -4.2, -.6, .7, ZV, ZV + .2])
def shape(y): return np.interp(np.asarray(y, float), KY, KZ)
BLK = [(-9.1, 9.3), (-6.35, 5.45), (-5.1, 3.05), (-5.8, 2.75), (-8.0, 5.6), (-9.55, 8.7)]; SC = [(-9.55, 8.7), (-8.0, 5.6), (-5.8, 2.75), (-5.1, 3.05)]
LABELS = dict(crack=('A crack', 'red'), wide=('A little wider every year', 'red'), vol=('Over 2 million cubic meters', 'navy'), high=('Up to 60 meters', 'red'), vill=('The village', 'navy'), laser=('Laser and radar', 'gr'), deep=('Sensors in the rock', 'gr'), cm=('A few cm per year', 'or'), mv=('Movement', 'a'), tm=('Time', 'a'), faster=('Faster and faster', 'red'), leave=('Time to leave', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .6, 21.4), (-6.4, 5.6, 11.6), top=[(-3, -11, 10.4), (-8, -11, 10.6)], cy=1080, el=20); s.shot('D', (0, 5.0, .8), 12.6, 13, 8)
    t = hook(s, "No earthquake, no storm. | And still, a giant wave runs into this village. | It came from a mountain.", 'A wave without<br>an earthquake')
    t = beat(s, t, 'Norway, 1934', 'A crack in the mountain', "High above a fjord, there's a crack in the rock. | Year after year, it gets a little wider.", 'C', crack=(0, .5), wide=(1, 0)); t = max(t, s.E['wide'] + 2.0)
    t = beat(s, t, 'One night in April', 'The rock comes down', "Then, one night, the rock comes down: | more than two million cubic meters, | straight into the water.", 'B', fall=(0, .6), vol=(1, .1)); t = max(t, s.E['vol'] + 1.8, s.E['fall'] + 2.6)
    t = beat(s, t, 'The wave', 'Up to sixty meters', "The water has to go somewhere. | Close to the slide, the wave is up to sixty meters high. | Minutes later, it reaches the villages. | Forty people die.", high=(1, .3), run=(2, -.2), vill=(2, .4), back=(3, .2)); t = max(t, s.E['back'] + 2.6)
    t = beat(s, t, 'Today', 'Somebody is watching', "Today, cracks like this one are measured day and night, | with lasers, radar, and sensors in the rock. | Some of them open by a few centimeters a year.", 'C', laser=(1, 0), deep=(1, 1.0), cm=(2, 0)); t = max(t, s.E['cm'] + 1.9)
    t = beat(s, t, 'Why?', 'To be early', "You can't hold a mountain. | But before it falls, it usually moves faster and faster. | That gives people time to leave.", faster=(1, .2), leave=(2, 0)); t = max(t, s.E['leave'] + 1.8)
    close(s, t, "The mountain gives a sign. | Somebody just has to read it.", 'Somebody has<br>to read the signs')
    pops(s, 'crack wide vol high vill laser deep cm faster leave'); s.sound('rumble', s.E['fall'], 2.4, .85); s.sound('water', s.E['fall'] + 1.1, 5.2, .55); s.sound('water', s.E['run'], 3.0, .40)


def fallen():
    if HK(1.): return 1 - Z('rew', .8)
    if not ON('fall'): return 0.
    return Z('fall', 1.6) if not ON('laser-1.9') else 1 - Z('laser-1.9', .8)
def gapw(): return .16 + .10 * math.sin(NOW[0] * .1) * 0 + (.20 * Z('wide', 2.2) if ON('wide') and not HK() else .0)
def eta(y, t):
    """Water level: the wave runs from the slide to the village."""
    y = np.asarray(y, float); base = .05 * np.sin(y * 1.7 + t * 2.2)
    if HK(1.): k = 1 - Z('rew', .7); return base + k * (1.9 * np.exp(-((y - 6.6) / 1.9) ** 2) + .5 * np.sin(y * 1.1 - t * 3) * .4 - .35)
    if not ON('fall+1.0') or ON('laser-1.6'): return base
    u = NOW[0] - T_('fall+1.0'); r = T_('run') - T_('fall+1.0'); x = mix(-2.6, 1.2, c01(u / max(r, .1)) ** .8) if u < r else mix(1.2, 8.4, c01((u - r) / 1.7)); A = 3.7 * c01(u / .5) * (1 if u < r else mix(1., .62, c01((u - r) / 1.7))); w = 1.5 + .5 * c01(u / r); e = max(0., u - r - 1.9); A *= math.exp(-e / 1.1); tr = -.8 * c01(u / .6) * np.exp(-((y - x + 3.2) / 2.2) ** 2) * math.exp(-e / 1.2); return base + A * np.exp(-((y - x) / w) ** 2) + tr + .30 * c01(u / .5) * math.exp(-e / 2.) * np.sin(y * 2.3 - t * 5)


def build():
    global G, wt, blk, hs, bt, dst, las, ppl, spl, wy, gau
    ys = np.unique(np.concatenate([grid(YL, YH, step=.35), KY[1:-1], np.array([q[0] for q in SC])])); f0 = np.minimum(shape(ys), np.interp(ys, [q[0] for q in SC], [q[1] for q in SC], left=99, right=99)); xs = grid(0, (-XB,), W, step=.6)
    G = Ground(ys, W, [lambda y: np.minimum(shape(y) - 2.6, -1.6 + .3 * np.sin(y * .6)) - 1.0], ['cliff', 'cliff2'], ZB, surf=lambda y: np.interp(y, ys, f0), skin=.0, tops=['grass', 'cliff', 'sand'], topm=lambda x, y: np.where(y < -10.0, 0, np.where(y < -.4, 1, np.where(y < 7.3, 2, 0))), xs=xs); full = shape(ys); G.cut(None, dz=np.where(G.X < XB - .001, (full - f0)[None], 0.), key=1); G.stones(30, lambda y, z: False, (.12, .34), z1=-1.4)
    r = np.random.default_rng(5); blk = B(); P = np.array(BLK); blk = extrude('blk', [tuple(q) for q in P], .02, XB, 'cliff2', .06); wy = np.linspace(-4.6, YH - .004, 74); wt = Water('wt', wy, shape(wy), W - .02, x0=-.004, amp=.05); hs = [house(f'hs{i}', 2.5, 2.2, 1.6, c, 'roof' if i % 2 else 'slate') for i, c in enumerate(('cream', 'terra', 'white', 'cream', 'terra'))]
    for o, (x, y) in zip(hs, ((-2.0, 9.4), (-5.2, 8.9), (-5.0, 10.6), (-8.6, 9.5), (-11.0, 9.0))): o.location = (x, y, ZV + .1); o.rotation_euler.z = .1
    bt = [barge(f'bt{i}', 1.7, .75, .4, c) for i, c in enumerate(('red', 'white'))]; dst = [add('db', rock_mesh(f'db{i}', 80 + i)) for i in range(26)]; [m.materials.__setitem__(0, C['cliff2']) for m in {o.data for o in dst}]; [o.__setitem__('p', tuple(float(v) for v in r.uniform(0, 1, 4))) for o in dst]
    las = B().box((0, 0, .5), (.16, .16, 1.0), C['white']).box((0, 0, 1.15), (.5, .6, .46), C['navy']).cyl((0, -.3, 1.15), (0, -.5, 1.15), .13, C['red'], 16).build('las', None, .03); gau = rod('gau', .055, C['yellow'], 10); ppl = people(2); G.plants('f -1.4 -10.9 .7, f -4.0 -10.8 .8, f -9.4 -10.7 .8, a -10.6 10.6 .7, s -1.0 10.6 .6, f -11.6 -8.2 .6')


def pose(t):
    f = fallen(); q = f ** 1.8 if not HK(1.) and not ON('laser-1.9') else f; g = gapw(); e = eta(wy, t); wt.set([np.maximum(e, shape(wy) - .16), np.minimum(shape(wy), e - .01)]); s_ = 11.5 * q; dy, dz = .52 * s_, -.94 * s_ + .010 * s_ * s_; vis(blk, q < .93); blk.location = (0, g * .72 + dy, -g * .40 + dz); blk.rotation_euler.x = -.16 * q; blk.scale = (1, 1, 1)
    for i, o in enumerate(dst):
        a, b, c, d = o['p']; u = c01(q * 1.5 - .5 * a); y = mix(-8.8 + 3.4 * b, -2.2 + 3.6 * b, u); z = max(float(shape(y)) + .16, mix(8.2 - 4.4 * b, -5.6, u ** 1.5)); on = f > .04; vis(o, on); o.location = (-.2 - 7.0 * c, y, z); o.scale = (.42 + .75 * d,) * 3; o.rotation_euler = (6 * a + 5 * u, 5 * b, 4 * c)
    for i, (o, (x, y0)) in enumerate(zip(bt, ((-3.2, 3.4), (-7.4, 4.6)))): h = float(eta(y0, t)); o.location = (x, y0, h - .12); o.rotation_euler = (math.atan(float(eta(y0 + .4, t) - eta(y0 - .4, t)) / .8) * .8, 0, .5 - i)
    on = 1. if ON('laser-.2') or HK(.0) and False else 0.; put(las, -1.6, 7.9, ZV + .0, .0, on); put(ppl[0], -2.4, 7.9, ZV, .4, on); put(ppl[1], -1.2, -10.6, 10.3, -1.2, 1.); a = np.array([.12, -9.55 - .35, 9.25]); b = np.array([.12, -8.75 + g * .72, 9.0 - g * .4]); bar(gau, a, b, ON('deep-.2') and not HK())


def overlay(p):
    t = p.t; X = .10; g = gapw(); f = FD('crack', 'fall+.1') + (FD('laser-.9', 'end+.4') if ON('laser-.9') else 0.); q = fallen()
    if f > 0 and not HK() and q < .02: P = np.array([(a + g * .36, b - g * .2) for a, b in SC[:3]]); p.line(p.S(P[:, 0], P[:, 1], X), (.10, .12, .16), 9 + 46 * g, f, None, 0); p.line(p.S(P[:, 0], P[:, 1], X), RED, 4, f, None, 0)
    p.lab('crack', (X, -9.0, 7.6), (-5.6, 9.2), 'crack', 'wide+.1'); p.tg('wide', (-4.6, 9.2), 'wide+.2', 'fall-.6'); p.tg('vol', (-1.2, 7.2), 'vol', 'high-.3'); f = FD('high', 'run+.4')
    if f > 0: v = np.linspace(-2.6, 4.6, 80); e = eta(v, t); k = int(np.argmax(e)); y = float(v[k]) + 2.3; h = float(e[k]); p.arrow(p.S(y, .1, X)[0], p.S(y, max(.4, h), X)[0], RED, 13, f)
    p.tg('high', (4.6, 4.6), 'high+.2', 'vill'); p.tg('vill', (8.4, 5.0), 'vill', 'laser-1.4'); p.dust(T_('fall+1.0'), [(-.5 - 1.5 * i, -2.8 + .5 * (i % 3), .4) for i in range(7)], 1.8, 3.6, 4, 70, (.93, .97, 1.)); p.dust(T_('fall'), [(-.5 - i, -7.4 + .5 * i, 7.0 - .9 * i) for i in range(5)], 1.6, .8, 2, 60, (.70, .72, .75))
    f = FD('laser', 'faster-.6')
    if f > 0: a = p.px([(-1.6, 7.6, ZV + 1.15)])[0] if hasattr(p, 'px') else p.S(7.6, ZV + 1.1, X)[0]; b = p.S(-7.4 + g, 6.4, X)[0]; k = .5 + .5 * math.sin(t * 9); p.line([a, b], RED, 5, f * (.45 + .5 * k), (22, 12), 0); p.dot(b, 12, RED, f)
    p.tg('laser', (-3.0, 8.4), 'laser', 'deep+.1'); p.lab('deep', (X, -9.3, 9.1), (-4.4, 9.5), 'deep+.1', 'cm+.1'); p.tg('cm', (-4.0, 9.3), 'cm+.2', 'faster-.4'); f = FD('faster-.2', 'end+.1')
    if f > 0: G_ = p.plot(480, 440, 540, 400, f, 'tm', 'mv'); u = Z('faster', 2.6); v = np.linspace(0, .985 * max(u, .02), 100); c = .10 * v + .055 * (1 / (1.055 - v) - 1 / 1.055) * .82; p.line(G_(v, np.minimum(c, 1.0)), RED, 10, f, None, 0); L_ = FD('leave', 'end+.1'); p.poly(np.concatenate([G_([.52, .86], [0, 0]), G_([.86, .52], [1, 1])]), GR, .22, None, 0, L_) if L_ > 0 else None; p.tag('faster', G_(.33, .80), f * FD('faster+.6', 'leave'), T_('faster+.6')); p.tag('leave', G_(.36, .80), L_, T_('leave')) if L_ > 0 else None
