"""Part 6 · Farhad — 2D cartoon. Timing matches khosrow/p06_audio.py
(scene starts s1 0, s2 6.0, s3 10.6, s4 51.8, s5 77.6, s6 105.0; end card 126.0; total 131.2).
New here: Farhad seen for the first time (cast FARHAD: very tall and broad), Shirin's hall with the silk curtain (kbg.curtain_hall: her
shadow falls on the glowing silk, drawn by curtain_shadow()), the rocky hill where he cuts the milk channel (kbg.channel_hills, tall: lift the
view with py < 0 and bg_par 1.0 to see the pool), its pasture on top (kbg.plateau), the channel close (kbg.channel_close) and the flagstones
by the pool (kbg.paving_close). The channel, its head basin, the pool and the running milk are drawn here (channel_svg, basin_svg,
pool_svg) so they can be cut and filled. Shirin's earrings are the prop "earrings" (chars.py). Nothing sad is shown: Farhad walks away into
the hills and is seen alone on the hilltop at dusk, in the wind."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, horse, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, rider, lw_for, Glow, glow_img
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, seated, hand_at, feet_ik, birds, walk_shadow, SoftLight, swing, Sparks, NIGHTM
from p02_scenes import kbgc, shadow, Petals, shirin_close, shapur_close, lady_close
from p04_scenes import khosrow_close, khosrow_on_throne, hall_night, hall_night_blur, HALLN
import p06_audio as AU

DAYH = dict(rim=(5, -2), rim_col=(1.0, 0.94, 0.8), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.98, 0.95))        # the hills by day, sun at the right
SUN_H = (880, 330, 900, (0.08, 0.07, 0.04))
DAWNH = dict(rim=(5, -2), rim_col=(1.0, 0.8, 0.62), rim_str=0.9, ramp=(0, W, 0.88, 1.05), ambient=(0.98, 0.93, 0.95))
SUN_DAWNH = (900, 1120, 900, (0.12, 0.08, 0.05))
DUSKH = dict(rim=(-5, -2), rim_col=(1.0, 0.7, 0.5), rim_str=0.95, ramp=(0, W, 1.06, 0.86), ambient=(0.9, 0.8, 0.84))  # the sun low at the left
SUN_DUSKH = (160, 760, 900, (0.14, 0.07, 0.04))
CURTL = dict(rim_point=(560, 6), rim_col=(1.0, 0.82, 0.55), rim_str=0.8, ambient=(0.98, 0.94, 0.9))     # the hall: lit by the glowing silk
SUN_CURT = (560, 900, 800, (0.10, 0.07, 0.03))
PLAINL = dict(rim=(5, -2), rim_col=(1.0, 0.92, 0.75), ramp=(0, W, 0.92, 1.05), ambient=(1.0, 0.97, 0.92))
SUN_PLAIN = (900, 360, 900, (0.09, 0.07, 0.03))
GATEL = dict(rim=(5, -2), rim_col=(1.0, 0.92, 0.75), ramp=(0, W, 0.94, 1.05), ambient=(1.0, 0.97, 0.92))
BAZL = dict(rim=(5, -2), rim_col=(1.0, 0.85, 0.6), ramp=(0, W, 0.95, 1.04), ambient=(0.98, 0.94, 0.9))
LIFT = -650                      # channel_hills: the view lifted (zoom about y 1900) so that the pool (bg y 1590) is at screen y ~935;
                                 # people by the pool at scale 0.36-0.40 then keep their heads below y 300 and their feet at y ~1000
MILK = "#f6f0e0"


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- backgrounds
def hills(pal="day"):
    return kbgc(f"channel_hills_{pal}", lambda: kbg.channel_hills(pal))


def hills_close(pal="day", blur=8, top=360):
    """a 1080 x 1920 window of the hills (rows top..top+1920), blurred, for close-ups by the pool"""
    return kbgc(f"channel_hills_{pal}_w{top}", lambda: hills(pal).crop((0, top, W, top + H)), blur)


def hall(blur=0):
    return kbgc("curtain_hall", kbg.curtain_hall, blur)


def plateau(pal="day", blur=0):
    return kbgc(f"plateau_{pal}", lambda: kbg.plateau(pal), blur)


# ---------------------------------------------------------------- the channel, the basins, the milk
def _seglens(pts):
    return [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]


def partial(pts, u):
    """the polyline pts up to the fraction u of its length"""
    if u <= 0:
        return [pts[0]]
    seg = _seglens(pts)
    tot = sum(seg); d = u * tot
    out = [pts[0]]
    for i, l in enumerate(seg):
        if d <= l:
            f = d / max(1e-6, l)
            out.append((lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)))
            return out
        out.append(pts[i + 1]); d -= l
    return out


def path_d(pts):
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def channel_svg(cut, milk, t, pts=None, w=20):
    """the channel cut in the rock along pts (kbg.CHANNEL) up to the fraction cut; milk running in it down to the fraction milk"""
    pts = pts or kbg.CHANNEL
    o = ""
    if cut > 0.002:
        c = partial(pts, cut)
        d = path_d(c)
        o += (f'<path d="{d}" stroke="#2a1a12" stroke-width="{w + 9}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="#e0caa2" stroke-width="{w + 4}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="#6a4e36" stroke-width="{w - 5}" fill="none" stroke-linejoin="round" stroke-linecap="round" transform="translate(0,1.5)"/>')
    if milk > 0.002:
        m = partial(pts, min(milk, cut if cut > 0 else milk))
        d = path_d(m)
        o += (f'<path d="{d}" stroke="{MILK}" stroke-width="{w - 6}" fill="none" stroke-linejoin="round" stroke-linecap="round" transform="translate(0,1)"/>'
              f'<path d="{d}" stroke="#ffffff" stroke-width="{max(1.5, w * 0.18):.1f}" fill="none" stroke-dasharray="{w * 0.9:.0f} {w * 1.6:.0f}" '
              f'stroke-dashoffset="{-t * 60:.1f}" opacity="0.9"/>')
        fx, fy = m[-1]
        o += f'<circle cx="{fx:.1f}" cy="{fy + 1:.1f}" r="{w * 0.42:.1f}" fill="{MILK}"/>'
    return o


def basin_svg(x, y, s=1.0, fill=0.0):
    """the stone basin at the channel's head where the shepherds pour the milk (centre of its rim (x, y), size s); fill 0..1"""
    o = (f'<path d="M {x - 70 * s:.1f} {y:.1f} L {x - 60 * s:.1f} {y + 44 * s:.1f} L {x + 60 * s:.1f} {y + 44 * s:.1f} L {x + 70 * s:.1f} {y:.1f} Z" fill="#c8b08a" stroke="{OUT}" stroke-width="{3 * s:.1f}"/>'
         f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{70 * s:.1f}" ry="{18 * s:.1f}" fill="#e0caa2" stroke="{OUT}" stroke-width="{3 * s:.1f}"/>'
         f'<ellipse cx="{x:.1f}" cy="{y + 1 * s:.1f}" rx="{56 * s:.1f}" ry="{12 * s:.1f}" fill="#5a4230"/>'
         f'<path d="M {x - 40 * s:.1f} {y + 22 * s:.1f} L {x - 38 * s:.1f} {y + 40 * s:.1f} M {x + 10 * s:.1f} {y + 20 * s:.1f} L {x + 12 * s:.1f} {y + 42 * s:.1f}" stroke="#8a7050" stroke-width="{2 * s:.1f}"/>')
    if fill > 0.01:
        o += f'<ellipse cx="{x:.1f}" cy="{y + 1 * s:.1f}" rx="{56 * s * (0.5 + 0.5 * fill):.1f}" ry="{12 * s * (0.5 + 0.5 * fill):.1f}" fill="{MILK}" opacity="{min(1.0, fill * 1.6):.2f}"/>'
    return o


def pool_svg(level, t, built=1.0, pour=0.0):
    """the stone pool at the foot of the hill (kbg.POOL): a round rim of dressed stone, milk filling it (level 0..1), the milk pouring in
    from the channel's spout (pour 0..1); built < 1: only the first stones are laid"""
    x, y, rx, ry = kbg.POOL
    if built <= 0.01:
        return ""
    o = ""
    o += f'<ellipse cx="{x}" cy="{y + 30}" rx="{rx + 20}" ry="{ry + 14}" fill="#000" opacity="{0.15 * built:.2f}"/>'
    o += (f'<path d="M {x - rx} {y} L {x - rx} {y + 30} A {rx} {ry} 0 0 0 {x + rx} {y + 30} L {x + rx} {y} Z" fill="#c4ac84" stroke="{OUT}" stroke-width="3" opacity="{built:.2f}"/>')
    for k in range(9):
        a = math.pi * (k + 0.5) / 9
        bx = x - rx * math.cos(a)
        by = y + 30 + ry * math.sin(a)
        o += f'<path d="M {bx:.1f} {by - 30:.1f} L {bx:.1f} {by:.1f}" stroke="#8a7050" stroke-width="2" opacity="{0.7 * built:.2f}"/>'
    o += (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#dcc7a0" stroke="{OUT}" stroke-width="3" opacity="{built:.2f}"/>'
          f'<ellipse cx="{x}" cy="{y + 2}" rx="{rx - 24}" ry="{ry - 13}" fill="#6a5238" opacity="{built:.2f}"/>')
    if level > 0.01:
        k = 0.55 + 0.45 * level
        o += (f'<ellipse cx="{x}" cy="{y + 2 + 8 * (1 - level):.1f}" rx="{(rx - 24) * k:.1f}" ry="{(ry - 13) * k:.1f}" fill="{MILK}"/>'
              f'<ellipse cx="{x - 40}" cy="{y - 2 + 8 * (1 - level):.1f}" rx="{(rx - 24) * k * 0.5:.1f}" ry="{(ry - 13) * k * 0.3:.1f}" fill="#ffffff" opacity="0.8"/>')
        for j in range(3):                                                        # rings where the milk falls in
            a = ((t * 0.9 + j / 3) % 1.0)
            o += (f'<ellipse cx="{x - 10}" cy="{y - 20 + 10 * (1 - level):.1f}" rx="{14 + 60 * a:.1f}" ry="{4 + 14 * a:.1f}" fill="none" stroke="#d8d0c0" '
                  f'stroke-width="2" opacity="{0.7 * (1 - a) * min(1, level * 3) * (1 if pour > 0.1 else 0):.2f}"/>')
    if pour > 0.01:                                                               # the spout and the falling milk
        sx, sy = kbg.CHANNEL[-1]
        o += (f'<path d="M {sx - 10} {sy - 6} C {sx - 6} {sy + 10}, {sx - 12} {sy + 24}, {x - 10} {y - 18 + 10 * (1 - level):.1f}" stroke="{MILK}" stroke-width="{9 * pour:.1f}" fill="none" '
              f'stroke-linecap="round"/>')
    return o


# ---------------------------------------------------------------- Shirin's shadow on the silk
def curtain_shadow(cam, body_fn, a=0.7, col=(90, 40, 28), blur=2.6):
    """a pre_fx: the figure body_fn(t) (bg coordinates) drawn as a soft dark shadow on the glowing curtain (kbg.CURTAIN), under the camera
    cam (use bg_par 1.0)"""
    x0, top, x1, fl = kbg.CURTAIN

    def fx(im, t):
        body = body_fn(t)
        if not body:
            return
        A = svg_render(cam_svg(cam, t, body)).getchannel("A").filter(ImageFilter.GaussianBlur(blur))
        X0, Y0 = cam_xy(cam, t, x0 + 22, top + 12)
        X1, Y1 = cam_xy(cam, t, x1 - 22, fl - 92)
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).rectangle((X0, Y0, X1, Y1), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(3))
        A = ImageChops.multiply(A, m).point(lambda v: int(v * a))
        layer = Image.new("RGBA", (W, H), col + (0,))
        layer.putalpha(A)
        im.alpha_composite(layer)
    return fx


SH_SEAT = (690, 1200, 1.12)      # Shirin's shadow on the silk: her seat (x, y) and size


def lady_profile(t, mouth=0.0, gesture=0.0, tilt=0.0, x=None, y=None, s=None):
    """Shirin sitting behind the curtain, in profile facing left, as one dark shape (for curtain_shadow): her leaf crown, the scarf falling
    behind, a long braid, her hands in her lap; mouth 0..1 opens her lips a little; gesture 0..1 raises her near hand as she speaks;
    tilt: degrees (a tilt of the head)"""
    x = SH_SEAT[0] if x is None else x
    y = SH_SEAT[1] if y is None else y
    s = SH_SEAT[2] if s is None else s
    m = 5 * mouth
    head = (f"M 34 -250 C 62 -270, 70 -320, 52 -356 C 36 -388, -6 -398, -36 -380 C -52 -370, -58 -352, -58 -338 L -62 -326 "
            f"L -80 -302 L -62 -294 L -66 -284 L -60 -{279 - m:.1f} L -66 -{272 - m:.1f} L -62 -{262 - m:.1f} C -60 -{250 - m:.1f}, -48 -242, -28 -238 L -22 -222 Z")
    crown = "M -46 -380 " + " ".join(f"L {-46 + 10 * k + 5} {-396 - (6 if k % 2 == 0 else 0)} L {-46 + 10 * (k + 1)} -384" for k in range(8))
    scarf = "M -50 -376 C -20 -404, 40 -400, 70 -350 C 100 -300, 112 -230, 100 -170 C 92 -150, 70 -150, 60 -170 C 70 -230, 60 -300, 30 -340 Z"
    braid = "".join(f'<ellipse cx="{-8 + 6 * math.sin(k * 1.4):.1f}" cy="{-226 + 18 * k}" rx="11" ry="12"/>' for k in range(7))
    body = ("M -30 -232 C -40 -210, -52 -170, -44 -130 C -40 -100, -40 -70, -60 -50 C -110 -40, -170 -36, -190 -14 C -196 4, -180 12, -150 12 "
            "L 96 12 C 110 -20, 104 -90, 92 -150 C 84 -200, 60 -232, 34 -248 Z")
    g = ease(gesture)
    ex, ey = lerp(-40, -80, g), lerp(-120, -170, g)
    hx, hy = lerp(-110, -150, g), lerp(-60, -230, g)
    arm = (f'<path d="M 10 -214 L {ex:.1f} {ey:.1f} L {hx:.1f} {hy:.1f}" stroke="#000" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<ellipse cx="{hx - 8:.1f}" cy="{hy - (6 if g > 0.5 else 0):.1f}" rx="16" ry="{20 if g > 0.5 else 13}"/>')
    cushion = '<path d="M -220 12 C -230 40, 150 44, 140 12 Z"/>'
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})"><g fill="#000">'
            f'<g transform="rotate({tilt:.1f},0,-260)"><path d="{scarf}"/><path d="{head}"/><path d="{crown} Z"/>{braid}</g>'
            f'<path d="{body}"/>{arm}{cushion}</g></g>')


def shirin_behind(t, lines=(), seed=0, gesture=None, tilt=0.0):
    """her shadow, speaking the given lines: the lips move with the voice, the near hand rises while she talks (gesture), the head tilts"""
    q = talk_pose(list(lines), t, seed, {})
    mo = q.get("mouth_o", 0.0)
    if gesture is None:
        gesture = 0.0
    return lady_profile(t, mouth=mo, gesture=gesture, tilt=tilt + 2 * math.sin(t * 0.9) + 3 * mo * math.sin(t * 6))


# ---------------------------------------------------------------- Farhad
def farhad_close(t, lines, seed, x=540, y=1010, s=0.92, **kw):
    base = dict(turn=0.25, gx=0.6, gy=0.0, smile=0.15, brow=0.4, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.4)
    base.update(kw)
    return at_neck(FARHAD, tp(list(lines), t, seed, **base), t, x, y, s)


def farhad_strike_q(t, strikes, **kw):
    """Farhad facing right swinging his pick at the rock (as farhad_q in p01_scenes.py, with his face)"""
    sw = swing(t, strikes)
    q = dict(turn=0.45, gx=0.8, gy=0.1, furrow=0.7, brow=0.2, wind=0.6, blink=blink_at(t, 61),
             armL=("ik", lerp(400, 330, sw), lerp(-300, 140, sw), "down"), armR="hip",
             propL=("pick", lerp(150, -70, sw)), breathe=math.sin(t * 3), mouth_o=0.25 * sw)
    q.update(kw)
    return P(**q)


def pick_tip(q, x, y, s, S=None):
    S = S or FARHAD
    hx, hy = hand_at(S, q["armL"], 1, x, y, s)
    a = math.radians(q["propL"][1])
    L_ = 315 * s * S["bs"]
    return hx - math.sin(a) * L_, hy + math.cos(a) * L_


def pick_on_shoulder(walk=True):
    """Farhad carrying his pick in his hand, hanging at his side by the handle (the head low, by his knee)"""
    return dict(armR="relaxed", propR=("pick", 6), armL="relaxed")


def earrings_lying(x, y, s=1.0, glint=0.0):
    """Shirin's earrings lying on the stones (seen from above at a slant)"""
    o = ""
    for k, (dx, a) in enumerate(((-34, -20), (30, 25))):
        cx, cy = x + dx * s, y + (6 if k else -4) * s
        o += (f'<g transform="rotate({a},{cx:.1f},{cy:.1f})">'
              f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{20 * s:.1f}" ry="{12 * s:.1f}" fill="none" stroke="{OUT}" stroke-width="{8 * s:.1f}"/>'
              f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{20 * s:.1f}" ry="{12 * s:.1f}" fill="none" stroke="#e8b84a" stroke-width="{4.6 * s:.1f}"/>'
              f'<circle cx="{cx:.1f}" cy="{cy + 20 * s:.1f}" r="{6.5 * s:.1f}" fill="#c4141e" stroke="{OUT}" stroke-width="{1.4 * s:.1f}"/>'
              f'<ellipse cx="{cx:.1f}" cy="{cy + 36 * s:.1f}" rx="{9 * s:.1f}" ry="{10 * s:.1f}" fill="#f6f2ea" stroke="{OUT}" stroke-width="{1.6 * s:.1f}"/>'
              f'<circle cx="{cx - 3 * s:.1f}" cy="{cy + 32 * s:.1f}" r="{3 * s:.1f}" fill="#ffffff"/></g>')
    if glint > 0.01:
        for gx_, gy_ in ((x - 40 * s, y - 14 * s), (x + 36 * s, y - 2 * s)):
            o += (f'<path d="M {gx_:.1f} {gy_ - 16 * s * glint:.1f} L {gx_ + 3 * s:.1f} {gy_:.1f} L {gx_:.1f} {gy_ + 16 * s * glint:.1f} L {gx_ - 3 * s:.1f} {gy_:.1f} Z '
                  f'M {gx_ - 16 * s * glint:.1f} {gy_:.1f} L {gx_:.1f} {gy_ - 3 * s:.1f} L {gx_ + 16 * s * glint:.1f} {gy_:.1f} L {gx_:.1f} {gy_ + 3 * s:.1f} Z" fill="#fff8d8"/>')
    return o


def big_hand(x, y, open_=0.0, s=1.0, ang=25.0, sleeve="#6a7480", cuff="#8a929c", skin="tan"):
    """Farhad's big hand seen from above, reaching in from the upper left: the wrist and sleeve behind, the fingers pointing along ang
    (degrees, 0 = to the right, + = down); (x, y) is where the fingertips pinch; open_ 0..1 straightens the fingers (letting go)"""
    sk = SKINS[skin]
    o = f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
    o += (f'<path d="M -900 -80 L -230 -66 L -230 70 L -900 96 Z" fill="{sleeve}" stroke="{OUT}" stroke-width="5"/>'
          f'<path d="M -900 -80 L -230 -66" stroke="#9aa2ac" stroke-width="10" opacity="0.6"/>'
          f'<rect x="-262" y="-78" width="48" height="160" rx="18" fill="{cuff}" stroke="{OUT}" stroke-width="5"/>')
    o += (f'<path d="M -226 -56 C -170 -70, -100 -72, -60 -60 C -40 -40, -40 40, -60 60 C -100 72, -170 70, -226 58 Z" fill="{sk[0]}" stroke="{OUT}" stroke-width="5"/>'
          f'<path d="M -190 -30 C -150 -36, -110 -36, -80 -28" stroke="{sk[1]}" stroke-width="6" fill="none" opacity="0.7"/>')
    ln_ = lerp(52, 96, open_)
    for k, dy in enumerate((-42, -14, 14, 40)):
        bend = lerp(55, 8, open_) + 6 * k
        bx, by = -66, dy
        ex, ey = bx + math.cos(math.radians(bend)) * ln_ * (0.92 if k in (0, 3) else 1.0), by + math.sin(math.radians(bend)) * ln_ * 0.55
        o += (f'<path d="M {bx:.1f} {by:.1f} L {ex:.1f} {ey:.1f}" stroke="{OUT}" stroke-width="36" stroke-linecap="round"/>'
              f'<path d="M {bx:.1f} {by:.1f} L {ex:.1f} {ey:.1f}" stroke="{sk[0]}" stroke-width="27" stroke-linecap="round"/>')
    tx, ty = lerp(-30, 10, open_), lerp(-70, -96, open_)
    o += (f'<path d="M -150 -56 C -110 -80, -60 -80, {tx:.1f} {ty:.1f}" stroke="{OUT}" stroke-width="38" stroke-linecap="round" fill="none"/>'
          f'<path d="M -150 -56 C -110 -80, -60 -80, {tx:.1f} {ty:.1f}" stroke="{sk[0]}" stroke-width="29" stroke-linecap="round" fill="none"/>')
    return o + '</g>'


def hem_and_boots(x, y, s=1.0):
    """the hem of Shirin's white dress (soft folds, a sky-blue band with a gold edge) and the round tips of her boots, seen from above
    at the top of the frame; (x, y) the middle of the hem's lower edge"""
    w = 300 * s
    hem = " ".join(f"Q {x - w + (k + 0.5) * w / 4:.1f} {y + (18 if k % 2 else -6) * s:.1f} {x - w + (k + 1) * w / 4:.1f} {y:.1f}" for k in range(8))
    o = (f'<path d="M {x - w * 0.8:.1f} -40 L {x + w * 0.8:.1f} -40 L {x + w:.1f} {y:.1f} {hem.replace(f"{x - w + 8 * w / 4:.1f}", f"{x + w:.1f}")} Z" '
         f'fill="#f4f1ea" stroke="{OUT}" stroke-width="4"/>')
    o = (f'<path d="M {x - w * 0.8:.1f} -40 L {x + w * 0.8:.1f} -40 L {x + w:.1f} {y:.1f} L {x - w:.1f} {y:.1f} Z" fill="#f4f1ea" stroke="{OUT}" stroke-width="4"/>')
    for k in range(7):
        fx_ = x - w * 0.7 + k * w * 0.23
        o += f'<path d="M {fx_:.1f} 0 C {fx_ + 10:.1f} {y * 0.4:.1f}, {fx_ - 8:.1f} {y * 0.7:.1f}, {fx_ + 6 * s:.1f} {y - 10:.1f}" stroke="#d6d0c2" stroke-width="{8 * s:.1f}" fill="none"/>'
    for dx in (-110, 110):
        bx = x + dx * s
        o += (f'<path d="M {bx - 62 * s:.1f} {y - 6:.1f} C {bx - 70 * s:.1f} {y + 92 * s:.1f}, {bx + 70 * s:.1f} {y + 92 * s:.1f}, {bx + 62 * s:.1f} {y - 6:.1f} Z" '
              f'fill="#4a3a5a" stroke="{OUT}" stroke-width="4"/>'
              f'<path d="M {bx - 30 * s:.1f} {y + 34 * s:.1f} C {bx - 10 * s:.1f} {y + 50 * s:.1f}, {bx + 10 * s:.1f} {y + 50 * s:.1f}, {bx + 30 * s:.1f} {y + 34 * s:.1f}" '
              f'stroke="#7a6a8a" stroke-width="5" fill="none"/>')
    o += (f'<path d="M {x - w:.1f} {y - 34 * s:.1f} L {x + w:.1f} {y - 34 * s:.1f} L {x + w:.1f} {y:.1f} L {x - w:.1f} {y:.1f} Z" fill="#6ea8de" stroke="{OUT}" stroke-width="4"/>'
          f'<path d="M {x - w:.1f} {y - 38 * s:.1f} L {x + w:.1f} {y - 38 * s:.1f}" stroke="#e0b040" stroke-width="{7 * s:.1f}"/>')
    return o


class Glints:
    """a sparkle on small gold things: pos(t) in screen coordinates, strength k(t)"""
    def __init__(self, pos, k, r=70):
        self.pos, self.k = pos, k
        self.img = glow_img(r, (255, 240, 190), 0.8)
        self.r = r

    def __call__(self, im, t):
        k = self.k(t)
        if k <= 0.02:
            return
        x, y = self.pos(t)
        g = self.img.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1.0, k))))
        im.alpha_composite(g, (int(x - self.r), int(y - self.r)))
        d = ImageDraw.Draw(im, "RGBA")
        a = int(230 * min(1.0, k)); L_ = 26 * k * (0.8 + 0.2 * math.sin(t * 9))
        d.line((x - L_, y, x + L_, y), fill=(255, 250, 220, a), width=3)
        d.line((x, y - L_, x, y + L_), fill=(255, 250, 220, a), width=3)


# ================================================================ S1 the hook (0-6.0): the earrings
GIVE_HAND = ("ik", -400, 70, "down")    # Shirin's hand holding out the earrings at the height of her face (her armR, facing left)
CLOSE_Y = 850                              # the neck of a close-up here (a little higher than usual, so that hands with the earrings stay above y 1000)


def shirin_offering(t, lines, seed, x=640, **kw):
    base = dict(turn=-0.3, gx=-0.7, gy=0.05, smile=0.35, brow=0.5, furrow=-0.2, armR=GIVE_HAND, propR="earrings", armL="relaxed", wind=0.5)
    base.update(kw)
    return shirin_close(t, lines, seed, x=x, y=CLOSE_Y, **base)


FARHAD_HOLD = ("ik", 330, 10, "down")     # Farhad's hand holding the earrings up before his eyes (his armL, facing right)


def farhad_holding(t, lines, seed, look=0.0, **kw):
    """Farhad close holding the earrings up in front of his chest; look 0: at them, 1: up at Shirin (at the right)"""
    base = dict(turn=0.25, gx=lerp(0.2, 0.7, look), gy=lerp(0.6, 0.0, look), smile=0.1, brow=0.55, furrow=-0.1, sad=0.25,
                armL=FARHAD_HOLD, propL="earrings", armR="relaxed", wind=0.5)
    base.update(kw)
    return farhad_close(t, lines, seed, x=440, y=CLOSE_Y + 10, **base)


def s1():
    cb = hills_close("day", 8)
    camA1 = cam_push(1.0, 1.04, 540, 860, 1.9)
    A1 = Shot(1.9, cb, lambda t: shirin_offering(t, [], 11, gy=0.0, smile=0.4),
              cam=camA1, light=DAYH, sun=SUN_H, bloom=0.6, fade_in=0.4,
              fx=[Glints(lambda t: cam_xy(camA1, t, *hand_at(SHIRIN, GIVE_HAND, -1, 640, CLOSE_Y, 1.05, neck=True)), lambda t: 0.7 + 0.3 * math.sin(t * 5))])
    LA = L(1.9, "p6s5c")
    A2 = Shot(4.1, cb, lambda t: farhad_holding(t, LA, 12, look=ease((t - 0.2) / 0.5), sad=0.3, smile=0.0, brow=0.6, furrow=0.1),
              cam=cam_push(1.0, 1.05, 520, 860, 4.1), light=DAYH, sun=SUN_H, bloom=0.6, fade_out=0.5)
    return [A1, A2]


# ================================================================ S2 title (6.0-10.6): the hills at sunrise, two travellers on the track
def s2():
    hd = hills("dawn")

    def mid(t):
        o = birds(t, 760, 520, n=5, s=0.8)
        for k, (S_, dx, sc) in enumerate(((SHAPUR, 0, 0.11), (FARHAD, -40, 0.11))):
            u = t / 4.6
            x = lerp(800, 850, u) + dx; y = lerp(1500, 1440, u) + 6 * k
            q = P(legs="walk", phase=t * 4.4 + k, turn=0.4, gx=0.8, armL="relaxed", armR="relaxed", wind=0.5, blink=0.0)
            if S_ is FARHAD:
                q.update(pick_on_shoulder())
            o += at_feet(S_, q, t, x, y, sc)
        return o
    return [Shot(4.6, hd, mid, cam=cam_push(1.0, 1.05, 700, 1200, 4.6), bg_par=1.0, light=DAWNH, sun=SUN_DAWNH, bloom=0.7, fade_in=0.4, fade_out=0.5,
                 fx=[Motes(40, 201, (255, 230, 200), (0, 900, W, 1700), (-8, -4), amax=80)])]


# ================================================================ S3 Farhad comes; the curtain (10.6-51.8)
def s3():
    # A: the plain: Shapur and Farhad walk to Shirin's small palace (narration)
    pl = kbgc("zh_plain", zbg.plain)

    def midA(t):
        o = ""
        for k, (S_, x0, y, sc) in enumerate(((FARHAD, 1180, 1470, 0.42), (SHAPUR, 1010, 1450, 0.42))):
            x = x0 - 88 * t
            q = P(legs="walk", phase=t * 4.2 + k * 2, turn=-0.4, gx=-0.8, gy=0.0, brow=0.4, smile=0.2 if S_ is SHAPUR else 0.0, armL="relaxed",
                  armR="relaxed", wind=0.5, blink=blink_at(t, 20 + k), breathe=math.sin(t * 2))
            if S_ is FARHAD:
                q.update(pick_on_shoulder())
                q["gx"] = -0.6; q["gy"] = -0.2
            o += shadow(x, y, sc, col="#6a4a20", a=0.22) + at_feet(S_, q, t, x, y, sc)
        return o
    A = Shot(5.0, pl, midA, cam=cam_push(1.0, 1.05, 600, 1150, 5.0), light=PLAINL, sun=SUN_PLAIN, bloom=0.6, fade_in=0.5,
             fx=[Motes(40, 301, (255, 236, 200), (0, 400, W, 1500), (-30, -6), amax=70)])

    # B: at the gate: the giant beside Shapur; Farhad looks up at the arch (narration: "as tall as a cypress…")
    gate = kbgc("zh_gate", zbg.gate)

    def midB(t):
        pq = P(turn=0.3, gx=0.7, gy=-0.3, smile=0.45, brow=0.5, armL="relaxed", armR="relaxed", wind=0.3, blink=blink_at(t, 31), breathe=math.sin(t * 2))
        fq = P(turn=-0.2, gx=lerp(-0.3, 0.2, ease((t - 2.0) / 1.0)), gy=lerp(-0.6, 0.1, ease((t - 2.0) / 1.0)), brow=0.5, furrow=0.1, smile=0.1,
               wind=0.3, blink=blink_at(t, 32), breathe=math.sin(t * 2), **pick_on_shoulder(False))
        return (shadow(330, 1600, 0.56, col="#4a3018", a=0.25) + at_feet(SHAPUR, pq, t, 330, 1600, 0.56)
                + shadow(640, 1612, 0.56, col="#4a3018", a=0.25) + at_feet(FARHAD, fq, t, 640, 1612, 0.56))
    B = Shot(4.8, gate, midB, cam=cam_push(1.0, 1.05, 520, 1150, 4.8), light=GATEL, sun=(900, 500, 900, (0.08, 0.06, 0.03)), bloom=0.5)

    # C: the hall: Shapur and Farhad before the silk curtain, Lady A at its side; Shirin's shadow sits behind it: "My queen, this is Farhad…"
    hl = hall()
    camC = cam_push(1.0, 1.05, 560, 1150, 7.8)
    LC = L(20.4, "p6s3c")

    def midC(t):
        pq = tp(LC, t, 41, turn=0.3, gx=0.7, gy=-0.1, smile=0.5, brow=0.5, armR="offer" if 2.8 < t < 5.0 else "relaxed", armL="chest" if t < 2.6 else "relaxed",
                openR=True, wind=0.0)
        fq = P(turn=0.35, gx=0.75, gy=0.0, brow=0.6, furrow=0.1, smile=0.1, armL="relaxed", armR="relaxed", wind=0.0, blink=blink_at(t, 42),
               breathe=math.sin(t * 2), nod=8 * ease((t - 1.0) / 0.5) * (1 - ease((t - 2.0) / 0.5)))
        lq = P(turn=-0.35, gx=-0.75, gy=0.1, smile=0.2, brow=0.4, armL="chest", armR="chest", wind=0.0, blink=blink_at(t, 43), breathe=math.sin(t * 2))
        return (shadow(180, 1620, 0.56, col="#3a1a10", a=0.25) + at_feet(FARHAD, fq, t, 180, 1620, 0.56)
                + shadow(420, 1600, 0.56, col="#3a1a10", a=0.25) + at_feet(SHAPUR, pq, t, 420, 1600, 0.56)
                + shadow(960, 1560, 0.5, col="#3a1a10", a=0.25) + at_feet(LADY_A, lq, t, 960, 1560, 0.5))
    C = Shot(7.8, hl, midC, cam=camC, bg_par=1.0, light=CURTL, sun=SUN_CURT, bloom=0.7,
             pre_fx=[curtain_shadow(camC, lambda t: shirin_behind(t, [], 44))])

    # D: the curtain closer: only her shadow on the glowing silk (narration)
    camD = cam_push(1.45, 1.52, 600, 980, 3.6)
    D = Shot(3.6, hl, None, cam=camD, bg_par=1.0, light=CURTL, sun=SUN_CURT, bloom=0.8,
             pre_fx=[curtain_shadow(camD, lambda t: shirin_behind(t, [], 45, tilt=2 * math.sin(t * 1.2)))],
             fx=[Motes(30, 302, (255, 236, 200), (100, 300, 1000, 1500), (4, -6), amax=60)])

    # E: Farhad before the curtain (left), her shadow speaking (right): "Welcome, Master Farhad. Can you cut a channel…?"
    camE = cam_push(1.18, 1.24, 560, 1180, 7.2)
    LE = L(31.8, "p6s3e")

    def midE(t):
        fq = P(turn=0.35, gx=0.8, gy=-0.1, brow=0.6 + 0.4 * ease((t - 0.6) / 0.8), furrow=-0.3 * ease((t - 0.6) / 0.8), smile=0.0,
               mouth_o=0.15 * ease((t - 2.0) / 0.6), armL="relaxed", armR="relaxed", wind=0.0, blink=blink_at(t, 46) * (1 - ease((t - 1.0) / 0.4)),
               breathe=math.sin(t * 2))
        return shadow(250, 1660, 0.6, col="#3a1a10", a=0.25) + at_feet(FARHAD, fq, t, 250, 1660, 0.6)
    E = Shot(7.2, hl, midE, cam=camE, bg_par=1.0, light=CURTL, sun=SUN_CURT, bloom=0.7,
             pre_fx=[curtain_shadow(camE, lambda t: shirin_behind(t, LE, 47, gesture=ease((t - 2.8) / 0.6) * (1 - ease((t - 5.6) / 0.6))))])

    # F: Farhad close, stunned by her voice; the silk glows behind him (no words)
    hb = hall(8)
    F = Shot(2.2, hb, lambda t: farhad_close(t, [], 48, gx=0.75, gy=-0.1, brow=1.0, furrow=-0.6, smile=0.05, mouth_o=0.22, blink=0.0, sad=0.0),
             cam=cam_push(1.0, 1.05, 540, 880, 2.2), light=CURTL, sun=SUN_CURT, bloom=0.8,
             fx=[SoftLight(lambda t: (760, 760), 420, lambda t: 0.6 + 0.1 * math.sin(t * 2), col=(255, 226, 170), a=0.35)])

    # G: the curtain close: her shadow tilts its head: "Master Farhad…? Did you hear me?"
    camG = cam_push(1.75, 1.8, 640, 900, 3.0)
    LG = L(41.2, "p6s3f")
    G = Shot(3.0, hl, None, cam=camG, bg_par=1.0, light=CURTL, sun=SUN_CURT, bloom=0.8,
             pre_fx=[curtain_shadow(camG, lambda t: shirin_behind(t, LG, 49, tilt=-8 * ease((t - 0.2) / 0.5)))])

    # H: Farhad close: "Forgive me, my queen… I heard only your voice." — "But yes, I will do it. Give me one month."
    LH = L(44.2, "p6s3g", "p6s3h")

    def midH(t):
        shy = 1 - ease((t - 3.6) / 0.6)
        return farhad_close(t, LH, 50, gx=lerp(0.75, 0.5, shy), gy=lerp(0.0, 0.5, shy), brow=0.7, furrow=-0.3, sad=0.35 * shy,
                            smile=0.1 + 0.35 * (1 - shy), armL="chest" if 0.2 < t < 3.8 else "relaxed",
                            nod=10 * ease((t - 5.8) / 0.3) * (1 - ease((t - 6.3) / 0.3)))
    H_ = Shot(7.6, hb, midH, cam=cam_push(1.0, 1.06, 540, 880, 7.6), light=CURTL, sun=SUN_CURT, bloom=0.8, fade_out=0.5,
              fx=[SoftLight(lambda t: (800, 760), 420, lambda t: 0.5, col=(255, 226, 170), a=0.3)])
    return [A, B, C, D, E, F, G, H_]


# ================================================================ S4 the month of work, the milk (51.8-77.6)
def hills_fx(cam, cut, milk, pool_built, pool_level, pour, basin=lambda t: 0.0):
    """a pre_fx drawing the channel, the head basin and the pool on the hills under the camera cam (bg_par 1.0)"""
    def fx(im, t):
        bx, by = kbg.HEAD_BASIN
        body = (basin_svg(bx, by, 0.32, basin(t)) if cut(t) > 0.01 else "") + channel_svg(cut(t), milk(t), t) + pool_svg(pool_level(t), t, pool_built(t), pour(t))
        im.alpha_composite(svg_render(cam_svg(cam, t, body)))
    return fx


def tiny_farhad(t, x, y, s, walk=False, strike_=False, flip=False):
    q = P(legs="walk" if walk else "stand", phase=t * 4.2, turn=-0.4 if not flip else 0.4, gx=-0.8 if not flip else 0.8, armL="relaxed",
          armR="relaxed", wind=0.6, blink=0.0)
    if strike_:
        q = farhad_strike_q(t, [0.4 + 0.9 * k for k in range(20)])
    elif walk:
        q.update(pick_on_shoulder())
    return at_feet(FARHAD, q, t, x, y, s, flip=flip and not strike_)


def s4():
    hd = hills("day")
    zero = lambda t: 0.0
    one = lambda t: 1.0
    # A: the hills by day: Farhad climbs up the rocky face with his pick (narration)
    camA = cam_push(1.0, 1.05, 540, 1000, 4.8)
    climb = [(700, 1460), (640, 1330), (590, 1210), (520, 1080), (450, 960), (400, 860)]

    def midA(t):
        u = ease(t / 4.8)
        x, y = partial(climb, u)[-1]
        return tiny_farhad(t, x, y, 0.15, walk=True)
    A = Shot(4.8, hd, midA, cam=camA, bg_par=1.0, light=DAYH, sun=SUN_H, bloom=0.6, fade_in=0.4,
             fx=[Motes(30, 401, (255, 240, 210), (0, 300, W, 1600), (40, -4), amax=60)])

    # B: Farhad strikes the rock: the pick rings, sparks fly
    rb = hills_close("day", 6, top=200)
    strikes = [ts - AU.STRIKE for ts in AU.STRIKES]
    FX_ = (300, 1840, 0.72)

    def rock_face():
        """a great rough rock face filling the right of the frame: facets lit from the right, cracks, the first cut of the channel"""
        r = random.Random(4100)
        edge = [(800, -40), (770, 160), (812, 330), (760, 520), (790, 700), (744, 880), (770, 1060), (730, 1240), (760, 1450), (720, 1700), (750, 1960)]
        d = "M " + " L ".join(f"{x} {y}" for x, y in edge) + " L 1120 1960 L 1120 -40 Z"
        o = f'<clipPath id="rf"><path d="{d}"/></clipPath><path d="{d}" fill="#b0824e" stroke="#2a1a12" stroke-width="6"/>'
        fac = ""
        for k in range(46):
            cx, cy = r.uniform(720, 1120), r.uniform(-40, 1960)
            w_, h_ = r.uniform(70, 170), r.uniform(60, 150)
            a = r.uniform(-0.5, 0.5)
            pts = [(cx + math.cos(a + j * 2 * math.pi / 5) * w_ * r.uniform(0.6, 1.0), cy + math.sin(a + j * 2 * math.pi / 5) * h_ * r.uniform(0.6, 1.0)) for j in range(5)]
            col = r.choice(("#d4a874", "#c49462", "#8a5e3a", "#7e5634"))
            fac += '<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f' Z" fill="{col}" opacity="{r.uniform(0.35, 0.6):.2f}" stroke="#3a2418" stroke-width="2" stroke-opacity="0.3"/>'
        for k in range(12):
            x = r.uniform(780, 1080); y = r.uniform(0, 1900)
            fac += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-30, 30):.0f} {r.uniform(60, 140):.0f} l {r.uniform(-20, 20):.0f} {r.uniform(40, 90):.0f}" stroke="#3a2418" stroke-width="3" fill="none" opacity="0.6"/>'
        fac += ('<path d="M 740 760 L 1000 700 L 1020 1010 L 750 1060 Z" fill="#dcc4a0" opacity="0.75"/>'
                '<path d="M 748 880 C 820 872, 900 880, 1000 896 L 1000 930 C 900 914, 820 906, 750 914 Z" fill="#5a4230" stroke="#2a1a12" stroke-width="3"/>'
                '<path d="M 748 880 C 820 872, 900 880, 1000 896" stroke="#f0dcb4" stroke-width="4" fill="none"/>')
        for k in range(14):
            x = r.uniform(760, 990); y = r.uniform(780, 1000)
            fac += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(10, 20):.0f} {r.uniform(-3, 3):.0f}" stroke="#8a6a48" stroke-width="3" opacity="0.7"/>'
        o += f'<g clip-path="url(#rf)">{fac}</g>'
        o += '<path d="M ' + " L ".join(f"{x - 4} {y}" for x, y in edge) + '" stroke="#f0d0a0" stroke-width="6" fill="none" opacity="0.6"/>'
        return o
    rf = rock_face()

    def midB(t):
        x, y, s = FX_
        return rf + at_feet(FARHAD, farhad_strike_q(t, strikes), t, x, y, s)
    camB = cam_push(1.0, 1.04, 540, 900, 3.2)
    hitB = lambda ts: cam_xy(camB, ts, *pick_tip(farhad_strike_q(ts, strikes), *FX_))
    B = Shot(3.2, rb, midB, cam=camB, light=DAYH, sun=SUN_H, bloom=0.6, fx=[Sparks(strikes, hitB, 41, n=44), Sparks(strikes, hitB, 141, n=30)])

    # C: days and nights: the channel grows down the hill; Farhad works at its end (narration)
    hn = hills("night")
    dur_c = 4.6

    def bgC(t):
        a = 0.5 - 0.5 * math.cos(2 * math.pi * min(1.0, t / dur_c) * 1.5)          # day -> night -> day -> night…
        return Image.blend(hd, hn, a)
    cutC = lambda t: lerp(0.12, 0.92, t / dur_c)
    camC = cam_push(1.0, 1.03, 540, 1000, dur_c)

    def midC(t):
        x, y = partial(kbg.CHANNEL, cutC(t))[-1]
        return tiny_farhad(t, x - 26, y + 4, 0.12, strike_=True)
    C = Shot(dur_c, bgC, midC, cam=camC, bg_par=1.0, light=DAYH, sun=SUN_H, bloom=0.5,
             pre_fx=[hills_fx(camC, cutC, zero, lambda t: 0.0, zero, zero)],
             fx=[Sparks([0.4 + 0.5 * k for k in range(9)], lambda ts: cam_xy(camC, ts, *partial(kbg.CHANNEL, cutC(ts))[-1]), 42, n=10)])

    # D: dawn: the channel is ready, the stone pool at its foot (narration)
    hdw = hills("dawn")
    camD = cam_push(1.0, 1.04, 560, 1100, 3.2)
    D = Shot(3.2, hdw, lambda t: birds(t, 700, 600, n=4, s=0.8), cam=camD, bg_par=1.0, light=DAWNH, sun=SUN_DAWNH, bloom=0.7,
             pre_fx=[hills_fx(camD, one, zero, one, zero, zero)])

    # E: the hilltop pasture: two shepherds at the head basin: "Come on, pour the milk in!" — the milk pours
    pt = plateau("day")
    LE = L(AU.POUR, "p6s4d")
    pour_t = AU.POUR_T - AU.POUR
    BASIN = (560, 1170)

    def midE(t):
        tilt = ease((t - (pour_t - 0.4)) / 0.5)
        oq = P(turn=0.35, gx=0.7, gy=0.4 * tilt, brow=0.4, smile=0.3, armL=("ik", lerp(300, 380, tilt), lerp(140, 80, tilt), "down"),
               propL=("jug", lerp(0, 75, tilt)), armR=("ik", 60, 270, "auto"), wind=0.5, blink=blink_at(t, 51), breathe=math.sin(t * 2))
        yq = tp(LE, t, 52, turn=-0.35, gx=-0.7, gy=0.2, smile=0.6, brow=0.7, armR="raise" if 0.2 < t < 1.6 else "relaxed", openR=True, armL="relaxed", wind=0.5)
        fill = ease((t - pour_t) / 1.0)
        o = ('<path d="M 640 1214 C 740 1236, 880 1262, 1120 1300" stroke="#2a1a12" stroke-width="46" fill="none"/>'
              '<path d="M 640 1214 C 740 1236, 880 1262, 1120 1300" stroke="#e0caa2" stroke-width="36" fill="none"/>'
              '<path d="M 640 1216 C 740 1238, 880 1264, 1120 1302" stroke="#6a4e36" stroke-width="18" fill="none"/>')
        if fill > 0.6:
            o += f'<path d="M 640 1216 C 740 1238, 880 1264, 1120 1302" stroke="{MILK}" stroke-width="13" fill="none" stroke-dasharray="{1000 * ease((t - pour_t - 0.6) / 0.5):.0f} 2000"/>'
        o += basin_svg(*BASIN, 2.4, fill)
        o += shadow(300, 1300, 0.55, col="#2a3a10", a=0.2) + at_feet(OLD_SHEPHERD, oq, t, 300, 1300, 0.55)
        if tilt > 0.6:                                                            # the milk falling from the jug's spout into the basin
            hx, hy = hand_at(OLD_SHEPHERD, oq["armL"], 1, 300, 1300, 0.55)
            a_ = math.radians(oq["propL"][1]); k_ = 0.55 * OLD_SHEPHERD["bs"]
            sx_, sy_ = hx + k_ * (132 * math.cos(a_) + 52 * math.sin(a_)), hy + k_ * (132 * math.sin(a_) - 52 * math.cos(a_))
            o += (f'<path d="M {sx_:.0f} {sy_:.0f} C {sx_ + 14:.0f} {sy_ + 30:.0f}, {sx_ + 10:.0f} {BASIN[1] - 60}, {sx_ + 6:.0f} {BASIN[1] - 2}" stroke="{MILK}" '
                  f'stroke-width="9" fill="none" stroke-linecap="round"/>')
        o += shadow(790, 1310, 0.55, col="#2a3a10", a=0.2) + at_feet(SHEPHERD, yq, t, 790, 1310, 0.55)
        return o
    E = Shot(3.0, pt, midE, cam=cam_push(1.0, 1.04, 560, 1000, 3.0), light=DAYH, sun=SUN_H, bloom=0.6)

    # F: close: the milk runs down the stone channel
    cc = kbgc("channel_close", kbg.channel_close)

    def midF(t):
        u = ease(t / 2.6)
        pts = partial(kbg.CH_GROOVE, u)
        d = path_d([(x, y + 12) for x, y in pts])
        o = (f'<path d="{d}" stroke="{MILK}" stroke-width="{kbg.CH_W - 70}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="{d}" stroke="#ffffff" stroke-width="8" fill="none" stroke-dasharray="40 70" stroke-dashoffset="{-t * 420:.0f}" opacity="0.9"/>'
             f'<path d="{d}" stroke="#e6e0d2" stroke-width="5" fill="none" stroke-dasharray="20 90" stroke-dashoffset="{-t * 300 + 30:.0f}" transform="translate(0,26)"/>')
        fx_, fy_ = pts[-1]
        r = random.Random(int(t * 30))
        for k in range(6):                                                        # splashes at the front
            o += f'<circle cx="{fx_ + r.uniform(-20, 40):.0f}" cy="{fy_ + 12 + r.uniform(-40, 40):.0f}" r="{r.uniform(4, 9):.1f}" fill="{MILK}"/>'
        return o
    F = Shot(3.0, cc, midF, cam=cam_push(1.0, 1.05, 540, 700, 3.0), light=dict(rim=(0, 0), ambient=(1.0, 1.0, 1.0)), sun=SUN_H, bloom=0.5)

    # G: the pool by the plain: the milk pours in; Shirin and Lady A watch, Farhad stands at the right: "Look, my queen!…"
    camG = cam_push(1.0, 1.04, 560, 1900, 4.0, 0, 0, LIFT, LIFT)
    LG = L(AU.ARRIVE, "p6s4e")
    lvl = lambda t: ease((t - 0.6) / 3.2)

    def midG(t):
        sq = P(turn=-0.25, gx=-0.55, gy=0.4, smile=0.3 + 0.4 * ease((t - 1.0) / 0.6), brow=0.6, armL="relaxed", armR="chest", wind=0.5,
               blink=blink_at(t, 53), breathe=math.sin(t * 2))
        lq = tp(LG, t, 54, turn=-0.3, gx=-0.7, gy=0.3, smile=0.6, brow=0.7, armR="point" if 0.2 < t < 2.4 else "relaxed", armL="relaxed", wind=0.5)
        fq = P(turn=-0.3, gx=-0.6, gy=0.4, smile=0.25, brow=0.4, armL="relaxed", wind=0.5, blink=blink_at(t, 55),
               breathe=math.sin(t * 2), **{k: v for k, v in pick_on_shoulder(False).items() if k != "armL"})
        return (shadow(940, 1640, 0.36) + at_feet(FARHAD, fq, t, 940, 1640, 0.36)
                + shadow(820, 1660, 0.4) + at_feet(SHIRIN, sq, t, 820, 1660, 0.4)
                + shadow(705, 1676, 0.38) + at_feet(LADY_A, lq, t, 705, 1676, 0.38))
    G = Shot(4.0, hd, midG, cam=camG, bg_par=1.0, light=DAYH, sun=SUN_H, bloom=0.6,
             pre_fx=[hills_fx(camG, one, lambda t: 1.0, one, lvl, lambda t: 1.0)], fx=[Petals(8, 402)])
    return [A, B, C, D, E, F, G]


# ================================================================ S5 the earrings (77.6-105.0)
def s5():
    cb = hills_close("day", 8)
    # A: Shirin close by the pool, delighted: "Master Farhad, you did it in one month! No one else could do this."
    LA = L(AU.PRAISE, "p6s5a")
    A = Shot(5.8, cb, lambda t: shirin_close(t, LA, 61, x=600, y=920, gx=-0.65, gy=-0.05, smile=0.6, brow=0.75, furrow=-0.4,
                                             armR=("ik", -330, 60, "down") if 0.4 < t < 2.8 else "chest", openR=True, wind=0.5),
             cam=cam_push(1.0, 1.05, 560, 860, 5.8), light=DAYH, sun=SUN_H, bloom=0.6)

    # B: the two of them by the pool: she holds out her earrings: "Please, take my earrings… as my thanks."; he takes them
    LB = L(AU.GIVE, "p6s5b")
    give = AU.GIVE_T - AU.GIVE
    SXN, SYN, SSN = 700, 640, 0.72          # Shirin: neck x, y, scale (her body runs out of the frame below)
    FXN, FYN, FSN = 330, 560, 0.72          # Farhad
    meet = (520, 880)

    def midB(t):
        reach = ease((t - 0.3) / 0.7)
        sy_ = SYN + FEET * SHIRIN["bs"] * SSN
        fy_ = FYN + FEET * FARHAD["bs"] * FSN
        s_rest = hand_at(SHIRIN, "chest", -1, SXN, sy_, SSN)
        s_tgt = (lerp(s_rest[0], meet[0] + 30, reach), lerp(s_rest[1], meet[1], reach))
        if t > give:
            back = ease((t - give) / 0.6)
            s_tgt = (lerp(meet[0] + 30, s_rest[0], back), lerp(meet[1], s_rest[1], back))
        armR = feet_ik(SHIRIN, SXN, sy_, SSN, *s_tgt, down="auto")
        sq = tp(LB, t, 62, turn=-0.35, gx=-0.75, gy=0.25 if t < give else 0.0, smile=0.45, brow=0.55, furrow=-0.2, armR=armR,
                propR="earrings" if t < give else None, armL="relaxed", wind=0.5)
        f_rest = hand_at(FARHAD, "relaxed", 1, FXN, fy_, FSN)
        f_reach = ease((t - (give - 0.8)) / 0.7)
        f_tgt = (lerp(f_rest[0], meet[0] - 20, f_reach), lerp(f_rest[1], meet[1] + 10, f_reach))
        if t > give:
            up = ease((t - give) / 0.7)
            f_tgt = (lerp(meet[0] - 20, FXN + 60, up), lerp(meet[1] + 10, FYN + 260, up))
        armL = feet_ik(FARHAD, FXN, fy_, FSN, *f_tgt, down="auto")
        fq = P(turn=0.35, gx=0.75 if t < give else 0.4, gy=0.0 if t < give else 0.5, brow=0.7, furrow=-0.3, smile=0.0, sad=0.15, armL=armL,
               propL="earrings" if t >= give else None, armR="relaxed", wind=0.5, blink=blink_at(t, 63), breathe=math.sin(t * 2))
        return at_neck(FARHAD, fq, t, FXN, FYN, FSN) + at_neck(SHIRIN, sq, t, SXN, SYN, SSN)
    camB = cam_push(1.0, 1.04, 520, 860, 4.0)
    B = Shot(4.0, cb, midB, cam=camB, light=DAYH, sun=SUN_H, bloom=0.6,
             fx=[Glints(lambda t: cam_xy(camB, t, *meet), lambda t: 0.9 * ease((t - 0.8) / 0.4) * (1 - ease((t - give - 0.3) / 0.4)))])

    # C: Farhad close with the earrings in his hand; he looks at them, then at her: "I did not do it for gold, my queen."
    LC = L(AU.GOLD, "p6s5c")
    C = Shot(3.2, cb, lambda t: farhad_holding(t, LC, 64, look=ease((t - 0.1) / 0.4), sad=0.3, smile=0.05, brow=0.6, furrow=0.1),
             cam=cam_push(1.0, 1.05, 520, 860, 3.2), light=DAYH, sun=SUN_H, bloom=0.6)

    # D: insert: his big hand lays the earrings on the stones at her feet, and goes (narration)
    pv = kbgc("paving_close", kbg.paving_close)
    lay = (540, 820)

    def midD(t):
        down = ease(t / 1.1)
        let_go = ease((t - 1.15) / 0.3)
        away = ease((t - 1.6) / 0.9)
        fx_, fy_ = lay[0] - 30 - 640 * away + lerp(-260, 0, down), lay[1] - 70 - 420 * away + lerp(-300, 0, down)
        o = hem_and_boots(540, 520, 1.15)
        if t > 1.2:
            o += earrings_lying(lay[0], lay[1], 1.7, glint=0.6 + 0.4 * math.sin(t * 6))
        else:
            o += f'<g transform="translate({fx_ + 14:.1f},{fy_ + 26:.1f}) scale(2.2)">' + _earrings_hanging(t) + '</g>'
        o += big_hand(fx_, fy_, open_=let_go, s=1.15, ang=lerp(40, 30, away))
        return o
    D = Shot(2.8, pv, midD, cam=cam_push(1.0, 1.03, 540, 700, 2.8), light=dict(rim=(0, 0), ambient=(1.0, 0.98, 0.95)), sun=SUN_H, bloom=0.6)

    # E: wide by the pool: Farhad turns and walks away towards the hills; Shirin looks after him, the earrings glinting at her feet
    hd = hills("day")
    camE = cam_push(1.0, 1.03, 560, 1900, 5.6, 0, 0, LIFT, LIFT)

    def midE(t):
        u = max(0.0, t - 0.6)
        fx_ = 600 - 135 * u
        fq = P(legs="walk" if t > 0.6 else "stand", phase=t * 4.0, turn=-0.4, gx=-0.85, gy=0.3, sad=0.4, brow=0.5, armL="relaxed", armR="relaxed",
               wind=0.6, blink=blink_at(t, 65), breathe=math.sin(t * 2))
        sq = P(turn=-0.25, gx=-0.7, gy=0.1, sad=0.3, brow=0.7, furrow=-0.3, armL="relaxed", armR="chest", wind=0.6, blink=blink_at(t, 66),
               breathe=math.sin(t * 2))
        lq = P(turn=-0.2, gx=-0.6, gy=0.1, sad=0.2, brow=0.6, armL="chest", armR="relaxed", wind=0.6, blink=blink_at(t, 67), breathe=math.sin(t * 2))
        o = earrings_lying(660, 1670, 0.28, glint=0.5 + 0.5 * math.sin(t * 5))
        o += shadow(860, 1650, 0.38) + at_feet(LADY_A, lq, t, 860, 1650, 0.38)
        o += shadow(740, 1662, 0.4) + at_feet(SHIRIN, sq, t, 740, 1662, 0.4)
        o += shadow(fx_, 1690, 0.36) + at_feet(FARHAD, fq, t, fx_, 1690, 0.36)
        return o
    E = Shot(5.6, hd, midE, cam=camE, bg_par=1.0, light=DAYH, sun=SUN_H, bloom=0.6, fade_out=0.6,
             pre_fx=[hills_fx(camE, lambda t: 1.0, lambda t: 1.0, lambda t: 1.0, lambda t: 1.0, lambda t: 0.6)])

    # F: dusk on the hilltop: Farhad alone in the wind, calling her name to the hills (narration)
    pd = plateau("dusk")

    def midF(t):
        call = ease((t - 2.0) / 0.6) * (1 - ease((t - 4.8) / 0.6))
        q = P(turn=0.3, gx=0.75, gy=-0.3, sad=0.5, brow=0.9, furrow=-0.4, mouth_o=0.6 * call, armL=(lerp(10, 70, call), lerp(18, 6, call)), openL=call > 0.5,
              armR="chest", wind=1.0, blink=0.0, breathe=math.sin(t * 2))
        return at_feet(FARHAD, q, t, 560, 1330, 0.5)
    F = Shot(6.0, pd, midF, cam=cam_push(1.0, 1.06, 560, 1000, 6.0), light=DUSKH, sun=SUN_DUSKH, bloom=0.8, fade_in=0.5, fade_out=0.6,
             fx=[Motes(40, 501, (255, 220, 190), (0, 300, W, 1500), (-60, -4), amax=70)])
    return [A, B, C, D, E, F]


def _earrings_hanging(t):
    """the earrings hanging from a fist (the prop drawn on its own, at the origin)"""
    from chars import prop
    return prop(Ctx(1.0), "earrings", 0, 0, 0, t)


# ================================================================ S6 the rumour, Khosrow's jealousy (105.0-131.2, end card 126.0)
def s6():
    bz = kbgc("bazaar", bgs.bazaar)
    bzb = kbgc("bazaar", bgs.bazaar, 8)
    # A: the bazaar of Mada'in: the palace maid tells a merchant: "Have you heard? Farhad the stone-cutter loves Queen Shirin!"
    LA = L(AU.BAZAAR, "p6s6a")

    def midA(t):
        mq = tp(LA, t, 71, turn=0.3, gx=0.7, gy=0.0, smile=0.5, brow=0.8, furrow=-0.2, armL="relaxed", armR="chest" if t < 1.0 else "offer", openR=True, wind=0.2)
        cq = P(turn=-0.3, gx=-0.7, gy=0.0, smile=0.2, brow=0.6, armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, 72), breathe=math.sin(t * 2))
        return at_neck(MAID, mq, t, 360, 800, 0.78) + at_neck(MERCHANT, cq, t, 760, 760, 0.8)
    A = Shot(4.6, bz, midA, cam=cam_push(1.0, 1.04, 540, 900, 4.6), light=BAZL, bloom=0.5, fade_in=0.3)

    # B: the merchant close, wide-eyed: "They say he calls her name to the mountains… day and night."
    LB = L(AU.MERCH, "p6s6b")
    B = Shot(3.8, bzb, lambda t: at_neck(MERCHANT, tp(LB, t, 73, turn=-0.25, gx=-0.6, gy=-0.1, smile=0.3, brow=0.9, furrow=-0.3,
                                                         armR="raise" if 0.6 < t < 2.6 else "relaxed", openR=True, armL="relaxed", wind=0.2), t, 540, 1000, 1.0),
             cam=cam_push(1.0, 1.04, 540, 860, 3.8), light=BAZL, bloom=0.5)

    # C: Khosrow's hall at night: the courtier bends to the king on his throne: "My king… the whole city is talking…"
    hn = hall_night()
    LC = L(AU.KING, "p6s6c")

    def midC(t):
        cq = tp(LC, t, 74, turn=-0.35, gx=-0.7, gy=0.1, smile=0.1, brow=0.4, furrow=0.3, nod=8, armL="relaxed", armR="chest", wind=0.0)
        return khosrow_on_throne(t, 75, smile=0.0, gy=0.1, gx=0.4, brow=lerp(0.3, -0.6, ease((t - 3.0) / 0.8)), furrow=lerp(0.3, 1.6, ease((t - 3.0) / 0.8))) + at_feet(COURTIER, cq, t, 720, 1190, 0.34)
    C = Shot(5.4, hn, midC, cam=cam_push(1.0, 1.12, 560, 900, 5.4), light=HALLN, grade="night", bloom=0.6, fade_in=0.4)

    # D: Khosrow close, jealous: "A stone-cutter…? In love with Shirin?"
    hnb = hall_night_blur(8)
    LD = L(AU.JEALOUS, "p6s6d")
    D = Shot(4.4, hnb, lambda t: khosrow_close(t, LD, 76, gx=0.5 if t < 1.6 else -0.2, gy=0.0 if t < 1.6 else 0.3,
                                               brow=lerp(0.6, -1.2, ease((t - 1.2) / 0.6)), furrow=lerp(0.2, 2.4, ease((t - 1.2) / 0.6)),
                                               smile=lerp(0.0, -0.4, ease((t - 1.2) / 0.6)), sad=0.0, turn=0.2),
             cam=cam_push(1.0, 1.05, 540, 880, 4.4), light=HALLN, grade="night", bloom=0.6)

    # E: Khosrow close, cold: "Bring this Farhad to me."
    LE = L(AU.SEND, "p6s6e")
    E = Shot(2.8, hnb, lambda t: khosrow_close(t, LE, 77, gx=-0.7, gy=0.0, brow=-1.4, furrow=2.8, smile=-0.5, turn=-0.25,
                                               armR="point" if t > 0.2 else "relaxed"),
             cam=cam_push(1.04, 1.1, 540, 880, 2.8), light=HALLN, grade="night", bloom=0.6, fade_out=0.3)

    # F: the end card over Mount Bisotun at night: the great rock, still uncut, waiting
    bis = kbgc("bisotun_night", lambda: kbg.bisotun("night"))
    camF = cam_push(1.0, 1.08, 700, 900, 5.2)
    F = Shot(5.2, bis, None, cam=camF, light=NIGHTM, grade="night", bloom=0.7, fade_in=0.4, fade_out=1.0,
             fx=[Glow(lambda t: cam_xy(camF, t, *kbg.BIS_MOON), 240, (210, 225, 255), 0.28)])
    return [A, B, C, D, E, F]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
