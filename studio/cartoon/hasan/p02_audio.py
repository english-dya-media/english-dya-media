"""Part 2 · The Div and the Egg — timing, music and sound (Hasan Kachal).
Scene starts: s1 0 (hook: night in the div's cave; the huge div creeps to the guest's bed on its stone ledge and raises his club: "Sleep
well… little brother." — the club comes down: BOOM, black), s2 6.0 (title: the dark forest at dusk, the div towering over little Hasan),
s3 10.6 (face to face: "In the dark forest, Hasan stood face to face… with a div!"; "I'll eat you for dinner!" "Eat… me?"; an idea: Hasan
climbs a boulder: "I'm Hasan… the strongest man in the world!" "You're as small as a mouse!"; the egg: "I can squeeze water from a stone!"
crack, drips: "See? Water!"; the div squeezes a real stone until it turns to sand: "Hmph! My stone is dry!"), s4 47.6 (the contests: the
div's roar blows the leaves off the trees; "cover your ears… or they'll burst!" — a tiny "Boo."; "Did you shout? I didn't hear a thing!";
the div throws a rock over the forest; a little bird lands on Hasan's bald head; "My stone will never come down!" — he throws the bird;
"When will it come down?" "Never! It's flying to the moon!"), s5 85.2 (the div, aside: "Tonight… I'll squash him!" — Hasan hears; "Be my
brother! Come to my castle… for dinner!" "Dinner? Brother, you said the magic word!"; the cave-castle at dusk; inside, the bed on the ledge:
"Sweet dreams…"), s6 110.6 (night: "Squash me? We'll see about that…"; a sack of straw under the quilt; Hasan hides behind the big jar; the
div creeps in: "Sleep well… little brother." — BONK, BONK, BONK, straw flies; "Ha! No more little hero!"), s7 127.4 (morning: the div
yawns in — Hasan sits up stretching: "Good morning, brother! … a mosquito bit me last night!"; "Uh… mo… mosquito?!"; a girl crying high up
in the tower: "Who's crying up there?" "No… nobody! Just the wind!"; Hasan close: "That's not the wind…"), end card 145.2 (NEXT PART ·
Chehel Gis) over the tower door at the top of the stair, end 150.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from hsfx import *

TOTAL = 150.4
S = {"s1": 0.0, "s2": 6.0, "s3": 10.6, "s4": 47.6, "s5": 85.2, "s6": 110.6, "s7": 127.4}
END_CARD = 145.2
# s1 hook
RAISE_H = 3.7                  # the club goes up
IMPACT_H = 5.05                # … and comes down: BOOM and black
# s3 face to face
WIDE = 10.6                    # the two of them in the forest (narration)
DIV_CLOSE = 15.6               # the div close, low: "A little bald man!… I'll eat you for dinner!"
HASAN_CLOSE = 20.4             # Hasan close: "Eat… me?"; he gulps, then his head gleams: an idea
GULP_T = 22.15
IDEA = 22.9
BRAG = 24.0                    # the two-shot: Hasan hops up on a boulder: "Ha! Do you know who I am?…" — "You? Strong?…"
HOP = (24.05, 24.75)
EGG = 33.0                     # Hasan with the egg: "Small, but strong! Watch…" — crack, drips: "See? Water!"
EGG_UP = 35.4
CRACK = 37.75
SQUEEZE = 40.2                 # the div: "Water… from a stone?!"; he squeezes a real stone, it turns to sand: "Hmph! My stone is dry!"
GRAB = 41.85
CRUMBLE = 44.8
# s4 the contests
SHOUT = 47.6                   # the two-shot: "Fine! But can you shout like me?" — the roar
ROAR = (50.35, 52.85)
TURN = 53.6                    # Hasan, blown about, straightens his tunic: "Not bad. My turn!…"
EARS = 58.6                    # the div covers his ears and shuts his eyes; Hasan: "Boo." — "Did you shout?…" "Lucky you covered your ears!"
EARS_ON = (58.7, 59.3)
PEEK = 61.55
THROW = 66.8                   # "Hmm… Then can you throw a stone like THIS?" — the throw; the bird lands on Hasan's head
HURL = 69.8
FAR_BOOM = 72.25
BIRD_LANDS = 71.55
BIRD = 73.0                    # Hasan: "Is that all? My stone will never come down!" — takes the bird, throws it up
TAKE = 73.6
TOSS = 77.0
WAIT = 79.0                    # the div waits, looking up: "When will it come down?" "Never! It's flying to the moon!"
# s5 brothers
ASIDE = 85.2                   # the div close, turned away: "This little man is dangerous…"
HEARD = 90.4                   # Hasan close: a hand behind his ear
BROTHER = 92.4                 # the two-shot: "Little hero! Be my brother!…" "Dinner? Brother, you said the magic word!"
CASTLE = 100.6                 # the cave-castle at dusk: the two walk up the path (narration)
BED = 106.0                    # inside: Hasan sits on the bed on the ledge, the div beside it: "Here is your bed… Sweet dreams…"
# s6 the night
WHISPER = 110.6                # Hasan close on the bed in the dark: "Squash me? We'll see about that…"
STUFF = 114.0                  # insert: the sack of straw pushed under the quilt
CREEP = 116.4                  # the wide: the lumpy bed, Hasan's eyes behind the jar; the div creeps in: "Sleep well…" — bonk ×3
BONKS = (120.9, 121.5, 122.1)
JAR = 122.6                    # Hasan behind the jar, close: straw drifting down; the div (off): "Ha! No more little hero!"
GONE = 125.0                   # the wide: the div stomps out to the right; Hasan creeps out, straw on his head
# s7 the morning
MORNING = 127.4                # the div yawns in; Hasan sits up stretching: "Good morning, brother!…"
FRIGHT = 133.6                 # the div close, his hands on his cheeks: "Uh… mo… mosquito?!"; his knees knock
DROP_T = 135.95
CRY = 136.4                    # a girl crying up in the tower; "Who's crying up there?" "No… nobody! Just the wind!"
LOOK = 143.2                   # Hasan close, looking up: "That's not the wind…"
DOOR = 145.2                   # the tower door at the top of the stair, light under it (end card)


def crack(amp=0.1, seed=0):
    """an eggshell cracking in a fist: a dry crunch of little clicks"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(0.35 * SR), np.float32)
    for k in range(7):
        n = int(0.025 * SR); t = np.arange(n) / SR
        x = bandpass(r.standard_normal(n).astype(np.float32), 1800, 7000) * np.exp(-t * 160)
        i = int((k * 0.03 + r.uniform(0, 0.015)) * SR)
        out[i:i + n] += x * amp * (1.0 - 0.08 * k)
    return out


def drip(amp=0.05, f0=1400):
    """one drop falling: a short blip that slides up"""
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = f0 * (1 + 1.2 * t / 0.09)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * amp).astype(np.float32)


def buzz(dur=1.2, amp=0.02, seed=0):
    """a mosquito: a thin whining hum that wavers"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = 620 + 40 * np.sin(2 * np.pi * 3.1 * t) + 20 * np.sin(2 * np.pi * 7.3 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * 0.4 + np.sin(2 * ph) * 0.3
    e = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.2).clip(0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.3 * t))
    return (lowpass(x.astype(np.float32), 3000) * e * amp).astype(np.float32)


def sob(m, t, amp=0.02, seed=0, n=3, pan=0.05):
    """a few soft breaths caught in crying (from leyli/p07_audio.py)"""
    r = np.random.default_rng(seed)
    for k in range(n):
        d = r.uniform(0.18, 0.3)
        nn = int(d * SR); tt = np.arange(nn) / SR
        x = bandpass(r.standard_normal(nn).astype(np.float32), 500, 2400) * np.sin(np.pi * tt / d) ** 2
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t + k * r.uniform(0.32, 0.45), pan=pan)


def weep(m, t0, dur, amp=0.02, seed=0, pan=-0.2):
    """a girl crying far off, up a stair behind a door: soft high wailing breaths with sobs between them (muffled)"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t0 + dur - 0.6:
        d = r.uniform(0.7, 1.1)
        n = int(d * SR); tt = np.arange(n) / SR
        f = r.uniform(520, 600) * (1 - 0.18 * tt / d) * (1 + 0.012 * np.sin(2 * np.pi * 6 * tt))
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + bandpass(r.standard_normal(n).astype(np.float32), 700, 2600) * 0.5
        x = lowpass(x.astype(np.float32), 1800) * np.sin(np.pi * tt / d) ** 1.5
        place(m, (x * amp).astype(np.float32), t, pan=pan)
        sob(m, t + d + 0.05, amp=amp * 0.9, seed=int(t * 10), n=2, pan=pan)
        t += d + r.uniform(0.8, 1.1)


def swish(dur=0.6, amp=0.1, seed=0, lo=300, hi=3200):
    """a short whoosh that rises to its end (a club swung, a rock thrown): noise_bed needs 2 s or more"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), lo, hi) * (t / dur) ** 2 * np.minimum(1, (dur - t) / 0.05).clip(0, 1)
    return (x * amp * 2.5).astype(np.float32)


def pebbles(amp=0.05, seed=0, n=9, dur=1.4):
    """small stones and grit pouring down and bouncing (from khosrow/p07_audio.py)"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(dur * SR) + int(0.3 * SR), np.float32)
    for k in range(n):
        t = (k / n) ** 0.8 * dur
        nb = int(0.06 * SR)
        x = bandpass(r.standard_normal(nb).astype(np.float32), 900, 4200) * np.exp(-np.arange(nb) / SR * 60)
        i = int(t * SR)
        out[i:i + nb] += x * amp * (1 - 0.7 * k / n)
    return out


def bonk(amp=0.4, seed=0):
    """the club on a straw-stuffed bed: a soft heavy whump and a burst of straw"""
    r = np.random.default_rng(seed)
    n = int(0.6 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 60 * t * (1 + 0.6 * np.exp(-t * 25))) * np.exp(-t * 9)
    straw = bandpass(r.standard_normal(n).astype(np.float32), 1500, 6500) * np.exp(-t * 7) * 0.35
    thump = lowpass(r.standard_normal(n).astype(np.float32), 300) * np.exp(-t * 14) * 0.8
    return ((body + straw + thump) * amp).astype(np.float32)


def music(m):
    # S1 0-6: the hook: a low creeping figure under the div's tiptoes, a tight pad on the line, the BOOM and its echo into black
    place(m, drone(36.71, 6.0, amp=0.07, a=0.4, r=1.0), 0.0)
    for k, t in enumerate((0.15, 0.6, 1.05, 1.5, 3.9, 4.3)):
        place(m, pluck_fast(mahur(-k % 3, -1), 0.5, amp=0.12), t, pan=-0.1)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 2.8, amp=0.035, a=0.6, r=0.6, bright=4), 1.3)
    place(m, pad([shur(1, -1), shur(3, -1)], 1.4, amp=0.04, a=1.0, r=0.1, bright=5), RAISE_H)
    place(m, drum(dur=3.0, f0=36, amp=1.0, noise=0.5), IMPACT_H)
    # S2 6-10.6: the title: Hasan's theme with a bouncy drum
    tar(m, HTHEME, 6.25, amp=0.2, step=0.42, low=True)
    daf_beat(m, 6.2, 10.4, beat=0.21, amp=0.1, seed=10)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 4.4, amp=0.035, a=0.3, r=1.2, bright=5), 6.0)
    # S3 10.6-47.6: the forest (a low drone); the div's figure under his threat; a falling sting on "Eat… me?"; the idea (a rising run);
    # Hasan's brag (the theme, cocky, on the daf); the egg (a crunch, plinks); the div's strain (a tremolo) and its comic deflation
    place(m, drone(36.71, 5.0, amp=0.05, a=1.0, r=0.8), WIDE)
    place(m, pad([shur(0, -1), shur(4, -1)], 5.0, amp=0.025, a=1.0, r=1.0, bright=3), WIDE)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.2, amp=0.12), DIV_CLOSE + 0.2 + dt * 0.3, pan=-0.1)
    place(m, drum(dur=1.6, f0=42, amp=0.4, noise=0.3), DIV_CLOSE + 3.2)
    tar(m, [(4, 0), (3, 0.3), (1, 0.6), (-1, 0.9)], HASAN_CLOSE + 1.4, amp=0.07, step=0.3)          # "Eat… me?"
    tar(m, [(0, 0), (2, 0.15), (4, 0.3), (7, 0.45), (9, 0.6)], IDEA + 0.1, amp=0.08, step=0.18)       # the idea
    daf_beat(m, BRAG + 0.8, BRAG + 5.6, beat=0.24, amp=0.07, seed=20)
    tar(m, HTHEME, BRAG + 0.9, amp=0.1, step=0.45)
    tar(m, [(2, 0), (1, 0.4), (0, 0.8), (-2, 1.2)], BRAG + 5.9, amp=0.07, step=0.35)                # the div laughs at him
    place(m, pad([mahur(0), mahur(4)], 4.0, amp=0.02, a=0.6, r=1.0, bright=4), EGG)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0)], EGG + 2.6, amp=0.06, step=0.35)
    place(m, drum(dur=0.8, f0=70, amp=0.25, noise=0.2), CRACK)
    tar(m, [(7, 0), (9, 0.25), (11, 0.5)], CRACK + 0.8, amp=0.06, step=0.25)                          # "See? Water!"
    place(m, pad([shur(1, -1), shur(3, -1)], 3.2, amp=0.03, a=0.4, r=0.4, bright=5), GRAB + 0.6)      # the strain
    for k in range(18):
        place(m, pluck_fast(mahur(1 + (k % 2), -1), 0.25, amp=0.05), GRAB + 0.7 + k * 0.125, pan=0.1)
    place(m, yawn_tone(1.4, amp=0.04, f0=300, f1=120), CRUMBLE + 0.05)                               # … only sand
    # S4 47.6-85.2: the roar (a big drum); the quiet before "Boo." (nothing but the forest); a pluck of confusion; the throw (drum, whoosh);
    # the bird (a bright little run on the tar, high); "to the moon" (the theme's head)
    place(m, drone(36.71, 2.8, amp=0.05, a=0.5, r=0.5), SHOUT)
    place(m, drum(dur=2.6, f0=40, amp=0.8, noise=0.45), ROAR[0])
    place(m, drone(32.7, 2.6, amp=0.08, a=0.1, r=0.8), ROAR[0])
    daf_beat(m, TURN + 0.3, TURN + 4.6, beat=0.25, amp=0.06, seed=30)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (4, 1.5), (5, 1.75), (4, 2.0)], TURN + 0.4, amp=0.08, step=0.45)
    tar(m, [(4, 0), (4, 0.5)], EARS + 0.2, amp=0.05, step=0.4)
    place(m, pluck_fast(mahur(0, -1), 0.8, amp=0.1), PEEK + 0.2)
    place(m, pluck_fast(mahur(-2, -1), 0.8, amp=0.1), PEEK + 0.6)
    tar(m, [(4, 0), (5, 0.25), (7, 0.5)], 64.2, amp=0.07, step=0.3)                                  # "Lucky you covered your ears!"
    for deg, dt in DTHEME[:3]:
        place(m, pluck_fast(mahur(deg, -1), 1.0, amp=0.1), THROW + 0.2 + dt * 0.3)
    place(m, drum(dur=1.4, f0=48, amp=0.5, noise=0.35), HURL)
    tar(m, [(7, 0), (9, 0.12), (11, 0.24)], BIRD_LANDS, amp=0.04, step=0.15, octave=2)                  # the bird lands
    tar(m, [(0, 0), (4, 0.3), (7, 0.6), (9, 0.9), (11, 1.2), (14, 1.5)], TOSS, amp=0.06, step=0.25, octave=2)
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 5.5, amp=0.025, a=1.2, r=1.5, bright=5), WAIT)
    tar(m, HTHEME[:6], 81.5, amp=0.08, step=0.35)
    place(m, yawn_tone(1.0, amp=0.03, f0=500, f1=250), 83.8)                                          # the div's jaw drops
    # S5 85.2-110.6: the div's plot (his figure, low, under the whisper); Hasan hears (a sting); the sweet fake welcome; the castle
    # (the theme in a darker mode, walking); inside (a creepy low pad); "Sweet dreams…" (two low plucks)
    place(m, drone(34.65, 5.0, amp=0.05, a=0.6, r=0.6), ASIDE)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.4, amp=0.08), ASIDE + 0.3 + dt * 0.45, pan=-0.2)
    place(m, drum(dur=1.2, f0=55, amp=0.3, noise=0.25), HEARD + 0.1)
    tar(m, [(4, 0), (1, 0.3)], HEARD + 0.15, amp=0.07, step=0.3)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (7, 1.5), (4, 2.25), (2, 2.75), (0, 3.25)], BROTHER + 0.2, amp=0.07, step=0.5)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 8.0, amp=0.02, a=1.0, r=1.0, bright=5), BROTHER)
    tar(m, [(4, 0), (5, 0.25), (7, 0.5), (9, 0.75)], 97.6, amp=0.06, step=0.25)                     # "Dinner?"
    daf_beat(m, CASTLE, BED - 0.3, beat=0.3, amp=0.05, seed=40)
    tanbur(m, [(0, 0), (2, 0.6), (3, 1.2), (1, 1.8), (0, 2.4), (4, 3.2), (3, 3.8), (1, 4.4)], CASTLE + 0.3, amp=0.08, step=1.0)
    place(m, drone(36.71, 4.6, amp=0.04, a=0.8, r=0.8), BED)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 4.6, amp=0.025, a=0.8, r=0.8, bright=3), BED)
    place(m, pluck_fast(mahur(0, -1), 1.2, amp=0.1), 108.6); place(m, pluck_fast(mahur(-3, -1), 1.4, amp=0.1), 109.1)
    # S6 110.6-127.4: night (a soft high pad); Hasan's plan (sly plucks); the stuffing (quick playful notes); the creeping div (low steps
    # in the bass), the bonks (drum hits), his triumph (his figure, loud), Hasan peeking out (the theme's tail, softly)
    place(m, pad([shur(0), shur(4)], 3.4, amp=0.018, a=1.0, r=0.8, bright=3), WHISPER)
    tar(m, [(2, 0), (4, 0.4), (2, 0.8), (5, 1.2)], WHISPER + 2.8, amp=0.05, step=0.3)
    tar(m, [(0, 0), (2, 0.2), (4, 0.4), (2, 0.6), (4, 0.8), (7, 1.0)], STUFF + 0.3, amp=0.06, step=0.25)
    for k, t in enumerate(np.arange(CREEP + 0.1, CREEP + 3.6, 0.55)):
        place(m, pluck_fast(mahur(-k % 3, -1), 0.5, amp=0.11), t, pan=-0.1)
    place(m, pad([shur(1, -1), shur(3, -1)], 2.0, amp=0.035, a=1.2, r=0.2, bright=4), 119.0)
    for t in BONKS:
        place(m, drum(dur=1.0, f0=46, amp=0.5, noise=0.3), t)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.2, amp=0.12), JAR + 0.1 + dt * 0.25, pan=0.1)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (2, 1.5)], GONE + 0.8, amp=0.05, step=0.4)
    # S7 127.4-150.4: morning (the theme, warm); "mosquito" (a sting); the div's terror (a trembling figure); the crying (a lonely ney line);
    # "That's not the wind…" and the end card (a big drum, the theme's first notes as a question)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 6.0, amp=0.02, a=1.0, r=1.0, bright=5), MORNING)
    tar(m, HTHEME, MORNING + 1.2, amp=0.07, step=0.5)
    place(m, drum(dur=1.4, f0=50, amp=0.4, noise=0.3), FRIGHT + 0.1)
    for k in range(14):
        place(m, pluck_fast(mahur(-1 + (k % 2), -1), 0.25, amp=0.06), FRIGHT + 0.3 + k * 0.12, pan=-0.1)
    place(m, drone(36.71, 6.8, amp=0.035, a=1.2, r=1.0), CRY)
    ney(m, [(0, 0.0, 1.2), (1, 1.3, 0.8), (-1, 2.2, 1.6)], CRY + 0.3, amp=0.035, octave=1, pan=-0.2, step=1.0)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 4.0, amp=0.03, a=0.6, r=1.0, bright=4), LOOK)
    place(m, drum(dur=3.0, f0=40, amp=0.8, noise=0.4), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.2, amp=0.05, a=0.2, r=2.0, bright=5), END_CARD)
    tar(m, HTHEME[:5], END_CARD + 0.5, amp=0.12, step=0.45, low=True)


def sfx(s):
    # S1: the cave at night (a low hum, water dripping), tiptoes, the club raised (a swish), the BOOM
    place(s, noise_bed(6.0, amp=0.015, lo=80, hi=500, lfo=0.1, seed=201), 0.0)
    for t in (0.4, 2.9, 4.6):
        place(s, drip(0.02, 1600), t, pan=-0.3)
    steps(s, 0.1, 1.4, step=0.45, amp=0.045, seed=202, pan=0.3)
    place(s, swish(0.8, amp=0.05, seed=203), RAISE_H + 0.1)
    place(s, swish(0.32, amp=0.12, seed=204), IMPACT_H - 0.32)
    place(s, bonk(0.55, seed=205), IMPACT_H)
    # S2: the forest at dusk (wind, a bird, an owl)
    place(s, noise_bed(4.6, amp=0.015, lo=200, hi=1600, lfo=0.2, seed=210), 6.0)
    place(s, owl(0.025), 8.4, pan=-0.4)
    # S3: the forest bed; the div's breath; the gulp; the gleam; the hop; the egg (a rustle in the bundle, the crack, drips); the stone
    # (grunts, grinding, the crumble into sand)
    place(s, noise_bed(S["s4"] - WIDE, amp=0.022, lo=200, hi=1400, lfo=0.15, seed=220), WIDE)
    crickets(s, WIDE, S["s5"], amp=0.006, seed=221)
    place(s, noise_bed(2.2, amp=0.04, lo=80, hi=500, lfo=0.6, seed=222), DIV_CLOSE + 3.2)
    place(s, gulp(0.06, seed=223), GULP_T)
    place(s, twinkle(0.035), IDEA)
    steps(s, HOP[0], HOP[1], step=0.3, amp=0.05, seed=224)
    place(s, scrape(0.4, amp=0.04, seed=225), HOP[1] - 0.1)
    place(s, rustle(0.04, 0.6, seed=226), EGG_UP - 0.5)
    place(s, crack(0.12, seed=227), CRACK)
    for k in range(6):
        place(s, drip(0.03, 1300 + 120 * k), CRACK + 0.25 + k * 0.28, pan=0.1)
    place(s, scrape(0.5, amp=0.05, seed=228), GRAB)
    for k, t in enumerate((GRAB + 0.9, GRAB + 1.7, GRAB + 2.5)):
        place(s, grunt(0.08, seed=229 + k), t)
    place(s, noise_bed(2.2, amp=0.03, lo=300, hi=2500, lfo=4.0, seed=232), GRAB + 0.7)
    place(s, pebbles(0.06, seed=233, n=14, dur=1.2), CRUMBLE)
    place(s, sand_hiss(2.0, amp=0.04, seed=234), CRUMBLE + 0.1)
    # S4: the roar (a gust, leaves), the quiet "Boo.", the throw (a heave, a whoosh, a far boom, birds), the bird (wings, chirps)
    place(s, noise_bed(S["s5"] - S["s4"], amp=0.022, lo=200, hi=1400, lfo=0.15, seed=240), S["s4"])
    place(s, roar(ROAR[1] - ROAR[0], amp=0.32, seed=241), ROAR[0])
    place(s, gust(2.6, amp=0.14, seed=242), ROAR[0] + 0.2)
    place(s, rustle(0.06, 1.6, seed=243), ROAR[0] + 0.5)
    place(s, rustle(0.03, 0.5, seed=244), EARS_ON[0])
    place(s, grunt(0.07, seed=245), THROW + 1.0)
    place(s, swish(0.9, amp=0.12, seed=246), HURL - 0.3)
    place(s, whistle(1.4, amp=0.03, f0=1800, f1=900, seed=247), HURL + 0.2)
    place(s, lowpass(boom_step(0.6, seed=248), 300), FAR_BOOM)
    wings(s, FAR_BOOM + 0.3, n=6, rate=0.1, amp=0.03, seed=249, pan=-0.4)
    wings(s, BIRD_LANDS - 0.5, n=5, rate=0.08, amp=0.04, seed=250, pan=0.2)
    for k, t in enumerate((BIRD_LANDS + 0.1, BIRD_LANDS + 0.35, TAKE + 0.3, TOSS + 0.2, TOSS + 0.5, TOSS + 0.9)):
        place(s, chirp(3200 + 250 * (k % 3), amp=0.03), t, pan=0.2)
    wings(s, TOSS, n=10, rate=0.08, amp=0.05, seed=251, pan=0.1)
    # S5: the forest; the castle at dusk (wind on the mountain, the torches); the gate creaks; inside (a crackling torch)
    place(s, noise_bed(CASTLE - ASIDE, amp=0.016, lo=200, hi=1400, lfo=0.15, seed=260), ASIDE)
    place(s, noise_bed(BED - CASTLE, amp=0.03, lo=200, hi=2400, lfo=0.25, seed=261), CASTLE)
    steps(s, CASTLE + 0.3, BED - 0.4, step=0.6, amp=0.03, seed=262)
    place(s, crackle(BED - CASTLE, amp=0.01, seed=263), CASTLE)
    place(s, creak(1.0, amp=0.04, seed=264), BED - 0.8)
    place(s, crackle(WHISPER - BED, amp=0.025, seed=265), BED)
    place(s, rustle(0.03, 0.6, seed=266), BED + 0.4)
    # S6: night in the cave (a hum, drips, an owl outside); the stuffing (rustles); tiptoes; the bonks; the stomping out; snores
    place(s, noise_bed(MORNING - WHISPER, amp=0.016, lo=80, hi=500, lfo=0.1, seed=270), WHISPER)
    for t in (111.5, 115.2, 118.6, 124.1, 126.4):
        place(s, drip(0.018, 1500), t, pan=-0.3)
    place(s, owl(0.02), 112.4, pan=0.5)
    for k, t in enumerate((STUFF + 0.2, STUFF + 0.9, STUFF + 1.5)):
        place(s, rustle(0.05, 0.6, seed=271 + k), t)
    steps(s, CREEP + 0.1, CREEP + 1.4, step=0.45, amp=0.045, seed=275, pan=0.3)
    place(s, swish(0.7, amp=0.05, seed=276), 120.0)
    for k, t in enumerate(BONKS):
        place(s, bonk(0.5, seed=277 + k), t)
    place(s, rustle(0.05, 1.2, seed=280), BONKS[-1] + 0.2)
    for k in range(5):
        place(s, boom_step(0.22, seed=281 + k), GONE + 0.2 + k * 0.5)
    place(s, snore(0.025, seed=286), GONE + 2.4, pan=0.6)
    # S7: morning (birds outside, through the roof); the div's yawn; a mosquito; the club dropping; the girl crying far up the stair
    place(s, noise_bed(TOTAL - MORNING, amp=0.012, lo=150, hi=900, lfo=0.1, seed=290), MORNING)
    for k, t in enumerate((MORNING + 0.4, MORNING + 0.8, MORNING + 2.6, MORNING + 4.0)):
        place(s, chirp(3000 + 200 * (k % 3), amp=0.015), t, pan=0.4)
    place(s, yawn_tone(1.6, amp=0.05, f0=300, f1=140), MORNING + 0.2)
    steps(s, MORNING + 0.1, MORNING + 1.4, step=0.6, amp=0.05, seed=291, pan=0.3)
    place(s, buzz(1.6, amp=0.018, seed=292), 131.3, pan=-0.2)
    for k in range(10):                                   # his knees knocking together
        place(s, knock(0.035 if k % 2 else 0.045), FRIGHT + 0.25 + k * 0.13, pan=0.1)
    weep(s, CRY, 6.4, amp=0.03, seed=294)
    sob(s, LOOK + 1.6, amp=0.03, seed=295, n=3, pan=-0.2)
    weep(s, DOOR + 0.4, 4.6, amp=0.022, seed=296)


LINES = [("p2s1a", 1.4),
         ("p2s3a", 10.9), ("p2s3b", 15.8), ("p2s3c", 20.6), ("p2s3d", 24.9), ("p2s3e", 29.9), ("p2s3f", 33.2), ("p2s3g", 38.5),
         ("p2s3h", 40.4), ("p2s3i", 45.3),
         ("p2s4a", 47.8), ("p2s4b", 53.8), ("p2s4c", 60.3), ("p2s4d", 61.9), ("p2s4e", 64.3), ("p2s4f", 67.0), ("p2s4g", 73.2),
         ("p2s4h", 79.5), ("p2s4i", 81.4),
         ("p2s5a", 85.4), ("p2s5b", 92.6), ("p2s5c", 97.5), ("p2s5d", 100.9), ("p2s5e", 106.3),
         ("p2s6a", 110.9), ("p2s1a", 117.8), ("p2s6c", 122.6),
         ("p2s7a", 128.4), ("p2s7b", 133.8), ("p2s7c", 137.3), ("p2s7d", 139.0), ("p2s7e", 143.4)]
if __name__ == "__main__":
    build(2, TOTAL, music, sfx, LINES, f'{AUDIO}/part02.wav')
    print('done')
