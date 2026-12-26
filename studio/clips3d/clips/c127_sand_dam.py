"""Sand dam: seasonal river, low concrete wall down to the rock, floods fill it with sand, water in the pores (about a third), safe from sun and mosquitoes, scoop hole and tap in the dry season."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['riv'] = flat('c_riv', '#ecd49c', .95, .10, 1.4, 0, .4, 6.); C['bed'] = flat('c_bed', '#c08a5c', .95, .13, .7, 0, .35, 2.5); C['dryg'] = flat('c_dryg', '#c9b46a', .95, .18, .4); C['topsoil'] = flat('c_ts127', '#cbb06c', .95, .16, .5); C['straw'] = flat('c_straw', '#d6b15e', .95, .16, 2.); C['skin1'] = flat('c_skin1', '#6d4a35', .8)
else: from ov import *
FILE = '127_a_river_that_hides_its_water'; SEED = 127; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -5.6; YA, YB, ZC = 3.0, 3.7, 1.95; XB = -4.4
def bed(y): y = np.asarray(y, float); return -.30 - .060 * y + .05 * np.sin(y * 1.3)
def rok(y): y = np.asarray(y, float); return -2.35 - .05 * y + .10 * np.sin(y * .8)
def full(y): y = np.asarray(y, float); return np.where(y < (YA + YB) / 2, ZC - .14 - .012 * (y - YA), bed(y))
LABELS = dict(rain=('One storm', 'blue'), gone=('Dry again', 'red'), wall=('A low wall', 'navy'), rock=('Down to the rock', 'gr'), sand=('Every flood leaves sand', 'or'), full=('Full of sand', 'or'), pore=('A third is space for water', 'blue'), sun=('The sun cannot reach it', 'gr'), well=('Dig a small hole', 'navy'), tap=('Or open a tap', 'blue'), wat=('Water in the sand', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.2, 21.4), (-1.6, .3, 13.4), top=[(-8, -4, 5.6)], cy=1080)
    t = hook(s, "For most of the year, this river is dry. | And still, there's plenty of water in it. | You just can't see it.", 'A river that hides<br>its water')
    t = beat(s, t, 'The problem', 'Gone in a few days', "When it finally rains, the river rushes past. | A few days later, | everything is gone.", 'B', rain=(0, 0), gone=(2, -.2)); t = max(t, s.E['gone'] + 2.0)
    t = beat(s, t, 'The idea', 'A low wall', "So people build a low concrete wall across the river, | all the way down to the rock.", wall=(0, .4), rock=(1, .1)); t = max(t, s.E['rock'] + 1.6)
    t = beat(s, t, 'And then?', 'It fills up with sand', "Every flood brings sand, and leaves it behind the wall. | After a few years, it's full to the top. | Broken? No. That was the plan.", sand=(0, 0), full=(1, .6)); t = max(t, s.E['sand'] + 7.6)
    t = beat(s, t, 'Why sand?', 'Full, but not full', "Between the grains, there's room for water: about a third of the space. | The sun can't dry it out, | and no mosquito can lay its eggs in it.", 'C', pore=(0, .8), sun=(1, 0)); t = max(t, s.E['sun'] + 3.6)
    t = beat(s, t, 'In the dry season', 'Dig, and drink', "In the dry season, people dig a small hole, | or just open a tap at the foot of the wall.", 'B', well=(0, 1.0), tap=(1, .1)); t = max(t, s.E['tap'] + 2.6)
    close(s, t, "A dam full of sand sounds like a mistake. | It's a big glass of water.", 'Full of sand,<br>full of water')
    pops(s, 'rain gone wall rock sand full pore sun well tap'); s.sound('rain', s.E['rain'], 3.0, .34); s.sound('water', s.E['rain'] + .8, 3.6, .40); s.sound('rumble', s.E['wall'], 1.6, .30); [s.sound('water', s.E['sand'] + 2.3 * k, 1.8, .34) for k in range(3)]; s.sound('water', s.E['tap'], 2.2, .24)


def state():
    """(sand 0..1, flood 0..1, wall 0..1)."""
    if HK(.5): k = 1 - Z('rew+.05', .4); return k, 0., k
    fl = 0.
    if ON('rain+.5') and not ON('wall'): fl = Z('rain+.5', 1.0) * (1 - Z('gone-1.2', 1.5) if ON('gone-1.2') else 1.)
    w = Z('wall', 1.5) if ON('wall') else 0.; s_ = 0.
    if ON('sand'):
        u = (NOW[0] - T_('sand')) / 2.3; n = min(int(u), 3); f = u - n
        if n < 3: fl = math.sin(math.pi * c01(f / .92)) ** .7; q = c01((f - .25) / .55); s_ = (n + q * q * (3 - 2 * q)) / 3
        else: s_ = 1.
    return s_, fl, w
def wetk():
    if HK(.5): return 1 - Z('rew', .3)
    return Z('full+1.0', 1.4) if ON('full+1.0') else 0.
def hole(): return Z('well-.2', .9) if ON('well-.2') and not HK() else (1 - Z('rew', .3) if HK(.4) else 0.)


def villager(name, col, k=0):
    b = B(); b.cyl((0, 0, 0), (0, 0, 1.12), .30, C[col], 20, .15).ball((0, 0, 1.30), .155, C['skin1'], 16, 10).ball((0, 0, 1.40), .16, C[('white', 'yellow', 'red')[k % 3]], 16, 8)
    for s_ in (-1, 1): b.cyl((0, s_ * .15, 1.02), (.20, s_ * .24, .62), .05, C['skin1'], 8)
    return b.build(name, None, 0.)


def build():
    global G, wt, wl, ap, vs, can, huts, tp, bank, goats
    ys = np.unique(np.concatenate([grid(YL, (YA + .02,), (YB,), YH, step=.40), np.linspace(-5.4, -2.8, 14)])); xs = np.unique(np.concatenate([np.arange(0, 1.6, .20), grid(1.6, W, step=.5)])); G = Ground(ys, W, [bed, rok], ['riv', 'bed', 'rock'], ZB, surf=full, skin=0., tops=['riv', 'dryg'], topm=None, xs=xs); G.stones(20, lambda y, z: z > rok(y) - .2, (.12, .34), z1=-1.)
    X, Y = G.X, G.Y; u = np.clip((-X + XB + .1) / 1.9, 0, 1); bank = (u * u * (3 - 2 * u)); wt = Water('wt', np.linspace(YL + .004, YH - .004, 90), bed(np.linspace(YL + .004, YH - .004, 90)), 6.0, amp=.05, level=.6); wl = slab('wl', YA, YB, -2.75, ZC, 'conc', .02, -6.4); ap = B().box((-3.0, YB + .9, float(bed(YB + .9)) + .02), (6.0, 1.7, .22), C['conc2']).build('ap')
    vs = [villager(f'v{i}', c, i) for i, c in enumerate(('terra', 'blue', 'green', 'red'))]; can = [B().box((0, 0, .22), (.26, .36, .44), C['yellow']).cyl((0, .10, .44), (0, .10, .52), .05, C['yellow'], 10).build(f'cn{i}', None, .03) for i in range(3)]; huts = []
    for i, (x, y, k) in enumerate(((-8.6, -6.6, 1.), (-10.4, -4.0, .9), (-9.4, 6.6, 1.))):
        o = B().cyl((0, 0, 0), (0, 0, 1.3), 1.05, C['cream'], 28).cyl((0, 0, 1.2), (0, 0, 2.5), 1.45, C['straw'], 28, .08).box((1.0, 0, .55), (.14, .55, 1.0), C['bark']).build(f'hu{i}'); o.location = (x, y, 2.35); grow(o, k * .95); huts.append(o)
    tp = rod('tp', .09, C['blue'], 14); goats = []
    for i, (x, y, a) in enumerate(((-7.0, 1.0, .5), (-7.6, 2.2, 2.4))): b = B(); b.box((0, 0, .52), (.62, .26, .30), C['white' if i else 'wood']).box((.40, 0, .72), (.24, .17, .20), C['white' if i else 'wood']); [b.cyl((sx * .22, sy * .09, 0), (sx * .22, sy * .09, .42), .035, C['bark'], 6) for sx in (-1, 1) for sy in (-1, 1)]; o = b.build(f'go{i}'); o.location = (x, y, 2.32); o.rotation_euler.z = a; goats.append(o)
    G.plants('a -10.2 1.0 1.0, a -7.8 9.2 .9, s -7.0 -9.4 .8, t -10.8 -9.6 .9, s -7.2 5.0 .7, a -11.4 10.4 .9', z=lambda y: 2.32)


def pose(t):
    k, fl, w = state(); y = G.y_; T = np.where(y < (YA + YB) / 2, bed(y) + k * (full(y) - bed(y)), bed(y)); h = hole(); hz = 1.45 * h; d = -hz * np.clip(1.25 - np.abs(G.Y + 4.1) / .85, 0, 1) * np.clip((1.5 + G.X) / .55, 0, 1); hz0 = np.where(G.X > -.001, d, d); level = (np.where(G.Y < (YA + YB) / 2, 2.30, 2.30) - T[None]) * bank; G.cut(T, dz=level + hz0, key=(round(k, 3), round(h, 3)), topm=lambda x, yy: np.where(x < XB - .5, 1, 0))
    axis_(wl, w, 2); vis(ap, w > .9); ty = wt.ys; Tb = np.interp(ty, y, T); up = ty < YA
    if fl > .01:
        pool = w > .5; top = np.where(up, np.maximum(ZC + .45 * fl, Tb + .15) * 1. if pool else Tb + 1.05 * fl, 0.); fall = np.clip((ty - YA) / 1.5, 0, 1); dn = bed(ty) + .75 * fl; top = np.where(up, top if pool else Tb + 1.05 * fl, np.where(pool, mix(ZC + .40 * fl, 0, 0) * (1 - fall ** 1.6) + dn * fall ** 1.6, bed(ty) + 1.05 * fl)); top = np.where(pool & up & (fl < .45), Tb + (top - Tb) * (fl / .45), top); top = top + .05 * np.sin(ty * 2.2 - t * 6) * fl; wt.set([top, np.minimum(np.where(up | ~np.bool_(pool), Tb, np.maximum(bed(ty), np.where(ty < YB, ZC - .02, bed(ty)))), top - .01)])
    vis(wt.o, fl > .01); dry = 1. if fl < .02 and not ON('rain-.3') or HK(.3) else 0.
    e = 1. if HK(.4) else (Z('well-.4', .4) if ON('well-.4') else 0.); zs = float(ZC - .10); put(vs[0], -1.15, -5.5, zs, .6, 1.12 * e); put(vs[1], -1.9, -3.0, zs, -1.4, 1.12 * e); put(can[0], -.75, -5.0, zs, .3, 1.15 * e); put(can[1], -1.2, -2.55, zs, .2, 1.15 * e); q = 1. if HK(.4) else (Z('tap-.4', .4) if ON('tap-.4') else 0.); zb = float(bed(YB + 1.1)) + .13; put(vs[2], -1.35, YB + 1.75, zb, -1.9, 1.12 * q); put(can[2], -.30, YB + .95, zb, 0., 1.15 * q); vis(tp, q > .4); bar(tp, (.05, YA - .9, -.30), (.05, YB + .72, -.30), q > .4); put(vs[3], -6.9, -1.6, 2.32, .4, 1.05)


def overlay(p):
    t = p.t; X = .06; k, fl, w = state(); wk = wetk(); wet = (.40, .60, .88); y = np.linspace(YL + .02, YA - .01, 90); Tt = bed(y) + k * (full(y) - bed(y)); h = hole()
    if wk > 0:
        lo = bed(y) - .02; hi = bed(y) - .02 + (Tt - .55 - bed(y) + .02) * wk; hi = np.maximum(hi, lo + .01); dg = Tt - 1.45 * h * np.clip(1.25 - np.abs(y + 4.1) / .85, 0, 1); hi2 = np.minimum(hi, dg); p.poly(np.concatenate([p.S(y, hi2, X * .3), p.S(y[::-1], lo[::-1], X * .3)]), wet, .50, None, 0, 1.)
        p.line(p.S(y, hi, X), BLUE, 6, 1., None, 3)
        if h > .5: m = np.abs(y + 4.1) < 1.0; m &= hi > dg; (p.poly(np.concatenate([p.S(y[m], hi[m], X), p.S(y[m][::-1], dg[m][::-1], X)]), (.24, .58, .85), .85 * h, None, 0, 1.) if m.sum() > 2 else None)
    f = FD('rain', 'gone-.9') if not HK() else 0.
    if f > 0: p.rain(f, (-10, 0, YL, YH), 11.5, lambda q: .4, 110, 3)
    p.tg('rain', (0, 3.9), 'rain+.4', 'gone-.7'); p.tg('gone', (0, 1.0) if False else (0, 3.9), 'gone+.3', 'wall-.3'); p.lab('wall', (.1, YA + .3, 1.2), (6.4, 3.6), 'wall+.6', 'sand-.3'); p.lab('rock', (.1, YA + .35, -2.6), (6.6, -4.3), 'rock', 'sand-.3'); p.tg('sand', (-4.4, 3.9), 'sand+.7', 'full'); p.tg('full', (-4.0, .9), 'full+.4', 'pore-1.4')
    f = FD('sand', 'full+1.4')
    if f > 0 and fl > .2: [p.flow(p.S([-10.5 + 1.2 * i, -6. + 1.0 * i, min(-1. + .9 * i, 2.7)], [2.0 + .1 * (i % 2), 1.7 + .12 * (i % 3), float(np.interp(min(-1. + .9 * i, 2.7), y, Tt)) + .1], X), 9, .45, 6.5, (.93, .76, .42), f * fl, ph=.17 * i) for i in range(5)]
    f = FD('pore-.3', 'well-1.0') if ON('pore-.3') else 0.
    if f > 0:
        c = np.array([335., 1175.]); R = 215.; lens(p, float(c[0]), float(c[1]), R, f, (.93, .95, .97)); cc = p.c; cc.save(); cc.new_path(); cc.arc(c[0], c[1], R - 6, 0, 6.2832); cc.clip(); s_ = 84.; g = Z('pore', 1.8); p.poly(np.array([(c[0] - R, c[1] + R), (c[0] + R, c[1] + R), (c[0] + R, c[1] + R - 1.75 * R * g), (c[0] - R, c[1] + R - 1.75 * R * g)]), (.36, .66, .93), 1., None, 0, f); rr = np.random.default_rng(6)
        for j in range(-4, 5):
            for i in range(-4, 5):
                q = c + (i * s_ + (j % 2) * s_ / 2, j * s_ * .87) + rr.uniform(-4, 4, 2)
                if np.linalg.norm(q - c) < R + 40: r_ = 35 + rr.uniform(-5, 4); p.dot(q, r_ + 3, (.62, .50, .28), f); p.dot(q, r_, (.92, .78, .50), f)
        cc.restore(); p.tag('pore', c + (0, R + 36), FD('pore+.3', 'well-1.0') if ON('pore+.3') else 0., T_('pore+.3'))
    f = FD('sun', 'well-1.0')
    if f > 0:
        q = np.array([800., 520.]); [p.line([q + np.array([math.cos(a), math.sin(a)]) * 74, q + np.array([math.cos(a), math.sin(a)]) * (100 + 8 * math.sin(t * 4))], (.98, .72, .12), 11, f, None, 0) for a in np.linspace(0, 2 * math.pi, 13)[:-1] + t * .2]; p.dot(q, 58, (.98, .76, .16), f)
        for i, yy in enumerate((-1.6, .1, 1.8)): e = p.S(yy, float(np.interp(yy, y, Tt)) + .02, X)[0]; a_ = np.array([q[0] - 60 + 50 * i, q[1] + 110]); p.arrow(a_, mix(a_, e, .98), (.95, .62, .10), 11, f)
    p.tag('sun', (735, 452), FD('sun+.2', 'well-1.0') if ON('sun+.2') else 0., T_('sun+.2') if ON('sun+.2') else 0.) if ON('sun+.2') else None
    p.tg('well', (-4.1, 4.2), 'well+.3', 'end+.1'); p.lab('tap', (.1, YB + .6, -.30), (7.4, 1.9), 'tap', 'end+.1'); f = FD('tap+.2', 'end+3') if ON('tap+.2') else (1. if HK(.3) else 0.)
    if f > 0: p.flow(p.S([YB + .74, YB + .90, YB + .95, YB + .96], [-.32, -.40, -.60, float(bed(YB + 1.)) + .5], .1), 8, .9, 6.5, BLUE, f); p.flow(p.S([YA - 2.6, YA - .9, YB + .7], [-.2, -.30, -.30], .12), 12, .5, 6, WH, f)
