"""How a pothole is born: a hair crack, water in the road, frost lifts, thaw leaves a gap, wheels break the lid; patch only on dry, clean edges; seal the crack in time."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['base'] = flat('c_base', '#cbb68f', .95, .16, 1.8, 0, .5, 7.); C['wetb'] = flat('c_wetb', '#8f9a92', .8, .12, 1.8)
else: from ov import *
FILE = '89_how_a_pothole_is_born'; SEED = 89; FLOOR = -.35; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -7.4, 7.4, 9.4, -4.4; HA, HB = .55, 1.55; YC = .2; RH = 1.15
def hole(y, x=0.): return np.exp(-(((np.asarray(y, float) - YC) / RH) ** 2 + ((np.asarray(x, float) + .5) / 1.25) ** 2) ** 2)
LABELS = dict(asph=('Asphalt', 'navy'), base=('Gravel', ''), crack=('A crack like a hair', 'red'), water=('Water gets in', 'blue'), ice=('Ice lifts the road', 'blue'), gap=('An empty space', 'red'), brk=('The lid breaks', 'red'), bigger=('Bigger every day', 'red'), cut=('Straight edges', 'gr'), dry=('Dry and clean', 'gr'), seal=('Seal the crack', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.6, 11.4), (.2, -.7, 6.6), top=[(-3, 0, 2.6)], cy=1050, el=27)
    t = hook(s, "Yesterday, this road was fine. | Today, there's a hole in it. | But it began months ago.", 'How is a<br>pothole born?')
    t = beat(s, t, 'It begins with', 'A crack like a hair', "Asphalt gets old and stiff. | One day, there's a crack, | as thin as a hair.", 'B', asph=(0, .1), crack=(1, .1)); t = max(t, s.E['crack'] + 1.4)
    t = beat(s, t, 'Then', 'Water gets in', "Rain runs through the crack, | into the gravel below, | and it stays there.", 'C', water=(0, 0), base=(1, .1)); t = max(t, s.E['water'] + 2.6)
    t = beat(s, t, 'At night', 'It freezes', "Frost turns the water into ice. | The ice needs more room, | so it lifts the road.", ice=(0, .4)); t = max(t, s.E['ice'] + 2.6)
    t = beat(s, t, 'In the morning', 'An empty space', "Then it melts, | and leaves an empty space behind. | The asphalt is just a lid now.", melt=(0, 0), gap=(1, .3)); t = max(t, s.E['gap'] + 1.6)
    t = beat(s, t, 'And then', 'A truck comes', "One heavy wheel is enough. | The lid breaks, | and every car makes the hole bigger.", 'B', whl=(0, -.2), brk=(1, -.2), bigger=(2, 0)); t = max(t, s.E['bigger'] + 2.2)
    t = beat(s, t, 'The repair', 'Cut it, dry it, fill it', "Just throwing asphalt in doesn't last. | You cut straight edges, | dry the hole, and pack the new layer.", 'C', cut=(1, 0), dry=(2, 0), fill=(2, 1.0)); t = max(t, s.E['fill'] + 2.2)
    close(s, t, "Or you close the crack in time. | That takes five minutes, and a little tar.", 'Close the crack,<br>save the road'); s.ev(seal=s.cut(0, .4))
    pops(s, 'asph base crack water ice gap brk bigger cut dry seal'); s.sound('rain', s.E['water'] - .3, 3.4, .24); s.sound('rumble', s.E['brk'], 1.0, .6, 5); s.sound('drill', s.E['cut'], 1.3, .22); s.sound('rumble', s.E['fill'] + .3, 1.6, .22, 3)


def st():
    """(lift by the ice, empty space, hole depth 0..1, cut 0..1, fill 0..1)."""
    if HK(.0): return 0, 0, 1., 0, 0
    if HK(.9): return 0, 0, 1 - Z('rew', .7), 0, 0
    ic = Z('ice', 2.0) * (1 - Z('melt', .9)); g = Z('melt', .9) * (0 if ON('brk') else 1); h = 0.
    if ON('brk'): h = .55 * Z('brk', .25) + .45 * Z('bigger', 2.0)
    return ic, g, h, Z('cut', 1.0) if ON('cut') else 0., Z('fill', 1.4) if ON('fill') else 0.


def build():
    global G, whl, trk, carT, bits, sq, fl_, wat, cone, ppl, plt, tr2
    ys = grid(YL, (YC - 1.35,), (YC - 1.346,), (YC + 1.346,), (YC + 1.35,), YH, step=.12); xs = np.concatenate([np.linspace(0, 2.6, 22), np.arange(3.0, W, .6), [W]]); G = Ground(ys, W, [-HA, -HB - .0], ['asph2', 'base', 'soil'], ZB, surf=0., skin=0., tops=['asph', 'line', 'base'], topm=None, xs=xs)
    G.stones(26, lambda y, z: z > -HB - .2, (.10, .26), z1=-1.8); whl = B().cyl((0, -.42, 0), (0, .42, 0), .72, M['black'], 40).cyl((0, -.46, 0), (0, .46, 0), .36, M['galv'], 26).build('whl', None, .06); trk = B().box((0, 0, 0), (5.4, 2.5, 2.1), C['blue']).build('trk', None, .08)
    r = np.random.default_rng(6); bits = [B().box((0, 0, 0), (float(r.uniform(.22, .42)), float(r.uniform(.22, .42)), .16), C['asph']).build(f'bt{i}', None, .03) for i in range(9)]; [o.__setitem__('p', tuple(r.uniform(-1, 1, 3))) for o in bits]; fl_ = slab('fl_', YC - 1.33, YC + 1.33, -HA + .0, .012, 'asph2', .012, -2.28); yw = np.linspace(YC - 1.17, YC + 1.17, 40); wat = Water('wat', yw, -.95 * hole(yw) + .004, 1.95, -.004, .02, -.22)
    ppl = people(2); cone = [B().box((0, 0, .03), (.42, .42, .06), M['black']).cyl((0, 0, .05), (0, 0, .62), .16, M['orange'], 18, .03).build(f'cn{i}') for i in range(3)]; plt = B().box((0, 0, .08), (.9, .7, .14), M['steel']).box((0, 0, .40), (.5, .45, .5), M['orange']).cyl((-.2, 0, .6), (-1.0, 0, 1.25), .035, M['dark'], 8).build('plt', None, .03); tr2 = Traffic(W, (-4.2, 3.2, 0, '#e8452f'), (4.4, -2.6, 5, '#f7f7f4', True))


def pose(t):
    ic, g, h, c, f = st(); X, Y = G.X, G.Y; hl = hole(Y, X); zz = -.95 * h * hl; up = .30 * ic * np.exp(-((Y - YC) / 1.7) ** 2 - ((X + .6) / 2.2) ** 2)
    if c > 0: m = (np.abs(Y - YC) < 1.345) & (X > -2.29); q = Z('cut+.7', .6); zz = np.where(m, np.minimum(zz, -HA * c) * (1 - q) - HA * q, zz * (1 - c))
    T = zz[0]; G.cut(T, sink=-up[0], dz=zz + up - T[None] - up[0][None], key=(round(ic, 3), round(h, 3), round(c, 2), round(Z('cut+.7', .6), 2) if c > 0 else 0), topm=lambda x, y: np.where((np.abs(np.abs(y) - 6.6) < .10), 1, np.where((hole(y, x) * h * .95 > HA - .1) | ((c > .5) & (np.abs(y - YC) < 1.3) & (x > -2.2)), 2, 0)))
    vis(fl_, f > .02); fl_.scale.z = max(.02, f); vis(wat.o, HK(.2) or (h > .9 and not ON('cut-.2'))); k = 1. if ON('whl-.6', 'cut-.6') else 0.; u = NOW[0] - T_('whl'); hit = T_('brk') - T_('whl'); x = -.5 - W + 1.2 + (W - 1.2) * c01((u + .2) / (hit + .2)); x = x if u < hit + .3 else -.5 - 0 * u; out = c01((u - hit - .5) / 1.2); x = -.5 - (W - 1.2) * (1 - c01((u + .4) / (hit + .4))) ; sg = 1 if u < hit + .45 else 0; a = min(1, max(0, (u + .5) / .4)); a *= 1 - c01((u - hit - 1.0) / .4); dn = .42 * (h if u > hit else 0) * math.exp(-max(0, u - hit - .5) * 3)
    whl.location = (x, YC, .72 - dn); whl.rotation_euler.y = x / .72; grow(whl, a); trk.location = (x - 1.2, YC + 0, 2.55 - .5 * dn); grow(trk, 0)
    uu = NOW[0] - T_('brk')
    for i, o in enumerate(bits):
        p_ = o['p']; vis(o, 0 <= uu and not ON('cut-.2')); q = min(max(uu, 0), .75); o.location = (min(-.22, -.9 + .7 * p_[0] + (1.1 * p_[0]) * q * 1.4), YC + .8 * p_[1] + 1.9 * p_[1] * q * 1.4, max(.09 if abs(.8 * p_[1] + 2.66 * p_[1] * q) > 1.0 else -.62, .1 + 2.6 * q - 4.6 * q * q)); o.rotation_euler = (p_[2] * 6 * q, p_[0] * 5 * q, p_[1] * 3)
    rp_ = ON('cut-.4'); put(ppl[0], -3.0, 3.3, 0, .5, 1.0 * (1 if rp_ else 0)); put(ppl[1], -4.2, -3.0, 0, -.4, 1.0 * (1 if rp_ else 0))
    for i, (o, (cx, cy)) in enumerate(zip(cone, ((-.5, -2.6), (-3.4, -1.4), (-.7, 3.2)))): o.location = (cx, cy, .0); grow(o, POP(f'cut-{.3 - .1 * i:.1f}') if ON('cut-.3') else 0)
    kk = IO('fill+.4', 'end-.2') if ON('fill+.3') else 0; plt.location = (-1.0 - .5 * math.sin(t * 1.6), YC + .7 * math.sin(t * 1.1), .02 + .03 * abs(math.sin(t * 30))); grow(plt, kk * .8); tr2.run(.02, .8 if not ON('cut-.4') else 0.)


def overlay(p):
    t = p.t; ic, g, h, c, f = st(); X = .08; p.tg('asph', (-4.6, -.28), 'asph', 'ice-.2'); p.tg('base', (-4.4, -1.05), 'base', 'whl-.4'); f1 = FD('crack-.1', 'brk+.05') + FD('seal-1.2', 'seal+.5') * 0
    if f1 > 0 and not HK(): u = Z('crack-.1', .8); y = YC + .035 * np.sin(np.linspace(0, 1, 12) * 17); z = np.linspace(.0, -HA, 12) + .30 * ic; n = max(2, int(12 * u)); p.line(p.S(y[:n], z[:n], X), RED, 7, f1, None, 3)
    p.lab('crack', (X, YC, -.2), (2.6, 1.7), 'crack', 'water-.3'); f1 = FD('water-.3', 'ice-.1', .3)
    if f1 > 0: p.rain(f1, (YL, YH), 6.2, 0.) if False else None; r = np.random.default_rng(2); [p.line(p.S([y, y - .06], [(5.2 * (1 - (q + t * 1.7) % 1)), (5.2 * (1 - (q + t * 1.7) % 1)) + .42], .0), BLUE, 4, .7 * f1, None, 0) for y, q in zip(r.uniform(YL, YH, 60), r.uniform(0, 1, 60))]
    wz = Z('water', 2.4) if ON('water') else 0.; w = (wz * (1 - Z('ice', 1.2)) + Z('melt', .9) * .0) if not ON('melt') else 0.
    sh_ = lambda k: np.concatenate([np.stack([YC + 1.75 * k * np.cos(v), -HA - .02 + .0 * v - .62 * k * np.sin(v)], -1) for v in [np.linspace(0, math.pi, 40)]])
    lift = lambda y: .30 * ic * np.exp(-((y - YC) / 1.7) ** 2 - .0744)
    if wz > .02 and not HK() and not ON('brk'):
        q = sh_(max(.05, wz)); top = np.linspace(q[-1, 0], q[0, 0], 30); P = np.concatenate([p.S(q[:, 0], q[:, 1], X), p.S(top, -HA + lift(top), X)]); cr = (.16, .50, .86); icec = (.86, .95, 1.); k = Z('ice', 1.2) if ON('ice') else 0.
        if not ON('melt+.5'): p.poly(P, cr, .62 * (1 - k), None, 0, 1); p.poly(P, icec, .95 * k, (.45, .70, .90), 6, k)
        if ON('water', 'ice'): p.flow(p.S([YC, YC, YC], [.5, -.2, -HA - .4], X), 6, .7, 8, BLUE, 1)
        if ON('ice', 'melt'): r = np.random.default_rng(1); [p.line(p.S([a, a + .22], [b, b + .16], X), (.45, .70, .90), 4, k, None, 0) for a, b in zip(YC + r.uniform(-1.1, 1.0, 12), -HA - r.uniform(.05, .45, 12))]
    p.tg('water', (2.9, -1.05), 'water+.5', 'ice-.1'); [p.ar((YC + d, -.95), (YC + d, -.15), 'ice+.5', 'melt', BLUE, 15, X) for d in (-.8, 0, .8)]; p.tg('ice', (0, 1.5), 'ice+.3', 'melt'); f1 = FD('melt+.4', 'brk')
    if f1 > 0: v = np.linspace(-1.55, 1.55, 40); p.poly(np.concatenate([p.S(YC + v, -HA + .0 * v, X), p.S(YC + v[::-1], -HA - .34 * np.sqrt(1 - (v[::-1] / 1.56) ** 2), X)]), (.13, .15, .19), .92, RED, 6, f1)
    p.lab('gap', (X, YC + .3, -HA - .16), (2.9, -1.9), 'gap', 'brk'); p.dust(T_('brk'), [(-.4, YC + d, .1) for d in (-.8, -.3, .3, .8)], 1.4, .6, 4, 46, (.62, .64, .66)); p.tg('brk', (.2, 2.6), 'brk', 'bigger+.3'); p.tg('bigger', (.2, 2.6), 'bigger+.35', 'cut-.7'); [p.ar((YC + sg * .5, -1.4), (YC + sg * 1.7, -1.4), 'bigger', 'cut-.7', RED, 15, X) for sg in (-1, 1)]
    f1 = FD('cut', 'fill+.6')
    if f1 > 0: [p.line(p.S([YC + sg * 1.35] * 2, [.35, -HA - .15], X), GR, 9, f1, (16, 10), 3) for sg in (-1, 1)]; p.tag('cut', p.S(YC, 2.3, X)[0], f1 * FD('cut', 'dry-.1'), T_('cut'))
    p.tg('dry', (YC, 2.3), 'dry', 'fill+1.2'); f1 = FD('seal', 1e9)
    if f1 > 0: p.tag('seal', p.S(3.4, 1.9, X)[0], f1 * FD('seal', 'seal+2.6'), T_('seal'))
