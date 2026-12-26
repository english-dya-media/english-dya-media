"""Landslide dam: slide blocks a river, dry river below, lake above, overtopping, breach, flood wave; early spillway channel."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['topsoil'] = C['soil2']
else: from ov import *
FILE = '65_landslide_dam'; SEED = 65; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, HP, XH = -10.6, 10.6, 12.4, -4.2, 3.2, 5.2
bed = lambda y: .06 * np.sin(np.asarray(y, float) * .9)
heap = lambda y: HP * np.exp(-(np.abs(np.asarray(y, float) + .1) / 2.75) ** 2.6)
LABELS = dict(slide=('Landslide', 'or'), dry=('Dry river', 'or'), lake=('A new lake', 'blue'), loose=('Loose soil and rock', 'navy'), over=('Over the top', 'red'), wave=('Flood wave', 'red'), chan=('Channel', 'gr'), low=('The lake stays small', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.6, 1.0, 22.6), (.2, 1.0, 12.4), top=[(-11.8, 0, 6.4)], cy=1070)
    t = hook(s, "This lake wasn't here last week. | And it may be gone by tomorrow.", 'When a slope<br>blocks a river')
    t = beat(s, t, 'It starts with rain', 'A slope lets go', "After days of rain, | a hillside slides down, | right across the river.", rain=(0, 0), slide=(1, .1)); t = max(t, s.E['slide'] + 2.3)
    t = beat(s, t, 'Then', 'It gets quiet', "Downstream, the river runs dry. | Upstream, the water rises, | hour after hour.", 'B', dry=(0, .1), lake=(1, 0)); t = max(t, s.E['lake'] + 2.7)
    t = beat(s, t, 'The problem', 'Just loose dirt', "This dam is only a pile of loose soil and rock. | Nobody planned it.", 'C', loose=(0, .5))
    t = beat(s, t, 'And then', 'Over the top', "When the water reaches the top, it runs over, | and cuts a channel. | More water, deeper channel.", over=(0, .4), cut_=(1, 0)); t = max(t, s.E['cut_'] + 2.7)
    t = beat(s, t, 'Within hours', 'The wave', "Within hours, the lake empties, | and a wave runs down the valley.", 'B', wave=(0, .1)); t = max(t, s.E['wave'] + 3.0)
    t = beat(s, t, 'The way out', 'Be faster', "So engineers dig a channel early, | while the lake is still small. | Then the water leaves slowly.", chan=(0, 0), out=(2, -.2)); t = max(t, s.E['out'] + 2.0)
    close(s, t, "Half of these dams | don't last a month.", "Half of them don't<br>last a month")
    pops(s, 'dry lake loose over chan'); s.sound('rain', s.E['rain'], 2.6, .22); s.sound('rumble', s.E['slide'], 2.2, .55, 4); s.sound('water', s.E['lake'], 2.4, .16); s.sound('water', s.E['over'], 2.6, .24); s.sound('rumble', s.E['wave'], 3.0, .42, 4); s.sound('water', s.E['wave'], 3.0, .34); s.sound('water', s.E['out'], 2.4, .20)


def st():
    """k slide, e erosion, L1 and L2 water levels, c channel, all as smooth numbers."""
    if HK(.5): return 1., 0., 2.75, .02, 0.
    if HK(1.) or not ON('slide'): return 0., 0., .34, .34, 0.
    if ON('chan-.35'): c = Z('chan+.2', 1.6); o = Z('out', 1.6); return 1., 0., 1.30 + .85 * o, .02 + .30 * o, c
    k = Z('slide', 1.9); L2 = .34 - .33 * Z('dry-.2', 1.0) if ON('dry-.2') else .34; L1 = .34 + 2.2 * Z('lake-.2', 2.6) + .72 * Z('over-1.0', 1.0); e = Z('cut_', 2.6) * .55 + Z('wave-.2', 1.6) * .30 if ON('cut_') else 0.
    L1 = min(L1, HP * (1 - e) + .10) if e > 0 else L1; w = ZI('wave', .8) * (1 - .72 * Z('wave+1.5', 1.8)) if ON('wave') else 0.; L2 = max(L2, .10 * Z('over', .6), 1.75 * w); return k, e, max(L1, L2 + .03), L2, 0.
def surf_(y, k, e, c):
    y = np.asarray(y, float); a = heap(y); a = a * (1 - np.clip(e * (1 + .10 * y), 0, .93)); T = bed(y) + a * c01((k - .50) / .5); return np.minimum(T, 1.92 - .05 * (y + 2) + (1 - c) * 4) if c > 0 else T


def build():
    global G, w1, w2, hs, ex, st_, ppl, y1, y2
    ys = grid(YL, YH, step=.3); G = Ground(ys, W, [-.75, -2.4], ['gravel', 'sand2', 'rock'], ZB, surf=bed, skin=.03, tops=['grass', 'soil2', 'gravel'], topm=lambda x, y: np.where(x > -4.9, 2, 0)); G.stones(16, None, (.12, .3), z1=-1.0)
    y1 = np.linspace(YL + .004, 1.0, 46); y2 = np.linspace(-1.2, YH - .004, 46); w1 = Water('w1', y1, bed(y1), W - .02, level=.34); w2 = Water('w2', y2, bed(y2), W - .02, x0=-.016, level=.336)
    hs = [house('h0', 2.1, 2.3, 1.4, 'cream', 'roof'), house('h1', 2.0, 2.2, 1.35, 'terra', 'slate'), house('h2', 1.9, 2.1, 1.3, 'sage', 'roof')]; ex = Excavator('ex', M['yellow']); ppl = people(1)
    st_ = stones(20, -2.6, 2.4, .15, 3.0, lambda y, z: z < heap(y) - .35, None, (.22, .62), .75, 8)
    flora('f -8.6 -8.8 1.2, a -8.0 -6.2 .8, f -10.4 -5.0 1.3, b -8.8 6.0 .8, f -10.8 8.6 1.3, a -7.6 9.4 .7, f -11.0 -9.6 1.2, f -10.9 5.0 1.1, t -6.6 -9.6 .8, s -6.4 5.0 .8', lambda y: 0) if False else None
    for q in ('f -8.6 -8.8 1.1', 'a -8.0 -6.4 .8', 'f -10.6 -5.4 1.2', 'b -8.8 6.2 .8', 'f -10.8 8.8 1.2', 'a -7.7 9.5 .7', 'f -11.2 -9.6 1.1', 'f -11.0 5.4 1.1', 's -6.8 -9.8 .8'): x = float(q.split()[1]); flora(q, float(hill(np.array([x]), np.array([float(q.split()[2])]))[0]) - .03)


hill = lambda x, y: .85 * sms(2.7, 3.3, -x) * sms(4.6, 5.4, y) * (1 - 0 * x) + 5.6 * sms(XH, 11.6, -x) * (1 - .15 * sms(4.6, 5.4, y))
def pose(t):
    k, e, L1, L2, c = st(); y = G.y_; T = surf_(y, k, e, c); X, Y = G.X, G.Y; p = np.clip(1 + X / XH, 0, 1); f = np.clip((1.9 * k - p) / .9, 0, 1); f = f * f * (3 - 2 * f); ef = np.clip(e * (1 + .10 * Y) * np.exp(-(np.maximum(0, -X - 1.2) / 1.6) ** 2), 0, .93)
    scar = 1.7 * k * np.exp(-(np.abs(Y) / 3.3) ** 4) * sms(5.8, 7.6, -X) * (1 - .55 * sms(10.6, 12.2, -X)); tot = np.maximum(bed(Y) + hill(X, Y) - scar, bed(Y) + heap(Y) * f * (1 - ef) * (1 - .8 * sms(XH + .6, XH + 3.4, -X)))
    tot[0] = T; tot[1] = np.where(X[1] > -.3, T, tot[1]) if True else tot[1]
    if c > 0: m = X > -1.5; tot = np.where(m, np.minimum(tot, T[None]), tot)
    hp = k > .02; G.cut(T, dz=tot - T[None], key=(round(k, 3), round(e, 3), round(c, 3)), topm=lambda x, yy: np.where((np.abs(yy) < 3.35) & (x < -5.6) & hp, 1, np.where((np.abs(yy + .1) < 3.3) & (x > -7.4) & (k > .6), 1, np.where((x > -4.9) & ~((x < -2.9) & (yy > 5.0)), 2, 0))))
    w1.level(L1, surf_(y1, k, e, c) - .02 if k > .5 else bed(y1) - .02); b2 = surf_(y2, k, e, c) - .02 if k > .5 else bed(y2) - .02; w2.level(L2 - .004, b2); vis(w2.o, L2 > .06 and (k > .5 or True)); vis(w1.o, True)
    for o, yy, z in st_: vis(o, k > .93 and z < float(surf_(yy, k, e, c)) - .22)
    for o, (x, yy, h) in zip(hs, ((-4.3, 6.9, .15), (-4.6, 9.2, -.1), (-6.6, 8.2, .1))): o.location = (x, yy, float(hill(np.array([x]), np.array([yy]))[0]) - .02); o.rotation_euler.z = h
    a = IO('chan-.1', 'out+.8', .4, .4) if ON('chan-.4') and not HK() else 0.; digging(ex, -2.7, -.9, 3.06, .25, t * .5, 1, .62 * a); put(ppl[0], -3.4, 6.1 + .0, .85, 2.6, 1.0)


def overlay(p):
    t = p.t; k, e, L1, L2, c = st(); up = lambda y: np.maximum(surf_(y, k, e, c), L2 if False else -9)
    p.rain(FD('rain', 'slide+1.0', .3, .6), (-560, 560), .78, .60, 110, 6) if False else None
    a = FD('rain', 'slide+1.2')
    if a > 0:
        r = np.random.default_rng(4); q = p.S([-10, 10], [6.5, 6.5], -8); [p.line(np.array([[x, 500 + (yy * 640 + t * 950) % 640], [x - 7, 534 + (yy * 640 + t * 950) % 640]]), BLUE, 4, .55 * a, None, 0) for x, yy in zip(r.uniform(40, 1040, 70), r.random(70))]
    p.tg('slide', (0, 6.9), 'slide+.3', 'dry-.2', -6); p.ar((0, 5.0), (0, 2.9), 'slide', 'dry-.6', RED, 26, -4)
    p.tg('dry', (6.4, -1.7), 'dry+.3', 'over-.2'); p.tg('lake', (-6.6, 1.25), 'lake+.6', 'loose-.2'); [p.ar((y, .7), (y, 1.8), 'lake+.2', 'loose-.4', WH, 16) for y in (-8.4, -4.9)]
    p.tg('loose', (.1, 4.5), 'loose', 'over-.1'); a = FD('over', 'wave-.1'); yy = np.linspace(-1.4, 4.6, 40); p.flow(p.S(yy, np.maximum(surf_(yy, k, e, c), .0) + .14, .1), 18, .7, 11, WH, a); p.tg('over', (.2, 4.5), 'over+.2', 'wave-.1')
    [p.ar((y, max(.9, L1 - .2)), (y + 2.0, max(.8, L1 - .3)), 'wave+.1', 'chan-.5', WH, 18) for y in (-6.6, -3.4)] if ON('wave') else None; p.tg('wave', (5.4, 4.7), 'wave+.4', 'chan-.4'); p.ar((3.4, 2.6), (6.6, 2.6), 'wave+.4', 'chan-.4', RED, 24)
    p.tg('chan', (.0, 6.9), 'chan+.9', 'end'); p.tg('low', (-6.6, .25), 'out+.7', 'end'); a = FD('out+.2', 'end+.2'); yy = np.linspace(-2.4, 5.4, 40); p.flow(p.S(yy, np.maximum(surf_(yy, k, e, c), .05) + .12, .1), 14, .30, 9, WH, a)
