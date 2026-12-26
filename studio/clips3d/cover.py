"""cover.py NN...  -> covers/NN.jpg : cover picture of a 3D clip for the profile grid of Instagram, which shows only the middle 3:4 (y 240 to 1680).
The first frame of the film (picture and logo, no words yet) moved down a little, with the opening title below y = 285."""
import cv2, glob, sys, re, numpy as np
R = '/home/claude/v3/'; TOPC, BOTC = np.array([240., 228, 208]), np.array([233., 241, 245]); H, W = 1920, 1080
BG = (TOPC + (BOTC - TOPC) * np.linspace(0, 1, H)[:, None])[:, None, :]
def cover(n):
    f = glob.glob(f'{R}out/{n:02d}_*.mp4')[0]; c = cv2.VideoCapture(f); ok, a = c.read(); a = a.astype(np.float32)
    sp = cv2.imread(glob.glob(f'{R}work/c{n:02d}_*/sp.png')[0], -1)[:300]; ys, xs = np.where(sp[..., 3] > 2); sp = sp[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32); h, w = sp.shape[:2]
    df = np.abs(cv2.GaussianBlur(a, (0, 0), 2) - BG).max(2) > 9; df[:130] = False; x0, x1 = (W - w) // 2, (W + w) // 2; col = df[:, max(0, x0 - 10):x1 + 10].sum(1) > 14; top = int(np.argmax(col)) if col.any() else 500
    al = np.where((np.abs(a - BG).max(2) > 45).sum(1) > 25)[0]; bot = int(al.max()) if len(al) else 1500; T = 285; need = T + h + 22 - top; d = int(np.clip(need, 0, max(0, min(190, 1672 - bot)))); o = BG + 0; o = np.broadcast_to(o, (H, W, 3)).copy(); o[:125] = a[:125]
    o[125 + d:] = a[125:H - d] + (BOTC - TOPC) * d / (H - 1); y = T; k = sp[..., 3:] / 255; q = o[y:y + h, (W - w) // 2:(W - w) // 2 + w]; q[:] = q * (1 - k) + sp[..., :3] * k
    cv2.imwrite(f'{R}covers/{n}.jpg', np.clip(o + .5, 0, 255).astype(np.uint8), [1, 92]); return n, h, top, bot, d, need
if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): r = cover(n); print(*r, '<-- title touches the picture by %d px' % (r[5] - r[4]) if r[5] > r[4] else '')
