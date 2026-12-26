"""python comp.py CLIP [still OUT.jpg SCALE t1 t2 ...]   Film = 3D frames + overlay + headings + captions + sound + logo."""
import os, sys, subprocess, time
os.environ['SIDE'] = '2d'
from ov import *
FR = 'pv' if len(sys.argv) > 2 and not os.environ.get('REAL') else 'fr'; name = sys.argv[1]; clip, tl = load(name); NF = tl.NF; WD = f'{ROOT}/work/{name}'; SP = sprites(clip, tl); SB = subs(tl); DI = [np.random.default_rng(s).integers(0, 3, (H_, W_, 3), dtype=np.uint8) for s in range(4)]


def soft():
    """Frames where the model jumps (something appears, vanishes or is set back in one step): from soft.txt, or found in the drawn frames. They become short dissolves."""
    if FR != 'fr' or len(sys.argv) > 2: return []
    if os.path.exists(f'{WD}/soft.txt'): return [int(q) for q in open(f'{WD}/soft.txt').read().split()]
    I = [cv2.imread(f'{WD}/fr/{f:05d}.jpg', cv2.IMREAD_REDUCED_GRAYSCALE_8) for f in range(NF)]
    if any(q is None for q in I): return []
    I = [cv2.resize(q, (90, 160), interpolation=cv2.INTER_AREA).astype(np.float32) for q in I]; D = np.array([0.] + [float(np.abs(a - b).mean()) for a, b in zip(I, I[1:])]); out = []
    for k in range(13, NF - 12):                                                 # one step (or two in a row) with calm pictures on both sides; things that grow or drive have no such step
        if D[k] < .55: continue
        if D[k] > 2.2 * max(D[k - 1], D[k + 1], .12) or (D[k + 1] > .55 and max(D[k - 1], D[k + 2]) < .35 * min(D[k], D[k + 1])) or (D[k - 1] > .55 and max(D[k - 2], D[k + 1]) < .35 * min(D[k], D[k - 1])): out.append(k)
    out = sorted(out); open(f'{WD}/soft_auto.txt', 'w').write(' '.join(f'{k}:{D[k]:.2f}/{D[k - 1]:.2f}/{D[k + 1]:.2f}' for k in out)); return out
SOFT = soft()
def shown(f, a=None, al=None, deep=0):
    """Model picture f; after a jump at c it fades in over nine frames from what was shown just before c."""
    if a is None: a, al = cv2.imread(f'{WD}/{FR}/{f:05d}.jpg'), cv2.imread(f'{WD}/{FR}/{f:05d}a.png', 0)
    c = max((q for q in SOFT if q <= f < q + 9), default=None)
    if c is None or deep > 12: return a, al
    k = (f - c + 1) / 10; k = k * k * (3 - 2 * k); a0, al0 = shown(c - 1, deep=deep + 1); return cv2.addWeighted(a0, 1 - k, a, k, 0), cv2.addWeighted(al0, 1 - k, al, k, 0)
def put(img, o, cx, cy, a=1., s=1.):
    if a <= .01 or s <= .02: return
    if abs(s - 1) > .004: o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    h, w = o.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W_, x + w), min(H_, y + h)
    if x1 > x0 and y1 > y0: o = o[y0 - y:y1 - y, x0 - x:x1 - x]; al = o[..., 3:].astype(np.float32) * (a / 255); r = img[y0:y1, x0:x1]; r[:] = (r * (1 - al) + o[..., :3] * al + .5).astype(np.uint8)


import ctypes as ct
LB = ct.CDLL(ROOT + '/comp.so'); U8 = np.ctypeslib.ndpointer(np.uint8, flags='C'); LB.shade.argtypes = [U8, U8, U8, ct.c_int]; LB.over.argtypes = [U8, U8, ct.c_int, ct.c_int]; LB.topfade.argtypes = [U8, U8, U8, U8, ct.c_int, ct.c_int]
if tf := getattr(clip, 'TOPFADE', None): g_ = np.linspace(0, 1, H_)[:tf[1], None]; TBG = np.ascontiguousarray((np.array([240, 228, 208]) * (1 - g_) + np.array([233, 241, 245]) * g_ + .5).astype(np.uint8)); TU = np.ascontiguousarray((sms(tf[0], tf[1], np.arange(tf[1])) * 255 + .5).astype(np.uint8))
def frame(f, wait=True):
    t = f / FPS; fp = f'{WD}/{FR}/{f:05d}'
    while wait and not os.path.exists(fp + 'a.png'): time.sleep(1.5)
    p = Pic(clip, tl, SP, t); a = cv2.imread(fp + '.jpg'); al = cv2.imread(fp + 'a.png', 0)
    if a is None or al is None: time.sleep(1.5); a = cv2.imread(fp + '.jpg'); al = cv2.imread(fp + 'a.png', 0)
    if SOFT: a, al = shown(f, a, al)
    s = 1.2 * p.z; Mx = np.array([[s, 0, 540 - 450 * s + p.sh[0]], [0, s, 960 - 800 * s + p.sh[1]]], np.float32); Mx[:, 2] += (s - 1) * .5
    img = cv2.warpAffine(a, Mx, (W_, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); img = cv2.addWeighted(img, 1.45, cv2.GaussianBlur(img, (7, 7), 1.25), -.45, 0); m = cv2.warpAffine(al, Mx, (W_, H_), flags=cv2.INTER_LINEAR)
    q = cv2.resize(m, (135, 240), interpolation=cv2.INTER_AREA); sh = np.zeros_like(q); sh[11:] = q[:-11]; sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 7.5), (W_, H_), interpolation=cv2.INTER_LINEAR); LB.shade(img, m, sh, W_ * H_)
    img = cv2.subtract(cv2.add(img, DI[f % 4]), DI[(f + 2) % 4]); hd = [(i, fade(t, a_, b_, .28, .2), eo(t, a_, .4)) for i, (_, _, a_, b_) in enumerate(tl.heads) if a_ < t < b_]
    if tf: LB.topfade(img, m, TU, TBG, W_, tf[1])                                # tall poles melt into the sky below the title
    if hd:
        y0, y1 = 90, 420; front = getattr(clip, 'TITLE_FRONT', False); keep = None if front else img[y0:y1].copy(); [put(img, SP[f'_h{i}'], 540, 236 + 26 * (1 - e_), k_) for i, k_, e_ in hd]
        if not front: mk = (m[y0:y1].astype(np.float32) / 255)[..., None]; img[y0:y1] = (keep * mk + img[y0:y1] * (1 - mk) + .5).astype(np.uint8)
    clip.overlay(p)
    if p.buf is not None:
        p.sf.flush(); b = p.buf
        if tf and b[:tf[1]].any(): b[:tf[0]] = 0; b[tf[0]:tf[1]] = (b[tf[0]:tf[1]] * np.linspace(0, 1, tf[1] - tf[0])[:, None, None]).astype(np.uint8)      # lines and dots stop below the title, too
        LB.over(img, np.ascontiguousarray(b), W_, H_)
    for n, x, y, a_, s_ in p.tags:
        if s_ < 0: put(img, cv2.rotate(SP[n], cv2.ROTATE_90_COUNTERCLOCKWISE), x, y, a_)
        else: w = SP[n].shape[1] / 2; put(img, SP[n], min(max(x, w + 24), W_ - 24 - w) if w < 516 else 540, y, a_, s_)
    for i, (_, a_, b_) in enumerate(SB): put(img, SP[f'_s{i}'], 540, 1560, fade(t, a_ - .06, b_, .14, .12))
    return img


def scaled(f, h): o = cv2.imread(f'{ROOT}/brand/{f}.png', -1); return cv2.resize(o, None, fx=h / o.shape[0], fy=h / o.shape[0], interpolation=cv2.INTER_AREA)
TOP, FULL = scaled('top', 88), scaled('full', 640); SIGN = getattr(tl, 'sign', None) or tl.heads[-1][2] + .55
def brand(im, t):
    """The GeoWorks logo: strip at the top, the full mark as sign-off."""
    if os.environ.get('NOLOGO'): return im
    k = c01((t - SIGN) / .35); put(im, TOP, 540, 74, 1 - k)
    if k > 0: u = .93 + .07 * pop(t, SIGN, .5); put(im, cv2.resize(FULL, None, fx=.5 * u, fy=.5 * u, interpolation=cv2.INTER_AREA), 540, 1612, k)
    return im


if len(sys.argv) > 2:
    still = lambda f: brand(frame(f, False), f / FPS)
    I = [cv2.resize(still(min(NF - 1, int(round(when(tl, a) * FPS)))), None, fx=float(sys.argv[4]), fy=float(sys.argv[4]), interpolation=cv2.INTER_AREA) for a in sys.argv[5:]]; cv2.imwrite(sys.argv[3], np.hstack(I), [1, 91]); sys.exit()
subprocess.run([sys.executable, ROOT + '/mixer.py', name], check=True); os.makedirs(ROOT + '/out', exist_ok=True); ms, tmp = f'{WD}/master.mp4', f'{WD}/part.mp4'; V = ['-c:v', 'libx264', '-preset', 'faster', '-crf', '17', '-maxrate', '12M', '-bufsize', '18M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', '30', '-i', '-', '-i', WD + '/mix.wav', '-map', '0:v', '-map', '1:a', *V, '-vf', 'scale=out_color_matrix=bt709', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
t0 = time.time()
for f in range(NF): pr.stdin.write(brand(frame(f), f / FPS).tobytes())
pr.stdin.close(); assert pr.wait() == 0; dst = f"{ROOT}/out/{clip.FILE}.mp4"; os.replace(tmp, dst); print('FILM', dst, round(os.path.getsize(dst) / 1e6, 1), 'MB', round(tl.end, 1), 's film,', round(time.time() - t0), 's work')
