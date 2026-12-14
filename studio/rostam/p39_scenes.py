"""Part 39 (Rostam's Grief; row 20 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p38_scenes (and through it parts 15-37's helpers) and registers part 39's shots.
New here, to reuse: burning() (Rostam's green pavilion on fire at night: flames along the roof, smoke, sparks, red
light; `char` burns it down to a smoking black frame), ruin_plain() (the camp after the fire, wide under the night sky,
the black ruin smoking far off), coffin() + drape() (a narrow coffin, puppet pen, and its yellow brocade in colour;
legs=False for one carried), bearers() (two men carrying a coffin on a pole between their shoulders), robe39()
(p38's on_robe with a `mid` hook between Sohrab's pass and Rostam's), silk() (royal silk drawn over a body lying on
its back), star_wheel() (the turning sky), noose_king() (a pale king pulled off his throne by a noose), dawn_set()
(p33's dawn field as a setfn for Y.single, with an extra hook), window_alone() (Tahmineh alone at the moon window in
Samangan), BLAZE / DAWNR rims. Line timings come from p39/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p05_scenes as P05
import p07_scenes as P07
import p09_scenes as P09
import p11_scenes as P11
import p13_scenes as P13
import p21_scenes as K
import p22_scenes as Z22
import p24_scenes as T24
import p25_scenes as Y
import p26_scenes as Z26
import p27_scenes as T
import p28_scenes as V
import p29_scenes as R
import p32_scenes as R32
import p33_scenes as Q
import p34_scenes as Q34
import p35_scenes as F
import p36_scenes as G
import p37_scenes as Z
import p38_scenes as Z8
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, ground
from p05_scenes import register
from p07_scenes import LN, gem, seated
from p09_scenes import flick
from p11_scenes import COLT
from p13_scenes import cuts

P = "p39"
GOLDR, MOONR, NIGHT, FIRE, DUSKR = R.GOLDR, Z8.MOONR, Z8.NIGHT, Y.FIRE, Z.DUSKR
GUDARZ, TUS, GIV, SOLDIER, ZAVAREH, HOOMAN = Z.GUDARZ, Z.TUS, Z.K.GIV, Z.SOLDIER, R32.ZAVAREH, P13.HOOMAN
BLAZE = (255, 132, 64)                    # rim of people before the burning tent
DAWNR = (255, 204, 178)                   # rim at sunrise
BOX = (0, 0, 1080, 1700)
rakhsh = R.rakhsh


# ------------------------------------------------------------------ sets and props
def roof_y(lx):
    """Height (local units, up is negative) of T.pavilion's outline at local x."""
    a = abs(lx)
    if a >= 220:
        return 0.0
    if a >= 206:
        return -160.0 * (220 - a) / 14
    return -160.0 - 170.0 * (1 - (a / 206.0) ** 1.6)


def burning(an, c, t, cam, key, fire=1.0, char=0.0, gy=1330, field=1040, tx=690, ts=1.1):
    """Night in the camp before Rostam's green pavilion, the pavilion on fire (p32's green_night): fire 0..1 = how high
    the flames are, char 0..1 burns it down to a smoking black frame; red light on the ground, smoke over everything."""
    T24.camp_night(an, c, t, cam, key, field, 740, 930)
    fl = flick(t, 1.3)
    heat = clamp(fire + 0.4 * char)
    sq = 1 - 0.75 * char
    with cam(0.8):
        S.glow(c, tx, field - 220, 980, (255, 96, 36), 170 * fire * fl)
        for k in range(8):
            u = (t * 0.07 + k / 8) % 1.0
            S.radial(c, tx - 40 + 260 * u + 40 * math.sin(t * 0.4 + k), field - 240 * ts * sq - 820 * u, 120 + 260 * u,
                     [(0, (34, 22, 24, int(190 * (1 - u) * heat))), (1, (34, 22, 24, 0))])
        if char < 0.99:
            col = mixc(mixc(T.PAVS["rostam"][2], (20, 30, 24), 0.45), (14, 8, 8), clamp(0.6 * fire + char))
            c.save()
            c.translate(0, (field + 40) * (1 - sq))
            c.scale(1, sq)
            T.pavilion(c, tx, field + 40, ts, t, col, None, mixc(T.GOLD, (60, 24, 10), clamp(fire + char)), door=1.0, shade=0.6)
            c.restore()
        if char > 0.01:
            for k in range(26):
                ex = tx + (k / 25 - 0.5) * 470 * ts
                g = 120 + 70 * math.sin(t * 3 + k) ** 2
                c.drawCircle(ex, field + 34 - 8 * math.sin(k * 2.1), 3 + 2 * abs(math.sin(k)), paint(C(255, g, 40, 220 * char)))
            S.glow(c, tx, field + 20, 320, (255, 90, 30), 90 * char * fl)
        if fire > 0.01:
            for k in range(12):
                lx = -210 + 420 * k / 11
                y = field + 40 + roof_y(lx) * ts * sq + 26
                sc = (0.9 + 1.5 * fire) * (0.55 + 0.6 * abs(math.sin(k * 1.7 + 0.5))) * (1 + 0.18 * math.sin(t * 2.6 + k * 2.3))
                S.flame(c, tx + lx * ts, y, sc * (1 - 0.5 * char), t, k * 1.3, clamp(fire * 1.2))
            for k, (lx, big) in enumerate(((-60, 2.6), (10, 3.3), (80, 2.4))):
                S.flame(c, tx + lx * ts, field + 40 + roof_y(lx) * ts * sq + 60, big * fire * (1 - 0.5 * char)
                        * (1 + 0.12 * math.sin(t * 2.1 + k)), t, 20 + k * 1.7, clamp(fire * 1.3 - 0.2))
            for k in range(5):
                S.flame(c, tx + (-180 + 90 * k) * ts, field + 44, 1.2 * fire, t, 7 + k, clamp(fire))
            sp = get(an, "sp39", lambda: [(random.Random(k).uniform(-200, 200), random.Random(k + 1).uniform(40, 120),
                                           random.Random(k + 2).uniform(0, 1)) for k in range(60)])
            p = skia.Paint(AntiAlias=True)
            for (sx, spd, ph) in sp:
                u = (t * spd / 160 + ph) % 1.0
                p.setColor(C(255, 190, 90, 230 * (1 - u) * fire))
                c.drawCircle(tx + sx * ts + 40 * math.sin(t * 2 + ph * 9) * u, field - 120 - u * 700, 2.6 * (1 - 0.5 * u), p)
    with cam(1.0):
        ground(c, gy - 230, (54, 28, 22), (10, 6, 8))
        S.glow(c, 545, gy - 60, 640, (255, 120, 60), (40 + 90 * fire + 30 * char) * fl)


def bset(fire=1.0, char=0.0, **kw):
    """burning() as a setfn for Y.single."""
    return lambda an_, c_, t_, cam, key: burning(an_, c_, t_, cam, key, fire, char, **kw)


def ruin_plain(an, c, t, cam, key, gy=880, rx=720, smoke=1.0):
    """The camp after the fire, wide under the night sky: far ridges, the dark plain, the black ruin of the green
    pavilion smoking at rx with its embers."""
    S.lin(c, 0, gy, [(0, (6, 8, 24)), (0.6, (20, 22, 52)), (1, (66, 46, 66))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(170, gy - 40, 397)).draw(c, t, 0.9, gy - 40)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 60, 40, 398, 8, 4, 0.3),
                                      S.make_ridge(-600, 1700, gy - 22, 14, 399)))
    with cam(0.3):
        S.ridge(c, rg[0], (34, 30, 58))
    with cam(0.5):
        S.ridge(c, rg[1], (26, 20, 38))
    fl = flick(t, 2.2)
    with cam(0.8):
        ground(c, gy, (50, 30, 32), (10, 6, 8))
        for k in range(7):
            u = (t * 0.06 + k / 7) % 1.0
            S.radial(c, rx - 20 + 200 * u + 30 * math.sin(t * 0.5 + k), gy - 30 - 560 * u, 50 + 160 * u,
                     [(0, (40, 28, 30, int(150 * (1 - u) * smoke))), (1, (40, 28, 30, 0))])
        S.glow(c, rx, gy - 6, 240, (255, 96, 36), 110 * fl)
        pt = paint(C(*INK))
        for k in range(7):
            h = (18, 42, 26, 58, 30, 46, 16)[k]
            x = rx + (k - 3) * 30
            c.drawPath(ppath([(x - 5, gy + 2), (x + 5, gy + 2), (x + 3, gy - h), (x - 3, gy - h + 4)]), pt)
        for k in range(16):
            g = 110 + 80 * math.sin(t * 3 + k) ** 2
            c.drawCircle(rx + (k / 15 - 0.5) * 230, gy + 1 - 3 * math.sin(k * 1.9), 2.2, paint(C(255, g, 40, 220)))


def coffin(cc, x, y, s, legs=True):
    """A narrow coffin (puppet pen) on y, centred on x: a long box with a ridged lid, about 490 x 140 at s=1 (legs=True:
    standing on a low bier; legs=False: its bottom at y, as when carried)."""
    anim.begin_fig(cc, (x - 270 * s, y - 180 * s, x + 270 * s, y + 20 * s))
    cc.save()
    cc.translate(x, y)
    cc.scale(s, s)
    b = -22 if legs else 0
    fillp(cc, ppath([(-226, b), (226, b), (234, b - 84), (-234, b - 84)]))
    fillp(cc, ppath([(-246, b - 80), (246, b - 80), (238, b - 98), (-238, b - 98)]))
    fillp(cc, spath([(-234, b - 96, 0), (-200, b - 120), (200, b - 120), (234, b - 96, 0)]))
    if legs:
        for px in (-190, -64, 64, 190):
            fillp(cc, ppath([(px - 9, 0), (px + 9, 0), (px + 7, b), (px - 7, b)]))
    cc.restore()
    cc.restore()


def drape(c, x, y, s, a=1.0, legs=True):
    """The yellow brocade over a coffin() (plain paint, same coordinates)."""
    if a <= 0.01:
        return
    b = -22 if legs else 0
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, b - 122), skia.Point(0, b - 24)],
                                               [C(252, 220, 128, 255 * a), C(176, 124, 52, 255 * a)]))
    c.drawPath(spath([(-238, b - 30, 0), (-236, b - 96, 0), (-200, b - 122), (200, b - 122), (236, b - 96, 0), (238, b - 30, 0),
                      (150, b - 22), (0, b - 26), (-150, b - 22)]), p)
    dot = paint(C(150, 40, 36, 210 * a))
    for k in range(16):
        c.drawCircle(-210 + 28 * k, b - 40, 3.2, dot)
    line = paint(C(150, 40, 36, 150 * a))
    c.drawRect(skia.Rect.MakeLTRB(-220, b - 104, 220, b - 100), line)
    c.restore()


def bearers(cc, x, y, s, t, ph, face=1, look=None, walk=True):
    """Two men carrying a coffin on a pole between their shoulders, walking toward face (puppet pen); the coffin is
    centred on x at y - 460 s. Returns (cx, cy, cs) for drape(..., legs=False)."""
    look = look or SOLDIER
    for k, d in enumerate((-1, 1)):
        bx = x + d * 300 * s * face
        P_ = {"mode": "walk" if walk else "stand", "phase": ph + 0.5 * k, "stride": 13, "head": 8 + 2 * math.sin(t + k),
              "wind": 0.5, "seed": k,
              "hand": (70, -452) if d < 0 else (40, -300), "hand_kind": "fist",
              "rhand": (-30, -262) if d < 0 else (-70, -452), "rhand_kind": "fist"}
        person(cc, bx, y, s, face, P_, t, look)
    py = y - 460 * s
    fillp(cc, ppath([(x - 330 * s, py - 6 * s), (x + 330 * s, py - 6 * s), (x + 330 * s, py + 6 * s), (x - 330 * s, py + 6 * s)]))
    coffin(cc, x, py, 0.78 * s, legs=False)
    return x, py, 0.78 * s


def robe39(an, c, t, PS, PR, zoom, focus, key, before=None, mid=None, after=None, rx=None, people=(), gem_a=0.6, sx=380, gy=880):
    """p38's on_robe (Sohrab on the robe by the moonlit stream, Rostam kneeling at his side) with a mid(c, cam) hook
    drawn after Sohrab's pass and before Rostam's; people stand behind in their own passes."""
    rx = sx + 150 if rx is None else rx
    cam = Cam(c, focus, zoom)
    Z8.stream_night(an, c, t, cam, key, gy - 160)
    with cam(1.0):
        Z8.robe(c, sx - 40, sx + 520, gy + 6)
    if before:
        before(c, cam)

    def fs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("s:")
            person(cc, sx, gy, G.SS, -1, PS, t, "sohrab")
            tag("")

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, rx, gy, G.RS, 1, PR, t, "rostam")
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
    for e in people:
        fp(c, e)
    Pen.mode = "fill"
    for e in people:
        an.figures(c, lambda cc, e=e: fp(cc, e), e[7], BOX, alpha=165)
    an.figures(c, fs, COLT, BOX, alpha=200)
    p = A("s:hand_up")
    if p and gem_a > 0.01:
        gem(c, p[0], p[1], 6.5 * zoom, t, gem_a, 2.0, 0.9)
    if mid:
        mid(c, cam)
    if PR is not None:
        an.figures(c, fr, GOLDR, BOX, alpha=185)
    if after:
        after(c, cam)
    vig(an, c, 160)
    return cam


def silk(c, sx, gy, k, a=1.0):
    """Royal silk drawn over Sohrab lying on his back on the robe (feet at sx, head to the right, ground gy; world, under
    cam(1.0)): k 0..1 draws it from his feet up over his face."""
    if k <= 0.01:
        return
    x0, x1 = sx - 26, sx + 486
    xe = mix(x0 + 30, x1, ease(k))
    y = gy - 58
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - 44), skia.Point(0, gy + 6)],
                                               [C(244, 200, 110, 250 * a), C(150, 92, 36, 250 * a)]))
    top = [(x0, gy + 6, 0), (x0 + 8, y - 16), (mix(x0, xe, 0.3), y - 30), (mix(x0, xe, 0.62), y - 40), (mix(x0, xe, 0.85), y - 30),
           (xe - 10, y - 34), (xe, y - 8), (xe + 6, gy + 6, 0)]
    c.drawPath(spath(top), p)
    fold = skia.Paint(AntiAlias=True, Color=C(120, 70, 24, 120 * a))
    fold.setStyle(skia.Paint.kStroke_Style)
    fold.setStrokeWidth(2.4)
    for i in range(1, int((xe - x0) / 70) + 1):
        fx = x0 + 70 * i
        c.drawLine(fx, y - 26, fx + 14, gy + 2, fold)
    dot = paint(C(140, 36, 30, 190 * a))
    for i in range(int((xe - x0 - 20) / 30)):
        c.drawCircle(x0 + 18 + 30 * i, y - 2, 2.8, dot)


def star_wheel(c, t, cx, cy, a=1.0):
    """The turning sky: rings of stars wheeling slowly about (cx, cy), alternate rings turning the other way."""
    if a <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    arc = skia.Paint(AntiAlias=True, Color=C(200, 200, 255, 26 * a))
    arc.setStyle(skia.Paint.kStroke_Style)
    arc.setStrokeWidth(1.4)
    for ring in range(5):
        r = 130 + ring * 105
        c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - 0.62 * r, cx + r, cy + 0.62 * r), arc)
        n = 12 + ring * 6
        for i in range(n):
            ang = i / n * math.tau + t * (0.06 + 0.012 * ring) * (1 if ring % 2 else -1)
            tw = 0.55 + 0.45 * math.sin(t * 2.0 + i * 1.7 + ring)
            p.setColor(C(240, 236, 255, 200 * a * tw))
            c.drawCircle(cx + r * math.cos(ang), cy + 0.62 * r * math.sin(ang), 2.0 + 0.4 * ring, p)


def noose_king(cv, t, x, y, s, u):
    """A king on his throne; a noose from the sky round his neck pulls him up and off it (u 0..1). For a pale vision
    (puppet pen)."""
    P11.throne(cv, x, y, s, 1)
    k = ease(u)
    px, py = x + 12 * s, y - 160 * s
    th = math.radians(-30 * k)
    dx, dy = 70 * s * k, -300 * s * k
    cv.save()
    cv.translate(px + dx, py + dy)
    cv.rotate(-30 * k)
    cv.translate(-px, -py)
    seated(cv, px, py, s, 1, {"hand": (mix(90, 150, k), mix(-300, -470, k)), "hand_kind": "open",
                              "rhand": (mix(-30, -100, k), mix(-262, -430, k)), "rhand_kind": "open",
                              "head": mix(4, -16, k) + 1.5 * math.sin(t), "wind": 0.5}, t, "king")
    cv.restore()
    rx_, ry_ = 14 * s, -330 * s
    nx = px + dx + rx_ * math.cos(th) - ry_ * math.sin(th)
    ny = py + dy + rx_ * math.sin(th) + ry_ * math.cos(th)
    rp = skia.Paint(AntiAlias=True, Color=C(255, 255, 255))
    rp.setStyle(skia.Paint.kStroke_Style)
    rp.setStrokeWidth(4 * s + 1)
    path = skia.Path()
    path.moveTo(x + 40 * s, y - 1700 * s)
    path.quadTo(nx + 30 * s, ny - 400 * s, nx, ny - 26 * s)
    cv.drawPath(path, rp)
    cv.drawOval(skia.Rect.MakeLTRB(nx - 34 * s, ny - 26 * s, nx + 34 * s, ny + 14 * s), rp)


def dawn_set(mood, extra=None, armies=1.0):
    """p33's dawn field as a setfn for Y.single; extra(c, cam) draws over the set (a vision in the sky)."""
    def fn(an_, c_, t_, cam, key):
        Q.dawn(an_, c_, t_, cam, key, 880, mood, armies)
        if extra:
            extra(c_, cam)
    return fn


def window_alone(an, c, t, lt, dur, key, PT, zk=0.05, focus=(540, 700), zoom0=0.0, tx=790, ts=1.5, before=None):
    """Tahmineh alone at the moon window in Samangan (the window at the left, a lamp at the right), facing it."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    P05.moon_window(an, c, t, cam, 450, 1010, 420, 740, 0.0, key)
    with cam(0.6):
        S.hanging_lamp(c, 1000, 250, 1.1, t, 110, 3.0)
        S.glow(c, 1000, 560, 520, (255, 170, 90), 80 * flick(t))
    if before:
        before(c, cam)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("t:")
            person(cc, tx, 1330, ts, -1, PT, t, "tahmineh")
            tag("")
    an.figures(c, figs, P09.NIGHT, (0, 150, 1080, 1500), anchors=True)
    vig(an, c, 170)
    return cam


def kneel_dust(t, k, seed=0.0, face_lean=8.0):
    """A soldier kneeling, both hands raised over his head to pour dust on it (k 0..1)."""
    return {"mode": "kneel", "lean": face_lean, "head": 14 + 6 * k + 2 * math.sin(t * 0.8 + seed), "wind": 0.5,
            "hand": F.kreach((mix(90, 40, k), mix(-300, -590, k)), face_lean), "hand_kind": "open",
            "rhand": F.kreach((mix(40, 10, k), mix(-290, -580, k)), face_lean), "rhand_kind": "open"}


# ================================================================== S01 + TITLE (hook)
def p39_s01(an, c, t):
    """Hook + title: at night the green pavilion is on fire; Rostam before it throws out his arm: 'Burn it! The tent,
    the throne... burn it all!' -- close, the fire behind him, his head sinks: 'What use is a throne to me now...
    without my son?' -- wide, the pavilion blazing, soldiers kneeling (the title comes up)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    c2 = an.start["TITLE"] - an.start["S01"]

    def shout():
        k = sstep(0.4, 1.0, lt)
        PR = Z.stand_p(t, jaw(an, "ROSTAM", t, 9), -6 * k, (mix(60, 230, k), mix(-300, -470, k)), "open", lean=-4 * k)
        Y.single(an, c, t, lt, c1 + 0.4, "b391", bset(1.0), [(250, 1330, 1.42, 1, PR, "rostam", "r:")], BLAZE, 0.05, (520, 760))

    def bow():
        l = lt - c1
        k = sstep(L[1][1] - c1 - 1.6, L[1][1] - c1 - 0.4, l)
        PR = Z.stand_p(t, jaw(an, "ROSTAM", t, 8), mix(4, 26, k), (mix(140, 80, k), mix(-400, -300, k)), "open", lean=6 * k)
        Y.single(an, c, t, l, c2 - c1 + 0.4, "b391b", bset(1.0), [(340, 1660, 1.9, 1, PR, "rostam", "r:")], BLAZE, 0.05, (480, 640))

    def title():
        l = lt - c2
        PR = Z.stand_p(t, 0.0, 22, (70, -300), "fist", lean=6)
        people = [(150, 1330, 1.0, 1, PR, "rostam", "r:")]
        people += [(x, 1330, 0.9, -1, Z8.kneel_p(t, 20, 24, (110, -300), "fist", (70, -290), "fist"), SOLDIER, "") for x in (880, 1010)]
        Y.single(an, c, t, l, dur - c2, "b391c", bset(1.0), people, BLAZE, 0.04, (560, 760))

    cuts(c, lt, [(0.0, shout), (c1, bow), (c2, title)], 0.35)


# ================================================================== S02 recap
def p39_s02(an, c, t):
    """A red memory at sunset: Rostam on Sohrab's chest, the dagger high: 'Rostam had killed his own son, Sohrab, in
    battle... without knowing who he was.' -- Kavus on his throne turns his head away, his hand raised: 'King Kavus would
    not send the antidote...' -- by the moonlit stream Sohrab lies still on the robe, Rostam kneeling bowed over him:
    '...and by the moonlit stream, Sohrab died.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(2)]
    c1 = L[1][0] - 0.3
    c2 = L[1][0] + 2.7

    def stab():
        up = sstep(0.3, 1.6, lt)
        PS = Q34.down(t, beg=0.4 * (1 - up), lift=0.4, turn=0.3)
        PR = Q34.knee(t, up, lean=0.3 * up, dagger=True, look=0.6)

        def after(c_, cam_):
            Q34.glint(c_, A("r:tip"), t, sstep(1.4, 2.2, lt) * (0.6 + 0.4 * math.sin(t * 5)))
            c_.drawRect(skia.Rect.MakeLTRB(0, -400, W, H + 400), paint(C(80, 0, 6, 70)))
        F.two_down(an, c, t, PS, PR, 1.2 + 0.05 * ease(lt / (c1 + 0.4)), focus=(560, 540), key="f392", warm=0.9, dusk=0.2,
                   after=after)

    def refuse():
        l = lt - c1
        k = sstep(0.4, 1.2, l)
        PK = Z8.pk(t, 0.0, 0.0, mix(-4, 14, k), hand=(mix(110, 150, k), mix(-300, -430, k)))
        Z8.court38(an, c, t, l, c2 - c1 + 0.4, "k392", PK, Z8.NOBLES(t), 0.06, (790, 720), 0.9)

    def died():
        l = lt - c2
        PS = G.dying(t, 0.0, 0.0, 0.0)
        PR = Z8.kneel_p(t, 28, 30, (210, -80), "open", (170, -60), "open")
        robe39(an, c, t, PS, PR, 1.2 + 0.05 * ease(l / (dur - c2)), (600, 760), "s392", gem_a=0.35)

    cuts(c, lt, [(0.0, stab), (c1, refuse), (c2, died)], 0.35)


# ================================================================== S03 the lament goes on
def p39_s03(an, c, t):
    """By the moonlit stream, Rostam kneeling at his dead son's side: 'What can I say? I killed him for nothing. I turned
    his bright day into night.' -- kneeling on the dark plain, pale red shadows of Sam and Zal in the sky, Zal's hand
    raised against him: 'The whole family of Sam will curse me... and call me a man without faith.' -- a pale vision: a
    little boy beside a cypress grows into a tall young warrior, as tall as the tree: 'Who could have known that my
    little boy would grow as tall as a cypress... so soon?'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def night():
        PS = G.dying(t, 0.0, 0.0, 0.0)
        PR = Z8.kneel_p(t, 24, 16, (230, -90), "open", (180, -80), "open", jaw(an, "ROSTAM", t, 7))
        robe39(an, c, t, PS, PR, 1.36 + 0.05 * ease(lt / (c1 + 0.4)), (640, 760), "s393", gem_a=0.35)

    def curse():
        l = lt - c1
        a = sstep(0.6, 1.8, l)
        PR = Z8.kneel_p(t, 10, -6, (150, -300), "fist", (110, -290), "fist", jaw(an, "ROSTAM", t, 7))

        def before(c_, cam_):
            def draw(cv):
                person(cv, 620, 900, 0.5, -1, {"hand_kind": "mace", "hand": (110, -330), "mace": 14, "head": 8, "wind": 0.6,
                                               "stance": (58, 48), "rhand": (-30, -262)}, t, Y.SAM)
                person(cv, 830, 900, 0.46, -1, {"hand": (150, -440), "hand_kind": "open", "rhand": (-30, -262), "head": 4,
                                                "wind": 0.4}, t, Z8.ZAL)
            Q.pale(c_, cam_, a, draw, (255, 150, 120), 0.4, back=(30, 6, 10), r=280, cx=730, cy=640)
        Z.foot37(an, c, t, l, c2 - c1 + 0.4, "c393b", [(330, 1380, 1.55, 1, PR, "rostam", "r:", GOLDR)], NIGHT, 0.06, (480, 700),
                 before=before)

    def cypress():
        l = lt - c2
        a = sstep(0.3, 1.2, l)
        u = sstep(1.2, 3.6, l)
        PR = Z8.kneel_p(t, 14, -10, (160, -330), "open", (120, -320), "open", jaw(an, "ROSTAM", t, 7))

        def before(c_, cam_):
            def draw(cv):
                P07.cypress(cv, 840, 960, 540, t, 1.0)
                if u < 0.99:
                    cv.saveLayerAlpha(None, int(255 * (1 - u)))
                    person(cv, 690, 960, 0.34, 1, {"hand": (60, -300), "head": -8, "wind": 0.4}, t, "young_sohrab")
                    cv.restore()
                if u > 0.01:
                    cv.saveLayerAlpha(None, int(255 * u))
                    person(cv, 680, 960, 0.98, 1, {"hand": (60, -300), "head": -4, "wind": 0.6}, t, "sohrab")
                    cv.restore()
            Q.pale(c_, cam_, a, draw, (255, 222, 180), 0.4, back=(14, 10, 30), r=300, cx=760, cy=640)
        Z.foot37(an, c, t, l, dur - c2, "c393c", [(300, 1380, 1.55, 1, PR, "rostam", "r:", GOLDR)], NIGHT, 0.05, (470, 700),
                 before=before)

    cuts(c, lt, [(0.0, night), (c1, curse), (c2, cypress)], 0.35)


# ================================================================== S04 the silk and the coffin
def p39_s04(an, c, t):
    """Close by the stream: Rostam draws a royal silk over his son, from his feet up over his face: 'He had them cover his
    son's face with royal silk.' -- wide and low under the verse card: a narrow coffin on the moonlit bank, Rostam
    kneeling beside it, two soldiers with torches: 'He had longed for a throne and a kingdom... and all he got was a
    narrow coffin.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(2)]
    c1 = L[1][0] - 2.3

    def cover():
        k = sstep(0.5, 3.4, lt)
        PS = G.dying(t, 0.0, 0.0, 0.0)
        reach = mix(0.0, 1.0, k)
        PR = Z8.kneel_p(t, mix(32, 26, k), 26, (mix(120, 330, reach), mix(-40, -70, reach)), "open",
                        (mix(80, 290, reach), mix(-30, -60, reach)), "open")

        def mid(c_, cam_):
            with cam_(1.0):
                silk(c_, 380, 880, k)
        robe39(an, c, t, PS, PR, 1.42 + 0.04 * ease(lt / (c1 + 0.4)), (640, 800), "s394", mid=mid, gem_a=0.3 * (1 - k))

    def box():
        l = lt - c1
        focus, zoom = (540, 880), 1.0 + 0.02 * ease(l / (dur - c1))
        cam = Cam(c, focus, zoom)
        Z8.stream_night(an, c, t, cam, "s394b", 720)

        def fc(cc):
            with Cam(cc, focus, zoom)(1.0):
                coffin(cc, 560, 905, 0.44)
        an.figures(c, fc, MOONR, BOX, alpha=160)
        with cam(1.0):
            drape(c, 560, 905, 0.44)

        def fp(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("a:")
                person(cc, 770, 905, 0.36, -1, {"hand_kind": "torch", "hand": (90, -380), "head": 10, "wind": 0.5}, t, SOLDIER)
                tag("b:")
                person(cc, 840, 905, 0.35, -1, {"hand_kind": "torch", "hand": (80, -370), "head": 12, "wind": 0.5, "seed": 2},
                       t, SOLDIER)
                tag("")
        an.figures(c, fp, FIRE, BOX, alpha=165, anchors=True)
        Z26.torch_light(c, "a:flame", t, 240, 120, 0.2, 1.0)
        Z26.torch_light(c, "b:flame", t, 240, 120, 0.2, 2.0)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 340, 905, 0.42, 1, Z8.kneel_p(t, 22, 28, (130, -280), "open", (90, -270), "open"), t, "rostam")
        an.figures(c, fr, GOLDR, BOX, alpha=185)
        vig(an, c, 155)

    cuts(c, lt, [(0.0, cover), (c1, box)], 0.4)


# ================================================================== S05 the coffin carried; the tent burned
def p39_s05(an, c, t):
    """Night on the plain: two soldiers carry the coffin on a pole between their shoulders, a torch-bearer before them:
    'They carried the coffin from the field, back to Rostam's tent.' -- the green pavilion catches fire, the flames
    climbing its roof, Rostam watching: 'Then they set the great tent on fire... the coloured silks, the golden throne...
    everything.' -- soldiers kneel before the blaze and pour dust on their heads: 'And all his army threw dust on their
    heads.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def carry():
        focus, zoom = (540, 760), 1.0 + 0.04 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        Z.field37(an, c, t, cam, "f395", 880, NIGHT)
        x = mix(330, 520, lt / (c1 + 0.4))
        out = {}

        def fb(cc):
            with Cam(cc, focus, zoom)(1.0):
                out["c"] = bearers(cc, x, 1160, 0.62, t, lt * 1.5)
                tag("a:")
                person(cc, x + 360, 1160, 0.6, 1, {"mode": "walk", "phase": lt * 1.5 + 0.3, "stride": 13, "hand_kind": "torch",
                                                   "hand": (90, -380), "head": 6, "wind": 0.5}, t, SOLDIER)
                tag("")
        an.figures(c, fb, MOONR, BOX, alpha=170, anchors=True)
        with cam(1.0):
            drape(c, *out["c"], legs=False)
        Z26.torch_light(c, "a:flame", t, 360, 130, 0.32, 1.0)
        vig(an, c, 155)

    def fire():
        l = lt - c1
        f = mix(0.12, 1.0, sstep(0.3, 4.4, l))
        PR = Z.stand_p(t, 0.0, 12, (60, -300), "fist", lean=2)
        Y.single(an, c, t, l, c2 - c1 + 0.4, "b395b", bset(f), [(170, 1330, 1.12, 1, PR, "rostam", "r:")], BLAZE, 0.05, (560, 760))

    def dust():
        l = lt - c2
        k = sstep(0.0, 0.9, l)
        people = [(250, 1330, 1.12, 1, kneel_dust(t, k, 0.0), SOLDIER, "k0:"),
                  (840, 1330, 1.1, -1, kneel_dust(t, sstep(0.3, 1.2, l), 2.0), SOLDIER, "k1:")]
        people += [(x, 1170, 0.6, f, Z8.kneel_p(t, 20, 26, (110, -300), "fist", (70, -290), "fist"), SOLDIER, "")
                   for (x, f) in ((470, 1), (590, -1))]

        def after(c_, cam_):
            for nm, sd in (("k0:hand", 1), ("k1:hand", 5)):
                G.dust_fall(c_, A(nm), t, sstep(0.6, 1.4, l), sd)
        Y.single(an, c, t, l, dur - c2, "b395c", bset(1.0), people, BLAZE, 0.05, (540, 760), after=after, anchors=True)

    cuts(c, lt, [(0.0, carry), (c1, fire), (c2, dust)], 0.35)


# ================================================================== S06 his cry
def p39_s06(an, c, t):
    """Rostam close before the burning tent, his hands raised: 'Alas for your face, my son... alas for your strength, and
    your wisdom!' -- he seizes his clothes and tears them, the torn cloth flying: 'Torn from your mother... and your
    father's heart burned forever.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(2)]
    tear = L[1][0] + 0.1
    k = sstep(0.2, 0.9, lt) * (1 - sstep(tear - 0.7, tear - 0.1, lt))
    r = sstep(tear - 0.1, tear + 0.4, lt)
    if r <= 0:
        hand, rhand, kind = (mix(60, 170, k), mix(-300, -520, k)), (mix(-30, 70, k), mix(-262, -500, k)), "open"
    else:
        hand, rhand, kind = (mix(70, 150, r), mix(-400, -380, r)), (mix(40, -70, r), mix(-400, -380, r)), "fist"
    PR = Z.stand_p(t, jaw(an, "ROSTAM", t, 9), -10 * k + mix(0, 14, r), hand, kind, rhand, kind, lean=-4 * k + 3 * r)

    def after(c_, cam_):
        G.shreds(c_, A("r:neck"), tear, lt, 1.5, 1500)
    Y.single(an, c, t, lt, dur, "b396", bset(1.0), [(380, 1650, 1.9, 1, PR, "rostam", "r:")], BLAZE, 0.06, (480, 640), after=after,
             anchors=True)


# ================================================================== S07 the nobles; the turning sky
def p39_s07(an, c, t):
    """The tent burnt down to a smoking black frame; Rostam kneels in the dust and the nobles kneel around him: 'All the
    heroes of King Kavus sat with him in the dust, and tried to comfort him.' -- wide and low under the verse card, the
    rings of stars wheel over the dark camp: 'Such is the way of the turning sky: a crown in one hand... and a noose in
    the other.' -- a pale king on his throne in the sky; a noose drops round his neck and pulls him off: 'When a man sits
    happy under his crown, the noose pulls him down from his throne.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c1 = L[1][0] - 2.3
    c2 = L[2][0] - 0.3

    def ring():
        PR = Z8.kneel_p(t, 22, 26, (120, -280), "open", (80, -270), "open")
        people = [(520, 1190, 0.84, 1, PR, "rostam", "r:")]
        for (x, face, look, sd) in ((120, 1, GUDARZ, 1.0), (290, 1, TUS, 2.0), (790, -1, GIV, 3.0), (960, -1, SOLDIER, 4.0)):
            people.append((x, 1190, 0.74, face, Z8.kneel_p(t, 12, 14 + sd, (110, -300), "open" if sd < 2 else "fist", (60, -290),
                                                           "fist"), look, ""))
        Y.single(an, c, t, lt, c1 + 0.4, "b397", bset(0.22, 0.92), people, BLAZE, 0.05, (540, 760))

    def small_ring(cc, zoom, focus):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, 520, 905, 0.4, 1, Z8.kneel_p(t, 22, 26, (120, -280), "open", (80, -270), "open"), t, "rostam")
            for (x, face, look) in ((380, 1, GUDARZ), (440, 1, TUS), (620, -1, GIV), (690, -1, SOLDIER)):
                person(cc, x, 905, 0.36, face, Z8.kneel_p(t, 12, 16, (110, -300), "fist", (60, -290), "fist"), t, look)

    def wheel():
        l = lt - c1
        focus, zoom = (540, 840), 1.0 + 0.02 * ease(l / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        ruin_plain(an, c, t, cam, "r397b", 880, 760)
        with cam(0.1):
            star_wheel(c, t, 540, 500, sstep(0.0, 1.2, l))
        an.figures(c, lambda cc: small_ring(cc, zoom, focus), DUSKR, BOX, alpha=160)
        vig(an, c, 150)

    def noose():
        l = lt - c2
        a = sstep(0.2, 1.0, l)
        u = sstep(1.6, 3.8, l)
        focus, zoom = (540, 840), 1.0 + 0.03 * ease(l / (dur - c2))
        cam = Cam(c, focus, zoom)
        ruin_plain(an, c, t, cam, "r397c", 880, 760)
        with cam(0.1):
            star_wheel(c, t, 540, 500, 0.35)
        G.vis(c, cam, a, lambda cv: noose_king(cv, t, 470, 800, 0.55, u), 540, 560, 320, col=(255, 222, 190), back=(14, 8, 24))
        an.figures(c, lambda cc: small_ring(cc, zoom, focus), DUSKR, BOX, alpha=160)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, ring), (c1, wheel), (c2, noose)], 0.4)


# ================================================================== S08 Kavus at dawn
def p39_s08(an, c, t):
    """Sunrise on the field: Kavus walks up and stands before Rostam, who kneels in the dust: 'Rostam... from the
    mountains of Alborz to the smallest reed, the turning sky takes everything.' -- wide and low under the verse card,
    the two small on the plain: 'Even if you brought the sky down to the earth... or set the whole world on fire...' --
    Kavus close, a pale Sohrab rising into the sky behind him: '...you could not bring him back. His soul has gone to
    another house.' -- the two, Kavus's hand held out, Rostam lifting his head: 'Fate brought him here with an army, to
    die by your hand. How long will you weep?'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(4)]
    c1 = L[1][0] - 2.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    mood = 0.04 + 0.2 * lt / dur

    def come():
        w = clamp(lt / 2.8)
        g = sstep(2.6, 3.4, lt)
        PK = {"mode": "walk" if w < 1 else "stand", "phase": lt * 3.0, "stride": 14, "hand": (mix(60, 150, g), mix(-300, -380, g)),
              "hand_kind": "open", "rhand": (-30, -262), "head": 6 + math.sin(t * 0.6), "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}
        PR = Z8.kneel_p(t, 20, 24, (110, -280), "open", (70, -270), "open")
        people = [(mix(1040, 770, ease(w)), 1330, 1.4, -1, PK, "kavus", "k:", DAWNR), (290, 1330, 1.45, 1, PR, "rostam", "r:", GOLDR)]
        Q.foot_two(an, c, t, lt, c1 + 0.4, "d398", people, mood, 0.05, (540, 760))

    def wide():
        l = lt - c1
        PK = {"hand": (150, -380), "hand_kind": "open", "rhand": (-30, -262), "head": 6, "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}
        PR = Z8.kneel_p(t, 20, 26, (110, -280), "open", (70, -270), "open")
        people = [(630, 905, 0.4, -1, PK, "kavus", "k:", DAWNR), (460, 905, 0.4, 1, PR, "rostam", "r:", GOLDR)]
        Q.foot_two(an, c, t, l, c2 - c1 + 0.4, "d398b", people, mood, 0.02, (540, 820))

    def soul():
        l = lt - c2
        a = sstep(0.3, 1.3, l)
        rise = 34 * l
        PK = {"hand": (mix(110, 150, sstep(0.4, 1.2, l)), mix(-330, -470, sstep(0.4, 1.2, l))), "hand_kind": "open",
              "rhand": (-30, -262), "head": -6 + math.sin(t * 0.6), "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}

        def extra(c_, cam_):
            G.vis(c_, cam_, a * (1 - sstep(3.4, 4.2, l)),
                  lambda cv: person(cv, 330, 980 - rise, 0.62, 1, {"hand": (110, -420), "hand_kind": "open", "rhand": (-40, -300),
                                                                   "head": -10, "wind": 0.8}, t, "sohrab"),
                  330, 700 - rise, 260, col=(255, 230, 200), back=(40, 24, 30))
        Y.single(an, c, t, l, c3 - c2 + 0.4, "d398c", dawn_set(mood, extra), [(720, 1630, 1.8, -1, PK, "kavus", "k:")], DAWNR,
                 0.06, (620, 640))

    def fate():
        l = lt - c3
        g = sstep(0.3, 1.1, l)
        PK = {"hand": (mix(80, 200, g), mix(-300, -390, g)), "hand_kind": "open", "rhand": (-30, -262), "head": 4 + math.sin(t * 0.6),
              "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6, "lean": 3 * g}
        up = sstep(2.6, 3.6, l)
        PR = Z8.kneel_p(t, mix(20, 8, up), mix(26, -2, up), (110, -280), "open", (70, -270), "open")
        people = [(770, 1330, 1.4, -1, PK, "kavus", "k:", DAWNR), (290, 1330, 1.45, 1, PR, "rostam", "r:", GOLDR)]
        Q.foot_two(an, c, t, l, dur - c3, "d398d", people, mood, 0.05, (540, 760))

    cuts(c, lt, [(0.0, come), (c1, wide), (c2, soul), (c3, fate)], 0.35)


# ================================================================== S09 'Hold no grudge against them'
def p39_s09(an, c, t):
    """Rostam close, kneeling, his hand raised; pale Turanian riders in the sky: 'He is gone. But Hooman and the
    Turanians are still on this plain. Hold no grudge against them, my king.' -- Rostam turns to his brother Zavareh, who
    bows: 'Let my brother Zavareh lead them safely home.' -- Kavus close, his hand on his heart: 'They brought fire and
    smoke to Iran... but your pain fills my heart. For you, I let them go.'"""
    lt, dur = loc(an, "S09", t)
    L = [LN(P, "S09", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    mood = 0.3

    def plea():
        a = sstep(1.8, 3.0, lt)
        g = sstep(1.4, 2.2, lt)
        PR = Z8.kneel_p(t, 8, -6, (mix(110, 190, g), mix(-300, -420, g)), "open", (70, -280), "fist", jaw(an, "ROSTAM", t, 7))

        def extra(c_, cam_):
            def draw(cv):
                for k in range(3):
                    horse(cv, 650 + 150 * k, 900 + 8 * k, 0.3, 1,
                          Z.mount(HOOMAN if k == 0 else "warrior_tu", Z.rider_pose(t, lean=4), t, "walk", t * 0.8 + k * 0.3), t)
            V.vision(c_, cam_, a, draw, (255, 214, 190), 0.3, 3.5)
        Y.single(an, c, t, lt, c1 + 0.4, "d399", dawn_set(mood, extra), [(320, 1660, 1.85, 1, PR, "rostam", "r:")], GOLDR,
                 0.06, (460, 640))

    def brother():
        l = lt - c1
        b = sstep(1.0, 1.8, l) * (1 - sstep(2.8, 3.4, l))
        g = sstep(0.0, 0.6, l)
        PR = Z8.kneel_p(t, 6, -4, (mix(110, 210, g), mix(-300, -340, g)), "open", (70, -280), "fist", jaw(an, "ROSTAM", t, 7))
        PZ = Z.stand_p(t, 0.0, mix(4, 24, b), (60, -300), "fist", lean=14 * b, seed=2.0)
        people = [(290, 1330, 1.45, 1, PR, "rostam", "r:", GOLDR), (800, 1330, 1.38, -1, PZ, ZAVAREH, "z:", DAWNR)]
        Q.foot_two(an, c, t, l, c2 - c1 + 0.4, "d399b", people, mood, 0.05, (540, 760))

    def answer():
        l = lt - c2
        h = sstep(3.0, 3.8, l)
        PK = {"hand": (mix(130, 40, h), mix(-360, -400, h)), "hand_kind": "open", "rhand": (-30, -262), "head": 2 + 6 * h + math.sin(t * 0.6),
              "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.6}
        Y.single(an, c, t, l, dur - c2, "d399c", dawn_set(mood), [(720, 1630, 1.8, -1, PK, "kavus", "k:")], DAWNR, 0.06, (620, 640))

    cuts(c, lt, [(0.0, plea), (c1, brother), (c2, answer)], 0.35)


# ================================================================== S10 + END the king goes home; a mother waits
def p39_s10(an, c, t):
    """Morning: the army of Iran marches away to the left, the Kaviani banner and Kavus on his horse: 'So the king led his
    army home to Iran.' -- the empty plain: Rostam stands alone by the coffin under its yellow silk, Rakhsh beside him:
    'But Rostam stayed, with his son's coffin, waiting for his brother.' -- Samangan at night: Tahmineh alone at the moon
    window, looking out: 'And far away in Samangan... a mother was still waiting for her son.' (END)"""
    lt = t - an.start["S10"]
    dur = an.end["END"] - an.start["S10"]
    L = [LN(P, "S10", k) for k in range(2)]
    c1 = 3.4
    c2 = L[1][0] - 0.3

    def leave():
        focus, zoom = (540, 760), 1.0 + 0.03 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        Q.dawn(an, c, t, cam, "d3910", 880, 0.6, 0.0)
        band = get(an, "zb3910", lambda: Z22.zabol_band(False, 47, 1500, 300))
        with cam(0.85):
            for k in range(2):
                P11.draw_band(c, band, 560 - 50 * lt + k * 700 - 700, 880 - 292 + 30 * k, (80, 60, 56), 1.0)
            for k in range(6):
                S.dust(c, (900 - 50 * lt + k * 190) % 1500 - 200, 860 + 20 * (k % 2), 120, t, (240, 210, 170), 90, k)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                bx = 820 - 50 * lt
                K.kaviani(cc, bx - 150, 1080, 0.55, t)
                horse(cc, bx, 1080, 0.5, -1, Z.mount("kavus", Z.rider_pose(t, head=2), t, "walk", t * 0.9), t)
        an.figures(c, figs, (255, 214, 170), BOX)
        vig(an, c, 145)

    def alone():
        l = lt - c1
        focus, zoom = (540, 780), 1.0 + 0.04 * ease(l / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        Q.dawn(an, c, t, cam, "d3910b", 880, 0.85, 0.0)

        def fc(cc):
            with Cam(cc, focus, zoom)(1.0):
                coffin(cc, 560, 1120, 0.66)
        an.figures(c, fc, DAWNR, BOX, alpha=165)
        with cam(1.0):
            drape(c, 560, 1120, 0.66)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 900, 1130, 0.6, -1, rakhsh(None, t, rider=None), t)
                person(cc, 270, 1130, 0.76, 1, Z.stand_p(t, 0.0, 20, (60, -300), "fist", lean=4), t, "rostam")
        an.figures(c, fr, GOLDR, BOX, alpha=185)
        vig(an, c, 150)

    def mother():
        l = lt - c2
        lift = sstep(1.0, 2.2, l)
        PT = {"hand": (mix(80, 150, lift), mix(-300, -420, lift)), "hand_kind": "open", "rhand": (-30, -262),
              "head": 6 - 6 * lift + 2 * math.sin(t * 0.5), "lean": 3, "wind": 0.4}
        window_alone(an, c, t, l, dur - c2, "w3910", PT, 0.05)

    cuts(c, lt, [(0.0, leave), (c1, alone), (c2, mother)], 0.4)


P39 = {"S01": p39_s01, "TITLE": p39_s01, "S02": p39_s02, "S03": p39_s03, "S04": p39_s04, "S05": p39_s05, "S06": p39_s06,
       "S07": p39_s07, "S08": p39_s08, "S09": p39_s09, "S10": p39_s10, "END": p39_s10}
SHIFT39 = {}

register(P39, SHIFT39)
