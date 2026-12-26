"""Dry dock: basin beside the sea, gate, pumped dry, uplift on the floor, drains and anchors, ship on blocks, flooding."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '115_empty_hole_beside_the_sea'; SEED = 115; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.8, 9.8, 13.0, -11.4; BD, ZF, TW, TF, XG, LS = 5.4, -5.9, .8, 1.3, -10.2, -.7
LABELS = dict(gate=('The gate', 'red'), sea=('The sea', 'blue'), ship=('A ship on blocks', 'navy'), pump=('Pump it out', 'blue'), push=('Water pushes from below', 'red'), side=('and from the sides', 'red'), thick=('A thick floor', 'navy'), anch=('Bars into the ground', 'gr'), drain=('Drains and pumps', 'blue'), heavy=('Heavy walls', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 17.6), (0, -5.4, 13.2), top=[(-6, 0, 4.6)], cy=1080, el=27)
    t = hook(s, "Next to the sea, there's a deep, empty hole. | A whole ship stands in it, and it's dry. | Where does the water go?", 'An empty hole<br>beside the sea')
    t = beat(s, t, 'Step 1', 'Swim in, close the gate', "First, the hole is full of water. | The ship swims in, | and behind it, a big gate closes.", 'B', swim=(1, -.4), gate=(2, 0)); t = max(t, s.E['gate'] + 1.8)
    t = beat(s, t, 'Step 2', 'Pump it out', "Then huge pumps take the water out, in a few hours. | The ship sinks down, slowly, | and lands on blocks.", pump=(0, 0), land=(2, 0)); t = max(t, s.E['pump'] + 4.6, s.E['land'] + 1.2)
    t = beat(s, t, 'Now the hard part', 'The ground is still wet', "Now the dock is empty. But the ground around it is still full of water. | It pushes on the walls, | and it wants to lift the floor.", 'C', side=(1, 0), push=(2, 0)); t = max(t, s.E['push'] + 1.9)
    t = beat(s, t, 'What holds it down?', 'Weight and steel', "So the floor is more than a meter thick. | Some docks are also tied to the ground, with long steel bars.", thick=(0, .3), anch=(1, .3)); t = max(t, s.E['anch'] + 2.0)
    t = beat(s, t, 'Or', 'Take the pressure away', "Others have drains below the floor. | Pumps run all the time, so the pressure can't build up. | But they must never stop.", drain=(0, .2)); t = max(t, s.E['drain'] + 4.6)
    close(s, t, "In the end, the water comes back in, | and the ship simply swims away.", 'And then the ship<br>swims away'); s.ev(flood=s.cut(0, .2))
    pops(s, 'gate pump side push thick anch drain'); s.sound('water', s.E['swim'], 3.0, .26); s.sound('rumble', s.E['gate'], 1.2, .44); s.sound('water', s.E['pump'], 4.6, .34); s.sound('drill', s.E['anch'], 1.8, .24); s.sound('water', s.E['flood'], 3.6, .34)


def lev():
    """Water level in the dock."""
    if HK(1.2): return mix(ZF - .1, LS, Z('rew', 1.))
    if ON('flood'): return mix(ZF - .1, LS, Z('flood', 2.6))
    return mix(LS, ZF - .1, Z('pump+.1', 4.2)) if ON('pump+.1') else LS
def shipz(): return max(lev(), ZF + .85 + 1.05)                                        # water line of the ship
def gates(): return 1. if HK(.5) else 1 - Z('flood+2.3', .9) if ON('flood+2.3') else (Z('gate-.1', 1.2) if ON('gate-.1') else (1 - Z('rew+.5', .5) if HK(1.1) else 0.))


def build():
    global G, wt, sea, shp, gt, ppl, brs, drn, crn, pmp, blk
    ys = np.unique(np.concatenate([grid(YL, (-BD - TW,), (-BD,), (BD,), (BD + TW,), YH, step=.5)])); xs = np.unique(np.concatenate([grid(0, (-XG - .3,), (-XG + .02,), W, step=.6)])); G = Ground(ys, W, [lambda y: -7.8 + .12 * np.sin(y * .7)], ['sand', 'clay2'], ZB, surf=0., skin=.0, tops=['pav', 'conc', 'sand2'], topm=None, xs=xs); o_ = np.abs(ys) < BD + TW; T = np.where(o_, ZF - TF, 0.); G.cut(T, dz=np.where(G.X < XG - .31, np.where(np.abs(G.Y) < 99, -7.2, 0) - T[None], 0.), key=1, topm=lambda x, y: np.where(x < XG - .3, 2, np.where(np.abs(y) < BD + TW, 1, 0))); G.stones(18, lambda y, z: abs(y) < BD + TW + .3 and z > ZF - TF - .4, (.10, .26), z1=-1.0)
    slab('fl', -BD - TW, BD + TW, ZF - TF, ZF, 'conc', .012, XG); [slab(f'wa{s_}', min(s_ * BD, s_ * (BD + TW)), max(s_ * BD, s_ * (BD + TW)), ZF - .001, .05, 'conc2', .008, XG) for s_ in (-1, 1)]; b = B(); [b.box((XG / 2, s_ * (BD - .3 - .0), ZF + 1.3 + 1.6 * k), (-XG - .1, .6, .22), C['conc']) for s_ in (-1, 1) for k in (0,)]; b.build('st')
    wt = Water('wt', np.linspace(-BD + .002, BD - .002, 30), np.full(30, ZF), -XG - .1, x0=-.004, amp=.05, level=LS); sea = Water('sea', np.linspace(YL + .004, YH - .004, 30), np.full(30, -7.1), W - .02, x0=XG - .35, amp=.10, level=LS); shp = ship('shp', 8.6, 3.0, 'navy', False); gt = B().box((0, 0, 0), (.42, 2 * BD - .04, -ZF + .5), C['red']); [gt.box((.26, y, 0), (.12, .22, -ZF + .3), C['white']) for y in np.linspace(-BD + .8, BD - .8, 7)]; gt.box((0, 0, -ZF / 2 + .30), (.8, 2 * BD - .1, .12), C['yellow']); gt = gt.build('gt', None, .03)
    blk = B(); [blk.box((-1.4 - 1.45 * k, 0, ZF + .42), (.7, .8, .84), C['wood']) for k in range(6)]; blk = blk.build('blk'); brs = [rod(f'br{i}', .10, M['steel'], 12) for i in range(6)]; drn = [B().cyl((0, 0, 0), (XG, 0, 0), .20, C['white'], 18).build(f'dr{i}') for i in range(5)]; ppl = people(4); crn = Crane('cr', M['yellow'], 9., 58); pmp = B().cyl((0, 0, -6.6), (0, 0, .7), .16, C['blue'], 16).cyl((0, 0, .7), (-.0, 2.2, .7), .16, C['blue'], 16).build('pmp')


def pose(t):
    L = lev(); wt.level(L + .02 * math.sin(t * 1.7)); vis(wt.o, L > ZF + .02); sea.level(LS + .04 * math.sin(t * 1.3)); g = gates(); gt.location = (XG - .02, 0, mix(-ZF + 1.8, (ZF + .5) / 2 - .02, g)); vis(gt, g > .02)
    if HK(): x = mix(-5.2, -17., c01((Z('rew+.1', 1.1) - .4) / .6)) if ON('rew') else -5.2
    elif ON('flood+3.0'): x = mix(-5.2, -13.6, Z('flood+3.0', 3.2))
    else: x = mix(-17.5, -5.2, Z('swim', 2.6)) if ON('swim') else -17.5
    zs = shipz() if x > -12 else LS; shp.location = (x, 0, zs + .03 * math.sin(t * 1.2) * (1 if zs > ZF + 2 else 0)); shp.rotation_euler.z = 0.; s_ = c01((x + 13.6) / 3.6); grow(shp, max(.0, s_))
    a = 1. if HK(.6) and False else (Z('anch', 1.4) if ON('anch', 'drain-.5') else (1 - Z('drain-.5', .4) if ON('drain-.5') else 0.)) if not HK() else 0.
    for i, o in enumerate(brs): y = -4.6 + 1.84 * i; bar(o, (.05, y, ZF - TF + .3), (.05, y, ZF - TF + .3 - 3.0 * max(a, .01)), a > .02)
    d = Z('drain-.1', .7) if ON('drain-.1') and not HK() else 0.
    for i, o in enumerate(drn): o.location = (.07, -4.2 + 2.1 * i, ZF - TF - .24); vis(o, d > .3)
    vis(pmp, d > .3 and True); pmp.location = (.10, BD + TW + .45, 0.); dry = L < ZF + .3; put(ppl[0], -1.0, -3.2, ZF, .6, 1. if dry else 0.); put(ppl[1], -2.2, 3.4, ZF, -.7, 1. if dry else 0.); put(ppl[2], -1.6, -7.6, 0, 1., 1.); put(ppl[3], -7.4, 7.4, 0, -.6, 1.); crn.pose(-6.4, 8.1, 0, -math.pi / 2 - .25, .62); crn.hang((-5.2, 3.2 + .3 * math.sin(t * .5), 2.6), True)


def overlay(p):
    t = p.t; X = .012; L = lev(); wet = (.40, .60, .88); gw = -1.4
    for s_ in (-1, 1): y = s_ * np.linspace(BD + TW + .01, YH - .02, 16); P = np.concatenate([p.S(y, 0 * y + gw, X), p.S(y[::-1], -7.8 + .12 * np.sin(y[::-1] * .7), X)]); p.poly(P, wet, .46, None, 0, 1.); p.line(p.S(y, 0 * y + gw, X), BLUE, 5, 1., None, 3)
    y = np.linspace(-BD - TW, BD + TW, 30); p.poly(np.concatenate([p.S(y, 0 * y + ZF - TF - .02, X), p.S(y[::-1], -7.8 + .12 * np.sin(y[::-1] * .7), X)]), wet, .46, None, 0, 1.)
    q = p.px([(XG, 0, 1.9)])[0]; p.tag('gate', q + np.array([0, -60]), FD('gate+.5', 'pump'), T_('gate+.5')) if ON('gate+.5') else None; p.tg('pump', (0, 3.2), 'pump+.2', 'land+.5'); X = .10; f = FD('side', 'thick-.7')
    if f > 0: [p.arrow(p.S(s_ * (BD + TW + 1.7), z, X)[0], p.S(s_ * (BD + TW + .1 + (4.8 + z) * 0), z, X)[0], RED, w_, f) for s_ in (-1, 1) for z, w_ in ((-2.4, 11), (-3.9, 15), (-5.4, 19))]
    f = FD('push', 'drain+.6')
    if f > 0: k = 1.; [p.arrow(p.S(v, ZF - TF - 1.9, X)[0], p.S(v, ZF - TF - .08, X)[0], RED, 19, f) for v in (-3.9, -1.3, 1.3, 3.9)]
    p.tg('push', (0, ZF - TF - 2.55), 'push+.1', 'anch-.4'); p.tg('thick', (0, ZF - TF / 2), 'thick', 'drain-.6'); p.lab('anch', (.1, 4.6, ZF - TF - 1.9), (2.6, -10.3), 'anch+.8', 'drain-.6'); f = FD('drain', 'flood')
    if f > 0:
        for i in range(5): v = -4.2 + 2.1 * i; [p.flow(p.S([v + s_ * .9, v + s_ * .45, v], [ZF - TF - 1.5, ZF - TF - .9, ZF - TF - .3], X), 5, .5, 7, BLUE, f, ph=.2 * i) for s_ in (-1, 1)]
        p.flow(p.S([BD + TW + .45, BD + TW + .45, BD + TW + 2.4], [ZF - .6, .7, .7], .2), 14, .5, 9, WH, f)
    p.tg('drain', (0, ZF - TF - 2.3), 'drain+.3', 'flood')
