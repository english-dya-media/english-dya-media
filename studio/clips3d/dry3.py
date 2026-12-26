"""SIDE=3d python dry3.py CLIP : builds the model and poses it every .2 s without drawing (finds errors before the render)."""
import sys, os, traceback, time; os.environ['SIDE'] = '3d'
from kit import *
n = sys.argv[1]; t0 = time.time(); err = {}
try: clip, tl = load(n); clip.build()
except Exception as e: print('ERROR', n, 'BUILD', type(e).__name__, str(e)[:200]); sys.exit()
OBJ = [o for o in bpy.data.objects if o.type == 'MESH']; big = {}; prev = None; jump = []
for t in np.arange(.0, tl.end - .02, .2):
    try: clip.pose(float(t)); camera(tl.cam(float(t))); aim_links()
    except Exception as e: f = [x for x in traceback.extract_tb(e.__traceback__) if 'clips' in x.filename]; err.setdefault(f'{type(e).__name__} {str(e)[:120]} line {f[-1].lineno if f else 0}', []).append(round(float(t), 1)); continue
    bpy.context.view_layer.update()
    for o in OBJ:
        if o.hide_render: continue
        m = o.matrix_world
        if not all(math.isfinite(m[i][j]) for i in range(3) for j in range(4)): err.setdefault(f'NaN in {o.name}', []).append(round(float(t), 1))
        if o.name in DYN and not np.isfinite(DYN[o.name].V).all(): err.setdefault(f'NaN mesh {o.name}', []).append(round(float(t), 1))
for k, v in err.items(): print('ERROR', n, k, 'at', v[0], '-', v[-1], f'({len(v)})')
print(n, 'ok' if not err else 'FIX', f'{time.time() - t0:.0f} s')
