"""Can air squeeze clay? Vacuum consolidation: drains, airtight sheet, pumps, the atmosphere as preload."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '46_vacuum_consolidation'; SEED = 46; FLOOR = -.6; TITLE_FRONT = True
YL, YH, W, ZB, ZC, HW, SM = -11., 11., 12.6, -10.2, -7.7, 7.6, 1.55; DR = np.arange(-6.6, 6.7, 1.2)
LABELS = dict(clay=('Soft, wet clay', ''), drain=('Drains', 'navy'), sheet=('Airtight sheet', 'navy'), tr=('Buried edge', 'navy'), pump=('Pump', 'navy'), low=('Low pressure', 'or'), air=('Air: 8 t on every m²', 'blue'), water=('Water leaves', 'blue'), down=('Sinks evenly', 'gr'), firm=('Firm ground', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.2, 20.4), (5.5, -2.0, 12.6), cy=1010)
    t = hook(s, "No heavy load, no trucks full of soil. | Just a plastic sheet, and a pump. | And the ground sinks by a meter.", 'Can thin air<br>squeeze the ground?')
    t = beat(s, t, 'The problem', 'Soft, wet clay', "Soft clay is full of water. | Build on it now, | and it keeps sinking for years.", 'B', clay=(0, .1), hs=(1, -.3), sag=(2, -.2)); t = max(t, s.E['sag'] + 1.6)
    t = beat(s, t, 'Step 1', 'A way out', "First, long thin drains go in, | so the water has a way out.", drain=(0, .2))
    t = beat(s, t, 'Step 2', 'Close the lid', "Then a sheet covers everything, | and its edges are buried deep. | Now it's airtight.", sheet=(0, .1), edge=(1, 0))
    t = beat(s, t, 'Step 3', 'Pump it out', "Pumps suck out air and water. | Under the sheet, the pressure drops.", 'C', pump=(0, 0), low=(1, .2))
    t = beat(s, t, 'The trick', 'The sky pushes', "But the air above still pushes down, | like eight tonnes on every square meter.", 'B', air=(0, .3), eight=(1, 0))
    t = beat(s, t, 'So', 'The clay gives up water', "It squeezes the clay. | The water runs to the drains, | and the ground sinks, slowly and evenly.", sq=(0, -.2), water=(1, 0), even=(2, 0)); s.ev(sunk=max(s.E['sq'] + 5.2, t)); t = s.E['sunk']
    t = beat(s, t, 'Months later', 'Ready to build', "After a few months, the pumps stop. | The clay is firm, | and building can begin.", off=(0, .4), firm=(1, 0), house=(2, 0))
    close(s, t, "The weight was there all along. | It was the air above us.", 'Air is<br>heavy')
    pops(s, 'clay drain sheet pump air firm house'); s.sound('drill', s.E['pump'], 3.0, -44); s.sound('water', s.E['water'], 3.4, -42); s.sound('rumble', s.E['sag'], 1.4, .2)


def gone(): return HK() or ON('off')
def sink(): return SM * ((1 - Z('rew', .9)) if HK() else ez(NOW[0], T_('sq'), T_('sunk') - T_('sq')))
def dish(y): return 1 - sms(6.3, 8.9, np.abs(np.asarray(y, float)))
def sagh(): return 0 if HK() else .9 * Z('sag', 1.5) * (1 - Z('drain-.5', .5))
def seal(): return 1. - Z('rew', .6) if HK() else Z('sheet', 1.3) * (1 - Z('off+.6', .7))


def build():
    global G, dr, sand, sheet, edges, pumps, pipes, hs, hs2, ed
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(ZC, .12)], ['clay', 'sand'], ZB, tops=['grass', 'sand'], topm=lambda x, y: np.where(np.abs(y) < 7.9, 1, 0)); y = np.linspace(-7.9, 7.9, 60); sand = Soft(layer('sand', y, 0 * y - .05, 0 * y + .30, 'sand', .02, -W + .02)); b = B()
    y = np.linspace(-HW - .5, HW + .5, 70); z = np.where(np.abs(y) > HW, .10, .36); sheet = Soft(layer('sheet', y, z - .03, z + .05, 'navy', .05, -W + .01, 'navy')); edges = [slab(f'ed{i}', s_ * (HW + .42) - .30, s_ * (HW + .42) + .30, -1.5, .10, 'clay2', .045, -W + .01, 'c') for i, s_ in enumerate((-1, 1))]; ed = [slab(f'es{i}', s_ * (HW + .30) - .05, s_ * (HW + .30) + .05, -1.45, .32, 'navy', .06, -W + .01, 'ct') for i, s_ in enumerate((-1, 1))]
    dr = [pilerow(f'dr{i}', q, .085, ZC + .4, .25, W, 1.5, 'white', 0, 8) for i, q in enumerate(DR)]; pumps = []
    for i, (x, q) in enumerate(((-1.4, 9.6), (-7.6, 9.6))): b = B(); b.box((0, 0, .75), (1.7, 1.3, 1.3), C['blue']); b.box((0, 0, 1.46), (1.8, 1.4, .12), C['navy']); b.cyl((-.4, 0, 1.5), (-.4, 0, 2.1), .13, C['slate'], 12); o = b.build('pump', None, .04); o.location = (x, q, 0); pumps.append(o)
    pipes = [tube(f'pp{i}', rug([(x, 9.0, .6), (x, 8.0, .75), (x, 6.6, .62), (x, 5.8, .42), (x, 5.6, .10)], 24), .11, 'rail', 12) for i, x in enumerate((-1.4, -7.6))]; hs = house('hs', 5.4, 5.6, 2.9, 'cream', 'roof'); hs2 = tower('t2', 6.4, 8.2, 5.4, 'sky', 3, 4, 3, 'slate'); G.plants('a -11.4 -10.0 .6, s -7.4 -9.9 .7, f -10.8 10.2 .5, t -4.6 -10.2 .6'); G.stones(20, lambda y, z: z > ZC - .3, (.14, .38))


def pose(t):
    s, a = sink(), sagh(); f = lambda y: s * dish(y) + a * np.exp(-(y / 3.6) ** 4); G.cut(sink=f if s + a > .003 else 0.); k = 1 if HK() and False else (1 - Z('rew', .5)) if HK() else Z('drain-.4', .5); vis(sand.o, k > .02); sand.o.scale = (1, max(k, .02), 1); sand.bend(lambda y: -s * dish(y))
    e = seal(); vis(sheet.o, e > .02); sheet.o.scale = (1, max(e, .02), 1); sheet.bend(lambda y: -s * dish(y) - .04 * (0 if HK() else Z('pump', 1.)) * np.abs(np.sin(y * 5.2)) * dish(y))
    for i in (0, 1): g = (1 - Z('rew', .5)) if HK() else Z('edge', .6); vis(edges[i], g > .02); edges[i].scale = (1, 1, max(g, .02)); axis_(ed[i], g)
    for i, o in enumerate(dr): g = (1 - Z('rew', .6)) if HK() else Z(f'drain+{.12 * i:.2f}', .7); q = DR[i]; axis_(o, g * (1 - .10 * (s / SM) * float(dish(q)))); o.location.z = .25 - s * float(dish(q))
    for i, o in enumerate(pumps): g = (1 - Z('rew', .5)) if HK() else POP(f'pump-{.3 - .1 * i:.1f}', .5) * (1 - Z('off+.5', .4)); grow(o, g); o.location.z = .012 * math.sin(t * 60) * (0 if gone() else 1); vis(pipes[i], g > .5); pipes[i].location.z = -s * .35
    g = 0 if HK() else POP('hs', .5) * (1 - Z('drain-.6', .3)); grow(hs, g); hs.location = (-3.4, .2, .02 - a); g = 0 if HK() else POP('house', .6); grow(hs2, g); hs2.location = (-4.4, 0, .30 - s)


def overlay(p):
    t = p.t; s = sink(); z = lambda y: -s * dish(y); p.tg('clay', (-6.8, -3.4), 'clay', 'drain'); r = np.random.default_rng(3); f = FD('clay', 'drain-.2', .5, .4)
    for k in range(64): y, q = r.uniform(YL + .4, YH - .4), r.uniform(ZC + .4, -.7); p.dot(p.S(y, q + .05 * math.sin(t * 2 + k))[0], 6, BLUE, f * .9, 2)
    f = FD('sag+.2', 'drain-.5'); [p.arrow(*p.S([y, y], [-1.4 - sagh(), -2.8 - sagh()]), RED, 18, f) for y in (-2, 2)]
    p.lab('drain', (.1, float(DR[3]), -4.6), (-5.6, -9.0), 'drain+.8', 'sheet+.1'); p.lab('sheet', (.1, -1.6, .42), (-3.8, 3.4), 'sheet+.4', 'pump-.4'); p.lab('tr', (.1, HW + .45, -.9), (6.4, -3.0), 'edge+.4', 'pump-.3'); p.lab('pump', (-1.4, 9.6, 1.5), (7.2, 3.3), 'pump+.3', 'air-.5'); p.tg('low', (3.4, -1.4), 'low', 'sq+.4')
    f = FD('low', 'sq+.6', .5, .4); f > 0 and p.poly(p.S([-HW, HW, HW, -HW], [.28, .28, -.15, -.15], .12), OR, .5, None, 5, f)
    for i, y in enumerate(np.linspace(-6.6, 6.6, 8)): g = .22 * math.sin(t * 3 + i); p.ar((y, 3.3 + g + float(z(y))), (y, .75 + g * .4 + float(z(y))), 'air', 'off+.1', BLUE, 22)
    p.tg('air', (0, 4.4), 'eight-.1', 'off+.1'); f = FD('water', 'off+.2', .5, .4)
    if f > 0:
        for i, q in enumerate(DR):
            h = float(z(q)); p.flow(p.S([q, q], [ZC + 1.0, .1 + h], .14), 7, .34, 7, BLUE, f, True, .37 * i)
            for j, zz in enumerate((-2.4, -4.2, -6.0)): sg = 1 if (i + j) % 2 else -1; p.flow(p.S([q + sg * .56, q + sg * .06], [zz + h * .7, zz + h * .7], .14), 2, .5, 5.5, BLUE, f, True, .3 * j)
        p.flow(p.S([-6, 5.6, 6.6, 8.0, 9.2], [.1 - s, .1 - s, .55 - s * .35, .75 - s * .35, .6], .3), 12, .16, 7, BLUE, f)
    p.tg('water', (-4.6, -8.9), 'water+.1', 'off+.1'); p.ar((-9.6, .4), (-9.6, .4 - 1.9), 'even+.1', 'off+.2', GR, 20); y = np.linspace(-8.6, 8.6, 30); p.line(p.S(y, 0 * y + .02), WH, 5, FD('even', 'house+.4', .4), (16, 13), 0); p.tg('down', (-8.2, 1.5), 'even+.3', 'firm'); p.tg('firm', (0, -5.2), 'firm', 'end+.2')
