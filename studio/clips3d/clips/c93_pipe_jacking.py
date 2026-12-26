"""Pipe jacking under a road: two shafts, small machine in front, jacks push pipe after pipe, slippery mud, no over-digging."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '93_pipe_under_a_road'; SEED = 93; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 10.8, 12.4, -8.6; SA, SB, RA, RB, ZP, ZF = -9.4, -5.2, 5.6, 9.4, -4.3, -5.7; R1, R0 = .92, .76; LP, LM = 2.5, 2.2; YR = .9
LABELS = dict(sta=('Start', 'gr'), arr=('Arrive', 'gr'), mach=('Small machine', 'navy'), mud=('Soil comes back as mud', 'or'), jack=('Jacks', 'navy'), nxt=('Next pipe', 'or'), rub=('It rubs on the soil', 'red'), lub=('Slippery mud', 'blue'), dip=('The road sinks', 'red'), toom=('Too much soil out', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.1, -1.6, 20.6), (-5.0, -3.0, 10.4), (.7, -2.5, 10.6), top=[(-1, -7, 7.0)], cy=1070)
    t = hook(s, "The road stays open. | The cars don't notice a thing. | But right below them, a pipe is moving.", 'Pushing a pipe<br>under a road')
    t = beat(s, t, 'Step 1', 'Two shafts', "First, the crew digs two shafts. | One to start from, | and one to arrive in.", 'B', sh=(0, .2), sta=(1, .1), arr=(2, .1)); t = max(t, s.E['arr'] + 1.4)
    t = beat(s, t, 'Step 2', 'First, a small machine', "A small machine goes in first. | It cuts the soil, | and the soil comes back as mud.", 'C', mach=(0, -.2), go=(1, -.2), mud=(2, 0)); t = max(t, s.E['mud'] + 2.6)
    t = beat(s, t, 'Step 3', 'Push, add a pipe, push', "Strong jacks push it forward. | Then they pull back, the next pipe goes in, | and they push again.", jack=(0, 0), pA=(0, .1), ret=(1, 0), pB=(2, 0)); t = max(t, s.E['pB'] + 2.0)
    t = beat(s, t, 'The trick', 'Slippery mud', "The longer the pipe, the harder it rubs on the soil. | So a slippery mud goes in all around it. | Then it slides much more easily.", 'D', rub=(0, .4), lub=(1, .1)); t = max(t, s.E['lub'] + 3.0)
    t = beat(s, t, 'The danger', 'Taking out too much', "But the machine must never take out too much soil. | If it does, the road sinks.", toom=(0, .5), dip=(1, 0)); t = max(t, s.E['dip'] + 2.4)
    close(s, t, "On the other side, the machine comes out. | And up on the road, nobody noticed a thing.", 'Nobody up there<br>noticed a thing')
    pops(s, 'sta arr mach mud jack nxt rub lub dip toom' if 'nxt' in s.E else 'sta arr mach mud jack rub lub dip toom'); s.sound('rumble', s.E['sh'], 1.6, .26); [s.sound('rumble', s.E[k], 1.5, .30) for k in ('go', 'pA', 'pB')]; s.sound('water', s.E['mud'], 2.2, .20); s.sound('rumble', s.E['dip'], 1.6, .50, 6)


STEPS = [('go', 'go'), ('pA-1.05', 'pA'), ('ret', 'pB'), ('rub-.2', 'lub+.5'), ('dip+1.9', 'end+.3')]
def psh(k): a = STEPS[k][1]; return 1. if HK(1.) else (Z(a, 1.5) if ON(a) else 0.)
def rtr(k): a = STEPS[k][0]; return 1. if HK(1.) else (Z(a, .35) if ON(a) else 0.)
def head(): return -5.6 + LP * sum(psh(k) for k in range(5))
def ring(): return -5.3 - LP + LP * psh(0) - LP * sum(rtr(k) - psh(k) for k in range(1, 5))
def shaft(): return 1. if HK(.0) else (1 - Z('rew', .7) if HK(1.2) else (Z('sh', 1.7) if ON('sh') else 0.))
def live(): return HK(.25) or ON('mach')
def dip(y): k = IO('dip', 'end+.1', 1.1, .8) if ON('dip') else 0.; return -.72 * k * np.exp(-((np.asarray(y, float) - YR) / 1.25) ** 2)


def build():
    global tw, G, pipes, shield, wheel, cham, mot, rng, jb, jr, l1, l2, crn, ppl, tr, hk_
    ys = np.unique(np.concatenate([grid(YL, (SA,), (SB,), (RA,), (RB,), YH, step=.5), np.arange(SB, RA, .12)])); xs = grid(0, (3.2,), W, step=.6); G = Ground(ys, W, [lambda y: wave(-2.3, .12)(y), lambda y: wave(-7.0, .12)(y)], ['soil', 'clay2', 'rock'], ZB, surf=0., skin=.10, tops=['grass', 'asph', lit('soil2', .20)], topm=lambda x, y: np.where(np.abs(y - YR) < 2.3, 1, 0), xs=xs); G.stones(26, lambda y, z: abs(z - ZP) < 1.5 or SA - .4 < y < SB + .4 or RA - .4 < y < RB + .4, (.10, .26), z1=-1.0)
    A, B_ = lit('conc', .28), lit('conc2', .28); pipes = [flat_(halftube(f'pp{k}', R0, R1 - .02, B_ if k % 2 else A), ZP) for k in range(4)]; shield = flat_(halftube('shield', R1 - .12, R1, 'orange' if 'orange' in C else 'red'), ZP); wheel = flat_(halfcyl('wheel', R1 + .03, 'yellow', 30), ZP, .03); cham = flat_(halfcyl('cham', R1 - .12, 'soil2', 26), ZP); mot = B().cyl((-.30, -.25, .05), (-.30, -1.25, .05), .30, C['red'], 20).cyl((-.30, -1.25, .05), (-.30, -1.38, .05), .24, C['black'], 20).build('mot', None, .02)
    rng = B().cyl((0, -.22, 0), (0, 0, 0), R1 + .06, C['steel'], 30).build('rng', None, .02); tw = slab('tw', SA, SA + .34, ZF, ZF + 3.0, 'conc2', .01, -3.1); jb = [B().cyl((x, 0, z), (x, 1.05, z), .20, C['yellow'], 16).build(f'jb{i}', None, .02) for i, (x, z) in enumerate(((-.25, .42), (-.25, -.42)))]; jr = [rod(f'jr{i}', .11, C['steel'], 12) for i in range(2)]; l1, l2 = rod('l1', .075, C['blue'], 10), rod('l2', .10, C['soil2'], 10)
    b = B(); [b.box((-1.6, y, (ZF + .1) / 2), (3.2, .12, -ZF + .1), C['steel']) for y in (SA - .06, SB + .06, RA - .06, RB + .06)]; hk_ = b.build('sht'); crn = Crane('cr', M['yellow'], 9., 62); ppl = people(4); tr = Traffic(W, (YR - 1.05, 3.1, 0, '#e8452f'), (YR + 1.05, -2.7, 4, '#2f7fc4', True)); G.plants('a -8.6 9.6 1.0, f -10.8 7.6 1.1, s -3.6 4.6 .8, f -10.6 -4.2 1.1, a -8.6 4.6 .9')
    b = B(); [b.box((-.9 - 2.4 * k, YR, .012), (1.2, .12, .02), C['line']) for k in range(5)]; hk_['ln'] = 0; global ln; ln = b.build('ln')


def pose(t):
    s_, y, h = shaft(), G.y_, head(); d = ZF * s_; T = np.where(((y > SA) & (y < SB)) | ((y > RA) & (y < RB)), d, 0.) + dip(y); lv = live() and s_ > .6; op = (y > SB - .01) & (y < min(h - .25, RA + .01)) & lv
    G.cut(T, gap=(np.where(op, ZP + R1, ZP), np.where(op, ZP - R1, ZP)), dz=np.where((G.X < -3.2) & (((G.Y > SA) & (G.Y < SB)) | ((G.Y > RA) & (G.Y < RB))), -d, 0.), key=(round(s_, 3), round(h, 2), lv, round(float(dip(YR)), 3)), topm=(lambda x, y: np.where(np.abs(y - YR) < 2.3, 1, np.where((x > -3.22) & (((y > SA - .01) & (y < SB + .01)) | ((y > RA - .01) & (y < RB + .01))), 2, 0))) if s_ > .02 else (lambda x, y: np.where(np.abs(y - YR) < 2.3, 1, 0))); hk_.scale.z = max(s_, .02); vis(hk_, s_ > .02); vis(tw, s_ > .97)
    q0 = 1. if HK() else (Z('mach-.4', .8) if ON('mach-.4') else 0.); up = 5.5 * (1 - q0); yt = h - LM
    yspan(shield, yt, h - .15, lv); yspan(cham, h - .62, h - .15, lv); yspan(wheel, h - .15, h + .06, lv)
    for o in (shield, cham, wheel): o.location.z = ZP + up
    mot.location = (0, h - .62, ZP + up); vis(mot, lv)
    lo = None
    for i, o in enumerate(pipes):
        a = STEPS[i + 1][0] + '' ; q = 1. if HK(1.) else (Z(_add(a, .3), .75) if ON(_add(a, .3)) else 0.); y1 = yt - LP * i; yspan(o, y1 - LP + .02, y1 - .02, lv and q > .01); o.location.z = ZP + 6.0 * (1 - q)
        if 0 < q < .999: lo = (y1 - LP / 2, ZP + 6.0 * (1 - q) + R1)
    rg = ring(); vis(rng, lv); rng.location = (0, rg, ZP)
    for o, r_, z in zip(jb, jr, (.42, -.42)): o.location = (0, SA + .34, ZP); vis(o, s_ > .97); bar(r_, (-.25, SA + 1.3, ZP + z), (-.25, rg - .2, ZP + z), lv)
    for o, z in ((l1, -.34), (l2, -.56)): bar(o, (.02 - .3, SB - .5, ZP + z), (-.28, h - .6, ZP + z), lv and h > -4.4)
    k = 1. if HK() or ON('sh+1.0') else 0.; crn.pose(-5.6, (SA + SB) / 2 + .1, 0, 0, .78 * k); mq = 0 < q0 < .999 and not HK(); crn.k = 1. if k > .95 else 0.; top = (lo[0], lo[1]) if lo else ((yt + h) / 2, ZP + up + R1) if mq else ((SA + SB) / 2, 1.9); crn.hang((-.05 if lo or mq else -.6, top[0], top[1]), k > .95)
    put(ppl[0], -1.6, SA + .9, ZF, -.6, 1. if s_ > .97 else 0); put(ppl[1], -2.4, SB - .8, ZF, .6, 1. if s_ > .97 else 0); put(ppl[2], -1.6, RB - 1.0, ZF, 2.6, 1. if s_ > .97 else 0); put(ppl[3], -4.4, SB + 1.4, 0, 1.0, 1.); tr.run(lambda v: float(dip(v)) + .02, .92); ln.location.z = float(dip(YR))


def _add(a, d):
    """Event string plus a delay."""
    m = re.match(r'^([a-zA-Z]+)([+-][\d.]+)?$', a); return f'{m[1]}{float(m[2] or 0) + d:+.3f}'


def overlay(p):
    t = p.t; X = .10; h = head(); live_ = live(); p.tg('sta', ((SA + SB) / 2, -2.4), 'sta', 'mach-.9'); p.tg('arr', ((RA + RB) / 2, -2.4), 'arr', 'mach-.9'); p.tg('mach', (-3.4, -1.5), 'mach+.3', 'jack-.2')
    f = FD('mud-.1', 'jack-.2')
    if f > 0: p.flow(p.S([h - .4, SB - .55, SB - .6, SB - .6], [ZP - .56, ZP - .56, ZP + .4, .7], .1), 13, .55, 8, OR, f)
    p.tg('mud', (-3.0, -6.4), 'mud+.1', 'jack-.2'); p.lab('jack', (.0, SA + .9, ZP + .42), (-8.2, -1.2), 'jack', 'rub-.9')
    for k in ('pA', 'pB'):
        f = FD(k, f'{k}+1.5', .15)
        if f > 0: p.arrow(p.S(ring() - 1.6, ZP, .5)[0], p.S(ring() + .2, ZP, .5)[0], RED, 24, f)
    [p.ar((y + .8, ZP + sg * (R1 + .3)), (y - .3, ZP + sg * (R1 + .3)), 'rub+.2', 'lub', RED, 12, X) for y in (-3.6, -1.6, .4) for sg in (1, -1)]; p.tg('rub', (-1.4, -6.7), 'rub+.2', 'lub-.1')
    f = FD('lub', 'dip-.1')
    if f > 0: e = min(h - .4, SB + .3 + 11 * Z('lub', 1.6)); [p.line(p.S([SB + .1, e], [ZP + sg * (R1 + .07)] * 2, X), BLUE, 13, .85 * f, None, 0) for sg in (1, -1)]; [p.flow(p.S([SB + .1, e], [ZP + sg * (R1 + .07)] * 2, X), 12, .35, 6, WH, f) for sg in (1, -1)]
    p.tg('lub', (-1.4, -6.7), 'lub+.2', 'toom-.3'); f = FD('toom', 'end+.2')
    if f > 0: p.flow(p.S([YR + .9, h + .15, h - .6, -2.], [-1.4, ZP + .6, ZP, ZP - .4], X), 14, .5, 10, RED, f)
    p.tg('toom', (2.2, -6.5), 'toom+.2', 'end+.1'); p.tg('dip', (YR, 2.9), 'dip+.4', 'end+.1'); [p.ar((YR + d, 1.7), (YR + d, .4), 'dip', 'end', RED, 15, X) for d in (-1.0, 1.0)]
