"""Carbon storage: capture at the factory, injection below 800 m, dense CO2 in the pores of a sandstone, caprock, monitoring, slow dissolution and mineralisation (Sleipner since 1996)."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['cap'] = flat('c_cap', '#59636f', .9, .08, .5, 0, .2, 2.); C['ss'] = flat('c_ss', '#dfc38a', .95, .12, .9, 0, .4, 5.); C['base_'] = flat('c_base_', '#8a96a3', .9, .10, .3, 0, .2, 1.6)
else: from ov import *
FILE = '123_putting_carbon_back'; SEED = 123; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.6, 10.6, 12.4, -11.2; YW, ZI = 1.4, -8.9; CO = (.93, .47, .13)
def capb(y): y = np.asarray(y, float); return -6.9 + .95 * np.exp(-((y - .6) / 5.2) ** 2) + .06 * np.sin(y * 1.1)
def capt(y): return capb(y) + 1.55
def resb(y): y = np.asarray(y, float); return -9.7 + .5 * np.exp(-((y - .6) / 6) ** 2)
LABELS = dict(catch=('Catch it here', 'or'), well=('Press it down', 'navy'), deep=('Below 800 m', 'navy'), liq=('Almost as dense as a liquid', 'or'), sand=('Sandstone', ''), pore=('Between the grains', 'or'), cap=('Dense clay rock', 'navy'), stop=('It cannot get through', 'gr'), ear=('Sensors listen', 'blue'), dis=('It dissolves', 'blue'), stone=('It turns to stone', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -3.6, 20.8), (.4, -6.6, 13.2), top=[(-6, -6, 5.6)], cy=1080)
    t = hook(s, "What if we put the exhaust gas back underground? | In Norway, they've been doing it since nineteen ninety-six. | But why does it stay down?", 'Putting carbon<br>back')
    t = beat(s, t, 'Step 1', 'Catch it', "First, the factory catches its carbon dioxide, | before it leaves the chimney.", 'B', catch=(0, .3)); t = max(t, s.E['catch'] + 3.0)
    t = beat(s, t, 'Step 2', 'Press it down, deep', "Then it's pressed down a well, deeper than eight hundred meters. | Down there, the pressure is so high | that the gas gets almost as dense as a liquid.", well=(0, 0), deep=(0, 1.6), liq=(2, .2)); t = max(t, s.E['liq'] + 2.0)
    t = beat(s, t, 'Step 3', 'No cave needed', "It doesn't need a cave. | It goes into sandstone, | into the tiny spaces between the grains.", 'C', sand=(1, 0), pore=(2, 0)); t = max(t, s.E['pore'] + 2.8)
    t = beat(s, t, 'The lid', 'A roof of clay rock', "It's lighter than the salty water down there, so it rises. | But above, there's a thick layer of dense clay rock. | It can't get through.", rise=(0, .2), cap=(1, .4), stop=(2, 0)); t = max(t, s.E['stop'] + 1.8)
    t = beat(s, t, 'And then?', 'Watch, and wait', "Sensors listen, to see where it goes. | Over many years, a part of it dissolves in the water. | And very slowly, a part turns into stone.", 'B', ear=(0, 0), dis=(1, .4), stone=(2, .4)); t = max(t, s.E['stone'] + 2.0)
    close(s, t, "The ground kept oil and gas for millions of years. | It knows how to do this.", 'The ground knows<br>how to keep things')
    pops(s, 'catch well deep liq sand pore cap stop ear dis stone'); s.sound('rumble', s.E['well'], 3.0, .28); s.sound('water', s.E['pore'], 2.0, .18)


def plume():
    """Volume of the stored gas 0..1."""
    if HK(.5): return .75 * (1 - Z('rew', .45))
    if not ON('liq-1.0'): return 0.
    return mix(.0, .30, Z('liq-1.0', 3.0)) + (.35 * Z('rise-.3', 3.6) if ON('rise-.3') else 0.) + (.25 * Z('ear', 5.0) if ON('ear') else 0.)
def smk(): return 1. if HK() else 1 - (.85 * Z('catch', 1.0) if ON('catch') else 0.)


def build():
    global G, fac, wel, cas, ppl, tnk, srcs, vib
    ys = grid(YL, YH, step=.4); G = Ground(ys, W, [lambda y: -1.1 + .1 * np.sin(y * .7), lambda y: -2.5 + .14 * np.sin(y * .5 + 1), lambda y: -3.9 + .12 * np.sin(y * .6 + 2), capt, capb, resb], ['soil', 'sand2', 'lime', 'clay', 'cap', 'ss', 'base_'], ZB, surf=0., skin=.12, tops=['grass', 'pav'], topm=lambda x, y: np.where((y < -2.6) & (x > -7.6), 1, 0)); G.stones(16, lambda y, z: z < -2.4, (.10, .26), z1=-.5)
    b = B(); b.box((-3.6, -6.4, 1.3), (4.4, 4.6, 2.6), C['cream']).box((-3.6, -6.4, 2.7), (4.7, 4.9, .22), C['slate']); [b.box((-1.36, -8.0 + 1.1 * i, 1.4), (.08, .75, 1.0), M['glass']) for i in range(4)]
    for y in (-7.8, -5.6): b.cyl((-3.6, y, 2.6), (-3.6, y, 6.0), .52, C['white'], 26, .40).cyl((-3.6, y, 5.1), (-3.6, y, 5.5), .46, C['red'], 26, .44)
    fac = b.build('fac', None, .02); b = B(); [b.cyl((-2.2, y, 0), (-2.2, y, 3.0), .62, C['blue'], 26).ball((-2.2, y, 3.0), .62, C['blue'], 24, 12) for y in (-3.4,)]; b.cyl((-2.2, -3.4, 2.4), (-2.2, -1.4, 2.4), .12, C['yellow'], 12).cyl((-2.2, -1.4, 2.4), (-2.2, -1.4, .5), .12, C['yellow'], 12).cyl((-2.2, -1.4, .5), (-.2, YW, .5), .12, C['yellow'], 12); tnk = b.build('tnk')
    b = B(); b.cyl((0, 0, .0), (0, 0, 1.1), .20, C['red'], 18).cyl((0, 0, 1.1), (0, 0, 1.25), .34, C['red'], 18).box((0, 0, .55), (.2, .9, .2), C['red']).cyl((0, .48, .4), (0, .48, .7), .22, C['yellow'], 16); wel = b.build('wel'); wel.location = (-.12, YW, 0); cas = rod('cas', .11, C['rail'], 14); ppl = people(3); srcs = [B().cyl((0, 0, 0), (0, 0, .34), .17, C['red'], 16, .12).build(f'gs{i}') for i in range(6)]; G.plants('a -10.6 7.2 1.0, f -8.0 9.6 1.1, s -3.6 8.4 .8, t -5.6 5.2 .8, a -11.0 -2.0 .8')


def pose(t):
    G.cut(None, key=0); k = 1 - Z('rew', .4) if HK(.5) else (Z('well-.1', 1.6) if ON('well-.1') else 0.); bar(cas, (.05, YW, 0.), (.05, YW, mix(-.05, ZI, k)), k > .01); vis(wel, k > .3); c = 1. if HK(.5) else (Z('catch', .7) if ON('catch') else 0.); axis_(tnk, c, 2); e = 1 if ON('ear-.1') and not HK() else 0
    for i, o in enumerate(srcs): o.location = (-.5, (-2.2, -.4, 3.0, 4.6, 6.2, 7.8)[i], 0.); vis(o, e)
    put(ppl[0], -1.0, -1.8, 0, .7, 1.); put(ppl[1], -1.6, 3.4, 0, -.7, 1.); put(ppl[2], -4.6, 6.6, 0, .2, 1.)


def pshape(v):
    """Plume below the caprock: stations and lower edge."""
    hw = 5.6 * v ** .5; y = np.linspace(.6 - hw, .6 + hw, 60); u = (y - .6) / max(hw, .01); return y, capb(y) - .02 - 1.75 * v ** .45 * np.maximum(0, 1 - np.abs(u) ** 2.2) ** .9


def overlay(p):
    t = p.t; X = .08; a = smk(); v = plume(); r = np.random.default_rng(5)
    for y in (-7.8, -5.6):                                                              # smoke
        for i in range(9): u = (t * .30 + i / 9) % 1; q = p.px([(-3.6, y + .9 * u + .3 * math.sin(6 * u + i), 6.1 + 2.3 * u)])[0]; (p.dot(q, 16 + 40 * u, (.55, .57, .60), .55 * a * (1 - u) * c01(u * 6)) if q[1] > 400 else None)
    y = np.linspace(YL + .02, YH - .02, 90); w_ = (.38, .60, .88); p.poly(np.concatenate([p.S(y, capb(y) - .01, X * .3), p.S(y[::-1], resb(y[::-1]), X * .3)]), w_, .20, None, 0, 1.)
    if v > .01:
        y, lo = pshape(v); p.poly(np.concatenate([p.S(y, capb(y) - .02, X), p.S(y[::-1], lo[::-1], X)]), CO, .62, CO, 5, 1.); jt = c01(v * 12); n = 12
        f = 1. if not HK() else 0.
        if f and ON('liq-1.0') and not ON('ear'): [p.flow(p.S([YW, YW + d * .4, YW + d], [ZI, ZI + .8, float(capb(YW + d)) - .5], X), 9, .45, 8, CO, FD('liq-1.0', 'ear') * .9, ph=.21 * i) for i, d in enumerate((-2.2, -.8, .6, 2.0))]
        r = np.random.default_rng(8); yy = np.interp(r.uniform(0, 1, 90), np.linspace(0, 1, 60), y); zz = capb(yy) - .08 - r.uniform(0, 1, 90) * (capb(yy) - .08 - np.interp(yy, y, lo)); [p.dot(p.S(a_, b_, X)[0], 4.5, WH, .75) for a_, b_ in zip(yy, zz)]
    f = FD('well+.6', 'ear') if ON('well+.6') and not HK() else 0.
    if f > 0: p.flow(p.S([YW, YW], [-.2, ZI + .1], .2), 16, .35, 8, CO, f)
    p.lab('catch', (-2.0, -3.4, 3.2), (-1.0, 5.6), 'catch+.3', 'well'); f = FD('catch+.5', 'well+4.0') if ON('catch+.5') and not HK() else 0.
    if f > 0: q = p.px([(-3.6, -5.6, 5.4), (-2.6, -4.6, 5.2), (-2.2, -3.4, 4.4), (-2.2, -3.4, 3.7)]); p.curve(q, OR, 13, f * (1 - FD('well', 1e9)), 2.4)
    p.lab('well', (.1, YW, -1.6), (4.6, 2.6), 'well+.2', 'sand-1.4'); f = FD('deep', 'sand-1.4')
    if f > 0: p.arrow(p.S(-8.9, -3.2, X)[0], p.S(-8.9, -.1, X)[0], NAVY, 9, f); p.arrow(p.S(-8.9, -3.8, X)[0], p.S(-8.9, float(capb(-8.9)) - .1, X)[0], NAVY, 9, f)
    p.tg('deep', (-7.6, -3.5), 'deep', 'sand-1.4'); p.tg('liq', (1.2, -8.2) if False else (.6, -10.4), 'liq+.2', 'sand-1.2'); p.tg('sand', (-4.4, -8.7), 'sand', 'ear-.6'); p.lab('cap', (.1, -3.0, float(capb(-3.)) + .8), (-2.6, -3.6), 'cap', 'ear-.6'); p.tg('stop', (.7, float(capb(.6)) + .72), 'stop+.1', 'ear-.6'); f = FD('rise', 'ear-.6')
    if f > 0: [p.arrow(p.S(q, float(capb(q)) - 1.35, X)[0], p.S(q, float(capb(q)) - .22, X)[0], WH, 15, f) for q in (-1.4, .7, 2.8)]
    f = FD('pore-.1', 'rise-.3') if ON('pore-.1') else 0.
    if f > 0:
        c = np.array([790., 700.]); R = 205.; lens(p, float(c[0]), float(c[1]), R, f, (.42, .66, .92)); rr = np.random.default_rng(6); g = Z('pore', 2.2); cc = p.c; cc.save(); cc.new_path(); cc.arc(c[0], c[1], R - 6, 0, 6.2832); cc.clip(); s_ = 82.
        for j in range(-4, 5):
            for i in range(-4, 5):
                q = c + (i * s_ + (j % 2) * s_ / 2, j * s_ * .87); d = np.linalg.norm(q - c)
                if d > R + 40: continue
                m = q + (s_ / 2, s_ * .29); on = c01((g * 1.5 - (m[0] - c[0] + R) / (2 * R)) * 4); p.dot(m, 21, CO, f * on); p.dot(q + (0, s_ * .58), 20, CO, f * on)
        for j in range(-4, 5):
            for i in range(-4, 5):
                q = c + (i * s_ + (j % 2) * s_ / 2, j * s_ * .87) + rr.uniform(-3, 3, 2)
                if np.linalg.norm(q - c) < R + 40: p.dot(q, 34.5, (.62, .50, .28), f); p.dot(q, 31, (.90, .76, .48), f)
        cc.restore(); p.tag('pore', c + (0, R + 34), FD('pore+.1', 'rise-.3') if ON('pore+.1') else 0., T_('pore+.1'))
    f = FD('ear', 'end+.2')
    if f > 0: [p.waves((-.5, q, .25), f, BLUE, 62, .8, 2) for q in (-2.2, 3.0, 6.2)]
    p.tg('ear', (5.4, 1.9), 'ear+.2', 'end+.2'); f = FD('dis', 'end+.3')
    if f > 0 and v > 0: y, lo = pshape(v); [p.flow(p.S([q, q + .1, q - .05], [float(np.interp(q, y, lo)), float(np.interp(q, y, lo)) - .55, float(np.interp(q, y, lo)) - 1.1], X), 5, .35, 6, (.20, .50, .85), f, ph=.23 * i) for i, q in enumerate(np.linspace(-3.6, 4.8, 8))]
    p.tg('dis', (-6.6, -8.6), 'dis+.2', 'end+.2'); f = FD('stone', 'end+.4')
    if f > 0 and v > 0: rr = np.random.default_rng(9); y, lo = pshape(v); k = Z('stone', 1.6); [p.dot(p.S(q, float(np.interp(q, y, lo)) - rr.uniform(.1, 1.0), X)[0], 8, GR, f) for q in rr.uniform(-4.2, 5.4, int(1 + 26 * k))]
    p.tg('stone', (6.9, -8.7), 'stone+.3', 'end+.2')
