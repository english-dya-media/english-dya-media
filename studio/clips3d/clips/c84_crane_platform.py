"""Why cranes tip over: weight moves to one foot, pressure under a small plate, foot sinks, crane leans, load swings out; stone platform and mats spread the load; hidden trenches and pipes."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '84_crane_platform'; SEED = 84; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -7.4; YF, XF = 3.1, -.75; XC = -2.9; HS, HM = .62, .26; BL = 8.6; ZA = 2.55
LABELS = dict(small=('Little load', 'gr'), much=('Most of the load', 'red'), same=('Weight in the middle', 'navy'), press=('100 tons per square meter', 'red'), sink=('The foot sinks', 'red'), lean=('The crane leans', 'red'), stone=('Thick layer of stone', 'gr'), mat=('Big mats', 'gr'), wide=('Spread out', 'gr'), tr=('Old trench', 'red'), pipe=('Old pipe', 'red'), soft=('Soft ground', ''))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.8, 1.7, 13.6), (3.2, -.7, 6.6), top=[(-3, 5, 9.8)], cy=1080)
    t = hook(s, "This crane is strong enough. | The ground below it isn't.", 'Why do cranes<br>tip over?', wait=1.6)
    t = beat(s, t, 'When it lifts', 'The weight moves', "Without a load, the weight sits in the middle. | But when the crane reaches out, | almost all of it goes to one foot.", 'B', same=(0, .3), much=(2, 0)); t = max(t, s.E['much'] + 1.6)
    t = beat(s, t, 'How much?', 'A huge pressure', "And that foot is small. | Under it, the ground can feel a hundred tons | on one square meter.", 'C', press=(1, .2))
    t = beat(s, t, 'If it gives way', 'It gets worse', "If the ground gives way, the foot sinks, | the crane leans, | and the load swings out even more.", 'B', sink=(0, .6), lean=(1, 0)); t = max(t, s.E['lean'] + 2.8)
    t = beat(s, t, 'What helps', 'Spread the load', "So you spread the load: | a thick layer of stone, | and big mats on top.", stone=(1, -.1), mat=(2, 0), wide=(2, 1.0)); t = max(t, s.E['wide'] + 1.8)
    t = beat(s, t, 'And look for', 'Hidden things', "And you look for what's hidden: | old trenches, | old pipes, old cellars.", 'C', tr=(1, 0), pipe=(2, 0)); t = max(t, s.E['pipe'] + 1.9)
    close(s, t, "Before the crane comes, | check the ground.", 'Check the ground<br>before the crane')
    pops(s, 'same much press sink lean stone mat wide tr pipe'); s.sound('rumble', 1.2, 2.4, .40, 3); s.sound('rumble', s.E['sink'], 2.8, .50, 4); s.sound('rumble', s.E['stone'], 1.0, .30, 3); s.sound('drill', s.E['much'] - .8, 1.4, .12)


def st():
    """(boom angle, load height, how much weight sits on the right foot, sinking, stone, mats)."""
    if HK(.3): u = .15 + .85 * Z(.4, 3.4); return 47., 2.6, 1., 1.0 * u, 0., 0.
    if ON('stone-.8'): return mix(47., 58., 1 - Z('end+.0', 1.0)), 3.2, .8, 0., Z('stone-.1', .8), Z('mat', .6)
    r = Z('much-1.0', 1.5); k = 1.15 * Z('sink', 1.0) + .75 * ei(NOW[0], T_('lean'), 2.4) if ON('sink') else 0.; return mix(74., 47., r), 2.6, r, k, 0., 0.
def lean(): return -math.atan2(st()[3], 2 * YF)
def tipp(a, ang):
    """Tip of the boom in the picture plane (y, z), the crane turned by a about its left foot."""
    y, z = .3 + BL * math.cos(math.radians(ang)) + YF, ZA + BL * math.sin(math.radians(ang)); return -YF + y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)


def build():
    global G, cr, bm, rp, load, stn, mats, tren, pip, ppl
    ys = grid(YL, 1.0, YH, step=.3); G = Ground(ys, W, [-.75, wave(-5.4, .12)], ['fill', 'clay', 'sand2'], ZB, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 8.6) & (x > -8.6), 1, 0)); cr = empty('cr'); P = M['yellow']; D = M['dark']; b = B()
    b.box((0, YF, 1.05), (6.6, 1.9, .5), D); b.box((3.0 - .55, YF, 1.95), (1.3, 1.95, 1.7), P); b.box((3.12, YF, 2.25), (.06, 1.6, .75), M['glass']); [b.box((2.45, YF + sg * .99, 2.25), (.8, .04, .7), M['glass']) for sg in (-1, 1)]; [b.cyl((x, YF + sg * .72, .5), (x, YF + sg * 1.05, .5), .5, C['black'], 24) for x in (-2.6, -1.4, 1.5) for sg in (-1, 1)]
    for x in (XF - XC, -2.0): b.box((x, YF, .92), (.34, 2 * YF, .26), P); [b.cyl((x, y, .06), (x, y, 1.05), .13, M['galv'], 14) for y in (0, 2 * YF)]; [b.cyl((x, y, .0), (x, y, .12), .42, C['steel'], 24) for y in (0, 2 * YF)]
    b.cyl((-.5, YF, 1.3), (-.5, YF, 1.55), .85, D, 28); b.box((-.5, YF - .3, 2.05), (1.9, 2.6, .95), P); b.box((-.5, YF - 1.75, 2.0), (2.0, .7, 1.15), D); b.box((.75, YF + .5, 2.2), (.7, 1.2, 1.3), P); b.box((.78, YF + .5, 2.35), (.74, 1.24, .7), M['glass']); b.build('crm', cr, .04)
    bm = empty('bm'); bm.parent = cr; bm.location = (-.5, YF + .3, ZA); b = B(); b.box((0, 0, BL * .20), (.62, .62, BL * .40), P); b.box((0, 0, BL * .50), (.48, .48, BL * .32), C['white']); b.box((0, 0, BL * .80), (.34, .34, BL * .40), P); b.cyl((-.24, 0, BL), (.24, 0, BL), .24, M['steel'], 18); b.build('bmm', bm, .02); rp = rod('rope', .045, M['black'], 8); load = B().box((0, 0, 0), (2.0, .5, 1.5), C['conc2']).build('load', None, .03)
    stn = slab('stn', -5.4, 5.4, 0, HS, 'gravel', .02, -7.6, 't') if False else extrude('stn', [(-6.0, 0), (6.0, 0), (5.3, HS), (-5.3, HS)], .015, -7.8, 'gravel'); mats = []
    for i, sg in enumerate((-1, 1)): b = B(); [b.box((XF - .1, sg * YF + .42 * (j - 2), HM / 2), (3.6, .39, HM), C['wood']) for j in range(5)]; mats.append(b.build(f'mt{i}', None, .02))
    tren = extrude('tren', [(YF - 1.0, -3.3), (YF + 1.0, -3.3), (YF + 1.35, 0), (YF - 1.35, 0)], .018, -.02, 'soil2'); pip = B().cyl((-.05, YF, -2.75), (.12, YF, -2.75), .46, C['white'], 32).cyl((-.05, YF, -2.75), (.125, YF, -2.75), .34, C['black'], 32).build('pip'); ppl = people(1)
    for q in ('a -10.2 -8.9 .8', 'f -10.8 7.6 .9', 's -2.4 -9.4 .7', 't -9.6 9.4 .6'): x = q.split(); plant(x[0], float(x[1]), float(x[2]), 0, float(x[3]))


def pose(t):
    ang, h, r, k, s, m = st(); a = lean(); up = HS * s + HM * m; sk = min(k, 1.25) + .55 * max(0, k - 1.25); G.cut(lambda y: -k * np.exp(-(np.abs(y - YF) / .72) ** 4) + .16 * min(1, k) * np.exp(-((np.abs(y - YF) - 1.25) / .40) ** 2), key=round(k, 3))
    cr.location = (XC, -YF, up); cr.rotation_euler.x = a; bm.rotation_euler.x = -(math.pi / 2 - math.radians(ang)); y, z = tipp(a, ang); z += up; bar(rp, (XC - .5, y, z), (XC - .5, y, h + .75 + up)); load.location = (XC - .5, y, h + up - .0); on = HK(.5) or ON('much-1.0'); grow(load, POP('much-1.0', .4) if ON('much-1.0') and not HK(.5) else 1. if on else 0.); on or bar(rp, (XC - .5, y, z), (XC - .5, y, z - 1.4)); axis_(stn, s); [(grow(o, 1.), vis(o, m > .02), setattr(o.location, 'z', HS + 2.2 * (1 - m) ** 2)) for o in mats]; hid = ON('tr-.4') and not ON('end-.0'); vis(tren, hid); vis(pip, hid and ON('pipe-.1')); put(ppl[0], -1.6, -5.6, HS * s * 0, .6, 1.15 * (0 if s > .5 else 1))


def overlay(p):
    t = p.t; ang, h, r, k, s, m = st(); X = .3; up = HS * s + HM * m; a = lean(); f = FD('same-.2', 'press-1.0') + FD('press-.6', 'sink-.5')
    if f > 0 and not HK():
        l, q = mix(1.35, .45, r), mix(1.35, 2.9, r); p.arrow(p.S(-YF, -.15, X)[0], p.S(-YF, -.15 - l, X)[0], NAVY if r < .5 else GR, 20 if r < .5 else 13, f, 2.3); p.arrow(p.S(YF, -.15, X)[0], p.S(YF, -.15 - q, X)[0], NAVY if r < .5 else RED, 20 + 14 * r, f, 2.3)
    p.tg('same', (0, -2.6), 'same', 'much-.8'); p.tg('small', (-YF, -1.5), 'much+.4', 'press-1.0'); p.tg('much', (YF, -3.68), 'much', 'press-1.0'); p.tg('press', (YF - .2, 1.9), 'press', 'sink-.6')
    g = FD('press', 'sink-.6')
    if g > 0: [p.arrow(p.S(YF + d, -.2, X)[0], p.S(YF + d * 1.2, -1.5, X)[0], RED, 13, g) for d in (-.6, .6)]
    p.tg('sink', (YF + 1.2, -2.4), 'sink+.3', 'stone-.6'); p.tg('lean', (-3.6, 7.0), 'lean+.2', 'stone-.6')
    g = FD('lean+.3', 'stone-.6') + (FD(1.4, 'rew') if HK() else 0.)
    if g > 0: y, z = tipp(a, ang); q = p.px([(XC, -YF + 3.2 + 1.2 * math.cos(v), 6.0 + 3.4 * math.sin(v)) for v in np.linspace(1.9, .55, 20)]); p.curve(q, RED, 20, g)
    p.tg('stone', (-3.9, -2.15), 'stone+.3', 'tr-.6'); p.lab('mat', (.2, YF - .6, HS + .2), (YF + 1.6, 2.6), 'mat+.4', 'tr-.6'); g = FD('wide', 'tr-.6')
    if g > 0:
        for sg in (-1, 1): y0 = sg * YF; p.poly(p.S([y0 - 1.0, y0 + 1.0, y0 + 2.4, y0 - 2.4], [HS, HS, -2.0, -2.0], .06), GR, .26, None, 0, g); [p.arrow(p.S(y0 + d, HS - .1, X)[0], p.S(y0 + d * 1.9, -1.5, X)[0], GR, 11, g) for d in (-.85, 0, .85)]
    p.tg('wide', (YF, -2.75), 'wide+.2', 'tr-.6'); p.lab('tr', (.1, YF - .9, -1.2), (YF - 2.0, 1.9), 'tr', 'end-.1'); p.lab('pipe', (.2, YF + .2, -2.7), (YF + 2.0, -1.7), 'pipe', 'end-.1')
