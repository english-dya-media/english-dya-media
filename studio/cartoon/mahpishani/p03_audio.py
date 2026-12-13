"""Part 3 · The Div in the Well — timing, music and sound.
Scene starts: s1 0 (hook: the div's house by firelight: the old she-div bends her wild grey head down to the girl: "Look in my hair, girl.
Is it full of lice?"; the girl's eyes go wide, a gulp), s2 6.4 (title: the bottom of the well, where part 2 ended: the girl before the
little door, light leaking round it), s3 11.0 (the cow's voice from far above: "My moon! Can you hear me?"; the girl looks up: "Mother!
Someone is behind this door!"; up the shaft, the cow's face over the rim: "Listen, my moon. Be polite to her… and do the opposite of what
she says."; the girl to herself: "Be polite… and do the opposite."; the door creaks open, warm light, the old div stoops out: "Well,
well… a girl in my well!"; the girl bows: "Hello, Grandmother. The wind took my cotton…"; "Hmph! Polite, aren't you? Come in."; the girl
ducks in after her), s4 40.4 (the messy house: "Inside, the div's house was a terrible mess."; the div sweeps her arm: "This is my
house. Knock it down! Break everything!"; "The opposite…"; the montage: "So the girl did the opposite. She swept, and washed, and
tidied…": sweeping, washing pots, the shelves, the fire; the room shines; the div: "What?! You didn't break anything!" "I'm sorry,
Grandmother. I cleaned it for you." "Hmph." and a small smile), s5 69.6 (by the fire: "Now, look in my hair. Is it full of lice?"; the
girl parts the hair: "No, Grandmother. It's full of pearls." and pearls shine in it; "Pearls! Ha! You are a kind girl."; "Here is your
cotton. Now listen…"), s6 85.4 (the div's finger up: "On your way up, a yellow water will come. Don't touch it!" "Then a white water
will come. Wash your face in it."; the girl: "Yellow: don't touch. White: wash my face." "Thank you, Grandmother!"), s7 99.4 (the
shaft: she climbs the rope; golden water bursts from the wall: "First came the yellow water… but she didn't touch it."; it turns white:
"Then came the white water… and she washed her face."; a flash; night, the well in the meadow: "When she climbed out of the well, it was
night…"; she rises out, a moon shining on her forehead: "This light… is it coming from me?"; the cow: "My moon… now you shine like the
moon in the sky."; she hugs the cow), s8 123.0 (the yard at night: "She hid her shining face under her scarf…"; Molla Baji with a lamp:
"Where were you all day? What are you hiding?"; she pulls the scarf back: the moon blazes: "Where did you get that?!"), end card 132.6
(NEXT PART · The Stepsister), end 137.6"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from msfx import *

TOTAL = 137.6
S = {"s1": 0.0, "s2": 6.4, "s3": 11.0, "s4": 40.4, "s5": 69.6, "s6": 85.4, "s7": 99.4, "s8": 123.0}
END_CARD = 132.6
HOOK_G = 4.0                   # the hook: the girl close, eyes wide; a gulp
GULP_T = 4.6
CALL = 11.0                    # the girl at the door hears the cow far above: "My moon! Can you hear me?"
UPGIRL = 13.8                  # the girl looks up and calls: "Mother! Someone is behind this door!"
SHAFT = 17.1                   # up the shaft: the cow's face over the rim: "Listen, my moon. Be polite to her…"
NOD = 22.6                     # the girl, to herself: "Be polite… and do the opposite."; she turns to the door
OPEN = 25.4                    # the door creaks open, warm light; a huge shadow; the old div stoops out
CREAK_T = 25.7
OUT_T = 27.0                   #   her head comes out of the doorway
WELLWELL = 28.8                #   "Well, well… a girl in my well!"
BOW = 31.7                     # the girl bows: "Hello, Grandmother. The wind took my cotton…"
COMEIN = 34.8                  # the div close: a sniff, a squint: "Hmph! Polite, aren't you? Come in."
SNIFF_T = 35.0
DUCK = 38.3                    # the div goes in, the girl ducks in after her
MESS = 40.4                    # the messy house: the girl steps in (narration)
KNOCK = 43.8                   # the div sweeps her arm: "This is my house. Knock it down! Break everything!"
THINK = 47.8                   # the girl: "The opposite…"; she picks up the broom
MONTAGE = 50.0                 # sweeping (narration: "So the girl did the opposite…")
WASH = 53.0                    #   washing the pots in a basin
SHELF = 55.6                   #   the pots on the shelves, the fire lit
SHINE = 58.2                   #   the room shines: wide
WHAT = 60.6                    # the div comes back: "What?! You didn't break anything!"
SORRY = 63.2                   # the girl: "I'm sorry, Grandmother. I cleaned it for you."
HMPH = 66.7                    # the div: "Hmph." — she touches a shining pot; a small smile
HAIR = 69.6                    # the div on her stool by the fire, her head bent: "Now, look in my hair. Is it full of lice?"
PART_T = 73.2                  # the girl parts the wild hair: "No, Grandmother. It's full of pearls."
PEARLS_T = 76.0                #   the pearls appear
LAUGH = 77.8                   # the div: "Pearls! Ha! You are a kind girl."
COTTON = 81.2                  # the div gives back the cotton: "Here is your cotton. Now listen…"
RULES = 85.4                   # the div, a finger up: "On your way up, a yellow water…" "Then a white water…"
REPEAT = 92.2                  # the girl: "Yellow: don't touch. White: wash my face."
BYE = 96.2                     # the girl bows: "Thank you, Grandmother!" and runs out through the door
CLIMB = 99.4                   # the shaft: she climbs the rope; golden water bursts from the wall (narration)
BURST_T = 100.8
WHITE = 104.6                  # the water turns white, shining (narration); she washes her face; the flash
TURN_T = 104.9
SPLASH_T = 106.9
FLASH_T = 108.6
NIGHT = 109.4                  # night, the well in the meadow: light rises from the well (narration); her hands grip the rim
HANDS_T = 111.0
RISE = 112.4                   # she rises out of the well, the moon on her forehead: "This light… is it coming from me?"
COW_T = 116.8                  # the cow by the well: "My moon… now you shine like the moon in the sky."
HUG = 120.3                    # she hugs the cow in the moonlight
HOME = 123.0                   # the yard at night: she comes home, the scarf pulled low (narration)
MB_T = 125.9                   # Molla Baji with a lamp: "Where were you all day? What are you hiding?"
PULL = 128.3                   # Molla Baji pulls the scarf back: the moon blazes: "Where did you get that?!"
PULL_T = 129.8
REVEAL_T = 130.0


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
    """the tar in Bayat-e Esfahan (msfx.tar plays in Mahur): (degree, beat); low=True doubles the first note an octave down"""
    for k, (deg, dt) in enumerate(notes):
        place(m, pluck_fast(esfahan(deg, octave), dur, amp=amp), t0 + dt * step, pan=pan)
        if low and k == 0:
            place(m, pluck_fast(esfahan(deg, octave - 1), dur, amp=amp * 0.6), t0 + dt * step, pan=-pan)


def sweep_swish(amp=0.03, seed=0):
    """one stroke of a straw broom"""
    return rustle(amp, 0.42, seed=seed)


def music(m):
    # S1 0-6.4: the hook: the div's grumpy low figure on the tar, a tombak, the fire; a sting on the gulp
    place(m, drone(36.71, 6.4, amp=0.03, a=0.5, r=1.0), 0.0)
    tar_e(m, [(0, 0), (-1, 0.4), (0, 0.8), (1, 1.2), (0, 1.8)], 0.3, amp=0.07, step=0.5, octave=0, low=True)
    place(m, tombak_hit(0.12, low=True, seed=1), 0.25)
    place(m, tombak_hit(0.09, low=True, seed=2), 1.25)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 2.4, amp=0.03, a=0.05, r=1.0, bright=3), HOOK_G + 0.1)
    place(m, pluck_fast(esfahan(6, -1), 1.4, amp=0.07), GULP_T + 0.1)
    # S2 6.4-11: the title: the lullaby on the santur, dark and slow, a drum
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.6, amp=0.03, a=0.6, r=1.4, bright=4), S["s2"])
    santur(m, MTHEME, S["s2"] + 0.3, amp=0.1, step=0.8)
    place(m, drum(dur=1.6, f0=60, amp=0.22, noise=0.12), S["s2"] + 0.2)
    # S3 11-40.4: the well: the cow's call (a soft bright pad from above), the advice (the lullaby on the ney), suspense, the door, the div
    place(m, drone(32.7, 12.0, amp=0.025, a=1.0, r=1.5), CALL)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 3.0, amp=0.025, a=0.6, r=1.2, bright=5), CALL + 0.2)
    shimmer(m, CALL + 0.3, 2.2, amp=0.008, seed=301, base=1320.0)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 6.0, amp=0.03, a=0.8, r=1.5, bright=5), SHAFT)
    ney_e(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 0.8), (3, 2.6, 0.6), (4, 3.2, 1.4)], SHAFT + 0.4, amp=0.04, step=0.85)
    santur(m, [(4, 0), (2, 1), (0, 2)], NOD + 0.4, amp=0.04, step=0.6)
    for k, t in enumerate(np.arange(OPEN, OUT_T + 1.5, 0.55)):       # suspense: low pulses as the door opens
        place(m, drum(dur=0.6, f0=48, amp=0.06 + 0.012 * k, noise=0.06), t)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.6, amp=0.03, a=1.0, r=0.8, bright=3), OPEN + 0.3)
    place(m, drum(dur=2.0, f0=40, amp=0.42, noise=0.3), OUT_T + 0.1)
    tar_e(m, [(0, 0), (-1, 0.35), (-2, 0.7), (-3, 1.05)], WELLWELL + 0.1, amp=0.06, step=0.5, octave=0, low=True)
    santur(m, [(4, 0), (5, 1), (4, 2)], BOW + 0.3, amp=0.035, step=0.5)
    tar_e(m, [(0, 0), (2, 0.3), (0, 0.6), (-1, 1.0)], COMEIN + 1.0, amp=0.05, step=0.5, octave=0)
    place(m, tombak_hit(0.08, low=True, seed=3), COMEIN + 2.9)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(1)], 3.6, amp=0.03, a=0.8, r=1.4, bright=4), DUCK)      # into the house
    santur(m, [(4, 0), (3, 1), (1, 2), (0, 3)], DUCK + 0.3, amp=0.05, step=0.5)
    # S4 40.4-69.6: the messy house: a dusty low pad; the div's command (low tar, tombak); the opposite: the lullaby picks up into a
    # bright working tune on the santur with a daf; the clean room: a warm resolve; the div's grudging "Hmph"
    place(m, pad([esfahan(0, -1), esfahan(1, -1), esfahan(5, -1)], 3.4, amp=0.02, a=1.0, r=1.0, bright=3), MESS)
    tar_e(m, [(0, 0), (-1, 0.5), (-3, 1.0), (-2, 1.5), (0, 2.2)], KNOCK + 0.2, amp=0.07, step=0.5, octave=0, low=True)
    for t in (KNOCK + 0.2, KNOCK + 1.2, KNOCK + 2.2):
        place(m, tombak_hit(0.1, low=True, seed=int(t * 10)), t)
    place(m, pluck_fast(esfahan(4, 0), 1.2, amp=0.05), THINK + 0.5)
    place(m, pluck_fast(esfahan(7, 0), 1.2, amp=0.05), THINK + 1.6)
    daf_beat(m, MONTAGE, WHAT - 0.4, beat=0.4, amp=0.07, seed=341)
    santur(m, [(0, 0), (2, 0.5), (4, 1), (5, 1.5), (4, 2), (2, 2.5), (4, 3), (7, 3.5)], MONTAGE + 0.1, amp=0.09, step=0.4)
    santur(m, MTHEME, MONTAGE + 3.4, amp=0.1, step=0.5)
    santur(m, [(4, 0), (5, 0.5), (7, 1), (5, 1.5), (4, 2), (2, 2.5), (4, 3), (0, 3.75)], SHELF + 0.2, amp=0.1, step=0.4)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 6.0, amp=0.025, a=1.0, r=1.5, bright=5), WASH)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1), esfahan(0, 1)], 3.0, amp=0.035, a=0.4, r=1.5, bright=6), SHINE)
    place(m, bell(esfahan(0, 2), 2.5, 0.03), SHINE + 0.2)
    place(m, drum(dur=0.6, f0=60, amp=0.15, noise=0.2), WHAT + 0.3)
    tar_e(m, [(2, 0), (1, 0.4)], WHAT + 0.4, amp=0.05, step=0.4, octave=0)
    ney_e(m, [(2, 0, 0.8), (3, 0.8, 1.2)], SORRY + 0.4, amp=0.03, step=0.8)
    tar_e(m, [(0, 0), (2, 0.5), (4, 1.0)], HMPH + 0.8, amp=0.045, step=0.45, octave=0)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 2.6, amp=0.025, a=0.6, r=1.2, bright=5), HMPH + 0.8)
    # S5 69.6-85.4: the hair: a quiet hearth, a held breath; the pearls (bells, shimmer); the laugh (a bouncy tar); the cotton (the lullaby)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 6.0, amp=0.022, a=1.2, r=1.2, bright=4), HAIR)
    tar_e(m, [(0, 0), (-1, 0.5), (0, 1.0)], HAIR + 0.3, amp=0.045, step=0.6, octave=0, low=True)
    place(m, drone(36.71, 3.0, amp=0.02, a=0.6, r=0.8), PART_T)
    shimmer(m, PEARLS_T - 0.2, 2.6, amp=0.014, seed=351, base=1320.0)
    place(m, bell(esfahan(0, 2), 2.4, 0.035), PEARLS_T)
    place(m, bell(esfahan(4, 2), 2.4, 0.03), PEARLS_T + 0.35)
    place(m, bell(esfahan(2, 2), 2.4, 0.025), PEARLS_T + 0.7)
    tar_e(m, [(0, 0), (2, 0.25), (4, 0.5), (2, 0.75), (4, 1.0), (7, 1.5)], LAUGH + 0.3, amp=0.06, step=0.4, octave=0)
    place(m, tombak_hit(0.08, low=False, seed=4), LAUGH + 0.3)
    santur(m, MTHEME[:6], COTTON + 0.3, amp=0.06, step=0.5)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(2)], 4.0, amp=0.03, a=1.0, r=1.4, bright=4), COTTON + 2.4)
    # S6 85.4-99.4: the rules: two clear figures (yellow: a low warning; white: a high bright one); the girl repeats them; goodbye
    place(m, drone(36.71, 6.6, amp=0.02, a=0.6, r=1.0), RULES)
    tar_e(m, [(1, 0), (0, 0.4)], RULES + 2.4, amp=0.05, step=0.4, octave=0, low=True)
    place(m, bell(esfahan(4, 2), 2.2, 0.03), RULES + 4.4)
    place(m, bell(esfahan(0, 2), 2.2, 0.025), RULES + 4.8)
    santur(m, [(4, 0), (3, 1), (7, 2.4), (5, 3.2)], REPEAT + 0.3, amp=0.04, step=0.55)
    santur(m, MTHEME, BYE + 0.4, amp=0.07, step=0.45)
    daf_beat(m, BYE + 0.6, S["s7"] - 0.2, beat=0.3, amp=0.03, seed=361)
    # S7 99.4-123: the waters: tension, a golden glitter (temptation), a pure white shimmer, the flash (a big bright chord), the night,
    # the light (the theme of the hook of part 1: soft magic), the cow (the lullaby, warm)
    place(m, drone(32.7, 5.2, amp=0.03, a=0.6, r=0.8), CLIMB)
    for k, t in enumerate(np.arange(CLIMB + 0.2, BURST_T, 0.5)):
        place(m, pluck_fast(esfahan(4 - k % 3, -1), 0.9, amp=0.04), t)
    place(m, pad([esfahan(1, -1), esfahan(5, -1)], 3.6, amp=0.025, a=0.2, r=1.2, bright=4), BURST_T)
    for k in range(6):          # the gold: little bright glitters, slightly sour (a temptation)
        place(m, bell(esfahan(5 + (k % 3), 1) * 1.01, 1.2, 0.015), BURST_T + 0.4 + 0.45 * k)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 4.2, amp=0.035, a=0.6, r=1.0, bright=6), TURN_T)
    shimmer(m, TURN_T + 0.2, 3.6, amp=0.012, seed=371, base=1500.0)
    ney_e(m, [(4, 0, 0.8), (5, 0.8, 0.6), (7, 1.4, 1.2)], TURN_T + 0.6, amp=0.035, step=0.8)
    place(m, pad([esfahan(0), esfahan(2), esfahan(4), esfahan(0, 1), esfahan(4, 1)], 3.0, amp=0.06, a=0.05, r=2.4, bright=7), FLASH_T)
    place(m, bell(esfahan(0, 2), 3.5, 0.05), FLASH_T)
    place(m, bell(esfahan(4, 2), 3.5, 0.04), FLASH_T + 0.15)
    place(m, drone(36.71, 7.0, amp=0.025, a=1.5, r=1.5), NIGHT)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 7.0, amp=0.03, a=1.5, r=2.0, bright=5), NIGHT + 0.3)
    shimmer(m, HANDS_T, 3.2, amp=0.012, seed=372, base=1320.0)
    santur(m, [(4, 0), (5, 1), (7, 2)], RISE + 1.6, amp=0.045, step=0.4)
    ney_e(m, [(4, 0, 1.0), (3, 1.0, 0.6), (2, 1.6, 0.8), (4, 2.6, 1.6)], COW_T + 0.2, amp=0.04, step=0.8)
    santur(m, MTHEME, HUG + 0.1, amp=0.09, step=0.5)
    place(m, pad([esfahan(0), esfahan(4), esfahan(2, 1)], 3.4, amp=0.03, a=0.8, r=1.4, bright=5), HUG)
    # S8 123-137.6: home: Molla Baji's sly theme, a heartbeat, the pull: a sting and a blaze of light; the end card
    place(m, pad([esfahan(0, -1), esfahan(2, -1), esfahan(5, -1)], 5.6, amp=0.022, a=1.0, r=1.0, bright=3), HOME)
    santur(m, BTHEME, MB_T + 0.2, amp=0.05, octave=0, step=0.5)
    place(m, drum(dur=0.5, f0=60, amp=0.14, noise=0.25), MB_T + 0.1)
    place(m, drone(36.71, 4.2, amp=0.025, a=0.6, r=0.8), PULL)
    place(m, drum(dur=1.6, f0=44, amp=0.4, noise=0.3), PULL_T)
    place(m, pad([esfahan(0), esfahan(4), esfahan(0, 1), esfahan(4, 1)], 2.6, amp=0.05, a=0.05, r=1.5, bright=7), REVEAL_T)
    shimmer(m, REVEAL_T, 2.4, amp=0.014, seed=381, base=1320.0)
    place(m, pad([esfahan(1, -1), esfahan(5, -1), esfahan(6, -1)], 2.0, amp=0.04, a=0.05, r=1.2, bright=3), END_CARD - 1.6)
    place(m, drum(dur=2.6, f0=46, amp=0.45, noise=0.25), END_CARD)
    santur(m, MTHEME, END_CARD + 0.4, amp=0.08, step=0.55)
    place(m, pad([esfahan(0, -1), esfahan(4, -1), esfahan(0)], 5.0, amp=0.035, a=0.4, r=1.8, bright=4), END_CARD)


def sfx(s):
    # S1: the fire crackles in the div's house; a gulp
    place(s, crackle(6.4, amp=0.06, seed=301), 0.0)
    place(s, noise_bed(6.4, amp=0.006, lo=150, hi=900, lfo=0.3, seed=302), 0.0)
    place(s, gulp(0.05, seed=303), GULP_T)
    # S2-S3: the bottom of the well: drips, a hollow hum; the cow's moo far above; the door: a creak, a rumble, a sniff
    place(s, noise_bed(S["s4"] - S["s2"], amp=0.006, lo=100, hi=600, lfo=0.2, seed=310), S["s2"])
    for k, t in enumerate((S["s2"] + 0.8, S["s2"] + 3.1, CALL + 1.0, UPGIRL + 2.4, SHAFT + 3.4, NOD + 1.2, BOW + 2.0, COMEIN + 1.4)):
        place(s, rv(bell(1600 + 300 * (k % 3), 0.15, 0.012), secs=1.2, wet=0.5, seed=311 + k), t, pan=-0.3 + 0.1 * k)
    place(s, rv(moo(0.03, seed=320, dur=1.4), secs=1.8, wet=0.6, seed=321), CALL - 0.4, pan=0.0)
    place(s, rv(moo(0.025, seed=322, dur=1.2), secs=1.8, wet=0.6, seed=323), SHAFT + 0.1, pan=0.1)
    place(s, rustle(0.02, 0.5, seed=324), UPGIRL + 0.1)
    place(s, rustle(0.02, 0.5, seed=325), NOD + 2.2)
    place(s, rv(creak(1.6, amp=0.06, seed=326), secs=1.2, wet=0.4, seed=327), CREAK_T)
    place(s, rv(boom_step(0.06, seed=328), secs=1.4, wet=0.5, seed=329), OUT_T - 0.4)
    place(s, rv(boom_step(0.05, seed=330), secs=1.4, wet=0.5, seed=331), OUT_T + 0.5)
    place(s, rustle(0.025, 0.6, seed=332), BOW + 0.1)
    place(s, snort(0.05, seed=333), SNIFF_T)
    place(s, snort(0.04, seed=334), SNIFF_T + 0.5)
    place(s, rv(boom_step(0.05, seed=335), secs=1.2, wet=0.4, seed=336), DUCK + 0.2)
    steps(s, DUCK + 0.4, S["s4"] - 0.2, step=0.4, amp=0.02, seed=337)
    # S4: the house: a cold draught, the div's heavy steps; the montage: broom swishes, water in a basin, clinking pots, the fire catching
    place(s, noise_bed(KNOCK - MESS, amp=0.012, lo=200, hi=1500, lfo=0.3, seed=340), MESS)
    steps(s, MESS + 0.3, MESS + 2.0, step=0.42, amp=0.02, seed=341)
    for t in (KNOCK + 0.1, KNOCK + 1.4):
        place(s, boom_step(0.05, seed=int(t * 10)), t)
    place(s, rustle(0.025, 0.5, seed=342), THINK + 1.6)
    for k, t in enumerate(np.arange(MONTAGE + 0.2, WASH, 0.5)):
        place(s, sweep_swish(0.035, seed=343 + k), t, pan=-0.2)
    for k, t in enumerate(np.arange(WASH + 0.2, SHELF, 0.65)):
        place(s, splash(0.03, seed=350 + k, dur=0.4), t, pan=0.1)
    for k, t in enumerate((SHELF + 0.3, SHELF + 0.8, SHELF + 1.3, SHELF + 1.7)):
        place(s, bell(900 + 140 * k, 0.25, 0.012), t, pan=0.3)
        place(s, knock(0.02), t, pan=0.3)
    place(s, whoosh(1.1, amp=0.04, seed=356), SHELF + 1.8)
    place(s, crackle(WHAT - SHELF - 2.0, amp=0.05, seed=357), SHELF + 2.0)
    place(s, twinkle(0.03), SHINE + 0.4)
    place(s, crackle(S["s5"] - WHAT, amp=0.04, seed=358), WHAT)
    steps(s, WHAT + 0.0, WHAT + 0.8, step=0.4, amp=0.03, seed=359)
    place(s, knock(0.02), HMPH + 1.6, pan=0.2)
    place(s, twinkle(0.015), HMPH + 1.7)
    # S5-S6: by the hearth: the fire; the hair (rustles), the pearls (twinkles), the laugh; the cotton; the rules
    place(s, crackle(S["s7"] - HAIR, amp=0.045, seed=360), HAIR)
    place(s, creak(0.6, amp=0.03, seed=361), HAIR + 0.2)
    for k, t in enumerate((PART_T + 0.3, PART_T + 1.0, PART_T + 1.7)):
        place(s, rustle(0.02, 0.4, seed=362 + k), t)
    for k, t in enumerate(np.arange(PEARLS_T, PEARLS_T + 1.6, 0.27)):
        place(s, twinkle(0.016), t, pan=-0.3 + 0.12 * k)
    place(s, laugh(1.4, amp=0.05, seed=368, voices=1), LAUGH + 0.4, pan=0.1)
    place(s, rustle(0.02, 0.5, seed=369), COTTON + 1.6)
    steps(s, BYE + 0.8, BYE + 2.4, step=0.24, amp=0.025, seed=370)
    place(s, creak(0.8, amp=0.03, seed=371), BYE + 1.8)
    # S7: the shaft: the rope, the rumble and the burst, the gold water, the white water, splashes on the face, the flash; the night
    place(s, noise_bed(BURST_T - CLIMB, amp=0.006, lo=100, hi=600, lfo=0.2, seed=380), CLIMB)
    place(s, creak(1.2, amp=0.04, seed=381), CLIMB + 0.2)
    place(s, creak(1.0, amp=0.035, seed=382), CLIMB + 1.2)
    place(s, rv(boom_step(0.05, seed=383), secs=1.2, wet=0.5, seed=384), BURST_T - 0.5)
    place(s, rv(stereo(gurgle(TURN_T - BURST_T + 0.4, amp=0.05, seed=385)), secs=1.0, wet=0.35, seed=386), BURST_T)
    for k in range(5):
        place(s, twinkle(0.01), BURST_T + 0.6 + 0.55 * k, pan=0.3)
    place(s, rv(stereo(gurgle(FLASH_T - TURN_T, amp=0.04, seed=387)), secs=1.0, wet=0.35, seed=388), TURN_T)
    place(s, splash(0.05, seed=389, dur=0.5), SPLASH_T)
    place(s, splash(0.045, seed=390, dur=0.5), SPLASH_T + 0.7)
    place(s, whoosh(1.0, amp=0.06, seed=391), FLASH_T - 0.6)
    crickets(s, NIGHT, HOME + 1.0, amp=0.007, seed=392)
    place(s, owl(0.025), NIGHT + 1.2)
    place(s, rustle(0.025, 0.5, seed=393), HANDS_T)
    place(s, rustle(0.02, 0.6, seed=394), RISE + 0.5)
    place(s, moo(0.04, seed=395, dur=1.6), COW_T - 0.3, pan=0.3)
    place(s, rustle(0.02, 0.6, seed=396), HUG + 0.3)
    # S8: the yard at night: crickets, steps, bangles, the lamp, a heartbeat; the pull: cloth, a gasp of light
    crickets(s, HOME, TOTAL, amp=0.006, seed=397)
    steps(s, HOME + 0.2, HOME + 2.4, step=0.45, amp=0.02, seed=398)
    steps(s, HOME + 0.4, HOME + 2.4, step=0.6, amp=0.025, seed=399, pan=-0.3)
    for k, t in enumerate((MB_T + 0.1, PULL + 0.4, PULL_T - 0.1)):
        place(s, jingle(0.022, seed=400 + k), t, pan=0.2)
    heartbeat(s, PULL + 0.2, PULL_T, bpm=80, amp=0.05)
    place(s, whoosh(1.1, amp=0.05, seed=404), PULL_T - 0.2)
    place(s, rustle(0.04, 0.5, seed=405), PULL_T)
    place(s, twinkle(0.03), REVEAL_T)


LINES = [("p3s1a", 0.6),
         ("p3s3a", 11.4), ("p3s3b", 14.0), ("p3s3c", 17.3), ("p3s3d", 22.8), ("p3s3e", 28.8), ("p3s3f", 31.9), ("p3s3g", 35.6),
         ("p3s4a", 40.8), ("p3s4b", 44.0), ("p3s4c", 48.2), ("p3s4d", 50.3), ("p3s4e", 61.0), ("p3s4f", 63.4), ("p3s4g", 67.0),
         ("p3s5a", 70.0), ("p3s5b", 74.8), ("p3s5c", 78.0), ("p3s5d", 81.6),
         ("p3s6a", 85.7), ("p3s6b", 89.1), ("p3s6c", 92.4), ("p3s6d", 96.4),
         ("p3s7a", 101.4), ("p3s7b", 105.4), ("p3s7c", 109.6), ("p3s7d", 114.0), ("p3s7e", 117.0),
         ("p3s8a", 123.3), ("p3s8b", 126.1), ("p3s8c", 130.8)]
if __name__ == "__main__":
    build(3, TOTAL, music, sfx, LINES, f'{AUDIO}/part03.wav')
    print('done')
