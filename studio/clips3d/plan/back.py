"""back.py FILE... : read-back of getScheduledPosts results (saved files) -> checks against the plan, fills caption.txt of the figures, episodes.json, figures.json and q2/posts.json (kind, n or id, post id, date, text, alt)"""
import json, sys, glob, re, datetime as D, os, subprocess
sys.path.insert(0, '/home/claude/q2'); import plan
R = '/home/claude/english-dya-media/'; PJ = '/home/claude/q2/posts.json'; P = json.load(open(PJ)) if os.path.exists(PJ) else {}
def rows(x):
    if isinstance(x, dict):
        if 'publicationDate' in x and 'providers' in x:
            if (x.get('instagramData') or {}).get('type') != 'STORY': yield x   # stories: st.py
        else:
            for v in x.values(): yield from rows(v)
    elif isinstance(x, list):
        for v in x: yield from rows(v)
bad = []; n = 0
for f in sys.argv[1:]:
    s = open(f).read(); d = json.loads(s[s.index('{') if s.lstrip()[0] != '[' else 0:])
    for p in rows(d):
        t = p['publicationDate']['dateTime']; day = D.date.fromisoformat(t[:10]); k = (day - plan.D0).days
        if not 0 <= k < 89: continue
        h = t[11:16]; kind = 's' if h == '09:00' else 'c' if h == '11:00' else 'f'; key = f'{kind}{k}'; fid = plan.FIG[k].split('|')[0]; n += 1
        if kind == 'f' and h != plan.ftime(day): bad.append((t, 'time, plan', plan.ftime(day)))
        if key in P and P[key]['id'] != p['id'] and (P[key]['text'] != p['text'] or P[key]['media'] != p['media'][0]): bad.append((t, 'other post in this place', P[key]['id'], p['id']))   # (an update only changes the id)
        nets = sorted(x['network'] for x in p['providers']); ig = p.get('instagramData') or {}; vid = kind != 'f'
        if nets != ['instagram', 'linkedin'] or any(x['status'] != 'PENDING' for x in p['providers']) or ig.get('type') != ('REEL' if vid else 'POST') or ig.get('isAiGenerated') != vid or not ig.get('autoPublish') or p.get('draft') or not p['media'] or 'static.metricool.com' not in p['media'][0]: bad.append((t, 'state', p['providers'], p['media']))
        x = p['text']; w = len(x.split()); al = (p.get('mediaAltText') or [''])[0] or ''
        if kind == 'f' and (not 120 <= w <= 240 or 'Reading the figure' not in x or not al or len(al) > 300): bad.append((t, 'figure text', w, len(al)))
        if kind != 'f' and not 60 <= w <= 200: bad.append((t, 'video text', w))
        if len(x) > 1750 or not 3 <= x.count('#') <= 4 or '?' not in x[:220] or re.search(r'  |—|\.\.|[\U0001F300-\U0001FAFF]', x): bad.append((t, 'form', len(x), x.count('#')))
        P[key] = dict(id=p['id'], date=t[:16], text=x, alt=al, media=p['media'][0])
json.dump(P, open(PJ, 'w'), ensure_ascii=False, indent=0)
eps = {r['n']: r for r in (json.loads(x.strip().rstrip(',')) for x in open(R + 'episodes.json') if x.strip().startswith('{'))}; cl = []
fig = json.load(open(R + 'figures.json')); have = {q['id'] for q in fig}
for key, q in P.items():
    k = int(key[1:])
    if key[0] == 'f':
        fid, title = plan.FIG[k].split('|'); g = glob.glob(R + f'studio/figures/{fid[1:]}_*')
        if g: open(g[0] + '/caption.txt', 'w').write(q['text'] + '\n'); slug = os.path.basename(g[0])
        else: bad.append((fid, 'no folder')); continue
        if fid in have: next(r for r in fig if r['id'] == fid)['post'] = q['id']
        if fid not in have: fig.append(dict(id=fid, slug=slug, title=title, post=q['id'], date=q['date'], status='scheduled')); have.add(fid)
    if key[0] == 's':                                                    # Shorts: caption.txt and episodes.json
        n = 50 + k; g = glob.glob(R + f'studio/episodes/{n}_*')
        if not g: bad.append((n, 'no folder')); continue
        open(g[0] + '/caption.txt', 'w').write(q['text'] + '\n'); eps[n] = dict(n=n, slug=os.path.basename(g[0]), title=json.load(open(g[0] + '/narration.json'))['title'], status='scheduled', post_id=q['id'], date=q['date'], seconds=eps.get(n, {}).get('seconds') or round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', g[0] + '/build/final.mp4'], capture_output=True, text=True).stdout), 1))
    if key[0] == 'c':                                                    # 3D clips: captions/ and clips3d.json
        n = 41 + k; f = os.path.basename((glob.glob(f'/home/claude/v3/out/{n}_*.mp4') or [f'/{n}_missing.mp4'])[0])[:-4]; open(f'/home/claude/v3/captions/{f}.txt', 'w').write(q['text'] + '\n'); cl.append(dict(n=n, slug=f, title=plan.CLIP[k].split('|')[1], post=q['id'], date=q['date'], status='scheduled'))
fig.sort(key=lambda r: r['date']); open(R + 'figures.json', 'w').write('[\n ' + ',\n '.join(json.dumps(r, ensure_ascii=False) for r in fig) + '\n]\n')
dump = lambda f, rows: open(R + f, 'w').write('[\n ' + ',\n '.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n]\n'); dump('episodes.json', [eps[n] for n in sorted(eps)]); cl and dump('clips3d.json', sorted(cl, key=lambda r: r['n']))
c = {q: sorted(int(k[1:]) for k in P if k[0] == q) for q in 'scf'}; print(n, 'posts read;', {q: (len(v), [i for i in range(max(v) + 1 if v else 0) if i not in v]) for q, v in c.items()}); print('to look at:', len(bad), bad[:12])
