"""Floating wind turbine: monopile in shallow water, too long further out, spar with ballast, mooring lines, suction anchor, anchor type by soil."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '91_floating_wind'; SEED = 91; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -11.2; ZD, ZS = -8.0, -2.6; YA = 8.9
LABELS = dict(pile=('Steel tube', 'navy'), long=('Too long, too expensive', 'red'), flo=('It floats', 'blue'), bal=('Heavy bottom', 'navy'), chain=('Chains on the seabed', 'navy'), wind=('Wind', 'blue'), buck=('A steel bucket', 'navy'), out=('Water out', 'blue'), sink=('It sinks in', 'gr'), clay=('Clay', 'a'), sand=('Sand', 'a'), rok=('Rock', 'a'), bk=('Bucket', 'navy'), hk=('Plough', 'or'), dp=('Drilled pile', 'gr'), hold=('It holds', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.6, 17.8), (0, -3.6, 12.6), top=[(-2, 0, 11.0)], cy=1080); s.shot('D', (0, YA - .9, ZD + .9), 7.6, 13, 8); s.shot('E', (0, 0, -.6), 13.4, 13, 8)
    t = hook(s, "Out here, the sea is very deep. | No tower can stand on the bottom. | So this wind turbine floats.", 'A turbine<br>that floats')
    t = beat(s, t, 'Near the coast', 'It stands on a steel tube', "Near the coast, turbines stand on a steel tube, | hammered into the seabed. | But below about sixty meters of water, that gets too long.", 'E', pile=(0, .3), deep=(2, -.6), long=(2, .5)); t = max(t, s.E['long'] + 2.0)
    t = beat(s, t, 'Further out', 'It floats', "Further out, the turbine stands on a float. | The bottom is filled with something heavy, | and that keeps it upright.", 'B', flo=(0, .2), bal=(1, 0)); t = max(t, s.E['bal'] + 2.2)
    t = beat(s, t, 'So it stays there', 'Three long chains', "Three long chains hold it in place. | They lie on the seabed. | When the wind pushes, they lift, and pull back.", chain=(0, .2), wind=(2, -.1)); t = max(t, s.E['wind'] + 3.0)
    t = beat(s, t, 'At the end of each chain', 'A bucket, upside down', "At the end, there's an anchor. | This one is a steel bucket, upside down. | Pump the water out, and it sinks into the ground.", 'D', buck=(1, 0), out=(2, 0), sink=(2, .8)); t = max(t, s.E['sink'] + 2.6)
    t = beat(s, t, 'Which anchor?', 'The soil decides', "Which anchor you need, that's up to the soil. | Clay, sand, or rock: | each one wants a different one.", soils=(0, .2)); t = max(t, s.E['soils'] + 4.2)
    close(s, t, "The turbine floats. | But the ground still holds it.", 'It floats.<br>The ground holds it.')
    pops(s, 'pile long flo bal chain buck out sink'); s.sound('water', .3, 4.0, .22); s.sound('water', s.E['flo'], 3.0, .20); s.sound('rumble', s.E['wind'], 2.4, .22); s.sound('water', s.E['out'], 2.0, .30)


def depth():                                                                          # 0 = shallow water near the coast, 1 = far out
    if HK(): return 1. if HK(.0) else 1 - Z('rew', .9)
    return .42 * Z('deep', 1.6) + .58 * Z('flo-.9', 1.2) if ON('deep') else 0.
def bed(y): return ZD + .12 * np.sin(np.asarray(y) * .8) + .05 * np.sin(np.asarray(y) * 2.1 + 1)
def zbed(y): return bed(y) + (ZS - ZD) * (1 - depth())
def fl(): return 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (Z('flo-.3', .7) if ON('flo-.3') else 0.))
def lean(t): w = IO('wind', 'buck-1.0', .8, .8) if ON('wind') else 0.; return (.018 * math.sin(t * 1.15) + .030 * w) * fl(), .10 * math.sin(t * 1.15 + 1) + .75 * w
def ch(sg, t):
    """Chain from the anchor to the float; the windward one lifts off the seabed."""
    th, dy = lean(t); w = max(0., (dy - .1) / .75); u0 = .52 - .40 * max(0, w) if sg < 0 else .52 + .12 * w; a = np.array([sg * YA, float(zbed(sg * YA)) + .1]); b = np.array([dy + sg * .55, -3.1]); u = np.linspace(0, 1, 60); y = mix(a[0], b[0], u); g = np.clip((u - u0) / (1 - u0), 0, 1); z = np.maximum(zbed(y) + .06, a[1] + (b[1] - a[1]) * g ** 2.1); return y, z


def build():
    global G, sea, tw, ro, spar, pile, bk, shp
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [lambda y: bed(y) - 1.5 + .1 * np.sin(y * .5)], ['sand', 'clay2'], ZB, surf=bed, skin=.0, tops=['sand']); G.stones(18, lambda y, z: False, (.10, .26), z1=-1.0); sea = Water('sea', np.linspace(YL + .004, YH - .004, 60), bed(np.linspace(YL, YH, 60)), W - .02, x0=-.004, amp=.09)
    tw, ro = turbine(7.6, 3.3, d=.30); b = B(); b.cyl((0, 0, .5), (0, 0, .62), .62, C['yellow'], 28).cyl((0, 0, -.9), (0, 0, .5), .33, C['yellow'], 28).cyl((0, 0, -1.6), (0, 0, -.9), .62, C['yellow'], 28, .33).cyl((0, 0, -5.4), (0, 0, -1.6), .62, C['yellow'], 28).cyl((0, 0, -5.44), (0, 0, -3.6), .635, C['slate'], 28); spar = b.build('spar', None, .02)
    pile = rod('pile', .36, C['yellow'], 28); bk = []
    for sg in (-1, 1): b = B(); b.cyl((0, 0, 0), (0, 0, 1.75), .72, C['red'], 30).cyl((0, 0, 1.75), (0, 0, 1.86), .76, C['white'], 30).cyl((.2, 0, 1.86), (.2, 0, 2.15), .10, M['dark'], 12); o = b.build(f'bk{sg}', None, .02); o['sg'] = sg; bk.append(o)
    shp = tug('shp', 'red')


def pose(t):
    G.cut(None, sink=(ZD - ZS) * (1 - depth()), key=round(depth(), 3)); sea.level(0., zbed(sea.ys)); f = fl(); th, dy = lean(t); X = .40
    for o in (tw, spar): o.rotation_mode = 'XYZ'; o.rotation_euler.x = -th
    z0 = mix(.62, .62, f) + .06 * math.sin(t * 1.3) * f; tw.location = (X, dy * f + .0, z0); spar.location = (X, dy * f, .06 * math.sin(t * 1.3) * f - 5.0 * (1 - f)); vis(spar, f > .02); ro.rotation_euler.x = t * (1.5 + 1.6 * (IO('wind', 'buck-1.0', .8, .8) if ON('wind') else 0))
    zb = float(zbed(0.)); bar(pile, (X, 0, zb - 3.0), (X, 0, .62), f < .98)
    for o in bk:
        sg = o['sg']; ya = sg * YA; zb = float(zbed(ya)); q = 1. if HK(.0) else (1 - Z('rew', .4) if HK(1.) else (Z('buck-.2', 1.1) if ON('buck-.2') else 0.)); s_ = 1. if HK() else (Z('sink-.2', 1.8) if ON('sink-.2') else 0.); vis(o, q > .01); o.location = (.30, ya, zb + mix(mix(5.0, .0, q), -1.70, s_ if q > .99 else 0.))
    shp.location = (-7.4, -5.6 + .15 * math.sin(t * .5), .05 * math.sin(t * 1.4)); shp.rotation_euler = (.02 * math.sin(t * 1.2), 0, 1.1); grow(shp, .9)


def overlay(p):
    t = p.t; f = fl(); X = .30; ca = f if HK() else (Z('chain-.1', .6) if ON('chain-.1') else 0.); th, dy = lean(t)
    if ca > .01:
        for sg in (-1, 1): y, z = ch(sg, t); n = max(2, int(60 * ca)); q = p.S(y[::-1][:n], z[::-1][:n], X); p.line(q, NAVY, 9, 1., (15, 7), 0)
        q = rug2([(dy, -5.0), (dy + .5, -6.4), (dy + 1.7, ZD + .1)]); p.line(p.S(*q, 1.2), NAVY, 7, .55 * ca, (12, 7), 0) if not HK() else None
    p.tg('pile', (2.7, -1.3), 'pile', 'long+.6'); g = FD('deep', 'flo-.6')
    if g > 0: zb = float(zbed(0)); p.arrow(p.S(-1.5, -.2, X)[0], p.S(-1.5, zb + .1, X)[0], RED, 14, g)
    p.tg('long', (0, -5.9), 'long', 'flo-.7'); p.tg('flo', (3.0, -.9), 'flo', 'chain-.3'); p.lab('bal', (.9, dy, -4.6), (3.4, -4.3), 'bal', 'chain-.2'); p.tg('chain', (-6.2, -6.6), 'chain+.3', 'buck-1.0')
    g = FD('wind', 'buck-1.1')
    if g > 0: [p.arrow(p.S(-8.6 + .5 * math.sin(t * 2 + i), z, X)[0], p.S(-6.2 + .5 * math.sin(t * 2 + i), z, X)[0], BLUE, 15, g) for i, z in enumerate((3.2, 5.0))]
    p.tg('wind', (-7.4, 1.6), 'wind', 'buck-1.1'); zb = float(zbed(YA)); p.tg('buck', (YA - 2.6, zb + 3.6), 'buck+.3', 'out+.1'); g = FD('out', 'sink+1.9')
    if g > 0: s_ = Z('sink-.2', 1.8) if ON('sink-.2') else 0.; z = zb + 2.2 - 1.7 * s_; p.flow(p.S([YA + .1, YA + .1, YA + .0], [z, z + 1.0, z + 1.9], .5), 9, 1.0, 9, WH, g); [p.arrow(p.S(YA + d, z + .9, .5)[0], p.S(YA + d, z + .05, .5)[0], RED, 15, g) for d in (-.55, .6)]
    p.tg('out', (YA - 1.9, zb + 3.6), 'out+.1', 'sink+.2'); p.tg('sink', (YA - 2.6, zb - 1.0), 'sink+.3', 'soils-.3'); g = FD('soils', 'end+.2')
    if g > 0:
        x0, y0, w, h = 110, 930, 860, 470; p.card(x0, y0, w, h, g)
        for i, (n, lb, c) in enumerate((('clay', 'bk', (.62, .66, .73)), ('sand', 'hk', (.93, .80, .52)), ('rok', 'dp', (.56, .60, .66)))):
            a = g * Z(f'soils+{.45 * i:.2f}', .4); x = x0 + 26 + 276 * i; zt = y0 + 196; p.poly([(x, zt), (x + 256, zt), (x + 256, y0 + h - 86), (x, y0 + h - 86)], c, 1., None, 0, a); p.poly([(x, y0 + 86), (x + 256, y0 + 86), (x + 256, zt), (x, zt)], BLUE, .22, None, 0, a); cx = x + 128
            if i == 0: p.line([(cx - 46, zt + 118), (cx - 46, zt + 10), (cx + 46, zt + 10), (cx + 46, zt + 118)], RED, 12, a, None, 3); p.line([(cx - 46, zt + 60), (cx - 110, zt - 8), (cx - 126, zt - 70)], NAVY, 7, a, (12, 7), 0)
            if i == 1: p.poly([(cx + 60, zt + 96), (cx - 34, zt + 112), (cx - 6, zt + 48)], OR, 1., NAVY, 5, a); p.line([(cx - 14, zt + 82), (cx - 40, zt + 14), (cx - 124, zt - 20)], NAVY, 10, a, None, 2)
            if i == 2: p.line([(cx, zt - 24), (cx, zt + 160)], GR, 26, a, None, 4); p.line([(cx, zt - 10), (cx - 124, zt - 60)], NAVY, 7, a, (12, 7), 0)
            p.tag(n, (cx, y0 + 46), a); p.tag(lb, (cx, y0 + h - 44), a, T_(f'soils+{.45 * i + .15:.2f}'))
    p.tg('hold', (0, -5.6), 'end+1.6', 1e9) if False else None


def rug2(P):
    from scipy.interpolate import PchipInterpolator as PC
    P = np.array(P, float); u = np.arange(len(P)); v = np.linspace(0, len(P) - 1, 40); return PC(u, P[:, 0])(v), PC(u, P[:, 1])(v)
