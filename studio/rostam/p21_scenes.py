"""Part 21 (A Letter to the King; row 11 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p19_scenes (and through it parts 15-18) and registers part 21's shots; p22_scenes.py
imports it and registers part 22's.
New here, to reuse: looks GUDARZ (old, cone helmet, long beard, cape), GIV (cone helmet, short beard, cape), TUS (domed
helmet, short beard); kaviani() (the Kaviani banner on its pole), kavus_hall() (King Kavus's throne hall by day: warm
walls, three tall arches on the morning sky over the domes of the capital, pillars, lamps, the banner; mood=1 darkens it
red, for his anger), kavus_close() (Kavus on his throne, close; wall(cam) draws on the wall behind him), hall_people()
(people standing in the hall, close), council() (the hall wide: Kavus on his throne at the right, extra(cc) at the left),
hand_scroll() / rolled() (a letter held open between two hands / rolled up in one hand), letter_story() (Gazhdaham's
letter told on the curtain), kavus_room() (a scribe writing by the candle, Kavus dictating), capital() (the walled
capital of Iran on the plain at sunrise, its gate), ride_night() (a gallop to the RIGHT while the day turns to night),
zabol_far() (Zabol on its hill at sunset, the road below), zabol_gate() (the great gate of Zabol at sunset, torches).
Line timings come from p21/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, spath, ppath, paint, fillp, taper, W, H
from puppets import person, horse, LOOKS
import sets as S
import p15_scenes as M
import p17_scenes as Q
import p19_scenes as N
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, torch, Scroller
from p05_scenes import register, shadow_layer, standing_candle, MOON
from p07_scenes import LN, seated, cypress
from p09_scenes import flick, rostam_shadow, WARM
from p11_scenes import sit_throne, curtain, army_band
from p13_scenes import cuts

GUDARZ = dict(LOOKS["warrior_ir"], beard="long", cape=True, b=1.0)    # old Gudarz, Giv's father
GIV = dict(LOOKS["warrior_ir"], cape=True, b=1.06)                    # Giv, son of Gudarz
TUS = dict(LOOKS["warrior_ir"], head="helmet", b=1.08)                # Tus, the commander
HALL = (255, 204, 140)        # daylight rim in Kavus's hall
RAGE = (255, 112, 74)         # the hall red with the king's anger
DUSK = (255, 164, 108)        # sunset rim at Zabol
PARCH = (250, 232, 190)


# ------------------------------------------------------------------ props
def kaviani(c, x, y, s, t):
    """The Kaviani banner on its pole (plain silhouette): a square of leather with a gold four-pointed star, ribbons."""
    pt = paint(C(*INK))
    c.drawRect(skia.Rect.MakeLTRB(x - 5 * s, y - 900 * s, x + 5 * s, y), pt)
    c.drawPath(spath([(x, y - 966 * s, 0), (x + 13 * s, y - 924 * s), (x, y - 896 * s, 0), (x - 13 * s, y - 924 * s)]), pt)
    sw = 6 * math.sin(t * 1.3)
    bx, by, w, h = x + 5 * s, y - 880 * s, 230 * s, 250 * s
    c.drawPath(spath([(bx, by, 0), (bx + w, by + sw * 0.3, 0), (bx + w + sw, by + h, 0), (bx, by + h, 0)]), pt)
    cx, cy = bx + w / 2 + sw * 0.4, by + h / 2
    star = []
    for k in range(8):
        ang = k * math.tau / 8 - math.pi / 2
        r = (86 if k % 2 == 0 else 26) * s
        star.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    c.drawPath(ppath(star), paint(C(236, 196, 120, 235)))
    c.drawCircle(cx, cy, 13 * s, paint(C(196, 60, 46, 235)))
    for k in range(4):
        x0 = bx + (k + 0.5) * w / 4 + sw * 0.6
        pts = [(x0 + 12 * math.sin(t * 2.1 + k + u * 3) * u, by + h + u * 170 * s) for u in (i / 6 for i in range(7))]
        taper(c, pts, 6 * s, 2 * s)


def hand_scroll(c, h1, h2, a=1.0, s=1.0, warm=0.0):
    """A letter held open between two hand anchors (drawn after the figures, in colour)."""
    p1, p2 = A(h1), A(h2)
    if not p1 or not p2 or a <= 0.01:
        return
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    w = max(70 * s, math.hypot(p2[0] - p1[0], p2[1] - p1[1]) + 30 * s)
    h = 96 * s
    ang = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
    if abs(ang) > 90:
        ang -= 180 if ang > 0 else -180
    c.save()
    c.translate(cx, cy - 20 * s)
    c.rotate(ang)
    S.glow(c, 0, 0, 200 * s, (255, 210, 150), 70 * a)
    c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), paint(C(*mixc(PARCH, (255, 206, 170), warm), 255 * a)))
    for sx in (-1, 1):
        c.drawRoundRect(skia.Rect.MakeLTRB(sx * w / 2 - 8 * s, -h / 2 - 8 * s, sx * w / 2 + 8 * s, h / 2 + 8 * s), 7 * s, 7 * s,
                        paint(C(150, 100, 60, 255 * a)))
    for k in range(4):
        yy = -h / 2 + h * (k + 1) / 5.2
        c.drawRect(skia.Rect.MakeLTRB(-w * 0.38 + (k % 2) * w * 0.1, yy, w * 0.38, yy + 2.4 * s), paint(C(90, 50, 30, 150 * a)))
    c.restore()


def rolled(c, p, s=1.0, ang=-30.0, a=1.0):
    """A rolled-up letter in a hand (anchor point p), drawn in colour over the silhouettes."""
    if not p or a <= 0.01:
        return
    c.save()
    c.translate(p[0], p[1])
    c.rotate(ang)
    S.glow(c, 0, 0, 90 * s, (255, 210, 150), 60 * a)
    c.drawRoundRect(skia.Rect.MakeLTRB(-40 * s, -9 * s, 40 * s, 9 * s), 8 * s, 8 * s, paint(C(*PARCH, 255 * a)))
    c.drawRect(skia.Rect.MakeLTRB(-4 * s, -10 * s, 4 * s, 10 * s), paint(C(176, 52, 40, 255 * a)))
    c.restore()


# ------------------------------------------------------------------ sets
def kavus_hall(an, c, t, cam, key, gy=900, mood=0.0, banner=True, bx=1010):
    """King Kavus's throne hall by day: warm sunlit walls, three tall pointed arches on the morning sky over the domes
    of the capital, heavy pillars, a frieze with hanging lamps, the Kaviani banner. mood 1 = dark and red (anger)."""
    top = mixc((66, 38, 24), (26, 6, 6), mood)
    mid = mixc((206, 146, 84), (112, 30, 20), mood)
    low = mixc((112, 66, 40), (44, 10, 8), mood)
    with cam(0.6):
        S.lin(c, 0, H, [(0, top), (0.32, mid), (0.5, mixc(mid, low, 0.5)), (0.7, low), (1, (8, 4, 4))])
        img, _ = get(an, "kh_city", lambda: S.city(700, 320, 300, 221, (52, 40, 64), False, None))
        for k, x in enumerate((160, 540, 920)):
            arch = S.arch_path(x, 830, 230, 540)
            c.save()
            c.clipPath(arch, skia.ClipOp.kIntersect, True)
            S.lin(c, 290, 830, [(0, mixc((86, 128, 186), (60, 14, 20), mood)), (0.65, mixc((214, 196, 186), (170, 50, 36), mood)),
                                (1, mixc((252, 222, 170), (210, 80, 50), mood))], (x - 130, 280, x + 130, 840))
            c.drawImage(img, x - 350, 530)
            c.restore()
            edge = skia.Paint(AntiAlias=True, Color=C(*INK))
            edge.setStyle(skia.Paint.kStroke_Style)
            edge.setStrokeWidth(18)
            c.drawPath(arch, edge)
            if mood < 0.99:
                p = skia.Paint(AntiAlias=True)
                p.setShader(skia.GradientShader.MakeLinear([skia.Point(x, 620), skia.Point(x + 140, 1060)],
                                                           [C(255, 230, 180, 46 * (1 - mood)), C(255, 230, 180, 0)]))
                c.drawPath(ppath([(x - 115, 830), (x + 115, 830), (x + 270, 1120), (x + 10, 1120)]), p)
        pt = paint(C(*INK))
        for x in (-20, 350, 730, 1100):
            c.drawRect(skia.Rect.MakeLTRB(x - 40, 170, x + 40, 920), pt)
            c.drawRect(skia.Rect.MakeLTRB(x - 54, 150, x + 54, 180), pt)
            c.drawRect(skia.Rect.MakeLTRB(x - 54, 880, x + 54, 920), pt)
        c.drawRect(skia.Rect.MakeLTRB(-120, -200, 1200, 156), pt)
        for i in range(17):
            c.drawPath(spath([(i * 72 - 30, 156, 0), (i * 72 + 6, 196), (i * 72 + 42, 156, 0)]), pt)
        for k, x in enumerate((160, 540, 920)):
            S.hanging_lamp(c, x, 330, 0.9, t, 150, k * 1.3)
        if banner:
            kaviani(c, bx, 920, 0.8, t)
    with cam(1.0):
        ground(c, gy, mixc((96, 58, 34), (40, 10, 8), mood), (10, 5, 4))
        if mood > 0.01:
            S.glow(c, 600, gy - 320, 900, (255, 90, 50), 80 * mood * flick(t, 2.0))


def kavus_close(an, c, t, lt, dur, key, P, zk=0.06, zoom0=0.0, mood=0.0, wall=None, held=0.0, x=760, focus=(640, 640)):
    """Kavus on his throne, close, facing left. wall(cam) draws on the wall behind him (e.g. a cast shadow); held > 0
    shows the open letter in his hands."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    kavus_hall(an, c, t, cam, key, 1330, mood)
    if wall:
        wall(cam)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("k:")
            sit_throne(cc, x, 1330, 1.75, -1, P, t, "kavus")
            tag("")
    an.figures(c, figs, mixc(HALL, RAGE, mood), (0, 100, 1080, 1500), alpha=170, anchors=held > 0)
    if held > 0:
        hand_scroll(c, "k:hand", "k:rhand", held, 1.75 * zoom)
    vig(an, c, 170)
    return cam


def hall_people(an, c, t, lt, dur, key, people, zk=0.06, zoom0=0.0, focus=(440, 660), mood=0.0, gy=1330, anchors=False,
                after=None):
    """People standing in Kavus's hall, close: people = [(x, s, face, P, look, tagname), ...]; after(c) draws over them."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    kavus_hall(an, c, t, cam, key, gy, mood, banner=False)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            for (x, s, face, P, look, nm) in people:
                tag(nm)
                person(cc, x, gy, s, face, P, t, look)
            tag("")
    an.figures(c, figs, mixc(HALL, RAGE, mood), (0, 100, 1080, 1500), alpha=170, anchors=anchors)
    if after:
        after(c)
    vig(an, c, 165)


def council(an, c, t, key, PK, extra, zoom, focus=(560, 700), mood=0.0, throne_x=830, anchors=False, gy=900):
    """The hall, wide: Kavus on his throne at the right, extra(cc) for the others."""
    cam = Cam(c, focus, zoom)
    kavus_hall(an, c, t, cam, key, gy, mood)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("k:")
            sit_throne(cc, throne_x, gy, 1.0, -1, PK, t, "kavus")
            tag("")
            extra(cc)
    an.figures(c, figs, mixc(HALL, RAGE, mood), (0, 150, 1080, 1150), alpha=165, anchors=anchors)
    return cam


def kavus_room(an, c, t, PW, PK, zoom, focus=(560, 700), kx=800):
    """A scribe writing by the candle against the lit curtain (on his dais at the left), Kavus standing and dictating
    at the right (N.letter_room with the king)."""
    cam = Cam(c, focus, zoom)
    curtain(c, t)
    with cam(1.0):
        ground(c, 1100, (70, 30, 20), (12, 5, 4))

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            fillp(cc, ppath([(20, 860), (520, 860), (532, 876), (532, 1200), (20, 1200)]))
            seated(cc, 210, 860, 1.25, 1, PW, t, "poet")
            fillp(cc, ppath([(372, 860), (384, 860), (430, 774), (418, 772)]))
            fillp(cc, ppath([(448, 860), (436, 860), (392, 774), (404, 772)]))
            fillp(cc, ppath([(360, 770), (450, 784), (456, 774), (366, 760)]))
            person(cc, kx, 1100, 1.35, -1, PK, t, "kavus")
    an.figures(c, figs, WARM, (0, 200, 1080, 1300), alpha=170)
    with cam(1.0):
        pg = paint(C(250, 228, 180))
        c.drawPath(ppath([(364, 756), (408, 764), (408, 778), (362, 770)]), pg)
        c.drawPath(ppath([(408, 764), (454, 770), (452, 784), (408, 778)]), pg)
        standing_candle(c, 600, 1100, t, 0.9, 2.0)
    vig(an, c, 170)


def capital(an, c, t, cam, key, gy=900, gate_x=430, cx=-200, warm=0.0):
    """The walled capital of Iran on the plain at sunrise: rose and gold sky, the sun beside the domes, the great wall
    with its gate (gate_x inside the city image), a road out of it."""
    S.lin(c, 0, gy, [(0, mixc((44, 54, 110), (60, 60, 120), warm)), (0.45, mixc((176, 132, 160), (200, 150, 150), warm)),
                     (0.8, (250, 186, 140)), (1, (255, 216, 164))])
    with cam(0.15):
        S.sun(c, 900, gy - 150, 62, (255, 246, 214), (255, 190, 130), 540, 150)
        get(an, key + "cl", lambda: S.Clouds([(gy - 520, 12), (gy - 430, 9), (gy - 360, 14)], 224, 300, 640)).draw(c, t, (170, 110, 140), 150)
    rg = get(an, key + "rg", lambda: S.make_ridge(-600, 1700, gy - 110, 40, 225, 8, 4, 0.3))
    with cam(0.35):
        S.ridge(c, rg, (150, 112, 134))
    img, lights = get(an, key + "city", lambda: S.city(1300, 640, 600, 222, (34, 22, 36), True, gate_x))
    with cam(0.7):
        c.drawImage(img, cx, gy - 610)
        for k, (x, y) in enumerate(lights):
            if k % 3 == 0:
                c.drawRect(skia.Rect.MakeXYWH(cx + x - 4, gy - 610 + y - 8, 8, 13), paint(C(255, 200, 120, 160)))
        S.glow(c, cx + gate_x, gy - 50, 120, (255, 180, 100), 90)
    with cam(1.0):
        ground(c, gy, (150, 108, 84), (40, 26, 22))
        gx = cx + gate_x
        road = spath([(gx - 30, gy + 2, 0), (gx + 30, gy + 2, 0), (gx + 150, gy + 40), (gx + 520, gy + 110), (gx + 900, gy + 150, 0),
                      (gx + 900, gy + 190, 0), (gx + 480, gy + 150), (gx + 100, gy + 70), (gx - 40, gy + 30)])
        c.drawPath(road, paint(C(214, 166, 124, 70)))


def ride_night(an, c, t, lt, dur, key, speed=640):
    """A gallop to the RIGHT while the day turns to night: the sun sets, the stars come out, the moon rises."""
    u = clamp(lt / max(dur, 0.1))
    day, dusk, night = [(70, 110, 170), (180, 170, 180), (246, 210, 150)], [(40, 24, 70), (170, 70, 90), (250, 150, 96)], \
        [(8, 10, 30), (22, 28, 66), (54, 52, 96)]
    a, b = (day, dusk) if u < 0.5 else (dusk, night)
    k = ease(u / 0.5) if u < 0.5 else ease((u - 0.5) / 0.5)
    cols = [mixc(p, q, k) for p, q in zip(a, b)]
    S.lin(c, 0, 900, [(0, cols[0]), (0.55, cols[1]), (1, cols[2])])
    get(an, key + "st", lambda: S.Stars(140, 700, 226)).draw(c, t, sstep(0.55, 0.85, u), 700)
    if u < 0.7:
        S.sun(c, 860, mix(560, 900, ease(u / 0.7)), 60, (255, 246, 214), mixc((255, 214, 150), (255, 120, 70), u), 520, 150 * (1 - u))
    if u > 0.55:
        c.saveLayerAlpha(None, int(255 * sstep(0.55, 0.8, u)))
        S.moon(c, 230, mix(700, 360, sstep(0.55, 1.0, u)), 44)
        c.restore()
    gcols = [mixc((150, 140, 170), (40, 40, 70), u), mixc((96, 82, 100), (24, 24, 44), u), mixc((52, 40, 40), (12, 12, 22), u)]
    c.save()
    c.translate(0, 70)
    get(an, key, lambda: Scroller(227)).draw(c, lt, speed, gcols)
    c.restore()


def zabol_far(an, c, t, cam, key, gy=900):
    """Zabol on its hill at sunset: the low sun at the left, far ridges, the walled city on the right, the road below."""
    S.lin(c, 0, gy, [(0, (40, 22, 62)), (0.4, (150, 62, 84)), (0.75, (246, 140, 92)), (1, (255, 198, 132))])
    with cam(0.15):
        S.sun(c, 210, gy - 90, 84, (255, 232, 180), (255, 140, 84), 600, 160)
        get(an, key + "cl", lambda: S.Clouds([(gy - 540, 12), (gy - 460, 9), (gy - 380, 14)], 228, 300, 640)).draw(c, t, (120, 50, 80), 160)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 120, 50, 229, 8, 4, 0.4), S.make_ridge(-600, 1700, gy - 60, 22, 230)))
    with cam(0.3):
        S.ridge(c, rg[0], (130, 66, 90))
    with cam(0.45):
        S.ridge(c, rg[1], (96, 44, 64))
    img, lights = get(an, key + "city", lambda: S.city(900, 560, 520, 231, (34, 12, 24), True, 300))
    with cam(0.7):
        c.drawPath(spath([(300, gy + 300, 0), (420, gy - 40), (640, gy - 150), (900, gy - 176), (1300, gy - 180), (1300, gy + 300, 0)]),
                   paint(C(46, 16, 28)))
        c.save()
        c.translate(560, gy - 172 - 520)
        c.scale(0.86, 0.86)
        c.drawImage(img, 0, 0)
        c.restore()
        for k, (x, y) in enumerate(lights):
            if k % 2 == 0:
                c.drawRect(skia.Rect.MakeXYWH(560 + 0.86 * x - 3, gy - 692 + 0.86 * y - 6, 6, 11), paint(C(255, 196, 110, 190)))
    with cam(1.0):
        ground(c, gy, (120, 60, 48), (30, 12, 14))
        c.drawPath(spath([(-300, gy + 40), (200, gy + 10), (520, gy - 10), (560, gy + 4), (220, gy + 40), (-300, gy + 80)]),
                   paint(C(200, 130, 96, 110)))


def zabol_gate(an, c, t, cam, key, gy=1330, gx=600, top=420, open_=1.0):
    """The great gate of Zabol at sunset, close: the sunset sky over the merlons, the warm-lit wall, the dark gate arch
    with firelight inside, a torch on each side."""
    S.lin(c, 0, top + 200, [(0, (40, 22, 60)), (0.5, (170, 74, 90)), (1, (250, 150, 96))])
    with cam(0.2):
        S.sun(c, 150, top - 40, 70, (255, 232, 180), (255, 140, 84), 520, 150)
    with cam(0.55):
        S.lin(c, top, gy + 80, [(0, (176, 96, 70)), (0.5, (130, 66, 50)), (1, (40, 18, 16))], (-300, top, 1400, gy + 80))
        pt = paint(C(*INK))
        for k in range(-2, 16):
            c.drawRect(skia.Rect.MakeLTRB(k * 96 - 40, top - 70, k * 96 + 18, top + 4), paint(C(150, 78, 58)))
        c.drawRect(skia.Rect.MakeLTRB(-300, top - 4, 1400, top + 14), paint(C(96, 48, 38)))
        arch = S.arch_path(gx, gy + 20, 330, 640)
        c.drawPath(arch, paint(C(22, 10, 10)))
        S.glow(c, gx, gy - 160, 260, (255, 160, 80), 80 * open_ * flick(t))
        edge = skia.Paint(AntiAlias=True, Color=C(70, 34, 26))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(22)
        c.drawPath(arch, edge)
        for k, x in enumerate((gx - 300, gx + 300)):
            torch(c, x, gy - 470, t, 1.2, k + 3)
    with cam(1.0):
        ground(c, gy, (110, 60, 44), (20, 10, 10))


def letter_story(an, t, lt, L):
    """Gazhdaham's letter as Kavus reads it, told on the curtain: the army; Hojir on his knees, bound, before Sohrab;
    the young hero taller than a cypress; Sohrab riding with the great shadow of Sam behind him."""
    army = sstep(L[1][0] - 0.3, L[1][0] + 0.5, lt) * (1 - sstep(L[2][0] - 0.4, L[2][0] + 0.2, lt))
    hoj = sstep(L[2][0] - 0.3, L[2][0] + 0.4, lt) * (1 - sstep(L[3][0] - 0.4, L[3][0] + 0.2, lt))
    hero = sstep(L[3][0] - 0.3, L[3][0] + 0.4, lt) * (1 - sstep(L[4][0] - 0.4, L[4][0] + 0.2, lt))
    ride = sstep(L[4][0] - 0.3, L[4][0] + 0.4, lt)
    sam = sstep(L[4][0] + 1.0, L[4][0] + 2.4, lt)

    def draw(c):
        if army > 0.01:
            band = get(an, "p21band", lambda: army_band(False, 52, 1500, 300))
            c.saveLayerAlpha(None, int(255 * army))
            c.save()
            c.translate(-120 + 30 * lt, 600)
            c.scale(0.64, 0.64)
            c.drawImage(band, 0, 0)
            c.restore()
            c.restore()
        if hoj > 0.01:
            c.saveLayerAlpha(None, int(255 * hoj))
            bow = sstep(L[2][0], L[2][0] + 1.2, lt)
            person(c, 360, 860, 0.84, 1, {"mode": "kneel", "hand": (20, -300), "rhand": (-40, -300), "head": 8 + 10 * bow,
                                          "lean": 6 + 10 * bow}, t, "warrior_ir")
            person(c, 680, 860, 0.9, -1, {"hand_kind": "spear", "hand": (100, -330), "rhand": (-20, -262), "head": 6,
                                          "wind": 0.9, "stance": (52, 44)}, t, "sohrab")
            c.restore()
        if hero > 0.01:
            c.saveLayerAlpha(None, int(255 * hero))
            cypress(c, 700, 820, 390, t, 1.0)
            person(c, 430, 820, 0.84, 1, {"hand_kind": "spear", "hand": (100, -330), "rhand": (-20, -262), "head": -3,
                                          "wind": 0.9, "stance": (52, 44)}, t, "sohrab")
            c.restore()
        if ride > 0.01:
            ph = t * 1.7
            c.saveLayerAlpha(None, int(255 * ride))
            if sam > 0.01:
                c.saveLayerAlpha(None, int(255 * 0.55 * sam))
                horse(c, 450 + 10 * sam, 900, 0.8, 1, {"gait": "gallop", "phase": ph + 0.25, "saddle": True, "rider": N.SAM,
                                                      "rider_pose": {"hand_kind": "mace", "hand": (120, -400), "mace": 30,
                                                                     "head": -2, "wind": 1.0}}, t)
                c.restore()
            horse(c, 560, 862, 0.64, 1, {"gait": "gallop", "phase": ph, "saddle": True, "rider": "sohrab", "rider_scale": 0.92,
                                         "rider_pose": {"hand_kind": "spear", "hand": (110, -360), "rhand": (30, -300),
                                                        "lean": 8, "wind": 1.2}}, t)
            c.restore()
    return draw


def wall_shadow(c, cam, a, t, up=0.0, x=300, y=1010, s=1.1):
    """Rostam's shadow rising on the wall of the hall (his helmet and plume, the ox-head mace)."""
    if a <= 0.01:
        return
    with cam(0.6):
        rostam_shadow(c, x, y, s, a, t, 1, (52, 24, 14), up)


# ================================================================== S01 + TITLE (hook)
def p21_s01(an, c, t):
    """Hook + title: in his hall, King Kavus, shaken: 'Tell me... who can stand against this boy?' -- old Gudarz: 'Only
    one man in the world, my king.' -- 'Rostam.' (Rostam's shadow rises on the wall behind the king)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN("p21", "S01", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3

    def ask():
        up = sstep(L[0][0], L[0][0] + 0.6, lt)
        P = {"hand": (mix(110, 170, up), mix(-300, -360, up)), "hand_kind": "open", "rhand": (60, -280),
             "head": 2 - 5 * up + math.sin(t * 0.7), "jaw": jaw(an, "KAVUS", t, 8), "lean": 3 * up}
        kavus_close(an, c, t, lt, c1 + 0.4, "kh211", P, 0.05)

    def answer():
        step = sstep(L[1][0] - 0.2, L[1][0] + 0.6, lt)
        PG = {"hand": (mix(40, 140, step), mix(-262, -380, step)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 4 - 3 * step + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 3 * step, "wind": 0.5}
        PV = {"hand": (40, -262), "rhand": (-20, -262), "head": 6 + math.sin(t * 0.8), "seed": 2.0, "wind": 0.5}
        hall_people(an, c, t, lt - c1, c2 - c1 + 0.4, "kh211b",
                    [(110, 1.32, 1, PV, GIV, ""), (430, 1.45, 1, PG, GUDARZ, "")], 0.05)

    def name():
        lt3 = lt - c2
        rise = sstep(L[2][1] + 0.3, L[2][1] + 3.0, lt)
        P = {"hand": (mix(100, 150, rise), mix(-290, -330, rise)), "hand_kind": "open", "rhand": (60, -280),
             "head": 6 - 4 * rise + math.sin(t * 0.6), "jaw": jaw(an, "KAVUS", t, 7), "lean": 5 - 3 * rise}
        kavus_close(an, c, t, lt3, dur - c2, "kh211c", P, 0.1, 0.04,
                    wall=lambda cam: wall_shadow(c, cam, 0.75 * rise, t, sstep(L[2][1] + 1.5, L[2][1] + 3.5, lt)))

    cuts(c, lt, [(0.0, ask), (c1, answer), (c2, name)], 0.35)


# ================================================================== S02 the messenger
def p21_s02(an, c, t):
    """'Day and night, Gazhdaham's rider galloped across Iran. At dawn, he reached the palace of King Kavus.' (the
    rider in his dust on the plain, the capital at sunrise) -- in the hall, on his knees, the letter held up: 'My king! A
    letter from the White Fortress!'"""
    lt, dur = loc(an, "S02", t)
    L = [LN("p21", "S02", k) for k in range(3)]
    cut = L[2][0] - 0.4

    def plain():
        focus = (540, 720)
        zoom = 1.0 + 0.06 * ease(lt / (cut + 0.4))
        cam = Cam(c, focus, zoom)
        capital(an, c, t, cam, "cp212", 900, 430, -200)
        u = clamp(lt / (cut + 0.4))
        x = mix(1220, 520, u)
        y = 920 + 10 * u
        s = mix(0.42, 0.3, u)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, x, y, s, -1, "guard", t, {"hand": (120, -360), "rhand": (40, -330), "lean": 12, "wind": 1.3},
                        "gallop", t * 2.3)
        an.figures(c, figs, (255, 196, 140), (0, 300, 1080, 1100))
        with cam(1.0):
            Q.trail(c, x, y, lt, t, 0.9, 1, 5)
        vig(an, c, 140)

    def hall():
        lt2 = lt - cut
        zoom = 1.0 + 0.05 * ease(lt2 / (dur - cut))
        up = sstep(L[2][0], L[2][0] + 0.5, lt)
        PK = {"hand": (110, -300), "rhand": (60, -280), "head": 6 + 4 * up, "lean": 4 * up}
        PM = {"mode": "kneel", "hand": (mix(90, 150, up), mix(-300, -430, up)), "hand_kind": "fist", "rhand": (-20, -280),
              "head": -4 * up + 6 * (1 - up), "jaw": jaw(an, "MESSENGER", t, 9), "lean": 4}

        def extra(cc):
            tag("m:")
            person(cc, 380, 900, 0.95, 1, PM, t, "guard")
            tag("")
        cam = council(an, c, t, "kh212", PK, extra, zoom, (600, 700), anchors=True)
        rolled(c, A("m:hand"), 0.95 * zoom, -50, 1.0)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, plain), (cut, hall)], 0.45)


# ================================================================== S03 the letter
def p21_s03(an, c, t):
    """'The king opened the letter... and his face went pale.' (close: Kavus unrolls it, sinks back) -- he reads, and
    the letter is told on the curtain: the army; Hojir on his knees; the hero taller than a cypress; Sohrab riding with
    the great shadow of Sam behind him."""
    lt, dur = loc(an, "S03", t)
    L = [LN("p21", "S03", k) for k in range(5)]
    cut = L[1][0] - 0.4

    def read():
        pale = sstep(L[0][0] + 1.6, L[0][0] + 3.2, lt)
        P = {"hand": (130, -330), "hand_kind": "fist", "rhand": (36, -326), "head": 10 - 4 * pale + math.sin(t * 0.5),
             "lean": mix(6, -3, pale)}
        kavus_close(an, c, t, lt, cut + 0.4, "kh213", P, 0.08, held=sstep(0.0, 0.8, lt))

    def story():
        lt2 = lt - cut
        N.curtain_story(an, c, t, lt2, dur - cut, letter_story(an, t, lt, L), 0.05)

    cuts(c, lt, [(0.0, read), (cut, story)], 0.45)


# ================================================================== S04 the council
def p21_s04(an, c, t):
    """'Kavus called his great warriors: Tus, Gudarz, Giv, and many more.' (they come in and stand before the throne) --
    Kavus: 'A Turk has taken our fortress on the border of Iran. Tell me... who can stand against this boy?' -- 'No one
    said a word.' (heads go down) -- Gudarz steps forward: 'Only one man in the world, my king.' -- 'Rostam.' -- 'Yes.
    Send for Rostam, before it is too late.' (Rostam's shadow on the wall)"""
    lt, dur = loc(an, "S04", t)
    L = [LN("p21", "S04", k) for k in range(7)]
    c1 = L[1][0] - 0.35
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[5][0] - 0.3
    nobles = [(TUS, "spear"), (GUDARZ, None), (GIV, None), ("warrior_ir", "spear")]

    def wide():
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        PK = {"hand": (110, -300), "rhand": (60, -280), "head": 4 + math.sin(t * 0.5)}

        def extra(cc):
            for i, (look, kind) in enumerate(nobles):
                u = clamp((lt - 0.4 - i * 0.7) / 2.6)
                x = mix(-150, 560 - i * 130, ease(u))
                P = {"mode": "walk" if 0 < u < 1 else "stand", "phase": lt * 4.0 + i, "stride": 18, "seed": i,
                     "head": 4 + 2 * math.sin(t * 0.7 + i)}
                if kind:
                    P.update(rhand_kind=kind, rhand=(-10, -300))
                person(cc, x, 900, 0.86, 1, P, t, look)
        council(an, c, t, "kh214", PK, extra, zoom, (560, 700))
        vig(an, c, 160)

    def ask():
        lt2 = lt - c1
        hard = sstep(L[1][0] + 0.2, L[1][0] + 0.8, lt) * (1 - sstep(L[2][0] - 0.2, L[2][0] + 0.3, lt))
        plead = sstep(L[2][0], L[2][0] + 0.6, lt)
        P = {"hand": (mix(mix(110, 60, hard), 170, plead), mix(mix(-300, -250, hard), -380, plead)),
             "hand_kind": "fist" if hard > 0.5 else "open", "rhand": (60, -280),
             "head": 4 - 4 * plead + math.sin(t * 0.6), "jaw": jaw(an, "KAVUS", t, 8), "lean": 4 * plead - 2 * hard}
        kavus_close(an, c, t, lt2, c2 - c1 + 0.4, "kh214b", P, 0.07)

    def silence():
        lt3 = lt - c2
        down = sstep(L[3][0] - 0.2, L[3][0] + 1.0, lt)
        people = [(170, 1.18, 1, {"rhand_kind": "spear", "rhand": (-10, -300), "head": 4 + 12 * down, "seed": 1.0}, TUS, ""),
                  (500, 1.22, 1, {"hand": (40, -262), "head": 4 + 14 * down * sstep(L[3][0] + 0.4, L[3][0] + 1.4, lt), "seed": 2.0}, GIV, ""),
                  (830, 1.16, 1, {"hand": (40, -262), "head": 2 + 13 * down, "seed": 3.0, "rhand_kind": "spear",
                                  "rhand": (-10, -300)}, "warrior_ir", "")]
        hall_people(an, c, t, lt3, c3 - c2 + 0.4, "kh214c", people, 0.04, focus=(540, 660))

    def gudarz():
        lt4 = lt - c3
        step = sstep(L[4][0] - 0.2, L[4][0] + 0.6, lt)
        PG = {"mode": "walk" if 0.05 < step < 0.95 else "stand", "phase": lt * 3.0, "stride": 14,
              "hand": (mix(40, 140, step), mix(-262, -380, step)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 4 - 3 * step + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 3 * step, "wind": 0.5}
        PV = {"hand": (40, -262), "rhand": (-20, -262), "head": 10 - 6 * step + math.sin(t * 0.8), "seed": 2.0, "wind": 0.5}
        hall_people(an, c, t, lt4, c4 - c3 + 0.4, "kh214d",
                    [(110, 1.32, 1, PV, GIV, ""), (mix(360, 430, step), 1.45, 1, PG, GUDARZ, "")], 0.05)

    def two():
        lt5 = lt - c4
        zoom = 1.0 + 0.06 * ease(lt5 / (dur - c4))
        rise = sstep(L[6][0] - 0.2, L[6][1], lt)
        nod = sstep(L[6][0] + 0.2, L[6][0] + 0.8, lt)
        PK = {"hand": (mix(110, 150, nod), mix(-300, -340, nod)), "hand_kind": "open", "rhand": (60, -280),
              "head": 6 + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 7), "lean": 4}
        PG = {"hand": (mix(140, 170, nod), mix(-380, -420, nod)), "hand_kind": "open", "rhand": (-20, -270),
              "head": 2 + math.sin(t * 0.6), "jaw": jaw(an, "GUDARZ", t, 8), "lean": 3, "wind": 0.5}
        cam = Cam(c, (560, 720), zoom)
        kavus_hall(an, c, t, cam, "kh214e", 1180, 0.0, True, 1060)
        wall_shadow(c, cam, 0.7 * rise, t, 0.0, 520, 1000, 0.95)

        def figs(cc):
            with Cam(cc, (560, 720), zoom)(1.0):
                person(cc, 250, 1180, 1.15, 1, PG, t, GUDARZ)
                sit_throne(cc, 820, 1180, 1.15, -1, PK, t, "kavus")
        an.figures(c, figs, HALL, (0, 150, 1080, 1400), alpha=170)
        vig(an, c, 165)

    cuts(c, lt, [(0.0, wide), (c1, ask), (c2, silence), (c3, gudarz), (c4, two)], 0.4)


# ================================================================== S05 the king's letter
def p21_s05(an, c, t):
    """'So the king called his scribe, and wrote a letter to Rostam.' -- Kavus dictating: 'To Rostam, the hero of
    heroes, the shield of Iran...' (the reed pen writes, right to left) 'A young Turk has come, and no one here can stop
    him.' -- 'Come at once. Iran needs you.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN("p21", "S05", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.35

    def room(lt_, d_, k0):
        zoom = 1.0 + 0.05 * ease(lt_ / max(d_, 0.1))
        pt = sstep(L[3][0] + 0.2, L[3][0] + 0.8, lt)
        PW = {"hand_kind": "pen", "hand": (139 + 6 * math.sin(t * 5.1), -275 + 4 * math.sin(t * 9.7)), "rhand": (-6, -262),
              "head": 10 - 18 * pt * (k0 > 0) + math.sin(t * 1.3)}
        PK = {"hand": (mix(60, 170, pt), mix(-262, -400, pt)), "hand_kind": "open" if pt > 0.3 else "fist",
              "rhand": (-20, -270), "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "KAVUS", t, 8), "lean": 3 * pt}
        kavus_room(an, c, t, PW, PK, zoom)

    def first():
        room(lt, c1 + 0.4, 0)

    def pen():
        N.pen_insert(an, c, t, lt - c1, c2 - c1 + 0.4, 3)

    def last():
        room(lt - c2, dur - c2, 1)

    cuts(c, lt, [(0.0, first), (c1, pen), (c2, last)], 0.4)


# ================================================================== S06 Giv; the verses
def p21_s06(an, c, t):
    """Kavus holds out the letter: 'Giv! Take this letter to Rostam, in Zabol.' -- Giv on one knee takes it: 'At once,
    my king. I will leave this very hour.' -- (verses, sohrab sh9 bn17-18) Giv rides out of the capital's gate at
    sunrise and gallops away: 'Then he told Giv: go like smoke... do not stay in Zabol... not even to sleep.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN("p21", "S06", k) for k in range(4)]
    cut = L[1][1] + 0.3

    def give():
        zoom = 1.0 + 0.05 * ease(lt / (cut + 0.4))
        focus = (560, 760)
        cam = Cam(c, focus, zoom)
        kavus_hall(an, c, t, cam, "kh216", 1250, 0.0, True, 1060)
        take = sstep(L[1][0] - 0.6, L[1][0] + 0.2, lt)
        held_up = sstep(L[0][0] + 0.8, L[0][0] + 1.6, lt)
        PK = {"hand": (mix(110, 170, held_up), mix(-300, -330, held_up)), "hand_kind": "fist", "rhand": (60, -280),
              "head": 6 + math.sin(t * 0.5), "jaw": jaw(an, "KAVUS", t, 8), "lean": 6 * held_up}
        PV = {"mode": "kneel", "hand": (mix(80, 170, take), mix(-280, -400, take) + 60 * sstep(L[1][0] + 0.6, L[1][0] + 1.4, lt)),
              "hand_kind": "fist", "rhand": (-20, -280), "head": 8 - 10 * take + math.sin(t * 0.7),
              "jaw": jaw(an, "GIV", t, 8), "lean": 6}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("g:")
                person(cc, 330, 1250, 1.2, 1, PV, t, GIV)
                tag("k:")
                sit_throne(cc, 800, 1250, 1.25, -1, PK, t, "kavus")
                tag("")
        an.figures(c, figs, HALL, (0, 150, 1080, 1450), alpha=170, anchors=True)
        hold = A("g:hand") if take > 0.5 else A("k:hand")
        rolled(c, hold, 1.2 * zoom, -60 if take > 0.5 else -120, 1.0)
        vig(an, c, 165)

    def ride():
        lt2 = lt - cut
        d2 = dur - cut
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt2 / d2)
        cam = Cam(c, focus, zoom)
        capital(an, c, t, cam, "cp216", 990, 760, -160, 0.3)
        gx = -160 + 760
        u = clamp((lt2 - 0.8) / 3.0)
        g = clamp((lt2 - 3.8) / (d2 - 3.8))
        if u < 1:
            x, y, s, gait, ph = mix(gx, gx + 120, ease(u)), mix(992, 1010, u), 0.3, "walk", t * 1.1
        else:       # galloping away down the road into the distance (smaller, toward the horizon)
            x, y, s, gait, ph = gx + 120 + 330 * g, 1010 + 130 * math.sin(g * 1.3) * (1 - g) - 30 * g, mix(0.3, 0.2, g), "gallop", t * 2.2
        rp = {"hand": (120, -360), "rhand": (40, -330), "lean": 10 if gait == "gallop" else 2, "wind": 1.2}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                if lt2 > 0.6:
                    M.rider(cc, x, y, s, 1, GIV, t, rp, gait, ph)
        an.figures(c, figs, (255, 200, 140), (0, 500, 1080, 1200))
        if gait == "gallop":
            with cam(1.0):
                Q.trail(c, x, y, lt2, t, 0.9, -1, 6)
        vig(an, c, 140)

    cuts(c, lt, [(0.0, give), (cut, ride)], 0.45)


# ================================================================== S07 day and night
def p21_s07(an, c, t):
    """'Giv rode like the wind, all day, and all night. He did not stop to eat. He did not stop to sleep.' (the
    gallop goes on while the sun sets and the moon rises)"""
    lt, dur = loc(an, "S07", t)
    ride_night(an, c, t, lt, dur, "rn217", 660)
    u = clamp(lt / dur)
    rim = mixc((255, 206, 150), (255, 140, 96), sstep(0.2, 0.5, u))
    rim = mixc(rim, MOON, sstep(0.55, 0.85, u))
    rp = {"hand": (120, -360), "rhand": (40, -330), "lean": 12, "wind": 1.3, "head": 2 + 2 * math.sin(t * 2)}

    def figs(cc):
        M.rider(cc, 520, 942, 0.72, 1, GIV, t, rp, "gallop", t * 2.3)
    an.figures(c, figs, rim, (0, 200, 1080, 1200))
    Q.trail(c, 520, 942, lt, t, 0.9 * (1 - 0.6 * u), -1, 7)
    vig(an, c, 150)


# ================================================================== S08 + END Zabol
def p21_s08(an, c, t):
    """'In Zabol, the watchmen saw a cloud of dust on the road.' (Zabol on its hill at sunset, a rider in his dust) --
    Rostam at the gate, looking down the road: 'A rider from the king... riding like the wind. Something is wrong.' --
    Giv, off his tired horse, holds out the letter: 'Rostam! A letter from King Kavus. Iran is in danger... and only you
    can save it.' -- 'Rostam opened the letter... and began to read.'"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN("p21", "S08", k) for k in range(6)]
    c1 = L[1][0] - 0.35
    c2 = L[3][0] - 0.35
    c3 = L[5][0] - 0.3

    def far():
        focus = (560, 720)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        zabol_far(an, c, t, cam, "zf218", 900)
        x = mix(-60, 300, clamp(lt / (c1 + 0.4)))
        point = sstep(1.0, 1.6, lt)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                M.rider(cc, x, 930, 0.24, 1, GIV, t, {"hand": (120, -360), "rhand": (40, -330), "lean": 12, "wind": 1.2},
                        "gallop", t * 2.3)
            with Cam(cc, focus, zoom)(0.7):
                person(cc, 700, 900 - 172 - 520 * 0.86 + 0.86 * 520 - 128, 0.16, -1,
                       {"hand": (mix(40, 170, point), mix(-262, -420, point)), "hand_kind": "open", "rhand_kind": "spear",
                        "rhand": (-10, -300)}, t, "guard")
        an.figures(c, figs, DUSK, (0, 300, 1080, 1100))
        with cam(1.0):
            Q.trail(c, x, 930, lt, t, 1.3, -1, 8)
            S.dust(c, x - 80, 900, 120, t, (236, 180, 130), 90, 9)
        vig(an, c, 150)

    def look():
        lt2 = lt - c1
        focus = (600, 680)
        zoom = 1.0 + 0.06 * ease(lt2 / (c2 - c1 + 0.4))
        cam = Cam(c, focus, zoom)
        zabol_gate(an, c, t, cam, "zg218", 1330, 760, 420)
        shade = sstep(L[1][0] - 0.3, L[1][0] + 0.4, lt) * (1 - sstep(L[2][0], L[2][0] + 0.5, lt))
        frown = sstep(L[2][0], L[2][0] + 0.5, lt)
        P = {"hand": (mix(40, 70, shade), mix(-262, -500, shade)), "hand_kind": "open" if shade > 0.3 else "fist",
             "rhand": (-30, -262), "head": -2 + 6 * frown + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6),
             "lean": 2 * frown, "wind": 0.7}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 640, 1330, 1.42, -1, P, t, "rostam_bare")
        an.figures(c, figs, DUSK, (0, 100, 1080, 1500), alpha=170)
        vig(an, c, 155)

    def two():
        lt3 = lt - c2
        focus = (560, 720)
        zoom = 1.0 + 0.05 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        zabol_gate(an, c, t, cam, "zg218b", 1200, 640, 380)
        offer = sstep(L[3][0], L[3][0] + 0.6, lt)
        take = sstep(L[4][1] - 0.4, L[4][1] + 0.3, lt)
        PV = {"hand": (mix(40, 160, offer * (1 - take)), mix(-262, -380, offer * (1 - take))), "hand_kind": "fist",
              "rhand": (-20, -270), "head": 4 + math.sin(t * 2.6) * 1.5, "jaw": jaw(an, "GIV", t, 8),
              "lean": 6 * offer, "wind": 0.6}
        PR = {"hand": (mix(40, 150, take), mix(-262, -380, take)), "hand_kind": "fist", "rhand": (-30, -262),
              "head": 4 + math.sin(t * 0.5), "lean": 2 * take, "wind": 0.6}

        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 120, 1200, 0.8, 1, {"gait": "stand", "saddle": True, "neck": -6 + 5 * math.sin(t * 2.4),
                                             "head": 14 + 4 * math.sin(t * 2.4)}, t)
        an.figures(c, fh, DUSK, (0, 200, 1080, 1400), alpha=150)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("g:")
                person(cc, 400, 1200, 1.18, 1, PV, t, GIV)
                tag("r:")
                person(cc, 790, 1200, 1.28, -1, PR, t, "rostam_bare")
                tag("")
        an.figures(c, figs, DUSK, (0, 200, 1080, 1400), alpha=170, anchors=True)
        rolled(c, A("r:hand") if take > 0.5 else A("g:hand"), 1.2 * zoom, -70, 1.0)
        vig(an, c, 155)

    def read():
        lt4 = lt - c3
        focus = (640, 640)
        zoom = 1.04 + 0.1 * ease(lt4 / (dur - c3))
        cam = Cam(c, focus, zoom)
        zabol_gate(an, c, t, cam, "zg218c", 1330, 400, 420)
        open_ = sstep(L[5][0], L[5][0] + 1.2, lt)
        P = {"hand": (mix(120, 140, open_), -330), "hand_kind": "fist", "rhand": (mix(110, 30, open_), -326),
             "head": 12 + math.sin(t * 0.4), "lean": 4, "wind": 0.6}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("r:")
                person(cc, 760, 1420, 1.65, -1, P, t, "rostam_bare")
                tag("")
        an.figures(c, figs, DUSK, (0, 100, 1080, 1500), alpha=170, anchors=True)
        if open_ < 0.3:
            rolled(c, A("r:hand"), 1.6 * zoom, -80, 1.0)
        else:
            hand_scroll(c, "r:hand", "r:rhand", clamp((open_ - 0.3) / 0.4), 1.65 * zoom, 0.3)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, far), (c1, look), (c2, two), (c3, read)], 0.4)


P21 = {"S01": p21_s01, "TITLE": p21_s01, "S02": p21_s02, "S03": p21_s03, "S04": p21_s04, "S05": p21_s05,
       "S06": p21_s06, "S07": p21_s07, "S08": p21_s08, "END": p21_s08}
SHIFT21 = {}

register(P21, SHIFT21)
