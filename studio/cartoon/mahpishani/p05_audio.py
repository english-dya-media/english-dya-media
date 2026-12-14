"""Part 5 · The Shoe — timing, music and sound.
Scene starts: s1 0 (hook: the yard; the rooster on the oven's lid: "Cock-a-doodle-doo! The moon is in the oven!"), s2 4.4 (title: the golden
shoe in the moonlit stream), s3 9.0 (the heap of rice and lentils where part 4 ended: the girl in tears; her mother's voice from the tree:
"Don't cry, my moon." "Mother…?"; the hen and her chicks sort it all (narration); "Thank you, little ones!"; "Now, go to the jar under the
tree."), s4 26.2 (the jar: she digs it up, golden light; the dress like the night sky and the golden shoes: "A dress… and golden shoes!"
"Go to the festival, my moon. But come home before them."; sparkles: she stands in the dress), s5 41.0 (the king's garden at night: all
turn to look (narration); Molla Baji and her daughter: "Who is that girl?" "She looks like… no. It can't be her!"; the girl's whisper: "I
must go home… before them!"), s6 59.2 (the ford at night: she hops the stones, a shoe slips into the water: "My shoe!" … "No time!"; home:
she sits by two neat heaps as they come in: "You… sorted it ALL?!"), s7 72.8 (the ford in the morning: the king's son's horse will not
drink (narration); he lifts the shoe out of the water: "A golden shoe… Who does it belong to?"; the queen goes from house to house
(narration), a girl tries it: too big), s8 89.6 (the yard: "The queen is coming! Quick… into the oven!"; the lid: "And not a sound!"; the
stepsister forces her foot in: "It fits! It fits perfectly!" (the tail wags: she is lying); the queen: "No. It does not. Is there no other
girl here?"; Molla Baji: "No other girl, Your Majesty!"), s9 108.8 (the rooster on the lid: "Cock-a-doodle-doo! The moon is in the oven!";
"Shoo! Silly bird!"; "Open the oven."; the lid comes off, moonlight: the girl rises; the shoe fits (narration)), s10 125.6 (the wedding in
the king's garden (narration); Molla Baji and her daughter walk away in shame (narration), the tail droops, wags once, a bray; the moon over
the palace), end card 140.4 (THE END), end 145.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from msfx import *
from p04_audio import grains, boing, poof, bray, wah, tar_e, rv, smash

TOTAL = 145.4
S = {"s1": 0.0, "s2": 4.4, "s3": 9.0, "s4": 26.2, "s5": 41.0, "s6": 59.2, "s7": 72.8, "s8": 89.6, "s9": 108.8, "s10": 125.6}
END_CARD = 140.4
# s1 the hook
H_FLAP = 0.05                  # the rooster flaps up onto the lid (lands 0.45)
H_CROW = 0.4
# s3 the heap, the hen and her chicks
VOICE1 = 9.5                   # her mother's voice from the tree: "Don't cry, my moon."
GLOW_T = 9.2                   #   a warm light from the pomegranate tree
LOOKUP = 11.7                  # the girl lifts her head: "Mother…?"
HENS = 13.4                    # the hen and her chicks hurry in from the right (narration 13.8)
PECK0 = 14.6                   #   the pecking and sorting (14.6-19.6)
PECK1 = 19.6
SPARK_T = 19.7                 #   a sparkle over two neat heaps
THANKS = 20.4                  # the girl smiles through her tears: "Thank you, little ones!"
JARCALL = 22.6                 # her mother's voice: "Now, go to the jar under the tree." (she turns to the tree)
# s4 the jar
DIG = 26.2                     # under the pomegranate tree: she digs (26.6-28.4)
JAR_UP = 28.4                  #   the jar comes up out of the earth (28.4-29.2)
UNTIE = 29.5                   #   the cloth comes off
BURST = 29.8                   #   golden light bursts out
GOWN = 30.6                    # the dress and the shoes rise out of the jar
WOW = 31.4                     #   "A dress… and golden shoes!"
GO = 34.2                      #   her mother: "Go to the festival, my moon. But come home before them."
CHANGE = 37.4                  # sparkles spiral round her (37.4-38.8), a flash (38.6): she stands in the dress
CHANGE_FLASH = 38.6
# s5 the festival
FEST = 41.0                    # the king's garden at night: she walks in along the pool; heads turn (narration 41.4)
WHO = 47.4                     # Molla Baji and her daughter close: "Who is that girl?" (47.7) "She looks like… no. It can't be her!" (49.4)
WAG1 = 50.2
SEE = 52.6                     # the girl close: she sees them coming; her whisper (53.8): "I must go home… before them!"
SLIP = 56.6                    #   she turns and hurries away (56.6-59.2)
# s6 the ford at night; home
FORD = 59.2                    # she runs in from the left
HOPS = (60.3, 60.9, 61.5)      #   the three stepping stones
LOSE_T = 61.0                  #   her left shoe slips off …
PLOP_T = 61.35                 #   … into the water
BANK_T = 62.1                  #   the far bank: she turns: "My shoe!" (62.4)
NOTIME = 64.4                  #   distant drums: the festival ending; "No time!"; she runs on (65.4)
HOME = 66.6                    # the yard at night: she sits by two neat heaps, her old dress, the scarf down
BANG_T = 67.2                  #   the door bangs open: Molla Baji and her daughter
GAPE = 68.4                    #   "You… sorted it ALL?!"
# s7 the next morning
MORNING_T = 72.8               # the ford in the morning: the king's son and his horse (narration 73.2)
DIP_T = 74.6                   #   the horse lowers its head to drink …
SHY_T = 75.8                   #   … and shies, snorting
FIND = 79.0                    # the prince lifts the shoe out of the water: "A golden shoe… Who does it belong to?" (80.4)
SEARCH = 84.2                  # the queen at a door, the maid with the shoe on a cushion (narration 84.5); a girl tries it: too big (86.6-89)
TRY1 = 86.6
# s8 the yard: the oven; the stepsister
QUEEN_COMING = 89.6            # Molla Baji at the gate, drums: "The queen is coming! Quick… into the oven!" (90.4)
GRAB = 92.4                    #   she grabs the girl's wrist and pulls her to the oven
LID_T = 94.4                   # the lid comes down on the oven (thud 94.6); "And not a sound!" (95.4)
ENTER = 97.0                   # the queen and her maid in the yard; the stepsister forces her foot into the shoe (98.4-100.4)
SQUEEZE = 98.4
LIE = 100.4                    # the stepsister close: "It fits! It fits perfectly!" (100.6) — the tail wags hard
NO = 103.0                     # the queen: "No. It does not. Is there no other girl here?" (103.3); Molla Baji: "No other girl, Your Majesty!" (106.8)
# s9 the rooster; the shoe fits
ROO = 108.8                    # the rooster flaps onto the lid (108.9-109.5) and crows (109.6)
SHOO = 112.8                   # Molla Baji flaps her hands at him: "Shoo! Silly bird!" (113.0)
OPEN_IT = 114.6                # the queen: "Open the oven." (114.8)
LIFT_T = 116.4                 # the maid lifts the lid (116.8): moonlight pours out (117.0); the girl rises (117.4-119.4)
LIFT_LID = 116.8
RISE0 = 117.4
FIT = 120.6                    # the foot close: the queen slips the shoe on (121.8, a chime); narration (122.4)
FIT_T = 121.8
# s10 the wedding; the end
WED = 125.6                    # the king's garden at dusk, the wedding (narration 126.0)
SHAME = 132.2                  # Molla Baji and her daughter walk away (narration 132.5); the tail droops, then one wag and a bray (138.2)
BRAY_T = 138.2
MOON_T = 140.4                 # the moon over the palace (the end card)


def cheep(amp=0.02, seed=0):
    """a chick's high little peep"""
    r = np.random.default_rng(seed)
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = r.uniform(3200, 4200) * (1 + 0.25 * np.sin(np.pi * t / 0.09))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.09) ** 2 * amp).astype(np.float32)


def peck(amp=0.02, seed=0):
    """a beak tapping the grain"""
    r = np.random.default_rng(seed)
    n = int(0.03 * SR); t = np.arange(n) / SR
    x = highpass(r.standard_normal(n).astype(np.float32), 2500) * np.exp(-t * 200)
    return (x * amp).astype(np.float32)


def chime(m, t0, amp=0.04):
    """a bright magic chime: bells up the scale"""
    for k, deg in enumerate((0, 2, 4, 7)):
        place(m, bell(esfahan(deg, 2), 2.0, amp * (1 - 0.12 * k)), t0 + 0.09 * k, pan=0.2 - 0.12 * k)


def music(m):
    # S1 0-4.4: the hook: a tombak hit as he lands, a cheeky santur figure under the crow, a held chord
    place(m, tombak_hit(0.1, low=True, seed=501), H_FLAP + 0.4)
    santur(m, [(4, 0), (5, 0.25), (7, 0.5), (5, 0.75), (7, 1.0)], H_CROW + 2.9, amp=0.05, step=0.3)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.025, a=0.2, r=0.8, bright=5), 0.2)
    # S2 4.4-9.0: the title: the lullaby on the santur over a night pad, a drum
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.6, amp=0.03, a=0.6, r=1.4, bright=4), S["s2"])
    santur(m, MTHEME, S["s2"] + 0.3, amp=0.1, step=0.8)
    place(m, drum(dur=1.6, f0=60, amp=0.22, noise=0.12), S["s2"] + 0.2)
    # S3 9.0-26.2: tears (a low pad); her mother's voice: a warm high pad and a shimmer; the hen and chicks: a playful tar and tombak figure,
    # pizzicato santur as the heaps grow; the sparkle; thanks: a bright ney; "go to the jar": the lullaby
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.4, amp=0.025, a=0.8, r=1.0, bright=3), S["s3"])
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.03, a=0.6, r=1.4, bright=5), VOICE1 - 0.2)
    shimmer(m, VOICE1 - 0.1, 3.0, amp=0.01, seed=502, base=1320.0)
    tar_e(m, [(0, 0), (2, 0.5), (4, 1), (2, 1.5), (4, 2), (5, 2.5), (4, 3), (2, 3.5)], HENS + 0.1, amp=0.05, step=0.3, octave=0)
    for k, t in enumerate(np.arange(PECK0, PECK1, 0.6)):
        place(m, tombak_hit(0.05, low=k % 2 == 0, seed=510 + k), t)
    santur(m, [(0, 0), (2, 1), (4, 2), (5, 3), (7, 4), (5, 5), (4, 6), (7, 7), (9, 8)], PECK0 + 0.4, amp=0.05, step=0.55)
    chime(m, SPARK_T, amp=0.035)
    ney_e(m, [(4, 0, 0.5), (5, 0.5, 0.5), (7, 1.0, 1.2)], THANKS + 0.2, amp=0.03, step=0.6)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.03, a=0.6, r=1.4, bright=5), JARCALL - 0.2)
    santur(m, MTHEME[:6], JARCALL + 0.2, amp=0.05, step=0.55)
    # S4 26.2-41.0: digging: a soft tombak pulse; the jar: rising suspense; the burst: a bright chord and bells; the gown: the lullaby high
    # and full; "come home before them": a gentle warning; the change: a rising run, a flash, a full chord
    for k, t in enumerate(np.arange(DIG + 0.4, JAR_UP, 0.45)):
        place(m, tombak_hit(0.04, low=True, seed=520 + k), t)
    for k, t in enumerate(np.arange(JAR_UP, BURST, 0.25)):
        place(m, pluck_fast(esfahan(k % 5, 1), 0.8, amp=0.03 + 0.005 * k), t)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1), esfahan(4, 1)], 4.4, amp=0.04, a=0.1, r=1.6, bright=6), BURST)
    chime(m, BURST, amp=0.04)
    santur(m, MTHEME, GOWN + 0.2, amp=0.07, step=0.65, octave=1)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 3.4, amp=0.03, a=0.6, r=1.0, bright=4), GO)
    ney_e(m, [(2, 0, 0.6), (1, 0.6, 0.6), (0, 1.2, 1.4)], GO + 1.6, amp=0.03, step=0.6)
    santur(m, [(0, 0), (2, 0.25), (4, 0.5), (5, 0.75), (7, 1.0), (9, 1.25), (11, 1.5)], CHANGE, amp=0.06, step=0.4)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1), esfahan(4, 1)], 2.6, amp=0.045, a=0.05, r=1.6, bright=7), CHANGE_FLASH)
    place(m, drum(dur=1.6, f0=58, amp=0.28, noise=0.15), CHANGE_FLASH)
    # S5 41.0-59.2: the festival: daf and claps, a bright ney tune; the room hushes as she walks; Molla Baji's sly figure; the stepsister's
    # boing; the girl: worry (a held chord), a quick running figure as she slips away
    daf_beat(m, FEST, WHO, beat=0.25, amp=0.05, seed=530)
    ney_e(m, [(0, 0, 0.4), (2, 0.5, 0.4), (4, 1.0, 0.4), (5, 1.5, 0.4), (4, 2.0, 0.6), (2, 2.75, 0.4), (4, 3.25, 0.4), (0, 3.75, 0.8)],
          FEST + 0.2, amp=0.03, step=0.6)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.03, a=1.0, r=1.4, bright=5), FEST + 2.2)
    shimmer(m, FEST + 2.6, 2.6, amp=0.008, seed=531, base=1320.0)
    daf_beat(m, WHO, SEE, beat=0.5, amp=0.025, seed=532)
    santur(m, BTHEME, WHO + 0.2, amp=0.05, octave=0, step=0.45)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.6, amp=0.025, a=0.4, r=1.0, bright=3), SEE)
    for k, t in enumerate(np.arange(SLIP, S["s6"] + 0.2, 0.3)):
        place(m, pluck_fast(esfahan([4, 2, 4, 5, 4, 2, 0, 2, 4][k % 9], 0), 0.6, amp=0.045), t)
        place(m, tombak_hit(0.04, low=k % 2 == 0, seed=535 + k), t)
    # S6 59.2-72.8: the ford: the running figure; the plop: a falling note; "My shoe!": a held chord; far drums; running on; home: crickets,
    # the bang (a drum), Molla Baji's shock (a sting), the girl's secret smile (the lullaby, soft)
    for k, t in enumerate(np.arange(FORD, BANK_T, 0.3)):
        place(m, pluck_fast(esfahan([0, 2, 4, 2, 5, 4, 2, 4][k % 8], 0), 0.6, amp=0.045), t)
    place(m, pluck_fast(esfahan(7, 1), 1.4, amp=0.05), PLOP_T)
    place(m, pluck_fast(esfahan(2, 0), 1.4, amp=0.045), PLOP_T + 0.25)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.0, amp=0.03, a=0.2, r=1.0, bright=3), BANK_T + 0.3)
    for k, t in enumerate(np.arange(NOTIME + 1.0, HOME, 0.3)):
        place(m, pluck_fast(esfahan([4, 2, 0, 2][k % 4], 0), 0.6, amp=0.04), t)
    place(m, drum(dur=1.4, f0=48, amp=0.3, noise=0.3), BANG_T)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.2, amp=0.035, a=0.05, r=1.0, bright=4), GAPE)
    santur(m, MTHEME[:5], GAPE + 1.6, amp=0.045, step=0.6)
    # S7 72.8-89.6: morning: a fresh ney over a pad, the horse's trouble (a low tar), the shoe (bells, the prince's warm theme), the search:
    # a walking figure, a comic "too big"
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 6.0, amp=0.025, a=1.0, r=1.4, bright=5), MORNING_T)
    ney_e(m, [(4, 0, 0.8), (5, 0.8, 0.5), (4, 1.3, 0.5), (2, 1.8, 1.0)], MORNING_T + 0.3, amp=0.03, step=0.8)
    tar_e(m, [(0, 0), (-1, 0.4), (0, 0.8)], SHY_T, amp=0.05, step=0.4, octave=0, low=True)
    chime(m, FIND + 0.3, amp=0.03)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 5.0, amp=0.03, a=0.6, r=1.4, bright=5), FIND)
    ney_e(m, [(2, 0, 0.6), (4, 0.6, 0.6), (5, 1.2, 0.6), (4, 1.8, 1.2)], FIND + 1.0, amp=0.03, step=0.7)
    tar_e(m, [(0, 0), (2, 1), (4, 2), (2, 3), (0, 4), (2, 5), (4, 6)], SEARCH + 0.2, amp=0.045, step=0.4, octave=0)
    for t in np.arange(SEARCH + 0.2, TRY1, 0.8):
        place(m, drum(dur=0.6, f0=62, amp=0.08, noise=0.12), t)
    wah(m, TRY1 + 1.2, amp=0.04)
    # S8 89.6-108.8: the queen's drums coming; panic (a quick figure); the lid (a drum); "not a sound" (a hush); the queen's entrance (a
    # stately drum); the squeeze (strain), the lie (boing and a sly figure); the queen's verdict (a low pad); Molla Baji's lie (BTHEME)
    for k, t in enumerate(np.arange(QUEEN_COMING, LID_T, 0.5)):
        place(m, drum(dur=0.6, f0=60, amp=0.08 + 0.01 * k, noise=0.12), t, pan=-0.3)
    for k, t in enumerate(np.arange(GRAB, LID_T, 0.2)):
        place(m, pluck_fast(esfahan([4, 3, 2, 1][k % 4], 0), 0.5, amp=0.045), t)
    place(m, drum(dur=1.4, f0=46, amp=0.35, noise=0.3), LID_T + 0.2)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 2.4, amp=0.02, a=0.3, r=1.0, bright=3), LID_T + 1.0)
    for t in (ENTER, ENTER + 0.6, ENTER + 1.2):
        place(m, drum(dur=1.0, f0=56, amp=0.16, noise=0.1), t)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 3.0, amp=0.025, a=0.6, r=1.0, bright=4), ENTER)
    for k, t in enumerate(np.arange(SQUEEZE, LIE, 0.4)):
        place(m, pluck_fast(esfahan(1 + k % 2, 0), 0.5, amp=0.04), t)
    santur(m, BTHEME, LIE + 0.3, amp=0.05, octave=1, step=0.35)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.6, amp=0.025, a=0.4, r=1.0, bright=3), NO)
    santur(m, BTHEME, NO + 3.9, amp=0.045, octave=0, step=0.4)
    # S9 108.8-125.6: the rooster: a tombak and a cheeky figure; the shoo; "Open the oven.": a firm drum; the lid: a rising run, a full bright
    # chord, bells; the girl rising: the lullaby; the fit: a chime and the lullaby's end
    place(m, tombak_hit(0.1, low=True, seed=540), ROO + 0.6)
    santur(m, [(4, 0), (5, 0.25), (7, 0.5), (5, 0.75), (7, 1.0)], ROO + 3.8, amp=0.045, step=0.3)
    place(m, drum(dur=1.4, f0=50, amp=0.3, noise=0.2), OPEN_IT + 0.2)
    for k, t in enumerate(np.arange(LIFT_T + 0.2, LIFT_LID + 0.3, 0.12)):
        place(m, pluck_fast(esfahan(k, 0), 0.6, amp=0.04), t)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1), esfahan(4, 1)], 4.6, amp=0.045, a=0.1, r=1.6, bright=7), LIFT_LID + 0.2)
    chime(m, LIFT_LID + 0.25, amp=0.04)
    santur(m, MTHEME, RISE0 + 0.3, amp=0.07, step=0.6)
    chime(m, FIT_T, amp=0.045)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.035, a=0.3, r=1.6, bright=5), FIT_T)
    # S10 125.6-145.4: the wedding: daf, claps, a festive ney, the trill; the walk away: a slow comic tar, the wah; the end card: a drum and
    # the lullaby in full
    daf_beat(m, WED, SHAME, beat=0.25, amp=0.06, seed=550)
    ney_e(m, [(0, 0, 0.4), (2, 0.5, 0.4), (4, 1.0, 0.4), (5, 1.5, 0.4), (7, 2.0, 0.8), (5, 3.0, 0.4), (4, 3.5, 0.4), (2, 4.0, 0.8),
              (4, 5.0, 0.4), (5, 5.5, 0.4), (7, 6.0, 1.0)], WED + 0.2, amp=0.035, step=0.6)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 6.4, amp=0.03, a=0.6, r=1.0, bright=5), WED)
    tar_e(m, [(2, 0), (1, 1), (0, 2), (-1, 3), (-2, 4), (-3, 5)], SHAME + 0.4, amp=0.04, step=0.7, octave=0)
    wah(m, BRAY_T + 0.9, amp=0.045)
    place(m, drum(dur=2.6, f0=46, amp=0.45, noise=0.25), END_CARD)
    santur(m, MTHEME, END_CARD + 0.4, amp=0.08, step=0.55)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(0)], 5.0, amp=0.035, a=0.4, r=1.8, bright=4), END_CARD)


def sfx(s):
    # S1: the yard by day: birds; wings; the rooster lands on the lid
    place(s, noise_bed(4.4, amp=0.006, lo=300, hi=2500, lfo=0.3, seed=560), 0.0)
    wings(s, H_FLAP, n=4, rate=0.1, amp=0.04, seed=561)
    place(s, knock(0.03), H_FLAP + 0.45, pan=0.3)
    # S2: the stream at night: water, crickets, a twinkle on the shoe
    place(s, river(4.6, amp=0.02, seed=562), S["s2"])
    crickets(s, S["s2"], S["s3"], amp=0.006, seed=563)
    place(s, twinkle(0.02), S["s2"] + 1.4, pan=0.2); place(s, twinkle(0.016), S["s2"] + 3.2, pan=0.2)
    # S3: the yard: birds, pigeons; the girl's sobs; the light; clucks, cheeps, pecks, grains; the sparkle
    place(s, noise_bed(S["s4"] - S["s3"], amp=0.006, lo=300, hi=2200, lfo=0.3, seed=564), S["s3"])
    sob(s, S["s3"] + 0.1, amp=0.02, seed=565, n=3)
    place(s, coo(0.02, seed=566), S["s3"] + 2.0, pan=-0.4)
    for k, t in enumerate((HENS + 0.2, HENS + 1.0, PECK0 + 1.6, PECK0 + 3.2, THANKS + 1.6)):
        place(s, cluck(0.04, seed=570 + k), t, pan=0.3)
    for k, t in enumerate(np.arange(HENS + 0.3, PECK1, 0.37)):
        place(s, cheep(0.016, seed=580 + k), t, pan=0.4 - 0.08 * (k % 9))
    steps(s, HENS, HENS + 1.2, step=0.12, amp=0.008, seed=600, pan=0.4)
    r = np.random.default_rng(601)
    for t in np.arange(PECK0, PECK1, 0.11):
        place(s, peck(0.02, seed=int(t * 100)), t + r.uniform(0, 0.08), pan=r.uniform(-0.3, 0.3))
    place(s, grains(PECK1 - PECK0, amp=0.012, seed=602), PECK0)
    place(s, twinkle(0.03), SPARK_T, pan=0.1)
    for k in range(4):
        place(s, cheep(0.02, seed=610 + k), THANKS + 0.3 + 0.2 * k, pan=0.3)
    # S4: earth, the jar, the cloth, the burst of light, the gown's twinkles, the change
    for k, t in enumerate(np.arange(DIG + 0.4, JAR_UP, 0.45)):
        place(s, dig(0.04, seed=620 + k), t)
    place(s, scrape(0.5, amp=0.03, seed=630), JAR_UP)
    place(s, rustle(0.03, 0.6, seed=631), UNTIE)
    place(s, whoosh(1.0, amp=0.05, seed=632), BURST - 0.5)
    for k in range(6):
        place(s, twinkle(0.016), GOWN + 0.3 + 0.6 * k, pan=0.3 - 0.1 * k)
    place(s, whoosh(1.4, amp=0.06, seed=633), CHANGE)
    for k in range(5):
        place(s, twinkle(0.02), CHANGE + 0.2 * k, pan=-0.3 + 0.15 * k)
    # S5: the festival: a crowd, laughter, claps; the stepsister's tail (boing); the girl hurries away (steps)
    place(s, murmur(S["s6"] - FEST, amp=0.014, seed=640), FEST)
    claps(s, FEST, FEST + 2.6, beat=0.5, amp=0.025, seed=641, people=5)
    place(s, laugh(1.4, amp=0.02, seed=642, voices=3), FEST + 3.0, pan=-0.3)
    place(s, jingle(0.02, seed=643), WHO + 0.2, pan=0.2)
    place(s, boing(0.05, f0=180), WAG1)
    steps(s, SLIP + 0.2, S["s6"] + 0.2, step=0.22, amp=0.02, seed=644)
    place(s, rustle(0.03, 0.5, seed=645), SLIP + 0.1)
    # S6: the ford: crickets, the water; running feet, the hops, the plop; far drums; home: crickets, the door, bangles
    crickets(s, FORD, HOME, amp=0.007, seed=650)
    place(s, river(HOME - FORD, amp=0.022, seed=651), FORD)
    steps(s, FORD, HOPS[0], step=0.18, amp=0.025, seed=652)
    for k, t in enumerate(HOPS):
        place(s, knock(0.02), t, pan=-0.2 + 0.2 * k)
    place(s, splash(0.05, seed=653, dur=0.6), PLOP_T)
    steps(s, BANK_T, BANK_T + 0.3, step=0.15, amp=0.02, seed=654, pan=0.3)
    for t in np.arange(NOTIME - 0.6, HOME, 0.5):
        place(s, drum(dur=0.6, f0=64, amp=0.03, noise=0.1), t, pan=-0.6)
    steps(s, NOTIME + 1.0, HOME, step=0.18, amp=0.022, seed=655, pan=0.5)
    crickets(s, HOME, S["s7"], amp=0.006, seed=656)
    place(s, slam(0.15, seed=657), BANG_T, pan=0.4)
    place(s, jingle(0.03, seed=658, n=6), BANG_T + 0.2, pan=0.3)
    # S7: morning at the ford: birds, the water, hooves, the horse's snort and whinny; the shoe out of the water (drips); the search: steps,
    # a knock, murmurs
    place(s, river(S["s8"] - MORNING_T, amp=0.02, seed=660), MORNING_T)
    for k, t in enumerate((MORNING_T + 0.4, MORNING_T + 1.6, MORNING_T + 3.4, FIND + 1.2)):
        place(s, chirp(3000 + 200 * (k % 3), amp=0.03), t, pan=-0.3 + 0.2 * k)
    hooves(s, MORNING_T, DIP_T, step=0.5, amp=0.03, pan=-0.2, seed=661)
    place(s, splash(0.03, seed=662, dur=0.4), DIP_T + 0.4)
    place(s, snort(0.06, seed=663), SHY_T + 0.1, pan=-0.2)
    place(s, neigh(0.05, seed=664), SHY_T + 0.6, pan=-0.2)
    hooves(s, SHY_T + 0.2, SHY_T + 1.4, step=0.3, amp=0.03, pan=-0.2, seed=665)
    place(s, splash(0.035, seed=666, dur=0.5), FIND + 0.5)
    for k in range(5):
        place(s, bell(1800 + 200 * (k % 3), 0.12, 0.008), FIND + 1.0 + 0.3 * k, pan=0.1)
    steps(s, SEARCH, SEARCH + 1.6, step=0.4, amp=0.02, seed=667)
    place(s, knock(0.05), SEARCH + 1.2, pan=0.3); place(s, knock(0.05), SEARCH + 1.45, pan=0.3)
    place(s, murmur(S["s8"] - SEARCH, amp=0.01, seed=668), SEARCH)
    # S8: the yard: drums at the gate (with the music), bangles, the grab, the lid's thud and the ash; the queen's steps; the squeeze (grunts),
    # the tail (boings)
    place(s, noise_bed(S["s9"] - QUEEN_COMING, amp=0.006, lo=300, hi=2200, lfo=0.3, seed=670), QUEEN_COMING)
    place(s, jingle(0.03, seed=671, n=6), QUEEN_COMING + 0.6, pan=0.2)
    place(s, rustle(0.03, 0.5, seed=672), GRAB)
    steps(s, GRAB + 0.1, LID_T, step=0.2, amp=0.025, seed=673)
    place(s, lid_thud(0.12, seed=674), LID_T + 0.2)
    place(s, poof(0.04, seed=675), LID_T + 0.3)
    steps(s, ENTER, ENTER + 1.4, step=0.45, amp=0.02, seed=676, pan=-0.3)
    place(s, jingle(0.015, seed=677, n=3), ENTER + 0.4, pan=-0.3)
    for k, t in enumerate((SQUEEZE + 0.3, SQUEEZE + 1.1, SQUEEZE + 1.7)):
        place(s, grunt(0.04, seed=680 + k), t)
    place(s, creak(0.5, amp=0.02, seed=683), SQUEEZE + 0.9)
    for k, t in enumerate((LIE + 0.5, LIE + 1.3, LIE + 2.0)):
        place(s, boing(0.04, f0=170 + 20 * k, dur=0.6), t)
    # S9: the rooster's wings; the shoo (rustles); the lid lifted (a scrape), the light (a whoosh), the girl; the shoe slipping on
    wings(s, ROO + 0.05, n=5, rate=0.1, amp=0.05, seed=690)
    place(s, knock(0.03), ROO + 0.65, pan=0.3)
    place(s, rustle(0.04, 0.4, seed=691), SHOO + 0.2); place(s, rustle(0.04, 0.4, seed=692), SHOO + 0.7)
    wings(s, SHOO + 0.4, n=3, rate=0.09, amp=0.03, seed=693)
    place(s, lid_scrape(0.05, seed=694), LIFT_LID)
    place(s, whoosh(1.2, amp=0.05, seed=695), LIFT_LID - 0.3)
    place(s, rustle(0.025, 0.6, seed=696), RISE0 + 0.4)
    place(s, rustle(0.02, 0.4, seed=697), FIT_T - 0.4)
    for k in range(4):
        place(s, twinkle(0.02), FIT_T + 0.1 + 0.25 * k, pan=0.1)
    # S10: the wedding: a crowd, claps, the trill; the walk away: slow steps, the bray; the night: crickets
    place(s, murmur(SHAME - WED, amp=0.016, seed=700), WED)
    claps(s, WED + 0.4, SHAME - 0.4, beat=0.5, amp=0.03, seed=701, people=6)
    place(s, trill(0.03, seed=702, dur=1.6), WED + 2.2, pan=-0.3)
    place(s, trill(0.025, seed=703, dur=1.4), WED + 4.4, pan=0.3)
    steps(s, SHAME + 0.4, BRAY_T, step=0.6, amp=0.02, seed=704)
    place(s, boing(0.035, f0=140, dur=0.8), BRAY_T - 0.5)
    place(s, bray(0.08, seed=705), BRAY_T)
    crickets(s, MOON_T - 0.6, TOTAL, amp=0.006, seed=706)


LINES = [("p5s1a", 0.4),
         ("p5s3a", 9.5), ("p5s3b", 11.7), ("p5s3c", 13.8), ("p5s3d", 20.7), ("p5s3e", 22.6),
         ("p5s4a", 31.4), ("p5s4b", 34.2),
         ("p5s5a", 41.4), ("p5s5b", 47.7), ("p5s5c", 49.4), ("p5s5d", 53.8),
         ("p5s6a", 62.4), ("p5s6b", 64.4), ("p5s6c", 68.4),
         ("p5s7a", 73.2), ("p5s7b", 80.4), ("p5s7c", 84.5),
         ("p5s8a", 90.4), ("p5s8b", 95.4), ("p5s8c", 100.6), ("p5s8d", 103.3), ("p5s8e", 106.8),
         ("p5s9a", 109.6), ("p5s9b", 113.0), ("p5s9c", 114.8), ("p5s9d", 122.4),
         ("p5s10a", 126.0), ("p5s10b", 132.5)]
if __name__ == "__main__":
    build(5, TOTAL, music, sfx, LINES, f'{AUDIO}/part05.wav')
    print('done')
