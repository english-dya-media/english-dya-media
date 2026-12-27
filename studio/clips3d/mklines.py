"""mklines.py -> lines.json : every spoken line of the 3D clips (cN) and the Shorts (sN) with its start and end in the finished film."""
import os; os.environ['SIDE'] = '2d'
import sys, glob, re, json; sys.path.insert(0, '/home/claude/v3'); import base
O = {}; T = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x.replace('|', ' '))).strip()
for f in glob.glob('/home/claude/v3/clips/c*.py'):
    n = os.path.basename(f)[:-3]; m, tl = base.load(n); O['c%d' % int(re.match(r'c(\d+)_', n)[1])] = [[round(a, 2), round(a + d, 2), T(x)] for x, a, d in tl.lines]
for d in glob.glob('/home/claude/english-dya-media/studio/episodes/*_*'):
    n = int(re.match(r'(\d+)_', os.path.basename(d))[1]); q = d + '/build/cues.json'
    if not os.path.exists(q): continue
    c = json.load(open(q)); L = json.load(open(d + '/narration.json'))['lines']; O['s%d' % n] = [[round(c['start'][k], 2), round(c['end'][k], 2), T(L[k] if isinstance(L[k], str) else L[k]['text'])] for k in c['order']]
json.dump(O, open('/home/claude/v3/lines.json', 'w'), ensure_ascii=False); print(len(O), len([k for k in O if k[0] == 'c']), len([k for k in O if k[0] == 's']))
