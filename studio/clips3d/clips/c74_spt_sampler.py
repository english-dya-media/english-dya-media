"""Standard penetration test: drill a hole, lower a split tube, 63.5 kg fall 76 cm, first 15 cm do not count, blows for the next 30 cm, loose 5, dense 40, open the tube."""
from base import *
if SIDE == '3d':
    import kit3; from kit3 import *
    C['pit'] = flat('c_pit', '#4a5264', .9)
else: from ov import *
FILE = '74_spt_sampler'; SEED = 74; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.4; H1, H2, U = 3.0, 6.7, .75; ZL = -5.6; LT = 3.0; NB = 40; DB = .10
LABELS = dict(tube=('Steel tube', 'navy'), kg=('63.5 kg', 'navy'), cm=('76 cm', 'or'), no=("Doesn't count", 'red'), yes=('Count these', 'gr'), a15=('15 cm', 'red'), b15=('15 cm', 'gr'), c15=('15 cm', 'gr'), loose=('Loose sand', ''), dense=('Dense sand', ''), sand=('Sand', 'or'), clay=('A thin layer of clay', 'navy'), **{f'k{i}': (f'{i} blow' + 's' * (i > 1), 'navy') for i in range(1, NB + 1)})


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 2.6, 9.6), (.3, -4.2, 8.2), top=[(-1, 0, 7.6)], cy=1090); s.shot('D', (0, 0, -1.4), 17.4, 31, 17)
    t = hook(s, "A hammer drops on a steel rod, | again and again, | and someone counts. | Why?", 'Why do we count<br>hammer blows?')
    t = beat(s, t, 'The tool', 'A tube in a hole', "First, you drill a hole. | Then a thick steel tube | goes down to the bottom.", drill=(0, 0), tube=(1, 0)); t = max(t, s.E['tube'] + 1.9)
    t = beat(s, t, 'The hammer', 'Always the same', "The hammer weighs sixty-three and a half kilos, | and it always falls seventy-six centimeters.", 'B', ham=(0, .3), fall=(1, .2)); t = max(t, s.E['fall'] + 2.6)
    t = beat(s, t, 'The start', "Doesn't count", "The first fifteen centimeters don't count. | The drilling has disturbed the ground there.", 'C', first=(0, .2)); t = max(t, s.E['first'] + 2.6)
    t = beat(s, t, 'Then', 'Count', "Then you count the blows | for the next thirty.", nxt=(0, .1))
    t = beat(s, t, 'Loose sand', 'Five blows', "In loose sand, | five blows are enough.", 'D', loose=(0, .2)); t = max(t, s.E['loose'] + .62 * 5 + 1.0)
    t = beat(s, t, 'Dense sand', 'Forty blows', "In dense sand, | it can take forty.", deep=(0, -.3)); s.ev(dense=s.E['deep'] + 1.5); t = max(t, s.E['dense'] + NB * DB + 1.1)
    t = beat(s, t, 'And', 'You get a sample', "Then the tube comes up. | You open it, | and see what the ground is made of.", up=(0, -.1), opn=(1, 0), see=(2, .1)); t = max(t, s.E['see'] + 2.2)
    close(s, t, "It's simple, and it's rough. | But no other ground test | is used more often.", 'Simple, rough,<br>used everywhere')
    [s.sound('rumble', .30 + .8 * i + .42, .5, .34, 4) for i in range(4)]; s.sound('drill', s.E['drill'], 1.4, .22); s.sound('rumble', s.E['fall'] + 1.55, .7, .44, 6)
    [s.sound('rumble', s.E['first'] + .8 * i + .40, .5, .36, 4) for i in range(2)]; [s.sound('rumble', s.E['loose'] + .62 * (i + 1), .5, .36, 4) for i in range(5)]; [s.sound('rumble', s.E['dense'] + DB * i, .25, .22, 1) for i in range(0, NB, 2)]; pops(s, 'tube kg_ nxt opn see'.replace(' kg_', '') + ' no_'.replace(' no_', ''))


def st():
    """(hole depth, tip depth, hammer height 0..1, blow number)."""
    t = NOW[0]
    if HK(-.05): u = (t - .30) / .8; i = max(0, min(int(math.floor(u)), 6)); f = u - math.floor(u); r = math.sin(math.pi / 2 * c01(f / .30)) if f < .36 else 1 - c01((f - .36) / .16) ** 2; return H1, H1 + .2 + .28 * (i + ez(f, .52, .08)), r if u > 0 else 0, 0
    if not ON('tube'): return H1 * Z('drill+.1', 1.4), -2.4, 0, 0
    if not ON('fall'): return H1, mix(-2.4, H1, Z('tube', 1.3)), 0, 0
    if not ON('first-.4'): r = Z('fall+.1', .9) * (1 - ei(t, T_('fall+1.25'), .30)); return H1, H1 + .25 * Z('fall+1.55', .10), r, 0
    if not ON('loose'): u = (t - T_('first')) / .8; i = max(0, min(int(math.floor(u)), 2)); f = u - math.floor(u) if u < 2 else 0; r = math.sin(math.pi / 2 * c01(f / .30)) if f < .36 else 1 - c01((f - .36) / .16) ** 2; return H1, H1 + .25 * (1 + i + (ez(f, .52, .08) if u > 0 else 0)), r if 0 < u < 2 else 0, 0
    if not ON('deep'): u = (t - T_('loose')) / .62; i = min(int(math.floor(u)), 5); f = u - i if i < 5 else 0; r = math.sin(math.pi / 2 * c01(f / .5)) if f < .62 else 1 - c01((f - .62) / .38) ** 2; g = (1 - ez(f, .0, .1)) if 0 < i else 0; return H1, H1 + U + .3 * (i - g), r if i < 5 else 0, i
    if not ON('dense'): k = Z('deep', .55); return mix(H1, H2, Z('deep+.45', .45)), mix(mix(H1 + 3 * U, H1 - .6, k), H2 + U, Z('deep+.75', .6)), 0, 0
    if not ON('up'): u = (t - T_('dense')) / DB; i = min(int(u) + 1, NB); f = (u % 1) if u < NB else 0; return H2, H2 + U + 2 * U * min(1, u / NB), abs(math.sin(math.pi * f)) * .8 if u < NB else 0, i
    return H2, mix(H2 + 3 * U, -2.6, Z('up', 1.3)), 0, 0
def top(h, d): return min(1.7 + h + 3 * U - d, 4.0)


def build():
    global G, rig, hole, tb, sh, core, rods, anv, gd, ham, bit, tr, bk, fr, cs, cl
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(ZL, .12)], ['sand', 'sand2'], ZB, tops=['grass', 'pav'], topm=lambda x, y: np.where((np.abs(y) < 5.0) & (x > -7), 1, 0)); hole = B().box((.004, 0, -.5), (.02, 1.10, 1), C['pit']).build('hole')
    rig = rigonly(); tb = halftube('tb', .25, .42, M['galv']); sh = empty('sh'); [setattr(extrude(f'sh{i}', [(s_ * .25, 0), (s_ * .42, .5), (s_ * .25, .5)], -.05, .0, 'steel'), 'parent', sh) for i, s_ in enumerate((-1, 1))]; core = halfcyl('core', .245, C['soil2'], 20)
    rods = rod('rods', .12, M['galv'], 14); anv = B().cyl((0, 0, 0), (0, 0, .24), .34, C['yellow'], 24).build('anv'); gd = rod('gd', .07, M['steel'], 10); ham = B().cyl((0, 0, 0), (0, 0, .85), .52, C['navy'], 32).cyl((0, 0, .36), (0, 0, .50), .53, C['red'], 32).build('ham'); bit = B().cyl((0, 0, 0), (0, 0, .5), .5, C['yellow'], 24).build('bit')
    tr = empty('tray'); Q = -math.pi / 2; bk = halftube('bk', .62, .80, M['galv'], 36); fr = halftube('fr', .62, .80, M['galv'], 36); cs = halfcyl('cs', .61, C['soil2'], 36); cl = halfcyl('cl', .615, C['clay'], 36)
    for o, z0, L in ((bk, 0, 6.2), (fr, 0, 6.2), (cs, .1, 6.0), (cl, 3.9, .55)): o.parent = tr; o.rotation_euler = (Q, 0, 0); o.scale.z = L; o.location = (0, z0 - 3.1, 0)
    G.plants('a -10.4 -8.8 .7, f -9.6 -6.6 .6, s -6.6 -8.8 .7, t -10.6 7.6 .7, s -4.6 8.8 .7'); G.stones(46, lambda y, z: abs(y) < 1.0, (.10, .28)); w = people(2); put(w[0], -1.2, -3.0, .02, .5, 1.2); put(w[1], -3.4, -4.4, .02, .4, 1.15)


def pose(t):
    h, d, r, n = st(); G.cut(None, key=0); axis_(hole, h); X = .035; zt = top(h, d); on = ON('tube') or HK(-.05); drl = not on
    zspan(tb, -d + .5, -d + LT, on); tb.location.x = X; sh.location = (X, 0, -d); [vis(o, on) for o in sh.children]; zspan(core, -d + .02, min(-h, -d + LT - .1) if not ON('up') else -d + LT - .4, on and d - h > .05 or ON('up')); core.location.x = X + .004
    bar(rods, (.05, 0, (-h + .4) if drl else (-d + LT - .02)), (.05, 0, zt if on else 3.0), h > .05 or on); vis(bit, drl and h > .02); bit.location = (.02, 0, -h); anv.location = (.05, 0, zt); vis(anv, on); bar(gd, (.05, 0, zt), (.05, 0, zt + 2.7), on); vis(ham, on); ham.location = (.05, 0, zt + .26 + 1.5 * r); rigpose(rig, -.9, 2.35, .02, -math.pi / 2, .62)
    k = POP('opn-.7', .5) * (1 - Z('end-.3', .3)) if not HK() else 0; grow(tr, k); tr.location = (3.4, -.2, 1.6); tr.rotation_euler.z = -.25; q = Z('opn+.1', .8); fr.location = (.9 * q, -3.1, 2.3 * q); fr.rotation_euler = (-math.pi / 2, math.pi * (1 - .35 * q), 0); vis(fr, k > .01)


def overlay(p):
    t = p.t; h, d, r, n = st(); zt = top(h, d); p.lab('tube', (.4, .3, -d + 1.6), (5.4, -1.2), 'tube+.8', 'ham-.4')
    p.lab('kg', (.5, .3, zt + .7 + 1.5 * r), (4.2, zt + 1.0), 'ham', 'first-.5', .4); f = FD('fall', 'first-.5'); x = .4
    if f > 0: z0 = zt + .26; q = p.S([-1.1, -1.1], [z0, z0 + 1.5 * Z('fall+.1', .9)], x); p.line(q, OR, 11, f, None, 0); [p.line(p.S([-1.4, -.8], [z, z], x), OR, 9, f, None, 0) for z in (z0, z0 + 1.5 * Z('fall+.1', .9))]
    p.tg('cm', (-2.7, zt + 1.1), 'fall+.5', 'first-.5', .4); a = FD('first', 'loose-.4'); b = FD('nxt', 'loose-.4'); X = .06
    for i, (nm, c_, al) in enumerate((('a15', RED, a), ('b15', GR, b), ('c15', GR, b))):
        z0, z1 = -H1 - U * i, -H1 - U * (i + 1); p.poly(p.S([.60, 1.05, 1.05, .60], [z0 - .03, z0 - .03, z1 + .03, z1 + .03], X), c_, .75 * al, None, 0, al)
        if al > 0: p.tag(nm, p.S(2.0, (z0 + z1) / 2, X)[0], al, T_('first') if i == 0 else T_('nxt') + .12 * i)
    p.tg('no', (-2.6, -H1 - .4), 'first+.6', 'loose-.4', X); p.tg('yes', (-2.4, -H1 - 1.9), 'nxt+.3', 'loose-.4', X); p.ar((-1.4, -H1 - 1.9), (-.62, -H1 - 1.9), 'nxt+.4', 'loose-.4', GR, 14)
    p.tg('loose', (-6.0, -3.0), 'loose-.2', 'up'); p.tg('dense', (-6.0, -8.4), 'deep', 'up')
    if n and ON('loose', 'up'): f = FD('loose', 'deep-.1') + FD('dense', 'up-.1', .05); p.tag(f'k{n}', p.S(4.6, 5.0, .1)[0], f, None)
    p.lab('sand', (3.6, -1.6, 1.7), (-5.8, 4.6), 'see', 'end-.4', 3.4); p.lab('clay', (3.6, 1.2, 1.4), (3.9, -1.0), 'see+.5', 'end-.4', 3.4)
