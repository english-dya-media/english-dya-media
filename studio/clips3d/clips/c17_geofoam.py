"""Can a road stand on foam? EPS geofoam embankment on soft clay."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '17_geofoam_road'; SEED = 17; FLOOR = -.6; TITLE_FRONT = True
YL, YH, W, ZB, DS = -10.8, 10.8, 13., -9.4, -7.3; HB, NR, BW = .75, 5, 2.4; HF = HB * NR; HT = HF + .72; w0, wt_ = 9.3, 5.3
l2 = lambda y: DS + .18 * np.sin(np.asarray(y) * .6 + 1)
def rows():
    """(row, y0, y1) of every foam block in the section, laid like bricks."""
    out = []
    for r in range(NR):
        h = 7.55 - .82 * r; o = (0 if r % 2 else BW / 2); e = [-h] + [q for q in np.arange(-12 + o, 12, BW) if -h + .55 < q < h - .55] + [h]; out += [(r, a, b) for a, b in zip(e, e[1:])]
    return out
LABELS = dict(foam=('Foam blocks', 'navy'), fill=('Heavy soil', 'red'), clay=('Soft clay', ''), sink=('Sinks', 'red'), w1=('1 m³ of soil', 'or'), k1=('about 1,900 kg', ''), w2=('1 m³ of foam', 'navy'), k2=('about 20 kg', ''), joint=('No long joints', 'gr'), slab=('Concrete slab', ''), mem=('Fuel-proof membrane', 'or'), up=('Water lifts', 'blue'), down=('Weight holds it', 'navy'))


def timeline(s):
    s.shot('A', (-6, 0, -2), 30, 36, 21); s.shot('B', (0, 0, -.9), 21.8, 13, 9)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1130)
    t = s.say("Under this highway | there is no rock and no soil. | There is foam.", .5); s.ev(hook=s.cut(2) - .1); s.head('', 'Can a road<br>stand on foam?', 0, t + .3)
    s.ev(rew=t + .3); c = s.move('B', t + .3, 1.15); s.head('The problem', 'Soil is heavy', c - .3); t = s.say("Soft clay sinks under weight. | And an embankment made of soil is very heavy.", c - .1); s.ev(names=c - .1, sink=s.cut(1) - .1); s.heads[-1][3] = t + .5
    s.ev(swap=t + .5); s.head('The idea', 'Take the weight away', t + .7); t = s.say("So engineers swap the soil for blocks of foam. | They weigh about one hundredth as much.", t + .8); s.ev(cube=s.cut(1) - .3); s.heads[-1][3] = t + .5
    s.ev(lay=t + .4); s.head('Build it', 'Laid like bricks', t + .5); t = s.say("The blocks are laid like bricks, | so the joints never line up.", t + .6); s.ev(joint=max(s.cut(1), s.E['lay'] + 2.4)); t = max(t, s.E['joint'] + 1.1); s.heads[-1][3] = t + .3
    s.head('Protect it', 'A lid on top', t + .4); t = s.say("A concrete slab spreads the load of the wheels, | and a membrane keeps out spilled fuel, | because gasoline dissolves foam.", t + .45); s.ev(slab=s.cut(0) - .1, mem=s.cut(1) - .1, road=s.cut(2) + .3); s.heads[-1][3] = t + .3
    s.head('One danger', 'Foam floats', t + .4); t = s.say("One thing to watch is water. | Foam floats, | so there must be enough weight on top | to hold it down.", t + .45); s.ev(flood=s.cut(0) - .1, up=s.cut(1) - .1, down=s.cut(2)); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.2); s.ev(end=c - .9); s.head('', 'Almost<br>weightless', c - .3); t = s.say("Sometimes the best fill | weighs almost nothing.", c - .25, False); s.end = t + 1.7
    s.sound('rumble', s.E['sink'], 1.8, .30); s.sound('water', s.E['flood'], 3.0, -40)
    for k in ('cube', 'joint', 'slab', 'mem', 'up', 'down'): s.sound('pop', s.E[k], 620, -30)
    for i in range(9): s.sound('pop', s.E['lay'] + .24 * i, 380, -37)


def soilk(t): return pop(t, E['rew'] + .35, .55) * (1 - ez(t, E['swap'], .55)) if t > E['rew'] else 0.
def sink(t): return ez(t, E['sink'], 1.7) * (1 - ez(t, E['swap'] + .1, .6))
def level(t): return 1.75 * ez(t, E['flood'], 1.6) * (1 - ez(t, E['end'] - .3, .7))
def edge(z): return w0 - (w0 - wt_) * z / HT
def prof(y): return np.clip((w0 - np.abs(y)) / (w0 - wt_), 0, 1) * HT


def build():
    global sec, ys, blocks, cover, soil, pave, slab, mem, wat, cars, cubes, wk, gst, rail
    ys = grid(YL, YH, step=.4); mt = [C['topsoil'], C['clay'], C['sand']]; sec = Sec('ground', ys, crv(np.zeros(len(ys))), mt, [C['grass']], None, W=W, amp=0., seed=5, step=.8); blocks = []; xs = np.arange(0, W, 1.62)
    for r, a, b in rows():
        q = B(); [q.box((-min(x + .81, (x + W) / 2) , 0, HB / 2), (min(1.60, 2 * (min(x + .81, (x + W) / 2) - x)) - .02, b - a - .035, HB - .03), C['white'] if (k + r) % 2 else C['ice']) for k, x in enumerate(xs)]; o = q.build('block', None, .02); o.location = (.03, (a + b) / 2, r * HB); blocks.append((o, r, (a + b) / 2))
    cover = []
    for s_ in (-1, 1):
        q = [(s_ * w0, 0)] + [(s_ * edge(HF + .02), HF + .02), (s_ * (7.55 - .82 * (NR - 1)), HF + .02)]
        for r in range(NR - 1, -1, -1): h = 7.55 - .82 * r; q += [(s_ * h, r * HB)]; r and q.append((s_ * (h + .82), r * HB))
        cover.append(extrude2('cover', q, .015, -W, 'soil', 'grass'))
    soil = extrude2('soil', [(-w0, 0), (w0, 0), (edge(HF + .22), HF + .22), (-edge(HF + .22), HF + .22)], .02, -W, 'fill', 'grass')
    slab = B().box((-W / 2 + .03, 0, HF + .11), (W, 2 * edge(HF + .1), .20), C['conc']).build('slab'); b = B(); e = edge(HF + .22)
    mem = B().box((-W / 2 + .045, 0, HF + .235), (W, 2 * edge(HF + .22), .07), C['grout']).build('mem'); zt = HF + .26
    b.raw([(x, y, z) for x in (.03, -W) for y, z in ((-edge(zt), zt), (edge(zt), zt), (wt_, HT - .12), (-wt_, HT - .12))], [(0, 1, 2, 3), (7, 6, 5, 4), (2, 6, 7, 3), (1, 5, 6, 2), (0, 3, 7, 4)], C['gravel']); b.box((-W / 2 + .03, 0, HT - .06), (W, 2 * wt_ - 1.0, .13), C['asph']); [b.box((-1.4 - 2.8 * k, 0, HT + .015), (1.5, .15, .03), C['line']) for k in range(4)]; [b.box((-W / 2 + .03, s_ * 4.45, HT + .012), (W, .12, .02), C['line']) for s_ in (-1, 1)]
    for s_ in (-1, 1): b.box((-W / 2 + .03, s_ * 5.0, HT + .62), (W, .08, .30), C['rail']); [b.box((x, s_ * 5.05, HT + .28), (.12, .10, .66), C['steel']) for x in np.arange(-.3, -W, -1.9)]
    pave = b.build('pave'); y = np.unique(np.round(np.concatenate([ys, np.linspace(-w0, -6, 12), np.linspace(6, w0, 12), [YL + .004, YH - .004]]), 4)); y = y[(y > YL) & (y < YH)]; wat = [Sec(f'w{i}', q, [0 * q + .02, 0 * q], [C['water']], [C['water']], None, W=W - .02, amp=.04, seed=3, x0=.028) for i, q in enumerate((y[y < -6.5], y[y > 6.5]))]
    cars = [toycar('c1', '#e8452f'), toycar('c2', '#2f7fc4', True)]; cubes = [B().box((0, 0, .5), (1, 1, 1), C['soil2']).build('cs', None, .05), B().box((0, 0, .5), (1, 1, 1), C['white']).build('cf', None, .05)]; wk = worker('wk', 1); [plant(k, x, y_, 0, s_) for x, y_, k, s_ in ((-11.8, -10.1, 'a', .5), (-6.4, 10.2, 's', .7), (-11.6, 10.1, 'b', .5), (-3.2, -10.3, 't', .7))]
    gst = stones(18, YL + .3, YH - .3, ZB + .35, DS - .35, lambda y, z: True, None, (.14, .36), .9)


def crv(T): return [T, T - .28, np.minimum(T - .5, l2(ys)), np.full(len(ys), ZB)]
def bowl(s): return -.95 * s * np.exp(-(ys / 8.0) ** 4)


def pose(t):
    s = sink(t); k = round(s, 4)
    if k != getattr(sec, 'key', None): sec.key = k; T = bowl(s); c = crv(T); c[0] = np.zeros(len(ys)); sec.set(c, dz=np.repeat(T[None], sec.nx, 0))
    hk = t < E['rew'] + .9; g0 = 1 - ez(t, E['rew'], .5); so = soilk(t); vis(soil, so > .02); soil.scale = (1, max(so, .02), max(so, .02)); soil.location.z = -.93 * s
    for i, (o, r, y) in enumerate(blocks):
        if hk: g = g0
        else: u = E['lay'] + .52 * r + .045 * (y + 8); g = pop(t, u, .3); o.location.z = r * HB + 1.5 * (1 - ez(t, u, .3))
        if hk: o.location.z = r * HB
        kit.grow(o, g)
    cv = g0 if hk else pop(t, E['road'] - .35, .5)
    for o, s_ in zip(cover, (-1, 1)): yscale(o, cv, s_ * w0)
    a = g0 if hk else ez(t, E['slab'], .7); yscale(slab, a); b = g0 if hk else ez(t, E['mem'], .8); yscale(mem, b)
    p_ = max(g0 if t < E['sink'] else 0, so) if t < E['swap'] + 1 else pop(t, E['road'], .5); vis(pave, p_ > .02); pave.scale = (1, max(p_, .02), max(p_, .02)) if p_ < .99 else (1, 1, 1); pave.location.z = -.93 * s + (HT * 0)
    for i, (o, y, v, x0) in enumerate(((cars[0], 2.2, 2.0, -9.), (cars[1], -2.2, -1.9, -4.5))): u = t if hk else (t - E['rew'] - 1.2) if t < E['swap'] + .5 else t - E['road'] - .7; x = x0 + v * (max(u, 0) % 6); drive(o, x, y, HT + .02 - .93 * s, W, 0 if v > 0 else math.pi, g0 if hk else ez(t, E['rew'] + 1.2, .4) * (1 - ez(t, E['swap'] - .3, .3)) if t < E['swap'] + .5 else ez(t, E['road'] + .6, .4), 2.4)
    L = level(t)
    if round(L, 3) != getattr(wat[0], 'key', None):
        wat[0].key = round(L, 3)
        for w_ in wat: b_ = np.minimum(prof(w_.ys), L) - .01; w_.set([np.full(len(w_.ys), L), b_])
    [vis(w_.o, L > .03) for w_ in wat]
    c = inout(t, E['cube'], E['lay'] - .05, .4, .3); kit.grow(cubes[0], 1.5 * c); cubes[0].location = (-.9, -3.6, 0); kit.grow(cubes[1], 1.5 * c); cubes[1].location = (-.9, 3.6, 2.02 + .06 * math.sin(t * 3)); cubes[1].rotation_euler.x = .03 * math.sin(t * 3); kit.grow(wk, 1.22 * c); wk.location = (-.9, 3.6, 0)


def overlay(p):
    t = p.t; s = sink(t); L = level(t)
    p.lab('foam', (.1, 1.8, 1.9), (0, -2.6), E['hook'], E['rew'] + .1); p.tg('clay', (-8.2, -4.6), E['names'], E['cube']); p.tg('fill', (0, 1.75 - .9 * s), E['names'] + .5, E['swap'] + .1)
    a = fade(t, E['sink'], E['swap'] + .1)
    if a > 0: g = eo(t, E['sink'], .8); [p.arrow(*p.S([y, y], [-1.05 - .9 * s, -1.05 - .9 * s - 1.5 * g]), RED, 18, a) for y in (-5.4, -1.8, 1.8, 5.4)]; y = np.linspace(-w0, w0, 40); p.line(p.S(y, 0 * y), WH, 5, a, (15, 12), 0); p.tag('sink', p.S(0, -4.3)[0], a, E['sink'] + .3)
    a, b = E['cube'] + .3, E['lay']; p.tg('w1', (-3.6, 3.95), a, b, -.9); p.tg('k1', (-3.6, 2.6), a + .15, b, -.9); p.tg('w2', (3.6, 6.05), a, b, -.9); p.tg('k2', (3.6, 4.7), a + .15, b, -.9)
    a = fade(t, E['joint'], E['slab'] + .1)
    if a > 0:
        for i, (r, y0, y1) in enumerate(rows()):
            if y1 < 7.55 - .82 * r - .1: p.glow(p.S([y1, y1], [r * HB + .05, (r + 1) * HB - .05]), GR, 7, a * eo(t, E['joint'] + .02 * i, .3))
    p.tg('joint', (0, HF + 1.0), E['joint'] + .2, E['slab'] + .05); p.lab('slab', (.1, -2.6, HF + .1), (-5.0, 5.8), E['slab'] + .35, E['road'] - .1); p.lab('mem', (.1, 2.4, HF + .24), (3.6, 6.6), E['mem'] + .4, E['road'] + .9)
    for y in (-5.2, -1.75, 1.75, 5.2): p.ar((y, -.35), (y, 1.35), E['up'], E['end'] + .1, BLUE, 19); p.ar((y * .72, HT + 2.35), (y * .72, HT + .25), E['down'], E['end'] + .1, NAVY, 19)
    p.tg('up', (0, -1.15), E['up'] + .2, E['end'] + .1); p.tg('down', (0, HT + 3.0), E['down'] + .2, E['end'] + .1)
