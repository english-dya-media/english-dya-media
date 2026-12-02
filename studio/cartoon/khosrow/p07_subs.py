"""Subtitles and place captions of part 7 -> build/khosrow/out/p07.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p07_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.0, 15.0, "Mada'in · the king's palace", "مدائن · کاخِ شاه"), (62.6, 66.6, "Mount Bisotun", "کوهِ بیستون")]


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
    "p7s3b": ([2.9], [("Take this gold, stone-cutter…", "این طلا را بگیر، سنگ‌تراش…"), ("…and forget Shirin.", "…و شیرین را فراموش کن.")]),
    "p7s3c": ([1.45], [("Keep your gold, my king.", "طلایت مالِ خودت، شاها."), ("My heart is not for sale.", "دلِ من فروشی نیست.")]),
    "p7s3g": ([1.27], [("They buy sorrow…", "غم می‌خرند…"), ("…and pay with their lives.", "…و جان می‌فروشند.")]),
    "p7s3k": ([1.83], [("I'm afraid of only one thing…", "من فقط از یک چیز می‌ترسم…"), ("…being far from her.", "…دوری از او.")]),
    "p7s3m": ([2.05], [("Then do something for me.", "پس کاری برایم بکن."), ("Cut a road through Mount Bisotun.", "از دلِ کوهِ بیستون راهی بکَن.")]),
    "p7s3n": ([0.67], [("I will…", "می‌کنم…"), ("…but then you must leave Shirin to me.", "…ولی آن‌وقت باید شیرین را به من واگذاری.")]),
    "p7s4a": ([1.87], [("Farhad climbed Mount Bisotun…", "فرهاد از کوهِ بیستون بالا رفت…"), ("…and began to cut.", "…و کندن را شروع کرد.")]),
    "p7s4b": ([1.35], [("Day and night he worked…", "شب و روز کار کرد…"), ("…and the road grew longer and longer.", "…و راه درازتر و درازتر شد.")]),
    "p7s4c": ([2.48], [("And on the rock, he carved pictures…", "و روی صخره، نقش‌هایی کَند…"), ("…of Shirin, and of Khosrow.", "…از شیرین، و از خسرو.")]),
    "p7s4d": ([0.8], [("Shirin…", "شیرین…"), ("…for you, this stone is as soft as wax.", "…به خاطرِ تو، این سنگ مثلِ موم نرم است.")]),
    "p7s5a": ([2.27], [("One day, Shirin rode to the mountain…", "یک روز، شیرین سوار بر اسب به کوه آمد…"), ("…with a bowl of milk.", "…با کاسه‌ای شیر.")]),
    "p7s5c": ([1.85], [("You work so hard, Farhad.", "خیلی سخت کار می‌کنی، فرهاد."), ("Drink… it's milk from your channel.", "بنوش… شیرِ جوی خودت است.")]),
    "p7s5e": ([1.4], [("But on the way down…", "اما در راهِ برگشت…"), ("…her horse slipped on the rocks…", "…پای اسبش روی سنگ‌ها لغزید…")]),
    "p7s5g": ([4.32], [("Farhad lifted the horse and the queen onto his shoulders…", "فرهاد اسب و ملکه را روی شانه‌هایش گذاشت…"),
                       ("…and carried them all the way home.", "…و تمامِ راه را تا خانه برد.")]),
    "p7s6a": ([3.6], [("My king, the road through Bisotun grows every day…", "شاها، راهِ بیستون هر روز جلوتر می‌رود…"),
                      ("…and the queen goes to see him!", "…و ملکه به دیدنش می‌رود!")]),
    "p7s6c": ([1.78], [("There is a way, my king…", "راهی هست، شاها…"), ("…send him false news.", "…برایش خبری دروغ بفرستید.")]),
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
write(f"{OUT}/p07.ass", ev)
print(len(ev), "events")
