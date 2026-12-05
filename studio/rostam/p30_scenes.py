"""Part 30 (The First Duel; row 15 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p29_scenes (and through it parts 15-28's helpers) and registers part 30's shots.
New here, to reuse: two30() (Rostam and Sohrab face to face on their horses, medium shot; both anchor sets are computed
first so their weapons can meet), contact() (where two weapons meet at the moment of a blow, from an anchor pass of the
poses at that moment), strike() (a swing that peaks at the blow), sparks() (iron on iron), shards() (pieces flying and
falling to the ground: spear points, a shattered blade, torn armour), gallop30() (a rider galloping close, the plain
scrolling behind), fish() (a fish and her young in the water), the wild ass with her foal, bow poses with strings.
The light turns from midday to late afternoon over the part (WARM). Line timings come from p30/audio/timeline.json (LN).
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p15_scenes as M
import p16_scenes as P16
import p17_scenes as Q17
import p22_scenes as Z
import p28_scenes as V
import p29_scenes as R
from ep01_scenes import loc, jaw, get, vig, tag, A, ground, INK, Scroller
from p05_scenes import register
from p07_scenes import LN
from p09_scenes import bow_string
from p11_scenes import COLT
from p13_scenes import cuts

GOLDR, MID = R.GOLDR, R.MID
field29, rakhsh, duel, close29, air_dust = R.field29, R.rakhsh, R.duel, R.close29, R.air_dust
colt = Q17.colt
P = "p30"
WARM = {"S01": 0.6, "S02": 0.12, "S03": 0.18, "S04": 0.26, "S05": 0.34, "S06": 0.44, "S07": 0.52, "S08": 0.6}


# ------------------------------------------------------------------ poses
def pr(t, jw=0.0, head=0.0, kind="oxmace", hand=(110, -330), ang=10.0, rhand=(60, -290), lean=0.0, pant=0.0, **kw):
    """Rostam in the saddle with a weapon: kind 'oxmace' / 'lance' / 'sword' / 'bow' at angle ang (deg)."""
    P_ = {"hand_kind": kind, "hand": hand, "rhand": rhand, "jaw": jw, "lean": lean + 4 * pant,
          "head": 2 + head + 1.5 * math.sin(t * 0.6) + pant * (3 + 3 * math.sin(t * 5.2)), "wind": 0.8}
    P_[{"oxmace": "mace", "mace": "mace", "lance": "lance", "sword": "sword", "bow": "bow"}.get(kind, "mace")] = ang
    P_.update(kw)
    return P_


def ps(t, jw=0.0, head=0.0, kind="lance", hand=(100, -330), ang=0.0, rhand=(-20, -280), lean=0.0, pant=0.0, **kw):
    """Sohrab in the saddle with a weapon (as pr)."""
    P_ = {"hand_kind": kind, "hand": hand, "rhand": rhand, "jaw": jw, "lean": lean + 4 * pant,
          "head": 1 + head + math.sin(t * 0.7) + pant * (3 + 3 * math.sin(t * 5.6 + 1)), "wind": 0.9}
    P_[{"oxmace": "mace", "mace": "mace", "lance": "lance", "sword": "sword", "bow": "bow"}.get(kind, "mace")] = ang
    P_.update(kw)
    return P_


def tired(t, k=1.0, seed=0.0):
    """A horse standing exhausted: head down, flanks heaving, legs trembling a little."""
    return {"gait": "stand", "neck": 10 + 22 * k + 3 * math.sin(t * 2.4 + seed), "head": 8 * k + 3 * math.sin(t * 1.7 + seed),
            "sink": 0.06 * k * (1 + math.sin(t * 7 + seed)) * 0.5, "tail": 4 * math.sin(t * 1.3 + seed)}


# ------------------------------------------------------------------ blows, sparks, flying pieces
def strike(lt, tk, up=0.28, down=0.45):
    """0 -> 1 -> 0 around a blow at lt = tk: the swing rises in `up` seconds and falls back in `down`."""
    if lt < tk - up or lt > tk + down:
        return 0.0
    if lt <= tk:
        return ease((lt - (tk - up)) / up)
    return 1 - ease((lt - tk) / down)


def contact(c, t, focus, zoom, Rt, St, name="tip"):
    """Screen points of both weapons' anchors (default 'tip') for the riders Rt / St = (x, y, s, face, P) and their
    midpoint, from an anchor pass (call before duel(), which recomputes the current anchors)."""
    ANCH.clear()
    Pen.mode = "anchor"
    with Cam(c, focus, zoom)(1.0):
        tag("r:")
        horse(c, Rt[0], Rt[1], Rt[2], Rt[3], Rt[4], t)
        tag("s:")
        horse(c, St[0], St[1], St[2], St[3], St[4], t)
        tag("")
    Pen.mode = "fill"
    a, b = A("r:" + name), A("s:" + name)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if a and b else None
    return a, b, mid


def sparks(c, p, t0, lt, n=18, seed=0, s=1.0):
    """Sparks bursting where iron meets iron at lt = t0 (bright paint, gone in 0.55 s)."""
    u = lt - t0
    if p is None or u < 0 or u > 0.55:
        return
    k = 1 - u / 0.55
    rnd = random.Random(seed)
    S.glow(c, p[0], p[1], 150 * s, (255, 214, 150), 230 * k)
    pt = skia.Paint(AntiAlias=True)
    pt.setStrokeCap(skia.Paint.kRound_Cap)
    pt.setStrokeWidth(3.2 * s)
    for _ in range(n):
        ang = rnd.uniform(0, math.tau)
        v = rnd.uniform(300, 700) * s
        d0, d1 = v * u, v * u + 30 * s
        g = 340 * u * u * s
        pt.setColor(C(255, mix(250, 170, 1 - k), mix(210, 90, 1 - k), 255 * k))
        c.drawLine(p[0] + math.cos(ang) * d0, p[1] + math.sin(ang) * d0 + g, p[0] + math.cos(ang) * d1, p[1] + math.sin(ang) * d1 + g, pt)


BLADE = [[(-5, -70), (5, -70), (4, 60), (0, 80), (-4, 60)], [(-5, -34), (5, -34), (4, 34), (-4, 34)], [(-4, -16), (4, -16), (3, 16), (-3, 16)]]
POINT = [[(0, -40), (10, -6), (6, 18), (-6, 18), (-10, -6)], [(-3.5, -40), (3.5, -40), (3.5, 40), (-3.5, 40)]]
PLATES = [[(-26, -14), (24, -16), (22, 14), (-24, 16)], [(-18, -10), (18, -12), (16, 12), (-18, 10)], [(-14, -18), (14, -18), (12, 18), (-12, 18)],
          [(-30, -8), (30, -8), (28, 8), (-28, 8)], [(-12, -12), (12, -12), (10, 12), (-10, 12)]]


def shards(c, p, t0, lt, pieces, seed=0, s=1.0, gy=None, vx=(-420, 420), vy=(-700, -300), col=INK):
    """Pieces flying from p at lt = t0 and tumbling down (plain dark paint); with gy they come to rest on the ground."""
    u = lt - t0
    if p is None or u < 0:
        return
    rnd = random.Random(seed)
    pt = paint(C(*col))
    for poly in pieces:
        ux, uy, spin = rnd.uniform(*vx), rnd.uniform(*vy), rnd.uniform(-900, 900)
        uu = u
        if gy is not None:
            dy = (gy - p[1]) / s
            land = (-uy + math.sqrt(uy * uy + 4 * 1300 * max(dy, 0.0))) / (2 * 1300)
            uu = min(u, land)
        x = p[0] + ux * uu * s
        y = p[1] + (uy * uu + 1300 * uu * uu) * s
        if gy is None and u > 2.5:
            continue
        c.save()
        c.translate(x, y)
        c.rotate(spin * uu)
        c.scale(s, s)
        c.drawPath(ppath(poly), pt)
        c.restore()


# ------------------------------------------------------------------ shots on the field
def two30(an, c, t, lt, dur, key, Rt, St, warm, zk=0.05, focus=(540, 680), zoom0=0.0, er=None, es=None, gy=880, front=None):
    """Rostam (Rt) and Sohrab (St) on the field, medium shot; returns (cam, zoom)."""
    zoom = 1.0 + zoom0 + zk * ease(lt / max(dur, 0.1))
    cam = duel(an, c, t, focus, zoom, lambda cm: field29(an, c, t, cm, key, gy, MID, warm), Rt, St, er, es, True, front=front)
    return cam, zoom


def gallop30(an, c, t, lt, key, who, rp, warm, s=1.0, x=600, y=1250, speed=520):
    """A rider galloping close to the left (Sohrab) or the right (Rostam), the plain scrolling behind."""
    R.sky29(c, MID, warm, 1000)
    S.sun(c, 860 if who == "sohrab" else 220, 520, 58, (255, 246, 222), mixc((255, 214, 150), (255, 166, 100), warm), 520, 150)
    cols = [mixc((150, 146, 168), (156, 112, 124), warm), mixc((176, 140, 120), (184, 124, 104), warm), mixc((214, 172, 120), (220, 160, 108), warm)]
    c.save()
    if who == "sohrab":
        c.translate(W, 190)
        c.scale(-1, 1)
    else:
        c.translate(0, 190)
    get(an, key, lambda: Scroller(301)).draw(c, lt + 3.0, speed, cols)
    c.restore()

    def figs(cc):
        if who == "sohrab":
            horse(cc, x, y, s, -1, colt(rp, t, "gallop", t * 2.2), t)
        else:
            horse(cc, x, y, s, 1, rakhsh(rp, t, "gallop", t * 2.1), t)
    an.figures(c, figs, COLT if who == "sohrab" else GOLDR, (0, 0, 1080, 1700), alpha=195)
    Q17.trail(c, x, y - 20, lt, t, 1.0, 1 if who == "sohrab" else -1, 7)
    vig(an, c, 150)


def fish(c, x, y, s, t, face=1, ph=0.0, col=INK):
    """A fish swimming (plain paint), facing +x when face=1."""
    sw = math.sin(t * 5 + ph)
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    pt = paint(C(*col))
    c.drawPath(spath([(64, 2), (46, -16), (6, -24), (-36, -16), (-60, -4, 0), (-60, 4, 0), (-36, 16), (6, 22), (46, 14)]), pt)
    c.drawPath(spath([(-56, 0, 0), (-100, -26 + 10 * sw, 0), (-88, 0), (-100, 26 + 10 * sw, 0)]), pt)
    c.drawPath(spath([(0, -22, 0), (-24, -40), (-30, -20, 0)]), pt)
    c.drawPath(spath([(4, 18, 0), (-12, 34 + 4 * sw), (-18, 16, 0)]), pt)
    c.drawCircle(42, -4, 3.5, paint(C(230, 220, 190)))
    c.restore()


# ================================================================== S01 + TITLE (hook)
def p30_s01(an, c, t):
    """Hook + title: Rostam close on Rakhsh in the late light, panting, his sword broken in his hand: 'I have fought the
    White Demon himself...' -- '...but I have never seen a fight like this.' -- Sohrab close, panting too, his broken
    sword low (the title comes up)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    c1 = L[1][1] + 0.3
    w = WARM["S01"]

    def him():
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=3, kind="sword", hand=(120, -320), ang=40, broken=True, pant=1.0)
        close29(an, c, t, lt, c1 + 0.4, "c301", "rostam", rp, zk=0.06, warm=w, hp=tired(t, 0.5),
                after=lambda c_, cam_: air_dust(c_, t, 1100, w, 4, 70))

    def son():
        lt2 = lt - c1
        rp = ps(t, 0.0, head=4, kind="sword", hand=(110, -310), ang=50, broken=True, pant=1.0)
        close29(an, c, t, lt2, dur - c1, "c301b", "sohrab", rp, zk=0.05, warm=w, hp=tired(t, 0.5, 1.0),
                after=lambda c_, cam_: air_dust(c_, t, 1100, w, 4, 70))

    cuts(c, lt, [(0.0, him), (c1, son)], 0.4)


# ================================================================== S02 face to face, then apart
def p30_s02(an, c, t):
    """The two face to face: 'Sohrab had asked the old warrior: "Are you Rostam?"' -- 'And Rostam had said no.' (Rostam
    turns his head away) -- Rostam close, a pale little boy in the sky behind him (the son he imagines): 'He did not know
    that this young Turk was his own son.' -- they wheel and ride apart: 'So father and son rode out to fight.' -- at the
    two ends of a narrow field they turn and level their spears: 'They chose a narrow field, and fought with short
    spears.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(5)]
    c1 = L[2][0] - 0.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    w = WARM["S02"]

    def faces():
        away = sstep(L[1][0] + 0.2, L[1][0] + 1.2, lt)
        Rt = (250, 1000, 0.8, 1, rakhsh(pr(t, 0.0, head=2 + 8 * away), t))
        St = (830, 1000, 0.76, -1, colt(ps(t, 0.0, head=2), t))
        two30(an, c, t, lt, c1 + 0.4, "f302", Rt, St, w, 0.06, (540, 650), 0.03)
        vig(an, c, 145)

    def boy():
        lt2 = lt - c1
        vis = sstep(0.4, 1.8, lt2)
        close29(an, c, t, lt2, c2 - c1 + 0.4, "c302", "rostam", pr(t, 0.0, head=4), zk=0.07, warm=w,
                before=lambda c_, cam_: Z.child_vision(c_, cam_, 0.75 * vis, t, 790, 1040, 0.5))

    def apart():
        lt3 = lt - c2
        u = ease(clamp(lt3 / (c3 - c2 + 0.4)))
        Rt = (mix(330, -120, u), 1000, 0.78, -1, rakhsh(pr(t, 0.0), t, "walk", lt3 * 1.6))
        St = (mix(760, 1220, u), 1000, 0.74, 1, colt(ps(t, 0.0), t, "walk", lt3 * 1.6 + 0.4))
        two30(an, c, t, lt3, c3 - c2 + 0.4, "f302b", Rt, St, w, 0.0, (540, 680), -0.02)
        with Cam(c, (540, 680), 0.98)(0.85):
            for x in (Rt[0] + 140, St[0] - 140):
                S.dust(c, x, 980, 70, t, (236, 206, 160), 70, int(x) % 7)
        vig(an, c, 145)

    def level():
        lt4 = lt - c3
        lv = sstep(1.0, 2.2, lt4)
        Rt = (150, 1000, 0.72, 1, rakhsh(pr(t, 0.0, kind="lance", hand=(mix(100, 112, lv), mix(-330, -346, lv)), ang=84 * lv), t,
                                         rear=12 * sstep(0.2, 0.6, lt4) * (1 - sstep(0.9, 1.4, lt4))))
        St = (930, 1000, 0.7, -1, colt(ps(t, 0.0, kind="lance", hand=(mix(100, 112, lv), mix(-330, -346, lv)), ang=84 * lv), t,
                                       rear=12 * sstep(0.4, 0.8, lt4) * (1 - sstep(1.1, 1.6, lt4))))
        two30(an, c, t, lt4, dur - c3, "f302c", Rt, St, w, 0.05, (540, 680))
        vig(an, c, 145)

    cuts(c, lt, [(0.0, faces), (c1, boy), (c2, apart), (c3, level)], 0.4)


# ================================================================== S03 the spears
def p30_s03(an, c, t):
    """The field from far, the two hosts at the edges, the two riders small in the middle: 'The two armies watched in
    silence.' -- Sohrab galloping close, his spear couched: 'Come, old man! Show me your strength!' -- they meet in the
    middle, spear on spear, the points break off and spin away: 'They struck until the points broke off their spears.'
    -- they wheel, throw down the broken shafts and draw their swords: 'Then they turned their reins to the left, and
    drew their Indian swords.'"""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[1][1] + 0.6
    c3 = L[3][0] - 0.3
    w = WARM["S03"]
    tk = c2 + 1.25                      # the spears meet
    focus = (540, 680)

    def far():
        zoom = 1.0 + 0.04 * ease(lt / (c1 + 0.4))
        cam = Cam(c, focus, zoom)
        field29(an, c, t, cam, "f303", 800, MID, w)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 420, 900, 0.3, 1, rakhsh(pr(t, 0.0, kind="lance", hand=(112, -346), ang=84), t), t)
                horse(cc, 670, 900, 0.29, -1, colt(ps(t, 0.0, kind="lance", hand=(112, -346), ang=84), t), t)
        an.figures(c, figs, GOLDR, (0, 300, 1080, 1100), alpha=170)
        with cam(1.0):
            air_dust(c, t, 900, w, 3, 50)
        vig(an, c, 140)

    def gallop():
        lt2 = lt - c1
        rp = ps(t, jaw(an, "SOHRAB", t, 9), head=-2, kind="lance", hand=(112, -346), ang=84, lean=10)
        gallop30(an, c, t, lt2, "g303", "sohrab", rp, w)

    def pos(l):
        """The riders at shot time l: galloping in, meeting at tk, recoiling."""
        u = clamp((l - (tk - 1.3)) / 1.3)
        broke = l > tk + 0.02
        rec = sstep(tk, tk + 0.5, l)
        rr = 22 * math.sin(clamp((l - tk) / 1.1) * math.pi) if tk < l < tk + 1.1 else 0.0
        lv = 1.0 - 0.6 * rec
        rpR = pr(t, 0.0, kind="lance", hand=(112, -346), ang=84 * lv, lean=8 * (1 - rec), broken=broke)
        rpS = ps(t, 0.0, kind="lance", hand=(112, -346), ang=84 * lv, lean=8 * (1 - rec), broken=broke)
        xr = mix(-420, 182, u) - 30 * rec
        xs = mix(1500, 860, u) + 30 * rec
        g = "gallop" if u < 1 else "stand"
        Rt = (xr, 1000, 0.7, 1, rakhsh(rpR, t, g, t * 2.1, rear=rr))
        St = (xs, 1000, 0.68, -1, colt(rpS, t, g, t * 2.2, rear=rr * 0.9))
        return Rt, St

    def clash():
        lt3 = lt - c2 + (c2 - c2)
        zoom = 1.04 + 0.03 * ease((lt - c2) / (c3 - c2 + 0.4))
        a, b, mid = contact(c, t, focus, zoom, *pos(tk))
        Rt, St = pos(lt)
        two30(an, c, t, lt3, 1.0, "f303b", Rt, St, w, 0.0, focus, zoom - 1.0)
        sparks(c, mid, tk, lt, 22, 3, 1.1)
        shards(c, a, tk, lt, POINT, 11, 0.9, 1000, (-300, 120), (-900, -500))
        shards(c, b, tk, lt, POINT, 12, 0.9, 1000, (-120, 300), (-900, -500))
        P16.dust_puff(c, 540, 960, t, tk, lt, 0.9)
        if lt < tk:
            with Cam(c, focus, zoom)(1.0):
                Q17.trail(c, Rt[0], 990, lt, t, 1.0, -1, 2)
                Q17.trail(c, St[0], 990, lt, t, 1.0, 1, 4)
        vig(an, c, 145)

    def swords():
        lt4 = lt - c3
        draw_ = sstep(1.2, 2.2, lt4)
        hasr = lt4 > 0.3
        rpR = pr(t, 0.0, kind="sword", hand=(mix(40, 130, draw_), mix(-250, -420, draw_)), ang=mix(170, 20, draw_)) if hasr else \
            pr(t, 0.0, kind="lance", hand=(112, -346), ang=40, broken=True)
        rpS = ps(t, 0.0, kind="sword", hand=(mix(40, 130, draw_), mix(-250, -420, draw_)), ang=mix(170, 20, draw_)) if hasr else \
            ps(t, 0.0, kind="lance", hand=(112, -346), ang=40, broken=True)
        turn = sstep(0.0, 0.8, lt4)
        Rt = (mix(100, 230, turn), 1000, 0.8, 1, rakhsh(rpR, t, "walk" if turn < 1 else "stand", lt4 * 1.4))
        St = (mix(980, 860, turn), 1000, 0.76, -1, colt(rpS, t, "walk" if turn < 1 else "stand", lt4 * 1.4 + 0.5))
        two30(an, c, t, lt4, dur - c3, "f303c", Rt, St, w, 0.05, focus)
        vig(an, c, 145)

    cuts(c, lt, [(0.0, far), (c1, gallop), (c2, clash), (c3, swords)], 0.35)


# ================================================================== S04 the swords
SR, SS_ = (230, 1060, 0.92), (870, 1060, 0.88)          # the riders' places in the sword fight (x, y, s)


def sword_pos(t, l, blows, broken=False):
    """Both riders swinging their swords at each other; the blades meet at each time in blows."""
    k = max((strike(l, tb) for tb in blows), default=0.0)
    alt = max((strike(l, tb, 0.3, 0.5) for tb in blows[1::2]), default=0.0)
    rpR = pr(t, 0.0, kind="sword", hand=(mix(70, 150, k), mix(-450, -360, k)), ang=mix(-30, 62, k), lean=6 * k - 2 * alt, broken=broken)
    rpS = ps(t, 0.0, kind="sword", hand=(mix(70, 150, k), mix(-450, -360, k)), ang=mix(-30, 62, k), lean=6 * k - 2 * alt, broken=broken)
    Rt = (SR[0] + 30 * k, SR[1], SR[2], 1, rakhsh(rpR, t, rear=8 * alt))
    St = (SS_[0] - 30 * k, SS_[1], SS_[2], -1, colt(rpS, t, rear=8 * (k - alt)))
    return Rt, St


def p30_s04(an, c, t):
    """Close two-shot: blow after blow, the swords meet and the sparks fly: 'Sparks flew from the iron.' -- Rostam close,
    sword high: 'You strike hard, young Turk!' -- Sohrab close: 'And you are strong... for an old man!' -- the two again,
    two last blows and both blades shatter into pieces: 'Blow after blow... until both swords shattered.'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    w = WARM["S04"]
    focus = (550, 640)
    blows_a = [0.6, 1.5, 2.4, 3.2]
    blows_d = [c3 + 0.7, c3 + 1.7, c3 + 2.6]
    shatter = blows_d[-1]

    def fight(blows, lt0, d0, key, broken_at=None):
        zoom = 1.06 + 0.04 * ease((lt - lt0) / d0)
        brk = broken_at is not None and lt > broken_at + 0.02
        for tb in blows:
            if abs(lt - tb) < 0.6:
                a, b, mid = contact(c, t, focus, zoom, *sword_pos(t, tb, blows))
                break
        else:
            mid = a = b = None
        Rt, St = sword_pos(t, lt, blows, brk)
        two30(an, c, t, lt - lt0, d0, key, Rt, St, w, 0.0, focus, zoom - 1.0)
        for i, tb in enumerate(blows):
            if abs(lt - tb) < 0.6:
                sparks(c, mid, tb, lt, 20, 31 + i, 1.0 + 0.4 * (tb == broken_at))
        if broken_at is not None:
            a2, b2, mid2 = contact(c, t, focus, zoom, *sword_pos(t, broken_at, blows))
            shards(c, a2, broken_at, lt, BLADE, 41, 0.9, focus[1] + (1060 - focus[1]) * zoom, (-380, 160), (-800, -400))
            shards(c, b2, broken_at, lt, BLADE, 42, 0.9, focus[1] + (1060 - focus[1]) * zoom, (-160, 380), (-800, -400))
        vig(an, c, 145)

    def rostam():
        lt2 = lt - c1
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=-1, kind="sword", hand=(90, -440), ang=-10, pant=0.4)
        close29(an, c, t, lt2, c2 - c1 + 0.4, "c304", "rostam", rp, zk=0.07, warm=w)

    def sohrab():
        lt3 = lt - c2
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-3, kind="sword", hand=(100, -420), ang=0, pant=0.3)
        close29(an, c, t, lt3, c3 - c2 + 0.4, "c304b", "sohrab", rp, zk=0.07, warm=w)

    cuts(c, lt, [(0.0, lambda: fight(blows_a, 0.0, c1 + 0.4, "f304")), (c1, rostam), (c2, sohrab),
                 (c3, lambda: fight(blows_d, c3, dur - c3, "f304b", shatter))], 0.3)


# ================================================================== S05 the maces
MR, MS = (250, 1060, 0.92), (850, 1060, 0.88)


def mace_pos(t, l, blows, bent=0.0, lift=1.0):
    """Both riders swinging maces (Rostam his ox-headed mace, Sohrab a mace); lift 0..1 raises them from the saddle."""
    k = max((strike(l, tb, 0.35, 0.55) for tb in blows), default=0.0)
    hand = (mix(60, mix(104, 150, k), lift), mix(-270, mix(-440, -360, k), lift))
    ang = mix(150, mix(14, 66, k), lift)
    rpR = pr(t, 0.0, kind="oxmace", hand=hand, ang=ang, lean=7 * k, bent=bent * 26)
    rpS = ps(t, 0.0, kind="mace", hand=hand, ang=ang, lean=7 * k, bent=-bent * 30)
    Rt = (MR[0] + 26 * k, MR[1], MR[2], 1, rakhsh(rpR, t, rear=6 * k))
    St = (MS[0] - 26 * k, MS[1], MS[2], -1, colt(rpS, t, rear=6 * k))
    return Rt, St


def p30_s05(an, c, t):
    """They throw down the broken hilts and take up their maces: 'Then they took up their heavy maces.' -- Sohrab close,
    swinging: 'Your arm is getting tired, old man!' -- Rostam close, the ox-headed mace high: 'Not yet, boy. Not yet!' --
    the two: the maces crash together and bend: 'They struck so hard that the maces bent.' -- armour plates fall from the
    horses and the riders, the horses stagger: 'The armour fell from their horses, and the riders' mail was torn apart.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(5)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    c4 = L[4][0] - 0.3
    w = WARM["S05"]
    focus = (550, 640)
    blows = [c3 + 0.6, c3 + 1.6, c3 + 2.6]

    def take():
        zoom = 1.04 + 0.03 * ease(lt / (c1 + 0.4))
        lift = sstep(1.0, 2.2, lt)
        if lt < 0.9:
            Rt = (MR[0], MR[1], MR[2], 1, rakhsh(pr(t, 0.0, kind="sword", hand=(110, -330), ang=40, broken=True), t))
            St = (MS[0], MS[1], MS[2], -1, colt(ps(t, 0.0, kind="sword", hand=(110, -330), ang=40, broken=True), t))
        else:
            Rt, St = mace_pos(t, lt, [], 0.0, lift)
        cam, zm = two30(an, c, t, lt, c1 + 0.4, "f305", Rt, St, w, 0.0, focus, zoom - 1.0)
        for k, (x0, side) in enumerate(((MR[0] + 150, -1), (MS[0] - 150, 1))):
            p0 = (focus[0] + (x0 - focus[0]) * zm, focus[1] + (720 - focus[1]) * zm)
            shards(c, p0, 0.7, lt, [[(-5, -24), (5, -24), (4, 20), (-4, 20)], [(-22, -5), (22, -5), (18, 5), (-18, 5)]], 50 + k, 1.0,
                   focus[1] + (1060 - focus[1]) * zm, (side * 40, side * 140), (-260, -120))
        vig(an, c, 145)

    def sohrab():
        lt2 = lt - c1
        k = strike(lt, L[1][0] + 0.7, 0.4, 0.6)
        rp = ps(t, jaw(an, "SOHRAB", t, 9), head=-2, kind="mace", hand=(mix(70, 140, k), mix(-460, -380, k)), ang=mix(-30, 50, k), lean=5 * k)
        close29(an, c, t, lt2, c2 - c1 + 0.4, "c305", "sohrab", rp, zk=0.07, warm=w)

    def rostam():
        lt3 = lt - c2
        up = sstep(L[2][0] - 0.2, L[2][0] + 0.5, lt)
        rp = pr(t, jaw(an, "ROSTAM", t, 8), head=-2, kind="oxmace", hand=(mix(110, 80, up), mix(-330, -480, up)), ang=mix(10, -24, up), pant=0.3)
        close29(an, c, t, lt3, c3 - c2 + 0.4, "c305b", "rostam", rp, zk=0.07, warm=w)

    def crash():
        lt4 = lt - c3
        zoom = 1.06 + 0.04 * ease(lt4 / (c4 - c3 + 0.4))
        bent = sum(0.34 for tb in blows if lt > tb)
        mid = None
        for tb in blows:
            if abs(lt - tb) < 0.6:
                a, b, mid = contact(c, t, focus, zoom, *mace_pos(t, tb, blows, sum(0.34 for x in blows if x < tb)))
        Rt, St = mace_pos(t, lt, blows, bent)
        two30(an, c, t, lt4, 1.0, "f305b", Rt, St, w, 0.0, focus, zoom - 1.0)
        for i, tb in enumerate(blows):
            if abs(lt - tb) < 0.6:
                sparks(c, mid, tb, lt, 16, 61 + i, 1.2)
                P16.dust_puff(c, mid[0] if mid else 540, (mid[1] if mid else 700) + 60, t, tb, lt, 0.6)
        vig(an, c, 145)

    def armour():
        lt5 = lt - c4
        zoom = 1.04 + 0.03 * ease(lt5 / (dur - c4))
        sink = sstep(0.2, 1.0, lt5)
        xr, xs = 210, 890
        Rt = (xr, MR[1], MR[2], 1, rakhsh(pr(t, 0.0, kind="oxmace", hand=(120, -300), ang=70, bent=26 * 1.0, lean=6 * sink, pant=sink), t,
                                          **{k: v for k, v in tired(t, sink).items() if k != "gait"}))
        St = (xs, MS[1], MS[2], -1, colt(ps(t, 0.0, kind="mace", hand=(120, -300), ang=70, bent=-30 * 1.0, lean=6 * sink, pant=sink), t,
                                         **{k: v for k, v in tired(t, sink, 1.0).items() if k != "gait"}))
        cam, zm = two30(an, c, t, lt5, dur - c4, "f305c", Rt, St, w, 0.0, focus, zoom - 1.0)
        gy = focus[1] + (1060 - focus[1]) * zm
        # horse armour slides off the rumps and chests (against the bright ground), mail rings from the riders' waists
        drops = [(xr - 130, 800, -1, 0.2, PLATES[:3]), (xs + 130, 800, 1, 0.5, PLATES[1:4]), (xr + 230, 860, 1, 1.0, PLATES[2:4]),
                 (xs - 230, 860, -1, 1.3, PLATES[3:5]), (xr - 20, 700, -1, 2.2, PLATES[4:]), (xs + 20, 700, 1, 2.6, PLATES[:1]),
                 (xr - 150, 840, -1, 3.0, PLATES[1:3]), (xs + 150, 840, 1, 3.4, PLATES[2:4])]
        for k, (x0, y0, side, t0, pcs) in enumerate(drops):
            p0 = (focus[0] + (x0 - focus[0]) * zm, focus[1] + (y0 - focus[1]) * zm)
            shards(c, p0, t0, lt5, pcs, 70 + k, 1.6, gy, (side * 80, side * 240), (-320, -120))
        vig(an, c, 145)

    cuts(c, lt, [(0.0, take), (c1, sohrab), (c2, rostam), (c3, crash), (c4, armour)], 0.3)


# ================================================================== S06 apart
def p30_s06(an, c, t):
    """The two horses stand with their heads hanging, the riders slumped: 'Horses and riders could fight no more.' --
    Rostam close, panting, then Sohrab close, dust drifting: 'Sweat and dust covered them, and their tongues were dry with
    thirst.' -- far away on the wide field, the two stand apart, small under the sky (verse: 'They stood apart: the
    father full of pain, the son full of sorrow.')"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c1b = L[1][0] + 2.3
    c2 = L[2][0] - 2.2
    w = WARM["S06"]

    def spent():
        Rt = (220, 1040, 0.84, 1, rakhsh(pr(t, 0.0, kind="oxmace", hand=(120, -280), ang=80, bent=26, lean=8, head=8, pant=1.0), t,
                                         **{k: v for k, v in tired(t, 1.0).items() if k != "gait"}))
        St = (870, 1040, 0.8, -1, colt(ps(t, 0.0, kind="mace", hand=(120, -280), ang=80, bent=-30, lean=8, head=8, pant=1.0), t,
                                       **{k: v for k, v in tired(t, 1.0, 1.3).items() if k != "gait"}))
        two30(an, c, t, lt, c1 + 0.4, "f306", Rt, St, w, 0.04, (540, 660))
        air_dust(c, t, 1000, w, 4, 60)
        vig(an, c, 150)

    def him():
        lt2 = lt - c1
        rp = pr(t, 0.0, head=10, kind="oxmace", hand=(120, -280), ang=80, bent=26, lean=6, pant=1.2)
        close29(an, c, t, lt2, c1b - c1 + 0.4, "c306", "rostam", rp, zk=0.06, warm=w, hp=tired(t, 0.8),
                after=lambda c_, cam_: air_dust(c_, t, 1100, w, 5, 80))

    def son():
        lt3 = lt - c1b
        rp = ps(t, 0.0, head=10, kind="mace", hand=(120, -280), ang=80, bent=-30, lean=6, pant=1.2)
        close29(an, c, t, lt3, c2 - c1b + 0.4, "c306b", "sohrab", rp, zk=0.06, warm=w, hp=tired(t, 0.8, 1.0),
                after=lambda c_, cam_: air_dust(c_, t, 1100, w, 5, 80))

    def far():
        lt4 = lt - c2
        focus = (540, 760)
        zoom = 1.0 + 0.04 * ease(lt4 / (dur - c2))
        cam = Cam(c, focus, zoom)
        field29(an, c, t, cam, "f306b", 812, MID, w)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 230, 878, 0.27, 1, rakhsh(pr(t, 0.0, head=8, lean=6, kind="oxmace", hand=(120, -280), ang=80, bent=26), t,
                                                     **{k: v for k, v in tired(t, 1.0).items() if k != "gait"}), t)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 860, 878, 0.26, -1, colt(ps(t, 0.0, head=8, lean=6, kind="mace", hand=(120, -280), ang=80, bent=-30), t,
                                                   **{k: v for k, v in tired(t, 1.0, 1.3).items() if k != "gait"}), t)
        an.figures(c, fr, GOLDR, (0, 400, 1080, 1000), alpha=180)
        an.figures(c, fs, COLT, (0, 400, 1080, 1000), alpha=200)
        vig(an, c, 140)

    cuts(c, lt, [(0.0, spent), (c1, him), (c1b, son), (c2, far)], 0.4)


# ================================================================== S07 every beast knows its young
def p30_s07(an, c, t):
    """The great sky over the field, the two tiny riders far apart: 'O world, how strange are your ways!' -- Rostam
    close, then Sohrab close, each looking at the other: 'In neither of them did love stir. Wisdom was far away.' -- a
    fish and her young in the bright water, then a wild ass and her foal on the plain (verse: 'Every beast knows its own
    young: the fish in the sea, the wild ass on the plain.') -- the two riders apart again, far away (verse: 'But man,
    blinded by toil and greed, cannot tell his enemy from his own son.')"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c1b = L[1][0] + 2.5
    c2 = L[2][0] - 2.2
    c2b = L[2][0] + 3.4
    c3 = L[3][0] - 2.2
    w = WARM["S07"]

    def sky():
        u = ease(clamp(lt / (c1 + 0.4)))
        focus = (540, 900)
        zoom = 1.08 - 0.08 * u
        cam = Cam(c, focus, zoom)
        field29(an, c, t, cam, "f307", 960, MID, w)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 330, 1000, 0.2, 1, rakhsh(pr(t, 0.0, head=8, lean=6, kind="oxmace", hand=(120, -280), ang=80, bent=26), t,
                                                     **{k: v for k, v in tired(t, 1.0).items() if k != "gait"}), t)
                horse(cc, 760, 1000, 0.19, -1, colt(ps(t, 0.0, head=8, lean=6, kind="mace", hand=(120, -280), ang=80, bent=-30), t,
                                                    **{k: v for k, v in tired(t, 1.0, 1.3).items() if k != "gait"}), t)
        an.figures(c, figs, GOLDR, (0, 500, 1080, 1200), alpha=170)
        S.birds(c, t, get(an, "bd307b", lambda: [(random.Random(k).uniform(0, 1400), random.Random(k + 5).uniform(380, 560),
                                                    -30, random.Random(k + 2).uniform(6, 10), k) for k in range(6)]), (40, 30, 50))
        vig(an, c, 140)

    def him():
        lt2 = lt - c1
        close29(an, c, t, lt2, c1b - c1 + 0.4, "c307", "rostam", pr(t, 0.0, head=2, kind="oxmace", hand=(120, -290), ang=60, bent=26, pant=0.5),
                zk=0.06, warm=w, hp=tired(t, 0.5))

    def son():
        lt3 = lt - c1b
        close29(an, c, t, lt3, c2 - c1b + 0.4, "c307b", "sohrab", ps(t, 0.0, head=2, kind="mace", hand=(120, -290), ang=60, bent=-30, pant=0.5),
                zk=0.06, warm=w, hp=tired(t, 0.5, 1.0))

    def water():
        lt4 = lt - c2
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt4 / (c2b - c2 + 0.4))
        cam = Cam(c, focus, zoom)
        R.sky29(c, MID, w, 720)
        with cam(0.2):
            S.sun(c, 820, 520, 60, (255, 246, 222), (255, 190, 120), 520, 150)
        with cam(0.4):
            S.ridge(c, get(an, "rg307w", lambda: S.make_ridge(-600, 1700, 700, 26, 307)), (150, 120, 130))
        with cam(1.0):
            S.water(c, 700, 960, t, (250, 222, 170), (196, 150, 120), (255, 240, 200), 307, 30)
            x = mix(760, 380, lt4 / (c2b - c2 + 0.4))
            fish(c, x, 820, 1.25, t, -1, 0.0, (30, 22, 30))
            for k in range(7):
                fx = x + 150 + k * 44 + 10 * math.sin(t * 2 + k)
                fy = 820 + 40 * math.sin(k * 1.7) + 6 * math.sin(t * 3 + k)
                fish(c, fx, fy, 0.3, t, -1, k * 0.9, (30, 22, 30))
            ground(c, 960, (90, 70, 60), (30, 20, 22))
        vig(an, c, 140)

    def onager():
        lt5 = lt - c2b
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt5 / (c3 - c2b + 0.4))
        cam = Cam(c, focus, zoom)
        field29(an, c, t, cam, "f307o", 820, MID, w, armies=0.0, fort_on=False)

        def figs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 650, 880, 0.5, -1, {"gait": "stand", "neck": 26 + 4 * math.sin(t * 0.8), "head": 12, "tail": 8 * math.sin(t * 1.3)}, t, "onager")
                horse(cc, 330, 884, 0.3, 1, {"gait": "stand", "neck": -8 + 5 * math.sin(t * 1.4), "head": -6 + 5 * math.sin(t * 2.2),
                                             "tail": 10 * math.sin(t * 2.0)}, t, "onager")
        an.figures(c, figs, (255, 196, 140), (0, 300, 1080, 1000), alpha=170)
        vig(an, c, 140)

    def man():
        lt6 = lt - c3
        focus = (540, 760)
        zoom = 1.0 + 0.05 * ease(lt6 / (dur - c3))
        cam = Cam(c, focus, zoom)
        field29(an, c, t, cam, "f307m", 812, MID, w + 0.04)
        look = sstep(1.0, 2.2, lt6)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 250, 878, 0.27, 1, rakhsh(pr(t, 0.0, head=8 - 8 * look, lean=6, kind="oxmace", hand=(120, -280), ang=80, bent=26), t,
                                                     **{k: v for k, v in tired(t, 0.7).items() if k != "gait"}), t)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 840, 878, 0.26, -1, colt(ps(t, 0.0, head=8 - 8 * look, lean=6, kind="mace", hand=(120, -280), ang=80, bent=-30), t,
                                                   **{k: v for k, v in tired(t, 0.7, 1.3).items() if k != "gait"}), t)
        an.figures(c, fr, GOLDR, (0, 400, 1080, 1000), alpha=180)
        an.figures(c, fs, COLT, (0, 400, 1080, 1000), alpha=200)
        vig(an, c, 140)

    cuts(c, lt, [(0.0, sky), (c1, him), (c1b, son), (c2, water), (c2b, onager), (c3, man)], 0.4)


# ================================================================== S08 + END the bows
def p30_s08(an, c, t):
    """Rostam close, panting, a pale vision of the White Demon he once killed rising behind him: 'I have fought the White
    Demon himself...' -- '...but I have never seen a fight like this.' -- his head sinks: 'Today, for the first time, my
    courage fails me.' -- 'Just a boy, with no name in the world... and both armies are watching.' -- Sohrab close:
    'Who are you, old man? Why does my heart say that you lied to me?' -- the two: 'When they had rested a little...'
    -- each takes his bow, sets an arrow to the string and draws: '...each of them reached for his bow.' (END)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(7)]
    c1 = L[3][0] - 0.3
    c2 = L[4][0] - 0.3
    c3 = L[5][0] - 0.3
    w = WARM["S08"]

    def demon():
        vis = sstep(0.4, 1.8, lt) * (1 - sstep(L[2][0] - 0.2, L[2][0] + 0.8, lt))
        sink = sstep(L[2][0], L[2][0] + 1.0, lt)

        def before(c_, cam_):
            V.vision(c_, cam_, vis, lambda cc: person(cc, 820, 1520, 2.0, -1, {"hand_kind": "club", "hand": (110, -420), "mace": -20,
                                                                                "rhand": (-30, -300), "head": -4, "jaw": 4, "wind": 0.6},
                                                       t, "div"), (236, 240, 255), 0.3, 4.0)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=2 + 9 * sink, kind="oxmace", hand=(120, -300), ang=70, bent=26, pant=1.0 - 0.4 * sink)
        close29(an, c, t, lt, c1 + 0.4, "c308", "rostam", rp, zk=0.08, warm=w, hp=tired(t, 0.5), before=before)

    def watched():
        lt2 = lt - c1
        turn = sstep(0.4, 1.4, lt2)
        rp = pr(t, jaw(an, "ROSTAM", t, 7), head=4 - 6 * turn, kind="oxmace", hand=(120, -300), ang=70, bent=26, pant=0.5)
        close29(an, c, t, lt2, c2 - c1 + 0.4, "c308b", "rostam", rp, x=330, s=1.05, y=1360, zk=0.05, warm=w, hp=tired(t, 0.4))

    def doubt():
        lt3 = lt - c2
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=3, kind="mace", hand=(120, -300), ang=70, bent=-30, pant=0.4)
        close29(an, c, t, lt3, c3 - c2 + 0.4, "c308c", "sohrab", rp, zk=0.07, warm=w, hp=tired(t, 0.4, 1.0))

    def bows():
        lt4 = lt - c3
        take = sstep(L[6][0] - c3, L[6][0] - c3 + 0.8, lt4)
        raise_ = sstep(L[6][0] - c3 + 1.0, L[6][0] - c3 + 2.0, lt4)
        draw_ = sstep(L[6][0] - c3 + 2.4, L[6][0] - c3 + 3.4, lt4)
        if take < 0.5:
            rpR = pr(t, 0.0, head=4, kind="oxmace", hand=(120, -300), ang=70, bent=26, pant=0.4)
            rpS = ps(t, 0.0, head=4, kind="mace", hand=(120, -300), ang=70, bent=-30, pant=0.4)
        else:
            rpR = dict(Q17.p_bow(t, raise_, draw_), bow=0.0)
            rpS = dict(Q17.p_bow(t, raise_, draw_), bow=0.0)
        Rt = (250, 1040, 0.84, 1, rakhsh(rpR, t))
        St = (830, 1040, 0.8, -1, colt(rpS, t))
        on = take >= 0.5
        two30(an, c, t, lt4, dur - c3, "f308", Rt, St, w, 0.07, (540, 660),
              er=(lambda cc: bow_string(cc, "r:", draw_, raise_ > 0.5)) if on else None,
              es=(lambda cc: bow_string(cc, "s:", draw_, raise_ > 0.5)) if on else None)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, demon), (c1, watched), (c2, doubt), (c3, bows)], 0.4)


P30 = {"S01": p30_s01, "TITLE": p30_s01, "S02": p30_s02, "S03": p30_s03, "S04": p30_s04, "S05": p30_s05, "S06": p30_s06,
       "S07": p30_s07, "S08": p30_s08, "END": p30_s08}
SHIFT30 = {}

register(P30, SHIFT30)
