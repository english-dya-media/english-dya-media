"""Part 7 · Autumn — timing, music and sound.
Scene starts: s1 0 (hook: night in Leyli's tent, the little oil lamp; Leyli, pale, on her pillows: "When he comes… tell him I kept my
love to the end."), s2 6.6 (title: Leyli in black sits by the water in her garden in autumn, the leaves falling), s3 11.2 (Leyli in
mourning in her tent by day, women of the tribe round her: "Poor Leyli! See how she cries for her husband." — her tears are for Majnun;
her thoughts: "Ibn Salam was a kind man… But these tears are for you, Majnun."), s4 43.0 (autumn in the garden: the leaves fall, Leyli
catches one; her mother: "you're so pale"; "The garden is tired… like me." — "Spring will come again." — "For the garden… yes."), s5 71.6
(night: the fever; Leyli tells her mother her secret, a memory of the school; "Just promise me one thing"; "When he comes…"; "I promise"),
s6 105.2 (Majnun in the desert at night cannot sleep: "Leyli…? Why is the moon so sad tonight?"), s7 115.0 (Leyli sleeps, her mother
holds her hand; the lamp flickers and goes out: "…Leyli's lamp went out, forever."), end card 122.6, end 127.8"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from lsfx import *

TOTAL = 127.8
S = {"s1": 0.0, "s2": 6.6, "s3": 11.2, "s4": 43.0, "s5": 71.6, "s6": 105.2, "s7": 115.0}
END_CARD = 122.6
MOURN = 11.2            # Leyli in black among the women of the tribe
WHISPER = 21.2          # the two women whisper
THOUGHTS = 34.2         # her thoughts: "Ibn Salam was a kind man…"
AUTUMN = 43.0           # the garden in autumn
LEAF = 47.6             # Leyli catches a falling leaf
MOTHER_IN = 54.0        # her mother comes: "you're so pale"
SPRING = 63.8           # "Don't say that. Spring will come again."
LET_GO = 69.4           # "For the garden… yes." — she lets the leaf go in the wind
FEVER = 71.6            # night, the fever
SECRET = 76.2           # "Mother… sit with me. I have a secret."
CHILDREN = 85.2         # the memory of the school (sepia)
KNOW = 87.8             # "Oh, my child… I know."
PROMISE = 92.2          # "Just promise me one thing."
WISH = 96.3             # "When he comes… tell him I kept my love to the end."
VOW = 101.2             # "I promise, my daughter."
DESERT = 105.2          # Majnun awake in the desert at night
MOON = 110.4            # "Leyli…? Why is the moon so sad tonight?"
SLEEP = 115.0           # Leyli asleep, her mother holding her hand
LAMP = 118.8            # the lamp close: a draught, the flame flickers
LAMP_OUT = 120.75       # the flame goes out (on "went out")


def sob(m, t, amp=0.02, seed=0, n=3):
    """a few soft breaths caught in crying"""
    r = np.random.default_rng(seed)
    for k in range(n):
        d = r.uniform(0.18, 0.3)
        nn = int(d * SR); tt = np.arange(nn) / SR
        x = bandpass(r.standard_normal(nn).astype(np.float32), 500, 2400) * np.sin(np.pi * tt / d) ** 2
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t + k * r.uniform(0.32, 0.45), pan=0.05)


def leaves_wind(dur, amp=0.014, seed=0):
    """dry autumn leaves moved by the wind: a high papery rustle that swells and falls"""
    x = noise_bed(dur, amp=amp, lo=2000, hi=8000, lfo=0.6, seed=seed)
    r = np.random.default_rng(seed + 1)
    g = (r.random(len(x)) < 0.0025).astype(np.float32)
    g = np.convolve(g, np.exp(-np.arange(300) / 40), "same")[:, None]
    return (x * (0.6 + 1.4 * g)).astype(np.float32)


def flutter(m, t0, t1, amp=0.008, seed=0, pan=0.2):
    """a lamp flame fluttering in a draught: soft quick puffs"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        n = int(0.12 * SR); tt = np.arange(n) / SR
        x = lowpass(r.standard_normal(n).astype(np.float32), 700) * np.sin(np.pi * tt / 0.12) ** 2
        place(m, (x * amp * r.uniform(0.5, 1.0)).astype(np.float32), t, pan=pan)
        t += r.uniform(0.12, 0.3)


def puff(amp=0.08, seed=0):
    """a small flame blown out (as in part 5)"""
    r = np.random.default_rng(seed)
    n = int(0.45 * SR); t = np.arange(n) / SR
    x = lowpass(r.standard_normal(n).astype(np.float32), 900)
    return (x * np.minimum(1, t / 0.02) * np.exp(-t * 9) * amp * 3).astype(np.float32)


def music(m):
    # S1 0-6.6: night in the tent: a low drone, a sad pad, the ney's lament, a slow heartbeat under her words
    place(m, drone(36.71, 6.6, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.2, amp=0.04, a=1.0, r=1.6, bright=4), 0.2)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.4)], 1.4, amp=0.035, step=0.9)
    heartbeat(m, 1.6, 5.8, bpm=56, amp=0.07)
    # S2 6.6-11.2: title: a drum, the tanbur, the love theme
    place(m, drum(dur=2.8, f0=44, amp=0.75, noise=0.35), 6.6)
    place(m, drone(36.71, 4.8, amp=0.09, a=0.2, r=1.4), 6.6)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.6, amp=0.06, a=0.4, r=1.6, bright=5), 6.6)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], 6.9, amp=0.18, low=True, step=0.6)
    ney(m, LTHEME, 7.2, amp=0.04, step=0.62)
    # S3 11.2-43.0: the mourning; the women's whispers; her thoughts
    place(m, drone(36.71, 10.4, amp=0.05, a=1.2, r=1.2), MOURN)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 9.8, amp=0.035, a=1.4, r=1.6, bright=4), MOURN + 0.4)
    tanbur(m, [(2, 0), (1, 0.8), (0, 1.6), (1, 2.6), (0, 3.4)], MOURN + 0.6, amp=0.06, step=1.0)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (1, 2.6, 0.8), (0, 3.4, 2.0)], 16.4, amp=0.03, step=0.85)
    place(m, drone(36.71, 6.4, amp=0.04, a=1.0, r=1.0), WHISPER)
    tanbur(m, [(0, 0), (1, 0.6), (2, 1.2), (1, 2.0), (0, 2.8)], WHISPER + 0.4, amp=0.05, step=0.9)
    place(m, drone(36.71, 7.0, amp=0.05, a=1.0, r=1.2), 27.4)
    place(m, pad([shur(0), shur(2), shur(4)], 6.6, amp=0.035, a=1.2, r=1.6, bright=5), 27.4)
    ney(m, LTHEME, 28.2, amp=0.03, step=0.8)
    place(m, drone(36.71, 9.0, amp=0.05, a=1.0, r=1.8), THOUGHTS)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.6, amp=0.04, a=1.0, r=2.0, bright=4), THOUGHTS)
    heartbeat(m, 38.8, 42.2, bpm=60, amp=0.07)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.4)], 39.6, amp=0.04, step=0.9)
    # S4 43.0-71.6: autumn in the garden: a slow tanbur, the ney; a warmer pad for "spring"; the leaf flies away
    place(m, drone(36.71, 11.0, amp=0.045, a=1.4, r=1.4), AUTUMN)
    tanbur(m, [(4, 0), (3, 0.8), (2, 1.4), (1, 2.2), (2, 3.0), (1, 3.6), (0, 4.4)], AUTUMN + 0.4, amp=0.08, step=0.8)
    place(m, pad([shur(0), shur(2), shur(4)], 6.4, amp=0.035, a=1.4, r=2.0, bright=5), LEAF)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (1, 2.6, 0.8), (0, 3.4, 2.0)], LEAF + 0.8, amp=0.035, step=0.8)
    place(m, drone(36.71, 9.8, amp=0.045, a=1.0, r=1.4), MOTHER_IN)
    tanbur(m, [(0, 0), (1, 0.6), (2, 1.2), (1, 2.0), (0, 2.8)], MOTHER_IN + 0.3, amp=0.05, step=0.9)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.4, amp=0.035, a=1.0, r=1.4, bright=4), 58.8)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.4, amp=0.045, a=0.8, r=2.0, bright=6), SPRING)
    ney(m, [(0, 0, 0.8), (2, 0.8, 0.8), (4, 1.6, 1.4)], SPRING + 0.6, amp=0.03, step=0.8)
    place(m, drone(36.71, 5.0, amp=0.05, a=0.6, r=1.6), 67.0)
    ney(m, [(4, 0, 1.2), (3, 1.2, 0.8), (2, 2.0, 0.8), (1, 2.8, 0.8), (0, 3.6, 2.2)], LET_GO - 0.6, amp=0.045, step=0.8)
    # S5 71.6-105.2: night; the fever; the secret; a memory of the school; the promise
    place(m, drone(36.71, 8.6, amp=0.045, a=1.2, r=1.0), FEVER)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.0, amp=0.03, a=1.2, r=1.4, bright=4), FEVER + 0.4)
    tanbur(m, [(2, 0), (1, 1.0), (0, 2.0)], FEVER + 0.6, amp=0.05, step=1.0)
    place(m, drone(36.71, 9.4, amp=0.045, a=1.0, r=1.2), 80.0)
    heartbeat(m, 82.6, 85.0, bpm=60, amp=0.06)
    shimmer(m, CHILDREN - 0.1, 2.6, amp=0.012, seed=71)
    ney(m, LTHEME, CHILDREN + 0.1, amp=0.035, step=0.55)
    place(m, pad([shur(0), shur(2), shur(4)], 4.0, amp=0.035, a=0.8, r=1.6, bright=6), CHILDREN)
    place(m, drone(36.71, 8.8, amp=0.05, a=0.8, r=1.4), KNOW)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 8.4, amp=0.04, a=1.0, r=1.8, bright=4), KNOW)
    ney(m, [(2, 0, 1.2), (1, 1.2, 0.8), (0, 2.0, 2.0)], KNOW + 0.8, amp=0.035, step=0.9)
    place(m, drone(36.71, 9.0, amp=0.05, a=1.0, r=2.0), WISH)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.4, amp=0.045, a=1.2, r=2.4, bright=5), WISH)
    heartbeat(m, WISH + 0.2, WISH + 4.4, bpm=56, amp=0.07)
    ney(m, LTHEME, VOW + 0.4, amp=0.04, step=0.62)
    # S6 105.2-115.0: the desert at night: a high, lonely drone, a few tanbur notes, a shimmer for the moon
    place(m, drone(36.71, 9.8, amp=0.045, a=1.4, r=1.2), DESERT)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 9.2, amp=0.03, a=1.6, r=1.6, bright=6), DESERT + 0.4)
    tanbur(m, [(0, 0), (2, 0.6), (1, 1.2), (0, 2.0)], DESERT + 0.8, amp=0.05, step=0.9)
    shimmer(m, MOON + 0.6, 3.4, amp=0.014, seed=72)
    ney(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 2.0)], MOON + 1.4, amp=0.035, step=0.8)
    # S7 115.0-127.8: she sleeps; the lamp goes out; the end card
    place(m, drone(36.71, 5.8, amp=0.04, a=1.0, r=0.8), SLEEP)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.4, amp=0.03, a=1.2, r=1.2, bright=4), SLEEP + 0.2)
    ney(m, [(2, 0, 1.4), (1, 1.4, 1.0), (0, 2.4, 2.0)], SLEEP + 0.6, amp=0.03, step=0.9)
    place(m, bell(220, 3.4, 0.05), LAMP_OUT + 0.25)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: night in the tent: crickets outside, the lamp, a soft wind on the tent cloth
    crickets(s, 0.0, 6.6, amp=0.004, seed=700)
    place(s, crackle(6.6, amp=0.008, rate=4, seed=701), 0.0)
    place(s, noise_bed(6.6, amp=0.012, lo=150, hi=900, lfo=0.15, seed=702), 0.0)
    # S2: title: wind in the garden, dry leaves, the water
    place(s, noise_bed(4.6, amp=0.02, lo=250, hi=1800, lfo=0.25, seed=703), 6.6)
    place(s, leaves_wind(4.6, 0.012, seed=704), 6.6)
    place(s, river(4.6, 0.01, seed=705), 6.6)
    # S3: the tent by day: the women's low murmur, the wind outside, a few birds, Leyli's sobs
    place(s, noise_bed(31.8, amp=0.012, lo=200, hi=1400, lfo=0.15, seed=710), MOURN)
    place(s, murmur(9.6, amp=0.02, seed=711), MOURN + 0.2)
    for k, t in enumerate((12.4, 12.7, 19.6, 31.0, 36.2)):
        place(s, chirp(2900 + 260 * (k % 3), amp=0.012), t, pan=0.5 - 0.2 * k)
    sob(s, 18.2, amp=0.016, seed=712)
    place(s, rustle(0.012, 0.6, seed=713), WHISPER + 0.2)
    sob(s, 29.6, amp=0.018, seed=714, n=4)
    sob(s, 41.0, amp=0.014, seed=715, n=2)
    # S4: autumn in the garden: wind, dry leaves, the water, a crow far away; the leaf in her hand; the gust that takes it
    place(s, noise_bed(28.6, amp=0.022, lo=250, hi=2000, lfo=0.25, seed=720), AUTUMN)
    place(s, leaves_wind(28.6, 0.012, seed=721), AUTUMN)
    place(s, river(28.6, 0.009, seed=722), AUTUMN)
    place(s, gust(2.2, 0.03, seed=723), AUTUMN + 0.6)
    place(s, rustle(0.016, 0.5, seed=724), LEAF + 2.4)
    steps(s, MOTHER_IN - 0.2, MOTHER_IN + 1.6, step=0.5, amp=0.012, seed=725, pan=0.4)
    place(s, gust(2.6, 0.04, seed=726), LET_GO)
    place(s, rustle(0.014, 0.6, seed=727), LET_GO + 0.4)
    # S5: night in the tent: crickets, the lamp, wind on the cloth; children laughing far away in the memory
    crickets(s, FEVER, DESERT, amp=0.004, seed=730)
    place(s, crackle(33.6, amp=0.008, rate=4, seed=731), FEVER)
    place(s, noise_bed(33.6, amp=0.01, lo=150, hi=900, lfo=0.12, seed=732), FEVER)
    place(s, rustle(0.012, 0.6, seed=733), SECRET + 3.6)
    place(s, lowpass(kids_laugh(2.2, amp=0.03, seed=734), 2400), CHILDREN + 0.2)
    sob(s, KNOW + 0.3, amp=0.016, seed=735, n=3)
    sob(s, VOW + 3.2, amp=0.014, seed=736, n=2)
    # S6: the desert at night: wind, crickets, a gazelle stirs
    place(s, noise_bed(9.8, amp=0.018, lo=250, hi=1800, lfo=0.2, seed=740), DESERT)
    crickets(s, DESERT, SLEEP, amp=0.004, seed=741)
    place(s, sand_hiss(2.4, 0.012, seed=742), DESERT + 2.0)
    steps(s, MOON + 2.6, MOON + 3.0, step=0.14, amp=0.01, seed=743, pan=-0.3)
    # S7: the tent: crickets; a draught makes the flame flutter; it goes out; silence, the wind
    crickets(s, SLEEP, END_CARD + 2.0, amp=0.0035, seed=750)
    place(s, crackle(LAMP_OUT - SLEEP, amp=0.008, rate=4, seed=751), SLEEP)
    place(s, gust(2.0, 0.03, seed=752), LAMP - 0.2)
    flutter(s, LAMP + 0.4, LAMP_OUT, amp=0.01, seed=753)
    place(s, puff(0.08, seed=754), LAMP_OUT - 0.05)
    place(s, noise_bed(7.0, amp=0.012, lo=150, hi=900, lfo=0.1, seed=755), LAMP_OUT)


LINES = [("p7s1a", 1.7),
         ("p7s3a", 11.7), ("p7s3b", 16.9), ("p7s3c", 21.6), ("p7s3d", 25.0), ("p7s3e", 27.7), ("p7s3f", 34.5), ("p7s3g", 39.2),
         ("p7s4a", 43.6), ("p7s4b", 47.8), ("p7s4c", 54.3), ("p7s4d", 59.0), ("p7s4e", 64.0), ("p7s4f", 67.3),
         ("p7s5a", 72.2), ("p7s5b", 76.4), ("p7s5c", 80.1), ("p7s5d", 82.8), ("p7s5e", 88.1), ("p7s5f", 92.4), ("p7s1a", 96.6), ("p7s5g", 101.4),
         ("p7s6a", 105.7), ("p7s6b", 110.7),
         ("p7s7a", 115.6), ("p7s7b", 119.3)]
if __name__ == "__main__":
    build(7, TOTAL, music, sfx, LINES, f'{AUDIO}/part07.wav')
    print('done')
