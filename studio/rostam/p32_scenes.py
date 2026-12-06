"""Part 32 (The First Night; row 16 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p31_scenes (and through it parts 15-30's helpers) and registers part 32's shots.
New here, to reuse: ZAVAREH (Rostam's brother: warrior_ir with a cape; voice am_adam), tent_in() (inside Rostam's green
pavilion at night: lamplit green walls and gores, a hanging lamp, a rug, the dragon banner, the night camp through the door),
green_night() (the green pavilion from outside at night, its door lit, the dragon banner), ride_moon() (a rider galloping
under the moon and the stars, a bronze rim), hall_two() (Sohrab on his low throne and Hooman standing in the feast hall of
the White Fortress), seat_two() (Kavus on his throne and Rostam on a bench at his side before the king's tent at night),
pray() (a man kneeling, bowed to the ground), field31(night=...) from p31 for the moonlit field with the fires of both camps.
Line timings come from p32/audio/timeline.json (LN).
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p17_scenes as Q17
import p21_scenes as K
import p24_scenes as T24
import p25_scenes as Y
import p26_scenes as Z26
import p27_scenes as T
import p28_scenes as V
import p29_scenes as R
import p30_scenes as R30
import p31_scenes as R31
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, Scroller
from p05_scenes import register
from p07_scenes import LN, seated
from p09_scenes import flick
from p11_scenes import COLT, sit_throne
from p13_scenes import cuts, HOOMAN

ZAVAREH = dict(LOOKS["warrior_ir"], cape=True, b=1.04)        # Zavareh, Rostam's brother
GIV, TUS = K.GIV, K.TUS
LAMP, FIRE = Y.LAMP, Y.FIRE
BRONZE = (236, 186, 128)                                       # Sohrab riding under the moon: 'his body of bronze'
GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, Q17.colt
pr, ps = R30.pr, R30.ps
P = "p32"


# ------------------------------------------------------------------ sets
def tent_in(an, c, t, cam, key, gy=1330, lamp=1.0, dx=880):
    """Inside Rostam's green pavilion at night: green walls warm with lamplight, the gores running up to the pole, a
    hanging lamp, the dragon banner by the wall, a red rug; through the arched door the night camp, stars and fires.
    People stand (or sit) on gy."""
    fl = flick(t, 1.0)
    with cam(0.6):
        S.lin(c, 0, H, [(0, (12, 18, 12)), (0.2, (36, 52, 30)), (0.4, (88, 100, 56)), (0.6, (62, 68, 38)), (0.8, (24, 22, 14)),
                        (1, (8, 6, 5))])
        gp = skia.Paint(AntiAlias=True, Color=C(18, 24, 12, 140))
        gp.setStyle(skia.Paint.kStroke_Style)
        gp.setStrokeWidth(6)
        for k in range(-6, 9):
            c.drawLine(540, -600, 540 + k * 170, gy - 120, gp)
        door = S.arch_path(dx, gy - 130, 230, 500)
        c.save()
        c.clipPath(door, skia.ClipOp.kIntersect, True)
        S.lin(c, gy - 640, gy - 130, [(0, (6, 8, 26)), (0.7, (22, 28, 64)), (1, (50, 46, 86))], (dx - 150, gy - 650, dx + 150, gy - 120))
        get(an, key + "st", lambda: S.Stars(220, gy - 220, 321)).draw(c, t, 0.9, gy - 220)
        c.drawPath(spath([(dx - 200, gy - 120, 0), (dx - 200, gy - 196), (dx - 40, gy - 210), (dx + 200, gy - 190), (dx + 200, gy - 120, 0)]),
                   paint(C(16, 14, 26)))
        for k in range(4):
            x = dx - 90 + k * 62
            S.glow(c, x, gy - 206, 34, (255, 150, 70), 150 + 40 * math.sin(t * 6 + k))
            S.flame(c, x, gy - 202, 0.1, t, k * 1.7)
        c.restore()
        edge = skia.Paint(AntiAlias=True, Color=C(14, 12, 8))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(16)
        c.drawPath(door, edge)
        T.banner(c, 110, gy - 120, 0.4, t, T.PAVS["rostam"][5], "dragon", T.GOLD, "lion", 0.0)
    with cam(0.75):
        S.hanging_lamp(c, 520, 360, 1.1, t, 220, 0.7)
        S.glow(c, 520, 450, 720, (255, 176, 96), 110 * lamp * fl)
    with cam(1.0):
        ground(c, gy - 120, (80, 54, 34), (12, 8, 6))
        c.drawPath(ppath([(110, gy - 100), (970, gy - 100), (1090, gy + 160), (-10, gy + 160)]), paint(C(116, 34, 30)))
        bp = skia.Paint(AntiAlias=True, Color=C(196, 148, 72, 170))
        bp.setStyle(skia.Paint.kStroke_Style)
        bp.setStrokeWidth(5)
        c.drawPath(ppath([(140, gy - 88), (940, gy - 88), (1046, gy + 146), (24, gy + 146)]), bp)


def green_night(an, c, t, cam, key, gy=1330, field=1040):
    """Night in the Iranian camp before Rostam's green pavilion: the enemy's fires and the White Fortress far across the
    field (p24's camp_night), the pavilion with its door lit from inside, the dragon banner, firelit ground."""
    T24.camp_night(an, c, t, cam, key, field, 740, 930)
    with cam(0.8):
        T.pavilion(c, 690, field + 40, 1.1, t, mixc(T.PAVS["rostam"][2], (20, 30, 24), 0.45), None, T.GOLD, door=1.0, shade=0.6)
        S.glow(c, 690, field - 30, 300, (255, 170, 90), 90 * flick(t, 2.0))
        T.banner(c, 330, field + 50, 0.56, t, T.PAVS["rostam"][5], "dragon", T.GOLD, "lion", 0.0)
    with cam(1.0):
        ground(c, gy - 230, (44, 28, 22), (10, 6, 8))
        S.glow(c, 545, gy - 60, 560, (255, 150, 70), 110 * flick(t))


def ride_moon(an, c, t, lt, key, rp, s=1.0, x=520, y=1250, speed=560, who="sohrab", face=1):
    """A rider galloping under the moon and the stars (to the right by default), the dark plain scrolling behind."""
    S.lin(c, 0, 1000, [(0, (6, 8, 26)), (0.55, (22, 28, 66)), (1, (60, 54, 96))])
    get(an, key + "st", lambda: S.Stars(170, 800, 322)).draw(c, t, 0.95, 800)
    S.moon(c, 780 if face == 1 else 300, 470, 46)
    cols = [(40, 40, 72), (28, 26, 48), (40, 30, 34)]
    c.save()
    if face == -1:
        c.translate(W, 190)
        c.scale(-1, 1)
    else:
        c.translate(0, 190)
    get(an, key, lambda: Scroller(323)).draw(c, lt + 2.0, speed, cols)
    c.restore()

    def figs(cc):
        if who == "sohrab":
            horse(cc, x, y, s, face, colt(rp, t, "gallop", t * 2.2), t)
        else:
            horse(cc, x, y, s, face, rakhsh(rp, t, "gallop", t * 2.1), t)
    an.figures(c, figs, BRONZE, (0, 0, 1080, 1700), alpha=200)
    Q17.trail(c, x, y - 20, lt, t, 0.35, -face, 3)
    vig(an, c, 165)


def hall_two(an, c, t, lt, dur, key, PS, PH, zk=0.05, focus=(560, 660), zoom0=0.0, gy=1290, sx=290, hx=830, s=1.45, lamps=1.0,
             after=None):
    """Sohrab on his low throne (left, facing right) and Hooman standing before him (right, facing left) in the feast hall
    of the White Fortress at night."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.fort_hall(an, c, t, cam, key, gy, 560, lamps)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            Y.sit_low(cc, sx, gy, s, 1, PS, t, "sohrab")
            person(cc, hx, gy, s * 0.9, -1, PH, t, HOOMAN)
    an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=int(170 * (0.5 + 0.5 * lamps)))
    if lamps < 0.99:
        p = paint(C(4, 4, 14, int(150 * (1 - lamps))))
        c.drawRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10), p)
    if after:
        after(c, cam)
    vig(an, c, 165)
    return cam


def p_hooman(t, jw=0.0, gesture=0.0, head=0.0):
    """Hooman standing, his mace in the rear hand; gesture 0..1 raises the front hand as he tells."""
    return {"jaw": jw, "rprop": "mace", "rhand": (-24, -300), "mace": -6, "hand": (mix(40, 150, gesture), mix(-262, -420, gesture)),
            "hand_kind": "open" if gesture > 0.3 else "fist", "head": 2 + head + math.sin(t * 0.7), "wind": 0.3}


def p_sohrab_sit(t, jw=0.0, gesture=0.0, head=0.0, lean=0.0, cup=0.0):
    """Sohrab sitting on his throne: gesture 0..1 opens his front hand, cup 0..1 raises a cup instead."""
    if cup > 0.0:
        return Y.pose_s(t, jw, cup)
    return {"hand": (mix(90, 160, gesture), mix(-290, -380, gesture)), "hand_kind": "open" if gesture > 0.3 else "fist",
            "rhand": (60, -280), "head": 2 + head + 2 * math.sin(t * 0.7), "jaw": jw, "lean": lean}


def seat_two(an, c, t, lt, dur, key, PR, PK, zk=0.05, focus=(540, 700), zoom0=0.0, gy=1180, rx=300, kx=790, rs=1.0, ks=1.0,
             before=None, rostam_sits=True, PRW=None, rwx=None, bx=990):
    """Kavus on his throne (right, facing left) and Rostam on a bench at his side (left, facing right) before the king's
    tent at night, a fire between them; rostam_sits=False draws him walking/standing at rwx with the pose PRW."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.royal_tent(an, c, t, cam, key, bx=bx, gy=gy)
    if before:
        before(c, cam)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            sit_throne(cc, kx, gy, ks, -1, PK, t, "kavus")
            if rostam_sits:
                Y.bench(cc, rx, gy, rs, 110, 150)
                seated(cc, rx, gy - 150 * rs, rs, 1, PR, t, "rostam")
            else:
                person(cc, rwx, gy, rs * 1.12, 1, PRW, t, "rostam")
    an.figures(c, figs, FIRE, (0, 0, 1080, 1700), alpha=175)
    with cam(1.0):
        S.campfire(c, (rx + kx) / 2 + 30, gy + 10, 0.7, t, get(an, "sp32", Y.sparks_list))
    vig(an, c, 160)
    return cam


def pray(t, k=1.0):
    """A man kneeling in prayer, his head bowed and both hands raised before his face (k 0..1 brings him into it)."""
    return {"mode": "kneel", "lean": 20 * k, "head": 22 * k + 2 * math.sin(t * 0.6), "hand": (mix(40, 100, k), mix(-262, -424, k)),
            "hand_kind": "open", "rhand": (mix(-30, 76, k), mix(-262, -410, k)), "rhand_kind": "open", "wind": 0.0}


def sohrab_vision(cc, t, x, y, s, raised=1.0):
    """Sohrab on his colt with his mace raised (for a pale vision)."""
    horse(cc, x, y, s, 1, colt(ps(t, 0.0, head=-3, kind="mace", hand=(mix(110, 80, raised), mix(-330, -520, raised)),
                                  ang=mix(20, -30, raised), lean=8), t, "gallop", t * 1.6), t)


# ================================================================== S01 + TITLE (hook)
def p32_s01(an, c, t):
    """Hook + title: inside the green pavilion by lamplight, Rostam (his helmet off) close: 'If I do not come back
    tomorrow... do not weep.' -- 'Take our men home to Zabol... and comfort my mother.' -- the two brothers, Zavareh
    standing before him, head bowed (the title comes up)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][1] + 0.5

    def close():
        PR = {"hand": (mix(90, 150, sstep(L[1][0] + 0.2, L[1][0] + 0.8, lt)), -320), "hand_kind": "open", "rhand": (60, -280),
              "head": 6 + 2 * math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7)}
        zoom = 1.0 + 0.06 * ease(lt / (c1 + 0.4))
        focus = (480, 640)
        cam = Cam(c, focus, zoom)
        tent_in(an, c, t, cam, "ti321", 1470)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 380, 1470, 1.75, 1, PR, t, "rostam_bare")
        an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=175)
        vig(an, c, 170)

    def two():
        lt2 = lt - c1
        PR = {"hand": (120, -330), "hand_kind": "open", "rhand": (60, -280), "head": 8 + 2 * math.sin(t * 0.5)}
        PZ = {"hand": (40, -262), "rhand": (-30, -262), "head": 12 * sstep(0.2, 1.4, lt2) + math.sin(t * 0.6), "wind": 0.3}
        zoom = 1.0 + 0.04 * ease(lt2 / (dur - c1))
        focus = (540, 680)
        cam = Cam(c, focus, zoom)
        tent_in(an, c, t, cam, "ti321b", 1330)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 300, 1330, 1.35, 1, PR, t, "rostam_bare")
                person(cc, 790, 1330, 1.25, -1, PZ, t, ZAVAREH)
        an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=175)
        vig(an, c, 170)

    cuts(c, lt, [(0.0, close), (c1, two)], 0.4)


# ================================================================== S02 night falls
def p32_s02(an, c, t):
    """The field at dusk, the two riders far apart on their way back to their armies: 'Rostam and his son Sohrab had
    fought all day, and neither knew the other.' -- the sky darkens over the plain, the stars come out and the fires of
    both camps brighten: 'Now they parted, and the sky grew dark.' -- Sohrab galloping under the moon: 'Even the heavens
    were amazed at Sohrab...' -- '...as if his horse were made of iron, and he of bronze.' -- in the feast hall of the
    White Fortress Sohrab sits on his throne, Hooman before him: 'Hooman! Since sunrise, the world has been full of war.'
    -- 'Tell me, what did that lion of a rider do to our army?'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3

    def dusk():
        u = ease(clamp(lt / (c1 + 0.4)))
        focus = (540, 800)
        zoom = 1.0 + 0.03 * u
        cam = Cam(c, focus, zoom)
        R31.field31(an, c, t, cam, "f321", 880, 1.0, 0.92, fires=0.6, stars=0.4)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(260, 40, u), 925, 0.28, -1, rakhsh(pr(t, 0.0, head=8, kind="oxmace", hand=(110, -320), ang=20), t, "walk", lt * 1.1), t)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(840, 1050, u), 925, 0.27, 1, colt(ps(t, 0.0, head=8, kind="mace", hand=(110, -320), ang=20), t, "walk",
                                                              lt * 1.1 + 0.5), t)
        an.figures(c, fr, GOLDR, (0, 400, 1080, 1200), alpha=130)
        an.figures(c, fs, COLT, (0, 400, 1080, 1200), alpha=150)
        vig(an, c, 160)

    def falls():
        lt2 = lt - c1
        k = ease(clamp(lt2 / (c2 - c1)))
        focus = (540, 780)
        zoom = 1.0 + 0.04 * k
        cam = Cam(c, focus, zoom)
        R31.field31(an, c, t, cam, "f321b", 880, 1.0, 1.0, fires=mix(0.6, 1.0, k), stars=mix(0.4, 1.0, k), night=mix(0.15, 1.0, k))
        vig(an, c, 165)

    def ride():
        lt3 = lt - c2
        rp = ps(t, 0.0, head=-2, kind="mace", hand=(80, -470), ang=-20, lean=12, wind=1.2)
        ride_moon(an, c, t, lt3, "rm321", rp, 1.0, 520, 1250)

    def hall():
        lt4 = lt - c3
        g = sstep(L[5][0] + 0.2, L[5][0] + 0.8, lt) * (1 - sstep(L[5][1], L[5][1] + 0.6, lt))
        PS = p_sohrab_sit(t, jaw(an, "SOHRAB", t, 8), gesture=g, head=-2)
        PH = p_hooman(t, 0.0, head=6)
        hall_two(an, c, t, lt4, dur - c3, "h321", PS, PH, 0.05)

    cuts(c, lt, [(0.0, dusk), (c1, falls), (c2, ride), (c3, hall)], 0.45)


# ================================================================== S03 Hooman's report, the feast
def p32_s03(an, c, t):
    """Hooman close in the lamplight: 'You ordered the army not to move from its place.' -- a pale vision rises behind
    him, the old rider charging on his great horse, mace raised: 'Then that warrior rode out alone against our whole
    army...' -- '...as if he were drunk, as if this war were made for one man alone.' -- Sohrab close on his throne,
    proud: 'And I killed many men of Iran today. I stained the earth with their blood.' -- the feast hall wide, cups
    raised, musicians, the seat of Zhendeh Razm empty with his cup on it: 'Now, set up a feast! Let the wine wash the
    sorrow from our hearts.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(5)]
    c1 = L[3][0] - 0.3
    c2 = L[4][0] - 0.3

    def hooman():
        g = sstep(L[1][0], L[1][0] + 0.6, lt) * (1 - sstep(L[2][1], L[2][1] + 0.6, lt))
        vis = sstep(L[1][0] + 0.3, L[1][0] + 1.6, lt) * (1 - sstep(c1 - 0.8, c1, lt))
        PH = p_hooman(t, jaw(an, "HOOMAN", t, 8), g, head=-2)

        def setfn(an_, c_, t_, cam_, k_):
            Y.fort_hall(an_, c_, t_, cam_, k_, 1600, 520)
            V.vision(c_, cam_, vis, lambda cc: horse(cc, 330, 900, 0.5, 1, rakhsh(pr(t, 0.0, head=-2, kind="oxmace", hand=(80, -480), ang=-20, lean=10,
                                                                                    wind=1.2), t, "gallop", t * 2.0), t),
                     (255, 214, 160), 0.3, 3.5)
        Y.single(an, c, t, lt, c1 + 0.4, "h322", setfn, [(720, 1600, 1.75, -1, PH, HOOMAN, "")], LAMP, 0.05, (640, 640))

    def proud():
        lt2 = lt - c1
        PS = p_sohrab_sit(t, jaw(an, "SOHRAB", t, 8), gesture=sstep(L[3][0] + 0.4, L[3][0] + 1.0, lt), head=-4)
        Y.sohrab_throne(an, c, t, lt2, c2 - c1 + 0.4, "h322b", PS, 0.06, frame=0.0)

    def feast():
        lt3 = lt - c2
        cup = sstep(L[4][0] + 0.2, L[4][0] + 0.9, lt)
        PS = Y.pose_s(t, jaw(an, "SOHRAB", t, 8), cup)
        PH = Y.pose_h(t, 0.0, sstep(L[4][0] + 0.8, L[4][0] + 1.6, lt))
        PB = Y.pose_b(t, sstep(L[4][0] + 1.0, L[4][0] + 1.8, lt))
        Y.feast_wide(an, c, t, lt3, dur - c2, "h322c", PS, Y.pose_z(t), PH, PB, 0.05, zhendeh=False)

    cuts(c, lt, [(0.0, hooman), (c1, proud), (c2, feast)], 0.4)


# ================================================================== S04 Rostam and Giv
def tus_vision(cc, t, lt, x=560, y=640, s=0.5, k0=0.0):
    """Giv's account as a vision: Sohrab on his colt swings his mace at Tus, who rides at him with a spear; Tus's helmet
    flies off and he turns his horse away."""
    sw = R30.strike(lt, k0 + 1.4, 0.35, 0.6)
    hit = lt > k0 + 1.4
    sx = mix(x - 260 * s / 0.5, x - 120 * s / 0.5, ease(clamp((lt - k0) / 1.4)))
    horse(cc, sx, y, s, 1, colt(ps(t, 0.0, head=-3, kind="mace", hand=(mix(80, 160, sw), mix(-500, -340, sw)), ang=mix(-30, 70, sw), lean=8), t,
                                "gallop" if lt < k0 + 1.4 else "stand", t * 2.2), t)
    turn = hit and lt > k0 + 2.2
    tp = {"hand_kind": "lance", "lance": 60, "hand": (100, -330), "head": -10 if hit else 2, "lean": -10 if hit else 4}
    horse(cc, x + 160 * s / 0.5 + (60 * s / 0.5 * (lt - k0 - 2.2) if turn else 0), y, s * 0.96, 1 if turn else -1,
          {"gait": "gallop" if turn else ("rear" if hit else "stand"), "rear": 24 if hit and not turn else 0, "phase": t * 2.2,
           "saddle": True, "rider": TUS, "rider_pose": tp}, t)
    if hit:
        u = clamp((lt - k0 - 1.4) / 1.2)
        hx = x + 120 * s / 0.5 + 200 * s * u
        hy = y - 640 * s - 420 * s * u + 900 * s * u * u
        cc.save()
        cc.translate(hx, hy)
        cc.rotate(300 * u)
        fillp(cc, spath([(-30 * s, 0, 0), (-28 * s, -30 * s), (0, -52 * s), (28 * s, -30 * s), (30 * s, 0, 0)]))
        cc.restore()


def p32_s04(an, c, t):
    """At the edge of the Iranian camp by a fire, Rostam (still in his helmet) asks Giv: 'Giv... how did this Sohrab
    fight today?' -- 'We have never seen anything like it.' -- a pale vision over the fire: Sohrab charging into the
    army: 'He rode into the heart of the army, looking for Tus.' -- his mace meets Tus, the helmet flies from Tus's head:
    'One blow of his mace, and the helmet flew from Tus's head.' -- Giv close: 'No one could stand against him... no one
    but you.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(5)]
    c2 = L[4][0] - 0.3

    def two():
        vis = sstep(L[2][0] - 0.2, L[2][0] + 1.0, lt) * (1 - sstep(c2 - 0.6, c2, lt))
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 8, "rhand": (-30, -262), "head": 2 + math.sin(t * 0.6) + 4 * vis,
              "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.5}
        g = sstep(L[1][0], L[1][0] + 0.5, lt) * (1 - sstep(L[3][1], L[3][1] + 0.5, lt))
        PG = {"hand": (mix(40, 150, g), mix(-262, -400, g)), "hand_kind": "open" if g > 0.3 else "fist", "rhand": (-30, -262),
              "head": 2 + math.sin(t * 0.7), "jaw": jaw(an, "GIV", t, 8), "wind": 0.5}

        def setfn(an_, c_, t_, cam_, k_):
            Z26.giv_watch(an_, c_, t_, cam_, k_, 1330)
            V.vision(c_, cam_, vis, lambda cc: tus_vision(cc, t, lt - L[2][0], 560, 600, 0.42, 0.6), (255, 214, 160), 0.3, 3.5)
        cam = Y.single(an, c, t, lt, c2 + 0.4, "g324", setfn, [(280, 1330, 1.3, 1, PR, "rostam", ""), (810, 1330, 1.25, -1, PG, GIV, "")],
                       FIRE, 0.04, (540, 700))
        with cam(1.0):
            S.campfire(c, 545, 1340, 0.8, t, get(an, "sp32", Y.sparks_list))

    def giv():
        lt2 = lt - c2
        PG = {"hand": (mix(40, 120, sstep(L[4][0] + 1.6, L[4][0] + 2.2, lt)), mix(-262, -330, sstep(L[4][0] + 1.6, L[4][0] + 2.2, lt))),
              "hand_kind": "open", "rhand": (-30, -262), "head": 4 + math.sin(t * 0.7), "jaw": jaw(an, "GIV", t, 8), "wind": 0.5}

        def setfn(an_, c_, t_, cam_, k_):
            Z26.giv_watch(an_, c_, t_, cam_, k_, 1330)
        Y.single(an, c, t, lt2, dur - c2, "g324b", setfn, [(700, 1600, 1.75, -1, PG, GIV, "")], FIRE, 0.06, (620, 640))

    cuts(c, lt, [(0.0, two), (c2, giv)], 0.4)


# ================================================================== S05 Rostam and Kavus
def p32_s05(an, c, t):
    """Before the king's tent at night: Rostam walks to Kavus, who sits on his throne, and sits on a bench at his side:
    'Then Rostam went to King Kavus, and the king sat him at his side.' -- Rostam close, his hand rising, a pale giant
    Sohrab among the stars behind him: 'No one has ever seen such a boy. His head reaches the stars.' -- his fist closes
    on an unseen belt: 'I seized his belt to throw him down, as I have thrown so many...' -- the two, low under the verse
    card, the wind blowing dust past ('...a mountain may shake in the wind, but he did not move in his saddle.') --
    Rostam close, looking up: 'Tomorrow we must wrestle. Who will win? Only God knows.' -- Kavus close: 'Then tonight I
    will pray to Him... with my face in the dust.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 2.2
    c4 = L[4][0] - 0.3
    c5 = L[5][0] - 0.3

    def PK_(jw=0.0, g=0.0, head=0.0):
        return {"hand": (mix(110, 170, g), mix(-300, -360, g)), "hand_kind": "open", "rhand": (60, -280), "head": 2 + head + math.sin(t * 0.6),
                "jaw": jw}

    def PR_(jw=0.0, hand=(110, -300), kind="fist", head=0.0):
        return {"hand": hand, "hand_kind": kind, "rhand": (60, -280), "head": 2 + head + 1.5 * math.sin(t * 0.5), "jaw": jw}

    def arrive():
        sit = sstep(2.6, 3.2, lt)
        walk = clamp(lt / 2.6)
        beckon = sstep(1.4, 2.0, lt) * (1 - sstep(3.4, 4.0, lt))
        PK = PK_(0.0, beckon)
        PRW = {"mode": "walk" if walk < 1 else "stand", "phase": lt * 4.4, "stride": 18, "hand_kind": "oxmace", "hand": (110, -330),
               "mace": 8, "rhand": (-30, -262), "head": 3, "wind": 0.5}

        def standing():
            seat_two(an, c, t, lt, c1 + 0.4, "ks325", None, PK, 0.04, rostam_sits=False, PRW=PRW, rwx=mix(-120, 260, ease(walk)))

        def sitting():
            seat_two(an, c, t, lt, c1 + 0.4, "ks325", PR_(0.0, (110, -300)), PK, 0.04)
        Y.xfade(c, sit, standing, sitting)

    def stars():
        lt2 = lt - c1
        up = sstep(L[1][0] + 2.0, L[1][0] + 2.6, lt)
        vis = sstep(L[1][0] + 1.6, L[1][0] + 3.0, lt)

        def before(c_, cam_):
            V.vision(c_, cam_, 0.75 * vis, lambda cc: person(cc, 700, 1080, 1.3, -1, {"hand_kind": "lance", "lance": -4, "hand": (100, -330),
                                                                                    "rhand": (-30, -262), "head": -2, "wind": 0.8}, t, "sohrab"),
                     (196, 204, 255), 0.25, 4.0)
        seat_two(an, c, t, lt2, c2 - c1 + 0.4, "ks325b", PR_(jaw(an, "ROSTAM", t, 7), (mix(110, 120, up), mix(-300, -560, up)), "open",
                                                           -6 * up), PK_(), 0.05, (300, 760), 0.75, before=before)

    def belt():
        lt3 = lt - c2
        grab = sstep(L[2][0] + 0.4, L[2][0] + 0.9, lt)
        pull = sstep(L[2][0] + 1.4, L[2][0] + 2.2, lt)
        PR = PR_(jaw(an, "ROSTAM", t, 7), (mix(120, 90, pull) + 3 * pull * math.sin(t * 30), mix(-340, -320, pull)),
                 "fist" if grab > 0.5 else "open", 4 * pull)
        seat_two(an, c, t, lt3, c3 - c2 + 0.4, "ks325c", PR, PK_(), 0.05, (300, 760), 0.75)

    def wind():
        lt4 = lt - c3
        PR = PR_(jaw(an, "ROSTAM", t, 7), (120, -330), "open", 2)
        PK = PK_(0.0, 0.0, 6 * sstep(1.0, 3.0, lt4))

        def before(c_, cam_):
            S.lin(c_, 0, 860, [(0, (4, 4, 16, 190)), (0.75, (4, 4, 16, 120)), (1, (4, 4, 16, 0))], (-10, -10, W + 10, 860))
            with cam_(0.6):
                for k in range(6):
                    u = ((lt4 * 0.5 + k / 6) % 1.0)
                    S.dust(c_, -200 + u * 1500, 980 + 40 * math.sin(k * 1.7), 90 + 40 * u, t, (150, 130, 150), 70 * math.sin(u * math.pi), k + 70)
        seat_two(an, c, t, lt4, c4 - c3 + 0.4, "ks325d", PR, PK, 0.04, (540, 760), gy=1270, before=before, bx=1180)

    def wrestle():
        lt5 = lt - c4
        PR = PR_(jaw(an, "ROSTAM", t, 7), (mix(110, 140, sstep(L[4][0] + 1.0, L[4][0] + 1.6, lt)), -330), "open",
                 -6 * sstep(L[4][0] + 2.2, L[4][0] + 3.0, lt))
        seat_two(an, c, t, lt5, c5 - c4 + 0.4, "ks325e", PR, PK_(), 0.05, (300, 760), 0.75)

    def kavus():
        lt6 = lt - c5
        PK = PK_(jaw(an, "KAVUS", t, 8), sstep(L[5][0] + 0.4, L[5][0] + 1.0, lt), 6 * sstep(L[5][0] + 1.6, L[5][0] + 2.6, lt))
        seat_two(an, c, t, lt6, dur - c5, "ks325f", PR_(), PK, 0.05, (790, 760), 0.75)

    cuts(c, lt, [(0.0, arrive), (c1, stars), (c2, belt), (c3, wind), (c4, wrestle), (c5, kavus)], 0.4)


# ================================================================== S06 Rostam and Zavareh
def p32_s06(an, c, t):
    """Kavus kneels before his tent under the stars, bowed to the ground in prayer -- outside the green pavilion Rostam
    walks to his tent, Zavareh hurrying to him: 'Rostam returned to his tent, full of worry. His brother Zavareh came to
    him.' -- inside by the lamp, Zavareh close: 'Brother... how did it go today?' -- the brothers, Rostam seated (his
    helmet off), Zavareh standing: 'At dawn I fight the young Turk again. Bring my army, my banner and my throne.' --
    'If I win, I will come back quickly.' -- Rostam close: 'If not... do not weep, and do not fight. Go home to Zabol, to
    our father.' -- the two, low under the verse card, Zavareh's head bowed ('Comfort my mother's heart. This is the fate
    God has written for me.') -- Rostam close by the lamp: 'No one stays in this world forever... young or old.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(7)]
    c0 = 2.6
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c4 = L[4][0] - 0.3
    c5 = L[5][0] - 2.2
    c6 = L[6][0] - 0.3

    def prayer():
        k = sstep(0.2, 1.6, lt)

        def setfn(an_, c_, t_, cam_, k_):
            Y.royal_tent(an_, c_, t_, cam_, k_, gy=1150)
        Y.single(an, c, t, lt, c0 + 0.4, "pk326", setfn, [(420, 1100, 1.4, 1, pray(t, k), "kavus", "")], FIRE, 0.05, (540, 720))

    def outside():
        lt2 = lt - c0
        wr = clamp(lt2 / 2.4)
        wz = clamp((lt2 - 0.6) / 1.8)
        PR = {"mode": "walk" if wr < 1 else "stand", "phase": lt2 * 4.0, "stride": 16, "hand_kind": "oxmace", "hand": (110, -330), "mace": 8,
              "rhand": (-30, -262), "head": 6, "wind": 0.5}
        PZ = {"mode": "walk" if wz < 1 else "stand", "phase": lt2 * 5.0, "stride": 22, "hand": (mix(60, 130, sstep(2.2, 2.8, lt2)), -330),
              "hand_kind": "open", "rhand": (-30, -262), "head": 4, "lean": 6 * (wz < 1), "wind": 0.5}

        def setfn(an_, c_, t_, cam_, k_):
            green_night(an_, c_, t_, cam_, k_, 1330)
        Y.single(an, c, t, lt2, c1 - c0 + 0.4, "gn326", setfn, [(mix(-100, 330, ease(wr)), 1330, 1.25, 1, PR, "rostam", ""),
                                                              (mix(1180, 780, ease(wz)), 1330, 1.2, -1, PZ, ZAVAREH, "")],
                 FIRE, 0.04, (540, 720))
        cam = Cam(c, (540, 720), 1.0 + 0.04 * ease(lt2 / (c1 - c0 + 0.4)))
        with cam(1.0):
            S.campfire(c, 560, 1345, 0.75, t, get(an, "sp32", Y.sparks_list))

    def zav():
        lt3 = lt - c1
        PZ = {"hand": (40, -262), "rhand": (-30, -262), "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "ZAVAREH", t, 8), "wind": 0.3}

        def setfn(an_, c_, t_, cam_, k_):
            tent_in(an_, c_, t_, cam_, k_, 1600, dx=300)
        Y.single(an, c, t, lt3, c2 - c1 + 0.4, "ti326", setfn, [(700, 1600, 1.75, -1, PZ, ZAVAREH, "")], LAMP, 0.06, (620, 640))

    def brothers(lt_, d_, key, gy=1330, bow=0.0, jr=True):
        point = sstep(L[2][0] + 2.0, L[2][0] + 2.6, lt) * (1 - sstep(L[2][1], L[2][1] + 0.6, lt))
        PR = {"hand": (mix(110, 170, point), mix(-320, -420, point)), "hand_kind": "open", "rhand": (60, -280),
              "head": 6 - 4 * point + 2 * math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7) if jr else 0.0}
        PZ = {"hand": (40, -262), "rhand": (-30, -262), "head": 6 + 14 * bow + math.sin(t * 0.6), "wind": 0.3}
        zoom = 1.0 + 0.04 * ease(lt_ / d_)
        focus = (540, 700)
        cam = Cam(c, focus, zoom)
        tent_in(an, c, t, cam, key, gy)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 300, gy, 1.35, 1, PR, t, "rostam_bare")
                person(cc, 790, gy, 1.25, -1, PZ, t, ZAVAREH)
        an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=175)
        vig(an, c, 170)

    def ifnot():
        lt5 = lt - c4
        PR = {"hand": (mix(100, 150, sstep(L[4][0] + 0.2, L[4][0] + 0.8, lt)), -330), "hand_kind": "open", "rhand": (60, -280),
              "head": 8 + 2 * math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 7)}
        zoom = 1.0 + 0.06 * ease(lt5 / (c5 - c4 + 0.4))
        focus = (480, 640)
        cam = Cam(c, focus, zoom)
        tent_in(an, c, t, cam, "ti326c", 1470)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 380, 1470, 1.75, 1, PR, t, "rostam_bare")
        an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=175)
        vig(an, c, 170)

    def forever():
        lt7 = lt - c6
        PR = {"hand": (110, -320), "hand_kind": "open", "rhand": (60, -280), "head": 2 - 4 * sstep(L[6][0], L[6][0] + 1.0, lt) + 2 * math.sin(t * 0.5),
              "jaw": jaw(an, "ROSTAM", t, 7)}
        zoom = 1.0 + 0.07 * ease(lt7 / (dur - c6))
        focus = (480, 640)
        cam = Cam(c, focus, zoom)
        tent_in(an, c, t, cam, "ti326e", 1470, 0.85)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 380, 1470, 1.75, 1, PR, t, "rostam_bare")
        an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=175)
        vig(an, c, 175)

    cuts(c, lt, [(0.0, prayer), (c0, outside), (c1, zav), (c2, lambda: brothers(lt - c2, c4 - c2 + 0.4, "ti326b")), (c4, ifnot),
                 (c5, lambda: brothers(lt - c5, c6 - c5 + 0.4, "ti326d", 1420, sstep(c5 + 0.4, c5 + 1.6, lt), False)), (c6, forever)], 0.4)


# ================================================================== S07 + END the night passes
def p32_s07(an, c, t):
    """In the feast hall, late: Sohrab talks with Hooman by the low lamps, then sleeps on his throne as the lamps burn
    down: 'In the camp of Turan, Sohrab talked half the night... and slept the other half.' -- the moonlit field between
    the two camps, their fires burning low, the sky paling over the hills: 'When the sun rose, father and son would meet
    again...' (END: the shot goes on toward dawn)"""
    lt = t - an.start["S07"]
    dur = an.end["END"] - an.start["S07"]
    L = [LN(P, "S07", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    mid = L[0][0] + 2.6

    def hall():
        def talk():
            PS = p_sohrab_sit(t, 6 * (0.5 + 0.5 * math.sin(t * 9)) * (0.5 + 0.5 * math.sin(t * 2.3)), sstep(0.4, 1.0, lt), head=-2)
            hall_two(an, c, t, lt, c1 + 0.4, "h327", PS, p_hooman(t, 0.0, 0.0, 6), 0.03, lamps=0.75)

        def sleep():
            PS = {"hand": (80, -270), "hand_kind": "fist", "rhand": (40, -270), "head": 24 + 1.5 * math.sin(t * 0.8), "lean": 10}
            zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
            focus = (420, 700)
            cam = Cam(c, focus, zoom)
            Y.fort_hall(an, c, t, cam, "h327b", 1290, 560, 0.35)

            def figs(cc):
                with Cam(cc, focus, zoom)(1.0):
                    Y.sit_low(cc, 330, 1290, 1.45, 1, PS, t, "sohrab")
            an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=110)
            c.drawRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10), paint(C(4, 4, 14, 110)))
            vig(an, c, 175)
        Y.xfade(c, sstep(mid, mid + 0.8, lt), talk, sleep)

    def field():
        lt2 = lt - c1
        d2 = dur - c1
        focus = (540, 800)
        zoom = 1.0 + 0.05 * ease(lt2 / d2)
        cam = Cam(c, focus, zoom)
        R31.field31(an, c, t, cam, "f327", 880, 1.0, 1.0, fires=mix(1.0, 0.55, clamp(lt2 / d2)), stars=1.0, night=1.0,
                    dawn=0.55 * sstep(1.0, d2, lt2))
        vig(an, c, 165)

    cuts(c, lt, [(0.0, hall), (c1, field)], 0.5)


P32 = {"S01": p32_s01, "TITLE": p32_s01, "S02": p32_s02, "S03": p32_s03, "S04": p32_s04, "S05": p32_s05, "S06": p32_s06,
       "S07": p32_s07, "END": p32_s07}
SHIFT32 = {}

register(P32, SHIFT32)
