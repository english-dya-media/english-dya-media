# Runbook: GeoWorks daily Shorts

**GeoWorks** is Salar Khaiiatali's brand for geotechnical engineering: his software and short lessons on soil
mechanics. This branch (`geoworks-studio`) holds the pipeline that makes one **schematic, narrated Short** a day and
schedules it on the **GeoWorks LinkedIn Page** through **Metricool** (brand id `8620116`, timezone Europe/Rome).
One scheduled job uses this file: **"GeoWorks: next Short"** (daily).

This branch has nothing to do with the Instagram page whose studio lives on `main`. Never touch `main`, the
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
- Posted daily at **11:00 Europe/Rome** (Metricool's best hour for the Page on 17 Dec 2026), LinkedIn only.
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
| `studio/lib/voice.py` | narration lines → clips + recognition check (`build/clips/`) |
| `studio/lib/timeline.py` | fits the animation to the clips (read its header: `cue`, `seg`, `until`) → `build/warp.json`, `build/narration_raw.wav` |
| `studio/lib/finish.py` | renders, mixes, verifies → `build/final.mp4`, `build/final_sheet.jpg`, prints `VERIFY OK` |
| `studio/lib/publish.sh` | uploads a video to the `geoworks-media` branch (overwritten each time) and prints its URL |
| `studio/episodes/NN_slug/` | `episode.js` (drawing), `narration.json` (lines + timeline), `caption.txt` |
| `episodes.json` | what has been made, its Metricool post id and date |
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
2. **Buffer check**: `getScheduledPosts` for brand `8620116`, from now to 10 days ahead. Count the LinkedIn posts
   still to go. **3 or more: stop** (final reply "No action needed."). Otherwise make one episode; make a second
   one in the same run only if fewer than 2 were waiting and there is time to do both well.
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
11. **Schedule** with `createScheduledPost`: brand `8620116`, providers `[{"network":"linkedin"}]`,
    `autoPublish` true, `media` = that URL, `text` = `caption.txt`, `linkedinData` `{"previewIncluded": true,
    "type": "post"}`, date = **11:00 Europe/Rome on the first day that has no GeoWorks post yet**, tomorrow at the
    earliest (never today, never two posts on one day). The `info` argument looks like this:
    `{"autoPublish": true, "descendants": [], "draft": false, "firstCommentText": "", "hasNotReadNotes": false,
    "media": ["<URL>"], "mediaAltText": [], "providers": [{"network": "linkedin"}], "publicationDate":
    {"dateTime": "2026-12-19T11:00:00", "timezone": "Europe/Rome"}, "shortener": false, "text": "<caption>",
    "linkedinData": {"previewIncluded": true, "type": "post"}}`, with `date` = the same moment with its offset
    (`2026-12-19T11:00:00+01:00`; +02:00 in summer time). The result must show status `PENDING` and a media URL on
    `static.metricool.com`.
12. **Record**: add the episode to `episodes.json` (number, slug, title, post id, date, seconds, status
    `scheduled`); set earlier entries whose date has passed to `published`. Commit the episode folder (never
    `build/`), `episodes.json` and `BACKLOG.md` to `geoworks-studio` and push.
13. **Final reply** (it goes to the owner's phone): one line, for example
    `Short 03 (Liquefaction) is scheduled for 19 Dec, 11:00.` plus the post's `plannerUrl`, so he can look before it
    goes out. If something failed: one or two short lines saying what failed and what he has to do.

## Never

- Never publish immediately, never edit or delete posts that are already in Metricool, never schedule an episode
  twice or a half-finished one, never post on a day that already has a GeoWorks post.
- Never touch the Instagram brand (`7830959`), `main`, or the `media-*` branches. Do not spend money.
- Never reuse a topic, and never copy figures, text or examples from a book, paper or website.

## Owner's notes

- 6 Dec 2026: the channel is English, about his own software and geotechnical teaching, with schematic Shorts.
- 17 Dec 2026: post such videos every day on the GeoWorks LinkedIn Page; the caption describes the video.
- Branches cannot be deleted from this environment (`git push --delete` does nothing), which is why uploads go to
  one branch that is overwritten. Two leftovers from the first day, `media-geoworks` and `geoworks-media-02`, can
  be deleted by the owner on GitHub at any time.
