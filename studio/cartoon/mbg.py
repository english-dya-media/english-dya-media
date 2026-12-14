"""Painted backgrounds of Mah Pishani (cache them as bgs.cached("mp_<name>", mbg.<name>)).
Part 1: yard(pal) (the weaver's courtyard: the iwan at the left `IWAN` with the father's carpet loom `LOOM` (drawn by `loom()`, a red carpet
half woven), the house door `HOUSE_DOOR`, the storeroom door `STORE_DOOR` at the right (closed, or open and dark with `door_open=True`, light
under it with `glow`), a small turquoise pool `POOL` in front, a pomegranate tree at the left edge; the back wall's foot at `YARD_FLOOR` 1180,
people at feet y 1300-1650 (scale ~0.4-0.6 by `yard_scale(y)`); pal morning / day / dusk / night (stars and a full moon `YARD_MOON`)),
maktab(pal) (the girls' school room: whitewashed walls, a coloured-glass window `MK_WIN` with beams of light, a niche of books, Molla Baji's
cushion and bolster on a low dais `MK_DAIS` at the right (seat y 1150), low book stands, a big red carpet; the floor from `MK_FLOOR` 1120;
seated girls at floor y 1240-1420; pal morning / afternoon), storeroom(pal, jar_lid=True) (the dark storeroom: mud-brick walls, a high
little window `ST_WIN`, shelves of pots, sacks, garlic and herbs; the big vinegar jar `JAR` (centre x, base y, height) at the right, its lid
drawn by the scenes when jar_lid=False (`jar_lid_svg`); the floor from `ST_FLOOR` 1150, people at feet y 1350-1480 at scale ~0.55;
pal lamp (lit only by a lamp: the scenes add it) / moon (a blue beam from the window)), well(pal) + well_front(pal) (a stone well in a
meadow at night: posts, a crossbar with a pulley, a rope; the opening `WELL` (centre x, rim y, half width); the front half of the wall is
the fg layer, so a girl can climb out from behind it; a big willow at the left, far hills, stars; pal night, and for part 2 day / windy).
Part 2: meadow(pal) (the meadow by the stream with the big willow `MEADOW_WILLOW` and the old well `MEADOW_WELL`; people at feet y
1300-1650, `meadow_scale(y)`; pal day / sunset / windy), well_bottom() (the dry bottom of the well with the div's little door `WB_DOOR`,
a beam of daylight `WB_BEAM`, the floor from `WB_FLOOR`)."""
import math, random
from PIL import Image, ImageFilter
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, hill, clouds, poplar, grass_tufts, oak, stars, puffy, boulder, oil_lamp

OUTL = "#2a1608"


def _plaster(seed, x0, y0, x1, y1, n, dark, light, straw=True):
    r = random.Random(seed); s = ""
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); rx = r.uniform(30, 110); ry = r.uniform(16, 50)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{r.choice((dark, light))}" opacity="{r.uniform(0.07, 0.17):.2f}"/>'
    if straw:
        for _ in range(n * 3):
            x = r.uniform(x0, x1); y = r.uniform(y0, y1); a = r.uniform(-0.6, 0.6); L = r.uniform(8, 20)
            s += f'<path d="M {x:.0f} {y:.0f} l {L * math.cos(a):.1f} {L * math.sin(a):.1f}" stroke="#ecd09a" stroke-width="2" opacity="0.3"/>'
    return s


def _bricks(x0, y0, x1, y1, bw=64, bh=26, col="#b98a5c", mortar="#8a6040", seed=0, op=0.55):
    """a pattern of brick joints over a filled area"""
    r = random.Random(seed); s = f'<g opacity="{op}">'
    y = y0; row = 0
    while y < y1:
        s += f'<path d="M {x0} {y:.0f} L {x1} {y:.0f}" stroke="{mortar}" stroke-width="2.5"/>'
        x = x0 - (bw / 2 if row % 2 else 0)
        while x < x1:
            s += f'<path d="M {x:.0f} {y:.0f} L {x:.0f} {min(y1, y + bh):.0f}" stroke="{mortar}" stroke-width="2.5"/>'
            if r.random() < 0.12:
                s += f'<rect x="{x + 3:.0f}" y="{y + 3:.0f}" width="{bw - 6}" height="{bh - 6}" fill="{col}" opacity="0.5"/>'
            x += bw
        y += bh; row += 1
    return s + "</g>"


def _pointed_arch(x0, x1, top, bot, spring=None):
    """a Persian pointed arch path from (x0, bot) up to a point at (mid, top) and down to (x1, bot)"""
    w = x1 - x0; m = (x0 + x1) / 2
    sp = spring if spring is not None else top + w * 0.55
    return (f"M {x0} {bot} L {x0} {sp:.0f} C {x0} {sp - w * 0.32:.0f}, {m - w * 0.18:.0f} {top + w * 0.08:.0f}, {m:.0f} {top} "
            f"C {m + w * 0.18:.0f} {top + w * 0.08:.0f}, {x1} {sp - w * 0.32:.0f}, {x1} {sp:.0f} L {x1} {bot} Z")


# ---------------------------------------------------------------- the big vinegar jar (khom)
def jar_svg(x, base, h, light=0.0, cracked=0.0):
    """the big clay vinegar jar: centre x, base y, height h (the mouth is at base - h, half width h * 0.24); light 0..1: a golden glow
    leaking from the mouth (part 1's turn)"""
    w = h * 0.43; mw = h * 0.24; top = base - h
    body = (f"M {x - mw:.0f} {top + 10:.0f} C {x - mw - 10:.0f} {top + h * 0.12:.0f}, {x - w * 1.02:.0f} {top + h * 0.2:.0f}, {x - w:.0f} {top + h * 0.45:.0f} "
            f"C {x - w * 0.98:.0f} {top + h * 0.72:.0f}, {x - w * 0.55:.0f} {base - 6:.0f}, {x - w * 0.36:.0f} {base:.0f} L {x + w * 0.36:.0f} {base:.0f} "
            f"C {x + w * 0.55:.0f} {base - 6:.0f}, {x + w * 0.98:.0f} {top + h * 0.72:.0f}, {x + w:.0f} {top + h * 0.45:.0f} "
            f"C {x + w * 1.02:.0f} {top + h * 0.2:.0f}, {x + mw + 10:.0f} {top + h * 0.12:.0f}, {x + mw:.0f} {top + 10:.0f} Z")
    gid = f"jarg{int(x)}{int(base)}"
    s = (f'<defs><linearGradient id="{gid}" x1="{x - w:.0f}" y1="0" x2="{x + w:.0f}" y2="0" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="#6a3a1e"/><stop offset="0.35" stop-color="#b8703e"/><stop offset="0.6" stop-color="#a0603a"/>'
         f'<stop offset="1" stop-color="#4a2814"/></linearGradient></defs>'
         f'<ellipse cx="{x}" cy="{base + 4}" rx="{w * 0.9:.0f}" ry="{h * 0.045:.0f}" fill="#000" opacity="0.35"/>'
         f'<path d="{body}" fill="url(#{gid})" stroke="{OUTL}" stroke-width="5"/>')
    # rope-like bands pressed into the clay, a glaze drip at the shoulder, a highlight
    for k, v in enumerate((0.3, 0.5)):
        yy = top + h * v; ww = w * (0.97 if k == 0 else 1.0)
        s += (f'<path d="M {x - ww:.0f} {yy:.0f} C {x - ww * 0.5:.0f} {yy + h * 0.04:.0f}, {x + ww * 0.5:.0f} {yy + h * 0.04:.0f}, {x + ww:.0f} {yy:.0f}" '
              f'stroke="#5a2e16" stroke-width="7" fill="none" opacity="0.6"/>'
              + "".join(f'<path d="M {x - ww + i * ww / 6:.0f} {yy + h * 0.028 * math.sin(math.pi * i / 12) - 6:.0f} l 10 12" stroke="#d89060" stroke-width="3" opacity="0.5"/>'
                        for i in range(1, 12)))
    s += (f'<path d="M {x - mw * 0.6:.0f} {top + h * 0.08:.0f} C {x - w * 0.8:.0f} {top + h * 0.2:.0f}, {x - w * 0.85:.0f} {top + h * 0.5:.0f}, {x - w * 0.7:.0f} {top + h * 0.7:.0f}" '
          f'stroke="#f0b880" stroke-width="10" fill="none" opacity="0.35" stroke-linecap="round"/>'
          f'<path d="M {x - mw - 18:.0f} {top + 12:.0f} C {x - mw:.0f} {top - 10:.0f}, {x + mw:.0f} {top - 10:.0f}, {x + mw + 18:.0f} {top + 12:.0f} '
          f'C {x + mw:.0f} {top + 30:.0f}, {x - mw:.0f} {top + 30:.0f}, {x - mw - 18:.0f} {top + 12:.0f} Z" fill="#8a4a24" stroke="{OUTL}" stroke-width="5"/>'
          f'<ellipse cx="{x}" cy="{top + 10:.0f}" rx="{mw:.0f}" ry="{mw * 0.24:.0f}" fill="#120804"/>')
    if cracked > 0:
        s += (f'<path d="M {x + w * 0.2:.0f} {top + h * 0.15:.0f} l -18 60 l 22 40 l -26 70 l 14 50" stroke="{OUTL}" stroke-width="4" fill="none" opacity="{cracked:.2f}"/>')
    if light > 0:
        s += (f'<ellipse cx="{x}" cy="{top + 4:.0f}" rx="{mw * 1.6:.0f}" ry="{mw * 0.7:.0f}" fill="#ffd870" opacity="{0.5 * light:.2f}" filter="url(#b20)"/>'
              f'<ellipse cx="{x}" cy="{top + 10:.0f}" rx="{mw * 0.9:.0f}" ry="{mw * 0.2:.0f}" fill="#fff2b0" opacity="{0.9 * light:.2f}"/>')
    return s


def jar_lid_svg(cx, cy, rx, tilt=0.0, open_k=0.0):
    """the jar's round wooden lid seen from the front: centre (cx, cy), half width rx, tilted by `tilt` degrees; open_k 0..1 shows more of
    its top as it is lifted"""
    ry = rx * (0.22 + 0.25 * open_k)
    return (f'<g transform="rotate({tilt:.1f},{cx:.1f},{cy:.1f})">'
            f'<ellipse cx="{cx:.1f}" cy="{cy + 8:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#4a2a14" stroke="{OUTL}" stroke-width="4"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#8a5a30" stroke="{OUTL}" stroke-width="4"/>'
            + "".join(f'<path d="M {cx - rx * 0.9 + k * rx * 0.45:.1f} {cy - ry * 0.75:.1f} L {cx - rx * 0.9 + k * rx * 0.45:.1f} {cy + ry * 0.75:.1f}" stroke="#5a3818" stroke-width="3" opacity="0.7"/>' for k in range(1, 4)) +
            f'<rect x="{cx - rx * 0.28:.1f}" y="{cy - ry * 0.35 - 16:.1f}" width="{rx * 0.56:.1f}" height="18" rx="8" fill="#6a4020" stroke="{OUTL}" stroke-width="3"/>'
            f'</g>')


# ---------------------------------------------------------------- the carpet loom
def loom(x0, y0, x1, y1, woven=0.45, seed=7):
    """a vertical carpet loom: two posts, top and bottom beams, white warp threads and a red carpet woven up from the bottom (woven 0..1)"""
    r = random.Random(seed)
    s = (f'<rect x="{x0 - 26}" y="{y0 - 30}" width="28" height="{y1 - y0 + 60}" fill="#6a4426" stroke="{OUTL}" stroke-width="4"/>'
         f'<rect x="{x1 - 2}" y="{y0 - 30}" width="28" height="{y1 - y0 + 60}" fill="#6a4426" stroke="{OUTL}" stroke-width="4"/>')
    s += "".join(f'<path d="M {x0 + 6 + k * (x1 - x0 - 12) / 40:.1f} {y0} L {x0 + 6 + k * (x1 - x0 - 12) / 40:.1f} {y1}" stroke="#f2ead8" stroke-width="2.2" opacity="0.9"/>'
                 for k in range(41))
    wy = y1 - (y1 - y0) * woven
    cw = x1 - x0
    s += (f'<rect x="{x0 + 4}" y="{wy:.0f}" width="{cw - 8}" height="{y1 - wy:.0f}" fill="#a8242a" stroke="{OUTL}" stroke-width="3"/>'
          f'<rect x="{x0 + 18}" y="{wy + 16:.0f}" width="{cw - 36}" height="{y1 - wy - 16:.0f}" fill="none" stroke="#1e2a5a" stroke-width="14"/>'
          f'<rect x="{x0 + 34}" y="{wy + 32:.0f}" width="{cw - 68}" height="{y1 - wy - 32:.0f}" fill="none" stroke="#e8c070" stroke-width="5"/>')
    mx = (x0 + x1) / 2; my = y1 - 40
    s += (f'<path d="M {mx} {my - 150} L {mx + 90} {my - 40} L {mx} {my + 70} L {mx - 90} {my - 40} Z" fill="#1e2a5a" stroke="#e8c070" stroke-width="5"/>'
          f'<path d="M {mx} {my - 100} L {mx + 46} {my - 40} L {mx} {my + 20} L {mx - 46} {my - 40} Z" fill="#e8c070" opacity="0.85"/>')
    for k in range(10):          # small motifs in the field
        xx = x0 + 50 + r.uniform(0, cw - 100); yy = wy + 50 + r.uniform(0, max(10, y1 - wy - 90))
        s += f'<path d="M {xx:.0f} {yy - 10:.0f} l 10 10 l -10 10 l -10 -10 Z" fill="#e8c070" opacity="0.7"/>'
    s += (f'<path d="M {x0 + 4} {wy:.0f} L {x1 - 4} {wy:.0f}" stroke="#6a1418" stroke-width="5"/>'
          f'<rect x="{x0 - 30}" y="{y0 - 44}" width="{cw + 60}" height="34" rx="12" fill="#7a5030" stroke="{OUTL}" stroke-width="4"/>'
          f'<rect x="{x0 - 30}" y="{y1 + 6}" width="{cw + 60}" height="34" rx="12" fill="#7a5030" stroke="{OUTL}" stroke-width="4"/>')
    for k in range(6):           # balls of coloured wool hanging from a rod above the weaving
        xx = x0 + 20 + k * (cw - 40) / 5; col = ["#a8242a", "#1e2a5a", "#e8c070", "#2a6a4a", "#f2ead8", "#a8242a"][k]
        s += (f'<path d="M {xx:.0f} {y0 + 60} L {xx:.0f} {wy - 30:.0f}" stroke="{col}" stroke-width="2.5" opacity="0.9"/>'
              f'<circle cx="{xx:.0f}" cy="{y0 + 48}" r="16" fill="{col}" stroke="{OUTL}" stroke-width="2.5"/>')
    s += f'<rect x="{x0 - 40}" y="{y0 + 30}" width="{cw + 80}" height="12" rx="6" fill="#5a3a20" stroke="{OUTL}" stroke-width="2.5"/>'
    return s


# ---------------------------------------------------------------- the weaver's courtyard
YARD_FLOOR = 1180
IWAN = (70, 520, 560, 1150)               # x0, top of the arch, x1, the iwan's raised floor
LOOM = (150, 700, 480, 1110)              # the loom in the iwan: x0, top beam, x1, bottom beam
HOUSE_DOOR = (630, 880, 760, 1150)
STORE_DOOR = (830, 860, 1010, 1180)       # the storeroom door at the right
POOL = (300, 1360, 800, 1520)             # the pool's near edge: x0, far edge y, x1, near edge y
YARD_MOON = (820, 300)
YARD = {"morning": dict(sky=[(0, "#8db6e0", 1), (0.6, "#d6e6f0", 1), (1, "#f8e4c4", 1)], wall=("#d6a878", "#b4835a"), shade=0.0, tint=None, pave=("#c4946a", "#9a6c48")),
        "day": dict(sky=[(0, "#6aa0dc", 1), (0.6, "#bcd8f0", 1), (1, "#eaf0f4", 1)], wall=("#dcb084", "#b88a5e"), shade=0.0, tint=None, pave=("#c89a6e", "#9c6e4a")),
        "dusk": dict(sky=[(0, "#4a4a8a", 1), (0.45, "#c46a6a", 1), (0.8, "#f4a86a", 1), (1, "#ffd498", 1)], wall=("#c08a64", "#8a5c42"), shade=0.25,
                     tint=("#6a2a3a", 0.16), pave=("#a8785a", "#6a4a38")),
        "night": dict(sky=[(0, "#0c1230", 1), (0.6, "#1e2a5a", 1), (1, "#34407a", 1)], wall=("#5a6488", "#3a4062"), shade=0.55,
                      tint=("#101a48", 0.35), pave=("#4a5070", "#2a2e48"))}


def yard_scale(y):
    """a person's scale for feet at y in yard()"""
    return 0.30 + (y - YARD_FLOOR) / (1700 - YARD_FLOOR) * 0.32


def yard(pal="morning", door_open=False, glow=0.0, lamps=False):
    P = YARD[pal]
    night = pal == "night"
    s = ("<defs>" + FILTERS + lg("ysky", P["sky"]) + lg("ywall", [(0, P["wall"][0], 1), (1, P["wall"][1], 1)]) +
         lg("ypave", [(0, P["pave"][0], 1), (1, P["pave"][1], 1)]) + lg("ywater", [(0, "#3aa0b0", 1), (1, "#1e6a80", 1)]) +
         lg("yiwan", [(0, "#3a2414", 1), (1, "#6a4428", 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#ysky)"/>'
    if night:
        mx, my = YARD_MOON
        s += stars(4401, 140, 560) + (f'<circle cx="{mx}" cy="{my}" r="150" fill="#dfe8ff" opacity="0.18" filter="url(#b40)"/>'
                                      f'<circle cx="{mx}" cy="{my}" r="58" fill="#f4f2e6"/><circle cx="{mx - 16}" cy="{my - 10}" r="12" fill="#dcd8c4" opacity="0.6"/>'
                                      f'<circle cx="{mx + 18}" cy="{my + 16}" r="8" fill="#dcd8c4" opacity="0.5"/>')
    elif pal == "dusk":
        s += clouds(W, 4402, [300, 380, 450], "#f08a7a", "#ffc49a", 0.5)
    else:
        s += clouds(W, 4403, [260, 360], "#ffffff", "#fff6ea", 0.55)
    # far roofs and a dome over the wall, a poplar
    s += (f'<path d="M 560 470 L 700 470 L 700 520 L 560 520 Z" fill="{P["wall"][1]}" opacity="0.8"/>'
          f'<path d="M 600 470 C 600 380, 690 360, 700 360 C 710 360, 800 380, 800 470 Z" fill="#4a8a9a" stroke="{OUTL}" stroke-width="3" opacity="0.85"/>'
          f'<path d="M 700 360 L 700 330" stroke="{OUTL}" stroke-width="4"/>')
    s += poplar(1000, 560, 260, "#4a6a3a" if not night else "#1a2430", "#33502a" if not night else "#10161e")
    # the facade (top at y 480), its brick cornice
    s += (f'<rect x="0" y="480" width="{W}" height="{YARD_FLOOR - 480}" fill="url(#ywall)"/>'
          + _plaster(4404, 0, 500, W, YARD_FLOOR, 70, "#6a4428", "#f0d0a0") +
          f'<rect x="0" y="470" width="{W}" height="34" fill="#9a6a44" stroke="{OUTL}" stroke-width="3"/>'
          + "".join(f'<rect x="{x}" y="476" width="22" height="22" fill="#7a5030" opacity="0.7"/>' for x in range(6, W, 40)))
    # the iwan: a deep pointed arch with a tiled frame, a raised floor, the loom inside
    x0, top, x1, fl = IWAN
    s += (f'<path d="{_pointed_arch(x0 - 30, x1 + 30, top - 40, fl)}" fill="#a87a52" stroke="{OUTL}" stroke-width="4"/>'
          f'<path d="{_pointed_arch(x0 - 14, x1 + 14, top - 20, fl)}" fill="#2a7a8a" stroke="{OUTL}" stroke-width="3"/>'
                    f'<path d="{_pointed_arch(x0, x1, top, fl)}" fill="url(#yiwan)" stroke="{OUTL}" stroke-width="4"/>')
    lx0, ly0, lx1, ly1 = LOOM
    s += loom(lx0, ly0, lx1, ly1, 0.42)
    s += (f'<path d="M {x0 - 40} {fl} L {x1 + 40} {fl} L {x1 + 60} {YARD_FLOOR} L {x0 - 60} {YARD_FLOOR} Z" fill="#9a7048" stroke="{OUTL}" stroke-width="4"/>'
          f'<path d="M {x0 - 50} {fl + 14} L {x1 + 50} {fl + 14}" stroke="#7a5034" stroke-width="3"/>')
    # the weaver's bench in front of the loom
    s += (f'<rect x="{lx0 + 40}" y="{ly1 - 6}" width="{lx1 - lx0 - 80}" height="22" rx="6" fill="#6a4426" stroke="{OUTL}" stroke-width="3"/>'
          f'<rect x="{lx0 + 56}" y="{ly1 + 14}" width="16" height="{fl - ly1 - 14}" fill="#4a2e18"/><rect x="{lx1 - 72}" y="{ly1 + 14}" width="16" height="{fl - ly1 - 14}" fill="#4a2e18"/>')
    # the house door with a little window above it, potted geraniums
    dx0, dy0, dx1, dy1 = HOUSE_DOOR
    s += (f'<path d="{_pointed_arch(dx0 - 16, dx1 + 16, dy0 - 70, dy1)}" fill="#8a5a36" stroke="{OUTL}" stroke-width="4"/>'
          f'<path d="{_pointed_arch(dx0, dx1, dy0 - 50, dy1)}" fill="#6a3e22" stroke="{OUTL}" stroke-width="4"/>'
          f'<path d="M {(dx0 + dx1) / 2:.0f} {dy0 - 30} L {(dx0 + dx1) / 2:.0f} {dy1}" stroke="{OUTL}" stroke-width="4"/>'
          + "".join(f'<circle cx="{(dx0 + dx1) / 2 + sd * 16:.0f}" cy="{(dy0 + dy1) / 2 + 10:.0f}" r="7" fill="#c8a050" stroke="{OUTL}" stroke-width="2"/>' for sd in (-1, 1)) +
          f'<path d="M 650 620 L 740 620 L 740 760 L 650 760 Z" fill="#3a2a1a" stroke="{OUTL}" stroke-width="4"/>'
          + "".join(f'<path d="M {650 + k * 18} 620 L {650 + k * 18} 760" stroke="#8a5a36" stroke-width="5"/>' for k in range(1, 5)) +
          "".join(f'<path d="M 650 {620 + k * 28} L 740 {620 + k * 28}" stroke="#8a5a36" stroke-width="5"/>' for k in range(1, 5)))
    for px in (600, 790):
        s += (f'<path d="M {px - 26} {YARD_FLOOR} L {px - 32} {YARD_FLOOR - 50} L {px + 32} {YARD_FLOOR - 50} L {px + 26} {YARD_FLOOR} Z" fill="#b8643a" stroke="{OUTL}" stroke-width="3"/>'
              + "".join(f'<circle cx="{px + dx}" cy="{YARD_FLOOR - 64 + dy}" r="{rr}" fill="{c}" stroke="{OUTL}" stroke-width="1.5"/>'
                        for dx, dy, rr, c in ((-18, 0, 14, "#3a6a2a"), (16, -6, 15, "#3a6a2a"), (0, -18, 14, "#4a7a32"), (-10, -24, 9, "#d8283a"), (12, -22, 9, "#e8384a"), (2, -36, 8, "#d8283a"))))
    # the storeroom door: a low old door under a brick arch, open (dark) or shut, light leaking under it
    sx0, sy0, sx1, sy1 = STORE_DOOR
    s += (f'<path d="{_pointed_arch(sx0 - 22, sx1 + 22, sy0 - 64, sy1)}" fill="#8a5434" stroke="{OUTL}" stroke-width="4"/>'
          + _bricks(sx0 - 22, sy0 - 20, sx1 + 22, sy1, 44, 22, "#b07a50", "#5a3420", 4405, 0.35) +
          f'<path d="{_pointed_arch(sx0, sx1, sy0 - 40, sy1)}" fill="#160c06" stroke="{OUTL}" stroke-width="4"/>')
    if not door_open:
        s += (f'<path d="{_pointed_arch(sx0 + 4, sx1 - 4, sy0 - 34, sy1)}" fill="#5a3a22" stroke="{OUTL}" stroke-width="3"/>'
              + "".join(f'<path d="M {sx0 + 4 + k * (sx1 - sx0 - 8) / 5:.0f} {sy0 - 20} L {sx0 + 4 + k * (sx1 - sx0 - 8) / 5:.0f} {sy1}" stroke="#3a2414" stroke-width="3"/>' for k in range(1, 5)) +
              f'<rect x="{sx0 + 4}" y="{sy0 + 60}" width="{sx1 - sx0 - 8}" height="16" fill="#3a2414"/><rect x="{sx0 + 4}" y="{sy1 - 90}" width="{sx1 - sx0 - 8}" height="16" fill="#3a2414"/>'
              f'<circle cx="{sx0 + 40}" cy="{(sy0 + sy1) / 2:.0f}" r="12" fill="none" stroke="#2a2a2a" stroke-width="5"/>')
    if glow > 0:
        s += (f'<rect x="{sx0 + 6}" y="{sy1 - 8}" width="{sx1 - sx0 - 12}" height="8" fill="#ffd870" opacity="{min(1, glow):.2f}"/>'
              f'<ellipse cx="{(sx0 + sx1) / 2:.0f}" cy="{sy1 + 10}" rx="{(sx1 - sx0) * 0.8:.0f}" ry="40" fill="#ffc850" opacity="{0.5 * glow:.2f}" filter="url(#b20)"/>'
              f'<path d="M {sx0 + 8} {sy0 - 30} L {sx0 + 8} {sy1}" stroke="#ffd870" stroke-width="3" opacity="{0.6 * glow:.2f}"/>')
    # the paving: bricks in perspective, the shadow line at the wall
    s += f'<path d="M -10 {YARD_FLOOR} L {W + 10} {YARD_FLOOR} L {W + 10} {H + 10} L -10 {H + 10} Z" fill="url(#ypave)"/>'
    vp = (540, 700)
    for k in range(-14, 15):
        xb = 540 + k * 120
        s += f'<path d="M {vp[0] + (xb - vp[0]) * (YARD_FLOOR - vp[1]) / (H - vp[1]):.0f} {YARD_FLOOR} L {xb} {H}" stroke="#7a5236" stroke-width="2.5" opacity="0.45"/>'
    y = YARD_FLOOR; dy = 22
    while y < H:
        s += f'<path d="M 0 {y:.0f} L {W} {y:.0f}" stroke="#7a5236" stroke-width="2.5" opacity="0.4"/>'
        y += dy; dy *= 1.12
    s += f'<rect x="0" y="{YARD_FLOOR}" width="{W}" height="14" fill="#000" opacity="0.2"/>'
    # the pool: a turquoise-tiled basin with water reflecting the sky
    px0, pfy, px1, pny = POOL
    s += (f'<path d="M {px0 + 40} {pfy} L {px1 - 40} {pfy} L {px1} {pny} L {px0} {pny} Z" fill="#2a8aa0" stroke="{OUTL}" stroke-width="5"/>'
          f'<path d="M {px0 + 58} {pfy + 16} L {px1 - 58} {pfy + 16} L {px1 - 22} {pny - 14} L {px0 + 22} {pny - 14} Z" fill="url(#ywater)"/>'
          f'<path d="M {px0 + 120} {pfy + 50} L {px1 - 200} {pfy + 50} M {px0 + 220} {pfy + 90} L {px1 - 120} {pfy + 90}" stroke="#bfeaf0" stroke-width="5" opacity="0.6" stroke-linecap="round"/>'
          f'<path d="M {px0} {pny} L {px1} {pny} L {px1} {pny + 34} L {px0} {pny + 34} Z" fill="#1e7088" stroke="{OUTL}" stroke-width="4"/>'
          + "".join(f'<path d="M {px0 + 20 + k * 46} {pny + 4} l 0 26" stroke="#e8f4f0" stroke-width="2" opacity="0.6"/>' for k in range(11)))
    if night:
        s += f'<ellipse cx="{YARD_MOON[0] - 300}" cy="{pfy + 60}" rx="40" ry="12" fill="#f4f2e6" opacity="0.6"/>'
    # the pomegranate tree at the left edge: a dark trunk, leaves, red fruit and flowers
    r = random.Random(4406)
    s += f'<path d="M 30 {YARD_FLOOR + 220} C 40 1100, 20 980, 60 860 L 90 870 C 64 990, 84 1110, 80 {YARD_FLOOR + 220} Z" fill="#4a3020" stroke="{OUTL}" stroke-width="4"/>'
    for k in range(34):
        x = r.uniform(-60, 230); y = r.uniform(560, 960); rr = r.uniform(34, 70)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.7:.0f}" fill="{r.choice(["#3a6a2a", "#2e5a22", "#4a7a32"])}" stroke="{OUTL}" stroke-width="2"/>'
    for k in range(9):
        x = r.uniform(-10, 210); y = r.uniform(620, 940)
        s += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#c8283a" stroke="{OUTL}" stroke-width="2.5"/>'
              f'<path d="M {x - 5:.0f} {y - 14:.0f} l 5 -8 l 5 8" fill="#c8283a" stroke="{OUTL}" stroke-width="2"/>')
    for k in range(10):
        x = r.uniform(-10, 220); y = r.uniform(580, 940)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#ff5a3a"/>'
    if lamps:      # strings of little lamps across the yard (the wedding)
        for k, (ya, yb) in enumerate(((560, 600), (640, 700))):
            pts = [(x, ya + (yb - ya) * math.sin(math.pi * x / W) + 30 * math.sin(math.pi * x / W)) for x in range(-20, W + 40, 60)]
            s += f'<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f'" stroke="#3a2414" stroke-width="2.5" fill="none"/>'
            for x, y in pts[1:-1]:
                col = ["#ffd870", "#ff9a5a", "#ffe8a0"][(int(x) // 60 + k) % 3]
                s += (f'<circle cx="{x:.0f}" cy="{y + 14:.0f}" r="26" fill="{col}" opacity="0.35" filter="url(#b6)"/>'
                      f'<circle cx="{x:.0f}" cy="{y + 14:.0f}" r="9" fill="{col}" stroke="{OUTL}" stroke-width="2"/>')
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    if night and glow > 0:       # the glow under the storeroom door stays warm over the night tint
        s += (f'<ellipse cx="{(sx0 + sx1) / 2:.0f}" cy="{sy1 + 6}" rx="{(sx1 - sx0) * 0.9:.0f}" ry="50" fill="#ffc850" opacity="{0.45 * glow:.2f}" filter="url(#b20)"/>'
              f'<rect x="{sx0 + 6}" y="{sy1 - 7}" width="{sx1 - sx0 - 12}" height="7" fill="#ffe090" opacity="{min(1, glow):.2f}"/>')
    return svg_render(s)


# ---------------------------------------------------------------- the maktab
MK_FLOOR = 1120
MK_WIN = (90, 380, 400, 900)              # the coloured-glass window at the left
MK_DAIS = (600, 1060, 1080, 1150)         # Molla Baji's low dais: x0, top y, x1, front y (her cushion at x ~820)
MK_DOOR = (930, 560, 1080, 1120)          # nothing: the door is off the picture at the left; kept for the scenes
MK = {"morning": dict(wall=("#efe4cc", "#d6c4a0"), beam="#fff0c0", beam_op=0.26, tint=None),
      "afternoon": dict(wall=("#ead6b4", "#c8ae86"), beam="#ffc880", beam_op=0.3, tint=("#a0501a", 0.08))}


def maktab(pal="morning"):
    P = MK[pal]
    s = ("<defs>" + FILTERS + lg("mw", [(0, P["wall"][0], 1), (1, P["wall"][1], 1)]) +
         lg("mfl", [(0, "#8a5a3a", 1), (1, "#6a4028", 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#mw)"/>' + _plaster(5501, 0, 200, W, MK_FLOOR, 50, "#a08060", "#ffffff", straw=False)
    # a wooden ceiling with beams
    s += '<rect x="0" y="0" width="1080" height="190" fill="#5a3a22"/>'
    s += "".join(f'<rect x="-10" y="{y}" width="1100" height="26" rx="10" fill="#6a4426" stroke="#2a1608" stroke-width="3"/>' for y in (30, 110))
    s += '<rect x="-10" y="176" width="1100" height="36" rx="8" fill="#7a5030" stroke="#2a1608" stroke-width="4"/>'
    # a blue-tiled dado along the bottom of the wall
    s += (f'<rect x="0" y="{MK_FLOOR - 170}" width="{W}" height="170" fill="#2a6a8a"/>'
          + "".join(f'<path d="M {x} {MK_FLOOR - 170} L {x} {MK_FLOOR}" stroke="#e8f0f0" stroke-width="2" opacity="0.5"/>' for x in range(0, W, 56)) +
          "".join(f'<path d="M {x + 28} {MK_FLOOR - 140} l 14 14 l -14 14 l -14 -14 Z" fill="#e8c070" opacity="0.8"/>' for x in range(0, W, 56)) +
          f'<rect x="0" y="{MK_FLOOR - 176}" width="{W}" height="10" fill="#7a5030"/>')
    # the window: a pointed frame with a lattice of small coloured panes, beams of light across the room
    x0, y0, x1, y1 = MK_WIN
    s += (f'<path d="{_pointed_arch(x0 - 22, x1 + 22, y0 - 30, y1 + 20)}" fill="#7a5030" stroke="#2a1608" stroke-width="4"/>'
          f'<path d="{_pointed_arch(x0, x1, y0, y1)}" fill="#fff4d0" stroke="#2a1608" stroke-width="3"/>')
    cols = ["#c8283a", "#2a5aa8", "#e8b830", "#2a8a5a", "#fff4d0"]
    rr = random.Random(5502)
    for yy in range(y0 + 40, y1, 46):
        for xx in range(x0 + 6, x1, 46):
            s += f'<rect x="{xx}" y="{yy}" width="40" height="40" fill="{rr.choice(cols)}" opacity="0.75"/>'
    s += f'<path d="{_pointed_arch(x0, x1, y0, y1)}" fill="none" stroke="#5a3a20" stroke-width="6"/>'
    s += "".join(f'<path d="M {xx} {y0 + 30} L {xx} {y1}" stroke="#5a3a20" stroke-width="6"/>' for xx in range(x0 + 46, x1, 46))
    s += "".join(f'<path d="M {x0} {yy} L {x1} {yy}" stroke="#5a3a20" stroke-width="6"/>' for yy in range(y0 + 86, y1, 46))
    s += (f'<path d="M {x0} {y0 + 60} L {x1} {y0 + 30} L {x1 + 520} {MK_FLOOR + 520} L {x0 + 300} {MK_FLOOR + 640} Z" fill="{P["beam"]}" opacity="{P["beam_op"]}" filter="url(#b20)"/>')
    # the niche with books and a book stand, a water jug on a little shelf
    s += (f'<path d="{_pointed_arch(560, 800, 330, 700)}" fill="#c8b490" stroke="#2a1608" stroke-width="4"/>'
          f'<path d="{_pointed_arch(576, 784, 350, 700)}" fill="#8a6a48"/>'
          f'<rect x="560" y="700" width="240" height="16" fill="#7a5030" stroke="#2a1608" stroke-width="3"/>')
    for k, (bw, bh, col) in enumerate(((26, 120, "#8a2a2a"), (22, 104, "#2a4a7a"), (30, 128, "#3a6a3a"), (24, 112, "#a8702a"), (28, 120, "#5a2a5a"), (22, 96, "#8a2a2a"))):
        bx = 590 + sum(w for w, _, _ in ((26, 0, 0), (22, 0, 0), (30, 0, 0), (24, 0, 0), (28, 0, 0), (22, 0, 0))[:k]) + 4 * k
        s += f'<rect x="{bx}" y="{700 - bh}" width="{bw}" height="{bh}" fill="{col}" stroke="#2a1608" stroke-width="2.5"/><rect x="{bx + 4}" y="{700 - bh + 14}" width="{bw - 8}" height="6" fill="#e8c070" opacity="0.7"/>'
    s += (f'<path d="M 470 520 L 540 520 L 540 534 L 470 534 Z" fill="#7a5030" stroke="#2a1608" stroke-width="2.5"/>'
          f'<path d="M 486 520 C 478 490, 486 470, 505 468 C 524 470, 532 490, 524 520 Z" fill="#3a7a8a" stroke="#2a1608" stroke-width="3"/>'
          f'<path d="M 498 468 L 498 450 L 512 450 L 512 468" fill="#3a7a8a" stroke="#2a1608" stroke-width="3"/>')
    # Molla Baji's dais: a low platform with a rug, a bolster and a cushion; her long switch against the wall
    dx0, dtop, dx1, dfr = MK_DAIS
    s += ('<path d="M 1040 560 L 1000 1060" stroke="#8a6a3a" stroke-width="8" stroke-linecap="round"/>')
    s += (f'<path d="M {dx0} {dtop} L {dx1 + 20} {dtop} L {dx1 + 20} {dfr} L {dx0 - 20} {dfr} Z" fill="#7a5030" stroke="#2a1608" stroke-width="4"/>'
          f'<path d="M {dx0 + 10} {dtop - 6} L {dx1 + 10} {dtop - 6} L {dx1 + 20} {dtop + 10} L {dx0} {dtop + 10} Z" fill="#8a2a3a" stroke="#2a1608" stroke-width="3"/>'
          f'<path d="M 700 1060 C 690 960, 720 900, 820 896 C 930 900, 960 960, 950 1060 Z" fill="#3a5a8a" stroke="#2a1608" stroke-width="4"/>'
          f'<path d="M 720 960 C 780 940, 880 940, 940 960" stroke="#e8c070" stroke-width="6" fill="none" opacity="0.8"/>')
    # the floor and a big red carpet with a medallion, low wooden book stands (rahle) for the girls
    s += f'<path d="M -10 {MK_FLOOR} L {W + 10} {MK_FLOOR} L {W + 10} {H + 10} L -10 {H + 10} Z" fill="url(#mfl)"/>'
    s += (f'<path d="M 40 {MK_FLOOR + 40} L 1040 {MK_FLOOR + 40} L 1180 {H} L -100 {H} Z" fill="#9a2a2a" stroke="#4a0e0e" stroke-width="5"/>'
          f'<path d="M 90 {MK_FLOOR + 80} L 990 {MK_FLOOR + 80} L 1100 {H - 30} L -20 {H - 30} Z" fill="none" stroke="#e8c070" stroke-width="12"/>'
          f'<path d="M 540 {MK_FLOOR + 220} L 760 {MK_FLOOR + 470} L 540 {MK_FLOOR + 720} L 320 {MK_FLOOR + 470} Z" fill="#1e2a5a" stroke="#e8c070" stroke-width="8"/>'
          f'<path d="M 540 {MK_FLOOR + 330} L 660 {MK_FLOOR + 470} L 540 {MK_FLOOR + 610} L 420 {MK_FLOOR + 470} Z" fill="#e8c070" opacity="0.8"/>')
    s += f'<rect x="0" y="{MK_FLOOR}" width="{W}" height="14" fill="#000" opacity="0.18"/>'
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    return svg_render(s)


def rahle(x, y, s=1.0, book=True):
    """a low folding wooden book stand (rahle) with an open book: its foot centre at (x, y)"""
    g = (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
         f'<path d="M -70 0 L 0 -90 L 70 0 L 50 0 L 0 -64 L -50 0 Z" fill="#8a5a30" stroke="{OUTL}" stroke-width="4"/>'
         f'<path d="M -80 -70 L 0 -110 L 80 -70 L 0 -40 Z" fill="#a86a3a" stroke="{OUTL}" stroke-width="4"/>')
    if book:
        g += (f'<path d="M -66 -78 L 0 -112 L 0 -60 L -66 -36 Z" fill="#f4ead2" stroke="{OUTL}" stroke-width="3"/>'
              f'<path d="M 66 -78 L 0 -112 L 0 -60 L 66 -36 Z" fill="#ece0c4" stroke="{OUTL}" stroke-width="3"/>'
              + "".join(f'<path d="M {-56 + 0} {-70 + k * 9 - 0} L {-10} {-92 + k * 9}" stroke="#5a4a3a" stroke-width="2" opacity="0.6"/>' for k in range(4)) +
              "".join(f'<path d="M 10 {-92 + k * 9} L 56 {-70 + k * 9}" stroke="#5a4a3a" stroke-width="2" opacity="0.6"/>' for k in range(4)))
    return g + "</g>"


# ---------------------------------------------------------------- the storeroom
ST_FLOOR = 1150
ST_WIN = (470, 330, 600, 430)             # a small high window (a hole in the wall with two bars)
JAR = (800, 1400, 540)                    # the big jar: centre x, base y, height (mouth at y 860, half width ~130)
ST = {"lamp": dict(wall=("#6a4a32", "#4a3020"), floor=("#5a3e2a", "#3a2618"), beam=None, tint=("#1a0e08", 0.25)),
      "moon": dict(wall=("#4a4a5a", "#2e2e3e"), floor=("#3e3a42", "#26222a"), beam="#b8c8f0", tint=("#0a1030", 0.3))}


def storeroom(pal="lamp", jar_lid=True, jar_light=0.0):
    P = ST[pal]
    s = ("<defs>" + FILTERS + lg("sw", [(0, P["wall"][1], 1), (0.5, P["wall"][0], 1), (1, P["wall"][1], 1)]) +
         lg("sf", [(0, P["floor"][0], 1), (1, P["floor"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#sw)"/>'
    s += _bricks(0, 160, W, ST_FLOOR, 70, 30, "#7a5a40", "#2e1e12", 6601, 0.45)
    s += _plaster(6602, 0, 160, W, ST_FLOOR, 40, "#2a1a10", "#a08060")
    # the low ceiling with poles
    s += '<rect x="0" y="0" width="1080" height="170" fill="#2a1a10"/>'
    s += "".join(f'<path d="M {x} 0 L {x + 8} 170" stroke="#3a2614" stroke-width="3" opacity="0.7"/>' for x in range(0, 1080, 16))
    s += "".join(f'<circle cx="{x}" cy="160" r="16" fill="#4a3018" stroke="#1a0e06" stroke-width="3"/>' for x in range(50, 1080, 130))
    # the high little window
    x0, y0, x1, y1 = ST_WIN
    sky = "#2a3a6a" if pal == "moon" else "#1a1a2e"
    s += (f'<rect x="{x0 - 12}" y="{y0 - 12}" width="{x1 - x0 + 24}" height="{y1 - y0 + 24}" rx="8" fill="#3a2414"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{sky}"/>'
                    f'<path d="M {x0 + 43} {y0} L {x0 + 43} {y1} M {x0 + 87} {y0} L {x0 + 87} {y1}" stroke="#2a1a10" stroke-width="8"/>')
    if P["beam"]:
        s += (f'<path d="M {x0} {y0} L {x1} {y0} L {x1 + 140} {ST_FLOOR + 260} L {x0 - 120} {ST_FLOOR + 260} Z" fill="{P["beam"]}" opacity="0.16" filter="url(#b20)"/>'
              f'<ellipse cx="{(x0 + x1) / 2 + 10:.0f}" cy="{ST_FLOOR + 250}" rx="190" ry="40" fill="{P["beam"]}" opacity="0.18" filter="url(#b12)"/>')
    # shelves of pots and jars on the left wall, garlic and dried herbs hanging, sacks on the floor
    for sy in (560, 820):
        s += f'<rect x="20" y="{sy}" width="380" height="18" fill="#6a4426" stroke="#1a0e06" stroke-width="3"/>'
        r = random.Random(sy)
        x = 40
        while x < 380:
            w = r.uniform(40, 70); h = r.uniform(50, 110); col = r.choice(["#a8643a", "#8a4a2a", "#3a6a7a", "#b88a4a", "#6a3a22"])
            s += (f'<path d="M {x:.0f} {sy} C {x - 4:.0f} {sy - h * 0.6:.0f}, {x + w * 0.1:.0f} {sy - h:.0f}, {x + w * 0.3:.0f} {sy - h:.0f} L {x + w * 0.7:.0f} {sy - h:.0f} '
                  f'C {x + w * 0.9:.0f} {sy - h:.0f}, {x + w + 4:.0f} {sy - h * 0.6:.0f}, {x + w:.0f} {sy} Z" fill="{col}" stroke="#1a0e06" stroke-width="3"/>'
                  f'<rect x="{x + w * 0.28:.0f}" y="{sy - h - 10:.0f}" width="{w * 0.44:.0f}" height="12" fill="{col}" stroke="#1a0e06" stroke-width="2.5"/>')
            x += w + r.uniform(6, 16)
    s += '<path d="M 470 180 L 470 220 M 520 180 L 520 260" stroke="#7a6a4a" stroke-width="3"/>'
    for k in range(5):
        s += f'<ellipse cx="{470 + (k % 2) * 6}" cy="{230 + k * 26}" rx="16" ry="14" fill="#efe6d0" stroke="#2a1a10" stroke-width="2"/>'
    s += '<path d="M 520 260 C 500 300, 540 330, 512 360 M 520 260 C 534 300, 506 340, 530 380" stroke="#6a7a3a" stroke-width="6" fill="none"/>'
    for k, (sx, sh) in enumerate(((60, 170), (190, 150))):
        s += (f'<path d="M {sx} {ST_FLOOR + 60} C {sx - 10} {ST_FLOOR - sh * 0.6}, {sx + 20} {ST_FLOOR - sh}, {sx + 60} {ST_FLOOR - sh} C {sx + 100} {ST_FLOOR - sh}, {sx + 130} {ST_FLOOR - sh * 0.6}, {sx + 120} {ST_FLOOR + 60} Z" '
              f'fill="#c8b088" stroke="#2a1a10" stroke-width="4"/>'
              f'<path d="M {sx + 40} {ST_FLOOR - sh + 4} C {sx + 50} {ST_FLOOR - sh - 22}, {sx + 70} {ST_FLOOR - sh - 22}, {sx + 80} {ST_FLOOR - sh + 4}" stroke="#8a7a5a" stroke-width="5" fill="none"/>')
    # the floor
    s += f'<path d="M -10 {ST_FLOOR} L {W + 10} {ST_FLOOR} L {W + 10} {H + 10} L -10 {H + 10} Z" fill="url(#sf)"/>'
    r = random.Random(6604)
    for _ in range(40):
        x = r.uniform(0, W); y = r.uniform(ST_FLOOR + 20, H)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(10, 40):.0f}" ry="{r.uniform(3, 9):.0f}" fill="#1a0e06" opacity="0.2"/>'
    s += f'<rect x="0" y="{ST_FLOOR}" width="{W}" height="16" fill="#000" opacity="0.25"/>'
    # the big jar (khom) on a ring of stones
    jx, jb, jh = JAR
    s += f'<ellipse cx="{jx}" cy="{jb + 10}" rx="{jh * 0.42:.0f}" ry="{jh * 0.07:.0f}" fill="#4a3a30" stroke="#1a0e06" stroke-width="3"/>'
    s += jar_svg(jx, jb, jh, light=jar_light)
    if jar_lid:
        s += jar_lid_svg(jx, jb - jh - 6, jh * 0.24 + 26)
    if P["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{P["tint"][0]}" opacity="{P["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- the well at night
WELL = (540, 1010, 250)                   # the opening: centre x, front rim y, half width
WELL_BACK = 930                           # the back rim y


def _willow(x, y, h, seed, col, dark, trunk=None):
    """a weeping willow; trunk: the trunk's colour (default: the dark leaf colour, as at night)"""
    r = random.Random(seed)
    if not trunk:
        s = (f'<path d="M {x - 50} {y} C {x - 30} {y - h * 0.3}, {x - 60} {y - h * 0.55}, {x - 10} {y - h * 0.7} L {x + 30} {y - h * 0.7} '
             f'C {x + 10} {y - h * 0.5}, {x + 50} {y - h * 0.3}, {x + 60} {y} Z" fill="{dark}"/>')
    else:            # by day: a gnarled trunk that narrows and forks into branches under the leaves
        s = (f'<path d="M {x - 70} {y} C {x - 40} {y - 30}, {x - 34} {y - h * 0.2:.0f}, {x - 40} {y - h * 0.36:.0f} C {x - 46} {y - h * 0.48:.0f}, {x - 90} {y - h * 0.6:.0f}, {x - 130} {y - h * 0.72:.0f} '
             f'L {x - 104} {y - h * 0.74:.0f} C {x - 60} {y - h * 0.64:.0f}, {x - 20} {y - h * 0.56:.0f}, {x - 4} {y - h * 0.62:.0f} C {x + 4} {y - h * 0.68:.0f}, {x + 2} {y - h * 0.74:.0f}, {x - 2} {y - h * 0.8:.0f} '
             f'L {x + 24} {y - h * 0.8:.0f} C {x + 26} {y - h * 0.7:.0f}, {x + 30} {y - h * 0.64:.0f}, {x + 50} {y - h * 0.6:.0f} C {x + 80} {y - h * 0.62:.0f}, {x + 110} {y - h * 0.68:.0f}, {x + 140} {y - h * 0.74:.0f} '
             f'L {x + 150} {y - h * 0.7:.0f} C {x + 110} {y - h * 0.6:.0f}, {x + 50} {y - h * 0.5:.0f}, {x + 40} {y - h * 0.36:.0f} C {x + 34} {y - h * 0.2:.0f}, {x + 44} {y - 30}, {x + 76} {y} Z" '
             f'fill="{trunk}" stroke="{OUTL}" stroke-width="4" stroke-linejoin="round"/>')
        s += "".join(f'<path d="M {x - 24 + k * 16} {y - 8} C {x - 30 + k * 18} {y - h * 0.15:.0f}, {x - 22 + k * 16} {y - h * 0.3:.0f}, {x - 14 + k * 12} {y - h * 0.42:.0f}" '
                     f'stroke="#2a1a10" stroke-width="3" fill="none" opacity="0.45"/>' for k in range(4))
        s += f'<ellipse cx="{x + 6}" cy="{y - h * 0.24:.0f}" rx="9" ry="14" fill="#2a1a10" opacity="0.6"/>'

    for k in range(60):
        a = r.uniform(-1.3, 1.3); cx = x + math.sin(a) * h * 0.45; cy = y - h * 0.72 + abs(a) * h * 0.12
        L = r.uniform(h * 0.25, h * 0.55)
        s += f'<path d="M {cx:.0f} {cy:.0f} C {cx + r.uniform(-30, 30):.0f} {cy + L * 0.4:.0f}, {cx + r.uniform(-20, 20):.0f} {cy + L * 0.8:.0f}, {cx + r.uniform(-10, 10):.0f} {cy + L:.0f}" stroke="{r.choice((col, dark))}" stroke-width="{r.uniform(5, 10):.0f}" fill="none" stroke-linecap="round"/>'
    for k in range(18):
        cx = x + r.uniform(-h * 0.4, h * 0.4); cy = y - h * r.uniform(0.62, 0.9)
        s += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r.uniform(50, 90):.0f}" ry="{r.uniform(30, 50):.0f}" fill="{r.choice((col, dark))}"/>'
    return s


def _stones(x0, x1, ytop, ybot, seed, col, dark, light, rows=3, curve=0.0, cx=540, hw=250):
    """rows of rounded stones between ytop and ybot, bent down at the sides by `curve` (the curved front of the well)"""
    r = random.Random(seed); s = ""
    rh = (ybot - ytop) / rows
    for k in range(rows):
        x = x0 - (30 if k % 2 else 0)
        while x < x1:
            w = r.uniform(70, 110)
            u = ((x + w / 2) - cx) / hw
            dy = curve * (1 - min(1, u * u)) if curve else 0
            y = ytop + k * rh + dy
            s += (f'<rect x="{x + 3:.0f}" y="{y + 3:.0f}" width="{w - 6:.0f}" height="{rh - 6:.0f}" rx="16" fill="{r.choice((col, dark, col))}" stroke="#14100e" stroke-width="3"/>'
                  f'<path d="M {x + 12:.0f} {y + 9:.0f} L {x + w - 20:.0f} {y + 9:.0f}" stroke="{light}" stroke-width="4" opacity="0.5" stroke-linecap="round"/>')
            x += w
    return s


# the well's colours: "night" (part 1's hook, keep as it is), "day" and "windy" (part 2: the meadow by day, the day of the wind)
WELL_PAL = {
    "night": dict(sky=[(0, "#060a1e", 1), (0.55, "#141e48", 1), (0.8, "#26346a", 1)], hills=("#1a2440", "#141c34"), ground=("#1a2a30", "#0a1418"),
                  willow=("#1e3a3a", "#122626"), tufts=("#16302a", "#2a4a3a"), post="#3a2a1c", post_hi="#5a4430", bar="#4a3424", pulley="#5a4430",
                  hub="#1a1008", rope="#8a7a5a", back="#3a3a44", rim="#5a5a66", hole="#030306", rim_hi="#7a7a88", bucket="#5a4026",
                  handle="#2a2a2a", front="#44444e", stones=("#5a5a66", "#3a3a46", "#9a9aaa"), lip="#6a6a78", lip_hi="#a8a8b8",
                  near="#0c1a1c", near_tufts=("#10241e", "#1e3a30")),
    "day": dict(sky=[(0, "#5a92d4", 1), (0.55, "#a8cceb", 1), (0.8, "#e6efe8", 1)], hills=("#7ea65c", "#62904a"), ground=("#78a648", "#4a7a2c"),
                willow=("#5e8e3a", "#3e6a28"), tufts=("#4a7a2c", "#8ab84a"), post="#6a4a2c", post_hi="#9a7a50", bar="#7a5434", pulley="#8a6a44",
                hub="#3a2414", rope="#c8b48a", back="#86868e", rim="#a6a6ae", hole="#08080c", rim_hi="#d4d4dc", bucket="#8a5a30",
                handle="#3a3a3a", front="#8a8a92", stones=("#a2a2aa", "#7c7c86", "#dcdce4"), lip="#b2b2ba", lip_hi="#eeeef4",
                near="#4e7e2c", near_tufts=("#3e6a24", "#7aa846")),
    "windy": dict(sky=[(0, "#56688a", 1), (0.55, "#97a8bc", 1), (0.8, "#cfd8dc", 1)], hills=("#6e9056", "#557a42"), ground=("#6c9444", "#42702a"),
                  willow=("#54803a", "#386028"), tufts=("#42702a", "#7ea844"), post="#60442a", post_hi="#8a6e4a", bar="#6e4c30", pulley="#7a5e3e",
                  hub="#3a2414", rope="#b8a47e", back="#7c7c84", rim="#9a9aa2", hole="#08080c", rim_hi="#c4c4cc", bucket="#7e5230",
                  handle="#3a3a3a", front="#80808a", stones=("#96969e", "#72727c", "#ccccd4"), lip="#a6a6ae", lip_hi="#e0e0e8",
                  near="#466e2a", near_tufts=("#386024", "#6e9a40")),
}


def well(pal="night"):
    cx, rim, hw = WELL
    C = WELL_PAL[pal]
    s = ("<defs>" + FILTERS + lg("wsky", C["sky"]) + lg("wgr", [(0, C["ground"][0], 1), (1, C["ground"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#wsky)"/>'
    if pal == "night":
        s += stars(7701, 220, 900)
    else:
        s += clouds(W, 7708, [260, 380, 520], "#ffffff" if pal == "day" else "#c4cad6", "#fff8ee" if pal == "day" else "#e4e8f0", 0.6)
        s += f'<path d="{ridge(W, 930, 150, 7709, rough=0.4)}" fill="{"#9ab0c8" if pal == "day" else "#8a96a8"}" opacity="0.8"/>'
    s += f'<path d="{hill(W, 960, 120, 7702)}" fill="{C["hills"][0]}"/><path d="{hill(W, 1010, 90, 7703)}" fill="{C["hills"][1]}"/>'
    s += f'<path d="M -10 1000 C 300 980, 700 990, 1090 1000 L 1090 {H} L -10 {H} Z" fill="url(#wgr)"/>'
    s += _willow(130, 1060, 900, 7704, *C["willow"], trunk=None if pal == "night" else "#5a4430")
    s += grass_tufts(7705, 1000, 1150, 60, *C["tufts"])
    if pal != "night":           # poppies and daisies in the grass
        r = random.Random(7710)
        for k in range(40):
            x = r.uniform(0, W); y = r.uniform(1010, 1160)
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3, 6):.1f}" fill="{r.choice(["#e8342a", "#ffffff", "#f6d84a", "#e8342a"])}"/>'
    # the posts, the crossbar, the pulley and the rope
    for px in (cx - hw - 20, cx + hw + 20):
        s += (f'<rect x="{px - 16}" y="560" width="32" height="{rim - 520}" fill="{C["post"]}" stroke="#0e0806" stroke-width="4"/>'
              f'<path d="M {px - 10} 600 L {px - 10} {rim}" stroke="{C["post_hi"]}" stroke-width="5" opacity="0.6"/>')
    s += (f'<rect x="{cx - hw - 60}" y="540" width="{2 * hw + 120}" height="34" rx="10" fill="{C["bar"]}" stroke="#0e0806" stroke-width="4"/>'
          f'<circle cx="{cx}" cy="592" r="34" fill="{C["pulley"]}" stroke="#0e0806" stroke-width="4"/><circle cx="{cx}" cy="592" r="9" fill="{C["hub"]}"/>'
          f'<path d="M {cx + 28} 600 L {cx + 28} {WELL_BACK + 20}" stroke="{C["rope"]}" stroke-width="5"/>')
    # the back half of the wall and the dark opening
    s += (f'<path d="M {cx - hw - 20} {rim - 10} C {cx - hw - 20} {WELL_BACK - 70}, {cx + hw + 20} {WELL_BACK - 70}, {cx + hw + 20} {rim - 10} Z" fill="{C["back"]}" stroke="#0e0c10" stroke-width="4"/>'
          f'<ellipse cx="{cx}" cy="{(rim + WELL_BACK) / 2 - 10:.0f}" rx="{hw + 6}" ry="{(rim - WELL_BACK) / 2 + 30:.0f}" fill="{C["rim"]}" stroke="#0e0c10" stroke-width="4"/>'
          f'<ellipse cx="{cx}" cy="{(rim + WELL_BACK) / 2 - 6:.0f}" rx="{hw - 20}" ry="{(rim - WELL_BACK) / 2 + 12:.0f}" fill="{C["hole"]}"/>')
    s += f'<path d="M {cx - hw + 10} {WELL_BACK + 8} C {cx - 100} {WELL_BACK - 20}, {cx + 100} {WELL_BACK - 20}, {cx + hw - 10} {WELL_BACK + 8}" stroke="{C["rim_hi"]}" stroke-width="5" fill="none" opacity="0.5"/>'
    # a wooden bucket on the rim at the right
    s += (f'<path d="M {cx + hw - 70} {WELL_BACK + 20} L {cx + hw - 64} {WELL_BACK - 50} L {cx + hw + 6} {WELL_BACK - 50} L {cx + hw + 12} {WELL_BACK + 20} Z" fill="{C["bucket"]}" stroke="#0e0806" stroke-width="4"/>'
          f'<path d="M {cx + hw - 64} {WELL_BACK - 50} C {cx + hw - 56} {WELL_BACK - 110}, {cx + hw - 2} {WELL_BACK - 110}, {cx + hw + 6} {WELL_BACK - 50}" stroke="{C["handle"]}" stroke-width="4" fill="none"/>')
    return svg_render(s)


def well_front(pal="night"):
    """the front half of the well's wall and the grass in front of it (a fg layer: transparent above the rim)"""
    cx, rim, hw = WELL
    C = WELL_PAL[pal]
    s = "<defs>" + FILTERS + "</defs>"
    wall = (f"M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40} "
            f"L {cx + hw + 24} {rim + 300} C {cx + hw - 20} {rim + 360}, {cx - hw + 20} {rim + 360}, {cx - hw - 24} {rim + 300} Z")
    s += f'<path d="{wall}" fill="{C["front"]}" stroke="#0e0c10" stroke-width="5"/>'
    s += f'<clipPath id="wclip"><path d="{wall}"/></clipPath><g clip-path="url(#wclip)">'
    s += _stones(cx - hw - 40, cx + hw + 40, rim - 20, rim + 380, 7706, *C["stones"], rows=5, curve=30, cx=cx, hw=hw)
    s += '</g>'
    s += (f'<path d="M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40}" stroke="{C["lip"]}" stroke-width="22" fill="none"/>'
          f'<path d="M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40}" stroke="#0e0c10" stroke-width="3" fill="none" transform="translate(0,-11)"/>'
          f'<path d="M {cx - hw} {rim - 30} C {cx - hw + 40} {rim + 22}, {cx} {rim + 30}, {cx + 60} {rim + 22}" stroke="{C["lip_hi"]}" stroke-width="5" fill="none" opacity="0.45" transform="translate(0,-14)"/>')
    s += f'<path d="M -10 {rim + 330} C 300 {rim + 300}, 700 {rim + 320}, 1090 {rim + 300} L 1090 {H} L -10 {H} Z" fill="{C["near"]}"/>'
    s += grass_tufts(7707, rim + 260, H - 200, 70, *C["near_tufts"])
    if pal != "night":
        r = random.Random(7711)
        for k in range(30):
            x = r.uniform(0, W); y = r.uniform(rim + 330, H - 100)
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(5, 9):.1f}" fill="{r.choice(["#e8342a", "#ffffff", "#f6d84a"])}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- part 2: the meadow by the stream
MEADOW_FLOOR = 1180                       # the near bank of the stream: people stand at feet y 1300-1650 (meadow_scale(y))
MEADOW_WELL = (905, 1236, 66)             # the old well in the meadow at the right: centre x, front rim y, half width
MEADOW_WILLOW = (150, 1150)               # the big willow by the stream at the left (trunk foot)
MD = {"day": dict(sky=[(0, "#5e96d8", 1), (0.5, "#b0d2ee", 1), (0.75, "#eef2e2", 1)], cloud=("#ffffff", "#fff8ee", 0.62), mount=("#93a8c6", "#7088a8"),
                  snow="#f4f6fa", hills=("#8db462", "#71994c"), far="#7aa850", grass=("#86b04e", "#4e7e2c"), water=("#a6dcea", "#3c8ca4"),
                  willow=("#5e8e3a", "#3e6a28"), tufts=("#4a7a2c", "#9ac458"), tint=None, glow=None),
      "sunset": dict(sky=[(0, "#46508e", 1), (0.42, "#e0806a", 1), (0.66, "#ffc48a", 1), (0.78, "#ffe0aa", 1)], cloud=("#f08a7a", "#ffc49a", 0.55),
                     mount=("#a07c98", "#7e5c7c"), snow="#ffd8c4", hills=("#a0a052", "#82843c"), far="#94983e", grass=("#9aa246", "#5a6a28"),
                     water=("#f6c098", "#8a6a7e"), willow=("#5a6a2a", "#3a4a1c"), tufts=("#5a6a28", "#c4b45a"), tint=("#8a3a2a", 0.12),
                     glow=(860, 760)),
      "windy": dict(sky=[(0, "#56688a", 1), (0.5, "#98a8bc", 1), (0.75, "#d2d8da", 1)], cloud=("#c4cad6", "#e8ecf4", 0.72), mount=("#7c889a", "#5c687a"),
                    snow="#e8ecf0", hills=("#7a9c5a", "#5e8044"), far="#6e9448", grass=("#7aa04a", "#46722a"), water=("#8cb2be", "#3a6a7c"),
                    willow=("#54803a", "#386028"), tufts=("#42702a", "#86ac4a"), tint=("#26364a", 0.07), glow=None)}


def meadow_scale(y):
    """a person's scale for feet at y in meadow()"""
    return 0.30 + (y - MEADOW_FLOOR) / (1700 - MEADOW_FLOOR) * 0.32


def _mountains(seed, base, amp, n=9):
    r = random.Random(seed)
    pts = [(-60 + (W + 120) * i / n, base - amp * r.uniform(0.35, 1.0)) for i in range(n + 1)]
    return pts


def _small_well(cx, rim, hw, C, night=False):
    """the old well far away: a round stone wall, two posts, a crossbar, a little bucket"""
    h = hw * 0.9
    s = ""
    for px in (cx - hw - 6, cx + hw + 6):
        s += f'<rect x="{px - 6:.0f}" y="{rim - h * 2.6:.0f}" width="12" height="{h * 2.6:.0f}" fill="#6a4a2c" stroke="{OUTL}" stroke-width="2.5"/>'
    s += (f'<rect x="{cx - hw - 22:.0f}" y="{rim - h * 2.75:.0f}" width="{2 * hw + 44:.0f}" height="14" rx="5" fill="#7a5434" stroke="{OUTL}" stroke-width="2.5"/>'
          f'<circle cx="{cx}" cy="{rim - h * 2.5:.0f}" r="10" fill="#8a6a44" stroke="{OUTL}" stroke-width="2"/>'
          f'<path d="M {cx + 8} {rim - h * 2.45:.0f} L {cx + 8} {rim - h * 0.5:.0f}" stroke="#c8b48a" stroke-width="2.5"/>')
    s += (f'<ellipse cx="{cx}" cy="{rim - h * 0.45:.0f}" rx="{hw + 4}" ry="{h * 0.32:.0f}" fill="#a6a6ae" stroke="{OUTL}" stroke-width="2.5"/>'
          f'<ellipse cx="{cx}" cy="{rim - h * 0.45:.0f}" rx="{hw - 8}" ry="{h * 0.2:.0f}" fill="#141418"/>'
          f'<path d="M {cx - hw - 4} {rim - h * 0.45:.0f} L {cx - hw - 4} {rim + h * 0.5:.0f} C {cx - hw * 0.4} {rim + h * 0.75:.0f}, {cx + hw * 0.4} {rim + h * 0.75:.0f}, '
          f'{cx + hw + 4} {rim + h * 0.5:.0f} L {cx + hw + 4} {rim - h * 0.45:.0f} C {cx + hw * 0.4} {rim - h * 0.1:.0f}, {cx - hw * 0.4} {rim - h * 0.1:.0f}, {cx - hw - 4} {rim - h * 0.45:.0f} Z" '
          f'fill="#8a8a92" stroke="{OUTL}" stroke-width="2.5"/>')
    r = random.Random(int(cx))
    for k in range(3):
        yy = rim - h * 0.2 + k * h * 0.26
        x = cx - hw - 4 + (k % 2) * 12
        while x < cx + hw:
            w = r.uniform(18, 28)
            s += f'<path d="M {x:.0f} {yy:.0f} L {x:.0f} {yy + h * 0.24:.0f}" stroke="#5a5a62" stroke-width="2" opacity="0.7"/>'
            x += w
        s += f'<path d="M {cx - hw - 4} {yy:.0f} C {cx - hw * 0.4} {yy + h * 0.24:.0f}, {cx + hw * 0.4} {yy + h * 0.24:.0f}, {cx + hw + 4} {yy:.0f}" stroke="#5a5a62" stroke-width="2" fill="none" opacity="0.7"/>'
    s += (f'<path d="M {cx + hw - 30} {rim - h * 0.5:.0f} L {cx + hw - 27} {rim - h * 0.95:.0f} L {cx + hw + 2} {rim - h * 0.95:.0f} L {cx + hw + 5} {rim - h * 0.5:.0f} Z" '
          f'fill="#8a5a30" stroke="{OUTL}" stroke-width="2"/>')
    return s


def meadow(pal="day"):
    """the meadow by the stream where the girl takes the cow: snowy mountains and green hills far away, a village and poplars, the stream
    winding across (y ~1110-1200), the big willow at the left `MEADOW_WILLOW`, the old well at the right `MEADOW_WELL`, poppies; people at
    feet y 1300-1650 (meadow_scale), lifted with a zoom ~1.12-1.3 about y 1900; pal day / sunset / windy"""
    C = MD[pal]
    r = random.Random(7801)
    s = ("<defs>" + FILTERS + lg("msky", C["sky"]) + lg("mgr", [(0, C["grass"][0], 1), (1, C["grass"][1], 1)]) +
         lg("mwat", [(0, C["water"][0], 1), (1, C["water"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#msky)"/>'
    if C["glow"]:
        gx, gy = C["glow"]
        s += (f'<circle cx="{gx}" cy="{gy}" r="260" fill="#ffd8a0" opacity="0.45" filter="url(#b40)"/>'
              f'<circle cx="{gx}" cy="{gy}" r="70" fill="#fff0c8" opacity="0.9"/>')
    s += clouds(W, 7802, [250, 340, 470, 560], *C["cloud"])
    # far mountains with snow on the peaks
    pts = _mountains(7803, 900, 260)
    d = f"M -60 1100 L " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " L 1140 1100 Z"
    s += f'<path d="{d}" fill="{C["mount"][0]}"/>'
    for i in range(1, len(pts) - 1):
        (xa, ya), (x, y), (xb, yb) = pts[i - 1], pts[i], pts[i + 1]
        if y < ya and y < yb:                      # a peak: a cap of snow down its two slopes
            u = 0.28
            s += (f'<path d="M {x:.0f} {y:.0f} L {x + (xb - x) * u:.0f} {y + (yb - y) * u:.0f} L {x + (xb - x) * u * 0.6:.0f} {y + (yb - y) * u + 18:.0f} '
                  f'L {x + (xb - x) * u * 0.2:.0f} {y + (yb - y) * u * 0.7 + 4:.0f} L {x - (x - xa) * u * 0.3:.0f} {y + (ya - y) * u + 14:.0f} '
                  f'L {x - (x - xa) * u:.0f} {y + (ya - y) * u:.0f} Z" fill="{C["snow"]}" opacity="0.9"/>')
    s += f'<path d="{ridge(W, 960, 90, 7804, rough=0.5)}" fill="{C["mount"][1]}" opacity="0.75"/>'
    # green hills, the far meadow
    s += f'<path d="{hill(W, 1010, 100, 7805)}" fill="{C["hills"][0]}"/>'
    s += f'<path d="{hill(W, 1060, 70, 7806)}" fill="{C["hills"][1]}"/>'
    # a far village with poplars on the hill at the right
    from bgs import flat_house
    for x, w, h in ((640, 60, 34), (708, 48, 40), (764, 66, 30)):
        s += flat_house(x, 1032, w, h, wall="#c8a478", shade="#a07e58", roof="#7a5a3e")
    for px in (610, 690, 750, 840, 300, 330):
        s += poplar(px, 1046, r.uniform(90, 130), col=C["willow"][0], dark=C["willow"][1])
    s += f'<path d="M -40 1070 C 300 1060, 700 1080, 1120 1066 L 1120 1220 L -40 1220 Z" fill="{C["far"]}"/>'
    # the stream, winding from the left across to the right, with its banks
    top = [(-40, 1112), (200, 1118), (420, 1132), (620, 1128), (840, 1146), (1120, 1150)]
    bot = [(1120, 1196), (860, 1192), (640, 1176), (420, 1182), (200, 1166), (-40, 1162)]
    d = "M " + " L ".join(f"{x} {y}" for x, y in top + bot) + " Z"
    s += f'<path d="M -40 1104 C 300 1112, 700 1124, 1120 1142 L 1120 1204 C 700 1186, 300 1176, -40 1170 Z" fill="#6a5a3a" opacity="0.5"/>'
    s += f'<path d="{d}" fill="url(#mwat)" stroke="#2a4a3a" stroke-width="3"/>'
    for k in range(40):
        u = r.random(); x = -20 + u * 1120; y0 = 1118 + 30 * u; y = y0 + r.uniform(4, 40)
        s += f'<path d="M {x:.0f} {y:.0f} q 18 -3 36 0" stroke="#f0fafa" stroke-width="2.4" fill="none" opacity="{r.uniform(0.3, 0.7):.2f}"/>'
    for k, (x, y) in enumerate(((330, 1160), (390, 1166), (452, 1170))):        # stepping stones
        s += boulder(x, y, 16, seed=7810 + k, col="#8a8a80", dark="#5a5a52", lit="#c0c0b4")
    # the near meadow
    s += f'<path d="M -40 1166 C 200 1172, 420 1188, 640 1182 C 860 1198, 1000 1200, 1120 1200 L 1120 1940 L -40 1940 Z" fill="url(#mgr)"/>'
    s += f'<path d="M -40 1166 C 200 1172, 420 1188, 640 1182 C 860 1198, 1000 1200, 1120 1200" stroke="#3e6a28" stroke-width="5" fill="none" opacity="0.6"/>'
    # the big willow by the stream at the left
    wx, wy = MEADOW_WILLOW
    s += _willow(wx, wy, 760, 7807, *C["willow"], trunk="#5a4430" if pal != "sunset" else "#4a3424")
    # the old well at the right, a little stone wall and its posts
    s += _small_well(*MEADOW_WELL, C)
    s += grass_tufts(7808, 1190, 1900, 90, *C["tufts"])
    for k in range(70):        # poppies, daisies, yellow flowers
        x = r.uniform(0, W); y = r.uniform(1196, 1900); sc = 0.6 + (y - 1196) / 700
        col = r.choice(["#e8342a", "#e8342a", "#ffffff", "#f6d84a"])
        s += (f'<path d="M {x:.0f} {y + 10 * sc:.0f} l 0 {-16 * sc:.0f}" stroke="#3e6a28" stroke-width="{2 * sc:.1f}"/>'
              f'<circle cx="{x:.0f}" cy="{y - 8 * sc:.0f}" r="{4.5 * sc:.1f}" fill="{col}"/>')
    if C["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{C["tint"][0]}" opacity="{C["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- part 2: the bottom of the well
WB_FLOOR = 1240                           # the back of the floor (people at feet y 1330-1480, scale ~0.5-0.58; lift with a zoom about y 1900)
WB_DOOR = (412, 700, 668, 1262)           # the div's little door in the wall: x0, top of the arch, x1, sill y
WB_BEAM = (540, 210)                      # where the beam of daylight from the opening far above is centred (x, half width at the floor)


def well_bottom(pal="dim"):
    """the dry bottom of the deep well: the curved stone wall all round, moss and roots, a beam of daylight falling from the opening far
    above onto the floor, and in the wall an old little wooden door `WB_DOOR` with warm light leaking round it (the div's house); cobwebs,
    a cracked pot; pal dim"""
    r = random.Random(7901)
    x0, top, x1, sill = WB_DOOR
    s = ("<defs>" + FILTERS + lg("wbw", [(0, "#14161c", 1), (0.5, "#2a2c34", 1), (1, "#1c1c22", 1)]) +
         lg("wbf", [(0, "#2a2a2c", 1), (1, "#121214", 1)]) +
         lg("wbbeam", [(0, "#dff0ff", 0.5), (0.7, "#c8dcf0", 0.18), (1, "#c8dcf0", 0.1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#wbw)"/>'
    # stone courses of the round wall: they bend up at the sides above the eye (y 900) and down below it
    eye = 900
    for k in range(-16, 16):
        y = eye + k * 46
        bend = (y - eye) * 0.22
        s += f'<path d="M -20 {y - bend:.0f} Q 540 {y + bend * 0.6:.0f} 1100 {y - bend:.0f}" stroke="#0a0a0e" stroke-width="4" fill="none" opacity="0.8"/>'
        x = -40 + (k % 2) * 40
        while x < W + 40:
            w = r.uniform(80, 130)
            u = (x - 540) / 560
            yy = y - bend * (u * u) + bend * 0.6 * (1 - u * u)
            col = r.choice(["#3a3a42", "#33343c", "#40404a", "#2c2d34"])
            s += (f'<path d="M {x + 4:.0f} {yy + 4:.0f} L {x + w - 4:.0f} {yy + 4:.0f} L {x + w - 4:.0f} {yy + 42:.0f} L {x + 4:.0f} {yy + 42:.0f} Z" fill="{col}" opacity="0.85"/>'
                  f'<path d="M {x + 10:.0f} {yy + 10:.0f} L {x + w - 16:.0f} {yy + 10:.0f}" stroke="#5a5c66" stroke-width="3" opacity="0.4"/>')
            if r.random() < 0.18:     # moss
                s += f'<ellipse cx="{x + w / 2:.0f}" cy="{yy + 40:.0f}" rx="{w * 0.4:.0f}" ry="9" fill="#3a5a2a" opacity="0.7"/>'
            x += w
    # the darkness gathers at the sides of the round wall
    s += (f'<rect x="0" y="0" width="260" height="{H}" fill="#000" opacity="0.35" filter="url(#b40)"/>'
          f'<rect x="{W - 260}" y="0" width="260" height="{H}" fill="#000" opacity="0.35" filter="url(#b40)"/>')
    # roots hanging from the cracks
    for k in range(9):
        x = r.uniform(60, 1020); y = r.uniform(80, 520); L = r.uniform(120, 300)
        s += f'<path d="M {x:.0f} {y:.0f} c {r.uniform(-30, 30):.0f} {L * 0.3:.0f}, {r.uniform(-30, 30):.0f} {L * 0.6:.0f}, {r.uniform(-20, 20):.0f} {L:.0f}" stroke="#4a3626" stroke-width="{r.uniform(4, 8):.0f}" fill="none" stroke-linecap="round"/>'
    # the floor: damp earth and pebbles, a puddle
    s += f'<path d="M -20 {WB_FLOOR} Q 540 {WB_FLOOR - 40} 1100 {WB_FLOOR} L 1100 {H + 20} L -20 {H + 20} Z" fill="url(#wbf)"/>'
    for k in range(70):
        x = r.uniform(0, W); y = r.uniform(WB_FLOOR + 10, H)
        rr = r.uniform(5, 16) * (0.6 + (y - WB_FLOOR) / 700)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.55:.0f}" fill="{r.choice(["#4a4a50", "#3a3a40", "#5a5a60"])}" stroke="#0a0a0c" stroke-width="2"/>'
    s += f'<ellipse cx="760" cy="1560" rx="150" ry="34" fill="#1a2a3a" opacity="0.8"/><ellipse cx="740" cy="1552" rx="90" ry="12" fill="#8ab0d0" opacity="0.25"/>'
    # the door: a rough stone arch, an old door of planks with iron bands and a ring, light leaking through the cracks
    m = (x0 + x1) / 2
    s += f'<path d="{_pointed_arch(x0 - 40, x1 + 40, top - 46, sill + 4)}" fill="#4a4a52" stroke="#0a0a0c" stroke-width="5"/>'
    s += _bricks(x0 - 40, top - 30, x1 + 40, sill, 56, 30, "#5a5a62", "#1a1a1e", 7902, 0.5)
    s += f'<path d="{_pointed_arch(x0 - 6, x1 + 6, top - 8, sill + 4)}" fill="#ffb84a" opacity="0.9"/>'
    s += f'<path d="{_pointed_arch(x0 - 18, x1 + 18, top - 22, sill + 6)}" fill="#ffa040" opacity="0.35" filter="url(#b20)"/>'
    s += f'<path d="{_pointed_arch(x0, x1, top, sill)}" fill="#5a3a22" stroke="#120a06" stroke-width="5"/>'
    for k in range(1, 5):
        xx = x0 + k * (x1 - x0) / 5
        s += f'<path d="M {xx:.0f} {top + 40:.0f} L {xx:.0f} {sill}" stroke="#ffc060" stroke-width="3" opacity="0.7"/><path d="M {xx - 3:.0f} {top + 40:.0f} L {xx - 3:.0f} {sill}" stroke="#2a180c" stroke-width="3"/>'
    for yy in (top + 150, sill - 120):
        s += (f'<rect x="{x0 + 2}" y="{yy}" width="{x1 - x0 - 4}" height="22" fill="#2a2a2e" stroke="#0a0a0c" stroke-width="3"/>'
              + "".join(f'<circle cx="{x0 + 24 + j * (x1 - x0 - 48) / 4:.0f}" cy="{yy + 11}" r="5" fill="#6a6a70"/>' for j in range(5)))
    s += (f'<circle cx="{m + 70:.0f}" cy="{(top + sill) / 2 + 40:.0f}" r="22" fill="none" stroke="#1a1a1e" stroke-width="8"/>'
          f'<circle cx="{m + 70:.0f}" cy="{(top + sill) / 2 + 40:.0f}" r="22" fill="none" stroke="#7a7a80" stroke-width="3"/>'
          f'<path d="M {m - 70:.0f} {(top + sill) / 2 + 30:.0f} m -7 0 a 7 7 0 1 1 14 0 l 5 26 l -24 0 Z" fill="#ffd070"/>')
    s += f'<rect x="{x0 + 6}" y="{sill - 6}" width="{x1 - x0 - 12}" height="8" fill="#ffd070"/>'
    s += f'<ellipse cx="{m:.0f}" cy="{sill + 20}" rx="{(x1 - x0) * 0.75:.0f}" ry="40" fill="#ffb050" opacity="0.4" filter="url(#b20)"/>'
    # cobwebs in the corners of the arch, a cracked pot by the door
    for sd, cx_ in ((-1, x0 - 30), (1, x1 + 30)):
        cy_ = top + 120
        for j in range(5):
            a = math.radians(-90 - sd * (10 + j * 18))
            s += f'<path d="M {cx_} {cy_} l {110 * math.cos(a):.0f} {110 * math.sin(a) * -1 + 60:.0f}" stroke="#c8c8d0" stroke-width="1.6" opacity="0.5"/>'
        for j in range(1, 4):
            s += f'<path d="M {cx_} {cy_ - 22 * j} q {-sd * 30 * j} {14 * j} {-sd * 46 * j} {38 * j}" stroke="#c8c8d0" stroke-width="1.4" fill="none" opacity="0.45"/>'
    s += (f'<path d="M 790 1330 C 760 1290, 770 1236, 806 1222 L 860 1222 C 896 1236, 906 1290, 876 1330 Z" fill="#7a4a2a" stroke="#0a0604" stroke-width="4"/>'
          f'<path d="M 812 1222 l 8 30 l -10 22 l 14 26" stroke="#0a0604" stroke-width="3" fill="none"/>'
          f'<path d="M 800 1222 L 866 1222 L 870 1210 L 796 1210 Z" fill="#5a3418" stroke="#0a0604" stroke-width="3"/>')
    # the beam of daylight from far above, falling on the floor in front of the door
    bx, bw = WB_BEAM
    s += f'<path d="M {bx - 70} -10 L {bx + 70} -10 L {bx + bw} {WB_FLOOR + 260} L {bx - bw} {WB_FLOOR + 260} Z" fill="url(#wbbeam)" filter="url(#b12)"/>'
    s += f'<ellipse cx="{bx}" cy="{WB_FLOOR + 240}" rx="{bw + 40}" ry="70" fill="#dceeff" opacity="0.18" filter="url(#b20)"/>'
    return svg_render(s)


# ---------------------------------------------------------------- part 3: the old she-div's house under the well
DH_FLOOR = 1180                           # the foot of the back wall: people at feet y 1300-1650 (house_scale(y)); lift with a zoom about y 1900
DH_HEARTH = (60, 640, 430, 1172)          # the clay hearth at the left: x0, top of its hood, x1, the floor of the fire box
DH_FIRE = (245, 1150)                     # where the scenes draw the fire (clean house)
DH_DOOR = (462, 836, 622, 1186)           # the little door to the well, at the back: x0, top of the arch, x1, sill
DH_SHELVES = (690, 1062, (700, 870))      # the shelves at the right: x0, x1, the boards' y
DH_BED = (700, 1040, 1080, 1212)          # the old bed at the back right: x0, top of the heap of quilts, x1, foot
DH_LAMP = (560, 452)                      # the hanging oil lamp's flame
DH = {"messy": dict(wall=("#5e4c3c", "#3c3026"), floor=("#4c3e30", "#251c14"), vault="#1e1712", tint=("#141c2c", 0.28)),
      "clean": dict(wall=("#7e6046", "#54402e"), floor=("#6e563c", "#3a2c1e"), vault="#2a2018", tint=("#ff9a40", 0.05))}


def house_scale(y):
    """a person's scale for feet at y in div_house()"""
    return 0.30 + (y - DH_FLOOR) / (1700 - DH_FLOOR) * 0.32


def _pot(x, base, h, col="#a8643a", dark="#6a3a1e", kind=0, tilt=0.0, broken=False):
    """a clay pot / jar / bowl standing on its base at (x, base): kind 0 a round pot, 1 a tall jar with a neck, 2 a wide bowl, 3 a jug"""
    w = h * (0.8 if kind == 0 else (0.55 if kind == 1 else (1.5 if kind == 2 else 0.6)))
    if kind == 2:
        d = f"M {x - w / 2:.0f} {base - h:.0f} C {x - w / 2:.0f} {base - h * 0.1:.0f}, {x + w / 2:.0f} {base - h * 0.1:.0f}, {x + w / 2:.0f} {base - h:.0f} Z"
    elif kind == 1:
        d = (f"M {x - w * 0.22:.0f} {base - h:.0f} L {x - w * 0.22:.0f} {base - h * 0.82:.0f} C {x - w * 0.7:.0f} {base - h * 0.7:.0f}, {x - w * 0.6:.0f} {base - h * 0.1:.0f}, "
             f"{x - w * 0.3:.0f} {base:.0f} L {x + w * 0.3:.0f} {base:.0f} C {x + w * 0.6:.0f} {base - h * 0.1:.0f}, {x + w * 0.7:.0f} {base - h * 0.7:.0f}, "
             f"{x + w * 0.22:.0f} {base - h * 0.82:.0f} L {x + w * 0.22:.0f} {base - h:.0f} Z")
    else:
        d = (f"M {x - w * 0.3:.0f} {base - h:.0f} C {x - w * 0.75:.0f} {base - h * 0.8:.0f}, {x - w * 0.62:.0f} {base - h * 0.05:.0f}, {x - w * 0.25:.0f} {base:.0f} "
             f"L {x + w * 0.25:.0f} {base:.0f} C {x + w * 0.62:.0f} {base - h * 0.05:.0f}, {x + w * 0.75:.0f} {base - h * 0.8:.0f}, {x + w * 0.3:.0f} {base - h:.0f} Z")
    o = f'<g transform="rotate({tilt:.1f},{x:.0f},{base:.0f})"><path d="{d}" fill="{col}" stroke="{OUTL}" stroke-width="3"/>'
    o += f'<path d="M {x - w * 0.3:.0f} {base - h * 0.75:.0f} C {x - w * 0.45:.0f} {base - h * 0.5:.0f}, {x - w * 0.4:.0f} {base - h * 0.3:.0f}, {x - w * 0.28:.0f} {base - h * 0.18:.0f}" stroke="#f0c090" stroke-width="4" fill="none" opacity="0.35"/>'
    o += f'<ellipse cx="{x:.0f}" cy="{base - h:.0f}" rx="{w * (0.5 if kind == 2 else 0.3):.0f}" ry="{h * 0.07 + 2:.0f}" fill="{dark}" stroke="{OUTL}" stroke-width="2.5"/>'
    if kind == 3:      # a handle
        o += f'<path d="M {x + w * 0.3:.0f} {base - h * 0.85:.0f} C {x + w * 0.9:.0f} {base - h * 0.85:.0f}, {x + w * 0.9:.0f} {base - h * 0.4:.0f}, {x + w * 0.45:.0f} {base - h * 0.4:.0f}" stroke="{OUTL}" stroke-width="7" fill="none"/>' \
             f'<path d="M {x + w * 0.3:.0f} {base - h * 0.85:.0f} C {x + w * 0.9:.0f} {base - h * 0.85:.0f}, {x + w * 0.9:.0f} {base - h * 0.4:.0f}, {x + w * 0.45:.0f} {base - h * 0.4:.0f}" stroke="{col}" stroke-width="3.5" fill="none"/>'
    if broken:         # a jagged bite out of the rim and a crack
        o += (f'<path d="M {x - w * 0.1:.0f} {base - h - 4:.0f} l 10 26 l 12 -12 l 10 22 l 8 -36 Z" fill="#2a1c12"/>'
              f'<path d="M {x + w * 0.05:.0f} {base - h * 0.8:.0f} l -8 20 l 10 16 l -6 22" stroke="{OUTL}" stroke-width="2.5" fill="none"/>')
    return o + '</g>'


def _cobweb(cx, cy, sd, size=150, op=0.5):
    """a cobweb in a corner: (cx, cy) the corner, sd +1 opens to the right, -1 to the left"""
    o = ""
    for j in range(6):
        a = math.radians(4 + j * 17)
        o += f'<path d="M {cx} {cy} l {sd * size * math.cos(a):.0f} {size * math.sin(a):.0f}" stroke="#d8d4cc" stroke-width="1.8" opacity="{op}"/>'
    for k in range(1, 5):
        rr = size * k / 5
        pts = [(cx + sd * rr * math.cos(math.radians(4 + j * 17)), cy + rr * math.sin(math.radians(4 + j * 17))) for j in range(6)]
        o += f'<path d="M ' + " Q ".join(f"{(pts[i][0] + pts[i + 1][0]) / 2 - sd * 6:.0f} {(pts[i][1] + pts[i + 1][1]) / 2 - 4:.0f} {pts[i + 1][0]:.0f} {pts[i + 1][1]:.0f}" if i else f"{pts[0][0]:.0f} {pts[0][1]:.0f}" for i in range(len(pts) - 1)).replace("M Q", "M") + f'" stroke="#d8d4cc" stroke-width="1.4" fill="none" opacity="{op * 0.9:.2f}"/>'
    return o


def div_house(pal="messy"):
    """the old she-div's house under the well: a low earthen room with stones in its walls and roots hanging from the vault, a clay hearth
    at the left `DH_HEARTH` (the fire at `DH_FIRE`, drawn by the scenes in the clean house), the little door to the well at the back
    `DH_DOOR`, shelves at the right `DH_SHELVES` over an old bed `DH_BED`, an oil lamp hanging from the vault `DH_LAMP`; the floor from
    `DH_FLOOR` 1180, people at feet y 1300-1650 (house_scale), lifted with a zoom ~1.12-1.25 about y 1900.
    pal "messy": cold and dim, pots broken and scattered, rags, dust, cobwebs, the cauldron upset, the shelves crooked; "clean": swept,
    pots in rows on the shelves, herbs hanging, the bed made, a kilim on the floor, the hearth glowing (the scenes add the fire)"""
    C = DH[pal]; clean = pal == "clean"
    r = random.Random(8101)
    s = ("<defs>" + FILTERS + lg("dhw", [(0, C["wall"][0], 1), (1, C["wall"][1], 1)]) + lg("dhf", [(0, C["floor"][0], 1), (1, C["floor"][1], 1)]) +
         lg("dhv", [(0, "#000000", 1), (1, C["vault"], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#dhw)"/>'
    # stones set in the earthen wall, and patches of daub
    s += _plaster(8102, 0, 300, W, DH_FLOOR, 60, "#3a2a1c", "#a8865e", straw=True)
    for k in range(46):
        x = r.uniform(-20, W + 20); y = r.uniform(330, DH_FLOOR - 30); rr = r.uniform(16, 40)
        s += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.7:.0f}" fill="{r.choice(["#7a6a5a", "#6a5a4c", "#8a7a68"])}" stroke="{OUTL}" stroke-width="2.5" opacity="0.85"/>'
              f'<path d="M {x - rr * 0.5:.0f} {y - rr * 0.35:.0f} q {rr * 0.4:.0f} -6 {rr * 0.8:.0f} 0" stroke="#c8b8a0" stroke-width="3" fill="none" opacity="0.4"/>')
    # the vault: a dark earthen ceiling bending down at the sides, roots hanging from it
    s += f'<path d="M -20 -20 L {W + 20} -20 L {W + 20} 420 C 900 250, 180 250, -20 420 Z" fill="url(#dhv)"/>'
    s += f'<path d="M -20 420 C 180 250, 900 250, {W + 20} 420" stroke="{OUTL}" stroke-width="5" fill="none" opacity="0.7"/>'
    for k in range(14):
        x = r.uniform(30, W - 30); y0 = 300 + 90 * abs(x - 540) / 540 - 10; L = r.uniform(90, 230)
        s += (f'<path d="M {x:.0f} {y0:.0f} c {r.uniform(-25, 25):.0f} {L * 0.35:.0f}, {r.uniform(-25, 25):.0f} {L * 0.7:.0f}, {r.uniform(-15, 15):.0f} {L:.0f}" '
              f'stroke="#4a3424" stroke-width="{r.uniform(4, 8):.0f}" fill="none" stroke-linecap="round"/>')
    # the oil lamp hanging from the vault
    lx, ly = DH_LAMP
    s += oil_lamp(lx, ly, chain=ly - 290)
    # the clay hearth: a hood up the wall, a big arched fire box, a raised clay sill
    x0, top, x1, fb = DH_HEARTH
    m = (x0 + x1) / 2
    s += (f'<path d="M {m - 70:.0f} {top - 300} L {m + 70:.0f} {top - 300} L {m + 90:.0f} {top} L {x1} {top + 150} L {x1} {fb + 20} L {x0} {fb + 20} L {x0} {top + 150} L {m - 90:.0f} {top} Z" '
          f'fill="#a8784e" stroke="{OUTL}" stroke-width="5"/>'
          f'<path d="M {m - 60:.0f} {top - 300} L {m - 76:.0f} {top} L {x0 + 14} {top + 150} L {x0 + 14} {fb + 20} L {x0} {fb + 20} L {x0} {top + 150} L {m - 90:.0f} {top} Z" fill="#7a5434" opacity="0.6"/>'
          + _plaster(8103, x0, top - 300, x1, fb, 14, "#6a4428", "#e0b080", straw=False) +
          f'<path d="M {x0 - 10} {top + 140} L {x1 + 10} {top + 140} L {x1 + 10} {top + 170} L {x0 - 10} {top + 170} Z" fill="#8a5e3a" stroke="{OUTL}" stroke-width="4"/>')
    bx0, bx1, btop = x0 + 50, x1 - 50, top + 290
    box = _pointed_arch(bx0, bx1, btop, fb)
    if clean:
        s += (f'<path d="{box}" fill="#2a1208" stroke="{OUTL}" stroke-width="5"/>'
              f'<path d="{_pointed_arch(bx0 + 16, bx1 - 16, btop + 30, fb)}" fill="#c8501e" opacity="0.55" filter="url(#b20)"/>'
              f'<ellipse cx="{m:.0f}" cy="{fb - 20}" rx="{(bx1 - bx0) * 0.45:.0f}" ry="40" fill="#ffb040" opacity="0.6" filter="url(#b12)"/>'
              f'<circle cx="{m:.0f}" cy="{fb - 120}" r="260" fill="#ff9a40" opacity="0.18" filter="url(#b40)"/>')
        # the cauldron hanging over the fire on a chain
        s += (f'<path d="M {m:.0f} {btop + 20} L {m:.0f} {fb - 150}" stroke="#2a2a2a" stroke-width="5"/>'
              f'<path d="M {m - 70:.0f} {fb - 150} C {m - 86:.0f} {fb - 60}, {m + 86:.0f} {fb - 60}, {m + 70:.0f} {fb - 150} Z" fill="#1e1e22" stroke="{OUTL}" stroke-width="4"/>'
              f'<ellipse cx="{m:.0f}" cy="{fb - 150}" rx="74" ry="14" fill="#2e2e34" stroke="{OUTL}" stroke-width="3"/>'
              f'<path d="M {m - 50:.0f} {fb - 128} C {m - 40:.0f} {fb - 100}, {m - 20:.0f} {fb - 90}, {m:.0f} {fb - 88}" stroke="#ff8a3a" stroke-width="4" fill="none" opacity="0.5"/>')
    else:
        s += (f'<path d="{box}" fill="#1a1410" stroke="{OUTL}" stroke-width="5"/>'
              f'<path d="M {bx0 + 20} {fb - 4} C {m - 40:.0f} {fb - 40}, {m + 40:.0f} {fb - 46}, {bx1 - 20} {fb - 4} Z" fill="#6a6660" opacity="0.9"/>'
              + "".join(f'<path d="M {m - 70 + k * 30:.0f} {fb - 10} l {r.uniform(-20, 20):.0f} -{r.uniform(10, 26):.0f}" stroke="#2a2018" stroke-width="7" stroke-linecap="round"/>' for k in range(5)))
    s += f'<path d="M {x0 - 20} {fb + 20} L {x1 + 20} {fb + 20} L {x1 + 30} {DH_FLOOR + 8} L {x0 - 30} {DH_FLOOR + 8} Z" fill="#9a6c44" stroke="{OUTL}" stroke-width="4"/>'
    # the little door to the well, at the back
    dx0, dtop, dx1, dsill = DH_DOOR
    s += (f'<path d="{_pointed_arch(dx0 - 30, dx1 + 30, dtop - 40, dsill)}" fill="#6a5a4a" stroke="{OUTL}" stroke-width="4"/>'
          + _bricks(dx0 - 30, dtop - 20, dx1 + 30, dsill, 42, 24, "#8a7a68", "#3a2e24", 8104, 0.5) +
          f'<path d="{_pointed_arch(dx0, dx1, dtop, dsill)}" fill="#5a3a22" stroke="{OUTL}" stroke-width="4"/>'
          + "".join(f'<path d="M {dx0 + k * (dx1 - dx0) / 4:.0f} {dtop + 30} L {dx0 + k * (dx1 - dx0) / 4:.0f} {dsill}" stroke="#3a2414" stroke-width="3"/>' for k in range(1, 4)) +
          f'<rect x="{dx0 + 2}" y="{dtop + 90}" width="{dx1 - dx0 - 4}" height="14" fill="#2a2a2e"/><rect x="{dx0 + 2}" y="{dsill - 80}" width="{dx1 - dx0 - 4}" height="14" fill="#2a2a2e"/>'
          f'<circle cx="{dx0 + 30}" cy="{(dtop + dsill) / 2 + 20:.0f}" r="12" fill="none" stroke="#2a2a2e" stroke-width="5"/>')
    # the shelves at the right, and the bed under them
    sx0, sx1, boards = DH_SHELVES
    for j, by in enumerate(boards):
        tilt = 0 if clean else (5 if j == 0 else -3)
        s += (f'<g transform="rotate({tilt},{(sx0 + sx1) / 2:.0f},{by})"><rect x="{sx0}" y="{by}" width="{sx1 - sx0}" height="22" fill="#6a4a2c" stroke="{OUTL}" stroke-width="3"/>'
              f'<path d="M {sx0 + 30} {by + 22} l 14 34 M {sx1 - 30} {by + 22} l -14 34" stroke="#4a3018" stroke-width="9"/></g>')
    if clean:
        k = 0
        for by in boards:
            x = sx0 + 34
            while x < sx1 - 30:
                kind = [0, 1, 2, 3, 0, 1][k % 6]; h = [58, 84, 34, 64, 50, 76][k % 6]
                col = ["#b86a3a", "#a85a32", "#d0a060", "#8a5a8a", "#4a7aa0", "#b87a3a"][k % 6]
                s += _pot(x + 20, by, h, col, "#4a2a14", kind)
                x += [62, 52, 86, 58, 56, 50][k % 6] + 8; k += 1
        for x in range(sx0 + 40, sx1 - 20, 64):      # bunches of herbs and garlic under the top board
            s += (f'<path d="M {x} {boards[0] + 22} l 0 30" stroke="#6a5a3a" stroke-width="3"/>'
                  + "".join(f'<path d="M {x} {boards[0] + 50} l {dx} 60" stroke="{c}" stroke-width="7" stroke-linecap="round"/>' for dx, c in ((-14, "#5a7a3a"), (0, "#6a8a42"), (14, "#4a6a30")))
                  if (x // 64) % 2 else f'<path d="M {x} {boards[0] + 22} l 0 26" stroke="#6a5a3a" stroke-width="3"/>' + "".join(
                      f'<circle cx="{x + dx}" cy="{boards[0] + 62 + dy}" r="13" fill="#efe8d8" stroke="{OUTL}" stroke-width="2"/>' for dx, dy in ((-10, 0), (10, 4), (0, 18))))
    else:
        s += _pot(sx0 + 70, boards[0] - 2, 56, "#8a5a3a", "#3a2414", 0, tilt=8, broken=True)
        s += _pot(sx0 + 250, boards[1] + 4, 70, "#7a4a2a", "#3a2414", 1, tilt=-4)
        s += _pot(sx1 - 60, boards[1] - 4, 30, "#a08060", "#3a2414", 2, tilt=-10, broken=True)
        s += _cobweb(sx1 - 6, boards[0] + 24, -1, 120, 0.55)
    bx0_, btop_, bx1_, bfoot = DH_BED
    s += (f'<rect x="{bx0_}" y="{btop_ + 70}" width="{bx1_ - bx0_ + 20}" height="{bfoot - btop_ - 70}" fill="#5a3a20" stroke="{OUTL}" stroke-width="4"/>'
          f'<rect x="{bx0_ + 10}" y="{bfoot - 30}" width="24" height="40" fill="#4a2e18" stroke="{OUTL}" stroke-width="3"/>')
    if clean:
        s += (f'<path d="M {bx0_ - 6} {btop_ + 80} C {bx0_ + 20} {btop_ + 20}, {bx1_ - 40} {btop_ + 16}, {bx1_ + 20} {btop_ + 40} L {bx1_ + 20} {btop_ + 96} L {bx0_ - 6} {btop_ + 96} Z" '
              f'fill="#8a3a3a" stroke="{OUTL}" stroke-width="4"/>'
              f'<path d="M {bx0_ + 10} {btop_ + 70} L {bx1_} {btop_ + 70}" stroke="#e0b060" stroke-width="6" stroke-dasharray="18 10"/>'
              f'<ellipse cx="{bx1_ - 60}" cy="{btop_ + 30}" rx="70" ry="30" fill="#e8dcc0" stroke="{OUTL}" stroke-width="3"/>'
              f'<path d="M {bx0_ + 30} {btop_ + 50} L {bx0_ + 190} {btop_ + 40} L {bx0_ + 200} {btop_ + 66} L {bx0_ + 34} {btop_ + 74} Z" fill="#3a5a8a" stroke="{OUTL}" stroke-width="3"/>')
    else:
        for k in range(7):        # a heap of ragged quilts and rags
            x = r.uniform(bx0_ - 20, bx1_ - 60); y = r.uniform(btop_ - 10, btop_ + 60); w_ = r.uniform(110, 200)
            col = r.choice(["#6a4a5a", "#5a5a3a", "#7a4a3a", "#4a4a5a", "#8a6a4a"])
            s += (f'<path d="M {x:.0f} {y + 40:.0f} C {x + 20:.0f} {y - 10:.0f}, {x + w_ * 0.6:.0f} {y + 10:.0f}, {x + w_:.0f} {y - 4:.0f} L {x + w_ - 10:.0f} {y + 70:.0f} '
                  f'C {x + w_ * 0.6:.0f} {y + 90:.0f}, {x + 30:.0f} {y + 80:.0f}, {x:.0f} {y + 40:.0f} Z" fill="{col}" stroke="{OUTL}" stroke-width="3"/>'
                  f'<path d="M {x + 20:.0f} {y + 30:.0f} q {w_ * 0.3:.0f} 10 {w_ * 0.6:.0f} -4" stroke="#2a1a14" stroke-width="2.5" fill="none" opacity="0.6"/>')
        s += (f'<path d="M {bx0_ + 20} {bfoot - 8} C {bx0_ - 20} {bfoot + 40}, {bx0_ - 90} {bfoot + 60}, {bx0_ - 140} {bfoot + 70} L {bx0_ - 120} {bfoot + 96} '
              f'C {bx0_ - 60} {bfoot + 90}, {bx0_} {bfoot + 70}, {bx0_ + 50} {bfoot + 30} Z" fill="#6a4a5a" stroke="{OUTL}" stroke-width="3"/>')
    # the floor
    s += f'<path d="M -20 {DH_FLOOR} L {W + 20} {DH_FLOOR} L {W + 20} {H + 20} L -20 {H + 20} Z" fill="url(#dhf)"/>'
    s += f'<rect x="0" y="{DH_FLOOR}" width="{W}" height="18" fill="#000" opacity="0.25"/>'
    for k in range(50):
        x = r.uniform(0, W); y = r.uniform(DH_FLOOR + 20, H); rr = r.uniform(4, 10) * (0.6 + (y - DH_FLOOR) / 600)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.5:.0f}" fill="#2a2018" opacity="0.5"/>'
    if clean:
        # a kilim on the swept floor: red ground, indigo border, a row of diamonds
        k0, k1, ky0, ky1 = 210, 870, 1270, 1500
        s += (f'<path d="M {k0 + 40} {ky0} L {k1 - 40} {ky0} L {k1 + 30} {ky1} L {k0 - 30} {ky1} Z" fill="#a8302a" stroke="{OUTL}" stroke-width="4"/>'
              f'<path d="M {k0 + 58} {ky0 + 14} L {k1 - 58} {ky0 + 14} L {k1 + 4} {ky1 - 16} L {k0 - 4} {ky1 - 16} Z" fill="none" stroke="#2a3a6a" stroke-width="14"/>'
              + "".join(f'<path d="M {k0 + 60 + j * 104} {(ky0 + ky1) / 2:.0f} l 40 -50 l 40 50 l -40 50 Z" fill="#e8c060" stroke="#2a3a6a" stroke-width="4"/>' for j in range(6)) +
              "".join(f'<path d="M {k0 - 30 + j * 26} {ky1} l -4 16" stroke="#e8dcc0" stroke-width="3"/>' for j in range(30)))
        # a broom leaning by the hearth, a basket of wool
        s += (f'<path d="M {x1 + 40} {DH_FLOOR - 340} L {x1 + 62} {DH_FLOOR + 40}" stroke="#8a5a2e" stroke-width="9"/>'
              f'<path d="M {x1 + 46} {DH_FLOOR - 60} L {x1 + 30} {DH_FLOOR + 50} L {x1 + 100} {DH_FLOOR + 50} L {x1 + 76} {DH_FLOOR - 60} Z" fill="#d8b860" stroke="{OUTL}" stroke-width="3"/>')
    else:
        # dust, rags, broken crockery, an upset cauldron, a tipped stool, a broom on the floor, spilled grain
        for k in range(9):
            x = r.uniform(40, W - 40); y = r.uniform(DH_FLOOR + 40, 1640)
            s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(60, 130):.0f}" ry="{r.uniform(14, 26):.0f}" fill="#8a7a66" opacity="0.32" filter="url(#b6)"/>'
        s += (f'<path d="M 560 {DH_FLOOR + 110} C 640 {DH_FLOOR + 70}, 760 {DH_FLOOR + 90}, 800 {DH_FLOOR + 140} L 720 {DH_FLOOR + 170} C 680 {DH_FLOOR + 150}, 600 {DH_FLOOR + 150}, 560 {DH_FLOOR + 110} Z" '
              f'fill="#5a4a6a" stroke="{OUTL}" stroke-width="3"/>')
        s += (f'<g transform="rotate(-70,{x1 + 70},{DH_FLOOR + 90})"><path d="M {x1 + 10} {DH_FLOOR + 10} C {x1 - 6} {DH_FLOOR + 100}, {x1 + 146} {DH_FLOOR + 100}, {x1 + 130} {DH_FLOOR + 10} Z" '
              f'fill="#1e1e22" stroke="{OUTL}" stroke-width="4"/><ellipse cx="{x1 + 70}" cy="{DH_FLOOR + 10}" rx="62" ry="12" fill="#2e2e34" stroke="{OUTL}" stroke-width="3"/></g>'
              f'<path d="M {x1 + 120} {DH_FLOOR + 140} C {x1 + 180} {DH_FLOOR + 130}, {x1 + 230} {DH_FLOOR + 150}, {x1 + 260} {DH_FLOOR + 170}" stroke="#4a4038" stroke-width="16" stroke-linecap="round" opacity="0.6"/>')
        for k, (x, y, h, kind, tilt) in enumerate(((140, 1380, 50, 0, 70), (330, 1560, 40, 2, 20), (820, 1420, 60, 1, -80), (960, 1600, 44, 0, 100), (650, 1660, 36, 3, 60))):
            s += _pot(x, y, h, r.choice(["#a8643a", "#8a5a3a", "#b07040"]), "#3a2414", kind, tilt=tilt, broken=k % 2 == 0)
        for k in range(14):       # shards
            x = r.uniform(80, W - 80); y = r.uniform(DH_FLOOR + 60, 1700)
            s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(10, 24):.0f} {r.uniform(-8, 4):.0f} l {r.uniform(-4, 6):.0f} {r.uniform(8, 16):.0f} Z" fill="#a8643a" stroke="{OUTL}" stroke-width="2"/>'
        s += (f'<g transform="rotate(90,900,{DH_FLOOR + 230})"><rect x="840" y="{DH_FLOOR + 190}" width="120" height="22" rx="5" fill="#6a4a2c" stroke="{OUTL}" stroke-width="3"/>'
              f'<path d="M 856 {DH_FLOOR + 212} l -10 60 M 944 {DH_FLOOR + 212} l 10 60" stroke="#4a3018" stroke-width="10"/></g>')
        s += (f'<path d="M 240 {DH_FLOOR + 380} L 520 {DH_FLOOR + 300}" stroke="#8a5a2e" stroke-width="9"/>'
              f'<path d="M 470 {DH_FLOOR + 300} L 600 {DH_FLOOR + 240} L 640 {DH_FLOOR + 300} L 520 {DH_FLOOR + 340} Z" fill="#b8984a" stroke="{OUTL}" stroke-width="3"/>')
        for k in range(60):       # spilled grain
            x = 700 + r.gauss(0, 60); y = 1540 + r.gauss(0, 20)
            s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="4" ry="2.5" fill="#d8b860" opacity="0.9"/>'
        s += _cobweb(-4, 300, 1, 210, 0.5) + _cobweb(W + 4, 300, -1, 210, 0.5) + _cobweb(dx0 - 30, dtop + 10, -1, 90, 0.45)
    s += f'<rect width="{W}" height="{H}" fill="{C["tint"][0]}" opacity="{C["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- part 3: looking up the well from its bottom
SHAFT_SKY = (540, 520, 150)               # the opening far above: centre x, y, radius (the cow looks down over its rim, drawn by the scenes)


def shaft_up(pal="day"):
    """the view straight up the dry well from its bottom: rings of stone narrowing to a small bright circle of sky `SHAFT_SKY`, roots and
    moss hanging from the cracks, daylight spilling down the upper courses; pal day (a blue sky with a cloud) / dusk (a pink-orange sky)"""
    cx, cy, R = SHAFT_SKY
    r = random.Random(8201)
    sky = [(0, "#cfe6f8", 1), (1, "#7ab0e0", 1)] if pal == "day" else [(0, "#ffd8b0", 1), (1, "#e08a7a", 1)]
    s = "<defs>" + FILTERS + rg("ssky", cx, cy, R, sky) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="#121216"/>'
    rings = [R * 1.24 ** k for k in range(16)]
    lit, dark = (148, 146, 152), (20, 20, 26)
    for k in range(len(rings) - 1, -1, -1):
        r0 = rings[k]
        u = min(1.0, k / 9)
        col = tuple(int(lit[i] + (dark[i] - lit[i]) * u ** 0.7) for i in range(3))
        s += f'<circle cx="{cx}" cy="{cy}" r="{r0 * 1.24:.0f}" fill="rgb{col}"/>'
        n = int(10 + 3 * k)
        off = r.uniform(0, 6.3)
        for j in range(n):
            a = off + j * 2 * math.pi / n
            x0_, y0_ = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
            x1_, y1_ = cx + r0 * 1.24 * math.cos(a), cy + r0 * 1.24 * math.sin(a)
            s += f'<path d="M {x0_:.0f} {y0_:.0f} L {x1_:.0f} {y1_:.0f}" stroke="#0a0a0e" stroke-width="{2 + k * 0.6:.1f}" opacity="0.75"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="{r0 * 1.24:.0f}" fill="none" stroke="#0a0a0e" stroke-width="{2.5 + k * 0.7:.1f}" opacity="0.8"/>'
        if k < 7:          # a highlight on the lower lip of each course, lit from above
            s += f'<circle cx="{cx}" cy="{cy}" r="{r0 * 1.2:.0f}" fill="none" stroke="#d8d6dc" stroke-width="{2 + k * 0.5:.1f}" opacity="{0.35 * (1 - k / 7):.2f}" stroke-dasharray="{20 + 8 * k} {14 + 6 * k}"/>'
        if 1 < k < 9 and r.random() < 0.8:   # moss
            a = r.uniform(0, 6.3)
            s += f'<ellipse cx="{cx + r0 * 1.1 * math.cos(a):.0f}" cy="{cy + r0 * 1.1 * math.sin(a):.0f}" rx="{14 + 5 * k:.0f}" ry="{6 + 2 * k:.0f}" transform="rotate({math.degrees(a) + 90:.0f},{cx + r0 * 1.1 * math.cos(a):.0f},{cy + r0 * 1.1 * math.sin(a):.0f})" fill="#3a5a2a" opacity="0.7"/>'
    # the sky in the opening, with a cloud, and the daylight spilling down the stones
    s += (f'<circle cx="{cx}" cy="{cy}" r="{R * 2.2:.0f}" fill="#e8f0ff" opacity="0.18" filter="url(#b40)"/>'
          f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#ssky)" stroke="#2a2a30" stroke-width="5"/>'
          f'<ellipse cx="{cx - 40}" cy="{cy + 50}" rx="70" ry="26" fill="#ffffff" opacity="0.85"/><ellipse cx="{cx - 4}" cy="{cy + 36}" rx="44" ry="24" fill="#ffffff" opacity="0.85"/>')
    for k in range(10):           # roots hanging in from the rim (towards the middle)
        a = r.uniform(0, 6.3); rr = R * r.uniform(1.25, 2.6)
        x0_, y0_ = cx + rr * math.cos(a), cy + rr * math.sin(a)
        L = r.uniform(60, 140)
        s += f'<path d="M {x0_:.0f} {y0_:.0f} q {-math.cos(a) * L * 0.5 + r.uniform(-20, 20):.0f} {-math.sin(a) * L * 0.5 + r.uniform(-20, 20):.0f} {-math.cos(a) * L:.0f} {-math.sin(a) * L:.0f}" stroke="#3a2a1c" stroke-width="{r.uniform(4, 7):.0f}" fill="none" stroke-linecap="round"/>'
    s += f'<rect width="{W}" height="{H}" fill="#000" opacity="0.0"/>'
    return svg_render(s)


def shaft_side():
    """the round stone wall of the dry well seen while climbing its rope: curved courses of stone, moss, roots hanging from the cracks, the
    beam of daylight from the opening far above (no door, no floor: the upper shaft of well_bottom())"""
    r = random.Random(7911)
    s = ("<defs>" + FILTERS + lg("ssw", [(0, "#1c1e26", 1), (0.5, "#2a2c34", 1), (1, "#18181e", 1)]) +
         lg("ssbeam", [(0, "#dff0ff", 0.42), (1, "#c8dcf0", 0.16)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#ssw)"/>'
    eye = 960
    for k in range(-22, 23):
        y = eye + k * 50
        bend = (y - eye) * 0.18
        s += f'<path d="M -20 {y - bend:.0f} Q 540 {y + bend * 0.6:.0f} 1100 {y - bend:.0f}" stroke="#0a0a0e" stroke-width="4" fill="none" opacity="0.8"/>'
        x = -40 + (k % 2) * 46
        while x < W + 40:
            w = r.uniform(84, 136)
            u = (x - 540) / 560
            yy = y - bend * (u * u) + bend * 0.6 * (1 - u * u)
            col = r.choice(["#3a3a42", "#33343c", "#40404a", "#2c2d34", "#38363e"])
            s += (f'<path d="M {x + 4:.0f} {yy + 4:.0f} L {x + w - 4:.0f} {yy + 4:.0f} L {x + w - 4:.0f} {yy + 46:.0f} L {x + 4:.0f} {yy + 46:.0f} Z" fill="{col}" opacity="0.88"/>'
                  f'<path d="M {x + 10:.0f} {yy + 10:.0f} L {x + w - 16:.0f} {yy + 10:.0f}" stroke="#5a5c66" stroke-width="3" opacity="0.4"/>')
            if r.random() < 0.16:
                s += f'<ellipse cx="{x + w / 2:.0f}" cy="{yy + 44:.0f}" rx="{w * 0.4:.0f}" ry="9" fill="#3a5a2a" opacity="0.7"/>'
            x += w
    s += (f'<rect x="0" y="0" width="240" height="{H}" fill="#000" opacity="0.4" filter="url(#b40)"/>'
          f'<rect x="{W - 240}" y="0" width="240" height="{H}" fill="#000" opacity="0.4" filter="url(#b40)"/>')
    for k in range(12):
        x = r.uniform(60, 1020); y = r.uniform(60, 1500); L = r.uniform(110, 260)
        if 700 < x < 960 and 200 < y < 1400:
            continue                     # keep the scenes' crack and water at the right clear of roots
        s += f'<path d="M {x:.0f} {y:.0f} c {r.uniform(-30, 30):.0f} {L * 0.3:.0f}, {r.uniform(-30, 30):.0f} {L * 0.6:.0f}, {r.uniform(-20, 20):.0f} {L:.0f}" stroke="#4a3626" stroke-width="{r.uniform(4, 8):.0f}" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M 400 -10 L 560 -10 L 640 {H} L 340 {H} Z" fill="url(#ssbeam)" filter="url(#b12)"/>'
    return svg_render(s)


# ---------------------------------------------------------------- part 5: the ford (the stream with stepping stones) and the king's garden
FORD_L = [(474, 760), (432, 820), (382, 880), (334, 960), (296, 1010), (246, 1100), (172, 1300), (90, 1560), (0, 1940)]
FORD_R = [(590, 760), (640, 820), (700, 880), (760, 960), (800, 1010), (850, 1100), (922, 1300), (992, 1560), (1080, 1940)]
FORD_STONES = [(388, 1004), (546, 994), (704, 1006)]     # the stepping stones' flat tops (x, y): feet stand here
FORD_BANK_Y = 1012                        # the path on both banks (feet y), up to x ~290 on the left and from ~800 on the right
FORD_SHOE = (330, 1090)                   # the lost shoe in the shallows by the left bank (where the prince's horse drinks)
FORD_MOON = (800, 360)
FORD = {"night": dict(sky=[(0, "#0a1030", 1), (0.55, "#1c2a5c", 1), (0.72, "#2e3c74", 1)], hills=("#18203e", "#222c50"), far="#243458",
                      grass=("#2a3c4a", "#16222c"), water=("#2c4c7a", "#142644"), stone=("#6a7488", "#3a4252", "#a8b4c8"), reed=("#1c2c30", "#2e4440"),
                      willow=("#1c2c34", "#121c22"), bank="#1e2426", tint=("#0c1440", 0.18), flower="#c8d0f0"),
          "morning": dict(sky=[(0, "#86aedc", 1), (0.5, "#d4e2ea", 1), (0.72, "#f6e6c8", 1)], hills=("#8aa0b4", "#9cb09a"), far="#8eae6a",
                          grass=("#7eaa4a", "#4c7a2a"), water=("#9cd2e0", "#3a8aa4"), stone=("#a8a49a", "#6a665e", "#e0dcd0"), reed=("#5a7a32", "#8aa64a"),
                          willow=("#6a9a42", "#4a7a30"), bank="#6a5a3e", tint=None, flower="#e8342a")}


def _edge_x(pts, y):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
    return pts[-1][0] if y > pts[-1][1] else pts[0][0]


def ford_edges(y):
    """the stream's left and right water edges at y (it comes round the far bend at y ~870 and widens towards us)"""
    u = max(0.0, (y - 760) / 1180)
    w = (12 + 40 * u) * math.sin(y / 150.0 + 0.8) + 8 * math.sin(y / 61.0)
    return _edge_x(FORD_L, y) + w, _edge_x(FORD_R, y) + w * 0.8


def ford_scale(y):
    """a person's scale for feet at y in ford()"""
    return 0.36 + (y - 1000) * 0.00048


def ford(pal="night"):
    """the stream below the town: it comes round a bend from the far meadow (y ~870) and widens towards us; three flat stepping stones
    across it `FORD_STONES` (feet y ~980), the path on both banks at `FORD_BANK_Y`, reeds, a willow over the top left; far away on the hill
    at the left the town with the king's palace (its festival lamps at night); pal night (stars, the moon `FORD_MOON` and its path on the
    water) / morning (mist, the sun low at the left)"""
    C = FORD[pal]; night = pal == "night"
    r = random.Random(8101)
    s = ("<defs>" + FILTERS + lg("fsky", C["sky"]) + lg("fgr", [(0, C["grass"][0], 1), (1, C["grass"][1], 1)]) +
         lg("fwat", [(0, C["water"][0], 1), (1, C["water"][1], 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#fsky)"/>'
    if night:
        mx, my = FORD_MOON
        s += stars(8102, 150, 620) + (f'<circle cx="{mx}" cy="{my}" r="170" fill="#dfe8ff" opacity="0.2" filter="url(#b40)"/>'
                                      f'<circle cx="{mx}" cy="{my}" r="54" fill="#f4f2e6"/><circle cx="{mx - 14}" cy="{my - 12}" r="11" fill="#dcd8c4" opacity="0.6"/>'
                                      f'<circle cx="{mx + 16}" cy="{my + 14}" r="8" fill="#dcd8c4" opacity="0.5"/>')
    else:
        s += (f'<circle cx="170" cy="660" r="300" fill="#fff0c8" opacity="0.55" filter="url(#b40)"/><circle cx="170" cy="660" r="60" fill="#fff6dc"/>'
              + clouds(W, 8103, [300, 390, 470], "#ffffff", "#fff4e0", 0.5))
    # far hills; the town on the hill at the left with the palace (a dome, a talar), lamps lit at night
    s += f'<path d="{hill(W, 720, 110, 8104)}" fill="{C["hills"][0]}"/>'
    s += f'<path d="M 40 770 C 140 620, 340 580, 520 650 C 620 690, 720 720, 780 770 Z" fill="{C["hills"][1]}"/>'
    for k, (x, w, h) in enumerate(((190, 60, 40), (250, 52, 52), (304, 70, 36), (380, 48, 44), (430, 64, 30), (160, 46, 30))):
        y = 680 - 40 * math.sin((x - 140) / 300 * math.pi)
        wall = "#2a3450" if night else "#d8bc94"
        s += f'<rect x="{x}" y="{y - h:.0f}" width="{w}" height="{h}" fill="{wall}" stroke="#141a2a" stroke-width="2"/>'
        if night and k % 2 == 0:
            s += f'<rect x="{x + w * 0.4:.0f}" y="{y - h * 0.6:.0f}" width="9" height="11" fill="#ffc860"/>'
    px, py = 336, 612
    s += (f'<rect x="{px - 70}" y="{py - 30}" width="140" height="50" fill="{"#2e3a5a" if night else "#e4ccA4"}" stroke="#141a2a" stroke-width="2"/>'
          f'<path d="M {px - 46} {py - 30} C {px - 46} {py - 96}, {px + 46} {py - 96}, {px + 46} {py - 30} Z" fill="{"#2a4a6a" if night else "#4a9aaa"}" stroke="#141a2a" stroke-width="2"/>'
          f'<path d="M {px} {py - 92} L {px} {py - 112}" stroke="#c8a040" stroke-width="3"/>')
    if night:
        s += f'<ellipse cx="{px}" cy="{py}" rx="150" ry="60" fill="#ffb050" opacity="0.4" filter="url(#b20)"/>'
        for k in range(12):
            s += f'<circle cx="{px - 64 + k * 11.6:.0f}" cy="{py - 18 + 6 * math.sin(k):.0f}" r="3" fill="#ffd27a"/>'
    for x in (380, 430, 470, 660, 720):
        s += poplar(x, 780 + r.uniform(-6, 6), r.uniform(80, 120), col=C["willow"][0], dark=C["willow"][1])
    # the far meadow and the whole ground
    s += f'<path d="M -40 750 C 300 742, 700 756, 1120 746 L 1120 1940 L -40 1940 Z" fill="{C["far"]}"/>'
    s += f'<path d="M -40 784 C 300 776, 700 790, 1120 780 L 1120 1940 L -40 1940 Z" fill="url(#fgr)"/>'
    # the water: muddy banks first, then the stream
    L = [(x - 10 * 0, y) for x, y in FORD_L]
    ys = list(range(760, 1941, 12))
    left = [(ford_edges(y)[0], y) for y in ys]; right = [(ford_edges(y)[1], y) for y in ys]
    bank = "M " + " L ".join(f"{x - 14 - (y - 760) * 0.02:.0f} {y}" for x, y in left) + " L " + " L ".join(f"{x + 14 + (y - 760) * 0.02:.0f} {y}" for x, y in right[::-1]) + " Z"
    s += f'<path d="{bank}" fill="{C["bank"]}" opacity="0.85"/>'
    d = "M " + " L ".join(f"{x:.0f} {y}" for x, y in left) + " L " + " L ".join(f"{x:.0f} {y}" for x, y in right[::-1]) + " Z"
    s += f'<path d="{d}" fill="url(#fwat)" stroke="#0e1a22" stroke-width="3"/>'
    for k in range(70):                                           # ripples, longer towards us
        y = r.uniform(772, 1900); l0, r0 = ford_edges(y)
        x = r.uniform(l0 + 10, r0 - 40); L_ = 16 + (y - 770) * 0.05
        s += f'<path d="M {x:.0f} {y:.0f} q {L_ / 2:.0f} -4 {L_:.0f} 0" stroke="{"#c8d8f8" if night else "#f0fafa"}" stroke-width="{2 + (y - 880) / 500:.1f}" fill="none" opacity="{r.uniform(0.25, 0.6):.2f}"/>'
    if night:                                                     # the moon's path on the water
        for k in range(26):
            y = 790 + k * 42 + r.uniform(-8, 8); l0, r0 = ford_edges(y)
            x = min(r0 - 30, max(l0 + 20, FORD_MOON[0] - 40 + (y - 900) * 0.02 + r.uniform(-30, 30)))
            s += f'<path d="M {x - 26 - k:.0f} {y:.0f} L {x + 26 + k:.0f} {y:.0f}" stroke="#f4f2e6" stroke-width="{3 + k * 0.2:.1f}" opacity="{0.5 - k * 0.012:.2f}" stroke-linecap="round"/>'
    else:                                                         # morning mist over the water
        s += '<path d="M -40 790 C 200 750, 500 790, 700 770 C 860 756, 1000 780, 1120 770 L 1120 850 C 800 880, 400 850, -40 880 Z" fill="#ffffff" opacity="0.35" filter="url(#b20)"/>'
    # pebbles along both water edges
    for k in range(60):
        y = r.uniform(790, 1900); l0, r0 = ford_edges(y); side = r.choice((-1, 1))
        x = (l0 - r.uniform(0, 14)) if side < 0 else (r0 + r.uniform(0, 14)); rr = 3 + (y - 770) * 0.008
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.4:.1f}" ry="{rr:.1f}" fill="{C["stone"][r.choice((0, 1, 2))]}" stroke="#10161c" stroke-width="1.5"/>'
    # the stepping stones: flat-topped rocks, foam round their feet
    for k, (x, y) in enumerate(FORD_STONES):
        w = 124 + 6 * k % 3; h = 50
        s += (f'<ellipse cx="{x}" cy="{y + 30}" rx="{w * 0.62:.0f}" ry="14" fill="#e8f0f8" opacity="0.45"/>'
              f'<path d="M {x - w / 2:.0f} {y + 2} C {x - w / 2 - 6:.0f} {y + 22}, {x - w / 2 + 6:.0f} {y + h:.0f}, {x - w * 0.3:.0f} {y + h + 4:.0f} L {x + w * 0.32:.0f} {y + h + 6:.0f} '
              f'C {x + w / 2 + 4:.0f} {y + h:.0f}, {x + w / 2 + 6:.0f} {y + 20}, {x + w / 2:.0f} {y} Z" fill="{C["stone"][1]}" stroke="#10161c" stroke-width="3"/>'
              f'<ellipse cx="{x}" cy="{y}" rx="{w / 2:.0f}" ry="16" fill="{C["stone"][0]}" stroke="#10161c" stroke-width="3"/>'
              f'<path d="M {x - w * 0.3:.0f} {y - 6} q {w * 0.25:.0f} -6 {w * 0.5:.0f} 0" stroke="{C["stone"][2]}" stroke-width="4" fill="none" opacity="0.7"/>'
              f'<path d="M {x - w * 0.62:.0f} {y + 34} q 14 -6 28 0 M {x + w * 0.36:.0f} {y + 36} q 14 -6 28 0" stroke="#f0f6fa" stroke-width="2.5" fill="none" opacity="0.6"/>')
    # reeds and cattails on both banks; a few flowers
    for k in range(46):
        side = k % 2; y = r.uniform(800, 1500) if k < 30 else r.uniform(1500, 1900)
        l0, r0 = ford_edges(y)
        x = (l0 - r.uniform(20, 120)) if side == 0 else (r0 + r.uniform(20, 120))
        hgt = 40 + (y - 790) * 0.15
        for j in range(3):
            dx = r.uniform(-14, 14); lean = r.uniform(-0.2, 0.2) * hgt
            s += f'<path d="M {x + dx:.0f} {y:.0f} Q {x + dx + lean * 0.3:.0f} {y - hgt * 0.6:.0f} {x + dx + lean:.0f} {y - hgt:.0f}" stroke="{C["reed"][j % 2]}" stroke-width="{2 + (y - 790) / 300:.1f}" fill="none"/>'
        if k % 3 == 0:
            s += f'<rect x="{x - 4 - hgt * 0.02:.0f}" y="{y - hgt * 0.92:.0f}" width="{8 + hgt * 0.04:.0f}" height="{hgt * 0.24:.0f}" rx="5" fill="#4a3020" stroke="#140c08" stroke-width="1.5"/>'
    for k in range(40):
        y = r.uniform(820, 1900); l0, r0 = ford_edges(y)
        x = r.choice((r.uniform(-20, l0 - 60), r.uniform(r0 + 60, W + 20))); sc = 0.5 + (y - 820) / 700
        s += (f'<path d="M {x:.0f} {y + 10 * sc:.0f} l 0 {-16 * sc:.0f}" stroke="{C["reed"][0]}" stroke-width="{2 * sc:.1f}"/>'
              f'<circle cx="{x:.0f}" cy="{y - 8 * sc:.0f}" r="{4.5 * sc:.1f}" fill="{C["flower"] if r.random() < 0.6 else "#f6f0e0"}" opacity="{0.6 if night else 1}"/>')
    for k in range(110):
        y = r.uniform(900, 1900); l0, r0 = ford_edges(y)
        x = r.choice((r.uniform(-20, l0 - 30), r.uniform(r0 + 30, W + 20))); sc = 0.4 + (y - 900) / 500
        col = r.choice(C["reed"] if night else ("#4a7a2c", "#9ac458"))
        s += "".join(f'<path d="M {x + dx * sc:.0f} {y:.0f} q {dx * 0.3 * sc:.0f} {-14 * sc:.0f} {dx * 0.8 * sc:.0f} {-26 * sc:.0f}" stroke="{col}" stroke-width="{2 * sc:.1f}" fill="none"/>' for dx in (-8, -3, 2, 7))
    for k, y in enumerate((1100, 1260, 1440, 1660, 1860)):
        l0, r0 = ford_edges(y); sc = 0.6 + (y - 1000) / 500
        for x, sd in ((l0 - 6, -1), (r0 + 6, 1)):
            s += boulder(x + sd * 20 * sc, y, 22 * sc, seed=8120 + k * 2 + (sd > 0), col=C["stone"][1], dark="#1a2026" if night else "#4a463e", lit=C["stone"][2])
            s += "".join(f'<ellipse cx="{x + sd * (60 + j * 34) * sc:.0f}" cy="{y - (10 + 14 * (j % 2)) * sc:.0f}" rx="{(40 - j * 6) * sc:.0f}" ry="{(26 - j * 3) * sc:.0f}" fill="{C["reed"][j % 2] if night else C["willow"][j % 2]}" stroke="#10161c" stroke-width="2"/>' for j in range(3))
    # the path on both banks to the stones
    for x0, x1 in ((-40, 310), (782, 1120)):
        s += f'<path d="M {x0} {FORD_BANK_Y + 16} C {x0 + 100} {FORD_BANK_Y - 4}, {x1 - 100} {FORD_BANK_Y - 2}, {x1} {FORD_BANK_Y + 8} L {x1} {FORD_BANK_Y + 20} C {x1 - 100} {FORD_BANK_Y + 16}, {x0 + 100} {FORD_BANK_Y + 22}, {x0} {FORD_BANK_Y + 36} Z" fill="{C["bank"]}" opacity="0.45" filter="url(#b3)"/>'
    # a willow leaning over the top left, its branches hanging into the picture
    s += _willow(-150, 900, 700, 8106, *C["willow"], trunk=None if night else "#5a4430")
    if C["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{C["tint"][0]}" opacity="{C["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- the king's garden: a talar of slender columns over a long pool
GARDEN_TERRACE = 930                      # the front of the talar's terrace, where the garden floor begins
GARDEN_POOL = (474, 606, 960, 330, 750)   # the long pool: far x0, far x1, far y, near x0, near x1 (at the bottom of the picture)
GARDEN_MOON = (880, 330)
GARDEN = {"night": dict(sky=[(0, "#0a0e2a", 1), (0.5, "#1a2250", 1), (0.7, "#2a3266", 1)], trees="#0e1620", ground=("#4a4a5e", "#2c2c3a"),
                        hall="#f0b860", stone="#8a8aa0", cyp=("#101c1a", "#0a1210"), lawn=("#1e3026", "#142018"), tint=("#0a1238", 0.12), moon=True),
          "dusk": dict(sky=[(0, "#3a3a7a", 1), (0.45, "#a85a7a", 1), (0.72, "#f0a070", 1)], trees="#2a2232", ground=("#9a8478", "#6a564c"),
                       hall="#ffc870", stone="#c8b4a0", cyp=("#1e2a22", "#141c16"), lawn=("#3a4a2a", "#26341c"), tint=("#5a2a3a", 0.08), moon=False)}


def garden_scale(y):
    """a person's scale for feet at y in palace_garden()"""
    return 0.22 + (y - GARDEN_TERRACE) * 0.00052


def pool_edges(y):
    fx0, fx1, fy, nx0, nx1 = GARDEN_POOL
    u = max(0.0, (y - fy) / (H - fy))
    return fx0 + (nx0 - fx0) * u, fx1 + (nx1 - fx1) * u


def _talar(pal):
    """the royal pavilion: a deep porch under a flat painted roof on slender wooden columns, the lit hall behind with a mirror-work iwan"""
    C = GARDEN[pal]; s = ""
    roof, floor = 560, 900
    # the hall's back wall, lit, with arched doors and windows and the iwan of mirror-work in the middle
    s += f'<rect x="120" y="{roof}" width="840" height="{floor - roof}" fill="#5a3a24"/>'
    s += f'<rect x="120" y="{roof}" width="840" height="{floor - roof}" fill="{C["hall"]}" opacity="0.55"/>'
    for x0 in (150, 260, 760, 870):
        s += (f'<path d="{_pointed_arch(x0, x0 + 70, roof + 120, floor - 10)}" fill="#ffd890" stroke="#3a2010" stroke-width="3"/>'
              f'<path d="{_pointed_arch(x0 + 10, x0 + 60, roof + 134, floor - 10)}" fill="#ffe8b0"/>')
    s += (f'<path d="{_pointed_arch(380, 700, roof + 20, floor)}" fill="#c89a40" stroke="#3a2010" stroke-width="4"/>'
          f'<path d="{_pointed_arch(404, 676, roof + 44, floor)}" fill="#ffe6a0" stroke="#8a6020" stroke-width="3"/>')
    r = random.Random(8201)
    for k in range(70):                                    # glints of mirror-work in the iwan
        x = r.uniform(420, 660); y = r.uniform(roof + 80, floor - 20)
        s += f'<path d="M {x:.0f} {y - 7:.0f} L {x + 5:.0f} {y:.0f} L {x:.0f} {y + 7:.0f} L {x - 5:.0f} {y:.0f} Z" fill="#ffffff" opacity="{r.uniform(0.4, 0.95):.2f}"/>'
    for x in (480, 540, 600):                              # hanging lamps in the iwan
        s += (f'<path d="M {x} {roof + 60} L {x} {roof + 150}" stroke="#6a4a20" stroke-width="2"/>'
              f'<circle cx="{x}" cy="{roof + 160}" r="30" fill="#fff0b0" opacity="0.6" filter="url(#b6)"/><ellipse cx="{x}" cy="{roof + 160}" rx="10" ry="13" fill="#ffe080" stroke="#8a5a10" stroke-width="2"/>')
    # the terrace and its steps down to the pool
    s += (f'<path d="M 80 {floor} L 1000 {floor} L 1030 {GARDEN_TERRACE} L 50 {GARDEN_TERRACE} Z" fill="{C["stone"]}" stroke="#2a2430" stroke-width="3"/>'
          f'<path d="M 80 {floor + 10} L 1000 {floor + 10}" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    for k in range(3):
        s += f'<rect x="{440 - k * 10}" y="{floor + k * 10}" width="{200 + k * 20}" height="10" fill="#b0aab8" stroke="#2a2430" stroke-width="1.5"/>'
    # the slender columns (a carved base, a tall fluted shaft, a stalactite capital) and the deep roof with its painted eave
    for x in (130, 255, 380, 700, 825, 950):
        s += (f'<rect x="{x - 9}" y="{roof + 20}" width="18" height="{floor - roof - 40}" fill="#7a5030" stroke="#2a1608" stroke-width="2.5"/>'
              f'<path d="M {x - 3} {roof + 30} L {x - 3} {floor - 30}" stroke="#c8925a" stroke-width="3" opacity="0.8"/>'
              f'<path d="M {x - 22} {floor - 4} L {x + 22} {floor - 4} L {x + 14} {floor - 30} L {x - 14} {floor - 30} Z" fill="#c8b48a" stroke="#2a1608" stroke-width="2"/>'
              f'<path d="M {x - 26} {roof + 20} L {x + 26} {roof + 20} L {x + 12} {roof + 46} L {x - 12} {roof + 46} Z" fill="#a8783a" stroke="#2a1608" stroke-width="2"/>')
    s += (f'<rect x="70" y="{roof - 40}" width="940" height="60" fill="#4a2a1a" stroke="#1e0e08" stroke-width="3"/>'
          f'<rect x="70" y="{roof - 40}" width="940" height="14" fill="#c89a40"/>')
    for k in range(24):                                    # painted panels on the eave
        x = 80 + k * 39
        s += f'<rect x="{x}" y="{roof - 22}" width="32" height="34" rx="3" fill="{["#2a6a8a", "#a83a2a", "#2a4a6a"][k % 3]}" stroke="#c89a40" stroke-width="2"/>'
    s += f'<path d="M 60 {roof - 44} L 1020 {roof - 44} L 1000 {roof - 66} L 80 {roof - 66} Z" fill="#3a2218" stroke="#1e0e08" stroke-width="3"/>'
    return s


def palace_garden(pal="night"):
    """the king's garden: the talar (a porch of slender wooden columns under a painted roof, the lit hall behind with a mirror-work iwan) on its
    terrace (`GARDEN_TERRACE` 930), a long pool `GARDEN_POOL` running from the terrace towards us, rows of cypresses on both sides, flower
    beds, lamp stands along the pool and strings of lamps between the trees; people on the walks either side of the pool at feet y 1000-1400
    (`garden_scale`), lifted with a zoom ~1.1-1.2 about y 1900; pal night (stars, the moon `GARDEN_MOON`) / dusk (rose sky: the wedding)"""
    from zbg import cypress
    C = GARDEN[pal]
    r = random.Random(8202)
    s = ("<defs>" + FILTERS + lg("gsky", C["sky"]) + lg("ggr", [(0, C["ground"][0], 1), (1, C["ground"][1], 1)]) +
         lg("gwat", [(0, "#1a2a5a", 1), (1, "#0e1838", 1)]) + rg("gwarm", 540, 760, 700, [(0, "#ffb060", 0.4), (0.5, "#a05a28", 0.12), (1, "#000", 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#gsky)"/>'
    if C["moon"]:
        mx, my = GARDEN_MOON
        s += stars(8203, 120, 600) + (f'<circle cx="{mx}" cy="{my}" r="150" fill="#dfe8ff" opacity="0.18" filter="url(#b40)"/>'
                                      f'<circle cx="{mx}" cy="{my}" r="50" fill="#f4f2e6"/><circle cx="{mx - 14}" cy="{my - 10}" r="10" fill="#dcd8c4" opacity="0.6"/>')
    else:
        s += clouds(W, 8204, [300, 380, 450], "#f08a9a", "#ffc49a", 0.45)
    # the dark trees of the garden behind the talar, a dome beyond
    s += (f'<path d="M 470 520 C 470 400, 610 380, 610 380 C 610 380, 750 400, 750 520 Z" fill="#1e3a5a" stroke="#0a1424" stroke-width="3" opacity="0.9"/>'
          f'<path d="M 610 382 L 610 340" stroke="#c8a040" stroke-width="4"/>')
    for k in range(16):
        x = -40 + k * 76 + r.uniform(-20, 20)
        s += f'<ellipse cx="{x:.0f}" cy="{560 + r.uniform(-30, 20):.0f}" rx="{r.uniform(60, 90):.0f}" ry="{r.uniform(80, 140):.0f}" fill="{C["trees"]}"/>'
    s += _talar(pal)
    # the garden floor, lawns either side of the walks
    s += f'<path d="M -40 {GARDEN_TERRACE} L 1120 {GARDEN_TERRACE} L 1120 1940 L -40 1940 Z" fill="url(#ggr)"/>'
    for sd in (-1, 1):
        xa = 540 + sd * 200; xb = 540 + sd * 530
        s += (f'<path d="M {xa} {GARDEN_TERRACE + 16} L {540 + sd * 640} {GARDEN_TERRACE + 16} L {540 + sd * 1400} 1940 L {xb} 1940 Z" fill="{C["lawn"][0]}" stroke="{C["lawn"][1]}" stroke-width="3"/>'
              f'<path d="M {xa} {GARDEN_TERRACE + 16} L {xb} 1940" stroke="{C["stone"]}" stroke-width="10" opacity="0.8"/>')
        for k in range(1, 9):                     # the paving joints of the walk
            y = GARDEN_TERRACE + 16 + (1940 - GARDEN_TERRACE) * (k / 9) ** 1.6
            x0_, x1_ = pool_edges(y); xo = xa + (xb - xa) * (y - GARDEN_TERRACE - 16) / (1940 - GARDEN_TERRACE - 16)
            xi = x0_ - 40 if sd < 0 else x1_ + 40
            s += f'<path d="M {xi:.0f} {y:.0f} L {xo:.0f} {y:.0f}" stroke="{C["ground"][1]}" stroke-width="2" opacity="0.6"/>'
        for k in range(1, 4):
            s += f'<path d="M {540 + sd * (76 + 41 * k)} {GARDEN_TERRACE + 16} L {540 + sd * (210 + 107 * k)} 1940" stroke="{C["ground"][1]}" stroke-width="2" opacity="0.5"/>'
    # the pool: a stone rim, dark water with the lights in it, little fountains
    fx0, fx1, fy, nx0, nx1 = GARDEN_POOL
    s += (f'<path d="M {fx0 - 16} {fy - 8} L {fx1 + 16} {fy - 8} L {nx1 + 40} 1940 L {nx0 - 40} 1940 Z" fill="{C["stone"]}" stroke="#2a2430" stroke-width="3"/>'
          f'<path d="M {fx0} {fy} L {fx1} {fy} L {nx1} 1940 L {nx0} 1940 Z" fill="url(#gwat)" stroke="#0a0e1a" stroke-width="3"/>')
    for x in (130, 255, 380, 700, 825, 950):              # the columns reflected in the water
        u0, u1 = 0.02, 0.5
        xa = fx0 + (x - 80) / 920 * (fx1 - fx0)
        s += f'<path d="M {xa:.0f} {fy + 6} L {xa + (x - 540) * 0.3:.0f} {fy + 400}" stroke="{C["hall"]}" stroke-width="5" opacity="0.35"/>'
    s += f'<path d="M {fx0 + 40} {fy + 10} L {fx1 - 40} {fy + 10} L {nx1 - 120} 1940 L {nx0 + 120} 1940 Z" fill="{C["hall"]}" opacity="0.14" filter="url(#b12)"/>'
    for k in range(5):                                     # fountains along the middle
        y = fy + 60 + k * k * 34 + k * 60; x0_, x1_ = pool_edges(y); xm = (x0_ + x1_) / 2; h = 30 + y * 0.03 - 20
        s += (f'<path d="M {xm - h * 0.4:.0f} {y:.0f} Q {xm:.0f} {y - h * 1.6:.0f} {xm + h * 0.4:.0f} {y:.0f}" stroke="#dfe8ff" stroke-width="{1.5 + k * 0.6:.1f}" fill="none" opacity="0.6"/>'
              f'<ellipse cx="{xm:.0f}" cy="{y:.0f}" rx="{h * 0.5:.0f}" ry="{h * 0.12:.0f}" fill="#dfe8ff" opacity="0.4"/>')
    if C["moon"]:
        s += f'<ellipse cx="{fx1 + 60}" cy="{fy + 260}" rx="26" ry="9" fill="#f4f2e6" opacity="0.5"/>'
    # flower beds along the outer edges of the walks
    for k in range(120):
        y = r.uniform(960, 1900); sd = r.choice((-1, 1))
        x0_, x1_ = pool_edges(y)
        u = (y - GARDEN_TERRACE) / (1940 - GARDEN_TERRACE)
        x = (340 - 330 * u - r.uniform(4, 70) * (0.5 + u)) if sd < 0 else (740 + 330 * u + r.uniform(4, 70) * (0.5 + u))
        sc = 0.5 + (y - 930) / 600
        col = r.choice(["#e8342a", "#f06a9a", "#ffffff", "#f6d84a", "#c83a6a"])
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 * sc:.1f}" fill="{col}" opacity="{0.75 if pal == "night" else 0.95}"/>'
    # rows of cypresses either side, nearer ones bigger
    for k, (x, y, h) in enumerate(((330, 950, 250), (250, 990, 320), (160, 1050, 420), (40, 1150, 560), (-90, 1300, 760))):
        for sd in (-1, 1):
            xx = 540 + sd * (540 - x)
            s += cypress(xx, y, h, col=C["cyp"][0], dark=C["cyp"][1], rim="#5a6a8a" if pal == "night" else "#c88a6a")
    # strings of lamps between the cypresses and across the top
    from lbg import lamp_string
    s += lamp_string(130, 620, 540, 680, 9, sag=24, seed=1) + lamp_string(540, 680, 950, 620, 9, sag=24, seed=2)
    s += lamp_string(-20, 700, 250, 680, 6, sag=20, seed=3) + lamp_string(830, 680, 1100, 700, 6, sag=20, seed=4)
    # lamp stands along the pool's rim
    for k, y in enumerate((990, 1080, 1220, 1440)):
        x0_, x1_ = pool_edges(y); sc = 0.4 + (y - 930) / 700
        for x in (x0_ - 34 * sc - 10, x1_ + 34 * sc + 10):
            s += (f'<path d="M {x:.0f} {y:.0f} L {x:.0f} {y - 120 * sc:.0f}" stroke="#6a5020" stroke-width="{5 * sc:.1f}"/>'
                  f'<circle cx="{x:.0f}" cy="{y - 130 * sc:.0f}" r="{60 * sc:.0f}" fill="#ffb050" opacity="0.4" filter="url(#b20)"/>'
                  f'<path d="M {x - 14 * sc:.0f} {y - 122 * sc:.0f} L {x + 14 * sc:.0f} {y - 122 * sc:.0f} L {x + 9 * sc:.0f} {y - 108 * sc:.0f} L {x - 9 * sc:.0f} {y - 108 * sc:.0f} Z" fill="#c8922e" stroke="#1b0f0a" stroke-width="2"/>'
                  f'<path d="M {x - 6 * sc:.0f} {y - 124 * sc:.0f} Q {x:.0f} {y - 160 * sc:.0f} {x + 6 * sc:.0f} {y - 124 * sc:.0f} Z" fill="#ffd060"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#gwarm)"/>'
    if C["tint"]:
        s += f'<rect width="{W}" height="{H}" fill="{C["tint"][0]}" opacity="{C["tint"][1]}"/>'
    return svg_render(s)


# ---------------------------------------------------------------- a house gate in the town (the queen's search)
GATE_FLOOR = 1180                         # the foot of the facade; people in the lane at feet y 1260-1500 (`gate_scale`)
GATE_DOOR = (424, 770, 656, 1180)         # the double door inside the portal (x0, y0, x1, y1)
GATE_BENCH = (346, 418, 662, 734, 1104)   # the stone benches either side of the door inside the portal: x0, x1 (left), x0, x1 (right), seat y


def gate_scale(y):
    """a person's scale for feet at y in house_gate()"""
    return 0.30 + (y - GATE_FLOOR) / (1700 - GATE_FLOOR) * 0.32


def house_gate(pal="morning"):
    """a house in the town seen from the lane: a mud-brick facade, a tiled pointed portal with stone benches (sakku) either side of a studded
    double door with two knockers, a lattice window above it; a windcatcher and a dome over the wall, a vine at the right"""
    r = random.Random(8301)
    s = ("<defs>" + FILTERS + lg("hgsky", [(0, "#7aa6d8", 1), (0.6, "#cfe0ec", 1), (1, "#f6e6c8", 1)]) +
         lg("hgw", [(0, "#d8aa7a", 1), (1, "#b08058", 1)]) + lg("hgf", [(0, "#c49a70", 1), (1, "#8a6646", 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#hgsky)"/>' + clouds(W, 8302, [230, 320], "#ffffff", "#fff6ea", 0.55)
    # a windcatcher and a dome beyond the wall
    s += ('<rect x="760" y="250" width="110" height="200" fill="#c89a6a" stroke="#2a1608" stroke-width="3"/>'
          + "".join(f'<rect x="{770 + k * 26}" y="270" width="14" height="90" fill="#4a2e18"/>' for k in range(4)) +
          '<rect x="752" y="240" width="126" height="18" fill="#a87a4a" stroke="#2a1608" stroke-width="3"/>'
          '<path d="M 120 470 C 120 360, 300 340, 300 340 C 300 340, 480 360, 480 470 Z" fill="#3a8a9a" stroke="#2a1608" stroke-width="3"/>'
          '<path d="M 300 342 L 300 300" stroke="#c8a040" stroke-width="4"/>')
    s += f'<rect x="0" y="440" width="{W}" height="{GATE_FLOOR - 440}" fill="url(#hgw)"/>' + _plaster(8303, 0, 460, W, GATE_FLOOR, 60, "#6a4428", "#f0d0a0")
    s += f'<rect x="0" y="430" width="{W}" height="30" fill="#9a6a44" stroke="{OUTL}" stroke-width="3"/>'
    s += _bricks(0, 460, 300, GATE_FLOOR, 60, 26, "#c89a6a", "#8a6040", 8304, 0.25) + _bricks(780, 460, W, GATE_FLOOR, 60, 26, "#c89a6a", "#8a6040", 8305, 0.25)
    # the portal: a tiled frame, a deep pointed recess
    s += (f'<rect x="300" y="470" width="480" height="{GATE_FLOOR - 470}" fill="#2a6a8a" stroke="{OUTL}" stroke-width="4"/>'
          f'<rect x="316" y="486" width="448" height="{GATE_FLOOR - 486}" fill="#e8dcc0" stroke="{OUTL}" stroke-width="3"/>')
    for k in range(18):                       # blue and white tiles round the frame
        x = 304 + k * 26.4
        s += f'<rect x="{x:.0f}" y="474" width="22" height="10" fill="{"#f0e8d0" if k % 2 else "#1e4a7a"}"/>'
    s += (f'<path d="{_pointed_arch(330, 750, 520, GATE_FLOOR)}" fill="#3a6a8a" stroke="{OUTL}" stroke-width="4"/>'
          f'<path d="{_pointed_arch(346, 734, 540, GATE_FLOOR)}" fill="#8a5a36" stroke="{OUTL}" stroke-width="3"/>'
          f'<path d="{_pointed_arch(346, 734, 540, GATE_FLOOR)}" fill="#000" opacity="0.25"/>')
    for k in range(14):                       # muqarnas-like cells in the arch head
        x = 380 + (k % 7) * 46; y = 600 + (k // 7) * 50
        s += f'<path d="M {x} {y} q 20 -26 40 0" stroke="#e8c070" stroke-width="3" fill="none" opacity="0.6"/>'
    # the lattice window over the door
    s += (f'<rect x="470" y="660" width="140" height="80" fill="#3a2414" stroke="{OUTL}" stroke-width="3"/>'
          + "".join(f'<path d="M {470 + k * 23} 660 L {470 + k * 23} 740" stroke="#8a5a36" stroke-width="4"/>' for k in range(1, 6)) +
          "".join(f'<path d="M 470 {660 + k * 20} L 610 {660 + k * 20}" stroke="#8a5a36" stroke-width="4"/>' for k in range(1, 4)))
    # the double door: planks, studs, a ring knocker (left) and a hammer knocker (right)
    x0, y0, x1, y1 = GATE_DOOR
    s += (f'<rect x="{x0 - 10}" y="{y0 - 10}" width="{x1 - x0 + 20}" height="{y1 - y0 + 10}" fill="#4a2e18" stroke="{OUTL}" stroke-width="4"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#7a4e2c" stroke="{OUTL}" stroke-width="3"/>'
          f'<path d="M {(x0 + x1) / 2:.0f} {y0} L {(x0 + x1) / 2:.0f} {y1}" stroke="{OUTL}" stroke-width="5"/>'
          + "".join(f'<path d="M {x0 + k * 29} {y0 + 4} L {x0 + k * 29} {y1}" stroke="#5a361c" stroke-width="2.5"/>' for k in range(1, 8)))
    for yy in (y0 + 60, (y0 + y1) / 2, y1 - 70):
        for xx in range(x0 + 14, x1 - 6, 26):
            s += f'<circle cx="{xx}" cy="{yy:.0f}" r="5" fill="#c8a050" stroke="{OUTL}" stroke-width="1.5"/>'
    cx = (x0 + x1) / 2
    s += (f'<circle cx="{cx - 40:.0f}" cy="{y0 + 170}" r="20" fill="none" stroke="#2a2a2a" stroke-width="7"/>'
          f'<rect x="{cx + 32:.0f}" y="{y0 + 150}" width="16" height="44" rx="6" fill="#2a2a2a"/>')
    # the stone benches either side of the door
    lx0, lx1, rx0, rx1, sy = GATE_BENCH
    for a, b in ((lx0, lx1), (rx0, rx1)):
        s += (f'<rect x="{a}" y="{sy}" width="{b - a}" height="{GATE_FLOOR - sy}" fill="#b8a88a" stroke="{OUTL}" stroke-width="3"/>'
              f'<rect x="{a - 4}" y="{sy - 10}" width="{b - a + 8}" height="14" fill="#d8c8a8" stroke="{OUTL}" stroke-width="3"/>')
    # a vine over the wall at the right
    for k in range(30):
        x = r.uniform(860, 1100); y = r.uniform(420, 760); rr = r.uniform(22, 44)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr * 0.7:.0f}" fill="{r.choice(["#3a6a2a", "#4a7a32", "#2e5a22"])}" stroke="{OUTL}" stroke-width="2"/>'
    s += '<path d="M 1000 760 C 980 900, 1010 1000, 990 1180" stroke="#4a3020" stroke-width="12" fill="none"/>'
    # the lane: packed earth, a gutter, pebbles
    s += f'<path d="M -10 {GATE_FLOOR} L {W + 10} {GATE_FLOOR} L {W + 10} {H + 10} L -10 {H + 10} Z" fill="url(#hgf)"/>'
    s += f'<rect x="0" y="{GATE_FLOOR}" width="{W}" height="14" fill="#000" opacity="0.18"/>'
    s += f'<path d="M -10 {GATE_FLOOR + 60} L {W + 10} {GATE_FLOOR + 50}" stroke="#7a5a3a" stroke-width="10" opacity="0.5"/>'
    for k in range(60):
        x = r.uniform(0, W); y = r.uniform(GATE_FLOOR + 30, H)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(4, 12):.0f}" ry="{r.uniform(2, 5):.0f}" fill="#6a4a30" opacity="0.35"/>'
    return svg_render(s)
