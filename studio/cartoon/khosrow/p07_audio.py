"""Part 7 · Bisotun — timing, music and sound.
Scene starts: s1 0 (hook: the throne hall: Khosrow close: "Where are you from?" — Farhad close: "From the land of friendship."), s2 6.2
(title: Mount Bisotun at dawn), s3 10.8 (the throne hall: "So Farhad was brought before the king."; a courtier holds out a casket of gold:
"Take this gold, stone-cutter… and forget Shirin." — "Keep your gold, my king. My heart is not for sale."; the questions and answers:
"Where are you from?" "From the land of friendship." "And what do people do there?" "They buy sorrow… and pay with their lives." "How much
do you love Shirin?" "More than my own sweet life." "I am the king! Aren't you afraid of me?" "I'm afraid of only one thing… being far from
her."; the task: "Then do something for me. Cut a road through Mount Bisotun." — "I will… but then you must leave Shirin to me." —
"…Agreed." and, to himself: "Nobody can cut that mountain."), s4 62.4 (Bisotun: "Farhad climbed Mount Bisotun… and began to cut."; his
pick strikes the rock; days and nights: the road grows across the great face: "Day and night he worked…"; the carved wall: "And on the rock,
he carved pictures… of Shirin, and of Khosrow."; Farhad at her carved face: "Shirin… for you, this stone is as soft as wax."), s5 86.0
(Shirin rides up to the ledge: "One day, Shirin rode to the mountain… with a bowl of milk."; "My queen…? Here, on this mountain?"; "You work
so hard, Farhad. Drink… it's milk from your channel."; he drinks: "No milk was ever so sweet."; at dusk she rides down: "But on the way
down, her horse slipped on the rocks…" "Oh! Farhad!"; at sunset he carries horse and queen on his shoulders along the ridge: "Farhad lifted
the horse and the queen onto his shoulders… and carried them all the way home."), s6 118.2 (Khosrow's hall at night: the courtier: "My king,
the road through Bisotun grows every day… and the queen goes to see him!"; Khosrow: "If he finishes that road… I lose Shirin."; the
courtier, slyly: "There is a way, my king… send him false news."), end card 131.6 (NEXT PART · The False News: Bisotun at night, the road
far across the face), end 136.8"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 136.8
S = {"s1": 0.0, "s2": 6.2, "s3": 10.8, "s4": 62.4, "s5": 86.0, "s6": 118.2}
END_CARD = 131.6
HOOK_F = 2.6                   # the hook: Farhad's answer
ENTER = 10.8                   # the hall: Farhad walks in before the throne (narration)
GOLD = 15.6                    # the courtier holds out a casket of gold: "Take this gold, stone-cutter…"
REFUSE = 21.4                  # Farhad close: "Keep your gold, my king…"
QA = 25.2                      # the two of them: "Where are you from?" — "From the land of friendship."
WHAT = 29.4                    # Khosrow close: "And what do people do there?"
SORROW = 31.6                  # Farhad close: "They buy sorrow… and pay with their lives."
LOVE = 35.4                    # Khosrow close: "How much do you love Shirin?"
SWEET = 37.7                   # Farhad close: "More than my own sweet life."
KING = 40.4                    # Khosrow close, angry: "I am the king! Aren't you afraid of me?"
AFRAID = 43.5                  # Farhad close: "I'm afraid of only one thing… being far from her."
TASK = 47.4                    # the two of them: the task and Farhad's condition
AGREE = 56.8                   # Khosrow close: "…Agreed." — to himself: "Nobody can cut that mountain."
CLIMB = 62.4                   # Bisotun by day: Farhad climbs the path up to the face
CLIMB_HITS = [CLIMB + 3.3, CLIMB + 4.1]       # his first blows (far away)
STRIKE = 67.0                  # close: his pick strikes the rock, sparks
STRIKES = [STRIKE + 0.7, STRIKE + 1.7, STRIKE + 2.7]
MONTAGE = 70.2                 # days and nights: the road grows across the face
RELIEF = 75.4                  # the carved wall: Shirin, then Khosrow on his horse
WAX = 81.0                     # Farhad at her carved face: "Shirin… for you, this stone is as soft as wax."
VISIT = 86.0                   # the ledge by day: Shirin rides up on her black horse
QUEEN = 91.0                   # Farhad close: "My queen…? Here, on this mountain?"
DRINK = 94.0                   # Shirin close with the bowl of milk
SIP = 100.2                    # Farhad drinks: "No milk was ever so sweet."
SLIP = 104.0                   # dusk: she rides down along the ledge; the horse slips
SLIP_T = SLIP + 3.4            #   the stumble
CARRY = 110.2                  # sunset on the ridge: Farhad carries horse and queen on his shoulders
NIGHT = 118.2                  # Khosrow's hall at night: the courtier
LOSE = 123.8                   # Khosrow close: "If he finishes that road… I lose Shirin."
FALSE = 128.0                  # the courtier close: "There is a way, my king… send him false news."
FTHEME = [(0, 0.0, 1.2), (2, 1.2, 0.8), (3, 2.0, 1.4), (2, 3.4, 0.6), (1, 4.0, 0.6), (0, 4.6, 1.8)]   # Farhad: low, slow, warm
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme


def bells(m, notes, t0, step=0.6, amp=0.03, oct_=2):
    for deg, dt, dur in notes:
        place(m, bell(shur(deg, oct_ - 1) * 2, 1.6 + dur, amp), t0 + dt * step / 0.6)


def coins(amp=0.03, seed=0, n=7):
    """gold coins clinking in a casket"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(1.2 * SR), np.float32)
    for k in range(n):
        b = bell(2400 + 1400 * r.random(), 0.35, amp * (0.5 + 0.5 * r.random()))
        i = int(r.uniform(0, 0.8) * SR)
        out[i:i + len(b)] += b[: len(out) - i]
    return out


def pebbles(amp=0.05, seed=0, n=9, dur=1.4):
    """small stones knocked off the ledge, bouncing away below"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(dur * SR) + int(0.3 * SR), np.float32)
    for k in range(n):
        t = (k / n) ** 0.8 * dur
        nb = int(0.06 * SR)
        x = bandpass(r.standard_normal(nb).astype(np.float32), 900, 4200) * np.exp(-np.arange(nb) / SR * 60)
        i = int(t * SR)
        out[i:i + nb] += x * amp * (1 - 0.7 * k / n)
    return out


def gulp(amp=0.04, seed=0):
    """a soft swallow"""
    r = np.random.default_rng(seed)
    n = int(0.22 * SR); t = np.arange(n) / SR
    x = lowpass(r.standard_normal(n).astype(np.float32), 500) * np.exp(-((t - 0.08) / 0.05) ** 2)
    return (x * amp * 4).astype(np.float32)


def music(m):
    # S1 0-6.2: the hall (a held low chord), the question (Khosrow's theme, short), the answer (Farhad's theme, warm)
    place(m, drone(36.71, 6.2, amp=0.05, a=0.6, r=1.2), 0.0)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 2.6, amp=0.035, a=0.4, r=0.8, bright=5), 0.0)
    tanbur(m, [(0, 0), (2, 0.6), (4, 1.2)], 0.3, amp=0.06, step=0.6)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.6, amp=0.035, a=0.6, r=1.4, bright=6), HOOK_F)
    ney(m, FTHEME[:4], HOOK_F + 0.4, amp=0.026, octave=0, step=0.7)
    # S2 6.2-10.8: title over Bisotun at dawn
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.2)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.2)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.4, amp=0.06, a=0.4, r=1.6, bright=6), 6.2)
    tanbur(m, [(0, 0), (2, 0.5), (3, 1.0), (4, 1.5), (3, 2.0), (2, 2.6), (0, 3.2)], 6.4, amp=0.2, low=True, step=0.55)
    ney(m, FTHEME, 6.6, amp=0.03, octave=0, step=0.62)
    # S3 10.8-62.4: the hall (a stately tanbur), the gold (bells), the refusal (his theme), the questions (soft pulses under them, a chord on
    # each answer), the king's anger (a drum), "being far from her" (the love theme, low), the task (a dark chord), "Agreed" (a drum, a cold
    # held note)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.8, amp=0.035, a=0.8, r=1.0, bright=5), ENTER)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6)], ENTER + 0.4, amp=0.07, step=0.6)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 5.8, amp=0.03, a=1.0, r=1.0, bright=6), GOLD)
    bells(m, [(4, 0, 0.6), (7, 0.5, 0.6), (9, 1.0, 1.0)], GOLD + 0.6, amp=0.018)
    place(m, drone(34.65, 3.8, amp=0.045, a=0.4, r=1.0), REFUSE)
    ney(m, FTHEME[:3], REFUSE + 0.4, amp=0.024, octave=0, step=0.6)
    for t0, dur, ch in ((QA, 4.2, [shur(0, -1), shur(4, -1), shur(0)]), (WHAT, 2.2, [shur(1, -1), shur(5, -1), shur(1)]),
                        (SORROW, 3.8, [shur(0, -1), shur(3, -1), shur(0)]), (LOVE, 2.3, [shur(1, -1), shur(5, -1), shur(1)]),
                        (SWEET, 2.7, [shur(2), shur(4), shur(0, 1)])):
        place(m, pad(ch, dur, amp=0.032, a=0.3, r=0.8, bright=5), t0)
    bells(m, [(7, 0, 0.6), (4, 0.6, 1.0)], QA + 1.9, amp=0.016)
    bells(m, [(4, 0, 0.6), (2, 0.6, 1.0)], SORROW + 0.4, amp=0.014)
    bells(m, [(7, 0, 0.6), (9, 0.4, 0.6), (7, 0.8, 1.0)], SWEET + 0.6, amp=0.016)
    place(m, drum(dur=1.4, f0=46, amp=0.45, noise=0.3), KING + 0.2)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.1, amp=0.04, a=0.2, r=0.8, bright=4), KING)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 3.9, amp=0.03, a=0.8, r=1.2, bright=5), AFRAID)
    ney(m, LTHEME[:4], AFRAID + 1.4, amp=0.022, octave=0, step=0.6)
    place(m, drone(34.65, 9.4, amp=0.05, a=1.0, r=1.0), TASK)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.03, a=1.0, r=1.0, bright=4), TASK + 0.4)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.0, amp=0.03, a=0.6, r=1.0, bright=5), TASK + 5.4)
    place(m, drum(dur=1.8, f0=42, amp=0.5, noise=0.3), AGREE + 0.35)
    place(m, drone(34.65, 5.4, amp=0.05, a=0.3, r=1.6), AGREE)
    place(m, pad([shur(1, -1), shur(5, -1)], 4.6, amp=0.03, a=1.0, r=1.4, bright=3), AGREE + 1.0)
    # S4 62.4-86.0: the mountain (wind, his theme), the strikes (drums), the montage (a pulse, rising, his theme brighter), the carved wall
    # (the love theme, high and soft, bells), "as soft as wax" (his theme, tender)
    place(m, drone(36.71, 4.6, amp=0.045, a=1.0, r=0.8), CLIMB)
    ney(m, FTHEME[:4], CLIMB + 0.5, amp=0.024, octave=0, step=0.6)
    for ts in STRIKES:
        place(m, drum(dur=0.9, f0=52, amp=0.32, noise=0.25), ts)
    for i, t in enumerate(np.arange(MONTAGE, RELIEF, 0.5)):
        place(m, drum(dur=0.6, f0=58 if i % 2 == 0 else 66, amp=0.12 + 0.012 * i, noise=0.2), t)
    tanbur(m, [(0, 0), (2, 0.5), (3, 1.0), (4, 1.5), (5, 2.0), (7, 2.6), (5, 3.2), (7, 3.8)], MONTAGE + 0.3, amp=0.07, step=0.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.6, amp=0.035, a=1.0, r=1.2, bright=6), RELIEF)
    ney(m, LTHEME, RELIEF + 0.4, amp=0.026, step=0.6)
    bells(m, [(4, 0, 0.6), (5, 0.5, 0.6), (7, 1.0, 1.0)], RELIEF + 2.4, amp=0.016)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.035, a=0.8, r=1.6, bright=5), WAX)
    ney(m, FTHEME, WAX + 0.8, amp=0.026, octave=0, step=0.6)
    # S5 86.0-118.2: her arrival (the love theme, joyful tanbur), his surprise (bells), the milk (warm chord), "so sweet" (bells), the ride
    # down (a gentle tanbur) and the slip (a drum, a sharp chord), the carry at sunset (both themes together, broad)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 5.0, amp=0.035, a=0.8, r=1.0, bright=6), VISIT)
    tanbur(m, [(4, 0), (5, 0.4), (7, 0.8), (5, 1.2), (4, 1.6), (2, 2.2), (4, 2.6)], VISIT + 0.5, amp=0.07, step=0.6)
    bells(m, [(7, 0, 0.6), (9, 0.5, 1.0)], QUEEN + 0.2, amp=0.018)
    place(m, pad([shur(0), shur(2), shur(4)], 6.2, amp=0.03, a=0.8, r=1.2, bright=5), DRINK)
    ney(m, LTHEME, DRINK + 1.0, amp=0.024, step=0.6)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.8, amp=0.03, a=0.6, r=1.2, bright=6), SIP)
    bells(m, [(4, 0, 0.6), (7, 0.4, 0.6), (9, 0.8, 1.0)], SIP + 1.6, amp=0.016)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 3.4, amp=0.03, a=0.8, r=0.6, bright=5), SLIP)
    tanbur(m, [(4, 0), (2, 0.5), (3, 1.0), (2, 1.5), (0, 2.0)], SLIP + 0.3, amp=0.05, step=0.6)
    place(m, drum(dur=1.4, f0=48, amp=0.55, noise=0.35), SLIP_T)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 2.6, amp=0.04, a=0.05, r=1.2, bright=5), SLIP_T)
    place(m, drone(36.71, 8.0, amp=0.06, a=0.8, r=1.6), CARRY)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(4)], 8.0, amp=0.04, a=1.2, r=1.8, bright=6), CARRY)
    ney(m, FTHEME, CARRY + 0.4, amp=0.03, octave=0, step=0.75)
    ney(m, LTHEME, CARRY + 3.6, amp=0.022, step=0.6)
    # S6 118.2-136.8: the night hall (a low drone), Khosrow's fear (a dark chord), the courtier's idea (a sly falling figure, a drum), the end
    # card over Bisotun at night (his theme, low)
    place(m, drone(34.65, 5.6, amp=0.05, a=0.8, r=1.0), NIGHT)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.4, amp=0.03, a=1.0, r=1.0, bright=4), NIGHT + 0.2)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.2, amp=0.04, a=0.4, r=1.2, bright=4), LOSE)
    tanbur(m, [(4, 0), (3, 0.3), (2, 0.6), (1, 0.9), (0, 1.4)], FALSE + 1.0, amp=0.05, step=0.8)
    place(m, drone(34.65, 3.6, amp=0.06, a=0.5, r=1.0), FALSE)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (3, 1.0), (2, 1.6), (1, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.12, low=True, step=0.6)


def sfx(s):
    # S1: the quiet hall
    place(s, noise_bed(6.2, amp=0.006, lo=150, hi=900, lfo=0.1, seed=7100), 0.0)
    # S2: wind on the mountain at dawn, a far bird
    place(s, noise_bed(4.6, amp=0.016, lo=200, hi=1800, lfo=0.2, seed=7110), 6.2)
    for k, t in enumerate((7.4, 7.7, 9.2)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.01), t, pan=0.4 - 0.3 * k)
    # S3: the hall: Farhad's heavy steps, the coins, a room tone; the king's anger (a slap of the throne's arm); the task
    place(s, noise_bed(51.6, amp=0.005, lo=150, hi=900, lfo=0.1, seed=7120), ENTER)
    steps(s, ENTER + 0.2, ENTER + 3.4, step=0.6, amp=0.02, seed=7121, pan=0.3)
    place(s, coins(0.03, seed=7122), GOLD + 0.4, pan=0.15)
    place(s, coins(0.022, seed=7123, n=5), GOLD + 3.2, pan=0.15)
    place(s, thud(0.12, f0=60, seed=7124), KING + 0.15)
    place(s, rustle(0.012, dur=0.8, seed=7125), TASK + 0.4, pan=-0.2)
    # S4: wind high on the mountain, the strikes (far, then close, echoing), the montage (strikes far, crickets at night), the carved wall
    place(s, noise_bed(4.6, amp=0.02, lo=200, hi=2400, lfo=0.3, seed=7130), CLIMB)
    steps(s, CLIMB + 0.3, CLIMB + 2.8, step=0.55, amp=0.01, seed=7131, pan=-0.2)
    for k, t in enumerate(CLIMB_HITS):
        place(s, strike(0.08, seed=7132 + k), t, pan=-0.2)
        place(s, strike(0.03, seed=7134 + k), t + 0.35, pan=0.3)
    for k, t in enumerate(STRIKES):
        place(s, strike(0.24, seed=7140 + k), t, pan=0.1)
        place(s, strike(0.07, seed=7143 + k), t + 0.42, pan=-0.3)                  # the echo off the mountain
    place(s, noise_bed(3.2, amp=0.014, lo=200, hi=2200, lfo=0.3, seed=7146), STRIKE)
    for k, t in enumerate(np.arange(MONTAGE + 0.4, RELIEF - 0.2, 0.62)):
        place(s, strike(0.06, seed=7150 + k), t, pan=-0.2 + 0.1 * (k % 4))
    crickets(s, MONTAGE + 1.4, MONTAGE + 3.0, amp=0.006, seed=7158)
    place(s, noise_bed(5.6, amp=0.012, lo=200, hi=1800, lfo=0.2, seed=7160), RELIEF)
    place(s, noise_bed(5.0, amp=0.012, lo=200, hi=1800, lfo=0.2, seed=7161), WAX)
    place(s, scrape(0.5, amp=0.02, seed=7162), WAX + 0.5, pan=0.2)
    # S5: wind, hooves on the rock, a snort; the bowl, the drink; the ride down, the slip (a scrape, the neigh, pebbles), the carry (wind)
    place(s, noise_bed(18.0, amp=0.012, lo=200, hi=1800, lfo=0.2, seed=7170), VISIT)
    hooves(s, VISIT + 0.2, VISIT + 3.2, step=0.42, amp=0.05, pan=-0.3, seed=7171)
    place(s, snort(amp=0.06, seed=7172), VISIT + 3.6, pan=-0.3)
    place(s, thud(0.06, f0=90, seed=7173), QUEEN + 0.3, pan=0.2)                     # he lets the pick down
    place(s, gulp(0.04, seed=7174), SIP + 0.45)
    place(s, gulp(0.035, seed=7175), SIP + 0.8)
    place(s, noise_bed(6.2, amp=0.016, lo=200, hi=2000, lfo=0.3, seed=7176), SLIP)
    hooves(s, SLIP + 0.2, SLIP_T, step=0.44, amp=0.045, pan=0.0, seed=7177)
    place(s, scrape(0.7, amp=0.09, seed=7178), SLIP_T - 0.05)
    place(s, neigh(amp=0.07, seed=7179), SLIP_T + 0.15, pan=-0.2)
    place(s, pebbles(0.06, seed=7180), SLIP_T + 0.1, pan=-0.3)
    steps(s, SLIP_T + 1.4, CARRY - 0.2, step=0.3, amp=0.03, seed=7181, pan=0.3)       # he runs to her
    place(s, noise_bed(8.0, amp=0.02, lo=200, hi=2200, lfo=0.3, seed=7182), CARRY)
    steps(s, CARRY + 0.3, NIGHT - 0.4, step=0.75, amp=0.02, seed=7183, pan=0.0)
    place(s, gust(1.6, amp=0.04, seed=7184), CARRY + 3.0)
    # S6: the night hall (quiet, the lamps), the end: wind on Bisotun at night, crickets
    place(s, noise_bed(13.4, amp=0.006, lo=150, hi=800, lfo=0.1, seed=7190), NIGHT)
    place(s, crackle(13.4, amp=0.006, seed=7191), NIGHT)
    place(s, noise_bed(5.2, amp=0.016, lo=200, hi=1600, lfo=0.25, seed=7192), END_CARD)
    crickets(s, END_CARD + 0.4, TOTAL - 0.4, amp=0.006, seed=7193)


LINES = [("p7s3d", 0.5), ("p7s3e", 2.9),
         ("p7s3a", 11.1), ("p7s3b", 15.9), ("p7s3c", 21.6), ("p7s3d", 25.5), ("p7s3e", 27.0), ("p7s3f", 29.6), ("p7s3g", 31.8),
         ("p7s3h", 35.6), ("p7s3i", 37.9), ("p7s3j", 40.6), ("p7s3k", 43.7), ("p7s3m", 48.0), ("p7s3n", 53.0), ("p7s3o", 57.2), ("p7s3p", 59.2),
         ("p7s4a", 62.7), ("p7s4b", 70.4), ("p7s4c", 75.7), ("p7s4d", 81.6),
         ("p7s5a", 86.3), ("p7s5b", 91.3), ("p7s5c", 94.2), ("p7s5d", 101.3), ("p7s5e", 104.2), ("p7s5f", 108.4), ("p7s5g", 110.6),
         ("p7s6a", 118.5), ("p7s6b", 124.0), ("p7s6c", 128.3)]
if __name__ == "__main__":
    build(7, TOTAL, music, sfx, LINES, f'{AUDIO}/part07.wav')
    print('done')
