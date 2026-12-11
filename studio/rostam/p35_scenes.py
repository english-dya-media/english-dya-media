"""Part 35 (Rostam's Prayer; row 18 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p34_scenes (and through it parts 15-33's helpers) and registers part 35's shots.
New here, to reuse (part 36 imports them): field35() (field31 in the late afternoon light), stream2() (p34's stream with
the sun placed by hand, sun rays, and a pale moon rising at the left: 'the sun and the moon'), kreach() (a hand target for
a kneeling person), plead() (Rostam kneeling in prayer; up lifts his head and hands to the sky), wash() (kneeling at the
water: dip bends him down with his hands in the stream, face brings the cupped hands to his face), drops() (water
falling from the hands), figs_x() (a cross-fade between two puppet drawings over one set), foot35() (people on foot on
field35, each with his own rim, the tied horses and the rock), circling() (dark birds wheeling over the field: fate
turning above their heads), threads() (pale threads from the sky to a man's wrists: 'as if the sky had tied his hands'),
lock2() (the wrestling hold with free leans and hand targets: Rostam seizing Sohrab by the chest and neck, bending his
back), two_down() (Sohrab on his back on the bright ground, his head to the RIGHT, and Rostam kneeling on him or beside
him facing him; both anchor sets computed first, so a jewel or a blade can be drawn at their anchors afterwards).
The light runs from late afternoon (the stream) toward evening (WARM). Line timings come from p35/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p13_scenes as P13
import p16_scenes as P16
import p17_scenes as Q17
import p25_scenes as Y
import p27_scenes as T27
import p28_scenes as V
import p29_scenes as R
import p30_scenes as R30
import p31_scenes as R31
import p32_scenes as R32
import p33_scenes as Q
import p34_scenes as Q34
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, ground, reed_list, tufts_list
from p05_scenes import register
from p07_scenes import LN
from p11_scenes import COLT
from p13_scenes import cuts

GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, Q17.colt
pr, ps = R30.pr, R30.ps
P = "p35"
WARM = {"S01": 0.46, "S03": 0.46, "S04": 0.5, "S05": 0.56, "S06": 0.6, "S07": 0.64, "S08": 0.68, "S09": 0.72}
HORSES = ((760, 1000), (1050, 1000), (905, 1004), 0.34)      # the two tied horses and the rock, behind at the right
SUN35 = (875, 700)                                            # the sun over the stream (low, above the far ridge)
BOX = (0, 0, 1080, 1700)


# ------------------------------------------------------------------ sets
def field35(an, c, t, cam, key, gy=880, warm=0.6, dusk=0.0, armies=1.0):
    R31.field31(an, c, t, cam, key, gy, warm, dusk, armies)


def stream2(an, c, t, cam, key, warm=0.46, gy=860, sun=None, moon=0.0, moon_at=(220, None), rays=0, mood=0.85):
    """p34's stream: the sky, the far ridges, the bright water with its glints, the dark near bank and the reeds; sun =
    (x, y) places the sun (default as in p34), rays draws sun rays, moon 0..1 brings up a pale moon at moon_at."""
    R.sky29(c, mood, warm, gy + 40)
    sx, sy = sun if sun else (860, gy - mix(440, 260, warm))
    with cam(0.1):
        if moon > 0.01:
            mx, my = moon_at[0], (sy + 30 if moon_at[1] is None else moon_at[1])
            c.saveLayerAlpha(None, int(255 * clamp(moon)))
            S.moon(c, mx, my, 28, (246, 240, 226), (190, 180, 210))
            c.restore()
        S.sun(c, sx, sy, mix(58, 70, warm), (255, 246, 222), mixc((255, 214, 150), (255, 166, 100), warm), 560, 150, rays, t)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 110, 50, 341, 8, 4, 0.4),
                                      S.make_ridge(-600, 1700, gy - 56, 16, 342)))
    with cam(0.25):
        S.ridge(c, rg[0], mixc((134, 140, 164), (150, 104, 118), warm))
    with cam(0.45):
        S.ridge(c, rg[1], mixc((176, 150, 124), (184, 128, 108), warm))
    with cam(0.8):
        ground(c, gy, mixc((226, 192, 140), (236, 170, 110), warm), (98, 68, 48))
        S.water(c, gy + 40, gy + 150, t, mixc((236, 232, 214), (252, 214, 160), warm),
                mixc((170, 176, 180), (200, 150, 110), warm))
        ground(c, gy + 150, mixc((70, 56, 44), (80, 50, 40), warm), (20, 12, 10))
    with cam(1.0):
        S.reeds(c, get(an, key + "rd", lambda: reed_list(343, 34, 700, 1300, gy + 170, 140, 280)), t, INK, 0.3)
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(344, 30, -300, 1300, gy + 168, 10, 26)), t, INK, 0.3)


# ------------------------------------------------------------------ poses at the water
def kreach(q, lean):
    """A hand target for a kneeling person (mode 'kneel' draws the torso 100 px lower) whose torso leans by `lean`
    degrees: q is the point in the person's own frame (feet at y = 0)."""
    return R31.unlean((q[0], q[1] - 100), lean)


def plead(t, up=0.0, jw=0.0):
    """Rostam kneeling in prayer, his hands raised before his face; up 0..1 lifts his head and hands to the sky."""
    return {"mode": "kneel", "lean": mix(18, 2, up), "head": mix(18, -18, up) + 2 * math.sin(t * 0.6), "jaw": jw,
            "hand": (mix(100, 128, up), mix(-424, -560, up)), "hand_kind": "open",
            "rhand": (mix(76, 104, up), mix(-410, -548, up)), "rhand_kind": "open", "wind": 0.4}


def wash(t, dip=0.0, face=0.0):
    """Kneeling at the water: dip 0..1 bends him down with both hands in the stream; face 0..1 brings the cupped hands
    up to his face."""
    lean = mix(mix(8, 54, dip), 12, face)
    lo_h, lo_r = kreach((214, -70), lean), kreach((190, -60), lean)
    hi_h, hi_r = (66, -466), (52, -452)
    hand = (mix(mix(70, lo_h[0], dip), hi_h[0], face), mix(mix(-300, lo_h[1], dip), hi_h[1], face))
    rhand = (mix(mix(-20, lo_r[0], dip), hi_r[0], face), mix(mix(-270, lo_r[1], dip), hi_r[1], face))
    return {"mode": "kneel", "lean": lean, "head": mix(6, 22, dip) - 10 * face + 1.5 * math.sin(t * 0.7), "hand": hand,
            "hand_kind": "open", "rhand": rhand, "rhand_kind": "open", "wind": 0.4}


def wash_cycle(l, period=2.4):
    """dip, face for a repeated scoop of water (l = time in the cycle)."""
    u = (l % period) / period
    dip = sstep(0.0, 0.25, u) * (1 - sstep(0.4, 0.6, u))
    face = sstep(0.45, 0.65, u) * (1 - sstep(0.88, 1.0, u))
    return dip, face


def drops(c, p, t, a=1.0, seed=0):
    """Water running down from the hands (bright drops falling from p)."""
    if p is None or a <= 0.01:
        return
    rnd = random.Random(seed)
    for k in range(7):
        ph = rnd.uniform(0, 1)
        u = (t * 1.6 + ph) % 1.0
        x = p[0] + rnd.uniform(-14, 14)
        y = p[1] + 10 + 150 * u * u
        c.drawCircle(x, y, 3.2 - 1.6 * u, paint(C(255, 246, 220, int(220 * a * (1 - u)))))


def figs_x(an, c, u, fa, fb, rim, box=BOX, alpha=185):
    """A cross-fade between two puppet drawings (fa -> fb, u 0..1) over the same set."""
    if u < 0.99:
        if u > 0.01:
            c.saveLayerAlpha(None, int(255 * (1 - u)))
        an.figures(c, fa, rim, box, alpha=alpha)
        if u > 0.01:
            c.restore()
    if u > 0.01:
        if u < 0.99:
            c.saveLayerAlpha(None, int(255 * u))
        an.figures(c, fb, rim, box, alpha=alpha)
        if u < 0.99:
            c.restore()


def at_stream(an, c, t, key, PR, focus, zoom, warm, x=470, y=1010, s=0.82, gy=860, sun=None, moon=0.0, rays=0,
              before=None, after=None, look="rostam_bare", anchors=False, moon_at=(220, None)):
    """Rostam (one pose) at the stream."""
    cam = Cam(c, focus, zoom)
    stream2(an, c, t, cam, key, warm, gy, sun, moon, moon_at, rays=rays)
    if before:
        before(c, cam)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, x, y, s, 1, PR, t, look)
            tag("")
    an.figures(c, fr, GOLDR, BOX, alpha=185, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, 155)
    return cam


# ------------------------------------------------------------------ on the field
def foot35(an, c, t, lt, dur, key, people, warm, dusk=0.0, zk=0.05, focus=(540, 700), zoom0=0.0, gy=880, horses=None,
           before=None, after=None, anchors=False, box=BOX):
    """People on foot on field35: people = [(x, y, s, face, P, look, tag, rim)], each in its own rim pass; horses =
    (rk, ck, rock, s) draws the two tied horses and the rock first."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    field35(an, c, t, cam, key, gy, warm, dusk)
    if before:
        before(c, cam)
    if horses:
        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, *horses)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), box, alpha=150, anchors=True)
    if anchors:
        ANCH.clear()
        Pen.mode = "anchor"
        for (x, y, s, face, P_, look, nm, rim) in people:
            with Cam(c, focus, zoom)(1.0):
                tag(nm)
                person(c, x, y, s, face, P_, t, look)
                tag("")
        Pen.mode = "fill"
    for (x, y, s, face, P_, look, nm, rim) in people:
        def fp(cc, x=x, y=y, s=s, face=face, P_=P_, look=look, nm=nm):
            with Cam(cc, focus, zoom)(1.0):
                tag(nm)
                person(cc, x, y, s, face, P_, t, look)
                tag("")
        an.figures(c, fp, rim, box, alpha=185)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam, zoom


def circling(c, t, cx, cy, rx, ry, n=5, a=1.0, sz=13.0, col=(36, 18, 24), speed=0.45):
    """Dark birds wheeling round an ellipse: fate turning above their heads."""
    if a <= 0.01:
        return
    pt = paint(C(*col, int(235 * a)))
    for k in range(n):
        ph = t * speed + k / n * math.tau
        x, y = cx + rx * math.cos(ph), cy + ry * math.sin(ph)
        f = math.sin(t * 7.0 + k * 1.7)
        s = sz * (0.85 + 0.25 * math.sin(ph))
        c.drawPath(spath([(x - s, y - s * 0.5 * f), (x - s * 0.4, y - s * 0.15 * f - 2), (x, y, 0),
                          (x + s * 0.4, y - s * 0.15 * f - 2), (x + s, y - s * 0.5 * f), (x + s * 0.4, y + 2),
                          (x, y + 3, 0), (x - s * 0.4, y + 2)]), pt)


def threads(c, pts, t, a=1.0):
    """Pale threads from the sky down to the given points (a man's wrists)."""
    if a <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    for k, q in enumerate(pts):
        if q is None:
            continue
        x0, y0 = q[0] + 70 * math.sin(k * 2.1 + 0.5), 230
        fl = 0.75 + 0.25 * math.sin(t * 3.0 + k)
        S.glow(c, q[0], q[1], 46, (255, 236, 190), 130 * a * fl)
        path = skia.Path()
        path.moveTo(x0, y0)
        path.quadTo((x0 + q[0]) / 2 + 24 * math.sin(t * 0.9 + k), (y0 + q[1]) / 2, q[0], q[1])
        for w, al in ((8.0, 36), (2.4, 160)):
            p.setStrokeWidth(w)
            p.setColor(C(255, 240, 204, int(al * a * fl)))
            c.drawPath(path, p)


def lock2(t, X, Y, s, push=0.0, lr=26.0, ls=26.0, tr=((-16, -396), (34, -268)), ts=((-16, -396), (34, -268)), strain=0.0,
          jr=0.0, js=0.0, d=300.0, hr=-6.0, hs=-6.0):
    """The wrestling hold of p33's grip_poses with free leans (lr / ls, degrees) and hand targets: tr = (front, rear)
    hand targets of Rostam on Sohrab's torso, ts those of Sohrab on Rostam's (each person's own upright frame).
    Returns Rt, St as (x, y, s, face, P)."""
    xr = X - d * s / 2 + push * 46 * s
    xs = X + d * s / 2 + push * 46 * s
    sh = 3.0 * strain * math.sin(t * 23.0)
    lr_, ls_ = lr + sh, ls - sh
    r_pts = [Q._torso_world(p[0], p[1], xs, Y, s, -1, ls_) for p in tr]
    s_pts = [Q._torso_world(p[0], p[1], xr, Y, s, 1, lr_) for p in ts]
    h_r, r_r = [Q._reach(p, xr, Y, s, 1, lr_) for p in r_pts]
    h_s, r_s = [Q._reach(p, xs, Y, s, -1, ls_) for p in s_pts]
    PR = {"hand": h_r, "hand_kind": "fist", "rhand": r_r, "rhand_kind": "fist", "lean": lr_, "jaw": jr, "wind": 0.5,
          "head": hr + 4 * strain * math.sin(t * 3.1), "stance": (int(96 + 20 * push), 86)}
    PS = {"hand": h_s, "hand_kind": "fist", "rhand": r_s, "rhand_kind": "fist", "lean": ls_, "jaw": js, "wind": 0.6,
          "head": hs + 4 * strain * math.sin(t * 2.7 + 1), "stance": (int(96 - 20 * push), 86)}
    return (xr, Y, s, 1, PR), (xs, Y, s, -1, PS)


SXD, SSD = 290, 0.92         # Sohrab on his back: feet at SXD, head toward the right (face -1)
RXD, RSD = 560, 0.9          # Rostam kneeling on his chest, facing his head (face 1)


def two_down(an, c, t, PS, PR, zoom, focus=(540, 700), key="f35d", warm=0.72, dusk=0.0, gy=900, sx=SXD, rx=RXD, ry=-40,
             rs=RSD, ss=SSD, horses=None, before=None, after=None, rlook="rostam", armies=1.0, field_gy=880, fires=0.0,
             extra_r=None, extra_s=None):
    """Sohrab on his back on the bright ground (rose rim), his head to the right, and Rostam kneeling on him (ry=-40) or
    beside him (ry=0) facing his head (gold rim; PR None leaves him out). Both anchor sets ('s:...', 'r:...') are computed
    first, so after(c, cam) can draw at them."""
    cam = Cam(c, focus, zoom)
    R31.field31(an, c, t, cam, key, field_gy, warm, dusk, armies, fires=fires)
    if before:
        before(c, cam)
    if horses:
        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, *horses)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), BOX, alpha=140, anchors=True)

    def fs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("s:")
            person(cc, sx, gy, ss, -1, PS, t, "sohrab")
            tag("")
        if extra_s and Pen.mode != "anchor":
            extra_s(cc)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, rx, gy + ry, rs, 1, PR, t, rlook)
            tag("")
        if extra_r and Pen.mode != "anchor":
            extra_r(cc)
    ANCH.clear()
    Pen.mode = "anchor"
    fs(c)
    if PR is not None:
        fr(c)
    Pen.mode = "fill"
    an.figures(c, fs, COLT, BOX, alpha=200)
    if PR is not None:
        an.figures(c, fr, GOLDR, BOX, alpha=185)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam


def flash(c, a):
    if a > 0.01:
        c.save()
        c.resetMatrix()
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint(C(255, 246, 226, int(200 * clamp(a)))))
        c.restore()


# ================================================================== S01 + TITLE (hook)
def p35_s01(an, c, t):
    """Hook + title: late afternoon by the running stream; Rostam, bare-headed, kneels on the bank facing the sun, his
    hands raised: 'O Creator of the world... give me strength today. Give me victory!' (head and hands lift to the sky;
    the title comes up over him)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L0 = LN(P, "S01", 0)
    up = sstep(L0[0] + 1.4, L0[0] + 2.6, lt)
    PR = plead(t, up, jaw(an, "ROSTAM", t, 7))
    at_stream(an, c, t, "s351", PR, (520, 860), 1.72 + 0.12 * ease(lt / dur), WARM["S01"], sun=SUN35, rays=9)


# ================================================================== S02 recap
def p35_s02(an, c, t):
    """The morning hold on the field: 'On the second day, father and son wrestled on foot...' -- Sohrab on Rostam's chest
    with the dagger high: 'Sohrab had thrown Rostam to the ground...' -- he stands and walks off across the plain toward a
    herd of wild asses, Rostam left lying: 'But Rostam tricked him... and the young hero let him go.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def hold():
        push = 0.4 * math.sin(lt * 1.3 + 0.4)
        Rt, St = Q.grip_poses(t, 470, 1210, 0.95, push, 0.8)
        Q.foot_two(an, c, t, lt, c1 + 0.4, "f352", Q.wrestlers(Rt, St), 0.62, zk=0.05, focus=(540, 900), horses=Q34.HORSES)
        for j in range(3):
            S.dust(c, 330 + 140 * j, 1220, 70, t, (236, 204, 160), 70, j + 90)

    def pin():
        l = lt - c1
        PS = Q34.knee(t, 1.0, lean=0.2, look=0.4)
        PR = Q34.down(t, beg=0.0, lift=0.15, turn=0.4)

        def after(c_, cam_):
            Q34.glint(c_, A("s:tip"), t, 0.6 + 0.4 * math.sin(t * 5))
        Q34.pinned34(an, c, t, PS, PR, 1.14 + 0.05 * ease(l / (c2 - c1 + 0.4)), focus=(560, 500), key="f352b", mood=0.74,
                     after=after, horses=False)

    def free():
        l = lt - c2
        d = dur - c2
        focus = (540, 820)
        zoom = 1.0 + 0.03 * ease(l / d)
        cam = Cam(c, focus, zoom)
        Q34.field34(an, c, t, cam, "f352c", 880, 0.84, 0.05)

        def fo(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q34.onagers(cc, t, l, 600, 905, 0.2, 1, 40, 5, 7)
        an.figures(c, fo, (255, 214, 160), (0, 400, 1080, 1200), alpha=120)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 400, 1080, 0.55, 1, Q34.down(t, 0.0, 0.3 * sstep(1.0, 2.5, l), 0.0, 0.4), t, "rostam")
        an.figures(c, fr, GOLDR, (0, 300, 1080, 1400), alpha=185)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(520, 900, l / d), 1060, 0.55, 1, Q.p_foot(t, 0.0, 2, (100, -300), "fist", mode="walk",
                                                                         phase=l * 4.4, stride=20), t, "sohrab")
        an.figures(c, fs, COLT, (0, 300, 1080, 1400), alpha=200)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, hold), (c1, pin), (c2, free)], 0.35)


# ================================================================== S03 the stream
def p35_s03(an, c, t):
    """By the running stream: Rostam walks along the bank to the water and kneels: 'Free again, Rostam walked to a running
    stream, like a man whose lost soul has come back.' -- wide and low under the verse card: he scoops the water to his
    face again and again, then lifts his hands to God ('He drank, and washed his face, his head and his body...')."""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(2)]
    c1 = L[1][0] - 2.4
    w = WARM["S03"]

    def arrive():
        focus = (540, 840)
        zoom = 1.08 + 0.08 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        stream2(an, c, t, cam, "s353", w, 860, SUN35)
        walk = clamp(lt / 2.6)
        kn = sstep(2.75, 3.15, lt)
        dip = sstep(3.8, 4.8, lt)
        x = mix(260, 470, ease(walk))

        def fa(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, x, 1010, 0.82, 1, Q.p_foot(t, 0.0, 4, (100, -300), "fist", stance=(52, 46), wind=0.6,
                                                     mode="walk" if walk < 1 else "stand", phase=lt * 4.0, stride=18),
                       t, "rostam_bare")

        def fb(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 470, 1010, 0.82, 1, wash(t, dip), t, "rostam_bare")
        figs_x(an, c, kn, fa, fb, GOLDR)
        vig(an, c, 155)

    def verse():
        l = lt - c1
        pray_k = sstep(L[1][1] - 1.9, L[1][1] - 0.9, lt)
        dip, face = wash_cycle(l + 0.6)
        if pray_k > 0:
            dip, face = dip * (1 - pray_k), face * (1 - pray_k)
        PR = wash(t, dip, face) if pray_k < 0.5 else plead(t, 0.5)
        if 0.0 < pray_k < 1.0:
            pw = plead(t, 0.5)
            for k_ in ("hand", "rhand"):
                PR[k_] = (mix(wash(t, dip, face)[k_][0], pw[k_][0], pray_k), mix(wash(t, dip, face)[k_][1], pw[k_][1], pray_k))
            PR["lean"] = mix(wash(t, dip, face)["lean"], pw["lean"], pray_k)
            PR["head"] = mix(wash(t, dip, face)["head"], pw["head"], pray_k)

        def after(c_, cam_):
            drops(c_, A("r:hand"), t, face * (1 - pray_k), 3)
        at_stream(an, c, t, "s353b", PR, (540, 900), 1.0 + 0.03 * ease(l / (dur - c1)), w, x=470, y=1010, s=0.58, gy=860,
                  sun=SUN35, after=after, anchors=True)

    cuts(c, lt, [(0.0, arrive), (c1, verse)], 0.35)


# ================================================================== S04 the prayer
def young_lion(cv, t, x, y, s):
    """Sohrab galloping on his colt with his mace raised, facing left (for a pale vision)."""
    horse(cv, x, y, s, -1, colt(ps(t, 0.0, head=-3, kind="mace", hand=(80, -520), ang=-30, lean=8), t, "gallop", t * 1.6), t)


def p35_s04(an, c, t):
    """Close on Rostam praying, the sun over the water: 'O Creator of the sun and the moon... you have stood by me in
    every battle.' -- 'Today I face a young lion...' (Sohrab's pale vision galloping in the sky) '...and I am old.' (his
    head sinks) -- wider, his hands high, the sun's light gathering on him: 'Give me strength. Give me victory...' -- wide
    and low under the verse card, the sun at the right and a pale moon rising at the left: 'He asked for victory and
    power... not knowing what the sun and the moon had written for him:' -- close on his bowed head, a shadow sweeping
    over the light: '...the turning sky would soon take the crown from his head.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(5)]
    c0 = L[1][0] - 0.3
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 2.4
    c3 = L[4][0] - 0.3
    w = WARM["S04"]

    def close():
        up = sstep(0.2, 1.0, lt)
        PR = plead(t, 0.75 * up, jaw(an, "ROSTAM", t, 7))
        at_stream(an, c, t, "s354", PR, (520, 860), 1.8 + 0.06 * ease(lt / (c0 + 0.4)), w, sun=SUN35, rays=9)

    def lion():
        l = lt - c0
        old = sstep(L[1][1] - 1.4, L[1][1] - 0.4, lt)
        PR = plead(t, 0.75 * (1 - old), jaw(an, "ROSTAM", t, 7))
        PR["head"] = PR["head"] + 8 * old
        vis = sstep(0.2, 1.0, l) * (1 - sstep(L[1][1] - 0.6, L[1][1] + 0.4, lt))

        def before(c_, cam_):
            Q.pale(c_, cam_, vis, lambda cv: young_lion(cv, t, 700 - 40 * ease(l / 3.0), 640, 0.44), (255, 210, 180), 0.4,
                   cx=700, cy=500, r=280, back=(36, 16, 26))
        at_stream(an, c, t, "s354e", PR, (500, 840), 1.12 + 0.04 * ease(l / (c1 - c0 + 0.4)), w, x=360, sun=SUN35, rays=7,
                  before=before)

    def strength():
        l = lt - c1
        PR = plead(t, 1.0, jaw(an, "ROSTAM", t, 7))
        g = sstep(0.4, 2.6, l)

        def after(c_, cam_):
            p = A("r:pneck")
            if p:
                S.glow(c_, p[0], p[1] - 30, 300, (255, 222, 160), 80 * g)
        at_stream(an, c, t, "s354b", PR, (520, 860), 1.62 + 0.08 * ease(l / (c2 - c1 + 0.4)), w, sun=SUN35, rays=11,
                  after=after, anchors=True)

    def verse():
        l = lt - c2
        PR = plead(t, 0.55 + 0.1 * math.sin(t * 0.4))
        at_stream(an, c, t, "s354c", PR, (540, 900), 1.0 + 0.03 * ease(l / (c3 - c2 + 0.4)), w + 0.06, x=500, y=1010, s=0.56,
                  gy=860, sun=SUN35, moon=sstep(0.6, 3.2, l), moon_at=(330, 700), rays=7)

    def crown():
        l = lt - c3
        PR = plead(t, 0.15 * sstep(0.5, 1.5, l))
        PR["head"] = PR["head"] + 4 * sstep(1.0, 3.0, l)
        sh = sstep(0.3, 2.6, l)

        def after(c_, cam_):
            x = mix(-600, 1300, clamp((l - 0.2) / 3.2))
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeLinear([skia.Point(x - 520, 0), skia.Point(x + 520, 0)],
                                                       [C(12, 6, 18, 0), C(12, 6, 18, 150), C(12, 6, 18, 0)], [0.0, 0.5, 1.0]))
            c_.save()
            c_.resetMatrix()
            c_.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), p)
            c_.restore()
            R.shade(c_, 0.55 * sh, 520, 560)
        at_stream(an, c, t, "s354d", PR, (500, 800), 2.25 + 0.1 * ease(l / (dur - c3)), w + 0.06, sun=SUN35, rays=9,
                  after=after)

    cuts(c, lt, [(0.0, close), (c0, lion), (c1, strength), (c2, verse), (c3, crown)], 0.35)


# ================================================================== S05 back to the field
def p35_s05(an, c, t):
    """Rostam, his helmet on again, rides Rakhsh slowly back across the plain, his head low: 'From the stream he rode
    back to the battlefield, his heart full of worry, his face pale.'"""
    lt, dur = loc(an, "S05", t)
    w = WARM["S05"]
    u = clamp(lt / dur)
    rp = pr(t, 0.0, head=11 + 2 * math.sin(t * 0.8), kind="oxmace", hand=(110, -330), ang=14)
    Rt = (mix(160, 470, u), 1080, 0.74, 1, rakhsh(rp, t, "walk", lt * 1.15))
    focus = (540, 780)
    zoom = 1.0 + 0.05 * ease(u)
    R.duel(an, c, t, focus, zoom, lambda cm: field35(an, c, t, cm, "f355", 880, w), Rt, None, anchors=True)
    vig(an, c, 150)


# ================================================================== S06 Sohrab comes
def p35_s06(an, c, t):
    """Wide: Sohrab gallops in from the right across the plain, a lasso coiled on his arm and a bow in his hand ('And
    Sohrab came galloping like a raging elephant...') -- close, his colt rearing in the dust as
    he roars: 'He came roaring, and his horse shook the earth.' -- Rostam close on Rakhsh, still, watching: 'Rostam
    stared at him in wonder...' -- Sohrab close, mocking, his open hand out: 'So... the old man who escaped the lion's
    claws has come back!' -- Rostam close, the ox-headed mace pointing at the ground: 'Get down, boy. Let us finish
    this.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3
    w = WARM["S06"]

    def charge():
        d = c1 + 0.4
        u = clamp(lt / d)
        x = mix(1260, 300, u)
        rp = ps(t, 0.0, head=-4, kind="bow", hand=(96, -330), ang=40, lean=8, wind=1.2)
        focus = (540, 900)
        cam = Cam(c, focus, 1.0)
        field35(an, c, t, cam, "f356", 880, w)

        def fs(cc):
            with Cam(cc, focus, 1.0)(1.0):
                tag("s:")
                horse(cc, x, 1070, 0.72, -1, colt(rp, t, "gallop", t * 2.2), t)
                tag("")
            T27.coil(cc, A("s:rhand_up"), 0.72, 56)
        an.figures(c, fs, COLT, (0, 300, 1080, 1500), alpha=200, anchors=True)
        with cam(1.0):
            Q17.trail(c, x, 1060, lt, t, 1.0, 1, 9)
        vig(an, c, 150)

    def roar():
        l = lt - c1
        rr = 18 * math.sin(clamp(l / 1.8) * math.pi)
        jw = 9 * (0.55 + 0.45 * math.sin(t * 11)) * sstep(0.2, 0.5, l) * (1 - sstep(2.4, 2.9, l))
        rp = ps(t, jw, head=-8, kind="bow", hand=(110, -430), ang=20, lean=-4, wind=1.2)

        def after(c_, cam_):
            for k in range(3):
                S.dust(c_, 560 + 120 * k, 1390, 120, t, (236, 204, 160), 100 * (1 - 0.5 * sstep(2.5, 3.5, l)), k + 50)
        R31.close31(an, c, t, l, c2 - c1 + 0.4, "c356", "sohrab", rp, warm=w, zk=0.06,
                    hp={"rear": rr} if rr > 1 else None, after=after)

    def stare():
        l = lt - c2
        rp = pr(t, 0.0, head=4 + 4 * sstep(0.5, 2.5, l), kind="oxmace", hand=(110, -330), ang=10)
        R31.close31(an, c, t, l, c3 - c2 + 0.4, "c356b", "rostam", rp, warm=w, zk=0.07)

    def taunt():
        l = lt - c3
        g = sstep(0.2, 0.8, l)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-3 * g, kind="open", hand=(mix(90, 170, g), mix(-300, -350, g)),
                rhand=(-20, -290), rprop="bow", bow=50)
        R31.close31(an, c, t, l, c4 - c3 + 0.4, "c356c", "sohrab", rp, warm=w, zk=0.06)

    def finish():
        l = lt - c4
        k = sstep(0.4, 1.2, l)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=2, kind="oxmace", hand=(mix(110, 160, k), mix(-330, -380, k)),
                ang=mix(10, 72, k))
        R31.close31(an, c, t, l, dur - c4, "c356d", "rostam", rp, warm=w, zk=0.07)

    cuts(c, lt, [(0.0, charge), (c1, roar), (c2, stare), (c3, taunt), (c4, finish)], 0.3)


# ================================================================== S07 the horses tied again; the hold
def p35_s07(an, c, t):
    """Rakhsh and the colt tied to the rock again, the two men walking out from them, dark birds wheeling over the
    field: 'Once again they tied their horses... and evil fate was turning above their heads.' -- they
    walk at each other and lock, each gripping the other's belt: 'They took hold of each other's belts, and wrestled.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    w = WARM["S07"]
    horses = ((330, 970), (750, 970), (540, 976), 0.5)

    def tie():
        u = clamp((lt - 0.4) / 3.2)
        mode = "walk" if u < 1 else "stand"
        PR = Q.p_foot(t, 0.0, 2, (100, -300), "oxmace", 70, stance=(50, 44), mode=mode, phase=lt * 4.2, stride=18)
        PS = Q.p_foot(t, 0.0, 2, (100, -300), "fist", stance=(50, 44), mode=mode, phase=lt * 4.2 + 1, stride=18)
        people = [(mix(330, 200, u), 1130, 0.62, 1, PR, "rostam", "r:", GOLDR),
                  (mix(750, 880, u), 1130, 0.6, -1, PS, "sohrab", "s:", COLT)]

        def before(c_, cam_):
            with cam_(0.6):
                circling(c_, t, 540, 600, 330, 44, 5, sstep(0.4, 1.8, lt))
        foot35(an, c, t, lt, c1 + 0.4, "f357", people, w, zk=0.03, focus=(540, 980), gy=880, horses=horses, before=before)

    def lock():
        l = lt - c1
        d = dur - c1
        meet = 1.1
        u = clamp(l / meet)
        hold = sstep(meet - 0.2, meet + 0.5, l)
        strain = sstep(meet + 0.4, meet + 1.4, l)
        push = 0.3 * math.sin((l - meet) * 0.9) * strain
        gap = 220 * (1 - ease(u))
        rest = (Q.p_foot(t, 0.0, -2, (100, -300), "fist", rhand=(-30, -262)),
                Q.p_foot(t, 0.0, -2, (100, -300), "fist", rhand=(-30, -262)))
        Rt, St = Q.grip_poses(t, 470, 1210, 0.95, push, strain, hold=hold, rest=rest, dr=gap, ds=gap)
        if u < 1:
            for (T_, ph_) in ((Rt, 0.0), (St, 1.0)):
                T_[4].update(mode="walk", phase=l * 5.0 + ph_, stride=22)
        foot35(an, c, t, l, d, "f357b", Q.wrestlers(Rt, St), w, zk=0.07, focus=(540, 900), horses=HORSES)
        if strain > 0.05:
            for j in range(3):
                S.dust(c, 330 + 140 * j, 1220, 70, t, (236, 204, 160), 90 * strain, j + 70)

    cuts(c, lt, [(0.0, tie), (c1, lock)], 0.35)


# ================================================================== S08 fate
def p35_s08(an, c, t):
    """Wide and low under the verse card, the light dimming over the field as the two strain in the hold: 'When evil fate
    grows angry, it turns hard granite into wax.' -- closer: the hold moves back toward Sohrab; he looks up, pale threads
    running from the sky to his wrists: '...as if the high sky had tied his hands.' -- close on the two heads: 'Your
    strength... where did it come from, old man?' -- 'From God, boy.'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.25
    w = WARM["S08"]

    def verse():
        push = 0.3 * math.sin(lt * 1.4)
        Rt, St = Q.grip_poses(t, 470, 1330, 0.7, push, 0.9)

        def after(c_, cam_):
            R.shade(c_, 0.4 * sstep(0.5, 3.5, lt), 540, 1100)
        foot35(an, c, t, lt, c1 + 0.4, "f358", Q.wrestlers(Rt, St), w, dusk=0.06, zk=0.03, focus=(540, 980), gy=1000,
               horses=((700, 1120), (1000, 1120), (850, 1124), 0.3), after=after)
        for j in range(3):
            S.dust(c, 380 + 100 * j, 1340, 60, t, (236, 204, 160), 70, j + 30)

    def bound():
        l = lt - c1
        push = mix(0.0, 0.7, sstep(0.5, 4.5, l))
        look = sstep(1.4, 2.8, l)
        Rt, St = lock2(t, 500, 1400, 1.3, push, 26 + 6 * push, 26 - 8 * push, strain=1.0, hs=-6 - 14 * look)

        def after(c_, cam_):
            threads(c_, [A("s:hand"), A("s:rhand")], t, sstep(1.6, 3.0, l) * (1 - sstep(4.6, 5.3, l)))
        foot35(an, c, t, l, c2 - c1 + 0.4, "f358b", Q.wrestlers(Rt, St), w, dusk=0.06, zk=0.05, focus=(520, 820),
               anchors=True, after=after)

    def heads():
        l = lt - c2
        push = mix(0.7, 1.0, sstep(L[3][0] - c2 - 0.2, L[3][0] - c2 + 1.0, l))
        Rt, St = lock2(t, 540, 1900, 2.1, push, 26 + 6 * push, 26 - 8 * push, strain=1.0, jr=jaw(an, "ROSTAM", t, 8),
                       js=jaw(an, "SOHRAB", t, 8), hs=-8)
        foot35(an, c, t, l, dur - c2, "f358c", Q.wrestlers(Rt, St), w, dusk=0.06, zk=0.06, focus=(540, 760))

    cuts(c, lt, [(0.0, verse), (c1, bound), (c2, heads)], 0.3)


# ================================================================== S09 + END the throw
NECK, CHEST = (-8, -446), (34, -372)          # where Rostam seizes Sohrab (Sohrab's own frame): the back of the neck, the chest


def p35_s09(an, c, t):
    """Close on the heads: Rostam's hands move up to Sohrab's neck and chest: 'Rostam reached out, and seized the young
    leopard by the chest and the neck.' -- medium: he bends Sohrab backwards, the young man's head thrown back: 'He bent
    the young hero's back...' -- he heaves him up and slams him down on his back in a burst of dust: 'Like a lion, Rostam
    threw him to the ground.' -- Rostam kneels on his chest, his hand going to his belt; the dagger comes out and rises,
    a cold gleam: 'But he knew that this young lion would not stay down for long...' (END: the blade high)"""
    lt = t - an.start["S09"]
    dur = an.end["END"] - an.start["S09"]
    L = [LN(P, "S09", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    w = WARM["S09"]

    def seize():
        k = sstep(0.8, 2.6, lt)
        tr = ((mix(-16, NECK[0], k), mix(-396, NECK[1], k)), (mix(34, CHEST[0], k), mix(-268, CHEST[1], k)))
        Rt, St = lock2(t, 540, 1900, 2.1, 0.75, 30, 20, tr=tr, strain=1.0, hs=-8 - 4 * k)
        foot35(an, c, t, lt, c1 + 0.4, "f359", Q.wrestlers(Rt, St), w, dusk=0.08, zk=0.06, focus=(540, 760))

    def bend():
        l = lt - c1
        k = sstep(0.3, 3.8, l)
        Rt, St = lock2(t, 470, 1210, 0.95, mix(0.7, 1.15, k), mix(30, 42, k), mix(20, -22, k), tr=(NECK, CHEST),
                       strain=1.0 - 0.4 * k, hs=mix(-10, -30, k))
        foot35(an, c, t, l, c2 - c1 + 0.4, "f359b", Q.wrestlers(Rt, St), w, dusk=0.08, zk=0.06, focus=(540, 900),
               horses=HORSES)
        for j in range(3):
            S.dust(c, 380 + 140 * j, 1220, 70, t, (236, 204, 160), 80, j + 60)

    def throw_():
        l = lt - c2
        sp = L[2][0] - c2
        lift = sstep(sp + 0.1, sp + 1.2, l)
        thr = sstep(sp + 1.5, sp + 2.1, l)
        landed = l >= sp + 2.1
        Yg, s = 1010, 0.72
        xr = 300
        focus, zoom = (540, 980), 1.0 + 0.03 * ease(l / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        field35(an, c, t, cam, "f359c", 880, w, 0.08)

        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, (890, 950), (1130, 950), (1010, 954), 0.26)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), BOX, alpha=140, anchors=True)
        PRl, _, ang = Q34.lift_poses(t, 0, Yg, s, lift, thr)
        ANCH.clear()
        Pen.mode = "anchor"
        with Cam(c, focus, zoom)(1.0):
            tag("r:")
            person(c, xr, Yg, s, 1, PRl, t, "rostam")
            tag("")
        Pen.mode = "fill"
        hnd = A("r:hand")
        zs = s * zoom
        gyp = focus[1] + (Yg - focus[1]) * zoom
        fx = focus[0] + (xr + 250 * s - focus[0]) * zoom          # where Sohrab's feet land (screen)

        def fs(cc):
            if landed:
                with Cam(cc, focus, zoom)(1.0):
                    person(cc, xr + 250 * s, Yg, s, -1, Q34.down(t, 0.0, 0.0, 0.0, 0.3), t, "sohrab")
            elif hnd:
                PSh = {"hand": (100, -420), "hand_kind": "open", "rhand": (-60, -440), "rhand_kind": "open",
                       "head": -16, "stance": (40, 60), "wind": 1.0}
                hx = mix(hnd[0] + 100 * zs * (1 - sstep(0.0, 0.7, lift)), fx + 262 * zs, ease(thr))
                hy = mix(hnd[1], gyp - 60 * zs, ease(thr) ** 1.6)
                P13.held(cc, hx, hy, zs, -ang, -1, PSh, t, "sohrab")
        an.figures(c, fs, COLT, BOX, alpha=200)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, xr, Yg, s, 1, PRl, t, "rostam")
        an.figures(c, fr, GOLDR, BOX, alpha=185)
        if l > sp + 2.0:
            P16.dust_puff(c, fx + 220 * zs, gyp - 30, t, sp + 2.1, l, 1.6)
            P16.dust_puff(c, fx + 60 * zs, gyp - 20, t, sp + 2.2, l, 1.2)
        sh = 8 * math.exp(-max(0.0, l - sp - 2.1) * 8) * (l > sp + 2.1)
        if sh > 0.2:
            c.translate(sh * math.sin(l * 70), 0)
        vig(an, c, 150)

    def blade():
        l = lt - c3
        d = dur - c3
        up = sstep(1.0, 3.6, l)
        PR = Q34.knee(t, up, lean=0.3 * up, dagger=l > 0.9, look=0.5)
        PR["hand"] = (mix(40, PR["hand"][0], sstep(0.2, 1.0, l)), mix(-262, PR["hand"][1], sstep(0.2, 1.0, l)))
        strug = 0.3 + 0.25 * math.sin(t * 2.3)
        PS = Q34.down(t, beg=strug * (1 - 0.5 * up), lift=0.35, turn=0.3)

        def after(c_, cam_):
            Q34.glint(c_, A("r:tip"), t, sstep(2.4, 3.6, l) * (0.6 + 0.4 * math.sin(t * 5)))
        two_down(an, c, t, PS, PR, 1.16 + 0.1 * ease(l / d), focus=(560, 480), key="f359d", warm=w, dusk=0.12,
                 after=after)

    cuts(c, lt, [(0.0, seize), (c1, bend), (c2, throw_), (c3, blade)], 0.3)


P35 = {"S01": p35_s01, "TITLE": p35_s01, "S02": p35_s02, "S03": p35_s03, "S04": p35_s04, "S05": p35_s05, "S06": p35_s06,
       "S07": p35_s07, "S08": p35_s08, "S09": p35_s09, "END": p35_s09}
SHIFT35 = {}

register(P35, SHIFT35)
