"""Permeable reactive barrier: old leak, plume in the groundwater moving to a river, trench filled with iron, water passes and the poison reacts, no pump, keyed into the clay."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['iron'] = flat('c_iron', '#6d5a50', .9, .20, 2.4, .1, .5, 7.)
else: from ov import *
FILE = '124_a_filter_for_dirty_groundwater'; SEED = 124; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.8, 10.8, 12.4, -8.8; B0_, B1_ = 1.4, 2.5; YR = 8.0; PU = (.62, .25, .66)
def top_(y): y = np.asarray(y, float); return -2.7 / (1 + np.exp(-(y - YR) * 2.6))
def gwt(y): y = np.asarray(y, float); return -1.35 - .035 * (y - YL) - .25 / (1 + np.exp(-(y - 6.5) * 1.2))
def cly(y): y = np.asarray(y, float); return -6.1 + .16 * np.sin(y * .5)
LABELS = dict(leak=('An old leak', 'red'), plume=('Poison in the water', 'red'), slow=('Slower than a snail', 'blue'), river=('River', 'blue'), trench=('A trench in its way', 'navy'), iron=('Iron chips', 'or'), react=('Iron breaks it down', 'gr'), clean=('Clean water', 'gr'), free=('No pump, no power', 'gr'), under=('It slips below', 'red'), key=('Down to the clay', 'gr'), clay=('Clay', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.6, 21.2), (1.6, -3.2, 14.0), top=[(-5, -8, 4)], cy=1080)
    t = hook(s, "Years ago, something leaked here. | Now the groundwater carries it, | straight toward the river.", 'A filter in<br>the ground')
    t = beat(s, t, 'The problem', 'It travels underground', "Groundwater is slow, often less than one meter a day. | But it never stops, | and it takes the poison along.", 'B', slow=(0, .3), plume=(2, -.3)); t = max(t, s.E['plume'] + 1.9)
    t = beat(s, t, 'The idea', 'Not a wall, a filter', "So a trench is dug right across its way, | and filled with tiny iron chips.", trench=(0, .2), iron=(1, 0)); t = max(t, s.E['iron'] + 2.2)
    t = beat(s, t, 'What happens inside', 'Iron does the work', "The water can pass. | But the iron reacts with the poison, | and breaks it down into harmless parts.", 'C', thru=(0, 0), react=(1, 0), clean=(2, .3)); t = max(t, s.E['clean'] + 2.2)
    t = beat(s, t, 'The best part', 'It runs by itself', "There's no pump, and it needs no power. | The water brings the dirt to the filter by itself, | often for more than ten years.", 'B', free=(0, .1)); t = max(t, s.E['free'] + 4.0)
    t = beat(s, t, 'But', 'It has to go deep enough', "If the trench is too short, | the water slips through below. | So it has to reach down to the clay.", under=(1, -.2), key=(2, .2)); t = max(t, s.E['key'] + 2.0)
    close(s, t, "You don't have to chase the dirt. | You wait where it has to pass.", 'Wait where<br>it has to pass')
    pops(s, 'slow plume trench iron react clean free under key'); s.sound('water', s.E['slow'], 3.0, .20); s.sound('rumble', s.E['trench'], 1.8, .40); s.sound('rumble', s.E['iron'], 1.3, .28)


def tr():
    """(depth of the trench 0..1, filling 0..1, level of its bottom)."""
    if HK(.5): k = 1 - Z('rew+.05', .4); return k, k, -6.7
    d = Z('trench', 1.5) if ON('trench') else 0.; f = Z('iron', 1.2) if ON('iron') else 0.; zb = -6.7
    if ON('under-1.6'): zb = mix(-6.7, -4.1, Z('under-1.6', .8)) if not ON('key') else mix(-4.1, -6.7, Z('key', 1.0))
    return d, f, zb
def front():
    """How far the plume has come (y)."""
    if HK(.5): return mix(1.5, -4.2, Z('rew+.05', .45))
    a = mix(-4.2, 1.2, Z('slow', 5.0)) if ON('slow') else -4.2
    return a


def build():
    global G, ir, wt, ppl, ex, tk, brk, pil, hs
    ys = np.unique(np.concatenate([grid(YL, (B0_,), (B1_,), YH, step=.35)])); G = Ground(ys, W, [cly], ['sand', 'clay2'], ZB, surf=top_, skin=.12, tops=['grass', 'iron', 'pav'], topm=None); G.stones(26, lambda y, z: z > top_(y) - .7 or B0_ - .3 < y < B1_ + .3 or z > cly(y) - .2 and z < cly(y) + .3, (.10, .28), z1=-1.0)
    ir = slab('ir', B0_, B1_, -1., 0., 'iron', .012, -W + .02); wt = Water('wt', np.linspace(YR - .4, YH - .004, 24), top_(np.linspace(YR - .4, YH - .004, 24)), W - .02, amp=.05, level=-1.75); ex = Excavator('ex', M['yellow']); ppl = people(3); b = B(); b.box((-4.2, -8.0, 1.2), (3.6, 3.6, 2.4), C['brick']).box((-4.2, -8.0, 2.5), (3.8, 3.8, .2), C['slate']).cyl((-5.0, -8.8, 2.4), (-5.0, -8.8, 5.0), .34, C['brick'], 20, .28); [b.box((-2.36, -9.0 + 1.0 * i, 1.3), (.08, .6, .8), C['black']) for i in range(3)]; hs = b.build('hs', None, .02)
    b = B(); [b.cyl((-.9 - .75 * (i % 2), -6.0 + .72 * (i // 2), 0), (-.9 - .75 * (i % 2), -6.0 + .72 * (i // 2), .95), .30, C['terra'] if i % 3 else C['blue'], 20) for i in range(4)]; b.cyl((-.55, -4.2, .30), (-.55, -3.25, .30), .30, C['terra'], 20); brk = b.build('brk'); G.plants('a -9.6 -3.4 1.0, f -10.8 .6 1.0, s -3.8 5.4 .8, a -8.4 5.6 .9, s -1.8 6.6 .7, t -6.0 -1.6 .8')


def pose(t):
    d, f, zb = tr(); y = G.y_; ins = (y > B0_) & (y < B1_); T = np.where(ins, zb * d, top_(y)); G.cut(T, key=(round(d, 3), round(zb, 3)), topm=lambda x, yy: np.where((yy > B0_) & (yy < B1_) & (d > .01), 1, 0)); z1 = mix(zb, -.02, f); vis(ir, f > .01); ir.scale.z = max(.02, z1 - zb); ir.location.z = zb; wt.level(-1.75 + .03 * math.sin(t * 1.3))
    k = IO('trench-.5', 'iron+1.4', .4, .4) if ON('trench-.5') and not HK() else 0.; digging(ex, -4.4, -.8, 0, 0. + .3, max(0, t - T_('trench')) / 1.4, 1, .62 * k) if k > 0 else grow(ex.root, 0.) if hasattr(ex, 'root') else None; put(ppl[0], -1.4, -1.4, 0, .9, 1.); put(ppl[1], -2.6, 4.2, 0, -.8, 1.); put(ppl[2], -1.0, -7.4, 0, .4, 1.)


def overlay(p):
    t = p.t; X = .06; d, fi, zb = tr(); wet = (.40, .60, .88); y = np.linspace(YL + .02, YR - .05, 80); p.poly(np.concatenate([p.S(y, gwt(y), X * .3), p.S(y[::-1], cly(y[::-1]), X * .3)]), wet, .46, None, 0, 1.); y2 = np.linspace(YR - .05, YH - .02, 20); p.poly(np.concatenate([p.S(y2, top_(y2) - .02, X * .3), p.S(y2[::-1], cly(y2[::-1]), X * .3)]), wet, .46, None, 0, 1.); p.line(p.S(y, gwt(y), X), BLUE, 6, 1., None, 3)
    F = front(); sl = c01((ON('under-.4') and not ON('key+.3')) and Z('under-.4', 1.2) or 0.); r = np.random.default_rng(4); n = 330; u = r.uniform(0, 1, n); w = r.uniform(0, 1, n); sp = 1.05; y0 = -5.6 + (u * 12.4 + (t * .42)) % 12.4 if not HK() else -5.6 + (u * 12.4 + t * .42) % 12.4
    for i in range(n):                                                                  # plume
        q = float(y0[i]); hgt = .9 + 2.0 * c01((q + 5.6) / 5.0); mid = -2.0 - 1.15 * c01((q + 5.6) / 6.0); z = mid + (w[i] - .5) * hgt * 1.0; z = min(z, float(gwt(q)) - .10); a = c01((q + 5.6) / .5)
        lim = B0_ + 1.15 * float(w[(i * 7) % n]) if (fi > .5 or HK()) else F
        if fi <= .5 and not HK(.5) and q > F: continue
        if HK(.5) and q > min(F, lim): continue
        if fi > .5:
            if q > lim and not (sl > 0 and z < 9 and w[i] < sl): continue
            if sl > 0 and w[i] < sl and q > -1.6: z = mix(z, zb - .25 - 1.3 * w[i], c01((q + 1.6) / 2.6)); (None)
            if sl > 0 and q > lim and w[i] < sl and q > B0_ + 1.0 + 5.0 * c01(sl * 1.0): continue
        p.dot(p.S(q, max(z, float(cly(q)) + .1), X)[0], 7.0, PU, .9 * a)
    if fi > .5 or HK():
        for i in range(60):
            q = B1_ + .1 + ((r.uniform(0, 1) * 5.4 + t * .42) % 5.4); z = r.uniform(-4.9, -2.3); f = c01((q - B1_) / .5) * c01((YR + .4 - q) * 2) * (1 - sl * .9)
            if q > B1_ + .1: p.dot(p.S(q, min(z, float(gwt(q)) - .15), X)[0], 6.0, (.20, .55, .90), .85 * f)
    p.tg('leak', (-5.4, 2.3), 'leak' if 'leak' in p.__dict__ else 'slow', 'trench') if False else None; f = FD('slow', 'trench-.4')
    if f > 0: [p.arrow(p.S(-3.4 + 4.2 * i, -5.3, X)[0], p.S(-1.4 + 4.2 * i, -5.3, X)[0], BLUE, 14, f) for i in range(3)]
    p.tg('slow', (2.2, -4.5) if False else (3.6, -4.4), 'slow+.2', 'plume-.1'); p.tg('plume', (-3.0, -4.25), 'plume', 'trench-.3'); p.tg('river', (9.0, -.6), 'slow', 'thru-1.2'); p.tg('clay', (-8.6, -7.4), 'slow', 'thru-1.2'); p.tg('trench', (4.2 if False else 4.6, 1.0), 'trench+.4', 'iron+.1'); p.lab('iron', (.1, 1.95, -1.0), (4.9, 1.0), 'iron+.4', 'thru-1.0'); f = FD('thru', 'free-1.0')
    if f > 0: p.arrow(p.S(-2.6, -5.35, X)[0], p.S(.6, -5.35, X)[0], BLUE, 15, f); p.arrow(p.S(3.4, -5.35, X)[0], p.S(6.6, -5.35, X)[0], BLUE, 15, f)
    p.lab('react', (.1, 1.95, -3.0), (1.95, 1.4), 'react', 'free-1.0'); p.tg('clean', (5.5, -3.2), 'clean', 'free-.8'); f = FD('free', 'under-1.0')
    if f > 0: [p.arrow(p.S(a_, -5.4, X)[0], p.S(a_ + 2.4, -5.4, X)[0], BLUE, 14, f) for a_ in (-6.4, -2.2, 4.0)]
    p.tg('free', (1.95, 1.4), 'free+.1', 'under-1.0'); f = FD('under', 'key+.2')
    if f > 0: v = np.linspace(-.6, 5.0, 24); p.curve(p.S(v, -3.4 - 1.9 * np.sin((v + .6) / 5.6 * math.pi), X), RED, 14, f, 2.5)
    p.tg('under', (1.95, -7.2), 'under+.2', 'key+.2'); p.lab('key', (.1, 1.95, -6.5), (4.8, -7.7), 'key+.8', 'end+.1'); p.ok((1.95, -7.6) if False else (3.2, -5.6), 'key+1.1', 'end+.1')
