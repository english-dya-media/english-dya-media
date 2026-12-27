# Runbook: GeoWorks daily Shorts

**GeoWorks** is Salar Khaiiatali's brand for geotechnical engineering: his software and short lessons on soil
mechanics. This branch (`geoworks-studio`) holds the pipeline that makes one **schematic, narrated Short** a day and
schedules it on the **GeoWorks LinkedIn Page** and on the **GeoWorks Instagram page** (`geo_workss`), as one post for both, through
**Metricool** (brand id `8620116`, timezone Europe/Rome).
One scheduled job uses this file: **"GeoWorks: next Short"** (daily).

This branch has nothing to do with the other Instagram page, `@english_dya`, whose studio lives on `main`. Never touch `main`, the
`media-*` branches or Metricool brand `7830959` from here.

## The format (keep it)

- Vertical 1080×1920, 30 fps, **40–58 s** (never 60 s or more), English, one concept per Short.
- Drawn in code (`studio/lib/gw.js`, Skia canvas), light "engineering paper" look, ground section in the lower half.
  Colour code: **orange = soil grains / effective stress**, **blue = water / pore pressure**, dark ink = total or
  neutral quantities. A dark chip at the top left names the topic.
- Structure: a **hook question** that is readable on the very first frame → **one schematic model** that explains
  the mechanism → a **worked example with real numbers** → the **consequence** in one line.
- Narration: Kokoro voice `af_heart` (Apache-2.0), 30–38 s of speech, short sentences that say what the screen
  shows. Every line is also on screen in some form (headline, tag, readout), so the Short works without sound.
- Safe zones: nothing important above y = 190, below y = 1500, or right of x = 940 (LinkedIn/YouTube overlays).
  Headlines start at x = 80. Body text ≥ 30 px, headlines 60–84 px.
- **Caption** (owner's correction, 17 Dec 2026: it must describe the video, not the Page): the hook question;
  2–4 sentences explaining the idea; "The example in the video:" with the numbers as bullets; the takeaway;
  3–4 hashtags (#SoilMechanics #GeotechnicalEngineering + topic). Plain text, no emojis, under 1,300 characters.
- Posted daily, on LinkedIn and Instagram in the same post (on Instagram as a Reel): at **11:00 Europe/Rome** (Metricool's best hour for the Page), or at **09:00** on a day
  that also has a 3D clip (those go out at 11:00; see `studio/site3d/cutaways.json` and `clips3d.json`).
  If the owner connects a YouTube channel to the brand and asks for it, add it as a second provider then.

## Accuracy rules (these posts carry the owner's professional name)

1. Standard textbook soil mechanics only (Terzaghi, Craig, Das, Budhu, Lambe & Whitman level). No research results,
   no site or company names, nothing about the owner's unpublished work or devices.
2. **Do not name or announce the owner's software** (KsLayer, GeoTwin or anything else) until he says it is released.
3. Every number shown or spoken is **computed in `episode.js`** from the stated inputs and printed by
   `node episode.js info`; check it against an independent hand calculation and write both in the commit message.
   Show the assumptions on screen (for example `c′ = 0`, drainage both ways).
4. SI units. Round on screen the way an engineer would (51 kPa, 1.7 years) and keep spoken and shown values equal.
5. If a relation or factor cannot be confirmed from standard sources, choose a simpler example. Never guess.
6. The voice is checked by speech recognition (`lib/voice.py`, `lib/finish.py`). Nobody listens to it before it
   goes out, so a line that is not heard as written must be reworded until it is.

## Files

| path | what it is |
|---|---|
| `studio/lib/gw.js` | canvas, fonts, palette, helpers (`drawRich` markup, `pill`, `arrow`, `headline`, `chip`, `vis`, `makeGround`), timing and the CLI: `node episode.js still\|sheet\|scene\|frames\|info` |
| `studio/lib/kit.js`, `studio/lib/auto.py` | the quick way, used for Shorts 10 to 49: `kit.js` = building blocks (ground, water, walls, piles, trucks, charts) for an episode drawn on the real clock, `python3 lib/auto.py episodes/NN_slug` = voice, check and timing in one step; then `lib/finish.py` as always. Read `episodes/49_differential_settlement/` as the example |
| `studio/lib/voice.py` | narration lines → clips + recognition check (`build/clips/`) |
| `studio/lib/timeline.py` | fits the animation to the clips (read its header: `cue`, `seg`, `until`) → `build/warp.json`, `build/narration_raw.wav` |
| `studio/lib/finish.py` | renders, mixes, verifies → `build/final.mp4`, `build/final_sheet.jpg`, prints `VERIFY OK` |
| `studio/lib/publish.sh` | uploads a video to the `geoworks-media` branch, or a figure to `geoworks-figures` (each overwritten every time), and prints its URL |
| `studio/lib/fig.js` | figures: page frame, `text`, `lines`, `label`, `card`, `heading`, `scene`, `ground`, `surface`, `axes`, `keep`, and the layout check |
| `studio/lib/figkit.js` | shorthand on top of `fig.js` (scenes, soil areas, slip surfaces, card rows, charts), used for all figures from 27 Dec 2026 on; `figures/18_shallow_and_deep/` is a good example |
| `studio/lib/pick.py` | draws the figure topic and posting time for a date |
| `studio/figures/NN_slug/` | `figure.js` (drawing), `caption.txt` |
| `figures.json`, `FIGURES.md` | figures made (post id, date), and the pool of figure topics |
| `studio/episodes/NN_slug/` | `episode.js` (drawing), `narration.json` (lines + timeline), `caption.txt` |
| `episodes.json` | what has been made, its Metricool post id and date |
| `clips3d.json`, `studio/clips3d/` | the 3D clips from number 41 on: post ids and dates; code, voices and plan of how they were made (`plan/PLAN.md`) |
| `stories.json` | the quiz stories on Instagram (two a day, 28 Dec 2026 to 3 May 2027): date, Short or clip, post id |
| `BACKLOG.md` | the ordered list of topics still to make |

Read `episodes/02_consolidation/` before writing a new episode (it is the cleanest example); `01_effective_stress/`
shows a magnified grain view. How an episode works:

- It is authored on a **story clock** `t` (seconds). `vis(t, tIn, tOut)` fades things in and out. Ambient motion
  (ripples, drips, bobbing) must use `S.amb`, the real clock, so that holds never look frozen.
- `narration.json` → `timeline` says where each line starts and which stretches of story time may be held or
  stretched to fit it. Put `until` only where nothing animates on the story clock, or on slow continuous motion.
- `cuts` are story times where the frame is calm; each stretch between cuts is rendered to its own file.

## Daily run

Do the steps in order; fix problems before moving on. If a step cannot be fixed, stop and schedule nothing.
Run the Python tools and scripts from `studio/` (`python3 lib/voice.py episodes/NN_slug`), and `node episode.js …`
from inside the episode's own folder.

1. **Setup**: `bash setup.sh` (drawing library, voice and recognition models, about 0.5 GB, a few minutes).
2. **Buffer check**: `getScheduledPosts` for brand `8620116`, from now to 10 days ahead. Count only the **Shorts**
   still to go: videos (media `.mp4`) whose post id is in `episodes.json`. Two other kinds of post share the Page; they
   are never counted here and never block a day: the daily concept figure (media `.png`, see "Daily figure") and the
   **3D clips** (media `.mp4`, post ids in `studio/site3d/cutaways.json` and `clips3d.json`, one a day at 11:00 from
   26 Dec 2026 to 3 May 2027). Posts whose `instagramData.type` is `STORY` are quiz stories: never counted either. A video that is in neither file: read its text, and if it is a Short that was not recorded, record it
   first. **3 or more Shorts: stop** (final reply "No action needed."). Otherwise make one episode; make a second one
   in the same run only if fewer than 2 Shorts were waiting and there is time to do both well.
3. **Topic**: the first row of `BACKLOG.md` whose number is not in `episodes.json`. If fewer than 7 topics are left,
   add 10 more standard topics to the end of the backlog (none repeated) in the same commit.
4. **Write the episode** in `episodes/NN_slug/`: `episode.js`, `narration.json`, `caption.txt`. Keep the format
   above. 9–13 narration lines, numbers spoken as words ("forty-nine kilopascals", "one point seven years").
5. **Numbers**: `node episode.js info`; compare with your hand calculation.
6. **Look at it**: `node episode.js sheet <t1,t2,...> build/s1.png --story` at the busiest moment of every beat
   (up to 6 per sheet), and open the sheets. Fix overlaps, clipped text, anything outside the safe zones, labels
   hidden behind panels, arrows on top of text, missing glyphs (a box in place of a symbol means the font lacks it:
   draw it or rephrase).
7. **Voice**: `python3 lib/voice.py episodes/NN_slug`. Every line must print `ok`; reword any `DIFF` line.
8. **Timing**: `python3 lib/timeline.py episodes/NN_slug`. Aim for gaps of 0.3–2.5 s between lines and a total of
   40–58 s. Then make sheets again without `--story` (real seconds), at about 75 % through each line, and check
   that each line is spoken over the picture it describes.
9. **Finish**: `python3 lib/finish.py episodes/NN_slug` must end with `VERIFY OK`. Open `build/final_sheet.jpg`
   (one frame per line, taken from the finished file).
10. **Upload**: `bash lib/publish.sh episodes/NN_slug/build/final.mp4 NN` prints the URL.
11. **Schedule** with `createScheduledPost`: brand `8620116`, providers `[{"network":"linkedin"},{"network":"instagram"}]`,
    `autoPublish` true, `media` = that URL, `text` = `caption.txt`, `linkedinData` `{"previewIncluded": true,
    "type": "post"}`, date = **the first day that has no Short yet**, tomorrow at the earliest (never today, never two
    Shorts on one day; a figure or a 3D clip on that day does not matter), at **09:00 Europe/Rome if a 3D clip is
    scheduled on that day, at 11:00 if not**. The `info` argument looks like this (here for 11:00):
    `{"autoPublish": true, "descendants": [], "draft": false, "firstCommentText": "", "hasNotReadNotes": false,
    "media": ["<URL>"], "mediaAltText": [], "videoCoverMilliseconds": 1000, "providers": [{"network": "linkedin"}, {"network":
    "instagram"}], "publicationDate": {"dateTime": "2026-12-19T11:00:00", "timezone": "Europe/Rome"}, "shortener": false, "text":
    "<caption>", "linkedinData": {"previewIncluded": true, "type": "post"}, "instagramData": {"autoPublish": true, "type": "REEL",
    "showReelOnFeed": true, "isAiGenerated": true}}`, with `date` = the same moment with its offset
    (`2026-12-19T11:00:00+01:00`; +02:00 in summer time). The result must show status `PENDING` and a media URL on
    `static.metricool.com`, and both networks must be in `providers`. `isAiGenerated` stays `true` for every video: Instagram asks
    for this label when the voice is made by a computer. If Metricool refuses the post because of Instagram (for example, the
    connection has run out), schedule it for LinkedIn alone and say so in the final reply.
12. **Record**: add the episode to `episodes.json` (number, slug, title, post id, date, seconds, status
    `scheduled`); set earlier entries whose date has passed to `published`. Commit the episode folder (never
    `build/`), `episodes.json` and `BACKLOG.md` to `geoworks-studio` and push.
13. **Final reply** (it goes to the owner's phone): one line, for example
    `Short 03 (Liquefaction) is scheduled for 19 Dec, 11:00.` plus the post's `plannerUrl`, so he can look before it
    goes out. If something failed: one or two short lines saying what failed and what he has to do.

## Daily figure

Besides the Short, the Page gets **one concept figure a day**. The owner's words (18 Dec 2026): a figure with a
description, from what he works on, no software, at random; then, when asked: concept figures only, from general
knowledge but related to his topics, posted automatically, every day.

**What a figure may contain.** A concept anyone can find in textbooks and standards, explained in one picture and
drawn from scratch. Never his results, data, sites, papers in progress, devices, partners or companies. Never any
software: no program named, shown or hinted at. Never a figure, layout or sentence copied from a book, paper or
website. Every number, formula, name and date on the figure or in the caption is confirmed by a web search in the
same run (a primary source, or two that agree); what cannot be confirmed is left out. Write the facts and where
they were checked as a comment at the top of `figure.js`.

**Format.** 1080 x 1350 (4:5), written at twice that size. A topic chip, a title of one or two lines with one
orange word or phrase, one main picture, and two to four cards with the few facts that matter: about 70 words on
the whole figure, body text 21 px or larger, nothing below 19 px. Orange = movement, load, the thing to notice;
blue = water or the measuring signal. `figures/27_insar/` and `figures/09_rain_to_failure/` are the references
(a picture with fact cards; a picture with numbered steps and a small chart). Use the helpers in `lib/fig.js`
(`text`, `lines`, `label`, `card`, `heading`) for every piece of text so the layout check sees it, give texts a
`maxWidth` inside cards, and mark drawings that text must stay off with `keep`.

**Steps** (run from `studio/`; only `bash setup.sh figures` is needed, not the voice models):

1. `getScheduledPosts` for brand `8620116`, from now to 3 days ahead, and read `figures.json`. A figure post is a
   post whose media is a `.png`. Decide which days need one: **today**, if it has none and the time drawn
   for today is still at least 45 minutes away; **tomorrow**, if it has none. Normally that is one figure
   (tomorrow's). Nothing needed: final reply "No action needed."
2. For each day needed: `python3 lib/pick.py YYYY-MM-DD` gives the topic and the time. Use exactly those.
3. Read the topic's entry in `FIGURES.md`, check its facts on the web, then write `figures/NN_slug/figure.js`
   (NN = the topic number) and `caption.txt`.
4. `node figure.js` inside the folder must print `LAYOUT OK`. Then open `build/preview.png` and look at it: text on
   top of drawings, arrows through labels, clipped shapes, a box where a symbol should be (the font lacks it: draw
   it or rephrase), empty areas, anything a reader would misread. Fix and repeat until it is clean. Check the
   picture against the facts once more: directions of arrows, which side is higher, units.
5. Caption (`caption.txt`): it describes the figure. A first line that asks the question the figure answers, two or
   three sentences on what it shows, "Reading the figure:" with three or four points, one closing line, three or
   four hashtags. Plain text, 120 to 220 words, no links, no emojis, nothing about the Page, no claims about the
   owner's work.
6. `bash lib/publish.sh figures/NN_slug/build/figure.png NN` prints the URL.
7. `createScheduledPost` as for a video (same `info` shape, brand `8620116`, LinkedIn and Instagram, `autoPublish` true), but
   without `videoCoverMilliseconds` and with `"instagramData": {"autoPublish": true, "type": "POST", "isAiGenerated": false}`, with `media` = that URL, `mediaAltText` = one sentence describing the picture, `text` = the caption, and
   the date and time from step 2. The result must show `PENDING` and a media URL on `static.metricool.com`.
8. Add the figure to `figures.json` (`id`, `slug`, `title`, `post`, `date`, `status` `scheduled`); set earlier
   entries whose time has passed to `published`. Commit the figure folder (never `build/`), `figures.json` and
   `FIGURES.md` to `geoworks-studio` and push.
9. Final reply, one line: the title, the date and the time of each figure scheduled.

If a step cannot be done properly, schedule nothing for that day and say so in the final reply: a missed day is
better than a wrong figure.

## Never

- Never publish immediately, never edit or delete posts that are already in Metricool, never schedule an episode
  or a figure twice or half-finished, never put a second Short on a day that already has one, nor a second figure
  on a day that already has one. One Short, one figure and, while they last, one 3D clip on the same day is the plan:
  three posts a day at three different times.
- Never touch Metricool brand `7830959` (the Instagram page `@english_dya`), `main`, or the `media-*` branches. Do not spend money.
- Never reuse a topic, and never copy figures, text or examples from a book, paper or website.

## Owner's notes

- 6 Dec 2026: the channel is English, about his own software and geotechnical teaching, with schematic Shorts.
- 17 Dec 2026: post such videos every day on the GeoWorks LinkedIn Page; the caption describes the video.
- 18 Dec 2026: also one concept figure a day with a description: concepts only, from general knowledge, related to
  his research themes, no software, posted automatically, random topic and time.
- 22 Dec 2026: sent a sample 3D site time-lapse and asked for clips of that kind, in English. The pilot ("Installing
  an inclinometer", `studio/site3d/`, see its README) was posted on his word the same day at 20:00, as a second video
  on a day that already had its Short. These clips are not Shorts (not in `episodes.json`, not from `BACKLOG.md`) and
  are made and scheduled only when he asks.
- 24 Dec 2026: ten narrated 3D cut-away lessons, made in a chat and approved by him, are scheduled one a day at 11:00 from
  26 Dec 2026 to 4 Jan 2027 (`studio/site3d/cutaways.json`).
- 25 Dec 2026: thirty more of the same kind (numbers 11 to 40), sent to him one by one, are scheduled on his word one a day at
  11:00 from 5 Jan to 3 Feb 2027 (same file).
- 25 Dec 2026, his correction when he was told that the daily Short would pause during those weeks: there were two posts a
  day before (Short and figure), the clips come on top, three a day in all. So a clip never counts as the Short of its day;
  on those days the Short goes out at 09:00.
- 25 Dec 2026, "make the rest too, everything ready up to 3 February": in one go, in a chat, all Shorts (10 to 49, 09:00) and all
  figures (27 Dec to 3 Feb, at the times `pick.py` had drawn) were made, checked, scheduled and recorded in `episodes.json` and
  `figures.json`.
- 25 Dec 2026 (evening), "make the three months after that, too, all posts": Shorts 50 to 138 (09:00), figures F55 to F137 and the
  3D clips 41 to 129 (11:00, `clips3d.json`) for 4 Feb to 3 May 2027, made in one go in the same chat. Until those run out, the two
  daily jobs find nothing to do, and that is right. From 4 May 2027 the daily rhythm goes on: one Short (11:00 again, once the 3D
  clips are over) and one figure.
- 26 Dec 2026, he connected the Instagram page `geo_workss` to the same Metricool brand: "post there in the same time". Every post
  goes to both pages now, in one Metricool post, with the same text: videos as Reels with Instagram's AI label (computer voice),
  figures as normal posts without it. Everything that was already scheduled got Instagram added the same day.
- 27 Dec 2026, he asked "what about stories for Instagram?", saw three samples and said: "Ok schedule two stories per a day. And
  prepare all of them and send to metricool". So from 28 Dec 2026 to 3 May 2027 the Instagram page has two quiz stories a day, 254 in
  all, each about 15 seconds (question, three answers, timer, right answer with the moving picture, voice): **12:30 about the Short of
  that day, 18:00 about the 3D clip of that day**. Made by `studio/clips3d/story.py` from `stories.txt`; list with post ids:
  `stories.json`; check: `studio/clips3d/plan/st.py`. A story goes out by itself only without stickers (no poll, link or mention), only
  on Instagram and without text: `"instagramData": {"autoPublish": true, "type": "STORY", "isAiGenerated": true}`. The daily jobs make no
  stories and never touch these posts; they end on 3 May 2027 with the 3D clips.
- Post ids: Metricool gives a post a new id whenever it is edited (here or in its app), only the `uuid` stays. If an id in
  `episodes.json`, `figures.json`, `clips3d.json` or `site3d/cutaways.json` can't be found, look at the date and time: `.png` = the
  figure, `.mp4` at 11:00 on a day up to 3 May 2027 = the 3D clip, the other `.mp4` = the Short.
- The profile grid of Instagram shows only the middle 3:4 of a Reel (y 240 to 1680 of 1920). Shorts fit (headline at y 290 to 440). 3D
  clips have their title higher up, so they get a cover of their own: `studio/clips3d/cover.py NN` makes it, `videoThumbnailUrl` takes it.
- Branches cannot be deleted from this environment (`git push --delete` does nothing), which is why uploads go to
  one branch that is overwritten. Two leftovers from the first day, `media-geoworks` and `geoworks-media-02`, can
  be deleted by the owner on GitHub at any time.
