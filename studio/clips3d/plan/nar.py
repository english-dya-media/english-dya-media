"""nar.py NN_slug 'Title' <<< lines : writes narration.json (one spoken line per input line, '|' = new phrase)"""
import sys, json, os
d = '/home/claude/english-dya-media/studio/episodes/' + sys.argv[1]; os.makedirs(d, exist_ok=True); L = [l.strip() for l in sys.stdin.read().strip().split('\n') if l.strip()]
json.dump(dict(title=sys.argv[2], voice='af_heart', lines={f'L{i}': l for i, l in enumerate(L)}, gap=.46, gaps={}, tail=2.0), open(d + '/narration.json', 'w'), indent=1, ensure_ascii=False); print(sys.argv[1], len(L), 'lines', sum(len(l.replace('|', '').split()) for l in L), 'words')
