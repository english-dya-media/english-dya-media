"""What turns rain into a wall of mud? Debris flow: entrainment, boulder front, fan, slit dam, warning."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *; C['mud'] = flat('c_mud', '#8a694c', .42, .16, .9)
else: from ov import *
FILE = '27_debris_flow'; SEED = 27; FLOOR = -.3; TITLE_FRONT = True; TOPFADE = (300, 380)
YL, YH, W, ZB, YD = -11.8, 11.8, 13., -4.4, -2.6; WF = 10.4
PY = [-13, -11.8, -9.0, -6.0, -3.0, -.8, 1.6, 5.0, 12.]; PZ = [9.0, 8.4, 6.5, 4.4, 2.7, 1.8, 1.15, .55, .05]
from scipy.interpolate import PchipInterpolator as PC
_b = PC(PY, PZ); bed = lambda y: _b(np.clip(y, -13, 12))
amp_ = lambda y: 1 - sms(-3.4, 2.6, y)
LABELS = dict(loose=('Loose soil and stones', 'or'), rain=('Heavy rain', 'blue'), wet=('Like wet concrete', 'red'), grow=('It grows', 'red'), wall=('Boulders in front', 'navy'), fan=('It spreads here', 'red'), dam=('Slotted dam', 'gr'), thru=('Water gets through', 'blue'), sen=('Sensor', 'blue'), alarm=('Alarm', 'red'))


def timeline(s):
    s.shot('A', (-6, 0, 1), 32, 32, 21); s.shot('B', (0, -.3, 4.1), 23.0, 14, 13); s.shot('C', (-2.2, -2.2, 3.4), 17.5, 38, 17)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (10.5 if y < 0 else 0, ZB)], 34, 1010)
    t = s.say("An hour ago, | this was a small mountain stream.", .5); s.ev(a0=.45); t = max(t, 3.9); s.head('', 'What turns rain<br>into a wall of mud?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('The supply', 'Years of loose soil', c - .3); t = s.say("Its channel is full of loose soil and stones, | collected over many years.", c - .1); s.ev(loose=s.cut(0) + .4); s.heads[-1][3] = t + .3
    s.head('The trigger', 'A burst of rain', t + .4); t = s.say("Then comes a burst of heavy rain. | Water and soil mix into something like wet concrete, | and race downhill.", t + .45); s.ev(rain=s.cut(0), go=s.cut(1) + .5, wet=s.cut(1) + .7); s.heads[-1][3] = t + .3
    s.head('On the way', 'It gets bigger', t + .4); t = s.say("It picks up everything on its way, | and grows.", t + .4); s.ev(grow=s.cut(0) + .2); t = s.say("The biggest boulders gather at the front, | like a moving wall.", t + .4); s.ev(wall=s.cut(0) + .2); s.heads[-1][3] = t + .3
    s.head('Where it stops', 'Where people live', t + .4); t = s.say("Where the valley opens, it slows down and spreads. | That is exactly where people like to build.", t + .4); s.ev(fan=s.cut(0) - .1, people=s.cut(1)); s.heads[-1][3] = t + .4
    s.ev(clean=t + .3); c = s.move('C', t + .4, 1.2); s.head('The defense', 'Stop the boulders', c - .3); t = s.say("Slotted dams catch the boulders, | and let the water through.", c - .1); s.ev(dam=s.cut(0) - .3, c0=s.cut(0) + .1); s.ev(hit=s.E['c0'] + 1.9); t = max(t, s.E['hit'] + .9); s.heads[-1][3] = t + .3
    s.head('The warning', 'A few minutes', t + .4); t = s.say("And sensors upstream | buy people a few minutes.", t + .45); s.ev(sen=s.cut(0), alarm=s.cut(1)); s.heads[-1][3] = t + .4
    c = s.move('A', t + .4, 1.2); s.ev(end=c - .9); s.head('', 'Look up<br>the valley', c - .3); t = s.say("If you live at the mouth of a valley, | look up.", c - .25, False); s.end = t + 1.8
    s.sound('rain', .3, 4.6); s.sound('rumble', s.E['a0'], 3.4, .40, 4); s.sound('rain', s.E['rain'], 6.5); s.sound('rumble', s.E['go'], 3.2, .30, 3); s.sound('rumble', s.E['wall'], 3.0, .32, 4); s.sound('rumble', s.E['c0'], 2.0, .30); s.sound('rumble', s.E['hit'], 1.2, .42, 8); s.sound('water', s.E['hit'], 3.0, -42)
    for k in ('loose', 'dam', 'sen', 'alarm'): s.sound('pop', s.E[k], 620, -30)


def flow(t):
    """(front position, size, spread over the fan, held by the dam, visible)."""
    if t < E['rew'] + .8: u = c01((t - E['a0']) / 3.1); return mix(-12.4, 7.6, u ** 1.25 * .85 + .15 * ez(u, 0, 1)), .55 + .75 * u, ez(t, E['a0'] + 1.9, 1.5), 0., 1 - ez(t, E['rew'], .6)
    if t < E['clean'] + .8:
        a, b, c = E['go'], E['wall'], E['fan']; F = -12.4 + 5.2 * c01((t - a) / (b - a)) ** .72 + 3.7 * c01((t - b) / (c - b)) + (8.0) * (1 - (1 - c01((t - c) / 2.4)) ** 2.2); return F, .45 + .95 * c01((t - a) / (c - a)), ez(t, c + .3, 2.0), 0., 1 - ez(t, E['clean'], .6)
    F = -12.4 + (YD + 12.35) * c01((t - E['c0']) / 1.9) ** 1.15; return F, .9 + .35 * c01((t - E['c0']) / 1.9), 0., ez(t, E['hit'] - .15, 1.1), float(t > E['c0'])
def thick(y, t):
    """Depth of the moving mass along the channel."""
    F, g, sp, hd, v = flow(t); d = F - np.asarray(y, float); q = np.sqrt(np.clip(d / .7, 0, 1)); h = g * (1.15 * np.exp(-((d - 1.0) / 1.5) ** 2) + .62 * np.exp(-np.maximum(d, 0) / 8.5)) * q * (1 - .42 * sp * sms(-2, 2, y)); h = h * v * np.clip((np.asarray(y) - YL + .2) / .4, 0, 1)
    if hd > 0: lev = float(bed(YD)) + 2.35; h = mix(h, np.where(np.asarray(y) < YD + .02, np.maximum(.30, np.minimum(3.0, lev - bed(y))) * (d > 0), 0), hd)
    return h


def build():
    global sec, ys, fl, G, MX, rocks, dam, houses, cloud, sens, siren, stream, gst, loose, jets
    ys = np.linspace(YL, YH, 96); mt = [C['gravel'], C['soil'], C['rock']]; sec = Sec('ground', ys, crv(), mt, [C['grass'], C['gravel'], C['rock'], C['asph']], None, W=W, amp=0., seed=5, step=.5); X, Y = sec.X, sec.Y; sx = -X; G = bed(ys)[None] + amp_(Y) * 3.9 * sms(1.7, 7.4, sx) * (1 + .22 * fbm(X * .5, Y * .5, 3, 4)) + .9 * fbm(X * .45 + 7, Y * .45, 3, 9) * np.clip((sx - 2.4) / 2, 0, 1) * amp_(Y)
    yc, xc = sec.yc, -sec.xc; road = (np.abs(yc - 10.4) < .9); m = np.where(road, 3, np.where((xc < 1.9 + .3 * np.sin(yc * 2)) & (yc < 1.0), 1, np.where((amp_(yc) > .5) & (fbm(yc * .8, xc * .8, 2, 6) > .30), 2, 0))); c = crv(); c[0] = np.zeros(len(ys)); sec.set(c, dz=G, topm=lambda x, y: m)
    fl = Sec('flow', ys, [0 * ys + 1, 0 * ys], [C['mud']], [C['mud']], None, W=WF, amp=0., seed=5, x0=.02, step=.5); MX = fl.X; rocks = pebbles(30, ((-2.0, .12), (0, 0), (0, 0)), (.55, 1.15), 7, 'stone'); r = np.random.default_rng(3); [o.__setitem__('d', float(r.uniform(.15, 2.3) if i < 22 else r.uniform(2.5, 6))) for i, o in enumerate(rocks)]
    b = B(); [b.prism([(-.45, -1.4), (.75, -1.4), (.75, .2), (.35, 3.0), (-.45, 3.0)], x, x + .62, C['conc']) for x in (-.03, 1.13, 2.29)]; b.prism([(-.45, -1.4), (.75, -1.4), (.75, .2), (.35, 3.6), (-.45, 3.6)], 3.45, 6.2, C['conc2'])
    j = B(); [j.prism([(-.3, -.2), (2.0, -.95), (2.0, -.70), (1.2, -.22), (.6, .55), (-.3, .95)], x + .62, x + .62 + .54, C['water']) for x in (-.03, 1.13)]; jets = j.build('jets'); jets.rotation_euler.z = math.pi / 2
    dam = b.build('dam'); dam.rotation_euler.z = math.pi / 2
    houses = []
    for n, (x, y, sx_, w, rf) in enumerate(((-2.7, 5.4, 1., 'cream', 'roof'), (-7.0, 7.2, 1., 'sage', 'slate'), (-10.4, 5.0, .9, 'cream', 'roof'), (-10.8, 8.2, .8, 'terra', 'slate'))): o = house(f'h{n}', 4.0 * sx_, 3.3 * sx_, 2.5 * sx_, w, rf); o.location = (x, y, float(bed(y)) - .05); houses.append(o)
    cloud = [cloudobj() for _ in range(2)]; [setattr(o, 'scale', (.75,) * 3) for o in cloud]; b = B(); b.cyl((0, 0, 0), (0, 0, 2.0), .07, C['rail'], 10); b.box((0, 0, 2.05), (.5, .5, .5), C['blue']); b.box((0, 0, 2.45), (.8, .6, .06), C['navy']); sens = b.build('sens'); b = B(); b.cyl((0, 0, 0), (0, 0, 3.0), .08, C['rail'], 10); [b.cyl((0, s_ * .1, 3.1), (0, s_ * .55, 3.1), .10, C['red'], 14, .26) for s_ in (-1, 1)]; siren = b.build('siren')
    for x, y, k, s_ in ((-6.4, -9.8, 'f', .66), (-8.8, -7.2, 'f', .8), (-5.6, -6.0, 'f', .56), (-10.8, -10.2, 'f', .7), (-10.6, -4.2, 'f', .74), (-7.6, -3.4, 'f', .56), (-11.6, -1.2, 'a', .66), (-4.6, 1.8, 's', .9), (-5.2, 9.2, 'a', .5), (-.9, 8.6, 't', .8), (-12.2, 2.2, 'c', .6)): plant(k, x, y, sec.z(x, y), s_)
    stream = Dyn('stream', np.concatenate([np.stack([np.full(60, x), np.linspace(YL + .02, YH - .02, 60), bed(np.linspace(YL + .02, YH - .02, 60)) + .035], -1) for x in (.012, -.75)]), [(i, i + 1, 60 + i + 1, 60 + i) for i in range(59)], [C['water']]); gst = stones(40, YL + .3, YH - .3, ZB + .4, 7.6, lambda y, z: z < float(bed(y)) - 1.6, None, (.14, .42), .9)


def crv(): T = bed(ys); return [T, T - .95 * (1 - .75 * sms(-2, 3, ys)), T - 2.2, np.full(len(ys), ZB)]


def pose(t):
    F, g, sp, hd, v = flow(t); on = v > .02 and F > YL + .2; vis(fl.o, on); k = (round(F, 3), round(g, 3), round(sp, 3), round(hd, 3), round(v, 3))
    if on and k != getattr(fl, 'key', None):
        fl.key = k; h = thick(ys, t); sx = -MX; w = 1.75 + .45 * g + sp * np.clip(ys[None] + .6, 0, 8) * .92; mk = np.clip((w - sx) / .9, 0, 1) ** .6; T = np.stack([np.interp(-MX[:, 0], -sec.xs, G[:, j]) for j in range(len(ys))], 1); top = T + h[None] * mk * (1 + .10 * fbm(MX * 1.6, ys[None] * 1.6 - F * 1.4, 2, 5)) - .12 * (1 - mk) - .06 * (h[None] < .02); fl.set([np.zeros(len(ys)), bed(ys) - .03], dz=top)
    for i, o in enumerate(rocks):
        d = o['d'] * (1 - .35 * hd); y = F - d - hd * .55; hh = float(thick(np.array([y]), t)[0]); x = o.location.x; z = float(bed(y)) + hh * (.72 + .22 * math.sin(i * 2.1)) - .05; o.location = (x if sp < .01 else x, y, z); o.rotation_euler = (-(F + i) * 1.1 * (1 - hd), i * 1.3, i * .7); kit.grow(o, o['s'] * (.55 + .45 * min(1, g)) * v * c01((y - YL - .5) / .5) * (1 if on else 0) * (1 - .75 * c01((d - 2.4) / .3) * 0))
    q = 0. if t < E['clean'] else pop(t, E['dam'], .5); vis(dam, q > .02); dam.location = (.0, YD, float(bed(YD)) - 0.0); dam.scale = (1, 1, max(q, .02)); vis(stream.o, True); u = ez(t, E['hit'] + .1, .7) if t > E['clean'] else 0.; vis(jets, u > .02); jets.location = dam.location; jets.scale = (1, 1, 1); jets.location.z -= .9 * (1 - u)
    push = c01((F - 4.2) / 1.5) * sp * v
    o = houses[0]; o.rotation_euler = (.07 * push, 0, 0); o.location.y = 5.4 + .5 * push
    for i, o in enumerate(cloud): rn = 1 - ez(t, E['rew'], .5) if t < E['rew'] + 1 else ez(t, E['rain'] - .3, .5) * (1 - ez(t, E['clean'], .5)); kit.grow(o, .62 * rn); o.location = (-4.6 - 2.6 * i, -8.6 + 3.6 * i, 11.6 + .5 * i)
    kit.grow(sens, pop(t, E['sen'], .4)); sens.location = (-2.5, -8.2, sec.z(-2.5, -8.2)); kit.grow(siren, pop(t, E['alarm'] - .1, .4)); siren.location = (-1.0, 3.4, float(bed(3.4)))


def overlay(p):
    t = p.t; F, g, sp, hd, v = flow(t); r1 = fade(t, .1, E['rew'] + .2, .4, .5); r2 = fade(t, E['rain'], E['clean'], .5, .5); [p.rain(a, (-9, .2, YL, -1.5), 11.4, lambda y: float(bed(y)), 80, 3) for a in (r1, r2)]
    f = fade(t, E['loose'], E['go'] + .3, .4, .4); y = np.linspace(YL, -.2, 40); f > 0 and p.poly(np.vstack([p.S(y, bed(y)), p.S(y[::-1], (bed(y) - .95 * (1 - .75 * sms(-2, 3, y)))[::-1])]), OR, .55, OR, 5, f); p.lab('loose', (.1, -5.6, float(bed(-5.6)) - .45), (3.6, 7.4), E['loose'] + .1, E['rain'] + .2); p.tg('rain', (.6, 9.2), E['rain'] + .2, E['wet'])
    p.lab('wet', (.1, min(F - .8, -8.4), float(bed(min(F - .8, -8.4))) + .5), (.8, 8.6), max(E['wet'], E['go'] + .9), E['grow'])
    f = fade(t, E['grow'], E['wall'] + .1, .3, .3); [p.arrow(*p.S([yy, yy + .35], [float(bed(yy)) - 1.0, float(bed(yy)) + .15]), OR, 14, f * (yy < F)) for yy in np.arange(-11, F - .6, 1.1)]; p.lab('grow', (.1, F - 1.2, float(bed(F - 1.2)) + .9), (F + 4.2, 8.2), E['grow'] + .1, E['wall'])
    p.lab('wall', (.2, F - .7, float(bed(F - .7)) + .9), (F + 4.6, 7.2), E['wall'], E['fan'] + .2); p.tg('fan', (6.6, 5.4), E['fan'] + .9, E['clean'] + .1)
    if v > .3 and hd < .5 and F > YL + 1: a = .55 * v; [p.dust(t - .25 - .12 * k, [(.1 - .5 * j, F + .1 - .3 * k, float(bed(F)) + .4) for j in range(3)], .9, .8, int(t * 30) % 7 * 0 + k, 40, (.72, .60, .48)) for k in range(2)]
    p.dust(E['hit'] - .05, [(.1 - .45 * j, YD - .3, float(bed(YD)) + 1.6 + .3 * (j % 3)) for j in range(8)], 1.4, 1.6, 5, 60, (.72, .60, .48))
    p.lab('dam', (-2.4, YD + .1, float(bed(YD)) + 2.9), (.6, 8.0), E['dam'] + .3, E['end']); f = fade(t, E['hit'] + .3, E['end'] + .3, .4, .4); y = np.linspace(YD + .8, YH, 40); [p.stream(p.S(y, bed(y) + .16 + .05 * i, .1), 6, .34, 44, 6, (.25, .62, .93), f, .4 * i) for i in range(2)]; p.lab('thru', (.1, 1.2, float(bed(1.2)) + .1), (1.8, -1.6), E['hit'] + .5, E['end'])
    f = fade(t, E['sen'] + .1, E['end'] + .4); z0 = 2.1; P = (-2.5, -8.2, sz_ + 2.05); p.waves(P, f, BLUE, 80); p.tag('sen', p.px([(P[0], P[1] + .3, P[2] + 1.6)])[0], f, E['sen'] + .1); f = fade(t, E['alarm'], E['end'] + .4); P = (-1.0, 3.4, float(bed(3.4)) + 3.1); p.waves(P, f, RED, 90, 1.6, 3); p.tag('alarm', p.px([(P[0], P[1] + .2, P[2] + 1.5)])[0], f, E['alarm'] + .1)
sz_ = float(bed(-8.2)) + 3.9 * float(sms(1.7, 7.4, 2.5))
