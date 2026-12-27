"""Can a net carry a truck? Geogrid under a gravel road: ruts, interlock, load spread, tensioned membrane, aperture size."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '55_geogrid_road'; SEED = 55; FLOOR = -1.; TITLE_FRONT = True
YL, YH, W, ZB, HG = -9.4, 9.4, 12.4, -7.4, 1.05; Y1 = 1.18
SAY = {'geogrid': '[geogrid](/ʤˈiOɡɹˌɪd/)'}
LABELS = dict(soft=('Soft ground', ''), rut=('Deep ruts', 'red'), away=('Stones run away', 'red'), grid=('Geogrid', 'or'), lock=('Stones lock in', 'gr'), wide=('Load spreads', 'gr'), pull=('Pulls tight', 'or'), less=('Less gravel', 'gr'), small=('Too small: falls through', 'red'), fit=('Right size: locks', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.2, 18.6), (.9, -.1, 5.8, 13, 9), top=[(0, 0, 4.5)], cy=1060)
    t = hook(s, "Under this road lies a plastic net, | just a few millimeters thick. | Without it, | the truck would sink.", 'Can a net<br>carry a truck?')
    t = beat(s, t, 'Without it', 'Deep ruts', "On soft ground, gravel alone is not enough. | The wheels push the stones | down and sideways, | and deep ruts form.", 'B', soft=(0, .3), go=(0, .6), away=(2, -.1), rut=(3, 0)); s.ev(rutted=max(t, s.E['go'] + 4.2)); t = s.E['rutted'] + .3
    t = beat(s, t, 'With it', 'Roll out a net', "So first, a net is rolled out. | It is called a geogrid. | Then the gravel goes on top.", new=(0, -.5), grid=(0, .2), gravel=(2, 0))
    t = beat(s, t, 'Look closer', 'Stones lock in', "The stones fall into its openings, | and get stuck. | Now they can't slide away.", 'C', lock=(1, -.1), stay=(2, 0))
    t = beat(s, t, 'So', 'The load spreads', "The whole layer gets stiffer, | and spreads the load over a wider area.", 'B', go2=(0, -.6), wide=(1, 0))
    t = beat(s, t, 'And if it bends', 'It pulls back', "And where the ground still gives a little, | the grid pulls tight, | like a hammock.", ham=(1, 0))
    t = beat(s, t, 'One rule', 'It has to fit', "But the net has to fit the stones. | If they're too small, | they just fall through.", 'C', fit=(0, .3), small=(1, 0)); t += .5
    close(s, t, "The net doesn't carry the truck. | It keeps the stones together.", 'It keeps the<br>stones together')
    s.sound('rumble', s.E['go'], 3.4, .20); s.sound('rumble', s.E['go2'], 2.6, .16); pops(s, 'soft away grid lock wide ham fit small')


def net(): return HK() or ON('new+.4')
def rutd():
    if HK(): return .07
    return .95 * ez(NOW[0], T_('go'), T_('rutted') - T_('go')) * (1 - Z('new', .5)) if not net() else .16 * Z('ham-.4', .9) * (1 - Z('fit-.3', .4)) + .05 * Z('go2', 1.)
def rut(y): y = np.asarray(y, float); g = lambda q, s: np.exp(-((y - q) / s) ** 2); return rutd() * (g(Y1, .55) + g(-Y1, .55) - (.35 if not net() else 0) * (g(0, .4) + g(2.5, .5) + g(-2.5, .5)))
def under(y): y = np.asarray(y, float); g = lambda q, s: np.exp(-((y - q) / s) ** 2); w = .95 if net() else .62; return rutd() * (.75 if not net() else .9) * (g(Y1, w) + g(-Y1, w))
def edge(): return 5.6


def build():
    global G, gv, st, ng, trk, wk, nets, roll, big, sm_
    ys = np.unique(np.concatenate([grid(YL, YH, step=.35), np.linspace(-3.4, 3.4, 60)])); G = Ground(ys, W, [wave(-4.9)], ['clay', 'sand'], ZB, tops=['grass', 'soil2'], topm=lambda x, y: np.where(np.abs(y) < 6.4, 1, 0)); y = np.linspace(-edge(), edge(), 90); gv = Soft(layer('gv', y, 0 * y + .02, np.minimum(HG, (edge() - np.abs(y)) * .9 + .03), 'gravel', .02, -W + .02, 'gravel')); r = np.random.default_rng(4); me = [rock_mesh(f'gs{k}', k + 80) for k in range(4)]; [m.materials.__setitem__(0, C[('stone', 'rock', 'gravel', 'stone')[k]]) for k, m in enumerate(me)]; st = []
    for i in range(210):
        q = r.uniform(-edge() + .3, edge() - .3); h = min(HG, (edge() - abs(q)) * .9); z = r.uniform(.12, max(.13, h - .10)); s_ = r.uniform(.15, .27)
        if any((q - a) ** 2 + (z - b) ** 2 < (.42 * (s_ + c)) ** 2 * 2.4 for _, a, b, c in st): continue
        o = add('gs', me[i % 4]); o.rotation_euler = tuple(r.uniform(0, 6, 3)); o.location = (.02, q, z); o.scale = (s_ * .8, s_, s_); st.append((o, q, z, s_))
    b = B(); yy = np.linspace(-6.0, 6.0, 90)
    for x in np.arange(.05, -W, -.62): [b.box((x, (p + q) / 2, .05), (.10, q - p + .001, .05), C['black']) for p, q in zip(yy, yy[1:])]
    for q in np.arange(-6.0, 6.01, .5): b.box((-W / 2 + .04, q, .06), (W, .11, .07), C['black'])
    nets = Soft(b.build('net')); trk = Tipper('trk', M['white'], M['orange']); wk = people(1); roll = B().cyl((.05, 0, 0), (-W + .1, 0, 0), .34, C['black'], 22).build('roll'); G.plants('a -10.8 -8.4 .6, f -9.4 8.4 .6, s -5.0 -8.6 .7, a -10.8 7.6 .5, t -3.4 8.7 .6'); G.stones(18, lambda y, z: z > -1.1, (.12, .32))


def pose(t):
    u, r_ = under, rut; G.cut(sink=(lambda y: u(y)) if rutd() > .002 else 0.); k = 1. if HK(.3) else 1. if not ON('new+.05', 'gravel') else 0.; k = (1 - Z('new', .4)) if ON('new', 'new+.4') else Z('gravel-.1', 1.0) if ON('new+.4') else k; vis(gv.o, k > .02)
    def mv(V): top = V[:, 2] > .03; V[:, 2] = np.where(top, V[:, 2] * (1 if k >= 1 else k) - r_(V[:, 1]), V[:, 2] - u(V[:, 1])); return V
    gv.move(mv)
    for i, (o, q, z, s_) in enumerate(st):
        f = z / HG; j = 1 if k >= 1 else c01(k * 1.6 - .6 * (i % 10) / 10); sh = 0 if net() else rutd() * .55 * math.copysign(1, q - math.copysign(Y1, q)) * math.exp(-((abs(q) - Y1) / .8) ** 2) * (1 if abs(abs(q) - Y1) > .05 else 0); zz = max(z - float(r_(q)) * f - float(u(q)) * (1 - f), .1 - float(u(q))); grow(o, s_ * j); o.scale = (o.scale[0] * .8, o.scale[1], o.scale[2]); o.location = (.02, q + sh, zz + .9 * (1 - j))
    g = 1. if HK(.1) else 0. if HK() or not ON('new+.4') else Z('grid', 1.2); vis(nets.o, g > .02); nets.bend(lambda y: -u(y)); nets.o.scale = (1, max(g, .02), 1); nets.o.location.y = -6.0 * (1 - max(g, .02)); vis(roll, .02 < g < .99); roll.location = (0, mix(-5.8, 6.2, g), .36); roll.rotation_euler.x = -g * 30
    c = [(T_('go') + 1.05 * i) for i in range(4)] + [T_('go2') + 1.2 * i for i in range(8)]; m = 1. if HK(.0) else 0.; x = -3.4
    if HK(.6): m = 1 - Z('rew+.1', .4); x = -4.8 + .7 * min(t, 3.6)
    elif ON('go-.2', 'new-.1'): v = (t - T_('go')); m = IO('go-.2', 'new-.1', .3, .25); x = -5.2 + 1.9 * math.sin(v * 1.5 - 1.2)
    elif ON('go2-.2', 'fit-.3'): v = t - T_('go2'); m = IO('go2-.2', 'fit-.3', .3, .3); x = -5.2 + 1.7 * math.sin(v * .9 - 1.2)
    elif ON('end'): m = Z('end', .5); x = -4.4
    trk.pose(x, 0, HG - float(r_(Y1)) + .02, 0, 0, .9, True); machine(trk.root, m * .92); put(wk[0], -2.4, -7.6, .02, .8, 1.2)


def overlay(p):
    t = p.t; p.tg('soft', (-5.6, -2.6), 'soft', 'new'); f = FD('away', 'new', .2, .2); [p.arrow(*p.S([s_ * Y1 + d * .35, s_ * Y1 + d * 1.35], [.15, .55]), RED, 15, f) for s_ in (-1, 1) for d in (-1, 1)]; [p.arrow(*p.S([s_ * Y1] * 2, [-.35, -1.45]), RED, 18, f) for s_ in (-1, 1)]; p.tg('away', (0, -2.5), 'away+.1', 'rut+.1'); p.tg('rut', (0, -2.5), 'rut', 'new')
    p.lab('grid', (.1, -5.6, .06), (-6.2, -1.7), 'grid+.4', 'lock-.7'); c = [q for q in np.arange(-6, 6.1, .5) if -1.6 < q < 3.4]; f = FD('lock', 'go2-.2') + FD('fit', 'small-.1'); [p.glow(p.S([q, q], [0, .16]), OR, 9, f) for q in c]; f = FD('lock', 'go2-.3'); [p.arrow(*p.S([q + .25 + s_ * .55, q + .25 + s_ * .18], [.30, .30]), GR, 9, f * eo(t, T_('lock') + .05 * i, .3)) for i, q in enumerate(c[1:-1:2]) for s_ in (-1, 1)]; p.tg('lock', (.9, -.75), 'lock+.1', 'go2-.3')
    f = FD('wide', 'fit-.3', .3, .3); [p.arrow(*p.S([s_ * Y1 + d * .3, s_ * Y1 + d * (.3 + .55)], [.55, -.75]), GR, 14, f) for s_ in (-1, 1) for d in (-2.4, -1.2, 0, 1.2, 2.4)]; p.tg('wide', (0, -1.7), 'wide+.1', 'ham'); y = np.linspace(-3.6, 3.6, 40); p.glow(p.S(y, .05 - under(y)), OR, 9, FD('ham', 'fit-.3')); [p.ar((s_ * 3.4, .05), (s_ * 5.2, .05), 'ham', 'fit-.3', OR, 17) for s_ in (-1, 1)]; p.tg('pull', (0, -1.7), 'ham+.1', 'fit-.3')
    p.tg('fit', (.9, 1.5), 'fit', 'small'); f = FD('small', 'end+.1', .2, .3)
    if f > 0:
        r = np.random.default_rng(6); [p.dot(p.S(r.uniform(-1.4, 3.2), mix(r.uniform(.5, .95), r.uniform(-.75, -.15), ((t - T_('small')) * r.uniform(.6, 1.1) + r.uniform()) % 1))[0], r.uniform(6, 10), (.80, .66, .42), f, 2) for _ in range(46)]
    p.tg('small', (.9, 1.5), 'small', 'end+.1')
