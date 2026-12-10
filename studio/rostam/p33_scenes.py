"""Part 33 (Peace?; row 17 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p32_scenes (and through it parts 15-31's helpers) and registers part 33's shots.
New here, to reuse (part 34 imports them): dawn() (field29 at sunrise .. morning: mood 0 = dawn), close33() / two33()
(close29 / duel on that field), hall_close() (Sohrab on his low throne or Hooman standing, close, in the feast hall of the
White Fortress at night), p_foot() (a person standing on foot with a weapon or bare fists), foot_two() (Rostam and Sohrab
on foot on the field, each with his own rim, optional tied horses and the rock), boulder() + tied() (the rock the two
horses are tied to, and the horses with their ropes), grip_poses() (Rostam and Sohrab locked in a wrestling hold: each
leans in, one hand on the other's shoulder and one on his belt; push moves the lock, strain shakes it).
The light runs from dawn to early morning (MOOD). Line timings come from p33/audio/timeline.json (LN).
"""
import math
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p13_scenes as P13
import p17_scenes as Q17
import p25_scenes as Y
import p28_scenes as V
import p29_scenes as R
import p30_scenes as R30
import p31_scenes as R31
import p32_scenes as R32
from ep01_scenes import loc, jaw, get, vig, tag, A, INK
from p05_scenes import register, ghost_layer
from p07_scenes import LN
from p11_scenes import COLT
from p13_scenes import cuts, HOOMAN

GOLDR = R.GOLDR
LAMP = Y.LAMP
rakhsh, colt = R.rakhsh, Q17.colt
pr, ps = R30.pr, R30.ps
P = "p33"
MOOD = {"S01": 0.42, "S03": 0.08, "S04": 0.34, "S05": 0.4, "S06": 0.44, "S07": 0.48, "S08": 0.55}


# ------------------------------------------------------------------ the field at dawn
def dawn(an, c, t, cam, key, gy=880, mood=0.3, armies=1.0):
    """field29 in the early light: mood 0 = sunrise (low sun, rose sky) .. 1 = clear morning."""
    R.field29(an, c, t, cam, key, gy, mood, 0.0, armies)


def close33(an, c, t, lt, dur, key, who, rp, mood, **kw):
    """close29 on the dawn field: 'rostam' on Rakhsh (left, facing right) or 'sohrab' on his colt (right, facing left)."""
    return R.close29(an, c, t, lt, dur, key, who, rp, mood=mood, **kw)


def two33(an, c, t, lt, dur, key, Rt, St, mood, zk=0.05, focus=(540, 680), zoom0=0.0, er=None, es=None, gy=880,
          anchors=False, front=None):
    """The two riders on the dawn field (Rt / St = (x, y, s, face, horse params)); returns (cam, zoom)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = R.duel(an, c, t, focus, zoom, lambda cm: dawn(an, c, t, cm, key, gy, mood), Rt, St, er, es, anchors, front=front)
    return cam, zoom


def boulder(cc, x, y, s=1.0):
    """A big rough rock standing on the ground at (x, y) (puppet pen or plain ink)."""
    pts = [(-150, 0, 0), (-146, -40), (-120, -84), (-70, -112), (-10, -124), (50, -116), (104, -92), (138, -54), (152, 0, 0)]
    path = spath([(x + px * s, y + py * s) + tuple(r) for (px, py, *r) in pts])
    fillp(cc, path)


def tied(cc, t, rk, ck, rock, s, an_tag=True):
    """Rakhsh at rk = (x, y) facing right and the colt at ck facing left, saddled, riderless, tied to the rock at
    rock = (x, y): drawn in one puppet pass; the ropes run from their mouths to the rock."""
    tag("tr:")
    horse(cc, rk[0], rk[1], s, 1, {"gait": "stand", "saddle": True, "neck": 14 + 5 * math.sin(t * 1.1),
                                   "head": 8 + 4 * math.sin(t * 0.9), "tail": 8 * math.sin(t * 1.3)}, t)
    tag("tc:")
    horse(cc, ck[0], ck[1], s * 0.94, -1, {"gait": "stand", "saddle": True, "neck": 10 + 5 * math.sin(t * 1.4 + 1),
                                           "head": 6 + 4 * math.sin(t * 1.2 + 1), "tail": 8 * math.sin(t * 1.5)}, t)
    tag("")
    boulder(cc, rock[0], rock[1], s * 0.9)
    for nm, dx in (("tr:mouth", -40), ("tc:mouth", 40)):
        p = A(nm)
        if p:
            rope(cc, p, (rock[0] + dx * s, rock[1] - 70 * s), 18 * s, 2.4 * max(s, 0.5))


# ------------------------------------------------------------------ people on foot
def p_foot(t, jw=0.0, head=0.0, hand=(110, -300), kind="fist", ang=10.0, rhand=(-30, -262), rkind="fist", lean=0.0,
           stance=(56, 48), wind=0.6, seed=0.0, **kw):
    """A person standing on foot: kind 'oxmace' / 'mace' / 'sword' / 'fist' / 'open' in the front hand at angle ang."""
    P_ = {"hand_kind": kind, "hand": hand, "rhand": rhand, "rhand_kind": rkind, "jaw": jw, "lean": lean,
          "head": 2 + head + 1.4 * math.sin(t * 0.6 + seed), "stance": stance, "wind": wind}
    if kind in ("oxmace", "mace"):
        P_["mace"] = ang
    elif kind == "sword":
        P_["sword"] = ang
    P_.update(kw)
    return P_


def foot_two(an, c, t, lt, dur, key, people, mood, zk=0.05, focus=(540, 700), zoom0=0.0, gy=880, horses=None, after=None,
             anchors=False, box=(0, 0, 1080, 1700), front=None):
    """People on foot on the dawn field: people = [(x, y, s, face, P, look, tag, rim)], each person in its own rim pass
    (Rostam gold, Sohrab rose); horses = (rk, ck, rock, s) draws the two tied horses and the rock first."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    dawn(an, c, t, cam, key, gy, mood)
    if horses:
        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                tied(cc, t, *horses)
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
    if front:
        front(cam, zoom)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam, zoom


def _torso_world(lx, ly, X, Y, s, face, lean):
    """A point of a standing person's torso (local upright coordinates) in world coordinates, with the torso leaning by
    lean degrees about the hips (0, -250)."""
    a = math.radians(lean)
    dy = ly + 250
    rx = lx * math.cos(a) - dy * math.sin(a)
    ry = lx * math.sin(a) + dy * math.cos(a) - 250
    return (X + face * s * rx, Y + s * ry)


def _reach(p, X, Y, s, face, lean):
    """A world point as a hand target of a standing person at (X, Y, s, face) whose torso leans by lean degrees."""
    return R31.unlean(((p[0] - X) / (s * face), (p[1] - Y) / s), lean)


def grip_poses(t, X, Y, s, push=0.0, strain=0.0, jr=0.0, js=0.0, lean=26.0, d=300.0, hold=1.0, rest=None, dr=0.0, ds=0.0):
    """Rostam (left, facing right) and Sohrab (right, facing left) locked in a wrestling hold around X: each leans in by
    `lean` degrees, the front hand on the other's far shoulder, the rear hand on his belt. push -1..1 moves the lock
    (+ toward Sohrab's side), strain 0..1 shakes it; hold 0..1 blends the hands from the rest poses (rest = (PR, PS)).
    dr / ds move one man away from the lock. Returns Rt, St as (x, y, s, face, P)."""
    xr = X - d * s / 2 + push * 46 * s - dr * s
    xs = X + d * s / 2 + push * 46 * s + ds * s
    sh = 3.0 * strain * math.sin(t * 23.0)
    lr = lean * hold + 7 * push + sh
    ls = lean * hold - 7 * push - sh
    s_sh = _torso_world(-16, -396, xs, Y, s, -1, ls)
    s_bl = _torso_world(34, -268, xs, Y, s, -1, ls)
    r_sh = _torso_world(-16, -396, xr, Y, s, 1, lr)
    r_bl = _torso_world(34, -268, xr, Y, s, 1, lr)
    hr, rr = _reach(s_sh, xr, Y, s, 1, lr), _reach(s_bl, xr, Y, s, 1, lr)
    hs, rs = _reach(r_sh, xs, Y, s, -1, ls), _reach(r_bl, xs, Y, s, -1, ls)
    if rest and hold < 1.0:
        a, b = rest
        hr = (mix(a["hand"][0], hr[0], hold), mix(a["hand"][1], hr[1], hold))
        rr = (mix(a["rhand"][0], rr[0], hold), mix(a["rhand"][1], rr[1], hold))
        hs = (mix(b["hand"][0], hs[0], hold), mix(b["hand"][1], hs[1], hold))
        rs = (mix(b["rhand"][0], rs[0], hold), mix(b["rhand"][1], rs[1], hold))
    st_r = (int(96 + 20 * push), 86)
    st_s = (int(96 - 20 * push), 86)
    PR = {"hand": hr, "hand_kind": "fist", "rhand": rr, "rhand_kind": "fist", "lean": lr, "jaw": jr, "wind": 0.5,
          "head": -6 + 6 * strain * (0.5 + 0.5 * math.sin(t * 3.1)), "stance": st_r}
    PS = {"hand": hs, "hand_kind": "fist", "rhand": rs, "rhand_kind": "fist", "lean": ls, "jaw": js, "wind": 0.6,
          "head": -6 + 6 * strain * (0.5 + 0.5 * math.sin(t * 2.7 + 1)), "stance": st_s}
    return (xr, Y, s, 1, PR), (xs, Y, s, -1, PS)


def wrestlers(Rt, St):
    """people entries for foot_two() from grip_poses()."""
    return [(Rt[0], Rt[1], Rt[2], 1, Rt[4], "rostam", "r:", GOLDR), (St[0], St[1], St[2], -1, St[4], "sohrab", "s:", COLT)]


# ------------------------------------------------------------------ the feast hall at night (the night before)
def hall_close(an, c, t, lt, dur, key, who, P_, x=420, y=1420, s=1.75, face=1, zk=0.06, focus=(540, 660), zoom0=0.0,
               lamps=0.9, before=None, after=None):
    """One person close in the feast hall of the White Fortress at night: who 'sohrab' (on his low throne) or 'hooman'
    (standing)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.fort_hall(an, c, t, cam, key, y, 560, lamps)
    if before:
        before(c, cam)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            if who == "sohrab":
                Y.sit_low(cc, x, y, s, face, P_, t, "sohrab")
            else:
                person(cc, x, y, s, face, P_, t, HOOMAN)
    an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=int(170 * (0.5 + 0.5 * lamps)))
    if after:
        after(c, cam)
    vig(an, c, 165)
    return cam


def pale(c, cam, a, draw, col, k=0.4, box=(0, 0, W, H), back=(30, 14, 10), r=420, cx=None, cy=None):
    """A pale vision drawn over a soft dark patch (so it reads against a lit wall): draw(c) draws puppets."""
    if a <= 0.01:
        return
    with cam(k):
        if cx is not None:
            S.radial(c, cx, cy, r, [(0.0, (*back, int(150 * a))), (1.0, (*back, 0))])
        ghost_layer(c, box, 0.8 * a, col, 4.0)
        draw(c)
        c.restore()


def rostam_ghost(c, cam, a, t, x=780, y=1000, s=0.9, k=0.4):
    """A pale golden Rostam on foot with his ox-headed mace, as Sohrab imagines him."""
    def draw(cv):
        person(cv, x, y, s, -1, p_foot(t, 0.0, -2, (110, -330), "oxmace", 12, stance=(58, 48), wind=0.7), t, "rostam")
    pale(c, cam, a, draw, (255, 226, 170), k, cx=x, cy=y - 300 * s, r=380 * s)


def mother_ghost(c, cam, a, t, x=760, y=1020, s=0.95, k=0.4):
    """A pale vision of Tahmineh, her hand on her heart (the signs she told him)."""
    def draw(cv):
        person(cv, x, y, s, -1, {"hand": (60, -400), "hand_kind": "open", "rhand": (-30, -262), "head": 6 + math.sin(t * 0.8),
                                 "wind": 0.4}, t, "tahmineh")
    pale(c, cam, a, draw, (255, 220, 200), k, cx=x, cy=y - 280 * s, r=360 * s)


def apart_ghosts(c, cam, a, t, u, x=560, y=1060, s=0.85, k=0.4):
    """Rostam and Sohrab as pale red shadows face to face, drifting apart (u 0..1): Afrasiab's order."""
    def draw(cv):
        person(cv, x - 150 * s - 140 * s * u, y, s, 1, p_foot(t, 0.0, -2, (110, -330), "oxmace", 10, stance=(54, 46)), t, "rostam")
        person(cv, x + 150 * s + 140 * s * u, y, s * 0.94, -1, p_foot(t, 0.0, -2, (100, -330), "fist", stance=(52, 44)), t, "sohrab")
    pale(c, cam, a, draw, (255, 150, 120), k, cx=x, cy=y - 280 * s, r=520 * s, back=(40, 6, 6))


# ================================================================== S01 + TITLE (hook)
def p33_s01(an, c, t):
    """Hook + title: dawn on the field; Sohrab close on his colt, his hand open: 'Throw down your mace, old man. Let us
    make peace.' -- Rostam close on Rakhsh, the ox-headed mace upright: 'No. I will not be tricked.' (the title comes up
    over him)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    m = MOOD["S01"]

    def offer():
        g = sstep(0.2, 0.9, lt)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-3 * g, kind="open", hand=(mix(90, 175, g), mix(-300, -340, g)),
                rhand=(-20, -280), lean=-2 * g)
        close33(an, c, t, lt, c1 + 0.4, "c331", "sohrab", rp, m, zk=0.05)

    def refuse():
        lt2 = lt - c1
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=5 - 3 * sstep(0.4, 1.0, lt2), kind="oxmace", hand=(110, -330), ang=8)
        close33(an, c, t, lt2, dur - c1, "c331b", "rostam", rp, m, zk=0.08)

    cuts(c, lt, [(0.0, offer), (c1, refuse)], 0.3)


# ================================================================== S02 the night before
def p33_s02(an, c, t):
    """The feast hall of the White Fortress the night before: 'The night before... Sohrab could not forget the old
    warrior.' -- Sohrab close on his throne: 'Hooman, that old warrior is as tall as I am...' / 'My mother told me the
    signs of my father.' (Tahmineh's pale vision) -- low, under the verse card: 'I think he is Rostam...' (a pale Rostam)
    'And I must not fight my own father!' -- Hooman close: 'No, my prince. This is not Rostam.' / 'I have faced Rostam
    in battle...' -- the two: 'This horse looks like Rakhsh... but it does not have Rakhsh's stride.' -- Hooman close,
    turned away, the pale red shadows of father and son drifting apart: Afrasiab's secret order."""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(9)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 2.3
    c3 = L[5][0] - 0.3
    c4 = L[7][0] - 0.3
    c5 = L[8][0] - 0.3

    def wide():
        PS = R32.p_sohrab_sit(t, 0.0, 0.0, head=8)
        PH = R32.p_hooman(t, 0.0, 0.0, 4)
        R32.hall_two(an, c, t, lt, c1 + 0.4, "h332", PS, PH, 0.05, lamps=0.85)

    def tells():
        lt2 = lt - c1
        tall = sstep(L[1][0] + 0.6, L[1][0] + 1.2, lt) * (1 - sstep(L[1][0] + 2.0, L[1][0] + 2.6, lt))
        chest = sstep(L[1][0] + 2.4, L[1][0] + 3.0, lt) * (1 - sstep(L[2][0] - 0.2, L[2][0] + 0.4, lt))
        PS = {"hand": (mix(mix(90, 120, tall), 70, chest), mix(mix(-290, -560, tall), -400, chest)),
              "hand_kind": "open" if (tall + chest) > 0.3 else "fist", "rhand": (60, -280),
              "head": 2 - 6 * tall + 5 * sstep(L[2][0], L[2][0] + 0.8, lt) + 1.5 * math.sin(t * 0.7),
              "jaw": jaw(an, "SOHRAB", t, 8)}
        mom = sstep(L[2][0] - 0.2, L[2][0] + 0.8, lt)

        def before(c_, cam_):
            mother_ghost(c_, cam_, 0.95 * mom, t, x=800, y=1130, s=1.05)
        hall_close(an, c, t, lt2, c2 - c1 + 0.4, "h332b", "sohrab", PS, x=330, y=1420, s=1.7, zk=0.06, focus=(420, 660),
                   before=before)

    def verse():
        lt3 = lt - c2
        up = sstep(L[4][0] - 0.3, L[4][0] + 0.3, lt)
        PS = {"hand": (mix(80, 150, up), mix(-280, -380, up)), "hand_kind": "open" if up > 0.3 else "fist", "rhand": (60, -280),
              "head": mix(12, -6, up) + 1.5 * math.sin(t * 0.7), "jaw": jaw(an, "SOHRAB", t, 8)}
        gh = sstep(L[3][0] - 0.6, L[3][0] + 0.8, lt) * (1 - sstep(L[4][1] - 0.2, L[4][1] + 0.6, lt))

        def before(c_, cam_):
            rostam_ghost(c_, cam_, gh, t, x=820, y=1330, s=1.0)
        hall_close(an, c, t, lt3, c3 - c2 + 0.4, "h332c", "sohrab", PS, x=330, y=1390, s=1.35, zk=0.04, focus=(420, 800),
                   before=before)

    def hooman():
        lt4 = lt - c3
        no = sstep(L[5][0], L[5][0] + 0.5, lt) * (1 - sstep(L[5][1], L[5][1] + 0.6, lt))
        know = sstep(L[6][0] + 0.3, L[6][0] + 0.9, lt)
        PH = R32.p_hooman(t, jaw(an, "HOOMAN", t, 8), max(no, 0.7 * know), head=-2 + 4 * know)
        if no > 0.2:
            PH["hand"] = (mix(40, 150, no), mix(-262, -330, no))
        hall_close(an, c, t, lt4, c4 - c3 + 0.4, "h332d", "hooman", PH, x=700, y=1430, s=1.65, face=-1, zk=0.06,
                   focus=(640, 660))

    def two():
        lt5 = lt - c4
        wave = sstep(L[7][0] + 1.6, L[7][0] + 2.2, lt)
        PS = R32.p_sohrab_sit(t, 0.0, 0.0, head=mix(2, 10, sstep(L[7][0] + 2.0, L[7][1], lt)))
        PH = R32.p_hooman(t, jaw(an, "HOOMAN", t, 8), 0.4 + 0.6 * wave, 2)
        PH["hand"] = (mix(120, 150, wave), mix(-380, -300, wave))
        R32.hall_two(an, c, t, lt5, c5 - c4 + 0.4, "h332e", PS, PH, 0.05, lamps=0.85)

    def order():
        lt6 = lt - c5
        PH = R32.p_hooman(t, 0.0, 0.0, head=6)
        drift = sstep(1.2, dur - c5 - 0.4, lt6)
        vis = sstep(0.6, 1.6, lt6)

        def before(c_, cam_):
            apart_ghosts(c_, cam_, vis, t, drift, x=330, y=1060, s=0.72)
        hall_close(an, c, t, lt6, dur - c5, "h332f", "hooman", PH, x=780, y=1440, s=1.7, face=1, zk=0.07,
                   focus=(700, 660), lamps=0.7, before=before)

    cuts(c, lt, [(0.0, wide), (c1, tells), (c2, verse), (c3, hooman), (c4, two), (c5, order)], 0.35)


# ================================================================== S03 dawn: the two ride out
def p33_s03(an, c, t):
    """Sunrise over the field: Rostam rides out from the camp of Iran on Rakhsh, the lasso coiled at the saddle: 'At dawn,
    Rostam put on his tiger skin and his iron helmet...' -- Sohrab gallops across the plain, his mace raised: 'Sohrab
    came roaring, his mace in his hand.' -- Sohrab close, reining in; the mace comes down: '...he smiled... as if they had
    spent the night together.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    m = MOOD["S03"]

    def ride_out():
        u = clamp(lt / (c1 + 0.4))
        x = mix(80, 430, u)
        rp = pr(t, 0.0, head=2, kind="oxmace", hand=(110, -330), ang=10)
        Rt = (x, 1060, 0.82, 1, rakhsh(rp, t, "walk", lt * 1.25))

        def er(cc):
            p = A("r:saddle")
            if p:
                T27.coil(cc, (p[0] - 40, p[1] + 6), 0.82, 70)
        two33(an, c, t, lt, c1 + 0.4, "f333", Rt, None, mood=mix(m, m + 0.06, u), zk=0.05, focus=(480, 700), er=er,
              anchors=True)
        vig(an, c, 150)

    def charge():
        lt2 = lt - c1
        d2 = c2 - c1 + 0.4
        u = clamp(lt2 / d2)
        rp = ps(t, jaw(an, "SOHRAB", t, 4), head=-6, kind="mace", hand=(90, -520), ang=-25, lean=10, wind=1.2)
        x = mix(1180, 420, u)
        focus = (540, 720)
        zoom = 1.02 + 0.03 * u
        cam = Cam(c, focus, zoom)
        dawn(an, c, t, cam, "f333b", 880, m + 0.05)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, 1080, 0.74, -1, colt(rp, t, "gallop", t * 2.2), t)
        an.figures(c, fs, COLT, (0, 200, 1080, 1400), alpha=200)
        with cam(1.0):
            Q17.trail(c, x, 1070, lt2, t, 1.0, 1, 9)
        vig(an, c, 150)

    def smile():
        lt3 = lt - c2
        down = sstep(0.3, 1.6, lt3)
        rr = 14 * math.sin(clamp(lt3 / 1.0) * math.pi) if lt3 < 1.0 else 0.0
        rp = ps(t, 0.0, head=mix(-6, 4, down), kind="mace", hand=(mix(90, 100, down), mix(-520, -300, down)),
                ang=mix(-25, 70, down), lean=mix(8, -2, down))
        close33(an, c, t, lt3, dur - c2, "c333", "sohrab", rp, m + 0.12, zk=0.07, hp={"rear": rr} if rr > 1 else None)

    cuts(c, lt, [(0.0, ride_out), (c1, charge), (c2, smile)], 0.35)


# ================================================================== S04 the offer
def p33_s04(an, c, t):
    """The two riders face to face: 'Good morning, old man! How was your night?' / 'Throw down your mace and your sword
    of vengeance.' (Sohrab points at Rostam's mace) -- Sohrab close: 'Let us get down from our horses, sit together...
    and drink wine.' -- Rostam close, unmoved -- Sohrab close, his arm sweeping toward the armies: 'Let others come and
    fight...'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    m = MOOD["S04"]

    def both():
        point = sstep(L[1][0] + 0.2, L[1][0] + 0.8, lt)
        wave = sstep(0.1, 0.6, lt) * (1 - point)
        rpS = ps(t, jaw(an, "SOHRAB", t, 8), head=-2, kind="open",
                 hand=(mix(mix(90, 140, wave), 175, point), mix(mix(-300, -420, wave), -330, point)), rhand=(-20, -280))
        rpR = pr(t, 0.0, head=3, kind="oxmace", hand=(110, -330), ang=8)
        Rt = (230, 1060, 0.86, 1, rakhsh(rpR, t))
        St = (870, 1060, 0.82, -1, colt(rpS, t))
        two33(an, c, t, lt, c1 + 0.4, "f334", Rt, St, m, zk=0.05, focus=(540, 690))
        vig(an, c, 150)

    def sit():
        lt2 = lt - c1
        dn = sstep(0.2, 0.8, lt2) * (1 - sstep(L[2][0] + 1.8, L[2][0] + 2.3, lt))
        cup = sstep(L[2][0] + 2.2, L[2][0] + 2.8, lt)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=4 * dn - 2 * cup, kind="open",
                hand=(mix(mix(90, 150, dn), 80, cup), mix(mix(-300, -200, dn), -470, cup)), rhand=(-20, -280))
        close33(an, c, t, lt2, c2 - c1 + 0.4, "c334", "sohrab", rp, m, zk=0.06)

    def unmoved():
        lt3 = lt - c2
        rp = pr(t, 0.0, head=6 + 2 * math.sin(t * 0.5), kind="oxmace", hand=(110, -330), ang=8)
        close33(an, c, t, lt3, c3 - c2 + 0.4, "c334b", "rostam", rp, m, zk=0.06)

    def others():
        lt4 = lt - c3
        sw = sstep(0.3, 1.4, lt4)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-2 - 2 * sw, kind="open", hand=(mix(120, 30, sw), mix(-330, -470, sw)),
                rhand=(-20, -280), lean=-3 * sw)
        close33(an, c, t, lt4, dur - c3, "c334c", "sohrab", rp, m, zk=0.06)

    cuts(c, lt, [(0.0, both), (c1, sit), (c2, unmoved), (c3, others)], 0.3)


# ================================================================== S05 my heart is full of love for you
def p33_s05(an, c, t):
    """The two riders low in the frame under the verse card, Sohrab's hand on his heart: 'My heart is full of love for
    you... and my face burns with shame.' -- Sohrab close, his open hand held out: 'Surely you come from a family of
    heroes. Tell me who you are.' / 'Do not hide your name from me.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    m = MOOD["S05"]

    def heart():
        rpS = ps(t, jaw(an, "SOHRAB", t, 8), head=6, kind="fist", hand=(90, -300), rhand=(40, -400), rhand_kind="open")
        rpR = pr(t, 0.0, head=4, kind="oxmace", hand=(110, -330), ang=8)
        Rt = (240, 1300, 0.86, 1, rakhsh(rpR, t))
        St = (860, 1300, 0.82, -1, colt(rpS, t))
        two33(an, c, t, lt, c1 + 0.4, "f335", Rt, St, m, zk=0.04, focus=(540, 860), gy=980)
        vig(an, c, 150)

    def name():
        lt2 = lt - c1
        ask = sstep(0.2, 0.8, lt2)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-3 * ask, kind="open", hand=(mix(90, 170, ask), mix(-300, -350, ask)),
                rhand=(-20, -280), lean=4 * ask)
        close33(an, c, t, lt2, dur - c1, "c335", "sohrab", rp, m, zk=0.07)

    cuts(c, lt, [(0.0, heart), (c1, name)], 0.35)


# ================================================================== S06 the refusal
def p33_s06(an, c, t):
    """Rostam close and low under the verse card: 'Last night we spoke of wrestling. I will not be tricked. Do not
    try.' -- closer: 'I am no child, even if you are young. I came here to wrestle.' -- the two: he lifts his mace to
    the sky: 'Let us fight, and God will decide the end.' -- Rostam close: 'I am not a man of sweet words and tricks.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    m = MOOD["S06"]

    def low():
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=4, kind="oxmace", hand=(110, -330), ang=8)
        close33(an, c, t, lt, c1 + 0.4, "c336", "rostam", rp, m, y=1560, zk=0.04)

    def child():
        lt2 = lt - c1
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=2, kind="oxmace", hand=(110, -330), ang=8,
                rhand=(mix(60, 70, sstep(0.3, 0.8, lt2)), mix(-290, -300, sstep(0.3, 0.8, lt2))))
        close33(an, c, t, lt2, c2 - c1 + 0.4, "c336b", "rostam", rp, m, zk=0.07)

    def god():
        lt3 = lt - c2
        up = sstep(0.5, 1.3, lt3)
        rpR = pr(t, jaw(an, "ROSTAM", t, 7), head=-6 * up, kind="oxmace", hand=(mix(110, 70, up), mix(-330, -560, up)),
                 ang=mix(8, -10, up))
        rpS = ps(t, 0.0, head=6, kind="fist", hand=(90, -300), rhand=(-20, -280))
        Rt = (230, 1060, 0.86, 1, rakhsh(rpR, t))
        St = (870, 1060, 0.82, -1, colt(rpS, t))
        two33(an, c, t, lt3, c3 - c2 + 0.4, "f336", Rt, St, m, zk=0.05, focus=(540, 690))
        vig(an, c, 150)

    def tricks():
        lt4 = lt - c3
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=3 + 3 * math.sin(lt4 * 5.0) * sstep(0.2, 0.5, lt4) * (1 - sstep(1.4, 1.8, lt4)),
                kind="oxmace", hand=(110, -330), ang=8)
        close33(an, c, t, lt4, dur - c3, "c336c", "rostam", rp, m, zk=0.07)

    cuts(c, lt, [(0.0, low), (c1, child), (c2, god), (c3, tricks)], 0.3)


# ================================================================== S07 so be it
def p33_s07(an, c, t):
    """Sohrab close: his head sinks ('Such words from an old man...'), then lifts: 'I wished that you would die one day in
    your bed...' -- closer, harder, his hand closing on his mace: 'But if your life is in my hands... so be it. It is
    God's will.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c1 = L[2][0] - 0.3
    m = MOOD["S07"]

    def sad():
        sink = sstep(0.0, 0.8, lt) * (1 - sstep(L[1][0], L[1][0] + 0.8, lt))
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=10 * sink, kind="open", hand=(mix(110, 80, sink), -300), rhand=(-20, -280))
        close33(an, c, t, lt, c1 + 0.4, "c337", "sohrab", rp, m, zk=0.05)

    def hard():
        lt2 = lt - c1
        grab = sstep(L[2][0] + 1.4, L[2][0] + 2.2, lt)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-2, kind="mace", hand=(mix(70, 110, grab), mix(-260, -420, grab)),
                ang=mix(150, 10, grab), rhand=(-20, -280))
        close33(an, c, t, lt2, dur - c1, "c337b", "sohrab", rp, m, zk=0.09, focus=(600, 600))

    cuts(c, lt, [(0.0, sad), (c1, hard)], 0.3)


# ================================================================== S08 + END on foot
REST_R = {"hand": (100, -300), "rhand": (-30, -262)}
REST_S = {"hand": (100, -300), "rhand": (-30, -262)}


def p33_s08(an, c, t):
    """The rock in the middle of the field: Rakhsh and the colt tied to it, the two men on foot walking apart from the
    horses: 'So they got down from their horses, and tied them to a rock.' -- Sohrab close on foot: 'Come then, old
    man!' -- Rostam close on foot: 'Come, boy!' -- the two walk at each other and lock, each gripping the other's
    shoulder and belt: 'Then they went at each other on foot...' / '...and neither knew that he was wrestling with his
    own father, or his own son.' (END: the hold goes on, dust rising)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.2
    c3 = L[3][0] - 0.3
    m = MOOD["S08"]
    horses = ((330, 1010), (750, 1010), (540, 1016), 0.5)

    def tie():
        u = clamp((lt - 0.4) / 3.0)
        PR = p_foot(t, 0.0, 2, (100, -300), "oxmace", 70, stance=(50, 44), mode="walk" if u < 1 else "stand",
                    phase=lt * 4.2, stride=18)
        PS = p_foot(t, 0.0, 2, (100, -300), "fist", stance=(50, 44), mode="walk" if u < 1 else "stand",
                    phase=lt * 4.2 + 1, stride=18)
        people = [(mix(340, 230, u), 1170, 0.62, 1, PR, "rostam", "r:", GOLDR),
                  (mix(740, 850, u), 1170, 0.6, -1, PS, "sohrab", "s:", COLT)]
        # they walk out of the horses' line, toward the open ground in front
        foot_two(an, c, t, lt, c1 + 0.4, "f338", people, m, zk=0.04, focus=(540, 980), zoom0=0.12, horses=horses)

    def come_s():
        lt2 = lt - c1
        bk = sstep(0.1, 0.5, lt2)
        PS = p_foot(t, jaw(an, "SOHRAB", t, 8), -4, (mix(100, 160, bk), mix(-300, -420, bk)), "open", stance=(60, 50),
                    rhand=(-40, -270))
        foot_two(an, c, t, lt2, c2 - c1 + 0.4, "c338", [(690, 1500, 1.55, -1, PS, "sohrab", "s:", COLT)], m, zk=0.06,
                 focus=(620, 640), gy=1150)

    def come_r():
        lt3 = lt - c2
        PR = p_foot(t, jaw(an, "ROSTAM", t, 8), 4, (120, -360), "fist", stance=(66, 56), rhand=(70, -330), lean=6)
        foot_two(an, c, t, lt3, c3 - c2 + 0.4, "c338b", [(380, 1500, 1.5, 1, PR, "rostam", "r:", GOLDR)], m, zk=0.06,
                 focus=(460, 640), gy=1150)

    def lock_shot():
        lt4 = lt - c3
        d4 = dur - c3
        X, Yg, s = 470, 1210, 0.95
        meet = 1.6
        u = clamp(lt4 / meet)
        hold = sstep(meet - 0.2, meet + 0.5, lt4)
        strain = sstep(meet + 0.4, meet + 1.6, lt4)
        push = 0.35 * math.sin((lt4 - meet) * 0.9) * strain
        gap = 260 * (1 - ease(u))
        rest = (p_foot(t, 0.0, -2, REST_R["hand"], "fist", rhand=REST_R["rhand"]),
                p_foot(t, 0.0, -2, REST_S["hand"], "fist", rhand=REST_S["rhand"]))
        Rt, St = grip_poses(t, X, Yg, s, push, strain, hold=hold, rest=rest, dr=gap, ds=gap)
        if u < 1:
            for (T_, ph) in ((Rt, 0.0), (St, 1.0)):
                T_[4].update(mode="walk", phase=lt4 * 5.0 + ph, stride=22)
        zoom0 = 0.0
        foot_two(an, c, t, lt4, d4, "f338b", wrestlers(Rt, St), m, zk=0.1, focus=(540, 900), zoom0=zoom0,
                 horses=((720, 1000), (1010, 1000), (865, 1004), 0.34))
        if strain > 0.05:
            for j in range(3):
                S.dust(c, X - 140 + 140 * j, Yg + 10, 70, t, (236, 204, 160), 90 * strain, j + 70)

    cuts(c, lt, [(0.0, tie), (c1, come_s), (c2, come_r), (c3, lock_shot)], 0.3)


import p27_scenes as T27                              # coil() (the lasso at Rakhsh's saddle)

P33 = {"S01": p33_s01, "TITLE": p33_s01, "S02": p33_s02, "S03": p33_s03, "S04": p33_s04, "S05": p33_s05, "S06": p33_s06,
       "S07": p33_s07, "S08": p33_s08, "END": p33_s08}
SHIFT33 = {}

register(P33, SHIFT33)
