"""Can you freeze wet ground? Ring of freeze pipes, ice columns that merge, dry shaft, thaw."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['frozen'] = flat('c_frozen', '#a9cbe3', .6, .10, .8, 0, .2, 2.)
else: from ov import *
FILE = '51_ground_freezing'; SEED = 51; FLOOR = -6.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, R, RI, DF, D = -10.4, 10.4, 12.4, -10.2, 3.1, .92, -8.8, 6.4; RC = R + RI; NP = 11; ANG = np.linspace(math.pi / 2, math.pi * 1.5, NP); ZW = -1.3; ZCL = -7.6
PX = [(RC * math.cos(a), RC * math.sin(a)) for a in ANG]
LABELS = dict(sand=('Wet sand', ''), flow=('Flows back in', 'red'), pipe=('Cooling pipes', 'navy'), cold=('Salt water, −30 °C', 'blue'), ice=('Frozen soil', 'blue'), ring=('Closed ring', 'gr'), hard=('Hard and watertight', 'gr'), dry=('Dry pit', 'gr'), wall=('Final wall', 'navy'), wt=('Water level', 'blue'), clay=('Clay', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 19.4), None, az=32, el=23, cy=1040); s.shot('D', (-2.4, 0, -.6), 14.6, 16, 46)
    t = hook(s, "This pit is cut into wet sand. | No steel, no concrete. | Only ice holds it up.", 'Can you freeze<br>wet ground?')
    t = beat(s, t, 'The problem', 'Wet sand flows', "Wet sand can't stand up on its own. | Dig a hole in it, | and it runs right back in.", 'B', sand=(0, .2), hole=(1, -.1), back=(2, -.1)); t = max(t, s.E['back'] + 1.4)
    t = beat(s, t, 'Step 1', 'A ring of cold pipes', "So a ring of pipes goes into the ground, | and very cold salt water runs through them, | at about minus thirty degrees.", 'D', pipe=(0, .3), cold=(1, 0))
    t = beat(s, t, 'Step 2', 'The ice grows', "Around every pipe, the wet soil freezes. | Day by day, the columns grow, | until they touch.", ice=(0, .1), touch=(2, .3)); t = max(t, s.E['touch'] + .5)
    t = beat(s, t, 'Now it is', 'As hard as concrete', "Frozen sand is as hard as weak concrete, | and no water gets through.", 'B', hard=(0, .3), stop=(1, 0))
    t = beat(s, t, 'Step 3', 'Dig inside', "Inside the ring, digging is easy. | The walls stand, | and the pit stays dry.", dig=(0, 0), dry=(2, 0)); t = max(t, s.E['dig'] + 2.3)
    t = beat(s, t, 'In the end', 'Switch it off', "When the real wall is ready, | the cooling is switched off, | and the ice melts away.", wall=(0, .1), off=(1, .1), melt=(2, -.3)); t = max(t, s.E['melt'] + 1.6)
    close(s, t, "It takes weeks, and plenty of power. | But it leaves nothing behind.", 'A wall that<br>melts away')
    s.sound('water', s.E['back'], 1.8, -38); s.sound('drill', s.E['pipe'], 1.8, -43); s.sound('water', s.E['cold'], 3.2, -43); s.sound('drill', s.E['dig'], 1.8, -44); pops(s, 'sand pipe touch hard dry wall')


def rad():
    if HK(): return RI * 1.12 * (1 - Z('rew', .7))
    return RI * 1.12 * ez(NOW[0], T_('ice'), T_('touch') + .3 - T_('ice')) ** .8 * (1 - Z('melt', 1.7)) if ON('ice') else 0.
def ringk(): return 1. if HK(.3) else 0. if HK() else 1. if ON('touch+.1', 'melt+.9') else 0.
def depth(): return D * (1 - Z('rew', .7)) if HK() else D * Z('dig', 2.1)
def bowl(): return 0 if HK() else Z('hole', .7) * (1 - Z('pipe-.7', .6)), 0 if HK() else Z('back', 1.2)


def build():
    global G, pipes, cols, ring, wall, slabb, exc, water, wk
    H_ = R + .55; xs = np.unique(np.round(np.concatenate([[0, .12], -np.array([-.35 * k for k in range(1, 15)]), np.arange(5.6, W, .7), [W]]), 4)); ys = grid(YL, (-H_,), (H_,), YH, step=.32); G = Ground(ys, W, [wave(ZCL, .12)], ['sand2', 'clay'], ZB, tops=['grass', 'sand'], topm=lambda x, y: np.where((np.abs(y) < 7.4) & (x > -8.4), 1, 0), xs=xs)
    pipes = []; b = B(); b.cyl((0, 0, DF), (0, 0, .75), .11, C['rail'], 14); b.cyl((0, 0, .72), (0, 0, .86), .20, C['navy'], 14); m = b.mesh('fp')
    for x, y in PX: o = add('fp', m); o.location = (x + (.06 if abs(x) < .01 else 0), y, 0); pipes.append(o)
    b = B(); b.cyl((0, 0, DF - .2), (0, 0, .03), 1, C['frozen'], 40); m = b.mesh('fc'); cols = []
    for i, (x, y) in enumerate(PX):
        if i in (0, NP - 1): o = halfcyl('fh', 1, 'frozen', 24, z0=DF - .2, z1=.03); o.location = (.016, y, 0)
        else: o = add('fc', m); o.location = (x, y, 0)
        cols.append(o)
    ring = halftube('ring', R + .30, R + 1.55, 'frozen', 40); ring.location = (.012, 0, DF - .2); ring.scale.z = -DF + .22; wall = halftube('wall', R - .22, R + .02, 'conc', 40); slabb = halfcyl('sb', R, 'conc', 36); exc = Excavator('exc', M['yellow']); wk = people(1); fl = halfcyl('floor', R + .5, 'sand2', 36); globals()['floor_'] = fl
    G.plants('a -10.8 -9.4 .6, f -10.6 -6.0 .5, s -9.4 9.0 .7, a -11.0 6.4 .6'); G.stones(24, lambda y, z: abs(y) < 5.4 and z > -7.0, (.12, .32))


def pose(t):
    d = depth(); a, b = bowl(); hole = d > .02; H_ = R + .55; dz = np.zeros((G.nx, G.n)); rr = np.hypot(G.X, G.Y)
    if hole: dz[rr < H_] = -d; dz[:, np.abs(G.ys) > H_] = 0
    elif a > .001: k = np.clip(1 - rr / mix(2.3, 5.2, b), 0, 1); dz = -a * mix(3.9, 1.5, b) * np.clip(k * mix(3.4, 1.3, b), 0, 1) ** mix(.8, 1.3, b)
    G.cut(None, dz=dz, key=(round(d, 3), round(a, 3), round(b, 3)))
    for i, o in enumerate(pipes): k = (1. if HK(.3) else 0) if HK() else Z(f'pipe+{.10 * i:.2f}', .6) * (1 - Z('off+.8', .6)) ; vis(o, k > .02); o.location.z = 8.8 * (1 - k); o.scale.z = 1.
    r = rad()
    for o in cols: vis(o, r > .02); o.scale = (max(r, .02), max(r, .02), 1)
    vis(ring, ringk() > 0); w = 0 if HK() else Z('wall', .9); vis(wall, w > .02); zspan(wall, -D, -D + (D + .3) * w, w > .02); zspan(slabb, -D - .02, -D + .35 * w, w > .02); vis(floor_, hole); floor_.location = (-.01, 0, -d - .04); floor_.scale.z = .05
    e = 0 if HK() else IO('dig-.1', 'wall-.1'); digging(exc, -1.5, .4, .04 - d, 2.6, (t - T_('dig')) * .8, 1, e * .40, .4); put(wk[0], -7.2, 5.0, .02, .5, 1.15)


def overlay(p):
    t = p.t; a, b = bowl(); y = np.linspace(YL, YH, 60); f = FD('rew+.6', 'pipe-.8', .5, .4) + FD('hard-.8', 1e9, .5); r = rad(); d = depth(); m = np.abs(y) > (R + 1.7 if r > .5 * RI and ON('touch') or HK() else 0)
    f = 1. if HK(.1) else f
    for sd in (-1, 1): q = np.linspace(sd * (R + 1.75 if (ON('touch', 'melt') or HK(.5)) else mix(R + 1.75, R + .06, Z('melt+.5', 1.2)) if ON('melt') else .01), sd * YH, 30); a > .3 or p.water(q, 0 * q + ZW, min(1, f), 5.4, ZCL + .05, 22 if sd > 0 else None, .10, .03, .8)
    p.tg('sand', (-6.6, -4.4), 'sand', 'pipe-.5'); p.ars([((3.6, -1.6), (1.8, -1.7)), ((-3.6, -1.6), (-1.8, -1.7)), ((3.4, -2.7), (1.6, -2.6)), ((-3.4, -2.7), (-1.6, -2.6))], 'back-.1', 'pipe-.5', RED, 18); p.tg('flow', (0, -4.6), 'back+.2', 'pipe-.5')
    if a > .5 and b > .2: q = np.linspace(-3.6, 3.6, 24); p.water(q, np.maximum(0 * q - 1.2, -1.2), b * FD('back', 'pipe-.6'), .5, -9, None, .10, .02, .8)
    p.label('pipe', (PX[3][0], PX[3][1], .8), p.px([(1.8, -3.6, 0)])[0], FD('pipe+1.2', 'cold+.1'), T_('pipe+1.2')); f = FD('cold', 'ice+.4', .3, .3); f > 0 and [p.ring((x, y_, .8), f, 20, BLUE, 6) for x, y_ in PX]; p.tag('cold', p.px([(2.2, 1.4, 0)])[0], FD('cold+.2', 'ice+.2'), T_('cold+.2'))
    p.label('ice', (PX[7][0], PX[7][1], .1), p.px([(2.4, 3.4, 0)])[0], FD('ice+1.0', 'touch'), T_('ice+1.0')); f = FD('touch', 'hard-.4', .2, .3)
    if f > 0: q = np.linspace(math.pi / 2, 1.5 * math.pi, 50); n = max(2, int(50 * eo(t, T_('touch'), .9))); p.glow(p.px(np.stack([RC * np.cos(q), RC * np.sin(q), 0 * q + .06], -1))[:n], GR, 10, f); p.tag('ring', p.px([(1.6, 0, 0)])[0], f, T_('touch+.2'))
    p.tg('hard', (-6.4, .95), 'hard', 'dig-.1'); [p.ring((.1, s_ * RC, -4.2), FD('hard', 'dig-.1'), 40, GR, 8) for s_ in (-1, 1)]; f = FD('stop', 'melt-.2', .3, .4); [p.arrow(*p.S([s_ * 8.6, s_ * 5.4], [z, z]), BLUE, 17, f) for s_ in (-1, 1) for z in (-3.0, -5.4)]
    p.tg('dry', (0, -7.7 if d > 4 else -1), 'dry', 'wall-.1'); p.lab('wall', (.1, R - .1, -2.6), (6.4, -8.6), 'wall+.6', 'melt+.8'); f = FD('melt', 'end+.2', .3, .4); [p.flow(p.S([s_ * (RC - .5), s_ * (RC + .4)], [-1.5, -6.8]), 5, .3, 7, BLUE, f, True, .3 * i) for i, s_ in enumerate((-1, 1))]
