"""Cross passage between two metro tunnels: escape way, wet sand behind the lining, ground freezing, digging through the frozen ground with sprayed concrete, lining and doors, thaw."""
from base import *
if SIDE == '3d': import kit3; from kit3 import *; C['frz'] = flat('c_frz', '#bfe3f2', .5, .10, 1.4, 0, .2, 4.)
else: from ov import *
FILE = '126_the_door_between_two_tunnels'; SEED = 126; FLOOR = -.6; TITLE_FRONT = True; TOPFADE = (312, 392)
YL, YH, W, ZB = -10.4, 10.4, 12.4, -10.2; YT, RT, ZT = 5.4, 2.35, -5.0; YE = YT - RT * .955; Z0, Z1 = ZT - 1.10, ZT + .95; XP = -2.0; FY = [ZT + 1.55, ZT + 2.05, ZT - 1.65, ZT - 2.15]
ICE = (.72, .90, .98)
LABELS = dict(fire=('Fire', 'red'), out=('A way out', 'gr'), sand=('Wet sand', 'blue'), flood=('It all pours in', 'red'), pipe=('Pipes at -30 °C', 'blue'), ice=('A wall of ice', 'blue'), dig=('One meter at a time', 'or'), spray=('Sprayed concrete', 'navy'), door=('Fire door', 'red'), thaw=('Now it may melt', 'blue'))


def timeline(s):
    shots(s, (YL, YH, W, ZB), (0, -3.6, 20.4), (0, -5.0, 9.6), top=[(-4, 0, 2.4)], cy=1080, el=27)
    t = hook(s, "Between these two metro tunnels, there's a small door. | One day, it could save your life. | How do you build it, down in the wet ground?", 'The door between<br>two tunnels')
    t = beat(s, t, 'What is it for?', 'A way out', "If there's a fire in one tunnel, | people walk over into the other one. | So there's a passage every few hundred meters.", 'B', fire=(0, .4), out=(1, 0)); t = max(t, s.E['out'] + 3.4)
    t = beat(s, t, 'The danger', 'Behind the wall', "To build it, someone has to cut a hole into the tunnel. | But behind the wall, there's wet sand. | It would all pour in.", 'C', hole=(0, .8), sand=(1, .3), flood=(2, -.2)); t = max(t, s.E['flood'] + 2.4)
    t = beat(s, t, 'The trick', 'Freeze it first', "So first, the ground gets frozen. | Cold liquid runs through thin pipes, at minus thirty degrees. | After some weeks, there's a thick wall of ice.", pipe=(0, .3), ice=(1, .8)); t = max(t, s.E['ice'] + 4.2)
    t = beat(s, t, 'Then', 'Through the ice', "Now they can open the wall, | and dig through, one meter at a time. | Sprayed concrete holds it.", dig=(1, -.3), spray=(2, 0)); t = max(t, s.E['dig'] + 5.4)
    t = beat(s, t, 'At the end', 'Two doors', "Then come the final walls, and two fire doors. | Only now may the ice melt.", 'B', door=(0, .8), thaw=(1, .2)); t = max(t, s.E['thaw'] + 2.8)
    close(s, t, "You ride past it every day, and never notice. | Hopefully, you'll never need it.", 'Hopefully,<br>you never need it')
    pops(s, 'fire out sand flood pipe ice dig spray door thaw'); s.sound('rumble', s.E['fire'], 1.6, .40); s.sound('water', s.E['flood'], 2.6, .50); s.sound('water', s.E['pipe'], 2.6, .20); s.sound('drill', s.E['dig'], 3.0, .30); s.sound('water', s.E['thaw'], 2.0, .20)


def passk():
    """(left end, right end) of the open passage."""
    if HK(.5): return -YE, YE
    if ON('hole-1.6') and not ON('pipe-.5'): h = Z('hole', .7) if ON('hole') else 0.; return (-YE, -YE + .7 * h) if h > .02 else (0., 0.)
    if ON('dig-1.0'): d = Z('dig-.8', .7) if ON('dig-.8') else 0.; e = c01((NOW[0] - T_('dig')) / 4.6) if ON('dig') else 0.; return -YE, mix(-YE + .7 * d, YE, e)
    if ON('hole-1.6'): return 0., 0.
    k = 1 - (Z('hole-2.0', .4) if ON('hole-2.0') else 0.); return (-YE, YE) if k > .5 else (0., 0.)
def icek(): return 0. if HK(.5) or not ON('ice-.6') else Z('ice-.6', 3.8) * (1 - (Z('thaw+.4', 2.4) if ON('thaw+.4') else 0.))
def lin(): return 1. if HK(.5) or not ON('hole-2.0') else (Z('door-.6', .9) if ON('door-.6') else 0.)


def build():
    global G, br, rg, trn, ppl, psg, rods, doors, flr, ltp, mn, wlk, tw, bck
    ys = np.unique(np.concatenate([grid(YL, YH, step=.34), *[s_ * YT + cosy(-RT, RT, 41) for s_ in (-1, 1)]])); G = Ground(ys, W, [lambda y: -1.3 + .1 * np.sin(y * .7), lambda y: -8.7 + .12 * np.sin(y * .5)], ['fill', 'sand', 'clay2'], ZB, surf=0., skin=.12, tops=['grass', 'pav'], topm=lambda x, y: np.where(np.abs(y) < 1.6, 1, 0)); G.stones(26, lambda y, z: min(abs(y - YT), abs(y + YT)) < RT + .3 and abs(z - ZT) < RT + .3 or abs(y) < 3.6 and abs(z - ZT) < 2.6, (.08, .24), z1=-1.0)
    br = [bore(f'br{i}', RT, 12.3, 'conc2', 56) for i in range(2)]; [setattr(o, 'location', (0, s_ * YT, ZT)) for o, s_ in zip(br, (-1, 1))]; trn = [Train(2, q, 'x', 6.0) for q in ('#d8432e', '#2f7fc4')]; ltp = [slab(f'tr{i}', s_ * YT - 1.55, s_ * YT + 1.55, ZT - RT * .80 - .25, ZT - RT * .66, 'conc', -.02, -12.2) for i, s_ in enumerate((-1, 1))]
    bck = B().box((XP - .04, 0, 0), (.08, 1, Z1 - Z0), C['frz']).build('bck'); psg = [B().box((XP + .03, 0, 0), (.08, 1, Z1 - Z0), C['conc']).box((XP / 2, 0, (Z1 - Z0) / 2 - .06), (-XP, 1, .12), C['conc']).box((XP / 2, 0, -(Z1 - Z0) / 2 + .06), (-XP, 1, .12), C['conc']).build(f'ps{i}') for i in range(1)]; rods = [rod(f'fr{i}', .075, C['blue'], 12) for i in range(4)]
    doors = [B().box((XP / 2 - .1, 0, 0), (-XP - .3, .14, (Z1 - Z0) - .34), C['red']).box((XP / 2 + .35, s_ * -.10, -.05), (.30, .10, .10), C['white']).build(f'do{i}') for i, s_ in enumerate((-1, 1))]; ppl = people(4); wlk = people(4, 4); mn = B().box((-.8, 0, .45), (.8, 1.1, .5), C['yellow']).cyl((-.8, .5, .7), (-.8, 1.35, .95), .10, C['navy'], 12).ball((-.8, 1.45, 1.0), .28, M['dark'], 14, 8).build('mn'); G.plants('a -9.6 -8.2 .9, t -6.2 -4.6 .8, s -2.4 5.8 .8, a -10.4 6.8 .9'); rd = roadx('rd', -1.3, 1.3, W, 0.); tw = [tower('twA', 2.6, 3.2, 3.0, 'cream', 3, 2, 3, hut=False), tower('twB', 2.6, 3.0, 2.2, 'terra', 2, 2, 3, hut=False)]; tw[0].location = (-6.4, 4.2, 0); tw[1].location = (-4.2, -6.8, 0)


def pose(t):
    a, b = passk(); y = G.y_; T, bo = circgap(y, (-YT, ZT, RT), (YT, ZT, RT)); c_ = T <= bo; T = np.where(c_, ZT, T); bo = np.where(c_, ZT, bo); m = (y > a - .002) & (y < b + .002) & (b > a + .02) & (np.abs(y) < YE + .30); T = np.where(m, np.maximum(T, Z1), T); bo = np.where(m, np.minimum(bo, Z0), bo); inside = np.abs(np.abs(y) - YT) < RT; G.cut(None, gap=(T, bo), key=(round(a, 2), round(b, 2)))
    L_ = max(b - a, .01); on = b - a > .05; vis(bck, on); bck.scale.y = L_; bck.location = (0, (a + b) / 2, (Z0 + Z1) / 2); l = lin(); o = psg[0]; sp = ON('spray-.4') and not HK(); b2 = b if l > .5 or not sp else max(a + .05, b - .9); vis(o, on and (l > .5 or sp)); o.scale.y = max(b2 - a, .01); o.location = (.0, (a + b2) / 2, (Z0 + Z1) / 2)
    q = 0. if HK(.5) or not ON('pipe') else Z('pipe', 1.6); q *= 1 - (Z('door-.5', .5) if ON('door-.5') else 0.); [bar(o, (.05, -YE + .25, z), (.05, mix(-YE + .3, YE - .25, q), z), q > .02) for o, z in zip(rods, FY)]
    k = l if (HK(.5) or not ON('hole-2.0') or ON('door')) else 0.; op = Z('out-.2', .5) * (1 - 0.) if ON('out-.2') and not ON('hole-2.0') and not HK() else 0.
    for i, (o, s_) in enumerate(zip(doors, (-1, 1))): vis(o, k > .5); o.location = (0, s_ * (YE - .30), (Z0 + Z1) / 2 - .02); o.rotation_euler.z = 0.; o.scale.x = 1 - .82 * op
    u = ((t * 6.) % 34) if not ON('fire') or ON('hole-2.0') or HK() else None; zr = ZT - RT * .66; trn[0].at(-1.2 if (ON('fire-.5') and not ON('hole-1.8') and not HK()) else (-1.2 if HK(.9) else -40.), -YT, zr, -12.2, -.1, .60, 1); trn[1].at(-12.2 + ((t * 5.) % 32), YT, zr, -12.2, -.15, .60, 1)
    w = ON('out') and not ON('hole-1.6') and not HK()
    for i, o in enumerate(wlk):
        v = c01((NOW[0] - T_('out') - .35 * i) / 3.0) if w else 0.; yy = mix(-YT + 1.3 - .2 * i, YT - 1.3 - .75 * (3 - i) * .4, v); zf = mix(zr, Z0 + .12, c01((yy + YT - 1.0) / .7)) if yy < 0 else mix(Z0 + .12, zr, c01((yy - YE + .1) / .7)); put(o, -.55 - .30 * (i % 2), yy, zf + .06 * abs(math.sin(v * 38 + i)), math.pi / 2, .92 if (w or (ON('fire') and not ON('hole-1.6') and not HK())) else 0.)
    d = ON('dig-.8') and ON('hole') and not ON('door-.4') and not HK(); e = min(b - 1.55, YE - 1.6); put(mn, -.1, e, Z0 + .02, 0., .80 if d and b > -YE + 1.6 else 0.); put(ppl[0], -1.3, e - .9, Z0 + .02, 1.4, .92 if d and b > -YE + 2.6 else 0.); put(ppl[1], -.8, -YT + .3, zr, 1.2, .95 if ON('hole-.8') and not ON('door') and not HK() else 0.); put(ppl[2], -2.2, 2.6, 0, .6, 1.); put(ppl[3], -1.4, -3.2, 0, -.5, 1.)


def overlay(p):
    t = p.t; X = .06; wet = (.40, .60, .88); f = 1.; y = np.linspace(YL + .02, YH - .02, 120); k = icek(); cc = p.c; a, b = passk()
    up, lo = [], []
    for q in y: h = math.sqrt(max(0, (RT + .02) ** 2 - (abs(q) - YT) ** 2)) if abs(abs(q) - YT) < RT + .02 else 0.; up.append(ZT + h); lo.append(ZT - h)
    up, lo = np.array(up), np.array(lo); m = (y > a) & (y < b) & (b > a + .05); up = np.where(m, np.maximum(up, Z1 + .02), up); lo = np.where(m, np.minimum(lo, Z0 - .02), lo); zt = -2.6 + 0 * y; zb = -8.7 + .12 * np.sin(y * .5); p.poly(np.concatenate([p.S(y, zt, X * .4), p.S(y[::-1], up[::-1], X * .4)]), wet, .42, None, 0, 1.); p.poly(np.concatenate([p.S(y, lo, X * .4), p.S(y[::-1], zb[::-1], X * .4)]), wet, .42, None, 0, 1.); p.line(p.S(y, zt, X), BLUE, 5, 1., None, 3)
    for s_ in (-1, 1): v = np.linspace(0, 2 * math.pi, 70); p.line(p.S(s_ * YT + (RT + .06) * np.cos(v), ZT + (RT + .06) * np.sin(v), .04), (.80, .79, .75), 15, 1., None, 0)
    if b > a + .3: [p.line(p.S([a + .02, a + .02], [Z0 + .05, Z1 - .05], .05), (.55, .57, .60) if False else ICE, 0, 0.) for _ in ()]
    if k > .02:                                                                        # frozen ground
        for zz, sg in ((FY[0] + .25, 1), (FY[2] - .25, -1)):
            yy = np.linspace(-YE + .02, YE - .02, 50); ed = np.sqrt(np.maximum(0, (RT + .05) ** 2 - (np.abs(yy) - YT) ** 2)) * (np.abs(np.abs(yy) - YT) < RT + .05); r_ = 1.05 * k; o_ = zz + r_ * (1 + .04 * np.sin(yy * 5)); i_ = np.where(yy > (b if b > a + .05 else -99.), ZT, (Z1 if sg > 0 else Z0)); in_ = r_ * (1 + 1.25 * c01((k - .30) / .45)); i_ = np.maximum(i_, zz - in_) if sg > 0 else np.minimum(i_, zz + in_)
            if sg > 0: i_ = np.maximum(i_, ZT + ed); o_ = np.maximum(o_, i_)
            else: o_ = zz - r_ * (1 + .04 * np.sin(yy * 5)); i_ = np.minimum(i_, ZT - ed); o_ = np.minimum(o_, i_)
            p.poly(np.concatenate([p.S(yy, o_, X), p.S(yy[::-1], i_[::-1], X)]), ICE, .80 * min(1., k * 1.6), None, 0, 1.); p.line(p.S(yy, o_, X), (.55, .80, .95), 6, 1., None, 0)
        r = np.random.default_rng(6); [(p.dot(p.S(yy, z, X)[0], 4., WH, .9 * k)) for yy, z in zip(r.uniform(-2.9, 2.9, 70), np.where(r.uniform(0, 1, 70) > .5, ZT + 1.1 + r.uniform(0, 1.3, 70), ZT - 1.25 - r.uniform(0, 1.3, 70)))]
        [p.line(p.S([-YE + .3, YE - .3], [z, z], X), (.18, .46, .75), 9, FD('pipe', 'door-.5'), None, 2) for z in FY]
    f = FD('pipe+1.0', 'door-.6') if ON('pipe+1.0') and not HK() else 0.
    if f > 0: [p.flow(p.S([-YE + .3, YE - .3], [z, z], .12), 12, .32, 6, WH, f, ph=.2 * i) for i, z in enumerate(FY)]
    f = FD('fire', 'hole-1.7') if not HK() else 0.
    if f > 0:
        q0 = p.px([(-.4, -YT - .55, ZT - .9)])[0]
        for i in range(16): u = (t * .8 + i / 16) % 1; w = 46 * (1 - u) + 12; p.dot(q0 + np.array([(i % 5 - 2) * 26 * (1 - u * .6) + 7 * math.sin(t * 7 + i), -150 * u]), w * .55, mix(np.array((1., .80, .20)), np.array((.90, .25, .12)), u) if False else tuple(mix(np.array((1., .80, .20)), np.array((.90, .25, .12)), u)), .80 * f * (1 - u) ** .6)
        for i in range(12): u = (t * .22 + i / 12) % 1; v = math.pi * (.5 + .40 * math.sin(i * 2.1) * u); q = p.S(-YT + 1.6 * math.cos(v) * u - .3, ZT - .3 + 1.9 * u * math.sin(v), X)[0]; p.dot(q, 26 + 26 * u, (.28, .30, .33), .34 * f * c01(u * 5) * c01((1 - u) * 3))
    p.tg('fire', (-YT, ZT + RT + .75), 'fire+.2', 'hole-1.7'); p.tg('out', (0, Z1 + .8), 'out+.2', 'hole-1.7'); f = FD('out', 'hole-1.7')
    if f > 0: p.arrow(p.S(-2.2, Z0 - .65, X)[0], p.S(2.4, Z0 - .65, X)[0], GR, 16, f)
    p.tg('sand', (0, ZT + .1), 'sand', 'pipe-.3'); f = FD('flood', 'pipe-.4')
    if f > 0:
        for i in range(5): z = Z0 + .25 + .38 * i; p.flow(p.S([-YE + 1.6, -YE + .7, -YE - .4, -YE - 1.0 - .2 * i, -YE - 1.2 - .25 * i], [z + .1, z, z - .15, ZT - 1.0, ZT - RT * .62], X), 16, .75, 8, (.80, .64, .36) if i % 2 else BLUE, f, ph=.21 * i)
    p.tg('flood', (0, ZT - 2.0) if False else (.2, ZT - .8), 'flood+.3', 'pipe-.4'); p.tg('pipe', (0, ZT + .1), 'pipe+.4', 'ice+.3'); p.tg('ice', (0, ZT + .1), 'ice+1.0', 'dig-1.0'); p.tg('dig', (0, Z1 + 1.9 if False else ZT + 1.8), 'dig+.3', 'spray+.6'); p.lab('spray', (.1, -1.6, Z1 - .06), (0, ZT + 1.8), 'spray+.8', 'door-1.0'); p.lab('door', (.1, YE - .30, ZT + .3), (0, ZT + 2.75), 'door+.6', 'end+.1'); p.tg('thaw', (0, ZT - 2.9) if False else (0, ZT - 2.55), 'thaw+.5', 'end+.1')
