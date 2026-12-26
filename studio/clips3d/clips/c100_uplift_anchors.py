"""Uplift: empty basement below the groundwater, too light without a tower, steel anchors drilled and tested, pumps off."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['grt'] = flat('c_grt', '#c9c4b8', .85, .10, 1.4)
else: from ov import *
FILE = '100_basement_that_wants_to_float'; SEED = 100; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -13.4; BW, ZF, ZW = 6.0, -6.2, -1.3; XD = -9.2; AY = [-4.8, -2.4, 0., 2.4, 4.8]; ZA = -12.0
LABELS = dict(up=('Water pushes up', 'blue'), eight=('5 tons on every m²', 'red'), tower=('A tower holds it down', 'gr'), light=('A garage is too light', 'red'), flt=('It comes up', 'red'), drill=('Long steel bars', 'navy'), grout=('Grout', 'or'), test=('Pull test', 'or'), cast=('Cast into the floor', 'gr'), off=('Pumps off', 'navy'), ok=('Nothing moves', 'gr'), pump=('Pump', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 18.6), (0, -8.0, 13.2), top=[(-3, 0, 3.6)], cy=1080); s.shot('D', (0, 0, -1.4), 20.6, 13, 8)
    t = hook(s, "This garage is empty, and dry. | And the groundwater is trying to lift it up, | all day long.", 'A basement that<br>wants to float')
    t = beat(s, t, 'Like a boat', 'Water pushes up', "The deeper the floor, the harder the water pushes. | Five meters below the water, | that's five tons on every square meter.", 'B', up=(0, .2), eight=(2, 0)); t = max(t, s.E['eight'] + 1.8)
    t = beat(s, t, 'Too light', 'It would come up', "With a tower on top, that's no problem. | But a garage alone is too light. | It would come up, and crack.", 'D', tower=(0, -.1), light=(1, 0), flt=(2, 0)); t = max(t, s.E['flt'] + 2.4)
    t = beat(s, t, 'The answer', 'Tie it to the ground', "So before the floor is poured, | long steel bars go deep into the ground, | and grout holds them there.", 'B', pit=(0, -.5), drill=(1, 0), grout=(2, 0)); t = max(t, s.E['grout'] + 2.0)
    t = beat(s, t, 'Bar by bar', 'Every one gets tested', "Each bar gets pulled hard, | harder than the water ever will. | Then its head goes into the concrete floor.", 'C', test=(0, 0), cast=(2, 0)); t = max(t, s.E['cast'] + 2.0)
    t = beat(s, t, 'Only then', 'The pumps can stop', "Only when the garage is finished, the pumps can stop. | The water comes back, and pushes. | But nothing moves.", 'B', box=(0, -.4), off=(0, 1.6), back=(1, 0), ok=(2, 0)); t = max(t, s.E['ok'] + 1.9)
    close(s, t, "Most foundations have to push. | This one has to pull.", 'Most foundations push.<br>This one pulls.')
    pops(s, 'up eight tower light flt drill grout test cast off ok'); s.sound('water', s.E['up'], 3.0, .22); s.sound('rumble', s.E['flt'], 1.8, .55); s.sound('drill', s.E['drill'], 2.2, .32); s.sound('rumble', s.E['test'], 1.8, .26); s.sound('water', s.E['back'], 2.6, .28)


def site():                                                                           # 1 = open pit
    if HK() or not ON('pit'): return 0.
    return Z('pit', .7) if not ON('box') else 1 - Z('box', 1.0)
def rise(): return IO('flt', 'pit-.5', 1.6, .5) if ON('flt') else 0.
def anch(): return 1. if HK(.0) else (1 - Z('rew', .6) if HK(1.) else (Z('drill-.2', 2.0) if ON('drill-.2') else 0.))
def gw(y):
    """Groundwater: lowered around the pit while the pumps run."""
    s_ = site(); k = s_ if not ON('box') else (1 - (Z('back-.2', 2.0) if ON('back-.2') else 0.)); r = np.clip((np.abs(np.asarray(y, float)) - BW) / (YH - BW), 0, 1); return ZW - k * (ZF - 1.4 - ZW) * -1 * (1 - .52 * r ** .7)


def build():
    global G, bx, twr, bars, grt_, plates, rig, jk, ppl, cars, pmp, wls, slb, tr_
    ys = grid(YL, (-BW,), (BW,), YH, step=.5); xs = grid(0, (-XD,), W, step=.6); G = Ground(ys, W, [lambda y: -8.6 + .12 * np.sin(y * .6)], ['sand', 'clay2'], ZB, surf=0., skin=.12, tops=['grass', lit('sand', .15)], topm=None, xs=xs); G.stones(18, lambda y, z: abs(y) < BW + .3, (.08, .22), z1=-1.0)
    t_ = .42; b = B(); h = -ZF; b.box((XD / 2, 0, t_ / 2 + .25), (-XD, 2 * BW, t_ + .5), C['conc']).box((XD / 2, 0, h - .2), (-XD, 2 * BW, .4), C['conc']).box((XD / 2 - .005, 0, h * .56), (-XD, 2 * BW - .04, .30), C['conc2']); [b.box((XD / 2 - .010, s * (BW - .19), h / 2), (-XD, .36, h - .02), C['conc']) for s in (-1, 1)]; b.box((XD + .15, 0, h / 2), (.3, 2 * BW - .1, h - .1), C['conc2']); [b.box((-.55 - 3.0 * k, y, h / 2), (.42, .42, h - .3), C['conc2']) for k in range(3) for y in (-2., 2.)]; bx = b.build('bx', None, .02); cars = []
    for i, (x, y, z, c) in enumerate(((-1.5, -4.2, .92, '#e8452f'), (-1.5, 0., .92, '#f7f7f4'), (-1.5, 4.0, .92, '#2f7fc4'), (-1.5, -4.0, .56 * h + .15, '#f2b531'), (-1.5, .1, .56 * h + .15, '#3aa55f'), (-1.5, 4.1, .56 * h + .15, '#e8452f'))): o = toycar(f'ca{i}', c); o.parent = bx; o.location = (x, y, z); o.scale = (.80,) * 3; cars.append(o)
    twr = tower('twr', 7.4, 9.6, 9.6, 'sky', 6, 3, 5); twr.location = (-4.4, 0, 0); bars = [rod(f'ba{i}', .085, M['steel'], 12) for i in range(5)]; grt_ = [rod(f'gt{i}', .24, C['grt'], 16) for i in range(5)]; plates = [B().box((0, 0, 0), (.62, .62, .14), C['steel']).cyl((0, 0, .05), (0, 0, .22), .15, C['steel'], 6).build(f'pt{i}', None, .02) for i in range(5)]
    rig = rigonly('rg'); jk = B().cyl((0, 0, 0), (0, 0, .75), .30, C['yellow'], 20).cyl((0, 0, .75), (0, 0, .95), .36, C['steel'], 20).build('jk', None, .02); ppl = people(4); pmp = [B().cyl((0, 0, -.05), (0, 0, .7), .10, C['blue'], 14).cyl((0, 0, .6), (0, sg * 1.5, .6), .10, C['blue'], 14).build(f'pm{sg}') for sg in (1, -1)]; wls = [slab(f'wl{sg}', sg * (BW + .09) - .09, sg * (BW + .09) + .09, -8.2, .15, 'steel', .02, XD) for sg in (-1, 1)]; slb = slab('slb', -BW + .02, BW - .02, ZF, ZF + .92, 'conc', .015, XD); tr_ = G.plants('a -10.6 -9.4 1.0, f -11.2 8.6 1.1, s -5.0 9.0 .9, s -3.4 -9.4 .8') + [plant('b', -3.2, -2.9, 0, .8), plant('s', -2.4, 2.6, 0, .9), plant('a', -6.6, 2.8, 0, .9)]


def pose(t):
    s_, r_ = site(), rise(); pitz = ZF * 1.; T = np.where(np.abs(G.y_) < BW, pitz, 0.); G.cut(T, dz=np.where((G.X < XD - .001) & (np.abs(G.Y) < BW), -pitz, 0.), key=1, topm=lambda x, y: np.where((np.abs(y) < BW - .001) & (x > XD - .02), 1, 0))
    b_ = 1. if HK() or not ON('pit') else (1 - Z('pit', .6) if not ON('box') else Z('box', 1.0)); vis(bx, b_ > .02); [vis(o, b_ > .6) for o in cars]; bx.location = (.0, 0, ZF + 1.35 * r_ + (0 if b_ > .98 else -.0)); bx.scale.z = max(b_, .02); gr = b_ > .9
    for o in tr_[4:]: grow(o, (.8 if o is tr_[4] else .9) * (1 if gr and not (ON('tower-.2', 'light')) else 0)); o.location.z = 1.35 * r_
    k = 0. if HK() else IO('tower-.2', 'light+.1', .7, .4) if ON('tower-.2') else 0.; grow(twr, k); a = anch(); f = ON('pit') and not HK()
    for i, (o, g, pl) in enumerate(zip(bars, grt_, plates)): y = AY[i]; u = c01(a * 1.7 - .17 * i); hd = ZF + .55 if not HK(1.) else ZF + .55; bar(o, (.10, y, hd), (.10, y, hd + (ZA - hd) * max(u, .01)), u > .01); q = 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (Z(f'grout+{.14 * i:.2f}', .8) if ON('grout') else 0.)); bar(g, (.06, y, ZA), (.06, y, ZA + 3.6 * max(q, .01)), q > .01); c = Z('cast-.3', .4) if ON('cast-.3') else (1. if HK(.6) else 0.); vis(pl, c > .02); pl.location = (.16, y, ZF + .50)
    c = (Z('cast+.2', 1.1) if ON('cast+.2') else 0.) if f and not ON('box+1.0') else 0.; vis(slb, c > .01); slb.scale.z = max(.01, c); w = site() if f else 0.; [vis(o, f and not ON('box+.8')) for o in wls]
    pk = 1. if f and not ON('off') else 0.; [grow(o, pk if s_ > .4 or ON('box') else 0) for o in pmp]; [setattr(o, 'location', (-.5, sg * (BW + 1.3), 0)) for o, sg in zip(pmp, (1, -1))]; kr = IO('pit+.5', 'grout+1.0', .5, .4) if ON('pit+.5') and not HK() else 0.; i = min(4, int(c01((NOW[0] - T_('drill')) / 2.0) * 5)); rigpose(rig, -1.35, AY[i] + 0., ZF, 0., .52 * kr) if ON('pit+.3') or True else None
    j = IO('test-.3', 'cast-.3', .4, .3) if ON('test-.3') and not HK() else 0.; ji = min(2, int(max(0, NOW[0] - T_('test')) / 1.1)); jk.location = (.10, AY[1 + ji], ZF + .42 + .10 * abs(math.sin((NOW[0] - T_('test')) * math.pi / 1.1))); grow(jk, 1.25 * j)
    put(ppl[0], -2.2, -3.4, ZF, .4, 1. if .9 < s_ and not ON('cast') else 0.); put(ppl[1], -2.6, 3.4, ZF, -.4, 1. if .9 < s_ and not ON('cast') else 0.); put(ppl[2], -1.8, 8.4, 0, -.6, 1.); put(ppl[3], -4.4, -8.2, 0, .6, 1.)


def overlay(p):
    t = p.t; X = .012; s_, r_ = site(), rise()
    for sg in (-1, 1): y = sg * np.linspace(BW + .02, YH - .02, 40); z = gw(y); P = np.concatenate([p.S(y, z, X), p.S(y[::-1], 0 * y - 8.6 + .12 * np.sin(y[::-1] * .6), X)]); p.poly(P, (.40, .60, .88), .46, None, 0, 1.); p.line(p.S(y, z, X), BLUE, 6, 1., None, 3)
    y = np.linspace(-BW, BW, 30); top = np.minimum(ZF - .02, float(gw(BW))) + 0 * y; P = np.concatenate([p.S(y, top, X), p.S(y[::-1], -8.6 + .12 * np.sin(y[::-1] * .6), X)]); p.poly(P, (.40, .60, .88), .46, None, 0, 1.)
    if r_ > .02: p.poly(p.S([-BW, BW, BW, -BW], [ZF, ZF, ZF + 1.35 * r_, ZF + 1.35 * r_], .03), (.16, .52, .88), .85, None, 0, 1.)
    f = FD('up', 'tower-.6') + (FD('light-.1', 'pit-.4') if ON('light-.1') else 0.) + (FD('back+.4', 'end+1.6') if ON('back+.4') else 0.); f = min(f, 1.) if not HK() else 1 - Z('rew', .3)
    if f > 0: [p.arrow(p.S(v, ZF - 1.75 + 1.35 * r_ * .7, .1)[0], p.S(v, ZF - .12 + 1.35 * r_ * .7, .1)[0], BLUE, 17, f) for v in (-3.6, -1.2, 1.2, 3.6)]
    p.tg('up', (0, -8.9), 'up+.1', 'tower-.6'); p.tg('eight', (0, -10.2), 'eight', 'tower-.6'); p.tg('tower', (-6.8, 5.6), 'tower+.2', 'light'); p.tg('light', (0, 2.4), 'light+.1', 'flt+.1'); p.tg('flt', (0, 3.6), 'flt+.2', 'pit-.4'); p.lab('drill', (.15, AY[4], -8.6), (8.3, -7.6), 'drill+.9', 'test-.7'); p.lab('grout', (.2, AY[4], -10.6), (8.3, -10.4), 'grout+.5', 'test-.7'); f = FD('test', 'cast-.3')
    if f > 0: ji = min(2, int(max(0, t - T_('test')) / 1.1)); u = abs(math.sin((t - T_('test')) * math.pi / 1.1)); v = AY[1 + ji]; p.arrow(p.S(v, ZF + 1.7, .1)[0], p.S(v, ZF + 2.5 + .7 * u, .1)[0], RED, 20, f)
    p.tg('test', (-4.4, -3.6), 'test+.1', 'cast-.2'); p.lab('cast', (.2, AY[3], ZF + .5), (3.9, -3.4), 'cast+.3', 'box-.2'); p.lab('off', (-.4, BW + 1.3, .6), (7.4, 3.2), 'off', 'end+.1'); p.tg('ok', (0, 2.6), 'ok+.1', 'end+.1')
    f = FD('ok', 'end+1.4')
    if f > 0: [p.arrow(p.S(v, -8.0, .1)[0], p.S(v, -9.5, .1)[0], GR, 17, f) for v in AY]
