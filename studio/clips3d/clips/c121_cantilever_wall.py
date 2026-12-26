"""Cantilever retaining wall: a plain slab tips over, a foot under the soil, the soil on the heel holds it, reinforcement on the soil side, drainage."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '121_a_wall_that_uses_its_enemy'; SEED = 121; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.6, 10.6, 12.4, -5.2; H, TW, ZT_, ZB_, TOE, HEEL = 5.4, .55, -.55, -1.15, -1.5, 4.7; YC = 4.4
LABELS = dict(tip=('It tips over', 'red'), push=('The soil pushes', 'red'), foot=('A long foot', 'navy'), wt=('Weight of the soil', 'gr'), hold=('It holds itself', 'gr'), pull=('Pulled here', 'red'), bars=('Steel on this side', 'navy'), rain=('Water pushes, too', 'blue'), grav=('Gravel', 'or'), pipe=('Small pipes', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.4, .9, 19.8), (1.5, 1.6, 11.8), top=[(-6, 6, H + 3)], cy=1080)
    t = hook(s, "This wall holds back five meters of soil. | It's not even heavy. | Its trick is hidden in the ground.", 'A wall that uses<br>its enemy')
    t = beat(s, t, 'Just a slab', 'The soil wins', "A simple slab would stand no chance. | The soil pushes, | and over it goes.", 'B', slab_=(0, -.2), push=(1, -.1), tip=(2, -.2)); t = max(t, s.E['tip'] + 2.4)
    t = beat(s, t, 'The trick', 'It gets a foot', "So the wall gets a foot. | And most of that foot | reaches back, under the soil.", foot=(0, .4)); t = max(t, s.E['foot'] + 3.2)
    t = beat(s, t, 'Now look', 'The enemy helps', "Now the soil stands on the foot, | and its weight holds the wall down. | The same soil that wants to tip it over.", wt=(0, .1), hold=(1, .3), both=(2, 0)); t = max(t, s.E['both'] + 2.4)
    t = beat(s, t, 'Inside the wall', 'Steel on the right side', "The push still bends the wall a little. | On the soil side, the concrete is pulled apart. | So that's where the steel goes.", 'C', pull=(1, 0), bars=(2, 0)); t = max(t, s.E['bars'] + 2.0)
    t = beat(s, t, 'One more thing', 'Let the water out', "And water would push even harder. | So gravel and small pipes lead it out.", rain=(0, 0), grav=(1, 0), pipe=(1, 1.0)); t = max(t, s.E['pipe'] + 2.6)
    close(s, t, "Sometimes, the one who pushes you | is also the one who holds you.", 'Pushed, and held,<br>by the same soil')
    pops(s, 'push tip foot wt hold pull bars rain grav pipe'); s.sound('rumble', s.E['tip'], 1.8, .62, 4); s.sound('rumble', s.E['foot'], 1.2, .26); s.sound('rain', s.E['rain'], 4.2, .30); s.sound('water', s.E['pipe'], 2.4, .24)


def th_():
    """Lean of the plain slab (radians)."""
    if HK(.5) or not ON('push') or ON('foot-.1'): return 0.
    return .035 * Z('push', .8) + (.40 * c01((NOW[0] - T_('tip')) / .95) ** 1.8 if ON('tip') else 0.)
def footk(): return 1 - Z('rew+.05', .4) if HK(.5) else (Z('foot', 1.2) if ON('foot') else 0.)
def wedge(a):
    """Front face of the moving soil: (y, z) of three corners."""
    A = np.array([TW, ZB_ + .15]); L_ = H - A[1]; Bp = np.array([TW - L_ * math.sin(a), A[1] + L_ * math.cos(a)]); s0 = 1 - .55 * c01(a / .435) ** 1.1 * .62; Cp = A + (np.array([YC, H]) - A) * s0; return A, Bp, Cp


def build():
    global G, st, sl, ft, wd, bar_, hs, ppl, gr, pip, mesh_
    ys = np.unique(np.concatenate([grid(YL, (TW / 2,), YH, step=.32), [YC]])); G = Ground(ys, W, [lambda y: np.where(np.asarray(y) < TW / 2, -1.5, -1.5) + .1 * np.sin(np.asarray(y) * .6)], ['soil', 'sand2'], ZB, surf=lambda y: np.where(np.asarray(y) <= TW / 2, 0., H), skin=.16, tops=['pav', 'grass', 'soil2'], topm=None); G.stones(26, lambda y, z: -1.8 < y < 5.0 and z > -1.4, (.12, .32), z1=-.6)
    st = empty('st'); o = slab('sb', 0, TW, ZB_, H + .35, 'conc', .02, -W); o.parent = st; o.location = (0, 0, 0); sl = o; st.location = (0, 0, ZB_); ft = [slab('fh', TW - .01, HEEL, ZB_, ZT_, 'conc', .024, -W), slab('ftoe', TOE, .01, ZB_, ZT_, 'conc', .024, -W, 'r')]
    A, Bp, Cp = wedge(0.); V = [(x, *q) for x in (.012, -W) for q in (A, Bp, Cp)]; wd = Dyn('wd', np.array(V, float), [(0, 2, 1), (1, 2, 5, 4), (3, 4, 5)], [C['soil'], C['grass']], [0, 1, 0]); hs = house('hs', 3.2, 3.0, 1.9, 'cream', 'roof'); ppl = people(3); b = B(); [b.cyl((.0, 0, z), (-.7, 0, z), .05, C['rebar'], 8) for z in ()]
    bar_ = [rod('ba0', .06, C['rebar'], 12), rod('ba1', .06, C['rebar'], 12), rod('ba2', .05, C['rebar'], 12)]; tie = [rod(f'ti{i}', .035, C['rebar'], 8) for i in range(9)]; bar_ += tie; gr = stonepack('gr', ((-.05, .17), (TW + .02, TW + .80), (ZT_ + .02, H - .4)), .23, ['stone', 'gravel', 'lime'], 5, 1.0); pip = [rod(f'pi{i}', .10, C['blue'], 14) for i in range(2)]; G.plants('a -4.6 9.4 .8, f -10.6 9.4 1.0, s -2.0 5.0 .7, t -9.6 5.2 .8, s -3.0 -8.6 .9, a -9.6 -7.4 1.0')


def pose(t):
    a = th_(); k = footk(); G.cut(np.where((G.y_ > TW / 2) & (G.y_ < YC), np.minimum(H, wedge(0)[0][1] + (G.y_ - TW) * (H - wedge(0)[0][1]) / (YC - TW)), np.where(G.y_ <= TW / 2, 0., H)) if a > .002 else np.where(G.y_ <= TW / 2, 0., H), key=a > .002, topm=lambda x, y: np.where(y < TW / 2, 0, np.where((y < YC + .01) & (a > .002), 2, 1))); st.rotation_euler.x = a; st.location = (0, 0, ZB_)
    vis(wd.o, a > .002); A, Bp, Cp = wedge(a); wd.set(np.array([(x, *q) for x in (.012, -W) for q in (A, Bp, Cp)], float)); axis_(ft[0], c01(k * 1.0), 1); axis_(ft[1], c01(k * 1.6), 1); e = (Z('bars', 1.0) if ON('bars') and not HK() else 0.); bar(bar_[0], (.07, TW - .12, ZB_ + .1), (.07, TW - .12, mix(ZB_ + .15, H + .2, e)), e > .02); bar(bar_[1], (.07, TW - .4, ZT_ - .13), (.07, mix(TW - .35, HEEL - .12, e), ZT_ - .13), e > .02); vis(bar_[2], False)
    for i, o in enumerate(bar_[3:]): z = .1 + .62 * i; bar(o, (.07, .10, z), (.07, TW - .08, z), e > (i + 1) / 10)
    hs.location = (-5.6, 7.4, H); put(ppl[0], -1.4, -2.6, 0, .8, 1. if a < .06 and not ON('tip-.9', 'foot-.4') or HK(.4) else 0.); put(ppl[1], -3.4, -5.4, 0, .3, 1.); put(ppl[2], -1.6, 6.0, H, -.9, 1.); g = Z('grav', .7) if ON('grav') and not HK() else 0.; vis(gr, g > .4); q = Z('pipe', .6) if ON('pipe') and not HK() else 0.
    for i, o in enumerate(pip): z = (.45, 2.3)[i]; bar(o, (.06, TW + .2, z + .05), (.06, mix(TW + .1, -.32, q), z), q > .03)


def overlay(p):
    t = p.t; X = .10; a = th_(); f = FD('push', 'foot-.5')
    if f > 0 and not HK(.5):
        for i, z in enumerate((.2, 1.4, 2.6)): w_ = (24, 18, 13)[i]; dy = -(z - ZB_) * math.sin(a); p.arrow(p.S(TW + 2.3 - .35 * i + dy, z, X)[0], p.S(TW + .12 + dy, z, X)[0], RED, w_, f)
    p.tg('push', (3.4, 3.4) if False else (3.6, -.9), 'push', 'foot-.5'); p.tg('tip', (-4.6, 4.6), 'tip+.4', 'foot-.5'); p.tg('foot', (1.8, -2.1), 'foot+.7', 'wt'); f = FD('wt', 'pull-1.2')
    if f > 0: p.poly(p.S([TW + .02, HEEL, HEEL, TW + .02], [ZT_ + .02, ZT_ + .02, H - .02, H - .02], X), GR, .28, GR, 5, f); [p.arrow(p.S(v, 3.2, X)[0], p.S(v, .3, X)[0], GR, 22, f) for v in (1.5, 2.65, 3.8)]
    p.tg('wt', (2.7, 4.3), 'wt+.2', 'pull-1.2'); f = FD('both', 'pull-1.2')
    if f > 0: [p.arrow(p.S(HEEL + 1.9 - .2 * i, z, X)[0], p.S(HEEL + .1, z, X)[0], RED, w_, f) for i, (z, w_) in enumerate(((.3, 24), (1.6, 18), (2.9, 13)))]
    p.ok((-2.6, 2.6), 'hold+.3', 'pull-1.2', True, 42); f = FD('pull', 'rain-.2')
    if f > 0:
        for z in (.4, 1.9): p.arrow(p.S(TW + .28, z + .55, X)[0], p.S(TW + .28, z + 1.25, X)[0], RED, 13, f * (1 - FD('bars+.4', 1e9))); p.arrow(p.S(TW + .28, z + .35, X)[0], p.S(TW + .28, z - .35, X)[0], RED, 13, f * (1 - FD('bars+.4', 1e9)))
    f = FD('pull-1.6', 'rain-.2') if ON('pull-1.6') else 0.
    if f > 0: v = np.linspace(0, 1, 30); [p.line(p.S(y0 - 1.0 * v ** 2 * Z('pull-1.4', 1.0), ZT_ + (H + .3 - ZT_) * v, X), WH, 5, f, (16, 12), 0) for y0 in (0., TW)]
    p.lab('pull', (.1, TW, 1.4), (3.7, 2.2), 'pull', 'bars-.1'); p.lab('bars', (.1, TW - .1, 2.6), (3.9, 3.3), 'bars+.2', 'rain-.2'); f = FD('rain', 'end+.2')
    if f > 0:
        p.rain(f, (-9, 0, YL, YH), H + 6.5, lambda y: 0. if y < 0 else H, 90, 3); g = ON('grav+.4')
        for i in range(6): y0 = 2.0 + 1.0 * i; q = p.S([y0, y0 - .3, y0 - .8] if not g else [y0, y0 - .5, TW + .4, TW + .4], [H - .2, 3.6 - .2 * i, 1.4] if not g else [H - .2, 4.2 - .3 * i, 2.9 - .35 * i if 2.9 - .35 * i > ZT_ + .4 else ZT_ + .5, .5], X); p.flow(q, 9, .32, 6.5, BLUE, f, ph=.17 * i)
    f = FD('rain+.3', 'grav-.1') if ON('rain+.3') else 0.
    if f > 0: [p.arrow(p.S(TW + 1.6 + .3 * i, z, X)[0], p.S(TW + .1, z, X)[0], BLUE, 18, f) for i, z in enumerate((2.0, .9, -.1))]
    p.tg('rain', (4.6, 2.4), 'rain+.3', 'grav-.1'); p.lab('grav', (.1, TW + .4, 3.6), (4.0, 4.3), 'grav+.4', 'end+.1'); f = FD('pipe+.4', 'end+.6') if ON('pipe+.4') else 0.
    if f > 0: [p.flow(p.S([TW + .3, -.3, -.6, -.75], [z + .05, z, z - .25, .02], X), 9, .7, 6.5, BLUE, f, ph=.3 * i) for i, z in enumerate((.45, 2.3))]
    p.lab('pipe', (.1, -.3, 2.3), (-2.4, 3.6), 'pipe+.3', 'end+.1')
