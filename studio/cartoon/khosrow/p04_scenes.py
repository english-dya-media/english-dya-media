"""Part 4 · The Rebel General — 2D cartoon. Timing matches khosrow/p04_audio.py
(scene starts s1 0, s2 6.4, s3 11.0, s4 49.4, s5 84.0, s6 102.0; end card 134.0; total 139.2).
New here: Khosrow as king (cast KHOSROW_KING), the rebel general Bahram Chubin and his men in black (BAHRAM, REBEL), the polo field
(kbg.polo, a 3600 x 2400 strip cropped and moved for tracking shots) with polo sticks (chars prop "polo") and a ball. Romance stays modest:
Khosrow and Shirin stand a step apart and Shirin asks to be his wife by marriage."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Embers, svg_render
from chars import pose, horse, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, rider, lw_for, Glow, random_spec
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, seated, feet_ik, hand_at, birds, walk_shadow, SoftLight, court, HALL_KING
from p02_scenes import (kbgc, meadow, shadow, Petals, shirin_close, lady_close, on_shabdiz, shabdiz, mounted2, dust_trail,
                        KHOSROW_HORSE, KHOSROW_FAR, MORNING, SUN_MORNING, DAWNK, SUN_DAWNK, SUNRISE, SHABDIZ)
from p03_scenes import on_shabdiz_flip, banu_close, DAYK, SUN_DAYK, DUSKM, SUN_DUSK
import p04_audio as AU

POLOL = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))        # the polo field by day
SUN_POLO = (900, 260, 900, (0.08, 0.07, 0.04))
CAMPL = dict(rim=(5, -2), rim_col=(1.0, 0.9, 0.75), ramp=(0, W, 0.9, 1.04), ambient=(0.94, 0.92, 0.92))         # Bahram's camp, a grey day
HALLN = dict(point=(540, 900, 1000, 0.45, 1.1, (1.0, 0.6, 0.3)), rim_point=(540, 6), rim_col=(1.0, 0.68, 0.36), ambient=(0.8, 0.76, 0.86))
NIGHTP = dict(ambient=(0.55, 0.6, 0.85), rim=(4, -2), rim_col=(0.8, 0.86, 1.0), rim_str=0.8, ramp=(0, W, 0.9, 1.04))    # the plain at night
FEASTL = dict(point=(540, 1000, 1000, 0.6, 1.15, (1.0, 0.62, 0.32)), rim_point=(540, 6), rim_col=(1.0, 0.7, 0.4), ambient=(0.92, 0.86, 0.86))
MOONL = dict(ambient=(0.62, 0.66, 0.88), rim=(-5, -2), rim_col=(0.82, 0.88, 1.0), rim_str=0.85, ramp=(0, W, 1.06, 0.9))  # the moon at the left
DAWNA = dict(ambient=(0.86, 0.82, 0.92), rim=(5, -2), rim_col=(1.0, 0.78, 0.66), rim_str=0.85, ramp=(0, W, 0.9, 1.05))
SHIRIN_TEAM = "#5a9ad0"        # the blankets of Shirin's side
KHOS_TEAM = "#a01c2a"          # the blankets of Khosrow's side


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- close shots
def rider_close(S, t, lines, seed, x=440, gait="stand", sc=2.4, neck_y=980, flip=False, horse_kw=None, **kw):
    """a rider close: head and shoulders, the horse's neck and head reaching to the side he faces (flip=True: facing left)"""
    base = dict(turn=0.35, gx=0.7, gy=0.0, brow=0.5, furrow=0.2, smile=0.0, armL="forward", armR="forward", wind=0.8)
    base.update(kw)
    q = tp(list(lines), t, seed, **base) if lines is not None else P(**base)
    q["legs"] = "none"
    y = neck_y + (404 + 330 * 0.31 * S["bs"]) * sc
    hk = dict(horse_kw or {})
    if hk.pop("shabdiz", False):
        if flip:
            return on_shabdiz_flip(S, q, t, x, y, sc, gait=gait, seed=seed)
        return on_shabdiz(S, q, t, x, y, sc, gait=gait, seed=seed)
    return mounted2(S, q, t, x, y, sc, gait=gait, seed=seed, flip=flip, **hk)


def khosrow_rides(t, lines, seed, **kw):
    kw.setdefault("horse_kw", dict(far_col=KHOSROW_FAR, **KHOSROW_HORSE))
    return rider_close(KHOSROW_KING, t, lines, seed, **kw)


def shirin_rides(t, lines, seed, **kw):
    """Shirin close on Shabdiz, facing left (towards Khosrow)"""
    base = dict(x=640, flip=True, turn=0.35, gx=0.7, horse_kw=dict(shabdiz=True))
    base.update(kw)
    return rider_close(SHIRIN, t, lines, seed, **base)


def khosrow_close(t, lines, seed, S=None, x=540, y=1000, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.05, smile=0.1, brow=0.5, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(S or KHOSROW_KING, tp(list(lines), t, seed, **base), t, x, y, 1.05)


def counsellor_close(t, lines, seed, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.0, brow=0.6, furrow=0.4, sad=0.2, armL="relaxed", armR="relaxed", wind=0.2)
    base.update(kw)
    return at_neck(COUNSELLOR, tp(list(lines), t, seed, **base), t, 540, 1000, 1.0)


# ---------------------------------------------------------------- backgrounds of this part
def polo_full():
    """the polo strip with the spectators on the far side: Mahin Banu under her canopy with two of her ladies, servants and guards along
    the side line"""
    def build():
        im = bgs.cached("kh_polo_day", kbg.polo).copy()
        r = random.Random(4401)
        body = ""
        cx, fy = kbg.POLO_CANOPY
        body += seated(MAHIN_BANU, P(legs="sit", turn=0.0, gx=0.2, gy=0.2, smile=0.4, armL="relaxed", armR="relaxed", blink=0.0), 0.0, cx, fy - 2, 0.1)
        for S_, dx, tn in ((LADY_A, -95, 0.2), (MAID, 100, -0.2)):
            body += at_feet(S_, P(turn=tn, gx=tn * 2, smile=0.4, armL="relaxed", armR="chest", blink=0.0), 0.0, cx + dx, fy, 0.105)
        for k, x in enumerate(list(range(180, 3500, 230))):
            if abs(x - cx) < 240 or abs(x - 2970) < 120:
                continue
            S_ = random_spec(r, ("man", "man", "woman", "man"))
            q = P(turn=r.uniform(-0.3, 0.3), gx=r.uniform(-0.6, 0.6), armL=r.choice(["relaxed", "chest", "raise"]), armR=r.choice(["relaxed", "hip"]), blink=0.0)
            body += at_feet(S_, q, r.uniform(0, 3), x + r.uniform(-30, 30), kbg.POLO_SIDE - 6 + r.uniform(-3, 3), 0.095 * r.uniform(0.94, 1.06))
        im.alpha_composite(svg_render(body, kbg.POLO_W, kbg.POLO_H))
        return im
    return bgs.cached("kh_polo_full", build)


def polo_crop(off, top=kbg.POLO_TOP):
    full = polo_full()
    off = max(0, min(kbg.POLO_W - W, int(off)))
    top = max(0, min(kbg.POLO_H - H, int(top)))
    return full.crop((off, top, off + W, top + H))


def polo_still(off, top, blur):
    return bgs.cached(f"kh_polo_{int(off)}_{int(top)}_b{blur}", lambda: polo_crop(off, top).filter(ImageFilter.GaussianBlur(blur)))


def hall_night():
    """the white and gold throne hall (zbg.palace_hall) at night: dark and blue, the two hanging lamps lit"""
    def build():
        base = bgs.cached("kh_palace_hall", zbg.palace_hall).convert("RGB")
        f = np.asarray(base).astype(np.float32) / 255
        f = f * np.array([0.30, 0.30, 0.42], np.float32)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        for lx, ly, rr, a in ((170, 545, 520, 0.55), (910, 545, 520, 0.55), (540, 960, 700, 0.22)):
            g = np.clip(1 - np.sqrt((xx - lx) ** 2 + (yy - ly) ** 2) / rr, 0, 1) ** 2
            f = f + g[..., None] * np.array([1.0, 0.62, 0.28], np.float32) * a
        im = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
        d = ImageDraw.Draw(im, "RGBA")
        for lx in (170, 910):
            d.ellipse((lx - 16, 530, lx + 16, 562), fill=(255, 220, 150, 230))
        return im
    return bgs.cached("kh_palace_hall_night", build)


def hall_night_blur(r=8):
    return bgs.cached(f"kh_palace_hall_night_b{r}", lambda: hall_night().filter(ImageFilter.GaussianBlur(r)))


def banner(t, x, y, w, h, col="#121216", edge="#7a1a1e", speed=5.0, pole=700):
    """a banner waving on its pole (as in babak/p02_scenes.py): the pole at x, the cloth's top at y, flying to the left"""
    n = 14; top, bot = [], []
    for i in range(n + 1):
        u = i / n
        wave = (8 + 20 * u) * math.sin(t * speed - u * 7.0)
        top.append((x - w * u, y + wave + 5 * u)); bot.append((x - w * u * 0.96, y + h + wave * 1.1 + 12 * u))
    d = "M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in top + bot[::-1]) + " Z"
    stripe = "M " + " L ".join(f"{a:.1f} {b + h * 0.14:.1f}" for a, b in top[:-1])
    return (f'<rect x="{x - 4}" y="{y - 30}" width="8" height="{pole}" fill="#2a1a12" stroke="#120a06" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y - 34}" r="9" fill="#8a8a96" stroke="#120a06" stroke-width="2"/>'
            f'<path d="{d}" fill="{col}" stroke="#050506" stroke-width="2.5"/>' + (f'<path d="{stripe}" stroke="{edge}" stroke-width="5" fill="none" opacity="0.9"/>' if edge else ""))


# ---------------------------------------------------------------- polo
def stroke(t, hits, rest=(35.0, 25.0, -35.0)):
    """(upper arm, forearm bend, stick angle from straight down towards the front) of a polo stroke with the front arm (armL) of a rider
    facing right: raised behind the head, swung down and forward through the ball at each time in hits, a follow-through, back to rest"""
    up, hit_, thru = (172.0, 28.0, 205.0), (24.0, 6.0, 10.0), (112.0, 12.0, 128.0)

    def mix(a, b, u):
        return tuple(lerp(x, y, u) for x, y in zip(a, b))
    for th in hits:
        if th - 1.0 <= t < th - 0.3:
            return mix(rest, up, ease((t - (th - 1.0)) / 0.7))
        if th - 0.3 <= t < th:
            return mix(up, hit_, ((t - (th - 0.3)) / 0.3) ** 1.6)
        if th <= t < th + 0.4:
            return mix(hit_, thru, ease((t - th) / 0.4))
        if th + 0.4 <= t < th + 1.1:
            return mix(thru, rest, ease((t - th - 0.4) / 0.7))
    return rest


def polo_q(t, hits, seed, lines=(), **kw):
    a1, a2, phi = stroke(t, hits)
    base = dict(turn=0.4, gx=0.85, gy=0.1, brow=0.6, furrow=0.3, smile=0.3, armR="forward", armL=(a1, a2), propL=("polo", -phi), wind=1.0)
    base.update(kw)
    q = tp(list(lines), t, seed, **base)
    q["legs"] = "none"
    return q


def polo_rider(S, t, x, y, s, seed, hits=(), gait="gallop", horse_kw=None, lines=(), **kw):
    """a rider at full gallop with a polo stick in the front hand (horse facing right); horse_kw: shabdiz=True or the horse's colours"""
    q = polo_q(t, hits, seed, lines, **kw)
    hk = dict(horse_kw or {})
    if hk.pop("shabdiz", False):
        return on_shabdiz(S, q, t, x, y, s, gait=gait, seed=seed)
    return mounted2(S, q, t, x, y, s, gait=gait, seed=seed, **hk)


def stick_head(S, x, y, s, t, hits):
    """where the stick's head is (screen) for a polo_rider S at (x, y, s): the front hand at the end of the arm, plus the stick along its angle"""
    from chars import arm_pts
    a1, a2, phi = stroke(t, hits)
    bs = S["bs"]
    shw = (150 if S["kind"] == "woman" else 172) * S["build"]
    e, h = arm_pts((shw * 0.92, 60), a1, a2, 300, 270, 1)
    fa = a1 - a2
    hx, hy = h[0] + math.sin(math.radians(fa)) * 26, h[1] + math.cos(math.radians(fa)) * 26
    sx, sy = hx + math.sin(math.radians(phi)) * 1060, hy + math.cos(math.radians(phi)) * 1060
    rs = 0.31
    neck_y = -404 - 330 * rs * bs
    return x + (10 + sx * bs * rs) * s, y + (neck_y + sy * bs * rs) * s


def ball_svg(x, y, r):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#f4ecd8" stroke="{OUT}" stroke-width="{max(1.0, r * 0.22):.1f}"/>'
            f'<circle cx="{x - r * 0.3:.1f}" cy="{y - r * 0.3:.1f}" r="{r * 0.32:.1f}" fill="#ffffff" opacity="0.9"/>')


def ball_shadow(x, y, r):
    return f'<ellipse cx="{x:.1f}" cy="{y + r * 0.6:.1f}" rx="{r * 1.3:.1f}" ry="{r * 0.45:.1f}" fill="#20300c" opacity="0.28"/>'


class Flight:
    """the ball: rolling at the stick's head before the hit, then flying from p0 to p1 (strip coords) along an arc of the given height"""
    def __init__(self, t_hit, p0, p1, dur, height, r0, r1):
        self.t_hit, self.p0, self.p1, self.dur, self.h, self.r0, self.r1 = t_hit, p0, p1, dur, height, r0, r1

    def at(self, t):
        u = min(1.0, max(0.0, (t - self.t_hit) / self.dur))
        x = lerp(self.p0[0], self.p1[0], u)
        gy = lerp(self.p0[1], self.p1[1], u)
        y = gy - self.h * 4 * u * (1 - u)
        return x, y, gy, lerp(self.r0, self.r1, u)


def polo_bg(off_fn, top=kbg.POLO_TOP):
    return lambda t: polo_crop(off_fn(t), top)


# ================================================================ S1 the hook (0-6.4): Shirin strikes the ball
HOOK_TOP = 480


def hook_shot(dur, t_hit, off0, off1, x0, x1, chaser=True, seed=0, fade_in=0.4, fade_out=0.0, ball_to=(2985, 1362), shot_t0=0.0):
    """Shirin gallops right on Shabdiz (the strip moving under her), hits the ball at t_hit; it flies between the goal posts"""
    def off(t):
        return lerp(off0, off1, t / dur)

    def sx(t):
        return lerp(x0, x1, ease(t / dur))
    s, yf = 0.8, 1590 - HOOK_TOP              # Shabdiz's scale, Shirin's ground on screen (bg y 1590)
    hx, hy = stick_head(SHIRIN, sx(t_hit), yf, s, t_hit, (t_hit,))
    start = (hx + off(t_hit), hy + HOOK_TOP)
    fl = Flight(t_hit, start, ball_to, 1.15, 330, 11, 6)

    def mid(t):
        o = ""
        if chaser:                           # a crimson rider of Khosrow's side, a length behind
            cx = sx(t) - 430 + 40 * math.sin(t * 1.3)
            o += dust_trail(t, cx - 60, yf - 70, 0.62) + polo_rider(NOBLE_A, t, cx, yf - 70, 0.62, seed + 7, hits=(),
                                                                       horse_kw=dict(col="#6b4426", mane="#1d120c", blanket=KHOS_TEAM),
                                                                       smile=0.0, furrow=0.6, brow=0.4, gx=0.9)
        x = sx(t)
        if t < t_hit:                       # the ball rolls just ahead of Shabdiz's front hooves
            bx, by = stick_head(SHIRIN, x, yf, s, t_hit, (t_hit,))
            bx += (t_hit - t) * 60
            ball = ball_shadow(bx, by, 11) + ball_svg(bx, by - 2 * abs(math.sin(t * 9)), 11)
        else:
            fx_, fy_, gy, r = fl.at(t)
            ball = ball_shadow(fx_ - off(t), gy - HOOK_TOP, r) + ball_svg(fx_ - off(t), fy_ - HOOK_TOP, r)
        o += dust_trail(t, x - 60, yf, s) + polo_rider(SHIRIN, t, x, yf, s, seed, hits=(t_hit,), horse_kw=dict(shabdiz=True),
                                                       smile=0.35 + 0.4 * ease((t - t_hit) / 0.4), brow=0.6, furrow=0.2 - 0.4 * ease((t - t_hit) / 0.4))
        return o + ball
    return Shot(dur, polo_bg(off, HOOK_TOP), mid, cam=cam_push(1.0, 1.03, 540, 900, dur), bg_par=1.0, light=POLOL, sun=SUN_POLO, bloom=0.5,
                fade_in=fade_in, fade_out=fade_out, fx=[Motes(20, 101 + seed, (255, 244, 220), (0, 500, W, 1400), (-60, -4), amax=60)])


def s1():
    A = hook_shot(3.4, AU.HOOK_HIT, 1180, 2240, 330, 470, seed=1)
    LB = L(3.4, "p4s5c")
    B = Shot(3.0, polo_still(1500, HOOK_TOP, 7), lambda t: khosrow_rides(t, LB, 11, gait="walk", gx=0.85, gy=0.1, brow=0.9, furrow=-0.3,
                                                                         smile=0.5 + 0.3 * ease((t - 0.2) / 0.4)),
             cam=cam_push(1.0, 1.04, 520, 860, 3.0), light=POLOL, sun=SUN_POLO, fade_out=0.5)
    return [A, B]


# ================================================================ S2 title (6.4-11.0): Mada'in at dusk
def s2():
    md = kbgc("madain_dusk", lambda: kbg.madain("dusk"))
    return [Shot(4.6, md, lambda t: birds(t, 950, 520, n=5, s=0.8), cam=cam_push(1.0, 1.05, 540, 1000, 4.6), light=DUSKM, sun=SUN_DUSK,
                 bloom=0.7, fade_in=0.4, fade_out=0.5, fx=[Motes(30, 201, (255, 220, 190), (0, 700, W, 1600), (-8, -4), amax=70)])]


# ================================================================ S3 Mada'in: the crown, the rebel, the flight (11.0-49.4)
HALLDAY = dict(rim=(5, -2), rim_col=(1.0, 0.85, 0.6), ramp=(0, W, 0.92, 1.05), ambient=(1.0, 0.97, 0.93))
SUNBEAM = (900, 400, 900, (0.10, 0.07, 0.03))


def khosrow_on_throne(t, seed, lines=(), **kw):
    base = dict(legs="sit", turn=0.0, gx=0.0, gy=0.1, brow=0.2, furrow=0.1, smile=0.2, armL="relaxed", armR="relaxed", cloak_len=0.6)
    base.update(kw)
    return at_neck(KHOSROW_KING, tp(list(lines), t, seed, **base), t, *HALL_KING)


def s3():
    hall = kbgc("palace_hall", zbg.palace_hall)

    # A: the throne hall: Khosrow on his father's throne with the tall crown; the court bows (narration)
    def midA(t):
        bow = ease((t - 1.4) / 0.6) * (1 - ease((t - 4.0) / 0.6))
        o = khosrow_on_throne(t, 31, smile=0.25, gy=0.2)
        people = [(COURTIER, 150, 1420, 0.38, 1), (GUARD, 290, 1460, 0.4, 1), (GUARD, 990, 1440, 0.38, -1), (COURTIER, 870, 1405, 0.37, -1),
                  (COUNSELLOR, 655, 1300, 0.31, -1)]
        for k, (S_, x, y, s, side) in enumerate(people):
            b = bow if S_ is not GUARD else 0.3 * bow
            q = P(turn=0.45 * side, gx=0.8 * side, gy=-0.2 + 0.6 * b, nod=16 * b, furrow=0.2, armL="chest" if S_ is not GUARD else "relaxed",
                  armR="chest" if S_ is COUNSELLOR else "relaxed", blink=blink_at(t, 90 + k), breathe=math.sin(t * 2 + k))
            if S_ is GUARD:
                q["armR"] = ("ik", -150, 260); q["propR"] = "spear"
            o += at_feet(S_, q, t, x, y, s)
        return o
    A = Shot(5.2, hall, midA, cam=cam_push(1.0, 1.08, 540, 1000, 5.2), light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_in=0.4,
             fx=[Motes(40, 301, (255, 240, 210), (200, 300, 900, 1500), (8, 14), amax=70)])

    # B: Bahram Chubin's camp: black tents, black banners; his men in two rows turn to him as he strides out (narration)
    camp = bgs.cached("army_camp", bgs.army_camp)
    r = random.Random(302)
    rows = []
    for side in (-1, 1):
        for j in range(3):
            for i in range(2):
                x = 540 + side * (210 + 120 * j + 40 * i)
                y = 1330 + 70 * i + 10 * j
                rows.append((x, y, 0.27 + 0.05 * i, side, r.uniform(0, 6)))
    rows.sort(key=lambda a: a[1])

    def midB(t):
        o = banner(t, 300, 760, 200, 120) + banner(t + 1.3, 820, 740, 210, 125) + banner(t + 0.6, 560, 690, 170, 105, pole=600)
        for x, y, s, side, ph in rows:
            q = P(turn=-0.45 * side, gx=-0.8 * side, gy=-0.2, furrow=0.6, armR=("ik", -150, 260), propR="spear", armL="relaxed",
                  blink=blink_at(t, int(ph * 10)), breathe=math.sin(t * 2 + ph))
            o += at_feet(REBEL, q, t, x, y, s)
        u = ease(t / 2.6)
        bq = P(legs="walk" if t < 2.6 else "stand", phase=t * 4.6, turn=0.05, gx=0.1, gy=0.0, furrow=0.9, brow=-0.2, smile=0.15,
               armL="relaxed" if t < 3.6 else "fist_up", armR=("ik", -150, 300), propR="sword", wind=0.6, blink=blink_at(t, 33), breathe=math.sin(t * 2))
        bx, by, bsc = 540, lerp(1500, 1600, u), lerp(0.5, 0.56, u)
        return o + shadow(bx, by, bsc, col="#2a1e10", a=0.25) + at_feet(BAHRAM, bq, t, bx, by, bsc)
    B = Shot(6.2, camp, midB, cam=cam_push(1.0, 1.06, 540, 1100, 6.2), light=CAMPL, bloom=0.4, grade="night", fade_in=0.4,
             fx=[Motes(40, 303, (230, 220, 200), (0, 400, W, 1500), (-30, 4), amax=60)])

    # C: Bahram close, scornful: "Khosrow is just a boy. The army is with me… and soon, the throne!"
    campb = bgs.cached("army_camp_b8", lambda: camp.filter(ImageFilter.GaussianBlur(8)))
    LC = L(22.4, "p4s3c")

    def midC(t):
        fist = ease((t - 4.4) / 0.4)
        q = tp(LC, t, 34, turn=0.15, gx=0.35, gy=0.0, furrow=0.9, brow=-0.2, smile=0.3 * (1 - fist) + 0.1, armL="fist_up" if t > 4.3 else "relaxed",
               armR="relaxed", wind=0.6)
        return banner(t, 220, 560, 180, 110, pole=500) + at_neck(BAHRAM, q, t, 560, 1000, 1.05)
    C = Shot(6.0, campb, midC, cam=cam_push(1.0, 1.05, 540, 860, 6.0), light=CAMPL, grade="night", fade_out=0.4)

    # D: the hall at night: the old counsellor hurries in with a lamp to the young king by the throne: "My king, Bahram is coming…"
    hn = hall_night()
    LD = L(28.4, "p4s3d")

    def midD(t):
        u = ease(t / 1.4)
        cx = lerp(160, 330, u)
        cq = tp(LD, t, 35, legs="walk" if t < 1.4 else "stand", phase=t * 4.2, turn=0.35, gx=0.75, gy=0.0, brow=0.7, furrow=0.5, sad=0.3,
                armR="hold_lantern", propR="lantern", armL="offer" if 1.6 < t < 4.0 else "relaxed", openL=True, wind=0.2)
        kq = P(turn=-0.35, gx=-0.75, gy=0.0, brow=0.7, furrow=0.3 + 0.4 * ease((t - 3.0) / 0.6), sad=0.2, armL="relaxed", armR="relaxed",
               wind=0.2, blink=blink_at(t, 36), breathe=math.sin(t * 2))
        return (shadow(cx, 1700, 0.62, col="#0a0606", a=0.35) + at_feet(COUNSELLOR, cq, t, cx, 1700, 0.62)
                + shadow(760, 1710, 0.66, col="#0a0606", a=0.35) + at_feet(KHOSROW_KING, kq, t, 760, 1710, 0.66))
    lan = lambda t: (lerp(160, 330, ease(t / 1.4)) - 0.62 * 150, 1700 - 0.62 * 760)
    D = Shot(5.2, hn, midD, cam=cam_push(1.0, 1.05, 560, 1000, 5.2), light=HALLN, grade="fire", bloom=0.6, fade_in=0.5,
             fx=[Glow(lan, 170, (255, 190, 110), 0.45)])

    # E: Khosrow close, by lamplight: "And my soldiers are leaving me… I can't fight him. Not now."
    hnb = hall_night_blur()
    LE = L(33.6, "p4s3e")
    E = Shot(4.4, hnb, lambda t: khosrow_close(t, LE, 37, gx=-0.4, gy=0.2 if t < 1.8 else 0.0, brow=0.7, furrow=0.5, sad=0.5, smile=0.0, turn=-0.25,
                                               armR="chest" if 1.9 < t < 3.6 else "relaxed"),
             cam=cam_push(1.0, 1.04, 540, 880, 4.4), light=dict(HALLN, rim_point=(1000, 6)), grade="fire")

    # F: the counsellor close: "Then go, my king. Stay alive… and come back."
    LF = L(38.0, "p4s3f")
    F = Shot(4.8, hnb, lambda t: counsellor_close(t, LF, 38, gx=0.6, sad=0.4, brow=0.7, furrow=0.2, armL="offer" if 0.4 < t < 2.4 else "relaxed",
                                                  openL=True, armR="hold_lantern", propR="lantern"),
             cam=cam_push(1.0, 1.04, 540, 860, 4.8), light=dict(HALLN, rim_point=(80, 6)), grade="fire", fade_out=0.5)

    # G: night on the plain: Bahram's torches stream towards the city; far from them, Khosrow and two riders gallop away (narration)
    np_ = bgs.cached("night_plain", bgs.night_plain)

    def midG(t):
        o = ""
        for k, (S_, dx, dy, col, bl) in enumerate(((NOBLE_B, 120, -4, "#4a2e1a", KHOS_TEAM), (KHOSROW_KING, 0, 0, KHOSROW_HORSE["col"], KHOS_TEAM),
                                                    (NOBLE_A, 230, 3, "#6b4426", KHOS_TEAM))):
            x = lerp(860, 60, t / 6.6) + dx
            q = P(turn=-0.4, gx=-0.85, gy=0.0, furrow=0.6, brow=0.5, sad=0.3, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 40 + k), legs="none")
            far = KHOSROW_FAR if S_ is KHOSROW_KING else None
            o += mounted2(S_, q, t, x, 1052 + dy, 0.2, col=col, mane="#c8c0b0" if S_ is KHOSROW_KING else "#1d120c", blanket=bl, gait="gallop",
                          seed=41 + k, flip=True, far_col=far)
        return o
    G = Shot(6.6, np_, midG, cam=cam_push(1.0, 1.1, 420, 1040, 6.6), light=NIGHTP, grade="night", bloom=0.7, fade_in=0.5, fade_out=0.8,
             fx=[Embers(30, 304, (0, 1060, 1080, 1600), (20, 60), color=(255, 190, 110))])
    return [A, B, C, D, E, F, G]


# ================================================================ S4 Armenia: the meeting, the feast (49.4-84.0)
def s4():
    mt = meadow("morning", tall=True)
    # A: Armenia, morning: Shirin walks out of her pavilion with two of her ladies (narration); the view lifted
    camA = cam_push(1.0, 1.03, 540, 1300, 5.0, 0, 0, -300, -300)
    walkers = [(LADY_B, 330, 1470, 0.44, 0.3, 51), (SHIRIN, 520, 1500, 0.47, 0.0, 52), (LADY_C, 710, 1478, 0.45, 0.5, 53)]

    def midA(t):
        o = ""
        for S_, x1, yf, s, lag, sd in walkers:
            u = ease((t - lag) / 4.0)
            x = lerp(x1 + 520, x1, u)
            walking = 0.04 < u < 0.97
            q = dict(legs="walk" if walking else "stand", phase=t * 4.4 + sd, turn=-0.3, gx=-0.5, gy=0.0, smile=0.5, brow=0.4, wind=0.5,
                     armL="relaxed", armR="relaxed", blink=blink_at(t, sd), breathe=math.sin(t * 2 + sd))
            if S_ is SHIRIN:
                q.update(smile=0.6, gx=-0.5 if t < 3.0 else 0.4, turn=-0.3 if t < 3.0 else 0.15)
            o += shadow(x, yf, s) + at_feet(S_, P(**q), t, x, yf, s)
        return o
    A = Shot(5.0, mt, midA, cam=camA, bg_par=1.0, light=MORNING, sun=SUN_MORNING, bloom=0.5, fade_in=0.4, fx=[Petals(12, 401)])

    # B: the hills at sunrise: Khosrow rides with his falcon on his fist (narration); a tracking shot
    strip = kbgc("hills_strip", kbg.hills_strip)
    camB = cam_push(1.45, 1.47, 540, 1900, 4.4)

    def bgB(t):
        off = int(lerp(300, 1100, t / 4.4))
        return strip.crop((off, 0, off + W, H))

    def midB(t):
        x = 470 + 20 * math.sin(t * 0.7)
        q = P(turn=0.4, gx=0.85, gy=0.0, smile=0.35, brow=0.5, armR="forward", armL=("ik", 250, 300), propL="falcon", wind=0.7, blink=blink_at(t, 54),
              legs="none")
        return walk_shadow(x, 1530, 0.55, right=True, col="#3a5a2a", a=0.2) + mounted2(KHOSROW_KING, q, t, x, 1530, 0.55, gait="walk", seed=9,
                                                                                         far_col=KHOSROW_FAR, **KHOSROW_HORSE)
    B = Shot(4.4, bgB, midB, cam=camB, bg_par=1.0, light=SUNRISE, sun=(900, 900, 900, (0.10, 0.07, 0.05)), bloom=0.6,
             fx=[Motes(30, 402, (255, 236, 210), (0, 300, W, 1600), (-50, -4), amax=60)])

    # C1: the meadow: three riders come over the rise, one on a black horse; Khosrow reins in at the left ("That black horse…!")
    camC = cam_push(1.0, 1.03, 540, 1300, 1.6, 0, 0, -300, -300)

    def midC1(t):
        o = ""
        for k, (S_, hk, dx, dy) in enumerate(((LADY_B, dict(col="#d8d0c4", mane="#8a8478", blanket=SHIRIN_TEAM), 150, -30),
                                              (LADY_C, dict(col="#9a5a2a", mane="#3a1e0e", blanket=SHIRIN_TEAM), 170, 34), (SHIRIN, None, 0, 0))):
            x = lerp(1180, 800, ease(t / 1.4)) + dx
            q = P(turn=-0.4, gx=-0.85, gy=0.0, smile=0.3, brow=0.6, armL="forward", armR="forward", wind=0.6, blink=blink_at(t, 55 + k), legs="none")
            if S_ is SHIRIN:
                o += shadow(x, 1452 + dy, 0.42) + on_shabdiz_flip(SHIRIN, q, t, x, 1450 + dy, 0.42, gait="walk", seed=12)
            else:
                o += shadow(x, 1452 + dy, 0.4) + mounted2(S_, q, t, x, 1450 + dy, 0.4, gait="walk", seed=13 + k, flip=True, **hk)
        kq = P(turn=0.4, gx=0.85, gy=0.0, brow=0.9, furrow=-0.3, smile=0.1, armR="forward", armL=("ik", 250, 300), propL="falcon", wind=0.5,
               blink=blink_at(t, 58), legs="none")
        o += shadow(220, 1482, 0.44) + mounted2(KHOSROW_KING, kq, t, 220, 1480, 0.44, gait="stand", seed=14, far_col=KHOSROW_FAR, **KHOSROW_HORSE)
        return o
    C1 = Shot(1.6, mt, midC1, cam=camC, bg_par=1.0, light=MORNING, sun=SUN_MORNING, bloom=0.5)

    armb = kbgc("armenia_morning", lambda: kbg.armenia("morning"), 7)
    # C2: Khosrow close, amazed: "…The girl from the spring!"
    LC2 = L(60.4, "p4s4c")
    C2 = Shot(3.2, armb, lambda t: khosrow_rides(t, LC2, 59, gx=0.85, gy=0.1, brow=0.95, furrow=-0.4, smile=0.3 * ease((t - 1.0) / 0.6)),
              cam=cam_push(1.0, 1.04, 520, 860, 3.2), light=MORNING, sun=SUN_MORNING)
    # D: Shirin close on Shabdiz, surprised: "The man in the painting…? Are you Khosrow?"
    LD = L(63.6, "p4s4d")
    D = Shot(3.4, armb, lambda t: shirin_rides(t, LD, 60, gx=0.85, gy=0.0, brow=0.95, furrow=-0.4, smile=0.25 * ease((t - 1.4) / 0.6)),
             cam=cam_push(1.0, 1.04, 560, 860, 3.4), light=MORNING, sun=SUN_MORNING, fx=[Petals(10, 403)])
    # E: Khosrow close, glad: "I am. And you are Shirin… at last!"
    LE = L(67.0, "p4s4e")
    E = Shot(3.6, armb, lambda t: khosrow_rides(t, LE, 61, gx=0.85, gy=0.1, brow=0.6, furrow=-0.2, smile=0.55 + 0.2 * ease((t - 2.0) / 0.5),
                                                nod=8 * ease(t / 0.3) * (1 - ease((t - 0.6) / 0.3))),
             cam=cam_push(1.0, 1.05, 520, 860, 3.6), light=MORNING, sun=SUN_MORNING, fade_out=0.5, fx=[Petals(10, 404)])

    # F: Mahin Banu's feast at night: she sits under the canopy, Khosrow at her right, Shirin at her left; a lady plays the tanbur, the others
    # clap (narration)
    wed = kbgc("wedding_free", lambda: lbg.wedding(stands=False))      # no lamp stands: the two ladies would seem to sit on them
    cx, fy = lbg.WED_SEAT
    camF = cam_push(1.0, 1.06, 540, 1050, 4.6)

    def midF(t):
        o = seated(MAHIN_BANU, P(legs="sit", turn=0.0, gx=0.4 if t < 2.4 else -0.4, gy=0.1, smile=0.5, armL="relaxed", armR="relaxed",
                                 blink=blink_at(t, 61), breathe=math.sin(t * 2)), t, cx, fy, 0.33)
        o += seated(KHOSROW_KING, P(legs="sit", turn=0.3, gx=0.7, gy=0.0, smile=0.45, brow=0.4, armL="relaxed", armR="relaxed", cloak_len=0.64,
                                    blink=blink_at(t, 62), breathe=math.sin(t * 2 + 1)), t, 315, fy + 36, 0.33)
        o += seated(SHIRIN, P(legs="sit", turn=-0.3, gx=-0.7, gy=0.0 if t < 3.0 else 0.3, smile=0.55, brow=0.4, armL="relaxed", armR="relaxed",
                              blink=blink_at(t, 63), breathe=math.sin(t * 2 + 2)), t, 765, fy + 36, 0.32)
        tq = P(legs="sit", turn=0.25, gx=0.5, gy=0.3, smile=0.6, armR=("ik", -60 + 14 * math.sin(t * 9), 360), armL=("ik", 210, 20, "auto"), propR="tanbur",
               blink=blink_at(t, 64), breathe=math.sin(t * 2 + 3))
        o += seated(LADY_C, tq, t, 105, fy + 52, 0.3)
        clap_ = abs(math.sin(t * math.pi * 2))
        q = P(legs="sit", turn=-0.25, gx=-0.5, gy=0.0, smile=0.6, armL=("ik", 40 + 50 * clap_, 300), armR=("ik", -40 - 50 * clap_, 300),
              blink=blink_at(t, 65), breathe=math.sin(t * 2))
        o += seated(LADY_A, q, t, 975, fy + 52, 0.3)
        return o
    F = Shot(4.6, wed, midF, cam=camF, bg_par=1.0, light=FEASTL, grade="fire", bloom=0.7, fade_in=0.5,
             fx=[Embers(14, 405, (380, 960, 700, 1180), (20, 50), color=(255, 200, 120))])

    # G: Mahin Banu close, gently, to Shirin: "Be careful, my dear. If he loves you, he must marry you first."
    wedb = kbgc("wedding", lbg.wedding, 8)
    LG = L(75.2, "p4s4g")
    G = Shot(5.4, wedb, lambda t: banu_close(t, LG, 66, smile=0.3, sad=0.2, brow=0.6, furrow=0.1, gx=-0.6, armL="chest" if t > 2.0 else "relaxed",
                                             armR="offer" if 0.4 < t < 1.8 else "relaxed", openR=True),
             cam=cam_push(1.0, 1.04, 540, 860, 5.4), light=dict(FEASTL, rim_point=(1000, 6)), grade="fire")
    # H: Shirin close, smiling, then a glance across at Khosrow: "Don't worry, Aunt. I won't forget."
    LH = L(80.6, "p4s4h")
    H_ = Shot(3.4, wedb, lambda t: shirin_close(t, LH, 67, gx=0.5 if t < 2.4 else -0.7, smile=0.5, brow=0.5, furrow=-0.2, turn=0.15 if t < 2.4 else -0.25),
              cam=cam_push(1.0, 1.04, 540, 860, 3.4), light=dict(FEASTL, rim_point=(80, 6)), grade="fire", fade_out=0.5)
    return [A, B, C1, C2, D, E, F, G, H_]


# ================================================================ S5 polo (84.0-102.0)
TEAM = [  # (look, horse, depth offset, lag) for the wide shot: Shirin's side in sky-blue blankets, Khosrow's in crimson
    (SHIRIN, dict(shabdiz=True), 0, 0.0),
    (NOBLE_A, dict(col="#6b4426", mane="#1d120c", blanket=KHOS_TEAM), 40, -175),
    (LADY_B, dict(col="#d8d0c4", mane="#8a8478", blanket=SHIRIN_TEAM), -36, -310),
    (KHOSROW_KING, dict(far_col=KHOSROW_FAR, **KHOSROW_HORSE), 60, -470),
    (LADY_C, dict(col="#9a5a2a", mane="#3a1e0e", blanket=SHIRIN_TEAM), -20, -620),
    (NOBLE_B, dict(col="#4a2e1a", mane="#120a06", blanket=KHOS_TEAM), 26, -780),
]


def s5():
    # A: the wide field: six riders gallop after the ball, the crowd on the far side (narration)
    def offA(t):
        return lerp(700, 1500, t / 6.0)

    def midA(t):
        o = ""
        lead_x = lerp(840, 990, ease(t / 6.0))
        bx = lead_x + 150 + 30 * math.sin(t * 1.7)
        o += ball_shadow(bx, 1130, 7) + ball_svg(bx, 1128 - 3 * abs(math.sin(t * 8)), 7)
        for k, (S_, hk, dy, lag) in sorted(enumerate(TEAM), key=lambda a: a[1][2]):
            x = lead_x + lag + 25 * math.sin(t * 1.1 + k)
            y = 1120 + dy * 0.6
            s = 0.4 + dy * 0.0008
            hits = (2.2,) if S_ is SHIRIN else ((4.0,) if S_ is NOBLE_A else ())
            o += dust_trail(t, x - 40, y, s) + polo_rider(S_, t, x, y, s, 70 + k, hits=hits, horse_kw=hk, smile=0.4, furrow=0.2)
        return o
    A = Shot(6.0, polo_bg(offA), midA, cam=cam_push(1.0, 1.04, 540, 1000, 6.0), bg_par=1.0, light=POLOL, sun=SUN_POLO, bloom=0.5, fade_in=0.4,
             fx=[Motes(20, 501, (255, 244, 220), (0, 500, W, 1400), (-40, -4), amax=60)])

    # B: Lady A on the side line, cheering: "Go, my lady! Hit it!"
    LB = L(90.0, "p4s5b")
    B = Shot(2.0, polo_still(1900, kbg.POLO_TOP, 7), lambda t: lady_close(LADY_A, t, LB, 71, gx=0.7, gy=-0.1, smile=0.7, brow=0.9, furrow=-0.3,
                                                                       armR="fist_up" if 0.2 < t < 1.6 else "relaxed", armL="relaxed", turn=0.3),
             cam=cam_push(1.0, 1.04, 540, 860, 2.0), light=POLOL, sun=SUN_POLO)

    # C: Shirin gallops in with a crimson rider behind her and scores between the posts
    C = hook_shot(3.6, AU.STRIKE_HIT, 1550, 2500, 340, 480, seed=5, fade_in=0.0)

    # D: Khosrow close, laughing: "Who taught you to play like that?"
    LD = L(95.6, "p4s5c")
    pb = polo_still(1500, HOOK_TOP, 7)
    D = Shot(2.4, pb, lambda t: khosrow_rides(t, LD, 72, gait="walk", gx=0.85, gy=0.1, brow=0.9, furrow=-0.3, smile=0.6),
             cam=cam_push(1.0, 1.04, 520, 860, 2.4), light=POLOL, sun=SUN_POLO)
    # E: Shirin close, laughing over her shoulder: "Nobody! Now catch me, if you can!"
    LE = L(98.0, "p4s5d")
    E = Shot(4.0, pb, lambda t: shirin_rides(t, LE, 73, gait="walk", gx=0.85, gy=0.0, brow=0.7, furrow=-0.2, smile=0.6 + 0.2 * ease((t - 1.0) / 0.4)),
             cam=cam_push(1.0, 1.05, 560, 860, 4.0), light=POLOL, sun=SUN_POLO, fade_out=0.5)
    return [A, B, C, D, E]


# ================================================================ S6 the condition and the farewell (102.0-139.2, end card 134.0)
def s6():
    nt = meadow("night", tall=True)
    ntb = kbgc("armenia_night", lambda: kbg.armenia("night"), 7)
    # A: night by the pavilions, the moon at the left: Khosrow and Shirin stand a step apart: "Shirin, I love you. Why do you keep me
    # waiting?"
    LA = L(102.0, "p4s6a")
    camA = cam_push(1.0, 1.05, 540, 1300, 4.0, 0, 0, -300, -300)

    def midA(t):
        kq = tp(LA, t, 81, turn=0.35, gx=0.75, gy=0.0, smile=0.25, brow=0.6, furrow=-0.1, armL="relaxed", armR="chest" if 0.5 < t < 3.4 else "relaxed",
                wind=0.4)
        sq = P(turn=-0.35, gx=-0.75, gy=0.1 if t > 2.0 else 0.0, smile=0.3, brow=0.5, furrow=-0.1, armL="relaxed", armR="chest" if t > 2.4 else "relaxed",
               wind=0.4, blink=blink_at(t, 82), breathe=math.sin(t * 2))
        return (shadow(330, 1560, 0.55, col="#0a1020", a=0.3) + at_feet(KHOSROW_KING, kq, t, 330, 1560, 0.55)
                + shadow(760, 1566, 0.53, col="#0a1020", a=0.3) + at_feet(SHIRIN, sq, t, 760, 1566, 0.53))
    A = Shot(4.0, nt, midA, cam=camA, bg_par=1.0, light=MOONL, grade="night", bloom=0.6, fade_in=0.5,
             fx=[Motes(20, 601, (210, 220, 255), (0, 400, W, 1400), (-6, -3), amax=50)])

    # B: Shirin close: "I love you too. But you play polo… while Bahram sits on your throne!" (warm, then firm)
    LB = L(106.0, "p4s6b")
    B = Shot(6.0, ntb, lambda t: shirin_close(t, LB, 83, gx=-0.6, gy=0.0, smile=0.5 * (1 - ease((t - 1.4) / 0.5)), brow=0.5 - 0.3 * ease((t - 1.4) / 0.5),
                                              furrow=-0.2 + 0.6 * ease((t - 1.4) / 0.5), sad=0.1, armR="chest" if t < 1.4 else "relaxed",
                                              armL="offer" if 3.2 < t < 5.4 else "relaxed", openL=True),
             cam=cam_push(1.0, 1.04, 540, 860, 6.0), light=dict(MOONL, rim=(-5, -2)))

    # C: the two of them closer: she lays down her condition gently; his face falls: "Go and win back your throne. Then ask for my hand…"
    LC = L(112.0, "p4s6c")
    camC = cam_push(1.0, 1.04, 540, 900, 6.0)

    def midC(t):
        sq = tp(LC, t, 84, turn=-0.3, gx=-0.7, gy=0.0, smile=0.15 + 0.35 * ease((t - 3.6) / 0.6), brow=0.6, furrow=0.2 - 0.3 * ease((t - 3.6) / 0.6),
                armL="relaxed", armR="offer" if 0.6 < t < 2.4 else ("chest" if t > 4.0 else "relaxed"), openR=True, wind=0.4)
        kq = P(turn=0.3, gx=0.7, gy=0.0 if t < 2.4 else 0.4, smile=0.1, brow=0.6, furrow=0.2 + 0.5 * ease((t - 2.4) / 0.6), sad=0.4 * ease((t - 2.4) / 0.6),
               armL="relaxed", armR="relaxed", wind=0.4, blink=blink_at(t, 85), breathe=math.sin(t * 2))
        return at_neck(KHOSROW_KING, kq, t, 300, 960, 0.78) + at_neck(SHIRIN, sq, t, 790, 990, 0.76)
    C = Shot(6.0, ntb, midC, cam=camC, light=MOONL, grade="night", bloom=0.5)

    # D: Khosrow close, hurt and proud: "Then I'll go to Rome. The emperor will give me an army!" He turns away
    LD = L(118.0, "p4s6d")
    D = Shot(4.2, ntb, lambda t: khosrow_close(t, LD, 86, gx=-0.5 if t < 3.2 else 0.6, gy=0.0, brow=0.4, furrow=0.7, sad=0.3, smile=0.0,
                                               turn=-0.25 if t < 3.2 else 0.3, armR="relaxed"),
             cam=cam_push(1.0, 1.04, 540, 880, 4.2), light=MOONL, grade="night", fade_out=0.6)

    # E: dawn: Khosrow rides away to the left past the pavilions; Shirin stands by her tent and watches (narration)
    dw = meadow("dawn", tall=True)
    camE = cam_push(1.0, 1.03, 540, 1300, 4.2, 0, 0, -300, -300)

    def midE(t):
        x = lerp(640, -260, ease(t / 4.0))
        kq = P(turn=-0.4, gx=-0.85, gy=0.0, furrow=0.4, sad=0.4, armL="forward", armR="forward", wind=0.7, blink=blink_at(t, 87), legs="none")
        sq = P(turn=-0.3, gx=-0.7, gy=0.0, sad=0.5, brow=0.6, armL="relaxed", armR="chest", wind=0.4, blink=blink_at(t, 88), breathe=math.sin(t * 2))
        return (shadow(870, 1322, 0.22, col="#1a1a30", a=0.25) + at_feet(SHIRIN_CLOAK, sq, t, 870, 1320, 0.22)
                + shadow(x, 1482, 0.62, col="#1a1a30", a=0.25) + mounted2(KHOSROW_KING, kq, t, x, 1480, 0.62, gait="walk", seed=15, flip=True,
                                                                             far_col=KHOSROW_FAR, **KHOSROW_HORSE))
    E = Shot(4.2, dw, midE, cam=camE, bg_par=1.0, light=DAWNA, bloom=0.6, fade_in=0.5, grade="night")

    # F: Shirin close at dawn, softly: "Come back to me, Khosrow… as a king."
    dwb = kbgc("armenia_dawn", lambda: kbg.armenia("dawn"), 7)
    LF = L(126.4, "p4s6f")
    F = Shot(3.6, dwb, lambda t: shirin_close(t, LF, 89, S=SHIRIN_CLOAK, gx=-0.7, gy=0.0, sad=0.5, smile=0.25, brow=0.7, furrow=-0.3, armR="chest"),
             cam=cam_push(1.0, 1.04, 540, 860, 3.6), light=dict(DAWNA, rim=(5, -2)), fade_out=0.4)

    # G: the hills at sunrise: the lone rider, small, gallops away to the west (narration); the end card from 4.0 s
    strip = kbgc("hills_strip", kbg.hills_strip)
    camG = cam_push(1.3, 1.34, 540, 1900, 9.2)

    def bgG(t):
        off = int(lerp(1500, 900, t / 9.2))
        return strip.crop((off, 0, off + W, H))

    def midG(t):
        x = lerp(760, 300, ease(t / 9.2))
        q = P(turn=-0.4, gx=-0.85, gy=0.0, furrow=0.4, armL="forward", armR="forward", wind=1.0, blink=0.0, legs="none")
        return (dust_trail(t, x + 30, 1300, 0.24, flip=True) + mounted2(KHOSROW_KING, q, t, x, 1300, 0.24, gait="gallop", seed=16, flip=True,
                                                                        far_col=KHOSROW_FAR, **KHOSROW_HORSE))
    G = Shot(9.2, bgG, midG, cam=camG, bg_par=1.0, light=SUNRISE, sun=(900, 900, 900, (0.10, 0.07, 0.05)), bloom=0.6, fade_in=0.4, fade_out=1.0,
             fx=[Motes(40, 602, (255, 236, 210), (0, 300, W, 1600), (40, -4), amax=70)])
    return [A, B, C, D, E, F, G]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
