import json,glob,sys
for n in sys.argv[1:]:
    d=json.load(open(glob.glob(f'/home/claude/english-dya-media/studio/episodes/{n}_*/narration.json')[0])); L=d['lines']; v=L.values() if isinstance(L,dict) else L
    print('==',n,d.get('title','')); print(' '.join((x if isinstance(x,str) else x.get('text','')).replace(' | ',' ') for x in v))
