"""Sewer leak: loose joint, sand washes into the pipe when the groundwater goes up and down, hidden cavity climbs, road falls in; camera robot and a liner."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '101_one_leak_one_hole'; SEED = 101; FLOOR = -.5; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 11.6, -7.6; ZP, R1, R0 = -4.6, .82, .66; YC = .6; HA = .42; XS = -4.6
LABELS = dict(pipe=('Old sewer', 'navy'), joint=('One bad joint', 'red'), sand=('Sand falls in', 'or'), gw=('Groundwater', 'blue'), cav=('A hidden hole', 'red'), road=('Only the road is left', 'red'), robo=('Camera robot', 'navy'), found=('Found', 'gr'), liner=('A new pipe in the old one', 'gr'), fill=('Hole filled', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 15.8), (.4, -2.7, 9.4), top=[(-3, 0, 2.6)], cy=1070)
    t = hook(s, "In the morning, there's a hole in the road. | It started years ago, | with one bad joint in a pipe.", 'One leak,<br>one hole')
    t = beat(s, t, 'Under the road', 'An old sewer', "Under this road runs an old sewer. | One joint isn't tight anymore. | Nobody knows.", 'B', pipe=(0, .2), joint=(1, 0)); t = max(t, s.E['joint'] + 1.7)
    t = beat(s, t, 'After every rain', 'Sand goes with the water', "After heavy rain, the groundwater rises, | and runs into the pipe. | It takes a little sand along, every time.", 'C', gw=(0, .3), sand=(2, -.1)); t = max(t, s.E['sand'] + 2.6)
    t = beat(s, t, 'Year after year', 'The hole climbs up', "So a hole grows around the pipe. | It climbs up, higher and higher, | until only the road is left on top.", cav=(0, .2), climb=(1, -.2), road=(2, .1)); t = max(t, s.E['road'] + 1.6)
    t = beat(s, t, 'And then', 'One heavy truck', "Then a truck drives over it. | One is enough.", 'B', truck=(0, -.6), brk=(1, -.1)); t = max(t, s.E['brk'] + 2.2)
    t = beat(s, t, 'How to be faster', 'Look inside the pipe', "But a small robot with a camera finds the bad joint in time. | Then a new pipe is pulled into the old one, | and the hole is filled.", 'C', robo=(0, .1), found=(0, 2.4), liner=(1, 0), fill=(2, 0)); t = max(t, s.E['fill'] + 2.2)
    close(s, t, "Roads don't just break in. | Somebody forgot to look below.", 'Look below<br>before it breaks')
    pops(s, 'pipe joint sand cav road robo found liner fill'); s.sound('rain', s.E['gw'] - .3, 2.8, .30); s.sound('water', s.E['sand'], 2.4, .28); s.sound('rumble', s.E['truck'], 1.6, .26); s.sound('rumble', s.E['brk'], 1.8, .85)


def cav():                                                                            # size of the hole 0..1 (1 = up to the road)
    if HK(1.): return 1 - Z('rew', .8)
    if not ON('sand'): return 0.
    a = .28 * Z('sand', 2.4) + .30 * Z('cav', 2.0) + (.42 * Z('climb', 2.6) if ON('climb') else 0.)
    if ON('robo-1.0'): a = mix(a, .58, Z('robo-1.0', .7))
    return a * (1 - (Z('fill', 1.8) if ON('fill') else 0.))
def broke():
    if HK(1.): return 1 - Z('rew', .8)
    return (Z('brk', .5) if ON('brk') else 0.) * (1 - (Z('robo-1.0', .7) if ON('robo-1.0') else 0.))
def level():
    if HK(): return -5.4
    k = 0. if not ON('gw') else c01(.5 - .5 * math.cos((NOW[0] - T_('gw')) * 1.5)) * (1 if ON('gw', 'truck-1.0') else 0); return -5.4 + 2.5 * k
def ctop(): c = cav(); return mix(ZP + R1 * .9, -HA - .02, c01(c * 1.02) ** .9)
def ell(): zt, zb = ctop(), ZP + R1 * .35; return (zt + zb) / 2, max((zt - zb) / 2, .01), .30 + 1.80 * cav()      # centre height, half height, half width
def prof(z):
    """Half width of the hole at height z."""
    zc, h, w = ell(); z = np.asarray(z, float); return np.where(z < zc, w, w * np.sqrt(np.clip(1 - ((z - zc) / h) ** 2, 0, 1)))


def build():
    global skirt, shell, G, pp, trk, bits, ppl, cam_, lin, crs, ys0, plug
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.arange(YC - 2.3, YC + 2.31, .10), np.array([YC - 1.1, YC + 1.1])])); xs = np.unique(np.concatenate([np.arange(0, 3.2, .2), grid(3.2, W, step=.6)])); G = Ground(ys, W, [-HA, -HA - .62, lambda y: -6.4 + .1 * np.sin(y * .7)], ['asph', 'gravel', 'sand', 'clay2'], ZB, surf=0., skin=.0, tops=['asph', 'line', 'pav', 'sand2'], topm=None, xs=xs); G.stones(20, lambda y, z: abs(y - YC) < 2.6 or abs(z - ZP) < 1.2, (.08, .22), z1=-1.4)
    A, B_ = lit('conc', .30), lit('conc2', .30); pp = []; e = [YL + .01, -7.2, -3.3, YC, 4.5, 8.4, YH - .01]
    for i, (a, b) in enumerate(zip(e, e[1:])): o = flat_(halftube(f'pp{i}', R0, R1, B_ if i % 2 else A), ZP); yspan(o, a + .03, b - .03); pp.append(o)
    lin = flat_(halftube('lin', R0 - .09, R0 - .01, 'green'), ZP, .016); trk = Tipper('trk', M['white'], M['orange']); r = np.random.default_rng(4); bits = [B().box((0, 0, 0), (float(r.uniform(.4, .8)), float(r.uniform(.4, .8)), .22), C['asph']).build(f'bt{i}', None, .03) for i in range(10)]; [o.__setitem__('p', tuple(float(v) for v in r.uniform(-1, 1, 3))) for o in bits]
    ppl = people(3); cam_ = B().box((0, 0, .22), (.34, .72, .20), C['red']).cyl((0, .36, .30), (0, .58, .30), .12, C['black'], 16).build('cam', None, .02); b = B(); [b.cyl((s * .2, y, .11), (s * .2 + s * .06, y, .11), .11, C['black'], 14) for s in (-1, 1) for y in (-.24, .24)]; w = b.build('camw', cam_); crs = cable('crs', .03); b = B(); [b.box((-.8 - 2.3 * k, 0, .012), (1.15, .13, .02), C['line']) for k in range(5)]; b.build('ln').location.y = YC
    skirt = halfcyl('skirt', 1., lit('sand2', .12), 28, True); n, m = 24, 13; U, V_ = np.meshgrid(np.linspace(0, math.pi, n + 1), np.linspace(0, math.pi / 2, m), indexing='ij'); P = np.stack([-np.sin(V_), np.cos(V_) * np.cos(U), np.cos(V_) * np.sin(U)], -1).reshape(-1, 3); I = np.arange((n + 1) * m).reshape(n + 1, m); shell = add('shell', nmesh('shell', P, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), [C[lit('sand2', .12)]], None, True))
    [setattr(o, 'location', (x, y, .0)) for o, x, y in ((tower('t1', 5.0, 3.2, 4.6, 'terra', 2, 3, 2, shop=True, hut=False), -7.4, -7.6), (tower('t2', 5.0, 3.2, 5.6, 'sky', 3, 3, 2, hut=False), -7.4, 7.6))]


def pose(t):
    c, b, lv = cav(), broke(), level(); y = G.y_; X, Y = G.X, G.Y; d = np.abs(y - YC); zt = ctop(); zb = ZP + R1 * .35; zs = np.linspace(zb, zt, 60); pr = prof(zs); hi = np.full(len(y), ZP); lo = np.full(len(y), ZP)
    for i, v in enumerate(d):
        m = pr > v
        if m.any(): hi[i], lo[i] = zs[m].max(), zs[m].min()
    pipe = np.ones(len(y), bool); lo2 = np.where(hi > ZP + .001, np.minimum(lo, ZP - R1), ZP - R1); hi2 = np.maximum(hi, ZP + R1); fall = b > .02 and True
    rad = np.sqrt(((Y - YC) / 1.75) ** 2 + ((X + .3) / 2.0) ** 2); hole = np.clip(1.25 - rad, 0, .25) / .25; dz = -hole * b * 4.2; T = dz[0]; op = T < -.05
    G.cut(T, gap=(np.where(op, np.minimum(T - .01, hi2), hi2), lo2), dz=dz - T[None], key=(round(c, 3), round(b, 3)), topm=lambda x, yy: np.where(np.sqrt(((yy - YC) / 1.75) ** 2 + ((x + .3) / 2.) ** 2) < 1.28, 3 if b > .05 else 0, np.where((np.abs(np.abs(yy - YC) - 3.7) < .10), 1, np.where(np.abs(yy - YC) > 4.4, 2, 0))))
    zc, hh, ww = ell(); vis(shell, c > .02 and b < .3); shell.location = (.004, YC, zc); shell.scale = (min(1.7, .3 + 1.6 * c), ww, hh); vis(skirt, c > .02 and b < .3); skirt.location = (.004, YC, ZP + R1 * .96); skirt.scale = (min(1.7, .3 + 1.6 * c), ww, max(.02, zc - ZP - R1 * .96))
    q = 0. if HK() else (Z('liner', 2.0) if ON('liner') else 0.); yspan(lin, YL + .02, mix(YL + .1, YH - .02, q), q > .01); u = NOW[0]; k = ON('robo-.3', 'liner+.2') and not HK(); y0 = mix(YL + .6, YC - 1.0, Z('robo-.2', 2.4)); vis(cam_, k); [vis(o, k) for o in cam_.children]; cam_.location = (-.10, y0, ZP - R0 + .02); bar(crs, (-.1, YL + .02, ZP - R0 + .3), (-.1, y0 - .3, ZP - R0 + .3), k)
    tk = 0. if HK(.2) and False else 1.; on = ON('truck-.3', 'robo-1.1') and not HK() or HK(1.0); w = NOW[0] - T_('truck'); xt = mix(-9.0, -2.9, c01((w + .3) / max(.4, T_('brk') - T_('truck') + .3))) if not HK() else -2.9; dn = 1. if HK() else (Z('brk', .5) if ON('brk') else 0.); s_ = (1 - Z('rew', .4) if HK(1.) else min(1., c01((w + .3) / .4), 1 - (Z('robo-1.5', .4) if ON('robo-1.5') else 0.))) if on else 0.
    trk.root.location = (xt, YC, .02 - .62 * dn); trk.root.rotation_euler.y = .24 * dn; machine(trk.root, .60 * s_)
    v = 0. if HK() and not HK(1.) else (1. if HK(.0) else (NOW[0] - T_('brk') if ON('brk') else -1.))
    for i, o in enumerate(bits): p_ = o['p']; vis(o, b > .05); o.location = (min(-.45, -1.1 + 1.0 * p_[0]), YC + 1.15 * p_[1], -3.2 * b + .5 * p_[2] - .3); o.rotation_euler = (p_[2] * 2 * b, p_[0] * 2 * b, p_[1] * 3); grow(o, 1. if b > .05 else 0)
    put(ppl[0], -2.4, -4.3, 0, 1.0, 1.); put(ppl[1], -3.0, 5.0, 0, -.8, 1.); put(ppl[2], -1.0, -5.2, 0, .8, 1. if ON('robo-.4', 'end') else 0.)


def overlay(p):
    t = p.t; X = .012; lv = level(); c = cav(); y = np.linspace(YL + .02, YH - .02, 60); wet = lambda P: p.poly(P, (.40, .60, .88), .44, None, 0, 1.); bot = -6.4 + .1 * np.sin(y * .7); wet(np.concatenate([p.S(y, 0 * y + min(lv, ZP - R1), X), p.S(y[::-1], bot[::-1], X)]))
    if lv > ZP + R1 + .02:
        z = np.linspace(ZP + R1, lv, 14)
        for sg, e in ((-1, YL + .02), (1, YH - .02)): b_ = YC + sg * prof(z); wet(np.concatenate([p.S(b_, z, X), p.S([e, e], [lv, ZP + R1], X)])); p.line(p.S([b_[-1], e], [lv, lv], X), BLUE, 5, 1., None, 3)
    elif lv < ZP - R1: p.line(p.S(y, 0 * y + lv, X), BLUE, 5, 1., None, 3)
    p.pipe_ = None; f = FD('gw-.1', 'cav-.6')
    if f > 0: r = np.random.default_rng(2); [p.line(p.S([v, v - .05], [z, z + .42], .0), BLUE, 4, .7 * f * (1 - Z('sand+.4', .6)), None, 0) for v, q in zip(r.uniform(YL, YH, 60), r.uniform(0, 1, 60)) for z in [6.4 * (1 - (q + t * 1.6) % 1) + .1]]
    p.lab('pipe', (.1, -5.0, ZP + .4), (-4.4, -2.2), 'pipe', 'gw+.1'); f = FD('joint', 'sand')
    if f > 0: p.ring((.1, YC, ZP + .72), f, 48, RED, 9)
    p.tg('joint', (YC + 2.0, -2.9), 'joint+.1', 'gw+.1'); f = FD('sand-.2', 'truck-.8')
    if f > 0 and lv > ZP + .3: [p.flow(p.S([YC + sg * 2.6, YC + sg * .9, YC, YC - .2, YC - 3.0], [ZP + 1.7, ZP + 1.35, ZP + .7, ZP - .35, ZP - .42], .1), 14, .35, 8, BLUE, f, ph=.4 * i) for i, sg in enumerate((-1, 1))]
    if f > 0: p.flow(p.S([YC + .1, YC, YC - .3, YC - 5.6], [ZP + 1.25, ZP + .7, ZP - .42, ZP - .50], .1), 16, .30, 9, (.80, .60, .28), f)
    p.tg('sand', (YC + 2.5, -6.0), 'sand+.2', 'climb-.1'); p.tg('gw', (-3.3, -3.35), 'gw+.3', 'climb-.3'); p.lab('cav', (.1, YC + .5, -3.2), (YC + 2.9, -2.0), 'cav+.4', 'road+.1'); p.tg('road', (YC, 1.5), 'road', 'truck-.7'); p.dust(T_('brk'), [(-.4 - .6 * i, YC + .7 * (i % 3 - 1), .2) for i in range(6)], 1.5, 1.3, 4, 56, (.70, .68, .64))
    p.lab('robo', (.1, mix(YL + .6, YC - 1.0, Z('robo-.2', 2.4)), ZP - R0 + .3), (-2.6, -6.4), 'robo+.2', 'liner-.1'); f = FD('found', 'liner')
    if f > 0: p.ring((.1, YC, ZP + .72), f, 52, GR, 10)
    p.tg('found', (YC + 2.0, -5.9), 'found+.1', 'liner'); p.tg('liner', (YC - .8, -6.3), 'liner+.3', 'end+.1'); p.tg('fill', (YC + 2.6, -2.4), 'fill+.6', 'end+.1')
