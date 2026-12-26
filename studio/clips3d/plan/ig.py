"""ig.py FILE... : from saved getScheduledPosts results, one info file per post in q2/ig/ with Instagram added next to LinkedIn (nothing else changed).
Prints for every post what updateScheduledPost needs: date, id, uuid, info reference. Posts that already have Instagram or are published are left out."""
import json, sys, hashlib, os, datetime as dt
OUT = '/home/claude/q2/ig'; os.makedirs(OUT, exist_ok=True); ORIG = OUT + '/orig'; os.makedirs(ORIG, exist_ok=True)
KEEP = ('autoPublish', 'draft', 'firstCommentText', 'hasNotReadNotes', 'media', 'mediaAltText', 'saveExternalMediaFiles', 'shortener', 'videoCoverMilliseconds', 'text', 'brandTags')
def info(p, media=None):
    v = p['media'][0].endswith('.mp4'); q = {k: p[k] for k in KEEP if k in p}
    q['publicationDate'] = p['publicationDate']; q['providers'] = [{'network': 'linkedin'}, {'network': 'instagram'}]; q['linkedinData'] = {'previewIncluded': p['linkedinData'].get('previewIncluded', True), 'type': 'post'}
    q['instagramData'] = {'autoPublish': True, 'type': 'REEL', 'showReelOnFeed': True, 'isAiGenerated': True} if v else {'autoPublish': True, 'type': 'POST', 'isAiGenerated': False}
    if media: q['media'] = [media]
    if not p.get('brandTags'): q.pop('brandTags', None)
    return q
def ref(name, q, pad=2300):
    s = json.dumps(q, ensure_ascii=False); s = s + ' ' * max(0, pad - len(s)); f = f'{OUT}/{name}.json'; open(f, 'w', encoding='utf-8').write(s); return 'sha256:' + hashlib.sha256(s.encode()).hexdigest() + ':' + f
if __name__ == '__main__':
    P = {}
    for f in sys.argv[1:]:
        for p in json.load(open(f))['data']: P[p['uuid']] = p
    now = dt.datetime.now().isoformat()[:19]
    for p in sorted(P.values(), key=lambda q: q['publicationDate']['dateTime']):
        d = p['publicationDate']['dateTime']; nets = [q['network'] for q in p['providers']]
        if d < now or any(q['status'] != 'PENDING' for q in p['providers']): print(d[:16], 'left out', [(q['network'], q['status']) for q in p['providers']]); continue
        if 'instagram' in nets: print(d[:16], 'has Instagram'); continue
        n = d[:16].replace('T', '_').replace(':', ''); o = f'{ORIG}/{n}.json'
        if not os.path.exists(o): json.dump(p, open(o, 'w'), ensure_ascii=False)
        print(p['id'], p['uuid'], ref(n, info(p)))
