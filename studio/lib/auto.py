#!/usr/bin/env python3
"""Voice and timing in one step, for episodes drawn with lib/kit.js (real clock, no holds).
usage: python3 lib/auto.py episodes/NN_slug [...]
narration.json: {"title", "voice", "speed", "lines": {"L0": "..."}, "gap": 0.4, "gaps": {"L5": 0.9}, "lead": 0.25, "tail": 1.7}
A | inside a line marks the start of a phrase (it is not spoken); the drawing gets its time as T.c('L3', 1).
Writes build/clips/, build/cues.json, build/warp.json and build/narration_raw.wav; exit 1 if a line is not heard as written."""
import sys, os, json, math, re, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from textmatch import match
CACHE = os.environ.get('GEOWORKS_CACHE', os.path.expanduser('~/.cache/geoworks')); SR = 24000; tts = None; bad = 0
clean = lambda t: re.sub(r'\s*\|\s*', ' ', t).strip()
def trim(x):
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); on = np.where(e > max(e.max() * .03, 1e-4))[0]
    y = x[max(0, on[0] - int(.03 * SR)):min(len(x), on[-1] + int(.09 * SR))].copy(); f = int(.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
def phrases(y, raw):                                     # start of every phrase after a |: the pause nearest to where the text puts it
    pc = [len(q.strip()) + 2 for q in raw.split('|')]; h = SR // 200; E = np.sqrt(np.convolve(y ** 2, np.ones(4 * h) / 4 / h, 'same'))[::h]; low = list(E < .07 * E.max()) + [False]; runs = []; k0 = None; D = len(y) / SR
    for j, q in enumerate(low):
        if q and k0 is None: k0 = j
        if not q and k0 is not None: runs.append((k0 / 200, j / 200)); k0 = None
    cu = []
    for j in range(1, len(pc)):
        p = D * sum(pc[:j]) / sum(pc); c = [(b - a - .22 * abs((a + b) / 2 - p), b) for a, b in runs if b - a > .04 and abs((a + b) / 2 - p) < .7 and b > (cu[-1] if cu else 0) + .25 and b < D - .2]; cu.append(round(max(c)[1] - .04 if c else p, 3))
    return cu
for ep in sys.argv[1:]:
    ep = ep.rstrip('/'); nar = json.load(open(f'{ep}/narration.json')); B = f'{ep}/build'; O = f'{B}/clips'; os.makedirs(O, exist_ok=True); mp = f'{O}/meta.json'; old = json.load(open(mp))['lines'] if os.path.exists(mp) else {}
    voice, speed = nar.get('voice', 'af_heart'), nar.get('speed', 1.0); meta = {}; need = []
    for k, raw in nar['lines'].items():
        o = old.get(k, {})
        if o.get('src') == raw and o.get('voice') == voice and o.get('speed') == speed and os.path.exists(f'{O}/{k}.wav'): meta[k] = o; continue
        if tts is None: from kokoro_onnx import Kokoro; tts = Kokoro(f'{CACHE}/kokoro-v1.0.onnx', f'{CACHE}/voices-v1.0.bin')
        x, sr = tts.create(clean(raw), voice=voice, speed=speed, lang='en-us'); assert sr == SR; y = trim(np.asarray(x, dtype=np.float32)); sf.write(f'{O}/{k}.wav', y, SR, subtype='PCM_16')
        meta[k] = dict(text=clean(raw), src=raw, voice=voice, speed=speed, dur=round(len(y) / SR, 3), cuts=phrases(y, raw), pauses=[]); need.append(k)
    if need:
        r = subprocess.run([sys.executable, f'{HERE}/asr.py', *[f'{O}/{k}.wav' for k in need]], capture_output=True, text=True)
        if r.returncode: sys.exit('speech recognition failed:\n' + r.stderr[-800:])
        res = json.loads(r.stdout.strip().splitlines()[-1])
        for k in need: meta[k]['heard'] = res[f'{O}/{k}.wav']; meta[k]['match'] = match(meta[k]['text'], meta[k]['heard'])
    json.dump({'sr': SR, 'lines': meta}, open(mp, 'w'), indent=1); t = nar.get('lead', .25); st, en, cu = {}, {}, {}; ks = list(nar['lines'])
    for i, k in enumerate(ks):
        if i: t += nar.get('gaps', {}).get(k, nar.get('gap', .42))
        st[k] = round(t, 3); cu[k] = [round(t + c, 3) for c in meta[k]['cuts']]; t += meta[k]['dur']; en[k] = round(t, 3)
    dur = math.ceil((t + nar.get('tail', 1.7)) * 30) / 30; buf = np.zeros(int(round(dur * SR)), dtype=np.float32)
    for k in ks: y, _ = sf.read(f'{O}/{k}.wav', dtype='float32'); i = int(round(st[k] * SR)); buf[i:i + len(y)] += y
    sf.write(f'{B}/narration_raw.wav', buf, SR, subtype='PCM_16'); json.dump({'segments': [[0, dur, 0, dur]], 'dur': dur, 'cues': st}, open(f'{B}/warp.json', 'w')); json.dump(dict(dur=dur, start=st, end=en, cuts=cu, order=ks), open(f'{B}/cues.json', 'w'))
    for k in ks:
        m = meta[k]
        if m['match'] < .9: bad += 1; print(f"DIFF {ep} {k}\n   script: {m['text']}\n   heard : {m['heard']}")
    print(f"{ep}: {dur:.1f} s, speech {sum(m['dur'] for m in meta.values()):.1f} s, " + ' '.join(f'{k}={st[k]:.1f}' for k in ks) + ('' if 40 <= dur <= 58 else '   <-- LENGTH outside 40-58 s'))
sys.exit(1 if bad else 0)
