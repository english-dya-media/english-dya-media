"""Soldier pile wall: steel posts every two meters, dig a step, slide boards in, soil arches between posts, anchors when deeper, water comes through the gaps, posts used again."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['bd0'] = flat('c_bd0', '#d9a765', .8, .10, 2.); C['bd1'] = flat('c_bd1', '#c8914f', .8, .10, 2.)
else: from ov import *
FILE = '78_soldier_piles'; SEED = 78; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.2; YW = -1.6; DS, NR = 1.5, 4; XP = [.08 - 2.35 * i for i in range(6)]; ZT, ZE = .9, -8.9; AZ = -1.9
LABELS = dict(post=('Steel posts', 'navy'), two=('About 2 meters', 'or'), dig=('Dig 1.5 m', 'or'), board=('Wooden boards', 'navy'), arch=('The soil makes an arch', 'or'), small=('Boards: little load', 'gr'), big=('Posts: most of the load', 'red'), anc=('Anchors', 'gr'), pull=('Pull back', 'gr'), gw=('Groundwater', 'blue'), leak=('Through the gaps', 'red'), again=('Pulled out, used again', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (1.4, -2.6, 12.0), (.6, -3.4, 13.0), top=[(-1, 0, 5.4)], cy=1090); s.shot('D', (-3.4, -1.6, -.2), 11.2, 24, 56)
    t = hook(s, "Steel posts and wooden boards. | That's all that holds up this pit. | Is that enough?", 'Steel posts and<br>wooden boards')
    t = beat(s, t, 'First', 'The posts', "First, steel posts go into the ground, | one every two meters or so.", post=(0, .1), two=(1, 0)); t = max(t, s.E['two'] + 1.5)
    t = beat(s, t, 'Then', 'Dig, slide, repeat', "Then the crew digs a meter and a half, | and slides boards in between the posts. | And again, | and again.", 'B', dig=(0, .1), board=(1, .1)); t = max(t, s.E['board'] + 4.6)
    t = beat(s, t, 'So thin?', 'The ground helps', "The boards are only ten centimeters thick. | But the soil makes an arch from post to post. | So the posts carry most of the load.", 'D', thin=(0, 0), arch=(1, 0), big=(2, 0)); t = max(t, s.E['big'] + 1.8)
    t = beat(s, t, 'When it gets deep', 'Anchors', "When the pit gets deeper, | anchors hold the posts back.", 'B', anc=(1, -.2)); t = max(t, s.E['anc'] + 2.0)
    t = beat(s, t, 'The weak spot', 'Water', "But the wall isn't watertight. | Below the groundwater, | water and sand come through the gaps.", 'C', gw=(1, 0), leak=(2, .1)); t = max(t, s.E['leak'] + 2.4)
    close(s, t, "It's one of the oldest walls for a deep pit. | And still one of the cheapest.", 'Old, simple,<br>still around')
    pops(s, 'post two board arch big anc gw leak'); [s.sound('rumble', s.E['post'] + .22 * i, .4, .30, 3) for i in range(6)]; s.sound('drill', s.E['dig'], 1.2, .18); s.sound('drill', s.E['board'] + 1.2, 2.4, .14); s.sound('drill', s.E['anc'], 1.2, .20); s.sound('water', s.E['leak'], 3.0, .26)


def st():
    """(posts in 0..6, rows dug as a number, rows of boards, anchors 0..1, water below)."""
    if HK(.4): return 6., 4., 4., 1., 0.
    if not ON('dig'): return 0. if not ON('post') else 6 * c01((NOW[0] - T_('post')) / 1.5), 0., 0., 0., 0.
    d = Z('dig', 1.0) + Z('board+1.0', .8) + Z('board+2.2', .8) + Z('board+3.4', .8); r = c01((NOW[0] - T_('board')) / .8) + c01((NOW[0] - T_('board+1.8')) / .7) + c01((NOW[0] - T_('board+3.0')) / .7) + c01((NOW[0] - T_('board+4.2')) / .7)
    return 6., d, r, Z('anc', 1.1) if ON('anc') else 0., (Z('leak+.3', 3.0) if ON('leak') and not ON('end') else 0.)


def build():
    global G, posts, bds, anc, blb, hd, ex, pud, ppl
    ys = grid(YL, (YW - .22,), (YW + .22,), YH, step=.35); G = Ground(ys, W, [wave(-3.6)], ['soil', 'sand'], ZB, tops=['grass', 'sand', 'pav'], topm=lambda x, y: np.where((y > YW - 2.6), 2, 0)); G.stones(34, lambda y, z: y > YW - .9 and z > -6.8, (.12, .34))
    posts = [ibeam(f'po{i}', ZT - ZE, .44, .44, 'steel', .08) for i in range(6)]; bds = []
    for i, o in enumerate(posts): o.location = (XP[i], YW, ZE)
    for r in range(NR):
        for i in range(6):
            x1 = XP[i] - .06; x0 = (XP[i + 1] + .06) if i < 5 else -W + .02; b = B(); n = 5; h = DS / n
            for k in range(n): b.box(((x0 + x1) / 2, 0, -h * (k + .5)), (x1 - x0, .15, h - .035), C[f'bd{(k + i) % 2}'])
            o = b.build(f'b{r}_{i}', None, .015); o['r'], o['i'] = r, i; bds.append(o)
    anc = [rod(f'an{i}', .075, M['galv'], 12) for i in range(6)]; blb = [rod(f'bl{i}', .30, C['conc'], 18) for i in range(1)]; hd = [B().box((0, .12, 0), (.62, .24, .62), C['yellow']).build(f'hd{i}', None, .03) for i in range(6)]
    ex = Excavator('ex', M['yellow']); y = np.linspace(YW + .25, YH - .004, 30); pud = Water('pud', y, 0 * y - 6.02, W - .02, level=-5.9, amp=.03); ppl = people(1)
    for q in ('a -9.6 -8.6 .8', 'f -11.0 -5.6 .8', 's -3.4 -8.8 .8', 't -5.0 -6.6 .6'): flora(q, 0)


def pose(t):
    n, d, r, a, w = st(); dep = DS * d; G.cut(lambda y: np.where(y > YW, -dep, 0.), key=round(d, 3), topm=lambda x, y: np.where(y > YW, 1 if d > .02 else 2, np.where(y > YW - 2.6, 2, 0)))
    for i, o in enumerate(posts): u = c01(n - i); vis(o, u > .01); o.location.z = ZE + 6.0 * (1 - u * u * (3 - 2 * u))
    for o in bds: u = c01((r - o['r']) * 1.6 - .1 * o['i']); vis(o, u > .02); o.location = (0, YW, -DS * o['r'] + .10 + 1.6 * (1 - eo(u, 0, 1)))
    for i in range(6): p0 = np.array([XP[i] + .02, YW + .1, AZ]); q = p0 + np.array([0, -7.2, -3.1]) * a; bar(anc[i], tuple(p0), tuple(q), a > .03); grow(hd[i], c01(a * 1.5)); hd[i].location = (XP[i], YW + .22, AZ); hd[i].rotation_euler.x = -.4
    q1 = np.array([.05, YW + .1, AZ]) + np.array([0, -7.2, -3.1]) * .55; q2 = np.array([.05, YW + .1, AZ]) + np.array([0, -7.2, -3.1]) * 1.0; bar(blb[0], tuple(q1), tuple(q2), a > .95)
    b_ = IO('dig-.1', 'thin-.6', .4, .4) if not HK() and ON('dig-.2') else (1. if HK(.2) else 0.); digging(ex, -4.6, 5.0, -dep, math.pi, t * .45, 1, .62 * b_); put(ppl[0], -2.4, .6, -dep, 1.2, .95 * (1. if HK(.3) or (d > .9 and not ON('gw-.5')) or ON('end+.3') else 0.)); pud.level(-6.0 + .55 * w, 0 * pud.ys - 6.02); vis(pud.o, w > .05)


def overlay(p):
    t = p.t; n, d, r, a, w = st(); p.lab('post', (XP[1], YW, .5), (-6.4, 3.8), 'post+.5', 'dig-.4'); f = FD('two', 'dig-.4')
    if f > 0: q = p.px([(XP[1], YW + .5, 1.15), (XP[2], YW + .5, 1.15)]); p.arrow(q[0], q[1], OR, 12, f, 2.2); p.arrow(q[1], q[0], OR, 12, f, 2.2)
    p.tg('two', (4.6, 3.0), 'two', 'dig-.4', -4.); p.tg('dig', (6.8, .4), 'dig+.2', 'board+.4'); p.lab('board', (XP[1] + 1.0, YW + .1, -.9), (4.8, 2.4), 'board+.3', 'thin-.5'); f = FD('arch', 'anc-.8')
    if f > 0:
        for i in range(5):
            x0, x1 = XP[i], XP[i + 1]; u = np.linspace(0, 1, 24)
            for k, h in enumerate((1.0, 1.7)): v = POP(f'arch+{.08 * i + .3 * k:.2f}', .5); q = p.px([(mix(x0, x1, s_), YW - .30 - h * v * 4 * s_ * (1 - s_), .08) for s_ in u]); p.line(q, OR, 12, f * min(1, v), None, 4)
        g = FD('big', 'anc-.8')
        for i in range(5): q = p.px([(XP[i], YW - 2.5, .1), (XP[i], YW - .55, .1)]); g > 0 and p.arrow(q[0], mix(q[0], q[1], Z('big', .5)), RED, 20, g)
        for i in range(5): x = (XP[i] + XP[i + 1]) / 2; q = p.px([(x, YW - 1.0, .1), (x, YW - .35, .1)]); g > 0 and p.arrow(q[0], q[1], GR, 9, g)
    p.tag('arch', (540, 560), FD('arch+.2', 'big-.1'), T_('arch+.2')); p.tag('big', (540, 560), FD('big', 'anc-.8'), T_('big')); p.tag('small', (560, 1330), FD('big+.7', 'anc-.8'), T_('big+.7'))
    p.lab('anc', (.1, YW - 3.4, AZ - 1.5), (-5.6, 1.6), 'anc+.4', 'gw-.5'); p.ar((YW - .8, -.95), (YW - 3.0, -1.9), 'anc+.9', 'gw-.5', GR, 18, .12)
    f = FD('gw', 'end'); y0 = YW - .14
    if f > 0: z = -3.3 + .04 * np.sin(np.linspace(0, 9, 40) + t * 2); yy = np.linspace(YL, y0, 40); p.poly(np.concatenate([p.S(yy, z, .06), p.S([y0, YL], [ZB + .1, ZB + .1], .06)]), BLUE, .34, None, 0, f); p.line(p.S(yy, z, .06), BLUE, 6, f, None, 2)
    p.tg('gw', (-6.6, -4.6), 'gw', 'end'); f = FD('leak', 'end')
    if f > 0:
        for i, (x, z) in enumerate(((-.9, -4.05), (-1.8, -4.8), (-3.4, -4.4), (-4.3, -5.2), (-5.8, -4.6), (-7.0, -5.0), (-8.4, -4.4))): v = np.linspace(0, 1, 14); q = p.px([(x, YW + .1 + 1.3 * s_, z - .0 - (5.95 + z) * s_ ** 2) for s_ in v]); p.line(q, (.25, .56, .88), 11, f, None, 0); p.flow(q, 5, 1.5, 6, WH, f, ph=.17 * i)
    p.tg('leak', (4.6, -3.0), 'leak+.3', 'end'); p.tg('small', (0, 0), 'end+99', 'end+100')
