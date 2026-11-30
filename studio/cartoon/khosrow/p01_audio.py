"""Part 1 · Shapur the Painter — timing, music and sound.
Scene starts: s1 0 (hook: night on Mount Bisotun: a giant shape strikes the rock with a pick, sparks fly: "For you, Shirin… I will cut
this mountain!"), s2 6.8 (title: the great arch of Mada'in at sunrise), s3 11.4 (Mada'in by day; young Khosrow with his falcon; King
Hormoz on his throne; a farmer: "The prince's horse ate my field…"; "Khosrow! Is this true?" — "It's true, Father. I was wrong… I'm
sorry." — "Then pay him for everything. A king must be fair to everyone."; Khosrow gives him a purse), s4 46.0 (night: Khosrow asleep;
the dream: his grandfather Anushirvan in a garden of light: "So I bring you four gifts…": a wife sweet as sugar, a black horse, a throne
of gold, a musician; "Grandfather…? Wait!"), s5 68.6 (morning in the palace garden: Shapur the painter: "Her name is Shirin…"; he paints
her as he speaks; "And she rides a black horse, Shabdiz…" — "Then my dream was true!"), s6 103.0 ("I have never seen her… but I already
love her."; "Go and bring me her heart." — "With my brushes, my prince… I can do anything."; Shapur rides away at sunrise), end card
123.4 (NEXT PART · Three Portraits), end 128.6"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 128.6
S = {"s1": 0.0, "s2": 6.8, "s3": 11.4, "s4": 46.0, "s5": 68.6, "s6": 103.0}
END_CARD = 123.4
STRIKES = (0.9, 2.0, 5.6)      # the pick strikes the rock in the hook (absolute times)
CITY = 11.4                    # Mada'in by day
FALCON = 16.6                  # Khosrow close with his falcon
HALL = 19.8                    # King Hormoz on his throne
FARMER_IN = 26.0               # the farmer bows and complains
TRUE = 31.0                    # "Khosrow! Is this true?"
SORRY = 33.6                   # "It's true, Father. I was wrong… I'm sorry."
FAIR = 38.0                    # "Then pay him for everything…"
PURSE = 42.8                   # Khosrow gives the farmer a purse
NIGHT = 46.0                   # night: Khosrow asleep
DREAM = 50.0                   # the garden of light; Anushirvan
GIFTS = 54.0                   # "So I bring you four gifts."
VISION = 56.2                  # a veiled figure in golden light; a black horse runs through the light
THRONE = 60.6                  # "…a throne of gold… and a musician…"
WAKE = 64.8                    # Anushirvan fades: "Grandfather…? Wait!"
GARDEN = 68.6                  # morning: the palace garden, Shapur painting
SHIRIN = 79.0                  # Shapur: "Sweet as sugar? I know her! Her name is Shirin."
PAINT = 89.2                   # the portrait being painted: "Her face is like the moon…"
SHABDIZ = 95.2                 # "And she rides a black horse, Shabdiz…"
TRUE_DREAM = 99.8              # "Then my dream was true!"
LOVE = 103.0                   # "I have never seen her… but I already love her."
GO = 107.0                     # "Go and bring me her heart."
BRUSHES = 111.4                # Shapur: "With my brushes, my prince…"
RIDE = 115.2                   # Shapur rides away at sunrise
def coins(m, t, amp=0.03, seed=0, n=7):
    """a purse of gold coins: a short bright jingle (as in Leyli & Majnun part 5)"""
    r = np.random.default_rng(seed)
    for k in range(n):
        place(m, bell(r.uniform(2600, 4200), 0.35, amp * r.uniform(0.5, 1.0)), t + r.uniform(0, 0.25), pan=r.uniform(-0.3, 0.3))


KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme


def music(m):
    # S1 0-6.8: night on the mountain: a low drone, a dark pad, a drum on each strike
    place(m, drone(36.71, 6.8, amp=0.07, a=0.6, r=1.0), 0.0)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 6.4, amp=0.05, a=0.8, r=1.4, bright=4), 0.2)
    for t in STRIKES:
        place(m, drum(dur=1.6, f0=46, amp=0.5, noise=0.25), t)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.6)], 3.0, amp=0.03, step=0.9)
    # S2 6.8-11.4: title: a big drum, the tanbur, Khosrow's theme
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.8)
    place(m, drone(36.71, 4.8, amp=0.09, a=0.2, r=1.4), 6.8)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.6, amp=0.06, a=0.4, r=1.6, bright=6), 6.8)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 7.0, amp=0.2, low=True, step=0.55)
    ney(m, KTHEME, 7.4, amp=0.04, step=0.62)
    # S3 11.4-46.0: the city by day (a bright tanbur), the court (drums, a solemn pad), the farmer, the father's judgement
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.0, amp=0.04, a=1.0, r=1.4, bright=6), CITY)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (2, 1.5), (5, 2.0), (4, 2.5), (2, 3.0), (0, 3.6), (2, 4.2), (4, 4.8), (5, 5.4), (4, 6.0)], CITY + 0.3,
           amp=0.09, step=0.6)
    for t in np.arange(HALL, FARMER_IN, 1.2):
        place(m, drum(dur=0.9, f0=64, amp=0.14, noise=0.12), t)
    place(m, drone(36.71, 6.2, amp=0.05, a=0.8, r=1.0), HALL)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 6.0, amp=0.04, a=1.0, r=1.2, bright=5), HALL)
    place(m, drone(36.71, 12.0, amp=0.04, a=1.0, r=1.4), FARMER_IN)
    tanbur(m, [(2, 0), (1, 0.8), (0, 1.6)], FARMER_IN + 0.3, amp=0.05, step=1.0)
    place(m, drum(dur=1.4, f0=52, amp=0.35, noise=0.2), TRUE)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.035, a=1.0, r=1.4, bright=4), SORRY)
    place(m, pad([shur(0), shur(2), shur(4)], 8.0, amp=0.04, a=1.2, r=1.8, bright=5), FAIR)
    tanbur(m, [(0, 0), (2, 0.6), (4, 1.2), (2, 2.0), (0, 2.8)], PURSE + 0.2, amp=0.08, step=0.6)
    # S4 46.0-68.6: night; the dream: bells of light, a bright pad, the ney; hoofbeats of the black horse; it fades
    place(m, drone(36.71, 4.2, amp=0.04, a=1.0, r=1.0), NIGHT)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.0, amp=0.03, a=1.0, r=1.2, bright=4), NIGHT)
    shimmer(m, NIGHT + 2.4, 2.4, amp=0.014, seed=101)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 14.8, amp=0.05, a=1.0, r=2.0, bright=6), DREAM)
    place(m, drone(73.42, 14.6, amp=0.03, a=1.0, r=1.8), DREAM)
    shimmer(m, DREAM, 3.0, amp=0.012, seed=102, base=1320.0)
    ney(m, KTHEME, DREAM + 0.6, amp=0.03, step=0.7)
    shimmer(m, VISION, 2.0, amp=0.012, seed=103, base=1320.0)
    tanbur(m, [(4, 0), (5, 0.4), (7, 0.8), (5, 1.2), (4, 1.6)], THRONE + 1.8, amp=0.07, step=0.5)
    shimmer(m, WAKE, 3.0, amp=0.014, seed=104)
    place(m, bell(440, 3.0, 0.04), WAKE + 2.8)
    # S5 68.6-103.0: the palace garden in the morning: a light tanbur, the ney when he speaks of her, a rising line for Shabdiz
    place(m, pad([shur(0), shur(2), shur(4)], 10.4, amp=0.035, a=1.2, r=1.6, bright=5), GARDEN)
    tanbur(m, [(0, 0), (2, 0.6), (1, 1.2), (2, 1.8), (4, 2.4), (2, 3.0), (0, 3.6)], GARDEN + 0.4, amp=0.07, step=0.7)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 10.2, amp=0.04, a=1.0, r=1.8, bright=6), SHIRIN)
    ney(m, LTHEME, SHIRIN + 2.4, amp=0.03, step=0.7)
    ney(m, [(0, 0, 0.8), (2, 0.8, 0.8), (4, 1.6, 1.2), (3, 2.8, 0.6), (2, 3.4, 1.6)], PAINT + 0.4, amp=0.035, step=0.8)
    for t in np.arange(SHABDIZ + 0.4, SHABDIZ + 4.0, 0.36):
        place(m, drum(dur=0.5, f0=70, amp=0.1, noise=0.1), t)
    tanbur(m, [(0, 0), (2, 0.3), (4, 0.6), (5, 0.9), (7, 1.2)], SHABDIZ + 2.6, amp=0.08, step=0.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.4, amp=0.05, a=0.4, r=1.6, bright=6), TRUE_DREAM)
    # S6 103.0-128.6: love; the errand; the ride at sunrise; the end card
    place(m, pad([shur(0), shur(2), shur(4)], 8.0, amp=0.04, a=1.2, r=1.8, bright=5), LOVE)
    ney(m, LTHEME, LOVE + 0.4, amp=0.035, step=0.62)
    place(m, drone(36.71, 8.2, amp=0.045, a=1.0, r=1.4), GO)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.6)], BRUSHES + 0.4, amp=0.08, step=0.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.2, amp=0.05, a=1.0, r=2.0, bright=6), RIDE)
    tanbur(m, [(0, 0), (0, 0.4), (2, 0.8), (4, 1.2), (5, 1.6), (4, 2.0), (2, 2.4), (4, 2.8), (5, 3.2), (7, 3.6)], RIDE + 0.4, amp=0.1, step=0.6)
    ney(m, KTHEME, RIDE + 2.8, amp=0.04, step=0.62)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: wind on the mountain, the pick on the rock, the call's echo
    place(s, noise_bed(6.8, amp=0.03, lo=200, hi=1600, lfo=0.2, seed=1000), 0.0)
    for k, t in enumerate(STRIKES):
        place(s, strike(0.3, seed=1001 + k), t, pan=0.2)
    # S2: morning air, birds
    place(s, noise_bed(4.6, amp=0.015, lo=300, hi=2000, lfo=0.2, seed=1010), 6.8)
    for k, t in enumerate((7.6, 7.9, 9.4)):
        place(s, chirp(3000 + 300 * k, amp=0.012), t, pan=0.4 - 0.3 * k)
    # S3: the city (murmur, steps), the falcon, the hall (a big quiet room), the purse
    place(s, murmur(5.2, amp=0.02, seed=1020), CITY)
    steps(s, CITY + 0.4, CITY + 5.0, step=0.45, amp=0.01, seed=1021, pan=-0.3)
    place(s, falcon(0.04, seed=1022), FALCON + 0.4, pan=0.3)
    place(s, flap(0.03, seed=1023, dur=0.6), FALCON + 2.4, pan=0.3)
    place(s, noise_bed(26.2, amp=0.008, lo=150, hi=900, lfo=0.1, seed=1024), HALL)
    steps(s, FARMER_IN, FARMER_IN + 1.0, step=0.5, amp=0.012, seed=1025, pan=0.3)
    place(s, rustle(0.016, 0.6, seed=1026), FARMER_IN + 0.9)
    steps(s, PURSE, PURSE + 1.0, step=0.45, amp=0.012, seed=1027, pan=-0.2)
    coins(s, PURSE + 1.5, amp=0.03, seed=1028)
    # S4: night (crickets), the dream (a soft wind of light), the black horse's hooves
    crickets(s, NIGHT, DREAM, amp=0.004, seed=1030)
    place(s, noise_bed(14.8, amp=0.008, lo=400, hi=3000, lfo=0.2, seed=1031), DREAM)
    hooves(s, VISION + 2.2, VISION + 4.2, step=0.36, amp=0.05, pan=0.0, seed=1032, gallop=True)
    place(s, whoosh(1.2, amp=0.05, seed=1033), VISION + 2.6)
    # S5: the garden: birds, the water channel, a brush on wood
    place(s, river(34.4, 0.006, seed=1040), GARDEN)
    place(s, noise_bed(34.4, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=1041), GARDEN)
    for k, t in enumerate((69.0, 69.3, 72.4, 77.8, 83.1, 88.0, 93.4, 98.2)):
        place(s, chirp(3200 + 260 * (k % 4), amp=0.012), t, pan=0.5 - 0.12 * k)
    steps(s, GARDEN + 0.8, GARDEN + 3.2, step=0.5, amp=0.01, seed=1042, pan=0.4)
    for k in range(9):
        place(s, scrape(0.3, 0.012, seed=1043 + k), PAINT + 0.4 + k * 0.6, pan=0.1)
    # S6: the garden; then the ride: hooves at a gallop going away, wind, birds at sunrise
    place(s, river(12.2, 0.006, seed=1050), LOVE)
    place(s, noise_bed(13.4, amp=0.02, lo=250, hi=2000, lfo=0.25, seed=1051), RIDE)
    hooves(s, RIDE + 0.6, RIDE + 7.6, step=0.36, amp=0.05, pan=0.2, seed=1052, gallop=True)
    place(s, neigh(0.05, seed=1053), RIDE + 0.4, pan=0.2)
    for k, t in enumerate((116.0, 116.4, 119.2, 121.0)):
        place(s, chirp(3000 + 300 * (k % 3), amp=0.012), t, pan=-0.4 + 0.25 * k)


LINES = [("p1s1a", 2.6),
         ("p1s3a", 11.8), ("p1s3b", 16.8), ("p1s3c", 20.2), ("p1s3d", 26.4), ("p1s3e", 31.2), ("p1s3f", 33.9), ("p1s3g", 38.3),
         ("p1s4a", 46.4), ("p1s4b", 50.4), ("p1s4c", 54.2), ("p1s4d", 56.4), ("p1s4e", 60.8), ("p1s4f", 66.0),
         ("p1s5a", 69.0), ("p1s5b", 74.2), ("p1s5c", 79.2), ("p1s5d", 85.2), ("p1s5e", 89.4), ("p1s5f", 95.4), ("p1s5g", 100.0),
         ("p1s6a", 103.3), ("p1s6b", 107.2), ("p1s6c", 111.6), ("p1s6d", 116.0)]
if __name__ == "__main__":
    build(1, TOTAL, music, sfx, LINES, f'{AUDIO}/part01.wav')
    print('done')
