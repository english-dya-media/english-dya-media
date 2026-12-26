"""Suction bucket: self-weight penetration, pumping, pressure difference pushes it in, holding in a storm by suction, removal by pumping water in."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '64_suction_bucket'; SEED = 64; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.8, 9.8, 12.4, -7.0; WL, L_, RB, HT = 5.0, 4.3, 2.3, 5.6
LABELS = dict(size=('10 m wide', 'navy'), seal=('Sealed by the sand', 'gr'), pump=('Pump', 'or'), low=('Low pressure inside', 'blue'), sea=('The sea presses', 'red'), wind=('Wind', 'red'), hold=('Suction holds it', 'gr'), up=('Water in: it comes out', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 2.6, 20.8), (.0, .6, 11.8), top=[(0, 0, WL + 7.0)], cy=1080)
    t = hook(s, "No hammer, no drill, no noise. | This foundation sucks itself | into the sea floor.", 'A foundation that<br>sucks itself in')
    t = beat(s, t, 'The shape', 'A bucket, upside down', "It's a steel bucket, | turned upside down, | and wide enough for a house.", 'B', low=(0, -.2), size=(2, 0)); t = max(t, s.E['low'] + 2.6)
    t = beat(s, t, 'First', 'Its own weight', "Its own weight pushes the edge | a little way into the sand. | Now it's sealed.", 'C', own=(0, .2), seal=(2, 0)); t = max(t, s.E['seal'] + 1.2)
    t = beat(s, t, 'Then', 'Pump the water out', "Now a pump takes water out of the bucket. | Inside, the pressure drops.", pump=(0, .4), low2=(1, .1))
    t = beat(s, t, 'What pushes?', 'The whole sea', "But outside, the sea keeps pressing. | It pushes the bucket down, | deeper and deeper.", sea=(0, .3), go=(1, 0)); t = max(t, s.E['go'] + 3.4)
    t = beat(s, t, 'A few hours later', 'Ready', "After a few hours, it sits deep in the sand, | and the tower can go up.", 'B', seat=(0, .1), tower=(1, .1)); t = max(t, s.E['tower'] + 1.4)
    t = beat(s, t, 'In a storm', 'It holds', "When the wind tries to pull it out, | the suction comes back by itself, | and holds it down.", wind=(0, .1), hold=(1, .1))
    t = beat(s, t, 'At the end', 'And out again', "And in thirty years, you just pump water in, | and the bucket comes out again.", out=(0, .4), up=(1, -.2)); t = max(t, s.E['up'] + 2.8)
    close(s, t, "No noise for the whales, | and nothing left behind.", 'Nothing<br>left behind')
    pops(s, 'size seal pump sea hold up'); s.sound('water', s.E['low'], 2.4, .22); s.sound('rumble', s.E['own'], 1.0, .25); s.sound('drill', s.E['pump'], 3.4, .06); s.sound('water', s.E['go'], 3.0, .24); s.sound('rumble', s.E['wind'], 2.4, .20, 4); s.sound('water', s.E['up'], 2.6, .24)


def edge():
    """Height of the lower edge of the bucket (sea floor = 0)."""
    if HK(.5): return -3.9
    if HK(1.): return 2.6
    if not ON('own'): return 2.6 - 2.6 * Z('low', 2.4)
    if not ON('go'): return -.75 * Z('own', 1.2)
    if not ON('up'): return -.75 - 3.15 * Z('go', 3.2)
    return -3.9 + 6.6 * Z('up', 2.6)


def build():
    global G, wat, sk, tube_, lid, fill, rib, pmp, tw, ro, br_, cr, tg_
    ys = grid(YL, (-RB - .12,), (RB + .12,), YH, step=.4); G = Ground(ys, W, [wave(-4.9, .12)], ['sand', 'clay'], ZB, surf=lambda y: .06 * np.sin(np.asarray(y, float) * 1.1), skin=.06, tops=['sand2']); G.stones(16, lambda y, z: abs(y) > 2.9, (.12, .28), z1=-.7)
    wat = WaterBlock('sea', YL + .004, YH - .004, lambda y: .03 + .06 * np.sin(np.asarray(y, float) * 1.1) * 0, W - .02, 1)
    e = empty('bucket'); lid = e; tube_ = halftube('tb', RB - .10, RB, C['yellow']); tube_.parent = e; tube_.scale.z = L_
    sk = [slab(f'sk{k}', s_ * RB - (.0 if s_ < 0 else .16), s_ * RB + (.16 if s_ < 0 else .0), 0, L_, C['yellow'], .06, -.10) for k, s_ in enumerate((-1, 1))]
    for o in sk: o.parent = e
    b = B(); n = 28; [b.box((-.02, 0, L_ + .12), (.16, 2 * RB, .24), C['yellow'])]; b.build('lf', e, .02); h = halfcyl('lh', RB, 'yellow', 32, z0=L_, z1=L_ + .24); h.parent = e
    b = B(); [b.box((-.55, y, L_ + .52), (1.0, .12, .60), C['yellow']) for y in (-1.5, -.9, .9, 1.5)]; b.cyl((0, 0, L_ + .2), (0, 0, L_ + 1.5), .46, C['yellow'], 28); b.build('rb', e, .02); b = B(); b.box((-.1, 1.95, L_ + .50), (.55, .55, .50), M['orange']); b.cyl((-.1, 1.95, L_ + .7), (-.1, 1.95, L_ + 1.05), .13, C['steel'], 14); pmp = b.build('pm', e, .03)
    fill = halfcyl('fi', RB - .10, C['waterd'], 32); tw, ro = turbine(HT + 1.6, 2.7, 'wt', 'white', .40, -.55); tw.parent = e; tw.location.z = L_ + 1.45; br_ = barge('ba', 7.0, 4.6, 1.0, 'navy'); cr = Crane('cr', M['orange'], 8.2, 66.); tg_ = tug('tug'); tg_.rotation_euler.z = .5


def pose(t):
    zb = edge(); hk = HK(); lid.location = (0, 0, zb); holes = [(-RB - .02, RB + .02, max(zb, 0.), zb + L_ + .02)] if zb + L_ > .05 else []
    wat.set(WL, lambda y: 0 * np.asarray(y, float), [(h[0], h[1], h[2], min(h[3], WL)) for h in holes]); G.cut(None)
    lo, hi = max(zb, 0) - .03, min(zb + L_, WL); zspan(fill, lo, hi, hi - lo > .04)
    k = 1. if HK(.4) else 0. if HK(1.) or not ON('tower') else POP('tower', .8) if not ON('out') else 1 - Z('out-.6', .5); grow(tw, k); th = 0 if hk else FD('wind', 'out-.3', .6, .5); ro.rotation_euler.x = -t * (1.3 + 2.2 * th); lid.rotation_euler.x = .012 * th * math.sin(t * 5.0) - .012 * th
    if HK(.5): c = 0.
    elif not ON('own+1.2'): c = Z('rew+.5', .4)
    elif not ON('out-.2'): c = 1 - Z('own+1.2', .5)
    else: c = POP('out-.2', .5) * (1 - 0)
    cy = -6.0; grow(br_, c); br_.location = (-2.6, cy, WL - .42 + .04 * math.sin(t * 1.3)); br_.rotation_euler.z = 0; cr.pose(-2.6, cy + .2, WL + .66 + .04 * math.sin(t * 1.3), math.pi / 2 - .42, .86 * c); cr.k = 1. if c > .95 else 0.; cr.hang((-.02, 0, zb + L_ + 1.5), c > .95 and (not ON('own+1.1') or ON('out')))
    put(tg_, -7.6, 5.4, WL - .30, .5 + .02 * math.sin(t), c)


def overlay(p):
    t = p.t; zb = edge(); z1 = zb + L_
    f = FD('size', 'own-.3'); p.line(p.S([-RB, RB], [zb - .55, zb - .55], .1), NAVY, 7, f) if False else None; p.tg('size', (0, z1 + .95 if z1 + .95 < 4.4 else 4.4), 'size', 'own-.2')
    p.tg('seal', (0, -1.7), 'seal+.1', 'pump-.2'); f = FD('seal', 'pump-.2'); [p.ring((.1, s_ * (RB - .05), -.05), f, 46, GR, 8) for s_ in (-1, 1)]
    a = FD('pump', 'seat-.3'); zp = z1 + 1.1; q = p.S([1.95, 1.95, 2.3, 3.2, 4.4], [zp, zp + .35, zp + .7, zp + .95, zp + 1.0], .15); p.flow(q, 12, .6, 9, BLUE, a); p.flow(p.S([-1.2, -.2, 1.0, 1.9, 1.95], [z1 - 1.0, z1 - .7, z1 - .5, z1 - .3, z1 - .05], .08), 9, .6, 7, WH, a)
    p.tg('pump', (5.9, z1 + .7), 'pump+.3', 'sea-.2'); p.tg('low', (0, (max(zb, 0) + z1) / 2 + .2), 'low2', 'seat-.3')
    a = FD('sea+.1', 'seat-.3')
    if a > 0:
        g = Z('sea+.1', .5)
        for y in (-1.5, -.5, .6): p.arrow(p.S(y, z1 + .45 + 1.15 * g, .12)[0], p.S(y, z1 + .42, .12)[0], RED, 20, a)
    p.tg('sea', (-5.4, 3.7), 'sea+.3', 'seat-.3')
    a = FD('wind', 'out-.4'); [p.ar((-8.6, z), (-5.4, z), 'wind', 'out-.4', RED, 20) for z in (8.6, 10.2)]; p.tg('wind', (-7.0, 11.4), 'wind+.2', 'out-.4')
    if a > 0: p.ar((-RB - .7, -1.2), (-RB - .7, .9), 'wind+.6', 'out-.4', RED, 18)
    for y in (-1.2, 0, 1.2): p.ar((y, -1.15), (y, -2.6), 'hold+.1', 'out-.4', GR, 18)
    p.tg('hold', (0, -4.6), 'hold+.3', 'out-.4'); a = FD('out', 'end-.1'); p.flow(p.S([4.4, 3.2, 2.3, 1.95, 1.95], [zp + 1.0, zp + .95, zp + .7, zp + .35, zp], .15), 12, .6, 9, BLUE, a); [p.ar((y, max(z1 - 2.2, .3)), (y, z1 - .7), 'out+.3', 'end-.1', BLUE, 18) for y in (-1.0, .4)] if z1 > 2.4 else None
    p.tg('up', (-5.6, 1.4), 'up+.2', 'end-.1')
