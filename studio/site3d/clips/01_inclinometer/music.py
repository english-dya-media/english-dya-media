#!/usr/bin/env python3
"""Music for clip 01, made from nothing but numbers: a warm pad, a bass, a mallet arpeggio, light drums, and a soft rising
tick for every reading of the probe (the times come from build/meta.json, so the ticks stay with the picture).
120 beats per minute; the two-second bars start 0.1 s into the clip, so that from the casing on every step begins on a bar.
usage: python3 music.py            ->  build/music.wav (48 kHz stereo, levelled to about -15 LUFS, peak under -1 dBFS)"""
import json, os, re, subprocess, sys
import numpy as np
from scipy import signal
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'build'); M = json.load(open(os.path.join(B, 'meta.json')))
SR = 48000; DUR = M['duration']; N = int(round(SR * DUR)); BEAT = 0.5; BAR = 4 * BEAT; T0 = 0.1; TAIL = 4 * SR
rng = np.random.default_rng(7)
BUS = {k: np.zeros((N + TAIL, 2)) for k in ('drums', 'bass', 'pad', 'mallet', 'fx')}

def put(bus, x, t, gain=1.0, pan=0.0):
    """add a sound (mono or stereo) to a bus at time t"""
    i = int(round(t * SR))
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(BUS[bus]) - i)
    if n <= 0: return
    if x.ndim == 1:
        BUS[bus][i:i + n, 0] += x[:n] * gain * np.cos((pan + 1) * np.pi / 4); BUS[bus][i:i + n, 1] += x[:n] * gain * np.sin((pan + 1) * np.pi / 4)
    else: BUS[bus][i:i + n] += x[:n] * gain
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
tt = lambda d: np.arange(int(d * SR)) / SR
sos = lambda kind, fc, order: signal.butter(order, fc, kind, fs=SR, output='sos')
lp = lambda x, fc, order=2: signal.sosfilt(sos('low', fc, order), x, axis=0)
hp = lambda x, fc, order=2: signal.sosfilt(sos('high', fc, order), x, axis=0)
bp = lambda x, f1, f2, order=2: signal.sosfilt(sos('band', [f1, f2], order), x, axis=0)
saw = lambda f, t, ph=0.0: 2 * ((f * t + ph) % 1.0) - 1
noise = lambda n: rng.standard_normal(n)

# ---------- the instruments ----------
def pad(notes, dur, cutoff):
    t = tt(dur + 1.0); e = np.minimum(1, t / 0.45) * np.clip((dur + 1.0 - t) / 1.0, 0, 1); out = np.zeros((len(t), 2))
    for m in notes:
        for cents, pan in ((-8, -0.75), (0, 0.0), (8, 0.75)):
            x = lp(saw(hz(m) * 2 ** (cents / 1200), t, rng.random()), cutoff, 4) * e
            out[:, 0] += x * np.cos((pan + 1) * np.pi / 4); out[:, 1] += x * np.sin((pan + 1) * np.pi / 4)
    return out / len(notes)
def mallet(m, vel=1.0):                                            # a marimba-like note: partials 1, 4 and 10
    t = tt(1.1); f = hz(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.26) + 0.4 * vel * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.055) + 0.1 * vel * np.sin(2 * np.pi * 10 * f * t) * np.exp(-t / 0.018)
    return x * np.minimum(1, t / 0.002) * vel
def bass(m, dur):
    t = tt(dur + 0.09); f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.55 * lp(saw(f, t), 480) + 0.3 * lp(saw(2 * f, t), 800)
    return x * np.minimum(1, t / 0.008) * np.clip((dur + 0.09 - t) / 0.09, 0, 1) * (0.72 + 0.28 * np.exp(-t / 0.22))
def kick(g=1.0):
    t = tt(0.42); ph = 2 * np.pi * np.cumsum(47 + 105 * np.exp(-t / 0.032)) / SR
    return (np.sin(ph) * np.exp(-t / 0.15) + 0.22 * hp(noise(len(t)), 2500) * np.exp(-t / 0.004)) * g
def clap():
    t = tt(0.4); e = sum(np.exp(-np.maximum(0, t - d) / 0.011) * (t >= d) for d in (0, 0.012, 0.025)) * 0.45 + np.exp(-np.maximum(0, t - 0.03) / 0.085) * (t >= 0.03)
    return bp(noise(len(t)), 850, 3000) * e
def hat(decay=0.028):
    t = tt(0.25); return hp(noise(len(t)), 7500, 4) * np.exp(-t / decay)
def shaker():
    t = tt(0.1); return bp(noise(len(t)), 4500, 9500) * np.minimum(1, t / 0.014) * np.exp(-np.maximum(0, t - 0.014) / 0.022)
def riser(dur):
    t = tt(dur); return hp(noise(len(t)), 1800) * (t / dur) ** 2.6
def tick(m):
    t = tt(0.12); f = hz(m); return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.022) * np.minimum(1, t / 0.002)

# ---------- the piece ----------
CHORD = {                                                          # bass note, then the notes of the chord (MIDI numbers)
    'Dm9': (38, [62, 65, 69, 72, 76]), 'Bb': (34, [62, 65, 69, 70, 74]), 'F': (41, [60, 64, 65, 69, 72]), 'C': (36, [60, 62, 64, 67, 72]),
    'Gm9': (43, [62, 65, 69, 70, 74]), 'A': (45, [61, 64, 67, 69, 76]), 'Fadd9': (41, [60, 65, 67, 69, 72, 77]),
}
#        0: the slope       2: drilling     4: the casing  6: grouting      8: baseline    10: the weeks         12: the profile
BARS = [['Dm9'], ['Bb'], ['Dm9'], ['Bb'], ['F'], ['C'], ['Dm9'], ['Bb'], ['Gm9'], ['A'], ['Dm9'], ['Bb', 'C'], ['Fadd9'], ['Fadd9']]
KIND = ['intro', 'intro2', 'full', 'full', 'full', 'full', 'full', 'full', 'thin', 'thin', 'full', 'full', 'end', 'end']
CUT = [750, 850, 1000, 1000, 1150, 1150, 1100, 1100, 1350, 1500, 1400, 1600, 2300, 2300]   # how open the pad is
PAT = [0, 2, 1, 3, 2, 4, 3, 1]                                     # the order in which the arpeggio walks through a chord, in eighths
kicks = []
for b, chords in enumerate(BARS):
    tb = T0 + b * BAR; kind = KIND[b]
    for j, name in enumerate(chords):                              # pad and bass follow the chords (one or two to a bar)
        root, notes = CHORD[name]; span = BAR / len(chords); tc = tb + j * span
        put('pad', pad(notes[:4], span, CUT[b]), tc - 0.05, 0.36 if kind != 'end' else 0.46)
        if kind in ('full',):
            for beat, d in ((0, 1.35), (1.5, 0.42), (2.5, 0.9), (3.5, 0.42)) if len(chords) == 1 else ((0, 1.35), (1.5, 0.42)):
                put('bass', bass(root, d * BEAT), tc + beat * BEAT, 0.5)
        elif kind in ('thin', 'end'): put('bass', bass(root, span - 0.1), tc, 0.42)
        elif kind == 'intro2': put('bass', bass(root, BAR / 2 - 0.1), tc + BAR / 2, 0.36)                   # the bass comes in half a bar before the drums
    root, notes = CHORD[chords[0]]
    for e in range(8):                                             # the arpeggio, in eighths
        name = chords[min(len(chords) - 1, e * len(chords) // 8)]; nts = CHORD[name][1]; te = tb + e * BEAT / 2; m = nts[PAT[e] % len(nts)]
        if kind == 'intro' and e not in (0, 3, 5): continue
        if kind == 'thin' and e % 2: continue
        if kind == 'end' and b == 13: continue
        vel = (1.0 if e % 4 == 0 else 0.72 if e % 2 == 0 else 0.58) * (0.55 + 0.45 * e / 7 if kind == 'intro2' else 1) * (0.8 if kind == 'thin' else 1)
        if kind == 'end': m = (nts + [84])[min(e, len(nts))] ; vel = 0.9 - 0.04 * e   # the last chord is spread upwards once
        put('mallet', mallet(m + (12 if kind == 'thin' else 0), vel), te, 0.42, (-0.45, 0.45)[e % 2] * 0.8)
        if kind == 'full' and b >= 6 and e % 2 == 1: put('mallet', mallet(m + 12, 0.5), te + BEAT / 4, 0.19, (0.6, -0.6)[e % 2 // 1 % 2])   # ghost notes an octave up, later on
    for q in range(4):                                             # drums
        tq = tb + q * BEAT; last_fill = (b == 11 and q >= 2) or (b == 7 and q == 3)
        if kind == 'full' and not (b == 7 and q == 3): put('drums', kick(), tq, 0.7); kicks.append(tq)
        if kind == 'thin' and q == 0: put('drums', kick(0.8), tq, 0.6); kicks.append(tq)
        if kind == 'end' and b == 12 and q == 0: put('drums', kick(), tq, 0.85); kicks.append(tq)
        if kind == 'full' and q in (1, 3) and not last_fill: put('drums', clap(), tq, 0.16, 0.1)
        if kind in ('full', 'thin') or (kind == 'intro2' and q >= 2): put('drums', hat(0.045 if kind == 'full' and b >= 10 else 0.03), tq + BEAT / 2, 0.09 if kind != 'thin' else 0.06, 0.25)
        if kind == 'full' and b >= 4:
            for s in range(4): put('drums', shaker(), tq + s * BEAT / 4, 0.045 * (1.0, 0.55, 0.8, 0.55)[s], -0.3)
    if b == 7: [put('drums', clap(), tb + 3 * BEAT + d, 0.11 + 0.03 * i, 0.1) for i, d in enumerate((0, 0.25, 0.375))]          # a small fill into the survey
    if b == 11: [put('drums', clap(), tb + 2 * BEAT + i * BEAT / 4, 0.05 + 0.014 * i, 0.1) for i in range(8)]                       # a roll into the last step
put('fx', riser(1.1), T0 + 2 * BAR - 1.1, 0.07); put('fx', riser(1.0), T0 + 10 * BAR - 1.0, 0.06); put('fx', riser(1.5), T0 + 12 * BAR - 1.5, 0.09)
te = T0 + 12 * BAR; t = tt(2.6)                                    # the last step: a soft boom and a long cymbal
put('fx', np.sin(2 * np.pi * np.cumsum(38 + 34 * np.exp(-t / 0.25)) / SR) * np.exp(-t / 0.7), te, 0.5); put('fx', hp(noise(len(t)), 5200, 4) * np.exp(-t / 0.75), te, 0.07, 0.2)
# one tick per reading, rising as the probe is pulled up; the repeat surveys are quick runs through D minor pentatonic
note = lambda i, n, base, scale: base + 12 * (int(i * 10 / n) // 5) + scale[int(i * 10 / n) % 5]
zs = np.arange(M['HOLE'], -1e-6, -0.5)                              # the baseline is read over the A7 bar: its ticks walk up that chord
for i, z in enumerate(zs): put('fx', tick(note(i, len(zs), 69, [0, 4, 5, 7, 10])), M['T_UP'][0] + (1 - z / M['HOLE']) * (M['T_UP'][1] - M['T_UP'][0]), 0.055, 0.35)
for k, v in enumerate(M['VISITS']):
    for i, z in enumerate(zs[::2]): put('fx', tick(note(i, len(zs[::2]), 74, [0, 3, 5, 7, 10])), v + M['VISIT'] * (0.35 + 0.65 * (1 - z / M['HOLE'])), 0.034 + 0.006 * k, 0.35)

# ---------- mixing ----------
duck = np.ones(N + TAIL); t_all = np.arange(N + TAIL) / SR          # the kick pushes the bass and the pad down for a moment
for tk in kicks: i = int(tk * SR); seg = t_all[i:i + SR // 2] - tk; duck[i:i + SR // 2] = np.minimum(duck[i:i + SR // 2], 1 - 0.5 * np.exp(-seg / 0.11))
BUS['bass'] *= duck[:, None]; BUS['pad'] *= (0.5 + 0.5 * duck)[:, None]
echo = np.zeros_like(BUS['mallet'])                                # the mallets echo from side to side, three eighths apart
for k in range(1, 6): d = int(k * 0.375 * SR); src = BUS['mallet'][:-d, ::-1] if k % 2 else BUS['mallet'][:-d]; echo[d:] += src * 0.4 ** k
BUS['mallet'] += lp(echo, 3800)
def reverb(x, rt=1.9):
    n = int(SR * rt * 1.2); t = np.arange(n) / SR; ir = lp(hp(rng.standard_normal((n, 2)) * np.exp(-t * 6.9 / rt)[:, None], 300), 6000); ir /= np.sqrt((ir ** 2).sum(0)).mean()
    return np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
send = BUS['mallet'] * 0.9 + BUS['pad'] * 0.5 + BUS['fx'] * 0.8 + hp(BUS['drums'], 600) * 0.25
total = sum(BUS.values()) + 0.2 * reverb(send)
total = hp(total, 28)[:N]
total *= np.minimum(1, np.arange(N) / (0.03 * SR))[:, None]; total *= np.clip((DUR - 0.04 - np.arange(N) / SR) / 1.25, 0, 1)[:, None] ** 1.4   # in at once, out over the last second
pre = float(np.abs(total).max()); total *= 0.7 / pre; total = np.tanh(total); total *= 0.5 / np.abs(total).max()      # the loudest peaks are rounded off a little
raw = os.path.join(B, 'music_raw.wav'); out = os.path.join(B, 'music.wav'); sf.write(raw, total, SR, subtype='FLOAT')
def loud(path, af=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', af + (',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1])
gain = round(-15.0 - loud(raw)[0], 2)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', f'volume={gain}dB,alimiter=limit=0.86:attack=4:release=80:level=false', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', out], check=True)
I, P = loud(out); os.remove(raw)
stems = {k: round(float(20 * np.log10(np.sqrt((v[:N] ** 2).mean()) + 1e-9)), 1) for k, v in BUS.items()}
print(f'music.wav: {DUR:.2f} s, {I} LUFS, peak {P} dBFS, gain {gain} dB; stem levels (dB RMS before the master): {stems}')
