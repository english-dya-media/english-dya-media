"""Can a building sit still in an earthquake? Base isolation: rubber and steel bearings, moat, hospital."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['rub'] = flat('c_rub', '#2d2f33', .8)
else: from ov import *
FILE = '49_base_isolation'; SEED = 49; FLOOR = -2.2; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11., 11., 12.4, -7.6; YA, YB, HWB, D, HB = -5.4, 4.6, 3.0, 2.3, 1.25; P0, P1 = YB - HWB - .95, YB + HWB + .95; FR = 1.05
LABELS = dict(fix=('Fixed to the ground', 'navy'), whip=('Whips', 'red'), iso=('On rubber bearings', 'gr'), calm=('Hardly moves', 'gr'), rub=('Rubber', ''), st=('Steel plates', 'navy'), stiff=('Stiff from above', 'navy'), soft=('Soft sideways', 'gr'), gap_=('Free gap', 'or'), hosp=('Hospital: still working', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.0, 22.4), (4.6, -1.2, 8.4), top=[(-4, YA, 8.5), (-4, YB, 9)], cy=1060)
    t = hook(s, "Same earthquake, same street. | The left building whips around. | The right one hardly moves. | Why?", 'Can a building<br>ignore an earthquake?', wait=4.6)
    t = beat(s, t, 'Normally', 'Fixed to the ground', "Most buildings are tied to the ground. | When the ground jerks, | the top whips back and forth, | and walls and beams crack.", 'B', fix=(0, .2), q1=(1, -.1), whip=(2, 0), crack=(3, 0)); t += .4
    t = beat(s, t, 'The idea', 'Cut it loose', "The other one was cut loose from the ground. | It stands on thick bearings | of rubber and steel.", iso=(0, .3), look=(1, 0))
    t = beat(s, t, 'Look inside', 'Rubber and steel', "Thin steel plates lie between layers of rubber. | From above, that's stiff enough to carry the building. | But sideways, it's soft.", 'C', layers=(0, .3), stiff=(1, 0), soft=(2, -.1)); t += 1.4
    t = beat(s, t, 'In a quake', 'The bearings bend', "So when the ground jumps, | the bearings bend, | and the building stays calm.", 'B', q2=(0, -.1), bend=(1, 0), calm=(2, 0)); t += .8
    t = beat(s, t, 'It needs', 'Room to move', "It only needs a free gap all around, | so nothing gets in the way.", 'C', gapp=(0, .3))
    t = beat(s, t, 'Who needs it?', 'Hospitals', "That's why many hospitals stand on rubber. | They have to work right after the quake.", 'B', hosp=(0, .2), q3=(1, -.4)); t += .6
    close(s, t, "Don't fight the earthquake. | Let it pass below.", 'Let it<br>pass below')
    for k, d in (('q1', 4.4), ('q2', 4.0), ('q3', 2.6)): s.sound('rumble', s.E[k], d, .42)
    s.sound('rumble', .3, 4.0, .42); pops(s, 'fix iso layers stiff soft calm gapp hosp')


def quake():
    t = NOW[0]; w = lambda a, b: c01((t - a) / .5) * c01((b - t) / .7); E = CUR[0].E; return max(w(.25, E['rew'] - .1), w(E['q1'], E['crack'] + 1.6), .62 * w(E['soft'] + .1, E['soft'] + 2.0), w(E['q2'], E['calm'] + 1.8), w(E['q3'], E['q3'] + 3.0))
def g_(): return .34 * quake() * math.sin(2 * math.pi * FR * NOW[0])
def b_(): return .07 * quake() * math.sin(2 * math.pi * FR * NOW[0] - .8)
def sway(): return .95 * quake() * math.sin(2 * math.pi * FR * NOW[0] - 1.9)


def build():
    global G, ba, bb, baS, brg, bS, slabb, cov, amb, trs, roof
    ys = grid(YL, (P0,), (P1,), YH, step=.4); G = Ground(ys, W, [wave(-4.7)], ['soil', 'rock'], ZB, surf=lambda y: np.where((y > P0) & (y < P1), -D, 0), skin=lambda y: np.where((y > P0) & (y < P1), .02, .28), tops=['grass', 'conc2', 'pav'], topm=lambda x, y: np.where((y > P0) & (y < P1), 1, np.where((np.abs(y - YA) < 4.4) | (y > P0 - 1.2) & (y < P1 + .9), 2, 0)))
    ba = tower('ba', 6.6, 5.6, 7.4, 'terra', 5, 4, 4, 'slate', hut=False); ba.location = (-3.45, YA, .02); baS = Soft(ba); slab('fa', YA - 3.0, YA + 3.0, -.9, .03, 'conc2', .03, -7.0).parent = G.o
    bb = tower('bb', 6.6, 5.6, 7.4, 'cream', 5, 4, 4, 'slate', hut=False); b = B(); b.box((0, 0, -.28), (7.0, 6.2, .56), C['conc2']); s_ = b.build('sl', bb); b = B(); b.box((3.36, 0, 6.35), (.08, 1.9, 1.9), C['blue']); [b.box((3.42, q, 6.35), (.06, .30, 1.3), C['white']) for q in (-.42, .42)]; b.box((3.425, 0, 6.35), (.06, .60, .28), C['white']); roof = b.build('sign', bb)
    brg = []; b = B(); n = 7; h = HB / n; b.cyl((0, 0, 0), (0, 0, .09), .62, C['steel'], 36); b.cyl((0, 0, HB - .09), (0, 0, HB), .62, C['steel'], 36)
    for k in range(n): z = k * h; b.cyl((0, 0, z + .02), (0, 0, z + h - .035), .50, C['rub'], 36); b.cyl((0, 0, z + h - .035), (0, 0, z + h + .02), .505, C['rail'], 36)
    q = b.build('br0'); brg.append(Soft(q)); q.location = (.0, 0, 0)
    for k in range(5): o = add(f'br{k + 1}', q.data.copy()); brg.append(Soft(o))
    for k, S in enumerate(brg): S.o.location = (-.45 if k < 3 else -6.0, YB + (-2.3, 0, 2.3)[k % 3], -D)
    cov = [B().box((-W / 2 + .02, 0, 0), (W, 1.15, .07), C['steel']).build('cv') for _ in range(2)]; amb = toycar('amb', '#fafafa', True); b = B(); [b.box((-.4, q * .985, 1.25), (3.4, .03, .24), C['blue']) for q in (-1, 1)]; b.box((.7, 0, 2.2), (.3, 1.2, .16), C['blue']); b.build('ac', amb); G.stones(30, lambda y, z: P0 - .5 < y < P1 + .5 and z > -D - .4, (.14, .36)); trs = G.plants('a -10.4 -9.6 .6, f -9.8 0.0 .6, s -5.0 -.3 .6, a -10.6 9.8 .6')
    for o in trs: o.parent = G.o


def shear(k, h):
    def f(V): u = np.clip(V[:, 2] / h, 0, 1); V[:, 1] += k * (u * u * (3 - 2 * u) * .35 + .65 * u); return V
    return f


def bendf(k, h, q=1.25):
    def f(V): u = np.clip(V[:, 2] / h, 0, None); V[:, 1] += k * u ** q; V[:, 2] -= .5 * k * k / h * u; return V
    return f


def pose(t):
    g, b, s = g_(), b_(), sway(); G.o.location.y = g; ba.location.y = YA + g; baS.move(bendf(s, 7.4)); bb.location = (-3.45, YB + b, -D + HB + .56)
    for S in brg: S.o.location.y = S.o.location.y * 0 + YB + (-2.3, 0, 2.3)[int(S.o.name[2:].split('.')[0]) % 3] + g; S.move(shear(b - g, HB))
    for i, o in enumerate(cov): o.location = (0, (P0 + .48 + g) if i == 0 else (P1 - .48 + g), .05); vis(o, True)
    k = 0 if HK() else POP('hosp', .5); put(amb, -1.1, -.35 + g, .02, math.pi / 2 * 0, k * .9)


def overlay(p):
    t = p.t; g, b, s = g_(), b_(), sway(); q = quake(); p.tg('fix', (YA, -1.7), 'fix', 'iso-.3'); p.tg('whip', (YA, 9.4), 'whip', 'iso-.4')
    f = q * (FD('q1', 'iso') + (1 if HK(0) else 0) + FD('q2', 'gapp') + FD('q3')); f = min(1, f); sg = 1 if math.cos(2 * math.pi * FR * t) > 0 else -1; [p.arrow(*p.S([y - sg * 1.0, y + sg * 1.0], [-6.2, -6.2]), RED, 20, f * abs(math.cos(2 * math.pi * FR * t)) ** .5) for y in (-7, 0, 7)]
    f = FD('whip', 'iso-.3') * 1.; y = YA + g + s * 1.0; f > 0 and p.glow(p.S([YA + g - 2.8 + s * u ** 1.25 for u in np.linspace(0, 1, 12)], np.linspace(0, 7.3, 12)), RED, 7, f)
    f = FD('crack', 'iso-.3', .1, .3); [p.crack(p.S([YA + dy + g + s * .3, YA + dy + .5 + g + s * .3, YA + dy + .35 + g + s * .3, YA + dy + 1.0 + g + s * .3], [z + .9, z + .6, z + .35, z], -.12), eo(t, T_('crack') + .15 * i, .5), f, NAVY, 6) for i, (dy, z) in enumerate(((-2.6, .6), (1.4, .8), (-.6, 2.2)))]
    p.tg('iso', (YB, 9.4), 'iso', 'layers-.6'); [p.ring((.3, YB + d, -D + .6), FD('look', 'layers-.6'), 44, GR, 8) for d in (-2.3, 0, 2.3)]
    c = YB; p.lab('rub', (.12, c + .42 + g, -D + .53), (c + 2.6, -3.3), 'layers+.2', 'stiff'); p.lab('st', (.12, c - .44 + g, -D + .72), (c - 2.7, -3.3), 'layers+.5', 'stiff'); p.ars([((c + d, .1), (c + d, -.55)) for d in (-2.3, 0, 2.3)], 'stiff', 'soft-.1', NAVY, 20); p.tg('stiff', (c, .9), 'stiff+.1', 'soft-.1'); p.tg('soft', (c, .9), 'soft+.1', 'q2-.4')
    p.tg('calm', (YB, 9.4), 'calm', 'gapp-.4'); p.ok((YB + 4.3, 7.6), 'calm+.2', 'gapp-.4', True, 36); a, b_2 = 'gapp', 'hosp-.4'
    for y0, y1 in ((P0 + g, YB - 3.1 + b), (YB + 3.1 + b, P1 + g)): p.poly(p.S([y0, y1, y1, y0], [-D, -D, -.05, -.05]), OR, .45, OR, 5, FD(a, b_2))
    p.lab('gap_', (.1, P1 - .5, -1.0), (c + 1.8, 1.2), 'gapp+.2', b_2); p.tg('hosp', (YB - .6, 9.4), 'hosp', 'end+.1')
