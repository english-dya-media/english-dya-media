"""How do you cross under a river? Horizontal directional drilling: steer, ream, pull back."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
from scipy.interpolate import PchipInterpolator as PC
FILE = '24_directional_drilling'; SEED = 24; FLOOR = -2.8; TITLE_FRONT = True; TOPFADE = (298, 346)
YL, YH, W, ZB, BED = -12.4, 12.4, 12.6, -9.8, -2.7
bed = lambda y: np.interp(np.abs(np.asarray(y, float)), [0, 3.4, 4.6, 5.8, 13], [BED, BED, BED + .6, .55, .55]); l1 = lambda y: -7.4 + .2 * np.sin(np.asarray(y) * .6 + 1)
_P = np.array([(-10.4, .85), (-8.3, -.55), (-5.6, -2.55), (-2.8, -4.25), (0., -4.85), (2.8, -4.4), (5.6, -2.85), (8.3, -.75), (10.2, .75)]); _y = np.linspace(_P[0, 0], _P[-1, 0], 300); _z = PC(_P[:, 0], _P[:, 1])(_y); _L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(_y), np.diff(_z)))]); LT = _L[-1]
def path_(s0, s1, n=60): s = np.linspace(max(0, s0), min(LT, s1), n) if s1 > s0 else np.array([s0, s0]); return np.stack([np.interp(s, _L, _y), np.interp(s, _L, _z)], -1)
LABELS = dict(rig=('Drill rig', 'navy'), head=('Slanted head', 'or'), spin=('Spin: goes straight', 'gr'), push=('Push only: it turns', 'red'), sig=('Signal', 'blue'), out=('Out on the other side', 'gr'), ream=('Wider cutter', 'or'), mud=('Drilling mud', 'or'), pipe=('The new pipe', 'blue'))


def timeline(s):
    s.shot('A', (-6, 0, -3), 32, 34, 22); s.shot('B', (0, -.45, -2.5), 24.0, 11, 9); s.shot('C', (0, -5.0, -2.5), 10.2, 8, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (.5, ZB)], 34, 1010)
    t = s.say("A new pipe has to cross this river. | No trench, | no divers, | no bridge.", .5); s.head('', 'How do you cross<br>under a river?', 0, t + .2)
    c = s.move('B', t + .2, 1.15); s.head('Step 1', 'Drill a thin hole', c - .3); t = s.say("On one bank, a rig drills a thin hole | at a shallow angle.", c - .1); s.ev(rig=c - .5, d1=s.cut(0) + .3); s.heads[-1][3] = t + .3
    c = s.move('C', t + .3, 1.0); s.head('The trick', 'A slanted head', c - .4); t = s.say("The drill head is slanted. | Spin it, and it goes straight. | Stop spinning and push, | and it turns.", c - .2); s.ev(slant=s.cut(0) + .2, spin=s.cut(1), push=s.cut(2), turn=s.cut(3)); s.heads[-1][3] = t + .4
    s.head('Where is it?', 'It sends a signal', t + .5); t = s.say("A transmitter behind the head | tells the crew where it is.", t + .55); s.ev(sig=s.cut(0)); s.heads[-1][3] = t + .3
    c = s.move('B', t + .3, 1.0); s.head('Step 2', 'Under and up again', c - .4); t = s.say("So the drill passes under the riverbed, | and comes up on the other side.", c - .3); s.ev(d2=s.cut(0) + .2); s.ev(up=s.E['d2'] + 2.9); t = max(t, s.E['up']); s.heads[-1][3] = t + .4
    s.head('Step 3', 'Pull back a wider cutter', t + .5); t = s.say("Then a wider cutter is pulled back, | and the hole grows.", t + .55); s.ev(ream=s.cut(0) + .3); t = s.say("Thick mud keeps it open, | and carries the soil out.", t + .4); s.ev(mud=s.cut(0)); s.ev(rend=s.E['ream'] + 4.3); t = max(t, s.E['rend']); s.heads[-1][3] = t + .3
    s.head('Step 4', 'Pull the pipe through', t + .4); t = s.say("At last, the whole pipe is pulled through, | in one long piece.", t + .45); s.ev(pull=s.cut(0) + .3); s.ev(pend=s.E['pull'] + 3.4); t = max(t, s.E['pend']); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.2); s.ev(end=c - .9); s.head('', 'The river<br>never noticed', c - .3); t = s.say("The river never even noticed.", c - .2, False); s.end = t + 1.9
    s.sound('water', .3, 3.8, -44); s.sound('drill', s.E['d1'], 2.4, -42); s.sound('drill', s.E['spin'], 1.4, -42); s.sound('drill', s.E['d2'], 2.9, -43); s.sound('drill', s.E['ream'], 4.2, -43); s.sound('water', s.E['mud'], 2.6, -43)
    for k in ('slant', 'push', 'sig', 'up'): s.sound('pop', s.E[k], 620, -30)


S1, S2 = 4.6, 7.0
def bore(t):
    """How far the pilot hole has got along the path."""
    return S1 * ez(t, E['d1'], 2.3) + (S2 - S1 - 1.0) * ez(t, E['spin'], max(.6, E['push'] - E['spin'] - .1)) + 1.0 * ez(t, E['push'], 1.6) + (LT - S2) * ez(t, E['d2'], 2.8)
def reamed(t): return LT * (1 - ez(t, E['ream'], E['rend'] - E['ream'] - .1))
def piped(t): return LT * (1 - ez(t, E['pull'], E['pend'] - E['pull'] - .1))
def tang(s): a, b = path_(s - .15, s + .15, 2); d = b - a; return d / (np.linalg.norm(d) + 1e-9), path_(s, s + 1e-6, 2)[0]


def build():
    global sec, ys, wat, rods, hole, pipe, head, reamer, rig, wk, items, gst, boat, coil, rollers, pits
    ys = np.unique(np.round(np.concatenate([grid(YL, -5.8, -3.4, 3.4, 5.8, YH, step=.45)]), 4)); mt = [C['topsoil'], C['soil'], C['clay']]; sec = Sec('ground', ys, crv(), mt, [C['grass'], C['sand2'], C['pav']], lambda x, y: np.where(np.abs(y) < 5.6, 1, np.where((np.abs(y) > 8.6) & (x > -4.5), 2, 0)), W=W, amp=0., seed=5, step=.8); c = crv(); c[0] = np.zeros(len(ys)); sec.set(c, dz=np.repeat(bed(ys)[None], sec.nx, 0)); wy = np.linspace(-5.4, 5.4, 50); wat = Water('river', wy, bed(wy) - .05, W - .02)
    n = 80; S = np.linspace(0, LT, n + 1); rods, hole, pipe = [], [], []
    for L, nm, r, m, x in ((rods, 'rd', .085, M['steel'], .10), (hole, 'hl', .46, C['slurry'], -.32), (pipe, 'pp', .30, C['blue'], .0)):
        for a, b in zip(S, S[1:]): p, q = path_(a, b, 2); o = rod(nm, r, m, 16); bar(o, (x, p[0] - .01, p[1]), (x, q[0] + .01, q[1])); L.append((o, (a + b) / 2, b - a))
    b = B(); b.cyl((0, 0, -1.25), (0, 0, -.40), .17, C['steel'], 20); b.cyl((0, 0, -1.02), (0, 0, -.74), .185, C['blue'], 20); q = .17; b.raw([(-q, -q, -.42), (q, -q, -.42), (q, q, -.42), (-q, q, -.42), (-q, -q, .12), (q, -q, .12), (q, -q * .55, .12), (-q, -q * .55, .12)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)], C['grout']); head = b.build('head')
    b = B(); b.cyl((0, 0, -.55), (0, 0, .25), .30, C['grout'], 20, .52); b.cyl((0, 0, .25), (0, 0, .60), .52, C['grout'], 20); [b.box((.50 * math.cos(q), .50 * math.sin(q), z), (.16, .16, .16), C['navy']) for i, z in enumerate((-.1, .15, .40)) for q in np.arange(i * .3, 6.28, math.pi / 4)]; reamer = b.build('reamer'); rig = AnchorRig('hdd'); wk = [worker(f'w{k}', k) for k in range(3)]; boat = tug('boat', 'yellow'); pits = [B().box((0, 0, 0), (1.6, 1.1, .05), C['slurry']).build('pit') for _ in range(2)]; [setattr(o, 'location', (-.45, y, .575)) for o, y in zip(pits, (-9.95, 9.85))]
    coil = rod('cl', .30, C['blue'], 18); rollers = [B().cyl((-.45, 0, 0), (.45, 0, 0), .16, C['yellow'], 14).build('rl') for _ in range(2)]; [setattr(o, 'location', (0, y, .72)) for o, y in zip(rollers, (10.9, 12.0))]
    for x, y, k, s_ in ((-6.2, -10.6, 'a', .56), (-9.8, -8.6, 'c', .5), (-10.8, -11.4, 'f', .62), (-7.4, 9.6, 'b', .6), (-10.6, 11.0, 'a', .6), (-9.4, 7.4, 's', .8), (-7.4, -7.2, 't', .8)): plant(k, x, y, .55, s_)
    h = house('h', 4.2, 3.6, 2.6, 'cream', 'roof'); h.location = (-5.6, 10.3, .55) if False else (-10.2, 9.0, .55); items = []
    gst = stones(40, YL + .3, YH - .3, ZB + .4, -.2, lambda y, z: z < float(bed(y)) - .6 and abs(z - float(l1(y))) > .3 and np.abs(np.hypot(_y - y, _z - z)).min() > .75, None, (.12, .34), .9)


def crv(): T = bed(ys); return [T, np.where(np.abs(ys) < 5.4, T - .03, T - .28), np.minimum(T - .4, l1(ys)), np.full(len(ys), ZB)]
def place(o, s, x, spin=0., off=0.): d, p = tang(s); o.matrix_world = Matrix.Translation((x, p[0] + d[0] * off, p[1] + d[1] * off)) @ Matrix.Rotation(math.atan2(-d[0], d[1]), 4, 'X') @ Matrix.Rotation(spin, 4, 'Z')


def pose(t):
    s, r, q = bore(t), reamed(t), piped(t); dr = E['d1'] < t < E['ream'] + 9e9
    for o, m, L in rods: vis(o, (m < s and t < E['ream']) or (t >= E['ream'] and m < (r if t < E['pull'] else q)))
    for o, m, L in hole: vis(o, t > E['ream'] and m > r)
    for o, m, L in pipe: vis(o, t > E['pull'] and m > q)
    spin = 7.5 * (min(t, E['d1'] + 2.3) - E['d1']) if t < E['spin'] else 7.5 * (min(t, E['push'] - .1) - E['spin']) if t < E['d2'] else 7.5 * (t - E['d2'])
    if E['slant'] - 2.2 < t < E['spin'] or E['push'] - .1 <= t < E['d2']: spin = 0.
    vis(head, E['d1'] - .2 < t < E['ream']); place(head, max(s, .3), .10, spin); on = E['ream'] - .3 < t < E['pend'] + .05; vis(reamer, on and (r > .2 or t > E['pull'] - .4)); sr = r if t < E['pull'] - .4 else q; place(reamer, min(max(sr, .3), LT - .02), .02, t * 5)
    k = pop(t, E['rig'], .45) * (1 - ez(t, E['end'] - .1, .5)); rig.pose(-.45, -12.1 + .25, .57, math.pi / 2, .52); machine(rig.root, k * .80); [kit.grow(o, k) for o in pits]
    cp = t > E['rend'] - .4 or t < E['rig'] * 0; bar(coil, (0, 10.1, .84), (0, YH - .02, .95), cp and t < E['end'] + 9); [kit.grow(o, pop(t, E['rend'] - .5, .35)) for o in rollers]; d, p = tang(max(s, .2)); wy = min(-6.3, p[0])
    for i, (o, x, y, a, b) in enumerate(((wk[0], -2.2, -8.9, E['rig'], E['end']), (wk[1], -.7, -6.5, E['slant'] - .6, E['d2'] + .4), (wk[2], -1.9, 8.6, E['d2'] + .8, E['end']))): kit.grow(o, 1.15 * inout(t, a, b, .35, .3)); o.location = (x, y, .57); o.rotation_euler.z = (1.2, .5, -1.0)[i]
    boat.location = (-6.5, -2.2 + .35 * math.sin(t * .35), -.20 + .03 * math.sin(t * 2)); boat.rotation_euler.z = math.pi / 2; kit.grow(boat, .8)


def overlay(p):
    t = p.t; s, r, q = bore(t), reamed(t), piped(t); d, P = tang(max(s, .2)); nrm = np.array([-d[1], d[0]])
    p.lab('rig', (.2, -11.2, 1.9), (-8.4, 4.0), E['rig'] + .5, E['spin'] - 1.2); p.lab('head', (.25, *(P + d * -.12)), (P[0] + 1.9, P[1] - 1.7), E['slant'], E['spin'] + .05)
    a, b = E['spin'], E['push'] - .05; f = fade(t, a, b)
    if f > 0:
        c0 = P - d * .75; th = np.linspace(.4, 5.4, 40) + t * 0; q_ = [c0 + nrm * .62 * math.cos(v) + d * .24 * math.sin(v) for v in th]; p.curve(p.S([v[0] for v in q_], [v[1] for v in q_], .3), GR, 13, f, 2.6); e = P + d * .35; p.arrow(*p.S([e[0], e[0] + d[0] * 1.5], [e[1], e[1] + d[1] * 1.5]), GR, 16, f)
    p.tg('spin', (-3.2, -.45) if False else (-3.0, -5.4), a + .1, b); a, b = E['push'], E['sig'] - .1; f = fade(t, a, b)
    if f > 0: m = path_(s + .3, s + 2.7, 30); g = eo(t, a + .3, 1.0); p.curve(p.S(m[:, 0], m[:, 1])[:max(3, int(30 * g))], RED, 16, f); e = P - d * 1.9; p.arrow(*p.S([e[0], e[0] + d[0] * 1.0], [e[1], e[1] + d[1] * 1.0], .3), RED, 16, f)
    p.tg('push', (-3.0, -5.6), a + .1, b); a, b = E['sig'], E['d2'] + .3; f = fade(t, a, b); c0 = P - d * .88; p.waves((.2, c0[0], c0[1]), f, BLUE, 190, .55, 3); p.tg('sig', (P[0] + 1.5, P[1] - 1.5), a + .1, b)
    m = path_(s + .2, LT, 60); f = fade(t, E['d1'] - .3, E['up'] - .5, .5, .4) * (t < E['slant'] - .4 or t > E['d2'] - .6); p.line(p.S(m[:, 0], m[:, 1]), WH, 5, f * .9, (13, 13), 0)
    p.tg('out', (7.8, 3.0), E['up'] - .3, E['ream'] + .5); dr, Pr = tang(min(max(r, .3), LT - .1)); p.lab('ream', (.4, Pr[0], Pr[1]), (Pr[0] + .6, max(-8.8, Pr[1] - 2.2)), E['ream'] + .4, E['mud'] + .2)
    f = fade(t, E['ream'] + .4, E['pull'] + .6, .4, .4)
    if f > 0 and r < LT - 1: m = path_(r, LT, 90); p.flow(p.S(m[:, 0], m[:, 1], .35), max(4, int(16 * (LT - r) / LT)), .16, 8, (.52, .36, .22), f)
    p.tg('mud', (3.4, -6.9), E['mud'] + .1, E['pull'] - .1); m = path_(LT * .5, LT * .5 + .1, 2)[0]; p.lab('pipe', (.35, 5.9, float(np.interp(5.9, _y, _z))), (4.4, -6.2), E['pull'] + 1.4, E['end'] + .1)
