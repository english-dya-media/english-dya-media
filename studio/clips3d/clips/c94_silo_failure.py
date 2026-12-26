"""Transcona 1913: grain elevator on stiff clay over soft clay; first filling, 30 cm in an hour, 27 degrees within a day; stood up again on piers to rock."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['silo'] = flat('c_silo', '#dcd6c6', .85, .07, .6); C['silo2'] = flat('c_silo2', '#cfc8b6', .85, .07, .6); C['wheat'] = flat('c_wheat', '#e3b04b', .9, .16, 3.); C['softc'] = flat('c_softc', '#7f8fa3', .95, .14, .6)
else: from ov import *
FILE = '94_day_a_silo_lay_down'; SEED = 94; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -9.4; YP, ZP, A_, B_ = 1.6, -1.2, 5.95, 2.75; HS = 7.0; ZR = -7.3; ZS = -3.7
LABELS = dict(tub=('65 concrete tubes', 'navy'), test=('Tested here', 'gr'), stiff=('Stiff clay', ''), soft=('Soft clay', 'red'), nobody=('Nobody looked here', 'red'), wheat=('24,000 tons of wheat', 'or'), sink=('30 cm in one hour', 'red'), slip=('The soft clay gives way', 'red'), deg=('27°', 'red'), pier=('Piers', 'gr'), rock=('Rock', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.6, .6, 17.2), (-.8, -3.6, 13.0), top=[(-4, -5, 8.4), (-4, 4, 8.4)], cy=1080)
    t = hook(s, "Canada, 1913. | A brand-new grain silo gets its first big load. | One day later, it leans like a sinking ship.", 'The day a silo<br>lay down')
    t = beat(s, t, 'The building', 'Strong as a castle', "The silo was as strong as a castle: | sixty-five concrete tubes on one thick slab. | Nothing was wrong with it.", 'B', tub=(1, 0)); t = max(t, s.E['tub'] + 1.6)
    t = beat(s, t, 'The ground', 'Stiff on top, soft below', "The builders tested the clay at the top. | It was stiff, and strong enough. | Nobody looked at the soft clay further down.", 'C', test=(0, .3), stiff=(1, 0), soft=(2, 0), nobody=(2, .5)); t = max(t, s.E['nobody'] + 1.9)
    t = beat(s, t, 'October 1913', 'The first big load', "Then came the wheat: | about twenty-four thousand tons.", 'B', wheat=(0, -.1)); t = max(t, s.E['wheat'] + 3.2)
    t = beat(s, t, 'Within a day', 'It tips over', "First, the silo sank by thirty centimeters, in one hour. | Then the soft clay gave way, and squeezed out to the side. | The silo tipped over, to twenty-seven degrees.", sink=(0, .4), slip=(1, 0), tip=(1, .3), deg=(2, .5)); t = max(t, s.E['deg'] + 1.9)
    t = beat(s, t, 'And then', 'They stood it up again', "The concrete was hardly damaged. | So they stood the silo up again, | on piers that go down to the rock.", fix=(1, 0), pier=(2, -.2)); t = max(t, s.E['pier'] + 2.4)
    close(s, t, "It wasn't the concrete that failed. | It was the clay that nobody had looked at.", 'Look at the<br>deep clay, too')
    pops(s, 'tub test stiff soft nobody wheat sink slip deg pier'); s.sound('rain', s.E['wheat'], 2.8, .30); s.sound('rumble', s.E['sink'], 1.6, .40); s.sound('rumble', s.E['tip'], 3.4, .70); s.sound('rumble', s.E['fix'], 2.2, .30)


def ang():
    if HK(1.): return 27. * (1 - Z('rew', .9))
    a = 1.2 * Z('sink', 1.4) + 25.8 * (Z('tip', 3.6) if ON('tip') else 0.); return math.radians(a) * 180 / math.pi * (1 - (Z('fix', 2.4) if ON('fix') else 0.))
def low(): return .5 * (1 - Z('rew', .9)) if HK(1.) else (.42 * Z('sink', 1.4) if ON('sink') else 0.) + (.75 * Z('fix', 2.4) if ON('fix') else 0.)
def full(): return 1. - Z('rew', .8) if HK(1.) else (Z('wheat', 2.9) if ON('wheat') else 0.) * (1 - (Z('fix-1.4', 1.4) if ON('fix-1.4') else 0.))
def topline(y):
    """Ground surface next to and below the silo."""
    y = np.asarray(y, float); th = math.radians(ang()); lo = low(); yl, zl, yr = YP - A_ * math.cos(th), ZP - lo - A_ * math.sin(th), YP + B_ * math.cos(th); bot = ZP - lo + (y - YP) * math.tan(th); k = math.sin(th) / math.sin(math.radians(27)); T = 1.15 * k * np.exp(-((y - yl + 2.3) / 1.35) ** 2)
    T = np.where((y >= YP - A_ - .001) & (y <= YP + B_ + .001), np.minimum(T, ZP), T); T = np.where((y >= yl) & (y <= YP + B_ + .001), np.minimum(ZP, bot), T)
    if th > .004: T = np.where(y < yl, np.minimum(T, zl + (yl - y) / math.tan(th)), T)
    return T


def build():
    global G, root, wh, prs, ppl, tr
    ys = np.unique(np.concatenate([grid(YL, (YP - A_,), (YP + B_,), YH, step=.5), np.arange(-7.4, 4.6, .14)])); G = Ground(ys, W, [lambda y: ZS + .10 * np.sin(y * .7), lambda y: ZR + .12 * np.sin(y * .5 + 1)], ['clay', 'softc', 'rock'], ZB, surf=0., skin=.12, tops=['grass', 'clay'], topm=lambda x, y: np.where((y > YP - A_ - .02) & (y < YP + B_ + .02), 1, 0)); G.stones(16, lambda y, z: z > ZR, (.12, .30), z1=-7.6)
    root = empty('root'); r = .87; b = B(); b.box((-W / 2 + .25, (B_ - A_) / 2, .25), (W - .5, A_ + B_ - .04, .5), C['conc2']); cs = [-A_ + r + 2 * r * k for k in range(5)]
    for j in range(1, 7): [b.cyl((-2 * r * j, y, .5), (-2 * r * j, y, HS), r, C['silo' if (j + i) % 2 else 'silo2'], 22) for i, y in enumerate(cs)]
    b.box((-W / 2 + .35, (B_ - A_) / 2, HS + .14), (W - .9, A_ + B_ - .1, .28), C['conc2']).box((-W / 2 + .2, (B_ - A_) / 2, HS + 1.0), (W - 1.2, 2.6, 1.5), C['terra']).box((-W / 2 + .2, (B_ - A_) / 2, HS + 1.85), (W - 1.0, 2.9, .22), C['slate']); [b.box((-1.6 - 1.7 * k, (B_ - A_) / 2 + s * 1.31, HS + 1.05), (.7, .05, .6), M['glass']) for k in range(6) for s in (-1, 1)]; b.box((-.395, (B_ - A_) / 2, HS + 1.05), (.05, .8, .6), M['glass']); o = b.build('bins', root); wh = []
    for i, y in enumerate(cs): q = halftube(f'ft{i}', r - .12, r, 'silo' if i % 2 else 'silo2', 24); q.parent = root; q.location = (.0, y, .5); q.scale.z = HS - .5; w = halfcyl(f'wh{i}', r - .125, 'wheat', 24); w.parent = root; w.location = (-.01, y, .52); wh.append(w)
    prs = [halfcyl(f'pr{i}', .42, 'conc', 22) for i in range(5)]; ppl = people(3); rails('rl', 8.6, W, 0.); tr = Train(2, '#8a3b2c', 'x', 5.2); G.plants('f -10.6 -9.6 .9, s -3.4 -9.0 .8')


def pose(t):
    y = G.y_; T = topline(y); q = np.where((y >= YP - A_) & (y <= YP + B_), np.maximum(0, ZP - T), -np.maximum(T, 0) * .8); q = np.convolve(np.pad(q, 3, mode='edge'), np.ones(7) / 7, 'valid'); G.cut(T + q, sink=q, key=(round(ang(), 2), round(low(), 3))); th = math.radians(ang()); root.location = (0, YP, ZP - low()); root.rotation_euler = (th, 0, 0); f = full()
    for i, w in enumerate(wh): g = c01(f * 1.35 - .08 * i); vis(w, g > .01); w.scale.z = max(.01, (HS - .75) * g)
    p = Z('pier', 1.2) if ON('pier') else 0.
    for i, o in enumerate(prs): o.location.y = YP - A_ + .87 + 1.74 * i; o.location.x = .014; zspan(o, mix(ZP - low(), ZR + .06, c01(p * 1.5 - .12 * i)), ZP - low(), p > .01)
    s_ = 1.; put(ppl[0], -1.6, -7.4 - (1.6 if ang() > 3 and not HK() else 0), float(np.interp(-7.4, y, T)) if ang() < 3 else float(np.interp(-9.0, y, T)), .8, 1.); put(ppl[1], -2.6, 5.6, 0, -.7, 1.); put(ppl[2], -1.0, 6.4, 0, 2.4, 1.); tr.at(-1.0, 8.6, .33, -W, 0., 1.)


def overlay(p):
    t = p.t; X = .10; p.lab('tub', (.1, 1.74, 4.0), (6.6, 6.2), 'tub', 'test-1.0'); f = FD('test', 'wheat-1.0')
    if f > 0: p.arrow(p.S(6.2, 1.6, X)[0], p.S(6.2, -.2, X)[0], GR, 15, f); p.poly(p.S([5.6, 6.8, 6.8, 5.6], [-.1, -.1, -1.2, -1.2], X), GR, .35, GR, 5, f)
    p.tg('test', (6.3, 2.4), 'test', 'wheat-1.0') if False else p.tg('test', (5.2, 2.2), 'test', 'wheat-1.0'); p.tg('stiff', (-5.6, -2.4), 'stiff', 'tip+.2'); p.tg('soft', (-5.6, -5.0), 'soft', 'tip+.2'); p.tg('nobody', (1.2, -6.0), 'nobody', 'wheat-1.0'); f = FD('soft', 'wheat-1.0')
    if f > 0: u = .5 + .5 * math.sin(t * 5); p.poly(p.S([YL + .02, YH - .02, YH - .02, YL + .02], [ZS, ZS, ZR, ZR], X), RED, .10 + .08 * u, None, 0, f)
    p.tg('wheat', (-.6, 9.7) if False else (5.9, 5.6), 'wheat', 'sink+.2'); [p.ar((y, -1.6), (y, -3.0), 'wheat+1.4', 'slip-.2', RED, 15, X) for y in (-3.4, -1.2, 1.0, 3.2)]; p.tg('sink', (6.7, 1.6), 'sink+.2', 'slip-.1')
    f = FD('slip', 'fix-.5')
    if f > 0: v = np.linspace(math.radians(10), math.radians(-196), 60) ; k = Z('slip', 1.6); n = max(3, int(60 * k)); c = p.S(-2.6 + 5.0 * np.cos(v), -2.0 + 4.9 * np.sin(v), X)[:n]; p.curve(c, RED, 13, f, 2.6)
    p.tg('slip', (-1.8, -5.5), 'slip+.2', 'fix-.5'); f = FD('deg', 'fix-.4')
    if f > 0: a = np.linspace(math.pi / 2, math.pi / 2 + math.radians(27), 20); p.line(p.S([6.0, 6.0], [.4, 5.6], X), NAVY, 5, f, (12, 9), 3) if False else None
    p.tg('deg', (6.4, 3.6), 'deg', 'fix-.4'); p.lab('pier', (X, YP - A_ + .87 + 1.74, -5.6), (-7.4, -6.2), 'pier+.6', 'end+.3'); p.tg('rock', (6.9, -7.42), 'pier+.9', 'end+.3')
