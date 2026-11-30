"""Part 8 · At Her Grave — timing, music and sound.
Scene starts: s1 0 (hook: night at Leyli's grave, Majnun's hand on the headstone, his gazelles round him: "I'm here, Leyli. Don't be
afraid of the dark."), s2 6.6 (title: Leyli's grave under a palm at dusk, autumn leaves on it, a gazelle beside it), s3 11.2 (the
desert by day: Zayd comes to Majnun; "Leyli was very sick… and three nights ago, she died."; "That night, the moon was so sad… Now I
know why."; "Take me to her"), s4 43.4 (dusk: Majnun and Zayd walk over the dunes, the gazelles follow), s5 51.0 (the grave at dusk:
"Leyli… why didn't I come sooner?"; her mother comes with a lantern and keeps her promise: "She kept her love… to the end." — "So did
I, Leyli… so did I."; Zayd: "Come home with me"; "I'm staying here with her"; they leave him), s6 86.4 (night: "Every day, I wrote
your name in the sand…" — he writes it once more; "I'm tired, Leyli. Let me sleep here… beside you."; he lays his head on her grave
and closes his eyes; dawn: the gazelles keep watch), s7 110.6 (two graves under the palm, his friends with bowed heads: "Then his
friends buried him beside Leyli. At last, the two of them were together."), s8 117.0 (Zayd falls asleep by the graves and dreams: a
garden full of light; Leyli walks the ten steps to Majnun: "Majnun… now I can come closer." — "And no one will ever keep us apart
again."; they walk away together into the light: "Their lives were short… but their love has lived for more than a thousand years."),
end card 136.8 (NEXT STORY · Khosrow & Shirin), end 142.0"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from lsfx import *

TOTAL = 142.0
S = {"s1": 0.0, "s2": 6.6, "s3": 11.2, "s4": 43.4, "s5": 51.0, "s6": 86.4, "s7": 110.6, "s8": 117.0}
END_CARD = 136.8
DESERT = 11.2          # the desert by day: Zayd walks in over the dune
HELLO = 16.8           # Majnun close: "Zayd! My friend! Why is your face so sad?"
NEWS = 26.6            # Zayd: "Leyli was very sick… and three nights ago, she died."
SHOCK = 30.6           # Majnun hears it: the wind rises, tears
MOONLINE = 33.4        # "That night, the moon was so sad… Now I know why."
TAKE_ME = 39.6         # "Take me to her, Zayd. Please."
WALK = 43.4            # dusk: they walk over the dunes, the gazelles behind them
GRAVE = 51.0           # the grave at dusk
SOONER = 55.0          # Majnun close: "Leyli… why didn't I come sooner?"
MOTHER_IN = 58.8       # Leyli's mother comes with a lantern
WALK_IN = 2.0          # her walk to the foot of the grave (s)
KEPT = 67.9            # "She kept her love… to the end."
SO_DID_I = 70.8        # Majnun close: "So did I, Leyli… so did I."
ZAYD_GO = 75.8         # Zayd: "Come home with me, Majnun. It's getting dark."
STAY = 79.0            # "Go home, my friend. I'm staying here with her."
LEAVE = 82.8           # Zayd and the mother walk away; Majnun alone with his gazelles
NIGHT = 86.4           # night at the grave
WRITE = 89.8           # the insert: his finger writes «لیلی» in the moonlit sand
WRITE_T = (0.5, 2.9)   # the writing, from the start of the insert
TIRED = 94.0           # Majnun close: "I'm tired, Leyli. Let me sleep here… beside you."
SLEEP = 99.6           # he lays his head on the grave and closes his eyes
WATCH = 104.8          # dawn: the gazelles keep watch round the grave
BURIAL = 110.6         # two graves under the palm
DREAM = 117.0          # night: the two graves under the moon; Zayd asleep by the palm
ASLEEP = 119.4         # Zayd close, asleep; the light grows
LIGHT = 121.8          # the garden of light: Leyli walks the ten steps to Majnun
TOGETHER = 126.6       # the two of them side by side
AWAY = 130.0           # they walk away together into the light


def leaves_wind(dur, amp=0.014, seed=0):
    """dry autumn leaves moved by the wind (as in part 7)"""
    x = noise_bed(dur, amp=amp, lo=2000, hi=8000, lfo=0.6, seed=seed)
    r = np.random.default_rng(seed + 1)
    g = (r.random(len(x)) < 0.0025).astype(np.float32)
    g = np.convolve(g, np.exp(-np.arange(300) / 40), "same")[:, None]
    return (x * (0.6 + 1.4 * g)).astype(np.float32)


def sob(m, t, amp=0.02, seed=0, n=3):
    """a few soft breaths caught in crying (as in part 7)"""
    r = np.random.default_rng(seed)
    for k in range(n):
        d = r.uniform(0.18, 0.3)
        nn = int(d * SR); tt = np.arange(nn) / SR
        x = bandpass(r.standard_normal(nn).astype(np.float32), 500, 2400) * np.sin(np.pi * tt / d) ** 2
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t + k * r.uniform(0.32, 0.45), pan=0.05)


def finger_sand(m, t0, t1, amp=0.02, seed=0):
    """a finger drawn through dry sand: soft gritty strokes"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        d = r.uniform(0.25, 0.6)
        n = int(d * SR); tt = np.arange(n) / SR
        x = bandpass(r.standard_normal(n).astype(np.float32), 900, 5000) * np.sin(np.pi * tt / d) ** 1.2 * (0.7 + 0.3 * np.sin(2 * np.pi * 23 * tt))
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t, pan=0.15)
        t += d + r.uniform(0.03, 0.12)


def music(m):
    # S1 0-6.6: night at the grave: a low drone, a sad pad, the ney's lament
    place(m, drone(36.71, 6.6, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.2, amp=0.04, a=1.0, r=1.6, bright=4), 0.2)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.4)], 1.4, amp=0.035, step=0.9)
    # S2 6.6-11.2: title: a drum, the tanbur, the love theme
    place(m, drum(dur=2.8, f0=44, amp=0.75, noise=0.35), 6.6)
    place(m, drone(36.71, 4.8, amp=0.09, a=0.2, r=1.4), 6.6)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.6, amp=0.06, a=0.4, r=1.6, bright=5), 6.6)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], 6.9, amp=0.18, low=True, step=0.6)
    ney(m, LTHEME, 7.2, amp=0.04, step=0.62)
    # S3 11.2-43.4: the desert by day; Zayd's news; the silence after it; "the moon was so sad"; "take me to her"
    place(m, drone(36.71, 10.0, amp=0.045, a=1.4, r=1.4), DESERT)
    tanbur(m, [(0, 0), (2, 0.6), (1, 1.2), (0, 2.0), (1, 2.8), (0, 3.6)], DESERT + 0.6, amp=0.07, step=0.9)
    place(m, pad([shur(0), shur(2), shur(4)], 4.4, amp=0.03, a=0.8, r=1.6, bright=5), HELLO)
    place(m, drone(36.71, 8.6, amp=0.045, a=1.0, r=1.2), 21.2)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.2, amp=0.035, a=1.2, r=1.4, bright=4), 21.6)
    heartbeat(m, NEWS + 0.2, NEWS + 3.6, bpm=60, amp=0.06)
    place(m, drum(dur=3.0, f0=40, amp=0.5, noise=0.3), SHOCK)
    place(m, drone(36.71, 9.0, amp=0.06, a=0.1, r=2.4), SHOCK)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.6, amp=0.04, a=1.4, r=2.0, bright=4), SHOCK + 0.4)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.4)], MOONLINE + 2.2, amp=0.035, step=0.9)
    place(m, drone(36.71, 4.4, amp=0.05, a=0.6, r=1.4), TAKE_ME)
    tanbur(m, [(0, 0), (1, 0.8), (2, 1.6)], TAKE_ME + 0.4, amp=0.06, step=0.9)
    # S4 43.4-51.0: the walk at dusk: a slow walking tanbur, the ney
    place(m, drone(36.71, 7.8, amp=0.05, a=1.0, r=1.6), WALK)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 7.4, amp=0.035, a=1.2, r=1.8, bright=5), WALK + 0.2)
    tanbur(m, [(0, 0), (0, 0.5), (2, 1.0), (1, 1.5), (0, 2.0), (0, 2.5), (2, 3.0), (3, 3.5), (2, 4.0), (1, 4.5), (0, 5.0)], WALK + 0.3,
           amp=0.07, step=1.0)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (1, 2.6, 0.8), (0, 3.4, 2.0)], WALK + 2.6, amp=0.03, step=0.85)
    # S5 51.0-86.4: the grave at dusk; the mother; the promise kept (the love theme); "so did I"; they leave him
    place(m, drone(36.71, 8.0, amp=0.05, a=1.2, r=1.2), GRAVE)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 7.6, amp=0.04, a=1.2, r=1.6, bright=4), GRAVE + 0.3)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.0)], GRAVE + 0.8, amp=0.03, step=0.9)
    place(m, drone(36.71, 9.4, amp=0.045, a=1.0, r=1.2), MOTHER_IN)
    tanbur(m, [(0, 0), (1, 0.6), (2, 1.2), (1, 2.0), (0, 2.8)], MOTHER_IN + 0.3, amp=0.05, step=0.9)
    place(m, drone(36.71, 9.0, amp=0.05, a=1.0, r=2.0), KEPT - 1.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.4, amp=0.045, a=1.2, r=2.4, bright=5), KEPT - 0.4)
    ney(m, LTHEME, KEPT + 0.4, amp=0.04, step=0.62)
    place(m, pad([shur(0), shur(2), shur(4)], 5.0, amp=0.035, a=1.0, r=2.0, bright=5), SO_DID_I + 1.2)
    place(m, drone(36.71, 7.4, amp=0.045, a=1.0, r=1.4), ZAYD_GO)
    tanbur(m, [(2, 0), (1, 1.0), (0, 2.0)], ZAYD_GO + 0.4, amp=0.05, step=1.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.0, amp=0.035, a=1.0, r=1.4, bright=4), LEAVE)
    ney(m, [(4, 0, 1.2), (3, 1.2, 0.8), (2, 2.0, 0.8), (1, 2.8, 0.8), (0, 3.6, 2.2)], LEAVE - 0.2, amp=0.035, step=0.8)
    # S6 86.4-110.6: night; the name in the sand; "let me sleep here"; he closes his eyes; dawn, the gazelles keep watch
    place(m, drone(36.71, 7.4, amp=0.045, a=1.4, r=1.2), NIGHT)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 7.0, amp=0.03, a=1.6, r=1.6, bright=6), NIGHT + 0.4)
    shimmer(m, NIGHT + 0.8, 2.6, amp=0.01, seed=81)
    ney(m, [(0, 0, 1.0), (2, 1.0, 0.8), (1, 1.8, 0.8), (0, 2.6, 1.6)], WRITE + 0.4, amp=0.03, step=0.85)
    place(m, drone(36.71, 10.4, amp=0.045, a=1.0, r=1.6), TIRED)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 10.0, amp=0.035, a=1.2, r=2.0, bright=4), TIRED + 0.2)
    ney(m, LTHEME, TIRED + 1.0, amp=0.03, step=0.8)
    place(m, bell(220, 3.6, 0.045), SLEEP + 2.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 6.0, amp=0.04, a=1.6, r=2.0, bright=6), WATCH)
    place(m, drone(36.71, 6.0, amp=0.04, a=1.4, r=1.6), WATCH)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 2.0)], WATCH + 1.2, amp=0.03, step=0.8)
    # S7 110.6-117.0: two graves under the palm
    place(m, drone(36.71, 6.4, amp=0.045, a=1.0, r=1.4), BURIAL)
    place(m, pad([shur(0), shur(2), shur(4)], 6.0, amp=0.035, a=1.2, r=1.6, bright=5), BURIAL + 0.2)
    tanbur(m, [(0, 0), (2, 0.8), (4, 1.6), (3, 2.6), (2, 3.4), (0, 4.4)], BURIAL + 0.4, amp=0.06, step=1.0)
    # S8 117.0-142.0: the dream: bells of light, a bright pad, the love theme, warm and whole at last; the end card
    place(m, drone(36.71, 4.8, amp=0.04, a=1.0, r=1.0), DREAM)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.03, a=1.0, r=1.2, bright=4), DREAM)
    shimmer(m, ASLEEP + 0.4, 2.4, amp=0.014, seed=82)
    shimmer(m, LIGHT - 0.2, 4.0, amp=0.012, seed=83, base=1320.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.6, amp=0.05, a=1.0, r=2.0, bright=6), LIGHT - 0.2)
    place(m, drone(73.42, 8.4, amp=0.03, a=1.0, r=1.8), LIGHT)
    ney(m, LTHEME, LIGHT + 0.6, amp=0.04, step=0.62)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.5)], TOGETHER + 0.3, amp=0.06, step=0.6)
    place(m, pad([shur(0), shur(2), shur(4), shur(0, 1)], 7.2, amp=0.05, a=1.2, r=2.4, bright=6), AWAY)
    place(m, drone(36.71, 7.0, amp=0.05, a=1.4, r=2.0), AWAY)
    ney(m, [(0, 0, 0.8), (2, 0.8, 0.8), (4, 1.6, 1.4), (3, 3.0, 0.8), (2, 3.8, 1.8)], AWAY + 0.8, amp=0.035, step=0.8)
    shimmer(m, AWAY + 4.0, 3.0, amp=0.01, seed=84, base=1320.0)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: night at the grave: crickets, a soft wind
    crickets(s, 0.0, 6.6, amp=0.004, seed=800)
    place(s, noise_bed(6.6, amp=0.014, lo=200, hi=1200, lfo=0.15, seed=801), 0.0)
    # S2: title: wind, dry leaves
    place(s, noise_bed(4.6, amp=0.02, lo=250, hi=1800, lfo=0.25, seed=802), 6.6)
    place(s, leaves_wind(4.6, 0.012, seed=803), 6.6)
    # S3: the desert by day: wind, sand, a few birds far away; Zayd's steps; the wind rises when Majnun hears the news
    place(s, noise_bed(32.2, amp=0.018, lo=250, hi=1800, lfo=0.2, seed=810), DESERT)
    for k, t in enumerate((12.0, 12.3, 15.4, 19.8)):
        place(s, chirp(2900 + 260 * (k % 3), amp=0.01), t, pan=0.5 - 0.25 * k)
    steps(s, DESERT + 0.4, DESERT + 4.2, step=0.62, amp=0.012, seed=811, pan=0.4)
    place(s, sand_hiss(2.4, 0.012, seed=812), 14.0)
    place(s, gust(2.6, 0.04, seed=813), SHOCK + 0.1)
    place(s, sand_hiss(3.0, 0.016, seed=814), SHOCK + 0.4)
    sob(s, SHOCK + 1.2, amp=0.016, seed=815, n=3)
    steps(s, TAKE_ME + 0.2, TAKE_ME + 0.8, step=0.3, amp=0.01, seed=816, pan=-0.2)
    # S4: the walk: wind, their steps on the sand, the gazelles' small hooves, birds going home
    place(s, noise_bed(7.6, amp=0.02, lo=250, hi=1800, lfo=0.25, seed=820), WALK)
    steps(s, WALK + 0.2, WALK + 7.2, step=0.6, amp=0.012, seed=821, pan=0.1)
    steps(s, WALK + 0.5, WALK + 7.2, step=0.66, amp=0.009, seed=822, pan=-0.2)
    steps(s, WALK + 0.3, WALK + 7.2, step=0.24, amp=0.004, seed=823, pan=-0.5)
    wings(s, WALK + 1.4, n=5, amp=0.02, seed=824, pan=0.4)
    # S5: the grave at dusk: wind, then crickets as the evening comes; the mother's steps; Majnun's sobs
    place(s, noise_bed(35.4, amp=0.016, lo=200, hi=1400, lfo=0.18, seed=830), GRAVE)
    place(s, leaves_wind(8.0, 0.008, seed=831), GRAVE)
    sob(s, SOONER + 2.6, amp=0.016, seed=832, n=3)
    steps(s, MOTHER_IN, MOTHER_IN + WALK_IN, step=0.5, amp=0.012, seed=833, pan=0.4)
    place(s, creak(0.8, 0.012, seed=834), MOTHER_IN + WALK_IN + 0.1, pan=0.4)
    sob(s, KEPT + 2.4, amp=0.014, seed=835, n=2)
    sob(s, SO_DID_I + 2.0, amp=0.016, seed=836, n=3)
    crickets(s, 74.0, NIGHT, amp=0.003, seed=837)
    steps(s, LEAVE + 0.4, LEAVE + 3.2, step=0.55, amp=0.01, seed=838, pan=0.5)
    # S6: night: crickets, wind; the finger in the sand; dawn: birds
    crickets(s, NIGHT, WATCH, amp=0.004, seed=840)
    place(s, noise_bed(18.4, amp=0.014, lo=200, hi=1200, lfo=0.12, seed=841), NIGHT)
    finger_sand(s, WRITE + WRITE_T[0], WRITE + WRITE_T[1], amp=0.03, seed=842)
    place(s, sand_hiss(2.0, 0.008, seed=843), SLEEP + 1.0)
    place(s, noise_bed(5.8, amp=0.016, lo=250, hi=1600, lfo=0.2, seed=844), WATCH)
    for k, t in enumerate((105.6, 106.0, 107.4, 108.9, 109.2)):
        place(s, chirp(2900 + 300 * (k % 3), amp=0.012), t, pan=0.4 - 0.2 * k)
    # S7: wind, a few birds
    place(s, noise_bed(6.4, amp=0.016, lo=250, hi=1600, lfo=0.2, seed=850), BURIAL)
    for k, t in enumerate((111.2, 113.0, 115.4)):
        place(s, chirp(3000 + 300 * (k % 3), amp=0.01), t, pan=-0.3 + 0.3 * k)
    # S8: night (crickets), then the garden: water, birdsong, a soft breeze
    crickets(s, DREAM, LIGHT, amp=0.0035, seed=860)
    place(s, noise_bed(4.8, amp=0.012, lo=200, hi=1000, lfo=0.1, seed=861), DREAM)
    place(s, river(20.2, 0.007, seed=862), LIGHT)
    place(s, noise_bed(20.2, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=863), LIGHT)
    for k, t in enumerate((122.4, 122.7, 124.6, 127.8, 128.1, 131.2, 133.0, 133.3, 135.6)):
        place(s, chirp(3200 + 280 * (k % 4), amp=0.012), t, pan=0.5 - 0.15 * k)


LINES = [("p8s1a", 1.0),
         ("p8s3a", 11.6), ("p8s3b", 17.0), ("p8s3c", 21.5), ("p8s3d", 26.7), ("p8s3e", 33.7), ("p8s3f", 40.1),
         ("p8s4a", 44.0),
         ("p8s5a", 55.3), ("p8s5b", 61.2), ("p8s5c", 64.4), ("p8s5d", 67.9), ("p8s5e", 71.2), ("p8s5f", 76.0), ("p8s5g", 79.3),
         ("p8s6a", 87.0), ("p8s6b", 94.3), ("p8s6c", 100.6), ("p8s6d", 105.2),
         ("p8s7a", 111.0), ("p8s7b", 114.0),
         ("p8s8a", 117.4), ("p8s8b", 122.2), ("p8s8c", 126.9), ("p8s8d", 130.4)]
if __name__ == "__main__":
    build(8, TOTAL, music, sfx, LINES, f'{AUDIO}/part08.wav')
    print('done')
