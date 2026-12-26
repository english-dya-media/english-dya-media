"""ids.py : writes the present post ids (from q2/ig/cur.json, see cur.py) into episodes.json, figures.json, clips3d.json and studio/site3d/cutaways.json. A post is found by its date, time and kind."""
import json, re, collections
R = '/home/claude/english-dya-media/'; X = json.load(open('/home/claude/q2/ig/cur.json')); by = collections.defaultdict(list)
for u, p in X.items(): by[(p['date'], 'png' if p['media'][0].split('?')[0].endswith('.png') else 'mp4')].append(p)
for f, key, kind in (('episodes.json', 'post_id', 'mp4'), ('figures.json', 'post', 'png'), ('clips3d.json', 'post', 'mp4'), ('studio/site3d/cutaways.json', None, 'mp4')):
    s = open(R + f).read(); D = json.loads(s); L = D if isinstance(D, list) else next(v for v in D.values() if isinstance(v, list)); n = m = 0
    for r in L:
        k = key or next((q for q in ('post', 'post_id', 'id') if q in r and isinstance(r[q], int)), None); d = str(r.get('date', ''))[:16].replace(' ', 'T'); c = by.get((d, kind), [])
        if len(c) == 1 and k:
            m += 1
            if r[k] != c[0]['id']: assert s.count(str(r[k])) == 1, (f, r); s = s.replace(str(r[k]), str(c[0]['id'])); n += 1
    json.loads(s); open(R + f, 'w').write(s); print(f, len(L), 'entries,', m, 'found,', n, 'ids new')
