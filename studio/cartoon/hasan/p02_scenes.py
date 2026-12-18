"""Part 2 · The Div and the Egg — 2D cartoon (Hasan Kachal). Timing matches hasan/p02_audio.py
(scene starts s1 0, s2 6.0, s3 10.6, s4 47.6, s5 85.2, s6 110.6, s7 127.4; end card 145.2; total 150.4).
New here: the boulder Hasan stands on to face the div (`rock_bg`: the forest with the boulder, Hasan's feet at `HR`, the div at `DR`), the egg
crushed in a fist (`egg_goo`), a stone squeezed to sand (`stone_svg`, `sand`), the roar's wind (`wind_streaks`, `GustLeaves`), a sparrow
(`sparrow`), a thrown rock (`flying_rock`), the div's cave-castle outside (hbg.castle, bats) and inside (hbg.cave_home: the guest's bed on the
stone ledge `bed_svg` with its blanket folded / over a sleeper-shaped sack / beaten flat, straw bursting `straw_bits`, the big clay jar Hasan hides
behind `jar_img`, animated torch flames `torch_flame`), the tower door close (cave_home zoom)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, FEET, OUT, smooth_path, arm_between
from stage import at_neck, at_feet, Glow
import bgs, hbg
from cast import *
import p02_audio as AU
from p01_scenes import P, tp, cam_xy, shake, hk, forest, forest_fg, neck_ik, seat_neck, sweat, birds, soft_dark, quilt, FOREST_L, NIGHT_L, LIFT


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)] (a line said twice: the take nearest after t0)"""
    out = []
    for i in ids:
        ts_ = [t for lid, t in AU.LINES if lid == i]
        t = min(ts_, key=lambda v: (v < t0 - 1.0, abs(v - t0)))
        out.append((i, t - t0))
    return out


def ik_feet(S, x, feet, s, X, Y, down=False, flip=False):
    """an "ik" arm target for the screen point (X, Y), for a person standing with the feet at (x, feet) at scale s"""
    yn = feet - FEET * S["bs"] * s
    bx = (X - x) / (s * S["bs"]) * (-1 if flip else 1); by = (Y - yn) / (s * S["bs"])
    return ("ik", bx, by, down if down == "auto" else "down") if down else ("ik", bx, by)


def head_top(S, yn, s, nod=0.0):
    """screen y of the top of a head (bald Hasan: the dome) for a neck at yn"""
    hdrop = 34 if S["kind"] == "boy" else (14 if S["kind"] == "woman" else 0)
    return yn + (hdrop + nod - 300 * S["hs"]) * s


def ramp(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)


def pulse(t, a, b, fade=0.2):
    """0 before a, 1 between a and b, 0 after b (with soft edges)"""
    return ease((t - a) / fade) * (1 - ease((t - b) / fade))


# ---------------------------------------------------------------- lights
DUSK_F = dict(rim=(-5, -3), rim_col=(1.0, 0.8, 0.55), rim_str=0.6, ambient=(0.8, 0.84, 0.82))       # the forest at dusk
CLOSE_F = dict(rim=(-6, -2), rim_col=(1.0, 0.8, 0.55), rim_str=0.7, ramp=(0, W, 1.04, 0.88), ambient=(0.86, 0.9, 0.88))
NIGHT_C = dict(rim=(-5, -3), rim_col=(0.62, 0.76, 1.0), rim_str=0.65, ambient=(0.56, 0.62, 0.86))     # the cave at night (moon from the roof)
TORCH_C = dict(rim=(6, -2), rim_col=(1.0, 0.68, 0.38), rim_str=0.7, ramp=(0, W, 0.94, 1.06))          # the cave at dusk, torches lit
MORN_C = dict(rim=(-6, -3), rim_col=(1.0, 0.93, 0.76), rim_str=0.6, ambient=(1.0, 0.98, 0.96))        # the cave in the morning (the roof's beam)
CASTLE_L = dict(rim=(-5, -2), rim_col=(1.0, 0.72, 0.5), rim_str=0.6, ambient=(0.7, 0.72, 0.88))

# ---------------------------------------------------------------- the forest two-shot: Hasan on his boulder at the left, the div at the right
HR = (250, 1192, 0.34)               # Hasan standing on the boulder (x, feet, scale)
DR = (800, 1560, 0.68)               # the div (x, feet, scale): ~2.7 x Hasan's height
TWO_CAM = lambda d, k0=1.0, k1=1.04: cam_push(k0, k1, 540, 900, d)


def boulder_svg(pal="dusk"):
    """Hasan's boulder beside the path: a big mossy rock, its foot at y ~1350, a flat top at y ~1186 (x 160-350)"""
    rock = ("M 24 1356 C 12 1300, 40 1240, 100 1210 C 150 1188, 230 1180, 300 1184 C 372 1188, 424 1214, 452 1262 C 476 1302, 472 1338, 462 1360 Z")
    s = (f'<ellipse cx="240" cy="1356" rx="250" ry="26" fill="#000" opacity="0.35"/>'
         f'<path d="{rock}" fill="#6a6a5e" stroke="#16140f" stroke-width="5"/>'
         '<path d="M 60 1350 C 50 1300, 70 1256, 120 1232 C 100 1270, 96 1310, 110 1352 Z" fill="#4a4a40" opacity="0.8"/>'
         '<path d="M 330 1192 C 400 1204, 440 1240, 452 1290 C 430 1262, 390 1236, 330 1222 Z" fill="#8a8a78" opacity="0.6"/>'
         '<path d="M 200 1240 C 240 1260, 280 1300, 290 1350 M 380 1250 C 360 1290, 360 1320, 372 1356" stroke="#2a2820" stroke-width="4" fill="none" opacity="0.7"/>'
         # moss on the top and down the sides
         '<path d="M 96 1214 C 150 1186, 240 1176, 310 1182 C 370 1186, 410 1204, 436 1232 C 400 1218, 360 1206, 320 1204 C 250 1198, 170 1206, 96 1214 Z" fill="#4a6a30"/>'
         '<path d="M 110 1212 C 104 1240, 116 1262, 106 1290 M 420 1226 C 432 1250, 424 1272, 434 1296" stroke="#4a6a30" stroke-width="12" fill="none" stroke-linecap="round"/>')
    r = random.Random(77)
    for k in range(18):
        x = r.uniform(110, 420); y = 1190 + 0.0009 * (x - 260) ** 2 + r.uniform(-4, 6)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 9):.0f}" fill="{r.choice(("#5a7a3a", "#3e5a26", "#6a8a44"))}"/>'
    for x, y in ((60, 1350), (440, 1356), (150, 1360)):          # ferns at its foot
        for j in range(6):
            a = math.radians(-160 + j * 26)
            s += (f'<path d="M {x} {y} Q {x + math.cos(a) * 50:.0f} {y + math.sin(a) * 70 - 14:.0f} {x + math.cos(a) * 80:.0f} {y + math.sin(a) * 46:.0f}" '
                  f'stroke="{("#1c3622", "#2c5230")[j % 2]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return s


def small_rocks():
    """stones lying on the path by the div's feet (he picks one up)"""
    return (bgs.boulder(960, 1640, 44, seed=5, col="#7a766a", dark="#4e4a42", lit="#a8a290") +
            bgs.boulder(650, 1700, 34, seed=6, col="#76726a", dark="#4a463e", lit="#a09a8a"))


def rock_bg(blur=0):
    """the forest at dusk with Hasan's boulder (and two stones on the path)"""
    def make():
        im = forest("dusk").copy()
        im.alpha_composite(svg_render(boulder_svg() + small_rocks()))
        return im
    return hk("forest_rock", make, blur)


def tpm(lines, t, seed, mo=None, mw=None, **kw):
    """talk_pose + pose, with the mouth held open at least `mo` (a roar, a gasp, a yawn) and its width set to `mw`"""
    q = tp(lines, t, seed, **kw)
    if mo is not None:
        q["mouth_o"] = max(q["mouth_o"], mo)
    if mw is not None:
        q["mouth_w"] = mw
    return q


def div_two(t, lines=(), seed=0, x=None, mo=None, mw=None, **kw):
    """the div in the two-shot (at DR), facing Hasan"""
    q = dict(turn=-0.35, gx=-0.7, gy=0.45, brow=-0.2, furrow=0.9, armL=(18, 30), armR=(18, 30), wind=0.3)
    q.update(kw)
    return at_feet(DIV, tpm(lines, t, seed, mo, mw, **q), t, x if x is not None else DR[0], DR[1], DR[2])


def hasan_two(t, lines=(), seed=0, x=None, feet=None, mo=None, mw=None, **kw):
    """Hasan on his boulder (at HR), facing the div"""
    q = dict(turn=0.3, gx=0.7, gy=-0.5, brow=0.4, furrow=-0.2, armL="relaxed", armR=("ik", -60, 300), propR="bundle", wind=0.3)
    q.update(kw)
    return at_feet(HASAN, tpm(lines, t, seed, mo, mw, **q), t, x if x is not None else HR[0], feet if feet is not None else HR[1], HR[2])


def hasan_neck_two(nod=0.0):
    return HR[1] - FEET * HASAN["bs"] * HR[2]


def div_neck_two():
    return DR[1] - FEET * DIV["bs"] * DR[2]


# ---------------------------------------------------------------- small drawings
def egg_goo(X, Y, s, t, t0, n=7):
    """the egg crushed in a fist whose top is at (X, Y): broken shell sticking up, yolk oozing over the fingers, drops running off and falling"""
    u = t - t0
    o = ""
    spread = ease(u / 0.25)
    o += (f'<path d="M {X - 30 * s:.1f} {Y + 4 * s:.1f} C {X - 26 * s:.1f} {Y - 12 * s * spread:.1f}, {X + 26 * s:.1f} {Y - 14 * s * spread:.1f}, {X + 32 * s:.1f} {Y + 4 * s:.1f} '
          f'C {X + 30 * s:.1f} {Y + (10 + 26 * spread) * s:.1f}, {X + 18 * s:.1f} {Y + (12 + 34 * spread) * s:.1f}, {X + 12 * s:.1f} {Y + 10 * s:.1f} '
          f'C {X:.1f} {Y + (14 + 20 * spread) * s:.1f}, {X - 14 * s:.1f} {Y + (12 + 30 * spread) * s:.1f}, {X - 20 * s:.1f} {Y + 10 * s:.1f} Z" '
          f'fill="#f4f0e4" opacity="0.92" stroke="{OUT}" stroke-width="{1.6 * s:.1f}"/>')
    o += f'<ellipse cx="{X + 4 * s:.1f}" cy="{Y + (2 + 6 * spread) * s:.1f}" rx="{14 * s:.1f}" ry="{9 * s:.1f}" fill="#ffc22a" stroke="{OUT}" stroke-width="{1.4 * s:.1f}"/>'
    for dx, dy, r_, rot in ((-20, -10, 11, -25), (2, -18, 10, 8), (20, -8, 9, 30)):
        o += (f'<g transform="rotate({rot},{X + dx * s:.1f},{Y + dy * s:.1f})"><path d="M {X + (dx - r_) * s:.1f} {Y + dy * s:.1f} l {r_ * 0.6 * s:.1f} {-r_ * 1.5 * s:.1f} '
              f'l {r_ * 0.5 * s:.1f} {r_ * 0.9 * s:.1f} l {r_ * 0.4 * s:.1f} {-r_ * 0.8 * s:.1f} l {r_ * 0.5 * s:.1f} {r_ * 1.4 * s:.1f} Z" fill="#fbf6ea" stroke="{OUT}" '
              f'stroke-width="{1.8 * s:.1f}"/></g>')
    for k in range(n):
        tk = u - 0.15 - k * 0.24
        if 0 <= tk < 0.9:
            xx = X + (((k * 7) % 5) - 2) * 7 * s
            yy = Y + 40 * s + 0.5 * 2600 * tk * tk
            col = "#ffd24a" if k % 3 == 1 else "#eef6ff"
            r_ = (7 if k % 3 == 1 else 6) * s
            o += (f'<path d="M {xx:.1f} {yy - 2.2 * r_:.1f} C {xx + r_:.1f} {yy - 0.6 * r_:.1f}, {xx + r_:.1f} {yy + r_:.1f}, {xx:.1f} {yy + r_:.1f} '
                  f'C {xx - r_:.1f} {yy + r_:.1f}, {xx - r_:.1f} {yy - 0.6 * r_:.1f}, {xx:.1f} {yy - 2.2 * r_:.1f} Z" fill="{col}" stroke="#3a3a4a" stroke-width="{1.2 * s:.1f}" '
                  f'opacity="0.95"/>')
    return o


def stone_svg(X, Y, r, crumble=0.0, seed=3, cracks=0.0):
    """a stone held on top of a fist (its foot at (X, Y)), radius r; cracks 0..1 draws cracks, crumble 0..1 shrinks it to a little heap"""
    if crumble >= 1:
        return ""
    rr = r * (1 - 0.8 * ease(crumble))
    o = bgs.boulder(X, Y - rr * 0.55, rr, seed=seed, col="#8a8578", dark="#585448", lit="#b8b2a0")
    if cracks > 0:
        o += (f'<path d="M {X - rr * 0.1:.1f} {Y - rr * 1.2:.1f} l {rr * 0.2:.1f} {rr * 0.4:.1f} l {-rr * 0.25:.1f} {rr * 0.3:.1f} l {rr * 0.3:.1f} {rr * 0.4:.1f} '
              f'M {X + rr * 0.4:.1f} {Y - rr * 0.9:.1f} l {-rr * 0.3:.1f} {rr * 0.3:.1f}" stroke="{OUT}" stroke-width="{3 + 2 * cracks:.1f}" fill="none" opacity="{cracks:.2f}"/>')
    return o


def sand(X, Y, t, t0, dur=1.6, n=60, seed=0, s=1.0):
    """sand and grit pouring from an opened fist at (X, Y)"""
    u = t - t0
    if u < 0:
        return ""
    r = random.Random(seed); o = ""
    for k in range(n):
        st = r.uniform(0, dur * 0.8)
        tk = u - st
        if tk < 0 or tk > 0.8:
            continue
        xx = X + r.uniform(-22, 22) * s + r.uniform(-30, 30) * s * tk
        yy = Y + 0.5 * 2400 * tk * tk
        o += f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r.uniform(2, 4.5) * s:.1f}" fill="{r.choice(("#a89a80", "#8a7e66", "#c8b898"))}"/>'
    return o


def wind_streaks(t, x0, y0, x1, y1, n=10, seed=0, a=1.0):
    """white streaks of a mighty breath blowing from (x0, y0) towards (x1, y1)"""
    if a <= 0:
        return ""
    r = random.Random(seed); o = ""
    for k in range(n):
        off = r.uniform(-1, 1); sp = r.uniform(1.6, 2.6)
        u = (t * sp + k / n) % 1.0
        sx = lerp(x0, x1, u); sy = lerp(y0, y1, u) + off * 170 * u
        Lx = 120 + 80 * u
        o += (f'<path d="M {sx:.0f} {sy:.0f} q {-Lx * 0.5:.0f} {-18 * off:.0f} {-Lx:.0f} {6 * off:.0f}" stroke="#f4f8ff" stroke-width="{4 + 3 * u:.1f}" fill="none" '
              f'opacity="{0.5 * a * math.sin(math.pi * u):.2f}" stroke-linecap="round"/>')
    return o


class GustLeaves:
    """leaves torn off and blown from right to left across the frame between t0 and t1 (screen space)"""
    def __init__(self, t0, t1, n=46, seed=0, cols=((70, 100, 52), (100, 118, 52), (128, 104, 44), (60, 84, 44))):
        r = np.random.default_rng(seed)
        self.p = [(r.uniform(t0, t1 - 0.5), r.uniform(300, 1300), r.uniform(900, 1700), r.uniform(0, 6.3), r.integers(0, len(cols))) for _ in range(n)]
        self.cols = cols

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        for st, y, v, ph, ci in self.p:
            u = t - st
            if u < 0:
                continue
            xx = W + 60 - v * u; yy = y + 60 * math.sin(u * 7 + ph) + 80 * u
            if xx < -60:
                continue
            w = 16 * abs(math.cos(u * 9 + ph)) + 4
            d.ellipse((xx - w, yy - 7, xx + w, yy + 7), fill=self.cols[ci] + (235,))


def sparrow(x, y, s, t, fly=0.0, flip=False, look=0.0):
    """a little brown sparrow seen from the side facing right, feet at (x, y), about 90*s long; fly 0..1 opens and beats the wings"""
    sx = -s if flip else s
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({sx:.3f},{s:.3f})">'
    o += f'<path d="M -30 -22 L -64 -12 L -60 -2 L -28 -12 Z" fill="#5e4024" stroke="{OUT}" stroke-width="3"/>'
    if fly > 0:
        a = 60 * math.sin(t * 38)
        o += f'<path d="M -6 -34 C -26 {-70 - a:.0f}, 14 {-84 - a:.0f}, 18 -34 Z" fill="#6a4624" stroke="{OUT}" stroke-width="3"/>'
    o += f'<ellipse cx="-4" cy="-24" rx="32" ry="21" fill="#a8743e" stroke="{OUT}" stroke-width="3.5"/>'
    o += f'<path d="M -24 -14 C -10 -2, 16 -2, 26 -16 C 14 -10, -6 -8, -24 -14 Z" fill="#efe0c0"/>'
    if fly <= 0:
        o += (f'<path d="M -28 -28 C -16 -42, 12 -40, 18 -26 C 6 -18, -14 -18, -28 -28 Z" fill="#7a5028" stroke="{OUT}" stroke-width="3"/>'
              f'<path d="M -20 -28 L 8 -30 M -18 -24 L 6 -25" stroke="#3a2412" stroke-width="2.4" opacity="0.7"/>'
              f'<path d="M -6 -4 L -8 2 L -14 4 M -8 2 L -2 4 M 8 -4 L 10 2 L 4 4 M 10 2 L 16 4" stroke="#6a4a2a" stroke-width="3" fill="none" stroke-linecap="round"/>')
    else:
        a = 60 * math.sin(t * 38 + 0.6)
        o += f'<path d="M -10 -30 C -40 {-62 - a * 0.6:.0f}, -6 {-80 - a:.0f}, 8 -32 Z" fill="#7a5028" stroke="{OUT}" stroke-width="3"/>'
    hy = -40 + 4 * look
    o += (f'<circle cx="24" cy="{hy:.0f}" r="15" fill="#8a5a2e" stroke="{OUT}" stroke-width="3.5"/>'
          f'<path d="M 14 {hy + 4:.0f} C 20 {hy + 12:.0f}, 30 {hy + 12:.0f}, 36 {hy + 4:.0f} C 30 {hy + 6:.0f}, 20 {hy + 6:.0f}, 14 {hy + 4:.0f} Z" fill="#efe0c0"/>'
          f'<path d="M 18 {hy - 12:.0f} C 24 {hy - 16:.0f}, 30 {hy - 14:.0f}, 34 {hy - 8:.0f}" stroke="#5a3a1c" stroke-width="5" fill="none"/>'
          f'<path d="M 37 {hy - 3:.0f} L 50 {hy + 1:.0f} L 37 {hy + 4:.0f} Z" fill="#3a2a1a" stroke="{OUT}" stroke-width="1.5"/>'
          f'<circle cx="29" cy="{hy - 3:.0f}" r="3.2" fill="#120a06"/><circle cx="30" cy="{hy - 4:.0f}" r="1.1" fill="#fff"/>')
    return o + "</g>"


def flying_rock(t, t0, X0, Y0, r, seed=8):
    """a big rock thrown from (X0, Y0) up over the trees to the upper left, spinning, getting smaller"""
    u = t - t0
    if u < 0 or u > 1.4:
        return ""
    x = X0 - 900 * u; y = Y0 - 1500 * u + 600 * u * u
    rr = r * (1 - 0.45 * u)
    return f'<g transform="rotate({-260 * u:.1f},{x:.1f},{y:.1f})">' + bgs.boulder(x, y, rr, seed=seed, col="#8a8578", dark="#585448", lit="#b8b2a0") + "</g>"


def bats(t, cx, cy, n=4, s=1.0, seed=0):
    r = random.Random(seed); o = ""
    for k in range(n):
        ph = r.uniform(0, 6.3); rad = r.uniform(60, 140) * s; sp = r.uniform(0.5, 0.9)
        x = cx + rad * math.cos(t * sp + ph); y = cy + rad * 0.45 * math.sin(t * sp * 1.3 + ph)
        f = 10 * s * math.sin(t * 16 + k)
        w = 16 * s
        o += (f'<path d="M {x - w:.1f} {y - f:.1f} Q {x - w * 0.5:.1f} {y + 2 * s:.1f} {x:.1f} {y + 4 * s:.1f} Q {x + w * 0.5:.1f} {y + 2 * s:.1f} {x + w:.1f} {y - f:.1f} '
              f'Q {x + w * 0.5:.1f} {y - 3 * s:.1f} {x:.1f} {y:.1f} Q {x - w * 0.5:.1f} {y - 3 * s:.1f} {x - w:.1f} {y - f:.1f} Z" fill="#0c0a10"/>')
    return o


def torch_flame(x, y, t, k=1.0, s=1.0, seed=0):
    """a burning torch's flame on a wall bracket whose cup is at (x, y)"""
    if k <= 0:
        return ""
    o = ""
    for col, sc, op in (("#c8361a", 1.0, 0.95), ("#ff8a20", 0.74, 0.95), ("#ffd450", 0.48, 1.0), ("#fff4c8", 0.24, 1.0)):
        h = (70 + 12 * math.sin(t * 9 + seed) + 8 * math.sin(t * 17 + seed * 2)) * sc * s * k
        w = 22 * sc * s * (0.6 + 0.4 * k)
        sw = 6 * math.sin(t * 7 + seed + sc) * sc * s
        o += (f'<path d="M {x - w:.1f} {y:.1f} C {x - w:.1f} {y - h * 0.5:.1f}, {x + sw - w * 0.3:.1f} {y - h * 0.8:.1f}, {x + sw:.1f} {y - h:.1f} '
              f'C {x + sw + w * 0.3:.1f} {y - h * 0.75:.1f}, {x + w:.1f} {y - h * 0.5:.1f}, {x + w:.1f} {y:.1f} Z" fill="{col}" opacity="{op}"/>')
    return o


JAR = (138, 1450, 470)               # the big clay jar at the left in front of the ledge: centre x, base y, height (rim at y 980)


def jar_svg(x, base, h):
    w = h * 0.36
    top = base - h
    d = (f"M {x - w * 0.42:.1f} {top + 26:.1f} C {x - w * 1.25:.1f} {top + h * 0.16:.1f}, {x - w * 1.2:.1f} {top + h * 0.62:.1f}, {x - w * 0.42:.1f} {base:.1f} "
         f"L {x + w * 0.42:.1f} {base:.1f} C {x + w * 1.2:.1f} {top + h * 0.62:.1f}, {x + w * 1.25:.1f} {top + h * 0.16:.1f}, {x + w * 0.42:.1f} {top + 26:.1f} Z")
    return (f'<ellipse cx="{x:.0f}" cy="{base:.0f}" rx="{w * 0.9:.0f}" ry="16" fill="#000" opacity="0.4"/>'
            f'<path d="{d}" fill="#a8643a" stroke="{OUT}" stroke-width="5"/>'
            f'<clipPath id="jarc"><path d="{d}"/></clipPath><g clip-path="url(#jarc)">'
            f'<rect x="{x + w * 0.2:.0f}" y="{top:.0f}" width="{w * 1.2:.0f}" height="{h:.0f}" fill="#5a2e14" opacity="0.45"/>'
            f'<rect x="{x - w * 0.9:.0f}" y="{top:.0f}" width="{w * 0.35:.0f}" height="{h:.0f}" fill="#d08a5a" opacity="0.4"/>'
            + "".join(f'<path d="M {x - w * 1.3:.0f} {top + h * f:.0f} C {x - w * 0.5:.0f} {top + h * f + 16:.0f}, {x + w * 0.5:.0f} {top + h * f + 16:.0f}, {x + w * 1.3:.0f} {top + h * f:.0f}" '
                      f'stroke="#6a3418" stroke-width="5" fill="none" opacity="0.6"/>' for f in (0.22, 0.3, 0.7))
            + "</g>"
            f'<path d="M {x - w * 0.5:.1f} {top + 30:.1f} L {x - w * 0.55:.1f} {top:.1f} L {x + w * 0.55:.1f} {top:.1f} L {x + w * 0.5:.1f} {top + 30:.1f} Z" fill="#9a5630" stroke="{OUT}" stroke-width="4"/>'
            f'<ellipse cx="{x:.0f}" cy="{top:.0f}" rx="{w * 0.55:.0f}" ry="11" fill="#2a1408" stroke="{OUT}" stroke-width="4"/>')


JAR_TINT = {"night": (0.42, 0.47, 0.72), "dusk": (0.86, 0.72, 0.6), "morning": (0.95, 0.92, 0.88)}


def tinted(im, mul):
    a = np.asarray(im).astype(np.float32)
    a[..., :3] *= np.array(mul, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def jar_img(pal="night"):
    """the big jar as a foreground layer, darkened to the palette's light (the fg layer is not lit)"""
    return hk(f"jar_fg_{pal}", lambda: tinted(svg_render(jar_svg(*JAR)), JAR_TINT[pal]))


BED_X0, BED_X1, BED_TOP = 196, 596, 966      # the guest's straw mattress on the ledge (top y; it sits on the ledge's front edge at y 1000)


def blanket_path(lump):
    """the blanket's outline on the mattress: lump 1 = over a sleeper (head on the pillow, shoulders, hips, legs), 0 = beaten flat"""
    xs = [212, 236, 262, 290, 316, 350, 390, 432, 474, 516, 556, 590, 604]
    sleeper = [962, 914, 892, 894, 918, 894, 886, 902, 890, 910, 928, 946, 972]
    flat = [966, 958, 956, 956, 958, 958, 956, 958, 958, 960, 962, 964, 972]
    top = [(x, lerp(f, s_, lump)) for x, f, s_ in zip(xs, flat, sleeper)]
    return top + [(606, 990), (214, 990)]


def bed_svg(t, mode="sleeper", lump=1.0, straw=0.0, seed=0):
    """the guest's bed on the ledge: a straw mattress, a pillow, a coarse striped blanket — mode "folded" (folded at the foot), "sleeper" (over a
    sleeper-shaped sack: `lump` 1 round .. 0 flat), "none"; straw 0..1 scatters straw over it"""
    o = (f'<rect x="{BED_X0}" y="{BED_TOP - 8}" width="{BED_X1 - BED_X0}" height="52" rx="18" fill="#b8503a" stroke="{OUT}" stroke-width="4"/>'
         f'<clipPath id="mat{seed}"><rect x="{BED_X0}" y="{BED_TOP - 8}" width="{BED_X1 - BED_X0}" height="52" rx="18"/></clipPath><g clip-path="url(#mat{seed})">'
         + "".join(f'<path d="M {x} {BED_TOP - 10} L {x - 8} {BED_TOP + 46}" stroke="#e8d0a0" stroke-width="7"/>' for x in range(BED_X0 + 14, BED_X1, 30))
         + f'<rect x="{BED_X0}" y="{BED_TOP + 26}" width="{BED_X1 - BED_X0}" height="20" fill="#000" opacity="0.25"/></g>'
         f'<path d="M {BED_X0 + 12} {BED_TOP - 6} L {BED_X1 - 12} {BED_TOP - 6}" stroke="#f0c8a0" stroke-width="4" opacity="0.5"/>')
    r = random.Random(seed)
    for k in range(18):
        x = r.uniform(BED_X0 + 6, BED_X1 - 6); a = r.uniform(-2.6, -0.5)
        o += f'<path d="M {x:.0f} {BED_TOP + r.uniform(30, 44):.0f} l {14 * math.cos(a):.0f} {14 * math.sin(a):.0f}" stroke="#e8cc84" stroke-width="2.5"/>'
    o += (f'<ellipse cx="256" cy="{BED_TOP - 16}" rx="56" ry="24" fill="#e8dcc0" stroke="{OUT}" stroke-width="4"/>'
          f'<path d="M 216 {BED_TOP - 20} C 242 {BED_TOP - 32}, 276 {BED_TOP - 32}, 298 {BED_TOP - 22}" stroke="#c8b894" stroke-width="4" fill="none"/>')
    if mode == "folded":
        o += (f'<path d="M 470 {BED_TOP - 30} L 590 {BED_TOP - 34} C 604 {BED_TOP - 20}, 606 {BED_TOP + 10}, 596 {BED_TOP + 34} L 474 {BED_TOP + 36} C 462 {BED_TOP + 10}, 462 {BED_TOP - 14}, 470 {BED_TOP - 30} Z" '
              f'fill="#6e5a46" stroke="{OUT}" stroke-width="4"/>'
              + "".join(f'<path d="M 472 {BED_TOP - 22 + k * 18} L 598 {BED_TOP - 26 + k * 18}" stroke="#a8884e" stroke-width="5" opacity="0.8"/>' for k in range(4)))
    elif mode == "sleeper":
        pts = blanket_path(lump)
        d = smooth_path(pts)
        o += (f'<path d="{d}" fill="#6e5a46" stroke="{OUT}" stroke-width="4"/>'
              f'<clipPath id="blk{seed}"><path d="{d}"/></clipPath><g clip-path="url(#blk{seed})">'
              + "".join(f'<path d="M {x} 880 L {x - 30} 1010" stroke="#a8884e" stroke-width="7" opacity="0.7"/>' for x in range(260, 620, 46))
              + f'<rect x="200" y="990" width="420" height="30" fill="#000" opacity="0.25"/>'
              f'<rect x="330" y="930" width="64" height="44" rx="4" transform="rotate(-6,362,952)" fill="#8a3a2a" stroke="{OUT}" stroke-width="3"/></g>')
        if lump > 0.6:
            o += f'<path d="M 252 {lerp(966, 924, lump):.0f} C 270 {lerp(964, 914, lump):.0f}, 300 {lerp(964, 916, lump):.0f}, 316 {lerp(966, 926, lump):.0f}" stroke="#4e3e30" stroke-width="4" fill="none" opacity="0.7"/>'
    if straw > 0:
        r = random.Random(seed + 9)
        for k in range(int(70 * straw)):
            x = r.uniform(BED_X0 - 10, BED_X1 + 20); y = r.uniform(BED_TOP - 40, BED_TOP + 30); a = r.uniform(0, 3.14)
            o += f'<path d="M {x:.0f} {y:.0f} l {20 * math.cos(a):.0f} {20 * math.sin(a) * 0.5:.0f}" stroke="#ecd088" stroke-width="3.5" stroke-linecap="round"/>'
    return o


def straw_bits(t, hits, x, y, seed=0, n=26, floor=None):
    """straw bursting up where the club lands (world space), falling back"""
    o = ""
    for hi, h in enumerate(hits):
        u = t - h
        if u < 0 or u > 2.4:
            continue
        r = random.Random(seed + hi * 31)
        for k in range(n):
            vx = r.uniform(-320, 320); vy = r.uniform(-900, -350); a0 = r.uniform(0, 6.3); spin = r.uniform(-9, 9)
            xx = x + r.uniform(-90, 90) + vx * u * (1 - 0.25 * u)
            yy = y + vy * u + 0.5 * 1600 * u * u
            lim = floor if floor is not None else (BED_TOP + 10 if BED_X0 - 40 < xx < BED_X1 + 40 else hbg.CAVE_FLOOR + 220)
            if yy > lim:
                yy = lim
                a = a0
            else:
                a = a0 + spin * u
            Lx = r.uniform(14, 26)
            o += (f'<path d="M {xx - Lx * math.cos(a) / 2:.1f} {yy - Lx * math.sin(a) / 2:.1f} l {Lx * math.cos(a):.1f} {Lx * math.sin(a):.1f}" '
                  f'stroke="{r.choice(("#ecd088", "#d8b860", "#f4e0a0"))}" stroke-width="3.6" stroke-linecap="round"/>')
    return o


def club_hits(t, hits, up=0.3, down=0.16):
    """0 (club raised) .. 1 (club landed) for a series of blows landing at the times `hits` (it stays down after the last one)"""
    for i, h in enumerate(hits):
        if t < h - down:
            return 0.0
        if t < h:
            return ease((t - (h - down)) / down)
        if i == len(hits) - 1:
            return 1.0
        if t < h + up:
            return 1 - ease((t - h) / up)
    return 1.0


def cave(pal, blur=0):
    return hk(f"cave_{pal}", lambda: hbg.cave_home(pal), blur)


def castle_bg(pal="dusk"):
    return hk(f"castle_{pal}", lambda: hbg.castle(pal))


# the cave: where people are
DV = (820, 1700, 0.62)               # the div standing by the bed (x, feet, scale)
HB = (400, 990, 0.42)                # Hasan sitting on the bed (x, the mattress where he sits, scale)
HJ = (150, 1436, 0.42)               # Hasan hiding behind the jar (x, feet, scale): his eyes over the rim


def div_cave(t, lines=(), seed=0, x=None, feet=None, mo=None, mw=None, **kw):
    q = dict(turn=-0.35, gx=-0.7, gy=0.4, brow=-0.2, furrow=0.8, armL=(18, 30), armR=(18, 30), wind=0.0)
    q.update(kw)
    return at_feet(DIV, tpm(lines, t, seed, mo, mw, **q), t, x if x is not None else DV[0], feet if feet is not None else DV[1], DV[2])


def hasan_bed(t, lines=(), seed=0, x=None, s=None, yb=None, **kw):
    """Hasan sitting on the guest's bed"""
    s = s or HB[2]
    q = dict(legs="sit", turn=0.3, gx=0.6, gy=-0.2, brow=0.3, armL=("ik", 150, 430), armR=("ik", -150, 430), wind=0.0)
    q.update(kw)
    return at_neck(HASAN, tp(lines, t, seed, **q), t, x if x is not None else HB[0], seat_neck(HASAN, yb if yb is not None else HB[1], s), s)


def torches(t, k=1.0):
    return "".join(torch_flame(x, y - 4, t, k, 1.0, seed=i) for i, (x, y) in enumerate(hbg.TORCHES))


# ================================================================ S1 hook (0-6.0): night in the cave; the div raises his club over the bed
def strike_pose(t, raise_t, strike_t, hits, x, feet, s):
    """the div's club arm (armR, the left of the picture) for a raise at raise_t and blows at `hits` landing on the bed; returns (armR, club angle).
    Raised: the hand up and out to the left, clear of his face, the club over his head; landed: the hand in front at chest height, the club down
    on the bed."""
    up = ramp(t, raise_t, raise_t + 0.7)
    hit = club_hits(t, hits) if t >= hits[0] - 0.2 else 0.0
    # before the raise: the club held up at his side, the arm out to the left and clear of his face (like ("ik", -300, 120))
    held, raised = ik_feet(DIV, x, feet, s, x - 190, feet - 726), ik_feet(DIV, x, feet, s, x - 260, feet - 1230)
    landed = ik_feet(DIV, x, feet, s, x - 420, feet - 1000, down=True)
    ang = lerp(lerp(-10, 40, up), -180, hit)          # landed: the arm stretched out over the bed, the club hammering straight down on it
    return arm_between(DIV, arm_between(DIV, held, raised, up, -1), landed, hit, -1), ang


def s1():
    dur = AU.S["s2"]
    imp = AU.IMPACT_H
    bgc = cave("night")
    camA = shake(cam_push(1.0, 1.05, 520, 960, dur), (imp,), amp=18)

    def mid(t):
        o = bed_svg(t, "sleeper", 1.0, seed=1)
        u = ramp(t, 0.0, 1.35)
        walking = t < 1.35
        x = lerp(1040, DV[0], u)
        arm, ang = strike_pose(t, AU.RAISE_H, imp - 0.2, (imp,), x, DV[1], DV[2])
        q = dict(legs="walk" if walking else "stand", phase=t * 3.2, turn=-0.4, gx=-0.8, gy=0.5, brow=-0.3, furrow=1.0, smile=0.6,
                 armR=arm, propR=("club", ang), armL=(70 + 10 * math.sin(t * 3), 100), nod=10)
        o += div_cave(t, L(0.0, "p2s1a"), 31, x=x, **q)
        o += straw_bits(t, (imp,), 420, 950, seed=3)
        return o

    def flash(im, t):
        if imp <= t < imp + 0.07:
            im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 150)))
        elif t >= imp + 0.07:
            im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 255)))
    return [Shot(dur, bgc, mid, fg=jar_img("night"), cam=camA, bg_par=1.0, light=NIGHT_C, grade="night", bloom=0.5, fade_in=0.4, fx=[flash])]


# ================================================================ S2 title (6.0-10.6): the dark forest at dusk, the div towering over little Hasan
def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    fgd = forest_fg("dusk")

    def mid(t):
        o = at_feet(DIV, P(turn=-0.3, gx=-0.7, gy=0.5, furrow=1.1, brow=-0.3, armR=("ik", -300, 120), propR=("club", -10), armL=(30, 50),
                           breathe=math.sin(t * 1.4), blink=blink_at(t, 7)), t, 650, 1660, 0.68)
        jit = 2.0 * math.sin(t * 41)
        o += at_feet(HASAN, P(turn=0.3, gx=0.8, gy=-0.8, brow=1.0, furrow=-0.5, armR=("ik", -40, 330), propR="bundle", armL="chest", tilt=jit,
                              blink=blink_at(t, 8)), t, 430 + jit, 1420, 0.29)
        return o
    return [Shot(dur, forest("dusk"), mid, fg=fgd, cam=cam_push(1.0, 1.05, 540, 1000, dur), light=FOREST_L, grade="night", bloom=0.6,
                 fade_in=0.3, fade_out=0.4)]


# ================================================================ S3 face to face (10.6-47.6)
def s3():
    shots = []
    # A: the two of them on the path, Hasan backing away towards the boulder (narration)
    d = AU.DIV_CLOSE - AU.WIDE
    camA = cam_push(1.08, 1.12, 540, LIFT, d)

    def midA(t):
        u = ramp(t, 0.3, 3.8)
        jit = 2.0 * math.sin(t * 43)
        x = lerp(480, 340, u)
        o = at_feet(HASAN, P(legs="walk" if 0.3 < t < 3.8 else "stand", phase=-t * 4.0, turn=0.3, gx=0.8, gy=-1.4, brow=1.0, furrow=-0.5, sad=0.2,
                              armR=("ik", -40, 330), propR="bundle", armL="chest", tilt=jit, wind=0.3, blink=blink_at(t, 9)), t, x + jit, 1352, HR[2])
        lean = ramp(t, 0.5, 2.5)
        o += div_two(t, (), 32, x=DR[0] + 10, turn=-0.35, gx=-0.8, gy=0.8, nod=10 * lean, smile=0.3, armR=("ik", -300, 120), propR=("club", -10),
                     armL=(30, 50), breathe=math.sin(t * 1.4))
        return o
    shots.append(Shot(d, rock_bg(), midA, cam=camA, bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6, fade_in=0.4,
                      fx=[Motes(30, 61, (230, 230, 170), (0, 300, W, 1400), (8, 4), amax=70)]))

    # B: the div close, low: "A little bald man! I'm so hungry… I'll eat you for dinner!" — he rubs his belly, licks his lips
    d = AU.HASAN_CLOSE - AU.DIV_CLOSE
    LB = L(AU.DIV_CLOSE, "p2s3b")
    xB, ynB, sB = 560, 1060, 0.9

    def midB(t):
        lick = pulse(t, 3.0, 3.6)
        rub = 14 * math.sin(t * 8)
        q = tpm(LB, t, 33, mo=0.45 * lick, turn=-0.25, gx=-0.6, gy=1.2, brow=-0.3 + 0.5 * lick, furrow=1.0, smile=0.5, nod=8,
                armL=neck_ik(DIV, xB, ynB, sB, xB + 120 + rub, ynB + 330, down="auto"), armR=("ik", -300, 120), propR=("club", -10), wind=0.3)
        return at_neck(DIV, q, t, xB, ynB, sB)
    shots.append(Shot(d, forest("dusk", blur=8), midB, cam=cam_push(1.0, 1.05, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.6))

    # C: Hasan close: "Eat… me?" — he gulps; then his head gleams: an idea, a slow cheeky smile
    d = AU.BRAG - AU.HASAN_CLOSE
    LC = L(AU.HASAN_CLOSE, "p2s3c")
    tg = AU.GULP_T - AU.HASAN_CLOSE; ti = AU.IDEA - AU.HASAN_CLOSE

    def midC(t):
        fear = 1 - ramp(t, ti, ti + 0.5)
        jit = (2.4 * math.sin(t * 41) + 1.6 * math.sin(t * 59)) * fear
        gulp = max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - tg) / 0.35))))
        idea = ramp(t, ti, ti + 0.4)
        q = tp(LC, t, 34, turn=0.2, gx=0.7 - 0.9 * idea, gy=-1.8 + 1.4 * idea, brow=1.0 - 0.6 * idea, furrow=-0.6 + 0.9 * idea, sad=0.3 * fear,
               smile=0.8 * ramp(t, ti + 0.3, ti + 0.9), armL="chest", armR=("ik", -40, 300), propR="bundle", wind=0.3, tilt=jit * 0.6,
               shine=max(0.0, 1 - abs(t - ti - 0.05) / 0.35))
        q["mouth_w"] = q["mouth_w"] + 0.3 * gulp
        q["nod"] += -6 * gulp
        if idea > 0.5:
            q["blink"] = max(q["blink"], 0.4)
        o = at_neck(HASAN, q, t, 520 + jit * 0.5, 1030, 1.2)
        if fear > 0.3:
            o += sweat(520 + jit * 0.5, 1030, 1.2, t)
        return o
    shots.append(Shot(d, forest("dusk", blur=8), midC, cam=cam_push(1.0, 1.05, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5))

    # D: the two-shot: Hasan hops up on the boulder: "Ha! Do you know who I am? I'm Hasan… the strongest man in the world!" — the div laughs
    #    and points at him: "You? Strong? You're as small as a mouse!"
    d = AU.EGG - AU.BRAG
    LDh = L(AU.BRAG, "p2s3d"); LDd = L(AU.BRAG, "p2s3e")
    h0, h1 = AU.HOP[0] - AU.BRAG, AU.HOP[1] - AU.BRAG

    def midD(t):
        hop = ramp(t, h0, h1)
        arc = math.sin(math.pi * hop) * 70
        hx = lerp(340, HR[0], hop); hy = lerp(1352, HR[1], hop) - arc
        proud = ramp(t, 1.2, 1.6)
        fist = pulse(t, 3.1, 4.6, 0.25)
        q = dict(legs="walk" if h0 < t < h1 else "stand", phase=t * 9, gy=-1.0, nod=-6 * proud, brow=0.5, furrow=-0.3, smile=0.6 * proud,
                 armL=("fist_up" if fist > 0.5 else ("hip" if proud > 0.5 else "relaxed")), armR=("hip" if proud > 0.5 else ("ik", -60, 300)),
                 propR=None if proud > 0.5 else "bundle")
        o = hasan_two(t, LDh, 35, x=hx, feet=hy, **q)
        laugh = pulse(t, 5.3, 6.1, 0.15)
        point = ramp(t, 6.3, 6.6) * (1 - ramp(t, 8.4, 8.8))
        ynD = div_neck_two()
        # he aims his club at the little man: it hovers over Hasan's head while he speaks
        armR = ik_feet(DIV, DR[0], DR[1], DR[2], lerp(DR[0] - 204, 540, point), lerp(ynD + 82, 720, point), down=point > 0.5) if point > 0.02 else ("ik", -300, 120)
        dq = dict(nod=8 + 8 * laugh * math.sin(t * 30), smile=0.4 + 0.5 * ramp(t, 5.2, 5.6), brow=0.2, furrow=0.4,
                  armR=armR, propR=("club", lerp(-10, -62, point)), armL=("ik", 100, 380))
        o += div_two(t, LDd, 36, mo=0.5 * laugh, **dq)
        return o
    shots.append(Shot(d, rock_bg(), midD, cam=TWO_CAM(d), bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6,
                      fx=[Motes(30, 62, (230, 230, 170), (0, 300, W, 1400), (8, 4), amax=70)]))

    # E: Hasan with the egg: "Small, but strong! Watch." (hand on his hip) — he takes the egg from his bundle and holds it up high: "I can squeeze
    #    water from a stone!" — crack, drips: "See? Water!"
    d = AU.SQUEEZE - AU.EGG
    LE = L(AU.EGG, "p2s3f", "p2s3g")
    tc = AU.CRACK - AU.EGG
    xE, ynE, sE = 450, 1010, 1.0
    UP = (720, 640)                  # the fist with the egg, held up
    BUNDLE_AT = (400, 1240)

    def midE(t):
        reach = ramp(t, 1.6, 2.0)
        up = ramp(t, 2.1, 2.7)
        squeeze = ramp(t, tc - 0.15, tc)
        shake_ = 3 * math.sin(t * 50) * pulse(t, tc - 0.4, tc + 0.1, 0.1)
        X, Y = UP[0] + shake_, UP[1] + shake_
        in_bundle = neck_ik(HASAN, xE, ynE, sE, BUNDLE_AT[0] + 40, BUNDLE_AT[1], down="auto")
        armL = arm_between(HASAN, arm_between(HASAN, "hip", in_bundle, reach, 1), neck_ik(HASAN, xE, ynE, sE, X, Y, down=True), up, 1)
        q = tp(LE, t, 37, turn=0.25, gx=0.6 + 0.3 * up, gy=-0.6 - 0.8 * up, brow=0.5, furrow=-0.2 - 0.6 * squeeze * (1 - ramp(t, tc + 0.4, tc + 0.8)),
               smile=0.5 + 0.4 * ramp(t, tc + 0.6, tc + 1.0), armL=armL, propL="egg" if (up > 0.05 and squeeze < 1) else None,
               armR=("ik", -60, 330), propR="bundle", wind=0.3)
        o = at_neck(HASAN, q, t, xE, ynE, sE)
        if squeeze >= 1:
            o += egg_goo(X + 12, Y - 30, 1.5, t, tc, n=10)
        return o
    shots.append(Shot(d, forest("dusk", blur=8), midE, cam=cam_push(1.0, 1.04, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5))

    # F: the div: "Water… from a stone?!"; he takes a real stone and squeezes with all his might; it cracks and turns to sand: "Hmph! My stone is dry!"
    d = AU.S["s4"] - AU.SQUEEZE
    LF = L(AU.SQUEEZE, "p2s3h", "p2s3i")
    tg, tcr = AU.GRAB - AU.SQUEEZE, AU.CRUMBLE - AU.SQUEEZE
    xF, ynF, sF = 470, 1040, 0.85

    def midF(t):
        lift = ramp(t, tg, tg + 0.6)
        strain = pulse(t, tg + 0.6, tcr + 0.1, 0.2)
        jit = 4 * math.sin(t * 47) * strain
        open_ = ramp(t, tcr + 0.5, tcr + 0.9)
        X, Y = lerp(780, 770, lift) + jit, lerp(1320, 800, lift) + jit
        armL = neck_ik(DIV, xF, ynF, sF, X, Y + 30, down="auto")
        q = tpm(LF, t, 38, mo=0.6 * (1 - lift) * ramp(t, 0.0, 0.3), turn=-0.15, gx=-0.3 + 1.1 * lift, gy=0.6 - 0.6 * lift,
                brow=0.9 * (1 - lift) - 0.3 * strain, furrow=0.3 + 1.2 * strain + 0.6 * open_, nod=6, armL=armL, openL=open_ > 0.5,
                armR=("ik", -300, 120), propR=("club", -10), wind=0.3, tilt=jit * 0.3)
        if strain > 0.3:
            q["blink"] = max(q["blink"], 0.85 * strain)
            q["mouth_o"] = max(q["mouth_o"], 0.15); q["mouth_w"] = 1.3
        o = at_neck(DIV, q, t, xF + jit * 0.3, ynF, sF)
        if t < tcr + 0.05:
            o += stone_svg(X + 4, Y - 20, 80, crumble=0.0, seed=4, cracks=ramp(t, tcr - 0.6, tcr - 0.1))
        else:
            o += stone_svg(X + 4, Y - 20, 80, crumble=ramp(t, tcr, tcr + 0.4), seed=4, cracks=1.0)
            o += sand(X, Y + 10, t, tcr, dur=1.6, n=110, seed=5, s=1.6)
        if strain > 0.4:
            o += "".join(f'<path d="M {xF + sd * (130 + 20 * math.sin(t * 9)):.0f} {ynF - 330:.0f} l {sd * 30:.0f} -24 M {xF + sd * (140 + 20 * math.sin(t * 9)):.0f} {ynF - 290:.0f} '
                         f'l {sd * 38:.0f} -6" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>' for sd in (-1, 1))
        return o
    shots.append(Shot(d, forest("dusk", blur=8), midF, cam=cam_push(1.0, 1.04, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5, fade_out=0.3))
    return shots


# ================================================================ S4 the contests (47.6-85.2)
def s4():
    shots = []
    # A: "Fine! But can you shout like me?" — the roar: wind and leaves, Hasan clings on
    d = AU.TURN - AU.SHOUT
    LA = L(AU.SHOUT, "p2s4a")
    r0, r1 = AU.ROAR[0] - AU.SHOUT, AU.ROAR[1] - AU.SHOUT
    camA = shake(TWO_CAM(d), [r0 + 0.1 * k for k in range(0, 24, 3)], amp=8, decay=5.0)

    def midA(t):
        roar = pulse(t, r0, r1, 0.25)
        breath = ramp(t, r0 - 0.5, r0) * (1 - ramp(t, r0, r0 + 0.2))       # a big breath in before it
        # his club lies at his feet now (he put it down for the contests); fists on his hips, then flung out for the roar
        q = dict(nod=16 * roar - 8 * breath, gy=0.3, furrow=1.3, brow=-0.5, armR=(lerp(35, 62, roar), lerp(100, 60, roar)),
                 armL=(lerp(35, 62, roar), lerp(100, 60, roar)), tilt=2 * math.sin(t * 40) * roar)
        o = _club_lying(DR[0] - 230, DR[1] - 10, 0.68) + div_two(t, LA, 41, mo=roar, mw=1.0 + 0.3 * roar, **q)
        blown = roar
        jit = 3 * math.sin(t * 37) * blown
        hq = dict(tilt=-14 * blown + jit, gy=-0.3, brow=1.0 * blown + 0.3, furrow=-0.3, sad=0.4 * blown, wind=0.3 + 1.6 * blown,
                  armL=(lerp(10, 150, blown), lerp(18, 100, blown)), armR=(lerp(10, 40, blown), lerp(18, 120, blown)), propR=None)
        hq["blink"] = 0.9 * blown
        o += hasan_two(t, (), 42, x=HR[0] - 6 * blown, **hq)
        o += wind_streaks(t, DR[0] - 60, div_neck_two() - 120, 120, hasan_neck_two() - 60, n=14, seed=3, a=roar)
        return o
    shots.append(Shot(d, rock_bg(), midA, cam=camA, bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6,
                      fx=[GustLeaves(r0 + 0.2, r1, 50, seed=4)]))

    # B: Hasan, blown about, a leaf stuck on his head: "Not bad." (a wave of the hand) "My turn!" (a thumb to his chest) "But cover your ears…"
    #    (hands to his ears) "…or they'll burst!" (hands flung wide)
    d = AU.EARS - AU.TURN
    LB = L(AU.TURN, "p2s4b")
    xB, ynB, sB = 470, 1010, 1.0
    topB = head_top(HASAN, ynB, sB)

    def midB(t):
        leaf = ramp(t, 0.15, 0.45)
        wave = pulse(t, 0.3, 0.95, 0.15)
        chest = pulse(t, 1.15, 1.95, 0.15)
        ears = pulse(t, 2.15, 3.3, 0.15)
        burst = pulse(t, 3.55, 4.7, 0.12)
        if ears > 0.5:
            armL = neck_ik(HASAN, xB, ynB, sB, xB + 130, ynB - 150, down=True); armR = neck_ik(HASAN, xB, ynB, sB, xB - 130, ynB - 150, down=True)
            propR = None
        elif burst > 0.5:
            armL = ("ik", 380, -60, "down"); armR = ("ik", -380, -60, "down"); propR = None
        else:
            armL = (lerp(10, 115, wave) + 12 * math.sin(t * 16) * wave, lerp(18, 40, wave)) if wave > 0.02 else ("chest" if chest > 0.5 else "relaxed")
            armR = ("ik", -60, 330); propR = "bundle"
        q = tp(LB, t, 43, turn=0.25, gx=0.6, gy=-0.4, brow=0.6 + 0.4 * burst, furrow=-0.2, smile=0.5, armL=armL, armR=armR, propR=propR,
               openL=wave > 0.5 or burst > 0.5, openR=burst > 0.5, wind=0.3, tilt=-4 * (1 - ramp(t, 0, 0.8)))
        o = at_neck(HASAN, q, t, xB, ynB, sB)
        if t < 0.9:                              # the leaf on his bald head slides off and falls
            lx, ly = xB + 30 + 90 * leaf, topB + 18 + 380 * leaf ** 2
            o += f'<ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="26" ry="12" transform="rotate({-20 + 220 * leaf:.0f},{lx:.0f},{ly:.0f})" fill="#5a7a3a" stroke="{OUT}" stroke-width="3"/>'
        return o
    shots.append(Shot(d, forest("dusk", blur=8), midB, cam=cam_push(1.0, 1.04, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5))

    # C: the div covers his ears, eyes shut; Hasan cups his hands and leans: "Boo." — "Did you shout? I didn't hear a thing!" — "Lucky you covered
    #    your ears!" (hands on his hips)
    d = AU.THROW - AU.EARS
    LCh = L(AU.EARS, "p2s4c", "p2s4e"); LCd = L(AU.EARS, "p2s4d")
    e0, e1 = AU.EARS_ON[0] - AU.EARS, AU.EARS_ON[1] - AU.EARS
    tp_ = AU.PEEK - AU.EARS
    tboo = [t for lid, t in AU.LINES if lid == "p2s4c"][0] - AU.EARS
    ynD = div_neck_two()
    ynH = hasan_neck_two()

    def midC(t):
        cover = ramp(t, e0, e1) * (1 - ramp(t, tp_ + 0.4, tp_ + 0.9))
        shut = ramp(t, e0, e1) * (1 - ramp(t, tp_, tp_ + 0.3))
        armL = arm_between(DIV, (18, 30), ik_feet(DIV, DR[0], DR[1], DR[2], DR[0] + 92, ynD - 130, down=True), cover, 1)
        armR = arm_between(DIV, (18, 30), ik_feet(DIV, DR[0], DR[1], DR[2], DR[0] - 108, ynD - 130, down=True), cover, -1)
        dq = dict(furrow=1.3 * shut + 0.2, brow=-0.3 + 1.0 * (1 - shut) * ramp(t, tp_, tp_ + 0.3), gy=0.6, armL=armL, armR=armR, nod=6)
        dq["blink"] = 0.95 * shut
        o = _club_lying(DR[0] - 230, DR[1] - 10, 0.68) + div_two(t, LCd, 44, **dq)
        cup = pulse(t, e1 + 0.2, tboo + 0.8, 0.2)
        hips = ramp(t, 5.4, 5.8)
        lean = cup
        if cup > 0.4:
            armL = ik_feet(HASAN, HR[0], HR[1], HR[2], HR[0] + 44, ynH + 18, down="auto"); armR = ik_feet(HASAN, HR[0], HR[1], HR[2], HR[0] + 26, ynH + 30, down="auto")
        else:
            armL = "hip" if hips > 0.5 else "relaxed"; armR = "hip" if hips > 0.5 else ("ik", -60, 300)
        hq = dict(gy=-0.8, brow=0.5, furrow=-0.3, smile=0.3 + 0.5 * ramp(t, 1.5, 2.0), armL=armL, armR=armR, openL=cup > 0.4, openR=cup > 0.4,
                  propR=None if (cup > 0.4 or hips > 0.5) else "bundle", nod=4 * lean, tilt=6 * lean, turn=0.35 + 0.1 * cup)
        o += hasan_two(t, LCh, 45, x=HR[0] + 8 * lean, **hq)
        return o
    shots.append(Shot(d, rock_bg(), midC, cam=TWO_CAM(d, 1.02, 1.06), bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6))

    # D: "Hmm… Then can you throw a stone like THIS?" — the div picks up a big rock, heaves it up over his head and throws it far away over the
    #    forest (it flies over Hasan, who ducks); he shades his eyes to watch it go; a little bird flutters down onto Hasan's bald head
    d = AU.BIRD - AU.THROW
    LD = L(AU.THROW, "p2s4f")
    th = AU.HURL - AU.THROW; tl = AU.BIRD_LANDS - AU.THROW; tb = AU.FAR_BOOM - AU.THROW
    camD = shake(TWO_CAM(d), (tb,), amp=6)
    ynD = div_neck_two()
    ynH = hasan_neck_two()
    topH = head_top(HASAN, ynH, HR[2])
    R = 92                                   # the rock's radius
    P0, P1, P2 = (DR[0] + 30, DR[1] - 330), (DR[0] + 90, ynD - 40), (DR[0] + 10, ynD - 390)

    def rock_at(t):
        pick = ramp(t, 0.3, 0.9)
        lift = ramp(t, 0.9, 2.2)
        back = ramp(t, th - 0.45, th - 0.1)
        if lift <= 0:
            return lerp(DR[0] + 40, P0[0], pick), lerp(DR[1] - 120, P0[1], pick)
        u = lift
        x = (1 - u) ** 2 * P0[0] + 2 * u * (1 - u) * P1[0] + u * u * P2[0]
        y = (1 - u) ** 2 * P0[1] + 2 * u * (1 - u) * P1[1] + u * u * P2[1]
        return x + 50 * back, y + 30 * back

    def midD(t):
        rx, ry = rock_at(t)
        throw = ramp(t, th - 0.1, th + 0.12)
        follow = ramp(t, th, th + 0.25) * (1 - ramp(t, th + 0.7, th + 1.0))
        shade = ramp(t, th + 0.75, th + 1.05)
        rk = rock_at(min(t, th))
        armL = ik_feet(DIV, DR[0], DR[1], DR[2], rk[0] + R * 0.75, rk[1] + R * 0.35, down="auto")
        armR = ik_feet(DIV, DR[0], DR[1], DR[2], rk[0] - R * 0.75, rk[1] + R * 0.35, down="auto")
        if t >= th:                                                          # the arms fly out after the rock, then down and up to shade his eyes
            out = ramp(t, th, th + 0.12)
            armL = arm_between(DIV, arm_between(DIV, armL, (lerp(150, 70, follow), 10), out, 1), (18, 30), shade, 1)
            armR = arm_between(DIV, arm_between(DIV, armR, (lerp(150, 120, follow), 10), out, -1), ik_feet(DIV, DR[0], DR[1], DR[2], DR[0] - 46, ynD - 236, down=True), shade, -1)
        dq = dict(gx=-0.6 - 0.4 * max(throw, shade), gy=0.6 - 2.4 * max(throw, shade), nod=-10 * max(throw, shade) + 8 * ramp(t, 0.3, 0.9) * (1 - ramp(t, 0.9, 1.6)),
                  furrow=1.0 + 0.4 * ramp(t, 1.0, 2.2) * (1 - throw), brow=-0.2 + 0.5 * shade, armL=armL, armR=armR, turn=-0.35 - 0.1 * shade)
        o = _club_lying(DR[0] - 230, DR[1] - 10, 0.68) + div_two(t, LD, 46, mo=0.35 * pulse(t, th - 0.15, th + 0.4, 0.1), **dq)
        if t < th + 0.02:
            o += bgs.boulder(rx, ry, R, seed=8, col="#8a8578", dark="#585448", lit="#b8b2a0")
        u = t - (th + 0.02)
        if 0 <= u < 1.3:                    # the rock flies left over Hasan's head and away over the trees, spinning, shrinking into the distance
            x = rx - 950 * u; y = ry - 330 * u + 120 * u * u
            o += f'<g transform="rotate({-300 * u:.1f},{x:.1f},{y:.1f})">' + bgs.boulder(x, y, R * (1 - 0.6 * min(1, u)), seed=8, col="#8a8578", dark="#585448", lit="#b8b2a0") + "</g>"
        duck = pulse(t, th + 0.2, th + 0.75, 0.12)
        # the bird: flutters down from the upper left and lands on the top of Hasan's head; his eyes roll up to it
        fl = ramp(t, tl - 0.9, tl)
        look = ramp(t, tl + 0.2, tl + 0.5)
        hq = dict(gx=0.7 - 0.6 * look - 0.8 * duck, gy=-0.6 - 1.6 * look - 1.0 * duck, brow=0.5 + 0.5 * max(look, duck), smile=0.2 + 0.5 * ramp(t, tl + 0.6, tl + 1.0),
                  furrow=-0.3, armL="chest" if duck > 0.5 else "relaxed", armR="chest" if duck > 0.5 else ("ik", -60, 300), propR=None if duck > 0.5 else "bundle",
                  nod=14 * duck)
        o += hasan_two(t, (), 47, feet=HR[1] + 0 * duck, **hq)
        if t > tl - 0.9:
            bx = lerp(-60, HR[0] + 4, fl); by = lerp(300, topH + 6, fl) - 40 * math.sin(math.pi * fl)
            o += sparrow(bx, by, 0.55, t, fly=1.0 if fl < 1 else 0.0, flip=False, look=0.5 * math.sin(t * 6))
        return o
    shots.append(Shot(d, rock_bg(), midD, cam=camD, bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6))

    # E: Hasan with the bird on his head: "Is that all? My stone will never come down!" — he takes the bird, holds it up like a stone, throws it up
    d = AU.WAIT - AU.BIRD
    LE = L(AU.BIRD, "p2s4g")
    tk, tt = AU.TAKE - AU.BIRD, AU.TOSS - AU.BIRD
    xE, ynE, sE = 450, 1010, 1.0
    topE = head_top(HASAN, ynE, sE)

    def midE(t):
        reach = ramp(t, tk, tk + 0.4)
        down_ = ramp(t, tk + 0.6, tk + 1.1)
        windup = ramp(t, tt - 0.6, tt - 0.1)
        toss = ramp(t, tt - 0.1, tt + 0.15)
        # the hand: up to the head, down in front with the bird on the fist, back for the throw, up and open
        X = lerp(lerp(lerp(lerp(560, xE + 40, reach), 650, down_), 600, windup), 740, toss)
        Y = lerp(lerp(lerp(lerp(1100, topE + 30, reach), 780, down_), 900, windup), 520, toss)
        at = lambda x_, y_, down="auto": neck_ik(HASAN, xE, ynE, sE, x_, y_, down=down)
        armL = arm_between(HASAN, at(560, 1100), at(xE + 40, topE + 30, True), reach, 1)      # the elbow out beside his head, never over his eyes
        for pose_, k_ in ((at(650, 780), down_), (at(600, 900), windup), (at(740, 520), toss)):
            armL = arm_between(HASAN, armL, pose_, k_, 1)
        q = tp(LE, t, 48, turn=0.25, gx=0.6 - 0.9 * (1 - reach) * ramp(t, 0.0, 0.2), gy=-0.8 - 1.4 * (1 - reach) - 0.8 * toss, brow=0.6, furrow=-0.3, smile=0.6,
               armL=armL, openL=toss > 0.5, armR=("ik", -60, 330), propR="bundle", wind=0.3)
        o = at_neck(HASAN, q, t, xE, ynE, sE)
        if t < tk + 0.4:
            o += sparrow(xE + 8, topE + 6, 1.0, t, look=0.6 * math.sin(t * 5))
        elif t < tt:
            o += sparrow(X + 6, Y - 26, 1.0, t, look=0.3 * math.sin(t * 7))
        else:
            u = t - tt
            o += sparrow(X + 40 + 260 * u, Y - 60 - 900 * u, 1.0 - 0.3 * min(1, u), t, fly=1.0)
        return o
    shots.append(Shot(d, forest("dusk", blur=8), midE, cam=cam_push(1.0, 1.04, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5))

    # F: the two-shot: the div shading his eyes, waiting: "When will it come down?" — Hasan points up: "Never! It's flying to the moon!" — the div's
    #    jaw drops; he stares at the little man
    d = AU.ASIDE - AU.WAIT
    LFd = L(AU.WAIT, "p2s4h"); LFh = L(AU.WAIT, "p2s4i")
    ynD = div_neck_two()

    def midF(t):
        drop = ramp(t, 4.6, 5.0)
        dq = dict(gx=-0.9 + 0.3 * drop, gy=-2.0 + 2.8 * drop, nod=-10 + 16 * drop, brow=0.4 + 0.8 * drop, furrow=0.8 - 1.4 * drop,
                  armR=(ik_feet(DIV, DR[0], DR[1], DR[2], DR[0] - 46, ynD - 236, down=True) if drop < 0.5 else (18, 30)), armL=(18, 30))
        o = _club_lying(DR[0] - 230, DR[1] - 10, 0.68) + div_two(t, LFd, 49, mo=0.7 * drop, **dq)
        pt = pulse(t, 2.4, 4.4, 0.2)
        hq = dict(gy=-1.8 + 1.2 * pt, gx=0.6, brow=0.6, smile=0.6, armL=("raise" if pt > 0.5 else "hip"), armR="hip", propR=None)
        o += hasan_two(t, LFh, 50, **hq)
        return o
    shots.append(Shot(d, rock_bg(), midF, cam=TWO_CAM(d, 1.04, 1.0), bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6, fade_out=0.3))
    return shots


# ================================================================ S5 brothers (85.2-110.6)
def s5():
    shots = []
    # A: the div close, turned away, plotting behind his hand: "This little man is dangerous… Tonight, when he's asleep… I'll squash him!"
    d = AU.HEARD - AU.ASIDE
    LA = L(AU.ASIDE, "p2s5a")
    xA, ynA, sA = 560, 1070, 0.9

    def midA(t):
        q = tp(LA, t, 51, turn=0.45, gx=0.9, gy=0.2, brow=-0.5, furrow=1.3, smile=0.55, nod=6,
               armR=neck_ik(DIV, xA, ynA, sA, xA - 120, ynA - 90, down=True), openR=True, armL=("ik", 120, 420), wind=0.3)
        return at_neck(DIV, q, t, xA, ynA, sA)
    shots.append(Shot(d, forest("dusk", blur=8), midA, cam=cam_push(1.0, 1.05, 560, 820, d),
                      light=dict(CLOSE_F, ramp=(0, W, 0.74, 1.0)), grade="night", bloom=0.5, sun=(1080, 600, 900, (0.04, 0.02, 0.0))))

    # B: Hasan close, a hand behind his ear: he heard
    d = AU.BROTHER - AU.HEARD
    xB, ynB, sB = 520, 1030, 1.2

    def midB(t):
        ear = ramp(t, 0.0, 0.3)
        q = P(turn=-0.15, gx=0.8, gy=0.0, brow=0.2 + 0.4 * ramp(t, 0.8, 1.1), furrow=0.8 * ramp(t, 0.8, 1.1), smile=0.35 * ramp(t, 1.0, 1.5),
              armL=neck_ik(HASAN, xB, ynB, sB, xB + 150, ynB - 160, down=True), openL=True, armR=("ik", -40, 300), propR="bundle", wind=0.3,
              blink=0.35 * ramp(t, 0.8, 1.1), nod=2, tilt=-6 * ear)
        return at_neck(HASAN, q, t, xB, ynB, sB)
    shots.append(Shot(d, forest("dusk", blur=8), midB, cam=cam_push(1.0, 1.04, 540, 820, d), light=CLOSE_F, grade="night", bloom=0.5))

    # C: the two-shot: the div turns with a big false smile, arms wide: "Little hero! Be my brother!…" — Hasan rubs his belly: "Dinner?…"
    d = AU.CASTLE - AU.BROTHER
    LCd = L(AU.BROTHER, "p2s5b"); LCh = L(AU.BROTHER, "p2s5c")
    ynH = hasan_neck_two()

    def midC(t):
        wide = pulse(t, 0.3, 4.6, 0.3)
        dq = dict(smile=0.95, brow=0.6, furrow=-0.4, gy=0.5, armL=(lerp(18, 40, wide), lerp(30, -10, wide)), armR=(lerp(18, 40, wide), lerp(30, -10, wide)),
                  openL=wide > 0.5, openR=wide > 0.5, nod=6)
        o = _club_lying(DR[0] - 230, DR[1] - 10, 0.68) + div_two(t, LCd, 52, **dq)
        rub = pulse(t, 5.1, 7.4, 0.2)
        hq = dict(gy=-0.5, brow=0.7, smile=0.5 + 0.4 * ramp(t, 5.0, 5.4), armL=(ik_feet(HASAN, HR[0], HR[1], HR[2], HR[0] + 20 + 14 * math.sin(t * 9), ynH + 160, down="auto")
                                                                            if rub > 0.5 else "relaxed"), armR=("ik", -60, 300))
        o += hasan_two(t, LCh, 53, **hq)
        return o
    shots.append(Shot(d, rock_bg(), midC, cam=TWO_CAM(d), bg_par=1.0, light=DUSK_F, grade="night", bloom=0.6, fade_out=0.4))

    # D: the cave-castle at dusk: the two walk up the path to the gate (narration)
    d = AU.BED - AU.CASTLE

    def midD(t):
        u = lerp(0.18, 0.58, t / d)
        o = bats(t, hbg.CASTLE_TOWER_WIN[0], hbg.CASTLE_TOWER_WIN[1] - 40, n=5, s=0.8, seed=2)
        x, y, sc = hbg.castle_path_at(u + 0.1)
        o += at_feet(DIV, P(legs="walk", phase=t * 3.2, turn=0.4, gx=0.6, gy=0.0, furrow=0.8, armR=("ik", -300, 120), propR=("club", -10), armL=(20, 40),
                            wind=0.2), t, x, y, sc * 2.3)
        x, y, sc = hbg.castle_path_at(u)
        o += at_feet(HASAN, P(legs="walk", phase=t * 5.0, turn=0.4, gx=0.6, gy=-0.3, armR=("ik", -60, 300), propR="bundle", armL="relaxed", wind=0.2),
                     t, x, y, sc)
        return o
    shots.append(Shot(d, castle_bg("dusk"), midD, cam=cam_push(1.0, 1.06, 520, 1000, d), light=CASTLE_L, grade="night", bloom=0.7, fade_in=0.5))

    # E: inside, the torches lit: Hasan sits on the bed on the ledge, bouncing a little; the div: "Here is your bed, little brother. Sweet dreams…"
    d = AU.WHISPER - AU.BED
    LE = L(AU.BED, "p2s5e")
    camE = cam_push(1.0, 1.04, 540, 960, d)

    def midE(t):
        o = torches(t) + bed_svg(t, "folded", seed=2)
        bounce = 6 * abs(math.sin(t * 6)) * (1 - ramp(t, 0.0, 1.6))
        o += hasan_bed(t, (), 54, yb=HB[1] - bounce, gy=-0.4, gx=0.7, smile=0.5 + 0.3 * ramp(t, 3.4, 3.8), brow=0.5 + 0.4 * ramp(t, 3.4, 3.8),
                       armR=("ik", -160, 420), armL=("ik", 160, 420))
        offer = pulse(t, 0.3, 2.6, 0.3)
        o += div_cave(t, LE, 55, smile=0.8, furrow=0.6 + 0.5 * ramp(t, 2.2, 2.6), brow=-0.4, gy=0.5, nod=8,
                      armR=(lerp(14, 50, offer), lerp(20, 16, offer)), openR=offer > 0.5, armL=(14, 10), propL=("club", 168))
        return o
    shots.append(Shot(d, cave("dusk"), midE, fg=jar_img("dusk"), cam=camE, bg_par=1.0, light=TORCH_C, grade="fire", bloom=0.6, fade_in=0.4, fade_out=0.5,
                      fx=[Glow(lambda t: cam_xy(camE, t, hbg.TORCHES[0][0], hbg.TORCHES[0][1] - 40), 160, (255, 160, 80), 0.3),
                          Glow(lambda t: cam_xy(camE, t, hbg.TORCHES[1][0], hbg.TORCHES[1][1] - 40), 160, (255, 160, 80), 0.3)]))
    return shots


# ================================================================ S6 the night (110.6-127.4)
def s6():
    shots = []
    # A: Hasan close on the bed in the dark: "Squash me? We'll see about that…" — he rubs his hands
    d = AU.STUFF - AU.WHISPER
    LA = L(AU.WHISPER, "p2s6a")
    xA, ynA, sA = 520, 1040, 1.15

    def midA(t):
        rub = pulse(t, 2.6, 3.4, 0.15)
        X = xA + 10 * math.sin(t * 22) * rub
        rubbing = lambda sd: arm_between(HASAN, "chest", neck_ik(HASAN, xA, ynA, sA, X + sd * 22, ynA + 250 - sd * 8, down="auto"), rub, sd)
        q = tp(LA, t, 61, legs="sit", turn=0.15, gx=-0.6, gy=0.1, brow=-0.2, furrow=0.9, smile=0.6, armL=rubbing(1), armR=rubbing(-1), wind=0.0)
        q["blink"] = max(q["blink"], 0.3)
        seat = seat_neck(HASAN, 0, sA) * -1 + ynA          # the mattress he sits on, right under him
        mat = (f'<rect x="-60" y="{seat - 30:.0f}" width="1200" height="150" rx="40" fill="#b8503a" stroke="{OUT}" stroke-width="6"/>'
               + "".join(f'<path d="M {x} {seat - 30:.0f} L {x - 20} {seat + 120:.0f}" stroke="#e8d0a0" stroke-width="16"/>' for x in range(-40, 1140, 70))
               + f'<ellipse cx="60" cy="{seat - 50:.0f}" rx="150" ry="60" fill="#e8dcc0" stroke="{OUT}" stroke-width="6"/>')
        return mat + at_neck(HASAN, q, t, xA, ynA, sA)
    shots.append(Shot(d, cave("night", blur=8), midA, cam=cam_push(1.0, 1.05, 540, 820, d), light=NIGHT_C, grade="night", bloom=0.5, fade_in=0.4))

    # B: insert: the sack of straw pushed under the blanket; the blanket rises over it like a sleeper (the camera close on the bed)
    d = AU.CREEP - AU.STUFF
    k, cx, cy = 2.0, 400, 1010
    bgz = hk("cave_night_bed", lambda: hbg.cave_home("night", zoom=(cx, cy, k)))
    camB = lambda t: (k, cx, cy, W / 2 - cx, H / 2 - cy)

    def midB(t):
        push = ramp(t, 0.1, 1.2)
        lump = ramp(t, 0.3, 1.4)
        o = bed_svg(t, "sleeper", lump, seed=1)
        # the sack slides in from the right under the blanket; Hasan's arm pushing it, then patting the blanket
        sx = lerp(720, 470, push)
        if push < 1:
            o += f'<g transform="translate({sx:.0f},{BED_TOP - 20}) scale(0.8)"><path d="M -90 -40 C -110 0, -90 40, -40 46 L 90 40 C 110 10, 104 -30, 80 -46 Z" fill="#b89664" stroke="{OUT}" stroke-width="5"/>' \
                 + "".join(f'<path d="M {-100 + 8 * j} {-30 + 12 * j} l -24 {-6 + 4 * j}" stroke="#ecd088" stroke-width="4"/>' for j in range(5)) + '</g>'
        pat = ramp(t, 1.4, 1.6)
        hx = lerp(sx + 80, 470 + 40 * math.sin(t * 14) * pat, pat); hy = lerp(BED_TOP - 30, 910 + 10 * abs(math.sin(t * 14)) * pat, pat)
        o += (f'<path d="M 760 {hy + 60:.0f} C 700 {hy + 30:.0f}, {hx + 60:.0f} {hy + 10:.0f}, {hx + 20:.0f} {hy:.0f}" stroke="{OUT}" stroke-width="44" fill="none" stroke-linecap="round"/>'
              f'<path d="M 760 {hy + 60:.0f} C 700 {hy + 30:.0f}, {hx + 60:.0f} {hy + 10:.0f}, {hx + 20:.0f} {hy:.0f}" stroke="#b08a4a" stroke-width="36" fill="none" stroke-linecap="round"/>'
              f'<circle cx="{hx + 20:.0f}" cy="{hy:.0f}" r="18" fill="#8a6a3a" stroke="{OUT}" stroke-width="3"/>'
              f'<ellipse cx="{hx - 4:.0f}" cy="{hy + 2:.0f}" rx="20" ry="15" fill="#f0c8a0" stroke="{OUT}" stroke-width="3"/>')
        return o
    shots.append(Shot(d, bgz, midB, cam=camB, bg_par=0.0, light=NIGHT_C, grade="night", bloom=0.5))

    # C: the wide: the lumpy bed; Hasan's eyes over the jar; the div creeps in: "Sleep well… little brother." — BONK, BONK, BONK: straw flies
    d = AU.JAR - AU.CREEP
    LC = L(AU.CREEP, "p2s1a")
    hits = [h - AU.CREEP for h in AU.BONKS]
    camC = shake(cam_push(1.0, 1.04, 520, 960, d), hits, amp=12)
    ynJ = HJ[1] - FEET * HASAN["bs"] * HJ[2]

    def midC(t):
        flat = sum(ramp(t, h, h + 0.08) for h in hits) / 3
        o = bed_svg(t, "sleeper", 1.0 - 0.85 * flat, straw=flat, seed=1)
        u = ramp(t, 0.0, 1.3)
        x = lerp(1040, DV[0], u)
        arm, ang = strike_pose(t, 3.5, hits[0] - 0.2, hits, x, DV[1], DV[2])
        q = dict(legs="walk" if t < 1.3 else "stand", phase=t * 3.2, turn=-0.4, gx=-0.8, gy=0.5, brow=-0.3, furrow=1.0, smile=0.6 + 0.3 * ramp(t, hits[-1], hits[-1] + 0.3),
                 armR=arm, propR=("club", ang), armL=(70 + 10 * math.sin(t * 3), 100), nod=10)
        o += div_cave(t, LC, 62, x=x, **q)
        o += straw_bits(t, hits, 420, 950, seed=5)
        wince = max(pulse(t, h - 0.02, h + 0.25, 0.05) for h in hits)
        o += at_feet(HASAN, P(turn=0.3, gx=0.9, gy=0.2, brow=1.0, furrow=-0.6, blink=0.95 * wince, mouth_o=0.2, armL="chest", armR="chest", wind=0.0,
                              nod=10 * wince), t, HJ[0], HJ[1] + 6 * wince, HJ[2])
        return o
    shots.append(Shot(d, cave("night"), midC, fg=jar_img("night"), cam=camC, bg_par=1.0, light=NIGHT_C, grade="night", bloom=0.5))

    # D: Hasan behind the jar, close: straw drifting down on his head; the div (off): "Ha! No more little hero!" — a sly grin
    d = AU.GONE - AU.JAR
    xD, ynD, sD = 540, 1120, 1.15
    jar_close = hk("jar_close_night", lambda: tinted(svg_render(jar_svg(540, 2295, 1260)), JAR_TINT["night"]))

    def midD(t):
        q = P(turn=0.2, gx=0.9, gy=0.0, brow=1.0 - 0.8 * ramp(t, 1.4, 1.8), furrow=-0.5 + 1.0 * ramp(t, 1.4, 1.8), smile=0.6 * ramp(t, 1.6, 2.1),
              armL="chest", armR="chest", wind=0.0, blink=blink_at(t, 63), nod=4)
        o = at_neck(HASAN, q, t, xD, ynD, sD)
        r = random.Random(4)
        for k in range(14):
            st = r.uniform(-1.5, 1.6); x0 = r.uniform(200, 880)
            uu = t - st
            if uu < 0:
                continue
            yy = 250 + 260 * uu
            if yy > head_top(HASAN, ynD, sD) + 30 and abs(x0 - xD) < 140:
                yy = head_top(HASAN, ynD, sD) + 30 + 0.002 * (x0 - xD) ** 2
            a = r.uniform(0, 3) + 0.6 * math.sin(uu * 3)
            o += f'<path d="M {x0 + 30 * math.sin(uu * 2):.0f} {yy:.0f} l {26 * math.cos(a):.0f} {26 * math.sin(a):.0f}" stroke="#ecd088" stroke-width="5" stroke-linecap="round"/>'
        return o
    shots.append(Shot(d, cave("night", blur=8), midD, fg=jar_close, cam=cam_push(1.0, 1.04, 540, 900, d), light=NIGHT_C, grade="night", bloom=0.5))

    # E: the wide: the div stomps away to the right shouldering his club; Hasan rises from behind the jar, straw on his head
    d = AU.MORNING - AU.GONE
    camE = cam_push(1.04, 1.06, 520, 960, d)

    def midE(t):
        o = bed_svg(t, "sleeper", 0.15, straw=1.0, seed=1)
        u = ramp(t, 0.0, 1.8)
        q = dict(legs="walk" if t < 1.9 else "stand", phase=t * 3.6, turn=0.4, gx=0.8, gy=0.2, brow=-0.2, furrow=0.4, smile=0.7,
                 armR=("ik", -300, 120), propR=("club", -10), armL=(18, 30), nod=4)
        o += div_cave(t, (), 64, x=lerp(DV[0], 1260, u), **q)
        rise = ramp(t, 1.0, 1.8)
        o += at_feet(HASAN, P(turn=0.3 - 0.6 * rise, gx=0.9 - 1.6 * rise, gy=0.3, brow=0.6, furrow=-0.2, smile=0.5 * rise, armL="chest", armR="chest", wind=0.0,
                              blink=blink_at(t, 65)), t, HJ[0], HJ[1] - 50 * rise, HJ[2])
        o += "".join(f'<path d="M {HJ[0] + dx} {head_top(HASAN, HJ[1] - FEET * HASAN["bs"] * HJ[2] - 50 * rise, HJ[2]) + 8 + dy} l 22 {-8 + dy}" stroke="#ecd088" stroke-width="4" stroke-linecap="round"/>'
                     for dx, dy in ((-20, 4), (0, 0), (12, 6)))
        return o
    shots.append(Shot(d, cave("night"), midE, fg=jar_img("night"), cam=camE, bg_par=1.0, light=NIGHT_C, grade="night", bloom=0.5, fade_out=0.6))
    return shots


# ================================================================ S7 the morning (127.4-150.4)
def s7():
    shots = []
    # A: the div yawns in from the right; Hasan sits up in the bed stretching: "Good morning, brother! I slept well… but a mosquito bit me last night!"
    d = AU.FRIGHT - AU.MORNING
    LA = L(AU.MORNING, "p2s7a")
    camA = cam_push(1.0, 1.04, 540, 960, d)
    xH, ybH, sH = HB[0] - 40, HB[1], HB[2]
    ynH = seat_neck(HASAN, ybH, sH)

    def midA(t):
        o = bed_svg(t, "none", straw=1.0, seed=1)
        stretch = pulse(t, 0.6, 1.8, 0.3)
        scratch = pulse(t, 3.4, 5.4, 0.2)
        if scratch > 0.4:
            armL = neck_ik(HASAN, xH, ynH, sH, xH + 40 + 8 * math.sin(t * 20), head_top(HASAN, ynH, sH) + 20, down=True)
        else:
            armL = "raise" if stretch > 0.5 else ("ik", 170, 420)
        q = tp(LA, t, 71, legs="sit", turn=0.3, gx=0.7, gy=-0.2, brow=0.5, furrow=-0.2, smile=0.6, armL=armL, armR=("raise" if stretch > 0.5 else ("ik", -170, 420)),
               wind=0.0)
        o += at_neck(HASAN, P(**q), t, xH, ynH, sH)
        o += quilt(xH, ynH, sH, t, 0.0, 0.0, 7).replace("#9a3434", "#6e5a46").replace("#e8c070", "#a8884e").replace("#5a1e22", "#4a3a2c").replace("#c86a5a", "#8a7a64")
        o += "".join(f'<path d="M {xH + dx} {head_top(HASAN, ynH, sH) + 6 + dy} l 16 {-6 + dy}" stroke="#ecd088" stroke-width="3.5" stroke-linecap="round"/>'
                     for dx, dy in ((-14, 4), (6, 0)))
        if scratch > 0.4:
            bx, by = xH + 30, head_top(HASAN, ynH, sH) + 14
            o += f'<circle cx="{bx}" cy="{by}" r="9" fill="#e86a6a" stroke="{OUT}" stroke-width="2"/>'
        u = ramp(t, 0.0, 1.4)
        yawn = pulse(t, 0.0, 1.6, 0.4)
        freeze = ramp(t, 1.8, 2.2)
        dq = dict(legs="walk" if t < 1.4 else "stand", phase=t * 3.0, turn=-0.4, gx=-0.8, gy=0.4, brow=0.2 + 0.8 * freeze, furrow=0.4 - 0.9 * freeze,
                  armL=(lerp(18, 150, yawn), lerp(30, -20, yawn)), armR=(lerp(18, 150, yawn), lerp(30, -20, yawn)))
        dq_ = tp((), t, 72, **dq)
        dq_["mouth_o"] = max(dq_["mouth_o"], 0.95 * yawn, 0.35 * freeze)
        dq_["blink"] = max(dq_["blink"], 0.8 * yawn)
        o += at_feet(DIV, dq_, t, lerp(1100, DV[0], u), DV[1], DV[2])
        return o
    shots.append(Shot(d, cave("morning"), midA, fg=jar_img("morning"), cam=camA, bg_par=1.0, light=MORN_C, grade="warm", bloom=0.6, fade_in=0.5,
                      fx=[Motes(40, 71, (255, 240, 200), (60, 300, 700, 1100), (-10, 18), amax=90)]))

    # B: the div close, terrified: "Uh… mo… mosquito?!" — his club slips out of his hand
    d = AU.CRY - AU.FRIGHT
    LB = L(AU.FRIGHT, "p2s7b")
    tdr = AU.DROP_T - AU.FRIGHT
    xB, ynB, sB = 560, 1070, 0.9

    def midB(t):
        jit = 3 * math.sin(t * 45) + 2 * math.sin(t * 61)
        cheeks = ramp(t, 0.1, 0.4)
        to = lambda sd: arm_between(DIV, (18, 30), neck_ik(DIV, xB, ynB, sB, xB + sd * 128, ynB - 90, down="auto"), cheeks, sd)
        q = tpm(LB, t, 73, mo=0.45, turn=-0.1, gx=-0.3, gy=0.2, brow=1.5, furrow=-1.0, nod=-4, tilt=jit * 0.4,
                armL=to(1), armR=to(-1), openL=True, openR=True, wind=0.3)
        q["blink"] = min(q["blink"], 0.3)
        o = at_neck(DIV, q, t, xB + jit, ynB, sB)
        o += "".join(f'<path d="M {xB + sd * (150 + 30 * ((t * 1.3 + k * 0.5) % 1)):.0f} {ynB - 340 + 260 * ((t * 1.3 + k * 0.5) % 1):.0f} c {sd * 10} 10, {sd * 10} 22, 0 26 '
                     f'c {-sd * 12} -4, {-sd * 12} -16, 0 -26 Z" fill="#bfe6ff" stroke="{OUT}" stroke-width="2.5" opacity="{1 - ((t * 1.3 + k * 0.5) % 1):.2f}"/>'
                     for sd in (-1, 1) for k in range(2))
        return o
    shots.append(Shot(d, cave("morning", blur=8), midB, cam=cam_push(1.0, 1.05, 560, 820, d), light=MORN_C, grade="warm", bloom=0.5))

    # C: a girl crying high up the stair; Hasan looks up at the tower door: "Who's crying up there?" — the div, flustered: "No… nobody! Just the wind!"
    d = AU.LOOK - AU.CRY
    LCh = L(AU.CRY, "p2s7c"); LCd = L(AU.CRY, "p2s7d")

    def midC(t):
        o = bed_svg(t, "none", straw=1.0, seed=1)
        up = ramp(t, 0.6, 1.0)
        q = tp(LCh, t, 74, legs="sit", turn=0.1 - 0.2 * up, gx=0.7 - 0.9 * up, gy=-0.2 - 2.2 * up, brow=0.9 * up, furrow=0.3 * up, nod=-8 * up, armL=("ik", 170, 420),
               armR=("ik", -170, 420), wind=0.0)
        o += at_neck(HASAN, P(**q), t, xH, ynH, sH)
        o += quilt(xH, ynH, sH, t, 0.0, 0.0, 7).replace("#9a3434", "#6e5a46").replace("#e8c070", "#a8884e").replace("#5a1e22", "#4a3a2c").replace("#c86a5a", "#8a7a64")
        wave = pulse(t, 2.7, 5.6, 0.2)
        glance = pulse(t, 1.0, 2.4, 0.2) + pulse(t, 4.4, 5.0, 0.15)
        wv = 40 * math.sin(t * 13)
        dq = dict(gx=-0.8 + 0.4 * min(1, glance), gy=0.4 - 2.4 * min(1, glance), brow=0.9, furrow=-0.5, smile=0.4 * wave,
                  armL=arm_between(DIV, (18, 30), ("ik", 340 + wv, -40, "down"), wave, 1),
                  armR=arm_between(DIV, (18, 30), ("ik", -340 + wv, -40, "down"), wave, -1), openL=wave > 0.5, openR=wave > 0.5)
        o += div_cave(t, LCd, 75, **dq)
        return o
    shots.append(Shot(d, cave("morning"), midC, fg=jar_img("morning"), cam=cam_push(1.04, 1.0, 540, 900, d), bg_par=1.0, light=MORN_C, grade="warm", bloom=0.6,
                      fx=[Motes(40, 72, (255, 240, 200), (60, 300, 700, 1100), (-10, 18), amax=90)]))

    # D: Hasan close, looking up: "That's not the wind…"
    d = AU.DOOR - AU.LOOK
    LD = L(AU.LOOK, "p2s7e")
    xD, ynD, sD = 520, 1050, 1.15

    def midD(t):
        q = tp(LD, t, 76, legs="sit", turn=-0.05, gx=-0.4, gy=-2.4, brow=-0.1, furrow=0.9, smile=0.0, nod=-10, tilt=-3, armL="chest", armR="chest", wind=0.0)
        return at_neck(HASAN, P(**q), t, xD, ynD, sD)
    shots.append(Shot(d, cave("morning", blur=8), midD, cam=cam_push(1.0, 1.04, 540, 820, d), light=MORN_C, grade="warm", bloom=0.5))

    # E: the tower door at the top of the stair, light under it, a shadow passing behind the little barred window (the end card comes on it)
    d = AU.TOTAL - AU.DOOR
    dx0, dy0, dx1, dy1 = hbg.TOWER_DOOR
    cx, cy, k = (dx0 + dx1) / 2, dy0 + 200, 2.4
    bgz = hk("cave_morning_door", lambda: hbg.cave_home("morning", zoom=(cx, cy, k)))

    camE = cam_push(1.0, 1.08, W / 2, H / 2, d)

    def fxE(im, t):
        """a shadow passing behind the little barred window: someone up there"""
        u = (t * 0.3) % 1.0
        kc = camE(t)[0]
        to = lambda x, y: (((x - cx) * k + W / 2 - W / 2) * kc + W / 2, ((y - cy) * k + H / 2 - H / 2) * kc + H / 2)
        x0, y0 = to(dx0 + 46, dy0 + 20); x1, y1 = to(dx0 + 84, dy0 + 46)
        sx = lerp(x0 - 40, x1 + 40, u)
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rectangle((x0, y0, x1, y1), fill=255)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((sx - 26, y0 - 6, sx + 26, y1 + 60), fill=(26, 14, 8, int(200 * math.sin(math.pi * u))))
        sh.putalpha(Image.fromarray(np.minimum(np.asarray(sh.getchannel("A")), np.asarray(mask))))
        im.alpha_composite(sh)
    shots.append(Shot(d, bgz, None, cam=camE, bg_par=1.0, light=MORN_C, grade="warm", bloom=0.7, fade_out=0.8, fx=[fxE]))
    return shots


def _club():
    from chars import prop, Ctx
    return prop(Ctx(1.0), "club", 0, 0, 0, 0)


def _club_lying(x, y, s=0.62):
    """the div's club lying on the ground, its thick end to the left"""
    return f'<g transform="translate({x},{y}) rotate(-96) scale({s})">' + _club() + '</g>'


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7}
