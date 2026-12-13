"""Part 4 · The Stepsister — timing, music and sound.
Scene starts: s1 0 (hook: the yard at dusk: the stepsister (16), proud, pulls back her scarf: "Mother, look! Do I shine like the moon?";
a donkey's tail flops down from her forehead; she squints up at it; a bray), s2 5.8 (title: the old well in the meadow, a rope hanging
into it), s3 10.4 (the yard at night, where part 3 ended: the girl, honest: "An old div gave it to me… at the bottom of the well.";
Molla Baji's greedy whisper: "A div… who gives moons?"; she calls to the house door: "Daughter! Tomorrow, you are going down that well.";
the stepsister: "Me? Down a dirty old well?"; "Do you want a moon on your forehead, or not?" "A moon? …Yes!"), s4 28.2 (the next
morning: she climbs down the well (narration); at the bottom: "Ugh! It's dark and dirty down here!"; she pounds on the little door: "Hey! Old
div! Open this door!"; the div stoops out: "Who is banging on my door?!"; "Me! Now give me a moon!"), s5 45.2 (the div's clean house:
"Hmph. This is my house. Knock it down! Break everything!"; "Fine!"; the wreck (narration: "And she did. She broke the pots, the jars…
everything."), the water jug on the fire; the dark house: "Now, look in my hair. Is it full of lice?"; "Ew! Yes! It's full of lice!
Disgusting!"; the div's eyes narrow: the rules; "Yeah, yeah."), s6 73.0 (the shaft: the golden water: "Gold water! She wants to keep it
for herself!"; narration: "She didn't listen… and washed her face in the yellow water."; a splash, a puff of golden smoke), s7 82.8 (home
at dusk: "My daughter! Show me your moon!"; the stepsister pulls back her scarf: "Mother, look! Do I shine like the moon?"; the tail flops
out; "Aaah! A donkey's tail!"; "A WHAT?!"; a bray, a wail), s8 94.0 (the plot: night, Molla Baji with a lamp glares at the cow: "That
yellow cow… she is the one who helps that girl."; in bed, a cloth on her brow, the father beside her: "Oh… I'm so sick… Only the yellow
cow's meat can cure me."; the father: "The cow? …If it will make you well… all right."; the girl at the door hears it), s9 108.2 (the
cow's goodbye at night: "Mother! They want to take you away!"; the cow: "Don't be sad, my moon. Don't eat my meat." "Keep my bones in a jar,
and bury them under the tree."; the girl nods through tears; dawn: the father leads the cow away (narration: "In the morning, the yellow
cow was taken away… and the girl did as her mother said."); the girl buries a little jar under the pomegranate tree), s10 126.6 (the king's
festival: drums beyond the walls (narration); Molla Baji and her daughter in their best clothes pour a sack of rice and a sack of lentils
together: "Sort the rice from the lentils before we come back!" "Every grain! Ha!"; the door slams; the girl alone by the heap: "Before
night? It's impossible…"), end card 141.4 (NEXT PART · The Shoe), end 146.4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from msfx import *

TOTAL = 146.4
S = {"s1": 0.0, "s2": 5.8, "s3": 10.4, "s4": 28.2, "s5": 45.2, "s6": 73.0, "s7": 82.8, "s8": 94.0, "s9": 108.2, "s10": 126.6}
END_CARD = 141.4
# s1 the hook
H_PULL = 0.4                   # she pulls back her scarf (0.4-1.0), proud
FLOP1 = 2.5                    # the tail flops down (boing)
CROSS1 = 3.1                   # she squints up at it
BRAY1 = 3.5
# s3 the truth, the plan
TRUTH = 10.4                   # the girl close, the moon blazing: "An old div gave it to me…"
GREED = 14.3                   # Molla Baji close: "A div… who gives moons?"
CALL = 16.9                    # Molla Baji turns to the house door: "Daughter! Tomorrow, you are going down that well."
SIS = 20.3                     # the stepsister close in the doorway: "Me? Down a dirty old well?"
DEAL = 22.9                    # the two of them: "Do you want a moon on your forehead, or not?" "A moon? …Yes!"
GRIN_T = 26.8                  #   her greedy grin, a clap
# s4 the well
DOWN = 28.2                    # the well by day: she climbs down the rope (narration)
BOTTOM = 33.0                  # the bottom of the well: she drops off the rope
LAND_T = 33.3
KICK = 35.9                    # she stomps to the little door and pounds on it with her fists
KICK_TS = (36.3, 36.7, 38.9)
OPEN = 39.2                    # the door creaks open; the div stoops out, frowning
CREAK_T = 39.3
OUT_T = 39.9
ME = 42.3                      # the stepsister close, hands on her hips: "Me! Now give me a moon!"
# s5 the div's house
KNOCK = 45.2                   # the clean house: "Hmph. This is my house. Knock it down! Break everything!"
FINE = 49.8                    # the stepsister close: "Fine!" — she rolls up her sleeves
WRECK = 51.0                   # the wreck: the pots off the shelves, the stool kicked, the jug on the fire (narration)
CRASH_TS = (51.6, 52.3, 52.9, 53.6, 54.3)
DOUSE_T = 55.0                 #   the water jug thrown on the fire: a hiss, smoke, dark
HAIR = 56.2                    # the dark house: the div on her stool: "Now, look in my hair. Is it full of lice?"
EW = 59.9                      # the stepsister close, holding her nose: "Ew! Yes! It's full of lice! Disgusting!"
RULES = 63.0                   # the div close, her eyes narrow: "Hmph. On your way up…" "Then a white water…"
YEAH = 71.0                    # the stepsister rolls her eyes: "Yeah, yeah." and stomps out
# s6 the shaft
CLIMB = 73.0
BURST_T = 73.8                 # the golden water bursts from the wall
GOLD = 75.0                    #   "Gold water! She wants to keep it for herself!"
WASH = 77.6                    # narration: "She didn't listen… and washed her face in the yellow water."
SPLASH_T = 79.6
POOF_T = 80.6                  # a puff of golden smoke: the tail
# s7 home: the tail
HOME = 82.8                    # the yard at dusk: Molla Baji: "My daughter! Show me your moon!"
REVEAL = 85.5                  # the stepsister close: "Mother, look! Do I shine like the moon?"
PULL2 = 86.0                   #   the scarf pulled back (86.0-86.6)
FLOP2 = 87.8                   #   the tail flops out
SCREAM = 88.4                  # Molla Baji close: "Aaah! A donkey's tail!"
WHAT = 90.4                    # the stepsister cross-eyed at it: "A WHAT?!"
BRAY2 = 91.4
WAIL_T = 92.3
# s8 the plot
PLOT = 94.0                    # night: Molla Baji with a lamp glares at the cow: "That yellow cow…"
BED = 99.1                     # in bed, a cloth on her brow: "Oh… I'm so sick… Only the yellow cow's meat can cure me."
FATHER_T = 103.3               # the father: "The cow? …If it will make you well… all right."
OVERHEAR = 106.6               # the girl at the door: she heard; a gasp
# s9 the goodbye
HUG = 108.2                    # night: the girl hugs the cow: "Mother! They want to take you away!"
COWTALK = 111.5                # the cow close: "Don't be sad, my moon. Don't eat my meat." "Keep my bones in a jar…"
NOD = 118.7                    # the girl nods through her tears
DAWN = 120.2                   # dawn: the father leads the cow away (narration)
JAR = 123.0                    # the girl buries a little jar under the pomegranate tree
# s10 the festival
FEST = 126.6                   # the yard in the morning, drums beyond the walls (narration); mother and daughter in their best clothes
POUR = 132.4                   # Molla Baji pours a sack of rice on a cloth: "Sort the rice from the lentils before we come back!"
RICE_T = 132.6
LENTILS_T = 135.0              #   the stepsister pours the lentils on top: "Every grain! Ha!"
ALONE = 137.2                  # the door slams; the girl alone by the heap: "Before night? It's impossible…"
SLAM_T = 137.4


def rv(sig, secs=1.2, wet=0.5, seed=0):
    """a mono sound with a hollow echo (the well)"""
    return reverb(stereo(sig) if sig.ndim == 1 else sig, secs=secs, wet=wet, seed=seed)


def gurgle(dur, amp=0.05, seed=0):
    """water bursting from a crack and pouring down a stone wall: a rushing bed with bubbling"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 300, 3200)
    bub = np.zeros(n, np.float32)
    for k in range(int(dur * 14)):
        i = int(r.uniform(0, dur - 0.1) * SR); f = r.uniform(300, 900); m = int(0.06 * SR)
        tt = np.arange(m) / SR
        bub[i:i + m] += (np.sin(2 * np.pi * f * (1 + 2.5 * tt / 0.06) * tt) * np.exp(-tt * 50)).astype(np.float32)[:n - i]
    e = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.4)
    return ((x * 0.6 + bub * 0.5) * e * amp).astype(np.float32)


def tar_e(m, notes, t0, amp=0.18, pan=0.15, step=0.5, octave=1, dur=1.4, low=False):
    """the tar in Bayat-e Esfahan: (degree, beat); low=True doubles the first note an octave down"""
    for k, (deg, dt) in enumerate(notes):
        place(m, pluck_fast(esfahan(deg, octave), dur, amp=amp), t0 + dt * step, pan=pan)
        if low and k == 0:
            place(m, pluck_fast(esfahan(deg, octave - 1), dur, amp=amp * 0.6), t0 + dt * step, pan=-pan)


def bray(amp=0.05, seed=0, n=2):
    """a donkey's "hee-haw": a raspy high whine drawn in, then a low honk pushed out, twice"""
    r = np.random.default_rng(seed)
    segs = []
    for k in range(n):
        for hi in (True, False):
            dur = 0.34 if hi else 0.42
            m = int(dur * SR); t = np.arange(m) / SR
            f0 = (880 if hi else 300) * (1 + (0.12 if hi else -0.1) * t / dur) * (1 - 0.05 * k)
            ph = 2 * np.pi * np.cumsum(f0) / SR
            tone = sum(np.sin(ph * h) / h ** (0.8 if hi else 0.6) for h in range(1, 9))
            rasp = 1 + 0.6 * np.sign(np.sin(2 * np.pi * (38 if hi else 26) * t))
            nz = bandpass(r.standard_normal(m).astype(np.float32), 500, 3500) * (0.5 if hi else 0.35)
            e = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06)
            segs.append(((tone * 0.25 * rasp + nz) * e).astype(np.float32))
            segs.append(np.zeros(int(0.03 * SR), np.float32))
    x = np.concatenate(segs)
    return (lowpass(x, 4200) * amp).astype(np.float32)


def boing(amp=0.05, f0=170.0, dur=0.9):
    """a cartoon spring: a wobbling tone that rises and fades"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.9 * t / dur) * (1 + 0.25 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 3))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return (s * np.exp(-t * 3.2) * np.minimum(1, t / 0.01) * amp).astype(np.float32)


def smash(amp=0.06, seed=0):
    """a clay pot breaking on a stone floor: a crack of noise, shards clinking, a dull thud"""
    r = np.random.default_rng(seed)
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = highpass(r.standard_normal(n).astype(np.float32), 1800) * np.exp(-t * 18) * 0.9
    x += lowpass(r.standard_normal(n).astype(np.float32), 300) * np.exp(-t * 22) * 1.2
    for k in range(9):
        i = int(r.uniform(0.02, 0.5) * SR); m = int(0.12 * SR); tt = np.arange(m) / SR
        f = r.uniform(1400, 3600)
        x[i:i + m] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 45) * r.uniform(0.2, 0.5)).astype(np.float32)[:n - i]
    return (x * amp).astype(np.float32)


def poof(amp=0.05, seed=0):
    """a magic puff of smoke: a soft burst of air with a sparkle in it"""
    r = np.random.default_rng(seed)
    n = int(1.0 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 300, 2500) * np.minimum(1, t / 0.02) * np.exp(-t * 4.5)
    for k in range(6):
        i = int((0.05 + 0.08 * k) * SR); m = int(0.25 * SR); tt = np.arange(m) / SR
        x[i:i + m] += (np.sin(2 * np.pi * (2400 + 300 * k) * tt) * np.exp(-tt * 14) * 0.25).astype(np.float32)[:n - i]
    return (x * amp).astype(np.float32)


def grains(dur, amp=0.03, seed=0):
    """dry rice and lentils pouring out of a sack onto a cloth: a dense rattle of tiny clicks"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for k in range(int(dur * 900)):
        i = int(r.uniform(0, dur - 0.01) * SR); m = int(0.004 * SR)
        x[i:i + m] += r.uniform(-1, 1) * np.exp(-np.arange(m) / SR * 900).astype(np.float32)[:n - i]
    x = highpass(x, 1500) + bandpass(r.standard_normal(n).astype(np.float32), 2000, 6000) * 0.15
    e = np.minimum(1, t / 0.2) * np.minimum(1, (dur - t) / 0.4)
    return (x * e * amp).astype(np.float32)


def wah(m, t0, amp=0.05, octave=0):
    """the comic "wah-wah-waaah" of a plan gone wrong, on the tar"""
    for k, (deg, dt, d) in enumerate([(2, 0.0, 0.5), (1, 0.45, 0.5), (0, 0.9, 0.5), (-1, 1.35, 1.4)]):
        place(m, pluck_fast(esfahan(deg, octave) * (0.985 if k == 3 else 1.0), d + 0.8, amp=amp), t0 + dt, pan=0.1)


def music(m):
    # S1 0-5.8: the hook: a proud little santur flourish; the flop (boing); the squint; the bray and a comic wah
    santur(m, [(4, 0), (5, 0.5), (7, 1.0), (9, 1.5)], H_PULL + 0.1, amp=0.07, step=0.4)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 2.4, amp=0.03, a=0.2, r=0.8, bright=5), 0.0)
    place(m, tombak_hit(0.1, low=True, seed=401), FLOP1)
    wah(m, BRAY1 + 0.9, amp=0.05)
    # S2 5.8-10.4: the title: the lullaby on the santur over a soft pad, a drum
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.6, amp=0.03, a=0.6, r=1.4, bright=4), S["s2"])
    santur(m, MTHEME, S["s2"] + 0.3, amp=0.1, step=0.8)
    place(m, drum(dur=1.6, f0=60, amp=0.22, noise=0.12), S["s2"] + 0.2)
    # S3 10.4-28.2: night: the moon (a high shimmer pad); Molla Baji's greed (her sly figure, low); the call; the deal (the sly figure
    # brighter); the daughter's "Yes!" (a bright pluck and a tombak)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 3.8, amp=0.03, a=0.5, r=1.2, bright=5), TRUTH)
    shimmer(m, TRUTH + 0.2, 3.0, amp=0.01, seed=402, base=1320.0)
    place(m, drone(36.71, 6.0, amp=0.02, a=0.8, r=1.0), GREED)
    santur(m, BTHEME, GREED + 0.4, amp=0.05, octave=0, step=0.5)
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(5, -1)], 5.6, amp=0.025, a=1.0, r=1.0, bright=3), CALL)
    tar_e(m, [(0, 0), (2, 0.5), (1, 1.0), (0, 1.5)], CALL + 0.3, amp=0.05, step=0.5, octave=0, low=True)
    santur(m, BTHEME, DEAL + 0.2, amp=0.06, octave=1, step=0.45)
    place(m, pluck_fast(esfahan(7, 1), 1.2, amp=0.07), DEAL + 2.75)
    place(m, tombak_hit(0.1, low=False, seed=403), DEAL + 2.75)
    tar_e(m, [(4, 0), (5, 0.25), (7, 0.5), (5, 0.75), (7, 1.0)], GRIN_T, amp=0.05, step=0.4, octave=0)
    # S4 28.2-45.2: morning at the well: a grumpy little walking figure (tar, tombak) as she climbs down; the bottom: a hollow drone; the
    # kicks; suspense as the door opens; the div's low figure; the stepsister's bossy answer
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.6, amp=0.025, a=0.6, r=1.0, bright=5), DOWN)
    tar_e(m, [(0, 0), (-1, 1), (0, 2), (2, 3), (0, 4), (-1, 5), (-2, 6)], DOWN + 0.4, amp=0.045, step=0.5, octave=0)
    for t in (DOWN + 0.4, DOWN + 1.4, DOWN + 2.4, DOWN + 3.4):
        place(m, tombak_hit(0.06, low=True, seed=int(t * 10)), t)
    place(m, drone(32.7, OPEN - BOTTOM + 1.0, amp=0.025, a=0.8, r=1.2), BOTTOM)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 3.0, amp=0.02, a=0.8, r=1.0, bright=3), BOTTOM + 0.3)
    for k, t in enumerate(np.arange(OPEN, OUT_T + 1.2, 0.5)):
        place(m, drum(dur=0.6, f0=48, amp=0.06 + 0.012 * k, noise=0.06), t)
    place(m, drum(dur=2.0, f0=40, amp=0.4, noise=0.3), OUT_T + 0.1)
    tar_e(m, [(0, 0), (-1, 0.35), (-2, 0.7), (-3, 1.05)], OUT_T + 0.5, amp=0.06, step=0.5, octave=0, low=True)
    tar_e(m, [(4, 0), (2, 0.3), (4, 0.6)], ME + 0.2, amp=0.045, step=0.4, octave=0)
    # S5 45.2-73.0: the house: the div's command (low tar, tombak); "Fine!" (a sly pluck); the wreck: a wild daf and tombak, crashing
    # tar; the dark house: a low pad; "Ew!" (a sour sting); the rules: yellow a low warning, white a high bell; the eye roll
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.4, amp=0.025, a=0.8, r=1.0, bright=4), KNOCK)
    tar_e(m, [(0, 0), (-1, 0.5), (-3, 1.0), (-2, 1.5), (0, 2.2)], KNOCK + 1.6, amp=0.07, step=0.5, octave=0, low=True)
    for t in (KNOCK + 1.6, KNOCK + 2.6, KNOCK + 3.6):
        place(m, tombak_hit(0.1, low=True, seed=int(t * 10)), t)
    place(m, pluck_fast(esfahan(5, 0), 1.0, amp=0.06), FINE + 0.25)
    place(m, pluck_fast(esfahan(6, 0), 1.0, amp=0.05), FINE + 0.55)
    daf_beat(m, WRECK, DOUSE_T, beat=0.3, amp=0.08, seed=405)
    tar_e(m, [(0, 0), (1, 0.5), (0, 1), (-1, 1.5), (0, 2), (2, 2.5), (1, 3), (0, 3.5)], WRECK + 0.1, amp=0.06, step=0.45, octave=0)
    place(m, drum(dur=1.4, f0=44, amp=0.3, noise=0.3), DOUSE_T)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.6, amp=0.025, a=0.4, r=1.0, bright=3), DOUSE_T + 0.2)
    place(m, drone(36.71, YEAH - HAIR, amp=0.018, a=1.0, r=1.0), HAIR)
    tar_e(m, [(0, 0), (-1, 0.5), (0, 1.0)], HAIR + 0.3, amp=0.04, step=0.6, octave=0, low=True)
    place(m, pluck_fast(esfahan(6, 0) * 1.03, 1.0, amp=0.06), EW + 0.15)
    place(m, pluck_fast(esfahan(1, 0), 1.0, amp=0.05), EW + 0.35)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 3.0, amp=0.025, a=0.4, r=1.0, bright=3), RULES)
    tar_e(m, [(1, 0), (0, 0.4)], RULES + 2.8, amp=0.05, step=0.4, octave=0, low=True)
    place(m, bell(esfahan(4, 2), 2.2, 0.03), RULES + 5.3)
    place(m, bell(esfahan(0, 2), 2.2, 0.025), RULES + 5.7)
    tar_e(m, [(2, 0), (1, 0.3), (0, 0.6)], YEAH + 0.3, amp=0.045, step=0.35, octave=0)
    daf_beat(m, YEAH + 0.6, S["s6"] - 0.2, beat=0.3, amp=0.03, seed=406)
    # S6 73.0-82.8: the shaft: tension; the gold glitter (sour bells); greed (a sly figure); the splash; the puff: a comic low fall
    place(m, drone(32.7, 5.0, amp=0.03, a=0.6, r=0.8), CLIMB)
    for k, t in enumerate(np.arange(CLIMB + 0.2, BURST_T, 0.4)):
        place(m, pluck_fast(esfahan(4 - k % 3, -1), 0.9, amp=0.04), t)
    for k in range(6):
        place(m, bell(esfahan(5 + (k % 3), 1) * 1.01, 1.2, 0.015), BURST_T + 0.3 + 0.45 * k)
    santur(m, BTHEME, GOLD + 0.2, amp=0.05, octave=1, step=0.4)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 3.0, amp=0.03, a=0.4, r=1.0, bright=3), WASH)
    place(m, drum(dur=1.2, f0=50, amp=0.25, noise=0.2), POOF_T)
    wah(m, POOF_T + 0.4, amp=0.05, octave=-1)
    # S7 82.8-94.0: home at dusk: Molla Baji's sly theme, eager; the reveal: a proud flourish; the flop; the scream (a sting); the bray,
    # the wah, the wail
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.6, amp=0.025, a=0.6, r=1.0, bright=5), HOME)
    santur(m, BTHEME, HOME + 0.3, amp=0.05, octave=1, step=0.4)
    santur(m, [(4, 0), (5, 0.5), (7, 1.0), (9, 1.5)], REVEAL + 0.2, amp=0.07, step=0.4)
    place(m, tombak_hit(0.1, low=True, seed=407), FLOP2)
    place(m, drum(dur=1.2, f0=52, amp=0.3, noise=0.3), SCREAM + 0.1)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.0, amp=0.035, a=0.05, r=1.0, bright=4), SCREAM + 0.1)
    wah(m, BRAY2 + 1.0, amp=0.055)
    # S8 94.0-108.2: the plot: Molla Baji's sly figure low and dark; the sickbed: a mock-sad figure; the father: a sad ney; the girl
    # overhears: a held chord, the heartbeat
    place(m, drone(36.71, 4.8, amp=0.025, a=0.8, r=1.0), PLOT)
    santur(m, BTHEME, PLOT + 0.6, amp=0.045, octave=0, step=0.6)
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(5, -1)], 4.4, amp=0.025, a=1.0, r=1.0, bright=3), BED)
    tar_e(m, [(2, 0), (1, 1), (0, 2), (-1, 3)], BED + 0.5, amp=0.035, step=0.7, octave=0)
    ney_e(m, [(2, 0, 0.8), (1, 0.8, 0.6), (0, 1.4, 1.4)], FATHER_T + 0.4, amp=0.03, step=0.8)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.0, amp=0.03, a=0.1, r=1.0, bright=3), OVERHEAR + 0.2)
    # S9 108.2-126.6: the goodbye: the lullaby on the ney, slow and tender; the cow's words over a warm pad; dawn: a lone santur; the jar:
    # soft bells; the lullaby fades
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 3.4, amp=0.025, a=0.6, r=1.0, bright=4), HUG)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 7.4, amp=0.03, a=1.2, r=1.6, bright=5), COWTALK)
    ney_e(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 0.8), (3, 2.6, 0.6), (4, 3.2, 1.4), (2, 4.8, 1.0), (0, 5.8, 1.6)], COWTALK + 0.3, amp=0.035, step=0.95)
    santur(m, [(4, 0), (3, 1), (2, 2), (0, 3)], NOD + 0.2, amp=0.045, step=0.45)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 6.4, amp=0.025, a=1.0, r=2.0, bright=4), DAWN)
    santur(m, MTHEME, DAWN + 0.4, amp=0.07, step=0.7)
    place(m, bell(esfahan(0, 2), 2.4, 0.02), JAR + 1.8)
    place(m, bell(esfahan(4, 2), 2.4, 0.018), JAR + 2.3)
    # S10 126.6-146.4: the festival: daf and drums from beyond the walls, a bright ney tune, a crowd; the command: the sly figure sharp; the
    # slam: a drum; the girl alone: the lullaby, slow; the end card: drum and the lullaby
    daf_beat(m, FEST, ALONE, beat=0.25, amp=0.05, seed=410)
    for t in np.arange(FEST, ALONE, 1.0):
        place(m, drum(dur=0.6, f0=62, amp=0.08, noise=0.15), t, pan=-0.3)
    ney_e(m, [(0, 0, 0.4), (2, 0.5, 0.4), (4, 1.0, 0.4), (5, 1.5, 0.4), (4, 2.0, 0.6), (2, 2.75, 0.4), (4, 3.25, 0.4), (0, 3.75, 0.8),
              (2, 5.0, 0.4), (4, 5.5, 0.4), (7, 6.0, 0.6), (5, 6.75, 0.4), (4, 7.25, 0.8)], FEST + 0.3, amp=0.03, step=0.6)
    santur(m, BTHEME, POUR + 0.3, amp=0.05, octave=1, step=0.4)
    place(m, pluck_fast(esfahan(7, 1), 1.0, amp=0.05), LENTILS_T + 0.5)
    place(m, drum(dur=1.4, f0=46, amp=0.35, noise=0.3), SLAM_T)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.6, amp=0.03, a=0.8, r=1.4, bright=4), ALONE + 0.4)
    santur(m, MTHEME[:5], ALONE + 0.8, amp=0.05, step=0.7)
    place(m, drum(dur=2.6, f0=46, amp=0.45, noise=0.25), END_CARD)
    santur(m, MTHEME, END_CARD + 0.4, amp=0.08, step=0.55)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(0)], 5.0, amp=0.035, a=0.4, r=1.8, bright=4), END_CARD)


def sfx(s):
    # S1: evening birds, the scarf, the flop, the bray
    place(s, noise_bed(5.8, amp=0.008, lo=200, hi=1200, lfo=0.2, seed=420), 0.0)
    place(s, rustle(0.03, 0.5, seed=421), H_PULL)
    place(s, jingle(0.015, seed=422, n=4), H_PULL + 0.1)
    place(s, boing(0.08), FLOP1)
    place(s, bray(0.1, seed=423), BRAY1)
    # S2: the meadow: birds, a soft wind, the rope creaks
    place(s, noise_bed(4.6, amp=0.01, lo=300, hi=2500, lfo=0.3, seed=424), S["s2"])
    for k, t in enumerate((S["s2"] + 0.6, S["s2"] + 1.4, S["s2"] + 2.9, S["s2"] + 3.7)):
        place(s, chirp(2900 + 250 * (k % 3), amp=0.03), t, pan=0.4 - 0.2 * k)
    place(s, creak(1.0, amp=0.02, seed=425), S["s2"] + 2.0)
    # S3: the yard at night: crickets; Molla Baji's bangles; the house door; the clap
    crickets(s, S["s3"], S["s4"], amp=0.006, seed=426)
    place(s, jingle(0.02, seed=427), GREED + 0.2, pan=0.2)
    place(s, jingle(0.02, seed=428), CALL + 0.2, pan=0.2)
    place(s, creak(0.8, amp=0.03, seed=429), CALL + 1.6, pan=0.3)
    steps(s, SIS - 0.6, SIS + 0.4, step=0.35, amp=0.02, seed=430, pan=0.3)
    place(s, jingle(0.02, seed=431), DEAL + 0.3, pan=0.1)
    place(s, clap(0.05, seed=432), GRIN_T + 0.1); place(s, clap(0.045, seed=433), GRIN_T + 0.4)
    # S4: morning by the well: birds, the rope creaking, hands on the rope; the bottom: drips, a thud, the kicks, the door, the div's steps
    place(s, noise_bed(BOTTOM - DOWN, amp=0.01, lo=300, hi=2500, lfo=0.3, seed=434), DOWN)
    for k, t in enumerate((DOWN + 0.5, DOWN + 2.2)):
        place(s, chirp(3000 + 200 * k, amp=0.03), t, pan=0.3)
    for k, t in enumerate(np.arange(DOWN + 0.8, BOTTOM - 0.2, 0.7)):
        place(s, creak(0.5, amp=0.03, seed=435 + k), t)
        place(s, rustle(0.012, 0.3, seed=440 + k), t + 0.2)
    place(s, noise_bed(S["s5"] - BOTTOM, amp=0.006, lo=100, hi=600, lfo=0.2, seed=445), BOTTOM)
    for k, t in enumerate((BOTTOM + 0.9, KICK - 0.4, OPEN + 1.9)):
        place(s, rv(bell(1600 + 300 * (k % 3), 0.15, 0.012), secs=1.2, wet=0.5, seed=446 + k), t, pan=-0.3 + 0.2 * k)
    place(s, rv(thud(0.12, f0=70, seed=449), secs=1.0, wet=0.4, seed=450), LAND_T)
    steps(s, KICK - 0.2, KICK + 0.4, step=0.2, amp=0.025, seed=451)
    for k, t in enumerate(KICK_TS):
        place(s, rv(knock(0.3), secs=1.2, wet=0.45, seed=452 + k), t)
    place(s, rv(creak(1.6, amp=0.06, seed=455), secs=1.2, wet=0.4, seed=456), CREAK_T)
    place(s, rv(boom_step(0.06, seed=457), secs=1.4, wet=0.5, seed=458), OUT_T - 0.3)
    place(s, rv(boom_step(0.05, seed=459), secs=1.4, wet=0.5, seed=460), OUT_T + 0.5)
    place(s, snort(0.04, seed=461), ME + 2.4)
    # S5: the house: the fire; the wreck: crashes and clinks, a stool, the jug of water on the fire (a hiss, smoke); the dark: a drip
    place(s, crackle(DOUSE_T - KNOCK, amp=0.05, seed=462), KNOCK)
    place(s, rustle(0.025, 0.5, seed=463), FINE + 0.6)
    place(s, knock(0.04), FINE + 0.85); place(s, knock(0.035), FINE + 1.0)
    for k, t in enumerate(CRASH_TS):
        place(s, smash(0.06, seed=470 + k), t, pan=0.3 - 0.15 * k)
    place(s, thud(0.12, f0=90, seed=476), CRASH_TS[2] + 0.3, pan=0.2)
    place(s, splash(0.05, seed=477, dur=0.6), DOUSE_T - 0.1)
    place(s, hiss(1.6, amp=0.05, seed=478), DOUSE_T)
    place(s, noise_bed(YEAH + 1.6 - HAIR, amp=0.005, lo=100, hi=600, lfo=0.2, seed=479), HAIR)
    place(s, creak(0.6, amp=0.03, seed=480), HAIR + 0.3)
    for k, t in enumerate((HAIR + 2.0, EW + 2.8, RULES + 6.0)):
        place(s, rv(bell(1500 + 200 * k, 0.12, 0.01), secs=1.0, wet=0.5, seed=481 + k), t, pan=0.3)
    place(s, snort(0.04, seed=485), EW + 0.05)
    place(s, snort(0.04, seed=486), RULES + 0.2)
    place(s, rustle(0.025, 0.5, seed=487), YEAH + 0.5)
    steps(s, YEAH + 0.8, S["s6"] - 0.2, step=0.3, amp=0.025, seed=488)
    place(s, slam(0.12, seed=489), S["s6"] - 0.3)
    # S6: the shaft: the rope; the burst, the gold water; the splash; the puff
    place(s, noise_bed(2.4, amp=0.006, lo=100, hi=600, lfo=0.2, seed=490), CLIMB)
    place(s, creak(1.0, amp=0.04, seed=491), CLIMB + 0.1)
    place(s, rv(boom_step(0.05, seed=492), secs=1.2, wet=0.5, seed=493), BURST_T - 0.4)
    place(s, rv(stereo(gurgle(S["s7"] - BURST_T - 0.2, amp=0.05, seed=494)), secs=1.0, wet=0.35, seed=495), BURST_T)
    for k in range(5):
        place(s, twinkle(0.01), BURST_T + 0.6 + 0.55 * k, pan=0.3)
    place(s, splash(0.05, seed=496, dur=0.5), SPLASH_T)
    place(s, splash(0.045, seed=497, dur=0.5), SPLASH_T + 0.5)
    place(s, poof(0.09, seed=498), POOF_T)
    place(s, boing(0.04, f0=150), POOF_T + 0.5)
    # S7: the yard at dusk: evening birds, steps, bangles; the scarf; the flop; the scream; the bray; the wail
    place(s, noise_bed(S["s8"] - HOME, amp=0.008, lo=200, hi=1200, lfo=0.2, seed=500), HOME)
    steps(s, HOME + 0.2, HOME + 2.4, step=0.4, amp=0.02, seed=501)
    place(s, jingle(0.02, seed=502), HOME + 0.6, pan=0.2)
    place(s, rustle(0.03, 0.5, seed=503), PULL2)
    place(s, boing(0.08, f0=180), FLOP2)
    place(s, jingle(0.03, seed=504, n=6), SCREAM + 0.1, pan=0.2)
    place(s, bray(0.1, seed=505), BRAY2)
    sob(s, WAIL_T, amp=0.06, seed=506, n=4)
    # S8: night: crickets; the lamp; the sickbed (the fire), a moan; the girl's gasp, heartbeat
    crickets(s, PLOT, BED, amp=0.006, seed=507)
    place(s, jingle(0.02, seed=508), PLOT + 0.4, pan=0.2)
    place(s, moo(0.02, seed=509, dur=1.2), PLOT + 3.4, pan=0.4)
    place(s, crackle(OVERHEAR - BED, amp=0.04, seed=510), BED)
    place(s, rustle(0.02, 0.6, seed=511), FATHER_T + 0.2)
    crickets(s, OVERHEAR, S["s9"] + 0.2, amp=0.006, seed=512)
    heartbeat(s, OVERHEAR + 0.2, S["s9"], bpm=88, amp=0.05)
    # S9: night: crickets, the cow; dawn: a rooster, the cow's hooves going, the gate; the jar: earth, a trowel
    crickets(s, HUG, DAWN, amp=0.006, seed=513)
    steps(s, HUG, HUG + 0.6, step=0.18, amp=0.025, seed=514)
    place(s, moo(0.03, seed=515, dur=1.4), HUG + 0.8, pan=0.2)
    sob(s, NOD + 0.1, amp=0.02, seed=516, n=3)
    place(s, rooster(0.03, seed=517), DAWN + 0.2, pan=-0.4)
    steps(s, DAWN + 0.4, JAR, step=0.55, amp=0.02, seed=518, pan=0.2)
    for k, t in enumerate(np.arange(DAWN + 0.5, JAR - 0.2, 0.45)):
        place(s, knock(0.012), t, pan=0.3 - 0.1 * k)
    place(s, moo(0.02, seed=519, dur=1.6), DAWN + 1.5, pan=0.5)
    place(s, creak(0.9, amp=0.025, seed=520), JAR - 0.6, pan=0.6)
    for k, t in enumerate((JAR + 0.6, JAR + 1.4, JAR + 2.2)):
        place(s, dig(0.05, seed=521 + k), t)
    # S10: the festival: crowd far away, pigeons; the sacks: rice, lentils; the slam; the quiet yard
    place(s, murmur(ALONE - FEST, amp=0.015, seed=525), FEST)
    place(s, coo(0.02, seed=526), FEST + 1.0)
    steps(s, FEST + 1.0, FEST + 3.0, step=0.4, amp=0.02, seed=527)
    for k, t in enumerate((FEST + 1.2, POUR + 0.2, LENTILS_T + 0.2)):
        place(s, jingle(0.02, seed=528 + k), t, pan=0.2)
    place(s, grains(2.2, amp=0.035, seed=531), RICE_T)
    place(s, grains(1.8, amp=0.035, seed=532), LENTILS_T)
    place(s, laugh(1.2, amp=0.04, seed=533, voices=1), LENTILS_T + 1.6, pan=0.2)
    steps(s, ALONE - 0.6, SLAM_T, step=0.3, amp=0.02, seed=534, pan=0.5)
    place(s, slam(0.2, seed=535), SLAM_T, pan=0.5)
    place(s, noise_bed(TOTAL - ALONE, amp=0.008, lo=300, hi=2000, lfo=0.3, seed=536), ALONE)
    for k, t in enumerate((ALONE + 1.5, ALONE + 3.6)):
        place(s, chirp(2900 + 300 * k, amp=0.025), t, pan=-0.3)


LINES = [("p4s1a", 0.5),
         ("p4s3a", 10.8), ("p4s3b", 14.8), ("p4s3c", 17.2), ("p4s3d", 20.5), ("p4s3e", 23.2), ("p4s3f", 25.5),
         ("p4s4a", 28.6), ("p4s4b", 33.7), ("p4s4c", 37.0), ("p4s4d", 40.5), ("p4s4e", 42.5),
         ("p4s5a", 45.6), ("p4s5b", 50.0), ("p4s5c", 51.4), ("p4s5d", 56.6), ("p4s5e", 60.1), ("p4s5f", 63.4), ("p4s5g", 67.7),
         ("p4s5h", 71.2),
         ("p4s6a", 75.0), ("p4s6b", 77.8),
         ("p4s7a", 83.4), ("p4s7b", 85.7), ("p4s7c", 88.6), ("p4s7d", 90.6),
         ("p4s8a", 94.5), ("p4s8b", 99.4), ("p4s8c", 103.5),
         ("p4s9a", 108.9), ("p4s9b", 111.8), ("p4s9c", 114.9), ("p4s9d", 120.6),
         ("p4s10a", 127.0), ("p4s10b", 132.7), ("p4s10c", 135.4), ("p4s10d", 138.2)]
if __name__ == "__main__":
    build(4, TOTAL, music, sfx, LINES, f'{AUDIO}/part04.wav')
    print('done')
