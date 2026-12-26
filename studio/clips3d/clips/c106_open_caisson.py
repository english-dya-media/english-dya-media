"""Open caisson: concrete ring with a sharp edge, sinks as it is dug inside, thixotropic slurry, tilt correction, plug under water, use as pump station."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '106_house_that_sinks_on_purpose'; SEED = 106; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.4, -11.6; RO, RI, H, ZE, ZW = 3.9, 3.2, 9.2, -8.4, -2.4; XC = 0.
LABELS = dict(ring=('Concrete ring', 'navy'), edge=('Sharp steel edge', 'red'), dig=('Dig inside', 'or'), sinks=('It sinks by itself', 'gr'), rub=('The soil holds on', 'red'), slur=('Slippery clay', 'blue'), tilt=('Dig more here', 'or'), plug=('Concrete plug', 'gr'), dry=('Dry inside', 'gr'), pump=('Pump station', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.0, 18.8), (0, -3.4, 12.0), top=[(-3, 0, 3.4), (-6, 0, 5.0)], cy=1080)
    t = hook(s, "Most buildings must not sink. | This one is built to sink. | On purpose, and straight down.", 'A house that<br>sinks on purpose')
    t = beat(s, t, 'Step 1', 'Build it above the ground', "First, a big concrete ring is built above the ground. | At the bottom, it has a sharp steel edge.", 'B', ring=(0, 0), edge=(1, .2)); t = max(t, s.E['edge'] + 1.7)
    t = beat(s, t, 'Step 2', 'Dig inside', "Then a digger takes the soil out from the inside. | The ring gets no more support, | and sinks by its own weight.", dig=(0, .2), sinks=(2, -.1)); t = max(t, s.E['sinks'] + 2.2)
    t = beat(s, t, 'The brake', 'Soil holds on to the wall', "The deeper it goes, the more the soil holds on to the wall. | So slippery clay is pressed in around it, | and it slides again.", 'C', rub=(0, .5), slur=(1, 0)); t = max(t, s.E['slur'] + 2.6)
    t = beat(s, t, 'Careful', 'Keep it straight', "Sometimes, it starts to lean. | Then you dig a little more on the high side, | and it comes back.", lean=(0, .1), tilt=(1, 0), okk=(2, 0)); t = max(t, s.E['okk'] + 1.7)
    t = beat(s, t, 'At the bottom', 'A plug under water', "At full depth, concrete goes in under the water, | as a thick plug. | Then the water is pumped out.", 'B', plug=(0, .3), dry=(2, 0)); t = max(t, s.E['dry'] + 2.4)
    close(s, t, "Now it's a pump station, or a deep garage. | And it won't sink one centimeter more.", 'Now it stays<br>where it is')
    pops(s, 'ring edge dig sinks rub slur tilt okk plug dry' .replace('okk ', '')); s.sound('rumble', s.E['dig'], 2.2, .34); s.sound('rumble', s.E['sinks'], 2.4, .44); s.sound('water', s.E['slur'], 2.2, .22); s.sound('rumble', s.E['tilt'], 1.6, .34); s.sound('water', s.E['plug'], 2.0, .26); s.sound('water', s.E['dry'], 2.0, .24)


def depth():                                                                          # how deep the edge is (0 = on the ground)
    if HK(1.): return -ZE * (1 - Z('rew', .9))
    return (3.0 * Z('sinks-.2', 2.4) if ON('sinks-.2') else 0.) + (.5 * Z('rub', 2.0) if ON('rub') else 0.) + (2.6 * Z('slur+.5', 2.6) if ON('slur+.5') else 0.) + (.6 * Z('tilt', 2.0) if ON('tilt') else 0.) + (1.7 * Z('okk', 1.6) if ON('okk') else 0.)
def lean(): return (2.6 * Z('lean', 1.1) * (1 - (Z('tilt+.3', 1.6) if ON('tilt+.3') else 0.)) if ON('lean') and not HK() else 0.)
def floor_():                                                                         # bottom of the hole inside
    d = depth()
    if HK(1.): return -d
    if not ON('dig'): return 0.
    e = 1.0 * Z('dig', 1.6); return -(d + e * (1 if not ON('plug-.6') else 1 - Z('plug-.6', .5) * .0)) if d + e < -ZE + .6 else ZE - .6
def dry(): return 1. if HK() else (Z('dry-.1', 1.8) if ON('dry-.1') else 0.)
def built(): return 1. if HK(.0) else (1 - Z('rew+.7', .3) if HK(1.2) else (Z('ring-.4', 1.4) if ON('ring-.4') else 0.))


def build():
    global wall_, G, rg, sh, wt, plg, ex, crn, clam, ppl, inn, rail_
    ys = np.unique(np.concatenate([grid(YL, (-RO,), (-RI,), (RI,), (RO,), YH, step=.5)])); xs = np.unique(np.concatenate([np.arange(0, 4.3, .14), grid(4.4, W, step=.6)])); G = Ground(ys, W, [lambda y: -1.6 + .1 * np.sin(y * .8), lambda y: -9.3 + .12 * np.sin(y * .5)], ['soil', 'sand', 'clay2'], ZB, surf=0., skin=.12, tops=['grass', lit('sand2', .14), lit('soil2', .14)], topm=None, xs=xs); G.stones(20, lambda y, z: abs(y) < RO + .4, (.08, .24), z1=-1.0)
    rg = empty('rg'); b = halftube('wall', RI, RO, 'conc', 44); b.parent = rg; b.scale.z = H - .7; b.location = (.02, 0, .7); wall_ = b; q = B(); n = 40; a = np.linspace(math.pi / 2, 1.5 * math.pi, n + 1); V = [(r_ * math.cos(v) + .02, r_ * math.sin(v), z) for r_, z in ((RO, .7), (RI, .7), (RO - .02, 0), (RO - .16, 0)) for v in a]; m = n + 1; F = [(k * m + i, k * m + i + 1, l * m + i + 1, l * m + i) for k, l in ((2, 0), (1, 3), (3, 2)) for i in range(n)]; F += [(0, m, 3 * m, 2 * m), (n, 2 * m + n, 3 * m + n, m + n)]; sh = add('shoe', nmesh('shoe', V, F, [C['red']], None, False)); sh.parent = rg
    wt = halfcyl('wt', RI - .01, 'water', 40); wt.location.x = .012; plg = halfcyl('plg', RI + .10, 'conc2', 40); plg.location.x = .016; ex = Excavator('ex', M['yellow']); ppl = people(4); inn = B(); [inn.cyl((-1.3, y, .1), (-1.3, y, 1.5), .42, C['blue'], 20).cyl((-1.3, y, 1.5), (-1.3, y, 8.2), .13, C['green'], 14) for y in (-1.5, 0, 1.5)]; inn.box((-1.6, 0, 3.6), (3.0, 2 * RI * .82, .16), C['conc']).box((-1.6, 0, 6.2), (3.0, 2 * RI * .82, .16), C['conc']); inn = inn.build('inn', None, .02)
    crn = Crane('cr', M['orange'], 9.5, 64); clam = B().box((0, 0, .5), (.5, 1.0, .5), M['dark']).box((0, -.28, .05), (.8, .5, .7), M['yellow']).box((0, .28, .05), (.8, .5, .7), M['yellow']).build('clam', None, .04); b = B(); b.box((-2.2, 0, .1), (4.6, 2 * RO + .6, .2), C['conc']).box((-2.6, 0, 1.4), (3.0, 4.6, 2.4), C['cream']).box((-2.6, 0, 2.7), (3.4, 5.0, .25), C['roof']).box((-1.08, 1.2, 1.1), (.06, 1.0, 1.9), C['blue']).box((-1.08, -.9, 1.5), (.06, 1.5, .9), M['glass']); rail_ = b.build('top', None, .03); G.plants('a -9.4 8.4 1.0, f -11.0 -8.6 1.1, s -3.2 8.6 .9, t -6.0 -8.8 .9')


def pose(t):
    d, th, f, w, k = depth(), math.radians(lean()), floor_(), dry(), built(); y = G.y_; X, Y = G.X, G.Y; r_ = np.sqrt(X ** 2 + Y ** 2); ins = np.abs(y) < RI + .001; ring = np.abs(y) <= RO; T = np.where(ins, f, np.where(ring, -d, 0.)); sl = Z('slur-.1', .8) if ON('slur-.1') and not HK() else 0.
    zz = np.where(r_ < RI + .01, f, np.where(r_ < RO, -d if d > .01 else 0., 0.)); G.cut(T, dz=zz - T[None], key=(round(d, 3), round(f, 3)), topm=lambda x, yy: np.where(np.sqrt(x * x + yy * yy) < RO + .1, 2 if f > -1.6 else 1, 0) if f < -.02 or d > .02 else np.zeros(np.shape(yy), int))
    rg.location = (0, 0, -d); rg.rotation_euler.x = th; [vis(c, k > .02) for c in rg.children]; wall_.scale.z = max(.02, (H - .7) * k)
    lv = ZW; wz = mix(lv, f, w); wz = mix(f, wz, Z('rub-.6', .9) if ON('rub-.6') else 0.); zspan(wt, f + .01, wz, f < lv - .1 and w < .98 and not HK() and ON('rub-.6')); wt.scale.x = wt.scale.y = 1 - .012 * lean(); p = 1. if HK(.0) else (1 - Z('rew', .6) if HK(1.) else (Z('plug', 1.8) if ON('plug') else 0.)); zspan(plg, ZE - .6, ZE - .6 + 1.35 * p, p > .02 and d > 7)
    e = IO('dig-.4', 'rub-.8', .4, .4) if ON('dig-.4') and not HK() else 0.; digging(ex, -2.3, -.4, f, .5 + .8 * math.sin(max(0, t - T_('dig')) * .7), max(0, t - T_('dig')) / 1.6, 1, .52 * e); c = IO('rub-.4', 'dry', .5, .4) if ON('rub-.4') and not HK() else 0.; crn.pose(-9.6, 1.0, 0, 0., .95 * c); crn.k = 1. if c > .95 else 0.; u = .5 - .5 * math.cos((t - T_('rub')) * 1.5); yc = 1.2 if ON('tilt-.2', 'okk') else 0.; zc = mix(1.4, f + .3, u) if not ON('plug-.5') else 2.4; clam.location = (-3.0, yc, zc); grow(clam, c); crn.hang((-3.0, yc, zc + .7), c > .95)
    end = HK(.35) or ON('end-.2'); vis(rail_, end); vis(inn, end or w > .6); inn.location.z = ZE + .75; put(ppl[0], -2.0, -6.4, 0, .8, 1.); put(ppl[1], -3.4, 6.6, 0, -.8, 1.); put(ppl[2], -1.2, 5.6, 0, 2.2, 1.); put(ppl[3], -.9, -1.0, ZE + .75, .6, 1. if (w > .7 and not HK()) or HK(.35) else 0.)


def overlay(p):
    t = p.t; X = .10; d, f = depth(), floor_(); p.lab('ring', (.1, -RI - .3, 5.0), (-7.4, 6.4), 'ring+.6', 'dig+.3'); p.lab('edge', (.1, RO - .3, .25), (7.0, -1.4), 'edge', 'dig+.3'); p.tg('dig', (0, -1.8 - d), 'dig+.4', 'sinks-.1'); [p.ar((sg * (RO + 1.0), 2.8), (sg * (RO + 1.0), .8), 'sinks', 'rub-.6', GR, 20, X) for sg in (-1, 1)]; p.tg('sinks', (0, -5.6), 'sinks+.2', 'rub-.6'); fd = FD('rub', 'slur+.2')
    if fd > 0: [p.arrow(p.S(sg * (RO + .30), z - .5, X)[0], p.S(sg * (RO + .30), z + .5, X)[0], RED, 14, fd) for z in np.linspace(-.9, -d + .9, 3) for sg in (-1, 1)]
    p.tg('rub', (6.0 if False else 0, -7.4), 'rub+.2', 'slur-.1'); fd = FD('slur-.1', 'plug-.6')
    if fd > 0: u = Z('slur-.1', 1.0); th = math.radians(lean()); [p.line(p.S([sg * (RO + .07), sg * (RO + .07)], [-.02, mix(-.05, -d + .3, u)], X), BLUE, 15, .85 * fd, None, 0) for sg in (-1, 1)]; [p.flow(p.S([sg * (RO + .07)] * 2, [-.02, mix(-.1, -d + .3, u)], X), 9, .4, 6, WH, fd * (1 - FD('lean', 1e9))) for sg in (-1, 1)]
    p.tg('slur', (0, -7.7), 'slur+.2', 'lean-.4'); p.lab('tilt', (.1, RI * .6, f + .1), (-2.9, -7.8), 'tilt+.1', 'okk+.2'); p.ok((0, -7.8), 'okk+.8', 'plug-.6'); p.lab('plug', (.1, 1.0, ZE + .1), (7.3, -7.5), 'plug+.7', 'end+.1'); p.tg('dry', (6.6, -4.2), 'dry+.3', 'end+.1')
