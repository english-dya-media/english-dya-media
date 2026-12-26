"""What keeps a landfill from leaking? Clay, plastic sheet, drainage gravel, cap, gas wells, monitoring wells."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['waste'] = flat('c_waste', '#7f7466', .95, .20, 1.6, 0, .4, 5.)
else: from ov import *
FILE = '42_landfill'; SEED = 42; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB, WT = -11.4, 11.4, 12.4, -9.6, -7.4
base_ = lambda y: np.interp(np.abs(y), [0, 5.6, 9.2, 12], [-4.3, -4.0, 0, 0])
Y = np.concatenate([np.linspace(-9.2, -5.4, 16), np.linspace(-5, 5, 21), np.linspace(5.4, 9.2, 16)])
def lev(d): return np.minimum(np.interp(np.abs(Y), [0, 5.6, 9.2], [-4.3, -4.0, 0]) + d * np.interp(np.abs(Y), [5.6, 9.2], [1, .25]), np.where(np.abs(Y) < 9.0, 9, .25 * d))
def band(a, b): return list(zip(Y, lev(a))) + list(zip(Y, lev(b)))[::-1]
hill = lambda y: 3.5 * np.cos(np.clip(np.abs(y) / 9.0, 0, 1) * math.pi / 2) ** .9
LABELS = dict(dirty=('Dirty water', 'or'), clay=('Thick clay', 'navy'), sheet=('Plastic sheet, 2 mm', 'navy'), stop=('Almost nothing gets through', 'gr'), grav=('Gravel with pipes', 'navy'), treat=('To treatment', 'or'), lid=('The lid', 'gr'), gas=('Gas', 'or'), power=('Electricity', 'navy'), well=('Test well', 'blue'), gw=('Clean groundwater', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.4, 22.6), (.4, -3.1, 11.4), top=[(-6, 0, 5)], cy=1060)
    t = hook(s, "This green hill is full of garbage. | So why is the water below it still clean?", 'What keeps a landfill<br>from leaking?', gw=(1, .3))
    t = beat(s, t, 'The danger', 'Rain', "Rain runs down through the waste, | and turns into a dirty liquid.", 'B', rain=(0, -.2), dirty=(1, 0))
    t = beat(s, t, 'At the bottom', 'First, clay', "So the bottom is built like a sandwich. | First comes a thick layer of packed clay.", 'C', low=(0, -.75), clay=(1, 0))
    t = beat(s, t, 'On top of it', 'A plastic sheet', "Then a plastic sheet, | only two millimeters thick. | Together, they stop almost everything.", sheet=(0, .2), stop=(2, 0))
    t = beat(s, t, 'And then', 'A way out', "Above them, gravel and pipes collect the dirty water, | and send it to treatment.", grav=(0, .3), treat=(1, 0))
    t = beat(s, t, 'When it is full', 'A lid', "When the site is full, it gets a lid: | clay, plastic, soil, and grass. | Now the rain stays out.", 'B', lid=(1, -.5), dry=(2, 0))
    t = beat(s, t, 'From the waste', 'Gas', "Rotting waste makes gas. | Wells collect it, | and it can even make electricity.", gas=(0, .2), wells=(1, 0), power=(2, .2))
    t = beat(s, t, 'For decades', 'Keep watching', "And test wells around the site | check the groundwater, | for decades.", test=(0, .1), ok=(1, .4))
    close(s, t, "The hill can be green, | because the bottom is tight.", 'It all depends<br>on the bottom')
    pops(s, 'clay sheet grav lid wells power test'); s.sound('rain', s.E['rain'], s.E['clay'] - s.E['rain'] - .5); s.sound('water', s.E['dirty'], 2.6, -44); s.sound('water', s.E['treat'], 2.4, -42)


def lidk(): return 1 - Z('rew', .8) if HK() else Z('lid', 1.3)


def build():
    global G, cap, capg, gw, plantr, tw, trees, pipes, trk
    ys = grid(YL, -9.2, -5.6, 5.6, 9.2, YH, step=.4); G = Ground(ys, W, [wave(-6.2, .14)], ['soil', 'sand'], ZB, surf=base_)
    e = lambda n, a, b_, x, m, k=None: layer(n, Y, a, b_, m, x, -W + .02, k); e('clay', lev(0), lev(.85), .02, 'clay'); e('sheet', lev(.85), lev(.98), .03, 'black'); e('grav', lev(.98), lev(1.5), .025, 'white')
    e('waste', lev(1.5), np.maximum(hill(Y), lev(1.5)), .02, 'waste'); y = np.linspace(-9.1, 9.1, 60); h_ = hill(y); cap = layer('cap', y, h_, h_ + .42, 'clay2', .03, -W + .02, 'soil'); capg = layer('capg', y * 1.02, h_ + .40, h_ + .72, 'topsoil', .035, -W + .02, 'grass')
    r = np.random.default_rng(6); b = B(); n = 0; cl = [C[k] for k in ('white', 'red', 'blue', 'yellow', 'green', 'terra', 'slate', 'cream', 'black')]
    while n < 260:
        y, z = r.uniform(-7.6, 7.6), r.uniform(-2.6, 3.0); lo = float(np.interp(abs(y), [0, 5.6, 9.2], [-2.7, -2.4, .4])); 
        if not lo + .15 < z < float(hill(y)) - .25: continue
        b.box((-.02, y, z), (.12, r.uniform(.12, .5), r.uniform(.08, .26)), cl[r.integers(9)], Matrix.Rotation(r.uniform(0, 3.1), 3, 'X')); n += 1
    b.build('bits'); b = B(); [b.cyl((.06, y, -2.98 - .04 * (abs(y) < 1)), (-W + .1, y, -2.98), .19, C['yellow'], 18) for y in (-4.4, 0, 4.4)]; b.build('pipes')
    pipes = []
    for y in (-3.4, 3.4): q = B(); z = float(hill(y)); q.cyl((.05, 0, -1.6), (.05, 0, z + 1.6), .13, C['rail'], 14); q.cyl((.05, 0, z + 1.5), (.05, 0, z + 1.75), .24, C['red'], 14); o = q.build('gw'); o.location.y = y; pipes.append(o)
    plantr = tower('pw', 2.6, 2.4, 1.9, 'sky', 1, 2, 2, 'slate', hut=False); plantr.location = (-3.2, 10.1, 0); tw = []
    for y in (-10.4,): q = B(); q.cyl((.02, 0, -8.6), (.02, 0, .7), .12, C['blue'], 14); q.cyl((.02, 0, .65), (.02, 0, .85), .2, C['navy'], 14); o = q.build('tw'); o.location.y = y; tw.append(o)
    trees = [plant(k, x, y, float(hill(y)) + .70, s_) for k, x, y, s_ in (('a', -6.4, -4.6, .5), ('c', -9.4, 1.6, .45), ('s', -3.2, 5.2, .6), ('b', -10.2, 5.4, .5), ('t', -4.6, -1.4, .6))]; G.plants('a -10.8 -10.4 .6, f -7.6 -10.7 .5, s -5.4 10.9 .5')
    G.stones(20, lambda y, z: abs(y) < 10.9 and z > float(base_(y)) - .5, (.14, .36)); trk = Tipper('trk', M['white'], M['orange'])


def pose(t):
    k = lidk()
    for o in (cap, capg): vis(o, k > .02); o.scale = (1, max(k, .02), 1)
    for o in trees: grow(o, o['s'] * (1 - Z('rew', .5) if HK() else POP('dry-.3', .6)))
    for i, o in enumerate(pipes): axis_(o, 1 - Z('rew', .5) if HK() else POP(f'wells+{.15 * i}', .5))
    grow(plantr, 1 - Z('rew', .5) if HK() else POP('power-.5', .5)); axis_(tw[0], 1 - Z('rew', .5) if HK() else Z('test', .8)); u = 0 if HK() else IO('rain-.2', 'low-.1', .4, .35); trk.pose(-6.0, .2, 3.36, math.pi / 2, .5 * Z('rain+.6', 1.), .8 * (1 - Z('rain+1', 1.2))); machine(trk.root, u * .42)


def overlay(p):
    t = p.t; y = np.linspace(YL, YH, 60); p.water(y, np.full(60, WT), 1., 2.2, ZB, None, .10, .03, .8); f = FD('gw', 'rew+.3', .3); p.tg('gw', (0, -8.6), 'gw', 'rain')
    p.rain(FD('rain', 'low', .4, .35), (-W + .5, .2, YL + .4, YH - .4), 8.5, lambda q: float(hill(q)) if abs(q) < 9 else 0., 110)
    f = FD('dirty', 'lid', .5, .4) * (1 - .0); BR = (.62, .42, .12); [p.stream(p.S([a, a + .3, a - .2, a + .1], [float(hill(a)) - .2, 1.2, -.9, -2.5], .12), 4, .20, 60, 8, BR, f, .3 * i) for i, a in enumerate((-6, -4.4, -2.8, -1.2, .4, 2.0, 3.6, 5.2))]
    p.lab('dirty', (.1, 2.0, -1.0), (5.0, 5.6), 'dirty+.2', 'low+.1')
    def hl(a, b, on, off_, col): f = FD(on, off_, .3, .3); f > 0 and p.poly(p.S(*np.array(band(a, b)).T, .1), col, .35 + .15 * math.sin(t * 5), col, 6, f)
    hl(0, .85, 'clay', 'sheet-.2', OR); hl(.85, .98, 'sheet', 'grav-.2', RED); hl(.98, 1.5, 'grav', 'lid-.4', GR); p.lab('clay', (.1, -1.6, -3.85), (-2.2, -5.3), 'clay+.1', 'grav-.2'); p.lab('sheet', (.1, 1.4, -3.32), (2.6, -.7), 'sheet+.2', 'grav-.2'); p.tg('stop', (.7, -5.9), 'stop', 'grav-.2')
    p.lab('grav', (.1, 2.1, -2.95), (1.9, -.6), 'grav+.2', 'treat+1.2'); f = FD('treat', 'gas', .4, .4); [p.flow(p.S([a, 0, 4.4 if a > 0 else -4.4], [-2.98, -2.98, -2.98], .15), 8, .22, 9, BR, f, True, .5 * i) for i, a in enumerate((-5.0, 5.0))]; [p.ring((.1, a, -2.98), f, 26, OR, 7) for a in (-4.4, 0, 4.4)]; p.tg('treat', (0, -4.9), 'treat+.2', 'lid-.3')
    p.tg('lid', (0, 5.4), 'lid+.3', 'gas-.1'); p.rain(FD('dry-.2', 'gas+.2', .4, .4), (-W + .5, .2, YL + .4, YH - .4), 8.5, lambda q: float(hill(q)) + .7 if abs(q) < 9 else 0., 110, 5)
    f = FD('gas', 'test', .4, .4); [p.flow(p.S([a, a + (3.4 * np.sign(a) - a) * .7, 3.4 * np.sign(a), 3.4 * np.sign(a)], [-1.4, -.2, .8, float(hill(3.4)) + 2.6], .15), 6, .22, 7, YEL, f, True, .4 * i) for i, a in enumerate((-6, -1.6, 1.6, 6))]; p.lab('gas', (.1, -3.4, float(hill(3.4)) + 1.6), (-7.0, 6.6), 'wells+.2', 'test'); p.lab('power', (-2.0, 10.1, 1.6), (7.6, 5.0), 'power', 'test')
    p.lab('well', (.1, -10.4, .5), (-7.8, 4.4), 'test+.4', 'end'); p.ring((.1, -10.4, WT - .4), FD('ok', 'end'), 34, BLUE, 7); p.ok((-8.6, WT - .6), 'ok+.2', 'end', True, 30); p.tg('gw', (-4.6, -8.5), 'ok', 'end')
