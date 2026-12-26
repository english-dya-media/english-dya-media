# Three more months: 4 Feb - 3 May 2027 (89 days, 3 posts a day = 267 posts)

## Request (25 Dec 2026, 21:44 Europe/Rome, verbatim)
«برای سه ماه بعدشم بساز / همه پست ها رو»  -> make ALL posts (Short 09:00, 3D clip 11:00, figure 14-20h) for the three months after 3 Feb too.
Told him at 21:46 (SendUserMessage): 4 Feb - 3 May, 89 days, 267 posts, in date order, checked and scheduled as they get ready; about two days because of the 3D rendering; new Shorts carry the GeoWorks logo.
OPEN QUESTION to him (asked 25 Dec 11:35 and again 21:46, no answer yet): swap the videos of the 40 earlier Shorts (10-49) for the versions with logo (geo40/logo/shortNN.mp4, 19 = also corrected)? Do it ONLY after a yes (then: upload in groups of 10, updateScheduledPost, read back).

## Where things are
- Shorts + figures: /home/claude/english-dya-media (branch geoworks-studio), scripts in /home/claude/geo40 (see geo40/PLAN.md), kits studio/lib/kit.js, figkit.js
- 3D clips: /home/claude/v3 (PLAN30.md = recipe + lessons), clips/cNN_name.py, kit.py kit2.py lib.py (3D), ov.py (overlay), comp.py, render.py, mixer.py
- This job: /home/claude/q2 (topic tables topics_*.md, status below)

## 3D clips: faster renderer and short forms (25 Dec, 23:30)
- render.py now draws key pictures only and works out the ones between them from exact geometry (warp.c -> warp.so); 5-6 min of drawing a clip instead of ~27 (both cores free). comp.c -> comp.so speeds up the assembly. Old versions: render_30clips.py, comp_30clips.py.
- base.py: shots / hook / beat / close / pops / wave + time helpers with event strings: T_('ev+.3') Z(ev, d)=ease POP ZI IO(a, b) ON(a, b) FD(a, b) HK(d)=still in the opening scene. beat(s, t, eye, title, text, cam=None, name=(caption piece, offset), ...).
- kit3.py: Ground (cut, sink, gap, dz, stones, plants), slab, layer (thin bodies between curves), Soft (bendable object), Traffic / TrafficY, Train, rails, sheetwall, pilerow, bore / circgap (round tunnels), ship, turbine, frame3, people, put.
- ov.py Pic: lab, tg, ar, ars, ok take event strings.
- Making a clip: write clips/cNN_name.py, `vo N`, `PCT=48 both N /tmp/s.jpg ev+.5 ...`, look, fix, `echo N >> work/queue3.txt`. queue3.sh (running: work/queue3.log) draws, assembles, checks (work/N/check.log, /tmp/sheet_N.jpg) and deletes the frames.
- A closed gap must sit at mid height of the opening (no sliver); bodies must not share the plane x = 0 with the ground (black patches): use x0=.012 or more.

## STATUS (kept up to date; truth = python3 back.py on a getScheduledPosts result, posts.json)
- 26 Dec 05:20: **figures done (all 89), Shorts done (all 89, 50-138), 3D clips scheduled 41-55 (4 - 18 Feb)**. Read back + recorded: figures all, Shorts 50-103, 105, 107-113; still to read back: Shorts 104, 106, 114-138 and clips 41 on.
- 3D clips written and queued up to c101 (work/queue3.txt, runner queue4.sh); being drawn: c56 on. Next to write: c102 arch_dam ... c129 moon_soil (plan.py c 102 129).
- Upload of Shorts and clips together: q2/push.sh s104 c52 ... (branch geoworks-media is overwritten; schedule the group before the next push).
- Clip 3D code is backed up in the repo under studio/clips3d (rsync, see below).
- Swap of the 40 earlier Shorts (10-49) only after his clear yes.
