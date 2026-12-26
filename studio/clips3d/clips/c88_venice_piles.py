"""Venice: soft mud in a lagoon, thousands of short wooden piles close together, a raft of planks, white stone, bricks; no air, no rot; posts rot at the water line; high water reaches the bricks."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['mud'] = flat('c_mud', '#8d8a78', .95, .12, .6); C['ist'] = flat('c_ist', '#ece5d3', .8, .06, 1.2); C['larch'] = flat('c_larch', '#a9713f', .85, .14, 2.); C['larch2'] = flat('c_larch2', '#c08a52', .85, .14, 2.)
else: from ov import *
FILE = '88_forest_under_venice'; SEED = 88; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -11.2, 10.6, 12.4, -7.4; Y0, Y1, ZM, ZT_, ZS = -7.2, 2.2, -1.6, -4.9, .9; NP = 27
LABELS = dict(mud=('Soft mud', ''), firm=('Firmer clay', ''), piles=('Wooden piles', 'or'), planks=('Thick planks', 'or'), stone=('White stone', 'navy'), brick=('Bricks', 'red'), air=('Air and water: it rots', 'red'), noair=('No air: it stays', 'gr'), salt=('Salt gets in', 'red'), n12=('Rialto Bridge: 12,000', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-2.4, -.9, 14.2), (-2.4, -2.6, 8.6), top=[(-4, -9, 9.0)], cy=1070); s.shot('D', (0, 5.0, -.5), 8.4, 13, 8); s.shot('E', (0, 1.6, .6), 11.0, 13, 8)
    t = hook(s, "This city stands on a forest. | The trees have been in the mud | for hundreds of years. | And they still hold it up.", 'The forest<br>under Venice')
    t = beat(s, t, 'The ground', 'Only soft mud', "Venice was built in a lagoon. | Below the water, there's soft mud, | and deeper down, some firmer clay.", 'B', mud=(1, 0), firm=(2, 0)); t = max(t, s.E['firm'] + 1.3)
    t = beat(s, t, 'Step 1', 'Short piles, very close', "So the builders drove in short wooden piles, | one right next to the other, | until the mud was packed.", 'C', piles=(0, .3)); t = max(t, s.E['piles'] + 4.0)
    t = beat(s, t, 'Step 2', 'Planks, stone, bricks', "On top came thick planks, | then white stone, | and only then the bricks.", 'B', planks=(0, .1), stone=(1, 0), brick=(2, .1)); t = max(t, s.E['brick'] + 2.0)
    t = beat(s, t, "Why doesn't it rot?", 'It gets no air', "Wood rots where air and water meet. | You can see it on the posts in the canal. | Deep in the mud, there's no air.", 'D', air=(1, 0), noair=(2, 0)); t = max(t, s.E['noair'] + 1.8)
    t = beat(s, t, 'The weak spot', 'Higher up', "The trouble is higher up. | When the sea climbs above the stone, | the salt gets into the bricks.", 'E', high=(1, -.2), salt=(2, 0)); t = max(t, s.E['salt'] + 1.9)
    t = beat(s, t, 'One bridge', '12,000 trunks', "The Rialto Bridge alone | stands on about twelve thousand trunks.", 'B', n12=(1, .1)); t = max(t, s.E['n12'] + 2.0)
    close(s, t, "No steel, no concrete. | Just wood, mud, and a lot of patience.", 'Wood, mud<br>and patience')
    pops(s, 'mud firm piles planks stone brick air noair salt n12'); s.sound('water', .4, 4.0, .18); [s.sound('rumble', s.E['piles'] + .5 * i, .3, .35, 2) for i in range(7)]; s.sound('water', s.E['high'], 2.6, .24)


def SG_(e, d, dt=0.): return 1. if HK(.0) else (1 - Z(f'rew+{dt:.2f}', .5) if HK(1.2) else (Z(e, d) if ON(e) else 0.))
def lvl(): return .02 * math.sin(NOW[0] * 2) + 1.28 * (Z('high', 2.0) - Z('n12-1.8', 1.4) if ON('high') else 0.)


def build():
    global G, w1, w2, pl, raft, st_, pz, camp, dam, posts, gon, ppl, bt, hb_
    ys = grid(YL, (Y0 - .5,), (Y1 + .5,), YH, step=.4); G = Ground(ys, W, [lambda y: wave(-4.6, .12)(y), lambda y: wave(-6.2, .15)(y)], ['mud', 'clay2', 'sand2'], ZB, surf=ZM, skin=.10, tops=['mud']); G.stones(24, lambda y, z: z > -5.0, (.10, .26))
    w1 = Water('w1', np.linspace(YL + .004, Y0 - .5, 16), np.full(16, ZM), W - .02); w2 = Water('w2', np.linspace(Y1 + .5, YH - .004, 30), np.full(30, ZM), W - .02)
    dam = [slab(f'dm{i}', y - .09, y + .09, ZM - 1.4, 1.1, 'larch2', .01, -W + .3) for i, y in enumerate((Y0 - .42, Y1 + .42))]; pl = []; r = np.random.default_rng(3)
    for i in range(NP): o = halfcyl(f'pl{i}', .155, 'larch' if i % 2 else 'larch2', 16); o['y'] = Y0 + .2 + (Y1 - Y0 - .4) * i / (NP - 1); o['d'] = float(r.uniform(-.16, .16)); pl.append(o)
    b = B(); n = 3
    for k in range(n): b.box((-W / 2 + .3, (Y0 + Y1) / 2, ZM + .06 + .12 * k), (W - .6, Y1 - Y0 + .1 * (k % 2), .11), C['larch2' if k % 2 else 'larch'])
    raft = b.build('raft', None, .02); st_ = []; z = ZM + .37; hh = (ZS - z) / 4
    for k in range(4):
        b = B(); m = 7; w_ = (Y1 - Y0 - .1) / m
        for j in range(m + (k % 2)): a = Y0 + .05 + w_ * (j - .5 * (k % 2)); a0, a1 = max(Y0 + .05, a), min(Y1 - .05, a + w_); b.box((-W / 2 + .3, (a0 + a1) / 2, z + hh * (k + .5)), (W - .6, a1 - a0 - .05, hh - .05), C['ist'])
        st_.append(b.build(f'st{k}', None, .03))
    pz = tower('pz', 6.4, 8.6, 5.4, 'terra', 3, 3, 5, 'roof', 'ist', hut=False); pz.location = (-3.6, (Y0 + Y1) / 2, ZS); b = B(); b.box((0, 0, 3.6), (1.7, 1.7, 7.2), C['brick']).box((0, 0, 7.35), (1.9, 1.9, .3), C['ist']).box((0, 0, 8.0), (1.4, 1.4, 1.1), C['ist']); b.cyl((0, 0, 8.55), (0, 0, 10.4), 1.0, C['sage'], 4, .04); camp = b.build('camp'); camp.location = (-9.6, -4.4, ZS); posts = []
    for i, (x, y) in enumerate(((-1.0, 5.6), (-1.3, 6.2), (-3.6, 9.0))): b = B(); b.cyl((0, 0, -1.9), (0, 0, -.22), .21, C['larch'], 16); b.cyl((0, 0, -.22), (0, 0, .02), .21, C['larch'], 16, .10); b.cyl((0, 0, .02), (0, 0, .30), .10, C['larch'], 16, .20); b.cyl((0, 0, .30), (0, 0, 2.0), .20, C['larch2'], 16); b.cyl((0, 0, 2.0), (0, 0, 2.12), .20, C['white'], 16, .05); o = b.build(f'po{i}'); o.location = (x, y, 0); posts.append(o)
    b = B(); b.prism([(-2.3, .95), (-2.0, .45), (-1.5, .12), (-.8, -.08), (.8, -.08), (1.5, .10), (2.1, .50), (2.35, 1.15), (2.2, 1.15), (1.9, .62), (1.2, .36), (-1.2, .36), (-1.9, .58), (-2.18, .95)], -.36, .36, C['black']); b.box((-.2, 0, .42), (.9, .5, .16), C['red']); gon = b.build('gon', None, .03); ppl = people(3); bt = barge('bt', 3.4, 1.8, .6, 'red'); hb_ = B().box((0, 0, .35), (.6, .6, .7), M['dark']).build('hb', None, .04)


def pose(t):
    L = lvl(); G.cut(None, key=0); w1.level(L); w2.level(L); kp = [1.] * NP if HK(.0) else None; bk = SG_('brick', 1.2, .0); grow(pz, bk); grow(camp, 1. if HK(.0) else (1 - Z('rew', .5) if HK(1.) else POP('brick+.4', .6) if ON('brick+.4') else 0.))
    for k, o in enumerate(st_): q = 1. if HK(.0) else (1 - Z(f'rew+{.35 - .08 * k:.2f}', .3) if HK(1.2) else (Z(f'stone+{.22 * k:.2f}', .4) if ON('stone') else 0.)); vis(o, q > .02); o.location.z = 1.6 * (1 - q)
    q = 1. if HK(.0) else (1 - Z('rew+.5', .3) if HK(1.2) else (Z('planks-.1', .5) if ON('planks-.1') else 0.)); vis(raft, q > .02); raft.location.z = 1.5 * (1 - q)
    for i, o in enumerate(pl):
        a = f'piles+{.13 * i:.2f}'; q = 1. if HK(.0) else (1 - Z(f'rew+{.6 + .006 * i:.2f}', .25) if HK(1.2) else (Z(a, .55) if ON(a) else 0.)); zt = mix(1.7, ZM + .02, q); zspan(o, zt - 3.3 + o['d'], zt, q > .01); o.location.y = o['y']; o.location.x = .012
    on = 1 if not HK(.6) and not ON('air-1.2') and ON('rew+.6') else 0
    for o in dam: vis(o, on)
    y = 4.9 + .5 * math.sin(t * .35); gon.location = (-2.6, 7.6 + .25 * math.sin(t * .4), L + .02); gon.rotation_euler = (.02 * math.sin(t * 1.4), 0, math.pi / 2); put(ppl[0], -2.55, 6.1 + .25 * math.sin(t * .4), L + .34, 0, 1.0); q = 1 if not HK(.6) and not ON('planks-.3') else 0
    put(ppl[1], -2.2, -1.2, ZM, .4, 1.0 * (1 if q else 0)); put(ppl[2], -3.2, -4.6, ZM, -.4, 1.0 * (1 if q else 0)); bt.location = (-5.6, 5.2, L - .16); vis(bt, q and ON('rew+.6'))
    i = int(c01((NOW[0] - T_('piles')) / (.13 * NP)) * (NP - 1)); h = ON('piles-.2', f'piles+{.13 * NP + .3:.2f}'); vis(hb_, h)
    if h: hb_.location = (-.25, Y0 + .2 + (Y1 - Y0 - .4) * i / (NP - 1), 1.75 + .45 * abs(math.sin(t * 9)))


def overlay(p):
    t = p.t; X = .10; L = lvl(); p.tg('mud', (-8.9, -3.0), 'mud', 'piles+.2'); p.tg('firm', (-8.6, -5.4), 'firm', 'piles+.2'); p.lab('piles', (.2, -4.9, -3.9), (-3.0, -6.0), 'piles+1.4', 'planks-.2'); p.lab('planks', (.1, -4.4, ZM + .15), (-5.4, 1.6), 'planks+.3', 'brick+.1'); p.lab('stone', (.1, -1.6, -.2), (.2, 2.4), 'stone+.4', 'brick+.5'); p.tg('brick', (-2.4, 3.2), 'brick+.6', 'air-1.0')
    f = FD('air', 'high-.6')
    if f > 0: [p.ring((-1.0 + .3, y, .05), f, 62, RED, 9) for y in (5.6,)]; p.tag('air', p.S(4.6, 2.9, X)[0], f, T_('air')); p.line(p.S([Y1 + .6, YH - .1], [L, L], X), WH, 5, .8 * f, (16, 12), 0)
    f = FD('noair', 'high-.6')
    if f > 0: p.poly(p.S([Y0, YH - .1, YH - .1, Y0], [ZM, ZM, -4.6, -4.6], X), GR, .20, GR, 6, f, (18, 12)); p.tag('noair', p.S(5.2, -3.1, X)[0], f, T_('noair'))
    f = FD('high', 'n12-.8')
    if f > 0: p.arrow(p.S(6.6, L - .9, X)[0], p.S(6.6, L + .1, X)[0], BLUE, 15, f * (1 - Z('salt', .4))); p.line(p.S([Y1 + .05, YH - .1], [ZS, ZS], X), NAVY, 5, f, (14, 10), 3)
    f = FD('salt', 'n12-.8')
    if f > 0: u = .5 + .5 * math.sin(t * 4); [p.arrow(p.S(Y1 + 1.1, z, X)[0], p.S(Y1 - .35, z + .35, X)[0], RED, 14, f) for z in (1.05, 1.6)]; p.poly(p.S([Y1 - 1.1, Y1 - .0, Y1 - .0, Y1 - 1.1], [ZS + .05, ZS + .05, ZS + 1.7, ZS + 1.2], X), WH, .28 + .16 * u, None, 0, f); p.tag('salt', p.S(4.4, 3.1, X)[0], f, T_('salt'))
    f = FD('n12', 'end+.3')
    if f > 0: v = np.linspace(0, 1, 9); [p.dot(p.S(Y0 + .2 + (Y1 - Y0 - .4) * u, -5.35, X)[0], 8, OR, f * c01((NOW[0] - T_('n12') - .1 * i) / .2)) for i, u in enumerate(v)]; p.tag('n12', p.S(-2.4, -6.3, X)[0], f, T_('n12'))
