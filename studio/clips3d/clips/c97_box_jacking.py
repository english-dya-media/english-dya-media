"""Box jacking under a railway: box cast beside the tracks, rails tied to beams, jacks push, soil dug in small steps behind a steel edge, slow trains and sensors."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *
else: from ov import *
FILE = '97_bridge_under_running_trains'; SEED = 97; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -12.0, 10.6, 12.4, -5.6; HB = 4.6; Z0, Z1 = -.55, 3.55; TS, TB, CL, CR = -2.0, -2.9, -1.9, 4.3; LB = 6.6; S0, S1 = -10.2, -2.0
def emb(y): y = np.asarray(y, float); return np.clip(np.minimum((y - TB) / (CL - TB) * HB, (8.6 - y) / (8.6 - CR) * HB), 0, HB)
LABELS = dict(box=('Concrete box', 'navy'), slab=('Greasy slab', ''), beams=('Steel beams hold the rails', 'or'), jack=('Jacks', 'navy'), tons=('Over 1000 tons', 'red'), edge=('Steel edge', 'navy'), dig=('Dig only a little', 'gr'), stay=('Soil stays in place', 'gr'), slowt=('Slow trains', 'or'), sens=('Sensors on the rails', 'gr'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (-.8, .9, 21.4), (-6.2, .9, 11.6), (1.2, 2.2, 10.6), top=[(-3, 0, 8.6)], cy=1070)
    t = hook(s, "Trains run all day long. | And under the tracks, | a whole bridge slides into place.", 'A bridge under<br>running trains')
    t = beat(s, t, 'Step 1', 'Build it next to the tracks', "The concrete box is built next to the railway, | on a smooth, greasy slab. | No train is in the way.", 'C', box=(0, 0), slab=(1, 0)); t = max(t, s.E['slab'] + 1.9)
    t = beat(s, t, 'Step 2', 'Hold the rails', "Before it moves, the rails are tied to long steel beams, | so they can't sag.", 'D', beams=(0, .6)); t = max(t, s.E['beams'] + 2.2)
    t = beat(s, t, 'Step 3', 'Push', "Then strong jacks push the box, | one or two meters a day. | It weighs more than a thousand tons.", 'B', jack=(0, -.1), tons=(2, 0)); t = max(t, s.E['tons'] + 1.9)
    t = beat(s, t, 'In front', 'Dig only a little', "In front, the digger takes out a little soil at a time. | The steel edge always stays in the ground, | so the bank can't fall in.", 'D', dig=(0, .2), edge=(1, 0), stay=(2, 0)); t = max(t, s.E['stay'] + 1.9)
    t = beat(s, t, 'All this time', 'Trains keep running', "The trains keep running, just slower. | And sensors watch the rails, day and night.", 'B', slowt=(0, .3), sens=(1, 0)); t = max(t, s.E['sens'] + 2.2)
    close(s, t, "A few days later, a road goes under the railway. | And the trains never stopped.", 'And the trains<br>never stopped')
    pops(s, 'box slab beams jack tons dig edge stay slowt sens'); s.sound('rumble', .6, 2.6, .30); s.sound('rumble', s.E['jack'], 3.6, .34, 3); s.sound('rumble', s.E['dig'], 2.4, .28); s.sound('rumble', s.E['slowt'], 3.0, .34)


def adv():                                                                            # 0 = on the casting slab, 1 = in place under the tracks
    if HK(1.2): return 1 - Z('rew', .9)
    return (.30 * Z('jack', 3.2) if ON('jack') else 0.) + (.34 * Z('dig', 4.6) if ON('dig') else 0.) + (.36 * Z('slowt', 4.4) if ON('slowt') else 0.)
def nose(): return S0 + LB + (CR + 1.1 - S0 - LB) * adv()


def build():
    global G, box, shoe, bm, tr, jb, jr, ex, ppl, sn, back, car, sl, rd
    ys = np.unique(np.concatenate([grid(YL, (TB,), (CL,), (CR,), YH, step=.5), np.arange(TB, 8.6, .16)])); G = Ground(ys, W, [lambda y: -1.1 + .08 * np.sin(y * .7), lambda y: -3.6 + .1 * np.sin(y * .5)], ['soil2', 'clay2', 'rock'], ZB, surf=emb, skin=.10, tops=['grass', 'soil2', 'gravel', 'conc2'], topm=lambda x, y: np.where((y > CL + .6) & (y < CR - .6), 2, 0)); G.stones(24, lambda y, z: -4 < y < 7 and Z0 - .6 < z < Z1 + .6, (.10, .26), z1=-.6)
    b = B(); x0, x1, t_ = .02, -7.2, .55; h = Z1 - Z0; b.box(((x0 + x1) / 2, LB / 2, t_ / 2), (x0 - x1, LB, t_), C['conc']).box(((x0 + x1) / 2, LB / 2, h - t_ / 2), (x0 - x1, LB, t_), C['conc']).box((x1 + t_ / 2, LB / 2, h / 2), (t_, LB, h - .02), C['conc2']); box = b.build('box', None, .02); shoe = B(); [shoe.prism([(0, z), (.95, z + sg * .0), (0, z + sg * .30)], x1 - .05, x0 + .02, C['steel']) if False else None for z, sg in ()]; shoe = shoe.box((-3.6, .35, h - .06), (7.3, .75, .14), C['steel']).box((-3.6, .22, .06), (7.3, .48, .14), C['steel']).box((-7.2, .30, h / 2), (.16, .62, h), C['steel']).build('shoe')
    sl = slab('sl', S0 - 1.2, S1 + .1, Z0 - .5, Z0, 'conc2', .015, -8.4); back = slab('bk', S0 - 1.55, S0 - 1.2, Z0 - .5, Z0 + 2.7, 'conc', .02, -8.4); jb = [B().cyl((x, 0, .75), (x, .85, .75), .24, C['yellow'], 18).build(f'jb{i}', None, .02) for i, x in enumerate((-.35, -2.5, -4.7, -6.8))]; jr = [rod(f'jr{i}', .13, C['steel'], 12) for i in range(4)]
    b = B(); yr = (0., 2.6); [b.box((-W / 2 + .02, y + s * 1.02, HB + .50), (W, .16, .34), M['orange']) for y in yr for s in (-1, 1)]; [b.box((-.6 - 1.4 * k, 1.3, HB + .24), (.16, 5.4, .16), M['orange']) for k in range(9)]; bm = b.build('bm'); [rails(f'rl{i}', y, W, HB + .02) for i, y in enumerate(yr)]; tr = [Train(3, '#d8432e', 'x', 5.0), Train(3, '#2f7fc4', 'x', 5.0)]
    ex = Excavator('ex', M['yellow']); ppl = people(4); sn = [B().box((0, 0, .12), (.22, .22, .24), C['green']).build(f'sn{i}', None, .03) for i in range(6)]; car = toycar('cr', '#f2b531'); G.plants('f -10.4 8.8 1.0, a -10.0 -10.2 1.0, s -9.6 -8.6 .8'); rd = slab('rd', YL + .02, YH - .02, Z0 + .52, Z0 + .60, 'asph', .03, -6.6)


def pose(t):
    nz = nose(); bx = nz - LB; y = G.y_; base = np.where((y > S0 - 1.55) & (y < S1), Z0 - .5, emb(y)); T = np.where(y < TB + .01, np.where((y > S0 - 1.56), Z0 - .5, 0.), emb(y)); cutl = nz + .55; T = np.where((y >= TB) & (y < S1), np.minimum(T, np.where(y < cutl, 9, 9)), T); end = HK(.35) or (ON('end') and adv() > .98)
    op = (y > TB - .3) & (y < cutl) & (emb(y) > Z1 + .02); low = (y > TB - .3) & (y < cutl) & (emb(y) <= Z1 + .03); T = np.where(low, Z0, T); T = np.where((y >= 6.0) & end, np.minimum(T, np.where(y > cutl - .1, Z0, T)), T) if end else T
    G.cut(T, gap=(np.where(op, Z1, Z0), np.where(op, Z0, Z0)), key=(round(nz, 2), end), topm=(lambda x, yy: np.where((yy > CL + .6) & (yy < CR - .6), 2, np.where((yy > YL) & (yy < TB + .4), 1 if not end else 0, 0))))
    q = 1. if HK() else (POP('box-.6', .7) if ON('box-.6') else 0.); vis(box, q > .01); box.location = (0, bx, Z0); box.scale.z = max(.02, min(1, q)); shoe.location = (0, nz, Z0); vis(shoe, q > .9 and not end); b_ = 1. if HK(.35) else (Z('beams-.2', .8) if ON('beams-.2', 'end+.1') else 0.); vis(bm, b_ > .02); bm.location.z = 1.6 * (1 - b_)
    jk = q > .9 and not end
    for i, (o, r_) in enumerate(zip(jb, jr)): vis(o, jk); o.location = (0, S0 - 1.2, Z0); x = (-.35, -2.5, -4.7, -6.8)[i]; bar(r_, (x, S0 - .5, Z0 + .75), (x, max(S0 - .35, bx), Z0 + .75), jk)
    v = 4.6 if not ON('beams-.5') or HK() else (2.0 if not ON('end') else 4.2); u = (3.0 + v * 0 + 4.2 * min(t, T_('beams-.5')) + 2.2 * max(0, t - T_('beams-.5'))); tr[0].at(-W - 1 + (u % 34), 0., HB + .36, -W, 0., 1.); tr[1].at(-W - 1 + ((u * .8 + 17) % 34), 2.6, HB + .36, -W, 0., 1.)
    vis(sl, not end); vis(back, not end); vis(rd, end); k = IO('dig-.4', 'slowt-.6') if ON('dig-.4', 'slowt-.4') else 0.
    if ex is not None: digging(ex, -3.4, nz - 3.4, Z0 + .55, math.pi / 2, max(0., t - T_('dig')) / 2.0, 1, .50 * k)
    put(ppl[0], -1.4, S0 - .55, Z0 - .0, .6, 1. if jk else 0.); put(ppl[1], -1.2, bx + 2.2, Z0 + .55, .3, 1. if jk else 0.); put(ppl[2], -2.0, 5.2, float(emb(5.2)) if not end else HB * .0 + float(emb(5.2)), -.6, 1.); put(ppl[3], -3.6, -11.2, 0, .8, 1.)
    for i, o in enumerate(sn): put(o, -1.2 - 3.6 * (i // 2), (-1.35, 3.95)[i % 2], HB, 0, POP(f'sens+{.12 * i:.2f}') if ON('sens', 'end+.4') else 0.)
    vis(car, end); car.location = (-3.2, YL + 1.6 + ((t if HK() else NOW[0] - T_('end')) * 3.0) % 17.4, Z0 + .60); car.rotation_euler.z = math.pi / 2; grow(car, 1. if end else 0.)


def overlay(p):
    t = p.t; X = .10; nz = nose(); p.tg('box', (S0 + LB / 2, 4.5), 'box', 'beams-.8'); p.tg('slab', (S0 + LB / 2, -2.0), 'slab', 'beams-.8'); p.lab('beams', (-.6, 3.6, HB + .5), (3.6, 7.6), 'beams', 'jack-.9'); f = FD('jack', 'dig-.9')
    if f > 0: p.arrow(p.S(S0 - .7, Z0 + 2.6, X)[0], p.S(S0 + 1.6, Z0 + 2.6, X)[0], RED, 30, f)
    p.tg('jack', (S0 + .2, -2.2), 'jack+.2', 'dig-.9'); p.tg('tons', (nz - LB / 2, Z1 + 1.1), 'tons', 'dig-.9'); p.tg('dig', (nz - 3.0, -2.2), 'dig+.3', 'slowt-.9'); p.lab('edge', (.1, nz + .4, Z1 - .05), (nz + 2.4, 1.2), 'edge', 'slowt-.9'); f = FD('stay', 'slowt-.9')
    if f > 0: p.poly(p.S([nz + .8, nz + 3.0, nz + 3.0, nz + .8], [Z0 + .1, Z0 + .1, Z1 + .2, Z1 + .2], X), GR, .22, GR, 6, f, (16, 11))
    p.tg('stay', (nz + 1.8, -1.6), 'stay+.2', 'slowt-.9'); p.tg('slowt', (-3.4, 7.4), 'slowt+.2', 'end+.2'); p.lab('sens', (-1.2, 3.95, HB + .2), (6.6, 6.6), 'sens+.2', 'end+.2')
