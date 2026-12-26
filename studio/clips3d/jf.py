"""python jf.py CLIP f1 f2 ... : frames just before and after a jump, side by side -> /tmp/j.jpg"""
import cv2, numpy as np, sys, re, glob
n = sys.argv[1]; f = 'out/' + re.search(r"^FILE = '([^']*)'", open(glob.glob(f'clips/{n}*.py')[0]).read(), re.M).group(1) + '.mp4'; c = cv2.VideoCapture(f); I = []
for a in sys.argv[2:]:
    for k in (int(a) - 1, int(a), int(a) + 1): c.set(cv2.CAP_PROP_POS_FRAMES, k); ok, im = c.read(); im = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(im, str(k), (6, 470), 0, .6, (0, 0, 200), 2); I.append(im)
cv2.imwrite('/tmp/j.jpg', np.hstack(I[:9]) if len(I) <= 9 else np.vstack([np.hstack(I[:9]), np.hstack((I[9:] + [I[0] * 0 + 255] * 9)[:9])]), [1, 88])
