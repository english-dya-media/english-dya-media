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
- `fonts/`, `lib/three.min.js` (r160) shared by all games.
- `amar.html` play counts for the owner. It also follows `items.js`.
- `seda.html` sound test page for iPhones, can be removed.

## Adding a game

1. Make a folder with a short ASCII name. Put the game there as `index.html`, with `panjere.webp` (960x768, a scene from the game without text or buttons).
2. Add a line at the top of `items.js` with the next `no`, the folder in `dir`, title, one-line pitch, picture and alt text.
3. In the game: a link back to `../` on the start screen, and two counters like `Count` in `masoud/index.html`, named `<dir>-bazikon` (once per phone) and `<dir>-dast` (every round).
4. iPhones mute Web Audio in silent mode. Copy `ringer()` from `masoud/index.html` and call it before the AudioContext is made.
5. Put the new scene in `cover.jpg` (1200x630, link preview) if the new game should lead.
6. Commit to `gh-pages` and push. GitHub publishes in about a minute. Browsers may keep the old page for up to ten minutes.
