"""Part 37 (The Antidote; row 19 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p36_scenes (and through it parts 15-35's helpers) and registers part 37's shots.
New here, to reuse (part 38 imports them): field37() (field31 after sunset: dusk, fires, stars, night in one tuple),
down37() (Sohrab on his back and Rostam kneeling at his side, as p36's scene2, with other people standing in their own
passes), foot37() (people on foot on field37, a `pose` hook builds poses from the anchors of the ones drawn first),
mount() (any look on a saddled horse), ride37() (a rider of any look galloping, the plain scrolling, dusk or night),
self_stab() (Rostam standing with the dagger raised and turned on himself; pull drags the arm down), seize() (hand targets
of a standing person on two screen points: the nobles holding Rostam's arm), world() (screen -> world for a camera),
drums_far() (rings of sound over the camp), cup_vision() (a golden cup glowing in the sky: the antidote), crown_helm()
(a pale king and a pale warrior side by side: 'one head under a crown, another under a helmet'), kneel_row() (soldiers
kneeling in prayer). The light runs from sunset (S02) to the deep afterglow with the camp fires lit (LIGHT). Line timings
come from p37/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p11_scenes as P11
import p17_scenes as Q17
import p21_scenes as K
import p25_scenes as Y
import p26_scenes as Y26
import p29_scenes as R
import p30_scenes as R30
import p31_scenes as R31
import p32_scenes as R32
import p33_scenes as Q
import p34_scenes as Q34
import p35_scenes as F
import p36_scenes as G
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, Scroller
from p05_scenes import register
from p07_scenes import LN, gem
from p11_scenes import COLT
from p13_scenes import cuts

GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, F.colt
pr, ps = R30.pr, R30.ps
P = "p37"
GUDARZ, TUS = K.GUDARZ, K.TUS
SOLDIER = dict(LOOKS["warrior_ir"], cape=True, b=1.02)      # the noble of the army who speaks (role NOBLE)
DUSKR = (255, 150, 104)                                       # the nobles' rim in the afterglow
FIRE = Y.FIRE
GY, RX, RY, RS = G.GY, G.RX, G.RY, G.RS
SX, SS = G.SX, G.SS
BOX = (0, 0, 1080, 1700)
# the light of each shot: (dusk, fires, stars, night)
LIGHT = {"S01": (0.97, 0.9, 0.5, 0.0), "S02": (0.34, 0.0, 0.0, 0.0), "S03": (0.6, 0.3, 0.15, 0.0),
         "S05": (0.9, 0.8, 0.4, 0.0), "S06": (0.94, 0.9, 0.45, 0.0), "S07": (0.96, 0.9, 0.5, 0.0),
         "S08": (0.98, 0.95, 0.55, 0.0), "S09": (1.0, 1.0, 0.6, 0.0)}
GRIEF = (0.0, -0.25)


# ------------------------------------------------------------------ sets
def field37(an, c, t, cam, key, gy=880, lg=(0.9, 0.8, 0.4, 0.0), armies=1.0):
    """field31 after sunset: lg = (dusk, fires, stars, night)."""
    d, f, s, n = lg
    R31.field31(an, c, t, cam, key, gy, 1.0, d, armies, fires=f, stars=s, night=n)


def world(p, focus, zoom):
    """A screen point -> the world of a camera Cam(c, focus, zoom)(1.0)."""
    if p is None:
        return None
    return (focus[0] + (p[0] - focus[0]) / zoom, focus[1] + (p[1] - focus[1]) / zoom)


def down37(an, c, t, PS, PR, zoom, focus, key, lg, before=None, after=None, extra_r=None, extra_s=None, people=(),
           rx=RX, ry=RY, rlook="rostam", gem_a=1.0):
    """Sohrab on his back (head to the right, rose rim) and Rostam kneeling at his side facing his head (gold rim), on
    field37; people = [(x, y, s, face, P, look, tag, rim)] stand around them, each in its own pass (drawn first). All
    anchor sets are computed first. The jewel glows on Sohrab's arm (gem_a)."""
    cam = Cam(c, focus, zoom)
    field37(an, c, t, cam, key, 880, lg)
    if before:
        before(c, cam)

    def fs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("s:")
            person(cc, SX, GY, SS, -1, PS, t, "sohrab")
            tag("")
        if extra_s and Pen.mode != "anchor":
            extra_s(cc)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, rx, GY + ry, RS, 1, PR, t, rlook)
            tag("")
        if extra_r and Pen.mode != "anchor":
            extra_r(cc)

    def fp(cc, e):
        x, y, s, face, P_, look, nm, rim = e
        with Cam(cc, focus, zoom)(1.0):
            tag(nm)
            person(cc, x, y, s, face, P_, t, look)
            tag("")
    ANCH.clear()
    Pen.mode = "anchor"
    if PS is not None:
        fs(c)
    if PR is not None:
        fr(c)
    for e in people:
        fp(c, e)
    Pen.mode = "fill"
    for e in people:
        an.figures(c, lambda cc, e=e: fp(cc, e), e[7], BOX, alpha=165)
    if PS is not None:
        an.figures(c, fs, COLT, BOX, alpha=200)
        p = A("s:hand_up")
        if p and gem_a > 0.01:
            gem(c, p[0], p[1], 6.5 * zoom, t, gem_a, 2.0, 0.9)
    if PR is not None:
        an.figures(c, fr, GOLDR, BOX, alpha=185)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam


def foot37(an, c, t, lt, dur, key, people, lg, zk=0.05, focus=(540, 700), zoom0=0.0, before=None, after=None, pose=None,
           horses=None, extra=None):
    """People on foot on field37: people = [(x, y, s, face, P, look, tag, rim)], each in its own pass; pose(zoom) may
    return more people built from the anchors of the first ones (computed first); horses = (rk, ck, rock, s) draws
    the two tied horses and the rock first; extra(zoom) draws more figures (in their own passes) before after()."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    field37(an, c, t, cam, key, 880, lg)
    if before:
        before(c, cam)
    if horses:
        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, *horses)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), BOX, alpha=150, anchors=True)

    def fp(cc, e):
        x, y, s, face, P_, look, nm, rim = e
        with Cam(cc, focus, zoom)(1.0):
            tag(nm)
            person(cc, x, y, s, face, P_, t, look)
            tag("")
    ANCH.clear()
    Pen.mode = "anchor"
    for e in people:
        fp(c, e)
    Pen.mode = "fill"
    more = list(pose(zoom)) if pose else []
    for e in more + list(people):
        an.figures(c, lambda cc, e=e: fp(cc, e), e[7], BOX, alpha=175)
    if extra:
        extra(zoom)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam, zoom


def mount(look, rp, t, gait="stand", phase=0.0, **kw):
    """Any look on a saddled horse (rp = the rider's pose)."""
    P_ = {"gait": gait, "phase": phase, "saddle": True, "wind": 0.8, "rider": look, "rider_pose": rp}
    if gait == "stand":
        P_.update(neck=6 + 5 * math.sin(t * 1.3 + phase), head=4 * math.sin(t * 1.1 + phase), tail=8 * math.sin(t * 1.2))
    P_.update(kw)
    return P_


def rider_pose(t, jw=0.0, head=0.0, hand=(100, -330), kind="fist", rhand=(60, -290), lean=0.0, **kw):
    P_ = {"hand": hand, "hand_kind": kind, "rhand": rhand, "jaw": jw, "lean": lean, "head": 2 + head + 1.4 * math.sin(t * 0.7),
          "wind": 0.9}
    P_.update(kw)
    return P_


def ride37(an, c, t, lt, key, look, rp, lg, face=-1, s=1.0, x=560, y=1250, speed=540, rim=DUSKR, horse_p=None, extra=None):
    """A rider of any look galloping close (face -1: to the left), the plain scrolling behind, in the afterglow
    (lg = (dusk, fires, stars, night)); extra() draws more before the vignette."""
    d, f, st, n = lg
    R31.sky31(c, 1.0, d, 1000)
    if n > 0.01:
        S.lin(c, 0, 1000, [(0, (6, 8, 26, int(250 * n))), (0.6, (16, 20, 52, int(236 * n))), (1, (40, 34, 70, int(200 * n)))])
    if st > 0.01:
        get(an, key + "st", lambda: S.Stars(120, 760, 371)).draw(c, t, 0.85 * st, 760)
    if n < 0.6:
        S.sun(c, 860 if face == -1 else 220, mix(800, 900, d), mix(80, 96, d), (255, 184, 128), (255, 92, 56), 520,
              150 * (1 - 0.6 * d))
    if n > 0.3:
        S.moon(c, 300 if face == -1 else 780, 470, 40)
    dk = 0.6 * d + 0.3 * n
    cols = [mixc(mixc((156, 112, 124), (70, 40, 66), dk), (24, 26, 50), 0.6 * n),
            mixc(mixc((184, 124, 104), (90, 50, 56), dk), (30, 26, 44), 0.6 * n),
            mixc(mixc((220, 160, 108), (150, 92, 72), dk), (44, 34, 40), 0.6 * n)]
    c.save()
    if face == -1:
        c.translate(W, 190)
        c.scale(-1, 1)
    else:
        c.translate(0, 190)
    get(an, key, lambda: Scroller(371)).draw(c, lt + 3.0, speed, cols)
    c.restore()
    hp = horse_p or mount(look, rp, t, "gallop", t * 2.2)

    def figs(cc):
        horse(cc, x, y, s, face, hp, t)
    an.figures(c, figs, rim, (0, 0, 1080, 1700), alpha=195)
    Q17.trail(c, x, y - 20, lt, t, 1.0 - 0.6 * n, -face, 7)
    if extra:
        extra()
    vig(an, c, 155)


# ------------------------------------------------------------------ poses
def self_stab(t, k, strain=0.0, pull=0.0, jw=0.0):
    """Rostam standing, the dagger raised over his head and turned on himself (k 0..1 raises it); pull 0..1 drags the
    arm down (the nobles holding it); strain shakes the arm."""
    sh = strain * 7 * math.sin(t * 21)
    hx, hy = mix(110, 160, k), mix(-300, -545, k)
    hx, hy = mix(hx, 150, pull), mix(hy, -360, pull)
    return {"hand": (hx + sh, hy - 0.5 * sh), "hand_kind": "dagger", "dagger": mix(30, 228, k) - 50 * pull,
            "rhand": (mix(-30, 10, k), mix(-262, -330, k)), "rhand_kind": "fist",
            "head": mix(2, -12, k) + 3 * strain * math.sin(t * 17) + 16 * pull, "lean": mix(0, -5, k) + 6 * pull, "jaw": jw,
            "wind": 0.6, "stance": (60, 50)}


def seize(p1, p2, X, Y, s, face, lean, k=1.0, rest=((100, -330), (60, -310))):
    """Hand targets of a standing person at (X, Y, s, face) on two world points p1, p2 (front and rear hand), blended
    from a rest pose by k."""
    out = []
    for p, r in ((p1, rest[0]), (p2, rest[1])):
        if p is None or k <= 0.0:
            out.append(r)
        else:
            q = Q._reach(p, X, Y, s, face, lean)
            out.append((mix(r[0], q[0], k), mix(r[1], q[1], k)))
    return out


def stand_p(t, jw=0.0, head=0.0, hand=(60, -300), kind="fist", rhand=(-30, -262), rkind="fist", lean=0.0, seed=0.0, **kw):
    P_ = {"hand": hand, "hand_kind": kind, "rhand": rhand, "rhand_kind": rkind, "jaw": jw, "lean": lean,
          "head": 2 + head + 1.4 * math.sin(t * 0.6 + seed), "wind": 0.6, "stance": (56, 48)}
    P_.update(kw)
    return P_


def kneel_row(t, k):
    """Poses of soldiers sinking to their knees in prayer (k 0..1)."""
    P_ = R32.pray(t, k)
    if k < 0.3:
        P_["mode"] = "stand"
        P_["lean"] = 4
    return P_


# ------------------------------------------------------------------ effects
def drums_far(c, cam, t, a, pts=((-40, 830), (150, 834), (300, 828))):
    """Faint rings of sound over the camp of Iran (world points)."""
    if a <= 0.01:
        return
    with cam(0.5):
        for k, (x, y) in enumerate(pts):
            P11.drum_rings(c, x, y, t, a, k * 0.37)


def cup_vision(c, x, y, s, a, t):
    """A golden cup glowing in the sky: the antidote."""
    if a <= 0.01:
        return
    S.glow(c, x, y, 260 * s, (255, 206, 120), 150 * a)
    S.glow(c, x, y - 10 * s, 90 * s, (255, 240, 200), 160 * a)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x - 50 * s, y), skia.Point(x + 50 * s, y)],
                                               [C(255, 214, 120, int(240 * a)), C(255, 246, 210, int(250 * a)),
                                                C(214, 150, 70, int(240 * a))], [0.0, 0.45, 1.0]))
    cup = spath([(x - 52 * s, y - 46 * s, 0), (x + 52 * s, y - 46 * s, 0), (x + 46 * s, y - 14 * s), (x + 24 * s, y + 10 * s),
                 (x + 7 * s, y + 18 * s, 0), (x + 7 * s, y + 52 * s, 0), (x + 34 * s, y + 62 * s), (x + 36 * s, y + 70 * s, 0),
                 (x - 36 * s, y + 70 * s, 0), (x - 34 * s, y + 62 * s), (x - 7 * s, y + 52 * s, 0), (x - 7 * s, y + 18 * s, 0),
                 (x - 24 * s, y + 10 * s), (x - 46 * s, y - 14 * s)])
    c.drawPath(cup, p)
    c.drawOval(skia.Rect.MakeLTRB(x - 52 * s, y - 54 * s, x + 52 * s, y - 38 * s), paint(C(120, 30, 40, int(220 * a))))
    rnd = random.Random(7)
    for k in range(10):
        u = (t * 0.35 + rnd.random()) % 1.0
        sx = x + rnd.uniform(-40, 40) * s + 14 * s * math.sin(t * 2 + k)
        c.drawCircle(sx, y - 50 * s - 120 * s * u, (2.5 + 2 * rnd.random()) * s, paint(C(255, 236, 190, int(200 * a * (1 - u)))))


def crown_helm(cv, t, x, y, s):
    """A king and a warrior side by side (a pale vision): one head under a crown, another under a helmet."""
    person(cv, x - 130 * s, y, s, 1, {"hand": (60, -300), "rhand": (-30, -262), "head": 4, "wind": 0.4}, t, "kavus")
    person(cv, x + 130 * s, y, s, -1, {"hand": (110, -300), "hand_kind": "spear", "rhand": (-30, -262), "head": 4, "wind": 0.6},
           t, "warrior_ir")


def tears(c, p, t, a=1.0, seed=0):
    """A few bright drops falling from a face (p = screen point of the neck)."""
    if p is None or a <= 0.01:
        return
    rnd = random.Random(seed)
    for k in range(4):
        u = (t * 0.8 + rnd.random()) % 1.0
        c.drawCircle(p[0] + rnd.uniform(14, 30), p[1] - 30 + 120 * u * u, 2.6, paint(C(255, 236, 210, int(200 * a * (1 - u)))))


# ================================================================== the grab (hook and S07)
def grab(an, c, t, lt, dur, key, lg, k_raise, k_grab, pull, strain, jr=0.0, jg=0.0, zk=0.05, focus=(540, 720), zoom0=0.0,
         xr=540, xg=205, xt=880, y=1290, s=1.12, after=None):
    """Rostam standing (centre), the dagger raised and turned on himself; Gudarz (left) and Tus (right) seize his arms
    (k_grab) and drag the dagger down (pull)."""
    PR = self_stab(t, k_raise, strain, pull, jr)
    lean_t, lean_g = 14 * k_grab + 6 * pull, 12 * k_grab + 4 * pull
    people = [(xr, y, s * 1.04, 1, PR, "rostam", "r:", GOLDR)]

    def pose(zoom):
        h, hu, rh, rhu = A("r:hand"), A("r:hand_up"), A("r:rhand"), A("r:rhand_up")
        if h and hu:
            w1 = world((mix(hu[0], h[0], 0.85), mix(hu[1], h[1], 0.85)), focus, zoom)
            w2 = world((mix(hu[0], h[0], 0.35), mix(hu[1], h[1], 0.35)), focus, zoom)
        else:
            w1 = w2 = None
        th, tr = seize(w1, w2, xt, y, s, -1, lean_t, k_grab, ((120, -380), (90, -400)))
        PT = stand_p(t, 0.0, -6 * k_grab, th, "fist" if k_grab > 0.7 else "open", tr, "fist" if k_grab > 0.7 else "open",
                     lean_t, 1.0)
        if rhu and rh:
            v1, v2 = world(rhu, focus, zoom), world((mix(rhu[0], rh[0], 0.6), mix(rhu[1], rh[1], 0.6)), focus, zoom)
        else:
            v1 = v2 = None
        gh, gr = seize(v1, v2, xg, y, s * 0.98, 1, lean_g, k_grab, ((110, -360), (80, -330)))
        PG = stand_p(t, jg, -4 * k_grab, gh, "fist" if k_grab > 0.7 else "open", gr, "fist" if k_grab > 0.7 else "open",
                     lean_g, 2.0)
        return [(xg, y, s * 0.98, 1, PG, GUDARZ, "g:", DUSKR), (xt, y, s, -1, PT, TUS, "u:", DUSKR)]

    def aft(c_, cam_):
        if k_raise > 0.5 and pull < 0.6:
            Q34.glint(c_, A("r:tip"), t, 0.5 + 0.5 * math.sin(t * 6))
        if after:
            after(c_, cam_)
    return foot37(an, c, t, lt, dur, key, people, lg, zk, focus, zoom0, after=aft, pose=pose)


def p37_s01(an, c, t):
    """Hook + title: in the afterglow, Rostam on his feet raises the dagger over his head, turned on himself: 'This hand
    killed my son... now let it kill me too!' -- Gudarz and Tus leap at him and seize his arms: 'Hold him! Hold his
    hands!' -- they drag the blade down; he struggles, then his head sinks (the title comes up over them)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    k_raise = sstep(0.4, 1.4, lt)
    k_grab = sstep(L[1][0] - 0.1, L[1][0] + 0.5, lt)
    pull = sstep(L[1][0] + 1.2, L[1][0] + 3.0, lt)
    strain = sstep(L[1][0] + 0.3, L[1][0] + 0.8, lt) * (1 - 0.7 * sstep(L[1][0] + 3.0, L[1][0] + 4.0, lt))
    grab(an, c, t, lt, dur, "f371", LIGHT["S01"], k_raise, k_grab, pull, strain, jaw(an, "ROSTAM", t, 7), jaw(an, "GUDARZ", t, 8),
         zk=0.06, focus=(540, 700))


# ================================================================== S02 sunset: do not weep
def p37_s02(an, c, t):
    """Wide at sunset: Rostam kneeling over his son, his hands at his head, the jewel glowing on Sohrab's arm: 'At
    sunset, Rostam knelt over the young hero he had struck down... his own son, Sohrab.' -- Sohrab close, turning his
    head to him: 'Do not weep, Father. Tears will not help now.' -- wide and low under the verse card, his hand lifting
    toward Rostam: 'What use is it to kill yourself now? It happened as it was meant to be.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.3
    lg = LIGHT["S02"]

    def wide():
        k = sstep(0.4, 2.0, lt)
        PS = G.dying(t, lift=0.1, turn=-0.2, chest=0.4)
        PR = G.beside(t, mix(16, 26, k), mix(26, 30, k), None, None)
        PR["hand"] = F.kreach((mix(70, 60, k), mix(-560, -430, k)), PR["lean"])
        PR["rhand"] = F.kreach((mix(40, 30, k), mix(-548, -420, k)), PR["lean"])
        zoom = 1.12 + 0.05 * ease(lt / (c1 + 0.4))

        def after(c_, cam_):
            tears(c_, A("r:pneck"), t, 0.8 * k, 3)
        down37(an, c, t, PS, PR, zoom, (600, 780), "f372", lg, after=after)

    def weep():
        l = lt - c1
        PS = G.dying(t, lift=0.55, jw=jaw(an, "SOHRAB", t, 8), turn=-0.7, chest=0.6)
        PR = G.holding(t, 28, 26)
        down37(an, c, t, PS, PR, 1.5 + 0.06 * ease(l / (c2 - c1 + 0.4)), (650, 870), "f372b", lg)

    def verse():
        l = lt - c2
        u = sstep(0.6, 2.2, l)
        PS = G.dying(t, lift=0.35, jw=jaw(an, "SOHRAB", t, 8), turn=-0.5, chest=0.3,
                     hand=(mix(40, 150, u), mix(-300, -400, u)))
        PR = G.beside(t, 26, mix(30, 18, u), None, None)
        down37(an, c, t, PS, PR, 0.88, (540, 1160), "f372c", lg)

    cuts(c, lt, [(0.0, wide), (c1, weep), (c2, verse)], 0.35)


# ================================================================== S03 the sun goes down; riders find Rakhsh
def p37_s03(an, c, t):
    """At the edge of the camp of Iran, two warriors watch the field as the sun goes down behind the hills: 'The sun
    went down... and Rostam did not come back from the field.' -- riders gallop out across the darkening plain ('Riders
    went out to look for him...') -- Rakhsh and the colt stand tied at the rock, riderless, the riders reining in
    before them ('...They found Rakhsh standing alone, without his rider.') -- one of them close, turning in the saddle:
    'Rakhsh... without Rostam! Rostam is dead!'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[1][0] + 3.1
    c3 = L[2][0] - 0.3

    def lg_at(u):
        return (mix(0.5, 0.9, u), mix(0.1, 0.6, u), mix(0.0, 0.3, u), 0.0)

    def watch():
        u = clamp(lt / (c1 + 0.4))
        lg = lg_at(u * 0.8)
        people = [(170, 1330, 1.25, 1, stand_p(t, 0.0, 2, (80, -300), "spear", (-30, -262), seed=0.0, spear=-4), "warrior_ir", "", DUSKR),
                  (340, 1350, 1.2, 1, stand_p(t, 0.0, 6, (54, -300), "fist", (-20, -262), seed=1.0), "guard", "", DUSKR)]
        foot37(an, c, t, lt, c1 + 0.4, "f373", people, lg, 0.04, (560, 760))

    def out():
        l = lt - c1
        lg = lg_at(0.85)
        focus, zoom = (540, 860), 1.0
        cam = Cam(c, focus, zoom)
        field37(an, c, t, cam, "f373b", 880, lg)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, (dx, dy, sc) in enumerate(((0, 0, 0.42), (-170, 26, 0.46), (-330, -10, 0.38))):
                    x = -120 + 330 * l + dx
                    horse(cc, x, 915 + dy, sc, 1, mount("warrior_ir", rider_pose(t, lean=8, seed=k), t, "gallop", t * 2.3 + k), t)
        an.figures(c, figs, DUSKR, (0, 300, 1080, 1400), alpha=175)
        with cam(1.0):
            for k, (dx, dy, sc) in enumerate(((0, 0, 0.42), (-170, 26, 0.46), (-330, -10, 0.38))):
                Q17.trail(c, -120 + 330 * l + dx, 909 + dy, l, t, 0.7, -1, 11 + k)
        vig(an, c, 150)

    def found():
        l = lt - c2
        lg = lg_at(0.9)
        stop = sstep(0.0, 1.6, l)
        xr = mix(-60, 170, ease(stop))
        rp = rider_pose(t, 0.0, 4 * stop, lean=8 * (1 - stop))
        horses = ((540, 905), (840, 905), (690, 909), 0.5)
        focus = (560, 760)

        def extra(zoom):
            def figs(cc):
                with Cam(cc, focus, zoom)(1.0):
                    horse(cc, xr, 915, 0.54, 1, mount(SOLDIER, rp, t, "walk" if stop < 0.95 else "stand", l * 2.6), t)
            an.figures(c, figs, DUSKR, (0, 300, 1080, 1500), alpha=175)
        foot37(an, c, t, l, c3 - c2 + 0.4, "f373c", [], lg, 0.05, focus, horses=horses, extra=extra)

    def cry():
        l = lt - c3
        k = sstep(0.1, 0.6, l)
        rp = rider_pose(t, jaw(an, "NOBLE", t, 8), -8 * k, (mix(100, 150, k), mix(-330, -420, k)), "open", lean=-4 * k)
        lg = lg_at(0.95)
        focus = (540, 640)
        zoom = 1.0 + 0.06 * ease(l / (dur - c3))
        cam = Cam(c, focus, zoom)
        field37(an, c, t, cam, "f373d", 1100, lg)

        def fb(cc):
            with Cam(cc, focus, zoom)(0.7):
                Q.tied(cc, t, (760, 1110), (1010, 1110), (885, 1114), 0.4)
        an.figures(c, fb, mixc(GOLDR, COLT, 0.5), BOX, alpha=140, anchors=True)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 330, 1420, 1.15, 1, mount(SOLDIER, rp, t), t)
        an.figures(c, figs, DUSKR, BOX, alpha=185)
        vig(an, c, 155)

    cuts(c, lt, [(0.0, watch), (c1, out), (c2, found), (c3, cry)], 0.35)


# ================================================================== S04 the news reaches Kavus
def tent_set(an, c, t, cam, key):
    Y.royal_tent(an, c, t, cam, key)


def p37_s04(an, c, t):
    """Before the king's tent at night: a messenger runs up and drops to his knees before Kavus, who starts back: 'The
    news reached King Kavus... and a cry rose from the whole army.' -- Kavus points out at the dark field, Tus before
    him: 'Sound the drums! Tus, ride to the field, and see what has happened.' -- Kavus close by the glowing door of his
    tent: 'If Rostam is dead... who in Iran will stand against Sohrab?'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def news():
        run = clamp(lt / 1.6)
        kn = sstep(1.5, 2.0, lt)
        shock = sstep(2.0, 2.6, lt)
        PM = {"mode": "kneel" if kn > 0.5 else ("walk" if run < 1 else "stand"), "phase": lt * 6.0, "stride": 28,
              "hand": (mix(80, 150, kn), mix(-300, -420, kn)), "hand_kind": "open", "rhand": (-30, -262), "lean": mix(14, 18, kn),
              "head": 10 * kn, "wind": 0.8}
        PK = {"hand": (mix(60, 120, shock), mix(-300, -470, shock)), "hand_kind": "open", "rhand": (mix(-30, 20, shock), -300),
              "rhand_kind": "open", "head": mix(2, -10, shock) + math.sin(t * 0.6), "lean": -6 * shock, "wind": 0.6}
        cam = Cam(c, (540, 720), 1.0 + 0.04 * ease(lt / (c1 + 0.4)))
        zoom = cam.z
        Y.royal_tent(an, c, t, cam, "k374")

        def figs(cc):
            with Cam(cc, (540, 720), zoom)(1.0):
                person(cc, mix(-140, 300, ease(run)), 1330, 1.25, 1, PM, t, "guard")
                person(cc, 815, 1330, 1.27, -1, PK, t, "kavus")
        an.figures(c, figs, FIRE, (0, 100, 1080, 1500), alpha=175)
        with cam(1.0):
            S.campfire(c, 545, 1335, 0.85, t, get(an, "sp25", Y.sparks_list))
        vig(an, c, 160)

    def order():
        l = lt - c1
        pt = sstep(0.3, 0.9, l)
        PK = {"hand": (mix(80, 230, pt), mix(-320, -470, pt)), "hand_kind": "open", "rhand": (-30, -262), "head": -4 + math.sin(t * 0.6),
              "jaw": jaw(an, "KAVUS", t, 8), "lean": -4 * pt, "wind": 0.6}
        bow = sstep(L[1][1] - c1 - 1.6, L[1][1] - c1 - 0.6, l)
        PT = {"hand": (mix(60, 40, bow), mix(-300, -400, bow)), "hand_kind": "fist", "rhand": (-30, -262), "head": 2 + 14 * bow,
              "lean": 10 * bow, "wind": 0.6}
        Y.tent_two(an, c, t, l, c2 - c1 + 0.4, "k374b", PT, PK, look_r=TUS)

    def close():
        l = lt - c2
        PK = {"hand": (mix(90, 120, sstep(1.0, 1.8, l)), mix(-300, -380, sstep(1.0, 1.8, l))), "hand_kind": "open",
              "rhand": (-30, -262), "head": 4 + math.sin(t * 0.6) - 8 * sstep(L[2][0] - c2 + 1.8, L[2][0] - c2 + 2.6, l),
              "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}
        Y.single(an, c, t, l, dur - c2, "k374c", tent_set, [(700, 1600, 1.75, -1, PK, "kavus", "")], FIRE, 0.06, (620, 640))

    cuts(c, lt, [(0.0, news), (c1, order), (c2, close)], 0.35)


# ================================================================== S05 Sohrab hears the drums
def p37_s05(an, c, t):
    """Wide in the afterglow: the two small on the plain, the fires of the camp of Iran at the left, rings of drum
    sound over it: 'On the field, Sohrab heard the drums of Iran.' -- Sohrab close, his head lifted toward his father:
    'My day is over, Father. Now, be kind to the Turks.' -- '...Do not let the king attack them.' -- the two, his hand
    on Rostam's arm, the Turanian fires behind them: 'I gave them hope. Let no one harm them on the road home.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c3 = L[3][0] - 0.3
    lg = LIGHT["S05"]

    def wide():
        PS = G.dying(t, lift=0.15 + 0.3 * sstep(1.0, 2.4, lt), turn=0.4 * sstep(1.0, 2.4, lt), chest=0.5)
        PR = G.beside(t, 18, 24, None, None)

        def before(c_, cam_):
            drums_far(c_, cam_, t, sstep(0.2, 0.8, lt))
        down37(an, c, t, PS, PR, 0.92 + 0.03 * ease(lt / (c1 + 0.4)), (560, 1060), "f375", lg, before=before)

    def speak():
        l = lt - c1
        PS = G.dying(t, lift=0.5, jw=jaw(an, "SOHRAB", t, 8), turn=-0.6, chest=0.7)
        PR = G.beside(t, 30, 30, None, None)
        down37(an, c, t, PS, PR, 1.68 + 0.08 * ease(l / (c3 - c1 + 0.4)), (700, 860), "f375b", lg)

    def two():
        l = lt - c3
        PS = G.dying(t, lift=0.35, jw=jaw(an, "SOHRAB", t, 8), turn=-0.5, chest=0.0, hand=(120, -360))
        PS["hand_kind"] = "open"
        nod = sstep(1.0, 2.0, l) * (0.5 + 0.5 * math.sin(t * 1.6))
        PR = G.holding(t, 24, 24 + 8 * nod)
        down37(an, c, t, PS, PR, 1.42 + 0.06 * ease(l / (dur - c3)), (640, 860), "f375c", lg)

    cuts(c, lt, [(0.0, wide), (c1, speak), (c3, two)], 0.35)


# ================================================================== S06 Rostam rides to the army
def p37_s06(an, c, t):
    """Rostam gallops back toward the camp across the darkening plain: 'Rostam rode back to the army, his face pale,
    his clothes torn...' -- at the edge of the camp by the fires, the soldiers sink to their knees as he rides in: 'When
    the army saw him alive, they fell to the ground and thanked God.' -- a noble, his hands open, before Rostam on Rakhsh:
    'Rostam! You are alive! But what has happened to you?' -- Rostam close, his head sinking: 'I have killed... my own
    son.' -- he lifts his head: 'Do not fight the Turks. What I have done today is enough.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    lg = LIGHT["S06"]

    def ride():
        rp = pr(t, 0.0, head=10 + 2 * math.sin(t * 0.9), kind="oxmace", hand=(110, -330), ang=20, lean=6)
        ride37(an, c, t, lt, "r376", "rostam", rp, lg, -1, 1.0, 560, 1250, 520, GOLDR,
               horse_p=rakhsh(rp, t, "gallop", t * 2.1))

    def kneel():
        l = lt - c1
        k = sstep(0.8, 2.4, l)
        stop = sstep(0.0, 2.0, l)
        xr = mix(1180, 860, ease(stop))
        rp = pr(t, 0.0, head=12, kind="oxmace", hand=(110, -330), ang=20)
        people = []
        for j, (x, y, s_, look, d) in enumerate(((100, 1150, 0.8, "warrior_ir", 0.0), (330, 1170, 0.84, "guard", 0.3),
                                                (560, 1145, 0.78, "warrior_ir", 0.6))):
            kk = sstep(0.8 + d, 2.2 + d, l)
            people.append((x, y, s_, 1, kneel_row(t + j, kk), look, "", FIRE))
        focus = (540, 760)

        def extra(zoom):
            def figs(cc):
                with Cam(cc, focus, zoom)(1.0):
                    horse(cc, xr, 1160, 0.82, -1, rakhsh(rp, t, "walk" if stop < 0.95 else "stand", l * 2.4), t)
            an.figures(c, figs, GOLDR, BOX, alpha=185)
        foot37(an, c, t, l, c2 - c1 + 0.4, "f376b", people, lg, 0.04, focus, extra=extra)

    def ask():
        l = lt - c2
        k = sstep(0.2, 0.8, l)
        PN = stand_p(t, jaw(an, "NOBLE", t, 8), -4, (mix(60, 150, k), mix(-300, -400, k)), "open", (mix(-30, 90, k), mix(-262, -380, k)),
                     "open", 4 * k)
        rp = pr(t, 0.0, head=12 + 2 * math.sin(t * 0.8), kind="oxmace", hand=(110, -330), ang=20)
        people = [(250, 1330, 1.22, 1, PN, SOLDIER, "", FIRE)]
        def extra(zoom):
            def figs(cc):
                with Cam(cc, (560, 700), zoom)(1.0):
                    horse(cc, 800, 1340, 1.0, -1, rakhsh(rp, t), t)
            an.figures(c, figs, GOLDR, BOX, alpha=185)
        foot37(an, c, t, l, c3 - c2 + 0.4, "f376c", people, lg, 0.05, (560, 700), extra=extra)

    def answer():
        l = lt - c3
        lift = sstep(L[4][0] - c3 - 0.4, L[4][0] - c3 + 0.6, l)
        sink = sstep(0.3, 1.4, l) * (1 - lift)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=4 + 20 * sink - 4 * lift, kind="oxmace", hand=(110, -330), ang=20)
        R31.close31(an, c, t, l, dur - c3, "c376d", "rostam", rp, x=720, warm=1.0, dusk=lg[0], face=-1, fires=lg[1], zk=0.07)

    cuts(c, lt, [(0.0, ride), (c1, kneel), (c2, ask), (c3, answer)], 0.35)


# ================================================================== S07 the dagger
def p37_s07(an, c, t):
    """Rostam walks back across the plain to his son, Gudarz and Tus behind him: 'He went back to his son, and the
    nobles went with him.' -- Rostam close: his hand goes to his belt, the dagger comes out and rises over his head,
    turned on himself: 'Then he drew a dagger, to cut off his own head...' -- Gudarz and Tus seize his arms and drag the
    blade down; their heads bow: 'But the nobles caught his hands, and tears ran down their faces.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    lg = LIGHT["S07"]

    def walk():
        u = clamp(lt / (c1 + 0.4))
        x0 = mix(300, 470, u)
        people = []
        for j, (dx, look, rim, s_) in enumerate(((0, "rostam", GOLDR, 0.8), (-200, GUDARZ, DUSKR, 0.76), (-370, TUS, DUSKR, 0.78))):
            P_ = stand_p(t, 0.0, 8 if j == 0 else 4, (100, -300), "fist", seed=j, mode="walk", phase=lt * 4.0 + j * 1.3, stride=18)
            people.append((x0 + dx, 1080, s_, 1, P_, look, "", rim))

        def extra(zoom):
            def fs(cc):
                with Cam(cc, (560, 860), zoom)(1.0):
                    person(cc, 640, 1080, 0.66, -1, G.dying(t, lift=0.1, turn=-0.2, chest=0.5), t, "sohrab")
            an.figures(c, fs, COLT, BOX, alpha=200)
        foot37(an, c, t, lt, c1 + 0.4, "f377", people, lg, 0.03, (560, 860), extra=extra)

    def draw_():
        l = lt - c1
        k = sstep(0.6, 2.0, l)
        PR = self_stab(t, k, 0.4 * sstep(2.0, 2.6, l), 0.0)
        if l < 0.6:
            PR["hand"], PR["hand_kind"] = (mix(110, 30, sstep(0.0, 0.5, l)), mix(-300, -250, sstep(0.0, 0.5, l))), "fist"
        people = [(540, 1580, 1.65, 1, PR, "rostam", "r:", GOLDR)]

        def after(c_, cam_):
            Q34.glint(c_, A("r:tip"), t, sstep(1.6, 2.4, l) * (0.6 + 0.4 * math.sin(t * 5)))
        foot37(an, c, t, l, c2 - c1 + 0.4, "f377b", people, lg, 0.06, (540, 640), after=after)

    def hold():
        l = lt - c2
        d = dur - c2
        k_grab = sstep(0.0, 0.5, l)
        pull = sstep(0.8, 2.6, l)
        strain = sstep(0.2, 0.7, l) * (1 - sstep(2.6, 3.4, l))

        def after(c_, cam_):
            for nm in ("g:pneck", "u:pneck"):
                tears(c_, A(nm), t, sstep(2.8, 3.6, l), hash(nm) % 7)
        grab(an, c, t, l, d, "f377c", lg, 1.0, k_grab, pull, strain, zk=0.05, focus=(540, 700), after=after)

    cuts(c, lt, [(0.0, walk), (c1, draw_), (c2, hold)], 0.35)


# ================================================================== S08 Gudarz speaks
def p37_s08(an, c, t):
    """Gudarz close, still holding Rostam's wrist: 'What use is this, Rostam? If you hurt yourself a hundred times, will
    it ease his pain?' -- Rostam close, on his knees again beside his son, the dagger fallen: 'If he is meant to live, he
    will live. If not... who stays in this world forever?' -- wide and low under the verse card under the first stars,
    the nobles standing apart, a pale king and a pale warrior in the sky: 'We are all hunted by death... one head under a
    crown, another under a helmet.'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.3
    lg = LIGHT["S08"]

    def gudarz():
        g = sstep(1.0, 1.8, lt) * (1 - sstep(4.6, 5.4, lt))
        PG = stand_p(t, jaw(an, "GUDARZ", t, 8), 6, (mix(130, 160, g), mix(-330, -400, g)), "open", (-30, -262), "fist", 6)
        foot37(an, c, t, lt, c1 + 0.4, "f378", [(380, 1620, 1.75, 1, PG, GUDARZ, "", DUSKR)], lg, 0.06, (480, 640))

    def rostam():
        l = lt - c1
        PS = G.dying(t, lift=0.15, turn=-0.3, chest=0.6)
        PR = G.beside(t, 30, 30 + 4 * sstep(1.0, 3.0, l), None, None)
        down37(an, c, t, PS, PR, G.RZ + 0.08 * ease(l / (c2 - c1 + 0.4)), G.RF, "f378b", lg)

    def verse():
        l = lt - c2
        a = sstep(0.6, 2.0, l) * (1 - sstep(dur - c2 - 1.2, dur - c2 - 0.2, l))
        PS = G.dying(t, lift=0.1, turn=-0.3, chest=0.6)
        PR = G.beside(t, 30, 34, None, None)
        people = [(150, GY - 10, 0.72, 1, stand_p(t, 0.0, 14, (60, -300), "fist", seed=1.0), GUDARZ, "g:", DUSKR),
                  (945, GY - 10, 0.74, -1, stand_p(t, 0.0, 14, (60, -300), "fist", seed=2.0), TUS, "u:", DUSKR)]

        def before(c_, cam_):
            G.vis(c_, cam_, a, lambda cv: crown_helm(cv, t, 712, 795, 0.24), 712, 730, 170)
        down37(an, c, t, PS, PR, 0.86, (540, 1160), "f378c", lg, before=before, people=people)

    cuts(c, lt, [(0.0, gudarz), (c1, rostam), (c2, verse)], 0.35)


# ================================================================== S09 + END the antidote
def p37_s09(an, c, t):
    """Rostam close beside his son, lifting his head: 'Gudarz... go to the king. Quickly!' -- wide and low under the verse
    card: a golden cup kindles in the sky over Sohrab: 'Tell him: Send me the antidote from your treasury... the one that
    heals the wounded.' -- the two close, Rostam's hands on his son's shoulder and chest, the jewel glowing: 'Perhaps my
    son will live... and serve his throne, as I have.' -- Gudarz gallops away into the dusk toward the king: 'Gudarz rode
    off like the wind. But would the king give it?' (END: the gallop goes on)."""
    lt = t - an.start["S09"]
    dur = an.end["END"] - an.start["S09"]
    L = [LN(P, "S09", k) for k in range(4)]
    c1 = L[1][0] - 2.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    lg = LIGHT["S09"]

    def ask():
        up = sstep(0.0, 0.8, lt)
        PS = G.dying(t, lift=0.15, turn=-0.3, chest=0.6)
        PR = G.beside(t, mix(30, 8, up), mix(30, -10, up), None, None, jw=jaw(an, "ROSTAM", t, 7))
        PR["hand"] = F.kreach((mix(90, 150, up), mix(-140, -300, up)), PR["lean"])
        down37(an, c, t, PS, PR, G.RZ + 0.06 * ease(lt / (c1 + 0.4)), G.RF, "f379", lg)

    def cup():
        l = lt - c1
        a = sstep(1.0, 2.6, l)
        PS = G.dying(t, lift=0.1, turn=-0.3, chest=0.6)
        PR = G.beside(t, 14, 6, None, None, jw=jaw(an, "ROSTAM", t, 7))
        PR["hand"] = F.kreach((170, -330), PR["lean"])
        people = [(150, GY, 0.86, 1, stand_p(t, 0.0, 6, (90, -320), "open", seed=1.0, lean=4), GUDARZ, "g:", DUSKR)]

        def before(c_, cam_):
            with cam_(0.4):
                cup_vision(c_, 735, 735, 1.15, a, t)
        down37(an, c, t, PS, PR, 0.86, (540, 1160), "f379b", lg, before=before, people=people)

    def hope():
        l = lt - c2
        PS = G.dying(t, lift=0.3, turn=-0.4, chest=0.5)
        PR = G.holding(t, 26, 24, jaw(an, "ROSTAM", t, 7))
        down37(an, c, t, PS, PR, 1.5 + 0.06 * ease(l / (c3 - c2 + 0.4)), (620, 880), "f379c", lg)

    def ride():
        l = lt - c3
        rp = rider_pose(t, 0.0, -2, (100, -330), "fist", lean=12)
        u = clamp(l / 8.0)
        dk = (1.0, 0.6, mix(0.6, 0.9, u), mix(0.0, 0.5, u))
        ride37(an, c, t, l, "r379", GUDARZ, rp, dk, -1, 1.0, 560, 1250, 600)

    cuts(c, lt, [(0.0, ask), (c1, cup), (c2, hope), (c3, ride)], 0.35)


P37 = {"S01": p37_s01, "TITLE": p37_s01, "S02": p37_s02, "S03": p37_s03, "S04": p37_s04, "S05": p37_s05, "S06": p37_s06,
       "S07": p37_s07, "S08": p37_s08, "S09": p37_s09, "END": p37_s09}
SHIFT37 = {}

register(P37, SHIFT37)
