"""Embankment dam with an outlet pipe: loose soil next to the pipe, seepage carries grains, a tunnel grows, the crest falls in, breach; filter around the pipe."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['dam'] = flat('c_dam', '#b98a55', .95, .14, 1.2)
else: from ov import *
FILE = '109_pipe_that_killed_the_dam'; SEED = 109; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.2, 11.2, 12.4, -4.8; ZP, RP, HC, LV = .62, .52, 5.4, 4.4
def dam(y): y = np.asarray(y, float); return np.interp(y, [-11.3, -7.8, -1.1, 1.2, 7.7, 11.3], [0, 0, HC, HC, 0, 0])
def chan(y): y = np.asarray(y, float); return np.interp(y, [-11.3, -7.8, -2, 2, 7.7, 11.3], [0, 0, 1.1, .7, .05, 0])
LABELS = dict(pipe=('Outlet pipe', 'navy'), roll=('No roller gets here', 'red'), loose=('Loose soil', 'or'), seep=('Water finds the way', 'blue'), grain=('Grains go along', 'or'), wide=('Wider and wider', 'red'), tun=('A tunnel', 'red'), filt=('A jacket of sand', 'gr'), pas=('Water: yes', 'blue'), stay=('Grains: no', 'or'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, .9, 20.8), (3.0, 1.6, 10.4), top=[(-3, 0, 6.8)], cy=1075)
    t = hook(s, "This dam held its lake for years. | Then it broke, in a few hours. | The reason was a pipe.", 'The pipe that<br>killed the dam')
    t = beat(s, t, 'In almost every small dam', 'A pipe through the bottom', "Most small dams have a pipe at the bottom, | to let water out. | That's normal.", 'B', pipe=(0, .3)); t = max(t, s.E['pipe'] + 2.0)
    t = beat(s, t, 'The weak spot', 'Right next to the pipe', "But close to a round pipe, no roller can press the soil. | So a thin, loose layer stays around it.", 'C', roll=(0, .4), loose=(1, 0)); t = max(t, s.E['loose'] + 1.8)
    t = beat(s, t, 'Water finds it', 'Grain by grain', "Water finds this way, | and takes a few grains along. | The gap gets wider. More water, more grains.", seep=(0, -.1), grain=(1, 0), wide=(2, 0)); t = max(t, s.E['wide'] + 2.8)
    t = beat(s, t, 'And suddenly', 'It goes very fast', "Now it's a tunnel, all the way to the lake. | The top falls in, | and the lake runs out.", 'B', tun=(0, -.2), coll=(1, 0), out=(1, .8)); t = max(t, s.E['out'] + 4.2)
    t = beat(s, t, 'What helps', 'A filter around the pipe', "So the last part of the pipe gets a thick jacket of sand. | Water can pass. | The grains can't.", 'C', filt=(0, .3), pas=(1, 0), stay=(2, 0)); t = max(t, s.E['stay'] + 2.0)
    close(s, t, "If muddy water comes out next to the pipe, | don't wait until tomorrow.", 'Muddy water?<br>Act now')
    pops(s, 'pipe roll loose seep grain wide tun filt pas stay'); s.sound('water', s.E['seep'], 4.6, .24); s.sound('rumble', s.E['tun'], 1.4, .40); s.sound('rumble', s.E['coll'], 2.0, .80); s.sound('water', s.E['out'], 3.8, .55)


def again_(e, d=.9): return Z(e, d) if ON(e) else 0.                                  # back to the sound dam before the last step
def breach():
    if HK(1.2): return 1 - Z('rew', 1.)
    return (Z('coll', 1.7) if ON('coll') else 0.) * (1 - again_('filt-1.4'))
def cave(y):
    """Radius of the opening around the pipe axis."""
    y = np.asarray(y, float)
    if HK() or not ON('grain'): return RP + 0 * y
    k = .34 * Z('grain', 2.0) + (.50 * Z('wide', 2.8) if ON('wide') else 0.) + (.95 * Z('tun', 1.2) if ON('tun') else 0.); k *= 1 - again_('filt-1.6', .5); yu = 7.8 - 6.0 * Z('grain', 2.2) - (5.4 * Z('wide', 2.8) if ON('wide') else 0.) - (4.5 * Z('tun', 1.2) if ON('tun') else 0.); g = k * np.clip((y - yu) / 2.2, 0, 1); return np.minimum(RP + g * (1 + .10 * np.sin(y * 3.1)), np.maximum(RP, dam(y) * .56))
def lake():
    if HK(1.2): return mix(1.3, LV, Z('rew+.2', .9))
    return LV - (LV - 1.25) * (Z('out', 3.6) if ON('out') else 0.) * (1 - again_('filt-1.4'))
def run():                                                                            # water runs through the breach
    if HK(): return 1 - Z('rew', .5)
    return (IO('coll+.5', 'filt-1.3', .6, .4) if ON('coll+.5') else 0.) * (1 - .55 * (Z('out+2.4', 1.6) if ON('out+2.4') else 0.))


def cavV(r): a = np.linspace(math.pi / 2, 1.5 * math.pi, 19); return np.stack([.004 + r[:, None] * np.cos(a)[None], np.broadcast_to(np.linspace(-7.6, 7.7, 60)[:, None], (60, 19)), ZP + r[:, None] * np.sin(a)[None]], -1).reshape(-1, 3)


def build():
    global G, pp, cv, lk, br, flt, tow, ppl, wr, CY
    ys = np.unique(np.concatenate([grid(YL, YH, step=.4), np.arange(-8, 8.05, .2)])); xs = np.unique(np.concatenate([np.array([0, .55, .56]), np.arange(1.0, 7.4, .45), grid(7.4, W, step=.7)])); G = Ground(ys, W, [lambda y: 0 * y, lambda y: -2.6 + .12 * np.sin(y * .6)], ['dam', 'clay2', 'rock'], ZB, surf=dam, skin=.0, tops=['grass', 'dam', 'pav', 'sand2'], topm=None, xs=xs); G.stones(20, lambda y, z: abs(z - ZP) < 1.6, (.10, .28), z1=-.7)
    A = lit('conc', .30); pp = flat_(halftube('pp', RP - .11, RP, A), ZP, .02); yspan(pp, -8.6, 8.5); CY = np.linspace(-7.6, 7.7, 60); I = np.arange(60 * 19).reshape(60, 19); cv = Dyn('cv', cavV(0 * CY + .3), np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), [C[lit('dam', .12)]], None, True); lk = Water('lk', np.linspace(YL + .004, 1.2, 60), dam(np.linspace(YL, 1.2, 60)), W - .02, amp=.05, level=LV); wr = np.linspace(.9, YH - .004, 60); br = Water('br', wr, chan(wr) - .4, 4.3, x0=-.02, amp=.06, level=.2)
    flt = flat_(halftube('flt', RP + .01, 1.20, 'sand'), ZP, .03); b = B(); b.box((-.9, -8.9, .9), (1.6, .9, 2.4), C['conc2']).box((-.9, -8.9, 2.9), (.5, .5, 3.2), C['conc2']).cyl((-.9, -8.9, 4.5), (-.9, -8.9, 5.2), .06, M['steel'], 8).cyl((-.9, -8.9, 5.2), (-.9, -8.9, 5.26), .5, C['red'], 20); tow = b.build('tow', None, .03); ppl = people(2); G.plants('a -9.4 9.6 1.0, f -11.2 8.4 1.0, s -6.4 9.4 .9')


def pose(t):
    b = breach(); y = G.y_; X, Y = G.X, G.Y; w = 1 - sms(3.2, 5.6, -X); D = dam(Y); q = np.clip(b * 1.0, 0, 1); Z2 = D - q * w * np.maximum(0, D - np.maximum(chan(Y), D * .10)); near = (X > -.555); tr = near & (dam(Y) < 2 * RP + .14) & (np.abs(Y) > 5.5) & (np.abs(Y) < 8.55); Z2 = np.where(tr, np.minimum(Z2, .10), Z2); T = Z2[0]; rc = cave(y); op = (np.abs(y) < 7.9) & (T > ZP + rc + .02) & (b < .02)
    G.cut(T, gap=(np.where(op, ZP + rc, ZP), np.where(op, ZP - rc, ZP)), dz=Z2 - T[None], key=(round(b, 3), round(float(rc.sum()), 2)), topm=lambda x, yy: np.where((np.abs(yy) < 1.0) & ((x < -5.2) | (b < .3)), 2, np.where((b > .05) & (x > -5.2) & (np.abs(yy) < 7.6), 1, 0)))
    rr = cave(CY); vis(cv.o, rr.max() > RP + .03 and b < .02); cv.set(cavV(np.minimum(rr, np.maximum(.05, dam(CY) - ZP - .02))))
    L = lake(); e = run(); d = .95 * e; yl = lk.ys; low = min(L, float(chan(1.)) + d); lk.set([L + (low - L) * sms(-2.6, 1., yl) * c01(b * 3) + 0 * yl, np.minimum(dam(yl) * (1 - b) + chan(yl) * b, L - .01) - .02 * b]) if b > .01 else lk.level(L); lk.k0 = None if b > .01 else lk.k0; top = np.minimum(chan(wr) + d * (1 - .035 * np.clip(wr, 0, 9)), L + .02) + .07 * np.sin(wr * 2.6 - t * 9) * e; vis(br.o, e > .02 and b > .2); br.set([top, np.minimum(chan(wr) - .4, top - .02)])
    f = again_('filt', .8); yspan(flt, mix(6.9, 2.2, f), 6.9, f > .02); flt.scale.x = flt.scale.y = 1.
    put(ppl[0], -1.6, .1, HC, 1.0, 1. if b < .02 else 0.); put(ppl[1], -7.6, .2, HC, .6, 1.)


def overlay(p):
    t = p.t; X = .10; b = breach(); f = 1. if ON('rew', 'coll') or ON('filt-1.0') else 0.
    if f > 0: p.flow(p.S([-8.5, 8.4, 10.6], [ZP - .12, ZP - .12, .12], X), 26, .10, 8, WH, .9)
    p.lab('pipe', (.1, -3.2, ZP + .1), (-5.2, 6.6), 'pipe', 'roll-.8'); f = FD('roll-.1', 'grain+.6')
    if f > 0: v = np.linspace(-6.6, 6.7, 40); [p.line(p.S(v, 0 * v + ZP + sg * (RP + .10), X), OR, 17, .85 * f, None, 0) for sg in (1, -1)]
    p.tg('roll', (4.6, 4.3), 'roll', 'loose+.1'); f = FD('roll', 'seep-.7')
    if f > 0: a = p.S(2.2, ZP + 1.6, X)[0]; p.arrow(p.S(2.2, 3.3, X)[0], p.S(2.2, ZP + 1.05, X)[0], NAVY, 16, f); p.ok((2.2, 2.0), 'roll+.5', 'seep-.7', False, 30)
    p.tg('loose', (4.6, 4.3), 'loose+.2', 'seep-.2'); f = FD('seep', 'coll')
    if f > 0: k = Z('seep', 2.2); v = np.linspace(-7.4, mix(-7., 8.3, k), 30); [p.flow(p.S(v, ZP + sg * (cave(v) * .5 + RP * .5 + .06), X), 24, .12 + .10 * (1 if ON('wide') else 0), 7, BLUE, f, ph=.4 * i) for i, sg in enumerate((1, -1))]
    f = FD('grain', 'coll')
    if f > 0: v = np.linspace(1.5 if not ON('wide') else -4., 9.6, 30); [p.flow(p.S(v, ZP + sg * (cave(v) * .5 + RP * .5 + .10) - np.where(v > 7.6, (v - 7.6) * .25, 0), X), 15, .16, 10, (.62, .40, .20), f, ph=.3 * i) for i, sg in enumerate((1, -1))]
    p.tg('seep', (4.8, 4.3), 'seep+.2', 'grain+.1'); p.tg('grain', (4.8, 4.3), 'grain+.2', 'wide+.1'); p.tg('wide', (4.8, 4.3), 'wide+.2', 'tun-.8'); p.tg('tun', (0, 3.2), 'tun+.3', 'coll'); p.dust(T_('coll'), [(-.4 - .7 * i, -1.5 + .9 * (i % 4), 3.6) for i in range(8)], 1.7, 1.4, 3, 64, (.78, .64, .48))
    f = run()
    if f > .05: [p.flow(p.S([-5.5, -1.5, 2., 6.4, 11.], [1.5, 1.6, 1.25, .55, .4], .3 + .3 * k), 18, .55, 9, WH, f, ph=.3 * k) for k in range(2)]
    p.tg('filt', (4.6, 4.3), 'filt+.6', 'pas-.1'); f = FD('pas-.2', 'end+1.2')
    if f > 0: [p.flow(p.S([-3.0, 1.8, 3.6, 7.4, 9.2], [ZP + sg * (RP + .1), ZP + sg * (RP + .12), ZP + sg * .85, ZP + sg * .80, .25], X), 20, .15, 8, BLUE, f, ph=.4 * i) for i, sg in enumerate((1, -1))]
    p.tg('pas', (4.6, 4.3), 'pas', 'stay+.1'); f = FD('stay', 'end+.6')
    if f > 0: r = np.random.default_rng(3); [p.dot(p.S(1.9 - 1.5 * u, ZP + sg * (RP + .08 + .5 * v), X)[0], 9, (.62, .40, .20), f) for u, v, sg in zip(r.uniform(0, 1, 30) ** 1.6, r.uniform(0, 1, 30), r.choice([-1, 1], 30))]
    p.tg('stay', (4.6, 4.3), 'stay+.2', 'end+.3')
