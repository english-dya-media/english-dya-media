# بازی‌خونه

One permanent link for everything: https://english-dya-media.github.io/english-dya-media/
It is in the Instagram bio (@english_dya) and on the YouTube channel, so this address must not change.
GitHub Pages publishes this branch (`gh-pages`, root). The rest of the repository has nothing to do with it.

- `index.html` home page. It draws one lit window per line of `items.js`.
  The Instagram page and the Telegram channel (https://t.me/EnglishDYA) are linked at the bottom.
- `items.js` the list, newest first.
- `masoud/` one folder per game.
- `pasgardani/` کلمات انگلیسی با پس‌گردنی, a two-player online word duel, no server of ours: players meet through free public MQTT relays (`BROKERS` in its `index.html`), which carry only a nickname, a hair style, the chosen level and the answers. If the game gets busy, move it to a dedicated relay by changing that one line.
  Each player picks a level, A1 to C2 or mixed, and gets words of that level even when the opponent plays another one. Waiting players of the same level are seated together first.
  The `bank` block of `index.html` holds the words, 7,055 of them: `#B1 n` starts a section (level, kind), then `word:معنی|word:معنی`, then `~a b c` lines for near-synonyms that must not be each other's wrong options. Wrong options come only from the word's own section, so a new section needs at least 6 words. A word may appear once in the whole bank, without spaces.
  `pasgardani/seda/<word>.mp3` is the spoken word. A new word needs its own clip; without one the phone's own voice reads it, and after three missing clips in a row it reads everything. Recipe: Kokoro v1.0 fp32 (kokoro-onnx), voice af_heart, speed 0.9, phonemes from misaki's `us_gold.json` by part of speech plus a full stop, silence cut to about 0.1 s on each side, RMS 0.125, mono 24 kHz mp3 at 40 kbit/s.
  `gach.woff2` (Cabin Sketch Bold) has only a-z, the hyphen and the capitals of the days and months.
- `porharf/` شهر پرحرف, a 3D Iranian city. Eight shops sell English (words, grammar, prepositions, verbs, sentences, spelling, idioms, pronunciation) at six levels: a right answer earns coins, a wrong one costs coins, and the hat shop takes them. The player also talks English out loud with ten residents, or with other people who are online. Questions are plain text files in `porharf/soal/`. No server of ours.
  `city.js` draws the city and the people. `ahali.js` is everything the residents say, with Persian. `bazi.js` is the game. `khat.js` is the online part. `index.html` is layout only.
  `gush/` is the ear: a 3.3M-parameter recognizer (k2-fsa zipformer, GigaSpeech) that runs in a Web Worker on the phone, so what is said to residents never leaves the phone. It scores the expected sentences or word against what it heard. `nashenas.json` lists the bank words it cannot recognize even when spoken well; the city never asks those. Words, meanings and word clips come from `pasgardani/`, so a word added there appears here too.
  `seda/<file>.mp3` are the residents' voices: `<id>-q0` question, `-r01` reaction to answer 1 of question 0, `-f`, `-f0`, `-fx` the free question and its reactions, `-bye`, `-again`, `-c-<place>`, `-<key>` the shared lines of `OMUMI`; `me-<id>-01` is how an answer is said. When an English line in `ahali.js` changes, its clip must be made again. Recipe: Kokoro v1.0 fp32 (kokoro-onnx), the `voice` given in `ahali.js` (af_heart for `me-`), speed 0.96, silence cut, RMS 0.11, mono 24 kHz mp3 at 40 kbit/s; Dot is raised by `pitch`.
  Online people meet through the same kind of free public MQTT relays (`BROKERS` in `khat.js`). Everyone sees a nickname, a look and a position. Voice between two people is sent only after an invitation is accepted, is encrypted on the phone (ECDH + AES-GCM) and goes through the relay, so neither side learns the other's IP address. Nothing is recorded and nobody moderates it; that is why it asks for 18+ and has a block button. If it gets busy, move it to a dedicated relay in that one line. Change `VER` when the messages change.
  The page opened with `#test` counts on test counters and exposes `window.SHAHR` for testing.
- `shahr/` شهر خانوما, an online 3D city. Every online player is a lady; the men are workers run by the computer who dodge work. Find them, hit them with whatever comes out of the bag (cartoon slapstick, no blood) and they go back to work. A day lasts 3 minutes, then a ranking and the next day.
  Everything is in `index.html`, in numbered sections: people (`LOOKS`, `MEN`), items (`BAG`), city, poses, walking map (`SPOTS`), sound, online part (`BROKERS`, `CAP` 8 ladies per city, change `VER` when the messages change), the workers' behaviour (`class Man`), screens, game.
  No server of ours: players meet through the same kind of free public MQTT relays, which carry a nickname, a look, positions and scores. There is no free chat, only the ready phrases in `PHR`. Each worker is moved by the phone of the nearest lady and the others copy him; the clock follows whoever has been in the city longest.
  The city looks Iranian on purpose: brick and mud-plaster houses, coloured-glass windows, tiles, carpets, a covered-bazaar gate, wind catchers, Paykans, the blue Nissan with watermelons, Mount Damavand behind the town hall. All flat patterns are drawn in code on one 2048 px sheet (`cell(...)` in section 4.5) and placed with `nq.q`, `nq.wall`, `nq.band` and `nq.farsh`. Anything solid also needs `solid`/`solidC`, or people walk through it.
  The Instagram page is advertised on purpose: a follow button on the start and end-of-day screens (`.fol`), and in the city billboards, cloth banners, a wall painting, road text, garden signs, a van with a loudspeaker and workers holding placards. All designs are drawn on one sheet (`ad(...)` in section 4.6) and placed in section 5.5 (`bilbord`, `parde`, `kaf`, `espery`, `chaman`). `PAGE` is the handle; the link itself is in the two `.fol` anchors.
  Ten best players of all time, still without a server (section 9.5, `Top`): the list is a retained message (`TOPT`) on the three relays, and every phone keeps a copy. A phone merges every list it sees and sends the full one back to a relay that lacks something, so a wiped relay heals by itself. A line is a random phone id, nickname, best score of a day, look, minute and a checksum; the checksum stops accidents, not a determined cheater. To remove one player put the id in `BANNED`; to start from zero raise the number in `TOPT`. `boards.top` is the tiled board on the square, `LOH10` the sheet.
  `seda.mp3` holds the 49 spoken lines one after another and `window.SEDA` says where each one starts and how long it is, so the file and the map must be replaced together (and the `?v=` in `fetch('seda.mp3?v=…')` changed). A line without a clip is spoken as funny gibberish.
  Opened with `#test` or `#net` it counts on test counters and has its own ten-best list; `#net` also runs in a browser without WebGL, to test the online part (key P adds a point, key O ends the day).
- `fonts/`, `lib/three.min.js` (r160) shared by all games.
- `amar.html` play counts for the owner. It also follows `items.js`.
- `seda.html` sound test page for iPhones, can be removed.

## Adding a game

1. Make a folder with a short ASCII name. Put the game there as `index.html`, with `panjere.webp` (960x768, a scene from the game without text or buttons).
2. Add a line at the top of `items.js` with the next `no`, the folder in `dir`, title, one-line pitch, picture and alt text. `follow: 1` if the game has a follow button counted as `<dir>-follow` (shown in `amar.html`).
3. In the game: a link back to `../` on the start screen, and two counters like `Count` in `masoud/index.html`, named `<dir>-bazikon` (once per phone) and `<dir>-dast` (every round).
4. iPhones mute Web Audio in silent mode. Copy `ringer()` from `masoud/index.html` and call it before the AudioContext is made.
5. Put the new scene in `cover.jpg` (1200x630, link preview) if the new game should lead.
6. Commit to `gh-pages` and push. GitHub publishes in about a minute. Browsers may keep the old page for up to ten minutes.
