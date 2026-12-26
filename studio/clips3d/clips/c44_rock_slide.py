"""Same rock, same cut: why does only one side slide? Direction of joints, water in the back crack, bolts and drains."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '44_rock_slide'; SEED = 44; FLOOR = -.4; TITLE_FRONT = True
YL, YH, W, ZB, H, R0, SL = -11.6, 11.6, 12.4, -4.6, 7.4, 3.5, 2.5; JA = math.radians(37); TJ = math.tan(JA)
face = lambda z: R0 + SL * z / H
def surf(y): a = np.abs(np.asarray(y, float)); return np.interp(a, [0, R0, R0 + SL, 13], [0, 0, H, H + .5])
Z1, Z2 = 1.7, 3.9; B1, B2 = 8.6, 9.2                                               # where the two slabs leave the face, and their back cracks
jz = lambda y, z0: z0 + (np.asarray(y, float) - face(z0)) * TJ
top_ = lambda y: float(surf(y))
S1 = [(face(Z1), Z1), (B1, float(jz(B1, Z1))), (B1, float(jz(B1, Z2))), (face(Z2), Z2)]; YT = (H - Z2 + face(Z2) * TJ) / TJ
S2 = [(face(Z2), Z2), (B1, float(jz(B1, Z2))), (B1, top_(B1)), (face(H), H)]
def rest(y):
    """Surface of the rock without the two slabs."""
    y = np.asarray(y, float); return np.where((y > face(Z1)) & (y < B1), jz(y, Z1), surf(y))
LABELS = dict(crack=('Old cracks', 'navy'), safe=('Into the hill: rests', 'gr'), bad=('Toward the road: slides', 'red'), wat=('Water pushes', 'blue'), bolt=('Steel bolts', 'navy'), drain=('Drain', 'blue'), same=('Same rock', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.9, 23.4), (6.2, 3.7, 12.0), top=[(-W, y, H + 1.5) for y in (YL, YH)] + [(0, YL, H)], az=30, cy=1010)
    t = hook(s, "Same rock. Same height. Same rain. | So why did only one side slide?", 'Why did only<br>one side slide?')
    t = beat(s, t, 'Look closer', 'Old cracks', "The rock is full of old cracks, | and they all lean the same way.", 'B', crack=(0, .1), lean=(1, 0))
    t = beat(s, t, 'On the left', 'Into the hill', "On the left, they lean into the hill. | Every block rests on the one below.", safe=(0, .2), rest=(1, 0))
    t = beat(s, t, 'On the right', 'Toward the road', "On the right, they lean toward the road. | Here, every block sits on a slide.", bad=(0, .2), ramp=(1, 0))
    t = beat(s, t, 'Then it rains', 'Water pushes', "Rain fills the crack at the back. | The water pushes, | and the block lets go.", 'C', rain=(0, -.1), push=(1, 0), go=(2, .1)); t = max(t, s.E['go'] + 1.5)
    t = beat(s, t, 'The cure', 'Tie it back', "Long steel bolts tie the blocks | to the firm rock behind.", back=(0, -.5), bolt=(0, .5))
    t = beat(s, t, 'And', 'Let the water out', "And drains keep the cracks from filling up.", drain=(0, .1)); t = max(t, s.E['drain'] + 1.6)
    close(s, t, "It's not how strong the rock is. | It's which way the cracks lean.", 'Which way<br>do they lean?')
    pops(s, 'crack safe bad bolt drain'); s.sound('rain', s.E['rain'], 4.6); s.sound('rumble', s.E['go'], 2.0, .52, 9); s.sound('drill', s.E['bolt'], 1.4, -42); s.sound('water', s.E['drain'] + .3, 2.4, -43)


def slip():
    """Travel of the lower and the upper slab along the crack."""
    if HK(): k = 1 - Z('rew', .9); return 2.6 * k, 3.7 * k
    b = 1 - Z('back', .7); return (.10 * Z('push', .8) + 2.5 * ZI('go', 1.0)) * b, (.10 * Z('push', .8) + 3.6 * ZI('go+.1', 1.15)) * b
def wat(): return 0. if HK() else Z('rain+.5', 1.6) * (1 - Z('go', .5)) + .55 * Z('back+.6', 1.) * (1 - Z('drain+.4', 1.3))


def build():
    global G, s1, s2, bolts, dr, tr, wk, js
    ys = np.unique(np.round(np.concatenate([grid(YL, -R0 - SL, -R0, R0, face(Z1), B1 - .003, B1 + .003, YH, step=.4)]), 4)); G = Ground(ys, W, [], ['rock'], ZB, surf=rest, skin=.0, tops=['grass', 'asph', 'rock'], topm=lambda x, y: np.where(np.abs(y) < 2.7, 1, np.where((np.abs(y) > R0 - .1) & (np.abs(y) < R0 + SL + .05) | ((y > 3.4) & (y < B1)), 2, 0)))
    for n, q in (('s1', S1), ('s2', S2)): o = extrude2(n, q, .03, -W + .03, 'rock', 'rock'); globals()[n] = o
    g = layer('turf', np.linspace(face(H), B1, 12), surf(np.linspace(face(H), B1, 12)) - .02, surf(np.linspace(face(H), B1, 12)) + .10, 'topsoil', .035, -W + .02, 'grass'); g.parent = s2; roadx('road', -2.7, 2.7, W, -.02); js = []; b = B()
    def line(y0, z0, y1, z1, par=None): p, q = Vector((.045, y0, z0)), Vector((.045, y1, z1)); d = q - p; m = B().box((0, 0, d.length / 2), (.03, .075, d.length), C['slate']).build('jt', par); m.matrix_local = Matrix.Translation(p) @ d.to_track_quat('Z', 'X').to_matrix().to_4x4(); return m
    for z0 in np.arange(-15.5, 7.2, 2.15):                                         # the same joints through both hills
        P = [(y, z0 + (y + R0) * TJ) for y in np.linspace(YL + .05, YH - .05, 260)]; k = [q for q in P if ZB + .1 < q[1] < float(rest(q[0])) - .06]
        for side in (-1, 1): m = [q for q in k if q[0] * side > (0 if side < 0 else 0)]; (len(m) > 6) and line(*m[0], *m[-1])
    for y0, z0, y1, z1 in ((-9.6, 3.4, -8.3, 1.7), (-7.4, 5.0, -6.6, 3.95), (9.9, 3.2, 10.8, 2.1), (-10.4, 6.2, -9.7, 5.3), (6.8, -.6, 7.7, -1.8)): line(y0, z0, y1, z1)
    line(6.6, float(jz(6.6, Z1)) + .05, 6.05, float(jz(6.05, Z2)) - .05, s1)
    bolts = [rod('bolt', .09, C['navy'], 12) for _ in range(6)]; dr = rod('dr', .12, C['white'], 14); tr = Traffic(W, (1.35, 2.4, 0., '#e8452f'), (-1.35, -2.1, 3., '#f7f7f4', True)); G.plants('f -9.8 -9.6 .7, a -10.9 -7.4 .6, s -4.4 -10.2 .6, f -3.0 -8.6 .5, f -10.6 10.4 .75, s -6.2 9.9 .7', surf); up = [plant(k, x, y, float(surf(y)) + .06, s_) for k, x, y, s_ in (('f', -7.8, 7.4, .42), ('s', -3.4, 7.2, .6), ('t', -10.4, 6.9, .7))]; [setattr(o, 'parent', s2) for o in up]
    wk = people(1)


BP = [(-.35, 1), (-.35, 2), (-4.2, 1), (-4.2, 2), (-8.2, 1), (-8.2, 2)]
def bolt_(i): x, k = BP[i]; z = (2.75, 5.4)[k - 1]; d = np.array([math.cos(.30), -math.sin(.30)]); a = np.array([face(z) - .15, z]); return x, a, a + d * 6.4


def pose(t):
    a, b = slip(); c, k = math.cos(JA), math.sin(JA); s1.location = (0, -a * c, -a * k); s2.location = (0, -b * c, -b * k); g = 0 if HK() else 1
    for i, o in enumerate(bolts): x, p, q = bolt_(i); x = .07 if i < 2 else x; u = g * Z(f'bolt+{.14 * i:.2f}', .7); bar(o, (x, *p), (x, *(p + (q - p) * u)), u > .02)
    p, q = np.array([face(1.35) - .2, 1.2]), np.array([B1 + .4, float(jz(B1, Z1)) - 2.55]); q = np.array([B1, float(jz(B1, Z1)) + .15]); u = g * Z('drain', .9); bar(dr, (.08, *p), (.08, *(p + (q - p) * u)), u > .02)
    tr.run(.06, 1 - ez(t, .2, .01) if HK() else IO('rew+1.1', 'rain-.2', .4, .4) + IO('end', 1e9, .4) ); put(wk[0], -.6, -2.2, .06, 0, 0)


def overlay(p):
    t = p.t; a, b = slip(); p.tg('crack', (0, 5.9), 'crack', 'safe-.1'); f = FD('crack', 'safe-.1', .4, .3)
    for z0 in np.arange(-15.5, 7.2, 2.15):
        y = np.linspace(YL + .1, YH - .1, 240); z = z0 + (y + R0) * TJ; q = (z > ZB + .1) & (z < rest(y) - .05)
        for sd in (-1, 1): m = q & (y * sd > 0); m.sum() > 6 and p.glow(p.S(y[m][[0, -1]], z[m][[0, -1]]), OR, 6, f * (.55 + .45 * math.sin(t * 5)))
    p.tg('safe', (-6.6, -1.6), 'safe', 'rain-.5'); p.ok((-8.6, 9.6 - 1.4 + .8), 'rest', 'rain-.5'); [p.ar((y, z), (y + 1.75, z - 1.75 * -TJ * -1), 'rest+.1', 'bad+.1', GR, 17) for y, z in ()]; [p.ar((y, z + 1.5), (y, z), 'rest+.1', 'bad', GR, 17) for y, z in ((-9.4, 3.4), (-7.6, 4.2), (-6.4, 2.4))]
    p.tg('bad', (5.6, -1.6), 'bad', 'rain-.5'); d = np.array([-math.cos(JA), -math.sin(JA)]); [p.ar((y, z), (y + 2.2 * d[0], z + 2.2 * d[1]), 'ramp', 'rain-.4', RED, 18) for y, z in ((7.6, 4.6), (7.9, 6.7))]
    p.rain(FD('rain', 'go+.4', .4, .4), (-W + .5, .2, 1, YH - .3), 9.6, lambda q: float(surf(q)), 90)
    w = wat()
    if w > .02: z0 = float(jz(B1, Z1)); h = (float(surf(B1)) - z0) * w; g = .10 + .06 * w; q = p.S([B1 - g - a * .8 * 0, B1 + .05, B1 + .05, B1 - g], [z0, z0, z0 + h, z0 + h], .12); p.poly(q, (.16, .52, .90), .9, WH, 4, 1); y = np.linspace(face(Z1), B1, 20); p.line(p.S(y, jz(y, Z1), .12), (.20, .56, .92), 9 * w, FD('push-.3', 'go+.2', .4) if ON('push-.4', 'go+.2') else 0, None, 0)
    [p.ar((B1 - .25, z), (B1 - .25 - l, z), 'push', 'go+.3', BLUE, 15) for z, l in ((6.0, 1.7), (6.8, 1.2), (7.4, .7))]; p.tg('wat', (6.0, 9.2), 'push+.1', 'go+.4'); p.dust(T_('go') + .75, [(x, 2.4, .4) for x in (-.4, -2, -4, -6)] + [(0, 3.4, .5), (0, 1.6, .3)], 1.5, 1.3, 4, 60, (.80, .81, .82))
    p.lab('bolt', (.1, 9.6, 1.0 + .1), (9.3, -1.3), 'bolt+.9', 'end'); p.lab('drain', (.1, face(1.35) + .1, 1.3), (1.2, 3.4), 'drain+.5', 'end'); f = FD('drain+.9', 'end+.2', .4); p.flow(p.S([B1 - .1, face(1.35) - .2, face(1.35) - .75, face(1.35) - .95], [float(jz(B1, Z1)) + .1, 1.15, .6, .1], .14), 10, .4, 7, BLUE, f)
