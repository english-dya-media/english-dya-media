"""Part 24 (Rostam Returns; row 12 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p23_scenes (and through it parts 15-22's helpers) and registers part 24's shots.
New here, to reuse: road() (the road to Zabol at sunset: low sun, far ridges, a pale road), on_road() (two riders face to
face on the road: Rostam on Rakhsh with his rose rim, another rider), rider_close() (a rider in close-up on the road),
feast_hall() (a night feast in Kavus's hall: the king on his throne with a cup, Rostam sitting before him, guests and a
harpist), drums() (drummers at their kettle drums before the capital at dawn), march() (the army of Iran marching out
past the capital, banners and dust; haze 0..1 darkens the sun), camp_night() (night on the plain: the Iranian tents in
front, the enemy's fires across the field, the White Fortress small on its hill under the moon).
Line timings come from p24/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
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
import p23_scenes as X
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK
from p05_scenes import register, MOON
from p07_scenes import LN, seated
from p11_scenes import sit_throne, drummer, drum_rings, draw_band
from p13_scenes import cuts
from p20_scenes import ride_bg

GIV, GUDARZ, TUS = K.GIV, K.GUDARZ, K.TUS
HALL, DUSK, RAKHSH = K.HALL, K.DUSK, Z.RAKHSH
LAMP = Z.LAMP
P = "p24"
RGY = 1000                 # the road's ground line in the face-to-face shots (hooves under the subtitles)


# ------------------------------------------------------------------ sets
def road(an, c, t, cam, key, gy=RGY):
    """The road to Zabol at sunset: the low sun, clouds, far ridges, the plain and a pale road running left."""
    S.lin(c, 0, gy, [(0, (40, 22, 62)), (0.4, (150, 62, 84)), (0.75, (246, 140, 92)), (1, (255, 198, 132))])
    with cam(0.15):
        S.sun(c, 820, gy - 130, 80, (255, 232, 180), (255, 140, 84), 600, 160)
        get(an, key + "cl", lambda: S.Clouds([(gy - 660, 12), (gy - 580, 9), (gy - 490, 14)], 241, 300, 640)).draw(c, t, (120, 50, 80), 160)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 150, 60, 242, 8, 4, 0.4), S.make_ridge(-600, 1700, gy - 80, 26, 243)))
    with cam(0.3):
        S.ridge(c, rg[0], (130, 66, 90))
    with cam(0.5):
        S.ridge(c, rg[1], (96, 44, 64))
    with cam(1.0):
        ground(c, gy, (126, 64, 50), (30, 12, 14))
        c.drawPath(spath([(-300, gy + 30), (300, gy + 6), (900, gy - 4), (1400, gy + 4), (1400, gy + 40), (900, gy + 30),
                          (300, gy + 50), (-300, gy + 90)]), paint(C(214, 140, 104, 120)))


def on_road(an, c, t, lt, dur, key, rpR, rpG, zk=0.05, zoom0=0.0, focus=(540, 700), rx=240, gx=850, rs=0.78, gs=0.74,
            gait_r=None, gait_g=None):
    """Rostam on Rakhsh (left, facing right) and Gudarz on his horse (right, facing left) on the road at sunset."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    road(an, c, t, cam, key)

    def fg(cc):
        with Cam(cc, focus, zoom)(1.0):
            hp = gait_g or {"gait": "stand", "neck": 8 + 5 * math.sin(t * 1.7), "head": 4 * math.sin(t * 1.2)}
            horse(cc, gx, RGY, gs, -1, dict(hp, saddle=True, rider=GUDARZ, rider_pose=rpG), t)
    an.figures(c, fg, DUSK, (0, 100, 1080, 1300))

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            hp = gait_r or {"gait": "stand", "neck": 10 + 6 * math.sin(t * 1.4), "head": 5 * math.sin(t * 1.1),
                            "tail": 8 * math.sin(t * 1.3)}
            horse(cc, rx, RGY, rs, 1, dict(hp, saddle=True, rider="rostam", rider_pose=rpR), t)
    an.figures(c, fr, RAKHSH, (0, 100, 1080, 1300), alpha=190)
    vig(an, c, 150)
    return cam


def rider_close(an, c, t, lt, dur, key, look, rp, face, rimc, x=None, zk=0.06, focus=(540, 620), s=1.2, y=1420,
                stand=None):
    """A rider on the road at sunset in close-up (hooves below the subtitles)."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    road(an, c, t, cam, key, 1080)
    if x is None:
        x = 380 if face == 1 else 700
    hp = stand or {"gait": "stand", "neck": 8 + 5 * math.sin(t * 1.5), "head": 4 * math.sin(t * 1.2), "tail": 8 * math.sin(t * 1.3)}

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, x, y, s, face, dict(hp, saddle=True, rider=look, rider_pose=rp), t)
    an.figures(c, figs, rimc, (0, 0, 1080, 1500), alpha=180)
    vig(an, c, 155)


def night_arches(an, c, t, cam, key):
    """Kavus's hall at night: the walls darker, the three arches on the night sky (stars, the moon), the lamps lit."""
    S.lin(c, 0, H, [(0, (6, 6, 20, 90)), (0.5, (6, 6, 20, 70)), (1, (6, 6, 20, 40))])
    with cam(0.6):
        edge = skia.Paint(AntiAlias=True, Color=C(*INK))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(18)
        for k, x in enumerate((160, 540, 920)):
            arch = S.arch_path(x, 830, 230, 540)
            c.save()
            c.clipPath(arch, skia.ClipOp.kIntersect, True)
            S.lin(c, 290, 830, [(0, (6, 8, 28)), (0.6, (20, 26, 64)), (1, (50, 46, 88))], (x - 130, 280, x + 130, 840))
            get(an, key + "st", lambda: S.Stars(120, 830, 251)).draw(c, t, 0.9, 830)
            if k == 1:
                S.moon(c, x + 40, 470, 34)
            c.restore()
            c.drawPath(arch, edge)
            S.hanging_lamp(c, x, 330, 0.9, t, 150, k * 1.3)
            S.glow(c, x, 360, 260, (255, 170, 90), 90 * (0.9 + 0.1 * math.sin(t * 7 + k)))


def feast_hall(an, c, t, lt, dur, key, PK, PR, zk=0.05, focus=(560, 700)):
    """A night feast in Kavus's hall: guests with cups behind, a harpist at the left, Rostam sitting before the king,
    the king on his throne with his cup."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.kavus_hall(an, c, t, cam, key, 900, 0.12, True, 1050)
    night_arches(an, c, t, cam, key)

    def figs(cc):
        with Cam(cc, focus, zoom)(0.8):
            for k in range(6):
                xx = 120 + k * 140
                seated(cc, xx, 800, 0.4, 1 if k < 3 else -1, {"hand": (80, -300 - 30 * math.sin(t * 0.9 + k)),
                                                               "hand_kind": "cup", "seed": k}, t, "noble")
        with Cam(cc, focus, zoom)(1.0):
            seated(cc, 90, 905, 0.7, 1, {"hand": (120 + 8 * math.sin(t * 6), -330 + 20 * math.sin(t * 3)), "hand_kind": "open",
                                         "rhand": (90, -250 + 10 * math.sin(t * 5))}, t, "musician")
            Z.harp(cc, 90, 905, 0.7)
            seated(cc, 500, 900, 0.95, 1, PR, t, "rostam")
            sit_throne(cc, 850, 900, 1.0, -1, PK, t, "kavus")
    an.figures(c, figs, LAMP, (0, 300, 1080, 1100), alpha=165)
    vig(an, c, 160)
    return cam


def drums(an, c, t, lt, dur, key, beat, zk=0.05, focus=(540, 700)):
    """Drummers at their kettle drums before the capital at dawn."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.capital(an, c, t, cam, key, 900, 430, 120, 0.0)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            for k, (x, s, f) in enumerate(((150, 0.86, 1), (650, 0.8, -1), (930, 0.74, -1))):
                drummer(cc, x, 1010 - 30 * k, s, f, t + 0.3 * k, beat, k)
    an.figures(c, figs, (255, 206, 150), (0, 300, 1080, 1200))
    with cam(1.0):
        for k, (x, y) in enumerate(((150 + 0.95 * 110, 1010 - 0.95 * 80), (650 - 0.88 * 110, 980 - 0.88 * 80))):
            drum_rings(c, x, y, t, beat, k * 0.3)
    vig(an, c, 150)


def march(an, c, t, lt, dur, key, haze=0.0, zk=0.04, focus=(540, 700), x0=900):
    """The army of Iran marching out past the capital (to the left), banners and dust; haze darkens the sun."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    K.capital(an, c, t, cam, key, 900, 430, 300, 0.0)
    band = get(an, "zb248", lambda: Z.zabol_band(False, 47, 1500, 300))
    with cam(0.85):
        for k in range(2):
            draw_band(c, band, x0 - 60 * lt + k * 700 - 700, 900 - 292 + 40 * k, (70, 52, 50), 1.0)
        for k in range(7):
            S.dust(c, (x0 + 200 - 60 * lt + k * 170) % 1500 - 200, 860 + 20 * (k % 2), 120 + 40 * haze, t, (240, 210, 170),
                   90 + 80 * haze, k)
    if haze > 0.01:
        S.lin(c, 0, 1000, [(0, (120, 90, 70, 150 * haze)), (0.7, (200, 150, 110, 170 * haze)), (1, (220, 170, 120, 120 * haze))],
              (0, 0, W, 1000))

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            bx = x0 - 60 * lt
            K.kaviani(cc, bx - 140, 1040, 0.55, t)
            M.rider(cc, bx, 1040, 0.5, -1, "kavus", t, {"hand": (110, -330), "rhand": (40, -320), "head": 2, "wind": 0.8},
                    "walk", t * 0.9)
            M.rider(cc, bx + 260, 1050, 0.48, -1, TUS, t, {"hand_kind": "spear", "hand": (110, -330), "head": 2, "wind": 0.8},
                    "walk", t * 0.9 + 0.5)
    an.figures(c, figs, (255, 210, 160), (0, 300, 1080, 1250))

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            M.rider(cc, x0 - 60 * lt - 300, 1060, 0.52, -1, "rostam", t, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10,
                                                                         "head": 2, "wind": 0.8}, "walk", t * 0.9 + 0.2)
    an.figures(c, fr, RAKHSH, (0, 300, 1080, 1250), alpha=190)
    vig(an, c, 145)


def camp_night(an, c, t, cam, key, gy=1000, horizon=780, par=960):
    """Night on the plain: the enemy's camp and fires across the field, the White Fortress small on its hill under
    the moon, a dark rise in front."""
    S.lin(c, 0, horizon + 40, [(0, (6, 8, 26)), (0.5, (22, 28, 66)), (0.9, (58, 54, 96)), (1, (84, 70, 110))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(160, horizon - 200, 247)).draw(c, t, 0.9, horizon - 200)
        S.moon(c, 860, 420, 50)
    rg = get(an, key + "rg", lambda: S.make_ridge(-600, 1700, horizon - 20, 50, 248, 8, 4, 0.4))
    with cam(0.2):
        S.ridge(c, rg, (34, 32, 62))
        img, _ = get(an, key + "fort", lambda: S.city(800, 560, 540, 174, (180, 178, 190), True, 400))
        c.drawPath(spath([(-200, horizon + 60, 0), (40, horizon - 10), (180, horizon - 70), (330, horizon - 80), (430, horizon - 20),
                          (560, horizon + 60, 0)]), paint(C(24, 22, 44)))
        c.save()
        c.translate(120, horizon - 80 - 0.26 * 540)
        c.scale(0.26, 0.26)
        c.drawImage(img, 0, 0)
        c.restore()
    with cam(0.3):
        S.lin(c, horizon + 6, par + 200, [(0, (60, 44, 70)), (1, (16, 12, 24))], (-600, horizon + 6, 1700, par + 200))
        cimg, fl = get(an, (key, "camp"), lambda: N.camp_img(249, horizon, par))
        c.drawImage(cimg, -300, 0)
        for k, (x, y, s, ph) in enumerate(fl):
            S.glow(c, x, y - 6, 260 * s, (255, 150, 70), 160 + 40 * math.sin(t * 6 + ph))
            S.flame(c, x, y - 2, 0.25 * s, t, ph)
    with cam(1.0):
        c.drawPath(spath([(-300, 2400, 0), (-300, gy + 40), (300, gy + 10), (700, gy - 30), (1000, gy - 50), (1400, gy - 40),
                          (1400, 2400, 0)]), paint(C(10, 8, 16)))


# ================================================================== S01 + TITLE (hook)
def p24_s01(an, c, t):
    """Hook + title: on the road at sunset, Gudarz on his horse faces Rostam on Rakhsh: 'People will say that
    Rostam... was afraid of a young Turk.' -- 'Afraid?!'"""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    jolt = sstep(L[1][0] - 0.1, L[1][0] + 0.3, lt)
    rpG = {"hand": (mix(110, 160, sstep(L[0][0], L[0][0] + 0.6, lt)), -360), "hand_kind": "open", "rhand": (40, -320),
           "head": 4 + math.sin(t * 0.7), "jaw": jaw(an, "GUDARZ", t, 8), "wind": 0.7}
    rpR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (40, -320), "head": 6 - 12 * jolt + math.sin(t * 0.5),
           "jaw": jaw(an, "ROSTAM", t, 8), "lean": -4 * jolt, "wind": 0.8}
    on_road(an, c, t, lt, dur, "rd241", rpR, rpG, 0.1, 0.02)


# ================================================================== S02 fear at court
def p24_s02(an, c, t):
    """'When Rostam rode away, fear fell upon the court.' (the hall at dusk, the king slumped on his throne, the nobles
    talking low) -- a noble: 'A young Turk is coming... and our champion is gone!' -- Giv to old Gudarz: 'Gudarz, you are
    the oldest of us. The king will listen to you.' -- 'Then I will speak to him... before it is too late.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def wide():
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        PK = {"hand": (100, -290), "rhand": (60, -280), "head": 14 + math.sin(t * 0.4), "lean": 6}

        def extra(cc):
            for k, (x, look, f) in enumerate(((80, TUS, 1), (210, "noble", 1), (330, GUDARZ, -1), (470, GIV, -1))):
                Pn = {"head": 6 + 6 * math.sin(t * 0.8 + k * 1.7), "seed": k, "wind": 0.3}
                if look is TUS:
                    Pn.update(rhand_kind="spear", rhand=(-10, -300))
                person(cc, x, 900, 0.8, f, Pn, t, look)
        K.council(an, c, t, "kh242", PK, extra, zoom, (560, 700), 0.3)
        vig(an, c, 165)

    def noble():
        lt2 = lt - c1
        up = sstep(L[1][0], L[1][0] + 0.5, lt)
        PN = {"hand": (mix(40, 150, up), mix(-262, -400, up)), "hand_kind": "open", "rhand": (mix(-20, 60, up), mix(-262, -380, up)),
              "rhand_kind": "open", "head": 2 + math.sin(t * 0.8), "jaw": jaw(an, "NOBLE", t, 9), "lean": 3 * up, "seed": 4.0}
        K.hall_people(an, c, t, lt2, c2 - c1 + 0.4, "kh242b", [(430, 1.42, 1, PN, "noble", "")], 0.05, focus=(440, 660),
                      mood=0.3, gy=1380)

    def two():
        lt3 = lt - c2
        nod = sstep(L[3][0], L[3][0] + 0.6, lt)
        PV = {"hand": (mix(40, 140, sstep(L[2][0], L[2][0] + 0.5, lt)), mix(-262, -370, sstep(L[2][0], L[2][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-20, -262), "head": 4 + math.sin(t * 0.7), "jaw": jaw(an, "GIV", t, 8), "wind": 0.4}
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 4 + 10 * nod - 6 * sstep(L[3][0] + 1.0, L[3][0] + 1.6, lt),
              "jaw": jaw(an, "GUDARZ", t, 8), "wind": 0.4}
        K.hall_people(an, c, t, lt3, dur - c2, "kh242c", [(300, 1.32, 1, PV, GIV, ""), (760, 1.38, -1, PG, GUDARZ, "")],
                      0.05, focus=(540, 680), mood=0.3, gy=1390)

    cuts(c, lt, [(0.0, wide), (c1, noble), (c2, two)], 0.4)


# ================================================================== S03 Gudarz before the king
def p24_s03(an, c, t):
    """Gudarz before the throne: 'My king, what has Rostam done to deserve the gallows? You read Gazhdaham's letter.
    No one in Iran can stand against this boy.' -- close: 'Without Rostam, who will fight him?' -- Kavus, head down:
    'You are right, Gudarz. My anger was louder than my wisdom.' -- he sends him: 'Go after him. Speak to him kindly...
    and bring him back.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def two(lt_, d_, send=0.0, bow=0.0):
        zoom = 1.0 + 0.05 * ease(lt_ / max(d_, 0.1))
        focus = (560, 720)
        cam = Cam(c, focus, zoom)
        K.kavus_hall(an, c, t, cam, "kh243", 1180, 0.15, True, 1060)
        plead = sstep(L[0][0] + 0.3, L[0][0] + 0.9, lt) * (1 - bow)
        PG = {"hand": (mix(40, 150, plead), mix(-262, -390, plead)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 4 + 12 * bow + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 3 * plead + 8 * bow, "wind": 0.5}
        PK = {"hand": (mix(110, 200, send), mix(-300, -420, send)), "hand_kind": "open", "rhand": (60, -280),
              "head": 6 + math.sin(t * 0.5) - 4 * send, "jaw": jaw(an, "KAVUS", t, 8), "lean": 4 * send}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 250, 1180, 1.15, 1, PG, t, GUDARZ)
                sit_throne(cc, 820, 1180, 1.15, -1, PK, t, "kavus")
        an.figures(c, figs, HALL, (0, 150, 1080, 1400), alpha=170)
        vig(an, c, 165)

    def close():
        lt2 = lt - c1
        PG = {"hand": (mix(40, 130, sstep(L[2][0], L[2][0] + 0.5, lt)), mix(-262, -360, sstep(L[2][0], L[2][0] + 0.5, lt))),
              "hand_kind": "open", "rhand": (-20, -270), "head": 2 + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8),
              "lean": 3, "wind": 0.5}
        K.hall_people(an, c, t, lt2, c2 - c1 + 0.4, "kh243b", [(430, 1.45, 1, PG, GUDARZ, "")], 0.06, focus=(440, 660),
                      mood=0.15, gy=1380)

    def king():
        lt3 = lt - c2
        down = sstep(L[3][0], L[3][0] + 1.0, lt)
        PK = {"hand": (110, -300), "hand_kind": "open", "rhand": (60, -280), "head": 4 + 12 * down + math.sin(t * 0.5),
              "jaw": jaw(an, "KAVUS", t, 7), "lean": 3 * down}
        K.kavus_close(an, c, t, lt3, c3 - c2 + 0.4, "kh243c", PK, 0.07, 0.0, 0.15)

    def send():
        lt4 = lt - c3
        two(lt4, dur - c3, sstep(L[4][0] + 0.2, L[4][0] + 0.8, lt), sstep(L[4][1] - 0.4, L[4][1] + 0.4, lt))

    cuts(c, lt, [(0.0, lambda: two(lt, c1 + 0.4)), (c1, close), (c2, king), (c3, send)], 0.4)


# ================================================================== S04 the ride
def p24_s04(an, c, t):
    """'So Gudarz and the nobles rode after him like the wind.' (a gallop to the left at sunset) -- Gudarz: 'Faster!
    We must reach him before Zabol!' -- 'They caught up with him on the road to Zabol.' (far: Rostam alone on the road,
    the riders coming up behind him in their dust)"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(3)]
    c1 = L[2][0] - 0.3

    def ride():
        ride_bg(an, c, t, lt, "rb244", 640)
        shout = sstep(L[1][0], L[1][0] + 0.4, lt)
        rows = [(760, 1010, 0.5, "warrior_ir", 0.6), (980, 990, 0.44, "warrior_ir", 1.1)]

        def back(cc):
            for (x, y, s, look, ph) in rows:
                M.rider(cc, x + 30 * math.sin(lt * 0.8 + ph), y, s, -1, look, t, {"hand": (120, -360), "lean": 10, "wind": 1.2},
                        "gallop", t * 2.2 + ph)
        an.figures(c, back, (255, 170, 120), (0, 300, 1080, 1250))
        rp = {"hand": (mix(120, 170, shout), mix(-360, -470, shout)), "hand_kind": "open" if shout > 0.5 else "fist",
              "rhand": (40, -330), "head": 2 - 4 * shout, "jaw": jaw(an, "GUDARZ", t, 9), "lean": 12, "wind": 1.3}

        def front(cc):
            M.rider(cc, 420, 1060, 0.66, -1, GUDARZ, t, rp, "gallop", t * 2.3)
        an.figures(c, front, (255, 180, 120), (0, 300, 1080, 1250))
        Q.trail(c, 420, 1060, lt, t, 0.9, 1, 3)
        vig(an, c, 150)

    def far():
        lt2 = lt - c1
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        road(an, c, t, cam, "rd244")
        u = clamp(lt2 / (dur - c1))
        rx = 260 - 40 * u
        gxs = [mix(1150, 560, ease(u)) + 120 * k for k in range(3)]

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, rx, 1000, 0.3, -1, "rostam", t, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "head": 8},
                        "walk", t * 0.8)
        an.figures(c, fr, RAKHSH, (0, 400, 1080, 1200), alpha=190)

        def fg(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, x in enumerate(gxs):
                    M.rider(cc, x, 1000 - 6 * k, 0.28 - 0.02 * k, -1, GUDARZ if k == 0 else "warrior_ir", t,
                            {"hand": (120, -360), "lean": 10, "wind": 1.2}, "gallop", t * 2.2 + k * 0.4)
        an.figures(c, fg, DUSK, (0, 400, 1080, 1200))
        with cam(1.0):
            for k, x in enumerate(gxs):
                Q.trail(c, x, 1000, lt2, t, 0.8, 1, 5 + k)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, ride), (c1, far)], 0.45)


# ================================================================== S05 on the road
def p24_s05(an, c, t):
    """On the road, face to face: 'Rostam, wait! The king is sorry. You know him. Quick to anger... and quick to
    regret.' -- Rostam, close: 'I don't need Kavus. I bow to no one but God.' -- Gudarz, close: 'Then hear me, old friend.
    If you go now... People will say that Rostam... was afraid of a young Turk.' -- Rostam: 'Afraid?!' -- 'Very well. I
    will come back. Not for Kavus... for Iran.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(7)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[5][0] - 0.3

    def wide():
        stop = sstep(0.0, 1.2, lt)
        plead = sstep(L[1][0], L[1][0] + 0.6, lt)
        rpG = {"hand": (mix(110, 160, plead), mix(-340, -380, plead)), "hand_kind": "open", "rhand": (40, -320),
               "head": 4 + math.sin(t * 0.7), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 6 * (1 - stop), "wind": 0.7}
        rpR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (40, -320), "head": 8 + math.sin(t * 0.5),
               "wind": 0.7}
        gait_g = {"gait": "walk", "phase": t * 1.2} if stop < 0.9 else None
        on_road(an, c, t, lt, c1 + 0.4, "rd245", rpR, rpG, 0.05, 0.0, gx=mix(960, 850, stop), gait_g=gait_g)

    def rostam(lt_, d_, k0):
        jolt = sstep(L[5][0] - 0.1, L[5][0] + 0.3, lt) if k0 == 5 else 0.0
        calm = sstep(L[6][0], L[6][0] + 1.0, lt) if k0 == 5 else 0.0
        rp = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10 + 10 * jolt * (1 - calm), "rhand": (40, -320),
              "head": 4 - 12 * jolt + 10 * calm + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 8), "lean": -4 * jolt + 3 * calm,
              "wind": 0.8}
        rider_close(an, c, t, lt_, d_, "rd245r" + str(k0), "rostam", rp, 1, RAKHSH, 380, 0.06)

    def gudarz():
        lt3 = lt - c2
        lean = sstep(L[3][0], L[3][0] + 0.8, lt)
        rp = {"hand": (mix(110, 150, lean), mix(-340, -370, lean)), "hand_kind": "open", "rhand": (40, -320),
              "head": 4 + 4 * lean + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 6 * lean, "wind": 0.7}
        rider_close(an, c, t, lt3, c3 - c2 + 0.4, "rd245g", GUDARZ, rp, -1, DUSK, 700, 0.07)

    cuts(c, lt, [(0.0, wide), (c1, lambda: rostam(lt - c1, c2 - c1 + 0.4, 2)), (c2, gudarz),
                 (c3, lambda: rostam(lt - c3, dur - c3, 5))], 0.35)


# ================================================================== S06 the king's apology; the feast
def p24_s06(an, c, t):
    """'When Rostam came in, the king rose from his throne to meet him.' (the hall by day) -- Kavus, hands open:
    'Forgive me, Rostam. Anger is in my nature, as God made me. This young Turk filled my heart with fear... and I
    forgot myself.' -- Rostam bows his head: 'The world is yours, my king. I am here to serve Iran.' -- 'That night, the
    king held a feast for Rostam, and they spoke of the war.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def meet():
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        focus = (560, 700)
        cam = Cam(c, focus, zoom)
        K.kavus_hall(an, c, t, cam, "kh246", 900, 0.0, True, 1050)
        rw = clamp((lt - 0.2) / 3.2)
        up = sstep(1.4, 2.0, lt)
        kw = clamp((lt - 2.2) / 1.8)
        PR = {"mode": "walk" if 0 < rw < 1 else "stand", "phase": lt * 3.6, "stride": 16, "head": 4 + math.sin(t * 0.6), "wind": 0.4}
        PK = {"mode": "walk" if 0 < kw < 1 else "stand", "phase": lt * 3.4, "stride": 14, "hand": (mix(40, 150, kw), mix(-262, -380, kw)),
              "hand_kind": "open", "rhand": (mix(-30, 60, kw), mix(-262, -380, kw)), "rhand_kind": "open", "head": 2, "wind": 0.4}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(-160, 360, ease(rw)), 900, 0.9, 1, PR, t, "rostam")
                if up < 0.5:
                    sit_throne(cc, 850, 900, 1.0, -1, {"hand": (110, -300), "rhand": (60, -280), "head": -2}, t, "kavus")
                else:
                    X.throne(cc, 850, 900, 1.0, -1)
                    person(cc, mix(700, 600, ease(kw)), 900, 0.95, -1, PK, t, "kavus")
        an.figures(c, figs, HALL, (0, 150, 1080, 1150), alpha=165)
        vig(an, c, 160)

    def two():
        lt2 = lt - c1
        PK = {"hand": (150, -380), "hand_kind": "open", "rhand": (60, -380), "rhand_kind": "open",
              "head": 4 + 4 * sstep(L[2][0], L[2][0] + 1.0, lt) + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 8), "lean": 3,
              "wind": 0.4}
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 4 + math.sin(t * 0.5), "wind": 0.4}
        K.hall_people(an, c, t, lt2, c2 - c1 + 0.4, "kh246b", [(320, 1.3, 1, PR, "rostam", ""), (780, 1.32, -1, PK, "kavus", "")],
                      0.05, focus=(540, 680), mood=0.0, gy=1390)

    def bow():
        lt3 = lt - c2
        b = sstep(L[3][0], L[3][0] + 0.8, lt)
        PR = {"hand": (mix(40, 70, b), mix(-262, -390, b)), "hand_kind": "open", "rhand": (-30, -262), "head": 2 + 12 * b + math.sin(t * 0.5),
              "jaw": jaw(an, "ROSTAM", t, 6), "lean": 6 * b, "wind": 0.4}
        X.rostam_close(an, c, t, lt3, c3 - c2 + 0.4, "kh246c", PR, 0.0, 400, 1.5, 1430, 1, 0.06)

    def feast():
        lt4 = lt - c3
        drink = 0.5 + 0.5 * math.sin(lt4 * 1.3)
        PK = {"hand": (mix(110, 120, drink), mix(-330, -450, drink)), "hand_kind": "cup", "rhand": (60, -280), "head": 2 + math.sin(t * 0.6)}
        PR = {"hand": (110, -330), "hand_kind": "cup", "rhand": (-30, -262), "head": 2 + 3 * math.sin(t * 0.7),
              "jaw": 3 * max(0.0, math.sin(t * 5.0)) * sstep(L[4][0] + 1.0, L[4][0] + 2.0, lt)}
        feast_hall(an, c, t, lt4, dur - c3, "kh246d", PK, PR)

    cuts(c, lt, [(0.0, meet), (c1, two), (c2, bow), (c3, feast)], 0.4)


# ================================================================== S07 the march
def p24_s07(an, c, t):
    """Kavus on his throne: 'Tus! Giv! Sound the drums. We march to war!' -- 'At dawn, the war drums thundered...'
    (drummers before the capital) -- '...and the great army of Iran marched toward the White Fortress.' -- 'So many
    riders... that their dust darkened the sun.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def order():
        up = sstep(L[0][0] + 0.2, L[0][0] + 0.8, lt)
        PK = {"hand": (mix(110, 150, up), mix(-300, -560, up)), "hand_kind": "fist" if up > 0.5 else "open", "rhand": (60, -280),
              "head": 2 - 6 * up + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 9), "lean": -2 * up}
        K.kavus_close(an, c, t, lt, c1 + 0.4, "kh247", PK, 0.06, 0.0, 0.0)

    def drum():
        lt2 = lt - c1
        drums(an, c, t, lt2, c2 - c1 + 0.4, "cp247", sstep(L[1][0] - 0.2, L[1][0] + 0.3, lt))

    def army():
        lt3 = lt - c2
        march(an, c, t, lt3, dur - c2, "cp247b", sstep(L[3][0], L[3][1] + 0.5, lt))

    cuts(c, lt, [(0.0, order), (c1, drum), (c2, army)], 0.4)


# ================================================================== S08 + END the enemy's fires
def p24_s08(an, c, t):
    """'That night, they camped on the plain. Across the field burned the enemy's fires.' (wide: the Iranian tents in
    front, the enemy's fires and the White Fortress far across the plain) -- Rostam alone on the rise, looking at the
    fires: 'Somewhere in that camp is the young Turk...' -- 'Tonight, I will go alone, dressed as a Turk... and see him
    with my own eyes.'"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(3)]
    c1 = L[1][0] - 0.3

    def wide():
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        camp_night(an, c, t, cam, "cn248")

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for (x, s) in ((640, 0.95), (900, 1.2), (1120, 0.9)):
                    S.tent(cc, x, 1000 - 30 * (x - 640) / 480, s, t + x, INK)
                person(cc, 470, 1012, 0.42, -1, {"hand": (40, -262), "rhand_kind": "spear", "rhand": (-10, -300), "head": 2}, t, "guard")
        an.figures(c, figs, MOON, (0, 400, 1080, 1250), alpha=150)
        with cam(1.0):
            S.glow(c, 760, 990, 200, (255, 150, 70), 140 + 30 * math.sin(t * 6))
            S.flame(c, 760, 996, 0.3, t, 1.0)
        vig(an, c, 160)

    def rostam():
        lt2 = lt - c1
        focus = (560, 660)
        zoom = 1.0 + 0.1 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        camp_night(an, c, t, cam, "cn248b", 1080, 760, 940)
        resolve = sstep(L[2][0] + 0.2, L[2][0] + 1.0, lt)
        P_ = {"hand": (mix(40, 120, resolve), mix(-262, -330, resolve)), "hand_kind": "fist", "rhand": (-30, -262),
              "head": 4 - 4 * resolve + math.sin(t * 0.4), "jaw": jaw(an, "ROSTAM", t, 6), "wind": 0.7}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 780, 1440, 1.42, -1, P_, t, "rostam")
        an.figures(c, figs, MOON, (0, 100, 1080, 1500), alpha=160)
        vig(an, c, 165)

    cuts(c, lt, [(0.0, wide), (c1, rostam)], 0.5)


P24 = {"S01": p24_s01, "TITLE": p24_s01, "S02": p24_s02, "S03": p24_s03, "S04": p24_s04, "S05": p24_s05,
       "S06": p24_s06, "S07": p24_s07, "S08": p24_s08, "END": p24_s08}
SHIFT24 = {}

register(P24, SHIFT24)
