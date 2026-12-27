"""mix.py KEY... : puts the right answer of these stories at A, B or C in turn, so that no letter wins. Answers with a natural order (numbers, same, twice, true or false ...) stay as written. Writes stories.txt."""
import re, sys, random
K = []
for x in sys.argv[1:]: m = re.match(r'([cs])(\d+)-(\d+)$', x); K += [f'{m[1]}{i}' for i in range(int(m[2]), int(m[3]) + 1)] if m else [x]
L = open('/home/claude/v3/stories.txt', encoding='utf-8').read().split('\n'); day = lambda k: (int(k[1:]) - (3 if k[0] == 'c' else 12)) * 2 + (k[0] == 'c'); I = {l.split('|')[0].strip(): i for i, l in enumerate(L) if '|' in l and l[0] != '#'}
order = re.compile(r'\d|\b(twice|half|double|times|quarter|third|true|false|year|years|top|bottom|middle|both|neither)\b', re.I); cnt = [0, 0, 0]; last = []
for k in sorted(I, key=day):
    p = L[I[k]].split('|'); a = [x.strip() for x in p[2].split(';')]; r = [i for i, x in enumerate(a) if x[0] == '*'][0]
    if k in K and len(a) == 3 and not order.search(p[2]) and 'keep' not in L[I[k]]:
        rnd = random.Random(k); c = [i for i in range(3) if last[-2:] != [i, i]]; t = min(c, key=lambda i: (cnt[i], rnd.random())); w = a.pop(r); a.insert(t, w); r = t; p[2] = ' ' + ' ; '.join(a) + ' '; L[I[k]] = '|'.join(p)
    if len(a) == 3: cnt[r] += 1; last.append(r)
open('/home/claude/v3/stories.txt', 'w', encoding='utf-8').write('\n'.join(L)); print('A B C:', cnt, ''.join('ABC'[i] for i in last))
