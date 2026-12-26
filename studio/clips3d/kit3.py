"""Scene pieces for clips 41 on (on top of kit2.py). Section plane x = 0, y across the screen, z up."""
from kit2 import *
import kit, kit2
from mathutils import Euler


class Ground(Sec):
    """Layered ground. surf = surface, lines = undersides of the layers from the top, mats = materials from the top (one more than lines). cut(T) sets another surface (digging, filling), sink lowers the layers with it."""
    def __init__(s, ys, W, lines, mats, zb, surf=0., skin=.28, tops=('grass',), topm=None, step=.6, xs=None, seed=5, name='ground', x0=0.):
        s.y_ = np.asarray(ys, float); f = lambda q: np.array(q(s.y_), float) if callable(q) else np.full(len(s.y_), float(q)) if np.isscalar(q) else np.asarray(q, float); s.sf = f(surf); s.fn = surf if callable(surf) else (lambda y, v=surf: 0 * np.asarray(y, float) + v) if np.isscalar(surf) else (lambda y: np.interp(y, s.y_, s.sf)); s.ln = [f(q) for q in lines]; s.lf = [q if callable(q) else (lambda y, v=q: 0 * np.asarray(y, float) + v) for q in lines]; s.sk = f(skin); s.zb_ = zb; s.kk = None; s.f_ = f; s.sw = [max(0., 1 - 1.3 * float(np.mean(s.sf) - np.mean(l)) / max(.1, float(np.mean(s.sf)) - zb)) for l in s.ln]
        super().__init__(name, s.y_, s.lay(s.sf), [C['topsoil']] + [C[m] if isinstance(m, str) else m for m in mats], [C[m] if isinstance(m, str) else m for m in tops], topm, W=W, amp=0., seed=seed, step=step, xs=xs, x0=x0)
    def lay(s, T, sink=0.): return [T, np.minimum(T, s.sf - s.sk - sink)] + [np.minimum(T, l - sink * w) for l, w in zip(s.ln, s.sw)] + [np.full(len(s.y_), s.zb_)]
    def cut(s, T=None, sink=0., gap='keep', key=None, topm=None, dz=None):
        """T = new surface (function, array or number); sink = settlement (function or array) that carries the layers down; dz = extra height field (nx, ny)."""
        T = s.sf if T is None else s.f_(T); q = s.f_(sink) if not np.isscalar(sink) or sink else 0.; k = key if key is not None else (T.round(3).tobytes(), np.asarray(q).round(3).tobytes(), None if isinstance(gap, str) else (np.round(gap[0], 3).tobytes(), np.round(gap[1], 3).tobytes()), None if dz is None else dz.round(3).tobytes())
        if k == s.kk: return
        s.kk = k; s.set(s.lay(T - q, q), gap=gap, topm=topm, dz=dz)
    def stones(s, n, avoid=None, size=(.14, .42), gapd=.9, mat=None, z1=-.6, z0=None, seed=5):
        """Stones on the cut face, away from the layer lines; avoid(y, z) = True where none may sit."""
        y0, y1 = s.y_[0] + .3, s.y_[-1] - .3; return stones(n, y0, y1, (s.zb_ if z0 is None else z0) + .4, float(s.sf.max()) + z1, lambda y, z: z < float(np.interp(y, s.y_, s.sf)) - .55 and all(abs(z - float(f(y))) > size[1] * .75 for f in s.lf) and not (avoid and avoid(y, z)), mat, size, gapd, seed)
    def plants(s, text, z=None): return flora(text, s.fn if z is None else z)
def flora(text, z=0.):
    """'kind x y size, ...' (a b c broadleaf, f fir, s t bushes) on the surface z(y)."""
    out = []
    for q in text.split(','): k, x, y, sz = q.split(); y = float(y); out.append(plant(k, float(x), y, float(z(y)) if callable(z) else z, float(sz)))
    return out
def pit(ys, *P):
    """Surface with box pits: (y0, y1, depth[, base])."""
    T = np.zeros(len(ys)); [T.__setitem__((ys > a) & (ys < b), -d) for a, b, d in P]; return T
def walls(*p): return [(q,) for q in p]                                              # doubled stations for grid()


def slab(name, y0, y1, z0, z1, mat, x0=.02, x1=-12., org='', bevel=0.):
    """Box through the block. It grows with axis_ from its left / bottom side (org 'r' = right, 't' = top, 'c' = middle of y)."""
    oy = y1 if 'r' in org else (y0 + y1) / 2 if 'c' in org else y0; oz = z1 if 't' in org else z0; o = B().box(((x0 + x1) / 2, (y0 + y1) / 2 - oy, (z0 + z1) / 2 - oz), (abs(x0 - x1), y1 - y0, z1 - z0), C[mat] if isinstance(mat, str) else mat).build(name, None, bevel); o.location = (0, oy, oz); return o
def put(o, x, y, z=0., head=0., k=1.): grow(o, k); o.location = (x, y, z); o.rotation_euler.z = head
def people(n, k0=0): return [worker(f'w{k0 + k}', k + k0) for k in range(n)]


class Traffic:
    """Cars on roads along x (into the picture): lanes = (y, speed, start, colour[, van])."""
    def __init__(s, W, *lanes): s.W = W; s.c = [(toycar(f'tr{i}{q[3][1:]}', q[3], len(q) > 4 and q[4]), *q[:3]) for i, q in enumerate(lanes)]
    def run(s, z=0., k=1., t=None, m=2.6, size=1.):
        """z = height of the road (number or function of y)."""
        t = NOW[0] if t is None else t
        for o, y, v, x0 in s.c: L = s.W - 1; x = -.5 - (-(x0 + v * t)) % L; drive(o, x, y, z(y) if callable(z) else z, s.W, 0 if v > 0 else math.pi, k * size, m)
class TrafficY:
    """Cars on a road across the picture (along y): lanes = (x, speed, start, colour[, van])."""
    def __init__(s, y0, y1, *lanes): s.a, s.b = y0, y1; s.c = [(toycar(f'ty{i}{q[3][1:]}', q[3], len(q) > 4 and q[4]), *q[:3]) for i, q in enumerate(lanes)]
    def run(s, z=0., k=1., t=None, size=1., m=2.6):
        t = NOW[0] if t is None else t
        for o, x, v, u0 in s.c: L = s.b - s.a; u = (u0 + v * t) % L; q = min(u, L - u); y = s.a + u; o.location = (x, y, float(z(y)) if callable(z) else z); o.rotation_euler = (0 if not callable(z) else 0, 0, math.copysign(math.pi / 2, v)); grow(o, k * size * c01((q - m) / .7))


def roadx(name, y0, y1, W, z=0., mat='asph', lines=True, edge=None):
    """Road into the picture between y0 and y1."""
    b = B(); b.box((-W / 2 + .01, (y0 + y1) / 2, z + .02), (W, y1 - y0, .10), C[mat]); n = int((W - 1) / 2.8)
    if lines: [b.box((-1.4 - 2.8 * k, (y0 + y1) / 2, z + .085), (1.5, .15, .03), C['line']) for k in range(n)]; [b.box((-W / 2 + .01, q, z + .08), (W, .10, .025), C['line']) for q in (y0 + .25, y1 - .25)]
    if edge: [b.box((-W / 2 + .01, q, z + .05), (W, .25, .22), C[edge]) for q in (y0 - .1, y1 + .1)]
    return b.build(name)
def rails(name, y, W, z=0., gauge=1.5, ties=True, mat='wood'):
    """Track into the picture: sleepers and two rails; top of rail at z + .33."""
    b = B()
    if ties: [b.box((-.35 - .72 * k, y, z + .07), (.30, gauge + 1.0, .20), C[mat]) for k in range(int((W - .3) / .72))]
    [b.box((-W / 2 + .02, y + s * gauge / 2, z + q), (W, w, h), C['steel']) for s in (-1, 1) for q, w, h in ((.19, .22, .05), (.25, .07, .12), (.33, .13, .06))]; return b.build(name)
def railsy(name, x, y0, y1, z=0., gauge=1.5, step=.72):
    b = B(); [b.box((x, y, z + .07), (gauge + 1.0, .30, .20), C['wood']) for y in np.arange(y0 + .3, y1, step)]; [b.box((x + s * gauge / 2, (y0 + y1) / 2, z + q), (w, y1 - y0, h), C['steel']) for s in (-1, 1) for q, w, h in ((.19, .22, .05), (.25, .07, .12), (.33, .13, .06))]; return b.build(name)
def traincar(name, paint='#d8432e', L=6.2, nose=False):
    """Rail car, length along x, bottom of the wheels at z = 0."""
    p = flat('train' + paint, paint, .35); b = B(); h = 2.9; w = 2.3
    if nose: b.prism([(-L / 2, .55), (-L / 2, h), (L / 2 - 1.5, h), (L / 2 - .25, 1.7), (L / 2, .9), (L / 2, .55)], -w / 2, w / 2, p); b.prism([(L / 2 - 1.42, 2.72), (L / 2 - .40, 1.78), (L / 2 - .36, 1.80), (L / 2 - 1.36, 2.78)], -w / 2 + .2, w / 2 - .2, M['glass'])
    else: b.box((0, 0, (h + .55) / 2), (L, w, h - .55), p)
    b.box((0, 0, h + .04), (L - .3 - (1.5 if nose else 0), w - .3, .14), C['slate']); n = int((L - (2.2 if nose else .6)) / 1.15)
    for s in (-1, 1): [b.box((-L / 2 + .75 + 1.15 * k, s * w / 2, 2.0), (.80, .06, .85), M['glass']) for k in range(n)]; b.box((-(.7 if nose else 0), s * w / 2, 1.05), (L - (1.4 if nose else .02), .05, .22), C['white'])
    for x in (-L / 2 + 1.1, L / 2 - 1.3): b.box((x, 0, .45), (1.5, w - .5, .35), C['black']); [b.cyl((x + d, s * .70, .33), (x + d, s * .84, .33), .33, M['steel'], 18) for d in (-.42, .42) for s in (-1, 1)]
    return b.build(name, None, .05)
class Train:
    """Train on a track; axis 'x' (into the picture) or 'y' (across)."""
    def __init__(s, n=3, paint='#d8432e', axis='y', L=6.2): s.c = [traincar(f'tc{k}', paint, L, k == 0) for k in range(n)]; s.L = L + .35; s.ax = axis
    def at(s, u, x, z, lo, hi, k=1., sgn=1):
        """u = position of the front along the track; cars show only between lo and hi."""
        for i, o in enumerate(s.c): p = u - sgn * (i + .5) * s.L; q = min(p - lo, hi - p) - s.L / 2; o.location = (x, p, z) if s.ax == 'y' else (p, x, z); o.rotation_euler.z = (math.pi / 2 if s.ax == 'y' else 0) + (0 if sgn > 0 else math.pi); grow(o, k * c01(q / .5 + 1))


def sheetwall(name, y, z0, z1, W, mat='steel', a=.22, p=1.1, t=.09, x0=.03):
    """Corrugated sheet-pile wall running into the picture at y; origin at its top (axis_ scales it down from there)."""
    P = []; x = x0; s = 1; P.append((x, y + a * s))
    while x > -W: P.append((x - p * .32, y + a * s)); s = -s; P.append((x - p * .5, y + a * s)); x -= p * .5
    P = [(max(q[0], -W), q[1]) for q in P]; n = len(P); V = [(q[0], q[1] - y + d, z - z1) for z in (z0, z1) for d in (-t, t) for q in P]; F = []
    for i in range(n - 1): F += [(i, i + 1, 2 * n + i + 1, 2 * n + i), (n + i + 1, n + i, 3 * n + i, 3 * n + i + 1), (2 * n + i, 2 * n + i + 1, 3 * n + i + 1, 3 * n + i)]
    F += [(n, 0, 2 * n, 3 * n), (n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1)]; o = add(name, nmesh(name, V, F, [C[mat]])); o.location = (0, y, z1); return o
def pilerow(name, y, r, z0, z1, W, step, mat='conc', x0=0., seg=22, taper=None):
    """Row of round piles into the picture; origin at the top."""
    b = B(); [b.cyl((x, 0, z0 - z1), (x, 0, 0), r if taper is None else taper, C[mat], seg, r) for x in np.arange(x0, -W + r * .5, -step)]; o = b.build(name); o.location = (0, y, z1); return o
def ibeam(name, L, h=.5, w=.4, mat='steel', t=.07): b = B(); b.box((0, 0, L / 2), (t, h, L), C[mat]); [b.box((0, s * h / 2, L / 2), (w, t, L), C[mat]) for s in (-1, 1)]; return b.build(name)


def cosy(a, b, n=33): return (a + b) / 2 - (b - a) / 2 * np.cos(np.linspace(0, math.pi, n))
def circgap(ys, *K):
    """Opening for round tunnels (y, z, r) in Ground.cut(gap=...)."""
    t, b = np.zeros(len(ys)), np.zeros(len(ys))
    for y, z, r in K:
        q = np.abs(ys - y) < r - 1e-4
        if r > .03: h = np.sqrt(np.maximum(r * r - (ys[q] - y) ** 2, 0)); t[q], b[q] = z + h, z - h
    return t, b
def bore(name, r, L, mat, seg=44, face=None, r1=None, x0=0.):
    """Inside of a round tunnel running back from the cut (axis = -x); face = material of its end; r1 = outer radius gives a ring with a front edge."""
    a = np.linspace(0, 2 * math.pi, seg, endpoint=False); q = lambda x, R_: [(x, R_ * math.cos(v), R_ * math.sin(v)) for v in a]; V = q(x0, r) + q(-L, r); F = [(i, (i + 1) % seg, seg + (i + 1) % seg, seg + i) for i in range(seg)]; mi = [0] * seg; sm_ = [True] * seg; ms = [C[mat] if isinstance(mat, str) else mat]
    if face: F.append(tuple(range(seg, 2 * seg))); mi.append(1); sm_.append(False); ms.append(C[face] if isinstance(face, str) else face)
    if r1: n = len(V); V += q(x0, r1); F += [(i, (i + 1) % seg, n + (i + 1) % seg, n + i) for i in range(seg)]; mi += [0] * seg; sm_ += [False] * seg
    return add(name, nmesh(name, V, F, ms, mi, sm_))


def ship(name, L=11., w=3.2, hull='navy', boxes=True):
    """Container ship, length along x, water line at z = 0."""
    b = B(); h = L / 2; V = [(-h, 1.5), (-h + .3, -.6), (h - 1.4, -.6), (h, 1.9), (h - 1.2, 1.5)]; b.prism(V, -w / 2, w / 2, C[hull]); b.box((-.2, 0, -.35), (L - 1.6, w + .02, .5), C['red']); b.box((-h + 1.1, 0, 2.6), (1.3, w - .4, 2.4), C['white']); b.box((-h + 1.15, 0, 3.4), (1.34, w - .3, .45), C['glass']); b.cyl((-h + .5, 0, 3.6), (-h + .5, 0, 4.7), .3, C['red'], 14)
    if boxes: r = np.random.default_rng(4); n = int((L - 4.4) / 1.55); [b.box((-h + 2.7 + 1.55 * i, -w / 2 + .55 + 1.0 * j, 1.5 + .45 + .9 * k), (1.45, .92, .84), C[('red', 'blue', 'yellow', 'green', 'white', 'terra')[r.integers(6)]]) for i in range(n) for j in range(int(w)) for k in range(2 if (i + j) % 3 else 3)]
    return b.build(name, None, .04)
def turbine(h=11., r=4.6, name='wt', col='white', d=.42, yaw=-.7):
    """Wind turbine: (tower object with its foot at the origin, rotor object; turn the rotor with rotation_euler.x)."""
    b = B(); b.cyl((0, 0, 0), (0, 0, h), d, C[col], 32, d * .58); u = Vector((math.cos(yaw), math.sin(yaw), 0)); n = B().box((-.35, 0, 0), (1.5, .66, .66), C[col]); tw = b.build(name); nc = n.build(name + 'n', tw, .08); nc.location = (0, 0, h + .15); nc.rotation_euler.z = yaw; b = B(); b.ball((.05, 0, 0), (.36, .30, .30), C[col], 20, 12)
    for k in range(3): q = 2 * math.pi * k / 3; f = lambda v: (.08, v * math.sin(q), v * math.cos(q)); b.cyl(f(.15), f(r * .26), .13, C[col], 12, .19); b.cyl(f(r * .26), f(r), .19, C[col], 12, .045)
    ro = b.build(name + 'r', tw); ro.location = (.62 * u.x, .62 * u.y, h + .15); ro.rotation_euler.z = yaw; ro.rotation_mode = 'ZYX'; return tw, ro
def block(name, y, z, w, h, mat, x0=.02, x1=-3., bevel=.03): return slab(name, y - w / 2, y + w / 2, z, z + h, mat, x0, x1, 'c', bevel)
def tilt(o, th, y, z):
    """Turn a thing about the point (y, z) of the section (about the x axis)."""
    o.rotation_mode = 'XYZ'; o.rotation_euler.x = th; c, s_ = math.cos(th), math.sin(th); a, b = o['y0'] - y, o['z0'] - z; o.location.y = y + a * c - b * s_; o.location.z = z + a * s_ + b * c
def home(o): o['y0'], o['z0'] = o.location.y, o.location.z; return o
def cable(name, r=.05, mat='black'): return rod(name, r, C[mat] if isinstance(mat, str) else mat, 8)
def layer(name, y, lo, hi, mat, x0=.02, x1=-12., skin=None):
    """Body between two curves lo(y) and hi(y) (arrays), pulled along x; made of narrow quads, so any shape works."""
    y = np.asarray(y, float); lo = np.broadcast_to(np.asarray(lo, float), y.shape); hi = np.broadcast_to(np.asarray(hi, float), y.shape); n = len(y); V = [(x, a, b) for x in (x0, x1) for z in (lo, hi) for a, b in zip(y, z)]; F = []; m = []
    for i in range(n - 1): F += [(i, i + 1, n + i + 1, n + i), (2 * n + i + 1, 2 * n + i, 3 * n + i, 3 * n + i + 1), (n + i, n + i + 1, 3 * n + i + 1, 3 * n + i), (i + 1, i, 2 * n + i, 2 * n + i + 1)]; m += [0, 0, 1, 1]
    F += [(0, n, 3 * n, 2 * n), (2 * n - 1, n - 1, 3 * n - 1, 4 * n - 1)]; m += [1, 1]; q = lambda k: C[k] if isinstance(k, str) else k; o = add(name, nmesh(name, V, F, [q(mat), q(skin or mat)], m)); o.data.set_sharp_from_angle(angle=R(42)); return o
class Soft(Dyn):
    """Makes a finished object bendable: bend(f) moves every point by f(y) in z (f takes and returns arrays); move(f) takes and returns the whole point list."""
    def __init__(s, o):
        me = o.data; c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); s.V = c.reshape(-1, 3).copy(); s.V0 = s.V.copy(); s.F = [tuple(p.vertices) for p in me.polygons]; s.o = o; m = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', m); s.mi = m; s.box = box8(s.V); s.k = None; DYN[o.name] = s; VER[o.name] = 0
    def bend(s, f=None): V = s.V0.copy(); (V.__setitem__((slice(None), 2), V[:, 2] + f(V[:, 1] + s.o.location.y)) if f is not None else None); s.set(V)
    def move(s, f): s.set(f(s.V0.copy()))
def frame3(name, cols, floors, x1=-7., h=1.55, w=.34, mat='conc', over=.5, base=0., nx=2, walls=None):
    """Open concrete frame: columns at the y of cols, slabs between them (fine enough to bend with Soft)."""
    b = B(); a, c = min(cols) - over, max(cols) + over; n = int((c - a) / .45); e = np.linspace(a, c, n + 1); xs = np.linspace(-w / 2 + .02, x1 + w / 2, nx + 1)
    for f in range(1, floors + 1): [b.box(((x1 + .02) / 2, (p + q) / 2, base + f * h - .11), (abs(x1), q - p + .001, .22), C[mat]) for p, q in zip(e, e[1:])]
    for y in cols: [b.box((x, y, base + (f + .5) * h - .11), (w, w, h - .20), C[mat]) for x in xs for f in range(floors)]
    if walls:
        for f, i in walls: p, q = cols[i], cols[i + 1]; m = max(2, int((q - p) / .5)); g = np.linspace(p + w / 2, q - w / 2, m + 1); [b.box((-.16, (u + v) / 2, base + (f + .5) * h - .11), (.16, v - u + .001, h - .22), C['cream' if (f + i) % 3 else 'brick']) for u, v in zip(g, g[1:])]
    return b.build(name)


def stonepack(name, box, size=.20, mat='stone', seed=3, fill=.86, kinds=3):
    """Box ((x0, x1), (y0, y1), (z0, z1)) packed with loose stones as one mesh (for cages, rip-rap, drains, ballast). mat = one material or a list that is mixed stone by stone."""
    r = np.random.default_rng(seed); K = [rock_mesh(f'{name}k{k}', k + 60 + seed) for k in range(kinds)]; geo = [(np.array([v.co[:] for v in m.vertices]), [tuple(p.vertices) for p in m.polygons]) for m in K]; ax = [np.arange(a + size * .6, b - size * .5, size * 1.55) if b - a > 2 * size else np.array([(a + b) / 2]) for a, b in box]; V, F, n, mi = [], [], 0, []; mats = mat if isinstance(mat, (list, tuple)) else [mat]; lo, hi = np.array([q[0] for q in box]) + size * .35, np.array([q[1] for q in box]) - size * .35
    for x in ax[0]:
        for j, y in enumerate(ax[1]):
            for k, z in enumerate(ax[2]):
                v, f = geo[r.integers(kinds)]; q = Euler(tuple(r.uniform(0, 6, 3))).to_matrix(); R_ = np.array(q); s = size * r.uniform(.80, 1.28) * fill; c = np.array([x + ((j + k) % 2) * size * .75, y + (k % 2) * size * .6, z]) + r.uniform(-.42, .42, 3) * size; c = np.minimum(np.maximum(c, np.minimum(lo, hi)), np.maximum(lo, hi)); V.append(v @ R_.T * s + c); F += [tuple(i + n for i in p) for p in f]; n += len(v); mi += [int(r.integers(len(mats)))] * len(f)
    return add(name, nmesh(name, np.concatenate(V), F, [C[m] if isinstance(m, str) else m for m in mats], np.array(mi), True))
def wirebox(name, sx, sy, sz, mat='galv', n=6, t=.022):
    """Wire cage; origin at the middle of its base."""
    b = B(); m = C[mat] if mat in C else M[mat]; X, Y, Z_ = (np.linspace(-s / 2, s / 2, max(2, int(round(s * n / 1.2)) + 1)) for s in (sx, sy, sz)); Z_ = Z_ + sz / 2
    for z in (0, sz): [b.box((x, 0, z), (t, sy, t), m) for x in X]; [b.box((0, y, z), (sx, t, t), m) for y in Y]
    for y in (-sy / 2, sy / 2): [b.box((x, y, sz / 2), (t, t, sz), m) for x in X]; [b.box((0, y, z), (sx, t, t), m) for z in Z_]
    for x in (-sx / 2, sx / 2): [b.box((x, y, sz / 2), (t, t, sz), m) for y in Y]; [b.box((x, 0, z), (t, sy, t), m) for z in Z_]
    return b.build(name)
def again(o, name=None, parent=None): q = bpy.data.objects.new(name or o.name + 'i', o.data); bpy.context.scene.collection.objects.link(q); q.parent = parent; return q      # linked copy


def flat_(o, zc, x=.012): o.rotation_euler.x = -math.pi / 2; o.location = (x, 0, zc); return o                      # lay a halfcyl / halftube along y
def yspan(o, y0, y1, on=True): on = on and y1 - y0 > .02; vis(o, on); o.location.y = y0; o.scale.z = max(y1 - y0, .01)


def halfrev(name, prof, mat, seg=36, cutmat=None):
    """Half of a solid of revolution behind the cut face; prof = [(r, z), ...] from the bottom centre round the outside to the top centre."""
    P = list(prof); m = len(P); a = np.linspace(math.pi / 2, 1.5 * math.pi, seg + 1); V = [(r * math.cos(q), r * math.sin(q), z) for q in a for r, z in P]; F = [(i * m + k, (i + 1) * m + k, (i + 1) * m + k + 1, i * m + k + 1) for i in range(seg) for k in range(m - 1)]; n = len(F); L_ = [k for k in range(m)]; R_ = [seg * m + k for k in range(m)]
    F += [(R_[k], L_[k], L_[k + 1], R_[k + 1]) for k in range(m - 1)]; mi = np.array([0] * n + [1 if cutmat else 0] * (m - 1)); q = lambda c: C[c] if isinstance(c, str) else c; return add(name, nmesh(name, V, F, [q(mat)] + ([q(cutmat)] if cutmat else []), mi, np.array([True] * n + [False] * (m - 1))))
