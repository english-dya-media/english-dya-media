"""Part 7 · Bisotun — 2D cartoon. Timing matches khosrow/p07_audio.py
(scene starts s1 0, s2 6.2, s3 10.8, s4 62.4, s5 86.0, s6 118.2; end card 131.6; total 136.8).
New here: Bisotun by day and at dusk (kbg.bisotun("day"/"dusk"): the dressed panel BIS_PANEL left smooth for a relief), the whole mountain
from the plain (kbg.bis_mountain: the road Farhad cuts across its face is drawn here by road_svg along BISM_ROAD, his carved niche at
BISM_NICHE), the path along a ridge at sunset for silhouettes (kbg.bis_ridge_dusk, ridge_y), and the carved wall (kbg.relief_wall). The
reliefs are made from the rig itself: relief_mult() turns any cast SVG into a carving (the figure raised a little from the stone, lit from
the upper left, its outlines cut as grooves) and carve() multiplies it into a background. Shirin's horse slips on the ledge (stumbling())
and Farhad carries horse and rider on his shoulders, seen as a silhouette against the sunset (carry_body). Nothing hurts anybody."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, Ctx, FEET, OUT
from stage import at_neck, at_feet, rider, Glow
import bgs, zbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, hand_at, feet_ik, body_xy, birds, silhouettes, SoftLight, Sparks, NIGHTM
from p02_scenes import kbgc, shadow, shirin_close, shabdiz, SHABDIZ, KHOSROW_HORSE, KHOSROW_FAR, mounted2
from p04_scenes import khosrow_close, khosrow_on_throne, hall_night, hall_night_blur, HALLN, HALLDAY, SUNBEAM
from p06_scenes import farhad_close, farhad_strike_q, pick_tip, pick_on_shoulder, partial, path_d, Glints
import p07_audio as AU

DAYB = dict(rim=(-5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 1.05, 0.93), ambient=(1.0, 0.98, 0.95))      # Bisotun by day: the sun at the upper left
SUN_B = (230, 330, 900, (0.08, 0.07, 0.04))
DUSKB = dict(rim=(-5, -2), rim_col=(1.0, 0.7, 0.5), rim_str=0.95, ramp=(0, W, 1.06, 0.86), ambient=(0.92, 0.8, 0.82))
SUN_DUSKB = (200, 1060, 900, (0.14, 0.07, 0.04))
DAWNM = dict(rim=(-5, -2), rim_col=(1.0, 0.8, 0.65), rim_str=0.9, ramp=(0, W, 1.04, 0.9), ambient=(0.96, 0.9, 0.94))
SUN_DAWNM = (200, 1110, 900, (0.12, 0.08, 0.05))
DAYM = dict(rim=(-5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 1.04, 0.94), ambient=(1.0, 0.98, 0.95))
SUN_M = (170, 300, 900, (0.08, 0.07, 0.04))
WALLL = dict(rim=(-5, -2), rim_col=(1.0, 0.92, 0.75), rim_str=0.9, ramp=(0, W, 1.05, 0.92), ambient=(1.0, 0.97, 0.92))   # the carved wall
SUN_WALL = (120, 200, 1000, (0.09, 0.07, 0.04))
THRONE = (500, 1040, 1.25)          # Khosrow close on his throne (neck x, y, scale) over zbg.palace_hall_close
FH_AT = (840, 1440, 0.4)            # Farhad standing before the throne in zbg.palace_hall (feet x, y, scale)


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- backgrounds
def hall_bg(blur=0):
    return kbgc("palace_hall", zbg.palace_hall, blur)


def hall_close():
    return kbgc("palace_hall_close", zbg.palace_hall_close)


def ledge(pal="day", blur=0):
    return kbgc(f"bisotun_{pal}", lambda: kbg.bisotun(pal), blur)


def mountain(pal="day"):
    return kbgc(f"bis_mountain_{pal}", lambda: kbg.bis_mountain(pal))


# ---------------------------------------------------------------- reliefs carved from the rig
def _blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def relief_mult(body, w=W, h=H, d=4, blur=2.0, hi_k=0.36, lo_k=0.5):
    """a multiplier map (h x w) that carves the figures drawn by the SVG body into stone: the figure raised a little (its upper-left edges
    catch the light, it casts a shadow to the lower right), its colours kept only as soft tone, its thin dark outlines cut as grooves"""
    a = np.asarray(svg_render(body, w, h), np.float32) / 255
    A = a[..., 3]
    lum = 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
    shade = 1.0 + 0.24 * (lum - 0.55) + 0.03
    D = ((lum < 0.25) & (A > 0.5)).astype(np.uint8) * 255
    Dimg = Image.fromarray(D)
    opened = np.asarray(Dimg.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5)), np.float32) / 255
    thin = _blur(np.clip(D / 255 - opened, 0, 1), 0.7)
    Ab = _blur(A, blur)
    ul = np.zeros_like(Ab)
    ul[d:, d:] = Ab[:-d, :-d]                       # the value at the upper-left neighbour
    hi = np.clip(Ab - ul, 0, 1)                     # inside, along the upper-left edges: lit
    lo = np.clip(ul - Ab, 0, 1)                     # outside, past the lower-right edges: in shadow
    M = 1 + A * (shade - 1) - 0.34 * A * thin + hi_k * hi - lo_k * lo
    return np.clip(M, 0.35, 1.6).astype(np.float32)


def carve(img, M, x0=0, y0=0):
    """multiply the carving map M into img (RGBA) with its top-left corner at (x0, y0)"""
    a = np.asarray(img.convert("RGB"), np.float32)
    h, w = M.shape
    a[y0:y0 + h, x0:x0 + w] *= M[..., None]
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    return out


STONE_Q = dict(blink=0.0, wind=0.0, breathe=0.0, mouth_o=0.0)


def shirin_carved(x, y, s, flip=False):
    """Shirin standing as Farhad carved her: hands at her heart, a gentle smile, looking a little to the side"""
    q = P(turn=-0.2, gx=-0.45, gy=0.05, smile=0.35, brow=0.35, furrow=-0.2, armL="chest", armR="relaxed", **STONE_Q)
    return at_feet(SHIRIN, q, 0.0, x, y, s, flip=flip)


def khosrow_carved(x, y, s):
    """Khosrow on his horse, as in the old rock reliefs: the horse standing, the rider upright, a hand forward"""
    q = P(turn=0.3, gx=0.6, gy=0.0, brow=0.3, furrow=0.3, armL="forward", armR="forward", **STONE_Q)
    return mounted2(KHOSROW_KING, q, 0.0, x, y, s, far_col=KHOSROW_FAR, **KHOSROW_HORSE)


def wall_carved():
    """the carved wall (kbg.relief_wall, 2000 wide): Khosrow on his horse in the left niche, Shirin in the right one"""
    def build():
        wall = bgs.cached("kh_relief_wall", kbg.relief_wall)
        M1 = relief_mult(khosrow_carved(560, 1185, 1.06), kbg.RELIEF_W, H, d=5)
        M2 = relief_mult(shirin_carved(1480, 1195, 0.56), kbg.RELIEF_W, H, d=5)
        return carve(wall, M1 * M2)
    return bgs.cached("kh_relief_wall_carved", build)


BUST = (720, 830, 1.12)             # Shirin's carved bust in relief_bust() (neck x, y, scale)


def relief_bust():
    """close on the carved Shirin: her head and shoulders big in the stone at the right (for Farhad touching her face)"""
    def build():
        wall = bgs.cached("kh_relief_wall", kbg.relief_wall).crop((900, 0, 900 + W, H))
        q = P(turn=-0.25, gx=-0.55, gy=0.0, smile=0.35, brow=0.35, furrow=-0.2, armL="chest", armR="relaxed", **STONE_Q)
        M = relief_mult(at_neck(SHIRIN, q, 0.0, *BUST), d=7, blur=2.6, hi_k=0.4, lo_k=0.55)
        return carve(wall, M)
    return bgs.cached("kh_relief_bust", build)


def ledge_carved(pal="day", blur=0):
    """the ledge with Shirin carved on the dressed panel (after Farhad's months of work)"""
    def build():
        base = ledge(pal)
        x0, y0, x1, y1 = kbg.BIS_PANEL
        M = relief_mult(shirin_carved((x0 + x1) / 2 + 6, y1 - 20, 0.31), d=3, blur=1.6)
        return carve(base, M)
    return kbgc(f"bisotun_{pal}_carved", build, blur)


def niche_mult():
    """the small niche of the reliefs on the great face (kbg.BISM_NICHE), seen from the plain: a recess with a tiny Shirin in it"""
    x0, y0, x1, y1 = kbg.BISM_NICHE
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    rx = (x1 - x0) / 2
    d.rectangle((x0, y0 + rx * 0.5, x1, y1), fill=255)
    d.ellipse((x0, y0, x1, y0 + rx), fill=255)
    M_ = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    dd = 4
    ul = np.zeros_like(M_); ul[dd:, dd:] = M_[:-dd, :-dd]
    rec = 1 + 0.10 * M_ - 0.35 * np.clip(M_ - ul, 0, 1) + 0.25 * np.clip(ul - M_, 0, 1) * 0
    lr = np.zeros_like(M_); lr[:-dd, :-dd] = M_[dd:, dd:]
    rec = rec + 0.25 * np.clip(M_ - lr, 0, 1)
    fig = relief_mult(shirin_carved((x0 + x1) / 2, y1 - 6, 0.088), d=2, blur=1.0, hi_k=0.4, lo_k=0.45)
    return (rec * fig).astype(np.float32)


def mountain_carved(pal):
    return kbgc(f"bis_mountain_{pal}_carved", lambda: carve(mountain(pal), niche_mult()))


# ---------------------------------------------------------------- the road across the great face
ROADC = {"day": ((244, 224, 184), (150, 112, 78), (255, 242, 212), (176, 140, 100)),       # floor, cut wall, lit rim, rubble
         "night": ((128, 132, 158), (40, 40, 54), (168, 176, 214), (70, 72, 92))}


def _mix(c0, c1, a):
    return "#%02x%02x%02x" % tuple(int(lerp(x, y, a)) for x, y in zip(c0, c1))


def road_svg(u, night=0.0, t=0.0):
    """the road cut into the face along kbg.BISM_ROAD up to the fraction u: the cut wall in shadow above it with a lit rim where it meets
    the face, the pale floor, rubble fallen below; night 0..1 turns the colours to moonlight"""
    if u <= 0.004:
        return ""
    floor, wall, rim, rub = (_mix(ROADC["day"][k], ROADC["night"][k], night) for k in range(4))
    pts = partial(kbg.BISM_ROAD, u)
    top = [(x, y - 17) for x, y in pts]
    poly = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts + top[::-1]) + " Z"
    o = (f'<path d="{poly}" fill="{wall}"/>'
         f'<path d="{path_d(top)}" stroke="{rim}" stroke-width="2.5" fill="none" opacity="0.8"/>'
         f'<path d="{path_d(pts)}" stroke="{floor}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    r = random.Random(7400)
    for k in range(int(80 * u)):                                         # rubble fallen below the road
        v = r.uniform(0, u)
        x, y = partial(kbg.BISM_ROAD, v)[-1]
        x += r.uniform(-6, 6); y += r.uniform(8, 26 + 34 * r.random())
        rr = r.uniform(1.6, 4.2)
        o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rr:.1f}" ry="{rr * 0.7:.1f}" fill="{rub}" opacity="0.85"/>'
    ex, ey = pts[-1]
    o += f'<path d="M {ex - 2:.1f} {ey - 17:.1f} L {ex + 4:.1f} {ey - 17:.1f} L {ex + 4:.1f} {ey + 3:.1f} L {ex - 2:.1f} {ey + 3:.1f} Z" fill="{wall}"/>'
    return o


def road_fx(cam, u, night=lambda t: 0.0):
    """a pre_fx drawing the road under the camera cam (use bg_par 1.0)"""
    def fx(im, t):
        body = road_svg(u(t), night(t), t)
        if body:
            im.alpha_composite(svg_render(cam_svg(cam, t, body)))
    return fx


def road_end(u):
    return partial(kbg.BISM_ROAD, u)[-1]


# ---------------------------------------------------------------- people
def khosrow_seated_close(t, lines, seed, **kw):
    base = dict(legs="sit", cloak_len=0.6, turn=0.25, gx=0.6, gy=0.0, brow=0.3, furrow=0.4, smile=0.0, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return at_neck(KHOSROW_KING, tp(list(lines), t, seed, **base), t, *THRONE)


def farhad_hall_close(t, lines, seed, **kw):
    base = dict(turn=-0.3, gx=-0.65, gy=-0.05, smile=0.1, brow=0.45, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return farhad_close(t, lines, seed, x=590, y=1010, s=0.92, **base)


def farhad_standing(t, seed, lines=(), **kw):
    """Farhad before the throne, facing the king at the left"""
    base = dict(turn=-0.4, gx=-0.7, gy=-0.1, brow=0.45, furrow=0.0, smile=0.05, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    q = tp(list(lines), t, seed, **base) if lines else P(blink=blink_at(t, seed), breathe=math.sin(t * 2), **base)
    x, y, s = FH_AT
    return shadow(x, y, s, col="#3a2a1a", a=0.2) + at_feet(FARHAD, q, t, x, y, s)


def court_left(t, seed=40):
    o = ""
    for k, (S_, x, y, s) in enumerate(((COURTIER, 70, 1420, 0.38), (GUARD, 190, 1462, 0.4), (COURTIER, 300, 1396, 0.35))):
        q = P(turn=0.45, gx=0.8, gy=-0.2, furrow=0.2, armL="chest" if S_ is COURTIER else "relaxed", armR="relaxed",
              propR="spear" if S_ is GUARD else None, blink=blink_at(t, seed + k), breathe=math.sin(t * 2 + k))
        if S_ is GUARD:
            q["armR"] = ("ik", -150, 260)
        o += at_feet(S_, q, t, x, y, s)
    return o


def gold_casket(x, y, s=1.0):
    """an open casket heaped with gold coins; (x, y) the middle of its bottom edge"""
    r = random.Random(77)
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.4f})">'
    o += (f'<path d="M -122 -112 C -112 -200, 112 -200, 122 -112 Z" fill="#5a3016" stroke="{OUT}" stroke-width="6"/>'
          f'<path d="M -100 -128 C -90 -182, 90 -182, 100 -128" stroke="#c9a24a" stroke-width="10" fill="none"/>')
    for k in range(34):
        cx = r.uniform(-105, 105); cy = -112 - r.uniform(0, 46) * (1 - (abs(cx) / 120) ** 2)
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="17" ry="7.5" fill="{r.choice(("#f2cc54", "#e8bc40", "#ffe08a"))}" stroke="#7a5418" stroke-width="2.4"/>'
    o += (f'<rect x="-132" y="-114" width="264" height="114" rx="10" fill="#7a4420" stroke="{OUT}" stroke-width="6"/>'
          f'<path d="M -132 -80 L 132 -80 M -132 -30 L 132 -30" stroke="#c9a24a" stroke-width="9"/>'
          f'<rect x="-20" y="-96" width="40" height="46" rx="6" fill="#e0b040" stroke="{OUT}" stroke-width="4"/>'
          f'<circle cx="0" cy="-76" r="6" fill="{OUT}"/>')
    return o + '</g>'


GIVE_L, GIVE_R = ("ik", 80, 190, "down"), ("ik", -40, 200, "down")    # the courtier holds the casket up in front of his chest


def casket_at(x, y, s):
    """screen point under the casket held by the courtier at_feet(…, x, y, s) with GIVE_L/GIVE_R"""
    a = hand_at(COURTIER, GIVE_L, 1, x, y, s)
    b = hand_at(COURTIER, GIVE_R, -1, x, y, s)
    return (a[0] + b[0]) / 2, max(a[1], b[1]) + 4 * s


def casket_insert(t):
    """close: the courtier's forearms (teal sleeves rising from below the frame) hold out an open casket heaped with gold coins, moving it a
    little forward towards Farhad at the right"""
    from chars import SKINS
    sk = SKINS[COURTIER["skin"]]
    s_ = 1.9
    cx = 520 + 30 * ease(t / 1.4)
    cy = 1040 + 6 * math.sin(t * 1.7)
    o = ""
    for k, (xb, hx) in enumerate(((cx - 330, cx - 120 * s_), (cx + 150, cx + 120 * s_))):
        wx, wy = hx + (-30 if k == 0 else 30), cy + 50
        o += (f'<path d="M {xb - 95:.0f} 1990 L {wx - 62:.0f} {wy:.0f} L {wx + 62:.0f} {wy + 8:.0f} L {xb + 95:.0f} 1990 Z" fill="{COURTIER["col"]}" '
              f'stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
              f'<path d="M {xb - 40:.0f} 1990 L {wx - 20:.0f} {wy + 30:.0f}" stroke="{COURTIER["col2"]}" stroke-width="30" opacity="0.6"/>'
              f'<path d="M {wx - 64:.0f} {wy + 14:.0f} L {wx + 64:.0f} {wy + 24:.0f}" stroke="{COURTIER["cuff"]}" stroke-width="30" stroke-linecap="round"/>')
    o += gold_casket(cx, cy, s_)
    for k, hx in enumerate((cx - 120 * s_, cx + 120 * s_)):                         # the hands under its corners, fingers round its sides
        sgn = -1 if k == 0 else 1
        o += f'<ellipse cx="{hx:.1f}" cy="{cy + 14:.1f}" rx="58" ry="44" fill="{sk[0]}" stroke="{OUT}" stroke-width="5"/>'
        for j in range(3):
            d = f'M {hx + sgn * 30:.1f} {cy - 6 - 26 * j:.1f} q {sgn * 34:.1f} -2 {sgn * 36:.1f} -22'
            o += (f'<path d="{d}" stroke="{OUT}" stroke-width="26" stroke-linecap="round" fill="none"/>'
                  f'<path d="{d}" stroke="{sk[0]}" stroke-width="17" stroke-linecap="round" fill="none"/>')
    return o


# ================================================================ S1 the hook (0-6.2): the questions and answers
def s1():
    LA = L(0.0, "p7s3d")
    A = Shot(2.6, hall_close(), lambda t: khosrow_seated_close(t, LA, 11, gx=0.65, gy=0.0, brow=0.0, furrow=0.9, smile=-0.1),
             cam=cam_push(1.0, 1.04, 520, 860, 2.6), light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_in=0.4)
    LB = L(AU.HOOK_F, "p7s3e")
    B = Shot(3.6, hall_bg(8), lambda t: farhad_hall_close(t, LB, 12, smile=0.15 + 0.2 * ease((t - 2.2) / 0.6), brow=0.45),
             cam=cam_push(1.0, 1.05, 560, 860, 3.6), light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_out=0.5)
    return [A, B]


# ================================================================ S2 title (6.2-10.8): Mount Bisotun at dawn
def s2():
    return [Shot(4.6, mountain("dawn"), lambda t: birds(t, 780, 560, n=5, s=0.8), cam=cam_push(1.0, 1.05, 640, 1100, 4.6), light=DAWNM,
                 sun=SUN_DAWNM, bloom=0.7, fade_in=0.4, fade_out=0.5, fx=[Motes(40, 701, (255, 230, 210), (0, 600, W, 1500), (-8, -4), amax=70)])]


# ================================================================ S3 the throne hall (10.8-62.4)
def s3():
    hall = hall_bg()
    hallb = hall_bg(8)
    close = hall_close()
    fade_motes = lambda seed: Motes(40, seed, (255, 240, 210), (200, 300, 900, 1500), (8, 14), amax=60)

    # A: Farhad walks in before the throne (narration)
    def midA(t):
        o = khosrow_on_throne(t, 31, gx=0.55 if t > 1.4 else 0.15, gy=0.1, brow=0.3, furrow=0.5, smile=0.0)
        o += court_left(t)
        u = ease(t / 3.6)
        x = lerp(1200, FH_AT[0], u)
        walking = t < 3.6
        q = P(legs="walk" if walking else "stand", phase=t * 3.6, turn=-0.4, gx=-0.7, gy=-0.1, brow=0.4, furrow=0.1, armL="relaxed", armR="relaxed",
              wind=0.0, blink=blink_at(t, 33), breathe=math.sin(t * 2))
        o += shadow(x, FH_AT[1], FH_AT[2], col="#3a2a1a", a=0.2) + at_feet(FARHAD, q, t, x, FH_AT[1], FH_AT[2])
        return o
    A = Shot(4.8, hall, midA, cam=cam_push(1.0, 1.06, 620, 1000, 4.8), bg_par=1.0, light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_in=0.4,
             fx=[fade_motes(301)])

    # B: Khosrow close, pointing to the gold: "Take this gold, stone-cutter…" — then an insert: the courtier's hands hold out an open casket
    # heaped with gold coins: "…and forget Shirin."
    LB = L(AU.GOLD, "p7s3b")
    B1 = Shot(3.0, close, lambda t: khosrow_seated_close(t, LB, 34, gx=0.65, brow=0.1, furrow=0.7, smile=0.15,
                                                         armL="point" if 0.4 < t < 2.6 else "relaxed"),
              cam=cam_push(1.0, 1.04, 520, 860, 3.0), light=HALLDAY, sun=SUNBEAM, bloom=0.5)
    LB2 = L(AU.GOLD + 3.0, "p7s3b")
    camB2 = cam_push(1.0, 1.06, 560, 900, 2.8)
    B2 = Shot(2.8, hallb, lambda t: casket_insert(t), cam=camB2, light=HALLDAY, sun=SUNBEAM, bloom=0.7,
              fx=[Glints(lambda t: cam_xy(camB2, t, 440 + 30 * ease(t / 1.4), 800), lambda t: 0.6 + 0.4 * math.sin(t * 4)),
                  Glints(lambda t: cam_xy(camB2, t, 640 + 30 * ease(t / 1.4), 780), lambda t: 0.5 + 0.5 * math.sin(t * 5 + 2), r=56)])

    # C: Farhad close, gently raising his open hand: "Keep your gold, my king. My heart is not for sale."
    LC = L(AU.REFUSE, "p7s3c")
    C = Shot(3.8, hallb, lambda t: farhad_hall_close(t, LC, 37, smile=0.1, brow=0.5, furrow=-0.1, sad=0.1,
                                                     armR=("ik", -420, 120, "down") if 0.5 < t < 2.7 else "relaxed", openR=True),
             cam=cam_push(1.0, 1.05, 560, 860, 3.8), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # D: the two of them: "Where are you from?" — "From the land of friendship."
    LDk, LDf = L(AU.QA, "p7s3d"), L(AU.QA, "p7s3e")
    camD = cam_push(1.34, 1.4, 700, 820, 4.2)

    def midD(t):
        o = khosrow_on_throne(t, 38, lines=LDk, gx=0.6, gy=0.05, brow=0.2, furrow=0.7, smile=0.0)
        o += court_left(t, 46)
        o += farhad_standing(t, 39, lines=LDf, smile=0.2, brow=0.5)
        return o
    D = Shot(4.2, hall, midD, cam=camD, bg_par=1.0, light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # E: Khosrow close: "And what do people do there?"
    LE = L(AU.WHAT, "p7s3f")
    E = Shot(2.2, close, lambda t: khosrow_seated_close(t, LE, 40, gx=0.65, brow=0.5, furrow=0.6, smile=0.15, tilt=3),
             cam=cam_push(1.0, 1.03, 520, 860, 2.2), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # F: Farhad close, a sad smile: "They buy sorrow… and pay with their lives."
    LF = L(AU.SORROW, "p7s3g")
    F = Shot(3.8, hallb, lambda t: farhad_hall_close(t, LF, 41, gy=lerp(0.4, -0.05, ease((t - 1.6) / 0.5)), smile=0.2, sad=0.35, brow=0.6, furrow=-0.3),
             cam=cam_push(1.0, 1.05, 560, 860, 3.8), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # G: Khosrow close, jealous: "How much do you love Shirin?"
    LG = L(AU.LOVE, "p7s3h")
    G = Shot(2.3, close, lambda t: khosrow_seated_close(t, LG, 42, gx=0.7, brow=-1.0, furrow=2.2, smile=-0.3),
             cam=cam_push(1.02, 1.06, 520, 860, 2.3), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # H: Farhad close, his hand on his heart, dreaming: "More than my own sweet life."
    LH = L(AU.SWEET, "p7s3i")
    H_ = Shot(2.7, hallb, lambda t: farhad_hall_close(t, LH, 43, gx=-0.5, gy=-0.25, smile=0.45, brow=0.8, furrow=-0.5, armL="chest"),
              cam=cam_push(1.0, 1.05, 560, 860, 2.7), light=HALLDAY, sun=SUNBEAM, bloom=0.6)

    # I: Khosrow close, angry, pointing: "I am the king! Aren't you afraid of me?"
    LI = L(AU.KING, "p7s3j")
    I_ = Shot(3.1, close, lambda t: khosrow_seated_close(t, LI, 44, gx=0.7, gy=-0.05, brow=-1.2, furrow=2.6, smile=-0.4,
                                                         armL="point" if t > 0.3 else "relaxed", nod=-4 * ease(t / 0.4)),
              cam=cam_push(1.0, 1.07, 520, 860, 3.1), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # J: Farhad close, calm and sad: "I'm afraid of only one thing… being far from her."
    LJ = L(AU.AFRAID, "p7s3k")
    J = Shot(3.9, hallb, lambda t: farhad_hall_close(t, LJ, 45, gy=lerp(-0.05, 0.45, ease((t - 1.5) / 0.5)), sad=0.5, smile=0.0, brow=0.7, furrow=-0.4),
             cam=cam_push(1.0, 1.05, 560, 860, 3.9), light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # K: the two of them: "Then do something for me. Cut a road through Mount Bisotun." — "I will… but then you must leave Shirin to me."
    LKk, LKf = L(AU.TASK, "p7s3m"), L(AU.TASK, "p7s3n")
    camK = cam_push(1.22, 1.3, 700, 880, 9.4)

    def midK(t):
        o = khosrow_on_throne(t, 47, lines=LKk, gx=0.6 if t < 5.6 else 0.5, gy=0.05, brow=0.0, furrow=0.9, smile=0.15 if t < 4.0 else -0.1,
                              armL=(lerp(10, 128, ease((t - 2.4) / 0.4)), lerp(18, 4, ease((t - 2.4) / 0.4))) if t < 4.8 else "relaxed")
        o += court_left(t, 49)
        nod_ = 10 * ease((t - 5.8) / 0.3) * (1 - ease((t - 6.3) / 0.3))
        o += farhad_standing(t, 48, lines=LKf, brow=0.5, furrow=0.1, smile=0.05, nod=nod_, gy=-0.15)
        return o
    K = Shot(9.4, hall, midK, cam=camK, bg_par=1.0, light=HALLDAY, sun=SUNBEAM, bloom=0.5)

    # L: Khosrow close: "…Agreed." — then, looking away with a cold smile: "Nobody can cut that mountain."
    LL = L(AU.AGREE, "p7s3o", "p7s3p")

    def midL(t):
        away = ease((t - 1.8) / 0.6)
        return khosrow_seated_close(t, LL, 50, gx=lerp(0.65, -0.5, away), gy=lerp(0.0, 0.25, away), brow=lerp(0.0, -0.5, away), furrow=lerp(1.0, 0.8, away),
                                    smile=lerp(0.0, 0.35, away), turn=lerp(0.25, 0.05, away))
    L_ = Shot(5.6, close, midL, cam=cam_push(1.0, 1.08, 520, 860, 5.6), light=HALLDAY, sun=SUNBEAM, bloom=0.5, fade_out=0.6)
    return [A, B1, B2, C, D, E, F, G, H_, I_, J, K, L_]


# ================================================================ S4 the mountain (62.4-86.0)
LIFTM = (1.12, 1.18, 520, 1900)      # bis_mountain: a zoom about y 1900 lifts the face (and the road) above the subtitles


class SmallSparks(Sparks):
    """Sparks for a far-away figure: a smaller flash and slower, shorter sparks"""
    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        for ts in self.strikes:
            age = t - ts
            if 0 <= age < 0.5:
                x0, y0 = self.pos(ts)
                fl = max(0.0, 1 - age / 0.1)
                if fl > 0:
                    rr = 14 * fl + 5
                    d.ellipse((x0 - rr, y0 - rr, x0 + rr, y0 + rr), fill=(255, 240, 200, int(120 * fl)))
                for (ang, v, sz, life) in self.p:
                    if age < life * 0.7:
                        x = x0 + math.cos(ang) * v * 0.3 * age
                        y = y0 + math.sin(ang) * v * 0.3 * age + 200 * age * age
                        a = int(255 * (1 - age / (life * 0.7)))
                        d.ellipse((x - 1.6, y - 1.6, x + 1.6, y + 1.6), fill=(255, 210, 120, a))


def tiny_farhad(t, x, y, s, strikes=None, walk=False):
    if strikes is not None:
        return at_feet(FARHAD, farhad_strike_q(t, strikes), t, x, y, s)
    q = P(legs="walk" if walk else "stand", phase=t * 4.2, turn=0.4, gx=0.8, armL="relaxed", armR="relaxed", wind=0.5, blink=0.0)
    q.update(pick_on_shoulder())
    return at_feet(FARHAD, q, t, x, y, s)


def s4():
    md = mountain("day")
    # A: Farhad climbs the last of the path to the face, and strikes the first blows
    k0, k1, cx, cy = LIFTM
    camA = cam_push(k0, k1, cx, cy, 4.6)
    path = kbg.BISM_PATH[-3:]
    hitsA = [ts - AU.CLIMB for ts in AU.CLIMB_HITS]

    def midA(t):
        u = ease(t / 2.6)
        if t < 2.7:
            x, y = partial(path, u)[-1]
            return tiny_farhad(t, x, y, 0.066, walk=True)
        x, y = kbg.BISM_ROAD[0]
        return tiny_farhad(t, x - 12, y, 0.066, strikes=hitsA)
    hitA = lambda ts: cam_xy(camA, ts, kbg.BISM_ROAD[0][0] + 8, kbg.BISM_ROAD[0][1] - 40)
    A = Shot(4.6, md, midA, cam=camA, bg_par=1.0, light=DAYM, sun=SUN_M, bloom=0.6, fade_in=0.4,
             fx=[SmallSparks(hitsA, hitA, 71, n=14), Motes(30, 702, (255, 240, 210), (0, 300, W, 1600), (40, -4), amax=60)])

    # B: close on the rock: his pick strikes, sparks fly, the mountain echoes
    strikes = [ts - AU.STRIKE for ts in AU.STRIKES]
    FB = (500, kbg.BIS_LEDGE, 0.4)
    camB = cam_push(1.3, 1.34, 620, 900, 3.2)

    def midB(t):
        x, y, s = FB
        return at_feet(FARHAD, farhad_strike_q(t, strikes), t, x, y, s)
    hitB = lambda ts: cam_xy(camB, ts, *pick_tip(farhad_strike_q(ts, strikes), *FB))
    B = Shot(3.2, ledge("day"), midB, cam=camB, bg_par=1.0, light=DAYB, sun=SUN_B, bloom=0.6,
             fx=[Sparks(strikes, hitB, 72, n=44), Sparks(strikes, hitB, 172, n=30)])

    # C: days and nights: the road grows across the face; the niche of the reliefs is carved; Farhad works at the road's end
    dur_c = AU.RELIEF - AU.MONTAGE
    mn, mdc, mnc = mountain("night"), mountain_carved("day"), mountain_carved("night")
    night = lambda t: 0.5 - 0.5 * math.cos(2 * math.pi * min(1.0, t / dur_c) * 1.5)
    carved = lambda t: ease((t - 1.6) / 2.4)
    roadu = lambda t: lerp(0.1, 0.86, t / dur_c)

    def bgC(t):
        a = night(t)
        base = Image.blend(md, mn, a)
        k = carved(t)
        if k > 0.01:
            base = Image.blend(base, Image.blend(mdc, mnc, a), k)
        return base
    camC = cam_push(1.12, 1.15, 560, 1900, dur_c)
    hitsC = [0.35 + 0.55 * k for k in range(9)]

    def midC(t):
        x, y = road_end(roadu(t))
        return tiny_farhad(t, x - 12, y, 0.066, strikes=hitsC)
    C = Shot(dur_c, bgC, midC, cam=camC, bg_par=1.0, light=DAYM, sun=SUN_M, bloom=0.5,
             pre_fx=[road_fx(camC, roadu, night)],
             fx=[SmallSparks(hitsC, lambda ts: cam_xy(camC, ts, road_end(roadu(ts))[0] + 6, road_end(roadu(ts))[1] - 10), 73, n=10)])

    # D: the carved wall: first Shirin, then the camera moves to Khosrow on his horse (narration)
    wc = wall_carved()
    span = kbg.RELIEF_W - W
    off = lambda t: span * (1 - ease((t - 2.5) / 2.4))

    def bgD(t):
        o = int(off(t))
        return wc.crop((o, 0, o + W, H))
    D = Shot(AU.WAX - AU.RELIEF, bgD, None, light=WALLL, sun=SUN_WALL, bloom=0.5, fade_in=0.3,
             fx=[Motes(50, 703, (255, 236, 200), (0, 200, W, 1500), (10, -6), amax=70),
                 SoftLight(lambda t: (300, 300), 700, lambda t: 0.5, col=(255, 236, 200), a=0.25)])

    # E: Farhad at her carved face, his hand on the stone cheek: "Shirin… for you, this stone is as soft as wax."
    rb = relief_bust()
    LE = L(AU.WAX, "p7s4d")
    FXN, FYN, FSN = 235, 975, 0.92
    cheek = (BUST[0] - 84, BUST[1] - 150)

    def midE(t):
        yf = FYN + FEET * FARHAD["bs"] * FSN
        reach = ease((t - 0.3) / 0.9)
        rest = hand_at(FARHAD, "relaxed", 1, FXN, yf, FSN)
        tgt = (lerp(rest[0], cheek[0], reach), lerp(rest[1], cheek[1], reach))
        q = tp(LE, t, 51, turn=0.35, gx=0.75, gy=-0.15, smile=0.3, sad=0.25, brow=0.7, furrow=-0.4, armL=feet_ik(FARHAD, FXN, yf, FSN, *tgt, down=True),
               openL=True, armR="relaxed", wind=0.2)
        return at_neck(FARHAD, q, t, FXN, FYN, FSN)
    E = Shot(AU.VISIT - AU.WAX, rb, midE, cam=cam_push(1.0, 1.05, 560, 760, AU.VISIT - AU.WAX), light=WALLL, sun=SUN_WALL, bloom=0.6, fade_out=0.5,
             fx=[Motes(30, 704, (255, 236, 200), (0, 200, W, 1500), (10, -6), amax=60)])
    return [A, B, C, D, E]


# ================================================================ S5 Shirin's visit (86.0-118.2)
HS = 0.95                           # Shabdiz on the ledge (horse scale); Farhad beside it at 0.3 (a rider is 0.31 of the horse)
FV = (690, kbg.BIS_LEDGE, 0.3)      # Farhad by the rock face on the ledge


def shirin_rider_q(t, seed, **kw):
    base = dict(turn=0.35, gx=0.7, gy=0.0, brow=0.5, furrow=-0.1, smile=0.4, armL="forward", armR="forward", wind=0.6, blink=blink_at(t, seed))
    base.update(kw)
    return P(**base)


def on_shabdiz_r(S, q, t, x, y, s, gait="walk", seed=0, flip=False):
    rate = {"stand": 0.0, "walk": 4.2, "gallop": 10.5}[gait]
    ph = t * rate + seed
    hb = 6 * math.sin(t * 1.1 + seed)
    return rider(S, q, t, lambda c: shabdiz(c, t + seed, walk=gait != "stand", phase=ph, head_bob=hb), x, y, s, flip=flip)


def stumbling(svg, t, t0, px, py):
    """a rider's group pitching forward over the front hooves (px, py) at t0 (a left-facing horse: the nose dips to the left)"""
    a = ease((t - t0) / 0.32)
    back = ease((t - t0 - 0.9) / 0.6)
    ang = -15 * a + 6 * back
    dy = 10 * a - 4 * back
    return f'<g transform="translate(0,{dy:.1f}) rotate({ang:.2f},{px:.1f},{py:.1f})">{svg}</g>'


class Dust:
    """a puff of dust at pos (screen) at t0"""
    def __init__(self, t0, pos, seed=0, n=14, col=(214, 170, 130)):
        r = random.Random(seed)
        self.t0, self.pos, self.col = t0, pos, col
        self.p = [(r.uniform(-1, 1), r.uniform(-0.8, 0.1), r.uniform(18, 40)) for _ in range(n)]

    def __call__(self, im, t):
        age = t - self.t0
        if not (0 <= age < 1.8):
            return
        x0, y0 = self.pos
        d = ImageDraw.Draw(im, "RGBA")
        for vx, vy, rr in self.p:
            x = x0 + vx * 120 * age ** 0.6; y = y0 + vy * 70 * age ** 0.6
            R = rr * (0.6 + age)
            d.ellipse((x - R, y - R * 0.7, x + R, y + R * 0.7), fill=self.col + (int(90 * (1 - age / 1.8)),))


class Pebbles:
    """small stones knocked off the ledge's edge, falling away"""
    def __init__(self, t0, pos, seed=0, n=10, col=(70, 44, 36)):
        r = random.Random(seed)
        self.t0, self.pos, self.col = t0, pos, col
        self.p = [(r.uniform(-60, 40), r.uniform(-80, 40), r.uniform(3, 7), r.uniform(0, 0.4)) for _ in range(n)]

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        x0, y0 = self.pos
        for vx, vy, rr, dl in self.p:
            age = t - self.t0 - dl
            if 0 <= age < 1.4:
                x = x0 + vx * age; y = y0 + vy * age + 900 * age * age
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=self.col + (230,))


def carry_body(t, x):
    """Farhad walking to the left with Shirin's horse held up over his head, the horse's legs folded, Shirin in the saddle (for the
    sunset silhouette); his feet on the ridge at ridge_y(x)"""
    y = kbg.ridge_y(x)
    s = 0.2
    bs = FARHAD["bs"]
    aL, aR = ("ik", 250, -260), ("ik", -240, -250)
    q = P(legs="walk", phase=t * 3.0, turn=-0.25, gx=-0.5, armL=aL, armR=aR, wind=0.7, blink=0.0)
    o = at_feet(FARHAD, q, t, x, y, s)
    hs = s * 3.0
    head_top = y - s * bs * (FEET + 330)
    hy = head_top + 252 * hs
    bob = 3 * math.sin(t * 6.4)

    def horse_fn(c):
        clip = '<clipPath id="hcl"><rect x="-460" y="-900" width="940" height="712"/></clipPath>'
        legs = "".join(f'<path d="M {lx} -200 L {lx + 64} -150 L {lx + 20} -112" stroke="#000" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                       for lx in (-128, -96, 146, 176))
        return clip + f'<g clip-path="url(#hcl)">{shabdiz(c, t, head_bob=4 * math.sin(t * 2), head_down=0.15)}</g>' + legs
    sq = P(turn=-0.3, gx=-0.6, gy=0.1, armL="relaxed", armR="relaxed", wind=0.9, blink=0.0)
    return o + rider(SHIRIN, sq, t, horse_fn, x + 10 * hs, hy + bob, hs, flip=True)


def s5():
    lday = ledge_carved("day")
    lb = ledge_carved("day", 8)
    # A: the ledge by day: Shirin rides up on her black horse; Farhad, working at the face, turns
    LA = None
    camA = cam_push(1.0, 1.06, 470, 1000, 5.0)
    arrive = 3.2

    def midA(t):
        u = ease(min(1.0, t / arrive))
        x = lerp(-280, 240, u)
        gait = "walk" if t < arrive else "stand"
        sq = shirin_rider_q(t, 61, gx=0.75, smile=0.45 * ease((t - 2.6) / 0.6))
        o = shadow(x, kbg.BIS_LEDGE, HS * 0.8, col="#3a2414", a=0.18) + on_shabdiz_r(SHIRIN, sq, t, x, kbg.BIS_LEDGE, HS, gait=gait, seed=1)
        fx_, fy_, fs_ = FV
        turn_ = ease((t - 2.0) / 0.5)
        q = P(turn=lerp(0.4, -0.4, turn_), gx=lerp(0.8, -0.8, turn_), gy=lerp(-0.45, -0.05, turn_), brow=0.6 + 0.4 * turn_, furrow=-0.3, sad=0.3 * (1 - turn_),
              smile=0.2 * (1 - turn_), armR="relaxed", armL="relaxed", propR=("pick", 6), wind=0.5, blink=blink_at(t, 62), breathe=math.sin(t * 2))
        return o + shadow(fx_, fy_, fs_, col="#3a2414", a=0.2) + at_feet(FARHAD, q, t, fx_, fy_, fs_)
    A = Shot(AU.QUEEN - AU.VISIT, lday, midA, cam=camA, bg_par=1.0, light=DAYB, sun=SUN_B, bloom=0.6, fade_in=0.4)

    # B: Farhad close, amazed: "My queen…? Here, on this mountain?"
    LB = L(AU.QUEEN, "p7s5b")
    B = Shot(AU.DRINK - AU.QUEEN, lb, lambda t: farhad_close(t, LB, 63, x=600, turn=-0.3, gx=-0.7, gy=-0.05, brow=1.0, furrow=-0.6,
                                                              smile=0.15 + 0.25 * ease((t - 1.6) / 0.6), wind=0.5),
             cam=cam_push(1.0, 1.05, 560, 860, AU.DRINK - AU.QUEEN), light=DAYB, sun=SUN_B, bloom=0.6)

    # C: Shirin close, holding out a bowl of milk: "You work so hard, Farhad. Drink… it's milk from your channel."
    LC = L(AU.DRINK, "p7s5c")

    def midC(t):
        lean = ease((t - 2.4) / 0.5)
        return shirin_close(t, LC, 64, x=470, y=800, s=1.0, turn=0.25, gx=0.65, gy=0.0, smile=0.45 + 0.1 * lean, brow=0.55, furrow=-0.2,
                            armL="chest", propL="milk_bowl", armR="chest", tilt=4 * lean, nod=5 * lean, wind=0.5)
    C = Shot(AU.SIP - AU.DRINK, lb, midC, cam=cam_push(1.0, 1.05, 520, 860, AU.SIP - AU.DRINK), light=DAYB, sun=SUN_B, bloom=0.6)

    # D: Farhad drinks from the bowl, lowers it, smiles: "No milk was ever so sweet."
    LD = L(AU.SIP, "p7s5d")
    CHEST_R, MOUTH_R = (13, 213), (-30, -70)

    def midD(t):
        up = ease(t / 0.4) * (1 - ease((t - 1.0) / 0.5))
        hx, hy = lerp(CHEST_R[0], MOUTH_R[0], up), lerp(CHEST_R[1], MOUTH_R[1], up)
        return farhad_close(t, LD, 65, x=600, y=920, turn=-0.3, gx=-0.7, gy=-0.05 + 0.25 * up, brow=0.6, furrow=-0.3,
                            smile=0.45 * ease((t - 1.2) / 0.5), blink=0.9 if (0.35 < t < 0.95) else 0.0,
                            armR=("ik", hx, hy, "auto"), propR=("milk_bowl", 28 * up), armL="relaxed", wind=0.5)
    D = Shot(AU.SLIP - AU.SIP, lb, midD, cam=cam_push(1.0, 1.05, 560, 860, AU.SLIP - AU.SIP), light=DAYB, sun=SUN_B, bloom=0.6)

    # E: dusk: Shirin rides down along the ledge; the horse slips; she cries out; Farhad drops his pick and runs to her
    ldk = ledge_carved("dusk")
    camE = cam_push(1.0, 1.04, 470, 1000, AU.CARRY - AU.SLIP)
    t_slip = AU.SLIP_T - AU.SLIP
    LE = L(AU.SLIP, "p7s5f")
    x_stop = 400
    HSE = 0.85                                                     # the horse a little smaller here, so that horse and Farhad both fit
    FE = (840, kbg.BIS_LEDGE, 0.3)                                 # Farhad at the foot of the face, by his carving

    def sx(t):
        return lerp(540, x_stop, min(1.0, t / t_slip))

    def midE(t):
        x = sx(t)
        gait = "walk" if t < t_slip else "stand"
        scared = ease((t - t_slip) / 0.25)
        sq = tp(LE, t, 66, turn=0.35, gx=lerp(0.7, -0.2, scared), gy=0.0, brow=0.4 + 0.6 * scared, furrow=-0.4 * scared, smile=0.2 * (1 - scared),
                armL=(lerp(40, 105, scared), lerp(90, 45, scared)), armR=(lerp(40, 105, scared), lerp(90, 45, scared)),
                openL=scared > 0.5, openR=scared > 0.5, wind=0.7)
        grp = on_shabdiz_r(SHIRIN, sq, t, x, kbg.BIS_LEDGE, HSE, gait=gait, seed=2, flip=True)
        grp = stumbling(grp, t, t_slip, x - 175 * HSE, kbg.BIS_LEDGE)
        fx_, fy_, fs_ = FE
        run = ease((t - t_slip - 1.0) / 0.3)
        alarm = ease((t - t_slip - 0.2) / 0.3)
        q = P(legs="walk" if run > 0 else "stand", phase=t * 7.0, turn=-0.4, gx=-0.85, gy=0.0 if alarm > 0 else -0.1, brow=0.5 + 0.5 * alarm,
              furrow=-0.6 * alarm, mouth_o=0.4 * alarm, smile=0.15 * (1 - alarm), armL="relaxed", armR="relaxed",
              propR=("pick", 6) if run <= 0 else None, wind=0.7, blink=blink_at(t, 67) if alarm <= 0 else 0.0, breathe=math.sin(t * 2))
        fxx = fx_ - 300 * ease((t - t_slip - 1.0) / 1.6)
        return grp + shadow(fxx, fy_, fs_, col="#2a1414", a=0.2) + at_feet(FARHAD, q, t, fxx, fy_, fs_)
    E = Shot(AU.CARRY - AU.SLIP, ldk, midE, cam=camE, bg_par=1.0, light=DUSKB, sun=SUN_DUSKB, bloom=0.7,
             fx=[Dust(t_slip, cam_xy(camE, t_slip, x_stop - 175 * HSE, kbg.BIS_LEDGE - 10), 75),
                 Pebbles(t_slip + 0.05, cam_xy(camE, t_slip, x_stop - 175 * HSE - 20, kbg.BIS_LEDGE + 10), 76)])

    # F: sunset on the ridge: Farhad carries horse and queen on his shoulders, a dark shape against the burning sky (narration)
    rd = kbgc("bis_ridge_dusk", kbg.bis_ridge_dusk)
    dur_f = AU.NIGHT - AU.CARRY
    camF = cam_push(1.14, 1.2, 600, 980, dur_f)
    xF = lambda t: lerp(790, 300, t / dur_f)
    F = Shot(dur_f, rd, None, cam=camF, bloom=0.8, grade="warm", fade_in=0.4, fade_out=0.6,
             fx=[silhouettes(camF, lambda t: carry_body(t, xF(t)), fill=(22, 12, 22), glow=(255, 170, 110), blur=5, ga=0.7),
                 Motes(40, 705, (255, 210, 160), (0, 300, W, 1100), (-30, -4), amax=60)])
    return [A, B, C, D, E, F]


# ================================================================ S6 the king at night (118.2-136.8, end card 131.6)
def s6():
    hn = hall_night()
    hnb = hall_night_blur(8)
    # A: the courtier bends to the king on his throne: "My king, the road through Bisotun grows every day… and the queen goes to see him!"
    LA = L(AU.NIGHT, "p7s6a")

    def midA(t):
        cq = tp(LA, t, 81, turn=-0.35, gx=-0.7, gy=0.1, smile=0.15, brow=0.5, furrow=0.4, nod=8, armL="relaxed", armR="chest", wind=0.0)
        k = ease((t - 3.0) / 0.8)
        return (khosrow_on_throne(t, 82, smile=0.0, gy=0.1, gx=0.45, brow=lerp(0.3, -0.6, k), furrow=lerp(0.4, 1.6, k))
                + at_feet(COURTIER, cq, t, 720, 1190, 0.34))
    A = Shot(AU.LOSE - AU.NIGHT, hn, midA, cam=cam_push(1.0, 1.12, 560, 900, AU.LOSE - AU.NIGHT), bg_par=1.0, light=HALLN, grade="night", bloom=0.6,
             fade_in=0.4)

    # B: Khosrow close, afraid of losing her: "If he finishes that road… I lose Shirin."
    LB = L(AU.LOSE, "p7s6b")
    B = Shot(AU.FALSE - AU.LOSE, hnb, lambda t: khosrow_close(t, LB, 83, gx=0.3 if t < 1.4 else -0.1, gy=0.0 if t < 1.4 else 0.4,
                                                               brow=lerp(0.2, 0.8, ease((t - 1.2) / 0.6)), furrow=lerp(1.6, 0.6, ease((t - 1.2) / 0.6)),
                                                               sad=0.4 * ease((t - 1.2) / 0.6), smile=-0.2, turn=0.15),
             cam=cam_push(1.0, 1.05, 540, 880, AU.FALSE - AU.LOSE), light=HALLN, grade="night", bloom=0.6)

    # C: the courtier close, leaning in, slyly: "There is a way, my king… send him false news."
    LC = L(AU.FALSE, "p7s6c")
    C = Shot(AU.END_CARD - AU.FALSE, hnb, lambda t: at_neck(COURTIER, tp(LC, t, 84, turn=0.3, gx=0.75, gy=-0.1, smile=0.5, furrow=0.8, brow=-0.3,
                                                                            tilt=4, armL="relaxed", armR=("ik", 30, 20, "auto"), openR=True, wind=0.0),
                                                                       t, 560, 980, 1.0),
             cam=cam_push(1.0, 1.06, 540, 860, AU.END_CARD - AU.FALSE), light=HALLN, grade="night", bloom=0.6, fade_out=0.3)

    # D: the end card over Bisotun at night: the road far across the face, the niche carved, the moon
    mnc = mountain_carved("night")
    dur_d = AU.TOTAL - AU.END_CARD
    camD = cam_push(1.0, 1.06, 620, 1000, dur_d)
    D = Shot(dur_d, mnc, None, cam=camD, bg_par=1.0, light=NIGHTM, grade="night", bloom=0.7, fade_in=0.4, fade_out=1.0,
             pre_fx=[road_fx(camD, lambda t: 0.9, lambda t: 1.0)],
             fx=[Glow(lambda t: cam_xy(camD, t, 170, 300), 240, (210, 225, 255), 0.28)])
    return [A, B, C, D]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
