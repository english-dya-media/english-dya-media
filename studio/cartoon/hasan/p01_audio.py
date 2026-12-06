"""Part 1 · Lazy Hasan — timing, music and sound (the first part of Hasan Kachal).
Scene starts: s1 0 (hook: in the dark forest a giant shadow with yellow eyes roars behind the trees; Hasan, trembling, holds up an egg:
"Stay back! I can squeeze water… from a stone!"), s2 7.0 (title: the village in the morning, a rooster), s3 11.6 (inside the tiny mud
house: "Once upon a time…"; Hasan asleep by the warm clay oven, his bald head shining: "Everyone called him Hasan Kachal…"; his mother at
her spinning wheel: "Hasan! The sun is up!…"; his jokes: "The sun gets up early… My job is to keep the oven warm."; "The oven keeps YOU
warm, you lazy boy! I spin thread all day to buy our bread."; "I know. Whirr, whirr… That sound helps me sleep."), s4 47.3 (every day an
excuse: the river, the wood ("My head is bald! It will freeze!"), "Then what CAN you do?" "I can eat… and I can sleep."), s5 70.3 (one
cold morning: the blanket pulled away, the last bread, an egg and a piece of cheese tied in a cloth; pushed out of the door: "And don't
come back with empty hands!"; alone in the lane: "But… where do I go?"), s6 97.0 (down the lane to the far forest; the dark forest: "My
feet hurt…"; giant footsteps shake the trees: "W-who's there?"; the div steps out from behind the great tree: "WHO WALKS IN MY FOREST?";
Hasan gulps), end card 114.6 (NEXT PART · The Div and the Egg), end 120.0"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from hsfx import *

TOTAL = 120.0
S = {"s1": 0.0, "s2": 7.0, "s3": 11.6, "s4": 47.3, "s5": 70.3, "s6": 97.0}
END_CARD = 114.6
HOOK_B = 2.6                   # the hook: Hasan close, holding up the egg
WIDE = 11.6                    # inside the hut: the mother spinning at the right, Hasan asleep by the oven (narration)
ASLEEP = 17.9                  # Hasan close, asleep against his cushion, snoring; his head gleams on "Bald Hasan" (narration)
GLEAM = 20.2                   #   the gleam
SPIN = 26.9                    # the mother close at her wheel: "Hasan! The sun is up!…"
EXCUSE = 30.4                  # Hasan close, eyes shut, smiling: "The sun gets up early…" "My job is to keep the oven warm."
SCOLD = 36.2                   # the mother close, the wheel stopped: "The oven keeps YOU warm…" "I spin thread all day…"
TURN_OVER = 41.9               # the two of them: "I know. Whirr, whirr…" — he pulls the quilt over his head; she throws up her hands
DAYS = 47.3                    # every day: the mother carries a heavy jug past him in the evening light (narration)
WATER = 52.5                   # the mother with the jug: "Hasan, bring some water…" — Hasan waves a lazy hand: "The river is too far…"
WOOD = 57.9                    # the mother with an empty basket: "Then bring some wood…" — Hasan pats his shiny head: "In this cold?…"
PAT = 61.9                     #   the pat and the gleam
WHATCAN = 64.4                 # hands on her hips: "Then what CAN you do?" — Hasan, proud: "I can eat… and I can sleep…"
COLD = 70.3                    # a cold morning, frost on the window: the mother stands up from her wheel (narration)
BLANKET = 74.1                 # she pulls the quilt off him: "Enough! Get up, Hasan!" — he curls up shivering: "Mother! My blanket!…"
PULL = 74.5                    #   the quilt flies off
BUNDLE = 79.0                  # she gives him the bundle: "Here. The last bread…" "Breakfast?…" "It's not breakfast…"
OUT = 90.1                     # outside: the door flies open, Hasan stumbles out into the lane; the mother in the doorway: "And don't come back…"
SLAM_T = 93.1                  #   the door slams
ALONE = 93.5                   # Hasan alone in the lane with his bundle, a hen pecking: "Empty hands? But… where do I go?"
ROAD = 97.0                    # Hasan walks away down the lane towards the far forest (narration)
FOREST = 101.0                 # the dark forest at dusk: Hasan trudging along the path: "My feet hurt…"
BOOMS = 106.2                  # giant footsteps: the trees shake, birds fly up, Hasan freezes: "W-who's there?"
STEPS3 = (106.5, 107.3, 108.1)
DIV_OUT = 110.2                # the div steps out from behind the great tree, towering: "WHO WALKS IN MY FOREST?"
GULP = 113.2                   # Hasan close: he gulps; the div's shadow falls over him (the end card comes on this picture)


def music(m):
    # S1 0-7: the hook (a dark low drone, a big drum under the roar, a trembling tar under Hasan's brave words)
    place(m, drone(36.71, 7.0, amp=0.07, a=0.3, r=1.2), 0.0)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 2.6, amp=0.04, a=0.2, r=0.8, bright=4), 0.0)
    place(m, drum(dur=2.4, f0=40, amp=0.7, noise=0.4), 0.35)
    for k in range(6):
        place(m, pluck_fast(mahur(0, 0), 0.5, amp=0.05), HOOK_B + 0.2 + k * 0.16, pan=0.2)
    place(m, pluck_fast(mahur(4, 0), 1.2, amp=0.07), 6.0, pan=0.1)
    # S2 7-11.6: the title: Hasan's theme, bright, with a bouncy drum
    tar(m, HTHEME, 7.25, amp=0.2, step=0.42, low=True)
    daf_beat(m, 7.2, 11.4, beat=0.21, amp=0.1, seed=10)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 4.4, amp=0.035, a=0.3, r=1.2, bright=5), 7.0)
    # S3 11.6-47.3: a sleepy morning (the theme slow and soft, low plucks like snores), the scolding (a quick figure), the turn-over (a lazy slide)
    place(m, pad([mahur(0), mahur(4)], 15.0, amp=0.022, a=2.0, r=2.0, bright=4), WIDE)
    tar(m, HTHEME, WIDE + 0.6, amp=0.08, step=0.6)
    tar(m, [(4, 0), (2, 1), (0, 2)], ASLEEP + 5.2, amp=0.06, step=0.7)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (7, 1.5)], SPIN + 0.1, amp=0.07, step=0.3)
    tar(m, [(4, 0), (5, 0.5), (4, 1.0), (2, 1.5)], EXCUSE + 0.3, amp=0.05, step=0.5)
    tar(m, [(3, 0), (3, 0.25), (3, 0.5), (1, 1.0)], SCOLD + 0.1, amp=0.07, step=0.4)
    place(m, pad([mahur(1), mahur(3), mahur(5)], 5.0, amp=0.02, a=0.6, r=1.4, bright=4), SCOLD)
    place(m, yawn_tone(1.4, amp=0.03, f0=600, f1=300), TURN_OVER + 3.9)
    tar(m, [(4, 0), (2, 0.5), (0, 1.0)], TURN_OVER + 4.4, amp=0.07, step=0.4)
    # S4 47.3-70.3: the montage of days (the theme on a bouncy beat), a sting after each excuse
    daf_beat(m, DAYS, WATER - 0.2, beat=0.25, amp=0.07, seed=20)
    tar(m, HTHEME, DAYS + 0.3, amp=0.1, step=0.5)
    place(m, pad([mahur(0), mahur(2), mahur(4)], 22.0, amp=0.018, a=1.0, r=2.0, bright=4), DAYS)
    tar(m, [(4, 0), (6, 0.25), (8, 0.5)], 57.7, amp=0.06, step=0.3)                 # "Tell it to come here!"
    place(m, twinkle(0.03), PAT + 0.15)
    tar(m, [(2, 0), (1, 0.3), (0, 0.6)], 64.2, amp=0.06, step=0.3)                  # "It will freeze!"
    place(m, yawn_tone(1.6, amp=0.035, f0=440, f1=200), 69.6)                        # the mother's sigh
    # S5 70.3-97: the cold morning (a cool shur pad), the quilt (a whoosh, a drum), breakfast (the theme, hopeful), out (drums), alone (a lonely phrase)
    place(m, pad([shur(0, -1), shur(2, -1), shur(4, -1)], 8.6, amp=0.03, a=1.2, r=1.0, bright=4), COLD)
    tanbur(m, [(4, 0), (2, 0.8), (0, 1.6)], COLD + 0.4, amp=0.06, step=0.9)
    place(m, drum(dur=1.4, f0=60, amp=0.35, noise=0.3), PULL + 0.05)
    tar(m, [(0, 0), (2, 0.25), (4, 0.5), (7, 0.75)], 83.9, amp=0.07, step=0.25)      # "Breakfast?"
    place(m, pad([mahur(0), mahur(4), mahur(0, 1)], 5.5, amp=0.025, a=0.8, r=1.2, bright=5), BUNDLE + 4.8)
    for k, t in enumerate((OUT, OUT + 0.35, OUT + 0.7)):
        place(m, tombak_hit(0.16, True, 30 + k), t)
    place(m, drum(dur=1.6, f0=50, amp=0.4, noise=0.3), SLAM_T)
    tar(m, [(4, 0), (3, 0.6), (2, 1.2), (1, 1.8), (0, 2.6)], ALONE + 1.0, amp=0.06, step=0.55)
    # S6 97-120: the road (the theme, walking), the forest (a dark drone), the footsteps (silence between them), the div (his heavy figure),
    # the gulp, the end card (a big drum, the theme's first notes as a question)
    daf_beat(m, ROAD, FOREST - 0.4, beat=0.28, amp=0.06, seed=40)
    tar(m, HTHEME, ROAD + 0.4, amp=0.08, step=0.55)
    place(m, drone(36.71, 5.2, amp=0.05, a=1.2, r=0.6), FOREST)
    place(m, pad([shur(0, -1), shur(1, -1), shur(4, -1)], 5.0, amp=0.025, a=1.5, r=0.8, bright=3), FOREST + 0.2)
    place(m, drone(34.65, 4.0, amp=0.07, a=0.2, r=0.8), BOOMS)
    for t in STEPS3:
        place(m, drum(dur=1.4, f0=38, amp=0.6, noise=0.35), t)
    place(m, drone(32.7, 4.4, amp=0.09, a=0.1, r=1.0), DIV_OUT)
    for deg, dt in DTHEME:
        place(m, pluck_fast(mahur(deg, -1), 1.4, amp=0.16), DIV_OUT + 0.1 + dt * 0.28, pan=-0.1)
    place(m, drum(dur=2.6, f0=36, amp=0.9, noise=0.45), DIV_OUT + 0.1)
    place(m, drum(dur=3.0, f0=40, amp=0.8, noise=0.4), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.4, amp=0.05, a=0.2, r=2.0, bright=5), END_CARD)
    tar(m, HTHEME[:5], END_CARD + 0.5, amp=0.12, step=0.45, low=True)


def sfx(s):
    # S1: the forest at night (wind, crickets), a giant step and the roar, Hasan's teeth chattering
    place(s, noise_bed(7.0, amp=0.02, lo=200, hi=1600, lfo=0.2, seed=101), 0.0)
    crickets(s, 0.0, 6.8, amp=0.006, seed=102)
    place(s, boom_step(0.35, seed=103), 0.1)
    place(s, roar(1.9, amp=0.28, seed=104), 0.45)
    for k in range(10):
        place(s, tombak_hit(0.025, False, 105 + k), HOOK_B + 0.1 + k * 0.09, pan=0.1)
    # S2: morning in the village: the rooster, birds, a hen
    place(s, noise_bed(4.6, amp=0.01, lo=300, hi=2000, lfo=0.2, seed=110), 7.0)
    place(s, rooster(0.05, seed=111), 7.5, pan=0.4)
    for k, t in enumerate((8.9, 9.2, 10.4, 10.7)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.02), t, pan=0.3 - 0.2 * k)
    # S3: the oven (a low crackle), the spinning wheel (whirr) until she stops it to scold, snores, the gleam
    place(s, crackle(DAYS - WIDE, amp=0.03, seed=120), WIDE)
    place(s, whirr(SCOLD + 0.3 - WIDE, amp=0.025, rate=1.3, seed=121), WIDE)
    place(s, whirr(DAYS - TURN_OVER, amp=0.02, rate=1.3, seed=122), TURN_OVER + 0.5)
    for t, a in ((ASLEEP + 0.1, 0.05), (ASLEEP + 6.6, 0.035), (TURN_OVER + 4.3, 0.06)):
        place(s, snore(a, seed=int(t * 10)), t)
    place(s, twinkle(0.035), GLEAM)
    place(s, rustle(0.04, 0.8, seed=123), TURN_OVER + 3.6)
    # S4: steps, the jug, the basket, the pat on the head
    place(s, crackle(COLD - DAYS, amp=0.025, seed=130), DAYS)
    steps(s, DAYS + 0.5, DAYS + 3.4, step=0.45, amp=0.03, seed=131, pan=0.2)
    place(s, bell(900, 0.6, 0.015), WATER + 0.3, pan=0.3)
    place(s, knock(0.05), PAT); place(s, knock(0.04), PAT + 0.28)
    # S5: the cold (wind outside), the quilt flies off (a whoosh), teeth chattering, the bundle tied, out of the door, the slam, hens
    place(s, noise_bed(OUT - COLD, amp=0.02, lo=300, hi=2500, lfo=0.3, seed=140), COLD)
    place(s, crackle(OUT - COLD, amp=0.012, seed=141), COLD)
    steps(s, COLD + 1.0, COLD + 3.4, step=0.42, amp=0.035, seed=142, pan=0.1)
    place(s, whoosh(2.0, amp=0.12, seed=143), PULL - 1.6)
    for k in range(14):
        place(s, tombak_hit(0.022, False, 144 + k), BLANKET + 2.1 + k * 0.08, pan=-0.1)
    place(s, rustle(0.05, 0.9, seed=145), BUNDLE + 1.0)
    place(s, noise_bed(TOTAL - OUT, amp=0.012, lo=300, hi=2000, lfo=0.2, seed=146), OUT)
    place(s, creak(0.6, amp=0.06, seed=147), OUT - 0.05)
    place(s, knock(0.12), OUT + 0.15)
    steps(s, OUT + 0.2, OUT + 1.1, step=0.18, amp=0.05, seed=148)
    place(s, slam(0.3, seed=149), SLAM_T)
    for k, t in enumerate((ALONE + 0.5, ALONE + 0.75, ALONE + 2.9, ALONE + 3.2)):
        place(s, cluck(0.04, seed=150 + k), t, pan=0.4)
    # S6: walking down the lane (birds), the forest (wind in the leaves, an owl), the three giant steps (birds flee), the div's breath, the gulp
    steps(s, ROAD + 0.3, FOREST - 0.5, step=0.45, amp=0.025, seed=160, pan=0.1)
    for k, t in enumerate((ROAD + 1.0, ROAD + 2.4)):
        place(s, chirp(3100 + 200 * k, amp=0.015), t, pan=0.3)
    place(s, noise_bed(TOTAL - FOREST, amp=0.02, lo=200, hi=1400, lfo=0.15, seed=161), FOREST)
    steps(s, FOREST + 0.3, BOOMS, step=0.6, amp=0.03, seed=162, pan=0.0)
    place(s, owl(0.03), FOREST + 2.2, pan=-0.4)
    for k, t in enumerate(STEPS3):
        place(s, boom_step(0.45 + 0.08 * k, seed=170 + k), t)
    wings(s, STEPS3[0] + 0.2, n=8, rate=0.09, amp=0.05, seed=174, pan=0.3)
    for k in range(5):
        place(s, chirp(2600 + 300 * k, amp=0.02), STEPS3[0] + 0.3 + k * 0.1, pan=0.4)
    place(s, boom_step(0.55, seed=175), DIV_OUT + 0.2)
    place(s, noise_bed(2.0, amp=0.05, lo=80, hi=500, lfo=0.6, seed=176), DIV_OUT + 2.8)     # a great breath out
    place(s, gulp(0.06, seed=177), GULP + 0.4)


LINES = [("p1s1a", 2.75),
         ("p1s3a", 12.0), ("p1s3b", 18.2), ("p1s3c", 21.9), ("p1s3d", 27.1), ("p1s3e", 30.6), ("p1s3f", 33.8), ("p1s3g", 36.4),
         ("p1s3h", 38.95), ("p1s3i", 42.1),
         ("p1s4a", 47.6), ("p1s4b", 52.7), ("p1s4c", 55.0), ("p1s4d", 58.1), ("p1s4e", 60.3), ("p1s4f", 64.6), ("p1s4g", 66.1),
         ("p1s5a", 70.6), ("p1s5b", 74.3), ("p1s5c", 76.1), ("p1s5d", 79.2), ("p1s5e", 83.8), ("p1s5f", 86.0), ("p1s5g", 90.4),
         ("p1s5h", 93.8),
         ("p1s6a", 97.3), ("p1s6b", 101.5), ("p1s6c", 108.6), ("p1s6d", 110.9)]
if __name__ == "__main__":
    build(1, TOTAL, music, sfx, LINES, f'{AUDIO}/part01.wav')
    print('done')
