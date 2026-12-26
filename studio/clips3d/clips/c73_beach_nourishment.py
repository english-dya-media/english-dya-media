"""Beach nourishment: wide beach tires the waves out, sand gets lost, waves reach the houses, sand pumped from the sea floor, sea spreads it, repeat; a wall reflects waves and scours."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '73_beach_nourishment'; SEED = 73; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, ZL = -11.0, 9.6, 12.4, -5.4, 1.55; YD = 5.6
def bed_(y, w, sc=0.):
    """Ground surface: w = 0 narrow beach, 1 wide, 1.25 freshly pumped; sc = scour in front of a wall."""
    y = np.asarray(y, float); b = YD - .5 - 5.4 * w; z = np.interp(y, [-12, b - 5.2, b - 1.9, b, YD - .05, YD, 12], [-2.9, -2.35, -.55, .62, .95, ZL, ZL]); z = np.where(y >= YD - .02, ZL, z); return z - 1.15 * sc * np.exp(-((y - YD + .9) / 1.0) ** 2) * (y < YD)
LABELS = dict(wide=('A wide beach', 'or'), tired=('Waves get tired', 'gr'), gone=('Sand gets lost', 'red'), hit=('Waves hit the houses', 'red'), ship=('Sand from far out', 'navy'), pump=('Pumped to the beach', 'or'), spread=('The sea spreads it', 'blue'), again=('After 5 to 10 years', 'or'), wall=('A wall', 'navy'), dig=('Sand gets dug out', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.2, .2, 21.2), (3.9, .8, 11.2), top=[(-5, 7.5, 5.2)], cy=1070)
    t = hook(s, "This ship pumps sand onto a beach. | And the storms will take it away again. | That's the plan.", 'Why pump sand<br>onto a beach?')
    t = beat(s, t, 'The beach', 'A soft wall', "A wide beach is the best protection. | The waves run up, get tired, | and turn around.", 'B', wide=(0, .2), tired=(1, .4))
    t = beat(s, t, 'But', 'It gets smaller', "But storms and currents carry sand away, | and rivers with dams bring no new sand.", gone=(0, .3)); t = max(t, s.E['gone'] + 3.0)
    t = beat(s, t, 'And then', 'Nothing in between', "Without a beach, | the waves reach the houses.", 'C', hit=(1, -.1)); t = max(t, s.E['hit'] + 1.8)
    t = beat(s, t, 'A wall?', 'It makes things worse', "You could build a wall. | But waves bounce off it, | and dig out the sand in front.", wall=(0, 0), dig=(1, .2)); t = max(t, s.E['dig'] + 2.4)
    t = beat(s, t, 'The idea', 'Bring sand back', "So ships collect sand far out at sea, | and pump it onto the beach.", 'B', ship=(0, 0), pump=(1, .1)); t = max(t, s.E['pump'] + 3.6)
    t = beat(s, t, 'And', 'The sea does the rest', "The waves spread the sand, | and build their own slope.", spread=(0, .2)); t = max(t, s.E['spread'] + 1.8)
    t = beat(s, t, 'Then', 'Again and again', "After five or ten years, | the ship comes back.", again=(0, .1))
    close(s, t, "The sand isn't lost. | It did its job.", 'The sand<br>did its job')
    pops(s, 'wide tired gone hit wall dig ship pump spread again'); s.sound('water', .4, 5.0, .18); s.sound('water', s.E['tired'], 4.0, .20); s.sound('water', s.E['hit'] - .6, 4.0, .30); s.sound('water', s.E['dig'], 2.8, .28); s.sound('rumble', s.E['pump'], 3.4, .20); s.sound('water', s.E['pump'], 3.4, .20)


def st():
    """(beach width, scour, wall 0..1, ship 0..1, bump of fresh sand)."""
    if HK(.55): return .95, 0., 0., 1., 0.
    if HK(1.) or not ON('gone'): return 1., 0., 0., 0., 0.
    if not ON('wall'): return 1 - .97 * Z('gone', 2.8), 0., 0., 0., 0.
    if not ON('ship'): return .03, Z('dig', 2.2), POP('wall', .5), 0., 0.
    s = POP('ship', .6) * (1 - Z('spread+.2', .6)) if not ON('again') else POP('again', .6); w = .03 + .97 * Z('pump+.3', 3.2); return w, 1 - Z('ship', .5), 1 - Z('ship', .4), s, Z('pump+.3', 3.2) * (1 - Z('spread', 1.6))
def surf_(y): w, sc, _, _, b = st(); return bed_(y, w, sc) + .62 * b * np.exp(-((np.asarray(y, float) - 2.0) / 1.9) ** 2) * (np.asarray(y, float) < YD)


def build():
    global G, sea, hs, sp, pipe, wl, ppl, gul, ub
    ys = grid(YL, (YD,), YH, step=.3); G = Ground(ys, W, [-3.0], ['sand', 'clay'], ZB, surf=lambda y: bed_(y, 1.) + .62 * np.exp(-((np.asarray(y, float) - 2.0) / 1.9) ** 2) * (np.asarray(y, float) < YD), skin=lambda y: np.where(y > YD, .26, .01), tops=['sand', 'grass'], topm=lambda x, y: np.where(y > YD, 1, 0)); G.stones(14, None, (.1, .24), z1=-3.4)
    y = np.linspace(YL + .004, YD - .02, 70); sea = Water('sea', y, bed_(y, 1.) - .02, W - .02, level=0., amp=.06); hs = [house('h0', 2.6, 2.6, 1.7, 'cream', 'roof'), house('h1', 2.6, 2.5, 1.6, 'sky', 'slate'), house('h2', 2.5, 2.5, 1.6, 'cream', 'roof')]
    for o, (x, yy, h) in zip(hs, ((-2.0, 7.5, .1), (-5.8, 7.6, -.1), (-9.6, 7.5, .05))): o.location = (x, yy, ZL); o.rotation_euler.z = h
    sp = ship('sp', 6.6, 2.4, 'navy', False); b = B(); b.prism([(-1.4, 1.2), (1.6, 1.2), (1.2, 2.0), (-1.0, 2.0)], -.8, .8, C['sand2']); b.build('ld', sp); sp.rotation_euler.z = .45
    pipe = rod('pi', .17, C['black'], 14); wl = slab('wl', YD - .42, YD + .06, -2.6, ZL + .55, 'conc', .03, -W, 't'); ppl = people(2); b = B(); b.cyl((0, 0, 0), (0, 0, 1.5), .035, C['white'], 8); b.cyl((0, 0, 1.25), (0, 0, 1.62), .85, C['red'], 18, .04); ub = [b.build('ub'), add('ub2', b.mesh('ub2'))] if False else [b.build('ub')]
    for q in ('s -4.0 9.1 .8', 't -7.9 9.0 .8', 'a -11.4 9.0 .7', 's -.8 9.2 .7'): k, x, yy, z = q.split(); plant(k, float(x), float(yy), ZL, float(z))


def pose(t):
    w, sc, wk, sk, b = st(); G.cut(surf_(G.y_), key=(round(w, 3), round(sc, 3), round(b, 3))); sea.level(.05 * math.sin(t * 1.5), surf_(sea.ys) - .02)
    axis_(wl, wk); grow(sp, sk); sp.location = (-6.0, -7.2, .10 + .05 * math.sin(t * 1.3)); sp.rotation_euler.x = .03 * math.sin(t * 1.1); zt = float(surf_(np.array([1.4]))[0])
    pk = HK(.5) or (not HK() and ON('pump-.2', 'spread+.3')); bar(pipe, (-5.4, -6.0, 1.3), (-3.0, 1.2, max(zt, .2) + .55), pk and sk > .5)
    kp = 1. if w > .8 and not HK(.55) and b < .1 else 0.; grow(ub[0], .95 * kp); ub[0].location = (-3.4, 3.4, float(bed_(np.array([3.4]), 1.)[0])); put(ppl[0], -2.2, 2.9, float(bed_(np.array([2.9]), 1.)[0]), 2.6, kp); put(ppl[1], -4.4, 6.2, ZL, 3.2, 1.)


def overlay(p):
    t = p.t; w, sc, wk, sk, b = st(); shore = lambda: float(np.interp(0., surf_(np.linspace(-10, YD - .05, 200)), np.linspace(-10, YD - .05, 200)))
    ys = min(shore(), YD - .45); big = 1.0 if (ON('gone', 'ship') and not HK()) else .75
    for k in range(5):
        u = (t * .22 + k / 5) % 1; y = mix(-10.4, ys - .1, u); h = big * (.26 + .20 * math.sin(math.pi * u)) * min(1, 6 * u, 5 * (1 - u)); v = np.linspace(-1, 1, 18); q = p.S(y + v * 1.0, h * np.cos(v * math.pi / 2) ** 2 + .03, .12); a = min(1, 6 * u, 6 * (1 - u)); p.poly(q, (.36, .60, .86), .9 * a, None, 0, a); p.line(q[5:], WH, 6, a, None, 0)
    u = (t * .55) % 1; run = (1.7 if w > .5 else .5) * math.sin(math.pi * u); a = min(1, 5 * u, 5 * (1 - u)); yy = np.linspace(ys - .3, min(ys + run, YD - (.45 if wk > .5 else .06)), 14); p.line(p.S(yy, np.maximum(surf_(yy), 0.) + .07, .12), WH, 10, a, None, 0)
    p.tg('wide', (1.4, 3.9), 'wide', 'gone-.1'); p.tg('tired', (-3.6, 1.7), 'tired', 'gone-.1'); p.tg('gone', (-3.6, 2.0), 'gone+.2', 'hit-.2'); p.ars([((3.4, .1), (1.4, -.6)), ((1.4, -.8), (-.8, -1.5)), ((-1.0, -1.7), (-3.4, -2.2))], 'gone', 'hit-.3', RED, 17)
    p.tg('hit', (4.0, 4.3), 'hit+.3', 'wall-.1')
    if (ON('hit', 'wall') or ON('dig', 'ship-.1')) and not HK():
        T0 = T_('hit') if ON('hit', 'wall') else T_('dig'); n = int((t - T0) / 1.0); p.dust(T0 + n, [(-.6, YD - .1, 1.2), (-1.6, YD - .3, 1.8), (-.9, YD + .1, 2.3), (-2.4, YD - .5, 1.4)], .95, 1.5, 7 + n, 52, (.92, .97, 1.))
    p.tg('wall', (7.2, -1.0), 'wall+.2', 'ship-.2'); p.tg('dig', (1.6, -2.7), 'dig+.3', 'ship-.2'); p.ar((4.2, 1.9), (1.8, 1.4), 'dig', 'ship-.3', BLUE, 18); p.ar((4.4, -.5), (3.2, -1.7), 'dig+.3', 'ship-.3', RED, 18)
    p.tg('ship', (-6.4, 5.4), 'ship+.4', 'spread-.2'); p.tg('pump', (3.0, 3.0), 'pump+.3', 'spread-.1'); a = 1 - Z('rew', .3) if HK() else FD('pump', 'spread'); q = p.px([(-3.0, 1.25, 1.9), (-2.8, 1.9, 1.95), (-2.6, 2.5, 1.6), (-2.5, 2.9, 1.0)]) if a > 0 else None; p.flow(q, 14, .9, 13, OR, a) if a > 0 else None
    p.tg('spread', (-4.4, 2.6), 'spread+.2', 'again-.1'); p.ar((2.4, 1.9), (-.4, 1.2), 'spread', 'again-.2', BLUE, 17); p.ar((3.0, 1.9), (4.8, 1.7), 'spread+.2', 'again-.2', BLUE, 17); p.tg('again', (-4.2, 5.2), 'again+.2', 'end')
