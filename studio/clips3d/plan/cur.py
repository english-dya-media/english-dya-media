"""cur.py : the newest state of every post, from all saved Metricool answers (single updates and lists), keyed by uuid -> q2/ig/cur.json ; cur.py clip A B : what has to be typed to give clips A..B their cover ; cur.py list : one line per day. Stories are left out (see st.py)."""
import json, glob, os, sys, datetime as D
R = '/tmp/claude-tool-results/7f60768b-5e24-56c3-acdd-380a228f486f'; C = '/home/claude/q2/ig/cur.json'; X = json.load(open(C)) if os.path.exists(C) else {}
for f in sorted(glob.glob(R + '/*.txt'), key=os.path.getmtime):
    m = os.path.getmtime(f)
    try: d = json.load(open(f))['data']
    except Exception: continue
    for p in (d if isinstance(d, list) else [d]):
        if isinstance(p, dict) and 'uuid' in p and 'providers' in p and (p.get('instagramData') or {}).get('type') != 'STORY' and (p['uuid'] not in X or m >= X[p['uuid']]['m']): X[p['uuid']] = dict(m=m, id=p['id'], date=p['publicationDate']['dateTime'][:16], nets=sorted(x['network'] for x in p['providers']), st=[x['status'] for x in p['providers']], text=p['text'], media=p['media'], thumb=p.get('videoThumbnailUrl'), cover=p.get('videoCoverMilliseconds'), ig=p.get('instagramData'), alt=p.get('mediaAltText'))
json.dump(X, open(C, 'w'), ensure_ascii=False)
if __name__ == '__main__' and len(sys.argv) > 1:
    B = sorted(X.items(), key=lambda q: q[1]['date'])
    if sys.argv[1] == 'clip':
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            day = (D.date(2026, 12, 26) + D.timedelta(n - 1)).isoformat() + 'T11:00'
            for u, p in B:
                if p['date'] == day: print(f"# {n} {day} {p['id']} {u} {p['media'][0].split('file-')[1]} {'COVER' if p['thumb'] else ''}\n{json.dumps(p['text'], ensure_ascii=False)}")
    else:
        days = {}
        for u, p in B: days.setdefault(p['date'][:10], []).append(p['date'][11:16] + ('+' if len(p['nets']) == 2 else '-') + ('c' if p['thumb'] else ''))
        for d, v in days.items(): print(d, *v)
