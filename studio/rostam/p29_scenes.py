"""Part 29 (Are You Rostam?; row 15 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p28_scenes (and through it parts 15-27's helpers) and registers part 29's shots.
New here, to reuse (part 30 imports them): field29() (the field between the two armies by day: the army of Iran and its
tents at the LEFT, the Turanian host and the White Fortress on its hill at the RIGHT, a bright dusty plain; warm 0..1
turns the light to late afternoon), rakhsh() (Rakhsh saddled, Rostam on him), duel() (Rostam on Rakhsh with a warm gold
rim GOLDR and Sohrab on his colt with its rose rim; both anchor sets are computed first so weapons, sparks or a rope can
join them), close29() (one rider close on the field), king_tent() (Kavus's seven-coloured pavilion by day with its
ropes and a row of pegs; pegs_out 0..1 tears the pegs out of the left side, fall 0..1 brings that side down),
flying_pegs(), trumpeter(), fleeing() (soldiers running away like sheep), sam_vision() (Sam's pale shadow in the sky
behind someone), palms() (a rider rubbing his palms together), shade() (the light dimming over a close-up: 'the bright
day grew dark before his eyes').
Line timings come from p29/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p15_scenes as M
import p16_scenes as P16
import p17_scenes as Q17
import p21_scenes as K
import p22_scenes as Z
import p25_scenes as Y
import p27_scenes as T
import p28_scenes as V
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, tufts_list
from p05_scenes import register, ghost_layer
from p07_scenes import LN
from p11_scenes import COLT, army_band, draw_band, sit_throne
from p13_scenes import cuts

MORN, RAKHSH = T.MORN, T.RAKHSH
GIV, TUS, SAM = K.GIV, K.TUS, Y.SAM
GOLDR = (255, 198, 128)          # Rostam and Rakhsh on the duel field (Sohrab's colt keeps its rose rim COLT)
MID = 0.85                       # late morning / midday light
P = "p29"


# ------------------------------------------------------------------ the field between the armies
def sky29(c, mood=MID, warm=0.0, y1=900):
    """Day sky (mood 0 = dawn .. 1 = clear), warm 0..1 = late afternoon gold."""
    top = mixc(mixc((38, 42, 96), (70, 104, 164), mood), (70, 62, 120), warm)
    mid = mixc(mixc((170, 112, 146), (150, 172, 204), mood), (224, 150, 136), warm)
    low = mixc(mixc((252, 182, 136), (238, 222, 194), mood), (254, 202, 140), warm)
    S.lin(c, 0, y1, [(0, top), (0.5, mid), (0.85, low), (1, low)])


def bands29():
    """The two hosts, drawn once: the army of Iran (p22's band, facing left in the image; drawn mirrored so it faces
    the field) and the Turanian host (p11's band)."""
    return Z.zabol_band(False, 296, 1500, 300), army_band(False, 297, 1500, 300)


IR_TENTS = [(-150, 0.13, (140, 96, 80)), (-60, 0.16, (150, 118, 92)), (40, 0.12, (126, 104, 96)), (130, 0.19, (172, 146, 116)),
            (240, 0.14, (110, 92, 96)), (320, 0.17, (190, 170, 140))]
TU_TENTS = [(720, 0.13, (92, 64, 70)), (810, 0.16, (110, 78, 80)), (930, 0.12, (86, 60, 66)), (1040, 0.15, (100, 70, 72))]


def field29(an, c, t, cam, key, gy=880, mood=MID, warm=0.0, armies=1.0, fort_on=True, sun=True):
    """The field between the two armies: sky, sun and clouds, far ridges, the White Fortress on its hill at the right,
    the army of Iran with its tents at the left, the Turanian host at the right, the bright plain (ground line gy)."""
    sky29(c, mood, warm, gy + 20)
    if sun:
        with cam(0.1):
            S.sun(c, 870, gy - mix(mix(300, 440, mood), 260, warm), mix(58, 70, warm), (255, 246, 222),
                  mixc((255, 214, 150), (255, 166, 100), warm), 560, 150)
            get(an, key + "cl", lambda: S.Clouds([(gy - 560, 12), (gy - 480, 9), (gy - 390, 14)], 291, 300, 640)).draw(
                c, t, mixc((180, 178, 204), (176, 116, 128), warm), 140)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 120, 50, 292, 8, 4, 0.4),
                                      S.make_ridge(-600, 1700, gy - 66, 16, 293)))
    with cam(0.22):
        S.ridge(c, rg[0], mixc(mixc((140, 100, 124), (134, 140, 164), mood), (150, 104, 118), warm))
    with cam(0.35):
        if fort_on:
            c.drawPath(spath([(600, gy, 0), (720, gy - 70), (840, gy - 118), (960, gy - 128), (1100, gy - 110),
                              (1260, gy - 60), (1400, gy - 20, 0)]),
                       paint(C(*mixc(mixc((120, 88, 92), (130, 118, 114), mood), (140, 92, 94), warm))))
            M.fort(an, c, t, 860, gy - 128 - 540 * 0.24, 0.24, 0.0, key + "f")
        haze = mixc((236, 224, 200), (250, 196, 150), warm)
        S.lin(c, gy - 150, gy - 40, [(0, (*haze, 0)), (1, (*haze, 120))], (-600, gy - 150, 1700, gy - 40))
    with cam(0.5):
        S.ridge(c, rg[1], mixc(mixc((176, 120, 110), (176, 150, 124), mood), (184, 128, 108), warm))
        if armies > 0.01:
            for (x, s_, col) in IR_TENTS:
                S.tent(c, x, gy - 58, s_, 0.0, mixc(col, (200, 170, 140), 0.2))
            for (x, s_, col) in TU_TENTS:
                S.tent(c, x, gy - 60, s_, 0.0, col)
            ir, tu = get(an, "bands29", bands29)
            dark = mixc((96, 76, 84), (110, 74, 70), warm)
            for img, x0 in ((ir, 330), (tu, 1160)):
                c.save()
                c.translate(x0, gy - 128)
                c.scale(-0.3, 0.3)
                draw_band(c, img, 0, 0, dark, armies)
                c.restore()
    with cam(0.85):
        ground(c, gy, mixc(mixc((232, 172, 116), (226, 192, 140), mood), (236, 170, 110), warm), (98, 68, 48))
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(298, 30, -300, 1400, gy + 26, 8, 20)), t, (76, 52, 38), 0.2)


def air_dust(c, t, gy, warm=0.0, n=4, a=60):
    for k in range(n):
        S.dust(c, 140 + k * 260 + 40 * math.sin(t * 0.3 + k), gy - 60 - 30 * (k % 2), 110, t,
               mixc((240, 220, 186), (250, 196, 150), warm), a, k + 40)


# ------------------------------------------------------------------ riders
def rakhsh(rp, t, gait="stand", phase=0.0, rear=0.0, rider="rostam", **kw):
    """Rakhsh, saddled, with Rostam on him (rider=None: riderless)."""
    if rear > 1:
        P_ = {"gait": "rear", "rear": rear}
    else:
        P_ = {"gait": gait, "phase": phase}
        if gait == "stand":
            P_.update(neck=8 + 5 * math.sin(t * 1.4), head=4 * math.sin(t * 1.1), tail=8 * math.sin(t * 1.3))
    P_.update(saddle=True, wind=0.7)
    if rider:
        P_.update(rider=rider, rider_pose=rp)
    P_.update(kw)
    return P_


def duel(an, c, t, focus, zoom, setf, R=None, So=None, er=None, es=None, anchors=False, box=(0, 0, 1080, 1600), front=None):
    """A set (setf(cam)) with Rostam on Rakhsh R and Sohrab on his colt So, each (x, y, s, face, P) in the camera's
    world; Rostam's pass has the gold rim, Sohrab's the colt's rose one. er(cc) / es(cc) draw extra things in each pass
    (screen coordinates, from the anchors 'r:...' / 's:...'); anchors=True computes both anchor sets first."""
    cam = Cam(c, focus, zoom)
    setf(cam)

    def fr(cc):
        if R:
            with Cam(cc, focus, zoom)(1.0):
                tag("r:")
                horse(cc, R[0], R[1], R[2], R[3], R[4], t)
                tag("")
        if er:
            er(cc)

    def fs(cc):
        if So:
            with Cam(cc, focus, zoom)(1.0):
                tag("s:")
                horse(cc, So[0], So[1], So[2], So[3], So[4], t)
                tag("")
        if es:
            es(cc)
    if anchors:
        ANCH.clear()
        Pen.mode = "anchor"
        fr(c)
        fs(c)
        Pen.mode = "fill"
    if R or er:
        an.figures(c, fr, GOLDR, box, alpha=180)
    if So or es:
        an.figures(c, fs, COLT, box, alpha=200)
    if front:
        front(cam)
    return cam


def close29(an, c, t, lt, dur, key, who, rp, x=None, y=1420, s=1.2, zk=0.06, focus=(540, 620), hp=None, gy=1100, warm=0.0,
            mood=MID, before=None, after=None, extra=None, anchors=False, zoom0=0.0, armies=1.0):
    """One rider close on the field: who 'rostam' (on Rakhsh at the left, facing right, gold rim) or 'sohrab' (on his
    colt at the right, facing left, rose rim); the hooves are below the subtitles. hp: extra horse params."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    field29(an, c, t, cam, key, gy, mood, warm, armies)
    if before:
        before(c, cam)
    if who == "rostam":
        face, rim, P_ = 1, GOLDR, rakhsh(rp, t, **(hp or {}))
        x = 380 if x is None else x
    else:
        face, rim, P_ = -1, COLT, Q17.colt(rp, t, **(hp or {}))
        x = 700 if x is None else x

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("c:")
            horse(cc, x, y, s, face, P_, t)
            tag("")
        if extra:
            extra(cc)
    an.figures(c, figs, rim, (0, 0, 1080, 1700), alpha=185, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, 155)
    return cam


def pose_r(t, jw=0.0, head=0.0, hand=None, kind="oxmace", mace=10.0, rhand=None, lean=0.0, wind=0.7, **kw):
    """Rostam in the saddle, the ox-headed mace upright in his hand."""
    P_ = {"hand_kind": kind, "hand": hand or (110, -330), "mace": mace, "rhand": rhand or (60, -290),
          "head": 2 + head + 1.5 * math.sin(t * 0.6), "jaw": jw, "lean": lean, "wind": wind}
    P_.update(kw)
    return P_


def pose_s(t, jw=0.0, head=0.0, level=0.0, hand=None, rhand=None, lean=0.0, wind=0.9, **kw):
    """Sohrab in the saddle with his lance (level 0 = upright, 1 = couched)."""
    P_ = M.lance_pose(level, {"head": 1 + head + math.sin(t * 0.7), "jaw": jw, "lean": lean, "wind": wind,
                              "rhand": rhand or (-20, -280)})
    if hand:
        P_["hand"] = hand
    P_.update(kw)
    return P_


def palms(t, u, jw=0.0, head=0.0):
    """Sohrab rubbing his palms together in the saddle (u 0..1 fades the gesture in)."""
    r = math.sin(t * 9.0)
    return {"hand": (mix(100, 92 + 10 * r, u), mix(-330, -352, u)), "hand_kind": "open",
            "rhand": (mix(-20, 74 - 10 * r, u), mix(-280, -346, u)), "rhand_kind": "open",
            "head": 4 * u + head + math.sin(t * 0.7), "jaw": jw, "lean": 2 * u, "wind": 0.9}


def sam_vision(c, cam, a, t, x=700, y=1400, s=2.0, face=-1):
    """Sam, Rostam's grandfather, as a pale golden shadow in the sky (a likeness)."""
    if a <= 0.01:
        return
    with cam(0.5):
        ghost_layer(c, (0, 0, W, H), 0.55 * a, (255, 226, 166), 4.0)
        person(c, x, y, s, face, {"hand_kind": "mace", "hand": (110, -330), "mace": 14, "head": -2, "wind": 0.7,
                                  "stance": (58, 48), "rhand": (-30, -262)}, t, SAM)
        c.restore()


def shade(c, a, cx=640, cy=640):
    """The light dimming over the frame (a cloud over the sun, a darkness before someone's eyes)."""
    if a <= 0.01:
        return
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1300, [C(14, 8, 24, 90 * a), C(10, 6, 18, 200 * a)],
                                               [0.25, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10), p)


# ------------------------------------------------------------------ the king's pavilion, its pegs, the trumpets
PEGS = [(-336, 2), (-306, 0)] + [(-282 + k * 25, 6 + (k % 2) * 5) for k in range(10)]      # outer left .. inner


def pavilion_w(c, col, stripes, t, door=0.3, shade=0.4, fall=0.0, slack=0.0, trim=T.GOLD):
    """T.pavilion (local units, standing on y=0) with its left side brought down: fall 0..1 lowers every point of the
    left part toward the ground (the roof slopes down to the left, the wall folds); slack 0..1 lets the left ropes fall
    loose on the ground."""
    f = ease(clamp(fall))

    def wp(px, py):
        d = f * clamp((80 - px) / 320) ** 1.2
        return (px - 40 * d * (-py / 330), py * (1 - 0.82 * d))

    def W_(pts):
        return [(*wp(p[0], p[1]), *p[2:]) for p in pts]
    sh = skia.Paint(AntiAlias=True, Color=C(20, 14, 20, 70))
    c.drawOval(skia.Rect.MakeLTRB(-270 - 40 * f, -14, 260, 16), sh)
    rp = skia.Paint(AntiAlias=True, Color=C(40, 30, 34, 200))
    rp.setStyle(skia.Paint.kStroke_Style)
    rp.setStrokeWidth(3)
    for sx in (-1, 1):
        for (ax, ay, bx) in ((206, -158, 300), (150, -226, 330)):
            a = wp(sx * ax, ay)
            path = skia.Path()
            path.moveTo(*a)
            if sx == 1 or slack <= 0.0:
                path.lineTo(sx * bx, 0)
            else:          # torn loose: the rope whips and falls on the ground beside the tent
                k = ease(clamp(slack))
                end = (mix(sx * bx, a[0] - 170, k), mix(0, 6, k))
                path.quadTo(mix((a[0] + end[0]) / 2, a[0] - 60, k), mix(a[1] / 2 - 40, 8, k), *end)
            c.drawPath(path, rp)
    body = spath(W_([(-220, 0, 0), (-214, -120), (-206, -160, 0), (-150, -228), (-70, -300), (0, -330, 0), (70, -300),
                     (150, -228), (206, -160, 0), (214, -120), (220, 0, 0)]))
    c.drawPath(body, paint(C(*col)))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    if stripes:
        n = len(stripes) * 2
        for k in range(n):
            x0 = -230 + k * 460 / n
            q = [(x0, 10), (x0 + 460 / n, 10), (mix(x0 + 460 / n, 0, 0.93), -340), (mix(x0, 0, 0.93), -340)]
            c.drawPath(ppath([wp(*p) for p in q]), paint(C(*stripes[k % len(stripes)])))
    gl = skia.Paint(AntiAlias=True, Color=C(*mixc(col, (20, 12, 20), 0.35), 150))
    gl.setStyle(skia.Paint.kStroke_Style)
    gl.setStrokeWidth(3)
    for k in range(-3, 4):
        a, b, d = wp(0, -330), wp(k * 64, -150), wp(k * 66, 0)
        c.drawLine(a[0], a[1], b[0], b[1], gl)
        c.drawLine(b[0], b[1], d[0], d[1], gl)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(-220, 0), skia.Point(220, 0)],
                                               [C(20, 12, 24, int(150 * f)), C(255, 236, 200, 50), C(0, 0, 0, 0), C(20, 12, 24, int(170 * shade))],
                                               [0.0, 0.25, 0.5, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-280, -350, 240, 20), p)
    c.restore()
    tp = paint(C(*trim))
    xs = [-208 + 416 * i / 16 for i in range(17)]
    c.drawPath(ppath([wp(xx, -168) for xx in xs] + [wp(xx, -156) for xx in xs[::-1]]), tp)
    for k in range(13):
        xx = -204 + k * 34
        c.drawPath(spath(W_([(xx, -158, 0), (xx + 17, -136), (xx + 34, -158, 0)])), tp)
    arch = spath(W_([(-46, 0, 0), (-46, -88), (0, -126, 0), (46, -88), (46, 0, 0)]))
    c.drawPath(arch, paint(C(*mixc((28, 18, 22), (255, 190, 120), 0.6 * door))))
    edge = skia.Paint(AntiAlias=True, Color=C(*trim))
    edge.setStyle(skia.Paint.kStroke_Style)
    edge.setStrokeWidth(6)
    c.drawPath(arch, edge)
    a, b = wp(0, -384), wp(0, -326)
    c.drawPath(ppath([(a[0] - 4, a[1]), (a[0] + 4, a[1]), (b[0] + 4, b[1]), (b[0] - 4, b[1])]), paint(C(*INK)))
    fx, fy = wp(0, -392)
    c.drawCircle(fx, fy, 11, tp)


def king_tent(c, x, y, s, t, n_out=0, fall=0.0, slack=None, door=0.3):
    """Kavus's great pavilion of seven colours (plain paint, standing on y) with its ropes and a row of pegs along its
    left side; n_out pegs are already torn out (from the inner end: Sohrab rides from right to left), fall 0..1 brings
    the left side down."""
    col, stripes = T.PAVS["kavus"][2], T.PAVS["kavus"][3]
    if slack is None:
        slack = clamp(n_out / 4)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pavilion_w(c, col, stripes, t, door * (1 - fall), 0.4, fall, slack)
    pk = paint(C(*INK))
    n = len(PEGS)
    for i, (px, py) in enumerate(PEGS):
        if i < n - n_out:
            c.drawPath(ppath([(px - 5, py + 2), (px + 5, py + 2), (px + 2.5, py - 26), (px - 2.5, py - 26)]), pk)
    for px in (300, 330):
        c.drawPath(ppath([(px - 5, 2), (px + 5, 2), (px + 2.5, -26), (px - 2.5, -26)]), pk)
    c.restore()


def flying_pegs(c, x, y, s, lt, leave, seed=7):
    """The torn-out pegs of king_tent's left side flying up and away, spinning (plain dark paint); peg i leaves the
    ground at lt = leave[i]."""
    rnd = random.Random(seed)
    pk = paint(C(*INK))
    for i, (px, py) in enumerate(PEGS):
        vx, vy, spin = rnd.uniform(-520, -220), rnd.uniform(-1250, -850), rnd.uniform(-1100, 1100)
        u = lt - leave[i]
        if u < 0 or u > 2.0:
            continue
        gx = x + s * (px + vx * u)
        gy = y + s * (py + vy * u + 1500 * u * u)
        if gy > y + 30:
            continue
        c.save()
        c.translate(gx, gy)
        c.rotate(spin * u)
        c.drawPath(ppath([(-6 * s, 15 * s), (6 * s, 15 * s), (3 * s, -15 * s), (-3 * s, -15 * s)]), pk)
        c.restore()


def trumpeter(cc, x, y, s, face, t, up=0.0, seed=0.0):
    """A man blowing a long trumpet (karnay), puppet pen."""
    person(cc, x, y, s, face, {"hand": (100, -470 - 40 * up), "hand_kind": "fist", "rhand": (70, -462 - 40 * up),
                               "head": -6 - 8 * up + 1.5 * math.sin(t * 3 + seed), "lean": -3, "seed": seed}, t, "guard")
    Z.horn(cc, x, y, s, face, up)


FLEE = [(0, 0, 1.0, 0.0), (190, -46, 0.78, 0.7), (330, 10, 1.04, 1.9), (520, -60, 0.72, 2.6), (640, -22, 0.86, 4.1),
        (840, 14, 1.0, 5.0), (980, -50, 0.76, 0.9)]          # (x offset, depth y offset, scale, phase) of the fleeing men


def fleeing(cc, lt, t, x0, y, s, speed=260.0, face=-1, n=7):
    """Soldiers running away (to the left, face -1) at several depths, well apart, scattered like sheep before a lion."""
    for i, (dx, dy, sc, ph) in enumerate(FLEE[:n]):
        xx = x0 + dx * s / 0.6 + face * speed * lt * (0.8 + 0.3 * sc)
        look = "warrior_ir" if i % 3 else "guard"
        person(cc, xx, y + dy * s / 0.6, s * sc, face, {"mode": "walk", "phase": lt * 6.4 + ph, "stride": 30, "lean": 14,
                                                       "hand": (110, -440), "hand_kind": "open", "rhand": (-40, -330),
                                                       "rhand_kind": "open", "head": -6, "seed": i}, t, look)


def tent_set(an, c, t, cam, key, gy=1000, fall=0.0, n_out=0, tx=420, ts=1.2, mood=0.6, banner=True, bx=None):
    """Before Kavus's pavilion in the morning: sky, far ridges, tents of the camp, the king's tent at tx (scale ts) with
    the Kaviani banner beside it (at bx; default right of the tent), the dusty ground at gy."""
    M.sky_day(c, mood, gy - 40)
    with cam(0.1):
        S.sun(c, 880, gy - 520, 56, (255, 248, 224), (255, 210, 150), 520, 140)
        get(an, key + "cl", lambda: S.Clouds([(gy - 640, 12), (gy - 560, 9), (gy - 470, 14)], 294, 300, 600)).draw(c, t, (184, 180, 204), 140)
    rg = get(an, key + "rg", lambda: S.make_ridge(-600, 1700, gy - 230, 40, 295, 8, 4, 0.4))
    with cam(0.25):
        S.ridge(c, rg, mixc((150, 112, 136), (140, 144, 168), mood))
        S.lin(c, gy - 250, gy + 600, [(0, (228, 206, 172)), (0.4, (220, 186, 144)), (1, (130, 96, 76))], (-600, gy - 250, 1700, gy + 600))
    with cam(0.45):
        rnd = random.Random(299)
        for k in range(8):
            S.tent(c, rnd.uniform(-100, 1180), gy - 190 + rnd.uniform(-8, 20), rnd.uniform(0.26, 0.4), 0.0,
                   rnd.choice([(150, 118, 92), (126, 104, 96), (172, 146, 116), (110, 92, 96)]))
    with cam(0.75):
        king_tent(c, tx, gy - 6, ts, t, int(n_out), fall)
        if banner:
            K.kaviani(c, tx + 360 * ts if bx is None else bx, gy, 0.62 * ts, t)
    with cam(1.0):
        ground(c, gy, (226, 196, 152), (120, 88, 68))
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(300, 30, -300, 1400, gy + 24, 8, 20)), t, (90, 66, 50), 0.2)


# ================================================================== S01 + TITLE (hook)
def p29_s01(an, c, t):
    """Hook + title: Sohrab close on his colt, his lance upright: 'Old warrior... my heart tells me something strange.'
    -- 'Tell me the truth. Are you Rostam?' -- Rostam close on Rakhsh, silent (the title comes up over him)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][1] + 0.4

    def ask():
        lean = sstep(L[1][0] - 0.2, L[1][0] + 0.8, lt)
        rp = pose_s(t, jaw(an, "SOHRAB", t, 8), head=3 - 3 * lean, lean=3 * lean, level=0.0)
        close29(an, c, t, lt, c1 + 0.4, "c291", "sohrab", rp, zk=0.07)

    def silent():
        lt2 = lt - c1
        rp = pose_r(t, 0.0, head=mix(2, 7, sstep(0.6, 2.2, lt2)))
        close29(an, c, t, lt2, dur - c1, "c291b", "rostam", rp, zk=0.05)

    cuts(c, lt, [(0.0, ask), (c1, silent)], 0.4)


# ================================================================== S02 the challenge
def p29_s02(an, c, t):
    """Sohrab gallops alone across the plain toward the camp of Iran: 'Sohrab, the young champion of Turan, rode alone to
    the camp of Iran.' -- before the king's pavilion, the warriors of Iran step back, eyes down: 'Not one hero of Iran
    dared to look him in the eye.' -- Sohrab close, shouting at the tent: 'Kavus! You call yourself a king... but where
    is your courage?' -- 'The night my uncle was killed, I swore to hang you alive on a gallows!' -- wider, his lance
    raised: 'Which of your heroes will come out and fight me?' -- 'No one answered.' (silence, banners in the wind)"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3

    def ride():
        u = clamp(lt / (c1 + 0.4))
        focus = (540, 760)
        zoom = 1.0 + 0.04 * u
        cam = Cam(c, focus, zoom)
        T.camp_view(an, c, t, cam, "cv292", 0.55, rocks=False)
        x = mix(1250, 380, u)
        rp = M.lance_pose(0.0, {"head": 2, "wind": 1.2, "lean": 8, "jaw": 0.0})
        with cam(1.0):
            for k in range(5):
                S.dust(c, x + 160 + 60 * k, 1046, 60 + 18 * k, t, (236, 206, 160), 120 - 18 * k, k + 3)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, 1060, 0.58, -1, Q17.colt(rp, t, "gallop", t * 2.2), t)
        an.figures(c, figs, COLT, (0, 300, 1080, 1300), alpha=200)
        vig(an, c, 140)

    def before_tent(lt2, d2, jw_on=False, raise_=0.0):
        focus = (540, 700)
        zoom = 1.0 + 0.05 * ease(lt2 / max(d2, 0.1))
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts292", 1000, 0.0, 0, 330, 1.05, banner=False)
        back = sstep(0.4, 2.0, lt2)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, (x, y, s_) in enumerate(((170, 1012, 0.6), (330, 990, 0.5), (470, 1016, 0.58))):
                    person(cc, x - 40 * back * (1 + 0.3 * k), y, s_, 1,
                           {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262), "head": 4 + 10 * back + math.sin(t * 0.7 + k),
                            "lean": -4 * back, "seed": k}, t, "warrior_ir")
        an.figures(c, figs, MORN, (0, 200, 1080, 1200), alpha=150)
        rp = pose_s(t, jaw(an, "SOHRAB", t, 9) if jw_on else 0.0, head=-4 * raise_, hand=(mix(100, 112, raise_), mix(-330, -470, raise_)))

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 830, 1010, 0.78, -1, Q17.colt(rp, t, rear=14 * sstep(0.2, 0.6, lt2) * (1 - sstep(1.0, 1.6, lt2))), t)
        an.figures(c, fs, COLT, (0, 100, 1080, 1300), alpha=200)
        vig(an, c, 145)

    def shout():
        lt3 = lt - c2
        up = sstep(L[3][0], L[3][0] + 0.6, lt) * (1 - sstep(L[3][1], L[3][1] + 0.5, lt))
        rp = pose_s(t, jaw(an, "SOHRAB", t, 10), head=-3 - 3 * up, hand=(mix(100, 116, up), mix(-330, -470, up)),
                    rhand=(mix(-20, 60, up), mix(-280, -330, up)), rhand_kind="fist")

        def before(c_, cam_):
            with cam_(0.6):
                king_tent(c_, 240, 1040, 0.9, t)
        close29(an, c, t, lt3, c3 - c2 + 0.4, "c292", "sohrab", rp, x=720, zk=0.06, before=before)

    def who():
        before_tent(lt - c3 + 2.5, dur - c3 + 2.5, jw_on=True, raise_=sstep(L[4][0], L[4][0] + 0.6, lt))

    cuts(c, lt, [(0.0, ride), (c1, lambda: before_tent(lt - c1, c2 - c1 + 0.4)), (c2, shout), (c3, who)], 0.4)


# ================================================================== S03 seventy pegs
def p29_s03(an, c, t):
    """Sohrab gallops at the king's pavilion, roaring: 'Then, roaring, he rode at the king's great tent.' -- along the
    tent's left side, his lance low, the pegs flying out of the ground one after another (verse: 'He bent low, levelled
    his spear... and with one blow tore out seventy tent pegs') -- the left side of the tent sags and comes crashing down
    in dust: 'One side of the king's tent came crashing down.' -- trumpeters blow, the soldiers run like sheep while he
    rears: 'Trumpets sounded, and the army scattered like sheep before a lion.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 2.2
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    NP = len(PEGS)
    run0, run_d = L[1][0] + 0.5, 3.2             # Sohrab's gallop along the tent (the lance tears the pegs as it passes)
    TX, TY, TS = 560, 790, 1.25                   # the tent in the peg shot: its base just under the verse card
    HX0, HX1, HY, HS = 1450, -520, 960, 0.78

    def peg_leave(zoom, focus):
        """When the lance tip passes each peg: the tip's offset from the horse is read from an anchor pass."""
        rp = pose_s(t, 0.0, level=1.35, lean=12, wind=1.3, hand=(118, -330))
        ANCH.clear()
        Pen.mode = "anchor"
        with Cam(c, focus, zoom)(1.0):
            tag("s:")
            horse(c, 1000, HY, HS, -1, Q17.colt(rp, t, "gallop", 0.25), t)
            tag("")
        Pen.mode = "fill"
        tip = A("s:tip")
        d = (focus[0] + (tip[0] - focus[0]) / zoom) - 1000 if tip else -380
        out = []
        for (px, _py) in PEGS:
            xw = TX + TS * px - d                    # horse x when the tip is over the peg
            out.append(run0 + (HX0 - xw) / (HX0 - HX1) * run_d)
        return out

    def charge():
        u = clamp(lt / (c1 + 0.4))
        focus = (540, 720)
        zoom = 1.0 + 0.05 * u
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts293", 1000, 0.0, 0, 330, 1.0, banner=False)
        x = mix(1250, 780, ease(u))
        rp = pose_s(t, 7.0, level=sstep(0.3, 0.9, u) * 0.9, lean=8, wind=1.2)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, 1010, 0.74, -1, Q17.colt(rp, t, "gallop", t * 2.2), t)
        an.figures(c, fs, COLT, (0, 100, 1080, 1300), alpha=200)
        Q17.trail(c, x, 1000, lt, t, 1.0, 1, 3)
        vig(an, c, 145)

    def pegs():
        lt2 = lt - c1
        focus = (520, 700)
        zoom = 1.02 + 0.03 * ease(lt2 / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        leave = peg_leave(zoom, focus)
        n_out = sum(1 for v in leave if lt >= v)
        wob = 0.1 * sstep(leave[0], leave[0] + 1.2, lt) * (1 + 0.3 * math.sin(lt * 9))
        M.sky_day(c, 0.6, TY - 40)
        with cam(0.1):
            S.sun(c, 900, 330, 56, (255, 248, 224), (255, 210, 150), 520, 140)
        with cam(0.3):
            S.lin(c, TY - 260, TY + 700, [(0, (228, 206, 172)), (0.4, (220, 186, 144)), (1, (130, 96, 76))], (-600, TY - 260, 1700, TY + 700))
            rnd = random.Random(301)
            for k in range(7):
                S.tent(c, rnd.uniform(-100, 1180), TY - 240 + rnd.uniform(-8, 12), rnd.uniform(0.24, 0.34), 0.0,
                       rnd.choice([(150, 118, 92), (126, 104, 96), (172, 146, 116)]))
        with cam(1.0):
            ground(c, TY, (226, 196, 152), (120, 88, 68))
            king_tent(c, TX, TY, TS, t, n_out, wob, clamp((lt - leave[NP - 1]) / 0.8) if n_out else 0.0)
            flying_pegs(c, TX, TY, TS, lt, leave)
            for k in (NP - 1, NP // 2, 0):
                P16.dust_puff(c, TX + TS * PEGS[k][0], TY - 6, t, leave[k], lt, 0.55)
        # Sohrab gallops from right to left in front of the tent, his lance low over the pegs
        run = clamp((lt - run0) / run_d)
        x = mix(HX0, HX1, run)
        rp = pose_s(t, 6.0, level=1.35, lean=12, wind=1.3, hand=(118, -330))

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, HY, HS, -1, Q17.colt(rp, t, "gallop", t * 2.3), t)
        if 0 < run < 1:
            an.figures(c, fs, COLT, (0, 100, 1080, 1400), alpha=200)
            with cam(1.0):
                Q17.trail(c, x, HY - 10, lt, t, 1.0, 1, 5)
        vig(an, c, 145)

    def falls():
        lt3 = lt - c2
        f = 0.1 + 0.9 * sstep(0.2, 1.5, lt3)
        focus = (500, 720)
        zoom = 1.0 + 0.04 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts293b", 1000, f, NP, 470, 1.15, banner=False)
        with cam(0.75):
            P16.dust_puff(c, 470 - 230 * 1.15, 990, t, 0.8, lt3, 1.3)
            P16.dust_puff(c, 470 - 110 * 1.15, 990, t, 1.1, lt3, 1.0)
        rr = 24 * sstep(0.3, 0.8, lt3) * (1 - sstep(2.2, 2.9, lt3))
        rp = pose_s(t, 0.0, level=0.0, hand=(110, -440), head=-4, wind=1.1)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 230, 1012, 0.7, 1, Q17.colt(rp, t, rear=rr), t)
        an.figures(c, fs, COLT, (0, 100, 1080, 1300), alpha=200)
        vig(an, c, 145)

    c3b = L[3][0] + 1.5

    def horns():
        lt4 = lt - c3
        focus = (560, 700)
        zoom = 1.0 + 0.05 * ease(lt4 / (c3b - c3 + 0.4))
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts293d", 1240, 1.0, NP, -120, 0.9, banner=False)
        blow = sstep(0.0, 0.5, lt4)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, x in enumerate((420, 760)):
                    trumpeter(cc, x, 1250 + 10 * k, 1.0 - 0.06 * k, 1, t, 0.4 + 0.5 * blow + 0.06 * math.sin(lt4 * 3 + k), k)
        an.figures(c, figs, MORN, (0, 0, 1080, 1500), alpha=150)
        vig(an, c, 150)

    def flee():
        lt5 = lt - c3b
        focus = (540, 720)
        zoom = 1.0 + 0.04 * ease(lt5 / (dur - c3b))
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts293c", 1000, 1.0, NP, 560, 0.9, banner=False)
        rr = 26 * sstep(0.0, 0.5, lt5) * (1 - sstep(2.0, 2.7, lt5))
        rp = pose_s(t, 0.0, level=0.0, hand=(112, -470), head=-6, wind=1.1)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                fleeing(cc, lt5, t, 400, 1040, 0.5, 210, 1, 5)
        an.figures(c, figs, MORN, (0, 200, 1080, 1300), alpha=150)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 170, 1030, 0.72, 1, Q17.colt(rp, t, rear=rr), t)
        an.figures(c, fs, COLT, (0, 100, 1080, 1300), alpha=200)
        with cam(1.0):
            for k in range(4):
                S.dust(c, 380 + k * 160 + 70 * lt5, 1000 - 20 * (k % 2), 80, t, (236, 206, 160), 90, k + 20)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, charge), (c1, pegs), (c2, falls), (c3, horns), (c3b, flee)], 0.4)


# ================================================================== S04 Kavus
def p29_s04(an, c, t):
    """Kavus before his fallen pavilion, Tus before him: 'Tus! Go to Rostam, quickly!' -- 'Tell him this Turk has robbed
    my warriors of their wits.' -- Kavus close: 'I have no one who can stand against him... no one in all of Iran!'
    (Tus runs off)"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(3)]
    c1 = L[2][0] - 0.3

    def two():
        focus = (540, 720)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts294", 1000, 1.0, len(PEGS), 560, 1.0)
        point = sstep(L[0][0], L[0][0] + 0.5, lt) * (1 - sstep(L[0][1] + 0.3, L[0][1] + 0.9, lt))
        PK = {"hand": (mix(40, 190, point), mix(-262, -380, point)), "hand_kind": "open" if point > 0.3 else "fist",
              "rhand": (-30, -262), "head": 2 + math.sin(t * 0.7) - 4 * point, "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.7}
        PT = {"hand": (60, -300), "rhand": (-20, -270), "head": 8 + math.sin(t * 0.6), "lean": 6, "wind": 0.5}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 270, 1330, 1.3, 1, PT, t, TUS)
                person(cc, 790, 1330, 1.36, -1, PK, t, "kavus")
        an.figures(c, figs, MORN, (0, 0, 1080, 1500), alpha=160)
        vig(an, c, 150)

    def close():
        lt2 = lt - c1
        go = sstep(L[2][1] - 0.2, L[2][1] + 0.6, lt)

        def setfn(an_, c_, t_, cam_, k_):
            tent_set(an_, c_, t_, cam_, k_, 1200, 1.0, len(PEGS), 300, 1.2)
        PK = {"hand": (mix(40, 120, sstep(L[2][0], L[2][0] + 0.6, lt)), mix(-262, -420, sstep(L[2][0], L[2][0] + 0.6, lt))),
              "hand_kind": "open", "rhand": (60, -300), "rhand_kind": "open", "head": 4 + math.sin(t * 0.7) + 4 * go,
              "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.7}
        Y.single(an, c, t, lt2, dur - c1, "ts294b", setfn, [(700, 1600, 1.85, -1, PK, "kavus", "")], MORN, 0.06, (620, 640))

    cuts(c, lt, [(0.0, two), (c1, close)], 0.4)


# ================================================================== S05 Rostam's tent
def p29_s05(an, c, t):
    """Tus runs to the green pavilion where Rostam sits on his throne, Rakhsh beside him: 'Tus ran to the green tent with
    the king's message.' -- Rostam close on his throne, scornful (verse: 'other kings gave me treasure and feasts. Kavus
    gives me only war.') -- he rises: 'Saddle Rakhsh!' -- Giv brings the saddle to Rakhsh, Tus holds the mace: 'Giv
    saddled Rakhsh, and Tus brought the hero's armour.' -- Rostam turns toward the uproar beyond the tents: 'All this
    noise... for one man?' -- 'No ordinary man could do this. This is the work of a demon.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(6)]
    c1 = L[1][0] - 2.2
    c2 = L[2][0] - 0.4
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3

    def arrive():
        focus = (540, 660)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (60, -280), "head": 2 + 6 * sstep(1.0, 2.0, lt)}
        T.rostam_tent(an, c, t, cam, "rt295", PR, 0.55, 870, focus, zoom, guards=False)
        u = clamp(lt / 2.4)
        tx = mix(-80, 190, ease(u))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, tx, 876, 0.66, 1, {"mode": "walk" if u < 1 else "stand", "phase": lt * 6.0, "stride": 26, "lean": 10 * (u < 1) + 12 * sstep(2.6, 3.2, lt),
                                              "hand": (90, -330), "hand_kind": "open", "rhand": (-40, -300), "head": 4 + 8 * sstep(2.6, 3.2, lt)}, t, TUS)
        an.figures(c, figs, MORN, (0, 100, 1080, 1100), alpha=150)
        vig(an, c, 145)

    def scorn():
        lt2 = lt - c1
        focus = (520, 700)
        zoom = 1.0 + 0.05 * ease(lt2 / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T.pav_close(an, c, t, cam, "pc295", "rostam", 0.55, 1180, 1.5, 620, 130, 0.8)
        PR = {"hand_kind": "oxmace", "hand": (120, -320), "mace": 12, "rhand": (mix(60, 120, sstep(1.0, 2.0, lt2)), mix(-280, -330, sstep(1.0, 2.0, lt2))),
              "rhand_kind": "open", "head": 2 - 6 * sstep(2.4, 3.6, lt2) + 1.5 * math.sin(t * 0.5)}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 470, 1560, 1.5, 1, PR, t, "rostam")
        an.figures(c, figs, MORN, (0, 0, 1080, 1700), alpha=160)
        vig(an, c, 150)

    def rise():
        lt3 = lt - c2
        u = sstep(0.0, 0.35, lt3)
        focus = (520, 700)
        zoom = 1.04
        cam = Cam(c, focus, zoom)
        T.pav_close(an, c, t, cam, "pc295", "rostam", 0.55, 1180, 1.5, 620, 130, 0.8)
        point = sstep(L[2][0], L[2][0] + 0.4, lt)

        def seated_(cc):
            with Cam(cc, focus, zoom)(1.0):
                Y.sit_low(cc, 470, 1560, 1.5, 1, {"hand_kind": "oxmace", "hand": (120, -320), "mace": 12, "rhand": (120, -330),
                                                  "rhand_kind": "open", "head": -4}, t, "rostam")

        def standing(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 420, 1560, 1.45, 1, {"hand_kind": "open", "hand": (mix(60, 200, point), mix(-300, -430, point)),
                                                "rhand_kind": "oxmace", "rprop": "oxmace", "rhand": (-30, -290), "mace": -6,
                                                "head": -3 + math.sin(t * 0.6), "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.7,
                                                "stance": (56, 46)}, t, "rostam")
        Y.xfade(c, u, lambda: an.figures(c, seated_, MORN, (0, 0, 1080, 1700), alpha=160),
                lambda: an.figures(c, standing, MORN, (0, 0, 1080, 1700), alpha=160))
        vig(an, c, 150)

    def saddle():
        lt4 = lt - c3
        focus = (540, 700)
        zoom = 1.0 + 0.05 * ease(lt4 / (c4 - c3 + 0.4))
        cam = Cam(c, focus, zoom)
        T.pav_close(an, c, t, cam, "pc295b", "rostam", 0.55, 1000, 1.2, 330, 40, 0.62)
        on = lt4 > 2.1
        gx = mix(1150, 760, ease(clamp(lt4 / 1.9)))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 200, 1006, 0.72, 1, {"hand_kind": "oxmace", "hand": (110, -330), "mace": 8, "rhand": (-30, -262),
                                                "head": 3 + math.sin(t * 0.5)}, t, TUS)
                if not on:
                    person(cc, gx, 1006, 0.72, -1, {"mode": "walk" if lt4 < 1.9 else "stand", "phase": lt4 * 4.4, "stride": 18,
                                                    "carry": "saddle", "head": 4}, t, GIV)
                else:
                    person(cc, 770, 1006, 0.72, -1, {"hand": (110, -360), "hand_kind": "open", "rhand": (60, -360), "rhand_kind": "open",
                                                     "head": 8, "lean": 6}, t, GIV)

        def fk(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 520, 1010, 0.86, -1, {"gait": "stand", "saddle": on, "neck": 6 + 6 * math.sin(t * 1.3),
                                                "head": 6 * math.sin(t * 1.7), "tail": 10 * math.sin(t * 1.5), "wind": 0.6}, t)
        an.figures(c, fk, RAKHSH, (0, 100, 1080, 1300), alpha=190)
        an.figures(c, figs, MORN, (0, 100, 1080, 1300), alpha=150)
        vig(an, c, 145)

    def noise():
        lt5 = lt - c4
        turn = sstep(0.0, 0.8, lt5)

        def setfn(an_, c_, t_, cam_, k_):
            T.pav_close(an_, c_, t_, cam_, k_, "rostam", 0.55, 1200, 1.3, 760, 980, 0.6)
            with cam_(0.4):
                for k in range(4):
                    S.dust(c_, 60 + k * 90 + 30 * math.sin(t_ * 0.6 + k), 1010 - 30 * k, 120 + 30 * k, t_, (230, 200, 160), 90, k + 30)
        PR = {"hand_kind": "open", "hand": (mix(40, 90, sstep(L[5][0], L[5][0] + 0.5, lt)), mix(-262, -330, sstep(L[5][0], L[5][0] + 0.5, lt))),
              "rhand_kind": "oxmace", "rprop": "oxmace", "rhand": (-30, -290), "mace": -6,
              "head": mix(2, -8, turn) + math.sin(t * 0.6), "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.7, "stance": (56, 46)}
        Y.single(an, c, t, lt5, dur - c4, "pc295c", setfn, [(560, 1570, 1.5, -1, PR, "rostam", "")], MORN, 0.07, (540, 640))

    cuts(c, lt, [(0.0, arrive), (c1, scorn), (c2, rise), (c3, saddle), (c4, noise)], 0.4)


# ================================================================== S06 the hero rides out
def p29_s06(an, c, t):
    """By Rakhsh, Rostam puts on his helmet and leaps into the saddle: 'He put on his tiger skin, tied his royal belt,
    and leapt onto Rakhsh.' -- he rides out of the camp to the right, his dragon banner carried behind him, Zavareh
    raising a hand at the left: 'He left his brother Zavareh with the army, and rode out under his dragon banner.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(2)]
    c1 = L[1][0] - 0.3

    def arm():
        focus = (540, 680)
        zoom = 1.0 + 0.06 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T.pav_close(an, c, t, cam, "pc296", "rostam", 0.6, 1300, 1.4, 820, 60, 0.75)
        up = sstep(0.4, 1.0, lt) * (1 - sstep(1.5, 2.1, lt))      # both hands up to the head: the helmet goes on
        look = "rostam" if lt > 1.25 else "rostam_bare"
        mount = sstep(3.1, 3.35, lt)
        walk = clamp((lt - 2.2) / 0.9)

        def standing(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 650, 1300, 0.95, 1, rakhsh(None, t, rider=None), t)
                person(cc, mix(300, 420, ease(walk)), 1300, 1.0, 1,
                       {"mode": "walk" if 0 < walk < 1 else "stand", "phase": lt * 4.0, "stride": 16,
                        "hand": (mix(40, 52, up), mix(-262, -540, up)), "hand_kind": "open",
                        "rhand": (mix(-30, 30, up), mix(-262, -540, up)), "rhand_kind": "open",
                        "head": -3 * up + math.sin(t * 0.6), "wind": 0.7, "stance": (56, 46)}, t, look)

        def mounted(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 650, 1300, 0.95, 1, rakhsh(pose_r(t, 0.0, head=-2), t, rear=16 * sstep(3.5, 3.9, lt) * (1 - sstep(4.3, 4.9, lt))), t)
        Y.xfade(c, mount, lambda: an.figures(c, standing, GOLDR, (0, 0, 1080, 1700), alpha=170),
                lambda: an.figures(c, mounted, GOLDR, (0, 0, 1080, 1700), alpha=170))
        vig(an, c, 150)

    def ride_out():
        lt2 = lt - c1
        u = clamp(lt2 / (dur - c1))
        focus = (540, 720)
        zoom = 1.0 + 0.04 * u
        cam = Cam(c, focus, zoom)
        tent_set(an, c, t, cam, "ts296", 1000, 0.0, 0, -200, 0.8, banner=False)
        x = mix(250, 880, u)
        rp = pose_r(t, 0.0, head=-1)

        def fz(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 110, 1004, 0.66, 1, {"hand": (mix(40, 120, sstep(0.6, 1.2, lt2)), mix(-262, -500, sstep(0.6, 1.2, lt2))),
                                                "hand_kind": "open", "rhand_kind": "spear", "rhand": (-10, -300), "head": 2}, t, "warrior_ir")
                tag("b:")
                horse(cc, x - 300, 1004, 0.6, 1, {"gait": "walk", "phase": lt2 * 1.0 + 0.4, "saddle": True, "rider": "warrior_ir",
                                                  "rider_pose": {"hand": (100, -440), "hand_kind": "fist", "head": 2}}, t)
                tag("")
        an.figures(c, fz, MORN, (0, 100, 1080, 1300), alpha=150, anchors=True)
        hb = A("b:hand")
        if hb:
            T.banner(c, hb[0], hb[1] + 120, 0.55, t, T.PAVS["rostam"][5], "dragon", T.GOLD, "lion", 0.0)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, x, 1010, 0.74, 1, rakhsh(rp, t, "walk", lt2 * 1.0), t)
        an.figures(c, fr, GOLDR, (0, 100, 1080, 1300), alpha=180)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, arm), (c1, ride_out)], 0.45)


# ================================================================== S07 face to face
def p29_s07(an, c, t):
    """Sohrab on his colt, seen through Rostam's eyes, Sam's pale shadow rising behind him: 'When Rostam saw Sohrab's
    mighty arms and chest... he looked like Sam, Rostam's own grandfather.' -- Rostam close: 'Come, let us go aside, away
    from the armies.' -- Sohrab rubs his palms together, then the two ride out to the middle of the field: 'Sohrab rubbed
    his palms together, and rode out to meet him.' -- Sohrab close, mocking: 'Old man, you will not stand even one blow
    of my fist.' -- 'You are tall... but the years have bent your shoulders.' -- Rostam close: 'Young man, I am old, but I
    have seen many battles... and no one has ever beaten me.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c2b = L[2][0] + 1.9
    c3 = L[3][0] - 0.3
    c4 = L[5][0] - 0.3

    def likeness():
        vis = sstep(L[0][0] + 2.4, L[0][0] + 4.2, lt)
        rp = pose_s(t, 0.0, head=-2, level=0.0)
        close29(an, c, t, lt, c1 + 0.4, "c297", "sohrab", rp, x=650, s=1.15, y=1450, zk=0.07,
                before=lambda c_, cam_: sam_vision(c_, cam_, vis, t, 760, 1260, 1.75))

    def aside():
        lt2 = lt - c1
        g = sstep(L[1][0] + 0.2, L[1][0] + 0.8, lt) * (1 - sstep(L[1][1], L[1][1] + 0.6, lt))
        rp = pose_r(t, jaw(an, "ROSTAM", t, 7), head=-1, rhand=(mix(60, 150, g), mix(-290, -360, g)), rhand_kind="open" if g > 0.3 else "fist")
        close29(an, c, t, lt2, c2 - c1 + 0.4, "c297b", "rostam", rp, zk=0.06)

    def rub():
        lt3 = lt - c2
        close29(an, c, t, lt3, c2b - c2 + 0.4, "c297c", "sohrab", palms(t, sstep(0.1, 0.5, lt3)), zk=0.06)

    def meet():
        lt4 = lt - c2b
        u = ease(clamp(lt4 / (c3 - c2b + 0.4)))
        R = (mix(-140, 230, u), 1000, 0.78, 1, rakhsh(pose_r(t, 0.0), t, "walk" if u < 0.98 else "stand", lt4 * 1.1))
        So = (mix(1220, 850, u), 1000, 0.74, -1, Q17.colt(pose_s(t, 0.0), t, "walk" if u < 0.98 else "stand", lt4 * 1.1 + 0.3))
        duel(an, c, t, (540, 700), 1.0 + 0.03 * u, lambda cam: field29(an, c, t, cam, "f297", 880), R, So)
        vig(an, c, 145)

    def mock():
        lt5 = lt - c3
        fist = sstep(L[3][0] + 1.4, L[3][0] + 1.9, lt) * (1 - sstep(L[3][1] + 0.1, L[3][1] + 0.6, lt))
        rp = pose_s(t, jaw(an, "SOHRAB", t, 9), head=-2 + 2 * sstep(L[4][0], L[4][0] + 1.0, lt),
                    rhand=(mix(-20, 80, fist), mix(-280, -400, fist)), rhand_kind="fist")
        close29(an, c, t, lt5, c4 - c3 + 0.4, "c297d", "sohrab", rp, zk=0.07)

    def answer():
        lt6 = lt - c4
        rp = pose_r(t, jaw(an, "ROSTAM", t, 7), head=-1, mace=mix(10, 2, sstep(L[5][0] + 2.0, L[5][0] + 3.0, lt)),
                    hand=(110, mix(-330, -380, sstep(L[5][0] + 2.0, L[5][0] + 3.0, lt))))
        close29(an, c, t, lt6, dur - c4, "c297e", "rostam", rp, zk=0.06)

    cuts(c, lt, [(0.0, likeness), (c1, aside), (c2, rub), (c2b, meet), (c3, mock), (c4, answer)], 0.4)


# ================================================================== S08 + END the lie
def p29_s08(an, c, t):
    """Sohrab close, gentler, his lance lowered: 'Old warrior... my heart tells me something strange.' -- the two face to
    face: 'Tell me the truth. Are you Rostam... son of Zal, of the line of Nariman?' -- Rostam close: 'No. I am not
    Rostam... nor of the line of Sam and Nariman.' -- he turns his head away: 'Rostam is a great hero. I am nobody... no
    throne, no crown.' -- Sohrab close, low under the verse card; the light dims around him and his head sinks ('Sohrab's
    hope turned to despair... and the bright day grew dark before his eyes.'). END: the shot goes on, darker."""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 2.2

    def soft():
        rp = pose_s(t, jaw(an, "SOHRAB", t, 8), head=4, level=0.0, hand=(96, -320), lance=-10)
        close29(an, c, t, lt, c1 + 0.4, "c298", "sohrab", rp, zk=0.06)

    def ask():
        lt2 = lt - c1
        lean = sstep(L[1][0] + 1.0, L[1][0] + 2.4, lt)
        R = (250, 1000, 0.8, 1, rakhsh(pose_r(t, 0.0, head=2), t))
        So = (830, 1000, 0.76, -1, Q17.colt(pose_s(t, jaw(an, "SOHRAB", t, 8), head=2 - 2 * lean, lean=4 * lean, lance=-6), t))
        duel(an, c, t, (540, 640), 1.04 + 0.08 * ease(lt2 / (c2 - c1 + 0.4)), lambda cam: field29(an, c, t, cam, "f298", 880), R, So)
        vig(an, c, 150)

    def lie():
        lt3 = lt - c2
        away = sstep(L[3][0] - 0.2, L[3][0] + 0.8, lt)
        rp = pose_r(t, jaw(an, "ROSTAM", t, 7), head=-2 + 9 * away, lean=-1)
        close29(an, c, t, lt3, c3 - c2 + 0.4, "c298b", "rostam", rp, x=360, s=1.28, y=1470, zk=0.08)

    def dark():
        lt4 = lt - c3
        sink = sstep(2.6, 5.0, lt4)
        dim = sstep(3.4, 7.0, lt4)
        rp = pose_s(t, 0.0, head=6 + 12 * sink, level=0.0, lean=3 * sink, hand=(96, -310), lance=-14 * sink, wind=0.6)
        close29(an, c, t, lt4, dur - c3, "c298c", "sohrab", rp, x=700, s=1.25, y=1690, zk=0.05, focus=(620, 820),
                mood=mix(MID, 0.55, dim), after=lambda c_, cam_: shade(c_, 0.8 * dim, 700, 760))

    cuts(c, lt, [(0.0, soft), (c1, ask), (c2, lie), (c3, dark)], 0.4)


P29 = {"S01": p29_s01, "TITLE": p29_s01, "S02": p29_s02, "S03": p29_s03, "S04": p29_s04, "S05": p29_s05, "S06": p29_s06,
       "S07": p29_s07, "S08": p29_s08, "END": p29_s08}
SHIFT29 = {}

register(P29, SHIFT29)
