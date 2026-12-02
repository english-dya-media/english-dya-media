"""Part 9 · The Snowy Night — timing, music and sound.
Scene starts: s1 0 (hook: Khosrow on his horse in the snow: "I am the king! No gate is closed to me!"; Shirin on the roof: "This gate is."),
s2 6.4 (title: Shirin's palace in the snow), s3 11.0 (the snowy night: "Shirin saw Khosrow riding through the snow… and she closed her
gate."; the doors swing shut; at the gate: "Shirin! It's me, Khosrow! Open the gate!"; she comes to the parapet with a lamp: "Why now,
Khosrow? Why tonight?" — "It's cold, and the snow is deep. Let me in." — "You married Maryam… and then you found Shakar, in Isfahan. And
now you remember Shirin?" — "I never stopped loving you, Shirin." — "Then don't come to me in secret, like a thief. Come as a husband… in
the light of day." — "I am the king! No gate is closed to me!" — "This gate is." — "Then keep your gate… and your pride!"; he gallops away:
"Khosrow rode away in anger… and Shirin cried until morning."), s4 63.6 (Shirin rides through the snowy night: "Shirin couldn't sleep. In
secret, she rode after him to his camp."; Khosrow's tent: Barbad plays the lute: "In the king's tent, his musician Barbad played the song of
Khosrow's heart…"; Shirin's tent: Nakisa plays the harp, her shadow inside: "…and close by, Nakisa answered with the song of Shirin's
heart."; the two songs answer each other (music only); Khosrow: "That song… Shirin? Is it you?"; she comes out of her tent: "Yes, Khosrow.
It's me."; "Forgive me. I'll come to you as a husband… before the whole world." — "Then my gate is open… forever."), s5 103.2 (the wedding in
Mada'in: "So in Mada'in, Khosrow and Shirin were married at last… and the whole city celebrated."; the throne hall by day: "Shirin was the
queen now… and the king's wisest adviser."; Shirin: "Listen to your people, Khosrow. A fair king is never forgotten."; Khosrow: "With you
beside me… I'll be that king."), s6 123.4 (years later, the hall at night: "Years passed. But in the dark corners of the palace… someone
was watching."; Shiruyeh in the shadows: "Khosrow's own son… Shiruyeh." — "One day, that throne will be mine."), end card 134.6 (NEXT PART
· Shiruyeh: the throne in the dark hall), end 139.8"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 139.8
S = {"s1": 0.0, "s2": 6.4, "s3": 11.0, "s4": 63.6, "s5": 103.2, "s6": 123.4}
END_CARD = 134.6
HOOK_B = 3.7                   # the hook: Shirin close on the roof: "This gate is."
ARRIVE = 11.0                  # the wide: Shirin's palace in the snow, a rider coming (narration)
CLOSE = 13.4                   # the gate close: the doors swing shut
SHUT = CLOSE + 1.9             #   they meet (a heavy thud)
CALL = 16.8                    # the gate wide: Khosrow rides up and calls: "Shirin! It's me, Khosrow! Open the gate!"
ROOF = 21.2                    # the gate wide: Shirin steps to the parapet with a lamp
WHY = 22.6                     # Shirin close: "Why now, Khosrow? Why tonight?"
COLD = 27.0                    # Khosrow close on his horse: "It's cold, and the snow is deep. Let me in."
BLAME = 30.8                   # Shirin close: "You married Maryam… and then you found Shakar, in Isfahan." "And now you remember Shirin?"
LOVE = 39.4                    # Khosrow close: "I never stopped loving you, Shirin."
THIEF = 42.3                   # Shirin close: "Then don't come to me in secret, like a thief." "Come as a husband… in the light of day."
KING = 49.2                    # Khosrow close, angry: "I am the king! No gate is closed to me!"
THIS = 52.7                    # Shirin close: "This gate is."
PRIDE = 55.0                   # Khosrow close: "Then keep your gate… and your pride!" (he wheels his horse)
TURN_T = PRIDE + 2.4           #   the horse turns
AWAY = 58.0                    # the gate wide: he gallops off into the snow (narration)
CRY = 60.2                     # Shirin close behind the parapet, in tears (narration)
RIDE = 63.6                    # Shirin rides through the snowy night in her dark cloak (narration)
BARBAD = 68.8                  # Khosrow's tent: Barbad plays the lute before the king (narration)
NAKISA = 75.8                  # Shirin's tent at night: Nakisa plays the harp outside, her shadow inside (narration)
DUET = 81.6                    # the two songs answer each other: Barbad close, Khosrow listening, Shirin's shadow (music only)
DUET_K = 83.4                  #   Khosrow close, listening
DUET_S = 85.6                  #   Shirin's shadow close, her hand on her heart
HEARS = 87.4                   # Khosrow close: "That song… Shirin? Is it you?"
OUT = 90.6                     # Shirin comes out of her tent: "Yes, Khosrow. It's me."
PEACE = 94.2                   # the two of them in the snow: "Forgive me. I'll come to you as a husband…" "Then my gate is open… forever."
WEDDING = 103.2                # the wedding in Mada'in at night (narration)
QUEEN = 110.8                  # the throne hall by day: Khosrow on the throne, Shirin beside him (narration)
ADVICE = 115.0                 # Shirin close: "Listen to your people, Khosrow…"
PROMISE = 120.0                # Khosrow close on the throne: "With you beside me… I'll be that king."
YEARS = 123.4                  # the hall at night, years later (narration)
SON = 129.2                    # Shiruyeh in the shadows: "Khosrow's own son… Shiruyeh." "One day, that throne will be mine."
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme
DARK = [(0, 0.0), (1, 0.9), (0, 1.8), (-1, 2.7), (0, 3.6)]          # Shiruyeh: a low figure that never resolves


def harp_note(f, dur=2.6, amp=0.05, seed=0):
    """one plucked string of the chang (an angular harp): a bright Karplus-Strong string with a long ring and a soft bell partial"""
    r = np.random.default_rng(seed)
    N = max(2, int(round(SR / f)))
    reps = int(dur * SR / N) + 1
    buf = (r.random(N) * 2 - 1).astype(np.float32)
    rows = [buf]
    for _ in range(reps - 1):
        buf = 0.9985 * 0.5 * (buf + np.roll(buf, -1)); rows.append(buf)
    out = np.concatenate(rows)[: int(dur * SR)]
    out = highpass(out, 220)
    t = np.arange(len(out)) / SR
    out = out + 0.25 * np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2)
    out *= np.minimum(1, t / 0.004)
    return (out * amp).astype(np.float32)


def harp(m, notes, t0, amp=0.05, step=0.5, octave=1, pan=0.25, roll=False):
    """notes: (scale degree, beat); roll=True adds a quick grace note below each one (the harpist's ripple)"""
    for k, (deg, dt) in enumerate(notes):
        t = t0 + dt * step
        place(m, harp_note(shur(deg, octave), 2.8, amp, seed=k), t, pan=pan)
        if roll:
            place(m, harp_note(shur(deg - 2, octave), 1.6, amp * 0.5, seed=k + 50), t - 0.07, pan=pan)


def lute(m, notes, t0, amp=0.12, step=0.5, pan=-0.25, low=True):
    """Barbad's lute (barbat): the series' plucked tanbur, with the low string under the first note of each phrase"""
    tanbur(m, notes, t0, amp=amp, pan=pan, low=low, step=step)


def thud_door(amp=0.25, seed=0):
    """two heavy wooden doors meeting: a low knock, a rattle of the iron bar"""
    out = np.zeros(int(1.2 * SR), np.float32)
    k = knock(amp)
    out[: len(k)] += k
    d = drum(dur=0.9, f0=58, amp=amp * 0.9, noise=0.4)
    out[: len(d)] += d
    r = np.random.default_rng(seed)
    n = int(0.25 * SR); t = np.arange(n) / SR
    rat = bandpass(r.standard_normal(n).astype(np.float32), 1800, 5000) * np.exp(-t * 18) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 26 * t)))
    i = int(0.12 * SR)
    out[i:i + n] += rat * amp * 0.35
    return out


def murmur_crowd(dur, amp=0.03, seed=0):
    return murmur(dur, amp=amp, seed=seed)


# ---- copies of the wedding helpers of leyli/p04_audio.py (a series keeps its own)
def clap(amp=0.06, seed=0):
    """one hand clap: a short bright burst"""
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


def daf(m, t0, t1, beat=0.5, amp=0.2, seed=0, pattern=(1, 0, 0.6, 0.6)):
    """a frame drum: low "dum" on the first beat, bright "tak"s after"""
    k = 0
    t = t0
    while t < t1:
        w = pattern[k % len(pattern)]
        if w:
            if k % len(pattern) == 0:
                place(m, drum(dur=0.6, f0=78, amp=amp * w, noise=0.35), t)
            else:
                place(m, clap(amp * 0.6 * w, seed=seed + k), t, pan=0.15)
                place(m, drum(dur=0.25, f0=150, amp=amp * 0.35 * w, noise=0.6), t)
        t += beat / 2
        k += 1


def trill(dur=1.6, amp=0.03, f0=880.0, seed=0):
    """a women's joyful trill at a wedding (a fast warble, far off)"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.06 * np.sign(np.sin(2 * np.pi * 9.0 * t)) * 0.5 + 0.02 * np.sin(2 * np.pi * 2.0 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    e = np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.3).clip(0, 1)
    return lowpass((x * e * amp).astype(np.float32), 3000)


def music(m):
    # S1 0-6.4: the hook (a cold held chord, a drum under the shout; a high bell under her answer)
    place(m, drone(36.71, 6.4, amp=0.05, a=0.4, r=1.4), 0.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.6, amp=0.035, a=0.4, r=0.8, bright=4), 0.0)
    place(m, drum(dur=1.6, f0=46, amp=0.45, noise=0.3), 1.6)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 2.7, amp=0.03, a=0.3, r=1.0, bright=5), HOOK_B)
    place(m, bell(shur(4, 1), 2.4, 0.025), HOOK_B + 1.9)
    # S2 6.4-11.0: title over the palace in the snow (a big drum, Khosrow's theme on the tanbur)
    place(m, drum(dur=2.8, f0=42, amp=0.75, noise=0.35), 6.4)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.4)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.4, amp=0.06, a=0.4, r=1.6, bright=5), 6.4)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], 6.6, amp=0.16, low=True, step=0.6)
    # S3 11.0-63.6: the snowy night: a cold drone; the doors (a low chord); the call (his theme, hopeful); the quarrel (sparse plucks, a
    # slow pulse that grows), "I am the king!" (a drum), "This gate is." (silence and one bell), he gallops off (drums), she weeps (the ney)
    place(m, drone(36.71, 20.0, amp=0.045, a=1.4, r=1.6), ARRIVE)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.2, amp=0.03, a=1.0, r=1.2, bright=4), ARRIVE)
    place(m, pad([shur(1, -1), shur(5, -1)], 3.0, amp=0.035, a=0.4, r=1.2, bright=3), SHUT - 0.2)
    tanbur(m, [(k[0], k[1]) for k in KTHEME[:4]], CALL + 0.4, amp=0.07, step=0.55)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 5.0, amp=0.025, a=1.0, r=1.4, bright=5), ROOF)
    ney(m, LTHEME[:3], ROOF + 0.4, amp=0.018, octave=0, step=0.7)
    place(m, drone(34.65, 18.0, amp=0.04, a=2.0, r=1.0), COLD)
    tanbur(m, [(4, 0), (3, 1.0), (2, 2.0), (1, 3.0)], BLAME + 0.6, amp=0.045, step=1.1)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 6.0, amp=0.03, a=1.0, r=1.2, bright=4), BLAME + 2.4)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.0, amp=0.025, a=0.8, r=1.2, bright=5), LOVE)
    for i, t in enumerate(np.arange(THIEF + 0.4, KING, 1.2)):
        place(m, drum(dur=0.9, f0=52, amp=0.07 + 0.01 * i, noise=0.2), t)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.5, amp=0.04, a=0.2, r=1.0, bright=5), KING)
    place(m, drum(dur=1.8, f0=44, amp=0.5, noise=0.3), KING + 0.2)
    place(m, drum(dur=1.4, f0=48, amp=0.35, noise=0.3), KING + 1.6)
    place(m, bell(shur(4, 1), 2.6, 0.03), THIS + 1.4)
    place(m, pad([shur(1, -1), shur(5, -1)], 3.0, amp=0.035, a=0.2, r=1.0, bright=4), PRIDE)
    for i, t in enumerate(np.arange(PRIDE + 2.4, CRY, 0.4)):
        place(m, drum(dur=0.6, f0=58 if i % 2 else 52, amp=0.2, noise=0.25), t)
    place(m, drone(36.71, 4.0, amp=0.05, a=0.6, r=2.0), CRY)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 3.4, amp=0.03, a=0.6, r=1.6, bright=4), CRY)
    ney(m, LTHEME, CRY + 0.3, amp=0.022, octave=0, step=0.55)
    # S4 63.6-103.2: the night ride (a drum pulse, wind); Barbad's lute (Khosrow's theme, warm); Nakisa's harp (the love theme, high); the two
    # answer each other; "Is it you?" (a held chord); she comes out (the harp alone); peace (the love theme on the ney over a warm pad)
    place(m, drone(36.71, 5.2, amp=0.05, a=0.6, r=1.0), RIDE)
    for i, t in enumerate(np.arange(RIDE + 0.3, BARBAD - 0.2, 0.55)):
        place(m, drum(dur=0.6, f0=56 if i % 2 == 0 else 62, amp=0.10, noise=0.2), t)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 7.0, amp=0.03, a=1.0, r=1.0, bright=5), BARBAD)
    lute(m, [(0, 0), (2, 1), (4, 2), (5, 3), (4, 5), (3, 6), (2, 7), (0, 9), (2, 10), (3, 11), (2, 12)], BARBAD + 0.4, amp=0.11, step=0.5)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 6.0, amp=0.025, a=1.0, r=1.2, bright=6), NAKISA)
    harp(m, [(7, 0), (8, 1), (9, 2), (11, 4), (10, 5), (9, 6), (7, 8), (8, 9), (9, 10)], NAKISA + 0.3, amp=0.05, step=0.5, octave=0, roll=True)
    # the duet: phrase and answer
    lute(m, [(0, 0), (2, 1), (4, 2), (5, 3), (4, 4)], DUET, amp=0.34, step=0.36)
    harp(m, [(11, 0), (10, 1), (9, 2), (8, 3), (7, 4)], DUET + 1.9, amp=0.15, step=0.36, octave=0, roll=True)
    lute(m, [(4, 0), (5, 1), (7, 2), (5, 3), (4, 4)], DUET_K + 0.3, amp=0.3, step=0.4)
    harp(m, [(9, 0), (11, 1), (12, 2), (11, 3), (9, 4)], DUET_K + 1.2, amp=0.14, step=0.4, octave=0)
    lute(m, [(2, 0), (4, 0.5)], DUET_S + 0.2, amp=0.26, step=0.4)
    harp(m, [(9, 0), (11, 0.5), (14, 1.2)], DUET_S + 0.2, amp=0.14, step=0.4, octave=0, roll=True)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(4)], 6.0, amp=0.08, a=1.4, r=1.6, bright=6), DUET)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.4, amp=0.03, a=0.4, r=1.4, bright=5), HEARS)
    harp(m, [(7, 0), (9, 1), (11, 2), (14, 3.4)], OUT + 0.2, amp=0.04, step=0.45, octave=0)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(2, 1)], 9.0, amp=0.04, a=1.6, r=2.4, bright=6), PEACE)
    ney(m, LTHEME, PEACE + 0.6, amp=0.024, octave=0, step=0.8)
    harp(m, [(14, 0), (11, 0.6), (9, 1.2), (7, 2.0)], PEACE + 5.6, amp=0.035, step=0.5, octave=0)
    # S5 103.2-123.4: the wedding (the daf, claps, the lute dancing, a trill); the throne hall (a bright pad, his theme in a major mood)
    daf(m, WEDDING, QUEEN - 0.4, beat=0.48, amp=0.16, seed=9500)
    lute(m, [(0, 0), (2, 1), (4, 2), (2, 3), (4, 4), (5, 5), (4, 6), (2, 7)] * 2, WEDDING + 0.2, amp=0.1, step=0.24 * 2, low=False)
    harp(m, [(9, 0), (11, 2), (9, 4), (7, 6), (9, 8), (11, 10), (12, 12), (11, 14)], WEDDING + 0.2, amp=0.03, step=0.24 * 2, octave=0)
    place(m, pad([shur(0), shur(2), shur(4)], 7.6, amp=0.04, a=1.0, r=1.0, bright=6), WEDDING)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(4)], 12.6, amp=0.035, a=1.2, r=1.8, bright=5), QUEEN)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], QUEEN + 0.6, amp=0.06, step=0.8)
    harp(m, [(7, 0), (9, 1), (11, 2), (12, 3), (11, 4)], ADVICE + 0.8, amp=0.025, step=0.7, octave=0)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 3.4, amp=0.03, a=0.6, r=1.6, bright=6), PROMISE)
    # S6 123.4-139.8: years later (a low drone, a slow heartbeat drum, Shiruyeh's dark figure); the end card (a big drum, the dark figure)
    place(m, drone(34.65, 11.2, amp=0.05, a=1.6, r=1.0), YEARS)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.0, amp=0.03, a=1.6, r=1.2, bright=3), YEARS + 0.4)
    heartbeat(m, YEARS + 2.4, END_CARD - 0.3, bpm=54, amp=0.22)
    tanbur(m, DARK, SON + 0.3, amp=0.06, step=0.9)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(34.65, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 5.0, amp=0.05, a=0.3, r=2.0, bright=4), END_CARD)
    tanbur(m, DARK, END_CARD + 0.6, amp=0.1, low=True, step=0.8)


def sfx(s):
    # S1: a snowstorm wind; the horse stamps
    place(s, noise_bed(6.4, amp=0.05, lo=300, hi=3200, lfo=0.4, seed=9100), 0.0)
    place(s, snort(amp=0.04, seed=9101), 2.6, pan=-0.2)
    # S2: wind
    place(s, noise_bed(4.6, amp=0.05, lo=300, hi=3000, lfo=0.3, seed=9110), 6.4)
    # S3: the storm all through; hooves in the snow (muffled); the doors (creak, thud); the horse; the gallop away
    place(s, noise_bed(AWAY - ARRIVE + 5.6, amp=0.045, lo=300, hi=3000, lfo=0.35, seed=9120), ARRIVE)
    hooves(s, ARRIVE + 0.2, CLOSE, step=0.42, amp=0.02, pan=-0.2, seed=9121)
    place(s, creak(1.6, amp=0.05, seed=9122), CLOSE + 0.4, pan=0.1)
    place(s, thud_door(0.22, seed=9123), SHUT)
    hooves(s, CALL, CALL + 1.6, step=0.42, amp=0.03, pan=0.1, seed=9124)
    place(s, snort(amp=0.05, seed=9125), CALL + 2.0, pan=0.2)
    steps(s, ROOF, ROOF + 1.0, step=0.4, amp=0.01, seed=9126, pan=0.3)
    place(s, snort(amp=0.04, seed=9127), LOVE + 1.0, pan=-0.2)
    place(s, neigh(amp=0.06, seed=9128), TURN_T - 0.3, pan=-0.1)
    hooves(s, TURN_T, AWAY + 2.0, step=0.2, amp=0.05, pan=0.0, seed=9129, gallop=True)
    place(s, gust(1.6, amp=0.06, seed=9130), AWAY + 0.6)
    place(s, noise_bed(3.4, amp=0.03, lo=300, hi=2500, lfo=0.3, seed=9131), CRY)
    # S4: the ride (storm, hooves); the tent (a brazier, the storm outside muffled); Shirin's tent (wind, the brazier); the flap; the snow
    place(s, noise_bed(5.2, amp=0.06, lo=300, hi=3200, lfo=0.4, seed=9140), RIDE)
    hooves(s, RIDE + 0.2, BARBAD - 0.2, step=0.22, amp=0.04, pan=0.0, seed=9141, gallop=True)
    place(s, noise_bed(7.0, amp=0.01, lo=150, hi=900, lfo=0.1, seed=9142), BARBAD)
    place(s, crackle(7.0, amp=0.008, seed=9143), BARBAD)
    place(s, noise_bed(5.8, amp=0.025, lo=300, hi=2500, lfo=0.3, seed=9144), NAKISA)
    place(s, crackle(5.8, amp=0.012, seed=9145), NAKISA)
    place(s, noise_bed(12.6, amp=0.015, lo=300, hi=2200, lfo=0.2, seed=9146), DUET)
    place(s, crackle(12.6, amp=0.006, seed=9147), DUET)
    place(s, rustle(0.03, dur=0.9, seed=9148), OUT + 0.2, pan=0.2)
    steps(s, OUT + 0.6, OUT + 2.0, step=0.45, amp=0.012, seed=9149, pan=0.1)
    place(s, noise_bed(9.0, amp=0.02, lo=300, hi=2200, lfo=0.2, seed=9150), PEACE)
    place(s, crackle(9.0, amp=0.008, seed=9151), PEACE)
    # S5: the wedding crowd (a murmur, claps, trills); the hall by day (room tone, birds far off)
    place(s, murmur_crowd(QUEEN - WEDDING, amp=0.02, seed=9160), WEDDING)
    claps(s, WEDDING + 0.5, QUEEN - 0.6, beat=0.48, amp=0.03, seed=9161, people=7)
    place(s, trill(1.8, amp=0.02, seed=9162), WEDDING + 2.2, pan=0.4)
    place(s, trill(1.6, amp=0.016, f0=990.0, seed=9163), WEDDING + 4.6, pan=-0.4)
    place(s, noise_bed(YEARS - QUEEN, amp=0.006, lo=150, hi=900, lfo=0.1, seed=9164), QUEEN)
    for k, t in enumerate((QUEEN + 1.0, QUEEN + 1.3, ADVICE + 2.2, PROMISE + 0.8)):
        place(s, chirp(2900 + 300 * (k % 3), amp=0.02), t, pan=0.4 - 0.2 * k)
    # S6: the night hall (room tone, the lamps), a step in the dark
    place(s, noise_bed(TOTAL - YEARS, amp=0.008, lo=120, hi=700, lfo=0.1, seed=9170), YEARS)
    place(s, crackle(TOTAL - YEARS, amp=0.005, seed=9171), YEARS)
    steps(s, YEARS + 3.6, YEARS + 4.6, step=0.5, amp=0.008, seed=9172, pan=-0.4)


LINES = [("p9s3j", 0.4), ("p9s3k", 4.0),
         ("p9s3a", 11.4), ("p9s3b", 17.6), ("p9s3c", 22.8), ("p9s3d", 27.2), ("p9s3e", 31.0), ("p9s3f", 36.6), ("p9s3g", 39.6),
         ("p9s3h", 42.5), ("p9s3i", 46.0), ("p9s3j", 49.4), ("p9s3k", 53.0), ("p9s3l", 55.2), ("p9s3m", 58.4),
         ("p9s4a", 64.0), ("p9s4b", 69.3), ("p9s4c", 76.1), ("p9s4d", 87.6), ("p9s4e", 91.2), ("p9s4f", 94.5), ("p9s4g", 99.6),
         ("p9s5a", 103.6), ("p9s5b", 111.1), ("p9s5c", 115.2), ("p9s5d", 120.2),
         ("p9s6a", 123.8), ("p9s6b", 129.4), ("p9s6c", 132.2)]
if __name__ == "__main__":
    build(9, TOTAL, music, sfx, LINES, f'{AUDIO}/part09.wav')
    print('done')
