"""Gabion wall: cages with stones, weight against soil, water runs through, bends without cracking, geotextile behind."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['fab'] = flat('c_fab', '#f4f1e6', .9, .05, 2.); C['gst'] = flat('c_gst', '#c9c2b2', .9, .16, 1.6); C['gst2'] = flat('c_gst2', '#aaa79d', .9, .16, 1.6)
else: from ov import *
FILE = '92_wall_of_cages'; SEED = 92; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.0, 10.0, 12.4, -4.6; U = 1.3; ROW = [(-3, 3), (-2, 2), (-2, 2), (-1, 1)]; ZT = 4 * U; LX = 2.42
LABELS = dict(cage=('A cage of steel wire', 'navy'), ston=('Stones', ''), push=('Soil pushes', 'red'), wt=('Its own weight', 'gr'), m3=('1 cubic meter = 1 car', 'navy'), wat=('Water runs through', 'blue'), nop=('No pressure behind', 'gr'), bend=('It bends', 'or'), nocr=('No crack', 'gr'), fab=('Fabric', 'navy'), wash=('The soil washes out', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (1.0, .5, 13.0, -14, 8), (-.4, 1.1, 9.4, -14, 8), top=[(-3, 0, 6.6)], cy=1070, az=-36); s.shot('D', (0, -2.9, .7), 5.2, -14, 10)
    t = hook(s, "No concrete, no mortar. | Just stones in wire cages. | And this wall holds back a whole hill.", 'A wall made<br>of cages')
    t = beat(s, t, 'How it works', 'Wire, and then stones', "Each cage is a box of steel wire. | It gets filled with stones, | closed, and tied to the next one.", 'D', cage=(0, .2), ston=(1, -.2)); t = max(t, s.E['ston'] + 2.4)
    t = beat(s, t, 'Why it holds', 'Simply by its weight', "Behind it, the soil pushes. | The wall just stands there and pushes back, | simply by its weight.", 'B', push=(0, .3), wt=(2, 0)); t = max(t, s.E['wt'] + 1.8)
    t = beat(s, t, 'The best part', 'Water runs right through', "When it rains, water runs right through. | Behind a solid wall, it would build up and push. | Here, it can't.", 'C', wat=(0, .2), nop=(2, 0)); t = max(t, s.E['nop'] + 1.7)
    t = beat(s, t, 'And', "It bends, but doesn't crack", "If the ground gives way a little, | the cages bend with it. | Concrete would crack.", 'B', bend=(0, .3), nocr=(2, 0)); t = max(t, s.E['nocr'] + 1.7)
    t = beat(s, t, "Don't forget", 'The fabric behind it', "One thing is easy to forget: | a layer of fabric behind the cages. | Without it, the soil washes out through the stones.", 'C', wash=(2, .4), fab=(1, 0)); t = max(t, s.E['wash'] + 2.4)
    close(s, t, "Stones, wire, and gravity. | Sometimes, the simple way is the best one.", 'Stones, wire<br>and gravity')
    pops(s, 'cage ston push wt wat nop bend nocr fab wash'); s.sound('rumble', s.E['ston'], 1.4, .5, 5); s.sound('rain', s.E['wat'] - .2, 3.6, .30); s.sound('rumble', s.E['bend'], 1.8, .30); s.sound('water', s.E['wash'], 1.8, .24)


def hill0(y): y = np.asarray(y, float); return np.clip(1.45 * (y - .9), 0, ZT) + np.where(y > 5, .35 * (y - 5) * .55, 0)
def lev(): return 4. if HK(.0) else (4 * (1 - Z('rew', .8)) if HK(1.2) else (.0 if not ON('push-1.6') else 4 * Z('push-1.6', 1.5)))      # finished rows
def sag(y): k = IO('bend', 'fab-1.0', 1.4, .8) if ON('bend') else 0.; return -.62 * k * np.exp(-((np.asarray(y, float) + 3.6) / 2.6) ** 2)
def gone(): return IO('wash', 'end+.2', 1.8, .8) if ON('wash') else 0.
def fabon(): return 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else (0. if not ON('fab') else (1 - gone()) * Z('fab', .5) if not ON('end') else 1 - gone()))


def build():
    global G, gab, fb, car, ppl, w0, s0, wat
    ys = grid(YL, (-.0,), (.04,), YH, step=.25); G = Ground(ys, W, [lambda y: wave(-2.6, .15)(y)], ['soil', 'clay2'], ZB, surf=lambda y: np.where(np.asarray(y) > .02, np.maximum(hill0(y), ZT), 0.), skin=.10, tops=['grass', 'soil', 'asph'], topm=lambda x, y: np.where((y > -8.9) & (y < -6.0), 2, 0)); G.stones(16, lambda y, z: False, (.10, .26), z1=-1.0)
    r = np.random.default_rng(4); K = [stonepack(f'sp{k}', ((-LX / 2 + .05, LX / 2 - .05), (-U / 2 + .04, U / 2 - .04), (.05, U - .05)), .25, 'gst' if k % 2 else 'gst2', 5 + k, 1.25) for k in range(3)]; wb = wirebox('wb', LX - .02, U - .02, U - .02, 'galv', 3.2, .020); [vis(o, 0) for o in K + [wb]]; gab = []
    for i, (a, n) in enumerate(ROW):
        for j in range(n):
            for k in range(5): e = empty(f'g{i}{j}{k}'); q = again(K[r.integers(3)], None, e); q.rotation_euler.z = math.pi * r.integers(2); q2 = again(wb, None, e); q.hide_render = q2.hide_render = False; e['i'], e['y'], e['x'] = i, U * (a + j + .5), -.02 - LX * (k + .5); e['kids'] = 2; gab.append((e, q, q2))
    fb = slab('fb', .005, .055, 0, ZT, 'fab', .012, -W + .05); car = Traffic(W, (-7.5, 2.4, 0, '#e8452f')); ppl = people(3); w0 = again(wb, 'w0'); w0.hide_render = False; s0 = [stonepack(f's0{k}', ((-LX / 2 + .05, LX / 2 - .05), (-U / 2 + .04, U / 2 - .04), (.05 + U * k / 3, U * (k + 1) / 3 - .02)), .25, 'gst' if k % 2 else 'gst2', 11 + k, 1.25) for k in range(3)]
    ln = B(); [ln.box((-.9 - 2.4 * k, -7.45, .012), (1.2, .12, .02), C['line']) for k in range(5)]; ln.build('ln')


def pose(t):
    L = lev(); hl = hill0(G.y_); y = G.y_; top = np.where(y > .02, np.maximum(hl, np.minimum(ZT + np.where(y > 5, .35 * (y - 5) * .55, 0), L * U)), 0.) if False else np.where(y > .02, np.maximum(hl, np.minimum(ZT, L * U)), 0.); g = gone(); top = top - 1.25 * g * np.where(y > .02, np.exp(-((y - .05) / 1.25) ** 2), 0); G.cut(top + sag(y), key=(round(L, 3), round(g, 3), round(float(sag(-3.6)), 3)))
    for e, q, q2 in gab: k = min(1., max(0., (L - e['i']) * 1.6)) if L < 3.99 else 1.; q.hide_render = q2.hide_render = k < .01; e.scale = (max(k, .01),) * 3; yy = e['y']; d = float(sag(yy)); e.location = (e['x'], yy, e['i'] * U + d + 1.1 * (1 - k)); e.rotation_euler.x = math.atan(float(sag(yy + .3) - sag(yy - .3)) / .6)
    f = fabon(); vis(fb, f > .02); fb.scale.z = max(f, .02) if HK(1.) or not ON('wash') else 1.; car.run(.02, .95); d = ON('cage-.4', 'push-1.2'); grow(w0, POP('cage-.3', .5) if d and ON('cage-.3') else 0); w0.location = (-.02 - LX / 2, -2.5 * U, 0)
    for k, o in enumerate(s0): a = f'ston+{.42 * k:.2f}'; q = c01((NOW[0] - T_(a)) / .34) ** 2 if d and ON(a) else 0.; vis(o, d and ON(a)); o.location = (-.02 - LX / 2, -2.5 * U, 3.2 * (1 - q))
    on = 1. if HK() else 1.; put(ppl[0], -2.9, -4.7, 0, 1.2, on); put(ppl[1], -4.6, 4.6, float(np.interp(4.6, y, top)), -.5, on * (1 if L > 3.9 else 0)); put(ppl[2], -1.0, -5.1, 0, 1.5, 1. if ON('cage-.4', 'push-1.0') else 0.)


def overlay(p):
    t = p.t; X = .06; p.lab('cage', (0, -2.5 * U, U), (-3.6, 2.5), 'cage', 'ston+.3'); p.tg('ston', (-3.3, 2.45), 'ston+.4', 'push-1.8'); [p.ar((2.5 - .28 * (2 - i), z), (.35, z), 'push', 'wat-.5', RED, 15, X) for i, z in enumerate((3.9, 2.5, 1.1))]; p.tg('push', (4.1, 2.5), 'push', 'wat-.5')
    p.ar((-1.3, 4.4), (-1.3, 1.9), 'wt', 'wat-.5', GR, 26, X); p.tg('wt', (-3.6, 4.3), 'wt', 'wat-.5'); f = FD('wat-.2', 'bend-.6')
    if f > 0:
        r = np.random.default_rng(2); [p.line(p.S([y, y - .05], [(z := 7.5 * (1 - (q + t * 1.6) % 1) + .2), z + .4], .0), BLUE, 4, .65 * f, None, 0) for y, q in zip(r.uniform(YL, YH, 60), r.uniform(0, 1, 60)) if 7.5 * (1 - (q + t * 1.6) % 1) + .2 > float(np.interp(y, [YL, -.01, .01, 5, YH], [0, 0, ZT, ZT, ZT + .9]))]
        for k, (a, b) in enumerate(((4.4, 3.5), (3.4, 2.2), (2.6, 1.0))): p.flow(p.S([5.0 - .4 * k, 2.6, .2, -1.6 - .7 * k, -4.6], [a + .8, a, b, .55 * (1 - .25 * k) + .2, .06], X), 17, .22, 8, BLUE, f, ph=.33 * k)
    p.tg('wat', (-3.2, 4.0), 'wat+.5', 'bend-.7'); p.tg('nop', (2.4, .5), 'nop', 'bend-.7'); p.lab('bend', (X, -3.0, .9), (-5.4, 2.8), 'bend+.6', 'fab-.8'); p.tg('nocr', (-3.4, 4.6), 'nocr', 'fab-.8')
    f = FD('bend', 'fab-1.0')
    if f > 0: v = np.linspace(-5.2, -.4, 30); p.line(p.S(v, 0 * v, X), NAVY, 5, f, (12, 9), 3); p.arrow(p.S(-3.4, -1.7, X)[0], p.S(-3.4, -.85, X)[0], RED, 1, 0) if False else None
    p.lab('fab', (X, .03, 4.0), (2.4, 4.4), 'fab', 'wash+.1'); f = FD('wash', 'end+.3')
    if f > 0: [p.flow(p.S([1.5, .3, -1.6, -4.7], [a + .5, a, .5 * a + .15, .1], X), 18, .30, 9, (.62, .40, .22), f, ph=.4 * k) for k, a in enumerate((2.9, 1.7, .8))]
    p.tg('wash', (2.6, .4), 'wash+.4', 'end+.3')
