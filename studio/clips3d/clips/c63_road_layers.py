"""Road structure: wheel load on asphalt, crushed stone, gravel and sand, soil; load spread; water in the base gives a rut; ditches."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['base'] = flat('c_base', '#aeb4b8', .95, .20, 2.6, 0, .55, 8.); C['subb'] = flat('c_subb', '#d9bf86', .95, .14, 2.0, 0, .45, 7.)
else: from ov import *
FILE = '63_road_layers'; SEED = 63; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 12.4, -6.6; LV = [0., -.42, -1.22, -2.12]; WY = [.55, 2.75]; YC_ = 1.65     # undersides of the layers; the wheels of the truck
LABELS = dict(wheel=('5 tons', 'red'), asph=('Asphalt, about 15 cm', 'navy'), base=('Crushed stone, 25 cm', 'navy'), subb=('Gravel and sand, 35 cm', 'navy'), soil=('The soil', 'navy'), p1=('100 %', 'red'), p2=('30 %', 'or'), p4=('5 %', 'gr'), wat=('Water gets in', 'blue'), rut=('A rut', 'red'), dit=('Ditch', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.9, 20.4), (1.0, -1.2, 10.4), top=[(-6, 0, 4.4)], cy=1060)
    t = hook(s, "You only see the black top. | The real road is hidden below it.", 'What is under<br>the asphalt?')
    t = beat(s, t, 'The problem', 'Five tons on a plate', "A truck wheel presses five tons | on a spot the size of a dinner plate.", 'C', wheel=(0, .4))
    t = beat(s, t, 'The top layer', 'Asphalt', "Asphalt keeps the rain out, | and bends a little under every wheel.", 'B', asph=(0, .1))
    t = beat(s, t, 'Below it', 'Crushed stone', "Then comes crushed stone. | Its sharp edges lock together, | and spread the load.", base=(0, .1))
    t = beat(s, t, 'Further down', 'Gravel and sand', "Then gravel and sand. | They let the water out, | and keep the frost away.", subb=(0, .1), soil=(2, .4)); t = max(t, s.E['soil'] + 1.3)
    t = beat(s, t, 'Together', 'Almost nothing left', "Layer by layer, the load spreads out. | When it reaches the soil, | only a twentieth of the pressure is left.", 'C', shut=(0, -.6), bulb=(0, .5), p4=(1, .1))
    t = beat(s, t, 'What ruins it', 'Water', "But if water gets in through a crack, | the stones lose their grip, | and the wheels press a rut.", wat=(0, .5), rut=(2, 0)); t = max(t, s.E['rut'] + 1.5)
    t = beat(s, t, 'So', 'Give it a ditch', "That's why every good road | has a ditch on each side.", 'B', dit=(0, .3), dry=(1, 0))
    close(s, t, "A road isn't a black line. | It's a machine that spreads the load.", 'The road<br>is underneath')
    pops(s, 'wheel asph base subb soil p4 dit'); s.sound('rumble', s.E['wheel'] - .5, 1.6, .22); s.sound('rumble', s.E['shut'], .7, .3); s.sound('rain', s.E['wat'] - .4, 3.2, .18); s.sound('rumble', s.E['rut'], 1.2, .30); s.sound('water', s.E['dit'], 2.0, .16)


def lift(): return 0. if HK() else Z('asph-.3', 1.0) * (1 - Z('shut', .8))
def rutd(y):
    k = 0. if HK() else Z('rut', 1.6) * (1 - Z('dit-.5', .6)); return -.42 * k * sum(np.exp(-((y - w) / .52) ** 2) for w in WY) + .10 * k * sum(np.exp(-((y - w) / .3) ** 2) for w in (WY[0] - .95, YC_, WY[1] + .95))
surf = lambda y: np.interp(np.abs(y), [0, 5.0, 5.02, 5.6, 7.0, 7.6, 9.0, 12], [LV[3], LV[3], LV[3], -.55, -1.75, -1.75, -.25, -.1])


def build():
    global G, ly, tk, water, dash, ppl
    ys = grid(YL, (-5.01,), (5.01,), YH, step=.32); G = Ground(ys, W, [-4.4], ['soil', 'soil2'], ZB, surf=surf, skin=lambda y: np.where(np.abs(y) < 5.0, .02, .24), tops=['grass', 'soil'], topm=lambda x, y: np.where(np.abs(y) < 5.02, 1, 0)); G.stones(18, lambda y, z: z < -2.6, (.12, .30))
    def lay(n, a, b, w0, w1, mat):
        y = np.unique(np.concatenate([np.linspace(-w1, w1, 60), np.linspace(-.8, 4.2, 80)])); tp = np.interp(np.abs(y), [0, w0, w1 + .001], [a, a, b + .02]); return Soft(layer(n, y, 0 * y + b, tp, mat, .02, -W))
    ly = [lay('as', LV[0], LV[1], 4.0, 4.05, 'asph'), lay('ba', LV[1], LV[2], 4.3, 4.6, 'base'), lay('su', LV[2], LV[3], 4.7, 5.0, 'subb')]
    b = B(); [b.box((-1.1 - 2.8 * k, 0, .012), (1.5, .15, .02), C['line']) for k in range(4)]; [b.box((-W / 2 + .0, s * 3.75, .012), (W - .1, .13, .02), C['line']) for s in (-1, 1)]; dash = b.build('dash'); dash.parent = ly[0].o
    tk = Tipper('tk', C['blue'], C['yellow']); water = [slab(f'w{k}', a, b_, -1.75, -1.42, 'water', .01, -W, 'c') for k, (a, b_) in enumerate(((-7.62, -6.6), (6.6, 7.62)))]
    ppl = people(1); G.plants('f -9.6 -8.7 1.0, a -7.2 8.8 .85, s -3.0 -8.9 .8, t -2.2 8.9 .8, f -10.8 9.0 1.2, b -4.8 -8.6 .6')


def pose(t):
    u = lift(); d = (lambda y: rutd(y)); k = float(rutd(np.array([WY[0]]))[0])
    for i, (o, h) in enumerate(zip(ly, (2.7, 1.55, .62))): o.o.location.z = h * u; o.move(lambda V: np.column_stack([V[:, 0], V[:, 1], V[:, 2] + d(V[:, 1]) * np.interp(V[:, 2], [LV[3], LV[2], LV[1], 0], [0, .45, 1, 1])]))
    G.cut(None, dz=None) if False else None
    m = 1. if HK() else max(1 - Z('asph-.5', .45), Z('shut+.7', .5)); x = -3.6
    if HK(): x = -3.6
    elif ON('rew', 'wheel-.2'): x = -3.6
    machine(tk.root, m); tk.root.location = (x, YC_, .01 + min(0, k) * .9); tk.pose(x, YC_, .01 + min(0, k) * .9, math.pi, 0, 1.0); tk.root.scale = (max(m, .004),) * 3
    wl = 0. if HK() else IO('dit+.2', 1e6, .5, .1) if ON('dit') else 0.
    for o in water: vis(o, HK() or not ON('rew') or wl > .02); o.scale.y = max(.05, wl if not HK() else 1.)
    put(ppl[0], -1.6, -7.9, -.95, .4, 1.0)


def overlay(p):
    t = p.t; pl = lambda y0, y1, z0, z1, e0, e1: p.S([y0, y1, y1 + e1, y0 - e1], [z0, z0, z1, z1], .05)
    for w in WY: p.ar((w, 1.55), (w, .14), 'wheel', 'asph-.4', RED, 24); 
    p.tg('wheel', (YC_, 3.9), 'wheel+.1', 'asph-.4'); f = FD('wheel+.8', 'asph-.4')
    if f > 0:
        for w in WY: p.line(p.S([w - .42, w + .42], [.03, .03], .12), RED, 12, f)
    u = lift(); p.lab('asph', (.1, -3.0, -.2 + 2.7 * u), (-5.4, 5.1), 'asph+.5', 'shut-.3'); p.lab('base', (.1, 3.4, -.8 + 1.55 * u), (5.6, 3.9), 'base', 'shut-.3'); p.lab('subb', (.1, -3.8, -1.7 + .62 * u), (-5.2, 1.9), 'subb', 'shut-.3'); p.lab('soil', (.1, 1.5, -3.2), (5.2, -3.9), 'soil', 'shut-.3')
    f = FD('base+1.0', 'subb-.1')
    if f > 0:
        for w in (-2.2, 0, 2.2):
            for s_ in (-1, 0, 1): p.ar((w, 1.10), (w + .75 * s_, .52), 'base+1.0', 'subb-.1', OR, 12)
    f = FD('subb+1.0', 'shut-.2'); p.flow(p.S(np.linspace(-1, -5.3, 20), np.linspace(-.85, -1.5, 20), .1), 10, .4, 8, BLUE, f); p.flow(p.S(np.linspace(1, 5.3, 20), np.linspace(-.85, -1.5, 20), .1), 10, .4, 8, BLUE, f)
    a = FD('bulb', 'wat-.2')
    if a > 0:
        g = Z('bulb', 1.6); z0 = 0; zs = [0, LV[1], LV[2], LV[3], -3.6]; ex = [0, .20, .85, 1.75, 2.6]
        for i in range(4):
            if g * 4 > i:
                q = min(1, g * 4 - i); za, zb_ = zs[i], mix(zs[i], zs[i + 1], q); ea, eb = ex[i], mix(ex[i], ex[i + 1], q); y0, y1 = WY[0] - .42, WY[1] + .42; p.poly(p.S([y0 - ea, y1 + ea, y1 + eb, y0 - eb], [za, za, zb_, zb_], .06), [RED, OR, OR, GR][i], (.62, .52, .34, .30)[i], None, 0, a)
        p.tag('p1', p.S(YC_, .0 + LV[1] / 2, .1)[0], a * Z('bulb+.3', .2), T_('bulb+.3')); p.tag('p2', p.S(YC_, (LV[2] + LV[3]) / 2 + .1, .1)[0], a * Z('bulb+1.0', .2), T_('bulb+1.0'))
    p.tg('p4', (YC_, -2.95), 'p4', 'wat-.2'); p.rain(FD('wat-.4', 'dit-.4'), (-9, 9), 5.2, .1, 80) if False else None
    f = FD('wat', 'dit-.4'); p.crack(p.S([-.15, -.05, -.2, -.08], [.02, -.14, -.28, -.42], .08), Z('wat', .6), f, NAVY, 7); p.flow(p.S([-.1, -.12, .3, 1.2, 2.6], [.5, -.4, -.75, -.95, -1.0], .1), 12, .35, 9, BLUE, f); g = Z('wat+.4', 1.6); p.poly(p.S([-.1 - 1.2 * g, -.1 + 3.6 * g, -.1 + 3.6 * g, -.1 - 1.2 * g], [LV[1] - .02, LV[1] - .02, LV[2], LV[2]], .06), BLUE, .34, None, 0, f)
    p.tg('wat', (-2.6, .9), 'wat+.2', 'dit-.4'); p.tg('rut', (YC_ + 3.0, .85), 'rut+.4', 'dit-.4')
    p.tg('dit', (7.1, .6), 'dit+.2', 'end'); f = FD('dit+.4', 'end+.3'); [p.flow(p.S(np.linspace(s_ * 1.0, s_ * 6.7, 26), np.interp(np.linspace(1.0, 6.7, 26), [1, 4.9, 5.2, 6.7], [-1.5, -1.75, -1.75, -1.72]), .1), 12, .35, 8, BLUE, f) for s_ in (-1, 1)]
