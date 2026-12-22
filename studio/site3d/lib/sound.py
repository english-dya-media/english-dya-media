"""Sound for site3d clips, made from nothing but numbers: a small set of instruments, a mixer with buses, a reverb and the
loudness tools. A clip's own music.py arranges them; nothing here is recorded or sampled."""
import re, subprocess
import numpy as np
from scipy import signal

SR = 48000
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)                        # MIDI note number -> Hz
tt = lambda d: np.arange(int(d * SR)) / SR
_sos = lambda kind, fc, order: signal.butter(order, fc, kind, fs=SR, output='sos')
lp = lambda x, fc, order=2: signal.sosfilt(_sos('low', fc, order), x, axis=0)
hp = lambda x, fc, order=2: signal.sosfilt(_sos('high', fc, order), x, axis=0)
bp = lambda x, f1, f2, order=2: signal.sosfilt(_sos('band', [f1, f2], order), x, axis=0)
saw = lambda f, t, ph=0.0: 2 * ((f * t + ph) % 1.0) - 1
CHORD = {                                                          # bass note, then the notes of the chord (MIDI numbers); all in D minor / F major
    'Dm9': (38, [62, 65, 69, 72, 76]), 'Bb': (34, [62, 65, 69, 70, 74]), 'F': (41, [60, 64, 65, 69, 72]), 'C': (36, [60, 62, 64, 67, 72]),
    'Gm9': (43, [62, 65, 69, 70, 74]), 'A': (45, [61, 64, 67, 69, 76]), 'Fadd9': (41, [60, 65, 67, 69, 72, 77]),
}

class Mixer:
    def __init__(self, dur, buses, seed=7, tail=4.0):
        self.n = int(round(SR * dur)); self.dur = dur; self.rng = np.random.default_rng(seed); self.bus = {k: np.zeros((self.n + int(tail * SR), 2)) for k in buses}
    def put(self, bus, x, t, gain=1.0, pan=0.0):
        """add a sound (mono or stereo) to a bus at time t"""
        i = int(round(t * SR)); b = self.bus[bus]
        if i < 0: x = x[-i:]; i = 0
        n = min(len(x), len(b) - i)
        if n <= 0: return
        if x.ndim == 1: b[i:i + n, 0] += x[:n] * gain * np.cos((pan + 1) * np.pi / 4); b[i:i + n, 1] += x[:n] * gain * np.sin((pan + 1) * np.pi / 4)
        else: b[i:i + n] += x[:n] * gain
    def noise(self, n): return self.rng.standard_normal(n)
    # ---------- instruments ----------
    def pad(self, notes, dur, cutoff):
        t = tt(dur + 1.0); e = np.minimum(1, t / 0.45) * np.clip((dur + 1.0 - t) / 1.0, 0, 1); out = np.zeros((len(t), 2))
        for m in notes:
            for cents, pan in ((-8, -0.75), (0, 0.0), (8, 0.75)):
                x = lp(saw(hz(m) * 2 ** (cents / 1200), t, self.rng.random()), cutoff, 4) * e
                out[:, 0] += x * np.cos((pan + 1) * np.pi / 4); out[:, 1] += x * np.sin((pan + 1) * np.pi / 4)
        return out / len(notes)
    def mallet(self, m, vel=1.0):                                  # a marimba-like note: partials 1, 4 and 10
        t = tt(1.1); f = hz(m)
        x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.26) + 0.4 * vel * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.055) + 0.1 * vel * np.sin(2 * np.pi * 10 * f * t) * np.exp(-t / 0.018)
        return x * np.minimum(1, t / 0.002) * vel
    def bass(self, m, dur):
        t = tt(dur + 0.09); f = hz(m)
        x = np.sin(2 * np.pi * f * t) + 0.55 * lp(saw(f, t), 480) + 0.3 * lp(saw(2 * f, t), 800)
        return x * np.minimum(1, t / 0.008) * np.clip((dur + 0.09 - t) / 0.09, 0, 1) * (0.72 + 0.28 * np.exp(-t / 0.22))
    def kick(self, g=1.0):
        t = tt(0.42); ph = 2 * np.pi * np.cumsum(47 + 105 * np.exp(-t / 0.032)) / SR
        return (np.sin(ph) * np.exp(-t / 0.15) + 0.22 * hp(self.noise(len(t)), 2500) * np.exp(-t / 0.004)) * g
    def hat(self, decay=0.028):
        t = tt(0.25); return hp(self.noise(len(t)), 7500, 4) * np.exp(-t / decay)
    def shaker(self):
        t = tt(0.1); return bp(self.noise(len(t)), 4500, 9500) * np.minimum(1, t / 0.014) * np.exp(-np.maximum(0, t - 0.014) / 0.022)
    def riser(self, dur):
        t = tt(dur); return hp(self.noise(len(t)), 1800) * (t / dur) ** 2.6
    def clank(self):                                               # steel on steel, and the thud that goes into the ground
        t = tt(0.55); x = sum(a * np.sin(2 * np.pi * f * t + self.rng.random() * 6.28) * np.exp(-t / d) for f, d, a in ((410, 0.11, 1.0), (977, 0.085, 0.8), (1630, 0.065, 0.6), (2480, 0.045, 0.45), (3720, 0.03, 0.3), (5150, 0.022, 0.2)))
        x = x + 0.9 * bp(self.noise(len(t)), 1800, 6500) * np.exp(-t / 0.011) + 1.3 * np.sin(2 * np.pi * np.cumsum(68 + 62 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.075)
        return x * np.minimum(1, t / 0.0008)
    # ---------- effects ----------
    def echo(self, bus, delay=0.375, feedback=0.4, repeats=5, dark=3800):   # side to side
        b = self.bus[bus]; e = np.zeros_like(b)
        for k in range(1, repeats + 1): d = int(k * delay * SR); src = b[:-d, ::-1] if k % 2 else b[:-d]; e[d:] += src * feedback ** k
        b += lp(e, dark)
    def reverb(self, x, rt=1.9):
        n = int(SR * rt * 1.2); t = np.arange(n) / SR; ir = lp(hp(self.rng.standard_normal((n, 2)) * np.exp(-t * 6.9 / rt)[:, None], 300), 6000); ir /= np.sqrt((ir ** 2).sum(0)).mean()
        return np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)

def loudness(path, af=''):
    """integrated loudness (LUFS) and peak (dBFS) of a file, measured by ffmpeg"""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', af + (',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1])
def ramp_env(n, points):
    """a gain curve in dB from [(time, dB), ...], linear between the points, as a linear factor per sample"""
    ts = np.array([p[0] for p in points]); db = np.array([p[1] for p in points]); return 10 ** (np.interp(np.arange(n) / SR, ts, db) / 20)
