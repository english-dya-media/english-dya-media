"""House on a slope: cut and fill, half on firm ground, half on new fill, differential settlement, piles through the fill, drain, load on the slope."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['nfill'] = flat('c_nfill', '#c99a63', .95, .20, 1.8)
else: from ov import *
FILE = '104_house_on_a_steep_hill'; SEED = 104; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.6, 11.0, 12.4, -9.4; YC, YF, HW, HX, HH = -3.7, 3.9, 3.15, 5.6, 2.7
def nat(y): y = np.asarray(y, float); return -.50 * y + .10 * np.sin(y * .6)
def cutline(y): y = np.asarray(y, float); return np.where(y < YC, np.minimum(nat(y), (YC - y) * 1.75), np.minimum(nat(y), 0.))
def fillline(y): y = np.asarray(y, float); return np.where(y > YF, np.maximum(nat(y), -(y - YF) * .92), np.where(y > YC, np.maximum(nat(y), 0.), nat(y)))
LABELS = dict(cut=('Cut', 'navy'), fill=('Fill', 'or'), firm=('Firm ground', 'gr'), loose=('New fill', 'red'), sink=('It sinks', 'red'), crack=('Crack', 'red'), pile=('Piles to firm ground', 'gr'), same=('All on firm ground', 'gr'), rain=('Rain', 'blue'), drain=('Drain', 'navy'), slide=('Too much weight', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.3, -.8, 17.2), (.9, -1.0, 11.2), top=[(-3, 0, 5.2), (-6, -9.5, 7.6)], cy=1080, el=20)
    t = hook(s, "The view is great. | But this house stands half on firm ground, | and half on loose soil.", 'A house on<br>a steep hill')
    t = beat(s, t, 'The easy way', 'Cut here, fill there', "On a slope, you need a flat place. | So you cut into the hill, | and push the soil to the front.", 'B', cut=(1, -.2), fill=(2, -.2)); t = max(t, s.E['fill'] + 2.4)
    t = beat(s, t, 'A few years later', 'Half of it sinks', "The back stands on firm ground. | The front stands on new fill, and that sinks. | So the house cracks in the middle.", 'C', hs=(0, -.9), firm=(0, .3), loose=(1, 0), sink=(1, 1.4), crack=(2, .3)); t = max(t, s.E['crack'] + 1.9)
    t = beat(s, t, 'Better', 'One kind of ground', "It's better to go deeper at the front, | with piles right through the fill. | Then the whole house stands on the same firm ground.", pile=(1, -.2), same=(2, .2)); t = max(t, s.E['same'] + 1.9)
    t = beat(s, t, 'Water', 'Catch it behind the house', "Water coming down the hill makes the fill heavy and soft. | A drain behind the house catches it first.", 'B', rain=(0, 0), drain=(1, 0)); t = max(t, s.E['drain'] + 2.6)
    t = beat(s, t, 'The whole hill', 'Can it carry that?', "And one more question: | what does the hill think about all that new weight?", slide=(1, .2)); t = max(t, s.E['slide'] + 2.4)
    close(s, t, "The view is for free. | The foundation isn't.", 'The view is free.<br>The foundation is not.')
    pops(s, 'cut fill firm loose sink crack pile same drain slide'); s.sound('rumble', s.E['cut'], 2.0, .36); s.sound('rumble', s.E['fill'], 2.0, .36); s.sound('rumble', s.E['crack'], 1.0, .60); s.sound('drill', s.E['pile'], 1.4, .26); s.sound('rain', s.E['rain'], 4.4, .30); s.sound('rumble', s.E['slide'], 1.8, .34)


def ct(): return 1. if HK(.0) else (1 - Z('rew', .7) if HK(1.) else (Z('cut-.1', 1.4) if ON('cut-.1') else 0.))
def fl(): return 1. if HK(.0) else (1 - Z('rew', .7) if HK(1.) else (Z('fill', 1.7) if ON('fill') else 0.))
def hs(): return 1. if HK(.0) else (1 - Z('rew', .4) if HK(1.) else (POP('hs', .6) if ON('hs') else 0.))
def bad(): return (1. - Z('rew', .4) if HK(1.) else 1.) if HK() else (Z('sink-.2', 2.0) * (1 - (Z('pile-1.0', .9) if ON('pile-1.0') else 0.)) if ON('sink-.2') else 0.)


def build():
    global G, A, B_, bk, fr, sl1, sl2, prs, drn, grv, ex, ppl, tr
    ys = np.unique(np.concatenate([grid(YL, (HW,), YH, step=.45), np.array([YC, YF, 0.]), np.arange(-6.5, 9.5, .3)])); G = Ground(ys, W, [nat, lambda y: nat(y) - 1.0, lambda y: nat(y) - 4.6], ['nfill', 'soil', 'weath', 'rock'], ZB, surf=fillline, skin=.0, tops=['grass', 'soil', 'nfill'], topm=None); G.stones(34, lambda y, z: z > nat(y) - 1.2 or z > cutline(y) - .3, (.12, .34), z1=-1.6)
    def half(n, y0, y1, side):
        b = B(); x0, x1 = -.35, -.35 - HX; xm = (x0 + x1) / 2; b.box((xm, (y0 + y1) / 2, HH / 2), (HX, y1 - y0, HH), C['cream']); b.prism([(x0 + .42, HH - .02), (xm, HH + 1.75), (x1 - .42, HH - .02)], y0 - (.45 if side < 0 else 0), y1 + (.45 if side > 0 else 0), C['roof'])
        for y in ((y0 + y1) / 2,): b.box((x0 + .02, y, 1.45), (.06, 1.35, 1.15), C['white']).box((x0 + .05, y, 1.45), (.05, 1.12, .92), M['glass'])
        if side > 0: [b.box((x, y1 + .02, 1.45), (1.3, .06, 1.25), C['white']).box((x, y1 + .05, 1.45), (1.1, .05, 1.02), M['glass']) for x in (-1.6, -3.2, -4.8)]; b.box((xm, y1 + .75, .06), (HX * .86, 1.4, .12), C['wood'])
        else: b.cyl((xm + .9, y0 + .9, HH + .7), (xm + .9, y0 + .9, HH + 2.2), .26, C['brick'], 4)
        return b.build(n, None, .03)
    bk = half('bk', -HW, -.004, -1); fr = half('fr', .004, HW, 1); sl1 = slab('sl1', -HW - .1, -.004, -.38, .02, 'conc', .03, -6.2); sl2 = slab('sl2', .004, HW + .1, -.38, .02, 'conc', .03, -6.2); sl2.location.y = .004
    prs = [halfcyl(f'pr{i}', .20, 'conc2', 18) for i in range(3)]; drn = B().cyl((0, 0, 0), (-W + .2, 0, 0), .16, C['white'], 18).build('drn'); grv = slab('grv', YC + .06, YC + .62, -1.35, .02, 'gravel', .012, -W + .1); ex = Excavator('ex', M['yellow']); ppl = people(3); G.plants('f -1.6 -9.2 .8, f -5.0 -9.8 1.0, a -9.6 -8.8 1.1, f -11.4 -6.6 1.0', nat); tr = G.plants('s -1.0 8.4 .8, t -3.4 9.2 .9, a -9.4 9.6 .8', lambda y: fillline(y) if y < 7.5 else nat(y))


def pose(t):
    c, f, h, b = ct(), fl(), hs(), bad(); y = G.y_; N_, CU, FI = nat(y), cutline(y), fillline(y); T = np.where(CU < N_ - .001, mix(N_, CU, c), N_); T = np.where(FI > N_ + .001, N_ + (FI - N_) * f, T); sk = .34 * b * np.clip(y / 2.4, 0, 1) * np.exp(-np.clip((y - 4.4) / 2.6, 0, 9) ** 2)
    G.cut(T, sink=sk, key=(round(c, 3), round(f, 3), round(b, 3)), topm=lambda x, yy: np.where((yy > YC - 2.0) & (yy < YF + .02) & (c > .02), 1, np.where((yy >= YF) & (yy < 7.6) & (f > .02), 2, 0)))
    for o in (bk, fr, sl1, sl2): vis(o, h > .02); o.scale = (1, 1, max(.02, min(h, 1.0)) if o in (bk, fr) else 1)
    th = -.105 * b; dn = 0.
    for o in (fr, sl2): o.rotation_euler.x = th; o.location.z = dn
    p = Z('pile-.1', 1.2) if ON('pile-.1') else 0.
    for i, o in enumerate(prs): v = .75 + 1.05 * i; o.location.y = v; o.location.x = .02; zb = float(nat(v)) - 1.75; zspan(o, mix(-.36, zb, c01(p * 1.5 - .2 * i)), -.36, p > .02)
    d = Z('drain-.1', .7) if ON('drain-.1') else 0.; vis(drn, d > .02); drn.location = (.10, YC + .34, -1.05); vis(grv, d > .02); grv.scale.z = 1.
    k = IO('cut-.6', 'hs-.2', .4, .3) if ON('cut-.6') and not HK() else 0.; digging(ex, -3.6, mix(-1.6, 1.2, Z('fill-.2', 1.2) if ON('fill-.2') else 0.), float(np.interp(-1.0, y, T)) * (1 - c) + .0, -math.pi / 2 if not ON('fill') else math.pi / 2, max(0, NOW[0] - T_('cut')) / 1.7, 1, .60 * k)
    put(ppl[0], -1.4, 4.9 if False else 5.4, float(np.interp(5.4, y, T - sk)), -.7, 1. if f > .95 or f < .02 else 0.); put(ppl[1], -8.4, -.8, float(np.interp(-.8, y, T)), .5, 1.); put(ppl[2], -2.2, -6.6, float(np.interp(-6.6, y, T)), 1.0, 1.)
    for o in tr[:1]: grow(o, .8)


def overlay(p):
    t = p.t; X = .10; b = bad(); f = FD('cut', 'hs-.2')
    if f > 0: v = np.linspace(YC - 2.2, 0, 24); p.line(p.S(v, nat(v), X), NAVY, 6, f, (14, 10), 3); v = np.linspace(0, 7.6, 24); p.line(p.S(v, nat(v), X), NAVY, 6, f, (14, 10), 3)
    p.tg('cut', (-2.4, .55) if False else (-2.2, 2.6), 'cut+.2', 'hs-.3'); p.tg('fill', (3.0, -.85), 'fill+.5', 'hs-.3'); f = FD('fill-.1', 'hs-.4')
    if f > 0: v = np.linspace(-2.6, 2.6, 20); p.curve(p.S(v, 1.5 + .9 * np.cos(v / 2.6 * 1.4), X), OR, 16, f, 2.5)
    p.tg('firm', (-2.0, -2.2), 'firm', 'pile-.9'); p.tg('loose', (3.5, -1.25), 'loose', 'pile-.9'); p.tg('sink', (5.7, 1.6), 'sink', 'pile-.9'); p.ar((4.3, 1.5), (4.3, .2), 'sink', 'pile-.9', RED, 19, X); f = FD('crack', 'pile-.9')
    if f > 0 or (HK(.4) and True): z = np.linspace(0., HH + 1.2, 12); y_ = .07 * np.where(np.arange(12) % 2, 1, -1) + .02; p.line(p.S(y_, z, -.30), (.12, .13, .16), 9 + 6 * b, max(f, (1 - Z('rew', .3)) if HK() else 0.), None, 0)
    p.lab('crack', (-.3, .05, 2.4), (-3.4, 4.5), 'crack+.1', 'pile-.9'); p.lab('pile', (.1, 1.8, -2.0), (5.6, -4.4), 'pile+.7', 'rain-.7'); f = FD('same', 'rain-.7')
    if f > 0: v = np.linspace(-3.4, 3.6, 30); top = np.minimum(np.minimum(nat(v) - 1.0, -.36), cutline(v) - .4); P = np.concatenate([p.S(v, top, X), p.S(v[::-1], nat(v[::-1]) - 3.6, X)]); p.poly(P, GR, .20 + .08 * math.sin(t * 4), None, 0, f)
    p.tg('same', (-1.2, -2.9), 'same+.1', 'rain-.7'); f = FD('rain-.1', 'slide-.9')
    if f > 0:
        r = np.random.default_rng(2); [p.line(p.S([v, v - .05], [z, z + .42], .0), BLUE, 4, .7 * f, None, 0) for v, q in zip(r.uniform(YL, YH, 70), r.uniform(0, 1, 70)) for z in [float(fillline(v)) + 8.0 * (1 - (q + t * 1.6) % 1)] if z < 7.8 and not (abs(v) < 3.6 and z < 4.6)]
        if ON('drain'): v = np.array([-10.2, -7.6, -5.4, YC + .1, YC + .34]); [p.flow(p.S(v, np.array([nat(-10.2) - .5 - .4 * k, nat(-7.6) - .7 - .5 * k, cutline(-5.4) - .5 - .5 * k, -.75 - .1 * k, -1.0]), X), 15, .26, 8, BLUE, f, ph=.4 * k) for k in range(2)]
        else: v = np.array([-10.2, -7.6, -5.4, -3.2, 0., 3.0, 5.4]); [p.flow(p.S(v, np.array([nat(-10.2) - .5, nat(-7.6) - .7, cutline(-5.4) - .5, -.75, -.8, nat(3.) - .15 + .5, nat(5.4) - .1]) - .35 * k, X), 20, .26, 8, BLUE, f, ph=.4 * k) for k in range(2)]
    p.lab('drain', (.15, YC + .34, -1.0), (-6.6, -2.4), 'drain+.4', 'slide-.8'); f = FD('slide', 'end+.4')
    if f > 0: u = Z('slide', 1.5); v = np.linspace(0, 1, 50)[:max(3, int(50 * u))]; y_ = mix(-5.6, 7.9, v); z = mix(float(cutline(-5.6)), float(nat(7.9)), v) - 14.5 * v * (1 - v) * .55; p.curve(p.S(y_, z, X), RED, 13, f, 2.6); p.arrow(p.S(2.0, 6.0, X)[0], p.S(2.0, 4.6, X)[0], RED, 24, f)
    p.tg('slide', (2.0, 6.7), 'slide+.2', 'end+.4')
