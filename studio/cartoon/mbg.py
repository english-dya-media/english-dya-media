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
the fg layer, so a girl can climb out from behind it; a big willow at the left, far hills, stars; pal night)."""
import math, random
from PIL import Image, ImageFilter
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, hill, clouds, poplar, grass_tufts, oak, stars, puffy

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


def _willow(x, y, h, seed, col, dark):
    r = random.Random(seed)
    s = (f'<path d="M {x - 50} {y} C {x - 30} {y - h * 0.3}, {x - 60} {y - h * 0.55}, {x - 10} {y - h * 0.7} L {x + 30} {y - h * 0.7} '
         f'C {x + 10} {y - h * 0.5}, {x + 50} {y - h * 0.3}, {x + 60} {y} Z" fill="{dark}"/>')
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


def well(pal="night"):
    cx, rim, hw = WELL
    s = ("<defs>" + FILTERS + lg("wsky", [(0, "#060a1e", 1), (0.55, "#141e48", 1), (0.8, "#26346a", 1)]) +
         lg("wgr", [(0, "#1a2a30", 1), (1, "#0a1418", 1)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#wsky)"/>' + stars(7701, 220, 900)
    s += f'<path d="{hill(W, 960, 120, 7702)}" fill="#1a2440"/><path d="{hill(W, 1010, 90, 7703)}" fill="#141c34"/>'
    s += f'<path d="M -10 1000 C 300 980, 700 990, 1090 1000 L 1090 {H} L -10 {H} Z" fill="url(#wgr)"/>'
    s += _willow(130, 1060, 900, 7704, "#1e3a3a", "#122626")
    s += grass_tufts(7705, 1000, 1150, 60, "#16302a", "#2a4a3a")
    # the posts, the crossbar, the pulley and the rope
    for px in (cx - hw - 20, cx + hw + 20):
        s += (f'<rect x="{px - 16}" y="560" width="32" height="{rim - 520}" fill="#3a2a1c" stroke="#0e0806" stroke-width="4"/>'
              f'<path d="M {px - 10} 600 L {px - 10} {rim}" stroke="#5a4430" stroke-width="5" opacity="0.6"/>')
    s += (f'<rect x="{cx - hw - 60}" y="540" width="{2 * hw + 120}" height="34" rx="10" fill="#4a3424" stroke="#0e0806" stroke-width="4"/>'
          f'<circle cx="{cx}" cy="592" r="34" fill="#5a4430" stroke="#0e0806" stroke-width="4"/><circle cx="{cx}" cy="592" r="9" fill="#1a1008"/>'
          f'<path d="M {cx + 28} 600 L {cx + 28} {WELL_BACK + 20}" stroke="#8a7a5a" stroke-width="5"/>')
    # the back half of the wall and the dark opening
    s += (f'<path d="M {cx - hw - 20} {rim - 10} C {cx - hw - 20} {WELL_BACK - 70}, {cx + hw + 20} {WELL_BACK - 70}, {cx + hw + 20} {rim - 10} Z" fill="#3a3a44" stroke="#0e0c10" stroke-width="4"/>'
          f'<ellipse cx="{cx}" cy="{(rim + WELL_BACK) / 2 - 10:.0f}" rx="{hw + 6}" ry="{(rim - WELL_BACK) / 2 + 30:.0f}" fill="#5a5a66" stroke="#0e0c10" stroke-width="4"/>'
          f'<ellipse cx="{cx}" cy="{(rim + WELL_BACK) / 2 - 6:.0f}" rx="{hw - 20}" ry="{(rim - WELL_BACK) / 2 + 12:.0f}" fill="#030306"/>')
    s += f'<path d="M {cx - hw + 10} {WELL_BACK + 8} C {cx - 100} {WELL_BACK - 20}, {cx + 100} {WELL_BACK - 20}, {cx + hw - 10} {WELL_BACK + 8}" stroke="#7a7a88" stroke-width="5" fill="none" opacity="0.5"/>'
    # a wooden bucket on the rim at the right
    s += (f'<path d="M {cx + hw - 70} {WELL_BACK + 20} L {cx + hw - 64} {WELL_BACK - 50} L {cx + hw + 6} {WELL_BACK - 50} L {cx + hw + 12} {WELL_BACK + 20} Z" fill="#5a4026" stroke="#0e0806" stroke-width="4"/>'
          f'<path d="M {cx + hw - 64} {WELL_BACK - 50} C {cx + hw - 56} {WELL_BACK - 110}, {cx + hw - 2} {WELL_BACK - 110}, {cx + hw + 6} {WELL_BACK - 50}" stroke="#2a2a2a" stroke-width="4" fill="none"/>')
    return svg_render(s)


def well_front(pal="night"):
    """the front half of the well's wall and the grass in front of it (a fg layer: transparent above the rim)"""
    cx, rim, hw = WELL
    s = "<defs>" + FILTERS + "</defs>"
    wall = (f"M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40} "
            f"L {cx + hw + 24} {rim + 300} C {cx + hw - 20} {rim + 360}, {cx - hw + 20} {rim + 360}, {cx - hw - 24} {rim + 300} Z")
    s += f'<path d="{wall}" fill="#44444e" stroke="#0e0c10" stroke-width="5"/>'
    s += f'<clipPath id="wclip"><path d="{wall}"/></clipPath><g clip-path="url(#wclip)">'
    s += _stones(cx - hw - 40, cx + hw + 40, rim - 20, rim + 380, 7706, "#5a5a66", "#3a3a46", "#9a9aaa", rows=5, curve=30, cx=cx, hw=hw)
    s += '</g>'
    s += (f'<path d="M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40}" stroke="#6a6a78" stroke-width="22" fill="none"/>'
          f'<path d="M {cx - hw - 20} {rim - 40} C {cx - hw + 20} {rim + 26}, {cx + hw - 20} {rim + 26}, {cx + hw + 20} {rim - 40}" stroke="#0e0c10" stroke-width="3" fill="none" transform="translate(0,-11)"/>'
          f'<path d="M {cx - hw} {rim - 30} C {cx - hw + 40} {rim + 22}, {cx} {rim + 30}, {cx + 60} {rim + 22}" stroke="#a8a8b8" stroke-width="5" fill="none" opacity="0.45" transform="translate(0,-14)"/>')
    s += f'<path d="M -10 {rim + 330} C 300 {rim + 300}, 700 {rim + 320}, 1090 {rim + 300} L 1090 {H} L -10 {H} Z" fill="#0c1a1c"/>'
    s += grass_tufts(7707, rim + 260, H - 200, 70, "#10241e", "#1e3a30")
    return svg_render(s)
