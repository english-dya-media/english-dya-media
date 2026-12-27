"""How do round piles make a tight wall? Secant piles: gaps, overlap, soft primaries, reinforced secondaries, dry pit."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '48_secant_pile_wall'; SEED = 48; FLOOR = -5.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, XW, RP, DP, D = -10.4, 10.4, 12.4, -9.8, -3.3, .72, -8.4, 5.4; PY = np.arange(-9.6, 9.7, 1.2); N = len(PY); XC = 3.0; GY = np.arange(-9.3, 9.4, 1.86)
LABELS = dict(gap=('Gaps', 'red'), leak=('Water and soil', 'red'), over=('Overlap', 'gr'), soft=('First: soft piles', ''), hard=('Then: hard piles', 'navy'), cut=('Cut into both sides', 'or'), steel=('Steel inside', 'navy'), dry=('Dry pit', 'gr'), wat=('Groundwater', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.2, 21.0), None, None, az=32, el=24, cy=1050); s.shot('D', (-3.2, 0, 0), 15.6, 14, 47)
    t = hook(s, "This wall is made of round piles. | But look: | no gaps, and no water.", 'How do circles<br>make a tight wall?')
    t = beat(s, t, 'The problem', 'Round means gaps', "Put round piles side by side, | and there is always a gap. | Water and soil come right through.", 'B', side=(0, -.3), gap=(1, 0), leak=(2, -.1)); t += .5
    t = beat(s, t, 'The trick', 'Overlap', "So the piles have to overlap. | But how do you drill a pile | into another pile?", 'D', over=(0, 0))
    t = beat(s, t, 'Step 1', 'Every second one', "First, every second pile is cast, | in soft, weak concrete.", soft=(0, .1))
    t = beat(s, t, 'Step 2', 'Cut in between', "Then a drill goes down between them, | and cuts into both sides. | These piles are strong, with steel inside.", hard=(0, 0), cut=(1, 0), steel=(2, .3)); t = max(t, s.E['hard'] + 4.6)
    t = beat(s, t, 'Together', 'One solid wall', "Now they lock together, | like teeth in a zipper.", lock=(0, .2))
    t = beat(s, t, 'Step 3', 'Dig', "The pit can go down, | even below the groundwater, | and it stays dry.", 'B', dig=(0, -.1), wat=(1, 0), dry=(2, .2)); t = max(t, s.E['dig'] + 2.2)
    close(s, t, "A chain is as strong as its weakest link. | A wall is as tight as its overlap.", 'The secret is<br>the overlap')
    s.sound('water', s.E['leak'], 2.4, -38); s.sound('drill', s.E['hard'], 4.0, -41); pops(s, 'gap over soft cut steel lock dry'); s.sound('drill', s.E['dig'], 1.8, -44)


def depth():
    if HK(): return D * (1 - Z('rew+.0', .01) * 0) if HK(.05) or True and NOW[0] < T_('rew') + 1.0 else 0
    return D * (1 - Z('over-.75', .7)) if ON('rew', 'over+.1') else D * Z('dig', 2.0)
def hk(): return NOW[0] < T_('side') + .0


def build():
    global G, prim, sec_, gp, rig, aug, stem, cages, exc, wk
    xs = [0, .12, .6, 1.2, 1.8, 2.4, XC - .003, XC + .003] + list(np.arange(3.6, W, .7)) + [W]; ys = grid(YL, YH, step=.4); G = Ground(ys, W, [wave(-3.6), wave(-7.4, .12)], ['soil', 'sand', 'clay'], ZB, tops=['grass', 'fill'], topm=lambda x, y: np.where(x > -9.6, 1, 0), xs=xs)
    b = B(); b.cyl((0, 0, DP), (0, 0, .05), RP, C['conc'], 36); m1 = b.mesh('p1'); b = B(); b.cyl((0, 0, DP - .3), (0, 0, .07), RP, C['conc2'], 36); b.box((0, 0, .09), (.62, .12, .05), C['steel']); [b.box((q * .3, 0, .09), (.09, .52, .06), C['steel']) for q in (-1, 1)]; m2 = b.mesh('p2'); prim, sec_ = [], []
    for i, y in enumerate(PY): o = add('pile', m1 if i % 2 == 0 else m2); o.location = (XW, y, 0); (prim if i % 2 == 0 else sec_).append(o)
    gp = [add('gp', m1) for _ in GY]; [setattr(o, 'location', (XW, y, 0)) for o, y in zip(gp, GY)]; rig = rigonly(); aug = auger('aug', RP - .06, 2.2, .1); stem = rod('stem', .13, M['steel'], 14); exc = Excavator('exc', M['yellow']); wk = people(2)
    G.plants('a -11.2 -9.4 .6, f -11.4 -6.6 .6, s -10.8 9.6 .7, a -11.2 7.0 .6'); G.stones(30, None, (.14, .40))


def drillpos():
    """(index of the hard pile, depth share, up) while the drill works."""
    u = (NOW[0] - T_('hard')) / .62; i = int(max(0, u)); return i, u - i


def pose(t):
    d = depth(); fr = G.xs > -XC; dz = np.zeros((G.nx, G.n)); dz[fr] = -d; G.cut(None, dz=dz, key=round(d, 3)); h = hk() or HK()
    for i, o in enumerate(prim): k = (1 - Z('rew+.15', .35)) if h else (Z(f'soft+{.10 * i:.2f}', .45) if ON('over') else 0); vis(o, k > .02); o.scale = (max(k, .02),) * 2 + (1,) if not h else (1, 1, max(k, .02))
    n = len(sec_); u, fr_ = drillpos()
    for i, o in enumerate(sec_): k = (1 - Z('rew+.15', .35)) if h else (Z(f'hard+{.62 * (i + 1) - .10:.2f}', .3) if ON('over') and i < 7 else Z('lock-.4', .4) if ON('over') else 0); vis(o, k > .02); o.scale = (max(k, .02),) * 2 + (1,) if not h else (1, 1, max(k, .02))
    for i, o in enumerate(gp): k = 0 if HK(.2) else Z(f'rew+{.55 + .03 * i:.2f}', .3) * (1 - Z('over-.35', .35)); vis(o, k > .02); o.scale = (1, 1, max(k, .02))
    m = 0 if HK() else IO('soft+.3', 'lock+.1'); i = min(u, 6) if ON('hard') else 0; y0 = PY[1 + 2 * i]; y1 = PY[1 + 2 * min(i + 1, 6)]; y = mix(y0, y1, ez(fr_, .78, .22)) if ON('hard') and i < 6 else y0; rigpose(rig, XW - 2.55, y, .03, 0, m * .55); z = mix(1.0, -7.0, math.sin(math.pi * c01(fr_ / .78)) ** .7) if ON('hard', 'lock-.1') and u < 7 else 1.0; vis(aug, m > .6); aug.location = (XW, y, z); aug.rotation_euler.z = t * 8; bar(stem, (XW, y, z + 2.1), (XW, y, 7.6), m > .6)
    e = 0 if HK() else IO('dig-.1', 'end-.1'); digging(exc, -1.35, 3.6, .02 - d, 2.9, (t - T_('dig')) * .8, 1, e * .50, .4); [put(o, -8.6, -3.0 + 7.5 * i, .02, .4, 1.15) for i, o in enumerate(wk)]


def overlay(p):
    t = p.t; f = FD('gap', 'over-.5', .3, .3); d = depth(); mids = [(a + b) / 2 for a, b in zip(GY, GY[1:])]; X = XW + RP * .6
    [p.ring((X, y, -2.4), f * (1 if 2 <= i <= 7 else 0), 26, RED, 7) for i, y in enumerate(mids)]; p.tg('gap', (0, 1.9), 'gap+.1', 'over-.5', -3); f = FD('leak', 'over-.6', .3, .3)
    for i, y in enumerate(mids): [p.stream(p.px(np.array([(X, y, -2.6 - 1.1 * j), (X + .5, y + .1, -3.0 - 1.0 * j), (X + .9, y + .1, -D + .1)])), 4, .8, 34, 7, (.30, .66, .95), f, .3 * i + .4 * j) for j in range(2)]; p.dot(p.px([(X + .8, y + .2, -D + .2)])[0], 20 * f, (.58, .40, .26), f, 0)
    p.tg('leak', (0, -6.6), 'leak+.2', 'over-.5'); pass
    if (f := FD('over', 'soft', .3, .3)) > 0:
        for i in range(6): a = np.linspace(0, 6.3, 40); y = PY[5 + i]; q = p.px(np.stack([XW + RP * np.cos(a), y + RP * np.sin(a), 0 * a + .05], -1)); p.line(q, (OR if i % 2 else NAVY), 7, f * eo(t, T_('over') + .10 * i, .3), None, 4)
        p.tag('over', p.px([(XW + 2.3, 0, 0)])[0], FD('over+.6', 'soft'), T_('over+.6'))
    L = lambda n, i, y, a, b, dx=2.6: p.label(n, (XW, PY[i], .08), p.px([(XW + dx, y, 0)])[0], FD(a, b), T_(a)); L('soft', 6, -2.6, 'soft+.9', 'hard+.4'); L('hard', 2, -4.4, 'hard+.6', 'cut'); L('cut', 5, -1.0, 'cut', 'steel+.2'); L('steel', 3, -4.6, 'steel', 'dig-.4', 2.4)
    f = FD('wat', 'end+.1', .4, .4); p.tg('wat', (0, 1.7), 'wat+.1', 'end', -6); [p.arrow(*p.px([(-7.4, y, .15), (-4.6, y, .15)]), BLUE, 16, f) for y in (-6.0, -2.0, 2.0, 6.0)]; p.tg('dry', (-2.4, -4.6), 'dry', 'end+.1', -.4)
