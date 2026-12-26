"""igc.py FILE... : compares saved Metricool answers (single updates or getScheduledPosts lists) with the originals in q2/ig/orig: everything the same except Instagram added."""
import json, sys, glob, os
O = '/home/claude/q2/ig/orig'; byu = {}
for f in glob.glob(O + '/*.json'): p = json.load(open(f)); byu[p['uuid']] = (p, os.path.basename(f)[:-5])
D = '/tmp/claude-tool-results/7f60768b-5e24-56c3-acdd-380a228f486f'; F = sys.argv[1:] or sorted(glob.glob(D + '/*.txt'), key=os.path.getmtime)[-40:]; ok, seen = 0, {}
for f in F:
    try: d = json.load(open(f))['data']
    except Exception: continue
    for q in (d if isinstance(d, list) else [d]):
        if not isinstance(q, dict) or q.get('uuid') not in byu: continue
        p, n = byu[q['uuid']]; nets = sorted(x['network'] for x in q.get('providers', [])); bad = []
        if nets == ['linkedin']: continue
        for k in ('text', 'media', 'publicationDate', 'autoPublish', 'draft', 'shortener', 'linkedinData'):
            if q.get(k) != p.get(k): bad.append(k)
        if (q.get('mediaAltText') or [None]) != (p.get('mediaAltText') or [None]): bad.append('alt')
        v = p['media'][0].endswith('.mp4'); own = (q.get('videoThumbnailUrl') or '').startswith('https://static.metricool.com/'); clip = v and q['publicationDate']['dateTime'][11:16] == '11:00'
        if (own, q.get('videoCoverMilliseconds')) != ((True, None) if clip else (False, 1000 if v else None)): bad.append('cover')  # 3D clips: a cover picture of their own; Shorts: the picture at 1 s; figures: none
        v = p['media'][0].endswith('.mp4'); g = q['instagramData']
        if nets != ['instagram', 'linkedin'] or g.get('type') != ('REEL' if v else 'POST') or g.get('isAiGenerated') != v or not g.get('autoPublish'): bad.append('instagram ' + json.dumps(g))
        seen[n] = (q['id'], bad)
for n, (i, bad) in sorted(seen.items()):
    if bad:
        print('DIFFERENT', n, i, bad); p = json.load(open(f'{O}/{n}.json'))
print(len(seen), 'with Instagram,', sum(1 for v in seen.values() if v[1]), 'different;', 'last', max(seen) if seen else None)
