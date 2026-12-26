"""Collapsible loess: wind-blown dust with glued grains and air, stands vertical when dry, collapses when wet; dynamic compaction or pre-wetting; tight pipes."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['loess'] = flat('c_loess', '#e0c07e', .95, .10, .8); C['loess2'] = flat('c_loess2', '#cfae6c', .95, .10, .8)
else: from ov import *
FILE = '114_ground_that_melts'; SEED = 114; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -9.4; YC, ZV, ZL = -5.6, -5.2, -6.6; YP, ZP = 5.0, -1.5; YHS = 1.7
def base0(y): y = np.asarray(y, float); return np.where(y < YC, ZV, 0.)
LABELS = dict(wind=('Dust from the wind', 'or'), glue=('Glued together', 'navy'), air=('Lots of air', 'blue'), wall=('Dry: it stands', 'gr'), leak=('A pipe leaks', 'blue'), diss=('The glue is gone', 'red'), sink=('50 cm in a few hours', 'red'), pound=('Pound it', 'or'), soak=('Or soak it', 'blue'), tight=('Keep it dry', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 20.0), (1.6, -2.2, 11.8), top=[(-4, 2, 4.8)], cy=1080, az=-34)
    t = hook(s, "This house stood here for ten years. | Then a water pipe broke, | and the ground just melted.", 'The ground<br>that melts')
    t = beat(s, t, 'What is loess?', 'Dust from the wind', "This ground is called loess. It's dust, | blown here by the wind. | The grains are only glued together, with a lot of air in between.", 'C', wind=(1, 0), glue=(2, .2), air=(2, 1.7)); t = max(t, s.E['air'] + 1.6)
    t = beat(s, t, 'As long as it is dry', 'It stands like a wall', "When it's dry, it's strong. | It can stand as a steep wall for a hundred years.", 'B', wall=(1, 0)); t = max(t, s.E['wall'] + 2.0)
    t = beat(s, t, 'But then', 'Water gets in', "But when water gets in, the glue dissolves. | The grains fall into the empty space, | and the ground sinks, within hours.", 'C', leak=(0, 0), diss=(0, 1.8), sink=(2, 0)); t = max(t, s.E['sink'] + 2.6)
    t = beat(s, t, 'What helps', 'Let it fall before you build', "So you let it collapse before you build. | You drop a heavy weight on it, again and again, | or you soak it with water.", 'B', pound=(1, 0), soak=(2, 0)); t = max(t, s.E['soak'] + 2.6)
    t = beat(s, t, 'And later', 'Keep the water away', "And later, every pipe and every gutter | has to stay tight.", tight=(1, 0)); t = max(t, s.E['tight'] + 1.7)
    close(s, t, "Dry, it's a wall. | Wet, it's only dust.", 'Dry, it is a wall.<br>Wet, it is dust.')
    pops(s, 'wind glue air wall leak diss sink pound soak tight'); s.sound('water', s.E['leak'], 4.0, .30); s.sound('rumble', s.E['sink'], 2.2, .60); [s.sound('rumble', s.E['pound'] + .45 + 1.05 * i, .5, .70, i) for i in range(3)]; s.sound('water', s.E['soak'], 2.0, .26)


def wet():
    if HK(1.): return 1 - Z('rew', .8)
    return (Z('leak+.2', 4.2) if ON('leak+.2') else 0.) * (1 - (Z('pound-1.4', .5) if ON('pound-1.4') else 0.))
def col_():
    if HK(1.): return 1 - Z('rew', .8)
    return (.18 * Z('diss', 1.6) + (.82 * Z('sink-.1', 1.8) if ON('sink-.1') else 0.) if ON('diss') else 0.) * (1 - (Z('pound-1.4', .5) if ON('pound-1.4') else 0.))
HIT = [0., 1.05, 2.10]
def pnd():                                                                            # how far the open field is pounded / soaked down
    if HK() or not ON('pound'): return 0.
    return .26 * sum(c01((NOW[0] - T_('pound') - .45 - h) / .12) for h in HIT) + (.42 * Z('soak+.3', 2.0) if ON('soak+.3') else 0.)
def bowl(y): return 1.15 * col_() * np.exp(-((np.asarray(y, float) - YP + .9) / 2.7) ** 2)


def build():
    global G, hs, pip, crn, wgt, ppl, pud, fnc
    ys = np.unique(np.concatenate([grid(YL, (YC,), YH, step=.45), np.arange(-1.6, 10.1, .25)])); G = Ground(ys, W, [lambda y: np.minimum(base0(y), ZL + .12 * np.sin(np.asarray(y) * .7))], ['loess', 'clay2'], ZB, surf=base0, skin=.0, tops=['grass', 'loess2'], topm=None); G.stones(8, lambda y, z: z > ZL - .3, (.10, .26), z1=-7.0)
    hs = house('hs', 4.6, 4.4, 2.7, 'cream', 'roof'); hs = home(hs) if False else hs; pip = [B().cyl((-.05, a, ZP), (-.05, b, ZP), .24, C['blue'], 20).build(f'pi{i}') for i, (a, b) in enumerate(((YP - .5, YP + .25), (YP + .45, YH - .01)))]; crn = Crane('cr', M['yellow'], 9.5, 66); wgt = B().cyl((0, 0, 0), (0, 0, .75), .85, M['dark'], 28).cyl((0, 0, .75), (0, 0, .95), .3, C['red'], 16).build('wgt', None, .05); ppl = people(2)
    G.plants('a -10.6 -3.4 1.0, s -8.6 -2.4 .9, f -11.2 9.4 1.0, s -3.6 9.6 .8, s -2.0 -8.6 .8, t -7.4 -9.0 .9')


def pose(t):
    y = G.y_; b, d = bowl(y), pnd(); fld = np.where((y > -4.4) & (y < 8.4), np.clip((y + 4.4) / 1.4, 0, 1) * np.clip((8.4 - y) / 1.4, 0, 1), 0.) * d; mk = np.zeros_like(y); k = ON('pound') and not HK()
    if k: q = NOW[0] - T_('pound') - .45; mk = .50 * sum(c01((q - h) / .1) * np.exp(-((y - v) / .72) ** 4) for h, v in zip(HIT, (-1.2, 1.8, 4.8))) * (1 - (Z('soak+.2', 1.2) if ON('soak+.2') else 0.))
    G.cut(base0(y) - mk, sink=np.where(y > YC, b + fld, 0.), key=(round(float(b.sum()), 2), round(d, 3), round(float(mk.sum()), 2)), topm=lambda x, yy: np.where(yy < YC + .02, 0, np.where(k & (yy > -4.4) & (yy < 8.4) & (d > .02), 1, 0)))
    h_ = 1. if HK() or not ON('pound-1.2') else (1 - Z('pound-1.2', .5) if not ON('tight-.6') else POP('tight-.6', .7)); th = math.atan(float(bowl(YHS + 2.0) - bowl(YHS - 2.0)) / 4.); hs.rotation_euler.x = -th; hs.location = (-3.4, YHS, -float(bowl(YHS)) - .04 - (d if ON('tight-.6') else 0.)); grow(hs, h_)
    for i, o in enumerate(pip): o.location.z = -float(bowl(YP)) * (.35 if i == 0 else .15) - (d if ON('tight-.6') else 0.); vis(o, HK() or not ON('pound-1.0') or ON('tight-.4')); o.location.y = (.2 if i == 0 else 0.) * (1 if ON('tight-.4') or (not HK() and not ON('leak')) else 0)
    c = IO('pound-.7', 'tight-.4', .5, .4) if ON('pound-.7') and not HK() else 0.; q = (NOW[0] - T_('pound') - .45) if k else -.6; j = min(2, max(0, int(math.floor((q + .60) / 1.05)))); u = (q - HIT[j]); v = (-1.2, 1.8, 4.8)[j]; z = 5.6 - .5 * 38 * max(0, u + .55) ** 2 if u < 0 else 0.; z = max(z, -d - .5 * (u >= 0)) if u < .35 else mix(-d - .5, 5.6, c01((u - .35) / .5)); z = 5.6 if q > 3.1 else z; crn.pose(-7.4, v, 0, 0., .95 * c); crn.k = 1. if c > .95 else 0.; wgt.location = (-1.3, v, z - .1); grow(wgt, c); crn.hang((-1.3, v, z + .8), c > .95)
    put(ppl[0], -1.6, 8.9, 0, -1.2, 1.); put(ppl[1], -1.4, -7.4, ZV, .6, 1.)


GR_ = None
def overlay(p):
    global GR_
    t = p.t; X = .10; w, c = wet(), col_(); b = float(bowl(YP)) if c > 0 else 0.
    if w > .02: v = np.linspace(0, 2 * math.pi, 60); p.poly(p.S(YP - .3 + 3.4 * w * np.cos(v), np.minimum(ZP - b * .2 - 1.1 * w + (1.4 + 2.4 * w) * .9 * np.sin(v), -bowl(YP - .3 + 3.4 * w * np.cos(v)) - .02), X), (.20, .46, .80), .42 * min(1, w * 3), None, 0, 1.); p.flow(p.S([YP + .35, YP + .3, YP - .4], [ZP, ZP - 1.0, ZP - 2.8], X), 9, .6, 10, BLUE, min(1, w * 3) * (1 if ON('leak') or HK() else 0))
    f = FD('wind-.2', 'glue+.2')
    if f > 0: r = np.random.default_rng(3); [p.line(p.S([y, y + .5], [z, z + .02], X), (.80, .62, .30), 5, .8 * f, None, 0) for y, z in zip((r.uniform(-12, 12, 60) + t * 6) % 24 - 12, r.uniform(.6, 4.4, 60))]
    p.tg('wind', (3.4, 3.4) if False else (4.2, 4.0), 'wind', 'wall-.8'); f = (FD('glue-.6', 'wall-.8') + (FD('leak+.8', 'pound-1.2') if ON('leak+.8') else 0.)) if not HK() else 0.
    if f > 0:
        GR_ = GR_ or packs(200, 21, 8, 2.95); L_, D_ = GR_; cx, cy, R = 262., 1190., 200.; k = c01((NOW[0] - T_('sink')) / 1.4) if ON('sink') else 0.; q = mix(L_, D_, k * k); lens(p, cx, cy, R, f, (.80, .90, .97)); g = 1 - (Z('diss-.3', 1.6) if ON('diss-.3') else 0.)
        if g > .02: [p.line([(cx + a[0], cy + a[1]), (cx + b_[0], cy + b_[1])], (.45, .27, .12), 9 * g, f * g, None, 0) for i, a in enumerate(L_) for b_ in L_[i + 1:] if math.hypot(a[0] - b_[0], a[1] - b_[1]) < 21 * 3.45]
        if g < .98 and k < .98: r = np.random.default_rng(2); [p.dot((cx + R * .85 * math.sqrt(u) * math.cos(v), cy + R * .85 * math.sqrt(u) * math.sin(v)), 7, BLUE, f * (1 - g)) for u, v in zip(r.uniform(0, 1, 36), r.uniform(0, 6.28, 36))]
        for (x, z) in q: v = np.linspace(0, 2 * math.pi, 12); p.poly(np.stack([cx + x + 20 * np.cos(v), cy + z + 17 * np.sin(v)], -1), (.88, .74, .46), 1., (.55, .42, .20), 3, f)
        for n, a, b_ in (('glue', 'glue', 'air'), ('air', 'air', 'wall-.8'), ('diss', 'diss', 'pound-1.2')): p.tag(n, (cx, cy - R - 42), FD(a, b_), T_(a)) if ON(a) else None
    p.tg('wall', (-8.4, -2.0), 'wall', 'leak-.8'); f = FD('wall', 'leak-.8')
    if f > 0: p.line(p.S([YC - .06] * 2, [ZV + .1, -.1], X), GR, 13, f, None, 4)
    p.tg('leak', (7.6 if False else 6.0, 1.6), 'leak', 'sink'); p.tg('sink', (5.4, 2.0), 'sink+.2', 'pound-1.2'); [p.ar((y, 1.2), (y, -.3), 'sink', 'pound-1.2', RED, 17, X) for y in (4.0, 5.8)]; p.tg('pound', (-5.8, 3.6), 'pound+.2', 'soak+.1'); f = FD('soak', 'tight-.6')
    if f > 0: d = pnd(); r = np.random.default_rng(4); [p.flow(p.S([v, v + .1, v], [1.4 - d, -.2 - d, -4.4], X), 9, .34, 8, BLUE, f, ph=.23 * i) for i, v in enumerate(np.linspace(-3.0, 7.2, 8))]
    p.tg('soak', (-5.8, 3.6), 'soak+.2', 'tight-.5'); p.tg('tight', (6.4, 1.8), 'tight', 'end+.2'); p.ok((YP + .4, ZP - .9), 'tight+.2', 'end+.2')
