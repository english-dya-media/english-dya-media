"""SIDE=3d python dupes.py CLIP... : objects with a modifier whose name equals the mesh name of another object (they shared one shape in the picture-between code before 26 Dec 2026, 11:20)."""
import sys, os; os.environ['SIDE'] = '3d'
from kit import *
n = sys.argv[1]; clip, tl = load(n); clip.build(); O = [o for o in bpy.data.objects if o.type == 'MESH']; M_ = {}
for o in O:
    if not o.modifiers: M_.setdefault(o.data.name, []).append(o.name)
bad = [(o.name, M_[o.name][:3], len(M_[o.name])) for o in O if o.modifiers and o.name in M_ and M_[o.name] != [o.name]]
print(n, 'DUPES' if bad else 'fine', bad[:6])
