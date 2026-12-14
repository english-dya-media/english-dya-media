"""The family's birds in Mah Pishani part 5: the little hen and her chicks (they sort the rice from the lentils) and the rooster (he tells the
queen where the girl is hidden). Side views facing right (flip=True faces left); (x, y) is the ground under the bird; s its size: at the
yard's depth where people are drawn at ~0.4 draw the hen at ~1.0 (about 140 px tall), a chick at ~1.0 (50 px), the rooster at ~1.0 (210 px
with his comb)."""
import math
from chars import OUT

HEN = dict(body="#b8683a", dark="#7a3e1e", chest="#d89a5a", tail="#5a2e18")
ROO = dict(back="#a8381c", breast="#1e1a1a", hackle="#e8922a", streak="#b8601a", wing="#7a2a14", band="#2a5a6a", tail="#1e3a2e",
           tail_hi="#3e7a5a", comb="#e02a2a", leg="#e8b830")


def _g(x, y, s, flip, body):
    sx = -s if flip else s
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({sx:.4f},{s:.4f})">{body}</g>'


def _sw(s, w=3.2):
    return w / max(0.35, s) ** 0.5


def _eye(x, y, r, blink, sw):
    if blink > 0.5:
        return f'<path d="M {x - r - 1:.1f} {y:.1f} Q {x:.1f} {y + r * 0.8:.1f} {x + r + 1:.1f} {y:.1f}" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}" fill="none"/>'
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#120a06"/>'
            f'<circle cx="{x + r * 0.35:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.38:.1f}" fill="#ffffff"/>')


def _legs(xs, top, sw, col, phase=0.0, walk=0.0, toe=14):
    o = ""
    for k, x0 in enumerate(xs):
        sw_ = math.sin(phase + k * math.pi) * walk
        fx = x0 + 10 * sw_; lift = max(0.0, -math.cos(phase + k * math.pi)) * 8 * walk
        o += (f'<path d="M {x0:.1f} {top:.1f} L {fx:.1f} {-lift:.1f}" stroke="{OUT}" stroke-width="{sw * 2.6:.2f}" stroke-linecap="round"/>'
              f'<path d="M {x0:.1f} {top:.1f} L {fx:.1f} {-lift:.1f}" stroke="{col}" stroke-width="{sw * 1.6:.2f}" stroke-linecap="round"/>'
              f'<path d="M {fx - toe * 0.5:.1f} {-lift:.1f} L {fx + toe:.1f} {-lift + 1:.1f} M {fx:.1f} {-lift:.1f} L {fx + toe * 0.7:.1f} {-lift + 5:.1f}" '
              f'stroke="{col}" stroke-width="{sw * 1.3:.2f}" stroke-linecap="round"/>')
    return o


def hen(x, y, s=1.0, t=0.0, peck=0.0, flip=False, blink=0.0, walk=0.0, cluck=0.0, glow=0.0):
    """the little hen: plump, brown, a small red comb; peck 0..1 dips the head to the ground; walk 0..1 steps; cluck opens the beak"""
    C = HEN; sw = _sw(s)
    ph = t * 9
    bob = -3 * abs(math.sin(ph)) * walk
    tilt = 10 * peck
    o = _legs((-6, 12), -20, sw, "#e8a030", ph, walk)
    body = ""
    for k, (tx, ty) in enumerate(((-100, -122), (-90, -140), (-72, -146))):      # the tail feathers
        body += (f'<path d="M -48 -84 C {tx + 6} {ty + 34}, {tx - 6} {ty + 6}, {tx} {ty} C {tx + 22} {ty + 8}, {-34} {-96}, -30 -88 Z" '
                 f'fill="{C["tail"] if k != 1 else C["dark"]}" stroke="{OUT}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
    body += (f'<path d="M -64 -76 C -70 -40, -40 -18, 0 -16 C 40 -14, 66 -36, 66 -64 C 66 -84, 52 -98, 34 -102 L -30 -98 C -50 -96, -62 -90, -64 -76 Z" '
             f'fill="{C["body"]}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
             f'<path d="M 30 -30 C 52 -36, 62 -52, 62 -70 C 50 -60, 40 -44, 30 -30 Z" fill="{C["chest"]}" opacity="0.8"/>'
             f'<path d="M -42 -72 C -30 -42, 12 -36, 34 -54 C 20 -74, -10 -84, -42 -72 Z" fill="{C["dark"]}" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}"/>'
             f'<path d="M -30 -62 C -14 -50, 6 -48, 22 -54 M -22 -54 C -8 -44, 6 -42, 16 -46" stroke="{C["tail"]}" stroke-width="{sw * 0.8:.2f}" fill="none" opacity="0.8"/>')
    head = (f'<path d="M 22 -98 C 26 -122, 40 -138, 54 -140 C 68 -140, 74 -128, 72 -116 C 68 -102, 58 -92, 48 -84 Z" fill="{C["body"]}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
            f'<path d="M 42 -142 q 2 -14 9 -5 q 4 -14 10 -3 q 6 -10 8 5 Z" fill="#d8283a" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}"/>'
            f'<ellipse cx="70" cy="-112" rx="5" ry="8" fill="#d8283a" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}"/>')
    op = 10 * cluck
    head += (f'<path d="M 70 -132 L 88 {-126 - op * 0.3:.1f} L 71 -124 Z" fill="#f0b830" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}" stroke-linejoin="round"/>'
             f'<path d="M 71 -122 L {84:.1f} {-119 + op:.1f} L 70 -117 Z" fill="#e09a20" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}" stroke-linejoin="round"/>'
             + _eye(60, -128, 4.2, blink, sw))
    body += f'<g transform="rotate({peck * 78:.1f},30,-90)">{head}</g>'
    if glow > 0:
        body = f'<g opacity="1">{body}</g><ellipse cx="0" cy="-80" rx="110" ry="90" fill="#fff0b0" opacity="{0.25 * glow:.2f}"/>'
    o += f'<g transform="translate(0,{bob:.1f}) rotate({tilt:.1f},10,-30)">{body}</g>'
    return _g(x, y, s, flip, f'<ellipse cx="4" cy="0" rx="56" ry="8" fill="#000" opacity="0.18"/>' + o)


def chick(x, y, s=1.0, t=0.0, peck=0.0, flip=False, hop=0.0, blink=0.0, col="#f6d24a"):
    """a fluffy yellow chick; peck 0..1 tips it forward to the ground; hop lifts it"""
    sw = _sw(s, 2.6)
    up = -12 * hop
    o = _legs((-4, 6), -8, sw * 0.7, "#f09a20", toe=8)
    b = (f'<ellipse cx="0" cy="-24" rx="22" ry="18" fill="{col}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
         f'<path d="M -20 -30 l -8 -4 M -21 -22 l -9 0 M -18 -14 l -7 4" stroke="{col}" stroke-width="{sw * 1.4:.2f}" stroke-linecap="round"/>'
         f'<ellipse cx="-4" cy="-24" rx="11" ry="7" fill="#e6b430" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}" transform="rotate(-12,-4,-24)"/>')
    h = (f'<circle cx="15" cy="-42" r="13" fill="{col}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
         f'<path d="M 12 -56 q 2 -7 5 -1 q 3 -6 4 2" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}" fill="none"/>'
         f'<path d="M 27 -45 L 37 -42 L 27 -38 Z" fill="#f09a20" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}" stroke-linejoin="round"/>'
         + _eye(19, -45, 2.6, blink, sw))
    body = b + f'<g transform="rotate({peck * 55:.1f},8,-34)">{h}</g>'
    o += f'<g transform="translate(0,{up:.1f}) rotate({peck * 20:.1f},6,-6)">{body}</g>'
    return _g(x, y, s, flip, f'<ellipse cx="2" cy="0" rx="22" ry="4" fill="#000" opacity="0.16"/>' + o)


def rooster(x, y, s=1.0, t=0.0, crow=0.0, flap=0.0, flip=False, blink=0.0, walk=0.0, puff=0.0, beak=None):
    """the family's rooster: a chestnut back, a dark breast, golden hackles, a big red comb and wattles, a sweep of dark green sickle feathers;
    crow 0..1 throws the head back with the beak open; flap 0..1 raises the wings; beak (0..1, optional) opens the beak by itself (lip sync)"""
    C = ROO; sw = _sw(s)
    ph = t * 8
    o = _legs((-10, 14), -46, sw * 1.1, C["leg"], ph, walk, toe=18)
    for sd in (-10, 14):                                     # spurs
        o += f'<path d="M {sd - 2} -26 l -9 3" stroke="{C["leg"]}" stroke-width="{sw * 1.2:.2f}" stroke-linecap="round"/>'
    b = '<g transform="translate(-46,-112) scale(0.8) translate(46,112)">'
    for k, (cx1, cy1, ex, ey, w) in enumerate(((-110, -230, -176, -130, 15), (-90, -210, -160, -96, 13), (-120, -196, -150, -70, 11),
                                               (-70, -190, -130, -86, 10), (-100, -170, -118, -60, 9))):
        d = f"M -46 -112 C {cx1} {cy1}, {cx1 - 40} {cy1 + 20}, {ex} {ey}"
        b += (f'<path d="{d}" stroke="{OUT}" stroke-width="{w + sw * 2:.1f}" fill="none" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="{C["tail"]}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/>'
              f'<path d="{d}" stroke="{C["tail_hi"]}" stroke-width="{w * 0.3:.1f}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    b += '</g>'
    for k in range(4):                                       # orange saddle feathers over the tail's root
        b += f'<path d="M {-30 - k * 8} -124 C {-60 - k * 10} {-120 + k * 6}, {-70 - k * 10} {-100 + k * 6}, {-78 - k * 6} {-84 + k * 6}" stroke="{C["hackle"]}" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.9"/>'
    k_ = 1 + 0.06 * max(crow, puff)
    b += (f'<g transform="translate(0,-90) scale({k_:.3f}) translate(0,90)">'
          f'<path d="M -60 -112 C -70 -72, -40 -46, 4 -44 C 44 -42, 64 -70, 60 -104 C 56 -132, 32 -142, 10 -140 L -40 -130 C -54 -126, -60 -120, -60 -112 Z" '
          f'fill="{C["back"]}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
          f'<path d="M 18 -136 C 46 -126, 62 -100, 58 -76 C 54 -56, 36 -44, 4 -44 C 30 -60, 34 -100, 18 -136 Z" fill="{C["breast"]}"/></g>')
    wing = (f'<path d="M 22 -110 C -4 -124, -40 -120, -54 -100 C -40 -74, 0 -68, 30 -84 Z" fill="{C["wing"]}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
            f'<path d="M -36 -92 C -20 -80, 4 -78, 22 -86" stroke="{C["band"]}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M -46 -100 L -58 -92 M -40 -92 L -54 -82 M -30 -86 L -42 -74" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}"/>')
    b += f'<g transform="rotate({flap * 58 + 6 * math.sin(t * 30) * flap:.1f},22,-104)">{wing}</g>'
    head = (f'<path d="M 4 -132 C 10 -170, 28 -198, 48 -200 C 66 -200, 76 -186, 72 -170 C 68 -150, 58 -134, 54 -112 Z" fill="{C["hackle"]}" stroke="{OUT}" stroke-width="{sw:.2f}"/>'
            + "".join(f'<path d="M {14 + k * 9} {-140 - k * 10} C {18 + k * 9} {-126 - k * 6}, {22 + k * 9} {-118 - k * 4}, {26 + k * 9} {-112 - k * 2}" stroke="{C["streak"]}" stroke-width="3" fill="none" opacity="0.8"/>' for k in range(5)) +
            f'<path d="M 34 -202 q 0 -22 10 -9 q 4 -24 13 -6 q 6 -22 13 -4 q 9 -16 9 4 q -18 10 -45 15 Z" fill="{C["comb"]}" stroke="{OUT}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<ellipse cx="60" cy="-184" rx="12" ry="10" fill="#e0402e"/>')
    op = max(crow, beak if beak is not None else 0.0)
    head += (f'<g transform="rotate({-22 * op:.1f},66,-186)"><path d="M 66 -194 L 88 {-187:.1f} L 67 -182 Z" fill="#f0c040" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}" stroke-linejoin="round"/></g>'
             f'<g transform="rotate({20 * op:.1f},66,-182)"><path d="M 67 -183 L 84 -180 L 66 -176 Z" fill="#d8a020" stroke="{OUT}" stroke-width="{sw * 0.7:.2f}" stroke-linejoin="round"/></g>'
             f'<path d="M 62 -176 c -5 14, 0 30, 8 28 c 8 -2, 7 -16, 2 -28 Z" fill="{C["comb"]}" stroke="{OUT}" stroke-width="{sw * 0.8:.2f}"/>'
             + _eye(60, -190, 4.4, blink, sw))
    b += f'<g transform="rotate({-28 * crow:.1f},16,-128)">{head}</g>'
    o += f'<g transform="translate(0,{-3 * abs(math.sin(ph)) * walk:.1f})">{b}</g>'
    return _g(x, y, s, flip, f'<ellipse cx="0" cy="0" rx="70" ry="9" fill="#000" opacity="0.18"/>' + o)
