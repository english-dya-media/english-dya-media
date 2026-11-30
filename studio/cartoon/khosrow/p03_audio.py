"""Part 3 · The Spring — timing, music and sound.
Scene starts: s1 0 (hook: Shirin at a spring in a green valley, Shabdiz drinking; Khosrow on his horse, far away: "Who is she…? She's like the
moon in the water."), s2 6.6 (title: the valley and the spring), s3 11.2 (Mada'in: jealous courtiers whisper to King Hormoz: "the prince wants
your throne!" — "My own son? Bring him to me!"; that night the old counsellor: "Leave the city tonight."; "Then I'll go to Armenia… to Shirin.";
at dusk Khosrow tells his servants: "If a girl comes here on a black horse… take care of her."), s4 36.0 (Shirin, tired and dusty, stops at
the spring; Khosrow rides down the hill and sees her from far away; their eyes meet; he looks away; she rides off: "A stranger! Quick,
Shabdiz…"; "Wait…! She's gone."), s5 66.6 (Shirin reaches Mada'in: "The prince… has gone away." — "Gone? Where?" — "To Armenia."; Khosrow
reaches Armenia: Mahin Banu: "My home is your home." — "But… where is Shirin?" — "She rode away on Shabdiz…"), s6 98.2 (Shapur: "The girl at
the spring… was Shirin!"; "Then bring her back to me, Shapur. Go!"; a messenger: "Your father, the king… is dead. Iran needs a king.";
"My father…"; Khosrow rides back to Mada'in: "…and once again, he missed Shirin."), end card 130.2 (NEXT PART · The Rebel General),
end 135.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 135.4
S = {"s1": 0.0, "s2": 6.6, "s3": 11.2, "s4": 36.0, "s5": 66.6, "s6": 98.2}
END_CARD = 130.2
HALL = 11.2                    # Hormoz on his throne; the courtiers whisper
WHISPER = 16.4                 # "My king… the prince wants your throne!"
ANGRY = 19.0                   # "My own son? Bring him to me!"
NIGHT = 22.0                   # the counsellor at night: "Leave the city tonight."
ARMENIA_GO = 27.4              # "Then I'll go to Armenia… to Shirin."
DUSK = 30.4                    # at dusk, by his horse: "If a girl comes here on a black horse…"
VALLEY = 36.0                  # Shirin rides into the valley
POOL = 42.0                    # she kneels at the spring; Shabdiz drinks
HILL = 46.6                    # Khosrow rides down the hill
SEES = 51.0                    # "Who is she…?"
EYES = 54.6                    # their eyes meet; he looks away
AWAY = 59.0                    # "A stranger! Quick, Shabdiz…" — she gallops off
GONE = 63.4                    # "Wait…! She's gone."
MADAIN = 66.6                  # Shirin rides into Mada'in
MAID_T = 70.0                  # the maid: "…but he has gone away."
WHERE = 75.2                   # "Gone? Where?" — "To Armenia."
ALL_WAY = 78.4                 # "To Armenia…? And I came all the way here!"
ARMENIA = 82.6                 # Khosrow rides into Mahin Banu's camp
WELCOME = 85.4                 # Mahin Banu: "My home is your home."
WHERE_S = 90.2                 # "But… where is Shirin?"
RODE_AWAY = 93.8               # "She rode away on Shabdiz…"
SHAPUR_T = 98.2                # Shapur: "The girl at the spring… was Shirin!"
LET_GO = 102.8                 # "Shirin?! And I let her go…"
PALACE = 105.2                 # "She's in Mada'in now…"
GO = 108.6                     # "Then bring her back to me, Shapur. Go!"
RIDER = 112.2                  # a messenger gallops in
NEWS = 114.0                   # "Your father, the king… is dead."
MY_FATHER = 120.8              # "My father…"
BACK = 123.6                   # Khosrow rides back to Mada'in
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme (part 1)
KTHEME_LOW = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (1, 3.8, 1.4)]


def music(m):
    # S1 0-6.6: the spring: soft bells, the love theme
    place(m, drone(36.71, 6.6, amp=0.045, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 6.2, amp=0.04, a=1.0, r=1.6, bright=6), 0.2)
    shimmer(m, 0.3, 2.4, amp=0.012, seed=3001, base=1320.0)
    ney(m, LTHEME, 2.8, amp=0.032, step=0.6)
    # S2 6.6-11.2: title
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.6)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.4, amp=0.06, a=0.4, r=1.6, bright=6), 6.6)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 6.8, amp=0.2, low=True, step=0.55)
    ney(m, KTHEME, 7.0, amp=0.035, step=0.62)
    # S3 11.2-36.0: the court (slow drums, a dark pad), the whisper (a sly little figure), the king's anger (a big drum), night (a low pad,
    # a ney), the decision (Khosrow's theme), dusk (a held chord)
    for t in np.arange(HALL, WHISPER, 1.2):
        place(m, drum(dur=0.9, f0=62, amp=0.14, noise=0.12), t)
    place(m, drone(36.71, 7.8, amp=0.05, a=0.8, r=0.8), HALL)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 7.6, amp=0.04, a=1.0, r=0.8, bright=4), HALL)
    for i, t in enumerate(np.arange(WHISPER + 0.2, WHISPER + 2.2, 0.25)):
        place(m, pluck_fast(shur([3, 2, 3, 1, 2, 0, 1, 0][i % 8], -1), 0.5, amp=0.05), t, pan=-0.2)
    place(m, drum(dur=1.8, f0=48, amp=0.5, noise=0.25), ANGRY + 0.1)
    place(m, drone(34.65, 3.0, amp=0.07, a=0.1, r=0.8), ANGRY)
    place(m, drone(36.71, 8.4, amp=0.04, a=1.0, r=1.0), NIGHT)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.2, amp=0.03, a=1.0, r=1.2, bright=4), NIGHT)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.6)], NIGHT + 0.6, amp=0.028, step=0.9)
    ney(m, KTHEME, ARMENIA_GO + 0.3, amp=0.032, step=0.55)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.6, amp=0.04, a=0.8, r=1.6, bright=5), DUSK)
    tanbur(m, [(0, 0), (2, 0.6), (4, 1.2), (2, 1.8), (0, 2.6)], DUSK + 2.6, amp=0.07, step=0.6)
    # S4 36.0-66.6: the valley (a light tanbur), the pool (water bells), the rider on the hill (Khosrow's theme), "Who is she…?" (the love
    # theme), the eyes (a shimmer, a held chord), the flight (quick drums), "She's gone." (a falling line)
    place(m, pad([shur(0), shur(2), shur(4)], 6.0, amp=0.035, a=1.0, r=1.4, bright=5), VALLEY)
    tanbur(m, [(0, 0), (2, 0.6), (1, 1.2), (2, 1.8), (4, 2.4), (2, 3.0), (0, 3.8)], VALLEY + 0.6, amp=0.07, step=0.7)
    shimmer(m, POOL + 0.4, 3.0, amp=0.01, seed=3002, base=1760.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.6, amp=0.035, a=1.0, r=1.4, bright=5), POOL)
    ney(m, KTHEME, HILL + 0.4, amp=0.032, step=0.62)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.0, amp=0.045, a=0.8, r=1.8, bright=6), SEES)
    ney(m, LTHEME, SEES + 0.2, amp=0.036, step=0.6)
    shimmer(m, EYES, 2.6, amp=0.016, seed=3003, base=1320.0)
    place(m, bell(880, 2.6, 0.03), EYES + 0.3)
    place(m, drum(dur=1.2, f0=56, amp=0.3, noise=0.2), AWAY)
    for i, t in enumerate(np.arange(AWAY + 0.4, GONE, 0.3)):
        place(m, drum(dur=0.45, f0=70 if i % 2 else 60, amp=0.1, noise=0.1), t)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.2, amp=0.035, a=0.6, r=1.4, bright=4), GONE)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.8)], GONE + 0.8, amp=0.03, step=0.9)
    # S5 66.6-98.2: Mada'in (the city's tanbur), the news (a drop), "all the way here!" (a sad little turn), Armenia (a warm welcome), the
    # question, Mahin Banu's answer (the love theme, slow)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.4, amp=0.04, a=0.6, r=1.2, bright=6), MADAIN)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (2, 1.5), (5, 2.0), (4, 2.5)], MADAIN + 0.2, amp=0.08, step=0.6)
    place(m, pad([shur(0), shur(2), shur(4)], 5.0, amp=0.03, a=1.0, r=1.2, bright=5), MAID_T)
    place(m, drone(34.65, 3.2, amp=0.05, a=0.2, r=1.0), WHERE)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.0, amp=0.035, a=0.6, r=1.4, bright=4), ALL_WAY)
    tanbur(m, [(2, 0), (1, 0.5), (0, 1.0)], ALL_WAY + 2.6, amp=0.06, step=0.6)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 7.6, amp=0.04, a=0.8, r=1.6, bright=6), ARMENIA)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (4, 1.6), (2, 2.0), (4, 2.6), (5, 3.0), (7, 3.4)], ARMENIA + 0.2, amp=0.09, step=0.6)
    place(m, pad([shur(0), shur(2), shur(4)], 3.6, amp=0.035, a=0.8, r=1.2, bright=5), WHERE_S)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.035, a=0.8, r=1.6, bright=4), RODE_AWAY)
    ney(m, LTHEME, RODE_AWAY + 0.4, amp=0.03, step=0.66)
    # S6 98.2-135.4: Shapur's news (a lift), "Go!" (drums), the messenger (hooves, a horn), the death (a deep drum, a drone, silence),
    # the ride back (Khosrow's theme low), the end card
    tanbur(m, [(4, 0), (5, 0.3), (7, 0.6)], SHAPUR_T + 0.4, amp=0.09, step=0.5)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.6, amp=0.045, a=0.4, r=1.4, bright=6), SHAPUR_T)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 2.4, amp=0.035, a=0.4, r=1.0, bright=4), LET_GO)
    place(m, pad([shur(0), shur(2), shur(4)], 3.4, amp=0.035, a=0.6, r=1.0, bright=5), PALACE)
    for t in (GO + 0.4, GO + 1.6, GO + 2.8):
        place(m, drum(dur=1.0, f0=58, amp=0.25, noise=0.15), t)
    tanbur(m, [(0, 0), (2, 0.3), (4, 0.6), (5, 0.9)], GO + 1.8, amp=0.09, step=0.6)
    place(m, horn(dur=2.0, amp=0.06), RIDER + 0.2)
    place(m, drum(dur=3.2, f0=40, amp=0.9, noise=0.45), NEWS + 2.4)
    place(m, drone(34.65, 6.6, amp=0.07, a=0.4, r=2.0), NEWS + 2.4)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 6.0, amp=0.04, a=1.0, r=2.0, bright=4), NEWS + 2.8)
    place(m, bell(220, 3.0, 0.04), MY_FATHER + 0.4)
    place(m, drone(36.71, 6.6, amp=0.05, a=1.0, r=1.0), BACK)
    ney(m, KTHEME_LOW, BACK + 0.6, amp=0.035, step=0.62)
    for t in np.arange(BACK + 0.4, END_CARD, 1.2):
        place(m, drum(dur=0.9, f0=56, amp=0.13, noise=0.12), t)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


def sfx(s):
    # S1: the spring: water falling into the pool, birds, the horse drinking
    place(s, river(6.6, 0.02, seed=3100), 0.0)
    for k, t in enumerate((0.5, 1.4, 4.4)):
        place(s, chirp(3100 + 260 * k, amp=0.012), t, pan=0.4 - 0.3 * k)
    place(s, splash(0.03, seed=3101, dur=0.5), 1.0, pan=-0.2)
    hooves(s, 2.6, 6.6, step=0.42, amp=0.025, pan=0.0, seed=3102)
    # S2: the valley
    place(s, river(4.6, 0.01, seed=3110), 6.6)
    for k, t in enumerate((7.2, 7.6, 9.6)):
        place(s, chirp(3000 + 300 * k, amp=0.012), t, pan=0.4 - 0.3 * k)
    # S3: the hall (a big quiet room), the whisper, night (crickets, a lamp), dusk (the city, a horse)
    place(s, noise_bed(10.8, amp=0.008, lo=150, hi=900, lfo=0.1, seed=3120), HALL)
    place(s, murmur(4.0, amp=0.012, seed=3121), HALL + 0.6)
    crickets(s, NIGHT, DUSK, amp=0.005, seed=3122)
    place(s, crackle(8.4, amp=0.015, seed=3123), NIGHT)
    steps(s, NIGHT + 0.2, NIGHT + 1.4, step=0.5, amp=0.01, seed=3124, pan=0.3)
    place(s, noise_bed(5.6, amp=0.012, lo=200, hi=1400, lfo=0.2, seed=3125), DUSK)
    place(s, snort(amp=0.05, seed=3126), DUSK + 1.0, pan=-0.3)
    place(s, murmur(5.0, amp=0.01, seed=3127), DUSK + 0.4)
    # S4: the valley and the spring: water all through, birds; hooves; splashes; the gallop away
    place(s, river(30.6, 0.012, seed=3130), VALLEY)
    for k, t in enumerate((36.6, 37.4, 40.2, 43.0, 45.8, 48.0, 52.6, 57.2, 64.8)):
        place(s, chirp(3200 + 260 * (k % 4), amp=0.012), t, pan=0.5 - 0.12 * k)
    hooves(s, VALLEY + 0.2, VALLEY + 5.0, step=0.5, amp=0.03, pan=-0.2, seed=3131)
    place(s, snort(amp=0.05, seed=3132), POOL + 0.6, pan=-0.3)
    for t in (POOL + 1.4, POOL + 2.6, POOL + 3.6):
        place(s, splash(0.03, seed=int(t * 10), dur=0.5), t, pan=0.1)
    hooves(s, HILL + 0.2, HILL + 4.2, step=0.45, amp=0.03, pan=-0.4, seed=3133)
    place(s, neigh(0.05, seed=3134), AWAY + 0.4, pan=0.2)
    hooves(s, AWAY + 1.2, GONE + 1.0, step=0.36, amp=0.05, pan=0.3, seed=3135, gallop=True)
    # S5: Mada'in by day (the city), Armenia (birds, a breeze)
    place(s, murmur(16.0, amp=0.012, seed=3140), MADAIN)
    hooves(s, MADAIN, MADAIN + 3.0, step=0.42, amp=0.03, pan=0.2, seed=3141)
    place(s, noise_bed(15.6, amp=0.012, lo=300, hi=1800, lfo=0.2, seed=3142), ARMENIA)
    hooves(s, ARMENIA, ARMENIA + 2.6, step=0.42, amp=0.03, pan=-0.2, seed=3143)
    for k, t in enumerate((83.4, 87.0, 91.6, 95.8)):
        place(s, chirp(3100 + 300 * (k % 3), amp=0.011), t, pan=0.3 - 0.2 * k)
    # S6: the meadow; Shapur's running steps; the messenger's gallop; silence after the news; the ride back
    place(s, noise_bed(37.2, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=3150), SHAPUR_T)
    steps(s, SHAPUR_T, SHAPUR_T + 1.4, step=0.28, amp=0.014, seed=3151, pan=-0.3)
    hooves(s, RIDER - 0.6, NEWS + 0.2, step=0.36, amp=0.06, pan=0.3, seed=3152, gallop=True)
    place(s, neigh(0.05, seed=3153), NEWS - 0.2, pan=0.3)
    place(s, snort(amp=0.04, seed=3154), NEWS + 3.4, pan=0.4)
    hooves(s, BACK + 0.2, END_CARD + 2.0, step=0.36, amp=0.05, pan=-0.1, seed=3155, gallop=True)
    for k, t in enumerate((99.0, 104.0, 109.4, 124.8)):
        place(s, chirp(3200 + 260 * (k % 3), amp=0.011), t, pan=0.4 - 0.2 * k)


LINES = [("p3s4d", 2.9),
         ("p3s3a", 11.6), ("p3s3b", 16.6), ("p3s3c", 19.2), ("p3s3d", 22.6), ("p3s3e", 27.6), ("p3s3f", 30.8),
         ("p3s4a", 36.4), ("p3s4b", 42.4), ("p3s4c", 46.9), ("p3s4d", 51.2), ("p3s4e", 55.0), ("p3s4f", 59.2), ("p3s4g", 63.8),
         ("p3s5a", 66.9), ("p3s5b", 70.2), ("p3s5c", 75.4), ("p3s5d", 77.2), ("p3s5e", 78.6), ("p3s5f", 82.9), ("p3s5g", 85.6), ("p3s5h", 90.4),
         ("p3s5i", 94.0),
         ("p3s6a", 98.6), ("p3s6b", 103.0), ("p3s6c", 105.4), ("p3s6d", 108.8), ("p3s6e", 114.2), ("p3s6f", 118.0), ("p3s6g", 121.4),
         ("p3s6h", 124.0)]
if __name__ == "__main__":
    build(3, TOTAL, music, sfx, LINES, f'{AUDIO}/part03.wav')
    print('done')
