"""python mixer.py CLIP   Voice + light music that ducks under it + quiet scene sounds."""
import os, sys, subprocess, json; os.environ['SIDE'] = '2d'
from base import *
import soundfile as sf, librosa
name = sys.argv[1]; clip, tl = load(name); WD = f'{ROOT}/work/{name}'; SR = 48000; END = tl.end; N = int(SR * END); seed = getattr(clip, 'SEED', 1); rng = np.random.default_rng(seed + 10); T_ = np.arange(N) / SR; db = lambda v: 10 ** (v / 20)
def filt(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if hi: g /= np.sqrt(1 + (f / hi) ** 6)
    if lo: g *= (f / lo) ** 3 / np.sqrt(1 + (f / lo) ** 6)
    return np.fft.irfft(X * g, len(x))
def put(b, s, t, g=1., pan=0.):
    i = max(0, int(t * SR)); s = s[:max(0, len(b) - i)]; b[i:i + len(s), 0] += s * g * np.cos((pan + 1) * np.pi / 4) * 1.414; b[i:i + len(s), 1] += s * g * np.sin((pan + 1) * np.pi / 4) * 1.414
v = np.zeros(N)
for i, (_, t, _) in enumerate(tl.lines): x, sr = sf.read(f'{WD}/v/{i:02d}.wav'); x = librosa.resample(x, orig_sr=sr, target_sr=SR); a = int(t * SR); x = x[:max(0, N - a)]; v[a:a + len(x)] += x
sf.write(WD + '/v_raw.wav', v / np.abs(v).max() * .8, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', WD + '/v_raw.wav', '-af', 'highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3300:t=q:w=1.1:g=2.5,equalizer=f=9500:t=q:w=1:g=1.5,acompressor=threshold=-21dB:ratio=2.6:attack=6:release=110:makeup=2.5,alimiter=limit=.9', WD + '/v_fx.wav'], check=True)
v, _ = sf.read(WD + '/v_fx.wav'); v = np.pad(v[:N], (0, max(0, N - len(v)))); sp = np.abs(v) > .02; v *= db(-17.) / np.sqrt((v[sp] ** 2).mean()); env = np.clip(np.sqrt(np.maximum(0, filt(v ** 2, None, 5))) / db(-22), 0, 1)
hz = lambda m: 440 * 2 ** ((m - 69) / 12); mu = np.zeros((N + SR * 3, 2)); bpm, tr = ((100, 0), (94, -3), (104, 2), (97, -5), (92, 4))[seed % 5]; beat = 60 / bpm; bar = 4 * beat
CH = (((48, (60, 64, 67, 74)), (43, (59, 62, 67, 74)), (45, (60, 64, 69, 76)), (41, (60, 65, 69, 72))), ((45, (60, 64, 69, 71)), (41, (60, 65, 69, 76)), (48, (60, 64, 67, 71)), (43, (59, 62, 67, 74))), ((48, (59, 64, 67, 71)), (45, (60, 64, 67, 72)), (50, (60, 65, 69, 77)), (43, (59, 65, 67, 74))))[seed % 3]; PT = ((0, 2, 1, 3, 2, 3, 1, 2), (0, 1, 2, 3, 2, 1, 3, 1), (0, 3, 1, 2, 0, 3, 2, 1))[seed % 3]
def tone(f, d, h, a=.004, dec=None, rel=.06, det=0.): t = np.arange(int(SR * d)) / SR; s = sum(g * np.sin(2 * np.pi * f * (k + 1) * (1 + det) * t) for k, g in enumerate(h) if f * (k + 1) < 12000); return s * np.minimum(1, t / a) * np.minimum(1, (d - t) / rel) * (np.exp(-t / dec) if dec else 1)
for b in range(int(np.ceil(END / bar)) + 1):
    root, ch = CH[b % 4]; t0 = b * bar
    for m in ch:
        for d in (-.002, .002): put(mu, tone(hz(m - 12 + tr), bar + 1., [1 / (q + 1) ** 2 for q in range(6)], a=.7, rel=1., det=d), max(0, t0 - .1), .030, -.7 if d < 0 else .7)
    for q in (0, 2.5): put(mu, tone(hz(root + tr), 1.2, [1, .30, .08], a=.012, dec=.60), t0 + q * beat, .13)
    for i, p in enumerate(PT):
        if b == 0 and i < 2: continue
        s = tone(hz(ch[p] + 12 + tr), 1., [1, .0, .22, .0, .05], a=.002, dec=.17); tt = t0 + i * beat / 2; put(mu, s, tt, .070 * (1.2 if i % 4 == 0 else .85), -.35 if i % 2 else .35); put(mu, s, tt + beat * .75, .020, .7 if i % 2 else -.7)
    if b >= 2:
        for i in range(8): x = rng.normal(size=int(SR * .06)); put(mu, filt(x, 6500) * np.exp(-np.arange(len(x)) / SR / .014), t0 + i * beat / 2, .020 if i % 2 else .011, .25)
        for q in (0, 2): t = np.arange(int(SR * .25)) / SR; put(mu, np.sin(2 * np.pi * (50 * t + 2.4 * (1 - np.exp(-t / .04)))) * np.exp(-t / .09), t0 + q * beat, .15)
m_ = int(SR * 1.3); ir = [filt(np.random.default_rng(s).normal(size=m_), 200, 5000) * np.exp(-np.arange(m_) / SR / .33) for s in (1, 2)]; wet = np.stack([np.fft.irfft(np.fft.rfft(mu[:, k], len(mu) + m_) * np.fft.rfft(ir[k] / np.sqrt((ir[k] ** 2).sum()), len(mu) + m_))[:len(mu)] for k in (0, 1)], 1); mu = (mu + .22 * wet)[:N]; mu *= db(-25.5) / np.sqrt((mu ** 2).mean()); mu *= (1 - .52 * env)[:, None] * (np.clip(T_ / .5, 0, 1) * np.clip((END - T_) / 1.1, 0, 1))[:, None]
fx = np.zeros((N, 2))
def rumble(t, d=2., g=.3, *_): n = int(SR * d); x = rng.normal(size=n); u = np.arange(n) / SR; e = np.minimum(1, u / .12) * np.exp(-u / (d * .33)); y = filt(x, 28, 130); y /= np.abs(y).max(); z = filt(rng.normal(size=n), 350, 1500) * (filt(rng.normal(size=n), None, 18) > .0); z /= np.abs(z).max(); put(fx, (y + .16 * z) * e, t, g)
def noise_(t, d, lo, hi, g, a=.4): n = int(SR * d); u = np.arange(n) / SR; x = filt(rng.normal(size=n), lo, hi); x /= np.sqrt((x ** 2).mean()); put(fx, x * np.clip(u / a, 0, 1) * np.clip((d - u) / a, 0, 1), t, db(g))
def blip(t, f=600, g=-29, pan=0.): u = np.arange(int(SR * .11)) / SR; put(fx, np.sin(2 * np.pi * (f * u + f * .9 * u * u)) * np.minimum(1, u / .003) * np.exp(-u / .028), t, db(g), pan)
def whoosh(t, d=1., g=-35): n = int(SR * d); u = np.linspace(0, 1, n); x = filt(rng.normal(size=n), 250, 1100); x /= np.sqrt((x ** 2).mean()); put(fx, x * np.sin(np.pi * u) ** 2, t, db(g))
def drill(t, d, g=-36): n = int(SR * d); u = np.arange(n) / SR; x = (np.sign(np.sin(2 * np.pi * 47 * u)) * .5 + rng.normal(size=n) * .5) * (.8 + .2 * np.sin(2 * np.pi * 9 * u)); x = filt(x, 60, 420); x /= np.sqrt((x ** 2).mean()); put(fx, x * np.clip(u / .15, 0, 1) * np.clip((d - u) / .25, 0, 1), t, db(g))
lv = lambda g, o=-29.5: g if g <= 0 else 20 * np.log10(g) + o            # a level above 0 is meant as a share (0.3 = about -40 dB), below 0 it is dB
KIND = dict(rumble=rumble, rain=lambda t, d, g=-41: noise_(t, d, 1200, 7000, lv(g), .6), water=lambda t, d, g=-40: noise_(t, d, 300, 2600, lv(g)), pop=blip, whoosh=whoosh, drill=lambda t, d, g=-36: drill(t, d, lv(g, -25.5)))
for q in tl.sfx: KIND[q[0]](*q[1:])
for _, _, s, d in tl.moves: whoosh(s, d)
y = v[:, None] + mu + fx * (1 - .25 * env)[:, None]; sf.write(WD + '/mix_raw.wav', np.clip(y, -1, 1), SR, subtype='PCM_24'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', WD + '/mix_raw.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', WD + '/mix.wav'], check=True); print('mix ok, peak', round(float(np.abs(y).max()), 2))
