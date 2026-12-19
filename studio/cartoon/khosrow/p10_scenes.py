"""Part 10 · Shiruyeh — 2D cartoon (the last part of Khosrow & Shirin). Timing matches khosrow/p10_audio.py
(scene starts s1 0, s2 6.6, s3 11.2, s4 34.2, s5 69.4, s6 97.2; end card 112.6; total 117.8).
New here: Shiruyeh as king and his soldiers (cast SHIRUYEH_KING, SHIRUYEH_MAN), the old king in prison (KHOSROW_PRISONER) with Shirin by a
clay lamp in the tower's cell (bgs.prison_cell), a shadow on the cell's wall (wall_shadow), Shirin in mourning and in her finest clothes,
Khosrow's tomb at dusk and at night (kbg.tomb) and its door closing (kbg.tomb_door, kbg.tomb_doors), and the ending on Farhad's carving of
the two lovers on Bisotun (p07's wall_carved, mountain_carved). Khosrow's end and Shirin's are never shown or described: a shadow, a lamp
going out, an empty place on the straw; a door that closes; "she stayed with him forever"."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, svg_render
from chars import pose, Ctx, FEET, OUT, SKINS
from stage import at_neck, at_feet, Glow, random_spec
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, seated, silhouettes, SoftLight, birds
from p02_scenes import kbgc, shadow, shirin_close
from p04_scenes import khosrow_close, hall_night, hall_night_blur, HALLN, HALL_KING, HALLDAY, SUNBEAM
from p05_scenes import clay_lamp
from p07_scenes import wall_carved, mountain_carved, road_fx, THRONE, LIFTM, DAWNM, SUN_DAWNM
from p08_scenes import tears
import p10_audio as AU


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- backgrounds of this part
def hall_day(blur=0):
    return kbgc("palace_hall", zbg.palace_hall, blur)


def hall_close_day():
    return kbgc("palace_hall_close", zbg.palace_hall_close)


def cell(blur=0):
    return kbgc("prison_cell", bgs.prison_cell, blur)


def cell_lit(blur=0):
    """the cell at night with the clay lamp lit: a warm glow on the wall and the floor round the lamp (LAMP_AT)"""
    def build():
        im = cell().copy()
        g = svg_render('<defs><radialGradient id="g" cx="600" cy="1150" r="560" gradientUnits="userSpaceOnUse">'
                       '<stop offset="0" stop-color="#ffb468" stop-opacity="0.42"/><stop offset="0.45" stop-color="#c0703a" stop-opacity="0.16"/>'
                       '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#g)"/>')
        im.alpha_composite(g)
        return im
    if blur:
        return kbgc(f"prison_cell_lit_b{blur}", lambda: cell_lit().filter(ImageFilter.GaussianBlur(blur)))
    return kbgc("prison_cell_lit", build)


def cell_dawn():
    """the cell at dawn: the beam through the slit window turned warm and stronger"""
    def build():
        im = cell().copy()
        g = svg_render('<defs><filter id="b"><feGaussianBlur stdDeviation="18"/></filter></defs>'
                       '<path d="M 512 560 L 548 560 L 760 1340 L 330 1340 Z" fill="#ffd8a0" opacity="0.22" filter="url(#b)"/>'
                       '<rect x="515" y="380" width="30" height="180" rx="12" fill="#ffe2b0"/>'
                       '<ellipse cx="545" cy="1345" rx="240" ry="40" fill="#ffd8a0" opacity="0.16" filter="url(#b)"/>')
        im.alpha_composite(g)
        return im
    return kbgc("prison_cell_dawn", build)


def tower():
    return kbgc("tower_night", bgs.tower_night)


def madain_dusk(blur=0):
    return kbgc("madain_dusk", lambda: kbg.madain("dusk"), blur)


def gate_day():
    return kbgc("zh_gate", zbg.gate)


def tomb(pal):
    return kbgc(f"tomb_{pal}", lambda: kbg.tomb(pal))


def tomb_close():
    return kbgc("tomb_door", kbg.tomb_door)


# ---------------------------------------------------------------- light
CELLK = (1.35, 1.38, 540, 1900)          # the cell: the camera zoomed about the bottom, so the seated pair sit above the subtitles
LAMP_AT = (545, 1238)                    # the clay lamp on a stone in the cell (bg coords; its flame about 50 px to the right, 40 px up)
DAWNC = dict(point=(560, 1000, 1100, 0.6, 1.12, (1.0, 0.72, 0.46)), rim_point=(560, 6), rim_col=(1.0, 0.8, 0.55), rim_str=0.8,
             ambient=(0.72, 0.68, 0.78))
DARKL = dict(ambient=(0.45, 0.45, 0.58), rim=(6, -2), rim_col=(1.0, 0.66, 0.36), rim_str=1.0)
TOWERL = dict(point=(540, 880, 900, 0.55, 1.1, (1.0, 0.6, 0.3)), rim_point=(540, 6), rim_col=(1.0, 0.68, 0.36), rim_str=0.8,
              ambient=(0.62, 0.62, 0.8))
TOMBL = dict(rim=(-5, -2), rim_col=(1.0, 0.72, 0.52), rim_str=0.9, ramp=(0, W, 1.05, 0.88), ambient=(0.92, 0.84, 0.86))   # dusk at the left
DOORL = dict(rim=(-5, -2), rim_col=(1.0, 0.78, 0.55), rim_str=0.8, ramp=(0, W, 1.04, 0.9), ambient=(0.96, 0.9, 0.88))


def cell_light(cam, t=0.0, k=1.0):
    lx, ly = cam_xy(cam, t, LAMP_AT[0] + 50, LAMP_AT[1] - 40)
    return dict(point=(lx, ly, 1000, lerp(0.35, 0.5, k), lerp(0.6, 1.15, k), (1.0, 0.6, 0.3)), rim_point=(lx, 6), rim_col=(1.0, 0.66, 0.34),
                rim_str=0.85 * k, ambient=(0.6, 0.58, 0.72))


def stone(x, y):
    """a rough stone block on the floor of the cell, the lamp stands on it"""
    return (f'<path d="M {x - 70} {y + 70} L {x - 60} {y + 8} L {x - 20} {y - 2} L {x + 60} {y + 4} L {x + 76} {y + 70} Z" fill="#3a3238" '
            f'stroke="{OUT}" stroke-width="3"/><path d="M {x - 56} {y + 14} L {x + 58} {y + 10}" stroke="#5a5058" stroke-width="5" opacity="0.6"/>')


# ---------------------------------------------------------------- people
GUARD_L = (140, 1450, 0.42)
GUARD_R = (940, 1450, 0.42)


def guard(t, x, y, s, side, seed, walk=False):
    q = P(turn=-0.4 * side, gx=-0.8 * side, gy=0.0, furrow=0.9, brow=-0.2, armR=("ik", -150, 260), propR="spear", armL="relaxed", wind=0.1,
          legs="walk" if walk else "stand", phase=t * 5.0 + seed, blink=blink_at(t, seed), breathe=math.sin(t * 2 + seed))
    return shadow(x, y, s, col="#0a0a14", a=0.25) + at_feet(SHIRUYEH_MAN, q, t, x, y, s, flip=side > 0)


def old_king_close(t, lines, seed, S=None, **kw):
    base = dict(turn=0.2, gx=0.5, gy=0.0, brow=0.8, furrow=-0.3, sad=0.5, smile=0.0, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return at_neck(S or KHOSROW_OLD, tp(list(lines), t, seed, **base), t, 540, 1000, 1.05)


def shiruyeh_close(t, lines, seed, S=None, x=540, y=1000, s=1.05, **kw):
    base = dict(turn=-0.25, gx=-0.55, gy=0.05, brow=-0.4, furrow=1.0, smile=0.0, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return at_neck(S or SHIRUYEH, tp(list(lines), t, seed, **base), t, x, y, s)


def shiruyeh_throne_close(t, lines, seed, **kw):
    base = dict(legs="sit", cloak_len=0.6, turn=-0.25, gx=-0.6, gy=0.0, brow=-0.3, furrow=0.9, smile=0.15, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return at_neck(SHIRUYEH_KING, tp(list(lines), t, seed, **base), t, *THRONE)


def torch_flame(x, y, t, s=1.0):
    """a torch's flame on a wall bracket (its foot at (x, y))"""
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3)
    h = 46 * s * fl
    return (f'<path d="M {x - 12 * s:.1f} {y:.1f} C {x - 16 * s:.1f} {y - h * 0.5:.1f}, {x - 4 * s:.1f} {y - h * 0.8:.1f}, {x + 2 * s * math.sin(t * 9):.1f} {y - h:.1f} '
            f'C {x + 8 * s:.1f} {y - h * 0.7:.1f}, {x + 16 * s:.1f} {y - h * 0.4:.1f}, {x + 12 * s:.1f} {y:.1f} Z" fill="#ff9a30"/>'
            f'<path d="M {x - 6 * s:.1f} {y:.1f} C {x - 8 * s:.1f} {y - h * 0.4:.1f}, {x:.1f} {y - h * 0.6:.1f}, {x + 1:.1f} {y - h * 0.7:.1f} '
            f'C {x + 5 * s:.1f} {y - h * 0.45:.1f}, {x + 8 * s:.1f} {y - h * 0.25:.1f}, {x + 6 * s:.1f} {y:.1f} Z" fill="#fff0a0"/>')


def dark_side(strength=150, from_left=True):
    """an fx: darkness from one side of the frame (a face half in shadow)"""
    g = Image.linear_gradient("L").rotate(90 if from_left else -90, expand=True).resize((W, H))
    g = g.point(lambda v: int(strength * (v / 255) ** 1.4))
    layer = Image.new("RGBA", (W, H), (4, 4, 10, 0)); layer.putalpha(g)

    def fx(im, t):
        im.alpha_composite(layer)
    return fx


def wall_shadow(cam, body_fn, a=0.55, col=(4, 3, 8), blur=7, floor=1300):
    """a pre_fx: a figure's soft shadow thrown on the cell's wall (above the floor line, bg coords), under the camera cam (bg_par 1.0)"""
    def fx(im, t):
        body = body_fn(t)
        if not body:
            return
        A = svg_render(cam_svg(cam, t, body)).getchannel("A").filter(ImageFilter.GaussianBlur(blur))
        X0, Y0 = cam_xy(cam, t, 0, floor)
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).rectangle((0, 0, W, Y0), fill=255)
        A = ImageChops.multiply(A, m.filter(ImageFilter.GaussianBlur(3))).point(lambda v: int(v * a))
        layer = Image.new("RGBA", (W, H), col + (0,)); layer.putalpha(A)
        im.alpha_composite(layer)
    return fx


# ================================================================ S1 the hook (0-6.6): "Shiruyeh… my own son?" — "I am the king now…"
def seize_shot(dur, t0, seed, fade_in=0.0, fade_out=0.0):
    LA = L(t0, "p10s3b")

    def mid(t):
        o = ""
        for x, side in ((150, -1), (930, 1)):
            q = P(turn=0.4 * side * -1, gx=-0.7 * side, gy=0.0, furrow=0.9, brow=-0.2, armR=("ik", -150, 260), propR="spear", armL="relaxed", wind=0.0,
                  blink=blink_at(t, seed + x), breathe=math.sin(t * 2 + x))
            o += at_neck(SHIRUYEH_MAN, q, t, x, 900, 0.9, flip=side > 0)
        return o + old_king_close(t, LA, seed, gx=0.6, gy=0.0, brow=1.0, furrow=-0.6, sad=0.8)
    return Shot(dur, hall_night_blur(8), mid, cam=cam_push(1.0, 1.05, 540, 880, dur), light=HALLN, grade="night", bloom=0.6,
                fade_in=fade_in, fade_out=fade_out)


def order_shot(dur, t0, seed, fade_out=0.0):
    LB = L(t0, "p10s3c")
    return Shot(dur, hall_night_blur(8), lambda t: shiruyeh_close(t, LB, seed, turn=-0.25, gx=-0.6, brow=-0.5, furrow=1.1, smile=0.1 * ease((t - 1.0) / 0.4)),
                cam=cam_push(1.0, 1.06, 540, 880, dur), light=DARKL, grade="night", bloom=0.5, fade_out=fade_out, fx=[dark_side(120)])


def s1():
    return [seize_shot(AU.HOOK_B, 0.0, 11, fade_in=0.3), order_shot(AU.S["s2"] - AU.HOOK_B, AU.HOOK_B, 12, fade_out=0.6)]


# ================================================================ S2 title (6.6-11.2): Mada'in at dusk
def s2():
    return [Shot(4.6, madain_dusk(), lambda t: birds(t, 820, 520, n=5, s=0.7), cam=cam_push(1.0, 1.06, 540, 900, 4.6), bg_par=1.0, grade="warm",
                 bloom=0.6, fade_in=0.4, fade_out=0.5)]


# ================================================================ S3 the son takes the throne (11.2-34.2)
def s3():
    hn = hall_night()
    # A1: Shiruyeh in the shadows of the hall, watching his father and Shirin on the throne (narration)
    durA1 = AU.STORM - AU.WANTS

    def midA1(t):
        kq = P(legs="sit", cloak_len=0.6, turn=0.0, gx=0.3, gy=0.1, brow=0.2, furrow=0.1, smile=0.2, armL="relaxed", armR="relaxed",
               blink=blink_at(t, 21), breathe=math.sin(t * 2))
        o = at_neck(KHOSROW_OLD, kq, t, *HALL_KING)
        sq = P(turn=-0.4, gx=-0.8, gy=0.2, smile=0.3, brow=0.4, armL="relaxed", armR="relaxed", blink=blink_at(t, 22), breathe=math.sin(t * 2))
        o += at_feet(SHIRIN, sq, t, 730, 1190, 0.34)
        q = tp([], t, 23, turn=0.35, gx=0.75, gy=-0.05, brow=-0.3, furrow=1.0, smile=0.15 * ease((t - 2.5) / 0.6), armL="relaxed", armR="relaxed",
               wind=0.0)
        return o + at_neck(SHIRUYEH, q, t, 230, 880, 0.85)
    A1 = Shot(durA1, hn, midA1, cam=cam_push(1.0, 1.05, 400, 900, durA1), bg_par=1.0, light=HALLN, grade="night", bloom=0.6, fade_in=0.5,
              fx=[dark_side(110)])

    # A2: the hall at night: his soldiers come in from both sides with spears; the old king rises, Shirin beside him
    durA2 = AU.SEIZE - AU.STORM

    def midA2(t):
        u = ease(min(1.0, t / 2.2))
        rise = ease((t - 0.4) / 0.8)
        kq = P(legs="sit" if rise < 0.5 else "stand", cloak_len=0.6 if rise < 0.5 else 1.0, turn=0.0, gx=lerp(0.3, -0.6, rise), gy=0.0, brow=0.9,
               furrow=-0.3, sad=0.3, armL="relaxed", armR="relaxed", blink=blink_at(t, 24), breathe=math.sin(t * 2))
        x, y, s = HALL_KING
        o = at_neck(KHOSROW_OLD, kq, t, x, y - 40 * rise, s)
        sq = P(turn=-0.4, gx=-0.8, gy=0.0, brow=1.0, furrow=-0.4, sad=0.4, armL="chest", armR="relaxed", blink=blink_at(t, 25), breathe=math.sin(t * 2))
        o += at_feet(SHIRIN, sq, t, 730, 1190, 0.34)
        for k, (x0, x1, y_, side) in enumerate(((-150, 230, 1450, -1), (-260, 120, 1560, -1), (1230, 850, 1450, 1), (1340, 960, 1560, 1))):
            o += guard(t, lerp(x0, x1, u), y_, 0.42 + 0.04 * (y_ > 1500), side, 26 + k, walk=t < 2.2)
        return o
    A2 = Shot(durA2, hn, midA2, cam=cam_push(1.0, 1.04, 540, 1000, durA2), bg_par=1.0, light=HALLN, grade="night", bloom=0.6)

    # B: the old king between the guards: "Shiruyeh… my own son?"
    B = seize_shot(AU.ORDER - AU.SEIZE, AU.SEIZE, 31)
    # C: Shiruyeh close, cold: "I am the king now. Take him to the prison."
    C = order_shot(AU.WITH - AU.ORDER, AU.ORDER, 32)
    # D: Shirin close, firm: "Then take me too. Where he goes, I go."
    LD = L(AU.WITH, "p10s3d")
    D = Shot(AU.LED - AU.WITH, hall_night_blur(8), lambda t: shirin_close(t, LD, 33, x=560, turn=0.25, gx=0.6, gy=0.0, brow=0.3, furrow=0.6, smile=0.0,
                                                                        wind=0.0),
             cam=cam_push(1.0, 1.05, 540, 880, AU.LED - AU.WITH), light=HALLN, grade="night", bloom=0.6, fade_out=0.5)

    # E: the prison tower at night: guards with a torch lead the old king and Shirin in at the door (narration)
    durE = AU.CELL - AU.LED
    camE = cam_push(1.2, 1.26, 540, 1900, durE)

    def midE(t):
        u = ease(min(1.0, t / (durE - 0.6)))
        o = ""
        for k, (S_, dx) in enumerate(((SHIRUYEH_MAN, 230), (SHIRIN, 80), (KHOSROW_PRISONER, -60), (SHIRUYEH_MAN, -210))):
            x = lerp(80 + dx, 520 + dx * 0.35, u)
            y = lerp(1290, 1196, u)
            s_ = lerp(0.3, 0.24, u)
            guard_ = S_ is SHIRUYEH_MAN
            q = P(turn=0.4, gx=0.8, gy=0.1, brow=0.6, furrow=0.3, sad=0.0 if guard_ else 0.5, armR="relaxed",
                  armL=("ik", 150, 260) if guard_ else "relaxed", propL="spear" if guard_ else None, legs="walk", phase=t * 4.2 + k, wind=0.3,
                  blink=blink_at(t, 34 + k))
            if k == 0:
                q.update(armL="hold_lantern", propL="torch")
            o += at_feet(S_, q, t, x, y, s_)
        return o + torch_flame(410, 880, t) + torch_flame(670, 880, t + 0.7)
    torches = [Glow(lambda t, p=p: cam_xy(camE, t, *p), 120, (255, 170, 90), 0.5) for p in ((410, 862), (670, 862))]
    E = Shot(durE, tower(), midE, cam=camE, bg_par=1.0, light=TOWERL, grade="night", bloom=0.6, fade_in=0.4, fade_out=0.6, fx=torches)
    return [A1, A2, B, C, D, E]


# ================================================================ S4 the cell (34.2-69.4)
KP_SEAT = (390, 1450, 0.5)               # the old king sitting on the straw (x, floor y, scale), facing right
SH_SEAT = (705, 1450, 0.48)              # Shirin sitting by him, facing left


def cell_pair(t, kq_kw=None, sq_kw=None, seed=0):
    x, fl, s = KP_SEAT
    kq = dict(legs="sit", turn=0.35, gx=0.7, gy=0.1, brow=0.7, furrow=-0.3, sad=0.5, smile=0.0, armL=("ik", 120, 330), armR=("ik", -120, 330),
              wind=0.0, blink=blink_at(t, seed + 1), breathe=math.sin(t * 2))
    kq.update(kq_kw or {})
    sx, sfl, ss = SH_SEAT
    sq = dict(legs="sit", turn=-0.35, gx=-0.7, gy=0.1, brow=0.6, furrow=-0.3, sad=0.3, smile=0.1, armL=("ik", 120, 330), armR=("ik", -120, 330),
              wind=0.0, blink=blink_at(t, seed + 2), breathe=math.sin(t * 2 + 1))
    sq.update(sq_kw or {})
    return (stone(*LAMP_AT) + seated(KHOSROW_PRISONER, P(**kq), t, x, fl, s) + seated(SHIRIN, P(**sq), t, sx, sfl, ss))


def s4():
    # A: the cell, the clay lamp between them: "You could be free, Shirin. Why do you stay here?"
    LA = L(AU.CELL, "p10s4a")
    durA = AU.GATE - AU.CELL
    camA = cam_push(*CELLK[:2], *CELLK[2:], durA)

    def midA(t):
        kq = tp(LA, t, 41, legs="sit", turn=0.35, gx=0.7, gy=0.1, brow=0.8, furrow=-0.4, sad=0.5, armL=("ik", 120, 330), armR=("ik", -120, 330), wind=0.0)
        o = cell_pair(t, kq_kw=kq, seed=40)
        return o + clay_lamp(LAMP_AT[0], LAMP_AT[1] - 70, 1.0, t)
    lampA = lambda t: cam_xy(camA, t, LAMP_AT[0] + 52, LAMP_AT[1] - 110)
    A = Shot(durA, cell_lit(), midA, cam=camA, bg_par=1.0, light=cell_light(camA), grade="fire", bloom=0.6, fade_in=0.5,
             fx=[Glow(lampA, 200, (255, 180, 100), 0.45)])

    cb = cell_lit(10)
    LAMPC = dict(point=(860, 1250, 1100, 0.5, 1.12, (1.0, 0.6, 0.3)), rim_point=(860, 6), rim_col=(1.0, 0.66, 0.34), rim_str=0.85, ambient=(0.62, 0.6, 0.74))
    LAMPK = dict(point=(220, 1250, 1100, 0.5, 1.12, (1.0, 0.6, 0.3)), rim_point=(220, 6), rim_col=(1.0, 0.66, 0.34), rim_str=0.85, ambient=(0.62, 0.6, 0.74))
    # B: Shirin close: "Once, on a snowy night, I closed my gate to you." "I will never close it again."
    LB = L(AU.GATE, "p10s4b", "p10s4c")
    durB = AU.GIFTS - AU.GATE
    B = Shot(durB, cb, lambda t: shirin_close(t, LB, 42, x=560, turn=-0.3, gx=-0.65, gy=0.05, brow=0.6, furrow=-0.3, sad=0.4,
                                             smile=0.25 * ease((t - 5.6) / 0.6), wind=0.0),
             cam=cam_push(1.0, 1.06, 540, 880, durB), light=LAMPK, grade="fire", bloom=0.6)
    # C: Khosrow close: "My grandfather promised me four gifts… and you were the best one."
    LC = L(AU.GIFTS, "p10s4d")
    durC = AU.SLEEP - AU.GIFTS

    def midC(t):
        q = tp(LC, t, 43, turn=0.3, gx=0.65, gy=0.05, brow=0.9, furrow=-0.5, sad=0.6, smile=0.3 * ease((t - 3.0) / 0.6), armL="relaxed", armR="relaxed",
               wind=0.0)
        return at_neck(KHOSROW_PRISONER, q, t, 540, 1000, 1.05) + tears(KHOSROW_PRISONER, q, 540, 1000, 1.05 * KHOSROW_PRISONER["bs"], t, 3.2, both=False)
    C = Shot(durC, cb, midC, cam=cam_push(1.0, 1.06, 540, 880, durC), light=LAMPC, grade="fire", bloom=0.6)
    # D: Shirin close, tender: "And you were my gift. Sleep now, Khosrow… I'm here."
    LD = L(AU.SLEEP, "p10s4h")
    durD = AU.SHADOW - AU.SLEEP
    D = Shot(durD, cb, lambda t: shirin_close(t, LD, 44, x=560, turn=-0.3, gx=-0.65, gy=0.2, brow=0.6, furrow=-0.4, sad=0.5, smile=0.35, wind=0.0),
             cam=cam_push(1.0, 1.05, 540, 880, durD), light=LAMPK, grade="fire", bloom=0.6, fade_out=0.5)

    # E: night: they sleep sitting side by side, leaning on each other; a dark shadow comes along the wall from the door (narration)
    durE = AU.LAMP - AU.SHADOW
    camE = cam_push(1.35, 1.42, 540, 1900, durE)
    kx, kfl, ks = KP_SEAT

    def midE(t):
        o = cell_pair(t, kq_kw=dict(blink=1.0, tilt=9, nod=12, gy=0.4, sad=0.1, brow=0.2, breathe=math.sin(t * 1.2)),
                      sq_kw=dict(blink=1.0, tilt=-7, nod=10, gy=0.4, sad=0.1, smile=0.05, brow=0.2, breathe=math.sin(t * 1.4)), seed=49)
        flick = 1.0 - 0.35 * max(0.0, math.sin(t * 7.0)) * ease((t - 2.0) / 1.5)
        return o + clay_lamp(LAMP_AT[0], LAMP_AT[1] - 70, flick, t)

    def intruder(t):
        u = ease(t / durE)
        q = P(turn=0.4, gx=0.8, legs="walk", phase=t * 2.6, armL="relaxed", armR="relaxed", wind=0.2)
        return at_feet(SHIRUYEH_MAN, q, t, lerp(-260, 420, u), 1330, lerp(0.8, 1.0, u))
    E = Shot(durE, cell_lit(), midE, cam=camE, bg_par=1.0, light=cell_light(camE, k=0.85), grade="night", bloom=0.5, fade_in=0.4,
             pre_fx=[wall_shadow(camE, intruder)], fx=[Glow(lambda t: cam_xy(camE, t, LAMP_AT[0] + 52, LAMP_AT[1] - 110), 180, (255, 180, 100), 0.4)])

    # F: the lamp close: the flame shivers and goes out; a thread of smoke; the dark (narration: "…and the lamp went out.")
    durF = AU.MORNING - AU.LAMP
    out_t = AU.OUT_T - AU.LAMP
    WX, WY = 540 + 3.4 * (552 - 540), 900 + 3.4 * (892 - 900)            # the wick of the lamp drawn big below: the glow, the light and the smoke start there
    kf = lambda t: max(0.0, 1.0 - ease((t - (out_t - 0.5)) / 0.5)) * (1.0 - 0.3 * max(0.0, math.sin(t * 11)) * ease(t / out_t))

    def midF(t):
        o = f'<g transform="translate(540,900) scale(3.4) translate(-540,-900)">{clay_lamp(500, 900, kf(t), t)}</g>'
        if t > out_t:
            a = t - out_t
            for k in range(6):
                age = a - k * 0.22
                if age > 0:
                    y = WY - 16 - age * 120 - k * 10; x = WX + 20 * math.sin(age * 2.4 + k)
                    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10 + age * 14:.1f}" fill="#9a949a" opacity="{max(0.0, 0.35 - age * 0.12):.2f}"/>'
        return o

    def darkness(im, t):
        a = 0.15 + 0.6 * ease((t - out_t + 0.2) / 0.6)
        im.alpha_composite(Image.new("RGBA", (W, H), (2, 2, 6, int(255 * a))))
    F = Shot(durF, cell(14), midF, cam=cam_push(1.0, 1.04, 540, 800, durF),
             light=dict(point=(WX, WY - 90, 900, 0.5, 1.15, (1.0, 0.6, 0.3)), rim_point=(WX, 6), rim_col=(1.0, 0.66, 0.34)),
             grade="fire", bloom=0.7, fx=[SoftLight(lambda t: (WX, WY - 90), 260, kf, col=(255, 180, 100), a=0.6), darkness])

    # G: dawn: Shirin alone on the straw, her head bowed; his robe folded where he slept (narration)
    durG = AU.S["s5"] - AU.MORNING
    camG = cam_push(1.35, 1.4, 540, 1900, durG)

    def midG(t):
        o = stone(*LAMP_AT) + clay_lamp(LAMP_AT[0], LAMP_AT[1] - 70, 0.0, t)
        o += ('<path d="M 250 1440 C 260 1400, 420 1392, 470 1412 C 480 1430, 470 1452, 450 1458 L 270 1460 C 252 1458, 246 1450, 250 1440 Z" '
              f'fill="#a01c2a" stroke="{OUT}" stroke-width="3"/><path d="M 280 1420 L 450 1426" stroke="#c9a24a" stroke-width="5"/>')
        sx, sfl, ss = SH_SEAT
        q = P(legs="sit", turn=-0.35, gx=-0.7, gy=0.6, sad=1.0, brow=1.0, furrow=-0.6, nod=12, armL="chest", armR=("ik", -120, 330), wind=0.0,
              blink=max(0.4, blink_at(t, 47)), breathe=math.sin(t * 1.6))
        return o + seated(SHIRIN, q, t, sx, sfl, ss)
    G = Shot(durG, cell_dawn(), midG, cam=camG, bg_par=1.0, light=DAWNC, grade="warm", bloom=0.6, fade_in=0.6, fade_out=0.8,
             fx=[Motes(40, 48, (255, 226, 190), (300, 300, 800, 1400), (4, 8), amax=90)])
    return [A, B, C, D, E, F, G]


# ================================================================ S5 the condition, the tomb (69.4-97.2)
def s5():
    # A: the hall by day: Shiruyeh on his father's throne, Shirin in black before him: "Shirin, my father is gone. Now you will be my queen."
    LA = L(AU.PROPOSAL, "p10s5a")
    durA = AU.CONDITION - AU.PROPOSAL

    def midA(t):
        q = tp(LA, t, 51, legs="sit", cloak_len=0.6, turn=0.2, gx=0.5, gy=0.1, brow=-0.2, furrow=0.7, smile=0.2, armL="relaxed",
               armR="offer" if 1.0 < t < 3.4 else "relaxed", wind=0.0)
        o = at_neck(SHIRUYEH_KING, q, t, *HALL_KING)
        sq = P(turn=-0.4, gx=-0.8, gy=0.25, sad=0.8, brow=0.8, furrow=-0.2, smile=0.0, armL="relaxed", armR="relaxed", wind=0.0, blink=blink_at(t, 52),
               breathe=math.sin(t * 2))
        o += shadow(780, 1420, 0.42, col="#3a2a10", a=0.2) + at_feet(SHIRIN_MOURNING, sq, t, 780, 1420, 0.42)
        o += guard(t, 150, 1460, 0.42, -1, 53) + guard(t, 330, 1520, 0.44, -1, 54)
        return o
    A = Shot(durA, hall_day(), midA, cam=cam_push(1.0, 1.06, 560, 1000, durA), light=HALLDAY, sun=SUNBEAM, bloom=0.6, fade_in=0.5)

    # B: Shirin close in black: "First, let me go to Khosrow's tomb… to say goodbye."
    LB = L(AU.CONDITION, "p10s5b")
    durB = AU.AGREE - AU.CONDITION
    B = Shot(durB, hall_day(8), lambda t: shirin_close(t, LB, 55, S=SHIRIN_MOURNING, x=560, turn=-0.3, gx=-0.6, gy=lerp(0.4, 0.0, ease((t - 0.8) / 0.6)),
                                                      brow=0.5, furrow=0.2, sad=0.6, smile=0.0, wind=0.0),
             cam=cam_push(1.0, 1.05, 540, 880, durB), light=HALLDAY, sun=SUNBEAM, bloom=0.6)

    # C: Shiruyeh close on the throne, pleased with himself: "Go, then. And come back to me."
    LC = L(AU.AGREE, "p10s5c")
    durC = AU.CHOICE - AU.AGREE
    C = Shot(durC, hall_close_day(), lambda t: shiruyeh_throne_close(t, LC, 56, gx=0.6, turn=0.25, smile=0.35, brow=0.0, furrow=0.6),
             cam=cam_push(1.0, 1.05, 520, 880, durC), light=HALLDAY, sun=SUNBEAM, bloom=0.6)

    # D: Shirin walks out of the hall; on the throne Shiruyeh watches her go (narration: "But Shirin had already made her choice.")
    durD = AU.GOLD - AU.CHOICE

    def midD(t):
        q = P(legs="sit", cloak_len=0.6, turn=0.25, gx=0.6, gy=0.1, brow=-0.1, furrow=0.6, smile=0.3, armL="relaxed", armR="relaxed",
              blink=blink_at(t, 57), breathe=math.sin(t * 2))
        o = at_neck(SHIRUYEH_KING, q, t, *HALL_KING)
        u = ease(t / durD)
        sq = P(turn=0.4, gx=0.8, gy=0.0, sad=0.5, brow=0.4, furrow=0.3, smile=0.1, armL="relaxed", armR="relaxed", legs="walk", phase=t * 4.0,
               wind=0.2, blink=blink_at(t, 58))
        x = lerp(760, 1180, u)
        o += shadow(x, 1420, 0.42, col="#3a2a10", a=0.2) + at_feet(SHIRIN_MOURNING, sq, t, x, 1420, 0.42)
        return o
    D = Shot(durD, hall_day(), midD, cam=cam_push(1.06, 1.08, 560, 1000, durD), light=HALLDAY, sun=SUNBEAM, bloom=0.6, fade_out=0.3)

    # E: at the gate of her palace: Shirin, dressed in her finest, gives her gold to the poor (narration)
    durE = AU.WALK - AU.GOLD
    camE = cam_push(1.25, 1.28, 540, 1900, durE)
    r = random.Random(1050)
    poor = []
    for k, kind in enumerate(("man", "woman", "man")):
        S_ = random_spec(r, (kind,))
        S_["col"] = r.choice(["#6a5a46", "#5a4a3a", "#7a6a50", "#4a4a40"])
        poor.append(S_)

    def midE(t):
        o = ""
        for k, (S_, x, y, s_) in enumerate(zip(poor, (150, 300, 80), (1720, 1730, 1640), (0.52, 0.55, 0.46))):
            take = ease((t - 0.8 - 0.5 * k) / 0.5)
            q = P(turn=0.4, gx=0.8, gy=0.0, sad=0.3 * (1 - take), smile=0.5 * take, brow=0.6, armL=("ik", 230, 200, "down") if take > 0.2 else "relaxed",
                  armR="relaxed", openL=True, nod=6 * take, blink=blink_at(t, 61 + k), breathe=math.sin(t * 2 + k))
            o += at_feet(S_, q, t, x, y, s_)
        sq = P(turn=-0.35, gx=-0.75, gy=0.15, smile=0.45, brow=0.4, furrow=-0.2, armR="offer", propR="purse", armL="relaxed", wind=0.2,
               blink=blink_at(t, 64), breathe=math.sin(t * 2))
        return o + at_feet(SHIRIN_FINEST, sq, t, 560, 1735, 0.56)
    E = Shot(durE, gate_day(), midE, cam=camE, bg_par=1.0, light=dict(rim=(5, -2), rim_col=(1.0, 0.85, 0.65), ramp=(0, W, 0.92, 1.05),
                                                                      ambient=(1.0, 0.94, 0.9)),
             sun=(900, 600, 900, (0.10, 0.07, 0.03)), bloom=0.6, fade_in=0.3)

    # F: the road to the tomb at dusk: Shirin in white and gold walks up the hill (narration)
    durF = AU.INSIDE - AU.WALK
    path = kbg.TOMB_PATH

    def along(u):
        seg = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
        d = u * sum(seg)
        for i, l in enumerate(seg):
            if d <= l:
                f = d / l
                return lerp(path[i][0], path[i + 1][0], f), lerp(path[i][1], path[i + 1][1], f)
            d -= l
        return path[-1]

    def midF(t):
        u = lerp(0.18, 0.62, t / durF)
        x, y = along(u)
        s_ = 0.14 + 0.11 * max(0.0, min(1.0, (y - 1012) / (1230 - 1012)))      # a person by the door is ~0.14 (the door is 1.5 times her height)
        q = P(turn=0.4, gx=0.8, gy=-0.1, smile=0.2, brow=0.3, armL="relaxed", armR="relaxed", legs="walk", phase=t * 3.4, wind=0.4,
              blink=blink_at(t, 65))
        return shadow(x, y, s_, col="#2a1a20", a=0.2) + at_feet(SHIRIN_FINEST, q, t, x, y, s_)
    F = Shot(durF, tomb("dusk"), midF, cam=cam_push(1.0, 1.05, 540, 900, durF), light=TOMBL, sun=(120, 980, 700, (0.12, 0.06, 0.04)), bloom=0.6,
             fade_in=0.3)

    # G: the tomb's door: she looks back once, goes into the dark, and the door closes (narration)
    durG = AU.FOREVER - AU.INSIDE
    shut = AU.SHUT - AU.INSIDE
    kd = lambda t: ease(min(1.0, max(0.0, (t - (shut - 0.9)) / 0.9)))

    def midG(t):
        go = ease((t - 0.9) / 0.9)
        look = 1 - ease((t - 0.6) / 0.4)
        q = P(turn=lerp(-0.1, 0.45, 1 - look), gx=lerp(-0.2, 0.8, 1 - look), gy=0.0, smile=0.4 * look, brow=0.4, furrow=-0.3, armL="relaxed",
              armR="relaxed", legs="walk" if 0.9 < t < 1.9 else "stand", phase=t * 3.4, wind=0.2, blink=blink_at(t, 66))
        fig = at_feet(SHIRIN_FINEST, q, t, lerp(540, 600, go), lerp(1322, 1296, go), lerp(0.55, 0.46, go))
        o = f'<g opacity="{1 - ease((t - 1.3) / 0.7):.3f}">{fig}</g>' if t < 2.0 else ""
        return o + kbg.tomb_doors(kd(t))
    G = Shot(durG, tomb_close(), midG, cam=cam_push(1.0, 1.04, 540, 900, durG), light=DOORL, sun=(0, 900, 800, (0.10, 0.06, 0.03)), bloom=0.6)

    # H: the tomb at nightfall under the first stars, a thin light at the door (narration: "And Shirin stayed with Khosrow… forever.")
    durH = AU.S["s6"] - AU.FOREVER
    H_ = Shot(durH, tomb("night"), None, cam=cam_push(1.08, 1.0, 540, 900, durH), grade="night", bloom=0.7, fade_out=1.0,
              fx=[Glow(lambda t: (540, 1000), 110, (255, 200, 130), 0.35)])
    return [A, B, C, D, E, F, G, H_]


# ================================================================ S6 the stone lovers, the poet (97.2-117.8, end card 112.6)
def s6():
    # A: Farhad's carving of Khosrow and Shirin on Bisotun at dawn: the light comes over the stone (narration)
    durA = AU.NIZAMI - AU.STONE
    wall = wall_carved()

    def bgA(t):
        x0 = int(lerp(880, 120, ease(t / durA)))
        return wall.crop((x0, 0, x0 + W, H))
    A = Shot(durA, bgA, None, cam=cam_push(1.0, 1.04, 540, 900, durA), grade="warm", bloom=0.6, fade_in=0.6,
             sun=(1000, 300, 1100, (0.14, 0.09, 0.05)),
             fx=[SoftLight(lambda t: (lerp(900, 300, ease(t / durA)), 760), 420, lambda t: 0.55, col=(255, 214, 160), a=0.35),
                 Motes(40, 71, (255, 226, 190), (0, 300, W, 1400), (-6, -4), amax=80)])

    # B: Bisotun at dawn, the road across the great face; the end card follows on the same view (narration: Nizami)
    durB = AU.TOTAL - AU.NIZAMI
    k0, k1, cx, cy = LIFTM
    camB = cam_push(k0, k1 + 0.04, cx, cy, durB)
    B = Shot(durB, mountain_carved("dawn"), lambda t: birds(t, 760, 560, n=5, s=0.8), cam=camB, bg_par=1.0, light=DAWNM, sun=SUN_DAWNM,
             bloom=0.7, fade_out=1.0, pre_fx=[road_fx(camB, lambda t: 0.93, lambda t: 0.0)],
             fx=[Motes(40, 72, (255, 220, 180), (0, 600, W, 1500), (-8, -4), amax=70)])
    return [A, B]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
