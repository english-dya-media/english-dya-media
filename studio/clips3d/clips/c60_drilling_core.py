"""Core drilling: a ring bit cuts around the rock, the core slides into the barrel, water cools and flushes, cores go into the box in order; missing core is a message; piezometer afterwards."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['sst'] = flat('c_sst', '#d9a066', .9, .12, .5, 0, .2, 2.); C['lst'] = flat('c_lst', '#cfd3cb', .9, .10, .35, 0, .2, 1.6); C['pit'] = flat('c_pit', '#2b2320', 1., .05)
else: from ov import *
FILE = '60_drilling_core'; SEED = 60; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 10.6, 12.0, -8.6; YB, R0, L1, L2, CV = -3.2, .40, -1.9, -4.4, (-5.7, -6.35); ZE = -7.7
LABELS = dict(ring=('Ring with diamonds', 'or'), core=('The core stays whole', 'gr'), wat=('Water cools', 'blue'), dust=('Dust comes up', 'or'), box=('Core box', 'navy'), clay=('Clay', ''), sst=('Sandstone', 'or'), lst=('Limestone', 'navy'), miss=('Nothing came up', 'red'), cave=('A cavity', 'red'), pipe=('Water level', 'blue'), hand=('10 cm', 'navy'))
LAY = [(0, L1, 'clay'), (L1, L2, 'sst'), (L2, CV[0], 'lst'), (CV[1], ZE, 'lst')]


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 21.6), (-2.6, -4.0, 8.6), top=[(-3, YB, 6.4)], cy=1060); s.shot('D', (-2.4, 5.4, .75), 6.7, 8, 42)
    t = hook(s, "Before anyone builds here, | somebody has to look into the ground. | Through a hole as wide as a hand.", 'What does a borehole<br>bring up?')
    t = beat(s, t, 'The drill bit', 'It is hollow', "The drill bit is only a ring, | set with diamonds. | It cuts around the rock, not through it.", 'C', dr=(0, -.6), ring=(0, .5))
    t = beat(s, t, 'In the middle', 'The core', "What stays in the middle | slides up into a tube: | a long stick of stone.", core=(1, 0))
    t = beat(s, t, 'All the time', 'Water runs', "Water runs down inside to cool the ring. | On its way back, | it carries the dust up.", wat=(0, .2), dust=(2, -.1))
    t = beat(s, t, 'Meter by meter', 'Into the box', "Meter by meter, the cores go into a box, | always in the right order.", 'D', box=(0, .2)); t = max(t, s.E['box'] + 3.4)
    t = beat(s, t, 'Now read it', 'Like a book', "Now you can read the ground like a book: | clay, | sandstone, | limestone.", clay=(1, 0), sst=(2, 0), lst=(3, 0))
    t = beat(s, t, 'Look closely', 'A piece is missing', "But look here. A piece is missing. | Something was too weak to come up, | or there was only a hole.", miss=(0, .6))
    t = beat(s, t, 'In the ground', 'Good to know', "A cavity, right below the new building. | Better to find it now | than later.", 'B', cave=(0, .2))
    t = beat(s, t, 'And afterward', 'It keeps working', "Afterward, a thin pipe stays in the hole, | and shows the water level for years.", pipe=(0, .4))
    close(s, t, "A hole as wide as a hand | can save a whole building.", 'Look before<br>you build')
    s.sound('drill', s.E['dr'], 5.4, .26); s.sound('drill', s.E['core'], 2.6, .22); s.sound('water', s.E['wat'], 4.0, -36); pops(s, 'ring core box clay sst lst miss cave pipe')


def deep():
    """Depth of the bit."""
    if HK(): return ZE
    if ON('box-.4'): return ZE
    return -3.2 - 1.9 * c01((NOW[0] - T_('dr')) / max(1., T_('box') - T_('dr') - .6)) * 1.0


def build():
    global G, hole, brl, bit, rods, cr, rg, bx, runs, cave, pipe, wat, hs
    c = np.linspace(YL, YH, 90); G = Ground(grid(YL, YH, step=.5), W, [lambda y: L1 + .12 * np.sin(y * .7), lambda y: L2 + .15 * np.sin(y * .5 + 1)], ['clay', 'sst', 'lst'], ZB, surf=0, skin=.28, tops=['grass']); G.stones(14, lambda y, z: abs(y - YB) > 1.4 and z > L1 + .4, (.12, .28))
    hole = B().box((.004, 0, -.5), (.02, 1.02, 1), C['pit']).build('hole'); hole.location = (0, YB, 0); brl = halftube('brl', R0 + .03, R0 + .11, M['galv']); bit = halftube('bit', R0 + .01, R0 + .17, C['yellow']); rods = rod('rods', .17, M['galv'], 16)
    for o in (brl, bit): o.location = (.02, YB, 0)
    cr = []
    for a, z, m in LAY: o = halfcyl('co' + m + str(a), R0 - .02, m, 26); o.location = (.03, YB, 0); cr.append((o, a, z))
    y = np.linspace(YB - 1.9, YB + 2.5, 40); u = (y - YB - .3) / 2.2; cave = layer('cave', y, -6.02 - .36 * np.sqrt(np.clip(1 - u * u, 0, 1)), -6.02 + .33 * np.sqrt(np.clip(1 - u * u, 0, 1)), 'pit', .014, -.4)
    rg = rigonly('rig', M['yellow']); b = B(); b.box((0, 0, -.06), (2.9, 5.1, .10), C['wood']); [b.box((x, 0, .10), (.09, 5.1, .30), C['wood']) for x in np.linspace(-1.45, 1.45, 5)]; [b.box((0, s * 2.55, .10), (2.98, .10, .30), C['wood']) for s in (-1, 1)]; bx = b.build('box'); bx.location = (-2.4, 5.4, .62); bx.rotation_euler = (0, -.30, 0); runs = []; r = np.random.default_rng(3)
    seq = [('clay', 1.0)] * 2 + [('clay', .9), ('sst', 1.0), ('sst', 1.1), ('sst', .8), ('sst', .7), ('lst', 1.1), ('lst', 1.0), ('lst', .6), (None, 1.0), ('lst', .9), ('lst', 1.1), ('lst', 1.2), ('lst', 1.0)]; row, pos = 0, -2.42
    for m, L in seq:
        if pos + L > 2.46: row += 1; pos = -2.42
        if m: o = B().cyl((0, 0, 0), (0, L - .05, 0), .25, C[m], 18).build('run', bx); o.location = (1.09 - .725 * row, pos, .16); runs.append(o)
        else: runs.append((row, pos, L))
        pos += L
    pipe = B().cyl((0, 0, ZE + .1), (0, 0, .7), .10, C['white'], 14).cyl((0, 0, .7), (0, 0, .82), .15, C['blue'], 14).build('pipe'); pipe.location = (.10, YB, 0); wat = B().box((.02, 0, -.5), (.03, .96, 1), C['water']).build('wat'); wat.location = (.0, YB, 0); G.plants('a -10 -8.4 .65, f -8.6 9.6 .8, s -5.6 -8.2 .7, a -10.6 8.0 .55, t -9.4 1.4 .7')


def pose(t):
    d = deep(); work = 0 if HK() else 1; G.cut(None); hole.scale.z = -d; pp = 0 if HK() else ON('pipe'); dr = not HK() and not ON('box-.3')
    for o, z, L in ((brl, d + .28, 2.3), (bit, d - .02, .34)): vis(o, dr); o.location.z = z; o.scale.z = L
    bar(rods, (0, YB, d + 2.5), (0, YB, 3.6), dr or HK()); g = Z('core-.8', 1.4) if work else 0
    for o, a, z in cr:
        if HK(): vis(o, False); continue
        top = d + .02 + 2.2 * (.42 + .58 * g); zspan(o, max(z, d - .02), min(a, top), dr and min(a, top) > max(z, d - .02) + .02)
    rigpose(rg, -2.6 if False else -.35, YB, 0, 0., 1 if HK() or not ON('pipe-.4') else 1 - Z('pipe-.4', .4)); vis(cave, True); n = 0
    for i, o in enumerate(runs):
        if isinstance(o, tuple): continue
        grow(o, 1. if HK() and not HK(.4) else (1 - Z('rew', .4)) if HK(.4) else pop(NOW[0], T_('box') + .2 + .17 * i, .3))
    grow(bx, 1.); grow(pipe, POP('pipe', .6) if pp else 0); lv = -2.6 + .5 * math.sin((t - T_('pipe')) * .9) if pp else -2.6; vis(wat, pp and ON('pipe+.5')); wat.location.z = lv; wat.scale.z = lv - ZE


def overlay(p):
    t = p.t; d = deep()
    f = FD('ring', 'core-.1'); p.lab('ring', (.5, YB + .5, d + .15), (YB + 3.3, d + .5), 'ring', 'core-.1'); p.lab('core', (.4, YB, d + 1.7), (YB + 3.1, d + 2.3), 'core+.3', 'wat-.1')
    f = FD('wat', 'box-.4'); [p.flow(p.S([YB + s * .30, YB + s * .30, YB + s * .52], [d + 4.4, d + .5, d + .05], .5), 6, .42, 7, BLUE, f, True, .3 * (s > 0)) for s in (-1, 1)]; p.lab('wat', (.5, YB - .3, d + 2.4), (YB - 2.6, d + 3.2), 'wat', 'box-.4')
    f = FD('dust-.6', 'box-.4'); [p.flow(p.S([YB + s * .66, YB + s * .72, YB + s * .70], [d + .1, d + 2.0, d + 4.6], .3), 7, .40, 7, (.80, .52, .22), f, True, .4) for s in (-1, 1)]; p.lab('dust', (.3, YB + .7, d + 1.7), (YB + 3.0, d + 1.1), 'dust', 'box-.4')
    p.tg('box', (5.4, 2.6), 'box+.3', 'clay-.2', -2.4); q = lambda row, y: (-2.4 + (1.09 - .725 * row) * .955, y + 5.4, .62 + (1.09 - .725 * row) * .295 + .45)
    for n, row, y, yt, zt in (('clay', 0, -1.6, 3.4, -.75), ('sst', 1, -.95, 5.0, 2.75), ('lst', 2, 1.6, 7.6, 2.55)): e = q(row, y); a = T_(n); f_ = fade(t, a, T_('miss-.1')); p.label(n, e, p.S(yt, zt, -2.4)[0], f_, a)
    f = FD('miss', 'cave-.4'); g = [r for r in GAPS]; [p.poly(p.px([q(a - .44, b + .03), q(a - .44, b + c - .03), q(a + .44, b + c - .03), q(a + .44, b + .03)]), RED, .30, RED, 7, f) for a, b, c in g]; e = q(g[0][0], g[0][1] + .5); p.tg('miss', (e[1], e[2] - 1.5), 'miss+.3', 'cave-.4', e[0] + .6)
    p.ring((.1, YB + .3, -6.02), FD('cave', 'pipe-.1'), 74, RED, 9); p.lab('cave', (.1, YB + 1.6, -6.0), (YB + 6.2, -5.2), 'cave+.2', 'pipe-.1'); p.lab('pipe', (.2, YB, -2.6), (YB + 4.0, -3.1), 'pipe+.7', 'end+.2')


def _gaps():
    out = []; row, pos = 0, -2.42
    for m, L in [(1, 1.0), (1, 1.0), (1, .9), (1, 1.0), (1, 1.1), (1, .8), (1, .7), (1, 1.1), (1, 1.0), (1, .6), (0, 1.0), (1, .9), (1, 1.1), (1, 1.2), (1, 1.0)]:
        if pos + L > 2.46: row += 1; pos = -2.42
        if not m: out.append((row, pos, L))
        pos += L
    return out
GAPS = _gaps()
