"""Why do Arctic houses stand on legs? Permafrost, thaw below a warm floor, air gap, piles, heat pipes."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['frozen'] = flat('c_frozen', '#a3b8c9', .8, .12, .6, 0, .25, 2.); C['tundra'] = flat('c_tundra', '#b9c58f', .95, .14, .5); C['iceb'] = flat('c_iceb', '#dff1fb', .25)
else: from ov import *
FILE = '41_permafrost_house'; SEED = 41; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, ZA, GAP, LEG = -10.2, 10.2, 12., -9.4, -1.8, 1.6, -6.6
LABELS = dict(act=('Thaws every summer', 'or'), perm=('Frozen all year', 'blue'), heat=('Heat', 'red'), mud=('Water and mud', 'red'), air=('Cold air', 'blue'), stay=('Stays frozen', 'gr'), grip=('Held by frozen soil', 'navy'), pipe=('Heat pipe', 'navy'), out=('Heat goes out', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.3, 20.8), (0, -2.0, 14.2), top=[(-3, 0, 6.5)], cy=1060)
    t = hook(s, "This house stands on legs, | and icy air blows under it. | On purpose.", 'Why do Arctic houses<br>stand on legs?', air=(1, 0))
    t = beat(s, t, 'Under the grass', 'Frozen ground', "Up here, the ground stays frozen all year. | Only the top layer thaws in summer.", 'B', perm=(0, .5), act=(1, 0))
    t = beat(s, t, 'The problem', 'A warm floor', "Now put a warm house right on it. | Its heat leaks down, | and the ice begins to melt.", sit=(0, -.1), heat=(1, 0), melt=(2, -.6))
    t = beat(s, t, 'And then', 'The house sinks', "Ice turns into water and mud, | and the house sinks, | and cracks.", mud=(0, .2), sink=(1, -.2), crack=(2, 0)); t = max(t, s.E['sink'] + 2.0)
    t = beat(s, t, 'The idea', 'Lift the house', "So engineers lift the house up. | Winter air flows under the floor, | and the ground stays frozen.", lift=(0, .1), wind=(1, 0), stay=(2, 0))
    t = beat(s, t, 'The legs', 'Deeper than the thaw', "The legs reach far below the layer that thaws, | where frozen soil holds them tight.", 'C', deep=(0, .4), grip=(1, 0))
    t = beat(s, t, 'Extra help', 'Pipes that cool', "Some buildings also use metal pipes | that carry heat out of the ground, | all winter long.", 'B', pipe=(0, .2), out=(1, 0))
    close(s, t, "To keep the house warm, | keep the ground cold.", 'Keep the<br>ground cold')
    pops(s, 'act sit lift pipe'); s.sound('water', s.E['air'] - .6, 3.5, -46); s.sound('water', s.E['melt'], 3.2, -44); s.sound('rumble', s.E['sink'], 1.6, .30); s.sound('water', s.E['wind'], 4, -45)


def low(): return POP('sit', .5) * (1 - Z('lift', .9)) if not HK() else 0.             # 1 = house on the ground
def melt(): return ez(NOW[0], T_('melt'), T_('sink') + 1.6 - T_('melt')) * (1 - Z('lift+.2', 1.1))
def sag(): return Z('sink', 1.7) * (1 - Z('lift', .8))
def hz(): return mix(GAP, .36, low()) - 1.05 * sag()
def th(): return -.075 * sag()


def build():
    global G, h, legs, bulb, ice, tp, steps
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(ZA, .10)], ['soil', 'frozen'], ZB, tops=['tundra', 'white'], topm=lambda x, y: np.where(fbm(x * .3 + 4, y * .3, 3, 9) > .06, 1, 0))
    h = house('h', 7.2, 6.6, 3.3, 'terra', 'slate'); d = B().box((0, 0, -.16), (7.5, 6.9, .34), C['wood']).build('deck', h); h.location = (-3.75, 0, GAP); b = B(); [b.box((-.4 - .0 * k, 3.75 + .32 * k, -.30 - .32 * k), (1.3, .34, .12), C['wood']) for k in range(5)]; steps = b.build('steps', h); steps.location.x = 3.2
    legs = [pilerow(f'leg{i}', y, .21, LEG, GAP - .3, 7.6, 3.3, 'wood') for i, y in enumerate((-2.5, 0, 2.5))]; a = np.linspace(math.pi, 2 * math.pi, 40); bulb = add('bulb', nmesh('bulb', [(0, 0, 0)] + [(0, math.cos(q), math.sin(q)) for q in a], [(0, i, i + 1) for i in range(1, 40)], [C['void']])); r = np.random.default_rng(3); m = B().ball((0, 0, 0), 1., C['iceb'], 20, 10).mesh('ice'); ice = []
    while len(ice) < 30:
        y, z = r.uniform(YL + .8, YH - .8), r.uniform(ZB + .5, ZA - .5)
        if any(abs(z - b_) < .5 and abs(y - a_) < 1.7 for _, a_, b_, _ in ice): continue
        o = add('ice', m); q = r.uniform(.45, .95); o.location = (0, y, z); ice.append((o, y, z, q))
    b = B(); b.cyl((0, 0, LEG + 1), (0, 0, 3.3), .13, C['rail'], 16); [b.cyl((0, 0, z), (0, 0, z + .07), .42, C['rail'], 20) for z in np.arange(1.3, 3.2, .26)]; q = b.mesh('tp'); tp = [add('tp', q) for _ in range(4)]; G.plants('f -10.6 -9.0 .42, f -9.4 8.8 .5, f -10.8 6.9 .36, t -6.8 -9.2 .5, s -4.6 9.3 .4')
    G.stones(16, lambda y, z: z < ZA + .2, (.12, .26))


def pose(t):
    s, m = sag(), melt(); G.cut(sink=(lambda y: 1.05 * s * np.exp(-(y / 4.0) ** 4)) if s > .001 else 0.); h.location.z = hz(); h.rotation_euler.x = th(); u = low(); grow(steps, 1 - u)
    k = 1 if HK() else (1 - Z('sit', .4)) if t < T_('lift') else Z('lift+.6', 1.0)
    for o in legs: axis_(o, k); o.location.z = hz() - .3 + .0
    vis(bulb, m > .02); bulb.location = (.018, 0, -.30); bulb.scale = (1, max(.02, 5.0 * m), max(.02, 5.2 * m))
    for o, y, z, q in ice: d = math.hypot(y / 5.0, z / 5.4); grow(o, q * (1 - c01((m - d) / .10 + .5) if m > .02 else q / q)); o.scale = (o.scale[0] * .25, o.scale[1], o.scale[2] * .22)
    for i, o in enumerate(tp): kk = POP(f'pipe+{.15 * i:.2f}', .5) if not HK() else 0; vis(o, kk > .02); o.location = ((0, 0, -5.4, -5.4)[i], (-4.9, 4.9, -4.9, 4.9)[i], 0); o.scale = (max(kk, .02),) * 3


def overlay(p):
    t = p.t; s, m = sag(), melt(); z0 = hz()
    f = max(FD('air-.4', 'rew+.2', .5), FD('wind-.2', 'pipe-.3', .5)) * (1 - low())
    for i, z in enumerate((.35, .75, 1.1)): p.stream(p.S([-8.6, -4, 0, 4, 8.6], [z + .1, z, z, z, z + .1], .3), 6, .30, 90, 6, (.42, .74, .97), f, .35 * i)
    p.tg('air', (-7.0, 1.9), 'wind', 'grip-.3', .3); p.tg('perm', (-5.6, -6.9), 'perm', 'sit')
    p.tg('act', (-5.6, -.95), 'act', 'heat-.1'); f = FD('act', 'heat-.1', .4); y = np.linspace(YL, YH, 40); p.line(p.S(y, wave(ZA, .10)(y)), OR, 6, f, (18, 13))
    a, b = 'heat', 'mud+.3'; p.ars([((y, -.5), (y, -2.6)) for y in (-2.4, 0, 2.4)], a, b, RED, 20); p.tg('heat', (4.6, -1.4), 'heat+.2', b); p.lab('mud', (.1, 1.2, -3.4), (6.2, -6.2), 'mud', 'lift+.2')
    if s > .05:
        c, k = math.cos(th()), math.sin(th()); q = np.array([(-1.3, 3.2), (-1.0, 2.5), (-1.45, 1.8), (-1.0, 1.0), (-1.25, .3)]); q = np.stack([q[:, 0] * c - q[:, 1] * k, q[:, 0] * k + q[:, 1] * c + z0], -1); f = FD('crack', 'lift+.3', .1); p.crack(p.S(q[:, 0], q[:, 1], -.1), eo(t, T_('crack'), .7), f, NAVY, 8)
    a = p.S([-4, 4], [-3.4, -3.4]); p.tg('stay', (0, -3.6), 'stay', 'deep-.2'); f = FD('deep', 'pipe-.3', .4); p.line(p.S(y, wave(ZA, .10)(y)), OR, 6, f, (18, 13)); p.tg('act', (4.7, -.9), 'deep+.1', 'pipe-.4')
    if (f := FD('grip', 'pipe-.3')) > 0: [p.arrow(*p.S([y + s_ * 1.0, y + s_ * .30], [z, z]), BLUE, 13, f * eo(t, T_('grip') + .06 * i, .4), 2.4) for i, z in enumerate((-3.2, -4.4, -5.6)) for y in (-2.5, 0, 2.5) for s_ in (-1, 1)]
    p.tg('grip', (0, -7.7), 'grip+.3', 'pipe-.3'); p.lab('pipe', (.1, 4.9, .6), (7.0, 5.2), 'pipe+.5', 'end')
    if (f := FD('out', 'end+.3', .4)) > 0: [p.flow(p.S([y, y], [-5.2, 3.0], .2), 7, .35, 8, RED, f, True, .5 * i) for i, y in enumerate((-4.9, 4.9))]; [p.arrow(*p.S([y, y], [3.5, 5.0]), RED, 16, f) for y in (-4.9,)]; p.tg('out', (-6.6, 5.6), 'out+.2', 'end+.1')
