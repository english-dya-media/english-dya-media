"""What happens when you hammer a pile? Stress wave, soil pushed aside, set per blow, vibration, pressed or drilled instead."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '58_driven_pile'; SEED = 58; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, LP, WP = -10.2, 10.2, 12.4, -11.2, 11.4, .62; Z1, Z2 = -4.6, -8.0
LABELS = dict(ram=('Ram', 'navy'), wave=('Wave: 4 km per second', 'or'), aside=('Soil pushed aside', 'or'), dens=('Denser sand', 'gr'), easy=('Soft: a big step', 'or'), hard=('Firm: a few mm', 'gr'), ok=('Deep enough', 'gr'), shake=('Shaking', 'red'), press=('Pressed in: quiet', 'gr'), fill=('Soft ground', ''), sand=('Dense sand', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 20.8), (0, -7.4, 10.4), top=[(-1, 0, 9.0)], cy=1090)
    t = hook(s, "Bang. Bang. Bang. | Every blow drives this pile deeper. | But what happens down there?", 'What happens when<br>you hammer a pile?')
    t = beat(s, t, 'The blow', 'A wave runs down', "Each blow sends a wave through the pile. | It races down | at about four kilometers per second.", 'B', ram=(0, .1), wave=(1, 0))
    t = beat(s, t, 'At the tip', 'Soil moves aside', "At the tip, the soil has no choice. | It gets pushed aside, | and packed together.", 'C', aside=(1, 0), dens=(2, .1))
    t = beat(s, t, 'At first', 'Big steps', "In soft ground, | the pile drops a long way with every blow.", 'B', easy=(1, 0)); s.ev(go=s.E['easy'] - .9)
    t = beat(s, t, 'Then', 'Small steps', "Then it reaches firm ground, | and hardly moves at all: | just a few millimeters.", hard=(1, 0)); t = max(t, s.E['go'] + .62 * 12 + .3)
    t = beat(s, t, 'The sign', 'Deep enough', "That's the sign the crew is waiting for. | The pile is deep enough.", ok=(1, -.1))
    t = beat(s, t, 'The price', 'Noise and shaking', "But hammering is loud, | and it shakes the houses nearby. | So in cities, piles are often pressed in, | or drilled.", shake=(1, -.3), press=(2, 0))
    close(s, t, "The hammer doesn't just build the pile. | It tests it, | with every blow.", 'Every blow<br>is a test')
    for u in (.75, 1.35, 1.95): s.sound('rumble', u, .7, .42, 5)
    [s.sound('rumble', s.E['go'] + .62 * i + .30, .5, .30, 3) for i in range(12)]; s.sound('rumble', s.E['ram'] + .45, .8, .45, 6); s.sound('rumble', s.E['wave'] + .3, .6, .34, 4); pops(s, 'aside dens easy hard ok press'); [s.sound('rumble', s.E['shake'] + .62 * i, .6, .4, 5) for i in range(3)]


def blow(t0, dt=.62): u = (NOW[0] - t0) / dt; return int(math.floor(u)), u - math.floor(u)
def state():
    """(depth of the tip, ram height share 0..1, time since the last hit)."""
    t = NOW[0]
    if HK(-.05): i, f = blow(.40, .60); return 9.0 + .06 * min(max(0, i), 6), max(0, 1 - ((f - .55) / .42) ** 2) if .13 < f < .97 else 0, (f if f > .0 else 1) * .6
    if t < T_('ram') + .9: return mix(9.2, 4.3, Z('rew', .8)), (1 - ZI('ram+.1', .35)) if ON('ram-.6') else .9, max(0, t - T_('ram') - .45) if ON('ram+.45') else 9
    if t < T_('aside') - 1.4: h = ON('wave+.3'); return 4.3 + .3 * Z('wave+.3', .15), .9 * Z('ram+.9', .4) * (1 - ZI('wave', .3)) if not h else 0, t - T_('wave+.3') if h else 9
    if t < T_('go'): i, f = blow(T_('aside') - 1.4, .95); i = max(0, i); n = min(i, 3); return 4.6 + .45 * n + (.45 * ez(f, .52, .16) if i < 3 else 0), math.sin(math.pi * min(1, f / .52)) if i < 3 else 0, (f - .52) * .95 if f > .52 and i < 3 else 9
    i, f = blow(T_('go')); i = max(0, i); seq = [.60, .55, .5, .42, .34, .26, .18, .10, .06, .04, .03, .02]; tot = 5.95 + sum(seq[:min(i, 12)]) + (seq[i] * ez(f, .48, .16) if i < 12 else 0); r = math.sin(math.pi * min(1, f / .48)) if i < 12 else 0
    if ON('shake'): j, f2 = blow(T_('shake')); r = math.sin(math.pi * min(1, (1 - f2) / .9)) if j < 4 and NOW[0] < T_('press') else 0; return tot, r, f2 * .62
    return tot, r, (f - .48) * .62 if f > .48 and i < 12 else 9


def build():
    global G, pl, rig, ram, cap, hs, mast, prs
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(Z1), wave(Z2, .12)], ['clay', 'fill', 'sand2'], ZB, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 5.0) & (x > -8), 1, 0)); b = B(); b.box((.0, 0, LP / 2), (WP, WP, LP), C['conc']); b.raw([(-WP / 2, -WP / 2, 0), (WP / 2, -WP / 2, 0), (WP / 2, WP / 2, 0), (-WP / 2, WP / 2, 0), (0, 0, -.6)], [(1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], C['conc2']); [b.box((0, 0, z), (WP + .015, WP + .015, .05), C['red']) for z in np.arange(1, LP, 1.0)]; pl = b.build('pl')
    rig = rigonly(); ram = B().box((0, 0, .65), (.95, .95, 1.3), C['navy']).box((0, 0, 1.36), (.6, .6, .15), C['steel']).build('ram', None, .04); cap = B().box((0, 0, .16), (.86, .86, .32), C['yellow']).build('cap', None, .03); hs = house('hs', 4.8, 4.0, 2.7, 'cream', 'roof'); hs.location = (-4.2, 7.6, 0); prs = B().box((0, 0, .6), (2.0, 2.6, 1.2), C['green']).box((0, 0, 1.5), (1.4, 1.5, .8), C['white']).build('prs', None, .04)
    G.plants('a -10.6 -9.0 .6, f -9.6 -6.6 .6, s -4.6 -9.0 .7, t -10.8 5.0 .6'); G.stones(40, lambda y, z: abs(y) < 1.0, (.14, .40)); w = people(2); put(w[0], -1.0, -3.6, .02, .4, 1.15); put(w[1], -4.8, -5.6, .02, .4, 1.1)


def pose(t):
    d, r, s = state(); q = .06 * math.exp(-s * 9) * math.sin(s * 60); G.cut(lambda y: .16 * np.exp(-((np.abs(y) - .75) / .55) ** 2) * c01(d / 3)); pr = 0 if HK() else IO('press', 1e9, .4); pl.location = (0, 0, -d); top = LP - d; cap.location = (0, 0, top - .02); vis(cap, pr < .05); ram.location = (0, 0, top + .32 + 1.9 * r); grow(ram, 1 - pr); k = 1 - pr; rigpose(rig, -.02, 2.35, .02, -math.pi / 2, .62 * k); grow(prs, pr); prs.location = (0, 0, max(.1, top - 1.6)); hs.location.y = 7.6 + (q if ON('shake', 'press') else 0) * 1.6


def overlay(p):
    t = p.t; d, r, s = state(); top = LP - d; p.lab('ram', (.5, 0, top + 1.2), (-3.6, 7.0), 'ram-.2', 'aside-3.0', .3); X = .34
    f = FD('wave+.3', 'aside-.6', .05, .2) + FD('ram+.45', 'wave+.1', .05, .2)
    if f > 0 or s < .55: u = min(1, s / .55); z = mix(top, -d, u); g = (f if ON('rew', 'aside-.6') else .8) * (1 - .3 * u) * (s < .55); [p.line(p.S([-WP / 2, WP / 2], [z + .26 * j, z + .26 * j], X), OR, 13 - 3 * j, g, None, 0) for j in range(3)]
    p.tg('wave', (-4.9, 1.0), 'wave+.2', 'aside-3.0'); tip = -d - .3
    for i, (a, l) in enumerate(((-2.75, 1.1), (-2.2, 1.3), (-.95, 1.3), (-.4, 1.1))): q = np.array([math.cos(a), math.sin(a)]); p.ar((q[0] * .55, tip + .45 + q[1] * .5), (q[0] * (.55 + l), tip + .45 + q[1] * (.5 + l)), 'aside', 'easy-.6', OR, 15, .4)
    p.tg('aside', (0, tip - 2.0), 'aside+.1', 'dens'); f = FD('dens', 'easy-.6', .4, .3); r_ = np.random.default_rng(4)
    if f > 0: [p.dot(p.S(sg * (WP / 2 + .10 + abs(r_.normal()) * .55), tip + .5 + v * 3.0, .35)[0], r_.uniform(4, 8), (.86, .68, .40), f, 2) for sg in (-1, 1) for v in r_.uniform(0, 1, 60)]
    p.tg('dens', (0, tip - 2.0), 'dens+.1', 'easy-.6'); p.tg('fill', (-6.6, -2.6), 'easy-.4', 'ok'); p.tg('sand', (-6.6, -9.6), 'hard-.6', 'ok'); p.tg('easy', (4.6, -3.4), 'easy', 'hard-.5'); p.tg('hard', (4.4, -7.2), 'hard', 'ok'); p.ok((2.0, -9.2), 'ok', 'shake-.2', True, 40, .4); p.tg('ok', (5.2, -9.2), 'ok+.1', 'shake-.2')
    f = FD('shake', 'press', .1, .2); [p.waves((.1, 0, -d + 1.5), f, RED, 330, .8, 3)]; p.tg('shake', (6.4, -1.6), 'shake+.1', 'press'); p.tg('press', (-5.4, 4.8), 'press+.2', 'end')
