"""SIDE=3d python render.py CLIP [still OUT.jpg PCT ROWS t1 t2 ...]   Workers share the frames; only what moved is drawn again."""
import sys, os, time
os.environ['SIDE'] = '3d'
from kit import *
import cv2
name = sys.argv[1]; clip, tl = load(name); clip.build(); NF = tl.NF; WD = f'{ROOT}/work/{name}'; CH = 48; THR = int(os.environ.get('THR', '1'))
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 6; c.use_adaptive_sampling = False; c.seed = 3; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.transparent_max_bounces = 2; c.caustics_reflective = c.caustics_refractive = False
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'FAST'; c.denoising_prefilter = 'FAST'; c.use_auto_tile = False; sc.render.use_persistent_data = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = THR
sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.compression = 5; sc.view_settings.view_transform = 'Khronos PBR Neutral'; still = len(sys.argv) > 2
RW, RH = 900, 1600; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = RW, RH, int(sys.argv[4]) if still else 100
c.use_light_tree = False
for m_ in bpy.data.materials:                                   # the fine bump is invisible after denoising (mean difference 0.14 of 255) and costs 12 % of the time
    if m_.node_tree: [m_.node_tree.links.remove(l) for l in list(m_.node_tree.links) if l.to_socket.name == 'Normal' and l.from_node.type == 'BUMP']
tmp = f'/tmp/r_{os.getpid()}.png'; OBJ = [o for o in bpy.data.objects if o.type == 'MESH']; SUN = np.array(Vector(SUNV).normalized())
def bgr(h): g = np.linspace(0, 1, h)[:, None, None]; return (np.array([240, 228, 208]) * (1 - g) + np.array([233, 241, 245]) * g).astype(np.float32)
def go(t): clip.pose(t); v = tl.cam(t); camera(v); aim_links(); return v
if still:
    I = []
    for a in sys.argv[6:]:
        t = when(tl, a); go(t); sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); x = cv2.imread(tmp, -1).astype(np.float32); al = x[..., 3:] / 255; y = (x[..., :3] * al + bgr(x.shape[0]) * (1 - al)).astype(np.uint8).copy(); f = min(NF - 1, int(round(t * FPS))); os.makedirs(WD + '/pv', exist_ok=True); cv2.imwrite(f'{WD}/pv/{f:05d}.jpg', cv2.resize(y, (900, 1600), interpolation=cv2.INTER_CUBIC), [1, 95]); cv2.imwrite(f'{WD}/pv/{f:05d}a.png', cv2.resize(x[..., 3].astype(np.uint8), (900, 1600))); cv2.putText(y, f'{a} {t:.1f}', (6, 18), 0, .5, (60, 40, 30), 1); I.append(y)
    r = int(sys.argv[5]); k = -(-len(I) // r); I += [I[-1] * 0 + 255] * (k * r - len(I)); cv2.imwrite(sys.argv[3], np.vstack([np.hstack(I[i * k:(i + 1) * k]) for i in range(r)]), [1, 90]); print('STILL ok, film', round(tl.end, 1), 's'); sys.exit()
BG = bgr(RH); OUT = WD + '/fr'; os.makedirs(OUT, exist_ok=True); os.makedirs(WD + '/lock', exist_ok=True)


def sig(): return {o.name: None if o.hide_render else (VER.get(o.name, 0),) + tuple(round(v, 4) for r in o.matrix_world for v in r) for o in OBJ}
def full_box(o): return np.array([list(o.matrix_world @ Vector(q)) for q in (box8(DYN[o.name].V) if o.name in DYN else o.bound_box)])
def part_box(o): return np.array([list(o.matrix_world @ Vector(q)) for q in DYN[o.name].box])
def rect(P, v): P = np.concatenate(P); s = np.clip((P[:, 2] - getattr(clip, 'FLOOR', -4.)) / SUN[2], 0, 26)[:, None]; u = project(np.concatenate([P, P - SUN * s, P - SUN * s * .5]), v) * RW / W_; a, b = u.min(0) - 14, u.max(0) + 14; return [int(max(0, a[0])), int(max(0, a[1])), int(min(RW, b[0])), int(min(RH, b[1]))]
def cluster(L):
    """Join changed rectangles where one bigger picture costs less than two; at most four pictures a frame."""
    L = [list(q) for q in L]; A = lambda q: (q[2] - q[0]) * (q[3] - q[1]); U = lambda p, q: [min(p[0], q[0]), min(p[1], q[1]), max(p[2], q[2]), max(p[3], q[3])]
    while len(L) > 1:
        g, i, j = min((A(U(L[i], L[j])) - A(L[i]) - A(L[j]), i, j) for i in range(len(L)) for j in range(i))
        if g > .055 * RW * RH and len(L) <= 4: break
        u = U(L[i], L[j]); L = [q for k, q in enumerate(L) if k not in (i, j)] + [u]
    return L
def draw(r=None):
    """Full picture, or only the rectangle r of it: colour (premultiplied) and alpha."""
    sc.render.use_border = sc.render.use_crop_to_border = r is not None
    if r: sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = (r[0] + .02) / RW, (r[2] + .02) / RW, 1 - (r[3] - .02) / RH, 1 - (r[1] - .02) / RH
    sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); x = cv2.imread(tmp, -1).astype(np.float32)
    if r is not None and x.shape[:2] != (r[3] - r[1], r[2] - r[0]): x = cv2.resize(x, (r[2] - r[0], r[3] - r[1]), interpolation=cv2.INTER_LINEAR); STAT['off'] += 1
    x[..., :3] *= x[..., 3:] / 255; return x


# ------------------------------------------------------------------ pictures between two drawn ones (warp.c)
import ctypes as ct
LIB = ct.CDLL(ROOT + '/warp.so'); F_, I_, U_ = (np.ctypeslib.ndpointer(t, flags='C') for t in (np.float32, np.int32, np.uint8)); STAT = dict(off=0)
class Cam(ct.Structure): _fields_ = [('o', ct.c_float * 3), ('d', ct.c_float * 3), ('r', ct.c_float * 3), ('u', ct.c_float * 3), ('f', ct.c_float), ('cx', ct.c_float), ('cy', ct.c_float)]
class Src(ct.Structure): _fields_ = [('X', ct.c_void_p), ('vis', ct.c_void_p), ('mat', ct.c_void_p), ('iz', ct.c_void_p), ('id', ct.c_void_p), ('P', ct.c_void_p), ('c', Cam)]
LIB.project_all.argtypes = [ct.POINTER(Cam), F_, ct.c_int, F_]; LIB.raster.argtypes = [F_, I_, U_, ct.c_int, ct.c_int, ct.c_int, ct.c_int, ct.c_int, ct.c_int, F_, I_]
LIB.warp.argtypes = [ct.c_int] * 7 + [I_, I_, U_, U_, F_, F_, I_, ct.POINTER(Src), ct.POINTER(Src), ct.c_float, ct.c_int, F_, U_]; LIB.fill.argtypes = [F_, U_, ct.c_int, ct.c_int, ct.c_int]
def cam(v): o, d, r, u = basis(v); q = Cam(); q.o[:], q.d[:], q.r[:], q.u[:] = map(list, (o, d, r, u)); q.f = RH / 2 / math.tan(math.radians(FOV / 2)); q.cx, q.cy = RW / 2, RH / 2; return q


class Geo:
    """All triangles of the model once; the corner positions follow the state of a picture."""
    def __init__(s):
        dg = bpy.context.evaluated_depsgraph_get(); s.loc, T, O, MI, s.sl, s.tl = {}, [], [], [], {}, {}; nv = nt = 0; mem = {}
        for k, o in enumerate(OBJ):
            key = ('mesh', o.data.name) if not o.modifiers else ('object', o.name)
            if o.name in DYN:
                F = []; m = []
                for i, f in enumerate(DYN[o.name].F): [(F.append((f[0], f[j], f[j + 1])), m.append(i)) for j in range(1, len(f) - 1)]
                V, F, m = DYN[o.name].V, np.array(F, np.int32), np.array(m, np.int32)
            elif key in mem: V, F, m = mem[key]
            else:
                e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); F = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', F); m = np.zeros(len(F) // 3, np.int32); V, F = V.reshape(-1, 3), F.reshape(-1, 3); e.to_mesh_clear(); mem[key] = V, F, m
            s.loc[o.name] = V; s.sl[o.name] = slice(nv, nv + len(V)); s.tl[o.name] = slice(nt, nt + len(F)); T.append(F + nv); O.append(np.full(len(F), k, np.int32)); MI.append(m); nv += len(V); nt += len(F)
        s.T = np.ascontiguousarray(np.concatenate(T), np.int32); s.O = np.ascontiguousarray(np.concatenate(O), np.int32); s.MI = MI; s.nv, s.nt = nv, nt
    def put(s, S, old=None):
        """Corner positions, visibility and colours for a state; only what differs from the old set is worked out again."""
        if old is None: X, vis, mat, sg, Vs = np.zeros((s.nv, 3), np.float32), np.zeros(s.nt, np.uint8), np.zeros(s.nt, np.uint8), {}, {}
        else: X, vis, mat, sg, Vs = old.X.copy(), old.vis.copy(), old.mat.copy(), dict(old.sg), dict(old.Vs)
        for k, o in enumerate(OBJ):
            n = o.name; q = S[1][n]
            if n in sg and sg[n] == q: continue
            sg[n] = q; vis[s.tl[n]] = q is not None
            if q is None: continue
            M_ = np.array(q[1:], np.float64).reshape(4, 4); V = S[2][n] if n in DYN else s.loc[n]; X[s.sl[n]] = V @ M_[:3, :3].T.astype(np.float32) + M_[:3, 3].astype(np.float32)
            if n in DYN and S[3].get(n) is not None: mat[s.tl[n]] = (S[3][n][s.MI[k]] + 1).astype(np.uint8)
        r = type('G', (), {})(); r.X, r.vis, r.mat, r.sg, r.Vs, r.c, r.v = X, vis, mat, sg, Vs, cam(S[0]), S[0]; r.s = np.empty((s.nv, 3), np.float32); LIB.project_all(ct.byref(r.c), X, s.nv, r.s); return r
    def ras(s, g, ss=1, r=None):
        r = r or [0, 0, RW, RH]; w, h = (r[2] - r[0]) * ss, (r[3] - r[1]) * ss; iz, id_ = np.empty((h, w), np.float32), np.empty((h, w), np.int32); LIB.raster(g.s, s.T, g.vis, s.nt, ss, *r, iz, id_); return iz, id_


def state(f): v = go(f / FPS); s = sig(); return v, s, {o.name: DYN[o.name].V for o in OBJ if o.name in DYN and s[o.name] is not None}, {o.name: DYN[o.name].mi for o in OBJ if o.name in DYN and DYN[o.name].mi is not None and s[o.name] is not None}
CR = {}
def corners(o):
    if o.name not in CR: CR[o.name] = np.c_[np.array(o.bound_box, float), np.ones(8)]
    return CR[o.name]
def shift(A, B):
    """Largest movement of a thing (pixels of 1080) between two states; big when something large appears or goes."""
    k = 1080 / A[0][3]; m = 0.
    for o in OBJ:
        n = o.name; p, q = A[1][n], B[1][n]
        if p == q: continue
        if p is None or q is None: z = q if p is None else p; s_ = (np.abs(corners(o)[:, :3]).max(0) if n not in DYN else np.abs(A[2].get(n, B[2].get(n))).max(0)) * np.abs(np.array(z[1:]).reshape(4, 4)[:3, :3]).sum(0); m = max(m, min(30., s_.max() * k)); continue
        Ma, Mb = np.array(p[1:]).reshape(4, 4), np.array(q[1:]).reshape(4, 4)
        if n in DYN:
            Va, Vb = A[2][n], B[2][n]
            d = np.linalg.norm(Va - Vb, axis=1).max() * np.abs(Ma[:3, :3]).sum(1).max() if p[1:] == q[1:] else np.linalg.norm((Va @ Ma[:3, :3].T + Ma[:3, 3]) - (Vb @ Mb[:3, :3].T + Mb[:3, 3]), axis=1).max()
        else: C_ = corners(o); d = np.linalg.norm(C_ @ Ma[:3].T - C_ @ Mb[:3].T, axis=1).max()
        m = max(m, d * k)
        if m > 400: return m
    return m
def sweep(a, b):
    """Pixels (of 1080) the whole picture moves between two cameras."""
    if np.abs(a - b).max() < 1e-6: return 0.
    P = b[:3] + np.array([(x, y, z) for x in (0, -9) for y in (-7, 7) for z in (-5, 4)]); return np.abs(project(P, a) - project(P, b)).max()


def changed(S0, S1, box0):
    """Rectangles (pixels) that differ between two states seen by the camera of S1."""
    L = []
    for o in OBJ:
        n = o.name; p, q = S0[1][n], S1[1][n]
        if p == q: continue
        if p is not None and q is not None: P = [boxof(o, S1), box0[n]] if n not in DYN or p[1:] != q[1:] else [DYN[n].span(S0[2][n], S1[2][n], Matrix(np.array(q[1:]).reshape(4, 4).tolist()))] if (S0[2][n] is not S1[2][n]) and not (S0[3].get(n) is not None and (S0[3][n] != S1[3][n]).any()) else [boxof(o, S1)]
        elif q is not None: P = [boxof(o, S1)]
        else: P = [box0[n]]
        r = rect(P, S1[0])
        if r[2] - r[0] > 4 and r[3] - r[1] > 4: L.append(r)
    return cluster(L)
def boxof(o, S): M_ = np.array(S[1][o.name][1:]).reshape(4, 4); C_ = np.c_[box8(S[2][o.name]), np.ones(8)] if o.name in DYN else corners(o); return C_ @ M_[:3].T
def boxes(S, S0=None, B0=None): return {o.name: (B0[o.name] if S0 and S0[1][o.name] == S[1][o.name] and o.name in B0 else boxof(o, S)) for o in OBJ if S[1][o.name] is not None}


def paste(P, r):
    """Draw rectangle r again and blend its border into the picture."""
    a_ = draw(r); k = 5; x0, y0, x1, y1 = r; h, w = y1 - y0, x1 - x0; m = np.zeros((h + 2 * k, w + 2 * k), np.float32); m[k + (2 if y0 else 0):k + h - (2 if y1 < RH else 0), k + (2 if x0 else 0):k + w - (2 if x1 < RW else 0)] = 1
    if not y0: m[:k] = m[k]
    if y1 >= RH: m[-k:] = m[-k - 1]
    if not x0: m[:, :k] = m[:, k:k + 1]
    if x1 >= RW: m[:, -k:] = m[:, -k - 1:-k]
    m = np.minimum(cv2.blur(cv2.erode(m, np.ones((2 * k + 1,) * 2)), (2 * k + 1,) * 2), m)[k:-k, k:-k][..., None]; P[y0:y1, x0:x1] = P[y0:y1, x0:x1] * (1 - m) + a_ * m; return (x1 - x0) * (y1 - y0) / RW / RH


BGk = BG / 255
def save(f, P): al = P[..., 3:]; im = P[..., :3] + BGk * (255 - al); cv2.imwrite(f'{OUT}/{f:05d}.jpg', cv2.convertScaleAbs(im), [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111]); cv2.imwrite(f'{OUT}/{f:05d}a.png', cv2.convertScaleAbs(al), [cv2.IMWRITE_PNG_COMPRESSION, 1])
def src(g, iz, id_, P): q = Src(); q.X, q.vis, q.mat, q.iz, q.id, q.P = (a.ctypes.data for a in (g.X, g.vis, g.mat, iz, id_, P)); q.c = g.c; return q


STEPS = [int(v) for v in os.environ.get('STEPS', '12,8,6,4,3,2').split(',')]; LIM = float(os.environ.get('LIM', 42)); HOLE = int(os.environ.get('HOLE', 30)); G = Geo(); KEY = {}
def between(f, a, b, Ka, Kb):
    """Draw picture f from the key pictures a and b (Ka, Kb = state, picture, geometry, depth, numbers)."""
    S = state(f); g = G.put(S, Ka['g']); same = np.abs(S[0] - Ka['S'][0]).max() < 1e-6 and np.abs(S[0] - Kb['S'][0]).max() < 1e-6; u = (f - a) / (b - a); kind = np.zeros(G.nt, np.uint8)
    for o in OBJ:
        n = o.name; p, q, r = Ka['S'][1][n], S[1][n], Kb['S'][1][n]
        if p == q == r: continue
        kind[G.tl[n]] = 2 if n in DYN and (p is None or r is None or q is None or p[1:] == q[1:] == r[1:]) else 1
    if same:
        P = Ka['P'] if Ka['P'] is Kb['P'] else cv2.addWeighted(Ka['P'], 1 - u, Kb['P'], u, 0); L = cluster([w for w in (rectp(o, Ka['S'], S, Kb['S']) for o in OBJ) if w]); P = P.copy() if L else P
    else: P = np.empty((RH, RW, 4), np.float32); L = [[0, 0, RW, RH]]
    bad = 0
    for r in L:
        w, h = r[2] - r[0], r[3] - r[1]; iz, id_ = G.ras(g, 2, r); out = np.empty((h, w, 4), np.float32); hole = np.empty((h, w), np.uint8); n = LIB.warp(RW, RH, 2, *r, G.T, G.O, kind, g.mat, g.X, g.s, id_, ct.byref(src(Ka['g'], Ka['iz'], Ka['id'], Ka['P'])), ct.byref(src(Kb['g'], Kb['iz'], Kb['id'], Kb['P'])), u, int(same), out, hole)
        if n: LIB.fill(out, hole, w, h, 40)
        P[r[1]:r[3], r[0]:r[2]] = out
        if n > HOLE * 4:
            k, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate((hole >= 2).astype(np.uint8), np.ones((5, 5), np.uint8))); m = (hole >= 2); Q = [[r[0] + x - 14, r[1] + y - 14, r[0] + x + a_ + 14, r[1] + y + b_ + 14] for j, (x, y, a_, b_, _) in enumerate(st) if j and m[lb == j].sum() > HOLE]
            for q in cluster([[max(0, q[0]), max(0, q[1]), min(RW, q[2]), min(RH, q[3])] for q in Q]): STAT['ar'] = STAT.get('ar', 0) + paste(P, q); bad += 1
    return P, bad, S
def rectp(o, *Ss):
    """Pixels a thing covers in three neighbouring pictures (without its shadow), if it moves at all."""
    n = o.name; q = [S[1][n] for S in Ss]
    if q[0] == q[1] == q[2]: return None
    B_ = [boxof(o, S) for S, z in zip(Ss, q) if z is not None]
    if not B_: return None
    if n in DYN and None not in q and q[0][1:] == q[1][1:] == q[2][1:]: V = [S[2][n] for S in Ss]; mi = [S[3].get(n) for S in Ss]; ch = (np.abs(V[0] - V[1]).max(1) > 2e-3) | (np.abs(V[2] - V[1]).max(1) > 2e-3); B_ = [np.c_[box8(np.concatenate([v[ch] for v in V])), np.ones(8)] @ np.array(q[1][1:]).reshape(4, 4)[:3].T] if ch.any() and (mi[0] is None or not ((mi[0] != mi[1]).any() or (mi[1] != mi[2]).any())) else B_
    u = project(np.concatenate(B_), Ss[1][0]) * RW / W_; a, b = u.min(0) - 4, u.max(0) + 4; r = [int(max(0, a[0])), int(max(0, a[1])), int(min(RW, b[0])), int(min(RH, b[1]))]; return r if r[2] - r[0] > 1 and r[3] - r[1] > 1 else None


def key(S, P, old=None): g = G.put(S, old); iz, id_ = G.ras(g); return dict(S=S, P=P, g=g, iz=iz, id=id_)
NC = -(-NF // CH); NW = int(os.environ.get('NW', 2)); me_ = int(os.environ.get('ME', 0))
def take(prev):
    """Next free piece: the one right after the last, else the middle of the longest free run."""
    if os.environ.get('ONLY'): return int(os.environ['ONLY']) if prev is None else None
    while True:
        free = [k for k in range(NC) if not os.path.exists(f'{WD}/lock/{k:03d}')]
        if not free: return None
        if prev is not None and prev + 1 in free: k = prev + 1
        else:
            runs = []; [runs[-1].append(q) if runs and runs[-1][-1] == q - 1 else runs.append([q]) for q in free]; R_ = max(runs, key=len); k = R_[0] if (len(R_) == NC and me_ == 0) or len(R_) < 4 else R_[len(R_) // 2]
        try: os.mkdir(f'{WD}/lock/{k:03d}'); return k
        except FileExistsError: continue


ch = None; K0 = None; B0 = None; fk = None
while True:
    prev, ch = ch, take(ch)
    if ch is None: break
    t0 = time.time(); nf = npt = nb = nh = 0; STAT['ar'] = 0; ta = 0.; f0 = ch * CH; f1 = min(NF, f0 + int(os.environ.get('LEN', CH))) - 1; tw = 0.
    if K0 is None or fk != f0 - 1: S = state(f0); K0 = key(S, draw()); B0 = boxes(S); fk = f0; nf += 1; save(fk, K0['P'])
    while fk < f1:
        S0 = K0['S']; step = 1; S1 = None
        for k in STEPS:                                          # as many pictures apart as the movement allows
            if fk + k > f1: continue
            S = state(fk + k); d = shift(S0, S); w = sweep(S0[0], S[0])
            if d <= LIM * (1.35 if k == 2 else 1) and w <= 150: step, S1 = k, S; break
        f = fk + step; S1 = state(f); mv = np.abs(S1[0] - S0[0]).max() > 1e-6
        if mv: P = draw(); nf += 1
        else:
            L = changed(S0, S1, B0); P = K0['P'].copy() if L else K0['P']
            for r in L: ta += paste(P, r); npt += 1
        K1 = key(S1, P, K0['g']); B0 = boxes(S1, S0, B0); t1 = time.time()
        for j in range(fk + 1, f): Pj, bad, Sj = between(j, fk, f, K0, K1); nb += 1; nh += bad; save(j, Pj)
        if os.environ.get('TEST'):
            for j in range(fk + 1, f): state(j); x = draw(); im = x[..., :3] + BGk * (255 - x[..., 3:]); y = cv2.imread(f'{OUT}/{j:05d}.jpg').astype(np.float32); d_ = np.abs(im - y).max(2); print('TEST', j, 'step', step, 'mean', round(float(d_.mean()), 3), 'over 20:', int((d_ > 20).sum()), 'over 60:', int((d_ > 60).sum()), flush=True); cv2.imwrite(f'/tmp/tst/{j:05d}.jpg', np.hstack([np.clip(im, 0, 255), y, np.clip(cv2.merge([d_ * 3] * 3), 0, 255)]).astype(np.uint8), [1, 92])
        tw += time.time() - t1; save(f, P); K0 = K1; fk = f
    print(f'chunk {ch}/{NC} full {nf} part {npt} area {ta / max(1, npt):.2f} warp {nb} ({tw:.0f} s, again {nh} area {STAT["ar"]:.2f}) sec {time.time() - t0:.0f} off {STAT["off"]}', flush=True); open(f'{WD}/lock/{ch:03d}/done', 'w').close()
