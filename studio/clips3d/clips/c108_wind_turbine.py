"""Onshore wind turbine: overturning by the wind, wide gravity foundation, soil on top, cyclic loading, piles on soft ground."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['fnd'] = flat('c_fnd', '#cfccc2', .85, .08, .7)
else: from ov import *
FILE = '108_what_holds_a_wind_turbine_up'; SEED = 108; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.8, 10.8, 12.4, -9.6; RF, ZF, ZE, HT, RR = 5.6, -2.7, -1.9, 9.2, 3.9
LABELS = dict(weight=('Weight: easy', 'gr'), wind=('Wind', 'blue'), lever=('Like a lever', 'red'), plate=('A concrete plate', 'navy'), wide=('20 meters', ''), tons=('Over 1000 tons', 'navy'), soil=('Soil on top', 'or'), lift=('All this must go up', 'red'), cyc=('Push, let go, push, let go', 'red'), loose=('It works loose', 'red'), soft=('Soft ground', ''), pile=('Piles', 'gr'), push=('Push', 'red'), pull=('Pull', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 1.4, 19.6), (0, -3.2, 14.2), top=[(0, 0, HT + RR + .4), (-1, 3, HT + RR - .8)], cy=1080)
    t = hook(s, "This turbine is as tall as a skyscraper. | And the wind pushes at the very top. | So why doesn't it fall over?", 'What holds a<br>wind turbine up?')
    t = beat(s, t, 'The real enemy', 'Not the weight, the wind', "The weight isn't the problem. | The wind pushes at the top, | and the whole tower works like a long lever.", 'B', weight=(0, .1), wind=(1, 0), lever=(2, .2)); t = max(t, s.E['lever'] + 2.0)
    t = beat(s, t, 'Below the grass', 'A giant plate', "So below the grass, there's a giant concrete plate, | twenty meters wide, | and more than a thousand tons heavy.", 'C', plate=(0, .4), wide=(1, 0), tons=(2, 0)); t = max(t, s.E['tons'] + 1.7)
    t = beat(s, t, 'And on top', 'The soil helps, too', "The soil on top helps, too. | To tip the tower over, | the wind would have to lift all of this.", soil=(0, 0), lift=(1, .2)); t = max(t, s.E['lift'] + 2.6)
    t = beat(s, t, 'For 25 years', 'Push, and let go', "But the wind never rests. | It pushes and lets go, millions of times. | On soft ground, the plate would slowly work loose.", cyc=(1, -.2), loose=(2, .4)); t = max(t, s.E['loose'] + 2.2)
    t = beat(s, t, 'On soft ground', 'Long piles', "There, long piles go down to firm ground. | On one side they push, on the other side they pull.", pile=(0, 0), push=(1, 0), pull=(1, 1.1)); t = max(t, s.E['pull'] + 2.2)
    close(s, t, "You only see the tower. | The real giant is below the grass.", 'The real giant<br>is below the grass')
    pops(s, 'weight wind lever plate wide tons soil lift cyc loose pile push pull'); s.sound('rumble', s.E['wind'], 2.6, .26); s.sound('rumble', s.E['cyc'], 4.6, .24, 2); s.sound('drill', s.E['pile'], 2.0, .28)


def ang(t):
    """Lean of the turbine in degrees (to the right)."""
    a = .55 * math.sin(t * .9) * .4
    if HK(): return a
    if ON('lever', 'plate-.8'): a += 2.6 * IO('lever', 'plate-.8', .8, .6)
    if ON('lift', 'cyc-1.0'): a += 5.0 * IO('lift', 'cyc-1.0', 1.0, .6)
    if ON('cyc', 'pile-.8'): a += (1.6 + (2.0 * Z('loose', 1.0) if ON('loose') else 0.)) * (.5 - .5 * math.cos((t - T_('cyc')) * 3.6)) * IO('cyc', 'pile-.8', .3, .5)
    return a
def fnd(): return 1. if HK() or ON('plate-1.0') or not ON('rew') else 1.
def soft(): return Z('loose-.4', .7) if ON('loose-.4') and not HK() else 0.


def build():
    global G, rt, tw, ro, fd, prs, ppl, cv, hs
    ys = np.unique(np.concatenate([grid(YL, YH, step=.45), np.arange(-6.6, 6.65, .2)])); G = Ground(ys, W, [lambda y: -5.6 + .14 * np.sin(y * .6)], ['clay2', 'rock'], ZB, surf=0., skin=.14, tops=['grass'], topm=None); G.stones(22, lambda y, z: abs(y) < RF + .5 and z > ZF - .5, (.12, .32), z1=-1.0)
    rt = empty('rt'); tw, ro = turbine(HT, RR, d=.42, yaw=-.55); tw.parent = rt; tw.location = (.0, 0, -ZF); P = [(0, 0), (RF, 0), (RF, .55), (1.35, 1.75), (1.35, -ZF + .10), (0, -ZF + .10)]; fd = halfrev('fd', P, 'fnd', 40); fd.parent = rt; fd.location = (.03, 0, 0); q = B(); q.cyl((0, 0, -ZF + .02), (0, 0, -ZF + .32), .78, C['fnd'], 28); o = q.build('ped', rt); prs = [halfcyl(f'pr{i}', .34, 'conc2', 20) for i in range(5)]; ppl = people(2)
    hs = tower('hs', 1.0, 1.4, 1.3, 'white', 1, 1, 1, hut=False); hs.location = (-1.4, 2.6, 0); G.plants('a -9.6 -8.6 .9, f -11.0 7.6 1.0, s -3.6 -7.6 .8, t -7.4 6.4 .9, s -2.6 8.6 .8'); w2, r2 = turbine(HT * .55, RR * .55, 'w2', d=.24, yaw=-.55); w2.location = (-10.8, 3.4, 0); globals()['r2'] = r2


def pose(t):
    a = ang(t); th = math.radians(a); yp = RF * .78 if a > 0 else 0.; rt.rotation_euler.x = -th; rt.location = (0, yp - yp * math.cos(th), ZF + yp * math.sin(th)); w = 2.0 if not HK() else 1.6; ro.rotation_euler.x = t * w; r2.rotation_euler.x = t * 1.8 + 1
    y = G.y_; up = np.where(np.abs(y) < RF + .35, np.maximum(0, (yp - y) * math.tan(th)) - np.maximum(0, (y - yp) * math.tan(th)) * .0, 0.); up = up * np.clip((RF + .35 - np.abs(y)) / .35, 0, 1); G.cut(up, sink=0., key=round(a, 2)); p = Z('pile', 1.7) if ON('pile') and not HK() else 0.
    for i, o in enumerate(prs): v = (-4.8, -2.4, 0, 2.4, 4.8)[i]; o.location.y = v; o.location.x = .02; zspan(o, mix(ZF - .02, -8.2, c01(p * 1.4 - .10 * i)), ZF - .02, p > .02)
    put(ppl[0], -1.8, -3.4, 0 if a < 3 else .05, .6, 1.); put(ppl[1], -2.6, 5.0, 0, -.8, 1.)


def overlay(p):
    t = p.t; X = .12; a = ang(t); top = p.px([(0, math.sin(math.radians(a)) * (HT - ZF), HT)])[0]; top = np.array([p.S(math.sin(math.radians(a)) * 4.5, 2., X)[0][0] + 60, 520.]) if top[1] < 440 else top; f = FD('weight', 'wind+.2')
    if f > 0: p.arrow(p.S(-1.6, 6.2, X)[0], p.S(-1.6, 3.4, X)[0], GR, 26, f)
    p.tg('weight', (-4.4, 4.8), 'weight', 'wind+.2'); f = FD('wind', 'plate-.7') + (FD('lift-.2', 'cyc-1.0') if ON('lift-.2') else 0.) + (FD('push', 'end+.2') if ON('push') else 0.)
    if HK(): f = 1 - Z('rew', .3)
    if f > 0: [p.arrow(top + np.array([-330 - 26 * math.sin(t * 3 + i), dy]), top + np.array([-150 - 26 * math.sin(t * 3 + i), dy]), BLUE, 17, min(f, 1.)) for i, dy in enumerate((-70, 0, 70))]
    p.tag('wind', top + np.array([-250, 128]), FD('wind', 'plate-.7'), T_('wind')); p.tg('lever', (5.6, 4.4), 'lever+.1', 'plate-.7'); f = FD('lever', 'plate-.7')
    if f > 0: v = np.linspace(math.radians(100), math.radians(40), 24); p.curve(p.S(5.4 * np.cos(v), 5.4 * np.sin(v), X), RED, 15, f, 2.5)
    p.tg('plate', (0, -6.4), 'plate', 'soil-.7'); f = FD('wide', 'soil-.7')
    if f > 0: p.arrow(p.S(-1.0, ZF - .75, X)[0], p.S(-RF, ZF - .75, X)[0], NAVY, 9, f); p.arrow(p.S(1.0, ZF - .75, X)[0], p.S(RF, ZF - .75, X)[0], NAVY, 9, f)
    p.tg('wide', (0, ZF - .75), 'wide', 'soil-.7'); p.tg('tons', (0, -7.5), 'tons', 'soil-.7'); f = FD('soil-.1', 'cyc-.8')
    if f > 0:
        th = math.radians(a); yp = RF * .78; rot = lambda q: np.stack([yp + (q[:, 0] - yp) * math.cos(th) - 0, q[:, 1] + (yp - q[:, 0]) * math.sin(th)], -1)
        for sg in (-1, 1): q = rot(np.array([(sg * RF, ZF + .60), (sg * 1.45, ZF + 1.80), (sg * 1.45, -.04), (sg * RF, -.04)])); p.poly(p.S(q[:, 0], q[:, 1], X), OR, .38, OR, 5, f)
    p.tg('soil', (-7.6, 2.0), 'soil', 'lift+.1'); p.tg('lift', (-6.6, 2.0), 'lift+.3', 'cyc-.8'); [p.ar((y, .4), (y, 1.7), 'lift+.2', 'cyc-.8', RED, 17, X) for y in (-4.9, -3.3)]; p.tg('cyc', (0, -7.4), 'cyc+.1', 'loose+.2'); f = FD('loose-.3', 'pile+1.0')
    if f > 0: p.poly(p.S([YL + .02, YH - .02, YH - .02, YL + .02], [ZF - .1, ZF - .1, -5.6, -5.6], X), RED, .13, None, 0, f)
    p.tg('loose', (0, -7.4), 'loose+.3', 'pile-.5'); p.tg('soft', (-7.2, -4.4), 'loose', 'end'); p.lab('pile', (.1, 0, -6.6), (3.7, -8.9) if False else (7.6, -7.2), 'pile+.6', 'push-.1'); [p.ar((y, -5.0), (y, -6.7), 'push', 'end+.2', RED, 17, X) for y in (4.8, 2.4)]; [p.ar((y, -6.7), (y, -5.0), 'pull', 'end+.2', GR, 17, X) for y in (-4.8, -2.4)]; p.tg('push', (7.3, -6.0), 'push', 'end+.2'); p.tg('pull', (-7.2, -6.0), 'pull', 'end+.2')
