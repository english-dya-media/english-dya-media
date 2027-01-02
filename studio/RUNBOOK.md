# Runbook: @english_dya

**@english_dya** is an Instagram page teaching English words and pronunciation to Persian speakers in Iran, owned by Salar.
Everything is posted automatically by **Metricool** (brand id `7830959`, timezone Europe/Rome). This folder (`studio/`)
holds the whole pipeline. The owner's goal: **+5,000 followers every month**. The page was losing followers when we
started, so every week is built from what the numbers say (`growth/`).

Two scheduled jobs use this file: the **weekly run** (Thursdays, makes and schedules new content when the calendar runs
low) and the **daily check** (every day, monitors, logs, keeps the 3-a-day rule and draws the coming days). Each has its own
section below.

## 3 clips a day, drawn at random (owner's rule, 29 Dec 2026)

The page was putting out 4 to 7 videos a day. Salar asked for **at most 3 a day, picked at random from every clip there is,
the ones already made and the ones still to come**. This rule comes before everything else in this file.

- A clip is any video post on the page: daily reel, trial reel, quote reel, story-series part, game reel, anything made in
  another chat. Stories are images: they are not clips and are not counted.
- Metricool is the calendar, `mix.py` draws it (read its first lines). On 29 Dec the 245 clips that were waiting were drawn
  over 30 Dec 2026 – 21 Mar 2027, 3 a day (2 on the last day). New clips never get a day by hand: `mix.py place` gives them
  one (`--spread DAYS` mixes a few special clips, like reels for a new game, among the coming days).
- **Never in the order they were made.** Salar, 30 Dec 2026: "say there are 200 reels: post any 3 of them a day, at random, not
  by the date they were made". On 29 Dec only the surplus had been drawn, to the end of the calendar; the clips that kept their
  day still stood in the order they were made, up to 19 Feb. So `mix.py draw` now goes through the days one after another: every
  lesson clip (daily, trial, quote reel) on a day changes places with a random clip of its kind out of all that are waiting from
  that day on. `growth/drawn.json` holds the last day that is done: 31 Dec – 13 Jan on 30 Dec, then the daily check goes on
  (its step 3). What stands after that day is only the pool; its order means nothing, and new clips simply join it.
- Not drawn: a story series runs in order, **one part a day at 18:00 Tehran**, because its captions promise the next part
  («فردا ساعت ۶ عصر»); clips tied to a date (New Year, Valentine, Sepandarmazgan, Nowruz, exam season …) stay on it. They
  count in the 3.
- **Game reels also go to the games' own page** (Salar, 30 Dec 2026): @playenglishh, Metricool brand `9456960` ("PlayEnglish",
  Instagram only, no YouTube). Every reel for one of his games (its caption has a 🎮) that goes out on @english_dya goes out there
  at the same moment, with the same video and caption. Nothing else is posted there, and its posts don't count in the 3.
  `python3 mix.py mirror <files> --games <files of brand 9456960>` prints what is missing or has moved; run it whenever a game
  reel was added, moved or taken off, and in the daily check (its step 4). All waiting game reels were put there on 30 Dec.
- A daily reel owns two stories of the day after it (recall 10:00, mcq 17:00, «از ریلز دیروز»): when the reel moves, they
  move with it. `mix.py` does that.
- Because days are drawn, no caption or video may promise "every night", "every day" or "tomorrow" (only the running series
  does).
- **Reading the calendar**: `getScheduledPosts` (brandId 7830959, timezone Europe/Rome, `extendedRange` false,
  `_save_result_to_file` true) from today 00:00 to the last scheduled day, at most 7 days a call, then
  `python3 mix.py show <the saved files>`.
- **Moving a post**: `updateScheduledPost` replaces the whole post, so it needs all of its content. Send the `id`, `uuid` and
  `info` that `mix.py` prints, character by character (the \uXXXX parts are invisible characters: keep them), then read the
  calendar again and run `python3 mix.py verify <plan> <fresh files>`: it must print OK.

### «بذار تو لیست قرعه‌کشی»: put a clip in the draw list

Salar, 29 Dec 2026: the stories run on until they are finished, and for any other clip we make he will say «بذار تو لیست
قرعه‌کشی» ("put it in the draw list"). So a clip made with him in a chat is shown to him first; it is not uploaded or
scheduled before he says so. (The weekly run's own lessons go into the draw without asking.) When he says it, from any chat:

1. Upload the finished mp4 (1080×1920, H.264 + AAC, under 3 minutes) to its own new branch `media-<name>`, as in step 9 of
   the weekly run, and check that its raw URL answers 200.
2. Write `build/clips.json`, one item per clip. No date: `mix.py` fills it in. `isAiGenerated` / `isAiGeneratedContent` are
   true when the pictures or the voices are AI. No "tomorrow", "every night" or "today" in the caption.
   ```
   [{"label": "<short name>", "info": {"autoPublish": true, "draft": false, "media": ["<raw URL>"],
     "providers": [{"network": "instagram"}, {"network": "youtube"}],
     "text": "<Persian caption, share or save line, follow line, 5 hashtags>", "videoCoverMilliseconds": 500,
     "instagramData": {"type": "REEL", "isAiGenerated": true, "showReelOnFeed": true},
     "youtubeData": {"title": "<hook> | <English words> #shorts", "type": "short", "privacy": "public", "tags": ["english", "…"],
                     "category": "EDUCATION", "madeForKids": false, "isAiGeneratedContent": true}}}]
   ```
3. Read the calendar (above) and draw: `python3 mix.py place build/clips.json <files> --spread 30 --out build/m.json`. Each
   clip gets a random day in the next 30 days (more than 15 clips: 2 days per clip); the clip that makes room for it goes to
   the end of the calendar. A clip that belongs to a date is not drawn: give it its day by hand, inside the 3.
4. Make the `move` calls, then the `create` calls, read the calendar again and run `mix.py verify`.
5. A reel for a game: put it on @playenglishh too. Read that brand's calendar (from a week ago), run
   `python3 mix.py mirror <fresh files> --games <its files> --out build/mirror.json`, make its calls with blogId `9456960`,
   verify them with that brand's fresh files.
6. Tell him in one line which day(s) it got.

## The format (keep it)

- A content week is 7 numbered days. Up to 29 Dec 2026 day N went out on 3 Nov 2026 + (N−1) days; since then the numbers are
  only names and `mix.py` draws the date of each clip.
- The time of day of each kind on the days it is drawn, all **Tehran time** (plan.py and mix.py convert them):
  - 10:00 story 1, **recall**: a word from yesterday's reel, followers reply with its meaning
  - 13:00 story 2, **quiz**: "which letter is silent?" for a new word (not used before)
  - 15:00 **trial reel a**, *vocab*: 4 basic phrases → a stronger word (very tired → exhausted), with the Persian meaning
  - 17:00 story 3, **mcq**: another word from yesterday's reel, 3 meanings to pick from
  - 19:00 **trial reel b**, *mistakes*: 3 sentences Persian speakers get wrong (I am agree → I agree) + a one-line why
  - 18:00 **cartoon story series**, one part a day while a series runs (two a day, 18:00 and 20:00, until 29 Dec 2026), one
    series after another (owner's request, 14 Nov 2026; order in `cartoon/queue.json`): Babak Khorramdin (8 parts),
    Zahhak & Fereydun (10), Arash the Archer (3), Leyli & Majnun (8), Khosrow & Shirin (10), Hasan Kachal (4),
    Mah Pishani (5), each part under 3 minutes; the last part goes out on 16 Jan 2027. Made and scheduled by their own job
    ("Story series: next part", see `cartoon/README.md`). Before them came the 40 parts of **Rostam & Sohrab**
    (`rostam/README.md`, finished in Dec 2026).
  - 19:00 to 22:00 **game reels**: reels for Salar's own games («فرار از دست مسعود», «کلمات انگلیسی با پس‌گردنی», «شهر خانوما»,
    «مامان انگلیسی شده», «عمو زنجیرباف», «هوهو چی‌چی», «دالی موشه», «گل کوچیک», «پانتومیم انگلیسی»), made in their own chats,
    media branches `media-masoud-*`, `media-pasgardani`, `media-shahr-khanuma`, `media-maman`, `media-zanjir`, `media-hoohoo`,
    `media-dali`, `media-gol` and `media-panto`.
  - 21:00 **reel**: 4 words on one pronunciation theme (hook banner, 4 words, "which one did you say wrong?")
  - 22:00 story 4, **ask**: invite replies (a word they find hard)
  - 23:00 **quote reel**: a short English quote on a generated night/sunset landscape, then its Persian meaning, over
    calm music (`quote_render.py`, ~6–8 s). Owner's choice: **music only, no voice, no word meanings and no "follow"
    line in the video** (so people re-share it to their stories); the key words, their meanings and the follow line
    («جمله‌های انگلیسی با معنی 🤍 فالو کن», added by `write_quote`) go in the caption. Made to be sent to friends; the late-night slot is
    when quote pages get shared most. Not AI-labelled (no synthetic voice).
- **Trial reels** are Instagram "Trial Reels": shown only to non-followers at first. They are how new people find the page,
  so they must be useful enough to share or save. Rendered by `trial_render.py` (~17–20 s).
- The daily reel uses layout **v2** (from day 12): no text-only intro, the first word is on screen and spoken from frame 0,
  the hook rides as a banner on top, 19.6 s long. Don't bring back the old 2.4 s hook scene: viewers left during it.
- **YouTube** (from 14 Nov 2026, owner's request): every video (daily reel, trial reels, quote reel, Rostam & Sohrab
  parts, cartoon series parts) also goes to the page's YouTube channel as a Short, in the **same Metricool post**
  (providers instagram + youtube). `plan.py`, `rostam/plan_parts.py` and `cartoon/plan_parts.py` add it, with a title,
  tags and settings from `youtube.py`.
  Stories are images and stay Instagram-only. The posts made before 14 Nov were put on YouTube separately
  (YouTube-only posts, spread over 14–20 Nov; `growth/yt_backlog.json` maps their Metricool ids to tags).
  **Playlists** run by themselves: the Apps Script project «english_dya YouTube playlists» (in the channel's Google
  account; its code is copied in `youtube_playlists.gs`) puts every new public Short into a playlist once an hour, by
  its tags: pronunciation (no matching tag), mistakes & vocab (`english mistakes`), quotes (`english quotes`), Rostam &
  Sohrab (`rostam and sohrab`), and one playlist per cartoon series (its own tag, e.g. `babak khorramdin`; made when
  the series' first part is out). Keep those tags in `youtube.py` / `cartoon/<series>/parts.json`. A new kind of video
  or series needs a row in the script, which only the owner's browser can change: ask for it in the final reply.
- Captions are **Persian only**, informal spoken style (می‌گن، نمیشه، خونده نمیشه), with hashtags (added automatically).
- Reels and trial reels carry Instagram's AI label (the voice is synthetic); quote reels don't. `plan.py` sets this.
- The 7-part story series (`make_story.py`, `story_render.py`) is **paused by the owner**. Don't make or post episodes.

## Weekly run

Work in `studio/`. Run each step, read its output, fix problems before moving on.

1. **Setup**: `bash setup.sh` (installs packages, voice model ~340 MB, fonts, emoji).

2. **Is anything needed?** Read the whole calendar and run `python3 mix.py show <files>` (see "3 clips a day" above). If
   `days_full_from_tomorrow` is 14 or more there is nothing to make: stop (final reply: "No action needed."). With what was
   waiting on 29 Dec 2026 that is so until about 7 March 2027.
   Only when it is less than 14, make **one** content week: days N+1 … N+7, where N is the last `content/dayNN.json` (109 at
   the time of writing). Which day a clip goes out is drawn in step 10, so nothing in it may depend on its date. If a feast
   falls in the coming weeks (Nowruz is 21 March), make its clips on purpose and give them their date by hand, inside the 3.
   If those day files exist but their posts are not in Metricool (a rerun), skip to step 6 and check Metricool for existing
   posts before scheduling anything.

3. **Read the numbers**: `python3 growth/update.py` and `growth/learnings.md`. Let them steer the week: more themes like
   the best reels, none like the worst; if one trial format has clearly beaten the other for a week (about 2× the views),
   use that format for most of the week's trial reels.

4. **Write the week**: 7 daily reels, 7 quote reels, 7 trial reels (21 clips: a week at 3 a day) and 28 stories. Copy
   `weeks/week02.py` to `weeks/weekWW.py` and replace the 7 `write_day(...)` calls; then add **one trial reel a day** (see
   `weeks/week02_trials.py` for the shape), the two formats in turn: `write_trial(N, "vocab", [...4 items], (line1, line2), suffix="a")`
   on one day, `write_trial(N, "mistakes", [...3 items], (line1, line2), suffix="b")` on the next.
   - Daily reels: one pronunciation theme per day, 4 words each, everyday words a learner meets (≤ 12 letters).
     Themes that work: sounds Iranians replace (th, w/v), silent letters (b, k, w, l, h, g, t, p, n), stress shifts,
     -ed endings, odd vowels (women, busy), extra syllables (comfortable). Avoid long academic words (they flopped).
     Don't repeat a theme from the last 3 weeks unless with all-new words.
   - Never reuse a word: `python3 -c "from daygen import used_words; print(sorted(used_words()))"`.
   - `wrong` is the typical Persian-speaker mistake, `right` the US pronunciation in Persian letters (light diacritics:
     ِ َ ُ), `ipa` US IPA, `fa` a short meaning. Use the ZWNJ (`{ZW}`) in می‌، ها، ی (e.g. `f"می{ZW}گن"`).
   - `mark` = indices of the letters to highlight. `SIL("b")` strikes a silent letter; `GLOW(tip, letters)` highlights
     stress/vowels/endings.
   - Stories: recall and mcq must use words from the **previous day's** reel (the checker enforces this; for the
     first day of the week that is last Friday's reel). Vary the mcq answer position. The quiz word must be new: either
     one silent letter (`QZ`) or "which letter makes this sound" (`QZV`: s = «ز», ph = «ف», g = «ج»). Vary the ask
     story text (see past weeks). Since week 4, week files use the compact helpers in daygen.py (`W`, `H`, `REC`,
     `MC`, `QZ`, `QZV`, `AQ`; see `weeks/week04.py`): reels, trial reels and quotes of a week in one file.
   - Trial *mistakes*: real errors that come from translating Persian word by word (I am agree, I have 25 years old,
     He said me, Open the light, My mother is teacher, I'm boring/bored, more better, How it is?, I didn't went…),
     correct natural English, sentences ≤ 22 characters, `note` ≤ 36 characters of Persian explaining why.
   - Trial *vocab*: very X → one strong word (exhausted, starving, terrified, freezing, gorgeous…), or a basic phrase →
     what natives say (I don't know → I have no idea). `note` = «یعنی «…» with the Persian meaning.
   - Trial captions: line 1 a hook, line 2 a share or save prompt (برای دوستت بفرست، سیو کن). Never reuse a `right`
     (`write_trial` refuses). Every `emoji` must be a Fluent emoji (step 5).
   - Quote reels (see `weeks/week02_quotes.py`): for each day `write_quote(N, en, fa, [(word, meaning)], share_line,
     topic=..., author=None, palette=None, figure=False, sea=False)`. The word meanings appear only in the caption.
     **A different topic every day** (owner's request): pick from `QUOTE_TOPICS` in daygen.py (peace of mind, trying
     again, self-belief, patience, hard work, friendship, love, family, time, kindness, hope, change, happiness, rest,
     courage, gratitude, being alone, dreams, people, letting go, success, mistakes, the future, honesty); a topic
     may come back only after 6 days (`write_quote` refuses otherwise). Match the share line to the topic
     (برای دوستت بفرست، برای مامانت بفرست، سیو کن…). A short line (≤ 110 characters) in simple English that
     people would send to a friend: calm, hopeful, about life, effort, people, peace of mind. The Persian is a natural,
     warm translation (spoken style is fine), not word for word. 1–2 key words a learner should know, with meanings.
     Use your own lines, common sayings or proverbs, or well-attested lines of long-dead authors (Seneca, Marcus
     Aurelius, Emerson, Thoreau…). Never song lyrics, film lines or lines from modern books; nothing political or
     religious; add `author` only when the attribution is certain (proverbs: "Japanese proverb" etc.).
     The palette rotates by itself; set `figure=True` (a small person on the hill) or `sea=True` on some days for variety.
   - Run `python3 weeks/weekWW.py`. It refuses bad input (lengths, marks, story rules, reused items); fix and rerun.

5. **Images**: `python3 fetch_emoji.py`. If a key is not found, pick another Fluent emoji
   (folder names: github.com/microsoft/fluentui-emoji/tree/main/assets). Avoid black/dark emoji (e.g. speaking_head):
   they vanish on the dark background.

6. **Voice**: `python3 tts.py content/dayNN.json` for each day. Compare the printed phonemes with the IPA.
   If a word is wrong, add `ph="<kokoro phonemes>"` to that word (see vegetable in day02) and rerun.

7. **Preview**: `python3 render.py content/dayNN.json --fit-check` for every day. It lists any line wider than the
   safe area (the renderer shrinks those automatically, but a listed line is better shortened in the week file).
   Then `python3 render.py content/dayNN.json --preview` for the 2 days with the longest words/hooks, and
   `python3 trial_render.py content/trialNNx.json --preview` for one vocab and one mistakes file, and
   `python3 quote_render.py content/quoteNN.json --preview` for the longest quote; look at
   `build/<tag>/prev*.jpg`. Fix anything that overlaps, then rerun the week file.
   (`render.py … --stories` re-renders only a day's 4 story images.)

8. **Render** (run in the background, a few at a time):
   - `python3 render.py content/dayNN.json` for all 7 days (≈60 s each) → `out/dayNN_reel.mp4` (~19.6 s) + 4 stories.
   - `python3 trial_render.py content/trialNNa.json` / `…b.json` for all 7 → `out/trialNNa.mp4` etc. (~45 s each).
   - `python3 quote_render.py content/quoteNN.json` for all 7 → `out/quoteNN.mp4` (~30 s each).
   Check each video is 1080×1920 with audio, and look at one frame of each kind.

9. **Upload media** to a new branch `media-<first date>` that holds only that week's files. Build it in a fresh,
   empty folder outside the clone (so it carries no history) and push in steps to keep each push small:
   ```
   B=media-2026-11-14                      # first date of the week
   mkdir <empty folder> && cd <empty folder> && git init -q && git checkout -q -b $B
   git config user.name english-dya-media && git config user.email english-dya-media@users.noreply.github.com
   git remote add origin https://github.com/english-dya-media/english-dya-media
   mkdir media && cp <clone>/studio/out/day{12..18}_reel.mp4 <clone>/studio/out/day{12..18}_story*.jpg <clone>/studio/out/trial1[2-8]*.mp4 <clone>/studio/out/quote1[2-8].mp4 media/
   git add media/*story* && git commit -qm "Stories" && git push -q origin $B
   git add media/quote*.mp4 && git commit -qm "Quote reels" && git push -q origin $B
   git add media/day*_reel.mp4 && git commit -qm "Reels" && git push -q origin $B
   git add media/trial*a.mp4 && git commit -qm "Trial reels a" && git push -q origin $B
   git add media && git commit -qm "Trial reels b" && git push -q origin $B
   ```
   Check one URL of each kind returns 200: `https://raw.githubusercontent.com/english-dya-media/english-dya-media/<branch>/media/<file>`.

10. **Schedule**: `python3 plan.py https://raw.githubusercontent.com/english-dya-media/english-dya-media/<branch>/media N+1 N+7 > build/plan.json`
    builds the posts; `python3 mix.py place build/plan.json <the saved calendar files> --out build/mixed.json` gives every
    clip a random free place (never more than 3 a day) and puts the stories where they belong. Read its `notes`. If posts of
    these days are already in the calendar, don't duplicate them.
    Make the `move` calls first if there are any (`updateScheduledPost`: blogId, id, uuid, info), then call
    `createScheduledPost` once per `create` item with `blogId: "7830959"`, `date: item.date`, `info: item.info` (49 posts: 7
    reels, 7 quote reels, 7 trial reels, 28 stories; the 21 videos carry Instagram and YouTube).
    Finally read the calendar again: `python3 mix.py verify build/mixed.json <fresh files>` must print OK; expect all of them
    PENDING (both networks on video posts), media copied to static.metricool.com, trial reels with type TRIAL_REEL.

11. **Save**: commit `content/` and `weeks/` to `main` (`git fetch origin main` and rebase first; the daily check also
    pushes to main) and push.

12. **Clean up**: delete a week's media branch only when all of its clips are published (`mix.py tag` shows what is still
    waiting; a clip can now wait for weeks): `git push origin --delete media-YYYY-MM-DD`. Leave `media-rostam-*`,
    `media-masoud-*`, `media-pasgardani`, `media-shahr-khanuma`, `media-maman`, `media-zanjir`, `media-hoohoo`, `media-dali`,
    `media-gol`, `media-panto` and the cartoon series' `media-<series>-p*` branches (babak, zahhak, arash, leyli, khosrow,
    hasan, mahpishani) alone.

13. **Final reply** (goes to Salar's phone; English): He wants no reports or analysis of Instagram or YouTube unless he asks. If nothing failed and nothing needs him, reply only "No action needed." Otherwise one or two short lines: what failed and what he has to do.

## Daily check

No new content: monitoring, plus the 3-a-day rule. Work in `studio/` (no setup needed). "Now" is the Rome time when you run.

1. **Did yesterday's posts go out?** `getScheduledPosts` from yesterday 00:00 to now (Rome, `extendedRange` false), for
   @english_dya (brand `7830959`) and for the games' page @playenglishh (brand `9456960`; what failed there is scheduled again there).
   Leave out drafts (`draft: true`): they are clips Salar took off the list (Metricool's tools can't delete a post, so it
   becomes a draft). A draft stays PENDING for ever: never schedule it again and never switch it back.
   Every post whose time has passed should be PUBLISHED. For a post in ERROR (or still PENDING over an hour after its
   time): schedule it again once with `createScheduledPost` — same media (its static.metricool.com URL), text and
   instagramData type, `autoPublish` true, at least 20 minutes from now and not within 30 minutes of another post. A clip
   goes on today only if today has fewer than 3 others, else on the first day with room (step 2 shows it).
   Never touch posts that are PUBLISHED, nor waiting ones except as steps 2 to 4 say. Don't repost something already re-posted the day before.
   Video posts carry two networks: if only one failed, re-schedule that network alone (a YouTube-only copy with the
   same `youtubeData`, or an Instagram-only copy) so the other is never posted twice. If YouTube refused because of
   its daily upload limit, put the copy on the next day at a free time (not within 30 minutes of another video).

2. **Keep 3 clips a day.** Read the calendar from today to 14 days ahead (two calls) and run `python3 mix.py show <files>`.
   `days_over_3` empty: go on. If a day has more than 3 (a clip added in some chat, a post scheduled again), read the rest of
   the calendar up to its last day too, run `python3 mix.py check <all files> --out build/mix.json` and make exactly its `move`
   calls with `updateScheduledPost`; then `verify` (see "3 clips a day" above). Anything it leaves under `note:` goes in your
   final reply.

3. **Draw the coming days.** Look at `growth/drawn.json`: if `until` is 7 or more days from today, go on. If not, read the whole
   calendar up to its last day (after step 2's moves, if there were any) and run
   `python3 mix.py draw <all files> --out build/draw.json`: up to 4 more days. Make exactly its `move` calls with
   `updateScheduledPost`, a daily reel and its two stories together, then read the calendar again and run
   `python3 mix.py verify build/draw.json <fresh files>`. It must print OK; it then moves the date in `growth/drawn.json` itself.

4. **Keep the games' page in step.** Read brand `9456960` from 7 days ago to 14 days ahead (one call) and run
   `python3 mix.py mirror <the two files of step 2> --games <that file> --out build/mirror.json` (after moves in step 2 or 3:
   with fresh files). "nothing to do": go on. If a `note:` names a reel that has not gone out on @english_dya yet, read the rest of
   both calendars and run it again. Make exactly its `move` and `create` calls, all with blogId `9456960`, then
   `python3 mix.py verify build/mirror.json <fresh files of 9456960>`.
   Steps 2, 3 and 4 are the only changes you may make to posts that are waiting.

5. **Pull the numbers** with `getAnalyticsDataByMetrics` (brand 7830959):
   - followers, from 8 days ago to today: `IGEV01` followers, `IGEV43` gained, `IGEV44` lost, `IGEV06` reach.
     Each row is `[followers, gained, lost, reach, "YYYYMMDD"]`; the latest days are often null (not in yet).
   - reels, from 15 days ago to today: `IGRE02` published (UTC yyyyMMddHHmmss), `IGRE06` url, `IGRE11` reach,
     `IGRE23` views, `IGRE10` likes, `IGRE07` comments, `IGRE12` saves, `IGRE21` shares, `IGRE24` avg watch (s),
     `IGRE28` view rate (%, viewers past 3 s).
   - Tag each reel by matching its url with `publicUrl` of the published posts: `getScheduledPosts` over the same 15 days,
     saved to files, then `python3 mix.py tag <files>` prints each post's urls with its tag and kind (`dayNN` + `reel`,
     `trialNN…` + `trial`, `quoteNN` + `quote`, `<series>NN` such as `khosrow05` + `series`; it matches titles and captions,
     because the time of day no longer says what a clip is). `tag` null: a game reel or one-off clip, kind `promo` with a
     short tag of your own (`masoud03`, `pasgardani01`, `shahr01`, `presenter` …; the caption says which). Rostam & Sohrab parts
     (caption «🎬 قسمت … از داستان رستم و سهراب»): `rostamNN` + kind `series`.
   - YouTube channel, from 8 days ago to today: `YTEV01` subscribers, `YTEV02` views, `YTEV05` gained, `YTEV06` lost
     (rows `[subscribers, views, gained, lost, "YYYYMMDD"]`). YouTube's numbers come in 2–3 days late: the newest days
     often have subscribers only.
   - YouTube Shorts published in the last 15 days: `YTVP02` published (yyyyMMddHHmmss, UTC), `YTVP05` url
     (`watch?v=<id>`), `YTVP06` views, `YTVP09` likes, `YTVP11` comments, `YTVP12` shares, `YTVP08` average view
     duration (s), `YTVP07` watch minutes. Rows can be missing or null for 2–3 days; log what is there. Tag each Short
     like its Instagram twin: find the post whose YouTube `publicUrl` (`/shorts/<id>`) has the same id; a post with
     both networks gets its Instagram reel's tag and kind; a YouTube-only post (14–20 Nov) gets them from
     `growth/yt_backlog.json` by the post's Metricool id.
   - Write them to `build/today.json` in the format at the top of `growth/update.py` (`days`, `reels`, `yt_days`,
     `yt_shorts`) and run `python3 growth/update.py build/today.json`. Its report has the month-to-date gain against
     the 5,000 goal, then YouTube: subscribers, views a day and every Short next to the same video's Instagram views.

6. **Learn**: update `growth/learnings.md` (keep it under ~50 lines, keep its sections): the best and worst reels of the
   last 14 days with theme/format and numbers, how trial reels compare with daily reels, how each kind does on YouTube
   compared with Instagram and the subscriber trend, and 1–3 concrete instructions for the next weekly run. Only claim
   what the numbers show. Add a line to "Changes made" only if something changed.

7. **Save**: commit `growth/` to `main` (`git pull --rebase origin main` first) and push.

8. **Final reply** (goes to Salar's phone; English): no numbers — he wants no reports or analysis of Instagram or YouTube unless he asks. If nothing failed and nothing needs him, reply only "No action needed." Otherwise one or two short lines: what failed and what he has to do.
   A post that failed and was re-scheduled needs nothing from him. The numbers stay in `growth/` for the weekly run
   and for when he asks.

## Rules

- Never more than 3 clips a day, and never in the order they were made (see "3 clips a day" above).
- A post with `draft: true` is a clip Salar removed (first one: «فرستادمش نون بخره», 19 Jan 2027). It must never go out.
- Never publish immediately, edit or delete existing Metricool posts, or change account settings. Three exceptions: the daily
  check re-schedules a post that failed, as a new post; `mix.py` may move clips (and their stories) that are still waiting to
  another day, with nothing else about them changed; and `mix.py mirror` keeps the game reels on @playenglishh in step.
- If something fails halfway (e.g. scheduling stops at post 20), stop, don't retry blindly, and report exactly which
  posts were created so nothing is duplicated.
- Keep the visual style and file formats; the owner approved them.
- Don't spend money (no boosts or ads) unless Salar asks for it.
