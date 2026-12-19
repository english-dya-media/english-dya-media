"""Part 2 · The Yellow Cow — 2D cartoon. Timing matches mahpishani/p02_audio.py
(scene starts s1 0, s2 6.4, s3 11.0, s4 43.2, s5 76.8, s6 94.2, s7 115.8; end card 129.4; total 134.4).
New here: the meadow by the stream with the old well in it (mbg.meadow day/sunset/windy), the well by day and in the wind
(mbg.well/well_front "day"/"windy"), the dry bottom of the well with the div's little door (mbg.well_bottom). Scene helpers: `broom`
(a long straw broom between two hands), `cotton_heap` (the "mountain" of raw cotton), `tuft`, `cotton_ball` (a fluffy ball of raw cotton),
`thread_ball`, `thread_basket` (a wicker basket of thread balls), `spindle` (a drop spindle hanging from a thread, spinning), `thread`
(a fine thread, optionally glowing with sparkles), `rope` (a sagging rope), `bundle` (the cotton tied in a cloth on the girl's back),
`tear` (a tear on a cheek), `carpet` (a small red rug), `Gusts` (leaves, petals and cotton wisps blown across the frame), `shake`."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, mouth
from chars import pose, FEET, OUT, fmt, arm_between
from stage import at_neck, at_feet, Glow, lw_for
import bgs, mbg
from cast import *
from mp_cow import ycow, cow_face
from p01_scenes import (P, cam_xy, neck_ik, feet_neck, seat_neck, head_xy, eye_xy, mp, zoomed, yard, store, sweets_bowl, beater,
                        pigeons, glint, flash, rays, father_loom, lamp_light, MORNING, MORNING_CLOSE, DUSK_L, NIGHT_L, DAY, LIFT)
import p02_audio as AU


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    return [(i, [t for lid, t in AU.LINES if lid == i][0] - t0) for i in ids]


def lip(lines, t, k=0.9):
    """how open a mouth is at t for these lines (the cow's lip sync)"""
    return mouth(lines, t)[0] * k


def cow_at(t, x, feet, s, flip=False, **kw):
    sx = -s if flip else s
    return f'<g transform="translate({x:.1f},{feet:.1f}) scale({sx:.4f},{s:.4f})">' + ycow(t, lw=lw_for(s * 0.5), **kw) + '</g>'


def cow_point(x, feet, s, px, py, flip=False):
    """a point of the cow (ycow coordinates, head up) on the screen"""
    return x + (-px if flip else px) * s, feet + py * s


def meadow(pal="day", blur=0):
    return mp(f"meadow_{pal}", lambda: mbg.meadow(pal), blur)


def well_full(pal="windy"):
    """the well with its front wall in one picture (for people standing in front of it)"""
    def make():
        im = mbg.well(pal).copy(); im.alpha_composite(mbg.well_front(pal)); return im
    return mp(f"wellfull_{pal}", make)


def wellb(blur=0):
    return mp("well_bottom", mbg.well_bottom, blur)


GP = GIRL_PATCHED
G16 = GIRL_16                 # the girl at 16 (from the windy day on)
CLOSE_L = dict(rim=(6, -2), rim_col=(1.0, 0.86, 0.62), rim_str=0.6, ramp=(0, W, 0.9, 1.06))
MEADOW_L = dict(rim=(5, -3), rim_col=(1.0, 0.94, 0.78), rim_str=0.6, ramp=(0, W, 0.96, 1.04))
SUNSET_L = dict(rim=(6, -2), rim_col=(1.0, 0.7, 0.42), rim_str=0.85, ramp=(0, W, 0.86, 1.08), ambient=(1.0, 0.9, 0.84))
WINDY_L = dict(rim=(-4, -3), rim_col=(0.9, 0.94, 1.0), rim_str=0.5, ambient=(0.92, 0.94, 0.98))
DUSKY = dict(rim=(6, -2), rim_col=(1.0, 0.62, 0.38), rim_str=0.8, ramp=(0, W, 0.84, 1.04), ambient=(0.94, 0.84, 0.86))
WELLB_L = dict(ambient=(0.62, 0.66, 0.78), rim=(0, -3), rim_col=(0.85, 0.92, 1.0), rim_str=0.6)


# ---------------------------------------------------------------- small drawings
def broom(x0, y0, x1, y1, s=1.0):
    """a long straw broom: the handle's top end at (x0, y0), the straw's tip at (x1, y1)"""
    dx, dy = x1 - x0, y1 - y0; L_ = math.hypot(dx, dy) or 1
    ux, uy = dx / L_, dy / L_; nx, ny = -uy, ux
    hx, hy = x0 + dx * 0.68, y0 + dy * 0.68                  # where the straw starts
    w0, w1 = 16 * s, 70 * s
    o = (f'<path d="M {x0:.1f} {y0:.1f} L {hx:.1f} {hy:.1f}" stroke="{OUT}" stroke-width="{12 * s:.1f}" stroke-linecap="round"/>'
         f'<path d="M {x0:.1f} {y0:.1f} L {hx:.1f} {hy:.1f}" stroke="#8a5a2e" stroke-width="{7.5 * s:.1f}" stroke-linecap="round"/>')
    pts = [(hx + nx * w0, hy + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (hx - nx * w0, hy - ny * w0)]
    o += f'<path d="M ' + " L ".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f' Z" fill="#d8b860" stroke="{OUT}" stroke-width="{2.6 * s:.1f}" stroke-linejoin="round"/>'
    for k in range(7):
        f = (k + 0.5) / 7 * 2 - 1
        o += (f'<path d="M {hx + nx * w0 * f * 0.8:.1f} {hy + ny * w0 * f * 0.8:.1f} L {x1 + nx * w1 * f * 0.9:.1f} {y1 + ny * w1 * f * 0.9:.1f}" '
              f'stroke="#a8862e" stroke-width="{2 * s:.1f}" opacity="0.8"/>')
    bx, by = hx + ux * 14 * s, hy + uy * 14 * s
    o += f'<path d="M {bx + nx * w0 * 1.3:.1f} {by + ny * w0 * 1.3:.1f} L {bx - nx * w0 * 1.3:.1f} {by - ny * w0 * 1.3:.1f}" stroke="#b8322a" stroke-width="{6 * s:.1f}" stroke-linecap="round"/>'
    return o


def _puffs(r, cx, cy, w, h, n, rmin, rmax):
    pts = []
    for _ in range(n):
        u = r.uniform(-1, 1)
        top = -h * (1 - u * u) ** 0.8
        x = cx + u * w / 2; y = cy + r.uniform(top, 0) * 0.92
        pts.append((x, y, r.uniform(rmin, rmax)))
    return sorted(pts, key=lambda p: p[1])


def cotton_heap(x, base, w, h, seed=5, k=1.0, uid="h"):
    """a mound of raw cotton bolls: centre of its foot at (x, base), w wide, h high (k shrinks it)"""
    if k <= 0.02:
        return ""
    r = random.Random(seed)
    w, h = w * (0.4 + 0.6 * k), h * k
    rr = max(12, h * 0.15)
    gid = f"cpf{uid}{seed}"
    o = (f'<defs><radialGradient id="{gid}" cx="0.38" cy="0.34" r="0.7"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#f6f3ea"/>'
         f'<stop offset="1" stop-color="#cfc8b6"/></radialGradient></defs>'
         f'<ellipse cx="{x:.1f}" cy="{base + 4:.1f}" rx="{w * 0.58:.1f}" ry="{h * 0.07 + 8:.1f}" fill="#000" opacity="0.25"/>')
    pts = _puffs(r, x, base, w, h, int(30 + 34 * k), rr * 0.65, rr * 1.15)
    for px, py, pr in pts:      # one dark outline round the whole heap
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr + 3.5:.1f}" fill="#5a5448"/>'
    for i, (px, py, pr) in enumerate(pts):
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="url(#{gid})"/>'
        if i % 3 == 0:          # the lumps of the bolls
            o += f'<path d="M {px - pr * 0.7:.1f} {py + pr * 0.35:.1f} Q {px:.1f} {py + pr * 0.75:.1f} {px + pr * 0.7:.1f} {py + pr * 0.3:.1f}" stroke="#b8b09c" stroke-width="2.2" fill="none" opacity="0.8"/>'
    for i, (px, py, pr) in enumerate(pts[::7]):      # a few brown bits of husk and seed
        a = r.uniform(0, 6.3)
        o += f'<ellipse cx="{px + pr * 0.3 * math.cos(a):.1f}" cy="{py + pr * 0.4:.1f}" rx="{pr * 0.12 + 1.5:.1f}" ry="{pr * 0.07 + 1:.1f}" fill="#6a4a2a" opacity="0.75"/>' 
    o += f'<path d="M {x - w * 0.5:.1f} {base:.1f} C {x - w * 0.3:.1f} {base - h * 0.28:.1f}, {x + w * 0.3:.1f} {base - h * 0.28:.1f}, {x + w * 0.5:.1f} {base:.1f} Z" fill="#9a927e" opacity="0.3"/>'
    return o


def tuft(x, y, r=26, seed=0):
    """a small tuft of raw cotton"""
    rnd = random.Random(seed); o = ""
    pts = [(x + rnd.uniform(-r, r) * 0.6, y + rnd.uniform(-r, r) * 0.45, r * rnd.uniform(0.45, 0.7)) for _ in range(6)]
    for px, py, pr in pts:
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr + 2.5:.1f}" fill="#8a867a"/>'
    for px, py, pr in pts:
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#fdfcf6"/>'
    return o


def cotton_ball(x, y, r=40, rot=0.0, seed=3):
    """a fluffy ball of raw cotton (the one the wind takes)"""
    rnd = random.Random(seed); o = f'<g transform="rotate({rot:.1f},{x:.1f},{y:.1f})">'
    pts = [(x + r * 0.55 * math.cos(a), y + r * 0.5 * math.sin(a), r * rnd.uniform(0.45, 0.62)) for a in [k * 0.9 for k in range(7)]]
    pts.append((x, y, r * 0.7))
    for px, py, pr in pts:
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr + 3:.1f}" fill="#7a766a"/>'
    for px, py, pr in pts:
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#fcfbf4"/>'
    o += f'<circle cx="{x - r * 0.25:.1f}" cy="{y - r * 0.3:.1f}" r="{r * 0.3:.1f}" fill="#ffffff"/>'
    for k in range(4):
        a = rnd.uniform(0, 6.3)
        o += (f'<path d="M {x + r * 0.9 * math.cos(a):.1f} {y + r * 0.9 * math.sin(a):.1f} q {r * 0.4 * math.cos(a + 0.8):.1f} {r * 0.4 * math.sin(a + 0.8):.1f} '
              f'{r * 0.7 * math.cos(a + 0.3):.1f} {r * 0.7 * math.sin(a + 0.3):.1f}" stroke="#f4f2ea" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return o + '</g>'


def thread_ball(x, y, r=22, seed=0, col="#f6f2e8"):
    """a ball of spun white thread, with its windings"""
    rnd = random.Random(seed)
    o = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" stroke="{OUT}" stroke-width="2.2"/>'
    for k in range(5):
        a = rnd.uniform(0, 180)
        o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r * 0.95:.1f}" ry="{r * rnd.uniform(0.25, 0.5):.1f}" transform="rotate({a:.0f},{x:.1f},{y:.1f})" fill="none" stroke="#c8c0aa" stroke-width="1.6"/>'
    o += f'<circle cx="{x - r * 0.35:.1f}" cy="{y - r * 0.4:.1f}" r="{r * 0.22:.1f}" fill="#ffffff" opacity="0.9"/>'
    return o


def thread_basket(x, y, s=1.0, n=9, seed=4):
    """a wicker basket heaped with balls of thread: centre of its rim at (x, y)"""
    rnd = random.Random(seed)
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
    balls = sorted([(rnd.uniform(-78, 78), -rnd.uniform(4, 40) - 30 * (1 - abs(k / n * 2 - 1)), rnd.uniform(20, 26), k) for k in range(n)], key=lambda b: b[1])
    for bx, by, br, k in balls:
        o += thread_ball(bx, by, br, seed + k)
    o += (f'<path d="M -110 0 L 110 0 L 88 120 L -88 120 Z" fill="#b8864a" stroke="{OUT}" stroke-width="3.5"/>'
          + "".join(f'<path d="M {-108 + j * 2.3} {j * 20} L {108 - j * 2.3} {j * 20}" stroke="#8a5a2a" stroke-width="3"/>' for j in range(1, 6))
          + "".join(f'<path d="M {-100 + j * 25} 4 L {-82 + j * 20.5} 116" stroke="#8a5a2a" stroke-width="2.4"/>' for j in range(1, 8)) +
          f'<path d="M -116 -4 L 116 -4 L 112 12 L -112 12 Z" fill="#c8965a" stroke="{OUT}" stroke-width="3"/></g>')
    return o


def spindle(x, y, s=1.0, spin=0.0, wound=0.5, ang=0.0):
    """a drop spindle hanging from its thread at (x, y) (the hook at the top), turning (spin, radians)"""
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
    o += (f'<path d="M 0 0 L 0 236" stroke="{OUT}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M 0 0 L 0 236" stroke="#b8864a" stroke-width="5" stroke-linecap="round"/>'
          f'<path d="M 0 2 q 8 -2 6 -10" stroke="{OUT}" stroke-width="3" fill="none"/>')
    cw = 10 + 26 * wound
    o += (f'<path d="M 0 30 C {cw:.1f} 60, {cw:.1f} 140, 0 168 C {-cw:.1f} 140, {-cw:.1f} 60, 0 30 Z" fill="#f4f0e4" stroke="{OUT}" stroke-width="2.4"/>'
          + "".join(f'<path d="M {-cw * 0.8 * math.sin(math.pi * (0.2 + j * 0.15)):.1f} {40 + j * 18 + 6 * math.sin(spin * 2 + j):.1f} '
                    f'L {cw * 0.8 * math.sin(math.pi * (0.2 + j * 0.15)):.1f} {48 + j * 18 - 6 * math.sin(spin * 2 + j):.1f}" stroke="#c8c0aa" stroke-width="1.6"/>'
                    for j in range(7)))
    o += f'<ellipse cx="0" cy="186" rx="40" ry="12" fill="#8a5a2e" stroke="{OUT}" stroke-width="3"/>'
    for j in range(3):            # stripes on the whorl, turning
        a = spin + j * 2.1
        if math.cos(a) > 0:
            px = 36 * math.sin(a)
            o += f'<path d="M {px:.1f} 178 L {px:.1f} 196" stroke="#5a3418" stroke-width="5"/>'
    o += '</g>'
    return o


def thread(pts, glow=0.0, t=0.0, width=2.6, sparkle=0.0, seed=0):
    """a fine thread through pts (a smooth curve); glow 0..1 makes it shine; sparkle: points of light running along it"""
    if len(pts) < 2:
        return ""
    d = f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"
    if len(pts) == 2:
        d += f" L {pts[1][0]:.1f} {pts[1][1]:.1f}"
    else:
        for i in range(1, len(pts) - 1):
            mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
            d += f" Q {pts[i][0]:.1f} {pts[i][1]:.1f} {mx:.1f} {my:.1f}"
        d += f" L {pts[-1][0]:.1f} {pts[-1][1]:.1f}"
    o = ""
    if glow > 0:
        o += (f'<defs><filter id="thg{seed}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs>'
              f'<path d="{d}" stroke="#ffe8a0" stroke-width="{width * 5:.1f}" fill="none" opacity="{0.55 * glow:.2f}" filter="url(#thg{seed})"/>')
    o += f'<path d="{d}" stroke="#5a5040" stroke-width="{width + 1.6:.1f}" fill="none" opacity="0.5" stroke-linecap="round"/>'
    o += f'<path d="{d}" stroke="#fffdf4" stroke-width="{width:.1f}" fill="none" stroke-linecap="round"/>'
    if sparkle > 0:
        r = random.Random(seed)
        for k in range(5):
            u = (t * 0.5 + k / 5 + r.random() * 0.05) % 1.0
            # a point along the polyline at fraction u
            segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(segs) or 1; acc = u * tot
            for i, sg in enumerate(segs):
                if acc <= sg or i == len(segs) - 1:
                    f = acc / (sg or 1); px = lerp(pts[i][0], pts[i + 1][0], f); py = lerp(pts[i][1], pts[i + 1][1], f); break
                acc -= sg
            o += glint(px, py, sparkle * (0.6 + 0.4 * math.sin(t * 9 + k)), 14)
    return o


def rope(p0, p1, sag=30, col="#9a7a4a", w=5):
    mx, my = (p0[0] + p1[0]) / 2, max(p0[1], p1[1]) + sag
    d = f"M {p0[0]:.1f} {p0[1]:.1f} Q {mx:.1f} {my:.1f} {p1[0]:.1f} {p1[1]:.1f}"
    return (f'<path d="{d}" stroke="{OUT}" stroke-width="{w + 3}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')


def bundle(x, y, s=1.0):
    """the cotton tied up in a big cloth, carried on the back: its centre at (x, y) (drawn before the person)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">' + tuft(-60, -150, 60, 11) + tuft(40, -160, 66, 12) + tuft(-5, -190, 56, 13) +
            f'<path d="M -170 -110 C -200 0, -170 140, -20 160 C 120 170, 190 90, 180 -20 C 176 -100, 120 -150, 0 -150 C -90 -150, -150 -140, -170 -110 Z" '
            f'fill="#e8dcc0" stroke="{OUT}" stroke-width="5"/>'
            f'<path d="M -150 -60 C -80 -20, 60 -20, 160 -50 M -160 40 C -60 80, 80 80, 170 40" stroke="#b8a47e" stroke-width="5" fill="none"/>'
            f'<path d="M -120 -100 C -60 -80, 40 -80, 120 -110" stroke="#a83a2a" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


def tear(x, y, k):
    """a tear rolling down a cheek from (x, y), k 0..1"""
    if k <= 0:
        return ""
    u = min(1.0, k); ty = y + 60 * u
    return (f'<path d="M {x:.1f} {y:.1f} L {x + 2:.1f} {ty - 10:.1f}" stroke="#d6f0ff" stroke-width="4" opacity="{0.5 * min(1, u * 3):.2f}" stroke-linecap="round"/>'
            f'<path d="M {x + 2:.1f} {ty - 14:.1f} C {x - 6:.1f} {ty:.1f}, {x - 4:.1f} {ty + 8:.1f}, {x + 2:.1f} {ty + 8:.1f} C {x + 8:.1f} {ty + 8:.1f}, {x + 10:.1f} {ty:.1f}, {x + 2:.1f} {ty - 14:.1f} Z" '
            f'fill="#e8f6ff" stroke="#8ab0c8" stroke-width="1.4" opacity="{min(1, u * 4):.2f}"/>')


def carpet(x0, y0, x1, y1, col="#a8282a"):
    """a small rug on the paving seen from the front-above: (x0, y0) far left corner, (x1, y1) near right corner"""
    return (f'<path d="M {x0 + 20} {y0} L {x1 - 20} {y0} L {x1} {y1} L {x0} {y1} Z" fill="{col}" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M {x0 + 36} {y0 + 8} L {x1 - 36} {y0 + 8} L {x1 - 16} {y1 - 8} L {x0 + 16} {y1 - 8} Z" fill="none" stroke="#e8c050" stroke-width="3"/>'
            f'<path d="M {(x0 + x1) / 2 - 60:.0f} {(y0 + y1) / 2:.0f} L {(x0 + x1) / 2:.0f} {y0 + 14} L {(x0 + x1) / 2 + 60:.0f} {(y0 + y1) / 2:.0f} L {(x0 + x1) / 2:.0f} {y1 - 14} Z" fill="#1e3a6a" stroke="#e8c050" stroke-width="2"/>')


class Gusts:
    """leaves, petals and wisps of cotton blown across the frame by the wind (screen space), strength(t) 0..1"""
    def __init__(self, n=40, seed=1, strength=lambda t: 1.0, speed=(900, 1500), box=(0, 300, W, 1500)):
        r = random.Random(seed)
        self.p = [(r.uniform(0, 1), r.uniform(box[1], box[3]), r.uniform(*speed), r.choice(["leaf", "leaf", "petal", "wisp"]), r.uniform(0, 6.3),
                   r.uniform(0.7, 1.4)) for _ in range(n)]
        self.st = strength; self.box = box

    def __call__(self, im, t):
        k = self.st(t)
        if k <= 0.02:
            return
        x0, y0, x1, y1 = self.box
        d = ImageDraw.Draw(im, "RGBA")
        for u, y, v, kind, ph, sz in self.p:
            x = x1 + 80 - ((u * (x1 - x0 + 160) + v * t) % (x1 - x0 + 160))
            yy = y + 40 * math.sin(t * 3 + ph) + 30 * math.sin(x / 120 + ph)
            a = int(220 * min(1.0, k))
            if kind == "leaf":
                ang = t * 8 + ph
                pts = [(x + 14 * sz * math.cos(ang), yy + 6 * sz * math.sin(ang)), (x - 14 * sz * math.cos(ang), yy - 6 * sz * math.sin(ang))]
                d.line(pts, fill=(78, 128, 52, a), width=int(7 * sz))
            elif kind == "petal":
                d.ellipse((x - 5 * sz, yy - 4 * sz, x + 5 * sz, yy + 4 * sz), fill=(232, 60, 48, a))
            else:
                d.line([(x, yy), (x + 30 * sz, yy - 6 * sz)], fill=(250, 248, 240, int(a * 0.8)), width=int(4 * sz))


def shake(cam, times, amp=10, dur=0.5):
    """a camera that jolts at the given times"""
    def c(t):
        k, cx, cy, px, py = cam(t)
        for t0 in times:
            u = t - t0
            if 0 <= u < dur:
                e = (1 - u / dur) ** 2
                px += amp * e * math.sin(u * 70); py += amp * e * math.cos(u * 53)
        return k, cx, cy, px, py
    return c


# ================================================================ S1 the hook (0-6.4): the cow answers
def s1():
    bgF = zoomed("store_moon_0", lambda: mbg.storeroom("moon", False), 640, 900, 1.6, 10)
    durA = AU.GIRLR
    LA = L(0.0, "p2s1a")

    def midA(t):
        bl = max(0.0, 1 - abs(t - 3.9) / 0.22) if 3.68 < t < 4.12 else 0.0
        return (f'<g transform="translate(540,{820 + 5 * math.sin(t * 0.8):.1f}) scale(1.02)">' +
                cow_face(t, blink=min(1.0, bl * 1.3), gx=-0.2, gy=0.15, sad=0.35, tear=0.0, mouth_o=lip(LA, t), glow=0.75) + '</g>')
    A = Shot(durA, bgF, midA, cam=cam_push(1.0, 1.06, 540, 800, durA), light=dict(rim=(-5, -2), rim_col=(1.0, 0.9, 0.6), rim_str=0.6),
             grade="warm", bloom=0.7, fade_in=0.4, fx=[Motes(40, 201, (255, 226, 150), (100, 300, 980, 1300), (0, -16), (1.5, 3.2), 130)])

    # B: the girl close: tears and a smile; she reaches out to her mother
    durB = AU.S["s2"] - AU.GIRLR
    bgG = zoomed("store_moon_0", lambda: mbg.storeroom("moon", False), 260, 900, 1.6, 10)
    x, yn, s = 540, 1070, 1.3

    def midB(t):
        sm = ease((t - 0.4) / 0.6)
        q = P(turn=0.3, gx=0.75, gy=0.0, sad=0.7 - 0.4 * sm, brow=0.7, furrow=-0.4, smile=0.55 * sm, blink=blink_at(t, 12),
              armR=neck_ik(GIRL, x, yn, s, 350, 1150, down=True), propR="lantern",
              armL=("ik", lerp(60, 380, ease((t - 0.8) / 0.9)), lerp(380, 230, ease((t - 0.8) / 0.9))), openL=t > 1.2, wind=0.05)
        o = at_neck(GIRL, q, t, x, yn, s)
        (ex1, ey1), (ex2, ey2) = eye_xy(GIRL, x, yn, s, q)
        o += tear(ex1 + 4, ey1 + 26, ease((t - 0.1) / 1.6)) + tear(ex2 - 2, ey2 + 26, ease((t - 0.7) / 1.4))
        return o
    B = Shot(durB, bgG, midB, cam=cam_push(1.0, 1.05, 540, 860, durB),
             light=dict(rim=(6, -2), rim_col=(1.0, 0.86, 0.5), rim_str=0.85, ramp=(0, W, 0.86, 1.12), ambient=(0.92, 0.9, 0.98)),
             grade="warm", bloom=0.7, fade_out=0.5, fx=[Glow(lambda t: (330, 1160), 240, (255, 190, 110), 0.4)])
    return [A, B]


# ================================================================ S2 the title (6.4-11.0): the yard in the morning, the girl sweeps
GX2, GF2, GS2 = 250, 1420, 0.46        # the girl sweeping at the left of the pool (x, feet, scale)
CX2, CF2, CS2 = 905, 1336, 0.84        # the cow in front of the storeroom door, facing left


def sweeper(S, t, x, feet, s, lines=(), seed=20, rate=2.2, amp=1.0, **kw):
    """a person sweeping with a long broom held across the body (feet at (x, feet), scale s)"""
    yn = feet_neck(S, feet, s)
    sw = math.sin(t * rate * math.pi) * amp
    top = (x - 30 * s + 40 * s * sw, yn + 160 * s)                    # the upper hand (armL: the picture's right side of her body)
    low = (x - 90 * s + 80 * s * sw, yn + 380 * s)                    # the lower hand (armR)
    dx, dy = low[0] - top[0], low[1] - top[1]
    f = (feet - 8 - top[1]) / dy
    tip = (top[0] + dx * f, feet - 8)                                 # the straw on the ground, on the line through both hands
    base = dict(turn=-0.25, gx=-0.6, gy=0.55, smile=0.0, armL=neck_ik(S, x, yn, s, *top), armR=neck_ik(S, x, yn, s, *low, down=True), wind=0.25)
    base.update(kw)
    q = talk_pose(list(lines), t, seed, base)
    ht = (top[0] - dx * 0.3, top[1] - dy * 0.3)
    return at_neck(S, P(**q), t, x, yn, s) + broom(ht[0], ht[1], tip[0], tip[1], s * 1.6), q


def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    cam = cam_push(1.1, 1.14, 540, LIFT, dur)

    def mid(t):
        o = pigeons(t, 900, 420, n=4, s=0.9, dx=-120, dy=-10, seed=3) + father_loom(t + 30.0)
        o += cow_at(t, CX2, CF2, CS2, look=0.2 + 0.2 * math.sin(t * 0.5), blink=1.0 if 2.2 < t % 4.0 < 2.36 else 0.0, ear=0.3)
        g, _ = sweeper(GP, t, GX2, GF2, GS2)
        return o + g
    return [Shot(dur, yard("morning"), mid, cam=cam, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6, fade_in=0.4,
                 sun=(1000, 300, 900, (0.10, 0.07, 0.03)), fx=[Motes(30, 21, (255, 240, 200), (0, 300, W, 1300), (-6, -3), amax=70)])]


# ================================================================ S3 the new house rules (11.0-43.2)
CARPET_AT = (560, 1262, 940, 1330)       # the rug in front of the house door (x0, far y, x1, near y)
MBS = (820, 1300, 0.37)                  # Molla Baji seated on it (x, floor, scale)
SSS = (660, 1306, 0.37)                  # her daughter seated beside her


def heap_yard(k=1.0):
    """the mountain of cotton by the storeroom door"""
    return cotton_heap(930, 1330, 300, 250, seed=31, k=k)


def s3():
    # A: the girl sweeps near the cow; the cow looks at her (narration: "No one else could hear the cow speak… only the girl.")
    durA = AU.CARPET - AU.SWEEP
    camA = cam_push(1.14, 1.2, 540, LIFT, durA)

    def midA(t):
        look = ease((t - 1.0) / 0.8)
        o = father_loom(t + 34.0)
        o += cow_at(t, CX2, CF2, CS2, look=0.3 + 0.6 * look, gx=-0.8, blink=1.0 if 3.1 < t < 3.26 else 0.0, ear=0.4)
        g, _ = sweeper(GP, t, GX2 + 30, GF2, GS2, amp=1.0 - 0.7 * ease((t - 1.6) / 0.6), turn=lerp(-0.25, 0.35, ease((t - 1.6) / 0.6)),
                       gx=lerp(-0.6, 0.9, ease((t - 1.6) / 0.6)), gy=lerp(0.55, -0.1, ease((t - 1.6) / 0.6)), smile=0.45 * ease((t - 2.2) / 0.5))
        return o + g
    A = Shot(durA, yard("morning"), midA, cam=camA, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6,
             sun=(1000, 300, 900, (0.10, 0.07, 0.03)))

    # B: Molla Baji and her daughter on their rug with a bowl of sweets (narration: "And her new mother was not sweet anymore.")
    durB = AU.MB_SHARP - AU.CARPET
    bgB = zoomed("yard_morning", lambda: mbg.yard("morning"), 700, 1000, 1.55, 5)
    mx_, mfl, ms = 690, 1300, 0.82
    sx_, sfl, ss = 380, 1310, 0.82
    myn = seat_neck(MOLLA_BAJI, mfl, ms); syn = seat_neck(STEPSISTER, sfl, ss)
    bowl = (548, myn + 230)

    def midB(t):
        reach = 0.5 + 0.5 * math.sin(t * 2.2)
        mq = P(turn=-0.2, gx=-0.4, gy=0.2, smile=0.6, legs="sit", armR=neck_ik(MOLLA_BAJI, mx_, myn, ms, bowl[0] + 10, bowl[1] + 14, down="auto"),
               armL=(12, 75), blink=blink_at(t, 41), wind=0.05)
        hand = (lerp(bowl[0] - 10, sx_ + 60, reach), lerp(bowl[1] - 18, syn + 120, reach))
        sq = P(turn=0.3, gx=0.5, gy=0.3, smile=0.7, legs="sit", armL=neck_ik(STEPSISTER, sx_, syn, ss, *hand), armR=(12, 75),
               mouth_o=0.25 * max(0.0, math.sin(t * 9)) * (reach < 0.4), blink=blink_at(t, 42), wind=0.05)
        o = carpet(150, 1230, 1040, 1420)
        o += at_neck(STEPSISTER, sq, t, sx_, syn, ss) + at_neck(MOLLA_BAJI, mq, t, mx_, myn, ms) + sweets_bowl(*bowl, 0.85)
        return o
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 540, 860, durB), light=CLOSE_L, grade="warm", bloom=0.5)

    bgM = zoomed("yard_morning", lambda: mbg.yard("morning"), 760, 940, 1.9, 8)
    # C: Molla Baji close (seated), sharp: "Faster, girl! This yard won't sweep itself!"
    durC = AU.SIS_POINT - AU.MB_SHARP
    LC = L(AU.MB_SHARP, "p2s3c")

    def midC(t):
        pt = ease((t - 0.3) / 0.25)
        q = tp(LC, t, 43, turn=-0.3, gx=-0.85, gy=0.1, smile=-0.5, furrow=1.0, brow=-0.4, armL="relaxed",
               armR="point" if pt > 0.5 else "relaxed", wind=0.05)
        return at_neck(MOLLA_BAJI, q, t, 600, 1090, 1.25)
    C = Shot(durC, bgM, midC, cam=cam_push(1.0, 1.05, 560, 860, durC), light=CLOSE_L, grade="warm", bloom=0.5)

    # D: the stepsister close, pointing and grinning: "Mother, look! She missed a spot!"
    durD = AU.SORRY - AU.SIS_POINT
    LD = L(AU.SIS_POINT, "p2s3d")
    bgS = zoomed("yard_morning", lambda: mbg.yard("morning"), 560, 980, 1.8, 8)

    def midD(t):
        q = tp(LD, t, 44, turn=-0.3, gx=-0.8, gy=0.25, smile=0.75, furrow=0.5, brow=0.5, armR="point", armL="chest", tilt=4, wind=0.05)
        return at_neck(STEPSISTER, q, t, 560, 1060, 1.3)
    D = Shot(durD, bgS, midD, cam=cam_push(1.0, 1.04, 540, 860, durD), light=CLOSE_L, grade="warm", bloom=0.5)

    # E: the girl sweeps again, head down: "I'm sorry… I'll sweep it again."
    durE = AU.FATHER_T - AU.SORRY
    LE = L(AU.SORRY, "p2s3e")
    bgE = zoomed("yard_morning", lambda: mbg.yard("morning"), 260, 980, 1.7, 7)

    def midE(t):
        g, _ = sweeper(GP, t, 600, 1760, 1.05, lines=LE, seed=45, rate=1.6, turn=-0.2, gx=-0.5, gy=0.6, sad=0.7, brow=0.5, furrow=-0.2)
        return g
    E = Shot(durE, bgE, midE, cam=cam_push(1.0, 1.04, 560, 860, durE), light=CLOSE_L, grade="warm", bloom=0.5)

    # F: the father at his loom: he stops, looks up, opens his mouth… looks down and beats the weft again (narration)
    durF = AU.COTTON - AU.FATHER_T
    bgF = zoomed("yard_morning", lambda: mbg.yard("morning"), 330, 900, 2.1, 5)

    def midF(t):
        x, yn, s = 700, 1020, 1.0
        stop = ease((t - 0.3) / 0.4) * (1 - ease((t - 2.7) / 0.4))
        b = 0.5 + 0.5 * math.sin(t * 2 * math.pi / 0.8)
        tx = lerp(x - 250, x - 150, stop); ty = lerp(yn + 200 - 90 * b, yn + 300, stop)
        look = ease((t - 0.5) / 0.4) * (1 - ease((t - 2.3) / 0.5))
        q = P(turn=lerp(-0.2, 0.3, look), gx=lerp(-0.9, 0.8, look), gy=lerp(0.2, 0.0, look) + 0.6 * ease((t - 2.3) / 0.4), sad=0.3 + 0.5 * ease((t - 1.8) / 0.5),
              brow=0.3 + 0.3 * look, mouth_o=0.25 * ease((t - 1.2) / 0.2) * (1 - ease((t - 1.9) / 0.2)), blink=blink_at(t, 46),
              armR=neck_ik(FATHER, x, yn, s, tx, ty), armL=(12, 75), legs="sit", nod=6 * ease((t - 2.3) / 0.4), wind=0.1)
        return at_neck(FATHER, q, t, x, yn, s) + beater(tx - 6, ty - 10, lerp(-70, -40, stop), 0.95)
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.05, 600, 860, durF), light=dict(rim=(5, -3), rim_col=(1.0, 0.84, 0.6), rim_str=0.55,
                                                                                    ramp=(0, W, 0.84, 1.0)), grade="warm", bloom=0.5)

    bgC = zoomed("yard_morning", lambda: mbg.yard("morning"), 900, 1150, 1.5, 6)
    hk = lambda X, Y: ((X - 900) * 1.5 + 540, (Y - 1150) * 1.5 + 960)     # a yard point in this crop (the pool's right edge at x ~390)
    hx, hy = hk(1000, 1330)
    # G: Molla Baji (standing) by the mountain of cotton: "Now take that yellow cow to the meadow… and spin all this cotton."
    durG = AU.MOUNTAIN - AU.COTTON
    LG = L(AU.COTTON, "p2s3g")
    gx_, gfeet, gs = 500, 1640, 0.8

    def midG(t):
        yn = feet_neck(MOLLA_BAJI, gfeet, gs)
        offer = ease((t - 1.9) / 0.4)
        q = tp(LG, t, 47, turn=-0.2 + 0.3 * offer, gx=-0.6 + 1.3 * offer, gy=0.1, smile=0.4, brow=0.3, furrow=0.3,
               armL="offer" if offer > 0.5 else "hip", armR="hip", wind=0.1)
        return cotton_heap(hx + 30, hy + 120, 520, 600, seed=31) + at_neck(MOLLA_BAJI, q, t, gx_, yn, gs)
    G = Shot(durG, bgC, midG, cam=cam_push(1.0, 1.04, 540, 860, durG), light=CLOSE_L, grade="warm", bloom=0.55)

    # H: the girl close, looking up at the heap: "All of it? But it's a mountain!"
    durH = AU.NOSUP - AU.MOUNTAIN
    LH = L(AU.MOUNTAIN, "p2s3h")

    def midH(t):
        q = tp(LH, t, 48, turn=0.35, gx=0.8, gy=-0.7, brow=1.0, furrow=-0.5, sad=0.3, mouth_o=0.0, armR=(14, 40), armL="chest", wind=0.1)
        return cotton_heap(1020, 1500, 700, 980, seed=32) + at_neck(GP, q, t, 420, 1080, 1.25)
    H = Shot(durH, bgC, midH, cam=cam_push(1.0, 1.04, 480, 860, durH), light=CLOSE_L, grade="warm", bloom=0.5)

    # I: Molla Baji, hands on her hips: "All of it, before sunset! No thread, no supper!"
    durI = AU.GIGGLE - AU.NOSUP
    LI = L(AU.NOSUP, "p2s3i")

    def midI(t):
        q = tp(LI, t, 49, turn=-0.3, gx=-0.85, gy=0.15, smile=-0.3 + 0.6 * ease((t - 2.5) / 0.4), furrow=1.0, brow=-0.3, armL="hip", armR="hip",
               wind=0.1)
        return at_neck(MOLLA_BAJI, q, t, 600, 1000, 1.15)
    I = Shot(durI, bgM, midI, cam=cam_push(1.0, 1.06, 560, 860, durI), light=CLOSE_L, grade="warm", bloom=0.5)

    # J: the stepsister sings "No supper! No supper!", wagging her finger, and giggles
    durJ = AU.S["s4"] - AU.GIGGLE
    LJ = L(AU.GIGGLE, "p2s3j")

    def midJ(t):
        wag = math.sin(t * 9)
        laugh = ease((t - 1.6) / 0.2)
        q = tp(LJ, t, 50, turn=-0.25 + 0.12 * math.sin(t * 6), gx=-0.6, gy=0.2, smile=0.9, furrow=0.3, brow=0.5,
               armR=(lerp(70, 95, 0.5 + 0.5 * wag), lerp(20, 60, 0.5 + 0.5 * wag)), armL="chest", tilt=6 * math.sin(t * 6), wind=0.05)
        if laugh > 0:
            q["mouth_o"] = max(q["mouth_o"], 0.45 * laugh * (0.6 + 0.4 * math.sin(t * 22))); q["blink"] = 0.9 * laugh
        return at_neck(STEPSISTER, P(**q), t, 560, 1060, 1.3)
    J = Shot(durJ, bgS, midJ, cam=cam_push(1.0, 1.05, 540, 860, durJ), light=CLOSE_L, grade="warm", bloom=0.5, fade_out=0.5)
    return [A, B, C, D, E, F, G, H, I, J]




# ================================================================ S4 the meadow (43.2-76.8): the cotton, the cow speaks, the thread
def body_pt(S, x, yn, s, bx, by):
    """a point in a person's body coordinates (neck at 0, 0) on the screen"""
    return x + bx * s * S["bs"], yn + by * s * S["bs"]


def spinner_q(S, x, yn, s, t, tuft_xy=(300, -220), pinch=(-130, 260), **kw):
    """a girl spinning with a drop spindle: her left hand raised out to the side with the cotton (armL), the right hand pinching the
    thread (armR)"""
    q = dict(armL=("ik",) + tuple(tuft_xy) + ("auto",), armR=("ik",) + tuple(pinch) + ("auto",))
    q.update(kw)
    tx, ty = body_pt(S, x, yn, s, *tuft_xy); px, py = body_pt(S, x, yn, s, *pinch)
    return q, (tx + 6 * s, ty - 46 * s), (px - 4 * s, py + 14 * s)


def s4():
    # A: the girl leads the cow across the meadow, the cotton tied on her back (narration; caption "The meadow by the stream")
    durA = AU.SPIN - AU.WALK
    camA = cam_push(1.24, 1.28, 600, LIFT, durA)
    gfeet = 1452; gs = mbg.meadow_scale(gfeet); cs = gs * 2.2

    def midA(t):
        x = 880 - 64 * t
        yn = feet_neck(GP, gfeet, gs)
        cx_ = x + 120 + 330 * cs; cfeet = gfeet - 12
        hand = (x + 150 * gs, yn + 420 * gs)
        halter = cow_point(cx_, cfeet, cs, -300, -286)
        o = cow_at(t, cx_, cfeet, cs, walk=True, phase=t * 5.2, look=0.15, gx=-0.6, ear=0.3, blink=1.0 if 2.6 < t < 2.76 else 0.0)
        o += bundle(x + 150 * gs, yn - 70 * gs, gs * 1.45)
        q = P(turn=-0.35, gx=-0.7, gy=0.0, smile=0.0, sad=0.3, legs="walk", phase=t * 7.0, armR="relaxed", armL=neck_ik(GP, x, yn, gs, *hand, down=True),
              wind=0.3, blink=blink_at(t, 61))
        o += at_feet(GP, q, t, x, gfeet, gs) + rope(hand, halter, sag=40 * cs, w=4)
        return o
    A = Shot(durA, meadow("day"), midA, cam=camA, bg_par=1.0, light=MEADOW_L, grade="warm", bloom=0.6, fade_in=0.4,
             sun=(980, 260, 900, (0.08, 0.06, 0.03)), fx=[Motes(30, 62, (255, 246, 210), (0, 300, W, 1300), (-8, -3), amax=60)])

    # B: she spins beside the mountain of cotton; the cow grazes; the thread snaps; "I'll never finish… never."; she hides her face
    durB = AU.COW_TALK - AU.SPIN
    LB = L(AU.SPIN, "p2s4b")
    bgB = zoomed("meadow_day", lambda: mbg.meadow("day"), 520, 1290, 1.5, 5)
    x, fl, s = 500, 1120, 0.9
    yn = seat_neck(GP, fl, s)
    brk = AU.BREAK_T - AU.SPIN

    def midB(t):
        o = cow_at(t, 1340, 1060, 1.4, head_down=1.0, look=0.0, ear=0.4, blink=0.0)
        o += cotton_heap(150, 1190, 460, 620, seed=41)
        cry = ease((t - (LB[0][1] + 2.0)) / 0.4)
        look_heap = ease((t - (brk + 0.7)) / 0.4)
        w = ease((t - brk - 0.45) / 0.4)                                     # her hands sink into her lap, the cotton with them
        q, tuftp, pinchp = spinner_q(GP, x, yn, s, t, tuft_xy=(lerp(300, 150, w), lerp(-220, 300, w)), pinch=(lerp(-130, -60, w), lerp(260, 300, w)),
                                     turn=lerp(-0.1, -0.35, look_heap), gx=lerp(0.0, -0.8, look_heap), gy=lerp(0.4, 0.3, look_heap), legs="sit",
                                     sad=0.3 + 0.6 * ease((t - brk) / 0.5), brow=0.4 + 0.4 * ease((t - brk) / 0.5), furrow=-0.2, wind=0.2)
        if cry > 0:       # she wipes her eyes with her sleeve
            (e1x, e1y), (e2x, e2y) = eye_xy(GP, x, yn, s, q)
            q["armR"] = neck_ik(GP, x, yn, s, e1x - 6 * s + 8 * s * math.sin(t * 5), e1y + 34 * s, down="auto")
            q["nod"] = 10 * cry; q["blink"] = 1.0; q["gy"] = 0.8
        qq = talk_pose(LB, t, 63, q)
        if cry > 0:
            qq["blink"] = 1.0; qq["nod"] += 3 * math.sin(t * 9) * cry
        o += at_neck(GP, P(**qq), t, x, yn, s)
        o += tuft(tuftp[0], tuftp[1], 30 * s, 7)
        if t < brk:
            o += thread([tuftp, ((tuftp[0] + pinchp[0]) / 2 + 10, (tuftp[1] + pinchp[1]) / 2), pinchp], width=2.2)
            sx, sy = pinchp[0], pinchp[1] + 6
            o += thread([pinchp, (sx, sy)], width=2.2) + spindle(sx, sy, 0.85 * s, spin=t * 13, wound=0.35 + 0.05 * t)
        else:
            u = ease((t - brk) / 0.35)
            o += thread([tuftp, (tuftp[0] - 20 + 30 * math.sin(t * 7), tuftp[1] + 60 - 20 * u)], width=2.0)
        if t >= brk:      # the spindle has fallen on the grass
            u = ease((t - brk) / 0.3)
            o += spindle(lerp(x - 130 * s * 0.64, x - 230, u), lerp(yn + 270 * s * 0.64, fl - 10, u), 0.85 * s, spin=0.5, wound=0.55, ang=lerp(0, 78, u))
        return o
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 520, 880, durB), light=MEADOW_L, grade="warm", bloom=0.5)

    # C/E: the two-shot: the cow at the right, big; the girl at the left
    bgC = zoomed("meadow_day", lambda: mbg.meadow("day"), 620, 1230, 1.45, 5)
    CX, CF, CSC = 920, 1330, 1.6
    mouth_xy = cow_point(CX, CF, CSC, -315, -246)
    durC = AU.INMOUTH - AU.COW_TALK
    LC = L(AU.COW_TALK, "p2s4c")
    gx_, gfl, gs_ = 190, 1250, 0.85
    gyn = seat_neck(GP, gfl, gs_)

    def midC(t):
        up = ease((t - 0.2) / 0.7)
        o = cow_at(t, CX, CF, CSC, head_down=1 - up, look=0.35 * up, gx=-0.7, ear=0.5, mouth_o=lip(LC, t), glow=0.15 + 0.4 * ease((t - 0.9) / 0.6),
                   blink=1.0 if 3.3 < t < 3.45 else 0.0)
        down = ease((t - 0.3) / 0.4)
        wonder = ease((t - 1.2) / 0.5)
        ex, ey = head_xy(GP, gx_, gyn, gs_, 0, -170)
        q = P(turn=0.4, gx=0.8, gy=lerp(0.6, -0.5, down), sad=0.6 - 0.4 * wonder, brow=0.5 + 0.5 * wonder, furrow=-0.4, mouth_o=0.25 * wonder, legs="sit",
              armL=neck_ik(GP, gx_, gyn, gs_, lerp(ex + 30 * gs_, gx_ + 120 * gs_, down), lerp(ey, gyn + 300 * gs_, down), down="auto"),
              armR=neck_ik(GP, gx_, gyn, gs_, lerp(ex - 30 * gs_, gx_ - 60 * gs_, down), lerp(ey, gyn + 330 * gs_, down), down="auto"),
              blink=1.0 if t < 0.3 else blink_at(t, 64), wind=0.15)
        o += at_neck(GP, q, t, gx_, gyn, gs_)
        (e1x, e1y), (e2x, e2y) = eye_xy(GP, gx_, gyn, gs_, q)
        o += tear(e2x - 2, e2y + 24, 0.8)
        return o

    def cow_glow(t):
        return mouth_xy[0] + 60, mouth_xy[1] - 120
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.04, 540, 900, durC), light=MEADOW_L, grade="warm", bloom=0.6,
             fx=[Glow(lambda t: cow_glow(t) if t > 0.9 else None, 260, (255, 226, 140), 0.3)])

    # D: the girl close: "In your mouth?"
    durD = AU.MAGIC - AU.INMOUTH
    LD = L(AU.INMOUTH, "p2s4d")
    bgD = zoomed("meadow_day", lambda: mbg.meadow("day"), 360, 1150, 1.8, 9)

    def midD(t):
        q = tp(LD, t, 65, turn=0.3, gx=0.75, gy=-0.35, brow=0.9, furrow=-0.5, sad=0.2, smile=0.1, tilt=-5, armR="relaxed", armL="relaxed", wind=0.15)
        o = at_neck(GP, q, t, 540, 1080, 1.3)
        (e1x, e1y), (e2x, e2y) = eye_xy(GP, 540, 1080, 1.3, q)
        return o + tear(e2x - 2, e2y + 30, 1.0)
    D = Shot(durD, bgD, midD, cam=cam_push(1.02, 1.06, 540, 860, durD), light=MEADOW_L, grade="warm", bloom=0.5)

    # E: she feeds the cow a tuft; the cow chews and glows; a fine white thread comes out of her mouth; the girl winds it on her spindle
    durE = AU.TAKE - AU.MAGIC
    LE = L(AU.MAGIC, "p2s4e")
    th = AU.THREAD_T - AU.MAGIC
    ex_, efeet, es = 125, 1530, 0.66
    eyn = feet_neck(GP, efeet, es)

    def midE(t):
        feed = ease((t - 0.1) / 0.8) * (1 - ease((t - 1.2) / 0.4))
        took = t > 1.05
        chew = (0.25 + 0.25 * math.sin(t * 9)) if 1.1 < t < th + 0.2 else 0.0
        glow = 0.2 + 0.8 * ease((t - 1.3) / 0.8)
        content = ease((t - 1.4) / 0.5)
        o = cow_at(t, CX, CF, CSC, look=0.35, gx=-0.7, ear=0.5, mouth_o=max(chew, 0.5 * ease((t - 0.85) / 0.15) * (1 - ease((t - 1.1) / 0.1)),
                                                                           0.12 if t > th else 0.0),
                   glow=glow, blink=0.55 * content if t < th + 1.0 else (1.0 if 5.2 < t < 5.35 else 0.25))
        # her left hand: first the tuft to the cow's mouth, then (after the thread comes) pinching the thread up high
        mx, my = mouth_xy
        if t < th + 0.3:
            hand = (lerp(ex_ + 170 * es, mx - 18, feed), lerp(eyn + 330 * es, my + 4, feed))
        else:
            u = ease((t - th - 0.3) / 0.6)
            hand = (lerp(mx - 40, ex_ + 300 * es * 0.64, u), lerp(my + 10, eyn - 260 * es * 0.64, u))
        joy = ease((t - th - 0.2) / 0.6)
        look_cam = ease((t - (LE[0][1] - 0.2)) / 0.4)
        q = talk_pose(LE, t, 66, dict(turn=lerp(0.4, 0.15, look_cam), gx=lerp(0.8, 0.1, look_cam), gy=lerp(0.1, 0.0, look_cam) - 0.3 * joy * (1 - look_cam),
                                      smile=0.2 + 0.7 * joy, brow=0.4 + 0.5 * joy, sad=0.3 * (1 - joy), furrow=-0.4,
                                      armL=neck_ik(GP, ex_, eyn, es, *hand, down="auto"), armR=neck_ik(GP, ex_, eyn, es, ex_ - 40 * es, eyn + 330 * es, down="auto"),
                                      wind=0.2))
        o += at_neck(GP, P(**q), t, ex_, eyn, es)
        if not took:
            o += tuft(hand[0] + 8, hand[1] - 18, 28, 9)
        if t > th:
            k = ease((t - th) / 0.5)
            px_, py_ = hand[0] + 4, hand[1] - 10
            mid_ = ((mx + px_) / 2, min(my, py_) - 70 - 12 * math.sin(t * 2))
            o += thread([(mx - 6, my + 2), mid_, (px_, py_)] if k >= 1 else [(mx - 6, my + 2), (lerp(mx - 6, px_, k), lerp(my + 2, py_, k))],
                        glow=1.0, t=t, width=3.6, sparkle=1.0, seed=3)
            if t > th + 0.9:
                sx, sy = px_, py_ + 8
                o += thread([(px_, py_), (sx, sy + 20)], width=3.0) + spindle(sx, sy + 20, 0.62, spin=t * 14, wound=0.2 + 0.12 * (t - th))
            o += glint(mx - 8, my - 4, 0.6 + 0.4 * math.sin(t * 7), 22)
        return o
    E = Shot(durE, bgC, midE, cam=cam_push(1.0, 1.06, 480, 900, durE), light=MEADOW_L, grade="warm", bloom=0.7,
             fx=[Glow(lambda t: (mouth_xy[0], mouth_xy[1] - 40) if t > 1.3 else None, 300, (255, 220, 130), 0.45),
                 Motes(40, 67, (255, 232, 160), (200, 600, 900, 1100), (0, -20), (1.5, 3.2), 150)])

    # F: the cow's face close: "Take the thread, my moon. And tell no one."
    durF = AU.SUNSET - AU.TAKE
    LF = L(AU.TAKE, "p2s4f")
    bgF = zoomed("meadow_day", lambda: mbg.meadow("day"), 700, 1050, 1.7, 10)

    def midF(t):
        bl = 1.0 if 2.9 < t < 3.05 else 0.0
        return (f'<g transform="translate(540,{820 + 5 * math.sin(t * 0.8):.1f}) rotate({-3 + 2 * math.sin(t * 0.6):.1f},540,820) scale(1.0)">' +
                cow_face(t, blink=bl, gx=-0.3, gy=0.1, sad=0.15, mouth_o=lip(LF, t), glow=0.6) + '</g>')
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.05, 540, 800, durF), light=dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.7), rim_str=0.5),
             grade="warm", bloom=0.6, fx=[Motes(30, 68, (255, 232, 160), (100, 300, 980, 1300), (0, -14), (1.5, 3.0), 120)])

    # G: sunset: the heap is gone, a basket full of thread balls; the girl hugs the cow's neck (narration)
    durG = AU.S["s5"] - AU.SUNSET
    camG = cam_push(1.16, 1.2, 540, LIFT, durG)
    cxg, cfg, csg = 700, 1440, 1.0
    gxg, gfg, gsg = 545, 1470, mbg.meadow_scale(1470)
    gyng = feet_neck(GP, gfg, gsg)

    def midG(t):
        o = cow_at(t, cxg, cfg, csg, look=0.3, gx=-0.4, blink=0.5 + 0.5 * (2.4 < t < 2.7), ear=0.3, glow=0.25)
        neck_l = cow_point(cxg, cfg, csg, -150, -300); neck_r = cow_point(cxg, cfg, csg, -250, -270)
        q = P(turn=-0.4, gx=-0.6, gy=0.1, smile=0.8, blink=0.9, tilt=-8, armL=neck_ik(GP, gxg, gyng, gsg, *neck_l), armR=neck_ik(GP, gxg, gyng, gsg, *neck_r),
              wind=0.2)
        o += at_feet(GP, q, t, gxg, gfg, gsg)
        o += thread_basket(250, 1450, 0.62, n=11)
        return o
    G = Shot(durG, meadow("sunset"), midG, cam=camG, bg_par=1.0, light=SUNSET_L, grade="fire", bloom=0.8, fade_out=0.6,
             fx=[Motes(40, 69, (255, 210, 150), (0, 400, W, 1300), (4, -6), amax=80)])
    return [A, B, C, D, E, F, G]


# ================================================================ S5 home at dusk (76.8-94.2): Molla Baji and the thread
def s5():
    # A: the girl comes into the yard with a basket of thread; the cow behind her; Molla Baji waits with her hands on her hips
    durA = AU.SILK - AU.HOME
    camA = cam_push(1.14, 1.17, 540, LIFT, durA)

    def midA(t):
        u = ease(t / 2.4)
        x = lerp(-40, 560, u); feet = 1322; s = mbg.yard_scale(feet)
        yn = feet_neck(GP, feet, s)
        o = cow_at(t, lerp(-500, 20, u), 1300, 0.8, flip=True, walk=t < 2.4, phase=t * 5.0, look=0.1, ear=0.2)
        o += at_feet(MOLLA_BAJI, P(turn=-0.3, gx=-0.7, gy=0.2, smile=-0.2, furrow=0.7, armL="hip", armR="hip", blink=blink_at(t, 71), wind=0.2),
                     t, 800, 1336, mbg.yard_scale(1336))
        o += at_feet(STEPSISTER, P(turn=-0.3, gx=-0.7, gy=0.2, smile=0.5, armL="chest", armR="relaxed", blink=blink_at(t, 72), wind=0.2),
                     t, 905, 1346, mbg.yard_scale(1346))
        bx, by = x + 10 * s, yn + 320 * s
        q = P(turn=0.3, gx=0.7, gy=0.1, sad=0.2, legs="walk" if t < 2.4 else "stand", phase=t * 6.5, wind=0.2, blink=blink_at(t, 73),
              armR=neck_ik(GP, x, yn, s, bx - 90 * s, by + 20 * s, down="auto"), armL=neck_ik(GP, x, yn, s, bx + 90 * s, by + 20 * s, down="auto"))
        o += at_feet(GP, q, t, x, feet, s) + thread_basket(bx, by, 0.75 * s / 0.45 * 0.6, n=9)
        return o
    A = Shot(durA, yard("dusk"), midA, cam=camA, bg_par=1.0, light=DUSKY, grade="fire", bloom=0.6, fade_in=0.4,
             sun=(1080, 500, 900, (0.12, 0.05, 0.02)))

    bgD = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 850, 980, 1.7, 7)
    x, yn, s = 560, 1060, 1.2
    # B/C/E: Molla Baji close, a ball of thread in her hand
    def molla(t, lines, seed, ball=1.0, sharp=0.0, sly=0.0, toss=0.0):
        up = ease(ball)
        hand = (lerp(x + 170, x + 270, up), lerp(yn + 320, yn + 10, up) + 200 * toss)
        q = talk_pose(lines, t, seed, dict(turn=lerp(0.1, -0.3, sharp), gx=lerp(0.6, -0.85, sharp), gy=lerp(-0.1, 0.1, sharp),
                                           smile=0.15 - 0.6 * sharp + 0.7 * sly, furrow=0.6 + 0.4 * sharp - 0.2 * sly, brow=0.1 - 0.3 * sharp + 0.2 * sly,
                                           armL=arm_between(MOLLA_BAJI, neck_ik(MOLLA_BAJI, x, yn, s, x + 170, yn + 320 + 200 * toss, down="auto"),
                                                            neck_ik(MOLLA_BAJI, x, yn, s, x + 270, yn + 10 + 200 * toss, down=True), up, 1), armR="hip", wind=0.1))
        if ball > 0.3 and sharp < 0.5:
            q["blink"] = max(q["blink"], 0.35)
        return at_neck(MOLLA_BAJI, P(**q), t, x, yn, s) + thread_ball(hand[0] + 6, hand[1] - 44, 32, 5)
    durB = AU.WHO - AU.SILK
    LB = L(AU.SILK, "p2s5a")
    B = Shot(durB, bgD, lambda t: molla(t, LB, 74, ball=t / 0.6), cam=cam_push(1.0, 1.04, 560, 860, durB), light=DUSKY, grade="fire", bloom=0.5)
    durC = AU.NOBODY - AU.WHO
    LC = L(AU.WHO, "p2s5b")
    C = Shot(durC, bgD, lambda t: molla(t, LC, 75, ball=1.0, sharp=ease(t / 0.15)), cam=cam_push(1.06, 1.1, 560, 860, durC), light=DUSKY,
             grade="fire", bloom=0.5)

    # D: the girl close with her basket, eyes down: "Nobody… Only the cow was with me."
    durD = AU.TWICE - AU.NOBODY
    LD = L(AU.NOBODY, "p2s5c")
    bgG = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 300, 980, 1.7, 7)

    def midD(t):
        glance = ease((t - 0.9) / 0.3) * (1 - ease((t - 1.8) / 0.3))
        gx_, gyn, gs = 540, 1040, 1.25
        q = tp(LD, t, 76, turn=0.2 - 0.3 * glance, gx=0.5 - 1.2 * glance, gy=0.7 - 0.6 * glance, sad=0.5, brow=0.5, furrow=-0.3,
               armR=neck_ik(GP, gx_, gyn, gs, gx_ - 175, gyn + 420), armL=neck_ik(GP, gx_, gyn, gs, gx_ + 190, gyn + 420), wind=0.1)
        return at_neck(GP, q, t, gx_, gyn, gs) + thread_basket(gx_ + 8, gyn + 420, 1.15, n=10)
    D = Shot(durD, bgG, midD, cam=cam_push(1.0, 1.04, 540, 860, durD), light=DUSKY, grade="fire", bloom=0.5)

    durE = AU.SEE - AU.TWICE
    LE = L(AU.TWICE, "p2s5d")
    E = Shot(durE, bgD, lambda t: molla(t, LE, 77, ball=1.0 - ease((t - 1.6) / 0.5), sharp=0.6, sly=ease((t - 0.3) / 0.5)),
             cam=cam_push(1.04, 1.08, 560, 860, durE), light=DUSKY, grade="fire", bloom=0.5)

    # F1: Molla Baji looks across the yard at the cow: "Only the cow, hmm? We'll see." — a glint in her eyes
    durF1 = 3.0
    LF = L(AU.SEE, "p2s5e")
    xf, ynf, sf = 600, 1120, 1.45

    def midF1(t):
        turn = ease((t - 0.2) / 0.8)
        q = talk_pose(LF, t, 78, dict(turn=lerp(-0.1, -0.5, turn), gx=lerp(-0.2, -1.0, turn), gy=0.1, smile=0.5, furrow=0.9, brow=-0.2, tilt=-3,
                                       armL="relaxed", armR="relaxed", wind=0.05))
        q["blink"] = max(q["blink"], 0.4 * turn)
        o = at_neck(MOLLA_BAJI, P(**q), t, xf, ynf, sf)
        g = max(0.0, 1 - abs(t - 2.65) / 0.3)
        if g > 0:
            for ex, ey in eye_xy(MOLLA_BAJI, xf, ynf, sf, q):
                o += glint(ex - 10, ey - 14, g, 22)
        return o
    F1 = Shot(durF1, bgD, midF1, cam=cam_push(1.0, 1.08, 600, 880, durF1), light=dict(DUSKY, rim_str=0.9), grade="fire", bloom=0.6)

    # F2: the cow by the tree looks back at her, calm; a slow blink
    durF2 = AU.S["s6"] - AU.SEE - durF1
    bgT = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 140, 900, 1.8, 9)

    def midF2(t):
        bl = max(0.0, 1 - abs(t - 1.0) / 0.3) if 0.7 < t < 1.3 else 0.0
        return f'<g transform="translate(540,820) scale(0.95)">' + cow_face(t, blink=min(1.0, bl * 1.3), gx=0.4, gy=0.0, sad=0.25, glow=0.0) + '</g>'
    F2 = Shot(durF2, bgT, midF2, cam=cam_push(1.0, 1.04, 540, 800, durF2), light=DUSKY, grade="fire", bloom=0.5, fade_out=0.6)
    return [A, B, C, D, E, F1, F2]


# ================================================================ S6 years later (the girl is 16 now): the wind and the well (94.2-115.8)
WHEAP = (250, 1432)                      # the heap of cotton in the windy meadow (x, foot)


def ball_path(u, pts):
    """a bouncing path through key points (x, y) with arcs between them: u 0..1"""
    n = len(pts) - 1
    i = min(n - 1, int(u * n)); f = u * n - i
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    hop = 60 + 0.15 * abs(x1 - x0)
    return lerp(x0, x1, f), lerp(y0, y1, f) - hop * math.sin(math.pi * f)


def behind_well(svg, zoom=None):
    """svg clipped so that what is behind the well (below its far rim, inside the walls) is hidden; zoom (cx, cy, k): the view of zoomed()"""
    pts = [(266, 962)] + [(540 + 274 * math.cos(a), 962 - 52 * math.sin(a)) for a in [math.pi - j * math.pi / 16 for j in range(17)]] + [(814, 962), (822, 1390), (258, 1390)]
    if zoom:
        cx_, cy_, k = zoom
        pts = [((x - cx_) * k + 540, (y - cy_) * k + 960) for x, y in pts]
    d = "M -2000 -2000 H 4000 V 4000 H -2000 Z M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    cid = f"bw{random.randint(0, 10 ** 9)}"
    return f'<clipPath id="{cid}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{cid})">{svg}</g>'


def s6():
    gust = lambda t: 0.6 + 0.4 * max(0.0, math.sin(t * 1.3))
    # A: the windy meadow: she spins by the heap, the cow grazes; a gust snatches a ball of cotton (narration)
    durA = AU.CHASE - AU.WIND
    camA = cam_push(1.14, 1.17, 540, LIFT, durA)
    gx_, gfeet = 470, 1446; gs = mbg.meadow_scale(gfeet) * 0.92
    gyn = feet_neck(G16, gfeet, gs)
    gt = AU.GUST_T - AU.WIND
    pathA = [(WHEAP[0] + 40, WHEAP[1] - 160), (560, 1380), (760, 1400), (980, 1370), (1250, 1390)]

    def midA(t):
        o = cotton_heap(*WHEAP, 300, 260, seed=61, uid="a")
        o += cow_at(t, 860, 1400, 0.9, head_down=0.8 * (1 - ease((t - gt) / 0.4)), look=0.3 * ease((t - gt) / 0.4), gx=0.6, ear=0.8)
        turn = ease((t - gt - 0.2) / 0.4)
        q, tuftp, pinchp = spinner_q(G16, gx_, gyn, gs, t, turn=lerp(-0.1, 0.4, turn), gx=lerp(0.0, 0.9, turn), gy=0.2, brow=0.3 + 0.6 * turn,
                                     mouth_o=0.3 * turn, wind=1.0, blink=blink_at(t, 81))
        o += at_neck(G16, P(**q), t, gx_, gyn, gs) + tuft(tuftp[0], tuftp[1], 26 * gs / 0.45, 8)
        o += thread([tuftp, ((tuftp[0] + pinchp[0]) / 2 + 12 * math.sin(t * 5), (tuftp[1] + pinchp[1]) / 2), pinchp], width=1.8)
        o += thread([pinchp, (pinchp[0] + 10 * math.sin(t * 3), pinchp[1] + 6)], width=1.8) + spindle(pinchp[0] + 10 * math.sin(t * 3), pinchp[1] + 6,
                                                                                                    0.62 * gs, spin=t * 13, wound=0.5, ang=6 * math.sin(t * 3))
        if t > gt:
            u = min(1.0, (t - gt) / 1.6)
            bx, by = ball_path(u, pathA)
            o += cotton_ball(bx, by, 30, rot=t * 400)
        return o
    A = Shot(durA, meadow("windy"), midA, cam=camA, bg_par=1.0, light=WINDY_L, grade=None, bloom=0.4, fade_in=0.4,
             fx=[Gusts(50, 82, strength=gust)])

    # B: she runs after it across the grass: "No! Come back!"
    durB = AU.FALL - AU.CHASE
    LB = L(AU.CHASE, "p2s6b")
    bgB = zoomed("meadow_windy", lambda: mbg.meadow("windy"), 760, 1260, 1.6, 3)
    pathB = [(260, 1620), (520, 1640), (780, 1610), (1040, 1630), (1300, 1620)]

    def midB(t):
        u = t / durB
        bx, by = ball_path(min(1.0, 0.15 + u * 0.95), pathB)
        o = cotton_ball(bx, by - 30, 44, rot=t * 500)
        x = lerp(-120, 760, ease(u * 0.95)); feet = 1720; s = 0.62
        q = talk_pose(LB, t, 83, dict(turn=0.45, gx=0.9, gy=0.2, brow=0.9, furrow=0.2, legs="walk", phase=t * 12, armL="reach", armR=(30, 40), wind=1.0))
        o += at_feet(G16, P(**q), t, x, feet, s)
        return o
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.03, 540, 900, durB), light=WINDY_L, grade=None, bloom=0.4, fx=[Gusts(40, 84, strength=gust)])

    # C: at the well: the ball hops onto the rim and drops in; she runs up behind the well and leans over it: "It fell into the old well!"
    durC = AU.WORRY - AU.FALL
    LC = L(AU.FALL, "p2s6c")
    camC = cam_push(1.08, 1.12, 540, LIFT, durC)
    cxw, rim, hw = mbg.WELL
    hole_cy = (rim + mbg.WELL_BACK) / 2 - 6; hole_rx = hw - 20; hole_ry = (rim - mbg.WELL_BACK) / 2 + 12
    drop = AU.DROP_T - AU.FALL
    bs_ = 0.44
    byn = 700                                # her neck when she stands behind the well (her feet are hidden by it)

    def midC(t):
        o = ""
        arrive = ease((t - (drop - 0.3)) / 1.2)
        x = lerp(-140, cxw, arrive)
        lean = ease((t - drop - 1.0) / 0.4)
        q = talk_pose(LC, t, 85, dict(turn=lerp(0.45, 0.0, lean), gx=lerp(0.9, 0.0, lean), gy=lerp(0.2, 0.9, lean), brow=0.8, sad=0.4 * lean, tilt=0,
                                      nod=16 * lean, legs="walk" if arrive < 0.98 else "stand", phase=t * 12, wind=1.0,
                                      armL=neck_ik(G16, x, byn, bs_, cxw + 80, 898) if lean > 0.2 else "reach",
                                      armR=neck_ik(G16, x, byn, bs_, cxw - 80, 898) if lean > 0.2 else (30, 40)))
        o += behind_well(at_neck(G16, P(**q), t, x, byn, bs_))
        if t < drop:
            u = t / drop
            bx, by = ball_path(u, [(-60, 1440), (180, 1470), (430, 985), (520, 960)])
            o += cotton_ball(bx, by - 26, 30, rot=t * 420)
        elif t < drop + 0.6:
            f = ease((t - drop) / 0.6)
            o += (f'<clipPath id="hole"><ellipse cx="{cxw}" cy="{hole_cy:.1f}" rx="{hole_rx}" ry="{hole_ry:.1f}"/></clipPath>'
                  f'<g clip-path="url(#hole)" opacity="{1 - f:.2f}">' + cotton_ball(530, 940 + 120 * f, 30 * (1 - 0.5 * f), rot=t * 300) + '</g>')
        return o
    C = Shot(durC, well_full("windy"), midC, cam=camC, bg_par=1.0, light=WINDY_L, grade=None, bloom=0.4, fx=[Gusts(30, 86, strength=gust)])

    # D: the girl close behind the rim, looking down into the dark: "If I go home without it…"
    durD = AU.CAREFUL - AU.WORRY
    LD = L(AU.WORRY, "p2s6d")
    ZW = (540, 830, 1.7)                     # the close view of the well: centre and zoom
    bgW = zoomed("wellfull_windy", lambda: well_full("windy"), ZW[0], ZW[1], ZW[2], 0)
    zx, zy = lambda X: (X - ZW[0]) * ZW[2] + 540, lambda Y: (Y - ZW[1]) * ZW[2] + 960
    dx_, dyn, ds = zx(cxw), zy(byn), bs_ * ZW[2]

    def midD(t):
        q = tp(LD, t, 87, turn=0.0, gx=0.1, gy=0.9, sad=0.8, brow=0.8, furrow=-0.3, nod=16, armL=neck_ik(G16, dx_, dyn, ds, zx(cxw + 80), zy(898)),
               armR=neck_ik(G16, dx_, dyn, ds, zx(cxw - 80), zy(898)), wind=0.8)
        return behind_well(at_neck(G16, q, t, dx_, dyn, ds), ZW)
    D = Shot(durD, bgW, midD, cam=cam_push(1.0, 1.04, 540, 900, durD), bg_par=1.0, light=WINDY_L, grade=None, bloom=0.4,
             fx=[Gusts(20, 88, strength=gust)])

    # E: the cow, worried: "Be careful, my moon! That well is very deep."
    durE = AU.DOWN - AU.CAREFUL
    LE = L(AU.CAREFUL, "p2s6e")
    bgE = zoomed("meadow_windy", lambda: mbg.meadow("windy"), 820, 1120, 1.8, 9)

    def midE(t):
        return (f'<g transform="translate(540,{830 + 4 * math.sin(t * 1.1):.1f}) rotate({3 * math.sin(t * 0.8):.1f},540,830) scale(0.98)">' +
                cow_face(t, blink=1.0 if 2.95 < t < 3.1 else 0.0, gx=-0.4, gy=0.2, sad=0.85, mouth_o=lip(LE, t), glow=0.15) + '</g>')
    E = Shot(durE, bgE, midE, cam=cam_push(1.0, 1.05, 540, 800, durE), light=WINDY_L, grade=None, bloom=0.4, fx=[Gusts(25, 89, strength=gust)])

    # F1: the girl, determined: "I have to get it back." — she takes hold of the well's rope
    durF1 = 2.2
    LF = L(AU.DOWN, "p2s6f")
    ropex = zx(cxw + 28)

    def midF1(t):
        firm = ease((t - 1.4) / 0.3)
        q = tp(LF, t, 90, turn=0.05, gx=0.15, gy=-0.3 + 0.2 * firm, sad=0.1, brow=-0.2 - 0.2 * firm, furrow=0.8, smile=-0.1, nod=6 + 8 * firm,
               armL=neck_ik(G16, dx_, dyn, ds, zx(cxw + 80), zy(898)), armR=neck_ik(G16, dx_, dyn, ds, zx(cxw - 80), zy(898)), wind=0.8)
        return behind_well(at_neck(G16, P(**q), t, dx_, dyn, ds), ZW)
    F1 = Shot(durF1, bgW, midF1, cam=cam_push(1.04, 1.08, 540, 900, durF1), bg_par=1.0, light=WINDY_L, grade=None, bloom=0.4,
              fx=[Gusts(20, 91, strength=gust)])

    # F2: she climbs down the rope into the well, behind its front wall
    durF2 = AU.S["s7"] - AU.DOWN - durF1
    camF = cam_push(1.08, 1.12, 540, LIFT, durF2)
    rx_ = cxw + 28

    def midF2(t):
        u = ease(t / 2.6)
        yn = lerp(720, 1340, u)
        s = 0.44
        q = P(turn=0.1, gx=0.1, gy=-0.6, brow=0.6, furrow=0.3, armR=("ik", -6, -470, "down"), armL=("ik", 8, -360, "down"), wind=0.6, blink=blink_at(t, 92))
        return rope((rx_, 600), (rx_, 1500), sag=0, col="#b8a47e", w=5) + at_neck(G16, q, t, rx_ - 2, yn, s)
    F2 = Shot(durF2, mp("well_windy", lambda: mbg.well("windy")), midF2, fg=mp("wellfront_windy", lambda: mbg.well_front("windy")), cam=camF, bg_par=1.0,
              light=WINDY_L, grade=None, bloom=0.4, fade_out=0.8, fx=[Gusts(20, 93, strength=gust)])
    return [A, B, C, D, E, F1, F2]


# ================================================================ S7 the bottom of the well (115.8-134.4): the little door
ROPE_X = 360
GB = (330, 1400, 0.5)           # the girl at the bottom: x, feet, scale (background coordinates)


def wisp(x, y, k=1.0):
    """a wisp of her cotton caught under the door"""
    return (f'<g opacity="{k:.2f}">' + tuft(x, y, 18, 21) + f'<path d="M {x + 14} {y + 6} q 30 -4 46 6" stroke="#f6f4ec" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def let_go(S, x, y, end, u, side):
    """a hand letting go of the rope above the head (at x, y) and coming down to the pose `end` past the side of the head, not over the face"""
    out = ("ik", side * 330, -150, "auto")
    return arm_between(S, arm_between(S, ("ik", x, y, "down"), out, min(1.0, 2 * u), side), end, max(0.0, 2 * u - 1), side)


def s7():
    x0, top, x1, sill = mbg.WB_DOOR
    # A: she slides down the rope into the beam of light and lands; looks around; sees the door (narration)
    durA = AU.DOOR - AU.BOTTOM
    camA = cam_push(1.16, 1.2, 540, LIFT, durA)
    land = AU.LAND_T - AU.BOTTOM
    gx_, gfeet, gs = GB

    def midA(t):
        o = rope((ROPE_X, -60), (ROPE_X + 6 * math.sin(t * 1.5) * (t > land), 1430), sag=0, col="#b8a47e", w=5)
        yn_land = feet_neck(G16, gfeet, gs)
        if t < land:
            u = ease(t / land)
            yn = lerp(-200, yn_land, u)
            q = P(turn=0.1, gx=0.0, gy=0.6, brow=0.4, armR=("ik", 30 - 6, -470, "down"), armL=("ik", 30 + 8, -360, "down"), wind=0.3, blink=blink_at(t, 101))
            o += at_neck(G16, q, t, ROPE_X - 30 * gs * G16["bs"], yn, gs)
        else:
            dip = math.sin(min(1.0, (t - land) / 0.35) * math.pi) * 12
            look = t - land
            turn = 0.1 + 0.5 * math.sin(min(1.0, look / 1.4) * math.pi) * (-1) + 0.6 * ease((look - 1.6) / 0.5)
            q = P(turn=max(-0.6, min(0.6, turn)), gx=max(-1, min(1, turn * 1.6)), gy=-0.3 + 0.3 * ease((look - 1.6) / 0.5), brow=0.6 + 0.3 * ease((look - 1.6) / 0.5),
                  mouth_o=0.2 * ease((look - 1.8) / 0.4), armR=let_go(G16, 24, -470, "relaxed", ease(look / 0.5), -1),
                  armL=let_go(G16, 38, -360, "relaxed", ease((look - 0.15) / 0.5), 1), wind=0.1,
                  blink=blink_at(t, 102))
            o += at_neck(G16, q, t, gx_, yn_land + dip, gs)
        o += wisp(560, sill - 10)
        return o
    A = Shot(durA, wellb(), midA, cam=camA, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8, fade_in=0.6,
             fx=[Motes(40, 103, (220, 236, 255), (360, 0, 720, 1500), (2, 14), (1.2, 2.6), 110),
                 Glow(lambda t: cam_xy(camA, t, (x0 + x1) / 2, sill - 40), 260, (255, 180, 90), 0.35)])

    # B/C/D: the door close (zoom about (540, 1900) keeps the sill above the subtitles)
    camB = lambda k0, k1, d: cam_push(k0, k1, 540, LIFT, d)
    gyn = feet_neck(G16, gfeet, gs)
    durB = AU.KNOCK_T - AU.DOOR
    LB = L(AU.DOOR, "p2s7b")
    cB = camB(1.27, 1.3, durB)

    def midB(t):
        step = ease(t / 0.9)
        x = lerp(250, 330, step)
        down = ease((t - 1.5) / 0.4)
        q = tp(LB, t, 104, turn=0.45, gx=0.85, gy=lerp(-0.1, 0.7, down), brow=0.8, furrow=-0.3, legs="walk" if t < 0.9 else "stand", phase=t * 6,
               armR="relaxed", armL="relaxed", wind=0.1)
        return at_neck(G16, q, t, x, gyn, gs) + wisp(560, sill - 10)
    B = Shot(durB, wellb(), midB, cam=cB, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8,
             fx=[Glow(lambda t: cam_xy(cB, t, (x0 + x1) / 2, sill - 30), 220, (255, 180, 90), 0.4),
                 Motes(30, 105, (220, 236, 255), (300, 0, 760, 1500), (2, 12), (1.2, 2.6), 100)])

    durC = AU.VOICE - AU.KNOCK_T
    cC = camB(1.3, 1.32, durC)
    kn = [AU.KNOCK_T + 0.6 - AU.KNOCK_T, 1.0, 1.4]

    def midC(t):
        x = 330
        hit = max([max(0.0, 1 - abs(t - k) / 0.12) for k in kn])
        reach = ease((t - 0.2) / 0.35) * (1 - ease((t - 1.7) / 0.3))
        hand = (lerp(x + 60, x0 + 24 - 26 * hit, reach), lerp(gyn + 260, 980, reach))
        q = P(turn=0.45, gx=0.85, gy=0.0, brow=0.7, furrow=0.2, armL=neck_ik(G16, x, gyn, gs, *hand) if reach > 0.05 else "relaxed", armR="chest",
              wind=0.1, blink=blink_at(t, 106))
        return at_neck(G16, q, t, x, gyn, gs) + wisp(560, sill - 10)
    C = Shot(durC, wellb(), midC, cam=cC, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8,
             fx=[Glow(lambda t: cam_xy(cC, t, (x0 + x1) / 2, sill - 30), 220, (255, 180, 90), 0.4)])

    # D: the voice: the light flares, dust falls, the ground shakes; she jumps back (the end card comes on this picture)
    durD = AU.TOTAL - AU.VOICE
    LV = AU.LINES[-1][1] - AU.VOICE
    cD = shake(camB(1.32, 1.37, durD), [LV - 0.1, LV + 0.9], amp=9, dur=0.6)

    def midD(t):
        jump = ease((t - LV - 0.05) / 0.25)
        x = lerp(330, 268, jump)
        hop = 40 * math.sin(min(1.0, max(0.0, (t - LV - 0.05) / 0.3)) * math.pi)
        trem = 3 * math.sin(t * 40) * ease((t - LV) / 0.3)
        ex, ey = head_xy(G16, x, gyn, gs, 0, -150)
        q = P(turn=lerp(0.45, 0.35, jump), gx=0.9, gy=-0.2, brow=0.4 + 0.6 * jump, furrow=-0.8 * jump, mouth_o=0.7 * jump, smile=-0.3,
              armL="chest" if jump > 0.5 else "relaxed", armR="chest",
              tilt=-6 * jump, nod=-6 * jump, wind=0.2, blink=0.0 if jump > 0.3 else blink_at(t, 107))
        o = at_neck(G16, P(**q), t, x + trem, gyn - hop, gs) + wisp(560, sill - 10, 1.0)
        # a huge shadow passes behind the light under the door
        sh = (t - LV - 1.4) / 1.6
        if 0 < sh < 1:
            sx = lerp(x0 + 10, x1 - 10, sh)
            o += f'<rect x="{sx - 50:.1f}" y="{sill - 7}" width="100" height="9" fill="#120804" opacity="{0.9 * math.sin(sh * math.pi):.2f}"/>'
        return o

    def flare(t):
        k = ease((t - LV + 0.3) / 0.3)
        return cam_xy(cD, t, (x0 + x1) / 2, (top + sill) / 2) if k > 0.05 else None

    def door_rays(t):
        k = ease((t - LV + 0.3) / 0.3) * (0.7 + 0.3 * math.sin(t * 17) * math.sin(t * 7))
        X, Y = cam_xy(cD, t, (x0 + x1) / 2, (top + sill) / 2 + 60)
        return (X, Y, k) if k > 0.05 else None
    D = Shot(durD, wellb(), midD, cam=cD, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.9,
             fx=[Glow(lambda t: cam_xy(cD, t, (x0 + x1) / 2, sill - 30), 230, (255, 180, 90), 0.45),
                 rays(door_rays, n=12, length=700, col=(255, 200, 120), a=0.16, spin=0.05, seed=9),
                 Glow(flare, 460, (255, 170, 80), 0.55),
                 Motes(60, 108, (200, 190, 170), (200, 0, 900, 1200), (0, 160), (1.5, 3.4), 160)])
    return [A, B, C, D]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7}
