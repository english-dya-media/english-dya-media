"""Part 23 (The Angry King; row 12 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p22_scenes (and through it p21 and parts 15-20's helpers) and registers part 23's shots;
p24_scenes.py imports it and registers part 24's.
New here, to reuse: kavus_stand() (Kavus standing in his hall, close, in his anger; wall(cam) draws behind him),
rostam_close() (Rostam standing in Kavus's hall, close, facing the throne), kavus_wall() (the king's shadow swelling on
the wall), rise_shot() (Kavus rising from his throne, wide), fall_tus() (a man knocked backwards to the floor),
hall_wide() (the court wide: nobles at the left, Rostam and Giv, the king standing by his throne), embers() (sparks of
the king's fire), boast_story() (Rostam's boast told on the curtain: the earth under his feet, Rakhsh his throne, the
mace and the helmet), sunset_gate() (the palace gate at sunset with Rakhsh waiting).
Line timings come from p23/audio/timeline.json (LN), so the action follows the voices.
"""
import math
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p15_scenes as M
import p17_scenes as Q
import p19_scenes as N
import p21_scenes as K
import p22_scenes as Z
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK
from p05_scenes import register, shadow_layer
from p07_scenes import LN, dissolve
from p09_scenes import flick
from p11_scenes import sit_throne, throne
from p13_scenes import cuts
from p20_scenes import ride_bg

GIV, GUDARZ, TUS = K.GIV, K.GUDARZ, K.TUS
HALL, RAGE, DUSK, RAKHSH = K.HALL, K.RAGE, K.DUSK, Z.RAKHSH
P = "p23"


def rim(mood):
    return mixc(HALL, RAGE, mood)


def embers(an, c, t, key, a):
    """Sparks of the king's fire rising through the hall."""
    if a > 0.01:
        get(an, key, lambda: S.Motes(70, 23, 200, 1500)).draw(c, t, (255, 150, 80), 200 * a, rise=50, drift=0.4)


def kavus_wall(c, cam, grow, t, x=560, y=1330, s=1.5, a=0.8):
    """The king's shadow swelling on the wall behind him (grow 0..1)."""
    if grow <= 0.01:
        return
    g = ease(grow)
    with cam(0.6):
        shadow_layer(c, (0, 0, W, 1700), a * (0.35 + 0.45 * grow), (40, 6, 6), 3.0)
        person(c, mix(x, x - 90, g), mix(y, y + 320, g), s * mix(1.0, 1.7, g), -1,
               {"hand": (170, -500), "hand_kind": "open", "rhand": (60, -300), "head": -6, "wind": 0.9}, t, "kavus")
        c.restore()


def kavus_stand(an, c, t, lt, dur, key, PK, mood=1.0, x=720, s=1.6, gy=1420, zk=0.06, zoom0=0.0, focus=(600, 640),
                wall=None):
    """Kavus standing in his hall, close, facing left (toward Rostam), in his anger."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.kavus_hall(an, c, t, cam, key, gy, mood, banner=False)
    if wall:
        wall(cam)
    embers(an, c, t, "emb", mood)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, x, gy, s, -1, PK, t, "kavus")
    an.figures(c, figs, rim(mood), (0, 100, 1080, 1500), alpha=170)
    vig(an, c, 170)
    return cam


def rostam_close(an, c, t, lt, dur, key, PR, mood=0.9, x=380, s=1.5, gy=1430, face=1, zk=0.06, zoom0=0.0,
                 focus=(480, 660), wall=None, look="rostam"):
    """Rostam standing in Kavus's hall, close (facing the throne at the right when face=1)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.kavus_hall(an, c, t, cam, key, gy, mood, banner=False)
    if wall:
        wall(cam)
    embers(an, c, t, "emb", 0.6 * mood)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, x, gy, s, face, PR, t, look)
    an.figures(c, figs, rim(mood), (0, 100, 1080, 1500), alpha=170)
    vig(an, c, 168)
    return cam


def fall_tus(cc, x, gy, s, u, t, P0):
    """Tus (facing left) knocked backwards: turns about his feet (which slide forward) and lands on the floor."""
    k = ease(clamp(u))
    cc.save()
    cc.translate(x - 70 * k, gy)
    cc.rotate(80 * k)
    P1 = dict(P0)
    P1.update({"hand": (mix(150, -40, k), mix(-340, -560, k)), "hand_kind": "open", "rhand": (mix(-20, -120, k), mix(-262, -520, k)),
               "rhand_kind": "open", "head": mix(0, -14, k)})
    person(cc, 0, 0, s, -1, P1, t, TUS)
    cc.restore()


def hall_wide(an, c, t, lt, dur, key, mood, nobles, PR, PG, PK, zk=0.05, focus=(560, 700), kx=700, throne_x=900):
    """The court, wide: nobles at the left, Rostam and Giv in the middle, Kavus standing by his throne at the right."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.kavus_hall(an, c, t, cam, key, 900, mood, True, 1040)
    embers(an, c, t, "emb", 0.6 * mood)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            throne(cc, throne_x, 900, 1.0, -1)
            for (x, s, face, Pn, look) in nobles:
                person(cc, x, 900, s, face, Pn, t, look)
            person(cc, 290, 900, 0.86, 1, PG, t, GIV)
            person(cc, 450, 900, 0.9, 1, PR, t, "rostam")
            person(cc, kx, 900, 1.0, -1, PK, t, "kavus")
    an.figures(c, figs, rim(mood), (0, 150, 1080, 1150), alpha=165)
    vig(an, c, 160)
    return cam


def sunset_gate(an, c, t, cam, key, gy=1330, gx=780):
    """The palace gate at sunset (Zabol's gate set from part 21, warm torches)."""
    K.zabol_gate(an, c, t, cam, key, gy, gx, 420)


def boast_story(an, t, lt, L):
    """Rostam's boast on the curtain: standing on the round earth; on Rakhsh (his throne); the mace raised and the
    helmet (his seal and his crown)."""
    earth = 1 - sstep(L[2][0] + 1.4, L[2][0] + 1.8, lt)
    rk = sstep(L[2][0] + 1.4, L[2][0] + 1.8, lt) * (1 - sstep(L[3][0] - 0.3, L[3][0] + 0.1, lt))
    mace = sstep(L[3][0] - 0.3, L[3][0] + 0.1, lt)
    up = sstep(L[3][0] + 0.2, L[3][0] + 1.2, lt)

    def draw(c):
        if earth > 0.01:
            c.saveLayerAlpha(None, int(255 * clamp(earth)))
            c.drawCircle(540, 2350, 1500, paint(C(*INK)))
            person(c, 540, 870, 0.95, 1, {"hand": (120, -330), "hand_kind": "fist", "rhand": (-40, -262), "head": -3,
                                          "wind": 0.8, "stance": (58, 48)}, t, "rostam")
            c.restore()
        if rk > 0.01:
            c.saveLayerAlpha(None, int(255 * rk))
            horse(c, 560, 900, 0.86, 1, {"gait": "stand", "saddle": True, "neck": 14 + 4 * math.sin(t * 1.3),
                                         "head": 6 * math.sin(t * 0.9), "rider": "rostam",
                                         "rider_pose": {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "head": -2,
                                                        "wind": 0.9}}, t)
            c.restore()
        if mace > 0.01:
            c.saveLayerAlpha(None, int(255 * mace))
            person(c, 520, 900, 1.05, 1, {"hand_kind": "oxmace", "hand": (mix(110, 60, up), mix(-330, -580, up)),
                                          "mace": mix(10, -10, up), "head": -2, "wind": 0.9, "stance": (58, 48)}, t, "rostam")
            c.restore()
    return draw


# ================================================================== S01 + TITLE (hook)
def p23_s01(an, c, t):
    """Hook + title: in his hall, red with anger, King Kavus points: 'Tus! Take Rostam and Giv... and hang them both
    alive!' (his shadow swells on the wall)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    point = sstep(L[0][0] + 0.1, L[0][0] + 0.7, lt)
    slam = sstep(L[1][0] + 0.2, L[1][0] + 0.6, lt)
    PK = {"hand": (mix(110, 190, point) - 30 * slam, mix(-300, -420, point) + 120 * slam), "hand_kind": "open" if slam < 0.5 else "fist",
          "rhand": (60, -280), "head": 2 - 4 * point + 5 * slam + math.sin(t * 0.7), "jaw": jaw(an, "KAVUS", t, 9),
          "lean": 5 * point + 3 * slam}
    grow = sstep(L[1][0], L[1][1] + 3.0, lt)
    K.kavus_close(an, c, t, lt, dur, "kh231", PK, 0.08, 0.02, 1.0,
                  lambda cam: (kavus_wall(c, cam, grow, t), embers(an, c, t, "emb", 1.0)))


# ================================================================== S02 the arrival
def p23_s02(an, c, t):
    """'At last, Rostam and Giv reached the palace of King Kavus.' (they walk into the hall; the king on his throne)
    -- Rostam bows: 'Long live the king! Rostam has come.' -- 'But the king did not answer. He did not even look at
    them.' (close: Kavus, chin up, looking away) -- Giv, low: 'Rostam... I told you.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(4)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.4

    def wide():
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        bow = sstep(L[1][0], L[1][0] + 0.6, lt)
        PK = {"hand": (110, -300), "rhand": (60, -280), "head": -6 + math.sin(t * 0.4)}

        def extra(cc):
            for k, (look, x1, s, d0) in enumerate(((GIV, 230, 0.86, 0.6), ("rostam", 410, 0.9, 0.0))):
                u = clamp((lt - 0.3 - d0) / 3.4)
                x = mix(-160, x1, ease(u))
                Pn = {"mode": "walk" if 0 < u < 1 else "stand", "phase": lt * 3.8 + k, "stride": 18, "seed": k,
                      "head": 3 + 2 * math.sin(t * 0.7 + k), "wind": 0.4}
                if look == "rostam":
                    Pn.update({"hand": (mix(40, 70, bow), mix(-262, -390, bow)), "head": 2 + 12 * bow,
                               "lean": 7 * bow, "jaw": jaw(an, "ROSTAM", t, 6)})
                else:
                    Pn.update({"head": 4 + 10 * bow, "lean": 5 * bow})
                person(cc, x, 900, s, 1, Pn, t, look)
        K.council(an, c, t, "kh232", PK, extra, zoom, (560, 700), 0.45)
        vig(an, c, 160)

    def king():
        lt2 = lt - c1
        PK = {"hand": (110, -300), "rhand": (60, -280), "head": -10 + math.sin(t * 0.4), "lean": -2}
        K.kavus_close(an, c, t, lt2, c2 - c1 + 0.4, "kh232b", PK, 0.06, 0.0, 0.55)

    def whisper():
        lt3 = lt - c2
        lean = sstep(L[3][0] - 0.2, L[3][0] + 0.4, lt)
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 8 + 4 * lean, "lean": 6 * lean, "jaw": jaw(an, "GIV", t, 6),
              "wind": 0.4}
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.5), "wind": 0.4}
        K.hall_people(an, c, t, lt3, dur - c2, "kh232c", [(300, 1.3, 1, PG, GIV, ""), (650, 1.4, 1, PR, "rostam", "")],
                      0.05, focus=(480, 680), mood=0.55, gy=1390)

    cuts(c, lt, [(0.0, wide), (c1, king), (c2, whisper)], 0.4)


# ================================================================== S03 the king's fury
def p23_s03(an, c, t):
    """Kavus, red with anger: 'Giv! What did I tell you? Not to stay in Zabol... not even one night!' -- Giv, head down:
    'My king, I...' -- 'And who is this Rostam... to scorn the command of his king?' -- (Rostam's face darkens) 'He has
    broken his oath to me!'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def shout(lt_, d_, k0):
        point = sstep(L[k0][0], L[k0][0] + 0.5, lt)
        PK = {"hand": (mix(110, 190, point), mix(-300, -390, point)), "hand_kind": "open", "rhand": (60, -280),
              "head": 2 - 3 * point + math.sin(t * 0.7), "jaw": jaw(an, "KAVUS", t, 9), "lean": 5 * point}
        K.kavus_close(an, c, t, lt_, d_, "kh233" + str(k0), PK, 0.06, 0.0, 0.8, lambda cam: embers(an, c, t, "emb", 0.8))

    def giv():
        lt2 = lt - c1
        cringe = sstep(L[2][0] - 0.2, L[2][0] + 0.5, lt)
        PG = {"hand": (mix(40, 130, cringe), mix(-262, -360, cringe)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 10 + 6 * cringe, "jaw": jaw(an, "GIV", t, 8), "lean": 4 + 4 * cringe, "wind": 0.4}
        K.hall_people(an, c, t, lt2, c2 - c1 + 0.4, "kh233g", [(420, 1.45, 1, PG, GIV, "")], 0.05, focus=(440, 660),
                      mood=0.8, gy=1380)

    def rostam():
        lt4 = lt - c3
        dark = sstep(L[4][0], L[4][1] + 0.5, lt)
        PR = {"hand": (40, -262), "hand_kind": "fist", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": 4 + 6 * dark + math.sin(t * 0.5), "lean": -2 * dark, "wind": 0.4}
        rostam_close(an, c, t, lt4, dur - c3, "kh233r", PR, 0.8, 420, 1.5, 1430, 1, 0.08)

    cuts(c, lt, [(0.0, lambda: shout(lt, c1 + 0.4, 0)), (c1, giv), (c2, lambda: shout(lt - c2, c3 - c2 + 0.4, 3)),
                 (c3, rostam)], 0.35)


# ================================================================== S04 the order
def rise_shot(an, c, t, lt, dur, key, up, PK, mood, zk=0.05, focus=(620, 760), gy=1250, tx=960):
    """Kavus rising from his throne, wide: seated (up 0) -> standing in front of it (up 1), a dissolve between."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))

    def frame(standing):
        cam = Cam(c, focus, zoom)
        K.kavus_hall(an, c, t, cam, key, gy, mood, True, 1060)
        with cam(1.0):
            S.glow(c, tx - 100, gy - 420, 700, (255, 110, 60), 90 * mood * flick(t, 1.0))
        embers(an, c, t, "emb", mood)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                if standing:
                    throne(cc, tx, gy, 1.25, -1)
                    person(cc, tx - 300, gy, 1.3, -1, PK, t, "kavus")
                else:
                    sit_throne(cc, tx, gy, 1.25, -1, {"hand": (110, -300), "hand_kind": "fist", "rhand": (60, -280),
                                                     "head": 4 + math.sin(t * 0.7), "lean": 6}, t, "kavus")
        an.figures(c, figs, rim(mood), (0, 150, 1080, 1400), alpha=170)
        vig(an, c, 165)

    if up <= 0.0:
        frame(False)
    elif up >= 1.0:
        frame(True)
    else:
        frame(False)
        c.saveLayerAlpha(None, int(255 * ease(up)))
        frame(True)
        c.restore()


def p23_s04(an, c, t):
    """'Then the king rose from his throne, blazing like fire in dry reeds.' -- standing, he points: 'Tus! Take them
    both away... and hang them alive! And never speak his name to me again!' -- Giv steps forward: 'My king... this is
    Rostam!' -- 'The whole court froze.' (the hall wide, everyone still)"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def rise():
        up = sstep(1.6, 2.4, lt)
        mood = 0.75 + 0.25 * sstep(1.0, 3.5, lt)
        PK = {"hand": (mix(60, 130, sstep(2.4, 3.2, lt)), mix(-262, -300, sstep(2.4, 3.2, lt))), "hand_kind": "fist",
              "rhand": (-20, -270), "rhand_kind": "fist", "head": 4 + math.sin(t * 0.6), "lean": 4,
              "mode": "stand", "wind": 0.6}
        rise_shot(an, c, t, lt, c1 + 0.4, "kh234", up, PK, mood)

    def order():
        lt2 = lt - c1
        point = sstep(L[1][0], L[1][0] + 0.5, lt)
        slam = sstep(L[2][0] + 0.1, L[2][0] + 0.5, lt) * (1 - sstep(L[2][0] + 1.8, L[2][0] + 2.3, lt))
        away = sstep(L[2][0] + 1.8, L[2][0] + 2.4, lt)
        PK = {"hand": (mix(mix(60, 200, point), 140, slam) - 120 * away, mix(mix(-262, -420, point), -300, slam) - 60 * away),
              "hand_kind": "open" if slam < 0.5 else "fist", "rhand": (-20, -270), "rhand_kind": "fist",
              "head": 2 - 4 * point + 4 * slam - 8 * away + math.sin(t * 0.7), "jaw": jaw(an, "KAVUS", t, 9),
              "lean": 6 * point - 3 * away, "wind": 0.7}
        grow = sstep(L[1][0], L[2][1], lt)
        kavus_stand(an, c, t, lt2, c2 - c1 + 0.4, "kh234b", PK, 1.0, 720, 1.6, 1420, 0.06,
                    wall=lambda cam: kavus_wall(c, cam, grow, t, 600, 1420, 1.4, 0.7))

    def giv():
        lt3 = lt - c2
        step = sstep(L[3][0] - 0.2, L[3][0] + 0.5, lt)
        PG = {"mode": "walk" if 0.05 < step < 0.95 else "stand", "phase": lt * 3.0, "stride": 14,
              "hand": (mix(40, 150, step), mix(-262, -400, step)), "hand_kind": "open",
              "rhand": (mix(-20, 70, step), mix(-262, -380, step)), "rhand_kind": "open",
              "head": 4 - 4 * step + math.sin(t * 0.8), "jaw": jaw(an, "GIV", t, 9), "lean": 5 * step, "wind": 0.5}
        K.hall_people(an, c, t, lt3, c3 - c2 + 0.4, "kh234c", [(mix(340, 420, step), 1.45, 1, PG, GIV, "")], 0.05,
                      focus=(440, 660), mood=0.95, gy=1380)

    def frozen():
        lt4 = lt - c3
        nobles = [(40, 0.8, 1, {"rhand_kind": "spear", "rhand": (-10, -300), "head": 6, "seed": 1.0}, TUS),
                  (150, 0.82, 1, {"hand": (40, -262), "head": 8, "seed": 2.0}, GUDARZ)]
        PR = {"hand": (40, -262), "hand_kind": "fist", "rhand": (-30, -262), "head": 2, "wind": 0.3}
        PG = {"hand": (130, -380), "hand_kind": "open", "rhand": (-20, -262), "head": 6, "lean": 4, "wind": 0.3}
        PK = {"hand": (170, -400), "hand_kind": "open", "rhand": (-20, -270), "head": -2, "wind": 0.3}
        hall_wide(an, c, t, lt4, dur - c3, "kh234d", 0.95, nobles, PR, PG, PK, 0.06, kx=790, throne_x=980)

    cuts(c, lt, [(0.0, rise), (c1, order), (c2, giv), (c3, frozen)], 0.4)


# ================================================================== S05 Tus; Rostam's answer
def p23_s05(an, c, t):
    """'Tus stepped forward and took Rostam by the hand, to lead him out.' -- 'Let go of me, Tus.' -- to the king:
    'Why so much fire, Kavus? Each of your deeds is worse than the last!' -- (Kavus, stunned) 'You are not fit to be a
    king!' -- 'You want to hang someone? Go and hang Sohrab... if you can!' -- 'Then he struck Tus's hand away... and
    Tus fell to the floor.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(6)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[5][0] - 0.3
    gy = 900

    def two(lt_, d_, strike=0.0, fall=0.0):
        zoom = 1.0 + 0.05 * ease(lt_ / max(d_, 0.1))
        focus = (540, 640)
        cam = Cam(c, focus, zoom)
        K.kavus_hall(an, c, t, cam, "kh235", gy, 0.85, banner=False)
        with cam(1.0):
            S.glow(c, 660, gy - 50, 520, (255, 160, 100), 120)
        embers(an, c, t, "emb", 0.5)
        walk = clamp((lt - 0.4) / 2.6)
        tx = mix(1200, 480, ease(walk))
        grip = sstep(2.8, 3.4, lt) * (1 - strike)
        turn = sstep(L[1][0] - 0.2, L[1][0] + 0.3, lt)
        PR = {"hand": (mix(mix(40, 110, grip), 60, strike), mix(mix(-262, -330, grip), -600, strike)),
              "hand_kind": "fist" if strike > 0.3 else "open", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": 6 * turn - 6 * strike + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6), "lean": -3 * strike,
              "wind": 0.5}
        PT = {"mode": "walk" if 0 < walk < 1 else "stand", "phase": lt * 3.6, "stride": 15,
              "hand": (mix(40, 150, grip), mix(-262, -340, grip)), "hand_kind": "open", "rhand_kind": "spear",
              "rhand": (-10, -300), "head": 4 + math.sin(t * 0.6), "lean": 3 * grip, "seed": 3.0}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 260, gy, 0.86, 1, PR, t, "rostam")
                if fall > 0:
                    fall_tus(cc, tx, gy, 0.84, fall, t, PT)
                else:
                    person(cc, tx, gy, 0.84, -1, PT, t, TUS)
        an.figures(c, figs, rim(0.85), (0, 150, 1080, 1400), alpha=170)
        vig(an, c, 165)

    def first():
        two(lt, c1 + 0.4)

    def retort(lt_, d_, k0):
        up = sstep(L[k0][0], L[k0][0] + 0.5, lt)
        PR = {"hand": (mix(40, 170, up), mix(-262, -400, up)), "hand_kind": "open", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": -2 + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7), "lean": 3 * up, "wind": 0.5}
        rostam_close(an, c, t, lt_, d_, "kh235r" + str(k0), PR, 0.9, 400, 1.5, 1430, 1, 0.06)

    def king():
        lt3 = lt - c2
        back = sstep(L[3][0], L[3][0] + 0.6, lt)
        PK = {"hand": (mix(150, 90, back), mix(-360, -300, back)), "hand_kind": "open", "rhand": (-20, -270),
              "head": -8 * back + math.sin(t * 0.6), "lean": -5 * back, "wind": 0.5}
        kavus_stand(an, c, t, lt3, c3 - c2 + 0.4, "kh235k", PK, 0.9, 720, 1.6, 1420, 0.04)

    def strike():
        lt5 = lt - c4
        s_ = sstep(L[5][0] + 1.2, L[5][0] + 1.5, lt)
        f_ = clamp((lt - (L[5][0] + 1.35)) / 1.1)
        two(lt5 + 4.0, dur - c4 + 4.0, s_, f_)

    cuts(c, lt, [(0.0, first), (c1, lambda: retort(lt - c1, c2 - c1 + 0.4, 2)), (c2, king),
                 (c3, lambda: retort(lt - c3, c4 - c3 + 0.4, 4)), (c4, strike)], 0.35)


# ================================================================== S06 "I am the crown-giver"
def p23_s06(an, c, t):
    """Rostam, over Tus on the floor: 'When I am angry, who is Kavus? And who is Tus, to lay a hand on me?' -- on the
    curtain: 'The earth is my servant. Rakhsh is my throne. My mace is my seal, and my helmet is my crown.' -- 'With my
    sword, I make the dark night bright.' -- (Kavus sinks back) 'I am no man's slave. I serve only God. My strength comes
    from God... not from any king.' -- his shadow rises on the wall: 'I am the lion-slayer... I am the crown-giver!'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(8)]
    c1 = L[2][0] - 0.3
    c2 = L[4][0] - 0.3
    c3 = L[5][0] - 0.3
    c4 = L[7][0] - 0.3

    def who():
        down = sstep(L[1][0], L[1][0] + 0.5, lt)
        PR = {"hand": (mix(120, 150, down), mix(-330, -300, down)), "hand_kind": "fist", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": -2 + 12 * down + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7), "lean": 2 * down, "wind": 0.5}
        rostam_close(an, c, t, lt, c1 + 0.4, "kh236", PR, 0.9, 400, 1.5, 1430, 1, 0.07)

    def story():
        N.curtain_story(an, c, t, lt - c1, c2 - c1 + 0.4, boast_story(an, t, lt, L), 0.05)
        S.lin(c, 860, H, [(0, (24, 10, 6, 0)), (0.2, (24, 10, 6, 170)), (1, (8, 3, 2, 235))], (0, 860, W, H))

    def sword():
        lt3 = lt - c2
        up = sstep(L[4][0], L[4][0] + 0.6, lt)
        PR = {"hand": (mix(40, 70, up), mix(-262, -580, up)), "hand_kind": "fist", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": -4 * up + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7), "lean": -2 * up, "wind": 0.6}
        rostam_close(an, c, t, lt3, c3 - c2 + 0.4, "kh236b", PR, 0.9, 420, 1.42, 1400, 1, 0.06)

    def king():
        lt4 = lt - c3
        sink = sstep(L[5][0], L[6][1], lt)
        PK = {"hand": (mix(110, 70, sink), mix(-300, -262, sink)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 2 + 10 * sink + math.sin(t * 0.5), "lean": 4 * sink, "wind": 0.4}
        kavus_stand(an, c, t, lt4, c4 - c3 + 0.4, "kh236k", PK, mix(0.95, 0.75, sink), 720, 1.6, 1420, 0.05)

    def crown():
        lt5 = lt - c4
        up = sstep(L[7][0] + 1.2, L[7][0] + 1.8, lt)
        rise = sstep(L[7][0], L[7][1] + 1.0, lt)
        PR = {"hand": (mix(120, 70, up), mix(-330, -600, up)), "hand_kind": "fist", "rhand": (-30, -262), "rhand_kind": "fist",
              "head": -4 - 4 * up + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 8), "lean": -3 * up, "wind": 0.9}
        rostam_close(an, c, t, lt5, dur - c4, "kh236c", PR, 0.95, 420, 1.55, 1450, 1, 0.1, 0.02,
                     wall=lambda cam: K.wall_shadow(c, cam, 0.75 * rise, t, up, 640, 1200, 1.25))

    cuts(c, lt, [(0.0, who), (c1, story), (c2, sword), (c3, king), (c4, crown)], 0.4)


# ================================================================== S07 he rides away
def p23_s07(an, c, t):
    """At the palace gate at sunset, Rakhsh waiting, Rostam turns back: 'When Sohrab comes, save yourselves if you can.
    You will not see me in Iran again.' -- 'He leapt onto Rakhsh, and rode away in fury.' (Rakhsh rears, then the
    gallop) -- 'Soon, only his dust was left on the road.' (a tiny rider in his dust, far down the road)"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(4)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3

    def gate():
        focus = (520, 700)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        sunset_gate(an, c, t, cam, "gt237", 1300, 800)
        walk = clamp((lt - 0.1) / 1.6)
        PR = {"mode": "walk" if 0 < walk < 1 else "stand", "phase": lt * 3.6, "stride": 16,
              "hand": (mix(40, 150, sstep(L[0][0] + 0.4, L[0][0] + 1.0, lt)), mix(-262, -380, sstep(L[0][0] + 0.4, L[0][0] + 1.0, lt))),
              "hand_kind": "open", "rhand": (-30, -262), "rhand_kind": "fist", "head": 2 + math.sin(t * 0.5),
              "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.8}

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 150, 1300, 0.95, 1, {"gait": "stand", "saddle": True, "neck": 10 + 6 * math.sin(t * 1.4),
                                              "head": 6 * math.sin(t * 1.1), "tail": 8 * math.sin(t * 1.3)}, t)
        an.figures(c, fr, RAKHSH, (0, 200, 1080, 1450), alpha=190)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(640, 560, ease(walk)), 1300, 1.2, 1, PR, t, "rostam")
        an.figures(c, figs, DUSK, (0, 200, 1080, 1450), alpha=170)
        vig(an, c, 155)

    def leap():
        lt2 = lt - c1
        u = lt2 - 1.3
        s_lt = 0.0 if u <= 0 else (u * u / 1.6 if u < 0.8 else u - 0.4)
        ride_bg(an, c, t, s_lt, "rb237", 620)
        rear = math.sin(clamp(lt2 / 1.3) * math.pi) * 34 if lt2 < 1.3 else 0.0
        rp = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10 + 20 * (rear > 1), "head": 2 + 2 * math.sin(t * 2),
              "lean": 10 if rear <= 1 else -6, "wind": 1.3}

        def fr(cc):
            if rear > 1:
                M.rider(cc, 560, 960, 0.72, -1, "rostam", t, rp, "rear", 0.0, rear=rear)
            else:
                M.rider(cc, 560, 960, 0.72, -1, "rostam", t, rp, "gallop", t * 2.3)
        an.figures(c, fr, RAKHSH, (0, 200, 1080, 1250), alpha=190)
        if rear <= 1:
            Q.trail(c, 560, 960, lt2, t, 0.9, 1, 4)
        vig(an, c, 150)

    def far():
        lt3 = lt - c2
        d3 = dur - c2
        focus = (540, 760)
        zoom = 1.0 + 0.04 * ease(lt3 / d3)
        g = clamp(lt3 / d3)
        x = -160 + 760 + 150 + 250 * g
        y = 1020 - 40 * g
        s = mix(0.24, 0.13, g)
        # drawn mirrored, so that he rides away to the LEFT as in the gallop before
        c.save()
        c.translate(W, 0)
        c.scale(-1, 1)
        cam = Cam(c, focus, zoom)
        K.capital(an, c, t, cam, "cp237", 990, 760, -160, 0.6)
        c.restore()

        def fr(cc):
            cc.save()
            cc.translate(W, 0)
            cc.scale(-1, 1)
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, x, y, s, 1, "rostam", t, {"hand": (120, -360), "lean": 10, "wind": 1.2}, "gallop", t * 2.3)
            cc.restore()
        an.figures(c, fr, RAKHSH, (0, 500, 1080, 1200), alpha=190)
        c.save()
        c.translate(W, 0)
        c.scale(-1, 1)
        with Cam(c, focus, zoom)(1.0):
            for k in range(4):
                S.dust(c, x - 60 - k * 90, y - 10 - k * 6, 60 + 30 * k, t, (240, 206, 160), 120 - 20 * k, k + 3)
        c.restore()
        vig(an, c, 140)

    cuts(c, lt, [(0.0, gate), (c1, leap), (c2, far)], 0.4)


# ================================================================== S08 + END the silent hall
def p23_s08(an, c, t):
    """'In the silent hall, the king sat alone on his throne.' -- 'The nobles looked at one another in fear.' -- 'Rostam
    is gone...' -- Giv: 'And Sohrab is coming.' -- old Gudarz: 'Without Rostam... who will stand against him now?' --
    (END) the king alone in the darkening hall."""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[4][1] + 0.9

    def alone(lt_, d_, mood, zk):
        zoom = 1.0 + zk * ease(lt_ / max(d_, 0.1))
        PK = {"hand": (100, -290), "rhand": (60, -280), "head": 14 + math.sin(t * 0.4), "lean": 6}
        K.council(an, c, t, "kh238", PK, lambda cc: None, zoom, (700, 700), mood)
        vig(an, c, 175)

    def nobles():
        lt2 = lt - c1
        look = sstep(L[1][0], L[1][0] + 1.2, lt)
        people = [(170, 1.18, 1, {"rhand_kind": "spear", "rhand": (-10, -300), "head": 4 - 4 * look, "seed": 1.0}, TUS, ""),
                  (520, 1.22, -1, {"hand": (40, -262), "head": 6 + 4 * look, "seed": 2.0}, GUDARZ, ""),
                  (850, 1.16, -1, {"hand": (40, -262), "head": 2 + 6 * look, "seed": 3.0, "rhand_kind": "spear",
                                   "rhand": (-10, -300)}, "warrior_ir", "")]
        K.hall_people(an, c, t, lt2, c2 - c1 + 0.4, "kh238b", people, 0.04, focus=(540, 660), mood=0.3)

    def two():
        lt3 = lt - c2
        PN = {"hand": (mix(40, 120, sstep(L[2][0], L[2][0] + 0.5, lt)), mix(-262, -360, sstep(L[2][0], L[2][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-20, -262), "head": 6 + math.sin(t * 0.7), "jaw": jaw(an, "NOBLE", t, 8), "seed": 4.0}
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 10 - 6 * sstep(L[3][0], L[3][0] + 0.4, lt) + math.sin(t * 0.6),
              "jaw": jaw(an, "GIV", t, 8), "wind": 0.4}
        K.hall_people(an, c, t, lt3, c3 - c2 + 0.4, "kh238c", [(300, 1.3, 1, PN, "noble", ""), (770, 1.36, -1, PG, GIV, "")],
                      0.05, focus=(540, 680), mood=0.3, gy=1380)

    def gudarz():
        lt4 = lt - c3
        PG = {"hand": (mix(40, 110, sstep(L[4][0], L[4][0] + 0.6, lt)), mix(-262, -330, sstep(L[4][0], L[4][0] + 0.6, lt))),
              "hand_kind": "open", "rhand": (-20, -270), "head": -2 + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8),
              "wind": 0.5}
        K.hall_people(an, c, t, lt4, c4 - c3 + 0.4, "kh238d", [(430, 1.45, 1, PG, GUDARZ, "")], 0.06, focus=(440, 660),
                      mood=0.3, gy=1380)

    cuts(c, lt, [(0.0, lambda: alone(lt, c1 + 0.4, 0.4, 0.06)), (c1, nobles), (c2, two), (c3, gudarz),
                 (c4, lambda: alone(lt - c4, dur - c4, 0.5, 0.1))], 0.45)


P23 = {"S01": p23_s01, "TITLE": p23_s01, "S02": p23_s02, "S03": p23_s03, "S04": p23_s04, "S05": p23_s05,
       "S06": p23_s06, "S07": p23_s07, "S08": p23_s08, "END": p23_s08}
SHIFT23 = {}

register(P23, SHIFT23)
