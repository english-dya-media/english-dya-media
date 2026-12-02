"""Part 27 (The Tents; row 14 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p26_scenes (and through it parts 15-25's helpers) and registers part 27's shots.
New here, to reuse: animal shapes for banners and the camp (elephant_shape(), lion_shape(), dragon_shape(), wolf_shape(),
boar_shape(), sun_shape(); draw_shape() draws any of them with the puppet pen or a paint), elephant() (an armoured war
elephant with a howdah, a puppet), banner() (a Persian banner on its pole: a hanging cloth with an emblem, streamers and
a finial: ball, crescent moon or golden lion), pavilion() (a great royal tent in colour, seven-coloured gores as an
option, scalloped trim, lit door, ropes), the Iranian camp seen from Sohrab's hill (PAVS: Kavus, Tus, Gudarz, Rostam,
Giv, Fariborz, Goraz; camp_img27() and camp_view(): the whole camp below in the morning, the green pavilion nearest;
a cloud shadow can drift over it), hill_top() (two people on the hilltop, the camp far below, rocks in front of them),
hill_close() (one person close on the hill), hill_side() (the crest seen from the side against the sky), pav_close()
(one pavilion close, its banner, its people, elephants before the king's), rostam_tent() (Rostam on a throne before the
green pavilion, warriors standing, Rakhsh with a coiled lasso, the dragon banner), coil() (a coiled lasso at an anchor),
held_arrow() (an arrow in a hand).
Line timings come from p27/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, rope, spath, ppath, paint, fillp, bez, W, H
from puppets import person, horse, LOOKS
import sets as S
import p15_scenes as M
import p21_scenes as K
import p22_scenes as Z
import p25_scenes as Y
import p26_scenes as Q
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, tufts_list
from p05_scenes import register, ghost_layer
from p07_scenes import LN, DAWN, DAY
from p09_scenes import flick
from p11_scenes import COLT, sit_throne
from p13_scenes import cuts

HOJIR, MORN = M.HOJIR, M.MORN
RAKHSH = Z.RAKHSH
GIV, GUDARZ, TUS = K.GIV, K.GUDARZ, K.TUS
P = "p27"
GOLD = (236, 196, 120)
HORIZON = 600


# ------------------------------------------------------------------ shapes (local units, facing +x, feet on y = 0)
def band(pts, w0, w1):
    """The path of a tapered band along a curve (what anim.taper draws), to fill with any paint."""
    n = len(pts)
    left, right = [], []
    for i, q in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1.0
        w = mix(w0, w1, i / (n - 1))
        left.append((q[0] - dy / d * w, q[1] + dx / d * w))
        right.append((q[0] + dy / d * w, q[1] - dx / d * w))
    return spath(left + right[::-1])


_SHAPES = {}


def _shape(name, fn):
    if name not in _SHAPES:
        _SHAPES[name] = fn()
    return _SHAPES[name]


def elephant_shape():
    def make():
        ps = [spath([(-140, -150), (-128, -222), (-64, -254), (28, -256), (98, -236), (122, -168), (96, -118), (0, -106),
                     (-92, -108), (-136, -122)])]
        for x in (-108, -66, 44, 88):
            ps.append(ppath([(x - 17, -140), (x + 17, -140), (x + 19, 0), (x - 19, 0)]))
        ps.append(spath([(92, -242), (140, -240), (166, -206), (170, -160), (152, -128), (116, -122), (90, -150)]))
        ps.append(band(bez((156, -150), (178, -100), (176, -50), (198, -18), 9), 15, 7))
        ps.append(spath([(188, -28), (206, -22), (204, -6, 0), (190, -10)]))
        ps.append(band(bez((146, -140), (170, -132), (188, -138), (206, -154), 6), 5, 1.5))
        ps.append(band([(-136, -200), (-146, -170), (-150, -138)], 4, 2))
        for i in range(8):                                      # the fringe of its armour cloth
            x = -122 + i * 28
            ps.append(ppath([(x, -114), (x + 14, -92), (x + 28, -114)]))
        ps.append(ppath([(-70, -248), (40, -248), (36, -298), (-66, -298)]))          # howdah
        ps.append(spath([(-78, -298, 0), (48, -298, 0), (30, -318), (-14, -344, 0), (-60, -318)]))
        ps.append(ppath([(-17, -340), (-11, -340), (-11, -372), (-17, -372)]))
        return ps
    return _shape("elephant", make)


def lion_shape():
    def make():
        return [spath([(-110, -118), (-60, -138), (20, -140), (70, -150), (100, -128), (95, -95), (60, -80), (-40, -80), (-100, -90)]),
                spath([(52, -150), (66, -186), (104, -198), (136, -182), (152, -150), (150, -118), (128, -98), (98, -92), (68, -100)]),
                spath([(140, -162), (166, -152), (170, -136), (152, -124), (138, -130)]),
                spath([(108, -194), (118, -214, 0), (128, -190)]),
                ppath([(56, -96), (78, -96), (76, 0), (56, 0)]),
                ppath([(84, -104), (102, -100), (126, -48), (110, -40)]),
                spath([(106, -46), (132, -52), (136, -38), (110, -34)]),
                ppath([(-98, -100), (-72, -100), (-80, 0), (-100, 0)]),
                ppath([(-62, -96), (-40, -96), (-50, 0), (-68, 0)]),
                band(bez((-104, -112), (-150, -128), (-164, -188), (-132, -214), 8), 5, 3),
                spath([(-142, -212), (-124, -228), (-110, -214), (-126, -198)])]
    return _shape("lion", make)


def dragon_shape():
    def make():
        pts = [(mix(-180, 110, u), -120 + 52 * math.sin(u * 2.4 * math.pi + 1.1 * math.pi)) for u in (i / 24 for i in range(25))]
        ps = [band(pts, 3, 22)]
        for i in range(4, 23, 2):                               # spines along the back
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            dx, dy = x1 - x0, y1 - y0
            d = math.hypot(dx, dy) or 1.0
            nx, ny = dy / d, -dx / d
            w = mix(3, 22, i / 24)
            ps.append(ppath([(x0 + nx * w, y0 + ny * w), ((x0 + x1) / 2 + nx * (w + 13), (y0 + y1) / 2 + ny * (w + 13)),
                             (x1 + nx * w, y1 + ny * w)]))
        for i in (11, 19):                                      # two clawed legs
            x, y = pts[i]
            ps.append(band([(x, y + 6), (x + 10, y + 34), (x + 22, y + 50)], 7, 4))
            for k in (-1, 0, 1):
                ps.append(band([(x + 22, y + 50), (x + 30 + 4 * k, y + 58 + 6 * k)], 2.5, 1))
        ps.append(spath([(96, -190), (126, -204), (168, -196, 0), (132, -178), (106, -170)]))     # upper jaw
        ps.append(spath([(100, -166), (130, -164), (166, -150, 0), (126, -152), (100, -158)]))    # lower jaw
        ps.append(band(bez((118, -198), (110, -226), (92, -238), (76, -236), 6), 5, 1.5))         # horn
        ps.append(band([(150, -160), (164, -148), (178, -134)], 2.5, 1))
        ps.append(spath([(-196, -150, 0), (-178, -132), (-196, -112, 0), (-184, -132)]))         # tail tip
        return ps
    return _shape("dragon", make)


def wolf_shape():
    def make():
        ps = [spath([(-110, -112), (-60, -128), (30, -130), (80, -126), (96, -104), (80, -82), (-60, -80), (-106, -88)]),
              spath([(70, -126), (94, -160), (112, -178), (118, -202, 0), (128, -178), (150, -170), (184, -152), (188, -142, 0),
                     (160, -134), (128, -126), (100, -104)])]
        for x in (-92, -66, 52, 74):
            ps.append(ppath([(x - 8, -100), (x + 8, -100), (x + 5, 0), (x - 6, 0)]))
        ps.append(band(bez((-104, -106), (-140, -104), (-162, -72), (-172, -40), 8), 13, 5))
        return ps
    return _shape("wolf", make)


def boar_shape():
    def make():
        ps = [spath([(-112, -62), (-104, -122), (-44, -152), (40, -150), (92, -130), (122, -110), (152, -92), (154, -72, 0),
                     (122, -66), (80, -60), (-60, -56)])]
        for i in range(7):
            x = -62 + i * 19
            ps.append(ppath([(x, -146 + abs(i - 3) * 2), (x + 7, -168 + abs(i - 3) * 3), (x + 14, -146 + abs(i - 3) * 2)]))
        for x in (-84, -58, 58, 84):
            ps.append(ppath([(x - 9, -70), (x + 9, -70), (x + 7, 0), (x - 7, 0)]))
        ps.append(band([(132, -80), (144, -96), (136, -110)], 4, 1.5))
        ps.append(spath([(70, -140), (80, -166, 0), (92, -140)]))
        return ps
    return _shape("boar", make)


def sun_shape():
    def make():
        disc = skia.Path()
        disc.addCircle(0, -100, 46)
        ps = [disc]
        for k in range(12):
            a = k * math.tau / 12
            ps.append(ppath([(56 * math.cos(a - 0.12), -100 + 56 * math.sin(a - 0.12)), (98 * math.cos(a), -100 + 98 * math.sin(a)),
                             (56 * math.cos(a + 0.12), -100 + 56 * math.sin(a + 0.12))]))
        return ps
    return _shape("sun", make)


_BOUNDS = {}


def shape_bounds(name, paths):
    if name not in _BOUNDS:
        r = paths[0].computeTightBounds()
        for p_ in paths[1:]:
            r.join(p_.computeTightBounds())
        _BOUNDS[name] = r
    return _BOUNDS[name]


EMBLEMS = {"elephant": elephant_shape, "lion": lion_shape, "dragon": dragon_shape, "wolf": wolf_shape, "boar": boar_shape,
           "sun": sun_shape}


def draw_shape(c, paths, x, y, s, face=1, p=None, rot=0.0):
    """Draw a shape (list of local paths) at (x, y), scale s; p=None draws with the puppet pen (inside an.figures)."""
    c.save()
    c.translate(x, y)
    if rot:
        c.rotate(rot)
    c.scale(s * face, s)
    for path in paths:
        if p is None:
            fillp(c, path)
        else:
            c.drawPath(path, p)
    c.restore()


def elephant(cc, x, y, s, face, t, ph=0.0):
    """An armoured war elephant with a howdah (puppet pen), swaying a little."""
    cc.save()
    cc.translate(x, y)
    cc.rotate(0.8 * math.sin(t * 0.9 + ph))
    draw_shape(cc, elephant_shape(), 0, 0, s, face)
    cc.restore()


def crescent(c, x, y, r, col=GOLD):
    a, b = skia.Path(), skia.Path()
    a.addCircle(x, y, r)
    b.addCircle(x + r * 0.45, y - r * 0.3, r * 0.82)
    c.drawPath(skia.Op(a, b, skia.PathOp.kDifference_PathOp), paint(C(*col)))


def banner(c, x, y, s, t, cloth, emblem=None, emb=GOLD, finial="ball", ph=0.0, h=760, w=190, ch=240, pole=INK, jewel=False):
    """A Persian banner (plain paint, not a puppet): pole from (x, y) up h s, a cloth hanging from a crossbar with two
    tails and streamers, the emblem on it, a finial on top ('ball', 'moon' or 'lion')."""
    pt = paint(C(*pole))
    top = y - h * s
    c.drawRect(skia.Rect.MakeLTRB(x - 5 * s, top, x + 5 * s, y), pt)
    c.drawRect(skia.Rect.MakeLTRB(x - 8 * s, top + 22 * s, x + (w + 16) * s, top + 32 * s), pt)
    sw = 9 * math.sin(t * 1.5 + ph) * s
    sw2 = 6 * math.sin(t * 2.3 + ph + 1) * s
    bx, by, ww, hh = x + 4 * s, top + 30 * s, w * s, ch * s
    cl = spath([(bx, by, 0), (bx + ww, by, 0), (bx + ww + sw * 0.6, by + hh * 0.5), (bx + ww + sw, by + hh, 0),
                (bx + ww * 0.5 + sw * 0.8, by + hh * 0.8, 0), (bx + sw, by + hh, 0), (bx + sw * 0.5, by + hh * 0.5)])
    c.drawPath(cl, paint(C(*cloth)))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(bx, 0), skia.Point(bx + ww, 0)],
                                               [C(255, 240, 210, 40), C(0, 0, 0, 0), C(20, 10, 20, 90)], [0.0, 0.45, 1.0]))
    c.drawPath(cl, p)
    trim = paint(C(*mixc(emb, (60, 40, 30), 0.2)))
    c.drawRect(skia.Rect.MakeLTRB(bx, by, bx + ww, by + 9 * s), trim)
    if emblem:
        cx, cy = bx + ww * 0.5 + sw * 0.45, by + hh * 0.42
        paths = EMBLEMS[emblem]()
        r = shape_bounds(emblem, paths)
        es = min(ww * 0.8 / r.width(), hh * 0.56 / r.height())
        draw_shape(c, paths, cx - es * r.centerX(), cy - es * r.centerY(), es, 1, paint(C(*emb)))
        if jewel:
            c.drawCircle(cx, cy + es * 10, 13 * es / 0.4 * 0.4 + 4 * s, paint(C(200, 40, 50)))
            c.drawCircle(cx - 3 * s, cy + es * 10 - 3 * s, 4 * s, paint(C(255, 200, 200)))
    for k, x0 in enumerate((bx + 6 * s, bx + ww - 6 * s)):
        pts = [(x0 + (sw2 + 4 * s) * u * u, by - 4 * s + u * 300 * s) for u in (i / 7 for i in range(8))]
        c.drawPath(band(pts, 4 * s, 1.5 * s), paint(C(*mixc(cloth, emb, 0.5))))
    if finial == "ball":
        c.drawCircle(x, top - 12 * s, 14 * s, paint(C(*GOLD)))
    elif finial == "moon":
        crescent(c, x, top - 30 * s, 26 * s)
        c.drawRect(skia.Rect.MakeLTRB(x - 3 * s, top - 8 * s, x + 3 * s, top), paint(C(*GOLD)))
    elif finial == "lion":
        draw_shape(c, lion_shape(), x - 8 * s, top + 2 * s, 0.34 * s, 1, paint(C(*GOLD)))
    return (bx + ww * 0.5, by + hh * 0.5)


def pavilion(c, x, y, s, t, col, stripes=None, trim=GOLD, door=0.3, shade=0.4):
    """A great royal tent (plain paint) standing on y: a domed roof over low walls, gores, a scalloped valance, an arched
    door (door 0..1 lights it from inside), ropes to pegs; stripes = list of colours for a many-coloured tent."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sh = skia.Paint(AntiAlias=True, Color=C(20, 14, 20, 70))
    c.drawOval(skia.Rect.MakeLTRB(-260, -14, 260, 16), sh)
    rp = skia.Paint(AntiAlias=True, Color=C(40, 30, 34, 200))
    rp.setStyle(skia.Paint.kStroke_Style)
    rp.setStrokeWidth(3)
    for sx in (-1, 1):
        c.drawLine(sx * 206, -158, sx * 300, 0, rp)
        c.drawLine(sx * 150, -226, sx * 330, 0, rp)
    body = spath([(-220, 0, 0), (-214, -120), (-206, -160, 0), (-150, -228), (-70, -300), (0, -330, 0), (70, -300), (150, -228),
                  (206, -160, 0), (214, -120), (220, 0, 0)])
    c.drawPath(body, paint(C(*col)))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    if stripes:
        n = len(stripes) * 2
        for k in range(n):
            x0 = -230 + k * 460 / n
            c.drawPath(ppath([(x0, 10), (x0 + 460 / n, 10), (mix(x0 + 460 / n, 0, 0.93), -340), (mix(x0, 0, 0.93), -340)]),
                       paint(C(*stripes[k % len(stripes)])))
    gl = skia.Paint(AntiAlias=True, Color=C(*mixc(col, (20, 12, 20), 0.35), 150))
    gl.setStyle(skia.Paint.kStroke_Style)
    gl.setStrokeWidth(3)
    for k in range(-3, 4):
        c.drawLine(0, -330, k * 64, -150, gl)
        c.drawLine(k * 64, -150, k * 66, 0, gl)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(-220, 0), skia.Point(220, 0)],
                                               [C(255, 236, 200, 50), C(0, 0, 0, 0), C(20, 12, 24, int(170 * shade))],
                                               [0.0, 0.4, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-240, -350, 240, 20), p)
    c.restore()
    tp = paint(C(*trim))
    c.drawRect(skia.Rect.MakeLTRB(-208, -168, 208, -156), tp)
    for k in range(13):
        xx = -204 + k * 34
        c.drawPath(spath([(xx, -158, 0), (xx + 17, -136), (xx + 34, -158, 0)]), tp)
    arch = spath([(-46, 0, 0), (-46, -88), (0, -126, 0), (46, -88), (46, 0, 0)])
    c.drawPath(arch, paint(C(*mixc((28, 18, 22), (255, 190, 120), 0.6 * door))))
    edge = skia.Paint(AntiAlias=True, Color=C(*trim))
    edge.setStyle(skia.Paint.kStroke_Style)
    edge.setStrokeWidth(6)
    c.drawPath(arch, edge)
    c.drawRect(skia.Rect.MakeLTRB(-4, -384, 4, -326), paint(C(*INK)))
    c.drawCircle(0, -392, 11, tp)
    c.restore()


# The Iranian camp as Sohrab sees it from his hill: name -> (x, depth u, tent colour, stripes, size, banner cloth, emblem,
# finial, banner x offset)
SEVEN = [(186, 52, 48), (228, 172, 70), (56, 104, 168), (236, 228, 208), (112, 66, 140), (58, 128, 86), (206, 112, 52)]
PAVS = {"fariborz": (110, 0.40, (236, 230, 214), None, 1.0, (232, 222, 196), None, "ball", 150),
        "goraz": (930, 0.30, (176, 132, 70), None, 0.9, (172, 120, 50), "boar", "moon", 140),
        "giv": (1010, 0.50, (74, 84, 120), None, 1.0, (44, 90, 102), "wolf", "ball", -150),
        "gudarz": (330, 0.62, (176, 50, 42), None, 1.05, (222, 172, 78), "lion", "ball", -160),
        "kavus": (575, 0.56, (200, 160, 120), SEVEN, 1.5, (108, 58, 128), "sun", "moon", 230),
        "tus": (810, 0.64, (46, 40, 50), None, 1.1, (54, 66, 118), "elephant", "ball", 160),
        "rostam": (190, 0.92, (64, 128, 74), None, 1.1, (140, 36, 34), "dragon", "lion", 150)}


EMB_COL = {"gudarz": (132, 34, 30)}


def depth_y(u, horizon=HORIZON, near=880):
    return horizon + 16 + u * u * (near - horizon - 16)


def depth_s(u):
    return 0.05 + 0.26 * u * u


def camp_img27(seed=271, horizon=HORIZON, near=880):
    """The camp of Iran on the plain (cached image, 600 px wider than the frame, offset -300): small tents of many
    colours, the seven great pavilions of PAVS, the king's hundred elephants in a row, horses at their lines."""
    surf = skia.Surface(W + 600, H)
    cc = surf.getCanvas()
    cc.clear(C(0, 0, 0, 0))
    cc.translate(300, 0)
    draw_camp(cc, seed, horizon, near)
    return surf.makeImageSnapshot()


def draw_camp(cc, seed=271, horizon=HORIZON, near=880):
    """The camp of Iran drawn directly (camp_img27 caches it; a close zoom draws it live so it stays sharp)."""
    rnd = random.Random(seed)
    dull = [(150, 118, 92), (126, 104, 96), (172, 146, 116), (110, 92, 96), (190, 170, 140), (140, 96, 80)]
    items = [(rnd.uniform(-280, 1360), rnd.uniform(0.12, 0.95), rnd.choice(dull), "tent") for _ in range(70)]
    for name, (x, u, col, st, sz, *_r) in PAVS.items():
        items.append((x, u, col, name))
    items.append((575, 0.66, None, "elephants"))
    items.append((420, 0.80, None, "horses"))
    items.sort(key=lambda q: q[1])
    Pen.mode = "fill"
    for (x, u, col, kind) in items:
        y, s = depth_y(u, horizon, near), depth_s(u)
        if kind == "tent":
            if any(abs(x - px) < 300 * depth_s(pu) * q[2] and abs(u - pu) < 0.1 for (px, pu, *q) in
                   ((v[0], v[1], v[2], v[3], v[4]) for v in PAVS.values())):
                continue
            S.tent(cc, x, y, s * 0.9, 0.0, col)
        elif kind == "elephants":
            for k in range(9):
                draw_shape(cc, elephant_shape(), x - 200 * s * 4 + k * 100 * s * 4 * 0.42, y + (k % 2) * 4, s * 0.62, 1 if k < 5 else -1,
                           paint(C(40, 30, 36)))
        elif kind == "horses":
            for k in range(7):
                horse(cc, x + k * 70 * s * 3, y + (k % 2) * 3, s * 0.55, 1, {"gait": "graze" if k % 3 else "stand"}, 0.0)
        else:
            _x, _u, col, st, sz = PAVS[kind][:5]
            pavilion(cc, x, y, s * sz, 0.0, col, st, door=0.2)


def camp_banners(c, t, horizon=HORIZON, near=880, only=None):
    for name, (x, u, col, st, sz, cloth, emb, fin, bdx) in PAVS.items():
        if only and name not in only:
            continue
        s = depth_s(u)
        banner(c, x + bdx * s * sz, depth_y(u, horizon, near), s * 0.95, t, cloth, emb, EMB_COL.get(name, GOLD), fin, x * 0.01,
               jewel=(name == "gudarz"))


def plain_back(an, c, t, cam, key, mood=0.45, horizon=HORIZON, near=880, sun=True):
    """Sky, sun, far mountains and the bright plain under them (the camp is drawn on it)."""
    M.sky_day(c, mood, horizon + 40)
    if sun:
        with cam(0.1):
            S.sun(c, 880, mix(640, 430, mood), 60, (255, 248, 224), mixc((255, 170, 110), (255, 216, 150), mood), 560, 150)
            get(an, key + "cl", lambda: S.Clouds([(300, 12), (380, 9), (470, 14)], 271, 300, 600)).draw(
                c, t, mixc((160, 96, 126), (184, 180, 204), mood), 140)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, horizon - 50, 46, 272, 8, 4, 0.4), S.make_ridge(-600, 1700, horizon - 6, 16, 273)))
    with cam(0.2):
        S.ridge(c, rg[0], mixc((150, 106, 134), (132, 138, 166), mood))
        S.ridge(c, rg[1], mixc((176, 124, 128), (164, 156, 164), mood))
    with cam(0.35):
        S.lin(c, horizon, near + 500, [(0, mixc((240, 190, 146), (232, 212, 176), mood)), (0.35, mixc((214, 160, 118), (214, 186, 146), mood)),
                                     (1, mixc((120, 80, 66), (140, 112, 88), mood))], (-600, horizon, 1700, near + 2000))


def camp_view(an, c, t, cam, key, mood=0.45, cloud=None, rocks=True, k=0.5, live=False):
    """What Sohrab sees from his hill: the whole camp of Iran on the plain in the morning, banners flying, the green
    pavilion nearest at the lower left; cloud (x) drifts a cloud's shadow over the plain; dark rocks of the hill in front."""
    plain_back(an, c, t, cam, key, mood)
    with cam(k):
        if live:
            draw_camp(c)
        else:
            c.drawImage(get(an, "camp27", camp_img27), -300, 0)
        camp_banners(c, t)
        for k in range(5):
            S.dust(c, 120 + k * 230 + 30 * math.sin(t * 0.3 + k), 760 + 30 * (k % 2), 80, t, (240, 214, 176), 50, k)
        if cloud is not None:
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeRadial(skia.Point(cloud, 820), 340, [C(30, 24, 50, 175), C(30, 24, 50, 0)]))
            c.save()
            c.translate(cloud, 820)
            c.scale(1.0, 0.32)
            c.translate(-cloud, -820)
            c.drawCircle(cloud, 820, 340, p)
            c.restore()
    if rocks:
        with cam(1.0):
            c.drawPath(spath([(-300, 2400, 0), (-300, 1130), (0, 1112), (200, 1140), (420, 1124), (700, 1160), (980, 1130),
                              (1400, 1150), (1400, 2400, 0)]), paint(C(42, 30, 32)))
            S.tufts(c, get(an, key + "tf", lambda: tufts_list(274, 26, -100, 1200, 1140, 10, 26)), t, (30, 20, 22), 0.3)


def hill_back(an, c, t, cam, key, mood=0.45, horizon=640, near=930):
    """Behind people on the hilltop: sky, the plain far below with the camp (smaller, in the lower left)."""
    plain_back(an, c, t, cam, key, mood, horizon, near)
    with cam(0.3):
        img = get(an, "camp27", camp_img27)
        c.save()
        c.translate(-60, horizon - HORIZON * 0.62 + 6)
        c.scale(0.62, 0.62)
        c.drawImage(img, -300, 0)
        camp_banners(c, t)
        c.restore()


def hill_top(an, c, t, cam, key, figs, mood=0.45, rim=MORN, box=(0, 0, 1080, 1500), rocks=1160, anchors=False):
    """Two people on the hilltop (figs draws them with their camera), the camp of Iran far below, rocks in front."""
    hill_back(an, c, t, cam, key, mood)
    an.figures(c, figs, rim, box, alpha=160, anchors=anchors)
    with cam(1.0):
        c.drawPath(spath([(-300, 2400, 0), (-300, rocks), (60, rocks - 30), (180, rocks - 6), (330, rocks + 20), (520, rocks - 10),
                          (700, rocks + 14), (900, rocks - 24), (1080, rocks + 4), (1400, rocks - 10), (1400, 2400, 0)]),
                   paint(C(40, 28, 30)))
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(275, 30, -100, 1200, rocks + 4, 12, 30)), t, (26, 18, 20), 0.3)


def hill_close(an, c, t, lt, dur, key, people, zk=0.06, focus=(540, 660), zoom0=0.0, mood=0.45, rim=MORN, after=None,
               anchors=False, before=None):
    """People close on the hill (feet below the frame), the camp far below behind them."""
    def setfn(an_, c_, t_, cam_, k_):
        hill_back(an_, c_, t_, cam_, k_, mood)
        if before:
            before(c_, cam_)
    return Y.single(an, c, t, lt, dur, key, setfn, people, rim, zk, focus, zoom0, 165, after, anchors, 155)


def hill_side(an, c, t, cam, key, figs=None, mood=0.4, crest=880, rim=MORN, box=(0, 200, 1080, 1100)):
    """The crest of the hill seen from the side against the sky (people stand on it at y=crest), the plain and the camp
    of Iran far below at the left."""
    plain_back(an, c, t, cam, key, mood, 700, 980)
    with cam(0.3):
        img = get(an, "camp27", camp_img27)
        c.save()
        c.translate(-160, 700 - HORIZON * 0.5 + 8)
        c.scale(0.5, 0.5)
        c.drawImage(img, -300, 0)
        c.restore()
    with cam(1.0):
        hill = spath([(-300, 2400, 0), (-300, 1500), (40, 1220), (220, crest + 70), (360, crest + 8), (700, crest - 2), (1000, crest + 6),
                      (1400, crest + 14), (1400, 2400, 0)])
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, crest), skia.Point(0, crest + 500)],
                                                   [C(*mixc((150, 104, 86), (154, 128, 104), mood)), C(46, 32, 32)]))
        c.drawPath(hill, p)
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(276, 24, 300, 1300, crest + 8, 8, 20)), t, (60, 40, 34), 0.3)
    if figs:
        an.figures(c, figs, rim, box, alpha=160)


def pav_close(an, c, t, cam, key, name, mood=0.5, gy=870, ps=1.25, px=560, bx=None, bs=0.7):
    """One pavilion of the camp close (seen from far, as through Sohrab's eyes): the tent at px with its banner, other
    tents small behind it, bright dusty ground at gy (the people are drawn by the caller)."""
    _x, _u, col, st, _sz, cloth, emb, fin, bdx = PAVS[name]
    M.sky_day(c, mood, gy - 40)
    with cam(0.1):
        S.sun(c, 900, 420, 52, (255, 248, 224), (255, 210, 150), 500, 140)
    rg = get(an, key + "rg", lambda: S.make_ridge(-600, 1700, gy - 250, 40, 277, 8, 4, 0.4))
    with cam(0.25):
        S.ridge(c, rg, mixc((150, 112, 136), (140, 144, 168), mood))
        S.lin(c, gy - 270, gy + 600, [(0, (228, 206, 172)), (0.4, (220, 186, 144)), (1, (130, 96, 76))], (-600, gy - 270, 1700, gy + 600))
    with cam(0.45):
        rnd = random.Random(hash(name) % 1000)
        for k in range(9):
            S.tent(c, rnd.uniform(-100, 1180), gy - 200 + rnd.uniform(-8, 20), rnd.uniform(0.28, 0.42), 0.0,
                   rnd.choice([(150, 118, 92), (126, 104, 96), (172, 146, 116), (110, 92, 96)]))
    with cam(0.75):
        pavilion(c, px, gy - 6, ps, t, col, st, door=0.35)
        bxx = max(40, px - 300 * ps - 150 * bs) if bx is None else bx
        banner(c, bxx, gy, bs, t, cloth, emb, EMB_COL.get(name, GOLD), fin, 0.0, jewel=(name == "gudarz"))
    with cam(1.0):
        ground(c, gy, (226, 196, 152), (120, 88, 68))
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(278, 30, -300, 1400, gy + 24, 8, 20)), t, (90, 66, 50), 0.2)


def coil(cc, p, s=1.0, hang=150):
    """A coiled lasso hanging at an anchor (puppet pen; draw it in screen coordinates inside the figures call)."""
    if p is None or Pen.mode == "anchor":
        return
    base = anim.ink()
    pt = skia.Paint(AntiAlias=True, Color=base.getColor())
    pt.setStyle(skia.Paint.kStroke_Style)
    pt.setStrokeWidth(3.4 * s + (3.2 if Pen.mode == "rim" else 0))
    for k in range(3):
        cc.drawOval(skia.Rect.MakeXYWH(p[0] - 24 * s + k * 3 * s, p[1] - 4 * s + k * 7 * s, 48 * s, 30 * s), pt)
    path = skia.Path()
    path.moveTo(p[0] + 18 * s, p[1] + 26 * s)
    path.quadTo(p[0] + 30 * s, p[1] + hang * 0.6 * s, p[0] + 22 * s, p[1] + hang * s)
    cc.drawPath(path, pt)


def held_arrow(cc, p, s=1.0, ang=-90.0, bend=0.0):
    """An arrow held at a hand anchor, pointing at ang degrees (bend bows it)."""
    if p is None or Pen.mode == "anchor":
        return
    cc.save()
    cc.translate(*p)
    cc.rotate(ang + 90)
    shaft = band([(0, 70 * s), (bend * 18 * s, 0), (0, -110 * s)] if bend else [(0, 70 * s), (0, -110 * s)], 2.2 * s, 2.2 * s)
    fillp(cc, shaft)
    fillp(cc, ppath([(0, -132 * s), (-7 * s, -108 * s), (7 * s, -108 * s)]))
    for sx in (-1, 1):
        fillp(cc, ppath([(0, 50 * s), (sx * 9 * s, 64 * s), (sx * 9 * s, 82 * s), (0, 72 * s)]))
    cc.restore()


def rostam_tent(an, c, t, cam, key, PR, mood=0.5, gy=870, focus=(540, 660), zoom=1.0, rk=None, rakhsh=True, guards=True):
    """Rostam on a throne before the green pavilion (seen from far), warriors standing about him, Rakhsh at the right with
    a coiled lasso on the saddle, the dragon banner with the golden lion at the left."""
    pav_close(an, c, t, cam, key, "rostam", mood, gy, 1.3, 600, 120, 0.72)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            if guards:
                for k, (x, f) in enumerate(((240, 1), (665, -1))):
                    person(cc, x, gy + 4, 0.6, f, {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262),
                                                    "head": 2 + math.sin(t * 0.6 + k), "seed": k}, t, "warrior_ir")
            sit_throne(cc, 430, gy + 4, 0.78, 1, PR, t, "rostam")
    an.figures(c, figs, MORN, (0, 100, 1080, 1100), alpha=160)
    if rakhsh:
        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("rk:")
                horse(cc, 935, gy + 6, 0.72, -1, rk or {"gait": "stand", "saddle": True, "neck": 8 + 6 * math.sin(t * 0.8),
                                                       "head": 4 * math.sin(t * 1.1), "tail": 8 * math.sin(t * 1.3)}, t)
                tag("")
            coil(cc, A("rk:saddle"), 0.72 * zoom, 190)
        an.figures(c, fr, RAKHSH, (0, 100, 1080, 1100), alpha=190, anchors=True)


# ------------------------------------------------------------------ poses
def pose_sohrab(t, jw=0.0, point=0.0, turn=0.0, hand=None, kind="fist", rhand=None, lean=0.0, head=0.0):
    """Sohrab standing on the hill; point 0..1 raises his arm toward the camp."""
    hx, hy = hand or (mix(40, 190, point), mix(-262, -420, point))
    return {"hand": (hx, hy), "hand_kind": "open" if point > 0.3 else kind, "rhand": rhand or (-30, -262),
            "head": 2 + head + math.sin(t * 0.6) + 4 * point, "jaw": jw, "lean": lean, "wind": 0.9}


def pose_hojir(t, jw=0.0, look=0.0, lean=0.0, head=0.0):
    """Hojir standing with his hands bound before him."""
    return {"hand": (70, -276), "rhand": (62, -270), "head": 6 + head - 8 * look + math.sin(t * 0.5), "jaw": jw,
            "lean": 4 + lean, "wind": 0.6}


def two(an, c, t, lt, dur, key, PS, PH, zk=0.05, zoom0=0.0, focus=(540, 700), sx=300, hx=790, sface=1, hface=-1, extra=None,
        anchors=False, mood=0.45):
    """Sohrab (left) and Hojir (right, bound) on the hilltop, the camp far below."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("s:")
            person(cc, sx, 1330, 1.42, sface, PS, t, "sohrab")
            tag("h:")
            person(cc, hx, 1330, 1.38, hface, PH, t, HOJIR)
            tag("")
        if extra:
            extra(cc, zoom)
    hill_top(an, c, t, cam, key, figs, mood, anchors=anchors)
    vig(an, c, 150)
    return cam


# ================================================================== S01 + TITLE (hook)
def p27_s01(an, c, t):
    """Hook + title: on the hilltop, Sohrab to Hojir, the camp of Iran far below: 'You know every banner in that camp,
    Hojir.' -- 'Now show me... which tent is Rostam's.' (he steps closer; Hojir turns his eyes to the camp)"""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    point = sstep(L[0][0] + 0.4, L[0][0] + 1.0, lt) * (1 - sstep(L[0][1], L[0][1] + 0.6, lt))
    step = sstep(L[1][0], L[1][0] + 1.0, lt)
    look = sstep(L[1][1] + 0.2, L[1][1] + 1.2, lt)
    PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), 0.0, hand=(mix(40, 150, point), mix(-262, -330, point)),
                     kind="open" if point > 0.3 else "fist", lean=3 * step)
    PH = pose_hojir(t, 0.0, look)
    two(an, c, t, lt, dur, "ht271", PS, PH, 0.1, 0.02, sx=mix(300, 360, ease(step)))


# ================================================================== S02 dawn
def p27_s02(an, c, t):
    """The court at dawn, Sohrab on his knees by his uncle's body: 'Sohrab sat beside his uncle's body until dawn.' --
    sunrise over the mountains (verse: 'When the sun threw its lasso into the sky...') -- Sohrab by his colt lifts his
    Indian sword and sheathes it, a lasso coiled on the saddle -- he rides up the slope to the top of the hill."""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(4)]
    c1 = L[1][0] - 2.2
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3

    def vigil():
        def figs(cc):
            Q.body_on_floor(cc, t)
            person(cc, 400, 900, 0.92, 1, {"mode": "kneel", "hand": (150, -150), "hand_kind": "open", "rhand": (100, -170),
                                           "rhand_kind": "open", "head": 16 + math.sin(t * 0.4), "lean": 10, "wind": 0.5}, t, "sohrab")
        Q.court_wide(an, c, t, lt, c1 + 0.4, "cw272", figs, 0.05, (520, 720), 0.1, 1.0, light=0.5)

    def sunrise():
        lt2 = lt - c1
        u = clamp(lt2 / (c2 - c1 + 0.4))
        focus = (540, 760)
        zoom = 1.0 + 0.06 * ease(u)
        cam = Cam(c, focus, zoom)
        mood = mix(0.0, 0.18, u)
        M.sky_day(c, mood, 860)
        with cam(0.1):
            S.sun(c, 540, mix(880, 735, ease(u)), 74, (255, 246, 222), (255, 150, 100), 640, 170, 14, t)
        rg = get(an, "sr272", lambda: (S.make_ridge(-600, 1700, 800, 60, 279, 8, 4, 0.4), S.make_ridge(-600, 1700, 846, 24, 280)))
        with cam(0.25):
            S.ridge(c, rg[0], (110, 64, 92))
            S.lin(c, 760, 860, [(0, (255, 190, 150, 0)), (1, (255, 190, 150, 110))], (-600, 760, 1700, 860))
        with cam(0.4):
            S.ridge(c, rg[1], (72, 42, 62))
            M.fort(an, c, t, 790, 760, 0.16, 0.0, "f272", 0.6)
        with cam(0.6):
            ground(c, 880, (70, 44, 54), (16, 10, 14))
        with cam(0.45):
            S.birds(c, t, get(an, "bd272", lambda: [(random.Random(k).uniform(0, 1300), random.Random(k + 9).uniform(700, 800),
                                                     -26, random.Random(k + 3).uniform(5, 8), k) for k in range(6)]), (40, 24, 40))
        vig(an, c, 150)

    def arming():
        lt3 = lt - c2
        lift = sstep(0.3, 1.3, lt3) * (1 - sstep(3.0, 4.0, lt3))
        focus = (560, 660)
        zoom = 1.0 + 0.06 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        M.plain_below(an, c, t, cam, "pb272", 0.2, 1.0, True, -40, 640, 872)
        coil_up = sstep(2.0, 3.0, lt3)
        PS = {"hand_kind": "sword", "sword": mix(150, 10, lift), "hand": (mix(60, 130, lift), mix(-250, -430, lift)),
              "rhand": (mix(-40, 20, coil_up), mix(-262, -330, coil_up)), "head": 2 - 6 * lift + 5 * coil_up + math.sin(t * 0.5),
              "wind": 0.9}

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("s:")
                person(cc, 440, 1520, 1.8, 1, PS, t, "sohrab")
                tag("")
            coil(cc, A("s:rhand"), 1.8 * zoom * 0.8, 120)
        an.figures(c, fs, DAWN, (0, 0, 1080, 1700), alpha=170, anchors=True)
        vig(an, c, 150)

    def ride():
        lt4 = lt - c3
        u = clamp(lt4 / (dur - c3 + 0.5))
        focus = (540, 760)
        zoom = 1.0 + 0.04 * ease(u)
        cam = Cam(c, focus, zoom)
        M.sky_day(c, 0.25, 900)
        with cam(0.1):
            S.sun(c, 860, 640, 60, (255, 246, 222), (255, 180, 120), 560, 150)
        rg = get(an, "rd272", lambda: S.make_ridge(-600, 1700, 760, 60, 281, 8, 4, 0.4))
        with cam(0.25):
            S.ridge(c, rg, (128, 92, 120))
        slope = lambda x: 860 + 0.34 * max(0.0, x - 380)
        with cam(1.0):
            c.drawPath(spath([(-300, 2400, 0), (-300, 870), (120, 862), (380, 860), (700, 968), (1080, 1100), (1400, 1220),
                              (1400, 2400, 0)]), paint(C(54, 38, 40)))
            S.tufts(c, get(an, "tf272", lambda: tufts_list(282, 20, -100, 1300, 900, 10, 24)), t, (34, 24, 26), 0.3)
        x = mix(1150, 420, ease(u))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, x, slope(x) + 4, 0.62, -1, "sohrab", t, {"hand": (110, -330), "rhand": (40, -320), "head": 2, "wind": 0.9},
                        "walk" if u < 0.98 else "stand", lt4 * 0.9, rider_scale=0.92, wind=0.8)
        an.figures(c, figs, COLT, (0, 300, 1080, 1300), alpha=190)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, vigil), (c1, sunrise), (c2, arming), (c3, ride)], 0.45)


# ================================================================== S03 the camp of Iran
def p27_s03(an, c, t):
    """'Below him lay the whole army of Iran: tents, banners, horses and elephants.' (the camp from the hill, a slow
    push-in) -- Sohrab close on the hilltop, looking down: 'Somewhere down there is the man who killed my uncle... and
    somewhere down there is my father.' -- he turns back: 'Bring me the prisoner. Bring me Hojir!'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 0.4

    def view():
        focus = (540, 760)
        zoom = 1.0 + 0.07 * ease(lt / (c1 + 0.4))
        camp_view(an, c, t, Cam(c, focus, zoom), "cv273", 0.42)
        vig(an, c, 140)

    def sohrab():
        lt2 = lt - c1
        turn = sstep(L[3][0] - 0.4, L[3][0] - 0.1, lt)
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), 0.0, head=6 - 6 * sstep(L[2][0], L[2][0] + 1.0, lt))
        if turn > 0.5:
            PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 9), 0.0, hand=(150, -420), kind="open", head=-4)
        hill_close(an, c, t, lt2, dur - c1, "hc273", [(560, 1520, 1.9, -1 if turn < 0.5 else 1, PS, "sohrab", "")], 0.07,
                   (560, 640))

    cuts(c, lt, [(0.0, view), (c1, sohrab)], 0.45)


# ================================================================== S04 the prisoner
def p27_s04(an, c, t):
    """The crest from the side: a guard leads Hojir up on a rope to Sohrab: 'Hojir, the keeper of the White Fortress,
    had been his prisoner since the first day.' -- the two on the hilltop, Sohrab holds up an arrow: 'Listen to me, Hojir.
    An archer's arrow must fly straight. A crooked arrow never finds its mark.' -- Sohrab close, low under the verse card
    ('whatever I ask, tell me the truth...') -- 'Tell me the truth, and you will have your freedom... and gold.' -- 'But
    if you lie to me, your place will be chains and prison.' -- Hojir close: 'I will tell you all I know. Why should I lie?'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(7)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 2.2
    c3 = L[4][0] - 0.3
    c4 = L[6][0] - 0.3

    def led():
        focus = (560, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        u = clamp(lt / (c1 - 0.6))
        gx = mix(1120, 760, ease(u))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("g:")
                person(cc, gx, 884, 0.6, -1, {"mode": "walk" if u < 1 else "stand", "phase": lt * 3.4, "stride": 14, "rhand": (-110, -300),
                                              "rhand_kind": "fist", "hand_kind": "spear", "hand": (100, -320), "wind": 0.6}, t, "warrior_tu")
                tag("h:")
                person(cc, gx + 200, 884, 0.6, -1, {"mode": "walk" if u < 1 else "stand", "phase": lt * 3.4 + 0.5, "stride": 13,
                                                    "hand": (70, -276), "rhand": (62, -270), "head": 12, "lean": 6, "wind": 0.6}, t, HOJIR)
                tag("")
                person(cc, 500, 878, 0.64, 1, {"hand": (40, -262), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.5), "wind": 0.9}, t,
                       "sohrab")
            rope(cc, A("g:rhand"), A("h:hand"), 24, 2.2)
        hill_side(an, c, t, cam, "hs274", figs, 0.42)
        vig(an, c, 145)

    def arrow_talk():
        lt2 = lt - c1
        up = sstep(L[1][0] + 0.2, L[1][0] + 0.9, lt)
        bend = sstep(L[2][0], L[2][0] + 0.6, lt)
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), hand=(mix(40, 120, up), mix(-262, -430, up)), kind="fist")

        def extra(cc, zoom):
            if up > 0.2:
                held_arrow(cc, A("s:hand"), 1.42 * zoom, -90 + 70 * bend, 2.5 * bend)
        two(an, c, t, lt2, c2 - c1 + 0.4, "ht274", PS, pose_hojir(t, 0.0, 0.0, head=-2), 0.05, extra=extra, anchors=True)

    def truth_close():
        lt3 = lt - c2
        PS = pose_sohrab(t, 0.0, head=2)
        PH = pose_hojir(t, 0.0, 0.0, head=6)
        hill_close(an, c, t, lt3, c3 - c2 + 0.4, "hc274", [(120, 2040, 2.3, 1, PS, "sohrab", ""), (900, 2010, 2.25, -1, PH, HOJIR, "")],
                   0.04, (540, 780))

    def promise():
        lt4 = lt - c3
        give = sstep(L[4][0], L[4][0] + 0.6, lt) * (1 - sstep(L[4][1], L[4][1] + 0.5, lt))
        warn = sstep(L[5][0] + 0.3, L[5][0] + 0.8, lt)
        hand = (mix(40, 150, give), mix(-262, -360, give))
        if warn > 0:
            hand = (mix(hand[0], 170, warn), mix(hand[1], -420, warn))
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), hand=hand, kind="open" if give > 0.3 and warn < 0.5 else "fist", lean=3 * warn)
        two(an, c, t, lt4, c4 - c3 + 0.4, "ht274b", PS, pose_hojir(t, 0.0, head=2 * warn), 0.05, 0.03)

    def hojir():
        lt5 = lt - c4
        PH = pose_hojir(t, jaw(an, "HOJIR", t, 8), head=-6)
        hill_close(an, c, t, lt5, dur - c4, "hc274b", [(600, 1540, 1.85, -1, PH, HOJIR, "")], 0.06, (600, 640))

    cuts(c, lt, [(0.0, led), (c1, arrow_talk), (c2, truth_close), (c3, promise), (c4, hojir)], 0.4)


# ================================================================== S05 the king's pavilion
def p27_s05(an, c, t):
    """Sohrab turns and points down at the camp: 'That great tent in the middle, of seven colours...' -- the king's
    pavilion close, a hundred elephants before it, the banner of the sun with a golden moon: '...a hundred elephants
    before it, and a banner with a golden moon. Whose is it?' -- Hojir: 'That is the king of Iran, Kavus. Elephants and
    lions guard his door.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(3)]
    c1 = L[1][0] + 0.2

    def point():
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), sstep(0.2, 0.8, lt))
        two(an, c, t, lt, c1 + 0.4, "ht275", PS, pose_hojir(t, 0.0, 1.0), 0.04, sface=-1, sx=420, hx=860)

    def king():
        lt2 = lt - c1
        focus = (560, 700)
        zoom = 1.0 + 0.08 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        pav_close(an, c, t, cam, "pc275", "kavus", 0.5, 860, 1.25, 580, 40, 0.74)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k in range(5):
                    elephant(cc, 100 + k * 220, 900 + 6 * (k % 2), 0.55, 1 if k < 2 else -1, t, k)
        an.figures(c, figs, MORN, (0, 200, 1080, 1100), alpha=150)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, point), (c1, king)], 0.45)


# ================================================================== S06 Tus and Gudarz
def p27_s06(an, c, t):
    """The black pavilion with the elephant banner, Tus before it: 'And the black tent on the right, with an elephant on
    its banner?' -- 'Tus, son of Nowzar.' -- the red pavilion with the golden lion, old Gudarz before it: 'And the red one,
    with the golden lion?' -- 'Gudarz, son of Keshvad.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(4)]
    c1 = L[2][0] - 0.3

    def tent(lt_, d_, name, key, look, x, extra, face=1, wx=(0, 0), wface=-1):
        focus = (560, 700)
        zoom = 1.0 + 0.07 * ease(lt_ / d_)
        cam = Cam(c, focus, zoom)
        pav_close(an, c, t, cam, key, name, 0.5, 860, 1.2, 600 if name == "tus" else 520)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Pn = {"hand": (40, -262), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.6), "wind": 0.6}
                Pn.update(extra)
                person(cc, x, 870, 0.66, face, Pn, t, look)
                for k, xx in enumerate(wx):
                    person(cc, xx, 868, 0.5, wface, {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262), "seed": k + 3}, t,
                           "warrior_ir")
        an.figures(c, figs, MORN, (0, 200, 1080, 1100), alpha=150)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, lambda: tent(lt, c1 + 0.4, "tus", "pc276", TUS, 250, {"rhand_kind": "spear", "rhand": (-10, -300)}, 1,
                                    (940, 1020), -1)),
                 (c1, lambda: tent(lt - c1, dur - c1, "gudarz", "pc276b", GUDARZ, 890, {"hand_kind": "staff", "hand": (70, -300)}, -1,
                                   (210, 290), 1))],
         0.4)


# ================================================================== S07 the green pavilion
def p27_s07(an, c, t):
    """Sohrab close, his eyes stop: 'Then Sohrab's eyes stopped on a green tent.' -- the camp, closing in on the green
    pavilion low in the frame under the verse card ('He asked about that green pavilion...') -- Rostam on a golden throne
    before it, warriors standing about him: 'Before it, on a golden throne, sat a warrior with mighty shoulders.' --
    Sohrab: 'Look at him... Even sitting, he is taller than the men around him.' -- Rakhsh close, stamping, the lasso
    coiled on his saddle: 'And that horse... as tall as he is...' -- the dragon banner and its golden lion against the
    sky -- Sohrab close: 'There is no man in Iran like him... and no horse like his.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(7)]
    c1 = L[1][0] - 2.2
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[5][0] - 0.3
    c5 = L[6][0] - 0.3

    def eyes():
        stop = sstep(1.2, 2.2, lt)
        PS = pose_sohrab(t, 0.0, head=mix(-4 + 6 * math.sin(lt * 1.6), 8, stop))
        hill_close(an, c, t, lt, c1 + 0.4, "hc277", [(560, 1520, 1.9, -1, PS, "sohrab", "")], 0.1, (480, 640))

    def closer():
        lt2 = lt - c1
        focus = (190, 845)
        zoom = 1.0 + 0.75 * ease(clamp(lt2 / (c2 - c1 + 0.4)))
        camp_view(an, c, t, Cam(c, focus, zoom), "cv277", 0.48, rocks=False, k=1.0)
        vig(an, c, 140)

    def rostam(lt_, d_, key):
        focus = (520, 700)
        zoom = 1.0 + 0.07 * ease(lt_ / d_)
        cam = Cam(c, focus, zoom)
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (60, -280), "head": 2 + 2 * math.sin(t * 0.4),
              "wind": 0.5}
        rostam_tent(an, c, t, cam, key, PR, 0.5, 870, focus, zoom)
        vig(an, c, 145)

    def rakhsh():
        lt3 = lt - c3
        focus = (560, 640)
        zoom = 1.0 + 0.06 * ease(lt3 / (c4 - c3 + 0.4))
        cam = Cam(c, focus, zoom)
        pav_close(an, c, t, cam, "pc277r", "rostam", 0.5, 1180, 1.6, 300, -200, 0.7)
        toss = sstep(0.8, 1.2, lt3) * (1 - sstep(1.8, 2.4, lt3))
        stamp = max(0.0, math.sin(lt3 * 5.0)) * sstep(2.6, 3.0, lt3)
        Ph = {"gait": "stand", "saddle": True, "neck": 10 + 18 * toss + 4 * math.sin(t * 0.9), "head": 6 - 10 * toss,
              "tail": 10 * math.sin(t * 1.4), "wind": 0.9}
        if toss > 0.5:
            Ph = {"gait": "rear", "rear": 12 * toss, "saddle": True}

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("rk:")
                horse(cc, 600, 1180 - 6 * stamp, 1.55, -1, Ph, t)
                tag("")
            coil(cc, A("rk:saddle"), 1.55 * zoom, 300)
        an.figures(c, fr, RAKHSH, (0, 0, 1080, 1500), alpha=200, anchors=True)
        vig(an, c, 145)

    def flag():
        lt4 = lt - c4
        focus = (540, 600)
        zoom = 1.0 + 0.06 * ease(lt4 / (c5 - c4 + 0.4))
        cam = Cam(c, focus, zoom)
        M.sky_day(c, 0.5, 1300)
        with cam(0.1):
            S.sun(c, 860, 900, 60, (255, 248, 224), (255, 210, 150), 560, 150)
            get(an, "cl277", lambda: S.Clouds([(330, 12), (420, 9), (520, 14)], 283, 300, 700)).draw(c, t, (184, 180, 204), 140)
        with cam(0.6):
            pavilion(c, 760, 1500, 2.4, t, PAVS["rostam"][2], door=0.2)
        with cam(1.0):
            banner(c, 300, 1420, 1.25, t, PAVS["rostam"][5], "dragon", GOLD, "lion", 0.3)
        vig(an, c, 140)

    def wonder():
        lt5 = lt - c5
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 7), head=8 - 4 * sstep(L[6][0] + 1.6, L[6][0] + 2.4, lt))
        hill_close(an, c, t, lt5, dur - c5, "hc277b", [(560, 1560, 2.0, -1, PS, "sohrab", "")], 0.06, (520, 640))

    cuts(c, lt, [(0.0, eyes), (c1, closer), (c2, lambda: rostam(lt - c2, c3 - c2 + 0.4, "rt277")), (c3, rakhsh), (c4, flag),
                 (c5, wonder)], 0.4)


# ================================================================== S08 + END Hojir's silence
def p27_s08(an, c, t):
    """Sohrab turns to Hojir: 'Tell me, Hojir... who is the man in the green tent?' -- Hojir close, looking down at the
    camp: 'Hojir knew that tent. He knew that horse.' -- a pale golden shadow of Rostam rises in the sky behind him: 'It
    was Rostam.' -- over Hojir's shoulder, Sohrab looms: 'And he thought: if I tell him, this young giant will go
    straight to Rostam.' -- Hojir close: 'That man... he is...'"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.4

    def ask():
        PS = pose_sohrab(t, jaw(an, "SOHRAB", t, 8), hand=(mix(40, 140, sstep(0.3, 0.9, lt)), mix(-262, -340, sstep(0.3, 0.9, lt))),
                         kind="open")
        two(an, c, t, lt, c1 + 0.4, "ht278", PS, pose_hojir(t, 0.0, sstep(1.4, 2.2, lt)), 0.05)

    def knew():
        lt2 = lt - c1
        vis = sstep(L[2][0] - 0.3, L[2][0] + 1.0, lt)

        def before(c_, cam_):
            if vis > 0.01:
                with cam_(0.3):
                    ghost_layer(c_, (0, 0, W, H), 0.55 * vis, (255, 222, 160), 4.0)
                    person(c_, 300, 1260, 1.7, 1, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "head": -2, "wind": 0.8,
                                                    "stance": (58, 48)}, t, "rostam")
                    c_.restore()
        PH = pose_hojir(t, 0.0, 1.0 - 0.6 * vis, head=4)
        hill_close(an, c, t, lt2, c2 - c1 + 0.4, "hc278", [(700, 1560, 1.95, -1, PH, HOJIR, "")], 0.08, (640, 640),
                   before=before)

    def looms():
        lt3 = lt - c2
        focus = (560, 700)
        zoom = 1.0 + 0.05 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        hill_back(an, c, t, cam, "hb278", 0.45)
        PS = pose_sohrab(t, 0.0, head=10, hand=(60, -270), kind="fist")

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 420, 1500, 1.9, 1, PS, t, "sohrab")
        an.figures(c, fs, MORN, (0, 0, 1080, 1700), alpha=165)

        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 1000, 2100, 2.6, -1, pose_hojir(t, 0.0, 0.0, head=-8), t, HOJIR)
        an.figures(c, fh, MORN, (0, 0, 1080, 1900), alpha=110)
        vig(an, c, 160)

    def last():
        lt4 = lt - c3
        PH = pose_hojir(t, jaw(an, "HOJIR", t, 7), 0.3, head=2)
        hill_close(an, c, t, lt4, dur - c3, "hc278b", [(620, 1600, 2.1, -1, PH, HOJIR, "")], 0.12, (600, 620))

    cuts(c, lt, [(0.0, ask), (c1, knew), (c2, looms), (c3, last)], 0.4)


P27 = {"S01": p27_s01, "TITLE": p27_s01, "S02": p27_s02, "S03": p27_s03, "S04": p27_s04, "S05": p27_s05, "S06": p27_s06,
       "S07": p27_s07, "S08": p27_s08, "END": p27_s08}
SHIFT27 = {}

register(P27, SHIFT27)
