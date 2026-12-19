"""Part 3 · Chehel Gis — 2D cartoon (Hasan Kachal). Timing matches hasan/p03_audio.py
(scene starts s1 0, s2 6.2, s3 10.8, s4 59.8, s5 92.6, s6 112.0; end card 123.8; total 129.0).
New here: Chehel Gis (cast CHEHEL_GIS: hair "braids40", the forty braids), the tower room (hbg.tower_room, an arched door leaf `arch_door`), the
stair landing by the tower door (cave_home zoomed), combing the div's mane (prop "comb", `comb_pose`), the great plane tree's roots at night
(hbg.tree_roots) with the hole dug among them (`hole_svg`, `earth_pile`, `Clods`), the little old box (`life_box`: lid opening, light pouring
out) and the div's glass of life (`life_glass`: a round glass bottle with a swirling light; `glass_vision` its ghostly picture in the air), the
glow it throws on faces (`GlowK`, `glass_light`), the div looming against a big moon (`moon_sky`), a finger to the lips (`shh_finger`)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, FEET, OUT, SKINS, smooth_path
from stage import at_neck, at_feet, glow_img
import bgs, hbg
from cast import *
import p03_audio as AU
from p01_scenes import P, tp, cam_xy, shake, hk, neck_ik, seat_neck, sweat, soft_dark, Leaves, div_shadow, LIFT
from p02_scenes import (ik_feet, head_top, ramp, pulse, tpm, torches, jar_svg, tinted, JAR_TINT, cave, castle_bg, bats, _club_lying,
                        TORCH_C, MORN_C, CASTLE_L)


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)] (a line said twice: the take nearest after t0)"""
    out = []
    for i in ids:
        ts_ = [t for lid, t in AU.LINES if lid == i]
        t = min(ts_, key=lambda v: (v < t0 - 1.0, abs(v - t0)))
        out.append((i, t - t0))
    return out


# ---------------------------------------------------------------- lights
NIGHT_T = dict(rim=(-5, -3), rim_col=(0.62, 0.76, 1.0), rim_str=0.65, ambient=(0.55, 0.62, 0.86))        # under the tree, moonlit
DAY_T = dict(rim=(6, -2), rim_col=(1.0, 0.92, 0.74), rim_str=0.6, ramp=(0, W, 0.9, 1.06))               # the tower room (window at the right)
DAY_CLOSE = dict(rim=(6, -2), rim_col=(1.0, 0.92, 0.74), rim_str=0.7, ramp=(0, W, 0.88, 1.08))
NIGHT_CASTLE = dict(rim=(-5, -2), rim_col=(0.62, 0.76, 1.0), rim_str=0.6, ambient=(0.52, 0.58, 0.84))
GLASS_COL = (0.7, 0.9, 1.0)


def glass_light(x, y, k=1.0, r=720, amb=(0.6, 0.66, 0.9)):
    """the night lit by the glass of life at the screen point (x, y): faces near it bright and bluish, the rest dim; the moon's rim"""
    return dict(point=(x, y, r, 0.55, 0.55 + 0.75 * k, GLASS_COL), rim=(-5, -3), rim_col=(0.62, 0.76, 1.0), rim_str=0.45, ambient=amb)


class GlowK:
    """a soft round glow at posfn(t) (screen) whose strength kfn(t) 0..1 changes"""
    def __init__(self, posfn, kfn, r=260, col=(190, 230, 255), a=0.6):
        self.img = glow_img(r, col, a); self.posfn = posfn; self.kfn = kfn; self.r = r
        self.alpha = np.asarray(self.img.getchannel("A")).astype(np.float32)

    def __call__(self, im, t):
        k = self.kfn(t)
        p = self.posfn(t)
        if k <= 0.01 or not p:
            return
        g = self.img.copy()
        g.putalpha(Image.fromarray(np.clip(self.alpha * min(1.0, k) * (0.94 + 0.06 * math.sin(t * 9)), 0, 255).astype(np.uint8)))
        x, y = int(p[0] - self.r), int(p[1] - self.r)
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        layer.paste(g, (x, y))
        im.alpha_composite(layer)


# ---------------------------------------------------------------- backgrounds
def tower(pal="day", blur=0):
    return hk(f"tower_{pal}", lambda: hbg.tower_room(pal), blur)


def roots(pal="night", blur=0):
    return hk(f"roots_{pal}", lambda: hbg.tree_roots(pal), blur)


def moon_sky():
    """a night sky with a big low moon behind (540, 690), the plane tree's dark limbs and leaves across the top, its trunk at the right edge:
    the backdrop of the div looming over Hasan (seen from below)"""
    def make():
        r = random.Random(3801)
        s = ("<defs>" + bgs.FILTERS + bgs.lg("ms", [(0, "#050a1c", 1), (0.5, "#13204a", 1), (1, "#2a3a66", 1)]) + "</defs>"
             f'<rect width="{W}" height="{H}" fill="url(#ms)"/>' + bgs.stars(3802, 120, 1500))
        s += ('<circle cx="540" cy="690" r="420" fill="#a8c0ff" opacity="0.14" filter="url(#b40)"/>'
              '<circle cx="540" cy="690" r="250" fill="#e8f0ff" opacity="0.2" filter="url(#b40)"/>'
              '<circle cx="540" cy="690" r="168" fill="#f6f0dc"/>'
              '<circle cx="490" cy="640" r="30" fill="#e2d8c2" opacity="0.6"/><circle cx="600" cy="720" r="22" fill="#e2d8c2" opacity="0.5"/>'
              '<circle cx="560" cy="610" r="14" fill="#e2d8c2" opacity="0.5"/><circle cx="470" cy="740" r="12" fill="#e2d8c2" opacity="0.45"/>')
        s += ('<path d="M 1120 -40 L 900 -40 C 920 300, 930 900, 960 1940 L 1120 1940 Z" fill="#14141a" stroke="#050508" stroke-width="5"/>'
              '<path d="M 930 -40 C 900 120, 760 160, 600 180 C 460 200, 300 160, 120 230 L 130 260 C 300 200, 470 240, 620 220 C 780 200, 920 170, 960 60 Z" fill="#14141a"/>')
        for k in range(40):
            cx = r.uniform(-100, 1200); cy = r.uniform(-140, 240)
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r.uniform(60, 120):.0f}" fill="{r.choice(("#0a120e", "#0e1a12", "#13241a"))}"/>'
        for k in range(16):
            cx = r.uniform(80, 1000); cy = r.uniform(170, 290)
            s += f'<path d="M {cx - 40:.0f} {cy:.0f} C {cx - 20:.0f} {cy - 22:.0f}, {cx + 20:.0f} {cy - 22:.0f}, {cx + 40:.0f} {cy:.0f}" stroke="#3a5a7a" stroke-width="5" fill="none" opacity="0.5"/>'
        return svg_render(s)
    return hk("moon_sky", make)


# ---------------------------------------------------------------- small drawings
def arch_door(x0, top, x1, sill, k, col="#6e4628"):
    """an arched plank door hinged on its left edge (the tower room's door): k 0 shut .. 1 swung open towards the viewer"""
    a = min(1.0, max(0.0, k)) * math.pi * 0.46
    w = (x1 - x0) * math.cos(a); bulge = 30 * math.sin(a)
    rr = (x1 - x0) / 2
    xe = x0 + w
    ya = top + rr
    d = (f"M {x0} {sill} L {x0} {ya} C {x0} {top + rr * 0.1:.1f}, {x0 + w * 0.25:.1f} {top - bulge * 0.4:.1f}, {x0 + w * 0.5:.1f} {top - bulge * 0.5:.1f} "
         f"C {x0 + w * 0.75:.1f} {top - bulge * 0.6:.1f}, {xe:.1f} {top + rr * 0.1 - bulge:.1f}, {xe:.1f} {ya - bulge:.1f} L {xe:.1f} {sill + bulge:.1f} Z")
    planks = "".join(f'<path d="M {x0 + w * f:.1f} {top + rr * (0.62 - 0.5 * math.sin(math.pi * f)) - bulge * f:.1f} L {x0 + w * f:.1f} {sill + bulge * f:.1f}" '
                     f'stroke="#3a2214" stroke-width="3"/>' for f in (0.2, 0.4, 0.6, 0.8))
    bands = "".join(f'<path d="M {x0} {y} L {xe:.1f} {y - bulge * (1 - (y - top) / (sill - top)) + bulge * (y - top) / (sill - top):.1f}" stroke="#2a2a2e" stroke-width="14"/>'
                    for y in (top + rr + 40, sill - 120))
    ring = f'<circle cx="{x0 + w * 0.8:.1f}" cy="{(top + sill) / 2 + 40:.0f}" r="12" fill="none" stroke="#1e1e22" stroke-width="5"/>' if w > 40 else ""
    return f'<path d="{d}" fill="{col}" stroke="#1e1208" stroke-width="4"/>' + planks + bands + ring


def life_glass(x, y, s, t, k=1.0, tilt=0.0, alpha=1.0, seed=0):
    """the div's glass of life: a round glass bottle with a long neck and a stopper sealed with red wax, its base at (x, y), ~200*s tall, a
    swirling blue-white light inside (k 0..1), little sparkles; alpha < 1 for a ghostly picture of it"""
    o = (f'<defs><filter id="lgb{seed}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{20 * s + 4:.1f}"/></filter></defs>'
         f'<g transform="translate({x:.1f},{y:.1f}) rotate({tilt:.1f}) scale({s:.3f})" opacity="{alpha:.2f}">')
    if k > 0:
        o += f'<circle cx="0" cy="-60" r="{120 + 10 * math.sin(t * 3):.1f}" fill="#bfe8ff" opacity="{0.45 * k:.2f}" filter="url(#lgb{seed})"/>'
    d = "M -15 -170 L -15 -104 C -58 -92, -72 -48, -64 -20 C -56 4, -30 12, 0 12 C 30 12, 56 4, 64 -20 C 72 -48, 58 -92, 15 -104 L 15 -170 Z"
    o += f'<path d="{d}" fill="#cfeaff" fill-opacity="0.35" stroke="{OUT}" stroke-width="3.2"/>'
    o += f'<clipPath id="lgc{seed}"><path d="{d}"/></clipPath><g clip-path="url(#lgc{seed})">'
    o += f'<ellipse cx="0" cy="-42" rx="62" ry="54" fill="#e8f8ff" opacity="{0.35 + 0.5 * k:.2f}"/>'
    for j in range(4):                                                        # the swirling light: wisps turning round the middle
        a = t * (2.0 + 0.3 * j) + j * 1.57
        r1, r2 = 34 + 6 * math.sin(t * 3 + j), 14
        x1_, y1_ = r1 * math.cos(a), -42 + r1 * 0.8 * math.sin(a)
        x2_, y2_ = -r1 * math.cos(a + 0.6), -42 - r1 * 0.8 * math.sin(a + 0.6)
        cx_, cy_ = r2 * math.cos(a + 2.4), -42 + r2 * math.sin(a + 2.4)
        col = ("#ffffff", "#9adcff", "#fff0b0", "#c0f0ff")[j]
        o += (f'<path d="M {x1_:.1f} {y1_:.1f} Q {cx_:.1f} {cy_:.1f} {x2_:.1f} {y2_:.1f}" stroke="{col}" stroke-width="{7 - j:.0f}" fill="none" '
              f'stroke-linecap="round" opacity="{(0.5 + 0.45 * k) * (0.8 + 0.2 * math.sin(t * 5 + j)):.2f}"/>')
    o += f'<circle cx="0" cy="-42" r="{10 + 3 * math.sin(t * 6):.1f}" fill="#ffffff" opacity="{0.4 + 0.6 * k:.2f}"/></g>'
    o += ('<ellipse cx="-34" cy="-56" rx="9" ry="22" fill="#ffffff" opacity="0.7" transform="rotate(20,-34,-56)"/>'
          '<path d="M -9 -160 L -9 -112" stroke="#ffffff" stroke-width="4" opacity="0.6" stroke-linecap="round"/>'
          f'<path d="M -20 -184 L 20 -184 L 17 -166 L -17 -166 Z" fill="#a8743a" stroke="{OUT}" stroke-width="2.6"/>'
          f'<path d="M -24 -168 C -24 -160, -16 -156, -12 -160 C -8 -150, 4 -152, 6 -160 C 12 -154, 22 -158, 24 -168 Z" fill="#b8202a" stroke="{OUT}" stroke-width="2.2"/>'
          f'<path d="M -16 -190 C -10 -196, 10 -196, 16 -190 L 20 -184 L -20 -184 Z" fill="#c8303a" stroke="{OUT}" stroke-width="2.2"/>')
    if k > 0.2:                                                               # sparkles around it
        r = random.Random(seed + 5)
        for j in range(6):
            ph = (t * 0.8 + j / 6) % 1.0
            sx_ = r.uniform(-90, 90); sy_ = r.uniform(-200, 20) - 40 * ph
            rr = (6 + 6 * math.sin(math.pi * ph)) * k
            o += (f'<path d="M {sx_:.1f} {sy_ - rr:.1f} L {sx_ + rr * 0.25:.1f} {sy_:.1f} L {sx_:.1f} {sy_ + rr:.1f} L {sx_ - rr * 0.25:.1f} {sy_:.1f} Z '
                  f'M {sx_ - rr:.1f} {sy_:.1f} L {sx_:.1f} {sy_ - rr * 0.25:.1f} L {sx_ + rr:.1f} {sy_:.1f} L {sx_:.1f} {sy_ + rr * 0.25:.1f} Z" fill="#ffffff" '
                  f'opacity="{math.sin(math.pi * ph):.2f}"/>')
    return o + "</g>"


def fingers_on(x, y, s, side=1, skin="light", n=4, ang=0.0):
    """small fingers wrapped round the edge of something held (drawn over it): the knuckles at (x, y), pointing in by `side`"""
    sk, sh, hi = SKINS[skin]
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
    for j in range(n):
        yy = -24 + j * 17
        o += (f'<path d="M 0 {yy} L {side * 26} {yy + 2}" stroke="{OUT}" stroke-width="17" stroke-linecap="round"/>'
              f'<path d="M 0 {yy} L {side * 26} {yy + 2}" stroke="{sk}" stroke-width="12" stroke-linecap="round"/>')
    return o + "</g>"


def life_box(x, y, s, lid=0.0, t=0.0, k=0.0, dirt=1.0, glass=1.0):
    """the little old box from under the roots: dark wood, iron bands and a ring, its front bottom edge centred at (x, y), ~170*s wide;
    lid 0 shut .. 1 open (tipped back); k 0..1 the light pouring out of it; glass: draw the top of the bottle inside when it is open"""
    o = (f'<defs><filter id="lgb9" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter></defs>'
         f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">')
    o += '<ellipse cx="10" cy="4" rx="110" ry="16" fill="#000" opacity="0.4"/>'
    a = min(1.0, max(0.0, lid)) * math.radians(105)
    if lid > 0.02:                                                            # the open box: its dark inside, the light, the glass's top
        o += f'<path d="M -75 -80 L -55 -100 L 95 -100 L 75 -80 Z" fill="#140a06" stroke="{OUT}" stroke-width="3"/>'
        if k > 0:
            o += (f'<path d="M -60 -92 L 85 -92 L 170 -420 L -150 -420 Z" fill="#d8f2ff" opacity="{0.28 * k:.2f}" filter="url(#lgb9)"/>'
                  f'<ellipse cx="10" cy="-92" rx="80" ry="16" fill="#ffffff" opacity="{0.7 * k:.2f}"/>')
            if glass > 0:
                o += life_glass(10, -10, 0.5, t, k, seed=11)
    o += (f'<path d="M 75 -80 L 95 -100 L 95 -20 L 75 0 Z" fill="#3a2416" stroke="{OUT}" stroke-width="3"/>'
          f'<path d="M -75 -80 L 75 -80 L 75 0 L -75 0 Z" fill="#5a3a22" stroke="{OUT}" stroke-width="3.4"/>'
          + "".join(f'<path d="M -75 {yy} L 75 {yy}" stroke="#3a2414" stroke-width="2.4" opacity="0.7"/>' for yy in (-56, -30))
          + "".join(f'<path d="M {bx} -80 L {bx} 0" stroke="#2a2a30" stroke-width="12"/><path d="M {bx - 4} -78 L {bx - 4} -2" stroke="#6a6a78" stroke-width="2" opacity="0.6"/>'
                    for bx in (-48, 48))
          + "".join(f'<circle cx="{bx}" cy="{yy}" r="3" fill="#8a8a96"/>' for bx in (-48, 48) for yy in (-66, -40, -14)))
    if lid > 0.02:
        ox, oy = -20 * math.cos(a), 20 * math.cos(a) - 84 * math.sin(a)
        lidp = f"M -55 -100 L 95 -100 L {95 + ox:.1f} {-100 + oy:.1f} L {-55 + ox:.1f} {-100 + oy:.1f} Z"
        o += f'<path d="{lidp}" fill="#6a4426" stroke="{OUT}" stroke-width="3.2"/>'
        o += "".join(f'<path d="M {bx + 20:.1f} -100 L {bx + 20 + ox:.1f} {-100 + oy:.1f}" stroke="#2a2a30" stroke-width="10"/>' for bx in (-48, 48))
    else:
        o += (f'<path d="M -75 -80 L -55 -100 L 95 -100 L 75 -80 Z" fill="#6a4426" stroke="{OUT}" stroke-width="3.2"/>'
              + "".join(f'<path d="M {bx} -80 L {bx + 20} -100" stroke="#2a2a30" stroke-width="10"/>' for bx in (-48, 48))
              + f'<circle cx="0" cy="-74" r="11" fill="none" stroke="#2a2a30" stroke-width="5"/><rect x="-8" y="-84" width="16" height="12" fill="#3a3a44" stroke="{OUT}" stroke-width="2"/>'
              f'<path d="M -70 -82 L 70 -82" stroke="#ffffff" stroke-width="2" opacity="0.15"/>')
        if k > 0:                                                             # light leaking from the crack under the lid
            o += f'<path d="M -72 -81 L 74 -81" stroke="#e8f8ff" stroke-width="4" opacity="{k:.2f}"/>'
    if dirt > 0:
        r = random.Random(17)
        for j in range(14):
            dx = r.uniform(-74, 74); dy = r.uniform(-30, -2)
            o += f'<ellipse cx="{dx:.0f}" cy="{dy:.0f}" rx="{r.uniform(5, 14):.0f}" ry="{r.uniform(3, 7):.0f}" fill="#3a2a1a" opacity="{0.8 * dirt:.2f}"/>'
    return o + "</g>"


def hole_svg(x, y, k, seed=0):
    """the hole dug among the roots: k 0..1 how deep (it widens and darkens), a rim of fresh soil"""
    if k <= 0.02:
        return ""
    rx, ry = 40 + 62 * k, 10 + 16 * k
    o = (f'<ellipse cx="{x}" cy="{y + 4}" rx="{rx + 20:.1f}" ry="{ry + 8:.1f}" fill="#4a3624"/>'
         f'<ellipse cx="{x}" cy="{y}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#120c08"/>'
         f'<path d="M {x - rx:.1f} {y} A {rx:.1f} {ry:.1f} 0 0 0 {x + rx:.1f} {y}" stroke="#2a1e14" stroke-width="6" fill="none"/>')
    r = random.Random(seed)
    for j in range(int(10 * k) + 2):
        a = r.uniform(math.pi, 2 * math.pi)
        o += f'<ellipse cx="{x + (rx + 12) * math.cos(a):.0f}" cy="{y + (ry + 6) * math.sin(a) + 4:.0f}" rx="{r.uniform(5, 10):.0f}" ry="{r.uniform(3, 6):.0f}" fill="#5a4430"/>'
    return o


def earth_pile(x, y, k):
    """the heap of dug earth growing beside the hole (k 0..1)"""
    if k <= 0.02:
        return ""
    w, h = 40 + 70 * k ** 0.6, 10 + 44 * k ** 0.7
    return (f'<path d="M {x - w:.1f} {y} C {x - w * 0.6:.1f} {y - h:.1f}, {x + w * 0.4:.1f} {y - h * 1.1:.1f}, {x + w:.1f} {y} Z" fill="#4a3624" stroke="#140c08" stroke-width="3"/>'
            f'<path d="M {x - w * 0.5:.1f} {y - h * 0.55:.1f} C {x - w * 0.2:.1f} {y - h * 0.85:.1f}, {x + w * 0.2:.1f} {y - h * 0.9:.1f}, {x + w * 0.45:.1f} {y - h * 0.6:.1f}" '
            f'stroke="#6a5a72" stroke-width="3" fill="none" opacity="0.6"/>')


def clods(t, t0, x, y, seed=0, n=9, toward=-1):
    """a shovelful of earth flung from (x, y) towards the pile (toward -1 left / 1 right), falling"""
    u = t - t0
    if u < 0 or u > 0.6:
        return ""
    r = random.Random(seed)
    o = ""
    for j in range(n):
        vx = r.uniform(120, 260) * toward; vy = r.uniform(-420, -260); sz = r.uniform(4, 9)
        xx = x + vx * u + r.uniform(-8, 8); yy = y + vy * u + 0.5 * 1800 * u * u
        o += f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{sz:.1f}" ry="{sz * 0.7:.1f}" fill="#5a4430" stroke="#140c08" stroke-width="1.5"/>'
    return o


def shovel_between(top, end, w=1.0, dig_end=None):
    """a shovel drawn from the upper hand's end `top` through the lower hand to the blade at `end`"""
    dx, dy = end[0] - top[0], end[1] - top[1]
    ln = math.hypot(dx, dy) or 1
    ux, uy = dx / ln, dy / ln; nx, ny = -uy, ux
    blade = [(end[0] + nx * 17 * w, end[1] + ny * 17 * w), (end[0] - nx * 17 * w, end[1] - ny * 17 * w),
             (end[0] - nx * 14 * w + ux * 46 * w, end[1] - ny * 14 * w + uy * 46 * w), (end[0] + ux * 58 * w, end[1] + uy * 58 * w),
             (end[0] + nx * 14 * w + ux * 46 * w, end[1] + ny * 14 * w + uy * 46 * w)]
    return (f'<path d="M {top[0]:.1f} {top[1]:.1f} L {end[0]:.1f} {end[1]:.1f}" stroke="{OUT}" stroke-width="{9 * w:.1f}" stroke-linecap="round"/>'
            f'<path d="M {top[0]:.1f} {top[1]:.1f} L {end[0]:.1f} {end[1]:.1f}" stroke="#6a4424" stroke-width="{5.5 * w:.1f}" stroke-linecap="round"/>'
            f'<path d="M {top[0] - nx * 14 * w:.1f} {top[1] - ny * 14 * w:.1f} L {top[0] + nx * 14 * w:.1f} {top[1] + ny * 14 * w:.1f}" stroke="#6a4424" stroke-width="{7 * w:.1f}" stroke-linecap="round"/>'
            f'<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in blade) + f' Z" fill="#8e949e" stroke="{OUT}" stroke-width="{2.2 * w:.1f}"/>')


def glass_vision(x, y, t, t0, s=0.9):
    """the ghostly picture of the glass of life appearing in the air (when Chehel Gis speaks of it): a soft ring of light, the bottle inside"""
    k = ramp(t, t0, t0 + 0.6)
    if k <= 0:
        return ""
    bob = 8 * math.sin(t * 2.2)
    return (f'<circle cx="{x:.0f}" cy="{y - 90 * s + bob:.0f}" r="{150 * s:.0f}" fill="#e8f6ff" opacity="{0.16 * k:.2f}" filter="url(#lgb7)"/>'
            f'<circle cx="{x:.0f}" cy="{y - 90 * s + bob:.0f}" r="{130 * s:.0f}" fill="none" stroke="#e8f6ff" stroke-width="4" opacity="{0.35 * k:.2f}" stroke-dasharray="10 8"/>'
            + life_glass(x, y + bob, s, t, k=0.9 * k, alpha=0.85 * k, seed=7))


def shh_finger(x0, y0, x1, y1, w=20, skin="div"):
    """an index finger raised from a fist at (x0, y0) to the lips at (x1, y1), for a "Shh!" (w: the finger's width)"""
    sk, sh, hi = SKINS[skin]
    return (f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="{OUT}" stroke-width="{w + 7:.1f}" stroke-linecap="round"/>'
            f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="{sk}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
            f'<path d="M {x1 - w * 0.3:.1f} {y1 + w * 0.3:.1f} C {x1 - w * 0.15:.1f} {y1 + w * 0.1:.1f}, {x1 + w * 0.15:.1f} {y1 + w * 0.1:.1f}, {x1 + w * 0.3:.1f} {y1 + w * 0.3:.1f}" '
            f'stroke="{hi}" stroke-width="3" fill="none"/>')


# ---------------------------------------------------------------- the people
# the tower room: perspective — scale grows with the feet's y (s 0.5 at feet 1440)
def tr_scale(y):
    return 0.5 * (y - 880) / 560


CG_W = (640, 1440)                   # Chehel Gis by the window (feet)
LIFT_K = 1.1                         # the tower wide is lifted by a zoom about (540, 1900)


def cg_pose(lines, t, seed, **kw):
    q = dict(turn=-0.3, gx=-0.6, gy=0.1, brow=0.2, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.2)
    q.update(kw)
    return tp(lines, t, seed, **q)


def hasan_pose(lines, t, seed, **kw):
    q = dict(turn=0.3, gx=0.6, gy=0.0, brow=0.3, furrow=-0.1, armL="relaxed", armR="relaxed", wind=0.2)
    q.update(kw)
    return tp(lines, t, seed, **q)


# ================================================================ S1 hook (0-6.2): the glass of life at night; the div's eyes behind Hasan
GH = (470, 1000, 1.12)               # Hasan close holding up the glass (neck x, y, scale)
GL = (690, 880)                      # the glass's base in his hands (screen), beside his face


def hasan_glass(t, lines=(), seed=0, x=None, yn=None, s=None, glass_k=1.0, lift=1.0, tremble=0.0, mo=None, mw=None, src=None, **kw):
    """Hasan close, the glass of life held up in both hands in front of his face (its base at GL), lit by it"""
    x = x if x is not None else GH[0]; yn = yn if yn is not None else GH[1]; s = s or GH[2]
    jit = tremble * (3 * math.sin(t * 43) + 2 * math.sin(t * 61))
    sx_, sy_ = src or (x + 150, yn + 330)
    gx_, gy_ = lerp(sx_, GL[0] + x - GH[0], lift) + jit, lerp(sy_, GL[1], lift) + jit        # it goes with him when he moves
    q = dict(turn=0.1, gx=0.4, gy=-0.6, brow=0.6, furrow=-0.3, smile=0.7,
             armL=neck_ik(HASAN, x, yn, s, gx_ - 10, gy_ + 30, down="auto"), openL=True, armR="chest", wind=0.15)
    q.update(kw)
    o = at_neck(HASAN, tpm(lines, t, seed, mo, mw, **q), t, x + jit * 0.3, yn, s)
    o += life_glass(gx_, gy_, 1.0, t, glass_k, seed=1)
    return o


def s1():
    dur = AU.S["s2"]
    e0, fr, gl, bl = AU.EYES_H, AU.FREEZE_H, AU.GULP_H, AU.BLACK_H
    LA = L(0.0, "p3s1a")
    bg = roots("night", blur=8)
    cam = shake(cam_push(1.0, 1.05, 540, 820, dur), (bl,), amp=16)

    def mid(t):
        rise = ramp(t, e0 - 0.6, e0 + 0.6)
        o = div_shadow(t, 860, 2060, 1.0, rise=1.0, eyes=rise, lean=0.4 * ramp(t, 2.0, 4.5))
        freeze = ramp(t, fr, fr + 0.3)
        side = ramp(t, fr + 0.5, fr + 1.0)
        o += hasan_glass(t, (), 11, smile=0.8 - 0.5 * freeze, brow=0.6 + 0.5 * freeze, gx=0.4 + 0.6 * side, gy=-0.6 + 0.3 * side, furrow=-0.3 - 0.3 * freeze,
                         tremble=freeze * 0.6, shine=max(0.0, 1 - abs(t - 0.5) / 0.4) * 0.6)
        if freeze > 0.5:
            o += sweat(GH[0], GH[1], GH[2], t, n=2)
        return o

    def black(im, t):
        if t >= bl:
            im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 255)))
    return [Shot(dur, bg, mid, cam=cam, light=glass_light(GL[0], GL[1] - 80, 1.0), grade="night", bloom=0.7, fade_in=0.4,
                 fx=[GlowK(lambda t: cam_xy(cam, t, GL[0], GL[1] - 90), lambda t: 1.0, r=300, a=0.5), black])]


# ================================================================ S2 title (6.2-10.8): the castle at dusk, the lit tower window
def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    tx, ty = hbg.CASTLE_TOWER_WIN[0] + 0, hbg.CASTLE_TOWER_WIN[1]

    def mid(t):
        return bats(t, tx, ty - 60, n=4, s=0.9, seed=3)
    return [Shot(dur, castle_bg("dusk"), mid, cam=cam_push(1.0, 1.12, tx, ty + 300, dur), light=CASTLE_L, grade="night", bloom=0.8, fade_in=0.3,
                 fade_out=0.4)]


# ================================================================ S3 the tower (10.8-59.8)
def s3():
    shots = []
    # A: the stair landing by the tower door (the cave by day, close): Hasan climbs the last steps, looks back down, pushes the door (narration)
    d = AU.ROOM - AU.CLIMB
    dx0, dy0, dx1, dy1 = hbg.TOWER_DOOR
    zx, zy, zk = 760, 760, 1.4
    bgA = hk("cave_morning_stair", lambda: hbg.cave_home("morning", zoom=(zx, zy, zk)))
    Z = lambda X, Y: ((X - zx) * zk + W / 2, (Y - zy) * zk + H / 2)
    (sx0, sy0), (sx1, sy1) = hbg.STAIR
    sA = 0.11 * zk

    def stair_at(v):
        """a point on the stair: v 0 the landing .. 1 the foot"""
        return Z(sx1 + (sx0 - sx1) * v, sy1 + (sy0 - sy1) * v)

    def midA(t):
        climb = ramp(t, 0.0, 3.6)
        v = lerp(0.52, 0.0, climb)
        fx, fy = stair_at(v)
        step_in = ramp(t, 3.7, 4.4)
        lx, ly = Z(dx1 + 30, dy1)
        fx = lerp(fx, lx, step_in); fy = lerp(fy, ly, step_in)
        look = pulse(t, 4.4, 5.2, 0.15)
        push = ramp(t, 5.2, 5.7)
        q = P(legs="walk" if (t < 3.6 or 3.7 < t < 4.4) else "stand", phase=t * 6.0, turn=-0.4 + 0.9 * look, gx=-0.7 + 1.5 * look, gy=-0.8 + 0.8 * look,
              brow=0.4, furrow=-0.1, smile=0.3, armL="relaxed", armR=(lerp(10, 70, push), lerp(18, 80, push)), openR=push > 0.5, wind=0.1,
              blink=blink_at(t, 21))
        o = ""
        # the door opening a crack inwards (away from us) at the end: light from the room behind it
        if push > 0:
            X0, Y0 = Z(dx0, dy0); X1, Y1 = Z(dx1, dy1)
            gap = 40 * push
            o += f'<rect x="{X0 + 4:.0f}" y="{Y0 + 60:.0f}" width="{gap:.0f}" height="{Y1 - Y0 - 64:.0f}" fill="#fff0c8" opacity="0.9"/>'
        o += at_feet(HASAN, q, t, fx, fy, sA)
        return o
    shots.append(Shot(d, bgA, midA, cam=cam_push(1.0, 1.12, 300, 700, d), bg_par=1.0, light=MORN_C, grade="warm", bloom=0.6, fade_in=0.3,
                      fx=[Motes(40, 31, (255, 240, 200), (0, 300, W, 1300), (-6, 14), amax=80)]))

    # B: the tower room wide: Chehel Gis by the window, combing a braid, crying softly; the door creaks open, Hasan peeks in; she turns with the comb
    #    raised: "Who's there? Stay back!" — he steps in, palms up: "Don't be afraid! I'm Hasan… Hasan Kachal."
    d = AU.CG_CLOSE - AU.ROOM
    LBc = L(AU.ROOM, "p3s3b"); LBh = L(AU.ROOM, "p3s3c")
    tdo, tpk, ttu, tst = AU.DOOR_OPEN - AU.ROOM, AU.PEEK - AU.ROOM, AU.TURN_CG - AU.ROOM, AU.STEP_IN - AU.ROOM
    camB = cam_push(LIFT_K, LIFT_K + 0.04, 540, LIFT, d)
    d0, dt_, d1, db = hbg.TR_DOOR
    door_clip = (f'<clipPath id="dcl"><path d="M {d0} {db} L {d0} {dt_ + (d1 - d0) / 2} A {(d1 - d0) / 2} {(d1 - d0) / 2} 0 0 1 {d1} {dt_ + (d1 - d0) / 2} '
                 f'L {d1} {db} Z"/></clipPath>')

    def midB(t):
        turn = ramp(t, ttu, ttu + 0.35)
        raise_ = ramp(t, ttu + 0.1, ttu + 0.5) * (1 - ramp(t, tst + 1.4, tst + 2.2))
        comb_t = (1 - turn)                                                  # combing her braid before she turns
        cx_, cy_ = CG_W
        sC = tr_scale(cy_)
        stroke_ = 0.5 + 0.5 * math.sin(t * 3.4)
        if comb_t > 0.5:
            armR = "relaxed"; propR = None
        elif raise_ > 0.02:
            armR = ik_feet(CHEHEL_GIS, cx_, cy_, sC, cx_ - lerp(60, 150, raise_), lerp(cy_ - 520, cy_ - 720, raise_), down="auto"); propR = ("comb", lerp(90, 160, raise_))
        else:
            armR = "chest"; propR = ("comb", 70)
        q = cg_pose(LBc, t, 22, turn=lerp(0.45, -0.4, turn), gx=lerp(0.9, -1.0, turn), gy=lerp(0.4, 0.0, turn), sad=0.6 * comb_t + 0.2,
                    brow=0.3 + 0.8 * turn * (1 - ramp(t, tst + 1.4, tst + 2.4)), furrow=-0.3 * turn, armR=armR, propR=propR,
                    armL=("chest" if turn > 0.5 else ik_feet(CHEHEL_GIS, cx_, cy_, sC, cx_ + 46, lerp(cy_ - 470, cy_ - 370, stroke_), down="auto")),
                    propL=("comb", 70) if comb_t > 0.5 else None)
        if comb_t > 0.5:
            q["blink"] = max(q["blink"], 0.35)
            q["nod"] = q.get("nod", 0) + 6 + 3 * math.sin(t * 5)
        o = at_feet(CHEHEL_GIS, q, t, cx_, cy_, sC)
        # the door and Hasan: in the doorway (clipped by it) as he peeks in, then stepping into the room
        k = ramp(t, tdo, tdo + 0.9)
        step = ramp(t, tst, tst + 1.0)
        peek = ramp(t, tpk, tpk + 0.5)
        fy = lerp(db, 1460, step); fx = lerp(lerp(330, 236, peek), 250, step)
        sH = tr_scale(fy)
        hq = hasan_pose(LBh, t, 23, legs="walk" if tst < t < tst + 1.0 else "stand", phase=t * 5, turn=0.35, gx=0.8, gy=0.1, tilt=lerp(14, 0, step) * peek,
                        brow=0.6, smile=0.4 + 0.3 * ramp(t, tst + 1.0, tst + 1.6),
                        armL=("ik", 300, 200, "auto") if t > tst + 0.6 else "relaxed", armR=("ik", -300, 200, "auto") if t > tst + 0.6 else "relaxed",
                        openL=t > tst + 0.6, openR=t > tst + 0.6)
        hb = at_feet(HASAN, hq, t, fx, fy, sH)
        if step < 0.35:
            o += door_clip + f'<g clip-path="url(#dcl)">{hb}</g>'
            o += arch_door(d0, dt_, d1, db, 0.92 * k)
        else:
            o += arch_door(d0, dt_, d1, db, 0.92 * k) + hb
        return o
    shots.append(Shot(d, tower("day"), midB, cam=camB, bg_par=1.0, light=DAY_T, grade="warm", bloom=0.6,
                      fx=[Motes(50, 32, (255, 246, 220), (300, 400, 1000, 1500), (-10, 12), amax=90)]))

    # C: her close-up: she lowers the comb: "I'm Chehel Gis… the king's daughter." "The div stole me from my father's garden… a year ago."
    d = AU.H_CLOSE - AU.CG_CLOSE
    LC = L(AU.CG_CLOSE, "p3s3d", "p3s3e")
    xC, ynC, sC = 540, 1050, 1.15
    t_sad = [t for lid, t in AU.LINES if lid == "p3s3e"][0] - AU.CG_CLOSE

    def midC(t):
        lower = ramp(t, 0.0, 0.8)
        proud = pulse(t, 0.6, t_sad - 0.2, 0.3)
        sad = ramp(t, t_sad - 0.2, t_sad + 0.6)
        q = cg_pose(LC, t, 24, turn=-0.15, gx=-0.4 + 0.3 * sad, gy=0.1 + 0.5 * sad, brow=0.3 + 0.3 * sad, furrow=-0.2, sad=0.7 * sad, smile=0.2 * proud,
                    nod=-6 * proud + 6 * sad, armR=neck_ik(CHEHEL_GIS, xC, ynC, sC, lerp(xC - 160, xC - 70, lower), lerp(ynC - 120, ynC + 250, lower), down="auto"),
                    propR=("comb", lerp(150, 80, lower)), armL=("chest" if proud > 0.5 else ("ik", 60, 430)))
        return at_neck(CHEHEL_GIS, q, t, xC, ynC, sC)
    shots.append(Shot(d, tower("day", blur=8), midC, cam=cam_push(1.0, 1.04, 540, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.5))

    # D: Hasan close: "Chehel Gis… Forty Braids? Did you count them?" — he counts on his fingers, his eyes going up to her braids
    d = AU.TWO - AU.H_CLOSE
    LD = L(AU.H_CLOSE, "p3s3f")
    xD, ynD, sD = 520, 1040, 1.15

    def midD(t):
        count = pulse(t, 1.8, 3.5, 0.2)
        tap = abs(math.sin((t - 1.8) * 9.0)) * count
        q = hasan_pose(LD, t, 25, turn=0.2, gx=0.8 - 0.6 * count, gy=-0.6 - 0.8 * count, brow=0.7, furrow=-0.3, smile=0.4,
                       armR=neck_ik(HASAN, xD, ynD, sD, xD - 150, ynD + 70, down="auto") if count > 0.05 else "relaxed", openR=count > 0.05,
                       armL=neck_ik(HASAN, xD, ynD, sD, xD - 40 + 16 * tap, ynD + 130 - 40 * tap, down="auto") if count > 0.05 else "relaxed")
        return at_neck(HASAN, q, t, xD, ynD, sD)
    shots.append(Shot(d, tower("day", blur=8), midD, cam=cam_push(1.0, 1.04, 540, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.5))

    # E: the two-shot by the window: "Every morning." (a little smile) — "Don't cry any more. I'll beat that div!" (fist up, chest out) — she
    #    shakes her head: "No sword can hurt him. Many heroes tried… and ran away!" (his fist comes down)
    d = AU.BOTTLE_TALK - AU.TWO
    LEc = L(AU.TWO, "p3s3g", "p3s3i"); LEh = L(AU.TWO, "p3s3h")
    tfi = AU.FIST - AU.TWO
    t_no = [t for lid, t in AU.LINES if lid == "p3s3i"][0] - AU.TWO
    HE = (330, 1470); CE = (720, 1450)
    camE = cam_push(LIFT_K + 0.04, LIFT_K + 0.08, 540, LIFT, d)

    def midE(t):
        smile = pulse(t, 0.2, 1.8, 0.3)
        shake_ = pulse(t, t_no - 0.1, t_no + 1.2, 0.2) * math.sin(t * 9) * 10
        flick = pulse(t, t_no + 2.6, t_no + 3.6, 0.15)
        q = cg_pose(LEc, t, 26, turn=-0.35, gx=-0.8, gy=0.2, sad=0.3 * (1 - smile), smile=0.5 * smile, tilt=shake_ * 0.6,
                    armL=("ik", 380, 40, "down") if flick > 0.5 else "relaxed", openL=flick > 0.5, armR=("chest" if smile > 0.4 else "relaxed"),
                    propR=("comb", 70) if smile > 0.4 else ("comb", 0))
        o = at_feet(CHEHEL_GIS, q, t, CE[0], CE[1], tr_scale(CE[1]))
        fist = pulse(t, tfi, t_no + 0.4, 0.25)
        thump = pulse(t, tfi - 0.9, tfi - 0.1, 0.15)
        fall = ramp(t, t_no + 2.4, t_no + 3.0)
        hq = hasan_pose(LEh, t, 27, turn=0.35, gx=0.8, gy=-0.2 + 0.5 * fall, brow=0.5 + 0.4 * fall, furrow=-0.3 + 0.6 * (1 - fall) * fist, smile=0.5 * (1 - fall),
                        sad=0.3 * fall, nod=-6 * fist, armL=("fist_up" if fist > 0.5 else ("chest" if thump > 0.5 else "relaxed")),
                        armR=("hip" if fist > 0.5 else "relaxed"))
        o += at_feet(HASAN, hq, t, HE[0], HE[1], tr_scale(HE[1]))
        return o
    shots.append(Shot(d, tower("day"), midE, cam=camE, bg_par=1.0, light=DAY_T, grade="warm", bloom=0.6,
                      fx=[Motes(50, 33, (255, 246, 220), (300, 400, 1000, 1500), (-10, 12), amax=90)]))

    # F: her close-up: "His life isn't in his body…" (a hand on her heart) "…It's in a glass bottle!" — a ghostly glass of life appears in the air
    d = AU.WHERE - AU.BOTTLE_TALK
    LF = L(AU.BOTTLE_TALK, "p3s3j")
    xF, ynF, sF = 600, 1060, 1.1
    tv = AU.VISION - AU.BOTTLE_TALK

    def midF(t):
        heart = pulse(t, 0.2, tv - 0.2, 0.25)
        show = ramp(t, tv - 0.2, tv + 0.3)
        q = cg_pose(LF, t, 28, turn=-0.25, gx=-0.4 - 0.5 * show, gy=0.0 - 0.8 * show, brow=0.5 + 0.3 * show, furrow=-0.2,
                    armL="chest" if heart > 0.5 else "relaxed",
                    armR=neck_ik(CHEHEL_GIS, xF, ynF, sF, xF - 250, ynF - 20, down=True) if show > 0.3 else "relaxed", openR=show > 0.3)
        o = at_neck(CHEHEL_GIS, q, t, xF, ynF, sF)
        o += glass_vision(290, 800, t, tv, s=1.25)
        return o
    shots.append(Shot(d, tower("day", blur=8), midF, cam=cam_push(1.0, 1.04, 560, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.6))

    # G: Hasan close: "A glass bottle? Where?" — palms up
    d = AU.NOBODY - AU.WHERE
    LG = L(AU.WHERE, "p3s3k")
    xG, ynG, sG = 520, 1040, 1.15

    def midG(t):
        up = ramp(t, 0.6, 1.0)
        q = hasan_pose(LG, t, 29, turn=0.2, gx=0.7, gy=0.0, brow=0.8, furrow=-0.4, smile=0.1,
                       armL=("ik", lerp(60, 300, up), lerp(430, 230, up), "auto"), armR=("ik", lerp(-60, -300, up), lerp(430, 230, up), "auto"),
                       openL=up > 0.5, openR=up > 0.5)
        return at_neck(HASAN, q, t, xG, ynG, sG)
    shots.append(Shot(d, tower("day", blur=8), midG, cam=cam_push(1.0, 1.04, 540, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.5))

    # H: her close-up: "Nobody knows… only the div." — eyes down, a slow shake of the head
    d = AU.IDEA - AU.NOBODY
    LH = L(AU.NOBODY, "p3s3l")
    xH, ynH, sH = 560, 1050, 1.15

    def midH(t):
        q = cg_pose(LH, t, 30, turn=-0.15, gx=-0.3, gy=0.7, sad=0.7, brow=0.4, furrow=-0.3, tilt=5 * math.sin(t * 4) * pulse(t, 0.2, 1.4, 0.2),
                    armR="relaxed", armL="relaxed")
        return at_neck(CHEHEL_GIS, q, t, xH, ynH, sH)
    shots.append(Shot(d, tower("day", blur=8), midH, cam=cam_push(1.0, 1.04, 560, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.5))

    # I: Hasan close: chin in hand, thinking; the gleam of an idea on his head: "Then he'll tell you… if you ask him sweetly!" — a sly smile
    d = AU.S["s4"] - AU.IDEA
    LI = L(AU.IDEA, "p3s3m")
    xI, ynI, sI = 520, 1040, 1.15
    tg = AU.GLEAM - AU.IDEA

    def midI(t):
        idea = ramp(t, tg, tg + 0.3)
        point = pulse(t, tg + 1.2, tg + 3.0, 0.25)
        q = hasan_pose(LI, t, 31, turn=0.2, gx=0.6 - 0.9 * (1 - idea), gy=-0.6 + 0.6 * idea, brow=0.3 + 0.5 * idea, furrow=0.6 * (1 - idea), smile=0.8 * idea,
                       armL=(neck_ik(HASAN, xI, ynI, sI, xI + 30, ynI - 60, down="auto") if idea < 0.5 else ("point" if point > 0.5 else "relaxed")),
                       armR="relaxed", shine=max(0.0, 1 - abs(t - tg - 0.05) / 0.35))
        if idea > 0.5 and t > d - 0.8:
            q["blink"] = max(q["blink"], 0.55)
        return at_neck(HASAN, q, t, xI, ynI, sI)
    shots.append(Shot(d, tower("day", blur=8), midI, cam=cam_push(1.0, 1.05, 540, 820, d), light=DAY_CLOSE, grade="warm", bloom=0.5, fade_out=0.3))
    return shots


# ================================================================ S4 the sweet question (59.8-92.6)
DS = (500, 1560, 0.62)               # the div sitting on the bearskin (x, floor, scale), turned towards her
CS = (840, 1560, 0.42)               # Chehel Gis standing at his side, combing the mane over his shoulder (x, feet, scale)
JAR4 = (196, 1470, 470)              # the big jar Hasan hides behind (centre x, base, height)
HJ4 = (206, 1512, 0.42)              # Hasan behind it (x, feet, scale): his eyes over the rim
K4 = 1.25                            # the wide is lifted by a zoom about (540, 1900)


def jar4_img():
    return hk("jar4_dusk", lambda: tinted(svg_render(jar_svg(*JAR4)), JAR_TINT["dusk"]))


def comb_pose(t, x, feet, s, hx, hy, period=0.9, snag=None):
    """Chehel Gis's comb arm (armR) drawing the comb down through the div's mane from (hx, hy) (screen) once every `period` s"""
    u = (t % period) / period
    down = ease(u / 0.7) if u < 0.7 else 1 - ease((u - 0.7) / 0.3)
    if snag is not None and 0 <= t - snag < 0.5:
        down = 0.35 - 0.2 * math.sin(math.pi * (t - snag) / 0.5)
    X, Y = hx + 30 * down, hy + 150 * down
    return ik_feet(CHEHEL_GIS, x, feet, s, X, Y, down=True), ("comb", 100 + 20 * down)


def div_seated(t, lines=(), seed=0, x=None, floor=None, s=None, mo=None, **kw):
    x = x if x is not None else DS[0]; floor = floor if floor is not None else DS[1]; s = s or DS[2]
    q = dict(legs="sit", turn=0.3, gx=0.5, gy=0.3, brow=0.2, furrow=0.3, armL=("ik", 170, 470), armR=("ik", -170, 470), wind=0.0)
    q.update(kw)
    return at_neck(DIV, tpm(lines, t, seed, mo, None, **q), t, x, seat_neck(DIV, floor, s), s)


def div_head(s=None, floor=None):
    """the seated div's neck y and the top of his mane (screen)"""
    s = s or DS[2]; floor = floor if floor is not None else DS[1]
    yn = seat_neck(DIV, floor, s)
    return yn, yn - 372 * DIV["hs"] * s


def s4():
    shots = []
    # A: the wide: the div on the bearskin, eyes half shut; Chehel Gis combing his wild mane; Hasan's eyes over the jar (narration) — the comb
    #    snags, his eyes pop; "You're so big… and so strong!" "Mmm… yes. I am." (a big contented purr)
    d = AU.TWO_E - AU.COMB_WIDE
    LAc = L(AU.COMB_WIDE, "p3s4b"); LAd = L(AU.COMB_WIDE, "p3s4c")
    tsn = AU.SNAG - AU.COMB_WIDE; tpu = AU.PURR - AU.COMB_WIDE
    camA = cam_push(K4, K4 + 0.04, 540, LIFT, d)
    ynD, topD = div_head()

    def midA(t):
        o = ""
        snag = pulse(t, tsn, tsn + 0.6, 0.08)
        purr = ramp(t, tpu, tpu + 0.4)
        o += div_seated(t, LAd, 41, gy=0.2 - 1.2 * snag, brow=1.2 * snag, furrow=0.3 - 0.8 * snag + 0.2 * purr, smile=0.5 + 0.4 * purr,
                        nod=-12 * snag + 6 * purr + 3 * math.sin(t * 1.7), tilt=-6 * purr * math.sin(t * 2.4), blink=0.8 * (1 - snag) * (0.6 + 0.4 * purr))
        armR, propR = comb_pose(t, CS[0], CS[1], CS[2], DS[0] + 110, topD + 70, snag=tsn)
        sweet = ramp(t, 4.4, 4.8)
        q = cg_pose(LAc, t, 42, turn=-0.35, gx=-0.7 + 0.3 * sweet, gy=0.5, smile=0.5 + 0.2 * sweet, brow=0.4 + 0.3 * snag, armR=armR, propR=propR,
                    armL=ik_feet(CHEHEL_GIS, CS[0], CS[1], CS[2], DS[0] + 170, ynD + 60, down=True), wind=0.1)
        o = torches(t) + o + at_feet(CHEHEL_GIS, q, t, CS[0], CS[1], CS[2])
        hq = P(turn=0.4, gx=0.9, gy=0.1, brow=0.8, furrow=-0.4, armL="chest", armR="chest", wind=0.0, blink=blink_at(t, 43), smile=0.3 * purr)
        o += at_feet(HASAN, hq, t, HJ4[0], HJ4[1], HJ4[2])
        return o
    shots.append(Shot(d, cave("dusk"), midA, fg=jar4_img(), cam=camA, bg_par=1.0, light=TORCH_C, grade="fire", bloom=0.6, fade_in=0.5))

    # B: the two closer: she leans down to his ear: "But I'm afraid. What if someone finds your glass bottle?" — he laughs: "Ho ho! Nobody can find it!"
    d = AU.BOAST - AU.TWO_E
    LBc = L(AU.TWO_E, "p3s4d"); LBd = L(AU.TWO_E, "p3s4e")
    tla = AU.LAUGH - AU.TWO_E
    camB = cam_push(1.5, 1.55, 670, 1000, d, py0=-250, py1=-268)

    def midB(t):
        o = ""
        laugh = pulse(t, tla, tla + 2.0, 0.2)
        o += div_seated(t, LBd, 44, mo=0.4 * laugh, gy=0.1, brow=0.3 + 0.4 * laugh, furrow=0.2, smile=0.6 + 0.3 * laugh, blink=0.85 * (1 - laugh),
                        nod=8 * laugh * math.sin(t * 22) + 2 * math.sin(t * 1.7), armL=("ik", 170, 470), armR=("ik", -170, 470))
        lean = pulse(t, 0.0, tla - 0.2, 0.4)
        armR, propR = comb_pose(t * 0.6, CS[0], CS[1], CS[2], DS[0] + 110, topD + 70, period=1.2)
        q = cg_pose(LBc, t, 45, turn=-0.4, gx=-0.8, gy=0.5, smile=0.4, brow=0.5, sad=0.2 * lean, tilt=-6 * lean, nod=4 * lean, armR=armR, propR=propR,
                    armL=ik_feet(CHEHEL_GIS, CS[0], CS[1], CS[2], DS[0] + 170, ynD + 60, down=True), wind=0.1)
        return torches(t) + o + at_feet(CHEHEL_GIS, q, t, CS[0] - 10 * lean, CS[1], CS[2])
    shots.append(Shot(d, cave("dusk", blur=3), midB, cam=camB, bg_par=1.0, light=TORCH_C, grade="fire", bloom=0.5))

    # C: the div close, boasting, eyes shut: "It's in a little box…" (hands show a little box) "…under the roots of the big plane tree!" (arms
    #    wide) — a finger to his lips: "Shh! It's a secret."
    d = AU.JAR - AU.BOAST
    LC = L(AU.BOAST, "p3s4f", "p3s4g")
    xC, ynC, sC = 560, 1040, 0.88
    tsh = AU.SHH - AU.BOAST

    def midC(t):
        small = pulse(t, 0.3, 1.6, 0.25)
        big = pulse(t, 2.6, 5.0, 0.3)
        shh = ramp(t, tsh, tsh + 0.3)
        if shh > 0.3:                                                        # a hand raised beside his mouth: a secret
            armL = neck_ik(DIV, xC, ynC, sC, xC + 150, ynC - 70, down=True); armR = (18, 30)
        else:
            armL = (lerp(18, 70, big), lerp(30, 10, big)); armR = (lerp(18, 70, big), lerp(30, 10, big))
        dart = math.sin((t - tsh) * 7.0) * shh
        q = tpm(LC, t, 46, legs="sit", turn=-0.1 + 0.15 * shh, gx=-0.2 + 0.9 * dart, gy=-0.4 + 0.6 * shh, brow=0.6 - 0.3 * shh, furrow=0.0 + 0.8 * shh, smile=0.7, nod=-6 * big + 8 * shh,
                armL=armL, armR=armR, openL=big > 0.5 or shh > 0.3, openR=big > 0.5, wind=0.0)
        if shh < 0.5:
            q["blink"] = max(q["blink"], 0.85)
        fl = ynC + 575 * DIV["bs"] * sC                                      # he sits on the floor, as in the shots before and after
        return f'<ellipse cx="{xC}" cy="{fl - 4:.0f}" rx="{430 * sC:.0f}" ry="{34 * sC:.0f}" fill="#1a0a06" opacity="0.35"/>' + at_neck(DIV, q, t, xC, ynC, sC)
    shots.append(Shot(d, cave("dusk", blur=8), midC, cam=cam_push(1.0, 1.05, 560, 820, d), light=dict(TORCH_C, rim_str=0.8), grade="fire", bloom=0.5))

    # D: Hasan behind the jar, close: "Not any more…" — a sly grin
    d = AU.GO - AU.JAR
    LD = L(AU.JAR, "p3s4h")
    xD, ynD_, sD = 540, 1060, 1.15
    jar_close = hk("jar_close_dusk", lambda: tinted(svg_render(jar_svg(540, 2295, 1260)), JAR_TINT["dusk"]))

    def midD(t):
        q = hasan_pose(LD, t, 47, turn=0.15, gx=0.9, gy=0.1, brow=-0.1, furrow=0.6, smile=0.8, armL="chest", armR="chest", wind=0.0)
        q["blink"] = max(q["blink"], 0.4)
        return at_neck(HASAN, q, t, xD, ynD_, sD)
    shots.append(Shot(d, cave("dusk", blur=8), midD, fg=jar_close, cam=cam_push(1.0, 1.04, 540, 900, d), light=TORCH_C, grade="fire", bloom=0.5))

    # E: the wide: the div on his feet, picks up his club: "Tonight I hunt in the far mountains. I'll be back at sunrise!" — he stomps out to the
    #    right; Chehel Gis waves sweetly
    d = AU.S["s5"] - AU.GO
    LE = L(AU.GO, "p3s4i")
    tso = AU.STOMP - AU.GO
    camE = cam_push(K4, K4 + 0.02, 540, LIFT, d)
    DE = (520, 1785, 0.62)

    def midE(t):
        o = ""
        pick = ramp(t, 0.2, 0.9)
        walk = ramp(t, tso, tso + 2.2)
        x = lerp(DE[0], 1300, walk)
        arm = ("ik", lerp(-200, -300, pick), lerp(480, 120, pick)) if pick < 1 else ("ik", -300, 120)
        q = dict(legs="walk" if walk > 0.01 else "stand", phase=t * 3.4, turn=-0.3 + 0.7 * ramp(t, tso - 0.3, tso), gx=-0.6 + 1.4 * ramp(t, tso - 0.3, tso),
                 gy=0.3, brow=0.2, furrow=0.5, smile=0.5, armR=arm, propR=("club", lerp(150, -10, pick)), armL=(18, 30), nod=12 * (1 - pick))
        if pick < 0.05:
            o += _club_lying(DE[0] - 260, DE[1] - 10, 0.62)
        o += at_feet(DIV, tpm(LE, t, 48, **q), t, x, DE[1], DE[2])
        wave = pulse(t, tso, d, 0.3)
        cq = P(turn=0.2 - 0.6 * walk, gx=0.5, gy=0.2, smile=0.7, brow=0.4, armL=("wave" if int(t * 3) % 2 == 0 else (110, -40)) if wave > 0.5 else "chest",
               armR="relaxed", propR=("comb", 0), wind=0.1, blink=blink_at(t, 49))
        o = torches(t) + at_feet(CHEHEL_GIS, cq, t, CS[0], CS[1], CS[2]) + o
        hq = P(turn=0.4, gx=0.9 - 1.0 * walk, gy=0.1, brow=0.7, furrow=-0.3, smile=0.6 * walk, armL="chest", armR="chest", wind=0.0, blink=blink_at(t, 50))
        o += at_feet(HASAN, hq, t, HJ4[0], HJ4[1] - 30 * walk, HJ4[2])
        return o
    shots.append(Shot(d, cave("dusk"), midE, fg=jar4_img(), cam=shake(camE, [AU.STOMP - AU.GO + 0.6 * k for k in range(4)], amp=6), bg_par=1.0,
                      light=TORCH_C, grade="fire", bloom=0.6, fade_out=0.6))
    return shots


# ================================================================ S5 the night (92.6-112.0)
HD = hbg.ROOTS_HOLE                  # the hole among the roots
HS = (280, 1020, 0.36)               # Hasan digging (feet x, y, scale)
DIGK = (1.3, 1.36, 420, 900)         # the dig shots: a zoom on the hole


def s5():
    shots = []
    # A: the roots at night, wide: far away on the ridge the div's small dark shape walks off to the left and is gone; Hasan runs in from the left
    #    with a shovel over his shoulder, stops by the roots, spits on his hands (narration)
    d = AU.DIG_T - AU.CASTLE_N
    trun = AU.RUN - AU.CASTLE_N

    def midA(t):
        o = ""
        if t < 3.6:                                                          # the div's silhouette on the far ridge, walking away
            u = t / 3.6
            o += f'<g opacity="{1 - ramp(t, 2.8, 3.6):.2f}">' + div_shadow(t, lerp(560, 430, u), 905 + 6 * u, 0.06, eyes=0.0) + '</g>'
        run = ramp(t, trun, trun + 2.4)
        x = lerp(-120, HS[0], run)
        spit = pulse(t, trun + 2.7, trun + 3.5, 0.15)
        q = P(legs="walk" if 0.01 < run < 1 else "stand", phase=t * 9, turn=0.4, gx=0.8, gy=0.1 - 0.4 * spit, brow=0.5, furrow=-0.2, smile=0.5,
              armR=("ik", -60, -60, "auto") if spit < 0.5 else ("ik", 20, 320, "auto"), propR=("shovel", 160) if spit < 0.5 else None,
              armL="relaxed" if spit < 0.5 else ("ik", -20, 300, "auto"), wind=0.3, blink=blink_at(t, 51), nod=8 * spit)
        if run > 0:
            o += at_feet(HASAN, q, t, x, HS[1], HS[2])
        if spit > 0.5:                                                       # the shovel leaning on a root meanwhile
            o += shovel_between((HS[0] + 110, HS[1] - 230), (HS[0] + 70, HS[1] - 40), 1.0)
        return o
    shots.append(Shot(d, roots("night"), midA, cam=cam_push(1.0, 1.05, 480, 900, d), bg_par=1.0, light=NIGHT_T, grade="night", bloom=0.7, fade_in=0.6,
                      fx=[Motes(30, 52, (200, 230, 160), (0, 700, W, 1300), (8, -4), amax=110)]))

    # B: digging among the roots (the camera close on the hole): "Dig, Hasan, dig! If Mother could see me now…"
    d = AU.CLUNK_SHOT - AU.DIG_T
    LB = L(AU.DIG_T, "p3s5b")
    DIG = AU.DIG_EVERY
    camB = cam_push(DIGK[0], DIGK[1], DIGK[2], DIGK[3], d)

    T_IN, T_UP = (HD[0] + 6, HD[1] + 6), (HD[0] - 50, HD[1] - 100)      # the blade's tip: down in the hole / lifted with a load of earth

    def dig_pose(t, s_, x, feet, period=DIG, strike=None):
        """Hasan's shovel stroke (the shovel's tip in screen coords): down into the hole, a lever, up with a load, a toss to the left"""
        ph = (t % period) / period
        if strike is not None:
            ph = 0.45
        if ph < 0.35:
            u = ease(ph / 0.35); tip = (lerp(T_UP[0], T_IN[0], u), lerp(T_UP[1], T_IN[1], u)); back = 0.0
        elif ph < 0.55:
            tip = (T_IN[0] + 3 * math.sin(ph * 60), T_IN[1]); back = 0.0
        elif ph < 0.8:
            u = ease((ph - 0.55) / 0.25); tip = (lerp(T_IN[0], T_UP[0], u), lerp(T_IN[1], T_UP[1], u)); back = u
        else:
            u = ease((ph - 0.8) / 0.2); tip = (T_UP[0] - 30 * math.sin(math.pi * u), T_UP[1] - 20 * math.sin(math.pi * u)); back = 1 - u
        yn = feet - FEET * HASAN["bs"] * s_
        bsc = s_ * HASAN["bs"]
        U = (x + 20 * s_ / 0.36 - 14 * back, yn + (95 - 24 * back) * s_ / 0.36)          # the upper hand, in front of his belly
        Lh = (U[0] + 0.36 * (tip[0] - U[0]), U[1] + 0.36 * (tip[1] - U[1]))               # the lower hand, a third of the way down the shaft
        q = dict(turn=0.45, gx=0.8, gy=1.2 - 0.5 * back, furrow=0.5, brow=0.2, smile=0.3,
                 armR=("ik", (U[0] - x) / bsc, (U[1] - yn) / bsc), armL=("ik", (Lh[0] - x) / bsc, (Lh[1] - yn) / bsc, "down"),
                 wind=0.2, nod=10 * (1 - back) - 4 * back, tilt=3 * (1 - back))
        dx, dy = tip[0] - U[0], tip[1] - U[1]; ln = math.hypot(dx, dy) or 1
        top = (U[0] - dx / ln * 26, U[1] - dy / ln * 26)
        end = (tip[0] - dx / ln * 52, tip[1] - dy / ln * 52)
        return q, top, end, ph, back

    def midB(t):
        k = min(1.0, 0.15 + t / 4.5)
        o = earth_pile(130, 975, k) + hole_svg(HD[0], HD[1], k, seed=3)
        q, top, end, ph, back = dig_pose(t, HS[2], HS[0], HS[1])
        o += at_feet(HASAN, tp(LB, t, 52, **q), t, HS[0], HS[1], HS[2]) + shovel_between(top, end, 1.0)
        if 0.55 < ph < 0.82:                                                 # a load of earth on the blade
            ex, ey = end[0] + (end[0] - top[0]) * 0.12, end[1] + (end[1] - top[1]) * 0.12
            o += f'<ellipse cx="{ex:.1f}" cy="{ey - 6:.1f}" rx="26" ry="13" fill="#5a4430" stroke="#140c08" stroke-width="2"/>'
        n = int(t / DIG)
        o += clods(t, n * DIG + 0.8 * DIG, T_UP[0], T_UP[1] - 10, seed=n, toward=-1.6)
        if k > 0.6:
            o += sweat(HS[0], HS[1] - FEET * HASAN["bs"] * HS[2], HS[2], t, n=2)
        return o
    shots.append(Shot(d, roots("night"), midB, cam=camB, bg_par=1.0, light=NIGHT_T, grade="night", bloom=0.6))

    # C: CLUNK: the shovel stops dead; he looks into the hole, drops the shovel, reaches in and pulls out a small old box: "A box!"
    d = AU.OPEN - AU.CLUNK_SHOT
    LC = L(AU.CLUNK_SHOT, "p3s5c")
    tcl = AU.CLUNK - AU.CLUNK_SHOT; tlb = AU.LIFT_BOX - AU.CLUNK_SHOT
    camC = shake(cam_push(DIGK[1], DIGK[1] + 0.06, DIGK[2], DIGK[3], d), (tcl,), amp=5)

    def midC(t):
        o = earth_pile(130, 975, 1.0) + hole_svg(HD[0], HD[1], 1.0, seed=3)
        lift_ = ramp(t, tlb, tlb + 0.7)
        if t < tlb:
            jolt = pulse(t, tcl, tcl + 0.3, 0.05)
            q, top, end, ph, _ = dig_pose(0.0, HS[2], HS[0], HS[1], strike=(1.0, 0.0))
            q.update(brow=0.3 + 0.9 * jolt + 0.6 * ramp(t, tcl + 0.3, tcl + 0.6), furrow=0.2 - 0.6 * jolt, gy=1.4, nod=14 * ramp(t, tcl + 0.3, tcl + 0.6),
                     smile=0.2)
            o += at_feet(HASAN, tp((), t, 53, **q), t, HS[0] + 3 * math.sin(t * 50) * jolt, HS[1], HS[2]) + shovel_between(top, end, 1.0)
        else:
            bx, by = lerp(HD[0], HS[0] + 70, lift_), lerp(HD[1] + 20, HS[1] - 250, lift_)
            yn = HS[1] - FEET * HASAN["bs"] * HS[2]
            q = dict(turn=0.3, gx=0.5, gy=0.3 - 0.6 * lift_, brow=0.9, furrow=-0.4, smile=0.7 * lift_,
                     armL=ik_feet(HASAN, HS[0], HS[1], HS[2], bx + 60, by - 30, down="auto"), armR=ik_feet(HASAN, HS[0], HS[1], HS[2], bx - 60, by - 30, down="auto"))
            o += shovel_between((HS[0] - 140, HS[1] - 10), (HS[0] - 40, HS[1] + 4), 1.0)
            o += at_feet(HASAN, tp(LC, t, 53, **q), t, HS[0], HS[1], HS[2])
            o += life_box(bx, by, 0.55, 0.0, t, k=0.4 * lift_, dirt=1.0)
            o += fingers_on(bx + 46, by - 32, 0.4, side=-1) + fingers_on(bx - 46, by - 32, 0.4, side=1)
        return o
    shots.append(Shot(d, roots("night"), midC, cam=camC, bg_par=1.0, light=NIGHT_T, grade="night", bloom=0.6))

    # D: Hasan holds the box in front of him; the lid swings open and light floods his face (a gasp); he lifts the glass of life out of it:
    #    "The glass of life…"
    d = AU.SHAKE - AU.OPEN
    tli = AU.LID - AU.OPEN; tlg = AU.LIFT_GLASS - AU.OPEN
    camD = cam_push(1.0, 1.05, 540, 820, d)
    BX = (490, 1215)                      # the box held at his chest (its front bottom edge; no subtitle is on screen then)
    x0, yn0, s0 = GH

    def midD(t):
        lid = ramp(t, tli, tli + 0.7)
        k = ramp(t, tli + 0.1, tli + 0.7)
        if t < tlg:
            gasp = ramp(t, tli + 0.2, tli + 0.5)
            q = dict(turn=0.1, gx=0.2, gy=1.2 - 0.6 * gasp, brow=0.4 + 0.8 * gasp, furrow=-0.5 * gasp, smile=0.2 * (1 - gasp),
                     armL=neck_ik(HASAN, x0, yn0, s0, BX[0] + 100, BX[1] - 40, down="auto"), armR=neck_ik(HASAN, x0, yn0, s0, BX[0] - 100, BX[1] - 40, down="auto"),
                     wind=0.15, nod=-6 * gasp)
            o = at_neck(HASAN, tpm((), t, 54, 0.45 * gasp, 0.8, **q), t, x0, yn0, s0)
            o += life_box(BX[0], BX[1], 1.0, lid, t, k=0.3 + 0.7 * k, dirt=1.0)
            o += fingers_on(BX[0] + 92, BX[1] - 46, 0.8, side=-1) + fingers_on(BX[0] - 80, BX[1] - 46, 0.8, side=1)
            return o
        u = t - tlg
        drop = ramp(u, 0.0, 0.4)
        lift_ = ramp(u, 0.1, 0.9)
        o = life_box(BX[0], BX[1] + 500 * drop * drop, 1.0, 1.0, t, k=0.6 * (1 - drop), dirt=1.0, glass=0.0) if drop < 1 else ""
        o += hasan_glass(u, L(AU.LIFT_GLASS, "p3s5d"), 54, lift=lift_, src=(BX[0] + 10, BX[1] - 20), smile=0.3 + 0.5 * ramp(u, 0.6, 1.4), brow=0.9, gy=-0.9,
                         gx=0.3, furrow=-0.4)
        return o

    def glow_at(t):
        if t < tlg:
            return cam_xy(camD, t, BX[0] + 10, BX[1] - 140)
        u = ramp(t - tlg, 0.1, 0.9)
        return cam_xy(camD, t, lerp(BX[0] + 10, GL[0], u), lerp(BX[1] - 60, GL[1] - 90, u))
    shots.append(Shot(d, roots("night", blur=8), midD, cam=camD, light=glass_light(560, 980, 1.0, r=800), grade="night", bloom=0.8,
                      fx=[GlowK(glow_at, lambda t: ramp(t, tli + 0.1, tli + 0.7), r=320, a=0.55)]))
    return shots


# ================================================================ S6 the turn (112.0-129.0)
def s6():
    shots = []
    # A: Hasan with the glass, grinning — BOOM, BOOM: the ground shakes, leaves fall; his grin freezes; a shadow falls over him: "Oh no… he's back early!"
    d = AU.LOOM - AU.SHAKE
    LA = L(AU.SHAKE, "p3s6a")
    hits = [b - AU.SHAKE for b in AU.BOOMS]
    camA = shake(cam_push(1.0, 1.04, 540, 820, d), hits, amp=16)

    def midA(t):
        fear = ramp(t, hits[0], hits[0] + 0.3)
        look = math.sin((t - hits[1]) * 3.0) * ramp(t, hits[1] + 0.3, hits[1] + 0.6) * (1 - ramp(t, 4.4, 4.8))
        o = hasan_glass(t, LA, 61, smile=0.8 - 0.8 * fear, brow=0.6 + 0.9 * fear, furrow=-0.3 - 0.6 * fear, gx=0.4 + 0.6 * look, gy=-0.4 + 0.3 * fear,
                        sad=0.4 * fear, tremble=0.7 * fear, mo=0.3 * fear, mw=1.0 - 0.25 * fear)
        if fear > 0.5:
            o += sweat(GH[0], GH[1], GH[2], t, n=3)
        return o
    shots.append(Shot(d, roots("night", blur=8), midA, cam=camA, light=glass_light(GL[0], GL[1] - 80, 1.0), grade="night", bloom=0.7,
                      fx=[GlowK(lambda t: cam_xy(camA, t, GL[0], GL[1] - 90), lambda t: 1.0, r=300, a=0.5),
                          Leaves(hits, n=34, seed=61), soft_dark(lambda t: ramp(t, 3.6, 5.4) * 0.9)]))

    # B: the div looming over him against the big moon (seen from below), his face lit blue by the glass: "Little brother… what's that in your hand?"
    d = AU.GULP_END - AU.LOOM
    LB = L(AU.LOOM, "p3s1a")
    xB, ynB, sB = 540, 1010, 1.0

    def midB(t):
        lean = ramp(t, 0.0, 3.0)
        q = tpm(LB, t, 62, turn=0.0, gx=0.0, gy=1.3, brow=-0.4, furrow=1.2, smile=0.3 + 0.2 * ramp(t, 2.0, 3.0), nod=14 * lean,
                armL=(30, 40), armR=("ik", -300, 120), propR=("club", -14), wind=0.3)
        return at_neck(DIV, q, t, xB, ynB + 20 * (1 - lean), sB)
    shots.append(Shot(d, moon_sky(), midB, cam=cam_push(1.0, 1.06, 540, 700, d), light=dict(point=(540, 1500, 1300, 0.5, 1.25, GLASS_COL), rim=(0, -4),
                      rim_col=(0.85, 0.92, 1.0), rim_str=0.9, ambient=(0.5, 0.56, 0.8)), grade="night", bloom=0.8))

    # C: Hasan close (as in the hook), the glass trembling in his hands, the div's eyes over him; a gulp — the end card comes on it
    d = AU.TOTAL - AU.GULP_END
    tg = AU.GULP_T - AU.GULP_END
    camC = cam_push(1.0, 1.06, 540, 820, d)

    def midC(t):
        o = div_shadow(t, 860, 2060, 1.0, rise=1.0, eyes=1.0, lean=0.5)
        gulp = max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - tg) / 0.35))))
        o += hasan_glass(t, (), 63, smile=0.0, brow=1.4, furrow=-0.9, gx=0.9, gy=-0.3, sad=0.5, tremble=1.0, nod=-8 * gulp, mo=0.25 * (1 - gulp), mw=0.8 + 0.5 * gulp)
        o += sweat(GH[0], GH[1], GH[2], t, n=3)
        return o
    shots.append(Shot(d, roots("night", blur=8), midC, cam=camC, light=glass_light(GL[0], GL[1] - 80, 1.0), grade="night", bloom=0.7,
                      fx=[GlowK(lambda t: cam_xy(camC, t, GL[0], GL[1] - 90), lambda t: 1.0, r=300, a=0.5)], fade_out=0.8))
    return shots


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
