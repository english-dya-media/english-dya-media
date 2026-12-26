"""Concrete-faced rockfill dam: rock in rolled lifts, thin concrete face in strips, plinth on sound rock with waterstops, the lake presses the face on, a leak runs through the stones."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['rf'] = flat('c_rf', '#b7b1a4', .95, .16, 1.3, 0, .45, 4.5); C['rf2'] = flat('c_rf2', '#a9a396', .95, .16, 1.3, 0, .45, 4.5); STM = [flat(f'c_rs{i}', h_, .9, .12, 1.4) for i, h_ in enumerate(('#8f9298', '#c9c0ad', '#a8a49a'))]
else: from ov import *
FILE = '122_a_dam_of_stones_with_a_raincoat'; SEED = 122; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.4, 11.4, 12.4, -3.0; H, BC, SL, LK = 6.6, .55, 1.25, 5.6; B0 = BC + SL * H; NL = 8; TF = .30
def hw(z): return BC + SL * (H - z)
LABELS = dict(fill=('Rock, rolled layer by layer', 'or'), thru=('Lets water through', 'blue'), face=('Concrete skin: 40 cm', 'navy'), toe=('Concrete toe on solid rock', 'navy'), seal=('Rubber seals', 'gr'), lake=('The lake', ''), push=('Water presses it on', 'blue'), strip=('Strips that can move', 'navy'), leak=('A crack', 'red'), out=('Just runs out', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.0, 21.8), (-7.6, 1.2, 7.4), top=[(-6, 0, H + 1.6)], cy=1080, az=-34)
    t = hook(s, "This dam is only a pile of stones. | Water runs right through stones. | So why is the lake still there?", 'A dam of stones<br>with a raincoat')
    t = beat(s, t, 'The body', 'Stones, layer by layer', "Trucks bring rock, and rollers press it down, | one layer after the other. | It's heavy, it's strong, and it lets water through.", 'B', fill=(0, 0), thru=(2, .4)); t = max(t, s.E['fill'] + 7.2)
    t = beat(s, t, 'The raincoat', 'A thin concrete skin', "Then the lake side gets a raincoat: | a skin of concrete, about forty centimeters thin.", face=(0, .3)); t = max(t, s.E['face'] + 3.0)
    t = beat(s, t, 'The most important part', 'The seam at the bottom', "The hardest part is the seam at the bottom. | There, a concrete toe sits on solid rock, | and rubber strips close the gap.", 'C', toe=(1, 0), seal=(2, 0)); t = max(t, s.E['seal'] + 1.7)
    t = beat(s, t, 'The lake fills', 'Water holds it on', "When the lake fills, the water presses the skin on. | The stones settle a little, so the skin is cut into strips that can move.", 'B', lake=(0, -.6), push=(0, 1.4), strip=(1, 1.0)); t = max(t, s.E['strip'] + 2.4)
    t = beat(s, t, 'And if it cracks?', 'Then it just runs out', "And if it cracks? | The water runs between the stones, and out. | The stones stay where they are.", leak=(0, -.1), out=(1, .8)); t = max(t, s.E['out'] + 2.6)
    close(s, t, "The stones do the work. | The coat keeps the lake in.", 'Stones carry,<br>the coat seals')
    pops(s, 'fill thru face toe seal push strip leak out'); s.sound('rumble', s.E['fill'], 6.4, .34); s.sound('rumble', s.E['face'], 1.8, .22); s.sound('water', s.E['lake'], 3.6, .34); s.sound('water', s.E['leak'], 3.4, .24)


def ht():
    """Height of the fill."""
    if HK(.5): return H * (1 - Z('rew+.05', .4)) if ON('rew+.05') else H
    return max(.0, H * c01((NOW[0] - T_('fill')) / 6.6)) if ON('fill') else 0.
def fk(): return 1. if HK(.4) else (Z('face', 1.8) if ON('face') else 0.)
def lk(): return LK * (1 - Z('rew', .4)) if HK(.5) else (LK * Z('lake', 3.0) if ON('lake') else 0.)
def fpts(h): return [(-hw(0), -.02), (hw(0), -.02), (hw(h), h), (-hw(h), h)]
def cpts(k): z = max(.02, H * k); return [(-hw(0) - TF, -.05), (-hw(0) + .02, -.05), (-hw(z) + .02, z), (-hw(z) - TF, z)]
def prism_(P): return np.array([(x, y, z) for x in (.012, -W + .02) for y, z in P], float)


def build():
    global G, bd, fc, sts, wt, pl, rub, jn, rol, tk, ppl, cr
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45)])); G = Ground(ys, W, [lambda y: -.95 + .10 * np.sin(y * .8)], ['weath', 'rock'], ZB, surf=0., skin=.10, tops=['grass', 'rock'], topm=lambda x, y: np.where(np.abs(y) < B0 + .8, 1, 0)); G.stones(16, lambda y, z: -10.4 < y < -8.2, (.12, .34), z1=-.3)
    F = [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (2, 1, 5, 6)]; bd = Dyn('bd', prism_(fpts(H)), F, [C['rf'], C['rf2']], [0, 0, 1, 1, 1]); fc = Dyn('fc', prism_(cpts(1.)) + (.012, 0, 0), F, [C['white'], C['conc']], [0, 0, 1, 1, 1])
    sts = stones(230, -B0, B0, .12, H - .1, lambda y, z: abs(y) < hw(z) - .30, None, (.16, .46), .17, 9); [o.material_slots.__getitem__(0).__setattr__('link', 'OBJECT') or setattr(o.material_slots[0], 'material', STM[i % 3]) for i, (o, y, z) in enumerate(sts)]
    y = np.linspace(YL + .004, -BC - .2, 60); wt = Water('wt', y, np.maximum(0., (y + B0) / SL * 1.0), W - .03, amp=.05, level=.05); pl = extrude('pl', [(-B0 - 1.35, -1.06), (-B0 + .30, -1.06), (-B0 + .30, .02), (-B0 - .10, .30), (-B0 - 1.35, .30)], .030, -W + .02, 'conc2', .0); rub = B().box((.05, -B0 - .02, .06), (.06, .46, .12), C['red']).build('rub'); jn = B()
    n = 8
    for i in range(1, n): x = -W / n * i; a = np.array([x, -hw(0) - TF - .012, .0]); b_ = np.array([x, -hw(H) - TF - .012, H]); jn.cyl(tuple(a), tuple(b_), .035, C['slate'], 6)
    jn = jn.build('jn'); rol = Roller('rol'); tk = Tipper('tk', M['orange'], M['orange']); ppl = people(3); cr = B().box((-W / 2, 0, .06), (W, 2 * BC + .1, .12), C['asph']).box((-W / 2, -BC - .02, .42), (W, .12, .85), C['conc']).build('cr'); G.plants('a -4.6 10.4 .9, f -8.6 10.7 1.0, s -1.8 10.2 .8, t -11.0 9.6 .8')


def pose(t):
    h = ht(); k = fk(); L = lk(); hk = HK(.4); vis(bd.o, h > .03); bd.set(prism_(fpts(max(h, .02)))); vis(fc.o, k > .01 and h > H - .1); fc.set(prism_(cpts(k)) + (.012, 0, 0)); [vis(o, z < h - .05) for o, y, z in sts]; q = Z('toe-.3', .5) if ON('toe-.3') or not HK(.4) else 1.
    p = 1. if HK(.4) else (Z('face-.2', .5) if ON('face-.2') else 0.); vis(pl, p > .5); vis(rub, (ON('seal') and not HK()) or HK(.4)); vis(jn, k > .99 and h > H - .1); vis(cr, k > .99 and h > H - .1); cr.location.z = H
    Lw = max(L, .02); vis(wt.o, L > .06); y = wt.ys; bot = np.maximum(np.where(y > -B0 - 1.35, np.where(y < -B0 - .1, .28, 0.), 0.), (y + B0 + TF) / SL); wt.set([np.full(len(y), Lw), np.minimum(bot, Lw - .01)])
    w = IO('fill+.2', 'fill+6.7', .3, .4) if ON('fill+.2') and not HK() else 0.; r = hw(h) - 1.6; u = (t - T_('fill')) * 1.1; rol.pose(-2.2, max(r, 0) * math.sin(u) * .9 if r > .8 else 0., h + .02, math.pi / 2 if math.cos(u) > 0 else -math.pi / 2); sz = .72 * w * c01((r - .3) / 1.5); machine(rol.root, sz); rol.root.scale = (max(sz, .004),) * 3
    s2 = .56 * w * c01((r - 2.6) / 1.5); tip = .8 * (.5 - .5 * math.cos(u * 1.7)); tk.pose(-6.4, max(-r * .5, -4.2), h + .02, math.pi / 2, tip, .0); machine(tk.root, s2); tk.root.scale = (max(s2, .004),) * 3; put(ppl[0], -1.6, 10.0, 0, -.9, 1.); put(ppl[1], -2.6, .1, H + .12, .4, 1. if k > .99 else 0.); put(ppl[2], -5.2, 9.8, 0, .4, 1.)


def overlay(p):
    t = p.t; X = .10; h = ht(); L = lk(); f = 1. if not HK(.4) else 0.
    if h > .9 and not HK(.5): [p.line(p.S([-hw(z) + .1, hw(z) - .1], [z, z], .10), WH, 3, .55 * (FD('fill', 'toe-1.0')), None, 0) for z in [H / NL * i for i in range(1, NL)] if z < h - .05]
    p.tg('fill', (0, H + 2.7), 'fill+.3', 'thru'); f = FD('thru', 'face-.5')
    if f > 0: [p.flow(p.S([-6.4 + .8 * i, -3.0 + .5 * i, 2.2, 6.6 - .5 * i], [5.6 - .8 * i if False else (hw(0) - 6.4 + .8 * i) / SL * .0 + 1.0 + .9 * (i % 3), 2.4 - .5 * (i % 3), 1.0, .3 + .1 * i], X), 18, .28, 6.5, BLUE, f, ph=.2 * i) for i in range(4)]
    p.tg('thru', (0, H + 2.7), 'thru+.1', 'face-.4'); p.lab('face', (.1, -hw(4.4) - .1, 4.4), (-7.6, 7.6), 'face+.8', 'toe-1.4'); p.lab('toe', (.1, -B0 - .75, -.5), (-8.2, -1.95), 'toe', 'lake-.4'); p.lab('seal', (.1, -B0 - .04, .1), (-5.8, 3.9), 'seal', 'lake-.4'); f = FD('push', 'leak-.3')
    if f > 0:
        n = np.array([1., -SL]); n = n / np.linalg.norm(n)
        for i, z in enumerate((.6, 1.9, 3.2, 4.5)):
            L_ = [2.1, 1.7, 1.25, .8][i]; q = np.array([-hw(z) - TF - .1, z]); p.arrow(p.S(*(q - n * L_), X)[0], p.S(*q, X)[0], WH, [20, 17, 14, 11][i], f)
    p.tg('push', (-7.4, 7.2), 'push+.1', 'strip'); p.lab('strip', (-3.1, -hw(4.6) - TF - .02, 4.6), (-6.8, 8.6), 'strip', 'leak-.3'); f = FD('leak', 'end+.3')
    if f > 0:
        q = [(-hw(3.3) - TF, 3.3), (-3.4, 2.3), (-1.2, 1.2), (1.6, .55), (5.0, .22), (B0 + .2, .12), (B0 + 1.8, .10)]; q = np.array(q); v = np.linspace(0, 1, 60); q = np.stack([np.interp(v * 6, range(7), q[:, i]) for i in (0, 1)], -1); [p.flow(p.S(q[:, 0], q[:, 1] + d * np.sin(v * math.pi), X), 26, .20, 7.5, (.12, .42, .80), f, ph=.3 * i) for i, d in enumerate((-.35, 0, .4))]
    p.lab('leak', (.1, -hw(3.3) - TF, 3.3), (-8.6, 7.0), 'leak', 'end+.1'); p.lab('out', (.1, B0 + .5, .15), (6.4, 3.4), 'out', 'end+.1')
