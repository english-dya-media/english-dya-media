"""python dry.py CLIP... : runs the overlay every .15 s and checks the sound calls (finds errors before the frames are drawn), plus the label collisions of audit.py."""
import os, sys, re, inspect, traceback; os.environ['SIDE'] = '2d'
from ov import *
SIG = {'rumble': (1, 9), 'water': (2, 3), 'rain': (2, 3), 'drill': (2, 3), 'pop': (1, 4), 'whoosh': (1, 3)}
for n in sys.argv[1:]:
    err = {}; bad = {}
    try: clip, tl = load(n); SP = sprites(clip, tl); SB = subs(tl)
    except Exception as e: print(n, 'LOAD', repr(e)[:200]); continue
    for q in tl.sfx:
        if q[0] in SIG and not SIG[q[0]][0] <= len(q) - 1 <= SIG[q[0]][1]: err[f'sound {q}'] = [0]
        if q[0] not in SIG: err[f'sound? {q}'] = [0]
    for t in np.arange(.05, tl.end - .05, .15):
        try: p = Pic(clip, tl, SP, float(t)); clip.overlay(p)
        except Exception as e:
            f = [x for x in traceback.extract_tb(e.__traceback__) if 'clips' in x.filename]; err.setdefault(f'{type(e).__name__} {str(e)[:90]} line {f[-1].lineno if f else 0}', []).append(round(float(t), 2)); continue
        B = []
        for i, (_, a, b) in enumerate(SB):
            if a < t < b - .1: h, w = SP[f'_s{i}'].shape[:2]; B.append(('caption', 540 - w / 2, 1560 - h / 2, 540 + w / 2, 1560 + h / 2))
        for i, (_, _, a, b) in enumerate(tl.heads):
            if a + .2 < t < b - .1: h, w = SP[f'_h{i}'].shape[:2]; B.append(('title', 540 - w / 2, 236 - h / 2, 540 + w / 2, 236 + h / 2)); (bad.setdefault((n, f'head{i}', 'too wide', w), []).append(1) if w > 1040 else None)
        for nm, x, y, al, s in p.tags:
            if al < .35 or nm == 'q': continue
            h, w = SP[nm].shape[:2]
            if s < 0: h, w = w, h
            if x < w / 2 - 4 or x > W_ - w / 2 + 4: bad.setdefault((n, nm, 'edge'), []).append(round(float(t), 1))
            x = min(max(x, w / 2 + 24), W_ - 24 - w / 2); r = (nm, x - w / 2 + 8, y - h / 2 + 8, x + w / 2 - 8, y + h / 2 - 8)
            for q in B:
                if r[1] < q[3] and r[3] > q[1] and r[2] < q[4] and r[4] > q[2]: bad.setdefault((n, nm, q[0]), []).append(round(float(t), 1))
            B.append(r)
    for k, v in err.items(): print('ERROR', n, k, 'at', v[0], '-', v[-1], f'({len(v)})')
    for k, v in bad.items():
        if len(v) > 2 or k[2] == 'caption': print('  ', *k, 'from', v[0], 'to', v[-1], f'({len(v)})')
    print(n, 'ok' if not err else 'FIX', flush=True)
