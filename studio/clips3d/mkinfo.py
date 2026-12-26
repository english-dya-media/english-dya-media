"""mkinfo.py NN ... : the exact `date` and `info` for createScheduledPost of clips NN (clip 11 = 5 Jan 2027, one a day, 11:00 Europe/Rome)."""
import json, sys, glob, os, datetime as D
os.chdir('/home/claude/v3')
def item(n):
    k = os.path.basename(glob.glob(f'out/{n}_*.mp4')[0])[:-4]; day = D.date(2027, 1, 5) + D.timedelta(days=n - 11)
    text = open(f'captions/{k}.txt').read().strip()
    return dict(n=n, slug=k, date=f'{day}T11:00:00+01:00', info=dict(autoPublish=True, descendants=[], draft=False, firstCommentText='', hasNotReadNotes=False, media=[f'https://raw.githubusercontent.com/english-dya-media/english-dya-media/geoworks-media/short3d{n}.mp4'], mediaAltText=[], videoCoverMilliseconds=1000, providers=[dict(network='linkedin')], publicationDate=dict(dateTime=f'{day}T11:00:00', timezone='Europe/Rome'), shortener=False, text=text, linkedinData=dict(previewIncluded=True, type='post')))
if __name__ == '__main__':
    for a in sys.argv[1:]:
        i = item(int(a)); print('####', i['n'], i['date']); print(json.dumps(i['info'], ensure_ascii=False))
