"""Seismic refraction / MASW: hammer blow, geophones, waves faster in rock, travel times, picture of the layers, borehole to confirm."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '116_listening_to_the_ground'; SEED = 116; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.0, 11.0, 12.4, -8.8; YS = -8.6; GP = np.linspace(-6.4, 9.2, 11); V1, V2 = 2.4, 9.6
def top2(y): y = np.asarray(y, float); return -2.9 - 1.5 / (1 + np.exp(-(y - 2.2) * 1.4)) + .15 * np.sin(y * .9)
LABELS = dict(ham=('One blow', 'red'), geo=('Tiny microphones', 'navy'), slow=('Loose soil: 400 m/s', 'or'), fast=('Rock: 3000 m/s', 'gr'), first=('Who hears it first?', 'navy'), tm=('Time', 'a'), ds=('Distance', 'a'), line=('Two lines, two layers', 'gr'), pic=('A picture of the ground', 'gr'), hole=('One borehole to check', 'navy'), soil=('Loose soil', ''), rock=('Rock', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -.8, 21.0), (.4, -1.8, 13.4), top=[(-3, 0, 3.6)], cy=1075)
    t = hook(s, "How deep is the rock here? | You could drill a lot of holes. | Or you hit the ground once, and listen.", 'Listening to<br>the ground')
    t = beat(s, t, 'What you need', 'A hammer and some ears', "All it takes is a sledgehammer, | and a row of tiny microphones, stuck into the grass.", 'B', ham0=(0, 0), geo=(1, 0)); t = max(t, s.E['geo'] + 1.8)
    t = beat(s, t, 'One blow', 'A wave runs off', "One blow, | and a wave runs through the ground. | In loose soil, it's slow. In rock, it's seven times faster.", hit=(0, .1), slow=(2, -.2), fast=(2, 1.5)); t = max(t, s.E['fast'] + 2.2)
    t = beat(s, t, 'So who is first?', 'The detour wins', "Far away, something funny happens. | The wave that went down to the rock | gets there first, although its way was longer.", hit2=(0, .2), first=(2, 0)); t = max(t, s.E['first'] + 2.2)
    t = beat(s, t, 'The trick', 'Draw the times', "So you draw the time for every microphone. | Where the line gets a kink, | the rock begins to win. That tells you how deep it is.", plot=(0, .2), line=(1, .2)); t = max(t, s.E['line'] + 3.6)
    t = beat(s, t, 'In the end', 'A picture of the ground', "Do that many times, and you get a picture of the ground. | One borehole tells you if it's right.", pic=(0, .6), hole=(1, 0)); t = max(t, s.E['hole'] + 2.2)
    close(s, t, "You can't look into the ground. | But you can listen to it.", 'You cannot see it.<br>But you can hear it.')
    pops(s, 'geo slow fast first line pic hole'); [s.sound('rumble', s.E[k] + d, .35, .85, 9) for k, d in (('hit', 0), ('hit2', 0))]; s.sound('rumble', .75, .35, .85, 9); s.sound('drill', s.E['hole'], 1.6, .26)


def blow(t):
    """(time since the last blow, hammer lift 0..1)."""
    if HK(): u = (t - .75) % 2.4; return (t - .75 if t < 3.1 else t - 3.15) if t > .75 else -1., abs(math.sin(min(1, max(0, .5 + (t - .75) if t < .75 else 0)) * math.pi / 2)) if t < .75 else 0.
    b = [T_(k) for k in ('hit', 'hit2') if ON(k)]; n = [T_(k) for k in ('hit', 'hit2') if NOW[0] < T_(k)]; l = 0.
    if n and n[0] - NOW[0] < .7: l = math.sin(c01((.7 - (n[0] - NOW[0])) / .7) * math.pi)
    return (NOW[0] - b[-1] if b else -1.), l


def build():
    global G, gs, ham, ppl, plt, cb, rig, brh, tr
    ys = np.unique(np.concatenate([grid(YL, YH, step=.35)])); G = Ground(ys, W, [top2], ['soil', 'rock'], ZB, surf=0., skin=.12, tops=['grass']); G.stones(26, lambda y, z: False, (.10, .28), z1=-1.0); gs = []
    for i, y in enumerate(GP): b = B(); b.cyl((0, 0, .0), (0, 0, .42), .20, C['red'], 18, .15).cyl((0, 0, -.45), (0, 0, 0), .015, M['steel'], 8, .05).cyl((0, 0, .42), (0, 0, .50), .07, C['black'], 10); o = b.build(f'gp{i}', None, .015); o.location = (-.45, float(y), .02); gs.append(o)
    b = B(); [b.cyl((-.45, a, .09), (-.45, c, .09), .035, C['yellow'], 8) for a, c in zip(GP, GP[1:])]; b.cyl((-.45, GP[-1], .09), (-2.4, 10.2, .09), .035, C['yellow'], 8).box((-2.6, 10.2, .30), (.8, .9, .55), C['navy']); cb = b.build('cb'); plt = B().box((0, 0, .06), (.9, .9, .10), M['steel']).build('plt', None, .01); plt.location = (-.55, YS, 0); ham = B().cyl((0, 0, 0), (0, 1.5, 0), .05, C['wood'], 10).box((0, 1.5, 0), (.26, .28, .52), M['dark']).build('ham', None, .02); ppl = people(3); rig = rigonly('rg'); brh = [halfcyl(f'bh{i}', .26, m, 18) for i, m in enumerate(('soil2', 'white'))]; [setattr(o.location, 'x', .012) for o in brh]; [setattr(o.location, 'y', 5.4) for o in brh]
    tr = G.plants('a -7.6 -9.6 1.0, f -10.4 -3.4 1.0, s -5.0 1.0 .9, a -9.0 6.2 1.1, f -11.0 9.8 1.0, t -3.6 -4.6 .8')


def arr(t0):
    """Arrival times at the geophones: direct wave and the one along the rock."""
    d = np.abs(GP - YS); h = 2.9 + 0 * d; return d / V1, d / V2 + 2 * h * math.sqrt(1 / V1 ** 2 - 1 / V2 ** 2)
def pose(t):
    t0, l = blow(t); a = -.15 + 1.75 * l; ham.location = (-.55, YS - 1.45 + .45 * l * 0, .85 + .75 * l); ham.rotation_euler.x = a - (.30 if l < .02 else 0.); d1, d2 = arr(0)
    for i, o in enumerate(gs): u = t0 - min(d1[i], d2[i]) if t0 >= 0 else -1; j = .16 * math.exp(-u * 3.2) * math.sin(u * 34) if 0 <= u < 1.6 else 0.; o.location.z = .02 + abs(j) * .9; o.rotation_euler.x = j * 1.4
    put(ppl[0], -.75, YS - 1.75, 0, math.pi / 2 - .1, 1.); put(ppl[1], -3.6, 10.4, 0, -2.2, 1.); put(ppl[2], -2.6, 7.0, 0, -1.4, 1. if not ON('hole-.6') or ON('end+.2') else 0.); k = IO('hole-.5', 'end+.1', .5, .4) if ON('hole-.5') and not HK() else 0.; rigpose(rig, -1.35, 5.4, 0, 0., .60 * k); q = Z('hole', 1.4) if ON('hole') and not HK() else 0.; zt = float(top2(5.4)); zb = mix(0., -6.6, q); zspan(brh[0], max(zb, zt), 0., q > .01); zspan(brh[1], zb, zt, zb < zt - .02)


def overlay(p):
    t = p.t; X = .08; t0, l = blow(t); y = np.linspace(-20, 20, 200)
    if 0 <= t0 < 7.5:
        a = c01(1.6 - t0 / 4.6); r = V1 * t0; v = np.linspace(-math.pi, 0, 90)
        for k in range(3):                                                             # wave fronts in the soil
            rr = r - .38 * k
            if rr > .05: q = np.stack([YS + rr * np.cos(v), rr * np.sin(v)], -1); m = (q[:, 1] > top2(q[:, 0])) & (q[:, 0] > YL) & (q[:, 0] < YH); idx = np.nonzero(m)[0]; [p.line(p.S(q[s_, 0], q[s_, 1], X), OR, 9 - 2 * k, a * (1 - .3 * k), None, 2 if k == 0 else 0) for s_ in np.split(idx, np.nonzero(np.diff(idx) > 1)[0] + 1) if len(s_) > 1]
        tc = 2.9 / V1 / math.sqrt(1 - (V1 / V2) ** 2); u = t0 - tc
        if u > 0:                                                                      # along the rock and up again (head wave)
            yf = YS + 2.9 * math.tan(math.asin(V1 / V2)) + V2 * u
            for k in range(3): R_ = V2 * (u - .10 * k); m = np.linspace(-math.pi, 0, 80); q = np.stack([YS + .75 + R_ * np.cos(m), -3.2 + R_ * np.sin(m)], -1); g = (q[:, 1] < top2(q[:, 0])) & (q[:, 0] > YL) & (q[:, 0] < YH) & (q[:, 1] > ZB); i_ = np.nonzero(g)[0]; [p.line(p.S(q[s_, 0], q[s_, 1], X), GR, 9 - 2 * k, a * (1 - .3 * k), None, 2 if k == 0 else 0) for s_ in np.split(i_, np.nonzero(np.diff(i_) > 1)[0] + 1) if len(s_) > 1]
            th = math.asin(V1 / V2); ye = min(yf, YH); s0 = V1 * (t0 - tc - (np.linspace(YS + .75, ye, 60) - YS - .75) / V2); yy = np.linspace(YS + .75, ye, 60); q = np.stack([yy + s0 * math.sin(th), top2(yy) + s0 * math.cos(th)], -1); g = (q[:, 1] < -.02) & (q[:, 0] < YH) & (s0 > 0); (p.line(p.S(q[g, 0], q[g, 1], X), GR, 8, a, None, 2) if g.sum() > 1 else None)
    p.tg('geo', (1.4, 2.4), 'geo+.1', 'hit-.4'); p.tg('slow', (-3.4, -1.6), 'slow', 'hit2-.4'); p.tg('fast', (0, -6.6), 'fast', 'hit2-.4'); p.tg('first', (4.4, 2.6), 'first', 'plot-.4'); f = FD('first-.6', 'plot-.4')
    if f > 0: p.curve(p.S([YS + .1, YS + 1.0, 0, 7.9, 9.0], [-.2, -2.85, -3.2, -4.3, -.15], X), GR, 12, f, 2.4); p.arrow(p.S(YS + .8, -.55, X)[0], p.S(2.2, -.55, X)[0], OR, 12, f)
    f = FD('plot', 'pic-.3')
    if f > 0:
        G_ = p.plot(230, 960, 620, 450, f, 'ds', 'tm'); d1, d2 = arr(0); m = np.minimum(d1, d2); D = GP - YS; k = Z('plot+.2', 1.8); xm, ym = D[-1] * 1.05, m[-1] * 1.15; n = int(k * len(D) + .01); ln = Z('line', 1.4) if ON('line') else 0.; xc = 2 * 2.9 * math.sqrt((V2 + V1) / (V2 - V1)); yc_ = xc / V1
        if ln > 0: a_ = min(1, ln * 2); b_ = max(0, ln * 2 - 1); p.line(G_([0, xc / xm * a_], [0, yc_ / ym * a_]), OR, 10, f, None, 0); (p.line(G_([xc / xm, mix(xc, D[-1], b_) / xm], [yc_ / ym, (yc_ + (mix(xc, D[-1], b_) - xc) / V2) / ym]), GR, 10, f, None, 0) if b_ > 0 else None)
        [p.dot(G_(D[i] / xm, m[i] / ym), 13, NAVY, f) for i in range(n)]
        p.tag('line', (560, 920), FD('line+.2', 'pic-.3'), T_('line+.2')) if ON('line+.2') else None
    f = FD('pic', 'end+.4')
    if f > 0: u = Z('pic', 1.8); v = np.linspace(YL + .05, mix(YL + .1, YH - .05, u), 80); p.line(p.S(v, top2(v), X), GR, 14, f, None, 5)
    p.tg('pic', (-3.6, -6.6), 'pic+.8', 'hole+.2'); p.tg('soil', (-8.0, -1.4), 'pic+.6', 'end+.3'); p.tg('rock', (-8.0, -5.2), 'pic+.8', 'end+.3'); p.lab('hole', (.1, 5.4, -5.4), (0.4, -7.4), 'hole+.8', 'end+.2'); f = FD('hole+1.2', 'end+.2') if ON('hole+1.2') else 0.
    if f > 0: p.ok((6.8, float(top2(5.4)) - .1), 'hole+1.2', 'end+.2')
