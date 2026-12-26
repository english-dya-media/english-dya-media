"""Water well: open hole in wet sand falls in; pipe with slots, gravel pack, clay seal, pump and funnel of depression."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['gpk'] = flat('c_gpk', '#d8d3c4', .85, .14, 2.); C['bent'] = flat('c_bent', '#7d6a55', .95, .10, 2.); C['cas'] = flat('c_cas', '#5b7fa6', .45); C['cas2'] = flat('c_cas2', '#6d90b5', .45)
else: from ov import *
FILE = '95_bottom_of_a_well'; SEED = 95; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -9.4, 9.4, 12.4, -10.9; ZW, ZT, ZE = -3.3, -9.2, -9.7; RB, RC = .98, .40; ZG, ZQ = -5.4, -8.95
LABELS = dict(sand=('Wet sand', ''), gw=('Groundwater', 'blue'), fall=('It falls in', 'red'), suck=('Sand in the pump', 'red'), pipe=('A pipe', 'navy'), slot=('Thin slots', 'navy'), grav=('Clean gravel', 'or'), hold=('Sand stays out', 'gr'), thru=('Water comes in', 'blue'), plug=('Clay', 'or'), dirty=('Dirty water stops here', 'red'), pump=('Pump', 'navy'), fun=('Like a funnel', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -4.0, 14.6), (0, -5.0, 9.4), top=[(-6, 5, 4.6)], cy=1080); s.shot('D', (0, -.2, -7.3), 4.6, 13, 8); s.shot('E', (0, 0, -3.0), 9.8, 13, 8)
    t = hook(s, "You turn on the tap, | and the water comes from down here. | But what keeps the sand out?", 'What is at the<br>bottom of a well?')
    t = beat(s, t, 'Just a hole', 'It falls in', "A hole in wet sand falls in by itself. | And if you pump, | you mostly get sand.", 'B', hole=(0, -.5), fall=(0, 1.1), suck=(2, 0)); t = max(t, s.E['suck'] + 1.7)
    t = beat(s, t, 'Step 1', 'A pipe with slots', "So a pipe goes into the hole. | Down here, it has thousands of thin slots.", 'C', pipe=(0, 0), slot=(1, .2)); t = max(t, s.E['slot'] + 1.9)
    t = beat(s, t, 'Step 2', 'Gravel around it', "Around the slots, there's clean gravel. | It holds the sand back, | and lets the water through.", 'D', grav=(0, 0), hold=(1, 0), thru=(2, 0)); t = max(t, s.E['thru'] + 2.6)
    t = beat(s, t, 'Step 3', 'A plug of clay', "Higher up, the gap is closed with clay. | So dirty water from the surface | can't run down along the pipe.", 'E', plug=(0, .2), dirty=(1, 0)); t = max(t, s.E['dirty'] + 2.6)
    t = beat(s, t, 'Now pump', 'The water bends down', "When the pump runs, | the groundwater sinks around the well, | like a funnel.", 'B', pump=(0, 0), fun=(1, 0)); t = max(t, s.E['fun'] + 2.9)
    close(s, t, "A good well takes the water, | and leaves the sand where it is.", 'Take the water,<br>leave the sand')
    pops(s, 'fall suck pipe slot grav hold thru plug dirty pump fun'); s.sound('drill', s.E['hole'], 1.3, .26); s.sound('rumble', s.E['fall'], 1.2, .40); s.sound('rumble', s.E['grav'], 1.4, .30, 4); s.sound('water', s.E['thru'], 2.6, .24); s.sound('water', s.E['pump'], 4.0, .24)


def dr(e, d, a=.5): return 1. if HK(.0) else (1 - Z('rew', a) if HK(1.) else (Z(e, d) if ON(e) else 0.))
def draw(): return 1. if HK(.0) else (1 - Z('rew', .8) if HK(1.2) else (Z('fun-.3', 2.6) if ON('fun-.3') else 0.))
def lev(y): r = np.clip(np.abs(np.asarray(y, float)), RB, 9.4); return ZW - 2.0 * draw() * np.log(9.4 / r) / math.log(9.4 / RB)


def build():
    global G, bore_, slump, cas, scr, pk, pk2, seal, cap, wtr, pmp, ris, hs, ppl, hd
    ys = grid(YL, (-RB,), (RB,), YH, step=.4); xs = grid(0, (RB,), W, step=.6); G = Ground(ys, W, [lambda y: -2.1 + .12 * np.sin(y * .8), lambda y: ZE + .10 * np.sin(y * .6 + 1)], ['soil', 'sand', 'clay2'], ZB, surf=0., skin=.12, tops=['grass', 'soil2'], topm=lambda x, y: np.where((np.abs(y) < RB + .002) & (x > -RB - .002), 1, 0), xs=xs); G.stones(20, lambda y, z: abs(y) < RB + .4, (.08, .20), z1=-.8)
    bore_ = halfcyl('bore', RB, lit('sand2', .10), 30, True); bore_.location.x = .012; slump = halfcyl('slump', RB, 'sand', 30); slump.location.x = .014; cas = halftube('cas', RC - .06, RC, 'cas', 26); scr = halftube('scr', RC - .06, RC, 'cas2', 26); [setattr(o.location, 'x', .03) for o in (cas, scr)]
    pk = [stonepack(f'pk{k}', ((-RB * .82, .10), (sg * RC + sg * .02 if sg > 0 else -RB + .05, RB - .05 if sg > 0 else -RC - .02), (ZG - 1.2 * (j + 1), ZG - 1.2 * j)), .155, 'gpk', 20 + k, 1.6) for k, (sg, j) in enumerate(((1, 0), (-1, 0), (1, 1), (-1, 1), (1, 2), (-1, 2)))]; seal = halftube('seal', RC, RB, 'bent', 26); cap = halftube('cap', RC, RB + .35, 'conc', 26); [setattr(o.location, 'x', .02) for o in (seal, cap)]; wtr = halfcyl('wtr', RC - .07, 'water', 22); wtr.location.x = .02
    pmp = B().cyl((0, 0, 0), (0, 0, 1.0), .21, C['red'], 20).cyl((0, 0, 1.0), (0, 0, 1.15), .15, C['slate'], 18).cyl((0, 0, -.35), (0, 0, 0), .19, C['steel'], 18).build('pmp', None, .02); ris = rod('ris', .075, C['white'], 12); hs = house('hs', 4.6, 4.2, 2.9, 'cream', 'roof'); hs.location = (-5.6, 5.2, 0); ppl = people(2); b = B(); b.box((0, 0, .35), (.9, .9, .7), C['conc2']).cyl((0, 0, .7), (0, 0, 1.0), .24, C['blue'], 20); hd = b.build('hd', None, .03); hd.location = (-.75, 0, 0)
    b = B(); b.cyl((-.75, .3, .45), (-.75, 2.4, .45), .10, C['blue'], 12).cyl((-.75, 2.4, .45), (-3.6, 2.4, .45), .10, C['blue'], 12).cyl((-3.6, 2.4, .45), (-3.6, 3.2, .45), .10, C['blue'], 12); b.build('pp'); G.plants('a -9.6 -5.6 1.1, f -10.6 -8.2 1.1, s -2.6 -6.2 .8, t -4.4 -3.6 .8, a -10.4 1.0 .9')


def pose(t):
    h = 1. if HK(.6) else (Z('hole', 1.3) if ON('hole') else 0.); f = (0 if HK() else Z('fall', 1.2)) * (1 - (Z('pipe-.9', .8) if ON('pipe-.9') else 0.)); zspan(bore_, mix(0, ZT, h), -.02, h > .01); T = np.where(np.abs(G.y_) < RB, mix(0, ZT, h), 0.); G.cut(T, dz=np.where((G.X < -RB - .001) & (np.abs(G.Y) < RB), -T[None], 0.), key=round(h, 3)); zspan(slump, ZT, mix(ZT, ZW - .3, f), f > .01)
    c = dr('pipe', 1.3); d = 9.0 * (1 - c); zspan(scr, ZQ + d, ZG - .55 + d, c > .01); zspan(cas, ZG - .55 + d, .55 + d if d < .5 else ZG - .55 + d + 6.0, c > .01)
    for k, o in enumerate(pk): a = f'grav+{.42 * (2 - k // 2):.2f}'; q = dr(a, .5); vis(o, q > .02); o.location.z = .9 * (1 - q)
    q = dr('plug-.2', 1.0); zspan(seal, mix(ZG, -.75, 0), mix(ZG, -.75, q), q > .01); q2 = dr('plug+.6', .4); zspan(cap, -.75, .10, q2 > .5); L = float(lev(0.)); zspan(wtr, ZQ, min(L, ZG + 5), c > .97); on = dr('pump-.6', .6); pmp.location = (.02, 0, mix(1.0, -6.4, on)); vis(pmp, on > .02); bar(ris, (.02, 0, pmp.location.z + 1.1), (.02, 0, .9), on > .02); vis(hd, HK(.4) or ON('pump-.2')); put(ppl[0], -1.8, -2.4, 0, 1.0, 1.); put(ppl[1], -3.0, 1.4, 0, -.5, 1.)


def overlay(p):
    t = p.t; X = .012; y = np.linspace(YL + .02, YH - .02, 120); z = lev(y); a = 1.; top = p.S(y, z, X); q = np.concatenate([top, p.S(y[::-1], ZE + .10 * np.sin(y[::-1] * .6 + 1), X)]); m1 = np.abs(y) > RB
    for sg in (-1, 1): m = (y * sg) > RB; yy = y[m]; P = np.concatenate([p.S(yy, z[m], X), p.S(yy[::-1], ZE + .10 * np.sin(yy[::-1] * .6 + 1), X)]); P[:, 1] = np.maximum(P[:, 1], 396); p.poly(P, (.40, .60, .88), .46, None, 0, 1.); L_ = p.S(yy, z[m], X); p.line(L_, BLUE, 6, 1., None, 3) if L_[:, 1].min() > 400 else None
    v = np.linspace(-RB, RB, 9); P = np.concatenate([p.S(v, 0 * v + ZT - .02, X), p.S(v[::-1], ZE + .10 * np.sin(v[::-1] * .6 + 1), X)]); p.poly(P, (.40, .60, .88), .46, None, 0, 1.) if P[:, 1].min() > 400 else None
    if HK(.0) or ON('slot-.2') or ON('pipe+1.2'):
        for z_ in np.arange(ZQ + .12, ZG - .6, .115): p.line(p.S([-RC + .05, RC - .05], [z_, z_], .05), NAVY, 3.2 * p.k_ if hasattr(p, 'k_') else 3.2, .75, None, 0)
    p.tg('sand', (-6.2, -5.4), 'hole-.4', 'pipe-.6'); p.tg('gw', (5.8, -4.0), 'hole-.2', 'pipe-.6'); p.tg('fall', (3.4, -7.0), 'fall+.2', 'pipe-.6'); f = FD('suck', 'pipe-.8')
    if f > 0: p.flow(p.S([.0, .0, .0], [ZW - .6, -1.4, 1.6], .3), 10, .8, 13, (.80, .62, .30), f)
    p.tg('suck', (0, 2.6), 'suck+.1', 'pipe-.8'); p.lab('pipe', (.1, RC, -2.6), (2.8, -1.4), 'pipe+.8', 'grav-.7'); p.lab('slot', (.1, RC, -7.3), (2.9, -6.6), 'slot', 'grav-.7'); p.lab('grav', (.1, .75, -6.6), (1.72, -5.75), 'grav+.6', 'thru-.1'); f = FD('hold', 'plug-1.0')
    if f > 0:
        r = np.random.default_rng(5); [p.dot(p.S(sg * (RB + .10 + .5 * u + .05 * math.sin(t * 3 + u * 9)), z_, X)[0], 9, (.74, .55, .24), f) for u, z_, sg in zip(r.uniform(0, 1, 46), r.uniform(-8.8, -5.7, 46), r.choice([-1, 1], 46))]
    p.tg('hold', (-1.62, -5.75), 'hold+.1', 'plug-1.0'); f = FD('thru', 'plug-1.0')
    if f > 0: [p.flow(p.S([sg * 2.25, sg * 1.2, sg * .2], [z_ - .1, z_, z_ + .1], .1), 9, .32, 9, BLUE, f, ph=.27 * i) for i, z_ in enumerate((-8.5, -7.9, -7.3, -6.7)) for sg in (-1, 1)]
    p.tg('thru', (1.6, -9.35), 'thru+.1', 'plug-1.0'); p.lab('plug', (.1, .75, -3.4), (3.0, -2.8), 'plug+.7', 'pump-.8'); f = FD('dirty', 'pump-.8')
    if f > 0: [p.flow(p.S([sg * 3.4, sg * 1.5, sg * .78], [.25, .12, -.55], .2), 11, .40, 9, (.55, .36, .20), f, ph=.4 * k) for k, sg in enumerate((-1, 1))]; [p.ok((sg * .72, -1.25), 'dirty+.5', 'pump-.8', False, 26) for sg in (-1, 1)]
    p.tg('dirty', (0, 2.2), 'dirty+.2', 'pump-.8'); p.lab('pump', (.1, .1, -5.9), (-3.4, -6.4), 'pump', 'fun+.6'); f = FD('pump+.2', 1e9)
    if f > 0: p.flow(p.S([0, 0], [-5.0, .8], .3), 10, .8, 8, WH, f); [p.flow(p.S([sg * 7.2, sg * 3.0, sg * .5], [-6.6 - .7 * k, -7.0 - .5 * k, -7.3 - .3 * k], X), 12, .26, 8, BLUE, f, ph=.3 * k) for k in range(2) for sg in (-1, 1)]
    p.tg('fun', (4.6, -2.6), 'fun+.6', 'end+.3')
