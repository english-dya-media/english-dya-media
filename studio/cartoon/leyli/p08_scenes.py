"""Part 8 · At Her Grave — 2D cartoon. Timing matches leyli/p08_audio.py
(scene starts s1 0, s2 6.6, s3 11.2, s4 43.4, s5 51.0, s6 86.4, s7 110.6, s8 117.0; end card 136.8; total 142.0).
Majnun's death is never shown: he lays his head on Leyli's grave and closes his eyes, the night falls dark, and at dawn his gazelles
stand round the grave and keep watch. Leyli's grave is in her own tribe's burial ground (grave_close mirrored: the palm at the left,
her tribe's tents far away at the right); fallen autumn leaves and red wild flowers on it."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageOps
from film import Shot, W, H, ease, lerp, blink_at, cam_push, Motes, svg_render
from chars import FEET, OUT
from stage import at_neck, at_feet, Glow, glow_img
import bgs, lbg
from cast import *
from p01_scenes import P, tp, bg, cam_xy, seated, birds, SandWind, DUSKL, SUN_DUSK, DAYL, SUN_DAY, groove, name_pos, finger_hand
from p03_scenes import gazelles, seat_shadow, majnun_sit_q
from p05_scenes import seat_ik, feet_ik, gz, walk_shadow, mourner
from p06_scenes import hand_at, tears, majnun_close
from p07_scenes import FallingLeaves, mother_close
import p08_audio as AU

# light for the mirrored burial ground (the sunset, the moon and the sunrise come from the other side than in part 5)
DUSKR = dict(DUSKL, rim=(5, -2), ramp=(0, W, 0.84, 1.06))
SUN_DUSKR = (870, 960, 900, (0.14, 0.07, 0.04))
MOONL = dict(ambient=(0.7, 0.7, 0.84), rim=(-5, -2), rim_col=(0.78, 0.86, 1.0), rim_str=0.8, ramp=(0, W, 1.06, 0.86))
MOON_M = (260, 300)                                         # the moon in the mirrored night picture
TWILIGHTM = dict(ambient=(0.66, 0.64, 0.8), rim=(-5, -2), rim_col=(0.82, 0.84, 1.0), rim_str=0.75, ramp=(0, W, 1.04, 0.9))
DAWNM = dict(rim=(-5, -2), rim_col=(1.0, 0.8, 0.64), rim_str=0.9, ramp=(0, W, 1.05, 0.88), ambient=(0.98, 0.93, 0.95))
SUN_DAWNM = (220, 1000, 900, (0.12, 0.08, 0.05))
DAYM = dict(rim=(-5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 1.05, 0.94), ambient=(1.0, 0.98, 0.95))
SUN_DAYM = (200, 380, 900, (0.08, 0.07, 0.04))
DREAML = dict(ambient=(1.05, 1.01, 0.97), rim=(5, -3), rim_col=(1.0, 0.95, 0.8), rim_str=1.0, ramp=(0, W, 0.98, 1.05))

GZ5 = [(600, 1262, 0.95, 0.2), (175, 1236, 0.74, 0.6)]     # Majnun's gazelles on the dune (as in parts 5-6)
M_AT = (330, 1222, 0.62)                                   # Majnun sitting on the dune
# gazelles at the grave: (x, feet y, scale, face (1: facing left), look, seed); the one at x 700 stands behind the mound
GZ_NIGHT = [(700, 990, 0.5, 1.0, 0.5, 2), (1000, 1056, 0.56, 1.0, 0.2, 1), (88, 1046, 0.54, -1.0, 0.3, 3)]
GZ_DUSK = [(700, 990, 0.5, 1.0, 0.4, 2), (1012, 1054, 0.54, 1.0, 0.2, 1)]
ZAYD_G = (104, 1024, 0.4)                                  # Zayd standing by the palm at the head of the grave
MOTHER_G = (872, 1034, 0.42)                               # Leyli's mother at the foot of the grave


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line that began in the shot before keeps its start (< 0)"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


def grave_bg(pal="dusk", blur=0):
    """Leyli's tribe's burial ground: grave_close() of part 5 mirrored (the palm at the left, the tents far away at the right)"""
    return bg(f"grave_{pal}_m", lambda: ImageOps.mirror(bgs.cached(f"ly_grave_{pal}", lambda: lbg.grave_close(pal))), blur)


class SoftLight:
    """a soft glow round pos(t) as strong as k(t) 0..1 (no flicker)"""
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


# ---------------------------------------------------------------- Leyli's grave
def leyli_decor(u=0.0):
    """fallen autumn leaves on the front of the mound and red wild flowers near the headstone (drawn over lbg.grave_mound(u));
    u 0..1: dusk to night colours"""
    m = lambda a, b: lbg._mix(a, b, u)
    x0, x1, yb, hh = lbg.GRAVE
    r = random.Random(8800)
    o = ""
    for k in range(16):
        v = r.uniform(0.16, 0.86)
        x = x0 + (x1 - x0) * v
        top = yb - hh * max(0.0, 1 - (2 * v - 1) ** 2) ** 0.6
        y = r.uniform(max(top + 14, lbg.GRAVE_FRONT + 10), yb - 14)
        o += lbg.leaf_svg(x, y, r.uniform(0.6, 0.8), r.uniform(0, 360), m(r.choice(lbg.LEAF_COLS), "#505068"))
    hx, hy = lbg.GRAVE_HEAD
    for k, (fx_, fy) in enumerate(((hx + 124, yb - 34), (hx + 152, yb - 20), (hx + 106, yb - 14))):
        o += f'<path d="M {fx_} {fy} q 3 -16 -1 -30" stroke="{m("#4a6a2e", "#28302e")}" stroke-width="3" fill="none"/>'
        cx, cy = fx_ - 1, fy - 32
        for j in range(5):
            a = j * 2 * math.pi / 5 + 0.3 * k
            px, py = cx + 7 * math.cos(a), cy + 7 * math.sin(a)
            o += (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="5.6" ry="3.8" transform="rotate({math.degrees(a):.0f},{px:.1f},{py:.1f})" '
                  f'fill="{m("#c8283a", "#5a3448")}" stroke="{m("#5a0a14", "#2a1a24")}" stroke-width="1"/>')
        o += f'<circle cx="{cx}" cy="{cy}" r="3.6" fill="{m("#f0c040", "#7a7058")}"/>'
    return o


def gz_list(t, items, graze=0.0, ear=0.0, startle=None):
    o = ""
    for (x, y, s, face, look, seed) in sorted(items, key=lambda g: g[1]):
        e = ear
        if startle is not None:
            e = 1.0 if 0.2 < t - startle < 0.9 else 0.0
        o += gz(t + seed * 1.3, x, y, s, face=face, seed=seed, look=look, graze=graze, ear=e)
    return o


def zayd_q(t, lines=(), seed=0, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.25, sad=0.7, brow=0.85, furrow=-0.4, armL="relaxed", armR="relaxed", wind=0.6)
    base.update(kw)
    return tp(list(lines), t, seed, **base)


def zayd_close(t, lines, seed, tear_t=None, x=540, y=960, s=1.0, **kw):
    q = zayd_q(t, lines, seed, **kw)
    o = at_neck(ZAYD, q, t, x, y, s)
    if tear_t is not None:
        o += tears(ZAYD, q, x, y, s, t, tear_t)
    return o


def lantern_pos(S, q, x, y, s):
    """the screen point of the lantern's flame for a person drawn with at_feet holding it in armR ("hold_lantern")"""
    hx, hy = hand_at(S, q["armR"], -1, x, y, s)
    return hx, hy + 70 * s


def at_grave(t, seed, u=0.0, lines=(), mkw=None, gzs=GZ_DUSK, zayd=None, mother=None, startle=None):
    """the grave wide: (behind the mound) Zayd, the gazelles, Leyli's mother; Majnun sitting behind the grave, his hand on the
    headstone (p05_scenes.mourner); the leaves and flowers. zayd/mother: (x, feet y, scale, pose dict) or None"""
    o = ""
    if zayd:
        x, y, s, q = zayd
        o += at_feet(ZAYD, q, t, x, y, s)
    if mother:
        x, y, s, q = mother
        o += at_feet(MOTHER, q, t, x, y, s)
    o += gz_list(t, gzs, startle=startle)
    kw = dict(gx=-0.45, gy=0.45)
    kw.update(mkw or {})
    o += mourner(t, list(lines), seed, u=u, **kw)
    return o + leyli_decor(u)


# ================================================================ S1 the hook (0-6.6): night at Leyli's grave
def s1():
    gn = grave_bg("night")
    camA = cam_push(1.1, 1.17, 540, 900, 3.0)
    LA = L(0.0, "p8s1a")
    A = Shot(3.0, gn, lambda t: at_grave(t, 1, u=1.0, lines=LA, gzs=GZ_NIGHT), cam=camA, bg_par=1.0, light=MOONL, grade="night", bloom=0.6,
             fade_in=0.4, fx=[Glow(lambda t: cam_xy(camA, t, *MOON_M), 200, (210, 225, 255), 0.25)])
    gnb = grave_bg("night", 6)
    LB = L(3.0, "p8s1a")
    camB = cam_push(1.0, 1.05, 540, 880, 3.6)

    def midB(t):
        return majnun_close(t, LB, 2, tear_t=0.4, turn=-0.15, gx=-0.4, gy=0.4, sad=0.75, brow=0.9, furrow=-0.45, smile=0.15, wind=0.5)
    B = Shot(3.6, gnb, midB, cam=camB, light=MOONL, grade="night", bloom=0.5, fade_out=0.6,
             fx=[Glow(lambda t: (230, 330), 260, (210, 225, 255), 0.22)])
    return [A, B]


# ================================================================ S2 title (6.6-11.2): Leyli's grave at dusk, the autumn leaves
def s2():
    gd = grave_bg("dusk")
    TR = "translate(540,1262) translate(-530,-1062)"         # the grave nearer, in the lower third (below the title card's words)

    def mid(t):
        o = birds(t, 960, 430, n=4, s=0.8)
        o += f'<g transform="{TR}">' + lbg.grave_mound(0.0) + leyli_decor(0.0) + "</g>"
        o += gz(t, 1000, 1268, 0.62, face=1.0, look=0.25, graze=0.2 + 0.1 * math.sin(t * 0.8), seed=4)
        return o
    return [Shot(4.6, gd, mid, cam=cam_push(1.0, 1.04, 540, 1100, 4.6), light=DUSKR, sun=SUN_DUSKR, bloom=0.6, fade_in=0.4, fade_out=0.5,
                 fx=[FallingLeaves(18, 801, (0, 250, W, 1900), wind=40)])]


# ================================================================ S3 the news (11.2-43.4)
def s3():
    dd = bg("dunes_day", lambda: lbg.dunes("day"))
    ddb = bg("dunes_day", lambda: lbg.dunes("day"), 6)
    wind = lambda a: SandWind(100, 802 + int(a * 10), (0, 300, W, 1900), (500, 900), strength=lambda t: a)

    # A1: Majnun among his gazelles; Zayd comes slowly over the sand (narration)
    camA1 = cam_push(1.02, 1.0, 560, 1080, 5.6)
    arrive = 3.4

    def midA1(t):
        u = ease(t / arrive)
        o = gazelles(t, GZ5, startle=2.4)
        x, y, s = M_AT
        look = ease((t - 2.8) / 0.6)
        o += seat_shadow(x, y, 170)
        o += seated(MAJNUN, majnun_sit_q(t, 31, look=0.3 + 0.6 * look, gy=0.3 - 0.4 * look, brow=0.4 + 0.4 * look, sad=0.3 * (1 - look),
                                         smile=0.45 * ease((t - 3.6) / 0.6)), t, x, y, s)
        walking = t < arrive
        zx = lerp(1180, 850, u)
        q = P(legs="walk" if walking else "stand", phase=t * 4.0, turn=-0.35, gx=-0.8, gy=0.45 if walking else 0.2, sad=0.75, brow=0.85,
              furrow=-0.3, armL="relaxed", armR="relaxed", wind=0.8, blink=blink_at(t, 32), breathe=math.sin(t * 2))
        return o + walk_shadow(zx, 1330, 0.56, right=True, a=0.2) + at_feet(ZAYD, q, t, zx, 1330, 0.56)
    A1 = Shot(5.6, dd, midA1, cam=camA1, light=DAYL, sun=SUN_DAY, bloom=0.5, fade_in=0.4,
              fx=[SandWind(140, 801, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.3)])

    # A2: Majnun close, glad: "Zayd! My friend! Why is your face so sad?"
    LA2 = L(16.8, "p8s3b")
    camA2 = cam_push(1.0, 1.05, 540, 880, 4.6)

    def midA2(t):
        worry = ease((t - 1.9) / 0.6)
        return majnun_close(t, LA2, 33, turn=0.25, gx=0.6, gy=-0.05, sad=0.55 * worry, brow=0.5 + 0.4 * worry, furrow=-0.3,
                            smile=0.55 * (1 - worry), armR="chest" if t > 2.2 else "relaxed")
    A2 = Shot(4.6, ddb, midA2, cam=camA2, light=DAYL, sun=SUN_DAY, fx=[wind(0.25)])

    # B: Zayd close: "Majnun… I don't know how to tell you this."
    LB = L(21.4, "p8s3c")
    camB = cam_push(1.0, 1.05, 540, 860, 3.6)

    def midB(t):
        up = ease((t - 1.3) / 0.5)
        return zayd_close(t, LB, 34, gy=0.6 - 0.45 * up, gx=-0.3 - 0.3 * up, armR="chest" if t > 1.6 else "relaxed")
    B = Shot(3.6, ddb, midB, cam=camB, light=DAYL, sun=SUN_DAY, fx=[wind(0.25)])

    # C: Majnun close, waiting, afraid of what comes
    camC = cam_push(1.0, 1.03, 540, 880, 1.6)
    C = Shot(1.6, ddb, lambda t: majnun_close(t, [], 35, turn=0.25, gx=0.6, gy=-0.05, sad=0.5, brow=1.0, furrow=-0.2), cam=camC, light=DAYL,
             sun=SUN_DAY, fx=[wind(0.25)])

    # D: Zayd: "Leyli was very sick… and three nights ago, she died."
    LD = L(26.6, "p8s3d")
    camD = cam_push(1.0, 1.06, 540, 860, 4.0)

    def midD(t):
        return zayd_close(t, LD, 36, tear_t=2.0, gx=-0.6, gy=0.3 + 0.2 * ease((t - 2.2) / 0.6), sad=0.85, brow=0.95, armR="chest")
    D = Shot(4.0, ddb, midD, cam=camD, light=DAYL, sun=SUN_DAY, fx=[wind(0.3)])

    # E: Majnun hears it; the wind rises
    camE = cam_push(1.0, 1.08, 540, 880, 2.8)

    def midE(t):
        sh = ease((t - 0.1) / 0.25)
        down = ease((t - 1.1) / 0.9)
        return majnun_close(t, [], 37, tear_t=1.3, turn=0.25, gx=0.6 - 0.4 * down, gy=-0.05 + 0.6 * down, sad=0.3 + 0.6 * down,
                            brow=0.6 + 0.4 * sh, furrow=-0.5, mouth=0.3 * sh * (1 - down))
    E = Shot(2.8, ddb, midE, cam=camE, light=DAYL, sun=SUN_DAY,
             fx=[SandWind(160, 803, (0, 300, W, 1900), (600, 1000), strength=lambda t: 0.3 + 0.5 * ease((t - 0.1) / 0.5))])

    # F: Majnun looks up at the sky: "That night, the moon was so sad… Now I know why."
    LF = L(33.4, "p8s3e")
    camF = cam_push(1.0, 1.06, 540, 880, 6.2)

    def midF(t):
        low = ease((t - 3.6) / 0.7)
        return majnun_close(t, LF, 38, tear_t=0.2, turn=0.15 + 0.1 * low, gx=0.2 + 0.3 * low, gy=-0.75 + 1.05 * low, sad=0.8, brow=0.95, furrow=-0.5,
                            armR="chest" if t > 3.8 else "relaxed")
    F = Shot(6.2, ddb, midF, cam=camF, light=DAYL, sun=SUN_DAY, fx=[wind(0.4)])

    # G: Majnun stands before Zayd: "Take me to her, Zayd. Please." Zayd nods and puts a hand on his shoulder
    LG = L(39.6, "p8s3f")
    camG = cam_push(1.0, 1.04, 540, 1050, 3.8)
    GM, GZD = (360, 1330, 0.58), (748, 1340, 0.58)

    def midG(t):
        mx, my, ms = GM
        zx, zy, zs = GZD
        o = gz(t, 880, 1226, 0.66, face=1.0, look=0.3, seed=1) + gz(t + 2, 150, 1232, 0.64, face=-1.0, look=0.4, seed=2)
        mq = tp(LG, t, 39, turn=0.35, gx=0.75, gy=0.1, sad=0.8, brow=0.95, furrow=-0.4, armL="relaxed", armR="chest" if t > 0.4 else "relaxed",
                wind=0.8)
        nod = ease((t - 2.6) / 0.3) * (1 - ease((t - 3.1) / 0.3))
        reach = ease((t - 2.4) / 0.7)
        shoulder = (mx + ms * 150, my - FEET * ms + ms * 64)
        hand = (lerp(zx - 150, shoulder[0] + 6, reach), lerp(zy - 560, shoulder[1] + 4, reach))
        zq = zayd_q(t, [], 40, turn=-0.35, gx=-0.75, gy=0.2, sad=0.8, armR=feet_ik(ZAYD, zx, zy, zs, *hand, down=True) if reach > 0.01 else "relaxed")
        zq["nod"] += 14 * nod
        return (o + walk_shadow(mx, my, ms, right=True, a=0.18) + walk_shadow(zx, zy, zs, right=True, a=0.18)
                + at_feet(MAJNUN, mq, t, mx, my, ms) + at_feet(ZAYD, zq, t, zx, zy, zs))
    G = Shot(3.8, dd, midG, cam=camG, light=DAYL, sun=SUN_DAY, bloom=0.5, fade_out=0.6,
             fx=[SandWind(160, 804, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.4)])
    return [A1, A2, B, C, D, E, F, G]


# ================================================================ S4 the walk at dusk (43.4-51.0)
def s4():
    dn = bg("dunes_dusk", lambda: lbg.dunes("dusk"))
    cam = cam_push(1.0, 1.04, 560, 1120, 7.6)

    def mid(t):
        o = birds(t, 980, 440, n=5, s=0.8)
        for k, (x0, y, s, ph) in enumerate(((-70, 1262, 0.5, 0.0), (-230, 1246, 0.46, 1.7), (-380, 1232, 0.42, 3.1))):
            o += gz(t + k, x0 + 62 * t, y, s, face=-1.0, walk=True, phase=t * 6.4 + ph, seed=k, look=0.2)
        for S, x0, y, s, ph, seed in ((ZAYD, 400, 1312, 0.5, 0.0, 41), (MAJNUN, 140, 1330, 0.52, 1.6, 42)):
            x = x0 + 60 * t
            q = P(legs="walk", phase=t * 4.2 + ph, turn=0.45, gx=0.8, gy=0.25, sad=0.7, brow=0.8, furrow=-0.3, armL="relaxed", armR="relaxed",
                  wind=0.8, blink=blink_at(t, seed), breathe=math.sin(t * 2 + ph))
            o += walk_shadow(x, y, s, right=False, a=0.2) + at_feet(S, q, t, x, y, s)
        return o
    return [Shot(7.6, dn, mid, cam=cam, light=DUSKL, sun=SUN_DUSK, bloom=0.7, fade_in=0.5, fade_out=0.7,
                 fx=[SandWind(160, 811, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.35),
                     Motes(30, 812, (255, 230, 210), (0, 800, W, 1500), (-8, -4), amax=70)])]


# ================================================================ S5 at the grave at dusk; the promise kept (51.0-86.4)
def zayd_standing(t, seed, **kw):
    x, y, s = ZAYD_G
    q = dict(turn=0.3, gx=0.6, gy=0.6, sad=0.75, brow=0.85, furrow=-0.3, armL="relaxed", armR="chest", wind=0.6, blink=blink_at(t, seed),
             breathe=math.sin(t * 1.6))
    q.update(kw)
    return (x, y, s, P(**q))


def mother_at(t, seed, x=None, walking=False, lines=(), **kw):
    mx, my, ms = MOTHER_G
    x = mx if x is None else x
    q = dict(legs="walk" if walking else "stand", phase=t * 4.2, turn=-0.35, gx=-0.8, gy=0.4, sad=0.75, brow=0.85, furrow=-0.4,
             armR="hold_lantern", propR="lantern", armL="relaxed", wind=0.5)
    q.update(kw)
    return (x, my, ms, tp(list(lines), t, seed, **q))


def s5():
    gd = grave_bg("dusk")
    gdb = grave_bg("dusk", 6)

    # A: the grave at dusk: Majnun sits behind it, his hand on the headstone; Zayd stands by the palm; the gazelles
    camA = cam_push(1.0, 1.06, 540, 960, 4.0)
    A = Shot(4.0, gd, lambda t: at_grave(t, 51, mkw=dict(gy=0.55), zayd=zayd_standing(t, 52)), cam=camA, bg_par=1.0, light=DUSKR,
             sun=SUN_DUSKR, bloom=0.6, fade_in=0.4, fx=[SandWind(120, 851, (0, 700, W, 1300), (400, 800), strength=lambda t: 0.25)])

    # B: Majnun close: "Leyli… why didn't I come sooner?"
    LB = L(55.0, "p8s5a")
    camB = cam_push(1.0, 1.06, 540, 880, 3.8)
    B = Shot(3.8, gdb, lambda t: majnun_close(t, LB, 53, tear_t=0.5, turn=-0.15, gx=-0.4, gy=0.45, sad=0.85, brow=0.95, furrow=-0.5),
             cam=camB, light=DUSKR, sun=SUN_DUSKR, bloom=0.5)

    # C: her mother comes from the tents with a lantern and stops at the foot of the grave: "You must be Majnun. She said you would come."
    LC = L(58.8, "p8s5b")
    camC = cam_push(1.0, 1.05, 560, 960, 5.4)
    walk_in = AU.WALK_IN

    def mother_c(t):
        u = ease(t / walk_in)
        return mother_at(t, 54, x=lerp(1190, MOTHER_G[0], u), walking=t < walk_in, lines=LC, gy=0.3)

    def midC(t):
        look = ease((t - 0.9) / 0.6)
        return at_grave(t, 55, mkw=dict(gx=-0.45 + 1.3 * look, gy=0.45 - 0.4 * look, brow=0.9 + 0.1 * look), zayd=zayd_standing(t, 56, gx=0.8),
                        mother=mother_c(t), startle=0.4)
    lamp = lambda t: cam_xy(camC, t, *lantern_pos(MOTHER, mother_c(t)[3], *mother_c(t)[:3]))
    C = Shot(5.4, gd, midC, cam=camC, bg_par=1.0, light=DUSKR, sun=SUN_DUSKR, bloom=0.6, fx=[Glow(lamp, 150, (255, 190, 110), 0.5)])

    # D: the mother close: "Before she died, she asked me to tell you something." … "She kept her love… to the end."
    LD = L(64.2, "p8s5c", "p8s5d")
    camD = cam_push(1.0, 1.07, 540, 860, 6.6)

    def midD(t):
        return mother_close(t, LD, 57, tear_t=3.6, turn=-0.25, gx=-0.6, gy=0.2 - 0.15 * ease((t - 3.4) / 0.5), sad=0.8, brow=0.9, furrow=-0.4,
                            armR="chest" if t > 3.2 else "relaxed")
    D = Shot(6.6, gdb, midD, cam=camD, light=DUSKR, sun=SUN_DUSKR, bloom=0.5,
             fx=[SoftLight(lambda t: (190, 1500), 520, lambda t: 1.0, col=(255, 180, 100), a=0.35)])

    # F: Majnun close, crying and smiling: "So did I, Leyli… so did I."
    LF = L(70.8, "p8s5e")
    camF = cam_push(1.0, 1.06, 540, 880, 5.0)

    def midF(t):
        down = ease((t - 2.2) / 0.8)
        return majnun_close(t, LF, 58, tear_t=0.1, turn=0.25 - 0.4 * down, gx=0.6 - 1.0 * down, gy=-0.05 + 0.6 * down, sad=0.7, brow=0.95,
                            furrow=-0.5, smile=0.35 * ease((t - 0.3) / 0.8), armR="chest" if t > 1.0 else "relaxed")
    F = Shot(5.0, gdb, midF, cam=camF, light=DUSKR, sun=SUN_DUSKR, bloom=0.5)

    # G: Zayd close: "Come home with me, Majnun. It's getting dark."
    LG = L(75.8, "p8s5f")
    camG = cam_push(1.0, 1.05, 540, 860, 3.2)
    G = Shot(3.2, gdb, lambda t: zayd_close(t, LG, 59, turn=0.25, gx=0.6, gy=0.25, sad=0.7, armR="relaxed", armL="offer" if 0.4 < t < 2.4 else "relaxed",
                                            openL=True), cam=camG, light=DUSKR, sun=SUN_DUSKR, bloom=0.5)

    # H: Majnun close: "Go home, my friend. I'm staying here with her." — and he turns back to the grave
    LH = L(79.0, "p8s5g")
    camH = cam_push(1.0, 1.05, 540, 880, 3.8)

    def midH(t):
        back = ease((t - 2.6) / 0.7)
        return majnun_close(t, LH, 60, turn=-0.25 + 0.1 * back, gx=-0.6 + 0.2 * back, gy=0.0 + 0.55 * back, sad=0.65, brow=0.85, furrow=-0.4,
                            smile=0.3 * (1 - back))
    H = Shot(3.8, gdb, midH, cam=camH, light=DUSKR, sun=SUN_DUSKR, bloom=0.5)

    # I: they leave him: Zayd to the left, the mother back to the tents at the right; the evening darkens
    gn = grave_bg("night")
    camI = cam_push(1.0, 1.04, 540, 960, 3.6)

    def bgI(t):
        return Image.blend(gd, gn, 0.55 * ease((t - 0.4) / 3.0))

    def midI(t):
        u = 0.55 * ease((t - 0.4) / 3.0)
        go = ease((t - 0.2) / 3.2)
        zx = lerp(ZAYD_G[0], -170, go)
        zq = P(legs="walk", phase=t * 4.2, turn=-0.35, gx=-0.7, gy=0.5, sad=0.75, brow=0.85, armL="relaxed", armR="relaxed", wind=0.6,
               blink=blink_at(t, 61), breathe=math.sin(t * 2))
        mx = lerp(MOTHER_G[0], 1200, go)
        return at_grave(t, 62, u=u, mkw=dict(gx=-0.45, gy=0.6), zayd=(zx, ZAYD_G[1], ZAYD_G[2], zq),
                        mother=mother_at(t, 63, x=mx, walking=True, turn=0.35, gx=0.7, gy=0.5))
    def lampI(t):
        go = ease((t - 0.2) / 3.2)
        x, y, s, q = mother_at(t, 63, x=lerp(MOTHER_G[0], 1200, go), walking=True, turn=0.35, gx=0.7, gy=0.5)
        return cam_xy(camI, t, *lantern_pos(MOTHER, q, x, y, s))
    I = Shot(3.6, bgI, midI, cam=camI, bg_par=1.0, light=TWILIGHTM, sun=SUN_DUSKR, grade="night", bloom=0.6, fade_out=0.6,
             fx=[Glow(lampI, 150, (255, 190, 110), 0.5)])
    return [A, B, C, D, F, G, H, I]


# ================================================================ S6 the last night; dawn (86.4-110.6)
def s6():
    gn = grave_bg("night")
    gnb = grave_bg("night", 6)
    moon = lambda cam: Glow(lambda t: cam_xy(cam, t, *MOON_M), 200, (210, 225, 255), 0.25)

    # A: night at the grave: "Every day, I wrote your name in the sand…"
    LA = L(86.4, "p8s6a")
    camA = cam_push(1.0, 1.05, 540, 940, 3.4)
    A = Shot(3.4, gn, lambda t: at_grave(t, 71, u=1.0, lines=LA, mkw=dict(gx=-0.3, gy=0.6), gzs=GZ_NIGHT), cam=camA, bg_par=1.0, light=MOONL,
             grade="night", bloom=0.6, fade_in=0.5, fx=[moon(camA)])

    # B: his finger writes her name in the moonlit sand once more ("…and every day, the wind took it away.")
    sand = bg("sand_close_night", lambda: lbg.sand_close("night"))
    t0, t1 = AU.WRITE_T
    camB = cam_push(1.0, 1.06, 560, 800, 4.2)

    def bgB(t):
        return groove(sand, ease((t - t0) / (t1 - t0)) if t > t0 else 0.0)

    def midB(t):
        u = ease((t - t0) / (t1 - t0)) if t > t0 else 0.0
        x, y = name_pos(u)
        lift = 1 - ease((t - t0 + 0.3) / 0.3) if t < t0 else ease((t - t1) / 0.4)
        away = ease((t - t1 - 0.3) / 0.8)
        wob = 6 * math.sin(t * 17) * (1 if t0 < t < t1 else 0)
        return finger_hand(x + wob + 700 * away, y + wob * 0.5 + 1000 * away, lift=lift)
    B = Shot(4.2, bgB, midB, cam=camB, bg_par=1.0, light=dict(MOONL, ramp=None), sun=(120, 200, 1100, (0.05, 0.06, 0.12)), grade="night",
             bloom=0.5, fade_in=0.2, fx=[Motes(30, 861, (210, 220, 255), (0, 200, W, 1500), (-8, -3), amax=70)])

    # C: Majnun close in the moonlight: "I'm tired, Leyli. Let me sleep here… beside you."
    LC = L(94.0, "p8s6b")
    camC = cam_push(1.0, 1.06, 540, 880, 5.6)

    def midC(t):
        return majnun_close(t, LC, 72, turn=-0.15, gx=-0.35, gy=0.5, sad=0.5, brow=0.8, furrow=-0.4, smile=0.25 * ease((t - 2.4) / 0.8),
                            blink=0.3 + 0.2 * ease((t - 3.4) / 1.0), wind=0.5)
    C = Shot(5.6, gnb, midC, cam=camC, light=MOONL, grade="night", bloom=0.5, fx=[Glow(lambda t: (230, 330), 260, (210, 225, 255), 0.22)])

    # D: he lays his head on her grave and closes his eyes; a gazelle comes close ("He closed his eyes… and he never opened them again.")
    camD = cam_push(1.0, 1.07, 540, 900, 5.2)

    def midD(t):
        step = ease((t - 0.6) / 1.6)
        gzs = [GZ_NIGHT[0], (lerp(1000, 930, step), 1056, 0.56, 1.0, 0.2, 1), GZ_NIGHT[2]]
        o = ""
        for g in sorted(gzs, key=lambda g: g[1]):
            x, y, s, face, look, seed = g
            moving = seed == 1 and 0.6 < t < 2.2
            o += gz(t + seed * 1.3, x, y, s, face=face, seed=seed, look=look, walk=moving, phase=t * 5.0, graze=0.25 * ease((t - 2.4) / 0.8) if seed == 1 else 0.0)
        bow = ease((t - 0.2) / 1.6)
        o += mourner(t, [], 73, u=1.0, reach=True, bow=bow, lean=-9 * ease((t - 0.2) / 1.8), gx=-0.3, gy=0.8, sad=0.3, smile=0.2 * bow,
                     blink=ease((t - 1.4) / 0.8))
        return o + leyli_decor(1.0)
    D = Shot(5.2, gn, midD, cam=camD, bg_par=1.0, light=MOONL, grade="night", bloom=0.6, fade_out=1.0, fx=[moon(camD)])

    # E: dawn: the gazelles stand round the grave and keep watch; two people far away come no nearer
    gw = grave_bg("dawn")
    camE = cam_push(1.0, 1.05, 540, 940, 5.8)
    WATCH = [(88, 1046, 0.54, -1.0, 0.6, 3), (520, 986, 0.5, 1.0, 0.0, 2), (1000, 1056, 0.56, 1.0, -0.3, 1)]

    def midE(t):
        o = ""
        for k, (S, x0) in enumerate(((FRIEND_A, 1080), (FRIEND_B, 1140))):
            u = ease((t - 0.3) / 2.6)
            x = lerp(x0, x0 - 170, u)
            q = P(legs="walk" if 0.3 < t < 2.9 else "stand", phase=t * 4.0 + k, turn=-0.35, gx=-0.8, gy=0.1, armL="relaxed", armR="relaxed",
                  wind=0.4, blink=blink_at(t, 80 + k), breathe=math.sin(t * 2 + k))
            o += at_feet(S, q, t, x, 864 + 4 * k, 0.085)
        alert = ease((t - 2.4) / 0.4)
        for (x, y, s, face, look, seed) in sorted(WATCH, key=lambda g: g[1]):
            lk = lerp(look, -0.6 if seed == 1 else look, alert)
            o += gz(t + seed * 1.3, x, y, s, face=face, seed=seed, look=lk, ear=1.0 if (seed == 1 and 2.5 < t < 3.3) else 0.0)
        return o + lbg.grave_mound(0.0) + leyli_decor(0.0)
    E = Shot(5.8, gw, midE, cam=camE, bg_par=1.0, light=DAWNM, sun=SUN_DAWNM, bloom=0.7, fade_in=0.8, fade_out=0.5,
             fx=[Motes(30, 862, (255, 230, 210), (0, 400, W, 1200), (6, -4), amax=70)])
    return [A, B, C, D, E]


# ================================================================ S7 the two graves (110.6-117.0)
BACK = "translate(660,1000) scale(0.86) translate(-540,-1062)"     # Majnun's grave, beside hers and a little further away


def two_graves(u=0.0):
    return f'<g transform="{BACK}">' + lbg.grave_mound(u) + "</g>" + lbg.grave_mound(u) + leyli_decor(u)


def s7():
    gday = grave_bg("day")
    cam = cam_push(1.0, 1.06, 560, 940, 6.4)

    def mid(t):
        o = ""
        for k, (S, x, y, s) in enumerate(((ZAYD, 590, 984, 0.38), (FRIEND_A, 770, 978, 0.37), (FRIEND_B, 950, 986, 0.38))):
            q = P(turn=-0.1 + 0.05 * k, gx=-0.2, gy=0.9, sad=0.85, brow=0.85, furrow=-0.4, armR="chest" if k != 1 else "relaxed",
                  armL="relaxed" if k != 2 else "chest", wind=0.4, nod=14, blink=max(blink_at(t, 90 + k), 0.45), breathe=math.sin(t * 1.5 + k))
            o += at_feet(S, q, t, x, y, s)
        o += gz_list(t, [(88, 1046, 0.54, -1.0, 0.4, 3), (1010, 1056, 0.54, 1.0, 0.2, 1)])
        return o + two_graves(0.0)
    return [Shot(6.4, gday, mid, cam=cam, bg_par=1.0, light=DAYM, sun=SUN_DAYM, bloom=0.6, fade_in=0.4, fade_out=0.6,
                 fx=[Motes(30, 871, (255, 240, 220), (0, 400, W, 1200), (6, -3), amax=60)])]


# ================================================================ S8 Zayd's dream (117.0-142.0, end card 136.8)
def light_garden():
    """the palm grove of part 6 as a garden of light: everything glows and is softened by a warm white light from above, soft rays,
    white and pink blossoms in the grass"""
    base = bgs.cached("ly_grove_day", lambda: lbg.grove("day")).convert("RGB")
    f = np.asarray(base).astype(np.float32) / 255
    blur = np.asarray(base.filter(ImageFilter.GaussianBlur(24))).astype(np.float32) / 255
    f = 1 - (1 - f) * (1 - 0.45 * blur)
    f = f * 0.8 + np.array([1.0, 0.96, 0.84], np.float32) * 0.2
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.clip(1 - np.sqrt(((xx - 640) / 900) ** 2 + ((yy - 260) / 1100) ** 2), 0, 1) ** 1.5
    f = f + g[..., None] * np.array([0.32, 0.28, 0.16], np.float32)
    im = Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    r = random.Random(8801)
    s = ""
    for k in range(240):
        y = r.uniform(1110, 1900); x = r.uniform(-20, W + 20)
        cx, hw = lbg.GROVE_CHANNEL(y)
        if abs(x - cx) < hw + 16:
            continue
        sc = 0.5 + (y - lbg.GROVE_Y) / 700
        col = r.choice(("#ffffff", "#ffeef4", "#ffd6e4", "#fff4c8"))
        for j in range(5):
            a = j * 2 * math.pi / 5 + r.uniform(0, 1)
            s += f'<ellipse cx="{x + 5 * sc * math.cos(a):.1f}" cy="{y + 3 * sc * math.sin(a):.1f}" rx="{4 * sc:.1f}" ry="{2.6 * sc:.1f}" fill="{col}" opacity="0.92"/>'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.8 * sc:.1f}" fill="#f0c040"/>'
    rays = "".join(f'<path d="M {260 + k * 120} -40 L {330 + k * 120} -40 L {640 + k * 150} {H} L {460 + k * 150} {H} Z" fill="#fff8e0" opacity="0.08"/>'
                   for k in range(6))
    im.alpha_composite(svg_render('<defs><filter id="rb8"><feGaussianBlur stdDeviation="30"/></filter></defs><g filter="url(#rb8)">' + rays + "</g>" + s))
    return im


MJ_D = (250, 1336, 0.56)          # Majnun in the garden (as at the meeting in part 6)
LY_D0 = (770, 1262, 0.36)         # Leyli by her palm, ten steps away
LY_D1 = (470, 1328, 0.53)         # Leyli beside him


def s8():
    # A1: night; the two graves under the moon; Zayd has fallen asleep against the palm
    gn = grave_bg("night")
    camA1 = cam_push(1.0, 1.04, 540, 900, 2.4)

    def midA1(t):
        q = P(legs="sit", turn=0.2, gx=0.1, gy=0.5, sad=0.2, smile=0.1, brow=0.3, blink=1.0, tilt=-9, nod=12, armL=("ik", 170, 460),
              armR=("ik", -170, 460), wind=0.3, breathe=math.sin(t * 1.2))
        return gz_list(t, [(1010, 1056, 0.54, 1.0, 0.2, 1)]) + two_graves(1.0) + seat_shadow(110, 1172, 120) + seated(ZAYD, q, t, 150, 1172, 0.5)
    A1 = Shot(2.4, gn, midA1, cam=camA1, bg_par=1.0, light=MOONL, grade="night", bloom=0.6, fade_in=0.4,
              fx=[Glow(lambda t: cam_xy(camA1, t, *MOON_M), 200, (210, 225, 255), 0.25)])

    # A2: Zayd close, asleep; a warm light grows and fills everything
    gnb = grave_bg("night", 6)
    camA2 = cam_push(1.0, 1.06, 540, 860, 2.4)
    trunk = ('<path d="M 300 -40 L 470 -40 L 486 1960 L 280 1960 Z" fill="#3a3444" stroke="#1a1620" stroke-width="5"/>'
             + "".join(f'<path d="M {292 + 4 * (k % 2)} {k * 90 - 40} q 90 34 186 0" stroke="#262230" stroke-width="7" fill="none"/>' for k in range(23)))

    def midA2(t):
        q = P(turn=0.2, gx=0.0, gy=0.4, sad=0.15, smile=0.25 * ease((t - 0.8) / 0.8), brow=0.2, blink=1.0, tilt=-9, nod=8, wind=0.3,
              armL="relaxed", armR="relaxed", breathe=math.sin(t * 1.2))
        return trunk + at_neck(ZAYD, q, t, 600, 1000, 1.05)
    A2 = Shot(2.4, gnb, midA2, cam=camA2, light=MOONL, grade="night", bloom=0.6,
              fx=[SoftLight(lambda t: (560, 560), 760, lambda t: ease((t - 0.5) / 1.4), col=(255, 226, 160), a=0.7),
                  wash(lambda t: ease((t - 1.6) / 0.8))])

    # B: the garden of light: Leyli walks the ten steps to Majnun: "Majnun… now I can come closer."
    lg = bg("light_garden", light_garden)
    lgb = bg("light_garden", light_garden, 7)
    camB = cam_push(1.0, 1.05, 520, 1100, 4.8)
    LBl = L(121.8, "p8s8b")
    w0, w1 = 0.9, 3.9

    def midB(t):
        u = ease((t - w0) / (w1 - w0))
        lx, ly, ls = (lerp(a, b, u) for a, b in zip(LY_D0, LY_D1))
        walking = w0 < t < w1
        lq = tp(LBl, t, 81, legs="walk" if walking else "stand", phase=t * 4.0, turn=-0.35, gx=-0.8, gy=0.1, smile=0.5, brow=0.5, furrow=-0.2,
                armL="relaxed", armR="relaxed", wind=0.4)
        mq = tp([], t, 82, turn=0.35, gx=0.8, gy=0.0 + 0.2 * u, smile=0.25 + 0.4 * ease((t - 1.6) / 1.0), brow=0.6, furrow=-0.2,
                armL="chest" if t > 3.0 else "relaxed", armR="relaxed", wind=0.4)
        return (walk_shadow(lx, ly, ls, right=True, col="#c8a870", a=0.12) + at_feet(LEYLI_DREAM, lq, t, lx, ly, ls)
                + walk_shadow(MJ_D[0], MJ_D[1], MJ_D[2], right=True, col="#c8a870", a=0.12) + at_feet(MAJNUN_DREAM, mq, t, *MJ_D))
    B = Shot(4.8, lg, midB, cam=camB, light=DREAML, bloom=0.9, grade="warm",
             fx=[SoftLight(lambda t: (640, 420), 700, lambda t: 1.0, col=(255, 240, 200), a=0.45),
                 Motes(60, 881, (255, 240, 200), (0, 300, W, 1500), (-6, -10), amax=150), wash(lambda t: 1 - ease(t / 0.8))])

    # C: the two of them, close: "And no one will ever keep us apart again."
    LC = L(126.6, "p8s8c")
    camC = cam_push(1.0, 1.04, 540, 880, 3.4)

    def midC(t):
        mq = tp(LC, t, 83, turn=0.3, gx=0.7, gy=0.05, smile=0.5, brow=0.5, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
        lq = tp([], t, 84, turn=-0.3, gx=-0.7, gy=0.0, smile=0.55 + 0.15 * ease((t - 2.0) / 0.6), brow=0.5, furrow=-0.2, armL="relaxed",
                armR="relaxed", wind=0.4)
        return at_neck(MAJNUN_DREAM, mq, t, 345, 960, 0.92) + at_neck(LEYLI_DREAM, lq, t, 735, 990, 0.92)
    C = Shot(3.4, lgb, midC, cam=camC, light=DREAML, bloom=0.9, grade="warm",
             fx=[SoftLight(lambda t: (540, 520), 640, lambda t: 1.0, col=(255, 240, 200), a=0.4),
                 Motes(50, 882, (255, 240, 200), (0, 200, W, 1500), (-6, -10), amax=150)])

    # D: they walk away together, side by side, into the light ("Their lives were short… but their love…"); the end card from 6.8 s
    camD = cam_push(1.0, 1.05, 640, 1050, 12.0)

    def midD(t):
        u = ease((t - 0.4) / 8.0)
        o = ""
        for k, (S, a, b, seed) in enumerate(((LEYLI_DREAM, (470, 1324, 0.53), (770, 1192, 0.35), 85), (MAJNUN_DREAM, (300, 1336, 0.55), (650, 1198, 0.36), 86))):
            x, y, s = (lerp(p0, p1, u) for p0, p1 in zip(a, b))
            q = P(legs="walk" if 0.4 < t < 8.4 else "stand", phase=t * 4.0 + k * 1.4, turn=0.3, gx=0.6 if k == 1 else 0.5, gy=0.1, smile=0.45,
                  brow=0.4, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.5, blink=blink_at(t, seed), breathe=math.sin(t * 2 + k))
            o += walk_shadow(x, y, s, right=True, col="#c8a870", a=0.12) + at_feet(S, q, t, x, y, s)
        return o
    D = Shot(12.0, lg, midD, cam=camD, light=DREAML, bloom=0.9, grade="warm", fade_out=1.0,
             fx=[SoftLight(lambda t: (820, 760), 640, lambda t: 0.6 + 0.4 * ease((t - 3.0) / 3.0), col=(255, 244, 214), a=0.55),
                 Motes(70, 883, (255, 240, 200), (0, 300, W, 1600), (-6, -10), amax=150), wash(lambda t: 0.5 * ease((t - 5.6) / 3.0))])
    return [A1, A2, B, C, D]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8}
