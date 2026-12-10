"""Part 3 · Chehel Gis — timing, music and sound (Hasan Kachal).
Scene starts: s1 0 (hook: night under the great plane tree: Hasan holds up the glowing glass bottle, his face lit by it; two yellow eyes open in the
dark behind him: "Little brother… what's that in your hand?" — his grin freezes, a giant step: black), s2 6.2 (title: the div's castle at dusk, the
lit tower window), s3 10.8 (the tower: Hasan climbs the long stair while the div is out hunting (narration); the tower room: a girl with forty
braids by the barred window, crying softly; the door creaks, Hasan peeks in; she turns with her comb raised: "Who's there? Stay back!" "Don't be
afraid! I'm Hasan… Hasan Kachal."; "I'm Chehel Gis… the king's daughter. The div stole me from my father's garden… a year ago."; Hasan counts on
his fingers: "Forty Braids? Did you count them?" "Every morning." (a little smile); "Don't cry any more. I'll beat that div!" "No sword can hurt
him. Many heroes tried… and ran away!"; "His life isn't in his body… It's in a glass bottle!" (a glowing bottle appears in the air); "A glass
bottle? Where?" "Nobody knows… only the div."; an idea gleams on Hasan's head: "Then he'll tell you… if you ask him sweetly!" — a wink),
s4 59.8 (the sweet question: the cave at dusk, torches lit, the div sitting on the bearskin, Chehel Gis combing his wild mane (narration), Hasan's
eyes over the big jar; the comb snags, the div's eyes pop; "You're so big… and so strong!" "Mmm… yes. I am." (he purrs); "But I'm afraid. What
if someone finds your glass bottle?" "Ho ho! Nobody can find it!"; the div close, boasting: "It's in a little box… under the roots of the big
plane tree!" — a finger to his lips: "Shh! It's a secret."; Hasan behind the jar: "Not any more…"; the div takes his club: "Tonight I hunt in
the far mountains. I'll be back at sunrise!" and stomps out), s5 92.6 (the night: the castle under the moon: the div walks away into the forest;
Hasan runs out with a shovel to the plane tree (narration); he digs among the roots: "Dig, Hasan, dig! If Mother could see me now…"; CLUNK: "A
box!"; the lid opens, light pours out: the glass bottle with a swirling light: "The glass of life…"), s6 112.0 (the turn: BOOM, BOOM, the ground
shakes, leaves fall: "Oh no… he's back early!"; the div looms over him against the moon, eyes glowing: "Little brother… what's that in your
hand?"; Hasan close, the bottle trembling in his hands, a gulp), end card 123.8 (NEXT PART · The Glass of Life), end 129.0"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from hsfx import *
from p02_audio import sob, swish, drip

TOTAL = 129.0
S = {"s1": 0.0, "s2": 6.2, "s3": 10.8, "s4": 59.8, "s5": 92.6, "s6": 112.0}
END_CARD = 123.8
# s1 hook
EYES_H = 1.3                   # two eyes open in the dark behind Hasan
FREEZE_H = 2.4                 # his grin freezes; his eyes slide to the side
GULP_H = 5.05
BLACK_H = 5.6                  # a giant step: black
# s3 the tower
CLIMB = 10.8                   # the cave by day: Hasan climbs the stair (narration)
ROOM = 16.6                    # the tower room wide: she sobs by the window; the door creaks open, Hasan peeks in; she turns with the comb
DOOR_OPEN = 17.3
PEEK = 17.9
TURN_CG = 18.5
STEP_IN = 20.8
CG_CLOSE = 24.4                # her close-up: "I'm Chehel Gis…" "The div stole me…"
H_CLOSE = 31.6                 # Hasan close: "Forty Braids? Did you count them?" (counting on his fingers)
TWO = 35.4                     # the two-shot: "Every morning." / "I'll beat that div!" / "No sword can hurt him…"
FIST = 38.2
BOTTLE_TALK = 45.8             # her close-up: "His life isn't in his body… It's in a glass bottle!" (a glowing bottle appears in the air)
VISION = 48.0
WHERE = 50.4                   # Hasan close: "A glass bottle? Where?"
NOBODY = 52.8                  # her close-up: "Nobody knows… only the div."
IDEA = 55.4                    # Hasan close: the gleam of an idea: "Then he'll tell you… if you ask him sweetly!" — a wink
GLEAM = 55.6
WINK = 59.2
# s4 the sweet question
COMB_WIDE = 59.8               # the cave at dusk: the div on the bearskin, Chehel Gis combing his mane, Hasan's eyes over the jar
SNAG = 63.5                    # the comb snags: the div's eyes pop
PURR = 67.0
TWO_E = 69.6                   # the two closer: "But I'm afraid…" "Ho ho! Nobody can find it!"
LAUGH = 73.7
BOAST = 76.4                   # the div close: "It's in a little box… under the roots of the big plane tree!" "Shh! It's a secret."
SHH = 82.2
JAR = 84.6                     # Hasan behind the jar: "Not any more…"
GO = 86.8                      # the wide: the div gets up, takes his club: "Tonight I hunt in the far mountains…" and stomps out
STAND = 86.9
STOMP = 89.6
# s5 the night
CASTLE_N = 92.6                # the castle under the moon: the div walks away; Hasan runs to the plane tree with a shovel (narration)
RUN = 95.6
DIG_T = 99.4                   # the roots close: Hasan digs: "Dig, Hasan, dig!…"
DIG_EVERY = 0.92
CLUNK_SHOT = 104.4             # the shovel strikes wood: CLUNK; he pulls out a box: "A box!"
CLUNK = 104.75
LIFT_BOX = 105.3
OPEN = 107.4                   # the box: the lid opens, light pours out; Hasan lifts the glass: "The glass of life…"
LID = 108.0
LIFT_GLASS = 109.3
# s6 the turn
SHAKE = 112.0                  # Hasan with the glass; BOOM, BOOM: "Oh no… he's back early!"
BOOMS = (113.0, 113.8)
LOOM = 117.6                   # the div looming against the moon: "Little brother… what's that in your hand?"
GULP_END = 121.8               # Hasan close, the bottle trembling; a gulp (the end card comes on it)
GULP_T = 122.4


def comb_stroke(amp=0.03, seed=0, dur=0.7):
    """a big wooden comb drawn down through thick wiry hair: a soft scratchy rasp of many little clicks"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    rasp = bandpass(r.standard_normal(n).astype(np.float32), 1800, 6500) * np.sin(np.pi * t / dur) ** 1.5
    clicks = (r.random(n) < 0.004).astype(np.float32) * r.uniform(0.5, 1.0, n).astype(np.float32)
    clicks = bandpass(clicks, 2500, 8000) * 6
    return ((rasp * 0.7 + clicks * np.sin(np.pi * t / dur)) * amp).astype(np.float32)


def purr(dur=2.0, amp=0.06, seed=0, rate=24.0):
    """a huge contented purr: a low rumble pulsing about 24 times a second, swelling in and out with the breath"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    rum = lowpass(r.standard_normal(n).astype(np.float32), 180)
    puls = 0.55 + 0.45 * np.sin(2 * np.pi * rate * t)
    breath = np.sin(np.pi * ((t * 0.9) % 1.0)) ** 0.7
    e = np.minimum(1, t / 0.2) * np.minimum(1, (dur - t) / 0.3).clip(0, 1)
    return (rum * puls * breath * e * amp * 3).astype(np.float32)


def clunk(amp=0.22, seed=0):
    """a shovel striking a buried wooden box: a hollow knock with a dull ring"""
    r = np.random.default_rng(seed)
    n = int(0.6 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 180 * t) * np.exp(-t * 26) + 0.6 * np.sin(2 * np.pi * 410 * t) * np.exp(-t * 34)
    hit = bandpass(r.standard_normal(n).astype(np.float32), 600, 3000) * np.exp(-t * 60)
    ring = np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 14) * 0.12
    return ((body + hit * 0.8 + ring) * amp).astype(np.float32)


def lid_creak(amp=0.05, seed=0):
    """an old box lid swinging open on rusty hinges: a short rising squeak"""
    n = int(0.55 * SR); t = np.arange(n) / SR
    f = 700 + 500 * (t / 0.55) + 60 * np.sin(2 * np.pi * 23 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4
    return (lowpass(x.astype(np.float32), 3500) * np.sin(np.pi * t / 0.55) * amp).astype(np.float32)


def music(m):
    # S1 0-6.2: the hook: a soft glassy shimmer with the glow; a cold low pad when the eyes open; the div's figure under his line; BOOM into black
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 1.8, amp=0.03, a=0.4, r=0.8, bright=6), 0.0)
    place(m, drone(36.71, 4.4, amp=0.06, a=0.6, r=0.5), EYES_H)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 4.0, amp=0.035, a=0.8, r=0.4, bright=4), EYES_H)
    for deg, dt in DTHEME[:4]:
        place(m, pluck_fast(mahur(deg, -1), 1.2, amp=0.11), 1.8 + dt * 0.4, pan=-0.1)
    place(m, drum(dur=3.0, f0=36, amp=0.9, noise=0.5), BLACK_H)
    # S2 6.2-10.8: the title: Hasan's theme with a bouncy drum
    tar(m, HTHEME, 6.45, amp=0.2, step=0.42, low=True)
    daf_beat(m, 6.4, 10.6, beat=0.21, amp=0.1, seed=10)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 4.6, amp=0.035, a=0.3, r=1.2, bright=5), 6.2)
    # S3 10.8-59.8: the climb (light steps on the tar); the tower: a lonely ney for Chehel Gis, warm pads under the talk; a comic plink for the
    # counting; a cocky daf for "I'll beat that div!"; a sinking line for "ran away"; the glass bottle (a soft bell chord); the idea (a rising run)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (7, 2.0), (5, 2.5), (7, 3.0), (9, 3.5)], CLIMB + 0.6, amp=0.07, step=0.55)
    place(m, pad([mahur(0), mahur(4)], 5.0, amp=0.02, a=1.0, r=1.0, bright=4), CLIMB + 0.4)
    ney(m, [(0, 0.0, 1.4), (1, 1.5, 0.8), (-1, 2.4, 1.8)], ROOM + 0.1, amp=0.03, octave=1, pan=0.2, step=1.0)
    place(m, pluck_fast(mahur(4), 0.8, amp=0.1), TURN_CG + 0.05)                                     # she turns: a sting
    place(m, drum(dur=0.8, f0=70, amp=0.2, noise=0.2), TURN_CG + 0.05)
    tar(m, [(0, 0), (2, 0.4), (4, 0.8)], STEP_IN + 0.4, amp=0.06, step=0.35)
    place(m, pad([shur(0), shur(2), shur(4)], 7.0, amp=0.025, a=1.2, r=1.5, bright=4), CG_CLOSE)       # her story: tender
    ney(m, [(0, 0.0, 1.0), (2, 1.1, 0.8), (1, 2.0, 1.2), (0, 3.4, 1.6), (-1, 5.2, 1.4)], CG_CLOSE + 0.3, amp=0.022, octave=1, pan=0.15, step=1.0)
    for k in range(4):                                                                               # counting on his fingers
        place(m, pluck_fast(mahur(4 + k), 0.4, amp=0.06), H_CLOSE + 2.2 + k * 0.22, pan=0.2)
    tar(m, [(7, 0), (9, 0.25), (11, 0.5)], TWO + 0.4, amp=0.05, step=0.25, octave=2)                   # "Every morning." a smile
    daf_beat(m, FIST - 0.4, FIST + 2.2, beat=0.24, amp=0.06, seed=31)
    tar(m, HTHEME[:5], FIST - 0.3, amp=0.08, step=0.4)
    tar(m, [(4, 0), (2, 0.4), (0, 0.8), (-3, 1.2)], 43.4, amp=0.07, step=0.4)                          # "…and ran away!"
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 4.4, amp=0.03, a=0.6, r=0.8, bright=5), BOTTLE_TALK)
    for k, f in enumerate((880, 1108.7, 1318.5, 1760)):                                              # the glass bottle: a soft bell chord
        place(m, bell(f, 2.6, 0.022), VISION + k * 0.09, pan=0.25 - 0.15 * k)
    place(m, pluck_fast(mahur(1), 0.8, amp=0.08), WHERE + 0.1)
    place(m, pad([shur(0, -1), shur(3, -1)], 2.6, amp=0.025, a=0.4, r=0.6, bright=4), NOBODY)
    tar(m, [(0, 0), (2, 0.15), (4, 0.3), (7, 0.45), (9, 0.6)], GLEAM + 0.05, amp=0.08, step=0.18)      # the idea
    tar(m, HTHEME, IDEA + 0.9, amp=0.08, step=0.38)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 4.0, amp=0.022, a=0.6, r=1.0, bright=5), IDEA + 0.6)
    # S4 59.8-92.6: dusk in the cave: a low warm drone, a slow sly figure on the tar in time with the comb; the snag (a comic pluck); the purr
    # (a lazy sliding tone); the question (a hush); "Ho ho!" (the div's figure, bouncy); the secret (a big drum, his figure low); "Not any
    # more…" (a sly run); the div leaving (low steps)
    place(m, drone(36.71, 9.8, amp=0.04, a=1.0, r=1.0), COMB_WIDE)
    for k in range(10):
        place(m, pluck_fast(mahur((0, 2, 4, 2)[k % 4], -1), 0.7, amp=0.07), COMB_WIDE + 0.3 + k * 0.9, pan=0.15)
    place(m, pluck_fast(mahur(7), 0.5, amp=0.09), SNAG + 0.05); place(m, pluck_fast(mahur(-3, -1), 0.7, amp=0.1), SNAG + 0.25)
    place(m, yawn_tone(1.6, amp=0.03, f0=260, f1=180), PURR + 0.1)
    place(m, pad([shur(1, -1), shur(3, -1)], 3.6, amp=0.03, a=0.6, r=0.4, bright=5), TWO_E + 0.2)       # "What if someone finds…"
    for deg, dt in DTHEME[:3]:
        place(m, pluck_fast(mahur(deg, -1), 1.0, amp=0.1), LAUGH + dt * 0.3)
    tar(m, [(0, 0), (-1, 0.3), (0, 0.6), (2, 0.9)], LAUGH + 1.0, amp=0.06, step=0.3)
    place(m, drum(dur=2.2, f0=44, amp=0.55, noise=0.35), BOAST + 2.4)                                  # "…under the roots of the big plane tree!"
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.2, amp=0.1), BOAST + 0.3 + dt * 0.5, pan=-0.1)
    tar(m, [(4, 0), (5, 0.25), (7, 0.5)], SHH + 0.2, amp=0.05, step=0.3)
    tar(m, [(2, 0), (4, 0.2), (2, 0.4), (5, 0.6), (7, 0.8)], JAR + 0.3, amp=0.06, step=0.25)             # "Not any more…"
    place(m, drone(34.65, 5.6, amp=0.045, a=0.6, r=0.8), GO)
    for k, t in enumerate(np.arange(STOMP, GO + 5.6, 0.6)):
        place(m, pluck_fast(mahur(-k % 3, -1), 0.5, amp=0.08), t, pan=0.2)
    # S5 92.6-112.0: the night: a soft high pad, the theme walking; running (quick plucks); digging (a busy rhythm on the daf, the theme
    # cheeky); the clunk (a sting); the lid opening: a shimmer and a bright, wide chord; "The glass of life…" (the ney, high and soft)
    place(m, pad([shur(0), shur(4)], 6.8, amp=0.02, a=1.2, r=1.0, bright=3), CASTLE_N)
    tanbur(m, [(0, 0), (2, 0.6), (3, 1.2), (1, 1.8)], CASTLE_N + 0.4, amp=0.07, step=1.0)
    tar(m, [(0, 0), (2, 0.15), (4, 0.3), (2, 0.45), (4, 0.6), (5, 0.75), (7, 0.9)], RUN, amp=0.06, step=0.22)
    daf_beat(m, DIG_T + 0.2, CLUNK_SHOT, beat=DIG_EVERY / 2, amp=0.07, seed=50)
    tar(m, HTHEME, DIG_T + 0.3, amp=0.08, step=0.45)
    place(m, drum(dur=1.0, f0=60, amp=0.3, noise=0.2), CLUNK)
    place(m, pluck_fast(mahur(7), 0.8, amp=0.09), CLUNK + 0.1)
    place(m, pad([shur(1, -1), shur(3, -1)], 2.8, amp=0.025, a=0.4, r=0.6, bright=4), LIFT_BOX)
    place(m, pad([mahur(0), mahur(2), mahur(4), mahur(0, 1)], 4.4, amp=0.04, a=0.3, r=1.5, bright=7), LID + 0.1)
    ney(m, [(4, 0.0, 1.2), (5, 1.2, 0.8), (4, 2.0, 1.6)], LID + 0.8, amp=0.025, octave=1, pan=-0.1, step=1.0)
    # S6 112.0-129.0: the turn: the theme's head, cut off by the giant steps; a low tremolo under the whisper; the div's figure, slow and heavy;
    # the gulp; the end card: a big drum, the theme's first notes as a question
    tar(m, HTHEME[:3], SHAKE + 0.1, amp=0.07, step=0.3)
    for t in BOOMS:
        place(m, drum(dur=1.6, f0=38, amp=0.7, noise=0.4), t)
    place(m, drone(34.65, 5.0, amp=0.05, a=0.3, r=0.8), BOOMS[1])
    for k in range(16):
        place(m, pluck_fast(mahur(-1 + (k % 2), -1), 0.25, amp=0.05), 114.3 + k * 0.17, pan=-0.1)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 4.2, amp=0.04, a=0.4, r=0.6, bright=4), LOOM)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.4, amp=0.12), LOOM + 0.3 + dt * 0.6, pan=0.1)
    place(m, drum(dur=1.4, f0=52, amp=0.35, noise=0.3), GULP_T)
    place(m, drum(dur=3.0, f0=40, amp=0.8, noise=0.4), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.2, amp=0.05, a=0.2, r=2.0, bright=5), END_CARD)
    tar(m, HTHEME[:5], END_CARD + 0.5, amp=0.12, step=0.45, low=True)


def sfx(s):
    # S1: night under the tree (crickets, a breeze), the glow's soft sparkle, the div's low breath when the eyes open, the gulp, a giant step
    place(s, noise_bed(6.0, amp=0.015, lo=200, hi=1200, lfo=0.15, seed=301), 0.0)
    crickets(s, 0.0, 5.6, amp=0.006, seed=302)
    shimmer(s, 0.1, 2.0, amp=0.012, seed=303, base=1320.0)
    place(s, noise_bed(3.6, amp=0.05, lo=60, hi=400, lfo=0.5, seed=304), EYES_H + 0.2)
    place(s, gulp(0.06, seed=305), GULP_H)
    place(s, boom_step(0.7, seed=306), BLACK_H)
    # S2: dusk wind on the mountain, a bat
    place(s, noise_bed(4.6, amp=0.025, lo=200, hi=2400, lfo=0.25, seed=310), S["s2"])
    place(s, owl(0.02), 8.6, pan=-0.4)
    # S3: the cave by day (a hum, birds through the roof), light footsteps up the stone stair; the tower: birds outside the window, her sobs, the
    # door's creak, his steps; the glass bottle's sparkle; the idea's twinkle
    place(s, noise_bed(ROOM - CLIMB, amp=0.012, lo=150, hi=900, lfo=0.1, seed=320), CLIMB)
    steps(s, CLIMB + 0.4, ROOM - 0.3, step=0.36, amp=0.035, seed=321, pan=0.1)
    for k, t in enumerate((11.4, 12.9, 14.6)):
        place(s, chirp(3100 + 200 * k, amp=0.012), t, pan=0.4)
    place(s, noise_bed(S["s4"] - ROOM, amp=0.01, lo=300, hi=2000, lfo=0.1, seed=322), ROOM)
    for k, t in enumerate((ROOM + 0.2, 25.3, 33.0, 36.9, 44.9, 52.0, 57.3)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.012), t, pan=0.5)
        place(s, chirp(3300 + 250 * (k % 3), amp=0.01), t + 0.18, pan=0.5)
    sob(s, ROOM + 0.1, amp=0.03, seed=323, n=3, pan=0.2)
    place(s, creak(1.2, amp=0.06, seed=324), DOOR_OPEN)
    place(s, rustle(0.03, 0.5, seed=325), TURN_CG)
    steps(s, STEP_IN, STEP_IN + 1.0, step=0.45, amp=0.03, seed=326, pan=-0.2)
    sob(s, 29.6, amp=0.02, seed=327, n=2, pan=0.1)
    shimmer(s, VISION - 0.1, 2.2, amp=0.016, seed=328, base=1100.0)
    place(s, twinkle(0.035), GLEAM)
    place(s, twinkle(0.02), WINK)
    # S4: the cave at dusk (torches crackling, a low hum), the comb strokes, the snag (a yank and a grunt), the purr, the div's laugh, the whisper,
    # the div getting up (a grunt, the club scraping), his heavy steps out
    place(s, noise_bed(S["s5"] - COMB_WIDE, amp=0.014, lo=80, hi=500, lfo=0.1, seed=340), COMB_WIDE)
    place(s, crackle(S["s5"] - COMB_WIDE, amp=0.02, seed=341), COMB_WIDE)
    for k in range(int((TWO_E + 6.0 - COMB_WIDE) / 0.9)):
        t = COMB_WIDE + 0.5 + k * 0.9
        if abs(t - SNAG) > 0.5:
            place(s, comb_stroke(0.028, seed=342 + k), t, pan=0.15)
    place(s, swish(0.25, amp=0.06, seed=360), SNAG)
    place(s, grunt(0.07, seed=361), SNAG + 0.1)
    place(s, purr(2.6, amp=0.05, seed=362), PURR)
    place(s, purr(2.0, amp=0.03, seed=363), TWO_E + 0.2)
    place(s, grunt(0.06, seed=364), STAND + 0.2)
    place(s, scrape(0.6, amp=0.05, seed=365), STAND + 1.2)
    for k in range(5):
        place(s, boom_step(0.2, seed=366 + k), STOMP + k * 0.6)
    # S5: the night (crickets, an owl, wind in the tree), running steps, the digging, the clunk, the box scraped out, the lid's creak, the sparkle
    place(s, noise_bed(TOTAL - CASTLE_N, amp=0.016, lo=200, hi=1400, lfo=0.15, seed=380), CASTLE_N)
    crickets(s, CASTLE_N, TOTAL, amp=0.007, seed=381)
    place(s, owl(0.022), CASTLE_N + 0.8, pan=-0.5)
    for k in range(4):
        place(s, boom_step(0.08, seed=382 + k), CASTLE_N + 0.2 + k * 0.7)
    steps(s, RUN, DIG_T - 0.2, step=0.22, amp=0.035, seed=386, pan=0.2)
    t = DIG_T + 0.3
    k = 0
    while t < CLUNK - 0.6:
        place(s, dig(0.1, seed=390 + k), t)
        t += DIG_EVERY; k += 1
    place(s, owl(0.015), 101.5, pan=0.6)
    place(s, clunk(0.24, seed=400), CLUNK)
    place(s, scrape(0.7, amp=0.05, seed=401), LIFT_BOX)
    place(s, rustle(0.04, 0.8, seed=402), LIFT_BOX + 0.2)
    place(s, lid_creak(0.05, seed=403), LID - 0.2)
    shimmer(s, LID + 0.1, 3.6, amp=0.02, seed=404, base=1320.0)
    # S6: the giant steps (the ground shakes, leaves rustle down), a low breath behind him, the gulp
    for k, t in enumerate(BOOMS):
        place(s, boom_step(0.65, seed=410 + k), t)
        place(s, rustle(0.05, 1.4, seed=412 + k), t + 0.15)
    place(s, noise_bed(4.0, amp=0.05, lo=60, hi=400, lfo=0.5, seed=414), LOOM)
    place(s, gulp(0.07, seed=415), GULP_T)


LINES = [("p3s1a", 1.7),
         ("p3s3a", 11.2), ("p3s3b", 19.0), ("p3s3c", 21.0), ("p3s3d", 24.7), ("p3s3e", 27.8), ("p3s3f", 31.8), ("p3s3g", 35.6),
         ("p3s3h", 37.2), ("p3s3i", 40.8), ("p3s3j", 46.1), ("p3s3k", 50.6), ("p3s3l", 53.0), ("p3s3m", 56.1),
         ("p3s4a", 60.2), ("p3s4b", 64.4), ("p3s4c", 67.2), ("p3s4d", 69.9), ("p3s4e", 73.7), ("p3s4f", 76.7), ("p3s4g", 82.3),
         ("p3s4h", 84.9), ("p3s4i", 87.2),
         ("p3s5a", 93.0), ("p3s5b", 99.8), ("p3s5c", 105.9), ("p3s5d", 110.2),
         ("p3s6a", 114.4), ("p3s1a", 118.0)]
if __name__ == "__main__":
    build(3, TOTAL, music, sfx, LINES, f'{AUDIO}/part03.wav')
    print('done')
