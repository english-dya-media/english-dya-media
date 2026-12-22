#!/usr/bin/env python3
"""Lay a narrated site3d clip out in time: the picture follows the voice, never the other way round.
usage: python3 lib/timing.py clips/NN_slug        (after ../lib/voice.py clips/NN_slug)
Reads narration.json ("plan") and build/clips/meta.json; writes build/timing.json and build/narration_raw.wav.
The plan is walked from 0:
  ["cue", "L3", 0.5]                      line L3 starts 0.5 s after the last thing ended
  ["hold", 2.0, "step1", {"snap": 0.5}]   a stretch without voice for something to happen (its start can snap to a beat grid)
timing.json: cues (start of each line), ends, marks (name -> [start, end] of each hold), dur (rounded up to a frame).
scene.js and overlay.js take every time from that file, so rewording a line moves the picture with it."""
import sys, os, json, math, numpy as np, soundfile as sf
clip = sys.argv[1].rstrip('/'); B = f'{clip}/build'; nar = json.load(open(f'{clip}/narration.json')); M = json.load(open(f'{B}/clips/meta.json'))['lines']
t = 0.0; cues, ends, marks = {}, {}, {}
for item in nar['plan']:
    if item[0] == 'cue':
        k = item[1]; t += item[2]; cues[k] = round(t, 3); t += M[k]['dur']; ends[k] = round(t, 3)
    elif item[0] == 'hold':
        o = item[3] if len(item) > 3 else {}
        if 'snap' in o: t = math.ceil(t / o['snap'] - 1e-9) * o['snap']
        marks[item[2]] = [round(t, 3), round(t + item[1], 3)]; t += item[1]
    else: raise ValueError(item)
missing = [k for k in nar['lines'] if k not in cues]; assert not missing, f'lines without a cue: {missing}'
fps = nar.get('fps', 30); dur = math.ceil(t * fps - 1e-9) / fps
SR = 24000; buf = np.zeros(int(round(dur * SR)), dtype=np.float32)
for k, t0 in cues.items():
    y, sr = sf.read(f'{B}/clips/{k}.wav', dtype='float32'); assert sr == SR
    f = int(0.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); i = int(round(t0 * SR)); buf[i:i + len(y)] += y
sf.write(f'{B}/narration_raw.wav', buf, SR, subtype='PCM_16')
json.dump({'cues': cues, 'ends': ends, 'marks': marks, 'dur': round(dur, 4), 'fps': fps, 'lines': {k: M[k]['text'] for k in cues}}, open(f'{B}/timing.json', 'w'), indent=1)
prev = 0.0
for k in cues: print(f'{k:5s} {cues[k]:6.2f} -> {ends[k]:6.2f}  (gap before {cues[k] - prev:4.2f})  {M[k]["text"]}'); prev = ends[k]
for n, (a, b) in marks.items(): print(f'hold  {a:6.2f} -> {b:6.2f}  {n}')
print(f'clip {dur:.2f} s = {round(dur * fps)} frames; speech {sum(M[k]["dur"] for k in cues):.1f} s')
