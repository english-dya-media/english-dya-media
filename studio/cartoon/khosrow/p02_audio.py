"""Part 2 · Three Portraits — timing, music and sound.
Scene starts: s1 0 (hook: the third morning: the painting of a young man swaying on the plane tree's branch; Shirin close: "Who are you…?
Why can't I forget your face?"), s2 7.4 (title: Shirin's meadow in Armenia in the morning, her pavilions, Ararat), s3 12.0 (Shapur rides
into the meadow; Shirin and her ladies walk out under the plane tree; at dawn Shapur hangs his painting on the branch and hides; the cheerful
lady finds it; Shirin: "His face is like the sun…"; "It's magic! Don't look at it!"; they take it down; "Forget it…? How can I?"),
s4 47.0 (the next morning the painting hangs on a willow by the stream: the ladies hide it before Shirin sees it; on the third morning Shirin
goes to the tree alone and takes it: "This time, nobody will take you away from me."; "Who painted this? Come out!"; Shapur steps out from
behind the trunk: "I did, Princess. My name is Shapur."), s5 74.4 ("Who is he?" — "He is Khosrow, the prince of Iran… and he loves you." —
"Loves me? But he has never seen me!"; the ring: "He sends it to you… with his heart."; "What should I do?" — "Come to Mada'in. Ride
Shabdiz…"), s6 105.2 (night in her pavilion with the ring: "Forgive me, Aunt… I have to go."; before dawn she unties Shabdiz: "Run like the
wind!"; she gallops away at sunrise; at the same hour Khosrow rides out of Mada'in), end card 130.4 (NEXT PART · The Spring), end 135.6"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 135.6
S = {"s1": 0.0, "s2": 7.4, "s3": 12.0, "s4": 47.0, "s5": 74.4, "s6": 105.2}
END_CARD = 130.4
SHIRIN_LOOK = 2.8              # the hook: Shirin close, looking up at the painting
ARRIVE = 12.0                  # Shapur rides into the meadow
LADIES = 17.4                  # Shirin and her ladies walk out under the plane tree
HANG = 23.6                    # dawn: Shapur hangs the painting on the branch, then hides behind the trunk
FOUND = 29.0                   # "Look! There's a painting on the tree!"
SUN_FACE = 31.6                # Shirin sees it: "His face is like the sun…"
MAGIC = 36.4                   # "It's magic! Don't look at it!"
DOWN = 39.6                    # the cheerful lady takes it down
HOW = 43.0                     # "Forget it…? How can I?"
WILLOW = 47.0                  # the next morning: the painting on a willow by the stream
HIDE = 52.4                    # the ladies snatch it and hide it
THIRD = 55.8                   # the third morning: Shirin walks to the tree alone
TAKE = 61.4                    # she takes the painting down: "This time, nobody will take you away from me."
CALL = 66.0                    # "Who painted this? Come out!"
SHAPUR_OUT = 70.2              # Shapur steps out from behind the trunk and bows
WHO = 74.4                     # "Then tell me, Shapur. Who is he?"
PRINCE = 78.2                  # "He is Khosrow, the prince of Iran… and he loves you."
NEVER = 83.4                   # "Loves me? But he has never seen me!"
DREAMS = 86.4                  # "Now he dreams of you every night."
RING = 91.6                    # the ring: "He sends it to you… with his heart."
RING_GIVEN = 94.6              # the ring passes into Shirin's hand
RING_LOOK = 96.0               # Shirin looks at the ring: "What should I do?"
MADAIN = 100.0                 # "Come to Mada'in. Ride Shabdiz… nobody can catch him."
NIGHT = 105.2                  # night in her pavilion: "Forgive me, Aunt… I have to go."
UNTIE = 110.0                  # before dawn: she unties Shabdiz: "Run like the wind!"
GALLOP = 116.2                 # the gallop at sunrise
KHOSROW_OUT = 124.0            # Khosrow rides out of Mada'in


def music(m):
    # S1 0-7.4: a soft drone and the love theme on the ney; a held chord on her line
    place(m, drone(36.71, 7.4, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 7.0, amp=0.04, a=1.2, r=1.6, bright=5), 0.2)
    shimmer(m, 0.4, 2.0, amp=0.012, seed=2001, base=1320.0)
    ney(m, LTHEME, 1.0, amp=0.03, step=0.62)
    # S2 7.4-12.0: title: the big drum, the tanbur rising, Khosrow's theme
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 7.4)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 7.4)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.4, amp=0.06, a=0.4, r=1.6, bright=6), 7.4)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 7.6, amp=0.2, low=True, step=0.55)
    ney(m, KTHEME, 7.8, amp=0.035, step=0.62)
    # S3 12.0-47.0: the meadow (a light, happy tanbur), the ladies (a dance-like line), dawn and the painting (the ney, quiet bells),
    # the finding (a lift), Shirin's wonder (the love theme), the fear (a low drone), the loss (a falling line)
    place(m, pad([shur(0), shur(2), shur(4)], 5.6, amp=0.035, a=1.0, r=1.4, bright=5), ARRIVE)
    tanbur(m, [(0, 0), (2, 0.6), (4, 1.2), (2, 1.8), (5, 2.4), (4, 3.0), (2, 3.6), (0, 4.4)], ARRIVE + 0.3, amp=0.08, step=0.65)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 6.2, amp=0.035, a=0.8, r=1.4, bright=6), LADIES)
    tanbur(m, [(0, 0), (2, 0.25), (4, 0.5), (2, 0.75), (5, 1.0), (4, 1.25), (2, 1.5), (0, 2.0), (2, 2.25), (4, 2.5), (5, 2.75), (7, 3.0),
               (5, 3.5), (4, 4.0), (2, 4.5)], LADIES + 0.4, amp=0.07, step=1.0)
    for t in np.arange(LADIES + 0.4, LADIES + 5.6, 0.5):
        place(m, drum(dur=0.5, f0=88, amp=0.05, noise=0.1), t)
    place(m, drone(36.71, 5.4, amp=0.035, a=1.0, r=1.2), HANG)
    ney(m, [(4, 0, 0.8), (2, 0.8, 0.6), (3, 1.4, 0.8), (2, 2.2, 1.4)], HANG + 0.6, amp=0.03, step=0.9)
    shimmer(m, HANG + 3.0, 1.6, amp=0.01, seed=2002)
    tanbur(m, [(4, 0), (5, 0.3), (7, 0.6)], FOUND + 0.2, amp=0.08, step=0.5)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.8, amp=0.045, a=0.8, r=1.6, bright=6), SUN_FACE)
    ney(m, LTHEME, SUN_FACE + 0.3, amp=0.035, step=0.6)
    shimmer(m, SUN_FACE + 0.2, 2.4, amp=0.012, seed=2003, base=1320.0)
    place(m, drone(34.65, 3.4, amp=0.06, a=0.3, r=0.8), MAGIC)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.2, amp=0.035, a=0.3, r=1.0, bright=4), MAGIC)
    place(m, drum(dur=1.2, f0=60, amp=0.25, noise=0.2), MAGIC + 0.1)
    tanbur(m, [(2, 0), (1, 0.3), (0, 0.6)], DOWN + 0.6, amp=0.07, step=0.6)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.0, amp=0.03, a=0.8, r=1.6, bright=4), HOW)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.8)], HOW + 1.0, amp=0.03, step=0.9)
    # S4 47.0-74.4: the willow (the theme again, lighter), the snatch (quick plucks), the third morning (a warm pad, the ney), taking it,
    # the call, Shapur stepping out (a drum, the tanbur's cheerful turn)
    place(m, pad([shur(0), shur(2), shur(4)], 5.4, amp=0.035, a=1.0, r=1.4, bright=5), WILLOW)
    tanbur(m, [(4, 0), (2, 0.5), (3, 1.0), (2, 1.5), (0, 2.2)], WILLOW + 0.5, amp=0.07, step=0.7)
    for i, t in enumerate(np.arange(HIDE, HIDE + 3.0, 0.25)):
        place(m, pluck_fast(shur([0, 2, 1, 3, 2, 4, 3, 2, 1, 0, 1, 0][i % 12]), 0.5, amp=0.06), t, pan=0.2)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.6, amp=0.04, a=1.4, r=1.6, bright=5), THIRD)
    ney(m, LTHEME, THIRD + 0.6, amp=0.03, step=0.7)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.6, amp=0.045, a=0.6, r=1.6, bright=6), TAKE)
    shimmer(m, TAKE + 0.6, 2.0, amp=0.012, seed=2004, base=1320.0)
    place(m, drone(36.71, 4.2, amp=0.04, a=0.6, r=1.0), CALL)
    place(m, drum(dur=1.6, f0=52, amp=0.35, noise=0.2), SHAPUR_OUT + 0.6)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (4, 1.6)], SHAPUR_OUT + 1.2, amp=0.08, step=0.55)
    # S5 74.4-105.2: the truth: a warm pad under the talk, the love theme for "he loves you", wonder, the ring (bells), the question,
    # "Come to Mada'in" (Khosrow's theme)
    place(m, pad([shur(0), shur(2), shur(4)], 8.8, amp=0.035, a=1.2, r=1.6, bright=5), WHO)
    ney(m, LTHEME, PRINCE + 1.6, amp=0.03, step=0.62)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 3.0, amp=0.04, a=0.4, r=1.4, bright=6), NEVER)
    place(m, pad([shur(0), shur(2), shur(4)], 5.2, amp=0.035, a=1.0, r=1.6, bright=5), DREAMS)
    tanbur(m, [(0, 0), (2, 0.6), (1, 1.2), (2, 1.8), (4, 2.4)], DREAMS + 1.4, amp=0.05, step=0.7)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 8.4, amp=0.045, a=1.0, r=2.0, bright=6), RING)
    shimmer(m, RING_GIVEN - 0.2, 2.6, amp=0.016, seed=2005, base=1320.0)
    ney(m, [(0, 0, 0.8), (2, 0.8, 0.8), (4, 1.6, 1.2), (3, 2.8, 0.6), (2, 3.4, 1.6)], RING_LOOK + 0.2, amp=0.035, step=0.62)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.2, amp=0.04, a=0.8, r=1.8, bright=6), MADAIN)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.6), (4, 2.2), (2, 2.8), (4, 3.4), (5, 4.0)], MADAIN + 0.4, amp=0.08, step=0.6)
    # S6 105.2-135.6: night (a soft low pad, the ney), the horse (a held breath), the gallop (drums like hooves, Khosrow's and Shirin's
    # themes together), Mada'in (the theme lower, a question), the end card
    place(m, drone(36.71, 4.8, amp=0.04, a=1.0, r=1.0), NIGHT)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 4.6, amp=0.03, a=1.0, r=1.2, bright=4), NIGHT)
    ney(m, LTHEME, NIGHT + 0.6, amp=0.028, step=0.6)
    place(m, drone(36.71, 6.2, amp=0.045, a=1.0, r=0.6), UNTIE)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 6.0, amp=0.035, a=1.2, r=0.8, bright=5), UNTIE)
    place(m, drum(dur=1.6, f0=46, amp=0.45, noise=0.25), GALLOP)
    for i, t in enumerate(np.arange(GALLOP + 0.2, KHOSROW_OUT, 0.36)):
        place(m, drum(dur=0.5, f0=64 if i % 2 else 56, amp=0.12 + (0.05 if i % 4 == 0 else 0), noise=0.12), t)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 7.8, amp=0.05, a=0.8, r=1.6, bright=6), GALLOP)
    tanbur(m, [(0, 0), (2, 0.3), (4, 0.6), (5, 0.9), (7, 1.2), (5, 1.8), (4, 2.1), (2, 2.4), (4, 2.7), (5, 3.0), (7, 3.3)], GALLOP + 0.6,
           amp=0.1, step=0.6)
    ney(m, LTHEME, GALLOP + 2.4, amp=0.04, step=0.6)
    place(m, pad([shur(1, -1), shur(4, -1), shur(1)], 6.6, amp=0.04, a=0.6, r=1.6, bright=5), KHOSROW_OUT)
    ney(m, KTHEME_LOW, KHOSROW_OUT + 0.6, amp=0.035, step=0.62)
    for t in np.arange(KHOSROW_OUT + 0.3, END_CARD, 1.2):
        place(m, drum(dur=0.9, f0=58, amp=0.12, noise=0.12), t)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.13, low=True, step=0.6)


KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme (part 1)
KTHEME_LOW = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (1, 3.8, 1.4)]   # Khosrow's theme, unresolved


def sfx(s):
    # S1: a breeze in the leaves, birds
    place(s, leaves_rustle(7.4, amp=0.02, seed=2100), 0.0)
    for k, t in enumerate((0.6, 1.1, 4.2)):
        place(s, chirp(3100 + 260 * k, amp=0.012), t, pan=0.4 - 0.3 * k)
    # S2: morning air, birds
    place(s, noise_bed(4.6, amp=0.015, lo=300, hi=2000, lfo=0.2, seed=2110), 7.4)
    for k, t in enumerate((8.0, 8.3, 10.2)):
        place(s, chirp(3000 + 300 * k, amp=0.012), t, pan=0.4 - 0.3 * k)
    # S3: the meadow: birds and the stream all through; Shapur's horse; the ladies' steps and laughter; dawn (a cock far away? no: a lark);
    # the cord tied; leaves; the painting lifted off
    place(s, river(35.0, 0.004, seed=2120), ARRIVE)
    place(s, noise_bed(35.0, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=2121), ARRIVE)
    for k, t in enumerate((12.4, 13.0, 15.8, 18.2, 21.6, 30.2, 33.8, 40.6, 44.8)):
        place(s, chirp(3200 + 260 * (k % 4), amp=0.012), t, pan=0.5 - 0.12 * k)
    hooves(s, ARRIVE + 0.2, ARRIVE + 3.4, step=0.42, amp=0.03, pan=-0.3, seed=2122)
    place(s, snort(amp=0.05, seed=2123), ARRIVE + 3.8, pan=-0.2)
    steps(s, LADIES + 0.2, LADIES + 5.6, step=0.42, amp=0.008, seed=2124, pan=0.2)
    place(s, kids_laugh(1.6, amp=0.018, seed=2125, voices=2), LADIES + 1.6, pan=0.2)
    place(s, rustle(0.02, 0.7, seed=2126), HANG + 0.6, pan=-0.1)
    place(s, rustle(0.02, 0.7, seed=2127), HANG + 1.6, pan=-0.1)
    steps(s, HANG + 3.0, HANG + 5.2, step=0.5, amp=0.01, seed=2128, pan=-0.4)
    steps(s, FOUND, FOUND + 1.2, step=0.4, amp=0.01, seed=2129, pan=0.3)
    steps(s, SUN_FACE, SUN_FACE + 1.2, step=0.45, amp=0.009, seed=2130, pan=0.3)
    place(s, rustle(0.025, 0.6, seed=2131), DOWN + 1.0, pan=0.0)
    place(s, scrape(0.4, 0.01, seed=2132), DOWN + 1.3, pan=0.0)
    place(s, leaves_rustle(3.0, amp=0.02, seed=2133), HOW + 0.6)
    # S4: the willow (water nearer), the snatch, the third morning, taking it, Shapur's steps
    place(s, river(5.4, 0.012, seed=2140), WILLOW)
    for k, t in enumerate((47.6, 48.4, 50.6, 53.0, 57.0, 59.6, 63.8, 68.4)):
        place(s, chirp(3100 + 300 * (k % 3), amp=0.012), t, pan=-0.4 + 0.12 * k)
    steps(s, HIDE, HIDE + 1.0, step=0.25, amp=0.012, seed=2141, pan=0.4)
    place(s, rustle(0.03, 0.5, seed=2142), HIDE + 0.6)
    place(s, river(27.4, 0.004, seed=2143), WILLOW + 5.4)
    place(s, noise_bed(27.4, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=2144), WILLOW + 5.4)
    steps(s, THIRD + 0.2, THIRD + 5.4, step=0.5, amp=0.008, seed=2145, pan=0.2)
    place(s, rustle(0.025, 0.6, seed=2146), TAKE + 0.5)
    place(s, leaves_rustle(2.0, amp=0.03, seed=2147), SHAPUR_OUT + 0.2)
    steps(s, SHAPUR_OUT + 0.4, SHAPUR_OUT + 1.6, step=0.45, amp=0.012, seed=2148, pan=-0.4)
    # S5: the meadow; the ring's chime
    place(s, river(30.8, 0.004, seed=2150), WHO)
    place(s, noise_bed(30.8, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=2151), WHO)
    for k, t in enumerate((75.0, 80.6, 84.8, 89.0, 93.0, 97.2, 102.4)):
        place(s, chirp(3200 + 260 * (k % 4), amp=0.011), t, pan=0.4 - 0.12 * k)
    place(s, bell(2640, 1.2, 0.02), RING + 0.8, pan=-0.2)
    place(s, bell(3520, 1.4, 0.022), RING_GIVEN, pan=0.1)
    place(s, bell(2960, 1.6, 0.018), RING_LOOK + 0.4, pan=0.0)
    # S6: night: crickets, the lamp; before dawn: the horse's breath and hooves on grass; the gallop; Mada'in at dawn
    crickets(s, NIGHT, UNTIE + 6.2, amp=0.005, seed=2160)
    place(s, crackle(4.8, amp=0.02, seed=2161), NIGHT)
    place(s, snort(amp=0.06, seed=2162), UNTIE + 0.6, pan=-0.2)
    place(s, rustle(0.02, 0.6, seed=2163), UNTIE + 1.2, pan=-0.1)
    place(s, snort(amp=0.05, seed=2164), UNTIE + 4.4, pan=-0.2)
    place(s, neigh(0.06, seed=2165), UNTIE + 5.6, pan=-0.1)
    hooves(s, GALLOP, KHOSROW_OUT + 0.2, step=0.36, amp=0.06, pan=0.1, seed=2166, gallop=True)
    place(s, noise_bed(7.8, amp=0.03, lo=250, hi=2400, lfo=0.3, seed=2167), GALLOP)
    for k, t in enumerate((117.4, 118.2, 121.6)):
        place(s, chirp(3000 + 300 * k, amp=0.012), t, pan=-0.3 + 0.3 * k)
    place(s, noise_bed(11.6, amp=0.012, lo=300, hi=2000, lfo=0.2, seed=2168), KHOSROW_OUT)
    hooves(s, KHOSROW_OUT + 0.2, KHOSROW_OUT + 8.0, step=0.42, amp=0.04, pan=-0.2, seed=2169)
    place(s, falcon(0.03, seed=2170), KHOSROW_OUT + 2.8, pan=0.3)
    for k, t in enumerate((124.8, 125.3, 128.2)):
        place(s, chirp(2900 + 300 * k, amp=0.011), t, pan=0.4 - 0.3 * k)


def leaves_rustle(dur, amp=0.02, seed=0):
    """leaves in a light breeze: band-passed noise in slow gusts"""
    x = noise_bed(dur, amp=amp, lo=1800, hi=6500, lfo=0.35, seed=seed)
    return x


LINES = [("p2s1a", 3.0),
         ("p2s3a", 12.4), ("p2s3b", 17.8), ("p2s3c", 24.4), ("p2s3d", 29.3), ("p2s3e", 32.0), ("p2s3f", 36.6), ("p2s3g", 39.8), ("p2s3h", 43.6),
         ("p2s4a", 47.4), ("p2s4b", 52.6), ("p2s4c", 56.2), ("p2s4d", 61.8), ("p2s4e", 66.3), ("p2s4f", 71.0),
         ("p2s5a", 74.6), ("p2s5b", 78.4), ("p2s5c", 83.6), ("p2s5d", 86.6), ("p2s5e", 91.8), ("p2s5f", 98.2), ("p2s5g", 100.2),
         ("p2s6a", 106.0), ("p2s6b", 110.8), ("p2s6c", 117.0), ("p2s6d", 124.4)]
if __name__ == "__main__":
    build(2, TOTAL, music, sfx, LINES, f'{AUDIO}/part02.wav')
    print('done')
