"""Print the narration of clips: python3 saytext.py 56 57 …"""
import sys, re, glob
for n in sys.argv[1:]:
    f = glob.glob(f'clips/c{n}_*.py')[0]; s = open(f).read(); tl = s[s.index('def timeline'):s.index('def ', s.index('def timeline') + 5)]
    parts = re.findall(r'(?:hook\(s, |beat\(s, t, |close\(s, t, )((?:"[^"]*"|\'[^\']*\')(?:\s*,\s*(?:"[^"]*"|\'[^\']*\'))*)', tl); out = []
    for p in parts: q = [a or b for a, b in re.findall(r'"([^"]*)"|\'([^\']*)\'', p)]; m = [x for x in q if '|' in x or x.endswith(('.', '?', '!'))]; out.append((m[-1] if m else q[-1]).replace(' | ', ' '))
    print(f'== {n} {f[9:-3]}\n' + ' / '.join(out))
