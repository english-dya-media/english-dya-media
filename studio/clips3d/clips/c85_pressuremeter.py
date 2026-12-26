"""Pressuremeter: clean hole, rubber tube goes down, water swells it, ground pushes back like a spring, then gives way; two numbers, stiff and strong; tested where it lies; every meter."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['pit'] = flat('c_pit', '#4a5264', .9); C['rub_'] = flat('c_rubr', '#d8432e', .55)
else: from ov import *
FILE = '85_pressuremeter'; SEED = 85; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.4; H0, LT = 9.2, 2.9; D1, D2 = 4.0, 7.2; RB, RT = .60, .50; ZL = (-2.6, -6.4)
LABELS = dict(hole=('A clean hole', 'navy'), tube=('Rubber tube', 'red'), swell=('It swells', 'red'), push=('The ground pushes back', 'or'), px=('Pressure', 'a'), py=('Size of the tube', 'a'), stiff=('How stiff', 'gr'), strong=('How strong', 'red'), core=('Falls apart on the way up', 'red'), here=('Tested where it lies', 'gr'), every=('Every meter', 'or'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.6, -3.9, 8.2), (0, -1.0, 11.0), top=[(-1, 0, 6.0)], cy=1090)
    t = hook(s, "They put a balloon into this hole, | and blow it up. | Then they know how strong the ground is.", 'A balloon<br>in the ground')
    t = beat(s, t, 'First', 'A clean hole', "First, somebody drills a clean hole. | Then a rubber tube goes down, | about as long as your arm.", hole=(0, .2), tube=(1, .1)); t = max(t, s.E['tube'] + 1.9)
    t = beat(s, t, 'Then', 'Blow it up', "Water goes in, step by step. | The tube swells, | and pushes against the ground.", 'B', swell=(1, 0)); t = max(t, s.E['swell'] + 1.6)
    t = beat(s, t, 'The ground answers', 'First slow, then fast', "At first, the ground pushes back like a spring. | Then it gives way, | and the tube just keeps growing.", push=(0, 0), give=(1, 0)); t = max(t, s.E['give'] + 2.8)
    t = beat(s, t, 'Two numbers', 'Stiff and strong', "The straight part tells you how stiff the ground is. | The end tells you how strong it is.", stiff=(0, .1), strong=(1, 0)); t = max(t, s.E['strong'] + 1.6)
    t = beat(s, t, 'The big plus', 'Nothing gets lost', "Some sands and soft rocks fall apart | before they reach the lab. | Here, they are tested where they lie.", 'C', core=(1, -.6), here=(2, 0)); t = max(t, s.E['here'] + 1.5)
    t = beat(s, t, 'And then', 'One meter down', "Then the tube goes one meter deeper, | and it starts again.", 'A', every=(0, .4)); t = max(t, s.E['every'] + 2.6)
    close(s, t, "One balloon, one hole, | and you know what the ground will do.", 'Tested<br>where it lies')
    pops(s, 'hole tube swell push stiff strong core here every'); s.sound('drill', s.E['hole'] - .1, 1.4, .20); s.sound('water', s.E['swell'] - 1.0, 2.2, .20); s.sound('water', s.E['give'], 2.4, .20); s.sound('water', 1.2, 2.4, .16)


def st():
    """(hole depth, depth of the tube's lower end, swelling 0..1)."""
    if HK(.0): return H0, D1 + LT / 2, .12 + .8 * Z(1.3, 2.0) * (1 - Z('rew-.4', .4))
    if not ON('tube'): return H0 * Z('hole-.1', 1.4), -3.4, 0.
    if not ON('core-.5'):
        d = mix(-3.4, D1 + LT / 2, Z('tube', 1.6)); q = .10 * Z('swell-.9', .8) + .14 * Z('swell', 1.2) + .14 * Z('push', 2.4) + .62 * Z('give', 2.4); return H0, d, q
    if not ON('every-.2'): return H0, D1 + LT / 2, 1. - Z('here+99', 1)
    k = Z('every-.2', .6); d = mix(D1, D1 + 1.5, Z('every+.4', .7)); q = (1 - k) + .8 * Z('every+1.4', 1.4) * (1 - Z('end+.6', .6)); return H0, d + LT / 2, q
prof = lambda u: sms(.10, .34, u) * (1 - sms(.66, .90, u))


def build():
    global G, hole, tb, S, rods, bit, rig, ctl, ppl, rp, crn, crs
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(ZL[0]), wave(ZL[1], .12)], ['fill', 'sand', 'sand2'], ZB, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 5.4) & (x > -7), 1, 0)); G.stones(40, lambda y, z: abs(y) < 2.0, (.10, .28)); hole = B().box((.004, 0, -.5), (.02, 2 * RB, 1), C['pit']).build('hole')
    n, m = 44, 40; V = []; F = []
    for i in range(n + 1): u = i / n; V += [(RT * .96 * math.cos(a), RT * .96 * math.sin(a), LT * u) for a in np.linspace(0, 2 * math.pi, m, endpoint=False)]
    F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)]; tb = add('tb', nmesh('tb', V, F, [C['rub_']], None, True)); S = Soft(tb); b = B()
    for z0, z1 in ((-.32, .30), (LT - .30, LT + .32)): b.cyl((0, 0, z0), (0, 0, z1), RT + .02, M['galv'], 36)
    b.cyl((0, 0, -.62), (0, 0, -.32), .12, M['galv'], 30, RT); caps = b.build('caps', tb); rods = rod('rods', .11, M['galv'], 14); bit = B().cyl((0, 0, 0), (0, 0, .55), RB - .06, C['yellow'], 28).build('bit'); rig = rigonly(); ctl = B().box((0, 0, .55), (1.0, 1.5, 1.1), C['blue']).box((.52, -.3, .75), (.04, .5, .42), C['white']).cyl((.52, .38, .75), (.56, .38, .75), .20, C['white'], 22).build('ctl', None, .04); ppl = people(2); rp = rod('rp', .06, M['black'], 10)
    crn = halfcyl('crn', .42, 'soil2', 24); r = np.random.default_rng(5); crs = [B().box((0, 0, 0), (.16, .16, .13), C['sand2']).build(f'cr{i}', None, .03) for i in range(22)]
    for i, o in enumerate(crs): o['a'] = tuple(r.uniform(-1, 1, 3))
    for q in ('a -10.2 -8.8 .8', 'f -10.4 -6.2 .8', 's -6.0 8.8 .8', 't -10.4 8.2 .6'): x = q.split(); plant(x[0], float(x[1]), float(x[2]), 0, float(x[3]))


def pose(t):
    h, d, q = st(); G.cut(None, key=0); axis_(hole, h); on = ON('tube') or HK(.0); z0 = -d; tb.location = (.05, 0, z0); [vis(o, on) for o in (tb, *tb.children)]; k = .98 * q
    def f(V): u = V[:, 2] / LT; g = 1 + k * prof(u); V[:, 0] *= g; V[:, 1] *= g; return V
    S.move(f); drl = not on; bar(rods, (.05, 0, -h + .4 if drl else z0 + LT + .2), (.05, 0, 4.4 if drl else 2.2), (h > .05 and drl) or on); vis(bit, drl and h > .02); bit.location = (.02, 0, -h); rigpose(rig, -.9, 2.4, .02, -math.pi / 2, .58 * (1 if not HK(.0) and ON('rew') or HK(.3) else 0)); ctl.location = (-1.0, -3.0, .02); bar(rp, (-.6, -2.4, .9), (.05, -.05, 2.15), on); put(ppl[0], -2.0, -3.9, .02, .9, 1.15); put(ppl[1], -4.2, -5.0, .02, .4, 1.1)
    vis(crn, False)
    a = FD('core', 'every-.4', .3, .3); u = NOW[0] - T_('core')
    for i, o in enumerate(crs): p_ = o['a']; w = c01((u - .5) / 1.0); rr = .30 + .55 * w; o.location = (1.0 + .5 * p_[0] * rr, 4.3 + 1.25 * p_[1] * rr, 1.9 + 1.0 * (i / 22 - .5) * (1 - w) * 2 - 1.55 * w ** 2 + .25 * w * p_[2]); o.location.z = max(.12, o.location.z); o.rotation_euler = (2 * w * p_[0], 2 * w * p_[1], w); grow(o, 2.0 * a)


def overlay(p):
    t = p.t; h, d, q = st(); X = .3; zc = -d + LT / 2; r1 = RT * (1 + .98 * q); p.tg('hole', (3.6, -5.0), 'hole+.4', 'tube+.4'); p.lab('tube', (.5, .3, zc), (4.2, -3.2), 'tube+1.0', 'swell-.6')
    a = (FD('swell-.6', 'core-.5') if not HK() else FD(1.5, 'rew-.4')) + FD('every+1.6', 'end+.4')
    if a > 0:
        for sg in (-1, 1):
            for dz in (-.55, 0, .55): p.arrow(p.S(sg * (r1 + .12), zc + dz, X)[0], p.S(sg * (r1 + .75 + .5 * min(1, 2 * q)), zc + dz * 1.4, X)[0], RED, 13, a)
        for k in range(3): r_ = r1 + .35 + .45 * k; v = np.linspace(-1.05, 1.05, 24); [p.line(p.S(sg * r_ * np.cos(v), zc + (1.0 + .4 * k) * np.sin(v), .1), OR, 7, a * (.75 - .22 * k) * min(1, 3 * q + .2), None, 0) for sg in (-1, 1)]
    p.tg('swell', (3.4, -2.0), 'swell', 'push-.4'); p.tg('push', (.2, -7.3), 'push+.2', 'give-.1'); f = FD('push-.3', 'core-.5')
    if f > 0:
        g = p.plot(40, 432, 430, 372, f, 'px', 'py'); U = lambda s_: (.10 + .52 * s_ / .55 if s_ < .55 else .62 + .20 * (1 - math.exp(-(s_ - .55) * 6))); V = lambda s_: (.06 + .22 * s_ / .55 if s_ < .55 else .28 + .64 * ((s_ - .55) / .45) ** 1.25); s1 = .55 * Z('push', 2.4) + .45 * Z('give', 2.4); s_ = np.linspace(0, max(.01, s1), 70); P = g(np.array([U(v) for v in s_]), np.array([V(v) for v in s_])); p.line(P, NAVY, 8, f, None, 0); p.dot(P[-1], 11, RED, f)
        e = FD('stiff', 'core-.5'); s2 = np.linspace(.03, .53, 20); p.line(g(np.array([U(v) for v in s2]), np.array([V(v) for v in s2])), GR, 14, e, None, 0); p.tag('stiff', g(.36, .40), e, T_('stiff')); e = FD('strong', 'core-.5'); p.line(g(np.array([.835, .835]), np.array([.02, .98])), RED, 6, e, (12, 10), 0); p.tag('strong', g(.66, 1.02), e, T_('strong'))
    p.tg('core', (4.0, 4.0), 'core+.3', 'every-.4', 1.); p.tg('here', (-3.0, -4.4), 'here+.1', 'every-.4'); p.tg('every', (4.4, -5.6), 'every', 'end+.2'); [p.dot(p.S(1.15, -z, .1)[0], 9, OR, FD(f'every+{.12 * i:.2f}', 'end+.2')) for i, z in enumerate((2.5, 4.0, 5.5, 7.0, 8.5))]
