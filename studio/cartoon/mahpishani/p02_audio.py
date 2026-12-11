"""Part 2 · The Yellow Cow — timing, music and sound.
Scene starts: s1 0 (hook: the storeroom that night, the cow's face glowing: "Yes, my moon. It's me… your mother."; the girl's tears and
smile), s2 6.4 (title: the yard in the morning: the girl sweeps in her patched dress, the cow tied to the pomegranate tree), s3 11.0 (the
yard: "No one else could hear the cow speak… only the girl." "And her new mother was not sweet anymore." (Molla Baji and her daughter on
their carpet with sweets); "Faster, girl!…" "Mother, look! She missed a spot!" "I'm sorry… I'll sweep it again."; the father at his loom
looks up and says nothing; Molla Baji by a mountain of raw cotton: "…take that yellow cow to the meadow… and spin all this cotton."
"All of it? But it's a mountain!" "All of it, before sunset! No thread, no supper!" "No supper! No supper!"), s4 43.2 (the meadow by the
stream: she leads the cow, the cotton on her back; she spins with a drop spindle, the thread breaks: "I'll never finish… never."; the cow
lifts her head: "Don't cry, my moon. Put the cotton in my mouth." "In your mouth?"; the cow chews, glows, a fine white thread comes out of
her mouth and the girl winds it on her spindle: "Thread! Look… fine white thread!" "Take the thread, my moon. And tell no one."; sunset: a
basket of thread balls, the heap gone, she hugs the cow), s5 76.8 (home at dusk: Molla Baji with her hands on her hips; a ball of thread:
"All of it? So fine… like silk." "Who helped you?" "Nobody… Only the cow was with me." "Then tomorrow… you will spin twice as much."; she
looks at the cow: "Only the cow, hmm? We'll see."), s6 94.2 ("Years went by. Then, one windy day…": the girl is 16 now; a ball of cotton flies off the heap and bounces away;
"No! Come back!"; it drops into the old well: "It fell into the old well!" "If I go home without it…" the cow: "Be careful, my moon! That
well is very deep." "I have to get it back."; she climbs down the rope), s7 115.8 (the dry bottom of the well, a beam of daylight: "At the
bottom of the well, there was no water… only a little door."; a wisp of her cotton under it: "A door? Down here?"; she knocks; the light
flickers: "Who is knocking at my door?!"), end card 129.4 (NEXT PART · The Div in the Well), end 134.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from msfx import *

TOTAL = 134.4
S = {"s1": 0.0, "s2": 6.4, "s3": 11.0, "s4": 43.2, "s5": 76.8, "s6": 94.2, "s7": 115.8}
END_CARD = 129.4
GIRLR = 4.2                    # the hook: the girl close, tears and a smile
SWEEP = 11.0                   # the girl sweeps by the cow (narration)
CARPET = 15.5                  # Molla Baji and her daughter on their carpet with a bowl of sweets (narration)
MB_SHARP = 18.9                # Molla Baji close: "Faster, girl!…"
SIS_POINT = 21.6               # the stepsister points: "Mother, look! She missed a spot!"
SORRY = 23.5                   # the girl sweeps again: "I'm sorry… I'll sweep it again."
FATHER_T = 26.5                # the father at his loom looks up… and down again (narration)
COTTON = 30.4                  # Molla Baji by the mountain of cotton: "Now take that yellow cow…"
MOUNTAIN = 34.7                # the girl: "All of it? But it's a mountain!"
NOSUP = 36.9                   # Molla Baji: "All of it, before sunset! No thread, no supper!"
GIGGLE = 40.0                  # the stepsister: "No supper! No supper!"
WALK = 43.2                    # the meadow: she leads the cow, the cotton on her back (narration)
SPIN = 48.6                    # she spins; the thread breaks; "I'll never finish… never."
BREAK_T = 50.8                 #   the thread snaps
COW_TALK = 55.2                # the cow lifts her head: "Don't cry, my moon. Put the cotton in my mouth."
INMOUTH = 59.2                 # the girl: "In your mouth?"
MAGIC = 60.8                   # she feeds the cow a tuft; the cow chews, glows; a thread comes out of her mouth
THREAD_T = 63.0                #   the thread appears
TAKE = 68.2                    # the cow close: "Take the thread, my moon. And tell no one."
SUNSET = 71.6                  # sunset: a basket of thread balls, the heap gone, she hugs the cow (narration)
HOME = 76.8                    # the yard at dusk: she comes home; Molla Baji waits, hands on hips
SILK = 80.0                    # Molla Baji with a ball of thread: "All of it? So fine… like silk."
WHO = 82.6                     # "Who helped you?"
NOBODY = 83.9                  # the girl: "Nobody… Only the cow was with me."
TWICE = 86.4                   # Molla Baji: "Then tomorrow… you will spin twice as much."
SEE = 89.4                     # Molla Baji looks at the cow: "Only the cow, hmm? We'll see."
WIND = 94.2                    # years later (the girl is 16), the windy meadow (narration); a gust snatches a ball of cotton
GUST_T = 96.8
CHASE = 98.2                   # the girl runs after it: "No! Come back!"
FALL = 100.6                    # the old well: the ball bounces on the rim and drops in; she leans over: "It fell into the old well!"
DROP_T = 101.7
WORRY = 104.8                  # the girl at the rim: "If I go home without it…"
CAREFUL = 107.0                # the cow: "Be careful, my moon! That well is very deep."
DOWN = 110.4                   # the girl: "I have to get it back."; she climbs over the rim and down the rope
BOTTOM = 115.8                 # the bottom of the well: she comes down the rope and lands (narration)
LAND_T = 117.8
DOOR = 121.2                   # the door close, a wisp of her cotton under it: "A door? Down here?"
KNOCK_T = 123.8                # she knocks
VOICE = 125.8                  # the light flickers: "Who is knocking at my door?!" (the end card comes on this)


def rv(sig, secs=1.2, wet=0.5, seed=0):
    """a mono sound with a hollow echo (the well)"""
    return reverb(stereo(sig) if sig.ndim == 1 else sig, secs=secs, wet=wet, seed=seed)


def music(m):
    # S1 0-6.4: the hook: a soft magic pad and shimmer in the moonlit storeroom, the ney for the girl's tears
    place(m, drone(36.71, 6.4, amp=0.025, a=0.8, r=1.0), 0.0)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 6.4, amp=0.035, a=0.8, r=1.2, bright=5), 0.0)
    shimmer(m, 0.1, 3.2, amp=0.012, seed=2, base=1320.0)
    ney_e(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 0.8)], GIRLR + 0.1, amp=0.045, step=0.8)
    santur(m, [(4, 0), (5, 1), (7, 2)], GIRLR + 1.0, amp=0.04, step=0.35)
    # S2 6.4-11: the title: the lullaby on the santur, a drum
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.6, amp=0.03, a=0.5, r=1.5, bright=5), S["s2"])
    santur(m, MTHEME, S["s2"] + 0.25, amp=0.12, step=0.8)
    place(m, drum(dur=1.4, f0=70, amp=0.18, noise=0.1), S["s2"] + 0.2)
    # S3 11-43.2: the house: the lullaby turned sad under the narration; Molla Baji's sly figure; stings for the snaps
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(4, -1)], 7.6, amp=0.02, a=1.5, r=1.5, bright=4), SWEEP)
    santur(m, [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4.5)], SWEEP + 0.5, amp=0.04, step=0.8)
    santur(m, BTHEME, CARPET + 0.3, amp=0.06, octave=0, step=0.45)
    place(m, drum(dur=0.5, f0=60, amp=0.16, noise=0.25), MB_SHARP + 0.05)
    tar(m, [(4, 0), (6, 0.3), (7, 0.6)], SIS_POINT + 0.1, amp=0.045, step=0.4)
    ney_e(m, [(2, 0, 1.0), (1, 1.0, 1.4)], SORRY + 0.4, amp=0.035, step=0.9)
    place(m, pad([esfahan(0, -1), esfahan(4, -1)], 3.8, amp=0.02, a=1.0, r=1.0, bright=3), FATHER_T)
    santur(m, [(2, 0), (1, 1), (0, 2.2)], FATHER_T + 0.6, amp=0.03, step=0.8)
    santur(m, BTHEME, COTTON + 0.2, amp=0.055, octave=0, step=0.5)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 3.4, amp=0.018, a=0.8, r=0.8, bright=3), COTTON)
    place(m, pluck_fast(esfahan(6, -1), 1.6, amp=0.08), MOUNTAIN + 0.2)
    place(m, drum(dur=0.9, f0=52, amp=0.22, noise=0.3), NOSUP + 1.5)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.0, amp=0.03, a=0.05, r=1.0, bright=3), NOSUP + 1.5)
    tar(m, [(4, 0), (5, 0.25), (4, 0.5), (5, 0.75), (4, 1.0)], GIGGLE + 0.1, amp=0.05, step=0.3)
    # S4 43.2-76.8: the meadow: a walking tune; sadness at the spindle; the magic (shimmer, bells, a bright pad); a warm sunset
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 5.4, amp=0.022, a=1.0, r=1.5, bright=5), WALK)
    santur(m, MTHEME, WALK + 0.4, amp=0.06, step=0.55)
    daf_beat(m, WALK + 0.2, SPIN - 0.3, beat=0.5, amp=0.035, seed=21)
    place(m, pad([esfahan(0, -1), esfahan(2, -1)], 6.6, amp=0.018, a=1.5, r=1.0, bright=3), SPIN)
    ney_e(m, [(4, 0, 1.2), (3, 1.2, 0.6), (2, 1.8, 0.8), (1, 2.6, 1.6)], SPIN + 3.0, amp=0.04, step=0.85)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.0, amp=0.03, a=0.6, r=1.0, bright=5), COW_TALK + 0.4)
    shimmer(m, COW_TALK + 0.4, 2.4, amp=0.01, seed=22, base=1100.0)
    place(m, bell(esfahan(4, 2), 2.5, 0.03), COW_TALK + 0.5)
    place(m, pluck_fast(esfahan(4, 0), 1.0, amp=0.05), INMOUTH + 0.15)
    place(m, drone(36.71, 7.4, amp=0.02, a=1.0, r=1.0), MAGIC)
    place(m, pad([esfahan(0), esfahan(2), esfahan(4), esfahan(0, 1)], 6.0, amp=0.04, a=0.6, r=2.0, bright=6), THREAD_T - 0.3)
    shimmer(m, THREAD_T - 0.4, 4.6, amp=0.016, seed=23, base=1320.0)
    place(m, bell(esfahan(0, 2), 3.0, 0.04), THREAD_T)
    place(m, bell(esfahan(4, 2), 3.0, 0.03), THREAD_T + 0.3)
    santur(m, [(0, 0), (2, 0.5), (4, 1), (5, 1.5), (7, 2), (5, 2.5), (4, 3), (7, 3.5)], THREAD_T + 0.6, amp=0.07, step=0.3)
    ney_e(m, [(4, 0, 0.8), (5, 0.8, 0.6), (4, 1.4, 1.4)], TAKE + 0.2, amp=0.045, step=0.85)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 3.4, amp=0.028, a=0.8, r=1.0, bright=5), TAKE)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1), esfahan(0, 1)], 5.2, amp=0.035, a=1.0, r=2.0, bright=5), SUNSET)
    santur(m, MTHEME, SUNSET + 0.3, amp=0.07, step=0.55)
    # S5 76.8-94.2: dusk at home: the sly theme; suspicion: low pulses and a sting on "We'll see"
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(5, -1)], 6.0, amp=0.02, a=1.2, r=1.2, bright=3), HOME)
    santur(m, BTHEME, HOME + 0.5, amp=0.045, octave=0, step=0.55)
    place(m, pluck_fast(esfahan(4, -1), 1.6, amp=0.06), SILK + 1.2)
    place(m, drum(dur=0.5, f0=60, amp=0.15, noise=0.25), WHO + 0.05)
    ney_e(m, [(2, 0, 0.8), (1, 0.8, 1.2)], NOBODY + 0.3, amp=0.03, step=0.8)
    for k, t in enumerate(np.arange(TWICE + 0.2, SEE + 3.0, 0.9)):
        place(m, drum(dur=0.6, f0=50, amp=0.05 + 0.005 * k, noise=0.05), t)
    place(m, drone(36.71, 4.8, amp=0.025, a=1.0, r=1.2), SEE)
    santur(m, BTHEME[:4], SEE + 0.3, amp=0.03, octave=0, step=0.4)
    place(m, drum(dur=1.2, f0=44, amp=0.3, noise=0.3), SEE + 2.9)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 1.6, amp=0.035, a=0.05, r=1.0, bright=3), SEE + 2.9)
    # S6 94.2-115.8: the wind: a restless pad, a running figure, a falling figure for the drop, tension, resolve
    place(m, pad([esfahan(0, -1), esfahan(1, -1), esfahan(4, -1)], 4.0, amp=0.02, a=1.0, r=1.0, bright=3), WIND)
    santur(m, [(7, 0), (6, 0.25), (5, 0.5), (4, 0.75), (5, 1.0), (4, 1.25), (2, 1.5), (1, 1.75)], CHASE, amp=0.06, step=0.25)
    daf_beat(m, CHASE, FALL + 1.2, beat=0.22, amp=0.04, seed=61)
    santur(m, [(7, 0), (5, 0.2), (4, 0.4), (2, 0.6), (1, 0.8), (0, 1.0)], DROP_T - 0.1, amp=0.07, step=0.22, octave=1)
    place(m, drone(36.71, 9.4, amp=0.03, a=1.0, r=1.0), FALL + 1.4)
    place(m, pad([esfahan(0, -1), esfahan(1, -1), esfahan(5, -1)], 5.6, amp=0.02, a=1.0, r=1.0, bright=3), WORRY)
    ney_e(m, [(4, 0, 0.8), (5, 0.8, 0.6), (4, 1.4, 1.2)], CAREFUL + 0.3, amp=0.035, step=0.8)
    place(m, pad([esfahan(0), esfahan(4), esfahan(0, 1)], 3.0, amp=0.028, a=0.5, r=1.2, bright=4), DOWN)
    place(m, drum(dur=1.0, f0=58, amp=0.2, noise=0.2), DOWN + 0.1)
    for k, t in enumerate(np.arange(DOWN + 1.8, BOTTOM, 0.7)):
        place(m, pluck_fast(esfahan(4 - k % 5, -1), 1.0, amp=0.04), t)
    # S7 115.8-134.4: the bottom: a hollow drone, drips; a mystery shimmer at the door; silence before the voice; a big sting; the end
    place(m, drone(32.7, 10.0, amp=0.04, a=1.5, r=1.5), BOTTOM)
    place(m, pad([esfahan(0, -1), esfahan(1, -1), esfahan(5, -1)], 8.0, amp=0.02, a=2.0, r=1.5, bright=3), BOTTOM)
    shimmer(m, DOOR + 0.2, 2.6, amp=0.008, seed=71, base=900.0)
    santur(m, BTHEME[:3], DOOR + 1.4, amp=0.025, octave=0, step=0.5)
    place(m, drum(dur=2.4, f0=40, amp=0.5, noise=0.35), VOICE + 0.55)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.0, amp=0.05, a=0.05, r=1.5, bright=3), VOICE + 0.55)
    place(m, drum(dur=2.6, f0=46, amp=0.45, noise=0.25), END_CARD)
    santur(m, MTHEME, END_CARD + 0.4, amp=0.08, step=0.55)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(0)], 5.0, amp=0.035, a=0.4, r=1.8, bright=4), END_CARD)


def sfx(s):
    # S1: the storeroom at night: crickets far off, a sparkle, the cow's breath
    crickets(s, 0.0, 6.3, amp=0.005, seed=201)
    place(s, twinkle(0.02), 0.3)
    place(s, noise_bed(6.4, amp=0.006, lo=150, hi=900, lfo=0.3, seed=202), 0.0)
    place(s, rustle(0.02, 0.6, seed=203), GIRLR + 1.2)
    # S2-S3: morning in the yard: pigeons, birds, the broom, the loom, bangles, a bowl
    for k, t in enumerate((6.8, 9.4, 13.2, 24.4)):
        place(s, coo(0.03, seed=210 + k), t, pan=0.5 - 0.3 * k)
    for k, t in enumerate((7.4, 7.6, 10.2, 16.8, 22.8, 31.4, 40.4)):
        place(s, chirp(3000 + 250 * (k % 3), amp=0.016), t, pan=0.3 - 0.12 * k)
    place(s, noise_bed(S["s4"] - S["s2"], amp=0.006, lo=300, hi=2000, lfo=0.2, seed=211), S["s2"])
    for t in np.arange(S["s2"] + 0.3, CARPET, 0.95):          # the broom: swish… swish…
        place(s, rustle(0.03, 0.45, seed=int(t * 10)), t, pan=-0.1)
    place(s, moo(0.035, seed=212, dur=1.4), SWEEP + 2.4, pan=-0.4)
    for k, t in enumerate((CARPET + 0.3, CARPET + 1.5, MB_SHARP + 0.2, COTTON + 0.4, NOSUP + 0.3)):
        place(s, jingle(0.022, seed=213 + k), t, pan=0.25)
    place(s, bell(1400, 0.4, 0.01), CARPET + 0.9)
    place(s, bell(1700, 0.4, 0.009), CARPET + 2.1)
    for t in np.arange(SORRY + 0.2, FATHER_T, 0.85):
        place(s, rustle(0.032, 0.45, seed=int(t * 10)), t, pan=-0.05)
    loom_beat(s, FATHER_T + 0.1, FATHER_T + 0.9, every=0.7, amp=0.05, seed=214, pan=0.0)
    loom_beat(s, FATHER_T + 3.0, COTTON - 0.1, every=0.9, amp=0.045, seed=215, pan=0.0)
    place(s, laugh(1.4, amp=0.03, seed=216, voices=1), GIGGLE + 1.5, pan=0.2)
    # S4: the meadow: the stream, birds, the cow's slow steps, the spindle's whirr, the snap, sobs, the magic, evening crickets
    place(s, river(SUNSET - WALK, amp=0.018, seed=220), WALK)
    for k, t in enumerate((WALK + 0.5, WALK + 2.6, SPIN + 1.0, COW_TALK + 2.2, MAGIC + 1.0, TAKE + 2.0)):
        place(s, chirp(3200 - 150 * (k % 3), amp=0.014), t, pan=-0.3 + 0.15 * k)
    steps(s, WALK + 0.2, SPIN - 0.4, step=0.5, amp=0.025, seed=221, pan=0.1)
    steps(s, WALK + 0.4, SPIN - 0.4, step=0.62, amp=0.03, seed=222, pan=0.35)
    place(s, whirr(BREAK_T - SPIN - 0.1, amp=0.02, rate=1.6, seed=223), SPIN + 0.1)
    place(s, pluck_fast(1900, 0.25, amp=0.04), BREAK_T)
    sob(s, BREAK_T + 0.9, amp=0.025, seed=224, n=2)
    sob(s, SPIN + 5.6, amp=0.03, seed=225, n=3)
    place(s, moo(0.03, seed=226, dur=1.2), COW_TALK + 0.1, pan=0.3)
    place(s, rustle(0.03, 0.5, seed=227), MAGIC + 0.3)
    for k in range(4):
        place(s, gulp(0.02, seed=228 + k), MAGIC + 1.3 + 0.35 * k, pan=0.2)
    place(s, twinkle(0.03), THREAD_T)
    place(s, twinkle(0.025), THREAD_T + 1.6)
    place(s, whirr(4.0, amp=0.018, rate=1.8, seed=232), THREAD_T + 0.8)
    crickets(s, SUNSET + 0.5, HOME, amp=0.006, seed=233)
    place(s, moo(0.04, seed=234, dur=1.8), SUNSET + 3.4, pan=0.2)
    # S5: dusk in the yard: steps, the basket set down, bangles, crickets, a soft moo when Molla Baji glares
    crickets(s, HOME, WIND, amp=0.007, seed=240)
    steps(s, HOME + 0.2, HOME + 2.6, step=0.42, amp=0.025, seed=241, pan=-0.3)
    place(s, knock(0.04), HOME + 2.8, pan=-0.1)
    for k, t in enumerate((SILK + 0.2, WHO + 0.1, TWICE + 0.3, SEE + 0.4)):
        place(s, jingle(0.02, seed=242 + k), t, pan=0.2)
    heartbeat(s, SEE + 0.4, SEE + 3.0, bpm=68, amp=0.05)
    place(s, moo(0.03, seed=246, dur=1.2), SEE + 3.2, pan=-0.3)
    # S6: the wind: gusts, a whoosh as the cotton flies, running steps, the drop into the well (a far soft thump), the rope
    place(s, noise_bed(DOWN + 5.4 - WIND, amp=0.03, lo=200, hi=1800, lfo=0.35, seed=250), WIND)
    for k, t in enumerate((WIND + 0.4, GUST_T - 0.3, CHASE + 0.8, FALL + 0.3, WORRY + 0.6, CAREFUL + 1.2, DOWN + 0.6)):
        place(s, gust(1.6, amp=0.05 + 0.02 * (t == GUST_T - 0.3), seed=251 + k), t, pan=0.3 - 0.1 * k)
    place(s, whoosh(1.2, amp=0.06, seed=258), GUST_T)
    steps(s, CHASE + 0.1, FALL + 1.6, step=0.2, amp=0.045, seed=259, pan=0.1)
    place(s, rustle(0.03, 0.4, seed=260), DROP_T - 0.4)
    place(s, rv(thud(0.05, f0=90, seed=261), secs=1.6, wet=0.6, seed=262), DROP_T + 1.1)
    place(s, moo(0.05, seed=263, dur=1.6), CAREFUL - 0.4, pan=0.3)
    place(s, rustle(0.03, 0.6, seed=264), DOWN + 1.6)
    place(s, creak(1.4, amp=0.05, seed=265), DOWN + 2.4)
    place(s, creak(1.2, amp=0.04, seed=266), DOWN + 3.8)
    # S7: the bottom: drips, her landing, the rope, the door's glow, knocks, the voice: a rumble, the door rattles, dust
    for k, t in enumerate((BOTTOM + 0.6, BOTTOM + 2.9, DOOR + 0.5, DOOR + 2.4, KNOCK_T + 1.6)):
        place(s, rv(bell(1600 + 300 * (k % 3), 0.15, 0.012), secs=1.2, wet=0.5, seed=270 + k), t, pan=-0.3 + 0.15 * k)
    place(s, noise_bed(TOTAL - BOTTOM, amp=0.006, lo=100, hi=600, lfo=0.2, seed=276), BOTTOM)
    place(s, creak(1.0, amp=0.03, seed=277), BOTTOM + 0.3)
    place(s, thud(0.08, f0=110, seed=278), LAND_T)
    place(s, rustle(0.025, 0.5, seed=279), LAND_T + 0.1)
    steps(s, DOOR + 0.1, DOOR + 1.0, step=0.45, amp=0.02, seed=280)
    for k, t in enumerate((KNOCK_T + 0.6, KNOCK_T + 1.0, KNOCK_T + 1.4)):
        place(s, rv(knock(0.1), secs=1.0, wet=0.4, seed=281 + k), t)
    place(s, rv(boom_step(0.08, seed=285), secs=1.4, wet=0.5, seed=286), VOICE + 0.1)
    place(s, roar(1.6, amp=0.03, seed=287), VOICE + 0.5)
    for k in range(6):
        place(s, knock(0.03), VOICE + 0.6 + 0.09 * k + 0.02 * (k % 2), pan=0.1)
    place(s, scrape(0.8, amp=0.03, seed=288), VOICE + 1.2)


LINES = [("p2s1a", 0.7),
         ("p2s3a", 11.3), ("p2s3b", 15.7), ("p2s3c", 19.0), ("p2s3d", 21.7), ("p2s3e", 23.7), ("p2s3f", 26.8), ("p2s3g", 30.55),
         ("p2s3h", 34.85), ("p2s3i", 37.0), ("p2s3j", 40.15),
         ("p2s4a", 43.5), ("p2s4b", 52.2), ("p2s4c", 56.1), ("p2s4d", 59.4), ("p2s4e", 64.6), ("p2s4f", 68.4), ("p2s4g", 72.0),
         ("p2s5a", 80.2), ("p2s5b", 82.7), ("p2s5c", 84.1), ("p2s5d", 86.6), ("p2s5e", 90.2),
         ("p2s6a", 94.5), ("p2s6b", 98.4), ("p2s6c", 102.8), ("p2s6d", 105.0), ("p2s6e", 107.2), ("p2s6f", 110.6),
         ("p2s7a", 116.2), ("p2s7b", 121.6), ("p2s7c", 126.4)]
if __name__ == "__main__":
    build(2, TOTAL, music, sfx, LINES, f'{AUDIO}/part02.wav')
    print('done')
