"""How do you see underground? The cone penetration test."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '09_cone_penetration_test'; SEED = 9; FLOOR = -.5
YL, YH, W, ZB, YC = -11., 11., 13., -13.8, -4.6; RC = .21; Z1, Z2, Z3, ZS, TS_ = -1.2, -4.7, -8.9, -10.9, .42
wv = lambda a, s: (lambda y: a + .16 * np.sin(np.asarray(y) * .55 + s) * np.clip(np.abs(np.asarray(y) - YC) / 2, 0, 1) + .08 * np.sin(np.asarray(y) * 1.6 + s) * np.clip(np.abs(np.asarray(y) - YC) / 2, 0, 1))
L1, L2, L3, S1, S2 = wv(Z1, 0), wv(Z2, 1), wv(Z3, 2), wv(ZS, 3), wv(ZS - TS_, 3)
OR_, GR_, BL_ = (.89, .33, .12), (.137, .604, .384), (.122, .498, .769)
LABELS = dict(q=('?', 'qm'), rate=('2 cm every second', 'navy'), tip=('Tip resistance', 'or'), sl=('Sleeve friction', 'gr'), pw=('Water pressure', 'blue'), qc=('<span style="color:#d9541a">Tip</span>', 'a'), fs=('<span style="color:#239a62">Sleeve</span>', 'a'), u2=('<span style="color:#1f7fc4">Water</span>', 'a'), hard=('High', 'or'), low=('Low', 'or'), jump=('Jumps', 'blue'), sand=('Sand', ''), clay=('Soft clay', ''), dense=('Dense sand', ''), fill=('Topsoil', ''), thin=('Thin weak layer', 'red'), dep=('Depth', 'a'))


def timeline(s):
    s.shot('A', (-6, 0, -3), 32, 36, 20); s.shot('B', (0, 1.0, -5.3), 20.2, 10, 6); s.shot('Z', (0, YC + .7, .12), 6.7, 14, 7)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)], 34, 1010)
    t = s.say("What is under this field? | You can find out | without digging a hole.", .5); s.head('', 'How do you see<br>underground?', 0, t + .2)
    c = s.move('B', t + .2, 1.1); s.head('The test', 'Push a steel cone', c - .3); t = s.say("Push a steel cone into the ground, | slowly, | two centimeters every second.", c - .2); s.ev(push=s.cut(0), rate=s.cut(2)); s.ev(p1=t); s.heads[-1][3] = t + .3
    c = s.move('Z', t + .25, 1.0); s.head('Three sensors', 'It feels everything', c - .4); t = s.say("It measures three things at once. | The force on the tip, | the friction on the sleeve, | and the water pressure.", c - .3); s.ev(tip=s.cut(1), sl=s.cut(2), pw=s.cut(3) + .1); s.heads[-1][3] = t + .4
    c = s.move('B', t + .4, 1.0); s.ev(panel=c - .5); s.head('In sand', 'High resistance', c - .4); t = s.say("In sand, | the tip meets strong resistance, | and the water slips away.", c - .2); s.ev(s0=c - .5, hard=s.cut(1) + .2, slip=s.cut(2)); s.ev(s1=t + .1); s.heads[-1][3] = t + .3
    s.head('In soft clay', 'Pressure jumps', t + .4); t = s.say("In soft clay, | the tip slides in easily, | but the water pressure jumps.", t + .45); s.ev(c0=s.E['s1'], low=s.cut(1) + .2, jump=s.cut(2) + .1); s.ev(c1=t + .15); s.heads[-1][3] = t + .3
    s.head('The hidden danger', 'Thin weak layers', t + .4); t = s.say("Even a thin weak layer shows up, | one that a borehole can miss.", t + .5); s.ev(thin=s.cut(0) + 1.15, miss=s.cut(1)); s.ev(d1=t + .2); s.heads[-1][3] = t + .35
    s.head('Put together', 'A soil profile', t + .45); t = s.say("Three curves, read together, | tell you the soil at every depth.", t + .5); s.ev(read=s.cut(0), prof=s.cut(1) - .1); s.heads[-1][3] = t + .5
    c = s.move('A', t + .5, 1.25); s.ev(end=c - .9); s.head('', 'One push,<br>the whole story', c - .3); t = s.say("One push, | and the ground tells its own story.", c - .3, False); s.end = t + 1.7
    s.sound('drill', s.E['push'], s.E['p1'] - s.E['push'], -43); s.sound('drill', s.E['s0'], s.E['d1'] - s.E['s0'], -45)
    for k in ('rate', 'tip', 'sl', 'pw', 'hard', 'low', 'jump', 'thin', 'prof'): s.sound('pop', s.E[k], 620, -30)


def depth(t):
    """Depth of the cone tip."""
    E_ = E; d = np.interp(t, [E_['push'], E_['p1'], E_['s0'], E_['s1'], E_['c1'], E_['thin'], E_['d1']], [0, 1.35, 1.35, -Z2 - .05, -Z3 - .05, -ZS + .25, 12.7]); return float(d)
def seen(t): return -(depth(t) + (.25 if t > E['push'] else 0)) - 1.3 * ez(t, E['d1'] - .1, .5)


def skin(z):
    """Blank front and right side of the model, from height z down to the base."""
    a, b, c, e = YL - .03, YH + .06, ZB - .01, .06; return [(e, a, z), (e, a, c), (e, b, c), (e, b, z), (e, b, z), (e, b, c), (-W - .01, b, c), (-W - .01, b, z), (0., b, z), (0., b, c), (-W - .01, YH, z), (-W - .01, YH, c)]


def build():
    global sec, cover, cone, rods, truck, jaw, items, clamp, gst
    ys = np.unique(np.round(np.concatenate([np.arange(YL, YH, .3), [YH]]), 3)); n = len(ys); sec = Sec('ground', ys, [np.zeros(n), np.full(n, -.38), L1(ys), L2(ys), L3(ys), S1(ys), S2(ys), np.full(n, ZB)], [C['topsoil'], C['soil'], C['sand'], C['clay'], C['sand2'], C['clay2'], C['sand2']], [C['grass']], None, W=W, amp=.08, seed=5, flat=lambda y: np.where(np.abs(y - YC) < 4.6, .15, 1.))
    gst = stones(24, YL + .3, YH - .3, -13.3, -9.3, lambda y, z: z < float(L3(y)) - .3 and abs(z - ZS + TS_ / 2) > .5 and abs(y - YC) > .7, None, (.14, .36), .8, 9); gst += stones(16, YL + .3, YH - .3, -4.4, -1.5, lambda y, z: float(L2(y)) + .3 < z < float(L1(y)) - .2 and abs(y - YC) > .7, None, (.10, .26), .7, 4); gst += stones(14, YL + .3, YH - .3, -8.6, -5., lambda y, z: float(L3(y)) + .3 < z < float(L2(y)) - .3 and abs(y - YC) > .7, C['clay2'], (.12, .3), .7, 12)
    mc = flat('c_cover', '#7f7a72', .95, .10, .5, 0, .3, 2.); cover = Dyn('cover', skin(0.), [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 9, 8), (7, 6, 11, 10)], [mc]); mc.use_backface_culling = False
    b = B(); b.cyl((0, 0, 0), (0, 0, .36), .012, C['terra'] if False else flat('c_tip', '#e4541f', .35), 28, RC); b.cyl((0, 0, .36), (0, 0, .46), RC * .99, C['blue'], 28); b.cyl((0, 0, .46), (0, 0, 1.36), RC * 1.02, C['green'], 28); b.cyl((0, 0, 1.36), (0, 0, 1.50), RC, C['steel'], 28, .15); cone = b.build('cone'); rods = rod('rods', .13, C['rail'], 20); b = B()
    truck_base(b, 9.0, C['navy'], (3.1, 1.55, -1.9, -3.2)); b.box((-1.25, -.1, 2.35), (6.2, 2.36, 2.7), C['white']); b.box((-1.25, -.1, 3.76), (6.3, 2.46, .14), C['navy']); b.box((-1.25, -1.30, 1.45), (6.2, .06, .34), C['red']); b.box((-.4, -1.29, 2.55), (1.9, .06, 1.9), C['black']); b.box((-3.1, -1.30, 2.85), (1.2, .06, .8), M['glass'])
    for x in (-1.05, .25): b.box((x, -1.36, 2.55), (.14, .14, 1.9), M['galv'])
    for x in (-3.9, 1.95): b.box((x, 0, .35), (.3, 2.3, .5), M['yellow']); b.box((x, 0, .06), (.75, 2.7, .12), M['steel'])
    truck = b.build('truck', None, .03); truck.rotation_euler.z = math.pi / 2; truck.location = (-1.52, YC + .4, .0); jaw = B().box((0, 0, 0), (.42, .95, .34), M['yellow']).build('jaw', None, .03)
    for x, y, k, s_ in ((-1.4, 8.8, 'a', .8), (-5.4, 9.4, 'c', .72), (-9.0, 8.4, 'b', .8), (-12.2, 9.6, 'f', .8), (-3.4, 6.6, 's', .7), (-7.2, 6.2, 't', .7), (-8.6, -9.4, 'f', .72), (-11.6, -8.4, 'a', .72), (-6.2, -10.0, 'b', .62), (-1.0, 5.8, 't', .55), (-11.8, -2.4, 's', .8), (-9.8, 2.2, 't', .8)): plant(k, x, y, 0, s_)


def pose(t):
    d = depth(t); z = seen(t); on = z > ZB; vis(cover.o, on); cover.set(skin(max(ZB + .01, min(-.02, z) if t > E['push'] else -.02)))
    for o, y, q in gst: vis(o, q > z + .12)
    vis(cone, t > E['push'] - .1); cone.location = (.05, YC, -d); vis(rods, t > E['push'] - .1); u = (d * 1.1) % 1.; zt = 3.1; bar(rods, (.05, YC, -d + 1.45), (.05, YC, zt), t > E['push'] - .1); jaw.location = (.02, YC, 3.0 - .8 * u if d < 12.69 else 2.4); vis(jaw, True)


def prof(z):
    """Tip, sleeve and pore pressure curves against depth, 0..1."""
    z = np.asarray(z, float); st = lambda a: 1 / (1 + np.exp((z - a) / .045)); b = [st(q) for q in (Z1, Z2, Z3, ZS, ZS - TS_)]; w = [1 - b[0], b[0] - b[1], b[1] - b[2], b[2] - b[3], b[3] - b[4], b[4]]
    n1, n2 = vnz(z * 3.1, 1), vnz(z * 7.3, 2); g = -z / 13; qc = w[0] * .20 + w[1] * (.52 + .16 * n1 + .07 * n2) + w[2] * (.07 + .05 * g + .012 * n2) + (w[3] + w[5]) * (.82 + .11 * n1 + .06 * n2) + w[4] * .13; fs = w[0] * .34 + w[1] * (.40 + .10 * n2) + w[2] * (.15 + .02 * n1) + (w[3] + w[5]) * (.72 + .13 * n2) + w[4] * .26; u2 = w[0] * .03 + w[1] * (.05 + .22 * g) + w[2] * (.58 + .30 * (-z - 4.7) / 4.2 + .03 * n2) + (w[3] + w[5]) * (.06 + .22 * g) + w[4] * .92; return qc, fs, u2
def vnz(x, s): x = np.asarray(x); i = np.floor(x); f = x - i; h = lambda k: (np.sin(k * 127.1 + s * 311.7) * 43758.5453) % 1 * 2 - 1; f = f * f * (3 - 2 * f); return h(i) * (1 - f) + h(i + 1) * f


def overlay(p):
    t = p.t; d = depth(t)
    a = 1 - c01((t - E['push'] - .2) / .5) if t < E['push'] + 1 else 0.      # nobody knows yet
    if a > 0: [p.tag('q', p.S(y, z)[0] + (0, 6 * math.sin(t * 2.4 + y)), a * .95, .05 + .12 * i) for i, (y, z) in enumerate(((-8.2, -3.2), (-3.0, -6.4), (2.4, -3.6), (7.4, -6.8), (-7.4, -10.2), (2.6, -10.4)))]
    a = fade(t, E['push'] + .3, E['panel'] - .2); q = p.S(YC + 1.0, [-.2, -.2 - 1.6 * eo(t, E['push'] + .3, .5)]); p.arrow(q[0], q[1], NAVY, 20, fade(t, E['push'] + .3, E['p1'] + .5)); p.tag('rate', p.S(YC + 4.6, -1.3)[0], fade(t, E['rate'], E['p1'] + .5), E['rate'])
    e = E['panel'] - .15; zt = -d                                          # the three sensors, close up
    p.label('tip', (.3, YC - .05, zt + .16), p.S(YC + 1.95, -2.15)[0], fade(t, E['tip'], e), E['tip']); p.label('sl', (.3, YC + .1, zt + .95), p.S(YC + 2.05, -.42)[0], fade(t, E['sl'], e), E['sl']); p.label('pw', (.3, YC + .1, zt + .41), p.S(YC + 2.05, -1.25)[0], fade(t, E['pw'], e), E['pw'])
    a = fade(t, E['tip'] + .1, e); q = p.S(YC, [zt - 1.0, zt - 1.0 + .86 * eo(t, E['tip'] + .1, .45)]); p.arrow(q[0], q[1], OR_, 26, a); a = fade(t, E['sl'] + .1, e); g = eo(t, E['sl'] + .1, .45); [p.arrow(*p.S(YC + s_ * .42, [zt + .50, zt + .50 + .82 * g]), GR_, 17, a) for s_ in (-1, 1)]
    a = fade(t, E['pw'] + .1, e); [p.arrow(*p.S([YC + s_ * (.30 + .75 * eo(t, E['pw'] + .1, .45)), YC + s_ * .30], [zt + .41, zt + .41]), BL_, 15, a) for s_ in (-1,)]
    a = fade(t, E['panel'], E['end'] + .1, .4, .3)                          # live curves beside the ground
    if a > 0:
        y0, y1 = p.S(6.4, 0)[0][1], p.S(6.4, ZB + .5)[0][1]; X, w = (672, 800, 928), 108; p.card(648, y0 - 82, 408, y1 - y0 + 104, a); zz = np.linspace(0, -d, max(3, int(d * 22))); Y = np.interp(zz, [ZB + .5, 0], [y1, y0]); cv = prof(zz)
        for x0, n, col, v in zip(X, ('qc', 'fs', 'u2'), (OR_, GR_, BL_), cv): p.tag(n, (x0 + w / 2, y0 - 44), a); p.line([(x0, y0), (x0, y1)], (.62, .68, .74), 3.5, a, None, 0); q = np.stack([x0 + w * np.clip(v, 0, 1.02), Y], 1); p.poly([(x0, Y[0])] + q.tolist() + [(x0, Y[-1])], col, .20, None, 1, a); p.line(q, col, 6, a, None, 0); p.dot(q[-1], 8, col, a, 3)
        yy = Y[-1]; p.line([p.S(YC + .5, -d)[0], (650, yy)], NAVY, 4, a * .8 * (1 - c01((t - E['read']) / .3)), (12, 10), 0)
        m = lambda n, at, i, z, off, dx=0: p.tag(n, (X[i] + w * .5 + dx, float(np.interp(z, [ZB + .5, 0], [y1, y0]))), fade(t, at, off), at)
        m('hard', E['hard'], 0, -2.9, E['read']); m('low', E['low'], 0, -6.0, E['read'], 24); m('jump', E['jump'], 2, -6.6, E['read'])
        b = fade(t, E['thin'], E['end'] + .1); q = np.interp([ZS + .06, ZS - TS_ - .06], [ZB + .5, 0], [y1, y0])
        if b > 0: p.card(652, q[0] - 6, 400, q[1] - q[0] + 12, b * .32, 8, RED, 1.); p.poly(p.S([YL, YH, YH, YL], [ZS + .1, ZS + .1, ZS - TS_ - .1, ZS - TS_ - .1])[:4], RED, .22, RED, 5, b * fade(t, E['thin'], E['prof'] + .3)); p.label('thin', (.12, -1.4, ZS - TS_ / 2), p.S(-.5, -12.6)[0], fade(t, E['thin'] + .1, E['end'] + .1), E['thin'] + .1)
    a = fade(t, E['s0'] + .4, E['d1'], .3, .3); hard = 1 if -Z1 < d < -Z2 or d > -Z3 and not (-ZS < d < -ZS + TS_) else 0
    if a > 0:
        L_ = 1.75 if hard else .55; q = p.S(YC, [-d - .15 - L_, -d - .12]); p.arrow(q[0], q[1], OR_, 24 if hard else 13, a); u = (t * 1.2) % 1; c0 = p.S(YC, -d + .41)[0]
        for k in range(8): an = k * .785 + .4; r0, r1 = (.35 + 1.15 * u, 1) if hard else (.38, 1); v = p.S(YC + r0 * math.cos(an), -d + .41 + .55 * r0 * math.sin(an))[0]; p.dot(v, 6.5, BL_, a * (1 - u if hard else 1), 2)
        if not hard:
            for v in (u, (u + .5) % 1): c = p.c; c.new_path(); c.arc(c0[0], c0[1], 26 + 46 * v, 0, 6.2832); c.set_source_rgba(*BL_, a * (1 - v)); c.set_line_width(7); c.stroke()
    for i, (n, z) in enumerate((('fill', -.75), ('sand', -2.9), ('clay', -6.8), ('dense', -9.9))): p.tag(n, p.S(-8.2, z)[0], fade(t, E['prof'] + .12 * i, E['end'] + .2), E['prof'] + .12 * i)
