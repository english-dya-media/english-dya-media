"""Writes the lists of topics already made (Shorts 50-138, figures F55-F137, 3D clips 41-129) into BACKLOG.md, FIGURES.md and RUNBOOK.md. Run again at any time."""
import json, re, os, sys
sys.path.insert(0, '/home/claude/q2'); R = '/home/claude/english-dya-media/'; ep = json.load(open(R + 'episodes.json')); fg = json.load(open(R + 'figures.json')); c3 = json.load(open(R + 'clips3d.json'))
import plan, datetime as D
# ---- BACKLOG
p = R + 'BACKLOG.md'; s = open(p).read()
s = re.sub(r"Made so far: see `episodes.json`\..*?\n", "Made so far: see `episodes.json`. **Shorts 1 to 138 are made** (10 to 49 on 25 Dec 2026, 50 to 138 on 26 Dec 2026, scheduled up to 3 May 2027), so the next run first adds new rows from 139 on. Take the first number that is not there, and never repeat a topic of the table, of the list \"Made on 26 Dec 2026\" below, or of the 3D clips.\n", s, count=1)
s = re.split(r"\n## Made on 26 Dec 2026", s)[0].rstrip() + "\n\n## Made on 26 Dec 2026 (Shorts 50 to 138, 4 Feb to 3 May 2027)\n\n" + '\n'.join(f"- {e['n']} {e['title']}" for e in ep if e['n'] >= 50) + '\n'
open(p, 'w').write(s)
# ---- FIGURES
p = R + 'FIGURES.md'; s = open(p).read(); new = [f for f in fg if int(f['id'][1:]) >= 55]; blk = "## Made on 26 Dec 2026 (F55 to F137, 4 Feb to 3 May 2027)\n\nAll of these are made and scheduled; they stand here so that no topic is drawn twice.\n\n" + '\n'.join(f"### {f['id']} · {f['title']}\nMade on 26 Dec 2026.\n" for f in new) + '\n'
s = re.sub(r"## Made on 26 Dec 2026 \(F55.*?(?=## When the pool runs low)", '', s, flags=re.S); s = s.replace("## When the pool runs low", blk + "## When the pool runs low", 1); open(p, 'w').write(s)
# ---- RUNBOOK
p = R + 'RUNBOOK.md'; s = open(p).read()
s = s.replace("""   **3D clips** (media `.mp4`, post ids in `studio/site3d/cutaways.json`, one a day at 11:00 from 26 Dec 2026 to
   3 Feb 2027).""", """   **3D clips** (media `.mp4`, post ids in `studio/site3d/cutaways.json` and `clips3d.json`, one a day at 11:00 from
   26 Dec 2026 to 3 May 2027).""")
s = s.replace("that also has a 3D clip (those go out at 11:00; see `studio/site3d/cutaways.json`).", "that also has a 3D clip (those go out at 11:00; see `studio/site3d/cutaways.json` and `clips3d.json`).")
s = s.replace("| `episodes.json` | what has been made, its Metricool post id and date |", "| `episodes.json` | what has been made, its Metricool post id and date |\n| `clips3d.json`, `studio/clips3d/` | the 3D clips from number 41 on: post ids and dates; code, voices and plan of how they were made (`plan/PLAN.md`) |") if '`clips3d.json`, `studio/clips3d/`' not in s else s
note = """- 25 Dec 2026 (evening), "make the three months after that, too, all posts": Shorts 50 to 138 (09:00), figures F55 to F137 and the
  3D clips 41 to 129 (11:00, `clips3d.json`) for 4 Feb to 3 May 2027, made in one go in the same chat. Until those run out, the two
  daily jobs find nothing to do, and that is right. From 4 May 2027 the daily rhythm goes on: one Short (11:00 again, once the 3D
  clips are over) and one figure.
"""
if '(evening), "make the three months' not in s: s = s.replace("- Branches cannot be deleted from this environment", note + "- Branches cannot be deleted from this environment", 1)
s = s.replace("""  `figures.json`. Until those run out, the two daily jobs find nothing to do, and that is right. From 4 Feb 2027 the daily rhythm
  goes on: one Short (11:00 again, as the 3D clips are over) and one figure.
""", """  `figures.json`.
"""); open(p, 'w').write(s)
print(len([e for e in ep if e['n'] >= 50]), 'Shorts', len(new), 'figures', len(c3), 'clips')
