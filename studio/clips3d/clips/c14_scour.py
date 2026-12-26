"""Why do bridges fall in floods? Scour at a pier, undermining, refill, piles and riprap."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '14_bridge_scour'; SEED = 14; FLOOR = -5.; TITLE_FRONT = True
YL, YH, W, ZB, BED = -11., 11., 14., -12.8, -4.2; F0, F1, PT = -5.95, -4.95, 4.1; WB = 11.4; FL = 1.7
l1 = lambda y: -8.6 + .2 * np.sin(np.asarray(y) * .6 + 1)
LABELS = dict(flood=('Flood', 'blue'), dive=('Water dives down', 'red'), hole=('Scour hole', 'red'), foot=('Footing', ''), empty=('Nothing underneath', 'red'), loose=('Loose refill', 'or'), piles=('Deep piles', 'gr'), rock=('Heavy stones', 'navy'), sonar=('Sonar', 'blue'), nosee=('Hidden', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, -3), 30, 36, 20); s.shot('B', (0, -.4, -2.6), 21.0, 13, 8); s.shot('C', (0, -1.2, -2.1), 15.0, 11, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (1.7, ZB)], 34, 1050)
    t = s.say("This bridge was built for heavy trucks. | The flood goes for its feet.", .5); s.ev(rise=s.cut(1) - .5); s.head('', 'Why do bridges<br>fall in floods?', 0, t + .2)
    c = s.move('C', t + .2, 1.15); s.head('The cause', 'Water dives down', c - .3); t = s.say("Fast water hits the pier, | dives down, | and curls around its base.", c - .1); s.ev(hit=s.cut(0) - .2, dive=s.cut(1) - .1, curl=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Scour', 'The sand is dug away', t + .4); t = s.say("It digs out the sand, grain by grain. | Engineers call it scour.", t + .45); s.ev(dig=s.cut(0), name=s.cut(1)); t = s.say("The hole is deepest | when the flood is at its worst, | and nobody can see it.", t + .4); s.ev(deep=s.cut(0), nosee=s.cut(2)); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.0); s.head('Undermined', 'The pier goes', c - .4); t = s.say("Dig below the footing, | and the pier has nothing to stand on.", c - .3); s.ev(under=s.cut(0) - .4, fall=s.cut(1) + .55); s.heads[-1][3] = t + 1.0
    s.ev(rew=t + 1.0); s.head('After the flood', 'The hole hides itself', t + 1.5); t = s.say("And when the water drops, | loose sand fills the hole again, | and hides the damage.", t + 1.6); s.ev(drop=s.cut(0) - .1, fill=s.cut(1) - .1); s.heads[-1][3] = t + .4
    s.ev(clean=t + .4); s.head('The cure', 'Go deeper', t + .6); t = s.say("The cure is depth. | Piles that reach far below the deepest scour, | and heavy stones around the pier.", t + .7); s.ev(piles=s.cut(1) - .2, rock=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('And then', 'Check it', t + .4); t = s.say("After every flood, | sonar and divers check the riverbed.", t + .45); s.ev(boat=s.cut(0), sonar=s.cut(1)); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9); s.head('', 'Look under<br>the water', c - .3); t = s.say("Water brings down more bridges | than traffic does.", c - .25, False); s.end = t + 1.7
    s.sound('water', s.E['rise'], 3.2, -36); s.sound('rain', .3, 4.4); s.sound('water', s.E['dig'], 5.0, -40); s.sound('rumble', s.E['fall'], 2.2, .42, 10); s.sound('water', s.E['fall'] + .3, 1.8, -34); s.sound('rumble', s.E['rock'] + .3, .9, .2)
    for k in ('dive', 'dig', 'piles', 'boat', 'sonar'): s.sound('pop', s.E[k], 620, -30)


def level(t): return FL * ez(t, E['rise'], 1.6) * (1 - ez(t, E['drop'], 1.5))
def scour(t):
    """Depth share of the hole (1 = far below the footing) and share of loose refill."""
    a = .34 * ez(t, E['dig'], 2.2) + .26 * ez(t, E['deep'], 2.0) + .40 * ez(t, E['under'], 1.1); return a * (1 - ez(t, E['clean'], .7)), ez(t, E['fill'], 1.6) * (1 - ez(t, E['clean'], .7))
def fall(t): return ei(t, E['fall'], 1.0) * (1 - ez(t, E['rew'], .7))
def hole(y, s): y = np.asarray(y, float); d = 3.15 * s; a = np.where(y < -1.9, 1 - (-1.9 - y) / (d * 1.55 + .01), np.where(y < .5, 1, 1 - (y - .5) / (d * 1.25 + .01))); q = np.clip(a, 0, 1); return -d * q * (2 - q) * np.interp(y, [-2., -1.9, 2.4], [1, 1, .74]) + .5 * s * np.exp(-((y - 6.6) / 1.5) ** 2)


def build():
    global sec, ys, wat, pier, deck, deckb, far, piles, rocks, trk, car, boat, refill, gst, bank
    ys = grid(YL, -6.8, 5., YH, step=.22); mt = [C['sand2'], C['sand'], C['clay']]; xs = list(np.arange(0, 6.1, .5)) + list(np.arange(6.8, WB, .8)) + [WB, WB + .5, WB + 1.0, W]
    sec = Sec('ground', ys, crv(np.full(len(ys), BED)), mt, [C['sand2'], C['grass']], lambda x, y: np.where(x < -WB - .4, 1, 0), W=W, amp=0., seed=5, xs=xs); wy = np.linspace(YL + .004, YH - .004, 56); wat = Sec('water', wy, [0 * wy, 0 * wy + BED - .05], [C['water']], [C['water']], None, W=WB + .95, amp=.07, seed=3, x0=-.006, step=.5)
    refill = Dyn('refill', strip2(np.full(90, BED), np.full(90, BED)), [(i, i + 1, 90 + i + 1, 90 + i) for i in range(89)], [C['fill']])
    b = B(); b.box((-1.6, 0, (F0 + F1) / 2), (3.4, 5.0, F1 - F0), C['conc2']); b.box((-1.35, 0, (F1 + 3.2) / 2), (2.7, 2.7, 3.2 - F1), C['conc']); b.box((-1.35, 0, 3.65), (3.0, 6.0, .9), C['conc2']); pier = b.build('pier'); far = B().box((-9.2, 0, -.5), (2.4, 2.7, 9.2), C['conc']).box((-9.2, 0, 3.65), (2.8, 6.0, .9), C['conc2']).build('far')
    def span(n, x0, x1):
        b = B(); L = x0 - x1; xm = (x0 + x1) / 2; [b.box((xm, y, 4.5), (L, .7, .85), C['conc2']) for y in (-2.0, 0, 2.0)]; b.box((xm, 0, 5.08), (L, 7.4, .34), C['conc']); b.box((xm, 0, 5.28), (L, 6.4, .06), C['asph']); [b.box((xm, s_ * 3.5, 5.55), (L, .2, .7), C['conc2']) for s_ in (-1, 1)]; [b.box((x0 - 1.2 - 2.8 * k, 0, 5.325), (1.5, .14, .03), C['line']) for k in range(int(L / 2.8))]; return b.build(n)
    deck, deckb = span('deck', .02, -9.0), span('deckb', -9.1, -W); piles = [B().cyl((0, 0, 0), (0, 0, -1), .34, C['conc'], 20).build('pl') for _ in range(4)]; r = np.random.default_rng(5); rocks = pebbles(56, ((-.18, .16), (-5, 5), (0, 0)), (.72, 1.12), 7, 'rock')
    for i, o in enumerate(rocks): u = i % 28 / 27; o.location.y = (-5.4 + 3.75 * u) if i < 28 else (1.65 + 3.75 * u); o.location.x = r.uniform(-.25, .12); o['z'] = BED + (.08 if i % 2 else .46) - .12 * abs(u - .5)
    trk = Tipper('trk', M['blue'], M['orange']); car = toycar('car', '#e8452f'); boat = tug('boat')
    for x, y, k, s_ in ((-12.9, -9.4, 'a', .62), (-13.0, -5.8, 'c', .5), (-13.0, 6.0, 'b', .6), (-12.9, 9.5, 'f', .6), (-12.6, -7.8, 's', .7)): plant(k, x, y, 2.35, s_)
    gst = stones(34, YL + .3, YH - .3, ZB + .5, BED - .5, lambda y, z: abs(z - float(l1(y))) > .3 and not (abs(y) < 2.9 and z > F0 - .4), None, (.14, .40), .9)


def crv(T): return [T, np.minimum(T, BED - 1.3 + .1 * np.sin(ys)), np.minimum(T, l1(ys)), np.full(len(ys), ZB)]
def strip2(top, bot): y = np.linspace(-6.8, 5., 90); return np.concatenate([np.stack([np.full(90, .012), y, q], -1) for q in (top, bot)])


def pose(t):
    s, rf = scour(t); L = level(t); f = fall(t); k = round(s, 4), round(rf, 3)
    if k != getattr(sec, 'key', None):
        sec.key = k; h = hole(ys, s); T = BED + h * (1 - .92 * rf); x = -sec.xs; dx = np.exp(-(np.maximum(0, x - 2.2) / 1.5) ** 2); bk = 6.6 * sms(WB - .2, WB + .9, x); dz = BED + (T - BED)[None] * dx[:, None] + bk[:, None]; dz[0] = T; c = crv(BED + h); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz); wy = wat.ys
        y = np.linspace(-6.8, 5., 90); h2 = hole(y, s); refill.set(strip2(BED + h2 * (1 - .92 * rf), BED + h2 - .02 * 0)); vis(refill.o, rf > .02 and s > .05)
    k2 = round(L, 3), k
    if k2 != getattr(wat, 'key', None): wat.key = k2; wy = wat.ys; wat.set([np.full(len(wy), L), np.minimum(BED + hole(wy, s) * (1 - .92 * rf) - .05, L - .1)])
    th = R(11) * f; pv = Vector((0, .9, F0)); q = Matrix.Rotation(th, 3, 'X') @ (-pv); pier.location = (.03, pv.y + q.y, pv.z + q.z - 1.15 * f); pier.rotation_euler.x = th
    g = Matrix.Translation((-9.05, 0, 4.3)) @ Matrix.Rotation(-math.asin(min(.9, 2.35 * f / 9.05)) * -1, 4, 'Y') @ Matrix.Rotation(R(7) * f, 4, 'X') @ Matrix.Translation((9.05, -.0, -4.3)); deck.matrix_world = Matrix.Translation((0, -.9 * f, 0)) @ g
    p = ez(t, E['piles'], .9)
    for i, o in enumerate(piles): x, y = ((-.02, -1.75), (-.02, 0), (-.02, 1.75), (-2.6, 1.75))[i]; zspan(o, 0, 1, p > .01); o.location = (x, y, F0 + .05); o.scale = (1, 1, 5.7 * max(p, .01))
    for i, o in enumerate(rocks): u = c01((t - E['rock'] + .1 - .012 * i) / .5); vis(o, u > 0); o.location.z = o['z'] + 3.6 * (1 - u) ** 2; o.scale = (o['s'],) * 3
    hk = t < E['hit']; trk.pose(-15.5 + 2.6 * t, -1.6, 5.32, 0, 0, .8); d = abs(trk.root.location.x + W / 2) - (W / 2 - 4.6); machine(trk.root, (1 - c01(d / .8)) * .82 * (1 - ez(t, E['hit'] - .2, .3))); e = t - E['end']; drive(car, -11 + 1.7 * max(e, 0) if not hk else 0, 1.6, 5.32, W, 0, ez(t, E['end'], .4), 2.4)
    b = inout(t, E['boat'] - .1, 1e3, .4, .3); kit.grow(boat, .62 * b); u = max(0, t - E['boat']); boat.location = (-.75, -9.6 + min(5.2, 1.5 * u), -.12 + .03 * math.sin(t * 2.4)); boat.rotation_euler = (0, .02 * math.sin(t * 2), math.pi / 2)


def overlay(p):
    t = p.t; s, rf = scour(t); L = level(t); LT = (.80, .93, 1.)
    p.rain(fade(t, .1, E['hit'] - .2, .5, .5), (-W, 0, YL, YH), 8.6, lambda y: L, 110, 3)
    a = fade(t, E['rise'] + .3, E['drop'] + .3, .6, .6)                     # the current
    if a > 0:
        for i, z in enumerate((L - .5, L - 1.45, -1.0, -2.1, -3.2)): e = -1.55 - .12 * i; p.stream(p.S(np.linspace(YL, e, 20), np.full(20, z)), 4, .26 - .02 * i, 62, 5, LT, a * .95, i * .37); p.stream(p.S(np.linspace(1.7, YH, 20), np.full(20, z)), 4, .24 - .02 * i, 62, 5, LT, a * .8, i * .53)
    p.tg('flood', (-7.6, FL + .95), E['hit'], E['deep'])
    a = fade(t, E['dive'], E['fall'] + .1, .3, .3); h = -3.15 * s
    if a > 0:
        g = eo(t, E['dive'], .8); p.arrow(*p.S([-1.85, -1.85], [.7, mix(.7, BED + h * .55 + .75, g)]), RED, 17, a); g = eo(t, E['curl'], .8); c0 = (-2.75, BED + h * .75 + .72); an = np.linspace(-.5, -.5 - 4.9 * g, 34); r_ = .62 + .16 * s
        if g > .1: rot = .12 * math.sin(t * 5); p.curve(p.S(c0[0] + r_ * np.cos(an + rot), c0[1] + r_ * np.sin(an + rot)), RED, 13, a)
    p.lab('dive', (.1, -1.85, .2), (-6.0, .9), E['dive'] + .2, E['deep'] + .2)
    a = fade(t, E['dig'] + .2, E['fall'] + .2, .3, .3)                       # grains leave the hole
    if a > 0: q = [(-3.1, BED + h * .9), (-3.7, BED + h * .3 + .5), (-2.9, BED + 1.1), (-.2, BED + 1.0) if False else (2.6, BED + 1.3), (6.4, BED + .75)]; Y = np.interp(np.linspace(0, 4, 40), range(5), [v[0] for v in q]); Z = np.interp(np.linspace(0, 4, 40), range(5), [v[1] for v in q]); [p.flow(p.S(Y + .2 * i, Z + .24 * i), 8, .30 + .045 * i, 7, (.80, .62, .34), a, True, .29 * i) for i in range(4)]
    p.lab('hole', (.1, -3.1, BED + h * .8), (-6.8, -5.9), E['name'], E['under'] + .5); p.lab('foot', (.1, 1.7, -5.4), (5.4, -6.5), E['deep'] + .3, E['fall'] + .1)
    a = fade(t, E['nosee'], E['fall'] - .4); p.tg('nosee', (4.6, .6), E['nosee'], E['fall'] - .4)
    p.lab('empty', (.1, -1.3, F0 - .28), (-6.4, -8.0), E['under'] + .7, E['rew'] + .1); p.lab('loose', (.05, -2.9, BED - 1.2), (-7.2, -6.6), E['fill'] + .7, E['clean'] + .1)
    p.lab('piles', (.35, -1.75, -9.2), (-6.0, -10.4), E['piles'] + .6, E['end']); p.lab('rock', (.1, 3.6, BED + .25), (6.4, -6.3), E['rock'] + .5, E['end'])
    a = fade(t, E['sonar'], E['end'] + .1)
    if a > 0:
        q0 = p.px([(boat_x, min(-4.4, -9.6 + 1.5 * (t - E['boat'])), -.35)])[0]
        for k in range(3): u = (t * .8 + k / 3) % 1; an = np.linspace(-.52, .52, 18); r_ = u * 3.75 * 1080 / p.v[3] * p.z; q = np.stack([q0[0] + r_ * np.sin(an), q0[1] + r_ * np.cos(an)], -1); p.line(q, WH, 6, a * (1 - u) ** .6, None, 0)
        p.lab('sonar', (-.7, -4.4, .55), (-7.2, 2.4), E['sonar'], E['end'] + .1, -.7)
boat_x = -.7
