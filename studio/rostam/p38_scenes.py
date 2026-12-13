"""Part 38 (Too Late; row 19 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p37_scenes (and through it parts 15-36's helpers) and registers part 38's shots.
New here, to reuse: court38() (Kavus on his throne before his tent at night, the nobles standing before him), NIGHT (the
field under the moon for field37/down37), stream_night() (the stream under the moon: the bright water behind a body on
the near bank), robe() (a gold-embroidered robe spread on the bank), on_robe() (Sohrab lying on the robe by the water,
Rostam kneeling at his side), close38() (a rider close on a standing horse, any light), bitter_tree() (a tree with thorny
fruit, for a pale vision), ZAL / RUDABEH looks (Rostam's father and mother, as pale visions). The night runs on from part
37's afterglow (Gudarz rides to the king) to full moonlight. Line timings come from p38/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p11_scenes as P11
import p25_scenes as Y
import p28_scenes as V
import p29_scenes as R
import p32_scenes as R32
import p33_scenes as Q
import p34_scenes as Q34
import p35_scenes as F
import p36_scenes as G
import p37_scenes as Z
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, ground, reed_list
from p05_scenes import register
from p07_scenes import LN, gem, seated
from p11_scenes import COLT
from p13_scenes import cuts

GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, F.colt
pr, ps = Z.pr, Z.ps
P = "p38"
GUDARZ, TUS, GIV = Z.GUDARZ, Z.TUS, Z.K.GIV
DUSKR, FIRE = Z.DUSKR, Z.FIRE
MOONR = (214, 206, 236)                                   # moonlight rim
NIGHT = (1.0, 1.0, 0.8, 0.72)                             # field37 under the moon: (dusk, fires, stars, night)
SUNSET = (0.3, 0.0, 0.0, 0.0)
GY, RX, RS, SX, SS = G.GY, G.RX, G.RS, G.SX, G.SS
BOX = (0, 0, 1080, 1700)
ZAL = dict(LOOKS["rostam_robe"], b=1.04, heavy=False, cape=True)       # Zal, Rostam's father (white-haired, in a robe)
RUDABEH = dict(LOOKS["tahmineh"], b=0.88)                               # Rudabeh, Rostam's mother
MESS = dict(LOOKS["warrior_ir"], cape=False, b=1.0)                     # the rider who brings the news


# ------------------------------------------------------------------ sets
def tent_set(an, c, t, cam, key):
    Y.royal_tent(an, c, t, cam, key)


def court38(an, c, t, lt, dur, key, PK, nobles, zk=0.05, focus=(540, 700), zoom0=0.0, kx=790, gy=1180, ks=1.0, before=None,
            after=None):
    """Kavus on his throne (right, facing left) before his tent at night, the nobles standing before him at the left
    (nobles = [(x, s, P, look)] on the same ground), a fire between them."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Y.royal_tent(an, c, t, cam, key, gy=gy)
    if before:
        before(c, cam)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("k:")
            P11.sit_throne(cc, kx, gy, ks, -1, PK, t, "kavus")
            tag("")
            for j, (x, s, P_, look) in enumerate(nobles):
                tag("n%d:" % j)
                person(cc, x, gy, s, 1, P_, t, look)
            tag("")
    an.figures(c, figs, FIRE, (0, 0, 1080, 1700), alpha=175, anchors=True)
    with cam(1.0):
        S.campfire(c, 600, gy + 10, 0.7, t, get(an, "sp32", Y.sparks_list))
    if after:
        after(c, cam)
    vig(an, c, 160)
    return cam


def stream_night(an, c, t, cam, key, gy=720, moon=(800, 330)):
    """The stream under the moon: the night sky with stars, dark ridges, the bright moonlit water between gy + 40 and
    gy + 150 (a body on the near bank at gy + 160 lies against it), the dark near bank and reeds at the right."""
    S.lin(c, 0, gy + 40, [(0, (6, 8, 26)), (0.55, (22, 28, 66)), (1, (78, 70, 112))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(170, gy - 60, 381)).draw(c, t, 0.95, gy - 60)
        S.glow(c, moon[0], moon[1], 260, (200, 210, 255), 60)
        S.moon(c, moon[0], moon[1], 44)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 90, 46, 382, 8, 4, 0.4),
                                      S.make_ridge(-600, 1700, gy - 36, 14, 383)))
    with cam(0.25):
        S.ridge(c, rg[0], (42, 42, 80))
    with cam(0.45):
        S.ridge(c, rg[1], (32, 30, 56))
    with cam(0.8):
        ground(c, gy, (62, 56, 76), (22, 18, 28))
        S.water(c, gy + 40, gy + 150, t, (176, 182, 220), (96, 100, 146), (240, 244, 255))
        ground(c, gy + 150, (70, 58, 64), (14, 10, 14))
    with cam(1.0):
        S.reeds(c, get(an, key + "rd", lambda: reed_list(384, 24, 860, 1320, gy + 170, 120, 240)), t, INK, 0.3)


def robe(c, x0, x1, y, a=1.0):
    """A gold-embroidered robe spread on the bank (world, drawn under cam(1.0)): a pale band with a patterned border."""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - 14), skia.Point(0, y + 16)],
                                               [C(250, 226, 170, int(255 * a)), C(196, 150, 92, int(255 * a))]))
    c.drawPath(spath([(x0 - 20, y + 16, 0), (x0, y - 12), (mix(x0, x1, 0.5), y - 16), (x1, y - 12), (x1 + 24, y + 16, 0)]), p)
    dot = paint(C(150, 40, 36, int(200 * a)))
    for k in range(int((x1 - x0) / 26)):
        c.drawCircle(x0 + 13 + 26 * k, y + 6, 3.0, dot)


def on_robe(an, c, t, PS, PR, zoom, focus, key, before=None, after=None, rx=None, people=(), gem_a=1.0, sx=380, gy=880):
    """Sohrab lying on the robe by the moonlit water (head to the right), Rostam kneeling at his side (PR None: alone)."""
    rx = sx + 150 if rx is None else rx
    cam = Cam(c, focus, zoom)
    stream_night(an, c, t, cam, key, gy - 160)
    with cam(1.0):
        robe(c, sx - 40, sx + 520, gy + 6)
    if before:
        before(c, cam)

    def fs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("s:")
            person(cc, sx, gy, SS, -1, PS, t, "sohrab")
            tag("")

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, rx, gy, RS, 1, PR, t, "rostam")
            tag("")

    def fp(cc, e):
        x, y, s, face, P_, look, nm, rim = e
        with Cam(cc, focus, zoom)(1.0):
            tag(nm)
            person(cc, x, y, s, face, P_, t, look)
            tag("")
    ANCH.clear()
    Pen.mode = "anchor"
    fs(c)
    if PR is not None:
        fr(c)
    Pen.mode = "fill"
    for e in people:
        an.figures(c, lambda cc, e=e: fp(cc, e), e[7], BOX, alpha=165)
    an.figures(c, fs, COLT, BOX, alpha=200)
    p = A("s:hand_up")
    if p and gem_a > 0.01:
        gem(c, p[0], p[1], 6.5 * zoom, t, gem_a, 2.0, 0.9)
    if PR is not None:
        an.figures(c, fr, GOLDR, BOX, alpha=185)
    if after:
        after(c, cam)
    vig(an, c, 160)
    return cam


def close38(an, c, t, lt, dur, key, hp, x=380, y=1420, s=1.2, face=1, rim=GOLDR, lg=NIGHT, zk=0.06, focus=(540, 620),
            gy=1100, before=None, after=None, anchors=False, people=()):
    """A rider close on a standing horse (hp = the horse's pose with its rider) on field37 in any light; people stand
    on foot in their own passes."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    Z.field37(an, c, t, cam, key, gy, lg)
    if before:
        before(c, cam)
    for (px, py, ps_, pf, P_, look, rimp) in people:
        def fp(cc, px=px, py=py, ps_=ps_, pf=pf, P_=P_, look=look):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, px, py, ps_, pf, P_, t, look)
        an.figures(c, fp, rimp, BOX, alpha=175)

    def figs(cc):
        if hp is not None:
            with Cam(cc, focus, zoom)(1.0):
                tag("c:")
                horse(cc, x, y, s, face, hp, t)
                tag("")
    an.figures(c, figs, rim, BOX, alpha=185, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, 155)
    return cam


def bitter_tree(cv, t, x, y, s):
    """A crooked tree heavy with thorny fruit (for a pale vision)."""
    S.tree(cv, x, y, s, t, "citron", 0.3, 9, INK, [(-80, -300), (-20, -360), (40, -270), (70, -326), (-110, -250)])
    pt = anim.ink()
    for (fx, fy) in ((-80, -300), (-20, -360), (40, -270), (70, -326), (-110, -250)):
        cx, cy = x + fx * s, y + fy * s
        for k in range(6):
            a = k / 6 * math.tau
            cv.drawPath(ppath([(cx + 9 * s * math.cos(a + 0.3), cy + 9 * s * math.sin(a + 0.3)),
                               (cx + 26 * s * math.cos(a), cy + 26 * s * math.sin(a)),
                               (cx + 9 * s * math.cos(a - 0.3), cy + 9 * s * math.sin(a - 0.3))]), pt)


def pale_sun_moon(c, cam, a, t, k=0.3):
    """A pale sun at the right and a pale moon at the left, in the sky."""
    if a <= 0.01:
        return
    with cam(k):
        c.saveLayerAlpha(None, int(200 * a))
        S.sun(c, 860, 520, 60, (255, 240, 210), (255, 200, 150), 300, 110)
        S.moon(c, 220, 520, 34, (246, 240, 226), (190, 180, 210))
        c.restore()


def kneel_p(t, lean=18.0, head=16.0, hand=(110, -300), kind="fist", rhand=(70, -290), rkind="fist", jw=0.0):
    """A person kneeling on the ground (hand targets in his own kneeling frame, as F.kreach)."""
    return {"mode": "kneel", "lean": lean, "head": head + 1.5 * math.sin(t * 0.7), "jaw": jw, "wind": 0.5,
            "hand": F.kreach(hand, lean), "hand_kind": kind, "rhand": F.kreach(rhand, lean), "rhand_kind": rkind}


def pk(t, jw=0.0, g=0.0, head=0.0, hand=None, kind="open"):
    """Kavus sitting on his throne: g 0..1 opens his front hand."""
    return {"hand": hand or (mix(110, 170, g), mix(-300, -360, g)), "hand_kind": kind, "rhand": (60, -280),
            "head": 2 + head + math.sin(t * 0.6), "jaw": jw}


# ================================================================== S01 + TITLE (hook)
def p38_s01(an, c, t):
    """Hook + title: before the king's tent at night, Gudarz pleads with open hands: 'My king... the boy is dying!' --
    Kavus close by the glowing door of his tent; his hand cuts the air and he turns his head away: 'The antidote? For
    that boy? Never!' (the title comes up over him)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][0] - 0.25

    def plead():
        k = sstep(0.1, 0.7, lt)
        PG = {"hand": (mix(60, 170, k), mix(-300, -400, k)), "hand_kind": "open", "rhand": (mix(-30, 120, k), mix(-262, -380, k)),
              "rhand_kind": "open", "head": 4 + math.sin(t * 0.7), "lean": 8 * k, "jaw": jaw(an, "GUDARZ", t, 8), "wind": 0.6}
        PK = {"hand": (60, -300), "hand_kind": "fist", "rhand": (-30, -262), "head": 2 + math.sin(t * 0.6), "wind": 0.6}
        Y.tent_two(an, c, t, lt, c1 + 0.4, "k381", PG, PK, look_r=GUDARZ)

    def never():
        l = lt - c1
        cut = sstep(L[1][1] - c1 - 1.0, L[1][1] - c1 - 0.6, l)
        PK = {"hand": (mix(90, 240, cut), mix(-390, -330, cut)), "hand_kind": "open", "rhand": (-30, -262),
              "head": mix(-4, 12, cut) + math.sin(t * 0.6), "lean": mix(0, -5, cut), "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}
        Y.single(an, c, t, l, dur - c1, "k381b", tent_set, [(700, 1600, 1.75, -1, PK, "kavus", "")], FIRE, 0.06, (620, 640))

    cuts(c, lt, [(0.0, plead), (c1, never)], 0.3)


# ================================================================== S02 recap; Gudarz rides
def p38_s02(an, c, t):
    """A memory at sunset: Rostam on Sohrab's chest, the dagger high: 'Rostam had struck down his own son, Sohrab... not
    knowing who he was.' -- the jewel blazing on Sohrab's arm, Rostam's hands at his chest, Tahmineh's pale vision in
    the sky: 'He knew him only when he saw the jewel on his arm... the jewel he had given Tahmineh.' -- Gudarz gallops
    through the night: 'Now Sohrab lay dying, and Gudarz rode through the night to King Kavus, to ask for the
    antidote.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def stab():
        up = sstep(0.3, 1.6, lt)
        PS = Q34.down(t, beg=0.4 * (1 - up), lift=0.4, turn=0.3)
        PR = Q34.knee(t, up, lean=0.3 * up, dagger=True, look=0.6)

        def after(c_, cam_):
            Q34.glint(c_, A("r:tip"), t, sstep(1.4, 2.2, lt) * (0.6 + 0.4 * math.sin(t * 5)))
        F.two_down(an, c, t, PS, PR, 1.2 + 0.05 * ease(lt / (c1 + 0.4)), focus=(560, 540), key="f382", warm=0.9, dusk=0.2,
                   after=after)

    def jewel():
        l = lt - c1
        g = sstep(0.2, 1.0, l)
        a = sstep(2.2, 3.4, l)
        PS = G.dying(t, lift=0.3, turn=-0.4, chest=0.0, hand=(150, -430))
        PR = G.beside(t, 34, 26, G.s_pt(*G.CHEST), G.s_pt(340, 60))

        def before(c_, cam_):
            G.vis(c_, cam_, a, lambda cv: G.weeping(cv, t, 830, 650, 0.36, -1), 830, 540, 200)

        def after(c_, cam_):
            p = A("s:hand_up")
            if p:
                gem(c_, p[0], p[1], 13, t, g, 2.0, 1.4)
        F.two_down(an, c, t, PS, PR, 1.5 + 0.05 * ease(l / (c2 - c1 + 0.4)), focus=(620, 880), key="f382b", warm=0.95,
                   dusk=0.3, rx=RX, ry=0, before=before, after=after)

    def ride():
        l = lt - c2
        rp = Z.rider_pose(t, 0.0, -2, (100, -330), "fist", lean=12)
        Z.ride37(an, c, t, l, "r382", GUDARZ, rp, (1.0, 0.6, 0.85, 0.7), -1, 1.0, 560, 1250, 600)

    cuts(c, lt, [(0.0, stab), (c1, jewel), (c2, ride)], 0.35)


# ================================================================== S03 Gudarz before the king
def p38_s03(an, c, t):
    """Before the king's tent at night, Gudarz bows to Kavus: 'My king! Rostam has wounded his own son, without knowing
    him.' -- Gudarz close, his hand on his heart: 'He says: if you remember anything I have done for you, share my pain
    now.' -- the two, a golden cup kindling in the smoke over the fire: 'He begs you: send the antidote from your
    treasury, now... with a cup of wine.' (Kavus looks away)."""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def bow():
        b = sstep(0.0, 0.8, lt) * (1 - sstep(1.6, 2.4, lt))
        PG = {"hand": (mix(40, 150, 1 - b), mix(-262, -380, 1 - b)), "hand_kind": "open", "rhand": (-30, -262), "head": 4 + 18 * b,
              "lean": 16 * b, "jaw": jaw(an, "GUDARZ", t, 8), "wind": 0.6}
        PK = {"hand": (60, -300), "hand_kind": "fist", "rhand": (-30, -262), "head": 6 + math.sin(t * 0.6), "wind": 0.6}
        Y.tent_two(an, c, t, lt, c1 + 0.4, "k383", PG, PK, look_r=GUDARZ)

    def plea():
        l = lt - c1
        PG = {"hand": (70, -400), "hand_kind": "open", "rhand": (-30, -262), "head": 2 + math.sin(t * 0.7),
              "jaw": jaw(an, "GUDARZ", t, 8), "wind": 0.6}
        Y.single(an, c, t, l, c2 - c1 + 0.4, "k383b", tent_set, [(380, 1600, 1.75, 1, PG, GUDARZ, "")], FIRE, 0.06, (460, 640))

    def cup():
        l = lt - c2
        a = sstep(0.8, 2.2, l)
        away = sstep(2.6, 3.8, l)
        PG = {"hand": (150, -380), "hand_kind": "open", "rhand": (100, -360), "rhand_kind": "open", "head": 2 + math.sin(t * 0.7),
              "jaw": jaw(an, "GUDARZ", t, 8), "lean": 6, "wind": 0.6}
        PK = {"hand": (60, -300), "hand_kind": "fist", "rhand": (-30, -262), "head": 4 + 14 * away + math.sin(t * 0.6),
              "lean": -3 * away, "wind": 0.6}
        cam = Y.tent_two(an, c, t, l, dur - c2, "k383c", PG, PK, look_r=GUDARZ)
        with cam(1.0):
            Z.cup_vision(c, 545, 830, 0.7, a, t)

    cuts(c, lt, [(0.0, bow), (c1, plea), (c2, cup)], 0.35)


# ================================================================== S04 the king's answer
def sohrab_ride(cv, t, x, y, s):
    """Sohrab on his colt, his mace raised, galloping (for a pale vision)."""
    R32.sohrab_vision(cv, t, x, y, s, 1.0)


NOBLES = lambda t: [(110, 0.9, {"hand": (60, -300), "rhand": (-30, -262), "head": 6 + math.sin(t * 0.5), "wind": 0.5}, GIV),
                    (300, 0.92, {"hand": (40, -270), "rhand": (-30, -262), "head": 8 + math.sin(t * 0.6 + 1), "wind": 0.5}, TUS),
                    (490, 0.9, {"hand": (100, -330), "hand_kind": "open", "rhand": (-30, -262), "head": 4 + math.sin(t * 0.7 + 2),
                                "wind": 0.5}, GUDARZ)]


def p38_s04(an, c, t):
    """Wide: Kavus on his throne before his tent, the nobles before him, the fire between: 'But Kavus answered, before
    all the nobles:' -- Kavus close on his throne, his fist closing: 'If that young elephant lives, Rostam will grow even
    stronger... and one day, he will destroy me.' -- wide under the verse card, a pale Sohrab galloping in the smoke over
    the fire: 'How could such a man fit in this wide world... with such glory, such height, such strength?'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.3

    def wide():
        court38(an, c, t, lt, c1 + 0.4, "k384", pk(t), NOBLES(t), 0.04)

    def close():
        l = lt - c1
        f = sstep(L[1][1] - c1 - 1.6, L[1][1] - c1 - 1.0, l)
        PK = pk(t, jaw(an, "KAVUS", t, 8), 1.0 - f, 2 * f, kind="fist" if f > 0.5 else "open")
        court38(an, c, t, l, c2 - c1 + 0.4, "k384b", PK, NOBLES(t), 0.05, (790, 760), 0.75)

    def verse():
        l = lt - c2
        a = sstep(1.0, 2.4, l)
        PK = pk(t, jaw(an, "KAVUS", t, 8), sstep(2.0, 3.0, l), -4)

        def before(c_, cam_):
            V.vision(c_, cam_, a, lambda cv: sohrab_ride(cv, t, 560 + 40 * math.sin(l * 0.5), 880, 0.3), (255, 214, 170), 0.3, 3.5)
        court38(an, c, t, l, dur - c2, "k384c", PK, NOBLES(t), 0.03, (540, 720), before=before)

    cuts(c, lt, [(0.0, wide), (c1, close), (c2, verse)], 0.35)


# ================================================================== S05 'Who is Kavus?'
def rostam_boast(cv, t, x, y, s):
    """Rostam with his ox-headed mace raised (for a red memory)."""
    person(cv, x, y, s, 1, {"hand_kind": "oxmace", "hand": (80, -560), "mace": -10, "rhand": (-40, -300), "head": -6, "wind": 0.9},
           t, "rostam")


def p38_s05(an, c, t):
    """Kavus close on his throne; behind him a red memory of Rostam in his hall, his mace raised: 'You heard Rostam in my
    hall. "Who is Kavus?" he said. "If he is a king, then who is Tus?"' -- Kavus leans in, then turns his head away and
    lifts his hand: 'Would such a man ever bow before my throne? No. I will not give it.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    no = L[1][0] + 3.3

    def memory():
        a = sstep(0.8, 2.0, lt) * (1 - sstep(c1 - 0.6, c1, lt))
        PK = pk(t, jaw(an, "KAVUS", t, 8), 0.5, -2)

        def before(c_, cam_):
            Q.pale(c_, cam_, a, lambda cv: rostam_boast(cv, t, 430, 1000, 0.62), (255, 140, 110), 0.4, back=(40, 6, 6), r=260,
                   cx=470, cy=760)
        court38(an, c, t, lt, c1 + 0.4, "k385", PK, NOBLES(t), 0.05, (790, 760), 0.75, before=before)

    def refuse():
        l = lt - c1
        k = sstep(no - c1 - 0.3, no - c1 + 0.3, l)
        PK = pk(t, jaw(an, "KAVUS", t, 8), 0.0, mix(-4, 14, k), hand=(mix(110, 150, k), mix(-300, -430, k)))
        court38(an, c, t, l, dur - c1, "k385b", PK, NOBLES(t), 0.06, (790, 720), 0.9)

    cuts(c, lt, [(0.0, memory), (c1, refuse)], 0.35)


# ================================================================== S06 Gudarz comes back
def p38_s06(an, c, t):
    """Gudarz gallops back across the night plain, dust streaming behind him like smoke: 'Gudarz hurried back to Rostam,
    like smoke in the wind.' -- on the field under the moon, Gudarz stands before Rostam kneeling at his son's side:
    'He will not give it, Rostam.' -- Gudarz close, a pale crooked tree with thorny fruit in the sky: 'The king's heart is
    dark, Rostam. His bad nature is a tree that always bears bitter fruit.' -- the two: 'You must go to him yourself...'
    -- Rostam close, lifting his head: 'Then I will go to him myself.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3

    def ride():
        rp = Z.rider_pose(t, 0.0, -2, (100, -330), "fist", lean=12)

        def extra():
            for k in range(5):
                u = (lt * 1.2 + k / 5) % 1.0
                S.dust(c, 380 - 520 * u, 1180 - 60 * u, 60 + 120 * u, t, (190, 180, 200), 120 * (1 - u), k + 40)
        Z.ride37(an, c, t, lt, "r386", GUDARZ, rp, NIGHT, 1, 1.0, 600, 1250, 620, extra=extra)

    def report():
        l = lt - c1
        PS = G.dying(t, lift=0.1, turn=-0.3, chest=0.6)
        up = sstep(0.2, 1.0, l)
        PR = G.beside(t, mix(30, 10, up), mix(30, -8, up), None, None)
        PG = Z.stand_p(t, jaw(an, "GUDARZ", t, 8), 10, (90, -320), "open", seed=1.0, lean=6)
        Z.down37(an, c, t, PS, PR, 1.2 + 0.04 * ease(l / (c2 - c1 + 0.4)), (480, 800), "f386b", NIGHT,
                 people=[(150, GY, 0.9, 1, PG, GUDARZ, "g:", DUSKR)])

    def tree():
        l = lt - c2
        a = sstep(2.0, 3.2, l)
        PG = Z.stand_p(t, jaw(an, "GUDARZ", t, 8), 8, (mix(90, 140, sstep(1.0, 1.8, l)), -360), "open", seed=1.0)

        def before(c_, cam_):
            Q.pale(c_, cam_, a, lambda cv: bitter_tree(cv, t, 800, 900, 0.8), (226, 214, 240), 0.4, back=(10, 8, 24), r=300,
                   cx=800, cy=640)
        Z.foot37(an, c, t, l, c3 - c2 + 0.4, "f386c", [(360, 1620, 1.75, 1, PG, GUDARZ, "", DUSKR)], NIGHT, 0.06, (460, 640),
                 before=before)

    def go():
        l = lt - c3
        PS = G.dying(t, lift=0.1, turn=-0.3, chest=0.6)
        PR = G.beside(t, 12, -4, None, None)
        PG = Z.stand_p(t, jaw(an, "GUDARZ", t, 8), 12, (150, -380), "open", seed=1.0, lean=8)
        Z.down37(an, c, t, PS, PR, 1.42 + 0.05 * ease(l / (c4 - c3 + 0.4)), (420, 760), "f386d", NIGHT,
                 people=[(200, GY, 0.9, 1, PG, GUDARZ, "g:", DUSKR)])

    def resolve():
        l = lt - c4
        PS = G.dying(t, lift=0.1, turn=-0.3, chest=0.6)
        PR = G.beside(t, 4, -12, None, None, jw=jaw(an, "ROSTAM", t, 7))
        PR["hand"] = F.kreach((120, -200), 4)
        Z.down37(an, c, t, PS, PR, G.RZ + 0.06 * ease(l / (dur - c4)), G.RF, "f386e", NIGHT)

    cuts(c, lt, [(0.0, ride), (c1, report), (c2, tree), (c3, go), (c4, resolve)], 0.35)


# ================================================================== S07 by the stream; the rider
def p38_s07(an, c, t):
    """By the moonlit stream, Sohrab lies on a gold-embroidered robe, Rostam kneeling at his side: 'Spread a robe by the
    stream, and lay him on it... gently.' -- closer, Rostam's hand on his son's head: 'Wait for me, my son. I will bring
    the antidote myself.' -- Rostam gallops away under the moon; far behind him a small rider comes galloping after him:
    'Rostam turned toward the king's tent... but a rider came after him.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def lay():
        PS = G.dying(t, lift=0.0, turn=-0.2, chest=0.4)
        PR = kneel_p(t, 24, 22, (200, -70), "open", (170, -60), "open", jaw(an, "ROSTAM", t, 7))
        on_robe(an, c, t, PS, PR, 1.16 + 0.05 * ease(lt / (c1 + 0.4)), (600, 760), "s387")

    def wait():
        l = lt - c1
        PS = G.dying(t, lift=0.1, turn=-0.4, chest=0.4)
        PR = kneel_p(t, 30, 26, (320, -80), "open", (220, -70), "open", jaw(an, "ROSTAM", t, 7))
        on_robe(an, c, t, PS, PR, 1.75 + 0.06 * ease(l / (c2 - c1 + 0.4)), (700, 780), "s387b")

    def away():
        l = lt - c2
        u = sstep(1.8, 4.0, l)
        rp = pr(t, 0.0, head=8, kind="oxmace", hand=(110, -330), ang=20, lean=6)

        def extra():
            def figs(cc):
                horse(cc, mix(1240, 880, u), 1000, 0.34, -1, Z.mount(MESS, Z.rider_pose(t, lean=10), t, "gallop", t * 2.4), t)
            an.figures(c, figs, MOONR, (0, 300, 1080, 1400), alpha=150)
        Z.ride37(an, c, t, l, "r387", "rostam", rp, NIGHT, -1, 1.0, 520, 1250, 560, GOLDR,
                 horse_p=rakhsh(rp, t, "gallop", t * 2.1), extra=extra)

    cuts(c, lt, [(0.0, lay), (c1, wait), (c2, away)], 0.35)


# ================================================================== S08 the news
def p38_s08(an, c, t):
    """Wide and low under the verse card, under the moon: Rostam has turned Rakhsh round; the rider faces him: 'Rostam...
    Sohrab has left this wide world. Now he needs a coffin from you... not a palace.'"""
    lt, dur = loc(an, "S08", t)
    stop = sstep(0.0, 1.4, lt)
    rp = pr(t, 0.0, head=4 + 8 * sstep(5.0, 7.0, lt), kind="oxmace", hand=(110, -330), ang=20)
    mp = Z.rider_pose(t, jaw(an, "MESSENGER", t, 8), 6, (100, -330), "open", lean=4 * (1 - stop))
    focus, zoom = (540, 760), 1.0 + 0.03 * ease(lt / dur)
    cam = Cam(c, focus, zoom)
    Z.field37(an, c, t, cam, "f388", 880, NIGHT)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, 360, 940, 0.44, 1, rakhsh(rp, t), t)

    def fm(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, mix(900, 730, ease(stop)), 945, 0.42, -1, Z.mount(MESS, mp, t, "walk" if stop < 0.95 else "stand", lt * 2.6), t)
    an.figures(c, fm, MOONR, BOX, alpha=170)
    an.figures(c, fr, GOLDR, BOX, alpha=185)
    vig(an, c, 155)


# ================================================================== S09 + END the lament
def p38_s09(an, c, t):
    """Rostam close on Rakhsh under the moon; his head sinks and his eyes close: 'The father gave a cold sigh, and closed
    his eyes.' -- he kneels on the ground, Rakhsh behind him; a pale Sohrab gallops in the sky between a pale sun and
    moon: 'O brave young lion, of a line of heroes... The sun and the moon will never see another like you.' -- close, his
    open hands before his face: 'What father ever did such a thing? I deserve to lose both my hands.' -- pale Zal and
    Rudabeh in the sky behind him: 'What will Zal say... and Rudabeh, my mother?' -- wide: Rostam small and alone on the
    dark plain, Tahmineh's pale vision weeping in the sky: 'And his mother... what will I say to his mother?' (END)."""
    lt = t - an.start["S09"]
    dur = an.end["END"] - an.start["S09"]
    L = [LN(P, "S09", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3
    riderless = lambda: rakhsh(None, t, rider=None)

    def sigh():
        k = sstep(0.4, 2.6, lt)
        rp = pr(t, 0.0, head=4 + 22 * k, kind="oxmace", hand=(mix(110, 100, k), mix(-330, -300, k)), ang=mix(20, 60, k))
        close38(an, c, t, lt, c1 + 0.4, "c389", rakhsh(rp, t), x=400, zk=0.07)

    def lion():
        l = lt - c1
        a = sstep(0.6, 2.0, l)
        PR = kneel_p(t, 14, -10, (160, -330), "open", (120, -320), "open", jaw(an, "ROSTAM", t, 7))

        def before(c_, cam_):
            pale_sun_moon(c_, cam_, a, t)
            V.vision(c_, cam_, a, lambda cv: sohrab_ride(cv, t, 560 + 80 * math.sin(l * 0.4), 690, 0.34), (255, 222, 180), 0.3, 3.5)
        close38(an, c, t, l, c2 - c1 + 0.4, "c389b", riderless(), x=830, y=1060, s=0.8, face=-1, zk=0.04,
                focus=(540, 700), before=before, people=[(330, 1060, 0.95, 1, PR, "rostam", GOLDR)])

    def hands():
        l = lt - c2
        k = sstep(0.3, 1.2, l)
        PR = kneel_p(t, mix(14, 22, k), mix(-6, 22, k), (mix(160, 190, k), mix(-330, -380, k)), "open",
                     (mix(120, 160, k), mix(-320, -360, k)), "open", jaw(an, "ROSTAM", t, 7))
        Z.foot37(an, c, t, l, c3 - c2 + 0.4, "c389c", [(480, 1380, 1.55, 1, PR, "rostam", "r:", GOLDR)], NIGHT, 0.06, (520, 700))

    def parents():
        l = lt - c3
        a = sstep(0.2, 1.2, l)
        PR = kneel_p(t, 16, 6, (150, -300), "fist", (110, -290), "fist", jaw(an, "ROSTAM", t, 7))

        def before(c_, cam_):
            def draw(cv):
                person(cv, 600, 900, 0.5, -1, {"hand": (60, -300), "rhand": (-30, -262), "head": 10, "wind": 0.4}, t, ZAL)
                person(cv, 800, 900, 0.46, -1, {"hand": (50, -470), "hand_kind": "open", "rhand": (-30, -262), "head": 12,
                                                "wind": 0.4}, t, RUDABEH)
            Q.pale(c_, cam_, a, draw, (255, 226, 196), 0.4, back=(14, 10, 30), r=260, cx=700, cy=650)
        Z.foot37(an, c, t, l, c4 - c3 + 0.4, "c389d", [(330, 1380, 1.55, 1, PR, "rostam", "r:", GOLDR)], NIGHT, 0.06, (480, 700),
                 before=before)

    def mother():
        l = lt - c4
        a = sstep(0.4, 1.8, l)
        PR = kneel_p(t, 24, 30, (140, -280), "open", (100, -270), "open")
        zoom0 = -0.06 * ease(l / (dur - c4))

        def before(c_, cam_):
            G.vis(c_, cam_, a, lambda cv: G.weeping(cv, t, 700, 760, 0.42, -1), 700, 620, 230, col=(255, 226, 210), back=(20, 10, 30))
        Z.foot37(an, c, t, l, dur - c4, "c389e", [(380, 1000, 0.8, 1, PR, "rostam", "r:", GOLDR)], NIGHT, 0.0, (540, 760),
                 zoom0=zoom0, before=before)

    cuts(c, lt, [(0.0, sigh), (c1, lion), (c2, hands), (c3, parents), (c4, mother)], 0.35)


P38 = {"S01": p38_s01, "TITLE": p38_s01, "S02": p38_s02, "S03": p38_s03, "S04": p38_s04, "S05": p38_s05, "S06": p38_s06,
       "S07": p38_s07, "S08": p38_s08, "S09": p38_s09, "END": p38_s09}
SHIFT38 = {}

register(P38, SHIFT38)
