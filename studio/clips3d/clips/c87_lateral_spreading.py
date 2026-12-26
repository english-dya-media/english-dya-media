"""Lateral spreading: a loose wet sand layer turns liquid in a quake, the crust on it breaks into blocks and drifts to the river; pipes and bridge piles; densify the sand, stone columns, wall at the bank."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['liq'] = flat('c_liq', '#5f8fb0', .55, .10, .6)
else: from ov import *
FILE = '87_lateral_spreading'; SEED = 87; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.4, 11.0, 12.4, -8.2; YR, YB2, ZR, ZW = 3.4, 6.4, -4.2, -1.5; Z1, Z2 = -2.0, -5.2
def bank(y): return np.interp(np.asarray(y, float), [-20, YR, YB2, 20], [0, 0, ZR, ZR - .1])
CK = [-7.6, -4.2, -1.0, 1.6]; DV = [0, .35, .95, 1.75, 2.75]                                                  # cracks and how far each block drifts
LABELS = dict(crust=('Dry crust', ''), sand=('Loose wet sand', 'blue'), quake=('Earthquake', 'red'), liq=('Like a liquid', 'red'), move=('To the river', 'red'), crack=('Cracks', 'red'), flat=('Almost flat', 'or'), pipe=('Pipes tear', 'red'), pack=('Packed sand', 'gr'), col=('Stone columns', 'gr'), stay=('It stays', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.6, -1.9, 21.0), (1.2, -1.8, 13.0), top=[(-7, -8, 4.4)], cy=1080)
    t = hook(s, "An earthquake is over in one minute. | And the riverbank has walked away. | How?", 'When the riverbank<br>walks away')
    t = beat(s, t, 'Below the grass', 'Loose, wet sand', "The top looks firm. | But below it, there's loose sand, | full of water.", 'B', crust=(0, .1), sand=(1, 0)); t = max(t, s.E['sand'] + 1.5)
    t = beat(s, t, 'It shakes', 'Sand becomes liquid', "The shaking packs the grains, | the water can't get out in time, | and the sand turns into a thick liquid.", quake=(0, 0), liq=(2, 0)); t = max(t, s.E['liq'] + 1.6)
    t = beat(s, t, 'Then', 'It drifts away', "Now the dry crust swims on it. | It breaks into blocks, | and slides toward the river.", crack=(1, -.2), move=(2, -.2)); t = max(t, s.E['move'] + 2.4)
    t = beat(s, t, 'The nasty part', 'No hill needed', "And it doesn't need a hill. | One or two degrees are enough.", 'C', flat=(0, .3)); t = max(t, s.E['flat'] + 2.0)
    t = beat(s, t, 'What it breaks', 'Everything that crosses it', "Roads open up, pipes tear, | and houses get pulled apart.", 'B', pipe=(0, .6)); t = max(t, s.E['pipe'] + 1.9)
    t = beat(s, t, 'What helps', 'Make the sand dense', "So you pack the sand before you build, | or put in columns of stone, | where the water can escape.", new=(0, 0), pack=(0, .5), col=(1, 0)); t = max(t, s.E['col'] + 2.2)
    t = beat(s, t, 'Next time', 'It stays', "Then the next earthquake | shakes the bank, but doesn't move it.", again=(0, 0), stay=(1, .2)); t = max(t, s.E['stay'] + 1.4)
    close(s, t, "Flat ground isn't always safe ground. | Ask what's below the grass.", 'Flat is not<br>the same as safe')
    pops(s, 'crust sand quake liq crack move flat pipe pack col stay'); s.sound('rumble', s.E['quake'], 5.5, .62, 5); s.sound('rumble', s.E['again'], 2.6, .5, 5); s.sound('drill', s.E['pack'], 1.4, .18); s.sound('rumble', .4, 2.6, .40, 4); s.sound('water', s.E['move'], 2.0, .20)


def K():
    """How far the blocks have drifted 0..1."""
    if HK(.0): return 1.
    if HK(.8): return 1 - Z('rew', .8)
    return Z('move-.4', 2.6) if ON('move-.4', 'new-.1') else 0.
def shk():
    """Side shake of the ground."""
    a = 0.
    for e, d in (('quake', 5.0), ('again', 2.8)):
        u = NOW[0] - T_(e)
        if 0 < u < d: a = min(1, u / .3) * min(1, (d - u) / .8)
    if 0 < NOW[0] < 2.4 and HK(.0): a = .7 * min(1, (2.4 - NOW[0]) / .8)
    return .07 * a * math.sin(NOW[0] * 21)
def lq(): return 1. if HK(.4) else (Z('liq-.6', 1.0) * (1 - Z('new-.1', .3)) if ON('liq-.6', 'new+.3') else 0.)
def drift(y, k):
    """New place of every surface point (blocks move as a whole)."""
    i = np.searchsorted(CK, y); return y + k * np.array(DV)[i]


def build():
    global G, wt, wy, ho, hs2, trs, col, rd, lamps, pipes, br_, ppl, L1, blk
    ys = grid(YL, *[(c,) for c in CK], (YR,), (YB2,), YH, step=.24); G = Ground(ys, W, [Z1, lambda y: wave(Z2, .15)(y)], ['soil', 'sand', 'clay'], ZB, surf=bank, tops=['grass', 'sand2'], topm=lambda x, y: np.where(y > YR + 1.0, 1, 0)); G.stones(26, lambda y, z: z > Z2 + .2, (.12, .32)); wy = np.linspace(YR - 3.4, YH - .004, 60); wt = Water('wt', wy, bank(wy), W - .02, level=ZW)
    ho = house('ho', 3.4, 3.2, 2.1, 'cream', 'roof'); hs2 = house('hs2', 3.0, 2.8, 1.9, 'terra', 'slate'); rd = [slab(f'rd{i}', a + .01, b - .01, .0, .12, 'asph', -7.4, -9.4, 'c') for i, (a, b) in enumerate(zip([YL] + CK, CK + [YR - .3]))]; [home(o) for o in rd]
    pipes = [B().cyl((0, a - (a + b) / 2, 0), (0, b - (a + b) / 2, 0), .24, C['blue'], 20).build(f'pi{i}') for i, (a, b) in enumerate(zip([YL + .05] + CK, CK + [YR + .5]))]; [setattr(o, 'location', (.0, (a + b) / 2, -1.25)) or home(o) for o, a, b in zip(pipes, [YL + .05] + CK, CK + [YR + .5])]
    col = [halfcyl(f'co{i}', .42, 'gravel', 20) for i in range(5)]; ppl = people(2); trs = [plant(*q) for q in (('f', -2.4, -9.6, 0, .9), ('t', -10.6, -9.2, 0, .8), ('s', -1.4, -5.4, 0, .7), ('a', -10.8, -.2, 0, .6), ('s', -4.0, 2.6, 0, .8))]; blk = [0, 0, 1, 3, 4]


def pose(t):
    k = K(); y = G.y_; q = shk(); l = lq(); base = bank(y); i = np.searchsorted(CK, y); T = base.copy()
    if k > 0:                                                                            # inverse map: which old point is now at y; gaps open between the blocks
        e = np.array([YL - 1] + CK + [YR]); lo = e[:-1] + k * np.array(DV); hi = e[1:] + k * np.array(DV); T = np.full(len(y), -1.65)
        for a, b, d in zip(lo, hi, DV): m = (y >= a - 1e-6) & (y <= b + 1e-6); T[m] = np.minimum(0, 0) - .10 * k * (np.array(DV).tolist().index(d))
        m = y > hi[-1]; y1 = hi[-1]; zt = -.10 * k * 4; T[m] = np.minimum(zt, np.interp(y[m], [y1, max(YB2 + .5 * k, y1 + 1.6), 20], [zt, ZR + .55 * k, ZR - .1]))
    sk = .5 * k * sms(-6, 2, y) * (y < YR + 3); G.o.location.y = q; G.cut(T, sink=0., key=round(k, 3)); wt.o.location.y = q; wt.level(ZW + .02 * math.sin(t * 2), np.interp(wy, y, T))
    dy = lambda j: k * DV[j]; dz = lambda j: -.10 * k * j; put(ho, -4.0, -6.0 + dy(1) + q, dz(1) + .02, 0, 1.); ho.rotation_euler.x = .03 * k; put(hs2, -3.6, .3 + dy(3) + q, dz(3) + .02, 0, 1.); hs2.rotation_euler.x = -.09 * k
    for j, o in enumerate(rd): o.location.y = o['y0'] + dy(j) + q; o.location.z = o['z0'] + dz(j)
    for j, o in enumerate(pipes): vis(o, True); o.location.y = o['y0'] + dy(j) + q; o.location.z = o['z0'] + dz(j)
    for o, j, y0 in zip(trs, blk, (-9.6, -9.2, -5.4, -.2, 2.6)): j = int(np.searchsorted(CK, y0)); o.location.y = y0 + dy(j) + q; o.location.z = dz(j)
    for j, o in enumerate(col): zspan(o, Z2 - .1, Z2 - .1 + max(.01, (abs(Z2) - .1) * Z(f'col-.2+{0}'.replace('+0', ''), 1.2)), ON('col-.2')); o.location.y = -9.0 + 2.9 * j + q; o.location.x = .012
    put(ppl[0], -1.4, -3.0 + dy(2) + q, dz(2), .4, 1.05); put(ppl[1], -9.9, 1.9 + dy(4) + q, dz(4), -.6, 1.05)


def overlay(p):
    t = p.t; k = K(); X = .08; q = shk(); l = lq(); ps = 1.0 if ON('pack+.6') else 0.
    if l > .01:
        v = np.linspace(YL + .05, YH - .05, 80); up = np.minimum(np.full(80, Z1), bank(v - .9 * k) - .15 - .1 * k); lo = np.full(80, Z2); a = l * (.42 + .06 * math.sin(t * 5)); p.poly(np.concatenate([p.S(v + q, np.maximum(up, lo + .05), X), p.S(v[::-1] + q, lo[::-1], X)]), (.16, .47, .75), a, None, 0, 1)
        for i in range(6): z0 = -2.6 - .48 * i; ye = float(np.interp(z0 + .45, [ZR, 0], [YB2, YR])) + .9 * k - .2; u = np.linspace(YL + .3, min(ye, YH - .3), 60); p.line(p.S(u + q, z0 + .13 * np.sin(u * 1.4 + t * 2.2 + i * 1.3), X), WH, 4, .55 * l, None, 0)
    p.tg('crust', (-7.6, -.95), 'crust', 'crack-.4'); p.tg('sand', (-6.4, -3.6), 'sand', 'liq-.2'); p.tg('quake', (-2.6, 6.2), 'quake+.1', 'liq+.8'); f = FD('quake', 'liq+.6') + FD('again+.2', 'stay+1.6')
    if f > 0: b_ = .5 * math.sin(t * 21); [p.arrow(p.S(y - .9 + b_, -6.8, X)[0], p.S(y + .9 + b_, -6.8, X)[0], RED, 13, f) for y in (-7.5, 0, 7.5)]; [p.arrow(p.S(y + .9 + b_, -7.4, X)[0], p.S(y - .9 + b_, -7.4, X)[0], RED, 13, f) for y in (-7.5, 0, 7.5)]
    p.tg('liq', (-3.4, -3.6), 'liq', 'crack+.3')
    f = FD('crack', 'move+.2')
    if f > 0: [p.line(p.S([c, c + .12, c - .08, c + .06], [0, -.6, -1.2, Z1], X), RED, 9, f) for c in CK]; p.tag('crack', p.S(-4.2, 1.2, X)[0], f, T_('crack'))
    [p.ar((c, -.95), (c + 1.7, -.95), f'move+{.12 * i:.2f}', 'flat-.4', RED, 17, X) for i, c in enumerate((-5.6, -1.8, 2.6))]; p.tg('move', (5.4, 3.4), 'move+.2', 'flat-.4')
    f = FD('flat-.2', 'pipe-.8')
    if f > 0: p.line(p.S([-3.6, 5.6], [3.7, 3.7 - .28], X), OR, 8, f, None, 4); p.line(p.S([-3.6, 5.6], [3.7, 3.7], X), NAVY, 4, f, (14, 10), 3); p.tag('flat', p.S(3.0, 4.5, X)[0], f, T_('flat'))
    f = FD('pipe', 'new-.2')
    if f > 0: [p.ring((X, c + .5 * (DV[i] + DV[i + 1]), -1.3), f, 40, RED, 8) for i, c in enumerate(CK) if i > 0]; p.tag('pipe', p.S(-2.2, -3.4, X)[0], f, T_('pipe'))
    f = FD('pack', 'end+.2')
    if f > 0:
        u = Z('pack', 1.0); r = np.random.default_rng(4); Y = r.uniform(YL + .3, 3.4, 150); Zz = r.uniform(Z2 + .2, Z1 - .2, 150); P = p.S(Y, Zz, X); [p.dot(P[i], 5.2, (.66, .48, .20), f * u * .8, 0) for i in range(150)]; p.tg('pack', (-6.6, -3.6), 'pack+.3', 'col+.1')
    p.tg('col', (-3.2, -6.0), 'col+.4', 'stay-.4'); f = FD('again+.2', 'stay+2.0')
    if f > 0: [p.flow(p.S([y, y], [Z2 + .3, -.1], X), 5, .5, 8, BLUE, f, ph=i * .3) for i, y in enumerate(-9.0 + 2.9 * np.arange(5))]
    p.ok((5.0, 2.2), 'stay+.2', 'end+.2', True, 38); p.tg('stay', (5.0, 3.6), 'stay', 'end+.2')
