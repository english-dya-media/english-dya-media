"""Arch dam: a thin flat wall would bend and break; the curve turns the push into compression, which goes into the rock at both sides (Malpasset 1959)."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['adam'] = flat('c_adam', '#dcd9cf', .85, .06, .5)
else: from ov import *
FILE = '102_dam_that_leans_on_the_valley'; SEED = 102; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.4, 11.4, 13.0, -4.6; ZC, LV, XA, RISE, YA = 7.2, 6.2, -4.3, 2.5, 8.2
VY, VZ = [0, 1.3, 2.3, 5.2, 7.6, 8.9, 11.6], [0, 0, 1.1, 4.9, 8.0, 8.9, 9.4]
def val(y): return np.interp(np.abs(np.asarray(y, float)), VY, VZ)
LABELS = dict(thin=('Too thin', 'red'), brk=('It breaks', 'red'), arch=('Curved', 'gr'), press=('Pressed together', 'gr'), side=('Into the mountain', 'or'), rock=('Rock', 'navy'), fail=('The rock gave way', 'red'), grout=('Cracks filled', 'or'), tie=('Blocks tied back', 'gr'), lake=('Water pushes', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 2.4, 19.6, 13, 15), None, top=[(-1, -11, 9.4), (-1, 11, 9.4), (-12, -11, 9.6)], cy=1080, el=30); s.shot('C', (-4.6, 0, 4.6), 18.4, 6, 47); s.shot('D', (-3.6, 6.6, 4.6), 10.4, 13, 17)
    t = hook(s, "This dam is thin. | And behind it stands a whole lake. | It holds because of its shape.", 'A dam that leans<br>on the valley')
    t = beat(s, t, 'A flat wall', 'It would break', "A flat wall would have to be much thicker. | This one would bend, | and break in the middle.", 'B', flat=(0, -.5), thin=(0, .4), bend=(1, 0), brk=(2, 0)); t = max(t, s.E['brk'] + 1.7)
    t = beat(s, t, 'So it is curved', 'An arch, lying down', "So it's curved, against the water. | The water presses it together. | And concrete is very good at that.", 'C', arch=(0, -.1), press=(1, 0)); t = max(t, s.E['press'] + 2.6)
    t = beat(s, t, 'Where does the push go?', 'Into the mountains', "The push runs along the curve, | to the left and to the right, | into the mountains.", run=(0, .2), side=(2, 0)); t = max(t, s.E['side'] + 1.9)
    t = beat(s, t, 'So the rock', 'Has to be good', "So everything depends on the rock at the sides. | In 1959, a dam in France broke. | It wasn't the concrete. It was the rock.", 'D', rock=(0, .4), fail=(2, .3)); t = max(t, s.E['fail'] + 2.3)
    t = beat(s, t, 'That is why', 'The rock gets help', "That's why cracks in the rock are filled with cement, | and loose blocks are tied back.", grout=(0, .5), tie=(1, 0)); t = max(t, s.E['tie'] + 2.0)
    close(s, t, "The dam doesn't hold the lake. | The mountains do.", 'The dam is thin.<br>The mountains hold it.')
    pops(s, 'thin brk arch press side rock fail grout tie'); s.sound('water', .3, 3.6, .22); s.sound('rumble', s.E['bend'], 1.8, .40); s.sound('rumble', s.E['brk'], 1.4, .80); s.sound('rumble', s.E['fail'], 1.4, .60); s.sound('drill', s.E['tie'], 1.4, .24)


def curve_():                                                                         # 1 = arch, 0 = flat wall
    if HK() or not ON('flat'): return 1.
    return 1 - Z('flat', .8) if not ON('arch-.2') else Z('arch-.2', 1.2)
def bow(): return IO('bend', 'arch-.6', 1.2, .3) if ON('bend') and not HK() else 0.
def brk(): return IO('brk', 'arch-.6', .5, .3) if ON('brk') and not HK() else 0.
def wat(): return 1 - .55 * IO('brk', 'arch-.3', 1.6, .9) if ON('brk') and not HK() else 1.
def xc(y): y = np.asarray(y, float); q = 1 - (y / YA) ** 2; return XA - RISE * curve_() * q + (1.05 * bow() + .9 * brk()) * np.clip(q, 0, 1) ** 1.5


def build():
    global G, dam, lake, ppl, crk, U, K, thk
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.array([q * s for q in VY for s in (-1, 1)])])); G = Ground(ys, W, [lambda y: val(y) - 2.2 + .15 * np.sin(np.asarray(y) * .8), -3.4], ['weath', 'rock', 'slate'], ZB, surf=val, skin=.0, tops=['grass', 'rock', 'sand'], topm=lambda x, y: np.where(np.abs(y) < 1.2, 2, np.where(np.abs(y) > 7.9, 0, 1))); G.stones(30, lambda y, z: False, (.12, .32), z1=-1.0)
    n, m = 45, 9; U = np.linspace(-YA, YA, n); K = np.linspace(0, 1, m); lo = np.minimum(val(U) - .5, ZC - .2); Zm = lo[:, None] + (ZC - lo[:, None]) * K[None]; thk = .42 + .62 * (1 - Zm / ZC); global DZ; DZ = Zm
    I = np.arange(n * m).reshape(n, m); f1 = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); N_ = n * m; F = [f1, f1[:, ::-1] + N_, np.stack([I[:-1, -1], I[1:, -1], I[1:, -1] + N_, I[:-1, -1] + N_], -1), np.stack([I[1:, 0], I[:-1, 0], I[:-1, 0] + N_, I[1:, 0] + N_], -1)]; dam = Dyn('dam', shape_(), np.concatenate(F), [C['adam']], None, False)
    a, b = 30, 14; v = np.linspace(-11.3, 11.3, a); h = np.linspace(0, 1, b); I = np.arange(a * b).reshape(a, b); lake = Dyn('lake', lake_(v, h), np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), [C['water']], None, True); lake.v, lake.h = v, h
    ppl = people(3); riv = Water('riv', np.linspace(-1.25, 1.25, 8), np.full(8, -.3), 4.2, x0=-.004, amp=.02, level=.06); b = B(); b.box((-1.5, 3.5, 3.6), (1.9, 1.3, 1.3), C['cream']).box((-1.5, 3.5, 4.32), (2.1, 1.5, .16), C['roof']).box((-.54, 3.5, 3.7), (.04, .7, .5), M['glass']); b.build('ph', None, .02)
    G.plants('f -1.4 -9.9 .8, f -3.0 -10.4 .9, a -7.4 -10.0 .9, f -10.4 -9.8 1.0, f -1.6 9.8 .9, a -4.0 10.4 .8, f -7.6 10.0 1.0, f -11.0 10.4 .9')


def shape_():
    x = xc(U)[:, None]; g = np.zeros_like(DZ); d = brk(); s_ = np.sign(U)[:, None]; hole = np.clip(1 - np.abs(U)[:, None] / 2.4, 0, 1) * d; z = DZ - hole * (DZ - np.minimum(val(U)[:, None] - .5, DZ)) * .82; a = np.stack([x + thk / 2 + g, np.broadcast_to(U[:, None], DZ.shape), z], -1); b = np.stack([x - thk / 2 + g, np.broadcast_to(U[:, None], DZ.shape), z], -1); return np.concatenate([a.reshape(-1, 3), b.reshape(-1, 3)])
def lake_(v, h):
    q = np.where(np.abs(v) < YA, xc(np.clip(v, -YA, YA)) - .16, XA - .1); X = q[:, None] + (-W + .02 - q[:, None]) * h[None]; return np.stack([X, np.broadcast_to(v[:, None], X.shape), np.full(X.shape, LV * wat()) + .04 * np.sin(X * 1.7 + v[:, None] * 1.1 + NOW[0] * 1.5)], -1).reshape(-1, 3)


def pose(t):
    dam.set(shape_()); lake.set(lake_(lake.v, lake.h)); on = curve_() > .98
    for o, y, h in zip(ppl, (-3.4, .6, 4.2), (.4, -.3, .8)): put(o, float(xc(y)), y, ZC, h, .9 if on else 0.)


def overlay(p):
    t = p.t; f = FD('flat+.2', 'arch-.3') if ON('flat+.2') else 0.; f2 = FD('press', 'rock-.8'); k = curve_()
    if f > 0: [p.arrow(p.px([(float(xc(y)) - 3.4, y, LV + .1)])[0], p.px([(float(xc(y)) - .6, y, LV + .1)])[0], BLUE, 15, f * (1 - brk())) for y in (-4.4, -1.5, 1.5, 4.4)]
    p.tag('thin', p.px([(XA, -4.4, ZC + 1.2)])[0], FD('thin', 'brk'), T_('thin')); p.tag('brk', p.px([(XA + 2, 0, ZC + 1.6)])[0], FD('brk+.1', 'arch-.4'), T_('brk+.1')); f = FD('brk', 'arch-.5')
    if f > 0: z = np.linspace(ZC - .1, .4, 14); y = .25 * np.sin(z * 5) ; x = xc(y) + .7; p.dust(T_('brk'), [(-2.6, -.9 + .6 * i, 1.6) for i in range(4)], 1.6, 2.4, 3, 70, (.90, .95, 1.))
    if f2 > 0:
        [p.arrow(p.px([(float(xc(y)) - 2.9, y, LV + .1)])[0], p.px([(float(xc(y)) - .45, y, LV + .1)])[0], BLUE, 14, f2) for y in (-5.2, -2.6, 0, 2.6, 5.2)]
        if not ON('run'): [p.arrow(p.px([(float(xc(y + s_ * 1.5)) + .05, y + s_ * 1.5, ZC + .05)])[0], p.px([(float(xc(y + s_ * .15)) + .05, y + s_ * .15, ZC + .05)])[0], GR, 15, f2) for y in (-3.6, 0, 3.6) for s_ in (-1, 1)]
    p.tag('arch', p.px([(XA + 3.2, 0, 2.0)])[0], FD('arch+.8', 'press'), T_('arch+.8')); p.tag('press', p.px([(XA + 3.2, 0, 2.0)])[0], FD('press', 'run'), T_('press')); f = FD('run', 'rock-.8')
    if f > 0:
        u = Z('run', 1.5)
        for s_ in (-1, 1): y = s_ * np.linspace(.3, 1.6 + 9.0 * u, 50); x = np.where(np.abs(y) < YA, xc(np.clip(y, -YA, YA)), XA + (np.abs(y) - YA) * 2 * RISE / YA); p.curve(p.px(np.stack([x, y, np.maximum(0 * y + ZC + .06, val(y) + .1)], -1)), OR, 18, f, 2.4)
    for s_ in (-1, 1): p.tag('side', p.px([(XA + 3.4, s_ * 7.2, 9.4)])[0], FD('side', 'rock-.8') * (1 if s_ > 0 else 0), T_('side'))
    f = FD('rock', 'end+.2')
    if f > 0: q = p.px([(XA + RISE * .2, 8.0, z) for z in (7.0, 5.6)] ); [p.arrow(p.px([(XA - .7, 6.2, z)])[0], p.px([(XA + .5, 9.2, z + .1)])[0], OR, 20, f * (1 - FD('fail', 'grout-.4') * .0)) for z in (6.4,)]
    p.tg('rock', (9.6, 3.6), 'rock', 'fail+.1'); f = FD('fail', 'grout-.4'); X = .10
    if f > 0: v = np.array([[6.0, 5.2], [7.6, 3.6], [9.2, 2.6], [11.1, 2.2]]); p.line(p.S(v[:, 0], v[:, 1], X), RED, 12, f, None, 4); p.poly(p.S([6.2, 7.6, 9.2, 11.2, 11.2, 8.9, 7.6], [5.4, 3.7, 2.7, 2.3, 9.0, 8.7, 7.8], X), RED, .26, None, 0, f); p.arrow(p.S(9.2, 5.2, X)[0], p.S(7.3, 4.2, X)[0], RED, 20, f)
    p.tg('fail', (9.3, 6.7), 'fail', 'grout-.4'); f = FD('grout-.1', 'end+.3')
    if f > 0: g = Z('grout', 1.3); [p.line(p.S(np.array(v)[:, 0], np.array(v)[:, 1], X), (.22, .25, .30), 6, f, None, 0) or p.line(p.S(np.linspace(v[0][0], mix(v[0][0], v[1][0], g), 9), np.linspace(v[0][1], mix(v[0][1], v[1][1], g), 9), X), OR, 11, f, None, 0) for v in (((6.4, 5.6), (9.0, 3.2)), ((7.9, 7.4), (10.8, 4.2)), ((5.4, 3.6), (7.4, 1.2)))]
    p.tg('grout', (9.4, 3.0), 'grout+.2', 'end+.3'); f = FD('tie', 'end+.3')
    if f > 0: g = Z('tie', .9); [p.line(p.S([y, y + 3.4 * g], [float(val(y)) + .02, float(val(y)) - 1.1 * g], X), GR, 11, f, None, 4) for y in (5.9, 6.9, 7.7)]
    p.tg('tie', (9.4, 5.9), 'tie+.3', 'end+.3')
