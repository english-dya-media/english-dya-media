"""Part 34 (The Wrestling; row 17 of OUTLINE.md, second half): every shot as a shadow-play scene.

Importing this module imports p33_scenes (and through it parts 15-32's helpers) and registers part 34's shots.
New here, to reuse: pinned34() (Rostam flat on his back on the bright ground, Sohrab kneeling on his chest with a dagger,
each with his own rim; drawn small and low for a verse card with ground=), lift_poses() (Sohrab straightening with
Rostam lifted by the belt in his hands: lift 0..1 raises him, throw 0..1 swings him down onto his back), onagers()
(a running herd of wild asses: the game Sohrab hunts), stream() (a running stream on the plain, reeds on its bank, the two
camps far off). The light runs from morning to late afternoon (MOOD, WARM). Line timings come from p34/audio/timeline.json.
"""
import math, random
import skia
import anim
from anim import C, mix, mixc, clamp, ease, sstep, Cam, Pen, ANCH, rope, spath, ppath, paint, fillp, W, H
from puppets import person, horse
import sets as S
import p13_scenes as P13
import p16_scenes as P16
import p17_scenes as Q17
import p25_scenes as Y
import p29_scenes as R
import p30_scenes as R30
import p33_scenes as Q
from ep01_scenes import loc, jaw, get, vig, tag, A, INK, ground, reed_list, tufts_list
from p05_scenes import register
from p07_scenes import LN
from p11_scenes import COLT
from p13_scenes import cuts, HOOMAN
from p09_scenes import bow_string

GOLDR = R.GOLDR
rakhsh, colt = R.rakhsh, Q17.colt
pr, ps = R30.pr, R30.ps
P = "p34"
MOOD = {"S01": 0.62, "S02": 0.6, "S03": 0.66, "S04": 0.74, "S05": 0.78, "S06": 0.84, "S07": 0.85, "S08": 0.85}
WARM = {"S01": 0.0, "S02": 0.0, "S03": 0.0, "S04": 0.0, "S05": 0.0, "S06": 0.05, "S07": 0.3, "S08": 0.42}
HOOMAN_RIM = (255, 206, 150)
HORSES = ((760, 1000), (1050, 1000), (905, 1004), 0.34)      # the two tied horses and the rock, behind at the right


def field34(an, c, t, cam, key, gy=880, mood=0.6, warm=0.0, armies=1.0):
    R.field29(an, c, t, cam, key, gy, mood, warm, armies)


# ------------------------------------------------------------------ the pin
HX, HS = 790, 0.92          # Rostam on his back: feet at HX, head toward the left (face 1)
SX, SS = 520, 0.9           # Sohrab kneeling on his chest, facing his head (face -1)


def pinned34(an, c, t, PS, PR, zoom, focus=(540, 700), key="f34p", mood=0.7, warm=0.0, gy=900, ground_y=None, sx=SX,
             after=None, extra_r=None, horses=True):
    """Rostam flat on the bright ground (gold rim), Sohrab kneeling on his chest (rose rim): PS / PR their poses
    (P16.sohrab_knee / P16.hojir_down). ground_y puts the two lower (for a verse card); PS None leaves Sohrab out."""
    yb = gy if ground_y is None else ground_y
    cam = Cam(c, focus, zoom)
    field34(an, c, t, cam, key, 880, mood, warm)
    if horses:
        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, (HORSES[0][0] - 60, 892), (HORSES[1][0] - 100, 892), (HORSES[2][0] - 80, 895), 0.22)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), (0, 0, 1080, 1700), alpha=140, anchors=True)

    def fr(cc):
        with Cam(cc, focus, zoom)(1.0):
            tag("r:")
            person(cc, HX, yb, HS, 1, PR, t, "rostam")
            tag("")
        if extra_r:
            extra_r(cc)
    an.figures(c, fr, GOLDR, (0, 0, 1080, 1700), alpha=185, anchors=True)
    if PS is not None:
        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("s:")
                person(cc, sx, yb - 40, SS, -1, PS, t, "sohrab")
                tag("")
        an.figures(c, fs, COLT, (0, 0, 1080, 1700), alpha=200, anchors=True)
    if after:
        after(c, cam)
    vig(an, c, 150)
    return cam


def knee(t, raise_=1.0, lean=0.0, jw=0.0, dagger=True, look=0.0):
    P_ = P16.sohrab_knee(t, raise_, lean, jw, dagger, look)
    P_["stance"] = (30, 26)
    return P_


def down(t, beg=0.0, lift=0.0, jw=0.0, turn=0.0, claw=0.0):
    """Rostam on his back: beg raises his hands, lift his head; claw digs the front hand into the dust."""
    P_ = P16.hojir_down(t, beg, lift, jw, turn)
    if claw > 0:
        P_["hand"] = (mix(P_["hand"][0], 150, claw), mix(P_["hand"][1], -230 + 30 * math.sin(t * 3.0), claw))
        P_["hand_kind"] = "fist"
    return P_


def glint(c, p, t, a=1.0):
    """A cold gleam on a blade."""
    if p is None or a <= 0.01:
        return
    S.glow(c, p[0], p[1], 90, (230, 240, 255), 200 * a)
    k = 18 + 8 * math.sin(t * 9)
    pt = paint(C(255, 255, 255, int(230 * a)))
    c.drawPath(ppath([(p[0] - k, p[1]), (p[0], p[1] - 3), (p[0] + k, p[1]), (p[0], p[1] + 3)]), pt)
    c.drawPath(ppath([(p[0], p[1] - k), (p[0] + 3, p[1]), (p[0], p[1] + k), (p[0] - 3, p[1])]), pt)


# ------------------------------------------------------------------ the lift and the throw
def lift_poses(t, X, Y_, s, lift=0.0, throw=0.0, js=0.0):
    """Sohrab (facing left) straightening with Rostam lifted by the belt: returns (PS, xs, ang, drop) where Rostam's
    belt goes to Sohrab's hand anchor turned by ang degrees and lowered by drop px (screen) as he is thrown."""
    xs = X + 150 * s
    lean = mix(26, -12, ease(lift)) + mix(0, 34, ease(throw))
    hand = Q.R31.unlean((mix(150, 120, lift) - 40 * throw, mix(-300, -400, ease(lift)) + 160 * ease(throw)), lean)
    PS = {"hand": hand, "hand_kind": "fist", "rhand": (hand[0] - 20, hand[1] + 20), "rhand_kind": "fist", "lean": lean,
          "jaw": js, "head": mix(-6, -12, lift) + 14 * throw, "stance": (96, 86), "wind": 0.9}
    ang = mix(0, -40, ease(lift)) + mix(0, -50, ease(throw))
    return PS, xs, ang


# ------------------------------------------------------------------ the hunt, the stream
def onagers(cc, t, lt, x0, y, s, face=1, speed=230.0, n=5, seed=3):
    """A herd of wild asses running toward `face`."""
    rnd = random.Random(seed)
    for i in range(n):
        dx, dy, sc, ph = rnd.uniform(0, 420), rnd.uniform(-30, 20), rnd.uniform(0.85, 1.1), rnd.uniform(0, 1)
        horse(cc, x0 + face * (dx + speed * lt), y + dy, s * sc, face, {"gait": "gallop", "phase": t * 2.3 + ph}, t, "onager")


def stream(an, c, t, cam, key, mood=0.85, warm=0.4, gy=860):
    """A running stream across the plain: the sky and the far ridges of the field, the bright water with its glints,
    the dark bank and reeds in front."""
    R.sky29(c, mood, warm, gy + 40)
    with cam(0.1):
        S.sun(c, 860, gy - mix(440, 260, warm), mix(58, 70, warm), (255, 246, 222), mixc((255, 214, 150), (255, 166, 100), warm),
              560, 150)
    rg = get(an, key + "rg", lambda: (S.make_ridge(-600, 1700, gy - 110, 50, 341, 8, 4, 0.4), S.make_ridge(-600, 1700, gy - 56, 16, 342)))
    with cam(0.25):
        S.ridge(c, rg[0], mixc((134, 140, 164), (150, 104, 118), warm))
    with cam(0.45):
        S.ridge(c, rg[1], mixc((176, 150, 124), (184, 128, 108), warm))
    with cam(0.8):
        ground(c, gy, mixc((226, 192, 140), (236, 170, 110), warm), (98, 68, 48))
        S.water(c, gy + 40, gy + 150, t, mixc((236, 232, 214), (252, 214, 160), warm), mixc((170, 176, 180), (200, 150, 110), warm))
        ground(c, gy + 150, mixc((70, 56, 44), (80, 50, 40), warm), (20, 12, 10))
    with cam(1.0):
        S.reeds(c, get(an, key + "rd", lambda: reed_list(343, 34, 700, 1300, gy + 170, 140, 280)), t, INK, 0.3)
        S.tufts(c, get(an, key + "tf", lambda: tufts_list(344, 30, -300, 1300, gy + 168, 10, 26)), t, INK, 0.3)


# ================================================================== S01 + TITLE (hook)
def p34_s01(an, c, t):
    """Hook + title: Sohrab kneeling on Rostam's chest, the dagger high: 'Your time has come, old man!' -- Rostam lifts
    his head and an open hand: 'Wait! Hear me first!' (the title comes up over the two)."""
    lt = t - an.start["S01"]
    dur = an.end["TITLE"] - an.start["S01"]
    L = [LN(P, "S01", k) for k in range(2)]
    up = sstep(0.0, 0.8, lt)
    beg = sstep(L[1][0] - 0.5, L[1][0] + 0.2, lt)
    PS = knee(t, mix(0.6, 1.0, up) - 0.1 * beg, lean=0.3 * up - 0.2 * beg, jw=jaw(an, "SOHRAB", t, 8), look=0.4)
    PR = down(t, beg=beg, lift=0.6 * beg, jw=jaw(an, "ROSTAM", t, 8), turn=0.5 * (1 - beg))

    def after(c_, cam_):
        glint(c_, A("s:tip"), t, sstep(0.4, 0.9, lt) * (0.6 + 0.4 * math.sin(t * 5)))
    pinned34(an, c, t, PS, PR, 1.24 + 0.06 * ease(lt / dur), focus=(560, 410), key="f341", mood=MOOD["S01"], after=after,
             horses=False)


# ================================================================== S02 the hold
def p34_s02(an, c, t):
    """The two locked on foot in the middle of the field, the horses tied to the rock behind them: 'On the second day,
    Sohrab asked for peace. Rostam refused.' -- closer, the hold sways: 'So father and son... wrestled on foot.' -- close
    on the two heads and arms, straining, dust: 'They locked together, and blood and sweat poured down their bodies.'"""
    lt, dur = loc(an, "S02", t)
    L = [LN(P, "S02", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    m = MOOD["S02"]

    def shot(X, Yg, s, zk, focus, zoom0, key, l, d, strain, horses=True):
        push = 0.45 * math.sin(l * 0.8 + 0.6) * strain
        Rt, St = Q.grip_poses(t, X, Yg, s, push, strain)
        Q.foot_two(an, c, t, l, d, key, Q.wrestlers(Rt, St), m, zk=zk, focus=focus, zoom0=zoom0,
                   horses=HORSES if horses else None)
        if strain > 0.05:
            for j in range(3):
                S.dust(c, focus[0] + (X - 140 * s + 140 * s * j - focus[0]) * (1 + zoom0), Yg + 10, 70 * s, t, (236, 204, 160),
                       80 * strain, j + 90)

    def wide():
        shot(470, 1210, 0.95, 0.05, (540, 900), 0.0, "f342", lt, c1 + 0.4, 0.5)

    def closer():
        shot(500, 1400, 1.3, 0.05, (520, 820), 0.0, "f342b", lt - c1, c2 - c1 + 0.4, 0.9, horses=False)

    def heads():
        lt3 = lt - c2
        shot(540, 1900, 2.1, 0.06, (540, 760), 0.0, "f342c", lt3, dur - c2, 1.0, horses=False)
        if lt3 > 0.5:
            rnd = random.Random(int(lt3 * 3))
            for k in range(6):
                u = (lt3 * 0.9 + k / 6) % 1.0
                x = 420 + 240 * ((k * 37) % 7) / 7
                y = 760 + 300 * u
                c.drawCircle(x, y, 3.2, paint(C(255, 236, 210, int(160 * (1 - u)))))

    cuts(c, lt, [(0.0, wide), (c1, closer), (c2, heads)], 0.35)


# ================================================================== S03 the throw
def p34_s03(an, c, t):
    """Close on the hold: Sohrab: 'You are strong, old man... but not strong enough!' (he pushes Rostam back) -- Rostam:
    'We will see, boy!' (he pushes back) -- wide, the sun climbing: 'For a long time, neither could move the other.' --
    low under the verse card: Sohrab heaves Rostam off the ground by the belt and throws him down on his back ('Then
    Sohrab struck like a raging elephant...')."""
    lt, dur = loc(an, "S03", t)
    L = [LN(P, "S03", k) for k in range(4)]
    c1 = L[1][0] - 0.25
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 2.3
    m = MOOD["S03"]

    def taunt():
        push = -0.5 * sstep(0.3, 1.2, lt)
        Rt, St = Q.grip_poses(t, 540, 1900, 2.1, push, 0.8, js=jaw(an, "SOHRAB", t, 8))
        Q.foot_two(an, c, t, lt, c1 + 0.4, "f343", Q.wrestlers(Rt, St), m, zk=0.05, focus=(540, 760))

    def answer():
        l = lt - c1
        push = mix(-0.5, 0.35, sstep(0.0, 1.0, l))
        Rt, St = Q.grip_poses(t, 540, 1900, 2.1, push, 1.0, jr=jaw(an, "ROSTAM", t, 8))
        Q.foot_two(an, c, t, l, c2 - c1 + 0.4, "f343b", Q.wrestlers(Rt, St), m, zk=0.05, focus=(540, 760))

    def long():
        l = lt - c2
        d = c3 - c2 + 0.4
        push = 0.4 * math.sin(l * 1.6)
        Rt, St = Q.grip_poses(t, 470, 1210, 0.95, push, 0.8)
        Q.foot_two(an, c, t, l, d, "f343c", Q.wrestlers(Rt, St), mix(m, m + 0.12, l / d), zk=0.04, focus=(540, 900),
                   horses=HORSES)

    def throw_():
        l = lt - c3
        d = dur - c3
        sp = L[3][0] - c3                        # the line starts ('Then Sohrab struck...')
        lift = sstep(sp + 1.0, sp + 2.7, l)
        thr = sstep(sp + 3.7, sp + 4.4, l)
        landed = l >= sp + 4.4
        X, Yg, s = 470, 1195, 0.72
        focus, zoom = (540, 980), 1.0 + 0.03 * ease(l / d)
        mm = m + 0.12
        cam = Cam(c, focus, zoom)
        field34(an, c, t, cam, "f343d", 880, mm)

        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                Q.tied(cc, t, (HORSES[0][0], 1000), (HORSES[1][0], 1000), (HORSES[2][0], 1004), 0.3)
        an.figures(c, fh, mixc(GOLDR, COLT, 0.5), (0, 0, 1080, 1700), alpha=140, anchors=True)
        if lift <= 0.001:
            Rt, St = Q.grip_poses(t, X, Yg, s, 0.3 * math.sin(l * 2.0), 0.9)
            people = Q.wrestlers(Rt, St)
            for (x, y, s_, face, P_, look, nm, rim) in people:
                def fp(cc, x=x, y=y, s_=s_, face=face, P_=P_, look=look, nm=nm):
                    with Cam(cc, focus, zoom)(1.0):
                        person(cc, x, y, s_, face, P_, t, look)
                an.figures(c, fp, rim, (0, 0, 1080, 1700), alpha=185)
        else:
            PS, xs, ang = lift_poses(t, X, Yg, s, lift, thr)
            # Sohrab's anchors first (Rostam hangs from his hands)
            ANCH.clear()
            Pen.mode = "anchor"
            with Cam(c, focus, zoom)(1.0):
                tag("s:")
                person(c, xs, Yg, s, -1, PS, t, "sohrab")
                tag("")
            Pen.mode = "fill"
            hnd = A("s:hand")
            zs = s * zoom
            gyp = focus[1] + (Yg - focus[1]) * zoom
            fx = focus[0] + (xs - 250 * s - focus[0]) * zoom          # where his feet land (screen)

            def fr(cc):
                if landed:
                    with Cam(cc, focus, zoom)(1.0):
                        person(cc, xs - 250 * s, Yg, s, 1, down(t, 0.0, 0.0, 0.0, 0.3), t, "rostam")
                elif hnd:
                    PR = {"hand": (100, -420), "hand_kind": "open", "rhand": (-60, -440), "rhand_kind": "open",
                          "head": -10, "stance": (40, 60), "wind": 1.0}
                    hx = mix(hnd[0], fx - 262 * zs, ease(thr))
                    hy = mix(hnd[1], gyp - 60 * zs, ease(thr) ** 1.6)
                    P13.held(cc, hx, hy, zs, ang, 1, PR, t, "rostam")
            an.figures(c, fr, GOLDR, (0, 0, 1080, 1700), alpha=185)

            def fs(cc):
                with Cam(cc, focus, zoom)(1.0):
                    person(cc, xs, Yg, s, -1, PS, t, "sohrab")
            an.figures(c, fs, COLT, (0, 0, 1080, 1700), alpha=200)
            if l > sp + 4.3:
                P16.dust_puff(c, fx - 220 * zs, gyp - 30, t, sp + 4.4, l, 1.6)
                P16.dust_puff(c, fx - 60 * zs, gyp - 20, t, sp + 4.5, l, 1.2)
        sh = 8 * math.exp(-max(0.0, l - sp - 4.4) * 8) * (l > sp + 4.4)
        if sh > 0.2:
            c.translate(sh * math.sin(l * 70), 0)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, taunt), (c1, answer), (c2, long), (c3, throw_)], 0.3)


# ================================================================== S04 on his chest
def p34_s04(an, c, t):
    """Sohrab springs onto Rostam's chest: 'Like a lion on its prey, he sat on Rostam's chest.' -- close on Rostam's head
    and hand in the dust: 'Rostam's hands and face were full of dust.' -- the two: Sohrab draws his dagger and lifts it,
    a cold gleam: 'Sohrab drew a shining dagger...' / 'Your time has come, old man!'"""
    lt, dur = loc(an, "S04", t)
    L = [LN(P, "S04", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    m = MOOD["S04"]

    def pounce():
        u = sstep(0.2, 0.9, lt)
        PR = down(t, 0.0, 0.2 * (1 - u), 0.0, 0.3)
        PS = knee(t, 0.0, lean=0.4, dagger=False, look=0.6)
        sx = mix(700, SX, ease(u))

        def after(c_, cam_):
            P16.dust_puff(c_, 520, 900, t, 0.9, lt, 1.4)
        pinned34(an, c, t, PS, PR, 1.06 + 0.04 * ease(lt / (c1 + 0.4)), focus=(540, 560), key="f344", mood=m, sx=sx,
                 after=after)

    def dust():
        l = lt - c1
        PR = down(t, 0.0, 0.15 + 0.1 * math.sin(t * 1.3), 0.0, 0.4, claw=sstep(0.3, 1.0, l))
        PS = knee(t, 0.0, lean=0.4, dagger=False, look=0.6)

        def after(c_, cam_):
            for k in range(3):
                S.dust(c_, 300 + 150 * k, 600, 100, t, (230, 200, 160), 130, k + 120)
        pinned34(an, c, t, PS, PR, 2.4 + 0.08 * ease(l / (c2 - c1 + 0.4)), focus=(250, 1060), key="f344b", mood=m, after=after,
                 horses=False)

    def blade():
        l = lt - c2
        up = sstep(0.3, 1.6, l)
        PS = knee(t, up, lean=0.3 * up, jw=jaw(an, "SOHRAB", t, 8), dagger=l > 0.2, look=0.5)
        PR = down(t, 0.0, 0.2, 0.0, 0.4)

        def after(c_, cam_):
            glint(c_, A("s:tip"), t, sstep(1.0, 1.6, l) * (0.6 + 0.4 * math.sin(t * 5)))
        pinned34(an, c, t, PS, PR, 1.2 + 0.06 * ease(l / (dur - c2)), focus=(560, 420), key="f344c", mood=m, after=after)

    cuts(c, lt, [(0.0, pounce), (c1, dust), (c2, blade)], 0.3)


# ================================================================== S05 the trick
def p34_s05(an, c, t):
    """Close on Rostam on his back, his head up, an open hand raised: 'Wait! O lion-hunting hero, hear me first.' /
    'Our custom is different from yours.' -- the two, low under the verse card: '...he does not cut off his head... even
    in anger.' -- Sohrab close, the dagger still high, his head tilting as he listens: 'Only if he throws him a second
    time may he kill him...' -- the two: 'It was only a trick, to escape from the dragon's claws.'"""
    lt, dur = loc(an, "S05", t)
    L = [LN(P, "S05", k) for k in range(5)]
    c1 = L[2][0] - 2.3
    c2 = L[3][0] - 0.3
    c3 = L[4][0] - 0.3
    m = MOOD["S05"]

    def wait():
        beg = sstep(0.0, 0.6, lt)
        PR = down(t, beg=beg, lift=0.7 * beg, jw=jaw(an, "ROSTAM", t, 8), turn=0.4)
        PS = knee(t, 0.7, lean=0.3, look=0.7)
        pinned34(an, c, t, PS, PR, 1.5 + 0.05 * ease(lt / (c1 + 0.4)), focus=(420, 700), key="f345", mood=m, horses=False)

    def verse():
        l = lt - c1
        PR = down(t, beg=0.8, lift=0.6, jw=jaw(an, "ROSTAM", t, 8), turn=0.4)
        PS = knee(t, 0.95, lean=0.1, look=0.6 + 0.2 * math.sin(t * 0.7))
        pinned34(an, c, t, PS, PR, 0.82, focus=(540, 960), key="f345b", mood=m, ground_y=1150)

    def listen():
        l = lt - c2
        tilt = sstep(0.8, 2.0, l)
        PS = knee(t, 1.0 - 0.15 * tilt, lean=0.1, look=0.3 - 0.5 * tilt)
        PS["head"] = PS["head"] - 8 * tilt
        PR = down(t, beg=0.6, lift=0.5, jw=jaw(an, "ROSTAM", t, 8), turn=0.4)
        pinned34(an, c, t, PS, PR, 1.6 + 0.06 * ease(l / (c3 - c2 + 0.4)), focus=(520, 360), key="f345c", mood=m, horses=False)

    def trick():
        l = lt - c3
        PS = knee(t, 0.85, lean=0.0, look=-0.2)
        PS["head"] = PS["head"] - 8
        PR = down(t, beg=0.4, lift=0.4, turn=0.4)
        pinned34(an, c, t, PS, PR, 1.08 + 0.05 * ease(l / (dur - c3)), focus=(540, 520), key="f345d", mood=m)

    cuts(c, lt, [(0.0, wait), (c1, verse), (c2, listen), (c3, trick)], 0.3)


# ================================================================== S06 he lets him go
def p34_s06(an, c, t):
    """Sohrab close on Rostam's chest, the dagger coming down slowly: 'Out of courage, out of fate... the young hero
    believed him.' -- he stands, the dagger lowered: 'Then rise, old man. I will throw you again.' -- wide: he walks off
    to the right across the plain, Rostam left lying, a herd of wild asses far off: '...like a lion passing by a deer.' --
    Sohrab on his colt galloping after the herd: 'He went hunting... and forgot his enemy.'"""
    lt, dur = loc(an, "S06", t)
    L = [LN(P, "S06", k) for k in range(4)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[3][0] - 0.3
    m = MOOD["S06"]
    w = WARM["S06"]

    def lower():
        dn = sstep(1.0, c1 - 0.3, lt)
        PS = knee(t, mix(1.0, 0.25, dn), lean=0.0, look=mix(0.5, 0.2, dn))
        PR = down(t, beg=0.3, lift=0.3, turn=0.4)
        pinned34(an, c, t, PS, PR, 1.5 + 0.06 * ease(lt / (c1 + 0.4)), focus=(500, 360), key="f346", mood=m, horses=False)

    def rise():
        l = lt - c1
        u = sstep(0.0, 0.7, l)
        PR = down(t, beg=0.0, lift=0.35, turn=0.4)

        def kneeling():
            pinned34(an, c, t, knee(t, 0.25, look=0.2), PR, 1.15, focus=(560, 500), key="f346b", mood=m)

        def standing():
            PS = Q.p_foot(t, jaw(an, "SOHRAB", t, 8), 6, (110, -300), "dagger", stance=(56, 48), rhand=(-30, -262))
            PS["dagger"] = 150
            cam = Cam(c, (560, 500), 1.15)
            field34(an, c, t, cam, "f346b", 880, m)

            def fh(cc):
                with Cam(cc, (560, 500), 1.15)(1.0):
                    Q.tied(cc, t, (HORSES[0][0] - 60, 892), (HORSES[1][0] - 100, 892), (HORSES[2][0] - 80, 895), 0.22)
            an.figures(c, fh, mixc(GOLDR, COLT, 0.5), (0, 0, 1080, 1700), alpha=140, anchors=True)

            def fr(cc):
                with Cam(cc, (560, 500), 1.15)(1.0):
                    person(cc, HX, 900, HS, 1, PR, t, "rostam")
            an.figures(c, fr, GOLDR, (0, 0, 1080, 1700), alpha=185)

            def fs(cc):
                with Cam(cc, (560, 500), 1.15)(1.0):
                    person(cc, SX - 40, 900, 0.92, -1, PS, t, "sohrab")
            an.figures(c, fs, COLT, (0, 0, 1080, 1700), alpha=200)
            vig(an, c, 150)
        Y.xfade(c, u, kneeling, standing)

    def walk_off():
        l = lt - c2
        d = c3 - c2 + 0.4
        focus = (540, 820)
        zoom = 1.0 + 0.03 * ease(l / d)
        cam = Cam(c, focus, zoom)
        field34(an, c, t, cam, "f346c", 880, m, w)

        def fo(cc):
            with Cam(cc, focus, zoom)(1.0):
                onagers(cc, t, l, 560, 905, 0.2, 1, 40, 5, 7)
        an.figures(c, fo, (255, 214, 160), (0, 400, 1080, 1200), alpha=120)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, 400, 1080, 0.55, 1, down(t, 0.0, 0.35 * sstep(1.0, 2.5, l), 0.0, 0.4), t, "rostam")
        an.figures(c, fr, GOLDR, (0, 300, 1080, 1400), alpha=185)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, mix(480, 940, l / d), 1060, 0.55, 1, Q.p_foot(t, 0.0, 2, (100, -300), "fist", mode="walk",
                                                                    phase=l * 4.4, stride=20), t, "sohrab")
        an.figures(c, fs, COLT, (0, 300, 1080, 1400), alpha=200)
        vig(an, c, 150)

    def hunt():
        l = lt - c3
        d = dur - c3
        dr = sstep(0.8, 1.6, l)
        rp = dict(Q17.p_bow(t, 1.0, dr), bow=0.0, lean=6, wind=1.2)
        focus = (540, 760)
        zoom = 1.0 + 0.03 * ease(l / d)
        cam = Cam(c, focus, zoom)
        field34(an, c, t, cam, "f346d", 880, m, w)
        sx = mix(1160, 520, l / d)

        def fo(cc):
            with Cam(cc, focus, zoom)(1.0):
                onagers(cc, t, l, 660, 1040, 0.5, -1, 150, 3, 11)
        an.figures(c, fo, (255, 214, 160), (0, 300, 1080, 1500), alpha=150)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                tag("s:")
                horse(cc, sx, 1060, 0.72, -1, colt(rp, t, "gallop", t * 2.2), t)
                tag("")
            bow_string(cc, "s:", dr, True)
        an.figures(c, fs, COLT, (0, 0, 1080, 1700), alpha=200, anchors=True)
        with cam(1.0):
            Q17.trail(c, sx, 1050, l, t, 1.0, 1, 9)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, lower), (c1, rise), (c2, walk_off), (c3, hunt)], 0.35)


# ================================================================== S07 Hooman
def hooman_horse(rp, t, gait="stand", phase=0.0, **kw):
    P_ = {"gait": gait, "phase": phase, "saddle": True, "wind": 0.7, "rider": HOOMAN, "rider_pose": rp}
    if gait == "stand":
        P_.update(neck=8 + 5 * math.sin(t * 1.3), head=4 * math.sin(t * 1.0), tail=8 * math.sin(t * 1.2))
    P_.update(kw)
    return P_


def ph(t, jw=0.0, head=0.0, hand=(100, -320), kind="open", rhand=(40, -300), rkind="fist", lean=0.0):
    """Hooman in the saddle, his mace in the rear hand."""
    return {"hand": hand, "hand_kind": kind, "rhand": rhand, "rhand_kind": rkind, "jaw": jw, "lean": lean,
            "head": 2 + head + math.sin(t * 0.7), "wind": 0.8, "rprop": "mace", "mace": -10}


def hs_two(an, c, t, lt, dur, key, PH, PS_, mood, warm, zk=0.05, focus=(540, 690), y=1060, gy=880):
    """Hooman on his horse (left, facing right) and Sohrab on his colt (right, facing left) on the plain."""
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    cam = Cam(c, focus, zoom)
    field34(an, c, t, cam, key, gy, mood, warm)

    def fh(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, 230, y, 0.84, 1, hooman_horse(PH, t), t)
    an.figures(c, fh, HOOMAN_RIM, (0, 0, 1080, 1700), alpha=170)

    def fs(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, 870, y, 0.82, -1, colt(PS_, t), t)
    an.figures(c, fs, COLT, (0, 0, 1080, 1700), alpha=200)
    vig(an, c, 150)
    return cam


def hooman_close(an, c, t, lt, dur, key, PH, mood, warm, zk=0.06, y=1420, gait="stand", phase=0.0):
    zoom = 1.0 + zk * ease(lt / max(dur, 0.1))
    focus = (540, 620)
    cam = Cam(c, focus, zoom)
    field34(an, c, t, cam, key, 1100, mood, warm)

    def fh(cc):
        with Cam(cc, focus, zoom)(1.0):
            horse(cc, 380, y, 1.2, 1, hooman_horse(PH, t, gait, phase), t)
    an.figures(c, fh, HOOMAN_RIM, (0, 0, 1080, 1700), alpha=185)
    vig(an, c, 155)
    return cam


def p34_s07(an, c, t):
    """Afternoon: Hooman gallops up to Sohrab on the plain: 'Long after, Hooman came looking for him.' -- Hooman close:
    'Sohrab! What happened? Where is the old warrior?' -- Sohrab close, with a shrug: 'I threw him down. But he said...'
    / 'So I let him go.' -- Hooman close, his hands up: 'Alas, young man! Are you tired of life?' -- the two, low under
    the verse card: 'You had a lion in your trap... and you set him free!' -- Sohrab close, his head sinking: 'Now see
    what this will bring you in the next fight.'"""
    lt, dur = loc(an, "S07", t)
    L = [LN(P, "S07", k) for k in range(7)]
    c1 = L[1][0] - 0.3
    c2 = L[2][0] - 0.3
    c3 = L[4][0] - 0.3
    c4 = L[5][0] - 2.3
    c5 = L[6][0] - 0.3
    m, w = MOOD["S07"], WARM["S07"]

    def arrive():
        u = clamp(lt / (c1 + 0.4))
        focus = (540, 720)
        zoom = 1.0 + 0.03 * u
        cam = Cam(c, focus, zoom)
        field34(an, c, t, cam, "f347", 880, m, w)
        hx = mix(-120, 300, ease(u))

        def fh(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, hx, 1060, 0.7, 1, hooman_horse(ph(t, 0.0, -2, (110, -360), "open"), t, "gallop" if u < 0.9 else "stand",
                                                          t * 2.1), t)
        an.figures(c, fh, HOOMAN_RIM, (0, 200, 1080, 1400), alpha=170)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, 820, 1060, 0.68, -1, colt(ps(t, 0.0, head=4, kind="bow", hand=(90, -300), ang=60), t), t)
        an.figures(c, fs, COLT, (0, 200, 1080, 1400), alpha=200)
        with cam(1.0):
            if u < 0.95:
                Q17.trail(c, hx, 1050, lt, t, 1.0 - u, -1, 9)
        vig(an, c, 150)

    def ask():
        l = lt - c1
        k = sstep(0.1, 0.6, l)
        hooman_close(an, c, t, l, c2 - c1 + 0.4, "c347", ph(t, jaw(an, "HOOMAN", t, 8), -2, (mix(100, 160, k), mix(-320, -380, k))),
                     m, w)

    def tell():
        l = lt - c2
        shrug = sstep(L[3][0] - 0.2, L[3][0] + 0.3, lt) * (1 - sstep(L[3][1] + 0.2, L[3][1] + 0.8, lt))
        rp = ps(t, jaw(an, "SOHRAB", t, 8), head=-2 + 3 * shrug, kind="open", hand=(mix(90, 150, shrug), mix(-300, -340, shrug)),
                rhand=(mix(-20, 40, shrug), mix(-280, -340, shrug)), rhand_kind="open" if shrug > 0.3 else "fist")
        Q.close33(an, c, t, l, c3 - c2 + 0.4, "c347b", "sohrab", rp, m, warm=w)

    def alas():
        l = lt - c3
        up = sstep(0.1, 0.6, l)
        hooman_close(an, c, t, l, c4 - c3 + 0.4, "c347c",
                     ph(t, jaw(an, "HOOMAN", t, 8), -6 * up, (mix(100, 130, up), mix(-320, -520, up)), "open"), m, w)

    def verse():
        l = lt - c4
        PH = ph(t, jaw(an, "HOOMAN", t, 8), -2, (mix(110, 150, sstep(2.0, 2.6, l)), -360), "open")
        PS_ = ps(t, 0.0, head=6, kind="bow", hand=(90, -300), ang=60)
        hs_two(an, c, t, l, c5 - c4 + 0.4, "f347b", PH, PS_, m, w, zk=0.04, focus=(540, 860), y=1300, gy=980)

    def sink():
        l = lt - c5
        rp = ps(t, 0.0, head=mix(0, 12, sstep(0.3, 1.6, l)), kind="bow", hand=(90, -300), ang=60)
        Q.close33(an, c, t, l, dur - c5, "c347d", "sohrab", rp, m, warm=w, zk=0.08)

    cuts(c, lt, [(0.0, arrive), (c1, ask), (c2, tell), (c3, alas), (c4, verse), (c5, sink)], 0.3)


# ================================================================== S08 + END
def p34_s08(an, c, t):
    """Sohrab rides slowly back toward the camp of Turan in the late light, his head down: 'Sohrab said nothing. Angry
    and full of sorrow, he rode back to his camp.' -- by a running stream on the plain, Rostam walks on foot toward the
    water and stops on the bank: 'And Rostam, free from the young lion's claws, became like steel again.' / 'He walked to
    a running stream...' (END: he stands by the water)"""
    lt = t - an.start["S08"]
    dur = an.end["END"] - an.start["S08"]
    L = [LN(P, "S08", k) for k in range(3)]
    c1 = L[1][0] - 0.3
    m, w = MOOD["S08"], WARM["S08"]

    def back():
        u = clamp(lt / (c1 + 0.4))
        focus = (540, 760)
        zoom = 1.0 + 0.04 * u
        cam = Cam(c, focus, zoom)
        field34(an, c, t, cam, "f348", 880, m, w)
        rp = ps(t, 0.0, head=10, kind="bow", hand=(90, -300), ang=60, pant=0.2)

        def fs(cc):
            with Cam(cc, focus, zoom)(1.0):
                horse(cc, mix(380, 760, u), 1080, 0.7, 1, colt(rp, t, "walk", lt * 1.2), t)
        an.figures(c, fs, COLT, (0, 200, 1080, 1400), alpha=200)
        vig(an, c, 150)

    def water():
        l = lt - c1
        d = dur - c1
        walk = clamp(l / 6.5)
        focus = (540, 820)
        zoom = 1.0 + 0.06 * ease(l / d)
        cam = Cam(c, focus, zoom)
        stream(an, c, t, cam, "s348", m, w + 0.08 * (l / d))
        x = mix(-60, 470, ease(walk))
        PR = Q.p_foot(t, 0.0, mix(0, 8, sstep(6.0, 8.0, l)), (100, -300), "fist", stance=(52, 46), wind=0.7,
                      mode="walk" if walk < 1 else "stand", phase=l * 4.0, stride=18)

        def fr(cc):
            with Cam(cc, focus, zoom)(1.0):
                person(cc, x, 1010, 0.82, 1, PR, t, "rostam")
        an.figures(c, fr, GOLDR, (0, 0, 1080, 1500), alpha=185)
        vig(an, c, 150)

    cuts(c, lt, [(0.0, back), (c1, water)], 0.5)


P34 = {"S01": p34_s01, "TITLE": p34_s01, "S02": p34_s02, "S03": p34_s03, "S04": p34_s04, "S05": p34_s05, "S06": p34_s06,
       "S07": p34_s07, "S08": p34_s08, "END": p34_s08}
SHIFT34 = {}

register(P34, SHIFT34)
