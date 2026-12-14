"""Subtitles and place captions of part 5 -> build/mahpishani/out/p05.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p05_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(41.4, 45.2, "The king's garden", "باغِ پادشاه")]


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
    "p5s1a": ([1.75], [("Cock-a-doodle-doo!", "قوقولی‌قوقو!"), ("The moon is in the oven!", "ماه توی تنور است!")]),
    "p5s3c": ([2.3], [("Then a little hen and her chicks came…", "آن‌وقت یک مرغِ کوچک با جوجه‌هایش آمد…"),
                      ("…and grain by grain, they sorted it all.", "…و دانه به دانه، همه را جدا کردند.")]),
    "p5s4b": ([1.67], [("Go to the festival, my moon.", "برو به جشن، ماهِ من."), ("But come home before them.", "امّا پیش از آن‌ها به خانه برگرد.")]),
    "p5s5a": ([2.95], [("At the king's festival, everyone turned to look…", "در جشنِ پادشاه، همه برگشتند و نگاه کردند…"),
                       ("The girl shone like the moon.", "دختر مثلِ ماه می‌درخشید.")]),
    "p5s7a": ([2.7], [("The next morning, the king's son came to the stream…", "صبحِ روزِ بعد، پسرِ پادشاه کنارِ نهر آمد…"),
                      ("…but his horse would not drink.", "…امّا اسبش آب نمی‌خورد.")]),
    "p5s7c": ([2.3], [("So the queen went from house to house…", "پس ملکه خانه به خانه رفت…"),
                      ("…and tried the shoe on every girl.", "…و کفش را پای همه‌ی دخترها امتحان کرد.")]),
    "p5s8a": ([0.95], [("The queen is coming!", "ملکه دارد می‌آید!"), ("Quick… into the oven!", "زود… برو توی تنور!")]),
    "p5s8d": ([1.58], [("No. It does not.", "نه. اندازه نیست."), ("Is there no other girl here?", "دخترِ دیگری این‌جا نیست؟")]),
    "p5s9a": ([1.45], [("Cock-a-doodle-doo!", "قوقولی‌قوقو!"), ("The moon is in the oven!", "ماه توی تنور است!")]),
    "p5s10a": ([2.5], [("And so the girl with the moon on her forehead…", "و این‌طور شد که دختری که ماه روی پیشانی‌اش بود…"),
                       ("…married the king's son.", "…با پسرِ پادشاه عروسی کرد.")]),
    "p5s10b": ([2.1], [("And Molla Baji and her daughter?", "و ملاباجی و دخترش؟"), ("They walked away… in shame.", "سرافکنده رفتند…")]),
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
write(f"{OUT}/p05.ass", ev)
print(len(ev), "events")
