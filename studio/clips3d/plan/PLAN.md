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
- 27 Dec 02:55: **everything is made and scheduled: 27 Dec 2026 to 3 May 2027, 128 days, 384 posts, every one on LinkedIn and Instagram (geo_workss)**. Read back in 13 windows of ten days, compared with the originals (igc.py), no text or film twice.
- The older Shorts (27 Dec - 3 Feb, no. 11-49) run on both pages with their first films. The versions with the GeoWorks logo wait in geo40/logo (short11.mp4 ... short49.mp4; 19 is also corrected): swap them only after his clear yes, same text and time.
- Corrected after the first upload (labels that covered the logo or each other, cars over the step): clips 48, 50, 52, 58, 105, 113, 122, 126. Clip 55 (18 Feb): the voice said "grid" where the caption says "geogrid"; new sound, same picture, replaced in its post on 27 Dec (word list with sounds: SAY in clips/c55_geogrid.py and quiz.py).
- Stories: his yes came on 27 Dec, 15:59 ("Ok schedule two stories per a day / And prepare all of them and send to metricool"). 254 quiz stories, 28 Dec - 3 May, Instagram only: 12:30 = Short of the day (s12 = 28 Dec ... s138 = 3 May), 18:00 = 3D clip of the day (c3 ... c129). STATE (27 Dec, 18:27): all 254 are scheduled and read back (st.py: none missing, none twice, every day still has its three posts); stories.json has the post ids. Check-in set for 28 Dec 12:47: did the first one (12:30) really go out by itself?
- How a story is made: a line in stories.txt (question | answers, the right one with * | why | part of the film | options), `python story.py KEY... voice` (speaks it and listens to it), `python story.py KEY... still OUT.jpg .19 1 r+1.6 e-0.6` (look), `python story.py KEY...` (film, about 45 s each; stq.sh = two workers on work/story/queue.txt), okst.py KEYS, pushst.sh KEYS (28 at a time; the next upload only after the posts are created: Metricool copies the film at that moment), createScheduledPost. mix.py = right answer in turn at A, B, C; opt.py = change one field; li.py = spoken lines of a film. Unknown words get their sounds in SND (story.py).
- cur.py and back.py leave stories out, st.py checks them (and that every day still has its three posts).
- Tools: tagcheck.py CLIP... finds labels over the logo, heading, subtitle or another label; cover.py NN makes the cover; nxt.sh NN waits for a clip and shows sheet + cover; up.sh NN uploads; overview.py makes GeoWorks_plan.pdf and the text file.
- From 4 May 2027 on: the two daily jobs go on with one Short and one figure a day.
