"""Round shaft: earth and water pressure from all sides; a square shaft bends and needs struts; a ring is only squeezed (hoop force); built ring by ring; one-sided unloading makes an egg."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '120_why_are_shafts_round'; SEED = 120; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.6, -11.0; RI, RO, NR, HR = 3.4, 3.8, 5, 1.75; ZF = -NR * HR; PY0, PY1, PD, PX = 5.0, 9.0, -5.6, -6.0
LABELS = dict(all=('From all sides', 'red'), deep=('Deeper: stronger', 'red'), above=('Seen from above', 'a'), bend=('The walls bend', 'red'), strut=('Steel beams in the way', 'navy'), squeeze=('Only squeezed', 'gr'), free=('Free inside', 'gr'), step=('2 m, then a new ring', 'navy'), pit=('A pit right beside it', 'red'), egg=('It becomes an egg', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.0, 20.4), (0, -4.0, 20.4), top=[(-6, 0, 5.0)], cy=1080, el=30)
    t = hook(s, "This shaft is as deep as a ten-story house. | But inside, nothing is in the way: | no beams, no props. Why?", 'Why are<br>shafts round?')
    t = beat(s, t, 'From the outside', 'The ground pushes', "The ground pushes on the wall, from all sides. | And the deeper you go, the stronger it gets.", 'B', all=(0, .3), deep=(1, .2)); t = max(t, s.E['deep'] + 2.2)
    t = beat(s, t, 'A square shaft', 'The walls bend', "In a square shaft, every wall bends inward. | So you need big steel beams, | and they're in the way all day.", sq=(0, -.3), bend=(0, .8), strut=(1, 0)); t = max(t, s.E['strut'] + 2.8)
    t = beat(s, t, 'A round shaft', 'It gets squeezed', "A round wall can't bend like that. | The ground only squeezes it together. | And that's what concrete likes best.", rd=(0, -.2), squeeze=(1, 0), free=(2, .2)); t = max(t, s.E['free'] + 1.8)
    t = beat(s, t, 'Building it', 'Ring by ring', "So you dig two meters, | and close the ring with concrete. | Then the next two meters, and the next ring.", dig=(0, 0), step=(1, 0)); t = max(t, s.E['dig'] + 7.0)
    t = beat(s, t, 'But careful', 'One side is missing', "It only works if the push is the same all around. | Dig a deep pit right beside it, | and the circle becomes an egg.", pit=(1, 0), egg=(2, -.1)); t = max(t, s.E['egg'] + 2.6)
    close(s, t, "Wells and barrels use the same trick. | A circle holds itself.", 'A circle<br>holds itself')
    pops(s, 'all deep bend strut squeeze free step pit egg'); s.sound('rumble', s.E['bend'], 1.4, .40); [s.sound('drill', s.E['dig'] + 1.35 * k, .7, .24) for k in range(5)]; s.sound('rumble', s.E['pit'], 1.4, .34); s.sound('rumble', s.E['egg'], 1.6, .42)


def prog():
    """Rings that are dug (float) and rings that are closed."""
    if HK() or not ON('dig-.6'): return float(NR), float(NR)
    if not ON('dig'): k = 1 - Z('dig-.6', .5); return NR * k, NR * k
    u = (NOW[0] - T_('dig')) / 1.35; n = int(u); f = u - n
    if n >= NR: return float(NR), float(NR)
    sm = lambda v: c01(v) ** 2 * (3 - 2 * c01(v)); return n + sm(f / .5), n + sm((f - .5) / .42)
def pitk(): return Z('pit-.2', 1.2) if ON('pit-.2') and not HK() and not ON('end') else (1 - Z('end', .6) if ON('end') else 0.)


def build():
    global G, rg, ex, ppl, crn, ld, md, lk
    ys = np.unique(np.concatenate([grid(YL, (-RO,), (-RI,), (RI,), (RO,), (PY0,), (PY1,), YH, step=.5), np.linspace(-RO, RO, 47)])); xs = np.unique(np.concatenate([np.arange(0, 4.3, .14), grid(4.4, (-PX,), W, step=.6)])); G = Ground(ys, W, [lambda y: -2.2 + .12 * np.sin(y * .8), lambda y: -6.4 + .16 * np.sin(y * .5)], ['fill', 'soil', 'clay2'], ZB, surf=0., skin=.12, tops=['grass', lit('soil2', .16), 'pav'], topm=None, xs=xs); G.stones(26, lambda y, z: abs(y) < RO + .3 or (PY0 - .3 < y < PY1 + .3 and z > PD - .4), (.10, .30), z1=-1.0)
    rg = [halftube(f'rg{i}', RI, RO, 'conc' if i % 2 else 'conc2', 44) for i in range(NR)]; [setattr(o.location, 'x', .016) for o in rg]; ex = Excavator('ex', M['yellow']); ppl = people(4); crn = Crane('cr', M['orange'], 9.0, 62); ld = B().box((0, 0, 0), (1.2, 1.2, .8), C['navy']).box((0, 0, .42), (1.3, 1.3, .08), C['white']).build('ld', None, .02); md = slab('md', PY0, PY1, PD, PD + .1, 'conc2', .01, PX); G.plants('a -10.2 -8.2 1.0, f -11.2 5.6 1.0, s -3.4 -8.8 .8, t -7.4 -9.4 .8')


def pose(t):
    d, c = prog(); f = -HR * d; k = pitk(); y = G.y_; X, Y = G.X, G.Y; r_ = np.sqrt(X ** 2 + Y ** 2); ip = (y > PY0) & (y < PY1); T = np.where(np.abs(y) < RI + .001, f, np.where(np.abs(y) < RO, -HR * c, np.where(ip, PD * k, 0.))); zz = np.where(r_ < RI + .01, f, np.where(r_ < RO, -HR * c, np.where((Y > PY0) & (Y < PY1) & (X > PX), PD * k, 0.))); G.cut(T, dz=zz - T[None], key=(round(d, 3), round(c, 3), round(k, 3)), topm=lambda x, yy: np.where((np.sqrt(x * x + yy * yy) < RO + .1) & (d > .02), 1, np.where((yy > PY0) & (yy < PY1) & (x > PX - .02) & (k > .02), 1, 0)))
    for i, o in enumerate(rg): h = c01(c - i); zspan(o, -HR * (i + h), -HR * i + (.35 if i == 0 else 0.), h > .03)
    e = IO('dig-.1', 'dig+7.0', .3, .4) if ON('dig-.1') and not HK() else 0.; digging(ex, -2.0, -.6, f, .5 + .8 * math.sin(max(0, t - T_('dig')) * .8), max(0, t - T_('dig')) / 1.35, 1, .56 * e); g = 1. if e < .02 and d > NR - .01 else 0.; put(ppl[0], -1.2, -1.6, f, .5, g); put(ppl[1], -1.9, 1.5, f, -.8, g); put(ppl[2], -1.4, -5.6, 0, .9, 1.); put(ppl[3], -4.8, -5.0, 0, .3, 1.)
    crn.pose(-8.6, .6, 0, 0., .92); z = mix(2.6, -6.4, .5 - .5 * math.cos(t * .55)) if not ON('dig-.8') or ON('dig+7.2') or HK() else 3.0; ld.location = (-2.0 - .5, .6, z); crn.hang((-2.5, .6, z + .5), True); vis(md, k > .97)


def overlay(p):
    t = p.t; X = .10; f = FD('all', 'sq-.1') if not HK() else 0.
    if f > 0:
        for i, z in enumerate(np.linspace(-.9, ZF + .5, 6)): L_ = .8 + .42 * i; u = Z('all', .5) if i < 2 else (Z('deep-.2', .6) if ON('deep-.2') else .55 * Z('all', .5)); [p.arrow(p.S(s_ * (RO + .15 + L_ * u + .02), z, X)[0], p.S(s_ * (RO + .12), z, X)[0], RED, 11 + 2.2 * i * u, f) for s_ in (-1, 1)]
    p.tg('all', (-7.6, 1.3) if False else (0, -4.4), 'all+.2', 'sq-.2'); p.tg('deep', (0, -7.4), 'deep+.2', 'sq-.2')
    a = FD('sq', 'dig-.7') if not HK() else 0.; b = FD('egg-.6', 'end-.1') if ON('egg-.6') and not HK() else 0.; f = max(a, b)
    if f > 0:
        p.card(150, 452, 780, 850, f); p.tag('above', (540, 502), f); C0 = np.array([540., 900.]); R = 212.; WC = (.70, .69, .65); sq = f if ON('sq') and not ON('rd') else (1 - Z('rd', .35) if ON('rd') and not ON('rd+.4') else 0.)
        if sq > 0 and not ON('dig'):
            e = (Z('bend', .9) if ON('bend') else 0.) * (1 - (.72 * Z('strut+.3', .6) if ON('strut+.3') else 0.)); v = np.linspace(-1, 1, 30); h = R * .92; ins = 62 * e * np.cos(v * math.pi / 2) ** 1.2; P = np.concatenate([np.stack([v * h, -h + ins], -1), np.stack([h - ins, v * h], -1), np.stack([-v * h, h - ins], -1), np.stack([-h + ins, -v * h], -1)]) + C0; st = Z('strut', .5) if ON('strut') else 0.
            if st > 0:
                for q in (-.36, .36): i_ = 62 * e * math.cos(q * math.pi / 2) ** 1.2; L_ = (h - i_) * st; p.line([C0 + (-L_, q * h), C0 + (L_, q * h)], NAVY, 24, sq, None, 0); p.line([C0 + (q * h, -L_), C0 + (q * h, L_)], NAVY, 24, sq, None, 0)
            p.line(np.concatenate([P, P[:2]]), WC, 40, sq, None, 0)
            for q in (-.7, -.35, 0, .35, .7):
                i_ = 62 * e * math.cos(q * math.pi / 2) ** 1.2
                for n in ((0, -1), (1, 0), (0, 1), (-1, 0)): n = np.array(n, float); m = np.array([-n[1], n[0]]); p.arrow(C0 + n * (h + 108) + m * q * h, C0 + n * (h + 26 - i_ * .7) + m * q * h, RED, 12, sq)
            p.tag('bend', C0 + (0, 0), FD('bend+.3', 'strut-.1') if ON('bend+.3') else 0., T_('bend+.3')); p.tag('strut', C0 + (0, 352), FD('strut+.2', 'rd'), T_('strut+.2')) if ON('strut+.2') else None
        rd = min(f, Z('rd+.2', .4)) if ON('rd+.2') and (a > 0 or b > 0) else 0.
        if rd > 0:
            g = Z('egg', 1.2) if ON('egg') else 0.; v = np.linspace(0, 2 * math.pi, 90); cx = np.cos(v); P = np.stack([R * cx * (1 + np.where(cx > 0, .30 * g, -.03 * g)), R * np.sin(v) * (1 - .13 * g)], -1) + C0; sz = Z('squeeze', .7) if ON('squeeze') and not ON('dig') else 0.; p.line(P, tuple(mix(np.array(WC), np.array((.45, .74, .52)), sz * .8)), 42, rd, None, 0)
            for q in np.linspace(0, 2 * math.pi, 17)[:-1]:
                n = np.array([math.cos(q), math.sin(q)])
                if g > 0 and n[0] > .55: continue
                e = np.array([R * n[0] * (1 + (.30 * g if n[0] > 0 else -.03 * g)), R * n[1] * (1 - .13 * g)]); w_ = 12; p.arrow(C0 + e + n * 112, C0 + e + n * 30, RED, w_, rd)
            if sz > 0:
                for q in np.linspace(0, 2 * math.pi, 9)[:-1] + math.pi / 8:
                    for s_ in (-1, 1): z = np.linspace(q + s_ * .30, q + s_ * .06, 8); p.curve(np.stack([R * np.cos(z), R * np.sin(z)], -1) + C0, GR, 11, rd * sz, 2.4)
            if ON('squeeze') and not ON('dig'): p.tag('squeeze', C0 + (0, -34), FD('squeeze+.2', 'dig-.7') if ON('squeeze+.2') else 0., T_('squeeze+.2')); p.tag('free', C0 + (0, 44), FD('free', 'dig-.7'), T_('free'))
            if ON('egg'): p.tag('egg', C0 + (0, 0), FD('egg+.3', 'end-.1') if ON('egg+.3') else 0., T_('egg+.3'))
    p.tg('step', (0, 1.7), 'step', 'pit-1.6'); p.tg('pit', (6.4, 1.2), 'pit+.3', 'egg-.6')
