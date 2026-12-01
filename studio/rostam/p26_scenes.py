"""Part 26 (Zhendeh Razm; row 13 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p25_scenes (and through it parts 15-24's helpers) and registers part 26's shots.
New here, to reuse: fallen() (a man knocked backwards to the floor, any look; u 0..1, lying still at 1), torch_light()
(glow and flame at a 'torch' prop's anchor; puppets.py has the new 'torch' prop), confront() (two people face to face in
the dark court: the one at the left in the shadow, the other against the lit doorway), court_wide() (the court wide with
the floor at y=900, so a body lying on the ground reads against the light from the hall), giv_watch() (night in the
Iranian camp: tents, a fire, Giv on guard; people come out of the dark at the left).
Line timings come from p26/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p21_scenes as K
import p24_scenes as T24
import p25_scenes as Y
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, torch
from p05_scenes import register, MOON
from p07_scenes import LN, seated
from p09_scenes import flick
from p13_scenes import cuts, HOOMAN

ROSTAM_TURK, ZHENDEH, FIRE, LAMP = Y.ROSTAM_TURK, Y.ZHENDEH, Y.FIRE, Y.LAMP
GIV = K.GIV
P = "p26"
TORCH = (255, 160, 86)


def torch_light(c, name, t, r=420, a=140, s=0.42, seed=0.0):
    """Glow and flame at a 'torch' prop's anchor (needs figures(..., anchors=True))."""
    p = A(name)
    if not p:
        return None
    S.glow(c, p[0], p[1], r, (255, 160, 80), a * flick(t, seed))
    S.flame(c, p[0], p[1] + 12, s, t, seed)
    return p


def fallen(cc, x, gy, s, u, t, P0, look, face=-1):
    """A man knocked backwards to the floor (facing left): he turns about his feet (which slide forward) and lands on
    his back; u = 0..1, lying still at 1."""
    k = ease(clamp(u))
    cc.save()
    cc.translate(x - 70 * k * s * (-face), gy)
    cc.rotate(-82 * k * face)
    P1 = dict(P0)
    P1.update({"hand": (mix(P0.get("hand", (40, -262))[0], -40, k), mix(P0.get("hand", (40, -262))[1], -560, k)), "hand_kind": "open",
               "rhand": (mix(-20, -120, k), mix(-262, -520, k)), "rhand_kind": "open", "head": mix(0, -16, k), "jaw": 0.0})
    person(cc, 0, 0, s, face, P1, t, look)
    cc.restore()


def confront(an, c, t, lt, dur, key, PR, PZ, zk=0.06, focus=(540, 700), zoom0=0.0, rx=290, zx=800, gy=1330, rs=1.32, zs=1.25,
             zon=True):
    """Face to face in the dark court: Rostam at the left in the shadow (cool rim), Zhendeh Razm at the right against
    the lit doorway of the hall."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.court_dark(an, c, t, cam, key, 870, 400, 660, 1110)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, rx, gy, rs, 1, PR, t, ROSTAM_TURK)
    an.figures(c, fr, MOON, (0, 0, 1080, 1600), alpha=110)
    if zon:
        def fz(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, zx, gy, zs, -1, PZ, t, ZHENDEH)
        an.figures(c, fz, LAMP, (0, 0, 1080, 1600), alpha=170)
    vig(an, c, 170)
    return cam


def court_wide(an, c, t, lt, dur, key, figs, zk=0.05, focus=(540, 700), zoom0=0.0, dawn=0.0, rim=LAMP, after=None,
               anchors=False, light=1.0):
    """The court wide, the floor at y=900 so a body on the ground reads against the light from the hall's doorway;
    figs(cc) draws the people (the camera is set)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.court_dark(an, c, t, cam, key, 800, 400, 600, 900, None, light, dawn, 70)

    def f(cc):
        with Cam(cc, focus, zoom)(1.0):
            figs(cc)
    an.figures(c, f, rim, (0, 0, 1080, 1400), alpha=165, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, 165)
    return cam


def court_close(an, c, t, lt, dur, key, people, zk=0.06, focus=(540, 660), zoom0=0.0, dawn=0.0, rim=LAMP, after=None,
                anchors=False, dx=860):
    """People close in the court (feet below the frame), the lit doorway behind at dx."""
    def setfn(an_, c_, t_, cam_, k_):
        Y.court_dark(an_, c_, t_, cam_, k_, dx, 400, 660, 1110, None, 1.0, dawn)
    return Y.single(an, c, t, lt, dur, key, setfn, people, rim, zk, focus, zoom0, 170, after, anchors, 170)


def giv_watch(an, c, t, cam, key, gy=1330):
    """Night in the Iranian camp at its edge: the enemy's fires across the field, tents at the right, a fire."""
    T24.camp_night(an, c, t, cam, key, 1040, 740, 930)
    with cam(0.8):
        for (x, s) in ((820, 1.5), (1090, 1.9)):
            S.tent(c, x, 1080, s, t + x, (50, 30, 32))
    with cam(1.0):
        ground(c, gy - 230, (40, 24, 22), (8, 5, 8))
        S.glow(c, 1000, gy - 80, 560, (255, 150, 70), 110 * flick(t))


def body_on_floor(cc, t, x=565, gy=900, s=0.85):
    """Zhendeh Razm lying on his back on the floor of the court, his head to the right."""
    fallen(cc, x, gy, s, 1.0, t, {"hand": (40, -262)}, ZHENDEH)


# ================================================================== S01 + TITLE (hook)
def p26_s01(an, c, t):
    """Hook + title: in the dark court, Zhendeh Razm faces the tall stranger: 'Who are you? I have never seen your
    face...' -- 'Step into the light!' -- Rostam's fist closes and rises."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    reach = sstep(L[1][0], L[1][0] + 0.5, lt)
    fist = sstep(L[1][1] + 0.1, L[1][1] + 0.9, lt)
    PZ = {"hand": (mix(40, 170, reach), mix(-262, -360, reach)), "hand_kind": "open", "rhand": (-30, -262),
          "head": -6 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 9), "lean": 3 * reach, "wind": 0.4}
    PR = {"hand": (mix(40, 20, fist), mix(-262, -380, fist)), "hand_kind": "fist", "rhand": (-30, -262),
          "head": 4 + math.sin(t * 0.4), "wind": 0.4}
    confront(an, c, t, lt, dur, "cf261", PR, PZ, 0.1, zoom0=0.02)


# ================================================================== S02 the stranger in the dark
def p26_s02(an, c, t):
    """'Rostam had come alone, in the clothes of a Turk, to see the young hero Sohrab.' (Rostam hidden in the dark court,
    the feast seen through the doorway) -- 'But Sohrab's uncle, Zhendeh Razm, had stepped out of the feast...' (he comes
    out of the doorway) -- '...and seen him in the dark.' (he stops) -- close: 'You there! Why are you hiding out here?'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3

    def hidden():
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 4 + math.sin(t * 0.4), "wind": 0.4}
        Y.peek(an, c, t, lt, c1 + 0.4, "pk262", PR, Y.pose_s(t, cup=0.5 + 0.5 * math.sin(t * 0.8)), Y.pose_z(t), Y.pose_h(t),
               Y.pose_b(t))

    def out():
        lt2 = lt - c1
        u = clamp(lt2 / (L[2][0] - c1 + 0.6))
        peer = sstep(L[2][0] + 0.2, L[2][0] + 0.9, lt)
        PZ = {"mode": "walk" if 0 < u < 1 else "stand", "phase": lt * 3.6, "stride": 14, "head": -2 + 4 * peer + math.sin(t * 0.7),
              "hand": (mix(40, 110, peer), mix(-262, -320, peer)), "hand_kind": "open", "rhand": (-30, -262), "wind": 0.4}
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 4 + math.sin(t * 0.4), "wind": 0.3}
        Y.court_door(an, c, t, lt2, c2 - c1 + 0.4, "cd262", PR, PZ, mix(820, 600, ease(u)), True, zk=0.06)

    def call():
        lt3 = lt - c2
        point = sstep(L[3][0], L[3][0] + 0.5, lt)
        PZ = {"hand": (mix(40, 180, point), mix(-262, -400, point)), "hand_kind": "open", "rhand": (-30, -262),
              "head": -2 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 9), "lean": -2 * point, "wind": 0.4}
        court_close(an, c, t, lt3, dur - c2, "cc262", [(760, 1450, 1.62, -1, PZ, ZHENDEH, "")], 0.06, (640, 660))

    cuts(c, lt, [(0.0, hidden), (c1, out), (c2, call)], 0.4)


# ================================================================== S03 one blow
def p26_s03(an, c, t):
    """Zhendeh Razm close, looking up at the stranger: 'You are taller than any man in our army... Who are you?' --
    face to face, he reaches out: 'I have never seen your face... Step into the light!' -- 'Rostam did not answer. He
    struck him once, on the neck, with his fist.' (wide: the blow; he falls back on the floor) -- 'One blow... and
    Zhendeh Razm fell, and never rose again.' -- Rostam close in the dark, looking down, then away: 'Rostam did not know
    who he was. He only knew that no one must see his face.' -- 'And he vanished into the night.' (out through the
    broken gate)"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[5][0] - 0.3
    tb = L[2][0] + 3.0                     # the blow

    def zclose():
        PZ = {"hand": (mix(40, 120, sstep(0.3, 0.9, lt)), mix(-262, -330, sstep(0.3, 0.9, lt))), "hand_kind": "open",
              "rhand": (-30, -262), "head": -12 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 9), "wind": 0.4}
        court_close(an, c, t, lt, c1 + 0.4, "cc263", [(760, 1450, 1.62, -1, PZ, ZHENDEH, "")], 0.06, (640, 660))

    def face():
        lt2 = lt - c1
        reach = sstep(L[1][0] + 0.8, L[1][0] + 1.4, lt)
        PZ = {"hand": (mix(40, 170, reach), mix(-262, -350, reach)), "hand_kind": "open", "rhand": (-30, -262),
              "head": -6 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 9), "lean": 4 * reach, "wind": 0.4}
        PR = {"hand": (40, -262), "hand_kind": "fist", "rhand": (-30, -262), "head": 5 + math.sin(t * 0.4), "wind": 0.4}
        confront(an, c, t, lt2, c2 - c1 + 0.4, "cf263", PR, PZ, 0.06)

    def blow():
        lt3 = lt - c2
        wind_up = sstep(tb - 0.9, tb - 0.25, lt)
        hit = sstep(tb - 0.25, tb, lt)
        u = clamp((lt - tb) / 0.7)
        down = sstep(L[3][0] + 0.5, L[3][0] + 1.5, lt)
        if hit < 1:
            hand = (mix(mix(40, -10, wind_up), 190, hit), mix(mix(-262, -330, wind_up), -380, hit))
        else:
            hand = (mix(190, 60, sstep(tb + 0.3, tb + 1.2, lt)), mix(-380, -280, sstep(tb + 0.3, tb + 1.2, lt)))
        PR = {"hand": hand, "hand_kind": "fist", "rhand": (-30, -262), "head": 4 + 10 * down + math.sin(t * 0.4),
              "lean": 6 * hit * (1 - sstep(tb + 0.3, tb + 1.2, lt)) + 6 * down, "wind": 0.4}
        PZ = {"hand": (130, -330), "hand_kind": "open", "rhand": (-30, -262), "head": -6, "wind": 0.4}

        def figs(cc):
            person(cc, 300, 900, 0.98, 1, PR, t, ROSTAM_TURK)
            if lt < tb:
                person(cc, 560, 900, 0.9, -1, PZ, t, ZHENDEH)
            else:
                fallen(cc, 560, 900, 0.9, u, t, PZ, ZHENDEH)
        court_wide(an, c, t, lt3, c3 - c2 + 0.4, "cw263", figs, 0.05, (480, 720), 0.08)

    def rclose():
        lt4 = lt - c3
        away = sstep(L[4][1] - 0.6, L[4][1] + 0.4, lt)
        PR = {"hand": (40, -262), "hand_kind": "fist", "rhand": (-30, -262), "head": 12 - 16 * away + math.sin(t * 0.4), "wind": 0.3}
        Y.rostam_dark(an, c, t, lt4, c4 - c3 + 0.4, "rd263", PR, 0.06, 420 + 0 * away, 1560, 2.0, -1 if away > 0.5 else 1)

    def gone():
        lt5 = lt - c4
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt5 / (dur - c4))
        cam = Cam(c, focus, zoom)
        Y.night_gate(an, c, t, cam, "ng263")
        u = clamp(lt5 / (dur - c4))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(545, 1200, ease(u)), 1004, 0.64, 1, {"mode": "walk", "phase": lt * 4.4, "stride": 18, "head": 2,
                                                                     "wind": 0.6}, t, ROSTAM_TURK)
        an.figures(c, figs, FIRE, (0, 300, 1080, 1200), alpha=160)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, zclose), (c1, face), (c2, blow), (c3, rclose), (c4, gone)], 0.4)


# ================================================================== S04 the empty seat
def p26_s04(an, c, t):
    """At the feast, Sohrab looks at the empty seat beside him: 'Where is my uncle? He has been gone too long.' --
    Hooman: 'Perhaps he went to check the guards, my lord.' -- Sohrab: 'Go and find him.' -- the hall wide, a warrior runs
    in: 'My lord! Zhendeh Razm... he is lying dead by the gate!'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.5

    def seat(lt_, d_, k0, send=0.0):
        zoom = 1.0 + 0.06 * ease(lt_ / max(d_, 0.1))
        focus = (560, 640)
        cam = Cam(c, focus, zoom)
        Y.fort_hall(an, c, t, cam, "fh264" + str(k0), 1000, 560)
        look = sstep(0.2, 0.8, lt)
        PS = {"hand": (mix(70, 150, send), mix(-290, -400, send)), "hand_kind": "open" if send > 0.3 else "cup",
              "rhand": (40, -270), "head": 6 + 4 * look + math.sin(t * 0.5) - 6 * send, "jaw": jaw(an, "SOHRAB", t, 8), "lean": 2}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 330, 1000, 1.12, 1, PS, t, "sohrab")
                Y.bench(cc, 800, 1000, 1.12, 100, 110)
        an.figures(c, figs, LAMP, (0, 0, 1080, 1500), alpha=170)
        with cam(1.0):
            # the uncle's cup, left on the empty seat, catching the lamplight
            x, y = 820, 1000 - 110 * 1.12 - 14
            c.drawPath(spath([(x - 5, y, 0), (x - 17, y - 34, 0), (x + 17, y - 34, 0), (x + 5, y, 0)]), paint(C(214, 160, 84)))
            c.drawPath(spath([(x - 12, y + 6, 0), (x + 12, y + 6, 0), (x + 4, y, 0), (x - 4, y, 0)]), paint(C(190, 136, 70)))
            S.glow(c, x, y - 18, 60, (255, 200, 120), 90)
        vig(an, c, 165)

    def hooman():
        lt2 = lt - c1
        PH = {"hand": (mix(40, 120, sstep(L[1][0], L[1][0] + 0.5, lt)), mix(-262, -330, sstep(L[1][0], L[1][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-30, -270), "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "HOOMAN", t, 8), "wind": 0.3}
        Y.single(an, c, t, lt2, c2 - c1 + 0.4, "fh264h", lambda an_, c_, t_, cam_, k_: Y.fort_hall(an_, c_, t_, cam_, k_, 1420, 700),
                 [(760, 1420, 1.55, -1, PH, HOOMAN, "")], LAMP, 0.06, (640, 660))

    def news():
        lt4 = lt - c3
        u = clamp(lt4 / 1.6)
        jolt = sstep(L[3][0] + 1.2, L[3][0] + 1.8, lt)
        PR = {"mode": "walk" if u < 1 else "stand", "phase": lt * 6, "stride": 24, "lean": 10 * (1 - u) + 4,
              "hand": (mix(80, 170, sstep(L[3][0], L[3][0] + 0.5, lt)), mix(-300, -420, sstep(L[3][0], L[3][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-40, -300), "head": 2, "jaw": jaw(an, "RIDER", t, 10), "wind": 0.6}
        PS = Y.pose_s(t, 0.0, 0.0, 0.0, 0.0, 0.0)
        PS.update({"hand": (mix(110, 150, jolt), mix(-300, -400, jolt)), "hand_kind": "open", "head": 2 - 8 * jolt, "lean": -4 * jolt})
        PH = Y.pose_h(t)
        PH.update({"hand": (110, -300), "head": 2 - 6 * jolt})
        def run(cc):
            person(cc, mix(1240, 1010, ease(u)), 900, 0.9, -1, PR, t, "rider")
        Y.feast_wide(an, c, t, lt4, dur - c3, "fh264w", PS, Y.pose_z(t), PH, Y.pose_b(t), 0.04, cups=1 - jolt, music=False,
                     zhendeh=False, extra=run)

    cuts(c, lt, [(0.0, lambda: seat(lt, c1 + 0.4, 0)), (c1, hooman),
                 (c2, lambda: seat(lt - c2, c3 - c2 + 0.4, 1, sstep(L[2][0], L[2][0] + 0.4, lt))), (c3, news)], 0.35)


# ================================================================== S05 the torches
def p26_s05(an, c, t):
    """'Sohrab ran out with torches and found his uncle on the ground.' (the court wide: the body before the lit doorway,
    Sohrab running to it with a torch-bearer) -- Sohrab on his knees: 'Uncle! Who has done this to you?' -- Hooman with a
    torch: 'Only one blow, my lord... and not a single wound.' -- Sohrab rises: 'A wolf came into our camp tonight, while
    we were feasting.' -- 'Tomorrow, I will find him... and I will have my revenge.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3

    def wide():
        u = clamp((lt - 0.4) / 2.2)
        kneel = lt > 2.8

        def figs(cc):
            body_on_floor(cc, t)
            tag("tb:")
            person(cc, mix(-160, 190, ease(clamp((lt - 0.9) / 2.2))), 900, 0.8, 1,
                   {"mode": "walk" if lt < 3.1 else "stand", "phase": lt * 5, "stride": 22, "hand_kind": "torch", "hand": (110, -380),
                    "rhand": (-30, -262), "head": 6, "wind": 0.5}, t, "warrior_tu")
            tag("")
            if kneel:
                person(cc, 400, 900, 0.92, 1, {"mode": "kneel", "hand": (150, -150), "hand_kind": "open", "rhand": (100, -170),
                                               "rhand_kind": "open", "head": 14, "lean": 10, "wind": 0.5}, t, "sohrab")
            else:
                person(cc, mix(-120, 400, ease(u)), 900, 0.92, 1, {"mode": "walk", "phase": lt * 6, "stride": 24, "lean": 8,
                                                                  "hand": (120, -330), "hand_kind": "open", "wind": 1.0}, t, "sohrab")

        def after(c_, cam_):
            torch_light(c_, "tb:flame", t, 360, 130, 0.36, 1.0)
        court_wide(an, c, t, lt, c1 + 0.4, "cw265", figs, 0.05, (520, 720), 0.08, after=after, anchors=True)

    def sohrab():
        lt2 = lt - c1
        PS = {"mode": "kneel", "hand": (150, -170), "hand_kind": "open", "rhand": (100, -190), "rhand_kind": "open",
              "head": 16 - 10 * sstep(L[1][0], L[1][0] + 0.6, lt) + math.sin(t * 0.6), "jaw": jaw(an, "SOHRAB", t, 9), "lean": 8,
              "wind": 0.5}

        def after(c_, cam_):
            S.glow(c_, 980, 760, 520, (255, 160, 80), 110 * flick(t))
        court_close(an, c, t, lt2, c2 - c1 + 0.4, "cc265", [(420, 1360, 1.55, 1, PS, "sohrab", "")], 0.06, (480, 660), after=after)

    def hooman():
        lt3 = lt - c2
        PH = {"hand_kind": "torch", "hand": (100, -380), "rhand": (-30, -270), "head": 8 + math.sin(t * 0.6),
              "jaw": jaw(an, "HOOMAN", t, 8), "wind": 0.4}

        def after(c_, cam_):
            torch_light(c_, "hm:flame", t, 420, 150, 0.5, 2.0)
        court_close(an, c, t, lt3, c3 - c2 + 0.4, "cc265h", [(700, 1420, 1.55, -1, PH, HOOMAN, "hm:")], 0.06, (620, 660),
                    after=after, anchors=True)

    def vow():
        lt4 = lt - c3
        up = sstep(0.0, 1.2, lt4)
        fist = sstep(L[4][0] + 1.2, L[4][0] + 1.8, lt)
        PS = {"mode": "kneel" if up < 0.5 else "stand", "hand": (mix(60, 120, fist), mix(-280, -540, fist)), "hand_kind": "fist",
              "rhand": (-30, -262), "head": 6 - 8 * fist + math.sin(t * 0.5), "jaw": jaw(an, "SOHRAB", t, 9), "wind": 1.0}

        def after(c_, cam_):
            S.glow(c_, 1000, 800, 520, (255, 160, 80), 110 * flick(t))
        court_close(an, c, t, lt4, dur - c3, "cc265v", [(560, 1420, 1.5, -1, PS, "sohrab", "")], 0.07, (560, 640), after=after)

    cuts(c, lt, [(0.0, wide), (c1, sohrab), (c2, hooman), (c3, vow)], 0.4)


# ================================================================== S06 Giv on watch
def p26_s06(an, c, t):
    """'In the Iranian camp, Giv was keeping watch.' (Giv walks his round by the tents, spear on his shoulder) -- a tall
    figure comes out of the dark: Giv draws his sword: 'Halt! Who goes there?' -- 'Put down your sword, Giv. It is me.' --
    'Rostam! In the clothes of a Turk? Where have you been?' -- 'In the enemy's camp. Take me to the king.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(5)]
    c1 = L[1][0] - 0.5

    def rounds():
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        giv_watch(an, c, t, cam, "gw266", 1150)
        u = clamp(lt / (c1 + 0.4))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(700, 480, u), 1160, 0.7, -1, {"mode": "walk", "phase": lt * 3.6, "stride": 16, "rhand_kind": "spear",
                                                            "rhand": (-10, -300), "hand": (40, -262), "wind": 0.5}, t, GIV)
        an.figures(c, figs, FIRE, (0, 300, 1080, 1300), alpha=165)
        vig(an, c, 160)

    def halt():
        lt2 = lt - c1
        zoom = 1.0 + 0.05 * ease(lt2 / (dur - c1))
        focus = (540, 700)
        cam = Cam(c, focus, zoom)
        giv_watch(an, c, t, cam, "gw266b")
        u = clamp(lt2 / 2.0)
        draw_ = sstep(L[1][0] - 0.2, L[1][0] + 0.4, lt)
        lower = sstep(L[2][0] + 1.0, L[2][0] + 1.8, lt)
        PG = {"hand_kind": "sword", "hand": (mix(40, 150, draw_ * (1 - lower)), mix(-262, -400, draw_ * (1 - lower))),
              "sword": mix(0, -60, draw_ * (1 - lower)), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.6) - 4 * draw_ * (1 - lower),
              "jaw": jaw(an, "GIV", t, 9), "lean": -3 * draw_ * (1 - lower), "wind": 0.5}
        PR = {"mode": "walk" if u < 1 else "stand", "phase": lt * 3.6, "stride": 14,
              "hand": (mix(40, 120, sstep(L[2][0], L[2][0] + 0.5, lt)), mix(-262, -330, sstep(L[2][0], L[2][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-30, -262), "head": 3 + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.4}

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(-160, 270, ease(u)), 1330, 1.3, 1, PR, t, ROSTAM_TURK)
        an.figures(c, fr, MOON, (0, 0, 1080, 1600), alpha=140)

        def fg(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 800, 1330, 1.26, -1, PG, t, GIV)
        an.figures(c, fg, FIRE, (0, 0, 1080, 1600), alpha=170)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, rounds), (c1, halt)], 0.4)


# ================================================================== S07 before the king
def p26_s07(an, c, t):
    """Before the king's tent: 'My king, I have seen the young Turk. No one has ever seen such a hero among the Turks.
    He is as tall as a cypress.' -- what he saw: Sohrab on his throne, the shadow of Sam behind him: 'You would say he is
    Sam, the great rider.' -- Rostam close: 'One of his warriors found me in the dark. I struck him once... and he fell.' --
    Kavus close: 'Then tomorrow, Rostam... Iran will need all your strength.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def two():
        tall = sstep(L[1][1] - 1.6, L[1][1] - 0.8, lt)
        PR = {"hand": (mix(40, 140, tall), mix(-262, -560, tall)), "hand_kind": "open", "rhand": (-30, -262),
              "head": 2 + math.sin(t * 0.5) - 4 * tall, "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.6}
        PK = {"hand": (40, -262), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.6), "wind": 0.5}
        Y.tent_two(an, c, t, lt, c1 + 0.4, "rt267", PR, PK, ROSTAM_TURK)

    def vision():
        lt2 = lt - c1
        cam = Y.sohrab_throne(an, c, t, lt2, c2 - c1 + 0.4, "st267", Y.pose_s(t, 0.0, 0.5 + 0.5 * math.sin(lt2 * 0.9), 0.3), 0.06,
                              vision=sstep(L[2][0] - 0.2, L[2][0] + 0.8, lt), frame=0.0)
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint(C(255, 220, 170, 26)))

    def rostam():
        lt3 = lt - c2
        fist = sstep(L[3][0] + 2.2, L[3][0] + 2.8, lt)
        PR = {"hand": (mix(40, 110, fist), mix(-262, -360, fist)), "hand_kind": "fist", "rhand": (-30, -262),
              "head": 2 + math.sin(t * 0.5) + 6 * fist, "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.6}
        Y.single(an, c, t, lt3, c3 - c2 + 0.4, "rt267r", lambda an_, c_, t_, cam_, k_: Y.royal_tent(an_, c_, t_, cam_, k_),
                 [(380, 1500, 1.78, 1, PR, ROSTAM_TURK, "")], FIRE, 0.06, (440, 640))

    def kavus():
        lt4 = lt - c3
        PK = {"hand": (mix(40, 130, sstep(L[4][0] + 0.6, L[4][0] + 1.2, lt)), mix(-262, -350, sstep(L[4][0] + 0.6, L[4][0] + 1.2, lt))),
              "hand_kind": "open", "rhand": (-30, -262), "head": 4 + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.5}
        Y.single(an, c, t, lt4, dur - c3, "rt267k", lambda an_, c_, t_, cam_, k_: Y.royal_tent(an_, c_, t_, cam_, k_),
                 [(720, 1460, 1.7, -1, PK, "kavus", "")], FIRE, 0.06, (660, 640))

    cuts(c, lt, [(0.0, two), (c1, vision), (c2, rostam), (c3, kavus)], 0.4)


# ================================================================== S08 + END who will show him now?
def p26_s08(an, c, t):
    """Rostam alone at the edge of the camp, looking at the enemy's fires: 'Rostam did not know who that young hero
    was.' -- the court of the White Fortress: the body before the lit doorway, Sohrab on his knees beside it, a
    torch-bearer: 'And he did not know that with one blow... he had killed the only man who could show Sohrab his
    father.' -- the same at dawn, the torch burnt low: 'That night, Sohrab sat beside his uncle until dawn.' -- Sohrab
    close at dawn: 'Uncle... who will show me my father now?'"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.4

    def rostam():
        focus = (560, 660)
        zoom = 1.0 + 0.08 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T24.camp_night(an, c, t, cam, "cn268", 1080, 760, 940)
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 6 + math.sin(t * 0.4), "wind": 0.7}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 780, 1460, 1.45, -1, PR, t, ROSTAM_TURK)
        an.figures(c, figs, MOON, (0, 100, 1080, 1600), alpha=160)
        vig(an, c, 165)

    def vigil(lt_, d_, dawn, key):
        def figs(cc):
            body_on_floor(cc, t)
            tag("tb:")
            person(cc, 190, 900, 0.8, 1, {"hand_kind": "torch", "hand": (110, -380), "rhand": (-30, -262), "head": 8, "wind": 0.4},
                   t, "warrior_tu")
            tag("")
            person(cc, 400, 900, 0.92, 1, {"mode": "kneel", "hand": (150, -150), "hand_kind": "open", "rhand": (100, -170),
                                           "rhand_kind": "open", "head": 16 + math.sin(t * 0.4), "lean": 10, "wind": 0.5}, t, "sohrab")

        def after(c_, cam_):
            torch_light(c_, "tb:flame", t, 360 * (1 - 0.5 * dawn), 130 * (1 - 0.6 * dawn), 0.36 * (1 - 0.5 * dawn), 1.0)
        court_wide(an, c, t, lt_, d_, key, figs, 0.05, (520, 720), 0.08, dawn, after=after, anchors=True, light=1 - 0.5 * dawn)

    def last():
        lt4 = lt - c3
        lift = sstep(L[4][0] + 0.2, L[4][0] + 1.2, lt)
        PS = {"mode": "kneel", "hand": (mix(150, 90, lift), mix(-170, -250, lift)), "hand_kind": "open", "rhand": (100, -190),
              "rhand_kind": "open", "head": 16 - 18 * lift + math.sin(t * 0.4), "jaw": jaw(an, "SOHRAB", t, 8), "lean": 8 - 6 * lift,
              "wind": 0.6}
        court_close(an, c, t, lt4, dur - c3, "cc268", [(420, 1360, 1.55, 1, PS, "sohrab", "")], 0.08, (480, 660), dawn=1.0)

    cuts(c, lt, [(0.0, rostam), (c1, lambda: vigil(lt - c1, c2 - c1 + 0.4, 0.0, "cw268")),
                 (c2, lambda: vigil(lt - c2, c3 - c2 + 0.4, sstep(L[3][0], L[3][1], lt), "cw268b")), (c3, last)], 0.45)


P26 = {"S01": p26_s01, "TITLE": p26_s01, "S02": p26_s02, "S03": p26_s03, "S04": p26_s04, "S05": p26_s05,
       "S06": p26_s06, "S07": p26_s07, "S08": p26_s08, "END": p26_s08}
SHIFT26 = {}

register(P26, SHIFT26)
