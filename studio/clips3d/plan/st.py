"""st.py FILE... : read-back of getScheduledPosts results (saved files): two quiz stories a day (12:30 about the Short, 18:00 about the 3D clip), Instagram only, by themselves, no text; and three feed posts a day on both pages. -> q2/stories.json (day, key, post id, uuid, media)"""
import json, sys, datetime as D
A, Z = D.date(2026, 12, 28), D.date(2027, 5, 3); S, F, bad, ids = {}, {}, [], set()
def rows(x):
    if isinstance(x, dict):
        if 'publicationDate' in x and 'providers' in x: yield x
        else:
            for v in x.values(): yield from rows(v)
    elif isinstance(x, list):
        for v in x: yield from rows(v)
for f in sys.argv[1:]:
    s = open(f).read()
    for p in rows(json.loads(s[min(i for i in (s.find('{'), s.find('[')) if i >= 0):])):
        if p['id'] in ids: continue
        ids.add(p['id']); t = p['publicationDate']['dateTime'][:16]; d = D.date.fromisoformat(t[:10]); i = (d - A).days; g = p.get('instagramData') or {}; nets = sorted(x['network'] for x in p['providers']); st = [x['status'] for x in p['providers']]
        if not A <= d <= Z: continue
        if g.get('type') != 'STORY': F.setdefault(d, []).append((t[11:], nets, st)); continue
        key = {'12:30': f's{12 + i}', '18:00': f'c{3 + i}'}.get(t[11:]); why = []
        if not key: why.append('time')
        if key in S: why.append('twice')
        if nets != ['instagram'] or st != ['PENDING']: why.append(f'{nets} {st}')
        if not (p.get('autoPublish') and g.get('autoPublish') and g.get('isAiGenerated')) or p.get('draft'): why.append('not automatic')
        if p.get('text') or p['publicationDate'].get('timezone') != 'Europe/Rome' or len(p['media']) != 1 or not p['media'][0].startswith('https://static.metricool.com/') or not p['media'][0].endswith('.mp4'): why.append('form')
        if why: bad.append((t, why))
        S[key or t] = dict(date=t, key=key, post=p['id'], uuid=p['uuid'], media=p['media'][0].split('file-')[-1])
want = [k for i in range((Z - A).days + 1) for k in (f's{12 + i}', f'c{3 + i}')]; m = [v['media'] for v in S.values()]
json.dump([S[k] for k in want if k in S], open('/home/claude/q2/stories.json', 'w'), indent=0)
days = [A + D.timedelta(i) for i in range((Z - A).days + 1)]
print(len(S), 'stories; missing', [k for k in want if k not in S][:12], len([k for k in want if k not in S]), '; same film twice', len(m) - len(set(m)), '; to look at', bad[:12])
w = [(d.isoformat(), F.get(d)) for d in days if len(F.get(d, [])) != 3 or any(n != ['instagram', 'linkedin'] or set(s) != {'PENDING'} for _, n, s in F[d])]; print(sum(len(v) for v in F.values()), 'feed posts; days that are not three posts on both pages:', len(w), w[:4])
