"""Part 1 · Shapur the Painter — 2D cartoon. Timing matches khosrow/p01_audio.py
(scene starts s1 0, s2 6.8, s3 11.4, s4 46.0, s5 68.6, s6 103.0; end card 123.4; total 128.6).
The hook shows Farhad on Mount Bisotun only as a dark shape against the moonlit rock (he is met in part 6)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, horse, Ctx, FEET, OUT, ARM_PRESETS, ik_angles, arm_pts, arm_joints, prop
from stage import at_neck, at_feet, rider, lw_for, Glow, glow_img, random_spec
import bgs, zbg, lbg, kbg
from cast import *
import p01_audio as AU

NIGHTM = dict(ambient=(0.66, 0.68, 0.86), rim=(-5, -2), rim_col=(0.8, 0.86, 1.0), rim_str=0.8, ramp=(0, W, 1.06, 0.86))   # the moon at the left
DAWNK = dict(rim=(5, -2), rim_col=(1.0, 0.8, 0.62), rim_str=0.9, ramp=(0, W, 0.88, 1.05), ambient=(0.98, 0.93, 0.95))
SUN_DAWNK = (930, 1060, 900, (0.12, 0.08, 0.05))
DAYK = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))
SUN_DAYK = (860, 300, 900, (0.08, 0.07, 0.04))
HALLDAY = dict(rim=(5, -2), rim_col=(1.0, 0.85, 0.6), ramp=(0, W, 0.92, 1.05), ambient=(1.0, 0.97, 0.93))
SUNBEAM = (900, 400, 900, (0.10, 0.07, 0.03))
BEDNIGHT = dict(ambient=(0.64, 0.6, 0.78), rim=(-5, -2), rim_col=(0.78, 0.86, 1.0), rim_str=0.75, ramp=(0, W, 1.06, 0.9))
DREAML = dict(ambient=(1.05, 1.01, 0.97), rim=(5, -3), rim_col=(1.0, 0.95, 0.8), rim_str=1.0, ramp=(0, W, 0.98, 1.05))
GARDENL = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.94))
SUN_GARDEN = (880, 380, 900, (0.08, 0.07, 0.04))


# ---------------------------------------------------------------- helpers (copies of the Leyli & Majnun ones: a series keeps its own)
def P(**kw):
    return pose(**kw)


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line that began in the shot before keeps its start (< 0)"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


def bg(name, fn, blur=0):
    """a background cached as build/bg/kh_<name>[_b<blur>].png"""
    if blur:
        return bgs.cached(f"kh_{name}_b{blur}", lambda: bgs.cached(f"kh_{name}", fn).filter(ImageFilter.GaussianBlur(blur)))
    return bgs.cached(f"kh_{name}", fn)


def cam_xy(cam, t, x, y):
    k, cx, cy, px, py = cam(t)
    return (x - cx) * k + cx + px, (y - cy) * k + cy + py


def cam_svg(cam, t, body):
    k, cx, cy, px, py = cam(t)
    return f'<g transform="translate({px:.2f},{py:.2f}) translate({cx:.2f},{cy:.2f}) scale({k:.5f}) translate({-cx:.2f},{-cy:.2f})">{body}</g>'


def seated(S, q, t, x, floor, s, flip=False):
    return at_neck(S, q, t, x, floor - 575 * S["bs"] * s, s, flip)


def body_xy(S, xf, yf, s, X, Y):
    return (X - xf) / (s * S["bs"]), (Y - yf) / (s * S["bs"]) + FEET


def feet_ik(S, x, yf, s, X, Y, down=False):
    bx, by = body_xy(S, x, yf, s, X, Y)
    return ("ik", bx, by, down if down == "auto" else "down") if down else ("ik", bx, by)


def hand_at(S, preset, side, x, y, s, neck=False):
    """screen position of a hand of a person placed with at_feet(S, …, x, y, s) (neck=True: at_neck); side +1 = armL, -1 = armR"""
    bs = S["bs"]
    if neck:
        y = y + FEET * bs * s
    _, _, h, a1, a2 = arm_joints(S, preset, side)
    fa = a1 - a2
    hx, hy = h[0] + side * math.sin(math.radians(fa)) * 26, h[1] + math.cos(math.radians(fa)) * 26
    return x + s * bs * hx, y + s * (-FEET * bs + bs * hy)


def birds(t, x0=360, y0=520, n=5, s=1.0):
    o = ""
    for k in range(n):
        x = x0 - 26 * t + k * 54 * s + 12 * math.sin(k * 2.1); y = y0 + k * 22 * s + 8 * math.sin(t * 2 + k)
        fl = 9 * s * math.sin(t * 10 + k * 1.7)
        o += (f'<path d="M {x - 14 * s:.1f} {y - fl:.1f} Q {x - 6 * s:.1f} {y - 3 * s:.1f} {x:.1f} {y:.1f} Q {x + 6 * s:.1f} {y - 3 * s:.1f} {x + 14 * s:.1f} {y - fl:.1f}" '
              f'stroke="#2a1a2e" stroke-width="{3.2 * s:.1f}" fill="none" stroke-linecap="round"/>')
    return o


def walk_shadow(x, y, s, right=True, col="#3a2a40", a=0.22):
    d = "M 60 0 L -760 120 L -820 60 L -40 -20 Z" if right else "M -60 0 L 760 160 L 820 90 L 40 -20 Z"
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f})"><path d="{d}" fill="{col}" opacity="{a}"/></g>'


def silhouettes(cam, body_fn, fill=(14, 12, 24), glow=(150, 170, 230), blur=6, ga=0.8):
    """an fx drawing body_fn(t) as dark figures with a glowing edge (a copy of the helper in leyli/p05_scenes.py)"""
    def fx(im, t):
        body = body_fn(t)
        if body:
            A = svg_render(cam_svg(cam, t, body)).getchannel("A")
            g = A.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(min(255, v * 1.6 * ga)))
            layer = Image.new("RGBA", (W, H), glow + (0,)); layer.putalpha(g)
            im.alpha_composite(layer)
            dark = Image.new("RGBA", (W, H), fill + (0,)); dark.putalpha(A)
            im.alpha_composite(dark)
    return fx


class SoftLight:
    """a soft glow round pos(t) as strong as k(t) 0..1"""
    def __init__(self, pos, r, k, col=(255, 226, 160), a=0.6):
        self.img = glow_img(r, col, a)
        self.pos, self.r, self.k = pos, r, k

    def __call__(self, im, t):
        k = self.k(t)
        if k <= 0.01:
            return
        x, y = self.pos(t)
        g = self.img.copy()
        g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1.0, k))))
        im.alpha_composite(g, (int(x - self.r), int(y - self.r)))


def wash(k, col=(255, 248, 230)):
    """an fx that fills the frame with light: k(t) 0..1"""
    def fx(im, t):
        a = k(t)
        if a > 0.003:
            im.alpha_composite(Image.new("RGBA", (W, H), col + (int(255 * min(1.0, a)),)))
    return fx


def mounted(S, q, t, x, y, s, col="#6b4426", mane="#1d120c", blanket=None, gait="stand", seed=0, flip=False):
    """a rider on a horse (the horse faces right, flip=True: left); gait stand / walk / gallop (as in leyli/p03_scenes.py)"""
    rate = {"stand": 0.0, "walk": 4.2, "gallop": 10.5}[gait]
    ph = t * rate + seed
    hb = -18 * math.sin(ph) if gait == "gallop" else 6 * math.sin(t * 1.1 + seed)
    return rider(S, q, t, lambda c: horse(c, col=col, mane=mane, walk=gait != "stand", phase=ph, t=t + seed, head_bob=hb, blanket=blanket),
                 x, y, s, flip=flip)


# ================================================================ S1 the hook (0-6.8): Farhad on Mount Bisotun at night
FX_AT = (470, kbg.BIS_LEDGE, 0.4)       # Farhad on the ledge: feet x, y, scale (facing right, the rock face at his right)


def swing(t, strikes):
    """0: the pick raised behind his head … 1: struck against the rock; resting at 0.7 between the blows"""
    for ts in strikes:
        if t < ts - 0.6:
            return 0.7
        if t < ts - 0.12:
            return lerp(0.7, 0.0, ease((t - (ts - 0.6)) / 0.48))
        if t < ts:
            return ease((t - (ts - 0.12)) / 0.12)
        if t < ts + 0.35:
            return 1.0
        if t < ts + 0.9:
            return lerp(1.0, 0.7, ease((t - ts - 0.35) / 0.55))
    return 0.7


def farhad_q(t, strikes):
    sw = swing(t, strikes)
    return P(turn=0.45, gx=0.8, gy=0.1, furrow=0.9, brow=0.2, wind=0.9, blink=0.0,
             armL=("ik", lerp(-40, 300, sw), lerp(-300, 170, sw)), armR=("ik", lerp(-90, 230, sw), lerp(-250, 220, sw)),
             propL=("pick", lerp(165, -62, sw)), breathe=math.sin(t * 3))


def pick_head(q, x, y, s):
    hx, hy = hand_at(FARHAD_DARK, q["armL"], 1, x, y, s)
    a = math.radians(q["propL"][1])
    L_ = 315 * s * FARHAD_DARK["bs"]
    return hx - math.sin(a) * L_, hy + math.cos(a) * L_


class Sparks:
    """sparks bursting from the point pos(t) after each strike (absolute shot times), with a quick white flash there"""
    def __init__(self, strikes, pos, seed=0, n=26):
        r = random.Random(seed)
        self.strikes, self.pos = strikes, pos
        self.p = [(r.uniform(-2.6, 0.9), r.uniform(220, 620), r.uniform(1.5, 3.6), r.uniform(0.25, 0.6)) for _ in range(n)]

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        for ts in self.strikes:
            age = t - ts
            if 0 <= age < 0.7:
                x0, y0 = self.pos(ts)
                fl = max(0.0, 1 - age / 0.12)
                if fl > 0:
                    rr = 60 * fl + 20
                    d.ellipse((x0 - rr, y0 - rr, x0 + rr, y0 + rr), fill=(255, 240, 200, int(120 * fl)))
                for (ang, v, sz, life) in self.p:
                    if age < life:
                        x = x0 + math.cos(ang) * v * age
                        y = y0 + math.sin(ang) * v * age + 600 * age * age
                        a = int(255 * (1 - age / life))
                        d.ellipse((x - sz, y - sz, x + sz, y + sz), fill=(255, 210, 120, a))


def s1():
    bis = bg("bisotun_night", lambda: kbg.bisotun("night"))
    x, y, s = FX_AT
    strikes = [t for t in AU.STRIKES]
    camA = cam_push(1.0, 1.05, 600, 900, 3.6)

    def bodyA(t):
        return at_feet(FARHAD_DARK, farhad_q(t, strikes), t, x, y, s)
    hit = lambda cam: (lambda ts: cam_xy(cam, ts, *pick_head(farhad_q(ts, strikes), x, y, s)))
    A = Shot(3.6, bis, None, cam=camA, light=NIGHTM, grade="night", bloom=0.7, fade_in=0.4,
             fx=[Glow(lambda t: cam_xy(camA, t, *kbg.BIS_MOON), 240, (210, 225, 255), 0.28), silhouettes(camA, bodyA), Sparks(strikes, hit(camA), 11)])
    camB = cam_push(1.7, 1.78, 600, 860, 3.2)
    T0 = 3.6
    strikesB = [ts - T0 for ts in strikes]

    def bodyB(t):
        return at_feet(FARHAD_DARK, farhad_q(t, strikesB), t + T0, x, y, s)
    B = Shot(3.2, bis, None, cam=camB, bg_par=1.0, light=NIGHTM, grade="night", bloom=0.7, fade_out=0.5,
             fx=[Glow(lambda t: cam_xy(camB, t, *kbg.BIS_MOON), 320, (210, 225, 255), 0.3), silhouettes(camB, bodyB, blur=8),
                 Sparks(strikesB, lambda ts: cam_xy(camB, ts, *pick_head(farhad_q(ts, strikesB), x, y, s)), 12, n=34)])
    return [A, B]


# ================================================================ S2 title (6.8-11.4): Mada'in at sunrise
def s2():
    md = bg("madain_dawn", lambda: kbg.madain("dawn"))

    def mid(t):
        return birds(t, 900, 520, n=6, s=0.8)
    return [Shot(4.6, md, mid, cam=cam_push(1.0, 1.05, 540, 1000, 4.6), light=DAWNK, sun=SUN_DAWNK, bloom=0.7, fade_in=0.4, fade_out=0.5,
                 fx=[Motes(40, 201, (255, 230, 200), (0, 900, W, 1700), (-8, -4), amax=80)])]


# ================================================================ S3 the prince, the farmer, the king's judgement (11.4-46.0)
HALL_KING = (540, 793, 0.36)                     # Hormoz on his throne in zbg.palace_hall (neck x, y, scale)
FARMER_AT = (270, 1480, 0.43)
KHOS_AT = (830, 1470, 0.43)


def court(t, seed=0):
    o = ""
    people = [(COURTIER, 150, 1420, 0.38, 1), (GUARD, 290, 1460, 0.4, 1), (GUARD, 940, 1430, 0.38, -1), (COURTIER, 820, 1400, 0.37, -1)]
    for k, (S, x, y, s, side) in enumerate(people):
        q = P(turn=0.45 * side, gx=0.8 * side, gy=-0.2, furrow=0.2, armL="chest" if k % 2 == 0 else "relaxed", armR="relaxed",
              propR="spear" if S is GUARD else None, blink=blink_at(t, seed + 90 + k), breathe=math.sin(t * 2 + k))
        if S is GUARD:
            q["armR"] = ("ik", -150, 260)
        o += at_feet(S, q, t, x, y, s)
    return o


def king_on_throne(t, seed, lines=(), **kw):
    base = dict(legs="sit", turn=0.0, gx=0.0, gy=0.3, brow=0.0, furrow=0.5, armL="relaxed", armR="relaxed", cloak_len=0.6)
    base.update(kw)
    return at_neck(HORMOZ, tp(list(lines), t, seed, **base), t, *HALL_KING)


def s3():
    md = bg("madain_day", lambda: kbg.madain("day"))
    mdb = bg("madain_day", lambda: kbg.madain("day"), 7)

    # A: Mada'in by day: people in the forecourt, guards at the arch; Khosrow rides in with his falcon (narration)
    camA = cam_push(1.0, 1.06, 540, 1150, 5.2)
    r = random.Random(301)
    walkers = [(random_spec(r, ("man", "man", "woman")), r.uniform(-1, 1), y, 0.19 * (y - 1216) / 384, r.choice([-1, 1]), r.uniform(0, 6))
               for y in (1300, 1330, 1370, 1420, 1460)]

    def midA(t):
        o = ""
        for k, x in enumerate((270, 810)):
            q = P(turn=0.0, gx=0.0, gy=0.1, armR=("ik", -150, 260), propR="spear", armL="relaxed", blink=blink_at(t, 30 + k), breathe=math.sin(t * 2 + k))
            o += at_feet(GUARD, q, t, x, 1268, 0.027)
        for S, x0, y, s, d, ph in walkers:
            x = (540 + x0 * 480 + d * 300 * s * t) % 1300 - 110
            q = P(legs="walk", phase=t * 5 + ph, turn=0.4 * d, gx=0.6 * d, armL="relaxed", armR="relaxed", wind=0.2)
            o += walk_shadow(x, y, s) + at_feet(S, q, t, x, y, s)
        u = ease(t / 5.2)
        kq = P(turn=0.35, gx=0.7, gy=0.0, smile=0.35, armR="forward", armL=("ik", 250, 300), propL="falcon", legs="none", wind=0.5,
               blink=blink_at(t, 33))
        o += mounted(KHOSROW, kq, t, lerp(140, 470, u), 1600, 0.62, col="#ece6dc", mane="#c8c0b0", blanket="#a01c2a", gait="walk", seed=1)
        return o
    A = Shot(5.2, md, midA, cam=camA, light=DAYK, sun=SUN_DAYK, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 301, (255, 240, 210), (0, 600, W, 1500), (6, -3), amax=60)])

    # B: Khosrow close, his falcon on his fist ("…lived a young prince named Khosrow.")
    LB = L(16.6, "p1s3b")
    camB = cam_push(1.0, 1.04, 520, 860, 3.2)

    def midB(t):
        q = tp([], t, 34, turn=0.25, gx=0.7 if t < 1.6 else 0.2, gy=-0.2, smile=0.45, brow=0.3, furrow=-0.1, armL=("ik", 250, 70, "auto"), propL="falcon",
               armR="relaxed", wind=0.4)
        return at_neck(KHOSROW, q, t, 470, 900, 0.95)
    B = Shot(3.2, mdb, midB, cam=camB, light=DAYK, sun=SUN_DAYK)

    # C: the throne hall: King Hormoz on his throne, his court ("His father was King Hormoz… and his grandfather was the great Anushirvan.")
    hall = bg("palace_hall", zbg.palace_hall)
    camC = cam_push(1.0, 1.06, 540, 1000, 6.2)
    C = Shot(6.2, hall, lambda t: king_on_throne(t, 35) + court(t), cam=camC, light=HALLDAY, sun=SUNBEAM, bloom=0.5,
             fx=[Motes(40, 302, (255, 240, 210), (200, 300, 900, 1500), (8, 14), amax=70)])

    # D: a farmer bows before the throne: "My king! The prince's horse ate my field… and his men took my grapes!" Khosrow looks down
    LD = L(26.0, "p1s3d")
    camD = cam_push(1.25, 1.3, 540, 1050, 5.0)

    def midD(t):
        bow = ease(t / 0.4) * (1 - ease((t - 0.6) / 0.5))
        fq = tp(LD, t, 36, turn=0.35, gx=0.5, gy=-0.4 + 0.6 * bow, nod=16 * bow, sad=0.5, brow=0.8, furrow=-0.2,
                armL="offer" if t > 1.4 else "chest", openL=True, armR="relaxed", wind=0.3)
        kq = P(turn=-0.35, gx=-0.6, gy=0.5 if t > 2.8 else 0.1, sad=0.3 * ease((t - 2.8) / 0.6), brow=0.4, furrow=0.1, armL="relaxed", armR="relaxed",
               blink=blink_at(t, 37), breathe=math.sin(t * 2))
        return (king_on_throne(t + 6.2, 35, gx=-0.3, gy=0.6, furrow=0.8)
                + at_feet(FARMER, fq, t, *FARMER_AT) + at_feet(KHOSROW, kq, t, *KHOS_AT))
    D = Shot(5.0, hall, midD, cam=camD, bg_par=1.0, light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # E: Hormoz close: "Khosrow! Is this true?"
    close = bg("palace_hall_close", zbg.palace_hall_close)
    LE = L(31.0, "p1s3e")
    camE = cam_push(1.0, 1.04, 500, 820, 2.6)

    def king_close(t, lines, seed, **kw):
        base = dict(legs="sit", turn=0.2, gx=0.6, gy=0.1, furrow=0.9, brow=-0.1, armL="relaxed", armR="relaxed", cloak_len=0.6)
        base.update(kw)
        return at_neck(HORMOZ, tp(list(lines), t, seed, **base), t, 500, 1040, 1.3)
    E = Shot(2.6, close, lambda t: king_close(t, LE, 38), cam=camE, light=HALLDAY, sun=SUNBEAM)

    # F: Khosrow close, ashamed, then honest: "It's true, Father. I was wrong… I'm sorry."
    hallb = bg("palace_hall", zbg.palace_hall, 8)
    LF = L(33.6, "p1s3f")
    camF = cam_push(1.0, 1.05, 540, 880, 4.4)

    def midF(t):
        up = ease((t - 1.2) / 0.6)
        q = tp(LF, t, 39, turn=-0.25, gx=-0.6, gy=0.55 - 0.55 * up, sad=0.6, brow=0.75, furrow=-0.3, armR="chest" if t > 1.6 else "relaxed",
               armL="relaxed", wind=0.2)
        return at_neck(KHOSROW, q, t, 540, 1000, 1.05)
    F = Shot(4.4, hallb, midF, cam=camF, light=HALLDAY, sun=SUNBEAM)

    # G1: Hormoz close: "Then pay him for everything. A king must be fair to everyone." (stern, then a little warmer)
    LG = L(38.0, "p1s3g")
    camG = cam_push(1.0, 1.05, 500, 820, 4.8)
    G1 = Shot(4.8, close, lambda t: king_close(t, LG, 40, furrow=0.8 - 0.5 * ease((t - 2.4) / 0.8), smile=0.25 * ease((t - 3.2) / 0.8),
                                               armR="offer" if 0.4 < t < 2.2 else "relaxed", openR=True), cam=camG, light=HALLDAY, sun=SUNBEAM)

    # G2: Khosrow gives the farmer a purse; the farmer bows, smiling
    camG2 = cam_push(1.25, 1.28, 540, 1050, 3.2, 62, 62)

    def midG2(t):
        fx_, fy, fs = FARMER_AT
        fx_ = 150                                                          # left of the throne: the king behind them stays in view
        kx0, ky, ks = KHOS_AT
        walk_u = ease(t / 1.1)
        kx = lerp(kx0 - 110, 408, walk_u)
        mid_x, mid_y = (fx_ + kx) / 2, fy - 450
        give = ease((t - 1.0) / 0.5)
        handed = t > 1.8
        k_hand = (lerp(kx - 140, mid_x + 10, give), lerp(ky - 420, mid_y, give)) if not handed else (lerp(mid_x + 10, kx - 130, ease((t - 1.8) / 0.5)),
                                                                                                    lerp(mid_y, ky - 420, ease((t - 1.8) / 0.5)))
        reach = ease((t - 1.3) / 0.4)
        f_hand = (lerp(fx_ + 140, mid_x - 10, reach), lerp(fy - 420, mid_y, reach)) if not handed else (lerp(mid_x - 10, fx_ + 50, ease((t - 1.8) / 0.5)),
                                                                                                         lerp(mid_y, fy - 500, ease((t - 1.8) / 0.5)))
        kq = P(legs="walk" if t < 1.0 else "stand", phase=t * 4.4, turn=-0.35, gx=-0.7, gy=0.2, smile=0.2, brow=0.4, armL="relaxed",
               armR=feet_ik(KHOSROW, kx, ky, ks, *k_hand, down="auto") if t < 2.4 else "relaxed", propR=None if handed else "purse", wind=0.2,
               blink=blink_at(t, 41), breathe=math.sin(t * 2))
        bow = ease((t - 2.2) / 0.4)
        fq = P(turn=0.35, gx=0.6, gy=0.1 + 0.5 * bow, nod=14 * bow, smile=0.5 * ease((t - 1.9) / 0.5), brow=0.5, furrow=-0.2,
               armL=feet_ik(FARMER, fx_, fy, fs, *f_hand, down="auto"), propL="purse" if handed else None, armR="chest" if bow > 0.3 else "relaxed",
               wind=0.2, blink=blink_at(t, 42), breathe=math.sin(t * 2))
        return (king_on_throne(t + 11.2, 35, gx=0.2, gy=0.5, furrow=0.3, smile=0.2)
                + at_feet(FARMER, fq, t, fx_, fy, fs) + at_feet(KHOSROW, kq, t, kx, ky, ks))
    G2 = Shot(3.2, hall, midG2, cam=camG2, bg_par=1.0, light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_out=0.6)
    return [A, B, C, D, E, F, G1, G2]


# ================================================================ S4 the dream (46.0-68.6)
def dream_garden():
    """Mardas's garden of Zahhak part 1 (zbg.garden night) washed with a warm light from the door at the end of the path: a dream"""
    base = bgs.cached("kh_garden_night", lambda: zbg.garden("night")).convert("RGB")
    f = np.asarray(base).astype(np.float32) / 255
    blur = np.asarray(base.filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255
    f = 1 - (1 - f) * (1 - 0.55 * blur)
    f = f * 0.7 + np.array([0.98, 0.86, 0.62], np.float32) * 0.3
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.clip(1 - np.sqrt(((xx - 540) / 700) ** 2 + ((yy - 1000) / 900) ** 2), 0, 1) ** 1.4
    f = f + g[..., None] * np.array([0.42, 0.34, 0.18], np.float32)
    return Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


ANU_AT = (560, 1200, 0.34)             # Anushirvan standing in the light at the end of the path


def anushirvan_close(t, lines, seed, **kw):
    base = dict(turn=0.0, gx=0.0, gy=0.15, smile=0.35, brow=0.3, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.5)
    base.update(kw)
    return at_neck(ANUSHIRVAN, tp(list(lines), t, seed, **base), t, 540, 980, 1.0)


def s4():
    # A: night: Khosrow asleep; the dream begins (a warm light grows)
    room = bg("bedroom", bgs.bedroom, 8)
    camA = cam_push(1.0, 1.05, 540, 900, 4.0)
    UP = -236                                                            # the sleeper's whole face above the subtitles
    pillow = ('<path d="M 150 1420 C 120 1120, 220 880, 540 870 C 860 880, 960 1120, 930 1420 Z" fill="#e8dcc8" stroke="#1b0f0a" stroke-width="5"/>'
              '<path d="M 210 1180 C 380 1080, 700 1080, 870 1180" stroke="#c9a24a" stroke-width="9" fill="none"/>')
    blanket = ('<path d="M -40 1330 C 200 1280, 800 1270, 1120 1310 L 1120 2240 L -40 2240 Z" fill="#1e2e6a" stroke="#0c1230" stroke-width="5"/>'
               '<path d="M -40 1360 C 200 1310, 800 1300, 1120 1340" stroke="#c9a24a" stroke-width="10" fill="none"/>'
               + "".join(f'<path d="M {x} {y - 20} L {x + 14} {y} L {x} {y + 20} L {x - 14} {y} Z" fill="#c9a24a" opacity="0.55"/>'
                         for k in range(8) for x in range(60 + 65 * (k % 2), 1080, 130) for y in (1440 + 100 * k - 30 * math.sin(math.pi * x / 1080),))
               + "".join(f'<path d="M {x} 1372 C {x - 26} 1560, {x + 30} 1800, {x - 10} 2240" stroke="#141e4c" stroke-width="9" fill="none" opacity="0.75"/>'
                         for x in (210, 455, 700, 905)))

    def midA(t):
        q = P(turn=0.1, gx=0.0, gy=0.3, blink=1.0, tilt=-7, nod=6, smile=0.15 * ease((t - 2.6) / 0.8), armL="relaxed", armR="relaxed", wind=0.1,
              breathe=math.sin(t * 1.1))
        return f'<g transform="translate(0,{UP})">{pillow}' + at_neck(KHOSROW_NIGHT, q, t, 540, 1180, 1.05) + blanket + "</g>"
    A = Shot(4.0, room, midA, cam=camA, light=BEDNIGHT, grade="night", bloom=0.6, fade_in=0.4,
             fx=[SoftLight(lambda t: (540, 760 + UP), 700, lambda t: 0.8 * ease((t - 2.2) / 1.6), col=(255, 224, 160), a=0.6)])

    # B: the garden of light: Anushirvan appears at the end of the path; Khosrow looks: "Khosrow, my child. You said sorry like a true king."
    dg = bg("dream_garden", dream_garden)
    dgb = bg("dream_garden", dream_garden, 8)
    LB = L(50.0, "p1s4b")
    camB = cam_push(1.0, 1.06, 540, 1150, 4.0)

    def midB(t):
        appear = ease(t / 1.0)
        aq = tp(LB, t, 43, turn=0.0, gx=-0.3, gy=0.2, smile=0.4, brow=0.3, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.6)
        o = f'<g opacity="{appear:.3f}">' + at_feet(ANUSHIRVAN, aq, t, *ANU_AT) + "</g>"
        kq = P(turn=0.35, gx=0.5, gy=-0.3, brow=0.8, furrow=-0.3, armL="relaxed", armR="relaxed", wind=0.4, blink=blink_at(t, 44),
               breathe=math.sin(t * 1.6), mouth_o=0.2)
        return o + at_feet(KHOSROW_NIGHT, kq, t, 230, 1560, 0.62)
    B = Shot(4.0, dg, midB, cam=camB, light=DREAML, bloom=0.9, grade="warm",
             fx=[SoftLight(lambda t: cam_xy(camB, t, 540, 900), 520, lambda t: 0.4 + 0.5 * ease(t / 1.0), col=(255, 236, 190), a=0.55),
                 Motes(60, 401, (255, 240, 200), (0, 300, W, 1600), (-6, -10), amax=150), wash(lambda t: 1 - ease(t / 0.6))])

    # C: Anushirvan close: "So I bring you four gifts."
    LC = L(54.0, "p1s4c")
    C = Shot(2.2, dgb, lambda t: anushirvan_close(t, LC, 45, armR="bless" if t > 0.4 else "relaxed", openR=True), cam=cam_push(1.0, 1.03, 540, 860, 2.2),
             light=DREAML, bloom=0.8, grade="warm", fx=[SoftLight(lambda t: (540, 700), 620, lambda t: 0.8, col=(255, 236, 190), a=0.5),
                                                       Motes(40, 402, (255, 240, 200), (0, 200, W, 1500), (-6, -10), amax=150)])

    # D: the vision: a veiled figure of light ("A wife, sweet as sugar…"), then a black horse runs through the light ("…faster than the wind…")
    camD = cam_push(1.0, 1.04, 540, 1000, 4.4)

    def veiled(t):
        a = ease(t / 0.5) * (1 - ease((t - 1.8) / 0.4))
        if a <= 0.01:
            return ""
        q = P(turn=0.0, gx=0.0, gy=0.2, armL="chest", armR="relaxed", wind=0.8, blink=0.0)
        return f'<g opacity="{a:.3f}">' + at_feet(SHIRIN_VISION, q, 0.0, 540, 1420, 0.5) + "</g>"

    def midD(t):
        u = (t - 1.9) / 2.2
        if not 0 < u < 1:
            return ""
        c = Ctx(lw_for(0.85))
        ph = t * 10.5
        x = lerp(-420, 1500, u)
        return (f'<g transform="translate({x:.1f},1400) scale(0.85)">'
                f'{horse(c, col="#141418", mane="#050508", walk=True, phase=ph, t=t, head_bob=-18 * math.sin(ph), saddle=False)}</g>')
    D = Shot(4.4, dgb, midD, cam=camD, light=dict(DREAML, rim_col=(1.0, 0.9, 0.6), rim_str=1.4), bloom=0.9, grade="warm",
             fx=[silhouettes(camD, veiled, fill=(255, 246, 222), glow=(255, 214, 140), blur=12, ga=1.0),
                 SoftLight(lambda t: (540, 1000), 640, lambda t: 0.7, col=(255, 236, 190), a=0.45),
                 Motes(70, 403, (255, 240, 200), (0, 200, W, 1700), (-14, -10), amax=160)])

    # E: Anushirvan close: "…a throne of gold… and a musician whose songs will touch your heart."
    LE = L(60.6, "p1s4e")
    E = Shot(4.2, dgb, lambda t: anushirvan_close(t, LE, 46, smile=0.4 + 0.15 * ease((t - 2.2) / 0.6), armR="chest" if t > 2.0 else "relaxed"),
             cam=cam_push(1.0, 1.05, 540, 860, 4.2), light=DREAML, bloom=0.8, grade="warm",
             fx=[SoftLight(lambda t: (540, 700), 620, lambda t: 0.8, col=(255, 236, 190), a=0.5), Motes(40, 404, (255, 240, 200), (0, 200, W, 1500), (-6, -10), amax=150)])

    # F1: he fades into the light
    camF1 = cam_push(1.06, 1.08, 540, 1150, 1.2)

    def midF1(t):
        a = 1 - ease(t / 1.1)
        aq = P(turn=0.0, gx=-0.2, gy=0.2, smile=0.45, brow=0.3, armL="relaxed", armR="bless", openR=True, wind=0.6, blink=blink_at(t, 47))
        return f'<g opacity="{a:.3f}">' + at_feet(ANUSHIRVAN, aq, t, *ANU_AT) + "</g>"
    F1 = Shot(1.2, dg, midF1, cam=camF1, light=DREAML, bloom=0.9, grade="warm",
              fx=[SoftLight(lambda t: cam_xy(camF1, t, 540, 900), 560, lambda t: 0.9 + 0.1 * ease(t / 1.0), col=(255, 236, 190), a=0.6),
                  Motes(60, 405, (255, 240, 200), (0, 300, W, 1600), (-6, -10), amax=150)])

    # F2: Khosrow close in the dream, reaching out: "Grandfather…? Wait!" — the light fills everything
    LF2 = L(66.0, "p1s4f")

    def midF2(t):
        q = tp(LF2, t, 48, turn=0.15, gx=0.2, gy=-0.2, brow=0.9, furrow=-0.4, sad=0.3, armL="offer" if t > 0.6 else "relaxed", openL=True,
               armR="relaxed", wind=0.6)
        return at_neck(KHOSROW_NIGHT, q, t, 540, 1000, 1.05)
    F2 = Shot(2.6, dgb, midF2, cam=cam_push(1.0, 1.05, 540, 880, 2.6), light=DREAML, bloom=0.8, grade="warm",
              fx=[SoftLight(lambda t: (540, 600), 640, lambda t: 0.6 + 0.4 * ease(t / 2.0), col=(255, 236, 190), a=0.5),
                  wash(lambda t: ease((t - 1.6) / 0.9))])
    return [A, B, C, D, E, F1, F2]


# ================================================================ S5 Shapur the painter (68.6-103.0)
SH_AT = (770, 1330, 0.6)          # Shapur sitting on the grass by the water channel, painting
KG_AT = (330, 1350, 0.56)         # Khosrow standing on the other side


def grove(blur=0):
    return bgs.cached("ly_grove_day", lambda: lbg.grove("day")) if not blur else bgs.cached(f"ly_grove_day_b{blur}", lambda: bgs.cached(
        "ly_grove_day", lambda: lbg.grove("day")).filter(ImageFilter.GaussianBlur(blur)))


def shapur_close(t, lines, seed, x=540, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.0, smile=0.55, brow=0.5, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(SHAPUR, tp(list(lines), t, seed, **base), t, x, 960, 1.0)


def khosrow_close(t, lines, seed, crown=True, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.05, smile=0.2, brow=0.5, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(KHOSROW if crown else KHOSROW_NIGHT, tp(list(lines), t, seed, **base), t, 540, 1000, 1.05)


def brush_over(S, q, t, x, y, s, ang):
    """the paintbrush in the right hand of a person placed with at_neck(S, q, t, x, y, s), drawn over everything he holds in the other hand"""
    hx, hy = hand_at(S, q["armR"], -1, x, y, s, neck=True)
    return f'<g transform="translate({hx:.2f},{hy:.2f}) scale({s * S["bs"]:.4f})">{prop(Ctx(lw_for(s)), "paintbrush", 0, 0, ang, t, S)}</g>'


def portrait(t, t0=0.3, step=0.55):
    """the portrait Shapur paints on his board as he speaks: a face like the moon, dark eyes, long black hair, a crown of gold leaves;
    each part appears in turn (t0 + k * step) and a brush moves to it"""
    parts = [
        ('<ellipse cx="540" cy="640" rx="150" ry="180" fill="#f6e6d4" stroke="#6a4a3a" stroke-width="5"/>', (540, 520)),     # the face
        ('<path d="M 470 610 q 22 -16 44 0 M 566 610 q 22 -16 44 0" stroke="#2a1a12" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="492" cy="632" rx="11" ry="13" fill="#1a1010"/><ellipse cx="588" cy="632" rx="11" ry="13" fill="#1a1010"/>'
         '<circle cx="496" cy="628" r="3.5" fill="#fff"/><circle cx="592" cy="628" r="3.5" fill="#fff"/>', (540, 630)),           # the eyes
        ('<path d="M 532 650 q -8 40 6 52" stroke="#c89a80" stroke-width="5" fill="none"/>'
         '<path d="M 506 730 q 34 18 68 0" stroke="#b8303a" stroke-width="8" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="462" cy="690" rx="26" ry="14" fill="#f0a0a0" opacity="0.5"/><ellipse cx="618" cy="690" rx="26" ry="14" fill="#f0a0a0" opacity="0.5"/>', (540, 720)),
        ('<path d="M 390 600 C 380 430, 700 420, 690 600 C 720 760, 730 900, 700 1000 L 640 1000 C 660 880, 650 760, 640 660 '
         'C 600 520, 480 520, 440 660 C 430 760, 420 880, 440 1000 L 380 1000 C 350 900, 360 760, 390 600 Z" fill="#141014" stroke="#000" stroke-width="3"/>',
         (420, 900)),                                                                                                         # the long black hair
        ('<path d="M 420 470 L 440 420 L 470 455 L 500 405 L 540 445 L 580 405 L 610 455 L 640 420 L 660 470 C 600 450, 480 450, 420 470 Z" '
         'fill="#e0b040" stroke="#7a5a22" stroke-width="4"/>', (600, 430)),                                                   # the crown of gold leaves
    ]
    o = ('<rect x="200" y="300" width="680" height="800" rx="26" fill="#b8925a" stroke="#4a3018" stroke-width="8"/>'
         '<rect x="236" y="336" width="608" height="728" rx="12" fill="#f2e8d2"/>'
         '<path d="M 236 336 L 844 336" stroke="#d8c8a8" stroke-width="4"/>')
    bx, by = 900, 1200
    for k, (svg, at) in enumerate(parts):
        a = ease((t - t0 - k * step) / 0.45)
        if a > 0:
            o += f'<g opacity="{a:.3f}">{svg}</g>'
        if 0 < t - t0 - k * step < step:
            bx, by = at
    # the brush, its tip on the part being painted (or resting at the corner)
    o += (f'<g transform="translate({bx:.1f},{by:.1f}) rotate(-35)"><path d="M -6 0 L 6 0 L 10 260 L -10 260 Z" fill="#8a5a2a" stroke="#2a1a0a" stroke-width="3"/>'
          f'<path d="M -8 -10 C -10 -40, 10 -40, 8 -10 Z" fill="#1a1010"/><rect x="-8" y="-12" width="16" height="22" fill="#c9a24a"/></g>')
    return o


def s5():
    gv = grove()
    gvb = grove(7)

    # A: the palace garden in the morning: Shapur sits painting by the water; Khosrow comes (narration)
    camA = cam_push(1.0, 1.05, 540, 1150, 5.4)
    walk_in = 3.0

    def midA(t):
        x, fl, s = SH_AT
        stroke = math.sin(t * 5) * (1 - ease((t - 3.4) / 0.5))              # he stops painting when Khosrow stands before him
        sq = P(legs="sit", turn=-0.3, gx=-0.4 if t < 3.4 else -0.8, gy=0.4 if t < 3.4 else -0.1, smile=0.45, brow=0.4, armL=("ik", 150, 320, "auto"),
               propL=("tablet", -10), armR=("ik", -58 + 20 * stroke, 372 + 8 * stroke, "auto"), wind=0.3, blink=blink_at(t, 51),
               breathe=math.sin(t * 1.6))
        u = ease(t / walk_in)
        kx = lerp(60, KG_AT[0], u)
        kq = P(legs="walk" if t < walk_in else "stand", phase=t * 4.4, turn=0.35, gx=0.7, gy=0.1, smile=0.3, brow=0.5, armL="relaxed", armR="relaxed",
               wind=0.3, blink=blink_at(t, 52), breathe=math.sin(t * 2))
        return (f'<ellipse cx="{x + 40}" cy="{fl + 6}" rx="150" ry="18" fill="#2a3a10" opacity="0.25"/>' + seated(SHAPUR, sq, t, x, fl, s)
                + brush_over(SHAPUR, sq, t, x, fl - 575 * SHAPUR["bs"] * s, s, 44 + 5 * stroke)
                + walk_shadow(kx, KG_AT[1], KG_AT[2], right=True, col="#2a3a10", a=0.18) + at_feet(KHOSROW, kq, t, kx, KG_AT[1], KG_AT[2]))
    A = Shot(5.4, gv, midA, cam=camA, light=GARDENL, sun=SUN_GARDEN, bloom=0.5, fade_in=0.5,
             fx=[Motes(30, 501, (255, 244, 220), (0, 400, W, 1400), (6, -3), amax=60)])

    # B: Khosrow close: "Shapur, I saw a wife in my dream… sweet as sugar. Is she real?"
    LB = L(74.0, "p1s5b")
    B = Shot(5.0, gvb, lambda t: khosrow_close(t, LB, 53, gy=0.0, smile=0.25, armR="chest" if t > 2.6 else "relaxed"), cam=cam_push(1.0, 1.05, 540, 880, 5.0),
             light=GARDENL, sun=SUN_GARDEN)

    # C: Shapur close, delighted: "Sweet as sugar? I know her! Her name is Shirin."
    LC = L(79.0, "p1s5c")
    C = Shot(6.0, gvb, lambda t: shapur_close(t, LC, 54, x=lerp(540, 640, ease((t - 1.8) / 0.6)), smile=0.6, brow=0.7, armR="wave" if t > 2.2 else "relaxed",
                                         propR=("paintbrush", 6 + 9 * math.sin(t * 6)) if t > 2.2 else None),
             cam=cam_push(1.0, 1.05, 540, 860, 6.0), light=GARDENL, sun=SUN_GARDEN)

    # D: Shapur: "Her aunt, Mahin Banu, is the queen of Armenia."
    LD = L(85.0, "p1s5d")
    D = Shot(4.2, gvb, lambda t: shapur_close(t, LD, 55, smile=0.4, gx=-0.4, gy=-0.1, armL="offer" if 1.8 < t < 3.8 else "relaxed", openL=True),
             cam=cam_push(1.0, 1.04, 540, 860, 4.2), light=GARDENL, sun=SUN_GARDEN)

    # E: the board: he paints her as he speaks ("Her face is like the moon… and her hair is long and black, like the night.")
    E = Shot(6.0, gvb, lambda t: portrait(t, 0.3, 0.9), cam=cam_push(1.0, 1.05, 540, 700, 6.0), light=dict(GARDENL, rim_str=0.3), sun=SUN_GARDEN, bloom=0.4)

    # F: Shapur: "And she rides a black horse, Shabdiz… faster than the wind!" (his brush sweeps like a galloping horse)
    LF = L(95.2, "p1s5f")

    def midF(t):
        sweep = ease((t - 2.4) / 0.6)
        return shapur_close(t, LF, 56, smile=0.65, brow=0.8, armR=("ik", lerp(-120, -320, sweep), lerp(200, -40, sweep), "auto"),
                            propR=("paintbrush", lerp(34, -22, sweep) + 4 * math.sin(t * 6)))
    F = Shot(4.6, gvb, midF, cam=cam_push(1.0, 1.05, 540, 860, 4.6), light=GARDENL, sun=SUN_GARDEN)

    # G: Khosrow close, amazed: "A black horse…? Then my dream was true!"
    LG = L(99.8, "p1s5g")
    G = Shot(3.2, gvb, lambda t: khosrow_close(t, LG, 57, brow=0.95, smile=0.55 * ease((t - 1.0) / 0.6), mouth=0.0, gx=0.6, gy=-0.1),
             cam=cam_push(1.0, 1.05, 540, 880, 3.2), light=GARDENL, sun=SUN_GARDEN)
    return [A, B, C, D, E, F, G]


# ================================================================ S6 "bring me her heart"; Shapur rides away (103.0-128.6, end card 123.4)
def s6():
    gv = grove()
    gvb = grove(7)

    # A: Khosrow close, his hand on his heart: "I have never seen her… but I already love her."
    LA = L(103.0, "p1s6a")
    A = Shot(4.0, gvb, lambda t: khosrow_close(t, LA, 61, gx=0.2, gy=-0.3, smile=0.35, brow=0.6, armR="chest"), cam=cam_push(1.0, 1.06, 540, 880, 4.0),
             light=GARDENL, sun=SUN_GARDEN, fx=[Motes(30, 601, (255, 244, 220), (0, 300, W, 1400), (6, -3), amax=70)])

    # B: the two of them standing by the water: "Shapur, go to Armenia. Go and bring me her heart."
    LB = L(107.0, "p1s6b")
    camB = cam_push(1.0, 1.04, 540, 1050, 4.4)

    def midB(t):
        kq = tp(LB, t, 62, turn=0.35, gx=0.7, gy=0.1, smile=0.3, brow=0.6, furrow=-0.1, armL="offer" if 1.8 < t < 3.8 else "relaxed", openL=True,
                armR="relaxed", wind=0.3)
        nod = ease((t - 3.4) / 0.3) * (1 - ease((t - 3.9) / 0.3))
        sq = P(turn=-0.35, gx=-0.7, gy=0.1, smile=0.5, brow=0.6, armL=("ik", 120, 300), propL=("tablet", -10), armR="relaxed", wind=0.3, nod=14 * nod,
               blink=blink_at(t, 63), breathe=math.sin(t * 2))
        return (walk_shadow(330, 1350, 0.56, right=True, col="#2a3a10", a=0.18) + at_feet(KHOSROW, kq, t, 330, 1350, 0.56)
                + walk_shadow(730, 1356, 0.54, right=True, col="#2a3a10", a=0.18) + at_feet(SHAPUR, sq, t, 730, 1356, 0.54))
    B = Shot(4.4, gv, midB, cam=camB, light=GARDENL, sun=SUN_GARDEN, bloom=0.5)

    # C: Shapur close, bowing with a grin, his brush raised: "With my brushes, my prince… I can do anything."
    LC = L(111.4, "p1s6c")

    def midC(t):
        bow = ease((t - 0.2) / 0.4) * (1 - ease((t - 1.2) / 0.4))
        q = dict(smile=0.7, brow=0.6, gx=-0.4, gy=0.0 + 0.4 * bow, nod=14 * bow, armR="wave" if t > 1.4 else "relaxed",
                 propR=("paintbrush", 6 + 9 * math.sin(t * 6)) if t > 1.4 else None)
        return shapur_close(t, LC, 64, x=lerp(540, 640, ease((t - 1.0) / 0.6)), **q)
    C = Shot(3.8, gvb, midC, cam=cam_push(1.0, 1.05, 540, 860, 3.8), light=GARDENL, sun=SUN_GARDEN, fade_out=0.4)

    # D: the next morning Shapur rides away towards Armenia (a tracking shot along the plain); the end card from 8.2 s
    strip = bgs.cached("kh_ride_strip", zbg.ride_strip)
    camD = cam_push(1.45, 1.45, 540, 1900, 13.4)

    def bgD(t):
        off = int(lerp(0, 2200, min(1.0, t / 13.4)))
        return strip.crop((off, 0, off + W, H))

    def midD(t):
        x = 470 + 30 * math.sin(t * 0.5) + (ease((t - 10.0) / 3.0) * 900 if t > 10.0 else 0)
        q = P(turn=0.4, gx=0.8, gy=0.0, smile=0.5, brow=0.5, armL="forward", armR="relaxed", wind=1.0, blink=blink_at(t, 65), legs="none")
        return walk_shadow(x, 1530, 0.55, right=True, col="#6a4a30", a=0.2) + mounted(SHAPUR, q, t, x, 1530, 0.55, col="#8a5a32", mane="#2a1a10",
                                                                                   blanket="#1e7a6a", gait="gallop", seed=3)
    D = Shot(13.4, bgD, midD, cam=camD, bg_par=1.0, light=DAWNK, sun=(980, 760, 900, (0.12, 0.08, 0.05)), bloom=0.6, fade_in=0.4, fade_out=1.0,
             fx=[Motes(40, 602, (255, 236, 210), (0, 300, W, 1600), (-60, -4), amax=70)])
    return [A, B, C, D]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
