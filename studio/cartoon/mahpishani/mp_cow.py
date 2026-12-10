"""The yellow cow of Mah Pishani (the girl's mother, changed): a golden-yellow cow with her mother's amber eyes and lashes.
ycow(t, …): side view facing left, origin on the ground under the middle of the body (nose at x ~-320, tail x ~250, horn tips y ~-405);
  walk/phase (a slow walk), head_down 0..1 (graze), look 0..1 (the head turned a little towards the camera), blink, gx (her gaze),
  ear (a twitch), mouth_o (she speaks: parts 2-4), glow 0..1 (a soft golden aura: the magic), tail swishing.
cow_face(t, …): the head from the front for close-ups, origin between the eyes (ears at x ±380, horn tips y ~-430, chin y ~340);
  blink, gx/gy (gaze), sad 0..1 (the inner brows lift), tear 0..1 (a tear runs down from her left eye), mouth_o, glow."""
import math
from chars import smooth_path, OUT, fmt

HIDE, SHADE, LIGHT, BELLY = "#e9b43c", "#c4882a", "#f8d878", "#f4d48a"
MUZZLE, NOSTRIL, HOOF, HORN, HORN_TIP = "#f0c4ac", "#7a3a30", "#4a3020", "#f2e6c8", "#9a8a6a"
EYE_IRIS = "#b0701e"           # the mother's amber eyes (cast.MOTHER_EYES)


def _sw(w, lw):
    return f"{w * lw:.2f}"


def _leg(pts, widths, fill, lw, hoof=True):
    """a leg along a polyline from the body down to the hoof (pts top to bottom), with a half width at each point"""
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, len(pts) - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = widths[i]
        left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
    d = smooth_path(left, closed=False) + " L " + " L ".join(f"{fmt(x)} {fmt(y)}" for x, y in [right[-1]]) + " " + smooth_path(right[::-1], closed=False)[1:] + " Z"
    s = f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{_sw(2.6, lw)}" stroke-linejoin="round"/>'
    if hoof:
        x1, y1 = pts[-1]; w1 = widths[-1]
        s += (f'<path d="M {fmt(x1 - w1 - 2)} {fmt(y1 - 22)} L {fmt(x1 + w1 + 2)} {fmt(y1 - 22)} L {fmt(x1 + w1 + 4)} {fmt(y1)} L {fmt(x1 - w1 - 7)} {fmt(y1)} Z" '
              f'fill="{HOOF}" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}" stroke-linejoin="round"/>'
              f'<path d="M {fmt(x1 - 2)} {fmt(y1 - 20)} L {fmt(x1 - 3)} {fmt(y1)}" stroke="{OUT}" stroke-width="{_sw(1.6, lw)}"/>')
    return s


def _front_leg(x, sw, lift, fill, lw):
    """a front leg hanging from the shoulder at x: thick forearm, a knee, a slim cannon, the hoof; sw swings the lower leg"""
    return _leg([(x, -230), (x - 2, -150), (x + 0.4 * sw, -92), (x + sw, -22 - lift), (x + sw, -lift)], [30, 20, 14, 10, 10], fill, lw)


def _hind_leg(x, sw, lift, fill, lw):
    """a hind leg: a broad thigh, the hock bent back, a slim cannon forward to the hoof"""
    return _leg([(x - 10, -250), (x + 8, -170), (x + 20 + 0.3 * sw, -110), (x + 8 + sw, -40 - lift), (x + 4 + sw, -lift)], [40, 26, 13, 10, 10], fill, lw)


def ycow(t, walk=False, phase=0.0, look=0.0, blink=0.0, gx=0.0, ear=0.0, mouth_o=0.0, glow=0.0, head_down=0.0, lw=1.0, breathe=True):
    o = ""
    if glow > 0:
        o += ('<defs><filter id="cowglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter></defs>'
              f'<ellipse cx="-40" cy="-240" rx="400" ry="250" fill="#ffe090" opacity="{0.35 * glow:.2f}" filter="url(#cowglow)"/>')
    br = 3 * math.sin(t * 1.6) if breathe else 0.0
    sw = (lambda k: 22 * math.sin(phase + k * math.pi)) if walk else (lambda k: 0.0)
    lift = (lambda k: max(0.0, 10 * math.sin(phase + k * math.pi))) if walk else (lambda k: 0.0)
    far = "#b8802a"
    o += _front_leg(-100, sw(1), lift(1), far, lw) + _hind_leg(160, sw(0), lift(0), far, lw)
    # the tail, swishing, with a dark tuft
    a = 0.25 * math.sin(t * 1.3) + 0.1 * math.sin(t * 3.1)
    tx, ty = 250 + 50 * math.sin(a), -120 + 10 * math.cos(a)
    o += (f'<path d="M 222 -318 C 252 -300, {fmt(252 + 24 * math.sin(a))} -210, {fmt(tx)} {fmt(ty)}" stroke="{OUT}" stroke-width="{_sw(12, lw)}" fill="none" stroke-linecap="round"/>'
          f'<path d="M 222 -318 C 252 -300, {fmt(252 + 24 * math.sin(a))} -210, {fmt(tx)} {fmt(ty)}" stroke="{HIDE}" stroke-width="{_sw(7, lw)}" fill="none" stroke-linecap="round"/>'
          f'<path d="M {fmt(tx - 12)} {fmt(ty - 6)} C {fmt(tx - 18)} {fmt(ty + 24)}, {fmt(tx + 4)} {fmt(ty + 44)}, {fmt(tx + 6)} {fmt(ty + 50)} '
          f'C {fmt(tx + 16)} {fmt(ty + 30)}, {fmt(tx + 16)} {fmt(ty + 6)}, {fmt(tx + 10)} {fmt(ty - 8)} Z" fill="#8a5a22" stroke="{OUT}" stroke-width="{_sw(2, lw)}"/>')
    # near legs (their tops go under the body)
    o += _front_leg(-130, sw(0), lift(0), HIDE, lw) + _hind_leg(130, sw(1), lift(1), HIDE, lw)
    # the body: withers and hip bones above, a dip in the back, a deep chest, a round belly
    body = smooth_path([(206, -326 + br * 0.3), (150, -350), (60, -334 + br * 0.3), (-60, -346), (-118, -362 + br * 0.4), (-170, -340),
                        (-196, -282), (-186, -222), (-140, -186), (-40, -168 - br * 0.5), (80, -170 - br * 0.4), (160, -194), (214, -236), (232, -290)])
    o += f'<path d="{body}" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(3, lw)}"/>'
    o += (f'<path d="M -150 -194 C -60 -172, 80 -174, 166 -200 C 110 -210, -60 -212, -150 -204 Z" fill="{BELLY}" opacity="0.8"/>'
          f'<path d="M -110 -350 C -50 -338, 60 -326, 190 -334" stroke="{LIGHT}" stroke-width="{_sw(10, lw)}" fill="none" opacity="0.7" stroke-linecap="round"/>'
          f'<path d="M 150 -330 C 176 -290, 184 -240, 170 -206" stroke="{SHADE}" stroke-width="{_sw(7, lw)}" fill="none" opacity="0.55"/>'
          f'<path d="M -150 -320 C -126 -280, -128 -236, -146 -206" stroke="{SHADE}" stroke-width="{_sw(6, lw)}" fill="none" opacity="0.5"/>'
          f'<path d="M 140 -348 c 8 -6, 20 -6, 26 2" stroke="{SHADE}" stroke-width="{_sw(4, lw)}" fill="none" opacity="0.6"/>')
    # the neck (with a soft dewlap) and the head, lowered by head_down
    hd = head_down
    hx, hy = -6 * look, 70 * hd
    neck = smooth_path([(-100, -352), (-170, -374), (-226 + hx, -380 + hy), (-252 + hx, -330 + hy), (-268 + hx, -270 + hy), (-232, -238),
                        (-194, -224), (-168, -236), (-150, -280)])
    o += f'<path d="{neck}" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(3, lw)}"/>'
    o += f'<path d="M -236 -246 C -220 -226, -198 -212, -180 -214" stroke="{SHADE}" stroke-width="{_sw(5, lw)}" fill="none" opacity="0.6"/>'
    g = f'<g transform="translate({fmt(hx)},{fmt(hy)}) rotate({fmt(-16 * hd)},-236,-330)">'
    ea = 6 * ear * math.sin(t * 18) + 3 * math.sin(t * 0.9)
    # far ear and far horn
    g += (f'<g transform="rotate({fmt(ea)},-226,-362)"><path d="M -226 -362 C -200 -392, -164 -394, -148 -380 C -168 -362, -198 -352, -226 -352 Z" fill="{SHADE}" stroke="{OUT}" stroke-width="{_sw(2.2, lw)}"/></g>'
          f'<path d="M -236 -384 C -226 -414, -206 -428, -194 -436 C -206 -420, -214 -400, -220 -380 Z" fill="#d8ccae" stroke="{OUT}" stroke-width="{_sw(2, lw)}"/>')
    # the head: a long gentle face, the pink muzzle at the front
    head = smooth_path([(-222, -372), (-252, -392), (-290, -380), (-322, -338), (-346, -296), (-350, -262), (-330, -240), (-296, -240),
                        (-262, -256), (-236, -292), (-220, -334)])
    g += f'<path d="{head}" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(3, lw)}"/>'
    g += (f'<path d="M -292 -378 C -316 -350, -330 -322, -338 -298" stroke="{LIGHT}" stroke-width="{_sw(9, lw)}" fill="none" opacity="0.7" stroke-linecap="round"/>'
          f'<path d="M -236 -300 C -230 -330, -228 -350, -232 -366" stroke="{SHADE}" stroke-width="{_sw(7, lw)}" fill="none" opacity="0.45"/>')
    mo = 12 * mouth_o
    g += (f'<path d="M -330 -322 C -356 -306, -362 -262, -340 -242 C -322 -230, -294 -234, -286 -250 C -296 -272, -306 -306, -330 -322 Z" '
          f'fill="{MUZZLE}" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}"/>'
          f'<ellipse cx="-344" cy="-282" rx="6" ry="10" transform="rotate(-24,-344,-282)" fill="{NOSTRIL}"/>'
          f'<path d="M -336 -248 C -324 {fmt(-246 + mo)}, -306 {fmt(-246 + mo)}, -294 -252" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}" fill="{"#5a2a22" if mouth_o > 0.05 else "none"}"/>')
    # the eye: big and gentle, amber, with a woman's lashes (her mother's eyes)
    ex, ey = -284, -336
    bl = min(1.0, blink)
    if bl > 0.86:
        g += (f'<path d="M {ex - 19} {ey + 1} C {ex - 8} {ey + 11}, {ex + 9} {ey + 11}, {ex + 19} {ey}" stroke="{OUT}" stroke-width="{_sw(3.6, lw)}" fill="none" stroke-linecap="round"/>'
              f'<path d="M {ex - 16} {ey + 5} l -9 7 M {ex - 7} {ey + 8} l -5 9" stroke="{OUT}" stroke-width="{_sw(2.3, lw)}" stroke-linecap="round"/>')
    else:
        op = 1 - bl
        top = ey - 15 * op
        al = (f"M {ex - 20} {ey + 2} C {ex - 12} {fmt(top)}, {ex + 9} {fmt(top - 1)}, {ex + 20} {ey - 1} C {ex + 10} {fmt(ey + 11 * op)}, {ex - 10} {fmt(ey + 11 * op)}, {ex - 20} {ey + 2} Z")
        ix = ex + gx * 6 - 3
        g += (f'<clipPath id="cowey"><path d="{al}"/></clipPath><path d="{al}" fill="#f6eee2"/>'
              f'<g clip-path="url(#cowey)"><circle cx="{fmt(ix)}" cy="{ey}" r="12.5" fill="{EYE_IRIS}"/><circle cx="{fmt(ix)}" cy="{ey}" r="7" fill="#1a0c06"/>'
              f'<circle cx="{fmt(ix + 3.5)}" cy="{ey - 4}" r="3" fill="#fff"/></g>'
              f'<path d="M {ex - 21} {ey + 3} C {ex - 12} {fmt(top - 1)}, {ex + 9} {fmt(top - 2)}, {ex + 21} {ey - 2}" stroke="{OUT}" stroke-width="{_sw(3.6, lw)}" fill="none" stroke-linecap="round"/>'
              f'<path d="M {ex - 20} {ey + 1} l -10 -5 M {ex - 15} {fmt(top + 3)} l -7 -9 M {ex - 6} {fmt(top)} l -3 -10" stroke="{OUT}" stroke-width="{_sw(2.3, lw)}" stroke-linecap="round"/>')
    # the near ear, the near horn, a curl of hair on the poll
    g += (f'<g transform="rotate({fmt(-ea)},-228,-354)"><path d="M -228 -354 C -204 -386, -160 -392, -140 -380 C -158 -356, -194 -342, -228 -344 Z" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}"/>'
          f'<path d="M -214 -356 C -192 -374, -168 -380, -154 -378 C -172 -362, -194 -354, -214 -352 Z" fill="#e8a890"/></g>'
          f'<path d="M -246 -386 C -248 -418, -262 -438, -278 -446 C -274 -428, -268 -408, -262 -384 Z" fill="{HORN}" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}"/>'
          f'<path d="M -274 -440 C -274 -434, -272 -428, -270 -424" stroke="{HORN_TIP}" stroke-width="{_sw(4, lw)}" fill="none"/>'
          f'<path d="M -258 -392 c -10 -12, 4 -22, 12 -12 c 6 8, -6 14, -10 6" stroke="#b8822a" stroke-width="{_sw(4, lw)}" fill="none" stroke-linecap="round"/>')
    o += g + "</g>"
    return o


def cow_face(t, blink=0.0, gx=0.0, gy=0.0, sad=0.0, tear=0.0, mouth_o=0.0, glow=0.0, lw=1.0, breathe=True):
    """the cow's head from the front, origin between the eyes"""
    o = ""
    if glow > 0:
        o += ('<defs><filter id="facglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter></defs>'
              f'<ellipse cx="0" cy="-20" rx="460" ry="420" fill="#ffe090" opacity="{0.35 * glow:.2f}" filter="url(#facglow)"/>')
    by = 4 * math.sin(t * 1.6) if breathe else 0.0
    ea = 4 * math.sin(t * 0.8) + 2 * math.sin(t * 2.3)
    # ears out to the sides
    for sd in (-1, 1):
        o += (f'<g transform="rotate({fmt(sd * ea)},{sd * 190},-150)">'
              f'<path d="M {sd * 190} -180 C {sd * 260} -220, {sd * 350} -200, {sd * 392} -130 C {sd * 340} -100, {sd * 260} -96, {sd * 190} -110 Z" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(3.4, lw)}"/>'
              f'<path d="M {sd * 210} -166 C {sd * 270} -192, {sd * 330} -178, {sd * 360} -136 C {sd * 320} -118, {sd * 260} -114, {sd * 210} -124 Z" fill="#e8a890"/></g>')
    # horns
    for sd in (-1, 1):
        o += (f'<path d="M {sd * 100} -282 C {sd * 140} -330, {sd * 200} -360, {sd * 236} -430 C {sd * 214} -360, {sd * 170} -300, {sd * 150} -262 Z" '
              f'fill="{HORN}" stroke="{OUT}" stroke-width="{_sw(3.2, lw)}"/>'
              f'<path d="M {sd * 228} -414 C {sd * 222} -400, {sd * 214} -388, {sd * 206} -376" stroke="{HORN_TIP}" stroke-width="{_sw(7, lw)}" fill="none"/>')
    head = ("M -150 -310 C -60 -342, 60 -342, 150 -310 C 214 -262, 222 -120, 204 -20 C 192 80, 178 170, 172 232 C 160 304, 92 342, 0 342 "
            "C -92 342, -160 304, -172 232 C -178 170, -192 80, -204 -20 C -222 -120, -214 -262, -150 -310 Z")
    o += f'<path d="{head}" fill="{HIDE}" stroke="{OUT}" stroke-width="{_sw(3.6, lw)}"/>'
    o += (f'<path d="{head}" fill="url(#cfshade)" opacity="0.9"/>'
          f'<defs><linearGradient id="cfshade" x1="-220" y1="0" x2="220" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{SHADE}" stop-opacity="0.7"/>'
          f'<stop offset="0.3" stop-color="{SHADE}" stop-opacity="0"/><stop offset="0.8" stop-color="{LIGHT}" stop-opacity="0"/><stop offset="1" stop-color="{LIGHT}" stop-opacity="0.5"/></linearGradient></defs>')
    # a pale blaze down the forehead, a curly tuft between the horns
    o += f'<path d="M -50 -300 C -40 -200, -50 -120, -30 -60 C -10 -40, 10 -40, 30 -60 C 50 -120, 40 -200, 50 -300 Z" fill="{LIGHT}" opacity="0.75"/>'
    for k in range(5):
        cx = -60 + k * 30; cy = -318 + 6 * abs(k - 2)
        o += f'<path d="M {cx} {cy} c -14 -16, 8 -30, 18 -16 c 8 12, -8 20, -12 10" stroke="#b8822a" stroke-width="{_sw(6, lw)}" fill="none" stroke-linecap="round"/>'
    # the eyes: big gentle amber eyes with lashes (her mother's eyes); brows lift inward when she is sad
    for sd in (-1, 1):
        ex, ey = sd * 112, -40
        ridge_in = 14 * sad
        o += (f'<path d="M {ex - sd * 58} {ey - 44 + (ridge_in if sd < 0 else 0) * 0} C {ex - sd * 20} {ey - 66 - (ridge_in * 0.5)}, {ex + sd * 30} {ey - 64}, {ex + sd * 62} {ey - 34}" '
              f'stroke="{SHADE}" stroke-width="{_sw(9, lw)}" fill="none" stroke-linecap="round" opacity="0.8" '
              f'transform="rotate({fmt(-sd * 8 * sad)},{ex},{ey - 50})"/>')
        bl = min(1.0, blink)
        if bl > 0.86:
            o += (f'<path d="M {ex - 50} {ey + 2} C {ex - 20} {ey + 26}, {ex + 20} {ey + 26}, {ex + 50} {ey}" stroke="{OUT}" stroke-width="{_sw(6, lw)}" fill="none" stroke-linecap="round"/>'
                  + "".join(f'<path d="M {ex + sd * k} {ey + 14 + abs(k) * -0.12:.1f} l {sd * 10 + k * 0.15:.1f} 18" stroke="{OUT}" stroke-width="{_sw(3.2, lw)}" stroke-linecap="round"/>'
                            for k in (8, 24, 40)))
            continue
        op = 1 - bl
        top = ey - 38 * op
        al = (f"M {ex - 54} {ey + 4} C {ex - 30} {fmt(top)}, {ex + 30} {fmt(top - 2)}, {ex + 54} {ey} "
              f"C {ex + 30} {fmt(ey + 30 * op)}, {ex - 30} {fmt(ey + 30 * op)}, {ex - 54} {ey + 4} Z")
        cid = f"cfe{sd + 1}"
        ix, iy = ex + gx * 16, ey + 2 + gy * 8
        o += (f'<clipPath id="{cid}"><path d="{al}"/></clipPath><path d="{al}" fill="#f8f0e6"/>'
              f'<g clip-path="url(#{cid})">'
              f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="31" fill="{EYE_IRIS}"/>'
              f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="31" fill="none" stroke="#7a4410" stroke-width="{_sw(4, lw)}"/>'
              f'<path d="M {fmt(ix - 18)} {fmt(iy + 10)} C {fmt(ix - 6)} {fmt(iy + 22)}, {fmt(ix + 12)} {fmt(iy + 20)}, {fmt(ix + 20)} {fmt(iy + 8)}" stroke="#e8a850" stroke-width="{_sw(5, lw)}" fill="none" opacity="0.8"/>'
              f'<circle cx="{fmt(ix)}" cy="{fmt(iy)}" r="17" fill="#160a04"/>'
              f'<circle cx="{fmt(ix + 9)}" cy="{fmt(iy - 10)}" r="7.5" fill="#fff"/><circle cx="{fmt(ix - 10)}" cy="{fmt(iy + 8)}" r="3.2" fill="#fff" opacity="0.8"/>'
              f'<path d="M {ex - 60} {ey - 50} L {ex + 60} {ey - 50} L {ex + 60} {fmt(top + 12)} L {ex - 60} {fmt(top + 12)} Z" fill="#000" opacity="0.16"/>'
              f'</g>'
              f'<path d="M {ex - 56} {ey + 5} C {ex - 30} {fmt(top - 3)}, {ex + 30} {fmt(top - 5)}, {ex + 57} {ey - 1}" stroke="{OUT}" stroke-width="{_sw(7, lw)}" fill="none" stroke-linecap="round"/>'
              f'<path d="M {ex - 44} {fmt(ey + 22 * op + 6)} C {ex - 16} {fmt(ey + 30 * op + 10)}, {ex + 16} {fmt(ey + 30 * op + 10)}, {ex + 44} {fmt(ey + 22 * op + 4)}" stroke="{SHADE}" stroke-width="{_sw(4, lw)}" fill="none" stroke-linecap="round"/>')
        # lashes on the outer half of the upper lid
        for k, (u, L) in enumerate(((0.55, 18), (0.72, 22), (0.88, 20), (1.0, 16))):
            lx = ex + sd * 54 * u; ly = ey - (38 * op) * (1 - u * u) * 0.95 - 2
            ang = -70 + 50 * u
            o += (f'<path d="M {fmt(lx)} {fmt(ly)} l {fmt(sd * L * math.cos(math.radians(ang)))} {fmt(L * math.sin(math.radians(ang)))}" '
                  f'stroke="{OUT}" stroke-width="{_sw(3.4, lw)}" stroke-linecap="round"/>')
    # the muzzle: a wide pink nose with two nostrils, the mouth below
    mo = 18 * mouth_o
    o += (f'<path d="M -150 196 C -160 150, -100 128, 0 128 C 100 128, 160 150, 150 196 C 150 262, 90 296, 0 298 C -90 296, -150 262, -150 196 Z" '
          f'fill="{MUZZLE}" stroke="{OUT}" stroke-width="{_sw(3.4, lw)}"/>'
          f'<path d="M -110 160 C -60 146, 60 146, 110 160" stroke="#fff0e6" stroke-width="{_sw(8, lw)}" fill="none" opacity="0.6" stroke-linecap="round"/>')
    for sd in (-1, 1):
        o += (f'<path d="M {sd * 46} 210 C {sd * 60} {fmt(186 - by)}, {sd * 104} 192, {sd * 100} 222 C {sd * 96} 240, {sd * 60} 238, {sd * 46} 210 Z" fill="{NOSTRIL}" stroke="{OUT}" stroke-width="{_sw(2.4, lw)}"/>')
    o += (f'<path d="M -70 {fmt(300 + 2)} C -30 {fmt(312 + mo)}, 30 {fmt(312 + mo)}, 70 302" stroke="{OUT}" stroke-width="{_sw(4, lw)}" fill="{"#5a2a22" if mouth_o > 0.05 else "none"}"/>')
    # a tear rolling down from her left eye (the viewer's right)
    if tear > 0:
        u = min(1.0, tear)
        tx, ty = 70 + 16 * u, -8 + 170 * u
        o += (f'<path d="M 78 -6 C 80 {fmt(40 * u)}, {fmt(tx - 4)} {fmt(ty - 30)}, {fmt(tx)} {fmt(ty - 8)}" stroke="#d6f0ff" stroke-width="{_sw(6, lw)}" fill="none" opacity="{0.55 * min(1, u * 3):.2f}" stroke-linecap="round"/>'
              f'<path d="M {fmt(tx)} {fmt(ty - 18)} C {fmt(tx - 9)} {fmt(ty - 2)}, {fmt(tx - 9)} {fmt(ty + 9)}, {fmt(tx)} {fmt(ty + 10)} C {fmt(tx + 9)} {fmt(ty + 9)}, {fmt(tx + 9)} {fmt(ty - 2)}, {fmt(tx)} {fmt(ty - 18)} Z" '
              f'fill="#e8f6ff" stroke="#8ab0c8" stroke-width="{_sw(1.6, lw)}" opacity="{min(1, u * 4):.2f}"/>')
    return o
