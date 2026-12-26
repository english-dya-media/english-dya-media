"""python rev.py 67 68 69 : short check summary and one picture with the sheets of these clips (/tmp/rev.jpg)."""
import sys, glob, re, os
from PIL import Image
I = []
for n in sys.argv[1:]:
    d = glob.glob(f'work/c{n}_*')[0]; nm = os.path.basename(d); L = open(d + '/check.log').read().split('\n') if os.path.exists(d + '/check.log') else []
    g = lambda k: next((l.strip() for l in L if k in l), '-'); s = open(d + '/soft_auto.txt').read() if os.path.exists(d + '/soft_auto.txt') else ''
    print(f"c{n} {nm[4:]} | {g('FILM')[34:80]} | {g('planned')[-13:]} | {g('decode')} | {g('sudden')} | {re.sub(' +', ' ', g('LUFS'))[:20]} | {g('HEARD lines')} | soft {s}")
    [print('    ', l.strip()[:230]) for l in L if 'WROTE' in l]; f = f'/tmp/sheet_{nm}.jpg'
    if os.path.exists(f): im = Image.open(f); im = im.resize((int(im.size[0] * .56), int(im.size[1] * .56)), Image.LANCZOS); I.append(im)
if I: w = max(i.size[0] for i in I); o = Image.new('RGB', (w, sum(i.size[1] for i in I))); y = 0; [(o.paste(i, (0, sum(q.size[1] for q in I[:k])))) for k, i in enumerate(I)]; o.save('/tmp/rev.jpg', quality=87); print(o.size)
