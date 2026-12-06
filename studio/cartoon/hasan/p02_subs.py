"""Subtitles and place captions of part 2 -> build/hasan/out/p02.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p02_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(100.9, 104.9, "The div's cave-castle", "قلعه‌ی دیو در دلِ کوه"), (127.6, 130.8, "The next morning", "صبحِ روزِ بعد")]


def off_cards(e):
    """end a subtitle before the title card or the end card begins"""
    m = re.match(r"(Dialogue: \d+,)(\d+):(\d+):([\d.]+),(\d+):(\d+):([\d.]+),(.*)", e)
    t0 = int(m[2]) * 3600 + int(m[3]) * 60 + float(m[4]); t1 = int(m[5]) * 3600 + int(m[6]) * 60 + float(m[7])
    for lim in (TITLE[0], END_CARD):
        if t0 < lim < t1:
            t1 = lim - 0.1
    return f"{m[1]}{ts(t0)},{ts(t1)},{m[8]}"


def split_line(pieces):
    """the subtitle of one long line as several: pieces = [(start, end, english, persian)]"""
    out = []
    for t0, t1, en, fa in pieces:
        txt = "{\\an8\\pos(540,%d)\\fad(120,120)}" % SUB_Y + en + "\\N{\\fnVazirmatn Bold\\fs52\\c&H00CFE6F8&}" + rtl(fa)
        out.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Sub,,0,0,0,,{txt}")
    return out


# long lines in pieces, cut where the voice pauses: (line id) -> ([cuts after the start], [(english, persian), …])
SPLITS = {
    "p2s3b": ([2.62], [("A little bald man! I'm so hungry…", "یک آدمِ کچلِ کوچولو! خیلی گرسنه‌ام…"), ("…I'll eat you for dinner!", "…شام می‌خورمت!")]),
    "p2s3d": ([1.68], [("Ha! Do you know who I am?", "ها! می‌دانی من کی هستم؟"), ("I'm Hasan… the strongest man in the world!", "من حسنم… قوی‌ترین مردِ دنیا!")]),
    "p2s3f": ([2.03], [("Small, but strong! Watch.", "کوچک، ولی قوی! نگاه کن."), ("I can squeeze water from a stone!", "من از سنگ آب می‌گیرم!")]),
    "p2s4b": ([1.78], [("Not bad. My turn!", "بد نبود. نوبتِ من!"), ("But cover your ears… or they'll burst!", "ولی گوش‌هایت را بگیر… وگرنه می‌ترکند!")]),
    "p2s5a": ([1.1], [("This little man is dangerous…", "این آدمِ کوچولو خطرناک است…"),
                      ("…Tonight, when he's asleep… I'll squash him!", "…امشب، وقتی خواب است… لهش می‌کنم!")]),
    "p2s5b": ([2.43], [("Little hero! Be my brother!", "پهلوانِ کوچولو! برادرم شو!"), ("Come to my castle… for dinner!", "بیا به قلعه‌ی من… برای شام!")]),
    "p2s5d": ([2.25], [("The div lived in a cave-castle in the mountain…", "خانه‌ی دیو قلعه‌ای در دلِ کوه بود…"),
                       ("…full of pots, gold and junk.", "…پر از دیگ و طلا و خرت‌وپرت.")]),
    "p2s7a": ([2.7], [("Good morning, brother! I slept well…", "صبح بخیر، برادر! خوب خوابیدم…"),
                      ("…but a mosquito bit me last night!", "…ولی دیشب یک پشه نیشم زد!")]),
}

ev = []
for i, ((lid, t), e) in enumerate(zip(LINES, sub_events(LINES))):
    if lid in SPLITS:
        cuts, texts = SPLITS[lid]
        end = t + DUR[lid] + 0.45
        if i + 1 < len(LINES):
            end = min(end, LINES[i + 1][1] - 0.05)
        end = min(end, TITLE[0] - 0.1) if t < TITLE[0] else end
        end = min(end, END_CARD - 0.1) if t < END_CARD else end
        bounds = [t] + [t + c for c in cuts] + [end]
        ev += split_line([(bounds[k], (bounds[k + 1] - 0.05) if k + 1 < len(texts) else bounds[k + 1], en, fa)
                          for k, (en, fa) in enumerate(texts)])
    else:
        ev.append(off_cards(e))
for t0, t1, en, fa in CAPTIONS:
    ev.append(caption(t0, t1, en, fa, y=330))
write(f"{OUT}/p02.ass", ev)
print(len(ev), "events")
