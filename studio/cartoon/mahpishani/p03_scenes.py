"""Part 3 · The Div in the Well — 2D cartoon. Timing matches mahpishani/p03_audio.py
(scene starts s1 0, s2 6.4, s3 11.0, s4 40.4, s5 69.6, s6 85.4, s7 99.4, s8 123.0; end card 132.6; total 137.6).
New here: the old she-div of the well (cast OLD_DIV: chars hair "wild" with pose pearls, one_tooth, nails, small horns), the girl's scarf
pulled over her moon and star (chars pose veil 0..1), her house under the well, messy and clean (mbg.div_house: the hearth DH_HEARTH and
its fire DH_FIRE, the door DH_DOOR, shelves DH_SHELVES, bed DH_BED, lamp DH_LAMP; house_scale), the view straight up the shaft with the
cow's face over the rim (mbg.shaft_up, SHAFT_SKY). Scene helpers: `well_door` (the well's little door opening, warm light pouring out),
`house_door_open` (the house's door to the well, open), `basin`, `held_pot`, `waterfall` (the yellow / white water pouring from a crack,
flowing), `splash_drops`, `dust_puffs`, `house_mix` (the messy house turning clean), `zhouse` (a close background of the house)."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, mouth
from chars import pose, FEET, OUT, fmt, arm_between
from stage import at_neck, at_feet, Glow, lw_for, fire_svg
import bgs, mbg
from cast import *
from mp_cow import ycow, cow_face
from p01_scenes import (P, cam_xy, neck_ik, feet_neck, seat_neck, head_xy, eye_xy, mp, zoomed, yard, glint, flash, rays, well_glow,
                        lamp_light, NIGHT_L, LIFT, in_well)
from p02_scenes import cow_at, cow_point, wellb, cotton_ball, tuft, sweeper, rope, tear, shake, wisp, lip, WELLB_L
import p03_audio as AU

G16 = GIRL_16                  # the girl at 16, before the white water
GM = GIRL_MOON                 # after it: the moon on her forehead, the star on her chin
DV = OLD_DIV


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    return [(i, [t for lid, t in AU.LINES if lid == i][0] - t0) for i in ids]


def house(pal="clean", blur=0):
    return mp(f"house_{pal}", lambda: mbg.div_house(pal), blur)


def zhouse(pal, cx, cy, k, blur=6):
    return zoomed(f"house_{pal}", lambda: mbg.div_house(pal), cx, cy, k, blur)


def house_mix(u):
    """the messy house turning clean (u 0..1)"""
    a, b = house("messy"), house("clean")
    u = max(0.0, min(1.0, u))
    return a if u <= 0 else (b if u >= 1 else Image.blend(a, b, u))


def shaft_bg():
    return mp("shaft_up_day", lambda: mbg.shaft_up("day"))


# ---------------------------------------------------------------- lights
HEARTH_L = dict(point=(250, 1080, 1150, 0.55, 1.25, (1.0, 0.62, 0.3)), rim_point=(250, 6), rim_col=(1.0, 0.72, 0.42), rim_str=0.8)
FIRE_CATCH_L = dict(point=(250, 1080, 1150, 0.55, 1.2, (1.0, 0.62, 0.3)), rim_point=(250, 6), rim_col=(1.0, 0.72, 0.42), rim_str=0.7,
                    ambient=(0.92, 0.9, 0.94))      # the half-clean house while the fire catches
HEARTH_NEAR = dict(point=(250, 1080, 1250, 0.62, 1.1, (1.0, 0.62, 0.3)), rim_point=(250, 6), rim_col=(1.0, 0.72, 0.42), rim_str=0.7)
CLOSE_FIRE = dict(rim=(-6, -2), rim_col=(1.0, 0.7, 0.4), rim_str=0.8, ramp=(0, W, 1.12, 0.86), ambient=(1.0, 0.94, 0.88))
MESSY_L = dict(point=(560, 640, 1100, 0.5, 1.08, (1.0, 0.78, 0.5)), rim_point=(560, 5), rim_col=(1.0, 0.78, 0.5), rim_str=0.55,
               ambient=(0.84, 0.84, 0.94))
DOOR_L = dict(point=(540, 980, 900, 0.62, 1.2, (1.0, 0.66, 0.3)), rim_point=(540, 6), rim_col=(1.0, 0.72, 0.4), rim_str=0.8,
              ambient=(0.8, 0.8, 0.9))
SKY_L = dict(rim=(0, -6), rim_col=(0.9, 0.96, 1.0), rim_str=0.7, ambient=(0.78, 0.82, 0.92))
MOON_L = dict(ambient=(0.62, 0.7, 0.95), rim=(0, -3), rim_col=(0.8, 0.88, 1.0), rim_str=0.6)
YNIGHT = dict(rim=(-5, -2), rim_col=(0.7, 0.8, 1.0), rim_str=0.6, ambient=(0.66, 0.72, 0.94))


# ---------------------------------------------------------------- small drawings
def well_door(k, light=1.0):
    """the little door at the bottom of the well (mbg.WB_DOOR) swinging open towards us on its left hinge (k 0 shut .. 1 open), the warm
    light of the div's house pouring out of the doorway"""
    x0, top, x1, sill = mbg.WB_DOOR
    o = ""
    if k > 0.01:
        o += (f'<defs><linearGradient id="wdl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf7a"/><stop offset="1" stop-color="#ff9a3a"/>'
              f'</linearGradient></defs><path d="{mbg._pointed_arch(x0, x1, top, sill)}" fill="url(#wdl)" opacity="{min(1.0, k * 2) * light:.2f}"/>')
    c = math.cos(math.radians(80 * ease(k)))
    planks = "".join(f'<path d="M {x0 + j * (x1 - x0) / 5:.0f} {top + 40} L {x0 + j * (x1 - x0) / 5:.0f} {sill}" stroke="#2a180c" stroke-width="4"/>' for j in range(1, 5))
    bands = "".join(f'<rect x="{x0 + 2}" y="{yy}" width="{x1 - x0 - 4}" height="22" fill="#2a2a2e" stroke="#0a0a0c" stroke-width="3"/>' for yy in (top + 150, sill - 120))
    ring = f'<circle cx="{x1 - 58}" cy="{(top + sill) / 2 + 40:.0f}" r="22" fill="none" stroke="#1a1a1e" stroke-width="8"/>'
    o += (f'<g transform="translate({x0},0) scale({c:.3f},1) translate({-x0},0)">'
          f'<path d="{mbg._pointed_arch(x0, x1, top, sill)}" fill="#5a3a22" stroke="#120a06" stroke-width="5"/>{planks}{bands}{ring}</g>')
    return o


def house_door_open():
    """the house's little door to the well (mbg.DH_DOOR) standing open: the cold blue dark of the well beyond, the leaf against the wall"""
    x0, top, x1, sill = mbg.DH_DOOR
    return (f'<path d="{mbg._pointed_arch(x0, x1, top, sill)}" fill="#141a26" stroke="#120a06" stroke-width="4"/>'
            f'<path d="{mbg._pointed_arch(x0 + 20, x1 - 20, top + 30, sill)}" fill="#2a3a52" opacity="0.6"/>'
            f'<path d="M {x0} {top + 60} L {x0 - 50} {top + 30} L {x0 - 50} {sill + 10} L {x0} {sill} Z" fill="#5a3a22" stroke="#120a06" stroke-width="3"/>')


def basin(x, y, s=1.0):
    """a wide copper basin of water on the floor: centre of its rim at (x, y)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
            f'<path d="M -150 0 C -140 70, 140 70, 150 0 Z" fill="#b8643a" stroke="{OUT}" stroke-width="4"/>'
            f'<path d="M -110 26 C -80 48, 40 52, 90 34" stroke="#f0a070" stroke-width="7" fill="none" opacity="0.5"/>'
            f'<ellipse cx="0" cy="0" rx="150" ry="26" fill="#8a4a2a" stroke="{OUT}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="2" rx="134" ry="19" fill="#5a8aa8"/><path d="M -80 0 q 30 -6 60 0 M 20 6 q 30 -6 60 0" stroke="#d8f0ff" stroke-width="3" fill="none" opacity="0.7"/></g>')


def held_pot(x, y, s=1.0, ang=0.0, col="#b86a3a", kind=0):
    """a clay pot held in the hands at (x, y) (its middle)"""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f}) translate(0,40)">' + mbg._pot(0, 0, 80, col, "#4a2a14", kind) + '</g>'


def waterfall(xa, ya, xb, yb, t, col="yellow", k=1.0, w=70):
    """water bursting from a crack in the wall at (xa, ya), spilling out and falling down the wall to (xb, yb): a stream that widens as it
    falls, its edges wavering, streaks running down it, foam at the crack and spray; col "yellow" (glittering gold) or "white" (shining
    milk-white); k 0..1 how far it has come down"""
    if k <= 0.01:
        return ""
    if col == "yellow":
        c0, c1, hi, glow, foam = "#d8961a", "#ffcf3e", "#fff2a8", "#ffd060", "#fff6c8"
    else:
        c0, c1, hi, glow, foam = "#b8cce0", "#f2f8ff", "#ffffff", "#eaf4ff", "#ffffff"
    ye = ya + (yb - ya) * k
    n = 24
    L, R = [], []
    for j in range(n + 1):
        u = j / n
        y = ya + (ye - ya) * u
        lip = 1 - min(1.0, u * 6)                    # the first stretch spills outwards from the crack, then falls straight
        cx_ = lerp(xa, xb, min(1.0, u * 5) ** 0.6) - 26 * lip
        half = (w * 0.3 + w * 0.7 * min(1.0, u * 2.5)) / 2
        wob = 5 * math.sin(t * 9 + u * 18) + 3 * math.sin(t * 13 - u * 30)
        L.append((cx_ - half + wob, y)); R.append((cx_ + half + wob * 0.6, y))
    poly = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in L + R[::-1]) + " Z"
    o = ('<defs><filter id="wfg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'
         f'<linearGradient id="wfc{col}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c0}"/><stop offset="0.45" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c0}"/></linearGradient></defs>')
    o += f'<path d="M {xa - 34:.0f} {ya - 40:.0f} l 18 22 l -10 16 l 22 18 l -8 20 l 16 22" stroke="#08080a" stroke-width="7" fill="none" stroke-linejoin="round"/>'
    o += f'<path d="{poly}" fill="{glow}" opacity="0.3" filter="url(#wfg)"/>'
    o += f'<path d="{poly}" fill="url(#wfc{col})" opacity="0.9" stroke="{c0}" stroke-width="2"/>'
    for j in range(5):                               # streaks running down the stream
        f = (j + 0.5) / 5 - 0.5
        pts = []
        for i in range(n + 1):
            u = i / n
            (lx, y), (rx, _) = L[i], R[i]
            pts.append((lerp(lx, rx, 0.5 + f * 0.8), y))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        o += (f'<path d="{d}" stroke="{hi}" stroke-width="{3 + (j % 2) * 2}" fill="none" stroke-dasharray="{30 + 14 * j} {50 + 20 * j}" '
              f'stroke-dashoffset="{-(700 + 160 * j) * t:.0f}" stroke-linecap="round" opacity="0.85"/>')
    r = random.Random(7)
    for j in range(7):                               # foam where it bursts out
        a_ = r.uniform(0, 6.3); rr = r.uniform(10, 20) * (0.8 + 0.3 * math.sin(t * 11 + j))
        o += f'<circle cx="{xa - 20 + 18 * math.cos(a_):.1f}" cy="{ya + 6 + 14 * math.sin(a_):.1f}" r="{rr:.1f}" fill="{foam}" opacity="0.85"/>'
    for j in range(12):                              # spray and drops beside it
        u = (t * 0.7 + j / 12) % 1.0
        y = ya + 40 + (ye - ya - 40) * u
        if y < ye:
            x = xb + (1 if j % 2 else -1) * (w * 0.5 + 10 + 30 * ((j * 37) % 7) / 7)
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3 + (j % 3)}" fill="{foam}" opacity="{0.7 * (1 - u):.2f}"/>'
    rr_ = random.Random(int(t * 30))
    for j in range(10 if col == "yellow" else 7):    # glints riding the water
        u = (t * 0.9 + j / 10) % 1.0
        yy = ya + 60 + (ye - ya - 60) * u
        if yy < ye:
            o += glint(xb + rr_.uniform(-w * 0.35, w * 0.35), yy, 0.5 + 0.5 * math.sin(t * 9 + j), 16 if col == "yellow" else 13)
    return o


def splash_drops(x, y, u, n=9, seed=0, col="#eef6ff", spread=110):
    """drops thrown up from a splash at (x, y), u 0..1 along their flight"""
    if not 0 < u < 1:
        return ""
    r = random.Random(seed); o = ""
    for j in range(n):
        a = r.uniform(-2.6, -0.5); v = r.uniform(0.5, 1.0) * spread
        px = x + math.cos(a) * v * u * 1.4; py = y + math.sin(a) * v * u * 1.4 + 160 * u * u
        rr = r.uniform(4, 8) * (1 - u * 0.5)
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rr:.1f}" fill="{col}" stroke="#7a9ab8" stroke-width="1.5" opacity="{1 - u:.2f}"/>'
    return o


def dust_puffs(x, y, t, k=1.0, seed=0, n=6):
    """clouds of dust kicked up by the broom at (x, y)"""
    if k <= 0.01:
        return ""
    r = random.Random(seed); o = ""
    for j in range(n):
        ph = (t * 0.8 + j / n) % 1.0
        px = x + r.uniform(-60, 60) + 120 * ph * (1 if j % 2 else -1) * 0.5; py = y - 30 - 90 * ph
        rr = 26 + 60 * ph
        o += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.0f}" fill="#b8a488" opacity="{0.45 * k * (1 - ph):.2f}"/>'
    return o


def fire_at(t, k=1.0):
    """the hearth fire of the clean house"""
    if k <= 0.01:
        return ""
    x, y = mbg.DH_FIRE
    return fire_svg(x, y, 58 * (0.35 + 0.65 * k), t)


GB = (330, 1400, 0.5)            # the girl at the bottom of the well (x, feet, scale), as in part 2
CAM_DOOR = lambda k0, k1, d: cam_push(k0, k1, 540, LIFT, d)


# ================================================================ S1 the hook (0-6.4): the old div asks about her hair
def s1():
    durA = AU.HOOK_G
    LA = L(0.0, "p3s1a")
    bgA = zhouse("clean", 330, 1000, 1.7, 8)
    x, yn, s = 560, 1066, 1.42

    def midA(t):
        lean = ease(t / 1.2)
        q = talk_pose(LA, t, 301, dict(turn=-0.12, gx=0.05, gy=0.55, nod=4 + 8 * lean, tilt=-5 * lean, brow=0.5, furrow=0.6, smile=0.25,
                                        armR=neck_ik(DV, x, yn, s, 230, 830 + 14 * math.sin(t * 2), down=True), openR=True, armL="relaxed", wind=0.15))
        return at_neck(DV, P(**q), t, x, yn, s)
    A = Shot(durA, bgA, midA, cam=cam_push(1.0, 1.06, 560, 820, durA), light=CLOSE_FIRE, grade="fire", bloom=0.6, fade_in=0.4,
             fx=[Glow(lambda t: (120, 1150), 420, (255, 150, 70), 0.35)])

    durB = AU.S["s2"] - AU.HOOK_G
    bgB = zhouse("clean", 640, 980, 1.8, 9)
    gulp = AU.GULP_T - AU.HOOK_G

    def midB(t):
        up = ease((t - (gulp + 0.5)) / 0.4)
        q = P(turn=0.25, gx=0.6 - 0.5 * up, gy=-0.6 - 0.3 * up, brow=1.0, furrow=-0.6, sad=0.2, mouth_o=0.18 * (1 - ease((t - gulp + 0.1) / 0.15)),
              nod=-3 + 4 * max(0.0, 1 - abs(t - gulp) / 0.2), blink=blink_at(t, 302), armR="chest", armL="relaxed", wind=0.05)
        return at_neck(G16, q, t, 540, 1050, 1.3)
    B = Shot(durB, bgB, midB, cam=cam_push(1.04, 1.08, 540, 860, durB), light=CLOSE_FIRE, grade="fire", bloom=0.5, fade_out=0.4)
    return [A, B]


# ================================================================ S2 the title (6.4-11.0): the bottom of the well, before the door
def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    x0, top, x1, sill = mbg.WB_DOOR
    cam = CAM_DOOR(1.26, 1.3, dur)
    gx_, gfeet, gs = GB
    gyn = feet_neck(G16, gfeet, gs)

    def mid(t):
        q = P(turn=0.45, gx=0.85, gy=0.1, brow=0.7, furrow=0.1, armL="chest", armR="relaxed", wind=0.1, blink=blink_at(t, 311))
        return at_neck(G16, q, t, gx_, gyn, gs) + wisp(560, sill - 10)
    return [Shot(dur, wellb(), mid, cam=cam, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8, fade_in=0.5,
                 fx=[Glow(lambda t: cam_xy(cam, t, (x0 + x1) / 2, sill - 30), 230, (255, 180, 90), 0.42),
                     Motes(30, 312, (220, 236, 255), (300, 0, 760, 1500), (2, 12), (1.2, 2.6), 100)])]


# ================================================================ S3 the cow's advice; the door opens (11.0-40.4)
def s3():
    x0, top, x1, sill = mbg.WB_DOOR
    gx_, gfeet, gs = GB
    gyn = feet_neck(G16, gfeet, gs)
    # A: at the door, the cow's voice from far above; she turns and looks up into the beam
    durA = AU.UPGIRL - AU.CALL
    camA = CAM_DOOR(1.3, 1.24, durA)

    def midA(t):
        up = ease((t - 0.5) / 0.6)
        q = P(turn=lerp(0.45, 0.2, up), gx=lerp(0.85, 0.3, up), gy=lerp(0.1, -1.0, up), brow=0.6 + 0.4 * up, furrow=-0.3 * up, mouth_o=0.15 * up,
              nod=-6 * up, armL="chest", armR="relaxed", wind=0.1, blink=blink_at(t, 321))
        return at_neck(G16, q, t, gx_ + 20 * up, gyn, gs) + wisp(560, sill - 10)
    A = Shot(durA, wellb(), midA, cam=camA, bg_par=1.0, light=WELLB_L, grade="night", bloom=0.8,
             fx=[Glow(lambda t: cam_xy(camA, t, (x0 + x1) / 2, sill - 30), 220, (255, 180, 90), 0.35),
                 Motes(40, 322, (220, 236, 255), (300, 0, 760, 1500), (2, 14), (1.2, 2.6), 120)])

    # B: the girl close, looking up into the daylight, calling: "Mother! Someone is behind this door!"
    durB = AU.SHAFT - AU.UPGIRL
    LB = L(AU.UPGIRL, "p3s3b")
    bgB = zoomed("well_bottom", mbg.well_bottom, 540, 700, 1.7, 8)

    def midB(t):
        pt_ = ease((t - 1.0) / 0.4)
        q = tp(LB, t, 323, turn=0.15, gx=0.2, gy=-1.0, brow=0.9, furrow=-0.4, sad=0.2, nod=-8,
               armL=("ik", lerp(140, 330, pt_), lerp(300, 110, pt_), "auto"), armR="relaxed", wind=0.1)
        return at_neck(G16, q, t, 540, 1050, 1.3)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.04, 540, 880, durB), light=SKY_L, grade="night", bloom=0.8,
             fx=[Glow(lambda t: (560, 380), 420, (220, 236, 255), 0.3)])

    # C: up the shaft: the cow's face over the rim, in the circle of sky: "Listen, my moon. Be polite to her…"
    durC = AU.NOD - AU.SHAFT
    LC = L(AU.SHAFT, "p3s3c")
    cx, cy, R = mbg.SHAFT_SKY
    camC = cam_push(1.25, 1.42, cx, cy, durC)

    def midC(t):
        bob = 4 * math.sin(t * 0.9)
        face = (f'<g transform="translate({cx},{cy - 36 + bob:.1f}) scale(0.42)">' +
                cow_face(t, blink=1.0 if 3.4 < t < 3.55 else 0.0, gx=0.0, gy=0.9, sad=0.3, mouth_o=lip(LC, t), glow=0.5, lw=1.6) + '</g>')
        return (f'<clipPath id="skyc"><circle cx="{cx}" cy="{cy}" r="{R - 3}"/></clipPath><g clip-path="url(#skyc)">{face}</g>')
    C = Shot(durC, shaft_bg(), midC, cam=camC, bg_par=1.0, light=dict(rim=(0, 0), ambient=(1.0, 0.98, 0.94)), grade="warm", bloom=0.7,
             fx=[Motes(60, 324, (235, 240, 255), (200, 200, 880, 1500), (0, 26), (1.2, 2.8), 120)])

    # D: the girl close, to herself: "Be polite… and do the opposite."; she turns to the door
    durD = AU.OPEN - AU.NOD
    LD = L(AU.NOD, "p3s3d")
    bgD = zoomed("well_bottom", mbg.well_bottom, 440, 900, 1.7, 8)

    def midD(t):
        turn = ease((t - 2.3) / 0.4)
        q = tp(LD, t, 325, turn=lerp(0.15, 0.45, turn), gx=lerp(0.1, 0.9, turn), gy=lerp(0.5, 0.1, turn), brow=0.4, furrow=0.3, smile=0.1,
               nod=4, armL=("ik", 34, 330), armR=("ik", -34, 340), wind=0.1)
        return at_neck(G16, q, t, 520, 1050, 1.3)
    D = Shot(durD, bgD, midD, cam=cam_push(1.02, 1.06, 540, 880, durD), light=dict(WELLB_L, rim=(6, -2), rim_col=(1.0, 0.78, 0.5)),
             grade="night", bloom=0.8, fx=[Glow(lambda t: (1000, 1000), 380, (255, 170, 80), 0.3)])

    # E1: the door creaks open: warm light floods out; the old div fills the doorway, stooping (seen through it); the girl steps back
    durE1 = AU.WELLWELL - AU.OPEN - 0.2
    camE = CAM_DOOR(1.22, 1.26, durE1)
    ct = AU.CREAK_T - AU.OPEN
    ot = AU.OUT_T - AU.OPEN

    def midE1(t):
        k = ease((t - ct) / 1.0)
        back = ease((t - ct - 0.3) / 0.6)
        q = P(turn=0.4, gx=0.85, gy=-0.2 * back, brow=0.6 + 0.4 * back, furrow=-0.5 * back, mouth_o=0.3 * back, armL="chest", armR="chest",
              legs="walk" if 0.3 < t - ct < 0.9 else "stand", phase=t * 8, wind=0.1, blink=blink_at(t, 326))
        o = well_door(k)
        u = ease((t - ot + 0.2) / 1.1)                                     # she comes from the side into the doorway, then her hand takes the frame
        if u > 0:
            dx_, dyn_ = lerp(960, 560, u), 1000 - 40 * u
            hv = ease((t - ot - 0.35) / 0.5)
            dq = P(turn=-0.3, gx=-0.7, gy=0.4, nod=22, tilt=-6, brow=0.2, furrow=0.8,
                   armR=neck_ik(DV, dx_, dyn_, 0.56, lerp(dx_ - 70, x0 + 30, hv), lerp(1090, 900, hv), down=True),
                   openR=True, armL="relaxed", wind=0.1, blink=blink_at(t, 327))
            body = at_neck(DV, dq, t, dx_, dyn_, 0.56)
            o += (f'<clipPath id="dwc"><path d="{mbg._pointed_arch(x0, x1, top, sill)}"/></clipPath><g clip-path="url(#dwc)">{body}</g>')
        o += at_neck(G16, q, t, gx_ - 70 * back, gyn, gs)
        return o

    def door_light(t):
        k = ease((t - ct) / 1.0)
        return cam_xy(camE, t, (x0 + x1) / 2, (top + sill) / 2 + 100) if k > 0.05 else None
    E1 = Shot(durE1, wellb(), midE1, cam=camE, bg_par=1.0, light=dict(DOOR_L, ambient=(0.72, 0.72, 0.84)), grade="night", bloom=0.9,
              fx=[Glow(door_light, 520, (255, 170, 80), 0.5), Motes(40, 328, (255, 210, 150), (300, 400, 800, 1400), (0, -10), (1.2, 2.8), 120)])

    # E2: the div close in the doorway, the warm light behind her: "Well, well… a girl in my well!"
    durE2 = AU.BOW - AU.WELLWELL + 0.2
    LE = L(AU.WELLWELL - 0.2, "p3s3e")
    bgE = zoomed("well_bottom", mbg.well_bottom, 540, 900, 1.5, 7)
    zx = lambda X: (X - 540) * 1.5 + 540
    zy = lambda Y: (Y - 900) * 1.5 + 960

    def midE2(t):
        arch = (f'<path d="{mbg._pointed_arch(zx(x0), zx(x1), zy(top), zy(sill))}" fill="#ffc874" opacity="0.95"/>'
                f'<path d="{mbg._pointed_arch(zx(x0) + 30, zx(x1) - 30, zy(top) + 40, zy(sill))}" fill="#ffe6b0" opacity="0.6"/>')
        q = tp(LE, t, 329, turn=-0.3, gx=-0.75, gy=0.5, nod=10, tilt=-6, brow=0.6, furrow=0.5, smile=0.35,
               armR=neck_ik(DV, 560, 1046, 0.98, zx(x0) - 30, 1000, down=True), openR=True, armL="relaxed", wind=0.1)
        return arch + at_neck(DV, q, t, 560, 1046, 0.98)
    E2 = Shot(durE2, bgE, midE2, cam=cam_push(1.0, 1.05, 560, 820, durE2),
              light=dict(rim_point=(560, 7), rim_col=(1.0, 0.75, 0.4), rim_str=1.0, ambient=(0.82, 0.8, 0.86)), grade="fire", bloom=0.8,
              fx=[Glow(lambda t: (560, 640), 460, (255, 180, 90), 0.35)])

    # F: the girl close, a small polite bow: "Hello, Grandmother. The wind took my cotton…"
    durF = AU.COMEIN - AU.BOW
    LF = L(AU.BOW, "p3s3f")
    bgF = zoomed("well_bottom", mbg.well_bottom, 330, 950, 1.7, 8)

    def midF(t):
        bow = ease((t - 0.1) / 0.4) * (1 - ease((t - 1.1) / 0.4))
        q = tp(LF, t, 330, turn=0.3, gx=0.7, gy=-0.4 + 0.5 * bow, brow=0.6, furrow=-0.2, smile=0.25, nod=14 * bow, sad=0.25 * ease((t - 1.6) / 0.4),
               armL=("ik", 34, 330), armR=("ik", -34, 340), wind=0.1)
        return at_neck(G16, q, t, 520, 1050, 1.3)
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.04, 540, 880, durF), light=dict(rim=(6, -2), rim_col=(1.0, 0.76, 0.45), rim_str=0.8, ambient=(0.84, 0.84, 0.92)),
             grade="fire", bloom=0.6, fx=[Glow(lambda t: (1060, 900), 420, (255, 170, 80), 0.35)])

    # G: the div close: she sniffs, squints, then "Hmph! Polite, aren't you? Come in." and beckons with a long finger
    durG = AU.DUCK - AU.COMEIN
    LG = L(AU.COMEIN, "p3s3g")
    sn = AU.SNIFF_T - AU.COMEIN

    def midG(t):
        arch = (f'<path d="{mbg._pointed_arch(zx(x0), zx(x1), zy(top), zy(sill))}" fill="#ffc874" opacity="0.95"/>'
                f'<path d="{mbg._pointed_arch(zx(x0) + 30, zx(x1) - 30, zy(top) + 40, zy(sill))}" fill="#ffe6b0" opacity="0.6"/>')
        sniff = max(0.0, math.sin(min(1.0, max(0.0, (t - sn) / 0.9)) * math.pi * 2))
        beck = ease((t - (LG[0][1] + 1.4)) / 0.3)
        wag = math.sin(t * 9) * beck
        q = tp(LG, t, 331, turn=-0.28, gx=-0.7, gy=0.45, nod=8 + 4 * sniff, tilt=-4, brow=0.3 - 0.4 * sniff, furrow=0.7, smile=0.1 + 0.2 * beck,
               armR=neck_ik(DV, 560, 1046, 0.98, lerp(380, 300 + 30 * wag, beck), lerp(1200, 900 - 20 * wag, beck), down="auto"), openR=beck > 0.5,
               armL="relaxed", wind=0.1)
        if sniff > 0.1:
            q["blink"] = max(q["blink"], 0.6 * sniff)
        return arch + at_neck(DV, P(**q), t, 560, 1046, 0.98)
    G = Shot(durG, bgE, midG, cam=cam_push(1.05, 1.09, 560, 820, durG),
             light=dict(rim_point=(560, 7), rim_col=(1.0, 0.75, 0.4), rim_str=1.0, ambient=(0.82, 0.8, 0.86)), grade="fire", bloom=0.8,
             fx=[Glow(lambda t: (560, 640), 460, (255, 180, 90), 0.35)])

    # H: the div goes back in; the girl walks to the door and ducks in after her
    durH = AU.S["s4"] - AU.DUCK
    camH = CAM_DOOR(1.24, 1.28, durH)

    def midH(t):
        o = well_door(1.0)
        u = ease(t / 1.4)
        x = lerp(gx_ - 40, 540, u)
        q = P(turn=0.45 * (1 - u) + 0.0, gx=0.9 * (1 - u), gy=0.0, brow=0.4, furrow=0.2, armL="relaxed", armR="relaxed",
              legs="walk" if t < 1.5 else "stand", phase=t * 7, wind=0.1, nod=8 * ease((t - 1.3) / 0.4), blink=blink_at(t, 332))
        g = at_neck(G16, q, t, x, gyn, gs)
        if u > 0.75:     # she passes the threshold: she is inside the doorway
            g = f'<clipPath id="dwc2"><path d="{mbg._pointed_arch(x0, x1, top, sill)}"/></clipPath><g clip-path="url(#dwc2)">{g}</g>'
        return o + g
    H = Shot(durH, wellb(), midH, cam=camH, bg_par=1.0, light=dict(DOOR_L, ambient=(0.72, 0.72, 0.84)), grade="night", bloom=0.9, fade_out=0.6,
             fx=[Glow(lambda t: cam_xy(camH, t, (x0 + x1) / 2, (top + sill) / 2 + 100), 520, (255, 170, 80), 0.5)])
    return [A, B, C, D, E1, E2, F, G, H]


# ================================================================ S4 the messy house; the opposite (40.4-69.6)
DIV_AT = (860, 1480)             # where the div stands in the house, wide shots (x, feet)
DIV_K = 1.25                     # the div's scale over a person's at the same depth


def girl_house(t, x, feet, q):
    return at_feet(G16, q, t, x, feet, mbg.house_scale(feet))


def div_house_fig(t, x, feet, q):
    return at_feet(DV, q, t, x, feet, mbg.house_scale(feet) * DIV_K)


def s4():
    # A: the messy house, wide: the door at the back open; the girl steps in and looks round in dismay (narration)
    durA = AU.KNOCK - AU.MESS
    camA = cam_push(1.1, 1.14, 540, LIFT, durA)

    def midA(t):
        u = ease(t / 1.6)
        feet = lerp(1205, 1290, u); x = lerp(545, 520, u)
        look = math.sin(min(1.0, max(0.0, (t - 1.6) / 1.6)) * math.pi)
        q = P(turn=lerp(0.0, -0.4 + 0.8 * look, ease((t - 1.5) / 0.3)), gx=-0.6 + 1.2 * look, gy=-0.1, brow=0.6 + 0.3 * ease((t - 1.6) / 0.4),
              furrow=-0.3, sad=0.25, mouth_o=0.15 * ease((t - 2.0) / 0.3), legs="walk" if t < 1.6 else "stand", phase=t * 7, armL="chest",
              armR="relaxed", wind=0.05, blink=blink_at(t, 341))
        o = house_door_open()
        dq = P(turn=-0.3, gx=-0.6, gy=0.3, brow=0.2, furrow=0.6, smile=0.2, armL="hip", armR="relaxed", wind=0.05, blink=blink_at(t, 342))
        o += div_house_fig(t, DIV_AT[0], DIV_AT[1], dq)
        o += girl_house(t, x, feet, q)
        return o
    A = Shot(durA, house("messy"), midA, cam=camA, bg_par=1.0, light=MESSY_L, grade="night", bloom=0.6, fade_in=0.5,
             fx=[Motes(50, 343, (200, 190, 170), (0, 400, W, 1500), (4, 6), (1.2, 2.8), 90), Glow(lambda t: cam_xy(camA, t, *mbg.DH_LAMP), 200, (255, 200, 120), 0.35)])

    # B: the div sweeps her arm over the mess: "This is my house. Knock it down! Break everything!"
    durB = AU.THINK - AU.KNOCK
    LB = L(AU.KNOCK, "p3s4b")
    camB = cam_push(1.2, 1.26, 640, LIFT, durB)

    def midB(t):
        sweep = math.sin(min(1.0, max(0.0, (t - 1.2) / 1.6)) * math.pi)
        q = talk_pose(LB, t, 344, dict(turn=-0.3 + 0.2 * sweep, gx=-0.7 + 0.8 * sweep, gy=0.35, brow=0.4, furrow=0.8, smile=0.15,
                                        armR=(lerp(20, 110, sweep), lerp(30, -10, sweep)), openR=sweep > 0.3, armL="hip", nod=6, wind=0.05))
        gq = P(turn=0.3, gx=0.7, gy=-0.5, brow=0.8, furrow=-0.3, sad=0.3, armL="chest", armR="relaxed", wind=0.05, blink=blink_at(t, 345))
        return house_door_open() + girl_house(t, 470, 1320, gq) + div_house_fig(t, DIV_AT[0], DIV_AT[1], P(**q))
    B = Shot(durB, house("messy"), midB, cam=camB, bg_par=1.0, light=MESSY_L, grade="night", bloom=0.6,
             fx=[Motes(40, 346, (200, 190, 170), (0, 400, W, 1500), (4, 6), (1.2, 2.8), 90)])

    # C: the girl close, thinking: "The opposite…"; a little smile; she reaches for the broom
    durC = AU.MONTAGE - AU.THINK
    LC = L(AU.THINK, "p3s4c")
    bgC = zhouse("messy", 480, 1000, 1.8, 8)

    def midC(t):
        sm = ease((t - 1.2) / 0.4)
        reach = ease((t - 1.6) / 0.4)
        q = tp(LC, t, 347, turn=0.15 - 0.3 * reach, gx=0.3 - 1.0 * reach, gy=0.2 + 0.3 * reach, brow=0.3 + 0.3 * sm, furrow=0.2, smile=0.5 * sm,
               armL=("ik", 40, 330) if reach < 0.5 else "relaxed", armR=("ik", lerp(-40, -330, reach), lerp(330, 470, reach)), wind=0.05)
        return at_neck(G16, q, t, 560, 1050, 1.3)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.04, 540, 880, durC), light=dict(rim=(5, -3), rim_col=(1.0, 0.8, 0.55), rim_str=0.6, ambient=(0.86, 0.86, 0.94)),
             grade="night", bloom=0.5)

    # D1: the montage: she sweeps; dust flies; the room begins to change (narration: "So the girl did the opposite…")
    durD1 = AU.WASH - AU.MONTAGE
    camD1 = cam_push(1.14, 1.18, 540, LIFT, durD1)

    def midD1(t):
        x = 420 + 120 * ease(t / durD1)
        g, q = sweeper(G16, t, x, 1420, mbg.house_scale(1420), rate=2.6, amp=1.0, smile=0.4, gy=0.6)
        tip = (x - 90 * mbg.house_scale(1420), 1410)
        return g + dust_puffs(tip[0] - 40, tip[1], t, 1.0, seed=348)
    D1 = Shot(durD1, lambda t: house_mix(0.3 * t / durD1), midD1, cam=camD1, bg_par=1.0, light=MESSY_L, grade="night", bloom=0.6,
              fx=[Motes(90, 349, (210, 196, 170), (100, 700, 1000, 1700), (20, -24), (1.5, 3.6), 120)])

    # D2: she washes the pots in a basin, kneeling (close)
    durD2 = AU.SHELF - AU.WASH
    bgD2 = lambda t: house_mix(0.4 + 0.2 * t / durD2).crop((300, 642, 300 + W / 1.6, 642 + H / 1.6)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    bx, by = 560, 930

    def midD2(t):
        x, fl, s = 560, 1000, 0.78
        yn = seat_neck(G16, fl, s)
        sc = math.sin(t * 7)
        hand = (bx + 30 * sc, by - 70 + 12 * math.cos(t * 7))
        q = P(turn=0.1, gx=0.2, gy=0.9, brow=0.3, furrow=0.2, smile=0.45, nod=10, legs="sit",
              armL=neck_ik(G16, x, yn, s, hand[0] + 50, hand[1]), armR=neck_ik(G16, x, yn, s, hand[0] - 50, hand[1] + 10), wind=0.05,
              blink=blink_at(t, 350))
        o = at_neck(G16, q, t, x, yn, s) + basin(bx, by + 76, 1.25) + held_pot(hand[0], hand[1] - 20, 0.85, 20 * sc, "#b86a3a", 0)
        o += splash_drops(bx + 20, by + 60, (t * 1.6) % 1.0, 7, seed=int(t * 1.6) + 351)
        return o
    D2 = Shot(durD2, bgD2, midD2, cam=cam_push(1.0, 1.04, 540, 900, durD2), light=MESSY_L, grade="warm", bloom=0.5)

    # D3, D3b: the pots go up on the shelves; cut closer: she kneels at the hearth and blows on the embers: the fire catches
    durD3 = AU.SHINE - AU.SHELF
    CUT = 1.3
    camD3 = cam_push(1.24, 1.27, 520, LIFT, CUT)
    camD3b = cam_push(1.62, 1.7, 440, 1620, durD3 - CUT)

    def midD3(t):
        u = ease(t / 1.2)                                                    # at the shelves: a pot lifted up onto the lower board, at her right
        x, feet = 610, 1330
        s = mbg.house_scale(feet); yn = feet_neck(G16, feet, s)
        hand = (lerp(x + 50, 724, u), lerp(yn + 170, 852, u))
        q = P(turn=0.35, gx=0.8, gy=-0.3, smile=0.4, armL=neck_ik(G16, x, yn, s, hand[0], hand[1] + 6, down=True), armR="relaxed",
              wind=0.05, blink=blink_at(t, 352))
        return at_feet(G16, q, t, x, feet, s) + held_pot(hand[0], hand[1] - 22, 0.42, 0, "#4a7aa0", 1)

    def midD3b(t_):
        t = t_ + CUT
        k = ease((t - 1.5) / 1.0)
        x, fl = 470, 1250
        s = mbg.house_scale(fl + 60); yn = seat_neck(G16, fl, s)
        q = P(turn=-0.4, gx=-0.9, gy=0.3, smile=0.3 + 0.3 * k, legs="sit", armL=("ik", -60, 300), armR=("ik", -200, 260, "down"), wind=0.05,
              mouth_o=0.35 * (1 - k) * (0.5 + 0.5 * math.sin(t * 6)), blink=blink_at(t, 353))
        return fire_at(t, 0.2 + 0.8 * k) + at_neck(G16, q, t, x, yn, s)

    D3 = Shot(CUT, lambda t: house_mix(0.65 + 0.3 * t / durD3), midD3, cam=camD3, bg_par=1.0, light=FIRE_CATCH_L, grade="fire", bloom=0.6)
    D3b = Shot(durD3 - CUT, lambda t: house_mix(0.65 + 0.3 * (t + CUT) / durD3), midD3b, cam=camD3b, bg_par=1.0, light=FIRE_CATCH_L, grade="fire", bloom=0.6,
               fx=[Glow(lambda t: cam_xy(camD3b, t, *mbg.DH_FIRE), 420, (255, 150, 70), 0.4)])

    # D4: the room shines: wide, the fire lit; she stands proud, hands on her hips
    durD4 = AU.WHAT - AU.SHINE
    camD4 = cam_push(1.1, 1.14, 540, LIFT, durD4)

    def midD4(t):
        x, feet = 560, 1380
        s = mbg.house_scale(feet)
        bounce = 6 * max(0.0, math.sin(t * 5)) * (1 - ease((t - 1.2) / 0.4))
        q = P(turn=0.1 + 0.2 * math.sin(t * 0.8), gx=0.2 + 0.5 * math.sin(t * 0.8), gy=-0.2, smile=0.85, brow=0.5, nod=-bounce, armL="hip", armR="hip",
              wind=0.05, blink=blink_at(t, 354))
        o = fire_at(t) + at_feet(G16, q, t, x, feet, s)
        for j, (gx_, gy_) in enumerate(((780, 650), (940, 820), (860, 690), (300, 1040))):
            o += glint(gx_, gy_, max(0.0, math.sin(t * 3 + j * 1.7)), 22)
        return o
    D4 = Shot(durD4, house("clean"), midD4, cam=camD4, bg_par=1.0, light=HEARTH_L, grade="fire", bloom=0.7,
              fx=[Glow(lambda t: cam_xy(camD4, t, *mbg.DH_FIRE), 380, (255, 150, 70), 0.4), Glow(lambda t: cam_xy(camD4, t, *mbg.DH_LAMP), 200, (255, 200, 120), 0.3)])

    # E: the div comes back in and looks round, astonished: "What?! You didn't break anything!"
    durE = AU.SORRY - AU.WHAT
    LE = L(AU.WHAT, "p3s4e")
    camE = cam_push(1.16, 1.2, 700, LIFT, durE)

    def midE(t):
        u = ease(t / 0.8)
        look = ease((t - 0.2) / 0.6)
        up = ease((t - 0.5) / 0.4)
        q = talk_pose(LE, t, 355, dict(turn=lerp(-0.4, 0.3, look), gx=lerp(-0.8, 0.6, look), gy=0.0, brow=1.0, furrow=-0.6, smile=-0.2,
                                        armR=(lerp(20, 115, up), lerp(20, -30, up)), openR=up > 0.5, armL=(lerp(20, 115, up), lerp(20, -30, up)),
                                        openL=up > 0.5, wind=0.05, legs="walk" if t < 0.8 else "stand", phase=t * 6))
        gq = P(turn=0.3, gx=0.7, gy=-0.4, smile=0.3, armL=("ik", 34, 330), armR=("ik", -34, 340), wind=0.05, blink=blink_at(t, 356))
        return fire_at(t) + girl_house(t, 420, 1330, gq) + div_house_fig(t, lerp(1000, DIV_AT[0], u), DIV_AT[1], P(**q))
    E = Shot(durE, house("clean"), midE, cam=camE, bg_par=1.0, light=HEARTH_L, grade="fire", bloom=0.6,
             fx=[Glow(lambda t: cam_xy(camE, t, *mbg.DH_FIRE), 380, (255, 150, 70), 0.35)])

    # F: the girl close, politely: "I'm sorry, Grandmother. I cleaned it for you."
    durF = AU.HMPH - AU.SORRY
    LF = L(AU.SORRY, "p3s4f")
    bgF = zhouse("clean", 420, 1000, 1.8, 8)

    def midF(t):
        q = tp(LF, t, 357, turn=0.3, gx=0.7, gy=-0.4, brow=0.5, furrow=-0.2, smile=0.35, nod=6 * ease((t - 0.1) / 0.3), armL=("ik", 34, 330),
               armR=("ik", -34, 340), wind=0.05)
        return at_neck(G16, q, t, 520, 1050, 1.3)
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.04, 540, 880, durF), light=CLOSE_FIRE, grade="fire", bloom=0.5)

    # G: the div close: "Hmph." — she taps a shining pot on the shelf, and a small smile, one tooth
    durG = AU.S["s5"] - AU.HMPH
    LG = L(AU.HMPH, "p3s4g")
    bgG = zhouse("clean", 860, 860, 1.6, 7)

    def midG(t):
        tap = ease((t - 1.2) / 0.4)
        sm = ease((t - 1.9) / 0.5)
        q = tp(LG, t, 358, turn=-0.35 + 0.4 * tap, gx=-0.8 + 1.3 * tap, gy=0.3, brow=0.2 + 0.4 * sm, furrow=0.9 - 0.8 * sm, smile=-0.2 + 0.8 * sm,
               armL=arm_between(DV, "hip", neck_ik(DV, 520, 1050, 1.0, 880, 820, down="auto"), tap, 1), openL=tap > 0.5, armR="hip", wind=0.05)
        o = at_neck(DV, q, t, 520, 1050, 1.0)
        o += glint(900, 790, max(0.0, 1 - abs(t - 1.75) / 0.3), 30)
        return o
    G = Shot(durG, bgG, midG, cam=cam_push(1.0, 1.05, 540, 820, durG), light=CLOSE_FIRE, grade="fire", bloom=0.6, fade_out=0.5)
    return [A, B, C, D1, D2, D3, D3b, D4, E, F, G]


# ================================================================ S5 the hair; the pearls (69.6-85.4)
SEAT = (480, 1470)               # the div sitting on the kilim by the fire (x, floor)


def s5():
    # A: by the fire: the div sits down, bends her head: "Now, look in my hair. Is it full of lice?"
    durA = AU.PART_T - AU.HAIR
    LA = L(AU.HAIR, "p3s5a")
    camA = cam_push(1.2, 1.25, 520, LIFT, durA)

    def midA(t):
        dx, fl = SEAT
        ds = mbg.house_scale(fl) * DIV_K
        dyn = seat_neck(DV, fl, ds)
        bend = ease((t - 2.4) / 0.6)
        q = talk_pose(LA, t, 361, dict(turn=0.3, gx=0.6, gy=0.3 + 0.4 * bend, nod=6 + 14 * bend, tilt=4 + 8 * bend, brow=0.4, furrow=0.5, smile=0.2,
                                        legs="sit", armR=neck_ik(DV, dx, dyn, ds, dx - 330 * ds, dyn - 170 * ds, down=True), openR=True, armL=(12, 75),
                                        wind=0.05))
        gx_, gfeet = 800, 1400
        gq = P(turn=-0.3, gx=-0.7, gy=0.3, brow=0.7, furrow=-0.2, armL="chest", armR="chest", wind=0.05, blink=blink_at(t, 362))
        return fire_at(t) + at_neck(DV, P(**q), t, dx, dyn, ds) + girl_house(t, gx_, gfeet, gq)
    A = Shot(durA, house("clean"), midA, cam=camA, bg_par=1.0, light=HEARTH_NEAR, grade="fire", bloom=0.5, fade_in=0.4,
             fx=[Glow(lambda t: cam_xy(camA, t, *mbg.DH_FIRE), 220, (255, 150, 70), 0.22)])

    # B: close: the girl beside her parts the wild hair with both hands: "No, Grandmother. It's full of pearls." — pearls shine in it
    durB = AU.LAUGH - AU.PART_T
    LB = L(AU.PART_T, "p3s5b")
    bgB = zhouse("clean", 330, 980, 1.9, 9)
    pt = AU.PEARLS_T - AU.PART_T
    dx, dyn, dsc = 400, 1046, 0.98

    def midB(t):
        k = ease((t - pt) / 1.2)
        q = P(turn=0.35, gx=0.7, gy=-0.3 + 0.2 * k, nod=16, tilt=10, brow=0.4 + 0.4 * k, furrow=0.4 - 0.5 * k, smile=0.1 + 0.3 * k, legs="sit",
              pearls=k, armR=(12, 75), armL=(12, 75), wind=0.05, blink=blink_at(t, 363))
        o = at_neck(DV, q, t, dx, dyn, dsc)
        gx_, gyn, gs = 850, 780, 0.95
        part = math.sin(t * 2.5)
        hl = (640 + 14 * part, 640 + 10 * math.cos(t * 2.5)); hr = (690 - 14 * part, 760)
        gq = talk_pose(LB, t, 364, dict(turn=-0.35, gx=-0.8, gy=0.6, brow=0.5 + 0.3 * k, furrow=0.1, smile=0.2 + 0.5 * k, nod=8,
                                         armR=neck_ik(G16, gx_, gyn, gs, *hl, down="auto"), armL=neck_ik(G16, gx_, gyn, gs, *hr, down="auto"), wind=0.05))
        o += at_neck(G16, P(**gq), t, gx_, gyn, gs)
        return o
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 560, 820, durB), light=CLOSE_FIRE, grade="fire", bloom=0.7,
             fx=[Glow(lambda t: (420, 560) if t > pt else None, 360, (255, 245, 225), 0.25)])

    # C: the div's face: she touches her hair, finds a pearl, laughs: "Pearls! Ha! You are a kind girl."
    durC = AU.COTTON - AU.LAUGH
    LC = L(AU.LAUGH, "p3s5c")
    bgC = zhouse("clean", 300, 960, 1.9, 9)

    def midC(t):
        touch = ease((t - 0.1) / 0.4) * (1 - ease((t - 1.6) / 0.4))
        laugh = ease((t - 0.9) / 0.2) * (1 - ease((t - 2.2) / 0.3))
        q = tp(LC, t, 365, turn=0.1, gx=0.2, gy=-0.1, brow=0.7, furrow=-0.4, smile=0.6 + 0.3 * laugh, pearls=1.0, tilt=4 * math.sin(t * 7) * laugh,
               armR=neck_ik(DV, 540, 1052, 1.05, 250, 760, down=True) if touch > 0.2 else (12, 75), openR=touch > 0.2, armL=(12, 75), legs="sit", wind=0.05)
        if laugh > 0:
            q["blink"] = max(q["blink"], 0.85 * laugh)
        return at_neck(DV, q, t, 540, 1052, 1.05)
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.05, 540, 820, durC), light=CLOSE_FIRE, grade="fire", bloom=0.7)

    # D: she holds out the cotton in her long-nailed hand; the girl takes it: "Here is your cotton. Now listen…"
    durD = AU.S["s6"] - AU.COTTON
    LD = L(AU.COTTON, "p3s5d")
    camD = cam_push(1.36, 1.4, 560, LIFT, durD)

    def midD(t):
        dx, fl = SEAT
        ds = mbg.house_scale(fl) * DIV_K
        dyn = seat_neck(DV, fl, ds)
        gx_, gfeet = 760, 1420
        gs = mbg.house_scale(gfeet); gyn = feet_neck(G16, gfeet, gs)
        offer = ease((t - 0.3) / 0.5)
        take = ease((t - 1.8) / 0.4)
        ball = held = (lerp(dx + 80, 650, offer), lerp(dyn + 200, gyn + 260 * gs, offer))
        if take > 0:
            ball = (lerp(ball[0], gx_ + 10, take), lerp(ball[1], gyn + 230 * gs, take))
        q = talk_pose(LD, t, 366, dict(turn=0.35, gx=0.7, gy=0.2, smile=0.5, brow=0.3, furrow=0.3, legs="sit", pearls=1.0,
                                        armL=arm_between(DV, neck_ik(DV, dx, dyn, ds, held[0] - 10, held[1] + 20, down="auto"), (12, 75), ease((t - 2.0) / 0.4), 1),
                                        openL=True, armR=(12, 75), wind=0.05))
        # the arm on the div's side takes it, the other hand comes to it
        gq = P(turn=-0.3, gx=-0.7, gy=0.3 - 0.4 * take, smile=0.3 + 0.5 * take, brow=0.6,
               armR=arm_between(G16, "chest", neck_ik(G16, gx_, gyn, gs, ball[0] + 16, ball[1] + 8, down="auto"), ease((t - 1.1) / 0.4), -1),
               armL=arm_between(G16, "relaxed", neck_ik(G16, gx_, gyn, gs, ball[0] + 34, ball[1] + 12, down="auto"), ease((t - 1.9) / 0.3), 1),
               wind=0.05, blink=blink_at(t, 367))
        return (fire_at(t) + at_neck(DV, P(**q), t, dx, dyn, ds) + at_feet(G16, gq, t, gx_, gfeet, gs) + cotton_ball(ball[0], ball[1] - 14, 26, rot=0, seed=3))
    D = Shot(durD, house("clean"), midD, cam=camD, bg_par=1.0, light=HEARTH_NEAR, grade="fire", bloom=0.5,
             fx=[Glow(lambda t: cam_xy(camD, t, *mbg.DH_FIRE), 220, (255, 150, 70), 0.22)])
    return [A, B, C, D]


# ================================================================ S6 the rules (85.4-99.4)
def s6():
    # A: the div close, a long finger up: "On your way up, a yellow water will come. Don't touch it!" "Then a white water… Wash your face"
    durA = AU.REPEAT - AU.RULES
    LA = L(AU.RULES, "p3s6a", "p3s6b")
    bgA = zhouse("clean", 300, 940, 1.9, 9)
    wag_t = LA[0][1] + 2.1            # "Don't touch it!"
    wash_t = LA[1][1] + 1.6           # "Wash your face in it."

    def midA(t):
        x, yn, s = 540, 1052, 1.05
        wag = math.sin(t * 10) * max(0.0, 1 - abs(t - wag_t - 0.3) / 0.5)
        wash = math.sin(min(1.0, max(0.0, (t - wash_t) / 1.2)) * math.pi)
        face = head_xy(DV, x, yn, s, 0, -150)
        if wash > 0.05:
            armR = neck_ik(DV, x, yn, s, face[0] - 60 + 30 * math.sin(t * 8), face[1] + 20, down=True); openR = True
        else:
            armR = neck_ik(DV, x, yn, s, 300 + 20 * wag, 700 - 10 * wag, down=True); openR = False
        q = tp(LA, t, 371, turn=0.05, gx=0.1, gy=0.1, brow=0.5 - 0.6 * abs(wag), furrow=0.8, smile=0.0 + 0.3 * wash, pearls=1.0,
               armR=armR, openR=openR, armL=(12, 75), legs="sit", wind=0.05, nod=4 * wag)
        return at_neck(DV, q, t, x, yn, s)

    A = Shot(durA, bgA, midA, cam=cam_push(1.0, 1.06, 540, 820, durA), light=CLOSE_FIRE, grade="fire", bloom=0.6)

    # B: the girl close, counting on her fingers: "Yellow: don't touch. White: wash my face."
    durB = AU.BYE - AU.REPEAT
    LB = L(AU.REPEAT, "p3s6c")
    bgB = zhouse("clean", 640, 980, 1.8, 9)

    def midB(t):
        second = ease((t - 1.6) / 0.3)
        q = tp(LB, t, 372, turn=0.2, gx=0.4 - 0.6 * second, gy=-0.3, brow=0.6, furrow=0.3, smile=0.2, nod=4 * math.sin(t * 3),
               armR=("ik", lerp(-40, 60, second), 230), openR=True, armL="chest", wind=0.05)
        return at_neck(G16, q, t, 540, 1050, 1.3)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.04, 540, 880, durB), light=CLOSE_FIRE, grade="fire", bloom=0.5)

    # C: by the door: she bows, "Thank you, Grandmother!", and runs out through the door; the div waves
    durC = AU.S["s7"] - AU.BYE
    camC = cam_push(1.14, 1.18, 560, LIFT, durC)

    def midC(t):
        o = house_door_open() + fire_at(t)
        bow = math.sin(min(1.0, max(0.0, (t - 0.2) / 0.8)) * math.pi)
        run = ease((t - 1.3) / 1.2)
        feet = lerp(1330, 1200, run); x = lerp(470, 542, run)
        s = mbg.house_scale(feet)
        q = P(turn=lerp(-0.4, 0.0, run), gx=lerp(-0.8, 0.0, run), gy=0.3 * bow, smile=0.7, nod=18 * bow, armL="chest", armR="chest",
              legs="walk" if t > 1.3 else "stand", phase=t * 10, wind=0.1, blink=blink_at(t, 373))
        g = at_feet(G16, q, t, x, feet, s)
        if run > 0.85:
            x0, top, x1, sill = mbg.DH_DOOR
            g = f'<clipPath id="hdc"><path d="{mbg._pointed_arch(x0, x1, top, sill)}"/></clipPath><g clip-path="url(#hdc)" opacity="{1 - ease((run - 0.85) / 0.15):.2f}">{g}</g>'
        wave = math.sin(t * 6) if t > 1.5 else 0.0
        dq = P(turn=-0.35, gx=-0.7 + 0.4 * run, gy=0.1, smile=0.6, pearls=1.0, armR=(120 + 20 * wave, -30) if t > 1.5 else "relaxed", openR=True,
               armL="hip", wind=0.05, blink=blink_at(t, 374))
        return o + g + div_house_fig(t, DIV_AT[0], DIV_AT[1], dq)
    C = Shot(durC, house("clean"), midC, cam=camC, bg_par=1.0, light=HEARTH_L, grade="fire", bloom=0.6, fade_out=0.5,
             fx=[Glow(lambda t: cam_xy(camC, t, *mbg.DH_FIRE), 380, (255, 150, 70), 0.4)])
    return [A, B, C]


# ================================================================ S7 the waters; out of the well at night (99.4-123.0)
ROPE_X = 430


def shaft_wall():
    return mp("shaft_side", mbg.shaft_side)


def climber(S, t, yn, s=0.95, reach=None, face_hand=0.0, **kw):
    """the girl on the rope (hands above her head), her neck at (ROPE_X + 2, yn); reach: a screen point her left hand reaches for;
    face_hand 0..1: her left hand comes to her face"""
    x = ROPE_X + 4
    q = dict(turn=0.15, gx=0.2, gy=-0.3, brow=0.5, furrow=0.3, armR=("ik", -10, -470, "down"), armL=("ik", 12, -360, "down"), wind=0.2,
             blink=blink_at(t, 381))
    q.update(kw)
    if reach is not None:
        q["armL"] = neck_ik(S, x, yn, s, *reach, down=True)
    if face_hand > 0:
        fx_, fy_ = head_xy(S, x, yn, s, 30, -150, q)
        q["armL"] = neck_ik(S, x, yn, s, lerp(x + 260, fx_ + 30, face_hand), lerp(yn - 120, fy_ + 10, face_hand), down=True)
        q["openL"] = True
    return at_neck(S, P(**q), t, x, yn, s), q


def s7():
    xa, ya, xb, yb = 900, 300, 820, 1950          # the crack and the pour of water
    # A: she climbs; golden water bursts from the wall; she reaches… and pulls her hand back (narration)
    durA = AU.WHITE - AU.CLIMB
    bt = AU.BURST_T - AU.CLIMB

    def midA(t):
        yn = 1020 - 50 * ease(t / 1.5) - 10 * math.sin(t * 2)
        k = ease((t - bt) / 0.7)
        tempt = math.sin(min(1.0, max(0.0, (t - (bt + 1.6)) / 1.8)) * math.pi)
        look = ease((t - bt) / 0.4)
        o = rope((ROPE_X, -100), (ROPE_X + 8 * math.sin(t * 1.3), 2000), sag=0, col="#b8a47e", w=6)
        o += waterfall(xa, ya, xb, yb, t, "yellow", k, w=104)
        g, _ = climber(G16, t, yn, 0.95, reach=(lerp(560, 760, tempt), lerp(760, 820, tempt)) if tempt > 0.02 else None,
                       turn=lerp(0.15, 0.4, look), gx=lerp(0.2, 0.9, look), gy=lerp(-0.4, 0.1, look), brow=0.5 + 0.4 * look, furrow=0.3 - 0.6 * tempt,
                       mouth_o=0.2 * look * (1 - tempt), smile=0.0)
        return o + g

    def gold_glow(t):
        return (xb, 900) if t > bt else None
    A = Shot(durA, shaft_wall(), midA, cam=cam_push(1.0, 1.04, 540, 860, durA), light=dict(rim=(6, -3), rim_col=(1.0, 0.85, 0.45), rim_str=0.7, ambient=(0.78, 0.8, 0.9)),
             grade="night", bloom=0.8, fx=[Glow(gold_glow, 420, (255, 200, 80), 0.35)])

    # B: the water turns white, shining; she cups it in her hand and washes her face; the flash; the moon (narration)
    durB = AU.NIGHT - AU.WHITE
    tt = AU.TURN_T - AU.WHITE
    st = AU.SPLASH_T - AU.WHITE
    ft = AU.FLASH_T - AU.WHITE

    def midB(t):
        yn = 970 - 10 * math.sin(t * 2)
        o = rope((ROPE_X, -100), (ROPE_X + 6 * math.sin(t * 1.3), 2000), sag=0, col="#b8a47e", w=6)
        c = ease((t - tt) / 0.8)
        o += waterfall(xa, ya, xb, yb, t, "yellow", 1.0, w=104) if c < 1 else ""
        if c > 0:
            o += f'<g opacity="{c:.2f}">' + waterfall(xa, ya, xb, yb, t, "white", 1.0, w=104) + '</g>'
        cup = ease((t - (st - 1.2)) / 0.5)
        face = ease((t - (st - 0.5)) / 0.4) * (1 - ease((t - (st + 1.4)) / 0.4))
        moon = ease((t - ft) / 0.3)
        S = GM if t > ft - 0.05 else G16
        kw = dict(turn=0.3, gx=0.7 - 0.6 * face, gy=-0.1, brow=0.6, furrow=-0.2, smile=0.15, moon=moon)
        if face > 0.05:
            kw["blink"] = 1.0
        g, q = climber(S, t, yn, 0.95, reach=(lerp(560, xb - 30, cup), lerp(800, 830, cup)) if (cup > 0.02 and face < 0.05) else None,
                       face_hand=face, **kw)
        o += g
        if face > 0.05:
            fx_, fy_ = head_xy(S, ROPE_X + 4, yn, 0.95, 0, -170, q)
            o += splash_drops(fx_, fy_, (t - (st - 0.1)) / 0.6, 10, seed=382, col="#f4faff", spread=120)
            o += splash_drops(fx_, fy_, (t - (st + 0.6)) / 0.6, 8, seed=383, col="#f4faff", spread=100)
        return o

    def white_glow(t):
        return (xb, 900) if t > tt else None

    def face_glow(t):
        if t < ft:
            return None
        return (ROPE_X + 20, 820)
    B = Shot(durB, shaft_wall(), midB, cam=cam_push(1.04, 1.1, 520, 860, durB), light=dict(rim=(6, -3), rim_col=(0.95, 0.97, 1.0), rim_str=0.8, ambient=(0.82, 0.84, 0.94)),
             grade="night", bloom=0.9, fade_out=0.4,
             fx=[Glow(white_glow, 440, (235, 245, 255), 0.35), Glow(face_glow, 300, (225, 238, 255), 0.45), flash(ft, 0.9, (240, 246, 255), 0.95)])

    # C: night, the old well in the meadow: a silver light rises from it (narration); her hands grip the rim
    bgN = mp("well_night", lambda: mbg.well("night"))
    fgN = mp("well_front_night", lambda: mbg.well_front("night"))
    cx, rim, hw = mbg.WELL
    durC = AU.RISE - AU.NIGHT
    camC = cam_push(1.0, 1.05, 540, 960, durC)
    ht = AU.HANDS_T - AU.NIGHT

    def midC(t):
        u = ease((t - ht) / 0.5)
        if u <= 0:
            return ""
        yn = lerp(1300, 1232, u)
        q = P(turn=0.0, gx=0.0, gy=-0.6, armR=neck_ik(GM, cx, yn, 0.62, cx - 140, rim - 22), armL=neck_ik(GM, cx, yn, 0.62, cx + 150, rim - 18),
              moon=1.0, wind=0.2)
        return at_neck(GM, q, t, cx, yn, 0.62)
    C = Shot(durC, bgN, midC, fg=fgN, cam=camC, pre_fx=[well_glow(lambda t: 0.25 + 0.75 * ease(t / 2.2))], light=MOON_L, grade="night", bloom=0.9,
             fade_in=0.5, fx=[Motes(40, 384, (215, 230, 255), (300, 500, 780, 1000), (0, -40), (1.2, 3.0), 140)])

    # D: closer: she rises out of the well, the moon on her forehead lights up; she looks at her glowing palm: "This light… is it coming
    # from me?"
    durD = AU.COW_T - AU.RISE
    LD = L(AU.RISE, "p3s7d")
    camD = cam_push(1.68, 1.74, 540, 960, durD, 0, 0, -70, -76)
    sB = 0.7

    def poseD(t):
        rise = ease(t / 1.0)
        yn = lerp(1170, 986, rise)
        shine = ease((t - 0.7) / 0.5)
        palm = ease((t - 1.4) / 0.5)
        look_palm = ease((t - 1.5) / 0.4) * (1 - ease((t - 3.6) / 0.4))
        hand_r = (lerp(cx - 205, cx - 150, palm), lerp(rim - 8, rim - 52, palm))
        q = talk_pose(LD, t, 385, dict(turn=0.05, gx=-0.2 * look_palm, gy=-0.5 + 1.3 * look_palm - 0.3 * ease((t - 3.6) / 0.4),
                                        brow=0.6 + 0.4 * shine, furrow=-0.3, moon=0.15 + 0.85 * shine, wind=0.3, openR=palm > 0.5,
                                        armR=neck_ik(GM, cx, yn, sB, *hand_r, down=True), armL=neck_ik(GM, cx, yn, sB, cx + 205, rim - 8, down=True)))
        return yn, q

    def midD(t):
        yn, q = poseD(t)
        return in_well(at_neck(GM, P(**q), t, cx, yn, sB))

    def moonpos(t):
        yn, q = poseD(t)
        x, y = head_xy(GM, cx, yn, sB, 0, -240, q)
        sx, sy = cam_xy(camD, t, x, y)
        return sx, sy, q["moon"]
    D = Shot(durD, bgN, midD, fg=fgN, cam=camD, bg_par=1.0, pre_fx=[well_glow(lambda t: 1.0 - 0.6 * ease(t / 1.2))],
             light=dict(ambient=(0.62, 0.7, 0.94), rim=(0, -3), rim_col=(0.82, 0.9, 1.0), rim_str=0.7, point=(540, 640, 560, 0.8, 1.14, (0.85, 0.92, 1.0))),
             grade="night", bloom=0.8,
             fx=[rays(lambda t: moonpos(t), n=10, length=460, a=0.09, seed=4),
                 Glow(lambda t: (moonpos(t)[0], moonpos(t)[1] - 30) if moonpos(t)[2] > 0.05 else None, 170, (215, 230, 255), 0.28),
                 Motes(30, 386, (215, 230, 255), (300, 400, 780, 1000), (0, -30), (1.2, 3.0), 120)])

    # E: the cow beside the well, her eyes shining: "My moon… now you shine like the moon in the sky."
    durE = AU.HUG - AU.COW_T
    LE = L(AU.COW_T, "p3s7e")
    bgE = zoomed("well_night", lambda: mbg.well("night"), 880, 900, 1.8, 9)

    def midE(t):
        bl = 1.0 if 2.5 < t < 2.65 else 0.0
        return (f'<g transform="translate(540,{740 + 4 * math.sin(t * 0.9):.1f}) rotate({-2 + 2 * math.sin(t * 0.6):.1f},540,740) scale(0.9)">' +
                cow_face(t, blink=bl, gx=-0.35, gy=0.15, sad=0.1, mouth_o=lip(LE, t), glow=0.55) + '</g>')
    E = Shot(durE, bgE, midE, cam=cam_push(1.0, 1.05, 540, 800, durE), light=dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.78, 0.82, 0.98)),
             grade="night", bloom=0.7, fx=[Glow(lambda t: (120, 700), 360, (215, 230, 255), 0.3),
                                         Motes(30, 387, (255, 232, 160), (100, 300, 980, 1300), (0, -14), (1.5, 3.0), 110)])

    # F: she hugs the cow's head in the moonlight, her forehead shining; fade
    durF = AU.S["s8"] - AU.HUG
    bgF = zoomed("well_night", lambda: mbg.well("night"), 760, 900, 1.7, 8)

    def midF(t):
        cxf, cyf, cs = 800, 690, 0.66
        face = (f'<g transform="translate({cxf},{cyf + 3 * math.sin(t * 0.9):.1f}) rotate(-8,{cxf},{cyf}) scale({cs})">' +
                cow_face(t, blink=0.85, gx=-0.4, gy=0.1, sad=0.0, glow=0.5) + '</g>')
        x, yn, s = 360, 1046, 1.1
        q = P(turn=0.45, gx=0.8, gy=0.1, tilt=9, nod=4, smile=0.7, blink=0.9, moon=1.0,
              armL=neck_ik(GM, x, yn, s, 700, 990, down=True), armR=neck_ik(GM, x, yn, s, 640, 1050), wind=0.2)
        return face + at_neck(GM, q, t, x, yn, s)

    def mp_(t):
        return (360 + 1.1 * 0.95 * 12 * 0.45, 1046 - 1.1 * (0.95 * 240 - 14))
    F = Shot(durF, bgF, midF, cam=cam_push(1.0, 1.04, 540, 820, durF), light=dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.74, 0.8, 0.98)),
             grade="night", bloom=0.8, fade_out=0.6, fx=[Glow(mp_, 220, (225, 238, 255), 0.4)])
    return [A, B, C, D, E, F]


# ================================================================ S8 home: the scarf (123.0-137.6)
def s8():
    # A: the yard at night: she comes home with the cow, her scarf pulled down over her brow and up over her chin; light leaks (narration)
    durA = AU.MB_T - AU.HOME
    camA = cam_push(1.14, 1.18, 540, LIFT, durA)

    def headpt(x, feet, s, q):
        yn = feet_neck(GM, feet, s)
        return head_xy(GM, x, yn, s, 0, -240, q)

    def poseA(t):
        u = ease(t / 2.6)
        x = lerp(-20, 520, u); feet = 1330; s = mbg.yard_scale(feet)
        q = P(turn=0.25, gx=0.5, gy=0.4, nod=8, sad=0.3, brow=0.4, legs="walk" if t < 2.6 else "stand", phase=t * 6, moon=1.0, veil=1.0,
              armL=("ik", 46, -40, "auto"), armR="relaxed", wind=0.2, blink=blink_at(t, 391))
        return x, feet, s, q

    def midA(t):
        x, feet, s, q = poseA(t)
        o = cow_at(t, x - 330, 1312, 0.82, flip=True, walk=t < 2.6, phase=t * 5.0, look=0.1, ear=0.2)
        return o + at_feet(GM, q, t, x, feet, s)

    def leak(t):
        x, feet, s, q = poseA(t)
        return cam_xy(camA, t, *headpt(x, feet, s, q))
    A = Shot(durA, yard("night"), midA, cam=camA, bg_par=1.0, light=YNIGHT, grade="night", bloom=0.7, fade_in=0.5,
             fx=[Glow(leak, 120, (225, 238, 255), 0.35)])

    # B: Molla Baji at the house door with a lamp, a hand on her hip: "Where were you all day? What are you hiding?"
    durB = AU.PULL - AU.MB_T
    LB = L(AU.MB_T, "p3s8b")
    bgB = zoomed("yard_night", lambda: mbg.yard("night"), 700, 1000, 1.7, 8)

    def midB(t):
        q = tp(LB, t, 392, turn=-0.3, gx=-0.8, gy=0.1, smile=-0.4, furrow=1.0, brow=-0.3, armR="hold_lantern", propR="lantern", armL="hip", wind=0.1)
        return at_neck(MOLLA_BAJI, q, t, 560, 1050, 1.2)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 560, 860, durB), light=dict(lamp_light(380, 1400, r=1000), ambient=(0.78, 0.76, 0.9)),
             grade="fire", bloom=0.6, fx=[Glow(lambda t: (380, 1400), 260, (255, 190, 110), 0.45)])

    # C: Molla Baji steps up, pulls the scarf back: the moon blazes out; her face lit, shocked: "Where did you get that?!" (end card on it)
    durC = AU.TOTAL - AU.PULL
    pt = AU.PULL_T - AU.PULL
    LC = L(AU.PULL, "p3s8c")
    bgC = zoomed("yard_night", lambda: mbg.yard("night"), 520, 1000, 1.6, 8)
    gx_, gyn, gs = 340, 1040, 1.05
    mx_, myn, ms = 720, 1040, 1.08

    def gpose(t):
        pull = ease((t - pt) / 0.3)
        up = ease((t - pt - 0.4) / 0.5)
        return P(turn=0.35, gx=0.6, gy=0.5 - 0.6 * up, nod=10 - 10 * up, sad=0.4 + 0.2 * up, brow=0.5 + 0.4 * up, furrow=-0.3, moon=1.0, veil=1.0 - pull,
                 armL=("ik", 34, 330), armR=("ik", -34, 340), wind=0.1, blink=blink_at(t, 393))

    def midC(t):
        q = gpose(t)
        reach = ease((t - 0.3) / 0.8)
        pull = ease((t - pt) / 0.3)
        back = ease((t - pt - 0.35) / 0.4)          # she recoils from the light, a hand to her chest
        fpt = head_xy(GM, gx_, gyn, gs, 0, -250, q)
        mx = mx_ + 50 * back
        hand = (lerp(mx_ - 120, fpt[0] + 50, reach) + 70 * pull, lerp(myn + 300, fpt[1] + 10, reach) - 40 * pull)
        armR = arm_between(MOLLA_BAJI, neck_ik(MOLLA_BAJI, mx, myn, ms, *hand, down="auto"), "chest", back, -1)
        mq = talk_pose(LC, t, 394, dict(turn=-0.35 + 0.1 * back, gx=-0.85, gy=0.2, smile=-0.4, furrow=1.0 - 1.4 * back, brow=-0.3 + 1.3 * back,
                                         armR=armR, armL=arm_between(MOLLA_BAJI, "hip", "chest", back, 1), nod=-6 * back, wind=0.1))
        if back > 0.5:
            mq["blink"] = 0.0
        o = at_neck(GM, q, t, gx_, gyn, gs)
        o += at_neck(MOLLA_BAJI, P(**mq), t, mx, myn, ms)
        if 0.2 < pull and back < 0.02:     # the scarf's edge in her fingers
            o += f'<path d="M {hand[0] - 24:.1f} {hand[1] + 8:.1f} q 30 -14 54 4" stroke="{GM["scarf_col"]}" stroke-width="16" fill="none" stroke-linecap="round"/>'
        return o

    def moonC(t):
        q = gpose(t)
        x, y = head_xy(GM, gx_, gyn, gs, 0, -240, q)
        k = ease((t - pt) / 0.3)
        return x, y, k
    C = Shot(durC, bgC, midC, cam=cam_push(1.0, 1.06, 540, 840, durC),
             light=dict(rim=(-5, -2), rim_col=(0.85, 0.92, 1.0), rim_str=0.7, ambient=(0.76, 0.8, 0.98), point=(330, 700, 800, 0.85, 1.2, (0.8, 0.88, 1.0))),
             grade="night", bloom=0.8,
             fx=[Glow(lambda t: moonC(t)[:2] if moonC(t)[2] < 0.05 else None, 90, (225, 238, 255), 0.3),
                 rays(lambda t: moonC(t), n=12, length=700, col=(225, 236, 255), a=0.12, spin=0.05, seed=8),
                 Glow(lambda t: (moonC(t)[0], moonC(t)[1]) if moonC(t)[2] > 0.05 else None, 360, (225, 238, 255), 0.45),
                 flash(AU.REVEAL_T - AU.PULL, 0.6, (232, 240, 255), 0.55)])
    return [A, B, C]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8}
