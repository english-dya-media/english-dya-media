"""Sound helpers of Mah Pishani (on top of audio.py): a copy of the Hasan Kachal helpers (hasan/hsfx.py: ney, tanbur, tar, steps, crickets,
shimmer, splash, creak, whirr, rooster, cluck, daf_beat, twinkle …), so that this series does not import another series' modules, plus the
sounds of this series (at the end): the Bayat-e Esfahan scale `esfahan` and a hammered `santur`, the girl's lullaby theme `MTHEME` and Molla
Baji's sly figure `BTHEME`, `ney_e` (the ney in Esfahan), `jingle` (gold bangles), `coo` (pigeons), `loom_beat` (the weaver's comb beating the
weft), `moo` (a soft, warm low), `lid_scrape` (a wooden lid on a clay rim), `deep_splash`, `lid_thud`, `clap`/`claps`, `trill`, `sob`/`weep`."""
import numpy as np
from audio import SR, rng, env, bandpass, lowpass, highpass, stereo, place, drum, bell, noise_bed, pluck_fast, shur, drone, pad

# the love theme of the series (Shur on D): a slow question that rises and falls back, played by the ney
LTHEME = [(0, 0.0, 1.0), (1, 1.0, 0.6), (2, 1.6, 1.4), (4, 3.0, 0.8), (3, 3.8, 0.7), (2, 4.5, 1.6)]
ATHEME = [(0, 0), (2, 0.4), (4, 0.8), (5, 1.3), (7, 1.9), (5, 2.5), (4, 2.9), (2, 3.4)]


def ney_note(f, dur, amp=0.06, seed=0, vib=5.2):
    """one breathy reed-flute note: a soft fundamental with a few partials, slow vibrato that grows, and breath noise"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    v = 1 + 0.006 * np.minimum(1, t / 0.6) * np.sin(2 * np.pi * vib * t)
    ph = 2 * np.pi * np.cumsum(f * v) / SR
    x = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph)
    br = bandpass(r.standard_normal(n).astype(np.float32), f * 0.8, f * 4) * 0.35
    e = np.minimum(1, t / 0.12) * np.minimum(1, (dur - t) / 0.35).clip(0, 1)
    return ((x + br) * e * amp).astype(np.float32)


def ney(m, notes, t0, amp=0.06, octave=1, pan=-0.15, step=1.0):
    """notes: (scale degree, start, length) in beats of `step` seconds"""
    for k, (deg, st, ln) in enumerate(notes):
        place(m, ney_note(shur(deg, octave), ln * step + 0.3, amp=amp, seed=k), t0 + st * step, pan=pan)


def sand_hiss(dur, amp=0.05, seed=0):
    """sand blown over sand: a high soft hiss that swells"""
    x = noise_bed(dur, amp=amp, lo=2500, hi=9000, lfo=0.5, seed=seed)
    sw = np.sin(np.pi * np.linspace(0, 1, len(x))) ** 0.7
    return x * sw[:, None]


def camel_grumble(amp=0.08, seed=0):
    """a camel's low bubbling grumble"""
    r = np.random.default_rng(seed)
    n = int(1.2 * SR); t = np.arange(n) / SR
    f = 70 + 18 * np.sin(2 * np.pi * 3.1 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t))
    x = x + 0.6 * bandpass(r.standard_normal(n).astype(np.float32), 150, 700)
    e = np.minimum(1, t / 0.1) * np.exp(-t * 1.6)
    return (x * e * amp).astype(np.float32)


def tanbur(m, notes, t0, amp=0.2, pan=0.2, low=False, step=1.0, dur=2.2):
    for deg, dt in notes:
        place(m, pluck_fast(shur(deg), dur, amp=amp), t0 + dt * step, pan=pan)
        if low and dt == 0:
            place(m, pluck_fast(shur(deg, -1), dur, amp=amp * 0.6), t0 + dt * step, pan=-pan)


def chirp(f0=3200, dur=0.13, amp=0.05):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.45 * t / dur)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / dur) ** 2
    return (s * amp).astype(np.float32)


def snort(amp=0.14, seed=0):
    r = np.random.default_rng(seed)
    n = int(0.55 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 250, 1100)
    e = np.minimum(1, t / 0.03) * np.exp(-t * 5) * (0.7 + 0.3 * np.sin(2 * np.pi * 28 * t))
    return (x * e * amp * 3).astype(np.float32)


def neigh(amp=0.1, seed=0):
    n = int(0.9 * SR); t = np.arange(n) / SR
    f = 700 + 300 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 2) - 300 * t
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.05, 0.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t))
    return bandpass((x * amp).astype(np.float32), 300, 3000)


def whoosh(dur=1.6, amp=0.12, seed=3):
    x = noise_bed(dur, amp=amp, lo=300, hi=3200, lfo=0.3, seed=seed)
    ramp = np.linspace(0, 1, len(x)) ** 2
    return x * ramp[:, None]


def gust(dur=1.4, amp=0.16, seed=5):
    """a sudden gust of wind: swells and dies"""
    x = noise_bed(dur, amp=amp, lo=200, hi=2600, lfo=0.8, seed=seed)
    n = len(x); t = np.arange(n) / SR
    return x * (np.sin(np.pi * t / (dur)) ** 1.5)[:, None]


def thud(amp=0.3, f0=70, seed=0):
    r = np.random.default_rng(seed)
    n = int(0.5 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * f0 * t * (1 + 0.5 * np.exp(-t * 30))) * np.exp(-t * 14)
    nz = lowpass(r.standard_normal(n).astype(np.float32), 700) * np.exp(-t * 25)
    return ((body + 0.6 * nz) * amp).astype(np.float32)


def steps(m, t0, t1, step=0.5, amp=0.05, seed=0, pan=0.0):
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        n = int(0.12 * SR); tt = np.arange(n) / SR
        x = lowpass(r.standard_normal(n).astype(np.float32), 1200) * np.exp(-tt * 35)
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t + r.uniform(-0.04, 0.04), pan=pan + r.uniform(-0.3, 0.3))
        t += step


def hooves(m, t0, t1, step=0.42, amp=0.07, pan=0.2, seed=0, gallop=False):
    r = np.random.default_rng(seed)
    t = t0
    beats = (0.0, 0.07, 0.15) if gallop else (0.0, 0.11)
    while t < t1:
        for k, dt in enumerate(beats):
            n = int(0.09 * SR); tt = np.arange(n) / SR
            x = bandpass(r.standard_normal(n).astype(np.float32), 300 if gallop else 500, 2600) * np.exp(-tt * 60)
            x += np.sin(2 * np.pi * (120 + 40 * k) * tt) * np.exp(-tt * 40) * (0.9 if gallop else 0.5)
            place(m, (x * amp * r.uniform(0.7, 1.1)).astype(np.float32), t + dt, pan=pan)
        t += step


def scrape(dur=0.6, amp=0.08, seed=0):
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 1200, 5000) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t)) * env(n, 0.05, 0.15)
    return (x * amp * 2).astype(np.float32)


def rustle(amp=0.04, dur=0.7, seed=0):
    """cloth, leaves and twigs being moved"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 1500, 6000) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * t)) * env(n, 0.1, 0.3)
    return (x * amp * 2).astype(np.float32)


def creak(dur=1.2, amp=0.08, seed=0):
    """a wooden door turning on its hinges"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = 180 + 60 * np.sin(2 * np.pi * 0.7 * t) + 40 * r.standard_normal(n).cumsum() / np.sqrt(n)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t)) * env(n, 0.1, 0.3)
    return bandpass((x * amp).astype(np.float32), 200, 2200)


def wings(m, t0, n=4, rate=0.16, amp=0.05, seed=0, pan=0.2):
    r = np.random.default_rng(seed)
    for k in range(n):
        k_ = int(0.12 * SR); tt = np.arange(k_) / SR
        x = bandpass(r.standard_normal(k_).astype(np.float32), 300, 1800) * np.sin(np.pi * tt / 0.12) ** 2
        place(m, (x * amp * (1 - 0.12 * k)).astype(np.float32), t0 + k * rate + r.uniform(0, 0.03), pan=pan + r.uniform(-0.3, 0.3))


def heartbeat(m, t0, t1, bpm=72, amp=0.35):
    t = t0
    while t < t1:
        place(m, drum(dur=0.4, f0=48, amp=amp, noise=0.05), t)
        place(m, drum(dur=0.35, f0=44, amp=amp * 0.7, noise=0.05), t + 0.22)
        t += 60 / bpm


def hiss(dur=1.0, amp=0.08, seed=0):
    """a snake's hiss: bright noise that swells and fades"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = highpass(r.standard_normal(n).astype(np.float32), 3200) * np.sin(np.pi * np.minimum(1, t / dur)) ** 0.8
    x = bandpass(x, 3000, 9000)
    return (x * amp * 2.2).astype(np.float32)


def crickets(m, t0, t1, amp=0.012, seed=0, rate=0.9):
    """night crickets: short trilled chirps far away"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        f = r.uniform(4200, 5200); d = r.uniform(0.18, 0.3)
        n = int(d * SR); tt = np.arange(n) / SR
        x = np.sin(2 * np.pi * f * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * r.uniform(28, 36) * tt))) * np.sin(np.pi * tt / d) ** 2
        place(m, (x * amp * r.uniform(0.5, 1.0)).astype(np.float32), t, pan=r.uniform(-0.7, 0.7))
        t += rate * r.uniform(0.5, 1.4)


def owl(amp=0.05):
    """a soft owl's hoot: hoo… hoo-hoo"""
    out = np.zeros(int(1.6 * SR), np.float32)
    for t0, d in ((0.0, 0.42), (0.75, 0.22), (1.05, 0.38)):
        n = int(d * SR); tt = np.arange(n) / SR
        f = 390 * (1 - 0.06 * tt / d)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.06, 0.15) * (1 + 0.06 * np.sin(2 * np.pi * 7 * tt))
        i = int(t0 * SR); out[i:i + n] += x
    return lowpass(out * amp, 1200)


def bleat(amp=0.06, seed=0, f0=520):
    """a goat's bleat: a shaky 'meh-eh-eh'"""
    r = np.random.default_rng(seed)
    d = 0.55; n = int(d * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.04 * r.standard_normal()) * (1 - 0.1 * t / d)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 11 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.25 * np.sin(4 * ph)) * am * env(n, 0.03, 0.15)
    return bandpass((x * amp).astype(np.float32), 400, 3200)


def grunt(amp=0.08, seed=0):
    """a camel's low grumble"""
    r = np.random.default_rng(seed)
    d = 0.8; n = int(d * SR); t = np.arange(n) / SR
    f = 95 + 15 * np.sin(2 * np.pi * 3 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 21 * t)) + 0.5 * lowpass(r.standard_normal(n).astype(np.float32), 500)
    return (lowpass(x.astype(np.float32), 900) * env(n, 0.08, 0.3) * amp).astype(np.float32)


def pour(dur=1.6, amp=0.05, seed=0):
    """milk poured into a bowl: a soft bubbling stream"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 500, 2400)
    bub = 0.6 + 0.4 * np.sin(2 * np.pi * (9 + 3 * np.sin(2 * np.pi * 1.3 * t)) * t)
    return (x * bub * env(n, 0.08, 0.3) * amp * 2).astype(np.float32)


def dig(amp=0.12, seed=0):
    """a spade cutting into earth and the earth thrown aside"""
    r = np.random.default_rng(seed)
    n = int(0.7 * SR); t = np.arange(n) / SR
    cut = bandpass(r.standard_normal(n).astype(np.float32), 900, 4000) * np.exp(-t * 18) * 0.8
    cut += np.sin(2 * np.pi * 160 * t) * np.exp(-t * 40) * 0.4
    toss = np.zeros(n, np.float32)
    i = int(0.32 * SR)
    m = n - i; tt = np.arange(m) / SR
    toss[i:] = lowpass(r.standard_normal(m).astype(np.float32), 1400) * np.exp(-tt * 9) * 0.7
    return ((cut + toss) * amp).astype(np.float32)


def whistle(dur=1.6, amp=0.06, f0=2400, f1=1500, seed=0):
    """an arrow in flight: a thin whistle falling in pitch, with a breath of air"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / dur)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    air = bandpass(r.standard_normal(n).astype(np.float32), 1200, 6000) * 0.6
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return ((tone * 0.6 + air) * e * amp).astype(np.float32)


def murmur(dur, amp=0.05, seed=0):
    """a crowd talking low"""
    return noise_bed(dur, amp=amp, lo=250, hi=900, lfo=1.8, seed=seed)


def laugh(dur=2.4, amp=0.1, seed=0, voices=5):
    """men laughing together: bursts of 'ha' at 4-6 a second"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for v in range(voices):
        rate = r.uniform(4.0, 6.0); f0 = r.uniform(110, 190); ph = r.uniform(0, 6.3)
        gate = np.maximum(0.0, np.sin(2 * np.pi * rate * t + ph)) ** 2 * np.exp(-t * r.uniform(0.3, 0.9))
        voice = np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * 2 * f0 * t) + 0.25 * np.sin(2 * np.pi * 3 * f0 * t)
        breath = bandpass(r.standard_normal(n).astype(np.float32), 600, 2600)
        out += (voice * 0.35 + breath * 0.8) * gate
    out = bandpass(out.astype(np.float32), 150, 3200)
    return (out / (np.abs(out).max() + 1e-6) * amp).astype(np.float32)


# ---- part 2: the forge, the bowstring, the eagle, the light of Spandarmad
def clang(amp=0.12, seed=0, f0=1900):
    """a hammer on hot iron at the anvil: a short metal ring with a hard knock"""
    r = np.random.default_rng(seed)
    n = int(0.9 * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.06 * r.random())
    ring = sum(w * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, w, d in ((1, 1.0, 7), (2.32, 0.5, 9), (3.9, 0.3, 13), (5.6, 0.15, 18)))
    k = int(0.03 * SR)
    knock = np.zeros(n, np.float32)
    knock[:k] = highpass(r.standard_normal(k).astype(np.float32), 1500) * np.exp(-np.arange(k) / SR * 120)
    low = np.sin(2 * np.pi * 180 * t) * np.exp(-t * 30)
    return ((ring * 0.5 + knock * 1.2 + low * 0.4) * amp).astype(np.float32)


def twang(amp=0.2, f0=98.0, seed=0):
    """a big bowstring plucked: a low string that drops a little in pitch, with a buzz"""
    n = int(1.4 * SR); t = np.arange(n) / SR
    f = f0 * (1 + 0.12 * np.exp(-t * 18))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph) + 0.12 * np.sign(np.sin(ph)) * np.exp(-t * 20)) * np.exp(-t * 3.2)
    x *= np.minimum(1, t / 0.004)
    return lowpass((x * amp).astype(np.float32), 2400)


def eagle_cry(amp=0.06, seed=0):
    """the high, thin scream of an eagle far up: a falling whistle with a rough edge, twice"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(1.6 * SR), np.float32)
    for k, (t0, dur, fa, fb) in enumerate(((0.0, 0.55, 3400, 2300), (0.7, 0.75, 3600, 2100))):
        n = int(dur * SR); t = np.arange(n) / SR
        f = fa + (fb - fa) * (t / dur) ** 0.7 + 90 * np.sin(2 * np.pi * 38 * t)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / dur) ** 0.6
        x += 0.3 * bandpass(r.standard_normal(n).astype(np.float32), 2000, 5000) * np.sin(np.pi * t / dur)
        i = int(t0 * SR); out[i:i + n] += x.astype(np.float32)
    return (out * amp).astype(np.float32)


def shimmer(m, t0, dur=3.0, amp=0.03, seed=0, base=880.0, pan=0.3):
    """the soft sparkle of a light from another world: many small high bells"""
    r = np.random.default_rng(seed)
    for k in range(int(dur * 5)):
        f = base * 2 ** (r.integers(0, 12) / 12) * (2 if r.random() < 0.3 else 1)
        place(m, bell(f, 2.0, amp * r.uniform(0.5, 1.0)), t0 + r.uniform(0, dur), pan=r.uniform(-pan, pan))


def flap(amp=0.1, seed=0, dur=0.9):
    """a cloak snatched by the wind: cloth flapping fast, then gone"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 300, 2600)
    e = (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (14 - 6 * t / dur) * t))) * np.exp(-t * 2.4) * np.minimum(1, t / 0.02)
    return (x * e * amp * 2).astype(np.float32)


# ---- part 3: the shot, the flight, the river, Tirgan
def splash(amp=0.1, seed=0, dur=0.7):
    """water thrown by hand: a bright wet burst, then droplets falling back"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 700, 7000) * np.exp(-t * 9) * np.minimum(1, t / 0.01)
    drops = np.zeros(n, np.float32)
    for k in range(14):
        i = int(r.uniform(0.12, dur - 0.08) * SR); m = int(0.03 * SR); tt = np.arange(m) / SR
        f = r.uniform(900, 2600)
        drops[i:i + m] += (np.sin(2 * np.pi * f * tt * (1 + 2.5 * tt)) * np.exp(-tt * 140) * r.uniform(0.2, 0.6)).astype(np.float32)
    return ((x * 1.4 + drops) * amp).astype(np.float32)


def kids_laugh(dur=2.0, amp=0.06, seed=0, voices=3):
    """children laughing and shrieking with joy: quick high bursts"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for v in range(voices):
        rate = r.uniform(5.0, 7.0); f0 = r.uniform(300, 430); ph = r.uniform(0, 6.3)
        gate = np.maximum(0.0, np.sin(2 * np.pi * rate * t + ph)) ** 2 * np.exp(-t * r.uniform(0.4, 1.0))
        f = f0 * (1 + 0.08 * np.sin(2 * np.pi * 1.3 * t + ph))
        voice = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        breath = bandpass(r.standard_normal(n).astype(np.float32), 1200, 4500)
        out += (voice * 0.4 + breath * 0.6) * gate
    out = bandpass(out.astype(np.float32), 250, 5000)
    return (out / (np.abs(out).max() + 1e-6) * amp).astype(np.float32)


def river(dur, amp=0.04, seed=0):
    """a wide river flowing: a low rush with small lapping waves"""
    return noise_bed(dur, amp=amp, lo=120, hi=1400, lfo=0.25, seed=seed)


def thunk(amp=0.25, seed=0):
    """an arrow striking deep into a tree: a hard wooden knock and a short quiver"""
    r = np.random.default_rng(seed)
    n = int(0.8 * SR); t = np.arange(n) / SR
    knock = np.sin(2 * np.pi * 210 * t * (1 + 0.3 * np.exp(-t * 60))) * np.exp(-t * 28)
    crack = highpass(r.standard_normal(n).astype(np.float32), 1800) * np.exp(-t * 70)
    quiver = np.sin(2 * np.pi * 34 * t) * np.sin(2 * np.pi * 420 * t) * np.exp(-t * 6) * 0.25
    return ((knock + 0.5 * crack + quiver) * amp).astype(np.float32)


# ---- Leyli part 3: the battles of Nawfal (a war horn, men shouting, metal clashing, the din of a battle far away)
def horn(dur=2.4, amp=0.1, f0=73.4, seed=0):
    """a long low war horn: a brassy tone that swells, bends up a little at the start and fades"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 - 0.04 * np.exp(-t * 6)) * (1 + 0.003 * np.sin(2 * np.pi * 4.6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(w * np.sin(m * ph) for m, w in ((1, 1.0), (2, 0.7), (3, 0.5), (4, 0.32), (5, 0.2), (6, 0.12), (7, 0.07)))
    x = lowpass(x.astype(np.float32), 1600) + 0.05 * bandpass(r.standard_normal(n).astype(np.float32), 300, 2000)
    e = np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.8).clip(0, 1)
    return (x * e * amp / 2.2).astype(np.float32)


def war_cry(dur=2.0, amp=0.1, seed=0, voices=8):
    """many men shouting together as they charge: rising open vowels and breath"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for v in range(voices):
        f0 = r.uniform(120, 210); st = r.uniform(0, 0.4)
        f = f0 * (1 + 0.18 * np.clip((t - st) / 0.6, 0, 1)) * (1 + 0.02 * np.sin(2 * np.pi * r.uniform(4, 7) * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        voice = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.45 * np.sin(3 * ph) + 0.25 * np.sin(4 * ph)
        g = np.clip((t - st) / 0.15, 0, 1) * np.clip((dur - t) / 0.5, 0, 1)
        out += voice.astype(np.float32) * g * r.uniform(0.6, 1.0)
    out = bandpass(out, 200, 2600) + 0.5 * bandpass(r.standard_normal(n).astype(np.float32), 500, 3000) * np.clip(t / 0.3, 0, 1)
    return (out / (np.abs(out).max() + 1e-6) * amp).astype(np.float32)


def clash(amp=0.1, seed=0):
    """metal striking metal (lance on shield, sword on helmet): a bright knock and a short ring"""
    r = np.random.default_rng(seed)
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = 2100 + 500 * r.random()
    ring = sum(w * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, w, d in ((1, 1.0, 9), (1.48, 0.6, 12), (2.73, 0.35, 16)))
    k = int(0.02 * SR)
    hit = np.zeros(n, np.float32)
    hit[:k] = highpass(r.standard_normal(k).astype(np.float32), 2500) * np.exp(-np.arange(k) / SR * 150)
    return ((ring * 0.45 + hit * 1.3) * amp).astype(np.float32)


def battle(m, t0, t1, amp=1.0, seed=0, far=False):
    """the din of a battle from t0 to t1: a roar of men and hooves, clashes at random, shouts now and then; far=True: muffled"""
    r = np.random.default_rng(seed)
    dur = t1 - t0
    roar = noise_bed(dur, amp=0.05 * amp, lo=150, hi=1100 if not far else 600, lfo=1.2, seed=seed)
    place(m, roar, t0)
    hooves(m, t0, t1, step=0.33, amp=(0.05 if not far else 0.02) * amp, pan=0.0, seed=seed + 1, gallop=True)
    t = t0 + r.uniform(0.1, 0.4)
    while t < t1 - 0.3:
        c = clash(amp=(0.07 if not far else 0.02) * amp * r.uniform(0.5, 1.0), seed=int(t * 10) + seed)
        if far:
            c = lowpass(c, 1800)
        place(m, c, t, pan=r.uniform(-0.6, 0.6))
        t += r.uniform(0.25, 0.7) if not far else r.uniform(0.5, 1.2)
    t = t0 + 0.5
    while t < t1 - 1.0:
        w = war_cry(r.uniform(1.0, 1.6), amp=(0.05 if not far else 0.018) * amp, seed=int(t * 7) + seed, voices=5)
        if far:
            w = lowpass(w, 900)
        place(m, w, t, pan=r.uniform(-0.5, 0.5))
        t += r.uniform(1.6, 3.0)



# ---- Khosrow & Shirin, part 1
def strike(amp=0.3, seed=0):
    """an iron pick striking hard rock: a sharp crack, a stony knock, chips falling"""
    r = np.random.default_rng(seed)
    n = int(1.0 * SR); t = np.arange(n) / SR
    crack = highpass(r.standard_normal(n).astype(np.float32), 2500) * np.exp(-t * 90)
    knock = np.sin(2 * np.pi * 140 * t * (1 + 0.4 * np.exp(-t * 40))) * np.exp(-t * 22)
    ring = np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 30) * 0.25
    chips = np.zeros(n, np.float32)
    for k in range(10):
        i = int(r.uniform(0.05, 0.7) * SR); m = int(0.02 * SR); tt = np.arange(m) / SR
        chips[i:i + m] += (bandpass(r.standard_normal(m).astype(np.float32), 2000, 7000) * np.exp(-tt * 200) * r.uniform(0.1, 0.35)).astype(np.float32)
    return ((crack * 1.2 + knock + ring + chips) * amp).astype(np.float32)


def falcon(amp=0.05, seed=0):
    """a falcon's thin, falling cry: kek-kek-kek"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(0.9 * SR), np.float32)
    for k in range(4):
        n = int(0.11 * SR); tt = np.arange(n) / SR
        f = 2600 - 900 * tt / 0.11 + r.uniform(-80, 80)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.11) ** 1.5
        i = int(k * 0.18 * SR)
        out[i:i + n] += (x * (1 - 0.15 * k)).astype(np.float32)
    return (out * amp).astype(np.float32)


# ================================================================ Hasan Kachal
D4 = 293.66


def mahur(deg, octave=0):
    """the Mahur scale on D (like a major scale): a bright, cheerful mode for the comic folk tale"""
    cents = [0, 200, 400, 500, 700, 900, 1100]
    o, d = divmod(deg, 7)
    return 146.83 * 2 ** ((cents[d] + 1200 * (o + octave)) / 1200)


# Hasan's theme: a cheeky little tune that skips up and tumbles down, (degree, beat)
HTHEME = [(0, 0.0), (2, 0.5), (4, 1.0), (4, 1.5), (5, 1.75), (4, 2.0), (2, 2.5), (3, 3.0), (1, 3.5), (0, 4.0)]
# the div's figure: heavy low steps down
DTHEME = [(0, 0.0), (-1, 1.0), (-2, 2.0), (-3, 3.0), (-5, 4.0)]


def tar(m, notes, t0, amp=0.18, pan=0.15, step=0.5, octave=1, dur=1.4, low=False):
    """a plucked lute (tar) playing (degree, beat) in Mahur; low=True doubles the first note an octave down"""
    for k, (deg, dt) in enumerate(notes):
        place(m, pluck_fast(mahur(deg, octave), dur, amp=amp), t0 + dt * step, pan=pan)
        if low and k == 0:
            place(m, pluck_fast(mahur(deg, octave - 1), dur, amp=amp * 0.6), t0 + dt * step, pan=-pan)


def tombak_hit(amp=0.2, low=True, seed=0):
    """one stroke of a goblet drum: a deep 'tom' or a sharp 'bak'"""
    r = np.random.default_rng(seed)
    if low:
        return drum(dur=0.45, f0=78, amp=amp, noise=0.12)
    n = int(0.12 * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 900, 4200) * np.exp(-t * 45)
    return (x * amp * 1.4 + np.sin(2 * np.pi * 330 * t) * np.exp(-t * 40) * amp * 0.5).astype(np.float32)


def daf_beat(m, t0, t1, beat=0.5, amp=0.12, seed=0):
    """a bouncy folk rhythm: tom . bak bak tom . bak . (eighths of `beat` seconds)"""
    pat = [(0, True), (1, False), (1.5, False), (2, True), (3, False)]
    t = t0; k = 0
    while t < t1:
        for dt, low in pat:
            if t + dt * beat < t1:
                place(m, tombak_hit(amp * (1.0 if low else 0.7), low, seed + k), t + dt * beat, pan=0.1 if low else -0.1)
                k += 1
        t += 4 * beat


def snore(amp=0.08, seed=0):
    """a comic snore: a rattling breath in (a low buzz), then a soft whistling breath out"""
    r = np.random.default_rng(seed)
    n1 = int(1.1 * SR); t1 = np.arange(n1) / SR
    buzz = (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 28 * t1))) * lowpass(r.standard_normal(n1).astype(np.float32), 600)
    buzz += 0.5 * np.sin(2 * np.pi * (70 + 10 * t1) * t1) * (0.5 + 0.5 * np.sin(2 * np.pi * 28 * t1))
    buzz *= np.sin(np.pi * t1 / 1.1) ** 0.8
    n2 = int(0.9 * SR); t2 = np.arange(n2) / SR
    f = 900 - 300 * t2
    wh = 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t2 / 0.9) ** 2
    wh += 0.4 * bandpass(r.standard_normal(n2).astype(np.float32), 400, 2000) * np.sin(np.pi * t2 / 0.9) ** 2
    out = np.concatenate([buzz, np.zeros(int(0.1 * SR), np.float32), wh])
    return (out * amp).astype(np.float32)


def roar(dur=1.8, amp=0.3, seed=0):
    """a huge monster's roar: a growling low noise with a falling throat tone"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = 110 - 40 * t / dur
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)
    growl = 0.6 + 0.4 * np.sin(2 * np.pi * 34 * t + 2 * np.sin(2 * np.pi * 3 * t))
    nz = bandpass(r.standard_normal(n).astype(np.float32), 90, 1100)
    e = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.6).clip(0, 1)
    return ((tone * 0.7 + nz * 1.2) * growl * e * amp).astype(np.float32)


def rooster(amp=0.06, seed=0):
    """a rooster's crow: four rising and falling harmonic calls"""
    out = []
    for f0, d, rise in ((620, 0.16, 1.2), (700, 0.14, 1.1), (760, 0.22, 1.15), (680, 0.55, 0.75)):
        n = int(d * SR); t = np.arange(n) / SR
        f = f0 * (1 + (rise - 1) * np.sin(np.pi * t / d))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph) + 0.2 * np.sin(4 * ph)
        x *= (0.7 + 0.3 * np.sin(2 * np.pi * 45 * t)) * np.sin(np.pi * t / d) ** 0.6
        out += [x, np.zeros(int(0.03 * SR))]
    return (np.concatenate(out) * amp * 0.5).astype(np.float32)


def cluck(amp=0.05, seed=0):
    """a hen's short cluck"""
    r = np.random.default_rng(seed)
    n = int(0.11 * SR); t = np.arange(n) / SR
    f = 520 * (1 + 0.3 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * bandpass(r.standard_normal(n).astype(np.float32), 600, 2400)
    return (x * np.exp(-t * 26) * amp).astype(np.float32)


def whirr(dur, amp=0.03, rate=1.3, seed=0):
    """a wooden spinning wheel turning: a soft swish each turn and a little creak of the axle"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    sw = bandpass(r.standard_normal(n).astype(np.float32), 300, 2400) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 2
    out = sw * 0.6
    k = 0.0
    while k < dur - 0.2:
        m_ = int(0.09 * SR); tt = np.arange(m_) / SR
        c = np.sin(2 * np.pi * (380 + 60 * r.random()) * tt) * np.exp(-tt * 30) * 0.4
        i = int(k * SR); out[i:i + m_] += c[: max(0, min(m_, n - i))]
        k += 1 / rate
    e = np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.3).clip(0, 1)
    return (out * e * amp).astype(np.float32)


def slam(amp=0.3, seed=0):
    """a wooden door slammed shut: a hard knock, a rattle of the planks, a low thump"""
    r = np.random.default_rng(seed)
    n = int(0.7 * SR); t = np.arange(n) / SR
    k = np.sin(2 * np.pi * 85 * t) * np.exp(-t * 18) + 0.6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    nz = bandpass(r.standard_normal(n).astype(np.float32), 200, 3000) * np.exp(-t * 22)
    rattle = bandpass(r.standard_normal(n).astype(np.float32), 800, 4000) * (np.sin(2 * np.pi * 31 * t) > 0.6) * np.exp(-t * 9) * 0.4
    return ((k + nz * 0.8 + rattle) * amp).astype(np.float32)


def boom_step(amp=0.5, seed=0):
    """a giant's footstep: a deep thud that shakes the ground, a rumble, twigs and leaves trembling"""
    r = np.random.default_rng(seed)
    n = int(1.4 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 42 * t * (1 + 0.8 * np.exp(-t * 20))) * np.exp(-t * 4.5)
    rum = lowpass(r.standard_normal(n).astype(np.float32), 160) * np.exp(-t * 3) * 1.5
    tw = bandpass(r.standard_normal(n).astype(np.float32), 2000, 6000) * np.exp(-((t - 0.25) / 0.2) ** 2) * 0.15
    return ((body + rum + tw) * amp).astype(np.float32)


def gulp(amp=0.05, seed=0):
    """a comic gulp: a soft swallow and a little 'glk'"""
    r = np.random.default_rng(seed)
    n = int(0.32 * SR); t = np.arange(n) / SR
    x = lowpass(r.standard_normal(n).astype(np.float32), 500) * np.exp(-((t - 0.08) / 0.05) ** 2)
    f = 300 + 500 * np.clip((t - 0.15) / 0.1, 0, 1)
    g = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-((t - 0.2) / 0.04) ** 2) * 0.5
    return ((x * 4 + g) * amp).astype(np.float32)


def twinkle(amp=0.03):
    """a bald head catching the light: a quick high sparkle"""
    a = bell(2600, 0.9, amp)
    b = np.pad(bell(3900, 0.8, amp * 0.7), (int(0.07 * SR), 0))
    n = max(len(a), len(b))
    return (np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))).astype(np.float32)


def yawn_tone(dur=1.2, amp=0.05, f0=520, f1=260):
    """a comic sliding note (a lazy yawn, a sigh): a soft tone gliding down"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return (x * np.sin(np.pi * t / dur) ** 1.5 * amp).astype(np.float32)


# ================================================================ Mah Pishani
def esfahan(deg, octave=0):
    """the Bayat-e Esfahan scale on D (like a harmonic minor): sweet and sad, a lullaby's mode"""
    cents = [0, 200, 300, 500, 700, 800, 1100]
    o, d = divmod(deg, 7)
    return 146.83 * 2 ** ((cents[d] + 1200 * (o + octave)) / 1200)


# the girl's theme: a lullaby that falls gently and turns back up, (degree, beat)
MTHEME = [(4, 0.0), (3, 0.5), (2, 1.0), (3, 1.5), (4, 2.0), (5, 2.5), (4, 3.0), (2, 3.75), (1, 4.25), (0, 5.0)]
# Molla Baji's figure: a sly little turn up and down a semitone, low (degree, beat)
BTHEME = [(4, 0.0), (5, 0.33), (4, 0.66), (6, 1.0), (5, 1.5), (4, 2.0)]


def santur(m, notes, t0, amp=0.14, pan=0.2, step=0.5, octave=1, dur=1.6, double=True):
    """a hammered dulcimer: each note struck twice quickly (a light tremolo), bright and ringing"""
    for k, (deg, dt) in enumerate(notes):
        f = esfahan(deg, octave)
        place(m, pluck_fast(f, dur, amp=amp), t0 + dt * step, pan=pan)
        place(m, pluck_fast(f * 2, dur * 0.6, amp=amp * 0.18), t0 + dt * step, pan=-pan)
        if double:
            place(m, pluck_fast(f, dur * 0.8, amp=amp * 0.55), t0 + dt * step + 0.09, pan=pan * 0.5)


def ney_e(m, notes, t0, amp=0.06, octave=1, pan=-0.15, step=1.0):
    """the ney in Esfahan: notes (scale degree, start, length) in beats of `step` seconds"""
    for k, (deg, st, ln) in enumerate(notes):
        place(m, ney_note(esfahan(deg, octave), ln * step + 0.3, amp=amp, seed=k + int(t0)), t0 + st * step, pan=pan)


def jingle(amp=0.03, seed=0, n=5):
    """gold bangles clinking on a wrist: a few small bright bells close together"""
    r = np.random.default_rng(seed)
    out = np.zeros(int(0.9 * SR), np.float32)
    for k in range(n):
        b = bell(r.uniform(2600, 4200), 0.6, amp * r.uniform(0.5, 1.0))
        i = int(r.uniform(0, 0.25) * SR)
        out[i:i + len(b)] += b[:len(out) - i]
    return out


def coo(amp=0.03, seed=0):
    """a pigeon's soft 'croo-oo'"""
    r = np.random.default_rng(seed)
    n = int(0.9 * SR); t = np.arange(n) / SR
    f = 420 + 40 * np.sin(np.pi * t / 0.9) - 60 * (t > 0.45)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t))
    e = np.sin(np.pi * np.minimum(1, t / 0.4)) ** 2 * (t < 0.4) + np.sin(np.pi * np.clip((t - 0.45) / 0.45, 0, 1)) ** 2 * (t >= 0.45)
    return (lowpass(x.astype(np.float32), 1400) * e * amp).astype(np.float32)


def loom_beat(m, t0, t1, every=1.1, amp=0.06, seed=0, pan=-0.3):
    """the weaver's heavy comb beating the weft down: a double wooden thud, again and again"""
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        for dt, a in ((0.0, 1.0), (0.16, 0.7)):
            n = int(0.18 * SR); tt = np.arange(n) / SR
            x = np.sin(2 * np.pi * 150 * tt) * np.exp(-tt * 40) + bandpass(r.standard_normal(n).astype(np.float32), 300, 2000) * np.exp(-tt * 70) * 0.6
            place(m, (x * amp * a).astype(np.float32), t + dt, pan=pan)
        t += every * r.uniform(0.9, 1.1)


def moo(amp=0.08, seed=0, dur=1.8):
    """a cow's soft, warm low: a deep voice that swells and falls, with breath"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    f = 118 + 22 * np.sin(np.pi * np.minimum(1, t / (dur * 0.7))) - 12 * (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph) + 0.2 * np.sin(4 * ph)
    x = lowpass(x.astype(np.float32), 900) + 0.15 * bandpass(r.standard_normal(n).astype(np.float32), 200, 1200)
    e = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.5).clip(0, 1)
    return (x * e * amp).astype(np.float32)


def lid_scrape(amp=0.05, seed=0, dur=0.5):
    """a heavy wooden lid dragged off a clay rim"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(r.standard_normal(n).astype(np.float32), 400, 2600) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t))
    return (x * np.sin(np.pi * t / dur) * amp * 2).astype(np.float32)


def deep_splash(amp=0.12, seed=0):
    """something falling into deep liquid in a jar: a hollow plunge, then sloshing that dies away"""
    r = np.random.default_rng(seed)
    n = int(1.6 * SR); t = np.arange(n) / SR
    plunge = bandpass(r.standard_normal(n).astype(np.float32), 200, 2400) * np.exp(-t * 7) * np.minimum(1, t / 0.008)
    body = np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 6)) * t) * np.exp(-t * 5) * 0.6
    slosh = bandpass(r.standard_normal(n).astype(np.float32), 300, 1400) * (0.5 + 0.5 * np.sin(2 * np.pi * 3.2 * t)) * np.exp(-t * 2.2) * 0.35
    x = lowpass((plunge + body + slosh).astype(np.float32), 3000)
    return (x * amp).astype(np.float32)


def lid_thud(amp=0.3, seed=0):
    """a heavy wooden lid dropping shut on a clay jar: a deep hollow knock, a short rattle"""
    r = np.random.default_rng(seed)
    n = int(0.8 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 12) + 0.5 * np.sin(2 * np.pi * 230 * t) * np.exp(-t * 20)
    hit = bandpass(r.standard_normal(n).astype(np.float32), 300, 2500) * np.exp(-t * 50)
    rattle = bandpass(r.standard_normal(n).astype(np.float32), 800, 3000) * (np.sin(2 * np.pi * 17 * t) > 0.6) * np.exp(-t * 9) * 0.2
    return ((body + hit * 0.7 + rattle) * amp).astype(np.float32)


def clap(amp=0.05, seed=0):
    """one hand clap"""
    r = np.random.default_rng(seed)
    n = int(0.12 * SR); t = np.arange(n) / SR
    return (bandpass(r.standard_normal(n).astype(np.float32), 900, 4500) * np.exp(-t * 60) * amp * 3).astype(np.float32)


def claps(m, t0, t1, beat=0.48, amp=0.05, seed=0, people=4):
    r = np.random.default_rng(seed)
    t = t0
    while t < t1:
        for p in range(people):
            place(m, clap(amp * r.uniform(0.6, 1.0), seed=int(t * 100) + p), t + r.uniform(-0.02, 0.03), pan=r.uniform(-0.5, 0.5))
        t += beat


def trill(amp=0.03, seed=0, dur=1.4):
    """a joyful trill far off (kel): a high wavering voice"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = 980 + 120 * np.sign(np.sin(2 * np.pi * 9 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return (lowpass(x.astype(np.float32), 2600) * np.sin(np.pi * t / dur) ** 0.5 * amp).astype(np.float32)


def sob(m, t, amp=0.02, seed=0, n=3, pan=0.05):
    """a few soft breaths caught in crying"""
    r = np.random.default_rng(seed)
    for k in range(n):
        d = r.uniform(0.18, 0.3)
        nn = int(d * SR); tt = np.arange(nn) / SR
        x = bandpass(r.standard_normal(nn).astype(np.float32), 500, 2400) * np.sin(np.pi * tt / d) ** 2
        place(m, (x * amp * r.uniform(0.6, 1.0)).astype(np.float32), t + k * r.uniform(0.32, 0.45), pan=pan)


def murmur_kids(dur, amp=0.02, seed=0):
    """girls reciting softly together in a school room: a soft, rising and falling hum of young voices"""
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for k in range(5):
        f0 = r.uniform(230, 300)
        f = f0 * (1 + 0.06 * np.sin(2 * np.pi * r.uniform(0.6, 1.1) * t + r.uniform(0, 6)))
        syl = (0.5 + 0.5 * np.sin(2 * np.pi * r.uniform(3.5, 4.5) * t + r.uniform(0, 6))) ** 2
        x += (np.sin(2 * np.pi * np.cumsum(f) / SR) * syl).astype(np.float32)
    x = lowpass(x, 1600) * np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6).clip(0, 1)
    return (x * amp).astype(np.float32)
