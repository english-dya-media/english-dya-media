#!/usr/bin/env python3
"""Synthesise an episode's narration lines (Kokoro, Apache-2.0 voice) and check every clip by speech recognition.
usage: python3 lib/voice.py episodes/NN_slug     -> build/clips/<id>.wav + meta.json; exit 1 if a line is not heard right"""
import sys, os, json, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from textmatch import match
CACHE = os.environ.get('GEOWORKS_CACHE', os.path.expanduser('~/.cache/geoworks'))
def envelope(x, sr, win=0.02):
    n = int(sr * win); m = len(x) // n
    return np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(axis=1)), win
def trim_and_phrases(x, sr):
    env, win = envelope(x, sr); thr = max(env.max() * 0.035, 1e-4); on = np.where(env > thr)[0]
    y = x[int(max(on[0] - 2, 0) * win * sr):int(min(on[-1] + 4, len(env)) * win * sr)]
    env, win = envelope(y, sr); voiced = env > thr; pauses = []; i = 0
    while i < len(voiced):                       # pauses: silences of 0.16 s or more inside the clip
        if not voiced[i]:
            j = i
            while j < len(voiced) and not voiced[j]: j += 1
            if (j - i) * win >= 0.16 and i > 0 and j < len(voiced): pauses.append([round(i * win, 2), round(j * win, 2)])
            i = j
        else: i += 1
    return y, pauses
ep = sys.argv[1].rstrip('/'); nar = json.load(open(f'{ep}/narration.json')); out = f'{ep}/build/clips'; os.makedirs(out, exist_ok=True)
voice, speed = nar.get('voice', 'af_heart'), nar.get('speed', 1.0)
mp = f'{out}/meta.json'; old = json.load(open(mp))['lines'] if os.path.exists(mp) else {}
meta = {k: old[k] for k, t in nar['lines'].items() if k in old and old[k]['text'] == t and old[k].get('voice') == voice and old[k].get('speed') == speed and os.path.exists(f'{out}/{k}.wav')}
todo = [k for k in nar['lines'] if k not in meta]
if todo:
    from kokoro_onnx import Kokoro
    tts = Kokoro(f'{CACHE}/kokoro-v1.0.onnx', f'{CACHE}/voices-v1.0.bin')
    for k in todo:
        x, sr = tts.create(nar['lines'][k], voice=voice, speed=speed, lang='en-us'); y, pauses = trim_and_phrases(np.asarray(x, dtype=np.float32), sr)
        sf.write(f'{out}/{k}.wav', y, sr, subtype='PCM_16')
        meta[k] = {'text': nar['lines'][k], 'voice': voice, 'speed': speed, 'dur': round(len(y) / sr, 3), 'pauses': pauses, 'peak': round(float(np.abs(y).max()), 3)}
meta = {k: meta[k] for k in nar['lines']}
need = [k for k in meta if 'heard' not in meta[k]]
if need:
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'asr.py'), *[f'{out}/{k}.wav' for k in need]], capture_output=True, text=True)
    if r.returncode: sys.exit('speech recognition failed:\n' + r.stderr[-800:])
    res = json.loads(r.stdout.strip().splitlines()[-1])
    for k in need: meta[k]['heard'] = res[f'{out}/{k}.wav']; meta[k]['match'] = match(meta[k]['text'], meta[k]['heard'])
json.dump({'sr': 24000, 'lines': meta}, open(mp, 'w'), indent=1)
bad = 0
for k, m in meta.items():
    ok = m['match'] >= 0.9; bad += not ok
    print(f"{'ok  ' if ok else 'DIFF'} {k:5s} {m['dur']:5.2f}s {len(m['text'].split()) / m['dur']:4.1f} w/s  pauses {m['pauses']}" + ('' if ok else f"\n      script: {m['text']}\n      heard : {m['heard']}"))
print(f"total speech {sum(m['dur'] for m in meta.values()):.1f} s, {len(meta)} lines, {bad} not heard as written")
sys.exit(1 if bad else 0)
