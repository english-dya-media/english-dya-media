"""Diaphragm wall: grab digs a slot full of bentonite slurry, cage, tremie concrete from below, panel by panel, then the pit."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['mud'] = flat('c_mud', '#8f8a5e', .45, .06, .8)
else: from ov import *
FILE = '66_diaphragm_wall'; SEED = 66; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, H, TW, XL, PD = -9.8, 9.8, 12.4, -9.6, 8.2, .55, 2.7, 5.9
LABELS = dict(slot=('Slot, 1 m wide', 'navy'), mud=('Special mud', 'or'), push=('It holds the sides', 'gr'), cage=('Steel cage', 'navy'), conc=('Concrete rises', 'navy'), out=('Mud goes out', 'or'), wall=('The finished wall', 'gr'), city=('The city', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -2.4, 21.4), (.2, -3.6, 11.0), top=[(-5, -6, 6.6)], cy=1060); s.shot('D', (-3.6, .6, -.6), 15.5, 14, 47)
    t = hook(s, "This wall goes deep into the ground. | And it was built | before anyone dug the pit.", 'A wall<br>built in mud')
    t = beat(s, t, 'The problem', 'No room', "In a city, you can't just dig a deep hole. | The street would fall in. | You need the wall first.", 'B', city=(1, 0))
    t = beat(s, t, 'Step 1', 'Dig a slot', "So a big steel grab digs a slot, | about one meter wide. | But why doesn't the slot fall in?", dig=(0, .1), slot=(1, .2)); t = max(t, s.E['dig'] + 4.4)
    t = beat(s, t, 'The trick', 'Full of mud', "Because it's always full of special mud. | The mud pushes against the sides, | and holds them up.", 'C', mud=(0, .3), push=(1, 0))
    t = beat(s, t, 'Step 2', 'The steel', "Then a steel cage, as long as the wall, | goes down through the mud.", 'B', cage=(0, .1)); t = max(t, s.E['cage'] + 2.6)
    t = beat(s, t, 'Step 3', 'Concrete from below', "Concrete runs in through a pipe, | from the bottom up. | It's heavier, so it pushes the mud out.", 'C', pipe=(0, -.1), conc=(1, 0), out=(2, 0)); t = max(t, s.E['conc'] + 3.4)
    t = beat(s, t, 'And again', 'Piece by piece', "Piece by piece, | the wall grows along the street.", 'D', more=(0, .4)); t = max(t, s.E['more'] + 2.2)
    t = beat(s, t, 'Now', 'Dig the pit', "Now the pit can go down, | and the wall holds back the city.", 'B', pit=(0, .1), wall=(1, .1)); t = max(t, s.E['pit'] + 2.6)
    close(s, t, "First the wall, | then the hole.", 'First the wall,<br>then the hole')
    pops(s, 'city slot mud push cage conc wall'); s.sound('drill', s.E['dig'], 3.6, .10); s.sound('water', s.E['mud'], 1.8, .16); s.sound('rumble', s.E['cage'], 1.6, .18); s.sound('water', s.E['conc'], 2.8, .20); s.sound('rumble', s.E['pit'], 2.2, .26)


def dug(): return 0. if HK() and not HK(.6) else (0. if HK(.6) or not ON('dig') else min(1., .34 * Z('dig+.4', .8) + .33 * Z('dig+1.9', .8) + .33 * Z('dig+3.4', .8)))
def cn(): return 1. if HK(.6) else 0. if HK() or not ON('conc') else Z('conc', 3.0)
def pitk(): return 1. if HK(.6) else 0. if HK() or not ON('pit') else Z('pit', 2.4)


def build():
    global G, mudb, cwall, cage_, pipe_, more, cr, grab, hs, pw2, st, ppl, gw, tr
    xs = np.unique(np.round(np.concatenate([[0, .12], np.arange(.6, XL, .5), [XL - .003, XL + .003], np.arange(XL + .5, W, .6), [W]]), 4)); ys = grid(YL, (-TW,), (TW,), (8.55,), YH, step=.36); G = Ground(ys, W, [-2.2, -7.0], ['fill', 'sand', 'clay'], ZB, xs=xs, skin=.16, tops=['pav', 'asph', 'soil'], topm=lambda x, y: np.where((y > -4.6) & (y < -1.7), 1, np.where(y > TW, 2, 0))); G.stones(22, lambda y, z: abs(y) > 1.4, (.12, .30), z1=-1.0)
    mudb = slab('md', -TW + .006, TW - .006, 0, 1, 'mud', .014, -XL + .01); cwall = slab('cw', -TW + .004, TW + .015, 0, 1, 'conc', .03, -XL + .01)
    b = B(); [b.cyl((.10, y, 0), (.10, y, H - .3), .055, C['rebar'], 8) for y in (-.36, -.12, .12, .36)]; [b.cyl((.10, -.40, z), (.10, .40, z), .04, C['rebar'], 6) for z in np.arange(.2, H - .3, .52)]; [b.cyl((x, y, 0), (x, y, H - .3), .05, C['rebar'], 6) for y in (-.36, .36) for x in (-.6, -1.3, -2.0)]; cage_ = b.build('cage')
    pipe_ = rod('tp', .13, C['steel'], 16); more = [slab(f'mo{k}', -TW + .01, TW + .02, -H, .05, 'conc', -XL * (k + 1) - .02, -min(XL * (k + 2), W) + .02) for k in range(4)]; gw = [slab(f'gw{k}', s_ * TW - (.16 if s_ < 0 else 0), s_ * TW + (0 if s_ < 0 else .16), -.34, .10, 'conc2', .02, -W) for k, s_ in enumerate((-1, 1))]
    cr = Crane('cr', M['orange'], 9.0, 70.); b = B(); b.box((-1.35, 0, 1.1), (2.5, .80, 1.7), C['steel']); b.box((-1.35, 0, 2.2), (.7, .5, .6), M['yellow']); b.prism([(-2.6, .3), (-1.35, -.35), (-.1, .3)], -.42, .42, C['steel']); grab = b.build('grab', None, .03)
    hs = tower('hs', 5.0, 3.9, 6.0, 'cream', 3, 2, 3, 'slate', 'conc', True, 'white', False); hs2 = tower('h2', 4.6, 3.9, 4.8, 'terra', 2, 2, 3, 'slate', 'conc', True, 'white', False); hs.location = (-3.3, -7.2, 0); hs2.location = (-9.0, -7.2, 0)
    pw2 = slab('p2', 8.53, 9.5, -H, .05, 'conc', .03, -W); st = [[B().cyl((x, 0, 0), (x, 8.02, 0), .20, M['yellow'], 18).build(f'st{k}{j}') for j, x in enumerate((-1.3, -5.6, -9.9))] for k in range(2)]; ppl = people(2); tr = Traffic(W, (-3.7, 1.9, 2.0, '#e4472e'), (-2.5, -1.7, 7.0, '#f1e3c6', True))


def pose(t):
    d = dug() * H if not HK(.6) else H; c = cn(); q = pitk(); y = G.y_; ins = np.abs(y) < TW - .001; pit_ = (y > TW + .001) & (y < 8.55); fr = G.xs > -XL; dz = np.zeros((G.nx, G.n)); 
    if d > 0: dz[np.ix_(fr, ins)] = -d
    dz[:, pit_] = -PD * q; full = q > .001
    if full: dz[np.ix_(~fr, ins)] = 0
    G.cut(None, dz=dz, key=(round(d, 3), round(q, 3)))
    vis(mudb, d > .3 and c < .985 and not HK()); zc = -H + (H + .04) * c; zspan(mudb, max(-d, zc), -.32, d > .5 and c < .96 and not HK()); zspan(cwall, -H, zc, c > .004)
    up = 0 if HK() else IO('cage-.2', 'more-.2', .3, .3); k = 0 if HK() else Z('cage+.2', 2.3); vis(cage_, not HK() and ON('cage-.2') and c < .98); cage_.location = (0, 0, mix(1.2, -H + .12, k))
    pk = not HK() and ON('pipe') and not ON('more-.6'); vis(pipe_, pk); bar(pipe_, (.16, 0, 1.6 + 3.0 * Z('conc+.6', 2.6) * .25), (.16, 0, max(-H + .5, zc - .9) if c > 0 else -H + .5), pk)
    for i, o in enumerate(more): on = HK(.6) or (ON('rew') and not HK() and ON('more') and Z('more', .01) and t > T_('more') + .42 * i); vis(o, on)
    for o in gw: vis(o, not HK() and ON('rew') and not ON('pit') and ON('dig-.4'))
    kr = 0 if HK() else IO('dig-.3', 'pipe-.2', .5, .4); cr.pose(-1.6, 5.2, 0, -math.pi / 2 - .0, .92 * kr); cr.k = 1. if kr > .95 else 0
    if not HK() and ON('dig-.3') and not ON('mud'):
        u = t - T_('dig'); n = min(2, int(max(0, u) // 1.5)); f = c01((u - 1.5 * n) / 1.5) if u > 0 else 0; bot = -H * [.34, .67, 1.0][n]; h = 1 - abs(2 * c01(f / .95) - 1) ** 1.6; zg = mix(3.0, bot, h); vis(grab, True); grab.location = (.02, 0, zg + .35); cr.hang((-1.33, 0, zg + 2.8), kr > .95)
    else: vis(grab, False); cr.hang((.10, 0, mix(1.2, -H + .12, k) + H - .3), kr > .95 and ON('cage') and not HK())
    for i, row in enumerate(st):
        kk = 1. if HK(.6) else 0. if HK() or not ON('pit') else POP(T_('pit') + 1.0 + .7 * i, .4)
        for o in row: yscale(o, kk); o.location = (0, TW, -1.5 - 2.3 * i)
    tr.run(.0, 1.); put(ppl[0], -1.6, -5.0, 0, .3, 1.); put(ppl[1], -2.4, 6.6, -PD * q, 2.4, 1.)


def overlay(p):
    t = p.t; p.tg('city', (-7.0, 7.9), 'city', 'dig-.2'); p.ars([((-2.2, -.8), (.9, -2.1))], 'city+.4', 'dig-.3', RED, 20) if False else None
    p.lab('slot', (.1, 0, -5.2), (-5.0, -6.0), 'slot', 'mud-.2'); p.lab('mud', (.1, 0, -1.6), (-4.0, .9), 'mud+.1', 'cage-.2')
    for z in (-2.2, -3.9, -5.6, -7.2):
        for s_ in (-1, 1): p.ar((s_ * .12, z), (s_ * 1.35, z), 'push', 'cage-.3', GR, 15)
    p.tg('push', (3.3, -4.6), 'push+.2', 'cage-.3'); p.tg('cage', (-3.4, 2.4), 'cage+.3', 'pipe-.3'); p.tg('conc', (-3.3, -7.1), 'conc+.4', 'more-.6'); a = FD('conc', 'more-.7'); zc = -H + (H + .04) * cn()
    p.flow(p.S([0, 0], [1.4, max(-H + .5, zc - .9)], .32), 9, .8, 8, WH, a); p.ars([((-.33, z), (-.33, z + 1.0)) for z in (-7.4,)], 'conc+.3', 'conc+1.6', WH, 12)
    a = FD('out', 'more-.7'); p.flow(p.S([.1, .5, 1.1, 2.0, 3.0], [-.4, .35, .55, .5, .45], .15), 11, .5, 9, OR, a); p.tg('out', (3.4, 1.4), 'out+.2', 'more-.7'); p.tg('wall', (-3.0, -7.9), 'wall', 'end')
    p.ars([((-2.0, z), (-.75, z)) for z in (-1.9, -3.4, -4.9)], 'wall+.2', 'end', RED, 16)
