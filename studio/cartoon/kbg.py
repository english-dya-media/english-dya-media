"""Painted backgrounds of Khosrow & Shirin (SVG -> PNG; cache them with bgs.cached("kh_<name>", kbg.<name>)).
Part 1: the palace of Mada'in with its great arch (madain), and Mount Bisotun's rock face at night, where Farhad cuts the stone (bisotun)."""
import math, random
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, clouds, stars
from zbg import palm
import zbg
from bgs import hill, poplar, grass_tufts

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


# ------------------------------------------------------------------ part 2: Shirin's meadow in Armenia
ARM = {   # sky stops, sun (x, y, colour) or None, far mountains (fill, snow, shade), hills (far, near), grass (top, bottom), tent light
    "morning": dict(sky=[(0, "#4a7ab8", 1), (0.3, "#9cc2de", 1), (0.48, "#f2e2c6", 1), (0.54, "#ffe6c4", 1)], sun=(960, 860, "#fff4d6"),
                    mts=("#8a9cc0", "#fff8f0", "#6a7aa0"), hills=("#86ac5a", "#5e9040"), grass=("#8cb24e", "#4a7a30"), lit=False),
    "day": dict(sky=[(0, "#3e7cc4", 1), (0.34, "#98c4e8", 1), (0.5, "#e4f2f4", 1)], sun=None,
                mts=("#8aa2c4", "#ffffff", "#6a80a8"), hills=("#7aa456", "#5a8e40"), grass=("#86ae4e", "#4a7a30"), lit=False),
    "dawn": dict(sky=[(0, "#1c2250", 1), (0.28, "#46467a", 1), (0.44, "#b4849e", 1), (0.52, "#f0bc9c", 1)], sun=None,
                 mts=("#4e5880", "#d4d4ee", "#3a4268"), hills=("#3e5444", "#2e4436"), grass=("#3e5a38", "#1e3222"), lit=True),
    "night": dict(sky=[(0, "#060a1e", 1), (0.35, "#141e44", 1), (0.5, "#28305a", 1)], sun=None,
                  mts=("#2a3456", "#a8b4d8", "#1e2846"), hills=("#1e2a30", "#152024"), grass=("#1c2a24", "#0a120e"), lit=True),
}
ARM_TREE = (130, 1330)          # armenia(): the plane tree's trunk foot (trunk x 60-200); its low branch reaches right
ARM_HANG = (470, 842)           # armenia(): where a painting hangs from the low branch (cord top)
ARM_TENTS = [(560, 1196, 150, 170, "#c8402a"), (800, 1212, 230, 250, "#3a7ac0"), (985, 1200, 160, 180, "#c8402a")]   # x, base y, w, h, trim
ARM_GROUND = 1250               # armenia(): people stand at feet y 1250-1800 (horses tethered by the tents at about y 1240)


def _ararat(p, x0=380, scale=1.0):
    """the two snowy cones of Ararat far away (the big one at x0 + 300, the small one at x0 + 600)"""
    fill, snow, shade = p["mts"]
    s = ""
    for cx, top, half, base in ((x0 + 300, 600, 420, 1010), (x0 + 610, 790, 230, 1010)):
        top = base - (base - top) * scale
        d = f"M {cx - half} {base} C {cx - half * 0.5:.0f} {base - (base - top) * 0.55:.0f}, {cx - half * 0.16:.0f} {top + 20:.0f}, {cx} {top:.0f} C {cx + half * 0.16:.0f} {top + 20:.0f}, {cx + half * 0.5:.0f} {base - (base - top) * 0.55:.0f}, {cx + half} {base} Z"
        s += f'<path d="{d}" fill="{fill}"/>'
        s += f'<path d="M {cx} {top:.0f} C {cx + half * 0.16:.0f} {top + 20:.0f}, {cx + half * 0.5:.0f} {base - (base - top) * 0.55:.0f}, {cx + half} {base} L {cx + half * 0.3:.0f} {base} C {cx + half * 0.2:.0f} {base - (base - top) * 0.5:.0f}, {cx + 20} {top + 60:.0f}, {cx} {top:.0f} Z" fill="{shade}" opacity="0.55"/>'
        sh = (base - top) * 0.34                                     # the snow cap with a ragged lower edge
        pts = [(cx - half * 0.3, top + sh)]
        for k in range(1, 9):
            u = k / 9
            pts.append((cx - half * 0.3 + half * 0.6 * u, top + sh + (18 if k % 2 else -14) * scale))
        pts.append((cx + half * 0.3, top + sh))
        d2 = f"M {cx} {top:.0f} C {cx + half * 0.1:.0f} {top + 12:.0f}, {cx + half * 0.22:.0f} {top + sh * 0.6:.0f}, {cx + half * 0.3:.0f} {top + sh:.0f} " + \
             " ".join(f"L {x:.0f} {y:.0f}" for x, y in reversed(pts)) + f" C {cx - half * 0.22:.0f} {top + sh * 0.6:.0f}, {cx - half * 0.1:.0f} {top + 12:.0f}, {cx} {top:.0f} Z"
        s += f'<path d="{d2}" fill="{snow}" opacity="0.95"/>'
        s += f'<path d="M {cx} {top:.0f} C {cx + half * 0.1:.0f} {top + 12:.0f}, {cx + half * 0.22:.0f} {top + sh * 0.6:.0f}, {cx + half * 0.3:.0f} {top + sh:.0f} L {cx + 10} {top + sh:.0f} Z" fill="{shade}" opacity="0.35"/>'
    return s


def _plane_crown(cx, cy, w, h, seed, cols, sun=0.0, n=60):
    """a plane tree's crown: overlapping leafy clusters in four tones (dark below, light at the top); sun > 0 adds warm glints"""
    r = random.Random(seed)
    blobs = [(cx + r.uniform(-w / 2, w / 2), cy + r.uniform(-h / 2, h / 2), r.uniform(0.09, 0.16) * w) for _ in range(n)]
    s = ""
    for k, (col, dy, f) in enumerate(((cols[0], 16, 1.0), (cols[1], 0, 0.9), (cols[2], -14, 0.66), (cols[3], -26, 0.38))):
        for x, y, rr in blobs:
            if k >= 2 and y > cy + h * 0.15 * (1 if k == 2 else -0.2):
                continue
            s += f'<circle cx="{x + (6 if k else 0):.0f}" cy="{y + dy:.0f}" r="{rr * f:.0f}" fill="{col}"/>'
    if sun:
        for x, y, rr in blobs[: n // 3]:
            if y < cy:
                s += f'<circle cx="{x + 10:.0f}" cy="{y - 20:.0f}" r="{rr * 0.22:.0f}" fill="#f6e8a0" opacity="{0.5 * sun:.2f}"/>'
    return s


def _bark(x0, x1, y0, y1, seed, cols=("#cfc4a4", "#8a8a62", "#a8a07c")):
    """the mottled bark of a plane tree: pale patches"""
    r = random.Random(seed)
    s = ""
    for k in range(int((y1 - y0) / 28)):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); w = r.uniform(14, 40); h = r.uniform(10, 26)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{h:.0f}" fill="{r.choice(cols)}" opacity="0.55"/>'
    return s


def armenia(pal="morning", tall=False):
    """Shirin's meadow in Armenia: Ararat's two snowy cones far away, green hills, the princess's round pavilions (ARM_TENTS: white with
    red or blue trim, her big blue one in the middle), a stream across the middle distance, an old plane tree at the left (ARM_TREE) with a
    long low branch (a painting hangs from it at ARM_HANG), wild flowers. People stand at feet y 1250-1800. pal morning (the sun low at the
    right) | day | dawn (before sunrise, the tents lit inside) | night; tall=True: 2400 px high (more meadow below), to lift the view with
    py < 0 and bg_par 1.0 so that people near the camera keep their faces above the subtitles"""
    p = ARM[pal]
    HH = 2400 if tall else H
    r = random.Random(5600)
    s = "<defs>" + FILTERS + lg("asky", p["sky"]) + lg("agr", [(0, p["grass"][0], 1), (1, p["grass"][1], 1)])
    if p["sun"]:
        sx, sy, sc = p["sun"]
        s += rg("asun", sx, sy, 700, [(0, sc, 0.9), (0.18, sc, 0.42), (1, sc, 0)])
    if pal == "dawn":
        s += rg("aglow", 900, 1000, 800, [(0, "#ffd0a0", 0.55), (0.4, "#f0a090", 0.18), (1, "#f0a090", 0)])
    s += "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#asky)"/>'
    if pal == "night":
        s += stars(5601, 160, 900) + '<circle cx="250" cy="420" r="38" fill="#eef2ff"/><circle cx="250" cy="420" r="90" fill="#c8d4ff" opacity="0.15" filter="url(#b20)"/>'
    elif pal == "dawn":
        s += stars(5602, 70, 560) + f'<rect width="{W}" height="{H}" fill="url(#aglow)"/>'
        s += clouds(W, 5603, [560, 700, 820], col="#c88aa0", hi="#ffd0b0", op=0.4)
    else:
        s += clouds(W, 5604, [380, 520, 660], col="#ffffff" if pal == "day" else "#ffe8d8", hi="#fffaf0", op=0.45)
    if p["sun"]:
        s += f'<rect width="{W}" height="{H}" fill="url(#asun)"/><circle cx="{p["sun"][0]}" cy="{p["sun"][1]}" r="46" fill="{p["sun"][2]}"/>'
    # far ranges and Ararat
    s += f'<path d="{ridge(W, 1010, 160, 5605, rough=0.4)}" fill="{p["mts"][2]}" opacity="0.6"/>'
    s += _ararat(p, 330)
    s += f'<rect x="0" y="960" width="{W}" height="80" fill="#ffffff" opacity="{0.1 if pal in ("night", "dawn") else 0.18}" filter="url(#b20)"/>'
    s += f'<path d="{hill(W, 1060, 80, 5606)}" fill="{p["hills"][0]}"/>'
    for x, h in ((40, 150), (300, 120), (360, 160), (700, 130)):
        s += poplar(x, 1080, h, col=p["hills"][1], dark=p["grass"][1])
    s += f'<path d="{hill(W, 1120, 50, 5607)}" fill="{p["hills"][1]}"/>'
    s += f'<rect x="0" y="1110" width="{W}" height="{HH - 1110}" fill="url(#agr)"/>'
    # the stream: a bright winding band across the middle distance
    water = "#9cc8e0" if pal in ("morning", "day") else ("#7a8ab8" if pal == "dawn" else "#3a4a7a")
    st = [(-20, 1150), (180, 1158), (360, 1146), (540, 1160), (760, 1150), (940, 1162), (1100, 1154)]
    top = "M " + " L ".join(f"{x} {y}" for x, y in st)
    bot = " L ".join(f"{x} {y + 16 + 6 * (i % 2)}" for i, (x, y) in enumerate(reversed(st)))
    s += f'<path d="{top} L {bot} Z" fill="{water}" opacity="0.9"/>'
    s += f'<path d="{top}" stroke="#ffffff" stroke-width="2" fill="none" opacity="0.5"/>'
    # the pavilions
    cloth, shade = ("#f4efe2", "#c8c0ae") if pal in ("morning", "day") else (("#c8c4d8", "#8a88a4") if pal == "dawn" else ("#7a7a92", "#4a4a62"))
    for x, y, w, h, trim in ARM_TENTS:
        s += f'<ellipse cx="{x}" cy="{y + 4}" rx="{w * 0.6:.0f}" ry="10" fill="#000" opacity="0.15"/>'
        s += zbg._tent(x, y, w, h, cloth, shade, trim if trim != "#3a7ac0" else "#4a8ad0", door=True, lit=p["lit"],
                       pennant="#e0b040" if trim == "#3a7ac0" else "#4a8ad0", sc=w / 220)
        if p["lit"]:
            s += f'<ellipse cx="{x}" cy="{y - h * 0.15:.0f}" rx="{w * 0.4:.0f}" ry="{h * 0.25:.0f}" fill="#ffb060" opacity="0.18" filter="url(#b20)"/>'
    # the old plane tree at the left with its long low branch
    tx, ty = ARM_TREE
    trunk = "#6a5a44" if pal in ("morning", "day") else ("#3a3440" if pal == "dawn" else "#22202a")
    s += f'<ellipse cx="{tx + 40}" cy="{ty + 6}" rx="190" ry="22" fill="#000" opacity="0.18"/>'
    s += (f'<path d="M {tx - 80} {ty} C {tx - 60} {ty - 140}, {tx - 80} {ty - 320}, {tx - 50} {ty - 560} L {tx + 40} {ty - 560} '
          f'C {tx + 60} {ty - 330}, {tx + 50} {ty - 150}, {tx + 90} {ty} Z" fill="{trunk}" stroke="#2a1a10" stroke-width="4"/>')
    if pal in ("morning", "day"):
        s += _bark(tx - 60, tx + 50, ty - 540, ty - 30, 5608)
    hx, hy = ARM_HANG
    s += (f'<path d="M {tx + 20} {ty - 470} C {tx + 140} {ty - 520}, {hx - 80} {hy - 30}, {hx + 160} {hy - 70}" stroke="{trunk}" stroke-width="30" fill="none" stroke-linecap="round"/>'
          f'<path d="M {tx + 20} {ty - 470} C {tx + 140} {ty - 520}, {hx - 80} {hy - 30}, {hx + 160} {hy - 70}" stroke="#2a1a10" stroke-width="3" fill="none" opacity="0.5"/>'
          f'<path d="M {tx - 30} {ty - 540} C {tx - 120} {ty - 640}, {tx - 160} {ty - 700}, {tx - 200} {ty - 760}" stroke="{trunk}" stroke-width="34" fill="none" stroke-linecap="round"/>'
          f'<path d="M {tx + 20} {ty - 550} C {tx + 60} {ty - 680}, {tx + 120} {ty - 760}, {tx + 200} {ty - 820}" stroke="{trunk}" stroke-width="30" fill="none" stroke-linecap="round"/>')
    leaf = {"morning": ("#2e5a22", "#3e7a2a", "#5e9a3a", "#8ac05a"), "day": ("#2e5a22", "#3e7a2a", "#5e9a3a", "#8ac05a"),
            "dawn": ("#1a2a24", "#24382c", "#2e4836", "#3e5a44"), "night": ("#0e1612", "#14201a", "#1a2a22", "#22342a")}[pal]
    s += _plane_crown(tx + 40, ty - 860, 640, 380, 5609, leaf, sun=1.0 if pal == "morning" else 0.0, n=70)
    s += _plane_crown(hx + 60, hy - 140, 300, 120, 5610, leaf, sun=1.0 if pal == "morning" else 0.0, n=22)
    # grass, flowers
    s += grass_tufts(5611, 1180, HH - 20, 110 if not tall else 150, col=p["grass"][1], hi=p["grass"][0])
    fl = ["#f05a7a", "#f6d04a", "#ffffff", "#b07ae0", "#f08a3a"]
    for k in range(150 if not tall else 200):
        x = r.uniform(0, W); y = r.uniform(1180, HH - 20); sc = 0.5 + (y - 1100) / 700
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3.2 * sc:.1f}" fill="{fl[k % 5]}" opacity="{0.5 if pal in ("night", "dawn") else 0.9}"/>'
    if pal == "night":
        s += f'<rect width="{W}" height="{HH}" fill="#0a1030" opacity="0.18"/>'
    return svg_render(s, W, HH)


# the plane tree close (arm_tree): the branch the paintings hang from, and the trunk as a separate foreground layer (arm_trunk), so a man
# can hide behind it. Use bg_par=1.0 so the painting on its cord stays on the branch when the camera moves.
TREE_HANG = (535, 452)           # arm_tree("plane"): the cord's knot under the branch; the painting hangs below it
WILLOW_HANG = (520, 470)         # arm_tree(…, kind="willow"): the same on the willow by the stream (another tree, day 2)
TREE_FEET = (1560, 1720)         # arm_tree(): people stand at feet y 1560-1720 (scale ~0.6-0.68 keeps the faces at the painting's height)
TRUNK_X = (-30, 250)             # arm_trunk(): the trunk covers x -30..250 (a man at x ~120 is hidden behind it)


def _far_meadow(p, pal, k=1.25, dy=-60):
    """the meadow far behind the tree, bigger and soft (for the close views): hills, Ararat, the stream and the pavilions"""
    s = f'<g transform="translate(540,{1150 + dy}) scale({k}) translate(-540,-1150)">'
    s += f'<path d="{ridge(W, 1010, 160, 5605, rough=0.4)}" fill="{p["mts"][2]}" opacity="0.6"/>' + _ararat(p, 330)
    s += f'<path d="{hill(W, 1060, 80, 5606)}" fill="{p["hills"][0]}"/>'
    s += f'<path d="{hill(W, 1120, 50, 5607)}" fill="{p["hills"][1]}"/>'
    s += f'<rect x="-400" y="1110" width="{W + 800}" height="900" fill="{p["grass"][0]}"/>'
    water = "#9cc8e0" if pal in ("morning", "day") else "#7a8ab8"
    s += f'<path d="M -200 1150 C 200 1140, 500 1166, 760 1150 C 900 1144, 1100 1160, 1300 1152 L 1300 1172 C 1000 1180, 700 1166, -200 1170 Z" fill="{water}" opacity="0.85"/>'
    cloth, shade = ("#f4efe2", "#c8c0ae") if pal in ("morning", "day") else ("#c8c4d8", "#8a88a4")
    for x, y, w, h, trim in ARM_TENTS:
        s += zbg._tent(x, y, w, h, cloth, shade, trim if trim != "#3a7ac0" else "#4a8ad0", door=True, lit=p["lit"],
                       pennant="#e0b040" if trim == "#3a7ac0" else "#4a8ad0", sc=w / 220)
    return s + "</g>"


def arm_tree(pal="morning", kind="plane"):
    """close on the tree where the paintings hang: the far meadow soft behind, the near grass from y 1300, a big branch across the top
    (the plane tree: from the trunk at the left, TREE_HANG; kind="willow": a willow at the right by the stream, its branch reaching left,
    WILLOW_HANG, long hanging leaves); the plane's trunk is NOT drawn (arm_trunk() is its foreground layer). pal morning | dawn"""
    p = ARM[pal]
    s = "<defs>" + FILTERS + lg("tsky", p["sky"]) + lg("tgr", [(0, p["grass"][0], 1), (1, p["grass"][1], 1)])
    if p["sun"]:
        sx, sy, sc = p["sun"]
        s += rg("tsun", sx + 80, sy - 120, 800, [(0, sc, 0.85), (0.2, sc, 0.38), (1, sc, 0)])
    s += "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#tsky)"/>'
    s += clouds(W, 5620, [520, 640], col="#ffffff" if pal != "dawn" else "#c88aa0", hi="#fffaf0", op=0.4)
    if p["sun"]:
        s += f'<rect width="{W}" height="{H}" fill="url(#tsun)"/>'
    s += f'<g filter="url(#b6)">{_far_meadow(p, pal)}</g>'
    s += f'<path d="M -20 1300 C 300 1280, 700 1296, 1100 1284 L 1100 {H} L -20 {H} Z" fill="url(#tgr)"/>'
    s += grass_tufts(5621, 1300, H - 10, 90, col=p["grass"][1], hi=p["grass"][0])
    r = random.Random(5622)
    fl = ["#f05a7a", "#f6d04a", "#ffffff", "#b07ae0", "#f08a3a"]
    for k in range(70):
        x = r.uniform(0, W); y = r.uniform(1320, H - 20); sc = 0.8 + (y - 1300) / 500
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3.6 * sc:.1f}" fill="{fl[k % 5]}" opacity="{0.6 if pal == "dawn" else 0.9}"/>'
    bark = "#7a6a50" if pal != "dawn" else "#4a4250"
    leaf = ("#2e5a22", "#3e7a2a", "#5e9a3a", "#8ac05a") if pal != "dawn" else ("#1e3026", "#28402e", "#34503a", "#48664a")
    if kind == "plane":
        hx, hy = TREE_HANG
        # the crown across the top (behind), then the big branch from the trunk (left) sweeping up to the right, twigs, leaf clusters
        s += _crown_band(-60, 1140, -140, 250, 5623, leaf, sun=1.0 if pal == "morning" else 0.0)
        b0, b1, b2 = (150, 640), (560, 380), (1160, 300)
        def bz(u):
            return ((1 - u) ** 2 * b0[0] + 2 * u * (1 - u) * b1[0] + u * u * b2[0], (1 - u) ** 2 * b0[1] + 2 * u * (1 - u) * b1[1] + u * u * b2[1])
        for u, ang, L in ((0.3, -70, 230), (0.55, -50, 210), (0.78, -80, 170), (0.66, 25, 110), (0.9, 15, 150)):
            x, y = bz(u)
            ex, ey = x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang))
            s += f'<path d="M {x:.0f} {y:.0f} Q {(x + ex) / 2 + 20:.0f} {(y + ey) / 2:.0f} {ex:.0f} {ey:.0f}" stroke="{bark}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            s += f'<path d="M {x:.0f} {y:.0f} Q {(x + ex) / 2 + 20:.0f} {(y + ey) / 2:.0f} {ex:.0f} {ey:.0f}" stroke="#2a1a10" stroke-width="2" fill="none" opacity="0.5"/>'
        up = [bz(k / 20) for k in range(21)]
        th = [80 - 52 * (k / 20) for k in range(21)]
        poly = [(x, y - t_ / 2) for (x, y), t_ in zip(up, th)] + [(x, y + t_ / 2) for (x, y), t_ in reversed(list(zip(up, th)))]
        s += '<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in poly) + f' Z" fill="{bark}" stroke="#2a1a10" stroke-width="4"/>'
        s += '<path d="M ' + " L ".join(f"{x:.0f} {y + t_ * 0.28:.0f}" for (x, y), t_ in zip(up, th)) + '" stroke="#3a2a1a" stroke-width="7" fill="none" opacity="0.3"/>'
        s += '<path d="M ' + " L ".join(f"{x:.0f} {y - t_ * 0.3:.0f}" for (x, y), t_ in zip(up, th)) + '" stroke="#d8cdb0" stroke-width="4" fill="none" opacity="0.35"/>'
        if pal != "dawn":
            for k in range(24):
                x, y = bz(r.uniform(0.05, 0.85))
                s += f'<ellipse cx="{x + r.uniform(-8, 8):.0f}" cy="{y + r.uniform(-9, 9):.0f}" rx="{r.uniform(9, 18):.0f}" ry="{r.uniform(5, 9):.0f}" fill="{r.choice(["#cfc4a4", "#a8a07c", "#8a8a62"])}" opacity="0.5"/>'
        s += _crown_band(820, 1180, 180, 330, 5624, leaf, sun=1.0 if pal == "morning" else 0.0, n=22)
        for k in range(12):                                     # small clusters of leaves along the branch, none near the painting
            x, y = bz(r.uniform(0.12, 0.92))
            if abs(x - hx) < 110:
                continue
            s += _cluster(x + r.uniform(-20, 20), y + r.uniform(-30, 26), r.uniform(26, 40), leaf, r.random())
    else:
        hx, hy = WILLOW_HANG
        # a willow at the right by the stream: its trunk x 860-1080, a branch reaching left over the painting, long hanging strands
        s += _crown_band(-60, 1140, -140, 260, 5625, leaf, sun=1.0 if pal == "morning" else 0.0)
        s += (f'<path d="M 840 {H} C 880 1500, 850 1100, 890 700 C 900 560, 950 420, 980 280 L 1100 280 L 1100 {H} Z" fill="{bark}" stroke="#2a1a10" stroke-width="4"/>'
              f'<path d="M 890 700 C 900 560, 950 420, 980 280 L 1010 280 C 980 420, 940 560, 930 700 C 920 1100, 940 1500, 920 {H} L 880 {H} C 900 1500, 880 1100, 890 700 Z" fill="#3a2a1a" opacity="0.25"/>')
        for k in range(16):
            y = r.uniform(320, 1880)
            s += f'<path d="M {r.uniform(900, 1060):.0f} {y:.0f} q {r.uniform(-6, 6):.0f} 30 {r.uniform(-4, 4):.0f} {r.uniform(50, 110):.0f}" stroke="#3a2a1a" stroke-width="3" fill="none" opacity="0.4"/>'
        br = "M 920 560 C 780 470, 620 452, 380 470 C 300 476, 220 500, 150 544"
        s += f'<path d="{br}" stroke="{bark}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="{br}" stroke="#2a1a10" stroke-width="3" fill="none" opacity="0.5"/>'
        for k in range(46):                                    # long hanging strands of narrow leaves
            x = r.uniform(80, 1080)
            if abs(x - hx) < 130:
                continue
            y0 = r.uniform(300, 500) if x > 160 else r.uniform(260, 420); L = r.uniform(200, 460)
            sw = r.uniform(-26, 26)
            col = r.choice(leaf[1:3])
            for j in range(int(L / 26)):
                u = j / max(1, int(L / 26) - 1)
                px = x + sw * u * u; py = y0 + L * u
                ang = 90 + sw * 0.8 * u + (18 if j % 2 else -18)
                s += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="15" ry="5" transform="rotate({ang:.0f},{px:.1f},{py:.1f})" fill="{col}"/>'
    return svg_render(s)


def _crown_band(x0, x1, y0, y1, seed, cols, sun=0.0, n=80):
    """foliage filling the box x0..x1, y0..y1 (centres; blobs reach ~110 px further): dark at the bottom, light on top, glints in the sun"""
    r = random.Random(seed)
    blobs = [(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 112)) for _ in range(n)]
    s = ""
    for k, (col, dy, f) in enumerate(((cols[0], 14, 1.0), (cols[1], 0, 0.88), (cols[2], -14, 0.62), (cols[3], -26, 0.34))):
        for x, y, rr in blobs:
            if k >= 2 and y > y0 + (y1 - y0) * (0.7 if k == 2 else 0.45):
                continue
            s += f'<circle cx="{x + (6 if k else 0):.0f}" cy="{y + dy:.0f}" r="{rr * f:.0f}" fill="{col}"/>'
    if sun:
        for x, y, rr in blobs[: n // 3]:
            s += f'<circle cx="{x + 12:.0f}" cy="{y - 24:.0f}" r="{rr * 0.2:.0f}" fill="#f6e8a0" opacity="{0.45 * sun:.2f}"/>'
    return s


def _cluster(x, y, size, cols, u=0.5):
    """a small bunch of leaves (three overlapping ovals with a light edge)"""
    s = ""
    for k, (dx, dy, a) in enumerate(((-0.6, 0.1, -30), (0.5, 0.0, 25), (0.0, -0.45, 0))):
        cx, cy = x + dx * size, y + dy * size
        s += (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{size * 0.62:.1f}" ry="{size * 0.42:.1f}" transform="rotate({a + 20 * (u - 0.5):.0f},{cx:.1f},{cy:.1f})" '
              f'fill="{cols[1 + (k % 2)]}" stroke="{cols[0]}" stroke-width="2"/>')
    return s


def _leaf(x, y, size, ang, col, dark):
    """one five-pointed plane leaf on a short stalk"""
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = size if k % 2 == 0 else size * 0.48
        pts.append((x + rr * math.cos(a), y + size * 0.5 + rr * math.sin(a)))
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
    return (f'<g transform="rotate({ang:.1f},{x:.1f},{y:.1f})"><path d="M {x:.1f} {y - size * 0.2:.1f} L {x:.1f} {y + size * 0.5:.1f}" stroke="{dark}" stroke-width="2"/>'
            f'<path d="{d}" fill="{col}" stroke="{dark}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M {x:.1f} {y + size * 0.5:.1f} L {x:.1f} {y + size * 1.3:.1f} M {x:.1f} {y + size * 0.6:.1f} L {x - size * 0.7:.1f} {y + size * 0.2:.1f} M {x:.1f} {y + size * 0.6:.1f} L {x + size * 0.7:.1f} {y + size * 0.2:.1f}" stroke="{dark}" stroke-width="1.5" opacity="0.6"/></g>')


def arm_trunk(pal="morning"):
    """the plane tree's trunk for the close views (a transparent foreground layer, x TRUNK_X): mottled bark, roots on the grass at y ~1600,
    the branch's root at the top (it joins arm_tree's branch at about (150, 640))"""
    bark = "#7a6a50" if pal != "dawn" else "#4a4250"
    s = "<defs>" + FILTERS + lg("trk", [(0, "#4a3e2e" if pal != "dawn" else "#2a2430", 1), (0.6, bark, 1), (1, "#9a8a68" if pal != "dawn" else "#5a5260", 1)], vertical=False) + "</defs>"
    d = ("M -40 1700 C 0 1640, 20 1500, 10 1300 C 0 1000, 20 700, 40 300 C 50 100, 60 -20, 70 -40 L 220 -40 C 210 100, 200 300, 210 520 "
         "C 230 560, 260 600, 230 680 C 200 760, 220 1000, 230 1300 C 240 1500, 270 1640, 330 1700 Z")
    s += f'<path d="{d}" fill="url(#trk)" stroke="#2a1a10" stroke-width="5"/>'
    s += '<path d="M 330 1700 C 360 1690, 380 1700, 400 1712 L 300 1720 Z M -40 1700 C -60 1690, -80 1700, -90 1712 L 20 1720 Z" fill="#4a3e2e" stroke="#2a1a10" stroke-width="3"/>'
    if pal != "dawn":
        s += _bark(20, 210, 0, 1660, 5630, cols=("#d8cdb0", "#a8a07c", "#8a8a62"))
    s += '<path d="M 60 300 C 50 700, 40 1100, 50 1600" stroke="#2a1a10" stroke-width="6" fill="none" opacity="0.25"/>'
    s += '<ellipse cx="150" cy="1712" rx="260" ry="24" fill="#000" opacity="0.18"/>'
    return svg_render(s)


def hills_strip(pal="sunrise"):
    """a long strip of Armenian hills for a tracking shot (3600 x 1920, crop a moving window): the sky at sunrise, far snowy ranges, rolling
    green hills, poplars and a road; the rider's ground at y 1450-1560"""
    WW = 3600
    r = random.Random(5640)
    s = ("<defs>" + FILTERS + lg("hs", [(0, "#3a4a86", 1), (0.3, "#9a8ab0", 1), (0.48, "#f6b890", 1), (0.56, "#ffe0b0", 1)]) +
         lg("hg", [(0, "#6a9046", 1), (0.5, "#4e7a36", 1), (1, "#365a26", 1)]) + "</defs>")
    s += f'<rect width="{WW}" height="{H}" fill="url(#hs)"/>'
    s += clouds(WW, 5641, [460, 600, 760], col="#f0a0a0", hi="#ffe0c0", op=0.45)
    for cx in (900, 2500):
        s += f'<circle cx="{cx}" cy="1030" r="300" fill="#fff0c8" opacity="0.25" filter="url(#b40)"/>'
    s += f'<path d="{ridge(WW, 1030, 220, 5642, n=70, rough=0.45)}" fill="#6a6a98" opacity="0.7"/>'
    s += f'<path d="{ridge(WW, 1090, 120, 5643, n=60, rough=0.4)}" fill="#5a6a6a" opacity="0.8"/>'
    s += f'<path d="{hill(WW, 1180, 110, 5644, n=24)}" fill="#5e8040"/>'
    s += f'<path d="{hill(WW, 1260, 80, 5645, n=30)}" fill="#4e7036"/>'
    s += f'<rect x="0" y="1250" width="{WW}" height="{H - 1250}" fill="url(#hg)"/>'
    for k in range(26):
        x = r.uniform(0, WW); y = 1240 + r.uniform(0, 30)
        s += poplar(x, y, r.uniform(110, 190), col="#3e6430", dark="#2a4a22")
    s += f'<path d="M 0 1520 C 600 1500, 1200 1540, 1800 1515 C 2400 1495, 3000 1535, 3600 1512 L 3600 1580 C 3000 1600, 2400 1560, 1800 1585 C 1200 1606, 600 1570, 0 1590 Z" fill="#b89a6a" opacity="0.75"/>'
    s += grass_tufts(5646, 1270, 1900, 260, col="#3a6028", hi="#7aa04a", w=WW)
    fl = ["#f05a7a", "#f6d04a", "#ffffff", "#b07ae0"]
    for k in range(260):
        x = r.uniform(0, WW); y = r.uniform(1280, 1900); sc = 0.5 + (y - 1260) / 700
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 * sc:.1f}" fill="{fl[k % 4]}" opacity="0.8"/>'
    s += f'<rect width="{WW}" height="{H}" fill="#ffb080" opacity="0.06"/>'
    return svg_render(s, WW, H)


# ------------------------------------------------------------------ part 3: the spring on the road
SPRING_POOL = (690, 1190)        # spring(): the middle of the pool (x 470-930, y 1150-1235); people at its edge stand at feet y ~1240-1300
SPRING_PATH = [(-40, 720), (120, 760), (260, 830), (330, 930), (300, 1040), (220, 1150), (180, 1300), (240, 1500), (420, 1700), (600, 1920)]   # the road down the left hill
SPRING_EDGE = 1310               # spring_close(): the bank where Shirin kneels (floor y); the water from y 1330 down


def _rock(x, y, w, h, seed, col, dark, lit):
    r = random.Random(seed)
    pts = [(x - w / 2, y), (x - w * 0.45, y - h * 0.6), (x - w * 0.2, y - h), (x + w * 0.15, y - h * 0.92), (x + w * 0.45, y - h * 0.55), (x + w / 2, y)]
    pts = [(px + r.uniform(-w * 0.05, w * 0.05), py + r.uniform(-h * 0.05, h * 0.05)) for px, py in pts]
    d = "M " + " L ".join(f"{px:.0f} {py:.0f}" for px, py in pts) + " Z"
    return (f'<path d="{d}" fill="{col}" stroke="#2a2420" stroke-width="3"/>'
            f'<path d="M {pts[1][0]:.0f} {pts[1][1]:.0f} L {pts[2][0]:.0f} {pts[2][1]:.0f} L {pts[3][0]:.0f} {pts[3][1]:.0f} L {x:.0f} {y - h * 0.5:.0f} Z" fill="{lit}" opacity="0.55"/>'
            f'<path d="M {pts[3][0]:.0f} {pts[3][1]:.0f} L {pts[4][0]:.0f} {pts[4][1]:.0f} L {pts[5][0]:.0f} {pts[5][1]:.0f} L {x + w * 0.1:.0f} {y:.0f} Z" fill="{dark}" opacity="0.5"/>')


def spring(pal="day"):
    """a green valley on the road to Mada'in: hills on both sides, the road coming down the left hill (SPRING_PATH: a rider at its top is
    tiny), a spring falling from mossy rocks at the right into a round pool (SPRING_POOL), willows, a plane tree, flowers. pal day | morning"""
    p = ARM["day" if pal == "day" else "morning"]
    r = random.Random(5700)
    s = "<defs>" + FILTERS + lg("vsky", p["sky"]) + lg("vgr", [(0, "#8cb850", 1), (1, "#4a7a30", 1)])
    s += lg("vwater", [(0, "#8ad0e8", 1), (1, "#4a9ab8", 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#vsky)"/>'
    s += clouds(W, 5701, [420, 560], col="#ffffff", hi="#fffaf0", op=0.45)
    s += f'<path d="{ridge(W, 900, 140, 5702, rough=0.35)}" fill="#8aa2c4" opacity="0.8"/>'
    for k in range(5):
        x = 80 + k * 230 + r.uniform(-40, 40)
        s += f'<path d="M {x - 50:.0f} {760 + r.uniform(-30, 30):.0f} l 50 -60 l 50 60 Z" fill="#ffffff" opacity="0.0"/>'
    # the left hill with the road coming down it, the right hill behind the spring
    s += '<path d="M -40 640 C 200 660, 380 760, 470 900 C 560 1040, 640 1100, 760 1120 L 760 1920 L -40 1920 Z" fill="#76a04a"/>'
    s += '<path d="M 1120 760 C 960 780, 860 860, 820 960 C 790 1040, 760 1100, 700 1130 L 1120 1130 Z" fill="#6a9440"/>'
    s += '<path d="M 1120 860 C 1000 880, 930 960, 900 1040 C 880 1090, 860 1120, 840 1140 L 1120 1140 Z" fill="#5e8838"/>'
    s += f'<path d="M -40 1080 C 300 1100, 700 1110, 1120 1100 L 1120 1920 L -40 1920 Z" fill="url(#vgr)"/>'
    road = "M " + " L ".join(f"{x} {y}" for x, y in SPRING_PATH)
    s += f'<path d="{road}" stroke="#c8a878" stroke-width="34" fill="none" stroke-linejoin="round" opacity="0.85"/>'
    s += f'<path d="{road}" stroke="#a88a5e" stroke-width="6" fill="none" stroke-dasharray="18 22" opacity="0.5"/>'
    for x, h in ((40, 160), (110, 120), (520, 150), (580, 110)):
        s += poplar(x, 720 + (x - 40) * 0.35, h, col="#4e7a36", dark="#3a5e28")
    # the spring: mossy rocks at the right, a thin fall of water into the round pool
    px, py = SPRING_POOL
    s += _rock(960, 1150, 260, 300, 5703, "#8a8478", "#5a544a", "#c8c0ac")
    s += _rock(840, 1170, 200, 170, 5704, "#7a7468", "#4a443a", "#b8b09c")
    s += _rock(1060, 1180, 180, 220, 5705, "#8a8478", "#5a544a", "#c8c0ac")
    s += '<path d="M 905 880 C 900 960, 905 1040, 900 1150 L 930 1150 C 935 1040, 930 960, 935 880 Z" fill="#c8eef8" opacity="0.85"/>'
    s += '<path d="M 912 900 L 914 1140 M 924 890 L 922 1140" stroke="#ffffff" stroke-width="3" opacity="0.7"/>'
    for k in range(10):
        s += f'<ellipse cx="{r.uniform(800, 1100):.0f}" cy="{r.uniform(960, 1140):.0f}" rx="{r.uniform(16, 34):.0f}" ry="{r.uniform(8, 14):.0f}" fill="#5e8a3a" opacity="0.8"/>'
    s += f'<ellipse cx="{px}" cy="{py}" rx="240" ry="52" fill="#3a6a4a"/>'
    s += f'<ellipse cx="{px}" cy="{py + 2}" rx="226" ry="44" fill="url(#vwater)"/>'
    for k in range(5):
        s += f'<ellipse cx="{px + r.uniform(-140, 140):.0f}" cy="{py + r.uniform(-20, 24):.0f}" rx="{r.uniform(30, 70):.0f}" ry="3" fill="#ffffff" opacity="0.5"/>'
    s += f'<ellipse cx="910" cy="{py - 30}" rx="40" ry="10" fill="#ffffff" opacity="0.6" filter="url(#b3)"/>'
    # willows by the pool, a plane tree at the far right, reeds
    for x, y, hh in ((480, 1150, 380), (1010, 1120, 340)):
        s += f'<path d="M {x - 14} {y} C {x - 10} {y - hh * 0.4}, {x - 20} {y - hh * 0.7}, {x} {y - hh} L {x + 16} {y - hh} C {x + 10} {y - hh * 0.6}, {x + 16} {y - hh * 0.3}, {x + 18} {y} Z" fill="#6a5a44" stroke="#2a1a10" stroke-width="3"/>'
        s += f'<ellipse cx="{x}" cy="{y - hh * 0.95:.0f}" rx="{hh * 0.42:.0f}" ry="{hh * 0.26:.0f}" fill="#4e7a36"/>'
        for k in range(26):
            sx_ = x + r.uniform(-hh * 0.42, hh * 0.42)
            L = r.uniform(hh * 0.3, hh * 0.65)
            s += f'<path d="M {sx_:.0f} {y - hh * 0.9:.0f} q {r.uniform(-10, 10):.0f} {L * 0.5:.0f} {r.uniform(-14, 14):.0f} {L:.0f}" stroke="{r.choice(["#5e9a3a", "#4e8a32", "#7ab04a"])}" stroke-width="6" fill="none" stroke-dasharray="12 5" stroke-linecap="round"/>'
    for k in range(18):
        x = r.uniform(460, 940); y = py + r.uniform(30, 60)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-6, 6):.0f} {-r.uniform(30, 60):.0f}" stroke="#5a7a2a" stroke-width="3"/>'
    s += grass_tufts(5706, 1120, H - 20, 110, col="#4a7a30", hi="#8ab04e")
    fl = ["#f05a7a", "#f6d04a", "#ffffff", "#b07ae0"]
    for k in range(140):
        x = r.uniform(0, W); y = r.uniform(1100, H - 20); sc = 0.5 + (y - 1100) / 700
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 * sc:.1f}" fill="{fl[k % 4]}" opacity="0.85"/>'
    return svg_render(s)


def spring_close():
    """close by the pool: the mossy rocks and the little waterfall behind at the right, willow strands, the grassy bank across the frame
    (SPRING_EDGE: a person kneeling or sitting on it at floor y ~1310, scale ~0.6, keeps the face above the subtitles), the clear water below
    with reflections; the far valley soft behind"""
    r = random.Random(5720)
    p = ARM["day"]
    s = "<defs>" + FILTERS + lg("csky", p["sky"]) + lg("cwater", [(0, "#7ac4dc", 1), (1, "#2a7a9a", 1)]) + lg("cbank", [(0, "#7aa846", 1), (1, "#4a7a2e", 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#csky)"/>'
    s += ('<g filter="url(#b6)">'
          f'<path d="{ridge(W, 880, 160, 5721, rough=0.35)}" fill="#8aa2c4"/>'
          '<path d="M -40 760 C 200 780, 420 860, 560 960 C 640 1010, 700 1040, 780 1060 L 780 1400 L -40 1400 Z" fill="#76a04a"/>'
          '<path d="M 1120 800 C 980 820, 880 900, 840 980 L 1120 1000 Z" fill="#6a9440"/>'
          '<rect x="-40" y="1040" width="1200" height="400" fill="#7aa846"/></g>')
    # the rocks and the fall at the right
    s += _rock(900, 1200, 420, 560, 5722, "#8a8478", "#5a544a", "#c8c0ac")
    s += _rock(1080, 1250, 300, 420, 5723, "#7a7468", "#4a443a", "#b8b09c")
    s += '<path d="M 860 640 C 850 800, 860 1000, 850 1330 L 900 1330 C 910 1000, 900 800, 910 640 Z" fill="#c8eef8" opacity="0.88"/>'
    for k in range(6):
        x = 856 + k * 9
        s += f'<path d="M {x} 660 C {x - 4} 900, {x + 4} 1100, {x - 2} 1320" stroke="#ffffff" stroke-width="2.5" fill="none" opacity="0.6"/>'
    for k in range(14):
        s += f'<ellipse cx="{r.uniform(700, 1100):.0f}" cy="{r.uniform(700, 1250):.0f}" rx="{r.uniform(20, 46):.0f}" ry="{r.uniform(10, 18):.0f}" fill="#5e8a3a" opacity="0.85"/>'
    # willow strands hanging from the top left
    for k in range(34):
        x = r.uniform(-40, 640); y0 = r.uniform(-40, 120); L = r.uniform(300, 640)
        s += f'<path d="M {x:.0f} {y0:.0f} q {r.uniform(-20, 20):.0f} {L * 0.5:.0f} {r.uniform(-24, 24):.0f} {L:.0f}" stroke="{r.choice(["#5e9a3a", "#4e8a32", "#7ab04a"])}" stroke-width="9" fill="none" stroke-dasharray="16 6" stroke-linecap="round"/>'
    s += '<path d="M -40 -40 C 200 40, 500 60, 760 -40 Z" fill="#4e7a36"/>'
    # the bank and the water
    s += f'<path d="M -40 {SPRING_EDGE - 30} C 300 {SPRING_EDGE - 50}, 700 {SPRING_EDGE - 30}, 1120 {SPRING_EDGE - 20} L 1120 {SPRING_EDGE + 30} L -40 {SPRING_EDGE + 30} Z" fill="url(#cbank)"/>'
    s += f'<rect x="-40" y="{SPRING_EDGE + 20}" width="1200" height="{H - SPRING_EDGE}" fill="url(#cwater)"/>'
    s += f'<path d="M -40 {SPRING_EDGE + 22} C 300 {SPRING_EDGE + 30}, 700 {SPRING_EDGE + 18}, 1120 {SPRING_EDGE + 26}" stroke="#2a4a2a" stroke-width="6" fill="none" opacity="0.5"/>'
    for k in range(26):
        x = r.uniform(-20, 1100); y = r.uniform(SPRING_EDGE + 60, H - 40)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(40, 120):.0f}" ry="{r.uniform(3, 6):.0f}" fill="#ffffff" opacity="{r.uniform(0.2, 0.45):.2f}"/>'
    s += grass_tufts(5724, SPRING_EDGE - 40, SPRING_EDGE + 10, 40, col="#4a7a30", hi="#8ab04e")
    for k in range(30):
        x = r.uniform(0, W); y = r.uniform(SPRING_EDGE - 40, SPRING_EDGE + 8)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{["#f05a7a", "#f6d04a", "#ffffff", "#b07ae0"][k % 4]}" opacity="0.9"/>'
    return svg_render(s)


# ------------------------------------------------------------------ part 4: the polo field in Armenia
POLO_W, POLO_H = 3600, 2400     # polo(): a wide strip; crop a W x H window (x offset, top POLO_TOP) and move it for tracking shots
POLO_TOP = 400                   # the usual crop top: the field's far edge (bg y 1180) lands at screen y ~780, riders at bg y 1450-1560
POLO_SIDE = 1180                 # the far side line of the field (spectators stand behind it, at bg feet y ~1170)
POLO_GOAL = ((2990, 1300, 210), (2950, 1420, 280))   # the goal's far and near posts: (x, foot y, height); the ball scores between them
POLO_CANOPY = (1060, 1176)       # Mahin Banu's open canopy on the far side (centre x, floor y)


def polo(pal="day"):
    """the polo field below Ararat (POLO_W x POLO_H): the sky, far ranges and Ararat's two cones, green hills and poplars; on the far side
    of the field Mahin Banu's open canopy (POLO_CANOPY), round pavilions and tall poles with sky-blue (Shirin's side) and crimson (Khosrow's
    side) pennants; the mown field with stripes from POLO_SIDE down; two striped goal posts at the right (POLO_GOAL). Riders gallop at bg
    y 1450-1600 (crop with top POLO_TOP so that they stay above the subtitles)."""
    p = ARM[pal]
    WW, HH = POLO_W, POLO_H
    r = random.Random(5700)
    s = "<defs>" + FILTERS + lg("psky", p["sky"]) + lg("pgr", [(0, "#94c25a", 1), (0.4, "#7cb24a", 1), (1, "#5a9238", 1)]) + "</defs>"
    s += f'<rect width="{WW}" height="{HH}" fill="url(#psky)"/>'
    s += clouds(WW, 5701, [420, 560, 700], col="#ffffff", hi="#fffaf0", op=0.45)
    s += f'<path d="{ridge(WW, 1010, 170, 5702, n=90, rough=0.4)}" fill="{p["mts"][2]}" opacity="0.6"/>'
    s += _ararat(p, 1250)
    s += f'<rect x="0" y="960" width="{WW}" height="80" fill="#ffffff" opacity="0.18" filter="url(#b20)"/>'
    s += f'<path d="{hill(WW, 1070, 80, 5703, n=34)}" fill="{p["hills"][0]}"/>'
    for k in range(30):
        x = r.uniform(0, WW)
        s += poplar(x, 1100 + r.uniform(-8, 8), r.uniform(110, 170), col=p["hills"][1], dark=p["grass"][1])
    s += f'<path d="{hill(WW, 1130, 46, 5704, n=40)}" fill="{p["hills"][1]}"/>'
    # the field: mown stripes parallel to the side line, wider towards us
    s += f'<rect x="0" y="{POLO_SIDE - 30}" width="{WW}" height="{HH - POLO_SIDE + 30}" fill="url(#pgr)"/>'
    y, k = POLO_SIDE + 6, 0
    while y < HH:
        h = 18 + (y - POLO_SIDE) * 0.16
        if k % 2:
            s += f'<rect x="0" y="{y:.0f}" width="{WW}" height="{h:.0f}" fill="#ffffff" opacity="0.07"/>'
        y += h; k += 1
    # the far side: a low rail, pavilions, pennant poles, Mahin Banu's canopy
    cloth, shade = "#f4efe2", "#c8c0ae"
    for x, w, h, trim in ((300, 170, 190, "#3a7ac0"), (1680, 200, 220, "#c8402a"), (2330, 170, 190, "#3a7ac0"), (3380, 190, 210, "#c8402a")):
        s += f'<ellipse cx="{x}" cy="{POLO_SIDE - 8}" rx="{w * 0.6:.0f}" ry="9" fill="#000" opacity="0.15"/>'
        s += zbg._tent(x, POLO_SIDE - 12, w, h, cloth, shade, trim, door=True, pennant="#e0b040", sc=w / 220)
    cx, fy = POLO_CANOPY
    cw, ch = 360, 230
    s += f'<rect x="{cx - cw / 2 - 20:.0f}" y="{fy - 14}" width="{cw + 40}" height="26" fill="#8a2a24" stroke="#4a1a14" stroke-width="2"/>'
    s += f'<rect x="{cx - cw / 2 - 20:.0f}" y="{fy - 14}" width="{cw + 40}" height="6" fill="#e0b040" opacity="0.9"/>'
    for px in (cx - cw / 2, cx - cw / 6, cx + cw / 6, cx + cw / 2):
        s += f'<path d="M {px:.0f} {fy} L {px:.0f} {fy - ch}" stroke="#5a3a1c" stroke-width="7"/>'
    s += (f'<path d="M {cx - cw / 2 - 30:.0f} {fy - ch + 6} L {cx:.0f} {fy - ch - 70} L {cx + cw / 2 + 30:.0f} {fy - ch + 6} Z" fill="#c8402a" stroke="#4a1a14" stroke-width="3"/>'
          f'<path d="M {cx - cw / 2 - 30:.0f} {fy - ch + 6} L {cx:.0f} {fy - ch - 70} L {cx - cw / 6:.0f} {fy - ch + 6} Z" fill="#a83020" opacity="0.6"/>')
    for k in range(10):
        xa = cx - cw / 2 - 30 + k * (cw + 60) / 10; xb = xa + (cw + 60) / 10
        s += f'<path d="M {xa:.0f} {fy - ch + 6} L {xb:.0f} {fy - ch + 6} Q {(xa + xb) / 2:.0f} {fy - ch + 34} {xa:.0f} {fy - ch + 6} Z" fill="#e0b040" stroke="#4a1a14" stroke-width="1.5"/>'
    s += f'<path d="M {cx:.0f} {fy - ch - 70} L {cx:.0f} {fy - ch - 110}" stroke="#5a3a1c" stroke-width="5"/><circle cx="{cx}" cy="{fy - ch - 112}" r="7" fill="#e0b040"/>'
    for k, x in enumerate(range(120, WW, 330)):
        if abs(x - cx) < 260:
            continue
        col = "#6ea8de" if k % 2 == 0 else "#b0242e"
        h = 260
        s += f'<path d="M {x} {POLO_SIDE - 6} L {x} {POLO_SIDE - h}" stroke="#5a3a1c" stroke-width="6"/><circle cx="{x}" cy="{POLO_SIDE - h - 4}" r="6" fill="#e0b040"/>'
        s += (f'<path d="M {x + 2} {POLO_SIDE - h + 4} C {x + 40} {POLO_SIDE - h - 4}, {x + 70} {POLO_SIDE - h + 16}, {x + 110} {POLO_SIDE - h + 10} '
              f'L {x + 80} {POLO_SIDE - h + 30} L {x + 110} {POLO_SIDE - h + 52} C {x + 70} {POLO_SIDE - h + 56}, {x + 40} {POLO_SIDE - h + 44}, {x + 2} {POLO_SIDE - h + 50} Z" '
              f'fill="{col}" stroke="#2a1a10" stroke-width="2"/>')
    s += f'<path d="M 0 {POLO_SIDE + 2} L {WW} {POLO_SIDE + 2}" stroke="#f4efe2" stroke-width="4" opacity="0.7"/>'
    # scuffs of hooves and tufts, a few flowers at the edges
    for k in range(160):
        x = r.uniform(0, WW); yy = r.uniform(POLO_SIDE + 40, HH - 20); sc = 0.4 + (yy - POLO_SIDE) / 900
        s += f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="{12 * sc:.1f}" ry="{4 * sc:.1f}" fill="#6a5a34" opacity="0.28"/>'
    s += grass_tufts(5705, POLO_SIDE + 30, HH - 20, 260, col="#4a7a30", hi="#9ac85a", w=WW)
    # the goal posts: white with crimson bands, a gold knob
    for x, fy2, h in POLO_GOAL:
        w2 = h * 0.1
        s += f'<ellipse cx="{x}" cy="{fy2 + 3}" rx="{w2 * 1.6:.0f}" ry="{w2 * 0.35:.0f}" fill="#000" opacity="0.2"/>'
        s += f'<rect x="{x - w2 / 2:.1f}" y="{fy2 - h}" width="{w2:.1f}" height="{h}" rx="{w2 / 3:.1f}" fill="#f4efe2" stroke="#2a1a10" stroke-width="2.5"/>'
        for j in range(4):
            s += f'<rect x="{x - w2 / 2:.1f}" y="{fy2 - h + h * (0.12 + 0.22 * j):.1f}" width="{w2:.1f}" height="{h * 0.09:.1f}" fill="#b0242e"/>'
        s += f'<circle cx="{x}" cy="{fy2 - h - w2 * 0.4:.1f}" r="{w2 * 0.6:.1f}" fill="#e0b040" stroke="#2a1a10" stroke-width="2"/>'
    return svg_render(s, WW, HH)
