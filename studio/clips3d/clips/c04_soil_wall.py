"""A wall made of soil? Reinforced fill (MSE wall)."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '04_reinforced_soil_wall'; SEED = 4; FLOOR = -8.2
YL, YH, W, ZB, H = -14., 10., 14., -13.4, 8.; N = 10; DZ = H / N; LG = 6.2; HB = 5.6; PHI = math.radians(34); TS = math.tan(math.radians(62)); YT = -H / TS
nat = lambda y: np.interp(y, [-14, -11.6, -7.4, 11], [-.02, -.02, -8.02, -8.02])
LABELS = dict(rep=('About 30 to 35°', 'navy'), geo=('Geogrid', 'gr'), l1=('Grid', 'gr'), l2=('Soil', ''), l3=('Compact', 'navy'), wedge=('Sliding wedge', 'red'), stable=('Held here', 'gr'), panel=('Facing panels', ''), block=('One heavy block', 'navy'), push=('Soil push', 'red'), weight=('Weight', 'navy'))


def timeline(s):
    s.shot('A', (-6, 0, -5), 32, 40, 20); s.shot('B', (0, -1.6, -2.6), 18.6, 17, 9)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (-H if y > 0 else 0, ZB)], 34, 1010)
    t = s.say("This highway sits on a wall | made mostly of soil.", .5); s.head('', 'A wall<br>made of soil?', 0, t + .2); s.ev(rew=t + .2)
    c = s.move('B', t + .2, 1.15); s.head('Soil alone', 'It slumps', c - .3); t = s.say("Pile up dry sand, | and it only stands | at its own natural slope.", c - .15); s.ev(pile=s.E['rew'] + 1.02, slump=max(s.cut(1) - .1, s.E['rew'] + 1.75), rep=s.cut(2)); s.heads[-1][3] = t + .3
    s.head('Now add a grid', 'It stands', t + .4); t = s.say("But lay a grid inside it, | and the grains lock into the openings.", t + .5); s.ev(grid=s.cut(0) + .1, lens=s.cut(1) - .2); s.heads[-1][3] = t + .65
    s.ev(lay=t + .5); s.head('Layer by layer', 'Build it up', t + .75); t = s.say("Grid, | soil, | compact. | Layer by layer, the wall grows.", t + 1.15); s.ev(g0=s.cut(0) - .05, s0=s.cut(1) - .05, c0=s.cut(2) - .1); s.ev(up=max(s.cut(3) - .05, s.E['c0'] + 1.35)); s.ev(top=s.E['up'] + 3.3); t = max(t, s.E['top']); s.heads[-1][3] = t + .2
    s.head('How it works', 'Tied to stable soil', t + .3); t = s.say("Behind the face, | a wedge of soil still wants to slide.", t + .35); s.ev(wedge=s.cut(1) - .1); t = s.say("But every grid runs past it, | and ties it back to stable soil.", t + .35); s.ev(tie=s.cut(0) + .2, pull=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('In front', 'Just the skin', t + .4); t = s.say("The panels do the easy part. | They keep the face from washing away.", t + .45); s.ev(panel=s.cut(0) + .15); s.ev(shut=t); s.heads[-1][3] = t + .3
    s.head('As a whole', 'One heavy block', t + .45); t = s.say("Together, grids and soil act like one heavy block, | that holds back the hill behind.", t + .5); s.ev(block=s.cut(0) + .5, push=s.cut(1)); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.25); s.ev(end=c - .9); s.head('', 'Soil can carry<br>a highway', c - .3); t = s.say("Layered with grid, | soil can carry a highway.", c - .25, False); s.end = t + 1.7
    s.sound('rumble', s.E['slump'], 1.3, .20); s.sound('drill', s.E['c0'], .9, -40)
    for k in ('rep', 'lens', 'g0', 's0', 'wedge', 'pull', 'panel', 'block'): s.sound('pop', s.E[k], 620, -30)
    for i in range(N - 1): s.sound('pop', s.E['up'] + .33 * i, 420 + 38 * i, -34)


def demo(t): return E['rew'] + 1. <= t < E['lay'] + .55
def layer(t, i):
    """(grid laid, soil placed) for layer i, 0..1."""
    if t < E['rew'] + 1.: k = 1 - ez(t, E['rew'] + .045 * (N - 1 - i), .4); return k, k
    if t < E['lay'] + .55: g = ez(t, E['grid'] + .10 * i, .5) * (i < 7) * (1 - ez(t, E['lay'], .5)); return g, 0
    if i == 0: return ez(t, E['g0'], .55), ez(t, E['s0'], .6)
    a = E['up'] + .33 * (i - 1); return ez(t, a, .22), ez(t, a + .12, .24)
def height(t): return HB * ez(t, E['pile'], .55) * (1 - ez(t, E['lay'], .5)) if demo(t) else DZ * sum(layer(t, i)[1] for i in range(N))
def slump(t): return ez(t, E['slump'], 1.1) * (1 - ez(t, E['grid'], .7)) if demo(t) else 0.
def out(t): return ez(t, E['panel'], .7) * (1 - ez(t, E['shut'], .6))


def build():
    global base, fill, ys, grids, rows, road, carA, carB, trk, rol, tp, gst
    yb_ = np.unique(np.round(np.concatenate([np.arange(YL, YH, .5), [-11.6, -7.4, YH]]), 3)); n = np.where((yb_ > .3) | (yb_ < -11.4), .35, 0); base = Sec('ground', yb_, [nat(yb_), nat(yb_) - n, np.minimum(nat(yb_) - .02, -10.6 + .25 * np.sin(yb_ * .8)), np.full(len(yb_), ZB)], [C['topsoil'], C['soil'], C['rock']], [C['grass'], C['soil2']], lambda x, y: np.where((y > .4) | (y < -11.4), 0, 1), W=W, amp=.05, seed=6, flat=lambda y: np.where(y < 0, 0, .6))
    rockface('rf', YL, YH, lambda y: -10.6 + .25 * np.sin(np.asarray(y) * .8), ZB, C['rock'], amp=.24)
    ys = np.unique(np.round(np.concatenate([np.arange(-11.6, 6.2, .32), [-7.4, -.004, 0., .004, 6.2]]), 3)); fill = Sec('fill', ys, [nat(ys) + .5, nat(ys) - .02], [C['sand']], [C['sand2'], C['asph']], None, W=W, amp=.05, seed=9, flat=lambda y: 0 * y, x0=.012)
    b = B(); [b.box((x, -LG / 2, 0), (.09 if k else .12, LG, .10 if k == 0 else .05), C['green']) for k, x in enumerate(np.linspace(.0, -W + .05, 26))]; [b.box((-W / 2, y, 0), (W, .09, .05), C['green']) for y in np.linspace(-.05, -LG + .05, 13)]; gm = b.mesh('grid'); grids = []
    for i in range(N): o = add('grid', gm); o.location = (.0, 0, -H + DZ * i + .14); grids.append(o)
    rows = []
    for r in range(5):
        b = B()
        for k in range(9): x0 = .02 - k * W / 9; b.box((x0 - W / 18, .11, .8), (W / 9 - .05, .20, 1.55), C['conc'] if (k + r) % 2 else C['conc2']); b.box((x0 - W / 18, .215, .8), (W / 9 - .42, .05, 1.18), C['white'] if False else C['conc'])
        o = b.build('row', None, .02); o.location = (.01, 0, -H + 1.6 * r); rows.append(o)
    b = B(); b.box((-W / 2 + .02, -5.6, .0), (W, 9.2, .12), C['asph']); b.box((-W / 2 + .03, -.42, .42), (W, .34, .95), C['conc']); b.box((-W / 2 + .03, -10.55, .10), (W, .7, .25), C['conc2']); [b.box((-1.2 - 2.8 * k, -5.6, .07), (1.5, .15, .02), C['line']) for k in range(5)]; b.box((-W / 2, -1.35, .07), (W, .14, .02), C['line']); b.box((-W / 2, -9.7, .07), (W, .14, .02), C['line']); road = b.build('road', None, .0); road.location.z = .03
    carA = toycar('carA', '#e8452f'); carB = toycar('carB', '#2f7fc4'); trk = Tipper('trk', M['white'], M['orange']); rol = Roller()
    for x, y, k, s_ in ((-1.6, 7.6, 'a', .72), (-5.0, 8.6, 'b', .75), (-8.8, 7.2, 'c', .62), (-12.6, 8.4, 'f', .72), (-3.2, 5.4, 's', .7), (-7.2, 5.0, 't', .7), (-11.4, 5.4, 's', .8), (-1.2, -12.9, 't', .7), (-5.4, -12.9, 'f', .5), (-9.6, -12.9, 's', .8), (-13., -12.9, 'f', .55)): plant(k, x, y, -8. if y > 0 else 0, s_)
    gst = stones(26, YL + .3, YH - .4, -10.2, -.8, lambda y, z: z < float(nat(y)) - .5 and z > -10.2)


def pose(t):
    h, s = height(t), slump(t); key = (round(h, 4), round(s, 4))
    if key != getattr(fill, 'key', None):
        fill.key = key; g = nat(ys); a = -H + h; T = np.where(ys <= -.002, a, -99.); sl = np.clip(-H + h / 2 - math.tan(PHI) * ys, -99, a); T = mix(np.maximum(T, g), np.maximum(sl, g), s) if s > 0 else T; T = np.where(T > g + .03, T, g - .03); fill.set([T, g - .04])
    for i, o in enumerate(grids):
        g = layer(t, i)[0]; vis(o, g > .02 and (-H + DZ * i + .1 < -H + h + .25 or i == 0 or not demo(t))); o.scale = (1, max(.02, g), 1)
    q = out(t)
    for r, o in enumerate(rows): on = (h > 1.6 * r - .38 and h > .02) and not demo(t); vis(o, on); o.location.y = 1.7 * q; o.scale.z = max(.02, min(1., (h - 1.6 * r + .4) / .7)) if on else 1
    fin = 1 - ez(t, E['rew'], .35) if t < E['rew'] + 1 else ez(t, E['top'] - .15, .4); vis(road, fin > .05); road.location.z = .03 - .25 * (1 - fin); e = t - E['end']
    for o, y, x0, v, hd in ((carA, -7.6, -3.4, -1.9, math.pi), (carB, -3.0, -12.2, 1.2, 0)):
        x = x0 + v * t if t < E['rew'] + 1 else x0 + v * max(0, e) * .9 + (0 if v > 0 else -.0); o.location = (x, y, .10); o.rotation_euler.z = hd; kit.grow(o, fin * (1 - c01((abs(x + W / 2) - (W / 2 - 2.6)) / .8)))
    tx = -8.6 - .9 * t if t < E['rew'] + 1 else -8.6; on = fin > .5 and t > E['top']; trk.pose(-9.2 + .55 * max(0, t - E['top']) * .35, -3.0 if False else -7.9, .10, math.pi, 0, .8); show(trk.root, False)
    c = inout(t, E['c0'] - .22, E['up'] + .02, .3, .22); u = c01((t - E['c0']) / 1.1); rol.pose(-3.0 - 7.0 * u, -2.6, -H + h + .02, math.pi); machine(rol.root, c)


def lens(p, cx, cy, R_, a):
    """Close-up seen from above: stones wedged into the square openings of the grid."""
    if a <= .01: return
    c = p.c; c.save(); c.new_path(); c.arc(cx, cy, R_, 0, 6.2832); c.set_source_rgba(.93, .83, .64, a); c.fill_preserve(); c.clip(); r = np.random.default_rng(12); S_ = 152; sh = 9 * math.sin(p.t * 5) * .0
    for i in range(-3, 3):
        for j in range(-3, 3):
            for k in range(5):
                x, y = cx + (i + .5) * S_ + r.uniform(-50, 50), cy + (j + .5) * S_ + r.uniform(-50, 50); q = r.uniform(24, 46); n = 8; an = np.sort(r.uniform(0, 6.28, n)); pts = [(x + q * math.cos(b) * r.uniform(.85, 1.1), y + q * math.sin(b) * r.uniform(.85, 1.1)) for b in an]; g = r.uniform(.72, 1.0); path(c, pts, True); c.set_source_rgba(.83 * g, .66 * g, .42 * g, a); c.fill_preserve(); c.set_source_rgba(.45, .33, .18, a * .7); c.set_line_width(3); c.stroke()
    for w, col in ((34, (.08, .30, .24)), (22, (.18, .58, .44))):
        for i in range(-3, 4):
            for q in ([(cx + i * S_, cy - R_), (cx + i * S_, cy + R_)], [(cx - R_, cy + i * S_), (cx + R_, cy + i * S_)]): path(c, q); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
    c.restore(); c.new_path(); c.arc(cx, cy, R_, 0, 6.2832)
    for w, col in ((20, WH), (8, NAVY)): c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke_preserve()
    c.new_path()


def overlay(p):
    t = p.t; s = slump(t)
    a = fade(t, E['rep'], E['grid'] + .1)                                   # angle of repose
    if a > 0:
        y0, z0 = HB / 2 / math.tan(PHI), -H + .03; u = eo(t, E['rep'], .6); q = p.S([y0, y0 - 4.2 * u], [z0, z0]); p.line(q, WH, 6, a, (16, 13), 0); an = np.linspace(math.pi, math.pi - PHI * u, 20); p.line(p.S(y0 + 2.7 * np.cos(an), z0 + 2.7 * np.sin(an)), RED, 9, a, None, 5); p.tag('rep', p.S(y0 + .8, -H + 2.4)[0], a, E['rep'])
    a = fade(t, E['lens'], E['lay'] - .05, .35, .25)
    if a > 0: g = eo(t, E['lens'], .5); q = p.S(-1.4, -H + 2.1)[0]; c_ = np.array([735, 585.]); p.line([q, c_], NAVY, 5, a, None, 4); p.dot(q, 13, NAVY, a, 4); lens(p, c_[0], c_[1], 235 * g, a); p.tag('geo', (c_[0], c_[1] + 262), a, E['lens'] + .2)
    e = E['up'] + .35
    p.label('l1', (.1, -3.6, -H + .14), p.S(-3.6, -5.6)[0], fade(t, E['g0'] + .2, e), E['g0'] + .2); p.label('l2', (.1, -1.6, -H + .55), p.S(-.6, -4.6)[0], fade(t, E['s0'] + .2, E['c0'] + .1), E['s0'] + .2); p.tag('l3', p.S(3.4, -5.4)[0], fade(t, E['c0'] + .15, e), E['c0'] + .15)
    a = fade(t, E['wedge'], E['panel'], .35, .3)
    if a > 0:
        u = eo(t, E['wedge'], .8); p.poly(p.S([YT, 0, 0], [0, 0, -H]), RED, .24, None, 5, a * u); p.line(p.S([0, YT * u], [-H, -H + H * u]), RED, 8, a, (20, 14), 4); q = p.S([-2.5, -1.25], [-1.5, -3.8]); p.arrow(q[0], q[1], RED, 17, fade(t, E['wedge'] + .3, E['tie'] + .3)); p.tag('wedge', p.S(3.8, -1.7)[0], fade(t, E['wedge'] + .3, E['panel']), E['wedge'] + .3)
        for i in range(N):
            z = -H + DZ * i + .14; y0 = -(z + H) / TS; g = eo(t, E['tie'] + .05 * i, .6); p.glow(p.S([y0 - .1, y0 - .1 - (LG + y0 - .1) * g], [z, z]), GR, 8, a * g * (t > E['tie']))
        p.tag('stable', p.S(-9.0, -3.6)[0], fade(t, E['tie'] + .5, E['panel']), E['tie'] + .5); g = fade(t, E['pull'], E['panel'], .3, .3)
        for i in (2, 4, 6, 8): z = -H + DZ * i + .14; y0 = -(z + H) / TS; k = eo(t, E['pull'], .5); p.arrow(*p.S([y0 - .35, y0 - .35 - 1.9 * k], [z, z]), GR, 13, g)
    p.label('panel', (-3.0, 1.95, -3.4), p.S(5.4, .6)[0], fade(t, E['panel'] + .5, E['shut'] + .3), E['panel'] + .5)
    a = fade(t, E['block'], E['end'] + .1, .35, .3)
    if a > 0:
        u = eo(t, E['block'], .5); p.poly(p.S([-LG, .2, .2, -LG], [.0, .0, -H, -H]), BLUE, .20, BLUE, 9, a * u); p.tag('block', p.S(-LG / 2, -1.6)[0], a, E['block'] + .1); q = p.S(-LG / 2, [-3.0, -3.0 - 2.9 * eo(t, E['block'] + .35, .6)]); p.arrow(q[0], q[1], NAVY, 24, a); p.tag('weight', p.S(-LG / 2, -6.75)[0], fade(t, E['block'] + .7, E['end'] + .1), E['block'] + .7); g = fade(t, E['push'], E['end'] + .1)
        for z in np.arange(-1.6, -7.8, -1.2): w = (.5 + .28 * -z) * eo(t, E['push'], .6); p.arrow(*p.S([-LG - .15 - w, -LG - .15], [z, z]), RED, 13, g)
        p.tag('push', p.S(-9.2, -8.9)[0], g, E['push'] + .2)
