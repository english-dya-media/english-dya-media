"""Part 3 · The Spring — 2D cartoon. Timing matches khosrow/p03_audio.py
(scene starts s1 0, s2 6.6, s3 11.2, s4 36.0, s5 66.6, s6 98.2; end card 130.2; total 135.4).
The spring is modest: Shirin, fully dressed, washes the dust of the road from her face and hands at the pool; Khosrow sees her from far away
and looks away. Hormoz's death is only told by a messenger."""
import math, random
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, horse, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, rider, lw_for, Glow
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, seated, feet_ik, hand_at, birds, walk_shadow, SoftLight, wash, king_on_throne, court, HALL_KING
from p02_scenes import (kbgc, meadow, shadow, Petals, shirin_close, shapur_close, lady_close, on_shabdiz, shabdiz, mounted2, dust_trail,
                        KHOSROW_HORSE, KHOSROW_FAR, SHAPUR_HORSE, MORNING, SUN_MORNING, TREEL, DAWNK, SUN_DAWNK, SUNRISE)
import p03_audio as AU

DAYV = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))      # the valley by day
SUN_V = (900, 300, 900, (0.08, 0.07, 0.04))
HALLDAY = dict(rim=(5, -2), rim_col=(1.0, 0.85, 0.6), ramp=(0, W, 0.92, 1.05), ambient=(1.0, 0.97, 0.93))
SUNBEAM = (900, 400, 900, (0.10, 0.07, 0.03))
CANDLE = dict(point=(820, 1060, 950, 0.5, 1.15, (1.0, 0.55, 0.25)), rim_point=(820, 6), rim_col=(1.0, 0.65, 0.3))
DUSKM = dict(rim=(-5, -2), rim_col=(1.0, 0.7, 0.5), rim_str=0.9, ramp=(0, W, 1.06, 0.88), ambient=(0.95, 0.86, 0.86))
SUN_DUSK = (150, 1080, 900, (0.12, 0.06, 0.04))
DAYK = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))
SUN_DAYK = (860, 300, 900, (0.08, 0.07, 0.04))
ARMDAY = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


def valley(blur=0):
    return kbgc("spring_day", lambda: kbg.spring("day"), blur)


def pool(blur=0):
    return kbgc("spring_close", kbg.spring_close, blur)


def madain(pal, blur=0):
    return kbgc(f"madain_{pal}", lambda: kbg.madain(pal), blur)


def armday(blur=0, tall=False):
    if blur:
        return kbgc("armenia_day", lambda: kbg.armenia("day"), blur)
    return meadow("day", tall=tall)


def khosrow_riding(t, lines, seed, x=440, gait="walk", sc=2.4, neck_y=980, look=0.0, **kw):
    """Khosrow on his white horse, close: the rider's head and shoulders, the horse's neck and head reaching to the right"""
    base = dict(turn=0.35, gx=0.7, gy=0.0, brow=0.5, furrow=0.2, smile=0.0, armL="forward", armR="forward", wind=0.8)
    base.update(kw)
    q = tp(list(lines), t, seed, **base) if lines is not None else P(**base)
    q["legs"] = "none"
    y = neck_y + (404 + 330 * 0.31 * KHOSROW["bs"]) * sc
    return mounted2(KHOSROW, q, t, x, y, sc, gait=gait, seed=seed, far_col=KHOSROW_FAR, **KHOSROW_HORSE)


def maid_close(t, lines, seed, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.0, brow=0.5, furrow=-0.2, smile=0.3, armL="chest", armR="relaxed", wind=0.3)
    base.update(kw)
    return at_neck(MAID, tp(list(lines), t, seed, **base), t, 540, 990, 0.98)


def banu_close(t, lines, seed, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.0, brow=0.4, furrow=-0.2, smile=0.4, armL="relaxed", armR="relaxed", wind=0.3)
    base.update(kw)
    return at_neck(MAHIN_BANU, tp(list(lines), t, seed, **base), t, 540, 990, 0.98)


def khosrow_close(t, lines, seed, S=None, x=540, y=1000, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.05, smile=0.1, brow=0.5, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(S or KHOSROW, tp(list(lines), t, seed, **base), t, x, y, 1.05)


class Drops:
    """drops of water flung up from cupped hands at pos(t) at the given times (screen space)"""
    def __init__(self, times, pos, seed=0, n=16):
        r = random.Random(seed)
        self.times, self.pos = times, pos
        self.p = [(r.uniform(-2.4, -0.7), r.uniform(120, 300), r.uniform(1.6, 3.6), r.uniform(0.35, 0.7)) for _ in range(n)]

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        for t0 in self.times:
            age = t - t0
            if 0 <= age < 0.8:
                x0, y0 = self.pos(t0)
                for ang, v, sz, life in self.p:
                    if age < life:
                        x = x0 + math.cos(ang) * v * age
                        y = y0 + math.sin(ang) * v * age + 500 * age * age
                        a = int(220 * (1 - age / life))
                        d.ellipse((x - sz, y - sz, x + sz, y + sz), fill=(220, 240, 255, a))


# ================================================================ S1 the hook (0-6.6): the spring
SH_POOL = (560, kbg.SPRING_EDGE, 0.6)        # Shirin kneeling on the bank in spring_close (x, floor, scale)
SHAB_CLOSE = (-170, kbg.SPRING_EDGE + 10, 1.45)  # Shabdiz standing behind her at the left, head low to the water (x, feet, scale)


def shirin_at_pool(t, wash_t=(), lines=(), seed=0, look_up=0.0, look_left=0.0, rise=0.0, **kw):
    """Shirin kneeling on the bank, washing the road's dust from her face with water from the pool; look_up 0..1 turns her eyes to the hill"""
    x, fl, s = SH_POOL
    hands = 0.0
    for w in wash_t:
        if w - 0.5 < t < w + 0.6:
            hands = max(hands, ease((t - (w - 0.5)) / 0.35) * (1 - ease((t - (w + 0.2)) / 0.4)))
    down = (40, 470); face = (30, 40)
    armR = ("ik", lerp(-down[0], -face[0], hands), lerp(down[1], face[1], hands), "auto")
    armL = ("ik", lerp(down[0], face[0], hands), lerp(down[1], face[1], hands), "auto")
    base = dict(legs="sit", turn=0.25 - 0.55 * look_left, gx=0.3 - 0.9 * look_left - 0.2 * look_up, gy=0.5 - 0.95 * look_up,
                brow=0.3 + 0.6 * look_up, furrow=-0.2, smile=0.2, armR=armR, armL=armL, wind=0.4,
                blink=1.0 if hands > 0.6 else 0.0)
    base.update(kw)
    q = tp(list(lines), t, seed, **base)
    if hands > 0.6:
        q["blink"] = 1.0
    return seated(SHIRIN, q, t, x, fl, s)


def shabdiz_drinking(t, x=None, y=None, s=None):
    x0, y0, s0 = SHAB_CLOSE
    x = x0 if x is None else x; y = y0 if y is None else y; s = s0 if s is None else s
    c = Ctx(lw_for(s))
    hd = 0.85 + 0.15 * math.sin(t * 1.4)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">{shabdiz(c, t, head_down=hd)}</g>'


def s1():
    pc = pool()
    x, fl, s = SH_POOL
    camA = cam_push(1.0, 1.05, 560, 950, 2.6)
    wash_t = (0.9,)
    face_pt = lambda t0: cam_xy(camA, t0, x + 20 * s, fl - 575 * SHIRIN["bs"] * s - 120 * s)

    def midA(t):
        return shabdiz_drinking(t) + shirin_at_pool(t, wash_t, seed=1, look_up=ease((t - 1.8) / 0.6))
    A = Shot(2.6, pc, midA, cam=camA, light=DAYV, sun=SUN_V, bloom=0.6, fade_in=0.4, fx=[Drops(wash_t, face_pt, 101), Petals(10, 102)])
    LB = L(2.6, "p3s4d")
    B = Shot(4.0, valley(7), lambda t: khosrow_riding(t, LB, 11, gait="walk", gx=0.85, gy=0.25, brow=0.9, furrow=-0.3, smile=0.15),
             cam=cam_push(1.0, 1.04, 520, 860, 4.0), light=DAYV, sun=SUN_V, fade_out=0.5, fx=[Petals(10, 103)])
    return [A, B]


# ================================================================ S2 title (6.6-11.2): the valley and the spring
def s2():
    return [Shot(4.6, valley(), lambda t: birds(t, 950, 480, n=5, s=0.8), cam=cam_push(1.0, 1.05, 600, 1100, 4.6), light=DAYV, sun=SUN_V,
                 bloom=0.7, fade_in=0.4, fade_out=0.5, fx=[Motes(30, 201, (255, 244, 220), (0, 700, W, 1600), (-8, -4), amax=70)])]


# ================================================================ S3 Mada'in: the lie, the counsel, the departure (11.2-36.0)
def s3():
    hall = kbgc("palace_hall", zbg.palace_hall)
    hallb = kbgc("palace_hall", zbg.palace_hall, 8)
    close = kbgc("palace_hall_close", zbg.palace_hall_close)

    # A: the throne hall: two courtiers bend to the king's ear (narration)
    camA = cam_push(1.0, 1.12, 540, 1000, 5.2)

    def midA(t):
        lean = 0.5 + 0.5 * math.sin(t * 1.3)
        o = king_on_throne(t, 31, gx=-0.5, gy=0.2, furrow=0.6 + 0.3 * ease((t - 2.5) / 1.0), brow=-0.1)
        for k, (xx, yy, ss, side) in enumerate(((400, 1080, 0.34, 1), (680, 1086, 0.34, -1))):
            q = P(turn=0.45 * side, gx=0.8 * side, gy=-0.1, smile=0.35, furrow=0.6, brow=0.2, nod=6 * lean, tilt=4 * side * lean,
                  armL="chest" if side > 0 else ("ik", -40, 0, "auto"), armR=("ik", 40, 0, "auto") if side > 0 else "chest", wind=0.2, blink=blink_at(t, 32 + k),
                  mouth_o=0.3 * max(0.0, math.sin(t * 7 + k)) if (k == 0) == (int(t) % 2 == 0) else 0.0)
            o += at_feet(COURTIER, q, t, xx, yy, ss)
        return o + court(t, 40)
    A = Shot(5.2, hall, midA, cam=camA, light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_in=0.4,
             fx=[Motes(40, 301, (255, 240, 210), (200, 300, 900, 1500), (8, 14), amax=70)])

    # B: a courtier close, slyly: "My king… the prince wants your throne!"
    LB = L(16.4, "p3s3b")
    B = Shot(2.6, hallb, lambda t: at_neck(COURTIER, tp(LB, t, 33, turn=0.3, gx=0.75, gy=-0.1, smile=0.3, furrow=0.7, brow=-0.1, armL="relaxed",
                                                         armR=("ik", 30, 20, "auto"), openR=True, wind=0.2), t, 560, 980, 1.0),
             cam=cam_push(1.0, 1.04, 540, 860, 2.6), light=HALLDAY, sun=SUNBEAM)

    # C: King Hormoz close, angry: "My own son? Bring him to me!"
    LC = L(19.0, "p3s3c")

    def midC(t):
        q = tp(LC, t, 34, legs="sit", turn=0.2, gx=0.6, gy=0.0, furrow=1.0, brow=-0.3, armL="relaxed", armR="point" if t > 1.2 else "relaxed",
               cloak_len=0.6)
        return at_neck(HORMOZ, q, t, 500, 1040, 1.3)
    C = Shot(3.0, close, midC, cam=cam_push(1.0, 1.06, 500, 820, 3.0), light=HALLDAY, sun=SUNBEAM, fade_out=0.4)

    # D: that night, the old counsellor comes to Khosrow with a lamp: "Prince, your father is angry. Leave the city tonight."
    room = kbgc("bedroom", bgs.bedroom)
    LD = L(22.0, "p3s3d")

    def midD(t):
        cq = tp(LD, t, 35, turn=0.35, gx=0.75, gy=0.0, brow=0.6, furrow=0.5, sad=0.2, armR="hold_lantern", propR="lantern",
                armL="offer" if 1.0 < t < 3.6 else "relaxed", openL=True, wind=0.2)
        kq = P(turn=-0.35, gx=-0.75, gy=0.05, brow=0.7 - 0.3 * ease((t - 2.6) / 0.6), furrow=0.3 + 0.4 * ease((t - 2.6) / 0.6), sad=0.3,
               armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, 36), breathe=math.sin(t * 2))
        return (shadow(330, 1700, 0.64, col="#120a06", a=0.3) + at_feet(COUNSELLOR, cq, t, 330, 1700, 0.64)
                + shadow(760, 1710, 0.66, col="#120a06", a=0.3) + at_feet(KHOSROW_NIGHT, kq, t, 760, 1710, 0.66))
    lan = lambda t: (330 - 0.64 * 150, 1700 - 0.64 * 760)
    D = Shot(5.4, room, midD, cam=cam_push(1.0, 1.05, 560, 1000, 5.4), light=CANDLE, grade="fire", bloom=0.6, fade_in=0.5,
             fx=[Glow(lan, 170, (255, 190, 110), 0.45)])

    # E: Khosrow close by lamplight: "Then I'll go to Armenia… to Shirin."
    LE = L(27.4, "p3s3e")
    roomb = kbgc("bedroom", bgs.bedroom, 8)
    E = Shot(3.0, roomb, lambda t: khosrow_close(t, LE, 37, S=KHOSROW_NIGHT, gx=0.2, gy=-0.2, brow=0.5, furrow=0.2, smile=0.25 * ease((t - 1.2) / 0.6)),
             cam=cam_push(1.0, 1.04, 540, 880, 3.0), light=dict(CANDLE, rim_point=(1000, 6)), grade="fire", fade_out=0.4)

    # F: at dusk in the palace forecourt, ready to ride, he speaks to a maid and a guard: "If a girl comes here on a black horse… take care
    # of her." They bow.
    md = madain("dusk", 7)
    LF = L(30.4, "p3s3f")

    def midF(t):
        bow = ease((t - 4.2) / 0.5)
        kq = tp(LF, t, 38, turn=-0.35, gx=-0.75, gy=0.0, brow=0.6, furrow=0.1, smile=0.2, armL="relaxed", armR="offer" if 0.6 < t < 3.6 else "relaxed",
                openR=True, wind=0.6)
        mq = P(turn=0.35, gx=0.75, gy=0.1 + 0.4 * bow, nod=12 * bow, brow=0.5, smile=0.2, armL="chest", armR="relaxed", wind=0.4,
               blink=blink_at(t, 39), breathe=math.sin(t * 2))
        gq = P(turn=0.4, gx=0.8, gy=0.1 + 0.4 * bow, nod=12 * bow, brow=0.3, furrow=0.3, armR=("ik", -150, 260), propR="spear", armL="chest",
               wind=0.4, blink=blink_at(t, 40), breathe=math.sin(t * 2 + 1))
        return (at_feet(GUARD, gq, t, 180, 1680, 0.6) + at_feet(MAID, mq, t, 400, 1700, 0.62)
                + at_feet(KHOSROW, kq, t, 790, 1720, 0.66))
    F = Shot(5.6, md, midF, cam=cam_push(1.0, 1.04, 560, 1000, 5.6), light=DUSKM, sun=SUN_DUSK, bloom=0.6, fade_in=0.3, fade_out=0.6,
             fx=[Motes(30, 302, (255, 220, 190), (0, 300, W, 1500), (6, -3), amax=60)])
    return [A, B, C, D, E, F]


# ================================================================ S4 the spring (36.0-66.6)
V_SHIRIN = (560, 1262, 0.26)        # Shirin kneeling at the pool's front edge in the wide (x, floor, scale)
V_SHAB = (380, 1296, 0.8)           # Shabdiz by the pool in the wide (x, feet, horse scale)


def road_at(u):
    pts = kbg.SPRING_PATH
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    d = u * sum(seg)
    for i, l in enumerate(seg):
        if d <= l:
            f = d / l
            return lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
        d -= l
    return pts[-1]


def s4():
    vb = valley()
    # A: tired and dusty, Shirin rides slowly into the valley and stops by the pool (narration); the view lifted to keep her above the words
    camA = cam_push(1.25, 1.3, 600, 1250, 6.0, 0, 0, -120, -120)

    def midA(t):
        u = ease(t / 4.6)
        x = lerp(1240, 640, u)
        gait = "walk" if t < 4.6 else "stand"
        q = P(turn=-0.4, gx=-0.8, gy=0.1, sad=0.35, brow=0.5, furrow=-0.2, armL="forward", armR="forward", wind=0.5, blink=blink_at(t, 41), legs="none")
        return shadow(x, 1300, 0.8 * 0.31) + on_shabdiz_flip(SHIRIN, q, t, x, 1300, 0.8, gait=gait, seed=2)
    A = Shot(6.0, vb, midA, cam=camA, bg_par=1.0, light=DAYV, sun=SUN_V, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 401, (255, 244, 220), (0, 600, W, 1500), (6, -3), amax=60)])

    # B: at the pool: she kneels on the bank, Shabdiz drinks; she splashes water on her face: "Rest, Shabdiz. Drink… we're almost there."
    pc = pool()
    LB = L(42.0, "p3s4b")
    x, fl, s = SH_POOL
    camB = cam_push(1.0, 1.04, 520, 960, 4.6)
    wash_b = (0.5, 4.0)
    face_b = lambda t0: cam_xy(camB, t0, x + 20 * s, fl - 575 * SHIRIN["bs"] * s - 120 * s)

    def midB(t):
        return shabdiz_drinking(t) + shirin_at_pool(t, wash_b, LB, 42, look_left=ease((t - 0.9) / 0.4) * (1 - ease((t - 3.6) / 0.4)), smile=0.35)
    B = Shot(4.6, pc, midB, cam=camB, light=DAYV, sun=SUN_V, bloom=0.6, fx=[Drops(wash_b, face_b, 402), Petals(10, 403)])

    # C: high on the road, a young rider comes down the hill; far below, the girl by the pool (narration)
    camC = cam_push(1.15, 1.18, 400, 1000, 4.4, 0, 0, -130, -130)

    def midC(t):
        u = 0.02 + 0.2 * ease(t / 4.4)
        rx, ry = road_at(u)
        sc = 0.18 + 0.12 * (u / 0.22)
        q = P(turn=0.4, gx=0.8, gy=0.2, brow=0.6, armL="forward", armR="forward", wind=0.6, blink=0.0, legs="none")
        sx, sfl, ss = V_SHIRIN
        sq = P(legs="sit", turn=0.3, gx=0.4, gy=0.4, armL="relaxed", armR="relaxed", wind=0.3, blink=blink_at(t, 44))
        hx, hy, hs = V_SHAB
        c = Ctx(lw_for(hs))
        shab = f'<g transform="translate({hx},{hy}) scale({hs})">{shabdiz(c, t, head_down=0.8 + 0.15 * math.sin(t * 1.4))}</g>'
        return (mounted2(KHOSROW, q, t, rx, ry, sc, gait="walk", seed=4, far_col=KHOSROW_FAR, **KHOSROW_HORSE)
                + shab + seated(SHIRIN, sq, t, sx, sfl, ss))
    C = Shot(4.4, vb, midC, cam=camC, bg_par=1.0, light=DAYV, sun=SUN_V, bloom=0.5, fx=[Motes(30, 404, (255, 244, 220), (0, 600, W, 1500), (6, -3), amax=60)])

    # D: Khosrow close, reining in: "Who is she…? She's like the moon in the water."
    LD = L(51.0, "p3s4d")
    D = Shot(3.6, valley(7), lambda t: khosrow_riding(t, LD, 45, gait="stand", gx=0.85, gy=0.3, brow=0.9, furrow=-0.3, smile=0.2 * ease((t - 1.6) / 0.6)),
             cam=cam_push(1.0, 1.05, 520, 860, 3.6), light=DAYV, sun=SUN_V, fx=[Petals(10, 405)])

    # E1: Shirin looks up from the water: their eyes meet (narration)
    E1 = Shot(2.2, pc, lambda t: shabdiz_drinking(t + 4.6) + shirin_at_pool(t + 4.6, (), seed=46, look_up=ease(t / 0.5), smile=0.0, sad=0.0),
              cam=cam_push(1.08, 1.16, 560, 900, 2.2), light=DAYV, sun=SUN_V, bloom=0.6, fx=[Petals(8, 406)])
    # E2: Khosrow close: he looks away, as a stranger should
    E2 = Shot(2.2, valley(7), lambda t: khosrow_riding(t, None, 47, gait="stand", gx=0.85 - 1.7 * ease((t - 0.6) / 0.5), gy=0.3 - 0.2 * ease((t - 0.6) / 0.5),
                                                       turn=0.35 - 0.6 * ease((t - 0.6) / 0.5), brow=0.6, furrow=0.0, smile=0.1,
                                                       blink=blink_at(t, 47)),
              cam=cam_push(1.0, 1.03, 520, 860, 2.2), light=DAYV, sun=SUN_V)

    # F1, F2: "A stranger! Quick, Shabdiz… let's go!" — cut closer: she is in the saddle and gallops away out of the valley
    LF = L(59.0, "p3s4f")

    def midF1(t):
        sx, sfl, ss = V_SHIRIN
        q = tp(LF, t, 48, turn=-0.3, gx=-0.8, gy=-0.4, brow=0.9, furrow=-0.3, armL="relaxed", armR="relaxed", wind=0.5)
        hx, hy, hs = V_SHAB
        c = Ctx(lw_for(hs))
        return (f'<g transform="translate({hx},{hy}) scale({hs})">{shabdiz(c, t, head_down=0.3)}</g>'
                + at_feet(SHIRIN, q, t, sx + 40, sfl + 34, ss))
    F1 = Shot(1.2, vb, midF1, cam=cam_push(1.25, 1.27, 600, 1250, 1.2, 0, 0, -120, -120), bg_par=1.0, light=DAYV, sun=SUN_V, bloom=0.5,
              fx=[Motes(30, 407, (255, 244, 220), (0, 600, W, 1500), (6, -3), amax=60)])

    def midF2(t_):
        t = t_ + 1.2
        x = lerp(430, 1330, ease((t_ + 0.5) / 4.2))
        q = tp(LF, t, 48, turn=0.4, gx=0.85, gy=0.0, brow=0.8, furrow=0.0, armL="forward", armR="forward", wind=1.0)
        q["legs"] = "none"
        return dust_trail(t, x - 40, 1300, 0.8) + on_shabdiz(SHIRIN, q, t, x, 1300, 0.8, gait="gallop", seed=5)
    F2 = Shot(3.2, vb, midF2, cam=cam_push(1.6, 1.66, 600, 1250, 3.2, 0, 0, -150, -150), bg_par=1.0, light=DAYV, sun=SUN_V, bloom=0.5,
              fx=[Motes(30, 408, (255, 244, 220), (0, 600, W, 1500), (6, -3), amax=60)])

    # G: Khosrow close: "Wait…! She's gone."
    LG = L(63.4, "p3s4g")
    G = Shot(3.2, valley(7), lambda t: khosrow_riding(t, LG, 49, gait="stand", gx=0.9, gy=0.2, brow=0.9, furrow=-0.2, sad=0.3 * ease((t - 1.2) / 0.6),
                                                      armR="offer" if t < 1.0 else "forward", openR=True),
             cam=cam_push(1.0, 1.04, 520, 860, 3.2), light=DAYV, sun=SUN_V, fade_out=0.6)
    return [A, B, C, D, E1, E2, F1, F2, G]


def on_shabdiz_flip(S, q, t, x, y, s, gait="walk", seed=0):
    """Shirin on Shabdiz riding to the left"""
    rate = {"stand": 0.0, "walk": 4.2, "gallop": 10.5}[gait]
    ph = t * rate + seed
    hb = -18 * math.sin(ph) if gait == "gallop" else 6 * math.sin(t * 1.1 + seed)
    return rider(S, q, t, lambda c: shabdiz(c, t + seed, walk=gait != "stand", phase=ph, head_bob=hb), x, y, s, flip=True)


# ================================================================ S5 two arrivals (66.6-98.2)
def s5():
    # A: Mada'in by day: Shirin rides across the forecourt towards the palace (narration); the view lifted
    camA = cam_push(1.5, 1.52, 540, 1350, 3.4, 0, 0, -285, -285)

    def midA(t):
        u = ease(t / 3.4)
        y = 1560
        s = 0.19 * (y - 1216) / 384
        x = lerp(1250, 700, u)
        q = P(turn=-0.4, gx=-0.8, gy=-0.2, brow=0.6, armL="forward", armR="forward", wind=0.4, blink=blink_at(t, 51), legs="none")
        return on_shabdiz_flip(SHIRIN, q, t, x, y, s / 0.31, gait="walk", seed=6)
    A = Shot(3.4, madain("day"), midA, cam=camA, bg_par=1.0, light=DAYK, sun=SUN_DAYK, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 501, (255, 240, 210), (0, 600, W, 1500), (6, -3), amax=60)])

    mdb = madain("day", 7)
    # B: a maid of the palace, kindly: "Welcome, lady. The prince told us about you… but he has gone away."
    LB = L(70.0, "p3s5b")
    B = Shot(5.2, mdb, lambda t: maid_close(t, LB, 52, sad=0.3 * ease((t - 3.0) / 0.5), smile=0.4 * (1 - ease((t - 3.0) / 0.5))),
             cam=cam_push(1.0, 1.04, 540, 860, 5.2), light=DAYK, sun=SUN_DAYK)
    # C: Shirin close: "Gone? Where?"
    LC = L(75.2, "p3s5c")
    C = Shot(1.8, mdb, lambda t: shirin_close(t, LC, 53, gx=-0.6, brow=0.95, furrow=-0.5, smile=0.0), cam=cam_push(1.0, 1.03, 540, 860, 1.8),
             light=DAYK, sun=SUN_DAYK)
    # D: the maid: "To Armenia."
    LD = L(77.0, "p3s5d")
    D = Shot(1.4, mdb, lambda t: maid_close(t, LD, 54, smile=0.0, sad=0.3), cam=cam_push(1.0, 1.02, 540, 860, 1.4), light=DAYK, sun=SUN_DAYK)
    # E: Shirin close, half laughing, half crying: "To Armenia…? And I came all the way here!"
    LE = L(78.4, "p3s5e")
    E = Shot(4.2, mdb, lambda t: shirin_close(t, LE, 55, gx=-0.3 if t < 1.2 else 0.2, gy=0.0 if t < 1.2 else 0.3, brow=0.8, furrow=-0.5,
                                              sad=0.4 + 0.2 * ease((t - 1.2) / 0.6), smile=0.15, armR="chest" if t > 1.4 else "relaxed"),
             cam=cam_push(1.0, 1.05, 540, 860, 4.2), light=DAYK, sun=SUN_DAYK, fade_out=0.5)

    # F: Armenia: Khosrow rides into Mahin Banu's camp, where she waits by her blue pavilion with her ladies (narration); the view lifted
    camF = cam_push(1.0, 1.04, 540, 1300, 2.8, 0, 0, -300, -300)

    def midF(t):
        u = ease(t / 2.8)
        x = lerp(-330, 300, u)
        q = P(turn=0.4, gx=0.8, gy=0.0, smile=0.2, brow=0.5, armL="forward", armR="forward", wind=0.5, blink=blink_at(t, 56), legs="none")
        o = ""
        for S_, xx, yy, ss, sd in ((LADY_A, 742, 1400, 0.25, 57), (MAHIN_BANU, 838, 1412, 0.265, 58), (LADY_C, 936, 1400, 0.25, 59)):
            o += shadow(xx, yy, ss) + at_feet(S_, P(turn=-0.35, gx=-0.7, gy=0.0, smile=0.4, armL="relaxed", armR="relaxed", wind=0.4,
                                                    blink=blink_at(t, sd), breathe=math.sin(t * 2 + sd)), t, xx, yy, ss)
        return o + shadow(x, 1482, 0.86) + mounted2(KHOSROW, q, t, x, 1480, 0.86, gait="walk", seed=7, far_col=KHOSROW_FAR, **KHOSROW_HORSE)
    F = Shot(2.8, armday(tall=True), midF, cam=camF, bg_par=1.0, light=ARMDAY, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 502, (255, 240, 210), (0, 600, W, 1500), (6, -3), amax=60)])

    armb = armday(7)
    # G: Mahin Banu welcomes him with open hands: "Welcome, Prince of Iran. My home is your home."
    LG = L(85.4, "p3s5g")
    G = Shot(4.8, armb, lambda t: banu_close(t, LG, 60, smile=0.5, armL="offer" if 0.4 < t < 3.6 else "relaxed", armR="offer" if 0.4 < t < 3.6 else "relaxed",
                                             openL=True, openR=True), cam=cam_push(1.0, 1.04, 540, 860, 4.8), light=ARMDAY)
    # H: Khosrow close, bowing a little, then: "Thank you, my queen. But… where is Shirin?"
    LH = L(90.2, "p3s5h")
    H_ = Shot(3.6, armb, lambda t: khosrow_close(t, LH, 61, gx=-0.4, gy=0.0, nod=10 * ease(t / 0.3) * (1 - ease((t - 0.8) / 0.4)), smile=0.3 if t < 1.4 else 0.0,
                                                 brow=0.5 if t < 1.4 else 0.8, furrow=0.0 if t < 1.4 else -0.3, armR="chest" if t < 1.4 else "relaxed",
                                                 turn=-0.25),
              cam=cam_push(1.0, 1.04, 540, 880, 3.6), light=ARMDAY)
    # I: Mahin Banu close, sad: "She rode away on Shabdiz… and nobody knows where."
    LI = L(93.8, "p3s5i")
    I_ = Shot(4.4, armb, lambda t: banu_close(t, LI, 62, smile=0.0, sad=0.6, brow=0.7, furrow=-0.4, gx=-0.4, gy=0.2 if t > 2.0 else 0.0, armL="chest"),
              cam=cam_push(1.0, 1.05, 540, 860, 4.4), light=ARMDAY, fade_out=0.5)
    return [A, B, C, D, E, F, G, H_, I_]


# ================================================================ S6 the news (98.2-135.4, end card 130.2)
def s6():
    armb = armday(7)
    # A: Shapur runs in, out of breath, laughing: "My prince! The girl at the spring… was Shirin!"
    LA = L(98.2, "p3s6a")

    def midA(t):
        u = ease(t / 1.0)
        x = lerp(160, 540, u)
        q = tp(LA, t, 71, legs="walk" if t < 1.0 else "stand", phase=t * 7, turn=0.25, gx=0.6, gy=0.0, smile=0.6, brow=0.9, furrow=-0.3,
               armL="offer" if t > 1.4 else "relaxed", openL=True, armR="relaxed", wind=0.8)
        return at_neck(SHAPUR, q, t, x, 960 + 8 * math.sin(t * 9) * (1 - u), 1.0)
    A = Shot(4.6, armb, midA, cam=cam_push(1.0, 1.04, 540, 860, 4.6), light=ARMDAY, fade_in=0.3)
    # B: Khosrow close: "Shirin?! And I let her go…"
    LB = L(102.8, "p3s6b")
    B = Shot(2.4, armb, lambda t: khosrow_close(t, LB, 72, gx=-0.6, brow=0.95, furrow=-0.5, sad=0.4 * ease((t - 0.8) / 0.5), smile=0.0,
                                                armR="chest" if t > 0.9 else "relaxed", turn=-0.25),
             cam=cam_push(1.0, 1.04, 540, 880, 2.4), light=ARMDAY)
    # C: Shapur: "She's in Mada'in now… in your palace."
    LC = L(105.2, "p3s6c")
    C = Shot(3.4, armb, lambda t: shapur_close(t, LC, 73, smile=0.45, brow=0.6, gx=0.6, armL="offer" if 0.3 < t < 2.4 else "relaxed", openL=True),
             cam=cam_push(1.0, 1.04, 540, 860, 3.4), light=ARMDAY)
    # D: Khosrow close, decided: "Then bring her back to me, Shapur. Go!"
    LD = L(108.6, "p3s6d")
    D = Shot(3.6, armb, lambda t: khosrow_close(t, LD, 74, gx=-0.6, brow=0.6, furrow=0.4, smile=0.2, armR="point" if t > 2.4 else "relaxed",
                                                turn=-0.25),
             cam=cam_push(1.0, 1.04, 540, 880, 3.6), light=ARMDAY, fade_out=0.3)

    # E1: a messenger gallops into the camp in a cloud of dust; Khosrow turns
    camE1 = cam_push(1.0, 1.03, 540, 1300, 1.8, 0, 0, -300, -300)

    def midE1(t):
        x = lerp(1500, 800, ease(t / 1.8))
        q = P(turn=0.4, gx=0.8, gy=0.0, brow=0.8, furrow=0.6, armL="forward", armR="forward", wind=1.0, blink=0.0, legs="none")
        kq = P(turn=0.4, gx=0.85, gy=0.0, brow=0.7, furrow=0.2, armL="relaxed", armR="relaxed", wind=0.5, blink=blink_at(t, 75))
        return (shadow(270, 1480, 0.36) + at_feet(KHOSROW, kq, t, 270, 1480, 0.36)
                + dust_trail(t, x + 120, 1472, 0.95, flip=True) + mounted2(MESSENGER, q, t, x, 1470, 1.0, gait="gallop", seed=8, flip=True,
                                                                               col="#5a3a22", mane="#1d120c", blanket="#9a2a26"))
    E1 = Shot(1.8, armday(tall=True), midE1, cam=camE1, bg_par=1.0, light=ARMDAY, bloom=0.5, fade_in=0.2)

    # E2: the messenger close, breathless: "Prince Khosrow! Your father, the king… is dead." — "Iran needs a king. Come back to Mada'in!"
    LE = L(114.0, "p3s6e", "p3s6f")

    def midE2(t):
        q = tp(LE, t, 76, turn=0.3, gx=0.7, gy=0.05 + (0.4 if 1.6 < t < 3.2 else 0.0), sad=0.5, brow=0.8, furrow=-0.2, armL="chest",
               armR="relaxed" if t < 4.0 else "offer", openR=True, wind=0.6)
        q["breathe"] = 2.2 * math.sin(t * 5)
        return at_neck(MESSENGER, q, t, 560, 980, 1.0)
    E2 = Shot(6.8, armb, midE2, cam=cam_push(1.0, 1.05, 540, 860, 6.8), light=ARMDAY)

    # F: Khosrow close, stunned: "My father…"
    LF = L(120.8, "p3s6g")
    F = Shot(2.8, armb, lambda t: khosrow_close(t, LF, 77, gx=-0.2, gy=0.5, brow=0.8, furrow=-0.5, sad=0.8, smile=0.0, turn=-0.15,
                                                blink=0.6 if t > 1.8 else 0.0),
             cam=cam_push(1.0, 1.06, 540, 880, 2.8), light=dict(ARMDAY, ambient=(0.92, 0.92, 0.95)), fade_out=0.4)

    # G: he rides back towards Mada'in across the hills, at a gallop (narration); the end card from 6.6 s
    strip = kbgc("hills_strip", kbg.hills_strip)
    camG = cam_push(1.45, 1.47, 540, 1900, 11.8)

    def bgG(t):
        off = int(lerp(200, 2400, t / 11.8))
        return strip.crop((off, 0, off + W, H))

    def midG(t):
        x = 470 + 30 * math.sin(t * 0.6)
        q = P(turn=0.4, gx=0.85, gy=0.0, brow=0.5, furrow=0.5, sad=0.3, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 78), legs="none")
        return (dust_trail(t, x - 60, 1530, 0.55) + walk_shadow(x, 1530, 0.55, right=True, col="#3a5a2a", a=0.2)
                + mounted2(KHOSROW, q, t, x, 1530, 0.55, gait="gallop", seed=9, far_col=KHOSROW_FAR, **KHOSROW_HORSE))
    G = Shot(11.8, bgG, midG, cam=camG, bg_par=1.0, light=SUNRISE, sun=(900, 900, 900, (0.10, 0.07, 0.05)), bloom=0.6, fade_in=0.3, fade_out=1.0,
             fx=[Motes(40, 601, (255, 236, 210), (0, 300, W, 1600), (-80, -4), amax=70)])
    return [A, B, C, D, E1, E2, F, G]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
