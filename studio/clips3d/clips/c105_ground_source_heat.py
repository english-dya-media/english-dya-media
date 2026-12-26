"""Ground source heat pump: constant temperature at depth, borehole with a U-pipe, grout, heat pump, cooling in summer, distance between boreholes."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['grt'] = flat('c_grt', '#b9b3a6', .85, .10, 1.4); C['cold'] = flat('c_cold', '#3b8fd6', .4); C['warm'] = flat('c_warm', '#e0592f', .4); C['snow'] = flat('c_snow', '#eef3f7', .9, .03, 1.)
else: from ov import *
FILE = '105_heat_from_the_garden'; SEED = 105; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 9.6, 12.4, -13.6; YB, RB, ZT = 3.4, .62, -12.6
LABELS = dict(win=('Winter: -5°C', 'blue'), sum=('Summer: 30°C', 'or'), same=('Always 10 to 12°C', 'gr'), dep=('Down to 100 m and more', 'navy'), hole=('One thin hole', 'navy'), pipe=('A loop of pipe', 'navy'), grt=('Filled up tight', ''), down=('Cold down', 'blue'), up=('Warmer up', 'red'), hp=('Heat pump', 'navy'), two=('6 m or more', 'gr'), cold=('Too close: the ground gets cold', 'blue'), back=('Heat goes back', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -3.6, 18.6), (YB - .3, -9.4, 6.2), top=[(-5, -4, 5.2)], cy=1080); s.shot('D', (0, 0, -.6), 15.4, 13, 8)
    t = hook(s, "It's freezing outside. | But this house gets its heat | from the garden.", 'Heat from<br>the garden')
    t = beat(s, t, 'A few meters down', 'No summer, no winter', "Up here, it's freezing in winter, and hot in summer. | But ten meters down, the ground doesn't notice. | It always has ten to twelve degrees.", 'B', win=(0, .5), sum=(0, 1.9), same=(2, 0)); t = max(t, s.E['same'] + 1.9)
    t = beat(s, t, 'So you drill', 'One thin, deep hole', "So you drill a thin hole, a hundred meters deep, or more. | A loop of pipe goes in, | and the gap is filled up tight.", drill=(0, 0), dep=(0, 1.5), pipe=(1, 0), grt=(2, 0)); t = max(t, s.E['grt'] + 1.9)
    t = beat(s, t, 'In the pipe', 'Cold down, warm up', "Cold water goes down on one side. | On its way, the ground warms it up, | just by a few degrees.", 'C', down=(0, 0), up=(1, .3)); t = max(t, s.E['up'] + 2.4)
    t = beat(s, t, 'In the house', 'A heat pump does the rest', "That's enough. | A heat pump turns a few degrees | into a warm house.", 'D', hp=(1, 0), warm=(2, 0)); t = max(t, s.E['warm'] + 1.9)
    t = beat(s, t, 'Not too close', 'The ground gets cold, too', "But two holes that are too close | take the heat from each other. | So keep some distance.", 'B', cold=(0, .4), two=(2, 0)); t = max(t, s.E['two'] + 1.9)
    close(s, t, "In summer, it works the other way around. | The ground is a battery for heat.", 'The ground is<br>a battery for heat'); s.ev(back=s.cut(0, .3))
    pops(s, 'win sum same dep pipe grt down up hp cold two'); s.sound('drill', s.E['drill'], 2.6, .34); s.sound('water', s.E['down'], 4.2, .26); s.sound('water', s.E['hp'], 2.4, .16)


def dr(e, d, a=.5): return 1. if HK(.0) else (1 - Z('rew', a) if HK(1.) else (Z(e, d) if ON(e) else 0.))
def snow(): return 1 - Z('sum-.3', .5) if ON('sum-.3', 'same+.9') and not HK() else (Z('same+.9', .6) if ON('same+.9', 'back-.2') else (1 - Z('back-.2', .8) if ON('back-.2') else 1.))
def temp(z, s_): d = np.asarray(z, float); return np.exp(d / 2.6) * s_                       # share of the season's warmth at depth z


def build():
    global G, bore_, gt, p1, p2, ub, hs, hp, rig, ppl, tr, sn, st_, sn2, hd, bits, hole2
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.array([YB - RB, YB + RB])])); G = Ground(ys, W, [lambda y: -2.2 + .1 * np.sin(y * .8), lambda y: -7.2 + .14 * np.sin(y * .5)], ['soil', 'clay2', 'rock'], ZB, surf=0., skin=.12, tops=['grass', 'snow']); G.stones(26, lambda y, z: abs(y - YB) < 1.0 or abs(y + 4.4) < .9, (.10, .30), z1=-1.0)
    bore_ = halfcyl('bore', RB, 'slate', 28); bore_.location.x = .010; bore_.location.y = YB; gt = halfcyl('gt', RB - .02, 'grt', 28); gt.location.x = .016; gt.location.y = YB; p1 = rod('p1', .15, C['cold'], 16); p2 = rod('p2', .15, C['warm'], 16); b = B(); v = np.linspace(0, math.pi, 13); [b.cyl((0, -.30 * math.cos(a), -.30 * math.sin(a)), (0, -.30 * math.cos(c), -.30 * math.sin(c)), .15, C['cold'], 14) for a, c in zip(v, v[1:])]; ub = b.build('ub')
    hs = house('hs', 5.0, 5.0, 3.0, 'cream', 'roof'); hs.location = (-4.8, -4.2, 0); hp = B().box((0, 0, .75), (.9, 1.1, 1.5), C['white']).cyl((.46, 0, .85), (.50, 0, .85), .42, C['slate'], 24).box((.47, 0, 1.33), (.03, .8, .12), C['green']).build('hp', None, .04); rig = rigonly('rg'); ppl = people(2)
    hd = B(); [hd.cyl((.04, YB + s_ * .30, -.75), (.04, YB + s_ * .30 if s_ > 0 else YB - .30, -.55), .13, C['cold' if s_ < 0 else 'warm'], 14) for s_ in (-1, 1)]; [hd.cyl((.04 - .02 * k, YB - .30 + .60 * k, -.62 - .34 * k), (.04 - .02 * k, -1.4, -.62 - .34 * k), .13, C['cold' if k == 0 else 'warm'], 14) for k in (0, 1)]; [hd.cyl((.04 - .02 * k, -1.4, -.62 - .34 * k), (-.6, -1.4 - .0 * k, -.62 - .34 * k + .0), .13, C['cold' if k == 0 else 'warm'], 14) for k in (0, 1)]; hd = hd.build('hd')
    sn = B().box((-4.8, -4.2, .0), (.1, .1, .1), C['snow']).build('sn'); vis(sn, 0); st_ = G.plants('f -10.4 -8.4 1.1, a -8.8 7.0 1.1, s -2.6 7.4 .9, f -11.0 1.4 1.0, t -5.0 5.6 .8'); hole2 = halfcyl('h2', RB, 'grt', 28); hole2.location.x = .014


def pose(t):
    s_ = snow(); G.cut(None, key=round(s_, 1) > .5, topm=lambda x, y: np.full(np.shape(y), 1 if s_ > .5 else 0)); h = dr('drill', 2.4); zspan(bore_, mix(0, ZT, h), .0, h > .01); q = dr('pipe', 1.2); zb = mix(1.0, ZT + .55, q)
    for o, dy in ((p1, -.30), (p2, .30)): bar(o, (.10, YB + dy, zb), (.10, YB + dy, -.55 if q > .95 else min(3.4, zb + 12.5)), q > .01)
    vis(ub, q > .01); ub.location = (.10, YB, zb); g = dr('grt', 1.3); zspan(gt, ZT, mix(ZT, -.25, g), g > .01); w = dr('grt+.8', .3); vis(hd, w > .5); kr = IO('drill-.6', 'pipe+.4', .5, .4) if ON('drill-.6') and not HK() else 0.; rigpose(rig, -1.5, YB, 0., 0., .80 * kr)
    put(hp, -.9, -1.4, 0, 0., 1. if HK(.4) else POP('hp-.3', .5) if ON('hp-.3') else 0.); put(ppl[0], -2.2, 6.2, 0, -1.2, 1. if kr > .5 else 0.); put(ppl[1], -1.4, .4, 0, .6, 1. if kr > .5 or ON('back') else 0.)
    k = IO('cold-.4', 'end+.0', .5, .4) if ON('cold-.4') and not HK() else 0.; m = Z('two-.2', 1.0) if ON('two-.2') else 0.; hole2.location.y = mix(YB - 1.75, -4.4, m); zspan(hole2, ZT, -.12, k > .3)


def overlay(p):
    t = p.t; X = .02; s_ = snow(); f = FD('win-.2', 'drill-.5') + (FD('sum-.2', 'same+.9') * 0); r = np.random.default_rng(3)
    if s_ > .3 and not ON('back'): [p.dot(p.S(y + .25 * math.sin(t + q * 9), 7.8 * (1 - (q + t * .16) % 1) + .1, .0)[0], 5, WH, .85 * s_, 0) for y, q in zip(r.uniform(YL, YH, 70), r.uniform(0, 1, 70))]
    if f > 0:
        zz = np.linspace(-.12, -9.6, 40); hot = ON('sum-.2', 'same+.9'); c = (.95, .45, .15) if hot else (.25, .55, .95); [p.poly(p.S([YL + .02, YH - .02, YH - .02, YL + .02], [a, a, b, b], X), c, .50 * f * float(temp(a, 1.)), None, 0, 1) for a, b in zip(zz, zz[1:])]
        z0 = -5.6; p.poly(p.S([YL + .02, YH - .02, YH - .02, YL + .02], [z0, z0, -12.0, -12.0], X), GR, .20, GR, 6, FD('same', 'drill-.5'), (16, 12))
    p.tg('win', (5.6, 3.2), 'win', 'sum'); p.tg('sum', (5.6, 3.2), 'sum+.1', 'same+.8'); p.tg('same', (0, -8.4), 'same', 'drill-.5'); p.lab('dep', (.1, YB - RB, -8.0), (-3.4, -9.2), 'dep', 'grt+.1'); p.lab('pipe', (.2, YB - .3, -5.0), (-1.6, -4.2), 'pipe+.6', 'down-.8'); p.lab('grt', (.1, YB + .1, -3.2), (7.0, -4.4), 'grt+.6', 'down-.8')
    live = (1. - Z('rew', .3) if HK() else 1. if ON('down') else 0.) ; su = ON('back')
    if live > 0:
        zz = np.linspace(-.6, -9.5, 60); zt = next((float(v) for v in zz if p.S(YB, v, .3)[0][1] > 415), -9.); n = 18 if zt > -2 else 9; p.flow(p.S([YB - .30] * 2, [zt, ZT + .5], .30), n, .22, 9, WH, live); p.flow(p.S([YB + .30] * 2, [ZT + .5, zt], .30), n, .22, 9, WH, live)
    f = FD('up', 'hp-.9')
    if f > 0: [p.arrow(p.S(YB + sg * 2.4, z, X)[0], p.S(YB + sg * .80, z, X)[0], RED, 13, f) for z in (-7.4, -8.7, -10.0, -11.3) for sg in (-1, 1)]
    p.tg('down', (YB - 1.75, -6.75), 'down+.1', 'hp-.9'); p.tg('up', (YB + 1.45, -6.75), 'up', 'hp-.9'); p.lab('hp', (-.4, -1.4, 1.2), (1.9, 2.9), 'hp', 'cold-.8'); f = FD('warm', 'cold-.8')
    if f > 0: a = p.px([(-2.2, -4.2, 1.4)])[0]; [p.waves((-2.2, -4.4, 1.6), f, RED, 80) for _ in (0,)]
    f = FD('cold', 'end+.1')
    if f > 0: m = Z('two-.2', 1.0) if ON('two-.2') else 0.; y2 = mix(YB - 1.75, -4.4, m); [p.poly(p.S(yc + (1.25 + .3 * k) * np.cos(np.linspace(0, 2 * math.pi, 40)), -6.4 + (5.2 + .3 * k) * np.sin(np.linspace(0, 2 * math.pi, 40)), X), (.25, .55, .95), .16 + .10 * (1 - m), None, 0, f) for yc in (YB, y2) for k in range(2)]
    p.tg('cold', (YB - 4.6, -2.4), 'cold+.2', 'two'); f = FD('two', 'end+.1')
    if f > 0: p.arrow(p.S(-.6, -1.5, X)[0], p.S(-4.3, -1.5, X)[0], GR, 12, f); p.arrow(p.S(-.6, -1.5, X)[0], p.S(YB - .1, -1.5, X)[0], GR, 12, f)
    p.tg('two', (-.5, -2.6), 'two+.2', 'end+.1'); p.tg('back', (-1.2, -7.6), 'back', 'end+3.2') if ON('back') else None; f = FD('back', 'end+3.6')
    if f > 0: [p.arrow(p.S(YB + sg * .80, z, X)[0], p.S(YB + sg * 2.6, z, X)[0], RED, 13, f) for z in (-4.0, -6.5, -9.0, -11.2) for sg in (-1, 1)]
