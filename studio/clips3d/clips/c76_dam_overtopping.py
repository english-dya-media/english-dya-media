"""Overtopping of an earth dam: water speeds up on the slope, grass goes, steps form and eat their way up, breach, flood; spillway as an emergency exit; freeboard."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['topsoil'] = C['grass']
else: from ov import *
FILE = '76_dam_overtopping'; SEED = 76; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, HC, YC, YT = -10.6, 10.6, 12.4, -3.8, 4.6, 1.1, 7.6; L0, LO = 3.15, 4.86; X0, X1 = -7.7, -10.1; ZN = 3.75
def D0(y): return np.interp(np.asarray(y, float), [-12, -YT, -YC, YC, YT, 12], [0, 0, HC, HC, 0, 0])
def T_of(y, g, yh, b):
    """Surface at the cut: g grass gone, yh place of the highest step, b how far the crest is cut down."""
    y = np.asarray(y, float); T = D0(y) - .13 * g * sms(.9, 1.4, y) * (1 - sms(7.0, 7.6, y))
    for i in range(3): T = T - .66 * sms(yh + 1.75 * i, yh + 1.75 * i + .12, y) * (y < YT + .6)
    T = np.where(y > min(yh, 1.0), np.maximum(T, np.minimum(D0(y), .02)), T); return np.minimum(T, mix(HC, .55, b) - .05 * (y + YC)) if b > 0 else T
LABELS = dict(earth=('Earth or rock', 'navy'), over=('Over the top', 'red'), fast=('Faster and faster', 'or'), grass=('Grass torn off', 'red'), steps=('Steps', 'red'), eat=('Up to the top', 'red'), brk=('The dam breaks', 'red'), wave=('Flood', 'red'), spill=('Spillway', 'gr'), free=('A few meters', 'gr'), lake=('Lake', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (4.0, 2.0, 11.6), (.6, 1.2, 21.4), top=[(-6, 0, 6.8)], cy=1070); s.shot('D', (-4.4, .6, 1.4), 20.6, 41, 30); s.shot('F', (-1.5, 1.0, 3.0), 12.6, 24, 13)
    t = hook(s, "Water runs over the top of this dam. | It looks like a waterfall. | But in a few hours, | the dam could be gone.", 'What if water flows<br>over a dam?')
    t = beat(s, t, 'Most dams', 'Made of earth', "Most dams in the world | are made of earth or rock. | They hold back water very well. | But not when it runs over the top.", earth=(1, 0), over=(3, .2)); t = max(t, s.E['over'] + 1.6)
    t = beat(s, t, 'First', 'The grass goes', "The water gets faster on its way down. | First it tears off the grass, | then it digs into the soil.", 'B', fast=(0, .3), grass=(1, 0), dig=(2, 0)); t = max(t, s.E['dig'] + 1.8)
    t = beat(s, t, 'Then', 'Steps', "Steps form in the slope, | and they eat their way up to the top.", steps=(0, .1), eat=(1, -.2)); t = max(t, s.E['eat'] + 2.8)
    t = beat(s, t, 'At the top', 'It opens', "When they reach the top, | the dam breaks, | and the lake rushes out.", 'C', brk=(1, -.3), wave=(2, -.1)); t = max(t, s.E['wave'] + 2.8)
    t = beat(s, t, 'The answer', 'An emergency exit', "So every dam needs a spillway: | an emergency exit for floods.", 'D', new=(0, 0), spill=(0, 1.1)); t = max(t, s.E['spill'] + 2.6)
    t = beat(s, t, 'And', 'Room at the top', "And the top of the dam | stays a few meters above the lake.", 'F', free=(1, -.3)); t = max(t, s.E['free'] + 2.2)
    close(s, t, "An earth dam can last for centuries. | As long as the water | never runs over it.", 'Never let it run<br>over the top')
    pops(s, 'earth over fast grass steps eat spill free'); s.sound('water', .3, 5.2, .26); s.sound('water', s.E['over'], 5.5, .22); s.sound('water', s.E['grass'], 6.0, .28); s.sound('rumble', s.E['eat'], 2.4, .30, 4); s.sound('rumble', s.E['brk'], 2.6, .55, 6); s.sound('water', s.E['wave'], 3.2, .36); s.sound('water', s.E['spill'], 3.6, .20)


def st():
    """(grass gone, step place, breach, lake level, water below, spillway 0/1)."""
    if HK(.0): return .75, 9., 0., LO, .18, 0.
    if not HK() and ON('new-.15'): return 0., 9., 0., mix(3.0, 3.98, Z('new', 1.0)) - .55 * Z('free-1.6', 1.2), .12, 1.
    k = 1 - Z('rew', .8) if HK(.9) else 0.; g = max(.75 * k, Z('grass', 1.4) if ON('grass') else 0.); L = mix(L0, LO, max(k, Z('over-1.0', 1.0))); yh = 9.0 - 3.2 * Z('steps-.3', 1.1) - 4.3 * Z('eat', 2.4) if ON('steps-.3') else 9.
    b = 0.
    if ON('brk-.6'): yh -= (yh + YC) * Z('brk-.6', .6) * .999; b = Z('brk', 2.4)
    top_ = mix(HC, .55, b); L = min(L, top_ + .26 + .25 * math.sin(math.pi * c01(b))) if b > 0 else L; w = 0.
    if ON('wave-.6'): w = Z('wave-.6', 1.0) * (1 - .55 * Z('wave+1.4', 2.0))
    return g, yh, b, L, max(.16 * max(k, Z('over+.2', .8)), 1.75 * w), 0.
def surf_(y): g, yh, b, L, L2, sp = st(); return T_of(y, g, yh, b)


def build():
    global G, w1, w2, y1, y2, wl
    ys = grid(YL, (-YT,), (-YC,), (YC,), (YT,), YH, step=.16); xs = [0, .5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.6, 5.4, 6.2, 7.0, -X0 - .05, -X0 + .05, 8.4, 9.2, -X1 - .05, -X1 + .05, 10.8, 11.6, W]
    G = Ground(ys, W, [0., -1.7], ['fill', 'sand2', 'rock'], ZB, surf=D0, skin=.13, tops=['grass', 'soil2', 'pav', 'conc'], topm=lambda x, y: np.where(np.abs(y) < .85, 2, 0), xs=xs); G.stones(30, None, (.12, .34), z1=-.8); y1 = np.linspace(YL + .004, YC, 60); y2 = np.linspace(-YC, YH - .004, 60); w1 = Water('w1', y1, D0(y1), W - .02, level=L0); w2 = Water('w2', y2, D0(y2), W - .02, x0=-.016, level=.1)
    wl = []
    for i, x in enumerate((X0, X1)): o = extrude(f'wl{i}', [(-YC - .1, ZN - .2), (-YC - .1, HC + .32), (YC, HC + .32), (YT, .62), (YT + .9, .62), (YT + .9, -.1), (YT - .1, -.1)], x + .12, x - .12, 'conc'); wl.append(o)
    for q in ('f -11.6 9.7 1.1', 's -2.6 9.7 .8', 's -4.6 9.9 .7'): flora(q, 0)


def pose(t):
    g, yh, b, L, L2, sp = st(); X, Y = G.X, G.Y; T = T_of(G.y_, g, yh, b); s = sms(2.2, 4.2, -X); full = D0(Y); tot = T[None] * (1 - s) + full * s
    if sp: m = (X < X0) & (X > X1); ch = np.interp(Y, [-12, -YT, -YC, YC, YT, 12], [0, 0, ZN, ZN, .05, .05]); tot = np.where(m, np.minimum(full, np.where(Y > -YC - .2, ch, full)), full)
    ns = lambda x, y: .5 + .28 * np.sin(2.9 * x + 1.7 * y) + .24 * np.sin(1.3 * x - 3.7 * y + 1.0)
    G.cut(T, dz=tot - T[None], key=(round(g, 2), round(yh, 2), round(b, 3), sp), topm=lambda x, y: np.where((x > -3.9) & (y > .9) & (y < 7.8) & (g * 1.15 > ns(x, y) * .9 + .06), 1, np.where((b > .02) & (x > -3.8) & (np.abs(y) < 7.4), 1, np.where((sp > 0) & (x < X0) & (x > X1) & (y > -YC) & (y < 8.6), 3, np.where(np.abs(y) < .85, 2, 0)))))
    w1.level(L + .02 * math.sin(t * 2), T_of(y1, g, yh, b) - .02); w2.level(L2 - .004, T_of(y2, g, yh, b) - .02); vis(w2.o, L2 > .06); [vis(o, sp > 0) for o in wl]


def overlay(p):
    t = p.t; g, yh, b, L, L2, sp = st(); X = .12; q = np.linspace(-.9, YT + .5, 70); z = np.maximum(T_of(q, g, yh, b), L2); a = 0.
    if L > mix(HC, .55, b) + .05 and not sp: a = min(1, (L - mix(HC, .55, b)) / .2); th = .26 * (1 - .45 * sms(1, 6, q)) + .05 * np.sin(q * 5 - t * 14); p.poly(np.concatenate([p.S(q, z, X), p.S(q[::-1], (z + th)[::-1], X)]), (.25, .56, .88), .85 * a, None, 0, a); p.flow(p.S(q, z + .15, X + .02), 20, .85, 8, WH, a); p.line(p.S(q, z + th, X), WH, 5, .9 * a, None, 0)
    p.tg('lake', (-8.4, 2.0), .6, 'rew'); p.lab('earth', (.1, -.4, 2.0), (4.6, 6.2), 'earth', 'over-.3'); p.tg('over', (2.0, 6.6), 'over', 'fast-.8'); p.tg('fast', (6.4, 5.0), 'fast', 'grass-.1'); [p.ar((y0, D0(y0) + 1.0), (y0 + d, float(D0(y0 + d)) + 1.0), f'fast+{.2 * i:.1f}', 'grass', OR, 15, X) for i, (y0, d) in enumerate(((1.5, 1.0), (3.0, 1.6), (5.1, 2.4)))]
    p.tg('grass', (5.6, 4.6), 'grass+.2', 'steps-.3'); p.tg('steps', (7.4, 3.4), 'steps', 'eat+.2')
    if ON('eat', 'brk-.4'): p.ar((yh + 2.8, float(D0(yh + 2.8)) + 1.3), (yh + .6, float(D0(min(yh + .6, 7.6))) + 1.5), 'eat', 'brk-.4', RED, 20, X)
    p.tg('eat', (5.4, 5.6), 'eat+.5', 'brk-.4'); p.tg('brk', (0, 6.8), 'brk+.1', 'new-.3'); p.tg('wave', (7.4, 3.6), 'wave+.2', 'new-.3'); [p.ar((y, 1.6 + .5 * (y < 0)), (y + 2.4, 1.6), 'wave', 'new-.4', WH, 20, X) for y in (-5.0, -1.0, 3.2)]
    f = FD('new+.5', 'end+9')
    if f > 0 and sp:
        xs_ = (X0 - .15, X1 + .15); yy = np.linspace(-YC, YT + .9, 26); zz = np.interp(yy, [-YC, YC, YT, 12], [ZN, ZN, .05, .05]) + .12; f2 = f * (1 - .85 * Z('free-1.6', 1.2)); p.poly(np.concatenate([p.S(yy, zz, xs_[0]), p.S(yy[::-1], zz[::-1], xs_[1])]), (.25, .56, .88), .9 * f2, None, 0, f2); [p.flow(p.S(yy, zz + .05, x), 14, .8, 7, WH, f2, ph=i * .37) for i, x in enumerate((-8.2, -8.9, -9.6))]
    p.lab('spill', (-8.9, 4.2, 2.1), (3.4, 7.0), 'spill', 'free-1.4'); f = FD('free', 'end+.3')
    if f > 0: p.line(p.S([-3.2, -.9], [HC, HC], X), GR, 7, f, (12, 10), 0); p.arrow(p.S(-2.6, L + .1, X)[0], p.S(-2.6, HC - .05, X)[0], GR, 13, f)
    p.tg('free', (-5.2, 5.7), 'free+.2', 'end+.3')
