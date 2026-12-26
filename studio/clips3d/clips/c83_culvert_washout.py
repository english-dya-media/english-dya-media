"""Culvert washout: pipe under a road, storm, branches block it, water rises, road becomes a dam, water runs along the pipe and takes the soil, road drops; bigger pipe, grate, rock; turn around."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '83_culvert_washout'; SEED = 83; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, HC = -11.0, 11.0, 12.4, -3.6, 4.2; ZP, RP, RN = 1.0, .62, 1.02; XB = 4.6; PE = 5.0
def D0(y): return np.interp(np.abs(np.asarray(y, float)), [0, 2.9, 6.6, 12], [HC, HC, .05, 0.]) + .0
LABELS = dict(pipe=('Pipe', 'navy'), storm=('Too much water', 'blue'), block=('Blocked', 'red'), rise=('Water rises', 'blue'), dam=('Now it is a dam', 'red'), along=('Along the pipe', 'red'), void=('Soil is missing', 'red'), fine=('Looks fine', 'gr'), big=('Bigger pipe', 'gr'), grate=('Grate', 'gr'), rock=('Rock', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.5, 15.4), (.4, 2.0, 12.4), top=[(-6, 0, 8.0)], cy=1070)
    t = hook(s, "This road crossed a small stream | for forty years. | Then one night, it was gone.", 'Why did the road<br>wash away?')
    t = beat(s, t, 'Most days', 'A pipe is enough', "Below the road, | a pipe lets the stream through. | On most days, that's plenty.", 'B', pipe=(1, 0)); t = max(t, s.E['pipe'] + 1.8)
    t = beat(s, t, 'The storm', 'Too much, too fast', "Then comes a big storm. | The stream brings branches, | and they block the pipe.", storm=(0, 0), block=(1, .6)); t = max(t, s.E['block'] + 1.8)
    t = beat(s, t, 'Suddenly', 'The road is a dam', "The water rises behind the road. | Now the road is a dam. | But nobody built it like one.", rise=(0, 0), dam=(1, 0)); t = max(t, s.E['rise'] + 3.2)
    t = beat(s, t, 'Hidden', 'The soil leaves', "The water finds a way along the pipe, | and takes the soil with it, | grain by grain.", 'C', along=(0, .2), void=(1, .2)); t = max(t, s.E['void'] + 2.2)
    t = beat(s, t, 'From above', 'Everything looks fine', "From above, you don't see a thing. | Until the road drops.", 'B', fine=(0, .3), drop=(1, .3)); t = max(t, s.E['drop'] + 2.8)
    t = beat(s, t, 'What helps', 'Room and rock', "A bigger pipe helps. | A grate keeps the branches out, | and rock protects both ends.", new=(0, -.5), big=(0, .1), grate=(1, 0), rock=(2, 0)); t = max(t, s.E['rock'] + 1.6)
    close(s, t, "And if you see water on a road, | turn around. | You can't see what's missing below.", 'Water on the road?<br>Turn around.')
    pops(s, 'pipe block dam void fine big grate rock'); s.sound('water', .3, 4.6, .24); s.sound('water', s.E['pipe'], 2.4, .12); s.sound('rain', s.E['storm'], 6.6, .24); s.sound('water', s.E['rise'], 3.0, .20); s.sound('water', s.E['along'], 4.4, .22); s.sound('rumble', s.E['drop'], 1.8, .60, 6); s.sound('water', s.E['drop'], 3.0, .34)


def st():
    """(level upstream, blocked, hole along the pipe, collapse, new pipe, rain)."""
    if HK(.5): return 1.35, 0., 0., 1., 0., 0.
    if not ON('storm-.1'): return .92, 0., 0., 0., 0., 0.
    if ON('new'): return 1.05, 0., 0., 0., 1., 0.
    L = .92 + .75 * Z('storm', 1.6) + .55 * Z('block', 1.0) + 1.35 * Z('rise', 3.0); c = Z('drop', .9); v = c01((NOW[0] - T_('along')) / (T_('drop') - T_('along'))) if ON('along') else 0.; L = mix(L, 1.35, Z('drop+.2', 2.0)); return L, POP('block-.7', .6) * (1 - c), v ** .8, c, 0., FD('storm', 'along-.2', .5, .6)
def surf_(y, c): y = np.asarray(y, float); return np.minimum(D0(y), mix(HC, .42, c) + .0 * y) if c > 0 else D0(y)
def hole(y, v): y = np.asarray(y, float); return (1.75 * np.exp(-((y - 1.2) / 2.6) ** 2) + .35) * v + .10 * np.sin(y * 3.1) * v


def build():
    global G, pip, pin, w1, w2, y1, y2, rf, rb, brn, bk, car, grt, rip, lid, pat
    ys = grid(YL, (-PE,), (PE,), YH, step=.22); G = Ground(ys, W, [.0], ['fill', 'sand2'], ZB, surf=D0, skin=.2, tops=['grass', 'soil2', 'gravel'], topm=lambda x, y: np.where(np.abs(y) > 6.6, 2, 0)); G.stones(20, lambda y, z: z > -.5, (.12, .3), z1=-4.6); Q = -math.pi / 2
    def pipe(n, r, t_): o = halftube(n, r - t_, r, 'conc', 40); o.rotation_euler = (Q, 0, 0); o.scale.z = 2 * PE + .5; return o
    pip = pipe('pip', RP + .12, .12); pin = pipe('pin', RN + .13, .13); pip.location = (.012, -PE - .25, ZP); pin.location = (.012, -PE - .25, ZP + .2); PG = [(-6.5, .16), (6.5, .16), (2.9, HC - .02), (-2.9, HC - .02)]; bk = extrude('bk', PG, -2.40, -2.52, C[lit('soil2', .25)]); lid = extrude('ld', PG, -2.52, -W + .01, 'grass'); pat = []
    for n_, x_ in enumerate((-.80, -1.22)):
        for sg in (-1, 1): pat.append((n_, extrude(f'pt{n_}{sg}', [(sg * 3.8, float(D0(3.8)) - .03), (sg * 6.5, .14), (sg * 5.7, .10), (sg * 3.8, float(D0(3.8)) - 1.2)], x_, -2.5, 'grass')))
    y1 = np.linspace(YL + .004, -1.0, 60); y2 = np.linspace(-1.0, YH - .004, 70); w1 = Water('w1', y1, D0(y1), W - .02, level=.9); w2 = Water('w2', y2, D0(y2), W - .02, x0=-.008, level=.12); rf = roadx('rf', -2.3, 2.3, XB, 0.); rb = roadx('rb', -2.3, 2.3, W - XB, HC + .02); rb.location.x = -XB; car = toycar('car', '#d8432e'); b = B(); r = np.random.default_rng(8)
    for i in range(26): a, e = r.uniform(-1.2, 1.2), r.uniform(-.5, .5); c0 = np.array([r.uniform(-1.1, .25), r.uniform(-.5, .1), r.uniform(-.75, .75)]); d = np.array([math.sin(a), .5 * math.sin(e), math.cos(a)]) * r.uniform(.5, .95); b.cyl(tuple(c0 - d), tuple(c0 + d), r.uniform(.05, .10), C['wood'], 8)
    for i in range(16): b.box((r.uniform(-1.1, .28), r.uniform(-.55, .1), r.uniform(-.8, .8)), (.26, .1, .2), C['green'] if 'green' in C else C['grass'])
    brn = b.build('brn'); b = B(); [b.cyl((x, -.0, -.2), (x, 1.1, 2.6), .05, C['steel'], 10) for x in np.arange(-1.5, .3, .28)]; [b.cyl((-1.6, y_, z_), (.3, y_, z_), .05, C['steel'], 10) for y_, z_ in ((0, -.2), (1.1, 2.6))]; grt = b.build('grt')
    b = B()
    for sg in (-1, 1):
        for _ in range(110): u = r.uniform(0, 1); y = sg * (PE - .4 + 2.6 * u); z = float(D0(y)); q = r.uniform(.28, .55); x = r.uniform(-3.4, .05); b.box((x, y, z + .05), (q, q * 1.1, q * .8), C['stone' if r.random() < .6 else 'rock'])
    rip = b.build('rip', None, .07)
    for q in ('a -8.6 -9.4 .8', 'f -10.6 -8.4 .9', 's -6.6 8.8 .8', 'f -10.4 9.4 .9', 't -4.4 9.6 .6'): x = q.split(); plant(x[0], float(x[1]), float(x[2]), 0, float(x[3]))


def pose(t):
    L, bl, v, c, n, rn = st(); T = surf_(G.y_, c); X, Y = G.X, G.Y; s = sms(2.6, 4.2, -X); full = D0(Y); tot = T[None] * (1 - s) + full * s; ins = np.abs(G.y_) < PE - .001; R = RN + .13 if n else RP + .12; zc = ZP + .2 if n else ZP; top = np.where(ins, zc + R + (hole(G.y_, v) if v > .01 else 0), -9.); bot = np.where(ins, zc - R, -9.); top = np.minimum(top, T - .32)
    G.cut(T, gap=None if c > .02 else (top, bot), dz=tot - T[None], key=(round(c, 3), round(v, 3), n), topm=lambda x, y: np.where(np.abs(y) > 6.6, 2, np.where((c > .02) & (x > -4.0), 1, 0)))
    vis(pip, not n); vis(pin, bool(n)); pip.location.z = ZP - .1 * c; vis(bk, c < .02); vis(lid, c < .02); [vis(o, c < .02 and n_ == int(n)) for n_, o in pat]
    lv = L + .02 * math.sin(t * 2.2); w1.level(lv, (np.maximum(surf_(y1, c), .1) if c > .02 else D0(y1)) - .02); w2.level(mix(.12, lv - .003, c01(c * 1.6)), (np.maximum(surf_(y2, c), .1) if c > .02 else D0(y2)) - .02)
    f = Z('drop', .7) if not HK() else 1.; back = ON('new') and not HK(); u = 0. if back else f if (ON('drop') or HK(.5)) else 0.; rf.location = (0, .5 * u, HC + .02 - 3.0 * ei(u, 0, 1)); rf.rotation_euler = (-.30 * u, .16 * u, 0); vis(rf, u < .98 or not HK(.5) or True)
    grow(brn, bl); brn.location = (-.1, -PE - .35, ZP + .1); xc = -7.6 if HK(.5) else mix(-14, -7.4, Z('fine-1.0', 1.6)) if ON('fine-1.0', 'new') else -20; put(car, xc, -1.1, HC + .06, 0 if xc > -19 else 0, .95 if xc > -13.4 else 0.); grow(grt, POP('grate', .5) if n else 0.); grt.location = (-.1, -PE - 1.35, .35); vis(rip, bool(n) and ON('rock-.1')); rip.scale.z = max(.01, Z('rock-.1', .5))


def overlay(p):
    t = p.t; L, bl, v, c, n, rn = st(); X = .14; r = np.random.default_rng(6)
    if rn > 0: [p.line(np.array([[x, 400 + (yy * 640 + t * 1000) % 640], [x - 8, 436 + (yy * 640 + t * 1000) % 640]]), BLUE, 4, .5 * rn, None, 0) for x, yy in zip(r.uniform(30, 1050, 80), r.random(80))]
    zc = ZP + .2 if n else ZP; RR = RN if n else RP; pour = 1. if c < .05 else 0.
    if pour:
        fl = 1 - .92 * min(1, bl); lv = min(L, zc + RR - .08); yy = np.linspace(-PE - .1, PE + .2, 40); lo = zc - RR + .02; hi = lo + (lv - lo) * (fl if bl > .05 else 1.); p.poly(p.S([yy[0], yy[-1], yy[-1], yy[0]], [hi, hi - .08, lo, lo], .08), (.25, .56, .88), .82, None, 0, 1.); p.flow(p.S(yy, (hi + lo) / 2 + 0 * yy, .12), 12, .5 * fl + .05, 7, WH, .9); p.line(p.S(yy, hi - .08 * (yy - yy[0]) / (yy[-1] - yy[0]), .1), WH, 4, .8, None, 0)
        q = np.linspace(PE + .2, 8.8, 14); p.flow(p.S(q, .18 + 0 * q, .12), 5, .6, 7, (.25, .56, .88), .9)
        if v > .02:
            for k in range(3): yy = np.linspace(-PE - .3, PE + .4, 44); zz = zc + RP + .20 + (hole(yy, v) - .2) * (.15 + .3 * k); p.flow(p.S(yy, np.maximum(zz, zc + RP + .16), .13), 14, .45 + .3 * v, 7, (.25, .56, .88), min(1, 4 * v), ph=.3 * k)
            q = np.linspace(1.5, PE + 1.6, 26); [p.flow(p.S(q, zc + RP + .3 + .15 * k - .5 * sms(PE - 1, PE + 1.6, q), .15), 9, .5, 8, (.72, .45, .22), min(1, 3 * v), ph=.21 * k) for k in range(2)]
    else: yy = np.linspace(-6.2, 8.4, 50); [p.flow(p.S(yy, np.maximum(surf_(yy, c), .3) + .55 + .16 * k, .16), 18, .75, 8, WH, 1., ph=.3 * k) for k in range(3)]
    p.lab('pipe', (.2, -1.4, ZP + .5), (-2.0, -1.4), 'pipe', 'storm+.3'); p.tg('storm', (-6.6, 5.6), 'storm+.4', 'rise-.2'); p.lab('block', (.2, -PE - .4, ZP + .4), (-3.6, -1.4), 'block', 'along-.4'); p.tg('rise', (-6.8, 5.6), 'rise+.1', 'along-.5'); p.ar((-7.6, 1.6), (-7.6, 3.6), 'rise+.1', 'along-.5', WH, 20, X); p.tg('dam', (0, 6.0), 'dam', 'along-.5')
    p.tg('along', (-2.6, -1.3), 'along+.1', 'void+.6'); p.lab('void', (.2, 1.3, 2.7), (4.6, 5.6), 'void+.4', 'fine-.4'); p.tg('fine', (.0, 6.3), 'fine', 'drop'); p.lab('big', (.2, 1.0, ZP + .4), (1.4, -1.4), 'big', 'end'); p.lab('grate', (.2, -PE - .9, 2.0), (-5.4, 5.4), 'grate+.1', 'end'); p.lab('rock', (.2, PE + 1.3, 1.2), (6.4, 4.6), 'rock+.1', 'end')
