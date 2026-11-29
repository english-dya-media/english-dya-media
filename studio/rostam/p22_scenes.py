"""Part 22 (Rostam in Zabol; row 11 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p21_scenes (and through it parts 15-20's helpers) and registers part 22's shots.
New here, to reuse: zabol_hall() (Rostam's hall in Zabol: lamplit walls, a great arch open on the sky -- day 0 = night,
1 = morning --, latticed side windows, hanging lamps), rostam_seat() (Rostam on his seat in the hall, close or medium,
an open letter in his hands), musicians() (a harpist and a lute player sitting on the floor), feast() (the hall with the
feast: guests with cups, the musicians, Rostam and Giv on cushions), zabol_band() (the army of Zabol, Iranian riders and
foot soldiers with spears and banners, drawn once into an image), zabol_morning() (Zabol on its hill in the morning, the
road west), horn() (a long trumpet at a person's mouth), RAKHSH (Rakhsh's rose rim).
Line timings come from p22/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import numpy as np
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, spath, ppath, paint, fillp, taper, W, H
from puppets import person, horse, LOOKS
import sets as S
import p15_scenes as M
import p17_scenes as Q
import p21_scenes as K
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, Scroller
from p05_scenes import register, shadow_layer, ghost_layer, MOON
from p07_scenes import LN, seated, lamp_row, dawn_window, DAWN
from p09_scenes import flick, WARM
from p11_scenes import COLT, sit_throne, draw_band
from p13_scenes import cuts

GIV, HALL, RAGE, DUSK = K.GIV, K.HALL, K.RAGE, K.DUSK
RAKHSH = (255, 124, 146)                       # Rakhsh's rose rim
LAMP = (255, 180, 104)                         # lamplight rim in Rostam's hall
YS = "young_sohrab"


# ------------------------------------------------------------------ sets
def zabol_hall(an, c, t, cam, key, gy=900, day=0.0, lamps=1.0, wx=540):
    """Rostam's hall in Zabol: lamplit walls, a great pointed arch open on the sky (day 0 = night with the moon,
    1 = morning with the sun) over the far hills, latticed side windows, pillars, hanging lamps (lamps 0..1 lit)."""
    with cam(0.6):
        S.lin(c, 0, H, [(0, mixc((40, 20, 14), (70, 44, 30), day)), (0.3, mixc((150, 84, 46), (190, 140, 92), day)),
                        (0.52, mixc((112, 58, 32), (150, 100, 64), day)), (0.72, (58, 28, 16)), (1, (8, 4, 4))])
        arch = S.arch_path(wx, gy - 40, 400, 700)
        c.save()
        c.clipPath(arch, skia.ClipOp.kIntersect, True)
        night = [(8, 10, 34), (26, 30, 70), (66, 56, 94)]
        morn = [(92, 134, 196), (214, 200, 192), (255, 222, 172)]
        cols = [mixc(a, b, day) for a, b in zip(night, morn)]
        S.lin(c, gy - 740, gy - 40, [(0, cols[0]), (0.6, cols[1]), (1, cols[2])], (wx - 210, gy - 750, wx + 210, gy - 30))
        get(an, key + "st", lambda: S.Stars(70, 900, 232)).draw(c, t, clamp(1 - 1.6 * day), 900)
        if day < 0.6:
            c.saveLayerAlpha(None, int(255 * clamp(1 - day / 0.6)))
            S.moon(c, wx + 90, gy - 520, 34)
            c.restore()
        if day > 0.3:
            S.sun(c, wx - 60, gy - mix(160, 330, day), 44, (255, 246, 214), (255, 196, 130), 380, 150 * sstep(0.3, 1.0, day))
        rg = get(an, key + "rg", lambda: (S.make_ridge(wx - 300, wx + 300, gy - 180, 40, 233, 8, 4, 0.3),
                                          S.make_ridge(wx - 300, wx + 300, gy - 120, 20, 234)))
        S.ridge(c, rg[0], mixc((34, 30, 60), (150, 120, 130), day))
        S.ridge(c, rg[1], mixc((20, 16, 34), (110, 80, 80), day))
        c.restore()
        edge = skia.Paint(AntiAlias=True, Color=C(*INK))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(22)
        c.drawPath(arch, edge)
        lat = get(an, "zh_lat", lambda: S.lattice(220, 420, 60, 7))
        for x in (wx - 410, wx + 410):
            win = S.arch_path(x, gy - 140, 200, 420)
            c.save()
            c.clipPath(win, skia.ClipOp.kIntersect, True)
            S.lin(c, gy - 560, gy - 140, [(0, (120, 50, 22)), (0.5, (250, 170, 80)), (1, (150, 70, 30))], (x - 110, gy - 560, x + 110, gy - 140))
            c.drawImage(lat, x - 110, gy - 560)
            c.restore()
            c.drawPath(win, edge)
        pt = paint(C(*INK))
        for x in (wx - 600, wx - 250, wx + 250, wx + 600):
            c.drawRect(skia.Rect.MakeLTRB(x - 36, 150, x + 36, gy + 20), pt)
            c.drawRect(skia.Rect.MakeLTRB(x - 50, 130, x + 50, 160), pt)
        c.drawRect(skia.Rect.MakeLTRB(-120, -200, 1200, 134), pt)
        for i in range(17):
            c.drawPath(spath([(i * 72 - 30, 134, 0), (i * 72 + 6, 170), (i * 72 + 42, 134, 0)]), pt)
        lamp_row(c, t, (wx - 240, wx + 240), 330, (lamps, lamps), 0.9, 170)
    with cam(1.0):
        ground(c, gy, mixc((92, 46, 26), (124, 80, 50), day), (10, 5, 4))
        c.drawRect(skia.Rect.MakeLTRB(-200, gy + 6, 1300, gy + 46), paint(C(130, 34, 28, 120)))


def rostam_seat(an, c, t, lt, dur, key, P, x=760, gy=1330, s=1.75, zk=0.06, zoom0=0.0, focus=(640, 640), day=0.0,
                letter=0.0, extra=None, rim=LAMP, look="rostam_robe", wx=700):
    """Rostam on his seat in his hall (facing left), the open letter in his hands when letter > 0; extra(cc) draws
    other people in the same figures call."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    zabol_hall(an, c, t, cam, key, gy, day, 1.0 - day, wx)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            if extra:
                extra(cc)
            tag("r:")
            sit_throne(cc, x, gy, s, -1, P, t, look)
            tag("")
    an.figures(c, figs, rim, (0, 100, 1080, 1500), alpha=170, anchors=letter > 0)
    if letter > 0:
        K.hand_scroll(c, "r:hand", "r:rhand", letter, s * zoom, 0.2)
    vig(an, c, 165)
    return cam


def standing(an, c, t, lt, dur, key, people, gy=1330, zk=0.06, zoom0=0.0, focus=(540, 660), day=0.0, rim=LAMP,
             anchors=False, after=None):
    """People standing in Rostam's hall: people = [(x, s, face, P, look, tagname), ...]; after(c) draws over them."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    zabol_hall(an, c, t, cam, key, gy, day, 1.0 - day)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            for (x, s, face, P, look, nm) in people:
                tag(nm)
                person(cc, x, gy, s, face, P, t, look)
            tag("")
    an.figures(c, figs, rim, (0, 100, 1080, 1500), alpha=170, anchors=anchors)
    if after:
        after(c)
    vig(an, c, 165)
    return cam


def harp(cc, x, y, s):
    """The harp of the musician sitting at (x, y) facing right (puppet pen; as in part 1's feast)."""
    cc.save()
    cc.translate(x + s * 150, y - s * 60)
    cc.scale(s, s)
    fillp(cc, spath([(0, 0, 0), (-10, -220), (10, -300, 0), (90, -280), (110, -250, 0), (20, -40), (12, 0, 0)]))
    anim.hole(cc, spath([(18, -60, 0), (8, -230, 0), (80, -250, 0)]))
    for k in range(6):
        fillp(cc, ppath([(14 + k * 4, -70 - k * 8), (16 + k * 4, -70 - k * 8), (20 + k * 12, -240 - k * 2),
                         (18 + k * 12, -240 - k * 2)]))
    cc.restore()


def lute(cc, x, y, s):
    """The lute of the musician sitting at (x, y) facing left."""
    cc.save()
    cc.translate(x - s * 90, y - s * 300)
    cc.scale(-s, s)
    cc.rotate(-30)
    fillp(cc, spath([(-40, 0), (-20, -40), (20, -44), (44, -10), (30, 30), (-20, 36)]))
    fillp(cc, ppath([(30, -30), (150, -100), (156, -90), (36, -20)]))
    fillp(cc, ppath([(146, -104), (172, -122), (176, -110), (154, -96)]))
    cc.restore()


def musicians(cc, t, xl, xr, y, s):
    """A harpist (left, facing right) and a lute player (right, facing left), sitting on the floor and playing."""
    seated(cc, xl, y, s, 1, {"hand": (120 + 8 * math.sin(t * 6), -330 + 20 * math.sin(t * 3)), "hand_kind": "open",
                             "rhand": (90, -250 + 10 * math.sin(t * 5))}, t, "musician")
    harp(cc, xl, y, s)
    seated(cc, xr, y, s, -1, {"hand": (110, -300 + 14 * math.sin(t * 9)), "hand_kind": "open", "rhand": (60, -330)}, t, "musician")
    lute(cc, xr, y, s)


def feast(an, c, t, lt, dur, key, PR, PG, day=0.0, zk=0.05, focus=(540, 700), letter=1.0, cups=1.0):
    """The feast in Rostam's hall: guests with cups in a row behind, the musicians at the sides, Rostam and Giv on
    cushions in the middle, a low table; the king's letter lies forgotten on the floor in front (letter 0..1)."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    gy = 900
    zabol_hall(an, c, t, cam, key, gy, day, 1.0 - day)

    def figs(cc):
        with Cam(cc, focus, zoom)(0.8):
            for k in range(6):
                xx = 170 + k * 150
                if 430 < xx < 650:
                    continue
                seated(cc, xx, 800, 0.4, 1 if k < 3 else -1, {"hand": (80, -300 - 30 * math.sin(t * 0.9 + k) * cups),
                                                               "hand_kind": "cup", "seed": k}, t, "noble")
        with Cam(cc, focus, zoom)(1.0):
            fillp(cc, ppath([(390, 900), (690, 900), (700, 868), (380, 868)]))
            seated(cc, 360, 870, 0.86, 1, PG, t, GIV)
            seated(cc, 700, 870, 0.95, -1, PR, t, "rostam_robe")
            musicians(cc, t, 90, 990, 905, 0.7)
    an.figures(c, figs, LAMP, (0, 300, 1080, 1100), alpha=165)
    if letter > 0.01:
        with cam(1.0):
            c.save()
            c.translate(560, 960)
            c.rotate(-8)
            c.drawRect(skia.Rect.MakeLTRB(-60, -14, 60, 14), paint(C(*K.PARCH, 230 * letter)))
            for sx in (-1, 1):
                c.drawRoundRect(skia.Rect.MakeLTRB(sx * 60 - 7, -17, sx * 60 + 7, 17), 6, 6, paint(C(150, 100, 60, 230 * letter)))
            c.restore()
    vig(an, c, 160)
    return cam


def zabol_band(raised=False, seed=31, w=1500, h=300):
    """The army of Zabol: rows of Iranian riders and foot soldiers with spears and banners, drawn once into an image
    (black silhouettes, tinted when drawn; p11's army_band with Iranian looks). They face LEFT (toward the capital)."""
    arr = np.zeros((h, w, 4), np.uint8)
    surf = skia.Surface(arr)
    c = surf.getCanvas()
    rnd = random.Random(seed)
    Pen.mode = "fill"
    for (gy, sc, sp) in [(h - 64, 0.15, 44), (h - 36, 0.19, 56), (h - 8, 0.24, 70)]:
        x = rnd.uniform(0, sp)
        while x < w + 40:
            tt = rnd.uniform(0, 9)
            look = rnd.choice(["warrior_ir", "guard", "warrior_ir", "rider"])
            if rnd.random() < 0.65:
                horse(c, x, gy, sc, -1, {"gait": "stand", "neck": rnd.uniform(-6, 12), "head": rnd.uniform(-4, 8),
                                         "saddle": True, "rider": look,
                                         "rider_pose": {"hand_kind": "spear", "head": -2, "hand": (110, -330)}}, tt)
            else:
                person(c, x, gy, sc * 1.1, -1, {"hand_kind": "spear", "seed": x, "hand": (100, -320)}, tt, look)
            if rnd.random() < 0.16:
                bx, top = x + rnd.uniform(-10, 10), gy - sc * rnd.uniform(900, 1000)
                c.drawRect(skia.Rect.MakeLTRB(bx - 1.6, top, bx + 1.6, gy - 10), paint(C(*INK)))
                fw = rnd.uniform(40, 60)
                c.drawPath(spath([(bx, top, 0), (bx - fw, top + 6), (bx - fw * 0.8, top + 18, 0), (bx - fw, top + 30),
                                  (bx, top + 26, 0)]), paint(C(*INK)))
            x += sp * rnd.uniform(0.75, 1.2)
    return skia.Image.fromarray(arr)


def zabol_morning(an, c, t, cam, key, gy=900):
    """Zabol on its hill in the morning: the sun up behind the city at the right, far hills, the road to the west."""
    S.lin(c, 0, gy, [(0, (60, 96, 156)), (0.5, (190, 176, 176)), (0.85, (250, 214, 160)), (1, (255, 226, 176))])
    with cam(0.15):
        S.sun(c, 900, gy - 330, 66, (255, 248, 222), (255, 214, 150), 560, 150)
        get(an, key + "cl", lambda: S.Clouds([(gy - 560, 12), (gy - 480, 9), (gy - 400, 14)], 235, 300, 640)).draw(c, t, (170, 150, 170), 140)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 120, 50, 236, 8, 4, 0.4), S.make_ridge(-600, 1700, gy - 60, 22, 237)))
    with cam(0.3):
        S.ridge(c, rg[0], (150, 140, 160))
    with cam(0.45):
        S.ridge(c, rg[1], (120, 104, 116))
    img, _ = get(an, "zf218city", lambda: S.city(900, 560, 520, 231, (34, 12, 24), True, 300))
    with cam(0.7):
        c.drawPath(spath([(300, gy + 300, 0), (420, gy - 40), (640, gy - 150), (900, gy - 176), (1300, gy - 180), (1300, gy + 300, 0)]),
                   paint(C(78, 60, 70)))
        tint = skia.Paint()
        tint.setColorFilter(skia.ColorFilters.Blend(C(70, 56, 72), skia.BlendMode.kSrcIn))
        c.save()
        c.translate(560, gy - 172 - 520)
        c.scale(0.86, 0.86)
        c.drawImage(img, 0, 0, skia.SamplingOptions(), tint)
        c.restore()
    with cam(1.0):
        ground(c, gy, (176, 140, 104), (60, 44, 34))
        c.drawPath(spath([(-300, gy + 40), (200, gy + 10), (520, gy - 10), (560, gy + 4), (220, gy + 40), (-300, gy + 80)]),
                   paint(C(226, 190, 150, 120)))


def horn(cc, x, y, s, face, up=0.0):
    """A long trumpet (karnay) at the mouth of a person standing at (x, y), scale s (puppet pen)."""
    mx, my = x + face * 46 * s, y - 478 * s
    ex, ey = x + face * 330 * s, y - mix(560, 760, up) * s
    fillp(cc, ppath([(mx, my - 4 * s), (ex, ey - 7 * s), (ex, ey + 7 * s), (mx, my + 4 * s)]))
    fillp(cc, spath([(ex - face * 10 * s, ey - 8 * s), (ex + face * 30 * s, ey - 26 * s, 0), (ex + face * 30 * s, ey + 26 * s, 0),
                     (ex - face * 10 * s, ey + 8 * s)]))


def child_vision(c, cam, a, t, x=650, y=1080, s=0.5):
    """What Rostam imagines: a little boy, pale and glowing, in the night sky of the window."""
    if a <= 0.01:
        return
    with cam(0.6):
        ghost_layer(c, (0, 0, W, H), 0.9 * a, (255, 232, 186), 2.4)
        person(c, x, y, s, -1, {"hand": (60, -330 + 20 * math.sin(t * 1.5)), "hand_kind": "open", "rhand": (-20, -262),
                                "head": -6, "wind": 0.5}, t, YS)
        c.restore()


def window_night(an, c, t, cam, key, x=600, yb=1300, w=620, h=1000):
    """Rostam's window at night: p07's dawn_window before dawn (moon, stars, far rooftops)."""
    dawn_window(an, c, t, cam, x, yb, w, h, 0.05, key, 0.0, 0.5, 0.0)


# ================================================================== S01 + TITLE (hook)
def p22_s01(an, c, t):
    """Hook + title: Rostam on his seat with the king's letter, laughing: 'A rider like the great Sam... from the
    Turks? Impossible!'"""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN("p22", "S01", k) for k in range(2)]
    laugh = sstep(L[1][0] - 0.1, L[1][0] + 0.3, lt) * (1 - 0.6 * sstep(L[1][1] + 1.5, L[1][1] + 3.5, lt))
    P = {"hand": (130, -340), "hand_kind": "fist", "rhand": (50, -336),
         "head": 6 - 16 * laugh + 3 * math.sin(t * 10) * laugh + math.sin(t * 0.6), "jaw": jaw(an, "ROSTAM", t, 7) + 6 * laugh,
         "lean": -5 * laugh}
    rostam_seat(an, c, t, lt, dur, "zh221", P, zk=0.08, letter=1.0)


# ================================================================== S02 the welcome; the laugh
def p22_s02(an, c, t):
    """'In his palace in Zabol, Rostam welcomed Giv.' (Rostam crosses the hall, arms open) -- 'Welcome, Giv! What news
    do you bring from the king?' -- 'Read it, Rostam. Iran is in danger.' -- (verse, sh9 bn28) Rostam reads on his
    seat and laughs: 'When Rostam heard it and read the letter, he laughed, amazed.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN("p22", "S02", k) for k in range(4)]
    c1 = L[1][0] - 0.35
    c2 = L[3][0] - 2.2

    def welcome():
        u = clamp((lt - 0.3) / 3.0)
        arms = sstep(2.4, 3.4, lt)
        g = clamp((lt - 0.2) / 2.6)
        people = [(mix(-120, 330, ease(g)), 1.12, 1, {"mode": "walk" if 0 < g < 1 else "stand", "phase": lt * 4.0, "stride": 18,
                                                      "hand": (40, -262), "head": 4, "wind": 0.6}, GIV, ""),
                  (mix(900, 700, ease(u)), 1.22, -1, {"mode": "walk" if 0 < u < 1 else "stand", "phase": lt * 3.6, "stride": 16,
                                                     "hand": (mix(40, 160, arms), mix(-262, -420, arms)), "hand_kind": "open",
                                                     "rhand": (mix(-30, 60, arms), mix(-262, -430, arms)), "rhand_kind": "open",
                                                     "head": 2 - 4 * arms}, "rostam_robe", "")]
        standing(an, c, t, lt, c1 + 0.4, "zh222", people, 1200, 0.04, focus=(540, 720))

    def talk():
        lt2 = lt - c1
        give = sstep(L[2][0] + 0.3, L[2][0] + 1.0, lt)
        take = sstep(L[2][1] - 0.3, L[2][1] + 0.4, lt)
        ask = sstep(L[1][0], L[1][0] + 0.5, lt) * (1 - sstep(L[1][1], L[1][1] + 0.5, lt))
        PG = {"hand": (mix(40, 170, give * (1 - take)), mix(-262, -380, give * (1 - take))), "hand_kind": "fist",
              "rhand": (-20, -270), "head": 4 + math.sin(t * 0.8), "jaw": jaw(an, "GIV", t, 8), "lean": 5 * give, "wind": 0.5}
        PR = {"hand": (mix(mix(40, 140, ask), 160, take), mix(mix(-262, -400, ask), -380, take)),
              "hand_kind": "open" if take < 0.5 else "fist", "rhand": (-30, -262), "head": 3 + math.sin(t * 0.5),
              "jaw": jaw(an, "ROSTAM", t, 6), "lean": 2 * take, "wind": 0.5}

        def after(cc):
            K.rolled(c, A("r:hand") if take > 0.5 else A("g:hand"), 1.25, -70, give)
        standing(an, c, t, lt2, c2 - c1 + 0.4, "zh222b",
                 [(330, 1.22, 1, PG, GIV, "g:"), (770, 1.32, -1, PR, "rostam_robe", "r:")], 1260, 0.05,
                 focus=(560, 700), anchors=True, after=after)

    def laugh():
        lt3 = lt - c2
        la = sstep(L[3][0] + 1.6, L[3][0] + 2.2, lt)
        P = {"hand": (130, -370), "hand_kind": "fist", "rhand": (50, -366),
             "head": 8 - 18 * la + 3 * math.sin(t * 10) * la + math.sin(t * 0.6), "jaw": 5 * la, "lean": -5 * la}
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 6 + math.sin(t * 0.7), "wind": 0.5}

        def extra(cc):
            person(cc, 250, 1290, 0.95, 1, PG, t, GIV)
        rostam_seat(an, c, t, lt3, dur - c2, "zh222c", P, 760, 1290, 1.0, 0.05, focus=(560, 760), letter=1.0, extra=extra)

    cuts(c, lt, [(0.0, welcome), (c1, talk), (c2, laugh)], 0.4)


# ================================================================== S03 a rider like Sam
def p22_s03(an, c, t):
    """(verse, sh9 bn29) 'A rider like the great Sam... has appeared in this world?' -- close, laughing: 'From the noble
    men of Iran, maybe. But from the Turks? Impossible!' -- Giv, grave: 'They say he is young, Rostam. Almost a boy.' --
    the laugh dies: 'A boy...'"""
    lt, dur = loc(an, "S03", t)
    L = [LN("p22", "S03", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.45

    def verse():
        P = {"hand": (130, -370), "hand_kind": "fist", "rhand": (50, -366), "head": 2 + math.sin(t * 0.6),
             "jaw": jaw(an, "ROSTAM", t, 6), "lean": -2}
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 6 + math.sin(t * 0.7), "wind": 0.5}

        def extra(cc):
            person(cc, 250, 1290, 0.95, 1, PG, t, GIV)
        rostam_seat(an, c, t, lt + 6.0, 12.0, "zh222c", P, 760, 1290, 1.0, 0.05, focus=(560, 760), letter=1.0, extra=extra)

    def close():
        lt2 = lt - c1
        la = sstep(L[2][0] - 0.1, L[2][0] + 0.3, lt) * (1 - sstep(L[2][1] + 0.4, L[2][1] + 1.0, lt))
        P = {"hand": (mix(130, 170, la), mix(-340, -300, la)), "hand_kind": "open" if la > 0.4 else "fist",
             "rhand": (50, -336), "head": 4 - 16 * la + 3 * math.sin(t * 10) * la + math.sin(t * 0.6),
             "jaw": jaw(an, "ROSTAM", t, 7) + 5 * la, "lean": -5 * la}
        rostam_seat(an, c, t, lt2, c2 - c1 + 0.4, "zh223", P, zk=0.06, letter=1.0 - sstep(L[2][0] - 0.1, L[2][0] + 0.3, lt))

    def giv():
        lt3 = lt - c2
        PG = {"hand": (mix(40, 130, sstep(L[3][0] + 0.3, L[3][0] + 0.9, lt)), mix(-262, -360, sstep(L[3][0] + 0.3, L[3][0] + 0.9, lt))),
              "hand_kind": "open", "rhand": (-20, -270), "head": 6 + math.sin(t * 0.7), "jaw": jaw(an, "GIV", t, 8),
              "lean": 3, "wind": 0.5}
        standing(an, c, t, lt3, c3 - c2 + 0.4, "zh223b", [(400, 1.45, 1, PG, GIV, "")], 1330, 0.05, focus=(440, 660))

    def boy():
        lt4 = lt - c3
        down = sstep(L[4][0], L[4][1] + 0.6, lt)
        P = {"hand": (130, -330), "hand_kind": "fist", "rhand": (60, -300), "head": 4 + 12 * down + math.sin(t * 0.5),
             "jaw": jaw(an, "ROSTAM", t, 5), "lean": 4 * down}
        rostam_seat(an, c, t, lt4, dur - c3, "zh223c", P, zk=0.12, zoom0=0.04)

    cuts(c, lt, [(0.0, verse), (c1, close), (c2, giv), (c3, boy)], 0.4)


# ================================================================== S04 his son
def p22_s04(an, c, t):
    """At the window, night: (verse, sh9 bn31) 'I have a son by the princess of Samangan... but he is only a child.'
    (a little boy, glowing, in the sky: what he imagines) -- 'His mother writes that he grows fast. But he is too young
    for war.' -- 'No... it cannot be him.' -- the truth: Sohrab, tall in his armour on the wall of the empty fortress:
    'Rostam did not know that his son was no longer a child... and that the young Turk in the letter was his own son.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN("p22", "S04", k) for k in range(5)]
    c1 = L[1][0] - 0.35
    c2 = L[3][0] - 0.45

    def wide():
        focus = (560, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        window_night(an, c, t, cam, "wn224", 640, 1310, 640, 1000)
        child_vision(c, cam, sstep(1.0, 3.0, lt), t, 660, 935, 0.4)
        P = {"hand": (40, -262), "rhand": (-30, -262), "head": -4 + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6),
             "wind": 0.3}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 230, 1320, 1.0, 1, P, t, "rostam_robe")
        an.figures(c, figs, MOON, (0, 300, 1080, 1500), alpha=150)
        vig(an, c, 165)

    def close():
        lt2 = lt - c1
        focus = (420, 660)
        zoom = 1.04 + 0.06 * ease(lt2 / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        window_night(an, c, t, cam, "wn224b", 760, 1310, 680, 1040)
        fade = 1 - sstep(L[2][0] - 0.2, L[2][0] + 1.0, lt)
        child_vision(c, cam, fade, t, 780, 1000, 0.5)
        no = sstep(L[2][0], L[2][0] + 0.6, lt)
        P = {"hand": (mix(40, 70, no), mix(-262, -380, no)), "hand_kind": "fist", "rhand": (-30, -262),
             "head": -4 + 10 * no + 3 * math.sin(t * 1.7) * no + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6),
             "lean": 3 * no, "wind": 0.3}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 330, 1420, 1.5, 1, P, t, "rostam_robe")
        an.figures(c, figs, MOON, (0, 100, 1080, 1500), alpha=150)
        vig(an, c, 170)

    def truth():
        lt3 = lt - c2
        focus = (560, 660)
        zoom = 1.0 + 0.1 * ease(lt3 / (dur - c2))
        cam = Cam(c, focus, zoom)
        turn = sstep(L[4][0] + 0.4, L[4][0] + 1.6, lt)
        P = {"hand_kind": "spear", "hand": (90, -320), "rhand": (-20, -270), "head": 2 - 4 * turn + math.sin(t * 0.6),
             "wind": 1.2}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 420, 1330, 1.36, 1, P, t, "sohrab")
        M.wall_top(an, c, t, cam, "wt224", figs, 0.35, -200, 0.0, (255, 176, 120), 1040, (0, 0, 1080, 1500), 720)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, wide), (c1, close), (c2, truth)], 0.4)


# ================================================================== S05 the feast begins
def p22_s05(an, c, t):
    """Rostam raises his cup: 'Come, Giv! Forget this Turk. Today, we drink.' -- 'But Rostam... the king said not to
    stay!' -- 'Tomorrow we ride. Tonight, we feast!' -- 'So the wine was poured, and the music began.' (the feast)"""
    lt, dur = loc(an, "S05", t)
    L = [LN("p22", "S05", k) for k in range(4)]
    cut = L[3][0] - 0.3

    def two():
        up = sstep(L[0][0] + 0.2, L[0][0] + 0.8, lt)
        high = sstep(L[2][0] + 0.8, L[2][0] + 1.4, lt)
        worry = sstep(L[1][0], L[1][0] + 0.5, lt) * (1 - sstep(L[1][1] + 0.2, L[1][1] + 0.7, lt))
        PR = {"hand": (mix(mix(40, 130, up), 110, high), mix(mix(-262, -420, up), -560, high)), "hand_kind": "cup",
              "rhand": (mix(-30, 70, up * (1 - high)), mix(-262, -360, up * (1 - high))), "rhand_kind": "open",
              "head": 2 - 6 * high + math.sin(t * 0.6), "jaw": jaw(an, "ROSTAM", t, 7), "lean": -3 * high, "wind": 0.5}
        PG = {"hand": (mix(40, 130, worry), mix(-262, -380, worry)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 6 - 4 * worry + math.sin(t * 0.8), "jaw": jaw(an, "GIV", t, 8), "lean": 3 * worry, "wind": 0.5}
        standing(an, c, t, lt, cut + 0.4, "zh225", [(320, 1.2, 1, PG, GIV, ""), (770, 1.3, -1, PR, "rostam_robe", "")],
                 1260, 0.05, focus=(560, 700))

    def party():
        lt2 = lt - cut
        drink = 0.5 + 0.5 * math.sin(lt2 * 1.6)
        PR = {"hand": (mix(110, 120, drink), mix(-330, -470, drink)), "hand_kind": "cup", "rhand": (-30, -262),
              "head": 2 - 6 * drink + math.sin(t * 0.6), "lean": -2 * drink}
        PG = {"hand": (110, -320), "hand_kind": "cup", "rhand": (-20, -262), "head": 6 + math.sin(t * 0.8)}
        feast(an, c, t, lt2, dur - cut, "zh225b", PR, PG, 0.0, 0.05, letter=0.0)

    cuts(c, lt, [(0.0, two), (cut, party)], 0.45)


# ================================================================== S06 three days
def p22_s06(an, c, t):
    """'The next morning, Rostam called for wine again. And the day after that... and the day after that. The cups were
    filled, and the singers sang of old heroes. For three days, Rostam feasted, and forgot the king's letter.' (the
    feast goes on while the sky in the great arch turns from morning to night and back; the king's letter lies
    forgotten on the floor)"""
    lt, dur = loc(an, "S06", t)
    day = 0.5 + 0.5 * math.cos(lt / dur * 2.0 * math.tau)
    drink = 0.5 + 0.5 * math.sin(lt * 1.4)
    PR = {"hand": (mix(110, 120, drink), mix(-330, -470, drink)), "hand_kind": "cup", "rhand": (-30, -262),
          "head": 2 - 6 * drink + math.sin(t * 0.6), "lean": -2 * drink + 2 * math.sin(lt * 0.4)}
    PG = {"hand": (110, -320), "hand_kind": "cup", "rhand": (-20, -262), "head": 8 + 4 * sstep(8.0, 12.0, lt) + math.sin(t * 0.8)}
    feast(an, c, t, lt, dur, "zh226", PR, PG, day, 0.08, focus=(560, 860), letter=1.0)


# ================================================================== S07 the fourth morning
def p22_s07(an, c, t):
    """'On the fourth morning, Giv could wait no longer.' (dawn at the window, the guests asleep on the floor) -- Giv:
    'Rostam! Three days have passed! Kavus is quick to anger. He told me not to stay even one night!' -- 'If we wait any
    longer, his anger will fall on us both.' -- Rostam, smiling: 'Don't worry, Giv. No one in this world would dare to
    be angry with me.' -- he rises: 'Saddle Rakhsh! We ride to the king.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN("p22", "S07", k) for k in range(6)]
    c1 = L[1][0] - 0.35
    c2 = L[3][0] - 0.35
    c3 = L[4][0] - 0.35
    c4 = L[5][0] - 0.35

    def dawn():
        focus = (560, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        dawn_window(an, c, t, cam, 700, 1250, 560, 900, 0.75, "dw227", 0.3, 0.5, 0.0)
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": -4 + math.sin(t * 0.5), "wind": 0.3}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 430, 1250, 1.0, 1, PG, t, GIV)
                for k, (x, s) in enumerate(((120, 0.7), (900, 0.66))):
                    person(cc, x, 1262, s, 1 if k else -1, {"mode": "lie", "head": 6, "seed": k}, t, "noble")
        an.figures(c, figs, DAWN, (0, 300, 1080, 1500), alpha=150)
        vig(an, c, 165)

    def giv():
        lt2 = lt - c1
        urge = sstep(L[1][0], L[1][0] + 0.4, lt)
        sh = sstep(L[2][0] + 0.2, L[2][0] + 0.8, lt)
        PG = {"hand": (mix(40, 150, urge), mix(-262, -400, urge) + 30 * math.sin(t * 7) * sh), "hand_kind": "open",
              "rhand": (mix(-20, 60, sh), mix(-270, -330, sh)), "rhand_kind": "open", "head": 2 + math.sin(t * 0.9),
              "jaw": jaw(an, "GIV", t, 9), "lean": 4 * urge, "wind": 0.5}
        standing(an, c, t, lt2, c2 - c1 + 0.4, "zh227", [(420, 1.45, 1, PG, GIV, "")], 1330, 0.06, focus=(440, 660), day=0.8)

    def two():
        lt3 = lt - c2
        wake = sstep(L[3][0] - 0.3, L[3][0] + 1.0, lt)
        PG = {"hand": (150, -390), "hand_kind": "open", "rhand": (60, -330), "rhand_kind": "open",
              "head": 4 + math.sin(t * 0.9), "jaw": jaw(an, "GIV", t, 9), "lean": 6, "wind": 0.5}
        PR = {"hand": (mix(60, 90, wake), mix(-250, -470, wake)), "hand_kind": "open", "rhand": (-30, -262),
              "head": mix(20, 6, wake) + math.sin(t * 0.5), "lean": mix(10, 2, wake)}

        def extra(cc):
            person(cc, 270, 1250, 1.05, 1, PG, t, GIV)
        rostam_seat(an, c, t, lt3, c3 - c2 + 0.4, "zh227b", PR, 760, 1250, 1.1, 0.05, focus=(560, 740), day=0.8, extra=extra)

    def calm():
        lt4 = lt - c3
        wave = sstep(L[4][0] + 0.3, L[4][0] + 0.9, lt) * (1 - sstep(L[4][1] - 0.5, L[4][1], lt))
        P = {"hand": (mix(110, 170, wave), mix(-300, -380, wave) + 16 * math.sin(t * 3) * wave), "hand_kind": "open",
             "rhand": (60, -300), "head": 2 + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6), "lean": -2}
        rostam_seat(an, c, t, lt4, c4 - c3 + 0.4, "zh227c", P, zk=0.07, day=0.8)

    def rise():
        lt5 = lt - c4
        up = sstep(L[5][0] - 0.3, L[5][0] + 0.5, lt)
        call = sstep(L[5][0], L[5][0] + 0.5, lt)
        P = {"hand": (mix(40, 120, call), mix(-262, -560, call)), "hand_kind": "open" if call > 0.4 else "fist",
             "rhand": (-30, -262), "head": -6 * call + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 8), "wind": 0.6}
        PG = {"hand": (40, -262), "rhand": (-20, -262), "head": 4 - 6 * call + math.sin(t * 0.7), "wind": 0.5}
        standing(an, c, t, lt5, dur - c4, "zh227d", [(230, 1.05, 1, PG, GIV, ""), (mix(800, 740, up), mix(1.12, 1.2, up), -1, P,
                                                                                       "rostam_robe", "")],
                 1250, 0.05, focus=(560, 740), day=0.85)

    cuts(c, lt, [(0.0, dawn), (c1, giv), (c2, two), (c3, calm), (c4, rise)], 0.4)


# ================================================================== S08 + END to the king; Kavus waits
def p22_s08(an, c, t):
    """'The trumpets sounded, and Rostam rode out with the army of Zabol.' (trumpets at the gate, Rostam on Rakhsh in
    front of the host) -- riding beside Giv: 'Don't look so worried, Giv. The king will be glad to see me.' -- 'But in his
    palace, King Kavus had waited for days...' (the hall dark and red) -- 'Where is Rostam?!' -- 'And his anger was
    burning like fire.' (his shadow swells on the wall)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN("p22", "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.4
    c2 = L[2][0] - 0.35

    def out():
        focus = (560, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        zabol_morning(an, c, t, cam, "zm228", 900)
        band = get(an, "zb228", lambda: zabol_band(False, 31, 1500, 300))
        with cam(0.85):
            draw_band(c, band, 640 - 40 * lt, 900 - 292, (70, 52, 50), 1.0)
        blow = sstep(0.2, 0.7, lt)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, x in enumerate((880, 1000)):
                    person(cc, x, 930, 0.42, -1, {"hand": (70, -470), "rhand": (40, -460), "head": -8 * blow, "seed": k}, t, "guard")
                    horn(cc, x, 930, 0.42, -1, blow)
        an.figures(c, figs, (255, 214, 160), (0, 300, 1080, 1100))

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, 560 - 30 * lt, 952, 0.5, -1, "rostam", t, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10,
                                                                     "head": 2, "wind": 0.8}, "walk", t * 0.9)
        an.figures(c, fr, RAKHSH, (0, 300, 1080, 1100), alpha=190)
        vig(an, c, 140)

    def ride():
        lt2 = lt - c1
        Q.gallop_bg(an, c, t, lt2, "gb228", 110)
        zoom = 1.0 + 0.04 * ease(lt2 / (c2 - c1 + 0.4))
        focus = (540, 760)
        turn = sstep(L[1][0] - 0.1, L[1][0] + 0.5, lt)
        rpG = {"hand": (110, -340), "rhand": (40, -320), "head": 6 + 2 * math.sin(t * 0.9), "jaw": jaw(an, "GIV", t, 8), "wind": 0.8}
        rpR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (mix(-30, 60, turn), mix(-262, -330, turn)),
               "rhand_kind": "open", "head": 2 + math.sin(t * 0.6), "jaw": jaw(an, "ROSTAM", t, 6), "wind": 0.8}

        def fg(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, 790, 960, 0.6, -1, GIV, t, rpG, "walk", t * 0.9 + 0.4)
        an.figures(c, fg, (255, 214, 160), (0, 200, 1080, 1200))

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, 380, 1010, 0.68, -1, "rostam", t, rpR, "walk", t * 0.9)
        an.figures(c, fr, RAKHSH, (0, 200, 1080, 1200), alpha=190)
        vig(an, c, 145)

    def king():
        lt3 = lt - c2
        d3 = dur - c2
        mood = sstep(0.0, 2.5, lt3) * 0.85 + 0.15 * sstep(L[4][0], L[4][0] + 2.0, lt)
        slam = sstep(L[3][0] - 0.1, L[3][0] + 0.2, lt)
        grow = sstep(L[4][0] - 0.2, L[4][0] + 3.0, lt)
        P = {"hand": (mix(110, 160, slam), mix(-300, -250, slam)), "hand_kind": "fist", "rhand": (60, -280),
             "head": 6 - 4 * slam + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 9), "lean": 6 * slam}

        def wall(cam):
            if grow <= 0.01:
                return
            g = ease(grow)
            with cam(0.6):
                shadow_layer(c, (0, 0, W, 1700), 0.35 + 0.45 * grow, (40, 6, 6), 3.0)
                person(c, mix(560, 470, g), mix(1330, 1650, g), 1.5 * mix(1.0, 1.7, g), -1,
                       {"hand": (150, -520), "hand_kind": "fist", "rhand": (60, -300), "head": -6, "wind": 0.9}, t, "kavus")
                c.restore()
        K.kavus_close(an, c, t, lt3, d3, "kh228", P, 0.08, 0.02, mood, wall)

    cuts(c, lt, [(0.0, out), (c1, ride), (c2, king)], 0.45)


P22 = {"S01": p22_s01, "TITLE": p22_s01, "S02": p22_s02, "S03": p22_s03, "S04": p22_s04, "S05": p22_s05,
       "S06": p22_s06, "S07": p22_s07, "S08": p22_s08, "END": p22_s08}
SHIFT22 = {}

register(P22, SHIFT22)
