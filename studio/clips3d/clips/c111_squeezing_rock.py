"""Squeezing rock: weak rock creeps into a deep tunnel, a stiff ring breaks, over-excavation and yielding support, final ring when the movement slows."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['weakr'] = flat('c_weakr', '#80778c', .95, .20, .9); C['weakr2'] = flat('c_weakr2', '#6d6579', .95, .20, .9)
else: from ov import *
FILE = '111_tunnel_that_shrinks'; SEED = 111; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.8, 9.8, 12.4, -9.4; ZT, R0, RB = -3.4, 2.6, 3.05
def mount(y): y = np.asarray(y, float); return 4.0 + 1.6 * np.cos((y + 1.5) * .30) + .25 * np.sin(y * 1.3)
LABELS = dict(press=('Enormous weight', 'red'), weak=('Weak rock', ''), flow=('It moves in', 'red'), ring=('Stiff ring', 'navy'), crush=('It breaks', 'red'), big=('A bit too big', 'or'), gaps=('Gaps in the support', 'or'), slide=('It slides together', 'gr'), mv=('Movement', 'a'), tm=('Weeks', 'a'), final=('Final ring', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 16.4), (0, ZT, 9.6), top=[(-3, -2, 8.0), (-9, -2, 8.0)], cy=1080)
    t = hook(s, "Last month, this tunnel was perfectly round, and wide. | Now it's almost a meter smaller. | Nobody touched it.", 'The tunnel<br>that shrinks')
    t = beat(s, t, 'Deep in the mountain', 'The weight above', "Deep in the mountain, the weight is enormous. | Strong rock can take it. | But this rock is weak, and full of cracks.", 'B', press=(0, .3), weak=(2, 0)); t = max(t, s.E['weak'] + 1.8)
    t = beat(s, t, 'So it moves', 'Like dough', "So it slowly pushes into the tunnel, | like dough, | for weeks, or for months.", 'C', flow=(0, .2)); t = max(t, s.E['flow'] + 4.2)
    t = beat(s, t, 'Try to stop it', 'And the ring breaks', "You could put in a stiff concrete ring right away. | But the mountain just crushes it.", ring=(0, .3), crush=(1, .3)); t = max(t, s.E['crush'] + 2.0)
    t = beat(s, t, 'The trick', 'Let it move', "So you dig the tunnel a bit too big. | The support has gaps, and can slide together. | The rock moves, and its push gets smaller.", big=(0, .3), gaps=(1, 0), slide=(1, 1.6)); t = max(t, s.E['slide'] + 3.6)
    t = beat(s, t, 'When it slows down', 'The final ring', "You measure it every day. | And when it slows down, | the thick final ring goes in.", meas=(0, -.1), final=(2, 0)); t = max(t, s.E['final'] + 2.2)
    close(s, t, "You can't stop a mountain. | But you can let it get tired first.", 'Let the mountain<br>get tired first')
    pops(s, 'press weak flow ring crush big gaps slide final'); s.sound('rumble', s.E['press'], 2.4, .30); s.sound('rumble', s.E['flow'], 3.8, .36, 2); s.sound('rumble', s.E['crush'], 1.4, .70); s.sound('drill', s.E['big'], 1.4, .26); s.sound('rumble', s.E['slide'], 3.0, .30, 2)


def rad():
    """Radius of the opening."""
    if HK(1.): return mix(2.05, R0, Z('rew', 1.))
    r = R0 - .50 * Z('flow', 4.0) if ON('flow') else R0
    if ON('ring-.6'): r = mix(r, R0, Z('ring-.6', .6)) - (.30 * Z('crush', .8) if ON('crush') else 0.)
    if ON('big-.3'): r = mix(r, RB, Z('big-.3', 1.0)) - (.42 * (1 - math.exp(-(max(0, NOW[0] - T_('slide'))) / 1.7)) if ON('slide') else 0.)
    return r
def sup():                                                                            # 0 none, 1 stiff ring, 2 sliding support
    if HK(): return 0
    return 2 if ON('gaps-.2') else 1 if ON('ring', 'big-.3') else 0


def arcs(ro, ri, sp, x0, x1, off=0., n=12, wob=0.):
    """Four curved plates; sp = half angle of each."""
    V = []
    for k in range(4):
        c = math.radians(45 + 90 * k); d = off * (1 if k % 2 else .45)
        for i in range(n + 1): a = c + sp * (2 * i / n - 1); V += [(x, (r - d) * math.cos(a + wob * (1 if k % 2 else -1)), (r - d) * math.sin(a + wob * (1 if k % 2 else -1))) for x in (x0, x1) for r in (ri, ro)]
    return np.array(V)
def arcF(n=12):
    F = []
    for k in range(4):
        for i in range(n): b = 4 * (k * (n + 1) + i); c = b + 4; F += [(b, b + 1, c + 1, c), (b + 2, c + 2, c + 3, b + 3), (b, c, c + 2, b + 2), (b + 1, b + 3, c + 3, c + 1)]
        b = 4 * k * (n + 1); F += [(b, b + 2, b + 3, b + 1)]; b += 4 * n; F += [(b, b + 1, b + 3, b + 2)]
    return F


def build():
    global G, br, r1, r2, r3, fl, ppl, jnt, ex
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.linspace(-3.2, 3.2, 129)])); G = Ground(ys, W, [lambda y: mount(y) - 2.4 + .3 * np.sin(y * .7), lambda y: ZT + 4.2 + .3 * np.sin(y * .5 + 1)], ['soil', 'rock', 'weakr'], ZB, surf=mount, skin=.12, tops=['grass'], topm=None); G.stones(24, lambda y, z: math.hypot(y, z - ZT) < 3.6, (.10, .30), z1=-1.4)
    br = bore('br', 1., 9.0, lit('weakr2', .22), 72, face=lit('weakr2', .10)); br.location.z = ZT; F = arcF(); r1 = Dyn('r1', arcs(R0, R0 - .38, math.pi / 4, .02, -7.0), F, [C[lit('conc', .25)]], None, False); r2 = Dyn('r2', arcs(RB, RB - .22, .62, .02, -7.0), F, [C[lit('yellow', .20)]], None, False); r3 = Dyn('r3', arcs(2.6, 2.1, math.pi / 4, .06, -7.0), F, [C[lit('conc', .30)]], None, False)
    for o in (r1, r2, r3): o.o.location.z = ZT
    fl = slab('fl', -1.9, 1.9, -2.0, -1.72, 'conc2', .0, -8.8, 'c'); fl.location.z += ZT; ppl = people(2); ex = Excavator('ex', M['yellow']); G.plants('f -1.6 -7.4 .9, f -4.0 -4.0 1.0, a -8.0 -7.0 1.0, f -2.4 1.6 .9, f -6.4 4.6 1.0, a -10.0 1.0 1.0, f -3.6 7.6 .9, f -10.6 8.0 1.0', mount)


def pose(t):
    r = rad(); y = G.y_; T, b = circgap(y, (0, ZT, r)); c = T == b; G.cut(None, gap=(np.where(c, ZT, T), np.where(c, ZT, b)), key=round(r, 3)); br.scale = (1, r - .004, r - .004); s_ = sup(); q = Z('crush', .7) if ON('crush') and s_ == 1 else 0.; vis(r1.o, s_ == 1); a = Z('ring', .6) if ON('ring') else 0.
    if s_ == 1: r1.set(arcs(R0 - .01, R0 - .38, math.pi / 4 * min(1, a + .02) - .012, .02, -7.0, off=.34 * q, wob=.05 * q))
    vis(r2.o, s_ == 2)
    if s_ == 2: g = Z('gaps-.2', .7); L_ = .625 * RB; r2.set(arcs(r - .01, r - .24, min(math.pi / 4 - .004, L_ / r * g), .02, -7.0))
    f = Z('final-.1', 1.1) if ON('final-.1') and not HK() else 0.; vis(r3.o, f > .02)
    if f > .02: r3.set(arcs(r - .26, r - .72, math.pi / 4 * f + .001 - .004, .06, -7.0))
    z0 = -r * .72; fl.location.z = ZT + z0; fl.scale.y = min(1., math.sqrt(max(.01, r * r - z0 * z0)) / 1.95 * (.84 if f < .1 else .70)); k = 1.; put(ppl[0], -1.3, -.75, ZT + z0 + .28, .9, 1.); put(ppl[1], -2.4, .85, ZT + z0 + .28, -.8, 1.)
    e = IO('big-.6', 'gaps-.3', .4, .3) if ON('big-.6') and not HK() else 0.; digging(ex, -4.6, 0., ZT + z0 + .28, 0., t * .6, 1, .42 * e)


def overlay(p):
    t = p.t; X = .10; r = rad(); f = FD('press', 'flow-.8')
    if f > 0: [p.arrow(p.S(y, 2.6 - .0, X)[0], p.S(y, .9, X)[0], RED, 24, f) for y in (-4.5, -1.5, 1.5, 4.5)]
    p.tg('press', (0, 3.3), 'press+.1', 'flow-.8'); p.tg('weak', (-6.6, -6.6), 'weak', 'ring-.8')
    if HK(): p.line(p.S(R0 * np.cos(np.linspace(0, 2 * math.pi, 80)), ZT + R0 * np.sin(np.linspace(0, 2 * math.pi, 80)), X), WH, 8, 1 - Z('rew', .4), (18, 12), 3)
    A = lambda k0, k1, a, wd=17, n=8, col=RED: [p.arrow(p.S((r + k0) * math.cos(v), ZT + (r + k0) * math.sin(v), X)[0], p.S((r + k1) * math.cos(v), ZT + (r + k1) * math.sin(v), X)[0], col, wd, a) for v in np.linspace(0, 2 * math.pi, n, endpoint=False) + .39]
    f = FD('flow-.1', 'big-.4')
    if f > 0: u = .5 + .5 * math.sin(t * 3); A(1.35 - .18 * u, .16 - .18 * u, f)
    f = FD('flow', 'ring-.6') + (FD('crush', 'big-.4') * 0)
    if f > 0: p.line(p.S(R0 * np.cos(np.linspace(0, 2 * math.pi, 80)), ZT + R0 * np.sin(np.linspace(0, 2 * math.pi, 80)), X), WH, 7, f, (18, 12), 3)
    p.tg('flow', (0, 1.05), 'flow+.3', 'ring-.7'); p.tg('ring', (0, 1.05), 'ring+.2', 'crush'); p.tg('crush', (0, 1.05), 'crush', 'big-.5'); f = FD('crush', 'big-.4')
    if f > 0: rr = np.random.default_rng(4); [p.line(p.S((r - np.linspace(-.02, .42, 6)) * np.cos(v + rr.uniform(-.05, .05, 6)), ZT + (r - np.linspace(-.02, .42, 6)) * np.sin(v + rr.uniform(-.05, .05, 6)), X), (.12, .13, .16), 8, f, None, 0) for v in (.3, .9, 1.5, 2.2, 2.9, 3.7, 4.6, 5.5)]
    f = FD('big', 'gaps+.4')
    if f > 0: p.line(p.S(R0 * np.cos(np.linspace(0, 2 * math.pi, 80)), ZT + R0 * np.sin(np.linspace(0, 2 * math.pi, 80)), X), WH, 7, f, (18, 12), 3)
    p.tg('big', (0, 1.25), 'big+.4', 'gaps'); p.tg('gaps', (0, 1.25), 'gaps+.1', 'slide'); f = FD('gaps+.3', 'slide+1.6')
    if f > 0: [p.ring((X, (r - .12) * math.cos(v), ZT + (r - .12) * math.sin(v)), f, 34, OR, 8) for v in np.arange(4) * math.pi / 2]
    f = FD('slide-.2', 'end')
    if f > 0: k = math.exp(-max(0, t - T_('slide')) / 2.2); A(.35 + 1.05 * k + .15, .18, f, 17 if k > .3 else 12, 8, RED if k > .22 else GR)
    p.tg('slide', (0, 1.25), 'slide+.1', 'meas-.4'); f = FD('meas', 'end+.1')
    if f > 0:
        G_ = p.plot(664, 398, 376, 268, f, 'tm', 'mv'); u = .30 + .70 * Z('meas+.2', 2.6); v = np.linspace(0, u, 80); c = .92 * (1 - np.exp(-v * 4.2)); p.line(G_(v, c), RED, 10, f, None, 0); p.dot(G_(v[-1], c[-1]), 13, RED, f)
    p.tg('final', (-2.9, 1.25), 'final+.3', 'end+.1')
