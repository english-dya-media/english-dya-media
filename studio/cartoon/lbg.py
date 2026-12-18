"""Painted backgrounds of Leyli & Majnun (SVG -> PNG; cache them with bgs.cached("ly_<name>", lbg.<name>)).
Part 1: the open desert at dusk with its dunes (dunes), a close view of the sand where Majnun writes (sand_close), the camp of the Banu
Amir among its palms (camp), the front of the chief's big black tent (chief_tent), the tent school under its awning (school) and the
inside of Leyli's family tent at night (tent_night). Part 2: Leyli's father's tent (leyli_tent), the Kaaba (kaaba, kaaba_close).
Part 3: the open sand plain of the battles (plain, with Leyli's tribe's tents far away when tents=True). Part 4: the wedding at
night (wedding) and inside Ibn Salam's great tent (rich_tent). Part 5: the father's grave (grave_close, grave_mound).
Part 6: the palm grove by Leyli's tents, her garden and the place of the meeting (grove), a rug seen from close above (rug_close).
Part 7: the grove in autumn (grove("autumn"): a pomegranate tree AUTUMN_TREE, fallen leaves, old fronds hanging dry: date_palm(dry=n)),
Leyli's tent by day (rich_tent("day")) or with its lantern drawn by the scenes (rich_tent("night", None)), the desert at night with the
moon where you want it (dunes("night", sun=(x, y)))."""
import math, random
from film import svg_render, W, H
from bgs import FILTERS, lg, rg, ridge, clouds, stars
from abg import _dune_row
from zbg import palm as palm_silhouette

SKY = {
    "dawn": [(0, "#4a5a96", 1), (0.28, "#b48aa8", 1), (0.44, "#f4b08c", 1), (0.53, "#ffe0b0", 1)],
    "day": [(0, "#3c78b8", 1), (0.32, "#8ebedc", 1), (0.5, "#efe8cc", 1)],
    "dusk": [(0, "#2a2c64", 1), (0.26, "#7a4e84", 1), (0.42, "#e8806a", 1), (0.52, "#ffc27e", 1)],
    "night": [(0, "#05070f", 1), (0.35, "#111a3c", 1), (0.52, "#2a3460", 1)],
    "autumn": [(0, "#56688a", 1), (0.3, "#a49ea4", 1), (0.45, "#e2c49a", 1), (0.53, "#f0d6aa", 1)],    # part 7: a hazy autumn afternoon
}
SAND = {   # (lit, shade) of the near dunes, far to near
    "dawn": [("#e8c0a0", "#b88a86"), ("#e6b48e", "#ae7e74"), ("#e0a67c", "#a06c60"), ("#d8986a", "#8e5a4e")],
    "day": [("#ecd2a0", "#cfa878"), ("#e8c48a", "#c49660"), ("#e2b474", "#b4824e"), ("#dca462", "#a87040")],
    "dusk": [("#e8a874", "#9a6a6a"), ("#e09a62", "#8a5a5a"), ("#d68a52", "#7a4a4c"), ("#c87a46", "#6a3e40")],
    "night": [("#5a5a7a", "#3a3a58"), ("#52526e", "#32324e"), ("#4a4a64", "#2c2c44"), ("#42425a", "#26263a")],
    "autumn": [("#e0c294", "#a88c74"), ("#dab688", "#a08068"), ("#d4aa7c", "#96745e"), ("#cc9e70", "#8a6852")],
}
SUNPOS = {"dawn": (860, 1000), "day": (880, 380), "dusk": (210, 960), "night": (820, 300), "autumn": (230, 880)}
TENT = ("#2a2422", "#3c3430", "#16110f")        # goat-hair cloth: body, woven stripe, shadow
GROUND_Y = {"camp": 1180, "chief_tent": 1330, "school": 1000, "tent_night": 1300, "dunes": 1180}


def _sky(pal, sid="sky", pos=None):
    sx, sy = pos or SUNPOS[pal]
    s = lg(sid, SKY[pal])
    glow = {"dawn": "#ffd6a0", "day": "#fff8e0", "dusk": "#ffb070", "night": "#c8d4ff", "autumn": "#ffdcaa"}[pal]
    s += rg(sid + "g", sx, sy, 760 if pal != "night" else 300, [(0, glow, 0.85 if pal != "night" else 0.5), (0.2, glow, 0.35), (1, glow, 0)])
    return s


def _sky_draw(pal, sid="sky", sun=True, pos=None):
    sx, sy = pos or SUNPOS[pal]
    s = f'<rect width="{W}" height="{H}" fill="url(#{sid})"/><rect width="{W}" height="{H}" fill="url(#{sid}g)"/>'
    if pal == "night":
        s += stars(4101, 260, 1000) + f'<circle cx="{sx}" cy="{sy}" r="34" fill="#f4f0e0"/><circle cx="{sx + 12}" cy="{sy - 8}" r="30" fill="#2a3460" opacity="0.0"/>'
    elif sun:
        r = {"dawn": 70, "day": 44, "dusk": 80, "autumn": 60}[pal]
        col = {"dawn": "#fff0c8", "day": "#fffdf2", "dusk": "#ffe6b0", "autumn": "#fff2d4"}[pal]
        s += f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="{col}" opacity="0.95"/>'
    if pal in ("dawn", "dusk"):
        s += clouds(W, 4102, [420, 560, 700], col="#ffb090" if pal == "dawn" else "#f08870", hi="#ffe0b8", op=0.45)
    elif pal == "day":
        s += clouds(W, 4103, [260, 420], col="#ffffff", hi="#ffffff", op=0.3)
    elif pal == "autumn":
        s += clouds(W, 4104, [330, 470, 620], col="#c8b4ac", hi="#f4e2cc", op=0.5)
    return s


def date_palm(x, y, h, lean=0.0, seed=0, trunk=("#7a5a3a", "#5a3e26", "#a08058"), leaf=("#3e5a2a", "#2a4220", "#6a8a42"), n=11, sway=0.0,
              dry=0):
    """a date palm with a ringed trunk and a crown of feathered fronds; base of the trunk at (x, y); dry: old brown fronds hanging down
    under the crown (autumn, part 7)"""
    r = random.Random(seed)
    tx, ty = x + lean * h, y - h
    o = ""
    # trunk: a tapering curved band, with leaf-base scars as chevrons
    pts_l, pts_r = [], []
    for k in range(13):
        u = k / 12
        cx = x + lean * h * (u ** 1.4); cy = y - h * u
        w = (h * 0.045) * (1.15 - 0.45 * u)
        pts_l.append((cx - w, cy)); pts_r.append((cx + w, cy))
    d = "M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in pts_l + pts_r[::-1]) + " Z"
    o += f'<path d="{d}" fill="{trunk[0]}" stroke="#1b0f0a" stroke-width="2.5"/>'
    o += f'<path d="M ' + " L ".join(f"{a + (b2 - a) * 0.65:.1f} {bb:.1f}" for (a, bb), (b2, _) in zip(pts_l, pts_r)) + f'" stroke="{trunk[1]}" stroke-width="{h * 0.03:.1f}" fill="none" opacity="0.5"/>'
    for k in range(1, 22):
        u = k / 22
        cx = x + lean * h * (u ** 1.4); cy = y - h * u
        w = (h * 0.045) * (1.15 - 0.45 * u)
        o += (f'<path d="M {cx - w:.1f} {cy:.1f} L {cx:.1f} {cy + w * 0.55:.1f} L {cx + w:.1f} {cy:.1f}" stroke="{trunk[1]}" stroke-width="{max(1.5, h * 0.008):.1f}" fill="none"/>'
              f'<path d="M {cx - w * 0.8:.1f} {cy - 3:.1f} L {cx:.1f} {cy + w * 0.4 - 3:.1f}" stroke="{trunk[2]}" stroke-width="{max(1, h * 0.005):.1f}" fill="none" opacity="0.6"/>')
    # fronds: back ones darker, front ones lighter
    fr = h * 0.42
    fronds = []
    for k in range(n):
        a = math.radians(-180 + (k + 0.5) * (180 / n) + r.uniform(-8, 8))
        droop = 0.35 + 0.45 * abs(math.cos(a))
        L = fr * r.uniform(0.85, 1.1)
        ex = tx + math.cos(a) * L + sway * 10 * math.cos(a)
        ey = ty + math.sin(a) * L * 0.55 + L * droop * 0.55
        cx_, cy_ = tx + math.cos(a) * L * 0.55, ty + math.sin(a) * L * 0.6 - L * 0.12
        fronds.append((abs(math.cos(a)), ex, ey, cx_, cy_, L))
    for back in (True, False):
        for k, (cosa, ex, ey, cx_, cy_, L) in enumerate(fronds):
            if (k % 2 == 0) != back:
                continue
            col = leaf[1] if back else leaf[0]
            o += f'<path d="M {tx:.1f} {ty:.1f} Q {cx_:.1f} {cy_:.1f} {ex:.1f} {ey:.1f}" stroke="{col}" stroke-width="{max(2, h * 0.012):.1f}" fill="none"/>'
            for j in range(1, 14):          # leaflets hanging from the rachis
                u = j / 14
                px = (1 - u) ** 2 * tx + 2 * (1 - u) * u * cx_ + u * u * ex
                py = (1 - u) ** 2 * ty + 2 * (1 - u) * u * cy_ + u * u * ey
                ll = L * 0.22 * math.sin(math.pi * (0.15 + 0.85 * u))
                for sd in (-1, 1):
                    o += (f'<path d="M {px:.1f} {py:.1f} q {sd * ll * 0.35:.1f} {ll * 0.3:.1f} {sd * ll * 0.25:.1f} {ll * 0.9:.1f}" '
                          f'stroke="{col}" stroke-width="{max(1.6, h * 0.007):.1f}" fill="none" stroke-linecap="round"/>')
            if not back:
                o += f'<path d="M {tx:.1f} {ty:.1f} Q {cx_:.1f} {cy_ - 3:.1f} {ex:.1f} {ey - 3:.1f}" stroke="{leaf[2]}" stroke-width="{max(1, h * 0.004):.1f}" fill="none" opacity="0.8"/>'
    if dry:                          # old fronds, dry and brown, hanging down against the trunk
        rd = random.Random(seed + 991)
        for k in range(dry):
            sd = -1 if k % 2 == 0 else 1
            L = fr * rd.uniform(0.6, 0.8)
            ex, ey = tx + sd * L * rd.uniform(0.18, 0.3), ty + L * 0.85
            cx_, cy_ = tx + sd * L * 0.32, ty + L * 0.2
            col = rd.choice(("#8a6a3a", "#7a5a30", "#9a7a46"))
            o += f'<path d="M {tx:.1f} {ty:.1f} Q {cx_:.1f} {cy_:.1f} {ex:.1f} {ey:.1f}" stroke="{col}" stroke-width="{max(2, h * 0.01):.1f}" fill="none"/>'
            for j in range(1, 12):
                u = j / 12
                px = (1 - u) ** 2 * tx + 2 * (1 - u) * u * cx_ + u * u * ex
                py = (1 - u) ** 2 * ty + 2 * (1 - u) * u * cy_ + u * u * ey
                ll = L * 0.16 * math.sin(math.pi * (0.2 + 0.8 * u))
                for s2 in (-1, 1):
                    o += (f'<path d="M {px:.1f} {py:.1f} q {s2 * ll * 0.25:.1f} {ll * 0.4:.1f} {s2 * ll * 0.1:.1f} {ll:.1f}" '
                          f'stroke="{col}" stroke-width="{max(1.4, h * 0.006):.1f}" fill="none" stroke-linecap="round" opacity="0.9"/>')
    # dates under the crown
    for k in range(3):
        dx = (k - 1) * h * 0.04
        o += f'<ellipse cx="{tx + dx:.1f}" cy="{ty + h * 0.05:.1f}" rx="{h * 0.022:.1f}" ry="{h * 0.035:.1f}" fill="#a85a1a" stroke="#1b0f0a" stroke-width="1.5"/>'
    return o


def black_tent(x0, x1, y, h, depth=90, open_front=True, lit=False, poles=3, rugs=True, back_pat=True, light=None, curtain=("#5a1a14", "#e8dcc8", "#1a1210")):
    """a long Bedouin tent of black goat hair seen from the front: the roof sags between its poles, the front is raised on poles
    (open: the inside shows a woven back curtain, rugs and cushions), the ends slope to the ground, guy ropes run out to stakes.
    Base (ground) at y from x0 to x1; the front edge is h above the ground."""
    body, stripe, dark = TENT
    w = x1 - x0
    top = y - h
    o = ""
    # guy ropes behind/at the sides
    for k in range(poles + 2):
        px = x0 + w * k / (poles + 1)
        sd = -1 if k <= (poles + 1) / 2 else 1
        o += f'<path d="M {px:.0f} {top + 6:.0f} L {px + sd * w * 0.12:.0f} {y + 26:.0f}" stroke="#4a3a2a" stroke-width="2.4" opacity="0.8"/>'
    # roof surface (seen a little from above) and its sagging front edge
    xs = [x0 + w * k / (poles + 1) for k in range(poles + 2)]
    edge = [(x0 - 30, top + 40)]
    for i, px in enumerate(xs):
        edge.append((px, top - (6 if 0 < i < len(xs) - 1 else -10)))
        if i < len(xs) - 1:
            edge.append(((px + xs[i + 1]) / 2, top + 16))
    edge.append((x1 + 30, top + 40))
    roof_back = [(x1 + 10, top - depth * 0.45), (x0 - 10, top - depth * 0.45)]
    d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in edge + roof_back) + " Z"
    o += f'<path d="{d}" fill="{body}" stroke="#0e0a08" stroke-width="3"/>'
    for k in range(1, 5):            # woven strips along the roof
        yy = top - depth * 0.45 + k * (depth * 0.45 + 10) / 5
        o += f'<path d="M {x0 - 10 + k * 4:.0f} {yy:.0f} L {x1 + 10 - k * 4:.0f} {yy:.0f}" stroke="{stripe}" stroke-width="5" opacity="0.7"/>'
    # the open front: inside
    inner_top = top + 18
    if open_front:
        o += f'<path d="M {x0 + 10:.0f} {inner_top:.0f} L {x1 - 10:.0f} {inner_top:.0f} L {x1 - 30:.0f} {y:.0f} L {x0 + 30:.0f} {y:.0f} Z" fill="{dark}"/>'
        if back_pat:                 # the woven back curtain (sahah): bands of red, white and black triangles
            by0, by1 = inner_top + (y - inner_top) * 0.18, inner_top + (y - inner_top) * 0.5
            o += f'<rect x="{x0 + 24:.0f}" y="{by0:.0f}" width="{w - 48:.0f}" height="{by1 - by0:.0f}" fill="{curtain[0]}" opacity="0.85"/>'
            step = 26
            for k in range(int((w - 48) / step)):
                xx = x0 + 24 + k * step
                o += (f'<path d="M {xx:.0f} {by0 + 6:.0f} l {step / 2:.0f} {(by1 - by0) * 0.4:.0f} l {step / 2:.0f} {-(by1 - by0) * 0.4:.0f} Z" fill="{curtain[1]}" opacity="0.8"/>'
                      f'<path d="M {xx:.0f} {by1 - 6:.0f} l {step / 2:.0f} {-(by1 - by0) * 0.35:.0f} l {step / 2:.0f} {(by1 - by0) * 0.35:.0f} Z" fill="{curtain[2]}" opacity="0.8"/>')
            o += f'<path d="M {x0 + 24:.0f} {by0:.0f} L {x1 - 24:.0f} {by0:.0f} M {x0 + 24:.0f} {by1:.0f} L {x1 - 24:.0f} {by1:.0f}" stroke="#c9a24a" stroke-width="3" opacity="0.7"/>'
        if rugs:
            ry = y - (y - inner_top) * 0.16
            o += (f'<path d="M {x0 + 40:.0f} {y - 2:.0f} L {x0 + 70:.0f} {ry:.0f} L {x1 - 70:.0f} {ry:.0f} L {x1 - 40:.0f} {y - 2:.0f} Z" fill="#8a2420" stroke="#2a0e0a" stroke-width="2"/>'
                  f'<path d="M {x0 + 60:.0f} {y - 8:.0f} L {x0 + 82:.0f} {ry + 6:.0f} L {x1 - 82:.0f} {ry + 6:.0f} L {x1 - 60:.0f} {y - 8:.0f} Z" fill="none" stroke="#e0b060" stroke-width="2.5" opacity="0.8"/>')
            for k in range(4):           # cushions along the back
                cx = x0 + 90 + k * (w - 180) / 3
                o += f'<ellipse cx="{cx:.0f}" cy="{ry - 14:.0f}" rx="{w * 0.06:.0f}" ry="{(y - inner_top) * 0.09:.0f}" fill="{["#6a2a5a", "#2a4a7a", "#a8642a", "#3a6a4a"][k % 4]}" stroke="#140a08" stroke-width="2"/>'
        if lit:
            o += f'<path d="M {x0 + 10:.0f} {inner_top:.0f} L {x1 - 10:.0f} {inner_top:.0f} L {x1 - 30:.0f} {y:.0f} L {x0 + 30:.0f} {y:.0f} Z" fill="#ffb060" opacity="0.28"/>'
    else:
        o += f'<path d="M {x0 + 10:.0f} {inner_top:.0f} L {x1 - 10:.0f} {inner_top:.0f} L {x1 - 20:.0f} {y:.0f} L {x0 + 20:.0f} {y:.0f} Z" fill="{body}" stroke="#0e0a08" stroke-width="2"/>'
        for k in range(1, 6):
            yy = inner_top + k * (y - inner_top) / 6
            o += f'<path d="M {x0 + 14:.0f} {yy:.0f} L {x1 - 14:.0f} {yy:.0f}" stroke="{stripe}" stroke-width="4" opacity="0.6"/>'
    # sloping ends
    o += (f'<path d="M {x0 - 30:.0f} {top + 40:.0f} L {x0 + 10:.0f} {inner_top:.0f} L {x0 + 30:.0f} {y:.0f} L {x0 - 70:.0f} {y:.0f} Z" fill="{body}" stroke="#0e0a08" stroke-width="2.5"/>'
          f'<path d="M {x1 + 30:.0f} {top + 40:.0f} L {x1 - 10:.0f} {inner_top:.0f} L {x1 - 30:.0f} {y:.0f} L {x1 + 70:.0f} {y:.0f} Z" fill="{body}" stroke="#0e0a08" stroke-width="2.5"/>'
          f'<path d="M {x1 + 30:.0f} {top + 40:.0f} L {x1 - 10:.0f} {inner_top:.0f} L {x1 - 30:.0f} {y:.0f} L {x1 + 70:.0f} {y:.0f} Z" fill="#000" opacity="0.25"/>')
    # poles at the front
    for i, px in enumerate(xs[1:-1]):
        o += f'<path d="M {px:.0f} {top - 4:.0f} L {px:.0f} {y:.0f}" stroke="#5a3a1e" stroke-width="7"/><path d="M {px:.0f} {top - 4:.0f} L {px:.0f} {y:.0f}" stroke="#1b0f0a" stroke-width="1.5" fill="none"/>'
    if light:                         # a light colour along the front edge (sunrise, sunset)
        o += f'<path d="M ' + " L ".join(f"{a:.0f} {b - 2:.0f}" for a, b in edge) + f'" stroke="{light}" stroke-width="4" fill="none" opacity="0.7"/>'
    # shadow on the ground in front
    o += f'<ellipse cx="{(x0 + x1) / 2:.0f}" cy="{y + 8:.0f}" rx="{w * 0.56:.0f}" ry="{h * 0.08:.0f}" fill="#000" opacity="0.18"/>'
    return o


def _ground(y0, pal, seed, tufts=True):
    """the sandy ground of the camp from y0 down, with footprints, pebbles and a few dry tufts"""
    r = random.Random(seed)
    lit, shade = {"dawn": ("#dcae8a", "#b07e6a"), "day": ("#e2c08e", "#c09a6a"), "dusk": ("#d49468", "#9a6250"),
                  "night": ("#4a4660", "#302c44")}[pal]
    s = f'<rect x="0" y="{y0}" width="{W}" height="{H - y0}" fill="url(#gr{seed})"/>'
    defs = lg(f"gr{seed}", [(0, lit, 1), (1, shade, 1)])
    for k in range(70):
        x = r.uniform(-20, W); y = r.uniform(y0 + 10, H)
        s += f'<path d="M {x:.0f} {y:.0f} q {14 + (y - y0) * 0.03:.0f} -4 {30 + (y - y0) * 0.06:.0f} 0" stroke="#fff0d0" stroke-width="{1.4 + (y - y0) * 0.002:.1f}" fill="none" opacity="0.3"/>'
    for k in range(40):
        x = r.uniform(0, W); y = r.uniform(y0 + 20, H); rr = 2 + (y - y0) * 0.006
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.1f}" ry="{rr * 0.6:.1f}" fill="#7a5a3a" opacity="0.45"/>'
    if tufts:
        for k in range(14):
            x = r.uniform(0, W); y = r.uniform(y0 + 30, H - 40); sc = 0.6 + (y - y0) / 600
            for j in range(5):
                s += (f'<path d="M {x:.0f} {y:.0f} q {r.uniform(-8, 8) * sc:.0f} {-r.uniform(10, 18) * sc:.0f} {r.uniform(-20, 20) * sc:.0f} {-r.uniform(18, 34) * sc:.0f}" '
                      f'stroke="#8a7a3a" stroke-width="{2 * sc:.1f}" fill="none" opacity="0.8"/>')
    return defs, s


# ------------------------------------------------------------------ the open desert (hook; Qays walks into it)
DUNE_TOP = 1180          # the near flat sand where Majnun sits in dunes(): people at y 1250-1500


def dunes(pal="dusk", sun=None):
    """the open desert: a wide sky, far dunes on a low horizon (y 900), a broad near dune whose flat top runs across the frame from
    y 1180; the sun low at the left (dusk) or right (dawn); sun=(x, y) puts the sun (or the moon at night) elsewhere"""
    s = "<defs>" + FILTERS + _sky(pal, pos=sun) + lg("nd", [(0, SAND[pal][3][0], 1), (1, SAND[pal][3][1], 1)]) + "</defs>"
    s += _sky_draw(pal, pos=sun)
    s += f'<path d="{ridge(W, 920, 50, 4111, rough=0.3)}" fill="{SAND[pal][0][1]}" opacity="0.8"/>'
    s += f'<rect x="0" y="880" width="{W}" height="60" fill="#fff0d8" opacity="0.25" filter="url(#b20)"/>'
    for i, (base, amp) in enumerate(((930, 40), (990, 70), (1080, 100))):
        lit, shade = SAND[pal][i]
        s += _dune_row(4120 + i, base, amp, 380 * (1 + i * 0.3), 720 * (1 + i * 0.3), lit, shade, crest="#fff0d8")
    # the near dune: a broad smooth surface with ripples
    s += (f'<path d="M -40 {DUNE_TOP + 20} C 200 {DUNE_TOP - 30}, 600 {DUNE_TOP - 40}, 1120 {DUNE_TOP + 10} L 1120 {H} L -40 {H} Z" fill="url(#nd)"/>'
          f'<path d="M -40 {DUNE_TOP + 20} C 200 {DUNE_TOP - 30}, 600 {DUNE_TOP - 40}, 1120 {DUNE_TOP + 10}" stroke="#fff0d0" stroke-width="4" fill="none" opacity="0.6"/>')
    r = random.Random(4130)
    for k in range(60):
        y = r.uniform(DUNE_TOP + 20, H); x = r.uniform(-60, W)
        L = 40 + (y - DUNE_TOP) * 0.25
        s += f'<path d="M {x:.0f} {y:.0f} q {L * 0.5:.0f} {-6 - (y - DUNE_TOP) * 0.01:.0f} {L:.0f} 0" stroke="#fff0d0" stroke-width="{1.5 + (y - DUNE_TOP) * 0.003:.1f}" fill="none" opacity="0.35"/>'
        s += f'<path d="M {x + 4:.0f} {y + 4:.0f} q {L * 0.5:.0f} {-6 - (y - DUNE_TOP) * 0.01:.0f} {L:.0f} 0" stroke="{SAND[pal][3][1]}" stroke-width="{1.5 + (y - DUNE_TOP) * 0.003:.1f}" fill="none" opacity="0.35"/>'
    if pal in ("dusk", "dawn"):     # long low light
        sx, sy = SUNPOS[pal]
        s += f'<rect x="0" y="{DUNE_TOP - 60}" width="{W}" height="200" fill="#ffd0a0" opacity="0.12" filter="url(#b40)"/>'
    elif pal == "night":            # moonlight on the crests
        s += f'<rect x="0" y="{DUNE_TOP - 60}" width="{W}" height="200" fill="#a8b8ff" opacity="0.08" filter="url(#b40)"/>'
    return svg_render(s)


def sand_close(pal="dusk"):
    """the sand seen from close above, in low warm light: wind ripples, a few pebbles; Majnun writes in the middle (y 600-1000)"""
    r = random.Random(4140)
    lit, shade = {"dusk": ("#e8a26a", "#a8664a"), "day": ("#e8c48a", "#b48a5a"), "night": ("#8e8eac", "#4a4a68")}[pal]
    crest, trough = ("#d8e0ff", "#1e1e38") if pal == "night" else ("#ffe8c4", "#8a4a32")     # night (part 8): moonlit sand
    pebbles = ("#3a3a56", "#6a6a8a", "#b8bcd8") if pal == "night" else ("#7a4a32", "#c88a5a", "#f4d0a0")
    s = "<defs>" + FILTERS + rg("sc", 760, 300, 1700, [(0, lit, 1), (1, shade, 1)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#sc)"/>'
    for k in range(46):           # ripples: long soft ridges across the frame, a light crest and a shaded trough
        y = -40 + k * 44 + r.uniform(-8, 8)
        pts = [(x, y + 16 * math.sin(x / 140 + k * 0.7) + 6 * math.sin(x / 47 + k)) for x in range(-40, W + 80, 40)]
        d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts)
        s += (f'<path d="{d}" stroke="{crest}" stroke-width="5" fill="none" opacity="0.45" filter="url(#b3)"/>'
              f'<path d="{d}" stroke="{trough}" stroke-width="7" fill="none" opacity="0.25" transform="translate(0,9)" filter="url(#b3)"/>')
    for k in range(90):
        x, y = r.uniform(0, W), r.uniform(0, H); rr = r.uniform(2, 7)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.1f}" ry="{rr * 0.7:.1f}" fill="{r.choice(pebbles)}" opacity="{r.uniform(0.3, 0.7):.2f}"/>'
    s += f'<rect width="{W}" height="{H}" fill="#3a1a2a" opacity="0.0"/>'
    return svg_render(s)


# ------------------------------------------------------------------ the camp of the Banu Amir
def camp(pal="dawn"):
    """the camp among palms: far dunes and palm groves on the horizon (y 1000), black tents in two rows, the chief's long tent at the left
    (x 40-640, ground y 1180), a small fire ring at (820, 1300); people at y 1250-1800"""
    s = "<defs>" + FILTERS + _sky(pal)
    gdefs, gs = _ground(GROUND_Y["camp"] - 60, pal, 4150)
    s += gdefs + "</defs>"
    s += _sky_draw(pal)
    for i, (base, amp) in enumerate(((990, 50), (1040, 60))):
        lit, shade = SAND[pal][i]
        s += _dune_row(4160 + i, base, amp, 420, 760, lit, shade, crest="#fff0d8")
    hz = {"dawn": "#3a3a4a", "day": "#3a5a3a", "dusk": "#2a2a3a", "night": "#10121c"}[pal]
    r = random.Random(4170)
    for k in range(16):            # the far palm grove
        x = r.uniform(-40, W + 40); hh = r.uniform(110, 190)
        s += palm_silhouette(x, 1100 + r.uniform(-10, 10), hh, col=hz, lean=r.uniform(-0.12, 0.12), n=8)
    s += gs
    light = {"dawn": "#ffb88a", "day": None, "dusk": "#ffa070", "night": None}[pal]
    # far tents (right), middle tents, then the chief's tent (left, nearest)
    s += black_tent(700, 980, 1120, 80, depth=40, poles=2, rugs=False, back_pat=False, light=light)
    s += black_tent(560, 700, 1105, 60, depth=30, poles=1, open_front=False, light=light)
    s += date_palm(1010, 1160, 330, lean=-0.06, seed=4171)
    s += black_tent(690, 1060, 1215, 130, depth=60, poles=2, light=light)
    s += date_palm(660, 1230, 420, lean=0.05, seed=4172)
    s += black_tent(40, 600, GROUND_Y["camp"], 200, depth=80, poles=3, light=light)
    # the fire ring
    s += ''.join(f'<ellipse cx="{820 + 46 * math.cos(a):.0f}" cy="{1310 + 16 * math.sin(a):.0f}" rx="14" ry="9" fill="#6a5a4a" stroke="#2a1a10" stroke-width="2"/>'
                 for a in [k * math.pi / 5 for k in range(10)])
    s += '<ellipse cx="820" cy="1310" rx="36" ry="10" fill="#2a1a12"/>'
    # a near palm at the left edge
    s += date_palm(-30, 1900, 1100, lean=0.08, seed=4173)
    if pal == "dusk":
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.12"/>'
    return svg_render(s)


def chief_tent(pal="dawn"):
    """close to the front of the chief's tent: the open front from x 40 to 1040 (ground y 1330), cushions and rugs inside, a palm at the
    right; people stand in front of it at y 1450-1700 (feet)"""
    s = "<defs>" + FILTERS + _sky(pal)
    gdefs, gs = _ground(GROUND_Y["chief_tent"] - 80, pal, 4180)
    s += gdefs + "</defs>"
    s += _sky_draw(pal)
    lit, shade = SAND[pal][1]
    s += _dune_row(4181, 1080, 70, 420, 760, lit, shade, crest="#fff0d8")
    hz = {"dawn": "#3a3a4a", "day": "#3a5a3a", "dusk": "#2a2a3a", "night": "#10121c"}[pal]
    r = random.Random(4182)
    for k in range(8):
        x = r.uniform(-40, W + 40)
        s += palm_silhouette(x, 1170, r.uniform(160, 240), col=hz, lean=r.uniform(-0.1, 0.1), n=8)
    s += gs
    light = {"dawn": "#ffb88a", "day": None, "dusk": "#ffa070", "night": None}[pal]
    s += black_tent(40, 1040, GROUND_Y["chief_tent"], 470, depth=120, poles=3, light=light)
    s += date_palm(1010, 1500, 1120, lean=-0.05, seed=4183)
    # a saddle and a water skin by the tent
    s += ('<path d="M 120 1350 C 140 1310, 220 1306, 240 1350 Z" fill="#6a3a1a" stroke="#1b0f0a" stroke-width="3"/>'
          '<path d="M 130 1342 L 230 1342" stroke="#c9a24a" stroke-width="5"/>'
          '<ellipse cx="900" cy="1340" rx="44" ry="26" fill="#5a3a22" stroke="#1b0f0a" stroke-width="3"/><path d="M 930 1326 l 26 -22" stroke="#1b0f0a" stroke-width="6"/>')
    return svg_render(s)


# ------------------------------------------------------------------ the tent school
SCHOOL_RUG = 1000        # the top of the rug in school(): children sit on it at y 1080-1250 (seat), so their faces stay above y 1000
BOARD = (80, 520, 300, 780)      # the teacher's writing board in school(): x0, y0, x1, y1; alif, ba, ta on it at y 600-700


def school(pal="day"):
    """the school: inside a big open awning of black goat hair (its underside and three poles above, y 0-330), the bright desert and
    palms beyond the open sides (y 330-1000), a long red rug on the sand from SCHOOL_RUG; the writing board on a stand at the left"""
    s = "<defs>" + FILTERS + _sky(pal) + lg("aw", [(0, "#1a1512", 1), (1, "#3a302a", 1)])
    gdefs, gs = _ground(900, pal, 4190, tufts=False)
    s += gdefs + lg("rug", [(0, "#a02c22", 1), (1, "#6a1612", 1)]) + "</defs>"
    s += _sky_draw(pal, sun=False)
    for i, (base, amp) in enumerate(((850, 50), (900, 60))):
        lit, shade = SAND[pal][i]
        s += _dune_row(4191 + i, base, amp, 420, 760, lit, shade, crest="#fff6e0")
    s += gs
    r = random.Random(4193)
    for k in range(7):
        s += date_palm(r.uniform(-40, W + 40), 935 + r.uniform(-15, 10), r.uniform(300, 440), lean=r.uniform(-0.08, 0.08), seed=4194 + k,
                       leaf=("#4a6a32", "#344e24", "#7a9a4a"))
    s += black_tent(700, 940, 930, 60, depth=26, poles=2, rugs=False, back_pat=False)
    # the awning: underside with woven stripes, sagging front edge, three poles
    s += ('<path d="M -40 -40 L 1120 -40 L 1120 320 C 900 356, 760 300, 540 340 C 320 300, 180 356, -40 320 Z" fill="url(#aw)" stroke="#0a0806" stroke-width="4"/>')
    for k in range(8):
        yy = 10 + k * 40
        s += f'<path d="M -40 {yy} C 300 {yy + 22}, 780 {yy + 22}, 1120 {yy}" stroke="#4a3e36" stroke-width="7" fill="none" opacity="0.55"/>'
    s += '<path d="M -40 320 C 180 356, 320 300, 540 340 C 760 300, 900 356, 1120 320" stroke="#6a5a4a" stroke-width="5" fill="none" opacity="0.7"/>'
    for x in (150, 540, 930):
        s += (f'<rect x="{x - 9}" y="310" width="18" height="{SCHOOL_RUG - 310 + 14}" fill="#6a4628" stroke="#1b0f0a" stroke-width="3"/>'
              f'<rect x="{x - 3}" y="310" width="5" height="{SCHOOL_RUG - 310}" fill="#a07a4a" opacity="0.6"/>')
    # the shade under the awning on the sand
    s += f'<rect x="0" y="930" width="{W}" height="{H - 930}" fill="#2a1a12" opacity="0.35"/>'
    # the rug
    R = SCHOOL_RUG
    s += (f'<path d="M -40 {R} L 1120 {R} L 1120 {H} L -40 {H} Z" fill="url(#rug)" stroke="#2a0a08" stroke-width="3"/>'
          f'<path d="M -40 {R + 24} L 1120 {R + 24}" stroke="#e0b060" stroke-width="6" opacity="0.8"/>')
    for k in range(18):
        x = 30 + k * 62
        s += f'<path d="M {x} {R + 56} l 20 24 l -20 24 l -20 -24 Z" fill="#1e2a5a" opacity="0.6"/><circle cx="{x}" cy="{R + 80}" r="5" fill="#e0b060" opacity="0.7"/>'
    for k in range(7):
        yy = R + 160 + k * 120
        s += f'<path d="M -40 {yy} L 1120 {yy}" stroke="#4a0e0a" stroke-width="5" opacity="0.5"/>'
    # the writing board on its stand (at the left, behind the teacher)
    x0, y0, x1, y1 = BOARD
    s += (f'<path d="M {x0 + 30} {R + 10} L {x0 + 70} {y1 - 20} M {x1 - 30} {R + 10} L {x1 - 70} {y1 - 20}" stroke="#5a3a1e" stroke-width="12"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="16" fill="#c8a46a" stroke="#1b0f0a" stroke-width="4"/>'
          f'<rect x="{x0 + 16}" y="{y0 + 16}" width="{x1 - x0 - 32}" height="{y1 - y0 - 32}" rx="10" fill="#efe0b8"/>')
    dy = y0 - 720         # the letters were drawn for a board at y 720
    # alif, ba, ta from right to left, as the teacher reads them
    s += (f'<g transform="translate(0,{dy})">'
          '<path d="M 254 790 L 254 880" stroke="#2a1a10" stroke-width="10" stroke-linecap="round"/>'                                      # alif
          '<path d="M 162 846 Q 166 880 196 880 L 216 880 Q 224 866 220 848" stroke="#2a1a10" stroke-width="9" fill="none" stroke-linecap="round"/>'   # ba
          '<circle cx="190" cy="904" r="7" fill="#2a1a10"/>'
          '<path d="M 104 846 Q 108 880 132 880 L 146 880 Q 154 866 150 848" stroke="#2a1a10" stroke-width="9" fill="none" stroke-linecap="round"/>'   # ta
          '<circle cx="120" cy="826" r="6.5" fill="#2a1a10"/><circle cx="138" cy="826" r="6.5" fill="#2a1a10"/>'
          '<path d="M 116 950 L 264 950" stroke="#8a6a3a" stroke-width="3" opacity="0.5"/></g>')
    return svg_render(s)


# ------------------------------------------------------------------ Leyli's family tent at night
TENT_DOOR = (720, 1060)      # the opening of the tent in tent_night(): x 720-1060, the night sky and the camp outside
LAMP_AT = (330, 1010)        # the oil lamp on its stand in tent_night()


def tent_night():
    """inside Leyli's family tent at night: the woven back curtain with red and white bands, cushions along it, a rug, a hanging water
    skin, an oil lamp on a stand (LAMP_AT); the front opening at the right (TENT_DOOR x) shows the night and a far campfire; floor y 1300"""
    s = "<defs>" + FILTERS + _sky("night", "ns") + lg("tw", [(0, "#1c1614", 1), (1, "#2e2420", 1)]) + lg("rugn", [(0, "#7a2018", 1), (1, "#4a120e", 1)])
    s += rg("lamp", LAMP_AT[0], LAMP_AT[1], 900, [(0, "#ffb060", 0.55), (0.45, "#a0502a", 0.18), (1, "#000", 0)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#tw)"/>'
    # the opening: night sky, far dunes, a campfire
    x0, x1 = TENT_DOOR
    s += f'<clipPath id="door"><path d="M {x0} 380 L {x1} 330 L {x1} 1300 L {x0} 1300 Z"/></clipPath><g clip-path="url(#door)">'
    s += f'<rect x="{x0}" y="300" width="{x1 - x0}" height="1000" fill="url(#ns)"/><rect x="{x0}" y="300" width="{x1 - x0}" height="1000" fill="url(#nsg)"/>'
    rr = random.Random(4202)
    s += "".join(f'<circle cx="{rr.uniform(x0, x1):.0f}" cy="{rr.uniform(330, 950):.0f}" r="{rr.uniform(0.8, 2.2):.1f}" fill="#fff" opacity="{rr.uniform(0.4, 1):.2f}"/>' for _ in range(50))
    s += f'<circle cx="{x0 + 230}" cy="520" r="26" fill="#f4f0e0"/>'
    s += f'<path d="{ridge(W, 1120, 40, 4203, rough=0.3)}" fill="#3a3a58"/>'
    s += f'<rect x="{x0}" y="1150" width="{x1 - x0}" height="160" fill="#2c2a44"/>'
    s += black_tent(x0 + 90, x0 + 300, 1150, 60, depth=24, poles=1, rugs=False, back_pat=False, lit=True)
    s += (f'<circle cx="{x0 + 70}" cy="1210" r="40" fill="#ffa040" opacity="0.35" filter="url(#b12)"/>'
          f'<path d="M {x0 + 56} 1220 Q {x0 + 70} 1180 {x0 + 84} 1220 Z" fill="#ffb050"/>')
    s += '</g>'
    # the tent cloth: the roof slopes down from the ridge, woven strips
    s += f'<path d="M -40 -40 L 1120 -40 L 1120 330 L {x1} 330 L {x0} 380 L -40 470 Z" fill="#241c18"/>'
    for k in range(10):
        yy = -10 + k * 46
        s += f'<path d="M -40 {yy + 40} L 1120 {yy}" stroke="#3a302a" stroke-width="8" opacity="0.7"/>'
    s += f'<path d="M {x0} 380 L {x0} 1300" stroke="#5a3a1e" stroke-width="14"/><path d="M {x0 - 6} 380 L {x0 - 6} 1300" stroke="#1b0f0a" stroke-width="3"/>'
    s += f'<path d="M {x0 - 40} 380 C {x0 - 20} 700, {x0 - 30} 1000, {x0 - 10} 1300 L {x0 + 40} 1300 C {x0 + 20} 1000, {x0 + 30} 700, {x0 + 10} 380 Z" fill="#2a2220" stroke="#0e0a08" stroke-width="3"/>'
    # the woven back curtain
    by0, by1 = 520, 1180
    s += f'<rect x="-40" y="{by0}" width="{x0 - 30 + 40}" height="{by1 - by0}" fill="#4a1410"/>'
    for band, (yy, hh) in enumerate(((by0 + 40, 70), (by0 + 250, 90), (by0 + 480, 70))):
        s += f'<rect x="-40" y="{yy}" width="{x0 - 30 + 40}" height="{hh}" fill="#e6d8c0" opacity="0.85"/>'
        step = 34
        for k in range(int((x0 + 10) / step)):
            xx = -40 + k * step
            s += (f'<path d="M {xx} {yy + hh} l {step / 2} {-hh * 0.8} l {step / 2} {hh * 0.8} Z" fill="#8a1a14" opacity="0.9"/>'
                  f'<path d="M {xx + step / 2 - 4} {yy + 8} l 4 6 l 4 -6 Z" fill="#1a1210"/>')
    s += f'<path d="M -40 {by0} L {x0 - 30} {by0} M -40 {by1} L {x0 - 30} {by1}" stroke="#c9a24a" stroke-width="4" opacity="0.6"/>'
    # the floor, rug and cushions
    s += f'<rect x="-40" y="1290" width="1160" height="{H - 1290}" fill="#3a2a20"/>'
    s += (f'<path d="M -40 1330 L {x0 + 60} 1330 L {x0 + 160} {H} L -40 {H} Z" fill="url(#rugn)" stroke="#1a0806" stroke-width="3"/>'
          f'<path d="M -40 1366 L {x0 + 70} 1366" stroke="#e0b060" stroke-width="5" opacity="0.7"/>')
    for k in range(6):
        x = 40 + k * 110
        s += f'<path d="M {x} 1420 l 26 30 l -26 30 l -26 -30 Z" fill="#1e2a5a" opacity="0.6"/>'
    for k, (cx, col) in enumerate(((90, "#6a2a5a"), (260, "#2a4a7a"), (560, "#a8642a"))):
        s += (f'<ellipse cx="{cx}" cy="1250" rx="92" ry="56" fill="{col}" stroke="#140a08" stroke-width="3"/>'
              f'<path d="M {cx - 60} 1240 Q {cx} 1220 {cx + 60} 1240" stroke="#e0b060" stroke-width="4" fill="none" opacity="0.7"/>')
    # a water skin hanging from the roof pole, a chest
    s += ('<path d="M 610 380 L 610 520" stroke="#3a2414" stroke-width="5"/><ellipse cx="610" cy="590" rx="48" ry="74" fill="#6a4426" stroke="#1b0f0a" stroke-width="3"/>'
          '<rect x="470" y="1150" width="130" height="90" rx="8" fill="#5a3a1e" stroke="#1b0f0a" stroke-width="3"/><path d="M 470 1180 L 600 1180" stroke="#c9a24a" stroke-width="4"/>')
    # the lamp on its stand
    lx, ly = LAMP_AT
    s += (f'<path d="M {lx} {ly + 30} L {lx} 1300 M {lx - 40} 1300 L {lx + 40} 1300" stroke="#6a4a2a" stroke-width="9"/>'
          f'<path d="M {lx - 44} {ly + 10} C {lx - 40} {ly + 40}, {lx + 40} {ly + 40}, {lx + 50} {ly + 6} L {lx + 70} {ly - 2} L {lx + 40} {ly + 4} Z" fill="#b8822e" stroke="#1b0f0a" stroke-width="3"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#lamp)"/>'
    return svg_render(s)


# ------------------------------------------------------------------ part 2: Leyli's father's tent; the Kaaba
def leyli_tent(pal="dusk"):
    """the front of Leyli's father's big tent (her tribe): like chief_tent() but with an indigo and red back curtain, a palm at the left and
    a tethered horse's post at the right; ground y 1330, people stand at feet y 1450-1720"""
    s = "<defs>" + FILTERS + _sky(pal)
    gdefs, gs = _ground(GROUND_Y["chief_tent"] - 80, pal, 4210)
    s += gdefs + "</defs>"
    s += _sky_draw(pal)
    lit, shade = SAND[pal][1]
    s += _dune_row(4211, 1070, 80, 420, 760, lit, shade, crest="#fff0d8")
    hz = {"dawn": "#3a3a4a", "day": "#3a5a3a", "dusk": "#2a2a3a", "night": "#10121c"}[pal]
    r = random.Random(4212)
    for k in range(8):
        s += palm_silhouette(r.uniform(-40, W + 40), 1165, r.uniform(160, 240), col=hz, lean=r.uniform(-0.1, 0.1), n=8)
    s += gs
    light = {"dawn": "#ffb88a", "day": None, "dusk": "#ffa070", "night": None}[pal]
    s += black_tent(60, 1060, GROUND_Y["chief_tent"], 470, depth=120, poles=3, light=light, curtain=("#1e2450", "#e8dcc8", "#8a1a14"))
    s += date_palm(40, 1520, 1150, lean=0.06, seed=4213)
    s += ('<path d="M 960 1340 L 960 1190" stroke="#5a3a1e" stroke-width="10"/><circle cx="960" cy="1190" r="9" fill="#5a3a1e"/>'
          '<path d="M 960 1200 Q 990 1260 1030 1250" stroke="#8a6a3a" stroke-width="4" fill="none"/>')
    if pal == "dusk":
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.12"/>'
    return svg_render(s)


KAABA = (250, 830, 520, 1250)      # the Kaaba's front face in kaaba(): x0, x1, top, bottom (the courtyard floor from y 1250)
KAABA_DOOR = (440, 560, 830, 1120) # its golden door (raised above the floor, as it is)


def _arabesque(x0, x1, y, h, col="#e0b24a", dark="#8a6420", seed=0):
    """a band of gold ornament (scrolls and knots, not letters) between x0 and x1, centred on y, h high"""
    r = random.Random(seed)
    o = f'<rect x="{x0}" y="{y - h / 2:.0f}" width="{x1 - x0}" height="{h}" fill="#141114"/>'
    o += f'<path d="M {x0} {y - h / 2 + 4:.0f} L {x1} {y - h / 2 + 4:.0f} M {x0} {y + h / 2 - 4:.0f} L {x1} {y + h / 2 - 4:.0f}" stroke="{col}" stroke-width="3"/>'
    x = x0 + 14
    while x < x1 - 30:
        w = r.uniform(30, 52)
        o += (f'<path d="M {x:.0f} {y + 6:.0f} C {x + w * 0.2:.0f} {y - h * 0.32:.0f}, {x + w * 0.6:.0f} {y - h * 0.32:.0f}, {x + w * 0.5:.0f} {y:.0f} '
              f'C {x + w * 0.4:.0f} {y + h * 0.3:.0f}, {x + w * 0.9:.0f} {y + h * 0.25:.0f}, {x + w:.0f} {y - 4:.0f}" stroke="{col}" stroke-width="3.2" fill="none"/>'
              f'<circle cx="{x + w * 0.5:.0f}" cy="{y - h * 0.18:.0f}" r="3" fill="{col}"/>')
        x += w
    return o


def kaaba():
    """the Kaaba at night, shown simply from outside: the black cube under its cloth with the gold band and the golden door (KAABA,
    KAABA_DOOR), its right side in shade, the white courtyard (floor from y 1250) with lamps on tall posts, small far pilgrims in white,
    a starry sky with a thin moon; people stand at y 1280-1750"""
    x0, x1, top, bot = KAABA
    s = "<defs>" + FILTERS + _sky("night", "ks") + lg("kf", [(0, "#dcdce4", 1), (1, "#8a8a9a", 1)]) + lg("kb", [(0, "#1a181c", 1), (1, "#0e0d10", 1)])
    s += rg("klamp", 540, 900, 1100, [(0, "#ffd8a0", 0.3), (0.5, "#a06a3a", 0.08), (1, "#000", 0)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#ks)"/>' + stars(4220, 220, 900)
    s += '<path d="M 846 236 A 30 30 0 1 0 880 290 A 24 24 0 1 1 846 236 Z" fill="#f4f0e0"/>'
    # far colonnade
    s += f'<rect x="0" y="1010" width="{W}" height="240" fill="#2a2a38"/>'
    for k in range(14):
        x = -20 + k * 82
        s += (f'<path d="M {x} 1250 L {x} 1080 Q {x + 41} 1030 {x + 82} 1080 L {x + 82} 1250" stroke="#3e3e50" stroke-width="10" fill="none"/>'
              f'<circle cx="{x + 41}" cy="1120" r="6" fill="#ffd890" opacity="0.8"/>')
    s += f'<rect x="0" y="996" width="{W}" height="22" fill="#3e3e50"/>'
    # the courtyard floor
    s += f'<rect x="0" y="{bot}" width="{W}" height="{H - bot}" fill="url(#kf)"/>'
    for k in range(9):
        yy = bot + 30 + k * k * 9
        s += f'<path d="M 0 {yy} L {W} {yy}" stroke="#ffffff" stroke-width="2" opacity="0.25"/>'
    # far pilgrims walking round (small white figures)
    r = random.Random(4221)
    for k in range(40):
        x = r.uniform(-20, W + 20); y = r.uniform(bot + 10, bot + 60); hh = r.uniform(26, 36) * (1 + (y - bot) / 120)
        s += (f'<path d="M {x - hh * 0.18:.1f} {y:.1f} L {x - hh * 0.14:.1f} {y - hh * 0.75:.1f} Q {x:.1f} {y - hh * 0.85:.1f} {x + hh * 0.14:.1f} {y - hh * 0.75:.1f} '
              f'L {x + hh * 0.18:.1f} {y:.1f} Z" fill="#eeeef2" opacity="0.9"/><circle cx="{x:.1f}" cy="{y - hh * 0.88:.1f}" r="{hh * 0.11:.1f}" fill="#c89a72"/>')
    # the Kaaba: right side in shade, then the front face
    s += f'<path d="M {x1} {top} L {x1 + 150} {top + 40} L {x1 + 150} {bot - 30} L {x1} {bot} Z" fill="#0a090b" stroke="#000" stroke-width="2"/>'
    s += f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bot - top}" fill="url(#kb)" stroke="#000" stroke-width="3"/>'
    for k in range(1, 8):          # the folds of the cloth
        x = x0 + k * (x1 - x0) / 8
        s += f'<path d="M {x:.0f} {top + 10} L {x:.0f} {bot}" stroke="#2a2830" stroke-width="3" opacity="0.6"/>'
    s += _arabesque(x0, x1, top + 150, 64, seed=4222)
    s += f'<path d="M {x1} {top + 118} L {x1 + 150} {top + 150} L {x1 + 150} {top + 210} L {x1} {top + 182} Z" fill="#6a5020" opacity="0.6"/>'
    # the golden door with a small ornamented frame
    dx0, dx1, dy0, dy1 = KAABA_DOOR
    s += (f'<rect x="{dx0 - 16}" y="{dy0 - 16}" width="{dx1 - dx0 + 32}" height="{dy1 - dy0 + 16}" fill="#141114" stroke="#c9a24a" stroke-width="3"/>'
          f'<rect x="{dx0}" y="{dy0}" width="{dx1 - dx0}" height="{dy1 - dy0}" rx="6" fill="#c9a24a" stroke="#6a4a18" stroke-width="3"/>'
          f'<path d="M {(dx0 + dx1) / 2:.0f} {dy0} L {(dx0 + dx1) / 2:.0f} {dy1}" stroke="#6a4a18" stroke-width="3"/>')
    for k in range(4):
        yy = dy0 + 30 + k * (dy1 - dy0 - 60) / 3
        for xx in (dx0 + 28, dx1 - 28):
            s += f'<circle cx="{xx}" cy="{yy:.0f}" r="10" fill="none" stroke="#f0d48a" stroke-width="3"/><circle cx="{xx}" cy="{yy:.0f}" r="3" fill="#f0d48a"/>'
    s += f'<rect x="{dx0 - 30}" y="{dy1}" width="{dx1 - dx0 + 60}" height="14" fill="#8a8a96"/>'
    s += f'<path d="M {x0} {bot} L {x1} {bot} L {x1 + 150} {bot - 30}" stroke="#c8c8d4" stroke-width="8" fill="none"/>'
    # lamps on tall posts
    for lx, ly in ((90, 1160), (1000, 1150), (170, 1300), (940, 1290)):
        s += (f'<path d="M {lx} {ly + 140} L {lx} {ly}" stroke="#4a4a58" stroke-width="8"/>'
              f'<circle cx="{lx}" cy="{ly - 14}" r="60" fill="#ffd090" opacity="0.25" filter="url(#b12)"/>'
              f'<path d="M {lx - 14} {ly} L {lx + 14} {ly} L {lx + 10} {ly - 30} L {lx - 10} {ly - 30} Z" fill="#ffe2a8" stroke="#6a5a3a" stroke-width="2"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#klamp)"/>'
    return svg_render(s)


KAABA_SILL = 560        # kaaba_close(): the golden threshold of the door at the top left (x 60-520); hands raised to it reach y 540-600


def kaaba_close():
    """close to the Kaaba's wall at night: the black cloth with its folds fills the frame down to the white floor (y 1420), the lower part of
    the golden door with its threshold at the top left (x 60-520, sill KAABA_SILL), a lamp's warm light from the right; a man stands at the
    wall at feet y ~1560 with his raised hands at the threshold"""
    s = "<defs>" + FILTERS + lg("kc", [(0, "#1c1a1e", 1), (1, "#0c0b0e", 1)]) + lg("kfl", [(0, "#d8d8e2", 1), (1, "#9a9aa8", 1)])
    s += rg("kl", 1000, 700, 1100, [(0, "#ffd8a0", 0.22), (0.5, "#a06a3a", 0.06), (1, "#000", 0)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#kc)"/>'
    r = random.Random(4230)
    for k in range(14):            # deep folds of the cloth
        x = -40 + k * 84 + r.uniform(-10, 10)
        s += (f'<path d="M {x} -20 C {x + 10} 400, {x - 8} 900, {x + 6} 1420" stroke="#2c2a32" stroke-width="10" fill="none" opacity="0.7"/>'
              f'<path d="M {x + 22} -20 C {x + 32} 400, {x + 14} 900, {x + 28} 1420" stroke="#060508" stroke-width="8" fill="none" opacity="0.7"/>')
    # a faint woven pattern in the black cloth
    for k in range(60):
        x, y = r.uniform(0, W), r.uniform(600, 1400)
        s += f'<path d="M {x:.0f} {y:.0f} c 8 -10, 18 -2, 12 8 c -6 8, -16 6, -12 -4" stroke="#26242a" stroke-width="3" fill="none" opacity="0.8"/>'
    # the golden door's lower part with its threshold
    s += ('<rect x="40" y="-40" width="500" height="580" fill="#141114" stroke="#c9a24a" stroke-width="4"/>'
          '<rect x="70" y="-40" width="440" height="560" rx="6" fill="#c9a24a" stroke="#6a4a18" stroke-width="4"/>'
          '<path d="M 290 -40 L 290 520" stroke="#6a4a18" stroke-width="4"/>')
    for row in range(3):
        for xx in (150, 230, 350, 430):
            yy = 120 + row * 150
            s += (f'<circle cx="{xx}" cy="{yy}" r="26" fill="none" stroke="#f0d48a" stroke-width="4"/><circle cx="{xx}" cy="{yy}" r="8" fill="#f0d48a"/>'
                  f'<path d="M {xx - 26} {yy} L {xx + 26} {yy} M {xx} {yy - 26} L {xx} {yy + 26}" stroke="#8a6a28" stroke-width="2"/>')
    s += (f'<rect x="20" y="{KAABA_SILL - 30}" width="540" height="36" fill="#b8bcc8" stroke="#3a3a44" stroke-width="3"/>'
          f'<path d="M 30 {KAABA_SILL - 22} L 550 {KAABA_SILL - 22}" stroke="#ffffff" stroke-width="3" opacity="0.6"/>')
    # the floor
    s += f'<rect x="0" y="1420" width="{W}" height="{H - 1420}" fill="url(#kfl)"/><path d="M 0 1420 L {W} 1420" stroke="#ffffff" stroke-width="5" opacity="0.6"/>'
    for k in range(6):
        yy = 1460 + k * k * 14
        s += f'<path d="M 0 {yy} L {W} {yy}" stroke="#ffffff" stroke-width="2" opacity="0.25"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#kl)"/>'
    return svg_render(s)


# ------------------------------------------------------------------ part 3: the plain where Nawfal fights Leyli's tribe
PLAIN_Y = 1060           # plain(): the far edge of the flat sand; people stand at feet y 1250-1800, riders at 1350-1750
TRIBE_TENTS = (600, 1060)     # plain(tents=True): Leyli's tribe's black tents far away on the right, x 600-1060, ground y 1075


def acacia(x, y, h, seed=0, col="#3a4a24", trunk="#4a3422"):
    """a flat-topped desert acacia: a thin forked trunk and a wide umbrella of leaves; base at (x, y)"""
    r = random.Random(seed)
    o = (f'<path d="M {x:.0f} {y:.0f} L {x - 6:.0f} {y - h * 0.55:.0f} L {x - h * 0.3:.0f} {y - h * 0.85:.0f} M {x - 6:.0f} {y - h * 0.55:.0f} '
         f'L {x + h * 0.25:.0f} {y - h * 0.88:.0f}" stroke="{trunk}" stroke-width="{max(2, h * 0.04):.1f}" fill="none" stroke-linecap="round"/>')
    for k in range(7):
        cx = x - h * 0.55 + k * h * 0.18 + r.uniform(-8, 8); cy = y - h * 0.9 + r.uniform(-8, 8)
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{h * 0.2:.0f}" ry="{h * 0.08:.0f}" fill="{col}"/>'
    o += f'<ellipse cx="{x:.0f}" cy="{y - h * 0.95:.0f}" rx="{h * 0.6:.0f}" ry="{h * 0.07:.0f}" fill="#ffffff" opacity="0.08"/>'
    return o


def plain(pal="day", tents=False):
    """the open sand plain between low dunes: far dunes on a low horizon (y 960-1040), a hazy band, the flat ground from PLAIN_Y with
    tracks, pebbles and dry tufts, a few far acacias and rocks; tents=True: Leyli's tribe's black tents with dark red banners far away on
    the right (TRIBE_TENTS)"""
    s = "<defs>" + FILTERS + _sky(pal)
    gdefs, gs = _ground(PLAIN_Y, pal, 4300)
    s += gdefs + "</defs>"
    s += _sky_draw(pal)
    s += f'<path d="{ridge(W, 965, 30, 4301, rough=0.3)}" fill="{SAND[pal][0][1]}" opacity="0.7"/>'
    for i, (base, amp) in enumerate(((990, 40), (1030, 50))):
        lit, shade = SAND[pal][i]
        s += _dune_row(4302 + i, base, amp, 420 * (1 + i * 0.3), 760 * (1 + i * 0.3), lit, shade, crest="#fff0d8")
    s += gs
    haze = {"dawn": "#ffe0c0", "day": "#fff4dc", "dusk": "#ffc890"}[pal]
    s += f'<rect x="0" y="{PLAIN_Y - 40}" width="{W}" height="90" fill="{haze}" opacity="0.35" filter="url(#b20)"/>'
    hz = {"dawn": "#5a4a5a", "day": "#5a6a4a", "dusk": "#3a2a3a"}[pal]
    r = random.Random(4305)
    for k in range(5):
        x = r.choice((r.uniform(40, 520), r.uniform(560, 1040)))
        s += acacia(x, PLAIN_Y + r.uniform(0, 20), r.uniform(50, 80), seed=4306 + k, col=hz, trunk=hz)
    for k in range(6):                       # a few rocks on the plain
        x = r.uniform(0, W); y = r.uniform(PLAIN_Y + 60, 1500); rr = 8 + (y - PLAIN_Y) * 0.05
        s += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.6:.0f}" ry="{rr:.0f}" fill="#8a6a4a" stroke="#3a2a1a" stroke-width="2"/>'
              f'<ellipse cx="{x - rr * 0.3:.0f}" cy="{y - rr * 0.3:.0f}" rx="{rr * 0.8:.0f}" ry="{rr * 0.4:.0f}" fill="#c8a882" opacity="0.6"/>')
    if tents:
        x0, x1 = TRIBE_TENTS
        light = {"dawn": "#ffb88a", "day": None, "dusk": "#ffa070"}[pal]
        s += black_tent(x0 + 160, x1 + 40, PLAIN_Y + 5, 70, depth=30, poles=2, rugs=False, back_pat=False, light=light)
        s += black_tent(x0, x0 + 260, PLAIN_Y + 15, 60, depth=26, poles=1, open_front=False, light=light)
        for k, bx in enumerate((x0 + 120, x0 + 330, x1 - 40)):
            yb = PLAIN_Y + 10
            wv = 8 * (k % 2)
            s += (f'<path d="M {bx} {yb} L {bx} {yb - 150}" stroke="#3a2414" stroke-width="4"/>'
                  f'<path d="M {bx} {yb - 150} L {bx - 60} {yb - 140 + wv} L {bx - 56} {yb - 110 + wv} L {bx} {yb - 118} Z" fill="#7a1418" stroke="#1a0606" stroke-width="2"/>')
        s += date_palm(x0 + 40, PLAIN_Y + 25, 200, lean=-0.05, seed=4310)
        s += date_palm(x1 + 10, PLAIN_Y + 30, 230, lean=0.04, seed=4311)
    if pal == "dusk":
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.12"/>'
    return svg_render(s)


# ------------------------------------------------------------------ part 4: the wedding at night; Ibn Salam's tent
WED_GROUND = 1330        # wedding(): the ground at the tent's front; guests sit on the carpets at y 1450-1650, people stand at feet y 1450-1720
WED_SEAT = (540, 1180)   # wedding(): the bride's and groom's cushions inside the tent (centre x, floor y)


def lamp_string(x0, y0, x1, y1, n, sag=40, seed=0):
    """a string of small lamps hanging between two points (drawn with their own glow)"""
    o = f'<path d="M {x0} {y0} Q {(x0 + x1) / 2} {(y0 + y1) / 2 + sag * 2} {x1} {y1}" stroke="#2a1a10" stroke-width="2.5" fill="none"/>'
    for k in range(1, n):
        u = k / n
        x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * (x0 + x1) / 2 + u * u * x1
        y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * ((y0 + y1) / 2 + sag * 2) + u * u * y1
        o += (f'<circle cx="{x:.0f}" cy="{y + 10:.0f}" r="18" fill="#ffb050" opacity="0.35" filter="url(#b6)"/>'
              f'<path d="M {x:.0f} {y:.0f} l 0 6" stroke="#2a1a10" stroke-width="2"/>'
              f'<ellipse cx="{x:.0f}" cy="{y + 12:.0f}" rx="7" ry="9" fill="#ffd27a" stroke="#6a3a10" stroke-width="1.5"/>')
    return o


def wedding(stands=True):
    """the wedding at night in Leyli's tribe: stars and a moon over dark dunes, the big black tent open and lit from inside (rugs, cushions,
    the bride's and groom's seat WED_SEAT under a gold-edged canopy), strings of lamps along its front and between tall poles, lamp stands
    at the sides (stands=False: without them, when people sit at x ~105 / ~975), carpets laid on the sand in front for the guests (WED_GROUND)"""
    s = "<defs>" + FILTERS + _sky("night")
    gdefs, gs = _ground(WED_GROUND - 80, "night", 4400)
    s += gdefs + rg("warm", 540, 1250, 900, [(0, "#ffb060", 0.45), (0.5, "#a05a28", 0.15), (1, "#000", 0)]) + "</defs>"
    s += _sky_draw("night")
    s += _dune_row(4401, 1080, 70, 420, 760, SAND["night"][1][0], SAND["night"][1][1], crest="#8a8aa8")
    r = random.Random(4402)
    for k in range(8):
        s += palm_silhouette(r.uniform(-40, W + 40), 1170, r.uniform(160, 240), col="#0c0e18", lean=r.uniform(-0.1, 0.1), n=8)
    s += gs
    s += black_tent(40, 1040, WED_GROUND, 470, depth=120, poles=3, lit=True, curtain=("#1e2450", "#e8dcc8", "#8a1a14"))
    # the canopy over the bride's and groom's cushions
    cx, fy = WED_SEAT
    s += (f'<path d="M {cx - 220} {fy - 330} L {cx + 220} {fy - 330} L {cx + 200} {fy - 280} L {cx - 200} {fy - 280} Z" fill="#9a1420" stroke="#3a0608" stroke-width="3"/>'
          f'<path d="M {cx - 220} {fy - 330} L {cx + 220} {fy - 330}" stroke="#e8c060" stroke-width="6"/>'
          + "".join(f'<path d="M {cx - 200 + k * 40} {fy - 280} l 20 22 l 20 -22" fill="#e8c060" opacity="0.9"/>' for k in range(10))
          + f'<path d="M {cx - 210} {fy - 280} L {cx - 210} {fy} M {cx + 210} {fy - 280} L {cx + 210} {fy}" stroke="#c9a24a" stroke-width="7"/>'
          f'<rect x="{cx - 230}" y="{fy - 40}" width="460" height="50" rx="20" fill="#7a1420" stroke="#2a0608" stroke-width="3"/>'
          f'<path d="M {cx - 220} {fy - 20} L {cx + 220} {fy - 20}" stroke="#e8c060" stroke-width="4"/>')
    # strings of lamps along the front edge of the tent and out to two poles
    s += lamp_string(40, 880, 540, 880, 9, sag=20) + lamp_string(540, 880, 1040, 880, 9, sag=20)
    for px in (20, 1060):
        s += f'<path d="M {px} {WED_GROUND + 60} L {px} 760" stroke="#4a3018" stroke-width="9"/>'
    s += lamp_string(20, 770, 300, 860, 6, sag=30) + lamp_string(780, 860, 1060, 770, 6, sag=30)
    # lamp stands at the sides
    for lx in (120, 960) if stands else ():
        s += (f'<path d="M {lx} 1150 L {lx} {WED_GROUND + 40} M {lx - 40} {WED_GROUND + 40} L {lx + 40} {WED_GROUND + 40}" stroke="#8a6a2a" stroke-width="8"/>'
              f'<path d="M {lx - 40} 1140 C {lx - 36} 1170, {lx + 36} 1170, {lx + 46} 1136 L {lx + 64} 1128 L {lx + 36} 1134 Z" fill="#c8922e" stroke="#1b0f0a" stroke-width="3"/>'
              f'<circle cx="{lx + 50}" cy="1110" r="60" fill="#ffb050" opacity="0.35" filter="url(#b20)"/>'
              f'<path d="M {lx + 44} 1128 Q {lx + 54} 1090 {lx + 64} 1128 Z" fill="#ffd060"/>')
    # carpets for the guests
    for k, (x0, x1, y0, col) in enumerate(((-40, 520, 1420, "#7a2018"), (560, 1120, 1430, "#22306a"), (120, 960, 1560, "#8a4a18"))):
        s += (f'<path d="M {x0} {y0} L {x1} {y0 - 10} L {x1 + 40} {y0 + 110} L {x0 - 40} {y0 + 120} Z" fill="{col}" stroke="#140806" stroke-width="3"/>'
              f'<path d="M {x0 + 20} {y0 + 14} L {x1 - 10} {y0 + 4} L {x1 + 20} {y0 + 96} L {x0} {y0 + 104} Z" fill="none" stroke="#e0b060" stroke-width="4" opacity="0.8"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#warm)"/>'
    return svg_render(s)


RICH_DOOR = (740, 1060)      # rich_tent(): the opening onto the night (moon at the top), x 740-1060
RICH_LAMP = (300, 640)       # rich_tent(): the hanging brass lantern (its flame)


def rich_tent(pal="night", lantern="auto"):
    """inside Ibn Salam's great tent at night: a back hanging of deep blue silk with gold lozenges, a hanging brass lantern (RICH_LAMP), a
    brass lamp stand, silk cushions, a carved chest with gold, a big red and blue rug; the opening at the right (RICH_DOOR) shows the night,
    the moon and far tents; floor y 1300. Part 7 (Leyli's tent after Ibn Salam's death): pal "day" (the opening shows the desert by day,
    daylight falls in from it, the lantern is not lit); lantern "lit", "dark" (not lit) or None (not drawn: for close shots where the
    scenes draw it themselves); "auto": lit at night, dark by day"""
    day = pal == "day"
    lantern = ("dark" if day else "lit") if lantern == "auto" else lantern
    tw = [(0, "#16121a", 1), (1, "#261e22", 1)] if not day else [(0, "#241c24", 1), (1, "#3a2c2a", 1)]
    s = "<defs>" + FILTERS + _sky(pal, "ns") + lg("tw", tw) + lg("rugr", [(0, "#8a1a1e", 1), (1, "#4a0e12", 1)])
    if lantern == "lit":
        s += rg("lamp", RICH_LAMP[0], RICH_LAMP[1] + 200, 1000, [(0, "#ffb060", 0.5), (0.45, "#a0502a", 0.16), (1, "#000", 0)])
    if day:
        s += rg("dayl", RICH_DOOR[1] - 60, 980, 1250, [(0, "#fff2dc", 0.42), (0.45, "#ffe4c0", 0.14), (1, "#000", 0)])
    s += "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="url(#tw)"/>'
    x0, x1 = RICH_DOOR
    s += f'<clipPath id="rdoor"><path d="M {x0} 360 L {x1} 320 L {x1} 1300 L {x0} 1300 Z"/></clipPath><g clip-path="url(#rdoor)">'
    s += f'<rect x="{x0}" y="300" width="{x1 - x0}" height="1000" fill="url(#ns)"/><rect x="{x0}" y="300" width="{x1 - x0}" height="1000" fill="url(#nsg)"/>'
    if not day:
        rr = random.Random(4410)
        s += "".join(f'<circle cx="{rr.uniform(x0, x1):.0f}" cy="{rr.uniform(330, 950):.0f}" r="{rr.uniform(0.8, 2.2):.1f}" fill="#fff" opacity="{rr.uniform(0.4, 1):.2f}"/>' for _ in range(50))
        s += f'<circle cx="{x0 + 170}" cy="500" r="34" fill="#f4f0e0"/><circle cx="{x0 + 170}" cy="500" r="80" fill="#f4f0e0" opacity="0.15" filter="url(#b12)"/>'
        s += f'<path d="{ridge(W, 1110, 40, 4411, rough=0.3)}" fill="#34344e"/>'
        s += f'<rect x="{x0}" y="1140" width="{x1 - x0}" height="170" fill="#26243c"/>'
        s += black_tent(x0 + 110, x0 + 300, 1150, 56, depth=22, poles=1, rugs=False, back_pat=False, lit=True)
    else:                                    # the desert by day: far dunes, a few palms, a tent of the camp
        s += clouds(W, 4412, [420, 560], col="#ffffff", hi="#ffffff", op=0.3)
        s += f'<path d="{ridge(W, 1100, 40, 4411, rough=0.3)}" fill="#d8b07a"/>'
        s += f'<rect x="{x0}" y="1130" width="{x1 - x0}" height="180" fill="#e2c08e"/>'
        rp = random.Random(4413)
        for k in range(4):
            s += palm_silhouette(rp.uniform(x0, x1), 1135, rp.uniform(110, 170), col="#5a6a44", lean=rp.uniform(-0.1, 0.1), n=8)
        s += black_tent(x0 + 110, x0 + 300, 1150, 56, depth=22, poles=1, rugs=False, back_pat=False)
    s += '</g>'
    s += f'<path d="M -40 -40 L 1120 -40 L 1120 310 L {x1} 320 L {x0} 360 L -40 450 Z" fill="#1e1820"/>'
    for k in range(10):
        yy = -10 + k * 46
        s += f'<path d="M -40 {yy + 40} L 1120 {yy}" stroke="#2e2630" stroke-width="8" opacity="0.7"/>'
    s += f'<path d="M {x0} 360 L {x0} 1300" stroke="#6a4a1e" stroke-width="14"/><path d="M {x0 - 6} 360 L {x0 - 6} 1300" stroke="#1b0f0a" stroke-width="3"/>'
    s += f'<path d="M {x0 - 50} 360 C {x0 - 24} 700, {x0 - 36} 1000, {x0 - 12} 1300 L {x0 + 46} 1300 C {x0 + 24} 1000, {x0 + 34} 700, {x0 + 12} 360 Z" fill="#1c2a5a" stroke="#0a0a14" stroke-width="3"/>'
    # the silk hanging: deep blue with gold lozenges and a red border
    by0, by1 = 480, 1190
    s += f'<rect x="-40" y="{by0}" width="{x0 - 40 + 40}" height="{by1 - by0}" fill="#1c2658"/>'
    for row in range(7):
        for col in range(9):
            cx = -10 + col * 90 + (45 if row % 2 else 0); cy = by0 + 60 + row * 96
            if cx < x0 - 60:
                s += (f'<path d="M {cx} {cy - 34} L {cx + 26} {cy} L {cx} {cy + 34} L {cx - 26} {cy} Z" fill="none" stroke="#c9a24a" stroke-width="4" opacity="0.85"/>'
                      f'<circle cx="{cx}" cy="{cy}" r="6" fill="#e8c060"/>')
    s += (f'<rect x="-40" y="{by0}" width="{x0}" height="26" fill="#8a1a1e"/><rect x="-40" y="{by1 - 26}" width="{x0}" height="26" fill="#8a1a1e"/>'
          f'<path d="M -40 {by0 + 26} L {x0 - 40} {by0 + 26} M -40 {by1 - 26} L {x0 - 40} {by1 - 26}" stroke="#e8c060" stroke-width="4"/>')
    # floor, rug, cushions, a carved chest
    s += f'<rect x="-40" y="1290" width="1160" height="{H - 1290}" fill="#2e2018"/>'
    s += (f'<path d="M -40 1320 L {x0 + 80} 1320 L {x0 + 200} {H} L -40 {H} Z" fill="url(#rugr)" stroke="#1a0806" stroke-width="3"/>'
          f'<path d="M -40 1356 L {x0 + 92} 1356" stroke="#e0b060" stroke-width="5" opacity="0.7"/>')
    for k in range(7):
        x = 30 + k * 105
        s += f'<path d="M {x} 1420 l 28 32 l -28 32 l -28 -32 Z" fill="#22306a" opacity="0.7"/><circle cx="{x}" cy="1452" r="6" fill="#e8c060" opacity="0.8"/>'
    for k, (cx, col) in enumerate(((80, "#2a6a6a"), (250, "#a8642a"), (420, "#6a2a5a"))):
        s += (f'<ellipse cx="{cx}" cy="1250" rx="92" ry="56" fill="{col}" stroke="#140a08" stroke-width="3"/>'
              f'<path d="M {cx - 60} 1240 Q {cx} 1220 {cx + 60} 1240" stroke="#e0b060" stroke-width="4" fill="none" opacity="0.8"/>')
    s += ('<rect x="540" y="1140" width="150" height="110" rx="8" fill="#6a3a1a" stroke="#1b0f0a" stroke-width="3"/>'
          '<path d="M 540 1176 L 690 1176" stroke="#e8c060" stroke-width="5"/><rect x="600" y="1186" width="30" height="34" rx="4" fill="#e8c060" stroke="#1b0f0a" stroke-width="2"/>'
          '<path d="M 556 1150 l 14 14 l 14 -14 M 646 1150 l 14 14 l 14 -14" stroke="#c9a24a" stroke-width="3" fill="none"/>')
    # the hanging brass lantern
    lx, ly = RICH_LAMP
    if lantern == "lit":
        s += (f'<path d="M {lx} 300 L {lx} {ly - 60}" stroke="#3a2414" stroke-width="4"/>'
              f'<path d="M {lx - 34} {ly - 60} L {lx + 34} {ly - 60} L {lx + 44} {ly + 30} L {lx} {ly + 70} L {lx - 44} {ly + 30} Z" fill="#c8922e" stroke="#1b0f0a" stroke-width="3"/>'
              f'<path d="M {lx - 20} {ly - 40} L {lx + 20} {ly - 40} L {lx + 26} {ly + 24} L {lx - 26} {ly + 24} Z" fill="#ffd27a" opacity="0.9"/>'
              + "".join(f'<circle cx="{lx - 16 + 16 * k}" cy="{ly - 10 + 12 * (k % 2)}" r="4" fill="#8a5a1a"/>' for k in range(3))
              + f'<circle cx="{lx}" cy="{ly}" r="90" fill="#ffb050" opacity="0.3" filter="url(#b20)"/>')
        s += f'<rect width="{W}" height="{H}" fill="url(#lamp)"/>'
    elif lantern == "dark":
        s += (f'<path d="M {lx} 300 L {lx} {ly - 60}" stroke="#3a2414" stroke-width="4"/>'
              f'<path d="M {lx - 34} {ly - 60} L {lx + 34} {ly - 60} L {lx + 44} {ly + 30} L {lx} {ly + 70} L {lx - 44} {ly + 30} Z" fill="#a8782a" stroke="#1b0f0a" stroke-width="3"/>'
              f'<path d="M {lx - 20} {ly - 40} L {lx + 20} {ly - 40} L {lx + 26} {ly + 24} L {lx - 26} {ly + 24} Z" fill="#4a3824" opacity="0.9"/>'
              + "".join(f'<circle cx="{lx - 16 + 16 * k}" cy="{ly - 10 + 12 * (k % 2)}" r="4" fill="#3a2a14"/>' for k in range(3)))
    if day:
        s += f'<rect width="{W}" height="{H}" fill="url(#dayl)"/>'
    return svg_render(s)


# ------------------------------------------------------------------ part 5: the father's grave outside the camp
GRAVE_HZ = 830           # grave_close(): the horizon (far dunes, the camp's tents small at the left)
GRAVE = (150, 910, 1062, 112)  # the father's new grave (grave_mound(), drawn by the scenes): x0, x1, base y, height (its top at y ~950)
GRAVE_HEAD = (228, 838)  # the top of its headstone (the head of the grave, at the left)
GRAVE_SEAT = (470, 1030) # a mourner sits behind the mound here (x, floor y) at scale ~0.52: hands on the mound at y 955-975
GRAVE_FRONT = 978        # grave_mound(part="front") is the mound below this line: drawn over the mourner, it hides the legs


def _mix(a, b, u):
    """a colour between two hex colours"""
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * u):02x}" for x, y in zip(a, b))


def old_grave(x, y, s, sand=("#d8a878", "#a87050"), stone=("#9a8a80", "#4a3a34")):
    """a small old grave: a low oval mound edged with stones, an upright stone at its head (left); base centre (x, y), scale s"""
    o = f'<ellipse cx="{x:.0f}" cy="{y + 4 * s:.0f}" rx="{180 * s:.0f}" ry="{20 * s:.0f}" fill="#000" opacity="0.16"/>'
    o += (f'<path d="M {x - 165 * s:.0f} {y:.0f} C {x - 120 * s:.0f} {y - 46 * s:.0f}, {x + 120 * s:.0f} {y - 46 * s:.0f}, {x + 165 * s:.0f} {y:.0f} Z" '
          f'fill="{sand[0]}" stroke="{stone[1]}" stroke-width="{max(1.0, 2.4 * s):.1f}"/>'
          f'<path d="M {x - 120 * s:.0f} {y - 22 * s:.0f} C {x - 60 * s:.0f} {y - 36 * s:.0f}, {x + 60 * s:.0f} {y - 36 * s:.0f}, {x + 120 * s:.0f} {y - 22 * s:.0f}" '
          f'stroke="#fff0d8" stroke-width="{max(1.0, 3 * s):.1f}" fill="none" opacity="0.35"/>')
    for k in range(9):
        u = k / 8
        sx = x - 160 * s + 320 * s * u
        sy = y - 4 * s * math.sin(math.pi * u)
        o += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{16 * s:.1f}" ry="{10 * s:.1f}" fill="{stone[0]}" stroke="{stone[1]}" stroke-width="{max(0.8, 2 * s):.1f}"/>'
    o += (f'<path d="M {x - 168 * s:.0f} {y:.0f} L {x - 172 * s:.0f} {y - 100 * s:.0f} Q {x - 156 * s:.0f} {y - 124 * s:.0f} {x - 134 * s:.0f} {y - 108 * s:.0f} '
          f'L {x - 128 * s:.0f} {y:.0f} Z" fill="{stone[0]}" stroke="{stone[1]}" stroke-width="{max(1.0, 2.4 * s):.1f}"/>')
    return o


def grave_close(pal="dusk"):
    """the burial ground of the Banu Amir on a low rise outside the camp, close, with a high horizon (GRAVE_HZ): the sky (dusk: the sun just
    gone down at the left; night: the moon and the stars), far dunes, the camp's tents small on the horizon at the left, a few old graves,
    a lone date palm at the right (trunk x ~950). The father's new grave is drawn by the scenes (grave_mound), so that a mourner can sit
    behind it."""
    night = pal == "night"
    s = "<defs>" + FILTERS + _sky(pal)
    gdefs, gs = _ground(GRAVE_HZ + 40, pal, 4500)
    s += gdefs + "</defs>"
    s += _sky_draw(pal)
    s += f'<path d="{ridge(W, GRAVE_HZ - 10, 30, 4501, rough=0.3)}" fill="{SAND[pal][0][1]}" opacity="0.8"/>'
    for i, (base, amp) in enumerate(((GRAVE_HZ + 10, 34), (GRAVE_HZ + 40, 44))):
        lit, shade = SAND[pal][i]
        s += _dune_row(4502 + i, base, amp, 380, 700, lit, shade, crest="#fff0d8" if not night else "#8a8aa8")
    hz = {"dawn": "#3a3a4a", "day": "#3a5a3a", "dusk": "#2a2232", "night": "#0c0e18"}[pal]
    r = random.Random(4504)
    for k in range(6):            # the camp far away at the left: palms and two small tents
        s += palm_silhouette(r.uniform(-20, 360), GRAVE_HZ + 36, r.uniform(60, 96), col=hz, lean=r.uniform(-0.1, 0.1), n=7)
    for tx0, tx1, th in ((30, 190, 30), (160, 300, 24), (300, 380, 18)):       # far black tents: low dark shapes with sagging roofs
        ty = GRAVE_HZ + 42
        s += (f'<path d="M {tx0} {ty} L {tx0 + 14} {ty - th} Q {(tx0 + tx1) / 2 - 20:.0f} {ty - th + 7} {(tx0 + tx1) / 2:.0f} {ty - th - 2} '
              f'Q {(tx0 + tx1) / 2 + 20:.0f} {ty - th + 7} {tx1 - 14} {ty - th} L {tx1} {ty} Z" fill="{hz}" opacity="0.9"/>')
    s += gs
    haze = {"dusk": "#ffc890", "night": "#4a4a70", "day": "#fff4dc", "dawn": "#ffe0c0"}[pal]
    s += f'<rect x="0" y="{GRAVE_HZ + 10}" width="{W}" height="70" fill="{haze}" opacity="{0.3 if not night else 0.2}" filter="url(#b20)"/>'
    sand = (SAND[pal][2][0], SAND[pal][3][1])
    stone = ("#9a8a80", "#4a3a34") if not night else ("#52526a", "#24242e")
    for x, y, sc in ((150, 912, 0.42), (395, 892, 0.3), (720, 896, 0.32), (860, 930, 0.44), (70, 968, 0.56), (1040, 985, 0.6)):
        s += old_grave(x, y, sc, sand=sand, stone=stone)
    trunk = ("#7a5a3a", "#5a3e26", "#a08058") if not night else ("#3a3444", "#262230", "#4e4858")
    leaf = ("#3e5a2a", "#2a4220", "#6a8a42") if not night else ("#232c34", "#171d24", "#34424c")
    s += date_palm(955, 1005, 760, lean=-0.07, seed=4505, trunk=trunk, leaf=leaf)
    if pal == "dusk":
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.12"/>'
    return svg_render(s)


def grave_mound(u=0.0, part="all"):
    """the father's new grave: a long low mound of sand edged with stones, an upright headstone at the left (GRAVE_HEAD), a small stone at
    the foot, a few desert flowers by the headstone. u 0..1: dusk to night colours. part "front": only the mound below GRAVE_FRONT (draw it
    over a person sitting behind the grave, so that the legs are hidden and the hands stay on top)."""
    x0, x1, yb, hh = GRAVE
    m = lambda a, b: _mix(a, b, u)
    lit, shade, dark = m("#c88c62", "#64627e"), m("#8a5442", "#42405a"), m("#4a2a20", "#22202c")
    st, st_d, st_hi = m("#a0928a", "#5a5a6c"), m("#4a3a34", "#22222c"), m("#e8d4c4", "#8a8aa4")
    mound = (f"M {x0} {yb} C {x0 + 50} {yb - 0.6 * hh:.0f}, {x0 + 180} {yb - 0.95 * hh:.0f}, {(x0 + x1) / 2:.0f} {yb - hh} "
             f"C {x1 - 180} {yb - 0.97 * hh:.0f}, {x1 - 50} {yb - 0.6 * hh:.0f}, {x1} {yb} Z")
    o = f'<defs><linearGradient id="gm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lit}"/><stop offset="1" stop-color="{shade}"/></linearGradient></defs>'
    body = f'<path d="{mound}" fill="url(#gm)" stroke="{dark}" stroke-width="3"/>'
    body += (f'<path d="M {x0 + 80} {yb - 0.62 * hh:.0f} C {x0 + 200} {yb - 0.92 * hh:.0f}, {x1 - 200} {yb - 0.94 * hh:.0f}, {x1 - 80} {yb - 0.62 * hh:.0f}" '
             f'stroke="{m("#fff0d8", "#a8a8c8")}" stroke-width="5" fill="none" opacity="0.45"/>')
    r = random.Random(4520)
    for k in range(60):           # little lumps and pebbles in the fresh earth
        px = r.uniform(x0 + 60, x1 - 60); py = r.uniform(yb - 0.8 * hh, yb - 14)
        body += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r.uniform(2, 6):.1f}" ry="{r.uniform(1.5, 3.5):.1f}" fill="{dark}" opacity="0.35"/>'
    stones = ""
    for k in range(23):           # stones along the foot of the mound
        v = k / 22
        sx = x0 + 6 + (x1 - x0 - 12) * v
        sy = yb - 6 + 10 * math.sin(math.pi * v) * 0.3 + r.uniform(-3, 3)
        rx = r.uniform(20, 28)
        stones += (f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{rx:.0f}" ry="{rx * 0.6:.0f}" fill="{st}" stroke="{st_d}" stroke-width="2.4"/>'
                   f'<ellipse cx="{sx - rx * 0.3:.0f}" cy="{sy - rx * 0.25:.0f}" rx="{rx * 0.45:.0f}" ry="{rx * 0.2:.0f}" fill="{st_hi}" opacity="0.45"/>')
    hx, hy = GRAVE_HEAD
    head = (f'<path d="M {hx - 44} {yb - 8} L {hx - 52} {hy + 34} Q {hx - 40} {hy - 8} {hx} {hy} Q {hx + 40} {hy + 2} {hx + 50} {hy + 40} '
            f'L {hx + 44} {yb - 4} Z" fill="{st}" stroke="{st_d}" stroke-width="3.4"/>'
            f'<path d="M {hx - 40} {hy + 40} Q {hx - 30} {hy + 6} {hx} {hy + 8}" stroke="{st_hi}" stroke-width="5" fill="none" opacity="0.6"/>'
            f'<path d="M {hx + 28} {hy + 50} L {hx + 30} {yb - 24}" stroke="{st_d}" stroke-width="3.4" opacity="0.5"/>')
    foot = (f'<path d="M {x1 - 70} {yb - 6} L {x1 - 72} {yb - 80} Q {x1 - 52} {yb - 100} {x1 - 32} {yb - 80} L {x1 - 30} {yb - 4} Z" '
            f'fill="{st}" stroke="{st_d}" stroke-width="3"/>')
    flowers = ""
    for k, (fx, fy) in enumerate(((hx + 66, yb - 60), (hx + 88, yb - 40), (hx + 56, yb - 30))):
        flowers += (f'<path d="M {fx} {fy} q 2 -14 -2 -26" stroke="{m("#5a7a3a", "#2e3e34")}" stroke-width="3" fill="none"/>'
                    + "".join(f'<ellipse cx="{fx - 2 + 7 * math.cos(a):.1f}" cy="{fy - 28 + 7 * math.sin(a):.1f}" rx="5" ry="3.4" '
                              f'transform="rotate({math.degrees(a):.0f},{fx - 2 + 7 * math.cos(a):.1f},{fy - 28 + 7 * math.sin(a):.1f})" fill="{m("#f4f0e4", "#b8b8cc")}"/>'
                              for a in [j * math.pi * 2 / 5 for j in range(5)])
                    + f'<circle cx="{fx - 2}" cy="{fy - 28}" r="3.4" fill="{m("#e8c040", "#8a8060")}"/>')
    shadow = f'<ellipse cx="{(x0 + x1) / 2:.0f}" cy="{yb + 4}" rx="{(x1 - x0) / 2 + 30:.0f}" ry="16" fill="#000" opacity="0.22"/>'
    if part == "front":
        cid = "gmf"
        return (o + f'<clipPath id="{cid}"><rect x="0" y="{GRAVE_FRONT}" width="{W}" height="{H - GRAVE_FRONT}"/></clipPath>'
                f'<g clip-path="url(#{cid})">{body}</g>' + stones)
    return o + shadow + body + stones + foot + head + flowers


# ------------------------------------------------------------------ part 6: the palm grove (Leyli's garden and the meeting); a rug close
GROVE_Y = 1090           # grove(): the foot of the garden's back wall, where the ground begins; people stand at feet y 1180-1700
GROVE_PALM = (880, 1262) # grove(): the base of the palm at the right where Leyli stands (beside it, x 700-820, feet y ~1250-1290)
GROVE_CHANNEL = lambda y: (540 + (y - GROVE_Y) * 0.04, 12 + (y - GROVE_Y) * 0.11)   # the water channel's centre x and half width at y


def grove(pal="dusk"):
    """the palm grove by Leyli's tents (her garden; the place of the meeting): a low mud-brick wall across the back (GROVE_Y) with palm
    crowns and far dunes beyond it, date palms at several depths (a big one at the left edge, one at the right where Leyli stands:
    GROVE_PALM), green grass and sand, a small water channel running from the wall's gap down the middle of the picture (GROVE_CHANNEL);
    pal dusk (the sun low at the left, long shadows to the right) or day; autumn (part 7): a hazy afternoon, dry grass, the palms' old
    fronds hanging brown, the bushes red and orange, a pomegranate tree with yellow leaves (AUTUMN_TREE), fallen leaves on the ground"""
    dusk = pal == "dusk"
    autumn = pal == "autumn"
    gg = [(0, "#b8a060" if not dusk else "#b07a52", 1), (0.35, "#8a9a52" if not dusk else "#8a6a46", 1), (1, "#6a7a3e" if not dusk else "#5a4234", 1)]
    wat = [(0, "#cfe4f0" if not dusk else "#f6b890", 1), (0.5, "#7aa8cc" if not dusk else "#c87a7a", 1), (1, "#3a5a8a" if not dusk else "#5a3a5a", 1)]
    if autumn:
        gg = [(0, "#c2a46a", 1), (0.35, "#a28a4e", 1), (1, "#705c38", 1)]
        wat = [(0, "#eee2cc", 1), (0.5, "#a2aab2", 1), (1, "#4e5a68", 1)]
    s = "<defs>" + FILTERS + _sky(pal) + lg("gg", gg)
    s += lg("wat", wat)
    s += "</defs>"
    s += _sky_draw(pal)
    # far dunes and a far grove on the horizon
    s += f'<path d="{ridge(W, 1000, 36, 4601, rough=0.3)}" fill="{SAND[pal][0][1]}" opacity="0.8"/>'
    s += _dune_row(4602, 1030, 46, 400, 760, SAND[pal][0][0], SAND[pal][0][1], crest="#fff0d8")
    hz = {"day": "#4a6a44", "dusk": "#3a2a3a", "autumn": "#7a7466"}[pal]
    r = random.Random(4603)
    for k in range(18):
        s += palm_silhouette(r.uniform(-40, W + 40), 1056 + r.uniform(-6, 6), r.uniform(120, 220), col=hz, lean=r.uniform(-0.12, 0.12), n=8)
    trunk = ("#7a5a3a", "#5a3e26", "#a08058") if not dusk else ("#6a4634", "#4a2e24", "#a0704e")
    leaf = ("#3e5a2a", "#2a4220", "#6a8a42") if not dusk else ("#3a4a2a", "#26321e", "#7a7a3e")
    if autumn:
        leaf = ("#6e6a30", "#4c4a24", "#a8984a")
    # palms behind the wall
    for x, h, ln, sd in ((150, 330, 0.05, 4604), (420, 300, -0.04, 4605), (700, 340, 0.06, 4606), (960, 300, -0.05, 4607)):
        s += date_palm(x, GROVE_Y - 30, h, lean=ln, seed=sd, trunk=trunk, leaf=leaf, n=9, dry=2 if autumn else 0)
    # the low mud-brick wall with a gap for the water
    wl, wd, wt = ("#d8b48a", "#a8805e", "#ecd2aa") if not dusk else ("#d09068", "#8a5848", "#f0b088")
    if autumn:
        wl, wd, wt = ("#d4b08a", "#a07e60", "#e8cca6")
    top = GROVE_Y - 92
    for x0, x1 in ((-40, 500), (580, 1120)):
        s += (f'<path d="M {x0} {GROVE_Y} L {x0} {top + 10} Q {x0} {top} {x0 + 10} {top} L {x1 - 10} {top} Q {x1} {top} {x1} {top + 10} L {x1} {GROVE_Y} Z" '
              f'fill="{wl}" stroke="#3a2418" stroke-width="3"/>'
              f'<path d="M {x0 + 4} {top + 6} L {x1 - 4} {top + 6}" stroke="{wt}" stroke-width="6" opacity="0.7"/>'
              f'<rect x="{x0}" y="{GROVE_Y - 24}" width="{x1 - x0}" height="24" fill="{wd}" opacity="0.5"/>')
        for row in range(3):                 # faint brick courses
            yy = top + 22 + row * 22
            for k in range(int((x1 - x0) / 46) + 1):
                xx = x0 + k * 46 + (23 if row % 2 else 0)
                if x0 + 4 < xx < x1 - 4:
                    s += f'<path d="M {xx} {yy} l 0 18" stroke="{wd}" stroke-width="2" opacity="0.45"/>'
            s += f'<path d="M {x0 + 4} {yy + 20} L {x1 - 4} {yy + 20}" stroke="{wd}" stroke-width="2" opacity="0.4"/>'
    # the ground
    s += f'<rect x="0" y="{GROVE_Y}" width="{W}" height="{H - GROVE_Y}" fill="url(#gg)"/>'
    for k in range(160):                     # grass blades, denser near the water
        y = r.uniform(GROVE_Y + 8, H); cx, hw = GROVE_CHANNEL(y)
        x = r.choice((r.uniform(-30, W + 30), cx + r.choice((-1, 1)) * (hw + r.uniform(4, 60))))
        sc = 0.5 + (y - GROVE_Y) / 520
        col = r.choice(("#5a7a32", "#6a8a3a", "#4a6a2a")) if not dusk else r.choice(("#5a5a2a", "#6a6430", "#4a4426"))
        if autumn:
            col = {"#5a7a32": "#a08a3a", "#6a8a3a": "#b0904a", "#4a6a2a": "#7a6a2e"}[col]
        for j in range(4):
            s += (f'<path d="M {x:.0f} {y:.0f} q {r.uniform(-6, 6) * sc:.1f} {-r.uniform(8, 14) * sc:.1f} {r.uniform(-14, 14) * sc:.1f} {-r.uniform(16, 30) * sc:.1f}" '
                  f'stroke="{col}" stroke-width="{1.8 * sc:.1f}" fill="none" opacity="0.85"/>')
    for k in range(40):                      # sandy patches and pebbles
        x = r.uniform(0, W); y = r.uniform(GROVE_Y + 20, H); rr = 3 + (y - GROVE_Y) * 0.008
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 6:.0f}" ry="{rr * 1.4:.0f}" fill="{SAND[pal][2][0]}" opacity="0.35"/>'
        s += f'<ellipse cx="{x + 20:.0f}" cy="{y + 8:.0f}" rx="{rr:.1f}" ry="{rr * 0.6:.1f}" fill="#5a4a3a" opacity="0.5"/>'
    # the water channel: wet edges, the water with the sky in it, a few glints
    left = [(GROVE_CHANNEL(y)[0] - GROVE_CHANNEL(y)[1], y) for y in range(GROVE_Y - 4, H + 40, 40)]
    right = [(GROVE_CHANNEL(y)[0] + GROVE_CHANNEL(y)[1], y) for y in range(GROVE_Y - 4, H + 40, 40)]
    edge = "M " + " L ".join(f"{a - 10 - (b - GROVE_Y) * 0.02:.0f} {b:.0f}" for a, b in left) + " L " + " L ".join(f"{a + 10 + (b - GROVE_Y) * 0.02:.0f} {b:.0f}" for a, b in right[::-1]) + " Z"
    s += f'<path d="{edge}" fill="#4a3a2a" opacity="0.55"/>'
    wpath = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in left) + " L " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in right[::-1]) + " Z"
    s += f'<path d="{wpath}" fill="url(#wat)"/>'
    for k in range(26):
        y = r.uniform(GROVE_Y + 20, H); cx, hw = GROVE_CHANNEL(y)
        x = cx + r.uniform(-0.6, 0.6) * hw; L = hw * r.uniform(0.2, 0.5)
        s += f'<path d="M {x - L:.0f} {y:.0f} L {x + L:.0f} {y:.0f}" stroke="#fff6e6" stroke-width="{1.5 + (y - GROVE_Y) * 0.003:.1f}" opacity="0.55"/>'
    # mid palms in the garden, then Leyli's palm (right) and the big one at the left edge
    if autumn:                               # a pomegranate tree in its autumn colours, between the left palms
        s += autumn_tree(*AUTUMN_TREE, seed=4630)
    s += date_palm(330, 1150, 430, lean=-0.03, seed=4610, trunk=trunk, leaf=leaf, dry=1 if autumn else 0)
    s += date_palm(1010, 1176, 520, lean=-0.05, seed=4611, trunk=trunk, leaf=leaf, dry=2 if autumn else 0)
    shadow = "#2a1a2a" if dusk else "#2a3a1a"
    if dusk or autumn:                       # long shadows of the palms to the right
        if autumn:
            shadow = "#3a2a1e"
        for bx, by, L in ((330, 1150, 520), (1010, 1176, 300), (GROVE_PALM[0], GROVE_PALM[1], 400), (60, 1500, 900)):
            s += f'<path d="M {bx - 14} {by} L {bx + L} {by + 40} L {bx + L} {by + 64} L {bx + 14} {by + 6} Z" fill="{shadow}" opacity="{0.16 if autumn else 0.22}" filter="url(#b6)"/>'
    else:
        for bx, by, w_ in ((330, 1150, 90), (1010, 1176, 110), (GROVE_PALM[0], GROVE_PALM[1], 150), (60, 1500, 220)):
            s += f'<ellipse cx="{bx + 20}" cy="{by + 8}" rx="{w_}" ry="{w_ * 0.16:.0f}" fill="{shadow}" opacity="0.25" filter="url(#b6)"/>'
    s += date_palm(GROVE_PALM[0], GROVE_PALM[1], 780, lean=-0.03, seed=4612, trunk=trunk, leaf=leaf, n=12, dry=3 if autumn else 0)
    s += date_palm(60, 1500, 1180, lean=0.07, seed=4613, trunk=trunk, leaf=leaf, n=12, dry=3 if autumn else 0)
    # a few low bushes along the wall: clusters of round leaves
    for bx in (90, 250, 650, 820):
        rb = random.Random(bx)
        dark_, mid_, hi_ = ("#3a5a26", "#4a6a2e", "#6a8a3a") if not dusk else ("#3a3a22", "#4a4a2a", "#6a6236")
        if autumn:
            dark_, mid_, hi_ = ("#7a2e16", "#b05a1e", "#e8a83a")
        for j in range(7):
            ox, oy, rr = rb.uniform(-50, 50), rb.uniform(-26, 6), rb.uniform(16, 26)
            s += f'<circle cx="{bx + ox:.0f}" cy="{GROVE_Y + oy:.0f}" r="{rr:.0f}" fill="{(dark_, mid_)[j % 2]}" stroke="#1b1a0a" stroke-width="1.6"/>'
        for j in range(4):
            ox, oy = rb.uniform(-40, 30), rb.uniform(-28, -6)
            s += f'<circle cx="{bx + ox:.0f}" cy="{GROVE_Y + oy:.0f}" r="9" fill="{hi_}" opacity="0.7"/>'
    if autumn:                               # fallen leaves on the grass and a few floating on the water
        s += fallen_leaves(4640)
        s += f'<rect x="0" y="{GROVE_Y - 160}" width="{W}" height="240" fill="#ffe0b0" opacity="0.16" filter="url(#b40)"/>'
        s += f'<rect width="{W}" height="{H}" fill="#a89074" opacity="0.08"/>'
    if dusk:
        s += f'<rect x="0" y="{GROVE_Y - 140}" width="{W}" height="220" fill="#ffc890" opacity="0.14" filter="url(#b40)"/>'
        s += f'<rect width="{W}" height="{H}" fill="#4a2a5a" opacity="0.10"/>'
    return svg_render(s)


AUTUMN_TREE = (250, 1140, 360)           # grove("autumn"): the pomegranate tree (base x, base y, height)
LEAF_COLS = ("#e8b43a", "#d88a2a", "#c0602a", "#a8441e", "#f0cc5a", "#b89a3a")


def leaf_svg(x, y, s, ang, col, op=1.0):
    """one small leaf (an almond shape with a midrib), its stem at (x, y), pointing at the angle ang (degrees, 0 = up)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.0f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="M 0 0 C -9 -8, -9 -22, 0 -32 C 9 -22, 9 -8, 0 0 Z" fill="{col}" stroke="#3a2010" stroke-width="1.6"/>'
            f'<path d="M 0 2 L 0 -28" stroke="#6a3a14" stroke-width="1.2" opacity="0.7"/></g>')


def autumn_tree(x, y, h, seed=0):
    """a small pomegranate tree in autumn: a crooked trunk, a few branches, yellow and orange leaves thinning out, red fruit"""
    r = random.Random(seed)
    o = f'<ellipse cx="{x + 30}" cy="{y + 6}" rx="{h * 0.32:.0f}" ry="{h * 0.05:.0f}" fill="#3a2a1e" opacity="0.22" filter="url(#b6)"/>'
    top = (x + h * 0.04, y - h * 0.42)
    o += (f'<path d="M {x - h * 0.05:.0f} {y} C {x - h * 0.02:.0f} {y - h * 0.15:.0f}, {x + h * 0.06:.0f} {y - h * 0.28:.0f}, {top[0] - h * 0.025:.0f} {top[1]:.0f} '
          f'L {top[0] + h * 0.025:.0f} {top[1]:.0f} C {x + h * 0.1:.0f} {y - h * 0.26:.0f}, {x + h * 0.04:.0f} {y - h * 0.14:.0f}, {x + h * 0.06:.0f} {y} Z" '
          f'fill="#5a3e2a" stroke="#1b0f0a" stroke-width="2.5"/>')
    tips = []
    for k, a in enumerate((-62, -30, -4, 24, 52)):
        ar = math.radians(a + r.uniform(-8, 8))
        L = h * r.uniform(0.36, 0.48)
        ex, ey = top[0] + math.sin(ar) * L, top[1] - math.cos(ar) * L
        mx, my = top[0] + math.sin(ar) * L * 0.5 + r.uniform(-12, 12), top[1] - math.cos(ar) * L * 0.55
        o += f'<path d="M {top[0]:.0f} {top[1]:.0f} Q {mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" stroke="#4a3220" stroke-width="{h * 0.022:.1f}" fill="none" stroke-linecap="round"/>'
        tips.append((ex, ey, mx, my))
    for ex, ey, mx, my in tips:              # leaf clusters round the tips and along the branches
        for j in range(26):
            u = r.uniform(0.35, 1.0)
            cx_, cy_ = mx + (ex - mx) * u + r.gauss(0, h * 0.07), my + (ey - my) * u + r.gauss(0, h * 0.06)
            o += leaf_svg(cx_, cy_, h / 300 * r.uniform(0.7, 1.0), r.uniform(-180, 180), r.choice(LEAF_COLS))
    for k in range(5):                       # pomegranates
        ex, ey, mx, my = tips[r.randrange(len(tips))]
        fx, fy = (ex + mx) / 2 + r.uniform(-20, 20), (ey + my) / 2 + r.uniform(4, 26)
        rr = h * 0.03
        o += (f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{rr:.1f}" fill="#b02a22" stroke="#3a0e0a" stroke-width="2"/>'
              f'<path d="M {fx - rr * 0.35:.1f} {fy - rr * 0.9:.1f} l {rr * 0.2:.1f} {-rr * 0.4:.1f} l {rr * 0.15:.1f} {rr * 0.3:.1f} l {rr * 0.15:.1f} {-rr * 0.3:.1f} '
              f'l {rr * 0.2:.1f} {rr * 0.4:.1f} Z" fill="#8a1e18" stroke="#3a0e0a" stroke-width="1.4"/>'
              f'<circle cx="{fx - rr * 0.35:.1f}" cy="{fy - rr * 0.3:.1f}" r="{rr * 0.3:.1f}" fill="#f07a5a" opacity="0.6"/>')
    return o


def fallen_leaves(seed, n=170):
    """leaves fallen on the garden's grass (bigger nearer the bottom) and a few floating on the water channel"""
    r = random.Random(seed)
    o = ""
    for k in range(n):
        y = r.uniform(GROVE_Y + 10, H)
        cx, hw = GROVE_CHANNEL(y)
        if r.random() < 0.35:                # gathered under the pomegranate tree and along the wall
            x = r.gauss(AUTUMN_TREE[0] + 20, 120); y = r.uniform(GROVE_Y + 6, AUTUMN_TREE[1] + 60)
        else:
            x = r.uniform(-20, W + 20)
        on_water = abs(x - GROVE_CHANNEL(y)[0]) < GROVE_CHANNEL(y)[1]
        if on_water and r.random() < 0.7:
            continue
        s_ = (0.45 + (y - GROVE_Y) / 700) * r.uniform(0.7, 1.1)
        o += leaf_svg(x, y, s_, r.uniform(40, 140) * r.choice((-1, 1)), r.choice(LEAF_COLS), op=0.92)
    return o


def rug_close(lamp=(820, 260)):
    """a rug seen from close above at night in lamplight (the warm light from `lamp`, outside the frame at the top right): red and
    indigo bands, a border of lozenges, a cushion's edge at the top left; a letter is written on it by the scenes (y 500-1000)"""
    s = "<defs>" + FILTERS + rg("rl", lamp[0], lamp[1], 1500, [(0, "#ffd08a", 0.0), (1, "#000", 0.55)]) + \
        rg("rl2", lamp[0], lamp[1], 900, [(0, "#ffb060", 0.35), (1, "#ffb060", 0)]) + "</defs>"
    s += f'<rect width="{W}" height="{H}" fill="#7a1a1a"/>'
    for k in range(9):
        y = -60 + k * 240
        s += (f'<rect x="-20" y="{y}" width="{W + 40}" height="64" fill="#1e2456"/>'
              f'<path d="M -20 {y + 6} L {W + 20} {y + 6} M -20 {y + 58} L {W + 20} {y + 58}" stroke="#e0b060" stroke-width="5" opacity="0.8"/>')
        for j in range(14):
            x = -20 + j * 84 + (42 if k % 2 else 0)
            s += f'<path d="M {x} {y + 32} l 22 -20 l 22 20 l -22 20 Z" fill="#c8a04a" opacity="0.85"/><circle cx="{x + 22}" cy="{y + 32}" r="5" fill="#7a1a1a"/>'
        for j in range(7):
            x = 40 + j * 160 + (80 if k % 2 else 0)
            s += f'<path d="M {x} {y + 150} l 34 -40 l 34 40 l -34 40 Z" fill="none" stroke="#e8c8a0" stroke-width="4" opacity="0.5"/>'
    r = random.Random(4620)
    for k in range(900):                     # the pile of the rug
        x, y = r.uniform(0, W), r.uniform(0, H)
        s += f'<path d="M {x:.0f} {y:.0f} l 0 4" stroke="{r.choice(("#000", "#fff"))}" stroke-width="1.4" opacity="0.08"/>'
    s += ('<path d="M -40 -40 L 380 -40 C 420 60, 380 160, 300 200 C 200 240, 60 230, -40 200 Z" fill="#2a4a7a" stroke="#0e0a08" stroke-width="4"/>'
          '<path d="M -20 170 C 80 196, 220 196, 300 170" stroke="#e0b060" stroke-width="6" fill="none" opacity="0.8"/>')
    s += f'<rect width="{W}" height="{H}" fill="url(#rl2)"/><rect width="{W}" height="{H}" fill="url(#rl)"/>'
    return svg_render(s)
