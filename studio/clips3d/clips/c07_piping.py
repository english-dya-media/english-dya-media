"""Can a dam fail from below? Seepage, sand boils, piping, cutoff and filter."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '07_piping_under_a_dam'; SEED = 7; FLOOR = -1.4
YL, YH, W, ZB, BB, ZD, HW = -11.6, 11.6, 13., -11.2, 4.0, -1.2, 5.7; CW = -6.4
clay = lambda y: -8.0 + .22 * np.sin(np.asarray(y) * .6 + 2) + .1 * np.sin(np.asarray(y) * 1.7)
LABELS = dict(res=('Reservoir', 'blue'), sand=('Sand', ''), clay=('Clay', ''), head=('Water pushes', 'blue'), boil=('Sand boil', 'red'), grad=('<div class=m><em>i</em> = Δ<em>h</em> / <em>L</em></div><span class=u>head drop over path length</span><br><span class=r>near i = 1, sand boils</span>', 'f'), dh=('Δh', 'blue'), ll=('L', 'or'), pipe=('Pipe', 'red'), cut=('Cutoff wall', 'navy'), long=('Longer path', 'gr'), filt=('Filter', 'or'), out=('Water out', 'blue'), stay=('Soil stays', 'or'))
PIPE = np.array([(5.0, .12), (4.75, -.6), (4.35, -1.35), (3.4, -1.62), (1.6, -1.60), (0., -1.66), (-1.8, -1.60), (-3.5, -1.62), (-4.35, -1.3), (-4.75, -.5), (-4.95, .1)])
_l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(PIPE, axis=0).T))])
def along(u, n=60): s = np.linspace(0, max(u, .001) * _l[-1], n); return np.interp(s, _l, PIPE[:, 0]), np.interp(s, _l, PIPE[:, 1])


def timeline(s):
    s.shot('A', (-6, 0, -3), 32, 36, 20); s.shot('B', (0, .2, -1.6), 19.6, 13, 7); s.shot('X', (0, 5.7, -1.3), 12.6, 6, 9)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HW if y < 0 else 0, ZB)], 34, 985)
    t = s.say("This dam is strong enough. | The danger is the water underneath.", .5); s.head('', 'Can a dam fail<br>from below?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('The cause', 'Seepage', c - .3); t = s.say("Water always finds a way under, | from the high side to the low side.", c - .15); s.ev(names=c - .1, seep=s.cut(0) + .1, low=s.cut(1)); s.heads[-1][3] = t + .3
    c = s.move('X', t + .25, 1.0); s.head('At the exit', 'Sand starts to boil', c - .4); t = s.say("Where it comes up, | it pushes on the grains. | Push too hard, | and the sand starts to boil.", c - .3); s.ev(exit=s.cut(0), push=s.cut(1), grad=s.cut(2) - .1, boil=s.cut(3) - .1); s.heads[-1][3] = t + .5
    c = s.move('B', t + .5, 1.0); s.head('Piping', 'It grows backward', c - .4); t = s.say("Then a small pipe opens, | and grows backward under the dam, | faster and faster.", c - .35); s.ev(pipe=s.cut(0) + .3, back=s.cut(1)); s.heads[-1][3] = t + .5
    s.ev(reach=t + .55); t = s.say("When it reaches the reservoir, | the dam can fail in hours.", t + .35); s.ev(fail=s.cut(1) + .15); s.head('Breakthrough', 'The dam goes', s.E['reach'] + .1, t + 1.0)
    s.ev(rew=t + 1.0); s.head('Fix one', 'A longer path', t + 1.4); t = s.say("The fix: | a cutoff wall, | so the water travels farther, | and loses its push.", t + 1.5); s.ev(cut=s.cut(1) - .1, long=s.cut(2) + .1, weak=s.cut(3)); s.heads[-1][3] = t + .3
    c = s.move('X', t + .3, 1.0); s.head('Fix two', 'A filter at the exit', c - .5); t = s.say("And a filter at the exit | lets the water out, | but keeps the soil in.", c - .4); s.ev(filt=s.cut(0) + .15, out=s.cut(1), stay=s.cut(2)); s.heads[-1][3] = t + .35
    c = s.move('A', t + .35, 1.25); s.ev(end=c - .9); s.head('', 'Only as safe as<br>the ground below', c - .3); t = s.say("A dam is only as safe | as the ground beneath it.", c - .3, False); s.end = t + 1.7
    s.sound('water', s.E['seep'], 3., -44); s.sound('water', s.E['boil'], 2.6, -41); s.sound('rumble', s.E['fail'], 2.6, .40, 10); s.sound('water', s.E['fail'], 2.4, -33); s.sound('water', s.E['out'], 2.4, -43)
    for k in ('seep', 'grad', 'boil', 'pipe', 'cut', 'filt', 'stay'): s.sound('pop', s.E[k], 620, -30)


def fail(t): return ez(t, E['fail'], 1.5) * (1 - ez(t, E['rew'], .9))
def piping(t):
    """Share of the way the pipe has grown back to the reservoir."""
    if t < E['pipe']: return 0.
    a, b = E['pipe'], E['reach']; u = c01((t - a) / (b - a)); return (.12 * c01(u * 5) + .88 * u ** 1.9) * (1 - ez(t, E['rew'] + .45, .7))
def boil(t): return ez(t, E['boil'], .8) * (1 - ez(t, E['rew'], .6))
def wallk(t): return ez(t, E['cut'], 1.1)


def ribbon(u, f, n=90):
    """The water-filled pipe on the cut face: a smooth band along its path."""
    y, z = along(u, n); L = u * _l[-1]; d = np.linspace(0, L, n); w = (.14 + .24 * c01(u * 2.2) + .62 * f) * (1 + .16 * np.sin(d * 2.3) + .10 * np.sin(d * 5.1 + 1)) * np.interp(d, [0, L], [1.15, .72 + .28 * f]); e = np.clip((d - (L - w[-1])) / w[-1], 0, 1); w = w * np.sqrt(1 - e * e * .999); ty, tz = np.gradient(y), np.gradient(z); q = np.hypot(ty, tz) + 1e-9; ny, nz = -tz / q, ty / q
    return np.concatenate([np.stack([.012 + .00016 * np.arange(n), y + k * w * ny, z + k * w * nz], -1) for k in (1, -1)])


def build():
    global pd, sec, face, ys, dam, res, flood, cones, cutw, filt, items, peb, gst
    ys = np.unique(np.round(np.concatenate([np.arange(YL, -5.4, .4), np.arange(-5.4, 6.01, .13), np.arange(6.2, YH, .4), [-BB, -BB + .004, BB, BB + .004, YH]]), 3)); mt = [C['sand'], C['sand'], C['clay']]
    top = np.where((ys > -BB) & (ys < BB + .003), ZD, 0.); cv = [top, np.full(len(ys), -2.7), clay(ys), np.full(len(ys), ZB)]; sec = Sec('ground', ys, cv, mt, [C['grass'], C['sand2'], C['water']], lambda x, y: np.where(y > 6.0, np.where((y > 7.4) & (y < 9.2), 2, 0), 1), W=W, amp=0., seed=5, front=False); sec.set(cv, dz=np.repeat(top[None], sec.nx, 0)); sec.cv[0] = np.zeros(len(ys)); face = Face('face', ys, cv, mt, [22, 26, 16], inner=[C['waterd'], C['waterd'], C['clay2']]); face.set(cv, None); pd = Dyn('pipe', ribbon(.02, 0), [(i, i + 1, 90 + i + 1, 90 + i) for i in range(89)], [C['water']])
    dam = extrude('dam', [(-BB, ZD), (BB, ZD), (BB, .02), (3.0, .10), (2.2, .75), (-1.55, 4.7), (-1.7, 6.7), (-BB, 6.7)], .03, -W, 'conc', .05); b = B()
    for x in np.arange(-1.6, -W, -3.3): b.box((x, -1.0, 4.4), (.35, 3.4, 4.0), C['conc2']) if False else None
    for y in (-1.85, -3.85):
        for z in (.45, .85): b.box((-W / 2, y, 6.7 + z), (W, .06, .08), C['rail'])
        for x in np.arange(-.2, -W, -1.8): b.box((x, y, 6.7 + .42), (.07, .07, .84), C['rail'])
    b.box((-9.4, -2.85, 7.7), (2.6, 1.9, 2.0), C['terra']); b.box((-9.4, -2.85, 8.78), (3.0, 2.3, .2), C['white']); b.box((-8.08, -2.85, 7.7), (.08, .9, .9), C['glass']); [b.box((x, 2.4 - .0, 1.1), (.12, 2.6, .1), C['conc2']) for x in ()]; r = b.build('rail'); r.parent = dam
    wy = np.unique(np.round(np.concatenate([np.arange(YL, -2.5, .4), [-BB - .004, -BB, -2.5]]), 3)); res = Sec('res', wy, [0 * wy + HW, 0 * wy], [C['water']], [C['water']], None, W=W - .01, amp=.05, seed=3, x0=.008, step=.45); fy = np.linspace(1.2, YH, 26); flood = Sec('flood', fy, [0 * fy + 1, 0 * fy], [C['water']], [C['water']], None, W=W - .02, amp=.10, seed=8, x0=.012, step=.45); cones = []
    for x, y, s_ in ((-.35, 5.0, 1.), (-2.6, 5.5, .8), (-5.2, 4.8, .9), (-8.4, 5.4, .75), (-1.6, 6.3, .55), (-4.0, 6.4, .5), (-11.0, 5.0, .7)): b = B(); b.cyl((0, 0, -.05), (0, 0, .42), .85, C['sand2'], 26, .20); b.cyl((0, 0, .40), (0, 0, .435), .17, C['hole'], 16); o = b.build('cone'); o.location = (x, y, 0); o['s'] = s_; cones.append(o)
    b = B()
    for k, x in enumerate(np.arange(.02, -W, -.62)): b.box((x - .31, -3.72 + (.10 if k % 2 else -.10), -.5), (.60, .16, 1.), C['navy'] if k % 2 else C['steel'])
    cutw = b.build('cutoff'); filt = []
    for i, (m, z0, z1) in enumerate((('sand2', -1.35, -.95), ('fill', -.95, -.48), ('gravel', -.48, .10))): o = B().box((-W / 2 + .02 + .004 * i, 6.35, (z0 + z1) / 2), (W, 4.5, z1 - z0), C[m]).build('filt'); filt.append(o)
    r = np.random.default_rng(3); st_ = [rock_mesh(f'pb{k}', k + 60) for k in range(3)]; [me.materials.__setitem__(0, C['stone']) for me in st_]; peb = []
    for k in range(64): big = k < 34; o = add('peb', st_[k % 3]); o['s'] = r.uniform(.20, .36) if big else r.uniform(.10, .17); o.location = (.02, r.uniform(4.3, 8.4), r.uniform(-.36, .02) if big else r.uniform(-.86, -.52)); o.rotation_euler = tuple(r.uniform(0, 6, 3)); peb.append(o)
    items = [(house('house', 4.4, 3.4, 2.5, 'cream', 'roof'), -5.0, 10.0)] if False else []; [plant(k, x, y, 0, s_) for x, y, k, s_ in ((-1.2, 10.4, 'a', .7), (-4.4, 10.6, 'c', .62), (-7.6, 10.2, 'b', .7), (-10.8, 10.6, 'a', .66), (-2.8, 9.7, 's', .7), (-9.2, 9.6, 't', .7), (-12.4, 9.9, 'f', .5))]
    gst = stones(22, YL + .4, YH - .4, -7.4, -2.9, lambda y, z: z > float(clay(y)) + .5, None, (.12, .34))


def pose(t):
    f, u, bl, wk = fail(t), piping(t), boil(t), wallk(t); key = (round(u, 4), round(f, 4), round(bl, 3))
    if key != getattr(face, 'k0', None): face.k0 = key; pd.set(ribbon(max(u, .02), f)); vis(pd.o, u > .004)
    th = -R(11) * f; pv = Vector((0, BB, ZD)); q = Matrix.Rotation(th, 3, 'X') @ (-pv); dam.location = (0, pv.y + q.y + .5 * f, pv.z + q.z - .75 * f); dam.rotation_euler.x = th; h = HW - 2.3 * f; w_ = .035 * math.sin(t * 2.2); ry = res.ys
    if (round(f, 3), int(t * 10) if f > 0 else 0) != getattr(res, 'k0', None): res.k0 = (round(f, 3), int(t * 10) if f > 0 else 0); res.set([np.full(len(ry), h) - .9 * f * sms(-6., -2.5, ry), np.where(ry > -BB - .001, ZD + .01, 0.)]); fy = flood.ys; hf = 1.75 * f; flood.set([hf * (1.25 - .35 * sms(2, 10, fy)) + .16 * f * np.sin(fy * 1.7 - t * 6) - .05, np.where(fy < BB, ZD + .01, -.1)])
    vis(flood.o, f > .03)
    for o in cones: kit.grow(o, o['s'] * bl * (1 - c01(f / .3)))
    vis(cutw, wk > .02); cutw.scale.z = max(.01, (6.9 - 1.2) * wk + .02); cutw.location = (.02, 0, ZD + .02); fk = [ez(t, E['filt'] + .28 * i, .45) for i in range(3)]
    for i, o in enumerate(filt): k = fk[i]; q = min(1., .15 + 1.3 * k); zc_ = (-1.15, -.72, -.19)[i]; vis(o, k > .02); o.scale = (q,) * 3; o.location = ((-W / 2) * (1 - q), 6.35 * (1 - q), zc_ * (1 - q) + 1.3 * (1 - k))
    for i, o in enumerate(peb): kit.grow(o, o['s'] * pop(t, E['filt'] + (.75 if i < 34 else .5), .35))


def stream(i, b=BB):
    """Flow line i under a flat base: one of a family of ellipses."""
    ps = math.asinh((.28, .62, 1.0, 1.42)[i]); th = np.linspace(math.pi, 0, 46); y, z = b * math.cosh(ps) * np.cos(th), ZD - b * math.sinh(ps) * np.sin(th); return np.concatenate([[y[0]], y, [y[-1]]]), np.concatenate([[0.05], z, [0.05]])
def around(i):
    """Flow line that has to dive under the cutoff wall."""
    P = np.array([(-4.7 - 1.3 * i, .05), (-4.55 - .75 * i, -2.6 - .3 * i), (-4.35 - .2 * i, -5.2 - .3 * i), (-3.7, -7.05 - .25 * i), (-2.7, -6.1 - .35 * i), (.2, -4.4 - .75 * i), (3.6, -2.6 - .9 * i), (5.3 + 1.0 * i, .05)]); u = np.arange(len(P)); v = np.linspace(0, len(P) - 1, 60); from scipy.interpolate import PchipInterpolator as PC; return PC(u, P[:, 0])(v), PC(u, P[:, 1])(v)


def overlay(p):
    t = p.t; f, u, bl = fail(t), piping(t), boil(t)
    a = fade(t, E['names'], E['exit'], .35, .3); p.tag('res', p.S(-7.9, 3.2)[0], a, E['names']); p.tag('sand', p.S(-7.6, -5.4)[0], a, E['names'] + .15); p.tag('clay', p.S(-7.6, -9.6)[0], a, E['names'] + .3)
    a = fade(t, E['seep'], E['reach'], .3, .4)                              # seepage under the dam
    if a > 0:
        for i in range(4): y, z = stream(i); g = ez(t, E['seep'] + .12 * i, 1.5); n = max(2, int(len(y) * g)); q = p.S(y, z); p.line(q[:n], BLUE, 5, a * .9, None, 3); p.flow(q[:n], 9 + 2 * i, .20 - .02 * i, 7.5, BLUE, a * (g > .98))
    for z in (.7, 1.9, 3.1): p.arrow(*p.S([-6.6, -6.6 + (.8 + .45 * (4.2 - z)) * eo(t, E['names'] + .3, .6)], [z, z]), WH, 13, fade(t, E['names'] + .3, E['exit']) * .0)
    a = fade(t, E['push'], E['pipe'] + .2, .25, .3)                         # uplift at the exit
    if a > 0:
        for y0, k in ((4.7, 1.55), (5.6, 1.15), (6.5, .85)): q = p.S([y0, y0], [-.35 - k, -.35 - k + k * .92 * eo(t, E['push'], .5)]); p.arrow(q[0], q[1], BLUE, 21, a)
    a = fade(t, E['grad'], E['pipe'] - .1, .3, .25); p.tag('grad', (700, 500), a, E['grad'])
    a = bl * (1 - c01(f * 3)); r = np.random.default_rng(int(4))
    if a > .05:
        for k, (x, y0, s_) in enumerate(((-.35, 5.0, 1.), (-2.6, 5.5, .8), (-5.2, 4.8, .9))):
            for j in range(12): v = (t * (1.1 + .3 * r.uniform()) + r.uniform()) % 1; an = r.uniform(-1, 1); y = y0 + an * .75 * v * s_; z = .42 * s_ + s_ * (1.7 * v - 2.0 * v * v) * r.uniform(.6, 1.1); p.dot(p.px([(x, y, max(.05, z))])[0], 7 * s_ + 1, SOIL if j % 2 else BLUE, a * min(1, (1 - v) * 4), 2)
        p.label('boil', (-.35, 5.0, .35), p.S(7.4, 1.9)[0], fade(t, E['boil'] + .3, E['reach']) * (t < E['pipe'] - .5), E['boil'] + .3)
    if u > .02 and t < E['rew'] + .4:
        a = 1 - c01((t - E['rew']) / .3); y, z = along(u, 40); q = p.S(y, z)[::-1]; p.flow(q, max(3, int(12 * u)), .8, 7, SOIL, a * (1 - .7 * f)); h = p.S(*[[v[-1]] for v in (y, z)])[0]; p.dot(h, 13 + 3 * math.sin(t * 12), RED, a * (u < .985), 4); b = fade(t, E['pipe'] + .5, E['reach'] + .2)
        if 0 < b: q = p.S([1.4, -1.4], [-3.4, -3.4]); p.arrow(q[0], q[1], RED, 20, fade(t, E['back'], E['reach'] + .2)); p.label('pipe', (.1, 4.0, -1.55), p.S(6.6, -4.4)[0], b, E['pipe'] + .5)
    a = f * fade(t, E['fail'], E['rew'] + .2, .3, .2)
    if a > 0:
        for y0, z0, L_ in ((-6.4, -.8, 2.2), (-1.2, -2.2, 2.6), (5.0, .8, 3.0)): p.arrow(*p.S([y0, y0 + L_], [z0, z0 - (.5 if y0 < -5 else 0)]), WH, 20, a)
        r = np.random.default_rng(6); [p.dot(p.S(4.6 + 3.4 * r.uniform() + .5 * math.sin(t * 5 + k), 1.4 * f + .75 * r.uniform() * abs(math.sin(t * 6 + k)), -.3)[0], 9 + 10 * r.uniform(), WH, a * .85, 0) for k in range(34)]
    a = fade(t, E['cut'] + .5, E['end'] + .1); p.label('cut', (.15, -3.72, -4.4), p.S(-8.0, -3.0)[0], fade(t, E['cut'] + .5, E['filt'] - .6), E['cut'] + .5)
    a = fade(t, E['long'], E['end'] + .2, .3, .4)
    if a > 0:
        for i in range(3): y, z = around(i); g = ez(t, E['long'] + .15 * i, 1.7); n = max(2, int(60 * g)); q = p.S(y, z); p.line(q[:n], BLUE, 5 - i * .7, a * .9, None, 3); p.flow(q[:n], 11, .085, 6.5, BLUE, a * (g > .98))
        p.tag('long', p.S(3.7, -6.7)[0], fade(t, E['long'] + .8, E['filt'] - .1), E['long'] + .8); b = fade(t, E['weak'], E['filt'] - .1); [p.arrow(*p.S([y0, y0], [-.9, -.3]), BLUE, 13, b) for y0 in (5.4, 6.4, 7.4)]
    p.label('filt', (.15, 7.9, -.2), p.S(8.0, -2.7)[0], fade(t, E['filt'] + .5, E['end']), E['filt'] + .5); a = fade(t, E['out'], E['end'])
    if a > 0: [p.flow(p.S([y0, y0 + .1, y0], [-1.5, -.6, 1.2]), 5, .5, 8, BLUE, a) for y0 in (4.9, 5.8, 6.7)]; p.tag('out', p.S(6.0, 2.0)[0], a, E['out'])
    a = fade(t, E['stay'], E['end'])
    if a > 0: [p.dot(p.S(y0, -1.62 + .07 * math.sin(t * 6 + y0 * 9))[0], 7, SOIL, a, 2.5) for y0 in np.arange(4.4, 8.4, .34)]; p.tag('stay', p.S(4.0, -4.2)[0], a, E['stay']); p.line([p.S(4.4, -3.6)[0], p.S(5.2, -1.75)[0]], NAVY, 4, a, None, 4)
