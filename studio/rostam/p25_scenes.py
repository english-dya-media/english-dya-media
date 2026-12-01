"""Part 25 (Night in the Enemy Camp; row 13 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p24_scenes (and through it parts 15-23's helpers) and registers part 25's shots.
New here, to reuse: looks ROSTAM_TURK (Rostam in Turkish clothes: fur cap, long robe, cloak) and ZHENDEH (Zhendeh Razm,
Tahmineh's brother: turban, short beard, armour, cape); xfade() (a true cross-fade between two drawings, e.g. one look
into another); bench() (a high cushioned seat); single() (people on any set, close); royal_tent() (night in the Iranian
camp before Kavus's pavilion: its door lit, the Kaviani banner, the enemy's fires across the field); wall_army() (on the
wall of the White Fortress at sunset, the army of Iran arriving far off in its dust); guards_fire() (two Turanian guards by
their fire, a far rise behind them where a walker passes against the sky); night_gate() (the broken gate of the White
Fortress at night, the court inside glowing with the feast); fort_hall() (the feast hall of the White Fortress at night:
pale stone lit by lamps, a great arch on the night sky, dark Turanian banners); feast_people() / feast_wide() (Sohrab on
his throne, Zhendeh Razm on a bench at his right, Hooman with his cup, Barman, guests and musicians); peek() (Rostam hidden
in the dark court, the lit feast seen small through the hall's doorway); rostam_dark() (Rostam close in the dark, lit
from one side); sohrab_throne() (Sohrab close on his throne, framed by the dark doorway; a pale vision can rise behind
him); uncle_two() (Sohrab on his throne and Zhendeh Razm leaning in to him); court_door() (the dark court with the lit
doorway of the hall: someone steps out while Rostam hides at the left).
Line timings come from p25/audio/timeline.json (LN), so the action follows the voices.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, spath, ppath, paint, fillp, W, H
from puppets import person, horse, LOOKS
import sets as S
import p15_scenes as M
import p18_scenes as R
import p19_scenes as N
import p21_scenes as K
import p22_scenes as Z
import p24_scenes as T24
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, torch
from p05_scenes import register, MOON, ghost_layer, shadow_layer
from p07_scenes import LN, seated
from p09_scenes import flick, rostam_shadow, ancestor
from p11_scenes import sit_throne, throne, draw_band
from p13_scenes import cuts, HOOMAN, BARMAN, white_fortress

ROSTAM_TURK = dict(LOOKS["rostam_robe"], head="fur", cape=True)          # Rostam dressed as a Turk
ZHENDEH = dict(LOOKS["noble"], garment="armor", cape=True, b=1.02)       # Zhendeh Razm, Tahmineh's brother
FIRE = (255, 166, 98)                                                    # firelight rim
LAMP = (255, 180, 104)                                                   # lamplight rim in the feast hall
SUNSET = N.SUNSET
P = "p25"
STONE_LIT = (214, 172, 128)
SAM = dict(LOOKS["warrior_ir"], beard="long", heavy=True, b=1.12)      # old Sam, as in p09's ancestor()


def sparks_list():
    return [(random.Random(k).uniform(-50, 50), random.Random(k + 1).uniform(40, 90), random.Random(k + 2).uniform(0, 1), 1)
            for k in range(30)]


def xfade(c, u, draw_a, draw_b):
    """A true cross-fade: A fades out while B fades in (u 0..1)."""
    if u <= 0.002:
        draw_a()
        return
    if u >= 0.998:
        draw_b()
        return
    c.saveLayerAlpha(None, int(255 * (1 - u)))
    draw_a()
    c.restore()
    c.saveLayerAlpha(None, int(255 * u))
    draw_b()
    c.restore()


def bench(cc, x, y, s, w=110, h=150):
    """A high cushioned seat on the dais (puppet pen); a person sits on it at y - h s."""
    fillp(cc, spath([(x - w * s, y, 0), (x - w * s + 10 * s, y - h * s + 24 * s), (x - w * s + 20 * s, y - h * s, 0),
                     (x + w * s - 20 * s, y - h * s, 0), (x + w * s - 10 * s, y - h * s + 24 * s), (x + w * s, y, 0)]))
    fillp(cc, spath([(x - w * s + 6 * s, y - h * s + 4 * s), (x - w * s + 18 * s, y - h * s - 14 * s), (x + w * s - 18 * s, y - h * s - 14 * s),
                     (x + w * s - 6 * s, y - h * s + 4 * s)]))


def low_throne(cc, x, y, s, face=1):
    """Sohrab's seat in the White Fortress: a wide low throne on a dais, a short rounded back and arms, so the person's
    shoulders and head stand clear against the wall (puppet pen); the seat top is at y - 110 s."""
    cc.save()
    cc.translate(x, y)
    cc.scale(s * face, s)
    fillp(cc, ppath([(-210, 0), (250, 0), (236, -28), (-196, -28)]))
    fillp(cc, spath([(-170, -28, 0), (-176, -96), (-160, -112, 0), (196, -112, 0), (210, -96), (206, -28, 0)]))
    fillp(cc, spath([(-176, -100, 0), (-190, -200), (-176, -262), (-150, -280, 0), (-124, -262), (-118, -200), (-124, -104, 0)]))
    fillp(cc, spath([(170, -104, 0), (176, -150), (196, -166, 0), (214, -150), (212, -104, 0)]))
    for px in (-150, 200):
        fillp(cc, spath([(px - 20, 2, 0), (px - 14, -30), (px + 12, -30), (px + 22, 2, 0)]))
    if Pen.mode != "anchor":
        cc.drawCircle(-150, -292, 14, anim.ink())
        cc.drawCircle(196, -176, 11, anim.ink())
    cc.restore()


def sit_low(cc, x, y, s, face, P_, t, look):
    """A person sitting cross-legged on low_throne (the dais on the floor at y)."""
    low_throne(cc, x, y, s, face)
    seated(cc, x + 16 * s * face, y - 110 * s, s, face, P_, t, look)


def single(an, c, t, lt, dur, key, setfn, people, rim, zk=0.06, focus=(540, 660), zoom0=0.0, alpha=170, after=None,
           anchors=False, vg=160):
    """People on a set, usually close: setfn(an, c, t, cam, key) draws the set; people = [(x, y, s, face, P, look, tag)];
    after(c, cam) draws over them."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    setfn(an, c, t, cam, key)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            for (x, y, s, face, P_, look, nm) in people:
                tag(nm)
                person(cc, x, y, s, face, P_, t, look)
            tag("")
    an.figures(c, figs, rim, (0, 0, 1080, 1700), alpha=alpha, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, vg)
    return cam


# ------------------------------------------------------------------ sets
def royal_tent(an, c, t, cam, key, field=1040, tx=860, bx=990, gy=1330, door=1.0):
    """Night in the Iranian camp before Kavus's pavilion: the enemy's fires and the White Fortress far across the field
    (p24's camp_night), the king's great tent at tx with its door lit from inside, the Kaviani banner at bx, firelit
    ground in front (people stand at gy)."""
    T24.camp_night(an, c, t, cam, key, field, 740, 930)
    with cam(0.8):
        s = 2.5
        S.tent(c, tx, field + 40, s, t, (56, 32, 34))
        dpath = spath([(tx - 78, field + 40, 0), (tx - 70, field - 150), (tx, field - 250, 0), (tx + 70, field - 150),
                       (tx + 78, field + 40, 0)])
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, field - 250), skia.Point(0, field + 40)],
                                                   [C(255, 206, 140, int(255 * door)), C(236, 136, 70, int(255 * door))]))
        c.drawPath(dpath, p)
        S.glow(c, tx, field - 90, 330, (255, 170, 90), 100 * door * flick(t, 2.0))
        K.kaviani(c, bx, field + 60, 0.56, t)
    with cam(1.0):
        ground(c, gy - 230, (46, 26, 22), (10, 6, 8))
        S.glow(c, 545, gy - 60, 560, (255, 150, 70), 120 * flick(t))


def tent_two(an, c, t, lt, dur, key, PR, PK, look_r="rostam", zk=0.05, focus=(540, 720), rx=270, kx=815, zoom0=0.0, fire=True):
    """Rostam (left) and Kavus (right) before the king's tent at night, a fire between them."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    royal_tent(an, c, t, cam, key)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, rx, 1330, 1.3, 1, PR, t, look_r)
            person(cc, kx, 1330, 1.27, -1, PK, t, "kavus")
    an.figures(c, figs, FIRE, (0, 100, 1080, 1500), alpha=175)
    if fire:
        with cam(1.0):
            S.campfire(c, 545, 1335, 0.85, t, get(an, "sp25", sparks_list))
    vig(an, c, 160)
    return cam


def wall_army(an, c, t, cam, key, figs=None, par=1040, horizon=700, box=(0, 0, 1080, 1500), army=1.0, ax=-60):
    """On the wall of the White Fortress at sunset (p19's wall_dusk): the Turanian camp below, and far across the plain
    the army of Iran arriving in its dust (army 0..1); the people (figs) behind the parapet."""
    S.lin(c, 0, horizon + 40, [(0, (26, 22, 58)), (0.45, (112, 64, 98)), (0.8, (236, 128, 92)), (1, (252, 170, 110))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(50, horizon - 300, 251)).draw(c, t, 0.4, horizon - 300)
        S.sun(c, 860, horizon + 26, 62, (255, 226, 170), (255, 120, 80), 520, 150)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, horizon - 40, 40, 252, 8, 4, 0.4),
                                      S.make_ridge(-600, 1700, horizon, 14, 253)))
    with cam(0.2):
        S.ridge(c, rg[0], (96, 54, 84))
        if army > 0.01:
            band = get(an, "zb25", lambda: Z.zabol_band(False, 254, 1500, 300))
            sc = 0.3
            for k in range(2):
                c.save()
                c.translate(ax + k * 300, horizon - 300 * sc + 10 - 6 * k)
                c.scale(sc, sc)
                draw_band(c, band, 0, 0, (58, 30, 50), army)
                c.restore()
            for k in range(8):
                S.dust(c, ax + 40 + k * 90, horizon - 30 - 10 * (k % 3), 70, t, (240, 170, 130), 80 * army, k)
        S.ridge(c, rg[1], (74, 42, 66))
    with cam(0.3):
        S.lin(c, horizon + 6, par + 200, [(0, (120, 64, 70)), (1, (36, 20, 30))], (-600, horizon + 6, 1700, par + 200))
        img, fl = get(an, (key, "camp"), lambda: N.camp_img(198, horizon, par))
        c.drawImage(img, -300, 0)
        for k, (x, y, s, ph) in enumerate(fl):
            S.glow(c, x, y - 6, 260 * s, (255, 150, 70), (150 + 40 * math.sin(t * 6 + ph)) * 0.5)
            S.flame(c, x, y - 2, 0.25 * s, t, ph, 0.5)
    if figs:
        an.figures(c, figs, SUNSET, box)
    with cam(1.0):
        M.parapet(c, par, col=(140, 112, 122), mood=0.0)


def guards_fire(an, c, t, cam, key, rise=660, gy=1130, fx=560):
    """Two Turanian guards' fire in their camp at night: tents at the sides, a far rise at y=rise against the sky (where
    a walker passes), the slope down to the firelit ground at gy."""
    S.lin(c, 0, rise + 40, [(0, (6, 8, 26)), (0.6, (24, 28, 66)), (1, (70, 62, 104))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(140, rise - 100, 255)).draw(c, t, 0.9, rise - 100)
        S.moon(c, 820, 400, 44)
    rg = get(an, key + "rg", lambda: S.make_ridge(-600, 1700, rise - 60, 40, 256, 8, 4, 0.4))
    with cam(0.2):
        S.ridge(c, rg, (40, 36, 70))
    with cam(0.5):
        c.drawPath(spath([(-400, 2400, 0), (-400, rise + 6), (200, rise - 2), (540, rise - 6), (900, rise - 2), (1500, rise + 8),
                          (1500, 2400, 0)]), paint(C(30, 22, 40)))
        for (x, s) in ((-40, 1.2), (1110, 1.3)):
            S.tent(c, x, gy - 150, s, t + x, (40, 24, 30))
    with cam(1.0):
        ground(c, gy - 120, (44, 28, 30), (12, 8, 10))
        S.glow(c, fx, gy - 40, 620, (255, 150, 70), 130 * flick(t))


def night_gate(an, c, t, cam, key, gx=540, top=440, gy=1000, inner=1.0):
    """The broken gate of the White Fortress at night: p18's gate_outside with the doors gone, darkened under the stars,
    a torch at each side, splintered planks on the road, the court inside glowing with the light of the feast."""
    R.gate_outside(an, c, t, cam, key, 1.0, gx, 1.0, top, gy)
    c.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300), paint(C(10, 12, 30, 206)))
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(80, top - 120, 257)).draw(c, t, 0.9, top - 120)
        S.moon(c, 880, 300, 34)
    with cam(0.6):
        arch = S.arch_path(gx, gy, 300, 430)
        c.save()
        c.clipPath(arch, skia.ClipOp.kIntersect, True)
        S.lin(c, gy - 440, gy, [(0, (80, 44, 40)), (0.6, (210, 130, 76)), (1, (255, 190, 120))], (gx - 160, gy - 440, gx + 160, gy))
        S.glow(c, gx, gy - 120, 260, (255, 180, 100), 120 * inner * flick(t, 3.0))
        c.restore()
        for k, x in enumerate((gx - 230, gx + 230)):
            torch(c, x, gy - 330, t, 1.0, k)
        wood = paint(C(46, 30, 26))
        for (x, y, w, h, a) in ((gx - 250, gy + 14, 110, 14, -14), (gx + 210, gy + 24, 130, 16, 11), (gx - 120, gy + 40, 70, 10, 34),
                                (gx + 90, gy + 30, 80, 12, -28)):
            c.save()
            c.translate(x, y)
            c.rotate(a)
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), wood)
            c.restore()
    with cam(1.0):
        S.glow(c, gx, gy + 20, 320, (255, 170, 90), 70 * inner)


def fort_hall(an, c, t, cam, key, gy=900, wx=540, lamps=1.0):
    """The feast hall of the White Fortress at night: pale stone walls warm with lamplight, a great pointed arch on the
    night sky (moon, stars, the dark plain), pillars, a frieze, dark Turanian banners, hanging lamps."""
    with cam(0.6):
        S.lin(c, 0, H, [(0, (44, 30, 30)), (0.25, (150, 108, 80)), (0.45, (206, 156, 110)), (0.62, (128, 86, 60)),
                        (0.8, (52, 32, 26)), (1, (10, 6, 6))])
        arch = S.arch_path(wx, gy - 60, 380, 640)
        c.save()
        c.clipPath(arch, skia.ClipOp.kIntersect, True)
        S.lin(c, gy - 700, gy - 60, [(0, (8, 10, 32)), (0.7, (28, 32, 72)), (1, (60, 54, 92))], (wx - 200, gy - 710, wx + 200, gy - 50))
        get(an, key + "st", lambda: S.Stars(60, 900, 258)).draw(c, t, 0.9, 900)
        S.moon(c, wx + 80, gy - 480, 32)
        rg = get(an, key + "rg", lambda: S.make_ridge(wx - 300, wx + 300, gy - 150, 30, 259, 8, 4, 0.3))
        S.ridge(c, rg, (22, 20, 40))
        for k in range(5):
            x = wx - 150 + k * 70
            S.glow(c, x, gy - 140, 24, (255, 150, 70), 140 + 40 * math.sin(t * 6 + k))
        c.restore()
        edge = skia.Paint(AntiAlias=True, Color=C(*INK))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(22)
        c.drawPath(arch, edge)
        pt = paint(C(*INK))
        for x in (wx - 600, wx - 290, wx + 290, wx + 600):
            c.drawRect(skia.Rect.MakeLTRB(x - 34, 150, x + 34, gy + 20), pt)
            c.drawRect(skia.Rect.MakeLTRB(x - 48, 128, x + 48, 158), pt)
        c.drawRect(skia.Rect.MakeLTRB(-140, -200, 1220, 132), pt)
        for i in range(18):
            c.drawPath(spath([(i * 68 - 40, 132, 0), (i * 68 - 6, 166), (i * 68 + 28, 132, 0)]), pt)
        # dark Turanian banners on the walls
        for k, x in enumerate((wx - 445, wx + 445)):
            sw = 4 * math.sin(t * 0.9 + k)
            c.drawPath(spath([(x - 46, 176, 0), (x + 46, 176, 0), (x + 46 + sw, 520), (x + sw, 600, 0), (x - 46 + sw, 520)]),
                       paint(C(70, 22, 26)))
            c.drawRect(skia.Rect.MakeLTRB(x - 56, 168, x + 56, 180), pt)
            c.drawCircle(x + sw * 0.6, 330, 22, paint(C(150, 110, 70, 160)))
        for k, x in enumerate((wx - 290, wx + 290)):
            S.hanging_lamp(c, x, 330, 0.95, t, 160, k * 1.7)
            S.glow(c, x, 380, 300, (255, 170, 90), 80 * lamps * flick(t, k))
    with cam(1.0):
        ground(c, gy, (118, 74, 46), (14, 8, 6))
        c.drawRect(skia.Rect.MakeLTRB(-300, gy + 8, 1400, gy + 50), paint(C(120, 30, 30, 110)))


def feast_people(cc, an, t, gy, s, PS, PZ, PH, PB, guests=True, x0=520, cups=1.0, zk=None, zhendeh=True, barman=True):
    """The feast: Sohrab on his throne (facing left) at x0, Zhendeh Razm on a bench at his right (zhendeh=False: the
    seat empty, his cup on it), Hooman standing with his cup and Barman sitting at the left (the caller's camera is
    already set)."""
    sit_low(cc, x0, gy, 0.95 * s, -1, PS, t, "sohrab")
    bx = x0 + 330 * s
    bench(cc, bx, gy, 0.86 * s, 100, 110)
    if zhendeh:
        seated(cc, bx, gy - 110 * 0.86 * s, 0.86 * s, -1, PZ, t, ZHENDEH)
    else:
        y = gy - 110 * 0.86 * s - 12 * s
        fillp(cc, spath([(bx - 5 * s, y, 0), (bx - 16 * s, y - 32 * s, 0), (bx + 16 * s, y - 32 * s, 0), (bx + 5 * s, y, 0)]))
    person(cc, x0 - 300 * s, gy, 0.9 * s, 1, PH, t, HOOMAN)
    if barman:
        seated(cc, x0 - 460 * s, gy, 0.82 * s, 1, PB, t, BARMAN)


def guests_row(cc, t, y, s, xs, cups=1.0):
    for k, x in enumerate(xs):
        seated(cc, x, y, s, 1 if x < 540 else -1, {"hand": (80, -300 - 30 * math.sin(t * 0.9 + k) * cups), "hand_kind": "cup",
                                                   "seed": k}, t, "warrior_tu" if k % 2 else "rider")


def feast_wide(an, c, t, lt, dur, key, PS, PZ, PH, PB, zk=0.05, focus=(540, 680), zoom0=0.0, cups=1.0, music=True,
               zhendeh=True, barman=True, extra=None):
    """The feast hall wide: guests and musicians behind, Barman and Hooman at the left, Sohrab on his throne, Zhendeh Razm
    beside him."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    gy = 900
    fort_hall(an, c, t, cam, key, gy)

    def back(cc):
        with Cam(cc, focus, zoom)(0.8):
            guests_row(cc, t, 790, 0.4, (120, 230, 340, 760, 870, 980), cups)
            if music:
                Z.musicians(cc, t, 40, 1050, 800, 0.46)
    an.figures(c, back, LAMP, (0, 300, 1080, 1000), alpha=140)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            feast_people(cc, an, t, gy, 1.0, PS, PZ, PH, PB, zhendeh=zhendeh, barman=barman)
            if extra:
                extra(cc)
    an.figures(c, figs, LAMP, (0, 200, 1080, 1100), alpha=170)
    vig(an, c, 160)
    return cam


def court_dark(an, c, t, cam, key, dx=720, dw=420, dh=700, gy=1060, inner=None, light=1.0, dawn=0.0, tx=None):
    """The dark court of the fortress at night (stone wall, stars over it) with the great doorway of the feast hall at
    dx: inner(c) draws the lit hall seen through it; warm light spills on the ground. dawn (0..1) pales the sky."""
    S.lin(c, 0, H, [(0, (8, 8, 22)), (0.4, (20, 18, 34)), (0.7, (14, 10, 18)), (1, (4, 3, 6))])
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(60, 300, 260)).draw(c, t, 0.8 * (1 - dawn), 300)
        if dawn > 0.01:
            S.lin(c, 0, 360, [(0, (40, 50, 110, int(255 * dawn))), (0.6, (170, 120, 150, int(255 * dawn))),
                              (1, (250, 170, 130, int(255 * dawn)))], (-300, 0, 1400, 360))
    with cam(0.7):
        wall = paint(C(34, 28, 40))
        path = skia.Path()
        path.addRect(skia.Rect.MakeLTRB(-400, 330, 1500, gy + 10))
        for k in range(-6, 26):
            path.addRect(skia.Rect.MakeLTRB(k * 70, 296, k * 70 + 42, 331))
        c.drawPath(path, wall)
        arch = S.arch_path(dx, gy, dw, dh)
        c.save()
        c.clipPath(arch, skia.ClipOp.kIntersect, True)
        if inner:
            inner(c)
        else:
            S.lin(c, gy - dh, gy, [(0, (90, 56, 44)), (1, (240, 170, 110))], (dx - dw, gy - dh, dx + dw, gy))
        c.restore()
        edge = skia.Paint(AntiAlias=True, Color=C(*INK))
        edge.setStyle(skia.Paint.kStroke_Style)
        edge.setStrokeWidth(26)
        c.drawPath(arch, edge)
        torch(c, dx - dw / 2 - 90 if tx is None else tx, gy - 420, t, 1.0, 1.0)
    with cam(1.0):
        ground(c, gy, (40, 28, 30), (6, 4, 6))
        c.drawPath(ppath([(dx - dw / 2, gy), (dx + dw / 2, gy), (dx + dw / 2 + 160, gy + 500), (dx - dw / 2 - 420, gy + 500)]),
                   paint(C(255, 170, 100, int(70 * light))))
        S.glow(c, dx, gy + 40, 420, (255, 170, 90), 70 * light * flick(t, 5.0))


def hall_inner(an, t, key, PS, PZ, PH, PB, dx, gy, sc=0.62, music=True, zhendeh=True):
    """The feast hall drawn small inside a doorway (for court_dark(inner=...))."""
    def inner(c):
        c.save()
        c.translate(dx - 540 * sc, gy - 900 * sc - 20)
        c.scale(sc, sc)
        cam = Cam(c, (540, 700), 1.0)
        fort_hall(an, c, t, cam, key, 900)
        c.restore()

        def figs(cc):
            cc.save()
            cc.translate(dx - 540 * sc, gy - 900 * sc - 20)
            cc.scale(sc, sc)
            guests_row(cc, t, 790, 0.4, (120, 230, 340, 760, 870, 980))
            if music:
                Z.musicians(cc, t, 40, 1050, 800, 0.46)
            feast_people(cc, an, t, 900, 1.0, PS, PZ, PH, PB, zhendeh=zhendeh)
            cc.restore()
        an.figures(c, figs, LAMP, (0, 0, 1080, 1400), alpha=150)
    return inner


# ------------------------------------------------------------------ people at the feast (default poses)
def pose_s(t, jw=0.0, cup=0.0, laugh=0.0, turn=0.0, lean=0.0):
    """Sohrab sitting on his throne: cup 0..1 raises his cup."""
    return {"hand": (mix(110, 130, cup), mix(-300, -470, cup)), "hand_kind": "cup", "rhand": (60, -280),
            "head": 2 - 6 * laugh + 2 * math.sin(t * 0.7) + 6 * turn, "jaw": jw, "lean": lean - 3 * laugh}


def pose_z(t, jw=0.0, lean=0.0, look=0.0):
    return {"hand": (110, -300), "hand_kind": "cup", "rhand": (40, -270), "head": 3 + math.sin(t * 0.6) - 6 * look,
            "jaw": jw, "lean": lean, "seed": 2.0}


def pose_h(t, jw=0.0, toast=0.0):
    return {"hand": (mix(110, 150, toast), mix(-300, -560, toast)), "hand_kind": "cup", "rhand": (-30, -270),
            "head": 2 - 6 * toast + math.sin(t * 0.8), "jaw": jw, "wind": 0.3, "seed": 1.0}


def pose_b(t, cup=0.0):
    return {"hand": (100, -300 - 160 * cup), "hand_kind": "cup", "rhand": (40, -270), "head": 2 + 2 * math.sin(t * 0.9),
            "seed": 3.0}


def peek(an, c, t, lt, dur, key, PR, PS, PZ, PH, PB, zk=0.05, rx=210, ry=1450, rs=1.5, zoom0=0.0, focus=(540, 700), dx=720):
    """Rostam hidden in the dark court (left, facing right), the lit feast seen small through the hall's doorway."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    gy = 1060
    court_dark(an, c, t, cam, key, dx, 420, 700, gy, hall_inner(an, t, key + "h", PS, PZ, PH, PB, dx, gy))

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, rx, ry, rs, 1, PR, t, ROSTAM_TURK)
    an.figures(c, figs, LAMP, (0, 0, 1080, 1600), alpha=110)
    vig(an, c, 175)
    return cam


def rostam_dark(an, c, t, lt, dur, key, PR, zk=0.06, x=420, y=1560, s=2.0, face=1, focus=(480, 640), light=1.0):
    """Rostam close in the dark court, the warm light of the feast on his face from the right."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    S.lin(c, 0, H, [(0, (8, 8, 22)), (0.5, (20, 16, 30)), (1, (4, 3, 6))])
    with cam(0.5):
        c.drawRect(skia.Rect.MakeLTRB(-300, 260, 1400, 2000), paint(C(30, 24, 34)))
        S.lin(c, 200, 1500, [(0, (255, 170, 100, 0)), (0.5, (255, 170, 100, int(90 * light))), (1, (255, 170, 100, 0))],
              (860, 200, 1400, 1500))
        S.glow(c, 1080, 700, 700, (255, 160, 90), 130 * light * flick(t, 5.0))
        S.lin(c, 200, 1500, [(0, (150, 90, 60, int(150 * light))), (0.5, (255, 186, 120, int(210 * light))),
                             (1, (120, 70, 50, int(150 * light)))], (960, 200, 1400, 1500))
        c.drawRect(skia.Rect.MakeLTRB(900, 0, 960, 2000), paint(C(*INK)))
    with cam(0.1):
        get(an, key + "st", lambda: S.Stars(40, 250, 261)).draw(c, t, 0.6, 250)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, x, y, s, face, PR, t, ROSTAM_TURK)
    an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=120)
    vig(an, c, 175)
    return cam


def sohrab_throne(an, c, t, lt, dur, key, PS, zk=0.06, x=600, y=1350, s=1.6, vision=0.0, frame=1.0, focus=(560, 640),
                  PZ=None):
    """Sohrab close on his throne (facing left) in the feast hall, framed by the dark doorway (frame 0..1); vision (0..1)
    raises a pale, golden shadow of Sam behind him."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    fort_hall(an, c, t, cam, key, y, 520)
    if vision > 0.01:
        with cam(0.7):
            ghost_layer(c, (0, 0, W, H), 0.6 * vision, (255, 226, 166), 4.0)
            person(c, x + 130, y + 40, 1.95, -1, {"hand_kind": "mace", "hand": (110, -330), "mace": 14, "head": -2,
                                                  "wind": 0.7, "stance": (58, 48), "rhand": (-30, -262)}, t, SAM)
            c.restore()

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            sit_low(cc, x, y, s, -1, PS, t, "sohrab")
    an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=170)
    if frame > 0.01:
        p = paint(C(6, 4, 6, int(255 * frame)))
        path = skia.Path()
        path.addRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10))
        path.addPath(S.arch_path(540, 1700, 1000, 1640))
        path.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(path, p)
    vig(an, c, 165)
    return cam


def uncle_two(an, c, t, lt, dur, key, PS, PZ, zk=0.06, focus=(560, 640), zoom0=0.0, memory=0.0, sx=290, zx=830, gy=1290, s=1.45):
    """Sohrab on his throne (left, facing right) and Zhendeh Razm on a high bench (right, facing left), leaning in;
    memory (0..1) shows Rostam as a pale shadow on the wall behind them (what Zhendeh Razm saw in Samangan)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    fort_hall(an, c, t, cam, key, gy, 560)
    if memory > 0.01:
        with cam(0.6):
            rostam_shadow(c, 600, gy - 180, 1.25, 0.75 * memory, t, -1, (80, 40, 24), 0.0)

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            sit_low(cc, sx, gy, s, 1, PS, t, "sohrab")
            bench(cc, zx, gy, s, 100, 110)
            seated(cc, zx, gy - 110 * s, s, -1, PZ, t, ZHENDEH)
    an.figures(c, figs, LAMP, (0, 0, 1080, 1700), alpha=170)
    vig(an, c, 165)
    return cam


def court_door(an, c, t, lt, dur, key, PR, PZ, zx, z_on=True, z_mode="walk", zk=0.05, focus=(540, 700), zoom0=0.0,
               rx=170, ry=1450, rs=1.5, PS=None, dx=760):
    """The dark court and the lit doorway of the hall: Zhendeh Razm steps out (at zx) while Rostam hides at the left."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    gy = 1060
    PS = PS or pose_s(t)
    court_dark(an, c, t, cam, key, dx, 420, 700, gy,
               hall_inner(an, t, key + "h", PS, pose_z(t), pose_h(t), pose_b(t), dx, gy, zhendeh=not z_on))
    if z_on:
        def fz(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, zx, gy, 0.95, -1, PZ, t, ZHENDEH)
        an.figures(c, fz, LAMP, (0, 200, 1080, 1300), alpha=150)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            person(cc, rx, ry, rs, 1, PR, t, ROSTAM_TURK)
    an.figures(c, fr, LAMP, (0, 0, 1080, 1600), alpha=100)
    vig(an, c, 175)
    return cam


# ================================================================== S01 + TITLE (hook)
def p25_s01(an, c, t):
    """Hook + title: at the feast, Zhendeh Razm leans in to Sohrab: 'If Rostam is in that army... I will know him.' --
    'Then tomorrow, Uncle... you will show me my father.'"""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    lean = sstep(L[0][0], L[0][0] + 0.8, lt)
    PS = {"hand": (70, -290), "hand_kind": "cup", "rhand": (40, -270), "head": 4 + 2 * math.sin(t * 0.5) - 4 * sstep(L[1][0], L[1][0] + 0.8, lt),
          "jaw": jaw(an, "SOHRAB", t, 8), "lean": 3}
    PZ = {"hand": (mix(80, 130, lean), mix(-290, -350, lean)), "hand_kind": "open", "rhand": (40, -270),
          "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 8), "lean": 4 * lean, "seed": 2.0}
    uncle_two(an, c, t, lt, dur, "fh251", PS, PZ, 0.1, zoom0=0.04)


# ================================================================== S02 the wall at sunset
def p25_s02(an, c, t):
    """'At sunset, Sohrab had watched the army of Iran from the fortress wall.' (Sohrab and Hooman behind the parapet,
    the army of Iran far across the plain in its dust) -- Hooman: 'So many spears, Sohrab... Their army covers the whole
    plain.' -- Sohrab, close: 'I see many spears, Hooman... but not one man who can stand against my mace.' -- 'Bring the
    wine! Tonight, we feast.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(4)]
    c1 = L[2][0] - 0.3

    def two():
        focus = (540, 700)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        point = sstep(L[1][0], L[1][0] + 0.6, lt)
        PH = {"hand": (mix(40, 160, point), mix(-262, -430, point)), "hand_kind": "open" if point > 0.3 else "fist", "rhand": (-30, -270),
              "head": 2 + math.sin(t * 0.7), "jaw": jaw(an, "HOOMAN", t, 8), "wind": 0.9}
        PS = {"hand": (40, -262), "rhand": (-30, -270), "head": 2 + math.sin(t * 0.5), "wind": 1.0}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 330, 1330, 1.36, -1, PH, t, HOOMAN)
                person(cc, 800, 1330, 1.42, -1, PS, t, "sohrab")
        wall_army(an, c, t, cam, "wa252", figs)
        vig(an, c, 150)

    def close():
        lt2 = lt - c1
        focus = (640, 640)
        zoom = 1.25 + 0.05 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        up = sstep(L[3][0], L[3][0] + 0.5, lt)
        PS = {"hand": (mix(40, 150, up), mix(-262, -470, up)), "hand_kind": "open" if up > 0.3 else "fist", "rhand": (-30, -270),
              "head": 2 - 4 * up + math.sin(t * 0.5) - 3 * sstep(L[2][0] + 1.6, L[2][0] + 2.4, lt) * (1 - up),
              "jaw": jaw(an, "SOHRAB", t, 8), "wind": 1.0}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 330, 1330, 1.36, 1, {"hand": (40, -262), "rhand": (-30, -270), "head": 4 + math.sin(t * 0.7),
                                                "wind": 0.9}, t, HOOMAN)
                person(cc, 800, 1330, 1.42, -1, PS, t, "sohrab")
        wall_army(an, c, t, cam, "wa252b", figs)
        vig(an, c, 155)

    cuts(c, lt, [(0.0, two), (c1, close)], 0.4)


# ================================================================== S03 before the king's tent
def p25_s03(an, c, t):
    """'That night, Rostam went to King Kavus in his tent.' (wide: the pavilion with the Kaviani banner, Rostam walks up,
    the king comes out) -- 'My king, let me go to the enemy's camp tonight... alone, and without my armor.' -- 'Alone?
    Into the camp of the Turks?' -- 'I must see this young hero with my own eyes.' -- 'This is a task for you, Rostam.
    Go... and may God protect you.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3

    def wide():
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        royal_tent(an, c, t, cam, "rt253", 1000, 760, 960, 1140)
        w = clamp(lt / 3.4)
        out = sstep(1.6, 3.0, lt)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(-100, 330, ease(w)), 1150, 0.62, 1, {"mode": "walk" if w < 1 else "stand", "phase": lt * 3.8, "stride": 16,
                                                                    "hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "wind": 0.6},
                       t, "rostam")
                person(cc, mix(760, 640, ease(out)), 1150, 0.6, -1, {"mode": "walk" if 0 < out < 1 else "stand", "phase": lt * 3.4,
                                                                     "hand": (40, -262), "rhand": (-30, -262)}, t, "kavus")
                person(cc, 960, 1160, 0.5, -1, {"rhand_kind": "spear", "rhand": (-10, -300), "hand": (40, -262)}, t, "guard")
        an.figures(c, figs, FIRE, (0, 300, 1080, 1300), alpha=160)
        with cam(1.0):
            S.campfire(c, 480, 1190, 0.5, t, get(an, "sp25", sparks_list))
        vig(an, c, 160)

    def two(lt_, d_, ask=0.0, bless=0.0, k0=1):
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (mix(-30, 60, ask), mix(-262, -360, ask)),
              "rhand_kind": "open" if ask > 0.3 else "fist", "head": 4 + math.sin(t * 0.5) + 6 * bless,
              "jaw": jaw(an, "ROSTAM", t, 7), "lean": 3 * ask + 4 * bless, "wind": 0.6}
        PK = {"hand": (mix(40, 150, bless), mix(-262, -420, bless)), "hand_kind": "open", "rhand": (-30, -262),
              "head": 2 + math.sin(t * 0.6) - 3 * bless, "jaw": jaw(an, "KAVUS", t, 8), "wind": 0.5}
        tent_two(an, c, t, lt_, d_, "rt253b" + str(k0), PR, PK)

    def ask():
        lt2 = lt - c1
        two(lt2, c2 - c1 + 0.4, sstep(L[1][0], L[1][0] + 0.6, lt) * (1 - sstep(L[1][1], L[1][1] + 0.6, lt)), 0.0, 1)

    def rclose():
        lt3 = lt - c2
        PR = {"hand_kind": "oxmace", "hand": (110, -330), "mace": 10, "rhand": (-30, -262), "head": 2 + math.sin(t * 0.5),
              "jaw": jaw(an, "ROSTAM", t, 7), "wind": 0.6}
        single(an, c, t, lt3, c3 - c2 + 0.4, "rt253c", lambda an_, c_, t_, cam_, k_: royal_tent(an_, c_, t_, cam_, k_),
               [(380, 1470, 1.75, 1, PR, "rostam", "")], FIRE, 0.06, (440, 640))

    def bless():
        lt4 = lt - c3
        two(lt4, dur - c3, 0.0, sstep(L[4][0] + 1.2, L[4][0] + 2.0, lt), 2)

    cuts(c, lt, [(0.0, wide), (c1, ask), (c2, rclose), (c3, bless)], 0.4)


# ================================================================== S04 the disguise
def p25_s04(an, c, t):
    """By the fire, close: 'He took off his helmet and his tiger skin...' (he lifts off the helmet) -- '...and put on the
    clothes of a Turk.' (fur cap, long robe, cloak) -- he turns to the enemy's fires: 'Tonight, no one will know Rostam.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(3)]
    focus = (560, 660)
    zoom = 1.0 + 0.07 * ease(lt / dur)
    cam = Cam(c, focus, zoom)
    T24.camp_night(an, c, t, cam, "cn254", 1080, 760, 940)
    with cam(1.0):
        S.glow(c, 1080, 1250, 700, (255, 150, 70), 120 * flick(t))
    lift = sstep(L[0][0], L[0][0] + 0.7, lt) * (1 - sstep(L[0][0] + 1.5, L[0][0] + 2.2, lt))
    u1 = sstep(L[0][0] + 0.9, L[0][0] + 1.7, lt)
    wrap = sstep(L[1][0], L[1][0] + 0.6, lt) * (1 - sstep(L[1][1] + 0.1, L[1][1] + 0.7, lt))
    u2 = sstep(L[1][0] + 0.3, L[1][0] + 1.3, lt)
    resolve = sstep(L[2][0], L[2][0] + 0.7, lt)
    P_ = {"hand": (mix(40, 60, lift) + mix(0, 30, wrap), mix(-262, -540, lift) - 110 * wrap), "hand_kind": "open" if lift > 0.3 else "fist",
          "rhand": (mix(-30, 30, lift), mix(-262, -540, lift)), "rhand_kind": "open" if lift > 0.3 else "fist",
          "head": 8 * (1 - resolve) - 2 * resolve + math.sin(t * 0.5), "jaw": jaw(an, "ROSTAM", t, 6), "wind": 0.7}

    def draw(look):
        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 620, 1470, 1.6, -1, P_, t, look)
        return lambda: an.figures(c, figs, FIRE, (0, 0, 1080, 1600), alpha=160)

    if lt < L[1][0]:
        xfade(c, u1, draw("rostam"), draw("rostam_bare"))
    else:
        xfade(c, u2, draw("rostam_bare"), draw(ROSTAM_TURK))
    vig(an, c, 165)


# ================================================================== S05 across the field
def p25_s05(an, c, t):
    """'Alone, in the dark, he crossed the field between the two armies.' (wide: a small figure walking left toward the
    enemy's fires) -- 'Turanian guards sat by their fires.' -- a guard: 'They say the king of Iran has brought his whole
    army.' -- another: 'Let them come. Tomorrow, Sohrab will scatter them like dust.' (Rostam passes on the rise behind
    them, stops to listen) -- 'In his disguise, no one looked twice at one more Turk in the night.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(5)]
    c1 = L[1][0] - 0.3

    def wide():
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        T24.camp_night(an, c, t, cam, "cn255", 1000, 780, 960)
        u = clamp(lt / (c1 + 0.4))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(980, 520, u), 1012, 0.42, -1, {"mode": "walk", "phase": lt * 4.4, "stride": 18, "wind": 0.6}, t, ROSTAM_TURK)
        an.figures(c, figs, MOON, (0, 400, 1080, 1200), alpha=160)
        vig(an, c, 160)

    def guards():
        lt2 = lt - c1
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        guards_fire(an, c, t, cam, "gf255", 630, 1090)
        t_in, t_stop, t_go = c1 + 0.2, L[2][0] + 0.2, L[4][0] + 0.4
        if lt < t_stop:
            rxx = mix(1180, 600, ease(clamp((lt - t_in) / (t_stop - t_in))))
            walking = True
        elif lt < t_go:
            rxx, walking = 600, False
        else:
            rxx, walking = mix(600, -160, clamp((lt - t_go) / 4.0)), True
        listen = sstep(L[2][0] + 0.3, L[2][0] + 1.0, lt) * (1 - sstep(t_go - 0.3, t_go, lt))

        def far(cc):
            with Cam(cc, focus, zoom)(0.5):
                person(cc, rxx, 632, 0.36, -1,
                       {"mode": "walk" if walking else "stand", "phase": lt * 4.4, "stride": 18, "head": 8 * listen, "wind": 0.6},
                       t, ROSTAM_TURK)
        an.figures(c, far, MOON, (0, 300, 1080, 900), alpha=170)
        PA = {"hand": (mix(80, 140, sstep(L[2][0], L[2][0] + 0.4, lt)), -330), "hand_kind": "open", "rhand_kind": "spear",
              "rhand": (-10, -300), "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "GUARD", t, 8)}
        PB = {"hand": (100, -300 - 120 * sstep(L[3][0] + 0.8, L[3][0] + 1.3, lt) * (1 - sstep(L[3][1], L[3][1] + 0.5, lt))),
              "hand_kind": "fist", "rhand_kind": "spear", "rhand": (-10, -300), "head": 2 + math.sin(t * 0.7) - 4 * sstep(L[3][0], L[3][0] + 0.5, lt),
              "jaw": jaw(an, "RIDER", t, 9)}

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                seated(cc, 300, 1090, 1.08, 1, PA, t, "warrior_tu")
                seated(cc, 830, 1090, 1.08, -1, PB, t, "rider")
        an.figures(c, figs, FIRE, (0, 400, 1080, 1300), alpha=175)
        with cam(1.0):
            S.campfire(c, 560, 1100, 0.8, t, get(an, "sp25", sparks_list))
        vig(an, c, 160)

    cuts(c, lt, [(0.0, wide), (c1, guards)], 0.45)


# ================================================================== S06 the fortress, the broken gate
def p25_s06(an, c, t):
    """'In the White Fortress, Sohrab was holding a feast.' (the fortress on its hill under the moon, its windows lit;
    Rostam in the foreground looking up at it) -- 'Its gate still lay broken, where Sohrab's mace had smashed it.' (the
    gate at night: no doors, splintered planks, the court glowing inside; Rostam walks up and slips in)"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(2)]
    c1 = L[1][0] - 0.3

    def fortress():
        focus = (560, 700)
        zoom = 1.0 + 0.06 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        white_fortress(an, c, t, cam, "wf256")
        with cam(0.5):
            S.glow(c, 620, 600, 420, (255, 170, 90), 70 * flick(t, 3.0))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 190, 1470, 1.5, 1, {"hand": (40, -262), "rhand": (-30, -262), "head": -6 + math.sin(t * 0.5), "wind": 0.8},
                       t, ROSTAM_TURK)
        an.figures(c, figs, MOON, (0, 0, 1080, 1600), alpha=150)
        vig(an, c, 160)

    def gate():
        lt2 = lt - c1
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt2 / (dur - c1))
        cam = Cam(c, focus, zoom)
        night_gate(an, c, t, cam, "ng256")
        u = clamp(lt2 / (dur - c1 - 0.2))
        x = mix(1150, 545, ease(u))

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, x, 1004, 0.64, -1, {"mode": "walk" if u < 1 else "stand", "phase": lt * 4.0, "stride": 16, "head": 2,
                                                "wind": 0.6}, t, ROSTAM_TURK)
        an.figures(c, figs, FIRE, (0, 300, 1080, 1200), alpha=160)
        vig(an, c, 160)

    cuts(c, lt, [(0.0, fortress), (c1, gate)], 0.45)


# ================================================================== S07 inside: the feast
def p25_s07(an, c, t):
    """'Rostam slipped inside and hid in the shadows.' (the dark court: Rostam by the wall, the lit feast seen through the
    hall's doorway) -- the feast wide: Hooman stands with his cup: 'To Sohrab! May his sword never grow tired!' -- Sohrab
    raises his: 'Drink, my friends! Tomorrow we will meet the heroes of Iran.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(3)]
    c1 = L[1][0] - 0.3

    def hide():
        u = clamp(lt / 2.6)
        PR = {"mode": "walk" if u < 1 else "stand", "phase": lt * 3.6, "stride": 14, "head": 4 + math.sin(t * 0.5),
              "hand": (40, -262), "rhand": (-30, -262), "wind": 0.4}
        peek(an, c, t, lt, c1 + 0.4, "pk257", PR, pose_s(t, cup=0.5 + 0.5 * math.sin(t * 0.8)), pose_z(t), pose_h(t), pose_b(t),
             rx=mix(-150, 200, ease(u)))

    def feast():
        lt2 = lt - c1
        toast = sstep(L[1][0], L[1][0] + 0.6, lt) * (1 - sstep(L[2][1], L[2][1] + 0.6, lt))
        cup = sstep(L[2][0], L[2][0] + 0.6, lt)
        feast_wide(an, c, t, lt2, dur - c1, "fh257",
                   pose_s(t, jaw(an, "SOHRAB", t, 8), cup, 0.6 * cup), pose_z(t),
                   pose_h(t, jaw(an, "HOOMAN", t, 8), toast), pose_b(t, cup), 0.05)

    cuts(c, lt, [(0.0, hide), (c1, feast)], 0.4)


# ================================================================== S08 Rostam watches
def p25_s08(an, c, t):
    """Rostam close in the dark: 'So that is the young Turk...' -- what he sees: Sohrab on his throne, laughing, his cup
    raised: 'Look at those shoulders, those arms... He is only a boy, and he is as tall as a cypress.' -- a pale shadow of
    old Sam rises behind him: 'It is as if Sam himself has come back to life.'"""
    lt, dur = loc(an, "S08", t)
    L = [LN(P, "S08", k) for k in range(3)]
    c1 = L[1][0] - 0.3

    def rostam():
        PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 2 + math.sin(t * 0.4), "jaw": jaw(an, "ROSTAM", t, 5), "wind": 0.3}
        rostam_dark(an, c, t, lt, c1 + 0.4, "rd258", PR)

    def sohrab():
        lt2 = lt - c1
        cup = 0.5 + 0.5 * math.sin(lt2 * 0.9)
        laugh = 0.5 + 0.5 * math.sin(lt2 * 2.3)
        sohrab_throne(an, c, t, lt2, dur - c1, "st258", pose_s(t, 4 * max(0.0, math.sin(t * 6)) * laugh, cup, laugh * 0.6),
                      0.07, vision=sstep(L[2][0] - 0.2, L[2][0] + 1.2, lt))

    cuts(c, lt, [(0.0, rostam), (c1, sohrab)], 0.4)


# ================================================================== S09 Zhendeh Razm
def p25_s09(an, c, t):
    """'Beside Sohrab sat Zhendeh Razm, his mother's brother.' (the feast, closer on the two) -- 'Tahmineh had sent him
    with her son for one reason.' -- 'He had seen Rostam once, at the feast in Samangan.' (Rostam's shadow on the wall
    behind them, a memory) -- Zhendeh Razm leans in: 'If Rostam is in that army... I will know him.' -- 'Then tomorrow,
    Uncle... you will show me my father.'"""
    lt, dur = loc(an, "S09", t)
    L = [LN(P, "S09", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[3][0] - 0.3

    def wide():
        feast_wide(an, c, t, lt, c1 + 0.4, "fh259", pose_s(t, turn=1.0), pose_z(t, look=0.0), pose_h(t), pose_b(t), 0.06,
                   (720, 640), 0.32)

    def memory():
        lt2 = lt - c1
        mem = sstep(L[2][0] - 0.2, L[2][0] + 0.8, lt) * (1 - sstep(L[2][1] + 0.2, L[2][1] + 0.9, lt))
        PS = {"hand": (70, -290), "hand_kind": "cup", "rhand": (40, -270), "head": 2 + math.sin(t * 0.5), "lean": 2}
        PZ = {"hand": (80, -290), "hand_kind": "cup", "rhand": (40, -270), "head": 2 + math.sin(t * 0.6) - 4 * mem, "seed": 2.0}
        uncle_two(an, c, t, lt2, c2 - c1 + 0.4, "fh259b", PS, PZ, 0.05, memory=mem)

    def talk():
        lt3 = lt - c2
        lean = sstep(L[3][0], L[3][0] + 0.8, lt)
        PS = {"hand": (70, -290), "hand_kind": "cup", "rhand": (40, -270),
              "head": 4 + 2 * math.sin(t * 0.5) - 4 * sstep(L[4][0], L[4][0] + 0.8, lt), "jaw": jaw(an, "SOHRAB", t, 8), "lean": 3}
        PZ = {"hand": (mix(80, 130, lean), mix(-290, -350, lean)), "hand_kind": "open", "rhand": (40, -270),
              "head": 4 + math.sin(t * 0.6), "jaw": jaw(an, "ZHENDEH", t, 8), "lean": 4 * lean, "seed": 2.0}
        uncle_two(an, c, t, lt3, dur - c2, "fh259c", PS, PZ, 0.08, zoom0=0.04)

    cuts(c, lt, [(0.0, wide), (c1, memory), (c2, talk)], 0.4)


# ================================================================== S10 + END into the dark
def p25_s10(an, c, t):
    """'Zhendeh Razm rose from the feast and stepped out into the dark...' (he comes out of the lit doorway into the dark
    court) -- '...just where Rostam was hiding.' (he stops and peers into the dark; Rostam, at the left, does not move)"""
    lt = t - an.start["S10"]
    dur = an.end["END"] - an.start["S10"]
    L = [LN(P, "S10", k) for k in range(2)]
    t0, t1 = 0.6, L[1][0] + 1.4
    u = clamp((lt - t0) / (t1 - t0))
    zx = mix(820, 590, ease(u))
    peer = sstep(L[1][0] + 1.0, L[1][0] + 1.8, lt)
    PZ = {"mode": "walk" if 0 < u < 1 else "stand", "phase": lt * 3.6, "stride": 14, "head": -2 + 6 * peer + math.sin(t * 0.7),
          "hand": (mix(40, 120, peer), mix(-262, -330, peer)), "hand_kind": "open", "rhand": (-30, -262), "lean": 4 * peer,
          "wind": 0.4}
    PR = {"hand": (40, -262), "rhand": (-30, -262), "head": 4 + math.sin(t * 0.4), "wind": 0.3}
    court_door(an, c, t, lt, dur, "cd2510", PR, PZ, zx, True, zk=0.07, PS=pose_s(t))


P25 = {"S01": p25_s01, "TITLE": p25_s01, "S02": p25_s02, "S03": p25_s03, "S04": p25_s04, "S05": p25_s05,
       "S06": p25_s06, "S07": p25_s07, "S08": p25_s08, "S09": p25_s09, "S10": p25_s10, "END": p25_s10}
SHIFT25 = {}

register(P25, SHIFT25)
