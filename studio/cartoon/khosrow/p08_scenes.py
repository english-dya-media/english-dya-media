"""Part 8 · The False News — 2D cartoon. Timing matches khosrow/p08_audio.py
(scene starts s1 0, s2 7.0, s3 11.6, s4 27.8, s5 62.6, s6 87.2; end card 116.0; total 121.2).
New here: the old woman who carries the lie (cast OLD_WOMAN: the rig's `wrinkles`, grey brows, a walking stick), the pick falling on the
rock beside Farhad's boots (pick_insert, on rock_from_above()), the empty ledge at nightfall (nightfall(): the carved ledge of part 7
turning to night), letters (copies of the Leyli & Majnun helpers: Writing, write_insert, pov_letter), Mada'in at dusk with the lamp in the
great arch going out, a snowy night ride (bgs.blizzard) and Shirin's palace in the snow (palace_snow()). Farhad's end is never shown or
described: his pick falls, the mountain goes silent, and we see only the empty ledge with his carving of Shirin. Maryam's death is only told."""
import math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from film import Shot, W, H, ease, lerp, talk_pose, blink_at, cam_push, Motes, Snow, svg_render
from chars import pose, Ctx, FEET, OUT, SKINS, arm_between
from stage import at_neck, at_feet, rider, Glow
import bgs, zbg, lbg, kbg
from cast import *
from p01_scenes import P, tp, cam_xy, cam_svg, hand_at, feet_ik, birds, SoftLight, Sparks, NIGHTM
from p02_scenes import kbgc, shadow, shirin_close, KHOSROW_HORSE, KHOSROW_FAR, mounted2
from p03_scenes import DUSKM, SUN_DUSK
from p04_scenes import khosrow_close, khosrow_on_throne, hall_night, hall_night_blur, HALLN
from p06_scenes import farhad_close, pick_on_shoulder, partial, CURTL, SUN_CURT, lady_close
from p07_scenes import ledge, ledge_carved, mountain_carved, road_fx, SmallSparks, DUSKB, SUN_DUSKB, LIFTM
import p08_audio as AU

INK = "#2a1a12"


def L(t0, *ids):
    """line ids -> [(id, start within a shot that begins at t0)]; a line used twice (the hook) is taken at its use after t0"""
    out = []
    for i in ids:
        all_ = [t for lid, t in AU.LINES if lid == i]
        after = [t for t in all_ if t >= t0 - 0.5]
        out.append((i, (min(after) if after else max(all_)) - t0))
    return out


# ---------------------------------------------------------------- tears (copies of the Leyli & Majnun helpers)
def tear(x, y, t, t0, s=1.0):
    """a tear running down from (x, y) after t0"""
    u = (t - t0) % 2.4 / 2.4 if t > t0 else -1
    if u < 0:
        return ""
    return (f'<path d="M {x:.1f} {y + 70 * u * s:.1f} c {-7 * s:.1f} {12 * s:.1f}, {-7 * s:.1f} {20 * s:.1f}, 0 {22 * s:.1f} c {7 * s:.1f} {-2 * s:.1f}, {7 * s:.1f} {-10 * s:.1f}, 0 {-22 * s:.1f} Z" '
            f'fill="#cfe6ff" opacity="{0.85 * (1 - u):.2f}" stroke="#6a8ab0" stroke-width="1.2"/>')


def eye_xy(S, q, x, yneck, s, side):
    hs = S["hs"]
    hd = 34 if S["kind"] == "boy" else (14 if S["kind"] == "woman" else 0)
    bob = 3 * q.get("breathe", 0.0)
    return x + s * hs * (side * 40 + 12 * q["turn"]), yneck + s * (hd + q["nod"] + 1.4 * bob - 178 * hs)


def tears(S, q, x, yneck, s, t, t0, both=True):
    o = ""
    for k, side in enumerate((-1, 1) if both else (-1,)):
        ex, ey = eye_xy(S, q, x, yneck, s, side)
        o += tear(ex + side * 4 * s, ey + 22 * s, t, t0 + 1.1 * k, 0.75 * s / 1.05 + 0.25)
    return o


# ---------------------------------------------------------------- letters (copies of the Leyli & Majnun helpers, leyli/p06_scenes.py)
def script_row(seed, xr, xl, y, sc=1.0):
    r = random.Random(seed)
    words, dots = [], []
    x = xr
    while x > xl + 20 * sc:
        wl = r.uniform(50, 130) * sc
        xe = max(xl, x - wl)
        ph = r.uniform(0, 6.3)
        pts = []
        xx = x
        while xx > xe:
            k = x - xx
            yy = y + 5 * sc * math.sin(k * 0.17 / sc + ph) * (0.6 + 0.4 * math.sin(k * 0.05 / sc))
            pts.append((xx, yy))
            if r.random() < 0.05:
                pts += [(xx - 1, y - 24 * sc), (xx - 2, yy)]
            if r.random() < 0.035:
                dots.append((xx, y + r.choice((-15, 13)) * sc))
            xx -= 5 * sc
        if r.random() < 0.6:
            pts += [(xe - 6 * sc, y + 10 * sc), (xe - 16 * sc, y + 6 * sc)]
        words.append(pts)
        x = xe - r.uniform(12, 26) * sc
    return words, dots


def quad_at(q, u, v):
    tl, tr, br, bl = q
    top = (lerp(tl[0], tr[0], u), lerp(tl[1], tr[1], u)); bot = (lerp(bl[0], br[0], u), lerp(bl[1], br[1], u))
    return lerp(top[0], bot[0], v), lerp(top[1], bot[1], v)


def paper_svg(q, lw=1.0, fold=True):
    tl, tr, br, bl = q
    o = (f'<path d="M {tl[0]:.1f} {tl[1]:.1f} L {tr[0]:.1f} {tr[1]:.1f} L {br[0]:.1f} {br[1]:.1f} L {bl[0]:.1f} {bl[1]:.1f} Z" fill="#f0e2bc" '
         f'stroke="{OUT}" stroke-width="{2.4 * lw:.1f}"/>')
    if fold:
        for v in (0.34, 0.67):
            a, b = quad_at(q, 0.02, v), quad_at(q, 0.98, v)
            o += f'<path d="M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}" stroke="#c8b088" stroke-width="{2 * lw:.1f}" opacity="0.7"/>'
    return o


class Writing:
    """the rows of a letter on a paper quad; draw(u) shows the writing up to u rows and returns the svg and the pen tip"""
    def __init__(self, q, rows=8, seed=0, sc=1.0, v0=0.12, v1=0.86):
        self.q, self.rows = q, []
        for k in range(rows):
            v = v0 + (v1 - v0) * k / max(1, rows - 1)
            (xr, yr), (xl, yl) = quad_at(q, 0.9, v), quad_at(q, 0.1, v)
            words, dots = script_row(seed * 50 + k, xr, xl, (yr + yl) / 2, sc)
            self.rows.append((words, dots, yr - yl, xr, xl))
        self.sc = sc

    def draw(self, u, back=False, lw=1.0, alpha=0.85):
        o, tip = "", None
        for k, (words, dots, tiltv, xr, xl) in enumerate(self.rows):
            f = 1.0 if k < int(u) else (u - int(u) if k == int(u) else 0.0)
            if f <= 0:
                break
            n_all = sum(len(w) for w in words)
            n = int(f * n_all)
            for w in words:
                if n <= 0:
                    break
                pts = w[:n]
                n -= len(w)
                tilt = lambda x, y: (x, y + tiltv * (x - xl) / max(1, xr - xl) - tiltv / 2)
                pts = [tilt(*p) for p in pts]
                if back:
                    pts = [(xr + xl - x, y) for x, y in pts]
                if len(pts) > 1:
                    o += (f'<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" stroke="{INK}" stroke-width="{2.6 * lw * self.sc:.1f}" '
                          f'fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{alpha:.2f}"/>')
                tip = pts[-1]
            for dx, dy in dots:
                if f >= 1.0 or (tip and dx >= tip[0] and not back):
                    x, y = (xr + xl - dx, dy) if back else (dx, dy)
                    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 * lw * self.sc:.1f}" fill="{INK}" opacity="{alpha:.2f}"/>'
        return o, tip


POV_Q = ((220, 446), (860, 420), (888, 1000), (192, 1014))       # the letter held up in front of the reader (his or her view)


def pov_letter(dur, bgimg, sleeve, cuff, skin, seed, light=None, sun=None, fx=(), grade="warm", fade_in=0.0, fade_out=0.0, cam=None):
    """the reader's view: the open letter held up in two hands (sleeves from the bottom corners), the writing on it"""
    sk = SKINS[skin]
    cam = cam or cam_push(1.0, 1.06, 540, 700, dur)

    def mid(t):
        dy = 6 * math.sin(t * 1.3); dx = 4 * math.sin(t * 0.9)
        q = tuple((x + dx, y + dy) for x, y in POV_Q)
        o = ""
        hands = []
        for sd, (a, b) in ((-1, (q[0], q[3])), (1, (q[1], q[2]))):
            hx, hy = lerp(a[0], b[0], 0.55) + sd * 6, lerp(a[1], b[1], 0.55)
            hands.append((sd, hx, hy))
            ex, ey = (hx + sd * 330, 2080)
            nx, ny = -(ey - hy), (ex - hx)
            nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
            w0, w1 = 70, 120
            sl = [(hx + sd * 40 + nx * w0, hy + 60 + ny * w0), (ex + nx * w1, ey + ny * w1), (ex - nx * w1, ey - ny * w1),
                  (hx + sd * 40 - nx * w0, hy + 60 - ny * w0)]
            o += '<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in sl) + f' Z" fill="{sleeve}" stroke="{OUT}" stroke-width="3.4"/>'
            cx0, cy0 = hx + sd * 40 + (ex - hx) * 0.08, hy + 60 + (ey - hy) * 0.08
            o += (f'<path d="M {cx0 + nx * (w0 + 6):.1f} {cy0 + ny * (w0 + 6):.1f} L {cx0 - nx * (w0 + 6):.1f} {cy0 - ny * (w0 + 6):.1f}" '
                  f'stroke="{cuff}" stroke-width="34" stroke-linecap="round"/>')
            o += (f'<ellipse cx="{hx + sd * 30:.1f}" cy="{hy:.1f}" rx="58" ry="84" fill="{sk[0]}" stroke="{OUT}" stroke-width="3.4"/>'
                  f'<path d="M {hx + sd * 60:.1f} {hy - 60:.1f} C {hx + sd * 76:.1f} {hy - 20:.1f}, {hx + sd * 76:.1f} {hy + 30:.1f}, {hx + sd * 58:.1f} {hy + 66:.1f}" '
                  f'stroke="{sk[1]}" stroke-width="4" fill="none"/>')
        o += (f'<path d="M {q[0][0] + 18:.1f} {q[0][1] + 22:.1f} L {q[1][0] + 18:.1f} {q[1][1] + 22:.1f} L {q[2][0] + 18:.1f} {q[2][1] + 22:.1f} '
              f'L {q[3][0] + 18:.1f} {q[3][1] + 22:.1f} Z" fill="#1a0806" opacity="0.25"/>')
        o += paper_svg(q, lw=1.5) + Writing(q, rows=8, seed=seed, sc=1.3).draw(8)[0]
        for sd, hx, hy in hands:
            o += (f'<ellipse cx="{hx - sd * 22:.1f}" cy="{hy - 8:.1f}" rx="44" ry="26" transform="rotate({sd * 20},{hx - sd * 22:.1f},{hy - 8:.1f})" '
                  f'fill="{sk[0]}" stroke="{OUT}" stroke-width="3.2"/>'
                  f'<ellipse cx="{hx - sd * 46:.1f}" cy="{hy - 10:.1f}" rx="14" ry="11" fill="{sk[2]}" opacity="0.7"/>')
        return o
    return Shot(dur, bgimg, mid, cam=cam, bg_par=0.4, light=light or dict(rim=(0, 0)), sun=sun, fx=list(fx), grade=grade, fade_in=fade_in,
                fade_out=fade_out, bloom=0.4)


def writing_hand(px, py, col, cuff, skin="tan", lift=0.0):
    """a hand writing with a reed pen whose tip is at (px, py); the sleeve comes in from the bottom right"""
    sk = SKINS[skin]
    tx, ty = px, py - 40 * lift
    hx, hy = tx + 96, ty + 104
    ux, uy = 0.66, 0.75
    nx, ny = -uy, ux
    w0, w1, Ln = 62, 84, 1000
    pts = [(hx + ux * 40 + nx * w0, hy + uy * 40 + ny * w0), (hx + ux * Ln + nx * w1, hy + uy * Ln + ny * w1),
           (hx + ux * Ln - nx * w1, hy + uy * Ln - ny * w1), (hx + ux * 40 - nx * w0, hy + uy * 40 - ny * w0)]
    sleeve = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    c0 = (hx + ux * 52 + nx * (w0 + 6), hy + uy * 52 + ny * (w0 + 6)); c1 = (hx + ux * 52 - nx * (w0 + 6), hy + uy * 52 - ny * (w0 + 6))
    shadow_ = (f'<g opacity="0.25" transform="translate(30,26)"><path d="{sleeve}" fill="#1a0806"/>'
               f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="70" ry="54" transform="rotate(-40,{hx:.1f},{hy:.1f})" fill="#1a0806"/></g>')
    return (shadow_ + f'<path d="{sleeve}" fill="{col}" stroke="{OUT}" stroke-width="3.4"/>'
            f'<path d="M {pts[0][0]:.1f} {pts[0][1]:.1f} L {pts[1][0]:.1f} {pts[1][1]:.1f}" stroke="#000" stroke-width="18" opacity="0.18"/>'
            f'<path d="M {c0[0]:.1f} {c0[1]:.1f} L {c1[0]:.1f} {c1[1]:.1f}" stroke="{cuff}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M {tx:.1f} {ty:.1f} L {hx + 24:.1f} {hy + 2:.1f}" stroke="#a8743a" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M {tx:.1f} {ty:.1f} L {tx + 14:.1f} {ty + 16:.1f}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<ellipse cx="{hx + 4:.1f}" cy="{hy + 2:.1f}" rx="66" ry="50" transform="rotate(-40,{hx + 4:.1f},{hy + 2:.1f})" fill="{sk[0]}" stroke="{OUT}" stroke-width="3.4"/>'
            f'<path d="M {hx - 40:.1f} {hy - 10:.1f} C {hx - 30:.1f} {hy + 20:.1f}, {hx - 6:.1f} {hy + 38:.1f}, {hx + 22:.1f} {hy + 44:.1f}" stroke="{sk[1]}" stroke-width="4" fill="none"/>'
            f'<ellipse cx="{hx - 26:.1f}" cy="{hy - 26:.1f}" rx="26" ry="17" transform="rotate(-40,{hx - 26:.1f},{hy - 26:.1f})" fill="{sk[2]}" stroke="{OUT}" stroke-width="3"/>')


PAPER_Q = ((190, 370), (900, 340), (940, 960), (150, 990))      # the letter lying on the rug in the insert


def write_insert(dur, bgimg, col, cuff, skin, seed, rows0=2.0, rows1=4.6, light=None, sun=None, fx=(), grade="warm", fade_in=0.0,
                 fade_out=0.0, shadow_col="#1a0806"):
    """a hand writing a letter on a sheet, seen from above: the rows from rows0 to rows1 are written during the shot (right to left)"""
    wr = Writing(PAPER_Q, rows=8, seed=seed, sc=1.25)
    cam = cam_push(1.0, 1.05, 540, 700, dur)

    def mid(t):
        u = lerp(rows0, rows1, min(1.0, t / (dur - 0.4)))
        ink, tip = wr.draw(u)
        sh = (f'<path d="M {PAPER_Q[0][0] + 16} {PAPER_Q[0][1] + 20} L {PAPER_Q[1][0] + 16} {PAPER_Q[1][1] + 20} L {PAPER_Q[2][0] + 16} {PAPER_Q[2][1] + 20} '
              f'L {PAPER_Q[3][0] + 16} {PAPER_Q[3][1] + 20} Z" fill="{shadow_col}" opacity="0.3"/>')
        o = sh + paper_svg(PAPER_Q, lw=1.4) + ink
        if tip is None:
            tip = quad_at(PAPER_Q, 0.9, 0.12)
        frac = u - int(u)
        lift = 1.0 if frac > 0.97 or frac < 0.02 else 0.0
        wob = 3 * math.sin(t * 23) + 2 * math.sin(t * 37)
        return o + writing_hand(tip[0] + wob, tip[1] + wob * 0.4, col, cuff, skin, lift=lift)
    return Shot(dur, bgimg, mid, cam=cam, bg_par=1.0, light=light or dict(rim=(0, 0)), sun=sun, fx=list(fx), grade=grade, fade_in=fade_in,
                fade_out=fade_out, bloom=0.4)


# ---------------------------------------------------------------- backgrounds of this part
def rock_from_above():
    """the rock of the ledge seen from above at dusk, for the insert of the falling pick: rough stone warmed by the sunset, cracks, chips
    of stone from his work"""
    def build():
        f = 0.45 * kbg._noise(W, H, 220, 8201) + 0.3 * kbg._noise(W, H, 60, 8202) + 0.17 * kbg._noise(W, H, 14, 8203) + 0.08 * kbg._noise(W, H, 3, 8204)
        yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
        base = np.array((206, 142, 108), np.float32) / 255
        a = base[None, None, :] * (0.8 + 0.4 * (f - 0.5))[..., None] * (1.06 - 0.32 * yy)[..., None]
        im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
        d = ImageDraw.Draw(im, "RGBA")
        r = random.Random(8205)
        for k in range(9):                                                # cracks
            x, y = r.uniform(0, W), r.uniform(0, H)
            pts = [(x, y)]
            for j in range(9):
                x += r.uniform(-40, 40); y += r.uniform(20, 70); pts.append((x, y))
            d.line(pts, fill=(70, 36, 28, 150), width=3)
        for k in range(160):                                              # chips of stone from his work
            x, y = r.uniform(0, W), r.uniform(200, 1600); s_ = r.uniform(5, 16)
            d.polygon([(x, y), (x + s_, y - s_ * 0.6), (x + s_ * 1.6, y + s_ * 0.3)], fill=(222, 170, 136, 230), outline=(90, 50, 38, 255))
        return im
    return kbgc("rock_from_above_dusk2", build)


def nightfall(k):
    """the carved ledge of part 7 at dusk (k 0) turning into a moonless night (k 1)"""
    dusk = ledge_carved("dusk")

    def build():
        a = np.asarray(dusk.convert("RGB"), np.float32) / 255
        a = a * np.array([0.30, 0.33, 0.52], np.float32)
        return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    night = kbgc("bisotun_dusk_carved_night", build)
    return Image.blend(dusk, night, k)


def palace_snow():
    """Shirin's small palace on the plain (zbg.plain) on a snowy night: the plain white with snow, a pale moon where the sun was, a warm
    light in the gate"""
    def build():
        base = kbgc("zh_plain", zbg.plain).convert("RGB")
        a = np.asarray(base, np.float32) / 255
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        ground = np.clip((yy - 890) / 30, 0, 1)[..., None]
        lum = a.mean(2, keepdims=True)
        snow = np.array([0.88, 0.92, 1.0], np.float32) * (0.62 + 0.38 * lum)
        a = a * (1 - 0.8 * ground) + snow * 0.8 * ground
        a = a * np.array([0.32, 0.36, 0.56], np.float32)
        g = np.clip(1 - np.sqrt((xx - 680) ** 2 + (yy - 980) ** 2) / 300, 0, 1) ** 2
        a = a + g[..., None] * np.array([0.9, 0.55, 0.22], np.float32) * 0.55
        return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    return kbgc("palace_snow_night", build)


def hall(blur=0):
    return kbgc("curtain_hall", kbg.curtain_hall, blur)


# ---------------------------------------------------------------- people
def old_q(lines, t, seed, **kw):
    base = dict(turn=0.3, gx=0.6, gy=0.05, nod=8, brow=0.5, furrow=0.4, smile=0.0, armL="relaxed", armR="relaxed", wind=0.3)
    base.update(kw)
    return tp(list(lines), t, seed, **base)


def old_close(t, lines, seed, x=560, y=990, s=1.22, **kw):
    return at_neck(OLD_WOMAN, old_q(lines, t, seed, **kw), t, x, y, s)


STICK_R = ("ik", -190, 520)          # the old woman's walking stick in her armR (a person facing right; mirror for facing left)


def old_walking(t, x, y, s, walk=True, face=1, seed=0, **kw):
    """the old woman with her stick, bent a little, walking (face 1: to the right, -1: to the left)"""
    base = dict(legs="walk" if walk else "stand", phase=t * 3.2 + seed, turn=0.35 * face, gx=0.7 * face, gy=0.2, nod=10, brow=0.4,
                furrow=0.5, armR=STICK_R if face > 0 else "relaxed", propR="staff" if face > 0 else None,
                armL=("ik", 190, 520) if face < 0 else "relaxed", propL="staff" if face < 0 else None, wind=0.4,
                blink=blink_at(t, seed), breathe=math.sin(t * 2))
    base.update(kw)
    return at_feet(OLD_WOMAN, P(**base), t, x, y, s)


def shirin_hall_close(t, lines, seed, **kw):
    base = dict(turn=-0.25, gx=-0.6, gy=0.0, smile=0.0, brow=0.6, furrow=-0.2, armL="relaxed", armR="relaxed", wind=0.0)
    base.update(kw)
    return shirin_close(t, lines, seed, x=560, **base)


# ================================================================ S1 the hook (0-7.0): the lie
def s1():
    db = ledge_carved("dusk", 8)
    LA = L(0.0, "p8s4d")
    A = Shot(AU.HOOK_F, db, lambda t: old_close(t, LA, 11, turn=0.3, gx=0.65, sad=0.45, brow=0.8, furrow=-0.2, smile=0.05,
                                                tilt=3 * math.sin(t * 2.2) * ease((t - 1.4) / 0.4)),
             cam=cam_push(1.0, 1.05, 560, 860, AU.HOOK_F), light=DUSKB, sun=SUN_DUSKB, bloom=0.7, fade_in=0.4)
    B = Shot(AU.S["s2"] - AU.HOOK_F, db, lambda t: farhad_close(t, [], 12, x=600, turn=-0.3, gx=-0.7, gy=0.0, brow=1.0, furrow=-0.7, sad=0.6,
                                                                 mouth_o=0.25, blink=0.0, wind=0.5),
             cam=cam_push(1.0, 1.06, 560, 860, AU.S["s2"] - AU.HOOK_F), light=DUSKB, sun=SUN_DUSKB, bloom=0.7, fade_out=0.6)
    return [A, B]


# ================================================================ S2 title (7.0-11.6): Bisotun at dusk, the road far across the face
def s2():
    k0, k1, cx, cy = LIFTM
    cam = cam_push(1.08, 1.13, 600, 1900, 4.6)
    return [Shot(4.6, mountain_carved("dusk"), lambda t: birds(t, 700, 560, n=5, s=0.8), cam=cam, bg_par=1.0, light=DUSKB, sun=SUN_DUSKB,
                 bloom=0.7, fade_in=0.4, fade_out=0.5, pre_fx=[road_fx(cam, lambda t: 0.93, lambda t: 0.0)],
                 fx=[Motes(40, 801, (255, 210, 170), (0, 600, W, 1500), (-8, -4), amax=70)])]


# ================================================================ S3 Khosrow's hall at night (11.6-27.8)
def s3():
    hn = hall_night()
    hnb = hall_night_blur(8)
    # A: the courtier brings in the old woman; she hobbles with her stick before the throne (narration)
    durA = AU.GREED - AU.ENTER

    def midA(t):
        u = ease(t / 4.2)
        x = lerp(1150, 780, u)
        cq = P(turn=0.45, gx=0.8, gy=0.0, smile=0.35, brow=0.3, furrow=0.6, armL="chest", armR="relaxed", wind=0.0, blink=blink_at(t, 31),
               breathe=math.sin(t * 2))
        o = khosrow_on_throne(t, 32, gx=lerp(0.1, 0.55, ease((t - 1.0) / 0.6)), gy=0.15, brow=0.0, furrow=0.8, smile=0.0)
        o += at_feet(COURTIER, cq, t, 330, 1420, 0.37)
        o += old_walking(t, x, 1450, 0.4, walk=t < 4.2, face=-1, seed=33, smile=0.25)
        return o
    A = Shot(durA, hn, midA, cam=cam_push(1.0, 1.08, 600, 1000, durA), bg_par=1.0, light=HALLN, grade="night", bloom=0.6, fade_in=0.5)

    # B: the old woman close, greedy: "Gold, my king? For gold, I'll say anything you like."
    LB = L(AU.GREED, "p8s3b")
    B = Shot(AU.ORDER - AU.GREED, hnb, lambda t: old_close(t, LB, 34, turn=-0.3, gx=-0.65, gy=-0.15, smile=0.6, brow=0.9, furrow=0.3,
                                                         armL="chest", armR="chest", nod=6),
             cam=cam_push(1.0, 1.05, 540, 860, AU.ORDER - AU.GREED), light=HALLN, grade="night", bloom=0.6)

    # C: Khosrow close, cold: "Go to Bisotun. Tell the stone-cutter… that Shirin is dead."
    LC = L(AU.ORDER, "p8s3c")
    durC = AU.CLIMB - AU.ORDER
    C = Shot(durC, hnb, lambda t: khosrow_close(t, LC, 35, gx=0.55, gy=0.0, brow=lerp(-0.4, -1.0, ease((t - 3.0) / 0.6)),
                                                furrow=lerp(1.2, 2.0, ease((t - 3.0) / 0.6)), smile=-0.2, turn=0.2),
             cam=cam_push(1.0, 1.08, 540, 880, durC), light=HALLN, grade="night", bloom=0.6, fade_out=0.6)
    return [A, B, C]


# ================================================================ S4 Bisotun at dusk (27.8-62.6)
FE = (840, kbg.BIS_LEDGE, 0.3)       # Farhad by his carving at the foot of the face (as in part 7)


def s4():
    # A: the old woman climbs the path up the mountain, slowly, with her stick (narration); far blows of the pick
    durA = AU.MEET - AU.CLIMB
    camA = cam_push(1.26, 1.32, 560, 1900, durA)
    path = kbg.BISM_PATH[-4:]

    def midA(t):
        x, y = partial(path, ease(t / durA) * 0.92)[-1]
        return old_walking(t, x, y, 0.06, face=1, seed=41)
    A = Shot(durA, mountain_carved("dusk"), midA, cam=camA, bg_par=1.0, light=DUSKB, sun=SUN_DUSKB, bloom=0.7, fade_in=0.4,
             pre_fx=[road_fx(camA, lambda t: 0.93, lambda t: 0.0)])

    # B: the ledge: Farhad by his carving; the old woman comes along the ledge: "Young man! Why do you work so hard?"
    lday = ledge_carved("dusk")
    LB = L(AU.MEET, "p8s4b")
    durB = AU.FOR_HER - AU.MEET
    arrive = 1.8

    def midB(t):
        x = lerp(-120, 320, ease(min(1.0, t / arrive)))
        oq = old_q(LB, t, 42, turn=0.35, gx=0.75, gy=-0.1, smile=0.2, brow=0.7, armR=STICK_R, propR="staff", armL="raise" if 2.2 < t < 3.4 else "relaxed",
                   openL=True, legs="walk" if t < arrive else "stand", phase=t * 3.2)
        o = shadow(x, kbg.BIS_LEDGE, 0.3, col="#2a1414", a=0.2) + at_feet(OLD_WOMAN, oq, t, x, kbg.BIS_LEDGE, 0.3)
        turn_ = ease((t - 1.0) / 0.5)
        fq = P(turn=lerp(0.4, -0.4, turn_), gx=lerp(0.8, -0.8, turn_), gy=lerp(-0.45, 0.0, turn_), brow=0.6, furrow=-0.2, smile=0.15,
               armR="relaxed", armL="relaxed", propR=("pick", 6), wind=0.5, blink=blink_at(t, 43), breathe=math.sin(t * 2))
        fx_, fy_, fs_ = FE
        return o + shadow(fx_, fy_, fs_, col="#2a1414", a=0.2) + at_feet(FARHAD, fq, t, fx_, fy_, fs_)
    B = Shot(durB, lday, midB, cam=cam_push(1.0, 1.06, 560, 1000, durB), bg_par=1.0, light=DUSKB, sun=SUN_DUSKB, bloom=0.7)

    db = ledge_carved("dusk", 8)
    # C: Farhad close, gently: "For Shirin. This road is for her."
    LC = L(AU.FOR_HER, "p8s4c")
    C = Shot(AU.LIE - AU.FOR_HER, db, lambda t: farhad_close(t, LC, 44, x=600, turn=-0.3, gx=lerp(-0.7, 0.4, ease((t - 1.4) / 0.4)) if t < 2.4 else -0.7,
                                                              gy=-0.05, smile=0.35, brow=0.6, furrow=-0.3, wind=0.5),
             cam=cam_push(1.0, 1.05, 560, 860, AU.LIE - AU.FOR_HER), light=DUSKB, sun=SUN_DUSKB, bloom=0.7)

    # D: the old woman close, with false sorrow: "Shirin? Haven't you heard? Shirin is dead."
    LD = L(AU.LIE, "p8s4d")
    D = Shot(AU.BREAK - AU.LIE, db, lambda t: old_close(t, LD, 45, turn=0.3, gx=0.65, sad=0.45, brow=0.8, furrow=-0.2, smile=0.0,
                                                         tilt=3 * math.sin(t * 2.2) * ease((t - 1.6) / 0.4)),
             cam=cam_push(1.0, 1.05, 560, 860, AU.BREAK - AU.LIE), light=DUSKB, sun=SUN_DUSKB, bloom=0.7)

    # E: Farhad close, his heart breaking: "Dead…? No… Shirin…"; tears
    LE = L(AU.BREAK, "p8s4e")
    durE = AU.DROP - AU.BREAK

    def midE(t):
        q = tp(LE, t, 46, turn=-0.3, gx=-0.6, gy=lerp(0.0, 0.5, ease((t - 2.4) / 0.8)), brow=1.0, furrow=-0.8, sad=1.0, smile=0.0,
               armL="relaxed", armR="relaxed", wind=0.6)
        return at_neck(FARHAD, q, t, 600, 1010, 0.92) + tears(FARHAD, q, 600, 1010, 0.92 * FARHAD["bs"], t, 1.6)
    E = Shot(durE, db, midE, cam=cam_push(1.0, 1.08, 560, 860, durE), light=DUSKB, sun=SUN_DUSKB, bloom=0.7)

    # F: insert from above: the pick falls from his hand onto the rock beside his boots; a puff of dust; then stillness (narration)
    ra = rock_from_above()
    durF = AU.SILENT - AU.DROP
    hit = AU.DROP_T - AU.DROP

    def boots(x, y, s=1.0):
        o = ""
        for dx in (-120, 120):
            bx = x + dx * s
            o += (f'<path d="M {bx - 70 * s:.1f} -40 L {bx + 70 * s:.1f} -40 L {bx + 66 * s:.1f} {y - 60 * s:.1f} L {bx - 66 * s:.1f} {y - 60 * s:.1f} Z" '
                  f'fill="{FARHAD["trousers"]}" stroke="{OUT}" stroke-width="4"/>'
                  f'<path d="M {bx - 74 * s:.1f} {y - 70 * s:.1f} C {bx - 84 * s:.1f} {y + 40 * s:.1f}, {bx + 84 * s:.1f} {y + 40 * s:.1f}, {bx + 74 * s:.1f} {y - 70 * s:.1f} Z" '
                  f'fill="{FARHAD["boots"]}" stroke="{OUT}" stroke-width="4"/>')
        return o

    def pick_svg(x, y, ang, s=1.0):
        return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
                f'<path d="M -330 0 L 330 0" stroke="{OUT}" stroke-width="30" stroke-linecap="round"/><path d="M -330 0 L 330 0" stroke="#7a5030" stroke-width="20" stroke-linecap="round"/>'
                f'<path d="M 300 -150 C 360 -60, 360 60, 300 150 L 340 150 C 400 60, 400 -60, 340 -150 Z" fill="#8e949e" stroke="{OUT}" stroke-width="6"/></g>')

    def midF(t):
        o = boots(470, 330, 1.0)
        if t < hit:
            u = t / hit
            x, y, ang = lerp(760, 600, u), lerp(-260, 860, u * u), lerp(-70, -8, u)
            o += pick_svg(x, y, ang, lerp(1.25, 1.0, u))
        else:
            b = t - hit
            bounce = 26 * max(0.0, math.sin(min(math.pi, b * 9))) * math.exp(-b * 3)
            o += f'<ellipse cx="610" cy="{884:.1f}" rx="300" ry="40" fill="#2a1010" opacity="0.25"/>'
            o += pick_svg(600, 860 - bounce, -8 + 4 * math.exp(-b * 4) * math.sin(b * 20), 1.0)
        return o
    camF = cam_push(1.0, 1.04, 540, 700, durF)
    F = Shot(durF, ra, midF, cam=camF, light=dict(rim=(0, 0), ambient=(1.0, 0.92, 0.88)), sun=(200, 200, 1000, (0.12, 0.06, 0.03)), bloom=0.6,
             fx=[Dust(hit, cam_xy(camF, hit, 600, 880), 47, n=16, col=(196, 140, 110))])

    # G: the ledge at nightfall: nobody; the pick lying on the stone, Shirin carved in the rock; the light goes (narration)
    durG = AU.NEWS - AU.SILENT

    def bgG(t):
        return nightfall(ease(t / (durG - 1.0)))

    def midG(t):
        return (f'<g transform="translate(640,{kbg.BIS_LEDGE - 4}) rotate(-6) scale(0.22)">'
                f'<path d="M -330 0 L 330 0" stroke="{OUT}" stroke-width="30" stroke-linecap="round"/><path d="M -330 0 L 330 0" stroke="#7a5030" stroke-width="20" stroke-linecap="round"/>'
                f'<path d="M 300 -150 C 360 -60, 360 60, 300 150 L 340 150 C 400 60, 400 -60, 340 -150 Z" fill="#8e949e" stroke="{OUT}" stroke-width="6"/></g>')
    camG = cam_push(1.0, 1.18, 760, 1000, durG)
    G = Shot(durG, bgG, midG, cam=camG, bg_par=1.0, light=dict(ambient=(0.8, 0.72, 0.8), rim=(0, 0)), bloom=0.6, fade_out=1.2,
             fx=[Motes(30, 802, (220, 210, 255), (0, 300, W, 1400), (-20, -4), amax=50)])
    return [A, B, C, D, E, F, G]


class Dust:
    """a puff of dust at pos (screen) at t0"""
    def __init__(self, t0, pos, seed=0, n=14, col=(214, 170, 130)):
        r = random.Random(seed)
        self.t0, self.pos, self.col = t0, pos, col
        self.p = [(r.uniform(-1, 1), r.uniform(-0.8, 0.1), r.uniform(18, 40)) for _ in range(n)]

    def __call__(self, im, t):
        age = t - self.t0
        if not (0 <= age < 1.8):
            return
        x0, y0 = self.pos
        d = ImageDraw.Draw(im, "RGBA")
        for vx, vy, rr in self.p:
            x = x0 + vx * 200 * age ** 0.6; y = y0 + vy * 100 * age ** 0.6
            R = 0.5 * rr * (0.5 + age)
            d.ellipse((x - R, y - R * 0.7, x + R, y + R * 0.7), fill=self.col + (int(60 * (1 - age / 1.8)),))


# ================================================================ S5 Shirin's hall (62.6-87.2)
def s5():
    hl = hall()
    hb = hall(8)
    # A: Lady A comes in to Shirin with the news: "My queen… the stone-cutter, Farhad… is gone."
    LA = L(AU.NEWS, "p8s5a")
    durA = AU.WEEP - AU.NEWS

    def midA(t):
        u = ease(min(1.0, t / 1.6))
        lx = lerp(-80, 300, u)
        lq = tp(LA, t, 51, turn=0.35, gx=0.75, gy=0.1, sad=0.5, brow=0.7, furrow=-0.2, armL="chest", armR="relaxed", legs="walk" if t < 1.6 else "stand",
                phase=t * 4.0, wind=0.0, nod=6)
        k = ease((t - 2.2) / 0.6)
        sq = P(turn=-0.35, gx=-0.75, gy=lerp(0.0, 0.3, k), brow=lerp(0.4, 1.0, k), furrow=lerp(0.0, -0.6, k), sad=0.8 * k, smile=0.0,
               armL="relaxed", armR="chest" if k > 0.5 else "relaxed", wind=0.0, blink=blink_at(t, 52), breathe=math.sin(t * 2))
        return (shadow(lx, 1600, 0.52, col="#3a1a10", a=0.25) + at_feet(LADY_A, lq, t, lx, 1600, 0.52)
                + shadow(700, 1610, 0.56, col="#3a1a10", a=0.25) + at_feet(SHIRIN, sq, t, 700, 1610, 0.56))
    A = Shot(durA, hl, midA, cam=cam_push(1.0, 1.06, 560, 1150, durA), light=CURTL, sun=SUN_CURT, bloom=0.7, fade_in=0.5)

    # B: Shirin close, in tears: "He gave me everything… and I gave him nothing."
    LB = L(AU.WEEP, "p8s5b")
    durB = AU.LETTER - AU.WEEP

    def midB(t):
        q = tp(LB, t, 53, turn=-0.25, gx=-0.5, gy=0.35, sad=1.0, brow=1.0, furrow=-0.7, smile=0.0, armL="relaxed", armR="chest", wind=0.0)
        return at_neck(SHIRIN, q, t, 560, 1000, 1.05) + tears(SHIRIN, q, 560, 1000, 1.05 * SHIRIN["bs"], t, 0.6)
    B = Shot(durB, hb, midB, cam=cam_push(1.0, 1.06, 540, 860, durB), light=CURTL, sun=SUN_CURT, bloom=0.7)

    # C: a messenger holds out Khosrow's letter; Shirin reaches for it (narration)
    durC = AU.READ - AU.LETTER

    def midC(t):
        mq = P(turn=-0.4, gx=-0.8, gy=0.1, brow=0.4, furrow=0.3, nod=8, armR=("ik", -330, 170, "down"), propR="scroll", armL="relaxed", wind=0.0,
               blink=blink_at(t, 54), breathe=math.sin(t * 2))
        reach = ease((t - 1.2) / 0.6)
        sq = P(turn=0.35, gx=0.75, gy=0.2, sad=0.6, brow=0.8, furrow=-0.3, armL=arm_between(SHIRIN, "relaxed", ("ik", 330, 190, "auto"), reach, 1), armR="relaxed",
               openL=reach > 0.3, wind=0.0, blink=blink_at(t, 55), breathe=math.sin(t * 2))
        return (shadow(330, 1610, 0.56, col="#3a1a10", a=0.25) + at_feet(SHIRIN, sq, t, 330, 1610, 0.56)
                + shadow(760, 1600, 0.55, col="#3a1a10", a=0.25) + at_feet(MESSENGER, mq, t, 760, 1600, 0.55))
    C = Shot(durC, hl, midC, cam=cam_push(1.12, 1.18, 560, 1300, durC), bg_par=1.0, light=CURTL, sun=SUN_CURT, bloom=0.7)

    # D: her view of the letter, in Khosrow's voice: "I hear your stone-cutter is gone. Don't cry for him… the world is full of stone-cutters."
    D = pov_letter(AU.COLD - AU.READ, hb, SHIRIN["col"], SHIRIN["cuff"], SHIRIN["skin"], 81, light=CURTL, sun=SUN_CURT)

    # E: Shirin close, hurt: "How cold your heart is, Khosrow."
    LE = L(AU.COLD, "p8s5e")
    durE = AU.MARYAM - AU.COLD
    E = Shot(durE, hb, lambda t: shirin_hall_close(t, LE, 56, gx=-0.4, gy=0.1, sad=0.5, brow=-0.2, furrow=1.0, smile=-0.2),
             cam=cam_push(1.0, 1.05, 540, 860, durE), light=CURTL, sun=SUN_CURT, bloom=0.7, fade_out=0.6)
    return [A, B, C, D, E]


# ================================================================ S6 Maryam, the answer, the snowy night (87.2-121.2, end card 116.0)
def s6():
    # A: Mada'in at dusk: the lamp in the great arch goes out (narration: Maryam fell ill and passed away)
    md = kbgc("madain_dusk", lambda: kbg.madain("dusk"))
    md_out = kbgc("madain_dusk_nolamp", lambda: kbg.madain("dusk", lamp=False))
    durA = AU.WRITE - AU.MARYAM
    lamp = (540, 836)
    out_t = 4.2
    k = lambda t: 1 - ease((t - out_t) / 0.5)

    def midA(t):
        return birds(t, 820, 520, n=5, s=0.7)

    def bgA(t):
        return md if k(t) > 0.999 else md_out if k(t) < 0.001 else Image.blend(md_out, md, k(t))
    camA = cam_push(1.0, 1.1, 540, 900, durA)
    A = Shot(durA, bgA, midA, cam=camA, bg_par=1.0, light=DUSKM, sun=SUN_DUSK, bloom=0.6, fade_in=0.5,
             fx=[SoftLight(lambda t: cam_xy(camA, t, *lamp), 160, k, col=(255, 200, 120), a=0.6)])

    # B: Shirin's hand writes her letter by lamplight (narration)
    rug = kbgc("rug_close", lbg.rug_close)
    B = write_insert(AU.READ2 - AU.WRITE, rug, SHIRIN["col"], SHIRIN["cuff"], SHIRIN["skin"], 82, rows0=0.5, rows1=4.2,
                     light=dict(rim=(0, 0)), grade="fire")

    # C: Khosrow's view of her letter, in her voice: "I hear your queen is gone. Don't cry for her… the world is full of queens."
    hnb = hall_night_blur(8)
    C = pov_letter(AU.WORDS - AU.READ2, hnb, KHOSROW_KING["col"], KHOSROW_KING["cuff"], KHOSROW_KING["skin"], 83, light=HALLN, grade="night")

    # D: Khosrow close, ashamed, a sad smile: "My own words… she sent my own words back to me."
    LD = L(AU.WORDS, "p8s6d")
    durD = AU.RIDE - AU.WORDS
    D = Shot(durD, hnb, lambda t: khosrow_close(t, LD, 84, gx=0.2 if t < 1.6 else -0.3, gy=0.35, brow=0.7, furrow=-0.2, sad=0.5,
                                                smile=0.15 * ease((t - 2.6) / 0.6), turn=0.15),
             cam=cam_push(1.0, 1.06, 540, 880, durD), light=HALLN, grade="night", bloom=0.6, fade_out=0.5)

    # E: the snowy night: Khosrow rides alone through the storm (narration)
    bl = kbgc("blizzard", bgs.blizzard)
    durE = AU.END_CARD - AU.RIDE

    def midE(t):
        x = lerp(120, 760, t / durE)
        q = P(turn=0.45, gx=0.8, gy=0.0, brow=0.6, furrow=0.6, smile=0.0, armL="forward", armR="forward", wind=1.0, blink=blink_at(t, 85))
        return mounted2(KHOSROW_KING, q, t, x, 1330, 0.72, gait="walk", seed=3, far_col=KHOSROW_FAR, **KHOSROW_HORSE)
    E = Shot(durE, bl, midE, cam=cam_push(1.0, 1.05, 560, 1150, durE), light=dict(rim=(0, -3), rim_col=(0.7, 0.8, 1.0), ambient=(0.62, 0.68, 0.9)),
             grade="night", bloom=0.5, fade_in=0.4, fx=[Snow(800, 86, 320, (240, 520), (1.4, 5.0))])

    # F: the end card over Shirin's palace in the snow, a warm light in its gate
    ps = palace_snow()
    durF = AU.TOTAL - AU.END_CARD
    F = Shot(durF, ps, None, cam=cam_push(1.0, 1.06, 680, 1000, durF), grade="night", bloom=0.6, fade_in=0.4, fade_out=1.0,
             fx=[Snow(500, 87, -120, (160, 360), (1.2, 4.0)), Glow(lambda t: (680, 990), 200, (255, 190, 110), 0.4)])
    return [A, B, C, D, E, F]


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}
