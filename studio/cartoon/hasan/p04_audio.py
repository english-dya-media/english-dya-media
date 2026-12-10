"""Part 4 · The Glass of Life — timing, music and sound (Hasan Kachal, the last part).
Scene starts: s1 0 (hook: first light under the plane tree: the div on his knees, Hasan on a big stone with the glass of life held up high:
"Please, little brother… give it back!" — Hasan's arm goes back to throw: black), s2 5.4 (title: the div's castle at night, the tower window
lit), s3 10.0 (the chase: Hasan close with the glass, the div's eyes over him: "This? Oh, nothing… just a mosquito trap!" — he bolts; "GIVE ME
MY GLASS!": round the great trunk, the club smashes into it, leaves rain down; "The div was big and strong… but Hasan was small and quick."
— Hasan runs between the div's legs, the div spins round and sits down hard; Hasan jumps onto a big stone and holds the glass up: "Stop! One
more step… and I'll break it!"), s4 34.0 (the div drops his club and falls to his knees: "No! Please! I'll give you gold… all my gold!";
Hasan: "You stole the king's daughter… and you wanted to squash me!"; the div, big tears: "I'm sorry! I'll be good!"; "Too late, brother.
Goodbye!" — the glass smashes on the stone (a burst of light); the div turns grey, then into black smoke that the wind blows away (narration)),
s5 60.6 (dawn: Chehel Gis runs to Hasan: "Hasan! You did it!" "No… WE did it!"; a donkey loaded with the div's gold on the village lane
(narration); Mother opens the door: "Hasan?! Is that you?" "Mother, look! I didn't come back with empty hands!" "Gold?! And… a princess?!"),
s6 81.6 (the king's hall: "My daughter! You're home!"; "Brave young man… ask me for anything!"; Hasan, rubbing his bald head: "Your Majesty…
may I marry Chehel Gis?"; she smiles and nods; "Ha ha! If she says yes… then YES!"; the wedding under the lamps (narration); the hut by day:
Hasan asleep by the warm oven: "Hasan! The sun is up!" "Five more minutes, Mother…" "Hasan wasn't lazy any more… well, almost!"), end card
118.2 (NEXT STORY · Mah Pishani), end 123.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from hsfx import *
from p02_audio import sob, swish
from p03_audio import purr

TOTAL = 123.4
S = {"s1": 0.0, "s2": 5.4, "s3": 10.0, "s4": 34.0, "s5": 60.6, "s6": 81.6}
END_CARD = 118.2
# s1 hook
WINDUP_H = 4.3                 # Hasan's arm goes back to throw
BLACK_H = 4.95
# s3 the chase
NOTHING = 10.0                 # Hasan close with the glass, the div's eyes over him: "This? Oh, nothing…"
BOLT = 14.5                    # he bolts out of the frame
ROUND = 15.2                   # the wide: "GIVE ME MY GLASS!"; round the trunk; the club hits it
SMASH_TRUNK = 18.4
QUICK = 21.6                   # Hasan runs between the div's legs; the div spins and sits down hard (narration)
UNDER = 22.4
SPIN = 24.2
BUMP = 26.8
STONE = 28.4                   # Hasan jumps onto the big stone and holds the glass up: "Stop! One more step… and I'll break it!"
HOP = (28.6, 29.2)
# s4 the begging, the glass, the smoke
KNEEL = 34.0                   # the two-shot: the club drops, the div falls to his knees: "No! Please!…"
DROP_CLUB = 34.3
KNEES = 34.8
H_SCOLD = 40.4                 # Hasan close: "You stole the king's daughter…"
TEARS = 45.2                   # the div close, crying: "I'm sorry! I'll be good!"
BYE = 48.4                     # Hasan close: "Too late, brother. Goodbye!" — the throw
THROW = 50.85
CRASH_SHOT = 51.4              # the glass hits the stone: a burst of light and glass
CRASH = 51.6
SMOKE = 53.6                   # the div turns grey, then into black smoke; the wind blows it away (narration)
GREY = (53.9, 55.0)
PUFF = (55.0, 59.0)
# s5 dawn, home
DAWN = 60.6                    # dawn under the tree: Chehel Gis runs to Hasan: "Hasan! You did it!" "No… WE did it!"
LANE = 66.6                    # the village lane: a donkey loaded with gold (narration)
BRAY = 70.8
DOOR = 72.2                    # the door opens: Mother: "Hasan?! Is that you?" "Mother, look!…"
DOOR_OPEN = 72.4
M_CLOSE = 78.0                 # Mother close: "Gold?! And… a princess?!"
# s6 the king, the wedding, the oven
HALL = 81.6                    # the king's hall: Chehel Gis runs to her father: "My daughter! You're home!"
K_CLOSE = 86.0                 # the king close: "Brave young man… ask me for anything!"
ASK = 90.2                     # Hasan close: "Your Majesty… may I marry Chehel Gis?"
NOD = 94.6                     # Chehel Gis close: a smile and a nod
K_LAUGH = 95.8                 # the king close: "Ha ha! If she says yes… then YES!"
WEDDING = 99.4                 # the wedding under the lamps (narration)
OVEN = 107.4                   # the hut by day: Hasan asleep by the warm oven; "Hasan! The sun is up!" "Five more minutes…" (narration)


def glass_smash(amp=0.3, seed=0):
    """a glass bottle smashing on a stone: a sharp crack, a shower of tinkling shards"""
    r = np.random.default_rng(seed)
    n = int(1.6 * SR); t = np.arange(n) / SR
    crack = highpass(r.standard_normal(n).astype(np.float32), 2500) * np.exp(-t * 30)
    out = crack * 0.9
    for k in range(26):
        t0 = 0.02 + (k / 26) ** 1.4 * 1.2 + r.uniform(0, 0.05)
        f = r.uniform(2400, 6200)
        b = bell(f, 0.5, r.uniform(0.2, 0.5))
        i = int(t0 * SR)
        m = min(len(b), n - i)
        if m > 0:
            out[i:i + m] += b[:m] * (1 - 0.6 * k / 26)
    return (out * amp).astype(np.float32)


def bray(amp=0.08, seed=0):
    """a donkey's hee-haw: a rough high note and a low one, twice"""
    r = np.random.default_rng(seed)
    out = []
    for f0, f1, d in ((720, 900, 0.32), (300, 240, 0.42), (760, 940, 0.3), (310, 250, 0.4)):
        n = int(d * SR); t = np.arange(n) / SR
        f = f0 + (f1 - f0) * t / d
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sign(np.sin(ph)) * 0.35 + np.sin(ph) * 0.4 + bandpass(r.standard_normal(n).astype(np.float32), 500, 2500) * 0.25
        out.append(lowpass(x.astype(np.float32), 2600) * np.sin(np.pi * t / d) ** 0.6)
    return (np.concatenate(out) * amp).astype(np.float32)


def clap(amp=0.05, seed=0):
    """one hand clap"""
    r = np.random.default_rng(seed)
    n = int(0.12 * SR); t = np.arange(n) / SR
    return (bandpass(r.standard_normal(n).astype(np.float32), 900, 4500) * np.exp(-t * 60) * amp * 3).astype(np.float32)


def claps(m, t0, t1, beat=0.48, amp=0.05, seed=0, people=4):
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        for p in range(people):
            place(m, clap(amp * r.uniform(0.6, 1.0), seed=int(t * 100) + p), t + r.uniform(-0.02, 0.03), pan=r.uniform(-0.5, 0.5))
        t += beat


def trill(amp=0.03, seed=0, dur=1.4):
    """a joyful trill far off (kel): a high wavering voice"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = 980 + 120 * np.sign(np.sin(2 * np.pi * 9 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return (lowpass(x.astype(np.float32), 2600) * np.sin(np.pi * t / dur) ** 0.5 * amp).astype(np.float32)


def music(m):
    # S1 0-5.4: the hook: a held low tremolo under the begging; a rising run as his arm goes back; black
    place(m, drone(36.71, 5.0, amp=0.06, a=0.4, r=0.4), 0.0)
    for k in range(18):
        place(m, pluck_fast(mahur(-1 + (k % 2), -1), 0.25, amp=0.05), 0.3 + k * 0.2, pan=-0.1)
    tar(m, [(0, 0), (2, 0.12), (4, 0.24), (7, 0.36)], WINDUP_H, amp=0.08, step=0.15)
    place(m, drum(dur=2.4, f0=40, amp=0.7, noise=0.4), BLACK_H)
    # S2 5.4-10.0: the title: Hasan's theme with a bouncy drum
    tar(m, HTHEME, 5.65, amp=0.2, step=0.42, low=True)
    daf_beat(m, 5.6, 9.8, beat=0.21, amp=0.1, seed=10)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 4.6, amp=0.035, a=0.3, r=1.2, bright=5), 5.4)
    # S3 10.0-34.0: the chase: Hasan's cheeky line (sly plucks); the bolt (a fast run); a chase rhythm on the daf and the tar; the club on the
    # trunk (a big drum); "small and quick" (the theme, fast); the dizzy spin (a sliding tone); the stone (a sting and a held chord)
    tar(m, [(2, 0), (4, 0.3), (2, 0.6), (5, 0.9)], NOTHING + 1.2, amp=0.05, step=0.3)
    tar(m, [(0, 0), (2, 0.1), (4, 0.2), (7, 0.3), (9, 0.4), (11, 0.5)], BOLT - 0.1, amp=0.07, step=0.12)
    daf_beat(m, ROUND, STONE, beat=0.2, amp=0.08, seed=30)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 0.9, amp=0.1), ROUND + 0.3 + dt * 0.3, pan=-0.1)
    place(m, drum(dur=1.6, f0=44, amp=0.6, noise=0.35), SMASH_TRUNK)
    tar(m, HTHEME, QUICK + 0.4, amp=0.08, step=0.3)
    place(m, yawn_tone(2.2, amp=0.035, f0=520, f1=160), SPIN)
    place(m, drum(dur=1.0, f0=60, amp=0.35, noise=0.3), BUMP)
    place(m, pluck_fast(mahur(4), 0.8, amp=0.1), HOP[1]); place(m, drum(dur=1.2, f0=52, amp=0.35, noise=0.25), HOP[1])
    place(m, pad([shur(1, -1), shur(3, -1)], 5.4, amp=0.035, a=0.4, r=0.6, bright=5), HOP[1])
    # S4 34.0-60.6: the begging (the div's figure, sad and slow); Hasan's anger (a firm low line); the tears (a comic wobbly pluck); "Goodbye!"
    # (a pause, then the crash: a big drum and a bright chord); the smoke (a falling, fading pad); then silence and dawn (soft high pad)
    place(m, drone(34.65, 6.4, amp=0.05, a=0.3, r=0.8), KNEEL)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.4, amp=0.09), KNEES + 0.3 + dt * 0.7, pan=0.1)
    place(m, pad([shur(0, -1), shur(4, -1)], 4.6, amp=0.03, a=0.4, r=0.6, bright=4), H_SCOLD)
    tar(m, [(0, 0), (0, 0.5), (-1, 1.0), (-3, 1.5)], H_SCOLD + 0.4, amp=0.07, step=0.55, low=True)
    for k in range(8):
        place(m, pluck_fast(mahur(1 + (k % 2)), 0.3, amp=0.05), TEARS + 0.3 + k * 0.28, pan=0.2)
    place(m, pad([shur(1, -1), shur(3, -1), shur(4, -1)], 2.6, amp=0.04, a=0.3, r=0.2, bright=5), BYE + 0.4)
    place(m, drum(dur=3.0, f0=38, amp=0.95, noise=0.5), CRASH)
    place(m, pad([mahur(0), mahur(4), mahur(0, 1), mahur(4, 1)], 3.4, amp=0.06, a=0.05, r=2.5, bright=8), CRASH)
    place(m, pad([shur(0, -1), shur(3, -1)], 6.0, amp=0.03, a=0.6, r=2.0, bright=3), SMOKE)
    place(m, yawn_tone(3.6, amp=0.03, f0=300, f1=90), PUFF[0] + 0.2)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 3.0, amp=0.02, a=1.2, r=1.2, bright=5), 58.0)
    # S5 60.6-81.6: dawn (the theme, warm and slow, at last); the road home (walking, with the daf); the door (a hopeful line); Mother's
    # surprise (a comic sting)
    tar(m, HTHEME, DAWN + 0.4, amp=0.09, step=0.55)
    place(m, pad([mahur(0), mahur(2), mahur(4), mahur(0, 1)], 6.0, amp=0.03, a=1.5, r=1.5, bright=5), DAWN)
    daf_beat(m, LANE + 0.2, DOOR - 0.2, beat=0.36, amp=0.06, seed=50)
    tanbur(m, [(0, 0), (2, 0.6), (4, 1.2), (2, 1.8), (0, 2.4), (4, 3.0), (5, 3.6), (4, 4.2)], LANE + 0.4, amp=0.08, step=0.6)
    tar(m, [(0, 0), (2, 0.4), (4, 0.8), (7, 1.2)], DOOR + 2.4, amp=0.06, step=0.4)
    tar(m, [(7, 0), (9, 0.2), (11, 0.4), (14, 0.6)], M_CLOSE + 0.2, amp=0.07, step=0.18, octave=2)
    place(m, drum(dur=1.0, f0=62, amp=0.3, noise=0.2), M_CLOSE + 0.2)
    # S6 81.6-123.4: the king (a stately, happy line); the question (a hush, a hopeful rising line); the yes (a burst of the theme); the
    # wedding (a festive daf and tar with claps and a trill); the oven (Hasan's theme, lazy and slow, a sleepy slide); the end card
    tanbur(m, [(0, 0), (4, 0.5), (7, 1.0), (4, 1.6), (5, 2.2), (4, 2.8)], HALL + 0.2, amp=0.09, step=0.6)
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 8.6, amp=0.03, a=1.0, r=1.0, bright=6), HALL)
    place(m, pad([shur(0), shur(2)], 4.4, amp=0.025, a=0.6, r=0.6, bright=4), ASK)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5)], ASK + 0.6, amp=0.05, step=0.5)
    tar(m, HTHEME, K_LAUGH + 0.6, amp=0.1, step=0.3, low=True)
    daf_beat(m, WEDDING, OVEN - 0.3, beat=0.24, amp=0.11, seed=60)
    tar(m, HTHEME + [(7, 4.5), (5, 5.0), (4, 5.5), (2, 6.0), (0, 6.5)], WEDDING + 0.3, amp=0.12, step=0.45, low=True)
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 8.0, amp=0.04, a=0.5, r=1.0, bright=6), WEDDING)
    tar(m, HTHEME[:6], OVEN + 0.6, amp=0.06, step=0.7)
    place(m, yawn_tone(1.6, amp=0.035, f0=420, f1=200), OVEN + 3.0)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 6.0, amp=0.025, a=1.0, r=1.0, bright=5), OVEN + 4.0)
    place(m, drum(dur=3.0, f0=40, amp=0.8, noise=0.4), END_CARD)
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 5.2, amp=0.05, a=0.2, r=2.0, bright=6), END_CARD)
    tar(m, HTHEME, END_CARD + 0.4, amp=0.12, step=0.42, low=True)


def sfx(s):
    # S1: first light under the tree (birds waking), the div's sobbing breath, the whoosh of the arm going back
    place(s, noise_bed(5.0, amp=0.014, lo=200, hi=1200, lfo=0.15, seed=401), 0.0)
    place(s, noise_bed(4.0, amp=0.04, lo=60, hi=400, lfo=0.5, seed=402), 0.4)
    place(s, swish(0.5, amp=0.08, seed=403), WINDUP_H)
    # S2: night wind on the mountain, an owl
    place(s, noise_bed(4.6, amp=0.025, lo=200, hi=2400, lfo=0.25, seed=410), S["s2"])
    place(s, owl(0.02), 7.8, pan=-0.4)
    # S3: the night (crickets), quick running steps, giant steps, the roar, the club on the trunk (a thud, leaves), the dizzy div sitting down
    place(s, noise_bed(S["s4"] - NOTHING, amp=0.016, lo=200, hi=1400, lfo=0.15, seed=420), NOTHING)
    crickets(s, NOTHING, S["s4"], amp=0.006, seed=421)
    place(s, noise_bed(3.0, amp=0.04, lo=60, hi=400, lfo=0.5, seed=422), NOTHING + 0.2)
    steps(s, BOLT, QUICK + 4.0, step=0.2, amp=0.035, seed=423, pan=0.2)
    for k in range(8):
        place(s, boom_step(0.25, seed=424 + k), ROUND + 1.6 + k * 0.7)
    place(s, roar(1.4, amp=0.18, seed=432), ROUND + 0.3)
    place(s, swish(0.6, amp=0.1, seed=433), SMASH_TRUNK - 0.5)
    place(s, thud(0.5, f0=60, seed=434), SMASH_TRUNK)
    place(s, rustle(0.06, 1.6, seed=435), SMASH_TRUNK + 0.1)
    place(s, swish(0.4, amp=0.06, seed=436), UNDER)
    place(s, thud(0.45, f0=55, seed=437), BUMP)
    place(s, scrape(0.4, amp=0.05, seed=438), HOP[1] - 0.1)
    # S4: dawn coming (the first birds), the club dropping, knees on the ground, sobs, the throw, the crash, the smoke's whoosh, the wind
    place(s, noise_bed(S["s5"] - KNEEL, amp=0.014, lo=200, hi=1400, lfo=0.15, seed=440), KNEEL)
    place(s, thud(0.35, f0=70, seed=441), DROP_CLUB + 0.2)
    place(s, boom_step(0.35, seed=442), KNEES)
    sob(s, TEARS + 0.2, amp=0.05, seed=443, n=4, pan=0.0)
    place(s, swish(0.5, amp=0.1, seed=444), THROW - 0.3)
    place(s, glass_smash(0.3, seed=445), CRASH)
    shimmer(s, CRASH + 0.1, 2.4, amp=0.02, seed=446, base=1320.0)
    place(s, noise_bed(5.0, amp=0.08, lo=150, hi=1600, lfo=0.6, seed=447), PUFF[0])
    place(s, gust(2.4, amp=0.1, seed=448), PUFF[0] + 1.6)
    for k, t in enumerate((57.4, 58.2, 59.6)):
        place(s, chirp(3000 + 300 * k, amp=0.014), t, pan=0.4)
    # S5: dawn birds, running feet, the lane (birds, a rooster, the donkey's hooves and its bray), the door's creak
    place(s, noise_bed(DOOR - DAWN, amp=0.012, lo=300, hi=2000, lfo=0.1, seed=450), DAWN)
    for k, t in enumerate((DAWN + 0.3, DAWN + 1.4, DAWN + 3.0, DAWN + 4.6, LANE + 0.5, LANE + 2.3)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.015), t, pan=0.4)
        place(s, chirp(3300 + 250 * (k % 3), amp=0.012), t + 0.18, pan=0.4)
    steps(s, DAWN + 0.3, DAWN + 1.8, step=0.22, amp=0.03, seed=451, pan=-0.3)
    hooves(s, LANE + 0.2, DOOR - 0.3, step=0.45, amp=0.05, pan=0.1, seed=452)
    place(s, rooster(0.04, seed=453), LANE + 1.2, pan=0.6)
    place(s, bray(0.07, seed=454), BRAY, pan=-0.1)
    place(s, noise_bed(HALL - DOOR, amp=0.012, lo=300, hi=2000, lfo=0.1, seed=455), DOOR)
    place(s, creak(1.0, amp=0.05, seed=456), DOOR_OPEN)
    place(s, bray(0.05, seed=457), M_CLOSE + 2.6, pan=0.3)
    # S6: the hall (a soft room hum, steps), the wedding (claps, a trill, the crowd), the hut (the oven's crackle, snores, the mother's spinning)
    place(s, noise_bed(WEDDING - HALL, amp=0.01, lo=200, hi=1500, lfo=0.1, seed=460), HALL)
    steps(s, HALL + 0.3, HALL + 1.6, step=0.25, amp=0.03, seed=461, pan=0.2)
    claps(s, WEDDING + 0.5, OVEN - 0.4, beat=0.48, amp=0.035, seed=462)
    place(s, trill(0.03, seed=463), WEDDING + 1.0, pan=-0.4)
    place(s, trill(0.025, seed=464, dur=1.2), WEDDING + 4.6, pan=0.4)
    place(s, murmur(OVEN - WEDDING, amp=0.03, seed=465), WEDDING)
    place(s, crackle(TOTAL - OVEN, amp=0.05, seed=466), OVEN)
    place(s, snore(0.05, seed=467), OVEN + 0.2)
    place(s, snore(0.04, seed=468), OVEN + 4.0)
    for k, t in enumerate((OVEN + 0.6, OVEN + 5.6)):
        place(s, rooster(0.025, seed=469 + k), t, pan=0.6)


LINES = [("p4s1a", 1.0),
         ("p4s3a", 10.3), ("p4s3b", 15.5), ("p4s3c", 21.9), ("p4s3d", 28.8),
         ("p4s4a", 34.8), ("p4s4b", 40.6), ("p4s4c", 45.4), ("p4s4d", 48.6), ("p4s4e", 54.6),
         ("p4s5a", 61.8), ("p4s5b", 63.8), ("p4s5c", 67.0), ("p4s5d", 72.8), ("p4s5e", 74.6), ("p4s5f", 78.3),
         ("p4s6a", 82.2), ("p4s6b", 86.3), ("p4s6c", 90.6), ("p4s6d", 95.9), ("p4s6e", 100.0), ("p4s6f", 108.0), ("p4s6g", 110.2),
         ("p4s6h", 113.4)]
if __name__ == "__main__":
    build(4, TOTAL, music, sfx, LINES, f'{AUDIO}/part04.wav')
    print('done')
