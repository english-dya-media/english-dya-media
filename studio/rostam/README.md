# Rostam & Sohrab: a shadow-play series for @english_dya

Ferdowsi's story of Rostam and Sohrab told in **40 animated parts of under 3 minutes**, **two parts a day at
18:00 and 20:00 Tehran**, posted as Instagram Reels and YouTube Shorts (same Metricool post; `plan_parts.py` adds YouTube) through
Metricool (brand `7830959`). The owner (Salar) chose
every part of this format; keep it. Under 3 minutes because Instagram does not recommend longer reels to people
who don't follow the page, and new followers are the page's goal.

## The format (keep it)

- Vertical 1080×1920, 30 fps, **≤ 2:50 including the end card** (never 3:00 or more).
- **Shadow-play animation**: black puppet silhouettes with a warm rim light, over coloured skies and lit interiors,
  drawn in code (`anim.py`, `puppets.py`, `sets.py`). No images from outside.
- Every frame carries the header **«قسمت N از داستان رستم و سهراب»** at the top (render.py draws it when the
  script has `"part"`), the page name small and moving (watermark), English dialogue with an English voice per
  character (`cast.json`, Kokoro via sherpa-onnx), and subtitles in English with Persian under them.
- Like a film: characters talk to each other; the narrator only links scenes and jumps in time.
- 1–3 real couplets of Ferdowsi per part, shown as a gold verse card while the narrator gives the meaning in English.
  **Only verses checked on Ganjoor** (https://ganjoor.net/ferdousi/shahname/sohrab/ and its sh1…sh29 pages); never
  invent or "fix" a verse. If you can't verify one, use none.
- Each part: a short hook (3–8 s, something dramatic from this part), then the TITLE card (4 s: "PART N · TITLE"),
  the story, and the END card (6 s: "NEXT PART · next title", «برای دیدن بقیه فالو کن», + FOLLOW). Every part
  must make sense to someone who sees only that part, and end on a question or a turn.
- Captions (Persian, informal spoken style), built by `plan_parts.py` from `parts.json`: title line, 2 short lines
  about what happens (end on a hook, don't spoil the ending), 5–6 English words from the part with an emoji, US
  pronunciation in Persian letters and the meaning (story words a learner can use: hero, fate, saddle, guest…; no
  names), the source line, when the next part comes («امشب ساعت ۸» after an 18:00 part, «فردا ساعت ۶ عصر» after a
  20:00 part) + follow line, 5 hashtags. AI label on (synthetic voices).

## Files

| file | what it is |
|---|---|
| `anim.py` | engine: pen passes (mask → glow, rim, fill), `Cam` push-ins/parallax, `Talk` (jaw from loudness), `figures()`, anchors + `rope()`, `SHIFTS`, and episode 1's cold-open world |
| `puppets.py` | `person()` (LOOKS: rostam, rostam_bare, rostam_robe, young_rostam, sohrab, young_sohrab, tahmineh, maid, king, kavus, afrasiab, gordafarid, warrior_ir, warrior_tu, rider, guard, noble, herdsman, mobed, poet, musician, div, boy, wrestler; modes stand/walk/sit/kneel/lie/ride; props mace, oxmace, spear, staff, lamp, candle, torch, cup, lasso, pen, saddle, quiver, sword, club, bow; a prop in the rear hand: `rprop`) and `horse()` (stand/walk/gallop/rear/graze, rider, rider_scale for a child, saddle; `sink` = knees buckling, `lie` = down on its belly with the legs folded; kind "onager") |
| `sets.py` | skies, sun/moon/stars, ridges, clouds, storm, trees, reeds, water, tents, city skyline, fire, rain, birds, dust, arches, lattice, lamps |
| `ep01_scenes.py` | every shot of parts 1–2: **read it before writing a new part** (how scenes, timing and layout are done) |
| `p05_scenes.py` | parts 5–6 (`p06_scenes.py` only registers part 6) and sets to reuse: Rostam's bedchamber `room()` with an opening `door()`, `in_bed()` (sit up / lie back under a blanket), `corridor()`, `city_night()`, `moon_window()`, `king_room()`, `shadow_layer()` (stories cast on a lit curtain), `ghost_layer()` (a vision in the sky), `eagle()` |
| `p07_scenes.py` | parts 7–8 (`p08_scenes.py` registers part 8) and helpers to reuse: `LN(part, sid, k)` (line times read from the timeline, so the action follows the voices), `dissolve()` (a cross-fade inside one shot), `gem()` (Rostam's jewel, glowing over the silhouettes), `baby()`, `seated()` (a person sitting on the floor), `dawn_window()`, `months_window()` (moon phases, leaves, snow, blossom), `Coins`, `lamp_row()`, `courtyard()`, `cypress()`, `birth_room()` |
| `p09_scenes.py` | parts 9–10 (`p10_scenes.py` registers part 10) and helpers to reuse: `meydan()` (the training field of Samangan, morning → sunset, hazy city so silhouettes read), `night_two()` (mother and son standing at the moon window), `seated_two()` (sitting by the candle; `shadows(c)` draws stories on the curtain; `lid` opens a `chest()`), `rostam_shadow()`, `ancestor()` (Nariman, Sam, Zal, Rostam as shadows), `west_window()` (mountains under the moon + a vision of riders), `cradle()`, `bow_string()` + `arrow()` + `target()`, `ruby()`, `scroll()` (a letter) |
| `p11_scenes.py` | parts 11–12 (`p12_scenes.py` registers part 12) and helpers to reuse: `dawn_two()` (two people at the window, night to sunrise), `throne()` / `sit_throne()` (a king sitting cross-legged on a throne on a dais), `crown_shape()`, `curtain()` (the lit shadow-story curtain, full frame), `collapse()` + `croup()` (a horse giving way under a hand: knees buckle, the hand lets go, it lies down), `pasture()` (the high mountain pasture at dawn), `camp()` (tents on the plain), `kettle_drum()` / `drummer()` / `drum_rings()`, `army_band()` (rows of riders and foot soldiers with spears and banners, drawn once and tinted; `raised=True` for the cheer), `dark_hall()` + `brazier()` (Afrasiab's palace at night, red fire); `meydan(..., behind=)` (p09) draws far hills behind the city |
| `p13_scenes.py` | parts 13–14 (`p14_scenes.py` registers part 14) and helpers to reuse: looks `HOOMAN` / `BARMAN`, `cuts()` (shot / reverse shot with short dissolves at line times), Afrasiab's hall in close-ups: `afr_close()` (the king on his throne, `vision=` draws in the smoke over the brazier), `hb_two()` (Hooman and Barman facing him), `trio()` (the three leaning in by the fire), `hall_wide()`; `held()` (a person lifted by the belt at a hand anchor), `turan_bank()` (the river and the city of Turan at dusk), `battle_plain()` (red sunset, bright dusty ground so a fallen body reads), `treasury()`, `scribe_wall()` (a scribe on a dais by a candle; the speaker's shadow swells on the curtain), `camp_far_host()` (camp with a far army behind the tents), `dawn_march()`, `pack_horse()`, `white_fortress()` |
| `p15_scenes.py` | parts 15–16 (`p16_scenes.py` holds part 16's own shots and imports these sets) and helpers to reuse: looks `HOJIR`, `GAZH` (old Gazhdaham: turban, long beard, cape, staff), `GORD` (Gordafarid in a dress and veil, before her armour); `sky_day()` (dawn → morning), `fort()` (the White Fortress, sunlit, gate doors that open), `fortress_far()` (on its hill by day, the road to the gate; `near=` draws riders on the road), `wall_top()` (on the battlements: the host far below in its dust, the parapet in front of the people), `gate_court()` (inside the gate), `plain_below()` (the duel field under the fortress, bright dust), `faceoff()` (two riders face to face), `rider()`, `lance_pose()`; puppets.py props `lance` (a spear that turns about the hand) and `dagger` |
| `p16_scenes.py` | part 16's shots and: `field()` (the duel plain with a bigger fortress), `pinned()` (a man on his back, another kneeling on his chest with a dagger, drawn in two passes), `pole()` (a lance between two points, bending), `flying()` (a man thrown out of the saddle), `helmet_at()`, `GORD_BARE` / `GORD_ARM` (Gordafarid in armour, bare-headed, then helmeted) |
| `p17_scenes.py` | parts 17–18 (`p18_scenes.py` holds part 18's own shots and imports these) and helpers to reuse: `GORD_HID` (Gordafarid helmeted, hair hidden), `gh()` / `colt()` (her horse / Sohrab's colt with the rider, one call), `duo()` (the two riders on a set, each with its own rim, anchors of both computed first so a rope or lance can join them), `waist()`, `shield()` (round shield, arrows stuck in it), `loop_at()`, `lifted()` (a rider raised out of the saddle), `gallop_bg()` (a gallop to the left), `sun_head()`, `her_close()` / `him_close()` (close-ups on horseback), `prisoner_led()`, `turk_two()` |
| `p18_scenes.py` | part 18's shots and: `gate_outside()` (the White Fortress from outside, close: the great gate whose doors open and slam shut), `wall_low()` (looking up at a person on the battlements against the sky), `lasso_throw()`, `people_running()`, `rope_two()` |
| `p19_scenes.py` | parts 19–20 (`p20_scenes.py` holds part 20's own shots and imports these) and helpers to reuse: `her_wall()` / `him_gate()` (shot / reverse shot: Gordafarid on the battlements against the sky, Sohrab at the shut gate looking up), `wall_low2()` (`wall_low` with a `behind()` hook in the sky), `wall_two()` (her on the wall walk, merlons in front of her legs, him at the gate below), `sky_shadow()` (a giant dark figure in the sky: a vision), `wall_dusk()` (on the wall at sunset over the Turanian camp: tents and many fires), `letter_room()` (a scribe by the candle, Gazhdaham dictating), `curtain_story()` (the full lit curtain, a story in cast shadows), `pen_insert()` (a reed pen writing Persian, right to left), `fort_window()` / `night_room()` (two people at an arched window at night, the enemy's fires outside, a lamp in hand), `messenger_out()` (a rider leaving the White Fortress by night) |
| `p20_scenes.py` | part 20's shots and: `court_night()` (the court inside the gate at night: torches, stars, the dark mouth of the secret passage), `tunnel()` (the secret passage from the side: rock overhead, wooden props, lit by the lamps people carry), `hills_dawn()` (before dawn in the hills behind the fortress: the fortress small, the enemy's fires below), `camp_sunrise()` (the Turanian tents at sunrise, for the war drums), `gate_burst()` (the gate smashed open: doors fly back, dust, splinters), `him_court()` (Sohrab close on his colt inside the court), `empty_wall()` / `sky_ghost()` (the empty battlements; a person remembered as a soft shadow in the sky), `ride_bg()` (sunset gallop to the left) |
| `p21_scenes.py` | parts 21–22 (`p22_scenes.py` holds part 22's own shots and imports these) and helpers to reuse: looks `GUDARZ`, `GIV`, `TUS`; `kavus_hall()` (King Kavus's throne hall by day: three arches over the capital's domes, pillars, lamps, the Kaviani banner `kaviani()`; `mood=1` turns it dark red with anger), `kavus_close()` (Kavus on his throne, close; `wall(cam)` draws a cast shadow behind him), `hall_people()`, `council()` (the hall wide, the throne at the right), `hand_scroll()` / `rolled()` (a letter held open between two hand anchors / rolled up in one hand), `letter_story()` (a letter told on the curtain), `kavus_room()` (a scribe writing, the king dictating), `capital()` (the walled capital at sunrise, its gate and road), `ride_night()` (a gallop to the right while day turns to night), `zabol_far()` (Zabol on its hill at sunset), `zabol_gate()` (the great gate of Zabol at sunset), `wall_shadow()` (Rostam's shadow rising on a wall) |
| `p22_scenes.py` | part 22's shots and: `zabol_hall()` (Rostam's hall in Zabol: lamplit walls, a great arch on the sky, `day` 0 = night .. 1 = morning, latticed side windows), `rostam_seat()` (Rostam on his seat, a letter in his hands), `standing()`, `musicians()` (a harpist and a lute player), `feast()` (the feast; the forgotten letter on the floor), `zabol_band()` (the army of Zabol, facing left), `zabol_morning()`, `horn()` (a long trumpet), `child_vision()` (a little boy glowing in a window's sky), `RAKHSH` (rose rim) |
| `p23_scenes.py` | parts 23–24 (`p24_scenes.py` holds part 24's own shots and imports these) and helpers to reuse: `kavus_stand()` (Kavus standing in his hall, close; `wall(cam)` behind him), `kavus_wall()` (his shadow swelling on the wall), `rostam_close()` (Rostam standing in Kavus's hall, close), `rise_shot()` (Kavus rising from his throne, a dissolve from seated to standing), `fall_tus()` (a man knocked backwards to the floor; keep the floor at y≈900 so he lies above the subtitles), `hall_wide()` (the court wide: nobles, Rostam and Giv, the king standing by his throne), `embers()`, `boast_story()` (Rostam's boast on the curtain: on the round earth, on Rakhsh, the mace raised; darken the curtain under y≈860 so the subtitles read), `sunset_gate()`; a far shot drawn mirrored (set and figures) to keep a rider's screen direction |
| `p24_scenes.py` | part 24's shots and: `road()` (the road to Zabol at sunset), `on_road()` (Rostam on Rakhsh and another rider face to face on the road), `rider_close()`, `night_arches()` (Kavus's hall at night: night sky in the arches, the lamps lit), `feast_hall()` (a night feast before Kavus's throne), `drums()` (drummers before the capital at dawn), `march()` (the army of Iran marching out past the capital, banner and dust; `haze` darkens the sun), `camp_night()` (night on the plain: the enemy's fires and the White Fortress across the field) |
| `p25_scenes.py` | parts 25–26 (`p26_scenes.py` holds part 26's own shots and imports these) and helpers to reuse: looks `ROSTAM_TURK` (Rostam dressed as a Turk) and `ZHENDEH`; `xfade()` (a true cross-fade, e.g. one look into another), `single()` (people on any set, close), `bench()`, `low_throne()` / `sit_low()` (Sohrab's low throne in the White Fortress), `royal_tent()` / `tent_two()` (Kavus's pavilion at night, the Kaviani banner, a fire), `wall_army()` (on the wall at sunset, the army of Iran far off in its dust), `guards_fire()` (Turanian guards at their fire, a far rise behind them), `night_gate()` (the broken gate at night, the court glowing), `fort_hall()` (the White Fortress's feast hall at night), `feast_people()` / `feast_wide()` (`zhendeh=False` leaves his seat empty), `court_dark()` (the dark court with the lit doorway of the hall; `dawn` pales the sky), `hall_inner()` (the feast drawn small inside the doorway), `peek()`, `rostam_dark()`, `sohrab_throne()` (`vision` raises Sam's pale shadow), `uncle_two()`, `court_door()` |
| `p26_scenes.py` | part 26's shots and: `fallen()` (a man knocked backwards to the floor, any look), `torch_light()` (flame and glow at the new `torch` prop's anchor), `confront()` (face to face in the dark court), `court_wide()` (floor at y=900 so a body on the ground reads against the doorway's light), `court_close()`, `giv_watch()` (the edge of the Iranian camp at night) |
| `p27_scenes.py` | parts 27–28 (`p28_scenes.py` holds part 28's own shots and imports these) and helpers to reuse: animal shapes for banners and the camp (`elephant_shape()`, `lion_shape()`, `dragon_shape()`, `wolf_shape()`, `boar_shape()`, `sun_shape()`; `draw_shape()` with the puppet pen or any paint), `elephant()` (an armoured war elephant with a howdah), `banner()` (a Persian banner: cloth on a crossbar, emblem, streamers, finial `ball`/`moon`/`lion`), `pavilion()` (a great royal tent in colour; `stripes` for seven colours), `PAVS` + `camp_view()` (the camp of Iran from Sohrab's hill: Kavus, Tus, Gudarz, Giv, Fariborz, Goraz, Rostam's green pavilion nearest; `cloud=` drifts a shadow over it, `live=True` draws it sharp for close zooms), `hill_top()` / `two()` (Sohrab and Hojir on the hilltop, the camp far below), `hill_close()`, `hill_side()` (the crest from the side against the sky, people at y=crest), `pav_close()` (one pavilion close with its banner), `rostam_tent()` (Rostam on a throne before the green pavilion, Rakhsh with a coiled lasso, the dragon banner), `coil()` (a coiled lasso at an anchor), `held_arrow()` |
| `p28_scenes.py` | part 28's shots and: `vision()` (a pale golden figure in the sky behind someone: a memory or a fear), `banner_row()` (the camp's banners in a row against the sky, a pan to the dragon), `side_two()` (people on the crest from the side: a man struck down lies on the crest against the bright plain), the charge down the hill and across the plain toward the camp |
| `p29_scenes.py` | parts 29–30 (`p30_scenes.py` holds part 30's own shots and imports these) and helpers to reuse: `field29()` (the field between the two armies by day: the army of Iran and its tents at the LEFT, the Turanian host and the White Fortress on its hill at the RIGHT, a bright dusty plain; `warm` 0..1 turns the light to late afternoon), `rakhsh()` (Rakhsh saddled, Rostam on him), `duel()` (Rostam on Rakhsh with a warm gold rim `GOLDR`, Sohrab on his colt with its rose rim; both anchor sets computed first so weapons can join them), `close29()` (one rider close on the field), `king_tent()` / `pavilion_w()` (Kavus's seven-coloured pavilion by day with ropes and a row of pegs; `n_out` pegs torn out, `fall` brings the left side down), `flying_pegs()`, `tent_set()` (before the king's pavilion, the Kaviani banner beside it: keep it away from heads), `trumpeter()`, `fleeing()` (soldiers running at several depths), `sam_vision()`, `palms()` (rubbing the palms in the saddle), `shade()` (the light dimming over a close-up); puppets.py: `broken` lance and sword, `bent` mace and oxmace, a `tip` anchor on both maces |
| `p30_scenes.py` | part 30's shots and: `two30()` (the two riders face to face, medium shot), `contact()` (where two weapons meet at the moment of a blow, from an anchor pass of the poses at that moment), `strike()` (a swing that peaks at the blow), `sparks()`, `shards()` (spear points, blade pieces, armour plates flying and coming to rest on the ground), `gallop30()` (a rider galloping close, the plain scrolling), `tired()` (an exhausted horse), `fish()` (a fish and her young), the wild ass with her foal, both riders drawing their bows (`bow_string` from p09). In the close sword and mace fights keep the riders ~640 px apart (230 / 870) or the horses' heads merge |
| `p31_scenes.py` | parts 31–32 (`p32_scenes.py` holds part 32's own shots and imports these) and helpers to reuse: `field31()` (field29 running on into sunset and night: `dusk` lowers and reddens the sun until it sets, `fires` lights both camps, `stars`, `night` = a moonlit night with the fires still bright, `dawn` pales the sky at the right), `two31()` / `close31()` (two30 / close29 on that field; `close31(face=)` turns a rider round), `gallop31()` (a gallop to either side in any light), `glance()` (an arrow striking armour and falling away), `mace_in()` (a fist and a heavy mace swinging in from the right, level with the target: a blow seen on the one struck, and it stays under a verse card), `grip()` (the two riders locked, each holding the other's belt, their horses' heads lowered so the riders stay clear; `pull` / `slip`; any scale: small and low under a verse card), `rider_local()` / `unlean()` (a world point in a rider's own frame, for hands that must reach another figure), `host()` + `caught()` (foot soldiers scattering before a rider; the ones he catches fall), `blood()` (a dark red gleam on a weapon), `gallows_throne()` (the vision of 'a gallows and a throne'); puppets.py: the horse's layer is taller, so a weapon raised high over a rider is no longer clipped |
| `p32_scenes.py` | part 32's shots and: `ZAVAREH` (Rostam's brother), `tent_in()` (inside Rostam's green pavilion at night: lamplit green walls and gores, a hanging lamp, the dragon banner, a red rug, the night camp through the door), `green_night()` (the green pavilion from outside at night), `ride_moon()` (a gallop under the moon, bronze rim), `hall_two()` (Sohrab on his low throne and Hooman standing in the feast hall; `lamps` dims it), `seat_two()` (Kavus on his throne and Rostam on a bench at his side before the king's tent at night; zoom in on either for close-ups; `before` can dim the sky behind a verse card), `pray()` (kneeling in prayer, hands raised), `tus_vision()` (Sohrab's mace knocking Tus's helmet off, as a pale vision) |
| `p33_scenes.py` | parts 33–34 (`p34_scenes.py` holds part 34's own shots and imports these) and helpers to reuse: `dawn()` (field29 at sunrise .. morning, `mood` 0 = dawn), `close33()` / `two33()` (close29 / duel on that field), `p_foot()` (a person standing on foot with a weapon or bare fists), `foot_two()` (people on foot on the field, each with his own rim; `horses=` draws Rakhsh and the colt tied to a rock behind them: `tied()`, `boulder()`), `grip_poses()` + `wrestlers()` (Rostam and Sohrab locked in a wrestling hold, each leaning in with one hand on the other's shoulder and one on his belt; `push` moves the lock, `strain` shakes it, `hold`/`rest` blend in from a walk), `hall_close()` (Sohrab on his low throne or Hooman standing, close, in the feast hall at night), `pale()` (a pale vision over a soft dark patch, so it reads against a lit wall), `rostam_ghost()`, `mother_ghost()`, `apart_ghosts()` (father and son as red shadows drifting apart: Afrasiab's order) |
| `p34_scenes.py` | part 34's shots and: `pinned34()` (Rostam flat on his back on the bright ground, Sohrab kneeling on his chest with the dagger, each with his own rim; poses `knee()` / `down()`; keep Sohrab's plume under the header with a low focus y), `lift_poses()` + `P13.held()` (Sohrab straightening with Rostam lifted by the belt, then thrown onto his back), `glint()` (a gleam on a blade), `onagers()` (a running herd of wild asses), `stream()` (a running stream on the plain with reeds on its bank), `hooman_horse()` / `ph()` / `hs_two()` / `hooman_close()` (Hooman on horseback, his mace in the rear hand) |
| `render.py` | compositor: `full` / `preview` / `still` (subtitles, verse cards, title/end cards, header, watermark, audio); long titles on the title and end cards shrink to fit (`fit()`) |
| `voices_ep.py` | script → `audio/episode.wav` + `audio/timeline.json` |
| `plan_parts.py`, `parts.json` | captions and Metricool items; registry of parts (date, media, words, summary) |
| `OUTLINE.md` | what happens in each of the 20 parts + continuity notes |
| `ep01/script.json` | the script of parts 1–4 (one long episode, cut into four with `split_n.py`) |
| `split_n.py` | cuts a long render into short parts (header, clean starts, end cards) |

From part 5 on, each part is its own folder `pNN/` (`p05`, `p06` …) with `script.json`, and its scenes are in
`pNN_scenes.py` (render.py loads the module named after the folder). Two parts made in the same run may share
one scenes module: make `p06_scenes.py` a one-liner that imports `p05_scenes` and registers its own ids.

## Daily part run

The scheduled job "Rostam & Sohrab: next part" runs this every morning and makes **two parts** (one row of
`OUTLINE.md`, told in two halves). Work in `studio/rostam/`.

1. **Buffer check**: Metricool `getScheduledPosts` (brand 7830959, Europe/Rome) from now to 10 days ahead. Count
   PENDING **Instagram** posts whose caption starts with «🎬 قسمت … از داستان رستم و سهراب» (ignore YouTube-only
   copies: parts 1–4 also have separate YouTube posts at the same times). If the next 4 slots (18:00 and 20:00
   Tehran) are all filled, stop (final reply "No action needed."); if part 40 is scheduled, stop and say this job
   can be turned off. The next part number is the highest in
   `parts.json` + 1; parts go into the free slots after the last scheduled part, in order (never a slot less than
   2 hours away).
2. **Setup**: `bash setup.sh`.
3. **Scripts** `pNN/script.json` for both parts (same shape as `ep01/script.json`, plus `"part": N`,
   `"next_label": "NEXT PART"`, `next_en`/`next_fa` = the next part's title from `parts.json` "titles",
   `"episode"` = the OUTLINE row). Row r of `OUTLINE.md` is parts 2r−1 and 2r: split its events in two so each
   half has a turn at its end. Hook scene `S01`, then `{"id": "TITLE", "card": "title", "dur": 4.0, "lines": []}`,
   then 5–9 shots (`S02`…), then `{"id": "END", "card": "end", "dur": 6.0, "lines": []}`.
   Short lines (≤ 2 lines of English on screen each; split long ones), mostly dialogue, verses with `"verse": [h1, h2]`
   and `"pre": 2.0`. New speaking roles go in `cast.json` with an unused Kokoro voice (b… = British, a… = American)
   and, for names, a respelling in `_say`; add the role's Persian name to `ROLE_FA` in render.py.
4. **Voices**: `python3 -I voices_ep.py cast.json pNN/script.json pNN/audio` for each part. The total (printed)
   must be 2:15–2:48 (end card included), never 2:50 or more. Too long or short: edit the script and rerun.
5. **Scenes** `pNN_scenes.py`: one function per shot id, plus "TITLE" (usually the hook's world continuing, like
   `cold_open`) and "END" (the last shot continuing); register them with `anim.SCENES.update({...})` and set
   `anim.SHIFTS` where needed. Time the action to the lines (`audio/timeline.json`; use `jaw(an, ROLE, t)` for
   talking). Reuse puppets and sets; add new looks or props to `puppets.py`/`sets.py` when the story needs them
   (keep old ones working: parts 1–2 must still render).
6. **Check** before rendering: `python3 -I render.py still pNN pNN/images /tmp/sN.jpg <t>` at the busiest moment of
   every shot (subtitle and verse card on screen); put them on one contact sheet and look. Fix anything listed
   under *Layout rules*. Then a quick crash test of every shot (render `bg_frame` every ~1 s).
7. **Render** each part: `python3 -I render.py full pNN pNN/images pNN/rostam_partNN.mp4` (≈ 5 min each). Check:
   < 170 s, 1080×1920, audio present, header on screen; look at 6 frames spread over the part.
8. **Upload** both mp4s to a new branch `media-rostam-pNN` (NN = the first of the two) from a fresh empty folder
   (as in studio/RUNBOOK.md step 9, one file per push) and check that
   `https://raw.githubusercontent.com/english-dya-media/english-dya-media/media-rostam-pNN/media/rostam_partNN.mp4` answers 200/206.
9. **Schedule**: add both parts to `parts.json` (title_fa, title_en, date = its Tehran day, slot "18:00" or
   "20:00", media = `media-rostam-pNN/media/rostam_partMM.mp4`, cover_ms = a striking frame, e.g. on the title card,
   summary, words), run `python3 plan_parts.py N N+1`, check again in Metricool that the slots are free, then
   `createScheduledPost` for each (blogId "7830959", date = item date, info = item info). Expect PENDING with the
   media copied to static.metricool.com.
10. **Save**: commit `parts.json`, `pNN/script.json`, `pNN_scenes.py`, `cast.json` and any engine changes to `main`
    (`git pull --rebase origin main` first). Never commit audio, renders or the voice model (see .gitignore).
    Delete `media-rostam-*` branches whose part is already published (in scheduled runs the permission check
    refuses `git push --delete`; then leave them for the owner, Metricool keeps its own copy of the media).
11. **Final reply** (goes to Salar's phone; English): He wants no reports or analysis of Instagram or YouTube unless he asks. If nothing failed and nothing needs him, reply only "No action needed." Otherwise one or two short lines: what failed and what he has to do.

If you can't finish a part (time, errors), schedule nothing half-done; report what's missing so the next run or the
owner can pick it up. Never schedule the same part twice; never edit or delete existing Metricool posts.

## Layout rules (learned on parts 1–2)

- Instagram covers the top ~270 px and the bottom ~670 px. The header sits at y≈218, the verse card at y 350–690,
  subtitles fill y≈800–1240 (higher when the line is long). Keep faces, hands and props between y≈300 and ≈860.
- Ground/horizon at y≈860–880, feet there. When a verse card is on screen, shift the shot down (`anim.SHIFTS[sid]`
  = 120–270) so people stand under the card; when subtitles are long, shift up (−60 … −110).
- Silhouettes are black: on dark ground they vanish. A lying body, a fallen fruit, hoofprints, a bed: put a lighter
  backdrop behind them (water, sky, a lit wall or curtain).
- Overlapping silhouettes merge into one blob: keep figures apart, profiles facing, arms away from the body.
- Close-ups: scale 1.6–3.0 with the feet below the frame; two-shots work at 1.5–1.65.
- Night/interiors need a light source (lamp, candle, fire, moon) with `S.glow`, and the figures' glow colour to match.
- One glow colour per `an.figures()` call; a second call for a figure that needs its own rim (Rakhsh got a rose rim).
- `tag("name:")` before a puppet names its anchors (`hand`, `rhand`, `neck`, `head`, `mouth`, `flame`, `cup`…);
  call `an.figures(..., anchors=True)` to use them (ropes, flames, lamp light).
- Speed: 80–200 ms a frame; avoid full-frame blurs or hundreds of gradient shapes per frame (cache static layers in
  `an.cache` with `get()`).
- `person(mode="sit")` draws the seated robe below the feet (it shows in the rim colour): sit people on the floor with
  `seated()` (p07_scenes) or in bed with `in_bed()`, which clip it away.
- A baby, a cup or a jewel held in the hands: draw it after the figure, at the hand anchors (`A("x:hand")`,
  `A("x:rhand")`, `A("x:hand_up")` = upper arm), inside the same `an.figures()` call (each call with `anchors=True`
  clears the anchors of the previous one).
- Big close-ups (scale ≥ 1.6): a helmet plume or a spear can reach the header at y≈218; put the feet lower
  (y 1380–1450) or the spear in the rear hand (`rprop`).
- In scheduled runs the web fetch of ganjoor.net can be refused (a permission prompt nobody answers); then the part
  has no verses (parts 5–12 have none).
  Parts 27–28 got verified verses this way: a WebSearch such as «گنجور فردوسی شاهنامه سهراب بخش ۱۴» returns the
  sh page's URL, and WebFetch of a URL from a search result works. It quotes only short passages: ask for one couplet
  at a time (with its number), ask for a couplet-by-couplet English paraphrase to follow the story, and have it
  proofread your transcription (MATCH or differences) before using a couplet.
