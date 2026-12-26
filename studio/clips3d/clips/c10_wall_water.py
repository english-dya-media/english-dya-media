"""Why do retaining walls fall over? Earth pressure, water pressure, drainage."""
from base import *
if SIDE == '3d': import kit; from kit import *
else: from ov import *
FILE = '10_retaining_wall_and_water'; SEED = 10; FLOOR = -.4
YL, YH, W, ZB, HT = -11., 10.4, 13., -6.4, 5.6; ZF = -1.05; HE, TOE = -3.5, 1.5; WX = [-1.3 - 2.3 * k for k in range(5)]
wv = lambda y: -3.0 + .2 * np.sin(np.asarray(y) * .7 + 1) + .1 * np.sin(np.asarray(y) * 1.8)
LABELS = dict(push=('Soil push', 'red'), own=('Own weight', 'navy'), heel=('Soil on the heel', 'gr'), wat=('Trapped water', 'blue'), wp=('Water push', 'blue'), slide=('Slides', 'red'), tip=('Tips', 'red'), dry=('Dry', 'a'), wet=('Wet', 'a'), two=('2×', 'big'), ttl=('Push on the wall', 'a'), gra=('Gravel', 'or'), pip=('Drain pipe', 'blue'), wee=('Weep holes', 'blue'), low=('Low water', 'gr'))


def timeline(s):
    s.shot('A', (-6, 0, 0), 32, 38, 20); s.shot('B', (0, -1.0, 1.35), 18.6, 15, 8)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (HT if y < 0 else 0, ZB)], 34, 985)
    t = s.say("This wall stood for years. | Then came one heavy rain, | and it fell.", .5); s.head('', 'Why do retaining<br>walls fall over?', 0, t + .55); s.ev(rain0=s.cut(1) - .1, fall=s.cut(2) - .35)
    s.ev(rew=t + .6); c = s.move('B', t + .6, 1.15); s.head('The load', 'Soil pushes', c - .3); t = s.say("Soil is always pushing on the wall, | and harder with depth.", c - .1); s.ev(push=s.cut(0) + .2, deep=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('The defense', 'Weight', t + .4); t = s.say("The wall fights back with its own weight, | and with the soil sitting on its heel.", t + .45); s.ev(own=s.cut(0) + .9, heel=s.cut(1) + .4); s.heads[-1][3] = t + .3
    s.head('The surprise', 'Water', t + .4); s.ev(rain=t + .35); t = s.say("Now add a rainstorm, | and nowhere for the water to go.", t + .45); s.ev(rise=s.cut(1) - .2); t = s.say("The water pushes too. | Together, they can push twice as hard.", t + .4); s.ev(wp=s.cut(0) + .1, two=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Failure', 'Slide, then tip', t + .4); t = s.say("So the wall slides, | then it tips, | and the soil follows.", t + .45); s.ev(slide=s.cut(0) + .4, tip=s.cut(1), follow=s.cut(2)); s.heads[-1][3] = t + .4
    s.ev(heal=t + .4); s.head('The cure', 'Give water a way out', t + .8); t = s.say("The cure is cheap. | Gravel behind the wall, | a drain pipe at the bottom, | and holes through the face.", t + .95); s.ev(gra=s.cut(1), pip=s.cut(2), wee=s.cut(3)); t = s.say("Now the water leaves | before it can push.", t + .4); s.ev(out=s.cut(0) - .2, low=s.cut(1)); s.heads[-1][3] = t + .3
    c = s.move('A', t + .3, 1.25); s.ev(end=c - .9); s.head('', 'Drain the water,<br>save the wall', c - .3); t = s.say("Dry soil, a wall can handle. | Trapped water brings it down.", c - .3, False); s.end = t + 1.7
    s.sound('rain', s.E['rain0'], s.E['rew'] - s.E['rain0']); s.sound('rumble', s.E['fall'] + .35, 2.2, .42, 11); s.sound('rain', s.E['rain'], s.E['heal'] - s.E['rain']); s.sound('rumble', s.E['slide'], 1.0, .20); s.sound('rumble', s.E['tip'], 1.4, .28); s.sound('water', s.E['out'], 2.4, -42)
    for k in ('push', 'own', 'heel', 'wp', 'two', 'gra', 'pip', 'wee', 'low'): s.sound('pop', s.E[k], 620, -30)


def state(t):
    """(slide, tilt in radians, slump 0..1)"""
    if t < E['rew'] + 1: k = 1 - ez(t, E['rew'], .95); f = c01((t - E['fall']) / 1.05); return .9 * ez(t, E['fall'] - .2, .7) * k, math.radians(63) * f ** 2.3 * k, (.06 * c01(f * 4) + .94 * f ** 2.1) * k
    k = 1 - ez(t, E['heal'], .8); return .55 * ez(t, E['slide'], .8) * k, math.radians(11) * ez(t, E['tip'], .9) * k, (.05 * ez(t, E['slide'], .8) + .13 * ez(t, E['tip'], .9) + .06 * ez(t, E['follow'], .8)) * k
def level(t):
    """Water level behind the wall."""
    if t < E['rew'] + 1: return -.6 + 5.4 * ez(t, E['rain0'] + .1, 1.5) * (1 - ez(t, E['rew'], .7))
    return -.6 + 5.6 * ez(t, E['rise'], 1.7) * (1 - ez(t, E['heal'], .8)) + 1.0 * ez(t, E['heal'] + .2, .8) * (1 - ez(t, E['out'] + .3, 1.2))
def soil_top(y, f): y = np.asarray(y, float); return np.minimum(HT, np.maximum(0., (mix(.02, 3.5, f) - y) / mix(.012, 1.46, f)))
def wall_pts(P, s, th): P = np.asarray(P, float); c_, s_ = math.cos(-th), math.sin(-th); a, b = P[..., 0] - TOE, P[..., 1] - ZF; return np.stack([TOE + s + a * c_ - b * s_, ZF + a * s_ + b * c_], -1)


def build():
    global sec, ys, wall, grav, peb, pipe, weep, cloud, riders, car, gst
    ys = np.unique(np.round(np.concatenate([np.arange(YL, -5, .4), np.arange(-5, 3.9, .22), np.arange(3.9, YH, .4), [0., .012, YH]]), 3)); n = len(ys); sec = Sec('ground', ys, crv(np.where(ys < .006, HT, 0.)), [C['topsoil'], C['soil'], C['soil2']], [C['grass'], C['soil2'], C['asph'], C['pav']], topm(0), W=W, amp=.07, seed=5, flat=lambda y: np.where(y < -.6, 1., 0.)); sec.set(sec.cv, dz=np.repeat(np.where(ys < .006, HT, 0.)[None], sec.nx, 0)); sec.cv[0] = np.zeros(n); sec.d.set(sec.geo())
    wall = extrude('wall', [(HE, ZF), (TOE, ZF), (TOE, ZF + .72), (.52, ZF + .72), (.42, HT + .35), (.0, HT + .35), (.0, ZF + .72), (HE, ZF + .72)], .035, -W, 'conc', .03); b = B(); b.box((-W / 2 + .03, .21, HT + .42), (W + .02, .62, .16), C['conc2']); [b.box((-3.2 * k, .47 + .03, HT / 2 - .1), (.05, .06, HT - .2), C['slate']) for k in range(1, 4)]; q = b.build('cap'); q.parent = wall
    grav = B().box((-W / 2 + .02, -.50, 0), (W, .98, 1.), C['gravel']).build('gravel'); r = np.random.default_rng(3); st_ = [rock_mesh(f'pb{k}', k + 60) for k in range(3)]; [me.materials.__setitem__(0, C['stone']) for me in st_]; peb = []
    for k in range(74): o = add('peb', st_[k % 3]); z = -.1 + (HT - .5) * (k + .5) / 74; o['s'] = r.uniform(.17, .30); o['z'] = z; o.location = (.03, r.uniform(-.88, -.12), z); o.rotation_euler = tuple(r.uniform(0, 6, 3)); peb.append(o)
    pipe = B().cyl((.10, 0, 0), (-W, 0, 0), .30, C['blue'], 26).cyl((.115, 0, 0), (0, 0, 0), .21, C['white'], 24).build('pipe'); pipe.location = (.0, -.50, .02); b = B(); [b.cyl((x, -.15, .62), (x, .66, .50), .085, C['blue'], 14) for x in [.06] + WX]; weep = b.build('weep'); cloud = cloudobj()
    house('house', 5.0, 4.2, 3.0, 'cream', 'slate').location = (-4.4, -8.6, HT - .02); riders = []
    b = B(); [b.box((x, 0, .55), (.10, .10, 1.1), C['white']) for x in np.arange(-.25, -W, -1.25)]; [b.box((-W / 2, 0, z), (W - .2, .05, .10), C['white']) for z in (.45, .85)]; o = b.build('fence'); riders.append((o, 0, -.75, 0.))
    for x, y, k, s_ in ((-2.2, -2.6, 'b', .62), (-6.4, -3.0, 'a', .70), (-10.6, -2.5, 'c', .58), (-4.4, -1.9, 's', .6), (-8.6, -1.8, 't', .7)): riders.append((plant(k, x, y, 0, s_), x, y, -.06))
    for x, y, k, s_ in ((-10.2, -9.2, 'f', .72), (-12.0, -7.4, 'a', .66), (-.9, -10.2, 's', .8)): plant(k, x, y, HT, s_)
    m = B(); [m.box((-1.4 - 2.8 * k, 7.9, .02), (1.5, .14, .03), C['line']) for k in range(5)]; m.box((-W / 2 + .02, 5.55, .04), (W, .22, .16), C['conc2']); m.build('dash'); car = toycar('car', '#e8452f'); lamp(-7.0, 5.0, 0, 1); gst = stones(30, YL + .3, YH - .3, -2.6, HT - .8, lambda y, z: z > float(wv(y)) + .4 and (z < -.4 and (y > TOE + .4 or y < HE - .4) or z > -.2 and y < -1.35 or z < ZF - .4), None, (.14, .4))


def crv(top): g = np.where(ys < -.5, .36, 0.); return [top, top - g, wv(ys), np.full(len(ys), ZB)]
def topm(f): return lambda x, y: np.where(y > 9.9, 0, np.where(y > 5.6, 2, np.where(y > .6, np.where((f > .1) & (y < 3.6), 1, 3), np.where(f < .02, 0, np.where(y < mix(-.3, -4.6, f), 0, 1)))))


def pose(t):
    s, th, f = state(t); key = (round(s, 4), round(th, 4), round(f, 4))
    if key != getattr(sec, 'key', None):
        sec.key = key; T = soil_top(ys, f); T[ys > mix(.013, 3.5, f)] = 0.; T = np.where((f < .002) & (ys < .006), HT, T); rg = .16 * f * np.sin(sec.X * 1.3 + 2 * sec.Y) * ((T > .3) & (T < HT - .2))[None]; c = crv(T); g = np.where(soil_top(ys, f) >= HT - .01, .36 * (ys < -.5), 0); sec.set([np.zeros(len(ys)), T - g, np.minimum(c[2], T), c[3]], dz=np.repeat(T[None], sec.nx, 0) + rg, topm=topm(f))
        q = Matrix.Rotation(-th, 3, 'X') @ Vector((0, -TOE, -ZF)); wall.location = (0, TOE + s + q.y, ZF + q.z); wall.rotation_euler.x = -th
        for o, x, y, z in riders: y1 = y + min(1.6, .55 * f * (4 + y)) * (y > -3.4); z1 = float(np.interp(y1, ys, T)); o.location = (x, y1, z1 + z); o.rotation_euler.x = -R(34) * f * (1 if z1 < HT - .05 else 0)
        for o, y, z in gst: vis(o, z < float(np.interp(y, ys, T)) - .3 and not (z < 0 and HE - .3 < y < TOE + s + .4 and f > .3))
    g = ez(t, E['gra'], 1.0); vis(grav, g > .01); grav.scale.z = max(.01, (HT - .30 + .33) * g); grav.location = (.012, 0, ZF + .72 + (HT - .30 + .33) * g / 2)
    for o in peb: kit.grow(o, o['s'] * c01((g * (HT + .1) - o['z'] - .1) * 3))
    kit.grow(pipe, pop(t, E['pip'], .4)); w = pop(t, E['wee'], .4); vis(weep, w > .02)
    a = pop(t, E['rain0'] - .15) * (1 - ez(t, E['rew'], .4)) if t < E['rew'] + 1 else pop(t, E['rain'] - .15) * (1 - ez(t, E['heal'], .4)) + pop(t, E['out'] - .2) * (1 - ez(t, E['end'] - .1, .4)); kit.grow(cloud, .8 * min(1.1, a)); cloud.location = (-5.2, -3.2, HT + 5.3) if t < E['rew'] + 1 or t > E['end'] else (-4.6, -2.6, HT + 4.2)
    u = t if t < E['rew'] + 1 else max(0, t - E['end']); x = -3.2 - 1.5 * u if t < E['rew'] + 1 else -11.5 + 2.2 * u; car.location = (x, 8.9 if t < E['rew'] + 1 else 6.8, .02); car.rotation_euler.z = math.pi if t < E['rew'] + 1 else 0; kit.grow(car, 1 - c01((abs(x + W / 2) - 3.7) / .7))


def overlay(p):
    t = p.t; s, th, f = state(t); zw = level(t); hook = t < E['rew'] + 1
    if zw > -.45:                                                          # water held behind the wall
        yb = float(wall_pts([[0., max(zw, 0)]], s, th)[0, 0]); yb = min(yb, mix(.02, 3.5, f) - zw * mix(.012, 1.46, f)) if f > .002 else yb; y = np.linspace(YL, max(yb, YL + 1) - .02, 34); dq = .55 * c01((t - E['out']) / 1.4) * sms(-7, -.5, y) if t > E['out'] else 0; z = np.minimum(zw - dq * 0, soil_top(y, f) - .25) if f > .002 else np.full(34, zw); p.water(y, z, c01((zw + .45) / .5), 9.5, ZF + .72, 7, .10, .04, 1.05)
    r = fade(t, E['rain0'], E['rew'] + .1, .3, .3) if hook else fade(t, E['rain'], E['heal'] + .1, .4, .3) + fade(t, E['out'], E['end'], .4, .3); q = cl(t)
    p.rain(r, (q[0] - 2.2, q[0] + 2.2, q[1] - 2.7, min(q[1] + 2.7, -.4)), q[2] - .8, lambda y: float(soil_top(y, f)), 85)
    if hook: p.dust(E['fall'] + .95, [(-1.2 * k, 3.5 + 1.2 * (k % 3), .3) for k in range(11)], 1.7, 1.5, 3, 62)
    a = fade(t, E['push'], E['heal'] + .1, .3, .3); wet = ez(t, E['wp'], .8); g = eo(t, E['push'], .7)
    if a > 0:                                                              # push of the soil, then of the water behind it
        for i, z in enumerate((4.7, 3.75, 2.8, 1.85, .9, -.05)):
            d = HT - z; e = wall_pts([[0., z]], s, th)[0]; L_ = (.24 + .33 * d) * g * (1 - .40 * wet); q = p.S([e[0] - .10 - L_, e[0] - .10], [e[1], e[1]]); p.arrow(q[0], q[1], RED, 15, a, 2.4); w_ = (.20 + .40 * max(0, zw - z)) * wet * (zw > z + .1)
            if w_ > .05: q = p.S([e[0] - .22 - L_ - w_, e[0] - .22 - L_], [e[1], e[1]]); p.arrow(q[0], q[1], BLUE, 15, a, 2.4)
        p.tag('push', p.S(-4.7, 3.4)[0], fade(t, E['push'] + .4, E['rain']), E['push'] + .4); p.tag('wp', p.S(-6.4, 2.0)[0], fade(t, E['wp'] + .3, E['slide'] + .2), E['wp'] + .3)
    a = fade(t, E['heel'], E['rain'] + .1)
    if a > 0: p.poly(p.S([HE, 0, 0, HE], [ZF + .72, ZF + .72, HT, HT]), GR, .26, GR, 6, a); q = p.S(HE / 2 - .8, [2.0, 2.0 - 1.9 * eo(t, E['heel'] + .1, .5)]); p.arrow(q[0], q[1], GR, 24, a); p.tag('heel', p.S(-6.4, 1.2)[0], a, E['heel'] + .2)
    a = fade(t, E['own'], E['rain'] + .1); q = p.S(.24, [4.6, 4.6 - 2.6 * eo(t, E['own'], .5)]); p.arrow(q[0], q[1], NAVY, 24, a); p.label('own', (.1, .3, 3.9), p.S(4.4, 4.4)[0], a, E['own'] + .1)
    p.tag('wat', p.S(-7.0, 3.9)[0], fade(t, E['rise'] + .6, E['wp'] + .2), E['rise'] + .6)
    a = fade(t, E['two'], E['slide'] + .1, .3, .25)
    if a > 0:
        x0, y0 = 716, 700; p.card(x0, y0 - 330, 330, 420, a); p.tag('ttl', (x0 + 165, y0 - 296), a); h = 92 * eo(t, E['two'] + .05, .5); k = eo(t, E['two'] + .3, .8); p.line([(x0 + 30, y0 + 40), (x0 + 300, y0 + 40)], NAVY, 5, a, None, 0); p.card(x0 + 60, y0 + 38 - h, 82, h, a, min(8, h / 2), RED, 1.); h2 = 92 * .55 * k; h3 = 92 * 1.55 * k; p.card(x0 + 188, y0 + 38 - h2, 82, h2, a * (k > .02), min(8, h2 / 2), RED, 1.); p.card(x0 + 188, y0 + 34 - h2 - h3, 82, h3, a * (k > .02), min(8, h3 / 2), BLUE, 1.); p.tag('dry', (x0 + 101, y0 + 64), a); p.tag('wet', (x0 + 229, y0 + 64), a); p.tag('two', (x0 + 229, y0 - 206), fade(t, E['two'] + .8, E['slide'] + .1), E['two'] + .8)
    a = fade(t, E['slide'], E['tip'] + .2); q = p.S([1.9, 1.9 + 1.9 * eo(t, E['slide'], .6)], [-.62, -.62]); p.arrow(q[0], q[1], RED, 24, a); p.tag('slide', p.S(3.4, .55)[0], a, E['slide'] + .1)
    a = fade(t, E['tip'], E['heal'] + .1); an = np.linspace(R_(97), R_(97 - 34 * eo(t, E['tip'], .8)), 24); p.curve(p.S(TOE + s + 7.7 * np.cos(an), ZF + 7.7 * np.sin(an)), RED, 22, a); p.tag('tip', p.S(5.5, 4.2)[0], a, E['tip'] + .2)
    p.label('gra', (.1, -.5, 3.6), p.S(-4.4, 4.3)[0], fade(t, E['gra'] + .4, E['end']), E['gra'] + .4); p.label('pip', (.2, -.5, .02), p.S(-4.6, 1.0)[0], fade(t, E['pip'] + .1, E['end']), E['pip'] + .1); p.label('wee', (WX[1], .7, .5), p.S(5.4, 2.4)[0], fade(t, E['wee'] + .1, E['end']), E['wee'] + .1)
    a = fade(t, E['out'], E['end'] + .3, .3, .3)
    if a > 0:
        for i, z in enumerate((4.6, 3.2, 1.8)): p.flow(p.S([-7.5, -4.0, -1.0, -.5, -.5], [z + .3, z - .1, z - .6, z - 1.3, .3]), 11, .32, 7.5, BLUE, a)
        for x in WX + [.06]: q = p.S([.68, 1.0, 1.2, 1.28], [.48, .38, .12, 0.], x); p.flow(q, 5, 1.0, 6.5, BLUE, a)
    p.tag('low', p.S(-7.9, -.85)[0], fade(t, E['low'], E['end']), E['low'])


R_ = math.radians
def cl(t): return (-5.2, -3.2, HT + 5.3) if t < E['rew'] + 1 or t > E['end'] else (-4.6, -2.6, HT + 4.2)
