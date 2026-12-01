"""Part 4 · The Rebel General — timing, music and sound.
Scene starts: s1 0 (hook: the polo game: Shirin gallops on Shabdiz and strikes the ball; Khosrow, laughing: "Who taught you to play like
that?"), s2 6.4 (title: Mada'in at dusk), s3 11.0 (Mada'in: Khosrow crowned; the general Bahram Chubin in his camp of black banners: "Khosrow
is just a boy…"; that night the counsellor: "Bahram is coming with a great army." — "I can't fight him. Not now." — "Then go, my king.
Stay alive… and come back."; Khosrow rides away in the night, Bahram's torches on the plain), s4 49.4 (Armenia: Shirin home with her
ladies; Khosrow hunting with his falcon; he sees the black horse: "The girl from the spring!" — "The man in the painting…? Are you
Khosrow?" — "…at last!"; Mahin Banu's feast; her warning: "If he loves you, he must marry you first." — "I won't forget."), s5 84.0 (the
polo game: Lady A cheers; Shirin scores; "Who taught you to play like that?" — "Nobody! Now catch me, if you can!"), s6 102.0 (night by the
pavilions: "Why do you keep me waiting?" — "…while Bahram sits on your throne!" — "Go and win back your throne. Then ask for my hand…" —
"Then I'll go to Rome."; at dawn he rides away; Shirin: "Come back to me, Khosrow… as a king."; "But in Rome, he would meet another
princess…"), end card 134.0 (NEXT PART · Maryam), end 139.2"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 139.2
S = {"s1": 0.0, "s2": 6.4, "s3": 11.0, "s4": 49.4, "s5": 84.0, "s6": 102.0}
END_CARD = 134.0
HOOK_HIT = 2.0                 # in the hook, Shirin's stick hits the ball
CROWN = 11.0                   # the throne hall: Khosrow crowned, the court bows
CAMP = 16.2                    # Bahram Chubin's camp: black tents and banners
BAHRAM_T = 22.4                # Bahram close: "Khosrow is just a boy…"
NIGHT_HALL = 28.4              # the hall at night: "My king, Bahram is coming…"
KH_T = 33.6                    # Khosrow: "…I can't fight him. Not now."
GO_T = 38.0                    # the counsellor: "Then go, my king…"
FLIGHT = 42.8                  # Khosrow rides away in the night; Bahram's torches on the plain
HOME = 49.4                    # Armenia: Shirin home with her ladies
HUNT = 54.4                    # Khosrow hunting with his falcon
SEES = 58.8                    # the riders on the crest: "That black horse…!"
SHIRIN_Q = 63.6                # "The man in the painting…? Are you Khosrow?"
AT_LAST = 67.0                 # "I am. And you are Shirin… at last!"
FEAST = 70.6                   # Mahin Banu's feast
BANU_T = 75.2                  # "Be careful, my dear…"
PROMISE = 80.6                 # "Don't worry, Aunt. I won't forget."
POLO = 84.0                    # the polo game, wide
CHEER = 90.0                   # Lady A: "Go, my lady! Hit it!"
STRIKE = 92.0                  # Shirin gallops in and scores (the hit at STRIKE + STRIKE_HIT)
STRIKE_HIT = 1.5
WHO = 95.6                     # Khosrow: "Who taught you to play like that?"
CATCH = 98.0                   # Shirin: "Nobody! Now catch me, if you can!"
EVENING = 102.0                # night by the pavilions: "Why do you keep me waiting?"
LOVE_TOO = 106.0               # "I love you too. But you play polo…"
GO_WIN = 112.0                 # "Go and win back your throne…"
ROME = 118.0                   # "Then I'll go to Rome…"
DAWN = 122.2                   # at dawn he rides away
COME_BACK = 126.4              # Shirin: "Come back to me, Khosrow… as a king."
FAR = 130.0                    # the far rider at sunrise: "But in Rome, he would meet another princess…"
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme (part 1)
KTHEME_LOW = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (1, 3.8, 1.4)]


def clap(amp=0.06, seed=0):
    """one hand clap: a short bright burst (as in leyli/p04_audio.py)"""
    r = np.random.default_rng(seed)
    n = int(0.09 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 900, 4200) * np.exp(-t * 55)
    return (x * amp * 2.2).astype(np.float32)


def claps(m, t0, t1, beat=0.5, amp=0.05, seed=0, people=6):
    """a crowd clapping on the beat (a little loose)"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        for p in range(people):
            place(m, clap(amp * r.uniform(0.5, 1.0), seed=int(t * 100) + p), t + r.uniform(-0.025, 0.025), pan=r.uniform(-0.6, 0.6))
        t += beat


def hit(amp=0.22, seed=0):
    """a polo stick hitting the wooden ball: a hard dry knock"""
    r = np.random.default_rng(seed)
    n = int(0.16 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 700, 3600) * np.exp(-t * 48)
    tone = np.sin(2 * np.pi * 820 * t) * np.exp(-t * 30) + 0.5 * np.sin(2 * np.pi * 1340 * t) * np.exp(-t * 40)
    return ((x * 1.4 + tone * 0.8) * amp).astype(np.float32)


def cheer(dur=1.8, amp=0.05, seed=0):
    """a happy crowd: open voices and claps"""
    return war_cry(dur, amp=amp, seed=seed, voices=10)


def gallop_drums(m, t0, t1, amp=0.12, step=0.3, f=(70, 60)):
    for i, t in enumerate(np.arange(t0, t1, step)):
        place(m, drum(dur=0.45, f0=f[i % 2], amp=amp, noise=0.1), t)


def music(m):
    # S1 0-6.4: the polo game: galloping drums, a bright tanbur, the hit, Khosrow's laugh
    gallop_drums(m, 0.2, HOOK_HIT, amp=0.11)
    tanbur(m, [(0, 0), (2, 0.3), (4, 0.6), (5, 0.9), (7, 1.2)], 0.3, amp=0.09, step=0.55)
    place(m, drum(dur=1.4, f0=52, amp=0.35, noise=0.2), HOOK_HIT)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.2, amp=0.045, a=0.3, r=1.6, bright=6), HOOK_HIT)
    tanbur(m, [(4, 0), (5, 0.25), (7, 0.5), (5, 0.9), (4, 1.2)], HOOK_HIT + 1.8, amp=0.08, step=0.6)
    # S2 6.4-11.0: title
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.4)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.4)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 4.4, amp=0.06, a=0.4, r=1.6, bright=5), 6.4)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 6.6, amp=0.2, low=True, step=0.55)
    ney(m, KTHEME, 6.8, amp=0.035, step=0.62)
    # S3 11.0-49.4: the crowning (a royal chord, the theme), Bahram's camp (low drums, a dark drone), his boast (a hard drum), the hall at
    # night (a low pad, a ney), the counsellor's advice (a held chord), the flight (quick drums, a drone)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.2, amp=0.05, a=0.6, r=1.2, bright=6), CROWN)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (7, 1.8), (5, 2.4), (4, 2.8), (2, 3.4)], CROWN + 0.4, amp=0.1, step=0.6)
    place(m, bell(440, 2.4, 0.03), CROWN + 1.0)
    place(m, drone(34.65, 12.0, amp=0.07, a=0.6, r=1.0), CAMP)
    for i, t in enumerate(np.arange(CAMP + 0.2, NIGHT_HALL - 0.4, 1.0)):
        place(m, drum(dur=1.0, f0=50, amp=0.16 + (0.08 if i % 4 == 0 else 0), noise=0.2), t)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.6, amp=0.035, a=1.0, r=1.0, bright=4), BAHRAM_T)
    place(m, drum(dur=2.0, f0=44, amp=0.55, noise=0.3), BAHRAM_T + 4.4)
    place(m, drone(36.71, 9.4, amp=0.05, a=1.0, r=1.0), NIGHT_HALL)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 9.2, amp=0.035, a=1.0, r=1.2, bright=4), NIGHT_HALL)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.6)], NIGHT_HALL + 0.4, amp=0.026, step=0.9)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.6, amp=0.04, a=0.8, r=1.4, bright=5), GO_T)
    ney(m, KTHEME_LOW, GO_T + 0.6, amp=0.026, step=0.6)
    place(m, drone(34.65, 6.6, amp=0.07, a=0.4, r=1.6), FLIGHT)
    gallop_drums(m, FLIGHT + 0.3, FLIGHT + 5.4, amp=0.09, step=0.36, f=(62, 54))
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.0, amp=0.035, a=1.0, r=1.6, bright=4), FLIGHT + 0.4)
    # S4 49.4-84.0: Armenia (a warm tanbur), the hunt (Khosrow's theme), the meeting (a shimmer, the love theme), the feast (a daf, claps),
    # Mahin Banu's warning (a soft pad), Shirin's answer (a light turn)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.0, amp=0.04, a=0.8, r=1.4, bright=6), HOME)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (4, 1.6), (2, 2.0), (4, 2.6), (5, 3.0), (7, 3.4)], HOME + 0.3, amp=0.08, step=0.6)
    ney(m, KTHEME, HUNT + 0.3, amp=0.032, step=0.6)
    place(m, pad([shur(0), shur(2), shur(4)], 4.4, amp=0.035, a=0.8, r=1.2, bright=5), HUNT)
    shimmer(m, SEES + 0.6, 2.6, amp=0.014, seed=4001, base=1320.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 11.8, amp=0.045, a=0.8, r=1.8, bright=6), SEES + 0.4)
    ney(m, LTHEME, SHIRIN_Q + 0.2, amp=0.034, step=0.62)
    place(m, bell(880, 2.6, 0.03), AT_LAST + 2.0)
    for i, t in enumerate(np.arange(FEAST + 0.2, BANU_T - 0.2, 0.5)):
        place(m, drum(dur=0.35, f0=90 if i % 4 == 0 else 160, amp=0.12 if i % 4 == 0 else 0.06, noise=0.3), t)
    tanbur(m, [(0, 0), (2, 0.25), (4, 0.5), (5, 0.75), (4, 1.0), (2, 1.25), (4, 1.5), (5, 1.75), (7, 2.0), (5, 2.5), (4, 3.0)], FEAST + 0.3, amp=0.09, step=1.0)
    place(m, pad([shur(0), shur(2), shur(4)], 5.4, amp=0.035, a=0.8, r=1.2, bright=5), BANU_T)
    ney(m, [(2, 0, 0.8), (3, 0.8, 0.6), (4, 1.4, 1.4)], BANU_T + 1.0, amp=0.024, step=0.8)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.4, amp=0.04, a=0.4, r=1.4, bright=6), PROMISE)
    tanbur(m, [(4, 0), (5, 0.3), (7, 0.6)], PROMISE + 1.6, amp=0.07, step=0.5)
    # S5 84.0-102.0: the polo game: galloping drums, a lively tanbur, the cheer, the strike, the laugh, the dare
    gallop_drums(m, POLO + 0.2, CHEER, amp=0.09)
    tanbur(m, [(0, 0), (2, 0.25), (4, 0.5), (5, 0.75), (7, 1.0), (5, 1.5), (4, 1.75), (2, 2.0), (4, 2.5), (5, 3.0), (7, 3.5), (9, 4.0)], POLO + 0.4,
           amp=0.08, step=1.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 6.0, amp=0.035, a=0.6, r=1.0, bright=6), POLO)
    gallop_drums(m, STRIKE, STRIKE + STRIKE_HIT, amp=0.12, step=0.25)
    place(m, drum(dur=1.6, f0=50, amp=0.45, noise=0.25), STRIKE + STRIKE_HIT)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.0, amp=0.05, a=0.2, r=1.6, bright=7), STRIKE + STRIKE_HIT)
    tanbur(m, [(4, 0), (5, 0.25), (7, 0.5), (9, 0.75), (7, 1.25)], STRIKE + STRIKE_HIT + 0.2, amp=0.1, step=0.6)
    tanbur(m, [(4, 0), (5, 0.3), (4, 0.6), (7, 1.0)], CATCH + 1.2, amp=0.09, step=0.55)
    gallop_drums(m, CATCH + 2.4, EVENING - 0.2, amp=0.08)
    # S6 102.0-139.2: night (a soft pad, the love theme), the condition (a held chord), "Then I'll go to Rome" (a low drum), dawn (Khosrow's
    # theme low), the farewell (the love theme), the far rider (drums), the end card
    place(m, drone(36.71, 16.0, amp=0.04, a=1.2, r=1.2), EVENING)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 10.0, amp=0.035, a=1.2, r=1.4, bright=5), EVENING)
    ney(m, LTHEME, EVENING + 0.4, amp=0.03, step=0.62)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.0, amp=0.035, a=1.0, r=1.4, bright=4), GO_WIN)
    place(m, bell(660, 2.6, 0.025), GO_WIN + 4.4)
    place(m, drum(dur=1.8, f0=46, amp=0.4, noise=0.25), ROME + 0.2)
    place(m, drone(34.65, 4.0, amp=0.06, a=0.2, r=1.6), ROME)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.4, amp=0.04, a=1.4, r=1.6, bright=5), DAWN)
    ney(m, KTHEME_LOW, DAWN + 0.4, amp=0.032, step=0.62)
    ney(m, LTHEME, COME_BACK + 0.2, amp=0.03, step=0.6)
    place(m, drone(36.71, 4.2, amp=0.05, a=1.0, r=1.0), FAR)
    for t in np.arange(FAR + 0.4, END_CARD, 1.0):
        place(m, drum(dur=0.9, f0=56, amp=0.12, noise=0.12), t)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: the polo field: galloping, the crowd, the hit
    hooves(s, 0.0, HOOK_HIT + 1.4, step=0.3, amp=0.06, pan=0.1, seed=4100, gallop=True)
    place(s, murmur(6.4, amp=0.012, seed=4101), 0.0)
    place(s, hit(0.24, seed=4102), HOOK_HIT, pan=0.1)
    place(s, cheer(1.6, amp=0.03, seed=4103), HOOK_HIT + 0.3, pan=-0.2)
    hooves(s, 3.4, 6.4, step=0.36, amp=0.03, pan=0.3, seed=4104, gallop=True)
    # S2: Mada'in at dusk: wind
    place(s, noise_bed(4.6, amp=0.012, lo=200, hi=1400, lfo=0.2, seed=4110), 6.4)
    # S3: the hall (a quiet crowd), the camp (wind, banners, a horse), night (crickets, a lamp), the flight (hooves, a far army)
    place(s, murmur(5.0, amp=0.012, seed=4120), CROWN + 0.2)
    place(s, noise_bed(12.2, amp=0.02, lo=200, hi=2400, lfo=0.4, seed=4121), CAMP)
    for t in (CAMP + 1.4, CAMP + 3.6, BAHRAM_T + 1.2):
        place(s, flap(0.03, seed=int(t * 10), dur=0.8), t, pan=0.3)
    place(s, snort(amp=0.04, seed=4122), CAMP + 2.4, pan=-0.4)
    crickets(s, NIGHT_HALL, FLIGHT, amp=0.004, seed=4123)
    place(s, crackle(14.4, amp=0.012, seed=4124), NIGHT_HALL)
    place(s, noise_bed(6.6, amp=0.016, lo=200, hi=1600, lfo=0.3, seed=4125), FLIGHT)
    hooves(s, FLIGHT + 0.2, HOME - 0.4, step=0.34, amp=0.05, pan=-0.2, seed=4126, gallop=True)
    place(s, murmur(6.0, amp=0.008, seed=4127), FLIGHT + 0.4)
    # S4: Armenia: birds, a breeze; the hunt (hooves, the falcon); the riders; the feast (talk, claps)
    place(s, noise_bed(21.2, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=4130), HOME)
    for k, t in enumerate((50.0, 52.4, 55.6, 58.0, 61.4, 64.6, 68.4)):
        place(s, chirp(3100 + 260 * (k % 4), amp=0.012), t, pan=0.4 - 0.12 * k)
    hooves(s, HUNT, SEES + 0.6, step=0.42, amp=0.035, pan=0.2, seed=4131)
    place(s, falcon(0.04, seed=4132), HUNT + 1.4, pan=0.4)
    hooves(s, SEES, SEES + 1.6, step=0.42, amp=0.03, pan=-0.3, seed=4133)
    place(s, snort(amp=0.04, seed=4134), SEES + 1.6, pan=-0.3)
    place(s, murmur(9.8, amp=0.014, seed=4135), FEAST)
    place(s, laugh(1.6, amp=0.02, seed=4136, voices=4), FEAST + 1.4, pan=0.3)
    claps(s, FEAST + 0.2, BANU_T - 0.4, beat=0.5, amp=0.03, seed=4137, people=5)
    crickets(s, FEAST, POLO, amp=0.004, seed=4138)
    # S5: the polo field: galloping, the crowd, the hit, cheers
    place(s, murmur(18.0, amp=0.014, seed=4140), POLO)
    hooves(s, POLO + 0.2, CHEER, step=0.3, amp=0.05, pan=0.0, seed=4141, gallop=True)
    place(s, cheer(1.6, amp=0.03, seed=4142), CHEER + 0.2, pan=-0.3)
    hooves(s, STRIKE, STRIKE + STRIKE_HIT + 1.2, step=0.28, amp=0.06, pan=0.1, seed=4143, gallop=True)
    place(s, hit(0.24, seed=4144), STRIKE + STRIKE_HIT, pan=0.1)
    place(s, cheer(2.0, amp=0.04, seed=4145), STRIKE + STRIKE_HIT + 0.5, pan=-0.2)
    claps(s, STRIKE + STRIKE_HIT + 0.6, STRIKE + STRIKE_HIT + 2.6, beat=0.25, amp=0.03, seed=4146, people=6)
    hooves(s, WHO, CATCH, step=0.36, amp=0.03, pan=0.3, seed=4147, gallop=True)
    hooves(s, CATCH + 2.4, EVENING - 0.2, step=0.3, amp=0.05, pan=0.4, seed=4148, gallop=True)
    # S6: night (crickets, a breeze), dawn (birds), the ride away
    crickets(s, EVENING, DAWN, amp=0.006, seed=4150)
    place(s, noise_bed(20.2, amp=0.008, lo=300, hi=1400, lfo=0.15, seed=4151), EVENING)
    steps(s, ROME + 2.6, ROME + 4.0, step=0.5, amp=0.012, seed=4152, pan=0.3)
    for k, t in enumerate((122.8, 124.6, 127.4, 129.0, 131.6)):
        place(s, chirp(3200 + 260 * (k % 3), amp=0.011), t, pan=0.4 - 0.2 * k)
    hooves(s, DAWN + 0.2, COME_BACK, step=0.42, amp=0.04, pan=-0.3, seed=4153)
    place(s, snort(amp=0.035, seed=4154), DAWN + 0.6, pan=-0.3)
    hooves(s, FAR, END_CARD + 1.6, step=0.36, amp=0.03, pan=-0.2, seed=4155, gallop=True)


LINES = [("p4s5c", 3.8),
         ("p4s3a", 11.6), ("p4s3b", 16.8), ("p4s3c", 22.7), ("p4s3d", 28.9), ("p4s3e", 33.9), ("p4s3f", 38.2), ("p4s3g", 43.6),
         ("p4s4a", 49.9), ("p4s4b", 54.8), ("p4s4c", 59.6), ("p4s4d", 63.9), ("p4s4e", 67.2), ("p4s4f", 71.2), ("p4s4g", 75.4), ("p4s4h", 80.8),
         ("p4s5a", 84.5), ("p4s5b", 90.3), ("p4s5c", 95.8), ("p4s5d", 98.2),
         ("p4s6a", 102.6), ("p4s6b", 106.2), ("p4s6c", 112.3), ("p4s6d", 118.3), ("p4s6e", 122.6), ("p4s6f", 126.6), ("p4s6g", 130.4)]
if __name__ == "__main__":
    build(4, TOTAL, music, sfx, LINES, f'{AUDIO}/part04.wav')
    print('done')
