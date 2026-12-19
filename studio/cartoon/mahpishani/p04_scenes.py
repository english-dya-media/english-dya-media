"""Part 4 · The Stepsister — 2D cartoon. Timing matches mahpishani/p04_audio.py
(scene starts s1 0, s2 5.8, s3 10.4, s4 28.2, s5 45.2, s6 73.0, s7 82.8, s8 94.0, s9 108.2, s10 126.6; end card 141.4; total 146.4).
New here: the stepsister at 16 (cast STEPSISTER_16) and her donkey's tail (STEPSISTER_TAIL: chars spec donkey_tail, pose tail 0..1 and
tail_wag), her festival look (STEPSISTER_FEST: the tail still hangs out under the veil) and Molla Baji's (MOLLA_BAJI_FEST). Scene helpers:
`flop` (the tail flopping out: tail and tail_wag over time), `doorway_glow` (lamplight behind a person in a doorway), `flying_pot`/`shards`
(pots knocked off the shelves and smashed), `smoke_puff` (a puff of golden smoke or a cloud of steam), `bolster`/`quilt` (a sickbed),
`brow_cloth` (a wet cloth folded on a forehead), `sack` (a sack of grain held and tipped), `grain_stream`, `grain_heap` (rice and lentils on
a cloth), `small_jar` and `earth_mound` (the little jar buried under the pomegranate tree), `petals` (pomegranate petals falling)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, mouth
from chars import pose, FEET, OUT, fmt, arm_between
from stage import at_neck, at_feet, Glow, lw_for, fire_svg, rising
import bgs, mbg
from cast import *
from mp_cow import ycow, cow_face
from p01_scenes import (P, cam_xy, neck_ik, feet_neck, seat_neck, head_xy, eye_xy, mp, zoomed, yard, glint, flash, rays, lamp_light, pigeons,
                        NIGHT_L, MORNING, MORNING_CLOSE, DUSK_L, DAY, LIFT)
from p02_scenes import (cow_at, cow_point, wellb, cotton_ball, tuft, rope, tear, shake, lip, behind_well, sweeper, let_go, WELLB_L, CLOSE_L,
                        CX2, CF2, CS2)
from p03_scenes import (well_door, house_door_open, waterfall, splash_drops, dust_puffs, fire_at, house, zhouse, house_mix, shaft_wall,
                        climber, GB, CAM_DOOR, DIV_K, HEARTH_L, HEARTH_NEAR, CLOSE_FIRE, MESSY_L, DOOR_L, YNIGHT)
import p04_audio as AU

G16 = GIRL_16
GM = GIRL_MOON
DV = OLD_DIV
SS = STEPSISTER_16             # the stepsister before the yellow water
ST = STEPSISTER_TAIL           # after it: the donkey's tail
SF = STEPSISTER_FEST
MB = MOLLA_BAJI
MBF = MOLLA_BAJI_FEST


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    return [(i, [t for lid, t in AU.LINES if lid == i][0] - t0) for i in ids]


def flop(t, t0, dur=0.25, amp=1.3):
    """the donkey's tail flopping out from under the scarf at t0: (tail 0..1, tail_wag), a springy wobble that dies away"""
    u = t - t0
    if u <= 0:
        return 0.0, 0.0
    return ease(u / dur), amp * math.exp(-2.4 * u) * math.sin(13 * u)


# ---------------------------------------------------------------- lights
DUSK_CLOSE = dict(rim=(6, -2), rim_col=(1.0, 0.62, 0.38), rim_str=0.8, ramp=(0, W, 0.86, 1.06), ambient=(0.98, 0.88, 0.88))
NIGHT_LAMP = dict(lamp_light(380, 1400, r=1000), ambient=(0.78, 0.76, 0.9))
MOON_FACE = dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.76, 0.8, 0.98), point=(330, 700, 800, 0.85, 1.2, (0.8, 0.88, 1.0)))
WELL_DAY = dict(rim=(5, -3), rim_col=(1.0, 0.94, 0.78), rim_str=0.6, ramp=(0, W, 0.96, 1.04))
FIRE_L = dict(rim=(-6, -2), rim_col=(1.0, 0.66, 0.36), rim_str=0.85, ramp=(0, W, 1.12, 0.8), ambient=(1.0, 0.9, 0.84))
DAWN_L = dict(rim=(6, -2), rim_col=(1.0, 0.74, 0.62), rim_str=0.7, ramp=(0, W, 0.88, 1.04), ambient=(0.9, 0.88, 0.98))


# ---------------------------------------------------------------- small drawings
def doorway_glow(x, y, r=520, a=0.42):
    """warm lamplight behind a person standing in a doorway (a Glow at a fixed screen point)"""
    return Glow(lambda t: (x, y), r, (255, 176, 96), a)


def flying_pot(x0, y0, x1, y1, u, h=70, col="#b86a3a", kind=0, spin=300, arc=120):
    """a pot knocked off a shelf: along an arc from (x0, y0) to (x1, y1), turning (u 0..1); nothing once it lands"""
    if not 0 <= u < 1:
        return ""
    x = lerp(x0, x1, u); y = lerp(y0, y1, u * u) - arc * math.sin(math.pi * u) * (1 - u)
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({spin * u:.1f})">' + mbg._pot(0, h / 2, h, col, "#4a2a14", kind) + '</g>'


def shards(x, y, k=1.0, seed=0, s=1.0, col="#b86a3a"):
    """the pieces of a broken pot on the floor around (x, y), thrown out as k goes 0..1"""
    if k <= 0:
        return ""
    r = random.Random(seed); o = ""
    for j in range(7):
        a = r.uniform(-math.pi, 0) if j % 3 else r.uniform(0, math.pi)
        d = r.uniform(20, 90) * s * ease(min(1.0, k * 1.4))
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * 0.3
        w = r.uniform(12, 26) * s
        o += (f'<path d="M {px - w / 2:.1f} {py:.1f} L {px + r.uniform(-4, 4) * s:.1f} {py - w * 0.7:.1f} L {px + w / 2:.1f} {py + 2:.1f} Z" '
              f'fill="{col}" stroke="{OUT}" stroke-width="2" transform="rotate({r.uniform(-40, 40):.0f},{px:.1f},{py:.1f})"/>')
    return o


def smoke_puff(x, y, u, col="#ffd860", n=9, seed=0, r0=20, r1=150, a=0.85):
    """a puff of smoke from (x, y): round clouds that swell and fade (u 0..1)"""
    if not 0 < u < 1:
        return ""
    r = random.Random(seed); fid = f"smk{seed}"
    o = f'<defs><filter id="{fid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter></defs><g filter="url(#{fid})">'
    for j in range(n):
        ang = r.uniform(0, 2 * math.pi); dist = r.uniform(0.2, 1.0) * r1 * 0.6 * ease(min(1.0, u * 2))
        rr = lerp(r0, r1 * r.uniform(0.5, 0.9), ease(min(1.0, u * 1.6)))
        op = a * (1 - u) ** 1.2
        o += f'<circle cx="{x + math.cos(ang) * dist:.1f}" cy="{y + math.sin(ang) * dist * 0.7 - 40 * u:.1f}" r="{rr:.1f}" fill="{col}" opacity="{op:.2f}"/>'
    return o + '</g>'


def bolster(x, y, w=300, h=110, col="#8a2a4a"):
    """a long round cushion lying across behind a seated person: centre (x, y)"""
    return (f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}" fill="{col}" stroke="{OUT}" stroke-width="4"/>'
            f'<ellipse cx="{x - w / 2 + h * 0.3:.0f}" cy="{y:.0f}" rx="{h * 0.3:.0f}" ry="{h / 2 - 4:.0f}" fill="#e0b84a" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M {x - w / 2 + 40:.0f} {y - h / 4:.0f} H {x + w / 2 - 30:.0f}" stroke="#c45a7a" stroke-width="6" opacity="0.6"/>')


def quilt(x0, y0, x1, y1, col="#5a2a72", edge="#e0b84a", bump=0.0):
    """a thick quilt over the legs of someone sitting up in bed: its top edge from (x0, y0) to (x1, y0), down to y1"""
    mx = (x0 + x1) / 2
    d = (f"M {x0} {y0 + 20} C {x0 + 40} {y0 - 30 - bump}, {mx - 60} {y0 - 50 - bump}, {mx} {y0 - 30 - bump} C {mx + 80} {y0 - 14}, {x1 - 60} {y0 - 40}, {x1} {y0} "
         f"C {x1 + 60} {y0 + 120}, {x1 + 120} {(y0 + y1) / 2:.0f}, {x1 + 160} {y1} L {x0 - 120} {y1} C {x0 - 80} {(y0 + y1) / 2:.0f}, {x0 - 40} {y0 + 120}, {x0} {y0 + 20} Z")
    o = f'<path d="{d}" fill="{col}" stroke="{OUT}" stroke-width="5"/>'
    for k in range(1, 4):         # stitched lines of the quilting
        yy = y0 + (y1 - y0) * k / 4
        o += f'<path d="M {x0 - 10} {yy:.0f} C {mx - 100} {yy - 16:.0f}, {mx + 100} {yy - 16:.0f}, {x1 + 10} {yy:.0f}" stroke="#7a4a92" stroke-width="4" fill="none" stroke-dasharray="14 10"/>'
    o += f'<path d="M {x0 + 10} {y0 + 10} C {x0 + 40} {y0 - 30 - bump}, {mx - 60} {y0 - 44 - bump}, {mx} {y0 - 24 - bump} C {mx + 80} {y0 - 8}, {x1 - 60} {y0 - 34}, {x1 - 10} {y0 + 4}" stroke="{edge}" stroke-width="8" fill="none" opacity="0.9"/>'
    return o


def brow_cloth(S, x, yn, s, q):
    """a wet white cloth folded over the forehead (a sick person's), in head coordinates"""
    cx, cy = head_xy(S, x, yn, s, 0, -246, q)
    w, h = 178 * s * S["hs"], 40 * s * S["hs"]
    return (f'<g transform="rotate({q.get("tilt", 0.0):.1f},{cx:.1f},{cy:.1f})">'
            f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h * 0.35:.1f}" fill="#f4f6f8" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M {cx - w * 0.42:.1f} {cy + h * 0.1:.1f} H {cx + w * 0.42:.1f}" stroke="#c8d4e0" stroke-width="{h * 0.18:.1f}" opacity="0.8"/>'
            f'<path d="M {cx + w * 0.3:.1f} {cy + h / 2:.1f} q 2 10 0 16" stroke="#cfe6ff" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.8"/></g>')


def sack(x, y, ang=0.0, s=1.0, col="#c8a46a", dark="#8a6a3a", fill="#f4efe2", spill=0.0):
    """a sack of grain held at its middle (x, y), turned by ang (0: mouth up, 90: mouth to the right); spill 0..1 shows the grain at its mouth"""
    o = (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
         f'<path d="M -62 -64 C -86 -20, -84 60, -56 84 C -20 100, 20 100, 56 84 C 84 60, 86 -20, 62 -64 C 30 -80, -30 -80, -62 -64 Z" fill="{col}" stroke="{OUT}" stroke-width="4"/>'
         f'<path d="M -40 -40 C -52 0, -50 40, -36 64 M 0 -50 C -4 0, -2 50, 4 80 M 40 -40 C 50 0, 48 40, 34 64" stroke="{dark}" stroke-width="3" fill="none" opacity="0.6"/>'
         f'<path d="M -44 -70 C -30 -96, 30 -96, 44 -70 C 30 -62, -30 -62, -44 -70 Z" fill="{dark}" stroke="{OUT}" stroke-width="3"/>')
    if spill > 0:
        o += f'<ellipse cx="0" cy="-74" rx="{34 * spill:.1f}" ry="{8 * spill:.1f}" fill="{fill}" stroke="{OUT}" stroke-width="2"/>'
    return o + '</g>'


def sack_mouth(x, y, ang, s=1.0):
    """where the grain leaves a sack drawn by sack(x, y, ang, s)"""
    a = math.radians(ang)
    return x + 84 * s * math.sin(a), y - 84 * s * math.cos(a)


def grain_stream(x0, y0, x1, y1, t, k=1.0, cols=("#f6f2e6",), seed=0, w=26):
    """grains pouring from (x0, y0) down to (x1, y1): little dots running along a falling curve (k 0..1: how thick)"""
    if k <= 0.02:
        return ""
    r = random.Random(seed); o = ""
    n = int(46 * k)
    for j in range(n):
        u = (r.random() + t * 1.6) % 1.0
        px = lerp(x0, x1, u) + (r.random() - 0.5) * w * (0.4 + u)
        py = lerp(y0, y1, u * u * 0.6 + u * 0.4)
        c = cols[j % len(cols)]
        o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="5" ry="3.2" transform="rotate({r.uniform(0, 180):.0f},{px:.1f},{py:.1f})" fill="{c}" stroke="#6a5a40" stroke-width="1"/>'
    return o


def grain_heap(x, base, w, h, rice=1.0, lentils=0.0, seed=0, cloth=True):
    """a heap of rice (and lentils mixed in) on a white cloth spread on the ground: (x, base) the middle of its foot; rice/lentils 0..1
    say how much of each has been poured"""
    o = ""
    if cloth:
        o += (f'<path d="M {x - w * 0.95:.0f} {base + 26} L {x - w * 0.7:.0f} {base - 40} L {x + w * 0.72:.0f} {base - 44} L {x + w * 0.98:.0f} {base + 24} Z" '
              f'fill="#f2ece0" stroke="{OUT}" stroke-width="4"/>'
              f'<path d="M {x - w * 0.88:.0f} {base + 16} L {x - w * 0.66:.0f} {base - 32} L {x + w * 0.68:.0f} {base - 36} L {x + w * 0.9:.0f} {base + 14} Z" '
              f'fill="none" stroke="#c84a3a" stroke-width="4" stroke-dasharray="18 8"/>')
    k = min(1.0, 0.65 * rice + 0.45 * lentils)
    if k <= 0.02:
        return o
    hw, hh = w * 0.62 * (0.35 + 0.65 * k), h * k
    d = (f"M {x - hw:.1f} {base:.1f} C {x - hw * 0.7:.1f} {base - hh * 0.6:.1f}, {x - hw * 0.3:.1f} {base - hh:.1f}, {x:.1f} {base - hh:.1f} "
         f"C {x + hw * 0.3:.1f} {base - hh:.1f}, {x + hw * 0.7:.1f} {base - hh * 0.6:.1f}, {x + hw:.1f} {base:.1f} Z")
    tint = "#e6dcc4" if lentils < 0.3 else "#d8b08a"
    o += f'<path d="{d}" fill="{tint}" stroke="{OUT}" stroke-width="3.5"/>'
    r = random.Random(seed)
    for j in range(int(150 * k)):
        u = r.uniform(-0.95, 0.95); v = r.random()
        px = x + u * hw * (1 - 0.35 * v)
        top = base - hh * (1 - abs(u) ** 1.6)
        py = lerp(base - 4, top + 6, v)
        lent = r.random() < (0.55 * lentils / max(0.2, rice * 0.6 + lentils * 0.55))
        if lent:
            o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.6" fill="#d8742a" stroke="#7a3a14" stroke-width="1"/>'
        else:
            o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="4.6" ry="2.4" transform="rotate({r.uniform(0, 180):.0f},{px:.1f},{py:.1f})" fill="#fbf8f0" stroke="#9a907a" stroke-width="0.8"/>'
    return o


def small_jar(x, base, s=1.0):
    """the little clay jar with a cloth tied over its mouth (for the bones): standing on its base at (x, base)"""
    h = 120 * s
    return (mbg._pot(x, base, h, "#b8643a", "#6a3a1e", 0) +
            f'<path d="M {x - 30 * s:.1f} {base - h - 4:.1f} C {x - 34 * s:.1f} {base - h - 30 * s:.1f}, {x + 34 * s:.1f} {base - h - 30 * s:.1f}, {x + 30 * s:.1f} {base - h - 4:.1f} '
            f'L {x + 36 * s:.1f} {base - h + 10 * s:.1f} C {x + 10 * s:.1f} {base - h + 18 * s:.1f}, {x - 10 * s:.1f} {base - h + 18 * s:.1f}, {x - 36 * s:.1f} {base - h + 10 * s:.1f} Z" '
            f'fill="#e8dcc0" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M {x - 34 * s:.1f} {base - h + 6 * s:.1f} C {x - 10 * s:.1f} {base - h + 12 * s:.1f}, {x + 10 * s:.1f} {base - h + 12 * s:.1f}, {x + 34 * s:.1f} {base - h + 6 * s:.1f}" '
            f'stroke="#3a6ab8" stroke-width="{6 * s:.1f}" fill="none"/>')


def earth_mound(x, base, w, k=1.0, col="#7a5236"):
    """the dug earth: a hole (k 0) filling up into a low mound (k 1)"""
    hole = (f'<ellipse cx="{x:.1f}" cy="{base:.1f}" rx="{w * 0.5:.1f}" ry="{w * 0.12:.1f}" fill="#2a1a10" opacity="{1 - k:.2f}"/>')
    hh = w * 0.16 * k
    mound = (f'<path d="M {x - w * 0.6:.1f} {base + 4:.1f} C {x - w * 0.4:.1f} {base - hh:.1f}, {x + w * 0.4:.1f} {base - hh:.1f}, {x + w * 0.6:.1f} {base + 4:.1f} Z" '
             f'fill="{col}" stroke="{OUT}" stroke-width="3"/>' if k > 0.05 else "")
    side = (f'<path d="M {x + w * 0.55:.1f} {base + 6:.1f} C {x + w * 0.7:.1f} {base - 40 * (1 - k):.1f}, {x + w * 1.0:.1f} {base - 40 * (1 - k):.1f}, {x + w * 1.15:.1f} {base + 6:.1f} Z" '
            f'fill="{col}" stroke="{OUT}" stroke-width="3"/>' if k < 0.95 else "")
    return hole + mound + side


def petals(t, x0, y0, n=8, seed=0, col="#e83a30"):
    """pomegranate petals drifting down"""
    r = random.Random(seed); o = ""
    for j in range(n):
        u = (t * 0.12 + r.random()) % 1.0
        px = x0 + r.uniform(-80, 260) + 60 * math.sin(t * 1.3 + j)
        py = y0 + u * 900
        a = t * 90 + j * 40
        o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="9" ry="5" transform="rotate({a:.0f},{px:.1f},{py:.1f})" fill="{col}" opacity="{0.9 * (1 - u):.2f}"/>'
    return o


def pot_at_shelf(x, base, h, col, kind, gone):
    """a pot standing on a shelf until it is knocked off"""
    return "" if gone else mbg._pot(x, base, h, col, "#4a2a14", kind)


# ================================================================ S1 the hook (0-5.8): "Do I shine like the moon?" — the tail
def s1():
    dur = AU.S["s2"]
    LA = L(0.0, "p4s1a")
    bg = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 640, 1000, 1.7, 8)
    x, yn, s = 540, 1060, 1.3

    def mid(t):
        pull = ease((t - AU.H_PULL) / 0.6)
        tail, wag = flop(t, AU.FLOP1)
        look = ease((t - AU.CROSS1) / 0.3)
        crumple = ease((t - AU.BRAY1 - 0.5) / 0.4)
        wag += 0.9 * math.sin(t * 11) * max(0.0, 1 - abs(t - AU.BRAY1 - 0.5) / 0.8)
        hand = (lerp(600, 700, pull), lerp(760, 640, pull) + 80 * ease((pull - 0.8) / 0.2))
        q = talk_pose(LA, t, 401, dict(turn=0.2, gx=lerp(0.6, 0.35, look), gy=lerp(-0.1, -1.0, look), smile=1.0 * (1 - look) - 0.3 * crumple,
                                        brow=0.3 + 0.7 * look, furrow=0.2 - 0.8 * look + 0.3 * crumple, sad=0.9 * crumple, nod=-6 * (1 - look),
                                        veil=1.0 - pull, tail=tail, tail_wag=wag, armR=neck_ik(ST, x, yn, s, *hand, down=True) if pull < 0.98 else "relaxed",
                                        openR=pull < 0.98, armL="hip" if look < 0.5 else "chest", wind=0.15))
        if look > 0.3:
            q["mouth_o"] = max(q["mouth_o"], 0.55 * look * (1 - 0.3 * crumple) + 0.1 * crumple * math.sin(t * 14))
            q["blink"] = 0.0
        o = at_neck(ST, P(**q), t, x, yn, s)
        if crumple > 0:
            (ex1, ey1), (ex2, ey2) = eye_xy(ST, x, yn, s, q)
            o += tear(ex1 + 4, ey1 + 22, crumple) + tear(ex2 - 2, ey2 + 22, ease((t - AU.BRAY1 - 0.8) / 0.5))
        return o
    return [Shot(dur, bg, mid, cam=cam_push(1.0, 1.06, 540, 840, dur), light=DUSK_CLOSE, grade="warm", bloom=0.5, fade_in=0.3, fade_out=0.4)]


# ================================================================ S2 the title (5.8-10.4): the old well in the meadow, a rope hanging into it
def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    cx, rim, hw = mbg.WELL
    cam = cam_push(1.06, 1.12, 540, LIFT, dur)

    def mid(t):
        sway = 6 * math.sin(t * 1.1)
        return rope((540, 600), (540 + sway, 1150), sag=0, col="#b8a47e", w=5) + pigeons(t, 1000, 380, n=3, s=0.8, dx=-150, dy=-8, seed=8)
    return [Shot(dur, mp("well_day", lambda: mbg.well("day")), mid, fg=mp("wellfront_day", lambda: mbg.well_front("day")), cam=cam, bg_par=1.0,
                 light=WELL_DAY, grade="warm", bloom=0.5, fade_in=0.4, fade_out=0.4,
                 fx=[Motes(30, 410, (255, 244, 210), (0, 300, W, 1300), (-6, -3), amax=70)])]


# ================================================================ S3 the truth; Molla Baji's plan (10.4-28.2)
def s3():
    # A: the girl close, the moon blazing, Molla Baji's lamp at the right: "An old div gave it to me… at the bottom of the well."
    durA = AU.GREED - AU.TRUTH
    LA = L(AU.TRUTH, "p4s3a")
    bgA = zoomed("yard_night", lambda: mbg.yard("night"), 520, 1000, 1.6, 8)
    gx_, gyn, gs = 520, 1050, 1.25

    def poseA(t):
        return talk_pose(LA, t, 411, dict(turn=0.3, gx=0.7, gy=0.1, sad=0.3, brow=0.6, furrow=-0.2, nod=6, moon=1.0, armL=("ik", 34, 330),
                                           armR=("ik", -34, 340), wind=0.1))

    def midA(t):
        return at_neck(GM, P(**poseA(t)), t, gx_, gyn, gs)

    def moonA(t):
        x, y = head_xy(GM, gx_, gyn, gs, 0, -240, poseA(t))
        return x, y, 1.0
    A = Shot(durA, bgA, midA, cam=cam_push(1.0, 1.05, 540, 860, durA),
             light=dict(rim=(6, -2), rim_col=(1.0, 0.7, 0.42), rim_str=0.8, ambient=(0.8, 0.8, 0.96), point=(1060, 1200, 900, 0.7, 1.15, (1.0, 0.72, 0.45))),
             grade="night", bloom=0.6, fade_in=0.4,
             fx=[rays(moonA, n=10, length=340, col=(225, 236, 255), a=0.05, spin=0.05, seed=12),
                 Glow(lambda t: moonA(t)[:2], 120, (225, 238, 255), 0.22), Glow(lambda t: (1060, 1200), 380, (255, 180, 100), 0.3)])

    # B: Molla Baji close, lit by her lamp and the girl's cold light: shock turning into a greedy smile: "A div… who gives moons?"
    durB = AU.CALL - AU.GREED
    LB = L(AU.GREED, "p4s3b")
    bgB = zoomed("yard_night", lambda: mbg.yard("night"), 700, 1000, 1.7, 8)

    def midB(t):
        greed = ease((t - 0.3) / 0.8)
        q = tp(LB, t, 412, turn=-0.25, gx=-0.7 + 0.3 * greed, gy=0.1, brow=0.9 - 1.2 * greed, furrow=-0.4 + 1.2 * greed, smile=0.7 * greed, tilt=-4 * greed,
               nod=4 * greed, armR="hold_lantern", propR="lantern", armL="chest", wind=0.1)
        return at_neck(MB, q, t, 580, 1050, 1.2)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.06, 560, 860, durB), light=dict(lamp_light(380, 1400, r=1000), ambient=(0.82, 0.84, 1.0)),
             grade="fire", bloom=0.6, fx=[Glow(lambda t: (380, 1400), 260, (255, 190, 110), 0.45), Glow(lambda t: (0, 700), 420, (225, 238, 255), 0.3)])

    # C: the two of them: Molla Baji turns her head to the house and calls; the girl lowers her head
    durC = AU.SIS - AU.CALL
    LC = L(AU.CALL, "p4s3c")
    bgC = zoomed("yard_night", lambda: mbg.yard("night"), 560, 1060, 1.35, 5)

    def midC(t):
        turn = ease((t - 0.1) / 0.4)
        q = tp(LC, t, 413, turn=lerp(-0.2, 0.45, turn), gx=lerp(-0.5, 0.95, turn), gy=-0.1, smile=0.4, furrow=0.6, brow=0.2, armR="hold_lantern",
               propR="lantern", armL="hip", wind=0.1)
        gq = P(turn=0.3, gx=0.5, gy=0.7, sad=0.5, brow=0.5, nod=12, moon=1.0, armL=("ik", 34, 330), armR=("ik", -34, 340), wind=0.1,
               blink=blink_at(t, 414))
        return at_neck(GM, gq, t, 300, 1000, 0.8) + at_neck(MB, q, t, 660, 990, 0.84)

    def moonC(t):
        x, y = head_xy(GM, 300, 1000, 0.8, 0, -240, dict(turn=0.3, nod=12))
        return x, y, 0.7
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.04, 540, 900, durC), light=dict(lamp_light(560, 1200, r=1000), ambient=(0.76, 0.78, 0.96)),
             grade="night", bloom=0.7, fx=[Glow(lambda t: moonC(t)[:2], 160, (225, 238, 255), 0.35), Glow(lambda t: (560, 1210), 240, (255, 190, 110), 0.4)])

    # D: the stepsister (16) close in the lit doorway, arms crossed, pouting: "Me? Down a dirty old well?"
    durD = AU.DEAL - AU.SIS
    LD = L(AU.SIS, "p4s3d")
    bgD = zoomed("yard_night", lambda: mbg.yard("night"), 695, 1000, 1.8, 9)

    def midD(t):
        q = tp(LD, t, 415, turn=-0.3, gx=-0.8, gy=0.0, smile=-0.4, furrow=0.7, brow=0.4, nod=-8, tilt=-4, armL="chest", armR="chest", wind=0.05)
        return at_neck(SS, q, t, 560, 1060, 1.25)
    D = Shot(durD, bgD, midD, cam=cam_push(1.0, 1.05, 560, 860, durD), light=dict(rim=(0, -5), rim_col=(1.0, 0.72, 0.4), rim_str=0.9, ambient=(0.84, 0.78, 0.86)),
             grade="fire", bloom=0.6, fx=[doorway_glow(560, 640, 560, 0.4)])

    # E: Molla Baji takes her daughter's chin: "Do you want a moon on your forehead, or not?" — "A moon? …Yes!", a clap
    durE = AU.S["s4"] - AU.DEAL
    LE = L(AU.DEAL, "p4s3e")
    LE2 = L(AU.DEAL, "p4s3f")
    bgE = zoomed("yard_night", lambda: mbg.yard("night"), 640, 1000, 1.6, 8)
    mx_, myn, ms = 380, 1040, 1.05
    sx_, syn, ss = 730, 1050, 1.02
    gt = AU.GRIN_T - AU.DEAL

    def midE(t):
        offer = ease((t - 0.3) / 0.4) * (1 - ease((t - 2.4) / 0.4))
        mq = tp(LE, t, 416, turn=0.3, gx=0.7, gy=0.0, smile=0.6, furrow=0.3, brow=0.5, tilt=4 * offer, nod=-4 * offer,
                armR=(lerp(10, 70, offer), lerp(18, 40, offer)), openR=offer > 0.3, armL="hip", wind=0.05)
        wide = ease((t - 2.2) / 0.3)
        clap = math.sin(min(1.0, max(0.0, (t - gt) / 0.7)) * math.pi * 2)
        hands = 30 + 40 * abs(clap)
        sq = talk_pose(LE2, t, 417, dict(turn=-0.3, gx=-0.7, gy=0.0, smile=-0.2 + 1.1 * wide, brow=0.2 + 0.8 * wide, furrow=0.6 - 0.9 * wide,
                                          nod=-4 * wide, armL=("ik", hands, 250) if t > gt else "chest", armR=("ik", -hands, 250) if t > gt else "chest",
                                          wind=0.05))
        if wide > 0 and t < LE2[0][1]:
            sq["mouth_o"] = max(sq["mouth_o"], 0.3 * wide)
        o = at_neck(MB, P(**mq), t, mx_, myn, ms) + at_neck(SS, P(**sq), t, sx_, syn, ss)
        if wide > 0.5:
            (ex1, ey1), (ex2, ey2) = eye_xy(SS, sx_, syn, ss, sq)
            o += glint(ex1 + 6, ey1 - 6, max(0.0, math.sin((t - 2.3) * 5)), 20) + glint(ex2 + 6, ey2 - 6, max(0.0, math.sin((t - 2.4) * 5)), 18)
        return o
    E = Shot(durE, bgE, midE, cam=cam_push(1.0, 1.05, 540, 860, durE), light=dict(lamp_light(300, 1500, r=1100), ambient=(0.8, 0.78, 0.92)),
             grade="fire", bloom=0.6, fade_out=0.5, fx=[Glow(lambda t: (300, 1500), 300, (255, 190, 110), 0.4)])
    return [A, B, C, D, E]


# ================================================================ S4 down the well; the little door (28.2-45.2)
def s4():
    cxw, rim, hw = mbg.WELL
    # A: the well by day: the stepsister grumbles down the rope; Molla Baji beside the well, hands on her hips (narration)
    durA = AU.BOTTOM - AU.DOWN
    camA = cam_push(1.08, 1.12, 540, LIFT, durA)
    rx_ = cxw + 28

    def midA(t):
        u = ease((t - 0.8) / 3.4)
        yn = lerp(690, 1380, u) + 8 * math.sin(t * 6) * (0 < u < 1)
        s = 0.44
        q = P(turn=0.25, gx=0.8 - 0.4 * u, gy=-0.1, smile=-0.5, furrow=1.0, brow=-0.2, armR=("ik", -6, -470, "down"), armL=("ik", 8, -360, "down"), wind=0.3,
              mouth_o=0.22 * max(0.0, math.sin(t * 5)), blink=blink_at(t, 421))
        g = at_neck(SS, q, t, rx_ - 2, yn, s)
        mq = P(turn=-0.35, gx=-0.8, gy=0.4, smile=0.5, brow=0.3, armL="hip", armR="hip", wind=0.2, blink=blink_at(t, 422))
        o = rope((rx_, 600), (rx_ + 4 * math.sin(t * 2), 1500), sag=0, col="#b8a47e", w=5) + g
        return o + at_feet(MB, mq, t, 890, 1330, 0.46)
    A = Shot(durA, mp("well_day", lambda: mbg.well("day")), midA, fg=mp("wellfront_day", lambda: mbg.well_front("day")), cam=camA, bg_par=1.0,
             light=WELL_DAY, grade="warm", bloom=0.5, fade_in=0.4, fade_out=0.5,
             fx=[Motes(25, 423, (255, 244, 210), (0, 300, W, 1300), (-6, -3), amax=70)])

    x0, top, x1, sill = mbg.WB_DOOR
    gx_, gfeet, gs = GB
    gyn = feet_neck(SS, gfeet, gs)
    ROPE2 = 360
    # B1: the bottom of the well: she slides down into the beam of light, lands, looks round in disgust: "Ugh! It's dark and dirty down here!"
    durB1 = AU.KICK - AU.BOTTOM
    LB1 = L(AU.BOTTOM, "p4s4b")
    camB1 = cam_push(1.16, 1.2, 540, LIFT, durB1)
    land = AU.LAND_T - AU.BOTTOM

    def midB1(t):
        o = rope((ROPE2, -60), (ROPE2 + 6 * math.sin(t * 1.5) * (t > land), 1430), sag=0, col="#b8a47e", w=5)
        if t < land:
            yn = lerp(gyn - 500, gyn, ease(t / land))
            q = P(turn=0.1, gx=0.0, gy=0.6, brow=0.4, furrow=0.6, armR=("ik", 24, -470, "down"), armL=("ik", 38, -360, "down"), wind=0.3, blink=blink_at(t, 424))
            o += at_neck(SS, q, t, ROPE2 - 30 * gs * SS["bs"], yn, gs)
        else:
            dip = math.sin(min(1.0, (t - land) / 0.35) * math.pi) * 12
            look = math.sin(min(1.0, max(0.0, (t - land - 0.2) / 1.6)) * math.pi)
            dust = math.sin(t * 9) * ease((t - land - 1.9) / 0.2)
            q = talk_pose(LB1, t, 425, dict(turn=0.1 - 0.5 * look, gx=0.2 - 0.9 * look, gy=-0.4, smile=-0.6, furrow=0.9, brow=0.5,
                                             armL=arm_between(SS, let_go(SS, 38, -360, "chest", ease((t - land - 0.1) / 0.5), 1),
                                                              ("ik", 100 + 30 * dust, 420, "auto"), ease((t - land - 1.8) / 0.3), 1),
                                             armR=arm_between(SS, let_go(SS, 24, -470, "chest", ease((t - land) / 0.5), -1),
                                                              ("ik", -90 - 30 * dust, 430, "auto"), ease((t - land - 1.8) / 0.3), -1),
                                             wind=0.1))
            o += at_neck(SS, P(**q), t, gx_, gyn + dip, gs)
        return o
    B1 = Shot(durB1, wellb(), midB1, cam=camB1, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8, fade_in=0.4,
              fx=[Motes(40, 426, (220, 236, 255), (360, 0, 720, 1500), (2, 14), (1.2, 2.6), 110),
                  Glow(lambda t: cam_xy(camB1, t, (x0 + x1) / 2, sill - 40), 260, (255, 180, 90), 0.3)])

    # B2: she stomps to the little door and pounds on it with both fists: "Hey! Old div! Open this door!"
    durB2 = AU.OPEN - AU.KICK
    LB2 = L(AU.KICK, "p4s4c")
    cB2 = cam_push(1.27, 1.3, 540, LIFT, durB2)
    hits = [k - AU.KICK for k in AU.KICK_TS]

    def midB2(t):
        x = lerp(250, 330, ease(t / 0.4))
        hitL = max([max(0.0, 1 - abs(t - k) / 0.12) for k in hits])
        hitR = max([max(0.0, 1 - abs(t - k - 0.2) / 0.12) for k in hits])
        reach = ease((t - 0.25) / 0.2)
        handL = (lerp(x + 60, x0 + 26 - 30 * hitL, reach), lerp(gyn + 260, 960, reach))
        handR = (lerp(x + 40, x0 + 20 - 30 * hitR, reach), lerp(gyn + 280, 1010, reach))
        q = talk_pose(LB2, t, 427, dict(turn=0.45, gx=0.85, gy=0.0, smile=-0.7, furrow=1.0, brow=-0.6, legs="walk" if t < 0.4 else "stand", phase=t * 9,
                                         armL=neck_ik(SS, x, gyn, gs, *handL) if reach > 0.05 else "relaxed",
                                         armR=neck_ik(SS, x, gyn, gs, *handR) if reach > 0.05 else "relaxed", wind=0.1))
        return at_neck(SS, P(**q), t, x, gyn, gs)
    B2 = Shot(durB2, wellb(), midB2, cam=shake(cB2, hits, amp=5, dur=0.3), bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8,
              fx=[Glow(lambda t: cam_xy(cB2, t, (x0 + x1) / 2, sill - 30), 220, (255, 180, 90), 0.35)])

    # C: the door creaks open, warm light; the old div stoops out, frowning: "Who is banging on my door?!"; the stepsister steps back
    durC = AU.ME - AU.OPEN
    camC = CAM_DOOR(1.22, 1.26, durC)
    ct = AU.CREAK_T - AU.OPEN
    ot = AU.OUT_T - AU.OPEN
    LC = L(AU.OPEN, "p4s4d")

    def midC(t):
        k = ease((t - ct) / 1.0)
        back = ease((t - ct - 0.3) / 0.5)
        q = P(turn=0.4, gx=0.85, gy=-0.2 * back, brow=0.3 + 0.5 * back, furrow=0.6 - 0.4 * back, mouth_o=0.2 * back, armL="chest", armR="chest",
              legs="walk" if 0.3 < t - ct < 0.8 else "stand", phase=t * 8, wind=0.1, blink=blink_at(t, 428))
        o = well_door(k)
        u = ease((t - ot + 0.2) / 1.1)                                     # she comes from the side into the doorway, then her hand takes the frame
        if u > 0:
            dx_, dyn_ = lerp(960, 560, u), 1000 - 40 * u
            hv = ease((t - ot - 0.35) / 0.5)
            dq = talk_pose(LC, t, 429, dict(turn=-0.3, gx=-0.7, gy=0.4, nod=22, tilt=-6, brow=-0.3, furrow=1.0, smile=-0.4,
                                             armR=neck_ik(DV, dx_, dyn_, 0.56, lerp(dx_ - 70, x0 + 30, hv), lerp(1090, 900, hv), down=True), openR=True,
                                             armL="relaxed", wind=0.1))
            body = at_neck(DV, P(**dq), t, dx_, dyn_, 0.56)
            o += f'<clipPath id="dwc4"><path d="{mbg._pointed_arch(x0, x1, top, sill)}"/></clipPath><g clip-path="url(#dwc4)">{body}</g>'
        o += at_neck(SS, q, t, gx_ - 60 * back, gyn, gs)
        return o

    def door_light(t):
        return cam_xy(camC, t, (x0 + x1) / 2, (top + sill) / 2 + 100) if t > ct + 0.1 else None
    C = Shot(durC, wellb(), midC, cam=camC, bg_par=1.0, light=dict(DOOR_L, ambient=(0.72, 0.72, 0.84)), grade="night", bloom=0.9,
             fx=[Glow(door_light, 520, (255, 170, 80), 0.5), Motes(40, 430, (255, 210, 150), (300, 400, 800, 1400), (0, -10), (1.2, 2.8), 120)])

    # D: the stepsister close, hands on her hips, chin up: "Me! Now give me a moon!"
    durD = AU.S["s5"] - AU.ME
    LD = L(AU.ME, "p4s4e")
    bgD = zoomed("well_bottom", mbg.well_bottom, 330, 950, 1.7, 8)

    def midD(t):
        q = tp(LD, t, 431, turn=0.3, gx=0.7, gy=-0.3, smile=-0.3 + 0.5 * ease((t - 1.8) / 0.3), furrow=0.8, brow=0.1, nod=-8, armL="hip", armR="hip",
               wind=0.1)
        return at_neck(SS, q, t, 520, 1050, 1.3)
    D = Shot(durD, bgD, midD, cam=cam_push(1.0, 1.04, 540, 880, durD), light=dict(rim=(6, -2), rim_col=(1.0, 0.76, 0.45), rim_str=0.8, ambient=(0.84, 0.84, 0.92)),
             grade="fire", bloom=0.6, fade_out=0.5, fx=[Glow(lambda t: (1060, 900), 420, (255, 170, 80), 0.35)])
    return [A, B1, B2, C, D]


# ================================================================ S5 the div's house: the wreck, the hair, the rules (45.2-73.0)
DIV_MID = (560, 1300)            # the div in the middle of the room, in front of the door (x, feet)
SHELF_POTS = [(730, 700, 62, "#4a7aa0", 1), (820, 700, 56, "#b86a3a", 0), (930, 700, 60, "#c89a3a", 3), (760, 870, 66, "#8a4a2a", 0),
              (880, 870, 58, "#5a8a5a", 1), (990, 870, 64, "#b86a3a", 2)]


def sis_house(S, t, x, feet, q):
    return at_feet(S, q, t, x, feet, mbg.house_scale(feet))


def div_house(t, x, feet, q):
    return at_feet(DV, q, t, x, feet, mbg.house_scale(feet) * DIV_K)


def s5():
    # A: the clean house, the fire lit; the div sweeps her arm: "Hmph. This is my house. Knock it down! Break everything!"
    durA = AU.FINE - AU.KNOCK
    LA = L(AU.KNOCK, "p4s5a")
    camA = cam_push(1.16, 1.22, 620, LIFT, durA)

    def midA(t):
        sweep = math.sin(min(1.0, max(0.0, (t - 1.6) / 1.6)) * math.pi)
        q = talk_pose(LA, t, 441, dict(turn=-0.3 + 0.2 * sweep, gx=-0.7 + 0.8 * sweep, gy=0.35, brow=0.2, furrow=0.9, smile=0.0,
                                        armR=(lerp(20, 110, sweep), lerp(30, -10, sweep)), openR=sweep > 0.3, armL="hip", nod=6, wind=0.05))
        sq = P(turn=0.3, gx=0.6, gy=-0.3, smile=-0.3, furrow=0.6, brow=0.1, armL="chest", armR="chest", wind=0.05, blink=blink_at(t, 442))
        return fire_at(t) + house_door_open() + sis_house(SS, t, 440, 1330, sq) + div_house(t, 860, 1480, P(**q))
    A = Shot(durA, house("clean"), midA, cam=camA, bg_par=1.0, light=HEARTH_L, grade="fire", bloom=0.6, fade_in=0.4,
             fx=[Glow(lambda t: cam_xy(camA, t, *mbg.DH_FIRE), 380, (255, 150, 70), 0.35)])

    # B: the stepsister close, a nasty grin, cracking her knuckles: "Fine!"
    durB = AU.WRECK - AU.FINE
    LB = L(AU.FINE, "p4s5b")
    bgB = zhouse("clean", 480, 1000, 1.8, 8)

    def midB(t):
        crack = ease((t - 0.5) / 0.2)
        q = tp(LB, t, 443, turn=0.15, gx=0.3, gy=-0.1, smile=0.7, furrow=0.9, brow=-0.3, tilt=-5,
               armL=("ik", lerp(70, 18, crack), 240), armR=("ik", lerp(-70, -18, crack), 250), wind=0.05)
        return at_neck(SS, q, t, 540, 1050, 1.3)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 540, 860, durB), light=CLOSE_FIRE, grade="fire", bloom=0.5)

    # C: the wreck: she sweeps the pots off the shelves, they fly and smash; the stool; the jug of water on the fire: steam, dark (narration)
    durC = AU.HAIR - AU.WRECK
    camC = cam_push(1.1, 1.14, 560, LIFT, durC)
    crashes = [k - AU.WRECK for k in AU.CRASH_TS]
    dt = AU.DOUSE_T - AU.WRECK
    land = [(700, 1330), (640, 1390), (900, 1420), (590, 1350), (980, 1400), (760, 1440)]

    def midC(t):
        dq = P(turn=0.25, gx=0.4 + 0.5 * math.sin(t * 1.2), gy=0.3, smile=-0.3, furrow=1.0, brow=-0.3, armL="chest", armR="chest", wind=0.05,
               blink=blink_at(t, 449))
        o = fire_at(t, 1.0 - ease((t - dt) / 0.5)) + house_door_open() + div_house(t, 545, 1250, dq)
        o += smoke_puff(mbg.DH_FIRE[0], mbg.DH_FIRE[1] - 110, (t - dt) / 1.8, col="#5e6670", n=12, seed=444, r0=40, r1=280, a=0.5)
        for j, (px, py, h, col, kind) in enumerate(SHELF_POTS):
            tj = crashes[min(j, len(crashes) - 1)] - 0.45 + (0.25 if j >= len(crashes) else 0)
            u = (t - tj) / 0.45
            lx, ly = land[j]
            hx = lerp(720, 1010, 0.5 + 0.5 * math.sin(tj * 5.2))
            o += flying_pot(hx, py + 10, lx, ly - 20, u, h, col, kind, spin=(260 if j % 2 else -300), arc=90)
            o += shards(lx, ly, (t - tj - 0.45) / 0.3, seed=445 + j, s=1.3, col=col)
            o += dust_puffs(lx, ly, t, max(0.0, 1 - abs(t - tj - 0.6) / 0.6), seed=446 + j, n=3)
        # the jug thrown onto the fire
        ju = (t - (dt - 0.55)) / 0.55
        o += flying_pot(820, 980, mbg.DH_FIRE[0] + 20, mbg.DH_FIRE[1] - 40, ju, 64, "#a8643a", 3, spin=-420, arc=260)
        o += splash_drops(mbg.DH_FIRE[0], mbg.DH_FIRE[1] - 60, (t - dt) / 0.6, 12, seed=447, col="#cfe6ff", spread=140)
        # the stepsister at the shelves, swinging her arm along them; then she throws the jug
        sx, sfeet = 820, 1400
        ss = mbg.house_scale(sfeet); syn = feet_neck(SS, sfeet, ss)
        swing = 0.5 + 0.5 * math.sin(t * 5.2)
        throw = ease((t - (dt - 0.9)) / 0.35)
        if t < dt - 0.9:
            hand = (lerp(880, 1030, swing), lerp(740, 880, 0.5 + 0.5 * math.sin(t * 2.6)))      # the arm by the shelves, clear of her face
            armL = neck_ik(SS, sx, syn, ss, *hand, down="auto"); armR = "hip"
        else:
            armR = (lerp(40, 150, throw), lerp(60, -30, throw)); armL = "relaxed"
        q = P(turn=lerp(0.35, -0.4, throw), gx=lerp(0.8, -0.9, throw), gy=0.1, smile=0.6, furrow=0.9, brow=-0.2, armR=armR, openR=t >= dt - 0.9, openL=t < dt - 0.9, armL=armL,
              wind=0.1, blink=blink_at(t, 448), mouth_o=0.25 * max(0.0, math.sin(t * 7)))
        o += at_feet(SS, q, t, sx, sfeet, ss)
        return o

    def bgC(t):
        return house_mix(1.0 - ease((t - 0.5) / 4.4))

    def fire_glow(t):
        return cam_xy(camC, t, *mbg.DH_FIRE) if t < dt + 0.3 else None
    C = Shot(durC, bgC, midC, cam=camC, bg_par=1.0, light=dict(HEARTH_L, ambient=(0.96, 0.94, 0.98)), grade="fire", bloom=0.6,
             fx=[Glow(fire_glow, 380, (255, 150, 70), 0.35), Motes(70, 450, (210, 196, 170), (100, 700, 1000, 1700), (20, -24), (1.5, 3.6), 120)])

    # D: the dark, wrecked house; the div sits on her stool by the dead hearth and bends her head: "Now, look in my hair. Is it full of lice?"
    durD = AU.EW - AU.HAIR
    LD = L(AU.HAIR, "p4s5d")
    camD = cam_push(1.2, 1.25, 520, LIFT, durD)
    dx, fl = 480, 1470

    def midD(t):
        ds = mbg.house_scale(fl) * DIV_K
        dyn = seat_neck(DV, fl, ds)
        bend = ease((t - 2.0) / 0.6)
        q = talk_pose(LD, t, 451, dict(turn=0.3, gx=0.6, gy=0.3 + 0.4 * bend, nod=6 + 14 * bend, tilt=4 + 8 * bend, brow=0.0, furrow=0.9, smile=-0.1,
                                        legs="sit", armR=neck_ik(DV, dx, dyn, ds, dx - 330 * ds, dyn - 170 * ds, down=True), openR=True, armL=(12, 75),
                                        wind=0.05))
        gq = P(turn=-0.3, gx=-0.7, gy=0.3, smile=-0.5, brow=0.2, furrow=0.7, armL="chest", armR="chest", wind=0.05, blink=blink_at(t, 452))
        return (smoke_puff(250, 1080, 0.55 + 0.1 * math.sin(t), col="#9aa0aa", n=5, seed=453, r0=40, r1=120, a=0.5) +
                at_neck(DV, P(**q), t, dx, dyn, ds) + sis_house(SS, t, 820, 1420, gq))
    D = Shot(durD, house("messy"), midD, cam=camD, bg_par=1.0, light=MESSY_L, grade="night", bloom=0.6,
             fx=[Glow(lambda t: cam_xy(camD, t, *mbg.DH_LAMP), 200, (255, 200, 120), 0.35)])

    # E: the stepsister close, leaning away and holding her nose: "Ew! Yes! It's full of lice! Disgusting!"
    durE = AU.RULES - AU.EW
    LE = L(AU.EW, "p4s5e")
    bgE = zhouse("messy", 640, 980, 1.8, 9)

    def midE(t):
        x, yn, s = 560, 1050, 1.3
        nose = head_xy(SS, x, yn, s, 6, -140, dict(turn=0.2, nod=-6))
        q = tp(LE, t, 454, turn=0.2, gx=-0.6, gy=0.1, smile=-0.8, furrow=1.0, brow=0.6, nod=-6, tilt=6 * math.sin(t * 3),
               armR=neck_ik(SS, x, yn, s, nose[0] + 6, nose[1] + 24, down="auto"), armL=("ik", 250, 130, "auto"), openL=True, wind=0.05)
        return at_neck(SS, q, t, x, yn, s)
    E = Shot(durE, bgE, midE, cam=cam_push(1.0, 1.04, 540, 860, durE), light=dict(rim=(5, -3), rim_col=(1.0, 0.8, 0.55), rim_str=0.6, ambient=(0.84, 0.84, 0.94)),
             grade="night", bloom=0.5)

    # F: the div close, her eyes narrowed, a long finger up: the rules
    durF = AU.YEAH - AU.RULES
    LF = L(AU.RULES, "p4s5f", "p4s5g")
    bgF = zhouse("messy", 300, 940, 1.9, 9)
    wag_t = LF[0][1] + 3.2
    wash_t = LF[1][1] + 1.6

    def midF(t):
        x, yn, s = 540, 1052, 1.05
        wag = math.sin(t * 10) * max(0.0, 1 - abs(t - wag_t - 0.3) / 0.5)
        wash = math.sin(min(1.0, max(0.0, (t - wash_t) / 1.2)) * math.pi)
        face = head_xy(DV, x, yn, s, 0, -150)
        if wash > 0.05:
            armR = neck_ik(DV, x, yn, s, face[0] - 60 + 30 * math.sin(t * 8), face[1] + 20, down=True); openR = True
        else:
            armR = neck_ik(DV, x, yn, s, 320 + 20 * wag, 790 - 10 * wag, down=True); openR = False
        q = tp(LF, t, 455, turn=0.05, gx=0.1, gy=0.1, brow=-0.4 - 0.3 * abs(wag), furrow=1.0, smile=-0.2, armR=armR, openR=openR, armL=(12, 75),
               legs="sit", wind=0.05, nod=4 * wag)
        q["blink"] = max(q["blink"], 0.35)          # narrowed eyes
        return at_neck(DV, q, t, x, yn, s)
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.06, 540, 820, durF), light=dict(rim=(-5, -3), rim_col=(1.0, 0.8, 0.55), rim_str=0.6, ambient=(0.82, 0.82, 0.92)),
             grade="night", bloom=0.5)

    # G: the stepsister rolls her eyes: "Yeah, yeah." and flounces off
    durG = AU.S["s6"] - AU.YEAH
    LG = L(AU.YEAH, "p4s5h")
    bgG = zhouse("messy", 640, 980, 1.8, 9)

    def midG(t):
        roll = t / 0.9
        away = ease((t - 0.9) / 0.5)
        q = tp(LG, t, 456, turn=lerp(0.2, -0.6, away), gx=-0.6 + 1.2 * math.cos(roll * math.pi) if roll < 1 else -0.9, gy=-1.0 + 0.6 * min(1.0, roll),
               smile=-0.3, furrow=0.5, brow=0.6, tilt=-6, armL="chest", armR="chest", legs="walk" if away > 0.05 else "stand", phase=t * 8, wind=0.1)
        return at_neck(SS, q, t, lerp(560, 60, ease((t - 1.1) / 0.9)), 1050, 1.3)
    G = Shot(durG, bgG, midG, cam=cam_push(1.0, 1.04, 540, 860, durG), light=dict(rim=(5, -3), rim_col=(1.0, 0.8, 0.55), rim_str=0.6, ambient=(0.84, 0.84, 0.94)),
             grade="night", bloom=0.5, fade_out=0.5)
    return [A, B, C, D, E, F, G]



# ================================================================ S6 the shaft: the yellow water (73.0-82.8)
XA, YA, XB, YB = 900, 300, 820, 1950          # the crack in the shaft's wall and the foot of the pouring water


def s6():
    # A: she climbs; golden water bursts from the wall; greedy eyes: "Gold water! She wants to keep it for herself!"
    durA = AU.WASH - AU.CLIMB
    bt = AU.BURST_T - AU.CLIMB
    LA = L(AU.CLIMB, "p4s6a")
    from p03_scenes import ROPE_X

    def midA(t):
        yn = 1020 - 50 * ease(t / 1.5) - 10 * math.sin(t * 2)
        k = ease((t - bt) / 0.7)
        look = ease((t - bt) / 0.4)
        greed = ease((t - bt - 0.8) / 0.5)
        reach = ease((t - LA[0][1] - 1.4) / 0.8)
        o = rope((ROPE_X, -100), (ROPE_X + 8 * math.sin(t * 1.3), 2000), sag=0, col="#b8a47e", w=6)
        o += waterfall(XA, YA, XB, YB, t, "yellow", k, w=104)
        kw = dict(turn=lerp(0.15, 0.4, look), gx=lerp(0.2, 0.9, look), gy=lerp(-0.4, 0.1, look), brow=0.5 + 0.4 * look - 0.6 * greed, furrow=0.3 + 0.5 * greed,
                  smile=0.8 * greed, mouth_o=0.0)
        kw.update({k_: v for k_, v in talk_pose(LA, t, 461, dict(kw)).items() if k_ in ("mouth_o", "mouth_w", "blink")})
        g, q = climber(SS, t, yn, 0.95, reach=(lerp(560, 760, reach), lerp(760, 820, reach)) if reach > 0.02 else None, **kw)
        o += g
        if greed > 0.3:
            (ex1, ey1), (ex2, ey2) = eye_xy(SS, ROPE_X + 4, yn, 0.95, q)
            o += glint(ex1 + 8, ey1 - 8, max(0.0, math.sin((t - bt) * 4)), 12) + glint(ex2 + 8, ey2 - 8, max(0.0, math.sin((t - bt) * 4 + 0.5)), 11)
        return o
    A = Shot(durA, shaft_wall(), midA, cam=cam_push(1.0, 1.04, 540, 860, durA), light=dict(rim=(6, -3), rim_col=(1.0, 0.85, 0.45), rim_str=0.7, ambient=(0.78, 0.8, 0.9)),
             grade="night", bloom=0.8, fade_in=0.3, fx=[Glow(lambda t: (XB, 900) if t > bt else None, 420, (255, 200, 80), 0.35)])

    # B: she cups the gold water and splashes her face (narration); a puff of golden smoke; when it clears, a tail hangs from her forehead
    durB = AU.S["s7"] - AU.WASH
    st = AU.SPLASH_T - AU.WASH
    pt = AU.POOF_T - AU.WASH

    def midB(t):
        yn = 970 - 10 * math.sin(t * 2) - 60 * ease((t - pt - 1.0) / 1.2)
        o = rope((ROPE_X, -100), (ROPE_X + 6 * math.sin(t * 1.3), 2000), sag=0, col="#b8a47e", w=6)
        o += waterfall(XA, YA, XB, YB, t, "yellow", 1.0, w=104)
        cup = ease((t - (st - 1.2)) / 0.5)
        face = ease((t - (st - 0.5)) / 0.4) * (1 - ease((t - (st + 1.0)) / 0.4))
        smug = ease((t - pt - 0.6) / 0.4)
        S = ST if t > pt else SS
        kw = dict(turn=0.3, gx=0.7 - 0.6 * face, gy=-0.1 - 0.5 * smug, brow=0.3, furrow=0.4 - 0.4 * smug, smile=0.4 + 0.4 * smug,
                  tail=ease((t - pt) / 0.3), tail_wag=0.8 * math.exp(-2 * max(0.0, t - pt)) * math.sin(10 * max(0.0, t - pt)))
        if face > 0.05 or smug > 0.5:
            kw["blink"] = 1.0
        g, q = climber(S, t, yn, 0.95, reach=(lerp(560, XB - 30, cup), lerp(800, 830, cup)) if (cup > 0.02 and face < 0.05) else None,
                       face_hand=face, **kw)
        o += g
        fx_, fy_ = head_xy(S, ROPE_X + 4, yn, 0.95, 0, -170, q)
        if face > 0.05:
            o += splash_drops(fx_, fy_, (t - (st - 0.1)) / 0.6, 10, seed=462, col="#ffe27a", spread=120)
            o += splash_drops(fx_, fy_, (t - (st + 0.5)) / 0.6, 8, seed=463, col="#ffe27a", spread=100)
        o += smoke_puff(fx_, fy_ - 30, (t - pt) / 1.3, col="#ffd860", n=11, seed=464, r0=40, r1=230, a=0.9)
        return o
    B = Shot(durB, shaft_wall(), midB, cam=cam_push(1.04, 1.1, 520, 860, durB), light=dict(rim=(6, -3), rim_col=(1.0, 0.85, 0.45), rim_str=0.7, ambient=(0.8, 0.8, 0.9)),
             grade="night", bloom=0.8, fade_out=0.5, fx=[Glow(lambda t: (XB, 900), 420, (255, 200, 80), 0.3), flash(pt, 0.5, (255, 226, 140), 0.45)])
    return [A, B]


# ================================================================ S7 home at dusk: the donkey's tail (82.8-94.0)
def s7():
    # A: the yard at dusk: Molla Baji by the pool, eager; the stepsister comes in, her scarf pulled low, proud: "My daughter! Show me your moon!"
    durA = AU.REVEAL - AU.HOME
    LA = L(AU.HOME, "p4s7a")
    camA = cam_push(1.14, 1.18, 560, LIFT, durA)

    def midA(t):
        u = ease(t / 2.2)
        x = lerp(-60, 400, u); feet = 1318; s = mbg.yard_scale(feet)
        q = P(turn=0.35, gx=0.7, gy=0.0, smile=0.7, nod=-6, legs="walk" if t < 2.2 else "stand", phase=t * 6, veil=1.0, tail=0.0, armL="hip",
              armR="relaxed", wind=0.2, blink=blink_at(t, 471))
        mq = tp(LA, t, 472, turn=-0.35, gx=-0.8, gy=0.1, smile=0.7, brow=0.6, furrow=0.0, armL=("ik", 40, 250), armR=("ik", -40, 260), wind=0.2)
        return at_feet(ST, q, t, x, feet, s) + at_feet(MB, mq, t, 680, 1330, mbg.yard_scale(1330))
    A = Shot(durA, yard("dusk"), midA, cam=camA, bg_par=1.0, light=DUSK_L, grade="warm", bloom=0.6, fade_in=0.4,
             sun=(1000, 400, 900, (0.10, 0.05, 0.03)))

    # B: the stepsister close: "Mother, look! Do I shine like the moon?" — she pulls back her scarf… and the tail flops out
    durB = AU.SCREAM - AU.REVEAL
    LB = L(AU.REVEAL, "p4s7b")
    bgB = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 640, 1000, 1.7, 8)
    x, yn, s = 540, 1060, 1.3
    pl = AU.PULL2 - AU.REVEAL
    fl = AU.FLOP2 - AU.REVEAL

    def midB(t):
        pull = ease((t - pl) / 0.6)
        tail, wag = flop(t, fl)
        hand = (lerp(600, 700, pull), lerp(760, 640, pull) + 80 * ease((pull - 0.8) / 0.2))
        q = tp(LB, t, 473, turn=0.2, gx=0.6, gy=-0.1, smile=1.0, brow=0.4, furrow=0.1, nod=-6, veil=1.0 - pull, tail=tail, tail_wag=wag,
               armR=neck_ik(ST, x, yn, s, *hand, down=True) if pull < 0.98 else "relaxed", openR=pull < 0.98, armL="hip", wind=0.15)
        return at_neck(ST, q, t, x, yn, s)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 540, 840, durB), light=DUSK_CLOSE, grade="warm", bloom=0.5)

    # C: Molla Baji close, both hands to her cheeks: "Aaah! A donkey's tail!"
    durC = AU.WHAT - AU.SCREAM
    LC = L(AU.SCREAM, "p4s7c")
    bgC = zoomed("yard_dusk", lambda: mbg.yard("dusk"), 760, 1000, 1.7, 8)

    def midC(t):
        mx, myn, ms = 560, 1060, 1.2
        up = ease((t - 0.05) / 0.25)
        q0 = dict(turn=-0.2, nod=-8 * up)
        cl = head_xy(MB, mx, myn, ms, -95, -120, q0); cr = head_xy(MB, mx, myn, ms, 95, -120, q0)
        q = tp(LC, t, 474, turn=-0.2, gx=-0.4, gy=-0.1, brow=1.0, furrow=-0.8, smile=-0.6, nod=-8 * up, tilt=3 * math.sin(t * 18) * up,
               armR=neck_ik(MB, mx, myn, ms, cl[0], cl[1] + 20, down=True) if up > 0.1 else "relaxed",
               armL=neck_ik(MB, mx, myn, ms, cr[0], cr[1] + 20, down=True) if up > 0.1 else "relaxed", openR=True, openL=True, wind=0.1)
        q["blink"] = 0.0
        q["mouth_o"] = max(q["mouth_o"], 0.4 * up)
        return at_neck(MB, q, t, mx, myn, ms)
    C = Shot(durC, bgC, midC, cam=shake(cam_push(1.0, 1.04, 560, 840, durC), [0.1], amp=6, dur=0.4), light=DUSK_CLOSE, grade="warm", bloom=0.5)

    # D: the stepsister cross-eyed at the tail as it wags: "A WHAT?!"; a bray; she wails
    durD = AU.S["s8"] - AU.WHAT
    LD = L(AU.WHAT, "p4s7d")
    br = AU.BRAY2 - AU.WHAT
    wl = AU.WAIL_T - AU.WHAT

    def midD(t):
        wail = ease((t - wl) / 0.3)
        wag = 1.1 * math.sin(t * 12) * max(0.0, 1 - abs(t - br - 0.5) / 0.8) + 0.4 * math.sin(t * 6)
        q = tp(LD, t, 475, turn=0.2, gx=0.35, gy=-1.0 + 0.6 * wail, brow=1.0, furrow=-0.8 + 0.4 * wail, smile=-0.5, sad=0.9 * wail,
               tail=1.0, tail_wag=wag, armL="chest", armR="chest" if wail < 0.5 else ("ik", -40, 200), wind=0.15)
        q["blink"] = 0.0 if wail < 0.5 else 0.8
        if wail > 0:
            q["mouth_o"] = max(q["mouth_o"], 0.6 * wail * (0.8 + 0.2 * math.sin(t * 16)))
        o = at_neck(ST, q, t, x, yn, s)
        if wail > 0:
            (ex1, ey1), (ex2, ey2) = eye_xy(ST, x, yn, s, q)
            o += tear(ex1 + 4, ey1 + 22, wail) + tear(ex2 - 2, ey2 + 22, ease((t - wl - 0.3) / 0.5))
        return o
    D = Shot(durD, bgB, midD, cam=cam_push(1.04, 1.1, 540, 840, durD), light=DUSK_CLOSE, grade="warm", bloom=0.5, fade_out=0.5)
    return [A, B, C, D]


# ================================================================ S8 the plot: the fake illness (94.0-108.2)
def s8():
    # A: night: Molla Baji with her lamp glares at the yellow cow by the storeroom: "That yellow cow… she is the one who helps that girl."
    durA = AU.BED - AU.PLOT
    LA = L(AU.PLOT, "p4s8a")
    camA = cam_push(1.12, 1.16, 640, LIFT, durA)
    mx, mfeet = 380, 1600
    ms = mbg.yard_scale(mfeet)

    def midA(t):
        o = cow_at(t, CX2, CF2, CS2, look=0.7, gx=-0.6, blink=1.0 if 3.0 < t < 3.16 else 0.0, ear=0.3)
        q = tp(LA, t, 481, turn=0.5, gx=1.0, gy=0.3, smile=-0.2 + 0.4 * ease((t - 3.4) / 0.5), furrow=1.0, brow=-0.5, armR="hold_lantern",
               propR="lantern", armL="hip", wind=0.1)
        return o + at_feet(MB, q, t, mx, mfeet, ms)

    def lampA(t):
        return cam_xy(camA, t, mx - ms * 150, mfeet - ms * 760)
    A = Shot(durA, yard("night"), midA, cam=camA, bg_par=1.0, light=dict(YNIGHT, point=(260, 1150, 900, 0.62, 1.25, (1.0, 0.65, 0.35))), grade="night",
             bloom=0.7, fade_in=0.4, fx=[Glow(lampA, 230, (255, 190, 110), 0.45)])

    # B: in bed, a wet cloth on her brow, the father kneeling by her: "Oh… I'm so sick… Only the yellow cow's meat can cure me."
    durB = AU.FATHER_T - AU.BED
    LB = L(AU.BED, "p4s8b")
    bgB = zoomed("interior", bgs.interior, 560, 1040, 1.5, 7)
    mx_, myn, ms_ = 400, 960, 1.12
    fx_, fyn, fs = 850, 1000, 1.05

    def midB(t):
        moan = 0.5 + 0.5 * math.sin(t * 2.2)
        peek = ease((t - 3.0) / 0.3)
        q0 = dict(turn=0.25, tilt=-6)
        brow_pt = head_xy(MB, mx_, myn, ms_, -40, -250, q0)
        q = tp(LB, t, 482, turn=0.25, gx=0.2 + 0.6 * peek, gy=-0.3 + 0.3 * peek, sad=0.9 - 0.5 * peek, brow=0.8 - 0.5 * peek, furrow=-0.3, tilt=-6, legs="sit",
               armR=neck_ik(MB, mx_, myn, ms_, brow_pt[0] + 10, brow_pt[1] + 30 + 8 * moan, down=True), openR=True, armL=(12, 75), wind=0.05)
        q["blink"] = max(q["blink"], 0.55 - 0.45 * peek)
        fq = P(turn=-0.35, gx=-0.8, gy=0.2, sad=0.6, brow=0.6, furrow=-0.2, legs="sit", armL=(12, 75), armR=(12, 75), wind=0.05,
               blink=blink_at(t, 483))
        return (bolster(mx_ + 10, myn + 250, 480, 140) + at_neck(MB, P(**q), t, mx_, myn, ms_) + brow_cloth(MB, mx_, myn, ms_, q) +
                quilt(120, myn + 400, 700, 1960, bump=40) + at_neck(FATHER, fq, t, fx_, fyn, fs))
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.04, 560, 880, durB), light=FIRE_L, grade="fire", bloom=0.5,
             fx=[Glow(lambda t: (40, 1300), 420, (255, 150, 70), 0.35)])

    # C: the father close, weak, his eyes down: "The cow? …If it will make you well… all right."
    durC = AU.OVERHEAR - AU.FATHER_T
    LC = L(AU.FATHER_T, "p4s8c")
    bgC = zoomed("interior", bgs.interior, 700, 1000, 1.8, 9)

    def midC(t):
        down = ease((t - 1.2) / 0.6)
        q = tp(LC, t, 484, turn=-0.3, gx=-0.6, gy=0.2 + 0.6 * down, sad=1.0, brow=0.9, furrow=-0.5, nod=10 * down, armL="relaxed", armR="relaxed",
               wind=0.05)
        return at_neck(FATHER, q, t, 560, 1060, 1.25)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.04, 560, 860, durC), light=FIRE_L, grade="fire", bloom=0.5)

    # D: the girl outside the door, her moon hidden under the scarf: she heard; a hand over her mouth
    durD = AU.S["s9"] - AU.OVERHEAR
    bgD = zoomed("yard_night", lambda: mbg.yard("night"), 640, 1000, 1.8, 9)

    def midD(t):
        x, yn, s = 560, 1060, 1.3
        gasp = ease((t - 0.2) / 0.25)
        mouth_pt = head_xy(GM, x, yn, s, 4, -110, dict(turn=0.35))
        q = P(turn=0.35, gx=0.8, gy=0.0, brow=1.0, furrow=-0.6, sad=0.6, moon=1.0, veil=1.0,
              armR=neck_ik(GM, x, yn, s, mouth_pt[0], mouth_pt[1] + 20, down="auto") if gasp > 0.1 else "relaxed", openR=True, armL="chest", wind=0.1,
              blink=0.0)
        return at_neck(GM, q, t, x, yn, s)
    D = Shot(durD, bgD, midD, cam=cam_push(1.0, 1.05, 540, 860, durD), light=dict(rim=(6, -2), rim_col=(1.0, 0.7, 0.42), rim_str=0.9, ambient=(0.72, 0.76, 0.96)),
             grade="night", bloom=0.6, fade_out=0.5, fx=[Glow(lambda t: (1080, 900), 340, (255, 176, 96), 0.35)])
    return [A, B, C, D]


# ================================================================ S9 the cow's goodbye; the jar under the tree (108.2-126.6)
def s9():
    # A: night: the girl runs to the cow by the storeroom and hugs her neck: "Mother! They want to take you away!"
    durA = AU.COWTALK - AU.HUG
    LA = L(AU.HUG, "p4s9a")
    camA = cam_push(1.2, 1.24, 700, LIFT, durA)
    hx, hy = cow_point(CX2, CF2, CS2, -300, -300)          # the cow's head (she faces left)

    gfeet = 1338
    gs_ = mbg.yard_scale(gfeet)
    kneel = 0.85

    def gpos(t):
        x = lerp(200, hx - 130, ease(t / kneel))
        return x, lerp(feet_neck(GM, gfeet, gs_), seat_neck(GM, gfeet, gs_), ease((t - kneel) / 0.35))      # she sinks to her knees

    def midA(t):
        x, yn_ = gpos(t)
        hug = ease((t - kneel - 0.05) / 0.4)
        q = talk_pose(LA, t, 491, dict(turn=0.4, gx=0.8, gy=0.2, sad=0.8, brow=0.8, furrow=-0.4, moon=1.0, legs="walk" if t < kneel else "stand" if t < kneel + 0.35 else "sit",
                                        phase=t * 10, wind=0.2, tilt=6 * hug,
                                        armL=neck_ik(GM, x, yn_, gs_, hx + 60, hy + 10) if hug > 0.1 else "relaxed",
                                        armR=neck_ik(GM, x, yn_, gs_, hx + 30, hy + 60, down="auto") if hug > 0.1 else "relaxed"))
        o = cow_at(t, CX2, CF2, CS2, look=0.5, gx=-0.6, blink=0.85 if t > 1.6 else 0.0, ear=0.2, glow=0.25, head_down=0.3 * hug)
        if kneel <= t < kneel + 0.35:
            return o + rising(GM, P(**q), t, x, gfeet, gs_, 1 - ease((t - kneel) / 0.35))
        return o + at_neck(GM, P(**q), t, x, yn_, gs_)

    def moonA(t):
        x, yn_ = gpos(t)
        return cam_xy(camA, t, *head_xy(GM, x, yn_, gs_, 0, -240, dict(turn=0.4)))
    A = Shot(durA, yard("night"), midA, cam=camA, bg_par=1.0, light=YNIGHT, grade="night", bloom=0.7, fade_in=0.4,
             fx=[Glow(moonA, 120, (225, 238, 255), 0.4)])

    # B: the cow's face close, her eyes shining: "Don't be sad, my moon. Don't eat my meat." "Keep my bones in a jar, and bury them under the tree."
    durB = AU.NOD - AU.COWTALK
    LB = L(AU.COWTALK, "p4s9b", "p4s9c")
    bgB = zoomed("yard_night", lambda: mbg.yard("night"), 880, 950, 1.8, 9)

    def midB(t):
        bl = 1.0 if (2.9 < t < 3.05 or 6.2 < t < 6.35) else 0.0
        return (f'<g transform="translate(540,{760 + 4 * math.sin(t * 0.9):.1f}) rotate({-2 + 2 * math.sin(t * 0.6):.1f},540,760) scale(0.92)">' +
                cow_face(t, blink=bl, gx=-0.35, gy=0.1, sad=0.55, tear=ease((t - 3.4) / 2.0), mouth_o=lip(LB, t), glow=0.5) + '</g>')
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.06, 540, 800, durB), light=dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.78, 0.82, 0.98)),
             grade="night", bloom=0.7, fx=[Glow(lambda t: (120, 700), 360, (215, 230, 255), 0.3),
                                         Motes(30, 492, (255, 232, 160), (100, 300, 980, 1300), (0, -14), (1.5, 3.0), 110)])

    # C: the girl close, the moon on her brow, tears; she nods
    durC = AU.DAWN - AU.NOD
    bgC = zoomed("yard_night", lambda: mbg.yard("night"), 640, 1000, 1.7, 8)

    def midC(t):
        x, yn, s = 540, 1060, 1.3
        nod = math.sin(min(1.0, max(0.0, (t - 0.3) / 0.8)) * math.pi)
        q = P(turn=-0.3, gx=-0.7, gy=0.2, sad=0.9, brow=0.8, furrow=-0.5, nod=14 * nod, moon=1.0, armL="chest", armR="chest", wind=0.1, blink=0.3 * nod)
        o = at_neck(GM, q, t, x, yn, s)
        (ex1, ey1), (ex2, ey2) = eye_xy(GM, x, yn, s, q)
        return o + tear(ex1 + 4, ey1 + 24, 0.5 + 0.5 * ease(t / 1.2)) + tear(ex2 - 2, ey2 + 24, ease((t - 0.3) / 1.0))

    def moonC(t):
        return 540 + 1.3 * 0.95 * 12 * -0.3, 1060 - 1.3 * (0.95 * 240 - 14)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.04, 540, 860, durC), light=dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.74, 0.78, 0.96)),
             grade="night", bloom=0.6, fade_out=0.4,
             fx=[Glow(moonC, 150, (225, 238, 255), 0.3)])

    # D1: dawn: the father leads the yellow cow away by a rope, his head bowed; the girl watches from the house door (narration)
    durD1 = AU.JAR - AU.DAWN
    camD = cam_push(1.12, 1.16, 540, LIFT, durD1)

    def midD1(t):
        u = t / durD1
        fxp = lerp(640, 60, u); ffeet = 1326; fsc = mbg.yard_scale(ffeet)
        fyn = feet_neck(FATHER, ffeet, fsc)
        cxp = fxp + 380
        hand = (fxp - 40 * fsc, fyn + 330 * fsc)
        head = cow_point(cxp, 1330, 0.84, -320, -270)
        fq = P(turn=-0.35, gx=-0.7, gy=0.6, sad=0.7, nod=12, legs="walk", phase=t * 5.2, armL="relaxed",
               armR=neck_ik(FATHER, fxp, fyn, fsc, *hand, down="auto"), wind=0.2, blink=blink_at(t, 493))
        gq = P(turn=0.3, gx=0.6, gy=0.2, sad=0.8, brow=0.7, moon=1.0, veil=1.0, armL="chest", armR="chest", wind=0.2, blink=blink_at(t, 494))
        o = at_feet(GM, gq, t, 300, 1190, mbg.yard_scale(1190))
        o += cow_at(t, cxp, 1330, 0.84, walk=True, phase=t * 5.2, look=0.1, ear=0.1, head_down=0.3)
        o += rope(hand, head, sag=40, col="#9a7a4a", w=4)
        return o + at_feet(FATHER, fq, t, fxp, ffeet, fsc)
    D1 = Shot(durD1, yard("dusk"), midD1, cam=camD, bg_par=1.0, light=DAWN_L, grade=None, bloom=0.5, fade_in=0.4,
              sun=(1000, 380, 900, (0.08, 0.05, 0.05)))

    # D2: the yard in the morning, under the pomegranate tree: the girl buries the little jar; petals fall
    durD2 = AU.S["s10"] - AU.JAR
    bgD2 = zoomed("yard_morning", lambda: mbg.yard("morning"), 330, 1200, 1.5, 3)

    def midD2(t):
        x, yn, s = 400, 600, 0.75
        jx, jb = 660, 1004
        cover = ease((t - 0.9) / 2.0)
        pat = math.sin(t * 7) * (0.9 < t < 3.0)
        hands = (jx - 70 + 30 * pat, jb - 60 - 20 * abs(pat)) if t > 0.9 else (jx - 20, jb - 110)
        q = P(turn=0.35, gx=0.7, gy=0.9, sad=0.6, brow=0.6, nod=14, moon=1.0, veil=1.0, legs="sit",
              armL=neck_ik(GM, x, yn, s, hands[0] + 40, hands[1]), armR=neck_ik(GM, x, yn, s, hands[0] - 30, hands[1] + 10, down=True), wind=0.15,
              blink=blink_at(t, 495))
        jar = f'<clipPath id="jarclip"><rect x="0" y="0" width="{W}" height="{jb - 150 * cover:.1f}"/></clipPath><g clip-path="url(#jarclip)">' + small_jar(jx, jb, 1.0) + '</g>'
        return (petals(t, 120, 300, n=10, seed=496) + at_neck(GM, q, t, x, yn, s) + earth_mound(jx, jb + 8, 190, 0.0) + jar +
                earth_mound(jx, jb + 8, 190, cover))
    D2 = Shot(durD2, bgD2, midD2, cam=cam_push(1.0, 1.05, 520, 760, durD2), light=MORNING_CLOSE, grade="warm", bloom=0.5, fade_out=0.5,
              fx=[Motes(30, 497, (255, 240, 200), (0, 200, W, 1100), (-6, 10), amax=80)])
    return [A, B, C, D1, D2]


# ================================================================ S10 the king's festival; the rice and the lentils (126.6-146.4)
def s10():
    # A: the yard in the morning, drums beyond the walls: Molla Baji and her daughter in their best clothes; the girl sweeps (narration)
    durA = AU.POUR - AU.FEST
    camA = cam_push(1.12, 1.16, 560, LIFT, durA)

    def midA(t):
        o = pigeons(t, 1000, 420, n=5, s=0.9, dx=-140, dy=-12, seed=11)
        g, _ = sweeper(GM, t, 200, 1345, mbg.yard_scale(1345), rate=1.8, amp=0.8, veil=1.0, moon=1.0, sad=0.4, gy=0.6)
        twirl = math.sin(t * 2.2)
        sq = P(turn=0.2 + 0.25 * twirl, gx=0.5 * twirl, gy=-0.2, smile=0.8, nod=-6, veil=1.0, tail=1.0, tail_wag=0.4 * math.sin(t * 5), armL="hip",
               armR=(lerp(40, 90, 0.5 + 0.5 * twirl), 10), openR=True, wind=0.3, blink=blink_at(t, 501))
        mq = P(turn=0.3, gx=0.6, gy=-0.1, smile=0.6, nod=-8, armL="hip", armR="hip", wind=0.3, blink=blink_at(t, 502))
        return o + g + at_feet(MBF, mq, t, 560, 1330, mbg.yard_scale(1330)) + at_feet(SF, sq, t, 770, 1318, mbg.yard_scale(1318))
    A = Shot(durA, yard("morning"), midA, cam=camA, bg_par=1.0, light=MORNING, grade="warm", bloom=0.6, fade_in=0.4,
             sun=(1000, 300, 900, (0.10, 0.07, 0.03)), fx=[Motes(30, 503, (255, 240, 200), (0, 300, W, 1300), (-6, -3), amax=70)])

    # B1: the rice: Molla Baji's sack tips in from above and pours onto a cloth: "Sort the rice from the lentils before we come back!"
    bgP = zoomed("yard_morning", lambda: mbg.yard("morning"), 540, 1300, 1.5, 3)
    durB1 = AU.LENTILS_T - AU.POUR
    rt = AU.RICE_T - AU.POUR
    HX, HB = 560, 1000                       # the heap on the cloth (middle of its foot)

    def bangle_hand(x, y, flip=1):
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="#d9a07a" stroke="{OUT}" stroke-width="3"/>' +
                "".join(f'<ellipse cx="{x + flip * (18 + 9 * k):.1f}" cy="{y - 8:.1f}" rx="8" ry="24" fill="#e8c050" stroke="#8a6a1a" stroke-width="2"/>' for k in range(3)))

    def midB1(t):
        tip = ease((t - rt + 0.1) / 0.5)
        ang = lerp(150, 120, tip) + 4 * math.sin(t * 6)
        sx, sy = 640, 330
        mx_, my_ = sack_mouth(sx, sy, ang, 1.3)
        pour = ease((t - rt - 0.3) / 0.3)
        o = grain_heap(HX, HB, 300, 230, rice=ease((t - rt - 0.4) / 2.2), lentils=0.0, seed=504)
        o += grain_stream(mx_, my_, HX + 10, HB - 230 * ease((t - rt - 0.4) / 2.2) * 0.65 - 20, t, pour, cols=("#fbf8f0", "#efe8d8"), seed=505)
        a = math.radians(ang)
        h1 = (sx - 70 * math.cos(a) + 40 * math.sin(a), sy - 70 * math.sin(a) - 40 * math.cos(a))
        h2 = (sx + 80 * math.cos(a) + 30 * math.sin(a), sy + 80 * math.sin(a) - 30 * math.cos(a))
        for (hx_, hy_), (ox, oy) in ((h1, (900, -60)), (h2, (1140, 120))):
            o += (f'<path d="M {ox} {oy} Q {(ox + hx_) / 2 + 40:.0f} {(oy + hy_) / 2 - 30:.0f} {hx_:.1f} {hy_:.1f}" stroke="{OUT}" stroke-width="76" fill="none" stroke-linecap="round"/>'
                  f'<path d="M {ox} {oy} Q {(ox + hx_) / 2 + 40:.0f} {(oy + hy_) / 2 - 30:.0f} {hx_:.1f} {hy_:.1f}" stroke="{MB["col"]}" stroke-width="68" fill="none" stroke-linecap="round"/>')
        o += sack(sx, sy, ang, 1.3, spill=pour)
        o += bangle_hand(*h1, 1) + bangle_hand(*h2, -1)
        return o
    B1 = Shot(durB1, bgP, midB1, cam=cam_push(1.0, 1.05, 540, 760, durB1), light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # B2: the stepsister close, in her veil (the tail hanging out under it), tipping her sack of lentils: "Every grain! Ha!"
    durB2 = AU.ALONE - AU.LENTILS_T
    LB2 = L(AU.LENTILS_T, "p4s10c")
    bgB2 = zoomed("yard_morning", lambda: mbg.yard("morning"), 700, 1000, 1.7, 8)

    def midB2(t):
        x, yn, s = 520, 1040, 1.2
        laugh = ease((t - LB2[0][1] - 0.6) / 0.2)
        q = tp(LB2, t, 506, turn=-0.2, gx=-0.4, gy=0.5 - 0.6 * laugh, smile=0.9, furrow=0.5, brow=0.3, tilt=-6 * laugh + 3 * math.sin(t * 9) * laugh,
               veil=1.0, tail=1.0, tail_wag=0.5 * math.sin(t * 8) + 0.8 * laugh * math.sin(t * 15), armL=("ik", 200, 260), armR=("ik", 120, 300),
               wind=0.2)
        if laugh > 0:
            q["blink"] = max(q["blink"], 0.85 * laugh)
            q["mouth_o"] = max(q["mouth_o"], 0.4 * laugh * (0.6 + 0.4 * math.sin(t * 22)))
        sx, sy = x + 250, yn + 300
        return at_neck(SF, q, t, x, yn, s) + sack(sx, sy, 125 + 4 * math.sin(t * 5), 1.2, col="#a8845a", fill="#d8742a", spill=1.0)
    B2 = Shot(durB2, bgB2, midB2, cam=cam_push(1.0, 1.05, 540, 860, durB2), light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # C: alone: the girl kneels by the great heap of rice and lentils (the door slams off the picture): "Before night? It's impossible…"
    durC = AU.TOTAL - AU.ALONE
    LC = L(AU.ALONE, "p4s10d")

    def midC(t):
        x, yn, s = 330, 600, 0.78
        look = ease((t - 0.4) / 0.6)
        q = talk_pose(LC, t, 507, dict(turn=0.35, gx=lerp(-0.6, 0.8, look), gy=lerp(-0.2, 0.6, look), sad=0.6 + 0.3 * ease((t - 2.6) / 0.6), brow=0.8,
                                        furrow=-0.4, moon=1.0, veil=1.0, legs="sit", armL=(12, 75), armR=("ik", 160, 420) if t > 3.6 else (12, 75),
                                        openR=t > 3.6, wind=0.15))
        o = grain_heap(700, 1012, 330, 290, rice=1.0, lentils=1.0, seed=508)
        return o + at_neck(GM, P(**q), t, x, yn, s)
    C = Shot(durC, bgP, midC, cam=cam_push(1.0, 1.08, 540, 760, durC), light=MORNING_CLOSE, grade="warm", bloom=0.5,
             fx=[Motes(30, 509, (255, 240, 200), (0, 200, W, 1100), (-6, 6), amax=80)])
    return [A, B1, B2, C]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8, "s9": s9, "s10": s10}
