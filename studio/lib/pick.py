#!/usr/bin/env python3
"""Draws the figure topic and the posting time for a date.   usage: python3 lib/pick.py YYYY-MM-DD
The draw is seeded by the date, so it gives the same answer every time it is run for that date.
Topics already in figures.json are left out; the time is a random minute from 14:00 to 20:00 Europe/Rome
(the daily Short goes out at 11:00)."""
import json, pathlib, random, re, sys

root = pathlib.Path(__file__).resolve().parents[2]
date = sys.argv[1]
if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date): sys.exit('usage: python3 lib/pick.py YYYY-MM-DD')
pool = re.findall(r'^### (F\d+) · (.+)$', (root / 'FIGURES.md').read_text(encoding='utf-8'), flags=re.M)
pool.sort(key=lambda p: int(p[0][1:]))
reg = json.loads((root / 'figures.json').read_text(encoding='utf-8'))
for f in reg:
    if f['date'][:10] == date:
        print(f"{date}: already has {f['id']} {f['title']} at {f['date'][11:16]} (post {f['post']})"); sys.exit(0)
used = {f['id'] for f in reg}
left = [f'{i} {t}' for i, t in pool if i not in used]
if not left: sys.exit('POOL EMPTY: add topics to FIGURES.md first')
r = random.Random('geoworks-figures-' + date)
topic, minute = r.choice(left), r.randint(14 * 60, 20 * 60)
print(f'{date}: {topic} | post at {minute // 60:02d}:{minute % 60:02d} Europe/Rome | {len(left) - 1} topics left after this one')
