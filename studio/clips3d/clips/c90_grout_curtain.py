"""Grout curtain: cracked rock under a dam, water under pressure, holes from the gallery, cement into the cracks, split spacing, drains behind."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['grt'] = flat('c_grt', '#f0862a', .7, .08, 1.5); C['cdam'] = flat('c_cdam', '#c9c7bd', .85, .10, .5)
else: from ov import *
FILE = '90_grout_curtain'; SEED = 90; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.2, 10.4, 12.4, -9.6; YU, YT, ZF, ZC, LV, YG, ZG = -2.6, 4.2, -.8, 7.2, 6.2, -.55, -7.2; G0, G1, H0, H1 = -1.7, .5, -.0, 2.2
def yd(z): return YT - (z - ZF) * .74
LABELS = dict(lake=('Lake', 'blue'), rock=('Rock with cracks', ''), under=('Water under the dam', 'blue'), up=('It pushes up', 'red'), gal=('A tunnel in the dam', 'navy'), cem=('Liquid cement', 'or'), curt=('The curtain', 'or'), drain=('Drains', 'gr'), first=('First: takes a lot', 'or'), second=('Then: takes less', 'gr'), seen=('Seen from the lake', 'a'))


def cracks():
    r = np.random.default_rng(11); out = []
    for z0 in np.arange(-9.0, -.6, 1.15): y = np.arange(YL, YH + .05, .1); out.append((y, z0 + .10 * (y - 1) * .8 + .16 * np.sin(y * .9 + z0 * 3) + .05 * np.sin(y * 3.7 + z0)))
    for k in range(17): a = YL + .8 + (YH - YL - 1.6) * k / 16 + r.uniform(-.3, .3); z1 = r.uniform(-4.5, -.9); L = r.uniform(2.2, 4.6); z = np.arange(z1 - L, z1, .1); out.append((a + .32 * (z - z1) + .07 * np.sin(z * 4 + k), z))
    return out


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.4, -1.0, 15.8), (-.3, -2.9, 9.6), top=[(-3, 0, 8.4)], cy=1080)
    t = hook(s, "This dam stands on solid rock. | Or so it seems. | Look closer, and the rock is full of cracks.", 'The invisible wall<br>under a dam')
    t = beat(s, t, 'The problem', 'Water finds the cracks', "The lake pushes water into every crack. | It creeps under the dam, | and it presses up from below.", 'B', lake=(0, 0), rock=(0, .3), under=(1, 0), up=(2, 0)); t = max(t, s.E['up'] + 1.7)
    t = beat(s, t, 'Step 1', 'Drill deep holes', "So the crew works from a small tunnel inside the dam. | They drill a row of deep holes, | right into the cracked rock.", 'C', gal=(0, .5), drill=(1, 0)); t = max(t, s.E['drill'] + 3.0)
    t = beat(s, t, 'Step 2', 'Pump in liquid cement', "Then they pump in liquid cement. | It runs into the cracks, | and gets hard there.", cem=(0, .4)); t = max(t, s.E['cem'] + 3.6)
    t = beat(s, t, 'Step 3', 'And then in between', "First, every second hole. | Then the ones in between. | Each time, the rock takes less.", first=(0, 0), second=(1, 0)); t = max(t, s.E['second'] + 2.6)
    t = beat(s, t, 'Step 4', 'A row of drains', "A little water always gets through. | So a second row of holes lets it out, | before it can push the dam up.", little=(0, 0), drain=(1, 0)); t = max(t, s.E['drain'] + 2.6)
    close(s, t, "You will never see this wall. | But without it, the lake would slowly sneak away.", 'You never see it.<br>The lake feels it.')
    pops(s, 'lake rock under up gal cem first second drain'); s.sound('water', s.E['under'], 2.6, .22); s.sound('drill', s.E['drill'], 2.6, .32); s.sound('water', s.E['cem'], 2.2, .20); s.sound('drill', s.E['drain'], 1.0, .24)


def dr(e, d, a=.6): return 1. if HK(.0) else (1 - Z('rew', a) if HK(1.) else (Z(e, d) if ON(e) else 0.))


def build():
    global G, wat, riv, hole, gr_, dn, rig, ppl, hm, van
    ys = grid(YL, (YU,), (YT,), YH, step=.45); surf = np.where((ys > YU) & (ys < YT), ZF, 0.) + np.where(ys > YT + .4, .5 * sms(YT + 2, YH, ys), 0); G = Ground(ys, W, [lambda y: wave(-8.6, .1)(y)], ['rock', 'rock2' if 'rock2' in C else 'slate'], ZB, surf=lambda y: np.interp(y, ys, surf), skin=.0, tops=['rock', 'grass'], topm=lambda x, y: np.where(y > YT + .2, 1, 0)); G.stones(16, lambda y, z: False, (.10, .24))
    wat = Water('wat', np.linspace(YL + .004, YU, 26), np.zeros(26), W - .02, level=LV); a = yd(H0); b_ = yd(H1); P = [[(YU, ZF), (YT, ZF), (a, H0), (YU, H0)], [(YU, H0), (G0, H0), (G0, H1), (YU, H1)], [(G1, H0), (a, H0), (b_, H1), (G1, H1)], [(YU, H1), (b_, H1), (YU + 1.5, 5.4 + (yd(5.4) - YU - 1.5) / .74 * 0), (YU + 1.5, ZC), (YU, ZC)]]
    P[3][2] = (yd(5.2), 5.2); P[3].insert(3, (YU + 1.5, 6.2)); [extrude(f'dm{i}', q, .02, -W + .02, 'cdam') for i, q in enumerate(P)]; slab('gb', G0, G1, H0, H1, 'conc2', -3.6, -3.7); b = B(); [b.box((-W / 2 + .02, YU + 1.42, ZC + .30 + .30 * k), (W - .2, .05, .05), C['white']) for k in (0, 1)]; [b.box((-.4 - 1.5 * k, YU + 1.42, ZC + .3), (.06, .06, .62), C['white']) for k in range(8)]; b.build('rail')
    hole = rod('hole', .075, M['steel'], 12); gr_ = rod('gr_', .11, C['grt'], 14); dn = rod('dn', .075, C['white'], 12); b = B(); b.box((0, 0, .22), (.9, .8, .36), C['yellow']).box((-.1, 0, 1.15), (.16, .20, 1.7), M['dark']).box((.02, 0, 1.2), (.18, .30, .34), C['red']); rig = b.build('rigs', None, .03); ppl = people(3); van = toycar('van', '#f7f7f4', True); G.plants('f -2.2 8.8 1.0, a -7.5 7.6 1.1, f -9.6 9.4 1.2, s -1.0 6.8 .9, t -5.0 9.6 1.0')
    lamp = B().box((-1.2, (G0 + G1) / 2, H1 - .06), (.9, .5, .06), C['white']).build('lamp')


def pose(t):
    wat.level(LV + .02 * math.sin(t * 2)); u = dr('drill', 2.6); g = dr('cem', 1.0); d = dr('drain', 1.1); bar(hole, (.05, YG, H0 + .02), (.05, YG, H0 + .02 + (ZG - H0) * max(u, .001)), u > .01 and g < .98); bar(gr_, (.05, YG, ZG), (.05, YG, ZG + (H0 - ZG) * max(g, .001)), g > .01)
    bar(dn, (.05, .15, H0 + .02), (.05, mix(.15, 1.75, max(d, .001)), mix(H0, -5.4, max(d, .001))), d > .01); k = 1. if HK() or ON('gal-.4') else 0.; put(rig, -.55, YG - .02 + (.0 if not ON('drain-.3') else .62), H0, 0, .92 * k); put(ppl[0], -1.0, -1.25, H0, 1.3, 1.0); put(ppl[1], -2.8, -.1, H0, -.8, 1.0); put(ppl[2], -2.2, YU + .75, ZC, .3, 1.0); van.location = (-7.5, YU + .75, ZC); van.rotation_euler.z = 0; grow(van, .55)


CR = None
def overlay(p):
    global CR
    t = p.t; X = .06; CR = CR or cracks(); base = lambda y: np.where((y > YU) & (y < YT), ZF - .05, -.05); f0 = 1. if HK() else 1.
    g = dr('cem', 3.2); g2 = dr('first', .5) if not HK() else g
    for y, z in CR:
        m = (z < base(y)) & (z > ZB + .1); y1, z1 = y[m], z[m]
        if len(y1) > 2: p.line(p.S(y1, z1, X), (.20, .24, .30), 4.5, .60, None, 0)
        q = m & (np.abs(y - YG) < 1.35 * g * (.75 + .25 * np.sin(z * 5 + y * 2))) & (z > ZG - .1)
        if g > .02 and q.sum() > 1: p.line(p.S(y[q], z[q], X), OR, 11, 1., None, 0)
    p.tg('lake', (-7.6, 3.4), 'lake', 'gal-.6'); p.tg('rock', (7.0, -5.6), 'rock', 'gal-.6'); f = 1. if HK() else 0.; e = FD('under-.1', 'gal-.4')
    if g > .9 or (HK() and not ON('rew')): p.poly(p.S([YG - 1.4, YG + 1.4, YG + 1.4, YG - 1.4], [ZF, ZF, ZG, ZG], X), OR, .15, OR, 5, .8 if not HK(.0) else 1 - Z('rew', .5), (16, 12))
    way = lambda k: rugy([(-5.6 - 1.2 * k, 0), (-4.2 - .9 * k, -1.5 - 1.2 * k), (-1.0, -2.3 - 1.75 * k), (2.6, -2.1 - 1.7 * k), (5.6 + .9 * k, -.1)])
    if e > 0: [p.flow(p.S(*way(k), X), 15, .16, 8, BLUE, e, ph=.3 * k) for k in range(3)]
    p.tg('under', (.8, -6.9), 'under', 'gal-.5'); [p.ar((y, -2.4), (y, -1.0), 'up', 'gal-.4', RED, 17, X) for y in (-1.6, 0., 1.6, 3.2)]; p.tg('up', (1.2, .1), 'up', 'gal-.5'); p.lab('gal', (.1, G0 + .3, 1.5), (-3.7, .9), 'gal', 'cem-.4'); p.tg('cem', (2.9, -4.2), 'cem', 'first-.4')
    f = FD('first-.2', 'little-.3')
    if f > 0:
        x0, y0, w, h = 566, 960, 470, 470; p.card(x0, y0, w, h, f); p.tag('seen', (x0 + w / 2, y0 + 40), f)
        p.poly([(x0 + 24, y0 + 78), (x0 + w - 24, y0 + 78), (x0 + w - 24, y0 + h - 92), (x0 + 24, y0 + h - 92)], (.62, .66, .71), .95, None, 0, f)
        for i in range(5):
            x = x0 + 67 + 84 * i; pr = i % 2 == 0; a = Z(f'first+{.2 * (i // 2):.1f}', .4) if pr else (Z(f'second+{.25 * (i // 2):.2f}', .4) if ON('second') else 0.); k = Z(f'first+{.3 + .2 * (i // 2):.1f}', 1.2) if pr else (Z(f'second+{.3 + .25 * (i // 2):.2f}', 1.0) if ON('second') else 0.); r = np.random.default_rng(i)
            if k > 0: v = np.linspace(0, 2 * math.pi, 40); R = (46 if pr else 24) * k; yy = y0 + 78 + 150; p.poly(np.stack([x + R * np.cos(v) * (1 + .12 * np.sin(5 * v + i)), yy + 130 * min(1, k * 1.2) * np.sin(v)], -1), OR, .85, None, 0, f)
            if a > 0: p.line([(x, y0 + 78), (x, y0 + 78 + 292 * a)], NAVY, 7, f, None, 2)
        p.tag('first', (x0 + w / 2, y0 + h - 44), f * FD('first', 'second-.1'), T_('first')); p.tag('second', (x0 + w / 2, y0 + h - 44), f * FD('second', 1e9), T_('second'))
    f = FD('little', 'end+.6')
    if f > 0: q = rugy([(-5.4, 0), (-4.4, -3.4), (-1.9, -7.9), (.6, -7.6), (1.7, -5.3)]); p.flow(p.S(*q, X), 13, .16, 8, BLUE, f)
    f = FD('drain+.6', 'end+.6')
    if f > 0: p.flow(p.S([1.75, .15], [-5.4, .1], X), 8, .5, 7, BLUE, f)
    p.lab('drain', (X, 1.2, -3.6), (4.2, -4.4), 'drain+.3', 'end+.4'); p.tg('curt', (-4.3, -5.0), 'little', 'end+.4')


def rugy(P):
    from scipy.interpolate import PchipInterpolator as PC
    P = np.array(P, float); u = np.arange(len(P)); v = np.linspace(0, len(P) - 1, 60); return PC(u, P[:, 0])(v), PC(u, P[:, 1])(v)
