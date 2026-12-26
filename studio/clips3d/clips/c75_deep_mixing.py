"""Deep soil mixing: paddles stir cement into soft ground, a column stays, hardens in four weeks, up to fifty times stronger, rows and grids, embankment on top, load goes into the columns."""
from base import *
if SIDE == '3d':
    import kit3; from kit3 import *
    C['mixf'] = flat('c_mixf', '#857b69', .8, .12, 1.2); C['col'] = flat('c_col', '#ddd3bd', .8, .06, 1.); C['pd'] = flat('c_pd', '#e8a21c', .45)
else: from ov import *
FILE = '75_deep_mixing'; SEED = 75; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.2, 10.2, 12.4, -10.4; ZS = -7.3; DP, RC = 8.1, .80; FY = [-7.2, -4.8, -2.4, 0., 2.4, 4.8, 7.2]; XR = [-2.4, -4.8, -7.2, -9.6]; HB, B0, B1 = 2.1, 8.5, 4.7
LABELS = dict(mud=('Soft as yogurt', ''), firm=('Firm sand', ''), pad=('Paddles', 'navy'), cem=('Cement', 'or'), col=('Mud and cement', 'or'), wk=('4 weeks', 'navy'), weak=('Mud', 'red'), strong=('Up to 50 times stronger', 'gr'), many=('Hundreds of columns', 'navy'), load=('Load', 'red'), rest=('Mud: little load', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (.3, -2.6, 11.4), (.6, -4.4, 8.6), top=[(-1, 0, 8.6)], cy=1090); s.shot('D', (-3.2, 0, -1.0), 18.6, 34, 44); s.shot('E', (0, 0, -2.4), 19.6, 27, 15)
    t = hook(s, "This ground is as soft as yogurt. | In four weeks, trucks will drive over it. | And nobody digs it out.", 'How do you build<br>on mud?')
    t = beat(s, t, 'The tool', 'A giant mixer', "A rig sends big paddles down. | On the way, it pumps in cement, | and stirs it into the mud.", 'B', down=(0, .1), cem=(1, 0)); t = max(t, s.E['down'] + 3.5)
    t = beat(s, t, "What's left", 'A column', "What's left is a column | of mud and cement. | It hardens in about four weeks.", up=(0, -.6), col=(1, 0), wk=(2, .3)); t = max(t, s.E['up'] + 2.3)
    t = beat(s, t, 'How strong?', 'Not concrete, but', "It isn't concrete. | But it can be fifty times stronger | than the mud around it.", 'C', strong=(1, 0), weak=(2, 0))
    t = beat(s, t, 'And then', 'Row after row', "One column doesn't help much. | So the rig makes hundreds, | side by side.", 'D', many=(1, -.2)); t = max(t, s.E['many'] + 2.6)
    t = beat(s, t, 'Now', 'Build on top', "Then you can build on top. | The load goes into the columns, | and the mud between them gets a rest.", 'E', bank=(0, 0), load=(1, 0), rest=(2, 0)); t = max(t, s.E['rest'] + 2.0)
    close(s, t, "You don't take the bad ground away. | You make it better.", "Don't remove it.<br>Improve it.")
    s.sound('drill', .3, 5.4, .16); s.sound('drill', s.E['down'], 3.3, .20); s.sound('drill', s.E['up'], 2.0, .18); s.sound('water', s.E['cem'], 2.6, .14); pops(s, 'col wk strong weak many load rest'); s.sound('rumble', s.E['bank'], 1.5, .26)


def tool():
    """(tool depth, bottom of the finished part or None)."""
    if HK(): return mix(1.6, 6.8, c01(NOW[0] / T_('rew'))) if HK(.35) else mix(6.8, -1.6, Z('rew+.35', .5)), None
    if not ON('up'): return mix(-1.6, DP, Z('down', 3.3)), None
    return mix(DP, -1.6, Z('up', 2.1)), DP


def build():
    global G, rig, mx, col, mxt, rod_, rows, bank, tr, road, w
    ys = grid(YL, YH, step=.35); G = Ground(ys, W, [wave(ZS, .12)], ['clay', 'sand2'], ZB, tops=['grass', 'clay'], topm=lambda x, y: np.where((np.abs(y) < 9.0) & (x > -11.4), 1, 0))
    rig = rigonly(); b = B(); b.cyl((0, 0, -.35), (0, 0, 2.2), .15, C['steel'], 14)
    for i, z in enumerate((.12, .62, 1.12)): a = i * 1.05; [b.box((q * .40 * math.cos(a), q * .40 * math.sin(a), z), (.13 + .56 * abs(math.cos(a)), .13 + .56 * abs(math.sin(a)), .15), C['pd']) for q in (-1, 1)]
    b.cyl((0, 0, -.55), (0, 0, -.30), .05, C['pd'], 12, .22); mx = b.build('mx', None, .02); rod_ = rod('rd', .13, M['galv'], 14)
    col = [halfcyl(f'c{k}', RC, 'col', 26) for k in range(7)]; mxt = halfcyl('mxt', RC - .01, 'mixf', 26); b = B(); [b.cyl((x, y, 0), (x, y, .07), RC, C['col'], 26) for x in XR for y in FY]; rows = [None] * 4
    for i, x in enumerate(XR): b = B(); [b.cyl((0, y, 0), (0, y, .08), RC, C['col'], 26) for y in FY]; o = b.build(f'r{i}'); o.location = (x, 0, .0); rows[i] = o
    bank = extrude('bank', [(-B0, 0), (B0, 0), (B1, HB), (-B1, HB)], .0, -W, 'fill'); road = roadx('road', -2.7, 2.7, W, HB + .02); tr = Traffic(W, (-1.3, 3.4, 1.0, '#d8432e'), (1.3, -3.0, 5.0, '#1f3a68', True), (-1.3, 3.4, 8.5, '#e8a21c'))
    G.plants('a -11.8 -9.5 .5, s -11.9 9.4 .6'); G.stones(26, lambda y, z: min(abs(y - q) for q in FY) < .95, (.10, .24), z1=ZS - .3); w = people(2)


def pose(t):
    kp = 1 - Z('bank-.4', .35); put(w[0], -1.4, -3.4, .03, .5, 1.15 * kp); put(w[1], -3.2, -5.0, .03, .4, 1.1 * kp)
    d, bot = tool(); G.cut(None, key=0); rk = 1 - Z('strong', .5) if ON('strong') else 1.; rigpose(rig, -.9, 2.45, .03, -math.pi / 2, .70 * rk)
    mx.location = (.02, 0, -d + .55); mx.rotation_euler.z = t * 5.; grow(mx, rk); bar(rod_, (.02, 0, -d + 2.6), (.02, 0, 6.2), rk > .5)
    zspan(mxt, -max(d + .1, .01) if bot is None else -bot, 0, (d > .02) and not (bot is not None and ON('wk+.8'))); mxt.location.x = .012
    for k, o in enumerate(col):
        if HK(): zspan(o, -DP, .03, k < 3 and not ON('rew+.3'))
        elif k == 3: zspan(o, -DP, min(-d + .3, .03), bot is not None and d < DP - .3)
        else: g = POP(f'many+{.16 * abs(k - 3):.2f}', .5) if ON('many') else 0; zspan(o, -DP * g, .03, g > .02)
        o.location.x, o.location.y = .02, FY[k]
    for i, o in enumerate(rows): g = POP(f'many+{.7 + .3 * i:.2f}', .45) if ON('many') else (1. if HK(.3) and i < 0 else 0.); vis(o, g > .02 and not ON('bank+.8')); o.scale.z = max(g, .01); o.location.z = .02
    u = Z('bank', 1.3) if ON('bank') else 0; axis_(bank, u); vis(road, u > .98); road.location.z = 0; tr.run(HB + .06, 1. if u > .98 else 0., size=1.15)


def overlay(p):
    t = p.t; d, bot = tool(); p.tg('mud', (-5.6, -4.6), .5, 'rew')
    p.lab('pad', (.6, .4, -d + 1.2), (4.9, -2.2), 'down+.9', 'up-.3', .5); f = FD('cem', 'up-.2')
    if f > 0: p.flow(p.S([0, 0], [5.6, -d + .5], .3), 10, .9, 9, WH, f)
    p.tg('cem', (-3.2, 3.0), 'cem+.1', 'up-.2'); p.lab('col', (.2, -.4, -5.4), (-4.6, -3.4), 'col', 'strong-.5'); p.tg('wk', (4.4, -5.2), 'wk+.1', 'strong-.5'); p.lab('strong', (.2, 0, -4.2), (1.2, -1.6), 'strong', 'many-.6'); p.lab('weak', (.1, 2.6, -5.4), (3.4, -7.0), 'weak', 'many-.6')
    p.tg('many', (0, 4.2), 'many+1.2', 'bank-.4', -4.); X = .1
    for k, y in enumerate(FY): p.ar((y, .75), (y, -2.0), f'load+{.06 * abs(k - 3):.2f}', 'end', RED, 22, X)
    for k in range(6): p.ar((FY[k] + 1.2, .30), (FY[k] + 1.2, -.55), 'rest', 'end', GR, 8, X)
    p.tg('load', (-5.6, 3.9), 'load', 'end'); p.lab('rest', (.1, 3.6, -.6), (5.6, -9.0), 'rest+.2', 'end')
