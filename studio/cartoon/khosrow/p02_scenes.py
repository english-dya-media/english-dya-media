"""Part 2 · Three Portraits — 2D cartoon. Timing matches khosrow/p02_audio.py
(scene starts s1 0, s2 7.4, s3 12.0, s4 47.0, s5 74.4, s6 105.2; end card 130.4; total 135.6).
Shirin is seen for the first time (her look: khosrow/cast.py SHIRIN). Shapur's painting of Khosrow is drawn by portrait(): the frame, a
painted backdrop and Khosrow's own figure, clipped, so the face in the painting is the prince's face."""
import itertools, math, random
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, horse, Ctx, FEET, OUT, SKINS, arm_between
from stage import at_neck, at_feet, rider, lw_for, Glow, glow_img
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, seated, body_xy, feet_ik, hand_at, birds, walk_shadow, SoftLight, wash, mounted
import p02_audio as AU

MORNING = dict(rim=(5, -2), rim_col=(1.0, 0.9, 0.72), rim_str=0.9, ramp=(0, W, 0.92, 1.06), ambient=(1.0, 0.98, 0.95))   # the sun low at the right
SUN_MORNING = (1040, 740, 900, (0.10, 0.08, 0.04))
TREEL = dict(rim=(5, -2), rim_col=(1.0, 0.9, 0.72), rim_str=0.8, ramp=(0, W, 0.88, 1.06), ambient=(0.98, 0.97, 0.94))  # under the tree
DAWNL = dict(ambient=(0.78, 0.76, 0.92), rim=(5, -2), rim_col=(1.0, 0.78, 0.72), rim_str=0.7, ramp=(0, W, 0.9, 1.04))   # before sunrise
NIGHTT = dict(point=(lbg.RICH_LAMP[0], lbg.RICH_LAMP[1] + 120, 900, 0.55, 1.15, (1.0, 0.6, 0.3)), rim_point=(lbg.RICH_LAMP[0], 6), rim_col=(1.0, 0.68, 0.36))
SUNRISE = dict(rim=(5, -2), rim_col=(1.0, 0.8, 0.6), rim_str=0.9, ramp=(0, W, 0.88, 1.05), ambient=(0.98, 0.93, 0.95))
DAWNK = dict(rim=(5, -2), rim_col=(1.0, 0.8, 0.62), rim_str=0.9, ramp=(0, W, 0.88, 1.05), ambient=(0.98, 0.93, 0.95))
SUN_DAWNK = (930, 1060, 900, (0.12, 0.08, 0.05))
SHABDIZ = dict(col="#141418", mane="#050508", far_col="#08080c", blanket="#5a9ad0")      # Shirin's black horse
SHAPUR_HORSE = dict(col="#8a5a32", mane="#2a1a10", blanket="#1e7a6a")                    # as in part 1
KHOSROW_HORSE = dict(col="#ece6dc", mane="#c8c0b0", blanket="#a01c2a")                   # as in part 1
KHOSROW_FAR = "#b4aca0"                                                                  # its far legs (a white horse)


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


def kbgc(name, fn, blur=0):
    """a background cached as build/bg/kh_<name>[_b<blur>].png"""
    if blur:
        return bgs.cached(f"kh_{name}_b{blur}", lambda: bgs.cached(f"kh_{name}", fn).filter(ImageFilter.GaussianBlur(blur)))
    return bgs.cached(f"kh_{name}", fn)


def tree(pal="morning", blur=0):
    return kbgc(f"arm_tree_{pal}", lambda: kbg.arm_tree(pal), blur)


def willow(blur=0):
    return kbgc("arm_willow", lambda: kbg.arm_tree("morning", "willow"), blur)


def trunk(pal="morning"):
    return kbgc(f"arm_trunk_{pal}", lambda: kbg.arm_trunk(pal))


def meadow(pal="morning", tall=False):
    return kbgc(f"armenia_{pal}{'_tall' if tall else ''}", lambda: kbg.armenia(pal, tall))


# ---------------------------------------------------------------- the painting
_PID = itertools.count()
PAINTED = dict(turn=0.12, gx=0.25, gy=0.05, smile=0.35, brow=0.25, furrow=-0.1, armL="relaxed", armR="relaxed", wind=0.0, blink=0.0, breathe=0.0)
PW, PH = 230, 290          # the painting's size at k = 1


def portrait(cx, top, k=1.0, ang=0.0, pivot=None, back=False):
    """Shapur's painting of Khosrow: a wooden frame PW x PH (times k) whose top edge's middle is at (cx, top); pivot (x, y) draws the cord
    up to that knot and turns the painting by ang degrees about it (else about its top); back=True: the plain back of the board"""
    w, h = PW * k, PH * k
    x0, y0 = cx - w / 2, top
    pid = next(_PID)
    o = ""
    if pivot:
        px, py = pivot
        o += (f'<path d="M {x0 + w * 0.2:.1f} {y0 + 6 * k:.1f} L {px:.1f} {py:.1f} L {x0 + w * 0.8:.1f} {y0 + 6 * k:.1f}" stroke="#4a2e16" '
              f'stroke-width="{max(1.4, 3.6 * k):.1f}" fill="none" stroke-linejoin="round"/>'
              f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{max(2.0, 6 * k):.1f}" fill="#6a4424" stroke="#2a1a0a" stroke-width="{max(0.8, 1.6 * k):.1f}"/>')
    sw = max(1.2, 3.2 * k)
    if back:
        o += (f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{6 * k:.1f}" fill="#a07848" stroke="{OUT}" stroke-width="{sw:.1f}"/>'
              f'<path d="M {x0 + w * 0.3:.1f} {y0 + 8 * k:.1f} L {x0 + w * 0.3:.1f} {y0 + h - 8 * k:.1f} M {x0 + w * 0.7:.1f} {y0 + 8 * k:.1f} '
              f'L {x0 + w * 0.7:.1f} {y0 + h - 8 * k:.1f}" stroke="#7a5430" stroke-width="{max(2, 9 * k):.1f}"/>'
              f'<path d="M {x0 + 10 * k:.1f} {y0 + h * 0.5:.1f} L {x0 + w - 10 * k:.1f} {y0 + h * 0.5:.1f}" stroke="#7a5430" stroke-width="{max(1.5, 5 * k):.1f}" opacity="0.6"/>')
    else:
        ix, iy, iw, ih = x0 + 17 * k, y0 + 17 * k, w - 34 * k, h - 34 * k
        cid = f"pcl{pid}"
        bust = at_neck(KHOSROW, P(**PAINTED), 0.0, cx + 4 * k, y0 + 182 * k, 0.33 * k, lws=1.0)
        o += (f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5 * k:.1f}" fill="#8a5a2a" stroke="{OUT}" stroke-width="{sw:.1f}"/>'
              f'<rect x="{x0 + 6 * k:.1f}" y="{y0 + 6 * k:.1f}" width="{w - 12 * k:.1f}" height="{h - 12 * k:.1f}" rx="{4 * k:.1f}" fill="none" stroke="#c9a24a" '
              f'stroke-width="{max(1, 3 * k):.1f}"/>'
              f'<defs><clipPath id="{cid}"><rect x="{ix:.1f}" y="{iy:.1f}" width="{iw:.1f}" height="{ih:.1f}"/></clipPath></defs>'
              f'<g clip-path="url(#{cid})">'
              f'<rect x="{ix:.1f}" y="{iy:.1f}" width="{iw:.1f}" height="{ih:.1f}" fill="#e8d6a8"/>'
              f'<path d="M {ix + iw * 0.12:.1f} {iy + ih:.1f} L {ix + iw * 0.12:.1f} {iy + ih * 0.34:.1f} Q {ix + iw * 0.5:.1f} {iy - ih * 0.06:.1f} '
              f'{ix + iw * 0.88:.1f} {iy + ih * 0.34:.1f} L {ix + iw * 0.88:.1f} {iy + ih:.1f} Z" fill="#2f7a78"/>'
              f'<path d="M {ix + iw * 0.12:.1f} {iy + ih:.1f} L {ix + iw * 0.12:.1f} {iy + ih * 0.34:.1f} Q {ix + iw * 0.5:.1f} {iy - ih * 0.06:.1f} '
              f'{ix + iw * 0.88:.1f} {iy + ih * 0.34:.1f} L {ix + iw * 0.88:.1f} {iy + ih:.1f}" stroke="#d8b050" stroke-width="{max(1, 4 * k):.1f}" fill="none"/>'
              + "".join(f'<circle cx="{ix + iw * u:.1f}" cy="{iy + ih * v:.1f}" r="{max(0.8, 3 * k):.1f}" fill="#d8b050"/>'
                        for u, v in ((0.05, 0.1), (0.95, 0.1), (0.05, 0.9), (0.95, 0.9), (0.06, 0.5), (0.94, 0.5)))
              + bust +
              f'<rect x="{ix:.1f}" y="{iy:.1f}" width="{iw:.1f}" height="{ih:.1f}" fill="#c8964a" opacity="0.10"/>'
              f'</g>'
              f'<rect x="{ix:.1f}" y="{iy:.1f}" width="{iw:.1f}" height="{ih:.1f}" fill="none" stroke="#5a3a1a" stroke-width="{max(1, 2 * k):.1f}"/>')
    ax, ay = pivot or (cx, top)
    return f'<g transform="rotate({ang:.2f},{ax:.1f},{ay:.1f})">{o}</g>'


def hanging(t, hang, k=0.9, seed=0, amp=2.6, cord=100):
    """the painting hanging on its cord from the knot `hang`, swaying a little in the breeze"""
    ang = amp * math.sin(t * 1.25 + seed) + 0.8 * math.sin(t * 2.9 + seed * 2)
    return portrait(hang[0], hang[1] + cord * k, k, ang, pivot=hang)


def held_front(S, q, x, yf, s, k=None):
    """the painting held up in front of the body by both hands, its painted side to us (hands: armL/armR "ik" or presets), hands over it"""
    hr = hand_at(S, q["armR"], -1, x, yf, s)
    hl = hand_at(S, q["armL"], 1, x, yf, s)
    k = k or s * 1.15
    cx, cy = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
    o = portrait(cx, cy - PH * k * 0.55, k, 0.0)
    return o + hands_over(S, s, (hr, -1), (hl, 1))


def flipped(cx, cy, k, u):
    """the painting centred at (cx, cy), turned round about its upright axis as u goes 0 (its face to us) .. 1 (its back to us)"""
    sx = max(0.03, abs(math.cos(math.pi * u)))
    inner = portrait(cx, cy - PH * k / 2, k, 0.0, back=u > 0.5)
    return f'<g transform="translate({cx:.1f},{cy:.1f}) scale({sx:.3f},1) translate({-cx:.1f},{-cy:.1f})">{inner}</g>'


def hands_over(S, s, *hands):
    sk = SKINS[S["skin"]][0]
    o = ""
    for (hx, hy), sd in hands:
        o += (f'<ellipse cx="{hx + sd * 6 * s:.1f}" cy="{hy - 2 * s:.1f}" rx="{28 * s:.1f}" ry="{22 * s:.1f}" fill="{sk}" stroke="{OUT}" '
              f'stroke-width="{max(1.2, 3 * s):.1f}"/>'
              f'<ellipse cx="{hx + sd * 2 * s:.1f}" cy="{hy - 20 * s:.1f}" rx="{10 * s:.1f}" ry="{15 * s:.1f}" fill="{sk}" stroke="{OUT}" '
              f'stroke-width="{max(1.0, 2.4 * s):.1f}"/>')
    return o


HUG_R, HUG_L = ("ik", -126, 262, "auto"), ("ik", 126, 262, "auto")       # the hands at the two side edges of a board held to the chest


def grip(S, s, x, y, side, ang=0.0):
    """a hand closing round the side edge of a board held to the chest: the edge at (x, y), side -1 = the board's left edge, 1 = its right one:
    four fingers lying on the board, the back of the hand outside it. (Never draw two fists on a board in front of the chest.)"""
    sk = SKINS[S["skin"]][0]
    o = (f'<ellipse cx="{x + side * 13 * s:.1f}" cy="{y:.1f}" rx="{19 * s:.1f}" ry="{35 * s:.1f}" fill="{sk}" stroke="{OUT}" stroke-width="{max(1.2, 2.6 * s):.1f}"/>')
    for k, ln in enumerate((27, 34, 35, 29)):
        yy = y + (k - 1.5) * 16.5 * s
        d = f'M {x + side * 12 * s:.1f} {yy:.1f} L {x - side * ln * s:.1f} {yy + 2.5 * s:.1f}'
        o += (f'<path d="{d}" stroke="{OUT}" stroke-width="{18.5 * s:.1f}" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="{sk}" stroke-width="{max(1.0, 13.8 * s):.1f}" stroke-linecap="round"/>')
    return f'<g transform="rotate({ang:.1f},{x:.1f},{y:.1f})">{o}</g>'


def hugged(S, q, x, yf, s, lean=6):
    """the painting held to the chest with the left arm (armL=HUG_L) round its side edge, its back to us; the other hand is free: draw after the person"""
    k = s * 0.95
    hl = hand_at(S, q["armL"], 1, x, yf, s)
    ex, ey = hl[0] - 12 * s, hl[1]                                            # the edge the hand holds
    cx, top = ex - PW * k / 2, ey - PH * k * 0.56
    a = math.radians(lean)
    gx, gy = cx + (ex - cx) * math.cos(a) - (ey - top) * math.sin(a), top + (ex - cx) * math.sin(a) + (ey - top) * math.cos(a)
    return f'<g transform="translate({ex - gx:.1f},{ey - gy:.1f})">{portrait(cx, top, k, lean, back=True)}{grip(S, s, gx, gy, 1, lean)}</g>'


def ring_svg(x, y, s=1.0):
    """Khosrow's ring lying on a palm or between fingers (screen coords, size s)"""
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{17 * s:.1f}" ry="{19 * s:.1f}" fill="none" stroke="{OUT}" stroke-width="{10 * s:.1f}"/>'
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{17 * s:.1f}" ry="{19 * s:.1f}" fill="none" stroke="#e8b84a" stroke-width="{6 * s:.1f}"/>'
            f'<ellipse cx="{x:.1f}" cy="{y - 36 * s:.1f}" rx="{11 * s:.1f}" ry="{10 * s:.1f}" fill="#c4141e" stroke="{OUT}" stroke-width="{1.8 * s:.1f}"/>'
            f'<circle cx="{x - 4 * s:.1f}" cy="{y - 40 * s:.1f}" r="{3.4 * s:.1f}" fill="#ffd0d0"/>')


def shabdiz(c, t, walk=False, phase=0.0, head_bob=0.0, head_down=0.0, saddle=True):
    return horse(c, col=SHABDIZ["col"], mane=SHABDIZ["mane"], far_col=SHABDIZ["far_col"], walk=walk, phase=phase, t=t, head_bob=head_bob,
                 blanket=SHABDIZ["blanket"], head_down=head_down, saddle=saddle)


def on_shabdiz(S, q, t, x, y, s, gait="gallop", seed=0):
    rate = {"stand": 0.0, "walk": 4.2, "gallop": 10.5}[gait]
    ph = t * rate + seed
    hb = -18 * math.sin(ph) if gait == "gallop" else 6 * math.sin(t * 1.1 + seed)
    return rider(S, q, t, lambda c: shabdiz(c, t + seed, walk=gait != "stand", phase=ph, head_bob=hb), x, y, s)


def mounted2(S, q, t, x, y, s, col="#6b4426", mane="#1d120c", blanket=None, gait="stand", seed=0, flip=False, far_col=None):
    """a rider on a horse (p01_scenes.mounted with the horse's far-leg colour)"""
    rate = {"stand": 0.0, "walk": 4.2, "gallop": 10.5}[gait]
    ph = t * rate + seed
    hb = -18 * math.sin(ph) if gait == "gallop" else 6 * math.sin(t * 1.1 + seed)
    return rider(S, q, t, lambda c: horse(c, col=col, mane=mane, walk=gait != "stand", phase=ph, t=t + seed, head_bob=hb, blanket=blanket, far_col=far_col),
                 x, y, s, flip=flip)


def shirin_close(t, lines, seed, x=540, y=1000, s=1.05, S=None, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=-0.05, smile=0.2, brow=0.4, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(S or SHIRIN, tp(list(lines), t, seed, **base), t, x, y, s)


def shapur_close(t, lines, seed, x=540, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.0, smile=0.55, brow=0.5, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(SHAPUR, tp(list(lines), t, seed, **base), t, x, 960, 1.0)


def lady_close(S, t, lines, seed, x=540, **kw):
    base = dict(turn=0.2, gx=0.5, gy=0.0, brow=0.5, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(S, tp(list(lines), t, seed, **base), t, x, 990, 0.98)


def shadow(x, y, s, col="#2a3a10", a=0.18):
    return f'<ellipse cx="{x:.1f}" cy="{y + 4 * s:.1f}" rx="{170 * s:.1f}" ry="{22 * s:.1f}" fill="{col}" opacity="{a}"/>'


class Petals:
    """small petals and leaves drifting across in the breeze (screen space)"""
    def __init__(self, n=24, seed=0, box=(0, 300, W, 1500), drift=(-40, 30), cols=((255, 236, 240), (250, 214, 226), (210, 232, 150))):
        r = random.Random(seed)
        x0, y0, x1, y1 = box
        self.p = [(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2.5, 5.0), r.uniform(0, 6.3), r.choice(cols)) for _ in range(n)]
        self.box, self.dr = box, drift

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        x0, y0, x1, y1 = self.box
        for x, y, s, ph, col in self.p:
            px = x0 + (x - x0 + self.dr[0] * t + 26 * math.sin(t * 0.9 + ph)) % (x1 - x0)
            py = y0 + (y - y0 + self.dr[1] * t + 10 * math.sin(t * 1.7 + ph)) % (y1 - y0)
            w = s * (0.4 + 0.6 * abs(math.sin(t * 2.2 + ph)))
            d.ellipse((px - w, py - s * 0.6, px + w, py + s * 0.6), fill=col + (200,))


# ================================================================ S1 the hook (0-7.4): the third morning
def s1():
    # A: the painting close on the branch, swaying (the camera close on it)
    camA = cam_push(1.75, 1.85, kbg.TREE_HANG[0], 640, 2.8)

    def midA(t):
        return hanging(t + 3.0, kbg.TREE_HANG, 0.9, seed=1)
    A = Shot(2.8, tree(), midA, fg=trunk(), cam=camA, bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.6, fade_in=0.5,
             fx=[Petals(16, 101, box=(0, 300, W, 1400))])

    # B: Shirin close, looking up at it: "Who are you…? Why can't I forget your face?"
    LB = L(2.8, "p2s1a")

    def midB(t):
        touch = ease((t - 2.8) / 0.6)
        return shirin_close(t, LB, 11, x=600, gx=-0.75, gy=-0.45, brow=0.7, smile=0.12 + 0.2 * touch, sad=0.15 + 0.15 * touch,
                            armR="chest" if t > 2.6 else "relaxed", armL="relaxed")
    B = Shot(4.6, tree(blur=7), midB, cam=cam_push(1.0, 1.05, 560, 860, 4.6), light=TREEL, sun=SUN_MORNING, fade_out=0.5,
             fx=[Petals(12, 102, box=(0, 300, W, 1400))])
    return [A, B]


# ================================================================ S2 title (7.4-12.0): the meadow in the morning
def s2():
    def mid(t):
        return birds(t, 980, 520, n=6, s=0.8)
    return [Shot(4.6, meadow(), mid, cam=cam_push(1.0, 1.05, 540, 1100, 4.6), light=MORNING, sun=SUN_MORNING, bloom=0.7, fade_in=0.4, fade_out=0.5,
                 fx=[Motes(40, 201, (255, 240, 210), (0, 800, W, 1700), (-8, -4), amax=80)])]


# ================================================================ S3 the first painting (12.0-47.0)
def s3():
    # A: Shapur rides into the meadow and stops, looking at the princess's pavilions (narration); the view lifted (tall meadow)
    mt = meadow(tall=True)
    camA = cam_push(1.0, 1.03, 540, 1300, 5.4, 0, 0, -300, -300)

    def midA(t):
        u = ease(t / 3.6)
        x = lerp(-140, 330, u)
        gait = "walk" if t < 3.6 else "stand"
        q = P(turn=0.4, gx=0.85, gy=0.05, smile=0.4 * ease((t - 3.8) / 0.6), brow=0.5, armL="forward", armR="relaxed", wind=0.6, blink=blink_at(t, 21))
        return shadow(x, 1452, 0.42) + mounted(SHAPUR, q, t, x, 1450, 0.42, gait=gait, seed=2, **SHAPUR_HORSE)
    A = Shot(5.4, mt, midA, cam=camA, bg_par=1.0, light=MORNING, sun=SUN_MORNING, bloom=0.5, fade_in=0.3,
             fx=[Motes(30, 301, (255, 240, 210), (0, 600, W, 1500), (6, -3), amax=60)])

    # B: Shirin and her ladies walk out under the plane tree, laughing; the third one plays her tanbur as she walks (narration)
    walkers = [(LADY_C, 400, 1590, 0.56, 0.0, 31), (LADY_A, 600, 1620, 0.58, 0.35, 32), (SHIRIN, 790, 1700, 0.66, 0.15, 33), (LADY_B, 985, 1610, 0.57, 0.55, 34)]

    def midB(t):
        o = ""
        for S, x1, yf, s, lag, seed in walkers:
            u = ease((t - lag) / 4.2)
            x = lerp(x1 + 640, x1, u)
            walking = 0.05 < u < 0.97
            q = dict(legs="walk" if walking else "stand", phase=t * 4.4 + seed, turn=-0.3, gx=-0.5, gy=0.0, smile=0.5, brow=0.4, wind=0.4,
                     armL="relaxed", armR="relaxed", blink=blink_at(t, seed), breathe=math.sin(t * 2 + seed))
            if S is LADY_C:
                q.update(armR=("ik", -60 + 14 * math.sin(t * 9), 360), armL=("ik", 210, 20, "auto"), propR="tanbur", smile=0.6)
            if S is SHIRIN:
                q.update(smile=0.75 * ease((t - 2.4) / 0.6) + 0.3, gx=-0.5 if t < 3.6 else 0.6, turn=-0.3 if t < 3.6 else 0.2)
            if S is LADY_A:
                q.update(turn=0.2 if t > 2.0 else -0.3, gx=0.7 if t > 2.0 else -0.5, smile=0.7)
            o += shadow(x, yf, s) + at_feet(S, P(**q), t, x, yf, s)
        return o
    B = Shot(6.2, tree(), midB, fg=trunk(), cam=cam_push(1.0, 1.04, 640, 1100, 6.2), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(14, 302)])

    # C: dawn of the next day: Shapur ties the painting under the branch and slips away behind the trunk ("Now, my little painting…")
    LC = L(23.6, "p2s3c")
    th = kbg.TREE_HANG
    K = 0.9

    def midC(t):
        o = hanging(t, th, K, seed=3, amp=1.0 + 1.6 * ease((t - 2.0) / 0.6))
        tie = t < 2.2
        back = ease((t - 2.4) / 0.5)
        go = ease((t - 3.0) / 2.2)
        x = lerp(720, 640, back) if t < 3.0 else lerp(640, 70, go)
        yf = lerp(1740, 1700, back) if t < 3.0 else lerp(1700, 1640, go)
        s = lerp(0.72, 0.69, back) if t < 3.0 else lerp(0.69, 0.62, go)
        knot = (th[0] + 6 * math.sin(t * 6) * (1 if tie else 0), th[1] + 10)
        corner = (th[0] + PW * K * 0.42, th[1] + 100 * K + PH * K * 0.94)      # the lower corner: his arm passes below his face
        if tie:
            armR = feet_ik(SHAPUR, x, yf, s, *knot, down="auto")
            armL = feet_ik(SHAPUR, x, yf, s, *corner, down="auto")
        else:                                        # done: the arms come down
            k_ = ease((t - 2.2) / 0.3)
            armR = arm_between(SHAPUR, feet_ik(SHAPUR, 720, 1740, 0.72, *knot, down="auto"), "relaxed", k_, -1)
            armL = arm_between(SHAPUR, feet_ik(SHAPUR, 720, 1740, 0.72, *corner, down="auto"), "relaxed", k_, 1)
        walking = t > 3.0
        q = tp(LC, t, 41, legs="walk" if walking else "stand", phase=t * 4.4, turn=-0.35 if not walking else -0.4, gx=-0.6 if tie else -0.4,
               gy=-0.6 if tie else -0.2, smile=0.5 + 0.3 * back, brow=0.5, furrow=-0.2, armR=armR, armL=armL, wind=0.3)
        return o + shadow(x, yf, s, col="#1e2a22", a=0.2) + at_feet(SHAPUR, q, t, x, yf, s)
    C = Shot(5.4, tree("dawn"), midC, fg=trunk("dawn"), cam=cam_push(1.0, 1.03, 540, 1000, 5.4), bg_par=1.0, light=DAWNL, bloom=0.5,
             grade="night", fade_in=0.5, fade_out=0.3)

    # D: the morning: the cheerful lady walks in, stops and points: "Look! There's a painting on the tree!"
    LD = L(29.0, "p2s3d")

    def midD(t):
        u = ease(t / 0.9)
        x = lerp(1060, 820, u)
        q = tp(LD, t, 42, legs="walk" if t < 0.9 else "stand", phase=t * 5, turn=-0.4, gx=-0.8, gy=-0.6, brow=0.9, furrow=-0.3, smile=0.3,
               armR=("ik", lerp(-200, -400, ease((t - 0.6) / 0.35)), lerp(520, -60, ease((t - 0.6) / 0.35)), "auto"), armL="relaxed", wind=0.4)
        return hanging(t + 5.4, th, K, seed=3) + shadow(x, 1660, 0.62) + at_feet(LADY_A, q, t, x, 1660, 0.62)
    D = Shot(2.6, tree(), midD, fg=trunk(), cam=cam_push(1.0, 1.02, 640, 900, 2.6), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(14, 303)], fade_in=0.2)

    # E: Shirin comes and stops before it, caught: "Who is this young man? His face is like the sun…" (the cheerful lady behind her)
    LE = L(31.6, "p2s3e")
    camE = cam_push(1.0, 1.14, 640, 760, 4.8)

    def midE(t):
        u = ease(t / 1.3)
        x = lerp(1000, 790, u)
        q = tp(LE, t, 43, legs="walk" if t < 1.3 else "stand", phase=t * 4.4, turn=-0.35, gx=-0.75, gy=-0.45, brow=0.75, furrow=-0.3,
               smile=0.15 + 0.25 * ease((t - 2.6) / 0.8), armL="relaxed", armR="chest" if t > 2.4 else "relaxed", wind=0.4)
        aq = P(turn=-0.3, gx=-0.6, gy=-0.2, brow=0.6, smile=0.3, armL="relaxed", armR="relaxed", wind=0.4, blink=blink_at(t, 44), breathe=math.sin(t * 2))
        return (hanging(t + 8.0, th, K, seed=3) + shadow(1020, 1610, 0.58) + at_feet(LADY_A, aq, t, 1020, 1610, 0.58)
                + shadow(x, 1700, 0.66) + at_feet(SHIRIN, q, t, x, 1700, 0.66))
    E = Shot(4.8, tree(), midE, fg=trunk(), cam=camE, bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5, fx=[Petals(14, 304)])

    # F: the worried lady close: "My lady, it's magic! Don't look at it!"
    LF = L(36.4, "p2s3f")
    F = Shot(3.2, tree(blur=7), lambda t: lady_close(LADY_B, t, LF, 45, gx=-0.4, gy=-0.1, sad=0.45, brow=0.85, furrow=-0.4,
                                                     armL="chest", armR="relaxed"), cam=cam_push(1.0, 1.04, 540, 860, 3.2), light=TREEL, sun=SUN_MORNING)

    # G: the cheerful lady reaches up and takes it down ("Quick, take it down! Forget it, Princess."); Shirin watches
    LG = L(39.6, "p2s3g")
    AX, AYF, AS = 770, 1750, 0.7
    hang_top = (th[0], th[1] + 100 * K)
    neck_a = AYF - 1290 * LADY_A["bs"] * AS

    chest_r = hand_at(LADY_A, HUG_R, -1, AX, AYF, AS)
    chest_l = hand_at(LADY_A, HUG_L, 1, AX, AYF, AS)
    hug_c = ((chest_r[0] + chest_l[0]) / 2, (chest_r[1] + chest_l[1]) / 2 - 20 * AS)

    def frame_c(t):
        """the painting's centre: hanging, lifted off its cord (1.0-1.4), brought to her chest (1.4-2.1)"""
        x0, y0 = hang_top[0], hang_top[1] + PH * K / 2
        u = ease((t - 1.0) / 0.4)
        v = ease((t - 1.4) / 0.7)
        x, y = x0 + 4 * u, y0 - 24 * u
        return lerp(x, hug_c[0], v), lerp(y, hug_c[1], v)

    rest_r = hand_at(LADY_A, "relaxed", -1, AX, AYF, AS)

    def midG(t):
        cx, cy = frame_c(t)
        reach = ease(t / 0.8)
        v = ease((t - 1.4) / 0.7)
        kk_ = lerp(K, AS * 0.95, v)
        edge = (cx + PW * kk_ / 2 + 6, cy - PH * kk_ * 0.1)                     # she holds the frame by its right side
        armR = feet_ik(LADY_A, AX, AYF, AS, lerp(rest_r[0], edge[0], reach), lerp(rest_r[1], edge[1], reach), down="auto")
        armR = arm_between(LADY_A, armR, HUG_R, ease((t - 1.85) / 0.45), -1)
        armL = arm_between(LADY_A, "relaxed", HUG_L, ease((t - 1.6) / 0.6), 1)
        q = tp(LG, t, 46, turn=-0.25 if t < 2.4 else 0.25, gx=-0.5 if t < 2.4 else 0.7, gy=-0.6 if t < 1.6 else 0.0, brow=0.6, furrow=0.2,
               armR=armR, armL=armL, wind=0.4)
        sq = P(turn=-0.35, gx=-0.7, gy=-0.4 if t < 1.6 else -0.1, sad=0.25 + 0.35 * ease((t - 1.6) / 0.8), brow=0.6, furrow=-0.3, armL="relaxed",
               armR="chest" if t > 1.8 else "relaxed", wind=0.4, blink=blink_at(t, 47), breathe=math.sin(t * 2))
        o = shadow(985, 1690, 0.64) + at_feet(SHIRIN, sq, t, 985, 1690, 0.64)
        if t < 1.0:
            return o + hanging(t + 12.0, th, K, seed=3, amp=1.0) + shadow(AX, AYF, AS) + at_feet(LADY_A, q, t, AX, AYF, AS)
        o += shadow(AX, AYF, AS) + at_feet(LADY_A, q, t, AX, AYF, AS)
        kk = lerp(K, AS * 0.95, ease((t - 1.4) / 0.7))
        flip = ease((t - 1.9) / 0.4)
        o += flipped(cx, cy, kk, flip)
        half = PW * kk / 2 * max(0.03, abs(math.cos(math.pi * flip)))
        if flip < 0.5:
            return o + grip(LADY_A, AS, cx + half, cy - PH * kk * 0.1, 1)
        return o + grip(LADY_A, AS, cx - half, cy + 20 * AS, -1) + grip(LADY_A, AS, cx + half, cy + 20 * AS, 1)
    G = Shot(3.4, tree(), midG, fg=trunk(), cam=cam_push(1.0, 1.03, 640, 900, 3.4), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(12, 305)])

    # H: Shirin close, looking at the empty branch: "Forget it…? How can I?"
    LH = L(43.0, "p2s3h")
    H_ = Shot(4.0, tree(blur=7), lambda t: shirin_close(t, LH, 48, gx=-0.6, gy=-0.5 if t < 2.6 else 0.4, sad=0.5, brow=0.8, furrow=-0.4, smile=0.0,
                                                       armR="chest" if t > 1.2 else "relaxed"),
              cam=cam_push(1.0, 1.05, 540, 860, 4.0), light=TREEL, sun=SUN_MORNING, fade_out=0.6)
    return [A, B, C, D, E, F, G, H_]



# ================================================================ S4 the second and the third morning (47.0-74.4)
def s4():
    wh = kbg.WILLOW_HANG
    th = kbg.TREE_HANG
    K = 0.9

    # A: the next morning the painting hangs on a willow by the stream (narration); the camera closes in on it
    A = Shot(5.4, willow(), lambda t: birds(t, 900, 380, n=4, s=0.7) + hanging(t, wh, K, seed=5), cam=cam_push(1.0, 1.18, wh[0], 760, 5.4), bg_par=1.0,
             light=TREEL, sun=SUN_MORNING, bloom=0.6, fade_in=0.5, fx=[Petals(16, 401)])

    # B: the worried lady snatches it and hides it behind her back; the cheerful one looks back: "Again?! Hide it, quick… before she sees it!"
    LB = L(52.4, "p2s4b")
    BX, BYF, BS = 770, 1750, 0.7
    top0 = (wh[0], wh[1] + 100 * K)
    rest = hand_at(LADY_B, "relaxed", -1, BX, BYF, BS)
    neck_b = BYF - 1290 * LADY_B["bs"] * BS

    def midB(t):
        reach = ease(t / 0.5)
        u = ease((t - 0.5) / 0.3)                  # lifted off
        v = ease((t - 0.8) / 0.4)                  # swung round towards her back
        cx = lerp(top0[0] + 2 * u, BX - 60, v); top = lerp(top0[1] - 20 * u, neck_b + 120, v)
        edge = (cx + PW * K / 2 - 6, top + PH * K * 0.3)
        armR = arm_between(LADY_B, feet_ik(LADY_B, BX, BYF, BS, lerp(rest[0], edge[0], reach), lerp(rest[1], edge[1], reach), down="auto"), "relaxed",
                           ease((t - 1.1) / 0.3), -1)
        bq = P(turn=-0.3 if t < 1.0 else 0.3, gx=-0.6 if t < 1.0 else 0.8, gy=-0.5 if t < 0.9 else 0.0, brow=0.8, furrow=-0.2, sad=0.3, armR=armR,
               armL=arm_between(LADY_B, "relaxed", "hip", ease((t - 1.1) / 0.3), 1), wind=0.4, blink=blink_at(t, 51), breathe=math.sin(t * 3))
        aq = tp(LB, t, 52, legs="walk" if t < 0.6 else "stand", phase=t * 6, turn=0.35, gx=0.9, gy=-0.1, brow=0.85, furrow=-0.3,
                armL="relaxed", armR="chest", wind=0.5)
        ax = lerp(150, 250, ease(t / 0.6))
        o = shadow(ax, 1700, 0.64) + at_feet(LADY_A, aq, t, ax, 1700, 0.64)
        if t < 1.1:
            pic = hanging(t + 5.4, wh, K, seed=5, amp=1.0) if t < 0.5 else portrait(cx, top, K, 0.0)
            behind = t < 0.5
            return o + (pic if behind else "") + shadow(BX, BYF, BS) + at_feet(LADY_B, bq, t, BX, BYF, BS) + ("" if behind else pic)
        return o + portrait(BX - 95, neck_b + 250 * BS, BS * 0.95, -16.0, back=True) + shadow(BX, BYF, BS) + at_feet(LADY_B, bq, t, BX, BYF, BS)
    B = Shot(3.4, willow(), midB, cam=cam_push(1.0, 1.03, 700, 900, 3.4), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5, fx=[Petals(12, 402)])

    # C: the third morning: Shirin walks alone across the meadow to the plane tree, where the painting hangs again (narration)
    mt = meadow(tall=True)
    camC = cam_push(1.0, 1.04, 540, 1500, 5.6, 0, 0, -480, -480)
    ah = kbg.ARM_HANG
    KW = 0.57

    def midC(t):
        u = ease(t / 5.0)
        x = lerp(1010, 650, u); yf = lerp(1660, 1640, u)
        q = P(legs="walk" if t < 5.0 else "stand", phase=t * 4.0, turn=-0.35, gx=-0.7, gy=-0.3, smile=0.2, brow=0.6, armL="relaxed", armR="relaxed",
              wind=0.4, blink=blink_at(t, 53), breathe=math.sin(t * 2))
        return (portrait(ah[0], ah[1] + 100 * KW, KW, 1.6 * math.sin(t * 1.25), pivot=ah) + shadow(x, yf, 0.42)
                + at_feet(SHIRIN, q, t, x, yf, 0.42))
    C = Shot(5.6, mt, midC, cam=camC, bg_par=1.0, light=MORNING, sun=SUN_MORNING, bloom=0.5, fade_in=0.4,
             fx=[Motes(30, 403, (255, 240, 210), (0, 300, W, 1500), (6, -3), amax=60)])

    # D: she lifts it down herself and holds it up beside her face: "This time, nobody will take you away from me." — then hugs it
    LD = L(61.4, "p2s4d")
    SX, SYF, SS = 790, 1700, 0.66
    neck_s = SYF - 1290 * SHIRIN["bs"] * SS
    restS = hand_at(SHIRIN, "relaxed", -1, SX, SYF, SS)
    chestS = [hand_at(SHIRIN, h, sd, SX, SYF, SS) for h, sd in ((HUG_R, -1), (HUG_L, 1))]
    hugS = ((chestS[0][0] + chestS[1][0]) / 2, (chestS[0][1] + chestS[1][1]) / 2 - 20 * SS)
    ht = (th[0], th[1] + 100 * K)

    def picD(t):
        """the painting's centre and size: hanging, lifted off (0.8-1.1), held up beside her face (1.1-1.8), to her chest (3.6-4.2)"""
        x0, y0 = ht[0], ht[1] + PH * K / 2
        u = ease((t - 0.8) / 0.3); v = ease((t - 1.1) / 0.7); w = ease((t - 3.6) / 0.6)
        x, y = x0 + 4 * u, y0 - 22 * u
        x, y = lerp(x, SX - 190, v), lerp(y, neck_s - 120, v)
        return lerp(x, hugS[0], w), lerp(y, hugS[1], w), lerp(K, SS * 0.95, w)

    def midD(t):
        cx, cy, kk = picD(t)
        reach = ease((t - 0.1) / 0.6)
        turn = ease((t - 3.7) / 0.4)                                             # the board turns its back to us
        edge = (cx + PW * kk / 2 + 6, cy - PH * kk * 0.1)
        armR = feet_ik(SHIRIN, SX, SYF, SS, lerp(restS[0], edge[0], reach), lerp(restS[1], edge[1], reach), down="auto")
        armR = arm_between(SHIRIN, armR, HUG_R, ease((t - 3.6) / 0.55), -1)
        armL = arm_between(SHIRIN, "relaxed", HUG_L, ease((t - 3.5) / 0.6), 1)
        q = tp(LD, t, 54, turn=-0.3, gx=-0.75, gy=-0.5 if t < 1.2 else -0.1, brow=0.6, furrow=-0.3, smile=0.2 + 0.35 * ease((t - 1.6) / 0.8),
               armR=armR, armL=armL, wind=0.4)
        o = ""
        if t < 0.8:
            o += hanging(t + 3.0, th, K, seed=1, amp=1.0)
        o += shadow(SX, SYF, SS) + at_feet(SHIRIN, q, t, SX, SYF, SS)
        if t >= 0.8:
            o += flipped(cx, cy, kk, turn)
            half = PW * kk / 2 * max(0.03, abs(math.cos(math.pi * turn)))
            if turn < 0.5:
                o += grip(SHIRIN, SS, cx + half, cy - PH * kk * 0.1, 1)
            else:
                o += grip(SHIRIN, SS, cx - half, cy + 20 * SS, -1) + grip(SHIRIN, SS, cx + half, cy + 20 * SS, 1)
        return o
    D = Shot(4.6, tree(), midD, fg=trunk(), cam=cam_push(1.0, 1.06, 700, 820, 4.6), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(12, 404)])

    # E: holding it to her chest, she looks round and calls: "Who painted this? Come out! I won't hurt you."
    LE = L(66.0, "p2s4e")

    def midE(t):
        look = math.sin(t * 1.5)
        q = tp(LE, t, 55, turn=-0.3 + 0.35 * look, gx=-0.8 + 1.2 * (0.5 + 0.5 * look), gy=-0.1, brow=0.8, furrow=0.1, smile=0.0, armR=HUG_R,
               armL=HUG_L, wind=0.5)
        return shadow(SX, SYF, SS) + at_feet(SHIRIN, q, t, SX, SYF, SS) + hugged_both(SHIRIN, q, SX, SYF, SS)
    E = Shot(4.2, tree(), midE, fg=trunk(), cam=cam_push(1.25, 1.3, 790, 760, 4.2), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(12, 405)])

    # F: Shapur steps out from behind the trunk and bows: "I did, Princess. My name is Shapur."
    LF = L(70.2, "p2s4f")

    def midF(t):
        u = ease(t / 1.2)
        x = lerp(60, 360, u)
        bow = ease((t - 1.5) / 0.4) * (1 - ease((t - 2.4) / 0.5))
        pq = tp(LF, t, 56, legs="walk" if 0.05 < t < 1.2 else "stand", phase=t * 4.4, turn=0.35, gx=0.75, gy=0.0 + 0.5 * bow, nod=14 * bow, smile=0.6,
                brow=0.5, armR="chest" if t > 1.4 else "relaxed", armL="relaxed", wind=0.4)
        q = P(turn=-0.35, gx=-0.8, gy=0.0, brow=0.95 - 0.4 * ease((t - 2.4) / 0.8), furrow=-0.4, mouth_o=0.25 * (1 - ease((t - 1.0) / 0.6)), armR=HUG_R,
              armL=HUG_L, wind=0.4, blink=blink_at(t, 57), breathe=math.sin(t * 2.4))
        return (shadow(x, 1680, 0.66) + at_feet(SHAPUR, pq, t, x, 1680, 0.66)
                + shadow(830, 1700, SS) + at_feet(SHIRIN, q, t, 830, 1700, SS) + hugged_both(SHIRIN, q, 830, 1700, SS))
    F = Shot(4.2, tree(), midF, fg=trunk(), cam=cam_push(1.0, 1.04, 600, 900, 4.2), bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.5,
             fx=[Petals(12, 406)])
    return [A, B, C, D, E, F]


def dust_trail(t, x, y, s, flip=False, col="#d8c8a4"):
    """puffs of dust kicked up behind a galloping horse (mid-layer coords; the horse's hind feet at about x, ground y)"""
    o = ""
    d = 1 if flip else -1
    for k in range(9):
        age = (t * 2.2 + k / 9) % 1.0
        px = x + d * (60 + 520 * age) * s + 14 * math.sin(k * 2.3)
        py = y - 10 - 90 * age * s
        r = (18 + 60 * age) * s
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{col}" opacity="{0.32 * (1 - age):.3f}"/>'
    return o


def hugged_both(S, q, x, yf, s):
    """the painting held to the chest with both arms (armR=HUG_R, armL=HUG_L), its back to us, the fingers round its side edges"""
    hr = hand_at(S, HUG_R, -1, x, yf, s); hl = hand_at(S, HUG_L, 1, x, yf, s)
    cx, cy = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 - 20 * s
    k = s * 0.95
    return (portrait(cx, cy - PH * k / 2, k, 0.0, back=True) + grip(S, s, cx - PW * k / 2, cy + 20 * s, -1) + grip(S, s, cx + PW * k / 2, cy + 20 * s, 1))


# ================================================================ S5 the prince's ring (74.4-105.2)
def s5():
    tb = tree(blur=7)
    yf_c = lambda y, s, S: y + FEET * S["bs"] * s           # feet of a person placed with at_neck at (x, y, s)

    # A: Shirin close, the painting held to her: "Then tell me, Shapur. Who is he?"
    LA = L(74.4, "p2s5a")

    def midA(t):
        q = tp(LA, t, 61, turn=-0.25, gx=-0.6 if t < 2.2 else 0.0, gy=0.0 if t < 2.2 else 0.55, brow=0.7, furrow=-0.3, smile=0.1, armR=HUG_R,
               armL=HUG_L, wind=0.4)
        return at_neck(SHIRIN, q, t, 560, 1000, 1.05) + hugged_both(SHIRIN, q, 560, yf_c(1000, 1.05, SHIRIN), 1.05)
    A = Shot(3.8, tb, midA, cam=cam_push(1.0, 1.04, 560, 860, 3.8), light=TREEL, sun=SUN_MORNING)

    # B: Shapur close: "He is Khosrow, the prince of Iran… and he loves you."
    LB = L(78.2, "p2s5b")
    B = Shot(5.2, tb, lambda t: shapur_close(t, LB, 62, smile=0.55 + 0.2 * ease((t - 3.2) / 0.5), brow=0.6, armR="chest" if t > 3.3 else "relaxed",
                                             armL="offer" if 0.4 < t < 2.6 else "relaxed", openL=True),
             cam=cam_push(1.0, 1.05, 540, 860, 5.2), light=TREEL, sun=SUN_MORNING)

    # C: Shirin close, astonished: "Loves me? But he has never seen me!"
    LC = L(83.4, "p2s5c")

    def midC(t):
        q = tp(LC, t, 63, turn=-0.25, gx=-0.6, gy=-0.05, brow=0.95, furrow=-0.5, smile=0.15 * ease((t - 1.8) / 0.6), armR=HUG_R, armL=HUG_L, wind=0.4)
        return at_neck(SHIRIN, q, t, 560, 1000, 1.05) + hugged_both(SHIRIN, q, 560, yf_c(1000, 1.05, SHIRIN), 1.05)
    C = Shot(3.0, tb, midC, cam=cam_push(1.0, 1.04, 560, 860, 3.0), light=TREEL, sun=SUN_MORNING)

    # D: Shapur close, gently: "I told him about you. Now he dreams of you every night."
    LD = L(86.4, "p2s5d")
    D = Shot(5.2, tb, lambda t: shapur_close(t, LD, 64, smile=0.45, brow=0.55, gx=0.5, armL="offer" if 1.6 < t < 4.4 else "relaxed", openL=True,
                                             armR="relaxed"),
             cam=cam_push(1.0, 1.05, 540, 860, 5.2), light=TREEL, sun=SUN_MORNING)

    # E: the two of them under the tree: he holds out a ring ("This is his ring. He sends it to you… with his heart."); she takes it
    LE = L(91.6, "p2s5e")
    PX, PYF, PS = 410, 1690, 0.66
    SX, SYF, SS = 800, 1700, 0.66
    GIVE = AU.RING_GIVEN - 91.6
    hand_p = hand_at(SHAPUR, ("ik", 250, 320, "auto"), 1, PX, PYF, PS)
    restS = hand_at(SHIRIN, "relaxed", -1, SX, SYF, SS)
    chestS = hand_at(SHIRIN, ("ik", -215, 130, "auto"), -1, SX, SYF, SS)          # beside the painting, so the ring stays in view

    def midE(t):
        offer = ease((t - 0.3) / 0.6)
        pq = tp(LE, t, 65, turn=0.35, gx=0.75, gy=0.1 if t < 1.6 else 0.4, smile=0.55, brow=0.5,
                armL=("ik", lerp(200, 250, offer), lerp(540, 320, offer), "auto") if t < GIVE + 0.6 else "relaxed", openL=True,
                propL="ring" if t < GIVE else None, armR="chest" if t > 2.6 else "relaxed", wind=0.4)
        reach = ease((t - (GIVE - 0.8)) / 0.8)
        back = ease((t - GIVE) / 0.7)
        if t < GIVE:
            tgt = (lerp(restS[0], hand_p[0] + 20, reach), lerp(restS[1], hand_p[1] - 40, reach))
        else:
            tgt = (lerp(hand_p[0] + 20, chestS[0], back), lerp(hand_p[1] - 40, chestS[1], back))
        armR = feet_ik(SHIRIN, SX, SYF, SS, *tgt, down="auto")
        sq = P(turn=-0.35, gx=-0.75, gy=0.25 if 1.0 < t < GIVE + 0.4 else 0.0, brow=0.8, furrow=-0.3, smile=0.2 + 0.3 * ease((t - GIVE) / 0.6),
               armR=armR, armL=HUG_L, propR="ring" if t >= GIVE else None, wind=0.4, blink=blink_at(t, 66), breathe=math.sin(t * 2))
        return (shadow(PX, PYF, PS) + at_feet(SHAPUR, pq, t, PX, PYF, PS)
                + shadow(SX, SYF, SS) + at_feet(SHIRIN, sq, t, SX, SYF, SS) + hugged(SHIRIN, sq, SX, SYF, SS))
    ring_pos = lambda t: hand_at(SHAPUR, ("ik", 250, 320, "auto"), 1, PX, PYF, PS) if t < GIVE else tuple(
        lerp(hand_p[i] + (20, -40)[i], chestS[i], ease((t - GIVE) / 0.7)) for i in (0, 1))
    camE = cam_push(1.16, 1.22, 600, 820, 4.4)
    E = Shot(4.4, tree(), midE, fg=trunk(), cam=camE, bg_par=1.0, light=TREEL, sun=SUN_MORNING, bloom=0.6,
             fx=[Petals(12, 501), SoftLight(lambda t: cam_xy(camE, t, ring_pos(t)[0], ring_pos(t)[1] - 40), 60,
                                            lambda t: 0.9 * ease((t - 0.8) / 0.4), col=(255, 236, 170), a=0.8)])

    # F: Shirin close with the ring in her fingers; she looks at it, then up: "What should I do?"
    LF = L(96.0, "p2s5f")

    def ring_arm(t):
        return ("ik", -190, -10 + 6 * math.sin(t * 1.3), "auto")

    def midF(t):
        q = tp(LF, t, 67, turn=-0.2, gx=-0.45 if t < 2.2 else -0.7, gy=0.3 if t < 2.2 else -0.05, brow=0.6 + 0.3 * ease((t - 2.2) / 0.4), furrow=-0.4,
               smile=0.3 if t < 2.0 else 0.05, sad=0.15 * ease((t - 2.2) / 0.4), armR=ring_arm(t), propR="ring", armL=HUG_L, wind=0.4)
        return at_neck(SHIRIN, q, t, 560, 1000, 1.05) + hugged(SHIRIN, q, 560, yf_c(1000, 1.05, SHIRIN), 1.05)
    camF = cam_push(1.0, 1.05, 560, 860, 4.0)
    ringF = lambda t: hand_at(SHIRIN, ring_arm(t), -1, 560, 1000, 1.05, neck=True)
    F = Shot(4.0, tb, midF, cam=camF, light=TREEL, sun=SUN_MORNING, bloom=0.7,
             fx=[SoftLight(lambda t: cam_xy(camF, t, ringF(t)[0], ringF(t)[1] - 52), 80, lambda t: 0.6 + 0.3 * math.sin(t * 3), col=(255, 236, 170), a=0.7)])

    # G: Shapur close, smiling, pointing far away: "Come to Mada'in. Ride Shabdiz… nobody can catch him."
    LG = L(100.0, "p2s5g")
    G = Shot(5.2, tb, lambda t: shapur_close(t, LG, 68, smile=0.65, brow=0.6, gx=0.5 if t < 1.2 else 0.9, armL="point" if 0.3 < t < 2.6 else "relaxed",
                                             armR="relaxed"),
             cam=cam_push(1.0, 1.05, 540, 860, 5.2), light=TREEL, sun=SUN_MORNING, fade_out=0.6)
    return [A, B, C, D, E, F, G]


# ================================================================ S6 the night, the ride, Mada'in (105.2-135.6, end card 130.4)
def s6():
    # A: night in her pavilion: she sits by the lamp with the ring; the painting leans on a cushion: "Forgive me, Aunt… I have to go."
    tent = kbgc("rich_tent_night", lambda: lbg.rich_tent("night"))
    LA = L(105.2, "p2s6a")
    camA = cam_push(1.16, 1.24, 560, 900, 4.8)

    def midA(t):
        look = ease((t - 2.6) / 0.6)
        q = tp(LA, t, 71, legs="sit", turn=-0.1 + 0.4 * look, gx=-0.1 + 0.9 * look, gy=0.55 * (1 - look), brow=0.5, furrow=0.1 + 0.3 * look, sad=0.3 * (1 - look),
               smile=0.0, armR=("ik", 60, 240) if t < 2.6 else ("ik", lerp(60, 20, look), lerp(240, 340, look)), propR="ring", armL=("ik", 120, 330), wind=0.2)
        return (portrait(780, 1330 - PH * 0.55, 0.55, 6.0) + seated(SHIRIN, q, t, 500, 1330, 0.62))
    A = Shot(4.8, tent, midA, cam=camA, light=NIGHTT, grade="fire", bloom=0.7, fade_in=0.5,
             fx=[SoftLight(lambda t: cam_xy(camA, t, *lbg.RICH_LAMP), 160, lambda t: 0.7 + 0.08 * math.sin(t * 9) * math.sin(t * 5.3), col=(255, 190, 110), a=0.5)])

    # B: before dawn by the tree: in her dark cloak she unties Shabdiz and strokes his neck: "Shabdiz… take me to Mada'in. Run like the wind!"
    LB = L(110.0, "p2s6b")
    HX0, HYF, HS = 70, 1740, 1.9
    SX, SYF, SS = 905, 1740, 0.66

    def midB(t):
        c = Ctx(lw_for(HS))
        hb = 10 * math.sin(t * 1.3) - 18 * ease((t - 4.6) / 0.4) * (1 - ease((t - 5.4) / 0.5))
        horse_svg = f'<g transform="translate({HX0},{HYF}) scale({HS})">{shabdiz(c, t, head_bob=hb)}</g>'
        stroke = math.sin(t * 2.2)
        neck_pt = (HX0 + HS * (230 + 10 * stroke), HYF - HS * (470 + 14 * stroke))
        q = tp(LB, t, 72, turn=-0.35, gx=-0.7, gy=-0.25, brow=0.6, furrow=0.2, smile=0.3, armR=feet_ik(SHIRIN_CLOAK, SX, SYF, SS, *neck_pt, down=True),
               armL=("ik", 120, 330), wind=0.7)
        bit = (HX0 + HS * 384, HYF - HS * 470 + HS * hb)
        hl = hand_at(SHIRIN_CLOAK, ("ik", 120, 330), 1, SX, SYF, SS)
        rein = f'<path d="M {bit[0]:.1f} {bit[1]:.1f} Q {(bit[0] + hl[0]) / 2:.1f} {max(bit[1], hl[1]) + 60:.1f} {hl[0]:.1f} {hl[1]:.1f}" stroke="#3a2414" stroke-width="5" fill="none"/>'
        return horse_svg + shadow(SX, SYF, SS, col="#101820", a=0.25) + at_feet(SHIRIN_CLOAK, q, t, SX, SYF, SS) + rein
    B = Shot(6.2, tree("dawn"), midB, fg=trunk("dawn"), cam=cam_push(1.0, 1.04, 760, 900, 6.2), bg_par=1.0, light=DAWNL, grade="night", bloom=0.5,
             fade_in=0.4, fade_out=0.3)

    # C: she gallops away at sunrise across the hills (a tracking shot; narration)
    strip = kbgc("hills_strip", kbg.hills_strip)
    camC = cam_push(1.45, 1.45, 540, 1900, 7.8)

    def bgC(t):
        off = int(lerp(0, 2300, t / 7.8))
        return strip.crop((off, 0, off + W, H))

    def midC(t):
        x = 470 + 30 * math.sin(t * 0.6)
        q = P(turn=0.4, gx=0.85, gy=0.0, smile=0.3, brow=0.6, furrow=0.2, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 73), legs="none")
        return (dust_trail(t, x - 60, 1530, 0.55) + walk_shadow(x, 1530, 0.55, right=True, col="#3a5a2a", a=0.2)
                + on_shabdiz(SHIRIN_CLOAK, q, t, x, 1530, 0.55, gait="gallop", seed=4))
    C = Shot(7.8, bgC, midC, cam=camC, bg_par=1.0, light=SUNRISE, sun=(900, 900, 900, (0.12, 0.08, 0.05)), bloom=0.6, fade_in=0.3,
             fx=[Motes(40, 601, (255, 236, 210), (0, 300, W, 1600), (-80, -4), amax=70)])

    # D1: Mada'in at dawn: far away, a rider comes out of the great arch (narration)
    md = kbgc("madain_dawn", lambda: kbg.madain("dawn"))

    def midD1(t):
        o = birds(t, 900, 520, n=5, s=0.7)
        u = ease(t / 3.0)
        y = lerp(1272, 1330, u)
        s = 0.19 * (y - 1216) / 384
        q = P(turn=0.0, gx=0.0, gy=0.2, armL="forward", armR="relaxed", wind=0.5, legs="none", blink=0.0)
        return o + mounted2(KHOSROW, q, t, 540, y, s / 0.31, gait="walk", seed=5, far_col=KHOSROW_FAR, **KHOSROW_HORSE)
    D1 = Shot(3.0, md, midD1, cam=cam_push(1.0, 1.05, 540, 1100, 3.0), light=DAWNK, sun=SUN_DAWNK, bloom=0.7, fade_in=0.3,
              fx=[Motes(30, 602, (255, 230, 200), (0, 900, W, 1700), (-8, -4), amax=70)])

    # D2: Khosrow on his white horse rides the other way across the plain (right to left: towards her road), looking back once; the end card
    rs = bgs.cached("kh_ride_strip", zbg.ride_strip)
    camD2 = cam_push(1.45, 1.47, 540, 1900, 8.6)

    def bgD2(t):
        off = int(lerp(2300, 300, t / 8.6))
        return rs.crop((off, 0, off + W, H))

    def midD2(t):
        x = 610 + 30 * math.sin(t * 0.6)
        back = ease((t - 0.8) / 0.5) * (1 - ease((t - 2.4) / 0.6))
        q = P(turn=0.4 - 0.75 * back, gx=0.85 - 1.6 * back, gy=0.0, brow=0.45, furrow=0.5, sad=0.2, smile=0.0, armL="forward", armR="forward", wind=1.0,
              blink=blink_at(t, 74), legs="none")
        return (dust_trail(t, x + 60, 1530, 0.55, flip=True) + walk_shadow(x, 1530, 0.55, right=False, col="#7a5a3a", a=0.2)
                + mounted2(KHOSROW, q, t, x, 1530, 0.55, gait="gallop", seed=6, flip=True, far_col=KHOSROW_FAR, **KHOSROW_HORSE))
    D2 = Shot(8.6, bgD2, midD2, cam=camD2, bg_par=1.0, light=DAWNK, sun=(980, 760, 900, (0.12, 0.08, 0.05)), bloom=0.6, fade_out=1.0,
              fx=[Motes(40, 603, (255, 236, 210), (0, 300, W, 1600), (80, -4), amax=70)])
    return [A, B, C, D1, D2]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
