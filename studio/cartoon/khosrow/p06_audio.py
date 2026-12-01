"""Part 6 · Farhad — timing, music and sound.
Scene starts: s1 0 (hook: the pool: Shirin holds out her earrings; Farhad close: "I did not do it for gold, my queen."), s2 6.0 (title:
the hills by Shirin's palace at sunrise, two travellers on the track), s3 10.6 (Shapur brings Farhad: "A few days later…", "Farhad was as
tall as a cypress…"; the hall with the silk curtain: Shapur: "My queen, this is Farhad…"; "Shirin spoke to him from behind a silk
curtain."; her shadow on the silk: "Welcome, Master Farhad. Can you cut a channel…?"; Farhad stunned; "Master Farhad…? Did you hear
me?"; "Forgive me, my queen… I heard only your voice." — "But yes, I will do it. Give me one month."), s4 51.8 (the hills: "Farhad went
up into the hills…"; his pick strikes the rock, sparks; days and nights: the channel grows down the hill; "And in one month… the channel
was ready."; shepherds on the hilltop: "Come on, pour the milk in!"; the milk runs down the stone channel into the pool by the plain;
Lady A: "Look, my queen! The milk is coming… like a river!"), s5 77.6 (at the pool: "Master Farhad, you did it in one month!…"; "Please,
take my earrings… as my thanks."; "I did not do it for gold, my queen."; his hand lays them at her feet; he walks away to the hills;
dusk: Farhad alone on the hilltop in the wind: "From that day, he wandered the mountains…"), s6 105.0 (the bazaar of Mada'in: the palace
maid: "Have you heard?…" — a merchant: "They say he calls her name to the mountains…"; Khosrow's hall at night: the courtier: "My king…
the whole city is talking…"; Khosrow: "A stone-cutter…? In love with Shirin?" — "Bring this Farhad to me."), end card 126.0 (NEXT PART ·
Bisotun: the great rock at night), end 131.2"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 131.2
S = {"s1": 0.0, "s2": 6.0, "s3": 10.6, "s4": 51.8, "s5": 77.6, "s6": 105.0}
END_CARD = 126.0
WALK = 10.6                    # Shapur and Farhad walk to the palace on the plain
GATE = 15.6                    # at the gate: the giant beside Shapur
HALL = 20.4                    # the hall with the silk curtain: Shapur presents Farhad
CURT = 28.2                    # the curtain close: Shirin's shadow on the silk
ASK = 31.8                     # Farhad before the curtain: "Welcome, Master Farhad. Can you cut a channel…?"
STUN = 39.0                    # Farhad close, stunned (no words)
HEAR = 41.2                    # the curtain: "Master Farhad…? Did you hear me?"
ANSWER = 44.2                  # Farhad close: "Forgive me…" — "But yes, I will do it. Give me one month."
CLIMB = 51.8                   # the hills by day: Farhad climbs to the rock
STRIKE = 56.6                  # Farhad's pick strikes the rock, sparks
STRIKES = [STRIKE + 0.7, STRIKE + 1.75, STRIKE + 2.8]
MONTAGE = 59.8                 # days and nights: the channel grows down the hill
READY = 64.4                   # dawn: the channel is ready, the pool at its foot
POUR = 67.6                    # the hilltop: the shepherds pour the milk into the head basin
POUR_T = POUR + 1.9            #   the milk pours
FLOW = 70.6                    # close: the milk runs down the stone channel
ARRIVE = 73.6                  # the pool: the milk pours in; Lady A: "Look, my queen!…"
PRAISE = 77.6                  # Shirin close: "Master Farhad, you did it in one month!…"
GIVE = 83.4                    # the two-shot: Shirin holds out her earrings: "Please, take my earrings…"
GIVE_T = GIVE + 3.0            #   the earrings change hands
GOLD = 87.4                    # Farhad close with the earrings: "I did not do it for gold, my queen."
LAY = 90.6                     # insert: his hand lays the earrings at her feet
LEAVE = 93.4                   # he walks away towards the hills; Shirin watches
WANDER = 99.0                  # dusk: Farhad alone on the hilltop in the wind
BAZAAR = 105.0                 # the bazaar of Mada'in: the maid and the merchant
MERCH = 109.6                  # the merchant close
KING = 113.4                   # Khosrow's hall at night: the courtier whispers
JEALOUS = 118.8                # Khosrow close: "A stone-cutter…? In love with Shirin?"
SEND = 123.2                   # Khosrow close: "Bring this Farhad to me."
FTHEME = [(0, 0.0, 1.2), (2, 1.2, 0.8), (3, 2.0, 1.4), (2, 3.4, 0.6), (1, 4.0, 0.6), (0, 4.6, 1.8)]   # Farhad: low, slow, warm
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme (part 1)


def bells(m, notes, t0, step=0.6, amp=0.03, oct_=2):
    for deg, dt, dur in notes:
        place(m, bell(shur(deg, oct_ - 1) * 2, 1.6 + dur, amp), t0 + dt * step / 0.6)


def trickle(dur, amp=0.03, seed=0):
    """milk running in a stone channel: a soft bubbling stream"""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    x = bandpass(r.standard_normal(n).astype(np.float32), 500, 3200)
    t = np.arange(n) / SR
    e = (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3.1 * t + r.random() * 6))) * np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.5)
    out = (x * e * amp * 3).astype(np.float32)
    for k in range(int(dur * 9)):                                                 # little bubbles
        tb = r.uniform(0.1, dur - 0.2); f = r.uniform(600, 1400); nb = int(0.05 * SR)
        tt = np.arange(nb) / SR
        b = np.sin(2 * np.pi * f * (1 + 2.5 * tt) * tt) * np.exp(-tt * 70) * amp * 0.9
        i = int(tb * SR)
        out[i:i + nb] += b[: max(0, min(nb, n - i))].astype(np.float32)
    return out


def tinkle(amp=0.03, seed=0):
    """small gold earrings touching: two tiny high bells"""
    r = np.random.default_rng(seed)
    a = bell(2600 + 300 * r.random(), 0.9, amp)
    b = bell(3300 + 300 * r.random(), 0.8, amp * 0.7)
    out = np.zeros(len(a) + int(0.09 * SR), np.float32)
    out[:len(a)] += a
    out[int(0.09 * SR):int(0.09 * SR) + len(b)] += b
    return out


def music(m):
    # S1 0-6.0: the pool, the earrings (a held chord, high bells), Farhad's answer (his theme, low)
    place(m, drone(36.71, 6.0, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.8, amp=0.035, a=1.0, r=1.6, bright=6), 0.2)
    bells(m, [(4, 0, 0.6), (5, 0.5, 0.6), (7, 1.0, 1.0)], 0.3, amp=0.02)
    ney(m, FTHEME[:4], 2.6, amp=0.026, octave=0, step=0.7)
    # S2 6.0-10.6: title
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.0)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.4, amp=0.06, a=0.4, r=1.6, bright=6), 6.0)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 6.2, amp=0.2, low=True, step=0.55)
    ney(m, FTHEME, 6.4, amp=0.03, octave=0, step=0.62)
    # S3 10.6-51.8: the walk (a warm tanbur), the giant (a low drum, his theme), the hall (a soft chord), the curtain and her voice (the love
    # theme, high and soft), Farhad stunned (a held note, bells), "Did you hear me?" (a light lift), his answer (his theme, warm)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.035, a=0.8, r=1.2, bright=5), WALK)
    tanbur(m, [(0, 0), (2, 0.5), (1, 1.0), (0, 1.6), (2, 2.4), (4, 3.0)], WALK + 0.6, amp=0.07, step=0.6)
    place(m, drum(dur=1.8, f0=40, amp=0.4, noise=0.25), GATE + 0.1)
    place(m, drone(34.65, 4.8, amp=0.05, a=0.4, r=1.2), GATE)
    ney(m, FTHEME, GATE + 0.6, amp=0.026, octave=0, step=0.55)
    place(m, pad([shur(0), shur(2), shur(4)], 7.6, amp=0.03, a=1.0, r=1.4, bright=5), HALL)
    tanbur(m, [(4, 0), (2, 0.5), (0, 1.0)], HALL + 0.4, amp=0.05, step=0.6)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 10.8, amp=0.035, a=1.4, r=1.6, bright=6), CURT)
    ney(m, LTHEME, CURT + 0.6, amp=0.028, step=0.62)
    bells(m, [(4, 0, 0.6), (2, 0.6, 0.6), (0, 1.2, 1.2)], ASK + 3.2, amp=0.016)
    place(m, drone(36.71, 2.4, amp=0.045, a=0.4, r=1.0), STUN)
    bells(m, [(7, 0, 0.8), (4, 0.6, 1.2)], STUN + 0.3, amp=0.022)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.0, amp=0.03, a=0.6, r=1.2, bright=6), HEAR)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 7.4, amp=0.035, a=1.0, r=1.4, bright=5), ANSWER)
    ney(m, FTHEME, ANSWER + 3.6, amp=0.028, octave=0, step=0.6)
    # S4 51.8-77.6: the hills (wind, his theme), the strikes (drums on the blows), the montage (a pulse, rising), ready (a bright chord), the
    # pour (a lift), the milk running (quick tanbur), the pool (the love theme, joyful)
    place(m, drone(36.71, 4.8, amp=0.045, a=1.0, r=0.8), CLIMB)
    ney(m, FTHEME[:4], CLIMB + 0.6, amp=0.024, octave=0, step=0.6)
    for ts in STRIKES:
        place(m, drum(dur=0.9, f0=52, amp=0.32, noise=0.25), ts)
    for i, t in enumerate(np.arange(MONTAGE, READY, 0.5)):
        place(m, drum(dur=0.6, f0=58 if i % 2 == 0 else 66, amp=0.12 + 0.012 * i, noise=0.2), t)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (7, 2.0), (9, 2.6), (7, 3.2), (9, 3.8)], MONTAGE + 0.3, amp=0.07, step=0.55)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.4, amp=0.045, a=0.4, r=1.2, bright=6), READY)
    bells(m, [(0, 0, 0.6), (4, 0.5, 0.6), (7, 1.0, 1.0)], READY + 0.2, amp=0.02)
    tanbur(m, [(4, 0), (5, 0.3), (7, 0.6)], POUR_T - 0.2, amp=0.07, step=0.5)
    tanbur(m, [(7, 0), (5, 0.25), (4, 0.5), (2, 0.75), (4, 1.0), (2, 1.25), (0, 1.5), (2, 1.9)], FLOW + 0.2, amp=0.06, step=1.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.0, amp=0.04, a=0.6, r=1.2, bright=6), ARRIVE)
    ney(m, LTHEME, ARRIVE + 0.4, amp=0.03, step=0.55)
    # S5 77.6-105.0: praise (warm), the earrings (bells), "not for gold" (his theme), the laying down (silence, one bell), he walks away (a
    # falling ney), dusk on the hilltop (wind, a lonely ney, a low drone)
    place(m, pad([shur(0), shur(2), shur(4)], 5.8, amp=0.03, a=0.8, r=1.2, bright=5), PRAISE)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 4.0, amp=0.03, a=0.8, r=1.0, bright=6), GIVE)
    bells(m, [(7, 0, 0.6), (9, 0.4, 0.6), (7, 0.8, 1.0)], GIVE + 2.8, amp=0.018)
    place(m, drone(34.65, 3.2, amp=0.05, a=0.6, r=1.0), GOLD)
    ney(m, FTHEME[:3], GOLD + 0.4, amp=0.024, octave=0, step=0.6)
    place(m, bell(220, 3.0, 0.03), LAY + 1.6)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.6, amp=0.035, a=0.8, r=1.6, bright=5), LEAVE)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 0.8), (1, 2.2, 0.6), (0, 2.8, 1.8)], LEAVE + 0.6, amp=0.026, step=0.8)
    place(m, drone(34.65, 6.0, amp=0.05, a=1.0, r=1.4), WANDER)
    ney(m, LTHEME, WANDER + 0.6, amp=0.024, octave=0, step=0.75)
    # S6 105.0-131.2: the bazaar (a busy tanbur), the merchant (a sly little figure), the night hall (a low drone), Khosrow's jealousy (a dark
    # chord, a drum), "Bring this Farhad to me." (a big drum), the end card over Bisotun (his theme, low)
    tanbur(m, [(0, 0), (2, 0.25), (4, 0.5), (2, 0.75), (0, 1.0), (1, 1.5), (2, 2.0), (0, 2.5)], BAZAAR + 0.3, amp=0.06, step=1.0)
    tanbur(m, [(4, 0), (3, 0.3), (2, 0.6), (1, 0.9), (0, 1.4)], MERCH + 1.2, amp=0.06, step=0.8)
    place(m, drone(34.65, 5.4, amp=0.05, a=0.8, r=1.0), KING)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.2, amp=0.03, a=1.0, r=1.0, bright=4), KING + 0.2)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.2, amp=0.04, a=0.4, r=1.2, bright=4), JEALOUS)
    place(m, drum(dur=1.6, f0=46, amp=0.4, noise=0.3), JEALOUS + 2.2)
    place(m, drone(34.65, 7.2, amp=0.06, a=0.5, r=1.0), SEND - 0.4)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (3, 1.0), (2, 1.6), (1, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.12, low=True, step=0.6)


def sfx(s):
    # S1: the plain by the pool: a light wind, the earrings' tinkle
    place(s, noise_bed(6.0, amp=0.01, lo=200, hi=1600, lfo=0.2, seed=6100), 0.0)
    place(s, tinkle(0.03, seed=6101), 0.6, pan=0.2)
    # S2: wind, birds at sunrise
    place(s, noise_bed(4.6, amp=0.012, lo=200, hi=1400, lfo=0.2, seed=6110), 6.0)
    for k, t in enumerate((7.0, 7.3, 8.6, 9.4)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.012), t, pan=0.4 - 0.2 * k)
    # S3: steps on the road, the gate (a heavy step), the hall (a quiet room, the lamp's crackle), the curtain (silk rustle)
    steps(s, WALK + 0.2, GATE - 0.3, step=0.5, amp=0.016, seed=6120, pan=0.2)
    place(s, noise_bed(5.0, amp=0.014, lo=200, hi=1800, lfo=0.3, seed=6121), WALK)
    place(s, thud(0.12, f0=60, seed=6122), GATE + 0.4)
    place(s, thud(0.1, f0=58, seed=6123), GATE + 1.2)
    place(s, noise_bed(31.4, amp=0.006, lo=150, hi=900, lfo=0.1, seed=6124), HALL)
    place(s, crackle(31.4, amp=0.006, seed=6125), HALL)
    for t in (CURT + 0.4, ASK + 2.6, HEAR + 0.2):
        place(s, rustle(0.018, dur=0.8, seed=int(t * 10)), t, pan=0.2)
    # S4: wind on the hill, the strikes, the montage (far strikes, crickets at night), the pour, the milk running, the pool filling
    place(s, noise_bed(8.0, amp=0.018, lo=200, hi=2400, lfo=0.3, seed=6130), CLIMB)
    steps(s, CLIMB + 0.3, CLIMB + 4.4, step=0.55, amp=0.012, seed=6131, pan=-0.2)
    for k, t in enumerate(STRIKES):
        place(s, strike(0.24, seed=6140 + k), t, pan=0.1)
    for k, t in enumerate(np.arange(MONTAGE + 0.4, READY - 0.2, 0.62)):
        place(s, strike(0.07, seed=6150 + k), t, pan=-0.2 + 0.1 * (k % 4))
    crickets(s, MONTAGE + 1.4, MONTAGE + 3.0, amp=0.006, seed=6155)
    place(s, noise_bed(3.2, amp=0.012, lo=300, hi=2000, lfo=0.2, seed=6156), READY)
    for k, t in enumerate((READY + 0.6, READY + 1.8)):
        place(s, chirp(3200 + 300 * k, amp=0.012), t, pan=0.3)
    place(s, bleat(amp=0.02, seed=6160), POUR + 0.3, pan=-0.4)
    place(s, pour(2.2, amp=0.06, seed=6161), POUR_T)
    place(s, trickle(3.0, amp=0.035, seed=6162), FLOW)
    place(s, trickle(4.0, amp=0.028, seed=6163), ARRIVE)
    place(s, pour(2.0, amp=0.04, seed=6164), ARRIVE + 0.8)
    # S5: by the pool (a breeze, the milk's soft trickle), the earrings (tinkles), the laying down, his steps away, the wind on the hilltop
    place(s, noise_bed(15.8, amp=0.01, lo=200, hi=1600, lfo=0.2, seed=6170), PRAISE)
    place(s, trickle(9.6, amp=0.012, seed=6171), PRAISE)
    place(s, tinkle(0.03, seed=6172), GIVE + 0.6, pan=0.3)
    place(s, tinkle(0.034, seed=6173), GIVE_T, pan=0.0)
    place(s, tinkle(0.03, seed=6174), LAY + 1.5, pan=0.0)
    steps(s, LEAVE + 0.6, WANDER - 0.6, step=0.6, amp=0.016, seed=6175, pan=-0.3)
    place(s, noise_bed(6.0, amp=0.03, lo=200, hi=2600, lfo=0.5, seed=6176), WANDER)
    place(s, gust(1.6, amp=0.05, seed=6177), WANDER + 1.6)
    place(s, gust(1.4, amp=0.04, seed=6178), WANDER + 4.0)
    # S6: the bazaar (a murmur, steps, a far donkey's bray as a grunt), the night hall (quiet, the lamps), the end: wind on Bisotun
    place(s, murmur(8.4, amp=0.02, seed=6180), BAZAAR)
    steps(s, BAZAAR + 0.4, KING - 0.4, step=0.45, amp=0.008, seed=6181, pan=0.4)
    place(s, noise_bed(12.6, amp=0.006, lo=150, hi=800, lfo=0.1, seed=6182), KING)
    place(s, crackle(12.6, amp=0.006, seed=6183), KING)
    place(s, noise_bed(5.2, amp=0.016, lo=200, hi=1600, lfo=0.25, seed=6184), END_CARD)


LINES = [("p6s5c", 2.3),
         ("p6s3a", 11.0), ("p6s3b", 15.8), ("p6s3c", 20.6), ("p6s3d", 28.4), ("p6s3e", 32.0), ("p6s3f", 41.3), ("p6s3g", 44.5), ("p6s3h", 48.2),
         ("p6s4a", 52.0), ("p6s4b", 60.0), ("p6s4c", 64.6), ("p6s4d", 67.8), ("p6s4e", 74.0),
         ("p6s5a", 77.9), ("p6s5b", 83.6), ("p6s5c", 87.7), ("p6s5d", 90.8), ("p6s5e", 99.2),
         ("p6s6a", 105.3), ("p6s6b", 109.8), ("p6s6c", 113.6), ("p6s6d", 119.0), ("p6s6e", 123.4)]
if __name__ == "__main__":
    build(6, TOTAL, music, sfx, LINES, f'{AUDIO}/part06.wav')
    print('done')
