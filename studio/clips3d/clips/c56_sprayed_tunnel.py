"""How do you tunnel without a big machine? Sequential excavation: short steps, sprayed concrete, steel arches, bench and closed ring, measuring."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '56_sprayed_concrete_tunnel'; SEED = 56; FLOOR = -.4; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, HT, RT, HM, ZS = -11.6, 11.4, 12.4, -4.2, 4.7, 2.75, 2.05, 7.4; F0, ST = -.6, 1.25
LABELS = dict(step=('One meter', 'red'), top=('Top half first', 'or'), spray=('Sprayed concrete', ''), arch=('Steel arches', 'navy'), bench=('Lower half', 'or'), ring=('Closed ring', 'gr'), aim=('Measured every day', 'blue'), more=('More support', 'red'), soil=('Soil', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 2.3, 21.4), (-.6, 2.5, 13.4), top=[(-6, 4, ZS + 4)], az=33, cy=1040)
    t = hook(s, "No giant drill, no ready-made rings. | This tunnel is dug with a simple excavator, | one meter at a time.", 'How do you tunnel<br>without a big machine?')
    t = beat(s, t, 'The secret', 'Be quick', "A hole in soft ground stays open | only for a short time. | So you dig a short step, | and close it right away.", 'B', soil=(0, .2), step=(2, 0))
    t = beat(s, t, 'Step 1', 'Dig the top half', "First, the excavator takes out the top half. | Just one meter, then it stops.", 'C', d1=(0, .3), top=(0, .5), stop=(1, .4)); t = max(t, s.E['d1'] + 2.6)
    t = beat(s, t, 'Step 2', 'Spray', "Then a robot sprays concrete onto the soil. | It sticks, | and gets hard within hours.", spray=(0, .3)); t = max(t, s.E['spray'] + 2.8)
    t = beat(s, t, 'Step 3', 'Add an arch', "A steel arch goes in, | and a second layer covers it.", arch=(0, .1), lay2=(1, 0))
    t = beat(s, t, 'Step 4', 'Close the ring', "The lower half follows close behind, | until the concrete forms a closed ring. | Only a ring can hold the ground for good.", 'B', bench=(0, .1), ring=(1, .3))
    t = beat(s, t, 'Every day', 'Measure', "And every day, small targets on the wall are measured. | If the tunnel squeezes in, | it gets more support.", aim=(0, .2), more=(2, 0))
    s.ev(run=t + .2); close(s, t, "It's slower than a machine. | But it can take any shape.", 'Slower, but<br>any shape')
    s.sound('drill', s.E['d1'], 2.2, -43); s.sound('water', s.E['spray'], 2.6, -36); pops(s, 'step arch ring aim more'); s.sound('water', s.E['lay2'], 1.2, -40); s.sound('drill', s.E['bench'], 2.0, -44)


def F():
    """Face of the top half."""
    if HK(): return mix(YH + .2, F0, Z('rew', .9))
    return F0 + ST * Z('d1', 2.2) + 2 * ST * Z('bench', 3.4) + 5.2 * Z('run', 2.6)
def SP(): return mix(YH - .5, F0 - .1, Z('rew', .9)) if HK() else F0 - .1 + ST * Z('spray', 2.6) + 2 * ST * Z('bench+.5', 3.3) + 5.2 * Z('run+.2', 2.6)
def BN(): return mix(YH - 3, -7.2, Z('rew', .9)) if HK() else -7.2 + 4.6 * Z('bench', 2.8) + 5.2 * Z('run', 2.6)


def prof(r, z0, z1, n=22):
    """Half profile (x, z) between two heights."""
    a = np.linspace(math.pi / 2, math.pi * 1.10, 40); R1 = RT - r; zc = HT - RT; P = np.concatenate([np.stack([R1 * np.cos(a), zc + R1 * np.sin(a)], -1), [[-R1 * .93, .55], [-R1 * .74, .0 + r]]]); z = np.linspace(z1 - r if z1 == HT else z1, z0 + (r if z0 == 0 else 0), n); return np.stack([np.interp(-z, -P[:, 1], P[:, 0]), z], -1)


def build():
    global G, tsoil, tlin, lsoil, llin, crown, inv, bnch, faceT, faceB, ribs, exc, rob, noz, tr, dots, exc2
    ys = grid(YL, YH, step=.3); G = Ground(ys, W, [lambda y: 5.9 + .10 * np.sin(y * .6), wave(-1.6)], ['fill', 'soil', 'clay'], ZB, surf=ZS, tops=['grass', 'pav'], topm=lambda x, y: np.where(np.abs(x + 9.8) < 1.0, 1, 0))
    def sh(n, r, z0, z1, m): h = prof(r, z0, z1); k = len(h); return add(n, nmesh(n, [(q[0], y, q[1]) for y in (0, 1) for q in h], [(i, i + 1, i + 1 + k, i + k) for i in range(k - 1)], [C[m]], None, True))
    LS, LC = lit('soil2', .28), lit('conc', .34); tsoil, tlin, lsoil, llin = sh('ts', 0, HM, HT, LS), sh('tl', .13, HM, HT, LC), sh('ls', 0, 0, HM, LS), sh('ll', .13, 0, HM, LC); crown = B().box((.03, .5, HT - .08), (.06, 1, .20), C['conc']).build('cr'); inv = B().box((-RT * .37, .5, .06), (RT * .74, 1, .20), C['conc']).build('inv'); bnch = B().box((-RT / 2 + .0, .5, HM - .03), (RT - .02, 1, .06), C[LS]).build('bn')
    h = prof(0, HM, HT); faceT = add('fT', nmesh('fT', [(q[0], 0, q[1]) for q in h] + [(0, 0, HM), (0, 0, HT)], [tuple(range(len(h) + 2))], [C[LS]])); h = prof(0, 0, HM); faceB = add('fB', nmesh('fB', [(q[0], 0, q[1]) for q in h] + [(0, 0, 0), (0, 0, HM)], [tuple(range(len(h) + 2))], [C[LS]])); ribs = []
    for i, y in enumerate(np.arange(YL + .8, YH, ST)):
        a = tube(f'ra{i}', [(q[0] + .02, 0, q[1]) for q in prof(.20, HM, HT, 18)], .075, 'navy', 8); b_ = tube(f'rb{i}', [(q[0] + .02, 0, q[1]) for q in prof(.20, 0, HM, 14)], .075, 'navy', 8); a.location.y = b_.location.y = y; ribs.append((a, b_, y))
    exc = Excavator('exc', M['yellow']); b = B(); tracks(b, 2.6, 1.5, .4, .55); b.box((-.2, 0, .95), (2.2, 1.2, .7), M['orange']); b.box((-.9, 0, 1.5), (.7, 1.0, .5), M['dark']); b.cyl((.5, 0, 1.3), (1.9, 0, 2.5), .10, M['orange'], 12); b.cyl((1.9, 0, 2.5), (3.1, 0, 2.5), .08, M['orange'], 12); b.cyl((3.1, 0, 2.5), (3.5, 0, 2.7), .07, M['dark'], 12); rob = b.build('rob', None, .02)
    dots = [B().box((-.02, 0, 0), (.05, .24, .24), C['white']).box((.01, 0, 0), (.04, .10, .10), C['red']).build('aim') for _ in range(4)]; hs = tower('hs', 4.6, 4.4, 3.2, 'terra', 2, 3, 3, 'slate', hut=False); hs.location = (-4.4, 5.6, ZS + .02); h2 = house('h2', 4.0, 3.8, 2.2, 'cream', 'roof'); h2.location = (-4.0, -5.6, ZS); tr = TrafficY(YL, YH, (-9.8, 2.6, 0, '#e8452f'), (-9.8, 2.6, 11, '#f7f7f4', True)); G.plants('a -7.0 -9.8 .5, s -2.2 .4 .7, f -6.6 .8 .5, t -1.6 9.6 .7, a -6.6 10.0 .5')
    G.stones(44, lambda y, z: -.4 < z < HT + .5, (.14, .38))


def ysc(o, y1, on=True): L = min(y1, YH - .02) - (YL + .02); vis(o, on and L > .02); o.location.y = YL + .02; o.scale.y = max(L, .01)


def pose(t):
    f, s, b = F(), min(SP(), F() - .02), BN(); y = G.ys; G.cut(gap=(np.where(y < f, HT, 3.3), np.where(y < f, np.where(y < b, 0., HM), 3.3)), key=(round(f, 3), round(b, 3))); ysc(tsoil, f); ysc(tlin, s); ysc(crown, s); ysc(lsoil, b); ysc(llin, b - .7); ysc(inv, b - .7); vis(bnch, f - b > .05); bnch.location.y = b; bnch.scale.y = max(.01, min(f, YH) - b); vis(faceT, f < YH - .05); faceT.location.y = f - .004; vis(faceB, b < YH - .05); faceB.location.y = b - .004
    arc_ = 0 if HK() else Z('arch', .5)
    for a, b_, yy in ribs: new = F0 - .3 < yy < F0 + ST - .2 and not HK(); k = arc_ if new else (1 if yy < s - .1 else 0); vis(a, k > .03 and yy < s + .3); a.location.z = -1.6 * (1 - k); vis(b_, yy < b - .9)
    e = 0 if HK() else max(IO('d1-.4', 'spray+.1', .35, .3), IO('bench-.1', 'aim-.2', .35, .3)); on2 = ON('bench-.1'); digging(exc, -1.25, (b - 2.1) if on2 else f - 2.3, .10 if on2 else HM + .02, math.pi / 2, (t - T_('bench' if on2 else 'd1')) * .8, 1, e * .40, .55); r_ = 0 if HK() else IO('spray-.3', 'arch+.1', .35, .3) + IO('lay2-.4', 'bench-.1', .3, .3); rob.location = (-1.3, s - 3.0, HM + .02); rob.rotation_euler.z = math.pi / 2; grow(rob, r_ * .82)
    for i, o in enumerate(dots): h = prof(.13, HM, HT, 22)[(3, 9, 15, 20)[i]]; o.location = (h[0] + .06, min(s - 2.2, -2.6), h[1]); grow(o, 0 if HK() else POP(f'aim+{.12 * i:.2f}', .3)); o.rotation_euler.y = 0
    tr.run(ZS + .03, 1.)


def overlay(p):
    t = p.t; f, s, b = F(), min(SP(), F() - .02), BN(); p.tg('soil', (6.8, 2.6), 'soil', 'top-.2'); a = 'step'; q = FD('step', 'top-.1')
    if q > 0: p.poly(p.S([F0, F0 + ST, F0 + ST, F0], [HM, HM, HT, HT]), RED, .35, RED, 7, q, (18, 12)); p.tag('step', p.S(F0 + ST * .5, HT + 1.2)[0], q, T_('step'))
    p.tg('top', (4.6, 3.4), 'top+.3', 'spray-.2')
    for ev, d in (('spray', 2.6), ('lay2', 1.4)):
        g = FD(ev, f'{ev}+{d}', .2, .3)
        if g > 0: r = np.random.default_rng(int(t * 30)); n = p.px([(-1.3, s - 3.0 + 2.9, HM + 2.25)])[0]; hh = prof(.05, HM + .2, HT, 20); w = hh[int((t * 9) % 20)]; e = p.px([(w[0] + .1, s + .2, w[1])])[0]; [p.dot(n + (e - n) * u + r.uniform(-14, 14, 2) * (.3 + u), r.uniform(4, 9), (.80, .80, .77), g * .95, 0) for u in r.uniform(0, 1, 46)]
    p.lab('spray', (.05, F0 - .7, HT - .06), (-4.4, HT + 1.5), 'spray+.9', 'arch'); p.lab('arch', (-.9, F0 + ST - .6, HT - .7), (4.8, 5.6), 'arch+.3', 'bench-.3'); p.lab('bench', (.1, b + .1, .9), (4.4, 1.0), 'bench+.2', 'ring+.6'); g = FD('ring', 'aim-.2')
    if g > 0: y0 = -7.4; h = prof(.02, 0, HT, 40); n = max(2, int(40 * eo(t, T_('ring'), .8))); p.glow(p.px(np.stack([h[:, 0], 0 * h[:, 0] + y0, h[:, 1]], -1))[:n], GR, 11, g); p.tag('ring', p.S(-7.2, HT + 1.4)[0], g, T_('ring+.2'))
    y = min(s - 2.2, -2.6); [p.waves((.0 + prof(.13, HM, HT, 22)[i][0], y, prof(.13, HM, HT, 22)[i][1]), FD('aim+.3', 'more+1'), BLUE, 46) for i in (3, 9, 15, 20)]; p.lab('aim', (-1.2, y, HT - .6), (-6.2, HT + 1.4), 'aim+.4', 'more'); [p.ar((-4.6, z0), (-4.6, z1), 'more-.6', 'end', RED, 17) for z0, z1 in ((HT + 1.5, HT + .3), (-1.4, -.2))]; p.tg('more', (-2.0, -1.4), 'more', 'end')
