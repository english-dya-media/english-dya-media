"""python tagcheck.py CLIP... : labels that lie over the logo, the heading, the subtitle or another label (positions of the finished film, 10 looks a second; nothing is drawn)."""
import sys, os; os.environ['SIDE'] = '2d'
from base import *
import cv2
from ov import *
def run(name):
    clip, tl = load(name); SP = sprites(clip, tl); SB = subs(tl); R = {}
    for t in np.arange(0, tl.end, .1):
        p = Pic(clip, tl, SP, float(t)); clip.overlay(p); hd = [SP[f'_h{i}'].shape[0] for i, (_, _, a_, b_) in enumerate(tl.heads) if fade(t, a_, b_, .28, .2) > .3]; sb = [SP[f'_s{i}'].shape for i, (_, a_, b_) in enumerate(SB) if fade(t, a_ - .06, b_, .14, .12) > .3]; B = []
        for n, x, y, a, s in p.tags:
            if a < .3 or abs(s) < .4: continue
            h, w = SP[n].shape[:2]; x = min(max(x, w / 2 + 24), 1080 - 24 - w / 2); B.append((n, x - w / 2, y - h / 2, x + w / 2, y + h / 2))
        for n, x0, y0, x1, y1 in B:
            if y0 < 118 and y1 > 28 and x1 > 320 and x0 < 760: R.setdefault((n, 'logo'), []).append(t)
            elif y1 < 0 or y0 > 1920: pass
            if hd and y0 < 236 + max(hd) / 2 - 16 and y1 > 120: R.setdefault((n, 'heading'), []).append(t)
            if sb and y1 > 1560 - max(q[0] for q in sb) / 2 + 12 and y0 < 1560 + max(q[0] for q in sb) / 2 - 12 and x1 > 540 - max(q[1] for q in sb) / 2 and x0 < 540 + max(q[1] for q in sb) / 2: R.setdefault((n, 'subtitle'), []).append(t)
        for i in range(len(B)):
            for j in range(i):
                a, b = B[i], B[j]
                if min(a[3], b[3]) - max(a[1], b[1]) > 12 and min(a[4], b[4]) - max(a[2], b[2]) > 10: R.setdefault((b[0], a[0]), []).append(t)
    out = [f'{k[0]} over {k[1]} {L[0]:.1f}-{L[-1]:.1f} ({len(L) / 10:.1f} s)' for k, L in R.items() if len(L) > 3]; print(name, '|', '; '.join(out) or 'ok', flush=True)

for a in sys.argv[1:]:
    try: run(a)
    except Exception as e: print(a, 'ERROR', repr(e)[:200])
