"""Compaction in layers: loose fill settles, a roller squeezes the air out, its push fades with depth, thin layers, six to eight passes, right water, check."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '68_roller_layers'; SEED = 68; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, XB, HL, NL = -10.2, 10.2, 12.4, -4.2, -8.2, .62, 5; LO = 1.26; Y = np.linspace(-8.6, 8.6, 70)
LABELS = dict(loose=('Loose: full of air', 'or'), sink=('It sinks later', 'red'), half=('Half a meter', 'navy'), good=('Dense', 'gr'), bad=('Still loose', 'red'), thin=('30 cm at a time', 'gr'), dry=('Too dry: stubborn', 'or'), wet=('Too wet: like jelly', 'blue'), ok=('95 %: pass', 'gr'), px=('Passes', ''), py=('Density', ''), **{f'n{k}': (str(k), 'navy') for k in range(1, 9)})


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .6, 21.4), (.2, .9, 10.8), top=[(-5, 0, 6.2)], cy=1070)
    t = hook(s, "This roller has crossed the same spot eight times. | Is the driver lost?", 'Why do rollers go<br>back and forth?')
    t = beat(s, t, 'Loose soil', 'Full of air', "Soil from a truck is loose, | and full of air. | Build on it now, and it sinks later.", 'B', loose=(0, .4), sink=(2, .3)); t = max(t, s.E['sink'] + 2.7)
    t = beat(s, t, 'The roller', 'Press the air out', "A roller presses the air out. | The grains move closer, and the soil gets firm.", roll=(0, 0)); t = max(t, s.E['roll'] + 3.6)
    t = beat(s, t, 'But', 'Only near the top', "But its push fades fast. | Half a meter down, | almost nothing arrives.", 'C', fade=(0, .2), half=(1, 0), bad=(2, .1))
    t = beat(s, t, 'So', 'Thin layers', "So a road grows in thin layers, | about thirty centimeters each. | Every one gets rolled.", 'B', thin=(0, .2)); t = max(t, s.E['thin'] + 4.6)
    t = beat(s, t, 'Again and again', 'Six to eight times', "The first passes help the most. | After six or eight, | the soil hardly gets any denser.", passes=(0, 0)); t = max(t, s.E['passes'] + 5.0)
    t = beat(s, t, 'One more thing', 'A little water', "The soil has to be a bit damp. | Too dry, and it stays stubborn. | Too wet, and it acts like jelly.", water=(0, .1), dry=(1, .1), wet=(2, .1)); t = max(t, s.E['wet'] + 1.3)
    t = beat(s, t, 'And then', 'Check it', "Someone tests every layer. | Only then comes the next one.", check=(0, .2))
    close(s, t, "Nobody sees this work. | But you feel it on every drive.", 'Layer<br>by layer')
    pops(s, 'loose half bad thin dry wet check'); s.sound('rumble', s.E['sink'], 1.4, .26); s.sound('rumble', s.E['roll'], 3.2, .22); s.sound('rumble', s.E['thin'], 4.2, .20); s.sound('rumble', s.E['passes'], 4.4, .18); s.sound('water', s.E['water'], 1.8, .18)


def ry():
    """Position of the roller drum along the picture (y) and how far it has compacted the thick heap."""
    t = NOW[0]
    if HK(): return 6.4 * math.sin(t * .8), 1
    if ON('roll', 'fade-.6'): u = c01((t - T_('roll') - .2) / 3.2); return mix(-7.2, 7.2, u), 1
    if ON('fade-.6', 'thin-.4'): return 1.5 * math.cos((t - T_('fade')) * .5), 1
    if ON('thin-.4', 'passes-.2'): u = (t - T_('thin') - .3) / .92; i = int(max(0, u)); f = c01(u - i); return (mix(-6.8, 6.8, f) if i % 2 == 0 else mix(6.8, -6.8, f)), 1
    if ON('passes-.2', 'water-.4'): u = (t - T_('passes')) / .62; i = int(max(0, u)); f = c01(u - i); f = f * f * (3 - 2 * f); return (mix(-4.8, 4.8, f) if i % 2 == 0 else mix(4.8, -4.8, f)) if i < 8 else -4.8, 1
    return -5.4 if ON('water-.4') else -7.2, 1
def nlay(): return NL if HK(.6) else 0. if HK() or not ON('thin') else min(NL, (NOW[0] - T_('thin') - .1) / .92 + .35)


def build():
    global G, thick, ly, rol, hs, ppl, tk, tr
    G = Ground(grid(YL, YH, step=.5), W, [-1.9], ['soil2', 'clay'], ZB, skin=.24, tops=['grass']); G.stones(14, None, (.12, .28), z1=-.8)
    edge = lambda h, w0: np.clip((w0 - np.abs(Y)) / .9, 0, 1) * h
    thick = Soft(layer('th', Y, 0 * Y - .01, edge(3.1, 8.6), 'fill', .02, XB)); ly = []
    for k in range(NL): w0 = 8.6 - .42 * k; yy = np.linspace(-w0, w0, 60); ly.append(Soft(layer(f'ly{k}', yy, 0 * yy + HL * k - (.01 if k == 0 else 0), HL * k + np.clip((w0 - np.abs(yy)) / .42, 0, 1) * HL, 'soil' if k % 2 else 'weath', .02 - .0 * k, XB + .3 * k)))
    rol = Roller('rol'); hs = house('hs', 2.8, 3.0, 1.8, 'cream', 'roof'); ppl = people(2); tk = Tipper('tk', C['blue'], C['blue']); G.plants('f -10.4 -8.0 1.1, a -10.0 -3.4 .8, f -11.0 2.4 1.2, b -10.2 7.2 .8, s -9.6 9.6 .8, f -11.4 9.4 1.0, s -9.4 -9.6 .7')


def pose(t):
    y0, _ = ry(); n = nlay(); on_th = not HK(.5) and not (ON('thin-.35') and not HK()); hk = HK(.6)
    k = 0 if hk else 1 - Z('thin-.6', .25) if ON('thin-.6') else 1.; vis(thick.o, k > .02 and not HK(.55)); s = 0 if HK() else Z('sink', 1.4) * (1 - Z('roll-.6', .5)); c = lambda y: (sms(y0 + .6, y0 - .6, y) if ON('roll', 'fade-.6') else 1.) if ON('roll') and not HK() else 0.
    thick.move(lambda V: np.column_stack([V[:, 0], V[:, 1], np.where(V[:, 2] > .2, V[:, 2] * k - .85 * s * np.exp(-((V[:, 1] - 2.6) / 2.0) ** 2) - .30 * np.broadcast_to(c(V[:, 1]), (len(V),)) * np.clip((8.6 - np.abs(V[:, 1])) / .9, 0, 1), V[:, 2])]))
    top = 0.
    for i, q in enumerate(ly):
        g = NL if hk else n; vis(q.o, (g > i + .02) if hk or (not HK() and ON('thin')) else False)
        if hk or n >= i + 1 or g <= i: f = lambda y: 0 * y + 1.
        else: r = c01((n - .35 - i) / .65) if n - .35 > i else 0; f = lambda y, r=r, i=i: (1 + (LO - 1) * (1 - (sms(y0 + .5, y0 - .5, y) if i % 2 == 0 else sms(y0 - .5, y0 + .5, y)))) * min(1, (n - i) / .30)
        z0 = HL * i; q.move(lambda V, f=f, z0=z0: np.column_stack([V[:, 0], V[:, 1], np.where(V[:, 2] > z0 + .02, z0 + (V[:, 2] - z0) * f(V[:, 1]), V[:, 2])]))
    top = HL * NL if hk else (3.1 - .30) if on_th and ON('roll') and not HK() else HL * min(NL, max(1, math.floor(n) + (1 if n % 1 > .35 or n % 1 == 0 else 0))) if ON('thin') and not HK() else 3.1
    if not HK() and ON('passes-.3'): top = HL * NL
    kr = 1. if HK(.5) else 0. if HK() or not ON('roll-.3') else POP('roll-.3', .4); hd = math.pi / 2; rol.pose(-3.4, y0, top + .02, hd); machine(rol.root, .86 * kr); rol.root.scale = (max(.86 * kr, .004),) * 3
    kh = 0 if HK(.6) else IO('loose+.9', 'roll-.5', .4, .3); grow(hs, kh); hs.location = (-3.4, 2.6, 3.06 - .85 * s); hs.rotation_euler.x = .10 * s
    w = 0 if HK() else IO('water-.3', 'check-.3', .4, .4); machine(tk.root, .72 * w); tk.pose(-3.4, 3.6, HL * NL + .02, math.pi / 2, 0, .01); tk.root.scale = (max(.72 * w, .004),) * 3
    c_ = 0 if HK() else IO('check-.1', 'end+6'); put(ppl[0], -1.0, 2.2, HL * NL, .3, c_); put(ppl[1], -7.0, -9.2, 0, .5, 1.)


def overlay(p):
    t = p.t; y0, _ = ry(); p.tg('loose', (-3.0, 1.5), 'loose', 'roll-.2'); p.tg('sink', (2.6, 6.9), 'sink+.2', 'roll-.5'); p.ar((2.6, 1.9), (2.6, .6), 'sink', 'roll-.5', RED, 24)
    a = FD('fade', 'thin-.7'); zt = 2.8
    if a > 0:
        g = Z('fade', 1.2); lev = [(0, .80, RED, .72), (.42, 1.10, OR, .58), (.95, 1.55, OR, .34), (1.7, 2.2, GR, .2)]
        for i in range(3):
            (d0, w0, col, al), (d1, w1, _, _) = lev[i], lev[i + 1]
            if g * 3 > i: q = min(1, g * 3 - i); d1, w1 = mix(d0, d1, q), mix(w0, w1, q); y = 1.2; p.poly(p.S([y - w0, y + w0, y + w1, y - w1], [zt - d0, zt - d0, zt - d1, zt - d1], .06), col, al, None, 0, a)
    a = FD('half', 'thin-.7'); p.arrow(p.S(-2.2, zt - .5, .1)[0], p.S(-2.2, zt, .1)[0], NAVY, 9, a, 2.2); p.arrow(p.S(-2.2, zt - .5, .1)[0], p.S(-2.2, zt - 1.0, .1)[0], NAVY, 9, a, 2.2); p.line(p.S([-3.4, 3.4], [zt - 1.0] * 2, .1), NAVY, 5, a, (18, 12)); p.tg('half', (-4.4, zt - .5), 'half', 'thin-.7'); p.tg('bad', (1.2, .55), 'bad', 'thin-.7')
    p.tg('thin', (0, -1.1), 'thin+.4', 'passes-.2'); a = FD('passes', 'water-.3')
    if a > 0:
        G_ = p.plot(330, 404, 420, 300, a, 'px', 'py'); u = c01((t - T_('passes')) / 5.0); x = np.linspace(0, u, 90); f = lambda v: .08 + .80 * (1 - np.exp(-v * 3.4)); p.line(G_(x, f(x)), GR, 10, a, None, 0); n = min(8, 1 + int(max(0, t - T_('passes')) / .62)); p.tag(f'n{n}', G_(u, f(u)) + np.array([0, -34]), a)
    a = FD('water', 'dry-.1'); r = np.random.default_rng(3); q = [p.px([(-1.9 + .8 * r.random(), 1.6 + 3.6 * r.random(), 3.4 - ((t * 1.6 + r.random()) % 1) * .5)])[0] for _ in range(26)]; [p.dot(v, 6, BLUE, a, 2) for v in q] if a > 0 else None
    p.tg('dry', (-4.4, 5.3), 'dry', 'check-.4'); p.tg('wet', (4.6, 6.4), 'wet', 'check-.4'); p.tg('ok', (2.4, 6.0), 'check+.5', 'end')
