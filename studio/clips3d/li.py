"""li.py KEY... : spoken lines with their numbers (time in seconds of the start)"""
import json, sys, re
O = json.load(open('/home/claude/v3/lines.json'))
for x in sys.argv[1:]:
    m = re.match(r'([cs])(\d+)-(\d+)$', x)
    for k in ([f'{m[1]}{i}' for i in range(int(m[2]), int(m[3]) + 1)] if m else [x]): print(k, ' '.join(f'[{i}|{a:.0f}] {t}' for i, (a, b, t) in enumerate(O[k])))
