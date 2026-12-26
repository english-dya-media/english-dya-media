"""python audit.py CLIP... : labels that collide with captions, titles, the frame edge or each other."""
import os, sys; os.environ['SIDE'] = '2d'
from ov import *
for n in sys.argv[1:]:
    clip, tl = load(n); SP = sprites(clip, tl); SB = subs(tl); bad = {}
    for t in np.arange(.2, tl.end - .1, .2):
        p = Pic(clip, tl, SP, t); clip.overlay(p); B = []
        for i, (_, a, b) in enumerate(SB):
            if a < t < b - .1: h, w = SP[f'_s{i}'].shape[:2]; B.append(('caption', 540 - w / 2, 1560 - h / 2, 540 + w / 2, 1560 + h / 2))
        for i, (_, _, a, b) in enumerate(tl.heads):
            if a + .2 < t < b - .1: h, w = SP[f'_h{i}'].shape[:2]; B.append(('title', 540 - w / 2, 236 - h / 2, 540 + w / 2, 236 + h / 2))
        for nm, x, y, al, s in p.tags:
            if al < .35 or nm == 'q': continue
            h, w = SP[nm].shape[:2]
            if s < 0: h, w = w, h
            if x < w / 2 or x > W_ - w / 2: bad.setdefault((n, nm, 'edge'), []).append(round(t, 1))
            x = min(max(x, w / 2 + 24), W_ - 24 - w / 2); r = (nm, x - w / 2 + 6, y - h / 2 + 6, x + w / 2 - 6, y + h / 2 - 6)
            for q in B:
                if r[1] < q[3] and r[3] > q[1] and r[2] < q[4] and r[4] > q[2]: bad.setdefault((n, nm, q[0]), []).append(round(t, 1))
            B.append(r)
    for k, v in bad.items():
        if len(v) > 1 or k[2] == 'caption': print(*k, 'from', v[0], 'to', v[-1], f'({len(v)})')
    print(n, 'audit done')
