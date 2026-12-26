# 30 more GeoWorks clips (clips 11-40): plan, recipe, status

## Request (24 Dec 2026, 14:27 Europe/Rome, verbatim)
«۳۰ تا دیگه درست کن و بفرست اینجا / مهم نیست چقدر زمان ببرا»
-> make 30 more clips in the same style and send each one HERE with SendUserFile as soon as it is ready.
Not asked: scheduling these on LinkedIn (ask at the end). The 10 earlier clips are already scheduled 26 Dec - 4 Jan.
Rules from earlier: English narration, NO Persian anywhere in the video, GeoWorks logo, 3D cut-away diorama look. Reply to him in short Persian.
The list of topics was sent to him with SendUserMessage at the start.

## Recipe for one clip (N = module name such as c11_trench)
1. `. /home/claude/env.sh`  (venv + cd /home/claude/v3; helpers st cs vo both)
2. write clips/N.py (timeline / build / pose / overlay), see c06_tunnel.py as pattern; shared pieces in kit2.py (3D) and ov.py
3. `vo N`            voice + recognition check (CHECK lines = heard differently)
4. `both N /tmp/s.jpg ev+.5 ev2 ...`   preview stills (PCT=60 size, SC=.42 scale); look, fix
5. `python audit.py N` label collisions; `python jumps.py N` things that pop in/out
6. `echo N >> work/queue.txt`  the queue (queue.sh, run in background) renders and assembles -> out/FILE.mp4
7. `python check.py N` and `python hear.py N`, look at /tmp/sheet.jpg
8. SendUserFile with a one-line Persian caption; tick the status table below

## Status
(queue2.sh runs detached: `tail work/queue.log`; finished film = out/FILE.mp4. If it died: line number k of the next clip in work/queue.txt, then `setsid nohup ./queue2.sh k > work/queue.out 2>&1 < /dev/null &`; a file work/N/keep before that makes go.sh continue a half-finished clip)
Written + queued: ALL of c11 ... c40 (40 files in clips/, order in work/queue.txt). Only rendering, checking and sending is left.
Checked + SENT to him: 11-40 (all 30 done) (fin.sh NAME waits and checks; sheet = /tmp/sheet_NAME.jpg)

## Lessons (keep)
- Shots: A = whole block (fit), B = front view about 20-21 m wide, C = close-up 12.6-15 m wide with ground level near y = 500 px (centre z about -5). Max 4 camera moves (each move frame is a full redraw).
- `TITLE_FRONT = True; TOPFADE = (312, 392)` keeps titles clean when rigs or poles reach up. Block about 20 x 13 m, depth 12 m, `FLOOR` = lowest open ground.
- Things on the cut plane sit at x = +.02 to +.06; water bodies are Sec with x0=-.006; use kit2.Sec (crisp edges), halfcyl/halftube/zspan for holes and piles, Crane/rigonly/rigpose, barge, tug, ladder, heap, pebbles, drive (cars), grid (section stations).
- Overlay short forms on Pic p: lab (leader label), tg (pill), ar (arrow), stream (streaks), flow (dots), waves, ring, crack, plot; times are (appear, gone).
- Labels: keep 24 px from the edge, avoid y > 1480 px (captions) and y < 330 px (title).
- Whisper check must print no CHECK line (respell the text or change the word).
- lit('key', .25) = palette material that glows a little, for pits, tunnels, basements (else they are black). Never let two faces share a plane (black patches): lift slabs by .04.
- Hollow things in water or ground: ground = Sec.set(gap=(top, bottom)) with doubled stations at the ends; water = WaterBlock.set(level, bedfn, holes). A top surface must never sweep through the hollow.
- Previews at PCT=48 are enough for layout.

## Storyboards still to make (narration idea; facts are standard textbook/practice)
16 dynamic compaction: 20 t weight, loose sand full of gaps, blow by blow crater grows less and less, depth about half the square root of tonnes x metres (20 t x 20 m -> about 10 m), grid passes, neighbours shaken -> sensors, not for soft wet clay.
17 geofoam: highway on foam blocks, soft clay settles under heavy fill, foam weighs about 1/100 of soil, blocks laid like bricks, slab spreads wheels, membrane against petrol, floats in a flood so needs weight on top. End: "Sometimes the best fill weighs almost nothing."
18 ground anchors: pit without props, soil pushes, drill past the sliding wedge, steel strands, grout only the far end, free length stretches like a spring, jack pulls + locks, every anchor is tested, next level. End: "A nail waits for the soil to move. An anchor doesn't."
19 top-down: tower and basement grow at the same time; walls + steel columns in deep piles, ground slab on soil, dig under it through an opening, slabs brace the walls, floor by floor down and up.
20 dewatering: hole becomes a lake, water table, wells around the pit, cones of depression join, neighbours settle (lost buoyancy), recharge wells, pumps run until the basement is heavy enough or it floats. End: "First move the water. Then move the soil."
21 TBM (long section): wheel, chamber pressure holds the face, screw takes soil out as fast as it comes in (too fast sinks, too slow heaves), arm places segments into a ring, jacks push off the ring, grout behind. End: "A factory that crawls through the earth."
22 mountain tunnel drill and blast (general, no recipes): drill pattern, fires from the middle outward a fraction of a second apart, fans + loaders, rock arch, bolts + sprayed concrete, good rock long steps / broken rock short steps. End: "The mountain carries the mountain."
23 immersed tunnel: cast on land, sealed, floats, towed, trench in seabed, water tanks make it sink, rubber seal, pump out between bulkheads -> sea presses joint shut, cover with sand and stone. End: "The sea that wants to get in is what keeps it closed."
24 HDD: pipe under a river, rig on the bank, slanted head: spin = straight, push without spinning = curve, transmitter, comes up on the other side, wider cutter pulled back, drilling mud keeps it open, pull the pipe through. End: "The river never noticed."
25 cutting the toe: upper part pushes, lower part holds, toe = brake, cut it: crack on top, trees lean, slide; loading the top does the same; repair: weight on the toe, less at the top, drain. End: "Before you dig at the bottom, ask what it is holding up."
26 rockfall: ice in cracks, falls and bounces, scale loose blocks, bolts, mesh curtain, flexible net with brakes gives way and holds. End: "You can't stop every rock. You can choose where it lands."
27 debris flow: small stream, loose soil in the channel, burst of rain, like wet concrete, grows, boulders at the front, spreads on the fan where people build, nets/dams stop boulders and let water pass, sensors upstream give a few minutes. End: "If you live on a fan, look up the valley."
28 rapid drawdown: lake leans on the slope, slope full of water, slow lowering = drains, fast = support gone but water stays, slides into the empty lake, lower slowly, rock layer on the face drains. End: "The danger isn't the water in the lake. It's the water left behind."
29 quick clay: settled in the sea, salt holds plates in open structure, land rose, fresh water washed salt out, looks solid, small slide at the river, turns liquid, retrogresses slice by slice to houses far away, found with drilling + lab, fixed by lime-cement columns / supporting the river bank. End: "Solid, until something disturbs it."
30 slope monitoring (general knowledge only, never his device): mm per month, radar satellite compares passes, robotic total station + mirrors, GPS, tube through the slope bends where it slides (depth), piezometer, is it speeding up? End: "Steady gives you time. Speeding up gives you a warning."
31 earth dam: clay core, rock shells, clay can crack, thin sand filter behind the core catches grains so a leak can't grow, drain, riprap, spillway. End: "The layer that saves the dam is the thinnest one."
32 levee: three ways: overtopping erodes the back, soaking + slump, water under it boils up behind; sandbag ring raises the water so it pushes back (does not stop it); wider levee, cutoff wall, toe drain. End: "The river finds the weakest point."
33 liquefaction: grains touch and carry, shaking -> water takes the load, sand acts like a thick liquid, buildings sink and tilt, manholes and tanks float up, sand boils, afterwards lower; cure: compact, drain, deep piles. End: "The building was strong. The ground wasn't."
34 soft ground shakes harder: same quake, same building on rock and on soft clay; waves slow down in soft ground and grow; layer has its own rhythm; resonance; building with the same rhythm gets the worst; measure wave speed. End: "Ask what you are standing on."
35 frost heave: 9 percent expansion isn't enough, silt pulls water up, ice lenses grow, road lifts, spring thaw from the top, trapped water, truck breaks it, clean gravel stops the climb. End: "No water, no ice lens, no bump."
36 swelling clay: wet swells / dry shrinks, edges move, middle stays moist, walls crack, tree drinks more, cracks open in summer close in winter, go below the active zone, steady moisture. End: "The house didn't get old. The ground got thirsty."
37 subsidence: well pipe sticks out of the ground, water helps carry, pumping lowers pressure, clay squeezes, some cities > 10 cm a year, uneven -> cracks, sea floods, does not bounce back, stop pumping slows it. End: "The city isn't too heavy. The ground is too empty."
38 leaning tower: softer clay on one side, lean moves the weight, can't pull, can't dig the low side, take soil out under the HIGH side with thin inclined drills, turned back half a degree. End: "They didn't push the tower up. They let the other side down."
39 underpinning: old house, weak soil under a corner, micropiles drilled through the old footing (no wider than a dinner plate, carries dozens of cars), in pairs leaning both ways, load goes to firm ground. End: "New legs for an old house."
40 offshore monopile: one steel tube up to ten metres wide, hammered about thirty metres into the seabed, weight isn't the problem, wind and waves push, sand pushes back both ways, rocks against scour, ring of bubbles against noise. End: "The wind pushes. The seabed answers."
Reserve topics: permafrost houses on legs, landfill liner, jet grouting, rock wedge.
environment restarted 04:33 on 25 Dec: queue2 started again at c38 (keep file), asm.sh c37
25 Dec 09:20: he said Yes -> all 30 scheduled on LinkedIn (GeoWorks, Metricool 8620116), 5 Jan - 3 Feb 2027, 11:00, one a day; ids in work/linkedin_ids_11_40.json; notes pushed to geoworks-studio (a13dddf); texts in captions/ and send/GeoWorks_LinkedIn_texts.txt
25 Dec 09:35: his correction: 3 posts a day in all (Short 09:00 + clip 11:00 + figure 14-20h); runbook e74da16 + prompt of the nightly Short task changed
