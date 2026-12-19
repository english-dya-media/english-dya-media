"""Part 5 · Maryam — 2D cartoon. Timing matches khosrow/p05_audio.py
(scene starts s1 0, s2 6.0, s3 10.6, s4 41.6, s5 64.0, s6 89.6; end card 120.4; total 125.6).
New here: the Roman emperor and Maryam (cast CAESAR, MARYAM with a small gold cross drawn by pendant()), Roman guards (ROMAN), the
emperor's golden hall (bgs.gold_hall). Nobody is hurt in the war: Bahram's men come back to their king and Bahram rides away. Mahin
Banu's death is only told: her empty seat and her lamp going out. Shirin's palace on the dry plain is zbg.plain, its gate zbg.gate (the
jars there are the milk jars). The end shows Farhad on Bisotun only as a dark shape against the rock, as in the hook of part 1."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Embers, svg_render
from chars import pose, horse, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, rider, lw_for, Glow, random_spec, glow_img
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, seated, hand_at, birds, walk_shadow, SoftLight, silhouettes, farhad_q, pick_head, Sparks, FX_AT, NIGHTM
from p02_scenes import kbgc, meadow, shadow, Petals, shirin_close, shapur_close, lady_close, mounted2, dust_trail, KHOSROW_HORSE, KHOSROW_FAR
from p02_scenes import MORNING, SUN_MORNING
from p03_scenes import on_shabdiz_flip, DAYK, SUN_DAYK
from p04_scenes import rider_close, khosrow_rides, khosrow_close, khosrow_on_throne, banner, HALLDAY, SUNBEAM, KHOS_TEAM
import p05_audio as AU

GOLDL = dict(point=(540, 900, 1100, 0.7, 1.12, (1.0, 0.75, 0.4)), rim_point=(540, 6), rim_col=(1.0, 0.8, 0.45), ambient=(0.98, 0.92, 0.86))   # the golden hall
PLAINL = dict(rim=(5, -2), rim_col=(1.0, 0.92, 0.75), ramp=(0, W, 0.92, 1.05), ambient=(1.0, 0.97, 0.92))
SUN_PLAIN = (900, 360, 900, (0.09, 0.07, 0.03))
TENTN = dict(point=(640, 1180, 900, 0.5, 1.15, (1.0, 0.6, 0.3)), rim_point=(640, 6), rim_col=(1.0, 0.68, 0.36), ambient=(0.8, 0.76, 0.86))
ARMDAY = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))
HOTL = dict(rim=(-5, -2), rim_col=(1.0, 0.9, 0.7), ramp=(0, W, 1.05, 0.92), ambient=(1.02, 0.98, 0.9))    # the dry plain, the sun at the left
SUN_HOT = (180, 700, 900, (0.12, 0.09, 0.04))
GATEL = dict(rim=(5, -2), rim_col=(1.0, 0.92, 0.75), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.97, 0.92))
ROME_HORSE = dict(col="#8a6a4a", mane="#2a1a10", blanket="#6a2a6a")


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


def gold(blur=0):
    return kbgc("gold_hall", bgs.gold_hall, blur)


def pendant(x, y, s):
    """Maryam's small gold cross on a thin chain, at the chest of a figure whose neck is at (x, y) (at_neck, scale s)"""
    cy = y + 175 * s
    w = 3.2 * s
    return (f'<path d="M {x - 58 * s:.1f} {y + 40 * s:.1f} Q {x:.1f} {cy - 12 * s:.1f} {x + 58 * s:.1f} {y + 40 * s:.1f}" stroke="#d8a838" stroke-width="{max(0.8, w):.1f}" fill="none"/>'
            f'<path d="M {x:.1f} {cy - 14 * s:.1f} L {x:.1f} {cy + 26 * s:.1f} M {x - 12 * s:.1f} {cy - 2 * s:.1f} L {x + 12 * s:.1f} {cy - 2 * s:.1f}" '
            f'stroke="{OUT}" stroke-width="{max(1.4, 10 * s):.1f}" stroke-linecap="round"/>'
            f'<path d="M {x:.1f} {cy - 14 * s:.1f} L {x:.1f} {cy + 26 * s:.1f} M {x - 12 * s:.1f} {cy - 2 * s:.1f} L {x + 12 * s:.1f} {cy - 2 * s:.1f}" '
            f'stroke="#f0c050" stroke-width="{max(1.0, 6 * s):.1f}" stroke-linecap="round"/>')


def maryam_close(t, lines, seed, x=540, y=1000, s=1.05, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.0, smile=0.15, brow=0.2, furrow=0.2, armL="relaxed", armR="relaxed", wind=0.3)
    base.update(kw)
    return at_neck(MARYAM, tp(list(lines), t, seed, **base), t, x, y, s) + pendant(x, y, s * MARYAM["bs"])


def caesar_close(t, lines, seed, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.05, smile=0.3, brow=0.4, furrow=0.2, armL="relaxed", armR="relaxed", wind=0.2)
    base.update(kw)
    return at_neck(CAESAR, tp(list(lines), t, seed, **base), t, 540, 1000, 1.05)


SEAT = (540, 1150)           # gold_hall: the raised seat (floor y for a seated person)


def caesar_seated(t, seed, lines=(), **kw):
    base = dict(legs="sit", turn=0.0, gx=-0.3, gy=0.2, brow=0.3, furrow=0.2, smile=0.25, armL="relaxed", armR="relaxed", cloak_len=0.6)
    base.update(kw)
    return seated(CAESAR, tp(list(lines), t, seed, **base), t, SEAT[0], SEAT[1], 0.36)


def roman_guards(t, seed=0):
    o = ""
    for k, (x, y, s, side) in enumerate(((130, 1470, 0.42, 1), (950, 1470, 0.42, -1))):
        q = P(turn=0.4 * side, gx=0.7 * side, gy=-0.1, furrow=0.4, armR=("ik", -150, 260), propR="spear", armL="relaxed",
              blink=blink_at(t, seed + k), breathe=math.sin(t * 2 + k))
        o += at_feet(ROMAN, q, t, x, y, s)
    return o


class Vision:
    """a soft, see-through picture of Shirin's face in a warm light (a memory), at (x, y) neck, scale s, as strong as k(t); only the head
    and shoulders show, fading out at the edges"""
    def __init__(self, x, y, s, k):
        self.x, self.y, self.s, self.k = x, y, s, k
        self.glow = glow_img(int(420 * s), (255, 236, 200), 0.55)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cx, cy, rx, ry = x, y - 110 * s, 300 * s, 360 * s
        m = np.clip(1.25 - np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2), 0, 1) ** 1.5
        self.mask = m

    def __call__(self, im, t):
        k = self.k(t)
        if k <= 0.01:
            return
        q = P(turn=-0.15, gx=-0.3, gy=0.0, smile=0.45, brow=0.4, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4, blink=blink_at(t, 7),
              breathe=math.sin(t * 2))
        face = svg_render(at_neck(SHIRIN, q, t, self.x, self.y, self.s)).filter(ImageFilter.GaussianBlur(1.2))
        a = np.asarray(face.getchannel("A")).astype(np.float32) * self.mask * 0.45 * min(1.0, k)
        face.putalpha(Image.fromarray(a.astype(np.uint8)))
        g = self.glow.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1.0, k))))
        r = int(420 * self.s)
        im.alpha_composite(g, (int(self.x - r), int(self.y - 60 * self.s - r)))
        im.alpha_composite(face)


# ================================================================ S1 the hook (0-6.0): the promise
def s1():
    gb = gold(8)
    A1 = Shot(1.8, gb, lambda t: khosrow_close(t, [], 11, gx=-0.6, gy=0.0, brow=0.6, furrow=0.1, smile=0.1, turn=-0.25),
              cam=cam_push(1.0, 1.03, 540, 880, 1.8), light=dict(GOLDL, rim_point=(1000, 6)), grade="fire", fade_in=0.4)
    LA = L(1.8, "p5s3e")
    A2 = Shot(4.2, gb, lambda t: maryam_close(t, LA, 12, gx=-0.65, gy=0.0, smile=0.1, brow=0.3, furrow=0.4,
                                              armR="offer" if 1.0 < t < 3.0 else "relaxed", openR=True),
              cam=cam_push(1.0, 1.05, 540, 860, 4.2), light=dict(GOLDL, rim_point=(80, 6)), grade="fire", fade_out=0.5)
    return [A1, A2]


# ================================================================ S2 title (6.0-10.6): the emperor's golden hall
def s2():
    return [Shot(4.6, gold(), lambda t: caesar_seated(t, 21, blink=blink_at(t, 21)) + roman_guards(t, 22), cam=cam_push(1.0, 1.05, 540, 1050, 4.6),
                 light=GOLDL, grade="fire", bloom=0.7, fade_in=0.4, fade_out=0.5,
                 fx=[Motes(40, 201, (255, 226, 170), (100, 300, 980, 1500), (4, -6), amax=70)])]


# ================================================================ S3 Rome: the army, Maryam, the promise (10.6-41.6)
def s3():
    # A: the long road west: Khosrow rides with two of his men across the plains (narration); a tracking shot to the left
    strip = kbgc("ride_strip", zbg.ride_strip)
    camA = cam_push(1.45, 1.47, 540, 1900, 5.0)

    def bgA(t):
        off = int(lerp(1900, 1200, t / 5.0))
        return strip.crop((off, 0, off + W, H))

    def midA(t):
        o = ""
        for k, (S_, dx, dy, hk) in enumerate(((NOBLE_A, 330, -16, dict(col="#6b4426", mane="#1d120c", blanket=KHOS_TEAM)),
                                              (KHOSROW_KING, 0, 0, dict(far_col=KHOSROW_FAR, **KHOSROW_HORSE)),
                                              (NOBLE_B, 250, 14, dict(col="#4a2e1a", mane="#120a06", blanket=KHOS_TEAM)))):
            x = 560 + dx + 15 * math.sin(t * 0.8 + k)
            q = P(turn=-0.4, gx=-0.85, gy=0.0, brow=0.5, furrow=0.4, armL="forward", armR="forward", wind=0.7, blink=blink_at(t, 30 + k), legs="none")
            o += walk_shadow(x, 1530 + dy, 0.55 if S_ is KHOSROW_KING else 0.5, right=False, col="#5a4020", a=0.18)
            o += mounted2(S_, q, t, x, 1530 + dy, 0.55 if S_ is KHOSROW_KING else 0.5, gait="walk", seed=30 + k, flip=True, **hk)
        return o
    A = Shot(5.0, bgA, midA, cam=camA, bg_par=1.0, light=PLAINL, sun=SUN_PLAIN, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 301, (255, 240, 210), (0, 300, W, 1600), (60, -4), amax=60)])

    # B: the golden hall: the emperor on his raised seat, Khosrow before him: "So Bahram took your throne? I will give you an army."
    LB = L(15.6, "p5s3b")

    def midB(t):
        kq = P(turn=0.3, gx=0.6, gy=-0.3, brow=0.6, furrow=0.1, smile=0.1 + 0.3 * ease((t - 3.4) / 0.6), armL="relaxed",
               armR="chest" if t < 1.0 else "relaxed", wind=0.2, blink=blink_at(t, 33), breathe=math.sin(t * 2),
               nod=10 * ease(t / 0.4) * (1 - ease((t - 0.8) / 0.4)))
        return (caesar_seated(t, 32, LB, gx=-0.4, gy=0.4, armR="offer" if 1.4 < t < 3.4 else "relaxed", openR=True)
                + roman_guards(t, 34) + shadow(330, 1640, 0.62, col="#1a0e06", a=0.3) + at_feet(KHOSROW_KING, kq, t, 330, 1640, 0.62))
    B = Shot(6.0, gold(), midB, cam=cam_push(1.0, 1.06, 480, 1100, 6.0), light=GOLDL, grade="fire", bloom=0.6,
             fx=[Motes(40, 302, (255, 226, 170), (100, 300, 980, 1500), (4, -6), amax=70)])

    # C: the emperor close, smiling: "And one more gift… my daughter, Maryam."
    LC = L(21.6, "p5s3c")
    C = Shot(3.4, gold(8), lambda t: caesar_close(t, LC, 35, gx=0.6, smile=0.45, armR="offer" if t > 1.2 else "relaxed", openR=True),
             cam=cam_push(1.0, 1.04, 540, 860, 3.4), light=dict(GOLDL, rim_point=(80, 6)), grade="fire")

    # D: Maryam walks in from the right and stops before the seat; Khosrow turns to her
    def midD(t):
        u = ease(t / 1.9)
        mx = lerp(1150, 760, u)
        mq = P(legs="walk" if t < 1.9 else "stand", phase=t * 4.2, turn=-0.3, gx=-0.6, gy=0.0, smile=0.25, brow=0.3, furrow=0.1, armL="relaxed",
               armR="relaxed", wind=0.3, blink=blink_at(t, 36), breathe=math.sin(t * 2))
        kq = P(turn=0.3, gx=0.7, gy=0.0, brow=0.8, furrow=-0.2, smile=0.1, armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, 37),
               breathe=math.sin(t * 2))
        neck_y = 1620 - FEET * MARYAM["bs"] * 0.6
        return (caesar_seated(t, 38, gx=0.4, gy=0.3, smile=0.4) + shadow(330, 1640, 0.62, col="#1a0e06", a=0.3)
                + at_feet(KHOSROW_KING, kq, t, 330, 1640, 0.62) + shadow(mx, 1620, 0.6, col="#1a0e06", a=0.3) + at_feet(MARYAM, mq, t, mx, 1620, 0.6)
                + pendant(mx, neck_y, 0.6 * MARYAM["bs"]))
    D = Shot(2.4, gold(), midD, cam=cam_push(1.06, 1.1, 540, 1100, 2.4), light=GOLDL, grade="fire", bloom=0.6)

    # E: Maryam close, cool and proud: "I will be your wife, King of Iran." — "Promise me, Khosrow… no other wife. Ever."
    LE = L(27.4, "p5s3d", "p5s3e")
    E = Shot(7.0, gold(8), lambda t: maryam_close(t, LE, 39, gx=-0.65, gy=0.0, smile=0.3 if t < 2.6 else 0.05, brow=0.3, furrow=0.1 if t < 2.6 else 0.5,
                                                  armR="offer" if 3.4 < t < 5.6 else "relaxed", openR=True),
             cam=cam_push(1.0, 1.06, 540, 860, 7.0), light=dict(GOLDL, rim_point=(80, 6)), grade="fire")

    # G: Khosrow close: he looks down… then: "…I promise."
    LG = L(34.4, "p5s3f")
    G = Shot(3.0, gold(8), lambda t: khosrow_close(t, LG, 40, gx=-0.6 if t > 1.0 else -0.2, gy=0.5 if t < 1.0 else 0.0, brow=0.5, furrow=0.4, sad=0.35,
                                                   smile=0.0, turn=-0.25),
             cam=cam_push(1.0, 1.04, 540, 880, 3.0), light=dict(GOLDL, rim_point=(1000, 6)), grade="fire")

    # H: "But in his heart, he was thinking of Shirin." — he looks away; her face in a soft light
    vis = Vision(760, 560, 0.62, lambda t: ease((t - 0.6) / 1.0) * (1 - ease((t - 3.4) / 0.7)))
    H_ = Shot(4.2, gold(8), lambda t: khosrow_close(t, [], 41, x=420, gx=0.6, gy=-0.3, brow=0.6, furrow=-0.1, sad=0.4, smile=0.1 * ease((t - 1.6) / 0.6),
                                                    turn=0.25),
              cam=cam_push(1.0, 1.04, 480, 880, 4.2), light=dict(GOLDL, rim_point=(1000, 6)), grade="fire", fade_out=0.6, fx=[vis])
    return [A, B, C, D, E, G, H_]


# ================================================================ S4 the king comes back (41.6-64.0)
def s4():
    pl = kbgc("ly_plain_day", lambda: lbg.plain("day"))
    # A: the plain: Khosrow leads the riders of Rome and Iran with banners (narration)
    camA = cam_push(1.25, 1.29, 540, 1900, 5.0)
    r = random.Random(401)
    riders = [(ROMAN if k % 2 else NOBLE_A, r.uniform(-30, 30), 1290 + 40 * (k % 3), 0.34 + 0.03 * (k % 3), k) for k in range(8)]

    def midA(t):
        adv = 70 * t
        o = (banner(t, 860 + adv, 790, 170, 100, col="#6a2a6a", edge="#d8b45a", pole=480)
             + banner(t + 0.8, 420 + adv, 820, 160, 96, col=KHOS_TEAM, edge="#f0d48a", pole=460))
        for S_, j, y, s, k in sorted(riders, key=lambda a: a[2]):
            x = 1180 - 150 * k + adv + j
            q = P(turn=0.4, gx=0.85, gy=0.0, furrow=0.4, armL="forward", armR=("ik", -150, 300), propR="spear", wind=0.6, blink=blink_at(t, 40 + k), legs="none")
            hk = ROME_HORSE if S_ is ROMAN else dict(col="#6b4426", mane="#1d120c", blanket=KHOS_TEAM)
            o += shadow(x, y, s, col="#5a4020", a=0.2) + mounted2(S_, q, t, x, y, s, gait="walk", seed=40 + k, **hk)
        kx = 520 + adv
        kq = P(turn=0.4, gx=0.85, gy=0.0, brow=0.5, furrow=0.5, armL="forward", armR="forward", wind=0.6, blink=blink_at(t, 49), legs="none")
        return o + shadow(kx, 1420, 0.46, col="#5a4020", a=0.2) + mounted2(KHOSROW_KING, kq, t, kx, 1420, 0.46, gait="walk", seed=49, far_col=KHOSROW_FAR,
                                                                           **KHOSROW_HORSE)
    A = Shot(5.0, pl, midA, cam=camA, bg_par=1.0, light=PLAINL, sun=SUN_PLAIN, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 401, (240, 220, 190), (0, 400, W, 1500), (-20, -4), amax=60)])

    # B: Khosrow close, his hand raised to Bahram's men: "Soldiers of Iran! I am your king. Come back to me!"
    plb = kbgc("ly_plain_day", lambda: lbg.plain("day"), 7)
    LB = L(46.6, "p5s4b")
    B = Shot(4.6, plb, lambda t: khosrow_rides(t, LB, 50, gait="stand", gx=0.85, gy=0.0, brow=0.6, furrow=0.5, smile=0.0,
                                                armR="raise" if 0.4 < t < 3.8 else "forward", openR=True),
             cam=cam_push(1.0, 1.05, 520, 860, 4.6), light=PLAINL, sun=SUN_PLAIN)

    # C: Bahram's men lower their spears and walk over to the king (to the left); Bahram, alone, turns his black horse and gallops away
    # to the east (narration)
    soldiers = [(530 - 75 * k + r.uniform(-15, 15), 1330 + 50 * (k % 3), 0.3 + 0.03 * (k % 3), r.uniform(0, 6), k) for k in range(9)]

    def midC(t):
        o = ""
        for x0, y, s, ph, k in sorted(soldiers, key=lambda a: a[1]):
            go = ease((t - 0.4 - 0.25 * k) / 0.6)
            x = x0 - 120 * max(0.0, t - 0.4 - 0.25 * k)
            low = ease((t - 0.2 - 0.25 * k) / 0.5)
            q = P(legs="walk" if go > 0.2 else "stand", phase=t * 4.4 + ph, turn=-0.4, gx=-0.8, gy=0.0, furrow=0.3, smile=0.1 * low,
                  armR=("ik", lerp(-150, -120, low), lerp(260, 380, low)), propR=("spear", lerp(0, 70, low)), armL="relaxed",
                  blink=blink_at(t, 60 + k), breathe=math.sin(t * 2 + ph))
            o += shadow(x, y, s, col="#5a4020", a=0.2) + at_feet(REBEL, q, t, x, y, s)
        turn_ = ease((t - 2.4) / 0.4)
        bx = 852 + (0 if t < 2.6 else 160 * (t - 2.6) + 60 * (t - 2.6) ** 2)
        bq = P(turn=-0.4 if turn_ < 0.5 else 0.4, gx=-0.85 if turn_ < 0.5 else 0.85, gy=0.0, furrow=0.9, brow=-0.2, armL="forward", armR="forward",
               wind=0.9, blink=blink_at(t, 70), legs="none")
        gait = "stand" if t < 2.6 else "gallop"
        b = dust_trail(t, bx - 80, 1300, 0.74) if t > 2.6 else ""
        b += mounted2(BAHRAM, bq, t, bx, 1300, 0.78, col="#141418", mane="#050508", blanket="#2a1a1e", gait=gait, seed=71, flip=turn_ < 0.5,
                      far_col="#08080c")                                  # a little further back than his men, so as big as they are (rider = 0.31 x horse)
        return b + o
    C = Shot(3.8, pl, midC, cam=cam_push(1.25, 1.27, 540, 1900, 3.8), bg_par=1.0, light=PLAINL, sun=SUN_PLAIN, bloom=0.5,
             fx=[Motes(30, 402, (240, 220, 190), (0, 400, W, 1500), (-20, -4), amax=60)])

    # C2: far away on the plain Bahram gallops on alone, looks back once, and is gone ("…and Bahram fled to the east.")
    def midC2(t):
        x = 420 + 150 * t
        back = ease((t - 0.7) / 0.25) * (1 - ease((t - 1.7) / 0.25))
        q = P(turn=lerp(0.4, -0.45, back), gx=lerp(0.85, -0.9, back), gy=0.0, furrow=0.9, brow=-0.1, armL="forward", armR="forward", wind=1.0, blink=0.0, legs="none")
        return (dust_trail(t, x - 40, 1150, 0.44) + shadow(x, 1152, 0.4, col="#5a4020", a=0.2)
                + mounted2(BAHRAM, q, t, x, 1150, 0.44, col="#141418", mane="#050508", blanket="#2a1a1e", gait="gallop", seed=73, far_col="#08080c"))
    C2 = Shot(3.4, pl, midC2, cam=cam_push(1.5, 1.56, 760, 1180, 3.4, 0, 0, -250, -250), bg_par=1.0, light=PLAINL, sun=SUN_PLAIN, bloom=0.5,
              fx=[Motes(30, 403, (240, 220, 190), (0, 400, W, 1500), (-20, -4), amax=60)], fade_out=0.5)

    # D: Mada'in, the throne hall: Khosrow on his throne again, Maryam standing beside him (narration)
    hall = kbgc("palace_hall", zbg.palace_hall)

    def midD(t):
        mq = P(turn=-0.3, gx=-0.6, gy=0.1, smile=0.3, brow=0.3, furrow=0.1, armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, 81),
               breathe=math.sin(t * 2))
        neck_y = 1190 - FEET * MARYAM["bs"] * 0.34
        o = khosrow_on_throne(t, 80, smile=0.3, gy=0.2, gx=0.3)
        o += at_feet(MARYAM, mq, t, 730, 1190, 0.34) + pendant(730, neck_y, 0.34 * MARYAM["bs"])
        for k, (S_, x, y, s, side) in enumerate(((COURTIER, 150, 1420, 0.38, 1), (GUARD, 290, 1460, 0.4, 1), (GUARD, 990, 1440, 0.38, -1),
                                                  (COURTIER, 870, 1405, 0.37, -1))):
            bow = ease((t - 1.0 - 0.2 * k) / 0.5)
            q = P(turn=0.45 * side, gx=0.8 * side, gy=-0.2 + 0.5 * bow, nod=14 * bow, furrow=0.2, armL="chest" if S_ is COURTIER else "relaxed",
                  armR="relaxed", blink=blink_at(t, 82 + k), breathe=math.sin(t * 2 + k))
            if S_ is GUARD:
                q["armR"] = ("ik", -150, 260); q["propR"] = "spear"
            o += at_feet(S_, q, t, x, y, s)
        return o
    D = Shot(5.6, hall, midD, cam=cam_push(1.0, 1.08, 540, 1000, 5.6), light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_in=0.4, fade_out=0.5,
             fx=[Motes(40, 403, (255, 240, 210), (200, 300, 900, 1500), (8, 14), amax=70)])
    return [A, B, C, C2, D]


# ================================================================ S5 Armenia: the empty seat, the queen, the news (64.0-89.6)
def clay_lamp(x, y, k, t):
    """a small clay oil lamp on a low stand; k 0..1 the flame"""
    o = (f'<path d="M {x - 26} {y + 70} L {x + 26} {y + 70} L {x + 12} {y + 10} L {x - 12} {y + 10} Z" fill="#6a4424" stroke="{OUT}" stroke-width="3"/>'
         f'<path d="M {x - 34} {y + 10} C {x - 30} {y - 14}, {x + 30} {y - 14}, {x + 40} {y} L {x + 54} {y - 8} L {x + 44} {y + 8} C {x + 30} {y + 14}, '
         f'{x - 30} {y + 14}, {x - 34} {y + 10} Z" fill="#b4693a" stroke="{OUT}" stroke-width="3"/>')
    if k > 0.02:
        fl = (0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3)) * k
        w = min(1.0, 0.2 + 0.95 * fl)                                  # a dying flame gets thinner as well as shorter
        X = lambda dx: f"{x + 52 + (dx - 52) * w:.2f}"
        o += (f'<path d="M {X(50)} {y - 8} C {X(40)} {y - 30 * fl}, {X(50)} {y - 50 * fl}, {X(52)} {y - 66 * fl - 4} C {X(58)} {y - 48 * fl}, '
              f'{X(64)} {y - 28 * fl}, {X(54)} {y - 8} Z" fill="#ffb040"/>'
              f'<path d="M {X(51)} {y - 10} C {X(47)} {y - 24 * fl}, {X(51)} {y - 34 * fl}, {X(52)} {y - 42 * fl - 4} C {X(55)} {y - 32 * fl}, '
              f'{X(58)} {y - 22 * fl}, {X(54)} {y - 10} Z" fill="#fff2b0"/>')
    return o


def crown_on_cushion(x, y, s=1.0):
    """Mahin Banu's crown of silver leaves lying on a red cushion"""
    o = (f'<ellipse cx="{x}" cy="{y + 30 * s}" rx="{150 * s}" ry="{34 * s}" fill="#000" opacity="0.25"/>'
         f'<path d="M {x - 140 * s} {y + 20 * s} C {x - 150 * s} {y - 40 * s}, {x + 150 * s} {y - 40 * s}, {x + 140 * s} {y + 20 * s} C {x + 120 * s} {y + 44 * s}, '
         f'{x - 120 * s} {y + 44 * s}, {x - 140 * s} {y + 20 * s} Z" fill="#8a1a24" stroke="{OUT}" stroke-width="3"/>'
         f'<path d="M {x - 120 * s} {y - 4 * s} C {x - 60 * s} {y - 26 * s}, {x + 60 * s} {y - 26 * s}, {x + 120 * s} {y - 4 * s}" stroke="#e0b040" stroke-width="{4 * s}" fill="none"/>')
    for k in range(7):
        a = -60 + 20 * k
        lx = x + 52 * s * math.sin(math.radians(a)); ly = y - 34 * s - 10 * s * math.cos(math.radians(a))
        o += (f'<ellipse cx="{lx:.1f}" cy="{ly - 14 * s:.1f}" rx="{8 * s:.1f}" ry="{18 * s:.1f}" transform="rotate({a:.0f},{lx:.1f},{ly:.1f})" '
              f'fill="#d8dce4" stroke="#4a4e58" stroke-width="2"/>')
    o += f'<ellipse cx="{x}" cy="{y - 30 * s}" rx="{58 * s}" ry="{14 * s}" fill="none" stroke="#c8ccd6" stroke-width="{7 * s}"/>'
    return o


def s5():
    # A: Mahin Banu's tent at night: her cushion empty, her silver crown on it; the lamp beside it flickers and goes out (narration)
    tent = kbgc("rich_tent_night_nolamp", lambda: lbg.rich_tent("night", None))
    out_t = AU.LAMP_OUT - AU.LAMP
    lamp_xy = (660, 1220)

    def midA(t):
        k = 1.0 if t < out_t - 0.5 else max(0.0, 1 - (t - (out_t - 0.5)) / 0.5)
        return crown_on_cushion(420, 1300, 1.1) + clay_lamp(lamp_xy[0], lamp_xy[1], k, t)

    def dark(im, t):
        d = ImageDraw.Draw(im, "RGBA")
        if t >= out_t:
            for j in range(7):
                age = t - out_t - j * 0.18
                if age > 0:
                    sx, sy = cam_xy(cam_push(1.5, 1.56, 560, 1900, 5.4), t, lamp_xy[0] + 52, lamp_xy[1] - 20)
                    y = sy - age * 80 - j * 7; x = sx + 16 * math.sin(age * 2.4 + j); rr = 7 + age * 10
                    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(160, 150, 150, int(max(0, 70 - age * 22))))
            im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 10, int(255 * min(0.55, (t - out_t) * 0.8)))))
    glow = SoftLight(lambda t: cam_xy(cam_push(1.5, 1.56, 560, 1900, 5.4), t, lamp_xy[0] + 52, lamp_xy[1] - 30), 300, lambda t: 1.0 if t < out_t - 0.5 else max(0.0, 1 - (t - (out_t - 0.5)) / 0.5),
                     col=(255, 190, 110), a=0.5)
    camA = cam_push(1.5, 1.56, 560, 1900, 5.4)
    A = Shot(5.4, tent, midA, cam=camA, bg_par=1.0, light=TENTN, grade="fire", bloom=0.6, fade_in=0.5, fade_out=0.3, fx=[glow, dark])

    # B: Armenia by day: Shirin, queen now, stands before her blue pavilion; her ladies and her people bow (narration)
    mt = meadow("day", tall=True)
    camB = cam_push(1.0, 1.04, 540, 1300, 4.6, 0, 0, -300, -300)
    people = [(LADY_A, 300, 1500, 0.44, 1), (LADY_B, 190, 1540, 0.46, 1), (LADY_C, 790, 1500, 0.44, -1), (MAID, 900, 1545, 0.46, -1)]

    def midB(t):
        sq = P(turn=0.0, gx=0.0, gy=0.0, smile=0.15, sad=0.2, brow=0.4, armL="relaxed", armR="relaxed", wind=0.4, blink=blink_at(t, 90),
               breathe=math.sin(t * 2))
        o = shadow(545, 1480, 0.47) + at_feet(SHIRIN, sq, t, 545, 1480, 0.47)
        for k, (S_, x, y, s, side) in enumerate(people):
            bow = ease((t - 0.8 - 0.2 * k) / 0.5)
            q = P(turn=0.4 * side, gx=0.8 * side, gy=-0.1 + 0.6 * bow, nod=16 * bow, smile=0.3, armL="chest", armR="relaxed", wind=0.4,
                  blink=blink_at(t, 91 + k), breathe=math.sin(t * 2 + k))
            o += shadow(x, y, s) + at_feet(S_, q, t, x, y, s)
        return o
    B = Shot(4.6, mt, midB, cam=camB, bg_par=1.0, light=ARMDAY, bloom=0.5, fade_in=0.4, fx=[Petals(12, 501)])

    armb = kbgc("armenia_day", lambda: kbg.armenia("day"), 7)
    # C: Lady A close, sorry to say it: "My queen, news from Mada'in. Khosrow is king again…" — "…and he has married the emperor's daughter."
    LC = L(74.0, "p5s5c", "p5s5d")
    C = Shot(6.4, armb, lambda t: lady_close(LADY_A, t, LC, 92, gx=0.6, gy=0.0 if t < 4.2 else 0.4, sad=0.2 + 0.4 * ease((t - 4.0) / 0.5), brow=0.6,
                                             furrow=-0.2, armL="chest" if t > 4.2 else "relaxed", armR="relaxed", turn=0.25),
             cam=cam_push(1.0, 1.05, 540, 860, 6.4), light=ARMDAY)
    # D: Shirin close, stunned: "Married…? So he has forgotten me."
    LD = L(80.4, "p5s5e")
    D = Shot(3.4, armb, lambda t: shirin_close(t, LD, 93, gx=-0.6 if t < 1.2 else -0.2, gy=0.0 if t < 1.2 else 0.5, brow=0.85, furrow=-0.5,
                                               sad=0.4 + 0.4 * ease((t - 1.0) / 0.6), smile=0.0, armR="chest" if t > 1.4 else "relaxed"),
             cam=cam_push(1.0, 1.05, 540, 860, 3.4), light=ARMDAY)
    # E: Shirin close, quietly decided, looking far away: "I will leave Armenia… and live near him, even if he never comes."
    LE = L(83.8, "p5s5f")
    E = Shot(5.8, armb, lambda t: shirin_close(t, LE, 94, gx=0.5, gy=-0.2, brow=0.6, furrow=-0.2, sad=0.5, smile=0.2 * ease((t - 3.2) / 0.8),
                                               turn=0.15, armR="chest" if t < 2.6 else "relaxed"),
             cam=cam_push(1.0, 1.06, 540, 860, 5.8), light=ARMDAY, fade_out=0.6, fx=[Petals(8, 502)])
    return [A, B, C, D, E]


# ================================================================ S6 the palace on the plain, the milk, Farhad (89.6-125.6, end card 120.4)
def s6():
    # A: the hot, dry plain: Shirin rides slowly on Shabdiz towards her small palace among a few palms (narration)
    pl = kbgc("zh_plain", zbg.plain)

    def midA(t):
        u = ease(t / 6.6)
        x = lerp(1180, 520, u)
        q = P(turn=-0.4, gx=-0.85, gy=0.0, sad=0.4, brow=0.5, furrow=-0.1, armL="forward", armR="forward", wind=0.6, blink=blink_at(t, 100), legs="none")
        return shadow(x, 1242, 0.44, col="#6a4a20", a=0.22) + on_shabdiz_flip(SHIRIN_CLOAK, q, t, x, 1240, 0.44, gait="walk" if t < 6.6 else "stand",
                                                                                 seed=17)
    A = Shot(8.2, pl, midA, cam=cam_push(1.0, 1.06, 640, 1150, 8.2), light=HOTL, sun=SUN_HOT, bloom=0.6, fade_in=0.5,
             fx=[Motes(40, 601, (255, 236, 200), (0, 400, W, 1500), (-30, -6), amax=70)])

    # B: at the palace gate, by the bench with the big milk jars: "Shapur, my shepherds bring me milk from the far hills every day. It's so far!"
    gate = kbgc("zh_gate", zbg.gate)
    LB = L(97.8, "p5s6b")

    def midB(t):
        sq = tp(LB, t, 101, turn=0.3, gx=0.7, gy=0.0, brow=0.6, furrow=-0.2, sad=0.2, smile=0.1, armL="relaxed",
                armR="offer" if 2.6 < t < 5.4 else "relaxed", openR=True, wind=0.3)
        pq = P(turn=-0.3, gx=-0.7, gy=0.0, brow=0.5, smile=0.3, armL="relaxed", armR="relaxed", wind=0.3, blink=blink_at(t, 102), breathe=math.sin(t * 2))
        return (shadow(360, 1735, 0.62, col="#4a3018", a=0.25) + at_feet(SHIRIN_CLOAK, sq, t, 360, 1735, 0.62)
                + shadow(700, 1745, 0.64, col="#4a3018", a=0.25) + at_feet(SHAPUR, pq, t, 700, 1745, 0.64))
    B = Shot(7.2, gate, midB, cam=cam_push(1.0, 1.05, 540, 1100, 7.2), light=GATEL, sun=(900, 500, 900, (0.08, 0.06, 0.03)), bloom=0.5)

    gb = kbgc("zh_gate", zbg.gate, 8)
    # C: Shapur close, thinking aloud: "Then we need a stone channel… from the hills to your palace."
    LC = L(105.0, "p5s6c")
    C = Shot(5.8, gb, lambda t: shapur_close(t, LC, 103, gx=0.6, smile=0.35, brow=0.6, armL="offer" if 2.8 < t < 5.0 else "relaxed", openL=True),
             cam=cam_push(1.0, 1.04, 540, 860, 5.8), light=GATEL)
    # D: Shirin close: "Through the rocks? Who can cut stone like that?"
    LD = L(110.8, "p5s6d")
    D = Shot(3.8, gb, lambda t: shirin_close(t, LD, 104, S=SHIRIN_CLOAK, gx=-0.6, brow=0.85, furrow=-0.4, smile=0.1, sad=0.1),
             cam=cam_push(1.0, 1.04, 540, 860, 3.8), light=GATEL)
    # E1: Shapur close, leaning in: "I know a man who cuts stone like wax. His name is Farhad."
    LE = L(114.6, "p5s6e")
    E1 = Shot(5.8, gb, lambda t: shapur_close(t, LE, 105, gx=0.6, smile=0.3 + 0.3 * ease((t - 3.0) / 0.5), brow=0.7, furrow=-0.1,
                                              armL="offer" if 0.6 < t < 2.8 else "relaxed", openL=True),
              cam=cam_push(1.0, 1.06, 540, 860, 5.8), light=GATEL, fade_out=0.5)

    # E2: Mount Bisotun at night: a giant, only a dark shape against the moonlit rock, strikes it again and again (the end card over it)
    bis = kbgc("bisotun_night", lambda: kbg.bisotun("night"))
    x, y, s = FX_AT
    T0 = AU.END_CARD
    strikes = [ts - T0 for ts in AU.STRIKES]
    camE = cam_push(1.0, 1.05, 600, 900, 5.2)

    def body(t):
        return at_feet(FARHAD_DARK, farhad_q(t, strikes), t, x, y, s)
    E2 = Shot(5.2, bis, None, cam=camE, light=NIGHTM, grade="night", bloom=0.7, fade_in=0.4, fade_out=1.0,
              fx=[Glow(lambda t: cam_xy(camE, t, *kbg.BIS_MOON), 240, (210, 225, 255), 0.28), silhouettes(camE, body),
                  Sparks(strikes, lambda ts: cam_xy(camE, ts, *pick_head(farhad_q(ts, strikes), x, y, s)), 13)])
    return [A, B, C, D, E1, E2]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
