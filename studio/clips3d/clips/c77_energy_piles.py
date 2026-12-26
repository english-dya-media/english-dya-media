"""Energy piles: ground stays at 12 degrees, plastic pipes in the cage, winter heat up through a heat pump, summer heat down, piles move a millimeter or two, one part power four parts heat."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['snow'] = flat('c_snow', '#f3f7fb', .8)
else: from ov import *
FILE = '77_energy_piles'; SEED = 77; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -11.0; PY = [-6.4, -3.2, 0., 3.2, 6.4]; DP, RP, DY = 9.6, .56, .27; HPY = 8.55
LABELS = dict(air0=('Winter: 0 °C', 'blue'), air1=('Summer: 30 °C', 'red'), gt=('About 12 °C', 'gr'), pipe=('Plastic pipes', 'navy'), cage=('Steel cage', 'navy'), cold=('Cool water down', 'blue'), warm=('Warmer water up', 'red'), hp=('Heat pump', 'navy'), hot=('Warm water down', 'red'), cool=('Cooler water up', 'blue'), mm=('1 to 2 mm', 'or'), one=('1 part electricity', 'or'), four=('4 parts heat', 'red'))
CO, WA = (.16, .47, .86), (.90, .30, .20)


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.6, -3.0, 9.4), (0, 0, 7.6), top=[(-6, 0, 7.0)], cy=1090); s.shot('D', (0, 0, -2.6), 19.8, 28, 15)
    t = hook(s, "These piles carry a building. | And in winter, | they also heat it.", 'Piles that<br>heat a building', wait=.4)
    t = beat(s, t, 'The ground', 'Always the same', "Ten meters down, | the ground stays at about twelve degrees. | In winter and in summer.", 'D', gt=(1, 0), a0=(2, -.1), a1=(2, .8)); t = max(t, s.E['a1'] + 1.6)
    t = beat(s, t, 'The trick', 'Pipes in the pile', "So before the concrete goes in, | the crew ties plastic pipes to the steel cage. | Later, water flows through them.", 'B', cage=(0, .2), pipe=(1, .1), flow=(2, .2)); t = max(t, s.E['flow'] + 1.9)
    t = beat(s, t, 'In winter', 'Heat comes up', "In winter, the water picks up heat below. | A heat pump makes it warm enough | for the rooms.", 'D', win=(0, .1), hp=(1, 0)); t = max(t, s.E['hp'] + 2.6)
    t = beat(s, t, 'In summer', 'Heat goes down', "In summer, it works the other way around. | The building sends its heat | into the ground.", summ=(0, .1)); t = max(t, s.E['summ'] + 3.4)
    t = beat(s, t, 'The catch', 'The piles move', "Warm piles get a little longer, | cold ones a little shorter. | Only a millimeter or two, | but engineers have to check it.", 'C', up=(0, 0), dn=(1, 0), mm=(2, 0))
    t = beat(s, t, 'And it pays', 'One in, four out', "For one part of electricity, | you get about four parts of heat.", 'A', one=(0, .3), four=(1, .4)); t = max(t, s.E['four'] + 1.8)
    close(s, t, "The piles are there anyway. | They can just as well do two jobs.", 'One pile,<br>two jobs')
    pops(s, 'gt a0 a1 cage pipe hp up dn mm one four'); s.sound('water', s.E['flow'], 2.2, .16); s.sound('water', s.E['win'], 3.4, .14); s.sound('water', s.E['summ'], 3.2, .14)


def season():
    """1 = winter, 0 = summer (how white the ground is)."""
    if HK(.3): return 1.
    if ON('gt-1.0', 'cage-.6'): return 1. if ON('a0-.2', 'a1-.1') else 0.
    if ON('win-.3', 'summ-.1'): return 1.
    return 0.


def build():
    global G, bd, cap, pil, cg, hp, fan, pc
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(-3.0), wave(-7.4, .12)], ['soil', 'sand', 'clay'], ZB, tops=['grass', 'pav', 'snow'], topm=lambda x, y: 0 * x); bd = tower('bd', 7.4, 14.6, 5.6, 'cream', 4, 4, 7, 'slate', hut=False); bd.location = (-4.4, -.2, .02); cap = slab('cap', -7.6, 7.4, -.75, .03, 'conc2', .035, -8.4)
    pil = [halfcyl(f'p{i}', RP, 'conc', 26) for i in range(5)]; b = B(); [b.cyl((.05, y, -DP + .3), (.05, y, 1.0), .035, C['steel'], 8) for y in (-.40, .40)]; [b.cyl((.05, -.42, z), (.05, .42, z), .028, C['steel'], 6) for z in np.arange(-DP + .5, .9, .62)]; cg = b.build('cage')
    hp = B().box((0, 0, .75), (1.5, 1.7, 1.5), C['white']).cyl((.70, 0, .78), (.80, 0, .78), .56, C['slate'], 32).build('hp', None, .05); b = B(); [b.box((.86, .24 * math.cos(a), .78 + .24 * math.sin(a)), (.03, .10 + .40 * abs(math.cos(a)), .10 + .40 * abs(math.sin(a))), C['sky']) for a in (0, math.pi / 2, math.pi, 1.5 * math.pi)]; fan = b.build('fan', None)
    for q in ('a -10.6 -8.8 .7', 's -9.8 8.9 .7', 'f -11.0 9.2 .7', 's -2.0 -9.2 .6'): flora(q, 0)


def pose(t):
    w = season(); G.cut(None, key=w, topm=lambda x, y: np.where((np.abs(y) < 7.9) & (x > -8.8), 1, 2 if w > .5 else 0)); lift = 0.
    if ON('up-.2', 'one-1.0'): lift = .13 * Z('up', .8) * (1 - Z('dn', .8)) - .10 * Z('dn', .8)
    bd.location.z = .02 + lift; cap.location.z = -.75 + lift; B_ = ON('cage-.6', 'win-.9')
    for i, o in enumerate(pil): solid = not (B_ and i == 2 and not ON('flow-.3')); zspan(o, -DP, -.7 + lift, solid); o.location.x, o.location.y = .02, PY[i]
    cg.location = (.03, 0, 6.5 * (1 - Z('cage-.2', 1.0)) if B_ else 0); vis(cg, B_ and ON('cage-.2') and not ON('flow+.5')); hp.location = (-1.3, HPY, .02); fan.location = (-1.3, HPY, .02)


def loops(p, a, down, up, spd=.55, X=.10, only=None):
    """U pipes in the piles and the header to the heat pump, colours for the water going down and up."""
    if a <= .01: return
    for i, y in enumerate(PY):
        if only is not None and i != only: continue
        zt, zb = -.42, -DP + .55; q1, q2 = p.S([y - DY, y - DY], [zt, zb], X), p.S([y + DY, y + DY], [zb, zt], X); c_ = tuple((u + v) / 2 for u, v in zip(down, up)); p.line(q1, down, 11, a, None, 0); p.line(p.S([y - DY, y + DY], [zb, zb], X), c_, 11, a, None, 0); p.line(q2, up, 11, a, None, 0); p.flow(np.concatenate([p.S(np.full(12, y - DY), np.linspace(zt, zb, 12), X), p.S(np.full(12, y + DY), np.linspace(zb, zt, 12), X)]), 14, spd, 4.6, WH, a, ph=.13 * i)
    if only is None: p.line(p.S([PY[0] - DY, HPY], [-.30, -.30], X), down, 9, a, None, 0); p.line(p.S([PY[0] + DY, HPY + .3], [-.50, -.50], X), up, 9, a, None, 0); p.line(p.S([HPY, HPY], [-.30, .1], X), down, 9, a, None, 0); p.line(p.S([HPY + .3, HPY + .3], [-.50, .1], X), up, 9, a, None, 0)


def glow_(p, a, col, k=1.):
    for y in PY: [p.poly(p.S([y - RP - w_, y + RP + w_, y + RP + w_, y - RP - w_], [-1.0, -1.0, -DP - .3, -DP - .3], .06), col, .10 * k, None, 0, a) for w_ in (.25, .55, .85)]


def overlay(p):
    t = p.t; w = season(); r = np.random.default_rng(5); f = 1. if w > .5 and not ON('cage-.6', 'win-.9') else 0.
    if f > 0: [p.dot(np.array([(x + 26 * math.sin(t * 1.3 + 6 * ph)) % 1080, 400 + (yy * 420 + t * 70 * (1 + .4 * ph)) % 420]), 4 + 3 * ph, WH, .9 * min(1, 8 * (1 - ((yy * 420 + t * 70 * (1 + .4 * ph)) % 420) / 420)), 0) for x, yy, ph in zip(r.uniform(0, 1080, 46), r.random(46), r.random(46))]
    sun = FD('a1', 'cage-.8') + FD('summ', 'up-.8')
    if sun > 0: c0 = np.array([930, 520]); [p.line(np.array([c0 + 74 * np.array([math.cos(a + t * .3), math.sin(a + t * .3)]), c0 + 100 * np.array([math.cos(a + t * .3), math.sin(a + t * .3)])]), (1., .72, .18), 11, sun, None, 0) for a in np.arange(0, 6.28, .785)]; p.dot(c0, 58, (1., .74, .22), sun, 0)
    a = 1 - Z('rew', .4) if HK(.4) else 0.; glow_(p, a, WA, .7); loops(p, a, CO, WA)
    p.tg('gt', (0, -8.6), 'gt', 'cage-.7'); a = FD('gt', 'cage-.7'); p.poly(p.S([YL, YH, YH, YL], [-7.4, -7.4, ZB + .1, ZB + .1], .04), GR, .22, None, 0, a); p.tg('air0', (-6.6, 7.0), 'a0', 'a1-.1'); p.tg('air1', (-6.4, 7.0), 'a1', 'cage-.7')
    p.lab('cage', (.1, .4, -1.6), (4.4, .9), 'cage+.9', 'flow-.3'); a = FD('pipe', 'win-.9'); u = Z('pipe', .9)
    if a > 0:
        if not ON('flow'): zb = mix(.3, -DP + .55, u); [p.line(p.S([y_, y_], [.3, zb], .12), (.13, .14, .17), 12, a, None, 3) for y_ in (-DY, DY)]; u > .9 and p.line(p.S([-DY, DY], [zb, zb], .12), (.13, .14, .17), 12, a, None, 3)
        else: loops(p, a, CO, WA, only=2)
    p.lab('pipe', (.1, -DY, -3.6), (-3.6, -2.2), 'pipe+.5', 'win-.9')
    a = FD('win', 'summ-.2'); glow_(p, a, CO); loops(p, a, CO, WA); p.tg('cold', (-6.4, -10.6), 'win+.4', 'summ-.2'); p.tg('warm', (4.6, -10.6), 'win+.9', 'summ-.2'); p.lab('hp', (-.4, HPY, 1.0), (7.0, 5.0), 'hp', 'summ+2.8')
    if a > 0: k = FD('hp+.2', 'summ-.2'); [p.arrow(p.S(y, .2, -.5)[0], p.S(y, 2.2 + .5 * math.sin(t * 5 + y), -.5)[0], RED, 18, k) for y in (-4.5, -.2, 4.1)]
    a = FD('summ', 'up-.8'); glow_(p, a, WA); loops(p, a, WA, CO); p.tg('hot', (-6.4, -10.6), 'summ+.4', 'up-.8'); p.tg('cool', (4.6, -10.6), 'summ+.8', 'up-.8')
    if a > 0: [p.arrow(p.S(y, 2.6, -.5)[0], p.S(y, .7 - .4 * math.sin(t * 5 + y), -.5)[0], RED, 18, a) for y in (-4.5, -.2, 4.1)]
    b = FD('up', 'one-1.0'); up = ON('up', 'dn'); [p.poly(p.S([y - RP, y + RP, y + RP, y - RP], [-.8, -.8, -DP, -DP], .06), WA if up else CO, .42, None, 0, b) for y in PY]; [p.ar((y, -3.4), (y, -1.3), 'up', 'dn', RED, 20, .1) for y in (-3.2, 0, 3.2)]; [p.ar((y, -1.3), (y, -3.4), 'dn', 'one-1.0', BLUE, 20, .1) for y in (-3.2, 0, 3.2)]; p.tg('mm', (0, .9), 'mm', 'one-1.0')
    a = FD('one', 'end+.2')
    if a > 0:
        p.card(70, 1205, 940, 262, a); k = POP('one', .4); p.card(268 - 50 * k, 1382 - 50 * k, 100 * k, 100 * k, a, 16, OR, 1.); p.tag('one', (268, 1262), a); g = FD('four', 'end+.2'); p.arrow((352, 1382), (440, 1382), NAVY, 14, g)
        for j in range(4): k = POP(f'four+{.16 * j:.2f}', .35); k > .02 and p.card(530 + 116 * j - 50 * k, 1382 - 50 * k, 100 * k, 100 * k, a, 16, RED, 1.)
        p.tag('four', (704, 1262), g)
