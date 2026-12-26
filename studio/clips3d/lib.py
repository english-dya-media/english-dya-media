"""Small modelling kit on top of bpy: materials, mesh builder, machines, plants."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix

R = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
sc = bpy.context.scene
col = sc.collection
rng = np.random.default_rng(11)
random.seed(11)


# ------------------------------------------------------------------ noise
def _h(ix, iy, seed):
    h = (ix * 374761393 + iy * 668265263 + seed * 974634777) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFF) / 65535.0


def vnoise(x, y, seed=0):
    x = np.asarray(x, float); y = np.asarray(y, float)
    ix = np.floor(x).astype(np.int64); iy = np.floor(y).astype(np.int64)
    fx = x - ix; fy = y - iy
    u = fx ** 3 * (fx * (fx * 6 - 15) + 10); v = fy ** 3 * (fy * (fy * 6 - 15) + 10)
    a = _h(ix, iy, seed); b = _h(ix + 1, iy, seed); c = _h(ix, iy + 1, seed); d = _h(ix + 1, iy + 1, seed)
    return ((a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v) * 2 - 1


def fbm(x, y, octv=4, seed=0):
    s = 0; a = 1; t = 0
    for i in range(octv):
        s = s + a * vnoise(x + 17.3 * i, y - 9.1 * i, seed + i); t += a
        x = x * 2.03; y = y * 2.03; a *= .5
    return s / t


def sm(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ materials
def _bsdf(m):
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree
    p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None:
        p = nt.nodes.new('ShaderNodeBsdfPrincipled')
        o = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None) or nt.nodes.new('ShaderNodeOutputMaterial')
        nt.links.new(p.outputs[0], o.inputs[0])
    return nt, p


def mixc(nt, fac, a, b):
    n = nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'
    for sock, val in ((n.inputs[0], fac), (n.inputs[6], a), (n.inputs[7], b)):
        if hasattr(val, 'links') or isinstance(val, bpy.types.NodeSocket): nt.links.new(val, sock)
        elif isinstance(val, (int, float)): sock.default_value = val
        else: sock.default_value = (*val, 1)
    return n.outputs[2]


def noise(nt, vec, scale, detail=3, rough=.55):
    n = nt.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
    n.inputs['Roughness'].default_value = rough
    if vec is not None: nt.links.new(vec, n.inputs['Vector'])
    return n.outputs[0]


def ramp(nt, sock, a, b):
    n = nt.nodes.new('ShaderNodeMapRange'); n.inputs['From Min'].default_value = a; n.inputs['From Max'].default_value = b
    nt.links.new(sock, n.inputs['Value']); return n.outputs[0]


def tilefbm(n, f0, octv, seed, ridged=False):
    g = (np.arange(n) + .5) / n; r = np.random.default_rng(seed); out = 0; a = 1; t = 0; f = f0
    for _ in range(octv):
        L = r.uniform(-1, 1, (f, f)); p = g * f; i = np.floor(p).astype(int); u = p - i; u = u ** 3 * (u * (u * 6 - 15) + 10); j = (i + 1) % f; i = i % f
        A = L[np.ix_(i, i)] * (1 - u)[None] + L[np.ix_(i, j)] * u[None]; C = L[np.ix_(j, i)] * (1 - u)[None] + L[np.ix_(j, j)] * u[None]; v = A * (1 - u)[:, None] + C * u[:, None]
        out = out + a * ((1 - 2 * np.abs(v)) if ridged else v); t += a; a *= .56; f *= 2
        if f > n // 2: break
    lo, hi = np.percentile(out, (1.5, 98.5)); return np.clip((out - lo) / (hi - lo), 0, 1)


def tile_image(n=1536):
    im = bpy.data.images.new('tile', n, n, alpha=True, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'
    px = np.stack([tilefbm(n, 3, 8, 1), tilefbm(n, 14, 6, 2), tilefbm(n, 6, 7, 3, True), tilefbm(n, 90, 3, 4)], -1).astype(np.float32); im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); return im


def tex(nt, im, vec):
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.links.new(vec, t.inputs['Vector']); q = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(t.outputs[0], q.inputs[0]); return q.outputs[0], q.outputs[1], q.outputs[2], t.outputs['Alpha']


def pmat(name, c, rough=.6, metal=0., var=0., scale=3., bump=0., bscale=14.):
    m = bpy.data.materials.new(name); nt, p = _bsdf(m)
    p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    if var or bump:
        g = nt.nodes.new('ShaderNodeNewGeometry').outputs['Position']
        if var:
            f = ramp(nt, noise(nt, g, scale, 2), .32, .68)
            nt.links.new(mixc(nt, f, [x * (1 - var) for x in c], [min(1, x * (1 + var)) for x in c]), p.inputs['Base Color'])
        if bump:
            b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .05
            nt.links.new(noise(nt, g, bscale, 2), b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal'])
    return m


M = dict(
    yellow=pmat('yellow', (.80, .36, .015), .42, var=.10, scale=1.5),
    orange=pmat('orange', (.72, .16, .015), .45, var=.10, scale=1.5),
    blue=pmat('blue', (.018, .10, .27), .40, var=.12, scale=1.5),
    white=pmat('white', (.72, .72, .69), .45, var=.08, scale=1.5),
    mast=pmat('mast', (.55, .56, .55), .45, var=.12, scale=1.2),
    dark=pmat('dark', (.045, .045, .05), .55, var=.2),
    black=pmat('black', (.02, .02, .022), .7),
    rubber=pmat('rubber', (.022, .021, .02), .92),
    track=pmat('track', (.075, .062, .05), .85, var=.3, scale=6),
    steel=pmat('steel', (.38, .39, .40), .38, .75),
    galv=pmat('galv', (.56, .58, .59), .42, .6, var=.08),
    rust=pmat('rust', (.25, .10, .045), .8, var=.25, scale=5),
    glass=pmat('glass', (.015, .022, .03), .06),
    concrete=pmat('concrete', (.46, .445, .41), .85, var=.16, scale=1.4, bump=.25),
    wetconc=pmat('wetconc', (.27, .265, .25), .55, var=.12, scale=2.),
    ply=pmat('ply', (.44, .26, .11), .75, var=.18, scale=2.5),
    asph=pmat('asph', (.135, .132, .128), .9, var=.22, scale=.5, bump=.2, bscale=30),
    asphnew=pmat('asphnew', (.030, .030, .032), .75, var=.12, scale=1.),
    base=pmat('base', (.33, .285, .235), .95, var=.22, scale=5., bump=.5, bscale=9),
    line=pmat('line', (.80, .80, .77), .6, var=.05),
    red=pmat('red', (.60, .025, .015), .5),
    cone=pmat('cone', (.85, .13, .012), .5),
    vest=pmat('vest', (.95, .22, .01), .7),
    vesty=pmat('vesty', (.70, .85, .03), .7),
    helmw=pmat('helmw', (.85, .85, .83), .35),
    helmy=pmat('helmy', (.90, .60, .02), .35),
    skin=pmat('skin', (.42, .24, .16), .6),
    navy=pmat('navy', (.03, .045, .09), .85),
    carw=pmat('carw', (.80, .80, .79), .22), carr=pmat('carr', (.50, .02, .02), .22),
    carb=pmat('carb', (.02, .07, .22), .22), carg=pmat('carg', (.20, .21, .22), .22),
    soilm=pmat('soilm', (.27, .155, .085), .95, var=.3, scale=2.5, bump=.8, bscale=6),
    gravelm=pmat('gravelm', (.40, .37, .325), .95, var=.25, scale=8., bump=.9, bscale=12),
    rock=pmat('rock', (.30, .245, .185), .9, var=.35, scale=2.),
    bark=pmat('bark', (.13, .09, .06), .9, var=.3, scale=4.),
)


def leafmat(name, c1, c2, c3):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .30
    d = nt.nodes.new('ShaderNodeBsdfDiffuse'); t = nt.nodes.new('ShaderNodeBsdfTranslucent')
    oi = nt.nodes.new('ShaderNodeObjectInfo'); g = nt.nodes.new('ShaderNodeNewGeometry')
    c = mixc(nt, oi.outputs['Random'], c1, c2)
    a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'v'; c = mixc(nt, a.outputs['Fac'], c, c3)
    for s in (d, t): nt.links.new(c, s.inputs[0])
    nt.links.new(d.outputs[0], mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return m


M['leafA'] = leafmat('leafA', (.105, .200, .036), (.205, .255, .055), (.060, .130, .026))
M['leafB'] = leafmat('leafB', (.190, .245, .050), (.300, .285, .070), (.115, .175, .036))
M['fir'] = leafmat('fir', (.040, .095, .038), (.070, .130, .048), (.026, .068, .028))
M['grass'] = leafmat('grass', (.220, .300, .070), (.390, .370, .150), (.160, .240, .050))
M['grassn'] = leafmat('grassn', (.200, .350, .065), (.270, .400, .085), (.150, .290, .050))


# ------------------------------------------------------------------ mesh builder
def nmesh(name, V, F, mats=(), mi=None, smooth=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], [tuple(int(i) for i in f) for f in F])
    for m in mats: me.materials.append(m)
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, np.int32))
    if smooth is not None:
        me.polygons.foreach_set('use_smooth', np.broadcast_to(np.asarray(smooth, bool), (len(me.polygons),)).copy())
    me.update(); return me


def add(name, me, parent=None):
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    if parent: o.parent = parent
    return o


def empty(name, parent=None, loc=(0, 0, 0)):
    o = add(name, None, parent); o.location = loc; return o


class B:
    def __init__(s): s.v = []; s.f = []; s.m = []; s.s = []; s.mats = []

    def raw(s, V, F, mat, smooth=False):
        o = len(s.v); s.v += [tuple(v) for v in V]; s.f += [tuple(i + o for i in f) for f in F]
        if mat not in s.mats: s.mats.append(mat)
        s.m += [s.mats.index(mat)] * len(F); s.s += [smooth] * len(F); return s

    def box(s, c, d, mat, rot=None):
        x, y, z = [k / 2 for k in d]
        V = [Vector(p) for p in ((-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z))]
        if rot is not None: V = [rot @ v for v in V]
        V = [v + Vector(c) for v in V]
        return s.raw(V, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat)

    def cyl(s, p0, p1, r, mat, seg=14, r2=None, cap=True):
        p0 = Vector(p0); p1 = Vector(p1); r2 = r if r2 is None else r2
        a = (p1 - p0).normalized(); u = a.orthogonal().normalized(); w = a.cross(u)
        V = []
        for p, q in ((p0, r), (p1, r2)):
            V += [p + (u * math.cos(2 * math.pi * k / seg) + w * math.sin(2 * math.pi * k / seg)) * q for k in range(seg)]
        s.raw(V, [(k, (k + 1) % seg, (k + 1) % seg + seg, k + seg) for k in range(seg)], mat, True)
        if cap: s.raw(V, [tuple(range(seg))[::-1], tuple(range(seg, 2 * seg))], mat)
        return s

    def prism(s, poly, y0, y1, mat):
        n = len(poly); V = [(x, y0, z) for x, z in poly] + [(x, y1, z) for x, z in poly]
        area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
        F = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
        if area < 0: F = [f[::-1] for f in F]
        return s.raw(V, F, mat)

    def ball(s, c, r, mat, seg=10, rings=6, half=False):
        V = []; F = []; r = (r, r, r) if isinstance(r, (int, float)) else r
        lo = 0 if half else -math.pi / 2
        for i in range(rings + 1):
            t = lo + (math.pi / 2 - lo) * i / rings
            V += [(c[0] + r[0] * math.cos(t) * math.cos(2 * math.pi * k / seg), c[1] + r[1] * math.cos(t) * math.sin(2 * math.pi * k / seg), c[2] + r[2] * math.sin(t)) for k in range(seg)]
        for i in range(rings):
            F += [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for k in range(seg)]
        return s.raw(V, F, mat, True)

    def mesh(s, name, shade=False):
        me = nmesh(name, s.v, s.f, s.mats, s.m, s.s)
        if shade: c = np.array([s.v[f[0]] for f in s.f]); me.attributes.new('v', 'FLOAT', 'FACE').data.foreach_set('value', np.clip(.5 + .9 * fbm(c[:, 0] * 1.1 + c[:, 2], c[:, 1] * 1.1 - c[:, 2] * .7, 2, 5) + rng.normal(0, .16, len(c)), 0, 1).astype(np.float32))
        return me

    def build(s, name, parent=None, bevel=0.):
        o = add(name, s.mesh(name), parent)
        if bevel:
            b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 1; b.limit_method = 'ANGLE'; b.angle_limit = R(50)
        return o


LINKS = []


def link(a, va, b, vb, r, mat):
    """Hydraulic ram between two moving parts, re-aimed after every pose."""
    o = B().cyl((0, 0, 0), (0, 0, 1), 1, mat, 10).build('ram'); LINKS.append((o, a, Vector(va), b, Vector(vb), r)); return o


def aim_links():
    bpy.context.view_layer.update()
    for o, a, va, b, vb, r in LINKS:
        o.hide_render = a.hide_render
        if o.hide_render: continue
        p = a.matrix_world @ va; q = b.matrix_world @ vb; d = q - p
        o.matrix_world = Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((r * a.matrix_world.to_scale().x, r * a.matrix_world.to_scale().x, d.length, 1))


def show(root, on):
    root.hide_render = not on
    for c in root.children: show(c, on)


# ------------------------------------------------------------------ machines (+X is forward)
def tracks(b, L, gauge, w, h):
    r = h / 2
    pts = [(L / 2 - r + r * math.cos(t), r + r * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 8)] + \
          [(-L / 2 + r + r * math.cos(t), r + r * math.sin(t)) for t in np.linspace(math.pi / 2, 3 * math.pi / 2, 8)]
    for s in (-1, 1):
        y = s * gauge / 2; b.prism(pts, y - w / 2, y + w / 2, M['track'])
        for x in np.linspace(-L / 2 + r, L / 2 - r, 6):
            b.cyl((x, y - w / 2 - .03, r), (x, y + w / 2 + .03, r), r * (.62 if abs(x) > L / 2 - r - .01 else .34), M['dark'], 12)
        n = int(L / .32)
        for k in range(n): b.box((-L / 2 + r + (L - 2 * r) * k / (n - 1), y, h + .012), (.10, w, .05), M['dark'])


class Excavator:
    def __init__(s, name, paint):
        s.root = r = empty(name)
        b = B(); tracks(b, 4.4, 2.5, .6, .95); b.box((0, 0, .7), (2.2, 1.9, .5), M['dark']); b.cyl((0, 0, .9), (0, 0, 1.15), .7, M['steel'], 18)
        b.build(name + 'u', r, .025)
        s.house = h = empty(name + 'h', r, (0, 0, 1.12))
        b = B(); b.box((-.85, 0, .50), (3.5, 2.7, .85), paint); b.box((-2.35, 0, .66), (.95, 2.72, 1.2), M['dark'])
        b.box((-1.15, -.15, 1.12), (1.9, 2.1, .42), paint); b.box((-1.2, -.15, 1.35), (1.2, 1.4, .06), M['dark'])
        b.box((.55, .85, 1.02), (1.55, 1.0, 1.72), paint); b.box((.58, .85, 1.28), (1.56, 1.03, .95), M['glass'])
        b.box((.55, .85, 1.93), (1.62, 1.06, .09), paint); b.cyl((-1.7, -.8, 1.2), (-1.7, -.8, 1.95), .07, M['black'])
        b.box((.2, -.95, .75), (1.2, .7, .5), M['dark']); b.build(name + 'hm', h, .04)
        s.boom = q = empty(name + 'b', h, (.45, -.15, .72))
        b = B(); b.prism([(0, -.22), (-.08, .2), (2.45, 1.62), (3.1, 1.60), (5.75, .28), (5.68, -.08), (3.05, .92), (2.75, .90), (.3, -.28)], -.27, .27, paint)
        b.cyl((5.55, -.33, .1), (5.55, .33, .1), .14, M['steel']); b.build(name + 'bm', q, .03)
        s.stick = t = empty(name + 's', q, (5.55, 0, .1))
        b = B(); b.prism([(-.85, .12), (-.65, .34), (.2, .34), (2.78, .15), (2.85, -.12), (.1, -.24)], -.19, .19, paint)
        b.build(name + 'sm', t, .025)
        s.bucket = k = empty(name + 'k', t, (2.72, 0, 0))
        b = B(); b.prism([(-.12, .16), (.35, .44), (.85, .34), (1.14, -.08), (1.10, -.66), (.92, -.62), (.90, -.10), (.55, -.02), (0, -.18)], -.6, .6, M['dark'])
        for y in (-.6, .56): b.prism([(-.12, .16), (.35, .44), (.85, .34), (1.14, -.08), (1.10, -.66), (.35, -.45), (0, -.18)], y, y + .04, M['dark'])
        s.load = B().ball((.55, 0, -.22), (.5, .52, .26), M['soilm'], 9, 5).build(name + 'ld', k)
        b.build(name + 'km', k)
        for y in (-.42, .42): link(h, (.95, y - .15, .15), q, (2.35, y * .8, .95), .085, M['steel'])
        link(q, (2.7, 0, 1.70), t, (-.72, 0, .26), .08, M['steel']); link(t, (.25, 0, .42), k, (.18, 0, .36), .065, M['steel'])

    def pose(s, x, y, z, head, swing, boom, stick, bucket, load=False):
        s.root.location = (x, y, z); s.root.rotation_euler.z = head; s.house.rotation_euler.z = swing
        s.boom.rotation_euler.y = boom; s.stick.rotation_euler.y = stick; s.bucket.rotation_euler.y = bucket
        s.load.scale = (1, 1, 1) if load else (.01, .01, .01)


class PileRig:
    AX = 4.45

    def __init__(s, name='rig'):
        s.root = r = empty(name); P = M['blue']
        b = B(); tracks(b, 5.2, 3.3, .75, 1.0); b.box((0, 0, .75), (2.6, 2.6, .5), M['dark']); b.cyl((0, 0, .95), (0, 0, 1.25), .9, M['steel'], 18); b.build(name + 'u', r, .03)
        s.house = h = empty(name + 'h', r, (0, 0, 1.2))
        b = B(); b.box((-.7, 0, .75), (4.6, 2.9, 1.25), P); b.box((-3.25, 0, .85), (.95, 3.0, 1.55), M['dark']); b.box((-1.5, .1, 1.55), (2.4, 2.2, .4), P)
        b.box((1.15, -1.0, 1.35), (1.7, 1.05, 1.95), P); b.box((1.2, -1.0, 1.6), (1.72, 1.08, 1.05), M['glass']); b.box((1.15, -1.0, 2.35), (1.75, 1.1, .1), M['white'])
        for x in (-.2, .9): b.cyl((x, .1, 1.65), (x, 1.2, 1.65), .36, M['steel'], 16)
        for y in (-.55, .55):
            b.cyl((-1.0, y, 1.6), (3.45, y * .6, 8.6), .13, M['steel'], 10); b.cyl((-1.0, y, 1.6), (1.4, y * .83, 5.35), .20, P, 10)
            b.box((2.4, y, 1.25), (2.3, .22, .45), P, Matrix.Rotation(-.18, 3, 'Y')); b.box((2.4, y, .45), (2.3, .2, .35), P)
        b.box((3.55, 0, 7.55), (.62, .72, 15.1), M['mast'])
        for y in (-.30, .30): b.box((3.92, y, 7.3), (.12, .12, 14.4), M['steel'])
        for z in np.arange(1., 15., 1.15): b.box((3.55, 0, z), (.66, .76, .09), M['dark'])
        b.box((3.95, 0, 15.25), (1.9, .55, .42), P)
        for x in (3.1, 4.55): b.cyl((x, -.12, 15.55), (x, .12, 15.55), .36, M['steel'], 18)
        b.cyl((-.2, .5, 1.95), (3.1, 0, 15.85), .025, M['black'], 6); b.cyl((3.1, 0, 15.9), (4.5, 0, 15.9), .025, M['black'], 6)
        b.build(name + 'hm', h, .03)
        s.k = k = empty(name + 'k', h, (s.AX, 0, -1.2)); b = B(); b.cyl((0, 0, 1.5), (0, 0, 12.4), .17, M['steel'], 12)
        for y in range(4): b.box((.17 * math.cos(y * math.pi / 2), .17 * math.sin(y * math.pi / 2), 7), (.06, .06, 10.6), M['dark'])
        b.cyl((0, 0, -.1), (0, 0, 1.55), .10, M['track'], 10)
        seg = 14; V = []; F = []; n = seg * 3
        for i in range(n + 1):
            t = 2 * math.pi * i / seg; z = .05 + 1.35 * i / n; V += [(.1 * math.cos(t), .1 * math.sin(t), z), (.44 * math.cos(t), .44 * math.sin(t), z)]
        F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; b.raw(V, F, M['track'], True)
        s.spoil = B().cyl((0, 0, .1), (0, 0, 1.4), .40, M['soilm'], 14).build(name + 'sp', k)
        b.build(name + 'km', k)
        s.rot = q = empty(name + 'q', h, (s.AX, 0, 0)); b = B(); b.box((-.12, 0, 0), (1.05, 1.05, .75), P); b.cyl((0, 0, -.75), (0, 0, .45), .36, M['steel'], 16); b.build(name + 'qm', q, .03)
        link(h, (4.5, 0, 15.3), k, (0, 0, 12.4), .022, M['black'])

    def pose(s, x, y, z, head, swing=0., depth=0., spoil=False):
        s.root.location = (x, y, z); s.root.rotation_euler.z = head; s.house.rotation_euler.z = swing
        s.k.location.z = -1.2 - depth; s.rot.location.z = max(2.1, min(9., 2.1 - depth + .4)) if depth < 0 else 2.1
        s.spoil.scale = (1, 1, 1) if spoil else (.01, .01, .01)


def truck_base(b, L, paint, axles):
    b.box((0, 0, .86), (L - .3, .95, .30), M['black']); f = L / 2
    b.box((f - .95, 0, 1.90), (1.85, 2.42, 1.95), paint); b.box((f - .04, 0, 2.28), (.12, 2.15, .85), M['glass'])
    b.box((f - .75, 0, 2.32), (.95, 2.46, .68), M['glass']); b.box((f - .02, 0, .78), (.22, 2.44, .50), M['dark']); b.box((f - .9, 0, 2.93), (1.7, 2.3, .10), paint)
    for s in (-1, 1): b.box((f + .02, s * 1.3, 2.2), (.12, .22, .5), M['dark'])
    for x in axles:
        for s in (-1, 1): b.cyl((x, s * .85, .52), (x, s * 1.22, .52), .52, M['rubber'], 18); b.cyl((x, s * 1.20, .52), (x, s * 1.24, .52), .27, M['galv'], 12)


class Tipper:
    def __init__(s, name, paint, body):
        s.root = r = empty(name); L = 8.4; b = B(); truck_base(b, L, paint, (2.9, 1.35, -1.75, -3.05)); b.build(name + 'c', r, .04)
        s.body = q = empty(name + 'b', r, (-3.9, 0, 1.12)); b = B()
        b.box((2.75, 0, .06), (5.6, 2.45, .12), body)
        for y in (-1.2, 1.2):
            b.box((2.75, y, .72), (5.6, .08, 1.3), body)
            for x in np.arange(.2, 5.6, .9): b.box((x, y * 1.03, .72), (.10, .08, 1.25), body)
        b.box((5.52, 0, .85), (.08, 2.45, 1.6), body); b.box((5.95, 0, 1.68), (.95, 2.45, .07), body); b.box((0, 0, .70), (.08, 2.40, 1.2), body)
        b.build(name + 'bm', q)
        s.load = B().ball((2.75, 0, .75), (2.7, 1.14, .95), M['soilm'], 16, 7).build(name + 'l', q); s.gload = None

    def pose(s, x, y, z, head, tip=0., fill=0., gravel=False):
        s.root.location = (x, y, z); s.root.rotation_euler.z = head; s.body.rotation_euler.y = -tip
        s.load.scale = (1, 1, max(.01, fill)); s.load.data.materials[0] = M['gravelm'] if gravel else M['soilm']


class Mixer:
    def __init__(s, name='mix'):
        s.root = r = empty(name); L = 8.6; b = B(); truck_base(b, L, M['white'], (3.0, 1.45, -1.6, -2.95))
        b.box((-3.6, 0, 2.0), (.5, 1.2, 1.6), M['dark']); b.prism([(-4.0, 3.1), (-4.9, 3.5), (-4.7, 2.6), (-4.2, 2.5)], -.5, .5, M['orange'])
        b.box((-4.9, 0, 1.75), (1.5, .5, .10), M['orange'], Matrix.Rotation(-.62, 3, 'Y')); b.build(name + 'c', r, .04)
        s.drum = q = empty(name + 'd', r, (-.7, 0, 2.35)); q.rotation_euler.y = .20; b = B()
        for x0, x1, r0, r1, m in ((-3.3, -1.7, .55, 1.12, 'white'), (-1.7, -.9, 1.12, 1.19, 'orange'), (-.9, .5, 1.19, 1.19, 'white'), (.5, 1.9, 1.19, .70, 'orange')):
            b.cyl((x0, 0, 0), (x1, 0, 0), r0, M[m], 24, r1)
        b.build(name + 'dm', q)

    def pose(s, x, y, z, head): s.root.location = (x, y, z); s.root.rotation_euler.z = head


class AnchorRig:
    def __init__(s, name='anc'):
        s.root = r = empty(name); b = B(); tracks(b, 2.9, 1.8, .42, .68); b.box((-.35, 0, 1.05), (1.9, 1.45, .75), M['orange']); b.box((-.9, 0, 1.5), (.7, 1.2, .3), M['dark'])
        b.build(name + 'u', r, .03)
        s.m = q = empty(name + 'm', r, (.5, 0, 1.55)); b = B(); b.box((.2, 0, 0), (5.0, .32, .30), M['mast']); b.box((-1.5, 0, .32), (.8, .5, .45), M['orange'])
        b.cyl((-1.2, 0, .34), (3.4, 0, .34), .07, M['steel'], 10); b.box((2.5, 0, .2), (.25, .5, .5), M['dark']); b.build(name + 'mm', q, .02)
        link(r, (.2, .3, 1.0), q, (1.3, .1, -.05), .06, M['steel']); link(r, (.2, -.3, 1.0), q, (1.3, -.1, -.05), .06, M['steel'])

    def pose(s, x, y, z, head, pitch=.30): s.root.location = (x, y, z); s.root.rotation_euler.z = head; s.m.rotation_euler.y = pitch


class Roller:
    def __init__(s, name='rol'):
        s.root = r = empty(name); b = B(); P = M['yellow']
        b.cyl((1.65, -1.05, .76), (1.65, 1.05, .76), .76, M['steel'], 26)
        for y in (-1.15, 1.15): b.box((1.0, y, .85), (2.0, .14, .35), P)
        b.box((.25, 0, .95), (.5, 2.3, .45), P); b.box((-1.35, 0, 1.35), (2.2, 1.55, .85), P); b.box((-.35, 0, 1.35), (.7, 1.3, .5), M['dark'])
        for x in (-.95, .35):
            for y in (-.65, .65): b.cyl((x, y, 1.5), (x, y, 2.75), .045, M['dark'], 8)
        b.box((-.3, 0, 2.8), (1.8, 1.6, .09), P)
        for y in (-.88, .88): b.cyl((-1.45, y - .27, .76), (-1.45, y + .27, .76), .76, M['rubber'], 20); b.cyl((-1.45, y - .29, .76), (-1.45, y + .29, .76), .36, P, 14)
        b.build(name + 'm', r, .03)

    def pose(s, x, y, z, head): s.root.location = (x, y, z); s.root.rotation_euler.z = head


class Paver:
    def __init__(s, name='pav'):
        s.root = r = empty(name); b = B(); tracks(b, 3.0, 1.7, .4, .75); b.box((-.4, 0, 1.25), (2.7, 2.3, .9), M['white']); b.box((-.4, 0, 1.75), (2.0, 1.8, .15), M['dark'])
        b.box((2.0, 0, .75), (1.9, 2.3, .12), M['dark'])
        for y, a in ((-1.3, .35), (1.3, -.35)): b.box((2.0, y, 1.15), (1.9, .10, .95), M['orange'], Matrix.Rotation(a, 3, 'X'))
        b.ball((2.0, 0, .85), (.85, .9, .45), M['asphnew'], 12, 5); b.box((-2.5, 0, .38), (.95, 3.9, .55), M['orange']); b.box((-2.9, 0, .75), (.5, 3.9, .08), M['dark'])
        for y in (-.9, .9): b.box((-1.3, y * 1.2, .7), (2.6, .15, .25), M['orange'])
        for x in (-1.5, .5):
            for y in (-1.0, 1.0): b.cyl((x, y, 1.7), (x, y, 3.05), .045, M['dark'], 8)
        b.box((-.5, 0, 3.1), (2.7, 2.4, .10), M['white']); b.build(name + 'm', r, .03)

    def pose(s, x, y, z, head): s.root.location = (x, y, z); s.root.rotation_euler.z = head


def car_mesh(name, paint, van=False):
    b = B()
    if van:
        b.prism([(-2.6, .35), (-2.6, 2.15), (1.2, 2.2), (2.0, 1.25), (2.6, 1.05), (2.65, .35)], -.95, .95, paint); b.prism([(1.05, 1.3), (1.18, 2.05), (1.86, 1.3)], -.97, .97, M['glass'])
        b.prism([(1.28, 2.13), (2.02, 1.29), (1.98, 1.22), (1.2, 2.1)], -.85, .85, M['glass']); ax = 1.65
    else:
        b.prism([(-2.1, .28), (-2.15, .78), (-1.95, .95), (.95, .95), (1.95, .80), (2.14, .55), (2.1, .28)], -.88, .88, paint)
        b.prism([(-1.95, .93), (-1.45, 1.42), (.10, 1.46), (1.05, .93)], -.74, .74, M['glass']); b.box((-.68, 0, 1.45), (1.6, 1.38, .06), paint); ax = 1.3
    for x in (-ax, ax):
        for s in (-1, 1): b.cyl((x, s * .66, .33), (x, s * .92, .33), .33, M['rubber'], 14)
    return b.mesh(name)


def worker_mesh(name, vest, helm):
    b = B()
    for y in (-.10, .10): b.cyl((0, y, 0), (0, y * .9, .86), .075, M['navy'], 8, .095)
    b.cyl((0, 0, .84), (0, 0, 1.45), .17, vest, 10, .20); b.cyl((0, 0, 1.05), (0, 0, 1.11), .195, M['helmw'], 10); b.cyl((0, 0, 1.45), (0, 0, 1.52), .20, vest, 10, .08)
    for y in (-1, 1): b.cyl((0, y * .22, 1.42), (.16, y * .27, .98), .058, vest, 8, .05); b.ball((.18, y * .27, .94), .055, M['skin'], 6, 4)
    b.ball((0, 0, 1.63), .105, M['skin'], 10, 6); b.ball((0, 0, 1.66), (.145, .135, .125), helm, 12, 5, True); b.cyl((0, 0, 1.655), (0, 0, 1.675), .165, helm, 12)
    return b.mesh(name)


# ------------------------------------------------------------------ plants
def quads(P, N, size, mat, b):
    N = N / np.linalg.norm(N, axis=1, keepdims=True); t = np.cross(N, rng.normal(size=N.shape)); t /= np.linalg.norm(t, axis=1, keepdims=True); w = np.cross(N, t)
    s = (size * rng.uniform(.6, 1.35, len(P)))[:, None]
    V = np.stack([P - t * s - w * s * .6, P + t * s - w * s * .6, P + t * s + w * s * .6, P - t * s + w * s * .6], 1).reshape(-1, 3)
    b.raw(V.tolist(), np.arange(len(V)).reshape(-1, 4).tolist(), mat)


def tree_mesh(name, h, crown, n, size, leaf, blobs=9):
    b = B(); b.cyl((0, 0, -.6), (0, 0, h * .62), .16 + h * .012, M['bark'], 8, .07); C = []
    for i in range(blobs):
        a = 2.4 * i + rng.uniform(-.4, .4); q = crown * rng.uniform(.25, .62) if i else 0
        c = np.array([q * math.cos(a), q * math.sin(a), h * (.50 + .38 * (i + .5) / blobs) if i else h * .86]); C.append((c, crown * rng.uniform(.42, .62) * (1 - .25 * i / blobs)))
        b.cyl((0, 0, h * .38), tuple(c), .06, M['bark'], 5, .02)
    k = rng.integers(0, blobs, n); D = rng.normal(size=(n, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); D[:, 2] = np.where(D[:, 2] < -.35, -D[:, 2], D[:, 2])
    P = np.array([C[i][0] for i in k]) + D * np.array([C[i][1] for i in k])[:, None] * rng.uniform(.72, 1.05, n)[:, None] * np.array([1, 1, .82])
    quads(P, D + rng.normal(size=D.shape) * .45 + np.array([0, 0, .25]), size, leaf, b); return b.mesh(name, True)


def fir_mesh(name, h, r, n, size):
    b = B(); b.cyl((0, 0, -.6), (0, 0, h), .18, M['bark'], 7, .03); u = rng.uniform(0, 1, n) ** 1.5; z = h * (.10 + .9 * u); lay = 1 + .22 * np.sin(z * 7.5)
    q = r * (1 - u) ** .85 * lay * rng.uniform(.55, 1.05, n) + .05; a = rng.uniform(0, 2 * math.pi, n); P = np.stack([q * np.cos(a), q * np.sin(a), z - q * .28], 1)
    quads(P, np.stack([np.cos(a) * .6, np.sin(a) * .6, np.full(n, .9)], 1) + rng.normal(size=(n, 3)) * .28, size, M['fir'], b); return b.mesh(name, True)


def tuft_mesh(name, n, h, spread, mat):
    b = B(); V = []; F = []
    for i in range(n):
        a, q = rng.uniform(0, 6.283), spread * math.sqrt(rng.uniform()); x, y = q * math.cos(a), q * math.sin(a); c, l = rng.uniform(0, 6.283), h * rng.uniform(.55, 1.2)
        wx, wy = .022 * math.sin(c), -.022 * math.cos(c); lx, ly = l * .45 * math.cos(c), l * .45 * math.sin(c); k = len(V)
        V += [(x - wx, y - wy, -.03), (x + wx, y + wy, -.03), (x + lx * .35 + wx, y + ly * .35 + wy, l * .6), (x + lx * .35 - wx, y + ly * .35 - wy, l * .6), (x + lx, y + ly, l)]
        F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
    b.raw(V, F, mat); return b.mesh(name, True)


def rock_mesh(name, seed):
    b = B(); b.ball((0, 0, 0), .5, M['rock'], 9, 6); V = np.array(b.v); q = 1 + .38 * fbm(V[:, 0] * 2.3 + seed, V[:, 1] * 2.3 + V[:, 2] * 1.7, 3, seed); b.v = (V * q[:, None] * np.array([1, .8, .62])).tolist()
    b.s = [False] * len(b.s); return b.mesh(name)


def instancer(name, P, S, child, yaw=None):
    P = np.asarray(P, float); n = len(P); S = np.broadcast_to(np.asarray(S, float), (n,)); yaw = rng.uniform(0, 6.283, n) if yaw is None else yaw; c, s, h = np.cos(yaw), np.sin(yaw), S / 2
    V = np.stack([np.stack([P[:, 0] + (a * c - b * s) * h, P[:, 1] + (a * s + b * c) * h, P[:, 2]], 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1).reshape(-1, 3)
    o = add(name, nmesh(name, V, np.arange(4 * n).reshape(-1, 4))); o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.instance_faces_scale = 1.
    o.show_instancer_for_render = False; o.show_instancer_for_viewport = False; k = add(name + 'c', child, o); return o, k
