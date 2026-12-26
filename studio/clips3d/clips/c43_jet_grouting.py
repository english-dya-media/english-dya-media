"""Can a jet build a column? Jet grouting under the wall of an old building, before a pit is dug next to it."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '43_jet_grouting'; SEED = 43; FLOOR = -1.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.8, 10.2, 12.4, -10.6; P0, P1 = np.array([.55, 0.]), np.array([1.75, -7.4]); RC = .80; AX = (P1 - P0) / np.linalg.norm(P1 - P0); LC = float(np.linalg.norm(P1 - P0)); TH = math.atan2(AX[0], -AX[1]); PD = 4.6; TOPC = 1.25 / math.cos(TH)
at_ = lambda s: P0 + AX * s
LABELS = dict(old=('Old building', ''), foot=('Shallow footing', 'navy'), pitl=('New basement', 'red'), slip=('The soil escapes', 'red'), rod_=('Thin rod', 'navy'), jet=('400 bar', 'red'), mixl=('Soil + cement', 'or'), wallc=('Row of columns', 'navy'), test=('Test column', 'navy'), safe=('Stands firm', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.7, 20.4), (.9, -4.5, 10.6), top=[(-5, 6, 7.5)], cy=1060)
    t = hook(s, "This foundation was not poured, | and nobody dug a hole for it. | It was cut by a jet.", 'Can a jet<br>build a foundation?')
    t = beat(s, t, 'The problem', 'Digging next door', "Someone wants a deep basement | right beside this old building. | But then its footing would lose the ground below.", 'B', want=(0, .4), slip=(2, 0)); t = max(t, s.E['slip'] + 1.4)
    t = beat(s, t, 'Step 1', 'A thin rod', "So first, a thin rod drills down, | under the old wall.", drill=(0, .1), under=(1, 0)); t = max(t, s.E['drill'] + 2.2)
    t = beat(s, t, 'Step 2', 'A jet like a knife', "Then liquid cement shoots out sideways, | at about four hundred times normal air pressure. | It cuts the soil like a knife.", 'C', jet=(0, .1), bar=(1, 0), knife=(2, 0))
    t = beat(s, t, 'Step 3', 'Spin and rise', "The rod spins, and slowly rises. | Soil and cement mix, | and set as hard as weak concrete.", spin=(0, -.3), mix=(1, 0), hard=(2, .2)); s.ev(top=max(s.E['spin'] + 4.6, t)); t = s.E['top'] + .2
    t = beat(s, t, 'And again', 'Side by side', "Column by column, | a solid wall grows under the house.", 'B', row=(0, 0), wallc=(1, .2))
    t = beat(s, t, 'But careful', 'Nobody sees it', "Down there, nobody sees the result. | So one test column is dug up first, | and measured.", test=(1, 0), meas=(2, 0))
    t = beat(s, t, 'Now dig', 'The wall holds', "Now the basement can go down, | and the old house stays where it is.", dig=(0, .1), safe=(1, .3)); t = max(t, s.E['dig'] + 2.4)
    close(s, t, "The ground itself | became the foundation.", 'Ground turned<br>into stone')
    s.sound('drill', s.E['drill'], 2.0, -41); s.sound('water', s.E['jet'], s.E['top'] - s.E['jet'], -37); s.sound('rumble', s.E['slip'], 1.4, .32); pops(s, 'want bar wallc test safe'); s.sound('drill', s.E['dig'], 1.8, -44)


def pitk(): return 1 - Z('rew', .8) if HK() else .62 * Z('want+.2', 1.0) * (1 - Z('drill-.7', .7)) + Z('dig', 2.2)
def drop(): return 0 if HK() else ZI('slip', .8) * (1 - Z('drill-.7', .7))
def rodk():
    """Position of the rod tip along the axis."""
    if HK() or not ON('drill-.1', 'top+.6'): return None
    return mix(-.3, LC, Z('drill', 2.0)) - (LC - TOPC) * c01((NOW[0] - T_('spin')) / (T_('top') - T_('spin'))) - 2.5 * Z('top', .6)
def colk(): return 1. if HK() or ON('top') else c01((NOW[0] - T_('spin')) / (T_('top') - T_('spin'))) if ON('spin') else 0.


def build():
    global G, hs, col, row, rd, rig, tst, exc, ped, sl, brk
    ys = grid(YL, -8.2, (.42,), 2.4, YH, step=.35); G = Ground(ys, W, [wave(-3.1), wave(-7.7, .12)], ['fill', 'soil', 'rock'], ZB, tops=['grass', 'fill'], topm=lambda x, y: np.where((y < .45) & (y > -8.3), 1, 0))
    hs = tower('hs', 8.6, 7.4, 6.4, 'brick', 2, 3, 3, 'slate', 'conc', hut=False); hs.location = (-4.35, 4.95, .02); ped = slab('ped', .85, 1.75, -1.2, .03, 'conc2', .035, -W + .5); slab('ped2', 8.1, 9.0, -1.2, .03, 'conc2', .035, -W + .5)
    b = B(); b.box((0, 0, .5), (.05, 2 * RC, 1), C['conc']); col = b.build('col'); b = B(); [b.cyl((x, 0, 0), (x, 0, 1), RC, C['conc'], 26) for x in np.arange(-RC - .02, -W + .6, -1.35)]; row = b.build('row'); rd = rod('rod', .10, M['steel'], 12); rig = AnchorRig('ar'); exc = Excavator('exc', M['yellow']); tst = halfcyl('tst', .95, 'conc', 26); sl = add('sl', nmesh('sl', [(.03, .43, -1.1), (.03, 2.9, -1.15), (.03, .43, -2.86), (-6, .43, -1.1), (-6, 2.9, -1.15), (-6, .43, -2.86)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (0, 2, 5, 3)], [C['soil']]))
    G.plants('a -10.6 -9.0 .6, s -8.0 -9.2 .6, t -4.4 -9.1 .6, f -11.2 -5.4 .5'); G.stones(34, lambda y, z: (y < 3.2 and z > -8.2 and y > -.8) or (z > -4.9 and -8.6 < y < .5) or (z > -1.6 and y > .4), (.14, .40))


def pose(t):
    d = PD * pitk(); dr = drop(); G.cut(pit(ys_ := G.y_, (-8.2, .42, d)) if d > .01 else None); hs.rotation_euler.x = .030 * dr; hs.location.z = .02 - .16 * dr; ped.location.z = -1.2 - .30 * dr
    vis(sl, .001 < dr or ON('want+1.3', 'drill-.8')); sl.location = (0, -1.1 * dr, -.9 * dr); 
    k = colk(); q0 = at_(LC - (LC - TOPC) * k); q1 = at_(LC); vis(col, k > .01)
    if k > .01: L = np.linalg.norm(q1 - q0); col.location = (.03, q1[0], q1[1]); col.rotation_euler.x = TH; col.scale = (1, 1, L)
    kr = 1. if HK() else Z('row', 1.6); vis(row, kr > .02); row.location = (0, *at_(LC)); row.rotation_euler.x = TH; row.scale = (1, 1, max(.02, kr) * (LC - TOPC))
    s = rodk(); vis(rd, s is not None)
    if s is not None: a, b = at_(s), at_(-5.0 + (min(0, s) if s < 0 else 0)); bar(rd, (.10, *a), (.10, *b)); rd.rotation_euler.x
    m = 0 if HK() else IO('drill-.6', 'top+.7'); b = at_(-1.7); rig.pose(.1, -.62, .03, math.pi / 2, math.pi / 2 - TH - .02); machine(rig.root, m * .95)
    f = 0 if HK() else IO('test-.1', 'dig-.1'); zspan(tst, -1.9, 1.1, f > .02); tst.location = (.02, -4.6, tst.location.z); tst.scale.x = tst.scale.y = max(f, .02)
    e = 0 if HK() else max(IO('want-.1', 'drill-.8'), IO('dig-.2', 'end')); digging(exc, -2.2, -5.4, -.6 * d + .02 if False else 0.02 - d, 0.2, (t - T_('want')) * .75, 1, e * .52, .4)


def overlay(p):
    t = p.t; dr = drop(); p.lab('old', (-.1, 3.0, 4.6), (-3.2, 6.4), 'want-.4', 'drill-.3'); p.lab('foot', (.1, 1.3, -.8), (5.0, -2.5), 'want', 'slip+.1'); d = PD * pitk(); a, b = 'want+.5', 'slip'; p.tg('pitl', (-4.2, -4.0), a, b); f = FD('want', 'drill-.4', .3); y = np.array([-8.2, -8.2, .42, .42]); p.line(p.S(y, np.array([0, -PD, -PD, 0])), RED, 7, f, (22, 15))
    p.ar((1.6, -1.9), (.0, -3.4), 'slip', 'drill-.5', RED, 20); p.tg('slip', (3.6, -3.5), 'slip+.2', 'drill-.5'); s = rodk(); a = at_(3.0); p.lab('rod_', (.2, *at_(2.2)), (-3.6, -1.9), 'drill+.8', 'jet')
    if s is not None and ON('jet'):
        c = at_(s); n = np.array([math.cos(TH), math.sin(TH)]); f = FD('jet', 'top', .2, .2); w = abs(math.sin(t * 9)) if ON('spin') else min(1, .25 + .75 * Z('jet', .6)); r = np.random.default_rng(int(t * 30))
        for sg in (-1, 1):
            for j in range(5): v = r.uniform(-.11, .11); q = p.S([c[0], c[0] + sg * n[0] * RC * 1.05 * w + v * .3], [c[1], c[1] + sg * n[1] * RC * w + v], .14); p.line(q, (.45, .76, .98) if j % 2 else WH, 13 - 2 * j, f, None, 0)
            e = p.S(c[0] + sg * n[0] * RC * w, c[1] + sg * n[1] * RC * w, .14)[0]; [p.dot(e + r.uniform(-40, 40, 2), r.uniform(5, 13), (.62, .44, .27), f * .9, 0) for _ in range(12)]
    p.lab('jet', (.2, *(at_(LC) - (.55, .05))), (-2.4, -5.9), 'bar', 'spin+.2'); p.lab('mixl', (.1, *at_(LC - .8)), (4.2, -5.8), 'mix', 'row-.1')
    if s is not None and ON('spin', 'top'): c = p.S(*at_(max(s - 3.2, -1)), .2)[0]; q = np.arange(0, 5.2, .3); p.curve(np.stack([c[0] + 44 * np.cos(q), c[1] + 15 * np.sin(q)], -1), NAVY, 10, FD('spin', 'top')); u = at_(-1.2); p.ar((-1.1, -4.4), (-1.42, -2.4), 'spin+.2', 'top', NAVY, 14)
    p.lab('wallc', (.1, *at_(3.4)), (5.6, -4.6), 'wallc', 'test'); p.lab('test', (.6, -4.8, .4), (-5.4, 4.2), 'test+.2', 'dig-.1'); f = FD('meas', 'dig-.1'); [p.arrow(*p.S([-4.6, -4.6 + sg * .95], [1.75, 1.75], .3), RED, 11, f) for sg in (-1, 1)]; p.lab('safe', (.1, *at_(4.4)), (-3.6, -6.4), 'safe', 'end+.1'); p.ok((5.0, 3.4), 'safe+.2', 'end+.1', True, 40, -.02)
