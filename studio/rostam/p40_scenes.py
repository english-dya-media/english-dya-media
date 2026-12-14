"""Part 40 (Tahmineh's Grief; row 20 of OUTLINE.md, second half; the last part): every shot as a shadow-play scene.

Importing this module imports p39_scenes (and through it parts 15-38's helpers) and registers part 40's shots.
New here, to reuse: room_set() (Tahmineh's room in Samangan with the moon window and a lamp, as a setfn for Y.single),
gate_set() / hall_set() (the gate of Zabol at sunset and Rostam's hall as setfns), procession() (the road to Zabol at
sunset: Rostam on foot ahead, the coffin carried behind him, Rakhsh led riderless), bow_down() (a person kneeling with
his forehead to the ground), open_coffin() (the coffin with its lid off and Sohrab lying in it, his profile over the
rim), hoof_tomb() + tomb_hill() (a tomb in the shape of a horse's hoof on a hill at sunset), gold_tomb() (a domed
golden tomb, for a pale vision), poet() (Ferdowsi writing at his lectern by the lamp under the moon window, as in
part 1; he lays down his pen and closes the book). Line timings come from p40/audio/timeline.json.
"""
import math
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p05_scenes as P05
import p07_scenes as P07
import p09_scenes as P09
import p21_scenes as K
import p22_scenes as Z22
import p24_scenes as T24
import p25_scenes as Y
import p28_scenes as V
import p29_scenes as R
import p32_scenes as R32
import p33_scenes as Q
import p34_scenes as Q34
import p35_scenes as F
import p36_scenes as G
import p37_scenes as Z
import p38_scenes as Z8
import p39_scenes as N
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, ground
from p05_scenes import register
from p07_scenes import LN, gem, seated
from p09_scenes import flick
from p11_scenes import COLT
from p13_scenes import cuts

P = "p40"
GOLDR, NIGHTR, LAMP, DUSK = R.GOLDR, P09.NIGHT, Z22.LAMP, K.DUSK
ZAL, SOLDIER = Z8.ZAL, Z.SOLDIER
TAHM = "tahmineh"
BOX = (0, 0, 1080, 1700)
MORN = (255, 214, 170)
rakhsh = R.rakhsh


# ------------------------------------------------------------------ sets and props
def room_set(extra=None):
    """Tahmineh's room in Samangan at night (the moon window at the left, a hanging lamp at the right) as a setfn;
    extra(c, cam) draws over the set (a vision in the window)."""
    def fn(an_, c_, t_, cam, key):
        P05.moon_window(an_, c_, t_, cam, 450, 1010, 420, 740, 0.0, key)
        with cam(0.6):
            S.hanging_lamp(c_, 1000, 250, 1.1, t_, 110, 3.0)
            S.glow(c_, 1000, 560, 520, (255, 170, 90), 80 * flick(t_))
        if extra:
            extra(c_, cam)
    return fn


def gate_set(extra=None, gy=1150, top=360):
    """The great gate of Zabol at sunset (p21's zabol_gate, the ground at gy) as a setfn."""
    def fn(an_, c_, t_, cam, key):
        K.zabol_gate(an_, c_, t_, cam, key, gy, 600, top, 1.0)
        if extra:
            extra(c_, cam)
    return fn


def hall_set(extra=None, gy=1330, day=0.0):
    """Rostam's hall in Zabol (p22's zabol_hall) as a setfn."""
    def fn(an_, c_, t_, cam, key):
        Z22.zabol_hall(an_, c_, t_, cam, key, gy, day, 1.0 - day)
        if extra:
            extra(c_, cam)
    return fn


def bow_down(t, k, seed=0.0):
    """A person kneeling and bowing until the forehead is near the ground (k 0..1), hands flat before him."""
    lean = 6 + 44 * k
    return {"mode": "kneel", "lean": lean, "head": 10 + 26 * k + 1.5 * math.sin(t * 0.7 + seed), "wind": 0.5,
            "hand": F.kreach((mix(70, 190, k), mix(-300, -40, k)), lean), "hand_kind": "open",
            "rhand": F.kreach((mix(20, 150, k), mix(-290, -40, k)), lean), "rhand_kind": "open"}


def mourner(t, k, seed=0.0):
    """A person standing with both hands on the head (k 0..1), swaying."""
    return {"hand": (mix(60, 40, k), mix(-300, -520, k)), "hand_kind": "open", "rhand": (mix(-30, 0, k), mix(-262, -510, k)),
            "rhand_kind": "open", "head": 8 + 4 * math.sin(t * 1.3 + seed), "lean": 3 * math.sin(t * 0.9 + seed), "wind": 0.5,
            "seed": seed}


def procession(an, c, t, lt, dur, key, x0=420, v=24.0, zk=0.04, focus=(540, 700), gy=1010):
    """The road to Zabol at sunset (p24's road): Rostam on foot ahead, walking to the left with his head bowed, the coffin
    carried on a pole behind him, Rakhsh led riderless at the back."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    T24.road(an, c, t, cam, key, gy)
    x = x0 - v * lt
    out = {}

    def fb(cc):
        with Cam(cc, focus, zoom)(1.0):
            out["c"] = N.bearers(cc, x + 440, gy, 0.56, t, lt * 1.1, -1)
            person(cc, x + 820, gy, 0.56, -1, {"mode": "walk", "phase": lt * 1.1 + 0.4, "stride": 12, "hand": (90, -330),
                                               "rhand": (-30, -262), "head": 12, "wind": 0.5}, t, SOLDIER)
    an.figures(c, fb, DUSK, BOX, alpha=170)
    with cam(1.0):
        N.drape(c, *out["c"], legs=False)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, x + 1060, gy, 0.5, -1, rakhsh(None, t, "walk", lt * 1.1, rider=None), t)
            person(cc, x, gy, 0.62, -1, {"mode": "walk", "phase": lt * 1.1, "stride": 12, "head": 18, "lean": 6,
                                         "hand": (40, -280), "rhand": (-30, -262), "wind": 0.7}, t, "rostam")
    an.figures(c, fr, GOLDR, BOX, alpha=185)
    vig(an, c, 150)
    return cam


def open_coffin(cc, x, y, s, t, PS):
    """The coffin with its lid off (puppet pen), Sohrab lying in it (head to the right) with his profile over the rim;
    the coffin is coffin()'s box on its low bier, centred on x on the floor y."""
    cc.save()
    cc.translate(x, y)
    cc.scale(s, s)
    tag("s:")
    person(cc, -221, -66, 0.86, -1, PS, t, "sohrab")
    tag("")
    anim.begin_fig(cc, (-270, -140, 270, 20))
    cc.save()
    fillp(cc, ppath([(-226, -22), (226, -22), (234, -96), (-234, -96)]))
    fillp(cc, ppath([(-244, -92), (244, -92), (238, -104), (-238, -104)]))
    for px in (-190, -64, 64, 190):
        fillp(cc, ppath([(px - 9, 0), (px + 9, 0), (px + 7, -22), (px - 7, -22)]))
    cc.restore()
    cc.restore()
    cc.restore()


def hoof_tomb(c, x, y, s, glow=1.0):
    """A tomb in the shape of a horse's hoof (plain silhouette standing on y, the toe to the right): the sloping front
    wall, the rounded crown with its band, the steep heel at the back, an arched door lit from inside."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(spath([(-214, 0, 0), (-232, -96), (-222, -196), (-170, -268, 0), (-40, -286), (84, -300, 0), (180, -150),
                      (286, 0, 0)]), paint(C(*INK)))
    c.drawPath(spath([(-176, -262, 0), (-40, -282), (84, -296, 0), (96, -268, 0), (-40, -254), (-184, -236, 0)]),
               paint(C(86, 50, 40)))
    for k in range(5):
        x0 = -150 + 66 * k
        c.drawLine(x0, -240 + 8 * k * 0.3, x0 + 70 + 14 * k, 0, paint(C(40, 24, 22)))
    c.drawPath(S.arch_path(70, 0, 74, 126), paint(C(255, 176, 96, 210 * glow)))
    c.drawRect(skia.Rect.MakeLTRB(-44, -330, -36, -282), paint(C(*INK)))
    c.drawCircle(-40, -336, 10, paint(C(*INK)))
    c.restore()


def tomb_hill(an, c, t, cam, key, gy=900, tx=560, ts=0.42):
    """The road's sunset (p24) with a dark hill in the middle, the hoof-shaped tomb on its top."""
    T24.road(an, c, t, cam, key, gy)
    with cam(0.9):
        S.glow(c, tx + 20, gy - 80, 260, (255, 170, 96), 70 * flick(t, 3.0))
        c.drawPath(spath([(-300, gy + 70, 0), (160, gy + 6), (tx - 250, gy - 40), (tx + 260, gy - 44), (960, gy + 6),
                          (1400, gy + 60, 0), (1400, 2400, 0), (-300, 2400, 0)]), paint(C(*INK)))
        hoof_tomb(c, tx, gy - 40, ts * 1.15)


def gold_tomb(cv, x, y, s):
    """A domed tomb on a stepped base (puppet pen), for a pale golden vision."""
    fillp(cv, ppath([(x - 200 * s, y), (x + 200 * s, y), (x + 186 * s, y - 40 * s), (x - 186 * s, y - 40 * s)]))
    fillp(cv, ppath([(x - 150 * s, y - 40 * s), (x + 150 * s, y - 40 * s), (x + 150 * s, y - 230 * s), (x - 150 * s, y - 230 * s)]))
    fillp(cv, spath([(x - 140 * s, y - 228 * s, 0), (x - 128 * s, y - 330 * s), (x - 60 * s, y - 420 * s), (x, y - 446 * s, 0),
                     (x + 60 * s, y - 420 * s), (x + 128 * s, y - 330 * s), (x + 140 * s, y - 228 * s, 0)]))
    fillp(cv, ppath([(x - 4 * s, y - 446 * s), (x + 4 * s, y - 446 * s), (x + 4 * s, y - 520 * s), (x - 4 * s, y - 520 * s)]))
    anim.hole(cv, S.arch_path(x, y - 40 * s, 70 * s, 130 * s))


def poet(an, c, t, zoom, focus, write=1.0, look=0.0, close=0.0, key="po"):
    """Ferdowsi writing at his lectern by the lamp under the moon window (ep01's S02): write 0..1 moves the pen, look
    0..1 lifts his head to the moon, close 0..1 closes the book, his hand laid on it."""
    cam = Cam(c, focus, zoom)
    st = get(an, key + "st", lambda: S.Stars(120, 760, 4))
    hills = get(an, key + "hl", lambda: S.make_ridge(250, 950, 690, 26, 3))
    S.lin(c, 0, H, [(0, (20, 11, 14)), (0.45, (38, 21, 21)), (1.0, (6, 3, 5))])
    fl = 0.9 + 0.08 * math.sin(t * 7.3) + 0.05 * math.sin(t * 13.1)
    with cam(0.5):
        win = S.arch_path(590, 740, 440, 540)
        c.save()
        c.clipPath(win, skia.ClipOp.kIntersect, True)
        S.lin(c, 200, 740, [(0, (8, 12, 38)), (0.65, (26, 34, 80)), (1, (62, 58, 100))])
        st.draw(c, t, 0.9, 740)
        S.moon(c, 680, 430, 40)
        S.ridge(c, hills, (16, 12, 30))
        c.restore()
        fp = skia.Paint(AntiAlias=True, Color=C(18, 10, 12))
        fp.setStyle(skia.Paint.kStroke_Style)
        fp.setStrokeWidth(24)
        c.drawPath(win, fp)
        c.drawRect(skia.Rect.MakeLTRB(586, 300, 594, 740), paint(C(18, 10, 12)))
    with cam(1.0):
        S.glow(c, 792, 742, 680, (255, 158, 80), 125 * fl)
        ground(c, 830, (40, 20, 18), (6, 3, 5))
        S.glow(c, 792, 840, 300, (255, 150, 70), 50 * fl)
    pen = (139 + 6 * math.sin(t * 5.1) * write, -275 + 4 * math.sin(t * 9.7) * write - look * 20)
    rest = (150, -262)
    hand = (mix(pen[0], rest[0], close), mix(pen[1], rest[1], close))
    Pp = {"mode": "sit", "hand_kind": "pen" if close < 0.5 else "open", "hand": hand,
          "head": mix(9, -16, look) + 1.5 * math.sin(t * 1.3), "lean": mix(6, 0, look), "rhand": (-6, -262), "seed": 1.0}

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            seated(cc, 400, 830, 1.15, 1, Pp, t, "poet")
            fillp(cc, ppath([(512, 830), (528, 830), (612, 744), (598, 742)]))
            fillp(cc, ppath([(608, 830), (592, 830), (510, 744), (524, 742)]))
            fillp(cc, ppath([(500, 742), (562, 752), (624, 738), (624, 746), (562, 760), (500, 750)]))
            fillp(cc, spath([(752, 830, 0), (758, 796, 0), (812, 796, 0), (818, 830, 0)]))
            fillp(cc, spath([(762, 796), (770, 782), (800, 780), (816, 772, 0), (824, 766, 0), (812, 786), (806, 796)]))
    an.figures(c, figs, (255, 176, 96), (0, 0, 1080, 1700))
    with cam(1.0):
        pg = paint(C(250, 226, 178))
        c.drawPath(ppath([(504, 706), (560, 718), (560, 748), (504, 736)]), pg)
        if close < 0.999:
            c.drawPath(ppath([(560, 718), (620, 702), (620, 734), (560, 748)]), pg)
            ln = paint(C(70, 40, 30, 150))
            for i in range(5):
                c.drawRect(skia.Rect.MakeLTRB(512, 712 + i * 5 + 0.2 * i, 552, 713.2 + i * 5), ln)
                c.drawRect(skia.Rect.MakeLTRB(568, 712 + i * 5 - 2 * i * 0.4, 612, 713.2 + i * 5 - 0.8 * i), ln)
        if close > 0.001:
            u = ease(close)
            ex = mix(620, 504, u)
            lift = math.sin(u * math.pi) * 46
            cov = paint(C(120, 34, 28))
            c.drawPath(spath([(560, 718, 0), (mix(590, 532, u), 712 - lift * 0.8), (ex, mix(702, 706, u) - lift * 0.3, 0),
                              (ex, mix(734, 736, u) - lift * 0.3, 0), (mix(590, 532, u), 742 - lift * 0.8), (560, 748, 0)]), cov)
            if close > 0.98:
                gl = paint(C(236, 196, 110))
                c.drawRect(skia.Rect.MakeLTRB(512, 716, 552, 718), gl)
                c.drawRect(skia.Rect.MakeLTRB(512, 738, 552, 740), gl)
        S.flame(c, 822, 764, 0.42, t, 1.0)
        S.glow(c, 822, 744, 90, (255, 220, 150), 160 * fl)
    get(an, key + "mo", lambda: S.Motes(60, 2, 300, 900)).draw(c, t, (255, 200, 140), 90, rise=4, drift=0.3)
    vig(an, c, 170)
    return cam


def red_memory(an, c, t, lt, d, key):
    """The blow at sunset as a red memory: Rostam on Sohrab's chest, the dagger raised (p38's recap)."""
    up = sstep(0.3, 1.6, lt)
    PS = Q34.down(t, beg=0.4 * (1 - up), lift=0.4, turn=0.3)
    PR = Q34.knee(t, up, lean=0.3 * up, dagger=True, look=0.6)

    def after(c_, cam_):
        Q34.glint(c_, A("r:tip"), t, sstep(1.4, 2.2, lt) * (0.6 + 0.4 * math.sin(t * 5)))
        c_.drawRect(skia.Rect.MakeLTRB(0, -400, W, H + 400), paint(C(80, 0, 6, 70)))
    F.two_down(an, c, t, PS, PR, 1.2 + 0.05 * ease(lt / max(d, 0.1)), focus=(560, 540), key=key, warm=0.9, dusk=0.2, after=after)


# ================================================================== S01 + TITLE (hook)
def p40_s01(an, c, t):
    """Hook + title: Tahmineh's room at night; the maid bows before her with a lamp; Tahmineh's hands fly to her head:
    'No... not my Sohrab! Not my son!' -- close, she bends over, her hands over her face: 'Why didn't I go with you, my
    son? Why?' -- Samangan under the moon, her silhouette in the lit palace window (the title comes up)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    c2 = an.start["TITLE"] - an.start["S01"]

    def news():
        k = sstep(0.4, 0.9, lt)
        PT = {"hand": (mix(60, 50, k), mix(-300, -520, k)), "hand_kind": "open", "rhand": (mix(-30, 10, k), mix(-262, -510, k)),
              "rhand_kind": "open", "head": mix(4, -12, k) + 2 * math.sin(t * 2.1), "lean": -6 * k, "jaw": jaw(an, "TAHMINEH", t, 7),
              "wind": 0.5}
        PM = {"hand_kind": "lamp", "hand": (110, -350), "rhand": (-30, -262), "head": 22, "lean": 12, "wind": 0.4}
        Y.single(an, c, t, lt, c1 + 0.4, "t401", room_set(), [(760, 1330, 1.5, -1, PT, TAHM, "t:"), (300, 1330, 1.36, 1, PM, "maid", "m:")],
                 NIGHTR, 0.05, (540, 700), anchors=True, after=lambda c_, cam_: P05.candle_light(c_, an, "m:flame", t, 420, 110, 2.0, 0.26))

    def close():
        l = lt - c1
        k = sstep(L[1][1] - c1 - 1.4, L[1][1] - c1 - 0.2, l)
        PT = {"hand": (mix(70, 54, k), mix(-500, -470, k)), "hand_kind": "open", "rhand": (mix(30, 20, k), mix(-490, -462, k)),
              "rhand_kind": "open", "head": mix(-14, 24, k) + 1.5 * math.sin(t * 2.3), "lean": mix(-4, 16, k),
              "jaw": jaw(an, "TAHMINEH", t, 7), "wind": 0.5}
        Y.single(an, c, t, l, c2 - c1 + 0.4, "t401b", room_set(), [(640, 1520, 1.9, -1, PT, TAHM, "t:")], NIGHTR, 0.06, (560, 640))

    def title():
        l = lt - c2
        focus, zoom = (560, 660), 1.0 + 0.05 * ease(l / (dur - c2))
        cam = Cam(c, focus, zoom)
        P05.city_night(an, c, t, cam, "t401c", 1.0)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, news), (c1, close), (c2, title)], 0.35)


# ================================================================== S02 recap: the road home
def p40_s02(an, c, t):
    """A red memory at sunset: Rostam on Sohrab's chest, the dagger raised: 'Rostam had killed his son Sohrab, without
    knowing him.' -- the road to Zabol at sunset: Rostam walking ahead, his head bowed, the coffin carried behind him,
    Rakhsh led riderless: 'Now he was taking him home to Zabol... in a coffin.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    cuts(c, lt, [(0.0, lambda: red_memory(an, c, t, lt, c1 + 0.4, "f402")),
                 (c1, lambda: procession(an, c, t, lt - c1, dur - c1, "r402"))], 0.35)


# ================================================================== S03 the gate of Zabol
def p40_s03(an, c, t):
    """The gate of Zabol at sunset: the people stand at both sides, their hands on their heads: 'All of Zabol came out
    to meet them, broken with grief.' -- old Zal on his horse; he gets down and stands with his hands raised: 'When old
    Zal saw the coffin, he got down from his golden saddle.' -- Rostam walks before the coffin to the gate, the warriors
    bow their foreheads to the ground: 'Rostam walked before it on foot, his clothes torn... and the warriors bowed to the
    ground.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def crowd():
        people = []
        for k, (x, face, look) in enumerate(((90, 1, "noble"), (205, 1, "maid"), (320, 1, "noble"), (850, -1, "maid"),
                                             (965, -1, "noble"))):
            people.append((x, 1150, 0.7, face, mourner(t, sstep(0.3 + 0.3 * k, 1.0 + 0.3 * k, lt), k), look, ""))
        w = clamp(lt / (c1 + 0.4))
        people.append((mix(600, 470, w), 1150, 0.68, -1, dict(mourner(t, 1.0, 7), mode="walk", phase=lt * 1.4, stride=11), "noble", ""))
        Y.single(an, c, t, lt, c1 + 0.4, "g403", gate_set(), people, DUSK, 0.04, (560, 760))

    def zal():
        l = lt - c1
        u = sstep(1.4, 2.6, l)
        g = sstep(2.6, 3.4, l)
        focus, zoom = (560, 760), 1.0 + 0.04 * ease(l / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        K.zabol_gate(an, c, t, cam, "g403b", 1150, 600, 360, 1.0)

        def fa(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 620, 1150, 0.78, -1, Z.mount(ZAL, Z.rider_pose(t, head=12, hand=(110, -320)), t), t)

        def fb(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 760, 1150, 0.78, -1, {"gait": "stand", "saddle": True, "wind": 0.6, "neck": 8 + 4 * math.sin(t * 1.3),
                                               "head": 4 * math.sin(t * 1.1), "tail": 8 * math.sin(t * 1.2)}, t)
                person(cc, 430, 1150, 0.8, -1, {"hand": (mix(60, 150, g), mix(-300, -470, g)), "hand_kind": "open",
                                               "rhand": (mix(-30, 60, g), mix(-262, -450, g)), "rhand_kind": "open",
                                               "head": mix(14, -6, g), "wind": 0.6}, t, ZAL)
        F.figs_x(an, c, u, fa, fb, DUSK)
        vig(an, c, 155)

    def walk():
        l = lt - c2
        d = dur - c2
        b = sstep(1.6, 3.2, l)
        focus, zoom = (540, 760), 1.0 + 0.03 * ease(l / d)
        cam = Cam(c, focus, zoom)
        K.zabol_gate(an, c, t, cam, "g403c", 1150, 600, 360, 1.0)
        x = mix(760, 560, l / d)
        out = {}

        def fw(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, xx in enumerate((50, 300)):
                    person(cc, xx, 1150, 0.62, 1, bow_down(t, sstep(1.4 + 0.4 * k, 3.0 + 0.4 * k, l), k), t, SOLDIER)
                out["c"] = N.bearers(cc, x + 390, 1150, 0.62, t, l * 1.1, -1)
        an.figures(c, fw, DUSK, BOX, alpha=165)
        with cam(1.0):
            N.drape(c, *out["c"], legs=False)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("r:")
                person(cc, x, 1150, 0.66, -1, {"mode": "walk", "phase": l * 1.1, "stride": 11, "head": 18, "lean": 5,
                                               "hand": (40, -290), "rhand": (-30, -262), "wind": 0.7}, t, "rostam")
                tag("")
        an.figures(c, fr, GOLDR, BOX, alpha=185, anchors=True)
        G.shreds(c, A("r:neck"), 0.6, l, 0.9, 1160)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, crowd), (c1, zal), (c2, walk)], 0.35)


# ================================================================== S04 Zal
def p40_s04(an, c, t):
    """Zal close at the gate, his hand lifted; a pale Sohrab on his colt with his mace raised in the sky: 'A wonder...
    so young, and he could lift a heavy mace!' -- his head sinks, his hand on his heart: 'He will be a legend among
    heroes. No mother will ever bear another like him.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(2)]
    c1 = L[1][0] - 0.3

    def wonder():
        a = sstep(0.3, 1.3, lt)
        g = sstep(0.2, 0.9, lt)
        PZ = {"hand": (mix(80, 170, g), mix(-300, -440, g)), "hand_kind": "open", "rhand": (-30, -262),
              "head": -4 + math.sin(t * 0.6), "jaw": jaw(an, "ZAL", t, 8), "wind": 0.6}

        def extra(c_, cam_):
            V.vision(c_, cam_, a, lambda cv: R32.sohrab_vision(cv, t, 300, 880, 0.42, 1.0), (255, 222, 180), 0.3, 3.5)
        Y.single(an, c, t, lt, c1 + 0.4, "g404", gate_set(extra), [(720, 1600, 1.8, -1, PZ, ZAL, "z:")], DUSK, 0.06, (620, 640))

    def legend():
        l = lt - c1
        k = sstep(L[1][1] - c1 - 2.2, L[1][1] - c1 - 0.8, l)
        PZ = {"hand": (mix(150, 40, k), mix(-420, -400, k)), "hand_kind": "open", "rhand": (-30, -262),
              "head": mix(-2, 22, k) + math.sin(t * 0.6), "lean": 6 * k, "jaw": jaw(an, "ZAL", t, 8), "wind": 0.6}
        Y.single(an, c, t, l, dur - c1, "g404b", gate_set(), [(700, 1600, 1.85, -1, PZ, ZAL, "z:")], DUSK, 0.06, (620, 640))

    cuts(c, lt, [(0.0, wonder), (c1, legend)], 0.35)


# ================================================================== S05 the coffin opened
def p40_s05(an, c, t):
    """Rostam's hall at night: the coffin open on its bier, Sohrab's profile over the rim; Rostam at its head, Zal at its
    foot, the nobles behind: 'In his hall, Rostam opened the coffin before his father, and showed his son to the nobles.'
    -- the nobles tear their clothes, women with their hands on their heads: 'The nobles tore their clothes, and the
    whole palace mourned around the coffin.' -- low and close under the verse card: Sohrab lying in the coffin, a pale
    golden double of old Sam asleep over him: 'You would think it was Sam himself, with his great shoulders... tired from
    battle, asleep.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.3
    PS = G.dying(t, 0.0, 0.0, 0.0)

    def hall(l, d, key, people, zoom0=0.0, zk=0.04, focus=(540, 700), tear=None):
        zoom = 1.0 + zoom0 + zk * ease(l / max(d, 0.1))
        cam = Cam(c, focus, zoom)
        Z22.zabol_hall(an, c, t, cam, key, 900, 0.0, 1.0)

        def fp(cc):
            with Cam(cc, focus, zoom)(1.0):
                for (x, y, s, face, P_, look, nm) in people:
                    tag(nm)
                    person(cc, x, y, s, face, P_, t, look)
                    tag("")
        an.figures(c, fp, LAMP, BOX, alpha=160, anchors=tear is not None)
        if tear:
            for nm, t0 in tear:
                G.shreds(c, A(nm), t0, l, 0.6, 900 * zoom)

        def fc(cc):
            with Cam(cc, focus, zoom)(1.0):
                open_coffin(cc, 540, 905, 0.75, t, PS)
        an.figures(c, fc, COLT, BOX, alpha=190)
        vig(an, c, 165)
        return cam, zoom

    def show():
        g = sstep(1.0, 2.0, lt)
        PR = Z.stand_p(t, 0.0, 26, (mix(60, 150, g), mix(-300, -200, g)), "open", (-30, -262), "fist", lean=10 * g)
        PZ = Z.stand_p(t, 0.0, 22, (mix(60, 140, g), mix(-300, -420, g)), "open", lean=4, seed=1.0)
        people = [(200, 900, 0.9, 1, PR, "rostam_bare", "r:"), (880, 900, 0.86, -1, PZ, ZAL, "z:")]
        people += [(x, 880, 0.55, f, mourner(t, 0.4, x), "noble", "") for (x, f) in ((390, 1), (700, -1))]
        hall(lt, c1 + 0.4, "h405", people)

    def mourn():
        l = lt - c1
        people = []
        for k, (x, f, look) in enumerate(((120, 1, "noble"), (300, 1, "noble"), (790, -1, "noble"), (960, -1, "maid"))):
            r = sstep(0.4 + 0.5 * k, 0.9 + 0.5 * k, l)
            if look == "maid":
                P_ = mourner(t, 1.0, k)
            else:
                P_ = Z.stand_p(t, 0.0, 14, (mix(60, 150, r), mix(-300, -380, r)), "fist", (mix(-30, -70, r), mix(-262, -380, r)), "fist",
                               lean=3 * r, seed=k)
            people.append((x, 900, 0.82, f, P_, look, "n%d:" % k))
        hall(l, c2 - c1 + 0.4, "h405b", people, 0.08, 0.04, (540, 720),
             tear=[("n0:neck", 0.9), ("n1:neck", 1.4), ("n2:neck", 1.9)])

    def sleep():
        l = lt - c2
        a = sstep(2.0, 3.4, l)
        focus, zoom = (540, 870), 1.5 + 0.06 * ease(l / (dur - c2))
        cam = Cam(c, focus, zoom)
        Z22.zabol_hall(an, c, t, cam, "h405c", 900, 0.0, 1.0)

        def fc(cc):
            with Cam(cc, focus, zoom)(1.0):
                open_coffin(cc, 540, 905, 0.75, t, PS)
        an.figures(c, fc, COLT, BOX, alpha=190)

        def draw(cv):
            cv.save()
            cv.translate(540, 905 - 16)
            cv.scale(0.75, 0.75)
            person(cv, -230, -66, 0.9, -1, {"mode": "lie", "head": 2, "hand": (60, -300), "rhand": (-20, -270)}, t, Y.SAM)
            cv.restore()
        V.vision(c, cam, a, draw, (255, 226, 166), 1.0, 3.0)
        vig(an, c, 165)

    cuts(c, lt, [(0.0, show), (c1, mourn), (c2, sleep)], 0.35)


# ================================================================== S06 the tomb
def p40_s06(an, c, t):
    """Rostam close in his hall at night, without his helmet; a pale golden domed tomb rises in the arch behind him and
    fades: 'If I build him a tomb of gold, and fill it with black musk... it will not last when I am gone.' -- wide and
    low under the verse card: on a hill at sunset a tomb in the shape of a horse's hoof, mourners kneeling before it:
    'So he built him a tomb in the shape of a horse's hoof... and the whole world wept until it went blind.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(2)]
    c1 = L[1][0] - 2.3

    def gold():
        a = sstep(0.6, 1.6, lt) * (1 - sstep(3.8, 5.2, lt))
        g = sstep(0.4, 1.2, lt)
        PR = Z.stand_p(t, jaw(an, "ROSTAM", t, 8), mix(10, -2, g), (mix(60, 170, g), mix(-300, -400, g)), "open", lean=-2 * g)

        def extra(c_, cam_):
            Q.pale(c_, cam_, a, lambda cv: gold_tomb(cv, 640, 1010, 0.7), (255, 214, 140), 0.6, back=(40, 18, 8), r=300, cx=640, cy=820)
        Y.single(an, c, t, lt, c1 + 0.4, "h406", hall_set(extra), [(330, 1640, 1.85, 1, PR, "rostam_bare", "r:")], LAMP, 0.06,
                 (460, 640))

    def hill():
        l = lt - c1
        focus, zoom = (540, 880), 1.0 + 0.03 * ease(l / (dur - c1))
        cam = Cam(c, focus, zoom)
        tomb_hill(an, c, t, cam, "t406b")

        def fm(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, (x, f) in enumerate(((300, 1), (380, 1), (740, -1), (820, -1))):
                    person(cc, x, 905, 0.3, f, bow_down(t, 0.5 + 0.3 * math.sin(t * 0.8 + k) ** 2, k), t, "noble" if k % 2 else SOLDIER)
                person(cc, 470, 900, 0.34, 1, Z.stand_p(t, 0.0, 22, (60, -300), "fist", lean=6), t, "rostam_bare")
        an.figures(c, fm, DUSK, BOX, alpha=160)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, gold), (c1, hill)], 0.4)


# ================================================================== S07 Samangan: the news
def p40_s07(an, c, t):
    """Samangan under the moon, a lone rider galloping to the city; then in her room the maid kneels before Tahmineh, who
    stands still, her hand going to her heart: 'Far away in Samangan, the news reached his mother: Sohrab was dead...
    killed by his own father.' -- at the moon window, a pale rider far off in the night: 'My son... I watched the road
    for you, day and night.' -- closer, two pale riders side by side coming home in the window's sky: 'I thought you
    would find your father... and come home to me with him.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c0 = 3.2
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def rider():
        focus, zoom = (560, 700), 1.0 + 0.04 * ease(lt / (c0 + 0.4))
        cam = Cam(c, focus, zoom)
        P05.city_night(an, c, t, cam, "c407", 0.0)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(1040, 820, lt / (c0 + 0.4)), 872, 0.16, -1, Z.mount("warrior_tu", Z.rider_pose(t, lean=10), t, "gallop",
                                                                                 t * 2.4), t)
        an.figures(c, fr, NIGHTR, BOX, alpha=150)
        vig(an, c, 160)

    def news():
        l = lt - c0
        h = sstep(1.2, 2.2, l)
        PT = {"hand": (mix(60, 40, h), mix(-300, -400, h)), "hand_kind": "open", "rhand": (-30, -262), "head": mix(2, 12, h),
              "lean": -3 * h, "wind": 0.5}
        PM = Z8.kneel_p(t, 24, 28, (120, -280), "open", (80, -270), "open")
        Y.single(an, c, t, l, c1 - c0 + 0.4, "t407b", room_set(), [(330, 1330, 1.32, 1, PM, "maid", ""), (760, 1330, 1.5, -1, PT, TAHM, "t:")],
                 NIGHTR, 0.05, (540, 700))

    def road():
        l = lt - c1
        a = sstep(0.3, 1.2, l)
        PT = {"hand": (150, -420), "hand_kind": "open", "rhand": (-30, -262), "head": 4 + 2 * math.sin(t * 0.5), "lean": 3,
              "jaw": jaw(an, "TAHMINEH", t, 7), "wind": 0.4}

        def before(c_, cam_):
            V.vision(c_, cam_, a, lambda cv: horse(cv, 400 - 20 * l, 600, 0.2, -1, Z.mount("sohrab", Z.rider_pose(t), t, "walk",
                                                                                         t * 0.8), t), (230, 226, 255), 0.5, 3.0)
        N.window_alone(an, c, t, l, c2 - c1 + 0.4, "w407c", PT, 0.05, before=before)

    def home():
        l = lt - c2
        a = sstep(0.4, 1.4, l)
        up = sstep(0.8, 1.8, l)
        PT = {"hand": (mix(150, 170, up), mix(-420, -470, up)), "hand_kind": "open", "rhand": (-30, -262), "head": mix(4, -10, up),
              "lean": 3, "jaw": jaw(an, "TAHMINEH", t, 7), "wind": 0.4}

        def before(c_, cam_):
            def draw(cv):
                horse(cv, 330 + 12 * l, 640, 0.24, 1, rakhsh(Z.rider_pose(t), t, "walk", t * 0.8), t)
                horse(cv, 480 + 12 * l, 646, 0.22, 1, Z.mount("sohrab", Z.rider_pose(t, head=-4), t, "walk", t * 0.8 + 0.4), t)
            V.vision(c_, cam_, a, draw, (255, 230, 200), 0.5, 3.0)
        N.window_alone(an, c, t, l, dur - c2, "w407d", PT, 0.06, (520, 680), 0.12, before=before)

    cuts(c, lt, [(0.0, rider), (c0, news), (c1, road), (c2, home)], 0.35)


# ================================================================== S08 her lament
def p40_s08(an, c, t):
    """Tahmineh close, her hand flung out; a pale red Rostam with his mace in the dark of the room: 'Rostam! Did your
    heart not tell you? Could you not see that he was your son?' -- at the window she sinks to her knees, her hands over
    her face: 'And you, my son... why did you go so far? Why did you leave me all alone?' -- close, her hand on her own
    arm; in the window's sky a pale memory of her tying the jewel on his arm, the jewel glowing: 'I tied your father's
    jewel on your arm, my son... and still it could not save you.'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def accuse():
        a = sstep(0.6, 1.6, lt)
        g = sstep(0.1, 0.6, lt)
        PT = {"hand": (mix(60, 200, g), mix(-300, -460, g)), "hand_kind": "open", "rhand": (-30, -262), "head": -6 + 2 * math.sin(t * 1.7),
              "lean": -4 * g, "jaw": jaw(an, "TAHMINEH", t, 8), "wind": 0.5}

        def extra(c_, cam_):
            Q.pale(c_, cam_, a, lambda cv: person(cv, 330, 1080, 0.72, 1, Q.p_foot(t, 0.0, -2, (110, -330), "oxmace", 12, stance=(58, 48),
                                                                                   wind=0.7), t, "rostam"),
                   (255, 140, 120), 0.4, back=(30, 6, 10), r=320, cx=330, cy=820)
        Y.single(an, c, t, lt, c1 + 0.4, "t408", room_set(extra), [(700, 1520, 1.9, -1, PT, TAHM, "t:")], NIGHTR, 0.06, (600, 640))

    def sink():
        l = lt - c1
        k = sstep(0.2, 1.4, l)
        PT = {"hand": (mix(150, 54, k), mix(-420, -478, k)), "hand_kind": "open", "rhand": (-30, -262),
              "head": mix(4, 16, k) + 2 * math.sin(t * 1.4), "lean": 6 * k, "jaw": jaw(an, "TAHMINEH", t, 7), "wind": 0.4}
        N.window_alone(an, c, t, l, c2 - c1 + 0.4, "w408b", PT, 0.05, (540, 720), tx=780, ts=1.45)

    def jewel():
        l = lt - c2
        a = sstep(0.3, 1.3, l)
        u = sstep(1.2, 2.6, l)
        PT = {"hand": (60, -380), "hand_kind": "open", "rhand": (-20, -400), "rhand_kind": "open", "head": 14 + 2 * math.sin(t * 0.8),
              "lean": 4, "jaw": jaw(an, "TAHMINEH", t, 7), "wind": 0.4}

        def extra(c_, cam_):
            G.vis(c_, cam_, a, lambda cv: G.jewel_tie(cv, t, 400, 940, 0.5, u), 400, 720, 300, col=(255, 226, 200), back=(14, 10, 30))

        def after(c_, cam_):
            p = A("v:hand_up")
            if p:
                gem(c_, p[0], p[1], 9, t, a * sstep(1.8, 2.8, l), 2.0, 1.2)
        Y.single(an, c, t, l, dur - c2, "t408c", room_set(extra), [(790, 1520, 1.85, -1, PT, TAHM, "t:")], NIGHTR, 0.06, (620, 640),
                 after=after)

    cuts(c, lt, [(0.0, accuse), (c1, sink), (c2, jewel)], 0.35)


# ================================================================== S09 the last year
def p40_s09(an, c, t):
    """The courtyard of Samangan: Tahmineh holds the head of Sohrab's riderless colt, her face against its neck: 'She held
    his armour and his clothes to her heart, and cut the tail of his horse, as mourners do.' -- she hands his things to
    the poor at the palace gate: 'She gave all his things to the poor.' -- her window as the seasons pass (the moon
    waxing and waning, leaves, snow, blossom), she sits by it with her head bowed; then she is gone, and in the sky a
    pale mother and son meet: 'She lived one more year after her son... then she died of grief, and her soul went to
    Sohrab.'"""
    lt, dur = loc(an, "S09", t)
    L = [LN(P, "S09", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def colt():
        focus, zoom = (560, 760), 1.0 + 0.04 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        P07.courtyard(an, c, t, cam, "c409")
        lean = 14 + 4 * math.sin(t * 0.9)

        def fc(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 720, 1080, 0.82, -1, {"gait": "stand", "saddle": True, "wind": 0.5, "neck": 12 + 3 * math.sin(t * 0.8),
                                               "head": 8 + 3 * math.sin(t * 1.1), "tail": 4 * math.sin(t * 0.9)}, t)
        an.figures(c, fc, COLT, BOX, alpha=185)

        def ft(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 390, 1080, 1.12, 1, {"hand": (170, -420), "hand_kind": "open", "rhand": (130, -400), "rhand_kind": "open",
                                                "head": 20 + 2 * math.sin(t * 1.1), "lean": lean, "wind": 0.4}, t, TAHM)
        an.figures(c, ft, MORN, BOX, alpha=175)
        vig(an, c, 150)

    def poor():
        l = lt - c1
        g = sstep(0.4, 1.4, l)
        PT = {"hand": (mix(80, 190, g), mix(-300, -340, g)), "hand_kind": "open", "rhand": (mix(-30, 130, g), mix(-262, -330, g)),
              "rhand_kind": "open", "head": 16, "lean": 6 * g, "wind": 0.4}
        people = [(360, 1180, 1.1, 1, PT, TAHM, "t:"),
                  (720, 1180, 0.9, -1, Z8.kneel_p(t, 16, 10, (mix(100, 200, g), mix(-300, -350, g)), "open", (60, -280), "open"),
                   "herdsman", ""),
                  (900, 1180, 0.72, -1, {"hand": (110, -330), "hand_kind": "open", "rhand": (-30, -262), "head": 6, "wind": 0.5}, "boy", "")]

        def after(c_, cam_):
            p = A("t:hand")
            if p:
                c_.drawPath(spath([(p[0] - 20, p[1] + 6), (p[0] - 6, p[1] - 22), (p[0] + 22, p[1] - 18), (p[0] + 30, p[1] + 8),
                                   (p[0] + 6, p[1] + 20)]), paint(C(170, 120, 60)))
        Y.single(an, c, t, l, c2 - c1 + 0.4, "c409b", lambda an_, c_, t_, cam, key: P07.courtyard(an_, c_, t_, cam, key), people, MORN,
                 0.05, (560, 760), anchors=True, after=after)

    def year():
        l = lt - c2
        d = dur - c2
        gone = sstep(d - 3.0, d - 2.0, l)
        a = sstep(d - 2.6, d - 1.4, l)
        focus, zoom = (540, 700), 1.0 + 0.04 * ease(l / d)
        cam = Cam(c, focus, zoom)
        P07.months_window(an, c, t, cam, 450, 1010, 420, 740, 4.0 + 2.2 * l, "m409c")
        if gone < 0.99:
            def ft(cc):
                with Cam(cc, focus, zoom)(1.0):
                    seated(cc, 800, 1330, 1.45, -1, {"hand": (110, -290), "hand_kind": "open", "rhand": (60, -280), "head": 22,
                                                     "lean": 10, "wind": 0.3}, t, TAHM)
            c.saveLayerAlpha(None, int(255 * (1 - gone)))
            an.figures(c, ft, NIGHTR, BOX, alpha=165)
            c.restore()

        def draw(cv):
            person(cv, 400, 760 - 30 * a, 0.5, 1, {"hand": (150, -400), "hand_kind": "open", "rhand": (-30, -262), "head": -4,
                                                   "wind": 0.6}, t, TAHM)
            person(cv, 560, 760 - 30 * a, 0.56, -1, {"hand": (150, -400), "hand_kind": "open", "rhand": (-30, -262), "head": -2,
                                                     "wind": 0.6}, t, "young_sohrab")
        V.vision(c, cam, a, draw, (255, 230, 210), 0.5, 3.0)
        vig(an, c, 165)

    cuts(c, lt, [(0.0, colt), (c1, poor), (c2, year)], 0.4)


# ================================================================== S10 + END Ferdowsi
def p40_s10(an, c, t):
    """Wide and low under the verse card: Ferdowsi writing at his lectern by the lamp, under the moon window: 'This is a
    story full of tears... and every tender heart is angry with Rostam.' -- closer: he lays down his pen, closes the book
    and lifts his head to the moon: 'So ends the story of Rostam and Sohrab, from the Shahnameh of Ferdowsi.' (END)"""
    lt = t - an.start["S10"]
    dur = an.end["END"] - an.start["S10"]
    L = [LN(P, "S10", k) for k in range(2)]
    c1 = L[1][0] - 0.4

    def verse():
        poet(an, c, t, 0.5 + 0.03 * ease(lt / (c1 + 0.4)), (540, 1060), 1.0, 0.0, 0.0, "po410")

    def close():
        l = lt - c1
        cl = sstep(0.6, 2.4, l)
        lk = sstep(2.8, 4.2, l)
        poet(an, c, t, 1.0 + 0.06 * ease(l / (dur - c1)), (560, 640), 1.0 - cl, lk, cl, "po410b")

    cuts(c, lt, [(0.0, verse), (c1, close)], 0.5)


P40 = {"S01": p40_s01, "TITLE": p40_s01, "S02": p40_s02, "S03": p40_s03, "S04": p40_s04, "S05": p40_s05, "S06": p40_s06,
       "S07": p40_s07, "S08": p40_s08, "S09": p40_s09, "S10": p40_s10, "END": p40_s10}
SHIFT40 = {}

register(P40, SHIFT40)
