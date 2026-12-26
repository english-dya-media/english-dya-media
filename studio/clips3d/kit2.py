"""More pieces for clips 11 to 40 (on top of kit.py). Machines: +X is forward."""
from kit import *
import kit


class Sec(kit.Sec):
    """Ground body whose steps and cuts keep crisp edges."""
    def __init__(s, *a, **k): super().__init__(*a, **k); s.crisp()
    def crisp(s): s.o.data.set_sharp_from_angle(angle=R(42))
    def set(s, *a, **k): super().set(*a, **k); s.crisp()


def drive(o, x, y, z, W, head=0., on=1., m=2.9):
    """Car on a road along x; it shrinks away near the ends of the block."""
    d = abs(x + W / 2) - (W / 2 - m); o.location = (x, y, z); o.rotation_euler.z = head; grow(o, (1 - c01(d / .7)) * on)
def dashes(y, W, z=.02, n=None, step=2.8, x0=-1.4): b = B(); [b.box((x0 - step * k, y, z), (1.5, .15, .03), C['line']) for k in range(n or int((W - 1) / step))]; return b.build('dash')
def dashesy(x, y0, y1, z=.02, step=2.8): b = B(); [b.box((x, y0 + 1 + step * k, z), (.15, 1.5, .03), C['line']) for k in range(int((y1 - y0) / step))]; return b.build('dash')
def grid(*p, step=.4):
    """Sorted section stations: grid(a, b, c, ...) = coarse steps between the marks; a mark given as (y,) is doubled for a vertical wall."""
    out = []; m = [q[0] if isinstance(q, tuple) else q for q in p]
    for a, b in zip(m, m[1:]): out.append(np.linspace(a, b, max(2, int(math.ceil((b - a) / step)) + 1)))
    out.append(np.array([v for q in p if isinstance(q, tuple) for v in (q[0] - .003, q[0] + .003)])); return np.unique(np.round(np.concatenate(out), 4))
def rug(P, n=60, r=.02):
    """Smooth 3D curve through points."""
    P = np.asarray(P, float); u = np.arange(len(P)); from scipy.interpolate import PchipInterpolator as PC; v = np.linspace(0, len(P) - 1, n); return np.stack([PC(u, P[:, k])(v) for k in range(3)], -1)
def tube(name, P, r, mat, seg=12, cap=True):
    """Round tube along a 3D polyline."""
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; u = np.cross(T[0], (0, 0, 1.)); u = np.array([1., 0, 0]) if np.linalg.norm(u) < 1e-3 else u / np.linalg.norm(u); V = []; n = len(P); rr = np.broadcast_to(r, (n,))
    for i in range(n): u = u - T[i] * (u @ T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u); V += [P[i] + rr[i] * (u * math.cos(a) + w * math.sin(a)) for a in np.linspace(0, 2 * math.pi, seg, endpoint=False)]
    F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(n - 1) for k in range(seg)]; m = len(F); F += [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))] if cap else []; return add(name, nmesh(name, V, F, [C[mat] if isinstance(mat, str) else mat], None, [True] * m + [False] * (len(F) - m)))


class Crane:
    """Crawler crane with a lattice boom and one rope; k = size."""
    def __init__(s, name='cr', paint=None, L=9., ang=62.):
        s.root = r = empty(name); P = paint or M['orange']; b = B(); tracks(b, 4.6, 3.0, .7, .95); b.box((0, 0, .7), (2.4, 2.2, .5), M['dark']); b.box((-.9, 0, 1.75), (4.2, 2.7, 1.3), P); b.box((-2.7, 0, 1.8), (.9, 2.9, 1.5), M['dark']); b.box((.75, -.95, 1.95), (1.4, .95, 1.6), P); b.box((.8, -.95, 2.15), (1.42, .98, .85), M['glass']); dx, dz = L * math.cos(R(ang)), L * math.sin(R(ang)); n = max(6, int(L))
        for y in (-.42, .42): b.cyl((1.1, y, 1.5), (1.1 + dx, y * .45, 1.5 + dz), .10, P, 10)
        for k in range(n): u, v, w = k / n, (k + .5) / n, (k + 1) / n; q = lambda e, sg: (1.1 + dx * e, sg * (.42 - .23 * e), 1.5 + dz * e); b.cyl(q(u, -1), q(v, 1), .05, P, 6); b.cyl(q(v, 1), q(w, -1), .05, P, 6)
        b.cyl((-2.2, 0, 2.4), (1.1 + dx, 0, 1.6 + dz), .035, M['black'], 6); b.cyl((1.15 + dx, -.25, 1.5 + dz), (1.15 + dx, .25, 1.5 + dz), .42, M['steel'], 18); b.build(name + 'm', r, .03); s.rope = rod(name + 'rope', .045, M['black'], 8); s.tl = Vector((1.5 + dx, 0, 1.45 + dz)); s.k = 1.
    def pose(s, x, y, z, head, k=1.): s.root.location = (x, y, z); s.root.rotation_euler.z = head; machine(s.root, k); s.k = k; s.tip = Vector((x, y, z)) + Matrix.Rotation(head, 3, 'Z') @ (s.tl * k)
    def hang(s, q, on=True): bar(s.rope, s.tip, q, on and s.k > .9)


def barge(name, L, Wd, h=1.1, mat='navy', deck='conc2'): b = B(); b.prism([(-L / 2, h), (-L / 2 + .5, 0), (L / 2 - .5, 0), (L / 2, h)], -Wd / 2, Wd / 2, C[mat]); b.box((0, 0, h + .04), (L - .1, Wd - .1, .10), C[deck]); [b.box((0, s * (Wd / 2 - .05), h + .16), (L, .10, .24), C['orange'] if 'orange' in C else C['red']) for s in (-1, 1)]; return b.build(name, None, .04)
def tug(name, paint='red'):
    b = B(); V = [(-2.6, .95), (-2.4, 0), (1.9, 0), (2.9, 1.35), (1.5, 1.0)]; b.prism(V, -1.05, 1.05, C['navy']); b.box((-.4, 0, 1.6), (2.2, 1.6, 1.3), C['white']); b.box((.1, 0, 2.6), (1.3, 1.3, .8), C['white']); b.box((.14, 0, 2.66), (1.34, 1.34, .42), C['glass']); b.box((.05, 0, 3.05), (1.6, 1.5, .12), C[paint]); b.cyl((-1.0, 0, 2.2), (-1.0, 0, 3.3), .24, C[paint], 14); b.cyl((-1.0, 0, 3.1), (-1.0, 0, 3.32), .25, C['black'], 14); return b.build(name, None, .05)
def ladder(name, L, w=.45, mat='yellow'): b = B(); [b.cyl((0, s * w / 2, 0), (0, s * w / 2, L), .035, C[mat], 8) for s in (-1, 1)]; [b.cyl((0, -w / 2, z), (0, w / 2, z), .025, C[mat], 6) for z in np.arange(.25, L, .32)]; return b.build(name)
def fence(name, x0, x1, y, z=0., h=1.0, mat='white'): b = B(); [b.box((x, y, z + h / 2), (.08, .08, h), C[mat]) for x in np.arange(x0, x1 + .01, 1.2)]; [b.box(((x0 + x1) / 2, y, z + h * k), (x1 - x0, .05, .07), C[mat]) for k in (.5, .92)]; return b.build(name)
def heap(name, L, w, h, mat, seed=4, n=26, m=15):
    """Loose soil pile along x: length L, width w, height h."""
    x, y = np.meshgrid(np.linspace(-L / 2, L / 2, n), np.linspace(-w / 2, w / 2, m), indexing='ij'); q = np.clip(1 - np.abs(y) / (w / 2), 0, 1) * np.clip((L / 2 - np.abs(x)) / (w * .42), 0, 1); z = h * sms(0, 1, q) * (1 + .16 * fbm(x * 1.3 + seed, y * 1.6, 3, seed)) - .03; I = np.arange(n * m).reshape(n, m); return add(name, nmesh(name, np.stack([x, y, z], -1).reshape(-1, 3), np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), [C[mat] if isinstance(mat, str) else mat], None, True))
def pebbles(n, box, size, seed=3, mat='stone', kinds=3):
    """Loose stones scattered in a box ((x0, x1), (y0, y1), (z0, z1)); list of objects with their own size in o['s']."""
    r = np.random.default_rng(seed); st_ = [rock_mesh(f'pb{seed}{k}', k + 60 + seed) for k in range(kinds)]; [me.materials.__setitem__(0, C[mat]) for me in st_]; out = []
    for k in range(n): o = add('peb', st_[k % kinds]); o['s'] = r.uniform(*size); o.location = tuple(r.uniform(*q) for q in box); o.rotation_euler = tuple(r.uniform(0, 6, 3)); o.scale = (o['s'],) * 3; out.append(o)
    return out


def halfcyl(name, r, mat, seg=28, shell=False, build=True, z0=0., z1=1.):
    """Half cylinder behind the cut face (x <= 0), unit height along z. shell = only the wall and floor of a hole."""
    a = np.linspace(math.pi / 2, math.pi * 1.5, seg + 1); n = seg + 1; V = [(r * math.cos(q), r * math.sin(q), z) for z in (z0, z1) for q in a]; F = [(i, i + 1, i + 1 + n, i + n) for i in range(seg)]; sm_ = [True] * seg + [False] * 3; F += [tuple(range(n))[::-1], tuple(range(n, 2 * n))]; F += [(0, n, 2 * n - 1, n - 1)]
    if shell: F = F[:seg + 1]; sm_ = sm_[:seg + 1]
    return add(name, nmesh(name, V, F, [C[mat] if isinstance(mat, str) else mat], None, sm_))
def halftube(name, r0, r1, mat, seg=28):
    """Half of a pipe wall behind the cut face, unit height along z."""
    a = np.linspace(math.pi / 2, math.pi * 1.5, seg + 1); n = seg + 1; V = [(r * math.cos(q), r * math.sin(q), z) for r in (r0, r1) for z in (0, 1) for q in a]; F = []; sm_ = []
    for i in range(seg): F += [(i, i + 1, i + 1 + n, i + n), (2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1), (n + i, n + i + 1, 3 * n + i + 1, 3 * n + i), (i, 2 * n + i, 2 * n + i + 1, i + 1)]; sm_ += [True, True, False, False]
    for e in (0, seg): F += [(e, n + e, 3 * n + e, 2 * n + e)]; sm_ += [False]
    return add(name, nmesh(name, V, F, [C[mat] if isinstance(mat, str) else mat], None, sm_))
def zspan(o, z0, z1, on=True): vis(o, on and z1 - z0 > .02); o.location.z = z0; o.scale.z = max(z1 - z0, .01)
def cage_round(name, r, L, n=9, x=0.):
    """Half of a round reinforcement cage, seen from the cut."""
    b = B(); A = np.linspace(math.pi / 2, math.pi * 1.5, n)
    for q in A: b.cyl((r * math.cos(q) + x, r * math.sin(q), 0), (r * math.cos(q) + x, r * math.sin(q), L), .045, C['rebar'], 7)
    for z in np.arange(.15, L, .42):
        for q0, q1 in zip(A, A[1:]): b.cyl((r * math.cos(q0) + x, r * math.sin(q0), z), (r * math.cos(q1) + x, r * math.sin(q1), z), .03, C['rebar'], 5)
        b.box((x + .02, 0, z), (.05, 2 * r, .05), C['rebar'])
    return b.build(name)
def auger(name, r, L, stem=9.):
    """Auger with stem; the tip is at z = 0."""
    b = B(); b.cyl((0, 0, 0), (0, 0, L + stem), .13, M['steel'], 14); seg = 18; n = int(seg * 3.2); V = []
    for i in range(n + 1): t = 2 * math.pi * i / seg; z = .05 + (L - .1) * i / n; V += [(.12 * math.cos(t), .12 * math.sin(t), z), (r * math.cos(t), r * math.sin(t), z + .05)]
    b.raw(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], M['dark'], True); return b.build(name)
def rigonly(name='rig', paint=None):
    """Piling rig without its own drill string, so that a clip can hang its own tool on the mast."""
    q = PileRig(name); [show(c_, False) for c_ in (q.k, q.rot)]; return q
def rigpose(q, x, y, z, head, k):
    """Place the rig at size k with nothing on the mast."""
    q.root.location = (x, y, z); q.root.rotation_euler.z = head; machine(q.root, k); [show(c_, False) for c_ in (q.k, q.rot)]
    for l in LINKS:
        if l[3] is q.k or l[1] is q.k: l[0].hide_render = True


def extrude2(name, poly, x0, x1, cut, skin, bevel=0.):
    """Section polygon pulled along x: the two cut faces get one material, the skin another."""
    n = len(poly); V = [(x, y, z) for x in (x0, x1) for y, z in poly]; ar_ = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)); F = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    if ar_ < 0: F = [f[::-1] for f in F]
    m = lambda q: C[q] if isinstance(q, str) else q; o = add(name, nmesh(name, V, F, [m(cut), m(skin)], [0, 0] + [1] * n)); return o
def yscale(o, k, pivot=0.): vis(o, k > .02); k = max(k, .02); o.scale.y = k; o.location.y = pivot * (1 - k)


class Water(Sec):
    """Body of water: flat top at a level that can change, bottom given; only drawn where it is deep enough."""
    def __init__(s, name, y, bot, W, x0=-.006, amp=.05, level=0.): s.bot = np.asarray(bot, float); y = np.asarray(y, float); super().__init__(name, y, [0 * y + level, np.minimum(s.bot, level - .01)], [C['water']], [C['water']], None, W=W, amp=amp, seed=3, x0=x0, step=.6); s.k0 = None
    def level(s, L, bot=None):
        if bot is not None: s.bot = np.asarray(bot, float)
        k = (round(float(L), 3), s.bot.tobytes())
        if k != s.k0: s.k0 = k; s.set([np.full(len(s.ys), L), np.minimum(s.bot, L - .01)])


def lit(key, k=.25):
    """Copy of a palette material that glows a little, for surfaces deep inside a pit, tunnel or basement."""
    n = f'{key}_l{int(k * 100)}'
    if n not in C:
        m = C[key].copy(); m.name = 'c_' + n; p = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); c = tuple(p.inputs['Base Color'].default_value)
        for l in list(m.node_tree.links):                                    # keep the mottled colour in the glow too
            if l.to_socket == p.inputs['Base Color']: m.node_tree.links.new(l.from_socket, p.inputs['Emission Color'])
        p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = k; m.cycles.emission_sampling = 'NONE'; C[n] = m
    return n


def digging(e, x, y, z, head, u, flip=1, k=1., up=0.):
    """As in kit.py, with up > 0 the bucket works higher (loading from a pile instead of digging a pit)."""
    v = (u % 1) * 6; i = int(v) % 6; f = v - int(v); f = f * f * (3 - 2 * f); a, b = DIG[i], DIG[(i + 1) % 6]; q = [mix(p, r, f) for p, r in zip(a[:4], b[:4])]; e.pose(x, y, z, head, q[0] * flip, q[1] - up, q[2], q[3], bool(a[4])); machine(e.root, k)


class WaterBlock:
    """Water whose cut face can have rectangular holes (y0, y1, z0, z1), so that hollow things in it stay visible."""
    def __init__(s, name, ya, yb, bed, W, nh=2, nb=70, amp=.05):
        s.ya, s.yb, s.nh = ya, yb, nh; s.base = np.linspace(ya, yb, nb); s.top = Sec(name + 't', np.linspace(ya, yb, 40), [np.zeros(40), np.full(40, -1.)], [C['water']], [C['water']], None, W=W, amp=amp, seed=3, x0=-.006, step=.6, front=False); n = s.n = nb + 4 * nh; i = np.arange(n - 1); F = np.concatenate([np.stack([a * n + i, b * n + i, b * n + i + 1, a * n + i + 1], 1) for a, b in ((0, 1), (2, 3))]); s.d = Dyn(name + 'f', s.geo(0., bed, []), F, [C['water']]); s.k = None
    def geo(s, L, bed, holes):
        P = [(y, 1, None) for y in s.base]
        for h in holes: y0, y1 = np.clip(h[0], s.ya, s.yb), np.clip(h[1], s.ya, s.yb); y1 = max(y1, y0); P += [(y0, 0, None), (y0, 2, h), (y1, 0, h), (y1, 2, None)]
        P += [(s.yb, 3, None)] * (s.n - len(P)); P.sort(key=lambda q: (q[0], q[1])); y = np.array([q[0] for q in P]); lo = np.minimum(bed(y), L); hi = np.full(s.n, float(L)); a = np.minimum((lo + hi) / 2, hi); b = a.copy()
        for h in holes: m = np.array([q[2] is h or (q[2] is None and q[1] == 1 and h[0] < q[0] < h[1]) for q in P]); a[m] = np.clip(h[3], lo[m], hi[m]); b[m] = np.clip(h[2], lo[m], hi[m])
        return np.concatenate([np.stack([np.full(s.n, -.006), y, z], -1) for z in (hi, a, b, lo)])
    def set(s, L, bed, holes=(), key=None):
        k = (round(float(L), 3), key, tuple(tuple(round(float(v), 3) for v in h) for h in holes))
        if k == s.k: return
        s.k = k; s.d.set(s.geo(L, bed, list(holes))); y = s.top.ys; s.top.set([np.full(len(y), float(L)), np.minimum(bed(y), L - .01)])


class Slip:
    """Slope with a round slip: the ground, and a body that turns about (yc, zc) when it slides."""
    def __init__(s, ys, surf, circ, yt, ycr, W, zb, mats, tops, topm=None, low=-2.6, skin=.28, n=64, seed=5, lay=None, ms=None):
        s.lay = lay; s.surf, (s.yc, s.zc, s.r), s.yt, s.ycr, s.zb, s.low, s.skin, s.ys = surf, circ, yt, ycr, zb, low, skin, np.asarray(ys, float); s.arc = lambda y: s.zc - np.sqrt(np.maximum(s.r ** 2 - (np.asarray(y, float) - s.yc) ** 2, 0)); s.sec = Sec('ground', s.ys, s.crv(False), mats, tops, topm, W=W, amp=0., seed=seed, step=.7)
        s.ym = np.linspace(yt, ycr, n); z = surf(s.ym); b = np.minimum(s.arc(s.ym), z - .005); s.mass = Sec('mass', s.ym - s.yc, [z - s.zc, np.maximum(z - skin, b) - s.zc, b - s.zc], ms or mats[:2], tops, (lambda x, y: topm(x, y + s.yc)) if topm else None, W=W - .02, amp=0., seed=seed, step=.7, x0=.012); s.o = s.mass.o; s.o.location = (0, s.yc, s.zc); s.on = None; s.th = 0.; s.turn(0.)
    def crv(s, on): z = s.surf(s.ys); a = np.where((s.ys > s.yt) & (s.ys < s.ycr), np.minimum(s.arc(s.ys), z), z) if on else z; q = np.where(a < z - .02, a - .001, a - s.skin); return [a, q, *[np.minimum(q - .001 * (k + 1), f(s.ys)) for k, f in enumerate(s.lay)], np.full(len(s.ys), s.zb)] if s.lay else [a, q, np.minimum(a - .3, s.low + .22 * np.sin(s.ys * .5)), np.full(len(s.ys), s.zb)]
    def turn(s, th):
        on = abs(th) > 1e-4; s.th = th
        if on != s.on: s.on = on; s.sec.set(s.crv(on)); vis(s.o, on)
        s.o.rotation_euler.x = th
    def ride(s, o, x, y, z=None): o.parent = s.o; o.location = (x, y - s.yc, (float(s.surf(y)) if z is None else z) - s.zc); o['y'] = y; return o
    def pt(s, y, z): c, k = math.cos(s.th), math.sin(s.th); return s.yc + (y - s.yc) * c - (z - s.zc) * k, s.zc + (y - s.yc) * k + (z - s.zc) * c
    def inside(s, y, z): return s.yt < y < s.ycr and z > float(s.arc(y)) + .25


def sailboat(name='sail', col='red'): b = B(); b.prism([(-1.5, .55), (-1.2, 0), (1.0, 0), (1.7, .62)], -.55, .55, C['white']); b.box((-.1, 0, .60), (2.4, .8, .08), C['wood'] if 'wood' in C else C['terra']); b.cyl((.2, 0, .5), (.2, 0, 4.2), .05, C['slate'], 8); b.prism([(.12, .95), (-1.45, .95), (.12, 4.0)], -.02, .02, C[col]); b.prism([(.30, .95), (1.45, .95), (.30, 3.5)], -.02, .02, C['white']); return b.build(name, None, .03)


class Bend:
    """Building that sways: its mesh is sheared sideways, more towards the top."""
    def __init__(s, o, h): s.o, s.h = o, h; me = o.data; c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); s.c = c.reshape(-1, 3); s.k = None
    def set(s, k, p=1.25):
        k = round(float(k), 4)
        if k == s.k: return
        s.k = k; c = s.c.copy(); u = np.clip(c[:, 2] / s.h, 0, None); c[:, 1] += k * u ** p; c[:, 2] -= .5 * k * k / s.h * u; s.o.data.vertices.foreach_set('co', c.ravel()); s.o.data.update()
