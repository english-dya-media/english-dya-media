"""Painted backgrounds of Khosrow & Shirin (SVG -> PNG; cache them with bgs.cached("kh_<name>", kbg.<name>)).
Part 1: the palace of Mada'in with its great arch (madain), and Mount Bisotun's rock face at night, where Farhad cuts the stone (bisotun)."""
import math, random
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, clouds, stars
from zbg import palm

GOLD, GOLD_D = "#c9a24a", "#7a5a22"
SKY = {
    "dawn": [(0, "#33407a", 1), (0.3, "#8a6a98", 1), (0.5, "#f0a080", 1), (0.62, "#ffd8a0", 1)],
    "day": [(0, "#3c76b6", 1), (0.36, "#90bedc", 1), (0.6, "#efe6c8", 1)],
    "dusk": [(0, "#24265a", 1), (0.32, "#6a4a7a", 1), (0.5, "#e07e68", 1), (0.62, "#ffc48a", 1)],
    "night": [(0, "#04060f", 1), (0.38, "#0e1636", 1), (0.6, "#22305a", 1)],
}
BRICK = {   # the palace's brick: lit, shade, the mortar lines and edges, the dark inside of the arch
    "dawn": ("#e0b083", "#a87a58", "#6a4630", "#1e1418"),
    "day": ("#e2c49a", "#b0906a", "#6a5038", "#241a16"),
    "dusk": ("#d49a74", "#94664e", "#5a3a2c", "#1a1016"),
}
MADAIN_ARCH = (540, 1262, 225, 470)   # madain(): the great arch's opening: centre x, foot y, half width at the foot (x 315-765), top y 470
MADAIN_FLOOR = 1262                   # the forecourt in front of the palace: people stand at feet y 1300-1800


def _parabola(cx, foot, half, top, n=40):
    """points of a pointed-parabolic arch from the left foot over the top to the right foot"""
    pts = []
    for i in range(n + 1):
        u = -1 + 2 * i / n
        x = cx + half * u
        y = top + (foot - top) * abs(u) ** 2.3
        pts.append((x, y))
    return pts


def _blind_arcade(x0, x1, y0, y1, step, brick, seed=0):
    """one tier of the facade: engaged columns with small round-headed blind arches between them"""
    lit, shade, line, dark = brick
    o = f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" fill="{lit}"/>'
    n = max(1, int((x1 - x0) // step))
    w = (x1 - x0) / n
    for k in range(n):
        ax0 = x0 + k * w + w * 0.18
        ax1 = x0 + (k + 1) * w - w * 0.18
        r_ = (ax1 - ax0) / 2
        top = y0 + (y1 - y0) * 0.22
        o += (f'<path d="M {ax0:.1f} {y1 - 6:.1f} L {ax0:.1f} {top + r_:.1f} A {r_:.1f} {r_:.1f} 0 0 1 {ax1:.1f} {top + r_:.1f} L {ax1:.1f} {y1 - 6:.1f} Z" '
              f'fill="{shade}" stroke="{line}" stroke-width="2"/>'
              f'<path d="M {ax0 + 4:.1f} {y1 - 6:.1f} L {ax0 + 4:.1f} {top + r_:.1f}" stroke="{dark}" stroke-width="5" opacity="0.35"/>')
        cx_ = x0 + k * w                                  # an engaged column between the arches
        o += (f'<rect x="{cx_ - 5:.1f}" y="{y0 + 4:.1f}" width="10" height="{y1 - y0 - 8:.1f}" fill="{lit}" stroke="{line}" stroke-width="1.5"/>'
              f'<rect x="{cx_ + 1:.1f}" y="{y0 + 4:.1f}" width="4" height="{y1 - y0 - 8:.1f}" fill="{shade}" opacity="0.6"/>')
    o += (f'<rect x="{x0:.0f}" y="{y1 - 8:.0f}" width="{x1 - x0:.0f}" height="12" fill="{shade}" stroke="{line}" stroke-width="2"/>'
          f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="8" fill="{lit}" stroke="{line}" stroke-width="2"/>')
    return o


def _bricks(x0, x1, y0, y1, line, seed, op=0.22):
    """faint brick courses over a wall"""
    r = random.Random(seed)
    o = ""
    y = y0 + 6
    k = 0
    while y < y1:
        o += f'<path d="M {x0:.0f} {y:.0f} L {x1:.0f} {y:.0f}" stroke="{line}" stroke-width="1.2" opacity="{op}"/>'
        off = 0 if k % 2 else 18
        for x in range(int(x0 + off), int(x1), 36):
            if r.random() < 0.55:
                o += f'<path d="M {x} {y:.0f} L {x} {y + 9:.0f}" stroke="{line}" stroke-width="1" opacity="{op * 0.8:.2f}"/>'
        y += 9; k += 1
    return o


def madain(pal="dawn"):
    """the palace of Mada'in (Ctesiphon) from its forecourt: the great arch (Taq Kasra) in the middle of a brick facade with tiers of blind
    arcades, a dark iwan inside with a lamp, palms at the sides, a paved way to the arch; pal dawn (the sun rising at the right), day, dusk"""
    brick = BRICK[pal]
    lit, shade, line, dark = brick
    cx, foot, half, top = MADAIN_ARCH
    sun = {"dawn": (930, 1060), "day": (860, 300), "dusk": (150, 1080)}[pal]
    s = "<defs>" + FILTERS + lg("ksky", SKY[pal]) + rg("ksun", sun[0], sun[1], 700, [(0, "#fff2c8", 0.9), (0.3, "#ffc078", 0.35), (1, "#ff9050", 0)])
    s += lg("kiwan", [(0, "#0e0a10", 1), (0.7, dark, 1), (1, "#4a2c20", 1)]) + lg("kground", [(0, "#c8a074" if pal != "dusk" else "#b0806a", 1), (1, "#7a5638", 1)])
    s += "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#ksky)"/>'
    if pal != "day":
        s += clouds(W, 31, [300, 420, 560], "#e8909a" if pal == "dawn" else "#d07a80", "#ffd0a0", op=0.5)
    else:
        s += clouds(W, 31, [280, 400], "#ffffff", "#ffffff", op=0.5)
    s += f'<rect width="{W}" height="{H}" fill="url(#ksun)"/>'
    s += f'<circle cx="{sun[0]}" cy="{sun[1]}" r="46" fill="#fff4d8" opacity="0.95"/>'
    # the far plain and the river's line of palms
    s += f'<path d="{ridge(W, 1230, 24, 5101, rough=0.2)}" fill="#7a6a78" opacity="0.6"/>'
    for k in range(14):
        x = -40 + k * 86 + random.Random(5100 + k).uniform(-20, 20)
        s += palm(x, 1250, random.Random(5200 + k).uniform(70, 110), col="#4a3a4a" if pal != "day" else "#4a5a3a", n=7)
    # the facade: two wings with four tiers of blind arcades, the great arch between them
    wall_top = 700
    for (x0, x1) in ((-60, cx - half - 44), (cx + half + 44, W + 60)):
        s += f'<rect x="{x0}" y="{wall_top}" width="{x1 - x0}" height="{foot - wall_top}" fill="{lit}" stroke="{line}" stroke-width="3"/>'
        ys = [wall_top + 20, 830, 950, 1080, foot]
        for i in range(4):
            s += _blind_arcade(x0, x1, ys[i], ys[i + 1], 56 - 6 * i, brick, seed=i)
        s += _bricks(x0, x1, wall_top, wall_top + 20, line, 5300)
        s += f'<rect x="{x0}" y="{wall_top - 10}" width="{x1 - x0}" height="14" fill="{shade}" stroke="{line}" stroke-width="2"/>'
    # the arch: a thick brick ring round a dark vault
    outer = _parabola(cx, foot, half + 44, top - 70)
    inner = _parabola(cx, foot, half, top)
    ring = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in outer) + " L " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in reversed(inner)) + " Z"
    hole = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in inner) + " Z"
    s += f'<path d="{hole}" fill="url(#kiwan)"/>'
    # inside the iwan: the back wall, a high doorway glowing, a hanging lamp, the shadow of the vault
    for k in range(1, 7):                                    # the vault's brick courses going back into the dark
        f_ = 1 - k * 0.11
        pts = _parabola(cx, foot, half * f_, top + (foot - top) * (1 - f_) * 0.55)
        s += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" stroke="#5a3a2a" stroke-width="2" fill="none" opacity="{0.5 - 0.06 * k:.2f}"/>'
    s += (f'<path d="M {cx - 120} {foot} L {cx - 120} 960 Q {cx} 860 {cx + 120} 960 L {cx + 120} {foot} Z" fill="#3a2420" opacity="0.8"/>'
          f'<path d="M {cx - 60} {foot} L {cx - 60} 1060 Q {cx} 1010 {cx + 60} 1060 L {cx + 60} {foot} Z" fill="#ffb860" opacity="0.75"/>'
          f'<path d="M {cx - 60} {foot} L {cx - 60} 1060 Q {cx} 1010 {cx + 60} 1060 L {cx + 60} {foot} Z" fill="#fff0b0" opacity="0.4" filter="url(#b12)"/>'
          f'<path d="M {cx} {top + 10} L {cx} 820" stroke="#2a1a14" stroke-width="3"/>'
          f'<circle cx="{cx}" cy="836" r="16" fill="#ffc870"/><circle cx="{cx}" cy="836" r="40" fill="#ffc870" opacity="0.3" filter="url(#b12)"/>')
    s += f'<path d="{ring}" fill="{lit}" stroke="{line}" stroke-width="3"/>'
    for k in range(1, 9):                                    # the ring's brick courses
        f_ = k / 9
        pts = _parabola(cx, foot, half + 44 * f_, top - 70 * f_)
        s += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" stroke="{line}" stroke-width="1.4" fill="none" opacity="0.3"/>'
    s += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in outer[:20]) + f'" stroke="{shade}" stroke-width="16" fill="none" opacity="0.5"/>'
    # gold standards on the wings and banners
    for bx in (150, 930):
        s += (f'<rect x="{bx - 3}" y="{wall_top - 150}" width="6" height="150" fill="#3a2a1a"/>'
              f'<path d="M {bx + 3} {wall_top - 146} L {bx + 70} {wall_top - 136} L {bx + 58} {wall_top - 112} L {bx + 70} {wall_top - 88} L {bx + 3} {wall_top - 96} Z" '
              f'fill="#a01c2a" stroke="#2a0a0e" stroke-width="2"/><circle cx="{bx + 28}" cy="{wall_top - 120}" r="9" fill="{GOLD}"/>')
    # the forecourt: paving, the way to the arch, palms in front
    s += f'<rect x="0" y="{foot}" width="{W}" height="{H - foot}" fill="url(#kground)"/>'
    s += f'<path d="M {cx - half + 10} {foot} L {cx + half - 10} {foot} L {cx + 420} {H} L {cx - 420} {H} Z" fill="#e8cfa8" opacity="{0.35 if pal != "dusk" else 0.25}"/>'
    for k in range(1, 12):
        y = foot + (H - foot) * (k / 12) ** 1.6
        s += f'<path d="M 0 {y:.0f} L {W} {y:.0f}" stroke="{line}" stroke-width="{1 + 2 * k / 12:.1f}" opacity="0.18"/>'
    for k in range(-6, 7):
        s += f'<path d="M {cx + k * 30} {foot} L {cx + k * 150} {H}" stroke="{line}" stroke-width="1.4" opacity="0.14"/>'
    s += f'<rect x="0" y="{foot - 30}" width="{W}" height="60" fill="#fff0d8" opacity="0.18" filter="url(#b20)"/>'
    for x, hh, lean in ((-20, 640, 0.08), (1100, 600, -0.08)):
        s += palm(x, 1500, hh, col="#2e3a24" if pal != "dusk" else "#2a2228", lean=lean, n=10)
    if pal == "dusk":
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.12"/>'
    return svg_render(s)


# ------------------------------------------------------------------ Mount Bisotun at night
BIS_LEDGE = 1240        # bisotun(): the top of the ledge Farhad stands on (x 0-760); the cliff drops away below it
BIS_FACE = 720          # bisotun(): the foot of the great rock face rising at the right (x > 720)
BIS_HIT = (735, 900)    # where the pick strikes the face (the dressed panel x 720-960, y 640-1180)
BIS_MOON = (260, 430)


def bisotun(pal="night"):
    """Mount Bisotun at night: the moon and stars over far mountains at the left, a plain far below; a narrow rock ledge across the
    frame (BIS_LEDGE); at the right a towering rock face (from x BIS_FACE) with a smooth dressed panel and the first carved lines"""
    r = random.Random(5400)
    s = "<defs>" + FILTERS + lg("bsky", SKY["night"]) + rg("bmoon", BIS_MOON[0], BIS_MOON[1], 520, [(0, "#d8e0ff", 0.55), (0.3, "#8a9ad8", 0.18), (1, "#4a5aa0", 0)])
    s += lg("bface", [(0, "#4a4858", 1), (0.6, "#3a3848", 1), (1, "#2a2836", 1)], vertical=False)
    s += lg("bledge", [(0, "#4e4c5c", 1), (1, "#22202c", 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#bsky)"/>' + stars(5401, 160, 1100) + f'<rect width="{W}" height="{H}" fill="url(#bmoon)"/>'
    mx, my = BIS_MOON
    s += f'<circle cx="{mx}" cy="{my}" r="54" fill="#f4f2e6"/><circle cx="{mx - 14}" cy="{my - 10}" r="10" fill="#d8d6ca" opacity="0.6"/><circle cx="{mx + 16}" cy="{my + 14}" r="7" fill="#d8d6ca" opacity="0.6"/>'
    s += clouds(W, 5402, [560, 700], "#3a4470", "#8a9ad0", op=0.45)
    s += f'<path d="{ridge(W, 1150, 120, 5403, rough=0.5)}" fill="#1c2034"/>'
    s += f'<path d="{ridge(W, 1230, 70, 5404, rough=0.4)}" fill="#141828"/>'
    s += f'<rect x="0" y="1180" width="{W}" height="80" fill="#6a7aa8" opacity="0.12" filter="url(#b20)"/>'
    # the plain far below the ledge
    s += f'<rect x="0" y="1300" width="{W}" height="{H - 1300}" fill="#0c0e18"/>'
    # the rock face: a wall rising from the ledge at the right, rough edges, strata and cracks, a moonlit rim
    edge = [(BIS_FACE, BIS_LEDGE), (BIS_FACE - 8, 1100), (BIS_FACE + 6, 980), (BIS_FACE - 4, 860), (BIS_FACE + 10, 740), (BIS_FACE - 2, 620),
            (BIS_FACE + 30, 500), (BIS_FACE + 70, 380), (BIS_FACE + 120, 260), (BIS_FACE + 150, 120), (BIS_FACE + 170, -20)]
    face = "M " + " L ".join(f"{x} {y}" for x, y in edge) + f" L {W + 20} -20 L {W + 20} {BIS_LEDGE + 20} Z"
    s += f'<path d="{face}" fill="url(#bface)" stroke="#16141e" stroke-width="4"/>'
    s += '<path d="M ' + " L ".join(f"{x + 4} {y}" for x, y in edge) + '" stroke="#9aa4d0" stroke-width="5" fill="none" opacity="0.55"/>'
    for k in range(14):
        y = 80 + k * 85 + r.uniform(-20, 20)
        x0 = BIS_FACE + 40 + r.uniform(0, 120)
        s += f'<path d="M {x0:.0f} {y:.0f} q {r.uniform(60, 120):.0f} {r.uniform(-14, 14):.0f} {r.uniform(160, 340):.0f} {r.uniform(-10, 10):.0f}" stroke="#22202c" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.6"/>'
    for k in range(7):
        x = BIS_FACE + r.uniform(140, 340); y = r.uniform(100, 600)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-20, 20):.0f} {r.uniform(60, 140):.0f} l {r.uniform(-16, 16):.0f} {r.uniform(40, 100):.0f}" stroke="#181620" stroke-width="3" fill="none" opacity="0.7"/>'
    # the dressed panel he has cut: smoother, lighter, with chisel marks and the first outline of a carved figure on a horse
    px0, py0, px1, py1 = BIS_FACE + 6, 640, BIS_FACE + 250, 1180
    s += f'<path d="M {px0} {py1} L {px0 + 4} {py0 + 30} Q {px0 + 10} {py0} {px0 + 60} {py0 - 6} L {px1} {py0 - 20} L {px1 + 10} {py1} Z" fill="#5a586a" stroke="#22202c" stroke-width="3"/>'
    for k in range(40):
        x = r.uniform(px0 + 20, px1 - 10); y = r.uniform(py0 + 10, py1 - 20)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(6, 14):.0f} {r.uniform(-3, 3):.0f}" stroke="#3a3848" stroke-width="2" opacity="0.6"/>'
    hx, hy = px0 + 150, 980                                   # the first lines of a rider carved in the stone
    s += (f'<path d="M {hx - 70} {hy + 60} C {hx - 60} {hy + 10}, {hx + 30} {hy}, {hx + 70} {hy + 20} L {hx + 90} {hy - 20} L {hx + 100} {hy - 10} '
          f'L {hx + 84} {hy + 36} C {hx + 70} {hy + 70}, {hx + 50} {hy + 90}, {hx + 40} {hy + 150} M {hx - 50} {hy + 70} L {hx - 60} {hy + 150} '
          f'M {hx - 10} {hy + 20} C {hx - 14} {hy - 30}, {hx} {hy - 60}, {hx + 4} {hy - 90} M {hx + 4} {hy - 90} m -16 -10 a 18 22 0 1 0 32 0 a 18 22 0 1 0 -32 0" '
          f'stroke="#2a2836" stroke-width="5" fill="none" opacity="0.75"/>'
          f'<path d="M {hx - 70} {hy + 60} C {hx - 60} {hy + 10}, {hx + 30} {hy}, {hx + 70} {hy + 20}" stroke="#8a8aa8" stroke-width="2" fill="none" opacity="0.5" transform="translate(-3,-3)"/>')
    # the ledge: a rock shelf across the frame with a rough front edge dropping into the dark; chips of stone on it
    ledge = [(-20, BIS_LEDGE + 6)] + [(x, BIS_LEDGE + r.uniform(-6, 6)) for x in range(40, 1100, 60)] + [(1100, BIS_LEDGE)]
    lpath = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in ledge) + f" L 1100 {BIS_LEDGE + 120} " + " ".join(
        f"L {x:.0f} {BIS_LEDGE + 90 + r.uniform(-30, 40):.0f}" for x in range(1060, -40, -70)) + f" L -20 {BIS_LEDGE + 120} Z"
    s += f'<path d="{lpath}" fill="url(#bledge)" stroke="#121018" stroke-width="3"/>'
    s += '<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in ledge) + '" stroke="#8a90b8" stroke-width="3" fill="none" opacity="0.5"/>'
    for k in range(30):
        x = r.uniform(BIS_FACE - 160, BIS_FACE + 40); y = BIS_LEDGE + r.uniform(-4, 14)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(6, 14):.0f} {r.uniform(-8, -2):.0f} l {r.uniform(4, 10):.0f} {r.uniform(4, 9):.0f} Z" fill="#5a586a" stroke="#22202c" stroke-width="1.5"/>'
    s += f'<rect x="0" y="{BIS_LEDGE + 100}" width="{W}" height="400" fill="#070810" opacity="0.6" filter="url(#b40)"/>'
    return svg_render(s)
