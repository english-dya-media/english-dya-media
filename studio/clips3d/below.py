"""SIDE=3d python below.py CLIP... : moments where a visible object hangs out of the block (below it, in front of the cut, or past its ends)."""
import sys, os; os.environ['SIDE'] = '3d'
from kit import *
n = sys.argv[1]; clip, tl = load(n); clip.build(); OBJ = [o for o in bpy.data.objects if o.type == 'MESH']; ZB = getattr(clip, 'ZB', -12.); YL, YH = getattr(clip, 'YL', -99), getattr(clip, 'YH', 99); R = {}
G_ = getattr(clip, 'G', None); gn = set(q.name for q in OBJ if G_ is not None and q in [v for v in vars(G_).values() if hasattr(v, 'name')])
for t in np.arange(0., tl.end - .05, .1):
    clip.pose(float(t)); aim_links(); bpy.context.view_layer.update()
    for o in OBJ:
        if o.hide_render or o.name in gn: continue
        m = np.array(o.matrix_world); V = DYN[o.name].V if o.name in DYN else None
        if V is None: V = np.array([v[:] for v in o.bound_box])
        if len(V) == 0: continue
        w = V @ m[:3, :3].T + m[:3, 3]; a, b = w.min(0), w.max(0)
        if (b - a).max() < .06: continue
        for k, bad in (('below', a[2] < ZB - .12), ('front', b[0] > .9), ('left', b[1] < YL + .02 or a[1] < YL - 1.2), ('right', a[1] > YH - .02 or b[1] > YH + 1.2)):
            if bad: R.setdefault((k, o.name), []).append((round(float(t), 1), round(float({'below': a[2] - ZB, 'front': b[0], 'left': a[1] - YL, 'right': b[1] - YH}[k]), 2)))
S = {}
for (k, o), L in R.items(): S.setdefault((k, L[0][0], L[-1][0]), []).append((o, min(q[1] for q in L) if k in ('below', 'left') else max(q[1] for q in L)))
print('==', n, 'ZB', ZB, 'Y', YL, YH)
for (k, a, b), L in sorted(S.items()): print('  ', k, a, '-', b, len(L), ' '.join(f'{o}:{v}' for o, v in L[:6]))
