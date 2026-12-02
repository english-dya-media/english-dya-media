"""Part 28 (Hojir's Lie; row 14 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p27_scenes (and through it parts 15-26's helpers) and registers part 28's shots.
New here, to reuse: vision() (a pale, golden figure in the sky behind someone: a memory or a fear), banner_row() (banners
of the camp against the sky in a row, a pan along them), slap() (the side view of the hilltop: a man struck with the back
of the hand falls backwards on the crest), ride_down() (a rider galloping down the hill toward the camp of Iran), the
rider small on the plain heading for the camp (camp_charge()).
Line timings come from p28/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p15_scenes as M
import p26_scenes as Q
import p27_scenes as T
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, tufts_list
from p05_scenes import register, ghost_layer
from p07_scenes import LN, DAWN, DAY
from p11_scenes import COLT, sit_throne
from p13_scenes import cuts
from p17_scenes import colt, sun_head

HOJIR, MORN, RAKHSH, GIV = T.HOJIR, T.MORN, T.RAKHSH, T.GIV
pose_sohrab, pose_hojir, two = T.pose_sohrab, T.pose_hojir, T.two
P = "p28"


def vision(c, cam, a, draw, col=(255, 222, 160), k=0.3, blur=4.0):
    """A pale, glowing vision in the sky (a memory, a fear): draw(c) draws puppets in the vision's layer."""
    if a <= 0.01:
        return
    with cam(k):
        ghost_layer(c, (0, 0, W, H), 0.55 * a, col, blur)
        draw(c)
        c.restore()


def banner_row(an, c, t, lt, dur, key, pan=700.0):
    """The banners of the camp of Iran in a row against the morning sky, the camera panning along them to the dragon."""
    focus = (540, 700)
    zoom = 1.0 + 0.08 * ease(clamp(lt / dur))
    cam = Cam(c, focus, zoom)
    M.sky_day(c, 0.5, 1000)
    with cam(0.1):
        S.sun(c, 860, 520, 56, (255, 248, 224), (255, 210, 150), 520, 140)
        get(an, key + "cl", lambda: S.Clouds([(300, 12), (380, 9), (470, 14)], 284, 300, 600)).draw(c, t, (184, 180, 204), 140)
    rg = get(an, key + "rg", lambda: S.make_ridge(-900, 2400, 840, 40, 285, 8, 4, 0.4))
    off = -pan * ease(clamp(lt / dur))
    with cam(0.3):
        c.save()
        c.translate(off * 0.3, 0)
        S.ridge(c, rg, (150, 140, 160))
        c.restore()
        S.lin(c, 860, 1500, [(0, (228, 206, 172)), (1, (150, 112, 86))], (-600, 860, 1700, 1500))
    items = [("tus", 120), ("gudarz", 420), ("kavus", 720), ("giv", 1020), ("goraz", 1320), ("rostam", 1640)]
    with cam(1.0):
        c.save()
        c.translate(off, 0)
        for k, (name, x) in enumerate(items):
            _x, _u, col, st, sz, cloth, emb, fin, bdx = T.PAVS[name]
            T.banner(c, x, 980, 0.72, t, cloth, emb, T.EMB_COL.get(name, T.GOLD), fin, k * 0.9, jewel=(name == "gudarz"))
        c.restore()
        ground(c, 980, (226, 196, 152), (120, 88, 68))
    vig(an, c, 140)


def side_two(an, c, t, lt, dur, key, figs, zk=0.04, focus=(560, 760), crest=900, anchors=False):
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)

    def f(cc):
        with Cam(cc, focus, zoom)(1.0):
            figs(cc)
    T.hill_side(an, c, t, cam, key, None, 0.42, crest)
    an.figures(c, f, MORN, (0, 100, 1080, 1200), alpha=160, anchors=anchors)
    vig(an, c, 145)
    return cam


# ================================================================== S01 + TITLE (hook)
def p28_s01(an, c, t):
    """Hook + title: Sohrab draws his sword on Hojir: 'Show me Rostam... or I will take your head!' -- Hojir lifts his
    head: 'Whoever looks for a fight with Rostam... is looking for his own death.'"""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    draw_ = sstep(L[0][0], L[0][0] + 0.6, lt)
    PS = {"hand_kind": "sword", "sword": mix(160, 58, draw_), "hand": (mix(50, 140, draw_), mix(-250, -400, draw_)), "rhand": (-30, -262),
          "head": 2 + math.sin(t * 0.6), "jaw": jaw(an, "SOHRAB", t, 9), "lean": 3 * draw_, "wind": 0.9}
    PH = pose_hojir(t, jaw(an, "HOJIR", t, 8), 0.0, -2 * sstep(L[1][0], L[1][0] + 0.8, lt), head=-6 * sstep(L[1][0], L[1][0] + 0.8, lt))
    two(an, c, t, lt, dur, "ht281", PS, PH, 0.1, 0.03, sx=290, hx=850)


# ================================================================== S02 the lie
def p28_s02(an, c, t):
    """The camp from the hill: 'Sohrab was looking for his father, Rostam, among the tents of Iran.' -- the crest from
    the side, Sohrab pointing: 'From a hill, he asked his prisoner, Hojir, to name them all.' -- 'Who is he, Hojir? The
    man in the green tent.' -- Hojir close, eyes down, under the verse card ('a famous warrior from China... who has
    just come to the king') -- Sohrab: 'From China? What is his name?' -- Hojir: 'I do not know his name. I was in the
    White Fortress when he came.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 2.2
    c4 = L[4][0] - 0.3
    c5 = L[5][0] - 0.3

    def view():
        focus = (540, 760)
        zoom = 1.04 + 0.05 * ease(lt / (c1 + 0.4))
        T.camp_view(an, c, t, Cam(c, focus, zoom), "cv282", 0.5)
        vig(an, c, 140)

    def side():
        lt2 = lt - c1
        point = sstep(1.0, 1.8, lt2)

        def figs(cc):
            person(cc, 470, 900, 0.78, -1, pose_sohrab(t, 0.0, point), t, "sohrab")
            person(cc, 720, 900, 0.76, -1, pose_hojir(t, 0.0, 0.6), t, HOJIR)
        side_two(an, c, t, lt2, c2 - c1 + 0.4, "hs282", figs)

    def ask():
        lt3 = lt - c2
        point = sstep(L[2][0] + 0.2, L[2][0] + 0.8, lt) * (1 - sstep(L[2][1] - 0.2, L[2][1] + 0.4, lt))
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), hand=(mix(40, 150, point), mix(-262, -340, point)), kind="open")
        two(an, c, t, lt3, c3 - c2 + 0.4, "ht282", PS, pose_hojir(t, 0.0, 0.5), 0.05)

    def lie():
        lt4 = lt - c3
        down = sstep(L[3][0] - 0.6, L[3][0] + 0.4, lt)
        PH = pose_hojir(t, 0.0, 0.0, head=4 + 8 * down)
        T.hill_close(an, c, t, lt4, c4 - c3 + 0.4, "hc282", [(620, 2040, 2.3, -1, PH, HOJIR, "")], 0.04, (600, 800))

    def name():
        lt5 = lt - c4
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), head=-3, hand=(120, -300), kind="open")
        T.hill_close(an, c, t, lt5, c5 - c4 + 0.4, "hc282b", [(430, 1540, 1.9, 1, PS, "sohrab", "")], 0.06, (460, 640))

    def answer():
        lt6 = lt - c5
        PH = pose_hojir(t, jaw(an, "HOJIR", t, 8), 0.5, head=6)
        T.hill_close(an, c, t, lt6, dur - c5, "hc282c", [(640, 1540, 1.88, -1, PH, HOJIR, "")], 0.06, (620, 640))

    cuts(c, lt, [(0.0, view), (c1, side), (c2, ask), (c3, lie), (c4, name), (c5, answer)], 0.4)


# ================================================================== S03 a heavy heart
def p28_s03(an, c, t):
    """Sohrab close, his head sinks: 'Sohrab's heart grew heavy.' -- Tahmineh as a pale vision in the sky: 'His mother
    had given him the signs of his father.' -- the green pavilion, Rostam on his throne and Rakhsh beside him: 'The signs
    were there, before his eyes... but he could not believe them.' -- the camp, a cloud's shadow drifting over the green
    pavilion, under the verse card ('Fate had written something else...')"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 2.2

    def heavy():
        PS = pose_sohrab(t, 0.0, head=2 + 12 * sstep(0.3, 1.6, lt))
        T.hill_close(an, c, t, lt, c1 + 0.4, "hc283", [(560, 1540, 1.95, -1, PS, "sohrab", "")], 0.06, (540, 640))

    def mother():
        lt2 = lt - c1
        vis = sstep(0.2, 1.4, lt2)

        def before(c_, cam_):
            vision(c_, cam_, vis, lambda cc: person(cc, 330, 1250, 1.75, 1, {"hand": (110, -400), "hand_kind": "open", "rhand": (-30, -262),
                                                                             "head": 6, "wind": 0.8}, t, "tahmineh"))
        PS = pose_sohrab(t, 0.0, head=10 - 8 * vis)
        T.hill_close(an, c, t, lt2, c2 - c1 + 0.4, "hc283b", [(820, 1560, 1.9, -1, PS, "sohrab", "")], 0.05, (700, 640), before=before)

    def signs():
        lt3 = lt - c2
        focus = (520, 700)
        zoom = 1.02 + 0.07 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (60, -280), "head": 2 + 2 * math.sin(t * 0.4), "wind": 0.5}
        T.rostam_tent(an, c, t, cam, "rt283", PR, 0.5, 870, focus, zoom)
        vig(an, c, 145)

    def fate():
        lt4 = lt - c3
        u = clamp(lt4 / (dur - c3))
        focus = (190, 845)
        zoom = 1.45 + 0.05 * ease(u)
        T.camp_view(an, c, t, Cam(c, focus, zoom), "cv283", 0.48, mix(-400, 800, u), rocks=False, k=1.0, live=True)
        vig(an, c, 140)

    cuts(c, lt, [(0.0, heavy), (c1, mother), (c2, signs), (c3, fate)], 0.45)


# ================================================================== S04 banner after banner
def p28_s04(an, c, t):
    """Giv before his tent, the wolf banner: 'And the tent with the wolf on its banner?' -- 'Giv, son of Gudarz. The
    bravest of his sons.' -- the banners in a row against the sky, a pan along them that stops on the dragon: 'Banner
    after banner, Hojir named them all... all but one.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(4)]
    c1 = L[2][0] - 0.3

    def giv():
        focus = (560, 700)
        zoom = 1.0 + 0.07 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T.pav_close(an, c, t, cam, "pc284", "giv", 0.5, 860, 1.2, 600)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 930, 870, 0.68, -1, {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262), "head": 2 + math.sin(t * 0.6),
                                                "wind": 0.7}, t, GIV)
                for k, x in enumerate((260, 330)):
                    person(cc, x, 868, 0.5, 1, {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262), "seed": k + 5}, t, "warrior_ir")
        an.figures(c, figs, MORN, (0, 200, 1080, 1100), alpha=150)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, giv), (c1, lambda: banner_row(an, c, t, lt - c1, dur - c1, "br284", 1100))], 0.4)


# ================================================================== S05 where is Rostam?
def p28_s05(an, c, t):
    """Sohrab close, angry: 'You have named them all. But where is Rostam? The champion of the world cannot hide in an
    army!' -- Hojir close, looking away: 'Perhaps he has gone to Zabol. It is the season of feasts.' -- the two:
    'Feasting? While his king goes to war? Young and old would laugh at him!' -- 'Show me Rostam, and I will give you
    treasures you have never dreamed of.' -- he draws his sword: 'Hide him from me... and I will take your head.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(6)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3

    def angry():
        fist = sstep(L[1][0], L[1][0] + 0.5, lt)
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 9), hand=(mix(60, 160, fist), mix(-270, -440, fist)), kind="fist", head=-2 * fist)
        T.hill_close(an, c, t, lt, c1 + 0.4, "hc285", [(430, 1540, 1.9, 1, PS, "sohrab", "")], 0.07, (460, 640))

    def away():
        lt2 = lt - c1
        PH = pose_hojir(t, jaw(an, "HOJIR", t, 8), 0.0, head=-4)
        T.hill_close(an, c, t, lt2, c2 - c1 + 0.4, "hc285b", [(560, 1540, 1.88, 1, PH, HOJIR, "")], 0.06, (560, 640))

    def threat():
        lt3 = lt - c2
        step = sstep(L[3][0], L[3][0] + 1.0, lt)
        give = sstep(L[4][0], L[4][0] + 0.6, lt) * (1 - sstep(L[5][0] - 0.4, L[5][0], lt))
        sword = sstep(L[5][0] - 0.2, L[5][0] + 0.5, lt)
        if sword > 0.01:
            PS = {"hand_kind": "sword", "sword": mix(160, 14, sword), "hand": (mix(50, 110, sword), mix(-250, -470, sword)),
                  "rhand": (-30, -262), "head": 2 - 3 * sword + math.sin(t * 0.6), "jaw": jaw(an, "SOHRAB", t, 9), "lean": 2, "wind": 0.9}
        else:
            PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 9), hand=(mix(40, 150, give), mix(-262, -350, give)), kind="open" if give > 0.3 else "fist",
                             lean=3 * step)
        PH = pose_hojir(t, 0.0, 0.0, lean=-3 * sword, head=-3 * sword)
        two(an, c, t, lt3, dur - c2, "ht285", PS, PH, 0.06, sx=mix(300, 380, ease(step)))

    cuts(c, lt, [(0.0, angry), (c1, away), (c2, threat)], 0.4)


# ================================================================== S06 Hojir's choice
def p28_s06(an, c, t):
    """Hojir close, silent, his thoughts in his own voice: 'If I show him Rostam... with those shoulders, he could kill
    him.' (a pale Sohrab rises in the sky, his spear high) -- 'And then no one in Iran could stop him from taking the
    throne of Kavus.' (the vision: Sohrab on a king's throne) -- Hojir close under the verse card ('better to die with a
    good name...') -- he lifts his head: 'If I die, Iran loses one man. If Rostam dies... Iran is lost.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.2
    c3 = L[3][0] - 0.3

    def fear():
        u1 = sstep(0.2, 1.4, lt)
        u2 = sstep(L[1][0] - 0.2, L[1][0] + 1.0, lt)

        def before(c_, cam_):
            vision(c_, cam_, u1 * (1 - u2), lambda cc: person(cc, 300, 1300, 1.9, 1, {"hand_kind": "lance", "lance": 6, "hand": (110, -420),
                                                                                    "rhand": (-30, -262), "head": -2, "wind": 1.0},
                                                               t, "sohrab"))
            vision(c_, cam_, u2, lambda cc: sit_throne(cc, 290, 1250, 1.25, 1, {"hand": (110, -300), "rhand": (60, -280), "head": 2},
                                                       t, "sohrab"))
        PH = pose_hojir(t, 0.0, 0.0, head=6 + 3 * math.sin(t * 0.4))
        T.hill_close(an, c, t, lt, c2 + 0.4, "hc286", [(790, 1560, 1.95, -1, PH, HOJIR, "")], 0.06, (700, 640), before=before)

    def resolve():
        lt3 = lt - c2
        close_ = sstep(L[2][0] - 0.4, L[2][0] + 0.8, lt)
        PH = pose_hojir(t, 0.0, 0.0, head=6 + 10 * close_)
        T.hill_close(an, c, t, lt3, c3 - c2 + 0.4, "hc286b", [(600, 2040, 2.3, -1, PH, HOJIR, "")], 0.05, (600, 800))

    def decide():
        lt4 = lt - c3
        up = sstep(0.2, 1.2, lt4)
        PH = pose_hojir(t, 0.0, 0.0, head=10 - 18 * up)
        T.hill_close(an, c, t, lt4, dur - c3, "hc286c", [(640, 1560, 1.95, -1, PH, HOJIR, "")], 0.08, (620, 640))

    cuts(c, lt, [(0.0, fear), (c2, resolve), (c3, decide)], 0.45)


# ================================================================== S07 the warning
def p28_s07(an, c, t):
    """Hojir steps up to Sohrab: 'Why do you look for Rostam? Whoever fights him seeks his own death.' -- Rostam's pale
    shadow rises behind him: 'He has the strength of a hundred men. No horse can keep up with his.' -- Sohrab close, the
    sun behind his head: 'You have never seen a real warrior, Hojir.' -- he draws his sword: 'When the sun draws its
    sword... darkness goes to sleep.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(4)]
    c1 = L[2][0] - 0.3

    def warn():
        step = sstep(0.2, 1.2, lt)
        shadow = sstep(L[1][0] - 0.3, L[1][0] + 1.0, lt)
        PH = pose_hojir(t, jaw(an, "HOJIR", t, 8), 0.0, -2, head=-4)
        PS = pose_sohrab(t, 0.0, head=4)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        focus = (540, 700)
        cam = Cam(c, focus, zoom)
        T.hill_back(an, c, t, cam, "hb287", 0.45)
        vision(c, cam, shadow, lambda cc: person(cc, 820, 1300, 1.9, -1, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "head": -2,
                                                                          "wind": 0.8, "stance": (58, 48)}, t, "rostam"))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 300, 1330, 1.42, 1, PS, t, "sohrab")
                person(cc, mix(790, 740, ease(step)), 1330, 1.38, -1, PH, t, HOJIR)
        an.figures(c, figs, MORN, (0, 0, 1080, 1500), alpha=160)
        with cam(1.0):
            rocks = 1160
            c.drawPath(spath([(-300, 2400, 0), (-300, rocks), (60, rocks - 30), (180, rocks - 6), (330, rocks + 20), (520, rocks - 10),
                              (700, rocks + 14), (900, rocks - 24), (1080, rocks + 4), (1400, rocks - 10), (1400, 2400, 0)]),
                       paint(C(40, 28, 30)))
        vig(an, c, 150)

    def proud():
        lt2 = lt - c1
        sword = sstep(L[3][0], L[3][0] + 0.8, lt)
        PS = {"hand_kind": "sword", "sword": mix(150, -6, sword), "hand": (mix(50, 120, sword), mix(-250, -470, sword)), "rhand": (-30, -262),
              "head": 2 - 4 * sword + math.sin(t * 0.6), "jaw": jaw(an, "SOHRAB", t, 8), "wind": 1.0}

        def before(c_, cam_):
            with cam_(1.0):
                sun_head(c_, 520, 525, 0.8 + 0.4 * sword, t, 130)
        T.hill_close(an, c, t, lt2, dur - c1, "hc287", [(500, 1560, 1.95, 1, PS, "sohrab", "")], 0.07, (500, 640), before=before)

    cuts(c, lt, [(0.0, warn), (c1, proud)], 0.45)


# ================================================================== S08 + END the blow, the charge
def p28_s08(an, c, t):
    """The crest from the side: Sohrab turns his back on Hojir, then strikes him with the back of his hand; Hojir falls
    on his back on the crest. -- 'Anger boiled in him. He leapt onto his horse and took up his spear.' (on his colt) --
    close, the colt rears: 'If no one will show me Rostam... I will find him myself!' -- he gallops down the hill toward
    the camp of Iran: 'And like a raging elephant, he rode down onto the field of battle.' (END: small on the plain, his
    dust trailing, riding for the camp)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[4][0] + 2.6

    def blow():
        turn = sstep(L[0][0] + 0.3, L[0][0] + 0.6, lt) * (1 - sstep(L[1][0] + 0.4, L[1][0] + 0.6, lt))
        swing = sstep(L[1][0] + 0.4, L[1][0] + 0.8, lt)
        fall = clamp((lt - (L[1][0] + 0.7)) / 0.9)
        hit = sstep(L[1][0] + 0.55, L[1][0] + 0.75, lt)

        def figs(cc):
            if turn > 0.5:
                person(cc, 440, 900, 0.8, -1, pose_sohrab(t, 0.0, head=8), t, "sohrab")
            else:
                hand = (mix(40, 200, swing) - 60 * hit, mix(-262, -440, swing) + 40 * hit)
                person(cc, 440 + 30 * swing, 900, 0.8, 1, pose_sohrab(t, 0.0, hand=hand, kind="open", lean=6 * swing), t, "sohrab")
            if fall <= 0.0:
                person(cc, 650, 900, 0.78, -1, pose_hojir(t, 0.0, 0.0, head=-4), t, HOJIR)
            else:
                Q.fallen(cc, 650, 900, 0.78, fall, t, pose_hojir(t, 0.0, 0.0), HOJIR, -1)
        side_two(an, c, t, lt, c1 + 0.4, "hs288", figs, 0.04, (560, 760), 900)

    def mount():
        lt2 = lt - c1
        u = sstep(0.3, 1.6, lt2)
        focus = (560, 660)
        zoom = 1.0 + 0.06 * ease(lt2 / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T.hill_back(an, c, t, cam, "hb288", 0.45)
        rp = M.lance_pose(0.0, {"head": 2 + math.sin(t * 0.8), "jaw": 0.0, "wind": 1.0})

        def on_foot(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 600, 1420, 1.1, -1, colt(None, t, rider=None), t)
                person(cc, mix(960, 880, clamp(lt2 / 1.0)), 1420, 1.02, -1, {"mode": "walk" if lt2 < 1.0 else "stand", "phase": lt2 * 3,
                                                                           "stride": 14, "hand": (110, -360), "hand_kind": "open",
                                                                           "rhand": (-30, -262), "wind": 0.9}, t, "sohrab")

        def mounted(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 600, 1420, 1.1, -1, colt(rp, t, rear=18 * sstep(1.8, 2.4, lt2) * (1 - sstep(2.8, 3.4, lt2))), t)
        T.Y.xfade(c, sstep(1.1, 1.5, lt2), lambda: an.figures(c, on_foot, COLT, (0, 0, 1080, 1600), alpha=190),
                  lambda: an.figures(c, mounted, COLT, (0, 0, 1080, 1600), alpha=190))
        vig(an, c, 150)

    def rears():
        lt3 = lt - c2
        rear = 26 * sstep(L[3][0] + 0.8, L[3][0] + 1.3, lt) * (1 - sstep(L[3][1] + 0.2, L[3][1] + 0.8, lt))
        rp = M.lance_pose(0.0, {"head": -2 + math.sin(t * 0.8), "jaw": jaw(an, "SOHRAB", t, 9), "wind": 1.1,
                                "hand": (110, -380 - 60 * sstep(L[3][0] + 0.8, L[3][0] + 1.3, lt))})
        focus = (600, 600)
        zoom = 1.0 + 0.06 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        T.hill_back(an, c, t, cam, "hb288b", 0.45)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 640, 1480, 1.3, -1, colt(rp, t, rear=rear), t)
        an.figures(c, figs, COLT, (0, 0, 1080, 1700), alpha=190)
        vig(an, c, 150)

    def down():
        lt4 = lt - c3
        u = clamp(lt4 / (c4 - c3 + 0.4))
        focus = (560, 760)
        zoom = 1.0 + 0.03 * ease(u)
        cam = Cam(c, focus, zoom)
        T.hill_side(an, c, t, cam, "hs288b", None, 0.42, 900)
        x = mix(1000, -150, u)
        slope_y = 900 if x >= 360 else (908 + (360 - x) / 140 * 62 if x >= 220 else 970 + (220 - x) * 1.39)
        rp = M.lance_pose(0.7, {"head": 2, "wind": 1.2, "lean": 10})

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, slope_y + 4, 0.7, -1, colt(rp, t, "gallop", t * 2.1), t)
        an.figures(c, figs, COLT, (0, 200, 1080, 1300), alpha=190)
        with cam(1.0):
            for k in range(4):
                S.dust(c, x + 120 + k * 70, slope_y - 10, 60 + 20 * k, t, (220, 180, 140), 110 - 20 * k, k)
        vig(an, c, 145)

    def charge():
        lt5 = lt - c4
        u = clamp(lt5 / (dur - c4))
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(u)
        cam = Cam(c, focus, zoom)
        T.camp_view(an, c, t, cam, "cv288", 0.5, rocks=True)
        x = mix(1000, 520, u)
        y = mix(905, 800, u)
        s = mix(0.26, 0.14, u)
        rp = M.lance_pose(0.7, {"head": 2, "wind": 1.2, "lean": 10})
        with cam(1.0):
            for k in range(6):
                S.dust(c, x + (60 + 50 * k) * s / 0.3, y - 6, (40 + 14 * k) * s / 0.3, t, (230, 196, 150), 120 - 16 * k, k + 3)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, y, s, -1, colt(rp, t, "gallop", t * 2.2), t)
        an.figures(c, figs, COLT, (0, 300, 1080, 1300), alpha=200)
        vig(an, c, 140)

    cuts(c, lt, [(0.0, blow), (c1, mount), (c2, rears), (c3, down), (c4, charge)], 0.4)


P28 = {"S01": p28_s01, "TITLE": p28_s01, "S02": p28_s02, "S03": p28_s03, "S04": p28_s04, "S05": p28_s05, "S06": p28_s06,
       "S07": p28_s07, "S08": p28_s08, "END": p28_s08}
SHIFT28 = {}

register(P28, SHIFT28)
