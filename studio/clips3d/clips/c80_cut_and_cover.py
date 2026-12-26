"""Cut and cover: trench, box, street back on top; walls first, lid first, street open again, digging below floor by floor, floors hold the walls apart, box wants to float, trains."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; import kit
else: from ov import *
FILE = '80_cut_and_cover'; SEED = 80; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.6; YI, YO, ZW = 4.5, 5.05, -9.5; R1, R0 = -1.05, -1.65; M1, M0 = -4.15, -4.55; S1, S0 = -7.35, -8.15; ZG = -2.7
LABELS = dict(wall=('Walls first', 'navy'), lid=('Then the roof', 'or'), open=('Street open again', 'gr'), dig=('Dig below the roof', 'or'), floor=('Floors hold the walls apart', 'gr'), gw=('Groundwater', 'blue'), up=('Water pushes up', 'blue'), heavy=('Heavy floor slab', 'navy'), hall=('Ticket hall', 'navy'), plat=('Platform', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.4, 11.6), (0, .4, 13.4), top=[(-8, 8, 6.0)], cy=1090)
    t = hook(s, "There's a metro station under this street. | And nobody ever bored a tunnel for it.", 'A metro<br>under your street', wait=.8)
    t = beat(s, t, 'The simple way', 'Dig, build, cover', "Dig a trench, | build a box in it, | and put the street back on top. | It sounds easy. | But the street can't stay closed for years.", None, trench=(0, .1))
    t = beat(s, t, 'So first', 'Two walls', "So first, two walls go deep into the ground, | one on each side.", 'C', wall=(0, .2)); t = max(t, s.E['wall'] + 2.0)
    t = beat(s, t, 'The trick', 'Start with the roof', "Then comes the trick: | the roof goes in first. | A few months later, | the street is open again.", lid=(1, -.2), open=(3, 0)); t = max(t, s.E['open'] + 1.6)
    t = beat(s, t, 'Below', 'Floor by floor', "Below the roof, the digging goes on, | one floor at a time. | Each floor holds the walls apart.", 'B', dig=(0, .2), dig2=(1, .5), floor=(2, 0)); t = max(t, s.E['dig2'] + 3.0)
    t = beat(s, t, 'And the water?', 'It wants to float', "An empty box in the groundwater | wants to float like a boat. | So the lowest slab is thick and heavy.", gw=(0, .2), up=(1, 0), heavy=(2, 0))
    t = beat(s, t, 'Finally', 'The trains', "Then come the tracks and the trains.", train=(0, 0)); t = max(t, s.E['train'] + 2.8)
    close(s, t, "Are the stairs to your metro short? | Then it was probably built this way.", 'Short stairs?<br>Cut and cover.')
    pops(s, 'wall lid open floor gw heavy'); s.sound('drill', s.E['trench'], 1.2, .18); s.sound('rumble', s.E['wall'], 1.6, .30, 4); s.sound('rumble', s.E['lid'] + .9, .7, .40, 4); s.sound('drill', s.E['dig'], 1.8, .16); s.sound('drill', s.E['dig2'], 2.0, .16); s.sound('water', s.E['gw'], 2.4, .14); s.sound('rumble', s.E['train'], 2.6, .30, 3)


def st():
    """(walls, trench depth, lid, street back, depth below the roof, mid slab, base slab, stage 1 = finished)."""
    if HK(.4): return 1., 0., 1., 1., -S0, 1., 1.
    if not ON('wall-.6'): k = IO('trench', 'wall-1.4', 1.0, .7); return 0., 1.7 * k, 0., 0., 0., 0., 0.
    if not ON('lid-.6'): return Z('wall', 1.7), 0., 0., 0., 0., 0., 0.
    k = Z('lid-.6', .9); l = Z('lid+.4', .6); b = Z('open-.7', .7); tr = 1.7 * k * (1 - b) if not ON('open+.1') else 0.
    d1 = Z('dig', 1.7); m = Z('dig2-.4', .5); d2 = Z('dig2', 1.8); s = Z('dig2+1.9', .5); dep = -R0 + (-M0 + R0) * d1 + (-S0 + M0) * d2; return 1., tr, l, b, dep if d1 > 0 else 0., m if ON('dig2-.4') else 0., s if ON('dig2+1.9') else 0.


def build():
    global G, wl, lid, mid, base_, road, tr, ex, tn, ppl, bk, tw, rl, stp, pf
    ys = grid(YL, (-YO,), (-YI,), (YI,), (YO,), YH, step=.4); G = Ground(ys, W, [wave(-3.1), wave(-7.9, .12)], ['fill', 'sand', 'clay'], ZB, tops=['pav', 'soil2'], topm=lambda x, y: 0 * x); G.stones(24, lambda y, z: abs(y) < YO + .4, (.12, .32))
    wl = [slab(f'w{i}', y, y + YO - YI, ZW, -.04, 'conc', .03, -W, 't') for i, y in enumerate((-YO, YI))]; lid = slab('lid', -YI, YI, R0, R1, 'conc2', .03, -W, 't'); mid = slab('mid', -YI, YI, M0, M1, 'conc2', .03, -W, 't'); base_ = slab('base', -YI, YI, S0, S1, 'conc2', .03, -W, 't'); road = roadx('road', -4.0, 4.0, W, .02); tr = Traffic(W, (-1.9, 3.2, 1.0, '#d8432e'), (1.9, -2.8, 4.0, '#1f3a68', True), (-1.9, 3.2, 7.5, '#e8a21c'))
    bk = B().box((-10.2, 0, (S0 + R0) / 2), (.2, 2 * YI, R0 - S0), C[lit('conc', .30)]).build('bk'); tw = [tower('t0', 6.0, 4.0, 5.0, 'terra', 4, 4, 3, 'slate', shop=True, hut=False), tower('t1', 6.0, 4.0, 6.0, 'cream', 5, 4, 3, 'slate', shop=True, hut=False)]; tw[0].location = (-4.4, -7.7, .02); tw[1].location = (-4.4, 7.7, .02)
    ex = Excavator('ex', M['yellow']); tn = [Train(2, '#d8432e', 'x', 5.4), Train(2, '#2f6fb5', 'x', 5.4)]; ppl = people(4); rl = [railsy(f'r{i}', 0, 0, 1) if False else rails(f'r{i}', y, W, S1 + .02) for i, y in enumerate((-2.9, 2.9))]; pf = slab('pf', -1.35, 1.35, S1, S1 + .85, 'white', .03, -10.0, 't')
    b = B(); [b.box((x, 0, (S1 + M0) / 2), (.42, .42, M0 - S1), C['white']) for x in (-1.2, -4.4, -7.6)]; [b.box((x, 0, (M1 + R0) / 2), (.42, .42, R0 - M1), C['white']) for x in (-1.2, -4.4, -7.6)]; stp = b.build('cols')


def pose(t):
    w, tr_, l, b, dep, m, s = st(); Y = G.y_; ins = np.abs(Y) < YI - .001; top = np.where(ins, R0, -20.); bot = np.where(ins, -max(dep, -R0), -20.); T = np.where(np.abs(Y) < (YI if w > .5 else YI), -tr_, 0.)
    G.cut(T, gap=(top, bot) if dep > -R0 + .02 else None, key=(round(tr_, 3), round(dep, 3)), topm=lambda x, y: np.where((np.abs(y) < YI) & (tr_ > .05), 1, 0)); vis(bk, dep > -R0 + .05); bk.scale.z = 1.
    for o in wl: axis_(o, 1.); o.location.z = -.04; o.scale.z = max(w, .004); vis(o, w > .01)
    vis(lid, l > .02); lid.location.z = R1 + 3.2 * (1 - l) ** 2; vis(mid, m > .02); mid.location.z = M1; mid.scale.x = max(m, .01); vis(base_, s > .02); base_.location.z = S1; base_.scale.x = max(s, .01)
    vis(road, (b > .9 and tr_ < .05) or (w < .3 and tr_ < .02 and not HK(.4) and not ON('wall')) or HK(.4)); run = HK(.3) or ON('open+.2'); tr.run(.06, 1. if run else 0., size=1.1); fin = HK(.35) or ON('train-.3'); k = 1. if HK(.3) else POP('train-.3', .5) if fin else 0.
    for o in rl: vis(o, fin)
    vis(pf, fin); pf.scale.z = max(k, .01); vis(stp, fin)
    for i, q in enumerate(tn):
        y = (-2.9, 2.9)[i]; u = (-9.5 + 9.0 * Z(.2 + .5 * i, 2.4)) if HK() else (-9.5 + 9.0 * Z(f'train+{.3 + .7 * i:.1f}', 2.0)); q.at(u if fin else -40, y, S1 + .10, -11.5, 6., .86 * k)
    d1 = IO('dig-.1', 'dig2-.5', .3, .3) if not HK() else 0.; d2 = IO('dig2+.2', 'dig2+2.0', .3, .3) if not HK() else 0.; a = max(d1, d2); digging(ex, -2.6, .6, -max(dep, .1) if d1 > d2 or d2 > 0 else 0, .5, t * .6, 1, .40 * a)
    e0 = IO('trench', 'wall-1.2', .3, .3) if not HK() else 0.
    if e0 > 0: digging(ex, -3.2, .8, -tr_, .5, t * .6, 1, .62 * e0)
    for i, (o, (x, y, z)) in enumerate(zip(ppl, ((-.7, -2.4, M1), (-.9, 1.9, M1), (-.6, -.5, S1 + .85), (-1.9, .6, S1 + .85)))): put(o, x, y, z, .3 + 1.7 * i, .92 * k if fin else 0.)


def overlay(p):
    t = p.t; w, tr_, l, b, dep, m, s = st(); X = .1; p.tg('wall', (0, -4.9), 'wall+.2', 'lid-.5'); [p.ar((y, .9), (y, -1.4), 'wall', 'lid-.6', NAVY, 22, .3) for y in (-4.78, 4.78)]
    p.tg('lid', (0, 3.6), 'lid', 'open-.5', -1.); p.tg('open', (0, 3.8), 'open', 'dig-.5', -3.); p.tg('dig', (0, -9.3), 'dig+.2', 'floor-.2'); p.tg('floor', (0, -9.3), 'floor', 'gw-.4')
    f = FD('floor', 'gw-.4')
    if f > 0:
        for z in (( R0 + R1) / 2, (M0 + M1) / 2) + (((S0 + S1) / 2,) if s > .9 else ()):
            for sg in (-1, 1): q = p.S([sg * 2.0, sg * 4.2], [z, z], X); p.arrow(q[0], q[1], GR, 15, f)
    f = FD('gw', 'end')
    if f > 0:
        for a, c in ((YL, -YO), (YO, YH)): yy = np.linspace(a, c, 30); z = ZG + .04 * np.sin(yy * 3 + t * 2); p.poly(np.concatenate([p.S(yy, z, .06), p.S([c, a], [ZB + .1, ZB + .1], .06)]), BLUE, .26, None, 0, f); p.line(p.S(yy, z, .06), BLUE, 6, f, None, 2)
        p.poly(p.S([-YO, YO, YO, -YO], [ZW, ZW, ZB + .1, ZB + .1], .06), BLUE, .26, None, 0, f)
    p.tg('gw', (-7.6, -3.9), 'gw', 'train-.2'); [p.ar((y, S0 - 2.0), (y, S0 - .15), 'up', 'train-.3', BLUE, 22, X) for y in (-3.2, 0, 3.2)]; p.tg('up', (-1.7, -6.75), 'up+.1', 'train-.3'); p.lab('heavy', (.1, 1.4, (S0 + S1) / 2), (1.5, -5.3), 'heavy', 'train-.3'); [p.ar((y, S1 + 1.9), (y, S1 + .1), 'heavy+.2', 'train-.3', NAVY, 22, X) for y in (-3.9, 3.7)]
    p.tg('hall', (0, -2.1), 'train+1.6', 'end+.4'); p.tg('plat', (0, -5.1), 'train+2.0', 'end+.4')
