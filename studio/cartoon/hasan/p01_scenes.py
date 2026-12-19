"""Part 1 · Lazy Hasan — 2D cartoon (the first part of Hasan Kachal). Timing matches hasan/p01_audio.py
(scene starts s1 0, s2 7.0, s3 11.6, s4 47.3, s5 70.3, s6 97.0; end card 114.6; total 120.0).
New here: the series' looks (cast HASAN with his shiny bald head, MOTHER, the DIV), the hut with its clay oven (hbg.hut), the village lane
(hbg.village, door_leaf), the dark forest (hbg.forest + forest_fg), the spinning wheel (spinning_wheel, mother_wheel), Hasan asleep under his
patched quilt (hasan_seated, quilt), floating Zs, smoke, a rooster and a hen (fowl), birds, the div's silhouette with glowing eyes
(div_shadow), the egg, the bundle and the basket props."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Embers, svg_render
from chars import pose, Ctx, FEET, OUT, SKINS, fmt
from stage import at_neck, at_feet, Glow, lw_for, rising
import bgs, hbg
from cast import *
import p01_audio as AU


def P(**kw):
    return pose(**kw)


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    out = []
    for i in ids:
        out.append((i, [t for lid, t in AU.LINES if lid == i][0] - t0))
    return out


def cam_xy(cam, t, x, y):
    k, cx, cy, px, py = cam(t)
    return (x - cx) * k + cx + px, (y - cy) * k + cy + py


def shake(cam, hits, amp=14, decay=6.0):
    """a camera that jolts at each time in `hits` (a giant's footstep) and settles"""
    def f(t):
        k, cx, cy, px, py = cam(t)
        dx = dy = 0.0
        for h in hits:
            if t >= h:
                a = amp * math.exp(-(t - h) * decay)
                dx += a * math.sin((t - h) * 47); dy += a * math.cos((t - h) * 39)
        return k, cx, cy, px + dx, py + dy
    return f


def hk(name, fn, blur=0):
    if blur:
        return bgs.cached(f"hk_{name}_b{blur}", lambda: bgs.cached(f"hk_{name}", fn).filter(ImageFilter.GaussianBlur(blur)))
    return bgs.cached(f"hk_{name}", fn)


def hut(pal="day", blur=0):
    return hk(f"hut_{pal}", lambda: hbg.hut(pal), blur)


def village(door_open=False, blur=0):
    return hk("village_open" if door_open else "village", lambda: hbg.village(door_open=door_open), blur)


def forest(pal="dusk", blur=0):
    return hk(f"forest_{pal}", lambda: hbg.forest(pal), blur)


def forest_fg(pal="dusk"):
    return hk(f"forest_fg_{pal}", lambda: hbg.forest_fg(pal))


def neck_ik(S, x, yn, s, X, Y, down=False):
    """an "ik" arm target for a screen point, for a person whose neck is at (x, yn) at scale s"""
    bx, by = (X - x) / (s * S["bs"]), (Y - yn) / (s * S["bs"])
    return ("ik", bx, by, down if down == "auto" else "down") if down else ("ik", bx, by)


def seat_neck(S, floor, s):
    return floor - 575 * S["bs"] * s


def seated(S, q, t, x, floor, s, flip=False):
    return at_neck(S, q, t, x, seat_neck(S, floor, s), s, flip)


# ---------------------------------------------------------------- lights
OVEN = dict(point=(205, 1000, 1150, 0.78, 1.12, (1.0, 0.6, 0.3)), rim_point=(205, 6), rim_col=(1.0, 0.7, 0.4), rim_str=0.6)
OVEN_CLOSE = dict(rim=(-6, -2), rim_col=(1.0, 0.68, 0.38), rim_str=0.75, ramp=(0, W, 1.08, 0.86))
WINDOW_CLOSE = dict(rim=(6, -2), rim_col=(1.0, 0.86, 0.62), rim_str=0.6, ramp=(0, W, 0.9, 1.06))
COLD_L = dict(point=(205, 1000, 1100, 0.8, 1.05, (1.0, 0.55, 0.3)), rim=(6, -2), rim_col=(0.75, 0.85, 1.0), rim_str=0.55, ambient=(0.9, 0.94, 1.04))
DUSK_L = dict(point=(205, 1000, 1150, 0.8, 1.12, (1.0, 0.55, 0.25)), rim=(6, -2), rim_col=(1.0, 0.62, 0.32), rim_str=0.7)
MORNING = dict(rim=(5, -3), rim_col=(1.0, 0.86, 0.62), rim_str=0.7, ramp=(0, W, 0.92, 1.05))
FOREST_L = dict(rim=(-5, -3), rim_col=(0.95, 0.88, 0.6), rim_str=0.55, ambient=(0.72, 0.8, 0.78))
NIGHT_L = dict(rim=(-5, -2), rim_col=(0.6, 0.75, 1.0), rim_str=0.7, ambient=(0.6, 0.68, 0.92))
LIFT = 1900          # zooming about y 1900 lifts what stands on the floor above the subtitles
TWO_H = (330, 1480, 0.72)            # the two-shots: Hasan on his mattress (x, floor, scale)
TWO_M = (780, 1560, 0.62)            #   the mother standing (x, feet, scale)
TWO_K = (1.25, 1.29)                 #   lifted by a zoom about y 1900


# ---------------------------------------------------------------- small drawings
def zs(x, y, t, s=1.0, a=1.0):
    """floating Zs of a snore, rising to the upper right and fading"""
    o = ""
    for k in range(3):
        u = ((t * 0.45 + k / 3) % 1.0)
        zx, zy, sz = x + 70 * s * u + 18 * s * math.sin(u * 6 + k), y - 150 * s * u, s * (16 + 18 * u)
        op = a * min(1.0, u * 4) * (1 - u)
        o += (f'<path d="M {zx - sz:.1f} {zy - sz:.1f} L {zx + sz:.1f} {zy - sz:.1f} L {zx - sz:.1f} {zy + sz:.1f} L {zx + sz:.1f} {zy + sz:.1f}" '
              f'stroke="#ffffff" stroke-width="{max(2.0, 5 * s):.1f}" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity="{op:.2f}"/>')
    return o


def smoke(x, y, t, s=1.0, a=0.45, n=7, seed=0, col="#d8d0c8", drift=30):
    """soft wisps rising from a chimney or the oven"""
    r = random.Random(seed); o = ""
    for k in range(n):
        ph = r.uniform(0, 1)
        u = (t * 0.22 + ph) % 1.0
        cx = x + drift * s * u + 22 * s * math.sin(u * 5 + k)
        cy = y - 360 * s * u
        rr = s * (18 + 60 * u)
        o += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{col}" opacity="{a * min(1.0, u * 5) * (1 - u) ** 1.5:.3f}"/>'
    return f'<g filter="url(#smk)"><defs><filter id="smk"><feGaussianBlur stdDeviation="{6 * s:.1f}"/></filter></defs>{o}</g>'


def birds(t, x0, y0, n=5, s=1.0, dx=-60, dy=-30, col="#1e2220", seed=0):
    r = random.Random(seed); o = ""
    for k in range(n):
        x = x0 + dx * t + r.uniform(-90, 90) * s; y = y0 + dy * t + r.uniform(-50, 50) * s
        fl = 10 * s * math.sin(t * 11 + k * 1.7)
        w = 16 * s
        o += (f'<path d="M {x - w:.1f} {y - fl:.1f} Q {x - w * 0.4:.1f} {y - 4 * s:.1f} {x:.1f} {y:.1f} Q {x + w * 0.4:.1f} {y - 4 * s:.1f} {x + w:.1f} {y - fl:.1f}" '
              f'stroke="{col}" stroke-width="{3.4 * s:.1f}" fill="none" stroke-linecap="round"/>')
    return o


def fowl(x, y, s, t, crow=0.0, peck=0.0, hen=False, flip=False):
    """a rooster (or a brown hen) seen from the side facing right, feet at (x, y); crow 0..1 lifts the head and opens the beak, peck 0..1
    dips the head to the ground"""
    body = "#a8521e" if not hen else "#9a6a3a"
    neck = "#d8862e" if not hen else "#b88a52"
    tail = "#1e3a2e" if not hen else "#6a4a2a"
    hx, hy = 70 + 12 * crow + 40 * peck, -150 - 30 * crow + 120 * peck
    sx = -s if flip else s
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({sx:.3f},{s:.3f})">'
    o += ('<path d="M -20 -40 L -26 0 M 14 -40 L 18 0" stroke="#d8a020" stroke-width="7" stroke-linecap="round"/>'
          '<path d="M -40 0 L -10 0 M 0 0 L 32 0" stroke="#d8a020" stroke-width="5" stroke-linecap="round"/>')
    if not hen:
        o += "".join(f'<path d="M -60 -90 C {-110 - 14 * k} {-160 + 10 * k}, {-150 - 10 * k} {-120 + 14 * k}, {-130 - 6 * k} {-40 + 8 * k}" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/>'
                     for k, c in enumerate((tail, "#2a5a3e", tail, "#0e1e18")))
    else:
        o += f'<path d="M -60 -80 C -100 -120, -110 -100, -100 -60 Z" fill="{tail}" stroke="{OUT}" stroke-width="4"/>'
    o += (f'<path d="M -80 -70 C -80 -120, -20 -130, 30 -110 C 60 -96, 64 -60, 40 -40 C 10 -26, -60 -26, -80 -70 Z" fill="{body}" stroke="{OUT}" stroke-width="5"/>'
          f'<path d="M -50 -90 C -20 -110, 10 -100, 20 -80 C 0 -70, -30 -70, -50 -90 Z" fill="{tail if not hen else "#7a5030"}" opacity="0.6"/>'
          f'<path d="M 20 -100 C 30 -130, {hx - 20:.0f} {hy + 10:.0f}, {hx - 10:.0f} {hy + 20:.0f} L {hx + 14:.0f} {hy + 24:.0f} C 60 -110, 56 -80, 40 -70 Z" fill="{neck}" stroke="{OUT}" stroke-width="4"/>')
    o += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="24" fill="{neck}" stroke="{OUT}" stroke-width="4"/>'
    comb = "#d4202a"
    if not hen:
        o += f'<path d="M {hx - 22:.0f} {hy - 14:.0f} q 6 -26 14 -6 q 6 -24 14 -4 q 8 -20 12 2 Z" fill="{comb}" stroke="{OUT}" stroke-width="3"/>'
    else:
        o += f'<path d="M {hx - 10:.0f} {hy - 20:.0f} q 8 -14 16 0 Z" fill="{comb}" stroke="{OUT}" stroke-width="3"/>'
    op = 12 * crow
    o += (f'<path d="M {hx + 20:.0f} {hy - 6:.0f} L {hx + 46:.0f} {hy - 2 - op * 0.3:.0f} L {hx + 22:.0f} {hy + 4:.0f} Z" fill="#e8b020" stroke="{OUT}" stroke-width="3"/>'
          f'<path d="M {hx + 20:.0f} {hy + 6:.0f} L {hx + 42:.0f} {hy + 8 + op:.0f} L {hx + 20:.0f} {hy + 12:.0f} Z" fill="#e8b020" stroke="{OUT}" stroke-width="3"/>'
          f'<path d="M {hx + 8:.0f} {hy + 18:.0f} q 6 20 -6 26 q -4 -14 6 -26 Z" fill="{comb}" stroke="{OUT}" stroke-width="2.5"/>'
          f'<circle cx="{hx + 6:.0f}" cy="{hy - 4:.0f}" r="5" fill="#120a06"/><circle cx="{hx + 8:.0f}" cy="{hy - 6:.0f}" r="1.6" fill="#fff"/>')
    return o + '</g>'


def spinning_wheel(x0, floor, s, ang):
    """the old spinning wheel on the floor, facing us: a low beam, two posts, the big spoked wheel (hub `hub`, radius 260*s) turned by a
    crank, a band to the spindle on a post at the left; returns (svg, crank point, spindle tip)"""
    hub = (x0, floor - 330 * s); R = 260 * s
    wood, dark, light = "#8a5a30", "#4a2e16", "#b8844a"
    o = (f'<ellipse cx="{x0 - 60 * s:.1f}" cy="{floor + 6 * s:.1f}" rx="{330 * s:.1f}" ry="{26 * s:.1f}" fill="#000" opacity="0.22"/>'
         f'<rect x="{x0 - 330 * s:.1f}" y="{floor - 40 * s:.1f}" width="{440 * s:.1f}" height="{44 * s:.1f}" rx="{8 * s:.1f}" fill="{wood}" stroke="{OUT}" stroke-width="{3 * s + 1:.1f}"/>')
    for dx in (-36, 36):
        o += f'<path d="M {x0 + dx * s:.1f} {floor - 36 * s:.1f} L {hub[0] + dx * 0.4 * s:.1f} {hub[1]:.1f}" stroke="{dark}" stroke-width="{26 * s:.1f}" stroke-linecap="round"/>'
    spx, spy = x0 - 290 * s, floor - 150 * s
    o += (f'<path d="M {spx:.1f} {floor - 38 * s:.1f} L {spx:.1f} {spy:.1f}" stroke="{dark}" stroke-width="{22 * s:.1f}" stroke-linecap="round"/>'
          f'<path d="M {spx - 80 * s:.1f} {spy:.1f} L {spx + 40 * s:.1f} {spy:.1f}" stroke="#c8b898" stroke-width="{9 * s:.1f}" stroke-linecap="round"/>'
          f'<ellipse cx="{spx - 30 * s:.1f}" cy="{spy:.1f}" rx="{22 * s:.1f}" ry="{14 * s:.1f}" fill="#efe6d0" stroke="{OUT}" stroke-width="{2 * s + 1:.1f}"/>')
    # the band from the wheel's rim to the spindle's pulley
    o += (f'<path d="M {hub[0] - R * 0.2:.1f} {hub[1] - R:.1f} L {spx + 10 * s:.1f} {spy - 8 * s:.1f} M {hub[0] - R * 0.2:.1f} {hub[1] + R:.1f} L {spx + 10 * s:.1f} {spy + 8 * s:.1f}" '
          f'stroke="#e8dcc0" stroke-width="{3 * s + 0.6:.1f}" opacity="0.8"/>')
    # the wheel: rim, spokes turning, hub, crank
    o += (f'<circle cx="{hub[0]:.1f}" cy="{hub[1]:.1f}" r="{R:.1f}" fill="none" stroke="{OUT}" stroke-width="{24 * s + 2:.1f}"/>'
          f'<circle cx="{hub[0]:.1f}" cy="{hub[1]:.1f}" r="{R:.1f}" fill="none" stroke="{wood}" stroke-width="{20 * s:.1f}"/>'
          f'<circle cx="{hub[0]:.1f}" cy="{hub[1]:.1f}" r="{R - 4 * s:.1f}" fill="none" stroke="{light}" stroke-width="{4 * s:.1f}" opacity="0.7"/>')
    for k in range(8):
        a = math.radians(ang + k * 45)
        o += (f'<path d="M {hub[0]:.1f} {hub[1]:.1f} L {hub[0] + math.cos(a) * R:.1f} {hub[1] + math.sin(a) * R:.1f}" stroke="{OUT}" stroke-width="{11 * s + 2:.1f}"/>'
              f'<path d="M {hub[0]:.1f} {hub[1]:.1f} L {hub[0] + math.cos(a) * R:.1f} {hub[1] + math.sin(a) * R:.1f}" stroke="{wood}" stroke-width="{8 * s:.1f}"/>')
    a = math.radians(ang * 1.0)
    cr = (hub[0] + math.cos(a) * 70 * s, hub[1] + math.sin(a) * 70 * s)
    o += (f'<circle cx="{hub[0]:.1f}" cy="{hub[1]:.1f}" r="{30 * s:.1f}" fill="{dark}" stroke="{OUT}" stroke-width="{3 * s + 1:.1f}"/>'
          f'<path d="M {hub[0]:.1f} {hub[1]:.1f} L {cr[0]:.1f} {cr[1]:.1f}" stroke="{dark}" stroke-width="{14 * s:.1f}" stroke-linecap="round"/>'
          f'<circle cx="{cr[0]:.1f}" cy="{cr[1]:.1f}" r="{12 * s:.1f}" fill="{light}" stroke="{OUT}" stroke-width="{2 * s + 1:.1f}"/>')
    return o, cr, (spx - 80 * s, spy)


def mother_wheel(t, x, floor, s, lines=(), seed=0, turning=1.0, wheel_dx=None, stop_at=None, **kw):
    """the mother sitting on the floor at her spinning wheel (to her left in the picture… her right hand turns the crank, her other hand draws
    the thread from the spindle); returns the svg"""
    S = MOTHER
    yn = seat_neck(S, floor, s)
    x0 = x + (wheel_dx if wheel_dx is not None else 420 * s)
    tt = t if stop_at is None else min(t, stop_at)
    ang = -tt * 1.3 * 360 * turning
    wsvg, cr, sp = spinning_wheel(x0, floor + 10 * s, s, ang)
    pull = 0.5 + 0.5 * math.sin(tt * 1.3)
    hand = (x - 260 * s - 60 * s * pull, yn + 110 * s - 70 * s * pull)
    q = dict(legs="sit", turn=0.35, gx=0.6, gy=0.3, brow=0.2, furrow=0.2, armL=neck_ik(S, x, yn, s, *cr), armR=neck_ik(S, x, yn, s, *hand, down=True),
             wind=0.0, breathe=math.sin(t * 2.0 + seed))
    q.update(kw)
    q = talk_pose(list(lines), t, seed, q)
    thread = (f'<path d="M {sp[0]:.1f} {sp[1]:.1f} L {hand[0]:.1f} {hand[1]:.1f}" stroke="#f4ecd8" stroke-width="{2.4 * s + 0.6:.1f}" opacity="0.9"/>'
              if stop_at is None and "armR" not in kw else "")
    return wsvg + at_neck(S, P(**q), t, x, yn, s) + thread


def quilt(x, yn, s, t, cover=0.0, fly=0.0, seed=0):
    """Hasan's patched red quilt over a seated sleeper whose neck is at (x, yn), scale s (in HASAN's body units): draped over his crossed
    legs, its top edge across his chest (cover 0) or pulled up over his head into a lumpy mound (cover 1); fly 0..1 pulled away to the right"""
    from chars import smooth_path
    k = HASAN["bs"] * s
    top = lerp(235, -440, cover)
    br = 4 * math.sin(t * 2.0 + seed)
    w_top = lerp(200, 150, cover)
    pts = [(-360, 650), (-350, 560), (-300, lerp(430, 120, cover)), (-w_top - 30, top + 60 + br), (-w_top * 0.5, top + 6 + br), (0, top - 4 + br),
           (w_top * 0.5, top + 4 + br), (w_top + 30, top + 56 + br), (300, lerp(420, 120, cover)), (350, 560), (370, 650)]
    d = smooth_path(pts)
    patches = "".join(f'<g transform="rotate({rot},{px},{py})"><rect x="{px - 44}" y="{py - 34}" width="88" height="68" rx="6" fill="{c}" stroke="{OUT}" stroke-width="3"/>'
                      f'<rect x="{px - 36}" y="{py - 26}" width="72" height="52" rx="4" fill="none" stroke="#f2ead6" stroke-width="2.6" stroke-dasharray="8 6" opacity="0.8"/></g>'
                      for px, py, rot, c in ((-190, 470, -8, "#c8a040"), (150, 420, 7, "#4a7a8a"), (-20, lerp(330, 80, cover), 3, "#6a8a4a")))
    folds = "".join(f'<path d="M {fx} {lerp(330, 0, cover) + 40 * abs(fx) / 300:.0f} C {fx * 0.9:.0f} 480, {fx * 1.1:.0f} 560, {fx * 1.05:.0f} 650" stroke="#5a1e22" '
                    f'stroke-width="7" fill="none" opacity="0.55"/>' for fx in (-240, -90, 90, 240))
    knees = "".join(f'<path d="M {sd * 120} 500 C {sd * 180} 470, {sd * 270} 480, {sd * 330} 540" stroke="#c86a5a" stroke-width="9" fill="none" opacity="0.45"/>'
                    for sd in (-1, 1))
    tr = f"translate({x:.1f},{yn:.1f}) scale({k:.4f})"
    if fly > 0:
        f = ease(fly)
        tr = f"translate({x + 1700 * f * s:.1f},{yn - 1100 * f * s:.1f}) rotate({50 * f:.1f}) scale({k * (1 + 0.25 * f):.4f})"
    return (f'<g transform="{tr}"><path d="{d}" fill="#9a3434" stroke="{OUT}" stroke-width="5"/>'
            f'<clipPath id="qc{seed}"><path d="{d}"/></clipPath><g clip-path="url(#qc{seed})">{folds}{knees}{patches}'
            f'<path d="M -400 600 L 400 600 L 400 700 L -400 700 Z" fill="#000" opacity="0.15"/></g>'
            f'<path d="M {-w_top - 20:.0f} {top + 56 + br:.0f} C {-w_top * 0.5:.0f} {top + 2 + br:.0f}, {w_top * 0.5:.0f} {top + br:.0f}, {w_top + 20:.0f} {top + 52 + br:.0f}" '
            f'stroke="#e8c070" stroke-width="12" fill="none" opacity="0.85"/></g>')


def hasan_seated(t, x, floor, s, lines=(), seed=0, cover=None, fly=0.0, quilt_on=True, **kw):
    """Hasan sitting on his mattress against the big cushion, the quilt over him (cover: its top edge, 0 chest .. 1 over the head)"""
    S = HASAN
    yn = seat_neck(S, floor, s)
    q = dict(legs="sit", turn=0.25, gx=0.3, gy=0.2, tilt=0.0, armL="chest", armR="chest", wind=0.0, breathe=math.sin(t * 1.6 + seed))
    q.update(kw)
    q = talk_pose(list(lines), t, seed, q)
    if "blink" in kw:
        q["blink"] = max(q["blink"], kw["blink"])
    o = at_neck(S, P(**q), t, x, yn, s)
    if quilt_on:
        o += quilt(x, yn, s, t, cover or 0.0, fly, seed)
    return o


def snore_pose(t, t0, dur=2.1):
    """mouth and breath for one snore that begins at t0 (in: 0-1.1 s, out: 1.2-2.1 s)"""
    u = t - t0
    if 0 <= u < 1.1:
        return 0.15 + 0.25 * math.sin(math.pi * u / 1.1), 1.0 * math.sin(math.pi * u / 1.1)
    if 1.2 <= u < dur:
        return 0.35 * math.sin(math.pi * (u - 1.2) / 0.9), -0.6
    return 0.12, 0.0


def div_shadow(t, x, y, s, rise=1.0, roar=0.0, eyes=1.0, lean=0.0):
    """the div as a dark shape (feet at (x, y), scale s), rising from below by (1 - rise), with two glowing yellow eyes; roar 0..1 opens the mouth"""
    q = P(turn=-0.05, gx=0.0, gy=0.2, furrow=1.2, brow=-0.3, mouth_o=roar, armL=(30 + 20 * roar, 40), armR=(30 + 20 * roar, 40), wind=0.3,
          breathe=math.sin(t * 1.4), nod=lean * 20)
    dy = (1 - ease(rise)) * 900 * s
    body = at_feet(DIV, q, t, x, y + dy, s)
    S = DIV; hs = S["hs"]; yn = y + dy - FEET * S["bs"] * s
    eyes_svg = ""
    if eyes > 0:
        for side in (-1, 1):
            ex = x + (side * 40 + 12 * -0.05) * hs * s
            ey = yn + (-178 * hs + lean * 20) * s
            eyes_svg += (f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{30 * s:.1f}" ry="{14 * s:.1f}" fill="#ffe060" opacity="{0.9 * eyes:.2f}"/>'
                         f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{80 * s:.1f}" ry="{50 * s:.1f}" fill="#ffd040" opacity="{0.25 * eyes:.2f}" filter="url(#eyeglow)"/>')
    return ('<defs><filter id="silf" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" '
            'values="0 0 0 0 0.02  0 0 0 0 0.025  0 0 0 0 0.05  0 0 0 1 0"/></filter>'
            '<filter id="eyeglow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="10"/></filter></defs>'
            f'<g filter="url(#silf)">{body}</g>{eyes_svg}')


def sweat(x, yn, s, t, n=3):
    """comic drops of fright flying off a bald head (Hasan: neck at (x, yn), scale s)"""
    o = ""
    for k in range(n):
        u = (t * 0.9 + k / n) % 1.0
        side = 1 if k % 2 == 0 else -1
        bx = x + side * (120 + 160 * u) * s; by = yn - (330 - 120 * u + 200 * u * u) * s
        op = min(1.0, u * 5) * (1 - u)
        o += (f'<path d="M {bx:.1f} {by - 22 * s:.1f} C {bx + 12 * s:.1f} {by - 4 * s:.1f}, {bx + 12 * s:.1f} {by + 12 * s:.1f}, {bx:.1f} {by + 12 * s:.1f} '
              f'C {bx - 12 * s:.1f} {by + 12 * s:.1f}, {bx - 12 * s:.1f} {by - 4 * s:.1f}, {bx:.1f} {by - 22 * s:.1f} Z" fill="#bfe6ff" stroke="#1b0f0a" '
              f'stroke-width="{2 * s + 0.5:.1f}" opacity="{op:.2f}"/>')
    return o


class Leaves:
    """leaves shaken loose from the canopy, falling and turning (screen space); start times `hits`"""
    def __init__(self, hits, n=26, seed=0, cols=((60, 90, 50), (90, 110, 50), (120, 100, 40))):
        r = np.random.default_rng(seed)
        self.p = [(r.uniform(0, W), r.uniform(150, 450), r.uniform(80, 160), r.uniform(0, 6.3), r.integers(0, len(cols)), r.choice(hits) + r.uniform(0, 0.4))
                  for _ in range(n)]
        self.cols = cols

    def __call__(self, im, t):
        d = ImageDraw.Draw(im, "RGBA")
        for x, y, v, ph, ci, t0 in self.p:
            u = t - t0
            if u < 0:
                continue
            yy = y + v * u; xx = x + 40 * math.sin(u * 2.4 + ph)
            if yy > H:
                continue
            w = 14 * abs(math.cos(u * 4 + ph)) + 3
            col = self.cols[ci] + (int(220 * min(1.0, u * 3)),)
            d.ellipse((xx - w, yy - 6, xx + w, yy + 6), fill=col)


def soft_dark(k_fn, col=(6, 8, 10)):
    """a shadow falling over the frame from the right (the div coming near): k_fn(t) 0..1"""
    def f(im, t):
        k = k_fn(t)
        if k <= 0:
            return
        g = np.clip((np.arange(W, dtype=np.float32) - 1080 * (1 - k)) / 500, 0, 1) * 0.65 * k
        a = (np.broadcast_to(g, (H, W)) * 255).astype(np.uint8)
        layer = Image.new("RGBA", (W, H), col + (0,)); layer.putalpha(Image.fromarray(a))
        im.alpha_composite(layer)
    return f


# ================================================================ S1 hook (0-7): the giant shadow in the dark forest; Hasan with the egg
def s1():
    durA = AU.HOOK_B
    fgn = forest_fg("night")
    camA = shake(cam_push(1.0, 1.06, 560, 900, durA), (0.1, 0.6, 1.2), amp=10)

    def midA(t):
        rise = ease(t / 1.6); roar = max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - 0.45) / 1.9)))) * 0.9
        return div_shadow(t, 560, 1640, 0.74, rise=rise, roar=roar, eyes=ease((t - 0.3) / 0.4), lean=0.4 * roar)
    A = Shot(durA, forest("night"), midA, fg=fgn, cam=camA, light=dict(rim=(0, 0)), grade="night", bloom=0.8, fade_in=0.3,
             fx=[Motes(30, 11, (200, 220, 255), (0, 300, W, 1400), (-6, -3), amax=60)])

    durB = AU.S["s2"] - AU.HOOK_B
    LB = L(AU.HOOK_B, "p1s1a")
    yn = 1010; s = 1.2

    def midB(t):
        r = random.Random(int(t * 30))
        jit = 3.0 * math.sin(t * 41) + 2.0 * math.sin(t * 57)
        egg = (540 + 330 + jit * 1.5, yn - 60 + jit)
        q = tp(LB, t, 11, turn=0.15, gx=0.7, gy=-0.6, brow=1.0, furrow=-0.6, tilt=1.5 * math.sin(t * 37),
               armL=neck_ik(HASAN, 540, yn, s, *egg, down=True), propL="egg", armR="chest", wind=0.2)
        return at_neck(HASAN, q, t, 540 + jit * 0.6, yn, s) + sweat(540 + jit * 0.6, yn, s, t)
    B = Shot(durB, forest("night", blur=8), midB, cam=cam_push(1.0, 1.05, 560, 860, durB), light=NIGHT_L, grade="night", bloom=0.6, fade_out=0.5)
    return [A, B]


# ================================================================ S2 title (7.0-11.6): the village in the morning, the rooster
def s2():
    dur = AU.S["s3"] - AU.S["s2"]

    def mid(t):
        crow = ease((t - 0.4) / 0.25) * (1 - ease((t - 1.6) / 0.3))
        return (smoke(340, 450, t + 3, 0.9, 0.4, seed=1) + fowl(860, 1318, 0.42, t, crow=crow) + birds(t, 760, 470, n=4, s=0.8, dx=-40, dy=-10))
    return [Shot(dur, village(), mid, cam=cam_push(1.0, 1.06, 560, 1000, dur), light=MORNING, bg_par=1.0, grade="warm", bloom=0.6,
                 fade_in=0.4, fade_out=0.5, sun=(1000, 400, 900, (0.10, 0.07, 0.03)))]


# ================================================================ S3 the lazy boy by the oven (11.6-47.3)
HX, HFL, HS = 405, 1300, 0.48         # Hasan on his mattress in the wide shot (x, floor, scale)
MX, MFL, MS = 730, 1335, 0.44         # the mother at her wheel in the wide shot (the wheel at her left in the picture… x + 400*s)
LIFTK = (1.13, 1.18)


def hut_wide(t, cam_dur, pal, hasan_kw=None, mother_kw=None, mother=True, hasan=True, extra=""):
    o = smoke(205, 930, t, 0.8, 0.35, seed=3, col="#e8dcd0", drift=20)
    if hasan:
        o += hasan_seated(t, HX, HFL, HS, seed=21, **(hasan_kw or {}))
    if mother:
        o += mother_wheel(t, MX, MFL, MS, seed=22, wheel_dx=400 * MS, **(mother_kw or {}))
    return o + extra


def oven_glow(cam):
    return Glow(lambda t: cam_xy(cam, t, 205, 1150), 150, (255, 150, 70), 0.35)


def s3():
    # A: the hut, wide: the mother spinning, Hasan asleep by the oven (narration: "Once upon a time…")
    durA = AU.ASLEEP - AU.WIDE
    camA = cam_push(LIFTK[0], LIFTK[1], 540, LIFT, durA)

    def midA(t):
        so, br = snore_pose(t + AU.WIDE, AU.ASLEEP + 0.1 - 2.2)
        return hut_wide(t, durA, "day", hasan_kw=dict(blink=1.0, tilt=-10, mouth_o=0.1, nod=6))
    A = Shot(durA, hut("day"), midA, cam=camA, bg_par=1.0, light=OVEN, grade="warm", bloom=0.6, fade_in=0.5,
             fx=[oven_glow(camA), Motes(40, 31, (255, 236, 190), (420, 450, 900, 1300), (-10, 14), amax=90)])

    # B: Hasan close, asleep, snoring; his head gleams on "Bald Hasan"; Zs float up (narration)
    durB = AU.SPIN - AU.ASLEEP
    xB, flB, sB = 540, 1640, 1.15
    ynB = seat_neck(HASAN, flB, sB)

    def midB(t):
        T = t + AU.ASLEEP
        mo, br = 0.1, 0.0
        for t0 in (AU.ASLEEP + 0.1, AU.ASLEEP + 6.6):
            if t0 <= T < t0 + 2.2:
                mo, br = snore_pose(T, t0)
        g = max(0.0, 1 - abs(T - AU.GLEAM) / 0.35)
        o = hasan_seated(t, xB, flB, sB, seed=23, blink=1.0, tilt=-12, mouth_o=mo, nod=8 - 6 * br, shine=g, smile=0.25)
        return o + zs(xB + 150, ynB - 380, t, 1.1, 0.9)
    B = Shot(durB, hut("day", blur=7), midB, cam=cam_push(1.0, 1.05, 540, 820, durB), light=OVEN_CLOSE, grade="warm", bloom=0.6,
             sun=(0, 1100, 800, (0.12, 0.06, 0.02)))

    # C: the mother close at her wheel: "Hasan! The sun is up! Get up and do some work!"
    durC = AU.EXCUSE - AU.SPIN
    LC = L(AU.SPIN, "p1s3d")

    def midC(t):
        return mother_wheel(t, 470, 1600, 1.1, LC, seed=24, wheel_dx=560, turn=0.2, gx=-0.9, gy=0.1, brow=0.6, furrow=0.7)
    C = Shot(durC, hut("day", blur=7), midC, cam=cam_push(1.0, 1.04, 520, 800, durC), light=WINDOW_CLOSE, grade="warm", bloom=0.5)

    # D: Hasan close, eyes shut, smiling: "The sun gets up early, Mother. That's his job." "My job is to keep the oven warm."
    durD = AU.SCOLD - AU.EXCUSE
    LD = L(AU.EXCUSE, "p1s3e", "p1s3f")

    def midD(t):
        lift_ = ease((t - 0.3) / 0.4) * (1 - ease((t - 2.8) / 0.4))
        arm = (lerp(16, 60, lift_), lerp(136, 70, lift_))
        return hasan_seated(t, xB, flB, sB, LD, seed=25, blink=1.0, tilt=-8, smile=0.7, brow=0.4, armL=arm, nod=4)
    D = Shot(durD, hut("day", blur=7), midD, cam=cam_push(1.0, 1.04, 540, 820, durD), light=OVEN_CLOSE, grade="warm", bloom=0.6,
             sun=(0, 1100, 800, (0.12, 0.06, 0.02)))

    # E: the mother close, the wheel stopped, pointing: "The oven keeps YOU warm, you lazy boy!" "I spin thread all day to buy our bread."
    durE = AU.TURN_OVER - AU.SCOLD
    LE = L(AU.SCOLD, "p1s3g", "p1s3h")

    def midE(t):
        pt = ease((t + 0.0) / 0.3) * (1 - ease((t - 2.4) / 0.4))
        sad = ease((t - 2.6) / 0.6)
        return mother_wheel(t, 470, 1600, 1.1, LE, seed=26, wheel_dx=560, stop_at=0.0, turn=-0.25 + 0.4 * sad * 0.0, gx=-0.9, gy=0.0,
                            brow=0.2 - 0.4 * sad, furrow=1.0 - 0.6 * sad, sad=0.3 * sad,
                            armR=("point" if pt > 0.5 else (lerp(10, 82, pt), lerp(18, 0, pt))))
    E = Shot(durE, hut("day", blur=7), midE, cam=cam_push(1.0, 1.05, 520, 800, durE), light=WINDOW_CLOSE, grade="warm", bloom=0.5)

    # F: the two of them: "I know. Whirr, whirr… That sound helps me sleep." — he pulls the quilt over his head; she throws up her hands
    durF = AU.DAYS - AU.TURN_OVER
    LF = L(AU.TURN_OVER, "p1s3i")
    camF = cam_push(1.2, 1.26, 560, LIFT, durF)

    def midF(t):
        cov = ease((t - 4.0) / 0.6)
        yawn = max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - 3.3) / 0.8))))
        hq = dict(blink=1.0, tilt=-10 + 8 * cov, smile=0.5 * (1 - cov), cover=cov, mouth_o=0.9 * yawn, nod=4)
        up = ease((t - 4.3) / 0.35)
        mq = dict(turn=-0.3, gx=-0.9, gy=0.1, brow=0.8 * up, furrow=0.5 - 1.0 * up, mouth_o=0.4 * up,
                  armR=("raise" if up > 0.5 else None), armL=("raise" if up > 0.5 else None))
        mq = {k: v for k, v in mq.items() if v is not None}
        o = smoke(205, 930, t, 0.8, 0.35, seed=3, col="#e8dcd0", drift=20)
        o += hasan_seated(t, HX, HFL, HS, LF, seed=27, **hq)
        o += mother_wheel(t, MX, MFL, MS, seed=28, wheel_dx=400 * MS, stop_at=0.0, **mq)
        if t > 4.6:
            o += zs(HX + 70, seat_neck(HASAN, HFL, HS) - 200, t, 0.55, ease((t - 4.6) / 0.4))
        return o
    F = Shot(durF, hut("day"), midF, cam=camF, bg_par=1.0, light=OVEN, grade="warm", bloom=0.6, fade_out=0.5, fx=[oven_glow(camF)])
    return [A, B, C, D, E, F]


# ================================================================ S4 every day an excuse (47.3-70.3)
def s4():
    # A: the evening: the mother carries a heavy jug across the room past him; he sleeps (narration)
    durA = AU.WATER - AU.DAYS
    camA = cam_push(LIFTK[0], LIFTK[1] + 0.02, 540, LIFT, durA)

    def midA(t):
        u = ease(t / (durA - 0.6))
        x = lerp(930, 720, u)
        q = P(legs="walk" if u < 1 else "stand", phase=t * 4.4, turn=-0.35, gx=-0.8, gy=0.3, nod=10, brow=-0.2, furrow=0.6, sad=0.3,
              armL="hold_bread", armR="hold_bread", propL=("jug", 0), wind=0.0, blink=blink_at(t, 41))
        o = smoke(205, 930, t, 0.8, 0.35, seed=3, col="#e8dcd0", drift=20)
        o += hasan_seated(t, HX, HFL, HS, seed=42, blink=1.0, tilt=-12, mouth_o=0.15, nod=6)
        o += at_feet(MOTHER, q, t, x, 1360, 0.46)
        return o + zs(HX + 70, seat_neck(HASAN, HFL, HS) - 200, t, 0.5, 0.8)
    A = Shot(durA, hut("dusk"), midA, cam=camA, bg_par=1.0, light=DUSK_L, grade="warm", bloom=0.6, fade_in=0.4, fx=[oven_glow(camA)])

    # the two-shot of the excuses: Hasan at the left on his mattress, the mother standing at the right
    xH, flH, sH = TWO_H
    xM, yM, sM = TWO_M
    camT = lambda d: cam_push(TWO_K[0], TWO_K[1], 560, LIFT, d)

    def two(t, hkw, mkw, lines_h=(), lines_m=(), seed=0, mprop=None, mprop_arm="armL"):
        mq = dict(turn=-0.35, gx=-0.8, gy=0.3, brow=0.3, furrow=0.6, armL="relaxed", armR="relaxed", wind=0.0)
        mq.update(mkw)
        if mprop:
            mq["propL" if mprop_arm == "armL" else "propR"] = mprop
        mq = talk_pose(list(lines_m), t, seed + 1, mq)
        o = hasan_seated(t, xH, flH, sH, lines_h, seed=seed, **hkw)
        return o + at_feet(MOTHER, P(**mq), t, xM, yM, sM)

    # B: the water: "Hasan, bring some water from the river!" — "The river is too far. Tell it to come here!"
    durB = AU.WOOD - AU.WATER
    LBm = L(AU.WATER, "p1s4b"); LBh = L(AU.WATER, "p1s4c")

    def midB(t):
        wave_ = ease((t - 2.5) / 0.3) * (1 - ease((t - 4.6) / 0.4))
        arm = (lerp(16, 34 + 8 * math.sin(t * 10), wave_), lerp(136, 150, wave_))
        hk_ = dict(blink=1.0 if t < 2.4 else 0.85, tilt=-10, smile=0.6 * ease((t - 2.4) / 0.3), brow=0.3, armL=arm, openL=wave_ > 0.5)
        return two(t, hk_, dict(armL="hold_bread", armR="hold_bread"), LBh, LBm, seed=43, mprop=("jug", 0))
    B = Shot(durB, hut("day", blur=5), midB, cam=camT(durB), bg_par=1.0, light=OVEN_CLOSE, grade="warm", bloom=0.5, sun=(0, 1100, 800, (0.10, 0.05, 0.02)))

    # C: the wood: "Then bring some wood from the forest!" — he pats his shiny bald head: "In this cold? My head is bald, Mother! It will freeze!"
    durC = AU.WHATCAN - AU.WOOD
    LCm = L(AU.WOOD, "p1s4d"); LCh = L(AU.WOOD, "p1s4e")
    tp_ = AU.PAT - AU.WOOD

    def midC(t):
        pat = ease((t - (tp_ - 0.5)) / 0.4) * (1 - ease((t - (tp_ + 1.8)) / 0.4))
        tap = 12 * max(0.0, math.sin((t - tp_) * 14)) if tp_ <= t < tp_ + 0.6 else 0
        target = ("ik", 70, -330 - tap, "down")
        hk_ = dict(blink=0.0, tilt=-4, gx=0.6, gy=-0.2, brow=0.7, furrow=-0.3, smile=0.3, shine=max(0.0, 1 - abs(t - tp_ - 0.15) / 0.35),
                   armL=target if pat > 0.5 else (lerp(16, 120, pat), lerp(136, 100, pat)))
        return two(t, hk_, dict(armL="relaxed", armR="relaxed"), LCh, LCm, seed=44, mprop=("basket", 0))
    C = Shot(durC, hut("day", blur=5), midC, cam=camT(durC), bg_par=1.0, light=OVEN_CLOSE, grade="warm", bloom=0.5, sun=(0, 1100, 800, (0.10, 0.05, 0.02)))

    # D: "Then what CAN you do?" — "I can eat… and I can sleep. I'm very good at both!" — the mother sighs
    durD = AU.COLD - AU.WHATCAN
    LDm = L(AU.WHATCAN, "p1s4f"); LDh = L(AU.WHATCAN, "p1s4g")

    def midD(t):
        finger = ease((t - 1.6) / 0.3)
        sigh = ease((t - 5.1) / 0.5)
        hk_ = dict(blink=0.0, tilt=-3, gx=0.6, gy=-0.1, brow=0.6, furrow=-0.2, smile=0.8 * finger, armL=("raise" if finger > 0.5 else "chest"))
        mk = dict(armL="hip", armR="hip", brow=0.8 - 1.2 * sigh, furrow=0.6 + 0.4 * sigh, sad=0.4 * sigh, blink=sigh * 0.95, nod=12 * sigh)
        return two(t, hk_, mk, LDh, LDm, seed=45)
    D = Shot(durD, hut("day", blur=5), midD, cam=camT(durD), bg_par=1.0, light=OVEN_CLOSE, grade="warm", bloom=0.5, fade_out=0.5,
             sun=(0, 1100, 800, (0.10, 0.05, 0.02)))
    return [A, B, C, D]


# ================================================================ S5 one cold morning (70.3-97.0)
def s5():
    # A: a frosty morning: the mother gets up from her wheel and marches to him (narration)
    durA = AU.BLANKET - AU.COLD
    camA = cam_push(LIFTK[0], LIFTK[1] + 0.02, 540, LIFT, durA)

    def midA(t):
        up = ease((t - 0.75) / 0.5)
        u = ease((t - 1.3) / (durA - 1.5))
        o = smoke(205, 930, t, 0.8, 0.2, seed=3, col="#d8dce0", drift=20)
        o += hasan_seated(t, HX, HFL, HS, seed=51, blink=1.0, tilt=-12, mouth_o=0.15, nod=6)
        if t < 0.75:
            o += mother_wheel(t, MX, MFL, MS, seed=52, wheel_dx=400 * MS, stop_at=0.6, brow=-0.3, furrow=0.9)
        else:
            o += spinning_wheel(MX + 400 * MS, MFL + 10 * MS, MS, -0.6 * 1.3 * 360)[0]
            q = P(legs="walk" if 0 < u < 1 else "stand", phase=t * 5.0, turn=-0.4, gx=-0.9, gy=0.2, brow=-0.3, furrow=1.0, armL="relaxed",
                  armR="relaxed", wind=0.0, blink=blink_at(t, 53))
            if up < 1:                                                        # she gets up from the floor
                o += rising(MOTHER, q, t, MX, lerp(MFL, 1350, up), lerp(MS, 0.46, up), up)
            else:
                o += at_feet(MOTHER, q, t, lerp(MX, 600, u), lerp(1350, 1360, u), 0.46)
        return o
    A = Shot(durA, hut("cold"), midA, cam=camA, bg_par=1.0, light=COLD_L, grade="night", bloom=0.5, fade_in=0.4,
             fx=[Glow(lambda t: cam_xy(camA, t, 205, 1150), 120, (255, 140, 60), 0.2)])

    # B: she pulls the quilt off: "Enough! Get up, Hasan!" — he curls up shivering: "Mother! My blanket! It's freezing!"
    durB = AU.BUNDLE - AU.BLANKET
    LBm = L(AU.BLANKET, "p1s5b"); LBh = L(AU.BLANKET, "p1s5c")
    tp_ = AU.PULL - AU.BLANKET
    xH, flH, sH = TWO_H
    xM, yM, sM = TWO_M

    def midB(t):
        fly = ease((t - tp_) / 0.5)
        awake = ease((t - tp_ - 0.2) / 0.25)
        shiver = 4 * math.sin(t * 45) * awake
        hk_ = dict(blink=1.0 - awake, tilt=-10 * (1 - awake) + shiver * 0.5, gx=0.7, gy=0.0, brow=1.0 * awake, furrow=-0.4 * awake,
                   sad=0.3 * awake, armL="chest", armR="chest", nod=6 * (1 - awake))
        o = hasan_seated(t, xH + shiver, flH, sH, LBh, seed=54, fly=fly, **hk_)
        grab = ease((t - (tp_ - 0.5)) / 0.4)
        yank = ease((t - tp_) / 0.3) * (1 - ease((t - tp_ - 1.2) / 0.5))
        mq = dict(turn=-0.35, gx=-0.8, gy=0.4 - 0.4 * yank, brow=-0.2, furrow=1.0, wind=0.0,
                  armR=(lerp(lerp(10, 55, grab), 150, yank), lerp(lerp(18, 20, grab), -20, yank)),
                  armL=(lerp(lerp(10, 30, grab), 130, yank), lerp(lerp(18, 60, grab), 10, yank)))
        mq = talk_pose(LBm, t, 55, mq)
        return o + at_feet(MOTHER, P(**mq), t, xM, yM, sM)
    B = Shot(durB, hut("cold", blur=5), midB, cam=cam_push(TWO_K[0], TWO_K[1], 560, LIFT, durB), bg_par=1.0, light=COLD_L, grade="night", bloom=0.5)

    # C1: the bundle: the red cloth on the kilim, the bread, the egg and the cheese put in (her words), the corners tied
    durC1 = 4.6
    def midC1(t):
        T = t + AU.BUNDLE
        o = ('<ellipse cx="540" cy="760" rx="380" ry="140" fill="#000" opacity="0.18"/>'
             '<path d="M 200 740 L 540 560 L 880 740 L 540 920 Z" fill="#b8322a" stroke="#1b0f0a" stroke-width="6"/>')
        o += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#f2e2c0" opacity="0.9"/>' for x, y in
                     ((300, 740), (380, 690), (460, 650), (540, 620), (620, 650), (700, 690), (780, 740), (380, 790), (460, 830), (540, 860), (620, 830),
                      (700, 790), (540, 740)))
        drop = lambda t0: (1 - ease((T - t0) / 0.25)) * -120
        if T > 79.95:
            o += (f'<g transform="translate(0,{drop(79.95):.1f})"><ellipse cx="500" cy="720" rx="150" ry="62" fill="#d39a52" stroke="#1b0f0a" stroke-width="5"/>'
                  '<path d="M 400 704 C 460 680, 540 680, 600 704" stroke="#9a6a30" stroke-width="6" fill="none"/>'
                  '<ellipse cx="520" cy="700" rx="70" ry="16" fill="#f2c27a" opacity="0.7"/></g>')
        if T > 81.45:
            o += (f'<g transform="translate(0,{drop(81.45):.1f})"><ellipse cx="660" cy="700" rx="40" ry="50" fill="#f6f0e2" stroke="#1b0f0a" stroke-width="5"/>'
                  '<ellipse cx="646" cy="684" rx="11" ry="17" fill="#ffffff"/></g>')
        if T > 82.35:
            o += (f'<g transform="translate(0,{drop(82.35):.1f})"><path d="M 560 790 L 680 776 L 696 830 L 572 846 Z" fill="#f4efdc" stroke="#1b0f0a" stroke-width="5"/>'
                  '<path d="M 680 776 L 696 830 L 708 812 L 694 760 Z" fill="#d8d0b4" stroke="#1b0f0a" stroke-width="4"/>'
                  '<circle cx="600" cy="812" r="6" fill="#d8d0b4"/><circle cx="640" cy="800" r="5" fill="#d8d0b4"/></g>')
        return o
    C1 = Shot(durC1, hk("rug_close", rug_close), midC1, cam=cam_push(1.0, 1.06, 540, 740, durC1), light=dict(rim=(0, 0)), grade="warm", bloom=0.4)

    # C2: Hasan sitting up with the bundle, delighted: "Breakfast? Oh, thank you, Mother!" — "It's not breakfast. It's for the road. Go and find work!"
    durC2 = AU.OUT - AU.BUNDLE - durC1
    t0C2 = AU.BUNDLE + durC1
    LCh = L(t0C2, "p1s5e"); LCm = L(t0C2, "p1s5f")

    def midC2(t):
        point = ease((t - 4.4) / 0.3)
        hk_ = dict(blink=0.0, tilt=-2, gx=0.7, gy=0.0, brow=0.8, furrow=-0.4, smile=0.9 * (1 - ease((t - 2.4) / 0.5)) + 0.1, sad=0.3 * ease((t - 2.6) / 0.5),
                   armL=("ik", 230, 120, "auto"), propL="bundle", armR="chest", quilt_on=False)
        o = hasan_seated(t, TWO_H[0], TWO_H[1], TWO_H[2], LCh, seed=56, **hk_)
        mq = dict(turn=-0.35 + 0.6 * point, gx=-0.8 + 1.4 * point, gy=0.2, brow=-0.1, furrow=0.8, wind=0.0, armL=("point" if point > 0.5 else "hip"),
                  armR="hip")
        mq = talk_pose(LCm, t, 57, mq)
        return o + at_feet(MOTHER, P(**mq), t, TWO_M[0], TWO_M[1], TWO_M[2])
    C2 = Shot(durC2, hut("cold", blur=5), midC2, cam=cam_push(TWO_K[0], TWO_K[1], 560, LIFT, durC2), bg_par=1.0, light=COLD_L, grade="night", bloom=0.5,
              fade_out=0.3)

    # D: outside: the door flies open, Hasan stumbles out with his bundle; the mother in the doorway: "And don't come back with empty hands!"; slam
    durD = AU.ALONE - AU.OUT
    LD = L(AU.OUT, "p1s5g")
    x0, y0, x1, y1 = hbg.V_DOOR
    camD = cam_push(1.3, 1.34, 300, LIFT - 300, durD)
    ts_ = AU.SLAM_T - AU.OUT

    def midD(t):
        k = ease(t / 0.22) if t < ts_ else 1 - ease((t - ts_) / 0.12)
        o = ""
        if t < ts_ + 0.1:
            mq = talk_pose(LD, t, 58, dict(turn=0.3, gx=0.7, gy=0.2, brow=-0.2, furrow=1.0, wind=0.0, armL="point", armR="hip"))
            o += at_feet(MOTHER, P(**mq), t, 250, 1402, 0.33)
        o += hbg.door_svg(x0, y0, x1, y1, k)
        u = ease(t / 0.9)
        stumble = max(0.0, 1 - t / 1.2)
        q = P(legs="walk" if t < 1.0 else "stand", phase=t * 9, turn=0.5 - 0.9 * ease((t - 1.2) / 0.4), gx=0.8 - 1.6 * ease((t - 1.2) / 0.4), gy=0.0,
              brow=0.9, furrow=-0.5, mouth_o=0.4 * stumble, armL=(120 * stumble + 20, -20 * stumble), armR=("ik", -60, 300), propR="bundle",
              tilt=-12 * stumble, wind=0.3, blink=blink_at(t, 59))
        o += at_feet(HASAN, q, t, lerp(250, 470, u), lerp(1402, 1436, u), 0.33)
        return o
    D = Shot(durD, village(door_open=True), midD, cam=shake(camD, (ts_,), amp=8), bg_par=1.0, light=MORNING, grade="warm", bloom=0.5)

    # E: Hasan alone in the lane with his bundle, a hen pecking near him: "Empty hands? But… where do I go?"
    durE = AU.ROAD - AU.ALONE
    LE = L(AU.ALONE, "p1s5h")
    camE = cam_push(1.3, 1.36, 420, LIFT - 300, durE)

    def midE(t):
        shrug = ease((t - 1.0) / 0.3) * (1 - ease((t - 2.6) / 0.4))
        q = tp(LE, t, 60, turn=-0.1 + 0.3 * math.sin(t * 1.2), gx=-0.6 + 1.0 * ease((t - 1.6) / 0.4), gy=-0.1, brow=0.8, furrow=-0.5, sad=0.4,
               armL=(lerp(10, 60, shrug), lerp(18, -20, shrug)), armR=("ik", -60, 300), propR="bundle", wind=0.3)
        peck = max(0.0, math.sin(t * 5.0)) ** 3
        return fowl(640, 1446, 0.34, t, peck=peck, hen=True, flip=True) + at_feet(HASAN, q, t, 470, 1436, 0.33)
    E = Shot(durE, village(), midE, cam=camE, bg_par=1.0, light=MORNING, grade="warm", bloom=0.5, fade_out=0.4)
    return [A, B, C1, C2, D, E]


def rug_close():
    """the kilim from close above in the cold morning light (for the bundle insert)"""
    from bgs import FILTERS
    s = '<defs>' + FILTERS + '</defs><rect width="1080" height="1920" fill="#7a2a22"/>'
    s += '<rect x="40" y="120" width="1000" height="1360" fill="none" stroke="#d8a64a" stroke-width="22"/>'
    s += '<rect x="110" y="190" width="860" height="1220" fill="#2a3a5a" opacity="0.8"/>'
    r = random.Random(5)
    for k in range(9):
        for j in range(6):
            x, y = 170 + j * 150, 250 + k * 135
            s += f'<path d="M {x} {y - 30} L {x + 30} {y} L {x} {y + 30} L {x - 30} {y} Z" fill="#d8a64a" opacity="0.35"/>'
    s += '<rect width="1080" height="1920" fill="#3a5a8a" opacity="0.12"/>'
    s += '<rect x="0" y="1480" width="1080" height="440" fill="#5a3a24"/>'
    return svg_render(s)


# ================================================================ S6 the road, the dark forest, the div (97.0-120.0, end card 114.6)
def s6():
    # A: down the lane towards the far forest (narration)
    durA = AU.FOREST - AU.ROAD
    camA = cam_push(1.0, 1.06, 640, 1100, durA)

    def midA(t):
        u = lerp(0.04, 0.42, t / durA)
        x, y, sc = hbg.lane_at(u)
        q = P(legs="walk", phase=t * 6.0, turn=-0.4, gx=-0.6, gy=-0.3, armR=("ik", -60, 300), propR="bundle", armL="relaxed", wind=0.3)
        return at_feet(HASAN, q, t, x, y, sc, flip=True)
    A = Shot(durA, village(), midA, cam=camA, light=MORNING, grade="warm", bloom=0.5, fade_out=0.6)

    fgd = forest_fg("dusk")
    # B: the dark forest: Hasan trudging along the path towards us, tired: "My feet hurt… my stomach is empty… and this forest is so dark."
    durB = AU.BOOMS - AU.FOREST
    LB = L(AU.FOREST, "p1s6b")

    def midB(t):
        u = lerp(0.50, 0.30, t / durB)
        x, y, sc = hbg.path_at(u)
        q = tp(LB, t, 61, legs="walk", phase=t * 4.4, turn=-0.1, gx=-0.3, gy=0.3, nod=10, brow=0.5, furrow=-0.2, sad=0.5,
               armR=("ik", -40, 330), propR="bundle", armL="relaxed", wind=0.3)
        return at_feet(HASAN, q, t, x, y, sc * 1.1)
    B = Shot(durB, forest("dusk"), midB, fg=fgd, cam=cam_push(1.08, 1.14, 560, LIFT, durB), bg_par=1.0, light=FOREST_L, grade="night", bloom=0.6,
             fade_in=0.6, fx=[Motes(30, 61, (230, 230, 170), (0, 300, W, 1400), (8, 4), amax=70)])

    # C: three giant footsteps: the trees shake, leaves fall, birds fly up, Hasan freezes: "W-who's there?" — a huge shadow comes over
    durC = AU.DIV_OUT - AU.BOOMS
    LC = L(AU.BOOMS, "p1s6c")
    hits = [h - AU.BOOMS for h in AU.STEPS3]
    x, y, sc = hbg.path_at(0.30)
    camC = shake(cam_push(1.25, 1.4, x, y - 560 * sc * 1.1, durC), hits, amp=16)

    def midC(t):
        fear = ease((t - hits[0]) / 0.2)
        look = math.sin(t * 2.4) if t < 2.2 else -0.8
        jit = 2.5 * math.sin(t * 43) * fear
        q = tp(LC, t, 62, turn=0.3 * look, gx=0.9 * look, gy=-0.3, brow=1.0 * fear, furrow=-0.5 * fear, sad=0.3 * fear, armR=("ik", -40, 300),
               propR="bundle", armL="chest", tilt=jit, wind=0.3)
        o = at_feet(HASAN, q, t, x + jit, y, sc * 1.1)
        if fear > 0.5:
            o += sweat(x + jit, y - FEET * HASAN["bs"] * sc * 1.1, sc * 1.1, t)
        o += birds(t - hits[0], 600, 420, n=7, s=1.0, dx=-140, dy=-160, seed=3) if t > hits[0] else ""
        return o
    C = Shot(durC, forest("dusk"), midC, fg=fgd, cam=camC, bg_par=1.0, light=FOREST_L, grade="night", bloom=0.6,
             fx=[Leaves(hits, 34, 63), soft_dark(lambda t: 0.8 * ease((t - (durC - 0.9)) / 0.8))])

    # D: the div steps out from behind the great tree and towers over us: "WHO WALKS IN MY FOREST?"
    durD = AU.GULP - AU.DIV_OUT
    LD = L(AU.DIV_OUT, "p1s6d")
    camD = shake(cam_push(1.0, 1.04, 540, 700, durD), (0.2,), amp=18)

    def midD(t):
        u = ease(t / 0.9)
        lean = ease((t - 0.5) / 0.4)
        q = tp(LD, t, 64, legs="walk" if t < 0.9 else "stand", phase=t * 3.5, turn=-0.35 + 0.3 * lean, gx=-0.4 + 0.4 * lean, gy=0.5, furrow=1.3,
               brow=-0.4, armR=("ik", -300, 120), propR=("club", -10), armL=(30 + 20 * lean, 50), wind=0.4, nod=14 * lean)
        q["mouth_o"] = max(q["mouth_o"], 0.25 * lean)
        return at_feet(DIV, q, t, lerp(1010, 620, u), 1840, lerp(0.78, 0.86, lean))
    D = Shot(durD, forest("dusk"), midD, fg=fgd, cam=camD, light=FOREST_L, grade="night", bloom=0.6)

    # E: Hasan close: he gulps, trembling; the div's shadow over him (the end card comes on this picture)
    durE = AU.TOTAL - AU.GULP

    def midE(t):
        gulp = max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - 0.4) / 0.35))))
        jit = 2.4 * math.sin(t * 41) + 1.6 * math.sin(t * 59)
        q = P(turn=0.2, gx=0.7, gy=-0.9, brow=1.0, furrow=-0.6, sad=0.2, mouth_o=0.0, mouth_w=0.6 + 0.3 * gulp, nod=-6 - 6 * gulp, tilt=jit * 0.6,
              armL="chest", armR=("ik", -40, 300), propR="bundle", wind=0.3, blink=blink_at(t, 65) if t > 1.2 else 0.0, breathe=math.sin(t * 6))
        return at_neck(HASAN, q, t, 520 + jit * 0.5, 1030, 1.2) + sweat(520 + jit * 0.5, 1030, 1.2, t)
    E = Shot(durE, forest("dusk", blur=8), midE, cam=cam_push(1.0, 1.06, 540, 820, durE), light=FOREST_L, grade="night", bloom=0.5, fade_out=0.8,
             fx=[soft_dark(lambda t: 0.85)])
    return [A, B, C, D, E]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
