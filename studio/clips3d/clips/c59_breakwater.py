"""How stones stop waves: a rubble-mound breakwater takes the wave into its gaps; core, filter, armour; twice the wave needs eight times the block weight (Hudson)."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '59_breakwater'; SEED = 59; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, BED = -10.4, 10.2, 12.0, -5.4, -3.0
sf = lambda y, c, h: np.maximum(BED, c - np.maximum(0, np.abs(np.asarray(y, float)) - h) / 1.25)
core = lambda y: sf(y, .1, .5); filt = lambda y: sf(y, .95, 1.0)
LABELS = dict(smooth=('Smooth wall', 'navy'), dig=('The sea digs here', 'red'), gaps=('Gaps', 'blue'), lost=('Strength is lost', 'gr'), core=('Core: small stones', 'or'), filt=('Filter: bigger ones', 'navy'), arm=('Armor: 10 t and more', 'navy'), tw=('Waves: 2 × higher', 'blue'), ei=('Blocks: 8 × heavier', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.0, 21.4), (-2.6, -.7, 13.2), top=[(-3, 0, 4.2)], cy=1040)
    t = hook(s, "The sea hits this wall day and night. | It's only a pile of stones. | And it holds.", 'How do stones<br>stop the sea?')
    t = beat(s, t, 'First idea', 'A smooth wall', "A smooth wall throws the wave back. | But then the sea digs out its foot.", 'B', dig=(1, .1)); t = max(t, s.E['dig'] + 2.2)
    t = beat(s, t, 'Better', 'A pile with gaps', "A pile of stones does something else. | The wave runs up, breaks, | and sinks into the gaps.", pile=(0, .2), gaps=(2, -.1))
    t = beat(s, t, 'In the gaps', 'A thousand turns', "In there, the water has to find its way | around every single stone, | and it loses its strength.", 'C', turn=(0, .2), lost=(2, 0))
    t = beat(s, t, 'In the middle', 'Small stones', "The middle is made of small, cheap stones. | Alone, the waves would wash them away.", core=(0, .1), wash=(1, .5)); t = max(t, s.E['wash'] + 1.6)
    t = beat(s, t, 'Around them', 'A filter', "So bigger ones go around them, | and keep the small ones in.", filt=(0, .3))
    t = beat(s, t, 'On the outside', 'The giants', "And on the outside: | concrete blocks of ten tons and more, | hooked into each other.", arm=(1, -.3)); t = max(t, s.E['arm'] + 2.2)
    t = beat(s, t, 'A hard rule', 'Twice the wave', "If the waves get twice as high, | the blocks must be eight times heavier.", 'B', twice=(0, .3), eight=(1, .4))
    close(s, t, "Outside, the storm. | Inside, a calm harbor.", 'It takes<br>the sea apart')
    s.sound('water', .3, 5.0, -36); s.sound('water', s.E['rew'] + 1.2, 6.0, -34); s.sound('water', s.E['pile'] + .8, 6.0, -36); s.sound('water', s.E['wash'], 2.4, -34); s.sound('rumble', s.E['arm'], 1.6, .30); s.sound('water', s.E['twice'], 6.0, -30); pops(s, 'dig pile core filt eight')


def wall_(): return ON('rew+.2', 'pile+.05')
def full(): return HK(.5) or ON('pile') and not ON('core')
def armk(): return (1 - Z('rew', .5)) if HK(.55) else Z('pile', .9) if ON('pile', 'core') else 1 - Z('core', .5) if ON('core', 'arm') else Z('arm', 1.6)
def filk(): return (1 - Z('rew', .5)) if HK(.55) else Z('pile', .6) if ON('pile', 'core') else 1 - Z('core', .5) if ON('core', 'filt') else Z('filt', .8)
def cork(): return (1 - Z('rew', .5)) if HK(.55) else Z('pile', .5)


def build():
    global G, sea, sw, lc, lf, pc, pf, armr, lee, wst, b1, b2
    G = Ground(grid(YL, *np.arange(-3.2, .7, .2), YH, step=.5), W, [-4.1], ['sand', 'clay'], ZB, surf=BED, skin=.05, tops=['sand']); y = np.linspace(YL + .004, YH - .004, 50); sea = Water('sea', y, 0 * y + BED - .02, W, level=0., amp=.08); sw = slab('sw', -.5, .5, 0, 5.5, 'conc2', .03, -W + .05); sw.location.z = BED
    y = np.linspace(-6.3, 6.3, 64); lc = layer('lc', y, 0 * y - .02, core(y) - BED, 'lime', .02, -W + .1); lf = layer('lf', y, np.maximum(core(y) - BED - .03, -.03), filt(y) - BED, 'rock', .016, -W + .06)
    for o in (lc, lf): o.location.z = BED
    pc = stones(90, -4.6, 4.6, BED + .1, .1, lambda a, z: z < core(a) - .12, C['stone'], (.15, .27), .20, 4); pf = stones(64, -6.0, 6.0, BED + .15, .9, lambda a, z: core(a) + .28 < z < filt(a) - .22, C['stone'], (.30, .44), .42, 7)
    b = B(); D = [(0, 0, 1), (.943, 0, -.333), (-.471, .816, -.333), (-.471, -.816, -.333)]; [b.cyl((0, 0, 0), tuple(.70 * v for v in d), .30, C['conc'], 12, .22) for d in D]; me = b.mesh('pod'); r = np.random.default_rng(8); armr = []
    for i in range(12):
        for k, yy in enumerate(np.linspace(-6.1, .9, 8)):
            o = add('pod', me); q = yy + r.uniform(-.12, .12); o['s'] = r.uniform(.92, 1.06); o.location = (.12 if i == 0 else -.55 - i * .98 + r.uniform(-.1, .1), q, float(filt(q)) + .42 + r.uniform(-.06, .06)); o.rotation_euler = tuple(r.uniform(0, 6, 3)); armr.append(o)
    lee = pebbles(70, ((-W + .5, -.3), (1.7, 6.2), (0, 0)), (.75, 1.0), 6, 'rock'); wst = pebbles(26, ((-W + .8, .1), (-4.0, -.6), (0, 0)), (.32, .5), 9, 'stone')
    for i, o in enumerate(wst): o.location.x = .05 + .3 * (i % 3) / 3 if i % 2 else o.location.x
    for o in lee: o.location.z = float(filt(o.location.y)) + .16
    for o in wst: o['y'] = o.location.y
    b1, b2 = sailboat('b1', 'red'), sailboat('b2', 'blue')


def pose(t):
    d = 0 if HK() else IO('dig', 'pile', 1.6, .3); T = lambda y: BED - 1.05 * d * np.exp(-((y + 1.15) / .8) ** 2); G.cut(T(G.y_)); sea.level(0., T(sea.ys) - .02); w = IO('rew+.2', 'pile+.05', .7, .3) if not HK(.2) else 0; axis_(sw, w); sw.rotation_euler.x = -.05 * d
    a, f, c = armk(), filk(), cork(); axis_(lc, c); axis_(lf, f)
    for q, k, fn in ((pc, c, core), (pf, f, filt)):
        for o, y, z in q: vis(o, k > .97 or z + .25 - BED < k * (float(fn(y)) - BED))
    big = 1 + .24 * IO('eight', 'end+9', .8, .3) if not HK() else 1.
    for i, o in enumerate(armr): grow(o, o['s'] * big * c01(a * 1.9 - .9 * ((i % 8) * 12 + i // 8) / len(armr)))
    for i, o in enumerate(lee): grow(o, o['s'] * c01(a * 1.8 - .8 * i / len(lee)))
    q = 0 if HK() else ON('core+.3', 'filt+.2'); m = 0 if HK() else ZI('wash', 1.5)
    for i, o in enumerate(wst): k = c01(m * 1.5 - .5 * i / len(wst)); y = o['y'] - 3.4 * k; o.location.y = y; o.location.z = max(float(core(o['y'])) + .12, BED + .15) * (1 - k) + (BED + .16) * k; o.rotation_euler.x = 5 * k + i; grow(o, o['s'] if q else 0)
    for o, x, y, h in ((b1, -3.0, 8.4, .5), (b2, -7.6, 7.4, .2)): o.location = (x, y, .02); o.rotation_euler = (.03 * math.sin(t * 1.3 + h), 0, h)


def bump(p, y, h, w, a, foam=1.):
    if a < .02: return
    v = np.linspace(-2.2, 2.2, 44) * w; top = h * np.exp(-(v / (.75 * w)) ** 2); p.poly(np.r_[p.S(y + v, top, .13), p.S(y + v[::-1], 0 * v - .02, .13)], (.35, .62, .90), .95, None, 0, a); p.line(p.S(y + v, top, .13), WH, 7, a * foam, None, 0)


def overlay(p):
    t = p.t; big = 1 if HK() else 1 + 1.0 * Z('twice', 1.0); T = 2.7; u = (t / T) % 1; hit = u > .62; t0 = t - (u - .62) * T; w = wall_(); inn = ON('core', 'filt+.6'); ys = -1.2 if w else -3.3; h = .62 * big; closing = ON('end+.4')
    if not hit: k = u / .62; bump(p, mix(YL + 2.2, ys - .6, k), h * (.6 + .5 * k), .95, min(1, k * 6))
    elif w: k = (u - .62) / .38; bump(p, mix(ys - .6, -6.0, k), h * (1 - .5 * k), .95, 1 - k); p.dust(t0, [(x, ys + .2, 1.4 + .8 * j) for j, x in enumerate((.1, -.4, .1, -1))], .9, 1.8, 3, 60, (.92, .97, 1.))
    else:
        k = (u - .62) / .38; zz = np.linspace(-3.6, -3.6 + (2.6 + 1.0 * (big - 1)) * math.sin(min(1, k * 1.5) * math.pi / 2), 24); f = min(1, 5 * k) * (1 - k); base_ = (core if inn else filt)(zz) + (.1 if inn else .75); p.line(p.S(zz, np.maximum(base_, .05), .5), WH, 18, f * .9, None, 0); p.dust(t0, [(.4, -3.4, .4), (.4, -2.9, .9), (.4, -2.4, 1.3), (.4, -3.0, 1.6 * big)], 1.0, 1.4 * big, 5, 56, (.92, .97, 1.))
    p.tg('smooth', (3.4, 3.2), 'rew+1.4', 'dig-.1'); p.ar((-2.6, -.6), (-1.5, -2.5), 'dig', 'pile-.2', RED, 20); p.lab('dig', (.1, -1.1, -3.4), (-5.6, -4.4), 'dig+.4', 'pile-.2'); p.lab('gaps', (.6, -2.6, 1.0), (-7.0, 3.6), 'gaps+.1', 'turn')
    f = FD('gaps', 'core-.1', .4, .3); L = [([-4.6, -3.9, -3.7, -2.9, -2.6, -1.8, -1.2], [-1.4, -1.2, -1.75, -1.6, -2.1, -1.85, -2.2]), ([-3.9, -3.2, -3.1, -2.3, -2.0, -1.2, -.7], [-.7, -.5, -1.0, -.8, -1.35, -1.1, -1.5]), ([-3.0, -2.4, -2.2, -1.5, -1.2, -.4, .2], [.1, .25, -.25, -.05, -.6, -.3, -.8]), ([-5.2, -4.6, -4.3, -3.6, -3.2, -2.4], [-2.2, -2.0, -2.5, -2.3, -2.7, -2.5])]
    for i, (a, b) in enumerate(L): p.flow(p.S(a, b, .24), 9, .20, 9, BLUE, f, True, .27 * i)
    p.tg('lost', (2.0, -2.4), 'lost', 'core-.1'); p.tg('core', (1.6, -4.2), 'core+.6', 'filt-.1'); p.lab('filt', (.1, -3.6, -1.35), (-6.6, 2.8), 'filt+.5', 'arm-.1'); p.lab('arm', (.5, -4.0, -.1), (-6.4, 3.2), 'arm+.9', 'twice-.2'); p.tg('tw', (-6.0, 3.9), 'twice+.3', 'end+.1'); p.tg('ei', (3.0, 4.3), 'eight+.2', 'end+.1')
