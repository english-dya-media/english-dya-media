"""Toppling: wide blocks slide, tall ones tip; weight inside or outside the base; upright layers like books, a road cut, columns lean one after the other, cracks at the top, bolts tie them together."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['jt'] = flat('c_jt', '#5b6577', .9)
else: from ov import *
FILE = '79_toppling'; SEED = 79; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.4, -4.2; NC, TH, Y0 = 9, 1.0, 4.2; yr = lambda k: Y0 - TH * k; zb = lambda k: max(0., .48 * (k - 2)); top_ = lambda y: np.interp(y, [-12, -4.8, 4.2, 12], [6.3, 5.9, .55, 0.])
RA, RB, RH = 4.9, 10.0, 2.15; AL = math.atan2(RH, RB - RA); BW = {'w': (1.55, .85), 't': (.58, 1.95)}; BS = {'w': 1.05, 't': 3.3}
LABELS = dict(wide=('Wide: it slides', 'or'), tall=('Tall: it tips', 'red'), ins=('Inside the base', 'gr'), outs=('Outside the base', 'red'), books=('Like books on a shelf', 'navy'), road=('Road', 'navy'), lean=('Leaning forward', 'red'), crack=('Cracks', 'red'), bolt=('Steel bolts', 'gr'), one=('One thick block', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (7.2, 1.9, 7.4), (-1.4, 4.4, 10.6), top=[(-6, -5, 8.6)], cy=1070)
    t = hook(s, "This rock doesn't slide down. | It falls forward, | like a row of books.", 'When rock<br>falls forward', wait=.6)
    t = beat(s, t, 'Two ways', 'Slide or tip', "A block on a slope can do two things. | A wide one slides. | A tall, thin one tips over.", 'B', wide=(1, 0), tall=(2, .2)); t = max(t, s.E['tall'] + 1.5)
    t = beat(s, t, 'The rule', 'Where the weight points', "It's all about the weight. | If it points inside the base, | the block can't tip. | If it points outside, | it goes over.", ins=(1, 0), outs=(3, 0)); t = max(t, s.E['outs'] + 2.0)
    t = beat(s, t, 'In the mountain', 'Books on a shelf', "In some mountains, the layers stand upright, | like books on a shelf. | Then a road cuts into the slope.", 'A', books=(0, .5), road=(2, 0)); t = max(t, s.E['road'] + 1.8)
    t = beat(s, t, 'Then', 'One after the other', "The front layers lose their support. | They lean forward, | and the next ones follow.", lean=(1, -.3)); t = max(t, s.E['lean'] + 3.0)
    t = beat(s, t, 'The warning', 'Cracks at the top', "At the top, cracks open, | a little wider every year.", 'C', crack=(0, .3)); t = max(t, s.E['crack'] + 2.2)
    t = beat(s, t, 'What helps', 'Tie them together', "Long steel bolts tie the layers together. | Now they act like one thick block.", 'A', bolt=(0, .2), one=(1, 0)); t = max(t, s.E['one'] + 1.7)
    close(s, t, "One book falls over easily. | A full shelf doesn't.", 'One book falls,<br>a full shelf stands')
    pops(s, 'wide tall ins outs books crack bolt one'); s.sound('rumble', 1.0, 2.2, .40, 4); s.sound('rumble', s.E['tall'] + .95, .8, .45, 6); s.sound('rumble', s.E['outs'] + 1.55, .8, .45, 6); s.sound('drill', s.E['road'], 1.4, .20); s.sound('rumble', s.E['lean'], 3.0, .42, 4); s.sound('drill', s.E['bolt'], 1.6, .22)


def st():
    """(cut 0..1, leaning 0..1, bolts, ramp size)."""
    if HK(.5): return 1., .25 + .75 * Z(.5, 2.2), 0., 0.
    if not ON('books-.8'): return 0., 0., 0., POP('rew+.6', .5)
    c = Z('road', 1.3); b = Z('bolt', 1.3) if ON('bolt') else 0.; a = Z('lean', 3.0) if not ON('bolt-1.0') else .12 * (1 - 0) + .88 * (1 - Z('bolt-1.0', .8)); return c, a, b, 1 - Z('books-.8', .5)
def ang(k, a): return math.radians(27 - 2.5 * (k - 2)) * float(sms(0, 1, c01(a * 1.75 - .11 * (k - 2)))) if k >= 2 else 0.
def blocks():
    """(slide of the wide block, tilt of the tall one)."""
    s = .55 * Z('wide+.1', 1.2) if not ON('ins-.5') else .55 * (1 - Z('ins-.6', .4)); f = ei(NOW[0], T_('tall+.1'), .95) if not ON('ins-.6') else 0.; f = f * 1.0 if not ON('outs') else ei(NOW[0], T_('outs+.7'), .95); return s, (math.pi / 2 - 0.) * f


def build():
    global G, col, ramp, bw, bt, road, tr, bol, pl, bld
    ys = grid(YL, *[(yr(k) - TH + 0.,) for k in range(NC)][::-1], (Y0,), YH, step=.4)
    def surf(y): y = np.asarray(y, float); k = np.clip(np.floor((Y0 - y) / TH + 1e-6), 0, NC - 1); return np.where(y > Y0, 0., np.where(y < yr(NC - 1) - TH + .001, top_(y), np.maximum(0, .48 * (k - 2))))
    G = Ground(ys, W, [-2.6], ['stone', 'rock'], ZB, surf=surf, skin=lambda y: np.where((np.asarray(y) > Y0) | (np.asarray(y) < yr(NC - 1) - TH), .22, .01), tops=['grass', 'pav', 'stone'], topm=lambda x, y: 0 * x); col = []
    for k in range(NC):
        hR, hL = float(top_(yr(k))) - zb(k), float(top_(yr(k) - TH)) - zb(k); d = .03; e = empty(f'c{k}'); a = extrude(f'ca{k}', [(-TH + d, 0), (0, 0), (0, hR - .2), (-TH + d, hL - .2)], 0, -W, 'stone' if k % 2 else 'rock'); g = extrude(f'cg{k}', [(-TH + d, hL - .2), (0, hR - .2), (0, hR), (-TH + d, hL)], .004, -W, 'grass'); a.parent = g.parent = e; e.location = (.004 * k, yr(k), zb(k)); col.append(e)
    b = B()
    for k in range(-1, 6): y = yr(NC - 1) - TH - .95 * (k + 1); y > YL + .2 and b.box((.006, y, (float(top_(y)) - .25 - 2.4) / 2), (.012, .05, float(top_(y)) - .25 + 2.4), C['jt'])
    for k in range(NC): b.box((.006, yr(k), (zb(k) - 2.5) / 2 - .02), (.012, .05, zb(k) + 2.5), C['jt'])
    b.build('jts'); ramp = extrude('ramp', [(RA, 0), (RB, 0), (RA, RH)], -.2, -3.2, 'conc'); bw = B().box((0, -BW['w'][0] / 2, BW['w'][1] / 2), (2.2, *BW['w']), C['terra']).build('bw', None, .04); bt = B().box((0, -BW['t'][0] / 2, BW['t'][1] / 2), (2.2, *BW['t']), C['blue']).build('bt', None, .04)
    road = roadx('road', 5.9, 9.3, W, .02); tr = Traffic(W, (6.8, 3.2, 1.0, '#d8432e'), (8.4, -3.0, 6.0, '#1f3a68', True)); bol = [rod(f'bo{i}', .085, M['galv'], 12) for i in range(12)]; pl = [B().box((0, .06, 0), (.5, .14, .5), C['yellow']).build(f'pl{i}', None, .03) for i in range(12)]; bld = [B().box((0, 0, .45), (1.1, 1.0, .9), C['stone']).build(f'bl{i}', None, .12) for i in range(3)]
    for q in ('a -8.6 -8.8 .8', 'f -5.6 -7.0 .8', 'f -10.8 -6.4 .9', 's -2.6 -8.6 .8'): x = q.split(); plant(x[0], float(x[1]), float(x[2]), float(top_(float(x[2]))) - .02, float(x[3]))


def pose(t):
    c, a, b, r = st(); G.cut(None, key=round(c, 2), topm=lambda x, y: np.where((y > 5.4) & (y < 9.8) & (c > .5), 1, np.where((y < Y0) & (y > yr(NC - 1) - TH), 2, 0)))
    for k, e in enumerate(col):
        if k < 2: e.scale.z = max(1 - c, .003); [vis(o, c < .99) for o in e.children]
        e.rotation_euler.x = -ang(k, a)
    grow(ramp, 1.) ; vis(ramp, r > .02); ramp.scale.z = max(r, .01); s, f = blocks(); u = np.array([math.cos(AL), -math.sin(AL)])
    for o, n in ((bw, 'w'), (bt, 't')):
        d = BS[n] + (s if n == 'w' else 0.); y, z = RA + d * u[0], RH + d * u[1]; o.location = (-1.7, y, z + .01); o.rotation_euler.x = -AL - (f if n == 't' else 0.); grow(o, r)
    vis(road, c > .6); tr.run(.06, 1. if c > .9 and (HK(.2) or ON('one-.4')) else 0., size=1.15)
    for i in range(12): x = .07 - 3.4 * (i // 3) if i < 12 else 0; j = i % 3; k0 = 2; z = .75 + .95 * j; y = yr(2) + .02 - (0 if z < top_(yr(2)) else (z - top_(yr(2))) * 1.6); p0 = np.array([x, y, z]); q = p0 + np.array([0, -7.4, -1.6]) * c01(b * 1.25 - .1 * j); bar(bol[i], tuple(p0), tuple(q), b > .03); grow(pl[i], c01(b * 3 - .3 * j)); pl[i].location = (x, y + .02, z)
    for i, o in enumerate(bld): u = c01((a - .62 - .05 * i) / .3); on = c > .9 and u > 0 and not ON('bolt-1.0'); vis(o, on); o.location = (-1.2 - 3.0 * i, mix(3.2, 5.0 + .8 * i, u), mix(2.6, .0, u ** 2)); o.rotation_euler = (-2.4 * u, .2 * i, .5 * i)


def overlay(p):
    t = p.t; c, a, b, r = st(); s, f = blocks(); u = np.array([math.cos(AL), -math.sin(AL)]); n = np.array([math.sin(AL), math.cos(AL)]); X = -.55
    p.tg('wide', (6.0, 4.3), 'wide', 'ins-.6', X); p.tg('tall', (8.6, 4.4), 'tall+.1', 'ins-.6', X); p.ar((RA + 1.2, 3.55), (RA + 2.6, 3.0), 'wide+.1', 'tall', OR, 16, X)
    for q, ev, col_, end in (('w', 'ins', GR, 'books-.9'), ('t', 'outs', RED, 'outs+.75')):
        g = FD(ev, end)
        if g > 0: P = np.array([RA, RH]) + u * (BS[q] - BW[q][0] / 2) + n * BW[q][1] / 2; lo = RH - (P[0] - RA) * math.tan(AL); p.dot(p.S(*P, X)[0], 11, col_, g); p.ar(tuple(P), (P[0], lo - .55), ev, end, col_, 15, X); b0, b1 = np.array([RA, RH]) + u * (BS[q] - BW[q][0]), np.array([RA, RH]) + u * BS[q]; p.line(p.S([b0[0], b1[0]], [b0[1] - .06, b1[1] - .06], X), col_, 13, g, None, 3)
    p.tg('ins', (6.2, 4.5), 'ins+.2', 'books-.9', X); p.tg('outs', (8.7, 4.5), 'outs+.2', 'books-.9', X)
    p.tg('books', (-1.0, -1.2), 'books', 'lean-.3'); p.tg('road', (7.6, 1.5), 'road+.6', 'lean-.3', -3.); p.tg('lean', (4.8, 5.6), 'lean+.4', 'crack-.6'); p.ar((.6, 6.4), (3.4, 5.2), 'lean+.3', 'crack-.6', RED, 24)
    g = FD('crack', 'bolt-1.0')
    if g > 0:
        for k in (4, 5, 6, 7): h = float(top_(yr(k) - TH)) - zb(k); th = ang(k, a); y = yr(k) - TH * math.cos(th) + h * math.sin(th); z = zb(k) + TH * math.sin(th) + h * math.cos(th); p.ring((.1, y, z - .05), g, 30, RED, 6)
    p.tg('crack', (-4.6, 8.0), 'crack+.2', 'bolt-1.0'); p.tg('bolt', (5.8, 4.0), 'bolt+.3', 'end'); p.tg('one', (-1.8, -1.2), 'one', 'end')
