"""2D cartoon cast for the Babak film. Pure SVG generators.
Character local coords: origin at the base of the neck, +y down; feet at y = FEET (scaled by body scale)."""
import math, itertools, random

OUT = "#1b0f0a"
RIM = "#ffb877"
_uid = itertools.count()

def fmt(v): return f"{v:.1f}"
def lerp(a, b, t): return a + (b - a) * t
def P(pts): return " L ".join(f"{fmt(x)} {fmt(y)}" for x, y in pts)

def smooth_path(pts, closed=True):
    n = len(pts)
    d = f"M {fmt(pts[0][0])} {fmt(pts[0][1])} "
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C {fmt(c1[0])} {fmt(c1[1])}, {fmt(c2[0])} {fmt(c2[1])}, {fmt(p2[0])} {fmt(p2[1])} "
    return d + ("Z" if closed else "")

class Ctx:
    """per-character drawing context (line width and unique ids)"""
    def __init__(self, lw=1.0):
        self.lw = lw; self.id = next(_uid)
    def sw(self, w): return fmt(w * self.lw)
    def uid(self, name): return f"{name}{self.id}"

def rimmed(c, path, fill, rim=RIM, dx=3.0, dy=-1.5, sw=2.6, extra="", rim_on=True):
    r = f'<path d="{path}" fill="{rim}" transform="translate({dx},{dy})"/>' if rim_on else ""
    return r + f'<path d="{path}" fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(sw)}" stroke-linejoin="round" {extra}/>'

def bumpy(pts, amp, every=1):
    """insert outward bumps between points (curls / fur)"""
    out = []
    n = len(pts)
    cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        out.append((x0, y0))
        if i % every == 0:
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            vx, vy = mx - cx, my - cy; L = math.hypot(vx, vy) or 1
            out.append((mx + vx / L * amp, my + vy / L * amp))
    return out

# ============================================================== palettes / specs
SKINS = {
    "tan": ("#c98a5e", "#9a5f3f", "#e2a676"),
    "light": ("#d9a07a", "#ad7253", "#efbd96"),
    "olive": ("#b98256", "#8a5838", "#d49c70"),
    "old": ("#c08661", "#8f5a3e", "#d9a37f"),
    "pale": ("#e4c4ab", "#b9937c", "#f2dac6"),      # Leyli & Majnun part 7: Leyli grown pale with grief and fever
    "div": ("#6a7fb0", "#4a5c8c", "#93a8d4"),       # Hasan Kachal: the div's dusky blue hide (spec div=True)
    "div_old": ("#8e9c7c", "#66745a", "#b4c2a0"),   # Mah Pishani part 3: the old she-div of the well, mossy grey-green
}

def spec(**kw):
    base = dict(kind="man", skin="tan", hair="long_curly", hair_col="#17100c", beard="full", beard_col="#17100c",
                head="none", head_col="#7a5a3a", garment="tunic", col="#4a3017", col2="#2d1c0c", pattern="brocade",
                cloak=None, trousers="#2a2018", boots="#24150c", build=1.0, hs=1.0, bs=1.0, belt="#2b190c",
                sash=None, fur=None, grey=0.0, scarf_col="#2a3b6a", scarf_edge="#c9a24a", diadem=False, iris="#4a2a17")
    base.update(kw)
    return base

def pose(**kw):
    base = dict(turn=0.15, tilt=0.0, nod=0.0, blink=0.0, gx=0.2, gy=0.0, brow=0.0, furrow=0.3, mouth_o=0.0, mouth_w=1.0,
                smile=0.0, wind=0.4, breathe=0.0, armL=(8, 10), armR=(8, 10), legs="stand", phase=0.0, propL=None, propR=None,
                sad=0.0, chains=False, glow=0.0, red=0.0, red_reveal=1.0)
    base.update(kw)
    return base

# ============================================================== head parts
def _braid(c, spine, w0, w1, col, hi, tie=None, seg=15):
    """one plait along `spine` (a polyline from the root to the tip, any coords): a band tapering from w0 to w1 (half widths) with V-shaped
    plait marks and a highlight, and a ribbon tie with a little tassel at the tip (Hasan Kachal: Chehel Gis's forty braids)"""
    L_ = [0.0]
    for i in range(1, len(spine)):
        L_.append(L_[-1] + math.dist(spine[i - 1], spine[i]))
    tot = L_[-1] or 1.0

    def at(s_):
        for i in range(1, len(spine)):
            if s_ <= L_[i] or i == len(spine) - 1:
                f = (s_ - L_[i - 1]) / ((L_[i] - L_[i - 1]) or 1)
                (x0, y0), (x1, y1) = spine[i - 1], spine[i]
                dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy) or 1
                return x0 + dx * f, y0 + dy * f, dx / ln, dy / ln
        x, y = spine[-1]
        return x, y, 0.0, 1.0
    n = max(3, int(tot / seg))
    left, right, marks, his = [], [], [], []
    for k in range(n + 1):
        u = k / n
        x, y, tx, ty = at(u * tot)
        nx, ny = -ty, tx
        w = w0 + (w1 - w0) * u
        left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
        if 0 < k < n:
            a = (x + nx * w * 0.9 - tx * seg * 0.45, y + ny * w * 0.9 - ty * seg * 0.45)
            b = (x + tx * seg * 0.15, y + ty * seg * 0.15)
            e = (x - nx * w * 0.9 - tx * seg * 0.45, y - ny * w * 0.9 - ty * seg * 0.45)
            marks.append(f"M {fmt(a[0])} {fmt(a[1])} L {fmt(b[0])} {fmt(b[1])} L {fmt(e[0])} {fmt(e[1])}")
            his.append(f"M {fmt(x + nx * w * 0.55 - tx * seg * 0.1)} {fmt(y + ny * w * 0.55 - ty * seg * 0.1)} "
                       f"L {fmt(x + nx * w * 0.15 + tx * seg * 0.2)} {fmt(y + ny * w * 0.15 + ty * seg * 0.2)}")
    d = "M " + P(left + right[::-1]) + " Z"
    o = (f'<path d="{d}" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}" stroke-linejoin="round"/>'
         f'<path d="{" ".join(marks)}" stroke="{OUT}" stroke-width="{c.sw(1.6)}" fill="none" opacity="0.75"/>'
         f'<path d="{" ".join(his)}" stroke="{hi}" stroke-width="{c.sw(2.4)}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    if tie:
        x, y, tx, ty = at(tot)
        nx, ny = -ty, tx
        o += (f'<path d="M {fmt(x + nx * w1 * 1.5)} {fmt(y + ny * w1 * 1.5)} L {fmt(x - nx * w1 * 1.5)} {fmt(y - ny * w1 * 1.5)}" stroke="{OUT}" '
              f'stroke-width="{c.sw(9)}" stroke-linecap="round"/><path d="M {fmt(x + nx * w1 * 1.5)} {fmt(y + ny * w1 * 1.5)} L {fmt(x - nx * w1 * 1.5)} '
              f'{fmt(y - ny * w1 * 1.5)}" stroke="{tie}" stroke-width="{c.sw(6)}" stroke-linecap="round"/>'
              f'<path d="M {fmt(x)} {fmt(y)} L {fmt(x + tx * w1 * 3.4 - nx * w1 * 0.8)} {fmt(y + ty * w1 * 3.4 - ny * w1 * 0.8)} M {fmt(x)} {fmt(y)} '
              f'L {fmt(x + tx * w1 * 3.6 + nx * w1 * 0.6)} {fmt(y + ty * w1 * 3.6 + ny * w1 * 0.6)}" stroke="{col}" stroke-width="{c.sw(3.2)}" stroke-linecap="round"/>')
    return o


def _spine(x0, y0, x1, y1, bend, n=10):
    """a hanging braid's spine: from the root (x0, y0) down to the tip (x1, y1), bowed sideways by `bend` in the middle"""
    out = []
    for k in range(n + 1):
        u = k / n
        out.append((x0 + (x1 - x0) * u ** 1.25 + bend * math.sin(math.pi * u), y0 + (y1 - y0) * u))
    return out


def braids_back(c, S, p, t):
    """Chehel Gis (hair "braids40"): the long plaits hanging down her back to below the knees, fanning out so they show at both sides of the
    body (head coords: drawn behind the neck and the body), with gold ties; they swing with the wind and the turn of the head"""
    col = S["hair_col"]; hi = S.get("hair_hi", "#4a3a34"); tie = S.get("braid_tie", "#e8b84e")
    wind = p.get("wind", 0.4); s = p["turn"]; L = S.get("braid_len", 1.0)
    o = (f'<path d="{smooth_path([(-118, -150), (-122, -250), (-96, -330), (-40, -368), (40, -368), (96, -330), (122, -250), (118, -150), (70, -110), (-70, -110)])}" '
         f'fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>')
    roots = (-92, -70, -48, -26, 26, 48, 70, 92, -8, 8)
    for i, rx in enumerate(roots):
        side = -1 if rx < 0 else 1
        k = abs(rx) / 92
        x1 = rx * 1.7 + side * 40 + (60 * k if abs(rx) > 60 else 0) * side - 26 * s
        y1 = (760 + 120 * (1 - k) - (60 if i >= 8 else 0)) * L
        sway = 10 * wind * math.sin(t * 1.6 + i * 0.8) - 18 * s
        sp = _spine(rx, -170, x1 + sway, y1, side * (14 + 10 * k), 12)
        o += _braid(c, sp, 15, 10, col, hi, tie, seg=17)
    return o


def braids_front(c, S, p, t):
    """Chehel Gis: three plaits on each side coming from under the hair at the jaw, falling over the shoulders and the chest (drawn over the
    body, head coords)"""
    col = S["hair_col"]; hi = S.get("hair_hi", "#4a3a34"); tie = S.get("braid_tie", "#e8b84e")
    wind = p.get("wind", 0.4); s = p["turn"]; L = S.get("braid_len", 1.0)
    o = ""
    for side in (-1, 1):
        for j in range(3):
            x0 = side * (76 + 12 * j) + 10 * s
            sway = 6 * wind * math.sin(t * 1.9 + side + j) + 16 * s
            x1 = side * (62 + 24 * j) + sway
            y1 = (300 + 44 * j) * L
            sp = _spine(x0, -150 + 8 * j, x1, y1, side * (34 + 10 * j), 9)
            o += _braid(c, sp, 13 - j, 9 - j * 0.6, col, hi, tie, seg=15)
    return o


def _pearls(c, pts, k, t):
    """small pearls caught in hair (Mah Pishani part 3: the div's hair "full of pearls"): pts [(x, y, r)], k 0..1 how many show / how bright"""
    if k <= 0.01:
        return ""
    o = ""
    n = len(pts)
    for i, (x, y, r) in enumerate(pts):
        a = max(0.0, min(1.0, k * 1.6 - i / n * 0.6))
        if a <= 0:
            continue
        tw = 0.6 + 0.4 * math.sin(t * 5.3 + i * 1.9)
        o += (f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r + 2.2)}" fill="{OUT}" opacity="{0.6 * a:.2f}"/>'
              f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="#f6f2ea" opacity="{a:.2f}"/>'
              f'<circle cx="{fmt(x + r * 0.15)}" cy="{fmt(y + r * 0.2)}" r="{fmt(r * 0.7)}" fill="#e4dccc" opacity="{0.6 * a:.2f}"/>'
              f'<circle cx="{fmt(x - r * 0.35)}" cy="{fmt(y - r * 0.35)}" r="{fmt(r * 0.32)}" fill="#ffffff" opacity="{a * tw:.2f}"/>')
    return o


_WILD_BACK_PEARLS = [(-210, -160, 9), (-190, 40, 8), (205, -110, 9), (226, -10, 8), (-150, -330, 8), (150, -350, 9), (-236, -60, 7),
                     (190, 110, 8), (-150, 120, 7), (236, -230, 7)]
_WILD_TOP_PEARLS = [(-70, -330, 9), (10, -370, 10), (80, -340, 9), (-100, -270, 8), (110, -280, 8), (40, -310, 7), (-30, -300, 7)]


def _lock(c, x0, y0, cx, cy, x1, y1, w0, col, n=9):
    """one pointed lock of hair: a tapered quadratic curve from (x0, y0) (w0 wide) through the control (cx, cy) to a point at (x1, y1)"""
    L, R = [], []
    for k in range(n + 1):
        u = k / n
        x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1; y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1
        dx = 2 * (1 - u) * (cx - x0) + 2 * u * (x1 - cx); dy = 2 * (1 - u) * (cy - y0) + 2 * u * (y1 - cy)
        ln = math.hypot(dx, dy) or 1
        w = w0 * (1 - u) ** 0.85
        L.append((x - dy / ln * w, y + dx / ln * w)); R.append((x + dy / ln * w, y - dx / ln * w))
    return f'<path d="M {P(L + R[::-1])} Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.2)}" stroke-linejoin="round"/>'


def wild_back(c, S, p, t):
    """the old she-div's wild grey hair behind the face (hair "wild", head coords): a big messy mop that puffs out at the sides and falls
    to the shoulders, locks hanging from its edge (they sway with the wind), a few flyaway strands on top; pose pearls 0..1 sets pearls in it"""
    col = S["hair_col"]; hi = S.get("hair_hi", "#ecebe6"); wind = p.get("wind", 0.4); s = p["turn"]; ox = -14 * s
    dark = S.get("hair_dark", "#8e8a80")
    r = random.Random(47)
    o = ""
    edge = [(-150, 190), (-232, 130), (-262, 24), (-268, -92), (-252, -206), (-222, -302), (-170, -380), (-92, -430), (0, -444), (92, -430),
            (170, -380), (222, -302), (252, -206), (268, -92), (262, 24), (232, 130), (150, 190)]
    for i in range(len(edge) - 1):              # locks hanging from the edge of the mop, pointing out and down
        (xa, ya), (xb, yb) = edge[i], edge[i + 1]
        for j in range(2):
            u = (j + 0.5) / 2
            bx, by = xa + (xb - xa) * u, ya + (yb - ya) * u
            sd = -1 if bx < 0 else 1
            top = by < -330
            L_ = r.uniform(40, 80) if top else r.uniform(80, 150) * (1.15 if by > -100 else 0.9)
            ang = math.atan2(by + 150, bx)          # outward from the middle of the head
            ux, uy = math.cos(ang), math.sin(ang)
            droop = 0.15 if top else 0.75
            ex = bx + ux * L_ * (1 - droop * 0.5) + (8 + 12 * max(0.0, (by + 200) / 400)) * wind * math.sin(t * 1.8 + i + j)
            ey = by + uy * L_ * (1 - droop) + droop * L_
            cx_ = bx + ux * L_ * 0.55 + sd * r.uniform(-14, 14); cy_ = by + uy * L_ * 0.55 + droop * L_ * 0.2
            o += _lock(c, bx + ox, by, cx_ + ox, cy_, ex + ox, ey, r.uniform(24, 34), dark if (i + j) % 3 == 0 else col)
    pts = [(x + ox + 5 * wind * math.sin(t * 1.9 + i * 1.3) * max(0.0, (y + 200) / 400), y) for i, (x, y) in enumerate(edge)]
    body = bumpy(pts, 12)[:-1] + [(70, 160), (0, 150), (-70, 160)]
    o += rimmed(c, smooth_path(body), col, dx=3, dy=-2)
    for k in range(16):                        # strands in the mass, flowing down the sides
        sd = -1 if k % 2 else 1
        y0 = r.uniform(-380, 60); x0 = sd * r.uniform(150, 230) * (0.75 if y0 < -300 else 1.0)
        L_ = r.uniform(70, 130)
        x1 = x0 + sd * r.uniform(5, 25); y1 = y0 + L_
        o += (f'<path d="M {fmt(x0 + ox)} {fmt(y0)} Q {fmt((x0 + x1) / 2 + sd * 16 + ox)} {fmt((y0 + y1) / 2)} {fmt(x1 + ox)} {fmt(y1)}" '
              f'stroke="{hi if k % 3 else dark}" stroke-width="{c.sw(3)}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    pr = [(x + ox, y, rr) for x, y, rr in _WILD_BACK_PEARLS]
    return o + _pearls(c, pr, p.get("pearls", 0.0), t)


def wild_top(c, S, p, t):
    """the old she-div's shaggy grey fringe over the top of her head, pointed locks falling over the forehead (hair "wild", over the face)"""
    col = S["hair_col"]; hi = S.get("hair_hi", "#ecebe6"); wind = p.get("wind", 0.4); s = p["turn"]; sx = 8 * s
    dark = S.get("hair_dark", "#8e8a80")
    top = [(-116, -232), (-130, -300), (-104, -364), (-50, -404), (sx + 10, -414), (78, -396), (124, -352), (134, -286), (118, -232)]
    d = smooth_path(bumpy(top, 15)[:-1] + [(70, -252), (sx, -262), (-70, -252)])
    o = ""
    for i, (x0, ex, ey, w0) in enumerate(((-84, -112, -214, 20), (-44, -70, -228, 18), (0, 22, -234, 17), (44, 70, -230, 18), (84, 112, -214, 20))):
        sw_ = 4 * wind * math.sin(t * 2.2 + i)  # messy locks over the forehead, swept to the sides (they stop above the brows); their
        y0 = -300                               # roots are hidden under the fringe, drawn over them
        o += _lock(c, x0 + sx, y0, (x0 + ex) / 2 + sx + (8 if ex < x0 else -8), -262, ex + sx + sw_, ey, w0, col if i % 2 == 0 else dark, n=8)
    o += rimmed(c, d, col, dx=3, dy=-2)
    for k, (x0, y0, x1, y1) in enumerate(((-90, -330, -40, -268), (-30, -384, 10, -280), (40, -384, 60, -276), (96, -330, 100, -258))):
        o += (f'<path d="M {fmt(x0 + sx)} {fmt(y0)} Q {fmt((x0 + x1) / 2 + 16 + sx)} {fmt((y0 + y1) / 2)} {fmt(x1 + sx)} {fmt(y1)}" stroke="{hi}" '
              f'stroke-width="{c.sw(3.2)}" fill="none" stroke-linecap="round" opacity="0.75"/>')
    pr = [(x + sx, y, rr) for x, y, rr in _WILD_TOP_PEARLS]
    return o + _pearls(c, pr, p.get("pearls", 0.0), t)


def hair_back(c, S, p, t):
    st = S["hair"]
    if st == "braids40":
        return braids_back(c, S, p, t)
    if st == "wild":
        return wild_back(c, S, p, t)
    if st not in ("long_curly", "teen_curly") or S["head"] == "scarf":
        return ""
    wind = p["wind"]
    L = [(-96, -250), (-118, -214), (-126, -172), (-138, -128), (-136, -86), (-150, -46), (-148, -6), (-166, 30), (-160, 70), (-186, 96)]
    R = [(96, -250), (116, -214), (124, -172), (134, -128), (130, -86), (142, -46), (138, -6), (152, 28), (140, 62), (150, 88)]
    if st == "teen_curly":
        L = L[:6] + [(-132, -20)]; R = R[:6] + [(126, -20)]
    def wv(pts, ph):
        n = len(pts); out = []
        for i, (x, y) in enumerate(pts):
            f = (i / (n - 1)) ** 1.6
            out.append((x - 10 * wind * f * (1.6 + math.sin(t * 3.1 + i * 0.9 + ph)) , y + 3 * wind * f * math.sin(t * 2.3 + i)))
        return out
    L = wv(L, 0.0); R = wv(R, 1.3)
    def curl_edge(pts, side):
        out = []
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            out.append((x0, y0)); out.append(((x0 + x1) / 2 + side * 11, (y0 + y1) / 2))
        out.append(pts[-1]); return out
    yb = L[-1][1] + 18
    pts = curl_edge(L, -1) + [(L[-1][0] + 40, yb + 6), (0, yb + 10), (R[-1][0] - 30, yb)] + list(reversed(curl_edge(R, 1)))
    d = smooth_path(pts)
    hi = S.get("hair_hi", "#3b2a1f")
    strands = ""
    for i, (x0, y0, x1, y1) in enumerate([(-112, -150, -132, yb - 50), (110, -150, 122, yb - 60)]):
        sw_ = 6 * math.sin(t * 2.6 + i)
        strands += (f'<path d="M {x0} {y0} C {x0-14+sw_} {y0+60}, {x1+14+sw_} {y1-60}, {fmt(x1+sw_-16*wind)} {y1}" '
                    f'stroke="{hi}" stroke-width="{c.sw(3)}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    return rimmed(c, d, S["hair_col"], dx=3.5, dy=-1) + strands

def face_d(S, p):
    """the outline of the face (head coords)"""
    s = p["turn"]; k = S["kind"]
    if k == "woman":
        return (f"M -88 -262 C -94 -210, -96 -168, -88 -130 C -80 -98, -50 -66, {fmt(4*s)} -60 C 52 -66, 80 -98, 88 -130 "
                f"C 96 -168, 94 -210, 88 -262 Z")
    if k == "boy":
        return (f"M -94 -262 C -102 -214, -104 -166, -96 -132 C -86 -98, -54 -72, {fmt(4*s)} -68 C 58 -72, 88 -98, 96 -132 "
                f"C 104 -166, 102 -214, 94 -262 Z")
    return (f"M -94 -262 C -100 -205, -102 -160, -94 -122 C -86 -88, -56 -58, {fmt(4*s)} -52 "
            f"C 60 -58, 88 -88, 96 -122 C 104 -160, 102 -205, 96 -262 Z")

def face_shape(c, S, p):
    sk, sh, hi = SKINS[S["skin"]]
    s = p["turn"]; k = S["kind"]
    d = face_d(S, p)
    gid = c.uid("fg")
    out = rimmed(c, d, sk, dx=3, dy=-1)
    out += (f'<defs><linearGradient id="{gid}" x1="-100" y1="0" x2="100" y2="0" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{sh}" stop-opacity="0.75"/><stop offset="0.38" stop-color="{sh}" stop-opacity="0.0"/>'
            f'<stop offset="1" stop-color="{sh}" stop-opacity="0.0"/></linearGradient></defs><path d="{d}" fill="url(#{gid})"/>')
    out += f'<path d="M 70 -240 C 90 -200, 94 -160, 88 -128" stroke="{hi}" stroke-width="{c.sw(5)}" fill="none" stroke-linecap="round" opacity="0.6"/>'
    if S["head"] not in ("none",) or S["hair"] in ("short", "boy_curly", "teen_curly", "long_curly", "braids40"):
        out += '<path d="M -94 -252 C -40 -258, 40 -258, 94 -252 L 94 -228 C 40 -236, -40 -236, -94 -228 Z" fill="#7a4630" opacity="0.35"/>'
    blush = 0.32 if k in ("woman", "boy") else 0.22
    out += (f'<ellipse cx="{fmt(56+6*s)}" cy="-150" rx="22" ry="12" fill="#e07a6a" opacity="{blush}"/>'
            f'<ellipse cx="{fmt(-52+6*s)}" cy="-150" rx="20" ry="11" fill="#c0705a" opacity="{blush*0.6:.2f}"/>')
    if k == "old" or S.get("wrinkles"):
        out += (f'<path d="M -60 -232 C -30 -238, 30 -238, 60 -232 M -50 -220 C -20 -225, 20 -225, 50 -220" stroke="{sh}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.8"/>'
                f'<path d="M -70 -170 l -10 6 M -70 -164 l -9 9 M 72 -170 l 10 6 M 72 -164 l 9 9" stroke="{sh}" stroke-width="{c.sw(2)}" opacity="0.8"/>')
    if S.get("wrinkles"):      # an old woman (Khosrow & Shirin part 8): folds from the nose to the mouth, lines under the eyes, a thin chin line
        out += (f'<path d="M {fmt(-30+8*s)} -134 C {fmt(-42+8*s)} -118, {fmt(-44+8*s)} -104, {fmt(-38+8*s)} -92 M {fmt(34+8*s)} -134 C {fmt(46+8*s)} -118, '
                f'{fmt(48+8*s)} -104, {fmt(42+8*s)} -92" stroke="{sh}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.85"/>'
                f'<path d="M -54 -154 C -46 -148, -30 -148, -22 -152 M 26 -152 C 34 -148, 50 -148, 58 -154" stroke="{sh}" stroke-width="{c.sw(1.8)}" fill="none" opacity="0.7"/>'
                f'<path d="M {fmt(-16+8*s)} -66 C {fmt(-6+8*s)} -62, {fmt(8+8*s)} -62, {fmt(18+8*s)} -66" stroke="{sh}" stroke-width="{c.sw(1.8)}" fill="none" opacity="0.6"/>')
    return out

def ears(c, S, p):
    if S["head"] in ("scarf", "kufiya") or S["hair"] in ("long_curly", "braids40", "wild"):
        return ""
    sk, sh, hi = SKINS[S["skin"]]
    o = ""
    for side in (-1, 1):
        x = side * (98 + (2 if S["kind"] == "boy" else 0))
        d = f"M {x} -196 C {x+side*22} -204, {x+side*24} -160, {x+side*4} -146 Z"
        o += rimmed(c, d, sk, dx=2, dy=-1, sw=2.2) + f'<path d="M {x+side*6} -186 C {x+side*14} -182, {x+side*14} -166, {x+side*6} -160" stroke="{sh}" stroke-width="{c.sw(2)}" fill="none"/>'
    return o

def eye(c, S, cx, cy, w, blink, gx, gy, side, sad=0.0):
    k = S["kind"]
    big = 1.12 if k == "boy" else (1.04 if k == "woman" else 1.0)
    hw = 23 * w * big
    if blink > 0.86:
        return (f'<path d="M {fmt(cx-hw-2)} {fmt(cy+1)} C {fmt(cx-hw*0.4)} {fmt(cy+7)}, {fmt(cx+hw*0.4)} {fmt(cy+7)}, {fmt(cx+hw+2)} {fmt(cy)}" '
                f'stroke="{OUT}" stroke-width="{c.sw(4.2)}" fill="none" stroke-linecap="round"/>' +
                (f'<path d="M {fmt(cx+side*hw)} {fmt(cy+2)} l {fmt(side*7)} 3" stroke="{OUT}" stroke-width="{c.sw(2.6)}" stroke-linecap="round"/>' if k == "woman" else ""))
    o = 1 - blink
    top = cy + 1 - 12 * o * big
    al = (f"M {fmt(cx-hw)} {fmt(cy+1)} C {fmt(cx-hw*0.55)} {fmt(top)}, {fmt(cx+hw*0.45)} {fmt(top-1)}, {fmt(cx+hw)} {fmt(cy-1)} "
          f"C {fmt(cx+hw*0.5)} {fmt(cy+8*o*big+1)}, {fmt(cx-hw*0.5)} {fmt(cy+8*o*big+1)}, {fmt(cx-hw)} {fmt(cy+1)} Z")
    cid = c.uid(f"ec{side+1}")
    r = 11.5 * min(1, w + 0.1) * big
    ix, iy = cx + gx * 8 * w, cy - 1 + gy * 4
    out = (f'<clipPath id="{cid}"><path d="{al}"/></clipPath><path d="{al}" fill="#f4ece2"/>'
           f'<g clip-path="url(#{cid})">'
           f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="{fmt(r)}" fill="{S["iris"]}"/>'
           f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="{fmt(r*0.63)}" fill="#2a170c"/>'
           f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="{fmt(r*0.38)}" fill="#090403"/>'
           f'<circle cx="{fmt(ix+3.2)}" cy="{fmt(iy-3.4)}" r="{fmt(2.6*big)}" fill="#fff"/>'
           f'<path d="M {fmt(cx-hw)} {fmt(cy-16)} L {fmt(cx+hw)} {fmt(cy-16)} L {fmt(cx+hw)} {fmt(top+5)} L {fmt(cx-hw)} {fmt(top+5)} Z" fill="#000" opacity="0.18"/>'
           f'</g>'
           f'<path d="M {fmt(cx-hw-2)} {fmt(cy+2)} C {fmt(cx-hw*0.55)} {fmt(top-1)}, {fmt(cx+hw*0.45)} {fmt(top-2)}, {fmt(cx+hw+3)} {fmt(cy-2)}" '
           f'stroke="{OUT}" stroke-width="{c.sw(4.6)}" fill="none" stroke-linecap="round"/>')
    if k == "woman" or S.get("lashes"):
        out += f'<path d="M {fmt(cx+side*(hw+1))} {fmt(cy-2)} l {fmt(side*9)} -6 M {fmt(cx+side*(hw-4))} {fmt(top+3)} l {fmt(side*6)} -7" stroke="{OUT}" stroke-width="{c.sw(2.8)}" stroke-linecap="round"/>'
    else:
        out += f'<path d="M {fmt(cx+side*(hw+1))} {fmt(cy-1)} l {fmt(side*6)} -4" stroke="{OUT}" stroke-width="{c.sw(3)}" stroke-linecap="round"/>'
    sk, sh, hi = SKINS[S["skin"]]
    out += (f'<path d="M {fmt(cx-hw*0.8)} {fmt(top-6)} C {fmt(cx-hw*0.3)} {fmt(top-12)}, {fmt(cx+hw*0.4)} {fmt(top-12)}, {fmt(cx+hw*0.85)} {fmt(top-5)}" '
            f'stroke="#7a4630" stroke-width="{c.sw(2.2)}" fill="none" stroke-linecap="round" opacity="0.7"/>'
            f'<path d="M {fmt(cx-hw*0.7)} {fmt(cy+8*o+3)} C {fmt(cx-hw*0.2)} {fmt(cy+9*o+5)}, {fmt(cx+hw*0.3)} {fmt(cy+9*o+5)}, {fmt(cx+hw*0.75)} {fmt(cy+8*o+2)}" '
            f'stroke="{sh}" stroke-width="{c.sw(2.2)}" fill="none" stroke-linecap="round"/>')
    if sad > 0.05:
        out += f'<path d="M {fmt(cx-hw*0.5)} {fmt(cy+12)} C {fmt(cx)} {fmt(cy+16)}, {fmt(cx+hw*0.5)} {fmt(cy+15)}, {fmt(cx+hw*0.6)} {fmt(cy+12)}" stroke="#bfe0f0" stroke-width="{c.sw(3)}" fill="none" opacity="{min(0.9,sad):.2f}"/>'
    return out

def brow(c, S, cx, cy, side, raise_, furrow, sad=0.0):
    k = S["kind"]
    th = {"woman": 0.55, "boy": 0.75, "old": 0.9}.get(k, 1.0) * S.get("brow_k", 1.0)
    col = "#e9e3da" if k == "old" else S["hair_col"]
    y = cy - 6 * raise_
    inner = 7 * furrow - 8 * sad
    xo, xi = cx + side * 30, cx - side * 26
    d = (f"M {fmt(xo)} {fmt(y+6)} C {fmt(cx+side*14)} {fmt(y-10)}, {fmt(cx-side*8)} {fmt(y-11+inner*0.3)}, {fmt(xi)} {fmt(y-3+inner)} "
         f"L {fmt(xi)} {fmt(y-3+inner+9*th)} C {fmt(cx-side*8)} {fmt(y-11+inner*0.3+10*th)}, {fmt(cx+side*12)} {fmt(y-10+10*th)}, {fmt(xo)} {fmt(y+6+5*th)} Z")
    return f'<path d="{d}" fill="{col}" stroke="{col}" stroke-width="{c.sw(1)}"/>'

def nose(c, S, p):
    sk, sh, hi = SKINS[S["skin"]]
    s = p["turn"]; bx, tx = 8 * s, 16 * s
    if S.get("div"):        # Hasan Kachal: the div's big broad nose with flaring nostrils
        return (f'<path d="M {fmt(-12 + bx)} -196 C {fmt(-16 + bx)} -170, {fmt(-34 + tx)} -150, {fmt(-40 + tx)} -132 C {fmt(-42 + tx)} -116, {fmt(-26 + tx)} -110, '
                f'{fmt(-14 + tx)} -116 C {fmt(-6 + tx)} -110, {fmt(6 + tx)} -110, {fmt(14 + tx)} -116 C {fmt(26 + tx)} -110, {fmt(42 + tx)} -116, {fmt(40 + tx)} -132 '
                f'C {fmt(34 + tx)} -150, {fmt(16 + bx)} -170, {fmt(12 + bx)} -196 Z" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M {fmt(-40 + tx)} -132 C {fmt(-42 + tx)} -116, {fmt(-26 + tx)} -110, {fmt(-14 + tx)} -116 L {fmt(-12 + tx)} -130 Z" fill="{sh}" opacity="0.7"/>'
                f'<ellipse cx="{fmt(-18 + tx)}" cy="-124" rx="8" ry="5" fill="#1a1020"/><ellipse cx="{fmt(18 + tx)}" cy="-124" rx="8" ry="5" fill="#1a1020"/>'
                f'<path d="M {fmt(6 + tx)} -180 C {fmt(12 + tx)} -166, {fmt(20 + tx)} -152, {fmt(24 + tx)} -142" stroke="{hi}" stroke-width="{c.sw(4)}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    sz = 0.82 if S["kind"] in ("woman", "boy") else 1.0
    yt = -133 + (1 - sz) * 30
    return (f'<path d="M {fmt(-8+bx)} -190 C {fmt(-12+bx)} -168, {fmt(-18*sz+tx)} {fmt(yt+13)}, {fmt(-20*sz+tx)} {fmt(yt)} '
            f'C {fmt(-12*sz+tx)} {fmt(yt+8)}, {fmt(-3+tx)} {fmt(yt+9)}, {fmt(2+tx)} {fmt(yt+6)} C {fmt(-6+tx)} {fmt(yt-7)}, {fmt(-4+bx)} -170, {fmt(-2+bx)} -190 Z" fill="{sh}" opacity="0.7"/>'
            f'<path d="M {fmt(-19*sz+tx)} {fmt(yt)} C {fmt(-14*sz+tx)} {fmt(yt+10)}, {fmt(10*sz+tx)} {fmt(yt+12)}, {fmt(18*sz+tx)} {fmt(yt+1)}" stroke="#6e3f28" stroke-width="{c.sw(3)}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{fmt(-9*sz+tx)}" cy="{fmt(yt+5)}" rx="{fmt(4.5*sz)}" ry="2.6" fill="#4a2414"/><ellipse cx="{fmt(9*sz+tx)}" cy="{fmt(yt+5)}" rx="{fmt(4.5*sz)}" ry="2.6" fill="#4a2414"/>'
            f'<path d="M {fmt(6+tx)} -168 C {fmt(10+tx)} -155, {fmt(12+tx)} -146, {fmt(10+tx)} -138" stroke="{hi}" stroke-width="{c.sw(3)}" fill="none" stroke-linecap="round" opacity="0.8"/>')

def lips(c, S, p):
    """beardless mouth (women, boys)"""
    s = p["turn"]; o = p["mouth_o"]; w = p["mouth_w"]; sm = p["smile"]
    mx = 10 * s; my = -98 if S["kind"] == "woman" else -100
    hw = (16 if S["kind"] == "woman" else 15) * w + 5 * o
    up = 4 * sm
    yb = my + 2 + 20 * o
    d = (f"M {fmt(mx-hw)} {fmt(my-up)} C {fmt(mx-hw*0.5)} {fmt(my-3)}, {fmt(mx+hw*0.5)} {fmt(my-3)}, {fmt(mx+hw)} {fmt(my-up)} "
         f"C {fmt(mx+hw*0.7)} {fmt(yb)}, {fmt(mx-hw*0.7)} {fmt(yb)}, {fmt(mx-hw)} {fmt(my-up)} Z")
    lipc = "#b55a52" if S["kind"] == "woman" else "#a85c4a"
    out = ""
    if o > 0.06:
        cid = c.uid("mc")
        out += (f'<path d="{d}" fill="#3a1110" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">'
                f'<rect x="{fmt(mx-hw)}" y="{fmt(my-4)}" width="{fmt(2*hw)}" height="{fmt(4+3*o)}" fill="#efe6da"/>'
                f'<ellipse cx="{fmt(mx)}" cy="{fmt(yb+2)}" rx="{fmt(hw*0.6)}" ry="{fmt(4+5*o)}" fill="#a3443c"/></g>')
    else:
        out += f'<path d="M {fmt(mx-hw)} {fmt(my-up)} C {fmt(mx-hw*0.4)} {fmt(my+2)}, {fmt(mx+hw*0.4)} {fmt(my+2)}, {fmt(mx+hw)} {fmt(my-up)}" stroke="{OUT}" stroke-width="{c.sw(2.6)}" fill="none" stroke-linecap="round"/>'
    # upper lip and lower lip
    out += (f'<path d="M {fmt(mx-hw-1)} {fmt(my-up)} C {fmt(mx-hw*0.5)} {fmt(my-8)}, {fmt(mx-3)} {fmt(my-9)}, {fmt(mx)} {fmt(my-6)} '
            f'C {fmt(mx+3)} {fmt(my-9)}, {fmt(mx+hw*0.5)} {fmt(my-8)}, {fmt(mx+hw+1)} {fmt(my-up)} C {fmt(mx+hw*0.4)} {fmt(my-2)}, {fmt(mx-hw*0.4)} {fmt(my-2)}, {fmt(mx-hw-1)} {fmt(my-up)} Z" fill="{lipc}" opacity="0.9"/>'
            f'<path d="M {fmt(mx-hw*0.7)} {fmt(yb+1)} C {fmt(mx-hw*0.4)} {fmt(yb+9)}, {fmt(mx+hw*0.4)} {fmt(yb+9)}, {fmt(mx+hw*0.7)} {fmt(yb+1)} '
            f'C {fmt(mx+hw*0.4)} {fmt(yb+3)}, {fmt(mx-hw*0.4)} {fmt(yb+3)}, {fmt(mx-hw*0.7)} {fmt(yb+1)} Z" fill="{lipc}"/>')
    if sm > 0.1:
        out += f'<path d="M {fmt(mx-hw-4)} {fmt(my-up-4)} q -4 6 0 10 M {fmt(mx+hw+4)} {fmt(my-up-4)} q 4 6 0 10" stroke="#8a4a36" stroke-width="{c.sw(2)}" fill="none" opacity="{min(1,sm):.2f}"/>'
    return out

def beard_mouth(c, S, p, t):
    """mouth under a mustache"""
    s = p["turn"]; o = p["mouth_o"]; w = p["mouth_w"]
    mx = 10 * s; hw = 15 * w + 6 * o; yb = -100 + 3 + 25 * o
    d = (f"M {fmt(mx-hw)} -100 C {fmt(mx-hw*0.6)} -103, {fmt(mx+hw*0.6)} -103, {fmt(mx+hw)} -100 "
         f"C {fmt(mx+hw*0.75)} {fmt(yb)}, {fmt(mx-hw*0.75)} {fmt(yb)}, {fmt(mx-hw)} -100 Z")
    out = f'<path d="{d}" fill="#3a1110" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    if o > 0.2:
        cid = c.uid("bm")
        out += (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">'
                f'<rect x="{fmt(mx-hw)}" y="-101" width="{fmt(2*hw)}" height="{fmt(4+3*o)}" fill="#efe6da"/>'
                f'<ellipse cx="{fmt(mx)}" cy="{fmt(yb+2)}" rx="{fmt(hw*0.6)}" ry="{fmt(4+5*o)}" fill="#a3443c"/></g>')
    out += (f'<path d="M {fmt(mx-hw*0.75)} {fmt(yb-1)} C {fmt(mx-hw*0.4)} {fmt(yb+7)}, {fmt(mx+hw*0.4)} {fmt(yb+7)}, {fmt(mx+hw*0.75)} {fmt(yb-1)} '
            f'C {fmt(mx+hw*0.4)} {fmt(yb+2)}, {fmt(mx-hw*0.4)} {fmt(yb+2)}, {fmt(mx-hw*0.75)} {fmt(yb-1)} Z" fill="#8b4a3c"/>')
    return out

def beard(c, S, p, t):
    b = S["beard"]
    if not b:
        return ""
    s = p["turn"]; j = 9 * p["mouth_o"]; wind = p["wind"]
    col = S["beard_col"]; hi = "#9b948c" if b == "white" else S.get("hair_hi", "#3b2a1f")
    if b == "white":
        col = "#e9e4dc"
    if b == "light":
        band = ("M -97 -178 C -100 -130, -90 -95, -60 -70 C -40 -56, -20 -50, 0 -48 C 20 -50, 40 -56, 60 -70 C 90 -95, 100 -130, 97 -178 "
                "L 86 -178 C 88 -138, 80 -106, 56 -86 C 38 -74, 18 -68, 0 -66 C -18 -68, -38 -74, -56 -86 C -80 -106, -88 -138, -86 -178 Z")
        chin = f"M -24 {-60+j} C -20 {-44+j}, 20 {-44+j}, 24 {-60+j} C 14 {-70+j}, -14 {-70+j}, -24 {-60+j} Z"
        must = (f"M {fmt(12*s-4)} -124 C {fmt(12*s-18)} -125, {fmt(12*s-32)} -119, {fmt(12*s-40)} -104 C {fmt(12*s-30)} -108, {fmt(12*s-18)} -110, {fmt(12*s-6)} -110 "
                f"L {fmt(12*s+6)} -110 C {fmt(12*s+18)} -110, {fmt(12*s+30)} -108, {fmt(12*s+40)} -104 C {fmt(12*s+32)} -119, {fmt(12*s+18)} -125, {fmt(12*s+4)} -124 Z")
        return (f'<path d="{band}" fill="{col}" opacity="0.92"/>' + beard_mouth(c, S, p, t) +
                f'<path d="{chin}" fill="{col}" opacity="0.9"/>' + rimmed(c, must, col, dx=1.5, dy=-1, sw=1.4))
    if b == "short":
        up = ("M -96 -170 C -96 -140, -88 -122, -72 -114 C -60 -108, -46 -104, -36 -102 L 36 -102 C 46 -104, 60 -108, 72 -114 "
              "C 88 -122, 96 -140, 96 -170 C 102 -130, 102 -100, 96 -80 L -96 -80 C -102 -100, -102 -130, -96 -170 Z")
        bot = [(-96, -86), (-90, -60 + j), (-70, -40 + j), (-40, -28 + j), (0, -22 + j), (40, -28 + j), (70, -40 + j), (90, -60 + j), (96, -86)]
        chin = smooth_path(bot + [(40, -100), (-40, -100)])
        must = (f"M {fmt(12*s-4)} -126 C {fmt(12*s-20)} -127, {fmt(12*s-38)} -120, {fmt(12*s-46)} -100 C {fmt(12*s-38)} -104, {fmt(12*s-24)} -106, {fmt(12*s-8)} -105 "
                f"L {fmt(12*s+8)} -105 C {fmt(12*s+24)} -106, {fmt(12*s+38)} -104, {fmt(12*s+46)} -100 C {fmt(12*s+38)} -120, {fmt(12*s+20)} -127, {fmt(12*s+4)} -126 Z")
        return (rimmed(c, up, col, dx=2, dy=-1, sw=2) + rimmed(c, chin, col, dx=2, dy=-1, sw=2) +
                beard_mouth(c, S, p, t) + rimmed(c, must, col, dx=2, dy=-1, sw=1.8))
    long_ = {"full": 42, "white": 120, "javidan": 60, "father": 6, "grey": 42}.get(b, 42)
    up = ("M -96 -164 C -96 -140, -88 -122, -72 -114 C -60 -108, -46 -104, -36 -102 L 36 -102 C 46 -104, 60 -108, 72 -114 "
          "C 88 -122, 96 -140, 96 -164 C 104 -130, 108 -100, 104 -76 L -104 -76 C -108 -100, -104 -130, -96 -164 Z")
    burns = ("M -101 -238 L -84 -238 C -86 -210, -86 -184, -84 -160 L -98 -150 C -102 -180, -103 -210, -101 -238 Z "
             "M 101 -238 L 84 -238 C 86 -210, 86 -184, 84 -160 L 98 -150 C 102 -180, 103 -210, 101 -238 Z")
    w = 5 * math.sin(t * 2.4) - 8 * wind
    L = long_
    wid = 1.15 if b == "javidan" else 1.0
    bot = [(-104 * wid, -84), (-98 * wid, -46 + j + L * 0.1), (-82 * wid, -14 + j + L * 0.4), (-62 * wid, 10 + j + L * 0.62), (-40, 26 + j + L * 0.82),
           (-16, 36 + j + L * 0.95), (6 + w * 0.5, 42 + j + L), (28 + w * 0.6, 34 + j + L * 0.92), (50, 20 + j + L * 0.8),
           (74 * wid, -2 + j + L * 0.55), (94 * wid, -34 + j + L * 0.25), (104 * wid, -84)]
    edge = []
    for i in range(len(bot) - 1):
        (x0, y0), (x1, y1) = bot[i], bot[i + 1]
        edge.append((x0, y0))
        if 1 <= i <= len(bot) - 3:
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            nx, ny = (y1 - y0), -(x1 - x0); ln = math.hypot(nx, ny) or 1
            edge.append((mx - nx / ln * 9, my - ny / ln * 9))
    edge.append(bot[-1])
    if b == "father":
        edge = [(-104, -84), (-96, -50 + j), (-70, -24 + j), (-30, -10 + j), (0, -6 + j), (30, -10 + j), (70, -24 + j), (96, -50 + j), (104, -84)]
    chin = smooth_path(edge + [(60, -100), (-60, -100)])
    strands = "".join(f'<path d="M {fmt(x0+6*s)} {fmt(y0+j*0.6)} C {x0-8} {fmt(y0+25+j)}, {x1+8} {fmt(y1-20+j)}, {fmt(x1+6*s)} {fmt(y1+j)}" stroke="{hi}" '
                      f'stroke-width="{c.sw(2.6)}" fill="none" stroke-linecap="round" opacity="0.75"/>'
                      for (x0, y0, x1, y1) in [(-70, -70, -56, L * 0.2), (-40, -50, -30, 22 + L * 0.5), (0, -40, 4, 30 + L * 0.7), (36, -50, 30, 20 + L * 0.5), (70, -72, 62, -6 + L * 0.2)])
    greys = ""
    if b in ("grey", "javidan") or S["grey"] > 0:
        greys = "".join(f'<path d="M {x} {y+j} c 4 14, -2 26, 2 40" stroke="#bdb6ad" stroke-width="{c.sw(2.4)}" fill="none" opacity="{0.4+0.5*S["grey"]:.2f}"/>'
                        for x, y in [(-60, -60), (-20, -30), (30, -40), (66, -64), (0, 0)])
    must = (f"M {fmt(12*s-4)} -126 C {fmt(12*s-22)} -128, {fmt(12*s-44)} -120, {fmt(12*s-56+(-3*wind))} {fmt(-94+3*p['mouth_o'])} "
            f"C {fmt(12*s-46)} {fmt(-100+3*p['mouth_o'])}, {fmt(12*s-30)} -104, {fmt(12*s-10)} -103 L {fmt(12*s+10)} -103 "
            f"C {fmt(12*s+30)} -104, {fmt(12*s+46)} {fmt(-100+3*p['mouth_o'])}, {fmt(12*s+56-3*wind)} {fmt(-94+3*p['mouth_o'])} "
            f"C {fmt(12*s+44)} -120, {fmt(12*s+22)} -128, {fmt(12*s+4)} -126 Z")
    curls = "" if b == "father" else "".join(
        f'<path d="M {x} {fmt(y+j)} c 6 -8, 14 -2, 10 6 c -3 6, -12 4, -10 -3" stroke="{hi}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.8"/>'
        for x, y in [(-60, -40 + L * 0.3), (-24, -10 + L * 0.5), (14, 4 + L * 0.5), (48, -24 + L * 0.3), (-80, -70), (76, -66)])
    hiside = (f"M 70 -104 C 88 -110, 98 -126, 100 -150 C 106 -110, 104 -60, 86 {fmt(-14+j+L*0.4)} C 74 {fmt(4+j+L*0.6)}, 60 {fmt(16+j+L*0.7)}, 48 {fmt(22+j+L*0.7)} "
              f"C 66 0, 80 -40, 70 -104 Z")
    hicol = "#ffffff" if b == "white" else "#33251c"
    return (rimmed(c, burns, col, dx=2, dy=-1, sw=1.6) + rimmed(c, up, col, dx=3, dy=-1) + rimmed(c, chin, col, dx=3, dy=-1) +
            f'<path d="{hiside}" fill="{hicol}" opacity="0.55"/>' + strands + greys + curls +
            beard_mouth(c, S, p, t) + rimmed(c, must, col, dx=2, dy=-1, sw=2))

# ---------------------------------------------------------------- hair (top) & headwear
def hair_top(c, S, p, t):
    st = S["hair"]; col = S["hair_col"]
    if S["head"] in ("helmet", "fur_hat", "turban", "scarf", "kufiya"):
        return ""
    if st == "wild":
        return wild_top(c, S, p, t)
    if st in ("long_curly", "teen_curly", "boy_curly"):
        pts = [(-104, -236), (-112, -290), (-80, -336), (-30, -356), (30, -356), (80, -336), (112, -290), (104, -236), (70, -262), (20, -270), (-30, -268), (-74, -258)]
        pts = bumpy(pts, 12)
        d = smooth_path(pts)
        return rimmed(c, d, col, dx=3, dy=-2) + "".join(
            f'<path d="M {x} {y} c 8 -10, 18 -2, 12 8" stroke="{S.get("hair_hi","#3b2a1f")}" stroke-width="{c.sw(2.6)}" fill="none"/>' for x, y in [(-60, -310), (-10, -330), (40, -318), (70, -290)])
    if st == "short":
        d = smooth_path([(-100, -226), (-106, -290), (-70, -338), (0, -352), (70, -338), (106, -290), (100, -226), (84, -258), (30, -268), (-30, -268), (-84, -258)])
        return rimmed(c, d, col, dx=3, dy=-2)
    if st == "braids40":    # Chehel Gis: smooth black hair parted in the middle, covering the ears, a gold forehead chain with a ruby drop
        s = p["turn"]; hi = S.get("hair_hi", "#4a3a34"); g = S.get("circlet", "#e8b84e")
        sx = 6 * s
        d = smooth_path([(-98, -128), (-110, -200), (-108, -270), (-84, -330), (-40, -364), (sx, -372), (40, -364), (84, -330), (108, -270),
                         (110, -200), (98, -128), (84, -150), (88, -214), (76, -256), (40, -276), (sx + 6, -300), (sx - 6, -300), (-40, -276),
                         (-76, -256), (-88, -214), (-84, -150)])
        o = rimmed(c, d, col, dx=3, dy=-2)
        o += (f'<path d="M {fmt(sx)} -370 L {fmt(sx)} -302" stroke="{OUT}" stroke-width="{c.sw(2)}" opacity="0.8"/>'
              f'<path d="M {fmt(sx + 10)} -360 C 50 -350, 82 -320, 94 -270 M {fmt(sx - 10)} -360 C -50 -350, -82 -320, -94 -270" stroke="{hi}" '
              f'stroke-width="{c.sw(6)}" fill="none" stroke-linecap="round" opacity="0.75"/>'
              f'<path d="M {fmt(sx + 18)} -330 C 50 -320, 70 -298, 78 -268 M {fmt(sx - 18)} -330 C -50 -320, -70 -298, -78 -268" stroke="{hi}" '
              f'stroke-width="{c.sw(3)}" fill="none" stroke-linecap="round" opacity="0.6"/>')
        if g:
            o += (f'<path d="M -84 -248 C -50 -262, -20 -276, {fmt(sx)} -282 C 20 -276, 50 -262, 84 -248" stroke="{OUT}" stroke-width="{c.sw(6)}" fill="none"/>'
                  f'<path d="M -84 -248 C -50 -262, -20 -276, {fmt(sx)} -282 C 20 -276, 50 -262, 84 -248" stroke="{g}" stroke-width="{c.sw(3.6)}" fill="none" '
                  f'stroke-dasharray="{c.sw(5)} {c.sw(2)}"/>'
                  f'<circle cx="{fmt(sx)}" cy="-280" r="5" fill="{g}" stroke="{OUT}" stroke-width="{c.sw(1.4)}"/>'
                  f'<path d="M {fmt(sx)} -276 C {fmt(sx - 9)} -264, {fmt(sx - 8)} -252, {fmt(sx)} -248 C {fmt(sx + 8)} -252, {fmt(sx + 9)} -264, {fmt(sx)} -276 Z" '
                  f'fill="{S.get("jewel", "#c4202a")}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                  f'<circle cx="{fmt(sx - 2)}" cy="-262" r="2.2" fill="#ffffff" opacity="0.8"/>')
        return o
    if st == "bald":        # Hasan Kachal: a big round shiny bald dome over the face, three stray hairs on top (p["shine"] 0..1 a gleam)
        sk, sh, hi = SKINS[S["skin"]]
        s = p["turn"]
        top = [(-95, -248), (-104, -292), (-88, -334), (-50, -362), (0, -372), (50, -362), (88, -334), (104, -292), (96, -248)]
        dome = smooth_path(top + [(70, -236), (0, -232), (-70, -236)])
        arc = smooth_path(top, closed=False)
        gid = c.uid("bd")
        o = (f'<path d="{dome}" fill="{RIM}" transform="translate(3,-2)"/><path d="{dome}" fill="{sk}"/>'
             f'<defs><linearGradient id="{gid}" x1="-100" y1="0" x2="100" y2="0" gradientUnits="userSpaceOnUse">'
             f'<stop offset="0" stop-color="{sh}" stop-opacity="0.8"/><stop offset="0.42" stop-color="{sh}" stop-opacity="0.0"/>'
             f'<stop offset="1" stop-color="{sh}" stop-opacity="0.0"/></linearGradient></defs><path d="{dome}" fill="url(#{gid})"/>'
             f'<path d="{arc}" stroke="{OUT}" stroke-width="{c.sw(2.6)}" fill="none" stroke-linejoin="round"/>')
        # the shine: a soft white oval on the upper right of the dome, and a small one beside it
        o += (f'<ellipse cx="{fmt(34 + 10 * s)}" cy="-334" rx="30" ry="15" transform="rotate(-24,{fmt(34 + 10 * s)},-334)" fill="#ffffff" opacity="0.55"/>'
              f'<ellipse cx="{fmt(66 + 8 * s)}" cy="-306" rx="8" ry="5" transform="rotate(-50,{fmt(66 + 8 * s)},-306)" fill="#ffffff" opacity="0.5"/>')
        g = p.get("shine", 0.0)
        if g > 0.01:        # a twinkle on the dome (a comic gleam): a four-pointed star
            x0, y0, r = 40 + 10 * s, -338, 46 * g
            o += (f'<path d="M {fmt(x0)} {fmt(y0 - r)} Q {fmt(x0 + r * 0.12)} {fmt(y0 - r * 0.12)} {fmt(x0 + r)} {fmt(y0)} Q {fmt(x0 + r * 0.12)} {fmt(y0 + r * 0.12)} '
                  f'{fmt(x0)} {fmt(y0 + r)} Q {fmt(x0 - r * 0.12)} {fmt(y0 + r * 0.12)} {fmt(x0 - r)} {fmt(y0)} Q {fmt(x0 - r * 0.12)} {fmt(y0 - r * 0.12)} {fmt(x0)} {fmt(y0 - r)} Z" '
                  f'fill="#ffffff" opacity="{min(1.0, g * 1.2):.2f}"/>')
        hc = S.get("hair_col", "#17100c"); w_ = p.get("wind", 0.4)
        for k, (x, h, cv) in enumerate(((-14, 36, -12), (4, 46, 10), (20, 32, 16))):
            sw_ = 5 * w_ * math.sin(t * 3.1 + k * 1.7)
            o += (f'<path d="M {fmt(x + 4 * s)} {fmt(-370 + abs(x) * 0.08)} C {fmt(x + cv + 4 * s)} {fmt(-370 - h * 0.6)}, {fmt(x - cv + sw_)} {fmt(-370 - h * 0.9)}, '
                  f'{fmt(x + cv * 0.6 + sw_)} {fmt(-370 - h)}" stroke="{hc}" stroke-width="{c.sw(2.4)}" fill="none" stroke-linecap="round"/>')
        return o
    return ""

def headwear(c, S, p, t):
    h = S["head"]; s = p["turn"]; wind = p["wind"]; rx = 10 * s
    if h == "helmet":
        hc = S.get("helm", ("#6e4519", "#b9832f", "#f0c66a")); plume = S.get("plume", "#b3181d")
        cone = f"M -104 -256 C -100 -312, -52 -362, {fmt(rx)} -396 C 52 -362, 100 -312, 104 -256 Z"
        shade = f"M -104 -256 C -100 -312, -52 -362, {fmt(rx)} -396 C -24 -350, -50 -300, -56 -256 Z"
        spec_ = f"M {fmt(26+rx*0.5)} -364 C 50 -336, 66 -300, 70 -262 L 84 -262 C 80 -304, 62 -342, {fmt(34+rx*0.5)} -372 Z"
        band = "M -110 -262 C -60 -272, 60 -272, 110 -262 L 108 -232 C 60 -242, -60 -242, -108 -232 Z"
        zig = "M -100 -248 " + " ".join(f"L {-100 + i * 10} {-254 if i % 2 else -244}" for i in range(1, 21))
        rivets = "".join(f'<circle cx="{x}" cy="{fmt(-249 + abs(x) * 0.07)}" r="3.4" fill="{hc[2]}" stroke="{OUT}" stroke-width="{c.sw(1.2)}"/>' for x in (-88, -44, 0, 44, 88))
        px, py = rx, -400; pl = [(px, py)]
        for i in range(1, 8):
            u = i / 7
            pl.append((px - 17 * i - 26 * wind * u, py - 10 * math.sin(u * 2.4) + 6 * math.sin(t * 5 + i) * u))
        top = [(x, y - 11 * (1 - i / 7) ** 0.7 - 2) for i, (x, y) in enumerate(pl)]
        bot = [(x, y + 13 * (1 - i / 7) ** 0.7 + 2) for i, (x, y) in enumerate(pl)]
        gid = c.uid("bz")
        return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{hc[0]}"/><stop offset="0.55" stop-color="{hc[1]}"/>'
                f'<stop offset="1" stop-color="{hc[2]}"/></linearGradient></defs>' +
                (rimmed(c, smooth_path(top + list(reversed(bot))), plume, dx=2, dy=-2) if plume else "") +
                f'<circle cx="{fmt(rx)}" cy="-402" r="7" fill="{hc[2]}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>' +
                rimmed(c, cone, f"url(#{gid})", dx=3.5, dy=-2) + f'<path d="{shade}" fill="{hc[0]}" opacity="0.55"/>'
                f'<path d="{spec_}" fill="#fff3c8" opacity="0.55"/>'
                f'<path d="M {fmt(rx)} -394 C {fmt(rx*0.8-2)} -340, {fmt(rx*0.5-2)} -300, {fmt(rx*0.3)} -266" stroke="{OUT}" stroke-width="{c.sw(2.4)}" fill="none"/>' +
                rimmed(c, band, hc[1], dx=3, dy=-1) + f'<path d="{zig}" stroke="{S.get("helm_zig", "#f6d488")}" stroke-width="{c.sw(2)}" fill="none" opacity="0.85"/>' + rivets)
    if h == "fur_hat":
        pts = [(-112, -238), (-124, -300), (-112, -370), (-60, -404), (0, -412), (60, -404), (112, -370), (124, -300), (112, -238), (60, -228), (0, -226), (-60, -228)]
        d = smooth_path(bumpy(pts, 9))
        strokes = "".join(f'<path d="M {x} {y} q {4+3*math.sin(i)} 14 0 26" stroke="#4a3a2e" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.7"/>'
                          for i, (x, y) in enumerate([(-80, -360), (-40, -380), (0, -386), (40, -380), (80, -360), (-90, -310), (-50, -330), (-10, -340), (30, -336), (70, -320), (96, -290), (-60, -280), (-20, -290), (20, -292), (60, -282)]))
        return rimmed(c, d, S["head_col"], dx=3, dy=-2) + f'<path d="M -110 -300 C -60 -320, 60 -320, 112 -300" stroke="#5b4a3c" stroke-width="{c.sw(3)}" fill="none" opacity="0.6"/>' + strokes
    if h == "turban":
        col = S["head_col"]
        dome = smooth_path([(-114, -236), (-124, -290), (-96, -350), (-40, -380), (20, -384), (80, -360), (118, -310), (116, -240), (60, -230), (0, -228), (-60, -230)])
        wraps = "".join(f'<path d="M -116 {y} C -60 {y-30-k*6}, 60 {y-40+k*4}, 118 {y-22}" stroke="#000" stroke-width="{c.sw(3)}" fill="none" opacity="0.18"/>'
                        for k, y in enumerate([-250, -280, -310, -336]))
        tail = f'<path d="M 90 -300 C 130 -280, 136 -230, {fmt(150-14*wind)} -170 L {fmt(130-14*wind)} -168 C 120 -220, 110 -260, 84 -280 Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>' if S.get("turban_tail") else ""
        return tail + rimmed(c, dome, col, dx=3, dy=-2) + wraps
    if h == "kufiya":       # an Arab head cloth over the head and shoulders, held by a double black cord (agal)
        col = S.get("kufiya_col", "#f2eee6"); sh = S.get("kufiya_shade", "#cfc6b6")
        outer = [(-176, 74), (-150, -30), (-130, -160), (-124, -262), (-104, -332), (-56, -374), (0, -384), (56, -374), (104, -332),
                 (124, -262), (130, -160), (150, -30), (176, 74)]
        inner = [(116, 70), (108, -30), (100, -120), (95, -200), (92, -236), (58, -252), (0, -260), (-58, -252), (-92, -236), (-95, -200),
                 (-100, -120), (-108, -30), (-116, 70)]
        d = smooth_path(outer + inner)
        out = rimmed(c, d, col, dx=3, dy=-2)
        cid = c.uid("kf")
        pat = ""
        if S.get("kufiya_pat") == "check":
            pc = S.get("kufiya_pat_col", "#a8262a")
            pat = "".join(f'<path d="M {x} -400 L {x} 120" stroke="{pc}" stroke-width="{c.sw(3)}" opacity="0.55"/>' for x in range(-180, 200, 24))
            pat += "".join(f'<path d="M -200 {y} L 200 {y}" stroke="{pc}" stroke-width="{c.sw(3)}" opacity="0.55"/>' for y in range(-392, 120, 24))
        folds = "".join(f'<path d="M {fmt(sd*x0)} {y0} C {fmt(sd*x1)} {y1}, {fmt(sd*x2)} {y2}, {fmt(sd*x3)} {y3}" stroke="{sh}" stroke-width="{c.sw(5)}" fill="none" opacity="0.8"/>'
                        for sd in (-1, 1) for (x0, y0, x1, y1, x2, y2, x3, y3) in ((112, -230, 120, -150, 126, -60, 140, 50), (128, -300, 140, -200, 146, -90, 160, 30)))
        out += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{pat}{folds}' \
               f'<path d="M 60 -360 C 100 -330, 118 -280, 122 -230 L 132 -230 C 128 -290, 110 -340, 70 -372 Z" fill="#ffffff" opacity="0.25"/></g>'
        agal = S.get("agal", "#17161a")
        out += "".join(f'<path d="M -126 {y + 4} C -70 {y - 20}, 70 {y - 20}, 126 {y + 4}" stroke="{agal}" stroke-width="{c.sw(11)}" fill="none" stroke-linecap="round"/>'
                       f'<path d="M -110 {y - 2} C -60 {y - 22}, 60 {y - 22}, 110 {y - 2}" stroke="#ffffff" stroke-width="{c.sw(2)}" fill="none" opacity="0.18"/>'
                       for y in (-306, -288))
        return out
    if h == "crown":        # a gold crown with five points over the hair
        g1, g2, g3 = S.get("crown_cols", ("#7a4a10", "#d29a2e", "#f6d77e"))
        gid = c.uid("cr")
        band = "M -106 -292 C -50 -306, 50 -306, 106 -292 L 110 -346 C 52 -360, -52 -360, -110 -346 Z"
        pts = []
        for i, x in enumerate((-92, -46, 0, 46, 92)):
            top = -354 + abs(x) * 0.08
            hgt = (64 if x == 0 else (52 if abs(x) < 60 else 40)) * S.get("crown_h", 1.0)
            pts.append(f"M {x - 22} {fmt(top + 4)} L {x} {fmt(top - hgt)} L {x + 22} {fmt(top + 4)} Z")
        spikes = "".join(rimmed(c, d_, f"url(#{gid})", dx=2, dy=-1, sw=2.2) for d_ in pts)
        tips = "".join(f'<circle cx="{x}" cy="{fmt(-354 + abs(x) * 0.08 - (64 if x == 0 else (52 if abs(x) < 60 else 40)) * S.get("crown_h", 1.0) - 6)}" r="9" fill="{g3}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                       for x in (-92, -46, 0, 46, 92))
        jewels = "".join(f'<ellipse cx="{x}" cy="{fmt(-322 + abs(x) * 0.02)}" rx="{11 if x == 0 else 8}" ry="{13 if x == 0 else 9}" fill="{col_}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                         for x, col_ in ((-66, S.get("jewel", "#a8121c")), (0, S.get("jewel2", "#1c3a8a")), (66, S.get("jewel", "#a8121c"))))
        return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{g1}"/><stop offset="0.55" stop-color="{g2}"/>'
                f'<stop offset="1" stop-color="{g3}"/></linearGradient></defs>' + spikes + tips + rimmed(c, band, f"url(#{gid})", dx=3, dy=-1) +
                f'<path d="M -104 -300 C -50 -314, 50 -314, 104 -300" stroke="{g1}" stroke-width="{c.sw(3)}" fill="none" opacity="0.8"/>' + jewels)
    if h == "horns":        # Hasan Kachal: the div's two ivory horns, curving out of the shaggy hair and up
        k = S.get("horn_k", 1.0)       # Mah Pishani part 3: the old she-div's small horns (horn_k < 1 shrinks them about their roots)
        if k != 1.0:
            return "".join(f'<g transform="translate({sd * 64},-318) scale({k:.3f}) translate({-sd * 64},318)">' + _horn(c, sd, S) + '</g>'
                           for sd in (-1, 1))
        return _horn(c, -1, S) + _horn(c, 1, S)
    if h == "cap":
        col = S["head_col"]
        d = smooth_path([(-104, -240), (-108, -300), (-70, -346), (0, -360), (70, -346), (108, -300), (104, -240), (0, -252)])
        return (rimmed(c, d, col, dx=3, dy=-2) +
                f'<path d="M -106 -250 C -50 -264, 50 -264, 106 -250 L 104 -236 C 50 -248, -50 -248, -104 -236 Z" fill="#000" opacity="0.25"/>')
    return ""

def _horn(c, side, S):
    """one horn of the div (head coords): thick at the root in the hair, curving outwards, up and a little back in, with rings"""
    col, shade, tip = S.get("horn_cols", ("#efe3c4", "#bfae88", "#7a6a4c"))
    cl = [(64, -318), (112, -344), (146, -392), (150, -448), (132, -492)]
    cl = [(side * x, y) for x, y in cl]
    pts = []
    for i in range(len(cl) - 1):
        p0 = cl[max(0, i - 1)]; p1 = cl[i]; p2 = cl[i + 1]; p3 = cl[min(len(cl) - 1, i + 2)]
        for j in range(5):
            u = j / 5; u2 = u * u; u3 = u2 * u
            pts.append(tuple(0.5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * u + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * u2 + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * u3) for d in (0, 1)))
    pts.append(cl[-1])
    n = len(pts) - 1
    L, R, rings = [], [], ""
    for i, (x, y) in enumerate(pts):
        u = i / n
        (xa, ya), (xb, yb) = pts[max(0, i - 1)], pts[min(n, i + 1)]
        dx, dy = xb - xa, yb - ya; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = 30 * (1 - u) ** 0.8 + 1.5
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
        if 1 <= i <= n - 4 and i % 2 == 0:
            rings += f'<path d="M {fmt(x + nx * w * 0.95)} {fmt(y + ny * w * 0.95)} Q {fmt(x + dx / ln * 6)} {fmt(y + dy / ln * 6)} {fmt(x - nx * w * 0.95)} {fmt(y - ny * w * 0.95)}" stroke="{shade}" stroke-width="{c.sw(2.6)}" fill="none"/>'
    d = smooth_path(L + R[::-1])
    gid = c.uid(f"hn{side + 1}")
    return (f'<defs><linearGradient id="{gid}" x1="{fmt(cl[0][0])}" y1="{fmt(cl[0][1])}" x2="{fmt(cl[-1][0])}" y2="{fmt(cl[-1][1])}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{col}"/><stop offset="0.7" stop-color="{col}"/><stop offset="1" stop-color="{tip}"/></linearGradient></defs>' +
            rimmed(c, d, f"url(#{gid})", dx=2.5, dy=-2) + rings +
            f'<path d="M {P_(L[2:-3])}" stroke="#ffffff" stroke-width="{c.sw(4)}" fill="none" opacity="0.4" stroke-linecap="round"/>')


def div_ears(c, S, p):
    """the div's big pointed ears, sticking out sideways from under the hair"""
    sk, sh, hi = SKINS[S["skin"]]
    o = ""
    for side in (-1, 1):
        d = (f"M {side * 92} -222 C {side * 130} -236, {side * 170} -262, {side * 196} -280 C {side * 180} -236, {side * 150} -176, {side * 96} -150 Z")
        o += rimmed(c, d, sk, dx=2, dy=-1, sw=2.4) + f'<path d="M {side * 106} -206 C {side * 136} -220, {side * 160} -240, {side * 176} -256" stroke="{sh}" stroke-width="{c.sw(5)}" fill="none" stroke-linecap="round"/>'
    return o


def div_mouth(c, S, p):
    """the div's wide mouth: thick lips, a dark red inside with a row of pointed teeth when it opens (the tusks come after)"""
    sk, sh, hi = SKINS[S["skin"]]
    s = p["turn"]; o = p["mouth_o"]; w = p["mouth_w"]; sm = p["smile"]
    mx = 10 * s; my = -98; hw = 36 * w + 10 * o; up = 6 * sm; yb = my + 4 + 34 * o
    d = (f"M {fmt(mx - hw)} {fmt(my - up)} C {fmt(mx - hw * 0.5)} {fmt(my - 6)}, {fmt(mx + hw * 0.5)} {fmt(my - 6)}, {fmt(mx + hw)} {fmt(my - up)} "
         f"C {fmt(mx + hw * 0.7)} {fmt(yb)}, {fmt(mx - hw * 0.7)} {fmt(yb)}, {fmt(mx - hw)} {fmt(my - up)} Z")
    out = ""
    one = S.get("one_tooth")     # Mah Pishani part 3: the old she-div has a single big tooth, standing up from her lower jaw
    if one:
        hw = 28 * w + 10 * o; d = (f"M {fmt(mx - hw)} {fmt(my - up)} C {fmt(mx - hw * 0.5)} {fmt(my - 6)}, {fmt(mx + hw * 0.5)} {fmt(my - 6)}, {fmt(mx + hw)} {fmt(my - up)} "
                                   f"C {fmt(mx + hw * 0.7)} {fmt(yb)}, {fmt(mx - hw * 0.7)} {fmt(yb)}, {fmt(mx - hw)} {fmt(my - up)} Z")
    if o > 0.06:
        cid = c.uid("dm")
        teeth = "".join(f'<path d="M {fmt(mx - hw * 0.8 + k * hw * 0.32)} {fmt(my - 6)} l {fmt(hw * 0.08)} {fmt(10 + 6 * o)} l {fmt(hw * 0.08)} {fmt(-10 - 6 * o)} Z" fill="#f2ead6"/>'
                        for k in range(6)) if not one else ""
        out += (f'<path d="{d}" fill="#4a0e14" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{teeth}'
                f'<ellipse cx="{fmt(mx)}" cy="{fmt(yb + 4)}" rx="{fmt(hw * 0.5)}" ry="{fmt(6 + 7 * o)}" fill="#b03a44"/></g>')
    else:
        out += f'<path d="M {fmt(mx - hw)} {fmt(my - up)} C {fmt(mx - hw * 0.4)} {fmt(my + 4)}, {fmt(mx + hw * 0.4)} {fmt(my + 4)}, {fmt(mx + hw)} {fmt(my - up)}" stroke="{OUT}" stroke-width="{c.sw(3.2)}" fill="none" stroke-linecap="round"/>'
    out += (f'<path d="M {fmt(mx - hw - 3)} {fmt(my - up)} C {fmt(mx - hw * 0.5)} {fmt(my - 13)}, {fmt(mx + hw * 0.5)} {fmt(my - 13)}, {fmt(mx + hw + 3)} {fmt(my - up)} '
            f'C {fmt(mx + hw * 0.5)} {fmt(my - 4)}, {fmt(mx - hw * 0.5)} {fmt(my - 4)}, {fmt(mx - hw - 3)} {fmt(my - up)} Z" fill="{sh}"/>'
            f'<path d="M {fmt(mx - hw * 0.75)} {fmt(yb + 1)} C {fmt(mx - hw * 0.4)} {fmt(yb + 11)}, {fmt(mx + hw * 0.4)} {fmt(yb + 11)}, {fmt(mx + hw * 0.75)} {fmt(yb + 1)} '
            f'C {fmt(mx + hw * 0.4)} {fmt(yb + 4)}, {fmt(mx - hw * 0.4)} {fmt(yb + 4)}, {fmt(mx - hw * 0.75)} {fmt(yb + 1)} Z" fill="{sh}"/>')
    if one:                      # the tooth: from the lower lip up over the upper lip (a little crooked)
        tx = mx + hw * 0.3; base = yb + 3; tip = min(my - 16, yb - 24)
        out += (f'<path d="M {fmt(tx - 9)} {fmt(base)} C {fmt(tx - 10)} {fmt(base - 10)}, {fmt(tx - 9)} {fmt(tip + 6)}, {fmt(tx - 4)} {fmt(tip)} '
                f'C {fmt(tx + 2)} {fmt(tip - 2)}, {fmt(tx + 8)} {fmt(tip + 2)}, {fmt(tx + 9)} {fmt(tip + 8)} C {fmt(tx + 10)} {fmt(base - 10)}, {fmt(tx + 9)} {fmt(base - 4)}, '
                f'{fmt(tx + 8)} {fmt(base)} Z" fill="#f0e6c8" stroke="{OUT}" stroke-width="{c.sw(2.2)}" stroke-linejoin="round" transform="rotate(6,{fmt(tx)},{fmt(base)})"/>'
                f'<path d="M {fmt(tx + 3)} {fmt(tip + 6)} L {fmt(tx + 4)} {fmt(base - 6)}" stroke="#c8b890" stroke-width="{c.sw(2)}" opacity="0.8" transform="rotate(6,{fmt(tx)},{fmt(base)})"/>')
    return out


def div_fur(c, S, p, t):
    """the div's shaggy jaw fringe: fur from the ears round under the chin, leaving the mouth free"""
    fc = S.get("fur_col", "#3a2414"); j = 12 * p["mouth_o"]; s = p["turn"]
    outer = [(-102, -196), (-112, -140), (-104, -84), (-84, -40), (-52, -12 + j), (0, 0 + j), (52, -12 + j), (84, -40), (104, -84), (112, -140), (102, -196)]
    inner = [(88, -170), (80, -112), (60, -70 + j * 0.5), (30, -54 + j), (0, -50 + j), (-30, -54 + j), (-60, -70 + j * 0.5), (-80, -112), (-88, -170)]
    outer = bumpy([(x + 6 * s, y) for x, y in outer], 9)
    d = smooth_path(outer + [(x + 6 * s, y) for x, y in inner])
    curls = "".join(f'<path d="M {fmt(x + 6 * s)} {fmt(y + j * 0.6)} c 6 -8, 14 -2, 10 6" stroke="{S.get("hair_hi", "#5e3c1e")}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.85"/>'
                    for x, y in ((-90, -120), (-70, -70), (-30, -30), (20, -28), (64, -66), (88, -118)))
    return rimmed(c, d, fc, dx=2, dy=-1) + curls


def tusks(c, S, p):
    """two ivory tusks rising from the corners of the div's lower jaw (they follow the open mouth)"""
    col, shade, tip = S.get("horn_cols", ("#efe3c4", "#bfae88", "#7a6a4c"))
    s = p["turn"]; o_ = p["mouth_o"]; w = p["mouth_w"]
    mx = 10 * s; hw = (36 * w + 10 * o_) * 0.62; yb = -94 + 34 * o_
    o = ""
    for side in (-1, 1):
        bx = mx + side * (hw * 0.95 + 6)
        d = (f"M {fmt(bx - side * 9)} {fmt(yb + 2)} C {fmt(bx - side * 8)} {fmt(yb - 18)}, {fmt(bx + side * 2)} {fmt(yb - 34)}, {fmt(bx + side * 12)} {fmt(yb - 46)} "
             f"C {fmt(bx + side * 12)} {fmt(yb - 30)}, {fmt(bx + side * 11)} {fmt(yb - 12)}, {fmt(bx + side * 8)} {fmt(yb + 4)} Z")
        o += f'<path d="{d}" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.2)}" stroke-linejoin="round"/>'
        o += f'<path d="M {fmt(bx + side * 4)} {fmt(yb - 4)} C {fmt(bx + side * 5)} {fmt(yb - 20)}, {fmt(bx + side * 8)} {fmt(yb - 32)}, {fmt(bx + side * 11)} {fmt(yb - 40)}" stroke="{shade}" stroke-width="{c.sw(2)}" fill="none"/>'
    return o


def scarf_back(c, S, p, t):
    if S["head"] != "scarf":
        return ""
    wind = p["wind"]
    w = 8 * wind * math.sin(t * 2.2)
    pts = [(-118, -250), (-124, -330), (-80, -382), (0, -398), (80, -382), (124, -330), (118, -250), (126, -150), (150, -40),
           (172 + w * 0.3, 60), (150, 120), (0, 130), (-150, 120), (-176 + w, 60), (-152, -40), (-128, -150)]
    return rimmed(c, smooth_path(pts), S["scarf_col"], dx=3, dy=-2)

def kufiya_back(c, S, p, t):
    if S["head"] != "kufiya":
        return ""
    w = 8 * p["wind"] * math.sin(t * 2.2)
    pts = [(-124, -250), (-128, -330), (-84, -386), (0, -400), (84, -386), (128, -330), (124, -250), (138, -150), (162, -40),
           (184 + w * 0.4, 70), (120, 100), (0, 92), (-120, 100), (-184 + w, 70), (-162, -40), (-138, -150)]
    return rimmed(c, smooth_path(pts), S.get("kufiya_shade", "#cfc6b6"), dx=3, dy=-2)

def scarf_front(c, S, p, t):
    if S["head"] != "scarf":
        return ""
    col = S["scarf_col"]; ed = S["scarf_edge"]
    # band framing the face
    d = ("M -118 -250 C -116 -300, -70 -330, 0 -334 C 70 -330, 116 -300, 118 -250 C 116 -150, 100 -80, 60 -44 C 30 -30, -30 -30, -60 -44 "
         "C -100 -80, -116 -150, -118 -250 Z M -90 -262 C -96 -200, -98 -150, -88 -118 C -76 -84, -40 -58, 0 -56 C 40 -58, 76 -84, 88 -118 "
         "C 98 -150, 96 -200, 90 -262 C 60 -290, -60 -290, -90 -262 Z")
    out = f'<path d="{d}" fill="{col}" fill-rule="evenodd" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
    out += f'<path d="M -90 -262 C -60 -290, 60 -290, 90 -262" stroke="{ed}" stroke-width="{c.sw(5)}" fill="none"/>'
    if S["diadem"]:
        out += (f'<path d="M -92 -270 C -50 -294, 50 -294, 92 -270" stroke="#e8b84e" stroke-width="{c.sw(10)}" fill="none"/>'
                f'<path d="M -92 -270 C -50 -294, 50 -294, 92 -270" stroke="{OUT}" stroke-width="{c.sw(1.4)}" fill="none"/>' +
                "".join(f'<circle cx="{x}" cy="{fmt(-284+abs(x)*0.12)}" r="5" fill="#c4202a" stroke="{OUT}" stroke-width="{c.sw(1.2)}"/>' for x in (-50, 0, 50)))
    if S.get("leaf_crown"):            # Khosrow & Shirin: Shirin's crown of small gold leaves on a thin band over the scarf
        out += leaf_crown(c, S, p, t)
    if S.get("scarf_patch"):           # Hasan Kachal: a patch sewn on the poor mother's scarf, with big stitches
        pc = S["scarf_patch"]
        out += (f'<path d="M -112 -214 L -82 -222 L -76 -184 L -106 -176 Z" fill="{pc}" stroke="{OUT}" stroke-width="{c.sw(1.8)}"/>'
                f'<path d="M -106 -210 L -86 -216 L -82 -188 L -102 -182 Z" fill="none" stroke="#efe6d0" stroke-width="{c.sw(1.6)}" stroke-dasharray="{c.sw(5)} {c.sw(4)}" opacity="0.8"/>')
    out += f'<path d="M 40 -300 C 70 -290, 96 -260, 104 -200" stroke="#ffffff" stroke-width="{c.sw(5)}" fill="none" opacity="0.18"/>'
    return out

def leaf_crown(c, S, p, t):
    """a thin gold band across the top of the scarf with small upright gold leaves and three tiny pearls (Shirin)"""
    g1, g2, g3 = S.get("crown_cols", ("#8a5a14", "#e0b040", "#fbe08a"))
    o = f'<path d="M -98 -276 C -50 -302, 50 -302, 98 -276" stroke="{OUT}" stroke-width="{c.sw(9)}" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M -98 -276 C -50 -302, 50 -302, 98 -276" stroke="{g2}" stroke-width="{c.sw(6)}" fill="none" stroke-linecap="round"/>'
    for i in range(11):
        u = i / 10
        x = -92 + 184 * u
        y = -278 - 22 * math.sin(math.pi * u)
        lean = (u - 0.5) * 50
        h = 30 - 12 * abs(u - 0.5) * 2 + (6 if i == 5 else 0)
        col = g3 if i % 2 == 0 else g2
        o += (f'<path d="M {fmt(x)} {fmt(y)} C {fmt(x - 10)} {fmt(y - h * 0.5)}, {fmt(x - 4)} {fmt(y - h)}, {fmt(x + lean * 0.3)} {fmt(y - h - 4)} '
              f'C {fmt(x + 8)} {fmt(y - h)}, {fmt(x + 10)} {fmt(y - h * 0.5)}, {fmt(x)} {fmt(y)} Z" fill="{col}" stroke="{g1}" stroke-width="{c.sw(1.6)}" '
              f'transform="rotate({fmt(lean * 0.4)},{fmt(x)},{fmt(y)})"/>')
    for x in (-46, 0, 46):
        y = -278 - 22 * math.sin(math.pi * (x + 92) / 184) + 2
        o += f'<circle cx="{x}" cy="{fmt(y)}" r="5.5" fill="#f6f2ea" stroke="{g1}" stroke-width="{c.sw(1.4)}"/>'
    return o

def red_face(c, S, p):
    """Babak's red face (Samarra, 838): dark red smears wiped across the face with a sleeve, no wounds.
    p["red"] 0..1 strength; p["red_reveal"] 0..1 how far the wipe has gone (it runs from x -120 to x 120 of the head)"""
    a = max(0.0, min(1.0, p.get("red", 0.0))); rv = max(0.0, min(1.0, p.get("red_reveal", 1.0)))
    if a <= 0 or rv <= 0:
        return ""
    fx = 12 * p["turn"]
    fid = c.uid("rff"); wid = c.uid("rfw")
    xr = -126 + 252 * rv
    body = f'<path d="{face_d(S, p)}" fill="#9a2018" opacity="0.32"/>'
    for (x0, y0, x1, y1, w, op) in [(-104, -238, 104, -184, 34, 0.62), (-108, -176, 104, -124, 30, 0.58), (-70, -258, 60, -232, 16, 0.4)]:
        d = f"M {fmt(x0+fx)} {y0} C {fmt(x0*0.4+fx)} {fmt(y0+(y1-y0)*0.25-6)}, {fmt(x1*0.4+fx)} {fmt(y0+(y1-y0)*0.75-6)}, {fmt(x1+fx)} {y1}"
        body += (f'<path d="{d}" stroke="#7a120e" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op}"/>'
                 f'<path d="{d}" stroke="#b4342a" stroke-width="{w*0.35:.1f}" fill="none" stroke-linecap="round" opacity="{op*0.6:.2f}" transform="translate(0,{-w*0.2:.1f})"/>')
    return (f'<defs><clipPath id="{fid}"><path d="{face_d(S, p)}"/></clipPath><clipPath id="{wid}"><rect x="-200" y="-400" width="{fmt(xr+200)}" height="500"/></clipPath></defs>'
            f'<g clip-path="url(#{fid})"><g clip-path="url(#{wid})"><g opacity="{a:.2f}">{body}</g></g></g>')

def coin_band(c, S, p, t):
    """a row of small silver coins hanging from the scarf's edge over the forehead (Leyli)"""
    col = S.get("coin_col", "#e4e6ea"); dark = S.get("coin_dark", "#8a8e98")
    o = f'<path d="M -84 -268 C -50 -290, 50 -290, 84 -268" stroke="{dark}" stroke-width="{c.sw(3)}" fill="none"/>'
    for i in range(9):
        u = i / 8
        x = -76 + 152 * u
        y = -276 - 16 * math.sin(math.pi * u) + 14
        sw_ = 2.2 * math.sin(t * 3.1 + i * 0.9) * p.get("wind", 0.4)
        o += (f'<path d="M {fmt(x)} {fmt(y - 10)} L {fmt(x + sw_)} {fmt(y - 2)}" stroke="{dark}" stroke-width="{c.sw(1.6)}"/>'
              f'<circle cx="{fmt(x + sw_)}" cy="{fmt(y + 4)}" r="7.5" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(1.4)}"/>'
              f'<circle cx="{fmt(x + sw_ - 2)}" cy="{fmt(y + 2)}" r="2.4" fill="#ffffff" opacity="0.8"/>')
    return o


def braids(c, S, p, t):
    """two plaits that come out under the scarf at the jaw and fall over the chest (Leyli); they sway with the wind and the turn"""
    col = S["hair_col"]; hi = S.get("hair_hi", "#3b2a1f"); tie = S.get("braid_tie", "#c4202a")
    s = p["turn"]; wind = p.get("wind", 0.4)
    o = ""
    for side in (-1, 1):
        x0, y0 = side * 56 + 10 * s, -64
        sway = 8 * wind * math.sin(t * 1.9 + side) + 18 * s
        ctrl = [(x0, y0), (side * 62 + 6 * s, 40), (side * 66 + sway * 0.6, 170), (side * 58 + sway, 290)]
        pts = [_bez(*ctrl, k / 16) for k in range(17)]
        for k in range(len(pts) - 1, 0, -1):          # plaits from the end up, so the upper ones overlap the lower ones
            (xa, ya), (xb, yb) = pts[k - 1], pts[k]
            ang = math.degrees(math.atan2(yb - ya, xb - xa))
            off = 6 if k % 2 else -6
            mx, my = (xa + xb) / 2 + off * math.cos(math.radians(ang + 90)), (ya + yb) / 2 + off * math.sin(math.radians(ang + 90))
            w = 12 - 3 * (k / 16)
            o += (f'<ellipse cx="{fmt(mx)}" cy="{fmt(my)}" rx="{fmt(math.hypot(xb - xa, yb - ya) * 0.95)}" ry="{fmt(w)}" '
                  f'transform="rotate({fmt(ang + (32 if k % 2 else -32))},{fmt(mx)},{fmt(my)})" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                  f'<path d="M {fmt(mx - 5)} {fmt(my - 3)} q 5 -3 10 0" stroke="{hi}" stroke-width="{c.sw(2)}" fill="none" opacity="0.85"/>')
        ex, ey = pts[-1]
        o += (f'<rect x="{fmt(ex - 12)}" y="{fmt(ey - 4)}" width="24" height="14" rx="5" fill="{tie}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
              f'<path d="M {fmt(ex - 10)} {fmt(ey + 10)} Q {fmt(ex - 4)} {fmt(ey + 40)} {fmt(ex - 12 + sway * 0.3)} {fmt(ey + 52)} '
              f'M {fmt(ex)} {fmt(ey + 10)} L {fmt(ex + sway * 0.3)} {fmt(ey + 56)} M {fmt(ex + 10)} {fmt(ey + 10)} Q {fmt(ex + 6)} {fmt(ey + 40)} {fmt(ex + 12 + sway * 0.3)} {fmt(ey + 50)}" '
              f'stroke="{col}" stroke-width="{c.sw(6)}" fill="none" stroke-linecap="round"/>')
    return o


def head(c, S, p, t):
    turn = p["turn"]
    face_x = 12 * turn
    o = (face_shape(c, S, p) + ears(c, S, p) +
         f'<ellipse cx="{fmt(-40+face_x)}" cy="-182" rx="32" ry="19" fill="#7a4630" opacity="0.18"/>'
         f'<ellipse cx="{fmt(40+face_x)}" cy="-182" rx="30" ry="19" fill="#7a4630" opacity="0.12"/>')
    if p.get("red", 0) > 0:
        o += red_face(c, S, p)
    if S.get("div"):        # (the old she-div of Mah Pishani part 3: div_fur=False, tusks=False, one_tooth=True)
        o += (div_ears(c, S, p) + (div_fur(c, S, p, t) if S.get("div_fur", True) else "") + div_mouth(c, S, p) +
              (tusks(c, S, p) if S.get("tusks", True) else ""))
    elif S["beard"]:
        o += beard(c, S, p, t)
    else:
        o += lips(c, S, p)
    o += nose(c, S, p)
    o += eye(c, S, -40 + face_x, -178, 1 + 0.04 * turn, p["blink"], p["gx"], p["gy"], -1, p["sad"])
    o += eye(c, S, 40 + face_x, -178, 1 - 0.18 * turn, p["blink"], p["gx"], p["gy"], 1, p["sad"])
    o += brow(c, S, -40 + face_x, -206, -1, p["brow"], p["furrow"], p["sad"]) + brow(c, S, 40 + face_x, -206, 1, p["brow"], p["furrow"], p["sad"])
    o += hair_top(c, S, p, t) + headwear(c, S, p, t) + scarf_front(c, S, p, t)
    if S.get("coins"):
        o += coin_band(c, S, p, t)
    if S.get("braids"):
        o += braids(c, S, p, t)
    if S["hair"] == "braids40":
        o += braids_front(c, S, p, t)
    if S.get("moon"):     # Mah Pishani: a silver crescent moon on the forehead and a small star on the chin (pose moon 0..1: how bright)
        o += moon_mark(c, S, p, t)
    if p.get("veil", 0) > 0 and S["head"] == "scarf":     # Mah Pishani part 3: the scarf pulled down over the brow and up over the chin
        o += veil(c, S, p, t)
    if S.get("donkey_tail") and p.get("tail", 1.0) > 0:  # Mah Pishani part 4: the stepsister's donkey's tail (over the veil's edge)
        o += donkey_tail(c, S, p, t)
    if p["glow"] > 0:   # the omen: blood-red glow at the roots of the hair
        g = p["glow"]
        o += (f'<path d="M -104 -236 C -112 -290, -80 -336, 0 -356 C 80 -336, 112 -290, 104 -236" stroke="#ff2a1a" stroke-width="{c.sw(14)}" fill="none" opacity="{0.55*g:.2f}" filter="url(#glowf)"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ff3020" opacity="{0.9*g:.2f}"/>' for x, y in [(-90, -262), (-60, -300), (-20, -322), (20, -326), (60, -306), (92, -266), (-100, -230), (100, -228)]))
    return o

def veil(c, S, p, t):
    """Mah Pishani part 3: the girl hides her moon and star: the scarf pulled down over the brow and its end wrapped up over the chin.
    pose veil 0..1 (1: covered, 0: pulled back); while the moon shines, its light leaks out along the cloth's edges"""
    k = max(0.0, min(1.0, p.get("veil", 0.0)))
    col = S["scarf_col"]; ed = S["scarf_edge"]; s = p["turn"]; fx = 10 * s
    yl = -262 + 50 * k                         # the lower edge of the brow band
    brow_d = (f"M -100 -268 C -60 -298, 60 -298, 100 -268 L {fmt(98)} {fmt(yl + 6)} C {fmt(60 + fx)} {fmt(yl - 6)}, {fmt(-60 + fx)} {fmt(yl - 6)}, "
              f"-98 {fmt(yl + 6)} Z")
    yt = -52 - 40 * k                          # the upper edge of the chin wrap
    chin_d = (f"M -96 {fmt(yt + 16)} C {fmt(-50 + fx)} {fmt(yt - 2)}, {fmt(50 + fx)} {fmt(yt - 2)}, 96 {fmt(yt + 16)} L 84 -20 "
              f"C 40 4, -40 4, -84 -20 Z")
    lit = S.get("moon") and p.get("moon", 0) > 0
    m = p.get("moon", 0.0) if lit else 0.0
    o = ""
    for d, edge_y, sign in ((brow_d, yl, 1), (chin_d, yt, -1)):
        o += f'<path d="{d}" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.4)}" stroke-linejoin="round"/>'
        e = f"M -96 {fmt(edge_y + 4 + (0 if sign > 0 else 12))} C {fmt(-50 + fx)} {fmt(edge_y - 8 + (0 if sign > 0 else 6))}, {fmt(50 + fx)} {fmt(edge_y - 8 + (0 if sign > 0 else 6))}, 96 {fmt(edge_y + 4 + (0 if sign > 0 else 12))}"
        if m > 0:
            tw = 0.8 + 0.2 * math.sin(t * 2.3)
            o += (f'<path d="{e}" stroke="#e6f2ff" stroke-width="{c.sw(14)}" fill="none" opacity="{0.45 * m * tw:.2f}" filter="url(#glowf)"/>'
                  f'<path d="{e}" stroke="#f4faff" stroke-width="{c.sw(3)}" fill="none" opacity="{0.6 * m * tw:.2f}"/>')
        o += f'<path d="{e}" stroke="{ed}" stroke-width="{c.sw(4)}" fill="none" opacity="0.9"/>'
    o += f'<path d="M -70 -282 C -30 -292, 30 -292, 70 -282" stroke="#ffffff" stroke-width="{c.sw(4)}" fill="none" opacity="0.15"/>'
    return o


def moon_mark(c, S, p, t):
    """Mah Pishani: the crescent moon shining on the forehead (head coords; tilted, horns up to the right) and a small star on the chin.
    pose moon 0..1 sets how strongly they shine (0: not there yet); spec star=False leaves the star out."""
    k = p.get("moon", 1.0)
    if k <= 0:
        return ""
    fx = 12 * p["turn"]
    cx, cy = fx, -240
    R, r2, d = 20.0, 18.0, 9.0
    x = (R * R - r2 * r2 + d * d) / (2 * d); y = math.sqrt(max(1.0, R * R - x * x))
    cres = (f"M {fmt(x)} {fmt(-y)} A {fmt(R)} {fmt(R)} 0 1 0 {fmt(x)} {fmt(y)} A {fmt(r2)} {fmt(r2)} 0 0 1 {fmt(x)} {fmt(-y)} Z")
    tw = 0.85 + 0.15 * math.sin(t * 2.3) * math.sin(t * 1.7 + 0.6)
    o = (f'<circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="58" fill="#dfeeff" opacity="{0.22 * k * tw:.2f}" filter="url(#glowf)"/>'
         f'<circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="34" fill="#f4f9ff" opacity="{0.42 * k * tw:.2f}" filter="url(#glowf)"/>'
         f'<g transform="translate({fmt(cx)},{fmt(cy)}) rotate(-35)" opacity="{min(1.0, 0.25 + 0.75 * k):.2f}">'
         f'<path d="{cres}" fill="#f6faff" stroke="#8ea6c4" stroke-width="{c.sw(1.6)}"/>'
         f'<path d="M {fmt(-R + 5)} -6 C {fmt(-R + 4)} 2, {fmt(-R + 6)} 8, {fmt(-R + 9)} 12" stroke="#ffffff" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.9"/>'
         f'</g>')
    if S.get("star", True):
        sx, sy = 4 * p["turn"] + 2, -80
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = 10 if i % 2 == 0 else 4.2
            pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
        o += (f'<circle cx="{fmt(sx)}" cy="{fmt(sy)}" r="16" fill="#fff6d0" opacity="{0.35 * k * tw:.2f}" filter="url(#glowf)"/>'
              f'<path d="M {P(pts)} Z" fill="#fff8dc" stroke="#b8a46a" stroke-width="{c.sw(1.2)}" opacity="{min(1.0, 0.25 + 0.75 * k):.2f}"/>')
    return o

def donkey_tail(c, S, p, t):
    """Mah Pishani part 4: a donkey's tail growing from the middle of the forehead (spec donkey_tail=True). It flops over to the picture's
    right, past the outer corner of the eye, and hangs down beside the cheek to below the jaw, ending in a dark tuft, so the eyes and
    mouth stay free. pose tail 0..1: how much of it there is (it grows out of the forehead); tail_wag: extra swing of the end (-1..1, +
    outwards), on top of a slow sway of its own; with veil > 0 its root comes out from under the scarf's brow band."""
    k = max(0.0, min(1.0, p.get("tail", 1.0)))
    fx = 12 * p["turn"]
    yr = -250.0
    if p.get("veil", 0) > 0 and S["head"] == "scarf":
        yr = max(yr, -262 + 50 * min(1.0, p["veil"]) - 2)
    wag = p.get("tail_wag", 0.0) + 0.18 * math.sin(t * 2.3) + 0.08 * math.sin(t * 5.1 + 1.0)
    col = S.get("tail_col", "#8d7c6a"); dark = S.get("tail_dark", "#5e4f42"); hi = S.get("tail_hi", "#b4a490"); tuft = S.get("tail_tuft", "#2a1c14")
    sp = [(fx + 2, yr), (fx + 64, yr + 2), (fx + 110 + 10 * wag, yr + 64), (fx + 118 + 46 * wag, yr + 246)]
    n = 18
    pts = [_bez(*sp, u * k / n) for u in range(n + 1)]
    L_, R_ = [], []
    for i, (x, y) in enumerate(pts):
        (xa, ya), (xb, yb) = pts[max(0, i - 1)], pts[min(n, i + 1)]
        dx, dy = xb - xa, yb - ya; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = lerp(15, 9, i / n)
        L_.append((x + nx * w, y + ny * w)); R_.append((x - nx * w, y - ny * w))
    body = "M " + P(L_ + R_[::-1]) + " Z"
    o = (f'<path d="{body}" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.4)}" stroke-linejoin="round"/>'
         f'<path d="M {P(pts[1:-1])}" stroke="{hi}" stroke-width="{c.sw(3)}" fill="none" opacity="0.6" transform="translate(-3,-2)"/>')
    for i in range(2, n - 1, 3):          # little bands of hair along it
        (x, y), (xb, yb) = pts[i], pts[i + 1]
        o += f'<path d="M {fmt(x - 6)} {fmt(y)} q 6 4 12 0" stroke="{dark}" stroke-width="{c.sw(1.8)}" fill="none" opacity="0.8"/>'
    o += f'<ellipse cx="{fmt(fx + 2)}" cy="{fmt(yr + 2)}" rx="16" ry="9" fill="{dark}" stroke="{OUT}" stroke-width="{c.sw(1.8)}"/>'
    if k > 0.55:                          # the tuft at its end: a dark brush of hair
        (ex, ey), (px_, py_) = pts[-1], pts[-3]
        ang = math.degrees(math.atan2(ey - py_, ex - px_)) - 90
        sz = min(1.0, (k - 0.55) / 0.45)
        sway = 6 * math.sin(t * 4.0)
        tf = (f"M -12 -6 C -26 20, -24 52, -10 {fmt(70 * sz)} C -4 {fmt(80 * sz)}, 6 {fmt(80 * sz)}, 12 {fmt(68 * sz)} "
              f"C 26 50, 24 18, 12 -6 Z")
        strands = "".join(f'<path d="M {sx} 6 Q {fmt(sx * 1.4 + sway * 0.3)} {fmt(40 * sz)} {fmt(sx * 1.2 + sway)} {fmt(74 * sz)}" stroke="#4a3a2c" '
                          f'stroke-width="{c.sw(1.6)}" fill="none" opacity="0.8"/>' for sx in (-8, -2, 4, 9))
        o += (f'<g transform="translate({fmt(ex)},{fmt(ey)}) rotate({fmt(ang)})">'
              f'<path d="{tf}" fill="{tuft}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>{strands}</g>')
    return o


# ============================================================== body
FEET = 1290

def arm_pts(shoulder, a1, a2, l1, l2, side):
    sx, sy = shoulder
    r1 = math.radians(a1); r2 = math.radians(a1 - a2)
    ex = sx + side * math.sin(r1) * l1; ey = sy + math.cos(r1) * l1
    hx = ex + side * math.sin(r2) * l2; hy = ey + math.cos(r2) * l2
    return (ex, ey), (hx, hy)

def limb(c, a, b, w0, w1, fill, sw=2.6):
    ax, ay = a; bx, by = b
    dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    pts = [(ax + nx * w0, ay + ny * w0), (bx + nx * w1, by + ny * w1), (bx - nx * w1, by - ny * w1), (ax - nx * w0, ay - ny * w0)]
    return (f'<path d="M {P(pts)} Z" fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(sw)}" stroke-linejoin="round"/>'
            f'<circle cx="{fmt(bx)}" cy="{fmt(by)}" r="{fmt(w1)}" fill="{fill}"/>')

def _nail(c, x, y, ang, ln=22):
    """a long curved fingernail from (x, y) pointing at angle ang (degrees, 0 = up, + = to the right): the old she-div's"""
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a); nx, ny = -uy, ux
    tx, ty = x + ux * ln + nx * ln * 0.35, y + uy * ln + ny * ln * 0.35
    return (f'<path d="M {fmt(x - nx * 5)} {fmt(y - ny * 5)} Q {fmt(x + ux * ln * 0.7 - nx * 3)} {fmt(y + uy * ln * 0.7 - ny * 3)} {fmt(tx)} {fmt(ty)} '
            f'Q {fmt(x + ux * ln * 0.55 + nx * 6)} {fmt(y + uy * ln * 0.55 + ny * 6)} {fmt(x + nx * 5)} {fmt(y + ny * 5)} Z" fill="#e8dcae" stroke="{OUT}" '
            f'stroke-width="{c.sw(1.8)}" stroke-linejoin="round"/>')


def hand(c, S, x, y, ang, side, closed=True):
    sk, sh, hi = SKINS[S["skin"]]
    r = 24
    nails = S.get("nails")     # Mah Pishani part 3: the old she-div's long nails
    if not closed:      # an open palm, fingers up (a "stop" sign, a blessing): pose openR / openL
        out = f'<path d="M {fmt(x - 22)} {fmt(y - 14)} C {fmt(x - 26)} {fmt(y + 22)}, {fmt(x + 26)} {fmt(y + 22)}, {fmt(x + 22)} {fmt(y - 14)} Z" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
        for k, (dx, ln, a) in enumerate(((-16, 30, -10), (-5, 38, -3), (6, 36, 3), (16, 28, 10))):
            bx, by = x + dx, y - 10
            ex, ey = bx + math.sin(math.radians(a)) * ln, by - math.cos(math.radians(a)) * ln
            if nails:
                out += _nail(c, ex, ey - 4, a + 8 * side, 24)
            out += (f'<path d="M {fmt(bx)} {fmt(by)} L {fmt(ex)} {fmt(ey)}" stroke="{OUT}" stroke-width="{c.sw(14)}" stroke-linecap="round"/>'
                    f'<path d="M {fmt(bx)} {fmt(by)} L {fmt(ex)} {fmt(ey)}" stroke="{sk}" stroke-width="{c.sw(9.6)}" stroke-linecap="round"/>')
        tx = x - side * 24
        out += (f'<path d="M {fmt(x - side * 14)} {fmt(y + 6)} L {fmt(tx - side * 8)} {fmt(y - 16)}" stroke="{OUT}" stroke-width="{c.sw(14)}" stroke-linecap="round"/>'
                f'<path d="M {fmt(x - side * 14)} {fmt(y + 6)} L {fmt(tx - side * 8)} {fmt(y - 16)}" stroke="{sk}" stroke-width="{c.sw(9.6)}" stroke-linecap="round"/>')
        return out + f'<path d="M {fmt(x - 18)} {fmt(y - 10)} C {fmt(x - 20)} {fmt(y + 16)}, {fmt(x + 20)} {fmt(y + 16)}, {fmt(x + 18)} {fmt(y - 10)} Z" fill="{sk}"/>'
    d = (f"M {fmt(x-r*0.9)} {fmt(y-r*0.4)} C {fmt(x-r)} {fmt(y+r*0.9)}, {fmt(x+r)} {fmt(y+r*0.9)}, {fmt(x+r*0.9)} {fmt(y-r*0.4)} "
         f"C {fmt(x+r*0.6)} {fmt(y-r)}, {fmt(x-r*0.6)} {fmt(y-r)}, {fmt(x-r*0.9)} {fmt(y-r*0.4)} Z")
    thumb = f'<ellipse cx="{fmt(x+side*-r*0.9)}" cy="{fmt(y-r*0.1)}" rx="{fmt(r*0.35)}" ry="{fmt(r*0.5)}" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    claws = "".join(_nail(c, x - r * 0.55 + k * r * 0.55, y + r * 0.62, 180 - side * (12 - 10 * k), 18) for k in range(3)) if nails else ""
    return f'<g transform="rotate({fmt(ang)},{fmt(x)},{fmt(y)})">' + claws + thumb + f'<path d="{d}" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>' + "</g>"

def garment(c, S, p, t):
    """torso + skirt of the garment, in neck-base coords (already body-scaled by the caller)"""
    g = S["garment"]; col = S["col"]; col2 = S["col2"]; b = S["build"]; k = S["kind"]
    shw = (150 if k == "woman" else 172) * b
    waist = (118 if k == "woman" else 150) * b
    hem_y = {"tunic": 640, "robe": 1130, "dress": 1210, "coat": 1080, "child": 700, "div": 470}.get(g, 640)
    hem_w = {"tunic": 170, "robe": 210, "dress": 230, "coat": 220, "child": 160, "div": 160}.get(g, 170) * b
    ph = p["phase"]; walking = p["legs"] == "walk"
    sway = (14 * math.sin(ph) if walking else 4 * math.sin(t * 1.7)) * (1 if g in ("robe", "dress", "coat") else 0.5)
    sit = p["legs"] == "sit"
    if sit:
        hem_y = 560; hem_w = 330 * b
    if p["legs"] == "none":
        hem_y = min(hem_y, 760); hem_w = min(hem_w, 200 * b)
    hem = [(-hem_w + sway, hem_y), (-hem_w * 0.5 + sway, hem_y + 10), (hem_w * 0.5 + sway, hem_y + 10), (hem_w + sway, hem_y)]
    if S.get("rags") and not sit:          # a torn hem: points that hang down unevenly
        hem = [(-hem_w + sway, hem_y)]
        for i, (u, dy) in enumerate(((0.16, 46), (0.3, -6), (0.42, 58), (0.55, 4), (0.68, 70), (0.8, -4), (0.9, 40))):
            hem.append((-hem_w + 2 * hem_w * u + sway * (1.1 + 0.2 * math.sin(t * 2 + i)), hem_y + dy))
        hem.append((hem_w + sway, hem_y))
    pts = [(-40, 2), (-shw * 0.55, 10), (-shw, 50), (-shw * 1.02, 160), (-waist, 400)] + hem + [
           (waist, 400), (shw * 1.02, 160), (shw, 50), (shw * 0.55, 10), (40, 2)]
    d = smooth_path(pts)
    out = rimmed(c, d, col, dx=3, dy=-1)
    cid = c.uid("gc")
    pat = ""
    if S["pattern"] == "brocade":
        for r in range(int(hem_y / 46)):
            for cc in range(-6, 7):
                x = cc * 38 + (19 if r % 2 else 0); y = 60 + r * 46
                pat += f'<path d="M {x} {y-9} L {x+7} {y} L {x} {y+9} L {x-7} {y} Z" fill="#d8a64a" opacity="0.5"/>'
    elif S["pattern"] == "scales":          # lamellar armour
        sc = S.get("scale_col", "#000000")
        for r in range(int(hem_y / 36)):
            for cc in range(-7, 8):
                x = cc * 36 + (18 if r % 2 else 0); y = 40 + r * 36
                pat += f'<path d="M {x-18} {y} C {x-18} {y+24}, {x+18} {y+24}, {x+18} {y}" stroke="{sc}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.5"/>'
    elif S["pattern"] == "stars":           # Mah Pishani part 5: a dress like the night sky, sprinkled with little silver stars (star_col)
        sc = S.get("star_col", "#e8eeff")
        for r in range(int(hem_y / 52) + 1):
            for cc in range(-6, 7):
                x = cc * 44 + (22 if r % 2 else 0) + 9 * math.sin(r * 2.3 + cc); y = 46 + r * 52 + 8 * math.cos(cc * 1.7 + r)
                a = 6 + 4 * ((r * 7 + cc * 3) % 3)
                pat += (f'<path d="M {fmt(x)} {fmt(y - a)} Q {fmt(x + a * 0.16)} {fmt(y - a * 0.16)} {fmt(x + a)} {fmt(y)} Q {fmt(x + a * 0.16)} {fmt(y + a * 0.16)} '
                        f'{fmt(x)} {fmt(y + a)} Q {fmt(x - a * 0.16)} {fmt(y + a * 0.16)} {fmt(x - a)} {fmt(y)} Q {fmt(x - a * 0.16)} {fmt(y - a * 0.16)} {fmt(x)} {fmt(y - a)} Z" '
                        f'fill="{sc}" opacity="0.9"/>')
    elif S["pattern"] == "stripes":
        for cc in range(-8, 9):
            pat += f'<path d="M {cc*34} 0 L {cc*34 + 20} {hem_y+20}" stroke="{col2}" stroke-width="{c.sw(6)}" opacity="0.5"/>'
    shade = smooth_path([(-shw, 50), (-shw * 1.02, 160), (-waist, 400), (-hem_w + sway, hem_y), (-hem_w * 0.55 + sway, hem_y + 8), (-waist * 0.55, 400), (-shw * 0.6, 120)])
    folds = ""
    if g in ("robe", "dress", "coat") and not sit:
        for fx in (-0.5, 0.0, 0.45):
            folds += f'<path d="M {fmt(fx*waist)} 420 C {fmt(fx*waist+sway*0.3)} 700, {fmt(fx*hem_w*0.9+sway*0.6)} 900, {fmt(fx*hem_w+sway)} {fmt(hem_y)}" stroke="{col2}" stroke-width="{c.sw(5)}" fill="none" opacity="0.55"/>'
    extra = ""
    if g == "div":           # Hasan Kachal: the div's bare chest: a mat of fur, a big belly
        fc = S.get("fur_col", "#3a2414")
        fur = bumpy([(-shw * 0.62, 70), (-shw * 0.3, 40), (0, 54), (shw * 0.3, 40), (shw * 0.62, 70), (shw * 0.46, 170), (shw * 0.18, 250),
                     (0, 300), (-shw * 0.18, 250), (-shw * 0.46, 170)], 10)
        extra += (f'<path d="{smooth_path(fur)}" fill="{fc}" opacity="0.92"/>'
                  + "".join(f'<path d="M {fmt(x)} {fmt(y)} q 6 -12 14 -4" stroke="{S.get("hair_hi", "#5a3a20")}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.8"/>'
                            for x, y in ((-60, 110), (-20, 150), (24, 120), (60, 160), (-30, 210), (10, 240), (-80, 80), (80, 84)))
                  + f'<path d="M {fmt(-waist * 0.7)} 330 C {fmt(-waist * 0.3)} 372, {fmt(waist * 0.3)} 372, {fmt(waist * 0.7)} 330" stroke="{col2}" stroke-width="{c.sw(4)}" fill="none" opacity="0.7"/>'
                  + f'<path d="M -6 342 q 6 8 12 0" stroke="{OUT}" stroke-width="{c.sw(2.4)}" fill="none" opacity="0.7"/>')
    if S.get("patches"):     # Hasan Kachal: patches of other cloth sewn on with big stitches (a poor family's clothes)
        pc1 = S.get("patch", "#b8a888"); pc2 = S.get("patch2", "#6a7a8a")
        y2 = {"dress": 820, "robe": 760}.get(g, 500) if not sit else 470
        for (px, py, pw, ph_, rot, pcol) in ((-shw * 0.48, 190, 62, 54, -7, pc1), (waist * 0.38, y2, 66, 58, 9, pc2), (shw * 0.55, 120, 40, 36, 4, pc2)):
            extra += (f'<g transform="rotate({rot},{fmt(px)},{fmt(py)})"><rect x="{fmt(px - pw / 2)}" y="{fmt(py - ph_ / 2)}" width="{pw}" height="{ph_}" rx="4" fill="{pcol}" '
                      f'stroke="{OUT}" stroke-width="{c.sw(2)}"/><rect x="{fmt(px - pw / 2 + 7)}" y="{fmt(py - ph_ / 2 + 7)}" width="{pw - 14}" height="{ph_ - 14}" rx="2" '
                      f'fill="none" stroke="#f2ead6" stroke-width="{c.sw(2)}" stroke-dasharray="{c.sw(6)} {c.sw(5)}" opacity="0.75"/></g>')
    out += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{pat}<path d="{shade}" fill="{col2}" opacity="0.55"/>{folds}{extra}</g>'
    if g == "div":           # the div's loincloth of a spotted hide, from the belt to a ragged hem, swinging as he walks
        lc = S.get("cloth", "#c99a3c"); spot = S.get("cloth_spot", "#4a2a12")
        hw2 = 205 * b; yb = 380
        y0h, y1h, kd = (700, 712, 1.0) if not sit else (548, 556, 0.5)     # sitting (Hasan Kachal part 3): the hide spread over the lap
        if sit:
            hw2 = 250 * b
        hem2 = [(-hw2 + sway, y0h)]
        for i, (u, dy) in enumerate(((0.12, 40), (0.25, -2), (0.38, 46), (0.5, 6), (0.63, 50), (0.76, 0), (0.88, 38))):
            hem2.append((-hw2 + 2 * hw2 * u + sway * (1.1 + 0.15 * math.sin(t * 2 + i)), y1h + dy * kd))
        hem2.append((hw2 + sway, y0h))
        lpts = [(-waist * 1.06, yb - 6), (-waist * 1.12, 470)] + hem2 + [(waist * 1.12, 470), (waist * 1.06, yb - 6)]
        ld = "M " + P(lpts) + " Z"
        lid = c.uid("lc")
        r_ = random.Random(7)
        spots = "".join(f'<ellipse cx="{fmt(r_.uniform(-hw2, hw2))}" cy="{fmt(r_.uniform(yb + 10, 760))}" rx="{fmt(r_.uniform(8, 15))}" ry="{fmt(r_.uniform(6, 11))}" '
                        f'fill="{spot}" opacity="0.8" transform="rotate({r_.uniform(-30, 30):.0f})"/>' for _ in range(26))
        out += (rimmed(c, ld, lc, dx=2, dy=-1) + f'<clipPath id="{lid}"><path d="{ld}"/></clipPath><g clip-path="url(#{lid})">{spots}'
                f'<path d="M {fmt(-hw2)} 470 L {fmt(-waist * 0.4)} 470 L {fmt(-hw2 * 0.55 + sway)} 760 L {fmt(-hw2 + sway)} 760 Z" fill="{col2}" opacity="0.35"/></g>')
    if S.get("rags") and not sit:          # tears and a patch
        out += (f'<path d="M {fmt(-waist * 0.5)} 520 l 18 40 l -10 30 M {fmt(waist * 0.3)} 700 l -14 50 l 12 34 M {fmt(-shw * 0.6)} 160 l 20 30" '
                f'stroke="{col2}" stroke-width="{c.sw(4)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M {fmt(waist * 0.2)} 300 l 60 -6 l 4 52 l -58 6 Z" fill="{S.get("patch", "#b8a888")}" stroke="{OUT}" stroke-width="{c.sw(1.8)}" opacity="0.9"/>')
    # collar / front opening
    if g in ("robe", "coat"):
        out += f'<path d="M -40 4 L 30 400 L {fmt(30+sway*0.6)} {fmt(hem_y)}" stroke="{col2}" stroke-width="{c.sw(4)}" fill="none"/>'
    out += f'<path d="M -58 4 C -40 34, 40 34, 58 4" stroke="{S.get("trim","#d8a64a")}" stroke-width="{c.sw(10)}" fill="none" stroke-linecap="round"/>'
    if S["fur"]:
        fpts = bumpy([(-shw * 0.9, 30), (-60, -6), (0, 10), (60, -6), (shw * 0.9, 30), (shw * 0.6, 70), (0, 60), (-shw * 0.6, 70)], 8)
        out += rimmed(c, smooth_path(fpts), S["fur"], dx=2, dy=-2)
        out += f'<path d="M -50 60 L -30 {hem_y} M 50 60 L 30 {hem_y}" stroke="{S["fur"]}" stroke-width="{c.sw(22)}" opacity="0.95"/>' if g == "coat" else ""
    belt_y = 380
    if S.get("apron") and not sit:          # a cook's apron from the waist down, with a strap round the neck
        aw = waist * 0.78
        ah = S.get("apron_hem", hem_y - 60)  # where it ends (a blacksmith's leather apron hangs below a short tunic: apron_hem ~1000)
        out += (f'<path d="M -42 6 L {fmt(-aw * 0.55)} {belt_y - 10} M 42 6 L {fmt(aw * 0.55)} {belt_y - 10}" stroke="{S.get("apron_strap", "#8a7a5a")}" stroke-width="{c.sw(8)}" fill="none"/>'
                f'<path d="M {fmt(-aw * 0.6)} 150 L {fmt(aw * 0.6)} 150 L {fmt(aw * 0.62)} {belt_y} L {fmt(aw)} {belt_y + 20} L {fmt(aw * 0.95 + sway * 0.5)} {fmt(ah)} '
                f'L {fmt(-aw * 0.95 + sway * 0.5)} {fmt(ah)} L {fmt(-aw)} {belt_y + 20} L {fmt(-aw * 0.62)} {belt_y} Z" fill="{S["apron"]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M {fmt(-aw * 0.5)} {fmt(ah - 140)} L {fmt(aw * 0.5)} {fmt(ah - 140)}" stroke="{S.get("apron_strap", "#8a7a5a")}" stroke-width="{c.sw(3)}" opacity="0.5"/>')
    if S["belt"] and not sit:
        out += f'<path d="M {fmt(-waist*1.02)} {belt_y} L {fmt(waist*1.02)} {belt_y} L {fmt(waist*1.02)} {belt_y+30} L {fmt(-waist*1.02)} {belt_y+30} Z" fill="{S["belt"]}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
        if S.get("buckle", True):
            out += f'<rect x="-18" y="{belt_y-4}" width="36" height="38" rx="6" fill="#b9832f" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
    if S["sash"]:
        out += f'<path d="M {fmt(-waist)} {belt_y-6} L {fmt(waist)} {belt_y-6} L {fmt(waist)} {belt_y+34} L {fmt(-waist)} {belt_y+34} Z" fill="{S["sash"]}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
        out += f'<path d="M 30 {belt_y+30} l 10 90 l 26 -6 l -10 -84 Z" fill="{S["sash"]}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    if S.get("strap"):
        out += (f'<path d="M 120 40 L 150 70 L -110 330 L -150 300 Z" fill="#3a2414" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<circle cx="18" cy="190" r="17" fill="#b9832f" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>')
    return out, hem_y, hem_w, sway

def legs(c, S, p, t, hem_y, hem_w, sway):
    st = p["legs"]
    if st in ("sit", "none"):
        if st == "sit":
            # crossed legs / knees as a wide base with boots peeking
            return (f'<ellipse cx="-200" cy="575" rx="46" ry="22" fill="{S["boots"]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                    f'<ellipse cx="200" cy="575" rx="46" ry="22" fill="{S["boots"]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>')
        return ""
    ph = p["phase"]
    out = ""
    if S.get("div"):         # Hasan Kachal: the div's thick bare legs and big bare feet with claws
        b = S["build"]; sk, sh, hi = SKINS[S["skin"]]
        for side in (-1, 1):
            lift = max(0, math.sin(ph + (0 if side < 0 else math.pi))) * 30 if st == "walk" else 0
            fx = side * 62 * b + (20 * math.cos(ph + (0 if side < 0 else math.pi)) if st == "walk" else 0)
            top = 560; lw_ = 40 * b
            out += (f'<path d="M {fmt(fx - lw_)} {fmt(top)} L {fmt(fx + lw_)} {fmt(top)} C {fmt(fx + lw_ * 1.1)} {fmt(900)}, {fmt(fx + lw_ * 0.8)} {fmt(1100 - lift)}, '
                    f'{fmt(fx + lw_ * 0.85)} {fmt(FEET - 60 - lift)} L {fmt(fx - lw_ * 0.85)} {fmt(FEET - 60 - lift)} C {fmt(fx - lw_ * 0.8)} {fmt(1100 - lift)}, '
                    f'{fmt(fx - lw_ * 1.1)} 900, {fmt(fx - lw_)} {fmt(top)} Z" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                    f'<path d="M {fmt(fx - side * lw_ * 0.6)} {fmt(top + 40)} C {fmt(fx - side * lw_ * 0.7)} 900, {fmt(fx - side * lw_ * 0.5)} {fmt(1100 - lift)}, {fmt(fx - side * lw_ * 0.55)} {fmt(FEET - 70 - lift)}" '
                    f'stroke="{sh}" stroke-width="{c.sw(14)}" fill="none" opacity="0.6"/>')
            for k in range(4):     # fur on the shins
                yy = 960 + k * 50 - lift
                out += f'<path d="M {fmt(fx - lw_ * 0.6 + k * 8)} {fmt(yy)} q {fmt(side * 10)} 8 {fmt(side * 4)} 20" stroke="{S.get("fur_col", "#3a2414")}" stroke-width="{c.sw(3)}" fill="none" opacity="0.8"/>'
            heel, toe = fx - side * 50 * b, fx + side * 96 * b
            fy = FEET - lift
            foot = (f"M {fmt(fx - side * 38 * b)} {fmt(fy - 80)} L {fmt(fx + side * 30 * b)} {fmt(fy - 80)} C {fmt(fx + side * 44 * b)} {fmt(fy - 40)}, "
                    f"{fmt(toe)} {fmt(fy - 36)}, {fmt(toe + side * 6)} {fmt(fy - 8)} L {fmt(toe)} {fmt(fy)} L {fmt(heel)} {fmt(fy)} C {fmt(heel - side * 6)} {fmt(fy - 30)}, "
                    f"{fmt(heel)} {fmt(fy - 60)}, {fmt(fx - side * 38 * b)} {fmt(fy - 80)} Z")
            out += f'<path d="{foot}" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
            for k in range(3):     # toes and claws
                tx = toe - side * (6 + k * 22 * b); ty = fy - 4
                out += (f'<path d="M {fmt(tx - side * 18)} {fmt(ty - 22)} q {fmt(side * 10)} -6 {fmt(side * 16)} 6" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/>'
                        f'<path d="M {fmt(tx - side * 2)} {fmt(ty - 12)} l {fmt(side * 16)} 6 l {fmt(-side * 14)} 8 Z" fill="#efe3c4" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>')
        return out
    for side in (-1, 1):
        lift = max(0, math.sin(ph + (0 if side < 0 else math.pi))) * 26 if st == "walk" else 0
        fx = side * 58 + (18 * math.cos(ph + (0 if side < 0 else math.pi)) if st == "walk" else 0)
        top = hem_y - 40
        out += (f'<path d="M {fmt(fx-30)} {fmt(top)} L {fmt(fx+30)} {fmt(top)} L {fmt(fx+28)} {fmt(FEET-60-lift)} L {fmt(fx-28)} {fmt(FEET-60-lift)} Z" fill="{S["trousers"]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M {fmt(fx-32)} {fmt(FEET-80-lift)} L {fmt(fx+30)} {fmt(FEET-80-lift)} C {fmt(fx+36)} {fmt(FEET-30-lift)}, {fmt(fx+side*70)} {fmt(FEET-18-lift)}, {fmt(fx+side*66)} {fmt(FEET-lift)} '
                f'L {fmt(fx-side*34)} {fmt(FEET-lift)} Z" fill="{S["boots"]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>')
    return out

# ---------------------------------------------------------------- props
def prop(c, name, x, y, ang, t, S=None):
    g = f'<g transform="translate({fmt(x)},{fmt(y)}) rotate({fmt(ang)})">'
    if name == "lantern":
        fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7)
        return (g + f'<path d="M 0 -20 L 0 20" stroke="{OUT}" stroke-width="{c.sw(4)}"/>'
                f'<rect x="-30" y="20" width="60" height="80" rx="8" fill="#ffcf6a" stroke="{OUT}" stroke-width="{c.sw(3)}"/>'
                f'<rect x="-30" y="20" width="60" height="80" rx="8" fill="#fff2b0" opacity="{0.5*fl:.2f}"/>'
                f'<path d="M -36 20 L 36 20 L 24 4 L -24 4 Z M -34 100 L 34 100 L 30 112 L -30 112 Z" fill="#3a2a1a" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -10 20 L -10 100 M 10 20 L 10 100" stroke="#3a2a1a" stroke-width="{c.sw(3)}"/>'
                f'<ellipse cx="0" cy="62" rx="8" ry="{fmt(14*fl)}" fill="#fff8e0"/></g>')
    if name == "tablet":       # a small wooden writing board with letters on it, held at its lower edge
        return (g + f'<rect x="-62" y="-190" width="124" height="190" rx="14" fill="#c8a46a" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<rect x="-50" y="-178" width="100" height="166" rx="10" fill="#e8d4a4"/>'
                f'<path d="M -34 -150 q 10 -16 20 0 q 10 16 22 0 M 34 -150 L 34 -118 M -30 -96 q 18 10 36 0 l 0 -14 M 20 -96 l 14 0 M -34 -50 q 30 14 64 0 M -10 -64 l 0 -10" '
                f'stroke="#3a2a1a" stroke-width="{c.sw(4)}" fill="none" stroke-linecap="round"/>'
                f'<circle cx="0" cy="-200" r="10" fill="none" stroke="#8a6a3a" stroke-width="{c.sw(4)}"/></g>')
    if name == "bread":
        return (g + f'<ellipse cx="0" cy="0" rx="70" ry="30" fill="#d39a52" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -40 -6 C -20 -16, 20 -16, 40 -6" stroke="#9a6a30" stroke-width="{c.sw(3)}" fill="none"/>'
                f'<ellipse cx="10" cy="-10" rx="30" ry="8" fill="#f2c27a" opacity="0.7"/></g>')
    if name == "baby":
        sk = SKINS["light"]
        return (g + f'<path d="M -90 -30 C -96 -60, -60 -76, -20 -70 C 40 -70, 96 -40, 92 0 C 88 34, 40 46, -20 40 C -70 36, -86 10, -90 -30 Z" fill="#efe2c8" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -40 -60 C 0 -40, 40 -10, 80 0" stroke="#c9b48e" stroke-width="{c.sw(4)}" fill="none"/>'
                f'<circle cx="-56" cy="-40" r="34" fill="{sk[0]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -66 -42 q 5 4 10 0 M -50 -44 q 5 4 10 0" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/>'
                f'<ellipse cx="-50" cy="-28" rx="6" ry="3" fill="#c76a5a"/></g>')
    if name == "stick":
        return g + f'<path d="M 0 -260 L 0 220" stroke="#5a3a1c" stroke-width="{c.sw(12)}" stroke-linecap="round"/><path d="M 0 -260 L 0 220" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/></g>'
    if name == "staff":     # an old man's long walking stick with a crooked top: held at the hip, its foot on the ground (Leyli & Majnun part 4)
        return (g + f'<path d="M 0 -150 L 0 760" stroke="#5a3a1c" stroke-width="{c.sw(12)}" stroke-linecap="round"/>'
                f'<path d="M 0 -150 C 0 -214, 64 -226, 76 -172" stroke="#5a3a1c" stroke-width="{c.sw(12)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M 0 -150 L 0 760" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/></g>')
    if name == "polo":      # a polo stick (chogan) held at its grip: a long thin cane running from the fist (+y) to a flat crooked head bent
                            # towards +x; turn it with the angle (Khosrow & Shirin part 4)
        return (g + f'<path d="M 0 -50 L 0 1040" stroke="#8a5e2e" stroke-width="{c.sw(10)}" stroke-linecap="round"/>'
                f'<path d="M 0 -50 L 0 1040" stroke="{OUT}" stroke-width="{c.sw(1.6)}" fill="none" opacity="0.55"/>'
                f'<path d="M 0 1020 C 0 1080, 36 1104, 104 1094" stroke="{OUT}" stroke-width="{c.sw(24)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M 0 1020 C 0 1080, 36 1104, 104 1094" stroke="#6a4420" stroke-width="{c.sw(17)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M 0 -50 L 0 70" stroke="#c9a24a" stroke-width="{c.sw(15)}" stroke-linecap="round"/></g>')
    if name == "brush":
        return (g + f'<rect x="-34" y="-14" width="68" height="28" rx="10" fill="#7a5130" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -30 14 L 30 14 L 30 30 L -30 30 Z" fill="#c9b07a" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "paintbrush":    # a painter's brush held like a pen, its tip up (turn it with the angle): a wooden handle, a brass ferrule, dark hair with
                                # a little red paint; two fingers close over the handle (Khosrow & Shirin part 1: Shapur the painter)
        sk = SKINS[S["skin"]][0] if S else SKINS["olive"][0]
        return (g + f'<path d="M -3.5 112 C -7 108, -9 60, -9 18 L -8 -92 L 8 -92 L 9 18 C 9 60, 7 108, 3.5 112 Z" fill="#a0662e" stroke="{OUT}" stroke-width="{c.sw(2.2)}" stroke-linejoin="round"/>'
                f'<path d="M 3 -84 L 4 20 C 4 56, 3 80, 1 98" stroke="#d89a58" stroke-width="{c.sw(2.6)}" fill="none" opacity="0.8"/>'
                f'<path d="M -10 -122 C -18 -146, -12 -170, 2 -196 C 13 -170, 18 -146, 10 -122 Z" fill="#1f1410" stroke="{OUT}" stroke-width="{c.sw(2)}" stroke-linejoin="round"/>'
                f'<path d="M -13 -152 C -11 -170, -5 -184, 2 -196 C 9 -183, 13 -169, 13.5 -152 C 6 -146, -6 -146, -13 -152 Z" fill="#c4282e"/>'
                f'<rect x="-10" y="-126" width="20" height="36" rx="3" fill="#d8ae50" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -10 -116 L 10 -116 M -10 -101 L 10 -101" stroke="#8a6420" stroke-width="{c.sw(2.2)}"/>'
                f'<ellipse cx="1" cy="-9" rx="18" ry="8" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(1.9)}"/>'
                f'<ellipse cx="1" cy="6" rx="17" ry="7.5" fill="{sk}" stroke="{OUT}" stroke-width="{c.sw(1.9)}"/></g>')
    if name == "sack":
        return (g + f'<path d="M -70 -90 C -110 -40, -100 70, -40 90 C 20 104, 90 80, 96 10 C 100 -50, 60 -96, 20 -100 C -10 -104, -40 -110, -70 -90 Z" fill="#b89664" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -40 -96 l -10 -30 l 30 6 Z" fill="#b89664" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "ring":          # Khosrow's ring: a gold band with a red stone, held up between the fingers
        return (g + f'<ellipse cx="0" cy="-30" rx="17" ry="19" fill="none" stroke="{OUT}" stroke-width="{c.sw(10)}"/>'
                f'<ellipse cx="0" cy="-30" rx="17" ry="19" fill="none" stroke="#e8b84a" stroke-width="{c.sw(6)}"/>'
                f'<path d="M -8 -44 A 10 10 0 0 1 8 -44" stroke="#fff3c0" stroke-width="{c.sw(2.4)}" fill="none"/>'
                f'<path d="M -12 -50 L 12 -50 L 8 -62 L -8 -62 Z" fill="#c9a24a" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                f'<ellipse cx="0" cy="-66" rx="11" ry="10" fill="#c4141e" stroke="{OUT}" stroke-width="{c.sw(1.8)}"/>'
                f'<circle cx="-4" cy="-70" r="3.4" fill="#ffd0d0" opacity="0.9"/></g>')
    if name == "earrings":      # Shirin's earrings: two gold hoops, each with a ruby and a pearl drop, hanging from the fingers by their
                                # hooks and swaying a little (Khosrow & Shirin part 6)
        sw_ = 7 * math.sin(t * 2.3)
        out = g
        for k, dx in enumerate((-15, 15)):
            a = sw_ + (k - 0.5) * 10
            out += (f'<g transform="rotate({fmt(a)},{dx},-6)">'
                    f'<path d="M {dx} -8 L {dx} 14" stroke="#b8902e" stroke-width="{c.sw(3.4)}"/>'
                    f'<circle cx="{dx}" cy="34" r="19" fill="none" stroke="{OUT}" stroke-width="{c.sw(9)}"/>'
                    f'<circle cx="{dx}" cy="34" r="19" fill="none" stroke="#e8b84a" stroke-width="{c.sw(5.4)}"/>'
                    f'<path d="M {dx - 12} 24 A 15 15 0 0 1 {dx + 4} 17" stroke="#fff3c0" stroke-width="{c.sw(2.2)}" fill="none"/>'
                    f'<circle cx="{dx}" cy="55" r="7.5" fill="#c4141e" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                    f'<ellipse cx="{dx}" cy="74" rx="10" ry="12" fill="#f6f2ea" stroke="{OUT}" stroke-width="{c.sw(1.8)}"/>'
                    f'<circle cx="{dx - 3}" cy="70" r="3.6" fill="#ffffff"/></g>')
        return out + '</g>'
    if name == "purse":
        return (g + f'<path d="M -26 -10 C -40 20, -30 50, 0 52 C 30 50, 40 20, 26 -10 Z" fill="#7a4e26" stroke="#e8c070" stroke-width="{c.sw(3)}"/>'
                f'<path d="M -20 -10 L 20 -10 L 14 -22 L -14 -22 Z" fill="#5a3818" stroke="{OUT}" stroke-width="{c.sw(2)}"/><circle cx="-8" cy="14" r="6" fill="#f0d08a" opacity="0.8"/></g>')
    if name == "sword":
        return (g + f'<rect x="-6" y="-40" width="12" height="60" fill="#3a2414" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<rect x="-30" y="16" width="60" height="12" rx="4" fill="#b9832f" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -8 28 L 8 28 L 6 360 L 0 380 L -6 360 Z" fill="#d9dde2" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>')
    if name == "spear":
        return (g + f'<path d="M 0 -520 L 0 380" stroke="#4a3018" stroke-width="{c.sw(10)}"/>'
                f'<path d="M 0 -600 L 16 -520 L -16 -520 Z" fill="#cfd4da" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>')
    if name == "scroll":
        return (g + f'<rect x="-15" y="-74" width="30" height="148" rx="10" fill="#eadbb4" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -8 -50 L 8 -50 M -8 -26 L 8 -26 M -8 -2 L 6 -2 M -8 22 L 8 22" stroke="#8a6a3a" stroke-width="{c.sw(2)}"/>'
                f'<rect x="-20" y="-86" width="40" height="17" rx="6" fill="#8a5a2a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<rect x="-20" y="69" width="40" height="17" rx="6" fill="#8a5a2a" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name in ("spear_red", "spear_green", "banner_black", "banner_red", "banner_green"):
        tall = name not in ("spear_red", "spear_green")
        out = g + f'<path d="M 0 {-1190 if tall else -560} L 0 {320 if tall else 380}" stroke="#4a3018" stroke-width="{c.sw(10)}"/>'
        if not tall:
            out += f'<path d="M 0 -640 L 16 -560 L -16 -560 Z" fill="#cfd4da" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
            n = 7; top, bot = [], []
            for i in range(n + 1):
                u = i / n; wv = 16 * u * math.sin(t * 7 - u * 5)
                top.append((-6 - 120 * u, -548 + wv)); bot.append((-6 - 112 * u, -520 + wv * 1.1 + 6 * u))
            out += f'<path d="M {P(top + bot[::-1])} Z" fill="{"#c4161c" if name == "spear_red" else "#1e7a44"}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
        else:
            col = {"banner_black": "#121216", "banner_red": "#b5161b", "banner_green": "#1e6e3e"}[name]
            out += f'<circle cx="0" cy="-1200" r="14" fill="#c9a24a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            n = 10; top, bot = [], []
            for i in range(n + 1):
                u = i / n; wv = (6 + 24 * u) * math.sin(t * 5.5 - u * 6)
                top.append((-6 - 340 * u, -1180 + wv)); bot.append((-6 - 326 * u, -950 + wv * 1.1 + 14 * u))
            out += f'<path d="M {P(top + bot[::-1])} Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
        return out + '</g>'
    if name == "hammer":       # a blacksmith's hammer: the handle runs up from the fist to the iron head
        return (g + f'<path d="M 0 40 L 0 -196" stroke="#6a4424" stroke-width="{c.sw(13)}" stroke-linecap="round"/>'
                f'<rect x="-58" y="-244" width="116" height="54" rx="8" fill="#4a4a52" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -50 -236 L 50 -236" stroke="#8a8a96" stroke-width="{c.sw(4)}"/></g>')
    if name == "apron_spear":   # Kaveh's banner: his leather apron tied by its straps to a crossbar under the head of a spear, waving
        out = (g + f'<path d="M 0 -1000 L 0 300" stroke="#5a3a1c" stroke-width="{c.sw(11)}"/><path d="M 0 -1000 L 0 300" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none" opacity="0.6"/>'
               f'<path d="M 0 -1100 L 15 -1010 L 0 -996 L -15 -1010 Z" fill="#cfd4da" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
               f'<path d="M -150 -974 L 150 -974" stroke="#4a3018" stroke-width="{c.sw(9)}" stroke-linecap="round"/>')
        n = 8; left, right = [], []
        for i in range(n + 1):
            u = i / n; wv = (4 + 26 * u) * math.sin(t * 4.6 - u * 4.2); y = -968 + 360 * u
            left.append((-128 - 24 * u + wv, y)); right.append((128 + 24 * u + wv * 0.8, y))
        bl, br = left[-1], right[-1]
        mid_ = ((bl[0] + br[0]) / 2, bl[1] + 34)
        d = (f'M {fmt(left[0][0])} {fmt(left[0][1])} L ' + " L ".join(f'{fmt(x)} {fmt(y)}' for x, y in left[1:]) +
             f' Q {fmt(bl[0] + 10)} {fmt(bl[1] + 30)}, {fmt(mid_[0])} {fmt(mid_[1])} Q {fmt(br[0] - 10)} {fmt(br[1] + 30)}, {fmt(br[0])} {fmt(br[1])} L ' +
             " L ".join(f'{fmt(x)} {fmt(y)}' for x, y in right[::-1]) + ' Z')
        out += (f'<path d="{d}" fill="#7a4524" stroke="{OUT}" stroke-width="{c.sw(2.8)}"/>'
                f'<path d="M {fmt(left[1][0] + 18)} {fmt(left[1][1])} L ' + " L ".join(f'{fmt(x + 18)} {fmt(y)}' for x, y in left[2:]) + f'" stroke="#a8683a" stroke-width="{c.sw(5)}" fill="none" opacity="0.7"/>'
                f'<path d="M {fmt(right[1][0] - 22)} {fmt(right[1][1])} L ' + " L ".join(f'{fmt(x - 22)} {fmt(y)}' for x, y in right[2:]) + f'" stroke="#4e2a14" stroke-width="{c.sw(8)}" fill="none" opacity="0.45"/>'
                f'<path d="M {fmt(left[0][0] + 14)} -950 L {fmt(right[0][0] - 14)} -950" stroke="#d8a868" stroke-width="{c.sw(2.4)}" stroke-dasharray="{c.sw(10)} {c.sw(8)}" opacity="0.8"/>'
                f'<path d="M {fmt(bl[0] + 16)} {fmt(bl[1] - 10)} Q {fmt(mid_[0])} {fmt(mid_[1] - 6)}, {fmt(br[0] - 16)} {fmt(br[1] - 10)}" stroke="#d8a868" stroke-width="{c.sw(2.4)}" '
                f'stroke-dasharray="{c.sw(10)} {c.sw(8)}" fill="none" opacity="0.8"/>')
        for sd in (-1, 1):       # the neck strap ends, knotted round the crossbar
            sw_ = 10 * math.sin(t * 5 + sd)
            out += (f'<path d="M {sd * 140} -974 C {sd * 150 + sw_:.1f} -930, {sd * 160 + sw_ * 1.5:.1f} -900, {sd * 150 + sw_ * 2:.1f} -860" stroke="#3a2414" stroke-width="{c.sw(7)}" fill="none" stroke-linecap="round"/>'
                    f'<circle cx="{sd * 140}" cy="-974" r="13" fill="#3a2414" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
        return out + '</g>'
    if name == "kaviani":   # the Kaviani banner on its spear (see kaviani())
        return g + kaviani(c, t) + '</g>'
    if name in ("lance_green", "lance_red"):   # a horseman's long lance with a small pennant under the point (Leyli & Majnun part 3)
        col = "#1e7a44" if name == "lance_green" else "#c4161c"
        out = (g + f'<path d="M 0 -1150 L 0 330" stroke="#4a3018" stroke-width="{c.sw(11)}"/>'
               f'<path d="M 0 -1250 L 18 -1150 L -18 -1150 Z" fill="#cfd4da" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>')
        n = 7; top, bot = [], []
        for i in range(n + 1):
            u = i / n; wv = 22 * u * math.sin(t * 7 - u * 5)
            top.append((-6 - 170 * u, -1130 + wv)); bot.append((-6 - 160 * u, -1080 + wv * 1.1 + 8 * u))
        return out + f'<path d="M {P(top + bot[::-1])} Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>'
    if name == "pike":   # long spear held low (hand hanging at the side)
        return (g + f'<path d="M 0 -1080 L 0 320" stroke="#4a3018" stroke-width="{c.sw(10)}"/>'
                f'<path d="M 0 -1170 L 17 -1080 L -17 -1080 Z" fill="#cfd4da" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>')
    if name == "bag":       # a doctor's leather bag hanging from the fist by its handle
        return (g + f'<path d="M -36 30 C -40 -16, 40 -16, 36 30" stroke="#3a2414" stroke-width="{c.sw(11)}" fill="none"/>'
                f'<path d="M -92 30 L 92 30 L 104 170 C 104 196, -104 196, -104 170 Z" fill="#6a3e22" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -98 76 L 98 76" stroke="#4a2a14" stroke-width="{c.sw(5)}"/><path d="M -60 40 L -66 180 M 60 40 L 66 180" stroke="#8a5a32" stroke-width="{c.sw(3)}" opacity="0.6"/>'
                f'<rect x="-16" y="64" width="32" height="26" rx="5" fill="#c9a24a" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "flask":     # a round glass flask with a long neck, held by the neck, a green medicine in it
        return (g + f'<path d="M -11 -14 L 11 -14 L 11 46 C 52 62, 66 98, 66 130 C 66 182, 32 214, 0 214 C -32 214, -66 182, -66 130 C -66 98, -52 62, -11 46 Z" '
                f'fill="#d8ece8" fill-opacity="0.6" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -60 140 C -40 152, 40 152, 60 140 C 58 182, 30 207, 0 207 C -30 207, -58 182, -60 140 Z" fill="#4a9a5a" opacity="0.85"/>'
                f'<ellipse cx="-26" cy="108" rx="10" ry="20" fill="#ffffff" opacity="0.65"/><rect x="-15" y="-24" width="30" height="14" rx="4" fill="#8a5a2a" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "bowl":
        return g + f'<path d="M -50 -10 L 50 -10 C 46 30, -46 30, -50 -10 Z" fill="#8a5a32" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>'
    if name == "dagger":     # short curved knife, blade pointing down (+y) from the fist
        return (g + f'<rect x="-7" y="-34" width="14" height="44" rx="4" fill="#3a2414" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<rect x="-22" y="8" width="44" height="10" rx="4" fill="#c9a24a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -7 18 L 7 18 C 12 70, 10 110, -4 150 C -4 110, -10 70, -7 18 Z" fill="#dfe3e8" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/></g>')
    if name == "torch":      # a burning torch held upright (flame above the fist)
        fl = [(0, -150 - 70 * (0.8 + 0.2 * math.sin(t * 17)) - 20 * math.sin(t * 11)), (34, -150), (20, -120), (-20, -120), (-34, -150)]
        return (g + f'<path d="M -9 -120 L 9 -120 L 7 170 L -7 170 Z" fill="#5a3a1c" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
                f'<path d="M -16 -140 L 16 -140 L 13 -110 L -13 -110 Z" fill="#3a2a1a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -30 -136 C -40 -170, {fmt(-14 + 8 * math.sin(t * 13))} {fmt(fl[0][1] + 40)}, {fmt(4 * math.sin(t * 9))} {fmt(fl[0][1])} '
                f'C {fmt(14 + 8 * math.sin(t * 15))} {fmt(fl[0][1] + 40)}, 40 -170, 30 -136 Z" fill="#ff8a1a"/>'
                f'<path d="M -16 -136 C -20 -160, -6 -190, {fmt(2 * math.sin(t * 9))} {fmt(fl[0][1] + 34)} C 6 -190, 20 -160, 16 -136 Z" fill="#ffd84a"/></g>')
    if name == "bow":        # a great recurve bow held upright by its grip, the string on the far side (+x); the tips curl forward
        wood, dark, light = "#6a4422", "#3a2412", "#a8743e"
        limb = "M 26 -352 C 34 -364, 44 -366, 52 -360 M 52 -360 C 4 -300, -40 -180, -22 -26 L -22 26 C -40 180, 4 300, 52 360 M 52 360 C 44 366, 34 364, 26 352"
        return (g + f'<path d="M 40 -354 L 40 354" stroke="#efe6cc" stroke-width="{c.sw(3)}"/>'
                f'<path d="{limb}" stroke="{OUT}" stroke-width="{c.sw(19)}" fill="none" stroke-linecap="round"/>'
                f'<path d="{limb}" stroke="{wood}" stroke-width="{c.sw(13)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M 46 -352 C 0 -290, -34 -180, -18 -40 M -18 40 C -34 180, 0 290, 46 352" stroke="{light}" stroke-width="{c.sw(4)}" fill="none" opacity="0.8"/>'
                f'<rect x="-34" y="-34" width="26" height="68" rx="8" fill="{dark}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -34 -16 L -8 -10 M -34 0 L -8 6 M -34 16 L -8 22" stroke="#7a5a3a" stroke-width="{c.sw(3)}"/></g>')
    if name == "arrow":      # a long arrow held by the shaft, point up: steel head, eagle feathers below the fist
        return (g + f'<path d="M 0 -330 L 0 300" stroke="{OUT}" stroke-width="{c.sw(9)}"/><path d="M 0 -330 L 0 300" stroke="#c8a46a" stroke-width="{c.sw(5)}"/>'
                f'<path d="M 0 -390 L 14 -330 L -14 -330 Z" fill="#c8ccd4" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M 0 210 L -22 250 L -22 300 L 0 270 Z M 0 210 L 22 250 L 22 300 L 0 270 Z" fill="#7a5a3a" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "mace":       # the ox-headed mace (gorz-e gavsar): a steel shaft, a bronze ox head with ivory horns above the fist
        gold, dark, horn = "#c8922e", "#7a4e14", "#efe0b0"
        out = (g + f'<rect x="-10" y="-150" width="20" height="320" rx="6" fill="#4a3a30" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
               + "".join(f'<path d="M -10 {y} L 10 {y + 10}" stroke="#2a1e18" stroke-width="{c.sw(3)}"/>' for y in range(-20, 60, 16)) +
               f'<circle cx="0" cy="172" r="15" fill="{gold}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
               f'<rect x="-17" y="-162" width="34" height="18" rx="5" fill="{gold}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
        for sd in (-1, 1):
            out += (f'<path d="M {sd * 34} -276 C {sd * 70} -292, {sd * 96} -300, {sd * 104} -342 C {sd * 88} -322, {sd * 66} -314, {sd * 30} -298 Z" '
                    f'fill="{horn}" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
                    f'<path d="M {sd * 44} -270 C {sd * 64} -268, {sd * 74} -258, {sd * 70} -250 C {sd * 58} -248, {sd * 46} -254, {sd * 40} -262 Z" '
                    f'fill="{gold}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
        out += (f'<path d="M -44 -284 C -52 -250, -40 -206, -26 -180 C -18 -164, 18 -164, 26 -180 C 40 -206, 52 -250, 44 -284 C 28 -300, -28 -300, -44 -284 Z" '
                f'fill="{gold}" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -30 -284 C -36 -258, -30 -226, -20 -206" stroke="#f0c870" stroke-width="{c.sw(5)}" fill="none" opacity="0.8"/>'
                f'<path d="M 26 -282 C 34 -250, 28 -214, 16 -192 L 22 -180 C 40 -206, 50 -250, 44 -284 Z" fill="{dark}" opacity="0.45"/>'
                f'<ellipse cx="0" cy="-182" rx="24" ry="15" fill="#a87024" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<ellipse cx="-9" cy="-182" rx="4" ry="6" fill="{OUT}"/><ellipse cx="9" cy="-182" rx="4" ry="6" fill="{OUT}"/>'
                f'<path d="M -28 -248 Q -20 -256, -12 -248 Q -20 -243, -28 -248 Z M 28 -248 Q 20 -256, 12 -248 Q 20 -243, 28 -248 Z" fill="{OUT}"/>'
                f'<path d="M -16 -290 Q 0 -300, 16 -290" stroke="{dark}" stroke-width="{c.sw(3)}" fill="none"/>')
        return out + '</g>'
    if name == "shovel":     # held with the blade down; the hand grips the shaft
        return (g + f'<path d="M 0 -230 L 0 250" stroke="#6a4424" stroke-width="{c.sw(12)}"/><path d="M -30 -236 L 30 -236" stroke="#6a4424" stroke-width="{c.sw(12)}" stroke-linecap="round"/>'
                f'<path d="M -46 250 L 46 250 L 40 360 C 20 400, -20 400, -40 360 Z" fill="#8e949e" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>')
    if name == "pick":       # pickaxe: the handle runs from the fist (+y) to the iron head
        return (g + f'<path d="M 0 -40 L 0 300" stroke="#6a4424" stroke-width="{c.sw(12)}"/>'
                f'<path d="M -130 330 C -60 290, 60 290, 130 330 L 120 300 C 60 266, -60 266, -120 300 Z" fill="#8e949e" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/></g>')
    if name == "falcon":     # a falcon perched on a leather-gloved fist, facing right (+x)
        return (g + f'<path d="M -46 -20 C -50 30, -40 60, -30 90 L 34 90 C 44 60, 50 30, 44 -20 Z" fill="#8a5a2a" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -40 70 L 40 70" stroke="#5a3a1a" stroke-width="{c.sw(5)}"/>'
                f'<path d="M -18 -62 C -40 0, -64 70, -78 140 L -46 146 C -30 80, -6 20, 10 -40 Z" fill="#5a4a3e" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
                f'<ellipse cx="0" cy="-118" rx="50" ry="88" fill="#6a5a4c" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M 14 -180 C 46 -150, 50 -80, 30 -40 C 14 -24, -2 -40, 2 -80 Z" fill="#efe4cc" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M 18 -150 l 16 4 M 16 -126 l 20 4 M 14 -102 l 18 4 M 14 -78 l 14 3" stroke="#8a7a62" stroke-width="{c.sw(3)}"/>'
                f'<path d="M -44 -150 C -64 -100, -56 -40, -30 -10 C -10 -30, -6 -110, -20 -170 Z" fill="#4a3e34" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
                f'<circle cx="8" cy="-214" r="40" fill="#5a4a3e" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M 18 -236 C 40 -226, 46 -196, 30 -180 C 20 -190, 12 -204, 14 -222 Z" fill="#efe4cc"/>'
                f'<path d="M 22 -214 C 26 -200, 26 -188, 20 -180" stroke="#2a221c" stroke-width="{c.sw(6)}" fill="none" stroke-linecap="round"/>'
                f'<path d="M 42 -222 C 62 -222, 70 -210, 62 -196 L 46 -206 Z" fill="#e0b040" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<circle cx="26" cy="-222" r="8" fill="#120a06"/><circle cx="28" cy="-224" r="2.6" fill="#fff"/>'
                f'<path d="M -12 -30 l -6 22 M 8 -30 l 4 22" stroke="#e0b040" stroke-width="{c.sw(5)}" stroke-linecap="round"/></g>')
    if name == "jug":
        return (g + f'<path d="M 26 -36 L 26 -18 C -6 4, -4 96, 62 116 C 128 96, 130 4, 98 -18 L 98 -36 Z" fill="#b5653a" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M 40 -10 C 18 20, 22 80, 52 102" stroke="#d68a5a" stroke-width="{c.sw(6)}" fill="none" opacity="0.6"/>'
                f'<path d="M 8 32 C 40 46, 84 46, 116 32" stroke="#f0dcb0" stroke-width="{c.sw(4)}" fill="none"/>'
                f'<path d="M 98 -34 L 132 -52 L 128 -40 L 100 -24 Z" fill="#a85a32" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<rect x="20" y="-48" width="84" height="14" rx="5" fill="#9a5230" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M 26 -26 C -14 -30, -14 34, 18 42" stroke="#8a4a28" stroke-width="{c.sw(11)}" fill="none" stroke-linecap="round"/></g>')
    if name == "milk_bowl":
        return (g + f'<path d="M -52 -10 L 52 -10 C 48 32, -48 32, -52 -10 Z" fill="#8a5a32" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<ellipse cx="0" cy="-10" rx="50" ry="9" fill="#f7f3ea" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
                f'<path d="M -30 8 C -10 16, 10 16, 30 8" stroke="#c08a52" stroke-width="{c.sw(3)}" fill="none" opacity="0.7"/></g>')
    if name == "drumstick":
        return g + f'<path d="M 0 -20 L 0 170" stroke="#6a4424" stroke-width="{c.sw(9)}" stroke-linecap="round"/><circle cx="0" cy="176" r="15" fill="#d8c8a8" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>'
    if name == "club":       # Hasan Kachal: the div's huge knobbly wooden club, held at the grip, the thick end up (turn it with the angle)
        d = ("M -16 90 L -18 -120 C -40 -220, -70 -330, -74 -440 C -78 -520, -40 -580, 0 -584 C 44 -584, 80 -530, 76 -446 "
             "C 72 -330, 40 -220, 18 -120 L 16 90 Z")
        knots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5a3818" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                        f'<ellipse cx="{x - 2}" cy="{y - 2}" rx="{rx * 0.45:.1f}" ry="{ry * 0.4:.1f}" fill="#3a2410"/>'
                        for x, y, rx, ry in ((-52, -420, 16, 12), (40, -486, 14, 11), (-20, -520, 12, 9), (46, -350, 13, 10), (-40, -300, 11, 9)))
        return (g + f'<path d="{d}" fill="#7a5028" stroke="{OUT}" stroke-width="{c.sw(3)}"/>'
                f'<path d="M 30 -560 C 64 -520, 62 -420, 50 -330 C 40 -260, 22 -190, 10 -120" stroke="#a8743e" stroke-width="{c.sw(9)}" fill="none" opacity="0.7"/>'
                f'<path d="M -50 -500 C -60 -420, -50 -330, -30 -240" stroke="#4a2c12" stroke-width="{c.sw(10)}" fill="none" opacity="0.5"/>'
                + knots + f'<path d="M -17 30 L 17 30 M -17 60 L 17 60" stroke="#3a2410" stroke-width="{c.sw(5)}"/></g>')
    if name == "egg":        # an egg held up in the fist, its top above the fingers
        return (g + f'<ellipse cx="0" cy="-34" rx="21" ry="27" fill="#f6f0e2" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<ellipse cx="-7" cy="-44" rx="6" ry="9" fill="#ffffff" opacity="0.9"/>'
                f'<path d="M 12 -22 C 16 -30, 16 -40, 12 -48" stroke="#d8ccb2" stroke-width="{c.sw(3)}" fill="none"/></g>')
    if name == "cheese":     # a block of white cheese
        return (g + f'<path d="M -34 -46 L 30 -52 L 40 -18 L -28 -10 Z" fill="#f4efdc" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M 30 -52 L 40 -18 L 46 -30 L 38 -60 Z" fill="#d8d0b4" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#d8d0b4"/>' for x, y in ((-14, -34), (6, -28), (18, -40), (-22, -22))) + '</g>')
    if name == "basket":     # an empty wicker basket for firewood, hanging from the fist by its handle
        weave = "".join(f'<path d="M {-92 + k * 4} {60 + k * 22} L {92 - k * 4} {60 + k * 22}" stroke="#8a6230" stroke-width="{c.sw(4)}"/>' for k in range(6))
        weave += "".join(f'<path d="M {x} 50 L {x * 0.8:.0f} 190" stroke="#7a5428" stroke-width="{c.sw(3)}" opacity="0.8"/>' for x in range(-80, 90, 20))
        return (g + f'<path d="M -78 50 C -80 -50, 80 -50, 78 50" stroke="#7a5428" stroke-width="{c.sw(12)}" fill="none"/>'
                f'<path d="M -96 50 L 96 50 L 76 196 C 40 210, -40 210, -76 196 Z" fill="#c8964e" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                + weave + f'<path d="M -98 46 L 98 46 L 96 62 L -96 62 Z" fill="#a87436" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g>')
    if name == "bundle":     # a bundle of food tied up in a cloth (boghcheh), hanging from the fist by its knot
        sw_ = 4 * math.sin(t * 2.2)
        return (g + f'<g transform="rotate({fmt(sw_)})"><path d="M -60 40 C -84 80, -76 150, -20 160 C 30 166, 82 150, 76 92 C 72 52, 40 30, 0 28 C -26 28, -48 30, -60 40 Z" '
                f'fill="#b8322a" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f2e2c0" opacity="0.9"/>' for x, y in ((-40, 70), (-10, 96), (24, 72), (50, 108), (-30, 130), (8, 140), (40, 140), (-56, 104)))
                + f'<path d="M -20 30 C -34 0, -30 -16, -12 -18 C -4 -8, -4 14, 0 26 Z M 20 30 C 34 2, 30 -14, 14 -18 C 6 -8, 4 14, 0 26 Z" fill="#b8322a" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>'
                f'<ellipse cx="0" cy="24" rx="14" ry="10" fill="#9a2420" stroke="{OUT}" stroke-width="{c.sw(2)}"/></g></g>')
    if name == "comb":       # Hasan Kachal part 3: a big wooden comb held by its back, the teeth pointing away from the fist (+y; turn it with the angle)
        teeth = "".join(f'<path d="M {x} 22 L {x * 0.96:.1f} 78" stroke="{OUT}" stroke-width="{c.sw(7)}" stroke-linecap="round"/>'
                        f'<path d="M {x} 22 L {x * 0.96:.1f} 78" stroke="#c89050" stroke-width="{c.sw(4)}" stroke-linecap="round"/>' for x in range(-60, 64, 12))
        return (g + teeth + f'<path d="M -72 -6 C -74 -30, 74 -30, 72 -6 L 70 26 L -70 26 Z" fill="#b8783a" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -56 -14 C -20 -24, 20 -24, 56 -14" stroke="#e8b070" stroke-width="{c.sw(4)}" fill="none" opacity="0.8"/>'
                f'<circle cx="0" cy="2" r="7" fill="#7a4a1e" stroke="{OUT}" stroke-width="{c.sw(1.4)}"/></g>')
    return ""

def _kav_edges(t, n=8):
    left, right = [], []
    for i in range(n + 1):
        u = i / n; wv = (4 + 26 * u) * math.sin(t * 4.6 - u * 4.2); y = -968 + 360 * u
        left.append((-132 - 24 * u + wv, y)); right.append((132 + 24 * u + wv * 0.8, y))
    return left, right


def kaviani(c, t, silk=1.0, star=1.0, jewels=7, ribbons=(1.0, 1.0, 1.0, 1.0, 1.0)):
    """the Kaviani banner on its spear, grip at (0, 0) (the frame of prop "apron_spear"): Kaveh's apron dressed in violet Roman silk with a
    gold border, a gold four-pointed star with a red jewel, small jewels, red, yellow and violet ribbons hanging below.
    silk 0..1 covers the leather apron from the top down; star 0..1 sets the star; jewels = how many small jewels are set (0-7);
    ribbons = how far each of the five ribbons has unrolled (0..1)"""
    out = ""
    if silk < 1:
        out += prop(c, "apron_spear", 0, 0, 0, t)
    out += (f'<path d="M 0 -1000 L 0 300" stroke="#5a3a1c" stroke-width="{c.sw(11)}"/><path d="M 0 -1000 L 0 300" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none" opacity="0.6"/>'
            f'<path d="M 0 -1110 L 17 -1012 L 0 -996 L -17 -1012 Z" fill="#e8c060" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
            f'<circle cx="0" cy="-1000" r="13" fill="#c9a24a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            f'<path d="M -158 -974 L 158 -974" stroke="#c9a24a" stroke-width="{c.sw(10)}" stroke-linecap="round"/>'
            f'<circle cx="-160" cy="-974" r="12" fill="#e8c060" stroke="{OUT}" stroke-width="{c.sw(2)}"/><circle cx="160" cy="-974" r="12" fill="#e8c060" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
    left, right = _kav_edges(t)
    bl, br = left[-1], right[-1]
    mid_ = ((bl[0] + br[0]) / 2, bl[1] + 34)
    d = (f'M {fmt(left[0][0])} {fmt(left[0][1])} L ' + " L ".join(f'{fmt(x)} {fmt(y)}' for x, y in left[1:]) +
         f' Q {fmt(bl[0] + 10)} {fmt(bl[1] + 30)}, {fmt(mid_[0])} {fmt(mid_[1])} Q {fmt(br[0] - 10)} {fmt(br[1] + 30)}, {fmt(br[0])} {fmt(br[1])} L ' +
         " L ".join(f'{fmt(x)} {fmt(y)}' for x, y in right[::-1]) + ' Z')
    for k, (u, col) in enumerate(((0.12, "#c4161c"), (0.3, "#f0c020"), (0.5, "#7a3aa8"), (0.7, "#c4161c"), (0.88, "#f0c020"))):
        ln = ribbons[k] if k < len(ribbons) else 0.0
        if ln <= 0.02:
            continue
        x0 = lerp(bl[0], br[0], u); y0 = bl[1] + 28 * math.sin(math.pi * u) + 6
        pts = []
        for j in range(7):
            v = j / 6; sw_ = (6 + 22 * v) * math.sin(t * 5.2 - v * 3.6 + k * 1.3) * ln
            pts.append((x0 + sw_ + 8 * v * ln, y0 + 250 * v * ln))
        rib = " L ".join(f"{fmt(px)} {fmt(py)}" for px, py in pts)
        out += (f'<path d="M {rib}" stroke="{OUT}" stroke-width="{c.sw(26)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M {rib}" stroke="{col}" stroke-width="{c.sw(20)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if silk <= 0.01:
        return out
    cid = c.uid("kv"); rid = c.uid("kr")
    reveal = -1000 + 470 * min(1.0, silk) / 0.999 if silk < 1 else 400
    silk_svg = f'<path d="{d}" fill="#4e2470" stroke="{OUT}" stroke-width="{c.sw(2.8)}"/><clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">'
    for rr in range(9):          # the brocade: rows of small gold lozenges, moving with the cloth
        for cc in range(-4, 5):
            u = rr / 8; wv = (4 + 26 * u) * math.sin(t * 4.6 - u * 4.2) * 0.9
            x = cc * 34 + (17 if rr % 2 else 0) + wv; y = -950 + rr * 42
            silk_svg += f'<path d="M {fmt(x)} {fmt(y - 7)} L {fmt(x + 6)} {fmt(y)} L {fmt(x)} {fmt(y + 7)} L {fmt(x - 6)} {fmt(y)} Z" fill="#d8a64a" opacity="0.45"/>'
    silk_svg += (f'<path d="M {fmt(left[1][0] + 30)} {fmt(left[1][1])} L ' + " L ".join(f'{fmt(x + 30)} {fmt(y)}' for x, y in left[2:]) +
                 f'" stroke="#8a52b8" stroke-width="{c.sw(10)}" fill="none" opacity="0.45"/></g>')
    silk_svg += f'<path d="{d}" fill="none" stroke="#e0b24a" stroke-width="{c.sw(9)}" opacity="0.95"/>'
    if silk < 1:
        out += (f'<clipPath id="{rid}"><rect x="-260" y="-1010" width="520" height="{fmt(reveal + 1010)}"/></clipPath>'
                f'<g clip-path="url(#{rid})">{silk_svg}</g>'
                f'<path d="M -190 {fmt(reveal)} L 190 {fmt(reveal)}" stroke="#e0b24a" stroke-width="{c.sw(7)}" opacity="0.9"/>')
    else:
        out += silk_svg
    if star > 0.01:
        su = 0.45; wv = (4 + 26 * su) * math.sin(t * 4.6 - su * 4.2) * 0.9
        sx_, sy_ = wv, -968 + 360 * su
        R1, R2 = 118 * ease_(star), 34 * ease_(star)
        pts = []
        for k in range(8):
            a = -math.pi / 2 + k * math.pi / 4; rad = R1 if k % 2 == 0 else R2
            pts.append((sx_ + rad * math.cos(a) * 0.86, sy_ + rad * math.sin(a)))
        out += (f'<path d="M {P(pts)} Z" fill="#f0c45a" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M {fmt(sx_)} {fmt(sy_ - R1)} L {fmt(sx_ + R2 * 0.6)} {fmt(sy_ - R2 * 0.6)} L {fmt(sx_)} {fmt(sy_)} Z M {fmt(sx_ + R1 * 0.86)} {fmt(sy_)} '
                f'L {fmt(sx_ + R2 * 0.6)} {fmt(sy_ + R2 * 0.6)} L {fmt(sx_)} {fmt(sy_)} Z" fill="#b8862a" opacity="0.6"/>'
                f'<circle cx="{fmt(sx_)}" cy="{fmt(sy_)}" r="{fmt(22 * ease_(star))}" fill="#c8102a" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<circle cx="{fmt(sx_ - 7)}" cy="{fmt(sy_ - 7)}" r="{fmt(6 * ease_(star))}" fill="#ffd0d8" opacity="0.9"/>')
    for k, (u, v, col) in enumerate(KAV_JEWELS[:max(0, int(jewels))]):
        y = -968 + 360 * v; wv = (4 + 26 * v) * math.sin(t * 4.6 - v * 4.2)
        x = lerp(-132 - 24 * v, 132 + 24 * v, u) + wv * (0.8 + 0.2 * (1 - u))
        out += (f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="13" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<circle cx="{fmt(x - 4)}" cy="{fmt(y - 4)}" r="4" fill="#ffffff" opacity="0.8"/>')
    return out


KAV_JEWELS = ((0.22, 0.12, "#1c5ac8"), (0.78, 0.12, "#1c9a5a"), (0.12, 0.62, "#1c9a5a"), (0.88, 0.62, "#1c5ac8"),
              (0.5, 0.9, "#c8102a"), (0.3, 0.86, "#1c5ac8"), (0.7, 0.86, "#1c9a5a"))


def kav_point(t, u, v):
    """where a point (u across, v down) of the Kaviani cloth is, relative to the grip (for glints)"""
    y = -968 + 360 * v; wv = (4 + 26 * v) * math.sin(t * 4.6 - v * 4.2)
    return lerp(-132 - 24 * v, 132 + 24 * v, u) + wv * (0.8 + 0.2 * (1 - u)), y


def ease_(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def tanbur(c, x, y, ang, t):
    return (f'<g transform="translate({fmt(x)},{fmt(y)}) rotate({fmt(ang)})">'
            f'<path d="M 0 0 C -40 -6, -70 -40, -60 -76 C -50 -110, 20 -110, 40 -80 C 56 -56, 40 -10, 0 0 Z" fill="#a4652e" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
            f'<ellipse cx="-12" cy="-58" rx="18" ry="16" fill="#3a2010"/>'
            f'<rect x="-6" y="-560" width="16" height="500" fill="#7a4a20" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
            f'<path d="M -4 -560 L -14 -600 L 18 -600 L 12 -560 Z" fill="#5a3418" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            + "".join(f'<path d="M -2 {-520+i*60} L 12 {-520+i*60}" stroke="#e8d3a0" stroke-width="{c.sw(2)}"/>' for i in range(7)) +
            '</g>')

# ---------------------------------------------------------------- person
def cloak_back(c, S, p, t):
    if not S["cloak"]:
        return ""
    wind = p["wind"]
    pts = [(-150, 30), (-210, 40), (-270 - 30 * wind, 100), (-320 - 40 * wind, 220), (-346 - 46 * wind, 400),
           (-350 - 44 * wind, 620), (-330 - 36 * wind, 860), (-240, 920), (-170, 900)]
    pts = [(x + (6 + 10 * wind) * math.sin(t * 3.4 + i * 0.8) * (i / 8), y + 4 * math.sin(t * 2.7 + i) * (i / 8)) for i, (x, y) in enumerate(pts)]
    d = smooth_path(pts + [(-150, 400)])
    k = p.get("cloak_len", 1.0)          # < 1 shortens the cloak (a king seated on his throne)
    out = rimmed(c, d, S.get("cloak2", "#6c0f12"), dx=2, dy=-2)
    return out if k == 1.0 else f'<g transform="translate(0,40) scale(1,{k:.3f}) translate(0,-40)">{out}</g>'

def cloak_front(c, S, p, t):
    if not S["cloak"]:
        return ""
    col = S["cloak"]
    Lp = (f"M -40 0 C -96 4, -160 18, -186 60 C -200 160, -204 500, -200 {fmt(880+4*math.sin(t*2.8))} "
          f"L -140 {fmt(892+5*math.sin(t*3.1+1))} C -136 500, -134 150, -116 70 C -96 40, -66 20, -40 12 Z")
    Rp = (f"M 40 0 C 96 4, 160 18, 186 60 C 198 160, 202 500, 198 {fmt(876+4*math.sin(t*2.6+2))} "
          f"L 144 {fmt(886+5*math.sin(t*3.0))} C 140 500, 138 150, 120 70 C 100 40, 70 20, 40 12 Z")
    br = "".join(f'<circle cx="{x}" cy="40" r="20" fill="#b9832f" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/><circle cx="{x}" cy="40" r="11" fill="#7a1010"/>'
                 for x in (-112, 112))
    panels = (rimmed(c, Lp, col, dx=2, dy=-2) + f'<path d="M -186 60 C -200 160, -204 500, -200 880 L -170 886 C -176 500, -172 140, -150 70 Z" fill="{S.get("cloak2", "#6c0f12")}" opacity="0.7"/>' +
              rimmed(c, Rp, col, dx=3.5, dy=-1.5) + f'<path d="M 150 40 C 176 70, 186 200, 188 800 L 176 800 C 174 200, 166 80, 140 48 Z" fill="{S.get("cloak_hi", "#d8402e")}" opacity="0.6"/>')
    k = p.get("cloak_len", 1.0)
    if k != 1.0:
        panels = f'<g transform="translate(0,40) scale(1,{k:.3f}) translate(0,-40)">{panels}</g>'
    return (panels + br + f'<path d="M -112 40 C -60 70, 60 70, 112 40" stroke="#d8a64a" stroke-width="{c.sw(4)}" fill="none"/>')

ARM_PRESETS = {  # (upper-arm angle from straight down, + = outward/up ; inward bend of the forearm)
    "down": (6, 4), "relaxed": (10, 18), "hip": (35, 100), "raise": (160, -10), "fist_up": (165, -15), "forward": (40, 90),
    "offer": (48, 18), "hold_lantern": (30, 62), "hold_bread": (28, 112), "hold_baby": (22, 122), "chest": (16, 136),
    "wave": (120, -30), "point": (82, 0), "brush": (62, 28), "reach": (62, 8), "strum": (26, 108), "neck": (72, -38),
    "carry": (165, 95), "touch": (46, 72), "both_out": (40, -10), "bless": (70, 60),
}

def ik_angles(sh, target, l1, l2, side, elbow_down=False):
    sx, sy = sh; tx, ty = target
    dx, dy = tx - sx, ty - sy
    d = max(abs(l1 - l2) + 1, min(math.hypot(dx, dy), (l1 + l2) * 0.995))
    base = math.atan2(side * dx, dy)
    A = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    a1 = base - A if elbow_down else base + A
    ex, ey = sx + side * math.sin(a1) * l1, sy + math.cos(a1) * l1
    fa = math.atan2(side * (tx - ex), (ty - ey))
    return math.degrees(a1), math.degrees(a1 - fa)

def natural_elbow(sh, target, side, l1=300, l2=270):
    """where the elbow of a relaxed, natural arm is when the hand is at `target`: hanging out and down, never across the chest or over the
    face, above the shoulder only for a hand held high. The two parts of the arm may look shorter than they are (an elbow pointing at the
    viewer), so hands near the shoulder, the chest or the chin are fine and the elbow never snaps from one side to the other."""
    sx, sy = side * sh[0], sh[1]; tx, ty = side * target[0], target[1]          # work on one side: + = outward
    up = min(1.0, max(0.06, (ty + 260) / 260))                                  # a hand held high may lift the elbow

    def cost(ex, ey):
        u, f = math.hypot(ex - sx, ey - sy) / l1, math.hypot(tx - ex, ty - ey) / l2
        return (sum((v - 1) ** 2 * (9.0 if v > 1 else 0.8) for v in (u, f)) + 2.2 * (max(0.0, sx - ex) / 100) ** 2
                + 1.4 * up * (max(0.0, sy + 90 - ey) / 100) ** 2 + 0.03 * ((ex - sx - 70) ** 2 + (ey - sy - 270) ** 2) / 1e4)
    best = min(((cost(x, y), x, y) for x in range(int(sx) - 120, int(sx) + 321, 40) for y in range(int(sy) - 300, int(sy) + 341, 40)))
    st = 20.0
    while st > 0.4:                                                             # refine: a few steps downhill
        cand = min((cost(best[1] + dx * st, best[2] + dy * st), best[1] + dx * st, best[2] + dy * st) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
        if cand[0] < best[0] - 1e-9:
            best = cand
        else:
            st /= 2
    return side * best[1], best[2]

GLIDE = None        # film.Shot sets it while it draws the cast: see film.Glide (no arm and no head jumps from one pose to another)


def arm_joints(S, preset, side):
    """an arm pose in the person's own units: (shoulder, elbow, hand, angle of the upper arm, bend of the forearm). Poses: a name from
    ARM_PRESETS, a pair of angles, ("ik", x, y) (the hand at x, y; the elbow up and out), ("ik", x, y, "down") (the other elbow), ("ik", x, y,
    "auto") (a natural elbow: use this one unless the pose needs something special), ("to", hand x, hand y, elbow x, elbow y)."""
    if GLIDE is not None:
        preset = GLIDE.swap(S, preset, side)                # a prop the scene puts into a hand follows the gliding arm
    shw = (150 if S["kind"] == "woman" else 172) * S["build"]
    sh = (side * shw * 0.92, 60)
    kind = preset[0] if isinstance(preset, tuple) and preset else None
    if kind == "to" or (kind == "ik" and len(preset) > 3 and preset[3] == "auto"):
        h = (preset[1], preset[2])
        far = math.hypot(h[0] - sh[0], h[1] - sh[1]) / 567
        if kind == "ik" and far > 1:                                            # out of reach: a straight arm towards it
            h = (sh[0] + (h[0] - sh[0]) / far, sh[1] + (h[1] - sh[1]) / far)
        e = (preset[3], preset[4]) if kind == "to" else natural_elbow(sh, h, side)
        a1 = math.degrees(math.atan2(side * (e[0] - sh[0]), e[1] - sh[1]))
        return sh, e, h, a1, a1 - math.degrees(math.atan2(side * (h[0] - e[0]), h[1] - e[1]))
    if kind == "ik":
        a1, a2 = ik_angles(sh, (preset[1], preset[2]), 300, 270, side, len(preset) > 3 and preset[3] == "down")
    else:
        a1, a2 = ARM_PRESETS.get(preset, preset) if isinstance(preset, str) else preset
    e, h = arm_pts(sh, a1, a2, 300, 270, side)
    return sh, e, h, a1, a2

def arm_between(S, a, b, k, side):
    """the arm on its way from pose a to pose b (k 0..1; side -1 armR, 1 armL): hand and elbow go straight from one place to the other, so the arm
    never flips across the chest or the face on the way, as an "ik" target or the angles moved in steps do (a and b: any pose arm_joints takes).
    The hand's path is the straight line between the two hands: a prop drawn by the scene can follow the same lerp."""
    if k <= 0.0:
        return a
    if k >= 1.0:
        return b
    (_, e0, h0, *_), (_, e1, h1, *_) = arm_joints(S, a, side), arm_joints(S, b, side)
    return ("to", lerp(h0[0], h1[0], k), lerp(h0[1], h1[1], k), lerp(e0[0], e1[0], k), lerp(e0[1], e1[1], k))

def arm(c, S, p, t, side, preset, bs):
    sh, e, h, a1, a2 = arm_joints(S, preset, side)
    sleeve = S["col"] if S["garment"] != "dress" else S["col"]
    out = limb(c, sh, e, 46 * S["build"], 40 * S["build"], sleeve) + limb(c, e, h, 40 * S["build"], 32, sleeve)
    if S.get("bangles"):       # Mah Pishani: Molla Baji's gold bangles, three on each wrist above the cuff
        fx_, fy_ = h[0] - e[0], h[1] - e[1]; L_ = math.hypot(fx_, fy_) or 1
        nx_, ny_ = -fy_ / L_, fx_ / L_
        for u_ in (0.60, 0.70, 0.80):
            bx_, by_ = e[0] + fx_ * u_, e[1] + fy_ * u_
            w_ = 40 * S["build"] + (32 - 40 * S["build"]) * u_ + 4
            seg_ = f'M {fmt(bx_ - nx_ * w_)} {fmt(by_ - ny_ * w_)} L {fmt(bx_ + nx_ * w_)} {fmt(by_ + ny_ * w_)}'
            out += (f'<path d="{seg_}" stroke="{OUT}" stroke-width="{c.sw(13)}" stroke-linecap="round"/>'
                    f'<path d="{seg_}" stroke="{S["bangles"]}" stroke-width="{c.sw(8.5)}" stroke-linecap="round"/>'
                    f'<path d="{seg_}" stroke="#fff4c0" stroke-width="{c.sw(2.5)}" stroke-linecap="round" opacity="0.7" transform="translate({fmt(-nx_ * 1.5)},{fmt(-ny_ * 1.5)})"/>')
    cuff = f'<circle cx="{fmt(h[0])}" cy="{fmt(h[1])}" r="34" fill="{S.get("cuff","#d8a64a")}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    fa = a1 - a2
    hx, hy = h[0] + side * math.sin(math.radians(fa)) * 26, h[1] + math.cos(math.radians(fa)) * 26
    out += cuff + hand(c, S, hx, hy, side * fa * 0.5, side, closed=not p.get("openR" if side < 0 else "openL", False))
    return out, (hx, hy), fa

def _bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c_ = 3 * (1 - u) * u * u; d = u ** 3
    return (a * p0[0] + b * p1[0] + c_ * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c_ * p2[1] + d * p3[1])

def snake(c, side, t, rise=1.0, hiss=0.0, look=1.0, seed=0, col="#18171d", hi="#55645a", belly="#6a6858", eye_col="#f0c419"):
    """one black snake rising from a shoulder (body coords of person(): side -1 left of the picture, +1 right).
    rise 0..1 grows it out of the shoulder; hiss 0..1 opens the mouth; look -1 (head turned in, towards the face) .. 1 (out)"""
    if rise <= 0.01:
        return ""
    ph = seed * 1.7 + (0.0 if side < 0 else 2.1)
    k = rise
    lk = max(-1.0, min(1.0, look))
    sw_ = lambda f, a: a * math.sin(t * f + ph)
    # the spine: out of the shoulder, a wave up beside the head, the neck bent towards where the head looks
    sp = [(140, 30), (205 + sw_(0.9, 6), -40), (214 + sw_(1.1, 10), -140), (262 + sw_(1.0, 12), -224 + sw_(1.3, 6)),
          (300 + sw_(1.2, 12), -292 + sw_(1.4, 8))]
    hx, hy = sp[-1]
    tip = (hx + 64 * lk, hy - 34 * (1 - abs(lk)) + 18 * abs(lk))
    sp.append(tip)
    sp = [(side * x, y) for x, y in sp]
    sp = [(sp[0][0] + (x - sp[0][0]) * k, sp[0][1] + (y - sp[0][1]) * k) for x, y in sp]
    # Catmull-Rom through the spine
    pts = []
    for i in range(len(sp) - 1):
        p0 = sp[max(0, i - 1)]; p1 = sp[i]; p2 = sp[i + 1]; p3 = sp[min(len(sp) - 1, i + 2)]
        for j in range(6):
            u = j / 6; u2 = u * u; u3 = u2 * u
            pts.append(tuple(0.5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * u + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * u2 + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * u3) for d in (0, 1)))
    pts.append(sp[-1])
    n = len(pts) - 1
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        u = i / n
        (xa, ya), (xb, yb) = pts[max(0, i - 1)], pts[min(n, i + 1)]
        dx, dy = xb - xa, yb - ya; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = (62 - 32 * u ** 0.7) * 0.5 * (0.6 + 0.4 * k)
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    body = smooth_path(L[:-2] + R[:-2][::-1])
    out = rimmed(c, body, col, dx=2, dy=-2)
    out += f'<path d="M {P_(L[2:-4])}" stroke="{hi}" stroke-width="{c.sw(7)}" fill="none" opacity="0.5" stroke-linecap="round" transform="translate({-side * 4},2)"/>'
    for i in range(2, n - 4, 2):                                 # pale belly scales on the inner edge
        (x0, y0), (x1, y1) = R[i], R[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        cx_, cy_ = pts[i][0] * 0.3 + mx * 0.7, pts[i][1] * 0.3 + my * 0.7
        out += f'<path d="M {fmt(x0)} {fmt(y0)} Q {fmt(cx_)} {fmt(cy_)} {fmt(x1)} {fmt(y1)}" stroke="{belly}" stroke-width="{c.sw(4)}" fill="none" opacity="0.45" stroke-linecap="round"/>'
    # the head along the last stretch of the spine
    (xa, ya), (xb, yb) = pts[-5], pts[-1]
    ang = math.degrees(math.atan2(yb - ya, xb - xa))
    flip = -1 if (xb - xa) < 0 else 1
    hs_ = (0.75 + 0.55 * k)
    jaw = 24 * hiss
    fl = max(0.0, math.sin(t * 4.3 + ph * 3)) ** 6 if hiss < 0.05 else 0.6 + 0.4 * math.sin(t * 22)
    tongue = ""
    if fl > 0.05:
        L_ = 26 + 30 * fl
        tongue = (f'<path d="M 60 8 L {fmt(60 + L_)} 8 M {fmt(60 + L_)} 8 l 12 -8 M {fmt(60 + L_)} 8 l 12 8" stroke="#c2182a" stroke-width="{c.sw(4)}" '
                  f'fill="none" stroke-linecap="round"/>')
    head_d = "M -26 -24 C 10 -40, 50 -28, 68 -8 C 74 -2, 74 4, 70 8 C 52 14, 18 18, -26 22 Z"
    jaw_d = f"M -14 10 C 20 16, 48 14, 66 10 L 64 {fmt(18 + jaw)} C 44 {fmt(26 + jaw)}, 14 {fmt(28 + jaw * 0.6)}, -16 22 Z"
    mouth = (f'<path d="M 0 10 C 24 14, 48 12, 66 8 L 64 {fmt(14 + jaw)} C 44 {fmt(22 + jaw)}, 14 {fmt(22 + jaw * 0.6)}, 0 18 Z" fill="#8a2438"/>' if jaw > 1 else "")
    out += (f'<g transform="translate({fmt(pts[-2][0] - math.cos(math.radians(ang)) * 6)},{fmt(pts[-2][1] - math.sin(math.radians(ang)) * 6)}) rotate({fmt(ang)}) scale({hs_:.3f},{hs_ * flip:.3f})">' + tongue + mouth +
            rimmed(c, jaw_d, col, dx=1, dy=-1, sw=2.2) + rimmed(c, head_d, col, dx=2, dy=-2, sw=2.4) +
            f'<path d="M -10 -24 C 20 -34, 46 -22, 60 -10" stroke="{hi}" stroke-width="{c.sw(5)}" fill="none" opacity="0.6"/>'
            f'<path d="M 20 -21 C 28 -28, 44 -26, 50 -17" stroke="{OUT}" stroke-width="{c.sw(4)}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="36" cy="-11" rx="9.5" ry="8.5" fill="{eye_col}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
            f'<ellipse cx="37" cy="-11" rx="2.3" ry="7" fill="#100806"/><circle cx="39.5" cy="-14.5" r="1.9" fill="#fff"/>'
            f'<circle cx="63" cy="-5" r="2.4" fill="#05040a"/></g>')
    return out

def P_(pts): return " L ".join(f"{fmt(x)} {fmt(y)}" for x, y in pts)

def person(S, p, t, lw=1.0):
    """returns SVG with the feet at (0,0)"""
    if GLIDE is not None:
        p = GLIDE.pose(S, p)
        if p is None:                                       # only the pose is wanted (a look at a neighbouring frame)
            return ""
    c = Ctx(lw)
    bs = S["bs"]; hs = S["hs"]
    tilt, nod = p["tilt"], p["nod"]
    bob = (-10 * abs(math.cos(p["phase"])) if p["legs"] == "walk" else 0) + 3 * p["breathe"]
    hdrop = 34 if S["kind"] == "boy" else (14 if S["kind"] == "woman" else 0)
    htr = f"translate(0,{fmt(nod + bob * 0.4 + hdrop)}) rotate({fmt(tilt)},0,-60) scale({hs:.3f})"
    gar, hem_y, hem_w, sway = garment(c, S, p, t)
    body = f'<g transform="scale({bs:.3f})">'
    body += cloak_back(c, S, p, t)
    body += legs(c, S, p, t, hem_y, hem_w, sway)
    # arms behind the body if they hang down? draw after the garment so they read
    body += gar
    body += f'<path d="M -42 -70 L -40 6 C -20 16, 20 16, 40 6 L 42 -70 Z" fill="{SKINS[S["skin"]][1]}"/>'
    body += "</g>"
    arms = ""; hands = {}
    for side, key, pkey in ((-1, "armR", "propR"), (1, "armL", "propL")):
        a, hpos, ang = arm(c, S, p, t, side, p[key], bs)
        hands[side] = hpos
        pr = p[pkey]; pang = 0
        if isinstance(pr, tuple):
            pr, pang = pr
        prop_svg = ""
        if pr:
            if pr == "tanbur":
                prop_svg = f'<g transform="translate(-60,430) scale(1.45) translate(60,-430)">' + tanbur(c, -60, 430, 34, t) + '</g>'
            else:
                prop_svg = prop(c, pr, hpos[0] + (side * 60 if pr == "baby" else 0), hpos[1] + (40 if pr == "lantern" else (-10 if pr == "baby" else 0)), pang, t, S)
        arms += f'<g transform="scale({bs:.3f})">' + (prop_svg + a if pr in ("lantern",) else a + prop_svg) + '</g>'
    sk = SKINS[S["skin"]]
    neck = (f'<path d="M -44 -110 L -46 30 C -20 40, 20 40, 46 30 L 44 -110 Z" fill="{sk[0]}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
            f'<path d="M -44 -110 L -46 30 C -30 36, -10 38, 0 38 L 0 -60 C -20 -64, -36 -80, -44 -110 Z" fill="{sk[1]}" opacity="0.6"/>')
    headg = (f'<g transform="translate(0,{fmt(bob)})">' +
             f'<g transform="{htr}">' + hair_back(c, S, p, t) + scarf_back(c, S, p, t) + kufiya_back(c, S, p, t) + neck + '</g>' +
             '</g>')
    front = f'<g transform="translate(0,{fmt(bob)})"><g transform="{htr}">' + head(c, S, p, t) + '</g></g>'
    cf = f'<g transform="scale({bs:.3f})">' + cloak_front(c, S, p, t) + '</g>'
    chains = ""
    if p["chains"] == "rope" and len(hands) == 2:
        (x1, y1), (x2, y2) = hands[-1], hands[1]
        x1 *= bs; y1 *= bs; x2 *= bs; y2 *= bs
        my = max(y1, y2) + 30
        chains = (f'<path d="M {fmt(x1)} {fmt(y1)} C {fmt(x1)} {fmt(my)}, {fmt(x2)} {fmt(my)}, {fmt(x2)} {fmt(y2)}" stroke="#8a6a3a" stroke-width="{c.sw(11)}" fill="none"/>'
                  + "".join(f'<ellipse cx="{fmt(x)}" cy="{fmt(y + dy)}" rx="{fmt(30*bs)}" ry="{fmt(9*bs)}" fill="none" stroke="#7a5a2e" stroke-width="{c.sw(8)}"/>'
                            for x, y in ((x1, y1), (x2, y2)) for dy in (-10 * bs, 6 * bs)))
        if p.get("lead"):
            lx, ly = p["lead"]; mx = (x1 + x2) / 2; my2 = max(y1, y2) + 18
            chains += f'<path d="M {fmt(mx)} {fmt(my2)} Q {fmt((mx + lx) / 2)} {fmt(max(my2, ly) + 60)}, {fmt(lx)} {fmt(ly)}" stroke="#8a6a3a" stroke-width="{c.sw(9)}" fill="none"/>'
    elif p["chains"] and len(hands) == 2:
        (x1, y1), (x2, y2) = hands[-1], hands[1]
        x1 *= bs; y1 *= bs; x2 *= bs; y2 *= bs
        my = max(y1, y2) + 40
        chains = (f'<path d="M {fmt(x1)} {fmt(y1)} C {fmt(x1)} {fmt(my)}, {fmt(x2)} {fmt(my)}, {fmt(x2)} {fmt(y2)}" stroke="#9a9ea4" stroke-width="{c.sw(10)}" fill="none" stroke-dasharray="{c.sw(14)} {c.sw(6)}"/>'
                  f'<circle cx="{fmt(x1)}" cy="{fmt(y1)}" r="{fmt(30*bs)}" fill="none" stroke="#7a7e84" stroke-width="{c.sw(9)}"/>'
                  f'<circle cx="{fmt(x2)}" cy="{fmt(y2)}" r="{fmt(30*bs)}" fill="none" stroke="#7a7e84" stroke-width="{c.sw(9)}"/>')
    defs = ('<defs><filter id="glowf" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter></defs>')
    sn = ""
    if S.get("snakes"):
        looks = p.get("snake_looks") or (p.get("snake_look", 1.0),) * 2       # (left snake, right snake) in the picture
        hisses = p.get("hisses") or (p.get("hiss", 0.0),) * 2
        sn = f'<g transform="scale({bs:.3f})">' + "".join(snake(c, sd, t, p.get("snake_rise", 1.0), hisses[i], looks[i], seed=i)
                                                          for i, sd in enumerate((-1, 1))) + '</g>'
    whole = defs + headg + body + front + cf + sn + arms + chains
    return f'<g transform="translate(0,{fmt(-FEET*bs)})">{whole}</g>'

def lying_person(S, p, t, lw=1.0):
    """person rotated to lie on the back, head to the left; origin at the ground under the hips"""
    q = dict(p); q["legs"] = "stand"; q["armL"] = (6, 0); q["armR"] = (6, 0)
    inner = person(S, q, t, lw)
    F = FEET * S["bs"]
    return f'<g transform="translate(0,{fmt(-175*S["bs"])}) rotate(-90) translate(0,{fmt(F*0.55)})">{inner}</g>'

# ============================================================== animals
def horse(c, col="#6b4426", mane="#1d120c", phase=0.0, walk=False, t=0.0, head_bob=0.0, saddle=True, blanket=None, head_down=0.0, packs=None, mule=False,
          far_col=None):
    """side view facing right; origin on the ground under the belly; ~ 640 wide x 600 tall; far_col: the far legs' colour (a black horse)"""
    out = ""
    dark = far_col or "#3a2414"
    legs_def = [(-130, 0.0, True), (-100, math.pi, False), (150, math.pi * 0.5, True), (178, math.pi * 1.5, False)]
    leg_svg = ["", ""]
    for i, (lx, ph, hind) in enumerate(legs_def):
        far = i in (0, 2)
        s_ = math.sin(phase + ph) if walk else 0.0
        a = (24 * s_) if walk else 1.5 * math.sin(t * 1.3 + i)
        lift = max(0.0, -math.cos(phase + ph)) if walk else 0.0
        r = math.radians(a)
        top = (lx, -300)
        knee = (lx + math.sin(r) * 140 + (-10 if hind else 6), -300 + math.cos(r) * 140)
        bend = math.radians(a + (30 if hind else -30) * lift)
        foot = (knee[0] + math.sin(bend) * 130, min(-4, knee[1] + math.cos(bend) * 130))
        fill = dark if far else col
        seg = (limb(c, top, knee, 38 if hind else 32, 20, fill) + limb(c, knee, foot, 19, 15, fill) +
               f'<path d="M {fmt(foot[0]-17)} {fmt(foot[1]-6)} L {fmt(foot[0]+17)} {fmt(foot[1]-6)} L {fmt(foot[0]+21)} {fmt(foot[1]+4)} L {fmt(foot[0]-19)} {fmt(foot[1]+4)} Z" '
               f'fill="#1e1410" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
        leg_svg[0 if far else 1] += seg
    hb = head_bob + 5 * math.sin(t * 1.6) + 120 * head_down
    hx = -40 * head_down
    tail = smooth_path([(-196, -372), (-232 - 10 * math.sin(t * 2.6), -330), (-252 - 16 * math.sin(t * 2.6 + 0.8), -250), (-244 - 12 * math.sin(t * 2.6 + 1.6), -170),
                        (-226 - 6 * math.sin(t * 2.6 + 2.2), -150), (-216, -240), (-200, -330)])
    body = smooth_path([(-200, -360), (-170, -400), (-90, -404), (40, -392), (120, -404), (170, -392), (212, -350), (214, -300), (180, -262),
                        (60, -246), (-80, -250), (-170, -270), (-206, -310)])
    neck = smooth_path([(120, -400), (190 + hx * 0.3, -470 + hb * 0.4), (250 + hx, -548 + hb), (290 + hx, -566 + hb), (300 + hx, -520 + hb), (266 + hx * 0.6, -430 + hb * 0.6), (214, -330), (150, -340)])
    headp = smooth_path([(262 + hx, -562 + hb), (292 + hx, -584 + hb), (330 + hx, -556 + hb), (392 + hx, -498 + hb), (398 + hx, -474 + hb), (376 + hx, -462 + hb),
                         (336 + hx, -476 + hb), (300 + hx, -496 + hb), (276 + hx, -520 + hb)])
    out += rimmed(c, tail, mane, dx=2, dy=-2) + leg_svg[0]
    out += rimmed(c, body, col, dx=3, dy=-2) + rimmed(c, neck, col, dx=3, dy=-2) + rimmed(c, headp, col, dx=3, dy=-2)
    out += leg_svg[1]
    out += f'<path d="M -150 -262 C -40 -246, 80 -248, 180 -266" stroke="#000" stroke-width="{c.sw(18)}" opacity="0.14" fill="none"/>'
    mpts = [(124, -404), (170, -460 + hb * 0.3), (214 + hx * 0.6, -520 + hb * 0.8), (256 + hx, -566 + hb), (276 + hx, -594 + hb), (246 + hx, -540 + hb), (204 + hx * 0.5, -486 + hb * 0.6), (160, -420)]
    out += rimmed(c, smooth_path(bumpy(mpts, 8)), mane, dx=2, dy=-2)
    ear = "l 2 -66 l 20 62" if mule else "l 4 -34 l 16 30"
    out += (f'<path d="M {fmt(284+hx)} {fmt(-580+hb)} {ear} Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            f'<ellipse cx="{fmt(318+hx)}" cy="{fmt(-544+hb)}" rx="8" ry="7" fill="#120a06"/><circle cx="{fmt(320+hx)}" cy="{fmt(-547+hb)}" r="2.4" fill="#fff"/>'
            f'<ellipse cx="{fmt(384+hx)}" cy="{fmt(-488+hb)}" rx="5" ry="4" fill="#120a06"/>'
            f'<path d="M {fmt(372+hx)} {fmt(-468+hb)} q -14 4 -26 -2" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/>'
            f'<path d="M {fmt(300+hx)} {fmt(-560+hb)} L {fmt(380+hx)} {fmt(-490+hb)} M {fmt(300+hx)} {fmt(-500+hb)} L {fmt(340+hx)} {fmt(-500+hb)}" stroke="#2a1a10" stroke-width="{c.sw(4)}" opacity="0.8"/>')
    if saddle:
        out += (f'<path d="M -60 -404 C -50 -444, 70 -444, 90 -404 L 80 -360 L -50 -360 Z" fill="#5a3418" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -40 -360 L 70 -360 L 76 -320 L -46 -320 Z" fill="#8a2a20" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
    if packs:
        out += (f'<path d="M -120 -416 C -142 -366, -132 -296, -70 -288 C -10 -282, 30 -300, 40 -350 C 46 -400, 10 -430, -50 -432 Z" fill="{packs}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -10 -436 C 6 -470, 70 -472, 92 -440 C 112 -400, 100 -334, 50 -326 C 0 -322, -24 -380, -10 -436 Z" fill="{packs}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -100 -380 C -60 -372, 0 -372, 90 -390" stroke="#5a3a1c" stroke-width="{c.sw(5)}" fill="none"/>'
                f'<path d="M -70 -420 C -60 -400, -40 -396, -20 -404 M 20 -450 C 30 -436, 50 -434, 70 -446" stroke="#000" stroke-width="{c.sw(3)}" fill="none" opacity="0.25"/>')
    if blanket:
        out += f'<path d="M -80 -400 L 100 -400 L 110 -300 L -90 -300 Z" fill="{blanket}" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
    return out

def kneel_drop(kneel):
    """how far (elephant units) a kneeling elephant's back comes down; riders and howdahs move with it"""
    return 300.0 * max(0.0, min(1.0, kneel))

def elephant(c, phase=0.0, t=0.0, blanket="#7a1a1a", kneel=0.0):
    """side view facing left; origin at the ground under the belly; ~ 900 wide, 760 tall.
    kneel 0..1: the body comes down by kneel_drop(kneel) on folded legs (knees on the ground, feet tucked back, trunk on the ground)"""
    col = "#7d7a80"; dark = "#5d5a62"
    out = ""
    k = max(0.0, min(1.0, kneel)); D = kneel_drop(k)
    for i, (lx, ph) in enumerate([(-260, math.pi), (220, 0.0), (-200, 0.0), (280, math.pi)]):
        a = 10 * math.sin(phase + ph) * (1 - k)
        far = i < 2
        r = math.radians(a)
        x1 = lx + math.sin(r) * 260
        fill = dark if far else col
        lift = max(0, 18 * math.sin(phase + ph)) * (1 - k)
        if k <= 0:
            out += (f'<path d="M {fmt(lx-58)} -420 L {fmt(lx+58)} -420 L {fmt(x1+52)} {fmt(-6 - lift)} L {fmt(x1-52)} {fmt(-6 - lift)} Z" '
                    f'fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(3)}" stroke-linejoin="round"/>'
                    f'<path d="M {fmt(x1-46)} {fmt(-10 - lift)} l 20 -10 M {fmt(x1)} {fmt(-12 - lift)} l 0 -12" stroke="#d8d4cc" stroke-width="{c.sw(4)}"/>')
            continue
        hip = (lx, -420 + D)
        knee = (lerp((lx + x1) / 2, lx - 46 - 8 * (i % 2), k), lerp(-213 - lift / 2, -50, k))
        foot = (lerp(x1, lx + 150, k), lerp(-6 - lift, -38, k))
        out += limb(c, hip, knee, 58, 55, fill, 3) + limb(c, knee, foot, 55, 50, fill, 3)
        ang = math.degrees(math.atan2(foot[1] - knee[1], foot[0] - knee[0])) - 90
        out += (f'<g transform="rotate({fmt(ang)},{fmt(foot[0])},{fmt(foot[1])})"><path d="M {fmt(foot[0]-40)} {fmt(foot[1]+38)} l 20 -10 '
                f'M {fmt(foot[0]+6)} {fmt(foot[1]+36)} l 0 -12" stroke="#d8d4cc" stroke-width="{c.sw(4)}"/></g>')
    tr = 30 * math.sin(t * 1.4) * (1 - 0.8 * k)
    stand = [(-520, -400 + tr * 0.2), (-540, -260 + tr * 0.6), (-520, -150 + tr), (-500, -170 + tr), (-470, -300 + tr * 0.5)]
    down = [(-525, -405), (-592, -342), (-668, -324 + tr * 0.2), (-660, -302 + tr * 0.2), (-560, -320)]   # minus D: the trunk lies on the ground, curled forward
    trunk = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(stand, down)]
    body = smooth_path([(380, -620), (300, -760), (60, -800), (-220, -780), (-400, -700), (-470, -620), (-500, -520)] + trunk +
                       [(-450, -420), (-400, -470), (-300, -420), (300, -400), (400, -480)])
    up = f'<g transform="translate(0,{fmt(D)})">' if D else "<g>"
    out += up + rimmed(c, body, col, dx=4, dy=-3)
    ear = 12 * math.sin(t * 2.2)
    out += rimmed(c, smooth_path([(-300, -700), (-200 - ear, -720), (-150 - ear, -600), (-200 - ear * 0.5, -470), (-300, -520)]), "#8c8890", dx=3, dy=-2)
    out += (f'<circle cx="-410" cy="-610" r="9" fill="#120a06"/><circle cx="-412" cy="-613" r="3" fill="#fff"/>'
            f'<path d="M -470 -500 C -500 -470, -500 -440, -470 -420" stroke="#f2ede4" stroke-width="{c.sw(16)}" fill="none" stroke-linecap="round"/>')
    out += (f'<path d="M -140 -790 L 260 -790 L 290 -560 L -170 -560 Z" fill="{blanket}" stroke="{OUT}" stroke-width="{c.sw(3)}"/>'
            f'<path d="M -170 -580 L 290 -580" stroke="#e0b25a" stroke-width="{c.sw(14)}"/>'
            + "".join(f'<circle cx="{x}" cy="-560" r="10" fill="#e0b25a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>' for x in range(-160, 290, 40)))
    return out + "</g>"

CAMEL_SADDLE_Y = -800        # a rider's seat on the camel's hump (camel units), see camel_rider in babak/p08_scenes.py

def camel(c, col="#c49a64", dark="#9a7448", phase=0.0, walk=False, t=0.0, blanket="#121216", trim="#c9a24a", saddle=True):
    """a dromedary, side view facing right; origin on the ground under the belly; ~ 800 wide x 860 tall.
    walk: a pacing gait (the two legs of one side move together); the head bobs with the step. The saddle sits on the hump (CAMEL_SADDLE_Y)."""
    out = ""
    legs_svg = ["", ""]
    for i, (lx, ph, hind) in enumerate([(-150, 0.0, True), (150, 0.0, False), (-118, math.pi, True), (182, math.pi, False)]):
        far = i < 2
        fill = dark if far else col
        s_ = math.sin(phase + ph) if walk else 0.0
        a = 18 * s_ if walk else 1.2 * math.sin(t * 1.1 + i)
        lift = max(0.0, -math.cos(phase + ph)) if walk else 0.0
        r = math.radians(a)
        top = (lx, -470)
        knee = (lx + math.sin(r) * 230, -470 + math.cos(r) * 230)
        bend = math.radians(a + (24 if hind else -24) * lift)
        foot = (knee[0] + math.sin(bend) * 220, min(-6, knee[1] + math.cos(bend) * 220))
        seg = (limb(c, top, knee, 40 if hind else 34, 22, fill) + f'<circle cx="{fmt(knee[0])}" cy="{fmt(knee[1])}" r="26" fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>' +
               limb(c, knee, foot, 20, 17, fill) +
               f'<ellipse cx="{fmt(foot[0] + 8)}" cy="{fmt(foot[1] - 4)}" rx="34" ry="13" fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(2.2)}"/>')
        legs_svg[0 if far else 1] += seg
    bob = (10 * math.sin(phase * 2) if walk else 0.0) + 6 * math.sin(t * 1.3)
    tail = smooth_path([(-236, -560), (-262 - 6 * math.sin(t * 2.2), -500), (-266 - 8 * math.sin(t * 2.2 + 0.7), -420), (-250, -400), (-246, -500)])
    body = smooth_path([(-240, -540), (-220, -610), (-150, -660), (-70, -760), (10, -800), (90, -770), (150, -690), (220, -640), (270, -600),
                        (276, -520), (230, -462), (120, -440), (-20, -440), (-150, -452), (-226, -480)])
    neck = smooth_path([(230, -650), (300, -610), (360, -570 + bob * 0.3), (410, -600 + bob * 0.6), (440, -680 + bob), (468, -700 + bob), (480, -640 + bob),
                        (466, -580 + bob * 0.6), (420, -520 + bob * 0.4), (340, -470), (260, -470)])
    headp = smooth_path([(430, -690 + bob), (446, -740 + bob), (490, -752 + bob), (540, -726 + bob), (578, -690 + bob), (576, -664 + bob), (540, -656 + bob),
                         (490, -662 + bob), (452, -664 + bob)])
    out += legs_svg[0] + rimmed(c, tail, dark, dx=2, dy=-2)
    out += rimmed(c, body, col, dx=3, dy=-2) + rimmed(c, neck, col, dx=3, dy=-2) + rimmed(c, headp, col, dx=3, dy=-2)
    out += f'<path d="M -190 -470 C -60 -446, 80 -446, 220 -470" stroke="#000" stroke-width="{c.sw(18)}" opacity="0.12" fill="none"/>'
    out += f'<path d="M -40 -790 C 20 -812, 80 -790, 120 -740" stroke="#ffe8c0" stroke-width="{c.sw(6)}" fill="none" opacity="0.35"/>'
    out += legs_svg[1]
    out += (f'<path d="M {fmt(456)} {fmt(-742 + bob)} l -6 -30 l 22 24 Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            f'<ellipse cx="{fmt(494)}" cy="{fmt(-724 + bob)}" rx="8" ry="6" fill="#120a06"/><circle cx="{fmt(496)}" cy="{fmt(-726 + bob)}" r="2.2" fill="#fff"/>'
            f'<path d="M {fmt(478)} {fmt(-736 + bob)} q 16 -8 30 -2" stroke="{OUT}" stroke-width="{c.sw(3)}" fill="none"/>'
            f'<ellipse cx="{fmt(566)}" cy="{fmt(-688 + bob)}" rx="5" ry="3.5" fill="#120a06"/>'
            f'<path d="M {fmt(574)} {fmt(-668 + bob)} q -18 6 -40 4" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/>'
            f'<path d="M {fmt(470)} {fmt(-700 + bob)} L {fmt(560)} {fmt(-680 + bob)} M {fmt(470)} {fmt(-668 + bob)} L {fmt(520)} {fmt(-700 + bob)}" stroke="#3a2414" stroke-width="{c.sw(4)}" opacity="0.8"/>')
    if saddle:
        out += (f'<path d="M -110 -760 C -80 -812, 110 -816, 140 -756 L 150 -640 L -120 -640 Z" fill="{blanket}" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
                f'<path d="M -118 -664 L 148 -664" stroke="{trim}" stroke-width="{c.sw(10)}"/>'
                + "".join(f'<path d="M {x} -644 l -7 24 l 14 0 Z" fill="{trim}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>' for x in range(-104, 150, 32)) +
                f'<path d="M -70 -796 C -40 -826, 70 -830, 100 -796 L 92 -772 L -64 -772 Z" fill="#5a3418" stroke="{OUT}" stroke-width="{c.sw(2.4)}"/>'
                f'<path d="M -76 -800 L -88 -846 M 104 -800 L 116 -846" stroke="#5a3418" stroke-width="{c.sw(14)}" stroke-linecap="round"/>')
    return out

def dog(c, col="#d8b888", dark="#a87848", phase=0.0, run=False, t=0.0, seed=0):
    """a slim hunting dog (saluki), side view facing right; origin on the ground under the belly; ~ 420 wide x 300 tall.
    run: a gallop (front legs reach forward while the hind legs push back), ears and tail streaming back"""
    out = ""
    s_ = math.sin(phase) if run else 0.0
    bob = (-16 * abs(math.cos(phase)) if run else 2 * math.sin(t * 2.0 + seed))
    legs_svg = ["", ""]
    for i, (lx, front, ph) in enumerate([(92, True, 0.35), (-118, False, 0.35), (112, True, 0.0), (-98, False, 0.0)]):
        far = i < 2
        fill = dark if far else col
        if run:
            sw_ = math.sin(phase + ph)
            a = (38 * sw_ if front else -40 * sw_) + (8 if front else -8)
        else:
            a = 2 * math.sin(t * 1.3 + i + seed)
        r = math.radians(a)
        top = (lx, -168 + bob)
        knee = (lx + math.sin(r) * 86, -168 + bob + math.cos(r) * 86)
        bend = math.radians(a + (-28 if front else 38) * (1 if run else 0.25))
        foot = (knee[0] + math.sin(bend) * 82, min(-2, knee[1] + math.cos(bend) * 82))
        seg = (limb(c, top, knee, 17 if front else 22, 10, fill, 2.2) + limb(c, knee, foot, 9, 7, fill, 2.2) +
               f'<ellipse cx="{fmt(foot[0] + 7)}" cy="{fmt(foot[1])}" rx="13" ry="7" fill="{fill}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
        legs_svg[0 if far else 1] += seg
    wag = 10 * math.sin(t * 7 + seed)
    if run:
        tail = [(-136, -190 + bob), (-190, -198 + bob), (-240, -190 + bob + 6 * s_), (-272, -168 + bob + 10 * s_)]
    else:
        tail = [(-136, -190 + bob), (-176, -186 + bob + wag * 0.3), (-206, -158 + bob + wag * 0.6), (-214, -116 + bob + wag), (-198, -96 + bob + wag)]
    td = "M " + " L ".join(f"{fmt(x)} {fmt(y)}" for x, y in tail)
    tail_svg = (f'<path d="{td}" stroke="{OUT}" stroke-width="{c.sw(17)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{td}" stroke="{col}" stroke-width="{c.sw(12)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    stretch = 10 * s_
    body = smooth_path([(-140 - stretch, -188 + bob), (-120 - stretch, -212 + bob), (-40, -208 + bob), (40, -212 + bob), (100 + stretch, -222 + bob),
                        (136 + stretch, -205 + bob), (142 + stretch, -170 + bob), (120 + stretch, -134 + bob), (80, -118 + bob), (20, -130 + bob),
                        (-40, -148 + bob), (-100 - stretch, -152 + bob), (-140 - stretch, -166 + bob)])
    hx = 30 if run else 0; hy = 34 if run else 0
    neck = smooth_path([(96, -214 + bob), (128 + hx * 0.5, -252 + bob + hy * 0.6), (158 + hx, -276 + bob + hy), (178 + hx, -262 + bob + hy), (150 + hx * 0.5, -224 + bob + hy * 0.5), (136, -192 + bob)])
    hd = [(150, -282), (170, -296), (196, -293), (232, -280), (262, -268), (263, -258), (236, -253), (200, -255), (172, -258), (154, -266)]
    headp = smooth_path([(x + hx, y + bob + hy) for x, y in hd])
    ea = 34 if run else 4 * math.sin(t * 1.7 + seed)
    ear = smooth_path(bumpy([(172, -288), (152, -287), (138, -262), (132, -234), (146, -228), (158, -252), (174, -276)], 4))
    out += legs_svg[0] + tail_svg + rimmed(c, body, col, dx=3, dy=-2) + rimmed(c, neck, col, dx=3, dy=-2) + rimmed(c, headp, col, dx=3, dy=-2)
    out += f'<path d="M -110 {fmt(-160 + bob)} C -40 {fmt(-150 + bob)}, 40 {fmt(-140 + bob)}, 110 {fmt(-142 + bob)}" stroke="#000" stroke-width="{c.sw(10)}" opacity="0.10" fill="none"/>'
    out += legs_svg[1]
    out += f'<g transform="translate({fmt(hx)},{fmt(bob + hy)}) rotate({fmt(ea)},170,-285)">' + rimmed(c, ear, dark, dx=2, dy=-1) + '</g>'
    out += (f'<circle cx="{fmt(206 + hx)}" cy="{fmt(-282 + bob + hy)}" r="6" fill="#120a06"/><circle cx="{fmt(207 + hx)}" cy="{fmt(-284 + bob + hy)}" r="2" fill="#fff"/>'
            f'<ellipse cx="{fmt(261 + hx)}" cy="{fmt(-263 + bob + hy)}" rx="7" ry="6" fill="#120a06"/>'
            f'<path d="M {fmt(258 + hx)} {fmt(-254 + bob + hy)} q -16 6 -34 2" stroke="{OUT}" stroke-width="{c.sw(2)}" fill="none"/>')
    return out

def goat(c, col="#e9e3d6", dark="#b9ae9a", horn="#8a7a62", t=0.0, graze=0.0, seed=0, walk=False, phase=0.0):
    """a goat, side view facing left; origin at the ground under the belly; ~ 330 wide x 300 tall"""
    out = ""
    for i, (lx, ph) in enumerate(((-78, 0.0), (-54, math.pi), (74, math.pi), (98, 0.0))):
        fill = dark if i in (1, 2) else col
        a = (16 * math.sin(phase + ph) if walk else 2 * math.sin(t * 1.1 + i + seed))
        r_ = math.radians(a)
        knee = (lx + math.sin(r_) * 60, -126 + math.cos(r_) * 60)
        foot = (knee[0] + math.sin(r_ * 0.6) * 58, min(-4, knee[1] + 58 - (8 * max(0, math.sin(phase + ph)) if walk else 0)))
        out += (limb(c, (lx, -132), knee, 13, 9, fill, 2.2) + limb(c, knee, foot, 9, 7, fill, 2.2) +
                f'<path d="M {fmt(foot[0]-9)} {fmt(foot[1]-2)} L {fmt(foot[0]+9)} {fmt(foot[1]-2)} L {fmt(foot[0]+10)} {fmt(foot[1]+5)} L {fmt(foot[0]-10)} {fmt(foot[1]+5)} Z" fill="#2a2018"/>')
    bob = 3 * math.sin(phase * 2) if walk else 0
    body = smooth_path([(-112, -196 + bob), (-20, -210 + bob), (80, -206 + bob), (128, -186 + bob), (134, -144 + bob), (110, -116 + bob),
                        (-20, -112 + bob), (-96, -118 + bob), (-126, -150 + bob)])
    out += rimmed(c, body, col, dx=3, dy=-2)
    out += f'<path d="M -90 -126 C -20 -116, 60 -116, 120 -128" stroke="#000" stroke-width="{c.sw(10)}" opacity="0.10" fill="none"/>'
    out += f'<path d="M 126 -190 C 140 -206, 150 -222, 146 -236 C 138 -222, 130 -210, 118 -200 Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    hy = 70 * graze + bob
    neck = smooth_path([(-90, -196 + bob), (-122, -236 + hy * 0.6), (-150, -262 + hy), (-168, -246 + hy), (-140, -196 + hy * 0.5), (-112, -150 + bob)])
    headp = smooth_path([(-140, -262 + hy), (-164, -278 + hy), (-192, -268 + hy), (-212, -236 + hy), (-210, -220 + hy), (-190, -218 + hy),
                         (-166, -232 + hy), (-146, -240 + hy)])
    out += rimmed(c, neck, col, dx=2, dy=-2) + rimmed(c, headp, col, dx=2, dy=-2)
    out += (f'<path d="M -160 {fmt(-272 + hy)} C -150 {fmt(-310 + hy)}, -118 {fmt(-318 + hy)}, -104 {fmt(-296 + hy)}" stroke="{horn}" stroke-width="{c.sw(9)}" fill="none" stroke-linecap="round"/>'
            f'<path d="M -160 {fmt(-272 + hy)} C -150 {fmt(-310 + hy)}, -118 {fmt(-318 + hy)}, -104 {fmt(-296 + hy)}" stroke="{OUT}" stroke-width="{c.sw(1.6)}" fill="none"/>'
            f'<ellipse cx="-150" cy="{fmt(-252 + hy)}" rx="20" ry="8" fill="{dark}" stroke="{OUT}" stroke-width="{c.sw(1.8)}" transform="rotate(28,-150,{fmt(-252 + hy)})"/>'
            f'<path d="M -204 {fmt(-222 + hy)} L -198 {fmt(-190 + hy)} L -188 {fmt(-220 + hy)} Z" fill="{dark}" stroke="{OUT}" stroke-width="{c.sw(1.6)}"/>'
            f'<circle cx="-180" cy="{fmt(-256 + hy)}" r="4.5" fill="#120a06"/><path d="M -186 {fmt(-258 + hy)} l 12 0" stroke="#e8c050" stroke-width="{c.sw(1.4)}"/>'
            f'<ellipse cx="-208" cy="{fmt(-232 + hy)}" rx="3" ry="2.4" fill="#3a2418"/>')
    return out

def gazelle(c, col="#c99358", belly="#f6eedc", stripe="#5a3420", t=0.0, graze=0.0, look=0.0, seed=0, walk=False, phase=0.0, ear=0.0):
    """a gazelle, side view facing left; origin at the ground under the belly; ~ 330 wide x 470 tall (head up).
    graze 0..1 lowers the head to the ground; look -1..1 turns the face a little towards the camera (1); ear: an ear twitch 0..1"""
    out = ""
    bob = 4 * math.sin(phase * 2) if walk else 1.5 * math.sin(t * 1.3 + seed)
    for i, (lx, ph) in enumerate(((-70, 0.0), (-50, math.pi), (62, math.pi), (84, 0.0))):
        fill = belly if i in (1, 2) else col
        a = (20 * math.sin(phase + ph) if walk else 1.5 * math.sin(t * 1.1 + i + seed))
        r_ = math.radians(a)
        hind = lx > 0
        knee = (lx + math.sin(r_) * 96 + (10 if hind else 0), -196 + math.cos(r_) * 96)
        foot = (knee[0] + math.sin(r_ * 0.6) * 96 - (12 if hind else 0), min(-4, knee[1] + 96 - (10 * max(0, math.sin(phase + ph)) if walk else 0)))
        out += (limb(c, (lx, -214 + bob), knee, 13 if hind else 11, 6, fill, 2.0) + limb(c, knee, foot, 6, 5, fill, 2.0) +
                f'<path d="M {fmt(foot[0]-7)} {fmt(foot[1]-4)} L {fmt(foot[0]+7)} {fmt(foot[1]-4)} L {fmt(foot[0]+8)} {fmt(foot[1]+4)} L {fmt(foot[0]-8)} {fmt(foot[1]+4)} Z" fill="#1e1612"/>')
    body = smooth_path([(-104, -268 + bob), (-30, -282 + bob), (60, -280 + bob), (112, -262 + bob), (120, -226 + bob), (98, -200 + bob),
                        (10, -196 + bob), (-80, -200 + bob), (-114, -230 + bob)])
    out += rimmed(c, body, col, dx=3, dy=-2)
    cid = c.uid("gz")
    out += (f'<clipPath id="{cid}"><path d="{body}"/></clipPath><g clip-path="url(#{cid})">'
            f'<path d="M -130 {fmt(-214 + bob)} C -40 {fmt(-226 + bob)}, 60 {fmt(-226 + bob)}, 130 {fmt(-214 + bob)} L 130 -150 L -130 -150 Z" fill="{belly}"/>'
            f'<path d="M -110 {fmt(-226 + bob)} C -40 {fmt(-240 + bob)}, 60 {fmt(-240 + bob)}, 120 {fmt(-228 + bob)}" stroke="{stripe}" stroke-width="{c.sw(9)}" fill="none" opacity="0.85"/>'
            f'<ellipse cx="112" cy="{fmt(-236 + bob)}" rx="22" ry="30" fill="{belly}"/></g>')
    wag = 10 * math.sin(t * 6 + seed) * (0.5 + 0.5 * math.sin(t * 0.7 + seed))
    out += f'<path d="M 116 {fmt(-262 + bob)} q {fmt(14 + wag * 0.3)} 10 {fmt(8 + wag)} 34" stroke="#1e1612" stroke-width="{c.sw(7)}" fill="none" stroke-linecap="round"/>'
    # neck and head: the neck turns down about the chest when grazing
    na = math.radians(-18 + 108 * graze)
    bx, by = -92, -258 + bob
    L = 150
    hx, hy = bx - math.cos(na) * L * 0.55, by - math.sin(-na) * 0 - L * math.cos(na) + 160 * graze
    hx = bx - 40 - 70 * graze - 60 * math.sin(na) * 0.5
    hy = by - 150 * math.cos(na) + 20 * graze
    neck = smooth_path([(bx + 44, by - 8), (bx + 14, by - 46), ((bx + hx) / 2 + 14, (by + hy) / 2 - 8), (hx + 22, hy + 4), (hx - 12, hy + 22),
                        ((bx + hx) / 2 - 26, (by + hy) / 2 + 24), (bx - 26, by + 44)])
    out += rimmed(c, neck, col, dx=2, dy=-2)
    out += f'<path d="M {fmt(hx - 4)} {fmt(hy + 22)} Q {fmt((bx + hx) / 2 - 14)} {fmt((by + hy) / 2 + 18)} {fmt(bx - 14)} {fmt(by + 26)}" stroke="{belly}" stroke-width="{c.sw(10)}" fill="none" opacity="0.9"/>'
    tilt = -30 * graze + 4 * math.sin(t * 0.9 + seed)
    lk = look
    g = f'<g transform="translate({fmt(hx)},{fmt(hy)}) rotate({fmt(tilt)})">'
    # horns (lyre-shaped, ringed), ears, then the head
    horns = ""
    for k, dx in enumerate((6 + 8 * lk, -6 + 4 * lk)):
        hp = f"M {fmt(dx)} -30 C {fmt(dx + 26)} -80, {fmt(dx + 40)} -120, {fmt(dx + 22)} -168 C {fmt(dx + 14)} -186, {fmt(dx + 20)} -200, {fmt(dx + 30)} -206"
        shade = "#2a2018" if k == 0 else "#46382c"
        horns += (f'<path d="{hp}" stroke="{OUT}" stroke-width="{c.sw(11)}" fill="none" stroke-linecap="round"/>'
                  f'<path d="{hp}" stroke="{shade}" stroke-width="{c.sw(7)}" fill="none" stroke-linecap="round"/>' +
                  "".join(f'<path d="M {fmt(dx + 14 + 2 * j)} {fmt(-60 - 16 * j)} l 9 -2" stroke="#8a7a66" stroke-width="{c.sw(2)}"/>' for j in range(6)))
    ew = 14 * ear * max(0.0, math.sin(t * 18))
    ears = (f'<path d="M 22 -26 C 52 -40, 78 -44, {fmt(92 + ew)} -38 C 74 -26, 52 -16, 26 -12 Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            f'<path d="M 30 -24 C 52 -32, 70 -36, {fmt(84 + ew)} -36" stroke="#f0d8c8" stroke-width="{c.sw(4)}" fill="none" opacity="0.8"/>')
    headp = smooth_path([(26, -34), (4, -44), (-24, -40), (-62, -22), (-86, 2), (-88, 16), (-70, 22), (-36, 16), (0, 10), (24, -4)])
    face = (rimmed(c, headp, col, dx=2, dy=-2) +
            f'<path d="M -8 -32 C -30 -22, -56 -8, -80 8" stroke="{belly}" stroke-width="{c.sw(7)}" fill="none" opacity="0.95"/>'
            f'<path d="M -10 -22 C -32 -12, -54 0, -76 14" stroke="{stripe}" stroke-width="{c.sw(5)}" fill="none" opacity="0.8"/>'
            f'<ellipse cx="{fmt(-18 + 6 * lk)}" cy="-26" rx="12" ry="9" fill="#120a06" transform="rotate(-12,{fmt(-18 + 6 * lk)},-26)"/>'
            f'<circle cx="{fmt(-21 + 6 * lk)}" cy="-29" r="3" fill="#ffffff"/>'
            f'<ellipse cx="-84" cy="10" rx="5" ry="4" fill="#1e1612"/>')
    out += g + ears + horns + face + '</g>'
    return out

def peacock_coat(c, body_d, seed=0, t=0.0):
    """Barmayeh's hide: peacock eyes and bands of colour, clipped to the body path"""
    import random
    cid = c.uid("coat")
    r = random.Random(seed)
    o = f'<clipPath id="{cid}"><path d="{body_d}"/></clipPath><g clip-path="url(#{cid})">'
    for k, col in enumerate(("#7a3a9a", "#d86a2a", "#2a9a6a", "#c9a23a", "#3a6ad8")):
        y = -322 + k * 30
        o += f'<path d="M -240 {y} C -100 {y - 18}, 60 {y + 22}, 240 {y - 6} L 240 {y + 16} C 60 {y + 38}, -100 {y}, -240 {y + 18} Z" fill="{col}" opacity="0.55"/>'
    for k in range(13):
        x = -150 + (k % 7) * 52 + r.uniform(-10, 10) + (24 if k >= 7 else 0)
        y = -290 + (40 if k >= 7 else 0) + r.uniform(-10, 10)
        sh = 0.9 + 0.1 * math.sin(t * 2.4 + k)
        o += (f'<ellipse cx="{fmt(x)}" cy="{fmt(y)}" rx="22" ry="17" fill="#e8c048" opacity="{0.95 * sh:.2f}"/>'
              f'<ellipse cx="{fmt(x + 2)}" cy="{fmt(y)}" rx="15" ry="12" fill="#2a9a6a"/>'
              f'<ellipse cx="{fmt(x + 3)}" cy="{fmt(y)}" rx="9" ry="8" fill="#1a3aa8"/>'
              f'<ellipse cx="{fmt(x + 4)}" cy="{fmt(y)}" rx="4" ry="4" fill="#0a1030"/>')
    return o + '</g>'


def cow(c, col="#7a5a3e", spots="#efe6d6", t=0.0, graze=0.0, seed=0, peacock=False):
    """side view facing left; origin at the ground. peacock=True: Barmayeh, a hide with a new colour on every hair"""
    if peacock:
        col, spots = "#1f5a6a", None
    out = ""
    for i, lx in enumerate((-120, -80, 110, 150)):
        fill = ("#16404a" if i in (1, 3) else col) if peacock else ("#4a3626" if i in (1, 3) else col)
        w0, w1 = (27, 20) if peacock else (18, 14)
        out += limb(c, (lx, -200), (lx + 4 * math.sin(t + i), -6), w0, w1, fill) + f'<rect x="{lx-16}" y="-16" width="32" height="16" fill="#1e1410"/>'
        if peacock:
            out += f'<path d="M {lx - 22} -4 L {lx + 22} -4 L {lx + 18} -24 L {lx - 18} -24 Z" fill="#c9a23a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
    hy = 30 * graze
    body = smooth_path([(-170, -300), (40, -320), (190, -300), (220, -240), (190, -180), (-150, -170), (-190, -230)])
    out += rimmed(c, body, col, dx=3, dy=-2)
    if peacock:
        out += peacock_coat(c, body, seed, t) + f'<path d="{body}" fill="none" stroke="{OUT}" stroke-width="{c.sw(2.6)}"/>'
    else:
        out += f'<ellipse cx="40" cy="-260" rx="50" ry="30" fill="{spots}" opacity="0.9"/><ellipse cx="140" cy="-250" rx="30" ry="22" fill="{spots}" opacity="0.9"/>'
    out += f'<path d="M 200 -280 C 230 -300, 240 -200, 230 -180" stroke="{col}" stroke-width="{c.sw(10)}" fill="none"/>'
    if peacock:      # a tufted tail and a soft dewlap
        sw_ = 6 * math.sin(t * 1.7)
        out += (f'<path d="M {222 + sw_:.1f} -196 C {214 + sw_:.1f} -170, {236 + sw_:.1f} -150, {226 + sw_:.1f} -132 C {250 + sw_:.1f} -150, {248 + sw_:.1f} -176, {236 + sw_:.1f} -196 Z" '
                f'fill="#7a3a9a" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
                f'<path d="M -170 -250 C -160 -200, -140 -180, -120 -176 L -150 -176 C -168 -196, -176 -226, -176 -250 Z" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}"/>')
    hd = smooth_path([(-168, -306 + hy), (-206, -318 + hy), (-236, -300 + hy), (-268, -236 + hy), (-276, -208 + hy), (-254, -194 + hy), (-226, -200 + hy), (-200, -240 + hy), (-176, -250)])
    out += rimmed(c, hd, col, dx=2, dy=-2)
    out += (f'<path d="M -214 {-312+hy} c -6 -16, -18 -24, -30 -26 M -192 {-314+hy} c 4 -16, 14 -24, 26 -26" stroke="#e8dcc0" stroke-width="{c.sw(7)}" stroke-linecap="round" fill="none"/>'
            f'<ellipse cx="{-176}" cy="{-296+hy}" rx="20" ry="9" fill="{col}" stroke="{OUT}" stroke-width="{c.sw(2)}" transform="rotate(20,-176,{-296+hy})"/>'
            f'<circle cx="-226" cy="{-276+hy}" r="6" fill="#120a06"/><ellipse cx="-262" cy="{-210+hy}" rx="18" ry="13" fill="#e2b4a0" stroke="{OUT}" stroke-width="{c.sw(2)}"/>'
            f'<ellipse cx="-268" cy="{-212+hy}" rx="3" ry="4" fill="#5a3020"/>')
    if peacock:     # a gold blaze on the forehead and a garland of flowers on the neck
        out += (f'<path d="M -222 {-306+hy} C -232 {-290+hy}, -246 {-262+hy}, -252 {-236+hy} C -242 {-246+hy}, -230 {-270+hy}, -214 {-296+hy} Z" fill="#e8c048" opacity="0.9"/>'
                + "".join(f'<circle cx="{fmt(-178 + 9 * math.cos(a))}" cy="{fmt(-262 + 34 * math.sin(a) + hy * 0.4)}" r="7" fill="{fc}" stroke="{OUT}" stroke-width="{c.sw(1.4)}"/>'
                          for a, fc in zip([0.3 * k - 0.9 for k in range(7)], ["#f05a7a", "#f6d04a", "#ffffff", "#f05a7a", "#f6d04a", "#ffffff", "#f05a7a"])))
    return out
