# site3d: "how it is done on site" clips in 3D

Vertical clips (1080x1920, 30 fps, 20 to 30 s, music only, English) that show a piece of geotechnical site work as a
time-lapse seen from above, with the ground cut open along a section. Everything is code: the scene is three.js, rendered
frame by frame in headless Chromium (software WebGL, about 2.3 s a frame); captions, tags and charts are drawn on top with
the studio's canvas library; the music is synthesised. No stock footage, no stock music, nothing to pay for.

Status: **pilot, made only when Salar asks**. Clip 01 was made on 22 Dec 2026 and, on his word ("post it on LinkedIn
around 20, with caption"), scheduled for the same day at 20:00 Europe/Rome on the GeoWorks Page (Metricool post
`480246528`, see `clips.json`). That day already had its Short at 11:00: the second video was his choice. Nothing else
from this folder is scheduled or published until he says so; the daily Short and the figure posts are separate and stay
as they are.

    lib/stage.js      renderer, light, post-processing, plants, people, vehicles
    lib/machines.js   drill rig, auger, grout plant and other site equipment
    lib/page.html     the page Chromium loads
    lib/shoot.js      stills, contact sheets, all frames, per-frame state and screen anchors
    lib/compose.js    frames + 2D layer -> stills, sheets, the picture
    lib/finish.py     picture + music -> build/final.mp4, verified
    clips/NN_slug/    scene.js (the 3D scene and its story clock), overlay.js (the 2D layer), music.py, caption.txt

## Making a clip

    cd studio/site3d && npm install     # three 0.165.0 (later releases dropped the GTAO pass); Playwright comes with the session, the canvas from ../node_modules
    C=clips/01_inclinometer
    node lib/shoot.js $C sheet 1,5,9,13,17,21,25 $C/build/s.jpg --scale 0.5     # look at the scene while building it (half size, about 1 s a picture)
    node lib/shoot.js $C anchors                                                 # state and screen anchors of every frame, without drawing
    node lib/shoot.js $C frames 0,150,285,405,570,700,863                        # a few full-size frames to design the 2D layer on
    node lib/compose.js $C sheet 0,150,285,405,570,700,863 $C/build/o.jpg
    node lib/shoot.js $C frames 0 431 & node lib/shoot.js $C frames 432 863; wait   # all frames, two processes side by side: about 17 minutes
    node lib/shoot.js $C anchors                                                 # the two processes overwrite each other's anchors: write them again
    python3 $C/music.py
    python3 lib/finish.py $C                                                     # -> build/final.mp4, build/final_sheet.jpg, VERIFY OK

## Narrated lessons (clip 02 onwards)

Salar's verdict on clip 01 (22 Dec 2026): good to look at, but unclear and not educational. He wants this 3D look **and**
teaching, for all geotechnical topics. Clip 02 (standard penetration test) is the answer and the pattern to follow:

* One concept, a hook question on the first frame, the mechanism, a worked example with real numbers, the takeaway:
  the structure of the Shorts (`RUNBOOK.md`), with the same voice (`af_heart`), 30 to 38 s of speech, 40 to 58 s in all.
* The camera is close (about 100 px per metre): the subject fills the safe height of the frame. What is too small to
  see in the scene (a hammer, a sampler) is drawn large in a panel beside it, linked to the object by a ring and a line.
* Every spoken line is on screen as a large caption (`lib/draw.js`, `captions`), so the clip works without sound.
* The picture follows the voice: `narration.json` holds the lines and a `plan` (cues and holds); `lib/timing.py` turns the
  measured line lengths into `build/timing.json`, and `scene.js` and `overlay.js` take every time from it.
* Sound: the voice, a quiet bed that comes forward when nobody speaks, and sound for what happens (`lib/sound.py`).

    C=clips/02_spt
    python3 ../lib/voice.py site3d/$C        # from studio/: clips + recognition check; every line must print ok
    python3 lib/timing.py $C                 # from studio/site3d: cues, holds, narration_raw.wav
    node lib/shoot.js $C anchors && node lib/shoot.js $C frames 0 719 & node lib/shoot.js $C frames 720 1440; wait; node lib/shoot.js $C anchors
    python3 $C/music.py && python3 lib/finish.py $C      # mixes, checks every line in the finished file by recognition, VERIFY OK

Clip 02 was sent to Salar on 22 Dec 2026 for his opinion; it is not scheduled.
The daily Short 09 (scheduled for 25 Dec 2026, see `episodes.json`) teaches the same topic with the same example
(4, 7, 9, N = 16) as a 2D schematic: say so when he decides about clip 02.

## Cut-away lessons (24 and 25 Dec 2026)

Forty narrated 3D lessons of 36 to 48 s that Salar asked for in a chat: ten that he approved after seeing them, then thirty more
in the same style. On his word they are scheduled one a day at 11:00 Europe/Rome, on top of the day's Short (09:00 on those days)
and figure: numbers 1 to 10 from 26 Dec 2026 to 4 Jan 2027, numbers 11 to 40 from 5 Jan to 3 Feb 2027. Topics, post ids and file hashes: `cutaways.json`
(`backlog_rows` = rows of `BACKLOG.md` that touch the same subject). They were made with Blender in that chat, with another voice
(`am_michael`); neither their code nor the films are in this repository.

## Posting a clip (only on Salar's word, at the time he names)

    bash ../lib/publish.sh $C/build/final.mp4 3dNN       # run from studio/site3d; uploads short3dNN.mp4 to the geoworks-media branch, prints the URL

Then `createScheduledPost` exactly as in step 11 of `RUNBOOK.md` (brand `8620116`, LinkedIn only, `autoPublish` true,
`media` = that URL, `text` = the clip's `caption.txt`). The result must show `PENDING` and a media URL on
`static.metricool.com`. Record the post in `clips.json`, commit and push.

## What keeps a clip correct and clean

* The scene is deterministic: `update(t)` sets everything from the clip time, there is no clock and no `Math.random`.
* Numbers shown on screen are never typed into the 2D layer: `overlay.js` reads them from `build/meta.json` (written by the
  scene) and from the per-frame state. If something is drawn exaggerated, the scene holds the real figure and the factor, and
  the picture says so (clip 01: "movement drawn x15").
* The camera does not move. Everything that stands still is then identical from frame to frame, which keeps the file small
  and the picture clean after LinkedIn compresses it again; `compose.js` blends each frame with its neighbours (1:2:1), so
  moving things get the ghosting of a time-lapse.
* Same safe zones as the Shorts: nothing that matters above y = 190, below y = 1500 or right of x = 940; text 30 px or more
  (chart ticks may go down to 25 px).
* Same rules as the Shorts for the content: standard practice only (for clip 01: ASTM D6230 and the manufacturers' manuals),
  nothing about Salar's unpublished research, never his software.
* Look before sending: contact sheets while building, then `final_sheet.jpg` and a few full-size frames from the finished file.
