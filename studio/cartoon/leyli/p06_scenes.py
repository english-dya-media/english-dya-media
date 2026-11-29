"""Part 6 · The Letters — 2D cartoon. Timing matches leyli/p06_audio.py
(scene starts s1 0, s2 8.3, s3 12.9, s4 40.4, s5 63.2, s6 94.4, s7 116.0; end card 129.0; total 134.2).
The meeting stays modest: Leyli stops ten steps away and nobody comes nearer. Ibn Salam's death is only told (the maid's news)."""
import math, random
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, blink_at, cam_push, Motes, svg_render
from chars import Ctx, FEET, SKINS, OUT, ARM_PRESETS, arm_pts, ik_angles
from stage import at_neck, at_feet, lw_for, Glow
import bgs, lbg
from cast import *
from p01_scenes import P, tp, bg, cam_xy, seated, body_xy, birds, SandWind, DUSKL, SUN_DUSK, DAYL, SUN_DAY, LAMPC
from p03_scenes import gazelles, seat_shadow, tear, majnun_sit_q
from p04_scenes import MOONIN
from p05_scenes import seat_ik, feet_ik, gz, staff_walk, walk_shadow
import p06_audio as AU

GROVEL = dict(DUSKL, ambient=(0.94, 0.84, 0.84))          # the grove at sunset (the sun low at the left)
GARDENL = dict(DAYL, ambient=(1.0, 0.98, 0.94))           # her garden by day
INK = "#2a1a12"
GZ6 = [(600, 1262, 0.95, 0.2), (175, 1236, 0.74, 0.6)]    # gazelles near Majnun on the dune (x, feet y, scale, look)
M_AT = (330, 1222, 0.62)                                   # Majnun sitting on the dune (as in parts 3-5)


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line said twice is taken at its first time after t0"""
    out = []
    for i in ids:
        ts_ = [t for lid, t in AU.LINES if lid == i and t >= t0 - 0.5]
        out.append((i, min(ts_) - t0))
    return out


# ---------------------------------------------------------------- hands, eyes, letters
def hand_at(S, preset, side, x, y, s, neck=False):
    """screen position of a hand of a person placed with at_feet(S, …, x, y, s) (neck=True: at_neck); side +1 = armL, -1 = armR
    (a copy of the helper in zahhak/p05_scenes.py)"""
    bs = S["bs"]
    if neck:
        y = y + FEET * bs * s
    shw = (150 if S["kind"] == "woman" else 172) * S["build"]
    sh = (side * shw * 0.92, 60)
    if isinstance(preset, tuple) and preset and preset[0] == "ik":
        a1, a2 = ik_angles(sh, (preset[1], preset[2]), 300, 270, side, len(preset) > 3 and preset[3] == "down")
    else:
        a1, a2 = ARM_PRESETS.get(preset, preset) if isinstance(preset, str) else preset
    e, h = arm_pts(sh, a1, a2, 300, 270, side)
    fa = a1 - a2
    hx, hy = h[0] + side * math.sin(math.radians(fa)) * 26, h[1] + math.cos(math.radians(fa)) * 26
    return x + s * bs * hx, y + s * (-FEET * bs + bs * hy)


def eye_xy(S, q, x, yneck, s, side):
    """screen position of an eye (side -1: the one on the left of the picture) of a person whose neck is at (x, yneck), scale s"""
    hs = S["hs"]
    hd = 34 if S["kind"] == "boy" else (14 if S["kind"] == "woman" else 0)
    bob = 3 * q.get("breathe", 0.0)
    return x + s * hs * (side * 40 + 12 * q["turn"]), yneck + s * (hd + q["nod"] + 1.4 * bob - 178 * hs)


def tears(S, q, x, yneck, s, t, t0, both=True):
    """tears running from the eyes after t0"""
    o = ""
    for k, side in enumerate((-1, 1) if both else (-1,)):
        ex, ey = eye_xy(S, q, x, yneck, s, side)
        o += tear(ex + side * 4 * s, ey + 22 * s, t, t0 + 1.1 * k, 0.75 * s / 1.05 + 0.25)
    return o


def script_row(seed, xr, xl, y, sc=1.0):
    """one line of handwriting in an Arabic-like script, from the right (xr) to the left (xl): words as lists of points, and dots"""
    r = random.Random(seed)
    words, dots = [], []
    x = xr
    while x > xl + 20 * sc:
        wl = r.uniform(50, 130) * sc
        xe = max(xl, x - wl)
        ph = r.uniform(0, 6.3)
        pts = []
        xx = x
        while xx > xe:
            k = x - xx
            yy = y + 5 * sc * math.sin(k * 0.17 / sc + ph) * (0.6 + 0.4 * math.sin(k * 0.05 / sc))
            pts.append((xx, yy))
            if r.random() < 0.05:                    # a tall stroke (alif, lam)
                pts += [(xx - 1, y - 24 * sc), (xx - 2, yy)]
            if r.random() < 0.035:
                dots.append((xx, y + r.choice((-15, 13)) * sc))
            xx -= 5 * sc
        if r.random() < 0.6:                          # the tail of the last letter dips below the line
            pts += [(xe - 6 * sc, y + 10 * sc), (xe - 16 * sc, y + 6 * sc)]
        words.append(pts)
        x = xe - r.uniform(12, 26) * sc
    return words, dots


def quad_at(q, u, v):
    """a point of the quad q = (tl, tr, br, bl) at u across, v down"""
    tl, tr, br, bl = q
    top = (lerp(tl[0], tr[0], u), lerp(tl[1], tr[1], u)); bot = (lerp(bl[0], br[0], u), lerp(bl[1], br[1], u))
    return lerp(top[0], bot[0], v), lerp(top[1], bot[1], v)


def paper_svg(q, lw=1.0, fold=True):
    tl, tr, br, bl = q
    o = (f'<path d="M {tl[0]:.1f} {tl[1]:.1f} L {tr[0]:.1f} {tr[1]:.1f} L {br[0]:.1f} {br[1]:.1f} L {bl[0]:.1f} {bl[1]:.1f} Z" fill="#f0e2bc" '
         f'stroke="{OUT}" stroke-width="{2.4 * lw:.1f}"/>')
    if fold:                                          # the creases of a letter that was rolled and folded
        for v in (0.34, 0.67):
            a, b = quad_at(q, 0.02, v), quad_at(q, 0.98, v)
            o += f'<path d="M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}" stroke="#c8b088" stroke-width="{2 * lw:.1f}" opacity="0.7"/>'
    return o


class Writing:
    """the rows of a letter on a paper quad; draw(u) shows the writing up to u (0..n_rows, rows from the top, each from right to left) and
    returns the svg and the pen tip"""
    def __init__(self, q, rows=8, seed=0, sc=1.0, v0=0.12, v1=0.86):
        self.q, self.rows = q, []
        for k in range(rows):
            v = v0 + (v1 - v0) * k / max(1, rows - 1)
            (xr, yr), (xl, yl) = quad_at(q, 0.9, v), quad_at(q, 0.1, v)
            words, dots = script_row(seed * 50 + k, xr, xl, (yr + yl) / 2, sc)
            self.rows.append((words, dots, yr - yl, xr, xl))
        self.sc = sc

    def draw(self, u, back=False, lw=1.0, alpha=0.85):
        o, tip = "", None
        for k, (words, dots, tiltv, xr, xl) in enumerate(self.rows):
            f = 1.0 if k < int(u) else (u - int(u) if k == int(u) else 0.0)
            if f <= 0:
                break
            n_all = sum(len(w) for w in words)
            n = int(f * n_all)
            for w in words:
                if n <= 0:
                    break
                pts = w[:n]
                n -= len(w)
                tilt = lambda x, y: (x, y + tiltv * (x - xl) / max(1, xr - xl) - tiltv / 2)
                pts = [tilt(*p) for p in pts]
                if back:
                    pts = [(xr + xl - x, y) for x, y in pts]
                if len(pts) > 1:
                    o += (f'<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" stroke="{INK}" stroke-width="{2.6 * lw * self.sc:.1f}" '
                          f'fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{alpha:.2f}"/>')
                tip = pts[-1]
            for dx, dy in dots:
                if f >= 1.0 or (tip and dx >= tip[0] and not back):
                    x, y = (xr + xl - dx, dy) if back else (dx, dy)
                    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 * lw * self.sc:.1f}" fill="{INK}" opacity="{alpha:.2f}"/>'
        return o, tip


def held_letter(S, q, x, y, s, neck=True, h=170, seed=1, back=True):
    """the open letter held by its top corners in both hands of S (placed with at_neck at (x, y), or at_feet with neck=False);
    back=True: we see its back, the writing showing faintly through. Draw it after the person: two thumbs hold it."""
    hr = hand_at(S, q["armR"], -1, x, y, s, neck=neck)
    hl = hand_at(S, q["armL"], 1, x, y, s, neck=neck)
    hh = h * s
    tl, tr = (hr[0] - 4, hr[1] - 10 * s), (hl[0] + 4, hl[1] - 10 * s)
    bl, br = (tl[0] + 10 * s, tl[1] + hh), (tr[0] - 10 * s, tr[1] + hh)
    quad = (tl, tr, br, bl)
    o = paper_svg(quad, lw=max(0.6, s * 1.2))
    o += Writing(quad, rows=7, seed=seed, sc=max(0.35, s * 0.8)).draw(7, back=back, lw=max(0.6, s), alpha=0.22 if back else 0.85)[0]
    sk = SKINS[S["skin"]]
    for (hx, hy), sd in ((hr, -1), (hl, 1)):
        o += (f'<ellipse cx="{hx - sd * 6 * s:.1f}" cy="{hy - 12 * s:.1f}" rx="{22 * s:.1f}" ry="{15 * s:.1f}" fill="{sk[0]}" stroke="{OUT}" '
              f'stroke-width="{max(1.2, 3 * s):.1f}"/>')
    return o


def chest_letter(S, q, x, yneck, s, seed=1, w=190, h=200):
    """the open letter pressed to the heart: a sheet on the chest, the hands (both arms "chest") over it"""
    cx, cy = x + 12 * s, yneck + 215 * s
    quad = ((cx - w / 2 * s, cy - h / 2 * s), (cx + w / 2 * s, cy - h / 2 * s - 8 * s), (cx + w / 2 * s + 6 * s, cy + h / 2 * s), (cx - w / 2 * s + 4 * s, cy + h / 2 * s + 6 * s))
    o = paper_svg(quad, lw=max(0.6, s * 1.2)) + Writing(quad, rows=6, seed=seed, sc=max(0.35, s * 0.8)).draw(6, back=True, lw=max(0.6, s), alpha=0.22)[0]
    sk = SKINS[S["skin"]]
    for side, key in ((-1, "armR"), (1, "armL")):
        if q[key] == "chest":
            hx, hy = hand_at(S, "chest", side, x, yneck, s, neck=True)
            o += (f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{36 * s:.1f}" ry="{28 * s:.1f}" fill="{sk[0]}" stroke="{OUT}" stroke-width="{max(1.2, 3 * s):.1f}"/>'
                  f'<path d="M {hx - 20 * s:.1f} {hy + 4 * s:.1f} q {20 * s:.1f} {8 * s:.1f} {40 * s:.1f} 0" stroke="{sk[1]}" stroke-width="{max(1, 2.4 * s):.1f}" fill="none"/>')
    return o


def front_letter(S, q, x, yneck, s, seed=1, w=230, h=190):
    """the open letter held up in front of the chest by its bottom corners (both arms "hold_baby"), its back towards us"""
    hr = hand_at(S, q["armR"], -1, x, yneck, s, neck=True)
    hl = hand_at(S, q["armL"], 1, x, yneck, s, neck=True)
    cx, by = (hr[0] + hl[0]) / 2, max(hr[1], hl[1]) + 10 * s
    quad = ((cx - 0.44 * w * s, by - h * s), (cx + 0.44 * w * s, by - h * s - 4 * s), (cx + 0.5 * w * s, by), (cx - 0.5 * w * s, by + 3 * s))
    o = paper_svg(quad, lw=max(0.6, s * 1.2)) + Writing(quad, rows=6, seed=seed, sc=max(0.35, s * 0.8)).draw(6, back=True, lw=max(0.6, s), alpha=0.22)[0]
    sk = SKINS[S["skin"]]
    for (hx, hy), sd in ((hr, -1), (hl, 1)):
        o += (f'<ellipse cx="{hx + sd * 8 * s:.1f}" cy="{hy - 4 * s:.1f}" rx="{30 * s:.1f}" ry="{24 * s:.1f}" fill="{sk[0]}" stroke="{OUT}" '
              f'stroke-width="{max(1.2, 3 * s):.1f}"/>'
              f'<ellipse cx="{hx + sd * 2 * s:.1f}" cy="{hy - 22 * s:.1f}" rx="{11 * s:.1f}" ry="{16 * s:.1f}" fill="{sk[0]}" stroke="{OUT}" '
              f'stroke-width="{max(1.0, 2.4 * s):.1f}"/>')
    return o


POV_Q = ((220, 446), (860, 420), (888, 1000), (192, 1014))       # the letter held up in front of the reader (his or her view)


def pov_letter(dur, bgimg, sleeve, cuff, skin, seed, light=None, sun=None, fx=(), grade="warm", fade_in=0.0, fade_out=0.0, cam=None):
    """the reader's view: the open letter held up in two hands (sleeves from the bottom corners), the writing on it"""
    wr = Writing(POV_Q, rows=8, seed=seed, sc=1.3)
    sk = SKINS[skin]
    cam = cam or cam_push(1.0, 1.06, 540, 700, dur)

    def mid(t):
        dy = 6 * math.sin(t * 1.3); dx = 4 * math.sin(t * 0.9)
        q = tuple((x + dx, y + dy) for x, y in POV_Q)
        o = ""
        hands = []
        for sd, (a, b) in ((-1, (q[0], q[3])), (1, (q[1], q[2]))):
            hx, hy = lerp(a[0], b[0], 0.55) + sd * 6, lerp(a[1], b[1], 0.55)
            hands.append((sd, hx, hy))
            ex, ey = (hx + sd * 330, 2080)
            nx, ny = -(ey - hy), (ex - hx)
            nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
            w0, w1 = 70, 120
            sl = [(hx + sd * 40 + nx * w0, hy + 60 + ny * w0), (ex + nx * w1, ey + ny * w1), (ex - nx * w1, ey - ny * w1),
                  (hx + sd * 40 - nx * w0, hy + 60 - ny * w0)]
            o += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in sl) + f' Z" fill="{sleeve}" stroke="{OUT}" stroke-width="3.4"/>'
            cx0, cy0 = hx + sd * 40 + (ex - hx) * 0.08, hy + 60 + (ey - hy) * 0.08
            o += (f'<path d="M {cx0 + nx * (w0 + 6):.1f} {cy0 + ny * (w0 + 6):.1f} L {cx0 - nx * (w0 + 6):.1f} {cy0 - ny * (w0 + 6):.1f}" '
                  f'stroke="{cuff}" stroke-width="34" stroke-linecap="round"/>')
            o += (f'<ellipse cx="{hx + sd * 30:.1f}" cy="{hy:.1f}" rx="58" ry="84" fill="{sk[0]}" stroke="{OUT}" stroke-width="3.4"/>'
                  f'<path d="M {hx + sd * 60:.1f} {hy - 60:.1f} C {hx + sd * 76:.1f} {hy - 20:.1f}, {hx + sd * 76:.1f} {hy + 30:.1f}, {hx + sd * 58:.1f} {hy + 66:.1f}" '
                  f'stroke="{sk[1]}" stroke-width="4" fill="none"/>')
        o += (f'<path d="M {q[0][0] + 18:.1f} {q[0][1] + 22:.1f} L {q[1][0] + 18:.1f} {q[1][1] + 22:.1f} L {q[2][0] + 18:.1f} {q[2][1] + 22:.1f} '
              f'L {q[3][0] + 18:.1f} {q[3][1] + 22:.1f} Z" fill="#1a0806" opacity="0.25"/>')
        o += paper_svg(q, lw=1.5) + Writing(q, rows=8, seed=seed, sc=1.3).draw(8)[0]
        for sd, hx, hy in hands:            # thumbs over the paper's edges
            o += (f'<ellipse cx="{hx - sd * 22:.1f}" cy="{hy - 8:.1f}" rx="44" ry="26" transform="rotate({sd * 20},{hx - sd * 22:.1f},{hy - 8:.1f})" '
                  f'fill="{sk[0]}" stroke="{OUT}" stroke-width="3.2"/>'
                  f'<ellipse cx="{hx - sd * 46:.1f}" cy="{hy - 10:.1f}" rx="14" ry="11" fill="{sk[2]}" opacity="0.7"/>')
        return o
    return Shot(dur, bgimg, mid, cam=cam, bg_par=0.4, light=light or dict(rim=(0, 0)), sun=sun, fx=list(fx), grade=grade, fade_in=fade_in,
                fade_out=fade_out, bloom=0.4)


def writing_hand(px, py, col, cuff, skin="tan", lift=0.0):
    """a hand writing with a reed pen whose tip is at (px, py); the sleeve comes in from the bottom right (after zahhak/p07_scenes.py)"""
    sk = SKINS[skin]
    tx, ty = px, py - 40 * lift
    hx, hy = tx + 96, ty + 104
    ux, uy = 0.66, 0.75
    nx, ny = -uy, ux
    w0, w1, Ln = 62, 84, 1000
    pts = [(hx + ux * 40 + nx * w0, hy + uy * 40 + ny * w0), (hx + ux * Ln + nx * w1, hy + uy * Ln + ny * w1),
           (hx + ux * Ln - nx * w1, hy + uy * Ln - ny * w1), (hx + ux * 40 - nx * w0, hy + uy * 40 - ny * w0)]
    sleeve = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    c0 = (hx + ux * 52 + nx * (w0 + 6), hy + uy * 52 + ny * (w0 + 6)); c1 = (hx + ux * 52 - nx * (w0 + 6), hy + uy * 52 - ny * (w0 + 6))
    shadow = (f'<g opacity="0.25" transform="translate(30,26)"><path d="{sleeve}" fill="#1a0806"/>'
              f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="70" ry="54" transform="rotate(-40,{hx:.1f},{hy:.1f})" fill="#1a0806"/></g>')
    return (shadow + f'<path d="{sleeve}" fill="{col}" stroke="{OUT}" stroke-width="3.4"/>'
            f'<path d="M {pts[0][0]:.1f} {pts[0][1]:.1f} L {pts[1][0]:.1f} {pts[1][1]:.1f}" stroke="#000" stroke-width="18" opacity="0.18"/>'
            f'<path d="M {c0[0]:.1f} {c0[1]:.1f} L {c1[0]:.1f} {c1[1]:.1f}" stroke="{cuff}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M {tx:.1f} {ty:.1f} L {hx + 24:.1f} {hy + 2:.1f}" stroke="#a8743a" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M {tx:.1f} {ty:.1f} L {tx + 14:.1f} {ty + 16:.1f}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<ellipse cx="{hx + 4:.1f}" cy="{hy + 2:.1f}" rx="66" ry="50" transform="rotate(-40,{hx + 4:.1f},{hy + 2:.1f})" fill="{sk[0]}" stroke="{OUT}" stroke-width="3.4"/>'
            f'<path d="M {hx - 40:.1f} {hy - 10:.1f} C {hx - 30:.1f} {hy + 20:.1f}, {hx - 6:.1f} {hy + 38:.1f}, {hx + 22:.1f} {hy + 44:.1f}" stroke="{sk[1]}" stroke-width="4" fill="none"/>'
            f'<ellipse cx="{hx - 26:.1f}" cy="{hy - 26:.1f}" rx="26" ry="17" transform="rotate(-40,{hx - 26:.1f},{hy - 26:.1f})" fill="{sk[2]}" stroke="{OUT}" stroke-width="3"/>')


PAPER_Q = ((190, 370), (900, 340), (940, 960), (150, 990))      # the letter lying on the rug or on the sand in the inserts


def write_insert(dur, bgimg, col, cuff, skin, seed, rows0=2.0, rows1=4.6, light=None, sun=None, fx=(), grade="warm", fade_in=0.0,
                 fade_out=0.0, shadow_col="#1a0806"):
    """a hand writing a letter on a sheet, seen from above: the rows from rows0 to rows1 are written during the shot (right to left)"""
    wr = Writing(PAPER_Q, rows=8, seed=seed, sc=1.25)
    cam = cam_push(1.0, 1.05, 540, 700, dur)

    def mid(t):
        u = lerp(rows0, rows1, min(1.0, t / (dur - 0.4)))
        ink, tip = wr.draw(u)
        sh = (f'<path d="M {PAPER_Q[0][0] + 16} {PAPER_Q[0][1] + 20} L {PAPER_Q[1][0] + 16} {PAPER_Q[1][1] + 20} L {PAPER_Q[2][0] + 16} {PAPER_Q[2][1] + 20} '
              f'L {PAPER_Q[3][0] + 16} {PAPER_Q[3][1] + 20} Z" fill="{shadow_col}" opacity="0.3"/>')
        o = sh + paper_svg(PAPER_Q, lw=1.4) + ink
        if tip is None:
            tip = quad_at(PAPER_Q, 0.9, 0.12)
        frac = u - int(u)
        lift = 1.0 if frac > 0.97 or frac < 0.02 else 0.0           # the pen lifts between rows
        wob = 3 * math.sin(t * 23) + 2 * math.sin(t * 37)
        return o + writing_hand(tip[0] + wob, tip[1] + wob * 0.4, col, cuff, skin, lift=lift)
    return Shot(dur, bgimg, mid, cam=cam, bg_par=1.0, light=light or dict(rim=(0, 0)), sun=sun, fx=list(fx), grade=grade, fade_in=fade_in,
                fade_out=fade_out, bloom=0.4)


def reed_pen(x, y, s=1.0, ang=-30):
    """a reed pen held up in a fist at (x, y)"""
    a = math.radians(ang)
    ex, ey = x + math.sin(a) * 120 * s, y - math.cos(a) * 120 * s
    return (f'<path d="M {x - math.sin(a) * 30 * s:.1f} {y + math.cos(a) * 30 * s:.1f} L {ex:.1f} {ey:.1f}" stroke="{OUT}" stroke-width="{12 * s:.1f}" stroke-linecap="round"/>'
            f'<path d="M {x - math.sin(a) * 30 * s:.1f} {y + math.cos(a) * 30 * s:.1f} L {ex:.1f} {ey:.1f}" stroke="#b8843a" stroke-width="{7.5 * s:.1f}" stroke-linecap="round"/>'
            f'<path d="M {ex:.1f} {ey:.1f} L {ex + math.sin(a) * 16 * s:.1f} {ey - math.cos(a) * 16 * s:.1f}" stroke="{INK}" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>')


# ---------------------------------------------------------------- people
def leyli_q(lines, t, seed, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.1, sad=0.6, brow=0.8, furrow=-0.4, armL="relaxed", armR="relaxed", wind=0.3)
    base.update(kw)
    return tp(list(lines), t, seed, **base)


def leyli_close(t, lines, seed, x=540, y=1000, s=1.05, tear_t=None, mouth=0.0, extra="", **kw):
    """Leyli close (head and shoulders); tear_t: tears from then"""
    q = leyli_q(lines, t, seed, **kw)
    q["mouth_o"] = max(q["mouth_o"], mouth)
    o = at_neck(LEYLI_W, q, t, x, y, s) + extra
    if tear_t is not None:
        o += tears(LEYLI_W, q, x, y, s, t, tear_t)
    return o


def majnun_close(t, lines, seed, x=540, y=1000, s=1.05, tear_t=None, mouth=0.0, **kw):
    """Majnun close (head and shoulders), crying when tear_t is given"""
    base = dict(turn=0.25, gx=0.6, gy=0.1, sad=0.6, brow=0.8, furrow=-0.4, armL="relaxed", armR="relaxed", wind=0.6)
    base.update(kw)
    q = tp(list(lines), t, seed, **base)
    q["mouth_o"] = max(q["mouth_o"], mouth)
    o = at_neck(MAJNUN, q, t, x, y, s)
    if tear_t is not None:
        o += tears(MAJNUN, q, x, y, s, t, tear_t)
    return o


def grove_bg(pal="dusk", blur=0):
    return bg(f"grove_{pal}", lambda: lbg.grove(pal), blur)


# ================================================================ S1 the hook (0-8.3): the palm grove at sunset; ten steps
LY_AT = (770, 1262, 0.36)          # Leyli by her palm (x, feet y, scale)
MJ_AT = (250, 1336, 0.56)          # Majnun standing at the left, nearer to us
OM_AT = (505, 1150, 0.25)          # the old messenger waiting by the wall


def grove_wide(t, lines_l=(), lines_m=(), seed=0, walk_in=None, walk_out=None, old_man=True, m_kw=None, l_kw=None):
    """the wide shot of the meeting: Majnun at the left, Leyli by her palm at the right, ten steps between them; walk_in (t0, t1): she
    comes in from the right; walk_out (t0, t1): she walks away to the right"""
    lx, ly, ls = LY_AT
    walking = False
    turn_l = -0.35
    if walk_in and t < walk_in[1]:
        u = ease((t - walk_in[0]) / (walk_in[1] - walk_in[0]))
        lx = lerp(1130, LY_AT[0], u); ly = lerp(1300, LY_AT[1], u); ls = lerp(0.39, LY_AT[2], u)
        walking = t > walk_in[0]
    if walk_out and t > walk_out[0]:
        u = ease((t - walk_out[0]) / (walk_out[1] - walk_out[0]))
        lx = lerp(LY_AT[0], 1180, u); ly = lerp(LY_AT[1], 1238, u); ls = lerp(LY_AT[2], 0.33, u)
        walking = u < 1
        turn_l = 0.35
    lq = dict(legs="walk" if walking else "stand", phase=t * 4.2, turn=turn_l, gx=-0.8 if turn_l < 0 else 0.7, gy=0.2, sad=0.6, brow=0.8,
              furrow=-0.4, armL="relaxed", armR="chest" if walk_out and t > walk_out[0] else "relaxed", wind=0.5)
    lq.update(l_kw or {})
    l = tp(list(lines_l), t, seed, **lq)
    mq = dict(turn=0.35, gx=0.8, gy=0.0, sad=0.5, brow=0.8, furrow=-0.3, armL="relaxed", armR="chest", wind=0.6)
    mq.update(m_kw or {})
    m = tp(list(lines_m), t, seed + 1, **mq)
    o = ""
    if old_man:
        oq = P(turn=0.1, gx=0.2, gy=0.3, brow=0.3, armL=("ik", 190, 520), propL="staff", armR="relaxed", wind=0.4, blink=blink_at(t, seed + 2),
               breathe=math.sin(t * 1.5))
        o += at_feet(OLD_MSG, oq, t, *OM_AT)
    o += walk_shadow(lx, ly, ls, right=True, col="#2a1a2a", a=0.2) + at_feet(LEYLI_W, l, t, lx, ly, ls)
    o += walk_shadow(MJ_AT[0], MJ_AT[1], MJ_AT[2], right=True, col="#2a1a2a", a=0.22) + at_feet(MAJNUN, m, t, *MJ_AT)
    return o


def s1():
    gd = grove_bg("dusk")
    gdb = grove_bg("dusk", 6)
    camA = cam_push(1.0, 1.05, 540, 1100, 2.4)

    def midA(t):
        return birds(t, 980, 470, n=4, s=0.7) + grove_wide(t, L(0.0, "p6s1a"), (), 1)
    A = Shot(2.4, gd, midA, cam=camA, light=GROVEL, sun=SUN_DUSK, bloom=0.6, fade_in=0.4,
             fx=[Motes(40, 101, (255, 220, 180), (0, 400, W, 1300), (-8, -3), amax=80)])

    camB = cam_push(1.0, 1.05, 540, 880, 2.85)

    def midB(t):
        return leyli_close(t, L(2.4, "p6s1a"), 2, turn=-0.3, gx=-0.7, gy=0.05, sad=0.7, tear_t=1.2, armR="chest" if t > 1.4 else "relaxed")
    B = Shot(2.85, gdb, midB, cam=camB, light=GROVEL, sun=SUN_DUSK, bloom=0.5)

    camC = cam_push(1.0, 1.06, 540, 880, 3.05)

    def midC(t):
        return majnun_close(t, L(5.25, "p6s1b"), 3, turn=0.3, gx=0.7, gy=-0.05, sad=0.6, smile=0.2 * ease((t - 1.6) / 0.8))
    C = Shot(3.05, gdb, midC, cam=camC, light=GROVEL, sun=SUN_DUSK, bloom=0.5, fade_out=0.6)
    return [A, B, C]


# ================================================================ S2 title (8.3-12.9): Majnun on the dune at dusk with the letter
def s2():
    dn = bg("dunes_dusk", lambda: lbg.dunes("dusk"))
    x, y, s = 540, 1560, 0.4             # below the title card's text, so that the cover shows him

    def mid(t):
        q = P(legs="sit", turn=0.2, gx=0.2, gy=0.8, sad=0.3, smile=0.2, brow=0.6, furrow=-0.2, armR="hold_baby", armL="hold_baby",
              wind=0.7, blink=blink_at(t, 21), breathe=math.sin(t * 1.4))
        yn = y - 575 * MAJNUN["bs"] * s
        return (birds(t, 860, 520, n=4, s=0.8) + gazelles(t, [(255, 1548, 0.58, 0.4), (850, 1534, 0.52, 0.1)]) + seat_shadow(x, y, 120)
                + seated(MAJNUN, q, t, x, y, s) + front_letter(MAJNUN, q, x, yn, s, seed=2))
    return [Shot(4.6, dn, mid, cam=cam_push(1.0, 1.04, 540, 1150, 4.6), sun=SUN_DUSK, light=DUSKL, bloom=0.7, fade_in=0.4, fade_out=0.5,
                 fx=[SandWind(140, 201, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.4),
                     Motes(30, 202, (255, 230, 210), (0, 900, W, 1600), (-8, -4), amax=70)])]


# ================================================================ S3 the letter (12.9-40.4)
D_M, D_O = (290, 1250, 0.7), (700, 1300, 0.6)      # Majnun sitting, the old messenger standing (two-shot on the dune)


def s3():
    dn = bg("dunes_dusk", lambda: lbg.dunes("dusk"))
    dnb = bg("dunes_dusk", lambda: lbg.dunes("dusk"), 6)

    # A: the old messenger holds out the letter; Majnun takes it (narration: "Leyli had written to him in secret.")
    LA = L(12.9, "p6s3a")
    camA = cam_push(1.0, 1.05, 520, 1000, 4.1)
    meet = (520, 880)
    give, back_ = 0.5, 1.5             # the hands meet at 0.5-1.2 s; the letter changes hands at 1.2

    def midA(t):
        mx, my, ms = D_M
        ox, oy, os_ = D_O
        reach = ease((t - 0.1) / 0.5)
        handed = t > 1.2
        o_hand = (lerp(ox - 120, meet[0] + 20, reach), lerp(oy - 560 * os_ / 0.6 * 0.6 - 200, meet[1], reach)) if not handed else \
            (lerp(meet[0] + 20, ox - 130, ease((t - 1.3) / 0.6)), lerp(meet[1], oy - 520, ease((t - 1.3) / 0.6)))
        m_take = ease((t - 0.5) / 0.5)
        m_hand = (lerp(mx + 150, meet[0] - 20, m_take), lerp(my - 120, meet[1] + 10, m_take)) if not handed else \
            (lerp(meet[0] - 20, mx + 60, ease((t - 1.3) / 0.7)), lerp(meet[1] + 10, my - 330, ease((t - 1.3) / 0.7)))
        oq = tp([], t, 31, turn=-0.35, gx=-0.7, gy=0.4, brow=0.4, smile=0.25, armR=feet_ik(OLD_MSG, ox, oy, os_, *o_hand, down=True),
                propR=None if handed else ("scroll", 70), armL=("ik", 190, 520), propL="staff", wind=0.6)
        mq = tp([], t, 32, legs="sit", turn=0.35, gx=0.7, gy=0.3 - 0.4 * m_take * (0 if handed else 1) + (0.5 if handed else 0), sad=0.3,
                brow=0.6 + 0.3 * m_take, furrow=-0.3, armL=seat_ik(MAJNUN, mx, my, ms, *m_hand, down=True), propL=("scroll", 70) if handed else None,
                armR=("ik", -170, 460), wind=0.6)
        return (seat_shadow(mx, my, 160) + seated(MAJNUN, mq, t, mx, my, ms)
                + walk_shadow(ox, oy, os_, right=False, a=0.18) + at_feet(OLD_MSG, oq, t, ox, oy, os_))
    A = Shot(4.1, dn, midA, cam=camA, light=DUSKL, sun=SUN_DUSK, bloom=0.6, fade_in=0.3,
             fx=[SandWind(140, 301, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.3)])

    # B1: the letter in his hands (Leyli's voice): "Majnun, my love… I heard about your father. I cried for him too."
    B1 = pov_letter(3.3, dnb, MAJNUN["col"], MAJNUN["cuff"], MAJNUN["skin"], 61, light=DUSKL, sun=SUN_DUSK,
                    fx=[SandWind(70, 302, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.2)])

    # B2: Majnun reads on; at "your father" the tears come
    camB2 = cam_push(1.0, 1.06, 540, 880, 3.3)

    def midB2(t):
        return majnun_close(t, [], 33, turn=0.1, gx=0.0, gy=0.8, sad=0.4 + 0.4 * ease((t - 0.3) / 1.0), brow=0.8, furrow=-0.4, tear_t=0.5,
                            blink=0.25)
    B2 = Shot(3.3, dnb, midB2, cam=camB2, light=DUSKL, sun=SUN_DUSK, bloom=0.5,
              fx=[SandWind(90, 307, (0, 300, W, 1900), (500, 900), strength=lambda t: 0.25)])

    # C: her hand writing it by lamplight: "I live in a rich man's house… but my heart never left you."
    rug = bgs.cached("ly_rug_close", lbg.rug_close)
    lamp = Glow(lambda t: (900, 180), 420, (255, 180, 100), 0.35)
    C = write_insert(4.2, rug, LEYLI_W["col"], LEYLI_W["cuff"], LEYLI_W["skin"], 63, rows0=1.0, rows1=3.3, light=LAMPC, grade="fire",
                     fx=[lamp], shadow_col="#1a0806")

    # D: the desert at dusk: Majnun reads among his gazelles: "Be patient, my love. I am still yours."
    camD = cam_push(1.0, 1.06, 400, 1050, 4.2)

    def midD(t):
        x, y, s = M_AT
        up = ease((t - 0.8) / 1.0)
        q = P(legs="sit", turn=0.25, gx=0.3, gy=0.6 - 1.0 * up, sad=0.5, smile=0.35 * ease((t - 1.6) / 1.0), brow=0.7, furrow=-0.3,
              armR="hold_baby", armL="hold_baby", wind=1.0, blink=blink_at(t, 34), breathe=math.sin(t * 1.4))
        yn = y - 575 * MAJNUN["bs"] * s
        return (birds(t, 900, 480, n=4, s=0.8) + gazelles(t, [(700, 1262, 0.92, 0.2), (150, 1236, 0.72, 0.6)]) + seat_shadow(x, y, 170)
                + seated(MAJNUN, q, t, x, y, s) + front_letter(MAJNUN, q, x, yn, s, seed=4))
    D = Shot(4.2, dn, midD, cam=camD, light=DUSKL, sun=SUN_DUSK, bloom=0.7,
             fx=[SandWind(200, 303, (0, 1000, W, 1900), (600, 1000), strength=lambda t: 0.3 + 0.4 * ease((t - 0.6) / 1.0)),
                 Motes(30, 304, (255, 230, 210), (0, 800, W, 1500), (-8, -4), amax=70)])

    # E: Majnun holds the letter to his heart, then turns to the old man: "Old man… do you have a pen? I must answer her!"
    LE = L(32.0, "p6s3e")
    camE = cam_push(1.0, 1.06, 540, 880, 4.9)

    def midE(t):
        up = ease((t - 0.8) / 0.4)
        q = tp(LE, t, 35, turn=0.1 + 0.25 * up, gx=0.1 + 0.7 * up, gy=0.5 - 0.6 * up, sad=0.5 * (1 - up) + 0.1, brow=0.7 + 0.3 * up,
               furrow=-0.4, smile=0.25 + 0.2 * up, armR=(lerp(22, 12, up), lerp(122, 80, up)), armL=(lerp(22, 12, up), lerp(122, 80, up)), wind=0.6)
        return at_neck(MAJNUN, q, t, 540, 1000, 1.05) + front_letter(MAJNUN, q, 540, 1000, 1.05, seed=5) + tears(MAJNUN, q, 540, 1000, 1.05, t, -1.0)
    E = Shot(4.9, dnb, midE, cam=camE, light=DUSKL, sun=SUN_DUSK, bloom=0.5,
             fx=[SandWind(90, 305, (0, 300, W, 1900), (500, 900), strength=lambda t: 0.25)])

    # F: the old messenger smiles and holds up a reed pen: "I brought one. She knew you would ask."
    LF = L(36.9, "p6s3f")
    camF = cam_push(1.0, 1.05, 540, 860, 3.5)
    FX_, FY, FS = 580, 820, 0.88

    def midF(t):
        up = ease((t - 0.2) / 0.5)
        arm = ("ik", lerp(-100, -115, up), lerp(420, 190, up))
        q = tp(LF, t, 36, turn=-0.25, gx=-0.6, gy=0.1, brow=0.5, furrow=-0.1, smile=0.45, armR=arm, armL=("ik", 190, 520), propL="staff",
               wind=0.6)
        hx, hy = hand_at(OLD_MSG, arm, -1, FX_, FY, FS, neck=True)
        return at_neck(OLD_MSG, q, t, FX_, FY, FS) + (reed_pen(hx, hy - 6, FS * 1.1, ang=-15) if up > 0.3 else "")
    F = Shot(3.5, dnb, midF, cam=camF, light=DUSKL, sun=SUN_DUSK, bloom=0.5, fade_out=0.4,
             fx=[SandWind(90, 306, (0, 300, W, 1900), (500, 900), strength=lambda t: 0.25)])
    return [A, B1, B2, C, D, E, F]




# ================================================================ S4 the answer (40.4-63.2)
def s4():
    # A: Majnun's hand writes on the sand: "Leyli… your letter is like rain in my desert."
    sand = bg("sand_close_dusk", lambda: lbg.sand_close("dusk"))
    A = write_insert(4.4, sand, MAJNUN["col"], MAJNUN["cuff"], MAJNUN["skin"], 64, rows0=0.3, rows1=2.6, light=dict(DUSKL, ramp=None),
                     sun=(80, 200, 1100, (0.16, 0.08, 0.04)), shadow_col="#5a2a1a",
                     fx=[SandWind(80, 401, (0, 0, W, H), (400, 800), strength=lambda t: 0.25)])

    # B: the letter in Leyli's hands, in her garden: "I have no home and no father now. I have only your name."
    gdb = grove_bg("day", 8)
    B = pov_letter(5.0, gdb, LEYLI_W["col"], LEYLI_W["cuff"], LEYLI_W["skin"], 65, light=GARDENL, sun=SUN_DAY,
                   fx=[Motes(30, 402, (255, 250, 220), (0, 200, W, 1500), (6, -4), amax=70)])

    # C: Leyli close: tears and a smile; she looks up: "Don't cry for me. When you see the moon… think of me."
    camC = cam_push(1.0, 1.06, 540, 880, 4.3)

    def midC(t):
        up = ease((t - 2.4) / 0.8)
        return leyli_close(t, [], 41, turn=0.1, gx=0.1, gy=0.8 - 1.3 * up, sad=0.75 - 0.3 * up, brow=0.9, furrow=-0.5, smile=0.35 * ease((t - 1.6) / 1.0),
                           armR="chest", tear_t=0.3)
    gdb6 = grove_bg("day", 6)
    C = Shot(4.3, gdb6, midC, cam=camC, light=GARDENL, sun=SUN_DAY, bloom=0.5,
             fx=[Motes(20, 403, (255, 250, 220), (0, 200, W, 1500), (6, -4), amax=60)])

    # D: she turns to the old messenger: "Old man, bring him to the palm grove. I must see him… just once."
    gd = grove_bg("day")
    LD = L(54.1, "p6s4d")
    camD = cam_push(1.0, 1.05, 540, 1100, 5.6)
    DL, DO = (330, 1420, 0.6), (770, 1430, 0.62)

    def midD(t):
        lx, ly, ls = DL
        ox, oy, os_ = DO
        lq = tp(LD, t, 42, turn=0.35, gx=0.7, gy=0.1, sad=0.6, brow=0.8, furrow=-0.4, armR="hold_baby", armL="hold_baby", wind=0.3)
        oq = tp([], t, 43, turn=-0.35, gx=-0.7, gy=0.2, brow=0.5, furrow=-0.2, smile=0.15, armL=("ik", 190, 520), propL="staff", armR="relaxed",
                wind=0.4)
        yn = ly - FEET * LEYLI_W["bs"] * ls
        return (walk_shadow(lx, ly, ls, right=False, col="#2a3a1a", a=0.18) + at_feet(LEYLI_W, lq, t, lx, ly, ls) + front_letter(LEYLI_W, lq, lx, yn, ls, seed=6)
                + walk_shadow(ox, oy, os_, right=False, col="#2a3a1a", a=0.18) + at_feet(OLD_MSG, oq, t, ox, oy, os_))
    D = Shot(5.6, gd, midD, cam=camD, light=GARDENL, sun=SUN_DAY, bloom=0.5,
             fx=[Motes(30, 404, (255, 250, 220), (0, 300, W, 1500), (6, -4), amax=70)])

    # E: the old messenger close: "At sunset, my lady. I will bring him."
    LE = L(59.7, "p6s4e")
    camE = cam_push(1.0, 1.05, 540, 860, 3.5)

    def midE(t):
        bow = ease((t - 2.4) / 0.4) * (1 - ease((t - 3.0) / 0.4))
        q = tp(LE, t, 44, turn=-0.25, gx=-0.6, gy=0.1, brow=0.4, furrow=-0.1, smile=0.4, armR="chest", armL=("ik", 190, 520), propL="staff", wind=0.4)
        q["nod"] += 16 * bow
        return at_neck(OLD_MSG, q, t, 560, 960, 1.0)
    E = Shot(3.5, gdb6, midE, cam=camE, light=GARDENL, sun=SUN_DAY, bloom=0.5, fade_out=0.6)
    return [A, B, C, D, E]


# ================================================================ S5 the meeting in the palm grove (63.2-94.4)
def s5():
    gd = grove_bg("dusk")
    gdb = grove_bg("dusk", 6)
    gdb3 = grove_bg("dusk", 3)
    motes = lambda seed: Motes(40, seed, (255, 220, 180), (0, 400, W, 1300), (-8, -3), amax=80)

    # A: she comes into the grove and stops by her palm (narration)
    LA = L(63.2, "p6s5a")
    camA = cam_push(1.0, 1.06, 540, 1100, 5.9)

    def midA(t):
        return birds(t, 980, 470, n=4, s=0.7) + grove_wide(t, (), (), 51, walk_in=(0.2, 3.6),
                                                           m_kw=dict(gx=0.8 if t > 2.4 else 0.3, gy=0.0, brow=0.6 + 0.3 * ease((t - 2.4) / 0.5)))
    A = Shot(5.9, gd, midA, cam=camA, light=GROVEL, sun=SUN_DUSK, bloom=0.6, fade_in=0.5, fx=[motes(501)])

    # B: Leyli close: "Ten steps… I can't come one step closer."
    LB = L(69.1, "p6s1a")
    camB = cam_push(1.0, 1.06, 540, 880, 5.4)

    def midB(t):
        return leyli_close(t, LB, 52, turn=-0.3, gx=-0.7, gy=0.05, sad=0.7, tear_t=2.2, armR="chest" if t > 2.0 else "relaxed")
    B = Shot(5.4, gdb, midB, cam=camB, light=GROVEL, sun=SUN_DUSK, bloom=0.5)

    # C: Majnun close: "Then stay there. Just let me look at you."
    LC = L(74.5, "p6s1b")
    camC = cam_push(1.0, 1.06, 540, 880, 3.2)

    def midC(t):
        return majnun_close(t, LC, 53, turn=0.3, gx=0.7, gy=-0.05, sad=0.6, smile=0.25 * ease((t - 1.8) / 0.8))
    C = Shot(3.2, gdb, midC, cam=camC, light=GROVEL, sun=SUN_DUSK, bloom=0.5)

    # D1: Majnun, a hand on his heart, the other open towards her: "When you are near, the desert is a garden."
    LD1 = L(77.7, "p6s5b")
    camD1 = cam_push(1.0, 1.05, 520, 900, 4.0)

    def midD1(t):
        q = tp(LD1, t, 54, turn=0.3, gx=0.75, gy=-0.1, sad=0.3, smile=0.3, brow=0.6, furrow=-0.3, armR="chest", armL="offer" if t > 0.6 else "relaxed",
               openL=True, wind=0.8)
        return at_neck(MAJNUN, q, t, 470, 760, 0.82)
    D1 = Shot(4.0, gdb3, midD1, cam=camD1, light=GROVEL, sun=SUN_DUSK, bloom=0.6, fx=[motes(502)])

    # D2: Leyli by her palm, listening (his voice: "When you are gone, the garden is a desert.")
    camD2 = cam_push(1.0, 1.06, 560, 860, 4.1)

    def midD2(t):
        q = leyli_q([], t, 55, turn=-0.3, gx=-0.75, gy=0.0, sad=0.8, brow=0.9, furrow=-0.5, armR="chest", armL="relaxed")
        q["blink"] = max(q["blink"], 0.2)
        x, y, s_ = 600, 800, 0.85
        return at_neck(LEYLI_W, q, t, x, y, s_) + tears(LEYLI_W, q, x, y, s_, t, 0.6)
    D2 = Shot(4.1, gdb3, midD2, cam=camD2, light=GROVEL, sun=SUN_DUSK, bloom=0.6, fx=[motes(503)])

    # E: Leyli close: "I have to go… Goodbye, Majnun."
    LE = L(85.8, "p6s5d")
    camE = cam_push(1.0, 1.06, 540, 880, 3.4)

    def midE(t):
        away = ease((t - 2.5) / 0.6)
        return leyli_close(t, LE, 56, turn=-0.3 + 0.55 * away, gx=-0.7 + 1.4 * away, gy=0.3, sad=0.85, brow=0.95, furrow=-0.5, armR="chest",
                           tear_t=0.0)
    E = Shot(3.4, gdb, midE, cam=camE, light=GROVEL, sun=SUN_DUSK, bloom=0.5)

    # F: she walks away in tears; he stays (narration)
    camF = cam_push(1.04, 1.0, 540, 1100, 5.2)

    def midF(t):
        reach = ease((t - 0.6) / 0.6) * (1 - ease((t - 3.4) / 0.8))
        return grove_wide(t, (), (), 57, walk_out=(0.3, 4.8), old_man=False, m_kw=dict(armL="offer" if reach > 0.3 else "relaxed", openL=True, gx=0.8, gy=0.1,
                                                                       sad=0.8, brow=0.9))
    F = Shot(5.2, gd, midF, cam=camF, light=GROVEL, sun=SUN_DUSK, bloom=0.6, fade_out=0.7, fx=[motes(504)])
    return [A, B, C, D1, D2, E, F]


# ================================================================ S6 Salam of Baghdad (94.4-116.0)
SA_SIT = (840, 1258, 0.64)
DM6 = (240, 1252, 0.66)            # Majnun sitting in the two-shots of scene 6          # Salam sitting on the dune, facing Majnun (D_M)


def s6():
    dd = bg("dunes_day", lambda: lbg.dunes("day"))
    ddb = bg("dunes_day", lambda: lbg.dunes("day"), 6)
    dn = bg("dunes_dusk", lambda: lbg.dunes("dusk"))

    # A: a young man from the city comes over the dunes to Majnun and his gazelles (narration)
    camA = cam_push(1.0, 1.05, 560, 1080, 5.0)
    arrive = 3.6

    def midA(t):
        o = birds(t, 980, 470, n=4, s=0.8) + gazelles(t, GZ6, startle=1.4)
        x, y, s = M_AT
        look = ease((t - 1.6) / 0.6)
        o += seat_shadow(x, y, 170) + seated(MAJNUN, majnun_sit_q(t, 61, look=0.3 + 0.6 * look, gy=0.3 - 0.4 * look, brow=0.4 + 0.4 * look), t, x, y, s)
        u = ease(t / arrive)
        sx = lerp(1180, 840, u); sy = lerp(1300, 1330, u); ss = lerp(0.5, 0.56, u)
        walking = t < arrive
        q = P(legs="walk" if walking else "stand", phase=t * 4.4, turn=-0.35, gx=-0.8, gy=0.1, brow=0.5, smile=0.3 + 0.3 * ease((t - 3.4) / 0.6),
              armR="relaxed", armL="relaxed", wind=0.8, blink=blink_at(t, 62), breathe=math.sin(t * 2.5))
        return o + walk_shadow(sx, sy, ss, right=False, a=0.18) + at_feet(SALAM, q, t, sx, sy, ss)
    A = Shot(5.0, dd, midA, cam=camA, light=DAYL, sun=SUN_DAY, bloom=0.5, fade_in=0.4,
             fx=[SandWind(160, 601, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.35)])

    # B: Salam close, a hand on his heart: "Peace be with you! I am Salam, from Baghdad. I know your poems by heart!"
    LB = L(99.4, "p6s6b")
    camB = cam_push(1.0, 1.05, 540, 860, 4.9)

    def midB(t):
        greet = 0.2 < t < 2.8
        bow = ease((t - 0.3) / 0.3) * (1 - ease((t - 1.0) / 0.4))
        q = tp(LB, t, 63, turn=-0.25, gx=-0.6, gy=0.1, brow=0.6, furrow=-0.2, smile=0.5, armR="chest" if greet else "relaxed",
               armL="offer" if t > 3.0 else "relaxed", openL=True, wind=0.6)
        q["nod"] += 14 * bow
        return at_neck(SALAM, q, t, 540, 960, 1.0)
    B = Shot(4.9, ddb, midB, cam=camB, light=DAYL, sun=SUN_DAY, bloom=0.5,
             fx=[SandWind(90, 602, (0, 300, W, 1900), (500, 900), strength=lambda t: 0.25)])

    # C: Majnun close: "Then you know her name. It is in every one of them."
    LC = L(104.3, "p6s6c")
    camC = cam_push(1.0, 1.05, 540, 880, 3.4)

    def midC(t):
        return majnun_close(t, LC, 64, turn=0.3, gx=0.7, gy=0.0, sad=0.5, smile=0.3, brow=0.6, furrow=-0.3)
    C = Shot(3.4, ddb, midC, cam=camC, light=DAYL, sun=SUN_DAY,
             fx=[SandWind(90, 603, (0, 300, W, 1900), (500, 900), strength=lambda t: 0.25)])

    # D: they sit on the dune; Majnun opens his hand to the gazelles: "Stay, if you can live like the gazelles."
    LD = L(107.7, "p6s6d")
    camD = cam_push(1.0, 1.04, 520, 1000, 2.9)

    def midD(t):
        mx, my, ms = DM6
        sx, sy, ss = SA_SIT
        o = gazelles(t, [(640, 1112, 0.42, 0.5)]) + seat_shadow(mx, my, 160) + seat_shadow(sx, sy, 160)
        mq = tp(LD, t, 65, legs="sit", turn=0.35, gx=0.7, gy=0.0, sad=0.3, smile=0.35, brow=0.5, furrow=-0.2, armL="offer" if t > 0.2 else ("ik", 60, 330),
                openL=True, armR=("ik", -170, 460), wind=0.6)
        sq = tp([], t, 66, legs="sit", turn=-0.35, gx=-0.7, gy=0.0, smile=0.4 + 0.2 * ease((t - 1.6) / 0.5), brow=0.5, armR=("ik", -170, 460),
                armL=("ik", 170, 460), wind=0.6)
        return o + seated(MAJNUN, mq, t, mx, my, ms) + seated(SALAM, sq, t, sx, sy, ss)
    D = Shot(2.9, dd, midD, cam=camD, light=DAYL, sun=SUN_DAY, bloom=0.5,
             fx=[SandWind(120, 604, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.3)])

    # E1: dusk: Majnun says his poems, Salam listens (narration: "Salam stayed for some days and listened…")
    camE1 = cam_push(1.0, 1.05, 520, 1000, 2.8)

    def midE1(t):
        mx, my, ms = DM6
        sx, sy, ss = SA_SIT
        say = 0.25 + 0.25 * abs(math.sin(t * 6.3)) * (0.5 + 0.5 * math.sin(t * 1.7))
        mq = P(legs="sit", turn=0.3, gx=0.3, gy=-0.4, sad=0.3, smile=0.2, brow=0.6, furrow=-0.2, armR="chest", armL="offer", openL=True,
               wind=0.8, blink=blink_at(t, 67), breathe=math.sin(t * 1.4), mouth_o=say, nod=2 * math.sin(t * 5))
        sq = P(legs="sit", turn=-0.35, gx=-0.7, gy=0.0, smile=0.3, brow=0.6, armR=("ik", -170, 460), armL=("ik", 170, 460), wind=0.8,
               blink=blink_at(t, 68), breathe=math.sin(t * 1.5), nod=4 * math.sin(t * 1.2))
        return (gazelles(t, [(640, 1112, 0.42, 0.5)]) + seat_shadow(mx, my, 160) + seat_shadow(sx, sy, 160)
                + seated(MAJNUN, mq, t, mx, my, ms) + seated(SALAM, sq, t, sx, sy, ss))
    E1 = Shot(2.8, dn, midE1, cam=camE1, light=DUSKL, sun=SUN_DUSK, bloom=0.7, fade_in=0.3,
              fx=[Motes(30, 605, (255, 230, 210), (0, 800, W, 1500), (-8, -4), amax=70)])

    # E2: …then he went home: Salam walks away over the dunes, Majnun and his gazelles watch him go
    camE2 = cam_push(1.0, 1.04, 560, 1080, 2.6)

    def midE2(t):
        x, y, s = M_AT
        o = gazelles(t, GZ6) + seat_shadow(x, y, 170) + seated(MAJNUN, majnun_sit_q(t, 69, look=0.8, gy=-0.1, smile=0.2), t, x, y, s)
        u = t / 2.6
        sx = lerp(860, 990, u); sy = lerp(1220, 1196, u); ss = lerp(0.34, 0.3, u)
        q = P(legs="walk", phase=t * 4.4, turn=0.35, gx=0.7, armR="relaxed", armL="relaxed", wind=0.8, blink=blink_at(t, 70))
        return o + at_feet(SALAM, q, t, sx, sy, ss)
    E2 = Shot(2.6, dn, midE2, cam=camE2, light=DUSKL, sun=SUN_DUSK, bloom=0.7, fade_out=0.6,
              fx=[SandWind(160, 606, (0, 1000, W, 1900), (500, 900), strength=lambda t: 0.4)])
    return [A, B, C, D, E1, E2]


# ================================================================ S7 the news (116.0-134.2, end card 129.0)
LS_AT = (600, 1290, 0.6)          # Leyli sitting in Ibn Salam's tent at night (x, floor y, scale), as in part 4


def s7():
    rt = bg("rich_tent", lbg.rich_tent)
    night = bgs.cached("ly_rich_tent_dim", lambda: Image.alpha_composite(bgs.cached("ly_rich_tent", lbg.rich_tent).convert("RGBA"),
                                                                         Image.new("RGBA", (W, H), (8, 10, 30, 90))))
    nightb = bgs.cached("ly_rich_tent_dim_b6", lambda: night.filter(ImageFilter.GaussianBlur(6)))
    rtb = bg("rich_tent", lbg.rich_tent, 6)

    # A: night; Leyli sits with his letter (narration: "Then, one night, someone came running to Leyli's tent…")
    camA = cam_push(1.12, 1.17, 700, 1700, 4.1)

    def midA(t):
        x, fl, s = LS_AT
        look = ease((t - 3.2) / 0.5)
        q = P(legs="sit", turn=0.3 + 0.1 * look, gx=0.4 + 0.5 * look, gy=0.7 - 0.9 * look, sad=0.7 - 0.2 * look, brow=0.8 + 0.2 * look, furrow=-0.4,
              armR="hold_baby", armL="hold_baby", wind=0.2, blink=max(blink_at(t, 71), 0.2 * (1 - look)), breathe=math.sin(t * 1.4))
        yn = fl - 575 * LEYLI_W["bs"] * s
        return seat_shadow(x - 40, fl, 160) + seated(LEYLI_W, q, t, x, fl, s) + front_letter(LEYLI_W, q, x, yn, s, seed=7)
    A = Shot(4.1, night, midA, cam=camA, bg_par=1.0, light=MOONIN, grade="night", bloom=0.6, fade_in=0.4,
             fx=[Glow(lambda t: cam_xy(camA, t, 910, 500), 160, (210, 225, 255), 0.25), Glow(lambda t: cam_xy(camA, t, *lbg.RICH_LAMP), 160, (255, 180, 100), 0.18)])

    # B: the maid runs in through the opening with a lantern: "My lady! My lady!"
    LB = L(120.1, "p6s7b")
    camB = cam_push(1.16, 1.2, 540, 1920, 2.0)
    run = 1.1

    def maid_at(t):
        u = ease(t / run)
        return lerp(1160, 860, u), 1560, 0.62

    def midB(t):
        x, fl, s = LS_AT
        turn = ease((t - 0.2) / 0.4)
        q = P(legs="sit", turn=0.4, gx=0.9, gy=-0.2, sad=0.3, brow=1.0, furrow=-0.2, mouth_o=0.2 * turn, armR="hold_baby", armL="hold_baby",
              wind=0.2, blink=blink_at(t, 72), breathe=math.sin(t * 3))
        yn = fl - 575 * LEYLI_W["bs"] * s
        mx, my, ms = maid_at(t)
        running = t < run
        mq = tp(LB, t, 73, legs="walk" if running else "stand", phase=t * 9.0, turn=-0.35, gx=-0.8, gy=0.1, sad=0.6, brow=1.0, furrow=-0.3,
                armR="hold_lantern", propR="lantern", armL="forward" if running else "offer", openL=True, wind=1.0, tilt=-3 if running else 0)
        return (seat_shadow(x - 40, fl, 160) + seated(LEYLI_W, q, t, x, fl, s) + front_letter(LEYLI_W, q, x, yn, s, seed=7)
                + at_feet(MAID, mq, t, mx, my, ms))
    lanB = Glow(lambda t: cam_xy(camB, t, maid_at(t)[0] - 0.62 * 150, 1560 - 0.62 * 1290 * 0.95 + 0.62 * 560), 260, (255, 190, 110), 0.45)
    B = Shot(2.0, rt, midB, cam=camB, bg_par=1.0, light=LAMPC, grade="fire", bloom=0.6, fx=[lanB])

    # C: the maid close, out of breath: "Ibn Salam was sick with fever… and now he has died."
    LC = L(122.1, "p6s7c")
    camC = cam_push(1.0, 1.05, 540, 860, 5.2)

    def midC(t):
        q = tp(LC, t, 74, turn=-0.25, gx=-0.6, gy=0.2, sad=0.8, brow=1.0, furrow=-0.4, armR="hold_lantern", propR="lantern", armL="chest", wind=0.4)
        q["breathe"] = math.sin(t * (9 if t < 1.5 else 5))
        return at_neck(MAID, q, t, 560, 960, 1.0)
    lanC = Glow(lambda t: (360, 1300), 380, (255, 190, 110), 0.4)
    C = Shot(5.2, rtb, midC, cam=camC, light=LAMPC, grade="fire", bloom=0.5, fx=[lanC])

    # D: Leyli close: the news; the end card from 1.7 s
    camD = cam_push(1.0, 1.1, 540, 880, 6.9)

    def midD(t):
        shock = ease(t / 0.3)
        down = ease((t - 1.6) / 1.2)
        return leyli_close(t, [], 75, turn=0.3, gx=0.7 - 0.7 * down, gy=-0.1 + 0.7 * down, sad=0.3 + 0.6 * down, brow=0.7 + 0.3 * shock, furrow=-0.5,
                           mouth=0.25 * shock * (1 - down), tear_t=2.2, armR="chest" if t > 0.8 else "relaxed")
    D = Shot(6.9, nightb, midD, cam=camD, light=dict(LAMPC, ambient=(0.78, 0.74, 0.84)), grade="fire", bloom=0.5, fade_out=0.8,
             fx=[Glow(lambda t: (900, 1250), 360, (255, 190, 110), 0.25)])
    return [A, B, C, D]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7}
