"""python jumps.py CLIP : cheap storyboard test, no rendering. Lists moments where an object appears, vanishes or leaps in one frame."""
import sys, os; os.environ['SIDE'] = '3d'
from kit import *
n = sys.argv[1]; clip, tl = load(n); clip.build(); O = [o for o in bpy.data.objects if o.type == 'MESH']; last = {}; rep = {}
def st(o):
    if o.hide_render: return None
    b = box8(DYN[o.name].V) if o.name in DYN else np.array([list(q) for q in o.bound_box]); M_ = np.array(o.matrix_world); q = b @ M_[:3, :3].T + M_[:3, 3]; return q.min(0), q.max(0)
for f in range(tl.NF):
    t = f / FPS; clip.pose(t); aim_links(); v = tl.cam(t); k = W_ / v[3]
    for o in O:
        s = st(o)
        if f:
            p = last[o.name]; d = 0; w = ''
            if (p is None) != (s is None): a, b = p or s; d = float(np.sort(b - a)[-2:].prod()) ** .5 * k; w = 'in' if p is None else 'out'
            elif s is not None: d = max(np.abs(s[0] - p[0]).max(), np.abs(s[1] - p[1]).max()) * k; w = 'moves'
            if d > (34 if w != 'moves' else 60): rep.setdefault((o.name.split('.')[0], w), []).append((round(t, 2), int(d)))
        last[o.name] = s
for k, v in rep.items(): print(*k, v[:5], '...' * (len(v) > 5), len(v))
