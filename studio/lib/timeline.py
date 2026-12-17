#!/usr/bin/env python3
"""Fit the animation to the narration.
Reads <episode>/narration.json ("timeline") and build/clips/meta.json; writes build/warp.json (real time -> story
time, read by lib/gw.js) and build/narration_raw.wav (all clips placed at their cues, 24 kHz mono).

The animation is authored on a story clock (seconds). The timeline walks that clock from 0 to the end:
  ["cue", "L3", {"offset": 0.1}]          line L3 starts 0.1 s after this point (real time)
  ["cue", "L4", {"after": "L3", "gap": 0.35}]   ... or 0.35 s after line L3 ends
  ["cue", "L0", {"at": 0.2}]              ... or at an absolute real time
  ["seg", 5.8]                            story runs on to 5.8 at normal speed
  ["seg", 6.3, {"real": 0.85}]            ... or takes exactly 0.85 real seconds (stretch or squeeze)
  ["seg", 7.3, {"until": ["L3", "end", 0.2], "min": 0.1}]
        ... or lasts until 0.2 s after L3 ends (but at least 0.1 s). Other anchors: ["L3", "start", x] and
        ["L3", "phrase", k, x] = x s after phrase k of L3 begins (k counts the pauses found in the clip, -1 = last).
Use "until" only on stretches of story time where nothing animates (holds), or on slow continuous motion."""
import sys, os, json, math, numpy as np, soundfile as sf
ep = sys.argv[1].rstrip('/'); nar = json.load(open(f'{ep}/narration.json')); B = f'{ep}/build'
M = json.load(open(f'{B}/clips/meta.json'))['lines']
segs, cues = [], {}
R = lambda: segs[-1][3] if segs else 0.0
S0 = lambda: segs[-1][1] if segs else 0.0
def anchor(a):
    line, kind = a[0], a[1]; assert line in cues, f'{line} is used before its cue'
    if kind == 'start': return cues[line] + a[2]
    if kind == 'end': return cues[line] + M[line]['dur'] + a[2]
    if kind == 'phrase':
        p = M[line]['pauses']; assert p, f'{line}: no pause found in the clip, cannot anchor on a phrase'
        return cues[line] + p[a[2]][1] + a[3]
    raise ValueError(a)
for item in nar['timeline']:
    kind, o = item[0], (item[2] if len(item) > 2 else {})
    if kind == 'cue':
        cues[item[1]] = o['at'] if 'at' in o else (cues[o['after']] + M[o['after']]['dur'] + o.get('gap', 0.3) if 'after' in o else R() + o.get('offset', 0.0))
    elif kind == 'seg':
        s1 = item[1]; assert s1 > S0(), f'segment to {s1} does not move forward'
        real = o['real'] if 'real' in o else (max(o.get('min', 0.02), anchor(o['until']) - R()) if 'until' in o else s1 - S0())
        assert real > 0.009, (item, real)
        segs.append([S0(), s1, round(R(), 4), round(R() + real, 4)])
    else: raise ValueError(item)
missing = [k for k in nar['lines'] if k not in cues]; assert not missing, f'lines without a cue: {missing}'
total = math.ceil(R() * 30) / 30; segs[-1][3] = total
order = sorted(cues, key=cues.get); SR = 24000; buf = np.zeros(int(round(total * SR)), dtype=np.float32); prev = 0.0; rows = []
for k in order:
    y, sr = sf.read(f'{B}/clips/{k}.wav', dtype='float32'); assert sr == SR
    f = int(0.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); i = int(round(cues[k] * SR))
    assert cues[k] >= prev - 1e-6, f'{k} starts at {cues[k]:.2f} before the previous line ends at {prev:.2f}'
    assert i + len(y) <= len(buf), f'{k} runs past the end of the video'
    buf[i:i + len(y)] += y; rows.append((k, cues[k], cues[k] + len(y) / SR, cues[k] - prev)); prev = cues[k] + len(y) / SR
sf.write(f'{B}/narration_raw.wav', buf, SR, subtype='PCM_16')
json.dump({'segments': segs, 'dur': total, 'cues': {k: round(cues[k], 3) for k in order}}, open(f'{B}/warp.json', 'w'), indent=1)
for k, a, b, gap in rows: print(f'{k:5s} {a:6.2f} -> {b:6.2f}  (gap before {gap:4.2f})  {M[k]["text"]}')
print(f'video {total:.2f} s = {int(round(total * 30))} frames; speech {sum(M[k]["dur"] for k in order):.1f} s; silence at the end {total - prev:.2f} s')
if '-v' in sys.argv:
    for s in segs: print(f'  story {s[0]:6.2f}-{s[1]:6.2f}  real {s[2]:6.2f}-{s[3]:6.2f}  x{(s[3] - s[2]) / (s[1] - s[0]):5.2f}')
