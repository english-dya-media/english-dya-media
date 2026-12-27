"""opt.py KEY name=value ... : sets options of a story in stories.txt (name= removes it); field:q=..., field:a=..., field:w=..., field:seg=... replace a text field"""
import sys
p = '/home/claude/v3/stories.txt'; L = open(p, encoding='utf-8').read().split('\n'); k = sys.argv[1]; i = [j for j, l in enumerate(L) if l.split('|')[0].strip() == k and l[:1] != '#'][0]; q = [x.strip() for x in L[i].split('|')]; q += [''] * (6 - len(q)); o = dict(x.strip().split('=', 1) for x in q[5].split(';')) if q[5] else {}
for a in sys.argv[2:]:
    n, v = a.split('=', 1)
    if n.startswith('field:'): q[{'q': 1, 'a': 2, 'w': 3, 'seg': 4}[n[6:]]] = v
    elif v: o[n] = v
    else: o.pop(n, None)
q[5] = '; '.join(f'{a}={b}' for a, b in o.items()); L[i] = ' | '.join(q if q[5] else q[:5]); open(p, 'w', encoding='utf-8').write('\n'.join(L)); print(L[i])
