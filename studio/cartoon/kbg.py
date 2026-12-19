"""Painted backgrounds of Khosrow & Shirin (SVG -> PNG; cache them with bgs.cached("kh_<name>", kbg.<name>)).
Part 1: the palace of Mada'in with its great arch (madain), and Mount Bisotun's rock face at night, where Farhad cuts the stone (bisotun)."""
import math, random
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, clouds, stars
from zbg import palm
import zbg
from bgs import hill, poplar, grass_tufts, boulder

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


def madain(pal="dawn", lamp=True):
    """the palace of Mada'in (Ctesiphon) from its forecourt: the great arch (Taq Kasra) in the middle of a brick facade with tiers of blind
    arcades, a dark iwan inside with a lamp (lamp=False: it has gone out), palms at the sides, a paved way to the arch; pal dawn (the sun rising at the right), day, dusk"""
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
          + (f'<circle cx="{cx}" cy="836" r="16" fill="#ffc870"/><circle cx="{cx}" cy="836" r="40" fill="#ffc870" opacity="0.3" filter="url(#b12)"/>' if lamp else
             f'<circle cx="{cx}" cy="836" r="14" fill="#3a2a26" stroke="#1c1216" stroke-width="2"/>'))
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


# ------------------------------------------------------------------ part 6: Shirin's curtained hall; the hills of the milk channel
CURTAIN = (250, 700, 830, 1300)    # curtain_hall(): the silk curtain (x0, top y (the gold rod), x1, bottom y) inside the tiled arch
CURTAIN_LAMP = (600, 880)          # curtain_hall(): the lamp behind the curtain (its glow on the silk); Shirin's shadow falls on the silk
HALL_FLOOR = 1300                  # curtain_hall(): the carpet from here; people stand at feet y 1450-1760 in front of the curtain


def curtain_hall():
    """Shirin's hall in her small palace on the plain, by day: cream plaster walls with a tiled dado, a tall arch tiled in teal like the
    palace gate, a carved wooden lattice in its top lit from behind, and a silk curtain (CURTAIN) of apricot silk with small gold flowers
    hanging from a gold rod; a lamp behind it (CURTAIN_LAMP) makes the silk glow; brass lamp stands at the sides; a red carpet"""
    r = random.Random(6100)
    x0, top, x1, fl = CURTAIN
    lx, ly = CURTAIN_LAMP
    arch = f"M {x0} {fl} L {x0} {top} Q 540 140, {x1} {top} L {x1} {fl} Z"
    s = ("<defs>" + FILTERS + lg("chw", [(0, "#f2e8d0", 1), (1, "#d8c6a0", 1)])
         + lg("chc", [(0, "#f2cc96", 1), (0.6, "#eab47e", 1), (1, "#d0905e", 1)])
         + rg("chg", lx, ly, 470, [(0, "#fff6dc", 0.95), (0.3, "#ffe2a8", 0.6), (1, "#f4b878", 0)])
         + rg("chl", 540, 560, 260, [(0, "#fff4d0", 1), (1, "#f0b870", 1)])
         + lg("chcarp", [(0, "#8a1e22", 1), (1, "#5a1016", 1)]) + lg("chfloor", [(0, "#d8c4a0", 1), (1, "#a88c64", 1)])
         + f'<clipPath id="chtym"><path d="M {x0} {top} Q 540 140, {x1} {top} Z"/></clipPath>'
         + f'<clipPath id="chcur"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{fl - top}"/></clipPath>' + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#chw)"/>'
    for k in range(14):                                                           # plaster courses
        y = 300 + k * 92
        s += f'<path d="M 0 {y} L 170 {y} M 910 {y} L {W} {y}" stroke="#c8b48c" stroke-width="2" opacity="0.5"/>'
    # side niches with vases, high little windows
    for nx in (90, 990):
        s += (f'<path d="M {nx - 62} 1000 L {nx - 62} 760 Q {nx} 650, {nx + 62} 760 L {nx + 62} 1000 Z" fill="#c8b088" stroke="#8a7450" stroke-width="3"/>'
              f'<path d="M {nx - 50} 1000 L {nx - 50} 770 Q {nx} 676, {nx + 50} 770 L {nx + 50} 1000 Z" fill="#a8916c"/>'
              f'<path d="M {nx - 30} 996 C {nx - 50} 940, {nx - 40} 890, {nx - 14} 870 L {nx - 14} 850 L {nx + 14} 850 L {nx + 14} 870 '
              f'C {nx + 40} 890, {nx + 50} 940, {nx + 30} 996 Z" fill="#2f8a96" stroke="#1e5a62" stroke-width="3"/>'
              f'<path d="M {nx - 34} 930 C {nx - 10} 924, {nx + 10} 924, {nx + 34} 930" stroke="#e8b84e" stroke-width="4" fill="none"/>')
        s += (f'<path d="M {nx - 34} 520 L {nx - 34} 420 Q {nx} 360, {nx + 34} 420 L {nx + 34} 520 Z" fill="#fff6dc" stroke="#8a7450" stroke-width="3"/>'
              f'<path d="M {nx} 380 L {nx} 520 M {nx - 34} 460 L {nx + 34} 460" stroke="#8a7450" stroke-width="3"/>')
    s += '<path d="M 70 380 L 330 1300 L 180 1300 L -60 380 Z" fill="#fff8e4" opacity="0.08"/>'
    # the lattice in the top of the arch, glowing from the lit room behind
    s += f'<path d="M {x0} {top} Q 540 140, {x1} {top} Z" fill="url(#chl)"/>'
    lat = ""
    for k in range(-14, 16):
        xa = 540 + k * 46
        lat += f'<path d="M {xa} 300 L {xa + 420} {top + 20} M {xa} 300 L {xa - 420} {top + 20}" stroke="#5a3a22" stroke-width="9"/>'
    for k in range(-14, 16):
        for j in range(8):
            cx, cy = 540 + k * 46, 330 + j * 46
            lat += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#e8b84e" stroke="#5a3a22" stroke-width="3"/>'
    s += f'<g clip-path="url(#chtym)">{lat}</g>'
    # the curtain: apricot silk, folds, gold flowers, an embroidered hem; the lamp's glow behind it
    s += f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{fl - top}" fill="url(#chc)"/>'
    s += f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{fl - top}" fill="url(#chg)"/>'
    cur = ""
    nf = 13
    for k in range(nf):
        xa = x0 + (x1 - x0) * k / nf
        w_ = (x1 - x0) / nf
        cur += (f'<path d="M {xa + w_ * 0.15:.0f} {top} C {xa + w_ * 0.05:.0f} {top + 200}, {xa + w_ * 0.3:.0f} {fl - 200}, {xa + w_ * 0.2:.0f} {fl} '
                f'L {xa + w_ * 0.55:.0f} {fl} C {xa + w_ * 0.62:.0f} {fl - 200}, {xa + w_ * 0.4:.0f} {top + 200}, {xa + w_ * 0.5:.0f} {top} Z" fill="#a8582e" opacity="0.16"/>'
                f'<path d="M {xa + w_ * 0.7:.0f} {top} C {xa + w_ * 0.78:.0f} {top + 260}, {xa + w_ * 0.66:.0f} {fl - 260}, {xa + w_ * 0.74:.0f} {fl}" '
                f'stroke="#fff4d8" stroke-width="7" fill="none" opacity="0.22"/>')
    for j in range(9):
        for k in range(8):
            fx_ = x0 + 40 + k * 72 + (36 if j % 2 else 0); fy_ = top + 60 + j * 62
            if fx_ > x1 - 20:
                continue
            cur += (f'<g transform="translate({fx_},{fy_})" opacity="0.55"><path d="M 0 -10 Q 4 -4 10 0 Q 4 4 0 10 Q -4 4 -10 0 Q -4 -4 0 -10 Z" fill="#c98a2a"/>'
                    f'<circle r="2.6" fill="#fff0c0"/></g>')
    cur += (f'<rect x="{x0}" y="{fl - 92}" width="{x1 - x0}" height="62" fill="#8a1e2a" opacity="0.85"/>'
            f'<path d="M {x0} {fl - 86} L {x1} {fl - 86} M {x0} {fl - 36} L {x1} {fl - 36}" stroke="#e8b84e" stroke-width="5"/>'
            + "".join(f'<path d="M {x0 + 10 + 30 * i} {fl - 46} L {x0 + 25 + 30 * i} {fl - 76} L {x0 + 40 + 30 * i} {fl - 46}" stroke="#e8b84e" stroke-width="3" fill="none"/>'
                      for i in range(19))
            + f'<rect x="{x0}" y="{top}" width="22" height="{fl - top}" fill="#8a1e2a" opacity="0.7"/><rect x="{x1 - 22}" y="{top}" width="22" height="{fl - top}" fill="#8a1e2a" opacity="0.7"/>')
    for k in range(int((x1 - x0) / 22)):                                         # gathered at the rod
        xa = x0 + 11 + k * 22
        cur += f'<path d="M {xa - 11} {top + 4} Q {xa} {top + 30}, {xa + 11} {top + 4}" stroke="#b06a3a" stroke-width="3" fill="none" opacity="0.5"/>'
    s += f'<g clip-path="url(#chcur)">{cur}</g>'
    s += (f'<rect x="{x0 - 50}" y="{top - 14}" width="{x1 - x0 + 100}" height="20" rx="10" fill="#d8a838" stroke="#6a4a1a" stroke-width="3"/>'
          f'<circle cx="{x0 - 56}" cy="{top - 4}" r="18" fill="#e8b84e" stroke="#6a4a1a" stroke-width="3"/>'
          f'<circle cx="{x1 + 56}" cy="{top - 4}" r="18" fill="#e8b84e" stroke="#6a4a1a" stroke-width="3"/>'
          + "".join(f'<circle cx="{x0 + 14 + k * 40}" cy="{top + 4}" r="9" fill="none" stroke="#b8902e" stroke-width="4"/>' for k in range(15)))
    # the tiled arch round the opening (as the palace gate)
    s += (f'<path d="M {x0 - 40} {fl} L {x0 - 40} {top} Q 540 70, {x1 + 40} {top} L {x1 + 40} {fl} L {x1} {fl} L {x1} {top} Q 540 140, {x0} {top} L {x0} {fl} Z" '
          f'fill="#2f8a96" stroke="#1e5a62" stroke-width="4"/>'
          f'<path d="M {x0 - 20} {fl} L {x0 - 20} {top} Q 540 104, {x1 + 20} {top} L {x1 + 20} {fl}" fill="none" stroke="#f0e6cc" stroke-width="5" stroke-dasharray="14 10"/>'
          f'<path d="M {x0 - 80} {fl} L {x0 - 80} {top} Q 540 0, {x1 + 80} {top} L {x1 + 80} {fl}" fill="none" stroke="#b8a478" stroke-width="6"/>')
    s += "".join(f'<circle cx="{540 + 330 * math.cos(math.radians(a)):.0f}" cy="{top - 560 * math.sin(math.radians(a)):.0f}" r="9" fill="#e8b84e" stroke="#7a5a22" stroke-width="2"/>'
                 for a in range(15, 170, 15))
    # the tiled dado
    for xa, xb in ((0, x0 - 80), (x1 + 80, W)):
        s += f'<rect x="{xa}" y="1080" width="{xb - xa}" height="{fl - 1080}" fill="#e6dcc2" stroke="#8a7450" stroke-width="3"/>'
        for i in range(int((xb - xa) / 60) + 1):
            for j in range(4):
                cx, cy = xa + 30 + i * 60, 1110 + j * 55
                if cx < xb - 10:
                    s += (f'<path d="M {cx} {cy - 22} L {cx + 22} {cy} L {cx} {cy + 22} L {cx - 22} {cy} Z" fill="#2f8a96" opacity="0.8"/>'
                          f'<circle cx="{cx}" cy="{cy}" r="6" fill="#e8b84e"/>')
        s += f'<rect x="{xa}" y="1066" width="{xb - xa}" height="16" fill="#c9a24a" stroke="#7a5a22" stroke-width="2"/>'
    # the floor: tiles, a red carpet in perspective with a gold and blue border
    s += f'<rect x="0" y="{fl}" width="{W}" height="{H - fl}" fill="url(#chfloor)"/>'
    for k in range(9):
        y = fl + k * k * 9 + k * 14
        s += f'<path d="M 0 {y} L {W} {y}" stroke="#8a7050" stroke-width="2" opacity="0.4"/>'
    for k in range(-6, 7):
        s += f'<path d="M {540 + k * 60} {fl} L {540 + k * 260} {H}" stroke="#8a7050" stroke-width="2" opacity="0.3"/>'
    s += (f'<path d="M 300 {fl + 20} L 780 {fl + 20} L 1000 {H} L 80 {H} Z" fill="url(#chcarp)" stroke="#3a0a0e" stroke-width="4"/>'
          f'<path d="M 322 {fl + 44} L 758 {fl + 44} L 950 {H} L 130 {H} Z" fill="none" stroke="#e0b040" stroke-width="10"/>'
          f'<path d="M 350 {fl + 76} L 730 {fl + 76} L 896 {H} L 184 {H} Z" fill="none" stroke="#1e3a6a" stroke-width="16"/>'
          f'<path d="M 540 {fl + 160} L 640 {fl + 330} L 540 {fl + 500} L 440 {fl + 330} Z" fill="#1e3a6a" stroke="#e0b040" stroke-width="5"/>'
          f'<path d="M 540 {fl + 230} L 594 {fl + 330} L 540 {fl + 430} L 486 {fl + 330} Z" fill="#c84a3a"/>')
    s += f'<rect x="0" y="{fl - 6}" width="{W}" height="30" fill="#000" opacity="0.14" filter="url(#b12)"/>'
    # brass lamp stands at the sides, small flames
    for sx, base in ((120, 1420), (960, 1420)):
        s += (f'<ellipse cx="{sx}" cy="{base + 6}" rx="60" ry="12" fill="#000" opacity="0.2"/>'
              f'<path d="M {sx - 50} {base} L {sx + 50} {base} L {sx + 20} {base - 40} L {sx - 20} {base - 40} Z" fill="#b8862e" stroke="#4a3010" stroke-width="3"/>'
              f'<rect x="{sx - 8}" y="{base - 640}" width="16" height="600" fill="#c9962e" stroke="#4a3010" stroke-width="3"/>'
              + "".join(f'<ellipse cx="{sx}" cy="{base - 640 + j * 150}" rx="16" ry="8" fill="#e0b040" stroke="#4a3010" stroke-width="2"/>' for j in range(1, 4))
              + f'<path d="M {sx - 56} {base - 650} C {sx - 50} {base - 610}, {sx + 50} {base - 610}, {sx + 56} {base - 650} Z" fill="#c9962e" stroke="#4a3010" stroke-width="3"/>'
              f'<path d="M {sx} {base - 652} C {sx - 12} {base - 676}, {sx - 4} {base - 700}, {sx} {base - 716} C {sx + 6} {base - 698}, {sx + 12} {base - 676}, {sx} {base - 652} Z" fill="#ffb040"/>'
              f'<circle cx="{sx}" cy="{base - 680}" r="40" fill="#ffd890" opacity="0.25" filter="url(#b12)"/>')
    return svg_render(s)


HILLS_H = 2700              # channel_hills(): height of the picture (lift the view with py up to -780 and bg_par 1.0 to see the pool)
CHANNEL = [(170, 640), (250, 690), (330, 760), (360, 850), (330, 950), (380, 1050), (470, 1130), (500, 1230), (470, 1330),
           (500, 1420), (540, 1500), (560, 1548)]     # the channel from its head basin on the plateau down to the pool (bg coords)
POOL = (560, 1590, 230, 56)  # the stone pool at the foot of the hill: centre x, y, half width, half height; people beside it at feet y 1560-1720
HEAD_BASIN = (150, 636)      # the stone basin at the channel's head, where the shepherds pour the milk (plateau top ~y 600-640)
PLATEAU = 640               # people on the plateau stand at feet y ~600-660
HILL_EDGE = [(-20, 600), (60, 588), (200, 598), (330, 612), (440, 676), (540, 776), (630, 896), (720, 1026), (800, 1146), (860, 1256),
             (900, 1330), (960, 1400)]                # the hill's skyline from the plateau down to the plain at the right
PALACE_FAR = (950, 1130)     # Shirin's small palace far away on the plain

HILLPAL = {
    "day": dict(sky=[(0, "#3c78c0", 1), (0.22, "#8cbce0", 1), (0.42, "#eee6cc", 1)], sun=(880, 330, "#fffbe8"), far=("#9aa8c4", "#7a88a8"),
                rock=("#d4a874", "#b0824e", "#7e5634"), plain=("#e2c690", "#b89462"), grass="#9ab052", haze="#f6ecd4", palace=("#efe2c2", "#c8b08a")),
    "dawn": dict(sky=[(0, "#2e3a72", 1), (0.2, "#8a6a98", 1), (0.36, "#f2a482", 1), (0.46, "#ffd8a6", 1)], sun=(900, 1120, "#fff0c8"),
                 far=("#8a7a9c", "#6a5e82"), rock=("#d89a78", "#a8705a", "#6e4a46"), plain=("#d8a880", "#9a7458"), grass="#8a9a5a",
                 haze="#f8d4b4", palace=("#f0d0b4", "#b08a78")),
    "dusk": dict(sky=[(0, "#22285a", 1), (0.22, "#6a4a7a", 1), (0.38, "#e27e66", 1), (0.47, "#ffc488", 1)], sun=(160, 1100, "#ffe0a0"),
                 far=("#6e5a7e", "#4e4062"), rock=("#b0705a", "#8a5048", "#5a343a"), plain=("#c08a6a", "#7a5448"), grass="#6a6a48",
                 haze="#f0b88c", palace=("#e6b896", "#9a7068")),
    "night": dict(sky=[(0, "#04060f", 1), (0.24, "#0e1636", 1), (0.46, "#26365e", 1)], sun=(240, 420, "#f4f2e6"), far=("#2a3456", "#1e2644"),
                  rock=("#5a6080", "#40465e", "#262a40"), plain=("#3a4262", "#20263c"), grass="#3a4a4e", haze="#4a5a86", palace=("#6a7290", "#3a4260")),
}


def _interp(pts, x):
    """y of the polyline pts (x increasing) at x"""
    if x <= pts[0][0]:
        return pts[0][1]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if xa <= x <= xb:
            return ya + (yb - ya) * (x - xa) / max(1e-6, xb - xa)
    return pts[-1][1]


HILL_BASE = [(-20, 1462), (240, 1470), (480, 1478), (700, 1470), (900, 1452), (960, 1400)]


def channel_hills(pal="day"):
    """the rocky hill above Shirin's plain where Farhad cuts the milk channel (1080 x HILLS_H): a pasture on its flat top at the left
    (sheep, PLATEAU), its rocky face of ribs and crags falling to the plain at the right (HILL_EDGE), a darker ridge behind, far mountains,
    Shirin's small palace far away on the plain (PALACE_FAR). The channel (CHANNEL), its head basin and the pool (POOL) are drawn by the
    scenes (khosrow/p06_scenes.py), so that they can be cut and filled. pal day / dawn / dusk / night"""
    p = HILLPAL[pal]
    r = random.Random(6200)
    HH = HILLS_H
    s = ("<defs>" + FILTERS + lg("hsky", p["sky"]) + lg("hpl", [(0, p["plain"][0], 1), (1, p["plain"][1], 1)])
         + lg("hrock", [(0, p["rock"][0], 1), (0.55, p["rock"][1], 1), (1, p["rock"][2], 1)], vertical=False)
         + lg("hback", [(0, p["rock"][2], 1), (1, p["rock"][1], 1)])
         + rg("hsun", p["sun"][0], p["sun"][1], 520, [(0, p["sun"][2], 0.85), (0.25, p["sun"][2], 0.3), (1, p["sun"][2], 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{HH}" fill="url(#hsky)"/>'
    if pal == "night":
        s += stars(6201, 220, 1100)
    s += f'<rect width="{W}" height="{HH}" fill="url(#hsun)"/>'
    sx, sy, sc = p["sun"]
    s += f'<circle cx="{sx}" cy="{sy}" r="{50 if pal == "night" else 62}" fill="{sc}"/>'
    if pal != "night":
        s += clouds(W, 6202, [420, 560, 760], p["haze"], "#ffffff", op=0.5)
    s += f'<path d="{ridge(W, 1080, 150, 6203, rough=0.5)}" fill="{p["far"][0]}"/>'
    s += f'<path d="{ridge(W, 1130, 70, 6204, rough=0.4)}" fill="{p["far"][1]}"/>'
    s += f'<rect x="0" y="1060" width="{W}" height="90" fill="{p["haze"]}" opacity="0.35" filter="url(#b20)"/>'
    # the plain to the horizon, Shirin's palace far away with a few palms
    s += f'<rect x="0" y="1140" width="{W}" height="{HH - 1140}" fill="url(#hpl)"/>'
    px, py = PALACE_FAR
    s += (f'<rect x="{px - 70}" y="{py - 40}" width="140" height="40" fill="{p["palace"][0]}" stroke="{p["palace"][1]}" stroke-width="2"/>'
          f'<rect x="{px - 70}" y="{py - 52}" width="22" height="52" fill="{p["palace"][0]}" stroke="{p["palace"][1]}" stroke-width="2"/>'
          f'<path d="M {px + 10} {py - 40} Q {px + 30} {py - 76}, {px + 50} {py - 40} Z" fill="#2f8a96"/>'
          + "".join(f'<rect x="{px - 64 + 12 * k}" y="{py - 46}" width="7" height="7" fill="{p["palace"][0]}" stroke="{p["palace"][1]}" stroke-width="1"/>' for k in range(11))
          + f'<path d="M {px - 8} {py} L {px - 8} {py - 22} Q {px} {py - 32}, {px + 8} {py - 22} L {px + 8} {py} Z" fill="#5a3a22"/>')
    for k, (qx, qh) in enumerate(((px - 110, 90), (px + 96, 80), (px + 130, 64))):
        s += f'<g opacity="0.8">{palm(qx, py + 4, qh, col="#5a6a3a" if pal != "night" else "#1e2a34", lean=0.04 * (k - 1))}</g>'
    # a dusty track from the foot of the hill towards the palace; stones and a few low tufts on the plain
    s += (f'<path d="M 760 1620 C 820 1440, 900 1300, {px - 6} {py + 4} L {px + 4} {py + 4} C 940 1300, 900 1450, 880 1620 Z" fill="{p["haze"]}" opacity="0.2"/>')
    for k in range(46):
        x = r.uniform(0, W); y = r.uniform(1160, HH - 40); k2 = 0.3 + (y - 1140) / 900
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{10 * k2:.1f}" ry="{3 * k2:.1f}" fill="{p["plain"][1]}" opacity="0.45"/>'
    for k in range(16):
        x = r.uniform(0, W); y = r.uniform(1500, HH - 80)
        if abs(x - POOL[0]) < POOL[2] + 60 and abs(y - POOL[1]) < 140:
            continue
        s += boulder(x, y, r.uniform(8, 18) * (0.6 + (y - 1400) / 1400), seed=6280 + k, col=p["rock"][1], dark=p["rock"][2], lit=p["rock"][0])
    s += grass_tufts(6205, 1200, HH - 60, 40, col=p["grass"], hi=p["rock"][0])
    # a darker ridge behind the hill at the left
    s += (f'<path d="M -20 560 L 40 520 L 90 540 L 150 500 L 230 530 L 300 560 L 380 600 L 470 680 L 540 760 L 560 900 L -20 900 Z" '
          f'fill="url(#hback)" stroke="#2a1a12" stroke-width="3" opacity="0.95"/>')
    # the hill: a face of ribs and crags lit from the right, strata, boulders and dry bushes; the pasture on its flat top
    edge, base = HILL_EDGE, HILL_BASE
    d = "M " + " L ".join(f"{x} {y}" for x, y in edge) + " " + " ".join(f"L {x} {y}" for x, y in base[::-1]) + " Z"
    s += f'<path d="{d}" fill="url(#hrock)" stroke="#2a1a12" stroke-width="4"/>'
    s += f'<clipPath id="hclip"><path d="{d}"/></clipPath>'
    ribs = ""
    x = -40
    while x < 960:
        w_ = r.uniform(46, 90)
        ty = _interp(edge, x + w_ * 0.5) - 10
        by = _interp(base, x + w_ * 0.5) + 10
        lean = r.uniform(-14, 14)
        ribs += (f'<path d="M {x:.0f} {by:.0f} L {x + lean:.0f} {ty + 30:.0f} L {x + w_ * 0.5 + lean:.0f} {ty:.0f} L {x + w_ * 0.5:.0f} {by:.0f} Z" '
                 f'fill="{p["rock"][2]}" opacity="{r.uniform(0.18, 0.32):.2f}"/>'
                 f'<path d="M {x + w_ * 0.5:.0f} {by:.0f} L {x + w_ * 0.5 + lean:.0f} {ty:.0f} L {x + w_ + lean:.0f} {ty + 26:.0f} L {x + w_:.0f} {by:.0f} Z" '
                 f'fill="{p["rock"][0]}" opacity="{r.uniform(0.14, 0.28):.2f}"/>'
                 f'<path d="M {x + w_ * 0.5:.0f} {by:.0f} L {x + w_ * 0.5 + lean:.0f} {ty:.0f}" stroke="#3a2418" stroke-width="2" opacity="0.35"/>')
        x += w_
    for k in range(13):                                                           # strata
        y0 = 680 + k * 60 + r.uniform(-10, 10)
        pts = []
        xx = -20
        while xx < 980:
            pts.append((xx, y0 + 0.05 * xx + r.uniform(-6, 6)))
            xx += r.uniform(60, 120)
        ribs += '<path d="M ' + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts) + f'" stroke="{p["rock"][2]}" stroke-width="{r.uniform(2.5, 4.5):.1f}" fill="none" opacity="0.4"/>'
    for k in range(9):                                                            # crags with a lit top
        cx = r.uniform(40, 820); cy = r.uniform(720, 1380)
        if cx > _interp(edge, cx) * 0 + max(xx for xx, yy in edge if yy <= cy) - 70 if any(yy <= cy for xx, yy in edge) else True:
            continue
        w_, h_ = r.uniform(60, 120), r.uniform(40, 80)
        ribs += (f'<path d="M {cx - w_ / 2:.0f} {cy:.0f} L {cx - w_ * 0.3:.0f} {cy - h_:.0f} L {cx + w_ * 0.2:.0f} {cy - h_ * 1.1:.0f} L {cx + w_ / 2:.0f} {cy - h_ * 0.4:.0f} '
                 f'L {cx + w_ / 2:.0f} {cy:.0f} Z" fill="{p["rock"][1]}" stroke="#2a1a12" stroke-width="3"/>'
                 f'<path d="M {cx - w_ * 0.3:.0f} {cy - h_:.0f} L {cx + w_ * 0.2:.0f} {cy - h_ * 1.1:.0f} L {cx + w_ / 2:.0f} {cy - h_ * 0.4:.0f} L {cx + w_ * 0.1:.0f} {cy - h_ * 0.5:.0f} Z" '
                 f'fill="{p["rock"][0]}" opacity="0.8"/>')
    s += f'<g clip-path="url(#hclip)">{ribs}</g>'
    s += '<path d="M ' + " L ".join(f"{x + 5} {y + 3}" for x, y in edge[2:]) + f'" stroke="{p["rock"][0]}" stroke-width="10" fill="none" opacity="0.7"/>'
    for k in range(22):
        x = r.uniform(20, 820); y = r.uniform(700, 1440)
        if any(abs(x - cx) < 70 and abs(y - cy) < 70 for cx, cy in CHANNEL):
            continue
        xe = max(xx for xx, yy in edge if yy <= y) if any(yy <= y for xx, yy in edge) else 0
        if x < xe - 50:
            s += boulder(x, y, r.uniform(14, 34), seed=6210 + k, col=p["rock"][1], dark=p["rock"][2], lit=p["rock"][0])
    for k in range(12):
        x = r.uniform(30, 700); y = r.uniform(720, 1420)
        if any(abs(x - cx) < 60 and abs(y - cy) < 60 for cx, cy in CHANNEL):
            continue
        xe = max(xx for xx, yy in edge if yy <= y) if any(yy <= y for xx, yy in edge) else 0
        if x < xe - 40:
            s += "".join(f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-22, 22):.0f} {r.uniform(-26, -12):.0f}" stroke="#5a4a2a" stroke-width="2.5"/>' for _ in range(6))
            s += f'<ellipse cx="{x:.0f}" cy="{y - 10:.0f}" rx="22" ry="12" fill="{p["grass"]}" opacity="0.8"/>'
    s += (f'<path d="M -20 600 L 60 588 L 200 598 L 330 612 L 360 632 C 260 650, 120 648, -20 646 Z" fill="{p["grass"]}" stroke="#3a3a1a" stroke-width="2"/>'
          f'<path d="M -20 604 L 60 592 L 200 602 L 330 616" stroke="{p["haze"]}" stroke-width="4" fill="none" opacity="0.6"/>')
    for k, (x, y) in enumerate(((30, 600), (70, 606), (100, 596), (300, 612), (330, 618))):
        s += (f'<ellipse cx="{x}" cy="{y}" rx="14" ry="9" fill="#f4efe2" stroke="#3a3020" stroke-width="2"/>'
              f'<ellipse cx="{x + (10 if k % 2 else -10)}" cy="{y - 4}" rx="5" ry="4" fill="#2a2420"/>')
    s += f'<rect x="0" y="1450" width="{W}" height="40" fill="#000" opacity="0.15" filter="url(#b12)"/>'
    return svg_render(s, W, HH)


CH_GROOVE = [(-80, 300), (180, 400), (440, 500), (680, 610), (880, 760), (1160, 960)]   # channel_close(): the groove's middle line
CH_W = 200                   # channel_close(): the groove's width (its stone lips are wider)


def channel_close(pal="day"):
    """close on the cut channel (CH_GROOVE, CH_W): a rock face of lit and shaded facets around a smooth groove with chisel marks,
    running down from the upper left to the right; the milk is drawn by the scenes"""
    p = HILLPAL[pal]
    r = random.Random(6300)
    s = "<defs>" + FILTERS + lg("ccr", [(0, p["rock"][0], 1), (1, p["rock"][1], 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#ccr)"/>'
    for k in range(90):                                                           # facets
        cx, cy = r.uniform(-60, W + 60), r.uniform(-60, H + 60)
        w_, h_ = r.uniform(90, 220), r.uniform(60, 160)
        a = r.uniform(-0.4, 0.4)
        pts = [(cx + math.cos(a + j * 2 * math.pi / 5) * w_ * r.uniform(0.6, 1.0), cy + math.sin(a + j * 2 * math.pi / 5) * h_ * r.uniform(0.6, 1.0)) for j in range(5)]
        col = r.choice((p["rock"][0], p["rock"][1], p["rock"][2]))
        s += '<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f' Z" fill="{col}" opacity="{r.uniform(0.25, 0.5):.2f}" stroke="#3a2418" stroke-width="2" stroke-opacity="0.25"/>'
    for k in range(20):
        y = r.uniform(0, H); x = r.uniform(-100, W)
        s += f'<path d="M {x:.0f} {y:.0f} q {r.uniform(80, 200):.0f} {r.uniform(-20, 30):.0f} {r.uniform(200, 420):.0f} {r.uniform(20, 70):.0f}" stroke="{p["rock"][2]}" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.4"/>'
    g = CH_GROOVE
    path = "M " + " L ".join(f"{x} {y}" for x, y in g)
    s += (f'<path d="{path}" stroke="#2a1a12" stroke-width="{CH_W + 70}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
          f'<path d="{path}" stroke="#d6bf98" stroke-width="{CH_W + 56}" fill="none" stroke-linejoin="round"/>'
          f'<path d="{path}" stroke="#f0e0c0" stroke-width="10" fill="none" stroke-linejoin="round" transform="translate(0,{-(CH_W + 40) // 2})" opacity="0.8"/>'
          f'<path d="{path}" stroke="#3a2418" stroke-width="{CH_W + 6}" fill="none" stroke-linejoin="round" transform="translate(0,6)"/>'
          f'<path d="{path}" stroke="#8a6a48" stroke-width="{CH_W}" fill="none" stroke-linejoin="round" transform="translate(0,8)"/>'
          f'<path d="{path}" stroke="#6e5238" stroke-width="{CH_W - 60}" fill="none" stroke-linejoin="round" transform="translate(0,20)"/>')
    for k in range(80):                                                           # chisel marks on the lips
        u = r.uniform(0, 1); i = min(len(g) - 2, int(u * (len(g) - 1))); f = u * (len(g) - 1) - i
        x = g[i][0] + (g[i + 1][0] - g[i][0]) * f; y = g[i][1] + (g[i + 1][1] - g[i][1]) * f
        side = r.choice((-1, 1))
        s += f'<path d="M {x:.0f} {y + side * (CH_W / 2 + 14):.0f} l {r.uniform(12, 26):.0f} {r.uniform(-5, 5):.0f}" stroke="#7a5e40" stroke-width="3.5" opacity="0.7"/>'
    for k in range(16):
        x = r.uniform(0, W); y = r.uniform(0, H)
        gy = _interp(g, x)
        if abs(y - gy) < CH_W:
            continue
        s += boulder(x, y, r.uniform(12, 34), seed=6310 + k, col=p["rock"][1], dark=p["rock"][2], lit=p["rock"][0])
    return svg_render(s)


def paving_close():
    """close on the warm flagstones at the edge of the pool, seen from above at a slant (for the earrings laid at Shirin's feet)"""
    r = random.Random(6400)
    s = "<defs>" + FILTERS + lg("pvc", [(0, "#c8aa80", 1), (1, "#a88a60", 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#pvc)"/>'
    y = -40
    k = 0
    while y < H:
        h = 230 + 30 * math.sin(k)
        off = r.uniform(-120, 120)
        x = -200 + off
        while x < W + 200:
            w_ = r.uniform(260, 380)
            col = r.choice(("#d8bc90", "#ccb084", "#dcc49a", "#c4a478"))
            s += (f'<path d="M {x + 8:.0f} {y + 8:.0f} L {x + w_ - 8:.0f} {y + 6:.0f} L {x + w_ - 6:.0f} {y + h - 8:.0f} L {x + 6:.0f} {y + h - 6:.0f} Z" fill="{col}" stroke="#6a5438" stroke-width="5"/>'
                  f'<path d="M {x + 14:.0f} {y + 14:.0f} L {x + w_ - 16:.0f} {y + 12:.0f}" stroke="#f0dcb4" stroke-width="5" opacity="0.6"/>')
            for j in range(5):
                cx, cy = x + r.uniform(30, w_ - 30), y + r.uniform(30, h - 30)
                s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r.uniform(2, 5):.1f}" fill="#8a7050" opacity="0.4"/>'
            x += w_
        y += h; k += 1
    s += f'<rect width="{W}" height="{H}" fill="#fff4d8" opacity="0.08"/>'
    return svg_render(s)


PLATEAU_GROUND = 1120        # plateau(): the pasture from here; people stand at feet y 1250-1500 (faces at y 600-850 at scale ~0.55)
PLATEAU_EDGE = 880           # plateau(): the right of the pasture falls away (x > PLATEAU_EDGE) to the plain far below


def plateau(pal="day"):
    """the flat pasture on top of the hill (above channel_hills): the sky, far mountains low on the horizon, the plain and Shirin's palace
    far below at the right beyond the edge of the pasture (PLATEAU_EDGE), sheep, stones and tufts; the channel's head basin is drawn by the
    scenes. pal day / dusk"""
    p = HILLPAL[pal]
    r = random.Random(6500)
    hz = 1040
    s = ("<defs>" + FILTERS + lg("psky", [(o * 0.62, c, a) for o, c, a in p["sky"]] + [(1, p["haze"], 1)])
         + lg("pgr", [(0, p["grass"], 1), (1, "#5a6a2a" if pal == "day" else "#3a3a2a", 1)])
         + rg("psun", p["sun"][0], 760 if pal == "dusk" else p["sun"][1], 560, [(0, p["sun"][2], 0.9), (0.25, p["sun"][2], 0.35), (1, p["sun"][2], 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#psky)"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#psun)"/>'
    sx, sy = p["sun"][0], (760 if pal == "dusk" else p["sun"][1])
    s += f'<circle cx="{sx}" cy="{sy}" r="58" fill="{p["sun"][2]}"/>'
    s += clouds(W, 6501, [380, 520, 690], p["haze"], "#ffffff", op=0.5)
    s += f'<path d="{ridge(W, hz - 20, 130, 6502, rough=0.5)}" fill="{p["far"][0]}"/>'
    s += f'<path d="{ridge(W, hz + 20, 60, 6503, rough=0.4)}" fill="{p["far"][1]}"/>'
    s += f'<rect x="0" y="{hz - 30}" width="{W}" height="80" fill="{p["haze"]}" opacity="0.4" filter="url(#b20)"/>'
    # the plain far below at the right, the palace tiny
    s += f'<rect x="{PLATEAU_EDGE - 60}" y="{hz + 40}" width="{W}" height="400" fill="{p["plain"][0]}"/>'
    s += (f'<rect x="980" y="{hz + 74}" width="56" height="18" fill="{p["palace"][0]}" stroke="{p["palace"][1]}" stroke-width="1.5"/>'
          f'<path d="M 1010 {hz + 74} Q 1018 {hz + 60}, 1026 {hz + 74} Z" fill="#2f8a96"/>')
    # the pasture: a gentle rise with a rocky edge falling away at the right
    edge = f"M -20 {PLATEAU_GROUND} C 300 {PLATEAU_GROUND - 40}, 700 {PLATEAU_GROUND - 30}, {PLATEAU_EDGE} {PLATEAU_GROUND + 10} L {PLATEAU_EDGE + 60} {PLATEAU_GROUND + 90} L {PLATEAU_EDGE + 140} {PLATEAU_GROUND + 260} L {W + 20} {PLATEAU_GROUND + 420} L {W + 20} {H} L -20 {H} Z"
    s += f'<path d="{edge}" fill="url(#pgr)" stroke="#2a2a12" stroke-width="3"/>'
    s += (f'<path d="M {PLATEAU_EDGE} {PLATEAU_GROUND + 10} L {PLATEAU_EDGE + 60} {PLATEAU_GROUND + 90} L {PLATEAU_EDGE + 140} {PLATEAU_GROUND + 260} L {W + 20} {PLATEAU_GROUND + 420} '
          f'L {W + 20} {PLATEAU_GROUND + 520} L {PLATEAU_EDGE + 80} {PLATEAU_GROUND + 300} Z" fill="{p["rock"][1]}" stroke="#2a1a12" stroke-width="3"/>')
    for k in range(60):
        x = r.uniform(-20, PLATEAU_EDGE + 40); y = r.uniform(PLATEAU_GROUND + 10, H)
        sc = 0.5 + (y - PLATEAU_GROUND) / 700
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{14 * sc:.1f}" ry="{4 * sc:.1f}" fill="#3a4a1a" opacity="0.3"/>'
    s += grass_tufts(6504, PLATEAU_GROUND + 20, H - 40, 120, col="#4a5a22" if pal == "day" else "#3a3a24", hi=p["grass"])
    for k in range(8):
        x = r.uniform(0, W); y = r.uniform(PLATEAU_GROUND + 120, H - 100)
        s += boulder(x, y, r.uniform(16, 40) * (0.6 + (y - PLATEAU_GROUND) / 900), seed=6510 + k, col=p["rock"][1], dark=p["rock"][2], lit=p["rock"][0])
    for k, (x, y, sc_) in enumerate(((90, 1150, 0.7), (180, 1162, 0.75), (300, 1140, 0.6), (760, 1150, 0.65), (60, 1230, 0.9))):
        s += (f'<g transform="translate({x},{y}) scale({sc_})"><ellipse cx="0" cy="0" rx="34" ry="22" fill="#f4efe2" stroke="#3a3020" stroke-width="3"/>'
              f'<ellipse cx="{(-30 if k % 2 else 30)}" cy="-8" rx="12" ry="10" fill="#2a2420"/>'
              f'<path d="M -16 18 L -16 34 M 14 18 L 14 34" stroke="#2a2420" stroke-width="5"/></g>')
    return svg_render(s)


# ------------------------------------------------------------------ part 7: Bisotun by day and at dusk, the whole mountain, the carved wall
BIS_PANEL = (726, 620, 970, 1180)   # bisotun(pal != "night"): the smooth dressed panel on the face (x0, y0, x1, y1), left plain for the reliefs
BISPAL = {   # bisotun() palettes by day / at dusk (the night picture above keeps its own colours)
    "day": dict(sky=[(0, "#4a82c0", 1), (0.42, "#9cc6e2", 1), (0.66, "#f2e6c8", 1)], sun=(230, 330, 52, "#fffae6"),
                glow=[(0, "#fff6d8", 0.65), (0.3, "#fff0c8", 0.22), (1, "#fff0c8", 0)], cloud=("#dcd6cc", "#ffffff", 0.55),
                r1="#9aa2c0", r2="#7c7e96", haze=("#f6ead2", 0.35), plain="#a8946c", field=("#8a9a5a", "#c8b07a"),
                face=("#d8b48a", "#c09a6e", "#9a7652"), edge="#3a2818", rim=("#fff2d6", 0.75), strata="#8a6a4a", crack="#5a4030",
                panel=("#e4cfaa", "#8a6a4a"), ledge=("#cfac80", "#7a5a3c"), ledge_rim=("#fff2d6", 0.65), chip=("#dcc29a", "#7a5a3c"),
                below="#2a2018"),
    "dusk": dict(sky=[(0, "#2c2a5c", 1), (0.34, "#7a4e7c", 1), (0.52, "#e88a62", 1), (0.66, "#ffc98e", 1)], sun=(200, 1060, 70, "#ffd28a"),
                 glow=[(0, "#ffd8a0", 0.75), (0.3, "#ff9a60", 0.3), (1, "#ff9a60", 0)], cloud=("#8a4a5a", "#ffb07a", 0.6),
                 r1="#5a3a5a", r2="#3e2a40", haze=("#ffb07a", 0.25), plain="#5a3a3a", field=("#4a3a3a", "#7a5248"),
                 face=("#e09868", "#a8664a", "#6a3c34"), edge="#2a1414", rim=("#ffd09a", 0.8), strata="#6a3a2c", crack="#4a2420",
                 panel=("#e8a87c", "#6a3a2c"), ledge=("#c8805a", "#5a3028"), ledge_rim=("#ffd09a", 0.7), chip=("#d8946a", "#5a3028"),
                 below="#1a0e10"),
}


def _bisotun_lit(pal):
    """bisotun() by day or at dusk: the sun at the left, the same ledge and rock face, and a smooth dressed panel (BIS_PANEL)"""
    p = BISPAL[pal]
    r = random.Random(5400)
    sx, sy, sr, scol = p["sun"]
    s = "<defs>" + FILTERS + lg("bsky", p["sky"]) + rg("bsun", sx, sy, 560, p["glow"])
    s += lg("bface", [(0, p["face"][0], 1), (0.6, p["face"][1], 1), (1, p["face"][2], 1)], vertical=False)
    s += lg("bledge", [(0, p["ledge"][0], 1), (1, p["ledge"][1], 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#bsky)"/><rect width="{W}" height="{H}" fill="url(#bsun)"/>'
    s += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{scol}"/>'
    s += clouds(W, 5402, [560, 700], p["cloud"][0], p["cloud"][1], op=p["cloud"][2])
    s += f'<path d="{ridge(W, 1150, 120, 5403, rough=0.5)}" fill="{p["r1"]}"/>'
    s += f'<path d="{ridge(W, 1230, 70, 5404, rough=0.4)}" fill="{p["r2"]}"/>'
    s += f'<rect x="0" y="1150" width="{W}" height="110" fill="{p["haze"][0]}" opacity="{p["haze"][1]}" filter="url(#b20)"/>'
    s += f'<rect x="0" y="1270" width="{W}" height="{H - 1270}" fill="{p["plain"]}"/>'
    for k in range(16):                                     # fields far below
        y = 1300 + k * 40 + r.uniform(-8, 8); x = r.uniform(-200, 900)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(180, 420):.0f} {r.uniform(-6, 6):.0f}" stroke="{p["field"][k % 2]}" stroke-width="{r.uniform(10, 22):.0f}" opacity="0.45"/>'
    edge = [(BIS_FACE, BIS_LEDGE), (BIS_FACE - 8, 1100), (BIS_FACE + 6, 980), (BIS_FACE - 4, 860), (BIS_FACE + 10, 740), (BIS_FACE - 2, 620),
            (BIS_FACE + 30, 500), (BIS_FACE + 70, 380), (BIS_FACE + 120, 260), (BIS_FACE + 150, 120), (BIS_FACE + 170, -20)]
    face = "M " + " L ".join(f"{x} {y}" for x, y in edge) + f" L {W + 20} -20 L {W + 20} {BIS_LEDGE + 20} Z"
    s += f'<path d="{face}" fill="url(#bface)" stroke="{p["edge"]}" stroke-width="4"/>'
    s += '<path d="M ' + " L ".join(f"{x + 4} {y}" for x, y in edge) + f'" stroke="{p["rim"][0]}" stroke-width="6" fill="none" opacity="{p["rim"][1]}"/>'
    for k in range(14):
        y = 80 + k * 85 + r.uniform(-20, 20)
        x0 = BIS_FACE + 40 + r.uniform(0, 120)
        s += f'<path d="M {x0:.0f} {y:.0f} q {r.uniform(60, 120):.0f} {r.uniform(-14, 14):.0f} {r.uniform(160, 340):.0f} {r.uniform(-10, 10):.0f}" stroke="{p["strata"]}" stroke-width="{r.uniform(2, 5):.1f}" fill="none" opacity="0.55"/>'
    for k in range(7):
        x = BIS_FACE + r.uniform(140, 340); y = r.uniform(100, 600)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-20, 20):.0f} {r.uniform(60, 140):.0f} l {r.uniform(-16, 16):.0f} {r.uniform(40, 100):.0f}" stroke="{p["crack"]}" stroke-width="3" fill="none" opacity="0.6"/>'
    px0, py0, px1, py1 = BIS_PANEL
    s += f'<path d="M {px0} {py1} L {px0 + 4} {py0 + 30} Q {px0 + 10} {py0} {px0 + 60} {py0 - 6} L {px1} {py0 - 20} L {px1 + 10} {py1} Z" fill="{p["panel"][0]}" stroke="{p["edge"]}" stroke-width="3"/>'
    for k in range(40):
        x = r.uniform(px0 + 20, px1 - 10); y = r.uniform(py0 + 10, py1 - 20)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(6, 14):.0f} {r.uniform(-3, 3):.0f}" stroke="{p["panel"][1]}" stroke-width="2" opacity="0.35"/>'
    ledge = [(-20, BIS_LEDGE + 6)] + [(x, BIS_LEDGE + r.uniform(-6, 6)) for x in range(40, 1100, 60)] + [(1100, BIS_LEDGE)]
    lpath = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in ledge) + f" L 1100 {BIS_LEDGE + 120} " + " ".join(
        f"L {x:.0f} {BIS_LEDGE + 90 + r.uniform(-30, 40):.0f}" for x in range(1060, -40, -70)) + f" L -20 {BIS_LEDGE + 120} Z"
    s += f'<path d="{lpath}" fill="url(#bledge)" stroke="{p["edge"]}" stroke-width="3"/>'
    s += '<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in ledge) + f'" stroke="{p["ledge_rim"][0]}" stroke-width="3" fill="none" opacity="{p["ledge_rim"][1]}"/>'
    for k in range(30):
        x = r.uniform(BIS_FACE - 160, BIS_FACE + 40); y = BIS_LEDGE + r.uniform(-4, 14)
        s += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(6, 14):.0f} {r.uniform(-8, -2):.0f} l {r.uniform(4, 10):.0f} {r.uniform(4, 9):.0f} Z" fill="{p["chip"][0]}" stroke="{p["chip"][1]}" stroke-width="1.5"/>'
    s += f'<rect x="0" y="{BIS_LEDGE + 110}" width="{W}" height="260" fill="{p["below"]}" opacity="0.35" filter="url(#b40)"/>'
    return svg_render(s)


_bisotun_night = bisotun


def bisotun(pal="night"):
    """Mount Bisotun's ledge and rock face: pal "night" (part 1, as before), "day" or "dusk" (part 7: _bisotun_lit)"""
    return _bisotun_night(pal) if pal == "night" else _bisotun_lit(pal)


# the whole mountain seen from the plain: the great face, the road Farhad cuts across it and the niche of his reliefs (drawn by the scenes)
BISM_FOOT = 1250            # bis_mountain(): the foot of the great face; scree below it, then the plain from y ~1370
BISM_ROAD = [(470, 1010), (560, 985), (650, 960), (740, 936), (830, 912), (920, 888), (1010, 864), (1100, 840)]   # the road's line, half way up
BISM_PATH = [(210, 1560), (280, 1440), (340, 1330), (395, 1230), (430, 1130), (455, 1060), (470, 1010)]   # the path up the scree and the face's edge
BISM_NICHE = (640, 735, 770, 900)   # the niche of the reliefs on the face (x0, y0, x1, y1), just above the road
MPAL = {
    "day": dict(sky=SKY["day"], sun=(170, 300, 46, "#fffbe8", 0.6), face=("#dcb98a", "#c49c6c", "#8e6c4c"), massif=("#a88460", "#7a5c40"),
                rim="#fff2d4", scree=("#cbb08a", "#a8885e"), plain=("#b8a070", "#7c6c48"), r1="#9aa4c0", r2="#7a8098", haze="#f4ead8", streak="#7a5a3c"),
    "dawn": dict(sky=SKY["dawn"], sun=(200, 1110, 66, "#ffe2b4", 0.7), face=("#e6aa8c", "#b88272", "#6a4a52"), massif=("#8a6272", "#5a3e4e"),
                 rim="#ffdab4", scree=("#b48c7c", "#7a5a5a"), plain=("#7a6274", "#4a3a4a"), r1="#8a7aa0", r2="#6a5a80", haze="#f4c4aa", streak="#5a3a44"),
    "dusk": dict(sky=SKY["dusk"], sun=(180, 1030, 78, "#ffb868", 0.75), face=("#e08c5c", "#a86046", "#5a3232"), massif=("#7a4a3c", "#4a2a2a"),
                 rim="#ffca92", scree=("#9c6c52", "#6a4234"), plain=("#6a4a3c", "#3a2a24"), r1="#7a5a7a", r2="#5a3e5a", haze="#f0a274", streak="#4a2424"),
    "night": dict(sky=SKY["night"], sun=(170, 300, 48, "#f4f2e6", 0.35), face=("#5c6078", "#46485e", "#2a2a3a"), massif=("#34364a", "#22222e"),
                  rim="#a8b4e0", scree=("#3c3c4c", "#2a2a36"), plain=("#1a1c28", "#0e1018"), r1="#1c2034", r2="#141828", haze="#6a7aa8", streak="#1c1c28"),
}


def bis_mountain(pal="day"):
    """Mount Bisotun from the plain: a great massif from x ~250 to the right edge, its sheer pale face (foot BISM_FOOT), scree below, the
    plain with poplars and a track; the left of the sky open (the sun or moon there). The road (BISM_ROAD), the path (BISM_PATH) and the
    niche (BISM_NICHE) are drawn by the scenes. pal: dawn / day / dusk / night"""
    p = MPAL[pal]
    r = random.Random(7100)
    sx, sy, sr, scol, ga = p["sun"]
    s = "<defs>" + FILTERS + lg("msky", p["sky"]) + rg("mglow", sx, sy, 620, [(0, scol, ga), (0.3, scol, ga * 0.3), (1, scol, 0)])
    s += lg("mface", [(0, p["face"][0], 1), (0.55, p["face"][1], 1), (1, p["face"][2], 1)], vertical=False)
    s += lg("mmass", [(0, p["massif"][0], 1), (1, p["massif"][1], 1)], vertical=False)
    s += lg("mplain", [(0, p["plain"][0], 1), (1, p["plain"][1], 1)]) + lg("mscree", [(0, p["scree"][0], 1), (1, p["scree"][1], 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#msky)"/>'
    if pal == "night":
        s += stars(7101, 180, 1150)
    s += f'<rect width="{W}" height="{H}" fill="url(#mglow)"/><circle cx="{sx}" cy="{sy}" r="{sr}" fill="{scol}"/>'
    if pal == "night":
        s += f'<circle cx="{sx - 14}" cy="{sy - 10}" r="10" fill="#d8d6ca" opacity="0.6"/><circle cx="{sx + 16}" cy="{sy + 14}" r="7" fill="#d8d6ca" opacity="0.6"/>'
    cl = {"day": ("#e8e2d8", "#ffffff"), "dawn": ("#b07a90", "#ffd8b8"), "dusk": ("#8a4a5a", "#ffb07a"), "night": ("#3a4470", "#8a9ad0")}[pal]
    s += clouds(W, 7102, [520, 640, 760], cl[0], cl[1], op=0.5)
    s += f'<path d="{ridge(W, 1170, 130, 7103, rough=0.5)}" fill="{p["r1"]}"/>'
    s += f'<path d="{ridge(W, 1260, 80, 7104, rough=0.4)}" fill="{p["r2"]}"/>'
    s += f'<rect x="0" y="1180" width="{W}" height="140" fill="{p["haze"]}" opacity="0.3" filter="url(#b20)"/>'
    # the massif and its sheer face
    mass = [(230, 1380), (290, 1200), (350, 1010), (395, 830), (440, 680), (490, 575), (545, 505), (600, 470), (650, 430), (705, 382), (765, 402),
            (825, 352), (885, 330), (950, 372), (1020, 342), (1100, 360), (1100, 1380)]
    s += f'<path d="M {" L ".join(f"{x} {y}" for x, y in mass)} Z" fill="url(#mmass)" stroke="#1a1010" stroke-width="3"/>'
    face = [(420, BISM_FOOT), (432, 1100), (455, 950), (488, 810), (530, 690), (590, 600), (680, 545), (800, 515), (940, 520), (1100, 540), (1100, BISM_FOOT)]
    s += f'<path d="M {" L ".join(f"{x} {y}" for x, y in face)} Z" fill="url(#mface)"/>'
    s += f'<path d="M {" L ".join(f"{x + 3} {y}" for x, y in face[:7])}" stroke="{p["rim"]}" stroke-width="5" fill="none" opacity="0.6"/>'
    tex = ""
    for k in range(16):                                     # soft streaks down the face (rain stains), uneven
        x = r.uniform(480, 1090); y0 = r.uniform(560, 860); L_ = r.uniform(160, 520)
        pts = [(x, y0)] + [(x + r.uniform(-10, 10), y0 + L_ * j / 4) for j in range(1, 5)]
        tex += f'<path d="M {" L ".join(f"{a:.0f} {b:.0f}" for a, b in pts)}" stroke="{p["streak"]}" stroke-width="{r.uniform(5, 14):.1f}" opacity="{r.uniform(0.06, 0.16):.2f}" fill="none" stroke-linecap="round"/>'
    for k in range(6):                                      # a few broken strata
        y = 640 + k * 95 + r.uniform(-25, 25); x0 = r.uniform(500, 760)
        tex += f'<path d="M {x0:.0f} {y:.0f} q {r.uniform(60, 120):.0f} {r.uniform(-16, 16):.0f} {r.uniform(140, 260):.0f} {r.uniform(-10, 10):.0f}" stroke="{p["streak"]}" stroke-width="{r.uniform(2, 4):.1f}" fill="none" opacity="0.22"/>'
    for k in range(10):                                     # cracks
        x = r.uniform(520, 1080); y = r.uniform(600, 1150)
        tex += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(-14, 14):.0f} {r.uniform(30, 70):.0f} l {r.uniform(-10, 10):.0f} {r.uniform(20, 50):.0f}" stroke="{p["streak"]}" stroke-width="2" fill="none" opacity="0.35"/>'
    s += f'<clipPath id="mclip"><path d="M {" L ".join(f"{x} {y}" for x, y in face)} Z"/></clipPath><g clip-path="url(#mclip)">{tex}</g>'
    rocks = ""
    for k in range(24):                                     # rocks on the upper slopes (inside the massif)
        x = r.uniform(300, 1080); y = r.uniform(380, 600)
        rocks += f'<path d="M {x:.0f} {y:.0f} l {r.uniform(10, 26):.0f} {r.uniform(-14, -6):.0f} l {r.uniform(8, 20):.0f} {r.uniform(6, 14):.0f} Z" fill="{p["massif"][1]}" opacity="0.6"/>'
    s += f'<clipPath id="mmclip"><path d="M {" L ".join(f"{x} {y}" for x, y in mass)} Z"/></clipPath><g clip-path="url(#mmclip)">{rocks}</g>'
    # scree at the foot, then the plain
    scree = [(170, 1420), (260, 1330), (360, 1280), (430, BISM_FOOT - 4), (700, BISM_FOOT - 8), (1100, BISM_FOOT - 4), (1100, 1420)]
    s += f'<path d="M {" L ".join(f"{x} {y}" for x, y in scree)} Z" fill="url(#mscree)" stroke="#2a1a14" stroke-width="2"/>'
    for k in range(60):
        x = r.uniform(250, 1080); y = r.uniform(BISM_FOOT + 6, 1400)
        if y > 1420 - (x - 170) * 0.2 or x > 420:
            rr = r.uniform(3, 9)
            s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.1f}" ry="{rr * 0.6:.1f}" fill="{p["scree"][1]}" opacity="0.8"/>'
    s += f'<path d="M -20 1380 C 200 1360, 500 1400, 1100 1390 L 1100 {H} L -20 {H} Z" fill="url(#mplain)"/>'
    pth = " L ".join(f"{x} {y}" for x, y in BISM_PATH)
    s += (f'<path d="M {pth}" stroke="{p["massif"][1]}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.9" transform="translate(0,3)"/>'
          f'<path d="M {pth}" stroke="{p["scree"][0]}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    rx, ry = BISM_PATH[-1]                                  # a little platform where the path meets the face (the road starts here)
    s += (f'<path d="M {rx - 34} {ry + 2} L {rx + 22} {ry - 4} L {rx + 22} {ry + 6} L {rx - 30} {ry + 12} Z" fill="{p["scree"][0]}" stroke="{p["massif"][1]}" stroke-width="2"/>')
    s += f'<path d="M -20 1700 C 300 1640, 600 1600, 1100 1560" stroke="{p["scree"][0]}" stroke-width="26" fill="none" opacity="0.6"/>'
    for k, x in enumerate((40, 90, 130, 980, 1040)):
        s += poplar(x, 1440 + 10 * (k % 2), 150 + 20 * (k % 3), col=p["r2"] if pal == "night" else "#5a7040", dark=p["r2"] if pal == "night" else "#3e5230")
    return svg_render(s)


RIDGE = [(-40, 1012), (120, 1000), (260, 996), (400, 990), (540, 986), (680, 984), (820, 986), (960, 990), (1120, 998)]   # bis_ridge_dusk(): the path's top


def ridge_y(x):
    for (x0, y0), (x1, y1) in zip(RIDGE, RIDGE[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return RIDGE[-1][1]


def bis_ridge_dusk():
    """the mountain path at sunset, for silhouettes: a burning sky, a great low sun (560, 880) half behind far ridges, Bisotun dark at the
    right, the near path along a ridge (RIDGE, top y ~990) dark as a silhouette, people walk on it at feet y ridge_y(x)"""
    r = random.Random(7200)
    s = "<defs>" + FILTERS + lg("rsky", [(0, "#241e4c", 1), (0.28, "#6a3e72", 1), (0.42, "#d8705a", 1), (0.5, "#ffb070", 1), (0.56, "#ffd89a", 1)])
    s += rg("rsun", 560, 880, 700, [(0, "#fff0c0", 0.9), (0.15, "#ffc070", 0.5), (0.5, "#ff8a50", 0.18), (1, "#ff8a50", 0)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#rsky)"/><rect width="{W}" height="{H}" fill="url(#rsun)"/>'
    for k in range(9):
        y = 420 + k * 52 + r.uniform(-14, 14); x = r.uniform(-300, 700); L_ = r.uniform(300, 700)
        s += f'<path d="M {x:.0f} {y:.0f} q {L_ * 0.5:.0f} {r.uniform(-10, 10):.0f} {L_:.0f} {r.uniform(-6, 6):.0f}" stroke="#ff9a6a" stroke-width="{r.uniform(5, 12):.0f}" opacity="{r.uniform(0.25, 0.5):.2f}" stroke-linecap="round" fill="none"/>'
    s += '<circle cx="560" cy="880" r="112" fill="#ffe0a0"/><circle cx="560" cy="880" r="98" fill="#fff2cc"/>'
    s += f'<path d="{ridge(W, 980, 70, 7201, rough=0.5)}" fill="#7a4a6a" opacity="0.9"/>'
    s += f'<path d="{ridge(W, 1010, 50, 7202, rough=0.4)}" fill="#4e2e4c"/>'
    s += '<path d="M 760 1020 L 800 760 L 860 640 L 930 560 L 1000 520 L 1100 500 L 1100 1100 Z" fill="#2c1a2c"/>'
    s += f'<path d="M {" L ".join(f"{x} {y}" for x, y in RIDGE)} L 1120 {H} L -40 {H} Z" fill="#160c16"/>'
    return svg_render(s)


RELIEF_W = 2000                                    # relief_wall(): width; the camera pans across it
RELIEF_NICHES = [(130, 250, 950, 1250), (1090, 250, 1870, 1250)]   # the two arched niches: Khosrow on his horse (left), Shirin (right)


def _noise(w, h, cell, seed):
    import numpy as np
    from PIL import Image
    g = np.random.default_rng(seed).random((h // cell + 3, w // cell + 3)).astype(np.float32)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize(((w // cell + 3) * cell, (h // cell + 3) * cell), Image.BICUBIC)
    return np.asarray(im, np.float32)[:h, :w] / 255


def relief_wall(w=RELIEF_W, h=H, light="day"):
    """the smooth face Farhad dressed, in warm morning light from the upper left: fine-grained stone, chisel marks, two arched niches cut a
    little into the rock (shadow on the upper-left inner edge, light on the lower-right); the reliefs are carved into it by the scenes"""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    f = 0.45 * _noise(w, h, 260, 7301) + 0.3 * _noise(w, h, 64, 7302) + 0.17 * _noise(w, h, 14, 7303) + 0.08 * _noise(w, h, 3, 7304)
    base = np.array((214, 186, 148) if light == "day" else (120, 124, 150), np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    grad = 1.08 - 0.22 * (xx / w * 0.4 + yy / h * 0.6)
    img = base[None, None, :] * (0.84 + 0.32 * (f - 0.5))[..., None] * grad[..., None]
    shade = np.ones((h, w), np.float32)
    for (x0, y0, x1, y1) in RELIEF_NICHES:
        m = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(m)
        rx = (x1 - x0) / 2
        d.rectangle((x0, y0 + rx * 0.5, x1, y1), fill=255)
        d.ellipse((x0, y0, x1, y0 + rx), fill=255)
        M = np.asarray(m.filter(ImageFilter.GaussianBlur(2)), np.float32) / 255
        Mb = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
        dd = 14
        ul = np.zeros_like(Mb); ul[dd:, dd:] = Mb[:-dd, :-dd]          # the niche seen from its upper-left neighbour
        shade *= 1 - 0.32 * np.clip(M - ul, 0, 1)                       # the inner upper-left edge in shadow
        shade *= 1 + 0.18 * np.clip(ul - M, 0, 1) * 0.0
        lr = np.zeros_like(Mb); lr[:-dd, :-dd] = Mb[dd:, dd:]
        shade *= 1 + 0.22 * np.clip(lr - Mb, 0, 1) * 0 + 0.2 * np.clip(Mb - lr, 0, 1)   # the lower-right rim catches the light
        shade *= 1 - 0.06 * M                                           # the floor of the niche a little darker
    img = np.clip(img * shade[..., None], 0, 1)
    im = Image.fromarray((img * 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    r = random.Random(7305)
    for k in range(700):                                               # chisel marks
        x = r.uniform(0, w); y = r.uniform(0, h); L_ = r.uniform(8, 22); a = r.uniform(-0.9, -0.5)
        d.line((x, y, x + L_ * math.cos(a), y + L_ * math.sin(a)), fill=(70, 50, 34, r.randint(14, 34)), width=2)
        d.line((x + 1, y + 2, x + 1 + L_ * math.cos(a), y + 2 + L_ * math.sin(a)), fill=(255, 240, 210, r.randint(20, 45)), width=1)
    for k in range(5):                                                 # a few hairline cracks
        x, y = r.uniform(0, w), r.uniform(0, h)
        pts = [(x, y)]
        for j in range(8):
            x += r.uniform(-30, 30); y += r.uniform(20, 60); pts.append((x, y))
        d.line(pts, fill=(60, 42, 30, 90), width=2)
    return im


# ================================================================ part 9: the snowy night at Shirin's palace, her tent in Khosrow's camp
GATE_OPEN = (370, 710, 850, 1300)    # snow_gate(): the gate's arched opening (x0, x1, apex y, foot y); the doors meet at x 540
GATE_GROUND = 1300                   # snow_gate(): the wall's foot; the snow in front from here (a rider's horse stands at feet y 1320-1420)
PARAPET_TOP = 575                    # snow_gate(): the top of the parapet above the gate (snow_parapet() is the fg layer in front of the roof)
ROOF_FEET = 700                      # snow_gate(): people on the roof stand at feet y 700 behind the parapet (scale ~0.22: the head at y ~340)
GATE_LAMPS = [(250, 905), (830, 905)]  # snow_gate(): the two lanterns hanging beside the gate (their flames)
ROOF_TOP = 1150                      # snow_roof()/roof_parapet(): the top of the parapet in the close shot of the roof
ROOF_LAMP = (880, 1068)              # roof_parapet(): the lantern standing on the parapet (its flame)
NIGHTSKY = [(0, "#070a1a", 1), (0.22, "#111a36", 1), (0.42, "#25304f", 1), (0.6, "#37425f", 1)]


def _snowcap(x0, x1, y, h=14, seed=0):
    """a soft white cap of snow lying on a ledge from x0 to x1 at y"""
    r = random.Random(seed)
    n = max(3, int((x1 - x0) / 26))
    pts = [(x0 - 4, y + 3)]
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        pts.append((x, y - h * (0.55 + 0.45 * r.random()) * math.sin(math.pi * (0.15 + 0.7 * k / n))))
    pts.append((x1 + 4, y + 3))
    d = "M " + " L ".join(f"{x:.1f} {yy:.1f}" for x, yy in pts) + f" L {x1 + 2} {y + 6} L {x0 - 2} {y + 6} Z"
    return f'<path d="{d}" fill="#eef2fa" stroke="#9aa6c4" stroke-width="2"/>'


def _gate_doors(k=1.0, open_col="#f0b070"):
    """the two leaves of dark wood in the gate (k 0 open against the jambs .. 1 shut), iron studs and ring handles"""
    x0, x1, top, foot = GATE_OPEN
    cx = (x0 + x1) / 2
    half = (x1 - x0) / 2
    o = ""
    for sd in (-1, 1):
        w = half * max(0.04, k)
        xa = cx + sd * half                     # the hinge side
        xb = xa - sd * w                        # the free edge
        lo, hi = min(xa, xb), max(xa, xb)
        # the leaf's top follows the pointed arch
        def arch_y(x):
            u = abs(x - cx) / half
            return top + (foot - top) * 0.0 + 210 * (u ** 1.6) - 0
        pts = [(lo, foot), (lo, arch_y(lo)), (hi, arch_y(hi)), (hi, foot)]
        o += ('<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ' Z" fill="#3a2416" stroke="#140a06" stroke-width="4"/>')
        for j in range(1, 4):                                            # planks
            xx = lo + (hi - lo) * j / 4
            o += f'<path d="M {xx:.1f} {arch_y(xx) + 6:.1f} L {xx:.1f} {foot - 4}" stroke="#2a180e" stroke-width="3" opacity="0.8"/>'
        for yy in (980, 1110, 1240):                                     # iron bands with studs
            o += f'<path d="M {lo + 3:.1f} {yy} L {hi - 3:.1f} {yy}" stroke="#1e1a1a" stroke-width="10"/>'
            nst = max(1, int((hi - lo) / 34))
            for j in range(nst):
                xx = lo + (hi - lo) * (j + 0.5) / nst
                o += f'<circle cx="{xx:.1f}" cy="{yy}" r="5" fill="#8a8478" stroke="#141010" stroke-width="1.5"/>'
        if k > 0.9:
            rx = cx - sd * 34
            o += (f'<circle cx="{rx:.1f}" cy="1060" r="22" fill="none" stroke="#b08a3a" stroke-width="7"/>'
                  f'<circle cx="{rx:.1f}" cy="1040" r="8" fill="#6a5020"/>')
    return o


def snow_gate(doors=True):
    """the gate of Shirin's palace on a snowy winter night, from the snow in front: a cloudy sky with the moon's glow behind the clouds at
    the upper left, the palace's tower (a lit window) at the left and its dome at the right behind the parapet; the parapet above the gate
    (PARAPET_TOP; snow_parapet() draws it again as the fg in front of the roof, ROOF_FEET); the plastered wall with a teal tile frieze; the
    tiled portal with a pointed arch (GATE_OPEN) and two lanterns (GATE_LAMPS); deep snow from GATE_GROUND. doors=False: the leaves are
    left out (the scenes draw them with _gate_doors(k)) and the opening shows the warm court inside."""
    x0, x1, top, foot = GATE_OPEN
    s = ("<defs>" + FILTERS + lg("ngsky", NIGHTSKY) + lg("ngwall", [(0, "#4c5470", 1), (1, "#353c56", 1)])
         + lg("ngsnow", [(0, "#b9c4dc", 1), (0.4, "#a4b0cc", 1), (1, "#7c88aa", 1)])
         + lg("ngcourt", [(0, "#ffd89a", 1), (0.5, "#f0a860", 1), (1, "#b86a3a", 1)])
         + rg("ngmoon", 230, 300, 420, [(0, "#dfe6ff", 0.55), (0.25, "#a8b4dc", 0.25), (1, "#3a4670", 0)])
         + "".join(rg(f"nglamp{k}", lx, ly, 330, [(0, "#ffc070", 0.5), (0.35, "#e08a40", 0.2), (1, "#000", 0)]) for k, (lx, ly) in enumerate(GATE_LAMPS))
         + rg("ngpool", 540, 1330, 520, [(0, "#ffc890", 0.38), (0.5, "#e8a070", 0.12), (1, "#000", 0)])
         + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#ngsky)"/><rect width="{W}" height="900" fill="url(#ngmoon)"/>'
    s += clouds(W, 9101, [180, 260, 380, 470], col="#2a3554", hi="#56648c", op=0.7)
    # the tower at the left (behind the wall), a lit window, snow on its merlons
    s += ('<rect x="40" y="330" width="170" height="400" fill="#3c4460" stroke="#1e2236" stroke-width="3"/>'
          '<rect x="40" y="330" width="44" height="400" fill="#2c3248" opacity="0.8"/>')
    for mx in (44, 92, 140, 176):
        s += f'<rect x="{mx}" y="300" width="30" height="34" fill="#3c4460" stroke="#1e2236" stroke-width="3"/>' + _snowcap(mx, mx + 30, 300, 12, mx)
    s += ('<path d="M 105 520 L 105 470 Q 125 444, 145 470 L 145 520 Z" fill="#ffc878" stroke="#1e2236" stroke-width="3"/>'
          '<path d="M 125 452 L 125 520 M 105 492 L 145 492" stroke="#7a4a20" stroke-width="3"/>')
    s += '<circle cx="125" cy="490" r="70" fill="#ffb060" opacity="0.18" filter="url(#b20)"/>'
    # the dome at the right, behind the parapet, snow on its crown
    s += ('<path d="M 660 600 C 660 470, 740 380, 830 372 C 920 380, 1000 470, 1000 600 Z" fill="#2e5a68" stroke="#16303a" stroke-width="4"/>'
          '<path d="M 700 590 C 704 480, 760 410, 830 396" stroke="#5a8a98" stroke-width="10" fill="none" opacity="0.5"/>'
          '<path d="M 752 420 C 790 380, 870 378, 908 420 C 880 408, 850 414, 830 420 C 808 412, 780 410, 752 420 Z" fill="#eef2fa" stroke="#9aa6c4" stroke-width="2"/>'
          '<path d="M 830 372 L 830 330" stroke="#c9a24a" stroke-width="6"/><circle cx="830" cy="324" r="9" fill="#e0b85a"/>')
    # the wall, its parapet and merlons (the fg repeats the parapet in front of the roof)
    s += f'<rect x="0" y="{PARAPET_TOP}" width="{W}" height="{GATE_GROUND - PARAPET_TOP}" fill="url(#ngwall)"/>'
    s += _parapet_band(PARAPET_TOP, ROOF_FEET + 6)
    for k in range(9):
        y = 760 + k * 62
        s += f'<path d="M 0 {y} L {W} {y}" stroke="#2c3248" stroke-width="2" opacity="0.5"/>'
    s += (f'<rect x="0" y="716" width="{W}" height="26" fill="#24606a"/>'
          + "".join(f'<path d="M {x} 729 l 13 -9 l 13 9 l -13 9 Z" fill="#c9a24a" opacity="0.8"/>' for x in range(4, W, 52)))
    # the lantern glows on the wall and the snow
    s += "".join(f'<rect width="{W}" height="{H}" fill="url(#nglamp{k})"/>' for k in range(len(GATE_LAMPS)))
    # the portal: a tiled frame with a pointed arch
    s += (f'<rect x="300" y="770" width="480" height="{foot - 770}" fill="#1e5862" stroke="#0e2a30" stroke-width="4"/>'
          f'<path d="M 316 {foot} L 316 786 L 764 786 L 764 {foot}" fill="none" stroke="#e8dcc0" stroke-width="4" stroke-dasharray="12 8" opacity="0.7"/>')
    for k in range(7):
        y = 830 + k * 66
        s += f'<path d="M 316 {y} L 362 {y} M 718 {y} L 764 {y}" stroke="#2f8a96" stroke-width="3" opacity="0.8"/>'
    arch = f"M {x0} {foot} L {x0} {top + 210} Q {x0} {top + 40}, 540 {top} Q {x1} {top + 40}, {x1} {top + 210} L {x1} {foot} Z"
    s += f'<path d="{arch}" fill="url(#ngcourt)"/>' if not doors else f'<path d="{arch}" fill="#1a1008"/>'
    if not doors:
        for px, ph in ((450, 300), (630, 260)):
            s += f'<g opacity="0.35">{palm(px, foot - 30, ph, col="#7a4a2a", lean=0.03)}</g>'
    s += (f'<path d="M {x0 - 10} {foot} L {x0 - 10} {top + 210} Q {x0 - 10} {top + 30}, 540 {top - 12} Q {x1 + 10} {top + 30}, {x1 + 10} {top + 210} L {x1 + 10} {foot}" '
          f'fill="none" stroke="#c9a24a" stroke-width="6"/>')
    s += "".join(f'<circle cx="{540 + 150 * math.cos(math.radians(a)):.0f}" cy="{top + 100 - 92 * math.sin(math.radians(a)):.0f}" r="6" fill="#e0b85a" opacity="0.8"/>'
                 for a in range(20, 165, 18))
    if doors:
        s += _gate_doors(1.0)
    s += _snowcap(296, 784, 770, 16, 9102)
    # the lanterns on their brackets
    for lx, ly in GATE_LAMPS:
        sd = -1 if lx < 540 else 1
        s += (f'<path d="M {lx + sd * 46} 820 L {lx} 820 L {lx} 850" stroke="#1a1410" stroke-width="6" fill="none"/>'
              f'<path d="M {lx - 22} 862 L {lx + 22} 862 L {lx + 18} 850 L {lx - 18} 850 Z" fill="#3a2a1a"/>'
              f'<rect x="{lx - 20}" y="862" width="40" height="66" rx="6" fill="#ffcf6a" stroke="#2a1a10" stroke-width="3"/>'
              f'<path d="M {lx - 7} 862 L {lx - 7} 928 M {lx + 7} 862 L {lx + 7} 928" stroke="#5a3a1a" stroke-width="2.5"/>'
              f'<ellipse cx="{lx}" cy="{ly}" rx="6" ry="11" fill="#fff6d8"/>'
              f'<path d="M {lx - 24} 928 L {lx + 24} 928 L {lx + 18} 938 L {lx - 18} 938 Z" fill="#3a2a1a"/>' + _snowcap(lx - 22, lx + 22, 850, 8, lx))
    # the snow: drifts against the wall, a warm pool of light before the gate, hoof prints coming in from the left
    s += f'<rect x="0" y="{GATE_GROUND}" width="{W}" height="{H - GATE_GROUND}" fill="url(#ngsnow)"/>'
    s += (f'<path d="M 0 {GATE_GROUND + 10} C 80 {GATE_GROUND - 40}, 200 {GATE_GROUND - 30}, 300 {GATE_GROUND + 4} L 300 {GATE_GROUND + 40} L 0 {GATE_GROUND + 60} Z" fill="#d4dcec"/>'
          f'<path d="M 780 {GATE_GROUND + 4} C 860 {GATE_GROUND - 36}, 980 {GATE_GROUND - 44}, {W} {GATE_GROUND - 10} L {W} {GATE_GROUND + 60} L 780 {GATE_GROUND + 40} Z" fill="#d4dcec"/>')
    r = random.Random(9103)
    for k in range(26):
        x = r.uniform(-40, W + 40); y = r.uniform(GATE_GROUND + 40, H); sc = 0.6 + (y - GATE_GROUND) / 500
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{70 * sc:.0f}" ry="{9 * sc:.0f}" fill="#eef2fa" opacity="0.45"/>'
        s += f'<ellipse cx="{x + 10:.0f}" cy="{y + 7 * sc:.0f}" rx="{60 * sc:.0f}" ry="{5 * sc:.0f}" fill="#6a7698" opacity="0.25"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#ngpool)"/>'
    return svg_render(s)


def _parapet_band(top, bottom, seed=9104, x0=0, x1=W, merlon=46, gap=26, mh=42):
    """the parapet: a band of plastered wall with merlons along its top, snow on every merlon and in the gaps"""
    s = (f'<rect x="{x0}" y="{top + mh}" width="{x1 - x0}" height="{bottom - top - mh}" fill="#454d68" stroke="#1e2236" stroke-width="3"/>'
         f'<rect x="{x0}" y="{top + mh}" width="{x1 - x0}" height="10" fill="#5a6280"/>')
    x = x0 - 10
    k = 0
    while x < x1:
        s += f'<rect x="{x}" y="{top}" width="{merlon}" height="{mh + 2}" fill="#4c5470" stroke="#1e2236" stroke-width="3"/>'
        s += _snowcap(x, x + merlon, top, 12, seed + k)
        s += _snowcap(x + merlon, x + merlon + gap, top + mh, 8, seed + 50 + k)
        x += merlon + gap
        k += 1
    s += f'<path d="M {x0} {bottom - 18} L {x1} {bottom - 18}" stroke="#24606a" stroke-width="10" opacity="0.8"/>'
    return s


def snow_parapet():
    """the parapet above the gate of snow_gate() as an fg layer (transparent elsewhere): put it over the people standing on the roof"""
    return svg_render(f'<defs>{FILTERS}</defs>' + _parapet_band(PARAPET_TOP, ROOF_FEET + 6))


def snow_roof():
    """the roof of Shirin's palace close, seen from outside at the height of the parapet on the snowy night: the cloudy sky with the moon's
    glow at the upper left, the dome big behind at the right with snow on its crown, the tower at the far left; roof_parapet() is the fg in
    front of the people (its top ROOF_TOP), with a lantern standing on it (ROOF_LAMP)"""
    s = ("<defs>" + FILTERS + lg("nrsky", NIGHTSKY)
         + rg("nrmoon", 180, 360, 520, [(0, "#dfe6ff", 0.6), (0.25, "#a8b4dc", 0.25), (1, "#3a4670", 0)])
         + rg("nrlamp", ROOF_LAMP[0], ROOF_LAMP[1], 620, [(0, "#ffc070", 0.42), (0.4, "#e08a40", 0.14), (1, "#000", 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#nrsky)"/><rect width="{W}" height="{H}" fill="url(#nrmoon)"/>'
    s += clouds(W, 9111, [200, 300, 420, 560], col="#2a3554", hi="#56648c", op=0.7)
    s += ('<rect x="-20" y="560" width="200" height="700" fill="#363e58" stroke="#1e2236" stroke-width="3"/>'
          + "".join(f'<rect x="{mx}" y="520" width="36" height="44" fill="#363e58" stroke="#1e2236" stroke-width="3"/>' + _snowcap(mx, mx + 36, 520, 12, mx)
                    for mx in (-10, 50, 110, 160))
          + '<path d="M 60 760 L 60 700 Q 85 668, 110 700 L 110 760 Z" fill="#ffc878" stroke="#1e2236" stroke-width="3"/>'
          + '<circle cx="85" cy="725" r="90" fill="#ffb060" opacity="0.16" filter="url(#b20)"/>')
    s += ('<path d="M 520 1200 C 520 900, 700 640, 940 610 C 1180 640, 1360 900, 1360 1200 Z" fill="#2a5260" stroke="#16303a" stroke-width="5"/>'
          '<path d="M 600 1160 C 610 930, 720 740, 900 640" stroke="#4f7f8e" stroke-width="18" fill="none" opacity="0.45"/>'
          '<path d="M 720 690 C 800 600, 1080 600, 1160 690 C 1080 668, 1010 676, 940 690 C 870 674, 800 670, 720 690 Z" fill="#eef2fa" stroke="#9aa6c4" stroke-width="2"/>'
          '<path d="M 940 610 L 940 530" stroke="#c9a24a" stroke-width="9"/><circle cx="940" cy="520" r="15" fill="#e0b85a"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#nrlamp)"/>'
    return svg_render(s)


def roof_parapet():
    """the fg of snow_roof(): the parapet close (merlons from ROOF_TOP, the wall below to the bottom of the frame), a brass lantern standing
    on it at ROOF_LAMP"""
    lx, ly = ROOF_LAMP
    s = f'<defs>{FILTERS}</defs>' + _parapet_band(ROOF_TOP, H + 20, seed=9112, merlon=120, gap=64, mh=96)
    s += (f'<path d="M {lx - 44} {ROOF_TOP - 4} L {lx + 44} {ROOF_TOP - 4} L {lx + 36} {ROOF_TOP - 18} L {lx - 36} {ROOF_TOP - 18} Z" fill="#3a2a1a"/>'
          f'<rect x="{lx - 38}" y="{ly - 70}" width="76" height="122" rx="10" fill="#ffcf6a" stroke="#2a1a10" stroke-width="4"/>'
          f'<rect x="{lx - 38}" y="{ly - 70}" width="76" height="122" rx="10" fill="#fff2b0" opacity="0.45"/>'
          f'<path d="M {lx - 13} {ly - 70} L {lx - 13} {ly + 52} M {lx + 13} {ly - 70} L {lx + 13} {ly + 52}" stroke="#5a3a1a" stroke-width="4"/>'
          f'<ellipse cx="{lx}" cy="{ly}" rx="11" ry="20" fill="#fff8e0"/>'
          f'<path d="M {lx - 46} {ly - 70} L {lx + 46} {ly - 70} L {lx + 30} {ly - 96} L {lx - 30} {ly - 96} Z" fill="#3a2a1a"/>'
          f'<path d="M {lx} {ly - 96} L {lx} {ly - 120}" stroke="#3a2a1a" stroke-width="5"/><circle cx="{lx}" cy="{ly - 126}" r="9" fill="none" stroke="#3a2a1a" stroke-width="4"/>'
          + _snowcap(lx - 30, lx + 30, ly - 96, 10, 9113))
    return svg_render(s)


TENT = (170, 990, 430, 1200, (580, 130))    # shirin_tent(): the pavilion's walls x0..x1, the eaves y, the foot y, the roof's peak
TENT_DOOR = (490, 670)                     # shirin_tent(): the door between x 490 and 670 (open: the flaps tied back, the lit inside)
TENT_PANEL = (690, 560, 960, 1190)         # shirin_tent(): the glowing wall right of the door where Shirin's shadow falls (x0, y0, x1, y1)
TENT_SEAT = (830, 1186)                    # shirin_tent(): Shirin's seat inside, behind TENT_PANEL (her lady_profile shadow at scale ~1.1)
TENT_FLOOR = 1270                          # shirin_tent(): the musician's rug outside at the left (sit at floor y ~1270, x ~170-330)
BRAZIER = (950, 1286)                      # shirin_tent(): the brazier's bowl (the fire is drawn by the scenes)


def shirin_tent(door_open=False):
    """Shirin's small round pavilion in Khosrow's camp on the snowy night: cream silk with two indigo bands of gold lozenges, a scalloped valance, snow on the
    conical roof; it glows from the lamp inside (her shadow falls on TENT_PANEL, drawn by the scenes); far tents of the camp glow on a dark
    ridge; a rug laid on the snow at the left for the musician (TENT_FLOOR), a brazier at the right (BRAZIER). door_open=True: the flaps
    tied back, the lit inside (cushions, a lamp) behind the doorway"""
    x0, x1, eav, foot, (px, py) = TENT
    d0, d1 = TENT_DOOR
    s = ("<defs>" + FILTERS + lg("ntsky", NIGHTSKY) + lg("ntsnow", [(0, "#8e9aba", 1), (0.5, "#a6b2cc", 1), (1, "#7c88aa", 1)])
         + rg("ntglow", 580, 980, 560, [(0, "#ffcf8a", 0.5), (0.4, "#f0a060", 0.2), (1, "#000", 0)])
         + rg("ntbraz", BRAZIER[0], BRAZIER[1] - 40, 380, [(0, "#ffb060", 0.45), (0.4, "#e07030", 0.15), (1, "#000", 0)])
         + lg("ntwall", [(0, "#f6d6a8", 1), (1, "#e8b07a", 1)]) + lg("ntin", [(0, "#ffe6b0", 1), (1, "#f0a860", 1)])
         + f'<clipPath id="ntclip"><rect x="{x0}" y="{eav}" width="{x1 - x0}" height="{foot - eav}"/></clipPath>' + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#ntsky)"/>'
    s += clouds(W, 9121, [210, 330, 450], col="#2a3554", hi="#56648c", op=0.6)
    s += f'<path d="{ridge(W, 930, 90, 9122, rough=0.4)}" fill="#202a44"/>'
    r = random.Random(9123)
    for k in range(9):                                                   # far tents of the camp, glowing
        tx = r.uniform(-20, W + 20); ty = 900 + r.uniform(-10, 30); tw = r.uniform(40, 70)
        s += (f'<path d="M {tx - tw / 2:.0f} {ty:.0f} L {tx:.0f} {ty - tw * 0.8:.0f} L {tx + tw / 2:.0f} {ty:.0f} Z" fill="#e8a868" opacity="0.85"/>'
              f'<circle cx="{tx:.0f}" cy="{ty - tw * 0.3:.0f}" r="{tw:.0f}" fill="#ffb060" opacity="0.12" filter="url(#b12)"/>')
    s += f'<rect x="0" y="930" width="{W}" height="{H - 930}" fill="url(#ntsnow)"/>'
    s += f'<rect x="0" y="900" width="{W}" height="80" fill="#c8d2e8" opacity="0.25" filter="url(#b20)"/>'
    # the pavilion: walls in stripes, glowing
    s += f'<rect x="{x0}" y="{eav}" width="{x1 - x0}" height="{foot - eav}" fill="url(#ntwall)" stroke="#5a2a1a" stroke-width="4"/>'
    for yb, hb in ((eav + 70, 46), (foot - 70, 46)):                    # two ornamental bands: indigo with gold lozenges and rosettes
        s += f'<rect x="{x0}" y="{yb}" width="{x1 - x0}" height="{hb}" fill="#2a3a7a" opacity="0.85"/>'
        s += "".join(f'<path d="M {xx} {yb + hb / 2} l 14 -14 l 14 14 l -14 14 Z" fill="#e0b040" opacity="0.9"/>' for xx in range(x0 + 6, x1 - 20, 40))
        s += f'<path d="M {x0} {yb} L {x1} {yb} M {x0} {yb + hb} L {x1} {yb + hb}" stroke="#e0b040" stroke-width="4"/>'
    for xx in range(x0 + 40, x1, 80):                                    # the poles' seams under the fabric
        s += f'<path d="M {xx} {eav + 116} L {xx} {foot - 70}" stroke="#c88a5a" stroke-width="3" opacity="0.5"/>'
    s += f'<rect x="{x0}" y="{eav}" width="{x1 - x0}" height="{foot - eav}" fill="url(#ntglow)"/>'
    if door_open:
        s += (f'<path d="M {d0} {foot} L {d0} {eav + 40} Q {(d0 + d1) / 2} {eav + 10}, {d1} {eav + 40} L {d1} {foot} Z" fill="url(#ntin)"/>'
              f'<path d="M {d0 + 8} {foot - 20} C {d0 + 30} {foot - 80}, {d1 - 30} {foot - 80}, {d1 - 8} {foot - 20} Z" fill="#b8402a"/>'
              f'<ellipse cx="{(d0 + d1) / 2}" cy="{eav + 150}" rx="16" ry="26" fill="#fff6d8"/>'
              f'<circle cx="{(d0 + d1) / 2}" cy="{eav + 150}" r="70" fill="#fff0c0" opacity="0.35" filter="url(#b12)"/>')
        for sd, xa in ((-1, d0), (1, d1)):                               # the flaps tied back
            s += (f'<path d="M {xa} {eav + 30} C {xa + sd * 40} {eav + 200}, {xa + sd * 70} {eav + 300}, {xa + sd * 60} {foot} L {xa + sd * 110} {foot} '
                  f'C {xa + sd * 120} {eav + 260}, {xa + sd * 60} {eav + 120}, {xa + sd * 20} {eav + 20} Z" fill="#e0985e" stroke="#5a2a1a" stroke-width="3"/>'
                  f'<path d="M {xa + sd * 50} {eav + 330} L {xa + sd * 96} {eav + 330}" stroke="#c9a24a" stroke-width="6"/>')
    else:
        s += (f'<path d="M {(d0 + d1) / 2} {eav + 20} L {(d0 + d1) / 2} {foot}" stroke="#8a3a22" stroke-width="5"/>'
              f'<path d="M {d0} {foot} L {d0 + 10} {eav + 30} M {d1} {foot} L {d1 - 10} {eav + 30}" stroke="#a8502e" stroke-width="3" opacity="0.6"/>'
              f'<rect x="{d0}" y="{eav}" width="{d1 - d0}" height="{foot - eav}" fill="#fff0c8" opacity="0.18"/>')
    # the valance and the roof
    s += (f'<path d="M {x0 - 30} {eav + 10} L {px} {py} L {x1 + 30} {eav + 10} Z" fill="#e8c090" stroke="#5a2a1a" stroke-width="4"/>'
          f'<path d="M {px} {py} L {x0 + 60} {eav + 4} M {px} {py} L {px - 90} {eav + 6} M {px} {py} L {px + 90} {eav + 6} M {px} {py} L {x1 - 60} {eav + 4}" '
          f'stroke="#c8402a" stroke-width="10" opacity="0.6"/>'
          f'<path d="M {px - 120} {py + 140} C {px - 60} {py + 110}, {px + 40} {py + 120}, {px + 130} {py + 150} L {px + 230} {py + 250} '
          f'C {px + 120} {py + 220}, {px - 60} {py + 230}, {px - 220} {py + 260} Z" fill="#eef2fa" opacity="0.92"/>'
          f'<path d="M {x0 - 60} {eav + 4} C {x0 + 80} {eav - 30}, {x1 - 80} {eav - 30}, {x1 + 60} {eav + 4} L {x1 + 30} {eav + 16} L {x0 - 30} {eav + 16} Z" fill="#eef2fa" opacity="0.85"/>')
    sc = ""
    n = 14
    for k in range(n):
        a = x0 - 30 + (x1 - x0 + 60) * k / n; b = x0 - 30 + (x1 - x0 + 60) * (k + 1) / n
        sc += f'<path d="M {a:.0f} {eav + 12} L {b:.0f} {eav + 12} Q {(a + b) / 2:.0f} {eav + 66} {a:.0f} {eav + 12} Z" fill="{"#c8402a" if k % 2 else "#e0b040"}" stroke="#5a2a1a" stroke-width="2"/>'
    s += sc
    s += (f'<path d="M {px} {py} L {px} {py - 80}" stroke="#3a2a1a" stroke-width="6"/><circle cx="{px}" cy="{py - 84}" r="10" fill="#e0b85a"/>'
          f'<path d="M {px} {py - 78} C {px + 40} {py - 92}, {px + 80} {py - 64}, {px + 120} {py - 78} L {px + 110} {py - 54} C {px + 70} {py - 40}, {px + 40} {py - 66}, {px} {py - 54} Z" fill="#6ea8de"/>')
    # snow drifted at the foot, the rug, the brazier's stand, the glow on the snow
    s += f'<path d="M 0 {foot + 10} C 200 {foot - 20}, 880 {foot - 24}, {W} {foot + 6} L {W} {foot + 60} L 0 {foot + 60} Z" fill="#c4cee4"/>'
    s += (f'<path d="M 60 {TENT_FLOOR - 8} L 430 {TENT_FLOOR - 8} L 470 {TENT_FLOOR + 60} L 20 {TENT_FLOOR + 60} Z" fill="#8a1e22" stroke="#3a0a0a" stroke-width="3"/>'
          f'<path d="M 80 {TENT_FLOOR + 4} L 416 {TENT_FLOOR + 4} L 446 {TENT_FLOOR + 48} L 46 {TENT_FLOOR + 48} Z" fill="none" stroke="#e0b040" stroke-width="5"/>')
    bx, by = BRAZIER
    s += (f'<path d="M {bx - 50} {by + 8} L {bx - 70} {by + 90} M {bx + 50} {by + 8} L {bx + 70} {by + 90} M {bx} {by + 14} L {bx} {by + 96}" stroke="#2a1a12" stroke-width="9"/>'
          f'<path d="M {bx - 74} {by - 10} L {bx + 74} {by - 10} C {bx + 60} {by + 30}, {bx - 60} {by + 30}, {bx - 74} {by - 10} Z" fill="#6a4a2a" stroke="#1a100a" stroke-width="4"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#ntbraz)"/>'
    r = random.Random(9124)
    for k in range(16):
        x = r.uniform(-40, W + 40); y = r.uniform(foot + 80, H); sc_ = 0.6 + (y - foot) / 500
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{70 * sc_:.0f}" ry="{9 * sc_:.0f}" fill="#eef2fa" opacity="0.4"/>'
    return svg_render(s)


# ================================================================ part 10: Khosrow's tomb
TOMB_DOOR = (470, 610, 760, 1000)     # tomb(): the door in the portal (x0, x1, apex y, foot y); the tomb stands on the hill at foot y 1000
TOMB_PATH = [(-40, 1290), (90, 1230), (220, 1160), (330, 1100), (420, 1050), (500, 1012)]   # tomb(): the path up to the door
TOMB_CLOSE = (300, 780, 470, 1300)    # tomb_door(): the door's opening in the close (x0, x1, apex y, foot y); Shirin stands at feet y ~1320
TOMBPAL = {   # sky stops, the hill (top, bottom), the brick (lit, shade, line), the dome's tiles (lit, shade), the door's light
    "dusk": (SKY["dusk"], ("#b88a6a", "#6a4a3a"), ("#d4a47a", "#9a6e4e", "#6a4430"), ("#3a9aa6", "#1e5a66"), 0.0),
    "night": (SKY["night"], ("#3a3e58", "#1a1c2c"), ("#5a5870", "#3e3c52", "#26243a"), ("#2a5a6a", "#163440"), 1.0),
}


def tomb(pal="dusk"):
    """Khosrow's tomb on a low hill outside Mada'in: a square chamber of brick with a tall portal (the door TOMB_DOOR), a drum of turquoise
    tiles and a ribbed turquoise dome with a gold finial, dark cypresses at the sides, a path coming up from the lower left (TOMB_PATH);
    pal "dusk" (the sun gone down at the left) or "night" (stars, a thin warm light at the door's edges)"""
    sky, (hill_t, hill_b), (bl, bs, bline), (tl, ts), lit = TOMBPAL[pal]
    x0, x1, top, foot = TOMB_DOOR
    s = ("<defs>" + FILTERS + lg("tbsky", sky) + lg("tbhill", [(0, hill_t, 1), (1, hill_b, 1)])
         + lg("tbdome", [(0, tl, 1), (1, ts, 1)], vertical=False)
         + rg("tbsun", 120, 980, 640, [(0, "#ffd8a0", 0.7 if pal == "dusk" else 0.0), (0.4, "#f09a70", 0.25 if pal == "dusk" else 0.0), (1, "#000", 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#tbsky)"/><rect width="{W}" height="{H}" fill="url(#tbsun)"/>'
    if pal == "night":
        s += stars(10101, 140, 900)
        s += '<circle cx="860" cy="420" r="34" fill="#f4f0e0"/><circle cx="860" cy="420" r="120" fill="#dfe6ff" opacity="0.12" filter="url(#b20)"/>'
    else:
        s += clouds(W, 10102, [380, 470, 560], col="#e07e68", hi="#ffc48a", op=0.5)
    s += f'<path d="{ridge(W, 960, 70, 10103, rough=0.4)}" fill="{"#6a4a6a" if pal == "dusk" else "#1e2238"}" opacity="0.8"/>'
    s += f'<path d="M -40 1010 C 200 960, 860 950, 1120 1000 L 1120 {H} L -40 {H} Z" fill="url(#tbhill)"/>'
    # cypresses behind and beside the tomb
    for cx_, h_, sh in ((170, 520, 1.0), (260, 420, 0.9), (900, 540, 1.0), (810, 400, 0.9), (60, 360, 0.8), (1010, 380, 0.8)):
        s += zbg.cypress(cx_, 1010, h_, col="#1e2a22" if pal == "dusk" else "#10161a", dark="#121a14" if pal == "dusk" else "#080c10")
    # the chamber, the portal, the drum and the dome
    s += f'<rect x="330" y="640" width="420" height="{foot - 640}" fill="{bl}" stroke="{bline}" stroke-width="4"/>'
    s += f'<rect x="330" y="640" width="70" height="{foot - 640}" fill="{bs}" opacity="0.8"/>'
    for k in range(9):
        y = 670 + k * 38
        s += f'<path d="M 330 {y} L 750 {y}" stroke="{bline}" stroke-width="2" opacity="0.35"/>'
    s += f'<path d="M 380 640 L 380 560 L 700 560 L 700 640 Z" fill="{ts}" stroke="{bline}" stroke-width="3"/>'
    s += "".join(f'<path d="M {x} 600 l 12 -12 l 12 12 l -12 12 Z" fill="#e0b85a" opacity="0.8"/>' for x in range(392, 690, 34))
    s += (f'<path d="M 372 562 C 372 420, 450 312, 540 300 C 630 312, 708 420, 708 562 Z" fill="url(#tbdome)" stroke="{bline}" stroke-width="4"/>')
    for k in range(-3, 4):                                                # the dome's ribs
        s += f'<path d="M {540 + k * 46} 562 C {540 + k * 44} 430, {540 + k * 20} 330, 540 300" stroke="{ts}" stroke-width="5" fill="none" opacity="0.7"/>'
    s += '<path d="M 540 300 L 540 250" stroke="#c9a24a" stroke-width="7"/><circle cx="540" cy="242" r="11" fill="#e0b85a"/>'
    s += f'<path d="M 420 {foot} L 420 700 L 660 700 L 660 {foot} Z" fill="{bl}" stroke="{bline}" stroke-width="4"/>'
    s += f'<path d="M 432 {foot} L 432 712 L 648 712 L 648 {foot}" fill="none" stroke="{tl}" stroke-width="8"/>'
    door = f"M {x0} {foot} L {x0} {top + 90} Q {x0} {top + 10}, 540 {top} Q {x1} {top + 10}, {x1} {top + 90} L {x1} {foot} Z"
    s += f'<path d="{door}" fill="#3a2414" stroke="#140a06" stroke-width="4"/>'
    s += f'<path d="M 540 {top + 4} L 540 {foot}" stroke="#140a06" stroke-width="4"/>'
    for yy in (840, 920):
        s += f'<path d="M {x0 + 4} {yy} L {x1 - 4} {yy}" stroke="#1e1a1a" stroke-width="7"/>'
    if lit:
        s += (f'<path d="M 540 {top + 8} L 540 {foot - 2}" stroke="#ffc878" stroke-width="3" opacity="0.9"/>'
              f'<path d="M {x0 + 6} {foot - 2} L {x1 - 6} {foot - 2}" stroke="#ffc878" stroke-width="4" opacity="0.9"/>'
              f'<ellipse cx="540" cy="{foot + 6}" rx="90" ry="12" fill="#ffc878" opacity="0.35" filter="url(#b6)"/>')
    s += f'<path d="M 400 {foot} L 680 {foot} L 700 {foot + 22} L 380 {foot + 22} Z" fill="{bs}" stroke="{bline}" stroke-width="3"/>'
    # the path up the hill
    pts = TOMB_PATH
    left = [(x - 70 * (1 - i / (len(pts) - 1)) - 18, y) for i, (x, y) in enumerate(pts)]
    right = [(x + 70 * (1 - i / (len(pts) - 1)) + 18, y + 10) for i, (x, y) in enumerate(pts)]
    s += ('<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in left + right[::-1]) + f' Z" fill="{"#d8b88e" if pal == "dusk" else "#5a5a74"}" opacity="0.85"/>')
    r = random.Random(10104)
    for _ in range(40):
        x = r.uniform(0, W); y = r.uniform(1030, H); sc = 0.5 + (y - 1000) / 700
        s += f'<path d="M {x:.0f} {y:.0f} l {-8 * sc:.0f} {-16 * sc:.0f} M {x:.0f} {y:.0f} l {6 * sc:.0f} {-18 * sc:.0f}" stroke="{"#7a6a3a" if pal == "dusk" else "#2a2c40"}" stroke-width="3" opacity="0.6"/>'
    return svg_render(s)


def tomb_door():
    """the tomb's portal close at dusk: the brick face with its turquoise frame, the door's opening (TOMB_CLOSE) onto the dark chamber with a
    faint lamp far inside, a stone threshold; the door's leaves are drawn by the scenes (tomb_doors)"""
    x0, x1, top, foot = TOMB_CLOSE
    s = ("<defs>" + FILTERS + lg("tdw", [(0, "#d0a078", 1), (1, "#a87a56", 1)]) + lg("tdin", [(0, "#140c0a", 1), (1, "#2a1a14", 1)])
         + rg("tdlamp", 540, 1060, 260, [(0, "#ffc070", 0.35), (0.5, "#a05a2a", 0.1), (1, "#000", 0)])
         + rg("tdsun", 0, 900, 900, [(0, "#ffd8a0", 0.35), (1, "#000", 0)]) + "</defs>")
    s += f'<rect width="{W}" height="{H}" fill="url(#tdw)"/>'
    for k in range(40):
        y = 60 + k * 44
        s += f'<path d="M 0 {y} L {W} {y}" stroke="#8a5e40" stroke-width="2" opacity="0.35"/>'
        for x in range((k % 2) * 45, W, 90):
            s += f'<path d="M {x} {y} L {x} {y + 44}" stroke="#8a5e40" stroke-width="1.6" opacity="0.25"/>'
    s += f'<rect x="{x0 - 110}" y="{top - 150}" width="{x1 - x0 + 220}" height="{foot - top + 150}" fill="none" stroke="#2a7a86" stroke-width="40"/>'
    s += f'<rect x="{x0 - 110}" y="{top - 150}" width="{x1 - x0 + 220}" height="{foot - top + 150}" fill="none" stroke="#e8dcc0" stroke-width="4" stroke-dasharray="14 10" opacity="0.7"/>'
    door = f"M {x0} {foot} L {x0} {top + 200} Q {x0} {top + 30}, 540 {top} Q {x1} {top + 30}, {x1} {top + 200} L {x1} {foot} Z"
    s += f'<path d="{door}" fill="url(#tdin)" stroke="#5a3a24" stroke-width="6"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#tdlamp)"/>'
    s += ('<path d="M 528 1080 C 520 1060, 530 1040, 540 1026 C 550 1040, 560 1060, 552 1080 Z" fill="#ffcf6a" opacity="0.7"/>'
          '<path d="M 500 1090 L 580 1090 L 570 1110 L 510 1110 Z" fill="#3a2a1a" opacity="0.8"/>')
    s += (f'<path d="M {x0 - 40} {foot} L {x1 + 40} {foot} L {x1 + 70} {foot + 40} L {x0 - 70} {foot + 40} Z" fill="#b08a66" stroke="#6a4a34" stroke-width="3"/>'
          f'<rect x="0" y="{foot + 40}" width="{W}" height="{H - foot - 40}" fill="#9a7a5a"/>'
          f'<rect x="0" y="{foot + 40}" width="{W}" height="{H - foot - 40}" fill="#2a1a22" opacity="0.35"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#tdsun)"/>'
    return svg_render(s)


def tomb_doors(k=1.0):
    """the tomb's two leaves of dark wood with bronze studs, k 0 open against the jambs .. 1 shut (svg for the mid layer of tomb_door())"""
    x0, x1, top, foot = TOMB_CLOSE
    cx, half = (x0 + x1) / 2, (x1 - x0) / 2
    o = ""
    for sd in (-1, 1):
        w = half * max(0.03, k)
        xa = cx + sd * half
        xb = xa - sd * w
        lo, hi = min(xa, xb), max(xa, xb)

        def arch_y(x):
            u = abs(x - cx) / half
            return top + 200 * (u ** 1.8)
        pts = [(lo, foot), (lo, arch_y(lo)), (hi, arch_y(hi)), (hi, foot)]
        o += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ' Z" fill="#3e2616" stroke="#140a06" stroke-width="4"/>'
        for yy in (760, 960, 1160):
            o += f'<path d="M {lo + 3:.1f} {yy} L {hi - 3:.1f} {yy}" stroke="#7a5a2a" stroke-width="9"/>'
            nst = max(1, int((hi - lo) / 40))
            for j in range(nst):
                xx = lo + (hi - lo) * (j + 0.5) / nst
                o += f'<circle cx="{xx:.1f}" cy="{yy}" r="6" fill="#c89a4a" stroke="#3a2410" stroke-width="1.5"/>'
    return o
