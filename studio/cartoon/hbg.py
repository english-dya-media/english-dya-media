"""Painted backgrounds of Hasan Kachal (cache them as bgs.cached("hk_<name>", hbg.<name>)).
Part 1: hut(pal) (inside Hasan's tiny mud house: the clay oven (tanoor) at the left `TANOOR`, Hasan's mattress and cushion beside it `BED`, a high
window `WIN` with a beam of light, a niche with pots, onions hanging, the door `HUT_DOOR` at the right; the back wall's foot at `HUT_FLOOR` 1180;
seated people at floor y 1290-1360; pal day / cold (a frosty early morning, blue light, the oven's embers low) / dusk (a low orange sun)),
village(pal, door_open=False) (the lane outside the house in the morning: Hasan's house at the left with its door `V_DOOR` (closed, or an open
dark doorway for the scenes to swing a door in: `door_leaf`), the lane `lane_at(u)` running away to the right into the village and up to the
dark forest on the hill `V_FOREST`; people by the door at feet y ~1400, scale ~0.33), forest(pal) + forest_fg(pal) (the dark forest path: misty
trunks, the path winding from the bottom into the distance (`path_at(u)`), a huge old tree at the right `F_TREE` that is in the fg layer so a div
can stand behind it; people on the path at feet y 1300-1600; pal dusk / night)."""
import math, random
from PIL import Image, ImageFilter
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, hill, clouds, poplar, grass_tufts, oak, pine, boulder, stars

HUT_FLOOR = 1180                 # where the back wall meets the floor
TANOOR = (205, 1236)             # the clay oven: centre x, base y (its mouth glows at about (205, 945), the fire hole at (205, 1160))
TANOOR_MOUTH = (205, 945)
BED = (300, 720, 1262)           # Hasan's mattress: x0, x1, top y (his big cushion leans on the wall at x 330-520)
WIN = (600, 470, 770, 630)       # the high window (x0, y0, x1, y1)
HUT_DOOR = (836, 650, 1046, 1186)

HUT = {"day": dict(wall=("#c2935f", "#8a5e38"), sky="#fff2d0", beam="#ffe6a8", beam_op=0.22, tint=None, glow=0.55, floor=("#9a7048", "#6a4a2e")),
       "cold": dict(wall=("#a68a72", "#6a5446"), sky="#d8e4f0", beam="#cfe0f4", beam_op=0.16, tint=("#3a5a8a", 0.16), glow=0.28, floor=("#84705e", "#584638")),
       "dusk": dict(wall=("#c08a58", "#7a4a2c"), sky="#ffb070", beam="#ffb070", beam_op=0.2, tint=("#a04a1a", 0.08), glow=0.6, floor=("#94643e", "#5e3e26"))}


def _plaster(seed, x0, y0, x1, y1, n, dark, light):
    r = random.Random(seed); s = ""
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); rx = r.uniform(30, 110); ry = r.uniform(16, 50)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{r.choice((dark, light))}" opacity="{r.uniform(0.08, 0.2):.2f}"/>'
    for _ in range(n * 3):           # straw in the mud
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); a = r.uniform(-0.6, 0.6); L = r.uniform(8, 22)
        s += f'<path d="M {x:.0f} {y:.0f} l {L * math.cos(a):.1f} {L * math.sin(a):.1f}" stroke="#e8c88a" stroke-width="2" opacity="0.35"/>'
    return s


def tanoor(x, y, glow=1.0):
    """the clay oven, centre x, base y: a rounded clay body, sooty top rim, a dark mouth with an orange glow, an arched fire hole at the bottom"""
    s = (f'<ellipse cx="{x}" cy="{y + 6}" rx="190" ry="26" fill="#000" opacity="0.25"/>'
         f'<path d="M {x - 170} {y} C {x - 186} {y - 120}, {x - 170} {y - 220}, {x - 128} {y - 290} L {x + 128} {y - 290} C {x + 170} {y - 220}, {x + 186} {y - 120}, {x + 170} {y} Z" '
         f'fill="#c08458" stroke="#2a1608" stroke-width="5"/>'
         f'<path d="M {x - 170} {y} C {x - 186} {y - 120}, {x - 170} {y - 220}, {x - 128} {y - 290} L {x - 70} {y - 290} C {x - 110} {y - 220}, {x - 124} {y - 120}, {x - 110} {y} Z" '
         f'fill="#8a5a38" opacity="0.6"/>'
         f'<path d="M {x + 60} {y - 280} C {x + 120} {y - 200}, {x + 140} {y - 110}, {x + 132} {y - 20}" stroke="#e0a878" stroke-width="12" fill="none" opacity="0.5"/>')
    s += "".join(f'<path d="M {x - 160 + k * 6} {y - 40 - k * 46} C {x - 60} {y - 52 - k * 46}, {x + 60} {y - 52 - k * 46}, {x + 160 - k * 6} {y - 40 - k * 46}" '
                 f'stroke="#9a6440" stroke-width="3" fill="none" opacity="0.5"/>' for k in range(5))
    s += (f'<path d="M {x - 140} {y - 286} C {x - 70} {y - 330}, {x + 70} {y - 330}, {x + 140} {y - 286} C {x + 70} {y - 262}, {x - 70} {y - 262}, {x - 140} {y - 286} Z" '
          f'fill="#5a3a26" stroke="#2a1608" stroke-width="5"/>'
          f'<ellipse cx="{x}" cy="{y - 292}" rx="104" ry="20" fill="#1a0a04"/>'
          f'<ellipse cx="{x}" cy="{y - 290}" rx="80" ry="13" fill="#ff8a30" opacity="{0.55 * glow:.2f}"/>'
          f'<ellipse cx="{x}" cy="{y - 300}" rx="150" ry="60" fill="#ffb060" opacity="{0.25 * glow:.2f}" filter="url(#b20)"/>'
          f'<path d="M {x - 120} {y - 270} C {x - 60} {y - 250}, {x + 50} {y - 252}, {x + 120} {y - 268}" stroke="#2a1a12" stroke-width="16" fill="none" opacity="0.5" filter="url(#b3)"/>')
    s += (f'<path d="M {x - 52} {y} L {x - 52} {y - 64} C {x - 52} {y - 104}, {x + 52} {y - 104}, {x + 52} {y - 64} L {x + 52} {y} Z" fill="#1a0804" stroke="#2a1608" stroke-width="5"/>'
          f'<path d="M {x - 40} {y} L {x - 40} {y - 58} C {x - 40} {y - 88}, {x + 40} {y - 88}, {x + 40} {y - 58} L {x + 40} {y} Z" fill="#c8401a" opacity="{0.7 * glow:.2f}"/>'
          f'<path d="M {x - 30} {y} C {x - 28} {y - 30}, {x - 8} {y - 50}, {x} {y - 66} C {x + 8} {y - 44}, {x + 26} {y - 30}, {x + 30} {y} Z" fill="#ffb040" opacity="{0.85 * glow:.2f}"/>'
          f'<ellipse cx="{x}" cy="{y - 40}" rx="120" ry="70" fill="#ff8a30" opacity="{0.28 * glow:.2f}" filter="url(#b20)"/>')
    return s


def hut(pal="day"):
    P = HUT[pal]
    s = ("<defs>" + FILTERS + lg("hw", [(0, P["wall"][1], 1), (0.5, P["wall"][0], 1), (1, P["wall"][0], 1)]) +
         lg("hf", [(0, P["floor"][0], 1), (1, P["floor"][1], 1)]) +
         rg("oven", TANOOR[0], 1000, 760, [(0, "#ffa050", 0.42 * P["glow"]), (0.45, "#c06a30", 0.16 * P["glow"]), (1, "#000", 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#hw)"/>'
    s += _plaster(3101, 0, 260, W, HUT_FLOOR, 60, "#5a3a20", "#e8c08a")
    # the ceiling: reed matting between round poles, a big beam along the top of the wall
    s += '<rect x="0" y="0" width="1080" height="250" fill="#3a2414"/>'
    s += "".join(f'<path d="M {x} 0 L {x + 6} 250" stroke="#5a3a20" stroke-width="3" opacity="0.6"/>' for x in range(0, 1080, 14))
    s += "".join(f'<rect x="-10" y="{y}" width="1100" height="30" rx="14" fill="#4a2e18" stroke="#1e1008" stroke-width="3"/>' for y in (40, 140))
    s += '<rect x="-10" y="232" width="1100" height="46" rx="10" fill="#5a3820" stroke="#1e1008" stroke-width="4"/>'
    s += "".join(f'<circle cx="{x}" cy="255" r="15" fill="#6a4628" stroke="#1e1008" stroke-width="3"/><circle cx="{x}" cy="255" r="6" fill="#3a2414"/>' for x in range(60, 1080, 120))
    # the window: a deep recess with a wooden lattice, the sky outside, the beam of light across the room
    x0, y0, x1, y1 = WIN
    s += (f'<rect x="{x0 - 16}" y="{y0 - 16}" width="{x1 - x0 + 32}" height="{y1 - y0 + 32}" rx="10" fill="#6a4628"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{P["sky"]}"/>'
          f'<path d="M {x0} {y1} L {x0 + 14} {y1 - 14} L {x1 - 14} {y1 - 14} L {x1} {y1} Z" fill="#8a6440"/>'
          f'<path d="M {(x0 + x1) / 2:.0f} {y0} L {(x0 + x1) / 2:.0f} {y1} M {x0} {(y0 + y1) / 2:.0f} L {x1} {(y0 + y1) / 2:.0f}" stroke="#4a2e18" stroke-width="12"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="#3a2414" stroke-width="8"/>')
    if pal == "cold":     # frost in the corners of the window panes
        for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1), ((x0 + x1) / 2, (y0 + y1) / 2)):
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="34" fill="#ffffff" opacity="0.55" filter="url(#b6)"/>'
    s += (f'<path d="M {x0} {y0 + 10} L {x1} {y0 + 10} L {x1 - 260} {HUT_FLOOR + 260} L {x0 - 420} {HUT_FLOOR + 220} Z" fill="{P["beam"]}" '
          f'opacity="{P["beam_op"]}" filter="url(#b20)"/>')
    # the niche with pots and a little clay lamp
    s += ('<path d="M 400 830 L 400 690 C 400 620, 530 620, 530 690 L 530 830 Z" fill="#5a3a22" stroke="#3a2414" stroke-width="5"/>'
          '<path d="M 412 830 L 412 694 C 412 640, 518 640, 518 694 L 518 830 Z" fill="#3a2414"/>'
          '<path d="M 424 830 C 418 790, 430 770, 450 768 C 470 770, 482 790, 476 830 Z" fill="#b06a3a" stroke="#2a1608" stroke-width="3"/>'
          '<path d="M 486 830 C 482 808, 490 798, 504 798 C 516 798, 522 808, 518 830 Z" fill="#7a7a5a" stroke="#2a1608" stroke-width="3"/>'
          '<rect x="392" y="828" width="146" height="14" fill="#6a4628" stroke="#3a2414" stroke-width="3"/>')
    # onions and garlic hanging on a string near the door, a broom in the corner
    s += '<path d="M 760 300 L 770 560" stroke="#8a7a5a" stroke-width="4"/>'
    for k in range(7):
        yy = 340 + k * 34; xx = 762 + k * 1.3 + (8 if k % 2 else -8)
        col = "#c8743a" if k % 3 else "#efe6d0"
        s += f'<path d="M {xx:.0f} {yy - 18} C {xx - 26:.0f} {yy - 6}, {xx - 22:.0f} {yy + 22}, {xx:.0f} {yy + 22} C {xx + 22:.0f} {yy + 22}, {xx + 26:.0f} {yy - 6}, {xx:.0f} {yy - 18} Z" fill="{col}" stroke="#3a2010" stroke-width="2.5"/>'
    s += ('<path d="M 1050 700 L 1010 1110" stroke="#8a6a3a" stroke-width="10"/>'
          '<path d="M 1010 1100 C 990 1130, 976 1170, 980 1190 L 1046 1196 C 1040 1170, 1030 1130, 1018 1100 Z" fill="#c8a85a" stroke="#4a3418" stroke-width="3"/>')
    # the door (closed), light leaking at its edges
    dx0, dy0, dx1, dy1 = HUT_DOOR
    s += (f'<rect x="{dx0 - 20}" y="{dy0 - 20}" width="{dx1 - dx0 + 40}" height="{dy1 - dy0 + 20}" fill="#4a2e18" stroke="#1e1008" stroke-width="4"/>'
          f'<rect x="{dx0}" y="{dy0}" width="{dx1 - dx0}" height="{dy1 - dy0}" fill="#6a4426" stroke="#2a180e" stroke-width="4"/>'
          + "".join(f'<rect x="{dx0 + 4 + k * 41}" y="{dy0 + 4}" width="37" height="{dy1 - dy0 - 8}" fill="#7a4e2c" stroke="#3a2214" stroke-width="2"/>' for k in range(5)) +
          f'<rect x="{dx0}" y="{dy0 + 90}" width="{dx1 - dx0}" height="18" fill="#4a2e18"/><rect x="{dx0}" y="{dy1 - 130}" width="{dx1 - dx0}" height="18" fill="#4a2e18"/>'
          f'<circle cx="{dx0 + 34}" cy="{(dy0 + dy1) / 2:.0f}" r="16" fill="none" stroke="#2a2a2a" stroke-width="6"/>'
          f'<path d="M {dx0} {dy0} L {dx0} {dy1}" stroke="{P["sky"]}" stroke-width="4" opacity="0.55"/>')
    # the floor (packed earth) and a worn kilim in front
    s += f'<path d="M -20 {HUT_FLOOR} L 1100 {HUT_FLOOR} L 1100 1940 L -20 1940 Z" fill="url(#hf)"/>'
    s += f'<rect x="0" y="{HUT_FLOOR}" width="1080" height="16" fill="#000" opacity="0.18"/>'
    r = random.Random(3102)
    for _ in range(50):
        x = r.uniform(0, 1080); y = r.uniform(HUT_FLOOR + 20, 1900)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(10, 40):.0f}" ry="{r.uniform(3, 9):.0f}" fill="#4a3018" opacity="0.18"/>'
    s += ('<path d="M 120 1430 L 980 1430 L 1080 1900 L 20 1900 Z" fill="#8a2a22" stroke="#3a0e0a" stroke-width="5"/>'
          '<path d="M 170 1470 L 930 1470 L 1010 1860 L 90 1860 Z" fill="none" stroke="#d8a64a" stroke-width="12"/>'
          '<path d="M 330 1560 L 760 1560 L 800 1760 L 290 1760 Z" fill="#2a3a5a" opacity="0.85"/>'
          '<path d="M 545 1580 L 640 1660 L 545 1740 L 450 1660 Z" fill="#d8a64a" opacity="0.8"/>')
    # firewood at the far left, the bread peel leaning on the wall, the oven
    for k in range(5):
        yy = 1222 - k * 22; xx = 10 + (k % 2) * 14
        s += f'<rect x="{xx}" y="{yy}" width="96" height="24" rx="11" fill="#7a5030" stroke="#2a1608" stroke-width="3"/><circle cx="{xx + 92}" cy="{yy + 12}" r="10" fill="#c8a070" stroke="#2a1608" stroke-width="2"/>'
    s += ('<path d="M 372 700 L 336 1180" stroke="#9a7044" stroke-width="12" stroke-linecap="round"/>'
          '<path d="M 300 1150 C 300 1200, 330 1236, 350 1236 C 372 1236, 386 1196, 380 1150 Z" fill="#9a7044" stroke="#3a2010" stroke-width="3"/>')
    s += tanoor(TANOOR[0], TANOOR[1], P["glow"] / 0.55)
    # Hasan's big cushion against the wall, and his mattress (patched)
    bx0, bx1, by = BED
    s += ('<path d="M 336 1250 C 326 1150, 340 1060, 380 1040 C 430 1020, 500 1030, 528 1060 C 548 1110, 546 1200, 536 1252 Z" fill="#7a2e3a" stroke="#2a0e14" stroke-width="5"/>'
          '<path d="M 356 1080 C 420 1060, 480 1064, 520 1090 M 350 1150 C 420 1130, 480 1134, 534 1160" stroke="#d8a64a" stroke-width="7" fill="none" opacity="0.7"/>'
          '<rect x="452" y="1120" width="54" height="46" rx="4" transform="rotate(8,479,1143)" fill="#3a6a6a" stroke="#1e1008" stroke-width="3"/>')
    s += (f'<path d="M {bx0} {by + 70} L {bx0 + 20} {by} L {bx1 - 10} {by} L {bx1 + 10} {by + 70} Z" fill="#4a6a8a" stroke="#1a2430" stroke-width="5"/>'
          + "".join(f'<path d="M {bx0 + 40 + k * 44} {by + 2} L {bx0 + 36 + k * 46} {by + 68}" stroke="#c8d0d8" stroke-width="6" opacity="0.5"/>' for k in range(9)) +
          f'<rect x="{bx0 + 230}" y="{by + 14}" width="70" height="44" rx="4" fill="#b86a3a" stroke="#1e1008" stroke-width="3"/>'
          f'<path d="M {bx0 + 238} {by + 22} l 54 0 l 0 28 l -54 0 Z" fill="none" stroke="#f2ead6" stroke-width="2" stroke-dasharray="6 5" opacity="0.8"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#oven)"/>'
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- the village lane
V_DOOR = (150, 860, 330, 1400)       # Hasan's door (x0, y0, x1, y1) in village()
V_FOREST = (760, 900)                # the dark forest on the hill, where the lane ends
V_GROUND = 1400                      # people by the door stand at feet y ~1400 (scale ~0.33)
LANE = [(470, 1640), (560, 1440), (640, 1290), (700, 1180), (730, 1100), (742, 1040), (750, 1000)]


def lane_at(u):
    """a point on the lane, u 0 (in front of the house) .. 1 (the far end under the forest), and a scale for a walker there"""
    seg = [math.dist(LANE[i], LANE[i + 1]) for i in range(len(LANE) - 1)]
    s_ = max(0.0, min(1.0, u)) * sum(seg)
    for i, l in enumerate(seg):
        if s_ <= l:
            f = s_ / l
            x, y = LANE[i][0] + (LANE[i + 1][0] - LANE[i][0]) * f, LANE[i][1] + (LANE[i + 1][1] - LANE[i][1]) * f
            return x, y, max(0.03, (y - 960) / (V_GROUND - 960) * 0.33)
        s_ -= l
    x, y = LANE[-1]
    return x, y, 0.03


VIL = {"morning": dict(sky=[(0, "#8fb4dc", 1), (0.55, "#cfe0ec", 1), (0.72, "#f8e2bc", 1)], far="#9aa6c0", mid="#8a9a6a", near="#a8a46a",
                       wall=("#c89c6a", "#9a7048"), ground=("#b8946a", "#8a6a48"), forest=("#2a3a2e", "#18241c"))}


def village(pal="morning", door_open=False):
    P = VIL[pal]
    s = ("<defs>" + FILTERS + lg("vs", P["sky"]) + lg("vw", [(0, P["wall"][0], 1), (1, P["wall"][1], 1)]) +
         lg("vg", [(0, P["ground"][0], 1), (1, P["ground"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#vs)"/>' + clouds(W, 3201, [380, 470, 560], "#ffffff", "#fff6e6", 0.6)
    s += f'<path d="{ridge(W, 880, 160, 3202, rough=0.4)}" fill="{P["far"]}"/>'
    s += f'<rect x="0" y="820" width="{W}" height="140" fill="#f4ead8" opacity="0.3" filter="url(#b20)"/>'
    # the hill with the dark forest at the right
    s += f'<path d="M 380 1000 C 520 930, 640 860, 800 850 C 920 845, 1020 870, 1120 900 L 1120 1100 L 380 1100 Z" fill="{P["mid"]}"/>'
    r = random.Random(3203)
    for k in range(60):
        x = r.uniform(560, 1100); top = 850 + 0.0006 * (x - 800) ** 2
        y = top + r.uniform(-6, 70)
        if r.random() < 0.5:
            s += pine(x, y + 30, r.uniform(70, 110), P["forest"][0], P["forest"][1], "#1a120c")
        else:
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(22, 40):.0f}" fill="{r.choice(P["forest"])}"/>'
    s += f'<path d="M -40 1080 C 200 1010, 420 990, 640 1000 C 820 1006, 980 1030, 1120 1020 L 1120 1300 L -40 1300 Z" fill="{P["near"]}"/>'
    # fields and poplars, the village in the middle distance
    for k, x in enumerate((420, 470, 900, 960, 1010)):
        s += poplar(x, 1030 + 8 * (k % 2), 190 + 30 * (k % 3), "#5a7a3a", "#3e5a2a")
    houses = [(470, 1050, 120, 70), (590, 1040, 90, 56), (800, 1050, 110, 64), (900, 1062, 130, 76), (640, 1074, 70, 44)]
    for x, y, w, h in houses:
        s += (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{P["wall"][0]}" stroke="#4a3020" stroke-width="2"/>'
              f'<rect x="{x}" y="{y - h}" width="{w * 0.3:.0f}" height="{h}" fill="{P["wall"][1]}" opacity="0.6"/>'
              f'<rect x="{x - 4}" y="{y - h - 8}" width="{w + 8}" height="10" fill="#7a5a3a"/>'
              f'<rect x="{x + w * 0.55:.0f}" y="{y - h * 0.55:.0f}" width="{w * 0.18:.0f}" height="{h * 0.55:.0f}" fill="#4a2e1c"/>')
    # the lane: dirt, ruts, stones, from the bottom up to the far end under the forest
    d = "M " + " L ".join(f"{x - 210 * (y - 960) / 680:.0f} {y}" for x, y in LANE) + " L " + " L ".join(f"{x + 210 * (y - 960) / 680:.0f} {y}" for x, y in LANE[::-1]) + " Z"
    s += f'<path d="{d}" fill="url(#vg)"/>'
    s += f'<path d="M -40 1300 L 1120 1300 L 1120 1940 L -40 1940 Z" fill="{P["near"]}" opacity="0.0"/>'
    s += f'<path d="M -40 1260 C 300 1250, 700 1250, 1120 1240 L 1120 1940 L -40 1940 Z" fill="#9a9a5a"/>'
    s += f'<path d="{d}" fill="url(#vg)"/>'
    for k in range(2):
        s += ('<path d="M ' + " L ".join(f"{x + (k - 0.5) * 130 * (y - 960) / 680:.0f} {y}" for x, y in LANE) + '" stroke="#7a5a3a" stroke-width="6" fill="none" opacity="0.45"/>')
    for _ in range(40):
        u = r.uniform(0, 1); x, y = LANE[int(u * (len(LANE) - 1))]
        ww = 200 * (y - 960) / 680
        s += f'<ellipse cx="{x + r.uniform(-ww, ww):.0f}" cy="{y + r.uniform(-20, 20):.0f}" rx="{2 + 8 * (y - 960) / 680:.1f}" ry="{1 + 4 * (y - 960) / 680:.1f}" fill="#6a5038" opacity="0.6"/>'
    s += grass_tufts(3204, 1260, 1900, 50, "#5a6a3a", "#8a9a5a")
    # a low mud wall at the right with a mulberry tree
    s += ('<path d="M 760 1330 L 1100 1300 L 1100 1420 L 760 1440 Z" fill="#b08a5e" stroke="#4a3020" stroke-width="4"/>'
          '<path d="M 760 1330 L 1100 1300 L 1100 1318 L 760 1348 Z" fill="#8a6a46"/>')
    s += oak(1000, 1310, 520, 3205, "#4a6a32", "#30481e", "#6a8a42", "#4a3020")
    # Hasan's house at the left: mud wall, a flat roof with the oven's chimney, a little window, the door
    x0, y0, x1, y1 = V_DOOR
    s += (f'<path d="M -30 560 L 450 580 L 450 1420 L -30 1420 Z" fill="url(#vw)" stroke="#3a2418" stroke-width="5"/>'
          f'<path d="M -40 540 L 470 562 L 470 598 L -40 578 Z" fill="#7a5a3a" stroke="#3a2418" stroke-width="4"/>'
          + "".join(f'<circle cx="{-10 + k * 64}" cy="{581 + k * 1.4:.0f}" r="11" fill="#5a3a22" stroke="#2a180e" stroke-width="2"/>' for k in range(8)) +
          '<path d="M 300 545 L 300 470 L 380 470 L 380 552 Z" fill="#a8784a" stroke="#3a2418" stroke-width="4"/>'
          '<ellipse cx="340" cy="470" rx="40" ry="10" fill="#2a1a10" stroke="#3a2418" stroke-width="3"/>')
    s += _plaster(3206, -20, 600, 440, 1400, 30, "#6a4a2a", "#f0c890")
    s += ('<rect x="20" y="700" width="100" height="90" fill="#3a2418" stroke="#2a180e" stroke-width="6"/>'
          '<path d="M 70 700 L 70 790 M 20 745 L 120 745" stroke="#6a4628" stroke-width="8"/>'
          '<path d="M 14 694 L 126 694 L 126 706 L 14 706 Z" fill="#6a4628"/>')
    s += f'<rect x="{x0 - 22}" y="{y0 - 22}" width="{x1 - x0 + 44}" height="{y1 - y0 + 22}" fill="#5a3a22" stroke="#2a180e" stroke-width="5"/>'
    if door_open:
        s += (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#1e1008"/>'
              f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#ff9a40" opacity="0.18"/>'
              f'<ellipse cx="{(x0 + x1) / 2:.0f}" cy="{y1 - 40}" rx="70" ry="30" fill="#ff9a40" opacity="0.25" filter="url(#b12)"/>')
    else:
        s += door_svg(x0, y0, x1, y1, 0.0)
    s += (f'<path d="M {x0 - 40} {y1} L {x1 + 40} {y1} L {x1 + 56} {y1 + 26} L {x0 - 56} {y1 + 26} Z" fill="#8a7a6a" stroke="#3a2418" stroke-width="4"/>'
          '<path d="M 380 1418 C 370 1380, 386 1350, 410 1350 C 434 1350, 448 1380, 438 1418 Z" fill="#b06a3a" stroke="#3a1a0a" stroke-width="3"/>'
          '<path d="M 392 1366 l 18 26 l 10 -20" stroke="#3a1a0a" stroke-width="3" fill="none"/>')
    return svg_render(s)


def door_svg(x0, y0, x1, y1, k):
    """a plank door hinged on its left edge; k 0 shut .. 1 swung wide open (towards the viewer, drawn as a narrowing leaf)"""
    w = (x1 - x0) * math.cos(min(1.0, max(0.0, k)) * math.pi * 0.47)
    bulge = 26 * math.sin(min(1.0, max(0.0, k)) * math.pi * 0.47)
    xe = x0 + w
    d = f"M {x0} {y0} L {xe:.1f} {y0 - bulge:.1f} L {xe:.1f} {y1 + bulge:.1f} L {x0} {y1} Z"
    planks = "".join(f'<path d="M {x0 + (xe - x0) * f:.1f} {y0 - bulge * f:.1f} L {x0 + (xe - x0) * f:.1f} {y1 + bulge * f:.1f}" stroke="#3a2214" stroke-width="3"/>'
                     for f in (0.2, 0.4, 0.6, 0.8))
    bars = "".join(f'<path d="M {x0} {y} L {xe:.1f} {y - bulge * (1 - (y - y0) / (y1 - y0)) + bulge * ((y - y0) / (y1 - y0)) * 1:.1f}" stroke="#4a2e18" stroke-width="16"/>'
                   for y in (y0 + 80, y1 - 110))
    ring = f'<circle cx="{x0 + (xe - x0) * 0.82:.1f}" cy="{(y0 + y1) / 2:.0f}" r="13" fill="none" stroke="#2a2a2a" stroke-width="5"/>' if w > 30 else ""
    return f'<path d="{d}" fill="#7a4e2c" stroke="#2a180e" stroke-width="4"/>' + planks + bars + ring


# ---------------------------------------------------------------- the dark forest
F_TREE = (790, 1010)                 # the huge old tree at the right (trunk x 790-1010) in forest_fg: a div can stand behind it
PATH = [(560, 1940), (520, 1640), (600, 1440), (560, 1300), (610, 1190), (590, 1110), (620, 1050)]
FOREST = {"dusk": dict(sky=("#22342f", "#46604f"), far=("#34493f", "#283c32"), mid=("#1a2620", "#121c16"), floor=("#2c3820", "#182212"),
                       bark=("#3e3024", "#221a12", "#5e4c38"), leaf=("#14281a", "#1c3622", "#2c5230"), moss="#4a6a30", ray="#f2dc98", fog="#8aa898"),
          "night": dict(sky=("#0e1a2a", "#2a4058"), far=("#1e2e3e", "#16242e"), mid=("#121c22", "#0c1418"), floor=("#18201c", "#0c120e"),
                        bark=("#22201e", "#121010", "#3a3a40"), leaf=("#0e1a14", "#14241a", "#1e3426"), moss="#2a3a2a", ray="#a8c0e8", fog="#4a6078")}


def path_at(u):
    """a point on the forest path, u 0 (bottom of the frame) .. 1 (far away), and a scale for a walker there"""
    seg = [math.dist(PATH[i], PATH[i + 1]) for i in range(len(PATH) - 1)]
    s_ = max(0.0, min(1.0, u)) * sum(seg)
    for i, l in enumerate(seg):
        if s_ <= l:
            f = s_ / l
            x, y = PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * f, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * f
            return x, y, max(0.04, (y - 1000) / 600 * 0.5)
        s_ -= l
    x, y = PATH[-1]
    return x, y, 0.04


def forest(pal="dusk"):
    P = FOREST[pal]
    r = random.Random(3301)
    s = ("<defs>" + FILTERS + lg("fs", [(0, P["sky"][0], 1), (1, P["sky"][1], 1)]) + lg("ff", [(0, P["floor"][0], 1), (1, P["floor"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#fs)"/>'
    if pal == "night":
        s += stars(3302, 60, 500) + '<circle cx="300" cy="420" r="40" fill="#f2eedc"/><circle cx="300" cy="420" r="140" fill="#c8d8ff" opacity="0.15" filter="url(#b40)"/>'
    # layers of trunks fading into the fog
    for layer, (col, n, w0, op) in enumerate(((P["far"][0], 18, 22, 0.6), (P["far"][1], 14, 36, 0.8), (P["mid"][0], 9, 60, 0.95))):
        for k in range(n):
            x = r.uniform(-40, 1120); w = w0 * r.uniform(0.7, 1.4); lean = r.uniform(-20, 20)
            s += f'<path d="M {x - w / 2:.0f} 1220 L {x - w * 0.4 + lean:.0f} -20 L {x + w * 0.4 + lean:.0f} -20 L {x + w / 2:.0f} 1220 Z" fill="{col}" opacity="{op}"/>'
            if layer == 2 and r.random() < 0.6:     # a crooked branch
                y = r.uniform(300, 800); sd = r.choice((-1, 1))
                s += f'<path d="M {x:.0f} {y:.0f} C {x + sd * 60:.0f} {y - 40:.0f}, {x + sd * 120:.0f} {y - 50:.0f}, {x + sd * 170:.0f} {y - 110:.0f}" stroke="{col}" stroke-width="{w * 0.25:.0f}" fill="none" stroke-linecap="round"/>'
        s += f'<rect x="0" y="0" width="{W}" height="1300" fill="{P["fog"]}" opacity="{0.16 - 0.04 * layer:.2f}"/>'
    # the canopy, hanging moss
    for col, k in ((P["leaf"][0], 1.0), (P["leaf"][1], 0.75), (P["leaf"][2], 0.45)):
        for j in range(22):
            cx = r.uniform(-120, 1200); cy = r.uniform(-100, 300)
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r.uniform(80, 160) * k:.0f}" fill="{col}"/>'
    for k in range(14):
        x = r.uniform(0, 1080); y = r.uniform(180, 420); L = r.uniform(120, 300)
        s += f'<path d="M {x:.0f} {y:.0f} C {x - 10:.0f} {y + L * 0.4:.0f}, {x + 12:.0f} {y + L * 0.7:.0f}, {x - 4:.0f} {y + L:.0f}" stroke="{P["moss"]}" stroke-width="{r.uniform(5, 10):.0f}" fill="none" opacity="0.6" stroke-linecap="round"/>'
    # the forest floor and the winding path
    s += f'<path d="M -40 1200 C 300 1180, 700 1190, 1120 1180 L 1120 1940 L -40 1940 Z" fill="url(#ff)"/>'
    d = ("M " + " L ".join(f"{x - 30 - 300 * max(0, (y - 1050)) / 890:.0f} {y}" for x, y in PATH) + " L " +
         " L ".join(f"{x + 30 + 300 * max(0, (y - 1050)) / 890:.0f} {y}" for x, y in PATH[::-1]) + " Z")
    s += f'<path d="{d}" fill="{P["bark"][2]}" opacity="0.75"/>'
    s += f'<path d="{d}" fill="{P["floor"][0]}" opacity="0.35"/>'
    for _ in range(60):
        x, y = PATH[r.randint(1, len(PATH) - 1)]
        ww = 30 + 300 * max(0, y - 1050) / 890
        s += f'<ellipse cx="{x + r.uniform(-ww, ww):.0f}" cy="{y + r.uniform(-30, 30):.0f}" rx="{3 + 10 * (y - 1000) / 900:.1f}" ry="{1.5 + 5 * (y - 1000) / 900:.1f}" fill="{P["floor"][1]}" opacity="0.7"/>'
    # roots crossing the path, mushrooms, ferns
    for k in range(6):
        y = r.uniform(1260, 1800); x0 = r.uniform(-50, 400); x1 = x0 + r.uniform(300, 600)
        s += f'<path d="M {x0:.0f} {y:.0f} C {x0 + 120:.0f} {y - 30:.0f}, {x1 - 120:.0f} {y + 26:.0f}, {x1:.0f} {y - 10:.0f}" stroke="{P["bark"][0]}" stroke-width="{8 + (y - 1200) / 40:.0f}" fill="none" stroke-linecap="round" opacity="0.85"/>'
    for k in range(10):
        x = r.choice((r.uniform(0, 300), r.uniform(800, 1080))); y = r.uniform(1240, 1700); m = 0.5 + (y - 1200) / 600
        col = r.choice(("#b8322a", "#c89a4a", "#d8c8a8"))
        s += (f'<rect x="{x - 4 * m:.0f}" y="{y - 26 * m:.0f}" width="{8 * m:.0f}" height="{26 * m:.0f}" fill="#e8dcc0"/>'
              f'<path d="M {x - 22 * m:.0f} {y - 22 * m:.0f} C {x - 20 * m:.0f} {y - 46 * m:.0f}, {x + 20 * m:.0f} {y - 46 * m:.0f}, {x + 22 * m:.0f} {y - 22 * m:.0f} Z" fill="{col}" stroke="#1a100a" stroke-width="2"/>')
        if col == "#b8322a":
            s += f'<circle cx="{x - 6 * m:.0f}" cy="{y - 34 * m:.0f}" r="{3 * m:.1f}" fill="#fff"/><circle cx="{x + 8 * m:.0f}" cy="{y - 30 * m:.0f}" r="{2.4 * m:.1f}" fill="#fff"/>'
    for k in range(12):
        x = r.choice((r.uniform(-20, 330), r.uniform(760, 1100))); y = r.uniform(1300, 1900); h = 50 + (y - 1250) * 0.3
        for j in range(7):
            a = math.radians(-160 + j * 23)
            s += (f'<path d="M {x:.0f} {y:.0f} Q {x + math.cos(a) * h * 0.6:.0f} {y + math.sin(a) * h * 0.9 - 20:.0f} {x + math.cos(a) * h:.0f} {y + math.sin(a) * h * 0.6:.0f}" '
                  f'stroke="{P["leaf"][1 + j % 2]}" stroke-width="{4 + h / 40:.1f}" fill="none" stroke-linecap="round"/>')
    # light shafts from the upper left, fog low on the ground
    for k, (xa, wa) in enumerate(((260, 70), (420, 50), (140, 40), (560, 90))):
        s += (f'<path d="M {xa:.0f} 150 L {xa + wa:.0f} 150 L {xa + 380 + wa * 2:.0f} 1500 L {xa + 380:.0f} 1500 Z" fill="{P["ray"]}" opacity="{0.08 + 0.03 * (k % 2):.2f}" '
              f'filter="url(#b20)"/>')
    s += f'<ellipse cx="540" cy="1230" rx="700" ry="70" fill="{P["fog"]}" opacity="0.25" filter="url(#b20)"/>'
    return svg_render(s)


def forest_fg(pal="dusk"):
    """the framing trunks of forest(): a gnarled trunk at the left edge, the huge old tree at the right (F_TREE) with its roots, ferns at the
    bottom corners; transparent elsewhere"""
    P = FOREST[pal]
    r = random.Random(3311)
    s = "<defs>" + FILTERS + lg("fb", [(0, P["bark"][1], 1), (0.4, P["bark"][0], 1), (0.8, P["bark"][2], 1), (1, P["bark"][0], 1)], vertical=False) + "</defs>"
    s += ('<path d="M -60 1940 L -60 -40 L 150 -40 C 140 300, 170 700, 150 1100 C 140 1400, 190 1700, 240 1940 Z" fill="url(#fb)" stroke="#120c08" stroke-width="5"/>'
          '<path d="M 150 1100 C 220 1180, 300 1200, 360 1260" stroke="' + P["bark"][0] + '" stroke-width="40" fill="none" stroke-linecap="round"/>')
    x0, x1 = F_TREE
    trunk = (f"M {x0 - 90} 1500 C {x0 - 20} 1460, {x0} 1400, {x0 + 10} 1300 C {x0 + 30} 1000, {x0 - 10} 600, {x0 + 30} 200 C {x0 + 40} 0, {x0 + 30} -40, {x0 + 20} -40 "
             f"L 1120 -40 L 1120 1520 C {x1 + 60} 1510, {x1} 1505, {(x0 + x1) / 2:.0f} 1500 C {x0 + 60} 1510, {x0 - 20} 1512, {x0 - 90} 1500 Z")
    s += f'<path d="{trunk}" fill="url(#fb)" stroke="#120c08" stroke-width="5"/>'
    for k in range(10):
        xx = x0 + 40 + k * 26 + r.uniform(-6, 6)
        s += (f'<path d="M {xx:.0f} {r.uniform(0, 150):.0f} C {xx + r.uniform(-30, 30):.0f} 500, {xx + r.uniform(-30, 30):.0f} 1000, {xx + r.uniform(-20, 20):.0f} {r.uniform(1300, 1460):.0f}" '
              f'stroke="{P["bark"][1]}" stroke-width="{r.uniform(4, 9):.1f}" fill="none" opacity="0.7"/>')
    s += (f'<ellipse cx="{x0 + 110}" cy="820" rx="30" ry="46" fill="{P["bark"][1]}" stroke="#120c08" stroke-width="4"/><ellipse cx="{x0 + 110}" cy="822" rx="15" ry="26" fill="#080504"/>')
    for k in range(8):
        yy = r.uniform(500, 1400); xx = x0 + r.uniform(0, 90)
        s += f'<ellipse cx="{xx:.0f}" cy="{yy:.0f}" rx="{r.uniform(14, 34):.0f}" ry="{r.uniform(30, 80):.0f}" fill="{P["moss"]}" opacity="0.5"/>'
    s += (f'<path d="M {x0 + 40} 1440 C {x0 - 60} 1450, {x0 - 140} 1490, {x0 - 200} 1560" stroke="{P["bark"][0]}" stroke-width="44" fill="none" stroke-linecap="round"/>'
          f'<path d="M {x0 + 120} 1460 C {x0 + 60} 1520, {x0 + 20} 1580, {x0 - 20} 1660" stroke="{P["bark"][0]}" stroke-width="36" fill="none" stroke-linecap="round"/>')
    for x, y, h in ((60, 1880, 260), (1010, 1900, 240), (220, 1940, 200)):
        for j in range(8):
            a = math.radians(-165 + j * 21)
            s += (f'<path d="M {x} {y} Q {x + math.cos(a) * h * 0.6:.0f} {y + math.sin(a) * h * 0.9 - 30:.0f} {x + math.cos(a) * h:.0f} {y + math.sin(a) * h * 0.6:.0f}" '
                  f'stroke="{P["leaf"][j % 3]}" stroke-width="{10 + h / 30:.0f}" fill="none" stroke-linecap="round"/>')
    return svg_render(s)
