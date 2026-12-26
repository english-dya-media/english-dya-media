"""igp.py DATE_HHMM... : what has to be typed into updateScheduledPost for these posts (id, uuid, media, text, alt text)."""
import json, sys, glob
O = '/home/claude/q2/ig/orig'
for a in sys.argv[1:]:
    for f in sorted(glob.glob(f'{O}/{a}*.json')):
        p = json.load(open(f)); print('#', p['publicationDate']['dateTime'][:16], p['id'], p['uuid'], p['media'][0].split('8620116-file-')[1]); print(json.dumps(p['text'], ensure_ascii=False)); 
        if p.get('mediaAltText') and p['mediaAltText'][0]: print('ALT', json.dumps(p['mediaAltText'][0], ensure_ascii=False))
