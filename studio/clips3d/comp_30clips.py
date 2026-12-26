"""python comp.py CLIP [still OUT.jpg SCALE t1 t2 ...]   Film = 3D frames + overlay + headings + captions + sound + logo."""
import os, sys, subprocess, time
os.environ['SIDE'] = '2d'
from ov import *
FR = 'pv' if len(sys.argv) > 2 and not os.environ.get('REAL') else 'fr'; name = sys.argv[1]; clip, tl = load(name); NF = tl.NF; WD = f'{ROOT}/work/{name}'; SP = sprites(clip, tl); SB = subs(tl); DI = [np.random.default_rng(s).integers(0, 3, (H_, W_, 3), dtype=np.uint8) for s in range(4)]


def put(img, o, cx, cy, a=1., s=1.):
    if a <= .01 or s <= .02: return
    if abs(s - 1) > .004: o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    h, w = o.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W_, x + w), min(H_, y + h)
    if x1 > x0 and y1 > y0: o = o[y0 - y:y1 - y, x0 - x:x1 - x]; al = o[..., 3:].astype(np.float32) * (a / 255); r = img[y0:y1, x0:x1]; r[:] = (r * (1 - al) + o[..., :3] * al + .5).astype(np.uint8)


def frame(f, wait=True):
    t = f / FPS; fp = f'{WD}/{FR}/{f:05d}'
    while wait and not os.path.exists(fp + 'a.png'): time.sleep(1.5)
    p = Pic(clip, tl, SP, t); a = cv2.imread(fp + '.jpg'); al = cv2.imread(fp + 'a.png', 0)
    if a is None or al is None: time.sleep(1.5); a = cv2.imread(fp + '.jpg'); al = cv2.imread(fp + 'a.png', 0)
    s = 1.2 * p.z; Mx = np.array([[s, 0, 540 - 450 * s + p.sh[0]], [0, s, 960 - 800 * s + p.sh[1]]], np.float32); Mx[:, 2] += (s - 1) * .5
    img = cv2.warpAffine(a, Mx, (W_, H_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); img = cv2.addWeighted(img, 1.45, cv2.GaussianBlur(img, (0, 0), 1.25), -.45, 0); m = cv2.warpAffine(al, Mx, (W_, H_), flags=cv2.INTER_LINEAR)
    q = cv2.resize(m, (270, 480), interpolation=cv2.INTER_AREA); sh = np.zeros_like(q); sh[22:] = q[:-22]; sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 15), (W_, H_), interpolation=cv2.INTER_LINEAR); k = (sh.astype(np.float32) * (255 - m) * (.30 / 65025))[..., None]; img = (img * (1 - k * np.array([.45, .65, .85], np.float32))).astype(np.uint8)
    img = cv2.subtract(cv2.add(img, DI[f % 4]), DI[(f + 2) % 4]); hd = [(i, fade(t, a_, b_, .28, .2), eo(t, a_, .4)) for i, (_, _, a_, b_) in enumerate(tl.heads) if a_ < t < b_]
    if tf := getattr(clip, 'TOPFADE', None):                                     # tall poles melt into the sky below the title
        y1 = tf[1]; g = np.linspace(0, 1, H_)[:y1, None, None]; bg = np.array([240, 228, 208]) * (1 - g) + np.array([233, 241, 245]) * g; u = sms(tf[0], tf[1], np.arange(y1))[:, None, None]; img[:y1] = (img[:y1] * u + bg * (1 - u) + .5).astype(np.uint8); m[:y1] = (m[:y1] * u[..., 0]).astype(np.uint8)
    if hd: y0, y1 = 90, 420; keep = img[y0:y1].copy(); [put(img, SP[f'_h{i}'], 540, 236 + 26 * (1 - e_), k_) for i, k_, e_ in hd]; mk = (m[y0:y1].astype(np.float32) / 255)[..., None] * (0 if getattr(clip, 'TITLE_FRONT', False) else 1); img[y0:y1] = (keep * mk + img[y0:y1] * (1 - mk) + .5).astype(np.uint8)
    clip.overlay(p)
    if p.buf is not None: p.sf.flush(); o = p.buf; ys = np.where(o[..., 3].any(1))[0]; y0, y1 = (ys[0], ys[-1] + 1) if len(ys) else (0, 0); r = img[y0:y1]; o = o[y0:y1]; r[:] = np.clip(o[..., :3].astype(np.uint16) + (r.astype(np.uint16) * (255 - o[..., 3:].astype(np.uint16)) + 127) // 255, 0, 255).astype(np.uint8)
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
subprocess.run([sys.executable, ROOT + '/mixer.py', name], check=True); os.makedirs(ROOT + '/out', exist_ok=True); ms, tmp = f'{WD}/master.mp4', f'{WD}/part.mp4'; V = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', '12M', '-bufsize', '18M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', '30', '-i', '-', '-i', WD + '/mix.wav', '-map', '0:v', '-map', '1:a', *V, '-vf', 'scale=out_color_matrix=bt709', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
t0 = time.time()
for f in range(NF): pr.stdin.write(brand(frame(f), f / FPS).tobytes())
pr.stdin.close(); assert pr.wait() == 0; dst = f"{ROOT}/out/{clip.FILE}.mp4"; os.replace(tmp, dst); print('FILM', dst, round(os.path.getsize(dst) / 1e6, 1), 'MB', round(tl.end, 1), 's film,', round(time.time() - t0), 's work')
