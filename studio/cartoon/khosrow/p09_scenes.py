"""Part 9 · The Snowy Night — 2D cartoon. Timing matches khosrow/p09_audio.py
(scene starts s1 0, s2 6.4, s3 11.0, s4 63.6, s5 103.2, s6 123.4; end card 134.6; total 139.8).
New here: the gate of Shirin's palace on a snowy night (kbg.snow_gate, its doors closing: kbg._gate_doors; the parapet in front of the roof:
kbg.snow_parapet) and the roof close (kbg.snow_roof + kbg.roof_parapet with a lantern), Shirin's pavilion in Khosrow's camp glowing in the
snow (kbg.shirin_tent, her shadow on its silk: tent_shadow + p06's lady_profile), the musicians Barbad (the lute) and Nakisa (the chang, an
angular harp: chang), the wedding (lbg.wedding), Shirin's counsel in the throne hall, and Khosrow's son Shiruyeh in the shadows (cast
SHIRUYEH). The quarrel is all words: nobody is hurt; the romance stays modest."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Snow, Embers, svg_render
from chars import pose, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, rider, Glow, back_heads, fire_svg
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, seated, silhouettes, SoftLight, birds
from p02_scenes import kbgc, shadow, shirin_close, KHOSROW_HORSE, KHOSROW_FAR, mounted2, on_shabdiz, NIGHTT
from p04_scenes import rider_close, khosrow_close, khosrow_on_throne, hall_night, hall_night_blur, HALLN, HALL_KING, HALLDAY, SUNBEAM
from p06_scenes import lady_profile
from p07_scenes import khosrow_seated_close, THRONE
from p08_scenes import palace_snow, tears
import p09_audio as AU


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- light
GATEL = dict(point=(540, 960, 1000, 0.62, 1.05, (1.0, 0.66, 0.36)), rim_point=(540, 5), rim_col=(1.0, 0.74, 0.44), rim_str=0.7,
             ambient=(0.7, 0.74, 0.94))                                     # the gate's lanterns on a snowy night
ROOFL = dict(point=(kbg.ROOF_LAMP[0], kbg.ROOF_LAMP[1], 1000, 0.62, 1.1, (1.0, 0.62, 0.32)), rim_point=(kbg.ROOF_LAMP[0], 6),
             rim_col=(1.0, 0.7, 0.4), rim_str=0.8, ambient=(0.72, 0.75, 0.95))   # the lantern on the parapet
SNOWRIDE = dict(rim=(0, -3), rim_col=(0.7, 0.8, 1.0), ambient=(0.62, 0.68, 0.9))
BRAZL = dict(point=(kbg.BRAZIER[0], kbg.BRAZIER[1] - 40, 1000, 0.58, 1.12, (1.0, 0.6, 0.3)), rim_point=(kbg.BRAZIER[0], 6),
             rim_col=(1.0, 0.68, 0.36), rim_str=0.8, ambient=(0.8, 0.78, 0.92))  # by Shirin's tent: the brazier at the right
WEDL = dict(ambient=(0.84, 0.76, 0.8), rim=(-5, -2), rim_col=(1.0, 0.68, 0.38), rim_str=0.9, ramp=(0, W, 1.04, 0.92))
DARKL = dict(ambient=(0.42, 0.42, 0.56), rim=(6, -2), rim_col=(1.0, 0.66, 0.36), rim_str=1.0)   # Shiruyeh in the dark, a lamp at the right


def snow(n=500, seed=0, wind=-160, fall=(180, 420), size=(1.3, 4.2), alpha=(110, 230)):
    return Snow(n, seed, wind, fall, size, alpha)


# ---------------------------------------------------------------- backgrounds of this part (cached)
def gate_bg(blur=0, doors=True):
    return kbgc("snow_gate" + ("" if doors else "_open"), lambda: kbg.snow_gate(doors), blur)


def parapet():
    return kbgc("snow_parapet", kbg.snow_parapet)


def roof_bg(blur=0):
    return kbgc("snow_roof", kbg.snow_roof, blur)


def roof_fg():
    return kbgc("roof_parapet", kbg.roof_parapet)


def tent_bg(door_open=False, blur=0):
    return kbgc("shirin_tent" + ("_open" if door_open else ""), lambda: kbg.shirin_tent(door_open), blur)


def rich_night(blur=0):
    return kbgc("rich_tent_night", lambda: lbg.rich_tent("night"), blur)


def wedding_bg(blur=0):
    return kbgc("wedding", lbg.wedding, blur)


def hall_day(blur=0):
    return kbgc("palace_hall", zbg.palace_hall, blur)


def hall_close_bg():
    return kbgc("palace_hall_close", zbg.palace_hall_close)


# ---------------------------------------------------------------- people at the gate
SH_ROOF = (540, kbg.ROOF_FEET, 0.22)          # Shirin on the roof behind the parapet in the gate wide (feet x, y, scale)
KH_GATE = (500, 1350, 0.74)                   # Khosrow on his white horse before the gate (horse x, feet y, horse scale)
SH_CLOSE = (540, 930, 1.0)                    # Shirin close on the roof (neck x, y, scale) behind roof_parapet()


def khosrow_horse(t, x, y, s, q, gait="stand", flip=False, seed=0):
    return mounted2(KHOSROW_KING, q, t, x, y, s, gait=gait, seed=seed, flip=flip, far_col=KHOSROW_FAR, **KHOSROW_HORSE)


def shirin_roof(t, seed, x=None, walk=False, lantern=True, **kw):
    """Shirin on the roof in the gate wide, a lantern held up in her right hand"""
    sx, sy, ss = SH_ROOF
    base = dict(turn=0.0, gx=0.0, gy=0.6, brow=0.4, furrow=0.0, smile=0.0, armR="hold_lantern" if lantern else "relaxed",
                propR="lantern" if lantern else None, armL="relaxed", wind=0.5, legs="walk" if walk else "stand", phase=t * 4.0,
                blink=blink_at(t, seed), breathe=math.sin(t * 2))
    base.update(kw)
    return at_feet(SHIRIN, P(**base), t, sx if x is None else x, sy, ss)


def shirin_on_roof_close(t, lines, seed, **kw):
    """Shirin close on the roof, looking down at Khosrow (her chest hidden by the parapet)"""
    base = dict(turn=-0.12, gx=-0.3, gy=0.55, smile=0.0, brow=0.4, furrow=0.0, armL="relaxed", armR="relaxed", wind=0.6, nod=6)
    base.update(kw)
    x, y, s = SH_CLOSE
    return at_neck(SHIRIN, tp(list(lines), t, seed, **base), t, x, y, s)


def khosrow_below(t, lines, seed, **kw):
    """Khosrow close on his horse before the gate, looking up at the roof"""
    base = dict(turn=0.3, gx=0.45, gy=-0.75, nod=-8, brow=0.6, furrow=0.3, smile=0.0, wind=0.9, x=420, neck_y=960)
    base.update(kw)
    return rider_close(KHOSROW_KING, t, lines, seed, horse_kw=dict(far_col=KHOSROW_FAR, **KHOSROW_HORSE), **base)


def roof_close_shot(dur, lines, seed, fade_in=0.0, fade_out=0.0, extra=None, **kw):
    """Shirin close on the roof in the snow: the lantern on the parapet beside her"""
    lx, ly = kbg.ROOF_LAMP

    def mid(t):
        o = shirin_on_roof_close(t, lines, seed, **kw)
        if extra:
            o += extra(t)
        return o
    return Shot(dur, roof_bg(), mid, fg=roof_fg(), cam=cam_push(1.0, 1.05, 540, 900, dur), light=ROOFL, grade="night", bloom=0.6,
                fade_in=fade_in, fade_out=fade_out,
                fx=[snow(380, seed + 7, -120, (160, 360)), Glow(lambda t: (lx, ly), 170, (255, 196, 120), 0.45)])


def below_shot(dur, lines, seed, fade_in=0.0, fade_out=0.0, **kw):
    """Khosrow close on his horse before the gate (the gate blurred behind him), the snow falling"""
    return Shot(dur, gate_bg(10), lambda t: khosrow_below(t, lines, seed, **kw), cam=cam_push(1.0, 1.05, 540, 900, dur), bg_par=0.5,
                light=GATEL, grade="night", bloom=0.6, fade_in=fade_in, fade_out=fade_out, fx=[snow(420, seed + 3, -150, (180, 420))])


def gate_wide(dur, mid, seed, cam=None, fade_in=0.0, fade_out=0.0, fx=()):
    """the gate wide: the roof with its parapet in front (fg), the snow"""
    return Shot(dur, gate_bg(), mid, fg=parapet(), cam=cam or cam_push(1.0, 1.04, 540, 1000, dur), light=GATEL, grade="night", bloom=0.6,
                fade_in=fade_in, fade_out=fade_out,
                fx=[snow(520, seed, -170, (190, 440))] + [Glow(lambda t, p=p: p, 120, (255, 196, 120), 0.45) for p in kbg.GATE_LAMPS] + list(fx))


# ================================================================ S1 the hook (0-6.4): "No gate is closed to me!" — "This gate is."
def s1():
    LA = L(0.0, "p9s3j")
    A = below_shot(AU.HOOK_B, LA, 11, fade_in=0.3, brow=-0.6, furrow=1.4, gy=-0.8, smile=0.0, armL=("ik", 470, -370))
    LB = L(AU.HOOK_B, "p9s3k")
    B = roof_close_shot(AU.S["s2"] - AU.HOOK_B, LB, 12, fade_out=0.6, brow=0.2, furrow=0.5, gy=0.6, smile=0.0)
    return [A, B]


# ================================================================ S2 title (6.4-11.0): Shirin's palace in the snow
def s2():
    ps = palace_snow()
    return [Shot(4.6, ps, None, cam=cam_push(1.0, 1.06, 680, 1000, 4.6), grade="night", bloom=0.6, fade_in=0.4, fade_out=0.5,
                 fx=[snow(500, 21, -140, (160, 360)), Glow(lambda t: (680, 990), 200, (255, 190, 110), 0.4)])]


# ================================================================ S3 the gate in the snow (11.0-63.6)
def s3():
    ps = palace_snow()
    # A1: the palace in the snow, a rider on a white horse coming (narration: "Shirin saw Khosrow riding through the snow…")
    durA1 = AU.CLOSE - AU.ARRIVE

    camA1 = cam_push(1.3, 1.34, 600, 1900, durA1)        # lifts the road before the palace above the subtitles

    def midA1(t):
        u = t / durA1
        q = P(turn=0.45, gx=0.8, gy=0.0, brow=0.5, furrow=0.4, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 31))
        return khosrow_horse(t, lerp(250, 400, u), lerp(1170, 1140, u), 0.3, q, gait="walk", seed=1)
    A1 = Shot(durA1, ps, midA1, cam=camA1, bg_par=1.0, light=SNOWRIDE, grade="night", bloom=0.6, fade_in=0.4,
              fx=[snow(500, 31, -140, (160, 360)), Glow(lambda t: cam_xy(camA1, t, 680, 990), 220, (255, 190, 110), 0.4)])

    # A2: the gate close: the doors swing shut, the warm light inside narrows and goes ("…and she closed her gate.")
    durA2 = AU.CALL - AU.CLOSE
    shut = AU.SHUT - AU.CLOSE
    k = lambda t: ease(min(1.0, max(0.0, (t - 0.35) / (shut - 0.35))) ** 1.3)
    camA2 = cam_push(1.22, 1.28, 540, 1080, durA2)
    x0, x1, top, foot = kbg.GATE_OPEN

    def midA2(t):
        return kbg._gate_doors(max(0.04, k(t)))
    A2 = Shot(durA2, gate_bg(doors=False), midA2, cam=camA2, bg_par=1.0, light=dict(ambient=(0.92, 0.88, 0.9), rim=(0, 0)), grade="night", bloom=0.7,
              fx=[snow(420, 32, -150, (180, 400)),
                  SoftLight(lambda t: cam_xy(camA2, t, 540, 1080), 260, lambda t: 0.8 * (1 - k(t)), col=(255, 200, 130), a=0.5)]
              + [Glow(lambda t, p=p: cam_xy(camA2, t, *p), 120, (255, 196, 120), 0.45) for p in kbg.GATE_LAMPS])

    # B: the gate wide: Khosrow rides up to the shut gate and calls up: "Shirin! It's me, Khosrow! Open the gate!"
    LB = L(AU.CALL, "p9s3b")
    durB = AU.ROOF - AU.CALL
    kx, ky, ks = KH_GATE
    arrive = 1.6

    def midB(t):
        u = ease(min(1.0, t / arrive))
        x = lerp(-260, kx, u)
        q = tp(LB, t, 33, turn=0.35, gx=lerp(0.8, 0.3, ease((t - 1.2) / 0.5)), gy=lerp(0.0, -0.8, ease((t - 1.2) / 0.5)), nod=-8 * ease((t - 1.2) / 0.5),
               brow=0.7, furrow=0.2, armL="forward", armR="forward" if t < 1.8 else ("ik", -150, -260, "auto"), openR=t >= 1.8, wind=1.0)
        return khosrow_horse(t, x, ky, ks, q, gait="walk" if t < arrive else "stand", seed=2)
    B = gate_wide(durB, midB, 34, cam=cam_push(1.0, 1.03, 540, 1000, durB))

    # C1: Shirin comes to the parapet with a lantern; Khosrow below looks up (wide)
    durC1 = AU.WHY - AU.ROOF

    def midC1(t):
        u = ease(min(1.0, t / 1.1))
        o = shirin_roof(t, 35, x=lerp(760, SH_ROOF[0], u), walk=t < 1.1, gx=lerp(-0.6, 0.0, u), gy=lerp(0.0, 0.6, u), turn=lerp(-0.4, 0.0, u))
        q = P(turn=0.3, gx=0.3, gy=-0.8, nod=-8, brow=0.8, furrow=0.0, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 36))
        return o + khosrow_horse(t, kx, ky, ks, q, seed=2)
    C1 = gate_wide(durC1, midC1, 37, cam=cam_push(1.02, 1.05, 540, 640, durC1))

    # C2: Shirin close: "Why now, Khosrow? Why tonight?"
    C2 = roof_close_shot(AU.COLD - AU.WHY, L(AU.WHY, "p9s3c"), 38, brow=0.6, furrow=-0.1, gy=0.55, sad=0.25)

    # D: Khosrow close: "It's cold, and the snow is deep. Let me in."
    D = below_shot(AU.BLAME - AU.COLD, L(AU.COLD, "p9s3d"), 39, brow=0.9, furrow=-0.3, sad=0.3, gy=-0.8, smile=0.1, armL=("ik", 440, -170, "down"),
                   openL=True)

    # E: Shirin close: "You married Maryam… and then you found Shakar, in Isfahan." "And now you remember Shirin?"
    LE = L(AU.BLAME, "p9s3e", "p9s3f")
    E = roof_close_shot(AU.LOVE - AU.BLAME, LE, 40, brow=0.5, furrow=0.6, gy=0.5, sad=0.2)

    # F: Khosrow close: "I never stopped loving you, Shirin."
    F = below_shot(AU.THIEF - AU.LOVE, L(AU.LOVE, "p9s3g"), 41, brow=1.0, furrow=-0.5, sad=0.4, gy=-0.85, smile=0.15, armR="chest")

    # G: Shirin close: "Then don't come to me in secret, like a thief." "Come as a husband… in the light of day."
    LG = L(AU.THIEF, "p9s3h", "p9s3i")
    G = roof_close_shot(AU.KING - AU.THIEF, LG, 42, brow=0.3, furrow=0.4, gy=0.55, sad=0.15)

    # H: Khosrow close, angry: "I am the king! No gate is closed to me!"
    H = below_shot(AU.THIS - AU.KING, L(AU.KING, "p9s3j"), 43, brow=-0.6, furrow=1.4, gy=-0.8, smile=0.0, armL=("ik", 470, -370))

    # I: Shirin close, calm: "This gate is."
    I = roof_close_shot(AU.PRIDE - AU.THIS, L(AU.THIS, "p9s3k"), 44, brow=0.2, furrow=0.5, gy=0.6, smile=0.0)

    # J: Khosrow close, hurt and proud: "Then keep your gate… and your pride!"; he pulls his horse round
    LJ = L(AU.PRIDE, "p9s3l")
    durJ = AU.AWAY - AU.PRIDE
    J = Shot(durJ, gate_bg(10), lambda t: khosrow_below(t, LJ, 45, brow=-0.4, furrow=1.2, smile=0.0, gy=lerp(-0.6, 0.0, ease((t - 2.2) / 0.4)),
                                                      gx=lerp(0.45, -0.8, ease((t - 2.2) / 0.4)), turn=lerp(0.3, -0.3, ease((t - 2.2) / 0.4))),
             cam=cam_push(1.0, 1.05, 540, 900, durJ), bg_par=0.5, light=GATEL, grade="night", bloom=0.6, fade_out=0.25,
             fx=[snow(420, 48, -150, (180, 420))])

    # K1: the gate wide: he gallops off into the storm; Shirin on the roof watches him go (narration: "Khosrow rode away in anger…")
    durK1 = AU.CRY - AU.AWAY

    def midK1(t):
        q = P(turn=-0.45, gx=-0.8, gy=0.0, brow=-0.3, furrow=1.0, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 46))
        x = kx - 30 - 520 * ease(t / durK1) ** 1.2
        o = shirin_roof(t, 47, gx=lerp(0.0, -0.8, ease(t / 0.8)), gy=0.7, sad=0.6, brow=0.9, furrow=-0.4)
        return o + khosrow_horse(t, x, ky, ks, q, gait="gallop", flip=True, seed=3)
    K1 = gate_wide(durK1, midK1, 48, cam=cam_push(1.0, 1.03, 540, 1000, durK1))

    # K2: Shirin close behind the parapet, in tears ("…and Shirin cried until morning.")
    durK2 = AU.S["s4"] - AU.CRY

    def cry_extra(t):
        q = tp([], t, 49, turn=-0.12, gx=-0.5, gy=0.7, sad=1.0, brow=1.0, furrow=-0.7, smile=0.0, armL="relaxed", armR="relaxed", wind=0.6, nod=10)
        x, y, s = SH_CLOSE
        return tears(SHIRIN, q, x, y, s * SHIRIN["bs"], t, 0.4)
    K2 = roof_close_shot(durK2, [], 49, fade_out=1.0, extra=cry_extra, gx=-0.5, gy=0.7, sad=1.0, brow=1.0, furrow=-0.7, nod=10)
    return [A1, A2, B, C1, C2, D, E, F, G, H, I, J, K1, K2]




# ---------------------------------------------------------------- the musicians
CHANG_BOX = ((220, 510), (170, 230), (270, -110), (390, -280))   # the chang's soundbox: a Bezier from the lap (body coords of the player)
CHANG_NECK = ((220, 510), (540, 450))                           # its string arm, forward along the knees


def _bez(p, u):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
    return a * x0 + b * x1 + c * x2 + d * x3, a * y0 + b * y1 + c * y2 + d * y3


def chang(x, yneck, s, t, bs=1.0, flip=False, hand=None):
    """Nakisa's chang (an angular harp) on the lap of a seated player whose neck is at (x, yneck), scale s (as at_neck): a curved
    soundbox of red-brown wood with gold rims rising from the knees, the string arm along the knees, eleven strings between them (the
    one under the hand trembles). Draw it before the player, so that his hands come over the strings."""
    k = s * bs
    sx = -1 if flip else 1
    X = lambda bx: x + sx * k * bx
    Y = lambda by: yneck + k * by
    n = 26
    pts = [_bez(CHANG_BOX, i / n) for i in range(n + 1)]
    left, right = [], []
    for i, (bx, by) in enumerate(pts):
        j = min(n, i + 1); jj = max(0, i - 1)
        tx, ty = pts[j][0] - pts[jj][0], pts[j][1] - pts[jj][1]
        L_ = math.hypot(tx, ty) or 1
        nx, ny = -ty / L_, tx / L_
        w = lerp(30, 14, i / n)
        left.append((bx + nx * w, by + ny * w)); right.append((bx - nx * w, by - ny * w))
    box = "M " + " L ".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in left + right[::-1]) + " Z"
    (n0x, n0y), (n1x, n1y) = CHANG_NECK
    o = (f'<path d="M {X(n0x):.1f} {Y(n0y):.1f} L {X(n1x):.1f} {Y(n1y):.1f}" stroke="{OUT}" stroke-width="{26 * k:.1f}" stroke-linecap="round"/>'
         f'<path d="M {X(n0x):.1f} {Y(n0y):.1f} L {X(n1x):.1f} {Y(n1y):.1f}" stroke="#6a3a1a" stroke-width="{18 * k:.1f}" stroke-linecap="round"/>')
    for q in range(11):                                                   # the strings, from the arm up to the soundbox
        u = 0.22 + 0.075 * q
        bx, by = _bez(CHANG_BOX, u)
        ny_ = n0y + (n1y - n0y) * (bx - n0x) / (n1x - n0x)
        mid_y = (by + ny_) / 2
        trem = 0.0
        if hand is not None and abs(hand[0] - bx) < 22:
            trem = 5 * math.sin(t * 70 + q) * (1 - abs(hand[0] - bx) / 22)
        o += (f'<path d="M {X(bx):.1f} {Y(by):.1f} Q {X(bx + trem):.1f} {Y(mid_y):.1f} {X(bx):.1f} {Y(ny_):.1f}" stroke="#f6e6b8" '
              f'stroke-width="{max(1.0, 3.2 * k):.1f}" opacity="0.85"/>')
        o += f'<circle cx="{X(bx):.1f}" cy="{Y(ny_):.1f}" r="{4 * k:.1f}" fill="#e0b040"/>'
    o += f'<path d="{box}" fill="#8a3e1e" stroke="{OUT}" stroke-width="{max(1.2, 4 * k):.1f}"/>'
    o += ('<path d="M ' + " L ".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in right[2:-2]) + f'" stroke="#e0b040" stroke-width="{5 * k:.1f}" fill="none"/>')
    for i in range(3, n - 2, 4):
        bx, by = pts[i]
        o += f'<circle cx="{X(bx):.1f}" cy="{Y(by):.1f}" r="{6 * k:.1f}" fill="#e8c060"/>'
    tx_, ty_ = pts[-1]
    o += (f'<path d="M {X(tx_):.1f} {Y(ty_):.1f} C {X(tx_ + 30):.1f} {Y(ty_ - 40):.1f}, {X(tx_ + 70):.1f} {Y(ty_ - 10):.1f}, {X(tx_ + 56):.1f} {Y(ty_ + 24):.1f}" '
          f'stroke="#8a3e1e" stroke-width="{16 * k:.1f}" fill="none" stroke-linecap="round"/>')
    return o


def harp_hands(t):
    """the harpist's two hands on the strings (body coords): the far hand high, the near hand low, both moving along the strings"""
    a = 330 + 30 * math.sin(t * 4.3)
    b = 262 + 20 * math.sin(t * 3.4 + 1.3)
    return ("ik", a, 230 + 24 * math.sin(t * 2.2), "down"), ("ik", b, 360 + 18 * math.sin(t * 2.9)), (a, 230)


NAK_AT = (230, kbg.TENT_FLOOR, 0.5)      # Nakisa sitting on the rug outside Shirin's tent (x, floor y, scale), facing right


def nakisa_playing(t, seed, x=None, floor=None, s=None, flip=False, play=True, **kw):
    nx, nf, ns = NAK_AT
    x = nx if x is None else x; floor = nf if floor is None else floor; s = ns if s is None else s
    aL, aR, hand = harp_hands(t) if play else (("ik", 300, 300, "down"), ("ik", 230, 380), None)
    base = dict(legs="sit", turn=0.32, gx=0.55, gy=0.25, brow=0.5, furrow=-0.2, smile=0.2, armL=aL, armR=aR, openL=True, openR=True, wind=0.2,
                blink=blink_at(t, seed), breathe=math.sin(t * 2))
    base.update(kw)
    yneck = floor - 575 * NAKISA["bs"] * s
    return chang(x, yneck, s, t, NAKISA["bs"], flip=flip, hand=hand) + seated(NAKISA, P(**base), t, x, floor, s, flip=flip)


def lute_q(t, seed, play=True, **kw):
    """a seated lute player's pose (Barbad): the right hand strums at the body of the lute, the left hand on its neck"""
    base = dict(legs="sit", turn=0.32, gx=0.6, gy=0.2, brow=0.5, furrow=-0.2, smile=0.2, wind=0.2,
                armR=("ik", -60 + 14 * math.sin(t * 9), 360) if play else ("ik", -60, 360), armL=("ik", 210, 20, "auto"), propR="tanbur",
                blink=blink_at(t, seed), breathe=math.sin(t * 2))
    base.update(kw)
    return P(**base)


def tent_shadow(cam, body_fn, a=0.62, col=(80, 34, 22), blur=3.0):
    """a pre_fx: the figure body_fn(t) (bg coordinates) as a soft shadow on the glowing silk of Shirin's tent (kbg.TENT_PANEL), under the
    camera cam (use bg_par 1.0)"""
    x0, y0, x1, y1 = kbg.TENT_PANEL

    def fx(im, t):
        body = body_fn(t)
        if not body:
            return
        A = svg_render(cam_svg(cam, t, body)).getchannel("A").filter(ImageFilter.GaussianBlur(blur))
        X0, Y0 = cam_xy(cam, t, x0, y0)
        X1, Y1 = cam_xy(cam, t, x1, y1)
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).rectangle((X0, Y0, X1, Y1), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(4))
        A = ImageChops.multiply(A, m).point(lambda v: int(v * a))
        layer = Image.new("RGBA", (W, H), col + (0,))
        layer.putalpha(A)
        im.alpha_composite(layer)
    return fx


def shirin_shadow(t, gesture=0.0, tilt=0.0):
    sx, sy = kbg.TENT_SEAT
    return lady_profile(t, mouth=0.0, gesture=gesture, tilt=tilt + 2 * math.sin(t * 0.8), x=sx, y=sy, s=1.1)


TENTK = (1.36, 1.4, 540, 1900)          # Khosrow's tent: the camera zoomed about the bottom, so the seated people sit above the subtitles
KH_SEAT = (330, 1470, 0.5)              # Khosrow on his cushions in the tent (x, floor y, scale)
BA_SEAT = (735, 1490, 0.5)              # Barbad before him, facing left


def tent_light(cam):
    lx, ly = cam_xy(cam, 0.0, lbg.RICH_LAMP[0], lbg.RICH_LAMP[1] + 120)
    return dict(point=(lx, ly, 1100, 0.55, 1.15, (1.0, 0.6, 0.3)), rim_point=(lx, 6), rim_col=(1.0, 0.68, 0.36), ambient=(0.86, 0.82, 0.88))


TENT_CLOSE = dict(point=(150, 500, 1300, 0.6, 1.1, (1.0, 0.6, 0.3)), rim_point=(150, 6), rim_col=(1.0, 0.68, 0.36), ambient=(0.86, 0.82, 0.88))


def khosrow_seated(t, seed, lines=(), **kw):
    x, fl, s = KH_SEAT
    base = dict(legs="sit", cloak_len=0.6, turn=0.3, gx=0.6, gy=0.15, brow=0.6, furrow=-0.2, sad=0.5, smile=0.0, armL=("ik", 120, 330),
                armR=("ik", -120, 330), wind=0.0)
    base.update(kw)
    return seated(KHOSROW_KING, tp(list(lines), t, seed, **base), t, x, fl, s)


# ================================================================ S4 the camp: the musicians (63.6-103.2)
def s4():
    # A: Shirin rides through the snowy night in her dark cloak (narration)
    bl = kbgc("blizzard", bgs.blizzard)
    durA = AU.BARBAD - AU.RIDE

    def midA(t):
        x = lerp(40, 820, t / durA)
        q = P(turn=0.45, gx=0.8, gy=0.0, brow=0.6, furrow=0.5, sad=0.4, smile=0.0, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 51))
        return on_shabdiz(SHIRIN_CLOAK, q, t, x, 1330, 0.72, gait="gallop", seed=5)
    A = Shot(durA, bl, midA, cam=cam_push(1.0, 1.05, 560, 1150, durA), light=SNOWRIDE, grade="night", bloom=0.5, fade_in=0.5,
             fx=[snow(800, 52, 320, (240, 520), (1.4, 5.0))])

    # B: Khosrow's tent: Barbad plays the lute before the king, who sits sad on his cushions (narration)
    durB = AU.NAKISA - AU.BARBAD
    camB = cam_push(TENTK[0], TENTK[1], TENTK[2], TENTK[3], durB)

    def midB(t):
        bx, bf, bs_ = BA_SEAT
        o = khosrow_seated(t, 53, gx=lerp(0.2, 0.6, ease((t - 2.0) / 0.8)), gy=lerp(0.6, 0.15, ease((t - 2.0) / 0.8)))
        o += seated(BARBAD, lute_q(t, 54, turn=0.35, gx=0.6, gy=0.15, smile=0.15), t, bx, bf, bs_, flip=True)
        return o
    B = Shot(durB, rich_night(), midB, cam=camB, bg_par=1.0, light=tent_light(camB), grade="fire", bloom=0.6, fade_in=0.4)

    # C: Shirin's tent at night in the snow: Nakisa plays the chang on his rug; her shadow sits listening on the silk (narration)
    durC = AU.DUET - AU.NAKISA
    camC = cam_push(1.0, 1.06, 560, 900, durC)
    bxz, byz = kbg.BRAZIER

    def midC(t):
        return nakisa_playing(t, 55) + fire_svg(bxz, byz - 14, 46, t, seed=3)
    C = Shot(durC, tent_bg(), midC, cam=camC, bg_par=1.0, light=BRAZL, grade="night", bloom=0.6,
             pre_fx=[tent_shadow(camC, lambda t: shirin_shadow(t, tilt=-4))],
             fx=[snow(260, 56, -80, (120, 260), (1.2, 3.4)), Embers(16, 57, (bxz - 60, byz - 220, bxz + 60, byz - 30), (60, 140)),
                 Glow(lambda t: cam_xy(camC, t, bxz, byz - 60), 160, (255, 170, 90), 0.4)])

    # D1: the duet: Barbad close, sitting on the carpet, playing (music only)
    durD1 = AU.DUET_K - AU.DUET
    D1 = Shot(durD1, rich_night(8), lambda t: f'<ellipse cx="560" cy="1352" rx="330" ry="30" fill="#1a0608" opacity="0.4"/>' + at_neck(
        BARBAD, lute_q(t, 58, turn=0.3, gx=0.5, gy=0.3, smile=0.3, brow=0.7), t, 560, 868, 0.84, flip=True),
              cam=cam_push(1.0, 1.05, 540, 800, durD1), light=TENT_CLOSE, grade="fire", bloom=0.6)

    # D2: Khosrow close, listening with his eyes closed; a tear; he opens his eyes
    durD2 = AU.DUET_S - AU.DUET_K

    def midD2(t):
        op = ease((t - 1.5) / 0.4)
        q = tp([], t, 59, turn=0.25, gx=0.4, gy=0.2, brow=0.9, furrow=-0.5, sad=0.7, smile=0.0, armL="relaxed", armR="relaxed", wind=0.0,
               blink=1.0 - op)
        return at_neck(KHOSROW_KING, q, t, 540, 1000, 1.05) + tears(KHOSROW_KING, q, 540, 1000, 1.05 * KHOSROW_KING["bs"], t, 0.3, both=False)
    D2 = Shot(durD2, rich_night(8), midD2, cam=cam_push(1.0, 1.05, 540, 880, durD2), light=TENT_CLOSE, grade="fire", bloom=0.6)

    # D3: her shadow close on the silk: she lifts her hand towards her face as the music answers (music only)
    durD3 = AU.HEARS - AU.DUET_S
    camD3 = cam_push(1.45, 1.52, 820, 960, durD3)
    D3 = Shot(durD3, tent_bg(), lambda t: fire_svg(bxz, byz - 14, 46, t, seed=3), cam=camD3, bg_par=1.0, light=BRAZL, grade="night", bloom=0.6,
              pre_fx=[tent_shadow(camD3, lambda t: shirin_shadow(t, gesture=0.75 * ease((t - 0.3) / 0.9), tilt=-6))],
              fx=[snow(200, 60, -80, (120, 260), (1.2, 3.4))])

    # E: Khosrow close, rising to his feet: "That song… Shirin? Is it you?"
    LE = L(AU.HEARS, "p9s4d")
    durE = AU.OUT - AU.HEARS
    E = Shot(durE, rich_night(8), lambda t: khosrow_close(t, LE, 61, turn=lerp(0.2, 0.45, ease(t / 0.6)), gx=lerp(0.3, 0.85, ease(t / 0.6)), gy=0.0,
                                                          brow=1.0, furrow=-0.6, sad=0.2, smile=0.0, y=lerp(1060, 990, ease(t / 0.8))),
             cam=cam_push(1.0, 1.05, 540, 880, durE), light=TENT_CLOSE, grade="fire", bloom=0.6)

    # F: Shirin comes out of her tent into the snow, the light behind her: "Yes, Khosrow. It's me."
    LF = L(AU.OUT, "p9s4e")
    durF = AU.PEACE - AU.OUT
    camF = cam_push(1.0, 1.05, 560, 820, durF)
    d0, d1 = kbg.TENT_DOOR

    def midF(t):
        u = ease(min(1.0, t / 1.6))
        q = tp(LF, t, 62, turn=-0.2, gx=-0.4, gy=0.0, brow=0.8, furrow=-0.4, sad=0.3, smile=0.35 * ease((t - 1.4) / 0.6), armL="chest",
               armR="relaxed", wind=0.4, legs="walk" if t < 1.6 else "stand", phase=t * 3.6)
        o = nakisa_playing(t, 63, play=False, gx=0.8, gy=0.1, smile=0.3)
        o += fire_svg(bxz, byz - 14, 46, t, seed=3)
        return o + shadow(lerp((d0 + d1) / 2, 600, u), lerp(1215, 1300, u), lerp(0.46, 0.56, u), col="#1a1a30", a=0.25) + at_feet(
            SHIRIN_CLOAK, q, t, lerp((d0 + d1) / 2, 600, u), lerp(1215, 1300, u), lerp(0.46, 0.56, u))
    F = Shot(durF, tent_bg(door_open=True), midF, cam=camF, bg_par=1.0,
             light=dict(point=(580, 760, 900, 0.62, 1.1, (1.0, 0.64, 0.34)), rim_point=(580, 6), rim_col=(1.0, 0.74, 0.42), rim_str=0.9,
                        ambient=(0.8, 0.78, 0.92)), grade="night", bloom=0.7,
             fx=[snow(240, 64, -80, (120, 260), (1.2, 3.4)), Embers(12, 65, (bxz - 60, byz - 220, bxz + 60, byz - 30), (60, 140))])

    # G: the two of them in the snow before her tent: "Forgive me. I'll come to you as a husband… before the whole world." —
    # "Then my gate is open… forever."
    LGk = L(AU.PEACE, "p9s4f")
    LGs = L(AU.PEACE, "p9s4g")
    durG = AU.S["s5"] - AU.PEACE
    camG = cam_push(1.0, 1.1, 540, 760, durG)
    t_g = LGs[0][1]

    def midG(t):
        kq = tp(LGk, t, 66, turn=0.35, gx=0.7, gy=0.05, brow=0.8, furrow=-0.4, sad=0.4 * (1 - ease((t - t_g) / 0.8)), smile=0.45 * ease((t - t_g - 0.6) / 0.6),
                armR="chest" if t < 1.4 else "relaxed", armL="offer" if 1.4 <= t <= t_g else "relaxed", openL=1.4 <= t <= t_g, nod=6 if t < 1.2 else 0,
                wind=0.4)
        sq = tp(LGs, t, 67, turn=-0.35, gx=-0.7, gy=0.0, brow=0.6, furrow=-0.4, sad=0.4 * (1 - ease((t - t_g) / 0.6)), smile=0.55 * ease((t - t_g) / 0.6),
                armL="chest" if t > t_g + 0.4 else "relaxed", armR="relaxed", wind=0.4)
        o = fire_svg(bxz, byz - 14, 46, t, seed=3)
        step = ease((t - t_g - 1.2) / 1.0)
        kq["legs"] = sq["legs"] = "walk" if 0.0 < step < 1.0 else "stand"
        kq["phase"] = sq["phase"] = t * 4.0
        kx_, sx_ = lerp(320, 390, step), lerp(760, 700, step)
        o += shadow(kx_, 1330, 0.5, col="#1a1a30", a=0.25) + at_feet(KHOSROW_KING, kq, t, kx_, 1330, 0.5)
        o += shadow(sx_, 1335, 0.5, col="#1a1a30", a=0.25) + at_feet(SHIRIN_CLOAK, sq, t, sx_, 1335, 0.5)
        return o
    G = Shot(durG, tent_bg(door_open=True), midG, cam=camG, bg_par=1.0,
             light=dict(point=(560, 900, 1000, 0.62, 1.1, (1.0, 0.64, 0.34)), rim_point=(560, 6), rim_col=(1.0, 0.74, 0.42), rim_str=0.8,
                        ambient=(0.8, 0.78, 0.92)), grade="night", bloom=0.7, fade_out=0.8,
             fx=[snow(220, 68, -60, (100, 220), (1.2, 3.4)), Embers(12, 69, (bxz - 60, byz - 220, bxz + 60, byz - 30), (60, 140))])
    return [A, B, C, D1, D2, D3, E, F, G]


# ================================================================ S5 the wedding, the queen's counsel (103.2-123.4)
WSEAT = lbg.WED_SEAT


def couple(t, seed=0, look=0.0):
    cx, fy = WSEAT
    sq = P(legs="sit", turn=0.25, gx=0.45 + 0.3 * look, gy=0.25 - 0.3 * look, smile=0.55, brow=0.4, armL=("ik", 60, 330), armR=("ik", -60, 330), wind=0.1,
           blink=blink_at(t, seed + 1), breathe=math.sin(t * 2))
    kq = P(legs="sit", cloak_len=0.6, turn=-0.25, gx=-0.45 - 0.3 * look, gy=0.15, smile=0.6, brow=0.4, armL=("ik", 60, 330), armR=("ik", -60, 330),
           wind=0.1, blink=blink_at(t, seed + 2), breathe=math.sin(t * 2 + 1))
    return seated(SHIRIN_BRIDE, sq, t, cx - 95, fy, 0.34) + seated(KHOSROW_KING, kq, t, cx + 105, fy, 0.35)


def clap_arms(t, k=0, period=0.48):
    """hands clapping on the music's beat (body coords for "ik" arms)"""
    b = max(0.0, math.cos(2 * math.pi * ((t + 0.07 * k) / period))) ** 6
    gap = 70 * (1 - b)
    return ("ik", 30 + gap, 160), ("ik", -30 - gap, 160)


def s5():
    wd = wedding_bg()
    heads = kbgc("p9_wedding_heads", lambda: back_heads(9501, 8, 1830, 0.55, col="#120c10", blur=3))
    glows = [Glow(lambda t, x=x: (x, 1110), 160, (255, 180, 100), 0.35) for x in (170, 1010)]
    durW = AU.QUEEN - AU.WEDDING
    split = 4.0

    def guests(t):
        o = ""
        o += seated(BARBAD, lute_q(t, 71, turn=0.35, gx=0.6, gy=0.1, smile=0.5), t, 150, 1520, 0.42)
        o += nakisa_playing(t, 72, x=930, floor=1530, s=0.42, flip=True, smile=0.5)
        for k, (S_, x, fy, s_, side) in enumerate(((LADY_A, 330, 1560, 0.4, 1), (SHAPUR, 760, 1570, 0.42, -1))):
            aL, aR = clap_arms(t, k)
            q = P(legs="sit", turn=0.3 * side, gx=0.6 * side, gy=0.1, smile=0.6, armL=aL, armR=aR, wind=0.2, blink=blink_at(t, 73 + k),
                  breathe=math.sin(t * 2 + k))
            o += seated(S_, q, t, x, fy, s_, flip=side < 0)
        return o

    A = Shot(split, wd, lambda t: couple(t, 74) + guests(t), fg=heads, cam=cam_push(1.0, 1.05, 540, 1250, split), light=WEDL, grade="fire", bloom=0.7,
             fade_in=0.5, fx=glows + [Motes(40, 75, (255, 220, 160), (0, 500, W, 1400), (4, -6), amax=90)])
    camB = cam_push(1.75, 1.82, 540, 1060, durW - split)
    B = Shot(durW - split, wd, lambda t: couple(t + split, 74, look=ease((t - 0.6) / 0.8)), cam=camB, bg_par=1.0, light=WEDL, grade="fire", bloom=0.7,
             fade_out=0.4, fx=[Motes(30, 76, (255, 220, 160), (0, 300, W, 1400), (4, -6), amax=90)])

    # C: the throne hall by day: Khosrow hears a farmer; Shirin beside the throne leans to him (narration: the queen and the adviser)
    durC = AU.ADVICE - AU.QUEEN

    def midC(t):
        o = khosrow_on_throne(t, 77, gx=lerp(-0.4, 0.5, ease((t - 2.2) / 0.5)), gy=0.2, smile=0.2, armL="relaxed", armR="offer" if t < 2.0 else "relaxed")
        sq = P(turn=-0.4, gx=-0.8, gy=0.25, smile=0.35, brow=0.4, armL="relaxed", armR="relaxed", nod=4 + 6 * ease((t - 2.4) / 0.5),
               blink=blink_at(t, 78), breathe=math.sin(t * 2))
        o += shadow(730, 1190, 0.34, col="#3a2a10", a=0.2) + at_feet(SHIRIN, sq, t, 730, 1190, 0.34)
        fq = P(turn=0.4, gx=0.8, gy=-0.3, smile=0.4 * ease((t - 1.0) / 0.6), brow=0.6, armL="chest", armR="relaxed", nod=8, blink=blink_at(t, 79),
               breathe=math.sin(t * 2))
        o += shadow(300, 1480, 0.43, col="#3a2a10", a=0.2) + at_feet(FARMER, fq, t, 300, 1480, 0.43)
        cq = P(turn=0.35, gx=0.7, gy=0.0, smile=0.2, brow=0.3, armL="chest", armR="relaxed", blink=blink_at(t, 80), breathe=math.sin(t * 2))
        o += at_feet(COUNSELLOR, cq, t, 120, 1420, 0.39)
        return o
    C = Shot(durC, hall_day(), midC, cam=cam_push(1.0, 1.08, 600, 1000, durC), light=HALLDAY, sun=SUNBEAM, bloom=0.6, fade_in=0.4,
             fx=[Motes(50, 81, (255, 236, 200), (300, 200, 1080, 1300), (-6, 4), amax=80)])

    # D: Shirin close: "Listen to your people, Khosrow. A fair king is never forgotten."
    LD = L(AU.ADVICE, "p9s5c")
    durD = AU.PROMISE - AU.ADVICE
    D = Shot(durD, hall_day(8), lambda t: shirin_close(t, LD, 82, x=560, turn=-0.3, gx=-0.65, gy=0.0, smile=0.35, brow=0.5, furrow=-0.2, wind=0.0),
             cam=cam_push(1.0, 1.05, 540, 880, durD), light=HALLDAY, sun=SUNBEAM, bloom=0.6)

    # E: Khosrow close on his throne, smiling at her: "With you beside me… I'll be that king."
    LE = L(AU.PROMISE, "p9s5d")
    durE = AU.YEARS - AU.PROMISE
    E = Shot(durE, hall_close_bg(), lambda t: khosrow_seated_close(t, LE, 83, gx=0.65, gy=0.0, smile=0.45, brow=0.5, furrow=-0.3, turn=0.3),
             cam=cam_push(1.0, 1.05, 520, 880, durE), light=HALLDAY, sun=SUNBEAM, bloom=0.6, fade_out=0.6)
    return [A, B, C, D, E]


# ================================================================ S6 years later: the son in the shadows (123.4-139.8, end card 134.6)
def old_king_on_throne(t, seed, **kw):
    base = dict(legs="sit", turn=0.0, gx=0.0, gy=0.1, brow=0.2, furrow=0.1, smile=0.2, armL="relaxed", armR="relaxed", cloak_len=0.6)
    base.update(kw)
    return at_neck(KHOSROW_OLD, tp([], t, seed, **base), t, *HALL_KING)


def s6():
    hn = hall_night()
    durA = AU.SON - AU.YEARS
    camA = cam_push(1.0, 1.22, 330, 1100, durA)
    SHX, SHY, SHS = 100, 1440, 0.42

    def midA(t):
        o = old_king_on_throne(t, 91, gx=0.35, gy=0.15, smile=0.25)
        sq = P(turn=-0.4, gx=-0.8, gy=0.2, smile=0.3, brow=0.4, armL="relaxed", armR="relaxed", blink=blink_at(t, 92), breathe=math.sin(t * 2))
        o += at_feet(SHIRIN, sq, t, 730, 1190, 0.34)
        return o

    def son(t):
        q = P(turn=0.4, gx=0.8, gy=-0.1, brow=-0.3, furrow=0.9, smile=0.0, armL="relaxed", armR="relaxed", blink=blink_at(t, 93), wind=0.1)
        return at_feet(SHIRUYEH, q, t, SHX + 30 * ease((t - 3.4) / 1.0), SHY, SHS)
    A = Shot(durA, hn, midA, cam=camA, bg_par=1.0, light=HALLN, grade="night", bloom=0.6, fade_in=0.5,
             fx=[silhouettes(camA, son, fill=(10, 9, 16), glow=(200, 140, 90), blur=5, ga=0.55)])

    # B: Shiruyeh close in the dark, half lit by a far lamp: (narration) "Khosrow's own son… Shiruyeh." — "One day, that throne will be mine."
    LB = L(AU.SON, "p9s6c")
    durB = AU.END_CARD - AU.SON

    def dark_left(im, t):
        g = Image.linear_gradient("L").rotate(90, expand=True).resize((W, H))
        g = g.point(lambda v: int(150 * (v / 255) ** 1.4))
        layer = Image.new("RGBA", (W, H), (4, 4, 10, 0)); layer.putalpha(g)
        im.alpha_composite(layer)
    B = Shot(durB, hall_night_blur(10), lambda t: at_neck(SHIRUYEH, tp(LB, t, 94, turn=0.3, gx=0.7, gy=0.05, brow=-0.4, furrow=1.0, smile=0.25 * ease((t - 3.6) / 0.5),
                                                                    armL="relaxed", armR="relaxed", wind=0.1), t, 520, 1000, 1.05),
             cam=cam_push(1.0, 1.07, 540, 880, durB), light=DARKL, grade="night", bloom=0.5, fx=[dark_left])

    # C: the end card over the hall at night: the old king and the queen on the throne, the son's dark shape at the side
    durC = AU.TOTAL - AU.END_CARD
    camC = cam_push(1.05, 1.12, 540, 1000, durC)
    C = Shot(durC, hn, midA, cam=camC, bg_par=1.0, light=HALLN, grade="night", bloom=0.6, fade_in=0.4, fade_out=1.0,
             fx=[silhouettes(camC, lambda t: son(t + 5.0), fill=(10, 9, 16), glow=(200, 140, 90), blur=5, ga=0.5)])
    return [A, B, C]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
