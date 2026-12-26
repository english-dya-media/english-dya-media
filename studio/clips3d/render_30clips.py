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
    sc.render.use_border = r is not None; sc.render.use_crop_to_border = False
    if r: sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = r[0] / RW, r[2] / RW, 1 - r[3] / RH, 1 - r[1] / RH
    sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); x = cv2.imread(tmp, -1).astype(np.float32); a = x[..., 3:] / 255; return x[..., :3] * a + BG * (1 - a), x[..., 3].copy()


def quick(f):
    """True while the camera sweeps: those frames get 4 samples instead of 6."""
    a, b = tl.cam(max(0, f - 1) / FPS), tl.cam(f / FPS); P = b[:3] + np.array([(x, y, z) for x in (0, -9) for y in (-7, 7) for z in (-5, 4)]); return np.abs(project(P, a) - project(P, b)).max() > 7


for ch in ([int(os.environ['ONLY'])] if os.environ.get('ONLY') else range(-(-NF // CH))):
    try: os.mkdir(f'{WD}/lock/{ch:03d}')
    except FileExistsError:
        if not os.environ.get('ONLY'): continue
    last = None; t0 = time.time(); nf = npt = 0; area = 0.
    for f in range(ch * CH, min(NF, ch * CH + int(os.environ.get('LEN', CH)))):
        v = go(f / FPS); s = sig()
        c.samples = 4 if quick(f) else 6
        if last is None or np.abs(v - last[0]).max() > 1e-6: im, al = draw(); nf += 1
        else:
            L = []
            for o in OBJ:
                p, q = last[1][o.name], s[o.name]
                if p == q: continue
                if p is not None and q is not None: P = [part_box(o)] if o.name in DYN and p[1:] == q[1:] else [full_box(o), last[2][o.name]]
                elif q is not None: P = [full_box(o)]
                else: P = [last[2][o.name]]
                r = rect(P, v)
                if r[2] - r[0] > 4 and r[3] - r[1] > 4: L.append(r)
            for r in cluster(L):
                a_, b_ = draw(r); k = 5; m = np.zeros((RH, RW), np.float32); x0, y0, x1, y1 = r; m[y0 + (2 if y0 else 0):y1 - (2 if y1 < RH else 0), x0 + (2 if x0 else 0):x1 - (2 if x1 < RW else 0)] = 1; m = np.minimum(cv2.blur(cv2.erode(m, np.ones((2 * k + 1,) * 2)), (2 * k + 1,) * 2), m)[..., None]; im = im * (1 - m) + a_ * m; al = al * (1 - m[..., 0]) + b_ * m[..., 0]; npt += 1; area += (x1 - x0) * (y1 - y0) / RW / RH
            if os.environ.get('TEST'): f_, _ = draw(); d_ = np.abs(im - f_).max(2); print('TEST', f, 'rects', [tuple(q) for q in cluster(L)], 'mean', round(float(d_.mean()), 3), 'over 12:', int((d_ > 12).sum()), 'px', flush=True)
        B0 = last[2] if last else {}; last = (v, s, {o.name: (B0[o.name] if last and last[1][o.name] == s[o.name] and o.name in B0 else full_box(o)) for o in OBJ if s[o.name] is not None})
        cv2.imwrite(f'{OUT}/{f:05d}.jpg', np.clip(im + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111]); cv2.imwrite(f'{OUT}/{f:05d}a.png', np.clip(al + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
    print(f'chunk {ch}/{-(-NF // CH)} full {nf} part {npt} area {area / max(1, npt):.2f} sec {time.time() - t0:.0f}', flush=True); open(f'{WD}/lock/{ch:03d}/done', 'w').close()
