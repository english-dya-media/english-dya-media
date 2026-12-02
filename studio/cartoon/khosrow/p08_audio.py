"""Part 8 · The False News — timing, music and sound.
Scene starts: s1 0 (hook: Bisotun at dusk: the old woman close: "Shirin? Haven't you heard? Shirin is dead."; Farhad close, stunned), s2 7.0
(title: Bisotun at dusk, the road far across the face), s3 11.6 (Khosrow's hall at night: "Khosrow's men found an old woman… who would say
anything for gold."; she bows: "Gold, my king? For gold, I'll say anything you like."; Khosrow, cold: "Go to Bisotun. Tell the stone-cutter…
that Shirin is dead."), s4 27.8 (Bisotun at dusk: "The old woman climbed the mountain, slowly, with her stick."; on the ledge: "Young man!
Why do you work so hard?" — "For Shirin. This road is for her." — "Shirin? Haven't you heard? Shirin is dead." — "Dead…? No… Shirin…";
the pick falls from his hand: "Farhad's pick fell from his hand… and the mountain went silent."; the empty ledge at nightfall, the pick and
the carved Shirin: "And there, on Bisotun, Farhad's story came to an end."), s5 62.6 (Shirin's hall: Lady A: "My queen… the stone-cutter,
Farhad… is gone."; Shirin: "He gave me everything… and I gave him nothing."; "Then a letter came from Khosrow."; the letter, in Khosrow's
voice: "I hear your stone-cutter is gone. Don't cry for him… the world is full of stone-cutters."; Shirin: "How cold your heart is,
Khosrow."), s6 87.2 (Mada'in at dusk, a light going out: "Not long after, in Mada'in, Queen Maryam fell ill… and passed away."; Shirin
writes: "And now it was Shirin who wrote a letter."; Khosrow reads it in her voice: "I hear your queen is gone. Don't cry for her… the
world is full of queens."; Khosrow: "My own words… she sent my own words back to me."; the snowy night: "And one snowy night, Khosrow rode
to Shirin's palace."), end card 116.0 (NEXT PART · The Snowy Night: Shirin's palace in the snow), end 121.2"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 121.2
S = {"s1": 0.0, "s2": 7.0, "s3": 11.6, "s4": 27.8, "s5": 62.6, "s6": 87.2}
END_CARD = 116.0
HOOK_F = 4.4                   # the hook: Farhad close, stunned
ENTER = 11.6                   # the night hall: the courtier brings in the old woman (narration)
GREED = 16.8                   # the old woman close: "Gold, my king?…"
ORDER = 20.8                   # Khosrow close: "Go to Bisotun…"
CLIMB = 27.8                   # Bisotun at dusk: she climbs the path with her stick (narration)
MEET = 32.8                    # the ledge: she comes to Farhad: "Young man! Why do you work so hard?"
FOR_HER = 38.0                 # Farhad close: "For Shirin. This road is for her."
LIE = 41.6                     # the old woman close: "Shirin? Haven't you heard? Shirin is dead."
BREAK = 46.0                   # Farhad close: "Dead…? No… Shirin…"
DROP = 50.2                    # insert: the pick falls from his hand onto the rock (narration)
DROP_T = DROP + 0.9            #   it hits the stone
SILENT = 55.4                  # the empty ledge at nightfall: the pick, the carved Shirin (narration)
NEWS = 62.6                    # Shirin's hall: Lady A brings the news
WEEP = 67.8                    # Shirin close: "He gave me everything…"
LETTER = 72.4                  # a messenger hands her Khosrow's letter (narration)
READ = 75.6                    # her view of the letter, in Khosrow's voice
COLD = 83.6                    # Shirin close: "How cold your heart is, Khosrow."
MARYAM = 87.2                  # Mada'in at dusk, a light in the palace goes out (narration)
WRITE = 94.2                   # Shirin's hand writes her letter (narration)
READ2 = 98.8                   # Khosrow's view of her letter, in her voice
WORDS = 104.2                  # Khosrow close: "My own words…"
RIDE = 109.6                   # the snowy night: Khosrow rides (narration)
FTHEME = [(0, 0.0, 1.2), (2, 1.2, 0.8), (3, 2.0, 1.4), (2, 3.4, 0.6), (1, 4.0, 0.6), (0, 4.6, 1.8)]   # Farhad: low, slow, warm
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme


def bells(m, notes, t0, step=0.6, amp=0.03, oct_=2):
    for deg, dt, dur in notes:
        place(m, bell(shur(deg, oct_ - 1) * 2, 1.6 + dur, amp), t0 + dt * step / 0.6)


def tap(amp=0.05, seed=0):
    """a walking stick tapping on stone"""
    r = np.random.default_rng(seed)
    n = int(0.08 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 700, 3200) * np.exp(-t * 70)
    return (x * amp * 3).astype(np.float32)


def taps(m, t0, t1, step=1.1, amp=0.04, seed=0, pan=0.0):
    k = 0
    for t in np.arange(t0, t1, step):
        place(m, tap(amp, seed + k), t, pan=pan); k += 1


def clatter(amp=0.12, seed=0):
    """an iron pick falling on rock: a ringing hit, a bounce, a scrape"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(1.6 * SR), np.float32)
    for dt, a in ((0.0, 1.0), (0.32, 0.45), (0.52, 0.22)):
        c = clang(amp * a, seed=seed + int(dt * 100), f0=1500 + 300 * r.random())
        i = int(dt * SR)
        out[i:i + len(c)] += c[: len(out) - i]
    s_ = scrape(0.5, amp=amp * 0.4, seed=seed + 9)
    i = int(0.62 * SR)
    out[i:i + len(s_)] += s_[: len(out) - i]
    return out


def scratch(dur, amp=0.02, seed=0):
    """a reed pen on paper"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 2500, 7000)
    e = (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 3.3 * t + r.random() * 6))) * np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.2)
    return (x * e * amp * 3).astype(np.float32)


def music(m):
    # S1 0-7.0: the lie (a dark held chord, a high bell), Farhad stunned (his theme, broken off)
    place(m, drone(34.65, 7.0, amp=0.05, a=0.6, r=1.4), 0.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.035, a=0.6, r=1.0, bright=4), 0.0)
    bells(m, [(7, 0, 1.2)], 3.6, amp=0.016)
    ney(m, FTHEME[:2], HOOK_F + 0.4, amp=0.022, octave=0, step=0.8)
    # S2 7.0-11.6: title over Bisotun at dusk
    place(m, drum(dur=2.8, f0=42, amp=0.75, noise=0.35), 7.0)
    place(m, drone(34.65, 4.6, amp=0.08, a=0.2, r=1.4), 7.0)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 4.4, amp=0.06, a=0.4, r=1.6, bright=5), 7.0)
    tanbur(m, [(0, 0), (1, 0.6), (0, 1.2), (3, 1.8), (2, 2.4), (1, 3.0), (0, 3.6)], 7.2, amp=0.18, low=True, step=0.6)
    # S3 11.6-27.8: the night hall (a low drone), her greed (a sly little figure), the order (Khosrow's theme, dark, a drum)
    place(m, drone(34.65, 16.2, amp=0.05, a=1.0, r=1.0), ENTER)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.03, a=1.0, r=1.0, bright=4), ENTER + 0.2)
    tanbur(m, [(4, 0), (3, 0.3), (4, 0.6), (2, 1.0), (1, 1.4)], GREED + 2.2, amp=0.05, step=0.7)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 7.0, amp=0.035, a=0.6, r=1.2, bright=4), ORDER)
    place(m, drum(dur=1.8, f0=42, amp=0.45, noise=0.3), ORDER + 4.6)
    # S4 27.8-62.6: the climb (wind, a slow pulse), the meeting (his theme, warm), the lie (a dark chord, a bell), the break (a held note),
    # the pick falls (silence), the night ledge (a lonely ney, a low drone)
    place(m, drone(36.71, 5.0, amp=0.04, a=1.0, r=0.8), CLIMB)
    for i, t in enumerate(np.arange(CLIMB + 0.5, MEET, 1.1)):
        place(m, drum(dur=0.8, f0=50, amp=0.10, noise=0.2), t)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.2, amp=0.03, a=0.8, r=1.0, bright=5), MEET)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.6, amp=0.03, a=0.6, r=1.0, bright=6), FOR_HER)
    ney(m, FTHEME[:4], FOR_HER + 0.4, amp=0.024, octave=0, step=0.6)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.4, amp=0.04, a=0.3, r=1.0, bright=4), LIE)
    bells(m, [(7, 0, 1.2)], LIE + 3.4, amp=0.016)
    place(m, drone(34.65, 4.2, amp=0.05, a=0.2, r=1.6), BREAK)
    place(m, pad([shur(0, -1), shur(3, -1)], 4.0, amp=0.03, a=1.0, r=1.4, bright=3), BREAK + 0.4)
    place(m, bell(110, 4.0, 0.03), DROP_T + 0.2)
    place(m, drone(34.65, 7.2, amp=0.045, a=1.6, r=2.0), SILENT)
    ney(m, FTHEME, SILENT + 0.8, amp=0.022, octave=0, step=0.85)
    # S5 62.6-87.2: Shirin's hall (a soft chord), her grief (the love theme, slow and low), the letter (sparse, cold tanbur), "how cold"
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.2, amp=0.03, a=0.8, r=1.0, bright=5), NEWS)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 4.6, amp=0.035, a=0.8, r=1.2, bright=4), WEEP)
    ney(m, LTHEME, WEEP + 0.4, amp=0.024, octave=0, step=0.75)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 11.2, amp=0.028, a=1.0, r=1.2, bright=4), LETTER)
    tanbur(m, [(4, 0), (2, 1.2), (1, 2.4), (0, 3.6)], READ + 0.6, amp=0.05, step=1.0)
    place(m, drum(dur=1.4, f0=46, amp=0.35, noise=0.3), COLD + 0.2)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 3.6, amp=0.035, a=0.4, r=1.2, bright=4), COLD)
    # S6 87.2-121.2: Mada'in at dusk (a bell, a falling chord), her letter (the same sparse figure, mirrored), his shame (Khosrow's theme,
    # slow, low), the snowy ride (wind, a drum pulse, his theme rising), the end card (a big drum, the love theme)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 7.0, amp=0.03, a=1.0, r=1.6, bright=4), MARYAM)
    bells(m, [(4, 0, 1.0), (2, 1.0, 1.0), (0, 2.0, 1.6)], MARYAM + 2.0, amp=0.016)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 4.6, amp=0.028, a=0.8, r=1.0, bright=5), WRITE)
    tanbur(m, [(0, 0), (1, 1.2), (2, 2.4), (4, 3.6)], READ2 + 0.6, amp=0.05, step=1.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.4, amp=0.028, a=1.0, r=1.0, bright=4), READ2)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.4, amp=0.03, a=0.6, r=1.2, bright=5), WORDS)
    tanbur(m, [(k[0], k[1]) for k in KTHEME[:5]], WORDS + 0.8, amp=0.045, step=0.9)
    place(m, drone(36.71, 6.4, amp=0.06, a=1.0, r=1.0), RIDE)
    for i, t in enumerate(np.arange(RIDE + 0.3, END_CARD, 0.6)):
        place(m, drum(dur=0.7, f0=56 if i % 2 == 0 else 62, amp=0.12 + 0.012 * i, noise=0.2), t)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], RIDE + 0.6, amp=0.06, step=0.7)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    ney(m, LTHEME, END_CARD + 0.5, amp=0.03, octave=0, step=0.7)


def sfx(s):
    # S1: wind on the mountain at dusk
    place(s, noise_bed(7.0, amp=0.016, lo=200, hi=2000, lfo=0.3, seed=8100), 0.0)
    # S2: wind
    place(s, noise_bed(4.6, amp=0.016, lo=200, hi=1800, lfo=0.2, seed=8110), 7.0)
    # S3: the night hall: room tone, lamps, her stick tapping, her steps
    place(s, noise_bed(16.2, amp=0.006, lo=150, hi=800, lfo=0.1, seed=8120), ENTER)
    place(s, crackle(16.2, amp=0.006, seed=8121), ENTER)
    taps(s, ENTER + 0.5, ENTER + 4.6, step=1.0, amp=0.04, seed=8122, pan=0.2)
    steps(s, ENTER + 0.3, ENTER + 4.8, step=0.5, amp=0.01, seed=8123, pan=0.2)
    # S4: wind; far strikes as she climbs; her stick on the path; the meeting (wind); the pick falls; the empty ledge (wind, crickets)
    place(s, noise_bed(27.6, amp=0.018, lo=200, hi=2400, lfo=0.3, seed=8130), CLIMB)
    for k, t in enumerate(np.arange(CLIMB + 0.6, MEET - 0.2, 0.9)):
        place(s, strike(0.05, seed=8131 + k), t, pan=0.3)
    taps(s, CLIMB + 0.4, CLIMB + 4.6, step=0.9, amp=0.025, seed=8140, pan=-0.2)
    taps(s, MEET + 0.1, MEET + 1.9, step=0.6, amp=0.04, seed=8145, pan=-0.3)
    place(s, clatter(0.12, seed=8150), DROP_T)
    place(s, gust(1.6, amp=0.04, seed=8151), DROP + 2.6)
    place(s, noise_bed(7.2, amp=0.02, lo=200, hi=1800, lfo=0.3, seed=8152), SILENT)
    crickets(s, SILENT + 2.2, NEWS - 0.6, amp=0.006, seed=8153)
    # S5: the hall (lamps, a quiet room), her steps, the letter's rustle
    place(s, noise_bed(24.6, amp=0.006, lo=150, hi=900, lfo=0.1, seed=8160), NEWS)
    place(s, crackle(24.6, amp=0.006, seed=8161), NEWS)
    steps(s, NEWS + 0.2, NEWS + 2.0, step=0.5, amp=0.012, seed=8162, pan=0.3)
    place(s, rustle(0.02, dur=0.8, seed=8163), LETTER + 1.6, pan=0.2)
    place(s, rustle(0.022, dur=0.9, seed=8164), READ + 0.2)
    place(s, rustle(0.02, dur=0.7, seed=8165), COLD + 1.6)
    # S6: Mada'in at dusk (wind, a far bell), the pen, her letter read (rustle), the snowy night (a storm wind, hooves muffled, a snort)
    place(s, noise_bed(7.0, amp=0.014, lo=200, hi=1600, lfo=0.2, seed=8170), MARYAM)
    place(s, scratch(4.0, amp=0.02, seed=8171), WRITE + 0.3)
    place(s, crackle(4.6, amp=0.006, seed=8172), WRITE)
    place(s, rustle(0.02, dur=0.8, seed=8173), READ2 + 0.2)
    place(s, noise_bed(5.4, amp=0.006, lo=150, hi=800, lfo=0.1, seed=8174), WORDS)
    place(s, noise_bed(TOTAL - RIDE, amp=0.07, lo=300, hi=3200, lfo=0.4, seed=8175), RIDE)
    hooves(s, RIDE + 0.3, END_CARD - 0.2, step=0.42, amp=0.03, pan=0.0, seed=8176)
    place(s, snort(amp=0.05, seed=8177), RIDE + 3.2, pan=0.2)


LINES = [("p8s4d", 0.5),
         ("p8s3a", 12.0), ("p8s3b", 17.1), ("p8s3c", 21.1),
         ("p8s4a", 28.2), ("p8s4b", 34.8), ("p8s4c", 38.3), ("p8s4d", 41.8), ("p8s4e", 46.8), ("p8s4f", 50.7), ("p8s4g", 56.6),
         ("p8s5a", 63.3), ("p8s5b", 68.4), ("p8s5c", 72.7), ("p8s5d", 75.9), ("p8s5e", 84.0),
         ("p8s6a", 87.6), ("p8s6b", 94.5), ("p8s6c", 99.1), ("p8s6d", 104.5), ("p8s6e", 110.2)]
if __name__ == "__main__":
    build(8, TOTAL, music, sfx, LINES, f'{AUDIO}/part08.wav')
    print('done')
