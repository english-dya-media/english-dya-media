"""Part 5 · Maryam — timing, music and sound.
Scene starts: s1 0 (hook: Rome, the golden hall: Khosrow close; Maryam: "Promise me, Khosrow… no other wife. Ever."), s2 6.0 (title: the
emperor's golden hall), s3 10.6 (Khosrow rides west to Rome; the emperor: "So Bahram took your throne? I will give you an army." — "And one
more gift… my daughter, Maryam."; Maryam comes in: "I will be your wife, King of Iran." — "Promise me…"; Khosrow: "…I promise."; "But in his
heart, he was thinking of Shirin."), s4 41.6 (the Roman army marches; Khosrow to Bahram's men: "Soldiers of Iran! I am your king. Come back
to me!"; they come over, Bahram flees to the east; Khosrow on his throne, Maryam his queen), s5 64.0 (Armenia: Mahin Banu's lamp goes out
(only told: "…passed away"); Shirin becomes queen; Lady A: "Khosrow is king again… and he has married the emperor's daughter."; "Married…?
So he has forgotten me." — "I will leave Armenia… and live near him, even if he never comes."), s6 89.6 (her small palace on a hot, dry
plain; at its gate with the milk jars: "my shepherds bring me milk from the far hills…" — Shapur: "Then we need a stone channel…" —
"Who can cut stone like that?" — "I know a man who cuts stone like wax. His name is Farhad."; Mount Bisotun: a dark giant strikes the
rock), end card 120.4 (NEXT PART · Farhad), end 125.6"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import AUDIO
from audio import *
from mix import build
from ksfx import *

TOTAL = 125.6
S = {"s1": 0.0, "s2": 6.0, "s3": 10.6, "s4": 41.6, "s5": 64.0, "s6": 89.6}
END_CARD = 120.4
RIDE = 10.6                    # Khosrow rides west
HALL = 15.6                    # the emperor's hall: "So Bahram took your throne?"
GIFT = 21.6                    # the emperor close: "…my daughter, Maryam."
ENTER = 25.0                   # Maryam walks in
PROMISE = 27.4                 # Maryam close: "I will be your wife…" — "Promise me…"
I_PROMISE = 34.4               # Khosrow: "…I promise."
HEART = 37.4                   # "But in his heart, he was thinking of Shirin." (her face in a soft light)
MARCH = 41.6                   # the army marches
CALL = 46.6                    # "Soldiers of Iran! I am your king…"
COME_OVER = 51.2               # Bahram's men come over to the king; Bahram gallops away
THRONE = 58.4                  # Khosrow on his throne, Maryam beside him
LAMP = 64.0                    # Mahin Banu's tent at night: her empty seat, the lamp
LAMP_OUT = 67.6                # the lamp goes out
QUEEN = 69.4                   # Shirin queen of Armenia: her people bow
NEWS = 74.0                    # Lady A brings the news
FORGOTTEN = 80.4               # "Married…? So he has forgotten me."
LEAVE = 83.8                   # "I will leave Armenia…"
PLAIN = 89.6                   # the small palace on a hot, dry plain
GATE = 97.8                    # at the gate, the milk jars: "my shepherds bring me milk…"
CHANNEL = 105.0                # Shapur: "Then we need a stone channel…"
WHO = 110.8                    # "Who can cut stone like that?"
FARHAD_T = 114.6               # "…His name is Farhad."
STRIKES = [END_CARD + 0.9, END_CARD + 2.4, END_CARD + 3.9]   # on Bisotun, the dark giant strikes the rock (under the end card)
KTHEME = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (2, 3.8, 1.4)]   # Khosrow's theme (part 1)
KTHEME_LOW = [(0, 0.0, 0.6), (2, 0.6, 0.6), (4, 1.2, 0.6), (5, 1.8, 1.0), (4, 2.8, 0.5), (3, 3.3, 0.5), (1, 3.8, 1.4)]
MTHEME = [(4, 0.0, 0.9), (3, 0.9, 0.5), (4, 1.4, 0.5), (6, 1.9, 1.2), (4, 3.1, 0.6), (3, 3.7, 1.4)]   # Maryam: cool and high


def bells(m, notes, t0, step=0.6, amp=0.03, oct_=2):
    for deg, dt, dur in notes:
        place(m, bell(shur(deg, oct_ - 1) * 2, 1.6 + dur, amp), t0 + dt * step / 0.6)


def puff(amp=0.12, seed=0):
    """a lamp blown out: a short soft breath (as in babak/p02_audio.py)"""
    r = np.random.default_rng(seed)
    n = int(0.45 * SR); t = np.arange(n) / SR
    x = lowpass(r.standard_normal(n).astype(np.float32), 900)
    return (x * np.minimum(1, t / 0.02) * np.exp(-t * 9) * amp * 3).astype(np.float32)


def march(m, t0, t1, amp=0.14):
    for i, t in enumerate(np.arange(t0, t1, 0.5)):
        place(m, drum(dur=0.6, f0=58 if i % 2 == 0 else 70, amp=amp * (1.3 if i % 4 == 0 else 1.0), noise=0.2), t)


def music(m):
    # S1 0-6.0: the golden hall: a held chord, bells (Maryam's theme)
    place(m, drone(36.71, 6.0, amp=0.05, a=0.8, r=1.2), 0.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.8, amp=0.04, a=1.0, r=1.6, bright=6), 0.2)
    bells(m, MTHEME, 1.4, amp=0.022)
    # S2 6.0-10.6: title
    place(m, drum(dur=2.8, f0=44, amp=0.8, noise=0.35), 6.0)
    place(m, drone(36.71, 4.6, amp=0.08, a=0.2, r=1.4), 6.0)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.4, amp=0.06, a=0.4, r=1.6, bright=6), 6.0)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (4, 2.0), (2, 2.6), (0, 3.2)], 6.2, amp=0.2, low=True, step=0.55)
    ney(m, KTHEME, 6.4, amp=0.035, step=0.62)
    # S3 10.6-41.6: the long road (Khosrow's theme, hooves), the emperor's hall (a royal chord, bells), the gift (a lift), Maryam (her theme),
    # the promise (a held low note), "…I promise." (silence, one bell), his heart (the love theme, soft)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.04, a=0.8, r=1.2, bright=5), RIDE)
    ney(m, KTHEME_LOW, RIDE + 0.3, amp=0.03, step=0.62)
    place(m, drone(36.71, 9.8, amp=0.05, a=0.8, r=1.0), HALL)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 6.0, amp=0.04, a=0.8, r=1.2, bright=6), HALL)
    bells(m, [(0, 0, 0.6), (4, 0.6, 0.6), (7, 1.2, 1.0)], HALL + 0.3, amp=0.02)
    tanbur(m, [(4, 0), (5, 0.3), (7, 0.6)], GIFT + 0.4, amp=0.07, step=0.5)
    place(m, pad([shur(2), shur(4), shur(0, 1)], 9.4, amp=0.04, a=1.0, r=1.4, bright=6), ENTER)
    bells(m, MTHEME, ENTER + 0.2, amp=0.026)
    place(m, drone(34.65, 7.0, amp=0.06, a=0.6, r=1.0), PROMISE + 2.6)
    place(m, bell(220, 3.0, 0.035), I_PROMISE + 1.6)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.2, amp=0.035, a=1.0, r=1.4, bright=5), HEART)
    ney(m, LTHEME, HEART + 0.2, amp=0.03, step=0.6)
    # S4 41.6-64.0: the march (drums, a horn), the call (a big drum), the men coming over (a rising tanbur), the throne (Khosrow's theme)
    march(m, MARCH + 0.2, CALL)
    place(m, horn(dur=2.4, amp=0.06), MARCH + 0.4)
    place(m, drone(36.71, 9.6, amp=0.06, a=0.4, r=1.0), MARCH)
    place(m, drum(dur=1.8, f0=46, amp=0.5, noise=0.3), CALL + 0.2)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 4.6, amp=0.04, a=0.4, r=1.0, bright=5), CALL)
    march(m, COME_OVER + 0.2, THRONE - 0.4, amp=0.08)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (5, 1.5), (7, 2.0), (9, 2.6)], COME_OVER + 3.4, amp=0.09, step=0.55)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.6, amp=0.045, a=0.6, r=1.4, bright=6), THRONE)
    ney(m, KTHEME, THRONE + 0.3, amp=0.032, step=0.6)
    # S5 64.0-89.6: the empty seat (a low drone, a sad ney), the lamp out (silence, a bell), the queen (a warm chord), the news (a drop),
    # "forgotten" (a falling line), the decision (the love theme)
    place(m, drone(34.65, 5.6, amp=0.05, a=1.0, r=1.4), LAMP)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.8)], LAMP + 0.4, amp=0.026, step=0.9)
    place(m, bell(220, 3.0, 0.035), LAMP_OUT + 0.1)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 4.6, amp=0.04, a=0.8, r=1.4, bright=6), QUEEN)
    tanbur(m, [(0, 0), (2, 0.4), (4, 0.8), (5, 1.2), (4, 1.8)], QUEEN + 0.3, amp=0.08, step=0.6)
    place(m, pad([shur(0), shur(2), shur(4)], 4.0, amp=0.03, a=0.8, r=1.0, bright=5), NEWS)
    place(m, drone(34.65, 3.0, amp=0.05, a=0.2, r=1.0), NEWS + 4.2)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.4, amp=0.035, a=0.6, r=1.4, bright=4), FORGOTTEN)
    ney(m, [(4, 0, 0.8), (3, 0.8, 0.6), (2, 1.4, 1.6)], FORGOTTEN + 1.0, amp=0.028, step=0.8)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.8, amp=0.04, a=0.8, r=1.6, bright=5), LEAVE)
    ney(m, LTHEME, LEAVE + 0.4, amp=0.032, step=0.62)
    # S6 89.6-125.6: the dry plain (wind, a lonely ney), the gate and the milk (a soft tanbur), the channel (a lift), "Who…?" (a held
    # chord), "Farhad." (a deep drum), Bisotun (low strikes), the end card
    place(m, drone(36.71, 8.2, amp=0.045, a=1.4, r=1.0), PLAIN)
    ney(m, [(0, 0, 1.0), (2, 1.0, 0.8), (3, 1.8, 1.4), (2, 3.4, 0.6), (0, 4.0, 1.8)], PLAIN + 0.8, amp=0.026, step=0.8)
    place(m, pad([shur(0), shur(2), shur(4)], 7.0, amp=0.03, a=1.0, r=1.2, bright=5), GATE)
    tanbur(m, [(0, 0), (2, 0.5), (1, 1.0), (0, 1.6)], GATE + 2.0, amp=0.06, step=0.6)
    tanbur(m, [(2, 0), (4, 0.4), (5, 0.8), (7, 1.2)], CHANNEL + 0.4, amp=0.07, step=0.55)
    place(m, pad([shur(0), shur(4), shur(0, 1)], 5.4, amp=0.035, a=0.8, r=1.2, bright=6), CHANNEL)
    place(m, pad([shur(1, -1), shur(5, -1), shur(1)], 3.6, amp=0.035, a=0.6, r=1.2, bright=4), WHO)
    place(m, drone(34.65, 5.8, amp=0.06, a=0.6, r=1.2), FARHAD_T)
    place(m, drum(dur=2.4, f0=42, amp=0.6, noise=0.3), FARHAD_T + 3.6)
    place(m, drum(dur=3.0, f0=40, amp=0.85, noise=0.4), END_CARD)
    place(m, drone(36.71, 5.2, amp=0.09, a=0.2, r=2.0), END_CARD)
    place(m, pad([shur(0, -1), shur(4, -1), shur(0)], 5.0, amp=0.06, a=0.3, r=2.0, bright=5), END_CARD)
    tanbur(m, [(0, 0), (2, 0.5), (4, 1.0), (3, 1.6), (2, 2.1), (0, 2.8)], END_CARD + 0.5, amp=0.12, low=True, step=0.6)


def sfx(s):
    # S1: the hall: a quiet room
    place(s, noise_bed(6.0, amp=0.008, lo=150, hi=900, lfo=0.1, seed=5100), 0.0)
    # S2: wind
    place(s, noise_bed(4.6, amp=0.01, lo=200, hi=1400, lfo=0.2, seed=5110), 6.0)
    # S3: the road (hooves, wind), the hall (a murmur), Maryam's steps
    hooves(s, RIDE, HALL - 0.2, step=0.42, amp=0.035, pan=-0.2, seed=5120)
    place(s, noise_bed(5.0, amp=0.014, lo=200, hi=1600, lfo=0.3, seed=5121), RIDE)
    place(s, murmur(26.0, amp=0.009, seed=5122), HALL)
    steps(s, ENTER + 0.1, ENTER + 2.3, step=0.5, amp=0.012, seed=5123, pan=-0.2)
    # S4: the march (hooves, wind, banners), the call, the men coming over (steps, a murmur), the gallop away; the hall
    hooves(s, MARCH, CALL, step=0.4, amp=0.05, pan=0.0, seed=5130)
    place(s, noise_bed(16.8, amp=0.018, lo=200, hi=2400, lfo=0.4, seed=5131), MARCH)
    for t in (MARCH + 1.2, MARCH + 3.4, COME_OVER + 1.0):
        place(s, flap(0.03, seed=int(t * 10), dur=0.8), t, pan=0.3)
    place(s, murmur(6.0, amp=0.016, seed=5132), COME_OVER + 0.4)
    steps(s, COME_OVER + 0.6, COME_OVER + 5.0, step=0.32, amp=0.014, seed=5133, pan=-0.2)
    hooves(s, COME_OVER + 3.6, THRONE - 0.2, step=0.3, amp=0.04, pan=0.5, seed=5134, gallop=True)
    place(s, murmur(5.4, amp=0.01, seed=5135), THRONE + 0.2)
    # S5: night (crickets, the lamp's crackle, a puff), the camp by day (birds), the news
    crickets(s, LAMP, QUEEN, amp=0.005, seed=5140)
    place(s, crackle(3.6, amp=0.01, seed=5141), LAMP)
    place(s, puff(0.06, seed=5142), LAMP_OUT)
    place(s, noise_bed(20.2, amp=0.01, lo=300, hi=1800, lfo=0.2, seed=5143), QUEEN)
    for k, t in enumerate((70.0, 73.2, 76.4, 82.0, 86.6)):
        place(s, chirp(3100 + 260 * (k % 4), amp=0.011), t, pan=0.4 - 0.15 * k)
    place(s, murmur(4.2, amp=0.012, seed=5144), QUEEN + 0.2)
    # S6: the dry plain (hot wind, a horse), the gate (a goat far away), the end: the rock strikes
    place(s, noise_bed(30.8, amp=0.02, lo=300, hi=2600, lfo=0.25, seed=5150), PLAIN)
    hooves(s, PLAIN + 0.4, PLAIN + 5.6, step=0.44, amp=0.03, pan=-0.2, seed=5151)
    place(s, snort(amp=0.035, seed=5152), PLAIN + 6.0, pan=-0.3)
    place(s, bleat(amp=0.02, seed=5153), GATE + 4.4, pan=0.5)
    place(s, noise_bed(5.2, amp=0.012, lo=150, hi=900, lfo=0.15, seed=5154), END_CARD)
    for k, t in enumerate(STRIKES):
        place(s, strike(0.2, seed=5160 + k), t, pan=0.2)


LINES = [("p5s3e", 2.2),
         ("p5s3a", 11.0), ("p5s3b", 16.2), ("p5s3c", 21.8), ("p5s3d", 27.6), ("p5s3e", 30.3), ("p5s3f", 35.6), ("p5s3g", 37.8),
         ("p5s4a", 42.0), ("p5s4b", 47.0), ("p5s4c", 51.6), ("p5s4d", 58.8),
         ("p5s5a", 64.6), ("p5s5b", 69.8), ("p5s5c", 74.2), ("p5s5d", 78.3), ("p5s5e", 80.6), ("p5s5f", 84.2),
         ("p5s6a", 90.2), ("p5s6b", 98.0), ("p5s6c", 105.2), ("p5s6d", 111.0), ("p5s6e", 114.8)]
if __name__ == "__main__":
    build(5, TOTAL, music, sfx, LINES, f'{AUDIO}/part05.wav')
    print('done')
