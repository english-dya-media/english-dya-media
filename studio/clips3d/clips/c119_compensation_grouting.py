"""Compensation grouting: a tunnel below houses, settlement bowl, shaft with horizontal sleeve pipes, grouting at the same time as the tunnel, sensors on the houses."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '119_lifting_a_street_while_you_dig'; SEED = 119; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -10.2; RT, ZT, ZP = 2.05, -7.0, -3.35; S0, S1, SD, XD = -9.8, -7.6, -4.4, -3.6; VAL = np.linspace(-5.4, 6.0, 9); HA, HB = -3.3, 3.5
LABELS = dict(sink=('The street sinks', 'red'), shaft=('A shaft', 'navy'), pipes=('Long thin pipes', 'navy'), valve=('Small valves', 'or'), grout=('Grout pushes it back up', 'or'), tun=('The tunnel', 'navy'), sens=('Measured day and night', 'gr'), drop=('3 mm too low', 'red'), fix=('Grout goes here', 'or'), good=('Level again', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 21.4), (1.9, -2.4, 14.6), top=[(-4, -3, 4.6)], cy=1080)
    t = hook(s, "A tunnel is being dug right below this street. | The ground should sink. | But the houses stay level. How?", 'Lifting a street<br>while you dig')
    t = beat(s, t, 'The problem', 'Digging lets it sink', "When you dig a tunnel, | the ground around it moves in a little. | And the street above sinks into a shallow bowl.", 'B', dig=(0, 0), sink=(1, .5)); t = max(t, s.E['sink'] + 3.0)
    t = beat(s, t, 'Before the tunnel', 'A shaft and long pipes', "So first, a shaft is dug beside the houses. | From there, long thin pipes go out below them, | with small valves all along.", shaft=(0, .2), pipes=(1, 0), valve=(2, 0)); t = max(t, s.E['valve'] + 1.6)
    t = beat(s, t, 'While digging', 'Push back', "Now the tunnel comes. | And at the same time, grout is pressed in, | exactly where the ground wants to sink.", tbm=(0, 0), grout=(1, 0)); t = max(t, s.E['grout'] + 3.6)
    t = beat(s, t, 'But how much?', 'Eyes on every house', "Sensors measure every millimeter, day and night. | If one corner drops, | that's where the next grout goes.", 'C', sens=(0, .3), drop=(1, -.1), fix=(2, 0)); t = max(t, s.E['fix'] + 2.6)
    close(s, t, "The tunnel takes a little, the grout gives it back. | And upstairs, nobody notices.", 'Take below,<br>give back above')
    pops(s, 'sink shaft pipes valve grout sens drop fix'); s.sound('rumble', s.E['dig'], 3.4, .36); s.sound('drill', s.E['pipes'], 2.0, .26); s.sound('rumble', s.E['tbm'], 3.6, .36); s.sound('water', s.E['grout'], 2.6, .22)


def tun():
    """(size of the opening 0..1, x of the cutter head or None)."""
    if HK(.5): return 1 - Z('rew+.05', .4), None
    for a, b in (('tbm', None), ('dig', 'shaft-.6')):
        if ON(a) and (b is None or not ON(b)): u = NOW[0] - T_(a); return Z(a, .8), -9.6 * c01((u - .9) / 2.6) ** 1.3
    if ON('dig') and not ON('shaft-.2'): return 1 - Z('shaft-.6', .35), None
    return 0., None
def bowl(y):
    """Settlement of the surface at y."""
    y = np.asarray(y, float)
    if HK(.5): return 0 * y
    a = 0.
    if ON('sink-.3') and not ON('tbm'): a = 1.0 * Z('sink-.3', 1.8) * (1 - Z('shaft-.7', .5) if ON('shaft-.7') else 1.)
    if ON('tbm+.5'): a = .20 * Z('tbm+.5', .8) * (1 - Z('grout+.5', 1.6) if ON('grout+.5') else 1.)
    d = .42 * Z('drop', .8) * (1 - Z('fix+.4', 1.4) if ON('fix+.4') else 1.) if ON('drop') else 0.
    return a * np.exp(-.5 * (y / 3.4) ** 2) + d * np.exp(-.5 * ((y - 5.6) / 1.5) ** 2)
def pit_(): return 1 - Z('rew+.05', .4) if HK(.5) else (Z('shaft', 1.5) if ON('shaft') else 0.)
def pipe_(): return 1 - Z('rew+.05', .3) if HK(.5) else (Z('pipes', 2.0) if ON('pipes') else 0.)
def blob(i):
    y = VAL[i]; g = .46 * math.exp(-(y / 3.2) ** 2)
    if HK(.5): return g * (1 - Z('rew+.05', .4))
    a = g * Z(f'grout+{.12 * abs(i - 4):.2f}', 1.5) if ON('grout') else 0.; return a + (.36 * Z('fix+.2', 1.2) if ON('fix+.2') and i in (7, 8) else 0.)


def build():
    global G, br, cut_, pp, vl_, bl, hsA, hsB, rd, lin, ppl, drl, ts, tk
    ys = np.unique(np.concatenate([grid(YL, (S0,), (S1,), (-RT,), (RT,), YH, step=.35), cosy(-RT, RT, 41)])); xs = np.unique(np.concatenate([grid(0, (-XD,), W, step=.6)])); G = Ground(ys, W, [lambda y: -1.5 + .1 * np.sin(y * .7), lambda y: -5.0 + .14 * np.sin(y * .5)], ['fill', 'soil', 'clay2'], ZB, surf=0., skin=.12, tops=['pav', 'conc2', 'grass'], topm=None, xs=xs); G.stones(26, lambda y, z: math.hypot(y, z - ZT) < RT + .35 or y < S1 + .3 or abs(z - ZP) < .5, (.10, .28), z1=-1.4)
    br = bore('br', RT, 10., 'conc', 56, face='conc2'); br.location.z = ZT; b = B(); b.cyl((-.5, 0, 0), (0, 0, 0), RT - .03, C['blue'], 56); [b.box((.04, r_ * math.cos(a), r_ * math.sin(a)), (.10, .30, .30), C['yellow']) for a in np.linspace(0, 2 * math.pi, 8, endpoint=False) for r_ in (.6, 1.15, 1.7)]; b.cyl((0, 0, 0), (.10, 0, 0), .30, C['white'], 20); cut_ = b.build('cut')
    pp = [rod(f'pp{i}', .085, C['rail'], 14) for i in range(3)]; vl_ = [B().cyl((0, -.10, 0), (0, .10, 0), .15, C['red'], 18).build(f'va{i}') for i in range(9)]; bl = [B().ball((0, 0, 0), 1., C['grout']).build(f'bl{i}') for i in range(9)]
    hsA = tower('hsA', 4.0, 3.4, 2.5, 'terra', 2, 3, 3, hut=False); hsB = tower('hsB', 4.2, 4.2, 3.2, 'cream', 3, 3, 4, hut=False); rd = roadx('rd', -1.15, 1.15, W, 0.); lin = [slab(f'li{i}', a, a + .17, SD, .14, 'conc', .012, XD) for i, a in enumerate((S0 - .01, S1 - .16))]; ppl = people(3); drl = B().box((0, 0, .35), (.8, 1.0, .5), C['yellow']).box((0, .5, .98), (.25, 1.0, .22), C['navy']).cyl((-.36, -.2, .12), (.36, -.2, .12), .14, C['black'], 14).cyl((-.36, .3, .12), (.36, .3, .12), .14, C['black'], 14).build('drl', None, .02); b = B(); [b.cyl((.34 * math.cos(a), .34 * math.sin(a), 0), (0, 0, 1.25), .035, C['wood'], 8) for a in (0., 2.1, 4.2)]; ts = b.box((0, 0, 1.42), (.24, .30, .34), C['yellow']).build('ts'); G.plants('t -8.0 -6.4 .8, s -9.4 7.6 .8, a -10.4 9.4 .8, s -3.0 9.6 .7')
    tk = toycar('tk', '#2f8fd0')


def pose(t):
    k, xh = tun(); y = G.y_; Tb = -bowl(y); d = pit_(); inp = (y > S0) & (y < S1); T = np.where(inp, SD * d, Tb); gt, gb = circgap(y, (0, ZT, RT * max(k, .002))) if k > .01 else (None, None)
    if k > .01: c_ = gt <= gb; gt = np.where(c_, ZT, gt); gb = np.where(c_, ZT, gb)
    G.cut(T, sink=-Tb, gap=(gt, gb) if k > .01 else None, dz=np.where(G.X < XD, Tb[None] - T[None], 0.), key=(round(float(np.abs(Tb).max()), 3), round(float(Tb[-20]), 3), round(d, 3), round(k, 3)), topm=lambda x, yy: np.where((x > XD - .02) & (yy > S0) & (yy < S1) & (d > .02), 1, np.where(np.abs(yy) > 6.6, 2, 0)))
    vis(br, k > .02); br.scale = (1, max(k, .01), max(k, .01)); vis(cut_, xh is not None and xh > -9.3); cut_.location = (.03 + (xh or 0.), 0, ZT); cut_.scale = (1, max(k, .01), max(k, .01)); cut_.rotation_euler.x = t * 1.3
    q = pipe_(); [bar(o, (.06 - .9 * i, S1 - .3, ZP), (.06 - .9 * i, mix(S1 - .25, 6.7, q), ZP), q > .02) for i, o in enumerate(pp)]; end = mix(S1, 6.7, q)
    for i, o in enumerate(vl_): o.location = (.06, float(VAL[i]), ZP); vis(o, end > VAL[i] + .1)
    for i, o in enumerate(bl): r = blob(i); vis(o, r > .02); o.location = (.02, float(VAL[i]), ZP - .02); o.scale = (.24, max(r, .01) * 1.45, max(r, .01) * .85)
    for o, c in ((hsA, HA), (hsB, HB)): z = -bowl(np.array([c - 1.2, c, c + 1.2])); o.location = (-2.6, c, float(z[1])); o.rotation_euler.x = math.atan(float(z[2] - z[0]) / 2.4)
    rd.location.z = float(-bowl(np.array([0.]))[0]); u = (t * .16) % 1; tk.location = (-1. - 10.4 * u, -.55, rd.location.z + .05); tk.rotation_euler.z = math.pi; grow(tk, .8 * c01(u * 9) * c01((1 - u) * 9))
    for o in lin: axis_(o, d, 2); o.location.z = SD * d
    put(drl, -.7, S0 + .85, SD, 0., .95 if d > .97 else 0.); put(ppl[0], -1.9, S0 + .7, SD, .4, 1. if d > .97 else 0.); put(ppl[1], -1.0, -6.3, 0, .5, 1.); put(ppl[2], -1.2, 7.4, 0, -.9, 1.); put(ts, -1.0, -5.6, 0, 0., 1.)


def overlay(p):
    t = p.t; X = .10; k, xh = tun(); a = np.linspace(0, 2 * math.pi, 60)
    if k > .05: p.line(p.S(RT * k * np.cos(a), ZT + RT * k * np.sin(a), .03), (.80, .79, .75), 17, 1., None, 0)
    f = FD('dig+.8', 'shaft-.8') if ON('dig+.8') else 0.
    if f > 0: [p.arrow(p.S((RT + 1.0) * math.cos(v), ZT + (RT + 1.0) * math.sin(v), X)[0], p.S((RT + .25) * math.cos(v), ZT + (RT + .25) * math.sin(v), X)[0], RED, 13, f) for v in np.linspace(.2, math.pi - .2, 6)]
    f = FD('sink', 'shaft-.8')
    if f > 0: v = np.linspace(-9, 9, 70); p.line(p.S(v, 0 * v, X), WH, 6, f, (18, 14), 0); p.line(p.S(v, -bowl(v), X), RED, 10, f, None, 3); [p.arrow(p.S(v_, -.9, X)[0], p.S(v_, -2.3, X)[0], RED, 15, f) for v_ in (-1.4, 0, 1.4)]
    p.tg('sink', (0, -3.1), 'sink+.2', 'shaft-.8'); p.tg('shaft', (-8.4 if False else -8.0, -5.6), 'shaft+.3', 'tbm-.3'); p.tg('pipes', (0, -4.6), 'pipes+.4', 'valve+.1'); p.lab('valve', (.1, float(VAL[5]), ZP - .12), (3.6, -5.0), 'valve', 'tbm-.2'); p.tg('tun', (0, ZT - 2.7) if False else (4.9, ZT), 'tbm+1.4', 'sens-1.0'); f = FD('grout+.5', 'sens-.8') if ON('grout+.5') else 0.
    if f > 0: [p.arrow(p.S(v, -2.55, X)[0], p.S(v, -2.55 + 1.75 * math.exp(-(v / 3.6) ** 2), X)[0], OR, 16, f) for v in (-3.2, -1.6, 0, 1.6, 3.2)]
    p.tg('grout', (0, -4.28), 'grout+.6', 'sens-.8'); f = FD('sens', 'end+.1')
    if f > 0:
        S_ = p.px([(-1.0, -5.6, 1.45)])[0]; R_ = []
        for c, hw in ((HA, 1.7), (HB, 2.1)):
            z = -bowl(np.array([c - 1.2, c, c + 1.2])); s_ = float(z[2] - z[0]) / 2.4; [R_.append((c + e * hw, 2.2 + float(z[1]) + s_ * e * hw)) for e in (-1, 1)]
        for i, (v, z) in enumerate(R_): bad = i == 3 and ON('drop+.2') and not ON('fix+1.6'); q = p.px([(-.45, v, z)])[0]; p.line([S_, q], RED if bad else GR, 3, .55 * f, (12, 10), 0); p.dot(q, 16, WH, f); p.dot(q, 11, RED if bad else GR, f)
    p.tg('sens', (-.6, 4.45), 'sens+.2', 'drop'); p.tg('drop', (4.6, 4.45), 'drop+.4', 'fix+1.4'); f = FD('fix', 'end-.1')
    if f > 0: p.arrow(p.S(5.4, -2.5, X)[0], p.S(5.4, -1.2, X)[0], OR, 17, f)
    p.lab('fix', (.1, 5.4, ZP - .3), (4.6, -5.3), 'fix+.2', 'end+.1'); p.tg('good', (4.6, 4.45), 'fix+1.9', 'end+.1')
