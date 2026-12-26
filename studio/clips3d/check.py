"""python check.py CLIP : stream facts, flicker test, stills sheet, words heard in the finished film."""
import os, sys, subprocess, json; os.environ['SIDE'] = '2d'
from base import *
import cv2
n = sys.argv[1]; m, tl = load(n); f = f'{ROOT}/out/{m.FILE}.mp4'
j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,nb_frames,duration', '-of', 'json', f], capture_output=True, text=True).stdout); print([tuple(s.get(k) for k in ('codec_name', 'width', 'height', 'nb_frames', 'duration')) for s in j['streams']], 'planned', tl.NF)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'null', '-'], capture_output=True, text=True); print('decode errors:', r.stderr[:200] or 'none')
c = cv2.VideoCapture(f); prev = None; D = []; k = 0
while True:
    ok, im = c.read()
    if not ok: break
    g = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (108, 192), interpolation=cv2.INTER_AREA).astype(np.float32); D.append(0 if prev is None else float(np.abs(g - prev).mean())); prev = g
D = np.array(D); med = np.array([np.median(D[max(0, i - 3):i + 4]) for i in range(len(D))]); sp = [(i, round(i / 30, 2), round(float(D[i]), 1)) for i in range(2, len(D) - 2) if D[i] > 1.2 and D[i] > 2.6 * max(med[i], .25)]; print('sudden jumps:', sp[:12])
T = [float(q) for q in sys.argv[2:]] or list(np.linspace(1, tl.end - .3, 10)); I = []
for t in T: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', f, '-frames:v', '1', '-vf', 'scale=378:-1', f'/tmp/k_{n}.png']); I.append(cv2.imread(f'/tmp/k_{n}.png'))
h = len(I) // 2; cv2.imwrite('/tmp/sheet.jpg', np.hstack(I) if len(I) <= 7 else np.vstack([np.hstack(I[:h]), np.hstack(I[h:2 * h])]), [1, 88])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', f'/tmp/a16_{n}.wav']); print(subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Integrated loudness:')[-1].split('Loudness range')[0].replace('\n', ' '))
