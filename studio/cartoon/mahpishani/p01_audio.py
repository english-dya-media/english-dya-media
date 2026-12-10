"""Part 1 · The Teacher — timing, music and sound (the first part of Mah Pishani).
Scene starts: s1 0 (hook: night, a silver light rises from a deep well; a girl climbs out, a moon shining on her forehead: "This light… is it
coming from me?"), s2 7.0 (title: the weaver's courtyard in the morning, pigeons), s3 11.6 (the weaver at his loom, the mother fixing her
little girl's scarf: "Once upon a time…"; "There. Now my little moon is ready for school." "Mother, why do you always call me 'moon'?"
"Because you light up my whole world."; the father: "Hurry, little one!…"; she runs off), s4 33.4 (the maktab: girls reading at their book
stands, Molla Baji on her cushion: "Ah, my best student!…" "Have a sweet… Have two!"; her daughter pouts: "Why does SHE get sweets?…"
"Hush, you!"; "…does your mother give you sweets like these?" "No… but she gives me warm bread, and kisses." "Bread? Poor thing! If I were
your mother, I'd give you honey every day."), s5 62.4 (after the lesson: the secret game: "Do you like games?…" "…ask your mother for
vinegar… from the big jar." "When she leans over the jar, shout 'Boo!' and close the lid." "And then?" "Then count to forty…"),
s6 83.6 (dusk at home: "Mother, can I have some vinegar?…" "Vinegar? At this hour?…"; the storeroom: the mother dips a bowl into the big
jar, the girl shouts "Boo!", "Oh!", the girl's eyes shut tight: a splash, the lid falls (nothing shown), "One… two… three…"; the jar
shut, the bowl on the floor: "Mother…? Mother, it's only a game!"; night, the father with a lantern: "But her mother didn't answer…"),
s7 112.4 (the lonely weaver; Molla Baji with a jar of honey: "Your house needs a wife…" "Maybe… you are right."; the wedding; "Forty days
passed. Then, one night…": light under the storeroom door; inside, the jar shines, a flash: a yellow cow stands by the jar and looks at the
girl with her mother's eyes: "Those eyes… Mother? Is that you?"; a tear), end card 144.4 (NEXT PART · The Yellow Cow), end 149.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from msfx import *

TOTAL = 149.4
S = {"s1": 0.0, "s2": 7.0, "s3": 11.6, "s4": 33.4, "s5": 62.4, "s6": 83.6, "s7": 112.4}
END_CARD = 144.4
HOOK_B = 2.6                   # the hook, closer: she rises out of the well, the moon shines on her forehead
HANDS = 1.3                    #   her hands grip the rim (in the wide shot)
SHINE = 3.3                    #   the moon on her forehead lights up
WIDE = 11.6                    # the courtyard: the weaver at his loom, the mother fixes the girl's scarf (narration)
TWO = 19.2                     # the mother and the girl closer: "There…" "…why do you always call me 'moon'?"
MCLOSE = 25.3                  # the mother close: "Because you light up my whole world."
FATHER_T = 28.6                # the father at his loom: "Hurry, little one!…"
RUN = 31.3                     # the girl runs off waving, pigeons fly up
MK_WIDE = 33.4                 # the maktab: girls at their book stands, Molla Baji on her cushion (narration)
MB1 = 38.2                     # Molla Baji close, beckoning: "Ah, my best student!…"
SWEETS = 41.0                  # the two of them on the cushion: the bowl of sweets: "Have a sweet…"
SISTER = 44.4                  # her daughter pouting: "Mother! Why does SHE get sweets?…"
SHARP = 47.2                   # Molla Baji snaps: "Hush, you!" then sweet again
TALK = 48.6                    # the two: "…does your mother give you sweets like these?" "No… but she gives me warm bread, and kisses."
HONEY = 56.6                   # Molla Baji close: "Bread? Poor thing!…honey every day."; her smile turns sly
AFTER = 62.4                   # the afternoon: the girls go home, Molla Baji keeps the girl (narration)
WHISPER = 66.2                 # Molla Baji kneels by the girl: "Do you like games?…" "A secret game? Tell me!"
PLAN = 71.2                    # Molla Baji close, half in shadow: "…vinegar… from the big jar." "…shout 'Boo!' and close the lid."
ANDTHEN = 78.4                 # the girl close: "And then?"
FORTY = 79.4                   # Molla Baji very close, her green eyes glinting: "Then count to forty…"
DUSK = 83.6                    # home at dusk: "Mother, can I have some vinegar?…" "Vinegar? At this hour?…"
STORE = 92.0                   # the storeroom by lamplight: the mother dips a bowl into the big jar, the girl behind her
BOO_T = 95.0                   #   "Boo!"
EYES = 96.4                    # the girl close, eyes shut tight: the splash, the lid (nothing shown); counting; she opens her eyes
SPLASH_T = 96.55
THUD_T = 97.0
OPEN_T = 101.0
ALONE = 101.6                  # the jar shut, the bowl on the floor: "Mother…? Mother, it's only a game!"
NIGHT = 106.0                  # night in the courtyard: the father with a lantern, the girl crying (narration)
LONELY = 112.4                 # the weaver idle at his loom; Molla Baji comes with a jar of honey (narration)
PROPOSE = 118.4                # the two: "Your house needs a wife…" "Maybe… you are right."
WEDDING = 123.8                # the wedding in the courtyard, lamps; the girl alone at the side (narration)
GLOW = 127.6                   # night, forty days later: light under the storeroom door; the girl opens it (narration)
DOOR_T = 131.2                 #   the door creaks open
COW_T = 132.6                  # inside: the jar shines and trembles, a flash, a yellow cow stands by the jar
FLASH_T = 133.7
FACE = 137.0                   # the cow's face: her mother's eyes, a slow blink
GIRL_SEES = 139.4              # the girl close: "Those eyes… Mother? Is that you?"
TEAR = 143.4                   # the cow close, a tear (the end card comes on this picture)


def music(m):
    # S1 0-7: the hook: a dark drone and pad, a silver shimmer rising out of the well, a swell as the moon shines
    place(m, drone(36.71, 7.0, amp=0.035, a=1.0, r=1.2), 0.0)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 7.0, amp=0.035, a=1.5, r=1.2, bright=4), 0.0)
    shimmer(m, 0.4, 2.6, amp=0.012, seed=1, base=1320.0)
    place(m, pad([esfahan(0), esfahan(2), esfahan(4), esfahan(0, 1)], 4.0, amp=0.025, a=0.4, r=2.0, bright=5), SHINE - 0.2)
    place(m, bell(esfahan(4, 2), 3.0, 0.04), SHINE)
    santur(m, [(4, 0), (3, 1), (0, 2)], 5.95, amp=0.04, step=0.35)
    # S2 7-11.6: the title: the girl's lullaby on the santur over a warm pad
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.8, amp=0.03, a=0.5, r=1.5, bright=5), 7.0)
    santur(m, MTHEME, 7.25, amp=0.12, step=0.8)
    place(m, drum(dur=1.4, f0=70, amp=0.18, noise=0.1), 7.2)
    # S3 11.6-33.4: a warm morning: the theme softly under the narration, the ney for the mother's words, a skip as the girl runs off
    place(m, pad([esfahan(0), esfahan(4)], 13.6, amp=0.02, a=2.0, r=2.0, bright=4), WIDE)
    santur(m, MTHEME[:5], WIDE + 0.8, amp=0.05, step=0.9)
    santur(m, [(2, 0), (3, 0.5), (4, 1), (5, 1.5), (4, 2.5)], TWO + 0.3, amp=0.045, step=0.6)
    ney_e(m, [(4, 0, 1.2), (3, 1.2, 0.6), (2, 1.8, 1.6)], MCLOSE + 0.2, amp=0.045, step=0.9)
    place(m, pad([esfahan(2), esfahan(4), esfahan(0, 1)], 4.0, amp=0.025, a=0.8, r=1.5, bright=5), MCLOSE)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0)], FATHER_T + 0.3, amp=0.05, step=0.35)
    santur(m, [(0, 0), (2, 0.5), (4, 1), (5, 1.5), (7, 2), (5, 3), (4, 3.5), (2, 4), (4, 5)], RUN + 0.1, amp=0.1, step=0.25)
    daf_beat(m, RUN, MK_WIDE - 0.1, beat=0.22, amp=0.05, seed=5)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 2.4, amp=0.03, a=0.3, r=0.8, bright=5), RUN)
    # S4 33.4-62.4: the maktab: a light dance figure; Molla Baji's sly turn; a sting at the pout and the snap
    place(m, pad([esfahan(0), esfahan(2), esfahan(4)], 4.8, amp=0.02, a=1.0, r=1.0, bright=4), MK_WIDE)
    daf_beat(m, MK_WIDE + 0.2, MB1 - 0.3, beat=0.3, amp=0.035, seed=10)
    santur(m, MTHEME[:6], MK_WIDE + 0.4, amp=0.05, step=0.5)
    santur(m, BTHEME, MB1 + 0.15, amp=0.07, octave=0, step=0.45)
    santur(m, [(4, 0), (6, 0.5), (8, 1.0)], SWEETS + 0.3, amp=0.07, step=0.3)
    santur(m, [(7, 0), (6, 0.5), (4, 1.0), (5, 1.5), (4, 2.0)], SWEETS + 1.9, amp=0.06, step=0.3)
    place(m, pad([esfahan(0), esfahan(2), esfahan(4)], 3.6, amp=0.025, a=0.5, r=0.8, bright=5), SWEETS)
    tar(m, [(4, 0), (3, 0.3), (2, 0.6), (1, 1.2)], SISTER + 0.2, amp=0.05, step=0.4)
    place(m, drum(dur=0.5, f0=60, amp=0.18, noise=0.25), SHARP - 0.05)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 1.4, amp=0.015, a=0.05, r=0.8, bright=3), SHARP + 0.6)
    place(m, pad([esfahan(0), esfahan(4)], 8.0, amp=0.018, a=1.5, r=1.5, bright=4), TALK)
    santur(m, [(2, 0), (4, 1), (2, 2)], TALK + 4.3, amp=0.035, step=0.6)
    santur(m, BTHEME, HONEY + 0.2, amp=0.06, octave=0, step=0.5)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(0)], 3.0, amp=0.03, a=0.8, r=1.2, bright=3), HONEY + 4.0)
    place(m, pluck_fast(esfahan(6, -1), 2.0, amp=0.1), HONEY + 4.7)
    # S5 62.4-83.6: the secret: a low drone, slow pulses under the plan, the sly figure, a sting on "forty"
    place(m, drone(36.71, 21.0, amp=0.022, a=2.0, r=1.5), AFTER)
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(5, -1)], 8.5, amp=0.022, a=2.0, r=1.5, bright=3), AFTER)
    santur(m, BTHEME, WHISPER + 0.4, amp=0.04, octave=0, step=0.7)
    for k, t in enumerate(np.arange(PLAN + 0.2, ANDTHEN, 0.9)):
        place(m, drum(dur=0.6, f0=52, amp=0.05 + 0.004 * k, noise=0.05), t)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(1)], 7.0, amp=0.012, a=1.0, r=0.6, bright=3), PLAN)
    place(m, pluck_fast(esfahan(4, 0), 1.2, amp=0.05), ANDTHEN + 0.1)
    place(m, drum(dur=1.4, f0=42, amp=0.4, noise=0.3), FORTY + 3.7)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 1.0, amp=0.04, a=0.05, r=0.8, bright=3), FORTY + 3.7)
    santur(m, BTHEME[:4], FORTY + 0.3, amp=0.025, octave=0, step=0.4)
    # S6 83.6-112.4: dusk at home (the lullaby, warm), the storeroom (tension rising), the "Boo" (a stab), then silence;
    # the counting in silence; a lonely ney when she calls; a low sad pad through the night
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 8.4, amp=0.022, a=1.5, r=1.5, bright=4), DUSK)
    santur(m, MTHEME, DUSK + 0.6, amp=0.045, step=0.8)
    place(m, drone(36.71, 4.4, amp=0.05, a=1.0, r=0.2), STORE)
    place(m, pad([esfahan(0, -1), esfahan(1, -1), esfahan(5, -1)], 4.4, amp=0.03, a=2.0, r=0.2, bright=3), STORE)
    place(m, drum(dur=1.0, f0=58, amp=0.25, noise=0.3), BOO_T + 0.02)
    ney_e(m, [(4, 0, 1.4), (3, 1.4, 0.8), (2, 2.2, 1.0), (1, 3.2, 1.8)], ALONE + 3.8, amp=0.04, step=0.85)
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(4, -1)], 7.4, amp=0.025, a=1.5, r=1.5, bright=3), NIGHT)
    santur(m, [(4, 0), (2, 1.5), (1, 2.5), (0, 4)], NIGHT + 1.0, amp=0.035, step=0.8)
    # S7 112.4-149.4: the lonely weaver, Molla Baji's sly turn with the honey, a wedding with a hollow joy, the night of the turn
    place(m, pad([esfahan(0), esfahan(2)], 6.0, amp=0.018, a=1.5, r=1.0, bright=3), LONELY)
    santur(m, [(2, 0), (1, 1), (0, 2)], LONELY + 0.4, amp=0.035, step=0.9)
    santur(m, BTHEME, LONELY + 2.6, amp=0.05, octave=0, step=0.5)
    place(m, pad([esfahan(1, -1), esfahan(4, -1)], 5.4, amp=0.02, a=1.0, r=1.0, bright=3), PROPOSE)
    place(m, pluck_fast(esfahan(0, -1), 2.0, amp=0.06), PROPOSE + 3.2)
    daf_beat(m, WEDDING, GLOW - 0.2, beat=0.24, amp=0.06, seed=60)
    tar(m, [(0, 0), (2, 0.5), (4, 1.0), (4, 1.5), (5, 1.75), (4, 2.0), (2, 2.5), (1, 3.0)], WEDDING + 0.2, amp=0.07, step=0.42)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 3.0, amp=0.02, a=1.0, r=0.5, bright=3), WEDDING + 1.2)
    place(m, drone(36.71, 5.0, amp=0.045, a=1.0, r=0.5), GLOW)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 5.0, amp=0.025, a=1.5, r=0.5, bright=4), GLOW)
    shimmer(m, GLOW + 1.0, 3.6, amp=0.01, seed=7, base=1100.0)
    place(m, drone(36.71, 4.4, amp=0.05, a=0.5, r=0.6), COW_T)
    shimmer(m, COW_T + 0.2, 1.4, amp=0.014, seed=8, base=1320.0)
    place(m, pad([esfahan(0), esfahan(2), esfahan(4), esfahan(0, 1)], 5.0, amp=0.06, a=0.08, r=2.5, bright=6), FLASH_T)
    place(m, bell(esfahan(0, 2), 3.5, 0.05), FLASH_T)
    place(m, bell(esfahan(4, 2), 3.0, 0.035), FLASH_T + 0.25)
    ney_e(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 1.0), (3, 2.6, 0.5), (4, 3.1, 1.6)], FACE + 0.2, amp=0.05, step=0.8)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 8.0, amp=0.03, a=1.5, r=1.0, bright=5), FACE)
    santur(m, [(4, 0), (2, 1), (0, 2)], TEAR + 0.1, amp=0.05, step=0.5)
    place(m, drum(dur=2.6, f0=46, amp=0.45, noise=0.25), END_CARD)
    santur(m, MTHEME, END_CARD + 0.3, amp=0.09, step=0.55)
    place(m, pad([esfahan(0), esfahan(4), esfahan(0, 1)], 5.0, amp=0.04, a=0.4, r=1.8, bright=5), END_CARD)


def sfx(s):
    # S1: night at the well: crickets, a breeze, a whoosh as she climbs, her breath, a sparkle when the moon shines
    crickets(s, 0.0, 6.9, amp=0.006, seed=101)
    place(s, noise_bed(7.0, amp=0.01, lo=200, hi=1500, lfo=0.2, seed=102), 0.0)
    place(s, rustle(0.03, 0.6, seed=103), HANDS)
    place(s, whoosh(1.4, amp=0.04, seed=104), HOOK_B - 0.8)
    place(s, twinkle(0.03), SHINE + 0.1)
    # S2-S3: morning in the courtyard: pigeons, birds, the loom's beat, a scarf rustle, the girl's quick steps, wings
    for k, t in enumerate((7.6, 9.8, 14.5, 24.0)):
        place(s, coo(0.03, seed=110 + k), t, pan=0.5 - 0.3 * k)
    for k, t in enumerate((8.4, 8.6, 10.9, 16.3, 21.4, 27.9)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.018), t, pan=0.3 - 0.15 * k)
    loom_beat(s, 7.4, TWO - 0.4, every=1.3, amp=0.035, seed=120, pan=-0.35)
    place(s, noise_bed(RUN + 2.1 - 7.0, amp=0.008, lo=300, hi=2000, lfo=0.2, seed=121), 7.0)
    place(s, rustle(0.03, 0.6, seed=122), TWO + 0.1)
    loom_beat(s, FATHER_T + 0.1, FATHER_T + 1.6, every=0.7, amp=0.05, seed=123, pan=0.0)
    steps(s, RUN + 0.2, MK_WIDE - 0.2, step=0.22, amp=0.04, seed=124, pan=-0.2)
    wings(s, RUN + 0.6, n=6, rate=0.1, amp=0.04, seed=125, pan=0.3)
    # S4: the maktab: girls reciting softly, the bangles, a bowl, a sharp tap of the switch
    place(s, murmur_kids(MB1 - MK_WIDE, amp=0.022, seed=130), MK_WIDE)
    place(s, noise_bed(AFTER - MK_WIDE, amp=0.006, lo=300, hi=1600, lfo=0.15, seed=131), MK_WIDE)
    for k, t in enumerate((MB1 + 0.4, MB1 + 1.2, SWEETS + 0.15, TALK + 0.3, HONEY + 0.4, HONEY + 3.2)):
        place(s, jingle(0.022, seed=132 + k), t, pan=0.2)
    place(s, bell(1400, 0.5, 0.012), SWEETS + 0.9)
    place(s, bell(1700, 0.4, 0.01), SWEETS + 1.5)
    place(s, knock(0.1), SHARP - 0.05)
    # S5: the afternoon: the girls leave (steps), the bangles on the girl's shoulder, a far bird; a heartbeat under "forty"
    steps(s, AFTER + 0.3, AFTER + 3.0, step=0.3, amp=0.025, seed=140, pan=-0.3)
    place(s, jingle(0.022, seed=141), AFTER + 1.6)
    place(s, noise_bed(DUSK - AFTER, amp=0.006, lo=300, hi=1500, lfo=0.1, seed=142), AFTER)
    place(s, chirp(2800, amp=0.012), AFTER + 2.4, pan=-0.5)
    heartbeat(s, FORTY + 0.3, FORTY + 3.4, bpm=70, amp=0.06)
    # S6: dusk: crickets, a pot; the storeroom: the lamp's flicker, the bowl in the vinegar, "Boo!", the splash, the lid, silence
    crickets(s, DUSK, STORE, amp=0.006, seed=150)
    place(s, bell(900, 0.6, 0.012), DUSK + 0.5, pan=0.3)
    place(s, crackle(EYES - STORE, amp=0.012, seed=151), STORE)
    place(s, pour(1.2, amp=0.025, seed=152), STORE + 1.4)
    place(s, deep_splash(0.16, seed=153), SPLASH_T)
    place(s, lid_thud(0.32, seed=154), THUD_T)
    place(s, crackle(1.0, amp=0.008, seed=155), OPEN_T)
    place(s, scrape(0.5, amp=0.02, seed=156), ALONE + 0.3)
    place(s, crackle(NIGHT - ALONE, amp=0.01, seed=157), ALONE)
    crickets(s, NIGHT, LONELY, amp=0.008, seed=158)
    place(s, owl(0.025), NIGHT + 1.6, pan=-0.4)
    steps(s, NIGHT + 0.2, NIGHT + 2.6, step=0.5, amp=0.025, seed=159, pan=0.2)
    sob(s, NIGHT + 3.0, amp=0.03, seed=160, n=3)
    sob(s, NIGHT + 5.0, amp=0.025, seed=161, n=2)
    # S7: birds by day; Molla Baji's steps and bangles; the honey jar set down; the wedding (claps, a far trill); the night of the turn
    for k, t in enumerate((LONELY + 0.6, LONELY + 3.4)):
        place(s, chirp(3200 - 200 * k, amp=0.014), t, pan=0.3)
    steps(s, LONELY + 2.0, LONELY + 4.6, step=0.45, amp=0.03, seed=170, pan=0.4)
    place(s, jingle(0.024, seed=171), LONELY + 4.4, pan=0.3)
    place(s, knock(0.06), LONELY + 5.2, pan=0.2)
    place(s, jingle(0.02, seed=172), PROPOSE + 0.3, pan=0.2)
    claps(s, WEDDING + 0.2, GLOW - 0.4, beat=0.48, amp=0.04, seed=173)
    place(s, trill(0.025, seed=174), WEDDING + 1.0, pan=-0.3)
    place(s, murmur(GLOW - WEDDING, amp=0.02, seed=175), WEDDING)
    crickets(s, GLOW, COW_T, amp=0.008, seed=180)
    steps(s, GLOW + 0.4, DOOR_T - 0.2, step=0.42, amp=0.025, seed=181, pan=0.3)
    place(s, creak(1.2, amp=0.06, seed=182), DOOR_T)
    place(s, lid_scrape(0.04, seed=183), COW_T + 0.2)
    place(s, lid_scrape(0.05, seed=184), COW_T + 0.7)
    place(s, whoosh(1.2, amp=0.08, seed=185), FLASH_T - 0.9)
    place(s, moo(0.07, seed=186, dur=2.0), FLASH_T + 1.3)
    place(s, noise_bed(TOTAL - FACE, amp=0.006, lo=150, hi=900, lfo=0.3, seed=187), FACE)
    place(s, twinkle(0.02), TEAR + 0.8)


LINES = [("p1s1a", 3.7),
         ("p1s3a", 11.9), ("p1s3b", 19.4), ("p1s3c", 22.4), ("p1s3d", 25.5), ("p1s3e", 28.9),
         ("p1s4a", 33.7), ("p1s4b", 38.4), ("p1s4c", 41.2), ("p1s4d", 44.55), ("p1s4e", 47.35), ("p1s4f", 48.8), ("p1s4g", 52.7),
         ("p1s4h", 56.8),
         ("p1s5a", 62.7), ("p1s5b", 66.4), ("p1s5c", 68.9), ("p1s5d", 71.4), ("p1s5e", 74.9), ("p1s5f", 78.55), ("p1s5g", 79.6),
         ("p1s6a", 84.0), ("p1s6b", 87.1), ("p1s6c", 95.0), ("p1s6d", 95.65), ("p1s6e", 98.2), ("p1s6f", 102.4), ("p1s6g", 106.4),
         ("p1s7a", 112.7), ("p1s7b", 118.6), ("p1s7c", 121.5), ("p1s7d", 124.1), ("p1s7e", 127.9), ("p1s7f", 139.6)]
if __name__ == "__main__":
    build(1, TOTAL, music, sfx, LINES, f'{AUDIO}/part01.wav')
    print('done')
