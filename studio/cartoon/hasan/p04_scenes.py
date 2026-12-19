"""Part 4 · The Glass of Life — 2D cartoon (Hasan Kachal, the last part). Timing matches hasan/p04_audio.py
(scene starts s1 0, s2 5.4, s3 10.0, s4 34.0, s5 60.6, s6 81.6; end card 118.2; total 123.4).
New here: the big stone Hasan stands on (`stone_svg`), the div kneeling (`div_kneel`: legs "none" with knees on the ground), the glass held high
and thrown (`raised_glass`), the glass smashing (`shatter`: shards, sparkles, the light escaping), the div turning grey and blowing away as
black smoke (`grey_filter`, `Smoke`), dizzy stars (`dizzy`), the donkey loaded with the div's gold (`gold_donkey`), the king (cast KING) on
his throne, the wedding (CHEHEL_GIS_BRIDE, HASAN_GROOM under the canopy of lbg.wedding), the ending by the warm oven."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, FEET, OUT, SKINS, Ctx, horse, arm_between, prop
from stage import at_neck, at_feet, Glow, lw_for, back_heads, rising
import bgs, hbg, zbg, lbg
from cast import *
import p04_audio as AU
from p01_scenes import (P, tp, cam_xy, shake, hk, neck_ik, seat_neck, sweat, soft_dark, Leaves, div_shadow, LIFT, hasan_seated, zs, hut, village,
                        HX, HFL, HS, LIFTK, OVEN, oven_glow, smoke, birds)
from p02_scenes import ik_feet, head_top, ramp, pulse, tpm, castle_bg, bats, _club_lying, CASTLE_L
from p03_scenes import life_glass, GlowK, glass_light, roots, hasan_glass, GH, GL, NIGHT_T, hole_svg, earth_pile, fingers_on, cg_pose, hasan_pose


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)] (a line said twice: the take nearest after t0)"""
    out = []
    for i in ids:
        ts_ = [t for lid, t in AU.LINES if lid == i]
        t = min(ts_, key=lambda v: (v < t0 - 1.0, abs(v - t0)))
        out.append((i, t - t0))
    return out


# ---------------------------------------------------------------- lights
DAWN_T = dict(rim=(-5, -3), rim_col=(1.0, 0.8, 0.72), rim_str=0.6, ambient=(0.82, 0.76, 0.86))
DAWN_CLOSE = dict(rim=(-6, -2), rim_col=(1.0, 0.82, 0.72), rim_str=0.7, ramp=(0, W, 1.04, 0.9), ambient=(0.86, 0.8, 0.9))
MORNING_V = dict(rim=(5, -3), rim_col=(1.0, 0.9, 0.7), rim_str=0.6, ramp=(0, W, 0.92, 1.05))
HALL_L = dict(rim=(5, -3), rim_col=(1.0, 0.92, 0.75), rim_str=0.55, ramp=(0, W, 0.95, 1.05))
WED_L = dict(point=(540, 900, 1100, 0.72, 1.12, (1.0, 0.7, 0.4)), rim=(4, -3), rim_col=(1.0, 0.75, 0.45), rim_str=0.6)

arm_mix = arm_between                # the arm moving smoothly from pose a to pose b as k goes 0 -> 1 (it used to turn the angles, which swung it across the face)


# ---------------------------------------------------------------- the stone, the kneeling div, the raised glass
STONE = (226, 936, 124)              # the big stone by the hole (centre x, centre y, radius): its foot at y ~1004
HST = (232, 850, 0.34)               # Hasan standing on it (x, feet, scale)
DK = (720, 1004, 0.52)               # the div kneeling / standing on the mound (x, ground, scale)


def stone_svg(dawn=True):
    x, y, r = STONE
    return (f'<ellipse cx="{x}" cy="{y + r * 0.58:.0f}" rx="{r * 1.25:.0f}" ry="{r * 0.2:.0f}" fill="#000" opacity="0.35"/>'
            + bgs.boulder(x, y, r, seed=41, col="#6e6a74" if dawn else "#3e3e48", dark="#3e3a46" if dawn else "#22222a",
                          lit="#b0a6b4" if dawn else "#6a6e80"))


def scene_ground(t, club=False, k=1.0):
    """the dug hole, the earth pile, the stone (and the div's club lying)"""
    o = earth_pile(130, 975, 1.0) + hole_svg(hbg.ROOTS_HOLE[0], hbg.ROOTS_HOLE[1], 1.0, seed=3) + stone_svg()
    if club:
        o += _club_lying(DK[0] - 210, DK[1] + 6, 0.5)
    return o


def div_kneel(t, lines=(), seed=0, x=None, ground=None, s=None, drop=1.0, mo=None, mw=None, filt=None, opacity=1.0, **kw):
    """the div on his knees (legs "none", the knees on the ground under the hide), hands clasped, begging; drop 0 standing .. 1 kneeling"""
    x = x if x is not None else DK[0]; ground = ground if ground is not None else DK[1]; s = s or DK[2]
    kneel_neck = ground - 760 * DIV["bs"] * s
    stand_neck = ground - FEET * DIV["bs"] * s
    yn = lerp(stand_neck, kneel_neck, ease(drop))
    q = dict(turn=-0.3, gx=-0.6, gy=-0.6, brow=1.0, furrow=-0.6, sad=0.9, armL=("ik", 330, 60 + (170 - 170) * 0.6, "down"), armR=("ik", -330, 60 + (170 - 170) * 0.6, "down"), openL=True,
             openR=True, wind=0.2, legs="stand" if drop < 0.5 else "none")
    q.update(kw)
    sk, sh, hi = SKINS["div"]
    o = ""
    if drop >= 0.5:
        for side in (-1, 1):
            kx = x + side * 70 * DIV["build"] * s
            o += f'<ellipse cx="{kx:.1f}" cy="{ground - 16 * s:.1f}" rx="{62 * s:.1f}" ry="{36 * s:.1f}" fill="{sk}" stroke="{OUT}" stroke-width="{3 * s + 1:.1f}"/>'
    o += at_neck(DIV, tpm(lines, t, seed, mo, mw, **q), t, x, yn, s)
    if filt:
        o = f'<g filter="url(#{filt})" opacity="{opacity:.2f}">{o}</g>'
    elif opacity < 1:
        o = f'<g opacity="{opacity:.2f}">{o}</g>'
    return o


def grey_filter(fid, k):
    """an SVG filter turning colours towards a dark smoky grey (k 0..1)"""
    a, b, c = 0.3 * 0.35, 0.59 * 0.35, 0.11 * 0.35
    rows = [(1 - k + k * a, k * b, k * c), (k * a, 1 - k + k * b, k * c), (k * a, k * b, 1 - k + k * c)]
    vals = " ".join(f"{r0:.3f} {r1:.3f} {r2:.3f} 0 0" for r0, r1, r2 in rows) + " 0 0 0 1 0"
    return f'<defs><filter id="{fid}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{vals}"/></filter></defs>'


def hand_xy(S, x, yn, s, bx, by):
    """the screen point of a body-coords "ik" target for a person whose neck is at (x, yn)"""
    return x + bx * S["bs"] * s, yn + by * S["bs"] * s


def raised_glass(t, x, feet, s, up=1.0, lines=(), seed=0, glass=True, arm=None, **kw):
    """Hasan standing (feet at (x, feet)), the glass of life held up in his left hand (up 0 at the chest .. 1 high over his head; arm: the hand's
    body-coords target instead)"""
    yn = feet - FEET * HASAN["bs"] * s
    bx, by = arm or (lerp(120, 170, up), lerp(160, -430, up))
    armL = ("ik", bx, by, "down") if arm else arm_between(HASAN, ("ik", 120, 160, "auto"), ("ik", 170, -430, "down"), up, 1)
    q = dict(turn=0.25, gx=0.6, gy=-0.3, brow=0.3, furrow=0.4, armL=armL, armR="relaxed", wind=0.3)
    q.update(kw)
    hx, hy = hand_xy(HASAN, x, yn, s, bx, by)
    o = life_glass(hx + 2 * s / 0.34, hy + 40 * s / 0.34, s * 1.6, t, 1.0, seed=seed + 1) if glass else ""
    return o + at_feet(HASAN, tp(lines, t, seed, **q), t, x, feet, s), (hx, hy)


class Smoke:
    """the div's body breaking up into black smoke blown away to the right (screen space): puffs born over the box between t0 and t1"""
    def __init__(self, box, t0, t1, n=70, seed=0, wind=(260, -110)):
        r = np.random.default_rng(seed)
        x0, y0, x1, y1 = box
        self.p = [(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(t0, t1), r.uniform(26, 50), r.uniform(0, 6.3)) for _ in range(n)]
        self.wind = wind

    def __call__(self, im, t):
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer, "RGBA")
        for x, y, st, r0, ph in self.p:
            u = (t - st) / 2.6
            if u < 0 or u > 1:
                continue
            xx = x + self.wind[0] * u + 20 * math.sin(u * 5 + ph); yy = y + self.wind[1] * u
            rr = r0 * (1 + 1.6 * u)
            a = int(200 * (1 - u) * min(1.0, u * 8))
            g = 22 + int(30 * u)
            d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(g, g, g + 4, a))
        im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(8)))


def shatter(t, t0, x, y, s=1.0, n=26, seed=0):
    """the glass smashing at (x, y): glass shards flying out and falling, sparkles, a ring of light, the bright life escaping upwards"""
    u = t - t0
    if u < 0:
        return ""
    r = random.Random(seed)
    o = ""
    if u < 0.5:
        k = u / 0.5
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(60 + 420 * k) * s:.0f}" fill="none" stroke="#e8f8ff" stroke-width="{(18 * (1 - k)) * s + 1:.1f}" opacity="{1 - k:.2f}"/>'
    for j in range(n):
        a = r.uniform(math.pi * 1.05, math.pi * 1.95); v = r.uniform(380, 900) * s
        vx, vy = v * math.cos(a), v * math.sin(a)
        xx = x + vx * u; yy = y + vy * u + 0.5 * 2200 * s * u * u
        if u > 1.4:
            continue
        sz = r.uniform(8, 20) * s; rot = r.uniform(0, 360) + 500 * u
        o += (f'<path d="M {xx:.1f} {yy - sz:.1f} L {xx + sz * 0.6:.1f} {yy + sz * 0.5:.1f} L {xx - sz * 0.5:.1f} {yy + sz * 0.3:.1f} Z" fill="#d8f0ff" '
              f'fill-opacity="0.75" stroke="#ffffff" stroke-width="{1.5 * s:.1f}" transform="rotate({rot:.0f},{xx:.1f},{yy:.1f})"/>')
    for j in range(16):                                                      # sparkles
        a = r.uniform(0, 2 * math.pi); d_ = r.uniform(60, 260) * s * min(1.0, u * 2.5)
        sx_, sy_ = x + d_ * math.cos(a), y + d_ * math.sin(a) - 120 * s * u
        k = max(0.0, 1 - u / 1.6) * (0.5 + 0.5 * math.sin(u * 20 + j))
        rr = 12 * s * k
        if rr > 0.5:
            o += (f'<path d="M {sx_:.1f} {sy_ - rr:.1f} L {sx_ + rr * 0.25:.1f} {sy_:.1f} L {sx_:.1f} {sy_ + rr:.1f} L {sx_ - rr * 0.25:.1f} {sy_:.1f} Z M {sx_ - rr:.1f} {sy_:.1f} '
                  f'L {sx_:.1f} {sy_ - rr * 0.25:.1f} L {sx_ + rr:.1f} {sy_:.1f} L {sx_:.1f} {sy_ + rr * 0.25:.1f} Z" fill="#ffffff"/>')
    if u < 2.0:                                                               # the life escaping: a spiral of light rising and fading
        k = 1 - u / 2.0
        pts = []
        for j in range(30):
            v = j / 29
            pts.append((x + 80 * s * v * math.sin(v * 10 + u * 6), y - 700 * s * v * min(1.0, u * 1.5)))
        d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
        o += (f'<path d="{d}" stroke="#bfe8ff" stroke-width="{26 * s:.1f}" fill="none" stroke-linecap="round" opacity="{0.35 * k:.2f}"/>'
              f'<path d="{d}" stroke="#ffffff" stroke-width="{8 * s:.1f}" fill="none" stroke-linecap="round" opacity="{0.8 * k:.2f}"/>')
    return o


def dizzy(x, y, t, s=1.0, n=4):
    """little stars and birds circling round a dizzy head at (x, y)"""
    o = ""
    for j in range(n):
        a = t * 4.0 + j * 2 * math.pi / n
        px, py = x + 150 * s * math.cos(a), y + 40 * s * math.sin(a)
        rr = 18 * s
        o += (f'<path d="M {px:.1f} {py - rr:.1f} L {px + rr * 0.3:.1f} {py - rr * 0.3:.1f} L {px + rr:.1f} {py:.1f} L {px + rr * 0.3:.1f} {py + rr * 0.3:.1f} '
              f'L {px:.1f} {py + rr:.1f} L {px - rr * 0.3:.1f} {py + rr * 0.3:.1f} L {px - rr:.1f} {py:.1f} L {px - rr * 0.3:.1f} {py - rr * 0.3:.1f} Z" '
              f'fill="#ffe060" stroke="{OUT}" stroke-width="{2 * s:.1f}"/>')
    return o


def gold_donkey(t, x, y, s, walk=True, phase=0.0, flip=False):
    """a small grey donkey (long ears) walking, two big sacks of the div's gold on its back with coins showing; origin on the ground under it"""
    c = Ctx(lw_for(s))
    sx = -s if flip else s
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({sx:.3f},{s:.3f})">'
    o += horse(c, col="#8e8a80", mane="#3a3430", mule=True, packs="#b8862e", walk=walk, phase=phase, t=t, saddle=False)
    r = random.Random(5)
    for j in range(22):                                                       # coins heaped at the sacks' mouths
        cx_ = r.uniform(-110, 80); cy_ = r.uniform(-470, -430) + (12 if -20 < cx_ < 10 else 0)
        o += f'<ellipse cx="{cx_:.0f}" cy="{cy_:.0f}" rx="13" ry="6" fill="{r.choice(("#f0c040", "#ffd860", "#e0a828"))}" stroke="#5a3a08" stroke-width="2"/>'
    for j in range(3):
        ph = (t * 0.7 + j / 3) % 1.0
        gx_, gy_ = -80 + 70 * j, -470
        rr = 16 * math.sin(math.pi * ph)
        o += f'<path d="M {gx_ - rr} {gy_} L {gx_ + rr} {gy_} M {gx_} {gy_ - rr} L {gx_} {gy_ + rr}" stroke="#fff6c8" stroke-width="4" stroke-linecap="round"/>'
    return o + "</g>"


# ================================================================ S1 hook (0-5.4): first light; the div on his knees; Hasan on the stone
def s1():
    dur = AU.S["s2"]
    LA = L(0.0, "p4s1a")
    tw = AU.WINDUP_H

    def mid(t):
        o = scene_ground(t, club=True)
        o += div_kneel(t, LA, 11, gx=-0.5, gy=-1.2, armL=("ik", 330, 60 - 20 * math.sin(t * 6), "down"), armR=("ik", -330, 60 - 20 * math.sin(t * 6), "down"))
        back = ramp(t, tw, tw + 0.4)
        g, _ = raised_glass(t, HST[0], HST[1], HST[2], seed=12, gx=0.8, gy=0.4, furrow=0.8, brow=-0.2,
                            arm=(lerp(170, 300, back), lerp(-430, -300, back)))
        return o + g
    return [Shot(dur, roots("dawn"), mid, cam=cam_push(1.0, 1.05, 470, 800, dur), bg_par=1.0, light=DAWN_T, grade="warm", bloom=0.7, fade_in=0.3,
                 fade_out=0.45)]


# ================================================================ S2 title (5.4-10.0): the castle at night
def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    tx, ty = hbg.CASTLE_TOWER_WIN

    def mid(t):
        return bats(t, tx, ty - 60, n=4, s=0.9, seed=4)
    return [Shot(dur, castle_bg("night"), mid, cam=cam_push(1.0, 1.1, tx, ty + 300, dur), light=CASTLE_L, grade="night", bloom=0.8, fade_in=0.3,
                 fade_out=0.4)]


# ================================================================ S3 the chase (10.0-34.0)
def s3():
    shots = []
    # A: Hasan close with the glass, the div's eyes over him: "This? Oh, nothing… just a mosquito trap!" — he bolts out to the left
    d = AU.ROUND - AU.NOTHING
    LA = L(AU.NOTHING, "p4s3a")
    tb = AU.BOLT - AU.NOTHING
    camA = cam_push(1.0, 1.04, 540, 820, d)

    def midA(t):
        o = div_shadow(t, 860, 2060, 1.0, rise=1.0, eyes=1.0, lean=0.4 + 0.3 * ramp(t, tb - 0.4, tb))
        run = ramp(t, tb, tb + 0.45)
        o += hasan_glass(t, LA, 21, x=GH[0] - 900 * run * run, smile=0.6, brow=0.8, furrow=-0.4, gx=0.6 - 1.4 * ramp(t, tb - 0.5, tb - 0.2), gy=-0.2,
                         tremble=0.3 * (1 - run))
        return o

    def glowA(t):
        run = ramp(t, tb, tb + 0.45)
        return cam_xy(camA, t, GL[0] - 900 * run * run, GL[1] - 90)
    shots.append(Shot(d, roots("night", blur=8), midA, cam=camA, light=glass_light(GL[0], GL[1] - 80, 1.0), grade="night", bloom=0.7,
                      fx=[GlowK(glowA, lambda t: 1.0, r=300, a=0.5)]))

    # B: the wide: the div roars: "GIVE ME MY GLASS!" and swings his club at Hasan by the trunk — Hasan jumps aside, the club smashes into the
    #    trunk, leaves rain down; Hasan runs off to the right, the div after him
    d = AU.QUICK - AU.ROUND
    LB = L(AU.ROUND, "p4s3b")
    th = AU.SMASH_TRUNK - AU.ROUND
    camB = shake(cam_push(1.0, 1.04, 540, 900, d), (th,), amp=14)
    DX, DF, DSs = 390, 1100, 0.5

    def midB(t):
        o = ""
        up = ramp(t, 0.6, 1.3)
        hit = ramp(t, th - 0.15, th)
        rec = ramp(t, th + 0.6, th + 1.0)
        walk = ramp(t, th + 1.4, d)
        x = lerp(DX, DX + 500, walk)
        # the club raised high at his side (the fist out past the mane, the club leaning away), so it never covers his face as he roars
        armL = arm_between(DIV, arm_between(DIV, ("ik", 330, 250, "auto"), ("ik", 430, -330, "down"), up, 1), ("ik", 520, 120, "down"), hit, 1)
        q = dict(legs="walk" if walk > 0.01 else "stand", phase=t * 3.4, turn=0.4, gx=0.8, gy=0.2, brow=-0.4, furrow=1.2, armL=armL,
                 propL=("club", lerp(lerp(5, 12, up), 85, hit)), armR=(30, 40), nod=6 * hit)
        o += at_feet(DIV, tpm(LB, t, 22, 0.6 * pulse(t, 0.25, 1.6, 0.2), None, **q), t, x, DF, DSs)
        jump = ramp(t, th - 0.45, th - 0.15)
        run = ramp(t, th + 0.5, th + 1.6)
        hx = lerp(lerp(760, 930, jump), 1250, run)
        hy = 1040 - 90 * math.sin(math.pi * jump)
        hq = P(legs="walk" if (0 < jump < 1 or run > 0) else "stand", phase=t * 9, turn=-0.3 + 0.7 * run, gx=-0.8 + 1.6 * run, gy=-0.3, brow=1.0,
               furrow=-0.6, mouth_o=0.4, armL="relaxed", armR="chest", wind=0.4, blink=blink_at(t, 23))
        o += at_feet(HASAN, hq, t, hx, hy, 0.36)
        if t > th:                                                           # splinters from the trunk
            o += "".join(f'<path d="M {700 + 6 * j:.0f} {700 + 4 * j:.0f} l {30 + 12 * j:.0f} {-20 + 9 * j:.0f}" stroke="#a89a88" stroke-width="5" '
                         f'opacity="{max(0.0, 1 - (t - th) * 2):.2f}"/>' for j in range(5))
        return o
    shots.append(Shot(d, roots("night"), midB, cam=camB, bg_par=1.0, light=NIGHT_T, grade="night", bloom=0.6,
                      fx=[Leaves((th,), n=40, seed=31)]))

    # C: Hasan runs round and round the div, who turns after him until he is dizzy and sits down hard (narration: "…small and quick.")
    d = AU.STONE - AU.QUICK
    LC = L(AU.QUICK, "p4s3c")
    tsp, tbu = AU.SPIN - AU.QUICK, AU.BUMP - AU.QUICK
    camC = shake(cam_push(1.04, 1.08, 540, 900, d), (tbu,), amp=12)
    CX, CF, CS = 540, 1080, 0.5

    def midC(t):
        ang = 2 * math.pi * max(0.0, t - 0.4) / 1.5
        circling = t < tbu - 0.4
        stop = ramp(t, tbu - 0.4, tbu - 0.12)                                # from his last step round the div to his place beside the tree
        if not circling:
            ang = 2 * math.pi * max(0.0, tbu - 0.4 - 0.4) / 1.5
        hx = CX + 300 * math.cos(ang); hy = CF + 30 + 46 * math.sin(ang)
        front = math.sin(ang) > 0
        sat = t >= tbu
        wob = ramp(t, tsp, tbu) * math.sin(t * 7) * 10
        if sat:
            dq = P(legs="sit", turn=0.0, gx=0.6 * math.sin(t * 5), gy=-0.6, brow=0.8, furrow=-0.5, mouth_o=0.3, armL=("ik", 170, 470), armR=("ik", -170, 470),
                   tilt=6 * math.sin(t * 3), blink=0.3)
            div_svg = at_neck(DIV, dq, t, CX, seat_neck(DIV, CF, CS), CS)
            div_svg += dizzy(CX, seat_neck(DIV, CF, CS) - 330 * DIV["hs"] * CS, t, 1.0)
        else:
            look = math.cos(ang) * (1 - stop)
            dq = P(turn=0.6 * look, gx=0.9 * look, gy=0.4, brow=0.2 + 0.6 * ramp(t, tsp, tbu), furrow=0.8 - 1.0 * ramp(t, tsp, tbu), tilt=wob,
                   armL=(30, 40), armR=("ik", -300, 120), propR=("club", -10), blink=blink_at(t, 24))
            fall = max(0.0, (t - (tbu - 0.22)) / 0.22) ** 2                   # his legs give way: down he goes
            dx = CX + 14 * math.sin(t * 2) * (1 - fall)
            div_svg = at_feet(DIV, dq, t, dx, CF, CS) if fall <= 0 else rising(DIV, dict(dq, propR=None), t, dx, CF, CS, 1 - fall)
        if t > tbu - 0.22:                                                    # the club flies out of his hand and lies on the ground
            v = ramp(t, tbu - 0.22, tbu + 0.12)
            div_svg = (f'<g transform="translate({lerp(CX - 175, CX - 250, v):.1f},{lerp(CF - 540, CF + 16, v * v):.1f}) scale({CS})">'
                       f'{prop(Ctx(lw_for(CS)), "club", 0, 0, lerp(-10, -97, v), t, DIV)}</g>') + div_svg
        if circling:
            hq = P(legs="walk", phase=t * 10, turn=0.6 * (-1 if math.sin(ang) > 0 else 1), gx=0.8, gy=-0.4, smile=0.7, brow=0.5, armL="relaxed",
                   armR="chest", wind=0.4)
            h_svg = at_feet(HASAN, hq, t, hx, hy, 0.36 * (1 + 0.06 * math.sin(ang)))
        else:
            hq = P(legs="walk" if stop < 1 else "stand", phase=t * 10, turn=-0.3, gx=-0.7, gy=0.0, smile=0.8 * ramp(t, tbu, tbu + 0.4), brow=0.6, armL="hip",
                   armR="chest", wind=0.3, blink=blink_at(t, 25), nod=4 * math.sin(t * 12) * ramp(t, tbu, tbu + 0.4))
            h_svg = at_feet(HASAN, hq, t, lerp(hx, 860, stop), lerp(hy, CF + 20, stop), 0.36)
        return (h_svg + div_svg) if (circling and not front) else (div_svg + h_svg)
    shots.append(Shot(d, roots("night"), midC, cam=camC, bg_par=1.0, light=NIGHT_T, grade="night", bloom=0.6))

    # D: Hasan hops up onto the big stone and holds the glass up high: "Stop! One more step… and I'll break it!" — the div, coming at him,
    #    freezes with one foot up
    d = AU.S["s4"] - AU.STONE
    LD = L(AU.STONE, "p4s3d")
    h0, h1 = AU.HOP[0] - AU.STONE, AU.HOP[1] - AU.STONE

    def midD(t):
        o = scene_ground(t)
        walk = ramp(t, 0.0, 1.6)
        freeze = ramp(t, 1.6, 1.8)
        dq = dict(legs="walk" if walk < 1 else "stand", phase=t * 3.4, turn=-0.4, gx=-0.8, gy=-0.4 * freeze, brow=-0.3 + 1.2 * freeze, furrow=1.0 - 1.4 * freeze,
                  mouth_o=0.3 * freeze, armL=(30, 40), armR=("ik", -300, 120), propR=("club", -10))
        o += at_feet(DIV, tp((), t, 26, **dq), t, lerp(960, DK[0], walk), DK[1], DK[2])
        hop = ramp(t, h0, h1)
        if hop < 1:
            hx = lerp(420, HST[0], hop); hf = lerp(1010, HST[1], hop) - 70 * math.sin(math.pi * hop)
            hq = P(legs="walk", phase=t * 9, turn=-0.3, gx=-0.6, gy=-0.4, brow=0.6, armL="relaxed", armR="chest", wind=0.3)
            o += at_feet(HASAN, hq, t, hx, hf, HST[2])
        else:
            up = ramp(t, h1, h1 + 0.4)
            g, _ = raised_glass(t, HST[0], HST[1], HST[2], up=up, lines=LD, seed=27, gx=0.8, gy=0.3, furrow=0.6, brow=0.2, openR=True,
                                armR=arm_mix(HASAN, "relaxed", ("ik", -300, 60, "down"), up, -1))
            o += g
        return o
    shots.append(Shot(d, roots("dawn"), midD, cam=cam_push(1.0, 1.05, 470, 800, d), bg_par=1.0, light=DAWN_T, grade="warm", bloom=0.6, fade_in=0.3))
    return shots


# ================================================================ S4 the begging, the glass, the smoke (34.0-60.6)
def s4():
    shots = []
    # A: the club drops; the div falls to his knees, hands clasped: "No! Please! I'll give you gold… all my gold!"
    d = AU.H_SCOLD - AU.KNEEL
    LA = L(AU.KNEEL, "p4s4a")
    tdc, tkn = AU.DROP_CLUB - AU.KNEEL, AU.KNEES - AU.KNEEL
    camA = shake(cam_push(1.0, 1.04, 470, 800, d), (tkn + 0.2,), amp=8)

    def midA(t):
        o = scene_ground(t, club=t > tdc + 0.3)
        drop = ramp(t, tkn, tkn + 0.25)
        clasp = 170 - 30 * math.sin(t * 6)
        if drop < 0.5:
            o += div_kneel(t, LA, 31, drop=drop, gy=-0.6, brow=0.6, furrow=0.2, armL=(30, 40), armR=arm_mix(DIV, ("ik", -300, 120), (20, 30), ramp(t, tdc, tdc + 0.25), -1),
                           propR=("club", -10) if t < tdc else None)
            if tdc <= t < tdc + 0.3:                                         # the club falling
                k = (t - tdc) / 0.3
                o += f'<g transform="rotate({-80 * k:.0f},{DK[0] - 160:.0f},{DK[1] - 300 + 280 * k:.0f})">' + _club_lying(DK[0] - 160, DK[1] - 300 + 280 * k, 0.5) + '</g>'
        else:
            o += div_kneel(t, LA, 31, drop=drop, gy=-1.0, armL=("ik", 330, 60 + (clasp - 170) * 0.6, "down"), armR=("ik", -330, 60 + (clasp - 170) * 0.6, "down"))
        g, _ = raised_glass(t, HST[0], HST[1], HST[2], up=1.0, seed=32, gx=0.8, gy=0.4, furrow=0.8, brow=-0.2)
        return o + g
    shots.append(Shot(d, roots("dawn"), midA, cam=camA, bg_par=1.0, light=DAWN_T, grade="warm", bloom=0.6))

    # B: Hasan close on the stone, the glass held high, angry: "You stole the king's daughter… and you wanted to squash me!"
    d = AU.TEARS - AU.H_SCOLD
    LB = L(AU.H_SCOLD, "p4s4b")
    xB, ynB, sB = 470, 1050, 1.08

    def midB(t):
        bx, by = 190, -560
        hx, hy = hand_xy(HASAN, xB, ynB, sB, bx, by)
        o = life_glass(hx + 4, hy + 90, 1.0, t, 1.0, seed=33)
        q = hasan_pose(LB, t, 34, turn=0.25, gx=0.9, gy=0.5, brow=-0.4, furrow=1.2, smile=0.0, armL=("ik", bx, by), armR="hip", wind=0.3)
        return o + at_neck(HASAN, q, t, xB, ynB, sB)
    shots.append(Shot(d, roots("dawn", blur=8), midB, cam=cam_push(1.0, 1.05, 540, 800, d), light=DAWN_CLOSE, grade="warm", bloom=0.6,
                      fx=[GlowK(lambda t: (hand_xy(HASAN, xB, ynB, sB, 190, -560)[0], hand_xy(HASAN, xB, ynB, sB, 190, -560)[1] + 40), lambda t: 0.8, r=260,
                                a=0.4)]))

    # C: the div close, on his knees, big tears: "I'm sorry! I'll be good!"
    d = AU.BYE - AU.TEARS
    LC = L(AU.TEARS, "p4s4c")
    xC, gC, sC = 540, 1500, 0.9

    def midC(t):
        o = div_kneel(t, LC, 35, x=xC, ground=gC, s=sC, gy=-0.9, gx=-0.2, brow=1.4, furrow=-1.0, sad=1.0,
                      armL=("ik", 330, 60 - 16 * math.sin(t * 7), "down"), armR=("ik", -330, 60 - 16 * math.sin(t * 7), "down"), wind=0.0)
        yn = gC - 760 * sC
        for sd in (-1, 1):                                                   # big comic tears
            for k in range(2):
                u = (t * 1.2 + k * 0.5 + (0.25 if sd > 0 else 0)) % 1.0
                ex = xC + sd * 52 * DIV["hs"] * sC; ey = yn - 160 * DIV["hs"] * sC + 220 * u
                o += (f'<path d="M {ex:.0f} {ey:.0f} c {sd * 12} 14, {sd * 12} 30, 0 34 c {-sd * 14} -4, {-sd * 14} -20, 0 -34 Z" fill="#bfe6ff" stroke="{OUT}" '
                      f'stroke-width="2.5" opacity="{1 - u:.2f}"/>')
        return o
    shots.append(Shot(d, roots("dawn", blur=8), midC, cam=cam_push(1.0, 1.04, 540, 820, d), light=DAWN_CLOSE, grade="warm", bloom=0.5))

    # D: Hasan close: "Too late, brother. Goodbye!" — the glass goes up… and he throws it down hard
    d = AU.CRASH_SHOT - AU.BYE
    LD = L(AU.BYE, "p4s4d")
    tt = AU.THROW - AU.BYE
    xD, ynD, sD = 470, 1050, 1.08

    def midD(t):
        wind_up = ramp(t, tt - 0.6, tt - 0.1)
        throw = ramp(t, tt - 0.1, tt + 0.12)
        bx = lerp(lerp(190, 120, wind_up), 330, throw); by = lerp(lerp(-560, -620, wind_up), 160, throw)
        hx, hy = hand_xy(HASAN, xD, ynD, sD, bx, by)
        o = ""
        if t < tt:
            o += life_glass(hx + 4, hy + 90, 1.0, t, 1.0, seed=36)
        else:
            u = t - tt
            o += life_glass(hx + 60 + 300 * u, hy + 90 + 2600 * u * u + 600 * u, 1.0, t, 1.0, tilt=200 * u, seed=36)
        q = hasan_pose(LD, t, 37, turn=0.25, gx=0.9 - 0.4 * throw, gy=0.4 + 0.8 * throw, brow=-0.2 + 0.2 * throw, furrow=1.0, smile=0.0,
                       armL=arm_between(HASAN, arm_between(HASAN, ("ik", 190, -560), ("ik", 120, -620), wind_up, 1), ("ik", 330, 160, "auto"), throw, 1),
                       armR="hip", wind=0.3, nod=10 * throw)
        return o + at_neck(HASAN, q, t, xD, ynD, sD)
    shots.append(Shot(d, roots("dawn", blur=8), midD, cam=cam_push(1.0, 1.05, 540, 800, d), light=DAWN_CLOSE, grade="warm", bloom=0.6))

    # E: insert: the glass falls onto the stone and smashes: a burst of light and glass, the life escaping upwards
    d = AU.SMOKE - AU.CRASH_SHOT
    tc = AU.CRASH - AU.CRASH_SHOT
    def stone_bg():
        im = roots("dawn", blur=10).copy()
        im.alpha_composite(svg_render(f'<ellipse cx="540" cy="1180" rx="600" ry="110" fill="#000" opacity="0.45"/>'
                                      + bgs.boulder(540, 1000, 400, seed=41, col="#6e6a74", dark="#3e3a46", lit="#b0a6b4")))
        return im
    big = hk("stone_close_bg", stone_bg)
    camE = shake(cam_push(1.0, 1.03, 540, 800, d), (tc,), amp=18)

    def midE(t):
        if t < tc:
            u = t / tc
            return life_glass(560, lerp(-100, 690, u * u), 1.3, t, 1.0, tilt=300 * u, seed=38)
        return shatter(t, tc, 560, 690, 1.2, seed=39)

    def flash(im, t):
        k = max(0.0, 1 - abs(t - tc - 0.03) / 0.18)
        if k > 0:
            im.alpha_composite(Image.new("RGBA", (W, H), (235, 248, 255, int(220 * k))))
    shots.append(Shot(d, big, midE, cam=camE, light=DAWN_CLOSE, grade="warm", bloom=0.9, fx=[flash]))

    # F: the wide: the div turns grey… then breaks up into black smoke that the wind blows away; Hasan lowers his arm (narration)
    d = AU.S["s5"] - AU.SMOKE
    g0, g1 = AU.GREY[0] - AU.SMOKE, AU.GREY[1] - AU.SMOKE
    p0, p1 = AU.PUFF[0] - AU.SMOKE, AU.PUFF[1] - AU.SMOKE
    camF = cam_push(1.0, 1.05, 470, 800, d)
    yn_k = DK[1] - 760 * DIV["bs"] * DK[2]

    def midF(t):
        o = scene_ground(t, club=True)
        k = ramp(t, g0, g1)
        fade = ramp(t, p0 + 0.4, p0 + 2.6)
        if fade < 1:
            o += grey_filter("dgrey", k)
            o += div_kneel(t, (), 41, gy=-1.0, brow=1.4 * (1 - k) + 0.2, furrow=-0.8, mouth_o=0.5 * k, armL=("ik", 330, 60 + (170 - 170) * 0.6, "down"), armR=("ik", -330, 60 + (170 - 170) * 0.6, "down"),
                           filt="dgrey", opacity=1 - fade)
        low = ramp(t, 1.0, 2.2)
        g, _ = raised_glass(t, HST[0], HST[1], HST[2], up=0.0, glass=False, seed=42, gx=0.8, gy=0.4 - 0.2 * low, brow=0.6, furrow=-0.2,
                            armL="relaxed", armR="relaxed", mouth_o=0.2)
        return o + g
    shots.append(Shot(d, roots("dawn"), midF, cam=camF, bg_par=1.0, light=DAWN_T, grade="warm", bloom=0.6, fade_out=0.5,
                      fx=[Smoke((DK[0] - 160, yn_k - 330, DK[0] + 160, DK[1]), p0, p0 + 2.6, n=80, seed=43)]))
    return shots


# ================================================================ S5 dawn; home with the gold (60.6-81.6)
def s5():
    shots = []
    # A: dawn under the tree: Chehel Gis runs in to Hasan: "Hasan! You did it!" "No… WE did it!"
    d = AU.LANE - AU.DAWN
    LAc = L(AU.DAWN, "p4s5a"); LAh = L(AU.DAWN, "p4s5b")

    def midA(t):
        o = scene_ground(t, club=True)
        run = ramp(t, 0.0, 1.5)
        rc = pulse(t, 1.2, 3.0, 0.3)            # her open hand out to him, then his to her ("relaxed" (10, 18) -> "reach" (62, 8))
        cq = cg_pose(LAc, t, 51, legs="walk" if run < 1 else "stand", phase=t * 8, turn=0.3, gx=0.7, gy=0.0, smile=0.8, brow=0.5,
                     armL=(lerp(10, 62, rc), lerp(18, 8, rc)), armR="relaxed", openL=rc > 0.5, wind=0.5)
        o += at_feet(CHEHEL_GIS, cq, t, lerp(-120, 300, run), 1022, 0.36)
        rh = ramp(t, 3.3, 3.7)
        hq = hasan_pose(LAh, t, 52, turn=-0.3, gx=-0.7, gy=0.0, smile=0.7, brow=0.5, armL="relaxed", armR=(lerp(10, 62, rh), lerp(18, 8, rh)),
                        openR=rh > 0.5)
        o += at_feet(HASAN, hq, t, 560, 1030, 0.36)
        return o
    shots.append(Shot(d, roots("dawn"), midA, cam=cam_push(1.04, 1.1, 430, 820, d), bg_par=1.0, light=DAWN_T, grade="warm", bloom=0.7, fade_in=0.5,
                      sun=(980, 900, 800, (0.14, 0.08, 0.05)), fx=[Motes(40, 53, (255, 236, 210), (0, 400, W, 1200), (-6, -4), amax=90)]))

    # B: the village lane in the morning: Hasan leads a donkey loaded with gold, Chehel Gis beside them (narration); the donkey brays
    d = AU.DOOR - AU.LANE
    tbr = AU.BRAY - AU.LANE

    def midB(t):
        u = lerp(0.62, 0.2, t / d)
        bray_ = pulse(t, tbr, tbr + 1.4, 0.15)
        x, y, s = hbg.lane_at(u + 0.05)
        o = gold_donkey(t, x + 40 * s / 0.2, y, s * 1.7, walk=True, phase=t * 4.0, flip=True)
        x, y, s = hbg.lane_at(u)
        hq = P(legs="walk", phase=t * 5, turn=-0.3, gx=-0.4 + 0.9 * bray_, gy=0.0, smile=0.6, brow=0.5, armL=("ik", 200, 300), armR="relaxed", wind=0.3,
               blink=blink_at(t, 54))
        o += at_feet(HASAN, hq, t, x - 70 * s / 0.2, y, s)
        x2, y2, s2 = hbg.lane_at(u + 0.02)
        cq = P(legs="walk", phase=t * 5 + 1, turn=-0.3, gx=-0.4, gy=0.0, smile=0.6, brow=0.4, armL="relaxed", armR="relaxed", wind=0.3, blink=blink_at(t, 55))
        o += at_feet(CHEHEL_GIS, cq, t, x2 + 150 * s2 / 0.2, y2 + 6, s2)
        return o
    shots.append(Shot(d, village(False), midB, cam=cam_push(1.0, 1.05, 450, 1200, d), light=MORNING_V, grade="warm", bloom=0.6,
                      fx=[Motes(30, 56, (255, 244, 220), (0, 500, W, 1400), (-6, 4), amax=80)]))

    # C: at Hasan's door: it swings open, Mother: "Hasan?! Is that you?" — Hasan, arms wide towards the donkey: "Mother, look! I didn't come back
    #    with empty hands!"
    d = AU.M_CLOSE - AU.DOOR
    LCm = L(AU.DOOR, "p4s5d"); LCh = L(AU.DOOR, "p4s5e")
    tdo = AU.DOOR_OPEN - AU.DOOR
    x0, y0, x1, y1 = hbg.V_DOOR
    camC = cam_push(1.28, 1.32, 330, LIFT, d)

    def midC(t):
        k = ramp(t, tdo, tdo + 0.8)
        o = ""
        mq = tp(LCm, t, 57, turn=0.3, gx=0.7, gy=0.0, brow=0.4 + 0.6 * ramp(t, 0.8, 1.2), furrow=-0.3, sad=0.2, armL=arm_mix(MOTHER, "chest", ("ik", 120, 120), ramp(t, 0.9, 1.3), 1),
                armR="relaxed", wind=0.2)
        if k > 0.1:
            o += at_feet(MOTHER, mq, t, (x0 + x1) / 2 + 6, y1, 0.31)
        o += hbg.door_svg(x0, y0, x1, y1, k)
        o += gold_donkey(t, 900, 1420, 0.56, walk=False, flip=True)
        # Chehel Gis a step behind him on the door side, shy; Hasan turns to Mother and sweeps one open hand out to the donkey and the gold
        cq = P(turn=-0.3, gx=-0.6, gy=0.0, smile=0.6, brow=0.4, armL="chest", armR="relaxed", wind=0.2, blink=blink_at(t, 59))
        o += at_feet(CHEHEL_GIS, cq, t, 425, 1440, 0.34)
        wide = ramp(t, 2.6, 3.0)
        # (30.4, 118) is ("ik", ±40, 330): hands clasped at the belly; then out to "reach" (62, 8) and "hip" (35, 100)
        hq = hasan_pose(LCh, t, 58, turn=-0.35, gx=-0.8, gy=0.0, smile=0.8, brow=0.6, armL=(lerp(30.4, 62, wide), lerp(118, 8, wide)),
                        armR=(lerp(30.4, 35, wide), lerp(118, 100, wide)), openL=wide > 0.5, wind=0.2)
        o += at_feet(HASAN, hq, t, 590, 1470, 0.36)
        return o
    shots.append(Shot(d, village(True), midC, cam=camC, bg_par=1.0, light=MORNING_V, grade="warm", bloom=0.6))

    # D: Mother close, hands on her cheeks, eyes wide: "Gold?! And… a princess?!"
    d = AU.S["s6"] - AU.M_CLOSE
    LD = L(AU.M_CLOSE, "p4s5f")
    xD, ynD, sD = 540, 1060, 1.1

    def midD(t):
        cheeks = ramp(t, 0.1, 0.4)
        to = lambda sd: arm_between(MOTHER, "relaxed", neck_ik(MOTHER, xD, ynD, sD, xD + sd * 112, ynD - 100, down="auto"), cheeks, sd)
        q = tpm(LD, t, 60, 0.3, 0.8, turn=0.2, gx=0.6 * math.sin(t * 3), gy=0.0, brow=1.4, furrow=-0.9, sad=0.0, nod=-4,
                armL=to(1), armR=to(-1), openL=True, openR=True, wind=0.2)
        q["blink"] = 0.0
        return at_neck(MOTHER, q, t, xD, ynD, sD)
    shots.append(Shot(d, village(True, blur=8), midD, cam=cam_push(1.0, 1.05, 540, 820, d), light=MORNING_V, grade="warm", bloom=0.5, fade_out=0.4))
    return shots


# ================================================================ S6 the king, the wedding, the warm oven (81.6-123.4)
KING_AT = (540, 793, 0.36)           # the king on his throne in zbg.palace_hall (neck x, y, scale)


def king_seated(t, lines=(), seed=0, xyz=None, **kw):
    base = dict(legs="sit", turn=0.0, gx=0.0, gy=0.3, brow=0.2, furrow=0.2, smile=0.5, armL="relaxed", armR="relaxed", cloak_len=0.6, wind=0.0)
    base.update(kw)
    x, y, s = xyz or KING_AT
    return at_neck(KING, tp(list(lines), t, seed, **base), t, x, y, s)


def hall(blur=0):
    return hk("zh_palace_hall", zbg.palace_hall, blur)


def hall_close(blur=0):
    return hk("zh_palace_hall_close", zbg.palace_hall_close, blur)


def wedding_bg():
    return hk("ly_wedding", lbg.wedding)


def s6():
    shots = []
    # A: the king's hall: Chehel Gis runs to the throne, the king opens his arms: "My daughter! You're home!" Hasan waits at the left, bowing
    d = AU.K_CLOSE - AU.HALL
    LA = L(AU.HALL, "p4s6a")

    def midA(t):
        open_ = ramp(t, 0.3, 0.9)
        # the king's hands from his lap ((30.4, 118) = ("ik", ±40, 330)) out to open, welcoming arms (52, 22)
        o = king_seated(t, LA, 61, smile=0.9, brow=0.8, armL=(lerp(30.4, 52, open_), lerp(118, 22, open_)), armR=(lerp(30.4, 52, open_), lerp(118, 22, open_)),
                        openL=open_ > 0.5, openR=open_ > 0.5, gx=0.5, gy=0.6)
        run = ramp(t, 0.0, 1.6)
        arms = ramp(t, 1.2, 1.7)                # she runs in and opens her arms to her father ("relaxed" (10, 18) -> (48, 30))
        cq = P(legs="walk" if run < 1 else "stand", phase=t * 8, turn=-0.3, gx=-0.4, gy=-0.6, smile=0.8, brow=0.6, armL=(lerp(10, 48, arms), lerp(18, 30, arms)),
               armR=(lerp(10, 48, arms), lerp(18, 30, arms)), openL=arms > 0.5, openR=arms > 0.5, wind=0.5, blink=blink_at(t, 62))
        o += at_feet(CHEHEL_GIS, cq, t, lerp(1180, 720, run), 1350, 0.35)
        hq = P(turn=0.3, gx=0.6, gy=-0.2, smile=0.5, brow=0.5, armL="chest", armR="relaxed", nod=8, wind=0.2, blink=blink_at(t, 63))
        o += at_feet(HASAN, hq, t, 300, 1420, 0.37)
        return o
    shots.append(Shot(d, hall(), midA, cam=cam_push(1.0, 1.05, 540, 900, d), light=HALL_L, grade="warm", bloom=0.6, fade_in=0.4,
                      fx=[Motes(40, 64, (255, 246, 220), (200, 300, 900, 1300), (6, 10), amax=90)]))

    # B: the king close, to Hasan (off at the left): "Brave young man… ask me for anything!"
    d = AU.ASK - AU.K_CLOSE
    LB = L(AU.K_CLOSE, "p4s6b")

    def midB(t):
        point = pulse(t, 0.4, 2.8, 0.3)
        return king_seated(t, LB, 65, xyz=(520, 1040, 1.15), turn=-0.3, gx=-0.8, gy=0.2, smile=0.8, brow=0.6, armR=arm_mix(KING, "relaxed", "point", point, -1),
                           openR=point > 0.5, armL="relaxed")
    shots.append(Shot(d, hall_close(), midB, cam=cam_push(1.0, 1.04, 540, 820, d), light=HALL_L, grade="warm", bloom=0.5))

    # C: Hasan close, rubbing his bald head shyly — it gleams: "Your Majesty… may I marry Chehel Gis?"
    d = AU.NOD - AU.ASK
    LC = L(AU.ASK, "p4s6c")
    xC, ynC, sC = 520, 1040, 1.15

    def midC(t):
        rub = pulse(t, 0.2, 2.6, 0.35)
        top = head_top(HASAN, ynC, sC)
        armL = arm_mix(HASAN, "relaxed", neck_ik(HASAN, xC, ynC, sC, xC + 98 + 8 * math.sin(t * 14), top + 46, down=True), rub, 1)
        q = hasan_pose(LC, t, 66, turn=0.15, gx=0.6, gy=0.5 - 0.6 * ramp(t, 1.6, 2.0), brow=0.7, furrow=-0.4, smile=0.5, armL=armL, armR="chest",
                       shine=max(0.0, 1 - abs(t - 0.5) / 0.35), nod=4)
        return at_neck(HASAN, q, t, xC, ynC, sC)
    shots.append(Shot(d, hall(blur=8), midC, cam=cam_push(1.0, 1.04, 540, 820, d), light=HALL_L, grade="warm", bloom=0.5))

    # D1: Chehel Gis close: a shy smile and a nod
    d = AU.K_LAUGH - AU.NOD

    def midD1(t):
        q = P(turn=-0.2, gx=-0.5, gy=0.4, smile=0.9, brow=0.5, nod=12 * math.sin(min(1.0, t / 0.9) * math.pi * 2) * 0.6, armL="chest", armR="relaxed",
              wind=0.2, blink=0.25)
        return at_neck(CHEHEL_GIS, q, t, 560, 1050, 1.15)
    shots.append(Shot(d, hall(blur=8), midD1, cam=cam_push(1.0, 1.03, 560, 820, d), light=HALL_L, grade="warm", bloom=0.5))

    # D2: the king close, laughing, arms wide: "Ha ha! If she says yes… then YES!"
    d = AU.WEDDING - AU.K_LAUGH
    LD = L(AU.K_LAUGH, "p4s6d")

    def midD2(t):
        wide = ramp(t, 1.6, 2.0)
        return king_seated(t, LD, 67, xyz=(520, 1040, 1.15), turn=0.0, gx=0.0, gy=0.2, smile=1.0, brow=0.9, furrow=-0.3, nod=6 * math.sin(t * 14) * pulse(t, 0.1, 1.2, 0.2),
                           armL=arm_mix(KING, "relaxed", "both_out", wide, 1), armR=arm_mix(KING, "relaxed", "both_out", wide, -1), openL=wide > 0.5, openR=wide > 0.5)
    shots.append(Shot(d, hall_close(), midD2, cam=cam_push(1.0, 1.05, 540, 820, d), light=HALL_L, grade="warm", bloom=0.5, fade_out=0.4))

    # E: the wedding under the lamps: the bride and groom on their cushions in the middle of the canopy, Mother and the king on the cushions
    #    beside them, clapping; the guests' heads in the dark in front (narration)
    d = AU.OVEN - AU.WEDDING
    cx, fy = lbg.WED_SEAT
    heads = hk("p4_wedding_heads", lambda: back_heads(4601, 8, 1820, 0.55, col="#120c10", blur=3))

    def claps_(t, k=0, period=0.48):
        b = max(0.0, math.cos(2 * math.pi * ((t + 0.07 * k) / period))) ** 6
        gap = 70 * (1 - b)
        return ("ik", 30 + gap, 160), ("ik", -30 - gap, 160)

    def midE(t):
        sq = P(legs="sit", turn=0.25, gx=0.45, gy=0.25, smile=0.6, brow=0.4, armL=("ik", 60, 330), armR=("ik", -60, 330), wind=0.1, blink=blink_at(t, 71),
               breathe=math.sin(t * 2))
        hq = P(legs="sit", turn=-0.25, gx=-0.45, gy=0.15, smile=0.7, brow=0.4, armL=("ik", 60, 330), armR=("ik", -60, 330), wind=0.1, blink=blink_at(t, 72),
               breathe=math.sin(t * 2 + 1), shine=max(0.0, 1 - abs(t - 4.0) / 0.3) * 0.7)
        o = at_neck(CHEHEL_GIS_BRIDE, sq, t, cx - 95, seat_neck(CHEHEL_GIS_BRIDE, fy, 0.34), 0.34) + at_neck(HASAN_GROOM, hq, t, cx + 105, seat_neck(HASAN_GROOM, fy, 0.35), 0.35)
        for k, (S_, x, f, s_, side) in enumerate(((MOTHER, 250, fy + 40, 0.33, 1), (KING, 835, fy + 40, 0.34, -1))):
            aL, aR = claps_(t, k)
            q = P(legs="sit", turn=0.3 * side, gx=0.6 * side, gy=0.1, smile=0.8, armL=aL, armR=aR, wind=0.2, blink=blink_at(t, 73 + k), breathe=math.sin(t * 2 + k),
                  cloak_len=0.6)
            o += at_neck(S_, q, t, x, seat_neck(S_, f, s_), s_)
        return o
    camE = cam_push(1.0, 1.3, 540, 1250, d)         # from the wide night over the guests' heads in to the four under the canopy

    def lamp(x, y):
        def f(t):
            k, cx_, cy_, px, py = camE(t)
            return (cx_ + (x - cx_) * k + px, cy_ + (y - cy_) * k + py)
        return f
    shots.append(Shot(d, wedding_bg(), midE, fg=heads, cam=camE, bg_par=1.0, light=WED_L, grade="fire", bloom=0.7, fade_in=0.5, fade_out=0.5,
                      fx=[Glow(lamp(x, 1110), 160, (255, 180, 100), 0.35) for x in (170, 1010)]
                      + [Motes(50, 74, (255, 220, 160), (0, 400, W, 1400), (4, -8), amax=110)]))

    # F: the hut by day: Hasan asleep by the warm oven under his quilt; Mother at the door with Chehel Gis: "Hasan! The sun is up!" — he pulls
    #    the quilt over his head: "Five more minutes, Mother…" — they laugh (narration) — the end card comes on it
    d = AU.TOTAL - AU.OVEN
    LFm = L(AU.OVEN, "p4s6f"); LFh = L(AU.OVEN, "p4s6g")
    tco = [t for lid, t in AU.LINES if lid == "p4s6g"][0] - AU.OVEN
    camF = cam_push(LIFTK[0], LIFTK[1], 540, LIFT, d)

    def midF(t):
        o = smoke(205, 930, t, 0.8, 0.35, seed=3, col="#e8dcd0", drift=20)
        cover = ramp(t, tco - 0.4, tco + 0.2)
        o += hasan_seated(t, HX, HFL, HS, LFh, seed=81, cover=cover, blink=1.0, tilt=-10 * (1 - cover), nod=6, smile=0.3)
        laugh = ramp(t, tco + 2.6, tco + 3.0)
        shake_ = 6 * math.sin(t * 20) * laugh
        mq = tp(LFm, t, 82, turn=-0.3, gx=-0.8, gy=0.2, brow=0.6, furrow=0.5 * (1 - laugh), smile=0.8 * laugh, armL="hip", armR=arm_mix(MOTHER, "hip", "chest", laugh, -1),
                nod=shake_ * 0.5, wind=0.1)
        o += at_feet(MOTHER, mq, t, 790, 1395, 0.44)
        cq = P(turn=-0.3, gx=-0.8, gy=0.2, smile=0.5 + 0.4 * laugh, brow=0.5, armL="chest", armR="relaxed", nod=shake_ * 0.5, wind=0.1, blink=blink_at(t, 83))
        o += at_feet(CHEHEL_GIS, cq, t, 935, 1405, 0.42)
        if cover > 0.5:
            o += zs(HX + 120, seat_neck(HASAN, HFL, HS) - 300, t, 0.9, 0.9)
        return o
    shots.append(Shot(d, hut("day"), midF, cam=camF, bg_par=1.0, light=OVEN, grade="warm", bloom=0.6, fade_in=0.5, fade_out=0.8,
                      fx=[oven_glow(camF), Motes(40, 84, (255, 236, 190), (420, 450, 900, 1300), (-10, 14), amax=90)]))
    return shots


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
