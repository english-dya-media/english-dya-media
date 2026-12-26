"""Land reclamation: ring of rock, sand sprayed in a rainbow, new land sinks into the soft seabed, drains and extra sand, runway, measuring every year."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['topsoil'] = C['sand']
else: from ov import *
FILE = '81_land_reclamation'; SEED = 81; FLOOR = -4.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -10.2; SB, ZC, YD, HT = -4.4, -8.4, 6.3, 1.0
prof = lambda y: np.exp(-(np.abs(np.asarray(y, float)) / 7.4) ** 5)
def dike(y, k): return SB + (HT - SB) * k * np.clip((3.5 - np.abs(np.abs(np.asarray(y, float)) - YD)) / 2.7, 0, 1)
LABELS = dict(sea=('Sea', 'blue'), mud=('Soft seabed', ''), ring=('A ring of rock', 'navy'), rain=('Sand rainbow', 'or'), sink=('It sinks', 'red'), was=('Height before', 'navy'), drain=('Drains', 'blue'), extra=('Extra sand', 'or'), out=('Water gets squeezed out', 'blue'), run=('Runway', 'navy'), meas=('Measured every year', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.9, 17.0), (0, -1.0, 20.0), top=[(-5, 0, 4.2)], cy=1070)
    t = hook(s, "Fifty years ago, there was only water here. | Now planes land on it.", 'How do you<br>make new land?', wait=.8)
    t = beat(s, t, 'First', 'A ring of rock', "First, ships drop rocks on the seabed, | until a ring comes out of the water.", 'C', ring=(0, .1)); t = max(t, s.E['ring'] + 2.8)
    t = beat(s, t, 'Then', 'Sand from the sea', "Then other ships spray sand into the ring. | It looks like a rainbow, | and that's what the crews call it.", rain=(0, .1)); t = max(t, s.E['rain'] + 4.6)
    t = beat(s, t, 'The problem', 'It sinks', "But the new land is heavy, | and the seabed is soft. | So it sinks, | sometimes by many meters.", 'B', sink=(2, -.3)); t = max(t, s.E['sink'] + 3.0)
    t = beat(s, t, 'The answer', 'Squeeze it early', "So drains go down into the mud, | and extra sand goes on top. | That squeezes the water out | before anyone builds.", drain=(0, .1), extra=(1, 0), out=(2, 0)); t = max(t, s.E['out'] + 3.0)
    t = beat(s, t, 'Only then', 'The runway', "Only then does the runway get built. | And even now, it's measured every year.", 'A', run=(0, .2), meas=(1, .2)); t = max(t, s.E['meas'] + 1.8)
    close(s, t, "Making land is the easy part. | Making it stay up is harder.", 'The hard part:<br>making it stay up')
    pops(s, 'ring rain sink drain extra out run meas'); s.sound('water', .3, 4.4, .14); [s.sound('rumble', s.E['ring'] + .5 * i, .6, .34, 4) for i in range(6)]; s.sound('water', s.E['ring'], 3.0, .18); s.sound('water', s.E['rain'], 4.4, .30); s.sound('rumble', s.E['sink'], 2.4, .34, 3); s.sound('drill', s.E['drain'], 1.2, .18); s.sound('water', s.E['out'], 2.6, .16)


def st():
    """(dike 0..1, fill 0..1, settlement, top height to keep or None, mound, drains, runway)."""
    if HK(.4): return 1., 1., 1.7, HT, 0., 0., 1.
    if not ON('ring-.2'): return 0., 0., 0., None, 0., 0., 0.
    k = c01((NOW[0] - T_('ring')) / 2.5); f = Z('rain+.5', 3.7); s = 1.25 * Z('sink', 2.6); m = 0.; top = None; d = Z('drain', 1.1); r = POP('run-.2', .5) if ON('run-.2') else 0.
    if ON('extra-.2'): b = Z('extra-.2', .8); top = b; m = 1.5 * Z('extra-.1', 1.0) * (1 - Z('run-.9', .7)); s = 1.25 + .75 * Z('out-.3', 2.8)
    return k, f, s, top, m, d * (1 - Z('run-.9', .5)), r
def land(y):
    """(ground surface inside and outside, sink)."""
    k, f, s, top, m, d, r = st(); y = np.asarray(y, float); S = s * prof(y); a = np.abs(y); ins = sms(0, .25, YD - a); T = mix(SB, HT - .02, f) - S
    if top is not None: T = T + S * (top if not isinstance(top, bool) else 1.) * 1.
    T = T + m * np.clip((4.6 - a) / 1.6, 0, 1); return np.where(a < YD, np.maximum(T, SB - S), SB - S), S


def build():
    global G, dk, w1, yw, shp, spr, brg, rocks, rw, pln, twr, dmn
    ys = grid(YL, (-YD,), (YD,), YH, step=.3); G = Ground(ys, W, [lambda y: 0 * y + SB, lambda y: 0 * y + ZC], ['sand', 'clay', 'sand2'], ZB, surf=lambda y: np.where(np.abs(y) < YD, 3.0, SB), skin=.01, tops=['sand', 'clay', 'grass'], topm=lambda x, y: np.where(np.abs(y) > YD, 1, 0)); G.sw = [1., .0]
    dk = []
    for i, sg in enumerate((-1, 1)): P = [(sg * YD - 3.5, 0), (sg * YD + 3.5, 0), (sg * YD + .8, HT - SB), (sg * YD - .8, HT - SB)]; o = extrude(f'dk{i}', P, .012, -W, 'stone'); dk.append(o)
    b = B(); r = np.random.default_rng(3)
    for sg in (-1, 1):
        for _ in range(150):
            u = r.uniform(.06, 1); e = r.choice([-1, 1]); y = sg * YD + e * (.8 + 2.7 * (1 - u)); z = (HT - SB) * u; q = r.uniform(.26, .52); x = r.uniform(-W + .3, -.75); b.box((x, y, z), (q * 1.2, q, q * .8), C['rock' if r.random() < .5 else 'stone'])
    dmn = b.build('boul', None, .07); yw = np.linspace(YL + .004, YH - .004, 120); w1 = Water('w1', yw, 0 * yw + SB, W - .02, level=0., amp=.06)
    shp = ship('shp', 6.4, 2.3, 'navy', False); b = B(); b.prism([(-1.5, 1.2), (1.6, 1.2), (1.2, 2.0), (-1.1, 2.0)], -.8, .8, C['sand2']); b.cyl((1.9, 0, 1.4), (2.7, 0, 2.6), .14, C['yellow'], 12); b.build('spl', shp); brg = barge('bg', 5.6, 2.6, .8, 'red'); b = B(); [b.box((r.uniform(-1.9, 1.9), r.uniform(-.8, .8), 1.05 + r.uniform(0, .3)), (.6, .55, .45), C['stone']) for _ in range(16)]; b.build('bgr', brg, .06); rocks = [B().box((0, 0, 0), (.42, .38, .34), C['stone']).build(f'rk{i}', None, .06) for i in range(10)]
    rw = roadx('rw', -2.7, 2.7, W, .02); b = B(); w_ = C['white']; b.cyl((-2.7, 0, 1.0), (2.0, 0, 1.0), .46, w_, 26); b.cyl((2.0, 0, 1.0), (2.9, 0, .92), .46, w_, 26, .10); b.cyl((-2.7, 0, 1.0), (-3.7, 0, 1.2), .46, w_, 26, .10); [b.prism([(.9, .82), (-.3, .82), (-1.0, .90), (-.4, .90)], 0, sg * 3.3, w_) if False else b.box((-.1 - .0, sg * 1.75, .84), (1.0, 3.0, .10), w_) for sg in (-1, 1)]; [b.box((-3.2, sg * .7, 1.2), (.6, 1.3, .08), w_) for sg in (-1, 1)]; b.box((-3.2, 0, 1.75), (.75, .10, 1.2), C['red']); [b.cyl((-.2, sg * 1.3, .55), (.75, sg * 1.3, .55), .20, C['navy'], 16) for sg in (-1, 1)]; [b.box((x, sg * .44, 1.12), (.26, .06, .17), C['glass']) for sg in (-1, 1) for x in np.arange(-2.2, 1.7, .5)]; b.box((2.25, 0, 1.18), (.28, .62, .16), C['glass']); [b.cyl((x, y, .16), (x, y + .12, .16), .16, C['black'], 12) for x, y in ((1.7, -.06), (-.5, -.5), (-.5, .4))]; pln = b.build('pln', None, .02)
    b = B(); b.cyl((0, 0, 0), (0, 0, 2.6), .34, C['white'], 20); b.cyl((0, 0, 2.6), (0, 0, 3.2), .62, C['glass'], 20, .78); b.cyl((0, 0, 3.2), (0, 0, 3.32), .86, C['red'], 20); twr = b.build('twr')


def pose(t):
    k, f, s, top, m, d, r = st(); T, S = land(G.y_); G.cut(T, sink=lambda y: s * prof(y) * 0 + 0, key=(round(f, 3), round(s, 3), round(m, 3), None if top is None else round(float(top), 3), r > .5), topm=lambda x, y: np.where(np.abs(y) > YD, 1, np.where((r > .5) & (np.abs(y) < 5.4), 2, 0))) if False else None
    ln = G.ln[0]; q = (round(f, 3), round(s, 3), round(m, 3), None if top is None else round(float(top), 3), r > .5)
    if q != G.kk: G.kk = q; sb = SB - S; G.set([T, np.minimum(T, sb + 5 * 0 + 0 * T + 99), np.minimum(T, sb), np.full(len(T), ZC - 0.), np.full(len(T), ZB)], gap='keep', topm=lambda x, y: np.where(np.abs(y) > YD, 1, np.where((r > .5) & (np.abs(y) < 5.2), 2, 0)))
    sd = s * float(prof(YD)); u = k * k * (3 - 2 * k)
    for o in dk: o.scale.z = max(u, .003); vis(o, u > .01); o.location.z = SB - sd
    dmn.scale.z = max(u, .003); vis(dmn, u > .1); dmn.location.z = SB - sd
    w1.level(.03 * math.sin(t * 1.4), np.maximum(np.interp(yw, G.y_, T), np.where(u > .01, dike(yw, u) - sd, -9)) - .02)
    kb = IO('ring-.4', 'rain-.5', .5, .4) if not HK() else 0.; sg = -1 if ON('ring+1.2') is False else 1; yb = mix(-YD, YD, Z('ring+1.15', .5)); grow(brg, kb); brg.location = (-3.4, yb, -.05 + .04 * math.sin(t * 1.5)); brg.rotation_euler.z = .1
    for i, o in enumerate(rocks): v = ((t - T_('ring')) * 1.1 + i / 10) % 1; on = kb > .9 and ON('ring+.1', 'ring+2.6'); vis(o, on); o.location = (.35 - .9 * (i % 3), yb + (i % 5 - 2) * .55, mix(-.2, dike(yb, u) - .1, v * v)); o.rotation_euler = (3 * v, 2 * v + i, i)
    ks = IO('rain-.4', 'sink-1.0', .5, .4) if not HK() else 0.; grow(shp, ks); shp.location = (-4.4, -9.6 + .0, .05 * math.sin(t * 1.3)); shp.rotation_euler = (0, .02 * math.sin(t), 1.1)
    vis(rw, r > .02); rw.location.z = HT - .02; rw.scale.x = max(r, .01); grow(twr, .9 * r); twr.location = (-8.4, 4.3, HT - .02); grow(pln, .92 * r); u2 = Z('run+.6', 3.0) if not HK() else Z(.1, 3.4); pln.location = (mix(-10.0, -3.0, u2), 0, HT)


def overlay(p):
    t = p.t; k, f, s, top, m, d, r = st(); X = .1; p.tg('sea', (-9.0, -1.6), 'ring-.4', 'sink-.4'); p.tg('mud', (0, -6.4), 'ring-.4', 'sink-.3'); p.lab('ring', (.1, -YD, -1.2), (0, 3.4), 'ring+1.4', 'rain-.4')
    a = FD('rain+.2', 'rain+4.4', .3, .4) if not HK() else 0.
    if a > 0:
        u = np.linspace(0, 1, 40); y0, y1 = -8.2, mix(-2.6, 2.6, .5 + .5 * math.sin((t - T_('rain')) * 1.3 - 1.2)); q = p.px([(mix(-3.2, -2.4, v), mix(y0, y1, v), mix(2.7, max(0., mix(SB, HT, f)), v) + 13.5 * v * (1 - v) * .9) for v in u])
        for j, (w_, al) in enumerate(((46, .30), (28, .45), (12, .8))): p.line(q, (.93, .77, .45), w_, a * al, None, 0)
        p.flow(q, 26, 1.1, 7, (.98, .88, .62), a)
    p.tg('rain', (-1.4, 7.4), 'rain+.6', 'sink-2.6', -3.); f_ = FD('sink', 'drain-.5')
    if f_ > 0: p.line(p.S([-YD + .6, YD - .6], [HT, HT], X), NAVY, 6, f_, (16, 12), 3); [p.ar((y, -.6), (y, -2.8), 'sink', 'drain-.5', RED, 26, X) for y in (-3.4, 0, 3.4)]
    p.tg('sink', (0, -6.2), 'sink+.1', 'drain-.5'); p.tg('was', (4.2, 2.0), 'sink+.5', 'drain-.5'); f_ = d
    if f_ > .01:
        for i, y in enumerate(np.arange(-4.9, 5, 1.4)): z1 = mix(HT - .2, ZC + .3, f_); p.line(p.S([y, y], [HT - .2 if ON('extra+.4') else -.2, z1], X), BLUE, 9, min(1, 4 * f_), None, 3); ON('out-.3', 'run-.9') and p.flow(p.S([y, y], [ZC + .4, HT - .1], X), 6, .55, 6, WH, FD('out-.3', 'run-.9'), ph=.13 * i)
    p.tg('drain', (0, -9.3), 'drain+.4', 'out-.1'); p.tg('extra', (0, 4.2), 'extra+.2', 'run-.9'); p.tg('out', (0, -9.3), 'out', 'run-.9'); p.lab('run', (-2.0, -1.4, HT), (-6.4, 4.6), 'run+.5', 'end'); p.tg('meas', (0, -2.2), 'meas+.1', 'end')
    a = FD('meas', 'end')
    if a > 0: [p.waves((.1, y, HT + .2), a, BLUE, 80, .8, 2) for y in (-4.2, 0, 4.2)]; [p.dot(p.S(y, HT + .05, X)[0], 12, OR, a) for y in (-4.2, 0, 4.2)]
