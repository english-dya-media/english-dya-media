"""Part 1 · The Teacher — 2D cartoon (the first part of Mah Pishani). Timing matches mahpishani/p01_audio.py
(scene starts s1 0, s2 7.0, s3 11.6, s4 33.4, s5 62.4, s6 83.6, s7 112.4; end card 144.4; total 149.4).
New here: the series' looks (cast GIRL, GIRL_MOON with the moon on her forehead (chars spec moon=True), MOTHER, FATHER, MOLLA_BAJI with her
gold bangles (spec bangles), STEPSISTER, classmates), the weaver's courtyard with his loom and the storeroom door (mbg.yard), the maktab
(mbg.maktab, book stands `mbg.rahle`), the storeroom with the big vinegar jar and its lid (mbg.storeroom, jar_lid_svg), the well at night
(mbg.well + well_front), the yellow cow (mp_cow.ycow, cow_face). Scene helpers: `sweets_bowl`, `honey_jar`, `beater` (the weaver's comb),
`pigeons`, `glint` (a sparkle in an eye), `eye_xy`/`forehead_xy` (where a face's eyes and forehead are on the screen), `door_leaf`,
`flash`, `half_shadow`, `zoomed` (a background cropped about a point and blurred, for close-ups)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Embers, svg_render
from chars import pose, Ctx, FEET, OUT, fmt, arm_joints
from stage import at_neck, at_feet, Glow, lw_for, back_heads
import bgs, mbg
from cast import *
from mp_cow import ycow, cow_face
import p01_audio as AU


def P(**kw):
    return pose(**kw)


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    return [(i, [t for lid, t in AU.LINES if lid == i][0] - t0) for i in ids]


def cam_xy(cam, t, x, y):
    k, cx, cy, px, py = cam(t)
    return (x - cx) * k + cx + px, (y - cy) * k + cy + py


def neck_ik(S, x, yn, s, X, Y, down=False, flip=False):
    """an "ik" arm target for a screen point, for a person whose neck is at (x, yn) at scale s"""
    bx, by = (X - x) / (s * S["bs"]), (Y - yn) / (s * S["bs"])
    if flip:
        bx = -bx
    return ("ik", bx, by, down if down == "auto" else "down") if down else ("ik", bx, by)


def feet_neck(S, feet, s):
    return feet - FEET * S["bs"] * s


def seat_neck(S, floor, s):
    return floor - 575 * S["bs"] * s


def hdrop(S):
    return 34 if S["kind"] == "boy" else (14 if S["kind"] == "woman" else 0)


def head_xy(S, x, yn, s, hx, hy, q=None):
    """a point in head coordinates (eyes at (±40, -178), forehead (0, -240)) on the screen"""
    q = q or {}
    return x + s * S["hs"] * (hx + 12 * q.get("turn", 0.15)), yn + s * (S["hs"] * hy + hdrop(S) + q.get("nod", 0.0))


def eye_xy(S, x, yn, s, q=None):
    return [head_xy(S, x, yn, s, sd * 40, -178, q) for sd in (-1, 1)]


def mp(name, fn, blur=0):
    if blur:
        return bgs.cached(f"mp_{name}_b{blur}", lambda: bgs.cached(f"mp_{name}", fn).filter(ImageFilter.GaussianBlur(blur)))
    return bgs.cached(f"mp_{name}", fn)


def zoomed(name, fn, cx, cy, k, blur=6):
    """a background cropped about (cx, cy) by k (to fill the frame) and blurred: the soft back of a close-up"""
    def make():
        im = mp(name, fn)
        w, h = W / k, H / k
        x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, cy - h / 2), H - h)
        return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    return bgs.cached(f"mp_{name}_z{int(cx)}_{int(cy)}_{k:.2f}_b{blur}", make)


def yard(pal="morning", blur=0, **kw):
    tag = "_".join(f"{k}{int(v) if isinstance(v, bool) else v}" for k, v in sorted(kw.items()))
    return mp(f"yard_{pal}{'_' + tag if tag else ''}", lambda: mbg.yard(pal, **kw), blur)


def maktab(pal="morning", blur=0):
    return mp(f"maktab_{pal}", lambda: mbg.maktab(pal), blur)


def store(pal="lamp", lid=True, blur=0):
    return mp(f"store_{pal}_{int(lid)}", lambda: mbg.storeroom(pal, lid), blur)


# ---------------------------------------------------------------- lights
MORNING = dict(rim=(5, -3), rim_col=(1.0, 0.86, 0.62), rim_str=0.7, ramp=(0, W, 0.92, 1.05))
MORNING_CLOSE = dict(rim=(6, -2), rim_col=(1.0, 0.86, 0.62), rim_str=0.6, ramp=(0, W, 0.9, 1.06))
MAKTAB_L = dict(rim=(-5, -3), rim_col=(1.0, 0.92, 0.76), rim_str=0.6, ramp=(0, W, 1.06, 0.92))
AFTERNOON = dict(rim=(-6, -2), rim_col=(1.0, 0.74, 0.44), rim_str=0.75, ramp=(0, W, 1.08, 0.84))
PLOT_L = dict(rim=(-7, -2), rim_col=(1.0, 0.66, 0.36), rim_str=0.85, ramp=(0, W, 1.14, 0.42), shadow=(-0.04, -0.02, 0.06))
DUSK_L = dict(rim=(6, -2), rim_col=(1.0, 0.6, 0.36), rim_str=0.8, ramp=(0, W, 0.84, 1.06), ambient=(0.96, 0.86, 0.86))
NIGHT_L = dict(rim=(-5, -2), rim_col=(0.6, 0.75, 1.0), rim_str=0.7, ambient=(0.6, 0.68, 0.92))
DAY = dict(rim=(5, -3), rim_col=(1.0, 0.92, 0.75), rim_str=0.6, ramp=(0, W, 0.94, 1.04))
LIFT = 1900          # zooming about y 1900 lifts what stands on the ground above the subtitles


def lamp_light(x, y, r=900, lo=0.42, hi=1.3):
    return dict(point=(x, y, r, lo, hi, (1.0, 0.62, 0.3)), rim_point=(x, 6), rim_col=(1.0, 0.72, 0.42), rim_str=0.8)


# ---------------------------------------------------------------- small drawings
def sweets_bowl(x, y, s=1.0, n=9):
    """a little copper bowl heaped with white sugared almonds (noghl), centre of its rim at (x, y)"""
    r = random.Random(3)
    g = (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
         f'<path d="M -70 0 C -66 44, 66 44, 70 0 Z" fill="#c8743a" stroke="{OUT}" stroke-width="4"/>'
         f'<path d="M -48 14 C -40 30, 20 34, 40 22" stroke="#f0b070" stroke-width="5" fill="none" opacity="0.6"/>')
    for k in range(n):
        a = r.uniform(-1, 1); bx = 52 * a; by = -8 - 18 * (1 - abs(a)) * r.uniform(0.6, 1.0)
        g += f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="13" ry="9" transform="rotate({r.uniform(-30, 30):.0f},{bx:.1f},{by:.1f})" fill="#fbf8f0" stroke="#8a8478" stroke-width="2"/>'
    g += f'<ellipse cx="0" cy="0" rx="70" ry="10" fill="none" stroke="{OUT}" stroke-width="4"/></g>'
    return g


def two_sweets(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
            f'<ellipse cx="-10" cy="-26" rx="12" ry="8" fill="#fbf8f0" stroke="#8a8478" stroke-width="2"/>'
            f'<ellipse cx="10" cy="-24" rx="12" ry="8" transform="rotate(20,10,-24)" fill="#fbf8f0" stroke="#8a8478" stroke-width="2"/></g>')


def honey_jar(x, y, s=1.0):
    """a round clay pot of honey with a cloth tied over its mouth, held from below: centre of its base at (x, y)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
            f'<path d="M -54 0 C -76 -40, -70 -96, -36 -110 L 36 -110 C 70 -96, 76 -40, 54 0 Z" fill="#b86a3a" stroke="{OUT}" stroke-width="4"/>'
            f'<path d="M -40 -30 C -50 -60, -44 -86, -28 -98" stroke="#e8a070" stroke-width="6" fill="none" opacity="0.5"/>'
            f'<path d="M -46 -108 C -50 -132, 50 -132, 46 -108 L 52 -96 C 20 -88, -20 -88, -52 -96 Z" fill="#e8d8b0" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M -50 -104 C -20 -96, 20 -96, 50 -104" stroke="#a83a2a" stroke-width="5" fill="none"/>'
            f'<path d="M 30 -96 C 44 -80, 40 -66, 46 -56" stroke="#e8a828" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def beater(x, y, ang, s=1.0):
    """the weaver's comb (daftun): a heavy wooden handle with a row of iron teeth, held at (x, y)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
            f'<rect x="-12" y="-20" width="24" height="70" rx="8" fill="#7a5030" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M -46 -20 L 46 -20 L 40 -52 L -40 -52 Z" fill="#5a3a20" stroke="{OUT}" stroke-width="3"/>'
            + "".join(f'<path d="M {-36 + k * 9} -52 L {-36 + k * 9} -84" stroke="#8a8a92" stroke-width="3.5"/>' for k in range(9)) + '</g>')


def pigeons(t, x0, y0, n=5, s=1.0, dx=-70, dy=-24, col="#5a5a66", seed=0):
    """a few pigeons flying across: wings beating"""
    r = random.Random(seed); o = ""
    for k in range(n):
        x = x0 + dx * t + r.uniform(-90, 90); y = y0 + dy * t + r.uniform(-50, 50)
        fl = math.sin(t * 11 + k * 1.9)
        w = 22 * s
        o += (f'<path d="M {x - w:.1f} {y - 10 * s * fl:.1f} Q {x - w * 0.4:.1f} {y - 4 * s:.1f} {x:.1f} {y:.1f} Q {x + w * 0.4:.1f} {y - 4 * s:.1f} {x + w:.1f} {y - 10 * s * fl:.1f}" '
              f'stroke="{col}" stroke-width="{4 * s:.1f}" fill="none" stroke-linecap="round"/>'
              f'<ellipse cx="{x:.1f}" cy="{y + 2 * s:.1f}" rx="{7 * s:.1f}" ry="{4 * s:.1f}" fill="{col}"/>')
    return o


def glint(x, y, k, size=26):
    """a small four-pointed sparkle (a glint in an eye)"""
    if k <= 0:
        return ""
    a = size * k
    return (f'<path d="M {x:.1f} {y - a:.1f} Q {x + a * 0.12:.1f} {y - a * 0.12:.1f} {x + a:.1f} {y:.1f} Q {x + a * 0.12:.1f} {y + a * 0.12:.1f} {x:.1f} {y + a:.1f} '
            f'Q {x - a * 0.12:.1f} {y + a * 0.12:.1f} {x - a:.1f} {y:.1f} Q {x - a * 0.12:.1f} {y - a * 0.12:.1f} {x:.1f} {y - a:.1f} Z" fill="#ffffff" opacity="{min(1, k):.2f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a * 0.35:.1f}" fill="#eaffd8" opacity="{0.6 * min(1, k):.2f}"/>')


def door_leaf(x0, y0, x1, y1, k):
    """the storeroom door's leaf swinging open towards us on its right-hand hinge: k 0 shut .. 1 open"""
    if k >= 0.999:
        return ""
    fx = lerp(x0, x1 - 20, ease(k)); skew = 40 * math.sin(math.pi * min(1.0, k))
    return (f'<path d="M {fx:.1f} {y0 - 30 - skew * 0.3:.1f} L {x1} {y0 - 30} L {x1} {y1} L {fx:.1f} {y1 + skew * 0.4:.1f} Z" fill="#5a3a22" stroke="{OUT}" stroke-width="3"/>'
            + "".join(f'<path d="M {lerp(fx, x1, j / 5):.1f} {y0 - 26:.1f} L {lerp(fx, x1, j / 5):.1f} {y1:.1f}" stroke="#3a2414" stroke-width="3"/>' for j in range(1, 5)))


def flash(t0, dur=0.7, col=(255, 246, 214), peak=0.92):
    """a bright flash of magic light that fades without burning the frame white for long"""
    def f(im, t):
        u = t - t0
        if 0 <= u < dur:
            a = peak * (min(1.0, u / 0.08) if u < 0.08 else max(0.0, 1 - (u - 0.08) / (dur - 0.08)) ** 1.6)
            im.alpha_composite(Image.new("RGBA", im.size, col + (int(255 * a),)))
    return f


def rays(posfn, n=9, length=520, col=(230, 240, 255), a=0.18, spin=0.15, seed=0):
    """soft beams of light from a point"""
    r = random.Random(seed)
    angs = [r.uniform(0, 2 * math.pi) for _ in range(n)]
    def f(im, t):
        p = posfn(t)
        if not p:
            return
        x, y, k = p
        if k <= 0:
            return
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i, a0 in enumerate(angs):
            a1 = a0 + spin * t
            w = 0.06 + 0.03 * math.sin(t * 1.3 + i)
            L_ = length * k * (0.7 + 0.3 * math.sin(t * 0.9 + i * 1.7))
            pts = [(x, y), (x + L_ * math.cos(a1 - w), y + L_ * math.sin(a1 - w)), (x + L_ * math.cos(a1 + w), y + L_ * math.sin(a1 + w))]
            d.polygon(pts, fill=col + (int(255 * a * k),))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
    return f


def well_glow(k_fn, cx=540, cy=962):
    """a silver light welling up out of the well's mouth (drawn on the background, under the girl)"""
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.ellipse((cx - 260, cy - 60, cx + 260, cy + 60), fill=(200, 220, 255, 200))
    d.ellipse((cx - 120, cy - 400, cx + 120, cy + 20), fill=(190, 210, 255, 70))
    base = base.filter(ImageFilter.GaussianBlur(40))
    def f(im, t):
        k = k_fn(t)
        if k > 0:
            g = base.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1.0, k))))
            im.alpha_composite(g)
    return f


# ================================================================ S1 the hook (0-7): a girl climbs out of a well, the moon on her forehead
def in_well(svg):
    """someone standing in the well: below its rim only what is inside the walls can be seen (no elbows beside the well)"""
    cx, rim, hw = mbg.WELL
    return (f'<defs><clipPath id="in_well"><rect x="0" y="-400" width="{W}" height="{rim + 396}"/><rect x="{cx - hw + 12}" y="{rim - 10}" width="{2 * hw - 24}" '
            f'height="1400"/></clipPath></defs><g clip-path="url(#in_well)">{svg}</g>')


def s1():
    bg = mp("well_night", lambda: mbg.well("night"))
    fg = mp("well_front_night", lambda: mbg.well_front("night"))
    cx, rim, hw = mbg.WELL
    durA = AU.HOOK_B
    camA = cam_push(1.0, 1.05, 540, 960, durA)
    S = GIRL_MOON; sA = 0.62

    def midA(t):
        u = ease((t - AU.HANDS) / 0.5)
        if u <= 0:
            return ""
        yn = lerp(1300, 1232, u)
        q = P(turn=0.0, gx=0.0, gy=-0.6, armR=neck_ik(S, cx, yn, sA, cx - 140, rim - 22), armL=neck_ik(S, cx, yn, sA, cx + 150, rim - 18),
              moon=1.0, wind=0.2)
        return at_neck(S, q, t, cx, yn, sA)
    A = Shot(durA, bg, midA, fg=fg, cam=camA, pre_fx=[well_glow(lambda t: 0.25 + 0.75 * ease(t / 2.2))],
             light=dict(ambient=(0.62, 0.7, 0.95), rim=(0, -3), rim_col=(0.8, 0.88, 1.0), rim_str=0.6), grade="night", bloom=0.9, fade_in=0.4,
             fx=[Motes(40, 11, (215, 230, 255), (300, 500, 780, 1000), (0, -40), (1.2, 3.0), 140)])

    durB = AU.S["s2"] - AU.HOOK_B
    LB = L(AU.HOOK_B, "p1s1a")
    camB = cam_push(1.68, 1.74, 540, 960, durB, 0, 0, -70, -76)
    sB = 0.7

    def poseB(t):
        rise = ease(t / 1.0)
        yn = lerp(1170, 986, rise)
        shine = ease((t - (AU.SHINE - AU.HOOK_B)) / 0.5)
        palm = ease((t - 1.5) / 0.5)
        look_palm = ease((t - 1.7) / 0.4) * (1 - ease((t - 3.4) / 0.4))
        hand_r = (lerp(cx - 205, cx - 150, palm), lerp(rim - 8, rim - 52, palm))
        q = talk_pose(LB, t, 3, dict(turn=0.05, gx=-0.2 * look_palm, gy=-0.5 + 1.3 * look_palm - 0.3 * ease((t - 3.4) / 0.4),
                                      brow=0.6 + 0.4 * shine, furrow=-0.3, moon=0.15 + 0.85 * shine, wind=0.3, openR=palm > 0.5,
                                      armR=neck_ik(S, cx, yn, sB, *hand_r, down=True),
                                      armL=neck_ik(S, cx, yn, sB, cx + 205, rim - 8, down=True)))
        return yn, q

    def midB(t):
        yn, q = poseB(t)
        return in_well(at_neck(S, P(**q), t, cx, yn, sB))

    def moonpos(t):
        yn, q = poseB(t)
        x, y = head_xy(S, cx, yn, sB, 0, -240, q)
        k = q["moon"]
        sx, sy = cam_xy(camB, t, x, y)
        return sx, sy, k
    B = Shot(durB, bg, midB, fg=fg, cam=camB, bg_par=1.0, pre_fx=[well_glow(lambda t: 1.0 - 0.6 * ease(t / 1.2))],
             light=dict(ambient=(0.62, 0.7, 0.94), rim=(0, -3), rim_col=(0.82, 0.9, 1.0), rim_str=0.7,
                        point=(540, 640, 560, 0.8, 1.14, (0.85, 0.92, 1.0))),
             grade="night", bloom=0.8, fade_out=0.5,
             fx=[rays(lambda t: moonpos(t), n=10, length=460, a=0.09, seed=4),
                 Glow(lambda t: (moonpos(t)[0], moonpos(t)[1] - 30) if moonpos(t)[2] > 0.05 else None, 170, (215, 230, 255), 0.28),
                 Motes(30, 12, (215, 230, 255), (300, 400, 780, 1000), (0, -30), (1.2, 3.0), 120)])
    return [A, B]


# ================================================================ S2 the title (7.0-11.6): the weaver's courtyard in the morning
FX_, FFL, FS = 512, 1150, 0.30          # the father seated by his loom in the iwan (x, floor, scale)
MX_, MFT, MS_ = 770, 1305, 0.38         # the mother standing (x, feet, scale)
GX_, GFT, GS_ = 655, 1328, 0.385        # the girl standing in front of her
YLIFT = (1.12, 1.16)


def father_loom(t, x=FX_, floor=FFL, s=FS, beat=True, lines=(), seed=40, **kw):
    """the father seated on the iwan floor at the right of his loom, beating the weft with his comb"""
    S = FATHER
    yn = seat_neck(S, floor, s)
    b = (0.5 + 0.5 * math.sin(t * 2 * math.pi / 1.3)) if beat else 0.3
    tx, ty = x - 120, yn + 150 - 60 * b
    base = dict(turn=-0.45, gx=-0.9, gy=0.2, legs="sit", armR=neck_ik(S, x, yn, s, tx, ty), armL=neck_ik(S, x, yn, s, x - 70, yn + 250),
                wind=0.1)
    base.update(kw)
    q = talk_pose(list(lines), t, seed, base)
    return at_neck(S, P(**q), t, x, yn, s) + beater(tx - 6 * s, ty - 10 * s, -70, s * 0.9)


def mother_girl_yard(t, fix=1.0, mlines=(), glines=(), mkw=None, gkw=None):
    """the mother behind her little girl by the house door, her hands on the girl's scarf (fix 0..1)"""
    gyn = feet_neck(GIRL, GFT, GS_); myn = feet_neck(MOTHER, MFT, MS_)
    ghx, ghy = head_xy(GIRL, GX_, gyn, GS_, 0, -190)
    gq = talk_pose(list(glines), t, 31, dict(dict(turn=0.25, gx=0.5, gy=-0.3, smile=0.5, armR="hold_bread", armL="hold_bread", propL="tablet",
                                                  wind=0.2), **(gkw or {})))
    hand_r = (lerp(MX_ - 140, ghx - 6, fix), lerp(myn + 240, ghy + 6, fix))
    hand_l = (lerp(MX_ + 40, ghx + 40, fix), lerp(myn + 260, ghy + 10, fix))
    mq = talk_pose(list(mlines), t, 32, dict(dict(turn=-0.35, gx=-0.8, gy=0.6, smile=0.6, armR=neck_ik(MOTHER, MX_, myn, MS_, *hand_r, down="auto"),
                                                  armL=neck_ik(MOTHER, MX_, myn, MS_, *hand_l, down="auto"), wind=0.2), **(mkw or {})))
    return at_neck(MOTHER, P(**mq), t, MX_, myn, MS_) + at_neck(GIRL, P(**gq), t, GX_, gyn, GS_)


def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    cam = cam_push(1.08, 1.12, 540, LIFT, dur)

    def mid(t):
        return (pigeons(t, 900, 420, n=4, s=0.9, dx=-120, dy=-10, seed=1) + father_loom(t + 7.0) +
                mother_girl_yard(t, fix=0.3 + 0.2 * math.sin(t * 1.2)))
    return [Shot(dur, yard("morning"), mid, cam=cam, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6, fade_in=0.4,
                 sun=(1000, 300, 900, (0.10, 0.07, 0.03)), fx=[Motes(30, 21, (255, 240, 200), (0, 300, W, 1300), (-6, -3), amax=70)])]


# ================================================================ S3 the weaver's house (11.6-33.4)
def s3():
    # A: the courtyard: the weaver at his loom, the mother fixing her girl's scarf (narration: "Once upon a time…")
    durA = AU.TWO - AU.WIDE
    camA = cam_push(YLIFT[0], YLIFT[1], 540, LIFT, durA)

    def midA(t):
        fix = 0.5 + 0.5 * math.sin(t * 0.9)
        return pigeons(t + 4.6, 900, 420, n=3, s=0.9, dx=-120, dy=-10, seed=1) + father_loom(t + AU.WIDE) + mother_girl_yard(t, fix=fix)
    A = Shot(durA, yard("morning"), midA, cam=camA, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6,
             sun=(1000, 300, 900, (0.10, 0.07, 0.03)), fx=[Motes(30, 22, (255, 240, 200), (0, 300, W, 1300), (-6, -3), amax=70)])

    # B: closer: "There. Now my little moon is ready for school." "Mother, why do you always call me 'moon'?"
    durB = AU.MCLOSE - AU.TWO
    LBm = L(AU.TWO, "p1s3b"); LBg = L(AU.TWO, "p1s3c")
    bgB = zoomed("yard_morning", lambda: mbg.yard("morning"), 720, 900, 1.6, 6)
    gx_, gyn, gs = 395, 1000, 0.82
    mx_, myn, ms = 700, 650, 0.82

    def midB(t):
        fix = 1 - ease((t - 2.4) / 0.5)
        ghx, ghy = head_xy(GIRL, gx_, gyn, gs, 0, -186)
        hand = (lerp(gx_ + 150, ghx + 88, fix), lerp(myn + 330, ghy + 4, fix))
        mq = tp(LBm, t, 33, turn=-0.32, gx=-0.7, gy=0.55, smile=0.65, brow=0.2, armR=neck_ik(MOTHER, mx_, myn, ms, *hand, down="auto"),
                armL="relaxed", wind=0.2)
        look_up = ease((t - 2.6) / 0.4)
        gq = tp(LBg, t, 34, turn=0.3, gx=0.6, gy=-0.3 - 0.4 * look_up, smile=0.55, brow=0.3 + 0.4 * look_up, armR="hold_bread",
                armL="hold_bread", propL="tablet", wind=0.2)
        return at_neck(MOTHER, mq, t, mx_, myn, ms) + at_neck(GIRL, gq, t, gx_, gyn, gs)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.04, 540, 860, durB), light=MORNING_CLOSE, grade="warm", bloom=0.5,
             sun=(1080, 300, 900, (0.10, 0.07, 0.03)))

    # C: the mother close: "Because you light up my whole world." (her amber eyes)
    durC = AU.FATHER_T - AU.MCLOSE
    LC = L(AU.MCLOSE, "p1s3d")
    bgC = zoomed("yard_morning", lambda: mbg.yard("morning"), 760, 820, 2.0, 8)

    def midC(t):
        q = tp(LC, t, 35, turn=-0.18, gx=-0.55, gy=0.55, smile=0.8, brow=0.35, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.2)
        return at_neck(MOTHER, q, t, 560, 1075, 1.38)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.05, 560, 860, durC), light=MORNING_CLOSE, grade="warm", bloom=0.6,
             sun=(1080, 300, 900, (0.10, 0.07, 0.03)))

    # D: the father at his loom: "Hurry, little one! Don't be late for school."
    durD = AU.RUN - AU.FATHER_T
    LD = L(AU.FATHER_T, "p1s3e")
    bgD = zoomed("yard_morning", lambda: mbg.yard("morning"), 330, 900, 2.1, 5)

    def midD(t):
        x, yn, s = 700, 1020, 1.0
        b = 0.5 + 0.5 * math.sin(t * 2 * math.pi / 0.7)
        rest = ease((t - 0.15) / 0.5)
        tx, ty = lerp(x - 250, x - 120, rest), lerp(yn + 200 - 90 * b, yn + 330, rest)
        turn = ease((t - 0.1) / 0.4)
        q = tp(LD, t, 36, turn=lerp(-0.2, 0.05, turn), gx=lerp(-0.9, 0.6, turn), gy=0.1, smile=0.6 * ease((t - 0.5) / 0.4), brow=0.3,
               armR=neck_ik(FATHER, x, yn, s, tx, ty), armL=(12, 75), legs="sit", wind=0.1)
        return at_neck(FATHER, q, t, x, yn, s) + beater(tx - 6, ty - 10, lerp(-70, -20, rest), 0.95)
    D = Shot(durD, bgD, midD, cam=cam_push(1.0, 1.04, 600, 860, durD), light=dict(rim=(5, -3), rim_col=(1.0, 0.84, 0.6), rim_str=0.55,
                                                                                    ramp=(0, W, 0.84, 1.0)), grade="warm", bloom=0.5)

    # E: the girl runs off with her writing board, waving; the mother waves; pigeons fly up
    durE = AU.MK_WIDE - AU.RUN
    camE = cam_push(YLIFT[1], YLIFT[1] + 0.02, 540, LIFT, durE)

    def midE(t):
        u = ease(t / 1.9)
        x = lerp(GX_, -140, u); feet = lerp(GFT, 1360, u)
        wave = int(t * 5) % 2 == 0
        gq = P(turn=-0.3, gx=0.6, gy=0.0, smile=0.8, legs="walk", phase=t * 9.0, armR="hold_bread", propR="tablet",
               armL="wave" if wave else (110, -40), wind=0.5)
        myn = feet_neck(MOTHER, MFT, MS_)
        mq = P(turn=-0.3, gx=-0.8, gy=0.2, smile=0.7, armR="wave" if int(t * 4) % 2 else (110, -40), armL="relaxed", wind=0.2)
        o = pigeons(t, 760, 460, n=6, s=1.0, dx=-60, dy=-90, seed=5)
        o += father_loom(t + AU.RUN, beat=True)
        o += at_neck(MOTHER, mq, t, MX_, myn, MS_)
        o += at_feet(GIRL, gq, t, x, feet, GS_ + 0.03 * u)
        return o
    E = Shot(durE, yard("morning"), midE, cam=camE, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6, fade_out=0.4,
             sun=(1000, 300, 900, (0.10, 0.07, 0.03)))
    return [A, B, C, D, E]


# ================================================================ S4 the maktab (33.4-62.4)
# the girls on the carpet in two rows, facing Molla Baji: (look, x, floor, scale, phase); her daughter sits nearest to her
GIRLS_ROW = [(CLASSMATE_C, 175, 1206, 0.40, 0.0), (CLASSMATE_B, 345, 1206, 0.40, 0.7), (STEPSISTER, 520, 1206, 0.40, 1.9),
             (CLASSMATE_A, 255, 1292, 0.45, 1.3), (GIRL, 455, 1292, 0.45, 2.1)]
TEACH = (830, 1062, 0.44)                # Molla Baji on her cushion (x, seat y, scale)
MKLIFT = (1.27, 1.3)
MKCX = 500


def girls_reading(t, row=GIRLS_ROW, reciting=True):
    o = ""
    for i, (S, x, floor, s, ph) in enumerate(row):
        yn = seat_neck(S, floor, s)
        sis = S is STEPSISTER
        mo = (0.25 + 0.2 * math.sin(t * 7 + ph * 3)) if reciting and not sis and math.sin(t * 1.3 + ph) > -0.3 else 0.0
        q = P(turn=0.42, gx=0.75, gy=0.3 if sis else 0.5, legs="sit", armR=("ik", 60, 380), armL=("ik", 200, 330), mouth_o=mo, mouth_w=0.8,
              smile=-0.3 if sis else 0.1, nod=4 * math.sin(t * 2.6 + ph), blink=blink_at(t, 50 + i), wind=0.0)
        o += at_neck(S, q, t, x, yn, s)
        o += mbg.rahle(x + 62 * s / 0.42, floor + 10, 0.55 * s / 0.42)
    return o


def teacher_on_dais(t, lines=(), seed=60, **kw):
    x, seat, s = TEACH
    yn = seat_neck(MOLLA_BAJI, seat, s)
    base = dict(turn=-0.35, gx=-0.7, gy=0.3, smile=0.5, legs="sit", armR=(12, 75), armL=(12, 75), wind=0.0)
    base.update(kw)
    return at_neck(MOLLA_BAJI, P(**talk_pose(list(lines), t, seed, base)), t, x, yn, s)


def s4():
    # A: the maktab: girls reading at their book stands, Molla Baji on her cushion (narration)
    durA = AU.MB1 - AU.MK_WIDE
    camA = cam_push(MKLIFT[0], MKLIFT[1], MKCX, LIFT, durA)

    def midA(t):
        beck = ease((t - 3.6) / 0.4)
        return girls_reading(t) + teacher_on_dais(t, gx=-0.7 + 0.2 * math.sin(t * 0.7), smile=0.5 + 0.3 * beck)
    A = Shot(durA, maktab("morning"), midA, cam=camA, bg_par=1.0, light=MAKTAB_L, grade="warm", bloom=0.6, fade_in=0.3,
             fx=[Motes(50, 41, (255, 240, 200), (60, 300, 700, 1300), (8, 10), amax=80)])

    bgT = zoomed("maktab_morning", lambda: mbg.maktab("morning"), 800, 900, 1.6, 7)
    # B: Molla Baji close, beckoning: "Ah, my best student! Come, sit next to me."
    durB = AU.SWEETS - AU.MB1
    LB = L(AU.MB1, "p1s4b")

    def midB(t):
        beck = 0.5 + 0.5 * math.sin(t * 7.0)
        arm = (lerp(95, 110, beck), lerp(40, 125, beck)) if t > 1.2 else "relaxed"
        q = tp(LB, t, 61, turn=-0.25, gx=-0.7, gy=0.1, smile=0.85, brow=0.45, furrow=-0.2, armL=arm, armR="relaxed", wind=0.1)
        return at_neck(MOLLA_BAJI, q, t, 560, 1085, 1.25)
    B = Shot(durB, bgT, midB, cam=cam_push(1.0, 1.04, 560, 860, durB), light=MAKTAB_L, grade="warm", bloom=0.5)

    # C/F: the two of them on her cushion: the bowl of sweets
    bgTwo = zoomed("maktab_morning", lambda: mbg.maktab("morning"), 720, 950, 1.45, 7)
    tx_, tseat, ts_ = 735, 1312, 0.74
    gx_, gseat, gs_ = 360, 1262, 0.74
    tyn = seat_neck(MOLLA_BAJI, tseat, ts_); gyn = seat_neck(GIRL, gseat, ts_)
    bowl = (528, tyn + 205)

    def girl_arm(X, Y, take, has):
        """the girl's arm beside the bowl and the screen point of her hand: in her lap, reaching for (X, Y) (take 0..1), then (has) holding the
        two sweets at her chest; her elbow stays at her side, so the arm neither crosses her chest nor hides the bowl"""
        k = ts_ * GIRL["bs"]
        rest = arm_joints(GIRL, "hold_bread" if has > 0.5 else (12, 75), 1)
        reach = arm_joints(GIRL, ("ik", (X - gx_) / k, (Y - gyn) / k, "auto"), 1)
        (ex, ey), (ax, ay) = (tuple(lerp(a, b, take) for a, b in zip(u, v)) for u, v in zip(rest[1:3], reach[1:3]))
        d = math.hypot(ax - ex, ay - ey) or 1.0
        return ("to", ax, ay, ex, ey), gx_ + k * (ax + 26 * (ax - ex) / d), gyn + k * (ay + 26 * (ay - ey) / d)

    def two(t, tlines=(), glines=(), offer=1.0, take=0.0, has=0.0, lean=0.0, tkw=None, gkw=None):
        bx, by = lerp(tx_ - 150, bowl[0], offer), lerp(tyn + 300, bowl[1], offer)
        tq = talk_pose(list(tlines), t, 62, dict(dict(turn=-0.3, gx=-0.75, gy=0.45, smile=0.8, legs="sit", tilt=-5 * lean, nod=4 * lean,
                                                       armR=neck_ik(MOLLA_BAJI, tx_, tyn, ts_, bx, by + 18, down="auto"), armL=(12, 75), wind=0.0),
                                                  **(tkw or {})))
        arm, hx, hy = girl_arm(bx - 16, by - 30, take, has)
        gq = talk_pose(list(glines), t, 63, dict(dict(turn=0.35, gx=0.75, gy=-0.25, smile=0.6, legs="sit",
                                                       armL=arm, armR=(12, 75), wind=0.0),
                                                  **(gkw or {})))
        o = at_neck(MOLLA_BAJI, P(**tq), t, tx_, tyn, ts_) + sweets_bowl(bx, by, 0.75)
        o += at_neck(GIRL, P(**gq), t, gx_, gyn, ts_)
        if has > 0.5:
            o += two_sweets(hx, hy, 0.75)
        return o

    durC = AU.SISTER - AU.SWEETS
    LC = L(AU.SWEETS, "p1s4c")

    def midC(t):
        offer = ease(t / 0.5); take = ease((t - 1.4) / 0.4) * (1 - ease((t - 2.1) / 0.3))
        has = 1.0 if t > 1.95 else 0.0
        return two(t, LC, (), offer, take, has, gkw=dict(smile=0.5 + 0.4 * ease((t - 2.3) / 0.4), brow=0.4))
    C = Shot(durC, bgTwo, midC, cam=cam_push(1.0, 1.03, 540, 900, durC), light=MAKTAB_L, grade="warm", bloom=0.5)

    # D: the stepsister close, pouting: "Mother! Why does SHE get sweets? It's not fair!"
    durD = AU.SHARP - AU.SISTER
    LD = L(AU.SISTER, "p1s4d")
    bgS = zoomed("maktab_morning", lambda: mbg.maktab("morning"), 380, 1000, 1.5, 8)

    def midD(t):
        pt = ease((t - 0.7) / 0.25) * (1 - ease((t - 1.6) / 0.3))
        q = tp(LD, t, 64, turn=0.3, gx=0.7, gy=0.1, smile=-1.0, furrow=1.0, brow=0.2, armL="chest",
               armR="point" if pt > 0.5 else "chest", tilt=-4, wind=0.1)
        return at_neck(STEPSISTER, q, t, 520, 1070, 1.3)
    D = Shot(durD, bgS, midD, cam=cam_push(1.0, 1.04, 520, 860, durD), light=MAKTAB_L, grade="warm", bloom=0.5)

    # E: Molla Baji snaps "Hush, you!" — then turns back with a sweet smile
    durE = AU.TALK - AU.SHARP
    LE = L(AU.SHARP, "p1s4e")

    def midE(t):
        back = ease((t - 0.85) / 0.3)
        q = tp(LE, t, 65, turn=lerp(0.3, -0.25, back), gx=lerp(0.9, -0.7, back), gy=0.1, smile=lerp(-0.6, 0.85, back),
               furrow=lerp(1.0, -0.2, back), brow=lerp(-0.5, 0.4, back), armL="relaxed", armR="relaxed", wind=0.1)
        q["blink"] = max(q["blink"], 0.45 * (1 - back))
        return at_neck(MOLLA_BAJI, P(**q), t, 560, 1085, 1.25)
    E = Shot(durE, bgT, midE, cam=cam_push(1.04, 1.06, 560, 860, durE), light=MAKTAB_L, grade="warm", bloom=0.5)

    # F: the two: "Tell me, sweetie… does your mother give you sweets like these?" "No… but she gives me warm bread, and kisses."
    durF = AU.HONEY - AU.TALK
    LFt = L(AU.TALK, "p1s4f"); LFg = L(AU.TALK, "p1s4g")

    def midF(t):
        dream = ease((t - 4.1) / 0.6)
        return two(t, LFt, LFg, 1.0, 0.0, 1.0, lean=ease(t / 0.8) * (1 - ease((t - 3.8) / 0.6)),
                   tkw=dict(smile=0.75, brow=0.5, gy=0.5),
                   gkw=dict(gx=0.75 - 0.5 * dream, gy=-0.25 - 0.5 * dream, smile=0.5 + 0.3 * dream, brow=0.3 + 0.2 * dream))
    F = Shot(durF, bgTwo, midF, cam=cam_push(1.0, 1.06, 540, 900, durF), light=MAKTAB_L, grade="warm", bloom=0.5)

    # G: Molla Baji close: "Bread? Poor thing! If I were your mother, I'd give you honey every day." — her smile turns sly
    durG = AU.AFTER - AU.HONEY
    LG = L(AU.HONEY, "p1s4h")
    x, yn, s = 560, 1085, 1.25

    def poseG(t):
        pity = ease((t - 0.3) / 0.3) * (1 - ease((t - 1.3) / 0.4))
        sly = ease((t - 4.7) / 0.5)
        q = talk_pose(LG, t, 66, dict(turn=-0.25 + 0.2 * sly, gx=-0.7 + 0.9 * sly, gy=0.2 - 0.2 * sly, smile=0.85 - 0.6 * pity - 0.2 * sly,
                                       sad=0.5 * pity, brow=0.4 + 0.5 * pity - 0.7 * sly, furrow=-0.2 - 0.4 * pity + 1.2 * sly,
                                       armL="chest" if 1.4 < t < 4.4 else "relaxed", armR="relaxed", wind=0.1))
        q["blink"] = max(q["blink"], 0.4 * sly)
        return q, sly

    def midG(t):
        q, sly = poseG(t)
        o = at_neck(MOLLA_BAJI, P(**q), t, x, yn, s)
        g = max(0.0, 1 - abs(t - 5.25) / 0.3)
        if g > 0:
            ex, ey = eye_xy(MOLLA_BAJI, x, yn, s, q)[1]
            o += glint(ex + 10, ey - 12, g, 20)
        return o
    G = Shot(durG, bgT, midG, cam=cam_push(1.0, 1.12, 560, 880, durG), light=MAKTAB_L, grade="warm", bloom=0.6, fade_out=0.3)
    return [A, B, C, D, E, F, G]


# ================================================================ S5 the secret game (62.4-83.6)
def s5():
    # A: the afternoon: the girls go home, Molla Baji keeps the girl (narration)
    durA = AU.WHISPER - AU.AFTER
    camA = cam_push(1.3, 1.33, 560, LIFT, durA)
    leavers = [(CLASSMATE_A, 360, 0.0), (CLASSMATE_C, 250, 0.4), (STEPSISTER, 150, 0.9), (CLASSMATE_B, 470, 0.2)]

    def midA(t):
        o = ""
        for i, (S, x0, d) in enumerate(leavers):
            u = max(0.0, t - d)
            x = x0 - 150 * u
            if x > -140:
                o += at_feet(S, P(turn=-0.35, gx=-0.8, legs="walk", phase=u * 8 + i, armR="relaxed", armL="hold_bread", propL="tablet", wind=0.2),
                             t, x, 1222, 0.4)
        gyn = feet_neck(GIRL, 1300, 0.45); myn = feet_neck(MOLLA_BAJI, 1290, 0.45)
        hold = ease((t - 0.9) / 0.5)
        sh = (lerp(700 - 80, 588, hold), lerp(myn + 200, gyn + 18, hold))
        gq = P(turn=-0.2 + 0.5 * hold, gx=-0.6 + 1.3 * hold, gy=-0.4 * hold, smile=0.3, armR="hold_bread", armL="hold_bread", propL="tablet",
               brow=0.4 * hold, wind=0.2)
        mq = P(turn=-0.35, gx=-0.7, gy=0.5, smile=0.7, armR=neck_ik(MOLLA_BAJI, 700, myn, 0.45, *sh, down="auto"), armL="relaxed", wind=0.2)
        o += at_neck(MOLLA_BAJI, mq, t, 700, myn, 0.45) + at_neck(GIRL, gq, t, 560, gyn, 0.45)
        return o
    A = Shot(durA, maktab("afternoon"), midA, cam=camA, bg_par=1.0, light=AFTERNOON, grade="warm", bloom=0.6, fade_in=0.3,
             fx=[Motes(40, 51, (255, 220, 170), (60, 300, 800, 1300), (10, 8), amax=90)])

    bgW = zoomed("maktab_afternoon", lambda: mbg.maktab("afternoon"), 560, 900, 1.5, 8)
    # B: Molla Baji kneels by the girl: "Do you like games? I know a secret one." "A secret game? Tell me!"
    durB = AU.PLAN - AU.WHISPER
    LBt = L(AU.WHISPER, "p1s5b"); LBg = L(AU.WHISPER, "p1s5c")
    tx_, tyn, ts = 720, 820, 0.86
    gx_, gyn, gs = 360, 850, 0.86

    def midB(t):
        excited = ease((t - 2.6) / 0.3)
        shx, shy = gx_ + 120, gyn + 40
        tq = tp(LBt, t, 71, turn=-0.4, gx=-0.85, gy=-0.2, smile=0.7, tilt=-6, nod=6, brow=0.3, legs="sit",
                armR=neck_ik(MOLLA_BAJI, tx_, tyn, ts, shx, shy, down="auto"), armL="relaxed", wind=0.1)
        gq = tp(LBg, t, 72, turn=0.35, gx=0.75, gy=0.35, smile=0.4 + 0.5 * excited, brow=0.3 + 0.6 * excited, armR="hold_bread",
                armL="hold_bread", propL="tablet", wind=0.1)
        return at_neck(GIRL, gq, t, gx_, gyn, gs) + at_neck(MOLLA_BAJI, tq, t, tx_, tyn, ts)
    B = Shot(durB, bgW, midB, cam=cam_push(1.0, 1.05, 540, 820, durB), light=AFTERNOON, grade="warm", bloom=0.5)

    # C: Molla Baji close, half in shadow: "Tonight, ask your mother for vinegar… from the big jar." "…shout 'Boo!' and close the lid."
    durC = AU.ANDTHEN - AU.PLAN
    LC = L(AU.PLAN, "p1s5d", "p1s5e")
    bgP = zoomed("maktab_afternoon", lambda: mbg.maktab("afternoon"), 820, 820, 2.0, 10)

    def midC(t):
        sly = ease((t - 5.6) / 0.5)
        q = tp(LC, t, 73, turn=-0.15, gx=-0.4, gy=0.45, smile=0.4 + 0.3 * sly, brow=0.2 - 0.4 * sly, furrow=0.5 + 0.4 * sly, tilt=-3,
               armR="relaxed", armL="relaxed", wind=0.1)
        q["blink"] = max(q["blink"], 0.3 * sly)
        return at_neck(MOLLA_BAJI, P(**q), t, 560, 1090, 1.3)

    def shade(im, t):
        g = Image.linear_gradient("L").rotate(90).resize((W, H))
        a = g.point(lambda v: int(150 * max(0.0, (255 - v) / 255 - 0.35) / 0.65))
        lay = Image.new("RGBA", (W, H), (10, 6, 12, 0)); lay.putalpha(a)
        im.alpha_composite(lay)
    C = Shot(durC, bgP, midC, cam=cam_push(1.0, 1.08, 560, 860, durC), light=PLOT_L, grade="warm", bloom=0.4, fx=[shade])

    # D: the girl close: "And then?"
    durD = AU.FORTY - AU.ANDTHEN
    LD = L(AU.ANDTHEN, "p1s5f")

    def midD(t):
        q = tp(LD, t, 74, turn=0.25, gx=0.6, gy=-0.6, smile=0.4, brow=0.8, furrow=-0.4, armR="relaxed", armL="relaxed", wind=0.1)
        return at_neck(GIRL, q, t, 520, 1060, 1.3)
    D = Shot(durD, bgW, midD, cam=cam_push(1.02, 1.04, 520, 860, durD), light=AFTERNOON, grade="warm", bloom=0.5)

    # E: Molla Baji very close, her green eyes glinting: "Then count to forty. Forty is a magic number!"
    durE = AU.DUSK - AU.FORTY
    LE = L(AU.FORTY, "p1s5g")
    x, yn, s = 540, 1190, 1.9

    def poseE(t):
        q = talk_pose(LE, t, 75, dict(turn=-0.08, gx=-0.3, gy=0.3, smile=0.55 + 0.25 * ease((t - 3.2) / 0.4), brow=0.1, furrow=0.7,
                                       armL="relaxed", armR="relaxed", wind=0.05))
        q["blink"] = max(q["blink"], 0.3)
        return q

    def midE(t):
        q = poseE(t)
        o = at_neck(MOLLA_BAJI, P(**q), t, x, yn, s)
        g = max(0.0, 1 - abs(t - 3.35) / 0.35)
        if g > 0:
            for ex, ey in eye_xy(MOLLA_BAJI, x, yn, s, q):
                o += glint(ex + 14, ey - 16, g, 22)
        return o
    E = Shot(durE, bgP, midE, cam=cam_push(1.0, 1.1, 540, 880, durE), light=PLOT_L, grade="warm", bloom=0.6, fade_out=0.6, fx=[shade])
    return [A, B, C, D, E]


# ================================================================ S6 the night of the vinegar jar (83.6-112.4)
JAR_X, JAR_BASE, JAR_H = mbg.JAR
MOUTH_Y = JAR_BASE - JAR_H
STLIFT = (1.15, 1.17)
SG = (300, 1470, 0.55)         # the girl in the storeroom (x, feet, scale)
SM = (610, 1440, 0.55)         # the mother at the jar


def lantern_at(S, x, feet, s, arm_xy):
    """screen position of a lantern held by an ik arm (hand at arm_xy): the lantern hangs below the fist"""
    return arm_xy[0], arm_xy[1] + 40 * s * S["bs"] + 62 * s * S["bs"]


def s6():
    # A: dusk at home: "Mother, can I have some vinegar? From the big jar?" "Vinegar? At this hour? All right, my moon. Bring the lamp."
    durA = AU.STORE - AU.DUSK
    LAg = L(AU.DUSK, "p1s6a"); LAm = L(AU.DUSK, "p1s6b")
    bgA = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 760, 900, 1.6, 6)
    gx_, gyn, gs = 390, 1000, 0.82
    mx_, myn, ms = 700, 650, 0.82

    def midA(t):
        touch = ease((t - 5.6) / 0.4) * (1 - ease((t - 7.6) / 0.4))
        ghx, ghy = head_xy(GIRL, gx_, gyn, gs, 70, -150)
        mq = tp(LAm, t, 81, turn=-0.3, gx=-0.7, gy=0.5, smile=0.4 + 0.4 * ease((t - 4.4) / 0.5), brow=0.5 if 3.4 < t < 5.0 else 0.2,
                armR=neck_ik(MOTHER, mx_, myn, ms, ghx + 10, ghy, down=True) if touch > 0.5 else "hold_bread", propR=None if touch > 0.5 else "bowl",
                armL="hold_bread", wind=0.2)
        gq = tp(LAg, t, 82, turn=0.32, gx=0.6, gy=-0.55, smile=0.5, brow=0.5, armR="relaxed", armL="relaxed", wind=0.2)
        return at_neck(MOTHER, mq, t, mx_, myn, ms) + at_neck(GIRL, gq, t, gx_, gyn, gs)
    A = Shot(durA, bgA, midA, cam=cam_push(1.0, 1.04, 540, 860, durA), light=DUSK_L, grade="fire", bloom=0.6, fade_out=0.3,
             sun=(1080, 500, 900, (0.12, 0.05, 0.02)))

    # B: the storeroom by lamplight: the mother dips a bowl into the big jar; the girl behind her shouts "Boo!" — "Oh!"
    durB = AU.EYES - AU.STORE
    LBg = L(AU.STORE, "p1s6c"); LBm = L(AU.STORE, "p1s6d")
    camB = cam_push(STLIFT[0], STLIFT[1], 540, LIFT, durB)
    gx_, gft, gs = SG; mx_, mft, ms = SM
    gyn = feet_neck(GIRL, gft, gs); myn = feet_neck(MOTHER, mft, ms)
    lamp_hand = (gx_ + 105, gyn + 40)
    lamp = lantern_at(GIRL, gx_, gft, gs, lamp_hand)
    lamp_s = cam_xy(camB, 0, *lamp)
    boo = AU.BOO_T - AU.STORE

    def midB(t):
        startle = ease((t - (boo + 0.6)) / 0.12)
        dip = 0.5 + 0.5 * math.sin(t * 1.8)
        hx, hy = JAR_X - 70 + 14 * dip, MOUTH_Y + 30 + 24 * dip
        mq = tp(LBm, t, 83, turn=0.55, gx=0.9, gy=0.8 - 1.0 * startle, tilt=-4 + 8 * startle, nod=10 - 14 * startle, brow=1.0 * startle,
                mouth_o=0.6 * startle, furrow=-0.5 * startle,
                armL=neck_ik(MOTHER, mx_, myn, ms, hx, hy - 50 * startle, down="auto"), propL="bowl",
                armR=neck_ik(MOTHER, mx_, myn, ms, JAR_X - 128, MOUTH_Y + 18 - 40 * startle, down="auto"), wind=0.1)
        shout = ease((t - boo + 0.1) / 0.1) * (1 - ease((t - boo - 0.9) / 0.3))
        gq = tp(LBg, t, 84, turn=0.4, gx=0.8, gy=0.2, smile=0.8 * (1 - shout), brow=0.4 + 0.5 * shout, furrow=0.6 * shout,
                armL=neck_ik(GIRL, gx_, gyn, gs, *lamp_hand, down=True), propL="lantern", armR="raise" if shout > 0.5 else "relaxed", wind=0.1)
        if shout > 0.3:
            gq["blink"] = 1.0
        o = mbg.jar_lid_svg(JAR_X + 214, 1352, JAR_H * 0.24 + 26, tilt=-72)
        o += at_neck(MOTHER, mq, t, mx_, myn, ms) + at_neck(GIRL, gq, t, gx_, gyn, gs)
        return o
    B = Shot(durB, store("lamp", lid=False), midB, cam=camB, bg_par=1.0, light=lamp_light(*lamp_s), grade="fire", bloom=0.7,
             fx=[Glow(lambda t: cam_xy(camB, t, *lamp), 240, (255, 180, 90), 0.5)])

    # C: the girl close, eyes shut tight: the splash, the lid (nothing shown); "One… two… three…"; she opens her eyes
    durC = AU.ALONE - AU.EYES
    LC = L(AU.EYES, "p1s6e")
    bgC = zoomed("store_lamp_0", lambda: mbg.storeroom("lamp", False), 320, 900, 1.5, 9)
    thud = AU.THUD_T - AU.EYES; opn = AU.OPEN_T - AU.EYES

    def midC(t):
        flinch = max(0.0, 1 - abs(t - thud - 0.05) / 0.25)
        open_ = ease((t - opn) / 0.45)
        x, yn, s = 560 + 8 * flinch * math.sin(t * 60), 1080, 1.3
        q = tp(LC, t, 85, turn=0.15, gx=0.3, gy=0.2, brow=-0.1 + 0.7 * open_, furrow=0.9 * (1 - open_), smile=0.0, sad=0.3 * open_,
               armR=neck_ik(GIRL, x, yn, s, 330, 1130, down=True), propR="lantern", armL="relaxed", wind=0.05)
        q["blink"] = 1.0 - open_ if open_ < 1 else q["blink"]
        return at_neck(GIRL, P(**q), t, x, yn, s)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.05, 540, 860, durC), light=lamp_light(300, 1120, 1000, 0.55, 1.1), grade="fire", bloom=0.6,
             fx=[Glow(lambda t: (300, 1180), 260, (255, 180, 90), 0.45)])

    # D: the jar shut, the bowl on the floor, the girl alone: "Mother…? Mother, it's only a game!"
    durD = AU.NIGHT - AU.ALONE
    LD = L(AU.ALONE, "p1s6f")
    camD = cam_push(STLIFT[0], STLIFT[1] + 0.03, 540, LIFT, durD)

    def midD(t):
        step = ease((t - 1.2) / 1.2)
        x = gx_ + 70 * step
        yn = feet_neck(GIRL, gft, gs)
        hand = (x + 105, yn + 40)
        q = tp(LD, t, 86, turn=0.45, gx=0.85, gy=-0.3, sad=0.5, brow=0.7, furrow=-0.2, legs="walk" if 1.2 < t < 2.4 else "stand",
               phase=t * 6, armL=neck_ik(GIRL, x, yn, gs, *hand, down=True), propL="lantern", armR="relaxed", wind=0.1)
        o = mbg.jar_lid_svg(JAR_X, MOUTH_Y - 6, JAR_H * 0.24 + 26)
        o += (f'<g transform="translate(640,1452) rotate({-8 + 3 * math.sin(t * 2):.1f})"><path d="M -60 -30 C -56 10, 56 10, 60 -30 Z" '
              f'fill="#8a5a3a" stroke="{OUT}" stroke-width="4"/><ellipse cx="0" cy="-30" rx="60" ry="10" fill="#3a2414" stroke="{OUT}" stroke-width="3"/></g>')
        o += at_neck(GIRL, q, t, x, yn, gs)
        return o
    lampD = lambda t: cam_xy(camD, t, gx_ + 70 * ease((t - 1.2) / 1.2) + 105, gyn + 40 + 64)
    D = Shot(durD, store("lamp", lid=False), midD, cam=camD, bg_par=1.0, light=lamp_light(*cam_xy(camD, 0, gx_ + 140, gyn + 104)),
             grade="fire", bloom=0.7, fade_out=0.6, fx=[Glow(lampD, 240, (255, 180, 90), 0.5)])

    # E: night in the courtyard: the father with a lantern, the girl crying on the iwan step (narration)
    durE = AU.LONELY - AU.NIGHT
    camE = cam_push(1.2, 1.24, 540, LIFT, durE)
    gx2, gfl, gs2 = 330, 1182, 0.34
    gyn2 = seat_neck(GIRL, gfl, gs2)

    def father_pos(t):
        u = ease(t / 3.4)
        return lerp(900, 455, u), lerp(1262, 1196, u), lerp(0.355, 0.34, u)

    def midE(t):
        fx_, ffeet, fs = father_pos(t)
        fyn = feet_neck(FATHER, ffeet, fs)
        arrived = ease((t - 3.4) / 0.5)
        ghx, ghy = head_xy(GIRL, gx2, gyn2, gs2, 0, -300)
        fq = P(turn=-0.4, gx=-0.8, gy=0.4 * arrived, sad=0.6, brow=0.5, legs="walk" if t < 3.4 else "stand", phase=t * 5.5,
               armR="hold_lantern", propR="lantern",
               armL=neck_ik(FATHER, fx_, fyn, fs, ghx + 12, ghy + 8, down=True) if arrived > 0.5 else "relaxed", wind=0.2)
        sob = 3 * math.sin(t * 5) * (1 - 0.6 * arrived)
        gq = P(turn=0.2, gx=0.3, gy=0.8, sad=1.0, blink=0.9, legs="sit", nod=8 + sob, tilt=-4,
               armR=neck_ik(GIRL, gx2, gyn2, gs2, gx2 - 22, gyn2 - 40, down=True), armL=neck_ik(GIRL, gx2, gyn2, gs2, gx2 + 26, gyn2 - 40, down=True),
               wind=0.1)
        return at_neck(GIRL, gq, t, gx2, gyn2, gs2) + at_feet(FATHER, fq, t, fx_, ffeet, fs)

    def lanternE(t):
        fx_, ffeet, fs = father_pos(t)
        fyn = feet_neck(FATHER, ffeet, fs)
        return cam_xy(camE, t, fx_ - 45 * fs * 2.2, fyn + 330 * fs)
    E = Shot(durE, yard("night"), midE, cam=camE, bg_par=1.0, light=NIGHT_L, grade="night", bloom=0.7, fade_in=0.5, fade_out=0.6,
             fx=[Glow(lanternE, 200, (255, 190, 110), 0.5)])
    return [A, B, C, D, E]


# ================================================================ S7 the new wife, forty days, the yellow cow (112.4-149.4)
def s7():
    # A: the lonely weaver on the iwan step; Molla Baji comes in with a jar of honey (narration)
    durA = AU.PROPOSE - AU.LONELY
    camA = cam_push(1.2, 1.24, 540, LIFT, durA)
    fx_, ffl, fs = 330, 1182, 0.345
    fyn = seat_neck(FATHER, ffl, fs)

    def midA(t):
        u = ease((t - 1.6) / 3.2)
        mx_ = lerp(1160, 620, u); mfeet = lerp(1262, 1235, u); ms = lerp(0.36, 0.355, u)
        myn = feet_neck(MOLLA_BAJI, mfeet, ms)
        walking = 1.6 < t < 4.8
        fq = P(turn=0.1 + 0.3 * ease((t - 4.2) / 0.5), gx=0.2 + 0.6 * ease((t - 4.2) / 0.5), gy=0.8 - 0.6 * ease((t - 4.2) / 0.5), sad=0.8,
               brow=0.3, legs="sit", armR=(14, 62), armL=(14, 62), blink=blink_at(t, 91), wind=0.1)
        jar = (mx_ - 60 * ms * 2.4, myn + 300 * ms)
        mq = P(turn=-0.4, gx=-0.8, gy=0.3, smile=0.8, legs="walk" if walking else "stand", phase=t * 5.4,
               armR=neck_ik(MOLLA_BAJI, mx_, myn, ms, jar[0] - 10, jar[1] + 10, down="auto"), armL=neck_ik(MOLLA_BAJI, mx_, myn, ms, jar[0] + 40, jar[1] + 14, down="auto"),
               wind=0.2)
        return (at_neck(FATHER, fq, t, fx_, fyn, fs) + at_neck(MOLLA_BAJI, mq, t, mx_, myn, ms) + honey_jar(jar[0] + 14, jar[1] + 30, ms * 1.1))
    A = Shot(durA, yard("day"), midA, cam=camA, bg_par=1.0, light=DAY, grade="warm", bloom=0.5, fade_in=0.4,
             sun=(1000, 300, 900, (0.08, 0.06, 0.03)))

    # B: the two: "Your house needs a wife. And your girl needs a mother." "Maybe… you are right."
    durB = AU.WEDDING - AU.PROPOSE
    LBm = L(AU.PROPOSE, "p1s7b"); LBf = L(AU.PROPOSE, "p1s7c")
    bgB = zoomed("yard_day", lambda: mbg.yard("day"), 380, 900, 1.6, 6)
    fx2, fyn2, fs2 = 370, 930, 0.84
    mx2, myn2, ms2 = 730, 610, 0.84

    def midB(t):
        jar = (mx2 - 210, myn2 + 300)
        mq = tp(LBm, t, 92, turn=-0.35, gx=-0.8, gy=0.45, smile=0.8, brow=0.4, tilt=-4,
                armR=("to",) + neck_ik(MOLLA_BAJI, mx2, myn2, ms2, jar[0] - 10, jar[1] + 10)[1:3] + (-165, 335),     # the elbow at her side, clear of his face
                armL=neck_ik(MOLLA_BAJI, mx2, myn2, ms2, jar[0] + 48, jar[1] + 20, down="auto"), wind=0.1)
        lookdown = ease((t - 3.0) / 0.4)
        fq = tp(LBf, t, 93, turn=0.3, gx=0.7 - 0.6 * lookdown, gy=-0.4 + 1.0 * lookdown, sad=0.7, brow=0.3, legs="sit",
                armR="relaxed", armL="relaxed", nod=6 * lookdown, wind=0.1)
        return at_neck(FATHER, fq, t, fx2, fyn2, fs2) + at_neck(MOLLA_BAJI, mq, t, mx2, myn2, ms2) + honey_jar(jar[0] + 18, jar[1] + 52, ms2 * 0.95)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 540, 860, durB), light=DAY, grade="warm", bloom=0.5)

    # C: the wedding in the courtyard at dusk, strings of lamps; the girl alone by the pomegranate tree (narration)
    durC = AU.GLOW - AU.WEDDING
    camC = cam_push(1.17, 1.2, 540, LIFT, durC)
    guests = bgs.cached("mp_guests", lambda: back_heads(31, 9, 1830, 0.55, col="#20101a", blur=4))

    def midC(t):
        o = ""
        for S, x, feet, s, kw in ((FATHER, 470, 1300, 0.38, dict(turn=0.2, gx=0.4, smile=0.3)),
                                   (MOLLA_BAJI_BRIDE, 600, 1300, 0.38, dict(turn=-0.2, gx=-0.3, smile=0.9)),
                                   (STEPSISTER, 700, 1318, 0.38, dict(turn=-0.3, gx=-0.6, smile=0.8, brow=0.4))):
            o += at_feet(S, P(armR="relaxed", armL="relaxed", wind=0.2, blink=blink_at(t, x), **kw), t, x, feet, s)
        gq = P(turn=0.45, gx=0.9, gy=0.1, sad=0.8, brow=0.4, armR="hold_bread", armL="hold_bread", wind=0.2, blink=blink_at(t, 7))
        o += at_feet(GIRL, gq, t, 165, 1330, 0.39)
        return o
    C = Shot(durC, yard("dusk", lamps=True), midC, fg=guests, cam=camC, bg_par=1.0, light=DUSK_L, grade="fire", bloom=0.8, fade_out=0.5,
             fx=[Motes(40, 71, (255, 210, 150), (0, 400, W, 1200), (4, -6), amax=80)])

    # D: night, forty days later: light under the storeroom door; the girl comes with a lantern and opens it (narration)
    durD = AU.COW_T - AU.GLOW
    camD = cam_push(1.22, 1.3, 760, LIFT, durD)
    shut = yard("night", glow=1.0)
    opened = yard("night", door_open=True, glow=1.0)
    sx0, sy0, sx1, sy1 = mbg.STORE_DOOR
    door_t = AU.DOOR_T - AU.GLOW

    def bgD(t):
        return opened if t >= door_t else shut

    def midD(t):
        u = ease((t - 0.6) / 2.6)
        x = lerp(640, 790, u); feet = lerp(1250, 1236, u); s = 0.355
        yn = feet_neck(GIRL, feet, s)
        reach = ease((t - 3.0) / 0.4)
        k = ease((t - door_t) / 0.9)
        gq = P(turn=0.45 - 0.2 * k, gx=0.85, gy=0.0, brow=0.4 + 0.5 * k, mouth_o=0.4 * k, legs="walk" if 0.6 < t < 3.2 else "stand", phase=t * 5.5,
               armR="hold_lantern", propR="lantern",
               armL=neck_ik(GIRL, x, yn, s, sx0 + 30, (sy0 + sy1) / 2, down=True) if (reach > 0.5 and k < 0.6) else "relaxed", wind=0.2)
        o = at_feet(GIRL, gq, t, x, feet, s)
        if t >= door_t:
            o = door_leaf(sx0, sy0, sx1, sy1, k) + o
        return o

    def doorglow(t):
        k = ease((t - door_t) / 0.9)
        return cam_xy(camD, t, (sx0 + sx1) / 2, sy1 - 120) if k > 0 else None
    D = Shot(durD, bgD, midD, cam=camD, bg_par=1.0, light=NIGHT_L, grade="night", bloom=0.9, fade_in=0.4,
             fx=[Glow(doorglow, 330, (255, 210, 120), 0.75), Glow(lambda t: cam_xy(camD, t, (sx0 + sx1) / 2, sy1 - 4), 150, (255, 210, 120), 0.4)])

    # E: inside: the jar shines and its lid trembles; a flash; a yellow cow stands by the jar and turns to the girl
    durE = AU.FACE - AU.COW_T
    camE = cam_push(1.2, 1.24, 540, LIFT, durE)
    flash_t = AU.FLASH_T - AU.COW_T
    gx_, gft, gs = 170, 1478, 0.55
    gyn = feet_neck(GIRL, gft, gs)
    lamp_hand = (gx_ + 80, gyn + 90)
    cow_x, cow_feet, cow_s = 700, 1352, 1.25

    def midE(t):
        o = ""
        if t < flash_t:
            j = ease(t / 0.4) * (3 + 3 * math.sin(t * 40))
            o += mbg.jar_lid_svg(JAR_X + j * 0.6, MOUTH_Y - 6 - abs(j), JAR_H * 0.24 + 26, tilt=j * 1.5)
        else:
            u = t - flash_t
            look = ease((u - 0.9) / 0.6)
            blink = 1.0 if 1.9 < u < 2.1 else 0.0
            o += mbg.jar_lid_svg(JAR_X + 250, 1350, JAR_H * 0.24 + 26, tilt=78)
            o += (f'<g transform="translate({cow_x},{cow_feet}) scale({cow_s})">' +
                  ycow(t, look=look, blink=blink, gx=-0.6, glow=max(0.25, 1 - u / 1.5), ear=0.4) + '</g>')
        gasp = ease((t - flash_t - 0.2) / 0.3)
        gq = P(turn=0.45, gx=0.85, gy=0.1, brow=0.3 + 0.7 * gasp, mouth_o=0.5 * gasp, furrow=-0.5 * gasp,
               armR=neck_ik(GIRL, gx_, gyn, gs, *lamp_hand), propR="lantern", armL="chest" if gasp > 0.5 else "relaxed", wind=0.1,
               blink=blink_at(t, 9))
        o += at_neck(GIRL, gq, t, gx_, gyn, gs)
        return o

    def jarglow(t):
        return cam_xy(camE, t, JAR_X, MOUTH_Y + 10) if t < flash_t + 0.6 else None
    E = Shot(durE, store("moon", lid=False), midE, cam=camE, bg_par=1.0,
             light=dict(ambient=(0.98, 0.92, 0.84), rim=(6, -2), rim_col=(1.0, 0.86, 0.5), rim_str=0.8, ramp=(0, W, 0.86, 1.08)),
             grade="fire", bloom=0.9,
             fx=[Glow(jarglow, 300, (255, 216, 120), 0.6), Glow(lambda t: cam_xy(camE, t, gx_ + 80, gyn + 190), 200, (255, 190, 110), 0.4),
                 Motes(60, 81, (255, 226, 150), (250, 700, 1000, 1400), (0, -22), (1.5, 3.4), 150), flash(flash_t, 0.8)])

    # F: the cow's face: her mother's eyes, a slow blink
    durF = AU.GIRL_SEES - AU.FACE
    bgF = zoomed("store_moon_0", lambda: mbg.storeroom("moon", False), 640, 900, 1.6, 10)

    def midF(t):
        bl = max(0.0, 1 - abs(t - 1.5) / 0.22) if 1.28 < t < 1.72 else 0.0
        return f'<g transform="translate(540,800) scale(0.95)">' + cow_face(t, blink=min(1.0, bl * 1.2), gx=-0.35, gy=0.1, sad=0.4, glow=0.6) + '</g>'
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.05, 540, 800, durF), light=dict(rim=(-5, -2), rim_col=(1.0, 0.9, 0.6), rim_str=0.6,
                                                                                    ramp=(0, W, 1.02, 0.9)), grade="warm", bloom=0.7,
             fx=[Motes(40, 82, (255, 226, 150), (100, 300, 980, 1300), (0, -18), (1.5, 3.2), 140)])

    # G: the girl close: "Those eyes… Mother? Is that you?"
    durG = AU.TEAR - AU.GIRL_SEES
    LG = L(AU.GIRL_SEES, "p1s7f")
    bgG = zoomed("store_moon_0", lambda: mbg.storeroom("moon", False), 260, 900, 1.6, 10)

    def midG(t):
        q = tp(LG, t, 95, turn=0.3, gx=0.75, gy=0.0, sad=0.7, brow=0.8, furrow=-0.4, smile=0.15 * ease((t - 2.6) / 0.6),
               armR=neck_ik(GIRL, 540, 1070, 1.3, 350, 1150, down=True), propR="lantern", armL="relaxed", wind=0.05)
        return at_neck(GIRL, q, t, 540, 1070, 1.3)
    G = Shot(durG, bgG, midG, cam=cam_push(1.0, 1.05, 540, 860, durG),
             light=dict(rim=(6, -2), rim_col=(1.0, 0.86, 0.5), rim_str=0.85, ramp=(0, W, 0.86, 1.12), ambient=(0.92, 0.9, 0.98)),
             grade="warm", bloom=0.7, fx=[Glow(lambda t: (330, 1160), 240, (255, 190, 110), 0.4)])

    # H: the cow close: a tear rolls down; she blinks slowly (the end card comes on this picture)
    durH = AU.TOTAL - AU.TEAR

    def midH(t):
        bl = max(0.0, 1 - abs(t - 2.9) / 0.3) if 2.6 < t < 3.2 else 0.0
        return (f'<g transform="translate(540,{820 + 6 * math.sin(t * 0.8):.1f}) scale(1.08)">' +
                cow_face(t, blink=min(1.0, bl * 1.3), gx=-0.2, gy=0.15, sad=0.7, tear=ease((t - 0.4) / 2.2), glow=0.7) + '</g>')
    H = Shot(durH, bgF, midH, cam=cam_push(1.0, 1.06, 540, 800, durH), light=dict(rim=(-5, -2), rim_col=(1.0, 0.9, 0.6), rim_str=0.6),
             grade="warm", bloom=0.7, fade_out=1.0, fx=[Motes(40, 83, (255, 226, 150), (100, 300, 980, 1300), (0, -16), (1.5, 3.2), 130)])
    return [A, B, C, D, E, F, G, H]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7}
