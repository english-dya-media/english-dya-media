"""Rock burst: 2 km of rock above, the load squeezes past the tunnel, hard rock stores it like a spring, slabs shoot out; steel net with bolts that stretch; sensors that listen."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['deep'] = flat('c_deep', '#8593a1', .9, .12, .35, 0, .3, 2.); C['deep2'] = flat('c_deep2', '#6f7d8c', .9, .12, .35, 0, .3, 2.)
else: from ov import *
FILE = '86_rock_burst'; SEED = 86; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, ZS = -10.2, 10.2, 12.4, -6.4, 7.0; RT, ZT, AN = 2.3, -1.6, 42.; NT = .42; SG = -1
LABELS = dict(km=('2,000 m', 'navy'), load=('It has to go around', 'red'), wall=('The walls get it all', 'red'), spring=('Like a spring', 'or'), burst=('Rock burst', 'red'), net=('Steel net', 'gr'), bolt=('Bolts that stretch', 'gr'), held=('Caught', 'gr'), ear=('Listening for cracks', 'blue'), out=('Everybody out', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.3, 13.4), (-.3, -1.5, 7.6), top=[(-5, 0, ZS + 3)], cy=1050)
    t = hook(s, "Deep in a mine, a wall can explode. | No gas, no dynamite. | Just rock.", 'When a tunnel wall<br>explodes')
    t = beat(s, t, 'Down there', 'Under huge pressure', "Two kilometers down, | the rock carries everything above it.", km=(0, .1)); t = max(t, s.E['km'] + 2.6)
    t = beat(s, t, 'The tunnel', 'The load goes around it', "A tunnel takes a piece of it away. | So the load has to squeeze past, | and the walls get it all.", 'B', load=(1, -.2), wall=(2, 0)); t = max(t, s.E['wall'] + 1.4)
    t = beat(s, t, 'Soft or hard?', 'Hard rock is a spring', "Soft rock would just give way. | Hard rock bends, | and stores it all, like a spring.", 'C', bend=(1, 0), spring=(2, 0)); t = max(t, s.E['spring'] + 1.6)
    t = beat(s, t, 'Suddenly', 'It lets go', "Then, in a blink, | slabs shoot out of the wall.", burst=(1, -.25)); t = max(t, s.E['burst'] + 2.4)
    t = beat(s, t, 'What helps', 'A net that stretches', "So miners hang a steel net on the wall, | with bolts that stretch | and don't break.", net=(0, .5), bolt=(1, 0), held=(2, .5)); t = max(t, s.E['held'] + 1.8)
    t = beat(s, t, 'And', 'Tiny microphones', "And small sensors in the rock | listen for cracks. | When it gets loud, everybody leaves.", 'B', ear=(0, .3), out=(2, .1)); t = max(t, s.E['out'] + 1.8)
    close(s, t, "Down there, rock never just lies around. | It waits.", 'Rock can wait<br>like a spring')
    pops(s, 'km load wall spring net bolt held ear out'); s.sound('rumble', s.E['bend'], 2.4, .22, 3); s.sound('rumble', s.E['burst'], 1.5, .75, 7); s.sound('rumble', s.E['held'], .8, .40, 4); s.sound('drill', s.E['bolt'] - .2, 1.5, .18)


def ang(): return np.radians(np.linspace(-AN, AN, 40))
FR = [(-32, 3.2, 1.6, .5), (-14, 4.4, 1.2, .62), (4, 5.2, 1.9, .66), (21, 4.0, 2.4, .60), (36, 2.8, 1.5, .48)]
def notch(): return 1. if ON('burst', 'net-.45') else 0.
def hb():
    """Bulge of the held wall 0..1."""
    return Z('held', .35) if ON('held') else 0.


def build():
    global G, br, br2, fl, frg, net, S, bolts, plates, ppl, hf, wh, sens
    c = RT * math.cos(math.radians(AN)); ys = grid(YL, (-RT,), (RT,), YH, step=.22); ys = np.unique(np.round(np.concatenate([ys, cosy(-RT, RT, 41), SG * np.linspace(RT * .6, RT + NT, 30)]), 4)); G = Ground(ys, W, [wave(ZS - 1.2, .1), wave(ZS - 3.2, .15), wave(1.9, .15)], ['fill', 'lime', 'deep', 'deep2'], ZB, surf=ZS, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 2.6) & (x > -9) & (x < -2.5), 1, 0)); G.stones(56, lambda y, z: math.hypot(y, z - ZT) < 4.4, (.12, .36))
    br = bore('br', RT, 9.0, lit('deep', .30), 56, face=lit('deep2', .18)); br.location.z = ZT; aa = np.linspace(0, 2 * math.pi, 120, endpoint=False); rr = np.where(np.abs((aa + math.pi) % (2 * math.pi) - math.pi) < math.radians(AN), RT + NT - .015, RT); m_ = len(aa); br2 = add('br2', nmesh('br2', [(x, SG * R_ * math.cos(v), R_ * math.sin(v)) for x in (0., -9.0) for v, R_ in zip(aa, rr)], [(i, (i + 1) % m_, m_ + (i + 1) % m_, m_ + i) for i in range(m_)] + [tuple(range(m_, 2 * m_))], [C[lit('deep', .30)], C[lit('deep2', .18)]], [0] * m_ + [1])); br2.location.z = ZT; fl = slab('fl', -1.72, 1.72, ZT - 1.62, ZT - 1.44, 'conc2', .0, -9.0)
    frg = []; a = np.radians
    for i, (d, v, w_, h) in enumerate(FR):
        u = np.radians(np.linspace(-10, 10, 7)); pl = [(RT * math.cos(q), RT * math.sin(q)) for q in u] + [((RT + NT) * math.cos(q), (RT + NT) * math.sin(q)) for q in u[::-1]]; o = extrude(f'fr{i}', [(SG * (y - RT - NT / 2), z) for y, z in pl][::SG], .02, -2.3, 'deep2', .03); frg.append(o)
    b = B(); u = ang()
    for k in range(9): x = -.02 - .34 * k; P = [(x, SG * (RT - .07) * math.cos(q), (RT - .07) * math.sin(q)) for q in u[::2]]; [b.cyl(p, q, .022, M['galv'], 6) for p, q in zip(P, P[1:])]
    for q in u[::3]: [b.cyl((-.02 - .34 * k, SG * (RT - .07) * math.cos(q), (RT - .07) * math.sin(q)), (-.02 - .34 * (k + 1), SG * (RT - .07) * math.cos(q), (RT - .07) * math.sin(q)), .022, M['galv'], 6) for k in range(8)]
    net = b.build('net'); net.location.z = ZT; S = Soft(net); bolts = [rod(f'bo{i}', .06, C['yellow'], 10) for i in range(4)]; plates = [B().box((0, 0, 0), (.42, .06, .42), M['steel']).build(f'pl{i}') for i in range(4)]
    ppl = people(3); b = B(); [b.cyl((sx * .9 - .0, sy * .9, 0), (sx * .32, sy * .32, 3.1), .10, C['navy'], 8) for sx in (-1, 1) for sy in (-1, 1)]; [b.box((0, 0, z), (1.9 * (1 - z / 4.6), 1.9 * (1 - z / 4.6), .10), C['navy']) for z in (1.0, 2.0)]; b.box((0, 0, 3.15), (.9, .9, .14), C['navy']); b.box((0, 2.0, .7), (1.8, 1.6, 1.4), C['terra']); b.box((0, 2.0, 1.45), (2.0, 1.8, .12), C['slate']); hf = b.build('hf'); hf.location = (-5.6, -.4, ZS + .02); wh = B().cyl((-.06, 0, 0), (.06, 0, 0), .55, C['red'], 26).cyl((-.08, 0, 0), (.08, 0, 0), .16, C['white'], 14).build('wh', hf); wh.location = (0, 0, 3.6)
    sens = [B().cyl((-.05, 0, 0), (.08, 0, 0), .15, C['yellow'], 18).build(f'se{i}') for i in range(4)]; G.plants('f -7.6 -7.0 .8, t -4.4 7.4 .8, s -2.2 5.6 .8, a -9.0 5.0 .7, s -1.8 -7.6 .7')


SE = [(-4.6, 1.0), (4.9, .6), (-4.4, -4.6), (4.6, -4.8)]; BA = [-33, -11, 11, 33]
def pose(t):
    ys = G.y_; T, b = circgap(ys, (0, ZT, RT)); n = notch()
    if n: yy = SG * ys; q = (yy > RT * math.cos(math.radians(AN)) + .02) & (yy < RT + NT - .01); r = np.maximum(yy[q], .1); hh = np.minimum(np.sqrt(np.maximum((RT + NT) ** 2 - r ** 2, 0)), r * math.tan(math.radians(AN))); T[q] = np.where(yy[q] < RT - .01, np.maximum(T[q], ZT + hh), ZT + hh); b[q] = np.minimum(b[q], ZT - hh)
    G.cut(None, gap=(T, b), key=n); vis(br, not n); vis(br2, bool(n))
    u = NOW[0] - T_('burst')
    for i, ((d, v, w_, h), o) in enumerate(zip(FR, frg)):
        vis(o, n > 0 and u >= 0); a = math.radians(d); y0, z0 = (RT + NT / 2) * math.cos(a), ZT + (RT + NT / 2) * math.sin(a); uu = max(0., u); fz = ZT - 1.40 + .16 + .10 * (i % 2); tf = (1.2 * .25 + math.sqrt(max(.01, .09 + 2 * 9.8 * max(.05, z0 - fz)))) / 9.8; k = min(uu, tf); y = y0 - v * .92 * k * (1.15 - .15 * k); z = max(fz, z0 + .3 * k - 4.9 * k * k); y = max(y, -1.2 + .3 * i); o.location = (0, SG * y, z); o.rotation_euler.x = SG * (a + w_ * 1.5 * min(1, uu / tf) + (math.pi / 2 - (a + w_ * 1.5)) * c01((uu - tf * .7) / .25) * (1 if i % 2 else .85))
    k = Z('net', .8) if ON('net') else 0.; vis(net, k > .02); h_ = hb()
    def f(V): r = np.hypot(V[:, 1], V[:, 2]); g = 1 - .15 * h_ * np.exp(-(np.arctan2(V[:, 2], SG * V[:, 1]) / .42) ** 2) * sms(-3.4, -.3, V[:, 0]) - .30 * (1 - k); V[:, 1] *= g; V[:, 2] *= g; return V
    S.move(f)
    for i, (o, p_) in enumerate(zip(bolts, plates)):
        a = math.radians(BA[i]); q = Z(f'bolt-.3+{0}'.replace('+0', ''), .8) if ON('bolt-.3') else 0.; r0 = RT - .10 - .30 * h_ * math.exp(-(a / .42) ** 2); y, z = SG * math.cos(a), math.sin(a); bar(o, (.06, r0 * y, ZT + r0 * z), (.06, (r0 + max(.02, 2.2 * q)) * y, ZT + (r0 + max(.02, 2.2 * q)) * z), q > .02); vis(p_, q > .02); p_.location = (-.12, r0 * y, ZT + r0 * z); p_.rotation_euler.x = SG * a
    fz = ZT - 1.44; esc = Z('out', 1.6); gone = ON('burst-.8', 'net-.3')
    put(ppl[0], -1.6 - 6.5 * esc, .1, fz, 0 if not ON('out') else math.pi, 1.02 * (0 if gone else 1) * (1 - Z('out+1.2', .5))); put(ppl[1], -2.8 - 5.2 * esc, 1.0, fz, .4 if not ON('out') else math.pi, 1.02 * (0 if gone else 1) * (1 - Z('out+1.2', .5))); put(ppl[2], -4.4, -4.4, ZS, .3, 1.05); wh.rotation_euler.x = t * 1.2
    for i, (o, (y, z)) in enumerate(zip(sens, SE)): o.location = (.0, y, z); grow(o, POP(f'ear+{.15 * i:.2f}') if ON('ear') else 0)


def path(y0, side=1):
    z = np.linspace(ZS - 1.6, ZB + .5, 70) if not ON('bend-.3', 'ear-.5') else np.linspace(ZT + 3.1, ZT - 3.3, 60); d = np.exp(-((z - ZT) / 2.7) ** 2); y = np.sign(y0) * np.sqrt(y0 ** 2 + (RT + .28) ** 2 * d * np.exp(-abs(y0) / 6.0)); return y, z


def overlay(p):
    t = p.t; X = .10; f = FD('km-.2', 'bend-.6') + FD('ear-.3', 'end+.2')
    if f > 0:
        zz = 3.6; v = np.linspace(YL, YH, 27); w = .16 * np.where(np.arange(27) % 2, 1, -1); p.poly(np.concatenate([p.S(v, zz + .20 + w, X), p.S(v[::-1], (zz - .20 + w)[::-1], X)]), (.93, .96, .98), .96 * f, None, 0, f); [p.line(p.S(v, zz + s_ * .20 + w, X), NAVY, 5, f, None, 0) for s_ in (-1, 1)]
    f = FD('km', 'load-.6')
    if f > 0: p.arrow(p.S(6.6, 1.2, X)[0], p.S(6.6, ZS - .1, X)[0], NAVY, 10, f); p.arrow(p.S(6.6, 1.2, X)[0], p.S(6.6, ZT, X)[0], NAVY, 10, f); p.tag('km', p.S(6.6, 1.4, X)[0], f, T_('km'))
    f = (FD('load-.3', 'bend') * 1.0 + FD('bend', 'burst-.1') * .45)
    if f > 0:
        for y0 in (-6.6, -4.9, -3.2, -1.6, -.4, .4, 1.6, 3.2, 4.9, 6.6): y, z = path(y0); p.line(p.S(y, z, X), RED, 5, .55 * f, None, 0); p.flow(p.S(y, z, X), 9, .22, 9, RED, f, ph=abs(y0) * .13)
    p.tg('load', (-6.6, 1.6), 'load', 'bend-.3'); f = FD('wall', 'burst-.05')
    if f > 0: a = ang(); [p.glow(p.S(sg * (RT + .10) * np.cos(a), ZT + (RT + .10) * np.sin(a), X), RED, 13, f * (.7 + .3 * math.sin(t * 6))) for sg in (-1, 1)]
    p.tg('wall', (0, -5.3), 'wall', 'bend-1.3')
    g = 1.0 * Z('bend', 1.6) if ON('bend', 'burst+.02') else (.8 * Z('held-1.2', 1.0) if ON('held-1.2', 'end+.2') else 0.)
    if g > 0:
        a = ang()
        for i, r in enumerate((.12, .26, .40)): u = c01(g * 1.5 - .25 * i); q = a[np.abs(a) <= math.radians(AN) * u + 1e-3]; len(q) > 2 and p.line(p.S(SG * ((RT + r) * np.cos(q) - .16 * g * np.exp(-(q / .5) ** 2) * (1 - i / 3)), ZT + (RT + r) * np.sin(q), X), NAVY, 5, .9, None, 3)
    p.lab('spring', (X, SG * (RT + .3), ZT + .5), (-1.4, ZT + 3.0), 'spring', 'burst'); [p.ar((SG * (RT + .9), ZT + s_ * 2.6), (SG * (RT + .25), ZT + s_ * 1.5), 'bend', 'burst', RED, 15, X) for s_ in (-1, 1)]; p.dust(T_('burst'), [(-.3, SG * (RT - .2), ZT + z) for z in (-1.2, -.6, 0, .6, 1.2)], 1.8, .5, 3, 62, (.80, .83, .86)); p.tg('burst', (.6, ZT + 3.0), 'burst+.1', 'net-.5')
    p.lab('net', (-.8, SG * (RT - .1), ZT - .5), (-1.6, ZT - 3.2), 'net+.5', 'ear-.7'); p.lab('bolt', (.1, SG * 3.0, ZT + 1.72), (-1.2, ZT + 3.2), 'bolt+.4', 'ear-.7'); p.tg('held', (2.6, ZT + 2.7), 'held+.2', 'ear-.7'); p.dust(T_('held'), [(-.3, SG * (RT - .1), ZT + z) for z in (-.5, .2, .8)], 1.0, .3, 5, 34, (.80, .83, .86))
    for i, (y, z) in enumerate(SE): p.waves((.1, y, z), FD(f'ear+{.2 + .15 * i:.2f}', 'end+.4'), BLUE if not ON('out') else RED, 58)
    p.tg('ear', (-6.3, -3.1), 'ear+.2', 'end+.2'); p.tg('out', (0, ZT + 3.1), 'out', 'end+.2')
