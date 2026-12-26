"""3D kit for the cutaway models. Cut face at x = 0 looks at the camera; y runs across the screen; z is up."""
from base import *
from lib import *
vl = bpy.context.view_layer; VER = {}; DYN = {}


def hx(h): c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)
def flat(name, h, rough=.7, var=0., scale=1., metal=0., bump=0., bs=3.): return pmat(name, hx(h), rough, metal, var, scale, bump, bs)


C = dict(grass=flat('c_grass', '#93b566', .95, .16, .35), topsoil=flat('c_top', '#789a50', .95, .1, 1.), soil=flat('c_soil', '#bd8c62', .95, .13, .55, 0, .35, 2.2), soil2=flat('c_soil2', '#a9744a', .95, .14, .7, 0, .4, 2.5),
         weath=flat('c_weath', '#d8b07a', .95, .12, .6, 0, .35, 2.5), rock=flat('c_rock', '#93a0ad', .9, .10, .28, 0, .20, 1.6), lime=flat('c_lime', '#cfc7b4', .9, .10, .30, 0, .20, 1.6), clay=flat('c_clay', '#8a95a3', .9, .10, .5, 0, .25, 2.), clay2=flat('c_clay2', '#7a8794', .9, .10, .5, 0, .25, 2.),
         sand=flat('c_sand', '#e3c78c', .95, .10, 1.2, 0, .35, 6.), sand2=flat('c_sand2', '#d3b071', .95, .12, 1.2, 0, .4, 6.), fill=flat('c_fill', '#c79a6b', .95, .14, .9, 0, .4, 3.), stone=flat('c_stone', '#d9c3a3', .9, .12, 1.5), gravel=flat('c_gravel', '#b3a48a', .95, .14, 2.2, 0, .5, 7.),
         asph=flat('c_asph', '#4a5058', .9, .06, .8), asph2=flat('c_asph2', '#33383f', .85, .05, .8), line=flat('c_line', '#ffffff', .6), conc=flat('c_conc', '#c6c3bb', .8, .05, .9), conc2=flat('c_conc2', '#b4b2ab', .85, .07, .9), wet=flat('c_wet', '#9b9a95', .5, .05, .9), pav=flat('c_pav', '#d5d0c4', .9, .06, 1.2),
         rail=flat('c_rail', '#c9d2d8', .35, 0, 1, .5), steel=flat('c_steel', '#53687a', .35, 0, 1, .4), grout=flat('c_grout', '#f2a33a', .6), yellow=flat('c_yel', '#ffd23c', .45), red=flat('c_red', '#e4472e', .45), blue=flat('c_blue', '#2f8fd0', .4), green=flat('c_green', '#3f9e63', .5), navy=flat('c_navy', '#1f3f5f', .5),
         hole=flat('c_hole', '#3a2a20', 1.), cave=flat('c_cave', '#8f8672', 1.), void=flat('c_void', '#7d4f30', 1., .14, .9), bark=flat('c_bark', '#8a6242', .9, .1, 2.), white=flat('c_white', '#f6f5f1', .7), cloud=flat('c_cloud', '#ffffff', 1.), rebar=flat('c_rebar', '#a4512b', .7), slurry=flat('c_slurry', '#a39a86', .35), water=flat('c_water', '#3d94cf', .12), waterd=flat('c_waterd', '#2f7fb8', .2),
         cream=flat('c_cream', '#f1e3c6', .85), terra=flat('c_terra', '#dd8a63', .85), sage=flat('c_sage', '#a9c0a0', .85), sky=flat('c_sky', '#9fbfd3', .85), brick=flat('c_brick', '#c46a4f', .9, .08, 1.5), roof=flat('c_roof', '#b5533c', .85, .06, 1.), slate=flat('c_slate', '#5d6b78', .8), glass=flat('c_glass', '#3f5f78', .15), wood=flat('c_wood', '#c08e5a', .85), black=flat('c_black', '#30343a', .7), ice=flat('c_ice', '#e8eef2', .6))


def foliage(name, top, bot):
    m = bpy.data.materials.new(name); nt, p = __import__('lib')._bsdf(m); g = nt.nodes.new('ShaderNodeNewGeometry'); q = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Normal'], q.inputs[0]); oi = nt.nodes.new('ShaderNodeObjectInfo')
    c = mixc(nt, ramp(nt, q.outputs[2], -.55, .95), hx(bot), hx(top)); h = nt.nodes.new('ShaderNodeHueSaturation'); nt.links.new(c, h.inputs['Color']); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .82; r.inputs['To Max'].default_value = 1.12; nt.links.new(oi.outputs['Random'], r.inputs['Value']); nt.links.new(r.outputs[0], h.inputs['Value'])
    nt.links.new(h.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95; return m


C['leaf'] = foliage('c_leaf', '#a3c465', '#4c7f42'); C['leaf2'] = foliage('c_leaf2', '#d3c665', '#8b9440'); C['fir'] = foliage('c_fir', '#64997a', '#2b5f52')
for k_, h_ in dict(blue='#2f7fc4', yellow='#f6b21b', orange='#f0742b', white='#f4f3ef', mast='#e3e6e8', dark='#474d55', black='#33383f', track='#4d4a47', steel='#aeb8bf', galv='#c9d2d8', rubber='#3a3a3c', glass='#31475a', soilm='#a9744a', gravelm='#b3a48a').items():
    p_ = next(n for n in M[k_].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); [M[k_].node_tree.links.remove(l) for l in list(p_.inputs['Base Color'].links)]; p_.inputs['Base Color'].default_value = (*hx(h_), 1)


# ------------------------------------------------------------------ show, hide, grow
def vis(o, on): o.hide_render = not bool(on)
def grow(o, s): s = float(s); vis(o, s > .004); o.scale = (max(s, .004),) * 3
def axis_(o, s, k=2): s = float(s); vis(o, s > .004); v = [1., 1., 1.]; v[k] = max(s, .004); o.scale = v
def bar(o, p, q, on=True):
    """Stretch a unit cylinder (0..1 along z) from p to q."""
    p, q = Vector(p), Vector(q); d = q - p; vis(o, on and d.length > .03)
    if d.length > .001: o.matrix_world = Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((1, 1, d.length, 1))
def rod(name, r, mat, seg=14): return B().cyl((0, 0, 0), (0, 0, 1), r, mat, seg).build(name)
def box8(P): lo, hi = P.min(0), P.max(0); return np.array([[a, b, c] for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for c in (lo[2], hi[2])], float)


class Dyn:
    """Mesh whose vertices are rewritten; remembers which part really changed."""
    def __init__(s, name, V, F, mats, mi=None, smooth=False): s.V = np.asarray(V, np.float32); s.F = [tuple(f) for f in F]; s.o = add(name, nmesh(name, s.V, F, mats, mi, smooth)); s.mi = None if mi is None else np.array(mi, np.int32); s.box = box8(s.V); DYN[s.o.name] = s; VER[s.o.name] = 0
    def set(s, V, mi=None):
        V = np.asarray(V, np.float32); ch = np.abs(V - s.V).max(1) > 2e-3; P = [V[ch], s.V[ch]] if ch.any() else []
        if mi is not None and (mi != s.mi).any(): bad = np.nonzero(mi != s.mi)[0]; P.append(V[np.unique(np.concatenate([s.F[i] for i in bad]))]); s.mi = np.array(mi, np.int32); s.o.data.polygons.foreach_set('material_index', s.mi)
        if not P: return
        s.V = V; s.box = box8(np.concatenate(P)); s.o.data.vertices.foreach_set('co', V.ravel()); s.o.data.update(); VER[s.o.name] += 1
    def span(s, V0, V1, M_):
        """World corners of the part that differs between two saved vertex sets."""
        ch = np.abs(V0 - V1).max(1) > 2e-3; P = np.concatenate([V0[ch], V1[ch]]) if ch.any() else V1[:1]; return np.array([list(M_ @ Vector(q)) for q in box8(P)])


class Sec:
    """Ground body: stacked layers on the cut face, an optional opening, an optional height field on top."""
    def __init__(s, name, ys, curves, mats, tops, topm=None, W=16., amp=.10, seed=3, flat=None, step=.6, x0=0., front=True, xs=None):
        s.ys = np.asarray(ys, float); n = s.n = len(s.ys); s.xs = x0 - (np.unique(np.round(np.concatenate([[0, .12], np.arange(step, W, step), [W]]), 4)) if xs is None else np.asarray(xs, float)); nx = s.nx = len(s.xs); s.X, s.Y = np.meshgrid(s.xs, s.ys, indexing='ij'); s.x0 = x0; s.nz = amp * fbm(s.X * .33 + 9, s.Y * .33, 3, seed) * (1 if flat is None else flat(s.ys)[None])
        s.cv = [np.broadcast_to(np.asarray(c, float), (n,)) for c in curves]; s.L = len(s.cv) - 1; s.gap = None; s.dz = 0.; s.mats = list(tops) + [m for m in mats if m not in tops]; I = np.arange(nx * n).reshape(nx, n); F = [np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)[:, ::-1]]; mi = [np.zeros(len(F[0]), int)]; b = nx * n; i = np.arange(n - 1); j = np.arange(nx - 1)
        for k in range(s.L):
            for _ in (0, 1): F.append(np.zeros((0, 4), int)) if not front else F.append(np.stack([b + i, b + n + i, b + n + i + 1, b + i + 1], 1)); mi.append(np.full(n - 1 if front else 0, s.mats.index(mats[k]))); b += 2 * n
        for e in (0, 1):
            for k in range(s.L): f = np.stack([b + j, b + nx + j, b + nx + j + 1, b + j + 1], 1); F.append(f if e else f[:, ::-1]); mi.append(np.full(nx - 1, s.mats.index(mats[k]))); b += 2 * nx
        s.nT = len(F[0]); s.xc = np.repeat((s.xs[:-1] + s.xs[1:]) / 2, n - 1); s.yc = np.tile((s.ys[:-1] + s.ys[1:]) / 2, nx - 1); s.mi = np.concatenate(mi); s.tm = topm
        if topm is not None: s.mi[:s.nT] = topm(s.xc, s.yc)
        F = np.concatenate(F); sm_ = np.zeros(len(F), bool); sm_[:s.nT] = True; s.d = Dyn(name, s.geo(), F, s.mats, s.mi, sm_); s.o = s.d.o

    def geo(s):
        T = s.cv[0][None] + s.nz + s.dz; T = np.broadcast_to(T, s.X.shape); V = [np.stack([s.X, s.Y, T], -1).reshape(-1, 3)]; hi = T[0]; n = s.n; s.T = T; x = np.full(n, s.x0)
        for k in range(1, s.L + 1):
            lo = np.minimum(hi, s.cv[k])
            if s.gap is None: g1 = g2 = lo
            else: gt, gb = s.gap; m = (gt + gb) / 2; ok = gt > gb; g1, g2 = np.clip(np.where(ok, gt, m), lo, hi), np.clip(np.where(ok, gb, m), lo, hi)
            V += [np.stack([x, s.ys, q], -1) for q in (hi, g1, g2, lo)]; hi = lo
        for e in (0, -1):
            hi = T[:, e]
            for k in range(1, s.L + 1): lo = np.minimum(hi, s.cv[k][e]); V += [np.stack([s.xs, np.full(s.nx, s.ys[e]), q], -1) for q in (hi, lo)]; hi = lo
        return np.concatenate(V)

    def set(s, curves=None, gap='keep', dz=None, topm=None):
        if curves is not None: s.cv = [np.broadcast_to(np.asarray(c, float), (s.n,)) for c in curves]
        if not isinstance(gap, str): s.gap = gap
        if dz is not None: s.dz = dz
        mi = s.mi.copy()
        if topm is not None: mi[:s.nT] = topm(s.xc, s.yc); s.mi = mi
        s.d.set(s.geo(), mi)

    def z(s, x, y): i = int(np.abs(s.xs - x).argmin()); return float(np.interp(y, s.ys, s.T[i]))


class Face:
    """Cut face as a displaced grid that follows the layers: rock rows get chiselled relief, a void pushes the grid inwards."""
    def __init__(s, name, ys, curves, mats, rows, rock=(), amp=.30, seed=73, x0=0., inner=None):
        s.ys = np.asarray(ys, float); n = len(s.ys); s.rows = rows; s.x0 = x0; s.lay = np.concatenate([np.repeat(np.arange(len(rows)), rows), [len(rows) - 1]]); R_ = len(s.lay); s.isr = np.isin(s.lay, rock); s.isr[[i for i in range(1, R_) if s.isr[i] and not s.isr[i - 1]]] = False; s.cv = curves; Y, Z = s.grid(); s.J = np.zeros((2,) + Y.shape); s.Xr = np.zeros(Y.shape)
        if len(rock):
            i0 = int(np.argmax(np.isin(s.lay, rock))); U = np.zeros(Y.shape); U[i0:] = np.linspace(0, 1, R_ - i0)[:, None]; ed = np.minimum(np.minimum(U, 1 - U) * 6, np.minimum(Y - s.ys[0], s.ys[-1] - Y) / 1.2).clip(0, 1); ed[:i0 + 1] = 0; s.J[0] = .16 * vnoise(Y * 2.1, Z * 2.1, seed - 2) * ed; s.J[1] = .16 * vnoise(Y * 2.1 + 30, Z * 2.1, seed - 1) * ed; y_, z_ = Y + s.J[0], Z + s.J[1]; s.Xr = ed * (.05 + amp * np.abs(fbm(y_ * .42 + z_ * .2, z_ * .62, 3, seed)) + amp / 3 * (vnoise(y_ * 1.7, z_ * 1.7, seed + 1) > .15))
        I = np.arange(R_ * n).reshape(R_, n); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1); k = s.lay[:-1]; F = []; mi = []; sm_ = []; inner = inner or mats; ms = list(dict.fromkeys(list(mats) + list(inner))); in_ = []
        for i in range(R_ - 1):
            r = k[i] in rock; f = [tuple(a) for a in q[i]]
            if r: f = [g for a, b, c, d in f for g in ((a, b, c), (a, c, d))]
            F += f; mi += [ms.index(mats[k[i]])] * len(f); in_ += [ms.index(inner[k[i]])] * len(f); sm_ += [not r] * len(f)
        s.m0, s.m1 = np.array(mi, np.int32), np.array(in_, np.int32); s.c0 = np.array([f[0] for f in F]); s.c1 = np.array([f[2] for f in F]); s.d = Dyn(name, s.geo(None), F, ms, mi, sm_); s.o = s.d.o; s.key = None
    def grid(s):
        n = len(s.ys); hi = np.broadcast_to(np.asarray(s.cv[0], float), (n,)); Z = []
        for k, m in enumerate(s.rows): lo = np.minimum(hi, np.broadcast_to(np.asarray(s.cv[k + 1], float), (n,))); Z += [hi + (lo - hi) * r / m for r in range(m)]; hi = lo
        return np.broadcast_to(s.ys, (len(Z) + 1, n)).copy(), np.array(Z + [hi])
    def geo(s, void):
        Y, Z = s.grid(); Y += s.J[0]; Z += s.J[1]; X = s.x0 + s.Xr
        if void is not None:
            rk = np.broadcast_to(s.isr[:, None], Y.shape); q, dep = void(Y, Z, rk); e = .02; gy, gz = (void(Y + e, Z, rk)[0] - q) / e, (void(Y, Z + e, rk)[0] - q) / e; g = np.sqrt(gy ** 2 + gz ** 2) + 1e-6; ds = (q - 1) / g; cell = .5 * (s.ys[1] - s.ys[0]) * 1.25; near = (np.abs(ds) < cell) & (g > .02); near[0] = near[-1] = False; near[:, [0, -1]] = False
            Y = np.where(near, Y - ds * gy / g, Y); Z = np.where(near, Z - ds * gz / g, Z); X = np.where(near, s.x0 + .02, np.where(q < 1, s.x0 - dep, s.x0 + s.Xr * np.clip(ds / .5, 0, 1)))
        return np.stack([X, Y, Z], -1).reshape(-1, 3)
    def set(s, curves=None, void=None, key=None):
        if key is not None and key == s.key: return
        s.key = key
        if curves is not None: s.cv = curves
        V = s.geo(void); s.d.set(V, np.where((V[s.c0, 0] < s.x0 - .12) | (V[s.c1, 0] < s.x0 - .12), s.m1, s.m0)); s.o.data.set_sharp_from_angle(angle=R(38))


def ell(Y, Z, y, z, a, b, d):
    """Half ellipsoid cavity: q < 1 inside, with its depth behind the cut."""
    if min(a, b) < .02: return np.full(Y.shape, 9.), np.zeros(Y.shape)
    q = np.sqrt(((Y - y) / a) ** 2 + ((Z - z) / b) ** 2); return q, d * np.clip(1 - q * q, 0, 1) ** .72
def join(*p): return np.minimum.reduce([a for a, _ in p]), np.maximum.reduce([b for _, b in p])


def rockface(name, y0, y1, top, zb, mat, cut=None, slot=None, seed=73, amp=.30, x=.03, ny=96, nz=34):
    """Chiselled relief over a rock layer of the cut face. cut = opening, slot = calm strip for a buried part."""
    gy = np.linspace(y0, y1, ny); rt = np.asarray(top(gy), float) - .06; Yg, Ug = np.meshgrid(gy, np.linspace(0, 1, nz), indexing='ij'); Zg = rt[:, None] + (zb - rt[:, None]) * Ug; ed = np.minimum(np.minimum(Ug, 1 - Ug) * 6, np.minimum(Yg - y0, y1 - Yg) / 1.2).clip(0, 1)
    Yj = Yg + .22 * vnoise(Yg * 2.1, Zg * 2.1, seed - 2) * ed; Zj = Zg + .22 * vnoise(Yg * 2.1 + 30, Zg * 2.1, seed - 1) * ed; Xg = ed * (.05 + amp * np.abs(fbm(Yg * .42 + Zg * .2, Zg * .62, 3, seed)) + amp / 3 * (vnoise(Yg * 1.7, Zg * 1.7, seed + 1) > .15))
    if slot is not None: Xg = np.where(slot(Yj, Zj), .028 * np.clip(Xg / .35, 0, 1), Xg)
    I = np.arange(ny * nz).reshape(ny, nz); q = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); V = np.stack([x + Xg, Yj, Zj], -1).reshape(-1, 3)
    if cut is not None: q = q[~cut(V[q][:, :, 1].mean(1), V[q][:, :, 2].mean(1))]
    return add(name, nmesh(name, V, np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]), [mat], None, False))


_st = []
def stones(n, y0, y1, z0, z1, inside, mat=None, size=(.22, .62), gapd=1.0, seed=5):
    """Stones half buried in the cut face; returns (object, y, z) so a clip can move or hide them."""
    if not _st: _st.extend(rock_mesh(f'st{k}', k + 40) for k in range(3)); [me.materials.__setitem__(0, C['stone']) for me in _st]
    r = np.random.default_rng(seed); out = []
    for _ in range(n * 30):
        if len(out) >= n: break
        y, z = r.uniform(y0, y1), r.uniform(z0, z1)
        if not inside(y, z) or any((y - a) ** 2 + (z - c) ** 2 < gapd for _, a, c in out): continue
        o = add('stone', _st[len(out) % 3]); s = r.uniform(*size); o.rotation_euler = tuple(r.uniform(0, 6, 3)); o.scale = (s * .8, s, s); o.location = (0, y, z); out.append((o, y, z))
        if mat is not None: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mat
    return out


# ------------------------------------------------------------------ plants, people, traffic, buildings
def puff(name, h, mat, seed):
    r = np.random.default_rng(seed); b = B(); b.cyl((0, 0, -.3), (0, 0, h * .55), .16, C['bark'], 10, .10)
    for k in range(7):
        a = k * 2.4; q = .30 * h * (0 if k == 0 else r.uniform(.45, .75)); c = (q * math.cos(a), q * math.sin(a), h * (.80 if k == 0 else r.uniform(.46, .70))); rr = h * (.25 if k == 0 else r.uniform(.17, .23)); n0 = len(b.v); b.ball(c, rr, mat, 18, 11)
        V = np.array(b.v[n0:]); N = (V - np.array(c)) / rr; V += N * (rr * .11 * fbm(N[:, 0] * 2.1 + k * 7, N[:, 1] * 2.1 + N[:, 2] * 1.7, 2, seed)[:, None]); b.v[n0:] = [tuple(v) for v in V]
    return b.mesh(name)


def fir(name, h):
    b = B(); b.cyl((0, 0, -.3), (0, 0, h * .3), .15, C['bark'], 10)
    for k in range(4): z = h * (.16 + .20 * k); r = h * (.25 - .048 * k); n0 = len(b.v); b.cyl((0, 0, z), (0, 0, z + h * .30), r, C['fir'], 22, .02); V = np.array(b.v[n0:]); a = np.arctan2(V[:, 1], V[:, 0]); V[:, :2] *= (1 + .09 * np.sin(a * 6 + k))[:, None]; b.v[n0:] = [tuple(v) for v in V]
    return b.mesh(name)


_pl = {}
def plant(kind, x, y, z, s=1.):
    """kind: a, b, c = broadleaf; f = fir; s, t = bushes."""
    if not _pl: _pl.update(a=puff('pA', 4.6, C['leaf'], 1), b=puff('pB', 4.0, C['leaf2'], 2), c=puff('pC', 5.2, C['leaf'], 5), f=fir('fA', 5.6), s=puff('bA', 1.6, C['leaf'], 11), t=puff('bB', 1.35, C['leaf2'], 12))
    o = add('plant', _pl[kind]); o.location = (x, y, z - .06); o.scale = (s,) * 3; o.rotation_euler.z = x * 3.1 + y; o['s'] = s; return o


def toycar(name, h, van=False):
    pt = flat('car' + name, h, .28); b = B()
    if van: b.prism([(-2.4, .35), (-2.4, 2.1), (1.0, 2.15), (1.7, 1.3), (2.35, 1.1), (2.4, .35)], -.98, .98, pt); b.prism([(.85, 1.35), (.95, 1.98), (1.10, 1.98), (1.62, 1.35)], -1.0, 1.0, M['glass']); ax = 1.5
    else: b.prism([(-2.1, .30), (-2.15, .80), (-1.9, 1.0), (1.0, 1.0), (2.0, .85), (2.15, .6), (2.1, .30)], -.92, .92, pt); b.prism([(-1.75, .98), (-1.3, 1.55), (.2, 1.58), (1.0, .98)], -.80, .80, M['glass']); b.box((-.55, 0, 1.58), (1.55, 1.52, .08), pt); ax = 1.3
    for x in (-ax, ax):
        for s in (-1, 1): b.cyl((x, s * .70, .36), (x, s * 1.0, .36), .36, M['rubber'], 20); b.cyl((x, s * .98, .36), (x, s * 1.02, .36), .18, M['galv'], 14)
    e = 2.36 if van else 2.12
    for s in (-1, 1): b.box((e, s * .6, .68), (.08, .34, .16), C['line']); b.box((-e, s * .62, .72), (.08, .30, .16), C['red'])
    o = b.build(name, None, .09); o.modifiers[0].segments = 3; return o


def worker(name, k=0): return add(name, worker_mesh(name, M['vest'] if k % 2 else M['vesty'], M['helmw'] if k % 3 else M['helmy']))


def tower(name, sx, sy, h, wall, floors, cx, cy, roof='conc2', base='conc', shop=False, trim='white', hut=True):
    """Flat-roofed building, origin at the middle of its base."""
    b = B(); b.box((0, 0, h / 2), (sx, sy, h), C[wall]); b.box((0, 0, .28), (sx + .12, sy + .12, .56), C[base]); b.box((0, 0, h + .12), (sx + .24, sy + .24, .34), C[trim]); b.box((0, 0, h + .20), (sx - .5, sy - .5, .30), C[roof]); (b.box((-sx * .15, sy * .12, h + .85), (sx * .28, sy * .24, 1.2), C[wall]), b.cyl((sx * .22, -sy * .2, h + .2), (sx * .22, -sy * .2, h + 1.0), .32, M['galv'], 14)) if hut else b.box((-sx * .15, sy * .12, h + .50), (sx * .30, sy * .26, .5), M['galv'])
    fh = (h - .6) / floors
    for f in range(floors):
        z = .6 + fh * (f + .52); g = shop and f == 0; hh = fh * (.70 if g else .52)
        for n_, L_, e, ax in ((cx, sx, sy / 2, 0), (cy, sy, sx / 2, 1)):
            for i in range(n_):
                w = L_ / n_ * (.80 if g else .50); q = -L_ / 2 + L_ * (i + .5) / n_
                for sgn in ((1, -1) if ax == 0 else (1,)):
                    if ax == 0: b.box((q, sgn * e, z), (w + .16, .10, hh + .16), C[trim]); b.box((q, sgn * (e + .02), z), (w, .12, hh), C['glass'])
                    else: b.box((e, q, z), (.10, w + .16, hh + .16), C[trim]); b.box((e + .02, q, z), (.12, w, hh), C['glass'])
        if shop and f == 0: b.box((sx / 2 + .35, 0, z + hh / 2 + .22), (.75, sy * .94, .10), C['red']); b.box((0, sy / 2 + .35, z + hh / 2 + .22), (sx * .94, .75, .10), C['red'])
    return b.build(name, None, .035)


def house(name, sx, sy, h, wall='cream', roof='roof'):
    """Gable-roofed house; ridge along x."""
    b = B(); b.box((0, 0, h / 2), (sx, sy, h), C[wall]); b.box((0, 0, .2), (sx + .1, sy + .1, .4), C['conc']); r = h + sy * .42; n = [(-sy / 2, h), (sy / 2, h), (0, r)]
    V = [(x, y, z) for x in (-sx / 2, sx / 2) for y, z in n]; b.raw(V, [(0, 1, 2), (5, 4, 3)], C[wall]); t = .26; o = .42
    for s in (-1, 1): a = (s * (sy / 2 + o), h - o * .84); V = [(x, y, z) for x in (-sx / 2 - o, sx / 2 + o) for y, z in ((a[0], a[1]), (0, r), (0, r + t), (a[0], a[1] + t))]; b.raw(V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], C[roof])
    b.box((-sx * .22, sy * .18, r - .1), (.7, .7, 1.7), C['brick'])
    for x, y, w, hh, z, ax in ((sx / 2, -sy * .24, 1.2, 1.2, h * .56, 1), (sx / 2, sy * .26, 1.1, 2.1, 1.15, 2), (sx * .22, sy / 2, 1.3, 1.2, h * .56, 0), (-sx * .22, sy / 2, 1.3, 1.2, h * .56, 0)):
        if ax: b.box((x, y, z), (.10, w + .18, hh + .18), C['white']); b.box((x + .02, y, z), (.12, w, hh), C['glass'] if ax == 1 else C['wood'])
        else: b.box((x, y, z), (w + .18, .10, hh + .18), C['white']); b.box((x, y + .02, z), (w, .12, hh), C['glass'])
    return b.build(name, None, .03)


def lamp(x, y, z=0., face=1): b = B(); b.cyl((0, 0, 0), (0, 0, 5.2), .075, C['slate'], 10); b.cyl((0, 0, 5.15), (0, face * 1.3, 5.4), .055, C['slate'], 8); b.box((0, face * 1.35, 5.36), (.30, .75, .12), C['slate']); b.box((0, face * 1.35, 5.28), (.22, .6, .06), C['white']); o = b.build('lamp'); o.location = (x, y, z); return o
def boxat(name, c, d, mat, bevel=0.): return B().box(c, d, C[mat] if isinstance(mat, str) else mat).build(name, None, bevel)


def cloudobj():
    b = B()
    for c, r in (((0, 0, 0), 1.9), ((1.6, .9, -.25), 1.45), ((-1.7, -.7, -.2), 1.5), ((.4, 2.5, -.35), 1.25), ((-.5, -2.5, -.35), 1.3), ((.9, -1.3, .55), 1.4), ((-.9, 1.3, .5), 1.35)): b.ball(c, (r, r, r * .82), C['cloud'], 26, 14)
    return b.build('cloud')


def extrude(name, poly, x0, x1, mat, bevel=0.):
    """Section polygon [(y, z), ...] pulled along x from x0 to x1."""
    n = len(poly); V = [(x0, y, z) for y, z in poly] + [(x1, y, z) for y, z in poly]; F = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    o = add(name, nmesh(name, V, F, [C[mat] if isinstance(mat, str) else mat])); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if bevel: q = o.modifiers.new('b', 'BEVEL'); q.width = bevel; q.segments = 2; q.limit_method = 'ANGLE'; q.angle_limit = R(40)
    return o


# ------------------------------------------------------------------ light and camera
SUNV = (.62, .34, .74); sunl = bpy.data.lights.new('sun', 'SUN'); sunl.angle = R(7); sunl.energy = 3.3; sunl.color = (1, .955, .88); sun = add('sun', sunl); sun.rotation_euler = Vector(SUNV).to_track_quat('Z', 'Y').to_euler()
wd = bpy.data.worlds.new('w'); sc.world = wd
try: wd.use_nodes = True
except Exception: pass
wt = wd.node_tree; wt.nodes.clear(); bg_ = wt.nodes.new('ShaderNodeBackground'); wo = wt.nodes.new('ShaderNodeOutputWorld'); wt.links.new(bg_.outputs[0], wo.inputs[0]); tc = wt.nodes.new('ShaderNodeTexCoord'); sx_ = wt.nodes.new('ShaderNodeSeparateXYZ'); wt.links.new(tc.outputs['Generated'], sx_.inputs[0])
mr_ = wt.nodes.new('ShaderNodeMapRange'); mr_.inputs['From Min'].default_value = -.8; mr_.inputs['From Max'].default_value = .8; wt.links.new(sx_.outputs[2], mr_.inputs['Value']); wt.links.new(mixc(wt, mr_.outputs[0], (.62, .52, .44), (.62, .80, 1.0)), bg_.inputs[0]); wd.cycles.sampling_method = 'NONE'
cam_ = bpy.data.cameras.new('cam'); co = add('cam', cam_); sc.camera = co; cam_.sensor_fit = 'VERTICAL'; cam_.angle = R(FOV); cam_.clip_end = 900; cam_.clip_start = 5


def camera(v): o, d, r, u = basis(v); co.location = Vector(o); co.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler()


# ------------------------------------------------------------------ machines at work
DIG = [(-.75, .08, 1.10, .25, 0), (-.70, .14, 1.55, 1.0, 1), (-.45, -.32, 1.75, 1.45, 1), (.35, -.52, 1.45, 1.40, 1), (.95, -.46, 1.10, .30, 1), (.40, -.35, 1.25, .30, 0)]
def machine(root, k):
    """Show a machine at scale k (0 hides it)."""
    k = float(k); show(root, k > .02); root.scale = (max(k, .02),) * 3
def digging(e, x, y, z, head, u, flip=1, k=1.):
    """Excavator in a smooth dig-swing-dump cycle; u counts cycles."""
    v = (u % 1) * 6; i = int(v) % 6; f = v - int(v); f = f * f * (3 - 2 * f); a, b = DIG[i], DIG[(i + 1) % 6]; q = [mix(p, r, f) for p, r in zip(a[:4], b[:4])]; e.pose(x, y, z, head, q[0] * flip, *q[1:], bool(a[4])); machine(e.root, k)
def strip(o, p, q, s=1., on=True):
    """Flat strip (unit length along local z) laid on the cut face from p towards q."""
    p, q = Vector(p), Vector(q); d = q - p; L = d.length * s; vis(o, on and L > .02)
    if L > .001: e = d.normalized(); x = Vector((1, 0, 0)); o.matrix_world = Matrix.Translation(p) @ Matrix((x, e.cross(x), e)).transposed().to_4x4() @ Matrix.Diagonal((1, 1, L, 1))
def flatstrip(name, w, mat, t=.03): return B().box((0, 0, .5), (t, w, 1), C[mat]).build(name)
