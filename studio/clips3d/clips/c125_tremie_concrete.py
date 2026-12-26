"""Tremie concrete: concrete dropped through water falls apart; pipe down to the bottom with funnel and plug; concrete rises from below; pipe end stays 2 m in the concrete; dirty top is cut off; concrete does not dry, it reacts."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['fresh'] = flat('c_fresh', '#d9d6cd', .55, .06, 1.2); C['dirty'] = flat('c_dirty', '#9a8468', .8, .14, 1.4)
else: from ov import *
FILE = '125_pouring_concrete_under_water'; SEED = 125; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -8.6, 8.6, 12.4, -11.6; R_, D, LW, RP = 1.55, 9.6, -.55, .17
LABELS = dict(drop=('It falls apart', 'red'), pipe=('A long pipe', 'or'), fun=('A funnel', 'or'), plug=('A plug keeps it dry', 'navy'), pour=('Concrete rises from below', 'gr'), wout=('Water goes out', 'blue'), dip=('At least 2 m deep', 'gr'), bad=('Water gets in', 'red'), old=('The first concrete', 'red'), cut=('Cut off', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.2, 17.6), (0, -6.9, 8.2), top=[(-6, 0, 3.6)], cy=1080, el=27)
    t = hook(s, "This hole is full of water. | And now it gets filled with concrete. | Doesn't the water wash it away?", 'Pouring concrete<br>under water')
    t = beat(s, t, 'The wrong way', 'Just drop it in', "If you just drop it in, | it falls through the water, and falls apart. | At the bottom, there's only a pile of sand and stones.", 'B', drop=(0, .2)); t = max(t, s.E['drop'] + 6.0)
    t = beat(s, t, 'The right way', 'One long pipe', "So a long pipe goes down, right to the bottom, | with a funnel on top. | A plug goes in first, so the concrete never touches the water.", pipe=(0, .3), fun=(1, 0), plug=(2, 0)); t = max(t, s.E['plug'] + 3.2)
    t = beat(s, t, 'From below', 'It pushes the water out', "Now the concrete comes out at the bottom, | and rises. | It pushes the water up, and out of the hole.", pour=(0, .3), wout=(2, 0)); t = max(t, s.E['pour'] + 6.0)
    t = beat(s, t, 'The golden rule', 'Keep the end inside', "The end of the pipe has to stay inside the concrete, at least two meters deep. | Pull it up too far, | and water gets in.", 'C', dip=(0, 1.2), bad=(2, -.6)); t = max(t, s.E['bad'] + 2.6)
    t = beat(s, t, 'At the top', 'First in, last out', "The very first concrete ends up on top. | It's dirty, | so it gets cut off.", 'B', rise=(0, -1.0), old=(0, 1.2), cut=(2, 0)); t = max(t, s.E['cut'] + 2.2)
    close(s, t, "Concrete doesn't dry. It reacts with water, | and gets hard, even down there.", "Concrete doesn't dry.<br>It reacts.")
    pops(s, 'drop pipe fun plug pour wout dip bad old cut'); s.sound('water', s.E['drop'], 4.0, .34); s.sound('rumble', s.E['pipe'], 1.6, .24); s.sound('rumble', s.E['pour'], 5.2, .30); s.sound('water', s.E['wout'], 2.2, .26); s.sound('drill', s.E['cut'], 1.3, .30)


def lev():
    """Top of the good concrete."""
    if HK(.5): return mix(-4.4, -D, Z('rew+.05', .4))
    if not ON('pour'): return -D
    c = mix(-D, -5.6, c01((NOW[0] - T_('pour')) / 5.6))
    if ON('rise'): c = mix(-5.6, -.30, Z('rise', 3.0))
    return c
def tipz():
    """End of the pipe."""
    if HK(.5): return -6.6
    if ON('rise+3.2'): return 3.5 * Z('rise+3.2', .6) - 2.4
    if ON('rise-.7'): return mix(-7.7, -2.6, Z('rise', 3.0))
    if ON('bad-.3'): return mix(-7.7, -5.1, Z('bad-.3', .8))
    if ON('dip-1.0'): return -7.7
    return mix(-D + .30, -7.7, Z('pour+2.0', 3.4)) if ON('pour+2.0') else -D + .30
def pk(): return 1. if HK(.4) else 0. if HK(.8) and False else (Z('pipe', 1.5) if ON('pipe') else 0.)


def build():
    global G, wt, cc, dt, pi, fu, cg, mx, ppl, cs, pg, crn, heap_, vf
    ys = np.unique(np.concatenate([grid(YL, (-R_ - .14,), (-R_,), (R_,), (R_ + .14,), YH, step=.45), np.linspace(-R_, R_, 33)])); xs = np.unique(np.concatenate([np.arange(0, 1.95, .12), grid(2.0, W, step=.6)])); G = Ground(ys, W, [lambda y: -2.4 + .12 * np.sin(y * .8), lambda y: -7.4 + .14 * np.sin(y * .6)], ['fill', 'sand', 'clay2'], ZB, surf=0., skin=.12, tops=['pav', 'soil2', 'grass'], topm=None, xs=xs); G.stones(24, lambda y, z: abs(y) < R_ + .4, (.10, .28), z1=-.6)
    X, Y = G.X, G.Y; r_ = np.sqrt(X ** 2 + Y ** 2); T = np.where(np.abs(ys) < R_ + .001, -D, 0.); T = np.interp(G.y_, ys, T) if len(ys) != len(G.y_) else T; T = np.where(np.abs(G.y_) < R_ + .001, -D, 0.); zz = np.where(r_ < R_ + .01, -D, 0.); G.cut(T, dz=zz - T[None], key=1, topm=lambda x, y: np.where(np.sqrt(x * x + y * y) < R_ + .06, 1, np.where(np.abs(y) > 6.2, 2, 0)))
    wt = halfcyl('wt', R_ - .01, 'water', 40); cc = halfcyl('cc', R_ - .004, 'fresh', 40); dt = halfcyl('dt', R_ - .002, 'dirty', 40); [setattr(o.location, 'x', q) for o, q in ((wt, .012), (cc, .016), (dt, .018))]; cs = halftube('cs', R_, R_ + .13, 'steel', 40); cs.location.x = .02; zspan(cs, -2.2, .35); cg = cage_round('cg', R_ - .24, 8.7, 9); cg.location = (.03, 0, -D + .3)
    pi = rod('pi', RP, C['yellow'], 20); fu = B().cyl((0, 0, 0), (0, 0, .85), RP, C['yellow'], 30, .80).cyl((0, 0, .85), (0, 0, .95), .80, C['yellow'], 30).build('fu'); pg = B().ball((0, 0, 0), .16, C['red'], 18, 10).build('pg'); crn = Crane('cr', M['blue'], 9.4, 66); ppl = people(3); heap_ = halfrev('hp', [(0, 0), (1.42, 0), (.95, .34), (.40, .66), (0, .75)], 'sand2', 36); vf = halfcyl('vf', R_, 'dirty', 40); vf.location.x = .022
    b = B(); b.box((0, 0, .72), (6.4, 1.9, .28), M['dark']).box((2.45, 0, 1.65), (1.35, 2.1, 1.7), M['white']).box((3.13, 0, 1.95), (.04, 1.7, .75), M['glass']).cyl((-2.5, 0, 2.25), (-.1, 0, 1.75), .75, C['white'], 26, 1.18).cyl((-.1, 0, 1.75), (1.45, 0, 1.45), 1.18, C['white'], 26, .72).cyl((-.35, 0, 1.80), (-.05, 0, 1.74), 1.19, C['red'], 26, 1.19); [b.cyl((x, s_ * .72, .42), (x, s_ * 1.02, .42), .42, M['rubber'], 20) for x in (-2.0, -1.0, 2.3) for s_ in (-1, 1)]; b.prism if False else None; mx = b.build('mx', None, .02); G.plants('a -10.4 -7.4 .9, f -11.2 7.4 1.0, s -7.6 7.8 .8')


def pose(t):
    c = lev(); z = tipz(); k = pk(); hk = HK(.5); zspan(cc, -D + .004, c, c > -D + .02); top = max(c, -D); dirty = .46 * c01((c + D) * 3); cutd = (1 - Z('cut', .5)) if ON('cut') and not HK() else 1.; zspan(dt, top, top + dirty * cutd, dirty * cutd > .03 and c > -D + .02); w0 = top + dirty * cutd; zspan(wt, max(w0, -D + .004), LW, LW - w0 > .03)
    dr = ON('drop+.8') and not ON('pipe-.4') and not HK(); vis(heap_, dr); heap_.scale = (1, 1, max(.02, c01((NOW[0] - T_('drop+.8')) / 3.0)) if dr else .02); heap_.location = (.02, 0, -D)
    bad = Z('bad+.3', .7) * (1 - (Z('rise-.6', .4) if ON('rise-.6') else 0.)) if ON('bad+.3') and not HK() else 0.; zspan(vf, c - .02, c + .02 + .35 * bad, bad > .05)
    on = (k > .02) and not ON('rise+3.9'); on = on or HK(.5); zt = z if k >= .999 or hk else mix(2.2, z, k); bar(pi, (.24, 0, zt), (.24, 0, max(zt + .3, 1.55) + (0 if zt < 1.2 else .6)), on); vis(fu, on and (hk or ON('fun-.2'))); fu.location = (.24, 0, max(1.5, zt + .3)); f = Z('plug+.4', 2.2) if ON('plug+.4') and not hk else 0.; vis(pg, ON('plug-.2') and not ON('pour+.5') and not HK()); pg.location = (.42, 0, mix(1.75, -D + .30, f))
    crn.pose(-7.2, -4.4, 0, .62, .92); h = (.24, 0, max(1.5, zt + .3) + .95); crn.hang(h if on else (-1.6, 0, 4.4), True); ko = 1. if hk else (IO('drop-.4', 'pipe-.6', .3, .3) if ON('drop-.4') and not ON('pipe') else (IO('plug-.4', 'rise+3.0', .4, .4) if ON('plug-.4') else 0.)); mx.location = (-.8, 4.65, 0); mx.rotation_euler.z = math.pi / 2; grow(mx, .92 * ko)
    put(ppl[0], -1.4, -3.2, 0, .9, 1.); put(ppl[1], -3.0, -2.2, 0, .4, 1.); put(ppl[2], -.6, 7.2 if ko > .3 else 5.4, 0, -1.6, 1.)


def overlay(p):
    t = p.t; X = .10; c = lev(); z = tipz(); f = FD('drop', 'pipe-.3') if not HK() else 0.
    if f > 0:
        r = np.random.default_rng(3); n = 230; ph = r.uniform(0, 1, n); u = (ph + (NOW[0] - T_('drop')) * .42) % 1; born = (NOW[0] - T_('drop')) * .42 > ph; zz = mix(1.1, -D + .2, 0) - u * (D + .9); s_ = .16 + 1.15 * np.clip((.0 - zz) / D, 0, 1) ** .8; yy = r.normal(0, .45, n) * s_; kind = r.integers(0, 3, n)
        for i in range(n):
            if not born[i]: continue
            q = p.S(float(np.clip(yy[i], -R_ + .1, R_ - .1)), float(zz[i]), X)[0]; sp = c01(-zz[i] / 3.); col = (tuple(mix(np.array((.78, .77, .74)), np.array((.72, .55, .33)), sp)), tuple(mix(np.array((.78, .77, .74)), np.array((.55, .57, .60)), sp)), (.78, .77, .74))[kind[i]]; p.dot(q, (8.5, 10.5, 7. + 12 * sp)[kind[i]], col, f * (.95, .95, .95 * (1 - .75 * sp))[kind[i]])
        p.poly(p.S([-R_, R_, R_, -R_], [-D, -D, LW, LW], X), (.80, .79, .75), .34 * Z('drop+1.0', 4.0) * f if ON('drop+1.0') else 0., None, 0, 1.)
    p.tg('drop', (0, -4.8), 'drop+2.2', 'pipe-.3'); p.lab('pipe', (.4, .1, -4.6), (4.6, -3.4), 'pipe+.6', 'plug-.1'); p.lab('fun', (.4, .5, 2.1), (4.9, 1.5) if False else (-4.8, 2.2), 'fun', 'pour-.2'); p.lab('plug', (.6, .05, float(mix(1.75, -D + .30, Z('plug+.4', 2.2) if ON('plug+.4') else 0.))), (4.7, -5.6), 'plug+.2', 'pour+.2'); f = FD('pour+.2', 'dip-1.0') if ON('pour+.2') and not HK() else 0.; g = (FD('dip-.4', 'bad-.2') if ON('dip-.4') else 0.) + (FD('rise', 'rise+3.0') if ON('rise') else 0.)
    if f > 0 or g > 0: q = max(f, g); z0 = next((v for v in np.arange(1.4, z, -.15) if p.S(0, v, .5)[0][1] > 425), z + .2); p.flow(p.S([0, 0], [z0, z + .1], .5), 26, .55, 8, WH, q); v = np.linspace(0, 1, 24); [p.curve(p.S(s_ * (.14 + .94 * np.sin(v * math.pi / 2) ** .8), z - .12 + 1.35 * (1 - np.cos(v * math.pi / 2)) ** 1.2 - .10 * np.sin(v * math.pi) * (z > -D + .8), X), OR, 11, q, 2.4) for s_ in (-1, 1)]
    p.tg('pour', (0, (c - D) / 2 - .2), 'pour+2.6', 'dip-1.2'); f = FD('wout', 'dip-1.0')
    if f > 0: [p.arrow(p.S(s_ * .95, c + 1.0, X)[0], p.S(s_ * .95, c + 2.4, X)[0], WH, 14, f) for s_ in (-1, 1)]; [p.flow(p.S([s_ * 1.0, s_ * 1.3, s_ * 2.6, s_ * 3.4], [LW + .1, .55, .35, .02], X), 9, .7, 6.5, BLUE, f) for s_ in (-1, 1)]
    p.tg('wout', (4.7, 1.3) if False else (-4.6, 1.3), 'wout+.1', 'dip-1.0'); f = FD('dip', 'bad-.1')
    if f > 0: p.arrow(p.S(.95, (c + z) / 2, X)[0], p.S(.95, c - .05, X)[0], GR, 10, f); p.arrow(p.S(.95, (c + z) / 2, X)[0], p.S(.95, z + .02, X)[0], GR, 10, f); p.line(p.S([.2, 1.3], [z, z], X), GR, 5, f, (12, 9), 0)
    p.lab('dip', (.1, 1.0, (c + z) / 2), (2.6, (c + z) / 2 - 1.9), 'dip', 'bad-.1'); f = FD('bad+.3', 'rise-.8') if ON('bad+.3') and not ON('rise') else 0.
    if f > 0: [p.curve(p.S([s_ * 1.2, s_ * .7, s_ * .28], [c + 1.3, c + .5, c + .15], X), BLUE, 13, f, 2.5) for s_ in (-1, 1)]; p.cross(p.S(-2.3, c + .3, X)[0], 44 * pop(t, T_('bad+.5')), f)
    p.tg('bad', (0, c - 1.0), 'bad+.4', 'rise-.8'); p.lab('old', (.1, -R_ + .3, c + .2), (-4.6, 1.6), 'old+1.0', 'cut+.1'); p.lab('cut', (.1, R_ - .2, -.25), (4.5, 1.7), 'cut+.3', 'end+.1'); p.ok((0, -3.4), 'cut+.7', 'end+.1')
