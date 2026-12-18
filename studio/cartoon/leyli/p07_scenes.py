"""Part 7 · Autumn — 2D cartoon. Timing matches leyli/p07_audio.py
(scene starts s1 0, s2 6.6, s3 11.2, s4 43.0, s5 71.6, s6 105.2, s7 115.0; end card 122.6; total 127.8).
Leyli's death is never shown: she falls asleep with her mother holding her hand, and the lantern in her tent goes out."""
import math, random
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, blink_at, cam_push, Motes, svg_render
from chars import Ctx, FEET, SKINS, OUT
from stage import at_neck, at_feet, lw_for, Glow, glow_img
import bgs, lbg
from cast import *
from p01_scenes import P, tp, bg, cam_xy, seated, birds, DAYL, SUN_DAY, LAMPC, SHADEL
from p03_scenes import gazelles, seat_shadow, tear, majnun_sit_q
from p04_scenes import MOONIN
from p05_scenes import seat_ik, feet_ik, walk_shadow
from p06_scenes import hand_at, eye_xy, tears
import p07_audio as AU

AUTUMNL = dict(rim=(-5, -2), rim_col=(1.0, 0.84, 0.62), rim_str=0.9, ramp=(0, W, 1.04, 0.9), ambient=(0.97, 0.93, 0.9))   # low sun at the left
SUN_AUTUMN = (230, 880, 900, (0.10, 0.07, 0.04))
TENTDAY = dict(ambient=(0.92, 0.88, 0.88), rim=(5, -2), rim_col=(1.0, 0.94, 0.84), rim_str=0.85, ramp=(0, W, 0.8, 1.06))  # daylight from the door
SICKL = dict(LAMPC, ambient=(0.8, 0.7, 0.74))                                                # the lantern at the upper left
SICK_CLOSE = dict(LAMPC, ambient=(0.86, 0.76, 0.78))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line said twice is taken at its first time after t0"""
    out = []
    for i in ids:
        ts_ = [t for lid, t in AU.LINES if lid == i and t >= t0 - 0.5]
        out.append((i, min(ts_) - t0))
    return out


# ---------------------------------------------------------------- autumn leaves
class FallingLeaves:
    """autumn leaves drifting down and to the right in the wind, turning over as they fall (screen space)"""
    def __init__(self, n=30, seed=1, box=(0, 200, W, H), fall=(60, 130), wind=50.0, size=(0.8, 1.4), gust=None):
        r = random.Random(seed)
        self.p = [(r.uniform(box[0] - 300, box[2]), r.uniform(box[1], box[3]), r.uniform(*fall), r.uniform(*size), r.uniform(0, 6.3),
                   r.choice(lbg.LEAF_COLS), r.uniform(1.6, 3.4), r.uniform(-1, 1)) for _ in range(n)]
        self.box, self.wind, self.gust = box, wind, gust

    def __call__(self, im, t):
        lay = Image.new("RGBA", im.size)
        d = ImageDraw.Draw(lay)
        x0, y0, x1, y1 = self.box
        g = self.gust(t) if self.gust else 0.0
        for (x, y, v, s, ph, col, spin, sway) in self.p:
            xx = x0 - 150 + (x - x0 + self.wind * t * (1 + 2.5 * g) + 40 * math.sin(t * 1.3 + ph)) % (x1 - x0 + 300)
            yy = y0 + (y - y0 + v * t) % (y1 - y0)
            a = math.radians(40 * math.sin(t * spin * 0.7 + ph) + 90 * sway + 60 * g * math.sin(t * 5 + ph))
            flip = math.cos(t * spin + ph)                 # the leaf turning over: its width shrinks, its back is darker
            L, wd = 16 * s, 7 * s * (0.25 + 0.75 * abs(flip))
            rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
            if flip < 0:
                rgb = tuple(int(c * 0.72) for c in rgb)
            pts = []
            for k in range(12):
                u = k / 11 * 2 * math.pi
                px, py = wd * math.sin(u) * (1 - 0.3 * math.cos(u)), -L * math.cos(u)
                pts.append((xx + px * math.cos(a) - py * math.sin(a), yy + px * math.sin(a) + py * math.cos(a)))
            d.polygon(pts, fill=rgb + (235,), outline=(58, 32, 16, 200))
        im.alpha_composite(lay)


def leaf_at(x, y, s, ang, col="#e8b43a"):
    """one leaf in the mid layer, its stem at (x, y)"""
    return lbg.leaf_svg(x, y, s, ang, col)


# ---------------------------------------------------------------- the sickbed in Leyli's tent (rich_tent coordinates, floor y 1300)
BED = (60, 660, 1300)          # the mattress on the rug in front of the silk hanging: x0, x1, top (her seat); its front down to +52
LB_AT = (250, 1300, 0.6)       # Leyli sitting up against her pillows (x, floor, scale), facing right
MB_AT = (600, 1420, 0.66)      # her mother sitting on the rug beside the bed, facing left
HOLD = (430, 1202)             # where their hands meet, halfway between them: her hand on the blanket, her mother's over it


def bed_back():
    """the mattress and the pillows at its head (drawn before Leyli)"""
    x0, x1, y = BED
    o = f'<ellipse cx="{(x0 + x1) / 2 + 30}" cy="{y + 56}" rx="{(x1 - x0) * 0.56:.0f}" ry="26" fill="#000" opacity="0.3"/>'
    o += (f'<rect x="{x0}" y="{y - 14}" width="{x1 - x0}" height="66" rx="22" fill="#e6dcc6" stroke="{OUT}" stroke-width="4"/>'
          f'<rect x="{x0 + 6}" y="{y + 22}" width="{x1 - x0 - 12}" height="26" rx="12" fill="#c8bca4" opacity="0.7"/>')
    for k in range(1, 9):                     # woven stripes along the mattress
        xx = x0 + k * (x1 - x0) / 9
        o += f'<path d="M {xx:.0f} {y - 10} L {xx:.0f} {y + 48}" stroke="{("#2a3a7a", "#8a2420")[k % 2]}" stroke-width="7" opacity="0.75"/>'
    # the pillows at the head of the bed: a big cream bolster against the hanging, an indigo one in front of it
    o += (f'<path d="M {x0 - 10} {y - 4} C {x0 - 30} {y - 150}, {x0 + 40} {y - 250}, {x0 + 150} {y - 236} C {x0 + 250} {y - 222}, {x0 + 270} {y - 120}, '
          f'{x0 + 250} {y - 4} Z" fill="#ece2cc" stroke="{OUT}" stroke-width="4"/>'
          f'<path d="M {x0 + 10} {y - 150} C {x0 + 60} {y - 196}, {x0 + 180} {y - 200}, {x0 + 236} {y - 150}" stroke="#c9a24a" stroke-width="6" fill="none"/>'
          f'<path d="M {x0 + 20} {y - 4} C {x0 + 10} {y - 90}, {x0 + 60} {y - 140}, {x0 + 130} {y - 132} C {x0 + 200} {y - 124}, {x0 + 220} {y - 70}, '
          f'{x0 + 214} {y - 4} Z" fill="#2a3a7a" stroke="{OUT}" stroke-width="3.5"/>'
          f'<path d="M {x0 + 40} {y - 70} C {x0 + 80} {y - 96}, {x0 + 160} {y - 96}, {x0 + 200} {y - 70}" stroke="#e0b060" stroke-width="4" fill="none" opacity="0.8"/>')
    return o


BLANKET = ("#a8743a", "#7a4e24", "#8a2a1e", "#ecd8b0")      # camel wool: body, shade, red stripe, cream stripe


def blanket():
    """a camel-wool blanket pulled up to her waist and over her legs along the bed to its foot (drawn after Leyli), the knees and the
    feet showing as soft bumps, its edge hanging over the front of the mattress with a fringe"""
    from chars import smooth_path
    top = [(146, 1236), (196, 1204), (280, 1194), (346, 1200), (410, 1216), (462, 1224), (520, 1236), (580, 1244), (624, 1238),
           (656, 1258), (676, 1298)]
    low = [(680, 1344), (600, 1354), (420, 1352), (240, 1356), (150, 1348), (138, 1296)]
    o = f'<path d="{smooth_path(top + low)}" fill="{BLANKET[0]}" stroke="{OUT}" stroke-width="4"/>'
    for off, col, wd in ((26, BLANKET[2], 9), (40, BLANKET[3], 5), (118, BLANKET[2], 9)):
        pts = [(x, y + off) for x, y in top[1:-1]]
        o += f'<path d="M ' + " L ".join(f"{x:.0f} {min(y, 1346):.0f}" for x, y in pts) + f'" stroke="{col}" stroke-width="{wd}" fill="none" opacity="0.85" stroke-linejoin="round"/>'
    o += (f'<path d="M 300 1230 C 360 1250, 420 1300, 430 1350" stroke="{BLANKET[1]}" stroke-width="4" fill="none" opacity="0.6"/>'
          f'<path d="M 540 1262 C 560 1290, 580 1320, 586 1352" stroke="{BLANKET[1]}" stroke-width="4" fill="none" opacity="0.6"/>')
    for k in range(14):                       # the fringe along the bottom edge
        fx = 170 + k * 36
        o += f'<path d="M {fx} 1352 l -3 16" stroke="{BLANKET[3]}" stroke-width="3" stroke-linecap="round"/>'
    return o


def bowl(x, y, s=1.0):
    """a brass bowl of water on the rug"""
    return (f'<ellipse cx="{x + 6 * s:.0f}" cy="{y + 6 * s:.0f}" rx="{60 * s:.0f}" ry="{12 * s:.0f}" fill="#000" opacity="0.3"/>'
            f'<path d="M {x - 56 * s:.0f} {y - 34 * s:.0f} C {x - 50 * s:.0f} {y + 6 * s:.0f}, {x + 50 * s:.0f} {y + 6 * s:.0f}, {x + 56 * s:.0f} {y - 34 * s:.0f} Z" '
            f'fill="#b8822e" stroke="{OUT}" stroke-width="{3 * s:.1f}"/>'
            f'<ellipse cx="{x}" cy="{y - 34 * s:.0f}" rx="{56 * s:.0f}" ry="{13 * s:.0f}" fill="#4a6a8a" stroke="{OUT}" stroke-width="{3 * s:.1f}"/>'
            f'<path d="M {x - 30 * s:.0f} {y - 36 * s:.0f} l {30 * s:.0f} -3" stroke="#e8f0ff" stroke-width="{2.5 * s:.1f}" opacity="0.7"/>'
            f'<path d="M {x - 44 * s:.0f} {y - 22 * s:.0f} C {x - 20 * s:.0f} {y - 4 * s:.0f}, {x + 20 * s:.0f} {y - 4 * s:.0f}, {x + 44 * s:.0f} {y - 22 * s:.0f}" '
            f'stroke="#e8c060" stroke-width="{3 * s:.1f}" fill="none" opacity="0.8"/>')


def sickroom(t, seed, leyli=None, mother=None, lines_l=(), lines_m=(), hold=0.0, asleep=0.0):
    """the wide shot of the sickbed: Leyli sitting up against her pillows under the blanket, her mother beside the bed; hold 0..1: their
    hands meet (HOLD); asleep 0..1: Leyli's eyes close, her head sinks to the pillows, her mother bows her head"""
    lx, lf, ls = LB_AT
    mx, mf, ms = MB_AT
    lq = dict(legs="sit", turn=0.3, gx=0.6, gy=0.2, sad=0.7, brow=0.8, furrow=-0.4, armR="relaxed" if hold > 0.5 else "hold_baby", wind=0.1,
              armL=seat_ik(LEYLI_PALE, lx, lf, ls, *HOLD, down="auto") if hold > 0.5 else "hold_baby")
    lq.update(leyli or {})
    l = tp(list(lines_l), t, seed, **lq)
    l["blink"] = max(l["blink"], 0.25 + 0.75 * asleep)
    l["nod"] += 10 * asleep
    l["tilt"] += -7 * asleep
    l["breathe"] = math.sin(t * (2.6 if asleep < 0.5 else 1.1))
    mq = dict(legs="sit", turn=-0.3, gx=-0.6, gy=0.2, sad=0.75, brow=0.8, furrow=-0.4, armL="chest", wind=0.1,
              armR=seat_ik(MOTHER, mx, mf, ms, HOLD[0] + 16, HOLD[1] - 6, down="auto") if hold > 0.5 else ("ik", -60, 330))
    mq.update(mother or {})
    m = tp(list(lines_m), t, seed + 1, **mq)
    m["nod"] += 14 * asleep
    m["blink"] = max(m["blink"], 0.6 * asleep)
    return (bed_back() + seated(LEYLI_PALE, l, t, lx, lf, ls) + blanket()
            + seat_shadow(mx - 40, mf, 150) + seated(MOTHER, m, t, mx, mf, ms))


def leyli_bed_close(t, lines, seed, tear_t=None, x=540, y=1000, s=1.05, **kw):
    """Leyli close, sitting up against her pillows (pale, eyes heavy with fever); tear_t: tears from then"""
    base = dict(turn=0.2, gx=0.5, gy=0.2, sad=0.75, brow=0.85, furrow=-0.45, armL="relaxed", armR="relaxed", wind=0.05)
    base.update(kw)
    q = tp(list(lines), t, seed, **base)
    q["blink"] = max(q["blink"], kw.get("heavy", 0.22))
    q["breathe"] = math.sin(t * 2.4)
    pil = (f'<path d="M {x - 430 * s:.0f} {y + 520 * s:.0f} C {x - 470 * s:.0f} {y + 120 * s:.0f}, {x - 380 * s:.0f} {y - 160 * s:.0f}, {x - 120 * s:.0f} {y - 170 * s:.0f} '
           f'C {x + 140 * s:.0f} {y - 180 * s:.0f}, {x + 300 * s:.0f} {y - 60 * s:.0f}, {x + 320 * s:.0f} {y + 520 * s:.0f} Z" fill="#ece2cc" stroke="{OUT}" stroke-width="5"/>'
           f'<path d="M {x - 400 * s:.0f} {y + 40 * s:.0f} C {x - 300 * s:.0f} {y - 110 * s:.0f}, {x + 80 * s:.0f} {y - 130 * s:.0f}, {x + 270 * s:.0f} {y - 20 * s:.0f}" '
           f'stroke="#c9a24a" stroke-width="9" fill="none"/>'
           f'<path d="M {x + 250 * s:.0f} {y + 520 * s:.0f} C {x + 260 * s:.0f} {y + 220 * s:.0f}, {x + 330 * s:.0f} {y + 120 * s:.0f}, {x + 470 * s:.0f} {y + 130 * s:.0f} '
           f'L {x + 600 * s:.0f} {y + 520 * s:.0f} Z" fill="#2a3a7a" stroke="{OUT}" stroke-width="5"/>')
    blank = (f'<path d="M {x - 600 * s:.0f} {y + 420 * s:.0f} C {x - 300 * s:.0f} {y + 360 * s:.0f}, {x + 200 * s:.0f} {y + 380 * s:.0f}, {x + 600 * s:.0f} {y + 340 * s:.0f} '
             f'L {x + 600 * s:.0f} {y + 900 * s:.0f} L {x - 600 * s:.0f} {y + 900 * s:.0f} Z" fill="{BLANKET[0]}" stroke="{OUT}" stroke-width="5"/>'
             f'<path d="M {x - 600 * s:.0f} {y + 460 * s:.0f} C {x - 300 * s:.0f} {y + 402 * s:.0f}, {x + 200 * s:.0f} {y + 422 * s:.0f}, {x + 600 * s:.0f} {y + 382 * s:.0f}" '
             f'stroke="{BLANKET[2]}" stroke-width="14" fill="none" opacity="0.85"/>'
             f'<path d="M {x - 600 * s:.0f} {y + 484 * s:.0f} C {x - 300 * s:.0f} {y + 426 * s:.0f}, {x + 200 * s:.0f} {y + 446 * s:.0f}, {x + 600 * s:.0f} {y + 406 * s:.0f}" '
             f'stroke="{BLANKET[3]}" stroke-width="7" fill="none" opacity="0.85"/>')
    o = pil + at_neck(LEYLI_PALE, q, t, x, y, s) + blank
    if tear_t is not None:
        o += tears(LEYLI_PALE, q, x, y, s, t, tear_t)
    return o


def mother_close(t, lines, seed, tear_t=None, x=540, y=980, s=1.0, **kw):
    base = dict(turn=-0.22, gx=-0.55, gy=0.15, sad=0.7, brow=0.8, furrow=-0.4, armL="relaxed", armR="relaxed", wind=0.1)
    base.update(kw)
    q = tp(list(lines), t, seed, **base)
    o = at_neck(MOTHER, q, t, x, y, s)
    if tear_t is not None:
        o += tears(MOTHER, q, x, y, s, t, tear_t)
    return o


# ---------------------------------------------------------------- the lantern, close
LANT = (540, 760, 3.2)         # the lantern's window centre on screen in the close shots, and its scale (the bg's lantern is 1)


def lantern_big(t, k, x=LANT[0], y=LANT[1], s=LANT[2]):
    """the hanging brass lantern of the tent, close: brass body, a pierced cap, a glass window with the flame inside; k 0..1 the flame
    (0: out, the glass dark)"""
    sway = 1.5 * math.sin(t * 0.8)
    o = f'<g transform="rotate({sway:.2f},{x},{y - 300 * s / 3.2})">'
    o += f'<path d="M {x} -40 L {x} {y - 74 * s:.0f}" stroke="#2a1a0e" stroke-width="{3 * s:.1f}" stroke-dasharray="{4 * s:.1f} {2 * s:.1f}"/>'
    o += f'<circle cx="{x}" cy="{y - 76 * s:.0f}" r="{7 * s:.1f}" fill="none" stroke="#a8782a" stroke-width="{2.5 * s:.1f}"/>'
    o += (f'<path d="M {x - 36 * s:.0f} {y - 60 * s:.0f} Q {x} {y - 98 * s:.0f} {x + 36 * s:.0f} {y - 60 * s:.0f} Z" fill="#b8862a" stroke="{OUT}" stroke-width="{1.2 * s:.1f}"/>')
    for j in range(5):                        # star holes in the cap: light shines through
        hx = x - 20 * s + j * 10 * s; hy = y - 70 * s + abs(j - 2) * 2.5 * s
        o += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{2.2 * s:.1f}" fill="{"#ffe8a0" if k > 0.3 else "#2a1a0c"}" opacity="{0.4 + 0.6 * k:.2f}"/>'
    body = f"M {x - 34 * s:.0f} {y - 60 * s:.0f} L {x + 34 * s:.0f} {y - 60 * s:.0f} L {x + 44 * s:.0f} {y + 30 * s:.0f} L {x} {y + 70 * s:.0f} L {x - 44 * s:.0f} {y + 30 * s:.0f} Z"
    o += f'<path d="{body}" fill="#c8922e" stroke="{OUT}" stroke-width="{1.2 * s:.1f}"/>'
    o += f'<path d="M {x - 30 * s:.0f} {y - 56 * s:.0f} L {x - 40 * s:.0f} {y + 28 * s:.0f} L {x - 4 * s:.0f} {y + 62 * s:.0f}" stroke="#f0c060" stroke-width="{2 * s:.1f}" fill="none" opacity="0.7"/>'
    o += f'<path d="M {x + 34 * s:.0f} {y - 60 * s:.0f} L {x + 44 * s:.0f} {y + 30 * s:.0f} L {x} {y + 70 * s:.0f}" stroke="#7a5418" stroke-width="{3 * s:.1f}" fill="none" opacity="0.6"/>'
    win = f"M {x - 20 * s:.0f} {y - 40 * s:.0f} L {x + 20 * s:.0f} {y - 40 * s:.0f} L {x + 26 * s:.0f} {y + 24 * s:.0f} L {x - 26 * s:.0f} {y + 24 * s:.0f} Z"
    c0, c1 = (255, 210, 122), (58, 44, 30)
    gc = "#%02x%02x%02x" % tuple(int(lerp(b, a, k)) for a, b in zip(c0, c1))
    o += f'<path d="{win}" fill="{gc}" stroke="#5a3a14" stroke-width="{1.2 * s:.1f}"/>'
    if k > 0.02:                              # the flame on its wick
        fx, fy = x, y + 16 * s
        h = (42 + 5 * math.sin(t * 13) + 3 * math.sin(t * 7.7)) * s * k
        lean = 3 * s * math.sin(t * 5.3) * (1.0 + 2 * (1 - k))
        o += (f'<ellipse cx="{fx:.1f}" cy="{fy - h * 0.45:.1f}" rx="{16 * s * k:.1f}" ry="{h * 0.62:.1f}" fill="#fff0b0" opacity="{0.35 * k:.2f}"/>'
              f'<path d="M {fx - 9 * s * k:.1f} {fy:.1f} C {fx - 12 * s * k:.1f} {fy - h * 0.5:.1f}, {fx + lean:.1f} {fy - h * 0.8:.1f}, {fx + lean:.1f} {fy - h:.1f} '
              f'C {fx + 5 * s * k + lean * 0.5:.1f} {fy - h * 0.7:.1f}, {fx + 12 * s * k:.1f} {fy - h * 0.4:.1f}, {fx + 9 * s * k:.1f} {fy:.1f} Z" fill="#ffa830"/>'
              f'<path d="M {fx - 4 * s * k:.1f} {fy:.1f} C {fx - 5 * s * k:.1f} {fy - h * 0.3:.1f}, {fx + lean * 0.5:.1f} {fy - h * 0.5:.1f}, {fx + lean * 0.5:.1f} {fy - h * 0.6:.1f} '
              f'C {fx + 3 * s * k:.1f} {fy - h * 0.4:.1f}, {fx + 5 * s * k:.1f} {fy - h * 0.2:.1f}, {fx + 4 * s * k:.1f} {fy:.1f} Z" fill="#fff8dc"/>')
    o += f'<path d="M {x - 3 * s:.1f} {y + 16 * s:.1f} L {x - 3 * s:.1f} {y + 22 * s:.1f} L {x + 3 * s:.1f} {y + 22 * s:.1f} L {x + 3 * s:.1f} {y + 16 * s:.1f} Z" fill="#2a1a0c"/>'
    for j in range(3):                        # the pierced holes of the body
        o += f'<circle cx="{x - 16 * s + 16 * j * s:.0f}" cy="{y + 40 * s + 8 * (j % 2) * s:.0f}" r="{3.4 * s:.1f}" fill="{"#ffd27a" if k > 0.3 else "#2a1a0c"}"/>'
    return o + "</g>"


class LampGlow:
    """the warm light of a lamp round (x, y) on screen, as strong as k(t) 0..1, with a flicker"""
    def __init__(self, pos, r, k, col=(255, 180, 100), a=0.5):
        self.img = glow_img(r, col, a)
        self.pos, self.r, self.k = pos, r, k

    def __call__(self, im, t):
        k = self.k(t)
        if k <= 0.01:
            return
        x, y = self.pos(t)
        fl = k * (0.88 + 0.12 * math.sin(t * 13) * math.sin(t * 7.1))
        g = self.img.copy()
        g.putalpha(g.getchannel("A").point(lambda v: int(v * fl)))
        im.alpha_composite(g, (int(x - self.r), int(y - self.r)))


def lantern_shot(dur, out_t=None, fade_in=0.0, flutter_t=None, cam=None):
    """the lantern close in the dark tent; out_t: the flame dies then (smoke rises, the dark comes); flutter_t: a draught from then"""
    back = bgs.cached("ly_p7_lantern_bg", lambda: bgs.cached("ly_rich_tent_nolamp", lambda: lbg.rich_tent("night", None))
                      .crop((0, 240, 720, 1520)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)))
    cam = cam or cam_push(1.0, 1.06, LANT[0], LANT[1], dur)

    def k_of(t):
        if out_t is None:
            return 1.0
        dying = ease((t - (out_t - 0.45)) / 0.45)
        flick = 0.0
        if flutter_t is not None and t > flutter_t:
            flick = 0.35 * abs(math.sin(t * 17)) * math.sin(t * 6.3) ** 2
        return max(0.0, (1.0 - dying) * (1.0 - flick))

    def mid(t):
        return lantern_big(t, k_of(t))

    def dark(im, t):
        if out_t is None or t < out_t:
            return
        im.alpha_composite(Image.new("RGBA", (W, H), (4, 4, 14, int(255 * min(0.72, (t - out_t) * 0.6)))))
        # a pale thread of smoke rising from the window and the cap, lit by the moon, fading as it climbs
        x, y = cam_xy(cam, t, LANT[0], LANT[1] - 40 * LANT[2])
        lay = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(lay)
        age = t - out_t
        for j in range(60):
            u = j / 59                                # along the thread, from the lantern up
            h = u * min(1.0, age / 1.6) * 560
            if h <= 0:
                continue
            xx = x + 26 * math.sin(u * 5.0 - age * 1.6) * u + 10 * math.sin(age * 0.9)
            yy = y - h
            rr = 3 + 16 * u
            a = int(70 * (1 - u) * min(1.0, age * 2) * max(0.0, 1 - (age - 2.6) / 2.5))
            if a > 0:
                d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(212, 210, 222, a))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    glow = LampGlow(lambda t: cam_xy(cam, t, LANT[0], LANT[1]), 520, k_of, a=0.55)
    return Shot(dur, back, mid, cam=cam, bg_par=0.4, light=dict(ambient=(0.92, 0.86, 0.84), rim=(5, -2), rim_col=(0.72, 0.8, 1.0), rim_str=0.35),
                grade="fire", bloom=0.7, fade_in=fade_in, fx=[glow, dark])


# ================================================================ S1 the hook (0-6.6): the lantern; Leyli on her pillows: "When he comes…"
def tent_bg(pal="night", blur=0):
    name = "rich_tent" if pal == "night" else "rich_tent_day"
    fn = lbg.rich_tent if pal == "night" else (lambda: lbg.rich_tent("day"))
    return bg(name, fn, blur)


def s1():
    A = lantern_shot(1.4, fade_in=0.4)
    tb = tent_bg("night", 7)
    LB = L(1.4, "p7s1a")
    camB = cam_push(1.0, 1.07, 540, 880, 5.2)

    def midB(t):
        return leyli_bed_close(t, LB, 1, tear_t=1.6, turn=0.15, gx=0.35, gy=-0.1, sad=0.8, brow=0.9)
    B = Shot(5.2, tb, midB, cam=camB, light=SICK_CLOSE, grade="fire", bloom=0.5, fade_out=0.6,
             fx=[LampGlow(lambda t: (60, 520), 420, lambda t: 1.0, a=0.3)])
    return [A, B]


# ================================================================ S2 title (6.6-11.2): Leyli in black by the water in her autumn garden
def grove_autumn(blur=0):
    return bg("grove_autumn", lambda: lbg.grove("autumn"), blur)


def floating_leaf(t, y0=1180, speed=70.0, s=1.0, seed=0):
    """a leaf floating down the water channel towards us"""
    y = y0 + speed * t
    cx, hw = lbg.GROVE_CHANNEL(y)
    sc = (0.5 + (y - lbg.GROVE_Y) / 700) * s
    return leaf_at(cx + 0.3 * hw * math.sin(t * 0.9 + seed), y, sc, 70 + 20 * math.sin(t * 0.7 + seed), "#e8b43a")


def s2():
    ga = grove_autumn()
    x, fl, s = 720, 1590, 0.42             # below the title card's text, so that the cover shows her

    def mid(t):
        q = P(legs="sit", turn=-0.25, gx=-0.5, gy=0.8, sad=0.7, brow=0.8, furrow=-0.4, armR="hold_baby", armL="hold_baby",
              wind=0.5, blink=max(blink_at(t, 21), 0.15), breathe=math.sin(t * 1.4))
        return floating_leaf(t, 1300, 60) + seat_shadow(x - 60, fl, 120) + seated(LEYLI_PALE, q, t, x, fl, s)
    return [Shot(4.6, ga, mid, cam=cam_push(1.0, 1.04, 540, 1150, 4.6), light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.6, fade_in=0.4, fade_out=0.5,
                 fx=[FallingLeaves(26, 201, (0, 250, W, 1900), wind=40)])]


# ================================================================ S3 the widow (11.2-43.0)
L3 = (470, 1300, 0.6)                                       # Leyli sitting on her cushions, in her black veil
WOMEN = [(MOURNER, 170, 1384, 0.66, 1), (GOSSIP_A, 770, 1372, 0.64, -1), (GOSSIP_B, 950, 1456, 0.7, -1)]


def mourning(t, seed, leyli_kw=None, women_look=0.0, nod=0.0):
    """Leyli in mourning among the women of the tribe in her tent by day; women_look 0..1: the two at the right turn to each other"""
    x, fl, s = L3
    o = ""
    for k, (S, wx, wf, ws, sd) in enumerate(WOMEN):
        lk = women_look if k > 0 else 0.0
        q = P(legs="sit", turn=0.3 * sd if not lk else lerp(0.3 * sd, 0.35 if k == 1 else -0.35, lk), gx=0.7 * sd if not lk else lerp(0.7 * sd, 0.8 if k == 1 else -0.8, lk),
              gy=0.35, sad=0.75, brow=0.7, furrow=-0.3, armL="chest" if k == 2 else ("ik", 170, 460), armR=("ik", -170, 460) if k != 1 else "chest",
              wind=0.1, blink=max(blink_at(t, seed + 3 + k), 0.3), breathe=math.sin(t * 1.4 + k), nod=6 + 6 * nod * (k == 0))
        o += seat_shadow(wx - 40, wf, 140) + seated(S, q, t, wx, wf, ws)
    lq = dict(legs="sit", turn=0.1, gx=0.0, gy=0.8, sad=0.9, brow=0.95, furrow=-0.5, armR="chest", armL="chest", wind=0.1,
              blink=max(blink_at(t, seed), 0.45), breathe=math.sin(t * 2.2), nod=10)
    lq.update(leyli_kw or {})
    q = P(**lq)
    o += seat_shadow(x - 40, fl, 150) + seated(LEYLI_WIDOW, q, t, x, fl, s)
    return o + tears(LEYLI_WIDOW, q, x, fl - 575 * LEYLI_WIDOW["bs"] * s, s, t, 0.6)


def s3():
    td = tent_bg("day")
    tdb = tent_bg("day", 7)

    # A1: Leyli in black among the women (narration: "Ibn Salam was buried, and Leyli became a widow.")
    camA1 = cam_push(1.08, 1.14, 520, 1750, 5.4)
    A1 = Shot(5.4, td, lambda t: mourning(t, 31), cam=camA1, bg_par=1.0, light=TENTDAY, bloom=0.5, fade_in=0.5,
              fx=[Motes(40, 301, (255, 244, 220), (700, 300, W, 1400), (-6, -3), amax=80)])

    # A2: Leyli close, crying ("As was the custom, she sat in her tent… and cried.")
    camA2 = cam_push(1.0, 1.06, 540, 880, 4.6)

    def midA2(t):
        q = tp([], t, 32, turn=0.1, gx=0.1, gy=0.75, sad=0.9, brow=0.95, furrow=-0.5, armR="chest", armL="relaxed", wind=0.1)
        q["blink"] = max(q["blink"], 0.4)
        return at_neck(LEYLI_WIDOW, q, t, 540, 1000, 1.05) + tears(LEYLI_WIDOW, q, 540, 1000, 1.05, t, 0.2)
    A2 = Shot(4.6, tdb, midA2, cam=camA2, light=TENTDAY, bloom=0.5)

    # B: two women whisper: "Poor Leyli! See how she cries for her husband." — "She must have loved him very much."
    LBa = L(21.2, "p7s3c")
    LBb = L(21.2, "p7s3d")
    camB = cam_push(1.0, 1.04, 540, 900, 6.2)

    def midB(t):
        turn_a = ease((t - 0.2) / 0.4) * (1 - ease((t - 3.4) / 0.5))
        a = tp(LBa, t, 33, turn=-0.3 + 0.6 * turn_a, gx=-0.7 + 1.4 * turn_a, gy=0.1, sad=0.6, brow=0.7, furrow=-0.3, armL="relaxed",
               armR="chest", wind=0.1)
        nodb = ease((t - 4.6) / 0.3) * (1 - ease((t - 5.2) / 0.3))
        b = tp(LBb, t, 34, turn=-0.3, gx=-0.7 + 0.5 * ease((t - 3.2) / 0.4) * (1 - ease((t - 5.0) / 0.4)), gy=0.15, sad=0.7, brow=0.75, furrow=-0.3,
               armL="relaxed", armR="chest" if t > 3.6 else "relaxed", wind=0.1)
        b["nod"] += 10 * nodb
        return at_neck(GOSSIP_A, a, t, 330, 990, 0.95) + at_neck(GOSSIP_B, b, t, 760, 1000, 0.95)
    B = Shot(6.2, tdb, midB, cam=camB, light=TENTDAY, bloom=0.5)

    # C1: the women watch her cry ("Now she could cry in front of everyone…")
    camC1 = cam_push(1.2, 1.24, 470, 1600, 2.9)
    C1 = Shot(2.9, td, lambda t: mourning(t + 6.0, 35, women_look=0.0, nod=1.0), cam=camC1, bg_par=1.0, light=TENTDAY, bloom=0.5)

    # C2: Leyli close; her eyes go to the door, to the desert ("…and no one knew her tears were for Majnun.")
    camC2 = cam_push(1.0, 1.07, 540, 880, 3.9)

    def midC2(t):
        up = ease((t - 1.2) / 0.8)
        q = tp([], t, 36, turn=0.1 + 0.2 * up, gx=0.1 + 0.8 * up, gy=0.75 - 0.85 * up, sad=0.9 - 0.15 * up, brow=0.95, furrow=-0.5, armR="chest",
               armL="relaxed", wind=0.1)
        q["blink"] = max(q["blink"], 0.4 * (1 - up))
        return at_neck(LEYLI_WIDOW, q, t, 540, 1000, 1.05) + tears(LEYLI_WIDOW, q, 540, 1000, 1.05, t, -0.6)
    C2 = Shot(3.9, tdb, midC2, cam=camC2, light=TENTDAY, bloom=0.5,
              fx=[Motes(30, 302, (255, 244, 220), (500, 200, W, 1300), (-6, -3), amax=70)])

    # D: her thoughts (no words aloud): "Ibn Salam was a kind man. May he rest in peace." — "But these tears… are for you, Majnun."
    camD = cam_push(1.04, 1.12, 540, 860, 8.8)

    def midD(t):
        up = ease((t - 4.8) / 0.9)
        q = P(turn=0.15 + 0.2 * up, gx=0.0 + 0.85 * up, gy=0.7 - 0.9 * up, sad=0.85 - 0.25 * up, brow=0.9, furrow=-0.5, smile=0.25 * ease((t - 6.6) / 1.0),
              armR="chest", armL="relaxed", wind=0.1, blink=max(blink_at(t, 37), 0.35 * (1 - up)), breathe=math.sin(t * 1.8),
              nod=4 * math.sin(t * 0.7))
        return at_neck(LEYLI_WIDOW, q, t, 540, 1000, 1.05) + tears(LEYLI_WIDOW, q, 540, 1000, 1.05, t, 1.0)
    D = Shot(8.8, tdb, midD, cam=camD, light=TENTDAY, bloom=0.5, fade_out=0.6,
             fx=[Motes(30, 303, (255, 244, 220), (500, 200, W, 1300), (-6, -3), amax=70)])
    return [A1, A2, B, C1, C2, D]


# ================================================================ S4 autumn in the garden (43.0-71.6)
LG_AT = (330, 1420, 0.6)            # Leyli in the two-shot in the garden (x, feet y, scale)
MG_AT = (760, 1430, 0.62)           # her mother, come from the right
LEAF_HOLD = "chest"                 # Leyli's hand (armL) holding the leaf to her heart


def leaf_in_hand(S, q, x, y, s, neck=True, size=1.0, ang=-20):
    hx, hy = hand_at(S, q["armL"], 1, x, y, s, neck=neck)
    return leaf_at(hx + 4 * s, hy - 14 * s, 1.9 * s * size, ang, "#e8b43a")


def s4():
    ga = grove_autumn()
    gab = grove_autumn(7)
    gust = lambda t: 0.0

    # A: the garden in autumn; Leyli by her palm looks up at the falling leaves ("Then autumn came to Leyli's garden.")
    camA = cam_push(1.0, 1.06, 640, 1150, 4.6)

    def midA(t):
        x, y, s = 770, 1270, 0.4
        q = P(turn=-0.15, gx=-0.2, gy=-0.8, sad=0.6, brow=0.8, furrow=-0.3, armR="relaxed", armL="relaxed", wind=0.6, blink=blink_at(t, 41),
              breathe=math.sin(t * 1.5))
        return birds(t, 1000, 420, n=4, s=0.7) + walk_shadow(x, y, s, right=True, col="#3a2a1e", a=0.18) + at_feet(LEYLI_PALE, q, t, x, y, s)
    A = Shot(4.6, ga, midA, cam=camA, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.6, fade_in=0.5,
             fx=[FallingLeaves(34, 401, (0, 200, W, 1900), wind=60)])

    # B: Leyli catches a falling leaf and looks at it ("The leaves turned yellow and fell… and Leyli grew weaker every day.")
    camB = cam_push(1.0, 1.05, 540, 760, 6.4)
    BX, BY, BS = 540, 740, 0.9
    catch = 2.2

    def arm_catch(t):
        lift = ease((t - 1.3) / 0.9)                    # the hand comes up to her heart as the leaf drifts into it
        return (lerp(10, 16, lift), lerp(18, 136, lift))

    def midB(t):
        hold = ease((t - catch - 0.2) / 0.7)
        look_leaf = ease((t - 0.4) / 0.6)
        q = P(turn=0.1, gx=0.3 - 0.1 * look_leaf, gy=-0.7 + 0.5 * look_leaf if t < catch else lerp(-0.2, 0.8, hold), sad=0.7, brow=0.85, furrow=-0.4,
              armL=arm_catch(t), armR="relaxed", wind=0.5, blink=max(blink_at(t, 42), 0.15 + 0.3 * ease((t - 4.6) / 0.8)),
              breathe=math.sin(t * 1.8))
        o = at_neck(LEYLI_PALE, q, t, BX, BY, BS)
        hx, hy = hand_at(LEYLI_PALE, q["armL"], 1, BX, BY, BS, neck=True)
        if t < catch:                         # the leaf falling, turning, into her hand
            u = t / catch
            lx = lerp(hx + 260, hx + 4, ease(u)) + 40 * math.sin(u * 7)
            ly = lerp(80, hy - 12, u)
            o += leaf_at(lx, ly, 1.8, 200 * u + 30 * math.sin(u * 9), "#e8b43a")
        else:
            o += leaf_at(hx + 4, hy - 12, 1.8, -20 + 6 * math.sin(t * 2), "#e8b43a")
        return o
    B = Shot(6.4, gab, midB, cam=camB, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.5,
             fx=[FallingLeaves(16, 402, (0, 100, W, 1900), wind=40, size=(1.4, 2.2))])

    # C: her mother comes to her: "Leyli, my daughter, you're so pale. Come inside. It's cold."
    LC = L(54.0, "p7s4c")
    camC = cam_push(1.0, 1.05, 540, 1100, 4.8)
    walk_in = 1.4

    def midC(t):
        lx, ly, ls = LG_AT
        u = ease(t / walk_in)
        mx = lerp(1150, MG_AT[0], u); my = lerp(1450, MG_AT[1], u); ms = lerp(0.64, MG_AT[2], u)
        lq = P(turn=0.25 if t > 0.8 else 0.1, gx=0.7 if t > 0.8 else 0.1, gy=0.6 if t < 0.8 else 0.1, sad=0.7, brow=0.8, furrow=-0.4,
               armL=LEAF_HOLD, armR="relaxed", wind=0.5, blink=max(blink_at(t, 43), 0.15), breathe=math.sin(t * 1.8))
        mq = tp(LC, t, 44, legs="walk" if t < walk_in else "stand", phase=t * 4.4, turn=-0.35, gx=-0.8, gy=0.1, sad=0.6, brow=0.85, furrow=-0.4,
                armL="relaxed", armR="offer" if t > 3.0 else "relaxed", openR=True, wind=0.5)
        yn = ly - FEET * LEYLI_PALE["bs"] * ls
        return (walk_shadow(lx, ly, ls, right=True, col="#3a2a1e", a=0.18) + at_feet(LEYLI_PALE, lq, t, lx, ly, ls)
                + leaf_in_hand(LEYLI_PALE, lq, lx, yn, ls)
                + walk_shadow(mx, my, ms, right=True, col="#3a2a1e", a=0.18) + at_feet(MOTHER, mq, t, mx, my, ms))
    C = Shot(4.8, ga, midC, cam=camC, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.5,
             fx=[FallingLeaves(20, 403, (0, 200, W, 1900), wind=50)])

    # D: Leyli, the leaf in her hand: "Look, Mother. The garden is tired… like me."
    LD = L(58.8, "p7s4d")
    camD = cam_push(1.0, 1.05, 540, 800, 5.0)
    DX, DY, DS = 540, 780, 1.0

    def midD(t):
        look = ease((t - 2.6) / 0.5)
        q = tp(LD, t, 45, turn=0.15 + 0.15 * look, gx=0.2 + 0.6 * look, gy=0.7 - 0.7 * look, sad=0.75, brow=0.85, furrow=-0.45, armL=LEAF_HOLD,
               armR="relaxed", wind=0.5)
        return at_neck(LEYLI_PALE, q, t, DX, DY, DS) + leaf_in_hand(LEYLI_PALE, q, DX, DY, DS)
    D = Shot(5.0, gab, midD, cam=camD, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.5,
             fx=[FallingLeaves(12, 404, (0, 100, W, 1900), wind=40, size=(1.4, 2.2))])

    # E: her mother: "Don't say that. Spring will come again."
    LE = L(63.8, "p7s4e")
    camE = cam_push(1.0, 1.05, 540, 860, 3.2)

    def midE(t):
        return mother_close(t, LE, 46, turn=-0.25, gx=-0.6, gy=0.05, sad=0.55, brow=0.85, furrow=-0.4, smile=0.25 * ease((t - 1.2) / 0.6),
                            armR="chest" if t > 0.8 else "relaxed")
    E = Shot(3.2, gab, midE, cam=camE, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.5,
             fx=[FallingLeaves(10, 405, (0, 100, W, 1900), wind=40, size=(1.4, 2.2))])

    # F: "For the garden… yes." — she opens her hand and the wind takes the leaf
    LF = L(67.0, "p7s4f")
    camF = cam_push(1.0, 1.06, 540, 800, 4.6)
    DX, DY, DS = 540, 780, 1.0
    go = AU.LET_GO - 67.0

    def midF(t):
        open_ = ease((t - go) / 0.4)
        q = tp(LF, t, 47, turn=0.2, gx=0.5 - 0.5 * ease((t - 1.6) / 0.6) + 0.6 * ease((t - go - 0.2) / 0.6), gy=0.0 + 0.5 * ease((t - 1.6) / 0.6) - 0.7 * ease((t - go - 0.2) / 0.6),
               sad=0.8, brow=0.9, furrow=-0.5, smile=0.15, armL=LEAF_HOLD, openL=open_ > 0.5, armR="relaxed", wind=0.8)
        o = at_neck(LEYLI_PALE, q, t, DX, DY, DS)
        hx, hy = hand_at(LEYLI_PALE, LEAF_HOLD, 1, DX, DY, DS, neck=True)
        if t < go:
            o += leaf_at(hx + 4, hy - 12, 1.8, -20 + 6 * math.sin(t * 2), "#e8b43a")
        else:                                 # the gust takes it up and away to the right
            u = t - go
            o += leaf_at(hx + 4 + 260 * u + 60 * u * u, hy - 12 - 220 * u + 30 * math.sin(u * 6), 1.9, -20 + 260 * u, "#e8b43a")
        return o
    gustF = lambda t: ease((t - go) / 0.4) * (1 - ease((t - go - 2.0) / 0.8))
    F = Shot(4.6, gab, midF, cam=camF, light=AUTUMNL, sun=SUN_AUTUMN, bloom=0.5, fade_out=0.8,
             fx=[FallingLeaves(14, 406, (0, 100, W, 1900), wind=40, size=(1.4, 2.2), gust=gustF)])
    return [A, B, C, D, E, F]


# ================================================================ S5 the secret (71.6-105.2)
def memory_fx(a=0.55, tint=(70, 40, 20)):
    """the look of a memory: warm sepia, soft dark edges (a copy of the helper in zahhak/p07_scenes.py)"""
    import numpy as np
    yy, xx = [v.astype("float32") for v in np.mgrid[0:H, 0:W]]
    d = np.clip((np.sqrt(((xx - W / 2) / (W * 0.55)) ** 2 + ((yy - H * 0.45) / (H * 0.5)) ** 2) - 0.55) / 0.5, 0, 1)
    edge = Image.fromarray((d * 235).astype(np.uint8))

    def fx(im, t):
        g = im.convert("L").convert("RGBA")
        sep = Image.blend(g, Image.new("RGBA", (W, H), (200, 150, 100, 255)), 0.35)
        im.alpha_composite(Image.blend(im, sep, a))
        dark = Image.new("RGBA", (W, H), tint + (0,)); dark.putalpha(edge)
        im.alpha_composite(dark)
    return fx


def school_memory(dur, seed):
    """a memory of the school (sepia): Leyli and Qays as children on the rug, looking at each other and smiling"""
    from p01_scenes import SHADEL as SH
    sc = bg("school_day", lambda: lbg.school("day"))
    cam = cam_push(1.0, 1.06, 540, 1000, dur)

    def mid(t):
        lq = P(legs="sit", turn=0.3, gx=0.9, gy=0.0, brow=0.3, smile=0.45 * ease((t - 0.6) / 0.6), armL=("ik", 50, 430), armR=("ik", -50, 430),
               wind=0.2, blink=blink_at(t, seed), breathe=math.sin(t * 1.6))
        qq = P(legs="sit", turn=-0.3, gx=-0.9, gy=0.0, brow=0.3, smile=0.55 * ease((t - 0.3) / 0.6), armL=("ik", 50, 430), armR=("ik", -50, 430),
               wind=0.2, blink=blink_at(t, seed + 1), breathe=math.sin(t * 1.5))
        return seated(LEYLI, lq, t, 345, 1200, 0.64) + seated(QAYS, qq, t, 735, 1200, 0.64)
    return Shot(dur, sc, mid, cam=cam, light=SH, sun=SUN_DAY, bloom=0.7, fade_in=0.3, fade_out=0.3, fx=[memory_fx(0.6)])


def s5():
    tn = tent_bg("night")
    tnb = tent_bg("night", 7)
    lamp_fx = lambda cam: LampGlow(lambda t: cam_xy(cam, t, *lbg.RICH_LAMP), 300, lambda t: 1.0, a=0.3)

    # A: night; Leyli in bed, her mother beside her (narration: "Soon a fever came, and Leyli could not leave her bed.")
    camA = cam_push(1.1, 1.16, 420, 1750, 4.6)
    A = Shot(4.6, tn, lambda t: sickroom(t, 51, leyli=dict(gy=0.4, gx=0.3)), cam=camA, bg_par=1.0, light=SICKL, grade="fire", bloom=0.6, fade_in=0.5,
             fx=[lamp_fx(camA)])

    # B: Leyli: "Mother… sit with me. I have a secret."
    LB = L(76.2, "p7s5b")
    camB = cam_push(1.0, 1.05, 540, 880, 3.7)
    B = Shot(3.7, tnb, lambda t: leyli_bed_close(t, LB, 52, turn=0.2, gx=0.6, gy=0.05), cam=camB, light=SICK_CLOSE, grade="fire", bloom=0.5,
             fx=[LampGlow(lambda t: (60, 520), 420, lambda t: 1.0, a=0.3)])

    # C: her mother leans close: "Tell me, my daughter. I'm here."
    LC = L(79.9, "p7s5c")
    camC = cam_push(1.0, 1.05, 540, 860, 2.7)

    def midC(t):
        lean = ease(t / 0.6)
        return mother_close(t, LC, 53, turn=-0.25, gx=-0.6, gy=0.1, sad=0.6, brow=0.8, nod=6 * lean, armR="chest" if t > 1.0 else "relaxed")
    C = Shot(2.7, tnb, midC, cam=camC, light=SICK_CLOSE, grade="fire", bloom=0.5)

    # D: "I love Majnun. I have loved him…"
    LD = L(82.6, "p7s5d")
    camD = cam_push(1.0, 1.06, 540, 880, 2.6)
    D = Shot(2.6, tnb, lambda t: leyli_bed_close(t, LD, 54, turn=0.15, gx=0.4, gy=0.0, sad=0.6, smile=0.2, tear_t=0.8), cam=camD, light=SICK_CLOSE,
             grade="fire", bloom=0.5, fx=[LampGlow(lambda t: (60, 520), 420, lambda t: 1.0, a=0.3)])

    # M: "…since we were children." (the school, long ago)
    M = school_memory(2.6, 55)

    # E: her mother, in tears: "Oh, my child… I know. I have always known."
    LE = L(87.8, "p7s5e")
    camE = cam_push(1.0, 1.06, 540, 860, 4.4)
    E = Shot(4.4, tnb, lambda t: mother_close(t, LE, 56, tear_t=0.6, turn=-0.25, gx=-0.6, gy=0.15, sad=0.9, brow=0.95, furrow=-0.5, armR="chest"),
             cam=camE, light=SICK_CLOSE, grade="fire", bloom=0.5)

    # F: Leyli takes her mother's hand: "Don't cry, Mother. Just promise me one thing."
    LF = L(92.2, "p7s5f")
    camF = cam_push(1.42, 1.48, 425, 1667, 4.1)
    F = Shot(4.1, tn, lambda t: sickroom(t, 57, lines_l=LF, hold=1.0, leyli=dict(gx=0.7, gy=0.0, sad=0.6, smile=0.2),
                                         mother=dict(sad=0.9, brow=0.95, gy=0.1)),
             cam=camF, bg_par=1.0, light=SICKL, grade="fire", bloom=0.5, fx=[lamp_fx(camF)])

    # G: "When he comes… tell him I kept my love to the end."
    LG = L(96.3, "p7s1a")
    camG = cam_push(1.02, 1.1, 540, 880, 4.9)
    G = Shot(4.9, tnb, lambda t: leyli_bed_close(t, LG, 58, tear_t=1.4, turn=0.2, gx=0.55, gy=0.0, sad=0.8, brow=0.9), cam=camG,
             light=SICK_CLOSE, grade="fire", bloom=0.5, fx=[LampGlow(lambda t: (60, 520), 420, lambda t: 1.0, a=0.3)])

    # H: "I promise, my daughter. I will tell him."
    LH = L(101.2, "p7s5g")
    camH = cam_push(1.0, 1.06, 540, 860, 4.0)

    def midH(t):
        nodh = ease((t - 2.6) / 0.3) * (1 - ease((t - 3.1) / 0.3))
        q_kw = dict(turn=-0.25, gx=-0.6, gy=0.15, sad=0.85, brow=0.95, furrow=-0.5, armR="chest", nod=12 * nodh)
        return mother_close(t, LH, 59, tear_t=-0.4, **q_kw)
    H = Shot(4.0, tnb, midH, cam=camH, light=SICK_CLOSE, grade="fire", bloom=0.5, fade_out=0.6)
    return [A, B, C, D, M, E, F, G, H]


# ================================================================ S6 the desert that night (105.2-115.0)
MOON = (790, 560)


def cloud_svg(x, y, s=1.0):
    """a long thin night cloud with a moonlit upper edge"""
    o = '<defs><filter id="cb7" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="7"/></filter></defs><g filter="url(#cb7)">'
    for k, (dx, dy, rx, ry) in enumerate(((-150, 10, 140, 26), (-40, -6, 130, 34), (80, 4, 150, 28), (190, 14, 110, 20))):
        o += f'<ellipse cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" rx="{rx * s:.0f}" ry="{ry * s:.0f}" fill="#2c3458" opacity="0.88"/>'
        o += f'<ellipse cx="{x + dx * s:.0f}" cy="{y + (dy - ry * 0.6) * s:.0f}" rx="{rx * 0.8 * s:.0f}" ry="{ry * 0.35 * s:.0f}" fill="#9aa8d8" opacity="0.35"/>'
    return o + "</g>"


def s6():
    dn = bg("dunes_night_moon", lambda: lbg.dunes("night", sun=MOON))
    dnb = bg("dunes_night_moon", lambda: lbg.dunes("night", sun=MOON), 6)

    # A: Majnun awake among his gazelles; he looks up at the moon; a cloud drifts over it
    camA = cam_push(1.0, 1.05, 540, 1100, 5.2)

    def midA(t):
        x, y, s = 330, 1222, 0.62
        look = ease((t - 1.0) / 0.8)
        q = P(legs="sit", turn=0.3, gx=0.3 + 0.4 * look, gy=0.2 - 1.1 * look, sad=0.6, brow=0.8 + 0.2 * look, furrow=-0.3, armL=("ik", 300, 250, "auto"),     # his hand on her shoulder
              armR="relaxed", wind=0.6, blink=blink_at(t, 61), breathe=math.sin(t * 1.4))
        cx = lerp(560, 860, t / 5.2)
        return (cloud_svg(cx, MOON[1] + 10, 1.0) + gazelles(t, [(620, 1262, 0.9, 0.3), (175, 1236, 0.72, 0.6)])
                + seat_shadow(x, y, 170) + seated(MAJNUN, q, t, x, y, s))
    A = Shot(5.2, dn, midA, cam=camA, bg_par=1.0, light=MOONIN, grade="night", bloom=0.6, fade_in=0.5,
             fx=[Glow(lambda t: cam_xy(camA, t, *MOON), 200, (210, 225, 255), 0.25)])

    # B: Majnun close: "Leyli…? Why is the moon so sad tonight?"
    LB = L(110.4, "p7s6b")
    camB = cam_push(1.0, 1.06, 540, 880, 4.6)

    def midB(t):
        q = tp(LB, t, 62, turn=0.25, gx=0.55, gy=-0.75, sad=0.7, brow=0.95, furrow=-0.5, armL="relaxed", armR="chest" if t > 2.2 else "relaxed", wind=0.7)
        return at_neck(MAJNUN, q, t, 540, 1000, 1.05)
    B = Shot(4.6, dnb, midB, cam=camB, light=MOONIN, grade="night", bloom=0.5, fade_out=0.6,
             fx=[Glow(lambda t: (900, 380), 260, (210, 225, 255), 0.25)])
    return [A, B]


# ================================================================ S7 the lamp goes out (115.0-127.8, end card 122.6)
def s7():
    tn = tent_bg("night")
    # A: Leyli asleep, her mother holding her hand, her head bowed; the camera drifts up to the lantern ("And before the morning came…")
    camA = cam_push(1.1, 1.36, 330, 1350, 3.8)
    A = Shot(3.8, tn, lambda t: sickroom(t, 71, hold=1.0, asleep=ease(t / 1.2), leyli=dict(gx=0.3, gy=0.4, sad=0.4, smile=0.15)),
             cam=camA, bg_par=1.0, light=SICKL, grade="fire", bloom=0.6, fade_in=0.4,
             fx=[LampGlow(lambda t: cam_xy(camA, t, *lbg.RICH_LAMP), 300, lambda t: 1.0, a=0.3)])
    # B: the lantern close: a draught, the flame flutters and goes out ("…Leyli's lamp went out, forever."); the end card from 3.8 s
    B = lantern_shot(9.0, out_t=AU.LAMP_OUT - AU.LAMP, flutter_t=0.4)
    return [A, B]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7}
