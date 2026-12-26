"""A dam made of mine waste: tailings, upstream raises, beach and pond, drainage, liquefaction of loose wet sand, monitoring."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['tail'] = flat('c_tail', '#b9ada0', .95, .12, .5, 0, .25, 2.); C['dyke'] = flat('c_dyke', '#cf9f62', .95, .13, .9)
else: from ov import *
FILE = '50_tailings_dam'; SEED = 50; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB = -11.6, 11.6, 12.4, -4.4; HK_, YK = [1.7, 2.9, 4.1, 5.3, 6.5], [6.9, 5.2, 3.5, 1.8, .1]
LABELS = dict(tail=('Tailings: sand and mud', ''), pipe=('Mud from the mine', 'navy'), sand=('Sand stays here', 'or'), fine=('Fine mud', ''), pond=('Water', 'blue'), start=('First dam', 'navy'), up=('Raised inward', 'or'), wet=('Water rises', 'red'), liq=('Loose sand turns liquid', 'red'), beach=('Wide dry beach', 'gr'), drain=('Drains', 'gr'), sens=('Sensors', 'navy'))


def beach(j, y): return np.where(y < YK[j] + .35, HK_[j] - .30 - .055 * np.clip(YK[j] - y, 0, None) - .75 * sms(8.4 - .0 * j, 10.6, YK[j] - y) * (1 if j else .8), 0)
def body(y, s):
    """Surface of the stored mud at building stage s (0..4)."""
    y = np.asarray(y, float); j = int(min(4, math.floor(s + 1e-9))); f = s - j; T = np.zeros_like(y)
    for q in range(j + 1): T = np.maximum(T, beach(q, y))
    return T if j == 4 or f < 1e-3 else np.maximum(T, T + (np.maximum(T, beach(j + 1, y)) - T) * f)
def flowed(y): return np.interp(y, [YL, -6, 0, 5, 9, 12], [4.4, 4.1, 3.2, 2.1, 1.2, .8])
def stage(): return 4. if HK() and NOW[0] < T_('rew') + .2 else 4 - 4 * Z('rew+.2', .8) if HK(1.1) else 4 * c01((NOW[0] - T_('fill')) / (T_('full') - T_('fill')))
def fail(): return 0 if HK(1.1) else Z('go', 1.8) * (1 - Z('fix-.55', .8))
def wtab(y, k):
    """Water table: k = 0 low (drained), 1 high."""
    y = np.asarray(y, float); return mix(np.interp(y, [YL, -9.4, -4, 2, 5.5, 8.6, 12], [5.45, 5.3, 3.0, 1.0, .35, .05, 0]), np.interp(y, [YL, -9.4, -4, 1, 5.5, 8.6, 12], [5.45, 5.4, 5.0, 4.2, 1.9, .5, 0]), k)
def high(): return 0 if HK() else Z('wet', 1.4) * (1 - Z('fix+.1', 1.0))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.4, 23.0), None, top=[(-W, YL, 7.5), (0, YL, 6)], cy=1030)
    t = hook(s, "There is no lake behind this dam. | There's mud, left over from a mine. | And the dam is built from the same stuff.", 'A dam made<br>of waste?')
    t = beat(s, t, 'From the mine', 'Rock to powder', "To get the metal out, rock is ground to powder | and mixed with water. | What remains is called tailings.", 'B', start=(0, .4), pipe=(1, .2), tail=(2, .3))
    s.ev(fill=s.E['pipe'] + .2); t = beat(s, t, 'It sorts itself', 'Sand here, mud there', "When it's poured out, the sand stays near the edge. | The fine mud flows further in, | with the water.", sand=(0, .3), fine=(1, 0))
    t = beat(s, t, 'And it grows', 'Step by step', "As the mine works on, the dam is raised, | each time a little further in, | right on top of the old sand.", up=(0, .3)); s.ev(full=t + .2)
    t = beat(s, t, 'The danger', 'Water in the dam', "That only works while the sand stays drained. | If water rises inside, | the loose sand can suddenly turn liquid.", wet=(1, -.2), liq=(2, .3)); s.ev(go=t + .1); t += 2.3
    t = beat(s, t, 'So', 'Keep the water away', "So the pond must stay far from the edge. | Drains lower the water inside, | and sensors watch it day and night.", fix=(0, 0), drain=(1, 0), sens=(2, 0))
    close(s, t, "As long as the mine is running, | this dam is never finished.", 'Never<br>finished')
    s.sound('water', s.E['pipe'], 5.0, -40); s.sound('rumble', s.E['go'], 2.4, .55, 9); s.sound('water', s.E['go'] + .3, 2.2, -36); pops(s, 'start tail sand fine up liq drain sens')


def build():
    global G, dk, pond, pipes, dr, sn, hs, plantb
    ys = grid(YL, *[y + .35 for y in YK[::-1]], YH, step=.4); G = Ground(ys, W, [lambda y: 0 * y, wave(-2.6)], ['tail', 'soil', 'rock'], ZB, surf=lambda y: np.maximum(body(y, 4), flowed(y)) + .01, skin=0., tops=['tail', 'grass', 'sand'], topm=lambda x, y: np.where(y > YK[0] + .3, 1, 0)); dk = []
    for j in range(5):
        h0 = 0 if j == 0 else HK_[j - 1] - .32; h1 = HK_[j]; c = YK[j]; y = np.array([c - .55 - 1.4 * (h1 - h0), c - .55, c + .55, c + .55 + (1.7 if j else 1.9 * 1.7)]); o = layer(f'dk{j}', y - c, [0, 0, 0, 0], [.01, h1 - h0, h1 - h0, .32 if j else .01], 'dyke', .03 + .004 * j, -W + .01, 'dyke'); o.location = (0, c, h0); dk.append(o)
    y = np.linspace(YL + .004, -4.8, 40); pond = Water('pond', y, 0 * y, W, level=1., amp=.05); pipes = [B().cyl((-1.2 - 3.6 * k, .9, .25), (-1.2 - 3.6 * k, -.9, .05), .16, C['black'], 14).build('pp') for k in range(3)]; [B().cyl((0, .95, .25), (-W + .3, .95, .25), .20, C['black'], 14).build('pm', pipes[0])]
    dr = [B().cyl((.10, y1, z), (.10, y0, z + .22), .13, C['white'], 14).build('dr') for y0, y1, z in ((-1.6, 9.6, .18), (-.4, 6.0, 1.62))]; sn = [B().cyl((.12, 0, -.1), (.12, 0, 1.0), .055, C['navy'], 10).box((.12, 0, 1.05), (.26, .26, .30), C['yellow']).build('sn') for _ in range(3)]
    G.plants('a -5.8 10.9 .5, f -10.8 10.7 .55, s -2.4 10.9 .5', z=0.); hs = house('hs', 2.2, 2.1, 1.3, 'cream', 'roof'); hs.location = (-8.0, 10.4, 0); G.stones(22, lambda y, z: z > -.5, (.12, .32), z1=-7.2)


def pose(t):
    s, k = stage(), fail(); y = G.y_; T = body(y, s); T = T + (flowed(y) - T) * k if k > 0 else T; G.cut(T)
    for j, o in enumerate(dk):
        g = 1. if j == 0 else c01((s - (j - 1)) / .55); vis(o, g > .02); o.location = (0, YK[j] + k * (1.6 + 1.5 * j), (0 if j == 0 else HK_[j - 1] - .32) * (1 - .52 * k) - .15 * k); o.scale = (1, 1 + .35 * k, max(.02, g) * (1 - .42 * k)); o.rotation_euler.x = -.16 * k
    j = min(4, s); L = float(np.interp(j, range(5), HK_)) - 1.02 - .52 * 1; L = L * (1 - k) + 3.6 * k; vis(pond.o, L > .3 and k < .98); pond.level(L + .10, np.minimum(body(pond.ys, s), L - .02) if k == 0 else np.full(len(pond.ys), L - .05)); c = float(np.interp(j, range(5), YK)); h = float(np.interp(j, range(5), HK_)); on = 0 if HK() else IO('pipe', 'wet+.1')
    for o in pipes: grow(o, on); o.location = (0, c, h)
    for i, o in enumerate(dr): u = 0 if HK(1.1) else Z(f'drain+{.3 * i:.1f}', .9); vis(o, u > .02); o.scale = (1, max(u, .02), 1); o.location.y = (9.6, 6.0)[i] * (1 - max(u, .02))
    for i, o in enumerate(sn): put(o, 0, (7.6, 4.4, .9)[i], (.95, 3.0, 6.4)[i], 0, 0 if HK(1.1) else POP(f'sens+{.15 * i:.2f}', .4))


def overlay(p):
    t = p.t; s, k = stage(), fail(); j = min(4, s); c = float(np.interp(j, range(5), YK)); h = float(np.interp(j, range(5), HK_)); f = FD('pipe+.3', 'wet', .3, .4); [p.stream(p.px([(x, c - .9, h + .05), (x, c - 2.0, h - .45), (x, c - 5.0, h - .75), (x, c - 8.6, h - .95)]), 5, .32, 50, 8, (.62, .54, .46), f, .3 * i) for i, x in enumerate((-1.2, -4.8, -8.4))]
    p.lab('start', (.1, 6.9, 1.0), (8.4, 3.6), 'start', 'sand-.2'); p.lab('pipe', (-1.2, c + .5, h + .25), (4.8, 5.6), 'pipe+.2', 'sand-.2'); p.tg('tail', (-5.2, -1.4), 'tail', 'up-.2'); p.lab('sand', (.1, c - 1.6, h - .55), (4.4, 7.0), 'sand', 'up'); p.lab('fine', (.1, -6.6, h - 1.4), (-6.2, 7.4), 'fine', 'up'); p.lab('pond', (-1.5, -9.8, h - 1.2), (-9.2, 5.6 + .3 * h), 'fine+.6', 'up')
    p.ar((7.4, 2.4), (2.4, 7.6), 'up+.4', 'wet-.2', OR, 20, .1, 1.2); p.tg('up', (6.6, 6.2), 'up+.6', 'wet-.2'); H = high(); f = FD('wet-.5', 'go+.3', .5, .5) + FD('fix+.2', 'end+.2', .4, .4); y = np.linspace(YL, 8.6, 60)
    if f > .01: z = np.minimum(wtab(y, H), body(y, 4) - .02); p.water(y, z, min(1, f), 2.6, 0, None, .11, .03, .8)
    p.tg('wet', (-2.0, 1.2), 'wet+.3', 'go+.2'); f = FD('liq', 'go+1.2', .3, .4)
    if f > 0: r = np.random.default_rng(3); [p.dot(p.S(a + .10 * math.sin(t * 21 + i), b + .10 * math.cos(t * 19 + i * 2))[0], 7, RED, f, 2) for i, (a, b) in enumerate(zip(r.uniform(-3, 7.2, 70), r.uniform(.3, 5.6, 70))) if b < float(body(a, 4)) - .5]
    p.tg('liq', (3.4, -1.4), 'liq+.1', 'fix-.5'); p.dust(T_('go') + .4, [(x, 7 + .5 * i, .6 + .3 * i) for i, x in enumerate((0, -2, -4, -6, -8))], 1.8, 1.6, 5, 70, (.80, .74, .66)); [p.ar((a, b), (a + 2.6, b - .8), 'go+.3', 'fix-.5', RED, 22) for a, b in ((2.0, 3.6), (5.4, 2.6))]
    p.ar((-1.0, 7.6), (-7.4, 7.6), 'fix+.4', 'end+.1', GR, 20, .1, .8); p.tg('beach', (-3.8, 8.7), 'fix+.5', 'end+.1'); p.lab('drain', (.12, 8.6, .22), (8.2, -1.5), 'drain+.5', 'end+.1'); f = FD('drain+.7', 'end+.2', .4); p.flow(p.S([-1.4, 9.4, 10.2], [.40, .20, .03], .16), 9, .3, 7, BLUE, f); p.lab('sens', (.12, 4.4, 4.0), (7.4, 6.6), 'sens+.3', 'end+.1'); [p.waves((.12, (7.6, 4.4, .9)[i], (2.0, 4.1, 7.5)[i]), FD('sens+.3', 'end+.1'), BLUE, 60) for i in range(3)]
