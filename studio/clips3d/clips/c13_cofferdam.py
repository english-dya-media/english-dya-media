"""How do you build in a river? Sheet-pile cofferdam, concrete plug, pumping, frames, pier."""
from base import *
if SIDE == '3d': import kit2; from kit2 import *
else: from ov import *
FILE = '13_cofferdam'; SEED = 13; FLOOR = -4.; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB, R0, XB = -11., 11., 13.4, -12.8, 3.5, -7.0; BED, EXC, PLUG, FOOT = -4.0, -6.4, -5.3, -4.25; TOPS, TIP = 1.1, -9.2; LV = [-.75, -2.75]
bed = lambda y: np.interp(np.abs(y), [0, 7.4, 8.4, 9.9, 10.4, 12], [BED, BED, BED + .5, .55, .8, .8]); l1 = lambda y: -7.7 + .2 * np.sin(np.asarray(y) * .7 + 1)
LABELS = dict(sheet=('Steel sheets', 'navy'), cof=('Cofferdam', 'navy'), mud=('Soft mud out', 'or'), plug=('Concrete plug', ''), push=('River pushes', 'blue'), frame=('Steel frame', 'or'), foot=('Footing', ''), dry=('Dry', 'gr'), riv=('River', 'blue'))


def timeline(s):
    s.shot('A', (-6, 0, -3), 30, 36, 21); s.shot('B', (0, 0, -2.9), 21.6, 14, 14); s.shot('C', (0, 0, -3.1), 15.4, 12, 11)
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (.8, ZB)], 34, 1060)
    t = s.say("This bridge pier stands on the riverbed. | It was built completely dry.", .5); s.head('', 'How do you build<br>in a river?', 0, t + .2)
    s.ev(rew=t + .2); c = s.move('B', t + .2, 1.15); s.head('Step 1', 'A ring of steel', c - .3); t = s.say("First, steel sheets are driven into the riverbed, | each one locked into the next.", c - .1); s.ev(sheet=s.cut(0) - .1); t = s.say("They close a ring in the water. | Engineers call it a cofferdam.", t + .4); s.ev(ring=s.cut(1)); s.heads[-1][3] = t + .3
    s.head('Step 2', 'Seal the bottom', t + .4); t = s.say("Inside, the soft mud is dug out, | and a thick concrete plug is poured underwater.", t + .45); s.ev(mud=s.cut(0) + .1, plug=s.cut(1) + .1); s.heads[-1][3] = t + .3
    c = s.move('C', t + .25, 1.0); s.head('Step 3', 'Pump it dry', c - .5); t = s.say("Now pump the water out. | The river pushes in from all sides, | so steel frames hold the ring open.", c - .35); s.ev(pump=s.cut(0) + .3, push=s.cut(1), frame=s.cut(2) - .1); s.heads[-1][3] = t + .3
    s.head('Step 4', 'Build below the river', t + .4); t = s.say("Down here, the crew builds the footing | and the pier, | in dry air, | below the water.", t + .45); s.ev(men=s.cut(0) - .1, foot=s.cut(0) + .7, pier=s.cut(1), dry=s.cut(2)); s.heads[-1][3] = t + .5
    c = s.move('B', t + .5, 1.0); s.head('Step 5', 'Give the river back', c - .4); t = s.say("Once the pier stands above the river, | let the water back in, | and pull the sheets.", c - .3); s.ev(back=s.cut(1) - .1, pull=s.cut(2)); s.heads[-1][3] = t + .6
    c = s.move('A', t + .6, 1.2); s.ev(end=c - .9); s.head('', 'A dry hole<br>in a river', c - .3); t = s.say("For a few months, | there was a dry hole in the river.", c - .25, False); s.end = t + 1.7
    s.sound('drill', s.E['sheet'], 2.8, -39); s.sound('water', s.E['mud'], 1.6, -43); s.sound('water', s.E['pump'], 3.2, -40); s.sound('water', s.E['back'], 1.8, -37)
    for k in ('ring', 'plug', 'frame', 'foot', 'pier'): s.sound('pop', s.E[k], 620, -30)


def lev(t):
    """Water level inside the ring."""
    if t < E['pump']: return 0.
    return PLUG * ez(t, E['pump'], 2.4) * (1 - ez(t, E['back'], 1.3))
def digz(t): return ez(t, E['mud'], 1.3) * (1 - ez(t, E['back'] - .6, .6)) * (t > E['rew'] + 1)
def built(t): return 1 - ez(t, E['rew'], .6) if t < E['rew'] + 1 else None


def build():
    global sec, ys, wL, wR, wB, wI, sheets, ham, crane, brg, plug, foot, pier, deck, frames, men, cars, hose, gst, mudh
    ys = grid(YL, -9.9, -7.4, (-R0,), (R0,), 7.4, 9.9, YH, step=.45); mt = [C['sand2'], C['sand'], C['clay']]; sec = Sec('ground', ys, crv(bed(ys)), mt, [C['sand2'], C['grass'], C['fill']], topm, W=W, amp=0., seed=5, xs=list(np.arange(0, -XB - .1, .7)) + [-XB, -XB + .02] + list(np.arange(-XB + .7, W, .8)) + [W])
    def water(n, y0, y1, x0, w): y = np.unique(np.round(np.concatenate([ys[(ys > y0) & (ys < y1)], [y0, y1]]), 4)); return Sec(n, y, [0 * y, np.minimum(bed(y) - .06, -.01)], [C['water']], [C['water']], None, W=w, amp=.05, seed=3, x0=x0, step=.5)
    wL, wR, wB, wI = water('wL', -9.6, -R0, -.006, W - .02), water('wR', R0, 9.6, -.006, W - .02), water('wB', -R0, R0, XB, W + XB - .02), water('wI', -R0, R0, -.006, -XB - .006)
    sheets = []; me = [B().box((0, 0, 0), (.98, .15, TOPS - TIP), C[m]).mesh('sh' + m) for m in ('navy', 'steel')]
    P = [(-.45 - 1.0 * k, -R0, 0) for k in range(7)] + [(XB, -R0 + .5 + 1.0 * k, 1) for k in range(7)] + [(-6.45 + 1.0 * k, R0, 0) for k in range(7)]
    for k, (x, y, q) in enumerate(P): o = add('sheet', me[k % 2]); d = .055 * (1 if k % 2 else -1); o.location = (x + (d if q else 0), y + (0 if q else d), 0); o.rotation_euler.z = q * math.pi / 2; sheets.append(o)
    ham = B().box((0, 0, 0), (.7, .8, 1.0), M['orange']).box((0, 0, -.55), (.4, .5, .3), M['dark']).build('ham', None, .04); crane = Crane('cr', M['yellow'], 9.5, 66); brg = barge('barge', 9.5, 4.6)
    plug = B().box((XB / 2 + .02, 0, .5), (-XB - .06, 2 * R0 - .2, 1.), C['conc2']).build('plug'); plug.location.z = EXC; foot = B().box((-2.9, 0, .5), (5.9, 4.4, 1.), C['conc']).build('foot'); foot.location = (.05, 0, PLUG); b = B(); b.box((-2.5, 0, .5), (5.0, 1.7, 1.), C['conc']); pier = b.build('pier'); pier.location = (.06, 0, FOOT); b = B(); b.box((-2.5, 0, 3.55), (5.6, 3.2, .7), C['conc2'])
    b.box((-2.9, 0, 4.25), (5.2, YH - YL, .7), C['conc']); b.box((-2.9, 0, 4.62), (4.9, YH - YL, .06), C['asph']); [b.box((x, 0, 4.85), (.16, YH - YL, .6), C['conc2']) for x in (-.38, -5.42)]; [b.box((-2.9, YL + 1.2 + 2.8 * k, 4.665), (.13, 1.5, .03), C['line']) for k in range(8)]; deck = b.build('deck'); frames = []
    for z in LV:
        b = B(); [b.cyl((x, -R0 + .3, 0), (x, R0 - .3, 0), .17, C['yellow'], 16) for x in (-.35, -3.5, -6.5)]; [b.box((XB / 2, s_ * (R0 - .24), 0), (-XB - .2, .26, .40), C['yellow']) for s_ in (-1, 1)]; o = b.build('frame'); o.location.z = z; frames.append(o)
    men = [worker(f'm{k}', k) for k in range(3)]; cars = [toycar('c1', '#e8452f'), toycar('c2', '#f7f7f4', True)]; hose = tube('hose', rug([(-1.2, 2.7, -5.1), (-1.2, 2.75, -2.), (-1.2, 2.9, .9), (-1.2, 3.6, 1.75), (-1.2, 4.6, 1.3), (-1.2, 5.0, .45)], 40), .13, 'blue')
    for x, y, k, s_ in ((-10.6, -10.4, 'c', .6), (-6.4, -10.5, 'a', .55), (-2.2, -10.6, 's', .7), (-10.8, 10.4, 'b', .7), (-3.0, 10.6, 'f', .55), (-7.2, 10.5, 't', .7)): plant(k, x, y, .8, s_)
    gst = stones(44, YL + .3, YH - .3, ZB + .5, BED - .5, lambda y, z: abs(z - float(l1(y))) > .3 and not (abs(y) < R0 + .4 and z > EXC - .3) and abs(abs(y) - R0) > .5, None, (.14, .40), .9)


def crv(T): return [T, np.minimum(T, np.minimum(bed(ys) - 1.2, T)), np.minimum(T, l1(ys)), np.full(len(ys), ZB)]
def topm(x, y): return np.where(np.abs(y) > 10.0, 1, 0)


def pose(t):
    d = digz(t); z_ = mix(BED, EXC, d); hook = built(t)
    if round(d, 4) != getattr(sec, 'key', None):
        sec.key = round(d, 4); b0 = bed(ys); in_ = np.abs(ys) < R0; T = np.where(in_, z_, b0); dz = np.repeat(b0[None], sec.nx, 0); m = sec.xs > XB - .01; dz[m] = T; c = crv(T); c[0] = np.zeros(len(ys)); sec.set(c, dz=dz)
    L = lev(t); pl = ez(t, E['plug'], 1.0) if t > E['rew'] + 1 else 0.; done = t > E['back'] - .1; k = round(L, 3), round(z_, 3), round(pl, 3)
    if k != getattr(wI, 'key', None): wI.key = k; y = wI.ys; bt = mix(z_, PLUG, pl) if d > .5 else z_; wI.set([np.full(len(y), max(L, bt + .01)), np.full(len(y), bt)])
    vis(wI.o, L > PLUG + .03)
    n = len(sheets); cur = None
    for i, o in enumerate(sheets):
        a = E['sheet'] + .125 * i; u = ez(t, a, .5); up = ez(t, E['pull'] + .04 * (n - 1 - i), .8); on = a < t and up < .995; vis(o, on); s_ = 1 - ez(t, E['pull'] + .04 * (n - 1 - i) + .5, .3); o.location.z = mix(3.0, (TOPS + TIP) / 2, u) + 11 * up; o.scale = (max(s_, .01),) * 3
        if a < t < a + .125 or (i == n - 1 and a < t < a + .5): cur = o
    kc = inout(t, E['sheet'] - .5, E['mud'] - .2, .4, .35); vis(brg, kc > .02); brg.scale = (max(kc, .02),) * 3; brg.location = (-10.1, 0, -.35 + .03 * math.sin(t * 1.7)); brg.rotation_euler.z = math.pi / 2; crane.pose(-10.4, -.8 if cur is None else mix(-1.6, 1.6, c01((t - E['sheet']) / 2.9)), .82, 0, kc * .74)
    vis(ham, cur is not None or (kc > .9 and t < E['sheet'])); q = Vector((cur.location.x, cur.location.y, cur.location.z + (TOPS - TIP) / 2 + .6)) if cur is not None else Vector((-4.5, 0, 6.)); ham.location = q; crane.hang(q + Vector((0, 0, .5)), cur is not None)
    vis(plug, pl > .01 or hook is not None); plug.scale.z = max(.01, (PLUG - EXC) * (pl if hook is None else 1)); plug.scale.x = 1; vis(plug, (pl > .01 and hook is None) or (hook or 0) > .02)
    f = ez(t, E['foot'], .8) if hook is None else hook; p = ez(t, E['pier'], 1.5) if hook is None else hook; vis(foot, f > .01); foot.scale.z = max(.01, (FOOT - PLUG) * f); vis(pier, p > .01); pier.scale.z = max(.01, (3.35 - FOOT) * p)
    g = pop(t, E['pull'] + .75, .5) if hook is None else 1 - ez(t, E['rew'] - .1, .5); vis(deck, g > .02); deck.scale = (1, max(.02, g), 1)
    for i, o in enumerate(frames): g = pop(t, E['frame'] + .25 * i, .4) * (1 - ez(t, E['back'] - .5, .35)); vis(o, g > .02); o.scale = (1, max(.02, min(1, g)), 1)
    for i, (o, x, y) in enumerate(zip(men, (-.9, -1.4, -5.6), (-2.75, 2.6, -2.5))): kit.grow(o, 1.1 * inout(t, E['men'] + .15 * i, E['back'] - .6, .35, .3)); o.location = (x, y, PLUG + .02); o.rotation_euler.z = (.5, 2.6, -.6)[i]
    kit.grow(hose, inout(t, E['pump'] - .3, E['back'] - .4, .35, .3))
    for o, v, x, y0 in ((cars[0], 1, -1.9, -8.), (cars[1], -1, -4.0, 5.)): y = y0 + 1.7 * v * ((t if hook is not None else t - E['end'] + .8) % 9); e = abs(y) - (YH - 2.6); o.location = (x, y, 4.68); o.rotation_euler.z = v * math.pi / 2; kit.grow(o, (1 - c01(e / .7)) * ((1 - ez(t, E['rew'] - .15, .3)) if hook is not None else ez(t, E['end'] + .1, .4)))


def overlay(p):
    t = p.t; L = lev(t)
    p.tg('riv', (-7.0, -1.9), E['sheet'] - .5, E['pump'] - .2); p.lab('sheet', (.1, -R0, -5.6), (-8.0, -6.6), E['sheet'] + .5, E['ring'] + .1); p.lab('cof', (-3.4, R0, 1.0), (7.0, 3.1), E['ring'] + .05, E['mud'] + .1)
    p.lab('mud', (.05, .6, -5.4), (6.6, -6.2), E['mud'] + .2, E['plug']); p.lab('plug', (.08, 1.2, EXC + .5), (6.6, -8.4), E['plug'] + .4, E['pump'] + .8)
    a, b = E['push'] - .1, E['men'] + .1
    for z in (-.8, -1.8, -2.8, -3.7): w = .5 + .33 * -z; [p.ar((s_ * (R0 + .25 + w), z), (s_ * (R0 + .12), z), a, b, NAVY, 13) for s_ in (-1, 1)]
    p.tg('push', (-5.3, .75), a + .1, b); p.lab('frame', (-.35, 1.2, LV[0]), (2.2, 2.2), E['frame'] + .35, E['men'] + .2)
    f = fade(t, E['pump'] + .3, E['men'] + .5); q = p.S([4.95, 5.0, 5.05], [.4, .2, .02], -1.2); p.flow(p.S([4.92, 5.0, 5.04, 5.05], [.62, .35, .12, .0], -1.2), 5, 1.6, 6, BLUE, f)
    p.lab('foot', (.12, 1.7, -4.8), (5.2, -6.4), E['foot'] + .45, E['back'] - .5); p.tg('dry', (-1.95, -1.75), E['dry'], E['back'] - .3)
