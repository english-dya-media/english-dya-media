"""Part 5 · The Shoe — 2D cartoon (the last part of Mah Pishani and of the cartoon series). Timing matches mahpishani/p05_audio.py.
New here: the girl's festival dress like the night sky (cast GIRL_GOWN: chars pattern "stars", golden shoes) and the bride (GIRL_BRIDE), the
king's son (PRINCE), the queen (QUEEN) and her maid (MAID), women at the festival (FEST_A-D), a girl of the town (TOWN_GIRL); the family's
hen, chicks and rooster (mp_birds); the ford by night and morning (mbg.ford) and the king's garden (mbg.palace_garden). Scene helpers:
`gold_shoe` (the golden slipper, side view), `oven`/`oven_lid`/`oven_front`/`in_oven` (the clay oven in the yard, its wooden lid, a person
rising out of its mouth), `shoe_cushion` (the shoe on a velvet cushion), `stool`, `bare_foot`/`foot_in_shoe` (close-ups of the shoe being
tried), `gown_float` (the dress and shoes rising from the jar), `swirl` (sparkles spiralling round a person), `heaps` (the mixed grain
sorted into rice and lentils), `ripples_at` (rings on water), `torch_bearer`."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, mouth
from chars import pose, FEET, OUT, fmt, horse
from stage import at_neck, at_feet, Glow, lw_for, rider, rising
import bgs, mbg, hbg
from cast import *
from mp_birds import hen, chick, rooster
from p01_scenes import (P, cam_xy, neck_ik, feet_neck, seat_neck, head_xy, eye_xy, mp, zoomed, yard, glint, flash, rays, lamp_light, pigeons,
                        NIGHT_L, MORNING, MORNING_CLOSE, DUSK_L, DAY, LIFT)
from p02_scenes import rope, tear, shake, sweeper
from p04_scenes import (flop, doorway_glow, smoke_puff, grain_heap, small_jar, earth_mound, petals, DUSK_CLOSE, DAWN_L)
import p05_audio as AU

GM = GIRL_MOON
GG = GIRL_GOWN
GB_ = GIRL_BRIDE
MB = MOLLA_BAJI
MBF = MOLLA_BAJI_FEST
ST = STEPSISTER_TAIL
SF = STEPSISTER_FEST
GOLD = "#e8b83a"


def tp(lines, t, seed, **kw):
    return P(**talk_pose(lines, t, seed, kw))


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]"""
    return [(i, [t for lid, t in AU.LINES if lid == i][0] - t0) for i in ids]


def lip(lines, t):
    return mouth(lines, t)


# ---------------------------------------------------------------- lights
GARDEN_L = dict(rim=(5, -3), rim_col=(1.0, 0.76, 0.46), rim_str=0.8, ambient=(0.82, 0.8, 0.94), ramp=(0, W, 0.96, 1.02))
GARDEN_CLOSE = dict(rim=(6, -2), rim_col=(1.0, 0.74, 0.44), rim_str=0.85, ambient=(0.86, 0.82, 0.94))
FORD_N = dict(rim=(-5, -3), rim_col=(0.78, 0.86, 1.0), rim_str=0.75, ambient=(0.62, 0.68, 0.92))
FORD_M = dict(rim=(-6, -2), rim_col=(1.0, 0.9, 0.7), rim_str=0.7, ramp=(0, W, 1.06, 0.94))
YARD_DAY = dict(rim=(5, -3), rim_col=(1.0, 0.9, 0.7), rim_str=0.6, ramp=(0, W, 0.94, 1.04))
WEDDING_L = dict(rim=(5, -3), rim_col=(1.0, 0.72, 0.5), rim_str=0.8, ambient=(0.98, 0.88, 0.9), ramp=(0, W, 0.94, 1.04))


# ---------------------------------------------------------------- props
def gold_shoe(x, y, s=1.0, ang=0.0, flip=False, glint_k=0.0, dim=0.0):
    """the golden slipper, side view with the curled toe to the right; (x, y) the middle of the sole's bottom; ~150 x 60 at s 1"""
    sx = -s if flip else s
    sw = 3.2 / max(0.35, s) ** 0.5
    o = (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sx:.3f},{s:.3f})">'
         f'<path d="M -62 -4 C -64 4, -52 8, -32 8 L 40 8 C 58 8, 70 -2, 76 -16 C 80 -28, 74 -36, 68 -32 C 66 -22, 58 -12, 44 -10 L -54 -10 C -60 -10, -62 -8, -62 -4 Z" '
         f'fill="#a8781e" stroke="{OUT}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
         f'<path d="M -60 -8 C -64 -26, -50 -32, -40 -26 L -34 -10 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
         f'<path d="M -14 -10 C -10 -36, 18 -50, 46 -40 C 60 -34, 70 -28, 72 -20 C 62 -12, 52 -10, 42 -10 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
         f'<path d="M 68 -32 C 76 -46, 90 -46, 88 -34 C 86 -26, 78 -28, 80 -33" stroke="{OUT}" stroke-width="{sw * 2.6:.2f}" fill="none" stroke-linecap="round"/>'
         f'<path d="M 68 -32 C 76 -46, 90 -46, 88 -34 C 86 -26, 78 -28, 80 -33" stroke="{GOLD}" stroke-width="{sw * 1.4:.2f}" fill="none" stroke-linecap="round"/>'
         f'<path d="M -6 -20 C 8 -34, 28 -40, 50 -34" stroke="#fff0b0" stroke-width="{sw * 0.9:.2f}" fill="none" opacity="0.9"/>'
         f'<path d="M -56 -4 L 60 -4" stroke="#f0d070" stroke-width="{sw * 0.8:.2f}" opacity="0.7"/>'
         f'<circle cx="24" cy="-34" r="7" fill="#c4141e" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}"/><circle cx="22" cy="-36" r="2.4" fill="#ffd0d0"/>'
         + "".join(f'<circle cx="{px}" cy="{py}" r="3.4" fill="#3ac0c0" stroke="{OUT}" stroke-width="{sw * 0.5:.2f}"/>' for px, py in ((2, -22), (10, -29), (40, -39), (56, -33)))
         + '</g>')
    if dim > 0:
        o = f'<g opacity="{1 - dim:.2f}">{o}</g>'
    if glint_k > 0:
        a = math.radians(ang)
        gx, gy = x + (40 * math.cos(a) + 40 * math.sin(a)) * sx, y + (40 * math.sin(a) - 44 * math.cos(a)) * s
        o += glint(gx, gy, glint_k, 30 * s)
    return o


def oven(x, base, s=1.0, glow=0.0):
    """the clay oven (tanoor) standing in the yard (hbg.tanoor, cold: glow 0): its mouth's middle at (x, base - 292 s)"""
    return f'<defs>{bgs.FILTERS}</defs><g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">{hbg.tanoor(0, 0, glow)}</g>'


def oven_front(x, base, s=1.0):
    """the front half of the oven's rim, drawn over anyone standing in its mouth"""
    return (f'<g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">'
            f'<path d="M -140 -286 C -70 -262, 70 -262, 140 -286 L 104 -292 C 60 -274, -60 -274, -104 -292 Z" fill="#5a3a26" stroke="#2a1608" stroke-width="5"/>'
            f'<path d="M -120 -280 C -60 -264, 50 -264, 120 -278" stroke="#7a5236" stroke-width="5" fill="none" opacity="0.7"/></g>')


def in_oven(x, base, s, body, cid="ovclip"):
    """clip a drawing (a person rising out of the oven) to what shows above the oven's mouth"""
    my = base - 292 * s
    return (f'<clipPath id="{cid}"><rect x="0" y="-400" width="{W}" height="{my + 400:.1f}"/><ellipse cx="{x:.1f}" cy="{my:.1f}" rx="{104 * s:.1f}" ry="{20 * s:.1f}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{body}</g>' + oven_front(x, base, s))


def oven_lid(x, base, s=1.0, lift=0.0, tilt=0.0, dx=0.0):
    """the round wooden lid on the oven's mouth; lift 0..1 raises it (up to 260 * s), tilt turns it"""
    cy = base - 300 * s - 260 * s * lift
    cx = x + dx
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({tilt:.1f}) scale({s:.3f})">'
            f'<ellipse cx="0" cy="10" rx="150" ry="34" fill="#4a2e18" stroke="{OUT}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="0" rx="150" ry="32" fill="#8a5a30" stroke="{OUT}" stroke-width="4"/>'
            + "".join(f'<path d="M {px} {-30 * math.sqrt(max(0.0, 1 - (px / 150) ** 2)):.1f} L {px} {30 * math.sqrt(max(0.0, 1 - (px / 150) ** 2)):.1f}" stroke="#5a3a1e" stroke-width="3"/>' for px in (-90, -40, 10, 60, 110)) +
            f'<path d="M -110 0 L 110 0" stroke="#3a2414" stroke-width="10" opacity="0.6"/>'
            f'<ellipse cx="0" cy="-6" rx="22" ry="10" fill="none" stroke="#2a2a2a" stroke-width="6"/></g>')


def shoe_cushion(x, y, s=1.0, shoe=True, glint_k=0.0):
    """the golden shoe on a red velvet cushion with gold tassels, held level: (x, y) the cushion's middle"""
    o = (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
         f'<path d="M -96 -6 C -100 -26, -84 -36, -62 -34 L 62 -34 C 84 -36, 100 -26, 96 -6 C 100 14, 84 22, 62 20 L -62 20 C -84 22, -100 14, -96 -6 Z" '
         f'fill="#a8142a" stroke="{OUT}" stroke-width="4"/>'
         f'<path d="M -80 -14 C -40 -26, 40 -26, 80 -14" stroke="#d84a5a" stroke-width="8" fill="none" opacity="0.6"/>'
         f'<path d="M -96 -6 C -60 4, 60 4, 96 -6" stroke="#e8c050" stroke-width="4" fill="none"/>')
    for px, py in ((-96, -12), (96, -12), (-84, 16), (84, 16)):
        o += f'<path d="M {px} {py} l {6 if px > 0 else -6} 22" stroke="#e8c050" stroke-width="7" stroke-linecap="round"/><circle cx="{px}" cy="{py}" r="6" fill="#e8c050" stroke="{OUT}" stroke-width="2"/>'
    o += '</g>'
    if shoe:
        o += gold_shoe(x - 6 * s, y - 26 * s, 0.85 * s, glint_k=glint_k)
    return o


def stool(x, y, s=1.0):
    """a low wooden stool; (x, y) the middle of its top"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
            f'<path d="M -70 10 L -84 120 M 70 10 L 84 120 M -40 14 L -46 116 M 40 14 L 46 116" stroke="#4a2e18" stroke-width="14" stroke-linecap="round"/>'
            f'<rect x="-92" y="-14" width="184" height="30" rx="8" fill="#8a5a30" stroke="{OUT}" stroke-width="4"/>'
            f'<path d="M -80 -4 L 80 -4" stroke="#b07a48" stroke-width="4" opacity="0.7"/></g>')


def bare_foot(x, y, s=1.0, ang=0.0, skin="#e8b48a", flip=False, big=1.0):
    """a bare foot seen from the side, toes to the right: (x, y) under the heel's back"""
    sx = (-s if flip else s) * big
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sx:.3f},{s * big:.3f})">'
            f'<path d="M -30 -150 L -24 -40 C -40 -30, -44 -6, -30 2 C 0 8, 60 6, 110 4 C 126 2, 130 -14, 118 -22 C 96 -34, 60 -40, 30 -52 L 26 -150 Z" '
            f'fill="{skin}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
            + "".join(f'<ellipse cx="{104 + k * 6}" cy="{-12 + k * 5}" rx="10" ry="7" fill="{skin}" stroke="{OUT}" stroke-width="2.5"/>' for k in range(3)) +
            f'<path d="M -20 -30 C -4 -24, 10 -26, 20 -34" stroke="#b87a5a" stroke-width="3" fill="none" opacity="0.7"/></g>')


def ripples_at(x, y, t, t0, s=1.0, n=3, col="#dfe8ff"):
    """rings spreading on water from (x, y) after t0"""
    u = t - t0
    if u < 0:
        return ""
    o = ""
    for k in range(n):
        v = u - k * 0.25
        if 0 < v < 1.6:
            o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{(20 + 120 * v) * s:.1f}" ry="{(6 + 30 * v) * s:.1f}" fill="none" stroke="{col}" stroke-width="{3 * s:.1f}" opacity="{0.8 * (1 - v / 1.6):.2f}"/>'
    return o


def splash_up(x, y, t, t0, s=1.0, col="#e8f0ff"):
    """a little splash of drops thrown up where something falls into water"""
    u = t - t0
    if not 0 <= u < 0.7:
        return ""
    o = ""
    r = random.Random(int(x * 7 + y))
    for k in range(9):
        a = math.radians(r.uniform(-150, -30)); v = r.uniform(150, 320) * s
        px = x + math.cos(a) * v * u; py = y + math.sin(a) * v * u + 600 * s * u * u
        o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r.uniform(3, 6) * s:.1f}" fill="{col}" opacity="{1 - u / 0.7:.2f}"/>'
    return o


def gown_float(x, y, s=1.0, t=0.0, k=1.0):
    """the dress like the night sky (with silver stars) and the two golden shoes, rising in a golden light out of the jar: (x, y) the dress's
    neck; k 0..1 how far it has unfolded"""
    if k <= 0:
        return ""
    sway = 6 * math.sin(t * 1.6)
    h = 300 * s * ease(k)
    o = (f'<g transform="translate({x:.1f},{y:.1f}) rotate({sway * 0.4:.1f})">'
         f'<path d="M -40 0 C -60 6, -100 20, -120 60 L -96 80 C -84 60, -70 50, -60 46 C -70 {h * 0.5:.1f}, -96 {h * 0.85:.1f}, -110 {h:.1f} '
         f'C -40 {h + 16:.1f}, 40 {h + 16:.1f}, 110 {h:.1f} C 96 {h * 0.85:.1f}, 70 {h * 0.5:.1f}, 60 46 C 70 50, 84 60, 96 80 L 120 60 C 100 20, 60 6, 40 0 '
         f'C 20 14, -20 14, -40 0 Z" fill="#1e2c6a" stroke="{OUT}" stroke-width="4"/>'
         f'<path d="M -40 0 C -20 14, 20 14, 40 0" stroke="#e0c060" stroke-width="6" fill="none"/>'
         f'<path d="M -110 {h - 4:.1f} C -40 {h + 12:.1f}, 40 {h + 12:.1f}, 110 {h - 4:.1f}" stroke="#e0c060" stroke-width="6" fill="none"/>')
    r = random.Random(77)
    for j in range(26):
        u = r.random(); v = r.uniform(-0.8, 0.8)
        px = v * (50 + 60 * u); py = 40 + u * (h - 50)
        a = r.uniform(5, 10)
        o += f'<path d="M {px:.1f} {py - a:.1f} L {px + a * 0.25:.1f} {py:.1f} L {px:.1f} {py + a:.1f} L {px - a * 0.25:.1f} {py:.1f} Z" fill="#e8eeff" opacity="0.9"/>'
    o += '</g>'
    o = f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f}) translate({-x:.1f},{-y:.1f})">{o}</g>'
    for sd in (-1, 1):                                       # the shoes float beside the hem
        o += gold_shoe(x + sd * 170 * s, y + (h + 20 * math.sin(t * 2 + sd)) * 0.75 - 40 * s, 0.9 * s, ang=-8 * sd, flip=sd < 0,
                       glint_k=max(0.0, math.sin(t * 3 + sd)))
    return o


def swirl(x, y0, y1, t, k, n=26, seed=0, col="#fff4c0", r0=150):
    """sparkles spiralling up round a person standing at x from y0 (feet) to y1 (head): k 0..1 the swirl's strength"""
    if k <= 0:
        return ""
    r = random.Random(seed); o = ""
    for j in range(n):
        ph = r.uniform(0, 2 * math.pi); sp = r.uniform(2.5, 4.0)
        u = (r.random() + t * 0.6) % 1.0
        a = ph + t * sp
        px = x + math.cos(a) * r0 * (1 - 0.3 * u); py = lerp(y0, y1, u) + math.sin(a) * 30
        size = r.uniform(10, 22) * k * (0.6 + 0.4 * math.sin(a))
        if math.sin(a) < -0.2:
            size *= 0.6
        o += glint(px, py, 1.0, size) if size > 2 else ""
    return o


def heaps(x, base, w, mixed, sorted_k, seed=0):
    """the mixed heap shrinking (mixed 0..1) as two neat heaps grow on the same cloth: rice at the left, lentils at the right"""
    o = grain_heap(x, base, w, 0.9 * w, rice=mixed, lentils=mixed, seed=seed)
    if sorted_k > 0:
        o += grain_heap(x - 0.56 * w, base + 4, 0.62 * w, 0.52 * w, rice=1.55 * sorted_k, lentils=0.0, seed=seed + 1, cloth=False)
        o += grain_heap(x + 0.56 * w, base + 6, 0.62 * w, 0.52 * w, rice=0.0, lentils=2.2 * sorted_k, seed=seed + 2, cloth=False)
    return o


def flying_grains(x0, y0, x1, y1, t, k, n=10, seed=0, col="#fbf8f0"):
    """single grains hopping from the mixed heap to a sorted one (as the chicks peck)"""
    if k <= 0:
        return ""
    r = random.Random(seed); o = ""
    for j in range(n):
        u = (r.random() + t * 1.3) % 1.0
        px = lerp(x0, x1, u) + r.uniform(-30, 30); py = lerp(y0, y1, u) - 90 * math.sin(math.pi * u)
        o += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="5" ry="3" fill="{col}" stroke="#6a5a40" stroke-width="1" opacity="{k:.2f}"/>'
    return o


class KGlow:
    """a soft glow whose strength follows kfn(t) 0..1 (posfn may return None to hide it); strengths are cached in 20 steps"""
    def __init__(self, posfn, r, col, a, kfn):
        from stage import glow_img
        self.base = glow_img(r, col, a); self.posfn, self.r, self.kfn = posfn, r, kfn; self.cache = {}

    def __call__(self, im, t):
        p = self.posfn(t); k = max(0.0, min(1.0, self.kfn(t)))
        if not p or k <= 0.03:
            return
        q = round(k * 20)
        if q not in self.cache:
            g = self.base.copy(); g.putalpha(self.base.getchannel("A").point(lambda v: int(v * q / 20))); self.cache[q] = g
        im.alpha_composite(self.cache[q], (int(p[0] - self.r), int(p[1] - self.r)))


def silver_leak(x, base, s, k):
    """moonlight leaking out under the edge of the oven's lid (draw it before the lid)"""
    if k <= 0:
        return ""
    y = base - 300 * s + 38 * s
    return (f'<path d="M {x - 146 * s:.1f} {y - 12 * s:.1f} C {x - 80 * s:.1f} {y + 14 * s:.1f}, {x + 80 * s:.1f} {y + 14 * s:.1f}, {x + 146 * s:.1f} {y - 12 * s:.1f}" '
            f'stroke="#c8dcff" stroke-width="{18 * s:.1f}" fill="none" opacity="{0.45 * k:.2f}"/>'
            f'<path d="M {x - 140 * s:.1f} {y - 10 * s:.1f} C {x - 76 * s:.1f} {y + 12 * s:.1f}, {x + 76 * s:.1f} {y + 12 * s:.1f}, {x + 140 * s:.1f} {y - 10 * s:.1f}" '
            f'stroke="#f4f8ff" stroke-width="{5 * s:.1f}" fill="none" opacity="{min(1.0, 0.95 * k):.2f}"/>')


def crow_of(lines, t, split=1.6):
    """the rooster's crow and beak from his line: head thrown back for the "Cock-a-doodle-doo!", the beak moving with the words"""
    o, w, talking = mouth(lines, t)
    tt = t - lines[0][1]
    if 0 <= tt < split:
        return 0.55 + 0.4 * ease(tt / 0.25) * (1 - ease((tt - split + 0.25) / 0.25)), 0.4 + 0.6 * o
    return (0.15 if 0 <= tt < split + 1.6 else 0.0), o


OVC = (600, 1250, 1.45)         # the oven in close-ups (screen x, base y, scale); the rooster stands on its lid at y = base - 300 * s


# ================================================================ S1 the hook (0-4.4): the rooster on the oven's lid: "The moon is in the oven!"
def s1():
    dur = AU.S["s2"]
    LA = L(0.0, "p5s1a")
    bg = zoomed("yard_day", lambda: mbg.yard("day"), 900, 1100, 1.6, 7)
    ox, ob, os_ = OVC
    cam = cam_push(1.06, 1.16, 600, 700, dur)

    def mid(t):
        crow, beak = crow_of(LA, t, 1.75)
        flap = max(0.0, 1 - abs(t - AU.H_FLAP - 0.2) / 0.3) * (0.7 + 0.3 * math.sin(t * 40)) + 0.25 * crow * (0.5 + 0.5 * math.sin(t * 9))
        o = oven(ox, ob, os_) + silver_leak(ox, ob, os_, 0.75 + 0.25 * math.sin(t * 3.1)) + oven_lid(ox, ob, os_)
        hop = 30 * max(0.0, math.sin(math.pi * min(1.0, max(0.0, (t - AU.H_FLAP) / 0.4))))
        return o + rooster(ox + 20, ob - 300 * os_ - hop, 1.8, t, crow=crow, flap=flap, flip=True, beak=beak, blink=blink_at(t, 601) * (crow < 0.2))
    return [Shot(dur, bg, mid, cam=cam, light=MORNING_CLOSE, grade="warm", bloom=0.6, fade_in=0.2, fade_out=0.4,
                 fx=[Glow(lambda t: cam_xy(cam, t, ox, ob - 262 * os_), 200, (215, 230, 255), 0.3)])]


# ================================================================ S2 the title (4.4-9.0): the golden shoe in the moonlit stream
def water_over(y0, t, col=(40, 80, 140), a=0.42, seed=0):
    """a band of clear shallow water from y0 down, its surface rippling (a pre-made overlay drawn after what lies on the stream bed)"""
    o = f'<path d="M 0 {y0:.0f} '
    for k in range(13):
        x = k * 90
        o += f'Q {x + 45} {y0 + 10 * math.sin(t * 2.2 + k * 1.3 + seed):.1f} {x + 90} {y0 + 4 * math.sin(t * 1.7 + k):.1f} '
    o += f'L {W} {H} L 0 {H} Z" fill="rgb{col}" opacity="{a}"/>'
    return o


def s2():
    dur = AU.S["s3"] - AU.S["s2"]
    bg = zoomed("ford_night", lambda: mbg.ford("night"), 720, 1580, 2.0, 5)
    cam = cam_push(1.0, 1.06, 540, 520, dur)

    def mid(t):
        r = random.Random(611)
        o = f'<ellipse cx="540" cy="560" rx="430" ry="150" fill="#1a2a48" opacity="0.6" filter="url(#b20)"/><defs>{bgs.FILTERS}</defs>'
        for k in range(34):                               # pebbles on the stream bed round the shoe
            a = r.uniform(0, 2 * math.pi); d = r.uniform(0.3, 1.0)
            x = 540 + math.cos(a) * 420 * d; y = 590 + math.sin(a) * 120 * d; rr = r.uniform(10, 24)
            o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.5:.0f}" ry="{rr * 0.8:.0f}" fill="{r.choice(["#3a4a66", "#46567a", "#34405a"])}" stroke="#141a26" stroke-width="1.5"/>'
        o += gold_shoe(540, 610, 2.5, ang=-6)
        o += water_over(430, t, col=(60, 100, 170), a=0.24)
        for k in range(6):                                # the moon's light dancing on the surface
            y = 450 + k * 26 + 6 * math.sin(t * 2 + k)
            o += f'<path d="M {700 + 30 * math.sin(t + k):.0f} {y:.0f} l {60 + 16 * k} 0" stroke="#f4f2e6" stroke-width="4" opacity="{0.55 - 0.07 * k:.2f}" stroke-linecap="round"/>'
        o += ripples_at(540, 568, (t % 1.8), 0.0, 1.6, n=2, col="#dfe8ff")
        g = max(0.0, math.sin((t - 0.8) * 2.4)) * (t > 0.8)
        return o + glint(620, 470, g, 64) + glint(420, 540, max(0.0, math.sin((t - 2.4) * 2.2)) * (t > 2.4), 40)
    return [Shot(dur, bg, mid, cam=cam, light=dict(rim=(-5, -3), rim_col=(0.85, 0.9, 1.0), rim_str=0.5, ambient=(0.85, 0.88, 1.0)),
                 grade="night", bloom=0.9, fade_in=0.4, fade_out=0.4,
                 fx=[Glow(lambda t: cam_xy(cam, t, 540, 520), 300, (255, 214, 120), 0.4),
                     Motes(26, 612, (255, 240, 170), (0, 300, W, 1300), (8, -10), (1.6, 3.4), 140)])]


# ================================================================ S3 the heap; her mother's voice; the hen and her chicks (9.0-26.2)
BGP = ("yard_morning", 540, 1300, 1.5, 3)       # the paving close (as at the end of part 4)
GX, GYN, GS = 330, 600, 0.78                    # the girl sitting by the heap (part 4's last shot)
HX, HB, HW = 700, 1000, 330                     # the heap on its cloth


def bgp():
    n, cx, cy, k, b = BGP
    return zoomed(n, lambda: mbg.yard("morning"), cx, cy, k, b)


def s3():
    # A: the girl by the heap in tears; a warm light from the tree at the left; her mother's voice: "Don't cry, my moon." — "Mother…?"
    durA = AU.HENS - AU.S["s3"]
    LA = L(AU.S["s3"], "p5s3b")
    LV = L(AU.S["s3"], "p5s3a")
    gl = AU.GLOW_T - AU.S["s3"]

    def midA(t):
        look = ease((t - LA[0][1] + 0.6) / 0.6)
        q = talk_pose(LA, t, 621, dict(turn=lerp(0.35, -0.35, look), gx=lerp(0.6, -0.9, look), gy=lerp(0.7, -0.3, look), sad=0.85 - 0.3 * look,
                                        brow=0.8, furrow=-0.4, moon=1.0, veil=1.0 - ease((t - LA[0][1] + 0.9) / 0.6), legs="sit", nod=10 * (1 - look), armL=(12, 75),
                                        armR=("ik", 150, 400) if look < 0.5 else (12, 75), openR=look < 0.5, wind=0.15))
        o = grain_heap(HX, HB, HW, 290, rice=1.0, lentils=1.0, seed=508) + at_neck(GM, P(**q), t, GX, GYN, GS)
        (ex1, ey1), (ex2, ey2) = eye_xy(GM, GX, GYN, GS, q)
        return o + tear(ex1 + 4, ey1 + 24, 0.7 + 0.3 * math.sin(t)) + tear(ex2 - 2, ey2 + 24, ease(t / 1.4))
    A = Shot(durA, bgp(), midA, cam=cam_push(1.0, 1.06, 540, 760, durA), light=MORNING_CLOSE, grade="warm", bloom=0.6, fade_in=0.3,
             fx=[KGlow(lambda t: (-40, 420), 520, (255, 210, 120), 0.45, lambda t: ease((t - gl) / 1.2) * (0.8 + 0.2 * lip(LV, t)[0])),
                 Motes(24, 622, (255, 236, 170), (0, 200, 500, 1000), (10, -8), (1.6, 3.0), 120)])

    # B: the hen and her chicks hurry in; they peck, and the mixed heap becomes two neat heaps (narration)
    durB = AU.THANKS - AU.HENS
    p0, p1 = AU.PECK0 - AU.HENS, AU.PECK1 - AU.HENS
    hx, hb, hw = 540, 960, 300
    chicks = [(250, 990, -1, 0.0), (400, 1004, 1, 0.9), (700, 1004, -1, 0.4), (840, 992, 1, 1.4), (980, 1000, -1, 2.1)]

    def midB(t):
        sk = ease((t - p0) / (p1 - p0))
        o = heaps(hx, hb, hw, 1.0 - 0.85 * sk, sk, seed=631)
        o += flying_grains(hx - 40, hb - 120, hx - 170, hb - 60, t, 0.9 * (p0 < t < p1), seed=632)
        o += flying_grains(hx + 40, hb - 120, hx + 170, hb - 60, t + 0.4, 0.9 * (p0 < t < p1), seed=633, col="#d8742a")
        u = ease(t / 1.2)
        hx_ = lerp(1220, 860, u)
        pk = max(0.0, math.sin(t * 7.0)) ** 2 if p0 < t < p1 + 0.2 else 0.0
        o += hen(hx_, hb + 12, 1.9, t, peck=pk, flip=True, walk=1.0 if t < 1.2 else 0.0, cluck=0.6 * max(0.0, math.sin(t * 9)) * (t < 1.4), blink=blink_at(t, 634))
        for k, (cx_, cy_, d, ph) in enumerate(chicks):
            arr = ease((t - 0.1 * k) / 1.0)
            x = lerp(1250 + 60 * k, cx_, arr)
            pk = max(0.0, math.sin(t * 9 + ph * 2)) ** 3 if p0 < t < p1 + 0.3 else 0.0
            hop = max(0.0, math.sin(t * 14 + k)) * (arr < 1) * 0.6
            o += chick(x, cy_, 1.9, t, peck=pk, flip=(d < 0) if arr >= 1 else True, hop=hop)
        if t > AU.SPARK_T - AU.HENS:
            g = 1 - ease((t - (AU.SPARK_T - AU.HENS)) / 0.7)
            o += glint(hx - 165, hb - 190, g, 46) + glint(hx + 165, hb - 180, g * 0.8, 38)
        return o
    B = Shot(durB, zoomed("yard_morning", lambda: mbg.yard("morning"), 560, 1330, 1.6, 4), midB, cam=cam_push(1.0, 1.05, 540, 820, durB),
             light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # C: the girl smiles through her tears; the hen by her: "Thank you, little ones!" — her mother: "Now, go to the jar under the tree." (she
    # turns to the tree)
    durC = AU.S["s4"] - AU.THANKS
    LC = L(AU.THANKS, "p5s3d")
    turn_t = AU.JARCALL - AU.THANKS + 0.3

    def midC(t):
        look = ease((t - turn_t) / 0.6)
        q = talk_pose(LC, t, 641, dict(turn=lerp(0.35, -0.3, look), gx=lerp(0.8, -0.9, look), gy=lerp(0.6, -0.2, look), smile=0.9, sad=0.3 * (1 - ease(t / 1.0)),
                                        brow=0.5 + 0.4 * look, moon=1.0, veil=0.0, legs="sit", armL=(12, 75), armR=(12, 75) if t > 1.4 else ("ik", 180, 330),
                                        openR=t < 1.4, wind=0.15))
        x, yn, s = 420, 700, 1.02
        o = at_neck(GM, P(**q), t, x, yn, s)
        (ex1, ey1), (ex2, ey2) = eye_xy(GM, x, yn, s, q)
        o += tear(ex1 + 4, ey1 + 28, 0.4 * (1 - ease(t / 2))) + tear(ex2 - 2, ey2 + 28, 0.3 * (1 - ease(t / 2)))
        o += hen(820, 1000, 2.3, t, peck=0.0, flip=True, cluck=max(0.0, math.sin((t - 1.4) * 10)) * (1.4 < t < 2.0), blink=blink_at(t, 642))
        o += chick(660, 1000, 2.2, t, peck=max(0.0, math.sin(t * 6)) ** 3, flip=False) + chick(960, 1004, 2.2, t, hop=max(0.0, math.sin(t * 5)), flip=True)
        return o
    C = Shot(durC, zoomed("yard_morning", lambda: mbg.yard("morning"), 420, 1100, 1.8, 8), midC, cam=cam_push(1.0, 1.05, 520, 760, durC),
             light=MORNING_CLOSE, grade="warm", bloom=0.6, fade_out=0.4,
             fx=[KGlow(lambda t: (-60, 500), 520, (255, 210, 120), 0.4, lambda t: 0.4 + 0.6 * ease((t - turn_t + 0.6) / 0.8))])
    return [A, B, C]


# ================================================================ S4 the jar under the tree; the dress like the night sky; the change (26.2-41.0)
JX, JB = 660, 1004               # the buried jar (part 4: under the pomegranate tree)


def s4():
    # A: under the pomegranate tree: she digs; the jar comes up out of the earth; the cloth comes off; golden light
    durA = AU.GOWN - AU.DIG
    bgA = zoomed("yard_day", lambda: mbg.yard("day"), 330, 1200, 1.5, 3)
    up0, untie, burst = AU.JAR_UP - AU.DIG, AU.UNTIE - AU.DIG, AU.BURST - AU.DIG

    def midA(t):
        x, yn, s = 400, 600, 0.75
        dig = ease((t - 0.3) / (up0 - 0.3))
        rise = ease((t - up0) / 0.8)
        pat = math.sin(t * 8) * (0.3 < t < up0)
        hands = (JX - 80 + 40 * pat, JB - 50 - 30 * abs(pat)) if t < up0 else (JX - 40 + 10 * rise, JB - 70 - 80 * rise)
        lean = 12 if t < up0 + 0.8 else 8
        joy = ease((t - burst) / 0.5)
        q = P(turn=0.35, gx=0.7, gy=0.9 - 0.6 * joy, sad=0.2 * (1 - joy), smile=0.5 + 0.4 * joy, brow=0.6 + 0.4 * joy, nod=lean, moon=1.0, veil=0.0,
              legs="sit", armL=neck_ik(GM, x, yn, s, hands[0] + 50, hands[1]), armR=neck_ik(GM, x, yn, s, hands[0] - 20, hands[1] + 10, down=True),
              wind=0.15, blink=blink_at(t, 651), mouth_o=0.3 * joy)
        jy = JB + 150 * (1 - rise)
        jar = (f'<clipPath id="jar5"><rect x="0" y="0" width="{W}" height="{JB + 8}"/></clipPath><g clip-path="url(#jar5)">' + small_jar(JX, jy, 1.0) + '</g>')
        if t > untie:                                    # the cloth off: the jar's open mouth
            k = ease((t - untie) / 0.3)
            jar = (f'<clipPath id="jar5b"><rect x="0" y="0" width="{W}" height="{JB + 8}"/></clipPath><g clip-path="url(#jar5b)">' +
                   mbg._pot(JX, jy, 120, "#b8643a", "#6a3a1e", 0) + '</g>' +
                   f'<ellipse cx="{JX}" cy="{jy - 120:.1f}" rx="30" ry="9" fill="#2a1408"/>' +
                   f'<ellipse cx="{JX}" cy="{jy - 122:.1f}" rx="{30 * joy:.1f}" ry="{9 * joy:.1f}" fill="#fff0b0" opacity="{0.9 * joy:.2f}"/>' +
                   f'<path d="M {JX + 40 + 80 * k:.1f} {jy - 100 + 60 * k:.1f} c 20 -10, 40 -6, 50 8" stroke="#e8dcc0" stroke-width="10" stroke-linecap="round" fill="none"/>')
        return (earth_mound(JX, JB + 8, 190, (1 - dig) if t < up0 else 0.0) + jar + at_neck(GM, q, t, x, yn, s) +
                petals(t, 120, 300, n=8, seed=652))
    camA = cam_push(1.0, 1.06, 520, 760, durA)
    A = Shot(durA, bgA, midA, cam=camA, light=MORNING_CLOSE, grade="warm", bloom=0.6, fade_in=0.4,
             fx=[rays(lambda t: (*cam_xy(camA, t, JX, JB - 125), ease((t - burst) / 0.5)) if t > burst else None, n=11, length=560, col=(255, 226, 140), a=0.22, spin=0.2, seed=653),
                 Glow(lambda t: cam_xy(camA, t, JX, JB - 130) if t > burst else None, 300, (255, 214, 120), 0.5)])

    # B: the dress and the golden shoes rise out of the jar in the light: "A dress… and golden shoes!"; her mother: "Go to the festival, my
    # moon. But come home before them."
    durB = AU.CHANGE - AU.GOWN
    LB = L(AU.GOWN, "p5s4a")
    LV = L(AU.GOWN, "p5s4b")
    bgB = zoomed("yard_day", lambda: mbg.yard("day"), 380, 1000, 1.9, 8)

    def midB(t):
        k = ease(t / 1.4)
        jx, jb = 690, 1030
        o = mbg._pot(jx, jb, 190, "#b8643a", "#6a3a1e", 0) + f'<ellipse cx="{jx}" cy="{jb - 190}" rx="48" ry="14" fill="#fff0b0" opacity="0.9"/>'
        o += gown_float(jx + 30, lerp(jb - 260, 330, k), 1.35, t, k)
        q = talk_pose(LB, t, 661, dict(turn=0.45, gx=0.8, gy=-0.8, smile=0.8, brow=0.9, furrow=-0.5, moon=1.0, veil=0.0, legs="sit",
                                        armL=("ik", 190, 70, "auto"), armR=("ik", -60, 90, "auto"), openL=True, openR=True, wind=0.2))
        if t < LB[0][1]:
            q["mouth_o"] = max(q["mouth_o"], 0.4 * ease(t / 0.6))
        return at_neck(GM, P(**q), t, 230, 740, 1.0) + o
    camB = cam_push(1.0, 1.05, 560, 760, durB)
    B = Shot(durB, bgB, midB, cam=camB, light=dict(rim=(6, -3), rim_col=(1.0, 0.86, 0.5), rim_str=0.9, ramp=(0, W, 0.9, 1.08)), grade="warm", bloom=0.9,
             fx=[rays(lambda t: (*cam_xy(camB, t, 690, 840), 0.8 + 0.2 * lip(LV, t)[0]), n=12, length=700, col=(255, 226, 140), a=0.16, spin=0.12, seed=662),
                 Glow(lambda t: cam_xy(camB, t, 690, 820), 360, (255, 214, 120), 0.5),
                 Motes(40, 663, (255, 236, 170), (300, 200, 1080, 1100), (0, -24), (1.6, 3.4), 150)])

    # C: sparkles spiral round her, a flash: she stands under the tree in the dress like the night sky, the golden shoes, the moon shining
    durC = AU.S["s5"] - AU.CHANGE
    fl = AU.CHANGE_FLASH - AU.CHANGE
    gx_, gf = 330, 1336
    gs = mbg.yard_scale(gf)
    camC = cam_push(1.32, 1.4, 330, 1750, durC)

    def midC(t):
        after = t >= fl
        S_ = GG if after else GM
        look = ease((t - fl - 0.4) / 0.6)
        q = P(turn=0.2 - 0.1 * look, gx=0.3, gy=0.9 * (1 - look) - 0.1, smile=0.4 + 0.5 * look, brow=0.7, moon=1.0, veil=0.0,
              armL=("ik", 230, 330) if after else "chest", armR=("ik", -150, 360) if after else "chest", openL=after, openR=after, wind=0.35,
              blink=blink_at(t, 671))
        yn = feet_neck(S_, gf, gs)
        o = at_neck(S_, q, t, gx_, yn, gs)
        top = yn - 380 * gs
        return o + swirl(gx_, gf, top, t, ease(t / 0.4) * (1 - ease((t - fl - 0.2) / 0.6)), seed=672, r0=150 * gs / 0.4)

    def moonC(t):
        S_ = GG if t >= fl else GM
        yn = feet_neck(S_, gf, gs)
        return (*cam_xy(camC, t, *head_xy(S_, gx_, yn, gs, 0, -240, dict(turn=0.2))), 1.0 if t >= fl else 0.0)
    C = Shot(durC, yard("dusk"), midC, cam=camC, bg_par=1.0, light=DUSK_L, grade="warm", bloom=0.8, fade_out=0.4,
             fx=[flash(fl, 0.7, (255, 244, 214), 0.8), Glow(lambda t: moonC(t)[:2] if t >= fl else None, 120, (225, 238, 255), 0.5),
                 rays(lambda t: moonC(t) if t >= fl else None, n=9, length=240, col=(225, 236, 255), a=0.08, spin=0.1, seed=673)])
    return [A, B, C]


# ================================================================ S5 the king's festival (41.0-59.2)
def garden(pal="night", blur=0):
    return mp(f"garden_{pal}", lambda: mbg.palace_garden(pal), blur)


def moon_glow(S, x, yn, s, cam, q=None, r=110, a=0.45):
    """a Glow on the moon of a person's forehead (screen position through the camera)"""
    return Glow(lambda t: cam_xy(cam, t, *head_xy(S, x(t) if callable(x) else x, yn(t) if callable(yn) else yn, s(t) if callable(s) else s, 0, -240, q)), r,
                (225, 238, 255), a)


def s5():
    # A: the garden at night: she walks in along the pool; the women turn to look (narration)
    durA = AU.WHO - AU.FEST
    camA = cam_push(1.16, 1.22, 440, LIFT, durA)

    def gpos(t):
        u = ease(t / durA)
        y = lerp(1030, 1280, u); x = lerp(410, 340, u)
        return x, y, mbg.garden_scale(y)
    crowd = [(FEST_B, 250, 990, 0.4, 701), (FEST_C, 150, 1060, 0.7, 703), (FEST_A, 90, 1250, 1.6, 702), (FEST_D, 760, 1010, 0.9, 704),
             (MBF, 800, 1130, 1.2, 705), (SF, 900, 1150, 1.5, 706), (FEST_B, 1000, 1290, 2.0, 707)]

    def midA(t):
        gx_, gf, gs = gpos(t)
        o = ""
        for S_, x, f, delay, seed in sorted(crowd, key=lambda c: c[2]):
            if f > gf + 40:
                continue
            o += crowd_one(S_, x, f, t, delay, seed, gx_)
        q = P(turn=0.05, gx=0.1, gy=0.1, smile=0.5, brow=0.4, moon=1.0, veil=0.0, legs="walk", phase=t * 4.2, armL="relaxed", armR="relaxed",
              wind=0.25, blink=blink_at(t, 707))
        o += at_feet(GG, q, t, gx_, gf, gs)
        for S_, x, f, delay, seed in sorted(crowd, key=lambda c: c[2]):
            if f > gf + 40:
                o += crowd_one(S_, x, f, t, delay, seed, gx_)
        return o

    def crowd_one(S_, x, f, t, delay, seed, gx_):
        look = ease((t - delay) / 0.6)
        d = -1 if gx_ < x else 1
        q = P(turn=lerp(0.2 * d * -1, 0.45 * d, look), gx=lerp(0.0, 0.9 * d, look), gy=0.1, brow=0.6 * look, mouth_o=0.25 * look, smile=0.2,
              veil=1.0 if S_ is SF else 0.0, tail=1.0, tail_wag=0.3 * math.sin(t * 4), armL="chest" if seed % 2 else "relaxed",
              armR="relaxed" if seed % 2 else "chest", wind=0.2, blink=blink_at(t, seed))
        return at_feet(S_, q, t, x, f, mbg.garden_scale(f))

    def moonA(t):
        gx_, gf, gs = gpos(t)
        yn = feet_neck(GG, gf, gs)
        return cam_xy(camA, t, *head_xy(GG, gx_, yn, gs, 0, -240, dict(turn=0.05)))
    A = Shot(durA, garden("night"), midA, cam=camA, bg_par=1.0, light=GARDEN_L, grade="night", bloom=0.8, fade_in=0.4,
             fx=[Glow(moonA, 130, (225, 238, 255), 0.55), rays(lambda t: (*moonA(t), 0.8), n=9, length=260, col=(225, 236, 255), a=0.07, spin=0.1, seed=708),
                 Motes(30, 709, (255, 220, 150), (0, 300, W, 1200), (6, -8), (1.4, 3.0), 120)])

    # B: Molla Baji and her daughter close, lamplight: "Who is that girl?" — "She looks like… no. It can't be her!" (her tail twitches)
    durB = AU.SEE - AU.WHO
    LB = L(AU.WHO, "p5s5b")
    LB2 = L(AU.WHO, "p5s5c")
    bgB = zoomed("garden_night", lambda: mbg.palace_garden("night"), 860, 1000, 1.9, 8)
    w1 = AU.WAG1 - AU.WHO

    def midB(t):
        mq = tp(LB, t, 711, turn=-0.3, gx=-0.85, gy=0.1, furrow=0.9, brow=-0.2, smile=-0.1, armL="chest", armR=("ik", -60, 170), wind=0.15)
        shake_ = math.sin((t - w1) * 14) * max(0.0, 1 - abs(t - w1 - 0.3) / 0.6)
        sq = talk_pose(LB2, t, 712, dict(turn=-0.3 + 0.25 * shake_, gx=-0.7, gy=0.0, brow=0.8, furrow=-0.2, mouth_o=0.0, veil=1.0, tail=1.0,
                                          tail_wag=0.4 * math.sin(t * 5) + 1.2 * shake_, armL="chest", armR="chest", wind=0.15))
        return at_neck(SF, P(**sq), t, 360, 1030, 1.05) + at_neck(MBF, mq, t, 720, 1000, 1.08)
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 540, 840, durB), light=GARDEN_CLOSE, grade="fire", bloom=0.7,
             fx=[Glow(lambda t: (1000, 700), 380, (255, 190, 110), 0.3)])

    # C: the girl close: she sees them coming; worry; her whisper: "I must go home… before them!"; she turns and hurries away
    durC = AU.S["s6"] - AU.SEE
    LC = L(AU.SEE, "p5s5d")
    bgC = zoomed("garden_night", lambda: mbg.palace_garden("night"), 300, 960, 1.9, 8)
    sl = AU.SLIP - AU.SEE

    def cpos(t):
        return lerp(560, -320, ease((t - sl - 0.3) / 2.0)), 1060, 1.25

    def midC(t):
        x, yn, s = cpos(t)
        see = ease((t - 0.5) / 0.5)
        go = ease((t - sl) / 0.4)
        q = talk_pose(LC, t, 721, dict(turn=lerp(lerp(0.1, 0.45, see), -0.6, go), gx=lerp(lerp(0.0, 0.95, see), -0.9, go), gy=-0.1,
                                        smile=0.7 * (1 - see), sad=0.4 * see, brow=0.3 + 0.6 * see, furrow=-0.3 * see, moon=1.0, veil=0.0,
                                        armL="chest" if see > 0.5 else "relaxed", armR="relaxed", legs="walk" if go > 0.3 else "stand", phase=t * 7,
                                        wind=0.3 + 0.4 * go))
        return at_neck(GG, P(**q), t, x, yn, s)
    camC = cam_push(1.0, 1.04, 540, 840, durC)
    C = Shot(durC, bgC, midC, cam=camC, light=GARDEN_CLOSE, grade="night", bloom=0.8, fade_out=0.3,
             fx=[Glow(lambda t: cam_xy(camC, t, *head_xy(GG, *cpos(t), 0, -240)), 150, (225, 238, 255), 0.5),
                 Motes(24, 722, (255, 220, 150), (0, 300, W, 1100), (6, -8), (1.4, 3.0), 120)])
    return [A, B, C]


# ================================================================ S6 the ford at night: the lost shoe; home before them (59.2-72.8)
def s6():
    # A: she runs to the stream and hops the three stones; her left shoe slips off into the water: "My shoe!" … "No time!"; she runs on
    durA = AU.HOME - AU.FORD
    camA = cam_push(1.18, 1.22, 540, 1000, durA)
    hops = [h - AU.FORD for h in AU.HOPS]
    bank = AU.BANK_T - AU.FORD
    lose, plop = AU.LOSE_T - AU.FORD, AU.PLOP_T - AU.FORD
    LA = L(AU.FORD, "p5s6a", "p5s6b")
    nt = AU.NOTIME - AU.FORD
    pts = [(-120, mbg.FORD_BANK_Y)] + list(mbg.FORD_STONES) + [(820, mbg.FORD_BANK_Y)]
    tms = [0.0] + hops + [bank]

    def gpos(t):
        if t >= bank:
            run = ease((t - nt - 1.0) / 1.2)
            return lerp(820, 1260, run), mbg.FORD_BANK_Y, run > 0
        for k in range(len(tms) - 1):
            if tms[k] <= t < tms[k + 1]:
                u = (t - tms[k]) / (tms[k + 1] - tms[k])
                (x0, y0), (x1, y1) = pts[k], pts[k + 1]
                lift = 0 if k == 0 else 34 * math.sin(math.pi * u)
                return lerp(x0, x1, u), lerp(y0, y1, u) - lift, True
        return pts[0][0], pts[0][1], True

    def midA(t):
        x, f, moving = gpos(t)
        s = mbg.ford_scale(mbg.FORD_BANK_Y)
        back = ease((t - bank - 0.1) / 0.3) * (1 - ease((t - nt + 0.4) / 0.3))
        town = ease((t - nt + 0.9) / 0.4) * (1 - ease((t - nt - 0.9) / 0.3))
        q = talk_pose(LA, t, 731, dict(turn=lerp(0.45, -0.55, back) if t > bank else 0.45, gx=lerp(0.8, -0.9, max(back, town)), gy=lerp(0.0, 0.7, back) - 0.6 * town,
                                        sad=0.3 + 0.5 * back, brow=0.5 + 0.5 * back, furrow=-0.3 * back, moon=1.0, veil=0.0, smile=0.0,
                                        legs="walk" if moving else "stand", phase=t * 13, wind=0.6,
                                        armL="relaxed" if not back else ("ik", -200, 300), openL=back > 0.5, armR="relaxed"))
        o = ""
        # the shoe: off her foot, a tumble into the water, then a glint on the stream bed, drifting a little
        sx0, sy0 = mbg.FORD_STONES[1][0] + 16, mbg.FORD_STONES[1][1] - 4
        if lose <= t < plop:
            u = (t - lose) / (plop - lose)
            o += gold_shoe(lerp(sx0, sx0 + 34, u), lerp(sy0, 1012, u * u) - 30 * math.sin(math.pi * u), 0.4, ang=200 * u)
        under = ""
        if t >= plop:
            dr = ease((t - plop) / 4.0)
            under = gold_shoe(lerp(sx0 + 34, sx0 + 10, dr), lerp(1014, 1030, dr), 0.4, ang=150, glint_k=0.6 * max(0.0, math.sin(t * 3)), dim=0.25)
        o += under + splash_up(sx0 + 34, 1010, t, plop, 0.6) + ripples_at(sx0 + 34, 1012, t, plop, 0.5, n=3)
        o += at_feet(GG, P(**q), t, x, f, s)
        return o
    A = Shot(durA, mp("ford_night", lambda: mbg.ford("night")), midA, cam=camA, bg_par=1.0, light=FORD_N, grade="night", bloom=0.8, fade_in=0.3,
             fx=[Glow(lambda t: cam_xy(camA, t, *head_xy(GG, gpos(t)[0], feet_neck(GG, gpos(t)[1], mbg.ford_scale(mbg.FORD_BANK_Y)),
                                                         mbg.ford_scale(mbg.FORD_BANK_Y), 0, -240)), 90, (225, 238, 255), 0.5),
                 Motes(30, 732, (220, 255, 160), (0, 700, W, 1300), (10, -6), (1.4, 3.0), 160)])

    # B1: home at night: she sits by two neat heaps in the lamplight, her old dress, the scarf down; the house door bangs open: the two of them
    durB1 = AU.GAPE - 0.2 - AU.HOME
    bang = AU.BANG_T - AU.HOME
    dx0, dy0, dx1, dy1 = mbg.HOUSE_DOOR
    camB = cam_push(1.14, 1.17, 600, LIFT, durB1)

    def midB1(t):
        k = ease((t - bang) / 0.15)
        o = ""
        if k > 0:
            o += f'<path d="{mbg._pointed_arch(dx0, dx1, dy0 - 50, dy1)}" fill="#ffc870" opacity="{0.95 * k:.2f}"/>'
            for S_, x, sd in ((MBF, (dx0 + dx1) / 2 + 22, 0.0), (SF, (dx0 + dx1) / 2 - 30, 0.3)):
                q = P(turn=-0.2, gx=-0.6, gy=0.4, mouth_o=0.4 * k, brow=0.8, veil=1.0, tail=1.0, armL="relaxed", armR="relaxed", wind=0.1)
                o += f'<g opacity="{k:.2f}">' + at_feet(S_, q, t, x, dy1, 0.27) + '</g>'
        gs = mbg.yard_scale(1336)
        q = P(turn=0.3, gx=0.5 - 0.6 * k, gy=0.6 - 0.8 * k, sad=0.1, brow=0.3 + 0.4 * k, moon=1.0, veil=1.0, legs="sit", armL=(12, 75), armR=(12, 75),
              wind=0.1, blink=blink_at(t, 741))
        o += oven_yard(t)
        o += heaps(560, 1342, 170, 0.0, 1.0, seed=742) + at_neck(GM, q, t, 380, seat_neck(GM, 1340, gs), gs)
        fl = 1 + 0.08 * math.sin(t * 13)
        o += (f'<path d="M 446 1336 C 446 1312, 494 1312, 498 1330 L 512 1322 L 500 1338 C 490 1346, 452 1346, 446 1336 Z" fill="#b86a3a" stroke="{OUT}" stroke-width="2.5"/>'
              f'<path d="M 506 1322 Q {508 + 2 * math.sin(t * 9):.1f} {1322 - 22 * fl:.1f} 514 1322 Z" fill="#ffd060"/>')
        return o
    B1 = Shot(durB1, yard("night"), midB1, cam=camB, bg_par=1.0, light=dict(lamp_light(510, 1310, r=700), ambient=(0.66, 0.7, 0.94)), grade="night",
              bloom=0.7, fade_in=0.3,
              fx=[Glow(lambda t: cam_xy(camB, t, 510, 1300), 220, (255, 190, 110), 0.45),
                  Glow(lambda t: cam_xy(camB, t, (dx0 + dx1) / 2, 1020) if t > bang else None, 300, (255, 190, 110), 0.4)])

    # B2: Molla Baji close in the lit doorway, her daughter behind her: "You… sorted it ALL?!"
    durB2 = AU.GAPE + 2.0 - (AU.GAPE - 0.2)
    LB2 = L(AU.GAPE - 0.2, "p5s6c")
    bgB2 = zoomed("yard_night", lambda: mbg.yard("night"), 695, 1000, 1.8, 9)

    def midB2(t):
        jaw = ease((t - 1.3) / 0.3)
        mq = talk_pose(LB2, t, 751, dict(turn=-0.25, gx=-0.6, gy=0.6, brow=1.0, furrow=-0.6, smile=-0.3, armL="chest", armR=("ik", -80, 150),
                                          openR=True, wind=0.1))
        if t > LB2[0][1] + 1.1:
            mq["mouth_o"] = max(mq["mouth_o"], 0.6 * jaw)
        sq = P(turn=-0.2, gx=-0.5, gy=0.6, brow=1.0, furrow=-0.6, mouth_o=0.35 + 0.35 * jaw, veil=1.0, tail=1.0, tail_wag=-0.6 * jaw,
               armL="chest", armR="chest", wind=0.1, blink=blink_at(t, 752))
        return at_neck(SF, sq, t, 780, 1000, 0.95) + at_neck(MBF, P(**mq), t, 520, 1030, 1.1)
    B2 = Shot(durB2, bgB2, midB2, cam=cam_push(1.0, 1.05, 540, 840, durB2), light=dict(rim=(0, -5), rim_col=(1.0, 0.72, 0.4), rim_str=0.9, ambient=(0.84, 0.78, 0.86)),
              grade="fire", bloom=0.6, fx=[doorway_glow(600, 620, 600, 0.45)])

    # B3: the girl close by her heaps, the scarf over the moon: she lowers her eyes, then a little glance up; the hen asleep beside her
    durB3 = AU.S["s7"] - (AU.GAPE + 2.0)
    bgB3 = zoomed("yard_night", lambda: mbg.yard("night"), 420, 1100, 1.8, 8)

    def midB3(t):
        glance = ease((t - 1.0) / 0.3) * (1 - ease((t - 1.8) / 0.3))
        q = P(turn=0.3, gx=0.5 + 0.4 * glance, gy=0.8 - 1.0 * glance, sad=0.1, brow=0.3 + 0.3 * glance, moon=1.0, veil=1.0, legs="sit",
              armL=(12, 75), armR=(12, 75), wind=0.1, blink=blink_at(t, 761), nod=6 - 4 * glance)
        return at_neck(GM, q, t, 430, 700, 1.02) + hen(800, 1000, 2.2, t, flip=True, blink=1.0 if t < 1.4 else blink_at(t, 762), cluck=0.3 * max(0.0, math.sin((t - 1.4) * 9)) * (1.4 < t < 1.9))
    B3 = Shot(durB3, bgB3, midB3, cam=cam_push(1.0, 1.04, 520, 760, durB3), light=dict(lamp_light(640, 1100, r=800), ambient=(0.7, 0.72, 0.94)),
              grade="night", bloom=0.6, fade_out=0.4, fx=[Glow(lambda t: (660, 1080), 260, (255, 190, 110), 0.4)])
    return [A, B1, B2, B3]


# ================================================================ S7 the next morning: the king's son at the ford; the queen's search (72.8-89.6)
WHITE_HORSE = dict(col="#ece6da", mane="#c8c0b0", far_col="#bdb5a6", blanket="#1e6a4a")


def prince_horse(q, t, x, y, s, head_down=0.0, walk=False, phase=0.0, bob=0.0, rear=0.0):
    """the king's son on his white horse (facing right); rear tips the horse back on its hind legs a little (shying)"""
    H = WHITE_HORSE
    o = rider(PRINCE, q, t, lambda c: horse(c, col=H["col"], mane=H["mane"], far_col=H["far_col"], walk=walk, phase=phase, t=t, head_bob=bob,
                                            blanket=H["blanket"], head_down=head_down), x, y, s)
    if rear:
        px = x - 130 * s
        o = f'<g transform="rotate({-rear:.2f},{px:.1f},{y:.1f})">{o}</g>'
    return o


def s7():
    # A: morning at the ford: the king's son rides to the water; his horse lowers its head … and shies, snorting (narration)
    durA = AU.FIND - AU.MORNING_T
    dip, shy = AU.DIP_T - AU.MORNING_T, AU.SHY_T - AU.MORNING_T
    sxw, syw = 560, 1092
    camA = cam_push(1.0, 1.04, 460, 1060, durA)

    def midA(t):
        arrive = ease(t / (dip - 0.2))
        x = lerp(-200, 250, arrive) - 50 * ease((t - shy - 0.1) / 0.6)
        hd = ease((t - dip) / 0.6) * (1 - ease((t - shy) / 0.25))
        rear = 7 * math.sin(math.pi * min(1.0, max(0.0, (t - shy) / 0.9)))
        look = ease((t - shy - 0.5) / 0.5)
        q = P(turn=0.35, gx=0.6, gy=0.2 + 0.7 * look, brow=0.3 + 0.5 * look, furrow=-0.3 * look, smile=0.2, armL=("ik", 160, 300), armR=("ik", 140, 320),
              wind=0.3, blink=blink_at(t, 771))
        o = gold_shoe(sxw, syw, 0.42, ang=160, glint_k=max(0.0, math.sin((t - dip - 0.6) * 3.0)) * (t > dip + 0.6), dim=0.25)
        o += water_strip(sxw, syw, t)
        o += prince_horse(q, t, x, 1070, 1.12, head_down=hd, walk=arrive < 1 or (shy < t < shy + 0.9), phase=t * 4.2,
                          bob=6 * math.sin(t * 1.3) - 10 * math.sin(math.pi * min(1.0, max(0.0, (t - shy) / 0.5))), rear=rear)
        l0 = mbg.ford_edges(1040)[0]                       # the water round the horse's legs
        o += (f'<path d="M {l0 - 10:.0f} 1036 C {x - 120:.0f} 1046, {x + 260:.0f} 1046, {x + 330:.0f} 1040 L {x + 330:.0f} 1100 L {l0 - 40:.0f} 1100 Z" '
              f'fill="#6abcd2" opacity="0.55"/>'
              f'<path d="M {x - 170:.0f} {1050 + 3 * math.sin(t * 4):.0f} q 30 -8 60 0 M {x + 140:.0f} {1052 + 3 * math.sin(t * 4 + 1):.0f} q 30 -8 60 0" stroke="#f0fafa" stroke-width="4" fill="none" opacity="0.8"/>')
        return o
    A = Shot(durA, mp("ford_morning", lambda: mbg.ford("morning")), midA, cam=camA, bg_par=1.0, light=FORD_M, grade="warm", bloom=0.5, fade_in=0.4,
             sun=(170, 660, 900, (0.08, 0.06, 0.03)), fx=[Motes(20, 772, (255, 244, 210), (0, 300, W, 1100), (-6, -3), amax=70)])

    # B: he kneels at the water and lifts the golden shoe out, dripping: "A golden shoe… Who does it belong to?"
    durB = AU.SEARCH - AU.FIND
    LB = L(AU.FIND, "p5s7b")
    bgB = zoomed("ford_morning", lambda: mbg.ford("morning"), 320, 1060, 2.0, 6)
    x, yn, s = 330, 760, 0.95

    def shoe_pos(t):
        u = ease((t - 0.5) / 1.0)
        return lerp(740, 610, u), lerp(1010, 560, u), lerp(160, 10, u)

    FLB = yn + 575 * PRINCE["bs"] * s                        # the ground he kneels on
    rb = random.Random(782)
    bank = (f'<path d="M -80 {FLB - 70:.0f} C 110 {FLB - 96:.0f}, 330 {FLB - 84:.0f}, 480 {FLB - 46:.0f} C 590 {FLB - 14:.0f}, 640 {FLB + 70:.0f}, 668 {FLB + 190:.0f} '
            f'C 690 {FLB + 330:.0f}, 742 {FLB + 480:.0f}, 800 {FLB + 760:.0f} L -80 {FLB + 760:.0f} Z" fill="#7a8f3e"/>'
            f'<path d="M -80 {FLB - 70:.0f} C 110 {FLB - 96:.0f}, 330 {FLB - 84:.0f}, 470 {FLB - 44:.0f} C 566 {FLB - 10:.0f}, 606 {FLB + 70:.0f}, 632 {FLB + 190:.0f} '
            f'C 652 {FLB + 330:.0f}, 700 {FLB + 480:.0f}, 756 {FLB + 760:.0f} L -80 {FLB + 760:.0f} Z" fill="#86ac48"/>'
            + "".join(f'<path d="M {gx:.0f} {gy:.0f} q {rb.uniform(-9, 9):.0f} -{rb.uniform(22, 44):.0f} {rb.uniform(-15, 15):.0f} -{rb.uniform(40, 66):.0f}" stroke="{rb.choice(("#5f8a34", "#6f9a3c", "#9cc05a"))}" '
                      f'stroke-width="5" fill="none" stroke-linecap="round"/>'
                      for gx, gy in ((rb.uniform(-20, 560), rb.uniform(FLB + 40, FLB + 560)) for _ in range(34)) for _k in range(2))
            + "".join(f'<ellipse cx="{gx}" cy="{FLB + gy:.0f}" rx="{r}" ry="{r * 0.6:.0f}" fill="{c}" stroke="#4a4238" stroke-width="3"/>'
                      for gx, gy, r, c in ((604, 60, 24, "#b8ac98"), (640, 150, 30, "#a89c8a"), (652, 262, 22, "#c8bca6"), (690, 372, 32, "#b0a48e")))
            + f'<ellipse cx="{x + 10}" cy="{FLB + 4:.0f}" rx="290" ry="30" fill="#2c3a14" opacity="0.35"/>')

    def midB(t):
        u = ease((t - 0.5) / 1.0)
        sx_, sy_, ang = shoe_pos(t)
        hand = (sx_ - 30, sy_ + 26)
        q = talk_pose(LB, t, 781, dict(turn=0.45, gx=lerp(0.6, 0.9, u), gy=lerp(0.9, -0.1, u), smile=0.5 * u, brow=0.6 + 0.3 * u, furrow=-0.3 * u, legs="sit", cloak_len=0.62,
                                        armL=neck_ik(PRINCE, x, yn, s, *hand, down="auto"), armR=(12, 75), nod=10 * (1 - u), wind=0.25))
        o = ""
        if u < 0.4:
            o += gold_shoe(sx_, sy_, 1.7, ang=ang, dim=0.2 * (1 - u)) + water_over(980, t, col=(70, 150, 180), a=0.3)
        o += bank + at_neck(PRINCE, P(**q), t, x, yn, s)
        if u >= 0.4:
            o += gold_shoe(sx_, sy_, 1.7, ang=ang, glint_k=max(0.0, math.sin((t - 1.6) * 2.0)) * (t > 1.6))
            for k in range(4):                                # drips
                v = ((t * 1.4 + k * 0.27) % 1.0)
                o += f'<ellipse cx="{sx_ - 40 + 24 * k:.0f}" cy="{sy_ + 10 + 260 * v * v:.0f}" rx="4" ry="6" fill="#dff4ff" opacity="{0.9 * (1 - v):.2f}"/>'
        return o
    B = Shot(durB, bgB, midB, cam=cam_push(1.0, 1.05, 520, 700, durB), light=dict(rim=(-6, -2), rim_col=(1.0, 0.9, 0.7), rim_str=0.75, ramp=(0, W, 1.06, 0.94)),
             grade="warm", bloom=0.7, fx=[Glow(lambda t: shoe_pos(t)[:2] if t > 0.9 else None, 200, (255, 214, 120), 0.35)])

    # C: the queen at a house in the town; her maid holds out the shoe on a cushion to a girl in the doorway: too big (narration)
    durC = AU.S["s8"] - AU.SEARCH
    tr = AU.TRY1 - AU.SEARCH
    camC = cam_push(1.16, 1.2, 540, LIFT, durC)

    def midC(t):
        no = math.sin(max(0.0, t - tr - 1.0) * 9) * max(0.0, 1 - abs(t - tr - 1.4) / 0.6)
        gq = P(turn=-0.3, gx=-0.4, gy=0.8, brow=0.6, smile=0.4 * (1 - ease((t - tr - 0.9) / 0.4)), sad=0.6 * ease((t - tr - 0.9) / 0.4), mouth_o=0.0,
               armL="chest", armR="relaxed", wind=0.15, blink=blink_at(t, 791))
        qq = P(turn=0.35, gx=0.6, gy=0.3, brow=0.2, furrow=0.4, turn_=0, armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, 792), nod=0)
        qq["turn"] = 0.35 + 0.3 * no
        mq = P(turn=0.2, gx=0.5, gy=0.4, armL=("ik", 160, 180), armR=("ik", 120, 200), legs="sit", wind=0.15, blink=blink_at(t, 793))
        o = at_feet(TOWN_GIRL, gq, t, 560, mbg.GATE_FLOOR, mbg.gate_scale(mbg.GATE_FLOOR))
        mx_, mf = 430, 1320
        ms = mbg.gate_scale(mf)
        o += at_neck(MAID, mq, t, mx_, seat_neck(MAID, mf, ms), ms)
        hx_, hy_ = mx_ + 150 * ms * 1.6, seat_neck(MAID, mf, ms) + 190 * ms
        o += shoe_cushion(hx_ + 30, hy_ - 10, 0.55, glint_k=max(0.0, math.sin(t * 2.6)))
        o += at_feet(QUEEN, qq, t, 190, 1420, mbg.gate_scale(1420))
        return o
    C = Shot(durC, mp("gate_morning", lambda: mbg.house_gate("morning")), midC, cam=camC, bg_par=1.0, light=YARD_DAY, grade="warm", bloom=0.5,
             fade_out=0.4)
    return [A, B, C]


def water_strip(x, y, t, w=170):
    """a patch of clear water drawn over something lying in the shallows at (x, y)"""
    return (f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="{w * 0.55:.1f}" ry="{w * 0.16:.1f}" fill="#8acfe0" opacity="0.38"/>'
            f'<path d="M {x - w * 0.4:.1f} {y - 6 + 3 * math.sin(t * 3):.1f} q {w * 0.2:.1f} -6 {w * 0.4:.1f} 0 t {w * 0.4:.1f} 0" stroke="#f0fafa" stroke-width="3" fill="none" opacity="0.7"/>')


# ================================================================ S8 the yard: into the oven; the stepsister and the shoe (89.6-108.8)
OVY = (900, 1330, 0.78)          # the oven in the wide yard shots (x, base, scale), in front of the storeroom door


def oven_yard(t, lid=0.0, leak=0.0, rooster_kw=None):
    x, b, s = OVY
    o = oven(x, b, s) + silver_leak(x, b, s, leak) + oven_lid(x, b, s, lift=lid)
    if rooster_kw is not None:
        o += rooster(x + 10, b - 300 * s, 0.95, t, **rooster_kw)
    return o


def s8():
    # A: the yard by day: Molla Baji hears the drums at the gate (off to the right); she spins round: "The queen is coming! Quick… into the
    # oven!"; she grabs the girl's wrist and pulls her to the oven
    durA = AU.LID_T - AU.QUEEN_COMING
    LA = L(AU.QUEEN_COMING, "p5s8a")
    grab = AU.GRAB - AU.QUEEN_COMING
    camA = cam_push(1.13, 1.17, 660, LIFT, durA)

    def midA(t):
        spin = ease((t - 0.6) / 0.3)
        pull = ease((t - grab - 0.1) / (durA - grab))
        mf = 1334; ms = mbg.yard_scale(mf)
        mx_ = lerp(640, 700, pull)
        gx_ = lerp(420, 600, pull)
        o = oven_yard(t)
        mq = talk_pose(LA, t, 801, dict(turn=lerp(0.6, -0.45, spin) if pull <= 0 else 0.5, gx=lerp(0.9, -0.9, spin) if pull <= 0 else 0.9, gy=0.0,
                                         brow=0.9, furrow=-0.4 + 1.2 * spin, smile=-0.2, armL="neck" if spin < 0.5 else ("ik", -150, 260),
                                         armR="relaxed" if t < grab else neck_ik(MB, mx_, feet_neck(MB, mf, ms), ms, gx_ + 70 * ms, feet_neck(GM, mf, ms) + 420 * ms, down=True),
                                         legs="walk" if pull > 0 else "stand", phase=t * 7, wind=0.2))
        gq = P(turn=0.3 if t < grab else 0.5, gx=0.8, gy=0.4, brow=0.9 * spin, furrow=-0.4, sad=0.3, moon=1.0, veil=1.0, mouth_o=0.25 * spin,
               legs="walk" if pull > 0 else "stand", phase=t * 7, wind=0.2, blink=blink_at(t, 802),
               armR=("ik", 120, 380) if t > grab else "relaxed", armL="chest" if t > grab else "relaxed")
        if t < grab:
            g, _ = sweeper(GM, t, gx_, mf, ms, rate=1.6, amp=0.7 * (1 - spin), veil=1.0, moon=1.0, sad=0.3, gy=0.5)
            o += g
        else:
            o += at_feet(GM, gq, t, gx_, mf, ms)
        return o + at_feet(MB, P(**mq), t, mx_, mf, ms)
    A = Shot(durA, yard("day"), midA, cam=camA, bg_par=1.0, light=YARD_DAY, grade="warm", bloom=0.5, fade_in=0.3)

    # B: the oven close: the lid comes down with a thud and a puff of ash; Molla Baji leans on it: "And not a sound!" (a thread of light under it)
    durB = AU.ENTER - AU.LID_T
    LB = L(AU.LID_T, "p5s8b")
    ox, ob, os_ = OVC
    bgB = zoomed("yard_day", lambda: mbg.yard("day"), 900, 1100, 1.6, 7)

    def midB(t):
        drop = ease(t / 0.2)
        o = oven(ox, ob, os_) + silver_leak(ox, ob, os_, 0.6 * ease((t - 0.6) / 0.6)) + oven_lid(ox, ob, os_, lift=0.35 * (1 - drop))
        o += smoke_puff(ox, ob - 290 * os_, (t - 0.2) / 1.2, col="#b8b0a8", n=10, seed=811, r0=20, r1=180, a=0.7)
        lean = ease((t - 0.9) / 0.4)
        x, yn, s = 930 - 30 * lean, 590, 0.88
        q = talk_pose(LB, t, 812, dict(turn=-0.45, gx=-0.7, gy=0.7, furrow=1.0, brow=-0.4, smile=-0.3, nod=8 * lean,
                                        armL=neck_ik(MB, x, yn, s, ox + 150, ob - 300 * os_ - 10, down="auto"),
                                        armR=neck_ik(MB, x, yn, s, ox + 70, ob - 300 * os_ - 16, down="auto"), openR=True, openL=True, wind=0.1))
        return o + at_neck(MB, P(**q), t, x, yn, s)
    B = Shot(durB, bgB, midB, cam=cam_push(1.05, 1.1, 640, 760, durB), light=MORNING_CLOSE, grade="warm", bloom=0.5,
             fx=[Motes(10, 813, (255, 244, 210), (0, 300, W, 1100), (-4, -3), amax=50)])

    # C1: the queen and her maid come into the yard; Molla Baji bows low; the stepsister plops onto a stool by the pool
    durC1 = AU.SQUEEZE - AU.ENTER
    camC = cam_push(1.13, 1.15, 640, LIFT, durC1)

    def midC1(t):
        u = ease(t / 1.2)
        o = oven_yard(t, leak=0.5)
        bow = ease((t - 0.2) / 0.5)
        mq = P(turn=0.4, gx=0.6, gy=0.6 * bow, nod=18 * bow, smile=0.8, brow=0.4, armL="chest", armR="chest", wind=0.1, blink=blink_at(t, 821))
        sit = ease((t - 0.6) / 0.28)
        sq = P(turn=0.4, gx=0.7, gy=0.2, smile=0.9, brow=0.6, veil=1.0, tail=1.0, tail_wag=0.3 * math.sin(t * 6), legs="sit" if sit >= 1 else "stand",
               armL="relaxed", armR="relaxed", wind=0.15, blink=blink_at(t, 822))
        qq = P(turn=-0.4, gx=-0.7, gy=0.1, brow=0.2, furrow=0.3, legs="walk" if u < 1 else "stand", phase=t * 4, armL="chest", armR="relaxed", wind=0.2,
               blink=blink_at(t, 823))
        aq = P(turn=-0.4, gx=-0.6, gy=0.4, legs="walk" if u < 1 else "stand", phase=t * 4 + 1, armL="hold_bread", armR="hold_bread", wind=0.2,
               blink=blink_at(t, 824))
        sf = 1334; ss = mbg.yard_scale(sf)
        o += stool(400, sf - 140 * ss / 0.4, 0.55)
        if sit >= 1:
            o += at_neck(ST, sq, t, 400, seat_neck(ST, sf - 120 * ss / 0.4, ss), ss)
        elif sit > 0:                                                       # plop: down onto the stool (its seat is 120 * ss / 0.4 above the ground)
            o += rising(ST, sq, t, 400, sf, ss, 1 - sit * (1 - 300 / ((FEET - 575) * ST["bs"])))
        else:
            o += at_feet(ST, sq, t, 400, sf, ss)
        o += at_feet(MB, mq, t, 600, 1336, mbg.yard_scale(1336))
        qx = lerp(1220, 760, u); ax = lerp(1360, 880, u)
        qs = mbg.yard_scale(1420); as_ = mbg.yard_scale(1390)
        o += at_feet(MAID, aq, t, ax, 1390, as_) + shoe_cushion(ax - 40 * as_ / 0.4, 1390 - 600 * as_, 0.5)
        return o + at_feet(QUEEN, qq, t, qx, 1420, qs)
    C1 = Shot(durC1, yard("day"), midC1, cam=camC, bg_par=1.0, light=YARD_DAY, grade="warm", bloom=0.5)

    # C2: the foot close: the stepsister's big foot pushes and pushes at the little shoe the maid holds — the heel stays out
    durC2 = AU.LIE - AU.SQUEEZE
    bgC2 = zoomed("yard_day", lambda: mbg.yard("day"), 520, 1400, 2.2, 6)

    def midC2(t):
        push = 0.5 + 0.5 * math.sin(t * 7)
        shake_ = 4 * math.sin(t * 40) * push
        sx_, sy_ = 640, 880
        o = (f'<path d="M 120 -20 C 200 200, 260 420, 330 640 L 520 640 C 470 420, 420 200, 380 -20 Z" fill="{SF["col"]}" stroke="{OUT}" stroke-width="5"/>'
             f'<path d="M 300 560 C 360 600, 460 600, 540 580" stroke="{SF["trim"]}" stroke-width="12" fill="none"/>')
        o += bare_foot(330 + 40 * push + shake_, 860, 1.7, ang=4, skin="#e6ae86", big=1.15)
        o += gold_shoe(sx_, sy_, 2.2, ang=-2)
        for hx_, hy_, y0, bend in ((sx_ - 96, sy_ + 18, sy_ + 420, 250), (sx_ + 168, sy_ + 6, sy_ + 190, 70)):      # the maid's hands from the right
            x0 = 1150
            d = f'M {x0} {y0:.0f} Q {(hx_ + x0) / 2:.0f} {hy_ + bend:.0f} {hx_ + 42:.0f} {hy_ + 16:.0f}'
            o += (f'<path d="{d}" stroke="{OUT}" stroke-width="74" fill="none" stroke-linecap="round"/>'
                  f'<path d="{d}" stroke="{MAID["col"]}" stroke-width="66" fill="none" stroke-linecap="round"/>'
                  f'<ellipse cx="{hx_ + 40:.0f}" cy="{hy_ + 14:.0f}" rx="14" ry="36" fill="{MAID["cuff"]}" stroke="{OUT}" stroke-width="3" transform="rotate(24,{hx_ + 40:.0f},{hy_ + 14:.0f})"/>'
                  f'<ellipse cx="{hx_:.0f}" cy="{hy_:.0f}" rx="36" ry="28" fill="#c08a62" stroke="{OUT}" stroke-width="4"/>'
                  f'<path d="M {hx_ - 30:.0f} {hy_ - 6:.0f} l -14 -4 M {hx_ - 28:.0f} {hy_ + 8:.0f} l -14 2" stroke="{OUT}" stroke-width="3"/>')
        return o
    C2 = Shot(durC2, bgC2, midC2, cam=cam_push(1.0, 1.04, 540, 800, durC2), light=MORNING_CLOSE, grade="warm", bloom=0.4)

    # C3: the stepsister close, a forced grin: "It fits! It fits perfectly!" — the donkey's tail wags hard (she is lying)
    durC3 = AU.NO - AU.LIE
    LC3 = L(AU.LIE, "p5s8c")
    bgC3 = zoomed("yard_day", lambda: mbg.yard("day"), 440, 1050, 1.8, 8)

    def midC3(t):
        wag = 1.4 * math.sin(t * 16) * ease((t - 0.3) / 0.3)
        q = tp(LC3, t, 831, turn=0.2, gx=0.6, gy=0.0, smile=1.0, brow=0.9, furrow=-0.6, tilt=4 * math.sin(t * 3), veil=1.0, tail=1.0, tail_wag=wag,
               armL="chest", armR=("ik", -60, 160), openR=True, wind=0.15)
        return at_neck(ST, q, t, 520, 1040, 1.2)
    C3 = Shot(durC3, bgC3, midC3, cam=cam_push(1.0, 1.05, 540, 820, durC3), light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # D: the queen and Molla Baji: "No. It does not. Is there no other girl here?" — "No other girl, Your Majesty!" (her eyes slide to the oven)
    durD = AU.S["s9"] - AU.NO
    LQ = L(AU.NO, "p5s8d")
    LM = L(AU.NO, "p5s8e")
    bgD = zoomed("yard_day", lambda: mbg.yard("day"), 700, 1000, 1.7, 8)

    def midD(t):
        qq = tp(LQ, t, 841, turn=0.35, gx=0.8, gy=0.1, brow=-0.2, furrow=0.8, smile=-0.2, armL="chest", armR="chest", wind=0.1)
        slide = ease((t - LM[0][1] - 0.4) / 0.3) * (1 - ease((t - LM[0][1] - 1.2) / 0.3))
        mq = talk_pose(LM, t, 842, dict(turn=-0.35, gx=lerp(-0.8, 0.95, slide), gy=0.1, smile=1.0, brow=0.8, furrow=-0.3, tilt=-3, armL="chest",
                                         armR="chest", wind=0.1))
        return at_neck(QUEEN, qq, t, 320, 1010, 1.05) + at_neck(MB, P(**mq), t, 770, 1020, 1.05)
    D = Shot(durD, bgD, midD, cam=cam_push(1.0, 1.04, 540, 820, durD), light=MORNING_CLOSE, grade="warm", bloom=0.5, fade_out=0.2)
    return [A, B, C1, C2, C3, D]


# ================================================================ S9 the rooster; the oven opened; the shoe fits (108.8-125.6)
def s9():
    ox, ob, os_ = OVC
    bgO = zoomed("yard_day", lambda: mbg.yard("day"), 900, 1100, 1.6, 7)
    # A: the rooster flaps up onto the lid and crows: "Cock-a-doodle-doo! The moon is in the oven!"
    durA = AU.SHOO - AU.ROO
    LA = L(AU.ROO, "p5s9a")
    camA = cam_push(1.0, 1.06, 600, 760, durA)

    def midA(t):
        u = ease(min(1.0, max(0.0, (t - 0.1) / 0.6)))
        rx = lerp(260, ox + 20, u); ry = lerp(1230, ob - 300 * os_, u) - 150 * math.sin(math.pi * u)
        crow, beak = crow_of(LA, t, 1.45)
        flap = (0.8 + 0.2 * math.sin(t * 40)) * (0.05 < t < 0.75) + 0.25 * crow * (0.5 + 0.5 * math.sin(t * 9))
        o = oven(ox, ob, os_) + silver_leak(ox, ob, os_, 0.7 + 0.3 * math.sin(t * 2.7)) + oven_lid(ox, ob, os_)
        return o + rooster(rx, ry, 1.8, t, crow=crow, flap=flap, flip=u > 0.7, beak=beak, blink=blink_at(t, 901) * (crow < 0.2))
    A = Shot(durA, bgO, midA, cam=camA, light=MORNING_CLOSE, grade="warm", bloom=0.6,
             fx=[Glow(lambda t: cam_xy(camA, t, ox, ob - 262 * os_), 200, (215, 230, 255), 0.3)])

    # B1: Molla Baji flaps her hands at him: "Shoo! Silly bird!" — he flaps his wings and stays put
    durB1 = AU.OPEN_IT - AU.SHOO
    LB = L(AU.SHOO, "p5s9b")
    o2x, o2b, o2s = 760, 1250, 1.25

    def midB1(t):
        wave = math.sin(t * 12)
        x, yn, s = 330, 760, 0.95
        q = talk_pose(LB, t, 911, dict(turn=0.45, gx=0.9, gy=0.1, furrow=1.0, brow=-0.5, smile=-0.4,
                                        armL=("ik", 250, 110 + 90 * wave, "auto"), armR=("ik", 210, 170 - 90 * wave, "auto"),
                                        openL=True, openR=True, legs="walk", phase=t * 6, wind=0.3))
        o = oven(o2x, o2b, o2s) + silver_leak(o2x, o2b, o2s, 0.8) + oven_lid(o2x, o2b, o2s)
        o += rooster(o2x + 10, o2b - 300 * o2s, 1.55, t, flap=0.7 + 0.3 * math.sin(t * 30), crow=0.2, flip=True, beak=0.5 * max(0.0, math.sin(t * 7)))
        return o + at_neck(MB, P(**q), t, x, yn, s)
    B1 = Shot(durB1, bgO, midB1, cam=cam_push(1.0, 1.04, 540, 800, durB1), light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # B2: the queen close: "Open the oven."
    durB2 = AU.LIFT_T - AU.OPEN_IT
    LQ = L(AU.OPEN_IT, "p5s9c")
    bgB2 = zoomed("yard_day", lambda: mbg.yard("day"), 600, 1000, 1.8, 8)

    def midB2(t):
        q = tp(LQ, t, 921, turn=0.4, gx=0.9, gy=0.2, brow=-0.3, furrow=0.9, smile=-0.1, armR="chest", armL="point" if t > 0.3 else "chest", wind=0.1)
        return at_neck(QUEEN, q, t, 440, 1020, 1.12)
    B2 = Shot(durB2, bgB2, midB2, cam=cam_push(1.0, 1.05, 520, 820, durB2), light=MORNING_CLOSE, grade="warm", bloom=0.5)

    # C1: the maid lifts the lid: moonlight pours out; the girl rises out of the oven, the moon on her forehead blazing
    durC1 = AU.FIT - AU.LIFT_T
    lt = AU.LIFT_LID - AU.LIFT_T
    r0 = AU.RISE0 - AU.LIFT_T
    o3x, o3b, o3s = 660, 1260, 1.25
    mouth_y = o3b - 292 * o3s
    camC = cam_push(1.0, 1.05, 560, 760, durC1)

    def gpos(t):
        u = ease((t - r0) / 2.0)
        return o3x, lerp(mouth_y + 310, mouth_y - 250, u), 0.9              # from deep inside: her head comes up over the rim

    def midC1(t):
        lift = ease((t - lt) / 0.7)
        lx = o3x - 330 * lift
        lid = oven_lid(o3x, o3b, o3s, lift=0.55 * lift, tilt=-28 * lift, dx=-330 * lift)
        mx_, myn, ms = 210, 640, 0.9
        mq = P(turn=0.4, gx=0.7 + 0.3 * lift, gy=0.5 - 0.6 * lift, brow=0.3 + 0.7 * lift, mouth_o=0.3 * lift, furrow=-0.5 * lift,
               armL=neck_ik(MAID, mx_, myn, ms, lx + 110 * o3s, o3b - 300 * o3s - 140 * lift * o3s, down="auto"),
               armR=neck_ik(MAID, mx_, myn, ms, lx + 40 * o3s, o3b - 300 * o3s - 150 * lift * o3s, down="auto"), wind=0.2, blink=blink_at(t, 931))
        x, yn, s = gpos(t)
        look = ease((t - r0 - 1.2) / 0.5)
        gq = P(turn=lerp(0.1, -0.35, look), gx=lerp(0.0, -0.8, look), gy=lerp(-0.6, 0.1, look), smile=0.5 * look, brow=0.7, sad=0.2, moon=1.0,
               veil=0.0, armL="chest", armR="chest", wind=0.3, blink=blink_at(t, 932))
        girl = at_neck(GM, gq, t, x, yn, s)
        (ex1, ey1), _ = eye_xy(GM, x, yn, s, gq)
        girl += f'<ellipse cx="{ex1 - 6:.1f}" cy="{ey1 + 60:.1f}" rx="16" ry="9" fill="#3a2a22" opacity="0.45"/>'      # a smudge of soot
        o = oven(o3x, o3b, o3s) + in_oven(o3x, o3b, o3s, girl, cid="ov9") if t > r0 else oven(o3x, o3b, o3s)
        o += at_neck(MAID, mq, t, mx_, myn, ms) + lid
        o += rooster(980, 1240, 1.5, t, flip=True, crow=0.1, blink=blink_at(t, 933))
        return o

    def lightC(t):
        k = ease((t - lt - 0.1) / 0.5)
        return (*cam_xy(camC, t, o3x, mouth_y - 30), k) if k > 0 else None

    def moonC(t):
        x, yn, s = gpos(t)
        return cam_xy(camC, t, *head_xy(GM, x, yn, s, 0, -240, dict(turn=0.1)))
    C1 = Shot(durC1, bgO, midC1, cam=camC, light=dict(rim=(0, -6), rim_col=(0.86, 0.92, 1.0), rim_str=0.9, ambient=(0.96, 0.95, 1.0)), grade="warm",
              bloom=0.9, fx=[rays(lightC, n=12, length=700, col=(225, 236, 255), a=0.2, spin=0.08, seed=934),
                             KGlow(lambda t: cam_xy(camC, t, o3x, mouth_y - 40), 380, (225, 238, 255), 0.6, lambda t: ease((t - lt - 0.1) / 0.5)),
                             KGlow(moonC, 140, (235, 244, 255), 0.6, lambda t: ease((t - r0 - 0.4) / 0.5))])

    # C2: the foot close: the queen slips the golden shoe on her foot — it fits; a chime, sparkles (narration)
    durC2 = AU.S["s10"] - AU.FIT
    ft = AU.FIT_T - AU.FIT
    bgC2 = zoomed("yard_day", lambda: mbg.yard("day"), 760, 1400, 2.2, 6)

    def midC2(t):
        u = ease((t - ft + 0.8) / 0.8)
        sx_, sy_ = lerp(700, 350, u), lerp(860, 890, u)
        o = (f'<path d="M 40 -20 C 120 200, 180 420, 250 640 L 450 640 C 400 420, 340 200, 300 -20 Z" fill="{GM["col"]}" stroke="{OUT}" stroke-width="5"/>'
             f'<path d="M 220 580 C 280 616, 380 616, 460 596" stroke="{GM["trim"]}" stroke-width="12" fill="none"/>')
        o += bare_foot(300, 884, 1.7, ang=2, skin="#e8b08a", big=0.92)
        o += gold_shoe(sx_, sy_, 1.95, ang=2)
        for sd, hx_, hy_ in ((-1, sx_ - 70, sy_ - 6), (1, sx_ + 150, sy_ - 20)):   # the queen's hands from the right, teal sleeves, gold cuffs
            x0, y0 = 1140, sy_ + (60 if sd < 0 else -80)
            cx, cy = (hx_ + x0) / 2, hy_ + (90 if sd < 0 else -30)
            o += (f'<path d="M {x0} {y0:.0f} Q {cx:.0f} {cy:.0f} {hx_ + 40:.0f} {hy_:.0f}" stroke="{OUT}" stroke-width="70" fill="none" stroke-linecap="round"/>'
                  f'<path d="M {x0} {y0:.0f} Q {cx:.0f} {cy:.0f} {hx_ + 40:.0f} {hy_:.0f}" stroke="{QUEEN["col"]}" stroke-width="62" fill="none" stroke-linecap="round"/>'
                  f'<ellipse cx="{hx_ + 46:.0f}" cy="{hy_:.0f}" rx="12" ry="34" fill="{QUEEN["cuff"]}" stroke="{OUT}" stroke-width="3"/>'
                  f'<ellipse cx="{hx_:.0f}" cy="{hy_:.0f}" rx="36" ry="28" fill="#d9a07a" stroke="{OUT}" stroke-width="4"/>'
                  f'<path d="M {hx_ - 30:.0f} {hy_ - 6:.0f} l -16 -4 M {hx_ - 28:.0f} {hy_ + 8:.0f} l -16 2" stroke="{OUT}" stroke-width="3"/>')
        if t > ft:
            g = 1 - ease((t - ft) / 1.2)
            o += glint(sx_ + 60, sy_ - 80, g, 90) + glint(sx_ - 90, sy_ - 40, g * 0.7, 60) + glint(sx_ + 150, sy_ - 10, g * 0.6, 50)
        return o
    C2 = Shot(durC2, bgC2, midC2, cam=cam_push(1.0, 1.05, 520, 820, durC2), light=MORNING_CLOSE, grade="warm", bloom=0.7, fade_out=0.4,
              fx=[KGlow(lambda t: (520, 820), 340, (255, 220, 130), 0.45, lambda t: ease((t - ft) / 0.3) * (1 - 0.5 * ease((t - ft - 1.0) / 1.5)))])
    return [A, B1, B2, C1, C2]


# ================================================================ S10 the wedding; the walk away; the moon over the palace (125.6-145.4)
def s10():
    # A: the wedding at dusk on the talar's terrace: the bride with the moon on her forehead and the king's son; her father, the queen, guests
    # clapping; petals falling (narration)
    durA = AU.SHAME - AU.WED
    bgA = zoomed("garden_dusk", lambda: mbg.palace_garden("dusk"), 540, 820, 1.55, 3)
    camA = cam_push(1.0, 1.06, 540, 760, durA)
    BR = (446, 1066, 0.45)
    PR = (636, 1060, 0.46)

    def midA(t):
        o = ""
        fq = P(turn=0.3, gx=0.7, gy=0.1, smile=1.0, brow=0.5, sad=0.2, armL="chest", armR="chest", wind=0.2, blink=blink_at(t, 955))
        qq = P(turn=-0.3, gx=-0.7, gy=0.1, smile=0.7, brow=0.3, armL="chest", armR="chest", wind=0.2, blink=blink_at(t, 956))
        o += at_feet(FATHER, fq, t, 316, 1030, 0.37) + at_feet(QUEEN, qq, t, 786, 1030, 0.37)
        bq = P(turn=0.3, gx=0.7, gy=0.2, smile=0.8, brow=0.4, moon=1.0, veil=0.0, armL="chest", armR="relaxed", wind=0.25, blink=blink_at(t, 957))
        pq = P(turn=-0.3, gx=-0.7, gy=0.1, smile=0.8, brow=0.3, armL="relaxed", armR="chest", wind=0.25, blink=blink_at(t, 958))
        o += at_feet(PRINCE, pq, t, *PR) + at_feet(GB_, bq, t, *BR)                 # she stands before his cloak: her whole face and her moon are seen
        for S_, x, f, s, seed, d in ((FEST_C, 70, 1150, 0.5, 951, 1), (FEST_A, 190, 1210, 0.54, 952, 1), (FEST_D, 900, 1200, 0.54, 953, -1),
                                     (FEST_B, 1020, 1140, 0.5, 954, -1)):
            clap = abs(math.sin(t * 5 + seed)) * 30
            q = P(turn=0.35 * d, gx=0.7 * d, gy=0.1, smile=0.9, brow=0.4, armL=("ik", clap * d, 250), armR=("ik", -clap * d, 250), wind=0.2,
                  blink=blink_at(t, seed))
            o += at_feet(S_, q, t, x, f, s)
        return o + petals(t, 100, 240, n=14, seed=959, col="#f08aa8") + petals(t + 3, 600, 200, n=12, seed=960, col="#ffffff")

    def moonA(t):
        x, f, s = BR
        return cam_xy(camA, t, *head_xy(GB_, x, feet_neck(GB_, f, s), s, 0, -240, dict(turn=0.25)))
    A = Shot(durA, bgA, midA, cam=camA, light=WEDDING_L, grade="warm", bloom=0.8, fade_in=0.4,
             fx=[Glow(moonA, 110, (235, 244, 255), 0.5), Motes(30, 961, (255, 220, 150), (0, 300, W, 1200), (6, -8), (1.4, 3.0), 120)])

    # B: Molla Baji and her daughter walk away down the garden, heads low; the tail hangs … one sad flick (a bray) (narration)
    durB = AU.MOON_T - AU.SHAME
    br = AU.BRAY_T - AU.SHAME
    camB = cam_push(1.14, 1.18, 420, LIFT, durB)

    def bpos(t, d=0.0):
        u = ease((t - d) / (durB - 0.4))
        y = lerp(1040, 1330, u); x = lerp(400, 120, u) - 260 * ease((t - d - durB + 2.2) / 2.0)
        return x, y, mbg.garden_scale(y)

    def midB(t):
        o = ""
        for S_, x, f, s, seed in ((PRINCE, 606, 950, 0.24, 972), (GB_, 506, 952, 0.235, 971), (FEST_C, 380, 960, 0.23, 973), (FEST_D, 720, 960, 0.23, 974)):
            q = P(turn=0.0, gx=0.0, smile=0.8, moon=1.0, veil=0.0, armL="chest", armR="chest", wind=0.2, blink=blink_at(t, seed))
            o += at_feet(S_, q, t, x, f, s)
        flick = math.sin(math.pi * min(1.0, max(0.0, (t - br + 0.5) / 0.6)))
        for S_, d, seed in ((MB, 0.0, 975), (ST, 0.5, 976)):
            x, f, s = bpos(t, d)
            q = P(turn=0.1, gx=0.2, gy=0.9, sad=0.9, brow=0.9, furrow=-0.5, nod=12, veil=1.0 if S_ is ST else 0.0, tail=1.0,
                  tail_wag=-0.9 + 2.0 * flick, legs="walk", phase=t * 3.4 + d, armL="relaxed", armR="relaxed", wind=0.2, blink=blink_at(t, seed))
            o += at_feet(S_, q, t, x + (60 if S_ is ST else 0), f, s)
        return o
    B = Shot(durB, garden("dusk"), midB, cam=camB, bg_par=1.0, light=WEDDING_L, grade="warm", bloom=0.7,
             fx=[Motes(24, 977, (255, 220, 150), (0, 300, W, 1200), (6, -8), (1.4, 3.0), 110)])

    # C: night: the full moon over the king's palace, the lamps twinkling (the end card)
    durC = AU.TOTAL - AU.MOON_T
    bgC = zoomed("garden_night", lambda: mbg.palace_garden("night"), 700, 640, 1.5, 2)
    C = Shot(durC, bgC, None, cam=cam_push(1.0, 1.06, 640, 520, durC), grade="night", bloom=0.9, fade_in=0.5, fade_out=0.8,
             fx=[Motes(40, 981, (255, 230, 160), (0, 300, W, 1500), (6, -10), (1.4, 3.2), 150)])
    return [A, B, C]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8, "s9": s9, "s10": s10}
