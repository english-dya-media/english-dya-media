#!/usr/bin/env python3
"""The sound bed of clip 02: a quiet piece under the voice, and steel on steel for every blow of the hammer.
120 beats per minute, shifted so that the hammer lands on the beat; the piece steps back while the voice speaks and comes
forward while the blows are counted. Every time comes from build/meta.json (the scene and the narration).
usage: python3 music.py     ->  build/bed.wav (48 kHz stereo, at its final level next to a voice at about -15.5 LUFS)"""
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'build'); sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib'))
from sound import SR, CHORD, Mixer, lp, hp, loudness, ramp_env
M = json.load(open(os.path.join(B, 'meta.json'))); TIM = M['timing']; DUR = M['duration']; cue, end, mark = TIM['cues'], TIM['ends'], TIM['marks']
BEAT = 0.5; BAR = 4 * BEAT; T0 = M['hits'][0]['t'] % BEAT
mx = Mixer(DUR, ('drums', 'bass', 'pad', 'mallet', 'fx', 'hit')); N = mx.n
CYCLE = ['Dm9', 'Bb', 'F', 'C']; PAT = [0, 2, 1, 3, 2, 4, 3, 1]; nb = int((DUR - T0) / BAR) + 1
def kind(tb):
    if tb < cue['L2'] - 0.5: return 'intro'
    if tb < mark['step1'][0] - 0.6: return 'explain'
    if tb < cue['L8'] - 0.3: return 'count'
    if tb < cue['L9'] - 0.4: return 'thin'
    return 'result'
for b in range(-1, nb):
    tb = T0 + b * BAR; k = kind(max(tb, 0)); last = b >= nb - 2
    chords = ['Fadd9'] if last else ['Bb', 'C'] if b == nb - 3 else [CYCLE[b % 4]]
    for j, name in enumerate(chords):
        root, notes = CHORD[name]; span = BAR / len(chords); tc = tb + j * span
        mx.put('pad', mx.pad(notes[:4], span, {'intro': 800, 'explain': 950, 'count': 900, 'thin': 1000, 'result': 1500}[k] + (500 if last else 0)), tc - 0.05, 0.36)
        if k == 'count':
            for beat, d in ((0, 1.35), (1.5, 0.42), (2.5, 0.9), (3.5, 0.42)): mx.put('bass', mx.bass(root, d * BEAT), tc + beat * BEAT, 0.42)
        elif k != 'intro': mx.put('bass', mx.bass(root, span - 0.1), tc, 0.4)
    if b < 0: continue
    for e in range(8):                                             # the arpeggio, in eighths
        nts = CHORD[chords[min(len(chords) - 1, e * len(chords) // 8)]][1]; m = nts[PAT[e] % len(nts)]; te = tb + e * BEAT / 2
        if (k == 'intro' and e not in (0, 3, 5)) or (k in ('count', 'thin') and e not in (0, 4)) or (last and b == nb - 1): continue
        vel = (1.0 if e % 4 == 0 else 0.72 if e % 2 == 0 else 0.58) * (0.8 if k == 'explain' else 1)
        if last: m = (nts + [84])[min(e, len(nts))]; vel = 0.9 - 0.04 * e
        mx.put('mallet', mx.mallet(m, vel), te, 0.42, (-0.45, 0.45)[e % 2] * 0.8)
    for q in range(4):
        tq = tb + q * BEAT
        if k in ('explain', 'count', 'result') and not last: mx.put('drums', mx.hat(0.03), tq + BEAT / 2, 0.07, 0.25)
        if k in ('count', 'result') and not last:
            for s in range(4): mx.put('drums', mx.shaker(), tq + s * BEAT / 4, 0.04 * (1.0, 0.55, 0.8, 0.55)[s], -0.3)
        if k == 'result' and not last and q in (0, 2): mx.put('drums', mx.kick(0.8), tq, 0.5)
mx.put('fx', mx.riser(1.2), mark['step1'][0] - 1.2, 0.05); mx.put('fx', mx.riser(1.2), cue['L9'] - 1.3, 0.06)
for h in M['hits']:                                                # the blows
    c = mx.clank(); mx.put('hit', c / np.abs(c).max(), h['t'] - 0.001, 0.24, -0.12)
mx.echo('mallet')
music = sum(v for k2, v in mx.bus.items() if k2 != 'hit'); music = music + 0.2 * mx.reverb(mx.bus['mallet'] * 0.9 + mx.bus['pad'] * 0.5 + mx.bus['fx'] * 0.8 + hp(mx.bus['drums'], 600) * 0.25)
music = hp(music, 28)[:N]; music *= 0.7 / np.abs(music).max(); music = np.tanh(music)
tmp = os.path.join(B, 'music_raw.wav'); sf.write(tmp, music, SR, subtype='FLOAT'); I0, _ = loudness(tmp); os.remove(tmp)
music *= 10 ** ((-15.0 - I0) / 20)                                 # the piece on its own at -15 LUFS, then set back under the voice
UNDER, FORWARD = -17.0, -10.5; pts = [(0, UNDER)]
for n in ('step1', 'step2', 'step3'): a, b2 = mark[n]; pts += [(a - 0.25, UNDER), (a + 0.05, FORWARD), (b2 - 0.1, FORWARD), (b2 + 0.2, UNDER)]
pts += [(end['L11'] + 0.1, UNDER), (end['L11'] + 0.6, -12.0), (DUR, -12.0)]
music *= ramp_env(N, pts)[:, None]
hits = mx.bus['hit'][:N] + 0.12 * mx.reverb(mx.bus['hit'], 0.9)[:N]
bed = music + hits; bed *= np.minimum(1, np.arange(N) / (0.03 * SR))[:, None]; bed *= (np.clip((DUR - 0.04 - np.arange(N) / SR) / 1.3, 0, 1) ** 1.4)[:, None]
sf.write(os.path.join(B, 'bed.wav'), bed, SR, subtype='PCM_16')
I, P = loudness(os.path.join(B, 'bed.wav'))
print(f'bed.wav: {DUR:.2f} s, {I} LUFS, peak {P} dBFS; {len(M["hits"])} blows; beat grid starts at {T0:.2f} s')
