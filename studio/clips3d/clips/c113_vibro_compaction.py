"""Vibro compaction: loose hydraulic sand fill, depth vibrator with water jet, pulled up in steps, crater refilled, grid of points, dense sand."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['dens'] = flat('c_dens', '#c79a4c', .95, .10, 2.2); C['crat'] = flat('c_crat', '#dcb873', .95, .12, 1.6)
else: from ov import *
FILE = '113_shaking_sand_together'; SEED = 113; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.8, 9.8, 12.4, -9.6; ZT, RC = -7.0, 1.72; P_ = [-5.1, -1.7, 1.7, 5.1]; N1 = 1
LABELS = dict(loose=('Loose sand', 'red'), needle=('Vibrator', 'navy'), jet=('Water helps', 'blue'), jump=('Grains fall closer', 'gr'), crat=('The surface sinks', 'red'), fill=('Add new sand', 'or'), nxt=('2 to 3 m apart', 'navy'), dens=('Dense sand', 'gr'), quake=('Now it can shake', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.7, 18.2), (P_[N1] + .6, -4.4, 9.6), top=[(-5, 0, 6.4)], cy=1080)
    t = hook(s, "This new land is made of loose sand. | In an earthquake, it would turn into soup. | So first, it gets a good shake.", 'Shaking sand<br>together')
    t = beat(s, t, 'The problem', 'Too much space', "The sand was just dumped into the sea. | So its grains lie loosely, | with a lot of space between them.", 'C', loose=(1, 0)); t = max(t, s.E['loose'] + 2.0)
    t = beat(s, t, 'The tool', 'A shaking needle', "A long steel needle hangs from a crane. | Its tip shakes hard, | and water helps it on the way down.", 'B', needle=(0, .2), dn=(0, 1.2), jet=(2, 0)); t = max(t, s.E['jet'] + 1.8)
    t = beat(s, t, 'Then', 'Slowly up again', "Then it comes up again, step by step. | The grains around it jump, | and fall closer together.", 'C', up=(0, 0), jump=(2, 0)); t = max(t, s.E['jump'] + 2.6)
    t = beat(s, t, 'At the top', 'It needs more sand', "Now the same sand needs less space. | So the surface sinks, | and a truck brings some more.", 'B', crat=(1, 0), fill=(2, 0)); t = max(t, s.E['fill'] + 2.0)
    t = beat(s, t, 'Again and again', 'Point by point', "Then comes the next point, two or three meters away, | until the whole field is dense.", nxt=(0, .3), dens=(1, .2)); t = max(t, s.E['dens'] + 2.4)
    close(s, t, "It's still the same sand. | But now, it holds.", 'The same sand.<br>But now it holds.')
    pops(s, 'loose needle jet jump crat fill nxt dens'); s.sound('water', s.E['dn'], 2.6, .26); s.sound('drill', s.E['dn'], 2.8, .30); s.sound('drill', s.E['up'], 4.6, .28); s.sound('rumble', s.E['fill'], 1.6, .34); s.sound('drill', s.E['nxt'], 3.0, .26)


def done(i):
    """(share compacted from the bottom, new sand on top) of a point."""
    if HK(1.): return (1 - Z('rew', .7), 1.)
    if i == N1: return (Z('up', 4.8) if ON('up') else 0., Z('fill+.2', 1.4) if ON('fill+.2') else 0.)
    k = {2: 0, 3: 1, 0: 2}[i]; a = f'nxt+{.75 + .95 * k:.2f}'; return (Z(a, 1.0) if ON(a) else 0., Z(a, 1.4) if ON(a) else 0.)
def tip():
    """(y, z) of the vibrator tip."""
    if HK(1.): return P_[3] if False else P_[3], mix(1.6, 2.4, Z('rew', .8))
    if not ON('dn'): return P_[N1], 1.6
    if not ON('up'): return P_[N1], mix(1.6, ZT + .1, Z('dn', 2.8))
    if not ON('crat+.8'): n = 9; u = c01((NOW[0] - T_('up')) / 4.8); v = (math.floor(u * n) + min(1., (u * n % 1) * 2.4)) / n; return P_[N1], mix(ZT + .1, 1.2, min(1, v))
    for k, i in enumerate((2, 3, 0)):
        a = T_('nxt') + .75 + .95 * k
        if NOW[0] < a + .82: y0 = P_[N1] if k == 0 else P_[(2, 3, 0)[k - 1]]; m = c01((NOW[0] - a + .35) / .30); d = max(0, NOW[0] - a); z = 1.6 - (1.6 - ZT) * (math.sin(math.pi * min(1, d / .82)) if d > 0 else 0); return mix(y0, P_[i], m), z
    return P_[0], 1.8


def build():
    global G, col, ndl, tipo, crn, trk, ppl, sea
    ys = np.unique(np.concatenate([grid(YL, YH, step=.4), np.arange(-7.2, 7.25, .2)])); G = Ground(ys, W, [lambda y: ZT - .15 + .10 * np.sin(y * .7)], ['sand', 'clay2'], ZB, surf=0., skin=0., tops=['sand', 'crat'], topm=None); G.stones(8, lambda y, z: z > ZT - .3, (.08, .2), z1=ZT - .4); col = [halfcyl(f'co{i}', RC, 'dens', 30) for i in range(4)]
    for i, o in enumerate(col): o.location.x = .010 + .002 * i; o.location.y = P_[i]
    ndl = rod('ndl', .20, M['steel'], 18); b = B(); b.cyl((0, 0, .75), (0, 0, 3.0), .32, C['red'], 24).cyl((0, 0, 0), (0, 0, .75), .04, M['dark'], 24, .32).cyl((0, 0, 3.0), (0, 0, 3.4), .32, C['red'], 24, .2); [b.box((s_ * .36, 0, 1.9), (.10, .06, 1.5), M['dark']) for s_ in (-1, 1)]; [b.box((0, s_ * .36, 1.9), (.06, .10, 1.5), M['dark']) for s_ in (-1, 1)]; tipo = b.build('tip'); crn = Crane('cr', M['yellow'], 13.5, 74); trk = Tipper('trk', M['white'], M['orange']); ppl = people(3)


def pose(t):
    y = G.y_; X, Y = G.X, G.Y; dz = np.zeros_like(X)
    for i in range(4):
        c, f = done(i); d = (c ** 1.5 if i != N1 else (Z('crat-.2', 1.0) if ON('crat-.2') else .35 * c) if not HK() else c) * (1 - f) if not HK() else 0.; dz = dz - 1.0 * d * np.exp(-(((Y - P_[i]) / 1.25) ** 2 + ((X + .2) / 1.3) ** 2) ** 1.3)
    T = dz[0]; G.cut(T, dz=dz - T[None], key=round(float(dz.sum()), 2), topm=None)
    for i, o in enumerate(col): c, f = done(i); zspan(o, ZT, mix(ZT, float(np.interp(P_[i], y, T)) - .02, c), c > .01)
    ty, tz = tip(); sh_ = .05 * math.sin(t * 70) * (1 if ON('dn', 'crat') or ON('nxt+.4') else 0); tipo.location = (.10 + sh_, ty + sh_ * .6, tz); tipo.rotation_euler.z = t * 9; bar(ndl, (.10, ty, tz + 3.3), (.10, ty, max(tz + 3.4, 6.4 if tz < 2 else tz + 9.)), True); top = max(tz + 3.4, 6.4 if tz < 2 else tz + 9.)
    k = 1.; crn.pose(-6.8, ty + .15, 0, 0., .86 * k); crn.k = 1.; crn.hang((.10, ty, top), True)
    a = IO('fill-.6', 'nxt+.2', .5, .4) if ON('fill-.6') and not HK() else 0.; trk.root.location = (-1.9, P_[N1] + 3.4, .02); trk.root.rotation_euler = (0, 0, math.pi / 2); trk.body.rotation_euler.y = -.62 * (Z('fill', .9) if ON('fill') else 0.); machine(trk.root, .60 * a); put(ppl[0], -1.4, -8.0, 0, .8, 1.); put(ppl[1], -2.4, 8.2, 0, -.9, 1.); put(ppl[2], -1.0, -7.4, 0, 1.2, 1.)


GR_ = None
def overlay(p):
    global GR_
    t = p.t; X = .20; ty, tz = tip(); p.lab('needle', (.3, P_[N1], tz + 2.2), (3.6, 4.6), 'needle', 'up-.8'); f = FD('jet', 'up-.2')
    if f > 0: [p.flow(p.S([ty, ty + s_ * .5, ty + s_ * .9], [tz + .1, tz + .5, tz + 1.6], X), 6, .9, 9, BLUE, f) for s_ in (-1, 1)]
    if ON('dn') and not HK() and (NOW[0] < T_('crat')) and p.px([(.3, P_[N1], tz + 1.4)])[0][1] > 520: p.waves((.3, P_[N1], tz + 1.4), min(1., FD('dn+.3', 'crat')), OR, 92, .7, 2)
    p.tg('jet', (4.4, -6.2), 'jet+.1', 'up-.4'); p.tg('crat', (P_[N1], 2.2) if False else (3.4, 2.4), 'crat', 'fill+.1'); p.tg('fill', (-5.6, 2.8), 'fill+.2', 'nxt'); p.arrow(p.S(P_[N1] + .9, 1.8, X)[0], p.S(P_[N1] + .1, -.1, X)[0], OR, 18, FD('fill+.5', 'nxt')) if ON('fill+.5') else None
    f = FD('loose-.8', 'needle-.8') + (FD('up+.3', 'crat-.8') if ON('up+.3') else 0.)
    if f > 0:
        GR_ = GR_ or packs2(205, 21, 5, .22); L_, D_ = GR_; cx, cy, R = 800., 1180., 205.; k = c01((NOW[0] - T_('jump') + .5) / 1.8) if ON('jump-.5') else 0.; q = mix(L_, D_, k * k * (3 - 2 * k)); j = (k > 0) * (1 - k) * 7; lens(p, cx, cy, R, f, (.80, .90, .97)); sh_ = np.random.default_rng(int(t * 24)).uniform(-1, 1, q.shape) * j
        for (x, z) in q + sh_: v = np.linspace(0, 2 * math.pi, 14); p.poly(np.stack([cx + x + 20.5 * np.cos(v), cy + z + 20.5 * np.sin(v)], -1), (.88, .68, .36), 1., (.55, .38, .16), 3, f)
    p.tg('loose', (-5.6 if False else -4.3, -3.4), 'loose', 'needle-.8'); p.tg('jump', (-4.3, -3.4), 'jump+.2', 'crat-.8'); f = FD('nxt', 'dens+.2')
    if f > 0: p.arrow(p.S(0, 1.2, X)[0], p.S(P_[1] + .1, 1.2, X)[0], NAVY, 11, f); p.arrow(p.S(0, 1.2, X)[0], p.S(P_[2] - .1, 1.2, X)[0], NAVY, 11, f)
    p.tg('nxt', (0, 2.3), 'nxt', 'dens+.2'); p.tg('dens', (0, -8.4), 'dens+.6', 'end+.2')
