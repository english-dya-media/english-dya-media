"""Painted backgrounds of Hasan Kachal (cache them as bgs.cached("hk_<name>", hbg.<name>)).
Part 1: hut(pal) (inside Hasan's tiny mud house: the clay oven (tanoor) at the left `TANOOR`, Hasan's mattress and cushion beside it `BED`, a high
window `WIN` with a beam of light, a niche with pots, onions hanging, the door `HUT_DOOR` at the right; the back wall's foot at `HUT_FLOOR` 1180;
seated people at floor y 1290-1360; pal day / cold (a frosty early morning, blue light, the oven's embers low) / dusk (a low orange sun)),
village(pal, door_open=False) (the lane outside the house in the morning: Hasan's house at the left with its door `V_DOOR` (closed, or an open
dark doorway for the scenes to swing a door in: `door_leaf`), the lane `lane_at(u)` running away to the right into the village and up to the
dark forest on the hill `V_FOREST`; people by the door at feet y ~1400, scale ~0.33), forest(pal) + forest_fg(pal) (the dark forest path: misty
trunks, the path winding from the bottom into the distance (`path_at(u)`), a huge old tree at the right `F_TREE` that is in the fg layer so a div
can stand behind it; people on the path at feet y 1300-1600; pal dusk / night).
Part 2: castle(pal) (the div's cave-castle from outside, the tower window `CASTLE_TOWER_WIN`, the path `castle_path_at(u)`, the plane tree
`CASTLE_TREE`; pal dusk / night) and cave_home(pal, zoom=None) (inside: the guest's ledge `LEDGE`, the tower door `TOWER_DOOR` up the stair, gold and
junk, torch brackets `TORCHES`; pal dusk / night / morning; zoom=(cx, cy, k) for sharp close views)."""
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


# ---------------------------------------------------------------- part 2: the div's cave-castle, outside and inside
CASTLE_GATE = (370, 590, 1240)       # the gate in the cave mouth: x0, x1, sill y (castle())
CASTLE_TOWER_WIN = (544, 352)        # the little lit window of the tower on the rock spire (where the girl is kept: parts 2-4)
CASTLE_TREE = (950, 1320)            # the great plane tree on the rise at the right (trunk foot; parts 3-4: the box in its roots)
CASTLE_PATH = [(150, 1940), (250, 1760), (400, 1640), (330, 1520), (420, 1430), (460, 1340), (480, 1262)]
CASTLE_MOON = (230, 560)
CASTLE = {"dusk": dict(sky=[(0, "#1c2450", 1), (0.32, "#4a3a6e", 1), (0.5, "#a85a6a", 1), (0.6, "#f0a070", 1)], far="#5a4a72", far2="#3e3658",
                       rock=("#4a3e4a", "#2c2430", "#6a5a66"), wall=("#7a6a62", "#4e4440"), forest=("#1e2a2a", "#141e1e"), ground="#2a2a26",
                       lit=1.0, moon=0.9),
          "night": dict(sky=[(0, "#060a1e", 1), (0.4, "#121c3e", 1), (0.6, "#2a3460", 1)], far="#202a48", far2="#18203a",
                        rock=("#262430", "#16141c", "#3a3a4e"), wall=("#4a4650", "#2c2a34"), forest=("#0e1418", "#080c10"), ground="#14161a",
                        lit=1.0, moon=1.0)}


def castle_path_at(u):
    """a point on the path up to the gate, u 0 (bottom left) .. 1 (the gate), and a scale for Hasan there (the div is ~2.3x)"""
    seg = [math.dist(CASTLE_PATH[i], CASTLE_PATH[i + 1]) for i in range(len(CASTLE_PATH) - 1)]
    s_ = max(0.0, min(1.0, u)) * sum(seg)
    for i, l in enumerate(seg):
        if s_ <= l:
            f = s_ / l
            x = CASTLE_PATH[i][0] + (CASTLE_PATH[i + 1][0] - CASTLE_PATH[i][0]) * f
            y = CASTLE_PATH[i][1] + (CASTLE_PATH[i + 1][1] - CASTLE_PATH[i][1]) * f
            return x, y, max(0.02, 0.022 + (y - 1262) / 680 * 0.2)
        s_ -= l
    x, y = CASTLE_PATH[-1]
    return x, y, 0.022


def _stones(seed, x0, y0, x1, y1, rows, col, dark, hi, sw=3):
    """a dry-stone wall: rows of rough blocks (for the div's crude castle)"""
    r = random.Random(seed); s = ""
    h = (y1 - y0) / rows
    for k in range(rows):
        x = x0 - r.uniform(0, 40); y = y0 + k * h
        while x < x1:
            w = r.uniform(46, 90)
            pts = [(x + r.uniform(0, 5), y + r.uniform(0, 5)), (x + w - r.uniform(0, 5), y + r.uniform(0, 5)),
                   (x + w - r.uniform(0, 6), y + h - r.uniform(0, 4)), (x + r.uniform(0, 6), y + h - r.uniform(0, 4))]
            d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
            s += f'<path d="{d}" fill="{r.choice((col, col, dark))}" stroke="#14100e" stroke-width="{sw}" stroke-linejoin="round"/>'
            s += f'<path d="M {pts[0][0] + 6:.0f} {pts[0][1] + 6:.0f} L {pts[1][0] - 8:.0f} {pts[1][1] + 6:.0f}" stroke="{hi}" stroke-width="3" opacity="0.35"/>'
            x += w
    return s


def plane_tree(x, y, h, seed=0, col="#2e4a2a", dark="#1e3220", hi="#4a6a36", bark="#8a7a64", bark_d="#5a4c3e"):
    """an old Persian plane tree (chenar): a thick pale trunk splitting into big limbs, a broad canopy of leaf clusters, roots spreading
    over the ground; base of the trunk at (x, y)"""
    r = random.Random(seed)
    s = ""
    for side, L in ((-1, 0.42), (1, 0.38), (-1, 0.22), (1, 0.26)):        # roots
        s += (f'<path d="M {x + side * h * 0.04:.0f} {y - h * 0.04:.0f} C {x + side * h * L * 0.4:.0f} {y - h * 0.02:.0f}, {x + side * h * L * 0.7:.0f} {y + h * 0.01:.0f}, '
              f'{x + side * h * L:.0f} {y + h * 0.03:.0f}" stroke="{bark_d}" stroke-width="{h * 0.035:.0f}" fill="none" stroke-linecap="round"/>')
    trunk = (f"M {x - h * 0.1:.0f} {y:.0f} C {x - h * 0.07:.0f} {y - h * 0.2:.0f}, {x - h * 0.08:.0f} {y - h * 0.36:.0f}, {x - h * 0.05:.0f} {y - h * 0.46:.0f} "
             f"L {x + h * 0.06:.0f} {y - h * 0.46:.0f} C {x + h * 0.08:.0f} {y - h * 0.34:.0f}, {x + h * 0.07:.0f} {y - h * 0.18:.0f}, {x + h * 0.11:.0f} {y:.0f} Z")
    s += f'<path d="{trunk}" fill="{bark}" stroke="#1a140e" stroke-width="4"/>'
    for k in range(9):                                                       # the plane's patchy bark
        px = x + r.uniform(-0.07, 0.07) * h; py = y - r.uniform(0.04, 0.44) * h
        s += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{h * r.uniform(0.012, 0.03):.0f}" ry="{h * r.uniform(0.02, 0.05):.0f}" fill="{r.choice((bark_d, "#b8aa90", "#6a6a52"))}" opacity="0.6"/>'
    for side, ang, L in ((-1, 0.9, 0.34), (1, 0.8, 0.32), (-1, 0.35, 0.3), (1, 0.3, 0.28)):     # the great limbs
        x0, y0 = x + side * h * 0.03, y - h * 0.44
        x1, y1 = x0 + side * math.sin(ang) * h * L, y0 - math.cos(ang) * h * L
        s += f'<path d="M {x0:.0f} {y0:.0f} Q {(x0 + x1) / 2 - side * h * 0.03:.0f} {(y0 + y1) / 2:.0f} {x1:.0f} {y1:.0f}" stroke="{bark}" stroke-width="{h * 0.045:.0f}" fill="none" stroke-linecap="round"/>'
    for col_, n, k in ((dark, 16, 1.0), (col, 18, 0.85), (hi, 9, 0.6)):        # the canopy
        for j in range(n):
            cx = x + r.uniform(-0.5, 0.5) * h; cy = y - h * 0.82 + r.uniform(-0.2, 0.18) * h - (0.06 * h if col_ == hi else 0)
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{h * r.uniform(0.09, 0.15) * k:.0f}" fill="{col_}"/>'
    return s


def castle(pal="dusk"):
    """the div's castle: a cave mouth in a dark mountain walled up with rough stones, two squat towers by the gate (`CASTLE_GATE`), a rock
    spire above with a little round tower and one lit window (`CASTLE_TOWER_WIN`), the path winding up from the bottom left
    (`castle_path_at(u)`), dark pines below, the great plane tree on a rise at the right (`CASTLE_TREE`); pal dusk / night"""
    P = CASTLE[pal]
    r = random.Random(3401)
    s = "<defs>" + FILTERS + lg("cks", P["sky"]) + lg("ckr", [(0, P["rock"][2], 1), (0.5, P["rock"][0], 1), (1, P["rock"][1], 1)], vertical=False) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#cks)"/>' + stars(3402, 70, 760)
    mx, my = CASTLE_MOON
    s += (f'<circle cx="{mx}" cy="{my}" r="190" fill="#f8f0dc" opacity="{0.12 * P["moon"]:.2f}" filter="url(#b40)"/>'
          f'<circle cx="{mx}" cy="{my}" r="62" fill="#fbf4e0" opacity="{0.95 * P["moon"]:.2f}"/>'
          f'<circle cx="{mx - 16}" cy="{my - 10}" r="12" fill="#e8dcc0" opacity="0.6"/><circle cx="{mx + 18}" cy="{my + 16}" r="8" fill="#e8dcc0" opacity="0.5"/>')
    if pal == "dusk":
        s += clouds(W, 3403, [760, 840, 900], "#e88a7a", "#ffd0a8", 0.5)
    s += f'<path d="{ridge(W, 1080, 220, 3404, rough=0.5)}" fill="{P["far"]}"/>'
    s += f'<path d="{ridge(W, 1160, 160, 3405, rough=0.4)}" fill="{P["far2"]}"/>'
    # the div's mountain: a dark massif, a rock spire above the cave
    m = ("M 120 1300 C 160 1100, 230 980, 300 900 C 340 820, 390 760, 450 720 L 520 470 L 560 300 L 600 280 L 640 300 L 670 470 "
         "C 720 620, 800 700, 880 760 C 960 820, 1040 880, 1120 920 L 1120 1300 Z")
    s += '<g transform="translate(-60,0)">'
    s += f'<path d="{m}" fill="url(#ckr)" stroke="#120e12" stroke-width="5"/>'
    for k in range(30):                                                       # cracks and ledges in the rock
        x = r.uniform(180, 1080); y = r.uniform(480, 1200)
        if not (300 < x < 900 and y > 560):
            if not (530 < x < 660):
                continue
        L = r.uniform(30, 110); a = r.uniform(-0.5, 0.5)
        s += f'<path d="M {x:.0f} {y:.0f} q {L * 0.5:.0f} {L * a:.0f} {L:.0f} {L * a * 0.3:.0f}" stroke="#120e12" stroke-width="{r.uniform(2, 4):.1f}" fill="none" opacity="0.6"/>'
        s += f'<path d="M {x:.0f} {y + 4:.0f} q {L * 0.5:.0f} {L * a:.0f} {L:.0f} {L * a * 0.3:.0f}" stroke="{P["rock"][2]}" stroke-width="2" fill="none" opacity="0.4"/>'
    s += f'<path d="M 560 300 L 600 280 L 640 300 L 670 470 L 640 470 C 620 400, 600 360, 590 300 Z" fill="#f0b090" opacity="{0.18 if pal == "dusk" else 0.08}"/>'
    # the little round tower on the spire, its lit window
    tx, ty = CASTLE_TOWER_WIN[0] + 60, CASTLE_TOWER_WIN[1]
    s += (f'<path d="M {tx - 46} 430 L {tx - 40} 300 L {tx + 40} 300 L {tx + 46} 430 Z" fill="{P["wall"][0]}" stroke="#14100e" stroke-width="4"/>'
          f'<path d="M {tx - 40} 300 L {tx + 40} 300 L {tx + 40} 430 L {tx + 12} 430 L {tx + 12} 300 Z" fill="{P["wall"][1]}" opacity="0.6"/>'
          f'<path d="M {tx - 58} 302 L {tx} 230 L {tx + 58} 302 Z" fill="#3a2a2a" stroke="#14100e" stroke-width="4"/>'
          f'<path d="M {tx} 230 L {tx} 205" stroke="#14100e" stroke-width="4"/><path d="M {tx} 206 L {tx + 26} 214 L {tx} 222 Z" fill="#8a2a2a"/>'
          f'<circle cx="{tx}" cy="{ty}" r="60" fill="#ffc060" opacity="{0.35 * P["lit"]:.2f}" filter="url(#b20)"/>'
          f'<path d="M {tx - 13} {ty + 22} L {tx - 13} {ty - 8} C {tx - 13} {ty - 26}, {tx + 13} {ty - 26}, {tx + 13} {ty - 8} L {tx + 13} {ty + 22} Z" fill="#ffd27a" stroke="#14100e" stroke-width="3"/>'
          f'<path d="M {tx} {ty - 20} L {tx} {ty + 22} M {tx - 13} {ty + 2} L {tx + 13} {ty + 2}" stroke="#3a2010" stroke-width="3"/>')
    # the walled cave mouth: a wall of rough stones across it, two squat towers, the gate
    gx0, gx1, gy = CASTLE_GATE[0] + 60, CASTLE_GATE[1] + 60, CASTLE_GATE[2]
    s += f'<path d="M 300 {gy + 20} C 310 1000, 400 880, 540 870 C 680 880, 770 1000, 780 {gy + 20} Z" fill="#0c0a0e"/>'
    s += _stones(3406, 300, 960, 780, gy + 10, 7, P["wall"][0], P["wall"][1], "#d8c0a8")
    for x0_, x1_ in ((270, 400), (680, 810)):                                 # the towers
        s += f'<path d="M {x0_} {gy + 20} L {x0_ + 8} 880 L {x1_ - 8} 880 L {x1_} {gy + 20} Z" fill="{P["wall"][0]}"/>'
        s += _stones(3407 + x0_, x0_ + 4, 880, x1_ - 4, gy + 20, 9, P["wall"][0], P["wall"][1], "#d8c0a8")
        for k in range(3):                                                    # merlons
            mxx = x0_ + 8 + k * (x1_ - x0_ - 16) / 2.6
            s += f'<rect x="{mxx:.0f}" y="846" width="{(x1_ - x0_) / 4.2:.0f}" height="38" fill="{P["wall"][0]}" stroke="#14100e" stroke-width="3"/>'
        s += f'<path d="M {(x0_ + x1_) / 2 - 8:.0f} 990 L {(x0_ + x1_) / 2 - 8:.0f} 950 C {(x0_ + x1_) / 2 - 8:.0f} 936, {(x0_ + x1_) / 2 + 8:.0f} 936, {(x0_ + x1_) / 2 + 8:.0f} 950 L {(x0_ + x1_) / 2 + 8:.0f} 990 Z" fill="#ffb050" opacity="{0.8 * P["lit"]:.2f}" stroke="#14100e" stroke-width="2"/>'
    s += f'<path d="M 400 940 L 680 940 L 680 962 L 400 962 Z" fill="{P["wall"][1]}" stroke="#14100e" stroke-width="3"/>'
    # the gate: big planks, iron bands and studs, a warm crack of light below
    s += (f'<path d="M {gx0} {gy} L {gx0} 1050 C {gx0} 960, {gx1} 960, {gx1} 1050 L {gx1} {gy} Z" fill="#4a3020" stroke="#14100e" stroke-width="5"/>'
          + "".join(f'<path d="M {x} 980 L {x} {gy}" stroke="#2a1a10" stroke-width="4"/>' for x in range(gx0 + 36, gx1, 36)) +
          "".join(f'<rect x="{gx0}" y="{y}" width="{gx1 - gx0}" height="16" fill="#2a2a2e" stroke="#0e0e10" stroke-width="2"/>' for y in (1040, 1160)) +
          "".join(f'<circle cx="{x}" cy="{y + 8}" r="4" fill="#8a8a90"/>' for y in (1040, 1160) for x in range(gx0 + 16, gx1, 34)) +
          f'<rect x="{gx0 + 4}" y="{gy - 6}" width="{gx1 - gx0 - 8}" height="6" fill="#ffb050" opacity="{0.7 * P["lit"]:.2f}"/>'
          f'<circle cx="{(gx0 + gx1) / 2:.0f}" cy="1110" r="16" fill="none" stroke="#1a1a1c" stroke-width="6"/>')
    for x in (gx0 - 34, gx1 + 34):                                           # torches by the gate
        s += (f'<path d="M {x} 1090 L {x} 1030" stroke="#2a1a10" stroke-width="10"/>'
              f'<path d="M {x - 12} 1032 C {x - 14} 1000, {x - 4} 986, {x} 966 C {x + 6} 988, {x + 14} 1000, {x + 12} 1032 Z" fill="#ffb040" opacity="{P["lit"]:.2f}"/>'
              f'<circle cx="{x}" cy="1010" r="70" fill="#ff9a40" opacity="{0.28 * P["lit"]:.2f}" filter="url(#b20)"/>')
    # odds and ends of the div's junk heaped by the wall: pots, a broken wheel, a cauldron
    s += (f'<ellipse cx="760" cy="{gy + 10}" rx="44" ry="30" fill="#6a4a2a" stroke="#14100e" stroke-width="3"/>'
          f'<circle cx="250" cy="{gy - 10}" r="40" fill="none" stroke="#5a3a20" stroke-width="10"/><path d="M 250 {gy - 50} L 250 {gy + 30} M 210 {gy - 10} L 290 {gy - 10}" stroke="#5a3a20" stroke-width="6"/>'
          f'<path d="M 790 {gy + 20} C 790 {gy - 20}, 860 {gy - 20}, 860 {gy + 20} Z" fill="#2a2a2e" stroke="#14100e" stroke-width="3"/>')
    s += '</g>'
    # the ground, the path to the gate, the forest below, the plane tree on its rise
    s += f'<path d="M -40 1250 C 200 1230, 700 1230, 1120 1240 L 1120 1940 L -40 1940 Z" fill="{P["ground"]}"/>'
    s += f'<path d="M 720 1330 C 800 1280, 980 1262, 1120 1280 L 1120 1400 L 720 1400 Z" fill="{P["ground"]}" stroke="#0c0c0a" stroke-width="3"/>'
    s += plane_tree(CASTLE_TREE[0], CASTLE_TREE[1], 560, 3408, col=P["forest"][0] if pal == "night" else "#2a3e2a",
                    dark=P["forest"][1] if pal == "night" else "#1a2a1c", hi="#3e5a34" if pal == "dusk" else "#22302a",
                    bark="#8a7a68" if pal == "dusk" else "#4a4440", bark_d="#5a4c3e" if pal == "dusk" else "#2e2a28")
    d = ("M " + " L ".join(f"{x - 14 - 120 * (y - 1262) / 680:.0f} {y}" for x, y in CASTLE_PATH) + " L " +
         " L ".join(f"{x + 14 + 120 * (y - 1262) / 680:.0f} {y}" for x, y in CASTLE_PATH[::-1]) + " Z")
    s += f'<path d="{d}" fill="#5a4c40" opacity="{0.9 if pal == "dusk" else 0.6}"/>'
    for k in range(40):
        u = r.uniform(0, 1); x, y = CASTLE_PATH[int(u * (len(CASTLE_PATH) - 1))]
        ww = 14 + 110 * (y - 1262) / 680
        s += f'<ellipse cx="{x + r.uniform(-ww, ww):.0f}" cy="{y + r.uniform(-14, 14):.0f}" rx="{2 + 6 * (y - 1262) / 680:.1f}" ry="{1 + 3 * (y - 1262) / 680:.1f}" fill="#2a2420" opacity="0.6"/>'
    for k in range(34):                                                       # pines on both sides of the path, darker in front
        side = r.choice((-1, 1))
        y = r.uniform(1300, 1940); x = (r.uniform(-40, 260) if side < 0 else r.uniform(640, 1120))
        h = 160 + (y - 1300) * 0.55
        s += pine(x, y, h, P["forest"][0], P["forest"][1], "#0e0a08")
    s += f'<rect x="0" y="1230" width="{W}" height="120" fill="{P["far"]}" opacity="0.25" filter="url(#b20)"/>'
    return svg_render(s)


# the cave inside
CAVE_FLOOR = 1262                    # the back wall's foot
LEDGE = (30, 610, 1000)              # the stone ledge carved in the left wall where the guest sleeps: x0, x1, top (its front edge)
TOWER_DOOR = (418, 330, 548, 520)    # the little door at the top of the stair (to the tower): x0, y0, x1, y1
STAIR = [(1060, 1262), (548, 520)]   # the stair along the back wall, from its foot at the right up to the door's landing
ROOF_HOLE = (760, 120, 920, 300)     # the crack in the roof: the moon at night, a beam of daylight in the morning
TORCHES = [(150, 610), (980, 760)]   # wall torches (brackets in the picture; the scenes draw the flames: torch_flame)
CAVE = {"dusk": dict(wall=("#6e5848", "#3e3028"), hi="#9a7c62", dk="#241a14", floor=("#5e4a3a", "#3a2c22"), torch=1.0, sky="#f0a070",
                     beam=None, tint=None),
        "night": dict(wall=("#3c3644", "#1e1a26"), hi="#5e5872", dk="#100e14", floor=("#302a34", "#1a161e"), torch=0.0, sky="#22325a",
                      beam=("#a8c4ff", 0.13), tint=("#1a2650", 0.2)),
        "morning": dict(wall=("#7a6656", "#4a3c32"), hi="#a89078", dk="#2a2018", floor=("#6a5644", "#463828"), torch=0.0, sky="#d8ecff",
                        beam=("#fff2cc", 0.24), tint=None)}


def _treasure(seed, x0, x1, base, h, glint=1.0):
    """a heap of gold coins and treasure with glints"""
    r = random.Random(seed); s = ""
    xm = (x0 + x1) / 2
    s += f'<path d="M {x0} {base} C {x0 + (xm - x0) * 0.4:.0f} {base - h * 0.7:.0f}, {xm - 40:.0f} {base - h:.0f}, {xm:.0f} {base - h:.0f} C {xm + 40:.0f} {base - h:.0f}, {x1 - (x1 - xm) * 0.4:.0f} {base - h * 0.7:.0f}, {x1} {base} Z" fill="#c8901e" stroke="#3a2408" stroke-width="4"/>'
    s += f'<path d="M {x0 + 30} {base - 8} C {x0 + (xm - x0) * 0.5:.0f} {base - h * 0.6:.0f}, {xm - 30:.0f} {base - h * 0.86:.0f}, {xm:.0f} {base - h * 0.9:.0f}" stroke="#f0c850" stroke-width="10" fill="none" opacity="0.7"/>'
    for k in range(int((x1 - x0) / 7)):
        u = r.uniform(0, 1); x = x0 + (x1 - x0) * u
        top = base - h * (1 - abs(2 * u - 1) ** 1.6)
        y = r.uniform(top + 6, base - 4)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(7, 12):.0f}" ry="{r.uniform(3, 5):.0f}" fill="{r.choice(("#f0c040", "#e0a828", "#ffd860", "#b88018"))}" stroke="#5a3a08" stroke-width="1.5"/>'
    for k in range(int(8 * glint)):
        u = r.uniform(0.1, 0.9); x = x0 + (x1 - x0) * u; y = base - h * (1 - abs(2 * u - 1) ** 1.6) * r.uniform(0.3, 0.95)
        L = r.uniform(8, 16)
        s += f'<path d="M {x - L:.0f} {y:.0f} L {x + L:.0f} {y:.0f} M {x:.0f} {y - L:.0f} L {x:.0f} {y + L:.0f}" stroke="#fff6c8" stroke-width="3" stroke-linecap="round" opacity="0.9"/>'
    return s


def cave_home(pal="dusk", zoom=None):
    """zoom=(cx, cy, k): the same picture rendered sharp at k times, centred on (cx, cy) (a world point x maps to (x - cx) * k + W / 2).
    Inside the div's cave-castle: rough rock walls, the stone ledge in the left wall where the guest sleeps (`LEDGE`, its top at y 1000:
    the scenes draw the bed on it), the stair up the back wall to the tower door (`TOWER_DOOR`, a thread of light under it), heaps of gold,
    copper pots and junk under the stair, a crack in the roof (`ROOF_HOLE`), torch brackets (`TORCHES`), the floor from `CAVE_FLOOR` 1262 with a
    big bearskin rug; pal dusk (torches lit, warm) / night (dark, moonlight from the roof) / morning (a beam of daylight)"""
    P = CAVE[pal]
    r = random.Random(3501)
    s = ("<defs>" + FILTERS + lg("chw", [(0, P["wall"][1], 1), (0.45, P["wall"][0], 1), (1, P["wall"][1], 1)], vertical=False) +
         lg("chf", [(0, P["floor"][0], 1), (1, P["floor"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#chw)"/>'
    # big rough blocks of rock in the walls, cracks, strata
    for k in range(70):
        x = r.uniform(-40, 1100); y = r.uniform(80, CAVE_FLOOR); rx = r.uniform(40, 130); ry = r.uniform(30, 90)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{r.choice((P["hi"], P["dk"], P["wall"][1]))}" opacity="{r.uniform(0.08, 0.22):.2f}"/>'
    for k in range(40):
        x = r.uniform(-20, 1100); y = r.uniform(120, CAVE_FLOOR - 20); L = r.uniform(40, 150); a = r.uniform(-0.5, 0.5)
        s += f'<path d="M {x:.0f} {y:.0f} q {L * 0.5:.0f} {L * a:.0f} {L:.0f} {L * a * 0.3:.0f}" stroke="{P["dk"]}" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.7"/>'
        s += f'<path d="M {x:.0f} {y + 4:.0f} q {L * 0.5:.0f} {L * a:.0f} {L:.0f} {L * a * 0.3:.0f}" stroke="{P["hi"]}" stroke-width="2" fill="none" opacity="0.35"/>'
    # the roof: dark, uneven, hanging rocks, the crack with the sky
    hx0, hy0, hx1, hy1 = ROOF_HOLE
    roof = "M -20 -20 L 1100 -20 L 1100 300 " + " ".join(f"L {x} {y:.0f}" for x, y in
                                                       ((1000, 250), (930, 320), (880, 260), (800, 330), (720, 240), (640, 300), (560, 220), (470, 280),
                                                        (380, 200), (300, 270), (210, 190), (120, 260), (40, 200), (-20, 240))) + " Z"
    s += f'<path d="{roof}" fill="{P["dk"]}" opacity="0.85"/>'
    s += (f'<path d="M {hx0} {hy0 + 60} C {hx0 + 30} {hy0}, {hx1 - 40} {hy0 - 10}, {hx1} {hy0 + 40} C {hx1 - 30} {hy1 - 60}, {hx0 + 50} {hy1 - 40}, {hx0} {hy0 + 60} Z" '
          f'fill="{P["sky"]}" stroke="#0a080c" stroke-width="5"/>')
    if pal == "night":
        s += f'<circle cx="{hx0 + 90}" cy="{hy0 + 60}" r="18" fill="#f6f0dc"/>' + "".join(
            f'<circle cx="{hx0 + 20 + 30 * k}" cy="{hy0 + 30 + 14 * (k % 2)}" r="1.6" fill="#fff"/>' for k in range(4))
    for x, y, w_ in ((80, 250, 120), (300, 280, 90), (640, 310, 110), (1010, 270, 100), (470, 290, 70)):      # stalactites
        s += f'<path d="M {x - w_ / 2} {y - 20} L {x + w_ / 2} {y - 20} L {x + w_ * 0.1:.0f} {y + w_ * 0.9:.0f} Z" fill="{P["dk"]}" opacity="0.9"/>'
        s += f'<path d="M {x - w_ * 0.2:.0f} {y - 10} L {x + w_ * 0.05:.0f} {y + w_ * 0.8:.0f}" stroke="{P["hi"]}" stroke-width="3" opacity="0.3"/>'
    # the stair along the back wall up to the tower door, with its landing
    (sx0, sy0), (sx1, sy1) = STAIR
    n = 14
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        xa, ya = sx0 + (sx1 - sx0) * u0, sy0 + (sy1 - sy0) * u0
        xb, yb = sx0 + (sx1 - sx0) * u1, sy0 + (sy1 - sy0) * u1
        s += (f'<path d="M {xa:.0f} {ya:.0f} L {xa:.0f} {yb:.0f} L {xb:.0f} {yb:.0f} L {xb:.0f} {yb + 20:.0f} L {xa + 6:.0f} {ya + 20:.0f} Z" fill="{P["hi"]}" opacity="0.55"/>'
              f'<path d="M {xa:.0f} {yb:.0f} L {xb:.0f} {yb:.0f}" stroke="#0e0a08" stroke-width="3"/>'
              f'<path d="M {xa:.0f} {ya:.0f} L {xa:.0f} {yb:.0f}" stroke="#0e0a08" stroke-width="3"/>')
    s += f'<path d="M {sx0} {sy0 + 6} L {sx1} {sy1 + 30} L {sx1} {sy1 + 70} L {sx0} {sy0 + 60} Z" fill="{P["dk"]}" opacity="0.5"/>'
    s += f'<path d="M {sx1 - 150} {sy1} L {sx1 + 40} {sy1} L {sx1 + 40} {sy1 + 26} L {sx1 - 150} {sy1 + 26} Z" fill="{P["hi"]}" opacity="0.6" stroke="#0e0a08" stroke-width="3"/>'
    dx0, dy0, dx1, dy1 = TOWER_DOOR
    s += (f'<path d="M {dx0 - 16} {dy1} L {dx0 - 16} {dy0 + 50} C {dx0 - 16} {dy0 - 26}, {dx1 + 16} {dy0 - 26}, {dx1 + 16} {dy0 + 50} L {dx1 + 16} {dy1} Z" fill="{P["dk"]}"/>'
          f'<path d="M {dx0} {dy1} L {dx0} {dy0 + 50} C {dx0} {dy0 - 6}, {dx1} {dy0 - 6}, {dx1} {dy0 + 50} L {dx1} {dy1} Z" fill="#5a3a22" stroke="#140c08" stroke-width="4"/>'
          + "".join(f'<path d="M {x} {dy0 + 20} L {x} {dy1}" stroke="#2a180e" stroke-width="3"/>' for x in range(dx0 + 26, dx1, 26)) +
          "".join(f'<rect x="{dx0}" y="{y}" width="{dx1 - dx0}" height="12" fill="#2a2a2e"/>' for y in (dy0 + 60, dy1 - 50)) +
          f'<rect x="{dx0 + 46}" y="{dy0 + 20}" width="38" height="26" fill="#140c08" stroke="#2a2a2e" stroke-width="3"/>'
          f'<path d="M {dx0 + 58} {dy0 + 20} L {dx0 + 58} {dy0 + 46} M {dx0 + 72} {dy0 + 20} L {dx0 + 72} {dy0 + 46}" stroke="#4a4a50" stroke-width="3"/>'
          f'<rect x="{dx0 + 4}" y="{dy1 - 6}" width="{dx1 - dx0 - 8}" height="6" fill="#ffc870" opacity="0.85"/>'
          f'<ellipse cx="{(dx0 + dx1) / 2:.0f}" cy="{dy1 + 4}" rx="90" ry="16" fill="#ffc870" opacity="0.25" filter="url(#b12)"/>'
          f'<rect x="{dx0 + 50}" y="{dy0 + 24}" width="30" height="18" fill="#ffc870" opacity="0.5"/>')
    # torch brackets on the walls
    for x, y in TORCHES:
        s += (f'<path d="M {x - 22} {y + 60} L {x + 22} {y + 60} L {x + 8} {y + 90} L {x - 8} {y + 90} Z" fill="#2a2a2e" stroke="#0e0e10" stroke-width="3"/>'
              f'<path d="M {x - 10} {y} L {x - 8} {y + 70} L {x + 8} {y + 70} L {x + 10} {y} Z" fill="#4a3020" stroke="#140c08" stroke-width="3"/>'
              f'<ellipse cx="{x}" cy="{y}" rx="14" ry="6" fill="#1a1010"/>')
        if P["torch"]:
            s += f'<circle cx="{x}" cy="{y - 40}" r="200" fill="#ff9a40" opacity="{0.16 * P["torch"]:.2f}" filter="url(#b40)"/>'
    # the guest's ledge carved in the left wall: an arched niche above a stone shelf
    lx0, lx1, ly = LEDGE
    s += (f'<path d="M {lx0 - 40} {ly - 40} L {lx0 - 40} 720 C {lx0 + 60} 600, {lx1 - 60} 600, {lx1 + 10} 720 L {lx1 + 10} {ly - 40} Z" fill="{P["dk"]}" opacity="0.75"/>'
          f'<path d="M {lx0 - 40} 720 C {lx0 + 60} 600, {lx1 - 60} 600, {lx1 + 10} 720" stroke="{P["hi"]}" stroke-width="6" fill="none" opacity="0.4"/>'
          f'<path d="M {lx0 - 40} {ly - 46} L {lx1 + 10} {ly - 46} L {lx1 + 30} {ly} L {lx0 - 40} {ly} Z" fill="{P["hi"]}" stroke="#0e0a08" stroke-width="4"/>'
          f'<path d="M {lx0 - 40} {ly} L {lx1 + 30} {ly} L {lx1 + 40} {CAVE_FLOOR + 40} L {lx0 - 40} {CAVE_FLOOR + 40} Z" fill="{P["wall"][0]}" stroke="#0e0a08" stroke-width="4"/>'
          f'<path d="M {lx0 - 40} {ly + 4} L {lx1 + 30} {ly + 4}" stroke="{P["hi"]}" stroke-width="6" opacity="0.5"/>'
          f'<path d="M {lx0 - 40} {ly + 10} L {lx1 + 32} {ly + 10} L {lx1 + 34} {ly + 60} L {lx0 - 40} {ly + 60} Z" fill="#000" opacity="0.22"/>')
    s += _stones(3502, lx0 - 40, ly + 60, lx1 + 36, CAVE_FLOOR + 40, 5, P["wall"][0], P["wall"][1], P["hi"], sw=3)
    # under the stair: copper pots, a cauldron, a heap of gold, a chest, a broken wheel, a shield, a boot, an old lute
    s += _treasure(3503, 640, 1000, CAVE_FLOOR + 4, 170, glint=1.0 if pal != "night" else 0.5)
    s += (f'<path d="M 960 {CAVE_FLOOR + 6} L 960 1150 L 1080 1150 L 1080 {CAVE_FLOOR + 6} Z" fill="#6a4426" stroke="#140c08" stroke-width="4"/>'
          f'<path d="M 950 1150 C 960 1100, 1080 1100, 1090 1150 Z" fill="#7a5030" stroke="#140c08" stroke-width="4"/>'
          f'<path d="M 960 1196 L 1080 1196" stroke="#c8a040" stroke-width="8"/>'
          f'<path d="M 990 1140 C 1000 1110, 1030 1110, 1040 1140" stroke="#f0d060" stroke-width="5" fill="none"/>'
          f'<circle cx="1010" cy="1130" r="7" fill="#d0303a"/><circle cx="1036" cy="1126" r="6" fill="#2a8ad0"/>')
    s += (f'<circle cx="700" cy="1120" r="80" fill="none" stroke="#5a3a20" stroke-width="16"/><circle cx="700" cy="1120" r="14" fill="#5a3a20"/>'
          + "".join(f'<path d="M 700 1120 L {700 + 78 * math.cos(a):.0f} {1120 + 78 * math.sin(a):.0f}" stroke="#5a3a20" stroke-width="9"/>' for a in (0.3, 1.2, 2.0, 2.9, 3.9, 4.7, 5.6)) +
          f'<path d="M 700 1040 L 700 1200" stroke="#000" stroke-width="0"/>')
    s += (f'<ellipse cx="870" cy="980" rx="64" ry="78" fill="#7a6a5a" stroke="#140c08" stroke-width="5"/><ellipse cx="870" cy="980" rx="40" ry="50" fill="#5a4a3a" stroke="#140c08" stroke-width="3"/>'
          f'<circle cx="870" cy="980" r="12" fill="#a89070"/>')
    for x, y, rx, col in ((780, 1236, 46, "#b8622a"), (840, 1250, 36, "#a85a2a"), (612, 1246, 30, "#9a6a3a")):    # copper pots
        s += (f'<path d="M {x - rx} {y - rx * 0.4:.0f} C {x - rx * 1.1:.0f} {y + rx * 0.5:.0f}, {x + rx * 1.1:.0f} {y + rx * 0.5:.0f}, {x + rx} {y - rx * 0.4:.0f} Z" fill="{col}" stroke="#140c08" stroke-width="3"/>'
              f'<ellipse cx="{x}" cy="{y - rx * 0.4:.0f}" rx="{rx}" ry="{rx * 0.22:.0f}" fill="#3a2010" stroke="#140c08" stroke-width="3"/>'
              f'<path d="M {x - rx * 0.6:.0f} {y - rx * 0.1:.0f} C {x - rx * 0.4:.0f} {y + rx * 0.2:.0f}, {x:.0f} {y + rx * 0.25:.0f}, {x + rx * 0.2:.0f} {y + rx * 0.2:.0f}" stroke="#f0a060" stroke-width="4" fill="none" opacity="0.6"/>')
    s += ('<path d="M 1000 1060 C 990 980, 1030 940, 1060 930 L 1074 940 C 1050 960, 1030 990, 1036 1060 Z" fill="#8a5a2a" stroke="#140c08" stroke-width="3"/>'
          '<ellipse cx="1012" cy="1076" rx="38" ry="30" fill="#a8743a" stroke="#140c08" stroke-width="3"/><circle cx="1012" cy="1076" r="9" fill="#140c08"/>')
    # the floor, a bearskin rug, straw and odd bones of junk
    s += f'<path d="M -20 {CAVE_FLOOR} C 300 {CAVE_FLOOR - 6}, 800 {CAVE_FLOOR - 6}, 1100 {CAVE_FLOOR} L 1100 1940 L -20 1940 Z" fill="url(#chf)"/>'
    s += f'<path d="M -20 {CAVE_FLOOR} C 300 {CAVE_FLOOR - 6}, 800 {CAVE_FLOOR - 6}, 1100 {CAVE_FLOOR}" stroke="#0e0a08" stroke-width="4" fill="none"/>'
    s += f'<rect x="0" y="{CAVE_FLOOR}" width="{W}" height="30" fill="#000" opacity="0.2"/>'
    for k in range(60):
        x = r.uniform(0, 1080); y = r.uniform(CAVE_FLOOR + 40, 1900)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(10, 50):.0f}" ry="{r.uniform(4, 12):.0f}" fill="{P["dk"]}" opacity="0.18"/>'
    for k in range(50):
        x = r.uniform(0, 1080); y = r.uniform(CAVE_FLOOR + 30, 1900); a = r.uniform(0, 3.14); L = r.uniform(14, 30)
        s += f'<path d="M {x:.0f} {y:.0f} l {L * math.cos(a):.0f} {L * math.sin(a) * 0.4:.0f}" stroke="#d8b860" stroke-width="3" opacity="0.4"/>'
    hide = ("M 400 1560 C 380 1500, 440 1470, 520 1474 C 580 1452, 680 1452, 740 1476 C 810 1470, 860 1500, 842 1560 "
            "C 870 1620, 852 1690, 800 1706 C 740 1750, 500 1756, 440 1708 C 384 1690, 370 1620, 400 1560 Z")
    for lx, ly_, ax, ay in ((440, 1500, -90, -50), (800, 1500, 90, -50), (440, 1700, -100, 40), (800, 1700, 100, 40)):    # the legs and paws
        s += (f'<path d="M {lx} {ly_} C {lx + ax * 0.4:.0f} {ly_ + ay * 0.2:.0f}, {lx + ax * 0.8:.0f} {ly_ + ay * 0.6:.0f}, {lx + ax} {ly_ + ay}" stroke="#4a2e1a" stroke-width="44" fill="none" stroke-linecap="round"/>'
              f'<path d="M {lx} {ly_} C {lx + ax * 0.4:.0f} {ly_ + ay * 0.2:.0f}, {lx + ax * 0.8:.0f} {ly_ + ay * 0.6:.0f}, {lx + ax} {ly_ + ay}" stroke="#6a4428" stroke-width="30" fill="none" stroke-linecap="round"/>')
    s += f'<path d="{hide}" fill="#6a4428" stroke="#140c08" stroke-width="5"/>'
    s += '<path d="M 470 1560 C 560 1530, 680 1530, 770 1560 C 790 1620, 770 1670, 720 1680 C 640 1700, 560 1700, 500 1680 C 460 1660, 450 1610, 470 1560 Z" fill="#8a5c34" opacity="0.6"/>'
    s += ('<path d="M 590 1474 C 570 1430, 590 1396, 620 1392 C 650 1396, 670 1430, 650 1474 Z" fill="#6a4428" stroke="#140c08" stroke-width="4"/>'
          '<circle cx="606" cy="1430" r="5" fill="#140c08"/><circle cx="634" cy="1430" r="5" fill="#140c08"/><ellipse cx="620" cy="1452" rx="9" ry="6" fill="#140c08"/>'
          '<path d="M 594 1404 l -12 -16 l 18 4 Z M 646 1404 l 12 -16 l -18 4 Z" fill="#4a2e1a" stroke="#140c08" stroke-width="3"/>')
    for k in range(40):
        a = r.uniform(0, 6.28); rr = r.uniform(0, 1)
        x = 620 + math.cos(a) * 190 * rr; y = 1590 + math.sin(a) * 100 * rr
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-12, 12):.0f} {r.uniform(6, 16):.0f}" stroke="#3a2412" stroke-width="3" opacity="0.6"/>'
    # the div's kitchen things hanging on pegs between the niche and the stair: a huge frying pan, a ladle, a coil of rope
    s += ('<circle cx="690" cy="640" r="7" fill="#2a1a10"/><circle cx="770" cy="700" r="7" fill="#2a1a10"/><circle cx="640" cy="760" r="7" fill="#2a1a10"/>'
          '<path d="M 690 640 L 690 700" stroke="#2a1a10" stroke-width="10" stroke-linecap="round"/>'
          '<circle cx="690" cy="790" r="92" fill="#3a3a40" stroke="#0e0e10" stroke-width="5"/><circle cx="690" cy="790" r="74" fill="#2a2a30"/>'
          '<path d="M 640 740 C 660 724, 690 720, 712 726" stroke="#7a7a86" stroke-width="7" fill="none" opacity="0.7"/>'
          '<path d="M 770 700 L 776 900" stroke="#6a4426" stroke-width="12" stroke-linecap="round"/>'
          '<path d="M 776 900 C 740 900, 736 950, 776 956 C 816 950, 812 900, 776 900 Z" fill="#7a5030" stroke="#140c08" stroke-width="4"/>'
          '<ellipse cx="640" cy="800" rx="34" ry="44" fill="none" stroke="#a8884e" stroke-width="9"/><ellipse cx="640" cy="806" rx="24" ry="34" fill="none" stroke="#8a6c3a" stroke-width="7"/>')
    # light: the roof crack's beam, warm torchlight, the palette's tint
    if P["beam"]:
        col, op = P["beam"]
        s += (f'<path d="M {hx0 + 10} {hy0 + 60} L {hx1 - 10} {hy0 + 40} L 520 {ly + 30} L 60 {ly + 60} Z" fill="{col}" opacity="{op}" filter="url(#b20)"/>'
              f'<ellipse cx="300" cy="{ly - 20}" rx="300" ry="60" fill="{col}" opacity="{op * 0.8:.2f}" filter="url(#b20)"/>')
    if P["torch"]:
        s += (f'<defs>{rg("chg", 540, 900, 900, [(0, "#ffb060", 0.18), (0.6, "#a05020", 0.06), (1, "#000", 0)])}</defs>'
              f'<rect width="{W}" height="{H}" fill="url(#chg)"/>')
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    if zoom:
        cx, cy, k = zoom
        s = f'<rect width="{W}" height="{H}" fill="{P["wall"][1]}"/><g transform="translate({W / 2},{H / 2}) scale({k}) translate({-cx},{-cy})">{s}</g>'
    return svg_render(s)


# ---------------------------------------------------------------- part 3: the tower room; the great plane tree's roots at night
TR_FLOOR = 1190                      # the round wall's foot in the middle (it curves down to y ~1290 at the sides)
TR_WIN = (712, 300, 968, 800)        # the barred window in the wall: x0, the arch's top, x1, the sill
TR_DOOR = (66, 640, 290, 1270)       # the doorway at the left: x0, top, x1, sill (the scenes hang the door leaf in it with door_svg)
TR_BED = (300, 660, 1146)            # her low bed against the wall: x0, x1, the mattress top
TOWER = {"day": dict(wall=("#ad8f70", "#6e5644"), hi="#d8c09c", dk="#4a3a2e", floor=("#8e6c4c", "#5a4430"), sky=("#6aa4dc", "#d4e8f6"),
                     beam=("#fff4d8", 0.22), tint=None, lamp=0.0),
         "dusk": dict(wall=("#9a7458", "#5a4232"), hi="#c89c74", dk="#3a2a20", floor=("#7a5a3e", "#4a3424"), sky=("#d8786a", "#ffd0a0"),
                      beam=("#ffc890", 0.16), tint=("#6a2a10", 0.08), lamp=1.0)}


def _round_y(x, y, eye=880, k=0.13):
    """a horizontal line at height y on a round wall seen from inside: it bends towards the eye line in the middle"""
    u = (x - 540) / 600
    return y + (eye - y) * k * (1 - u * u)


def _wall_courses(seed, rows, y0, y1, col, dark, hi, eye=880):
    """the round wall's rough stone courses from y0 to y1 (lines above the eye line sag in the middle, lines below it rise)"""
    r = random.Random(seed); s = ""
    hgt = (y1 - y0) / rows
    for k in range(rows):
        ya, yb = y0 + k * hgt, y0 + (k + 1) * hgt
        x = -60 - r.uniform(0, 60)
        while x < 1120:
            w = r.uniform(80, 140) * (0.8 + 0.4 * abs((x - 540) / 600))
            xa, xb = x + r.uniform(1, 4), x + w - r.uniform(1, 4)
            pts = [(xa, _round_y(xa, ya, eye) + r.uniform(1, 4)), (xb, _round_y(xb, ya, eye) + r.uniform(1, 4)),
                   (xb, _round_y(xb, yb, eye) - r.uniform(1, 3)), (xa, _round_y(xa, yb, eye) - r.uniform(1, 3))]
            d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
            s += f'<path d="{d}" fill="{r.choice((col, col, col, dark))}" stroke="#1e1610" stroke-width="2.6" stroke-linejoin="round"/>'
            s += f'<path d="M {pts[0][0] + 5:.0f} {pts[0][1] + 5:.0f} L {pts[1][0] - 6:.0f} {pts[1][1] + 5:.0f}" stroke="{hi}" stroke-width="3" opacity="0.35"/>'
            x += w
    return s


def tower_room(pal="day"):
    """inside the round tower on the rock spire where the div keeps Chehel Gis: rough stone courses on the round wall, the barred arched window
    at the right `TR_WIN` (the sky and far mountains beyond, a pot of red flowers on the sill, a beam of light falling to the floor), the doorway at
    the left `TR_DOOR` (dark, the stair's torchlight beyond: the scenes draw the door leaf), her low bed with cushions `TR_BED`, a niche with a clay
    lamp, a little brass mirror, a water jug, a round kilim on the stone floor; the wall's foot `TR_FLOOR` 1190. People stand at feet y 1380-1520
    (scale ~0.5): lift them above the subtitles with a zoom ~1.1 about y 1900 and bg_par 1.0; pal day / dusk"""
    P = TOWER[pal]
    r = random.Random(3601)
    s = ("<defs>" + FILTERS + lg("tws", [(0, P["sky"][0], 1), (1, P["sky"][1], 1)]) +
         lg("twf", [(0, P["floor"][0], 1), (1, P["floor"][1], 1)]) +
         lg("tww", [(0, P["dk"], 1), (0.18, P["wall"][1], 1), (0.55, P["wall"][0], 1), (0.85, P["wall"][1], 1), (1, P["dk"], 1)], vertical=False) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#tww)"/>'
    s += _wall_courses(3602, 15, 0, 1320, P["wall"][0], P["wall"][1], P["hi"])
    s += f'<rect width="{W}" height="1320" fill="url(#tww)" opacity="0.45"/>'
    # the ceiling: dark beams across the top
    for k, y in enumerate((60, 170)):
        s += (f'<path d="M -40 {y} C 300 {y + 40}, 780 {y + 40}, 1120 {y}" stroke="#3a2618" stroke-width="{46 - 10 * k}" fill="none"/>'
              f'<path d="M -40 {y - 14} C 300 {y + 26}, 780 {y + 26}, 1120 {y - 14}" stroke="#6a4a30" stroke-width="5" fill="none" opacity="0.6"/>')
    # the window: a deep arched opening with the sky beyond, its left reveal lit, iron bars, a stone sill with a pot of flowers
    x0, y0, x1, y1 = TR_WIN
    rad = (x1 - x0) / 2; cx = (x0 + x1) / 2
    op = f"M {x0} {y1} L {x0} {y0 + rad} A {rad} {rad} 0 0 1 {x1} {y0 + rad} L {x1} {y1} Z"
    s += f'<path d="M {x0 - 34} {y1 + 30} L {x0 - 34} {y0 + rad} A {rad + 34} {rad + 34} 0 0 1 {x1 + 34} {y0 + rad} L {x1 + 34} {y1 + 30} Z" fill="{P["hi"]}" stroke="#1e1610" stroke-width="4"/>'
    s += _stones(3603, x0 - 34, y0 - 30, x1 + 34, y1 + 30, 6, P["hi"], P["wall"][0], "#fff4e0", sw=2) if False else ""
    s += f'<path d="{op}" fill="url(#tws)" stroke="#1e1610" stroke-width="5"/>'
    s += f'<clipPath id="twc"><path d="{op}"/></clipPath><g clip-path="url(#twc)">'
    if pal == "day":
        s += clouds(W, 3604, [y0 + 160, y0 + 260], "#ffffff", "#fff6e6", 0.7)
    else:
        s += clouds(W, 3604, [y0 + 160, y0 + 260], "#f0907a", "#ffd0a0", 0.6)
    s += (f'<path d="M {x0} {y1 - 120} L {x0 + 60} {y1 - 210} L {x0 + 110} {y1 - 160} L {x0 + 170} {y1 - 250} L {x1} {y1 - 150} L {x1} {y1} L {x0} {y1} Z" '
          f'fill="#8a9ac0" opacity="0.85"/>'
          f'<path d="M {x0 + 150} {y1 - 236} L {x0 + 170} {y1 - 250} L {x0 + 196} {y1 - 226} Z" fill="#ffffff" opacity="0.9"/>'
          f'<path d="M {x0} {y1 - 60} C {x0 + 80} {y1 - 100}, {x1 - 80} {y1 - 90}, {x1} {y1 - 70} L {x1} {y1} L {x0} {y1} Z" fill="#4a6a5a" opacity="0.9"/>')
    s += (f'<path d="M {x0} {y1} L {x0} {y0 + rad} A {rad} {rad} 0 0 1 {cx - 10} {y0 + 4} L {cx - 40} {y0 + 30} A {rad - 40} {rad - 40} 0 0 0 {x0 + 44} {y0 + rad + 20} '
          f'L {x0 + 44} {y1} Z" fill="{P["hi"]}" opacity="0.9"/>'
          f'<path d="M {x0 + 44} {y1} L {x0 + 44} {y0 + rad + 20}" stroke="#1e1610" stroke-width="3" opacity="0.6"/></g>')
    for bx in (cx - 64, cx, cx + 64):                                         # the iron bars
        s += (f'<path d="M {bx:.0f} {y0 + 18 if abs(bx - cx) < 1 else y0 + 46} L {bx:.0f} {y1 + 4}" stroke="#1a1614" stroke-width="13"/>'
              f'<path d="M {bx - 3:.0f} {y0 + 60} L {bx - 3:.0f} {y1}" stroke="#6a6a72" stroke-width="3" opacity="0.6"/>')
    for by in (y0 + 230, y0 + 380):
        s += f'<path d="M {x0 + 4} {by} L {x1 - 4} {by}" stroke="#1a1614" stroke-width="12"/><path d="M {x0 + 4} {by - 3} L {x1 - 4} {by - 3}" stroke="#6a6a72" stroke-width="3" opacity="0.6"/>'
    s += (f'<path d="M {x0 - 50} {y1} L {x1 + 50} {y1} L {x1 + 64} {y1 + 34} L {x0 - 64} {y1 + 34} Z" fill="{P["hi"]}" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M {x0 - 64} {y1 + 34} L {x1 + 64} {y1 + 34} L {x1 + 64} {y1 + 46} L {x0 - 64} {y1 + 46} Z" fill="#000" opacity="0.25"/>')
    px, py = x1 - 40, y1                                                      # a clay pot of red flowers on the sill
    s += (f'<path d="M {px - 26} {py - 46} L {px + 26} {py - 46} L {px + 18} {py} L {px - 18} {py} Z" fill="#b8643a" stroke="#1e1610" stroke-width="3"/>'
          f'<path d="M {px - 30} {py - 52} L {px + 30} {py - 52} L {px + 28} {py - 42} L {px - 28} {py - 42} Z" fill="#9a4e2a" stroke="#1e1610" stroke-width="3"/>')
    for k in range(5):
        a = -2.4 + k * 0.42; fx, fy = px + 34 * math.cos(a), py - 60 + 34 * math.sin(a)
        s += f'<path d="M {px} {py - 50} Q {(px + fx) / 2:.0f} {py - 70:.0f} {fx:.0f} {fy:.0f}" stroke="#3a6a2a" stroke-width="4" fill="none"/>'
        s += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="10" fill="#d8323a" stroke="#1e1610" stroke-width="2"/><circle cx="{fx:.0f}" cy="{fy:.0f}" r="3.5" fill="#ffd860"/>'
    # the doorway at the left: dark, the stair's torchlight beyond, a stone frame
    d0, dt, d1, db = TR_DOOR
    rr = (d1 - d0) / 2
    door = f"M {d0} {db} L {d0} {dt + rr} A {rr} {rr} 0 0 1 {d1} {dt + rr} L {d1} {db} Z"
    s += f'<path d="M {d0 - 30} {db + 10} L {d0 - 30} {dt + rr} A {rr + 30} {rr + 30} 0 0 1 {d1 + 30} {dt + rr} L {d1 + 30} {db + 10} Z" fill="{P["hi"]}" stroke="#1e1610" stroke-width="4"/>'
    s += f'<path d="{door}" fill="#120c08" stroke="#1e1610" stroke-width="4"/>'
    s += (f'<clipPath id="tdc"><path d="{door}"/></clipPath><g clip-path="url(#tdc)">'
          f'<ellipse cx="{d1 - 30}" cy="{dt + 260}" rx="140" ry="260" fill="#ff9a40" opacity="0.22" filter="url(#b20)"/>'
          + "".join(f'<path d="M {d0 + 20 + k * 30} {db - 20 - k * 70} L {d1} {db - 20 - k * 70}" stroke="#5a3a24" stroke-width="10" opacity="0.6"/>' for k in range(5)) +
          '</g>')
    # her bed against the wall: a low wooden frame, a red and gold striped mattress, cushions, a folded quilt
    bx0, bx1, bt = TR_BED
    s += (f'<path d="M {bx0 - 10} {bt + 30} L {bx1 + 10} {bt + 30} L {bx1 + 10} {bt + 90} L {bx0 - 10} {bt + 90} Z" fill="#6a4426" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M {bx0} {bt} L {bx1} {bt} L {bx1 + 6} {bt + 34} L {bx0 - 6} {bt + 34} Z" fill="#a8282a" stroke="#1e1610" stroke-width="4"/>'
          + "".join(f'<path d="M {x} {bt + 2} L {x - 6} {bt + 32}" stroke="#e8b84e" stroke-width="6"/>' for x in range(bx0 + 20, bx1, 34)))
    for k, (cx_, col) in enumerate(((bx0 + 60, "#2a4a8a"), (bx0 + 170, "#c8962a"), (bx0 + 270, "#a8282a"))):
        s += (f'<path d="M {cx_ - 56} {bt + 4} C {cx_ - 66} {bt - 50}, {cx_ - 40} {bt - 86}, {cx_} {bt - 84} C {cx_ + 40} {bt - 86}, {cx_ + 66} {bt - 50}, {cx_ + 56} {bt + 4} Z" '
              f'fill="{col}" stroke="#1e1610" stroke-width="4"/>'
              f'<path d="M {cx_ - 30} {bt - 50} C {cx_ - 10} {bt - 62}, {cx_ + 14} {bt - 62}, {cx_ + 30} {bt - 50}" stroke="#f0d890" stroke-width="5" fill="none" opacity="0.7"/>')
    s += (f'<path d="M {bx1 - 140} {bt - 36} L {bx1 - 10} {bt - 40} C {bx1 + 6} {bt - 26}, {bx1 + 6} {bt - 6}, {bx1 - 6} {bt + 6} L {bx1 - 140} {bt + 8} Z" fill="#5a6a8a" stroke="#1e1610" stroke-width="3"/>'
          + "".join(f'<path d="M {bx1 - 138} {bt - 26 + 10 * k} L {bx1 - 6} {bt - 30 + 10 * k}" stroke="#d8c8a0" stroke-width="3" opacity="0.6"/>' for k in range(4)))
    # a niche with a clay lamp, a little brass mirror on a nail, a shelf with a comb box
    nx_, ny_ = 470, 820
    s += (f'<path d="M {nx_ - 60} {ny_ + 70} L {nx_ - 60} {ny_ - 20} C {nx_ - 60} {ny_ - 80}, {nx_ + 60} {ny_ - 80}, {nx_ + 60} {ny_ - 20} L {nx_ + 60} {ny_ + 70} Z" fill="{P["dk"]}" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M {nx_ - 30} {ny_ + 70} C {nx_ - 30} {ny_ + 44}, {nx_ + 30} {ny_ + 44}, {nx_ + 34} {ny_ + 58} L {nx_ + 50} {ny_ + 52} L {nx_ + 30} {ny_ + 70} Z" fill="#a8643a" stroke="#1e1610" stroke-width="3"/>')
    if P["lamp"]:
        s += (f'<path d="M {nx_ + 44} {ny_ + 46} C {nx_ + 36} {ny_ + 30}, {nx_ + 44} {ny_ + 18}, {nx_ + 48} {ny_ + 8} C {nx_ + 54} {ny_ + 20}, {nx_ + 58} {ny_ + 32}, {nx_ + 50} {ny_ + 46} Z" fill="#ffd060"/>'
              f'<circle cx="{nx_ + 48}" cy="{ny_ + 30}" r="140" fill="#ffb050" opacity="0.3" filter="url(#b40)"/>')
    mx_, my_ = 610, 760
    s += (f'<circle cx="{mx_}" cy="{my_ - 70}" r="5" fill="#2a1a10"/><path d="M {mx_} {my_ - 70} L {mx_ - 22} {my_ - 40} M {mx_} {my_ - 70} L {mx_ + 22} {my_ - 40}" stroke="#6a5030" stroke-width="3"/>'
          f'<circle cx="{mx_}" cy="{my_}" r="44" fill="#c8a050" stroke="#1e1610" stroke-width="4"/><circle cx="{mx_}" cy="{my_}" r="32" fill="#e8e4d8"/>'
          f'<path d="M {mx_ - 18} {my_ - 12} L {mx_ + 6} {my_ - 22}" stroke="#ffffff" stroke-width="5" opacity="0.8"/>')
    # the floor: big stone flags, a round kilim, a water jug and a cup, a little chest under the window
    fl = "M -40 1290 " + " ".join(f"L {x} {_round_y(x, 1290, 880, 0.24):.0f}" for x in range(0, 1121, 60)) + " L 1120 1940 L -40 1940 Z"
    s += f'<path d="{fl}" fill="url(#twf)" stroke="#1e1610" stroke-width="4"/>'
    for k in range(6):
        y = 1300 + k * 110 + k * k * 14
        s += f'<path d="M -40 {y} C 300 {y - 30 + 6 * k}, 780 {y - 30 + 6 * k}, 1120 {y}" stroke="#2a1e14" stroke-width="3" opacity="0.5" fill="none"/>'
    for k in range(18):
        x = r.uniform(0, 1080); y = r.uniform(1260, 1900)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-20, 20):.0f} {r.uniform(60, 120):.0f}" stroke="#2a1e14" stroke-width="3" opacity="0.4"/>'
    s += (f'<ellipse cx="540" cy="1560" rx="470" ry="170" fill="#7a1a1e" stroke="#1e1610" stroke-width="5"/>'
          f'<ellipse cx="540" cy="1560" rx="420" ry="140" fill="none" stroke="#e8c070" stroke-width="10"/>'
          f'<ellipse cx="540" cy="1560" rx="360" ry="112" fill="#1e3a6a" opacity="0.9"/>'
          f'<path d="M 360 1560 L 540 1490 L 720 1560 L 540 1630 Z" fill="#c8962a" stroke="#1e1610" stroke-width="3"/>'
          f'<path d="M 450 1560 L 540 1526 L 630 1560 L 540 1594 Z" fill="#7a1a1e"/>'
          + "".join(f'<path d="M {540 + 470 * math.cos(a):.0f} {1560 + 170 * math.sin(a):.0f} l {14 * math.cos(a):.0f} {10 * math.sin(a):.0f}" stroke="#e8d8b0" stroke-width="4"/>'
                    for a in [k * 0.2 for k in range(32)]))
    s += (f'<path d="M 690 1250 C 660 1180, 680 1130, 700 1110 L 696 1090 L 736 1090 L 732 1110 C 752 1130, 772 1180, 742 1250 Z" fill="#b8683a" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M 702 1150 C 712 1180, 714 1210, 708 1238" stroke="#e8a070" stroke-width="5" fill="none" opacity="0.6"/>'
          f'<path d="M 760 1250 L 764 1222 L 796 1222 L 800 1250 Z" fill="#a85a30" stroke="#1e1610" stroke-width="3"/>')
    s += (f'<path d="M 830 1290 L 830 1196 L 1010 1196 L 1010 1290 Z" fill="#6a4426" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M 822 1196 C 830 1160, 1010 1160, 1018 1196 Z" fill="#7a5030" stroke="#1e1610" stroke-width="4"/>'
          f'<path d="M 830 1236 L 1010 1236" stroke="#c8a040" stroke-width="7"/><circle cx="920" cy="1214" r="9" fill="#c8a040" stroke="#1e1610" stroke-width="2"/>')
    # light: the window's beam onto the floor, a warm patch where it lands
    bcol, bop = P["beam"]
    s += (f'<path d="M {x0 + 10} {y0 + 140} L {x1 - 10} {y0 + 120} L 640 1560 L 250 1470 Z" fill="{bcol}" opacity="{bop}" filter="url(#b20)"/>'
          f'<ellipse cx="450" cy="1520" rx="230" ry="70" fill="{bcol}" opacity="{bop * 0.9:.2f}" filter="url(#b20)"/>')
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    return svg_render(s)


ROOTS_HOLE = (452, 952)              # tree_roots(): where the box is buried among the roots (the hole's centre: the scenes dig it)
ROOTS_STAND = (300, 1000)            # where Hasan stands to dig (feet), scale ~0.36
ROOTS_TOWER = (176, 626)             # the lit tower window on the far spire
ROOTS_MOON = (402, 404)
ROOTS = {"night": dict(sky=[(0, "#050a1c", 1), (0.32, "#0e1a3c", 1), (0.47, "#22325c", 1)], far="#141c34", far2="#0e1428", rock=("#1c1a2a", "#100e1a"),
                       ground=("#1c2a22", "#0c140e"), bark=("#3e3e48", "#1e1e26", "#646676"), leaf=("#0c1812", "#13241a", "#1e3424", "#3a5a6a"),
                       moss="#2a3e2e", moon=1.0, mist="#4a5a7a"),
         "dawn": dict(sky=[(0, "#1c2450", 1), (0.32, "#5a4a7a", 1), (0.47, "#d88a7a", 1)], far="#3a3456", far2="#2a2844", rock=("#3a3046", "#241e30"),
                      ground=("#2c3a2a", "#162016"), bark=("#7a6c60", "#4a3e36", "#a89a88"), leaf=("#1a2a1c", "#22361e", "#34502c", "#e8a080"),
                      moss="#3e5a34", moon=0.3, mist="#b89aa8")}


def _root(a, b, c, d, w, bark):
    """a tapering root from (a) (w wide, at the trunk) to (d) (a thin end), along the cubic bezier a-b-c-d, with a moonlit upper edge"""
    L, R, top = [], [], []
    n = 16
    for k in range(n + 1):
        u = k / n
        x = (1 - u) ** 3 * a[0] + 3 * (1 - u) ** 2 * u * b[0] + 3 * (1 - u) * u * u * c[0] + u ** 3 * d[0]
        y = (1 - u) ** 3 * a[1] + 3 * (1 - u) ** 2 * u * b[1] + 3 * (1 - u) * u * u * c[1] + u ** 3 * d[1]
        dx = 3 * (1 - u) ** 2 * (b[0] - a[0]) + 6 * (1 - u) * u * (c[0] - b[0]) + 3 * u * u * (d[0] - c[0])
        dy = 3 * (1 - u) ** 2 * (b[1] - a[1]) + 6 * (1 - u) * u * (c[1] - b[1]) + 3 * u * u * (d[1] - c[1])
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        if ny > 0:
            nx, ny = -nx, -ny
        hw = (w * 0.5) * (1 - 0.82 * u ** 0.9) + 2 * math.sin(u * 19)
        L.append((x + nx * hw, y + ny * hw)); R.append((x - nx * hw, y - ny * hw)); top.append((x + nx * hw * 0.55, y + ny * hw * 0.55))
    d_ = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in L + R[::-1]) + " Z"
    return (f'<path d="{d_}" fill="{bark[1]}" stroke="#0a0a0c" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in top[:-3]) + f'" stroke="{bark[2]}" stroke-width="{max(3, w * 0.18):.0f}" fill="none" '
            f'stroke-linecap="round" opacity="0.55"/>'
            f'<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in R[1:-3]) + f'" stroke="#0a0a0c" stroke-width="{max(2, w * 0.1):.0f}" fill="none" opacity="0.5"/>')


def tree_roots(pal="night"):
    """the great plane tree by the div's castle, close, at night: its huge pale trunk at the right (x ~620-940), its limbs and canopy across the
    top, thick roots spreading over a mossy mound, the hollow among them where the box is buried `ROOTS_HOLE` (the scenes dig it), the div's
    mountain far away at the left with the tower's lit window `ROOTS_TOWER`, the moon `ROOTS_MOON`; Hasan digs standing at `ROOTS_STAND`
    (feet y ~1000, scale ~0.36), everything at work stays above the subtitles; pal night / dawn"""
    P = ROOTS[pal]
    r = random.Random(3701)
    s = ("<defs>" + FILTERS + lg("trs", P["sky"]) + lg("trg", [(0, P["ground"][0], 1), (1, P["ground"][1], 1)]) +
         lg("trb", [(0, P["bark"][1], 1), (0.35, P["bark"][0], 1), (0.62, P["bark"][2], 1), (1, P["bark"][1], 1)], vertical=False) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#trs)"/>' + stars(3702, 90, 860)
    mx, my = ROOTS_MOON
    s += (f'<circle cx="{mx}" cy="{my}" r="230" fill="#c8d8ff" opacity="{0.16 * P["moon"]:.2f}" filter="url(#b40)"/>'
          f'<circle cx="{mx}" cy="{my}" r="58" fill="#f6f0dc" opacity="{P["moon"]:.2f}"/>'
          f'<circle cx="{mx - 16}" cy="{my - 12}" r="11" fill="#e0d6c0" opacity="{0.6 * P["moon"]:.2f}"/><circle cx="{mx + 18}" cy="{my + 14}" r="8" fill="#e0d6c0" opacity="{0.5 * P["moon"]:.2f}"/>')
    # far away: ranges, the div's mountain with its spire and the little lit tower at the left, a forest of pines, mist
    s += f'<path d="{ridge(W, 880, 160, 3703, rough=0.5)}" fill="{P["far"]}"/>'
    tx, ty = ROOTS_TOWER
    s += (f'<path d="M -40 900 L -40 760 C 20 740, 70 720, 120 700 L 150 640 L 162 560 L 190 556 L 204 640 L 240 700 C 300 720, 360 760, 420 800 '
          f'C 470 830, 520 860, 560 900 Z" fill="{P["rock"][0]}"/>'
          f'<path d="M {tx - 16} 650 L {tx - 14} 590 L {tx + 14} 590 L {tx + 16} 650 Z" fill="{P["rock"][1]}"/>'
          f'<path d="M {tx - 20} 592 L {tx} 566 L {tx + 20} 592 Z" fill="{P["rock"][1]}"/>'
          f'<circle cx="{tx}" cy="{ty - 8}" r="26" fill="#ffc060" opacity="0.35" filter="url(#b12)"/>'
          f'<rect x="{tx - 5}" y="{ty - 18}" width="10" height="16" rx="4" fill="#ffd27a"/>')
    s += f'<path d="{ridge(W, 930, 50, 3704, rough=0.6)}" fill="{P["far2"]}"/>'
    for k in range(40):
        x = r.uniform(-20, 1100); y = r.uniform(880, 940); h = r.uniform(50, 110)
        s += pine(x, y, h, P["far2"], P["far"], P["far"])
    s += f'<rect x="0" y="860" width="{W}" height="110" fill="{P["mist"]}" opacity="0.22" filter="url(#b20)"/>'
    # the mound and the ground down to the bottom
    s += f'<path d="M -40 980 C 160 940, 360 920, 560 930 C 760 940, 960 960, 1120 990 L 1120 1940 L -40 1940 Z" fill="url(#trg)" stroke="#060806" stroke-width="4"/>'
    s += f'<path d="M -40 980 C 160 940, 360 920, 560 930 C 760 940, 960 960, 1120 990" stroke="{P["moss"]}" stroke-width="10" fill="none" opacity="0.6"/>'
    for k in range(70):                                                       # grass and moss on the mound
        x = r.uniform(-20, 1100); y = r.uniform(950, 1900); h = 10 + (y - 900) * 0.04
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-6, 6):.0f} {-h:.0f} M {x + 6:.0f} {y:.0f} l {r.uniform(-2, 10):.0f} {-h * 0.8:.0f}" stroke="{P["moss"]}" stroke-width="3" opacity="0.7"/>'
    # the trunk: huge, pale, patchy plane bark, rising out of the frame at the top right; the great limbs and the canopy
    trunk = ("M 600 1010 C 640 960, 660 880, 650 760 C 640 600, 620 420, 640 240 C 650 120, 640 40, 630 -40 L 1000 -40 C 990 80, 1000 220, 980 380 "
             "C 960 560, 940 760, 960 900 C 970 960, 1000 1000, 1060 1030 Z")
    s += f'<path d="{trunk}" fill="url(#trb)" stroke="#0a0a0c" stroke-width="6"/>'
    for k in range(26):                                                       # the plane's patchy bark
        px = r.uniform(670, 950); py = r.uniform(60, 960)
        s += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r.uniform(14, 40):.0f}" ry="{r.uniform(24, 70):.0f}" fill="{r.choice((P["bark"][1], P["bark"][2], "#5a5a50"))}" opacity="0.45"/>'
    s += f'<path d="M 690 980 C 700 800, 680 500, 700 120" stroke="{P["bark"][2]}" stroke-width="14" fill="none" opacity="0.5"/>'
    s += (f'<path d="M 660 300 C 560 250, 440 200, 300 120 C 240 90, 180 70, 120 72" stroke="{P["bark"][1]}" stroke-width="50" fill="none" stroke-linecap="round"/>'
          f'<path d="M 660 300 C 560 250, 440 200, 300 120 C 240 90, 180 70, 120 72" stroke="{P["bark"][0]}" stroke-width="36" fill="none" stroke-linecap="round"/>'
          f'<path d="M 520 236 C 480 180, 470 120, 490 40" stroke="{P["bark"][0]}" stroke-width="22" fill="none" stroke-linecap="round"/>')
    for col, n, k in ((P["leaf"][0], 26, 1.0), (P["leaf"][1], 24, 0.85), (P["leaf"][2], 12, 0.6)):
        for j in range(n):
            cx = r.uniform(80, 1140); cy = r.uniform(-120, 230) + (0 if cx > 400 else 60)
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r.uniform(70, 130) * k:.0f}" fill="{col}"/>'
    for j in range(18):                                                       # moonlit leaf edges
        cx = r.uniform(120, 760); cy = r.uniform(150, 300) + (0 if cx > 400 else 40)
        s += f'<path d="M {cx - 40:.0f} {cy:.0f} C {cx - 20:.0f} {cy - 24:.0f}, {cx + 20:.0f} {cy - 24:.0f}, {cx + 40:.0f} {cy:.0f}" stroke="{P["leaf"][3]}" stroke-width="5" fill="none" opacity="0.5"/>'
    # the roots: thick and gnarled, spreading over the mound, framing the hollow where the box is buried
    hx, hy = ROOTS_HOLE
    roots = [((640, 990), (560, 960), (500, 930), (300, 926), 46), ((660, 1010), (580, 1010), (520, 1000), (360, 1000), 40),
             ((700, 1020), (660, 1100), (580, 1180), (420, 1240), 52), ((900, 1000), (960, 1060), (1040, 1100), (1120, 1120), 44),
             ((760, 1030), (760, 1160), (740, 1300), (700, 1440), 58), ((620, 960), (520, 900), (420, 900), (230, 940), 30)]
    for (a, b, c_, d_, w) in roots:
        s += _root(a, b, c_, d_, w, P["bark"])
    s += f'<ellipse cx="{hx}" cy="{hy + 6}" rx="96" ry="22" fill="#0a0c08" opacity="0.45" filter="url(#b6)"/>'
    for k in range(16):                                                       # dead leaves and twigs in the hollow
        x = hx + r.uniform(-90, 90); y = hy + r.uniform(-10, 18)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(6, 12):.0f}" ry="{r.uniform(3, 5):.0f}" fill="{r.choice(("#4a3a24", "#3a2e1e", "#5a4a2e"))}" transform="rotate({r.uniform(-30, 30):.0f},{x:.0f},{y:.0f})"/>'
    # the near ground: ferns, stones, mushrooms at the roots
    for k in range(10):
        x = r.choice((r.uniform(-20, 300), r.uniform(560, 1100))); y = r.uniform(1250, 1900); h = 60 + (y - 1200) * 0.25
        for j in range(7):
            a = math.radians(-160 + j * 23)
            s += (f'<path d="M {x:.0f} {y:.0f} Q {x + math.cos(a) * h * 0.6:.0f} {y + math.sin(a) * h * 0.9 - 20:.0f} {x + math.cos(a) * h:.0f} {y + math.sin(a) * h * 0.6:.0f}" '
                  f'stroke="{P["leaf"][1 + j % 2]}" stroke-width="{4 + h / 40:.1f}" fill="none" stroke-linecap="round"/>')
    for x, y, rr_ in ((150, 1180, 40), (960, 1260, 52), (320, 1460, 60)):
        s += boulder(x, y, rr_, seed=int(x), col="#3a3e44", dark="#22242a", lit="#6a7080")
    for x, y in ((570, 1060), (600, 1074), (880, 1080)):
        s += (f'<rect x="{x - 4}" y="{y - 26}" width="8" height="26" fill="#d8ccb0"/>'
              f'<path d="M {x - 20} {y - 22} C {x - 18} {y - 44}, {x + 18} {y - 44}, {x + 20} {y - 22} Z" fill="#c8a870" stroke="#0a0a0c" stroke-width="2"/>')
    # moonlight from the upper left, a dark vignette low down
    s += f'<path d="M {mx - 40} {my} L {mx + 60} {my} L {hx + 260} 1100 L {hx - 260} 1100 Z" fill="#a8c0f0" opacity="{0.07 * P["moon"]:.2f}" filter="url(#b20)"/>'
    s += f'<rect x="0" y="1300" width="{W}" height="640" fill="#000" opacity="0.25"/>'
    return svg_render(s)
