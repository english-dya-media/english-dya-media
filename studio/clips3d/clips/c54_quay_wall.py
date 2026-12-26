"""What holds up a harbour wall? Sheet-pile quay: soil push, embedded foot, tie rods and anchor wall, dredging, tidal lag."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '54_quay_wall'; SEED = 54; FLOOR = -5.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, YW, WL, BED, ZF, ZTIE, YA = -11.4, 11.2, 12.4, -11.2, -1.4, -1.4, -5.4, -9.2, -1.35, 6.4
LABELS = dict(push=('Soil pushes', 'red'), less=('Water pushes back less', 'blue'), foot=('Foot in the seabed', 'navy'), tie=('Steel tie rods', 'navy'), anc=('Hidden second wall', 'navy'), deep=('Dug too deep', 'red'), kick=('The foot slips', 'red'), left=('Water left behind', 'blue'), drain=('Drain', 'gr'), hold=('Soil holds it', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 22.0), (-1.2, -5.2, 13.2), top=[(-6, 2, 8.6)], cy=1040)
    t = hook(s, "Ships, cranes, containers. | All of this stands behind one thin steel wall. | What holds the wall?", 'What holds up<br>a harbour wall?')
    t = beat(s, t, 'From behind', 'Soil pushes', "Behind the wall is soil, | and it pushes toward the water, | all day and all night.", 'B', push=(1, 0))
    t = beat(s, t, 'In front', 'Only water', "In front, there is only water, | and it pushes back far less.", less=(1, 0))
    t = beat(s, t, 'At the bottom', 'A deep foot', "So the wall goes deep into the seabed. | The soil in front of it | holds its foot.", 'C', foot=(0, .3), hold=(1, 0))
    t = beat(s, t, 'At the top', 'Tied back', "And the top is tied back, | with long steel rods, | to a second wall hidden in the ground.", 'B', tie=(1, -.2), anc=(2, 0))
    t = beat(s, t, 'Careful', "Don't dig too deep", "Big ships want deeper water. | But dig too deep in front of the wall, | and the foot slips away.", dig=(1, 0), kick=(2, 0)); t = max(t, s.E['kick'] + 1.6)
    t = beat(s, t, 'At low tide', 'Water left behind', "At low tide, water stays behind the wall, | and pushes too. | So drains let it out.", back=(0, -.6), low=(0, .1), left=(1, 0), drain=(2, 0)); t += .6
    close(s, t, "You only see the edge. | The strength is behind it.", 'The strength<br>is behind it')
    s.sound('water', .4, 4.0, -41); s.sound('rumble', s.E['kick'], 1.8, .48, 7); s.sound('water', s.E['drain'], 2.2, -40); pops(s, 'push less foot tie anc left drain')


def kick(): return 0 if HK() else ZI('kick', 1.1) * (1 - Z('back', .7))
def dredge(): return 0 if HK() else 2.5 * Z('dig', 1.4) * (1 - Z('back', .7))
def sea(): return WL - (0 if HK() else 1.9 * Z('low', 1.6) * (1 - Z('end', 1.0)))
def inn(): return WL - (0 if HK() else 1.7 * Z('drain', 2.2) * (1 - Z('end', 1.0)))
def bed(y): d = dredge(); return BED - d * np.where(y < YW, sms(-9.5, -6.5, y), 0)


def build():
    global G, wt, wall, tri, ties, anc, shp, crn, bx, dr, exc, cap
    ys = grid(YL, (YW,), YH, step=.4); G = Ground(ys, W, [wave(-3.6, .10), wave(-7.6)], ['fill', 'sand', 'clay'], ZB, surf=lambda y: np.where(y < YW, BED, 0), skin=lambda y: np.where(y < YW, .02, .22), tops=['sand2', 'conc2', 'grass'], topm=lambda x, y: np.where(y < YW, 0, np.where(y > 9.6, 2, 1))); y = np.linspace(YL + .004, YW - .06, 50); wt = Water('wt', y, 0 * y + BED, W, level=WL, amp=.05)
    wall = sheetwall('wall', YW, ZF, .12, W, 'steel', x0=.05); cap = slab('cap', YW - .45, YW + .5, -.45, .16, 'conc', .06, -W + .01); tri = layer('tri', np.array([-1., 0.]), [ZF, ZF], [ZF + .01, ZTIE], 'fill', .012, -W + .01, 'fill'); tri.location.y = YW
    ties = [B().cyl((x, 0, 0), (x, YA - YW, 0), .11, C['navy'], 14).build('tie') for x in (.06, -3.2, -6.4, -9.6)]; anc = sheetwall('anc', YA, -3.4, -.5, W, 'steel', x0=.05)
    for o in ties: o.location = (0, YW, ZTIE)
    shp = ship('shp', 11.4, 3.3, 'navy'); shp.location = (-6.2, -4.9, 0); b = B()                                       # harbour crane on the quay
    for x in (-3.4, -7.2): [b.box((x, q, 2.5), (.30, .30, 5.0), M['blue']) for q in (.3, 3.4)]; b.box((x, 1.85, 3.0), (.22, 3.1, .22), M['blue'])
    for q in (.3, 3.4): b.box((-5.3, q, 4.9), (4.1, .32, .4), M['blue'])
    b.box((-5.3, -1.2, 5.5), (.7, 11.6, .45), M['blue']); b.box((-5.3, 2.6, 6.1), (1.5, 2.2, 1.0), C['white']); b.cyl((-5.3, .6, 5.7), (-5.3, .6, 7.7), .12, M['blue'], 10); b.cyl((-5.3, .6, 7.7), (-5.3, -6.6, 5.7), .05, M['blue'], 8); b.cyl((-5.3, .6, 7.7), (-5.3, 4.2, 5.7), .05, M['blue'], 8); [b.cyl((-5.3 + d, -4.2, 5.3), (-5.3 + d, -4.2, 4.3), .03, C['black'], 6) for d in (-.4, .4)]; b.box((-5.3, -4.2, 3.9), (1.45, .92, .84), C['red']); crn = b.build('crn', None, .02)
    r = np.random.default_rng(7); b = B(); [b.box((-1.6 - 1.62 * i, 5.4 + 1.05 * j, .46 + .88 * k), (1.5, .95, .86), C[('red', 'blue', 'yellow', 'green', 'white', 'terra')[r.integers(6)]]) for i in range(6) for j in range(3) for k in range(1 + (i * 2 + j) % 3)]; bx = b.build('bx', None, .02); dr = [B().cyl((x, -.15, 0), (x, 1.7, .16), .13, C['white'], 14).build('dr') for x in (.08, -4.0, -8.0)]
    for o in dr: o.location = (0, YW, WL - 1.85)
    exc = barge('bar', 3.4, 2.6, .8, 'slate', 'conc2'); G.stones(26, lambda y, z: abs(y - YW) < .8 or abs(z - ZTIE) < .5, (.14, .38)); G.plants('a -11.0 10.4 .5, s -4.4 10.4 .7, f -7.8 10.5 .5')


def pose(t):
    k = kick(); G.cut(np.where(G.y_ < YW, bed(G.y_), 0), sink=(lambda y: np.where(y > YW, 1.25 * k * np.exp(-((y - YW) / 2.6) ** 2), 0)) if k > .002 else 0.); L = sea(); wt.level(L, bed(wt.ys) - .02); th = math.atan2(1.5 * k, ZTIE - ZF); wall.rotation_euler.x = 0; d = .12 - ZTIE; c, s_ = math.cos(th), math.sin(th); wall.location = (0, YW + d * s_, ZTIE + d * c); wall.rotation_euler.x = -th
    vis(tri, k > .02); tri.scale = (1, max(k * 1.5, .02), 1); u = L - WL; shp.location.z = WL + u; cap.location = (0, YW - .45 + d * s_ * .9, -.45); [vis(o, True) for o in ties]; e = 0 if HK() else IO('dig-.6', 'kick+.3', .5, .4); put(exc, -.6 - 1.4, -7.6, WL - .3, math.pi / 2, 0); vis(shp, True)
    g = 0 if HK() else Z('drain-.2', .6)
    for o in dr: vis(o, g > .02); o.scale = (1, max(g, .02), 1)


def overlay(p):
    t = p.t; k = kick(); L = sea(); I = inn(); zs = np.array([-1.0, -2.3, -3.6, -4.9]); a, b = 'push', 'foot-.5'
    for z in zs: p.ar((YW + .45 + 1.0 + .42 * -z, z), (YW + .35, z), a, b, RED, 18)
    p.tg('push', (4.6, -6.0), 'push+.1', b); [p.ar((YW - .55 - l, z), (YW - .3, z), 'less', b, BLUE, 15) for z, l in ((-2.4, .6), (-3.6, 1.1), (-4.8, 1.6))]; p.tg('less', (-6.6, -6.5), 'less+.1', b)
    f = FD('foot', 'tie-.5'); p.glow(p.S([YW, YW], [BED, ZF]), OR, 12, f); p.lab('foot', (.1, YW, -8.2), (3.0, -10.0), 'foot+.1', 'tie-.5'); [p.ar((YW - 1.9 + .0, z), (YW - .3, z), 'hold', 'tie-.5', GR, 18) for z in (-6.1, -7.1, -8.1)]; p.tg('hold', (-4.7, -8.6), 'hold+.1', 'tie-.5')
    f = FD('tie', 'dig-.3', .3, .3); g = eo(t, T_('tie'), .7); p.glow(p.S([YW, YW + (YA - YW) * g], [ZTIE, ZTIE]), OR, 9, f); p.lab('tie', (.1, 2.4, ZTIE), (2.6, -3.6), 'tie+.3', 'dig-.3'); f = FD('anc', 'dig-.3'); p.glow(p.S([YA, YA], [-.6, -3.3]), OR, 11, f); p.lab('anc', (.1, YA, -2.8), (6.4, -5.2), 'anc+.1', 'dig-.3'); [p.ar((YA - 2.0, z), (YA - .4, z), 'anc+.3', 'dig-.3', GR, 15) for z in (-2.2, -2.9)] if False else None
    y = np.linspace(YL, YW - .1, 20); p.line(p.S(y, 0 * y + BED), WH, 5, FD('dig', 'back+.2'), (16, 13), 0); p.ar((-4.4, BED + .2), (-4.4, BED - 2.3), 'dig+.2', 'back', RED, 22); p.tg('deep', (-6.6, -9.0), 'dig+.5', 'back'); p.ar((YW - .2, -8.6), (YW - 2.6, -8.6), 'kick+.4', 'back', RED, 24); p.tg('kick', (3.0, -9.4), 'kick+.4', 'back')
    f = FD('low-.2', 'end+.6', .5, .5); y = np.linspace(YW + .15, 9.4, 36); z = np.where(True, I - (I - max(L, WL - 1.85)) * 0 * y, 0); p.water(y, I + 0 * y - (WL - I) * 0, f, 4.0, -7.5, 14, .10, .03, .8); a, b = 'left', 'drain+.8'; [p.ar((YW + .4 + l, z), (YW + .35, z), a, b, BLUE, 17) for z, l in ((-2.1, .9), (-2.9, 1.5), (-3.7, 1.5))]; p.tg('left', (4.8, -3.0), 'left+.1', 'drain')
    p.lab('drain', (.1, YW + .3, WL - 1.82), (3.4, -5.4), 'drain+.2', 'end+.1'); f = FD('drain+.4', 'end+.2', .3, .4); p.flow(p.S([YW + 1.8, YW - .2, YW - .7, YW - .8], [WL - 1.66, WL - 1.85, WL - 1.95, WL - 2.2], .2), 8, .5, 7, BLUE, f)
