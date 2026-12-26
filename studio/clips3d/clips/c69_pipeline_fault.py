"""Oil pipeline across an active fault (Denali 2002, Alaska): a fixed pipe would tear, the real one lies in a zigzag on long steel beams and slides."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '69_pipeline_fault'; SEED = 69; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, XP, ZP, DM = -10.4, 10.4, 13.0, -4.6, -5.0, 1.55, 2.5; SY = [-9.0, -6.4, -3.8, -1.5, 1.5, 3.8, 6.4, 9.0]
zig = lambda y: np.interp(y, [-12, -8.2, -4.4, 4.4, 8.2, 12], [0, 0, 1.15, -1.15, 0, 0])
LABELS = dict(fault=('The fault', 'red'), move=('4 meters', 'red'), snap=('It tears', 'red'), beam=('Long steel beam', 'navy'), shoe=('Sliding shoe', 'gr'), free=('Free to slide', 'gr'), zig=('Extra length', 'gr'), held=('Not one drop', 'gr'), date=('3 November 2002', 'navy'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, 0, 22.0), (-1.4, .7, 8.4), top=[(-6, 0, 4.4)], cy=1070); s.shot('D', (-5.0, 0, .4), 17.5, 12, 50); s.shot('E', (-4.6, -1.5, 1.0), 7.6, 40, 16)
    t = hook(s, "One day, the ground here jumped four meters sideways, | right under an oil pipeline. | Not one drop was spilled.", 'How does a pipeline<br>cross a fault?')
    t = beat(s, t, 'The place', 'Two pieces', "In Alaska, two pieces of the Earth's crust meet. | They're stuck, | and the stress keeps growing.", 'D', fault=(0, .4), stress=(2, 0))
    t = beat(s, t, 'Then', 'They jump', "One day, they jump. | Within a minute, | the ground moves by meters.", jump=(0, .3)); t = max(t, s.E['jump'] + 2.6)
    t = beat(s, t, 'A fixed pipe', 'It would tear', "A pipe that's fixed to the ground | would simply tear apart.", snap=(1, -.1)); t = max(t, s.E['snap'] + 1.6)
    t = beat(s, t, 'The idea', 'Let it slide', "So the engineers put it on long steel beams, | and didn't fix it. | On its shoes, it can slide.", 'E', beam=(0, .2), shoe=(2, 0), slide=(2, .4)); t = max(t, s.E['slide'] + 2.2)
    t = beat(s, t, 'And', 'A zigzag', "They also laid it in a zigzag, | so it has some length to spare.", 'D', zig=(0, .4))
    t = beat(s, t, 'The real test', 'Two thousand two', "Then the big one came. | The pipe slid across its beams, | bent a little, and held.", big=(0, .6), held=(2, 0)); t = max(t, s.E['big'] + 2.8)
    close(s, t, "You can't stop the ground. | So let the pipe move.", 'Let the<br>pipe move')
    pops(s, 'fault snap beam shoe zig held'); s.sound('rumble', s.E['jump'], 2.2, .6, 6); s.sound('rumble', s.E['snap'], .8, .4); s.sound('rumble', s.E['big'], 2.6, .6, 6)


def shift():
    """How far the right piece of ground has moved (into the picture)."""
    if HK(.55): return DM
    if HK() or not ON('jump'): return 0.
    if not ON('beam-.75'): return DM * eo(NOW[0], T_('jump'), 1.1)
    if not ON('big'): return DM * (1 - Z('beam-.75', .4)) if not ON('beam-.3') else 0.
    return DM * eo(NOW[0], T_('big'), 1.3)


def build():
    global G1, G2, fx, bm, pA, pB, pz, shoes, rd, tr, van
    kw = dict(skin=.24, tops=['grass', 'soil2'], topm=lambda x, y: np.where(np.abs(y) < .42, 1, 0)); a = grid(YL, (-.0,), step=.5); G1 = Ground(grid(YL, 0., step=.5), W, [-1.7, -3.2], ['soil', 'weath', 'rock'], ZB, name='g1', **kw); G2 = Ground(grid(0., YH, step=.5), W, [-1.7, -3.2], ['soil', 'weath', 'rock'], ZB, name='g2', seed=8, **kw)
    par = lambda o, y: setattr(o, 'parent', G1.o if y < 0 else G2.o); fx, bm, shoes = [], [], []
    for y in SY:
        b = B(); b.box((XP, y, ZP / 2 - .2), (.26, .26, ZP - .4), C['steel']); b.box((XP, y, ZP - .38), (.9, .34, .16), C['steel']); o = b.build('fx'); par(o, y); fx.append(o); L = 2.6 if abs(y) < 7 else .9; b = B(); [b.cyl((XP + s_ * (L - .15), y, -.3), (XP + s_ * (L - .15), y, ZP - .55), .13, C['galv'] if 'galv' in C else M['galv'], 12) for s_ in (-1, 1)]; b.box((XP, y, ZP - .50), (2 * L + .3, .30, .20), M['galv']); o = b.build('bm', None, .02); par(o, y); bm.append(o); b = B(); b.box((0, 0, -.33), (.62, .46, .12), C['yellow']); b.box((0, 0, -.22), (.30, .40, .16), C['yellow']); shoes.append(b.build('sh'))
    R_ = .30; yy = np.linspace(YL + .02, -.02, 40); pA = tube('pA', np.stack([0 * yy + XP, yy, 0 * yy + ZP], -1), R_, M['galv'], 20); yy = np.linspace(.02, YH - .02, 40); pB = tube('pB', np.stack([0 * yy + XP, yy, 0 * yy + ZP], -1), R_, M['galv'], 20); yy = np.linspace(YL + .02, YH - .02, 90); pz = Soft(tube('pz', np.stack([0 * yy + XP, yy, 0 * yy + ZP], -1), R_, M['galv'], 20))
    rd = []
    for k, (y0, y1) in enumerate(((YL, -.01), (.01, YH))): o = slab(f'rd{k}', y0, y1, -.04, .035, 'asph', -1.1, -2.7); par(o, y0 + .1); b = B(); [b.box((-1.9, y, .045), (.13, .8, .02), C['line']) for y in np.arange(y0 + .7, y1 - .3, 1.75)]; q = b.build('dl'); par(q, y0 + .1); rd.append(o)
    van = [toycar('va', '#e4472e'), toycar('vb', '#f1e3c6', True)]; G1.plants('f -9.6 -8.8 1.2, f -10.8 -6.0 1.0, f -8.8 -3.2 .9, s -7.8 -9.8 .8, f -11.6 -2.0 1.2') if False else None
    for q in ('f -9.8 -8.8 1.2', 'f -11.0 -6.0 1.0', 'f -9.2 -3.4 .9', 's -8.4 -9.8 .8', 'f -11.8 -1.8 1.2', 's -3.6 -7.4 .7', 'f -9.6 3.0 1.0', 'f -11.2 5.2 1.2', 'f -9.4 8.2 1.1', 's -8.4 6.2 .8', 'f -11.6 9.4 1.0', 's -3.8 8.0 .8'):
        n0 = set(bpy.data.objects) if 'bpy' in globals() else None; k, x, y, z = q.split(); o = plant(k, float(x), float(y), 0., float(z)); par(o, float(y)) if o is not None and hasattr(o, 'parent') else None


def px(y): return (zig(y) if hk_z() else 0 * np.asarray(y, float)) - (shift() + sl()) * sms(-7.6, 7.6, y)
def hk_z(): return HK(.55) or (not HK() and ON('zig-.7'))
def sl(): return 0.
def pose(t):
    d = shift(); q = .06 if (ON('jump', 'jump+1.2') or ON('big', 'big+1.5')) and not HK() else 0; w = q * math.sin(t * 46); G1.o.location = (0, w, 0); G2.o.location = (-d, w, .10 * d / DM)
    mode = 'beam' if HK(.55) or (not HK() and ON('beam-.55')) else 'fix'
    for a, b in zip(fx, bm): vis(a, mode == 'fix'); vis(b, mode == 'beam')
    sn = 0 if mode == 'beam' or HK() else 1. if ON('jump+.25') else 0.; vis(pA, mode == 'fix'); vis(pB, mode == 'fix'); vis(pz.o, mode == 'beam'); pB.location = (-d, 0, .10 * d / DM); pA.rotation_euler.x = 0
    kz = 1. if HK(.55) else Z('zig-.5', 1.0) if not HK() and ON('zig-.6') else 0.; wob = .75 * math.sin((t - T_('slide')) * 2.2) * FD('slide', 'slide+2.6', .5, .5) if not HK() else 0.; f = lambda y: kz * zig(y) - d * sms(-7.6, 7.6, y) + wob * np.exp(-((np.asarray(y, float) + 1.5) / 3.6) ** 2)
    pz.move(lambda V: np.column_stack([V[:, 0] + f(V[:, 1]), V[:, 1], V[:, 2] + .10 * d / DM * sms(-7.6, 7.6, V[:, 1])]))
    for o, y in zip(shoes, SY): vis(o, mode == 'beam'); o.location = (XP + float(f(np.array([y]))[0]), y + w, ZP + .10 * d / DM * float(sms(-7.6, 7.6, y))); o.rotation_euler.z = 0
    for i, o in enumerate(van): u = ((t * 1.7 + 9 * i) % 20) - 10; stop = d > .3; y = [-5.6, 5.4][i] if stop or True else u; o.location = (-1.6 - (d if y > 0 else 0), y, .04); o.rotation_euler.z = math.pi / 2; o.scale = (.62,) * 3


def overlay(p):
    t = p.t; a = FD('fault', 'snap-.4'); p.line(p.px([(x, 0, .05) for x in np.linspace(-.1, -W + .3, 20)]), RED, 9, a, (24, 14)); p.tag('fault', p.px([(-11.2, 0, 1.2)])[0], a, T_('fault')) if a > 0 else None
    A = lambda y, x0, x1, a, col=RED, w=20: p.arrow(p.px([(x0, y, .4)])[0], p.px([(x1, y, .4)])[0], col, w, a)
    a = FD('stress', 'jump+1.4'); (A(-5.2, -8.4, -6.6, a), A(5.2, -6.6, -8.4, a)) if a > 0 else None
    if ON('jump') and not HK(): a = FD('jump+1.0', 'snap-.3'); q0, q1 = p.px([(-.05, .35, .1)])[0], p.px([(-shift(), .35, .1)])[0]; p.arrow((q0 + q1) / 2, q0, RED, 10, a, 2.2); p.arrow((q0 + q1) / 2, q1, RED, 10, a, 2.2); p.tag('move', (q0 + q1) / 2 + np.array([120, 26]), a, T_('jump+1.0'))
    a = FD('snap', 'beam-.6'); c = p.px([(XP - shift() / 2, 0, ZP)])[0] if ON('rew') else None
    if a > 0:
        for (x, y) in ((XP, -.1), (XP - DM, .1)): p.ring((x, y, ZP), a, 46, RED, 9)
        r = np.random.default_rng(5); [p.dot(p.px([(XP - DM * (k % 2) + .3 * r.normal(), (.2 if k % 2 else -.2) + .3 * r.normal(), ZP - ((t * 1.5 + r.random()) % 1) * ZP)])[0], 8, NAVY, a, 2) for k in range(22)]; p.tag('snap', c + np.array([0, -120]), a, T_('snap'))
    a = FD('beam+.4', 'zig-.8')
    if a > 0: p.label('beam', (XP + 2.0, -1.5, ZP - .5), p.px([(XP + 2.0, -1.5, ZP - .5)])[0] + np.array([60, 210]), a, T_('beam+.4')); a2 = FD('shoe', 'zig-.8'); p.label('shoe', (XP, -1.5, ZP - .3), p.px([(XP, -1.5, ZP)])[0] + np.array([-190, -230]), a2, T_('shoe')) if a2 > 0 else None
    a = FD('zig+.6', 'big-.2'); y = np.linspace(-8.2, 8.2, 60); p.curve(p.px([(XP + 1.6 + zig(v), v, ZP + .2) for v in y]), GR, 12, a, 0) if a > 0 else None; p.tag('zig', p.px([(XP + 3.4, -5.0, ZP)])[0], a, T_('zig+.6')) if a > 0 else None
    a = FD('big-.4', 'end-.1'); p.tag('date', p.px([(-11.6, 0, 1.6)])[0], a, T_('big-.4')) if a > 0 else None; a = FD('held', 'end-.1'); p.tag('held', p.px([(-1.0, -4.6, 1.4)])[0], a, T_('held')) if a > 0 else None
    if ON('big') and not HK(): a = FD('big', 'end-.1'); (A(-5.2, -9.4, -7.6, a), A(5.2, -7.8, -9.6, a)) if a > 0 else None
