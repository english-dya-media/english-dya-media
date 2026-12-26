"""Mass concrete underpinning in short bays: dig 1 m under the footing, fill, pack, skip two, so the wall always bridges; then the deep basement next door."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '61_underpinning'; SEED = 61; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.0, -6.4; BW, N, FT, FB, NB = 1.3, 9, -.75, -1.25, -3.7; Y0 = -BW * N / 2; ORD = [1, 3, 2] * 3   # nine bays, numbers = round in which they are dug
CX = [Y0 + BW * (i + .5) for i in range(N)]
LABELS = dict(old=('Old footing', 'navy'), new=('New basement floor', 'red'), pit=('About 1 m', 'or'), arch=('The wall bridges it', 'gr'), conc=('Concrete', 'navy'), pack=('Packed tight', 'or'), firm=('Solid ground', 'gr'), done=('New foundation', 'gr'), n1=('1', 'red'), n2=('2', 'or'), n3=('3', 'blue'), bad=('All at once', 'red'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -1.2, 21.6), (-1.6, -1.6, 12.6), top=[(-7, 0, 6.2)], cy=1060)
    t = hook(s, "This house is standing on nothing. | Only for a moment, | and only in three small spots.", 'Can you dig under<br>a standing house?')
    t = beat(s, t, 'The problem', 'A deep neighbor', "Next door, someone wants a basement, | much deeper than the old footing.", 'B', old=(0, .3), new=(1, 0))
    t = beat(s, t, 'The danger', 'All at once', "If you dig under the whole wall at once, | it comes down.", bad=(0, .5), fall=(1, 0)); t = max(t, s.E['fall'] + 1.5)
    t = beat(s, t, 'The trick', 'One small bite', "So you dig only a short pit, | about one meter wide. | The wall can bridge that.", 'C', pit=(0, .5), arch=(2, -.1))
    t = beat(s, t, 'Then', 'Fill it at once', "The pit gets filled with concrete. | The last gap is packed tight with dry mortar.", conc=(0, .3), pack=(1, .4)); t = max(t, s.E['pack'] + 1.6)
    t = beat(s, t, 'The next one', 'Not beside it', "The next pit is never right beside it. | You skip two, | so there's always solid ground in between.", 'B', num=(0, .1), skip=(1, -.1), firm=(2, 0))
    t = beat(s, t, 'Round by round', 'One, two, three', "First all the ones, then the twos, | then the threes. | And the new foundation is complete.", two=(0, 1.1), three=(1, 0), done=(2, 0))
    t = beat(s, t, 'Now', 'The neighbor can dig', "Now the digging next door can start. | The old house doesn't even notice.", dig=(0, .3))
    close(s, t, "Never take away | what you haven't replaced yet.", 'Small steps,<br>safe house')
    pops(s, 'old pit conc pack num done'); s.sound('rumble', s.E['fall'], 1.8, .5, 8); s.sound('drill', s.E['pit'], 1.2, .12); s.sound('drill', s.E['two'], .9, .10); s.sound('drill', s.E['three'], .9, .10); s.sound('rumble', s.E['dig'], 1.8, .25)


def op(i):
    """How far bay i is dug out (0..1)."""
    r = ORD[i]
    if HK(): return 1.0 * (r == 1) * (1 - Z('rew', .5)) if HK(.6) else 0.
    if ON('bad', 'pit-.3'): return Z('bad', 1.0) * (1 - Z('pit-.6', .3))
    if i == 3: return IO('pit', 'conc+9', 1.2, .1) if ON('pit', 'num') else 1. if ON('num') else 0.
    e, o = {1: ('skip', .2), 2: ('two', 0), 3: ('three', 0)}[r]; return Z(T_(e) + o + .12 * (i // 3), .8)
def fl(i):
    """How far bay i is filled with concrete (0..1)."""
    r = ORD[i]
    if HK() or ON('bad', 'pit-.3'): return 0.
    if i == 3: return Z('conc+.2', 1.2)
    e, o = {1: ('firm', .7), 2: ('two', .9), 3: ('three', .9)}[r]; return Z(T_(e) + o + .12 * (i // 3), .7)


def build():
    global G, hs, foot, bays, conc, pck, back_, flr, ex, ppl, cr
    e = [v for i in range(N + 1) for v in ((Y0 + BW * i,),)]; G = Ground(grid(YL, *e, YH, step=.5), W, [-4.6], ['soil', 'weath'], ZB, surf=0, skin=.28, tops=['grass']); G.stones(26, lambda y, z: abs(y) < 6.6 and z > -4.2, (.13, .32))
    hs = tower('hs', 5.6, BW * N - .7, 4.9, 'terra', 2, 2, 4, 'slate', 'conc', False, 'white', False); foot = B().box((-.835, 0, (FB + FT) / 2), (1.73, BW * N, FT - FB), C['conc']).box((-.85, 0, -.3), (1.0, BW * N - .7, .95), C['conc2']).build('ft')
    conc = [slab(f'cn{i}', CX[i] - BW / 2 + .01, CX[i] + BW / 2 - .01, 0, FB - NB - .16, 'conc2', .025, -1.7) for i in range(N)]; pck = [slab(f'pk{i}', CX[i] - BW / 2 + .02, CX[i] + BW / 2 - .02, FB - .17, FB - .005, 'mortar' if 'mortar' in C else 'sand', .028, -1.65) for i in range(N)]
    for o in conc: o.location.z = NB
    back_ = slab('bk', -BW * N / 2, BW * N / 2, NB, FB, C[lit('soil2', .3)], -1.75, -1.9); flr = slab('fl', -8.6, 8.6, NB - .3, NB, 'conc2', 4.2, .03); ex = Excavator('ex', M['yellow']); ppl = people(3); G.plants('a -10.2 -8.6 .6, f -8.8 8.9 .75, s -3.2 -8.8 .7, t -2.6 8.6 .7, a -11 7.4 .5')


def pose(t):
    top = np.full(len(G.y_), (FB + NB) / 2); bot = top.copy(); y = G.y_; key = []
    for i in range(N):
        k = op(i) * (1 if fl(i) < .99 else 0); key.append(round(k, 3)); ins = (y > Y0 + BW * i + .001) & (y < Y0 + BW * (i + 1) - .001)
        if k > .01: top = np.where(ins, FB, top); bot = np.where(ins, FB - (FB - NB) * k, bot)
    G.cut(None, gap=(top, bot) if any(k > .01 for k in key) else None, key=tuple(key)); vis(back_, any(k > .01 for k in key))
    for i in range(N): k = fl(i); axis_(conc[i], k); vis(pck[i], (ON('pack+.3') if i == 3 else k > .98) and not HK())
    f = 0 if HK() else ZI('fall', .7) * (1 - Z('pit-.6', .3)); w = 0 if HK() else IO('bad+.6', 'fall', .5, .1); hs.location = (-3.6, 0, .12 - 1.5 * f); hs.rotation_euler = (.0 + .012 * w * math.sin(t * 24) + .10 * f, .05 * f, 0); foot.location.z = -1.3 * f; foot.rotation_euler.x = .10 * f; foot.location.y = 0
    d = 0 if HK() else Z('dig', .9); vis(flr, d > .02); flr.scale = (max(d, .02), 1, 1); d2 = POP('dig+.7', .5) if not HK() else 0; digging(ex, 2.3, 3.4 + .1 * math.sin(t), NB, math.pi / 2 + .5, t * .5, 1, .62 * d2)
    for i, (x, yy, h) in enumerate(((1.6, -4.4, .4), (2.6, -2.6, 2.8), (1.4, -.6, 1.2))): put(ppl[i], x, yy, NB, h, d2 * 1.0)


def overlay(p):
    t = p.t; rr = lambda i, m=0.: p.S(*np.array([(CX[i] - BW / 2 + m, FB), (CX[i] + BW / 2 - m, FB), (CX[i] + BW / 2 - m, NB), (CX[i] - BW / 2 + m, NB)]).T, .05)
    p.lab('old', (.1, -3.4, -1.0), (-7.6, 2.0), 'old', 'bad-.1'); f = FD('new', 'bad-.1'); p.line(p.S([-9.4, 9.4], [NB, NB], .1), RED, 8, f, (26, 16)); p.tg('new', (5.6, -4.5), 'new+.2', 'bad-.1'); p.tg('bad', (0, -4.6), 'bad+.4', 'pit-.4'); p.ars([((y, 4.0), (y, 1.8)) for y in (-3, 3)], 'fall', 'pit-.6', RED, 24); p.dust(T_('fall') + .5, [(.2, y, -.6) for y in (-6, -4, -2, 0, 2, 4, 6)], 1.6, 1.5, 4, 70, (.90, .82, .71))
    f = FD('pit+.6', 'conc+.2'); y0, y1 = CX[3] - BW / 2, CX[3] + BW / 2
    if f > 0: p.arrow(p.S((y0 + y1) / 2, NB - .45, .1)[0], p.S(y0 + .02, NB - .45, .1)[0], NAVY, 9, f, 2.4); p.arrow(p.S((y0 + y1) / 2, NB - .45, .1)[0], p.S(y1 - .02, NB - .45, .1)[0], NAVY, 9, f, 2.4)
    p.tg('pit', (CX[3], NB - 1.15), 'pit+.7', 'conc+.2'); f = FD('arch', 'conc+.2'); v = np.linspace(-1, 1, 25)
    for s in (-1, 1): p.curve(p.S(CX[3] + s * (.05 + 1.35 * np.linspace(0, 1, 14)), .15 - 1.75 * np.linspace(0, 1, 14) ** 2.2, .3), GR, 17, f)
    p.tg('arch', (CX[3], 1.5), 'arch+.2', 'conc+.2', .8); p.lab('conc', (.1, CX[3], -2.6), (-6.2, -4.6), 'conc+.8', 'num-.1'); p.lab('pack', (.1, CX[3] + .2, FB - .08), (2.6, .9), 'pack+.3', 'num-.1')
    if HK(): return
    for i in range(N):
        r = ORD[i]; f = FD('num+.2', 'done-.1'); c = {1: RED, 2: OR, 3: BLUE}[r]; f > 0 and p.poly(rr(i, .06), None, 0, c, 6, f * (1 if fl(i) < .5 else .35)); p.tg(f'n{r}', (CX[i], -2.45), 'num+.2', 'done-.1', .12, False)
    p.tg('firm', (CX[4] + .65, NB - .8), 'firm', 'two+.2'); [p.ar((CX[j] + .65, NB + .2), (CX[j] + .65, NB + 1.3), 'firm', 'two', GR, 0) for j in ()]; f = FD('done', 'dig'); p.poly(p.S([Y0, -Y0, -Y0, Y0], [FB, FB, NB, NB], .06), GR, .10, GR, 7, f); p.tg('done', (0, -2.45), 'done+.2', 'dig', .12)
