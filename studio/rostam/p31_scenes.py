"""Part 31 (Bows and Arrows; row 16 of OUTLINE.md, first half): every shot as a shadow-play scene.

Importing this module imports p30_scenes (and through it parts 15-29's helpers) and registers part 31's shots.
New here, to reuse (part 32 imports them): field31() (field29 with the light running on into sunset and dusk: dusk 0..1
lowers and reddens the sun, darkens the sky and the plain, fires 0..1 lights the two camps), two31() / close31()
(two30 / close29 on that field), gallop31() (a rider galloping close to the left or the right in any light), glance()
(an arrow that strikes armour and falls away), mace_in() (an arm and a heavy mace swinging into the frame from the upper
right onto a point: a blow seen on the one who is struck), grip() (the two riders locked, each holding the other's belt,
their horses' heads lowered so the riders stay clear), host() (foot soldiers of one army scattering before a rider, some
falling), gallows_throne() (the vision of 'a gallows and a throne').
The light runs from late afternoon to nightfall over the part (WARM, DUSK). Line timings come from p31/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, limb, W, H
from puppets import person, horse
import sets as S
import p15_scenes as M
import p16_scenes as P16
import p17_scenes as Q17
import p28_scenes as V
import p29_scenes as R
import p30_scenes as R30
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, Scroller, tufts_list
from p05_scenes import register
from p07_scenes import LN
from p09_scenes import bow_string
from p11_scenes import COLT, throne
from p13_scenes import cuts
from p26_scenes import fallen

GOLDR, MID = R.GOLDR, R.MID
rakhsh, colt = R.rakhsh, Q17.colt
pr, ps, tired, strike, sparks = R30.pr, R30.ps, R30.tired, R30.strike, R30.sparks
P = "p31"
WARM = {"S01": 0.7, "S02": 0.62, "S03": 0.66, "S04": 0.7, "S05": 0.78, "S06": 0.88, "S07": 0.95, "S08": 1.0}
DUSK = {"S01": 0.0, "S02": 0.0, "S03": 0.0, "S04": 0.0, "S05": 0.05, "S06": 0.2, "S07": 0.38, "S08": 0.55}


# ------------------------------------------------------------------ the field from late afternoon to nightfall
def sky31(c, warm, dusk, y1, x0=-600, x1=1700):
    """sky29's late-afternoon sky; dusk 0..1 darkens the top to violet and burns the horizon red."""
    R.sky29(c, MID, warm, y1)
    if dusk > 0.01:
        S.lin(c, 0, y1, [(0, (18, 12, 40, int(235 * dusk))), (0.45, (84, 32, 70, int(180 * dusk))),
                         (0.8, (196, 64, 50, int(120 * dusk))), (1, (255, 116, 60, int(80 * dusk)))], (x0, -400, x1, y1))


NAVY = (14, 16, 40)


def field31(an, c, t, cam, key, gy=880, warm=0.6, dusk=0.0, armies=1.0, fort_on=True, fires=0.0, stars=0.0, night=0.0,
            dawn=0.0):
    """field29 (Iran and its tents at the LEFT, Turan and the White Fortress at the RIGHT) with the sun going down:
    dusk 0..1 lowers and reddens the sun until it sets behind the hills, darkens sky, hills and plain (the plain stays
    lighter than the puppets); fires 0..1 lights fires in both camps; stars 0..1 brings out the stars; night 0..1 turns
    it into a moonlit night (the fires stay bright); dawn 0..1 pales the sky over the hills at the right."""
    mood = MID
    sky31(c, warm, dusk, gy + 20)
    if night > 0.01:
        S.lin(c, 0, gy + 20, [(0, (6, 8, 26, int(250 * night))), (0.6, (16, 20, 52, int(236 * night))),
                              (1, (40, 34, 70, int(200 * night)))], (-600, -400, 1700, gy + 20))
    if dawn > 0.01:
        S.lin(c, gy - 420, gy + 20, [(0, (90, 80, 130, 0)), (1, (150, 120, 150, int(150 * dawn)))], (-600, gy - 420, 1700, gy + 20))
        S.glow(c, 980, gy - 60, 620, (255, 196, 160), 80 * dawn)
    with cam(0.1):
        if stars > 0.01:
            get(an, key + "st", lambda: S.Stars(130, gy - 260, 311)).draw(c, t, 0.85 * stars * (1 - 0.6 * dawn), gy - 260)
        if night < 0.6:
            sy = gy - mix(mix(mix(300, 440, mood), 260, warm), 30, ease(dusk))
            core = mixc((255, 246, 222), (255, 184, 128), dusk)
            edge = mixc(mixc((255, 214, 150), (255, 166, 100), warm), (255, 92, 56), dusk)
            S.sun(c, 870, sy, mix(mix(58, 70, warm), 92, dusk), core, edge, 560, 150 * (1 - 0.4 * dusk))
        if night > 0.3:
            S.moon(c, 250, gy - 560, 38)
        get(an, key + "cl", lambda: S.Clouds([(gy - 560, 12), (gy - 480, 9), (gy - 390, 14)], 291, 300, 640)).draw(
            c, t, mixc(mixc(mixc((180, 178, 204), (176, 116, 128), warm), (110, 44, 66), dusk), (40, 40, 80), night),
            140 * (1 - 0.5 * night))
    dk = 0.62 * dusk + 0.3 * night
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 120, 50, 292, 8, 4, 0.4),
                                      S.make_ridge(-600, 1700, gy - 66, 16, 293)))
    nt = lambda col: mixc(col, NAVY, 0.55 * night)
    with cam(0.22):
        S.ridge(c, rg[0], nt(mixc(mixc(mixc((140, 100, 124), (134, 140, 164), mood), (150, 104, 118), warm), (64, 34, 64), dk)))
    with cam(0.35):
        if fort_on:
            c.drawPath(spath([(600, gy, 0), (720, gy - 70), (840, gy - 118), (960, gy - 128), (1100, gy - 110),
                              (1260, gy - 60), (1400, gy - 20, 0)]),
                       paint(C(*nt(mixc(mixc(mixc((120, 88, 92), (130, 118, 114), mood), (140, 92, 94), warm), (54, 30, 50), dk)))))
            M.fort(an, c, t, 860, gy - 128 - 540 * 0.24, 0.24, 0.0, key + "f")
        haze = mixc(mixc((236, 224, 200), (250, 196, 150), warm), (236, 120, 90), dusk)
        S.lin(c, gy - 150, gy - 40, [(0, (*haze, 0)), (1, (*haze, int(120 * (1 - 0.4 * dusk) * (1 - 0.8 * night))))],
              (-600, gy - 150, 1700, gy - 40))
    with cam(0.5):
        S.ridge(c, rg[1], nt(mixc(mixc(mixc((176, 120, 110), (176, 150, 124), mood), (184, 128, 108), warm), (84, 44, 56), dk)))
        if armies > 0.01:
            for (x, s_, col) in R.IR_TENTS:
                S.tent(c, x, gy - 58, s_, 0.0, nt(mixc(mixc(col, (200, 170, 140), 0.2), (60, 36, 44), dk)))
            for (x, s_, col) in R.TU_TENTS:
                S.tent(c, x, gy - 60, s_, 0.0, nt(mixc(col, (50, 30, 38), dk)))
            ir, tu = get(an, "bands29", R.bands29)
            dark = nt(mixc(mixc((96, 76, 84), (110, 74, 70), warm), (44, 28, 40), dk))
            for img, x0 in ((ir, 330), (tu, 1160)):
                c.save()
                c.translate(x0, gy - 128)
                c.scale(-0.3, 0.3)
                R.draw_band(c, img, 0, 0, dark, armies)
                c.restore()
        if fires > 0.01:
            for k, (x, s_) in enumerate(((-90, 0.7), (60, 0.9), (210, 0.75), (300, 0.6), (760, 0.7), (880, 0.85), (1000, 0.7))):
                S.glow(c, x, gy - 66, 120 * s_, (255, 150, 70), (130 + 30 * math.sin(t * 6 + k)) * fires)
                S.flame(c, x, gy - 58, 0.16 * s_, t, k * 1.3, fires)
    with cam(0.85):
        ground(c, gy, nt(mixc(mixc(mixc((232, 172, 116), (226, 192, 140), mood), (236, 170, 110), warm), (150, 92, 72), 0.75 * dk)),
               nt(mixc((98, 68, 48), (40, 24, 26), dk)))
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(298, 30, -300, 1400, gy + 26, 8, 20)), t, (76, 52, 38), 0.2)


def two31(an, c, t, lt, dur, key, Rt, St, warm, dusk=0.0, zk=0.05, focus=(540, 680), zoom0=0.0, er=None, es=None, gy=880,
          front=None, armies=1.0, fires=0.0):
    """Rostam (Rt) and Sohrab (St) on field31, medium shot (both anchor sets computed first); returns (cam, zoom)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = R.duel(an, c, t, focus, zoom, lambda cm: field31(an, c, t, cm, key, gy, warm, dusk, armies, fires=fires), Rt, St,
                 er, es, True, front=front)
    return cam, zoom


def close31(an, c, t, lt, dur, key, who, rp, x=None, y=1420, s=1.2, zk=0.06, focus=(540, 620), hp=None, gy=1100, warm=0.6,
            dusk=0.0, before=None, after=None, extra=None, anchors=False, zoom0=0.0, armies=1.0, face=None, fires=0.0):
    """close29 on field31: one rider close, 'rostam' (on Rakhsh at the left, facing right, gold rim) or 'sohrab' (on his
    colt at the right, facing left, rose rim); face overrides the direction."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    field31(an, c, t, cam, key, gy, warm, dusk, armies, fires=fires)
    if before:
        before(c, cam)
    if who == "rostam":
        f, rim, P_ = 1, GOLDR, rakhsh(rp, t, **(hp or {}))
        x = 380 if x is None else x
    else:
        f, rim, P_ = -1, COLT, colt(rp, t, **(hp or {}))
        x = 700 if x is None else x
    f = f if face is None else face

    def figs(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("c:")
            horse(cc, x, y, s, f, P_, t)
            tag("")
        if extra:
            extra(cc)
    an.figures(c, figs, rim, (0, 0, 1080, 1700), alpha=185, anchors=anchors)
    if after:
        after(c, cam)
    vig(an, c, 155)
    return cam


def gallop31(an, c, t, lt, key, who, rp, warm, dusk=0.0, face=None, s=1.0, x=600, y=1250, speed=520):
    """A rider galloping close (the plain scrolling behind): Rostam to the right and Sohrab to the left by default."""
    face = (1 if who == "rostam" else -1) if face is None else face
    sky31(c, warm, dusk, 1000)
    S.sun(c, 860 if face == -1 else 220, mix(520, 800, dusk), mix(58, 90, dusk), mixc((255, 246, 222), (255, 184, 128), dusk),
          mixc(mixc((255, 214, 150), (255, 166, 100), warm), (255, 92, 56), dusk), 520, 150)
    dk = 0.6 * dusk
    cols = [mixc(mixc((150, 146, 168), (156, 112, 124), warm), (70, 40, 66), dk),
            mixc(mixc((176, 140, 120), (184, 124, 104), warm), (90, 50, 56), dk),
            mixc(mixc((214, 172, 120), (220, 160, 108), warm), (150, 92, 72), dk)]
    c.save()
    if face == -1:
        c.translate(W, 190)
        c.scale(-1, 1)
    else:
        c.translate(0, 190)
    get(an, key, lambda: Scroller(301)).draw(c, lt + 3.0, speed, cols)
    c.restore()

    def figs(cc):
        if who == "sohrab":
            horse(cc, x, y, s, face, colt(rp, t, "gallop", t * 2.2), t)
        else:
            horse(cc, x, y, s, face, rakhsh(rp, t, "gallop", t * 2.1), t)
    an.figures(c, figs, COLT if who == "sohrab" else GOLDR, (0, 0, 1080, 1700), alpha=195)
    Q17.trail(c, x, y - 20, lt, t, 1.0, -face, 7)
    vig(an, c, 150)


# ------------------------------------------------------------------ arrows, the blow, the grip
def arrow_at(c, x, y, ang, s=1.0, col=INK):
    """An arrow at (x, y) (its point), pointing at ang degrees (plain paint)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    pt = paint(C(*col))
    c.drawRect(skia.Rect.MakeLTRB(-80 * s, -1.8 * s, 0, 1.8 * s), pt)
    c.drawPath(ppath([(12 * s, 0), (-5 * s, -6 * s), (-5 * s, 6 * s)]), pt)
    for sy in (-1, 1):
        c.drawPath(ppath([(-80 * s, 0), (-64 * s, 0), (-70 * s, 9 * s * sy), (-86 * s, 9 * s * sy)]), pt)
    c.restore()


def glance(c, p0, p1, t0, lt, s=0.8, gy=1100, seed=0, fly=0.4, col=INK):
    """An arrow loosed from p0 at lt = t0, striking p1 after `fly` seconds and glancing off: it spins back and falls to
    the ground line gy (screen coordinates)."""
    if p0 is None or p1 is None:
        return
    u = (lt - t0) / fly
    if u < 0:
        return
    ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    if u < 1:
        x, y = mix(p0[0], p1[0], u), mix(p0[1], p1[1], u) - 26 * s * math.sin(u * math.pi)
        arrow_at(c, x, y, ang, s, col)
        return
    v = lt - t0 - fly
    rnd = random.Random(seed)
    back = -1 if p1[0] > p0[0] else 1
    vx, vy, spin = back * rnd.uniform(140, 260), rnd.uniform(-420, -260), back * rnd.uniform(520, 900)
    g = 1500.0
    land = (-vy + math.sqrt(vy * vy + 2 * g * max(0.0, gy - p1[1]))) / g
    vv = min(v, land)
    x, y = p1[0] + vx * vv, p1[1] + vy * vv + 0.5 * g * vv * vv
    a = ang + spin * vv if v < land else 180 + 8 * back
    if v > land + 2.5:
        return
    arrow_at(c, x, y, a, s, col)


def mace_in(cc, p, u, s=1.0, rec=0.0):
    """A fist and a heavy mace swinging into the frame from the right, level with p (so it stays under a verse card):
    u 0..1 brings the head onto p (the blow lands at u = 1); rec 0..1 then draws it back out of the frame. Puppet pen
    (drawn in a figures pass)."""
    if p is None:
        return
    hi = (p[0] + 330 * s, p[1] - 70 * s)                 # the fist when the blow lands
    off = (1 - ease(clamp(u))) + 0.9 * rec
    hand = (hi[0] + 640 * s * off, hi[1] - 60 * s * off)
    L = math.hypot(p[0] - hi[0], p[1] - hi[1])
    a = math.atan2(p[1] - hi[1], p[0] - hi[0]) + math.radians(16) * off
    ex, ey = math.cos(a), math.sin(a)
    head = (hand[0] + ex * L, hand[1] + ey * L)
    nx, ny = -ey, ex
    w = 6.5 * s
    fillp(cc, ppath([(hand[0] + nx * w, hand[1] + ny * w), (head[0] - ex * 20 * s + nx * w, head[1] - ey * 20 * s + ny * w),
                     (head[0] - ex * 20 * s - nx * w, head[1] - ey * 20 * s - ny * w), (hand[0] - nx * w, hand[1] - ny * w)]))
    hp = skia.Path()
    for k in range(8):
        ang = k * math.tau / 8
        r = 34 * s if k % 2 == 0 else 24 * s
        px, py = head[0] + math.cos(ang) * r, head[1] + math.sin(ang) * r
        if k == 0:
            hp.moveTo(px, py)
        else:
            hp.lineTo(px, py)
    hp.close()
    fillp(cc, hp)
    if Pen.mode != "anchor":
        cc.drawCircle(head[0], head[1], 27 * s, anim.ink())
    elbow = (hand[0] + 190 * s, hand[1] + 30 * s)
    limb(cc, elbow, 24 * s, hand, 16 * s)
    limb(cc, (elbow[0] + 220 * s, elbow[1] - 60 * s), 30 * s, elbow, 24 * s)
    if Pen.mode != "anchor":
        cc.drawCircle(hand[0], hand[1], 19 * s, anim.ink())


def swing(lt, tk, d=0.32):
    """(u, rec) of a mace swing landing at lt = tk: u rises to 1 over d seconds, rec lifts it away after the blow."""
    return ease(clamp((lt - (tk - d)) / d)), ease(clamp((lt - tk - 0.12) / 0.7))


def rider_local(pt, X, Y, s, face, rs=1.0):
    """A world point in the frame of a rider on a standing horse at (X, Y, s, face) (rider_scale rs)."""
    hx = (pt[0] - X) / (s * face)
    hy = (pt[1] - Y) / s + 9
    return ((hx - 30) / rs, (hy + 312) / rs - 250)


def unlean(p, lean):
    """A target given in the rider's upright frame, turned into the frame of a torso leaning by `lean` degrees."""
    a = math.radians(-lean)
    dx, dy = p[0], p[1] + 250
    return (dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a) - 250)


def grip(an, c, t, lt, dur, key, pull=0.0, slip=0.0, warm=0.66, zk=0.04, focus=(545, 700), jr=0.0, s_head=0.0,
         zoom0=0.0, cx=545, y=1420, s=1.2, gy=1100):
    """The two riders locked, leaning in, each holding the other's belt with both hands (their horses' heads lowered so
    the riders stay clear): pull 0..1 = Rostam heaving with all his strength (head down, Rakhsh's hind legs digging in;
    Sohrab does not move), slip 0..1 = Rostam's hands coming away empty. cx, y, s place the pair (s = horse scale)."""
    k = s / 1.2
    gr, gs = cx - 161 * k, cx + 158 * k                        # Rakhsh's and the colt's x
    rb = (gr + 76 * s, y - 346 * s)                            # Rostam's belt front
    sb = (gs - 69 * s, y - 344 * s)                            # Sohrab's belt front
    lr = 13.0 * (1 - slip)
    raw = rider_local((sb[0] + 4 * k, sb[1] + 4 * k), gr, y, s, 1, 1.0)
    raw = (mix(raw[0], 100, slip), mix(raw[1], -300, slip))
    shake = 4 * pull * (1 - slip) * math.sin(t * 31)
    rp = pr(t, jr, head=4 + 9 * pull * (1 - slip) - 6 * slip, kind="fist", hand=unlean((raw[0] + shake, raw[1]), lr),
            rhand=unlean((raw[0] - 24, raw[1] + 16), lr) if slip < 0.5 else (60, -300), lean=lr, pant=0.6 * slip)
    rp["hand_kind"] = "open" if slip > 0.5 else "fist"
    ls = 16.0
    ts_ = rider_local((rb[0] - 4 * k, rb[1] + 4 * k), gs, y, s, -1, 0.92)
    sp_ = ps(t, 0.0, head=2 + s_head, kind="fist", hand=unlean(ts_, ls), rhand=unlean((ts_[0] - 24, ts_[1] + 16), ls), lean=ls)
    Rt = (gr, y, s, 1, rakhsh(rp, t, neck=34 + 3 * math.sin(t * 1.3), head=6, tail=6 * math.sin(t * 1.4),
                              sink=0.09 * pull * (1 - slip)))
    St = (gs, y, s, -1, colt(sp_, t, neck=32 + 3 * math.sin(t * 1.6 + 1), head=6))
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = R.duel(an, c, t, focus, zoom, lambda cm: field31(an, c, t, cm, key, gy, warm, 0.0), Rt, St, anchors=True,
                 box=(0, 0, 1080, 1700))
    if pull > 0.05 and slip < 0.9:
        with cam(1.0):
            for j in range(3):
                S.dust(c, gr - 150 * s + 40 * j * k, y - 10 * k, 50 * k, t, (236, 204, 160), 110 * pull * (1 - slip), j + 60)
    vig(an, c, 155)


# ------------------------------------------------------------------ the armies, the vision
TU_LOOKS = ("warrior_tu", "rider", "warrior_tu")
IR_LOOKS = ("warrior_ir", "guard", "warrior_ir")
HOST = [(0, 0, 1.0, 0.0), (170, -40, 0.8, 0.7), (330, 14, 1.04, 1.9), (480, -54, 0.74, 2.6), (640, -20, 0.9, 4.1),
        (800, 10, 1.0, 5.0), (960, -46, 0.78, 0.9)]


def host_x(i, l, x0, s, face, speed):
    dx, dy, sc, ph = HOST[i]
    return x0 + dx * s / 0.6 + face * speed * l * (0.8 + 0.3 * sc)


def caught(i, x0, s, face, speed, hit_x, t_max=8.0):
    """When soldier i of host() is caught by a rider whose weapon reaches hit_x(l) (None if never)."""
    l = 0.0
    while l < t_max:
        if face * (hit_x(l) - host_x(i, l, x0, s, face, speed)) >= 0:
            return l
        l += 0.04
    return None


def host(cc, lt, t, x0, y, s, face, looks, speed=110.0, n=7, falls=()):
    """Foot soldiers of one army scattering before a rider (running toward face), well apart at several depths; falls =
    [(i, t0)]: soldier i is knocked down at lt = t0 (he turns, falls on his back and lies there)."""
    fall = {i: t0 for i, t0 in falls if t0 is not None}
    for i, (dx, dy, sc, ph) in enumerate(HOST[:n]):
        look = looks[i % len(looks)]
        yy = y + dy * s / 0.6
        if i in fall and lt >= fall[i]:
            fallen(cc, host_x(i, fall[i], x0, s, face, speed), yy, s * sc, clamp((lt - fall[i]) / 0.6), t,
                   {"hand": (110, -440), "hand_kind": "open"}, look, -face)
            continue
        person(cc, host_x(i, lt, x0, s, face, speed), yy, s * sc, face,
               {"mode": "walk", "phase": lt * 6.4 + ph, "stride": 30, "lean": 14, "hand": (110, -440), "hand_kind": "open",
                "rhand": (-40, -330), "rhand_kind": "open", "head": -6, "seed": i}, t, look)


def gallows_throne(c, cam, a, t, x=540, y=760, s=1.0):
    """A pale vision in the sky: a gallows at the left and a throne at the right ('on this field there is a gallows,
    and there is a throne')."""
    def draw(cc):
        gx = x - 230 * s
        fillp(cc, ppath([(gx - 110 * s, y), (gx - 92 * s, y), (gx - 92 * s, y - 420 * s), (gx - 110 * s, y - 420 * s)]))
        fillp(cc, ppath([(gx + 92 * s, y), (gx + 110 * s, y), (gx + 110 * s, y - 420 * s), (gx + 92 * s, y - 420 * s)]))
        fillp(cc, ppath([(gx - 140 * s, y - 420 * s), (gx + 140 * s, y - 420 * s), (gx + 140 * s, y - 440 * s), (gx - 140 * s, y - 440 * s)]))
        sw = 6 * s * math.sin(t * 1.1)
        rope(cc, (gx, y - 420 * s), (gx + sw, y - 270 * s), 0, 4 * s)
        ring = skia.Path()
        ring.addOval(skia.Rect.MakeLTRB(gx + sw - 22 * s, y - 274 * s, gx + sw + 22 * s, y - 222 * s))
        ring.addOval(skia.Rect.MakeLTRB(gx + sw - 15 * s, y - 266 * s, gx + sw + 15 * s, y - 230 * s))
        ring.setFillType(skia.PathFillType.kEvenOdd)
        fillp(cc, ring)
        throne(cc, x + 240 * s, y, 0.72 * s, -1)
    V.vision(c, cam, a, draw, (255, 222, 170), 0.3, 3.5)


# ================================================================== S01 + TITLE (hook)
def p31_s01(an, c, t):
    """Hook + title: Rostam close on Rakhsh; a heavy mace swings in from the right and lands on his shoulder, he twists
    in the saddle -- Sohrab close, laughing, the mace raised: 'Ha! Old man... you cannot stand the blows of heroes!' --
    Rostam close again, his hand on his shoulder, head bowed (the title comes up)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(1)]
    w = WARM["S01"]
    tk = 0.32
    c1 = 1.0
    c2 = L[0][1] + 0.45

    def blow():
        u, rec = swing(lt, tk)
        hit = sstep(tk, tk + 0.12, lt) * (1 - sstep(tk + 0.5, tk + 1.0, lt))
        rp = pr(t, 0.0, head=8 * hit, kind="oxmace", hand=(110, -320), ang=20, lean=-9 * hit, pant=0.3,
                rhand=(mix(60, 30, hit), mix(-290, -410, hit)), rhand_kind="open")
        pt = {}

        def extra(cc):
            p = A("c:pneck")
            if p:
                pt["p"] = (p[0] - 8, p[1] + 24)
                mace_in(cc, pt["p"], u, 1.15, rec)

        def after(c_, cam_):
            if "p" in pt:
                sparks(c_, pt["p"], tk, lt, 14, 311, 0.9)
                P16.dust_puff(c_, pt["p"][0], pt["p"][1] + 20, t, tk, lt, 0.6)
        sh = 6 * math.exp(-max(0.0, lt - tk) * 9) * (lt > tk)
        c.save()
        c.translate(sh * math.sin(lt * 70), sh * 0.6)
        close31(an, c, t, lt, c1 + 0.4, "c311", "rostam", rp, zk=0.03, warm=w, hp=tired(t, 0.3), extra=extra, anchors=True, after=after)
        c.restore()

    def laugh():
        lt2 = lt - c1
        k = sstep(0.0, 0.4, lt2) * (1 - sstep(c2 - c1 - 0.3, c2 - c1 + 0.2, lt2))
        rp = ps(t, jaw(an, "SOHRAB", t, 9), head=-10 * k + 3 * math.sin(t * 12) * k, kind="mace", hand=(mix(110, 120, k), mix(-330, -470, k)),
                ang=mix(30, -20, k), lean=-4 * k)
        close31(an, c, t, lt2, c2 - c1 + 0.4, "c311b", "sohrab", rp, zk=0.06, warm=w)

    def hurt():
        lt3 = lt - c2
        rp = pr(t, 0.0, head=9 + 2 * math.sin(t * 0.8), kind="oxmace", hand=(120, -300), ang=60, lean=4, pant=0.9,
                rhand=(40, -410), rhand_kind="open")
        close31(an, c, t, lt3, dur - c2, "c311c", "rostam", rp, zk=0.05, warm=w, hp=tired(t, 0.4))

    cuts(c, lt, [(0.0, blow), (c1, laugh), (c2, hurt)], 0.3)


# ================================================================== S02 the bows
def p31_s02(an, c, t):
    """The field from far, the two riders small and apart, the broken weapons in the dust: 'Rostam and Sohrab, father
    and son, still did not know each other.' -- the two take up their bows and draw: 'Their spears, swords and maces
    lay broken. Now they drew their bows.' -- Sohrab close, his bow drawn: 'Let us see how you shoot, old man!' -- the
    two loose arrow after arrow at each other; the arrows strike and fall away: 'Arrow after arrow flew between them...'
    -- close, an arrow strikes Rostam's tiger skin and drops; another glances off Sohrab's mail (verse: 'mail, padded
    coat and tiger skin held: no arrow did them any harm')."""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 2.2
    c5 = L[4][0] + 2.4
    w = WARM["S02"]

    def far():
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        field31(an, c, t, cam, "f312", 820, w)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 300, 880, 0.3, 1, rakhsh(pr(t, 0.0, head=6, kind="oxmace", hand=(120, -290), ang=70, bent=26, pant=0.6), t,
                                                    **{k: v for k, v in tired(t, 0.6).items() if k != "gait"}), t)
                horse(cc, 780, 880, 0.29, -1, colt(ps(t, 0.0, head=6, kind="mace", hand=(120, -290), ang=70, bent=-30, pant=0.6), t,
                                                   **{k: v for k, v in tired(t, 0.6, 1.3).items() if k != "gait"}), t)
        an.figures(c, figs, GOLDR, (0, 400, 1080, 1100), alpha=175)
        with cam(1.0):
            R30.shards(c, (460, 870), -5.0, lt, R30.BLADE[:2], 81, 0.6, 884, (-40, 40), (-60, -30))
            R30.shards(c, (640, 870), -5.0, lt, R30.POINT, 82, 0.6, 886, (-40, 40), (-60, -30))
            R.air_dust(c, t, 860, w, 3, 50)
        vig(an, c, 140)

    def bows():
        lt2 = lt - c1
        take = sstep(0.4, 1.0, lt2)
        raise_ = sstep(1.4, 2.4, lt2)
        draw_ = sstep(3.0, 4.2, lt2)
        if take < 0.5:
            rpR = pr(t, 0.0, head=4, kind="oxmace", hand=(120, -300), ang=70, bent=26, pant=0.3)
            rpS = ps(t, 0.0, head=4, kind="mace", hand=(120, -300), ang=70, bent=-30, pant=0.3)
        else:
            rpR = dict(Q17.p_bow(t, raise_, draw_), bow=0.0)
            rpS = dict(Q17.p_bow(t, raise_, draw_), bow=0.0)
        on = take >= 0.5
        Rt = (250, 1040, 0.84, 1, rakhsh(rpR, t))
        St = (830, 1040, 0.8, -1, colt(rpS, t))
        two31(an, c, t, lt2, c2 - c1 + 0.4, "f312b", Rt, St, w, 0.0, 0.05, (540, 660),
              er=(lambda cc: bow_string(cc, "r:", draw_, raise_ > 0.5)) if on else None,
              es=(lambda cc: bow_string(cc, "s:", draw_, raise_ > 0.5)) if on else None)
        vig(an, c, 150)

    def taunt():
        lt3 = lt - c2
        rp = dict(Q17.p_bow(t, 1.0, 1.0, jaw(an, "SOHRAB", t, 8)), bow=0.0)

        def extra(cc):
            bow_string(cc, "c:", 1.0, True)
        close31(an, c, t, lt3, c3 - c2 + 0.4, "c312", "sohrab", rp, zk=0.06, warm=w, extra=extra, anchors=True)

    shots_r = [0.7, 2.0, 3.3]          # Rostam looses (times in the volley shot)
    shots_s = [1.2, 2.6]               # Sohrab looses

    def volley():
        lt4 = lt - c3

        def drawn(shots):
            d = 1.0
            for ts in shots:
                if ts - 0.02 <= lt4 < ts + 0.75:
                    d = 0.0 if lt4 < ts + 0.15 else sstep(ts + 0.15, ts + 0.75, lt4)
            return d
        dr, ds = drawn(shots_r), drawn(shots_s)
        rpR = dict(Q17.p_bow(t, 1.0, dr), bow=0.0)
        rpS = dict(Q17.p_bow(t, 1.0, ds), bow=0.0)
        Rt = (230, 1040, 0.8, 1, rakhsh(rpR, t))
        St = (850, 1040, 0.77, -1, colt(rpS, t))
        cam, zoom = two31(an, c, t, lt4, c4 - c3 + 0.4, "f312c", Rt, St, w, 0.0, 0.04, (540, 670),
                          er=lambda cc: bow_string(cc, "r:", dr, dr > 0.3), es=lambda cc: bow_string(cc, "s:", ds, ds > 0.3))
        hr, hs = A("r:hand"), A("s:hand")
        cr, cs = A("r:pneck"), A("s:pneck")
        gy = 670 + (1040 - 670) * zoom
        for i, ts in enumerate(shots_r):
            if hr and cs:
                glance(c, (hr[0] + 20, hr[1]), (cs[0] + 6, cs[1] + 70 + 18 * i), ts, lt4, 0.8, gy, 300 + i)
        for i, ts in enumerate(shots_s):
            if hs and cr:
                glance(c, (hs[0] - 20, hs[1]), (cr[0] - 6, cr[1] + 80 + 20 * i), ts, lt4, 0.8, gy, 320 + i)
        vig(an, c, 150)

    def hit_r():
        lt5 = lt - c4
        rp = dict(Q17.p_bow(t, 1.0, sstep(1.6, 2.4, lt5)), bow=0.0)
        rp["head"] = rp.get("head", 0) + 3 * sstep(0.9, 1.1, lt5) * (1 - sstep(1.4, 2.0, lt5))
        pt = {}

        def extra(cc):
            bow_string(cc, "c:", sstep(1.6, 2.4, lt5), lt5 > 1.4)

        def after(c_, cam_):
            p = A("c:pneck")
            if p:
                tgt = (p[0] + 30, p[1] + 110)
                glance(c_, (1200, tgt[1] - 70), tgt, 0.6, lt5, 1.0, 1300, 341)
                glance(c_, (1200, tgt[1] - 30), (tgt[0] + 10, tgt[1] + 40), 2.8, lt5, 1.0, 1300, 342)
        close31(an, c, t, lt5, c5 - c4 + 0.4, "c312b", "rostam", rp, x=360, y=1480, zk=0.05, warm=w, extra=extra, anchors=True,
                after=after)

    def hit_s():
        lt6 = lt - c5
        rp = dict(Q17.p_bow(t, 1.0, sstep(1.4, 2.2, lt6)), bow=0.0)

        def extra(cc):
            bow_string(cc, "c:", sstep(1.4, 2.2, lt6), lt6 > 1.2)

        def after(c_, cam_):
            p = A("c:pneck")
            if p:
                tgt = (p[0] - 26, p[1] + 100)
                glance(c_, (-120, tgt[1] - 60), tgt, 0.5, lt6, 1.0, 1300, 351)
        close31(an, c, t, lt6, dur - c5, "c312c", "sohrab", rp, x=720, y=1480, zk=0.05, warm=w, extra=extra, anchors=True,
                after=after)

    cuts(c, lt, [(0.0, far), (c1, bows), (c2, taunt), (c3, volley), (c4, hit_r), (c5, hit_s)], 0.35)


# ================================================================== S03 the belts
def p31_s03(an, c, t):
    """The two throw down their bows and ride in close: 'Angry now, each rode in close and seized the other by the
    belt.' -- locked together, each holding the other's belt (verse: Rostam's hand could tear a rock from a black
    mountain) -- Rostam heaves back with all his strength, Sohrab does not move: 'He pulled with all his strength, to
    lift the young man out of the saddle...' -- '...but Sohrab did not move. Rostam's hands came away empty.' (his hands
    open and let go) -- Rostam close, looking at his empty hand: 'He sits in the saddle like a mountain!'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(5)]
    c1 = L[1][0] - 2.2
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3
    w = WARM["S03"]

    def ride_in():
        u = ease(clamp((lt - 0.6) / (c1 - 0.4)))
        reach = sstep(c1 - 1.6, c1 - 0.2, lt)
        rpR = pr(t, 0.0, head=2, kind="fist", hand=(mix(70, 150, reach), mix(-300, -320, reach)), lean=8 * reach, rhand=(60, -290))
        rpS = ps(t, 0.0, head=2, kind="fist", hand=(mix(70, 150, reach), mix(-300, -320, reach)), lean=8 * reach, rhand=(-20, -290))
        g = "walk" if u < 0.98 else "stand"
        Rt = (mix(230, 330, u), 1040, 0.84, 1, rakhsh(rpR, t, g, lt * 1.3, neck=20 * reach))
        St = (mix(850, 760, u), 1040, 0.8, -1, colt(rpS, t, g, lt * 1.3 + 0.4, neck=20 * reach))
        two31(an, c, t, lt, c1 + 0.4, "f313", Rt, St, w, 0.0, 0.05, (540, 660))
        vig(an, c, 150)

    def far_grip():
        lt2 = lt - c1
        pull = 0.35 * sstep(1.0, 2.5, lt2)
        grip(an, c, t, lt2, c2 - c1 + 0.4, "f313b", pull, 0.0, w, 0.04, (545, 800), cx=545, y=950, s=0.42, gy=850)

    def locked():
        lt3 = lt - c2
        pull = min(1.0, sstep(L[2][0], L[2][0] + 1.2, lt) * (1 + 0.15 * math.sin(lt * 2.3)))
        slip = sstep(L[3][1] - 1.6, L[3][1] - 0.6, lt)
        grip(an, c, t, lt3, c3 - c2 + 0.4, "f313c", pull, slip, w, 0.05, jr=jaw(an, "ROSTAM", t, 6),
             s_head=-3 * sstep(L[3][0], L[3][0] + 1.0, lt))

    def empty():
        lt3 = lt - c3
        look = sstep(0.0, 0.6, lt3)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=mix(2, 10, look), kind="open", hand=(mix(90, 120, look), mix(-300, -380, look)),
                rhand=(60, -290), pant=0.6)
        close31(an, c, t, lt3, dur - c3, "c313", "rostam", rp, zk=0.06, warm=w, hp=tired(t, 0.3))

    cuts(c, lt, [(0.0, ride_in), (c1, far_grip), (c2, locked), (c3, empty)], 0.35)


# ================================================================== S04 the mace
def p31_s04(an, c, t):
    """The two apart again, the horses' heads hanging, the riders slumped: 'Both lions were weary of the fight.' --
    Sohrab close: he pulls his heavy mace from the saddle and spurs his colt: 'Then Sohrab drew his heavy mace from the
    saddle once more...' -- Rostam close: the mace swings in and lands on his shoulder; he twists, then straightens
    (verse: 'He struck Rostam's shoulder. Rostam twisted in pain, but bore it bravely.') -- Sohrab close, laughing: 'Ha!
    Old man... you cannot stand the blows of heroes!' -- the two: he points the mace at Rakhsh: 'Your horse fights like
    a donkey... and you fight worse than your horse!' -- Sohrab close: 'Tall as a cypress, yes... but an old man who
    plays the young man is a fool!'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(6)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 2.2
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3
    c5 = L[5][0] - 0.3
    w = WARM["S04"]
    tk = L[2][0] + 0.15                 # the blow lands as the narrator says 'He struck'

    def weary():
        Rt = (240, 1040, 0.84, 1, rakhsh(pr(t, 0.0, head=8, kind="fist", hand=(90, -290), rhand=(50, -290), lean=6, pant=1.0), t,
                                         **{k: v for k, v in tired(t, 1.0).items() if k != "gait"}))
        St = (850, 1040, 0.8, -1, colt(ps(t, 0.0, head=8, kind="fist", hand=(90, -290), rhand=(-20, -290), lean=6, pant=1.0), t,
                                       **{k: v for k, v in tired(t, 1.0, 1.3).items() if k != "gait"}))
        two31(an, c, t, lt, c1 + 0.4, "f314", Rt, St, w, 0.0, 0.04, (540, 660))
        R.air_dust(c, t, 1000, w, 4, 60)
        vig(an, c, 150)

    def draw_mace():
        lt2 = lt - c1
        up = sstep(0.6, 1.6, lt2)
        rp = ps(t, 0.0, head=-2 * up, kind="mace", hand=(mix(40, 110, up), mix(-240, -440, up)), ang=mix(150, -20, up), lean=4 * up)
        rr = 16 * math.sin(clamp((lt2 - 2.4) / 1.2) * math.pi) if 2.4 < lt2 < 3.6 else 0.0
        close31(an, c, t, lt2, c2 - c1 + 0.4, "c314", "sohrab", rp, zk=0.06, warm=w, hp={"rear": rr} if rr > 1 else None)

    def struck():
        lt3 = lt - c2
        u, rec = swing(lt, tk)
        hit = sstep(tk, tk + 0.12, lt) * (1 - sstep(tk + 2.6, tk + 3.6, lt))
        bear = sstep(tk + 2.4, tk + 3.6, lt)
        rp = pr(t, 0.0, head=10 * hit - 3 * bear, kind="oxmace", hand=(110, -320), ang=20, lean=-10 * hit,
                rhand=(mix(60, 30, hit), mix(-290, -410, hit)), rhand_kind="open", pant=0.4)
        pt = {}

        def extra(cc):
            p = A("c:pneck")
            if p:
                pt["p"] = (p[0] - 8, p[1] + 24)
                if lt < tk + 1.4:
                    mace_in(cc, pt["p"], u, 1.15, rec)

        def after(c_, cam_):
            if "p" in pt:
                sparks(c_, pt["p"], tk, lt, 16, 341, 1.0)
                P16.dust_puff(c_, pt["p"][0], pt["p"][1] + 20, t, tk, lt, 0.7)
        sh = 7 * math.exp(-max(0.0, lt - tk) * 8) * (lt > tk)
        c.save()
        c.translate(sh * math.sin(lt * 70), sh * 0.6)
        close31(an, c, t, lt3, c3 - c2 + 0.4, "c314b", "rostam", rp, y=1480, zk=0.05, warm=w, hp=tired(t, 0.3), extra=extra,
                anchors=True, after=after)
        c.restore()

    def laugh():
        lt4 = lt - c3
        k = sstep(0.0, 0.4, lt4)
        rp = ps(t, jaw(an, "SOHRAB", t, 9), head=-10 * k + 3 * math.sin(t * 12) * k, kind="mace", hand=(mix(110, 120, k), mix(-330, -470, k)),
                ang=mix(30, -20, k), lean=-4 * k)
        close31(an, c, t, lt4, c4 - c3 + 0.4, "c314c", "sohrab", rp, zk=0.06, warm=w)

    def mock():
        lt5 = lt - c4
        point = sstep(0.2, 0.7, lt5) * (1 - sstep(c5 - c4 - 0.6, c5 - c4, lt5))
        rpS = ps(t, jaw(an, "SOHRAB", t, 9), head=-2, kind="mace", hand=(mix(110, 150, point), mix(-330, -360, point)), ang=mix(10, 70, point))
        rpR = pr(t, 0.0, head=4, kind="oxmace", hand=(110, -320), ang=20, rhand=(40, -400), rhand_kind="open", pant=0.4)
        stamp = 10 * math.sin(clamp((lt5 - 1.2) / 0.8) * math.pi) if 1.2 < lt5 < 2.0 else 0.0
        Rt = (250, 1040, 0.84, 1, rakhsh(rpR, t, rear=stamp))
        St = (830, 1040, 0.8, -1, colt(rpS, t))
        two31(an, c, t, lt5, c5 - c4 + 0.4, "f314b", Rt, St, w, 0.0, 0.04, (540, 660))
        vig(an, c, 150)

    def fool():
        lt6 = lt - c5
        tall = sstep(L[5][0] + 0.1, L[5][0] + 0.7, lt) * (1 - sstep(L[5][0] + 1.8, L[5][0] + 2.4, lt))
        rp = ps(t, jaw(an, "SOHRAB", t, 9), head=-3, kind="mace", hand=(110, -330), ang=10,
                rhand=(mix(-20, 40, tall), mix(-290, -560, tall)), rhand_kind="open")
        close31(an, c, t, lt6, dur - c5, "c314d", "sohrab", rp, zk=0.07, warm=w)

    cuts(c, lt, [(0.0, weary), (c1, draw_mace), (c2, struck), (c3, laugh), (c4, mock), (c5, fool)], 0.3)


# ================================================================== S05 each falls on the other's army
def p31_s05(an, c, t):
    """The two wheel and ride apart: 'They turned away from each other, their hearts full of pain.' -- Rostam
    galloping to the right, the ox-headed mace raised: 'Rostam rode at the army of Turan, like a leopard that sees its
    prey.' -- he rides into the Turanian foot soldiers, they scatter, some fall: 'He fell on them like a wolf, and the
    great host scattered.' -- Sohrab galloping to the left: 'And Sohrab turned his reins against the army of Iran.' --
    among the tents of Iran the soldiers fall back before him: 'Many famous warriors fell under his mace.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3
    w, dk = WARM["S05"], DUSK["S05"]

    def part():
        u = ease(clamp(lt / (c1 + 0.4)))
        turn = lt > 0.5
        Rt = (mix(300, 60, u), 1040, 0.8, -1 if turn else 1, rakhsh(pr(t, 0.0, head=6, kind="oxmace", hand=(110, -320), ang=20, pant=0.5), t,
                                                                    "walk" if turn else "stand", lt * 1.5))
        St = (mix(780, 1020, u), 1040, 0.77, 1 if turn else -1, colt(ps(t, 0.0, head=6, kind="mace", hand=(110, -320), ang=20, pant=0.5), t,
                                                                    "walk" if turn else "stand", lt * 1.5 + 0.4))
        two31(an, c, t, lt, c1 + 0.4, "f315", Rt, St, w, dk, 0.0, (540, 670))
        vig(an, c, 150)

    def ride_r():
        rp = pr(t, 0.0, head=-2, kind="oxmace", hand=(80, -520), ang=-30, lean=12, wind=1.2)
        gallop31(an, c, t, lt - c1, "g315", "rostam", rp, w, dk)

    def charge(lt_, d_, key, who, face, looks, victims, x0r, x1r):
        """A rider galloping across the frame through scattering foot soldiers, knocking down the victims."""
        focus = (540, 700)
        zoom = 1.0 + 0.04 * ease(lt_ / d_)
        cam = Cam(c, focus, zoom)
        field31(an, c, t, cam, key, 880, w, dk, 0.0, fort_on=(who == "rostam"))
        if who == "sohrab":
            with cam(0.6):
                for (x, s_, col) in ((60, 0.62, (140, 96, 80)), (300, 0.8, (172, 146, 116)), (560, 0.55, (126, 104, 96))):
                    S.tent(c, x, 905, s_, t + x, mixc(col, (60, 36, 44), 0.2))
        run = d_ + 0.6
        rx = lambda l: mix(x0r, x1r, l / run)
        reach = 0.74 * 240
        tfs = [caught(i, 80, 0.62, face, 110, lambda l: rx(l) + face * reach) for i in victims]
        sw = max([strike(lt_, tf, 0.3, 0.5) for tf in tfs if tf is not None] + [0.0])

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                host(cc, lt_, t, 80, 1060, 0.62, face, looks, 110, 7, list(zip(victims, tfs)))
        an.figures(c, figs, mixc((255, 196, 140), (255, 150, 100), w - 0.6), (0, 200, 1080, 1300), alpha=160)
        kind, pose = ("oxmace", pr) if who == "rostam" else ("mace", ps)
        rp = pose(t, 0.0, head=-2, kind=kind, hand=(mix(80, 150, sw), mix(-520, -360, sw)), ang=mix(-30, 70, sw), lean=10, wind=1.2)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                if who == "rostam":
                    horse(cc, rx(lt_), 1070, 0.74, face, rakhsh(rp, t, "gallop", t * 2.1), t)
                else:
                    horse(cc, rx(lt_), 1070, 0.72, face, colt(rp, t, "gallop", t * 2.2), t)
        an.figures(c, fr, GOLDR if who == "rostam" else COLT, (0, 100, 1080, 1400), alpha=190)
        with cam(1.0):
            Q17.trail(c, rx(lt_), 1060, lt_, t, 1.0, -face, 9)
            for tf in tfs:
                if tf is not None:
                    P16.dust_puff(c, rx(tf) + face * reach, 1050, t, tf, lt_, 0.9)
        vig(an, c, 150)

    def into_tu():
        charge(lt - c2, c3 - c2 + 0.4, "f315b", "rostam", 1, TU_LOOKS, (0, 2, 4), -320, 1380)

    def ride_s():
        rp = ps(t, 0.0, head=-2, kind="mace", hand=(80, -520), ang=-30, lean=12, wind=1.2)
        gallop31(an, c, t, lt - c3, "g315b", "sohrab", rp, w, dk)

    def into_ir():
        charge(lt - c4, dur - c4, "f315c", "sohrab", -1, IR_LOOKS, (6, 4, 1), 1400, -320)

    cuts(c, lt, [(0.0, part), (c1, ride_r), (c2, into_tu), (c3, ride_s), (c4, into_ir)], 0.35)


# ================================================================== S06 the king!
def blood(c, p, t, a=1.0):
    """A dark red gleam on a weapon (blood 'like wine')."""
    if p is None or a <= 0.01:
        return
    S.glow(c, p[0], p[1], 70, (200, 24, 30), 170 * a)
    c.drawCircle(p[0], p[1], 9, paint(C(150, 14, 20, int(220 * a))))


def p31_s06(an, c, t):
    """Rostam close among the scattered Turanians, the light reddening; he turns his head back toward his camp: 'The
    king! That young Turk will harm the king!' -- he gallops back to the left: 'He galloped back to his camp...' --
    among the tents of Iran at sunset, Sohrab rears on his colt, his mace gleaming dark red, men lying on the ground and
    running: '...and there was Sohrab, in the heart of the army, red with blood like wine.' -- Rostam reins in Rakhsh,
    who rears, and roars: 'Rostam roared like a furious lion.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    w, dk = WARM["S06"], DUSK["S06"]

    def fear():
        turn = sstep(0.2, 0.9, lt)
        rp = pr(t, jaw(an, "ROSTAM", t, 8), head=-4 + 3 * turn, kind="oxmace", hand=(110, -320), ang=20, pant=0.5)
        close31(an, c, t, lt, c1 + 0.4, "c316", "rostam", rp, x=600 if turn > 0.5 else 380, zk=0.05, warm=w, dusk=dk,
                face=-1 if turn > 0.5 else 1, after=lambda c_, cam_: R.air_dust(c_, t, 1100, w, 4, 70))

    def back():
        rp = pr(t, 0.0, head=-2, kind="oxmace", hand=(80, -470), ang=-20, lean=12, wind=1.2)
        gallop31(an, c, t, lt - c1, "g316", "rostam", rp, w, dk, face=-1, x=520)

    def red():
        lt3 = lt - c2
        focus = (560, 700)
        zoom = 1.0 + 0.05 * ease(lt3 / (c3 - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        field31(an, c, t, cam, "f316", 900, w, dk + 0.08, 0.0, fort_on=False)
        with cam(0.6):
            for (x, s_, col) in ((-40, 0.7, (140, 96, 80)), (230, 0.86, (172, 146, 116)), (500, 0.6, (126, 104, 96))):
                S.tent(c, x, 925, s_, t + x, mixc(col, (60, 36, 44), 0.35))
        rr = 22 * math.sin(clamp((lt3 - 0.3) / 1.6) * math.pi) if 0.3 < lt3 < 1.9 else 0.0

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                for k, (x, sc, look) in enumerate(((230, 0.5, "warrior_ir"), (470, 0.46, "guard"))):
                    fallen(cc, x, 990, sc, 1.0, t, {"hand": (40, -262)}, look, 1)
                host(cc, lt3, t, 330, 1040, 0.55, -1, IR_LOOKS, 120, 4)
        an.figures(c, figs, (255, 150, 100), (0, 200, 1080, 1300), alpha=160)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("s:")
                horse(cc, 760, 1070, 0.8, -1, colt(ps(t, 0.0, head=-4, kind="mace", hand=(110, -470), ang=-16), t, rear=rr), t)
                tag("")
        an.figures(c, fs, COLT, (0, 100, 1080, 1400), alpha=200, anchors=True)
        blood(c, A("s:tip"), t, sstep(0.3, 1.0, lt3))
        vig(an, c, 150)

    def roar():
        lt4 = lt - c3
        k = sstep(0.1, 0.5, lt4) * (1 - sstep(2.4, 3.0, lt4))
        rr = 20 * math.sin(clamp(lt4 / 1.6) * math.pi) if lt4 < 1.6 else 0.0
        rp = pr(t, 12 * k * (0.8 + 0.2 * math.sin(t * 17)), head=-12 * k, kind="oxmace", hand=(mix(110, 90, k), mix(-320, -500, k)), ang=mix(20, -26, k),
                lean=-4 * k)
        close31(an, c, t, lt4, dur - c3, "c316b", "rostam", rp, zk=0.07, warm=w, dusk=dk + 0.1, hp={"rear": rr} if rr > 1 else None,
                after=lambda c_, cam_: P16.dust_puff(c_, 560, 1150, t, 0.2, lt4, 1.2))

    cuts(c, lt, [(0.0, fear), (c1, back), (c2, red), (c3, roar)], 0.35)


# ================================================================== S07 the accusation
def p31_s07(an, c, t):
    """At sunset, among the fallen, the two face each other: 'You bloodthirsty Turk! Who in Iran ever made war on you?'
    -- Rostam close, his mace pointing: 'Why do you fall on them all, like a wolf among the sheep?' -- Sohrab close,
    calm, pointing back toward the Turanian camp: 'And the army of Turan? They had no part in our fight.' -- 'You
    attacked them first... and not one of them had sought a fight with you.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    w, dk = WARM["S07"], DUSK["S07"]

    def two():
        point = sstep(0.4, 1.0, lt)
        rpR = pr(t, jaw(an, "ROSTAM", t, 9), head=-3, kind="oxmace", hand=(mix(110, 160, point), mix(-320, -380, point)), ang=mix(20, 70, point))
        rpS = ps(t, 0.0, head=2, kind="mace", hand=(110, -300), ang=50)
        Rt = (250, 1040, 0.84, 1, rakhsh(rpR, t))
        St = (830, 1040, 0.8, -1, colt(rpS, t))

        def front(cam):
            pass
        cam, zoom = two31(an, c, t, lt, c1 + 0.4, "f317", Rt, St, w, dk, 0.05, (540, 660))
        blood(c, A("s:tip"), t, 0.7)
        vig(an, c, 150)

    def rostam():
        lt2 = lt - c1
        rp = pr(t, jaw(an, "ROSTAM", t, 9), head=-4, kind="oxmace", hand=(150, -380), ang=70)
        close31(an, c, t, lt2, c2 - c1 + 0.4, "c317", "rostam", rp, zk=0.07, warm=w, dusk=dk)

    def sohrab():
        lt3 = lt - c2
        point = sstep(L[2][0] + 0.2, L[2][0] + 0.8, lt) * (1 - sstep(L[3][0], L[3][0] + 0.6, lt))
        accuse = sstep(L[3][0] + 0.2, L[3][0] + 0.8, lt)
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=2 - 2 * accuse, kind="mace", hand=(110, -300), ang=50,
                rhand=(mix(-20, -150, point) + 150 * accuse * 0.9, mix(-290, -400, max(point, accuse))), rhand_kind="open")
        cam = close31(an, c, t, lt3, dur - c2, "c317b", "sohrab", rp, zk=0.06, warm=w, dusk=dk, anchors=True)

    cuts(c, lt, [(0.0, two), (c1, rostam), (c2, sohrab)], 0.35)


# ================================================================== S08 + END a gallows and a throne
def p31_s08(an, c, t):
    """Rostam close at dusk, looking at the darkening sky: 'The day is growing dark.' -- a pale vision of a gallows and
    a throne in the sky behind him: 'On this field there is a gallows... and there is a throne.' -- the two: Rostam raises
    his mace to the sky, Sohrab raises his in answer: 'Tomorrow at dawn, we meet again with the sword of vengeance...'
    -- '...and we will see what God wills.' -- far away on the field at nightfall the two ride apart to their armies,
    fires lighting in both camps, the first stars: 'Night fell on the field, and father and son rode back to their
    armies.' -- 'Neither of them knew what the dawn would bring.' (END: the shot goes on)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(6)]
    c1 = L[2][0] - 0.3
    c2 = L[4][0] - 0.3
    w, dk = WARM["S08"], DUSK["S08"]

    def dark():
        vis = sstep(L[1][0] - 0.2, L[1][0] + 0.9, lt)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=mix(-8, 2, sstep(L[1][0] - 0.4, L[1][0] + 0.4, lt)), kind="oxmace", hand=(110, -320), ang=20)
        close31(an, c, t, lt, c1 + 0.4, "c318", "rostam", rp, x=330, zk=0.06, warm=w, dusk=dk,
                before=lambda c_, cam_: gallows_throne(c_, cam_, vis, t, 700, 700, 0.8))

    def oath():
        lt2 = lt - c1
        up = sstep(0.6, 1.6, lt2)
        ans = sstep(L[3][0] - c1 + 0.2, L[3][0] - c1 + 1.2, lt2)
        rpR = pr(t, jaw(an, "ROSTAM", t, 8), head=-6 * up, kind="oxmace", hand=(mix(110, 70, up), mix(-320, -560, up)), ang=mix(20, -10, up))
        rpS = ps(t, 0.0, head=2 - 6 * ans, kind="mace", hand=(mix(110, 70, ans), mix(-300, -540, ans)), ang=mix(50, -10, ans))
        Rt = (250, 1040, 0.84, 1, rakhsh(rpR, t))
        St = (830, 1040, 0.8, -1, colt(rpS, t))
        two31(an, c, t, lt2, c2 - c1 + 0.4, "f318", Rt, St, w, dk + 0.12, 0.05, (540, 660), fires=0.3)
        vig(an, c, 150)

    def night():
        lt3 = lt - c2
        d3 = dur - c2
        u = ease(clamp(lt3 / (d3 - 2.0)))
        dd = mix(dk + 0.2, 1.0, clamp(lt3 / 8.0))
        focus = (540, 800)
        zoom = 1.0 + 0.04 * ease(lt3 / d3)
        cam = Cam(c, focus, zoom)
        field31(an, c, t, cam, "f318b", 880, w, dd, fires=sstep(1.0, 5.0, lt3), stars=sstep(3.0, 9.0, lt3))

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(470, 120, u), 925, 0.3, -1, rakhsh(pr(t, 0.0, head=8, kind="oxmace", hand=(110, -320), ang=20), t,
                                                                "walk", lt3 * 1.1), t)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(620, 960, u), 925, 0.29, 1, colt(ps(t, 0.0, head=8, kind="mace", hand=(110, -320), ang=20), t,
                                                              "walk", lt3 * 1.1 + 0.5), t)
        an.figures(c, fr, GOLDR, (0, 400, 1080, 1200), alpha=mix(180, 120, dd))
        an.figures(c, fs, COLT, (0, 400, 1080, 1200), alpha=mix(200, 140, dd))
        vig(an, c, 160)

    cuts(c, lt, [(0.0, dark), (c1, oath), (c2, night)], 0.45)


P31 = {"S01": p31_s01, "TITLE": p31_s01, "S02": p31_s02, "S03": p31_s03, "S04": p31_s04, "S05": p31_s05, "S06": p31_s06,
       "S07": p31_s07, "S08": p31_s08, "END": p31_s08}
SHIFT31 = {}

register(P31, SHIFT31)
