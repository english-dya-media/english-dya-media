"""Part 6 · The Letters — timing, music and sound.
Scene starts: s1 0 (hook: the palm grove at dusk: Leyli stops by a palm: "Ten steps… I can't come one step closer."; Majnun: "Then stay
there. Just let me look at you."), s2 8.3 (title: Majnun on the dune at dusk with the letter, his gazelles round him), s3 12.9 (the old
messenger gives him Leyli's letter; her voice over the desert and over her hand writing it by lamplight; "Old man… do you have a pen?"),
s4 40.4 (Majnun's hand writes the answer on the sand; his voice over Leyli reading it in her garden; she asks the old man to bring him to
the palm grove), s5 63.2 (the meeting at sunset: ten steps; the poem; "Goodbye, Majnun"; she goes home in tears), s6 94.4 (Salam of
Baghdad comes to Majnun in the desert and stays to listen), s7 116.0 (night in Ibn Salam's tent: the maid runs in: "Ibn Salam was sick
with fever… and now he has died."), end card 129.0, end 134.2"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from lsfx import *

TOTAL = 134.2
S = {"s1": 0.0, "s2": 8.3, "s3": 12.9, "s4": 40.4, "s5": 63.2, "s6": 94.4, "s7": 116.0}
END_CARD = 129.0
HAND = 13.6             # s3: the old man holds out the letter, Majnun takes it
OPEN = 17.1             # Majnun unrolls it: Leyli's voice
QUILL = 23.6            # Leyli's hand writing by lamplight
STILL_YOURS = 28.1      # "Be patient, my love. I am still yours."
PEN = 33.0              # "Old man… do you have a pen?"
WRITE = 40.4            # Majnun's hand writes the answer
GARDEN = 44.8           # Leyli reads it in her garden
ASK = 54.4              # "Old man, bring him to the palm grove…"
MEET = 63.2             # the palm grove at sunset
TEN = 69.3              # "Ten steps…"
POEM = 78.0             # "When you are near, the desert is a garden."
BYE = 86.3              # "I have to go… Goodbye, Majnun."
AWAY = 89.2             # she walks away in tears
SALAM = 94.4            # Salam of Baghdad comes over the dunes
STAYS = 110.6           # the two sit at dusk
NIGHT = 116.0           # night in Ibn Salam's tent
RUN = 120.1             # the maid runs in
NEWS = 122.3            # "Ibn Salam was sick with fever… and now he has died."
SHOCK = 127.3           # Leyli's face


def scratch(m, t0, t1, amp=0.02, seed=0, pan=0.1):
    """a reed pen on paper: short dry strokes"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        d = r.uniform(0.08, 0.3)
        n = int(d * SR); tt = np.arange(n) / SR
        x = bandpass(r.standard_normal(n).astype(np.float32), 2200, 7000) * np.sin(np.pi * tt / d) ** 1.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * tt))
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t, pan=pan)
        t += d + r.uniform(0.04, 0.22)


def paper(amp=0.03, seed=0, dur=0.6):
    """a sheet of paper unrolled or folded: a crisp crackle"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 1800, 8000)
    g = (r.random(n) < 0.004).astype(np.float32)
    g = np.convolve(g, np.exp(-np.arange(400) / 60), "same")
    return (x * (0.35 + 1.6 * g) * env(n, 0.05, 0.2) * amp * 2).astype(np.float32)


def leaves(dur, amp=0.012, seed=0):
    """palm fronds moving in a soft wind"""
    return noise_bed(dur, amp=amp, lo=1500, hi=7000, lfo=0.35, seed=seed)


def panting(m, t0, t1, amp=0.02, seed=0, rate=0.5):
    """quick breaths after running (as in part 5)"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        n = int(0.26 * SR); tt = np.arange(n) / SR
        x = bandpass(r.standard_normal(n).astype(np.float32), 600, 3000) * np.sin(np.pi * tt / 0.26) ** 2
        place(m, (x * amp * r.uniform(0.7, 1.0)).astype(np.float32), t, pan=0.2)
        t += rate * r.uniform(0.85, 1.15)


def music(m):
    # S1 0-8.3: the palm grove at sunset: a low drone, the ney's love theme, a slow heartbeat under "ten steps"
    place(m, drone(36.71, 8.3, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 7.8, amp=0.04, a=1.0, r=1.6, bright=4), 0.2)
    ney(m, LTHEME, 0.6, amp=0.035, step=0.7)
    heartbeat(m, 1.2, 5.0, bpm=60, amp=0.08)
    # S2 8.3-12.9: title: a drum, the tanbur, the theme
    place(m, drum(dur=2.8, f0=44, amp=0.75, noise=0.35), 8.3)
    place(m, drone(36.71, 4.8, amp=0.09, a=0.2, r=1.4), 8.3)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.6, amp=0.06, a=0.4, r=1.6, bright=5), 8.3)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], 8.6, amp=0.18, low=True, step=0.6)
    ney(m, LTHEME, 8.9, amp=0.04, step=0.62)
    # S3 12.9-40.4: the letter; her voice; his answer begins
    place(m, drone(36.71, 4.4, amp=0.045, a=1.0, r=1.0), 12.9)
    tanbur(m, [(2, 0), (1, 0.8), (0, 1.6)], 13.2, amp=0.06, step=1.0)
    shimmer(m, OPEN - 0.1, 2.6, amp=0.016, seed=61)
    place(m, pad([shur(0), shur(2), shur(4)], 11.0, amp=0.04, a=1.2, r=2.0, bright=5), OPEN)
    ney(m, LTHEME, OPEN + 0.8, amp=0.035, step=0.8)
    place(m, drone(36.71, 15.0, amp=0.045, a=1.2, r=1.6), QUILL)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.035, a=1.0, r=1.4, bright=4), QUILL)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.0, amp=0.045, a=1.0, r=2.0, bright=5), STILL_YOURS)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.6)], STILL_YOURS + 1.2, amp=0.04, step=0.8)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (4, 1.6)], PEN - 0.2, amp=0.08, step=0.5)
    place(m, pad([shur(0), shur(2), shur(4)], 6.0, amp=0.035, a=0.8, r=1.6, bright=5), PEN + 1.0)
    # S4 40.4-63.2: his answer (written on the sand, read in her garden); she asks for a meeting
    place(m, drone(36.71, 14.0, amp=0.045, a=1.0, r=1.6), WRITE)
    ney(m, LTHEME, WRITE + 0.6, amp=0.035, step=0.75)
    place(m, pad([shur(0), shur(2), shur(4)], 9.0, amp=0.035, a=1.4, r=2.0, bright=5), GARDEN)
    tanbur(m, [(0, 0), (1, 0.6), (2, 1.2), (1, 2.0), (0, 2.8)], GARDEN + 0.4, amp=0.06, step=0.9)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (1, 2.6, 0.8), (0, 3.4, 2.0)], 50.2, amp=0.035, step=0.8)
    place(m, drone(36.71, 9.0, amp=0.045, a=1.0, r=1.6), ASK)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.6, amp=0.04, a=1.0, r=2.4, bright=5), ASK)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], 59.9, amp=0.08, step=0.6)
    # S5 63.2-94.4: the meeting at sunset
    place(m, drone(36.71, 6.0, amp=0.05, a=1.4, r=1.0), MEET)
    tanbur(m, [(2, 0), (1, 0.8), (0, 1.6), (1, 2.6), (0, 3.4)], MEET + 0.4, amp=0.06, step=1.0)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 8.6, amp=0.04, a=0.6, r=1.6, bright=4), TEN - 0.2)
    heartbeat(m, TEN, 77.4, bpm=60, amp=0.08)
    place(m, drone(36.71, 16.0, amp=0.05, a=1.0, r=2.0), 77.6)
    place(m, pad([shur(0), shur(2), shur(4), shur(0, 1)], 8.0, amp=0.04, a=1.4, r=2.0, bright=5), POEM)
    ney(m, LTHEME, POEM + 0.4, amp=0.04, step=0.75)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (1, 2.6, 0.8), (0, 3.4, 2.4)], 82.2, amp=0.04, step=0.8)
    place(m, drum(dur=1.8, f0=46, amp=0.3, noise=0.3), BYE)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.0, amp=0.045, a=1.0, r=2.4, bright=4), BYE)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.6)], AWAY + 0.6, amp=0.045, step=0.9)
    # S6 94.4-116.0: Salam of Baghdad
    place(m, drone(36.71, 10.0, amp=0.04, a=1.0, r=1.4), SALAM)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.5), (1, 3.0), (0, 3.5)], SALAM + 0.4, amp=0.07, step=0.6)
    tanbur(m, [(0, 0), (1, 0.6), (2, 1.2), (1, 2.0), (0, 2.8)], 104.4, amp=0.06, step=0.8)
    place(m, pad([shur(0), shur(2), shur(4)], 6.4, amp=0.035, a=1.0, r=1.6, bright=5), 104.4)
    place(m, drone(36.71, 5.4, amp=0.045, a=1.0, r=1.6), STAYS)
    ney(m, LTHEME, STAYS + 0.4, amp=0.035, step=0.7)
    # S7 116.0-134.2: night; the news; the end card
    place(m, drone(36.71, 4.2, amp=0.045, a=1.0, r=0.6), NIGHT)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.0, amp=0.03, a=1.0, r=1.0, bright=4), NIGHT)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 1.4)], NIGHT + 0.5, amp=0.03, step=0.8)
    place(m, drum(dur=1.4, f0=52, amp=0.35, noise=0.3), RUN + 0.1)
    heartbeat(m, NEWS - 0.2, SHOCK, bpm=84, amp=0.09)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.04, a=0.4, r=1.2, bright=4), NEWS)
    place(m, drum(dur=2.4, f0=42, amp=0.65, noise=0.35), SHOCK)
    place(m, drone(36.71, 2.0, amp=0.06, a=0.1, r=1.2), SHOCK)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: the grove at dusk: soft wind in the palms, the water, a few birds going to sleep
    place(s, noise_bed(8.3, amp=0.016, lo=250, hi=1800, lfo=0.2, seed=601), 0.0)
    place(s, leaves(8.3, 0.01, seed=602), 0.0)
    place(s, river(8.3, 0.012, seed=603), 0.0)
    for k, t in enumerate((0.8, 1.1, 3.9, 6.6)):
        place(s, chirp(2800 + 260 * k, amp=0.016), t, pan=0.4 - 0.25 * k)
    # S2: title: wind over the dunes
    place(s, noise_bed(4.6, amp=0.02, lo=300, hi=2000, lfo=0.2, seed=604), 8.3)
    place(s, sand_hiss(2.4, 0.02, seed=605), 9.6)
    # S3: dusk in the desert: wind; the old man's stick; paper; her lamp and her pen; the gazelles
    place(s, noise_bed(10.7, amp=0.02, lo=250, hi=1800, lfo=0.2, seed=610), 12.9)
    place(s, thud(0.02, f0=120, seed=611), 13.0, pan=0.3)
    place(s, paper(0.03, seed=612), HAND + 0.6)
    place(s, paper(0.035, seed=613, dur=0.8), OPEN)
    place(s, crackle(4.2, amp=0.01, rate=4, seed=614), QUILL)
    scratch(s, QUILL + 0.3, QUILL + 3.8, amp=0.016, seed=615)
    place(s, noise_bed(12.6, amp=0.02, lo=250, hi=1800, lfo=0.2, seed=616), 27.8)
    place(s, gust(2.4, 0.035, seed=617), STILL_YOURS + 0.6)
    place(s, sand_hiss(2.4, 0.016, seed=618), STILL_YOURS + 1.2)
    place(s, paper(0.025, seed=619), 32.2)
    place(s, rustle(0.02, 0.6, seed=620), 37.4)
    # S4: his pen on the paper; her garden by day: birds, water, leaves; the paper in her hands
    place(s, noise_bed(4.4, amp=0.018, lo=250, hi=1800, lfo=0.2, seed=630), WRITE)
    scratch(s, WRITE + 0.3, WRITE + 4.2, amp=0.018, seed=631)
    place(s, river(18.4, 0.012, seed=632), GARDEN)
    place(s, leaves(18.4, 0.01, seed=633), GARDEN)
    for k, t in enumerate((45.2, 45.5, 47.9, 51.0, 51.3, 55.6, 58.8, 61.2)):
        place(s, chirp(3000 + 220 * (k % 4), amp=0.016), t, pan=-0.4 + 0.2 * (k % 5))
    place(s, paper(0.025, seed=634), GARDEN + 0.2)
    steps(s, 54.2, 55.0, step=0.4, amp=0.012, seed=635, pan=0.3)
    # S5: the grove at sunset: wind in the palms, water, crickets; her steps in, a sob, her steps away
    place(s, noise_bed(31.2, amp=0.015, lo=250, hi=1800, lfo=0.2, seed=640), MEET)
    place(s, leaves(31.2, 0.01, seed=641), MEET)
    place(s, river(31.2, 0.01, seed=642), MEET)
    crickets(s, 72.0, 94.4, amp=0.004, seed=643)
    steps(s, MEET + 0.6, MEET + 3.2, step=0.55, amp=0.016, seed=644, pan=0.3)
    place(s, rustle(0.015, 0.6, seed=645), 85.6)
    steps(s, AWAY + 0.4, AWAY + 4.6, step=0.55, amp=0.014, seed=646, pan=0.4)
    for k, t in enumerate((65.0, 66.2, 91.0)):
        place(s, chirp(2900 + 300 * k, amp=0.012), t, pan=0.5 - 0.4 * k)
    # S6: the desert by day: wind, his steps, birds; dusk: wind, crickets
    place(s, noise_bed(16.2, amp=0.02, lo=300, hi=2200, lfo=0.18, seed=650), SALAM)
    steps(s, SALAM + 0.3, SALAM + 3.8, step=0.48, amp=0.02, seed=651, pan=0.4)
    steps(s, SALAM + 1.6, SALAM + 2.0, step=0.12, amp=0.015, seed=652, pan=-0.3)      # the gazelles look up
    for k, t in enumerate((95.2, 95.5, 101.0)):
        place(s, chirp(3000 + 300 * k, amp=0.016), t, pan=0.3 - 0.3 * k)
    place(s, rustle(0.02, 0.6, seed=653), 107.8)
    place(s, noise_bed(5.4, amp=0.018, lo=250, hi=1800, lfo=0.2, seed=654), STAYS)
    crickets(s, STAYS + 1.0, NIGHT, amp=0.004, seed=655)
    # S7: night in the tent: crickets, the lamp; running steps, the curtain; breath; Leyli's gasp
    crickets(s, NIGHT, END_CARD + 2.0, amp=0.005, seed=660)
    place(s, crackle(13.0, amp=0.008, rate=4, seed=661), NIGHT)
    steps(s, 119.0, RUN + 1.0, step=0.22, amp=0.03, seed=662, pan=0.5)
    place(s, flap(0.04, seed=663, dur=0.6), RUN + 0.2)
    panting(s, 121.7, NEWS, amp=0.02, seed=664)
    place(s, paper(0.025, seed=665), SHOCK + 0.5)


LINES = [("p6s1a", 0.3), ("p6s1b", 5.4),
         ("p6s3a", 13.4), ("p6s3b", OPEN + 0.2), ("p6s3c", 23.8), ("p6s3d", STILL_YOURS), ("p6s3e", PEN), ("p6s3f", 37.3),
         ("p6s4a", 41.0), ("p6s4b", 45.0), ("p6s4c", 50.0), ("p6s4d", ASK), ("p6s4e", 60.0),
         ("p6s5a", 63.7), ("p6s1a", TEN), ("p6s1b", 74.7), ("p6s5b", POEM), ("p6s5c", 81.9), ("p6s5d", BYE), ("p6s5e", 89.6),
         ("p6s6a", 94.9), ("p6s6b", 99.7), ("p6s6c", 104.6), ("p6s6d", 107.9), ("p6s6e", 111.0),
         ("p6s7a", 116.4), ("p6s7b", RUN + 0.2), ("p6s7c", NEWS)]
if __name__ == "__main__":
    build(6, TOTAL, music, sfx, LINES, f'{AUDIO}/part06.wav')
    print('done')
