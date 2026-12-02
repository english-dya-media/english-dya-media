"""Part 10 · Shiruyeh — timing, music and sound (the last part of Khosrow & Shirin).
Scene starts: s1 0 (hook: the old king between his son's guards: "Shiruyeh… my own son?"; Shiruyeh on the throne: "I am the king now. Take
him to the prison."), s2 6.6 (title: Mada'in at dusk), s3 11.2 (Shiruyeh in the shadows of the hall: "Prince Shiruyeh wanted his father's
throne… and one night, his men took the palace."; the guards come in; Khosrow: "Shiruyeh… my own son?"; Shiruyeh: "I am the king now. Take him
to the prison."; Shirin: "Then take me too. Where he goes, I go."; the prison tower at night: "So the great king was locked in a dark prison…
and Shirin stayed beside him."), s4 34.2 (the cell, a clay lamp: "You could be free, Shirin. Why do you stay here?" — "Once, on a snowy night,
I closed my gate to you. I will never close it again." — "My grandfather promised me four gifts… and you were the best one." — "And you were
my gift. Sleep now, Khosrow… I'm here."; night: "That night, as they slept, a dark shadow came through the door…"; the lamp: "…and the lamp
went out."; dawn: "In the morning, Shirin was alone. Khosrow was gone."), s5 69.4 (the hall: Shiruyeh: "Shirin, my father is gone. Now you
will be my queen."; Shirin in black: "First, let me go to Khosrow's tomb… to say goodbye."; "Go, then. And come back to me."; "But Shirin had
already made her choice."; she gives her gold to the poor at the palace: "Shirin gave all her gold to the poor… and went to the tomb in her
finest clothes."; the tomb's door: "She went inside… and the door closed behind her."; the tomb at nightfall: "And Shirin stayed with
Khosrow… forever."), s6 97.2 (Farhad's carving of the two on Bisotun at dawn: "Thrones fall, and kings are forgotten. But a faithful
heart… is remembered forever."; Bisotun at dawn: "This was the story of Khosrow and Shirin, as the poet Nizami told it, more than eight
hundred years ago."), end card 112.6 (NEXT STORY · Hasan Kachal), end 117.8"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 117.8
S = {"s1": 0.0, "s2": 6.6, "s3": 11.2, "s4": 34.2, "s5": 69.4, "s6": 97.2}
END_CARD = 112.6
HOOK_B = 3.3                   # the hook: Shiruyeh close on the throne
WANTS = 11.2                   # Shiruyeh in the shadows of the hall, looking at the throne (narration)
STORM = 16.2                   # the hall at night: his guards come in with spears and torches (narration)
SEIZE = 19.0                   # Khosrow close between the guards: "Shiruyeh… my own son?"
ORDER = 22.4                   # Shiruyeh close on the throne: "I am the king now. Take him to the prison."
WITH = 25.2                    # Shirin close: "Then take me too. Where he goes, I go."
LED = 28.9                     # the prison tower at night: the guards lead them in (narration)
CELL = 34.2                    # the cell: Khosrow and Shirin on the straw by a clay lamp: "You could be free, Shirin…"
GATE = 38.2                    # Shirin close: "Once, on a snowy night, I closed my gate to you." "I will never close it again."
GIFTS = 46.5                   # Khosrow close: "My grandfather promised me four gifts… and you were the best one."
SLEEP = 51.6                   # Shirin close: "And you were my gift. Sleep now, Khosrow… I'm here."
SHADOW = 55.9                  # the cell at night, both asleep: a dark shadow comes in along the wall (narration)
LAMP = 61.6                    # the lamp close: its flame shivers and goes out (narration)
OUT_T = 63.3                   #   the flame dies
MORNING = 64.8                 # the cell at dawn: Shirin alone, her head bowed (narration)
PROPOSAL = 69.4                # the hall by day: Shiruyeh on the throne, Shirin in black before him: "Shirin, my father is gone…"
CONDITION = 73.6               # Shirin close in black: "First, let me go to Khosrow's tomb… to say goodbye."
AGREE = 78.2                   # Shiruyeh close: "Go, then. And come back to me."
CHOICE = 80.6                  # Shirin walks out of the hall (narration: "But Shirin had already made her choice.")
GOLD = 83.2                    # the palace forecourt: Shirin gives her gold to the poor (narration)
WALK = 86.1                    # the road to the tomb at dusk: Shirin in her finest clothes (narration)
INSIDE = 89.4                  # the tomb's door: she goes in, the door closes (narration)
SHUT = INSIDE + 2.5            #   the door meets its frame
FOREVER = 92.8                 # the tomb at nightfall, the first stars (narration)
STONE = 97.2                   # Farhad's carving of Khosrow and Shirin on Bisotun at dawn (narration)
NIZAMI = 104.8                 # Bisotun at dawn (narration: the poet Nizami)
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme
DARK = [(0, 0.0), (1, 0.9), (0, 1.8), (-1, 2.7), (0, 3.6)]          # Shiruyeh's low figure


def bells(m, notes, t0, step=0.6, amp=0.03, oct_=2):
    for deg, dt, dur in notes:
        place(m, bell(shur(deg, oct_ - 1) * 2, 1.6 + dur, amp), t0 + dt * step / 0.6)


def puff(amp=0.12, seed=0):
    """a small flame blown out: a short soft breath of noise"""
    r = np.random.default_rng(seed)
    n = int(0.45 * SR); t = np.arange(n) / SR
    x = lowpass(r.standard_normal(n).astype(np.float32), 900)
    return (x * np.minimum(1, t / 0.02) * np.exp(-t * 9) * amp * 3).astype(np.float32)


def door_close(amp=0.2, seed=0):
    """a heavy stone-framed wooden door swinging shut: a long creak, then a deep knock"""
    out = np.zeros(int(2.6 * SR), np.float32)
    c = creak(1.6, amp=amp * 0.3, seed=seed)
    out[: len(c)] += c[:, 0] if c.ndim > 1 else c
    k = knock(amp)
    i = int(1.5 * SR)
    out[i:i + len(k)] += k
    d = drum(dur=1.0, f0=48, amp=amp * 0.9, noise=0.3)
    out[i:i + len(d)] += d
    return out


def music(m):
    # S1 0-6.6: the hook (a dark chord, a drum under the son's answer)
    place(m, drone(34.65, 6.6, amp=0.05, a=0.4, r=1.4), 0.0)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.3, amp=0.035, a=0.4, r=0.8, bright=4), 0.0)
    place(m, drum(dur=1.8, f0=44, amp=0.5, noise=0.3), HOOK_B + 0.4)
    tanbur(m, DARK, HOOK_B + 0.5, amp=0.05, step=0.6)
    # S2 6.6-11.2: title over Mada'in at dusk (a big drum, Khosrow's theme slow and low)
    place(m, drum(dur=2.8, f0=42, amp=0.75, noise=0.35), 6.6)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.6)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 4.4, amp=0.06, a=0.4, r=1.6, bright=4), 6.6)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], 6.8, amp=0.14, low=True, step=0.62)
    # S3 11.2-34.2: the son's dark figure; the guards (drums); the old king; the order; her answer (the love theme, firm); the tower
    place(m, drone(34.65, 7.8, amp=0.05, a=1.0, r=0.6), WANTS)
    tanbur(m, DARK, WANTS + 0.6, amp=0.06, step=1.0)
    for i, t in enumerate(np.arange(STORM, SEIZE, 0.45)):
        place(m, drum(dur=0.6, f0=54 if i % 2 else 48, amp=0.18 + 0.02 * i, noise=0.3), t)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 6.2, amp=0.035, a=0.6, r=1.2, bright=4), SEIZE)
    place(m, drum(dur=1.6, f0=42, amp=0.45, noise=0.3), ORDER + 0.3)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 3.6, amp=0.035, a=0.6, r=1.2, bright=5), WITH)
    ney(m, LTHEME[:3], WITH + 0.4, amp=0.02, octave=0, step=0.7)
    place(m, drone(34.65, 5.3, amp=0.05, a=0.8, r=1.6), LED)
    for i, t in enumerate(np.arange(LED + 0.4, CELL - 0.4, 0.9)):
        place(m, drum(dur=0.8, f0=50, amp=0.1, noise=0.2), t)
    # S4 34.2-69.4: the cell (a soft low chord, the love theme gently); "four gifts" (Khosrow's theme, slow); sleep (a lullaby on the ney);
    # the shadow (a low drone, a held dissonance); the lamp goes out (silence, one low bell); dawn (a lonely ney)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 12.0, amp=0.03, a=1.6, r=1.6, bright=4), CELL)
    ney(m, LTHEME, GATE + 0.8, amp=0.02, octave=0, step=0.9)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], GIFTS + 0.4, amp=0.05, step=0.75)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 4.4, amp=0.028, a=1.0, r=1.4, bright=5), SLEEP)
    ney(m, [(4, 0.0, 1.0), (2, 1.0, 1.0), (0, 2.0, 1.8)], SLEEP + 0.6, amp=0.018, octave=0, step=0.9)
    place(m, drone(34.65, 5.7, amp=0.05, a=1.4, r=0.6), SHADOW)
    place(m, pad([shur(1, -1), shur(5, -1)], 5.4, amp=0.03, a=1.6, r=0.8, bright=3), SHADOW + 0.3)
    place(m, bell(110, 4.0, 0.03), OUT_T + 0.2)
    place(m, drone(36.71, 4.6, amp=0.04, a=1.4, r=1.6), MORNING)
    ney(m, LTHEME[:4], MORNING + 0.6, amp=0.02, octave=0, step=0.75)
    # S5 69.4-97.2: the son's offer (his figure, a drum); her condition (quiet, steady); her choice (a held chord that lifts); the gold (a
    # warm pad); the walk to the tomb (a slow drum like steps, the love theme); the door (silence, a deep knock); forever (bells, a pad)
    place(m, drone(34.65, 8.8, amp=0.045, a=1.0, r=0.8), PROPOSAL)
    tanbur(m, DARK, PROPOSAL + 0.6, amp=0.05, step=0.9)
    place(m, pad([shur(0, -1), shur(3, -1), shur(0)], 4.6, amp=0.03, a=0.8, r=1.2, bright=4), CONDITION)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(4)], 5.4, amp=0.035, a=0.8, r=1.6, bright=5), CHOICE)
    place(m, pad([shur(0), shur(2), shur(4)], 6.2, amp=0.03, a=1.0, r=1.4, bright=5), GOLD)
    for i, t in enumerate(np.arange(WALK + 0.2, INSIDE, 0.95)):
        place(m, drum(dur=1.0, f0=46, amp=0.12, noise=0.2), t)
    ney(m, LTHEME, WALK + 0.3, amp=0.022, octave=0, step=0.55)
    place(m, pad([shur(0, -1), shur(4, -1)], 3.4, amp=0.03, a=0.6, r=1.4, bright=3), INSIDE)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(2, 1)], 4.4, amp=0.04, a=1.4, r=2.0, bright=6), FOREVER)
    bells(m, [(4, 0, 1.2), (2, 1.2, 1.2), (0, 2.4, 2.0)], FOREVER + 0.4, amp=0.018)
    # S6 97.2-117.8: the stone lovers (the love theme in full, warm); Nizami (Khosrow's theme and the love theme together); end card
    place(m, pad([shur(0, -1), shur(4, -1), shur(0), shur(4)], 15.4, amp=0.045, a=2.0, r=2.0, bright=6), STONE)
    ney(m, LTHEME, STONE + 0.6, amp=0.026, octave=0, step=0.9)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], NIZAMI + 0.4, amp=0.07, step=0.8)
    ney(m, LTHEME[:4], NIZAMI + 2.0, amp=0.022, octave=1, step=0.8)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(k[0], k[1]) for k in KTHEME], END_CARD + 0.6, amp=0.12, low=True, step=0.6)


def sfx(s):
    # S1: the hall at night (room tone), armour
    place(s, noise_bed(6.6, amp=0.008, lo=150, hi=800, lfo=0.1, seed=10100), 0.0)
    # S2: wind over Mada'in
    place(s, noise_bed(4.6, amp=0.016, lo=200, hi=1800, lfo=0.2, seed=10110), 6.6)
    # S3: the hall at night; the guards' boots and armour; the tower (wind, a far owl, footsteps, a gate)
    place(s, noise_bed(LED - WANTS, amp=0.007, lo=150, hi=800, lfo=0.1, seed=10120), WANTS)
    place(s, crackle(LED - WANTS, amp=0.006, seed=10121), WANTS)
    steps(s, STORM + 0.1, SEIZE + 0.4, step=0.28, amp=0.03, seed=10122, pan=-0.2)
    for k, t in enumerate(np.arange(STORM + 0.2, SEIZE, 0.6)):
        place(s, clash(0.025, seed=10123 + k), t, pan=-0.3 + 0.1 * k)
    place(s, noise_bed(CELL - LED, amp=0.02, lo=200, hi=1600, lfo=0.2, seed=10130), LED)
    steps(s, LED + 0.3, CELL - 0.6, step=0.5, amp=0.02, seed=10131, pan=0.1)
    place(s, owl(amp=0.03), LED + 1.2, pan=-0.4)
    place(s, creak(1.2, amp=0.04, seed=10132), CELL - 1.6, pan=0.2)
    # S4: the cell (a cold drip, the little flame); the shadow (a soft step, a door's creak); the lamp out (a puff); dawn (birds far off)
    place(s, noise_bed(OUT_T - CELL, amp=0.006, lo=150, hi=700, lfo=0.1, seed=10140), CELL)
    place(s, crackle(OUT_T - CELL, amp=0.004, seed=10141), CELL)
    for k, t in enumerate(np.arange(CELL + 1.0, OUT_T, 3.3)):
        place(s, bell(1900 + 120 * (k % 3), 0.5, 0.006), t, pan=0.4)          # a drop of water in the dark
    place(s, creak(1.4, amp=0.04, seed=10142), SHADOW + 0.6, pan=-0.3)
    steps(s, SHADOW + 1.6, SHADOW + 4.4, step=0.7, amp=0.012, seed=10143, pan=-0.2)
    place(s, puff(0.08, seed=10144), OUT_T - 0.1)
    for k, t in enumerate((MORNING + 1.0, MORNING + 1.3, MORNING + 2.6)):
        place(s, chirp(2900 + 300 * k, amp=0.015), t, pan=0.4)
    # S5: the hall by day; the poor at the gate (a murmur, coins); the road (wind, steps); the door shuts; the night (crickets)
    place(s, noise_bed(GOLD - PROPOSAL, amp=0.006, lo=150, hi=900, lfo=0.1, seed=10150), PROPOSAL)
    steps(s, CHOICE + 0.2, CHOICE + 2.4, step=0.5, amp=0.012, seed=10151, pan=0.2)
    place(s, murmur(WALK - GOLD, amp=0.02, seed=10152), GOLD)
    for k, t in enumerate((GOLD + 0.8, GOLD + 1.9)):
        for j in range(5):
            place(s, bell(3200 + 400 * j, 0.25, 0.006), t + 0.05 * j, pan=0.1)
    place(s, noise_bed(INSIDE - WALK, amp=0.014, lo=200, hi=1600, lfo=0.2, seed=10153), WALK)
    steps(s, WALK + 0.3, INSIDE - 0.2, step=0.55, amp=0.012, seed=10154, pan=0.0)
    place(s, door_close(0.18, seed=10155), SHUT - 1.5)
    crickets(s, FOREVER + 0.6, STONE - 0.2, amp=0.006, seed=10156)
    # S6: dawn wind on the mountain, birds
    place(s, noise_bed(TOTAL - STONE, amp=0.012, lo=200, hi=1800, lfo=0.2, seed=10160), STONE)
    for k, t in enumerate((STONE + 1.5, STONE + 1.8, NIZAMI + 1.2, NIZAMI + 3.0)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.014), t, pan=0.3 - 0.2 * k)


LINES = [("p10s3b", 0.3), ("p10s3c", 3.6),
         ("p10s3a", 11.6), ("p10s3b", 19.3), ("p10s3c", 22.6), ("p10s3d", 25.4), ("p10s3e", 29.2),
         ("p10s4a", 34.6), ("p10s4b", 38.4), ("p10s4c", 43.8), ("p10s4d", 46.7), ("p10s4h", 51.8), ("p10s4e", 56.2), ("p10s4f", 61.8),
         ("p10s4g", 65.2),
         ("p10s5a", 69.8), ("p10s5b", 73.8), ("p10s5c", 78.4), ("p10s5g", 80.8), ("p10s5d", 83.5), ("p10s5e", 89.6), ("p10s5f", 93.2),
         ("p10s6a", 97.8), ("p10s6b", 101.2), ("p10s6c", 105.0)]
if __name__ == "__main__":
    build(10, TOTAL, music, sfx, LINES, f'{AUDIO}/part10.wav')
    print('done')
