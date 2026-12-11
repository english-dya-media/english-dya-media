"""Part 36 (The Armband; row 18 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p35_scenes (and through it parts 15-34's helpers) and registers part 36's shots.
New here, to reuse: s_pt() (a point on Sohrab lying on his back, head to the right), r_reach() (a world point as a hand
target of Rostam kneeling beside him), beside() (Rostam kneeling at Sohrab's side, leaning over him; RX/RY), dying()
(Sohrab on his back: lift raises his head, writhe twists him, hands anywhere), dropped() (a dagger falling from a hand to
the ground, puppet pen), birds_up() (birds bursting up from the plain), vis() (a pale vision on a soft dark halo, placed
for the close shots), boys(), weeping(), jewel_tie() (Tahmineh tying the jewel on Sohrab's arm, with the jewel itself drawn
bright at his arm), zhendeh_falls() (Zhendeh Razm struck down, as a red memory), shreds() (torn cloth flying), dust_fall()
(dust poured from raised hands). The light runs from late afternoon to sunset (WARM, DUSK). Line timings come from
p36/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p11_scenes as P11
import p13_scenes as P13
import p16_scenes as P16
import p25_scenes as Y
import p26_scenes as Y26
import p29_scenes as R
import p30_scenes as R30
import p31_scenes as R31
import p33_scenes as Q
import p34_scenes as Q34
import p35_scenes as F
from ep01_scenes import loc, jaw, get, vig, tag, A, INK
from p05_scenes import register
from p07_scenes import LN, gem
from p11_scenes import COLT
from p13_scenes import cuts

GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, F.colt
pr, ps = R30.pr, R30.ps
P = "p36"
WARM = {"S01": 0.88, "S02": 0.8, "S03": 0.82, "S04": 0.84, "S05": 0.86, "S06": 0.88, "S07": 0.9, "S08": 0.92, "S09": 0.95}
DUSK = {"S01": 0.18, "S02": 0.06, "S03": 0.1, "S04": 0.12, "S05": 0.15, "S06": 0.18, "S07": 0.2, "S08": 0.24, "S09": 0.3}
GY = 900                     # the ground the two are on
RX, RY, RS = 430, 0, 0.9     # Rostam kneeling at Sohrab's side, facing his head
SX, SS = F.SXD, F.SSD        # Sohrab on his back: feet at SX, head to the right
BOX = (0, 0, 1080, 1700)
PALE = (255, 222, 190)


# ------------------------------------------------------------------ the two on the ground
def s_pt(h, up=0.0):
    """A world point on Sohrab lying on his back: h = height from his feet (his own units), up = toward his front (up)."""
    return (SX + h * SS, GY - 56 * 1.05 * SS - up * SS)


def r_reach(p, lean):
    """A world point as a hand target of Rostam kneeling beside Sohrab (RX, GY + RY, RS) with his torso leaning by lean."""
    return F.kreach(((p[0] - RX) / RS, (p[1] - (GY + RY)) / RS), lean)


def beside(t, lean=26.0, head=16.0, hand=None, rhand=None, kind="open", rkind="open", jw=0.0, **kw):
    """Rostam kneeling at Sohrab's side, leaning over him; hand / rhand are world targets (None: on his thigh)."""
    P_ = {"mode": "kneel", "lean": lean, "head": head + 1.5 * math.sin(t * 0.7), "jaw": jw, "wind": 0.5,
          "hand_kind": kind, "rhand_kind": rkind}
    P_["hand"] = r_reach(hand, lean) if hand else F.kreach((90, -140), lean)
    P_["rhand"] = r_reach(rhand, lean) if rhand else F.kreach((40, -150), lean)
    P_.update(kw)
    return P_


SHOULDER, CHEST, ARM = (410, 30), (350, 42), (330, 20)


def holding(t, lean=26.0, head=16.0, jw=0.0, **kw):
    """Rostam's hands on Sohrab's shoulder and chest."""
    return beside(t, lean, head, s_pt(*SHOULDER), s_pt(*CHEST), jw=jw, **kw)


def dying(t, lift=0.0, jw=0.0, turn=0.0, writhe=0.0, chest=0.0, hand=None, rhand=None):
    """Sohrab on his back: lift raises his head, turn turns it toward Rostam, writhe twists him in pain, chest 0..1
    brings his front hand to the wound."""
    P_ = Q34.down(t, 0.0, lift, jw, turn)
    w = writhe * math.sin(t * 3.1)
    P_["head"] = P_["head"] + 8 * w
    P_["lean"] = 3 * w
    h = (mix(40, 54, chest), mix(-300, -376, chest))
    P_["hand"], P_["hand_kind"] = (h[0] + 10 * w, h[1]) if hand is None else hand, "open" if chest > 0.4 else "fist"
    if rhand is not None:
        P_["rhand"], P_["rhand_kind"] = rhand, "open"
    return P_


def scene2(an, c, t, PS, PR, zoom, focus, key, sid, after=None, before=None, rx=RX, ry=RY, extra_r=None, extra_s=None,
           fires=0.0):
    return F.two_down(an, c, t, PS, PR, zoom, focus, key, WARM[sid], DUSK[sid], GY, SX, rx, ry, RS, SS, before=before,
                      after=after, extra_r=extra_r, extra_s=extra_s, fires=fires)


SF, SZ = (741, 900), 2.2             # Sohrab close: his head and chest low in the frame, the sky above him (Rostam off frame)
VX, VY, VS = 652, 742, 0.4           # where a pale vision stands in Sohrab's close shots (world)
HALO = (652, 628, 210)
RF, RZ = (500, 540), 1.9             # Rostam close: kneeling at Sohrab's side, his helmet clear of the header


def s_close(an, c, t, PS, sid, key, l, d, before=None, after=None, zk=0.08):
    """Sohrab close, alone in the frame."""
    return scene2(an, c, t, PS, None, SZ + zk * ease(l / max(d, 0.1)), SF, key, sid, before=before, after=after)


def r_close(an, c, t, PS, PR, sid, key, l, d, before=None, after=None, extra_r=None, zk=0.08):
    """Rostam close, kneeling at Sohrab's side (Sohrab low at the right)."""
    return scene2(an, c, t, PS, PR, RZ + zk * ease(l / max(d, 0.1)), RF, key, sid, before=before, after=after,
                  extra_r=extra_r)


def sgy(focus, zoom, y=GY):
    """Screen y of a world y in a two-shot camera."""
    return focus[1] + (y - focus[1]) * zoom


# ------------------------------------------------------------------ props and effects
def dropped(cc, p, u, gy_screen, s=1.0, ang0=150.0):
    """A dagger falling from p (screen) to the ground, turning over (puppet pen, inside a figures pass)."""
    if p is None:
        return
    k = clamp(u)
    x = p[0] + 40 * s * k
    y = mix(p[1], gy_screen - 10 * s, k * k)
    cc.save()
    cc.translate(x, y)
    cc.rotate(ang0 + 230 * k)
    cc.scale(s, s)
    fillp(cc, spath([(-6, -14, 0), (6, -14, 0), (5, -60), (2, -100), (0, -118, 0), (-3, -98), (-5, -60)]))
    fillp(cc, spath([(-18, -18, 0), (18, -18, 0), (15, -10, 0), (-15, -10, 0)]))
    fillp(cc, ppath([(-3.5, -10), (3.5, -10), (3.5, 14), (-3.5, 14)]))
    cc.restore()


def birds_up(c, l, x0, y0, n=9, seed=5, col=(30, 14, 20), a=1.0):
    """A flock bursting up from the plain at (x0, y0) and flying off (l = time since the burst)."""
    if a <= 0.01 or l < 0:
        return
    rnd = random.Random(seed)
    pt = paint(C(*col, int(235 * a)))
    for k in range(n):
        vx, vy = rnd.uniform(-260, 260), rnd.uniform(-420, -240)
        sz = rnd.uniform(9, 15)
        x = x0 + rnd.uniform(-60, 60) + vx * l
        y = y0 + vy * l + 40 * l * l
        f = math.sin(l * 16 + k * 1.3)
        c.drawPath(spath([(x - sz, y - sz * 0.5 * f), (x - sz * 0.4, y - sz * 0.15 * f - 2), (x, y, 0),
                          (x + sz * 0.4, y - sz * 0.15 * f - 2), (x + sz, y - sz * 0.5 * f), (x + sz * 0.4, y + 2),
                          (x, y + 3, 0), (x - sz * 0.4, y + 2)]), pt)


def vis(c, cam, a, draw, cx, cy, r=230, col=PALE, back=(36, 16, 26), k=0.4):
    """A pale vision drawn over a soft dark halo centred at (cx, cy) (world)."""
    Q.pale(c, cam, a, draw, col, k, back=back, r=r, cx=cx, cy=cy)


def boys(cv, t, x, y, s):
    """Two boys running after a ball (for a pale vision)."""
    for k, (dx, ph) in enumerate(((-110, 0.0), (90, 1.7))):
        P_ = {"mode": "walk", "phase": t * 6.0 + ph, "stride": 30, "hand": (60, -330 + 20 * math.sin(t * 6 + ph)),
              "hand_kind": "open", "rhand": (-60, -300), "rhand_kind": "fist", "lean": 8, "head": -4, "wind": 0.8}
        person(cv, x + dx + 20 * math.sin(t * 1.3 + k), y, s, 1 if k == 0 else -1, P_, t, "boy")
    bx = x - 20 + 70 * math.sin(t * 1.6)
    by = y - 30 * s - abs(math.sin(t * 3.2)) * 120 * s
    cv.drawCircle(bx, by, 22 * s, anim.ink())


def weeping(cv, t, x, y, s, face=-1):
    """Tahmineh, one hand over her eyes (for a pale vision)."""
    person(cv, x, y, s, face, {"hand": (54, -478), "hand_kind": "open", "rhand": (-30, -262), "head": 10 + 2 * math.sin(t * 1.4),
                               "lean": 4, "wind": 0.4}, t, "tahmineh")


def jewel_tie(cv, t, x, y, s, u):
    """Tahmineh (left) tying the jewel on Sohrab's arm (right; in his armour, arm held out); u 0..1 brings her hands to
    his arm. Anchors 'v:hand_up' (his upper arm) come from an anchor pass inside the vision."""
    PS_ = {"hand": (120, -330), "hand_kind": "open", "rhand": (-30, -262), "head": 8, "wind": 0.5}
    PT_ = {"hand": (mix(60, 190, u), mix(-300, -352, u)), "hand_kind": "open", "rhand": (mix(-20, 170, u), mix(-262, -330, u)),
           "rhand_kind": "open", "head": 12, "lean": 6 * u, "wind": 0.4}
    mode = Pen.mode
    Pen.mode = "anchor"
    tag("v:")
    person(cv, x + 120 * s, y, s, -1, PS_, t, "sohrab")
    tag("")
    Pen.mode = mode
    person(cv, x + 120 * s, y, s, -1, PS_, t, "sohrab")
    person(cv, x - 150 * s, y, s * 0.95, 1, PT_, t, "tahmineh")


def zhendeh_falls(cv, t, x, y, s, u, strike=False, k=0.0):
    """Zhendeh Razm standing, then struck down (u 0..1); strike draws Rostam in Turkish clothes before him, his fist
    driving forward (k 0..1)."""
    P0 = {"hand": (60, -300), "hand_kind": "fist", "rhand": (-30, -262), "head": -2, "wind": 0.6}
    if u <= 0.001:
        person(cv, x, y, s, -1, P0, t, Y.ZHENDEH)
    else:
        Y26.fallen(cv, x, y, s, u, t, P0, Y.ZHENDEH, -1)
    if strike:
        person(cv, x - 260 * s, y, s * 1.05, 1, {"hand": (mix(80, 200, k), mix(-330, -430, k)), "hand_kind": "fist",
                                                 "rhand": (-40, -280), "lean": 8 * k, "head": 2, "wind": 0.7}, t, Y.ROSTAM_TURK)


CLOTH = [[(-16, -8), (14, -12), (12, 9), (-14, 10)], [(-10, -12), (12, -6), (9, 12), (-12, 7)], [(-18, -5), (16, -7), (14, 6), (-15, 8)],
         [(-8, -14), (10, -12), (8, 14), (-10, 12)]]


def shreds(c, p, t0, l, s=1.0, gy=None):
    """Torn cloth flying from p and settling (plain ink, drawn after the figures)."""
    if p is None or l < t0:
        return
    R30.shards(c, p, t0, l, CLOTH * 2, 31, s, gy, (-320, 320), (-520, -260))


def dust_fall(c, p, t, a=1.0, seed=0, col=(210, 170, 120)):
    """Dust poured from raised hands at p, falling past the head."""
    if p is None or a <= 0.01:
        return
    rnd = random.Random(seed)
    for k in range(26):
        ph = rnd.uniform(0, 1)
        u = (t * 0.9 + ph) % 1.0
        x = p[0] + rnd.uniform(-30, 30) + 18 * math.sin(t * 2 + k)
        y = p[1] + 10 + 260 * u
        c.drawCircle(x, y, 2.6 + 1.5 * rnd.random(), paint(C(*col, int(200 * a * (1 - u)))))
    S.dust(c, p[0], p[1] + 120, 70, t, col, 70 * a, seed + 7)


def light_dim(c, a, cx=540, cy=700):
    """The world going dark before someone's eyes (a deep, pulsing shade)."""
    if a <= 0.01:
        return
    c.save()
    c.resetMatrix()
    R.shade(c, a, cx, cy)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint(C(6, 2, 10, int(110 * clamp(a)))))
    c.restore()


# ================================================================== S01 + TITLE (hook)
def p36_s01(an, c, t):
    """Hook + title: sunset; Sohrab on his back, his head lifted toward the man kneeling over him with a dagger: 'My
    father will take revenge for me... my father, Rostam!' -- close on Rostam: his head jerks up, the dagger slips out of
    his hand and falls: 'Rostam...?!' (the title comes up over him)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][0] - 0.25

    def words():
        PS = dying(t, lift=0.65, jw=jaw(an, "SOHRAB", t, 8), turn=-0.4, chest=0.8)
        PR = beside(t, 24, 18, s_pt(*SHOULDER), None, kind="dagger", dagger=150)
        scene2(an, c, t, PS, PR, 1.7 + 0.06 * ease(lt / (c1 + 0.4)), (620, 860), "f361", "S01")

    def shock():
        l = lt - c1
        jerk = sstep(0.0, 0.35, l)
        drop = sstep(0.5, 1.3, l)
        PS = dying(t, lift=0.4, turn=-0.4, chest=0.8)
        PR = beside(t, mix(24, 6, jerk), mix(18, -10, jerk), None, None, kind="dagger" if drop < 0.01 else "open",
                    jw=jaw(an, "ROSTAM", t, 7), dagger=150)
        PR["hand"] = F.kreach((mix(90, 130, jerk), mix(-140, -220, jerk)), PR["lean"])
        zoom = RZ + 0.08 * ease(l / (dur - c1))

        def ex(cc):
            if 0.0 < drop:
                dropped(cc, A("r:hand"), drop, sgy(RF, zoom), 0.9 * zoom)
        scene2(an, c, t, PS, PR, zoom, RF, "f361b", "S01", extra_r=ex)

    cuts(c, lt, [(0.0, words), (c1, shock)], 0.2)


# ================================================================== S02 the stab
def p36_s02(an, c, t):
    """A memory of the duel, the two riders face to face, maces up: 'For two days, father and son had fought...' --
    Rostam kneeling on Sohrab's chest, Sohrab struggling under him: 'Rostam had thrown Sohrab to the ground...' -- the
    dagger rises, a gleam; it comes down ('...and tore open the young hero's chest'): a white flash, and birds burst up
    from the plain into the red sky."""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    tear = L[2][0] + 3.0                # "...and tore open"
    w, dk = WARM["S02"], DUSK["S02"]

    def duel():
        rpR = pr(t, 0.0, head=-2, kind="oxmace", hand=(90, -520), ang=-20)
        rpS = ps(t, 0.0, head=-2, kind="mace", hand=(90, -520), ang=-25)
        Rt = (250, 1070, 0.84, 1, rakhsh(rpR, t))
        St = (850, 1070, 0.8, -1, colt(rpS, t))
        R31.two31(an, c, t, lt, c1 + 0.4, "f362", Rt, St, 0.6, 0.0, zk=0.05, focus=(540, 700))
        R.air_dust(c, t, 1000, 0.6, 4, 50)
        vig(an, c, 150)

    def pinned():
        l = lt - c1
        strug = sstep(0.3, 1.0, l) * (0.55 + 0.45 * math.sin(t * 2.6))
        PS = Q34.down(t, beg=strug, lift=0.4, turn=0.3)
        PR = Q34.knee(t, 0.15, lean=0.2, dagger=True, look=0.6)
        scene2(an, c, t, PS, PR, 1.18 + 0.05 * ease(l / (c2 - c1 + 0.4)), (560, 560), "f362b", "S02", rx=F.RXD, ry=-40)

    def stab():
        l = lt - c2
        tk = tear - c2
        up = sstep(0.2, 1.4, l) * (1 - sstep(tk - 0.12, tk + 0.05, l))
        hit = l >= tk
        if l < tk + 0.35:
            PS = Q34.down(t, beg=0.5 * (1 - sstep(tk - 0.3, tk, l)), lift=0.4, turn=0.3)
            PR = Q34.knee(t, up, lean=0.3 * up, dagger=True, look=0.6)

            def after(c_, cam_):
                Q34.glint(c_, A("r:tip"), t, sstep(0.8, 1.4, l) * (1 - sstep(tk - 0.2, tk, l)))
                F.flash(c_, (1 - clamp((l - tk) / 0.35)) if hit else 0.0)
            scene2(an, c, t, PS, PR, 1.3 + 0.06 * ease(l / tk), (560, 520), "f362c", "S02", rx=F.RXD, ry=-40, after=after)
        else:
            m = l - tk - 0.35
            focus, zoom = (540, 760), 1.0 + 0.02 * m
            cam = Cam(c, focus, zoom)
            F.field35(an, c, t, cam, "f362d", 1040, 0.9, 0.32)
            birds_up(c, m + 0.2, 560, 1000, 11, 7)
            vig(an, c, 160)
            F.flash(c, 0.5 * (1 - clamp(m / 0.4)))

    cuts(c, lt, [(0.0, duel), (c1, pinned), (c2, stab)], 0.3)


# ================================================================== S03 his first words
def p36_s03(an, c, t):
    """Sohrab on his back, Rostam kneeling at his side, the dagger hanging from his hand: 'Sohrab twisted in pain, and
    gave a long sigh.' -- Sohrab close: 'This came upon me from myself...' -- he looks up past Rostam at the sky: 'You are
    not to blame. This crooked old sky raised me up... and quickly cut me down.' -- wider, two boys playing with a ball
    as a pale vision in the sky: 'Boys my age are still playing games... and here I lie in the dust.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    dag = dict(kind="dagger", dagger=150)

    def writhe():
        PS = dying(t, lift=0.3 + 0.2 * math.sin(t * 2.0), writhe=1.0 - sstep(2.0, 3.4, lt), chest=1.0)
        PR = beside(t, 20, 14, None, None, **dag)
        scene2(an, c, t, PS, PR, 1.22 + 0.05 * ease(lt / (c1 + 0.4)), (600, 700), "f363", "S03")

    def myself():
        l = lt - c1
        PS = dying(t, lift=0.45, jw=jaw(an, "SOHRAB", t, 8), turn=-0.6, chest=0.9)
        s_close(an, c, t, PS, "S03", "f363b", l, c2 - c1 + 0.4)

    def sky():
        l = lt - c2
        up = sstep(0.2, 1.2, l)
        PS = dying(t, lift=0.2, jw=jaw(an, "SOHRAB", t, 8), turn=0.8 * up, chest=0.9 * (1 - up),
                   hand=(mix(54, 150, up), mix(-376, -520, up)) if up > 0.01 else None)
        s_close(an, c, t, PS, "S03", "f363c", l, c3 - c2 + 0.4, zk=-0.12)

    def boys_shot():
        l = lt - c3
        a = sstep(0.4, 1.4, l)
        PS = dying(t, lift=0.25, jw=jaw(an, "SOHRAB", t, 8), turn=0.3, chest=0.6)
        PR = beside(t, 24, 18, None, None, **dag)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: boys(cv, t, 560, 700, 0.42), 560, 560, 240)
        scene2(an, c, t, PS, PR, 1.45 + 0.05 * ease(l / (dur - c3)), (620, 880), "f363d", "S03", before=before)

    cuts(c, lt, [(0.0, writhe), (c1, myself), (c2, sky), (c3, boys_shot)], 0.35)


# ================================================================== S04 the signs of his father
def p36_s04(an, c, t):
    """Sohrab close, Tahmineh's pale vision in the sky behind him: 'My mother told me the signs of my father.' -- Rostam
    seen from below, close, looking down at him against the sky: 'Out of love for him, I came all this way... only to
    see his face.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    dag = dict(kind="dagger", dagger=150)

    def mother():
        a = sstep(0.0, 0.9, lt)
        PS = dying(t, lift=0.45, jw=jaw(an, "SOHRAB", t, 8), turn=-0.3, chest=0.8)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: weeping(cv, t, VX, VY, VS, -1), *HALO)
        s_close(an, c, t, PS, "S04", "f364", lt, c1 + 0.4, before=before)

    def face():
        l = lt - c1
        PS = dying(t, lift=0.45, jw=jaw(an, "SOHRAB", t, 8), turn=-0.6, chest=0.8)
        PR = beside(t, 30, 24 + 3 * sstep(1.0, 3.0, l), None, None, **dag)
        r_close(an, c, t, PS, PR, "S04", "f364b", l, dur - c1, zk=0.1)

    cuts(c, lt, [(0.0, mother), (c1, face)], 0.35)


# ================================================================== S05 the revenge
def fishes(cv, t, x, y, s):
    for k, (dx, dy, sc, ph) in enumerate(((0, 0, 1.0, 0.0), (-150, 50, 0.7, 1.3), (160, 40, 0.6, 2.2))):
        R30.fish(cv, x + dx + 30 * math.sin(t * 0.7 + ph), y + dy + 8 * math.sin(t * 1.3 + ph), s * sc, t, -1, ph, INK)


def star(c, x, y, a, t):
    if a <= 0.01:
        return
    S.glow(c, x, y, 120, (220, 230, 255), 150 * a)
    k = (26 + 8 * math.sin(t * 4)) * a
    pt = paint(C(255, 255, 250, int(240 * a)))
    c.drawPath(ppath([(x - k, y), (x, y - 3), (x + k, y), (x, y + 3)]), pt)
    c.drawPath(ppath([(x, y - k), (x + 3, y), (x, y + k), (x - 3, y)]), pt)
    c.drawCircle(x, y, 4.5, pt)


def p36_s05(an, c, t):
    """Wide and low under the verse card, the two small on the plain, pale fish gliding through the dimming sky: 'Now,
    even if you become a fish in the sea... or hide in the dark like the night...' -- a star kindles in the sky: '...or
    become a star in the sky...' -- Sohrab close, his head on the dust: 'my father will take revenge for me...' -- Rostam
    close, frozen; at the name 'Rostam' his head jerks and the dagger slips out of his hand: 'One of these heroes will
    take the news to Rostam...'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    name = L[3][0] + 2.2                 # "...to Rostam"
    dag = dict(kind="dagger", dagger=150)

    def fish_shot():
        a = sstep(0.6, 2.0, lt)
        night = sstep(L[0][0] + 1.8, L[0][1], lt)
        PS = dying(t, lift=0.3, jw=jaw(an, "SOHRAB", t, 8), turn=-0.3, chest=0.8)
        PR = beside(t, 22, 16, None, None, **dag)

        def before(c_, cam_):
            vis(c_, cam_, a * (1 - 0.6 * night), lambda cv: fishes(cv, t, 600 - 80 * ease(lt / 6.0), 745, 1.35), 580, 745, 260,
                col=(220, 230, 255), back=(20, 20, 40))

        def after(c_, cam_):
            light_dim(c_, 0.55 * night, 540, 900)
        scene2(an, c, t, PS, PR, 0.86, (540, 1160), "f365", "S05", before=before, after=after)

    def star_shot():
        l = lt - c1
        PS = dying(t, lift=0.3, jw=jaw(an, "SOHRAB", t, 8), turn=-0.3, chest=0.8)
        PR = beside(t, 22, 16, None, None, **dag)

        def before(c_, cam_):
            star(c_, 760, 470, sstep(0.1, 0.8, l), t)
        scene2(an, c, t, PS, PR, 1.15, (600, 900), "f365b", "S05", before=before,
               after=lambda c_, cam_: light_dim(c_, 0.35 * (1 - sstep(0.0, 1.5, l)), 540, 900))

    def dust():
        l = lt - c2
        PS = dying(t, lift=0.0, jw=jaw(an, "SOHRAB", t, 8), turn=-0.2, chest=0.5,
                   rhand=(mix(-30, 60, sstep(0.5, 1.5, l)), -230))
        def after(c_, cam_):
            p = A("s:pneck")
            if p:
                S.dust(c_, p[0] + 60, p[1] + 10, 60, t, (230, 196, 150), 70, 11)
        s_close(an, c, t, PS, "S05", "f365c", l, c3 - c2 + 0.4, after=after)

    def frozen():
        l = lt - c3
        jerk = sstep(name - c3 - 0.1, name - c3 + 0.3, l)
        drop = sstep(name - c3 + 0.4, name - c3 + 1.2, l)
        PS = dying(t, lift=0.35, jw=jaw(an, "SOHRAB", t, 8), turn=-0.5, chest=0.8)
        PR = beside(t, mix(26, 10, jerk), mix(22, -6, jerk), None, None, kind="dagger" if drop < 0.01 else "open", dagger=150)
        PR["hand"] = F.kreach((mix(90, 130, jerk), mix(-140, -220, jerk)), PR["lean"])
        zoom = RZ + 0.08 * ease(l / (dur - c3))

        def ex(cc):
            if drop > 0.0:
                dropped(cc, A("r:hand"), drop, sgy(RF, zoom), 0.9 * zoom)
        scene2(an, c, t, PS, PR, zoom, RF, "f365d", "S05", extra_r=ex)

    cuts(c, lt, [(0.0, fish_shot), (c1, star_shot), (c2, dust), (c3, frozen)], 0.3)


# ================================================================== S06 the world goes dark
def p36_s06(an, c, t):
    """Wide and low under the verse card: Rostam sways on his knees and sinks back as the light drains from the world:
    'When Rostam heard this, his head spun... and the world went dark before his eyes.' -- the light comes back; he lifts
    his head: 'When he came to himself, he cried out:' -- Rostam close, his open hands shaking: 'Tell me! What sign do you
    have of Rostam? May his name be lost among the heroes!'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def dark():
        sway = sstep(0.3, 1.5, lt)
        sink = sstep(3.0, 5.0, lt)
        PS = dying(t, lift=0.2, turn=-0.3, chest=0.8)
        PR = beside(t, mix(10, -6, sink) + 6 * sway * math.sin(t * 2.2), mix(-6, 26, sink), None, None)
        dim = sstep(1.0, 4.5, lt) * (1 - 0.3 * sstep(6.0, 7.3, lt))

        def after(c_, cam_):
            light_dim(c_, 0.95 * dim, 520, 1000)
        scene2(an, c, t, PS, PR, 0.9, (540, 1150), "f366", "S06", after=after)

    def wake():
        l = lt - c1
        up = sstep(0.4, 1.8, l)
        PS = dying(t, lift=0.2, turn=-0.3, chest=0.8)
        PR = beside(t, mix(-6, 12, up), mix(26, -4, up), None, None)

        def after(c_, cam_):
            light_dim(c_, 0.65 * (1 - sstep(0.0, 1.6, l)), 520, 760)
        scene2(an, c, t, PS, PR, 1.35 + 0.05 * ease(l / (c2 - c1 + 0.4)), (560, 700), "f366b", "S06", after=after)

    def cry():
        l = lt - c2
        k = sstep(0.1, 0.6, l)
        sh = 6 * math.sin(t * 17) * k
        PS = dying(t, lift=0.3, turn=-0.4, chest=0.8)
        PR = beside(t, 10, -6, None, None, jw=jaw(an, "ROSTAM", t, 7))
        PR["hand"] = F.kreach((mix(90, 210, k) + sh, mix(-140, -380, k)), PR["lean"])
        PR["rhand"] = F.kreach((mix(40, 170, k) - sh, mix(-150, -360, k)), PR["lean"])
        r_close(an, c, t, PS, PR, "S06", "f366c", l, dur - c2)

    cuts(c, lt, [(0.0, dark), (c1, wake), (c2, cry)], 0.35)


# ================================================================== S07 if you are Rostam
def duel_memory(cv, t, x, y, s):
    """The two riders face to face, Sohrab's hand held out (the question of part 29), for a pale vision."""
    horse(cv, x - 210 * s, y, s, 1, rakhsh(pr(t, 0.0, head=4, kind="oxmace", hand=(110, -330), ang=10), t), t)
    horse(cv, x + 210 * s, y, s * 0.96, -1, colt(ps(t, 0.0, head=-3, kind="open", hand=(170, -350), rhand=(-20, -280)), t), t)


def p36_s07(an, c, t):
    """Sohrab close, turning his head toward Rostam: 'If you are Rostam... then you killed me for nothing, out of cruelty.'
    -- the two close, the memory of the riders face to face drifting in the sky: 'I tried in every way to show you the
    path... but not a grain of your love stirred.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(2)]
    c1 = L[1][0] - 0.3

    def accuse():
        PS = dying(t, lift=0.55, jw=jaw(an, "SOHRAB", t, 8), turn=-0.8, chest=0.7)
        s_close(an, c, t, PS, "S07", "f367", lt, c1 + 0.4)

    def memory():
        l = lt - c1
        a = sstep(0.2, 1.2, l)
        PS = dying(t, lift=0.4, jw=jaw(an, "SOHRAB", t, 8), turn=-0.5, chest=0.7)
        PR = holding(t, 26, 22)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: duel_memory(cv, t, 600, 690, 0.36), 600, 560, 250)
        scene2(an, c, t, PS, PR, 1.5 + 0.06 * ease(l / (dur - c1)), (620, 880), "f367b", "S07", before=before)

    cuts(c, lt, [(0.0, accuse), (c1, memory)], 0.35)


# ================================================================== S08 the jewel; the brave hero
def p36_s08(an, c, t):
    """Sohrab close; in the sky, a pale memory of Tahmineh weeping as the war drums sound: 'When the drums of war
    sounded, my mother came to me...' -- the memory: she ties the jewel on his arm, the jewel glowing: 'She tied a jewel on
    my arm...' -- the two at sunset: 'Now it is needed... now that the son lies dying before his father.' -- a pale Zhendeh
    Razm in the sky, then falling: 'She sent a brave hero with me...' -- Rostam close, his head sinking into his hands, a
    red memory of the night blow: 'And Rostam remembered the warrior he had struck down in the dark...'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3

    def drums_shot():
        a = sstep(0.0, 1.0, lt)
        PS = dying(t, lift=0.5, jw=jaw(an, "SOHRAB", t, 8), turn=-0.2, chest=0.8)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: (weeping(cv, t, VX + 70, VY, VS, -1), P11.drummer(cv, VX - 160, VY, 0.34, 1, t, 1.0)),
                HALO[0], HALO[1], 250)
        s_close(an, c, t, PS, "S08", "f368", lt, c1 + 0.4, before=before)

    def tie():
        l = lt - c1
        a = sstep(0.0, 0.8, l)
        u = sstep(0.6, 2.2, l)
        PS = dying(t, lift=0.5, jw=jaw(an, "SOHRAB", t, 8), turn=-0.2, chest=0.8)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: jewel_tie(cv, t, VX, VY, VS, u), HALO[0], HALO[1], 250)
            p = A("v:hand_up")
            if p:
                gem(c_, p[0], p[1], 9, t, a * sstep(1.6, 2.6, l), 1.0, 0.9)
        s_close(an, c, t, PS, "S08", "f368b", l, c2 - c1 + 0.4, before=before)

    def sunset():
        l = lt - c2
        PS = dying(t, lift=0.3, jw=jaw(an, "SOHRAB", t, 8), turn=-0.4, chest=0.8)
        PR = holding(t, 28, 24)
        scene2(an, c, t, PS, PR, 1.12 + 0.04 * ease(l / (c3 - c2 + 0.4)), (580, 760), "f368c", "S08")

    def uncle():
        l = lt - c3
        a = sstep(0.0, 0.9, l)
        u = sstep(2.4, 3.6, l)
        PS = dying(t, lift=0.45, jw=jaw(an, "SOHRAB", t, 8), turn=-0.3, chest=0.8)

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: zhendeh_falls(cv, t, VX - 30, VY, VS, u), *HALO)
        s_close(an, c, t, PS, "S08", "f368d", l, c4 - c3 + 0.4, before=before)

    def remember():
        l = lt - c4
        sink = sstep(0.8, 2.6, l)
        a = sstep(0.4, 1.4, l)
        k = sstep(1.0, 1.4, l)
        u = sstep(1.3, 2.4, l)
        PS = dying(t, lift=0.2, turn=-0.3, chest=0.8)
        PR = beside(t, mix(18, 34, sink), mix(10, 34, sink), None, None)
        PR["hand"] = F.kreach((mix(90, 120, sink), mix(-140, -330, sink)), PR["lean"])
        PR["rhand"] = F.kreach((mix(40, 96, sink), mix(-150, -316, sink)), PR["lean"])

        def before(c_, cam_):
            vis(c_, cam_, a, lambda cv: zhendeh_falls(cv, t, 730, 640, 0.34, u, True, k), 660, 520, 230,
                col=(255, 150, 120), back=(40, 6, 6))
        r_close(an, c, t, PS, PR, "S08", "f368e", l, dur - c4, before=before)

    cuts(c, lt, [(0.0, drums_shot), (c1, tie), (c2, sunset), (c3, uncle), (c4, remember)], 0.35)


# ================================================================== S09 + END the jewel
def p36_s09(an, c, t):
    """The two close: Sohrab's hand goes to the fastenings of his armour: 'Now open my armour... and look at my bare
    body.' -- low under the verse card: Rostam's hands at his chest and arm; the jewel kindles on Sohrab's arm and
    blazes; Rostam rears back and tears his clothes, shreds flying: 'He opened the armour... and saw the jewel...' --
    Rostam close, his arms raised to the sky: 'O you, who were killed by my own hand...' -- wide at sunset: he pours dust
    on his head over his son, the jewel glowing on Sohrab's arm: 'He tore his hair, and poured dust on his head...'
    (END: the sun touches the hills)."""
    lt = t - an.start["S09"]
    dur = an.end["END"] - an.start["S09"]
    L = [LN(P, "S09", k) for k in range(4)]
    c1 = L[1][0] - 2.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    see = L[1][0] + 1.6                  # "...and saw the jewel"
    tear = L[1][0] + 3.4                 # "...and he tore all the clothes"

    def open_():
        k = sstep(0.4, 1.4, lt)
        PS = dying(t, lift=0.5, jw=jaw(an, "SOHRAB", t, 8), turn=-0.5, chest=1.0)
        s_close(an, c, t, PS, "S09", "f369", lt, c1 + 0.4)

    def jewel():
        l = lt - c1
        reach = sstep(0.0, 1.0, l)
        g = sstep(see - c1 - 0.6, see - c1 + 0.4, l)
        rip = sstep(tear - c1 - 0.2, tear - c1 + 0.5, l)
        armup = sstep(0.3, 1.3, l)
        PS = dying(t, lift=0.3, turn=-0.4, chest=0.0, hand=(mix(40, 150, armup), mix(-300, -430, armup)))
        if rip < 0.01:
            PR = beside(t, mix(26, 40, reach), mix(18, 30, reach), s_pt(*CHEST), s_pt(340, 60))
        else:
            PR = beside(t, mix(40, 4, rip), mix(30, -8, rip), None, None, kind="fist", rkind="fist")
            PR["hand"] = F.kreach((mix(150, 160, rip), mix(-200, -400, rip)), PR["lean"])
            PR["rhand"] = F.kreach((mix(130, 40, rip), mix(-200, -410, rip)), PR["lean"])
        focus, zoom = (560, 1160), 0.9 + 0.03 * ease(l / (c2 - c1 + 0.4))

        def after(c_, cam_):
            p = A("s:hand_up")
            if p:
                gem(c_, p[0], p[1], 8, t, g, 2.0, 1.0 + 0.8 * g)
            if rip > 0:
                q = A("r:pneck")
                if q:
                    shreds(c_, (q[0] + 40, q[1] + 60), tear - c1, l, 0.7, sgy(focus, zoom))
        scene2(an, c, t, PS, PR, zoom, focus, "f369b", "S09", after=after)

    def cry():
        l = lt - c2
        k = sstep(0.1, 0.9, l)
        PS = dying(t, lift=0.0, turn=-0.2, chest=0.0, hand=(150, -430))
        PR = beside(t, mix(4, -4, k), mix(-8, -22, k), None, None, jw=jaw(an, "ROSTAM", t, 7))
        PR["hand"] = F.kreach((mix(160, 150, k), mix(-400, -620, k)), PR["lean"])
        PR["rhand"] = F.kreach((mix(40, 110, k), mix(-410, -600, k)), PR["lean"])

        def after(c_, cam_):
            p = A("s:hand_up")
            if p:
                gem(c_, p[0], p[1], 8 * 2.0, t, 1.0, 2.0, 1.2)
        r_close(an, c, t, PS, PR, "S09", "f369c", l, c3 - c2 + 0.4, after=after)

    def dust():
        l = lt - c3
        d = dur - c3
        k = sstep(0.2, 1.2, l)
        PS = dying(t, lift=0.0, turn=-0.2, chest=0.0, hand=(150, -430))
        PR = beside(t, 16, 26, None, None)
        PR["hand"] = F.kreach((mix(90, 70, k), mix(-140, -560, k)), 16)
        PR["rhand"] = F.kreach((mix(40, 40, k), mix(-150, -548, k)), 16)
        zoom = 1.22 - 0.16 * ease(l / d)

        def after(c_, cam_):
            p = A("s:hand_up")
            if p:
                gem(c_, p[0], p[1], 7 * zoom, t, 1.0, 2.0, 1.1)
            q = A("r:hand")
            if q and k > 0.5:
                dust_fall(c_, q, t, k * (1 - sstep(d - 1.0, d, l)), 3)
        scene2(an, c, t, PS, PR, zoom, (600, 760), "f369d", "S09", after=after)

    cuts(c, lt, [(0.0, open_), (c1, jewel), (c2, cry), (c3, dust)], 0.35)


P36 = {"S01": p36_s01, "TITLE": p36_s01, "S02": p36_s02, "S03": p36_s03, "S04": p36_s04, "S05": p36_s05, "S06": p36_s06,
       "S07": p36_s07, "S08": p36_s08, "S09": p36_s09, "END": p36_s09}
SHIFT36 = {}

register(P36, SHIFT36)
