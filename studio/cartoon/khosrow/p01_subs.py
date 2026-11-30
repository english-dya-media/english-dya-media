"""Subtitles and place captions of part 1 -> build/khosrow/out/p01.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p01_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.8, 15.6, "Mada'in", "مدائن"), (69.0, 72.8, "The palace garden", "باغِ کاخ"), (116.0, 119.8, "The road to Armenia", "راهِ ارمنستان")]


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


# long lines in two pieces, cut where the voice pauses: (line id) -> (cut after the start, [(english, persian), (english, persian)])
SPLITS = {
    "p1s1a": (1.1, [("For you, Shirin…", "به خاطرِ تو، شیرین…"), ("…I will cut this mountain!", "…این کوه را می‌بُرم!")]),
    "p1s3a": (1.9, [("Fourteen hundred years ago…", "هزار و چهارصد سال پیش…"), ("…in the city of Mada'in…", "…در شهرِ مدائن…")]),
    "p1s3c": (1.76, [("His father was King Hormoz…", "پدرش هرمزشاه بود…"),
                     ("…and his grandfather was the great Anushirvan.", "…و پدربزرگش، انوشیروانِ بزرگ.")]),
    "p1s3d": (2.6, [("My king! The prince's horse ate my field…", "پادشاها! اسبِ شاهزاده کشتزارم را خورد…"),
                    ("…and his men took my grapes!", "…و همراهانش انگورهایم را چیدند!")]),
    "p1s3f": (1.35, [("It's true, Father.", "راست است، پدر."), ("I was wrong… I'm sorry.", "اشتباه کردم… متأسفم.")]),
    "p1s3g": (2.0, [("Then pay him for everything.", "پس تاوانِ همه را به او بده."), ("A king must be fair to everyone.", "پادشاه باید با همه عادل باشد.")]),
    "p1s4b": (1.35, [("Khosrow, my child.", "خسرو، فرزندم."), ("You said sorry like a true king.", "مثلِ یک پادشاهِ واقعی عذر خواستی.")]),
    "p1s4d": (1.7, [("A wife, sweet as sugar…", "همسری شیرین چون شکر…"), ("…a black horse, faster than the wind…", "…اسبی سیاه، تندتر از باد…")]),
    "p1s4e": (1.15, [("…a throne of gold…", "…تختی از طلا…"),
                     ("…and a musician whose songs will touch your heart.", "…و نوازنده‌ای که آوازش به دلت می‌نشیند.")]),
    "p1s5a": (1.5, [("Khosrow had a friend, Shapur…", "خسرو دوستی داشت به نامِ شاپور…"),
                    ("…a painter who had seen the whole world.", "…نقاشی که همه‌ی دنیا را دیده بود.")]),
    "p1s5b": (2.36, [("Shapur, I saw a wife in my dream…", "شاپور، در خواب همسری دیدم…"), ("…sweet as sugar. Is she real?", "…شیرین چون شکر. واقعاً هست؟")]),
    "p1s5c": (2.0, [("Sweet as sugar?", "شیرین چون شکر؟"), ("I know her! Her name is Shirin.", "می‌شناسمش! اسمش شیرین است.")]),
    "p1s5d": (2.0, [("Her aunt, Mahin Banu…", "عمه‌اش، مهین‌بانو…"), ("…is the queen of Armenia.", "…ملکه‌ی ارمنستان است.")]),
    "p1s5e": (2.03, [("Her face is like the moon…", "صورتش مثلِ ماه است…"),
                     ("…and her hair is long and black, like the night.", "…و موهایش بلند و سیاه، مثلِ شب.")]),
    "p1s5f": (2.68, [("And she rides a black horse, Shabdiz…", "و سوارِ اسبی سیاه می‌شود به نامِ شبدیز…"), ("…faster than the wind!", "…تندتر از باد!")]),
    "p1s6a": (1.42, [("I have never seen her…", "هرگز او را ندیده‌ام…"), ("…but I already love her.", "…ولی همین حالا دوستش دارم.")]),
    "p1s6b": (2.0, [("Shapur, go to Armenia.", "شاپور، به ارمنستان برو."), ("Go and bring me her heart.", "برو و دلش را برایم بیاور.")]),
    "p1s6c": (1.95, [("With my brushes, my prince…", "با قلم‌موهایم، شاهزاده‌ی من…"), ("…I can do anything.", "…هر کاری از دستم برمی‌آید.")]),
    "p1s6d": (2.88, [("The next morning, Shapur rode to Armenia…", "صبحِ روزِ بعد، شاپور راهیِ ارمنستان شد…"),
                     ("…with his brushes and a clever plan.", "…با قلم‌موهایش و نقشه‌ای زیرکانه.")]),
}

ev = []
for i, ((lid, t), e) in enumerate(zip(LINES, sub_events(LINES))):
    if lid in SPLITS:
        cut, ((en1, fa1), (en2, fa2)) = SPLITS[lid]
        end = t + DUR[lid] + 0.45
        if i + 1 < len(LINES):
            end = min(end, LINES[i + 1][1] - 0.05)
        end = min(end, TITLE[0] - 0.1) if t < TITLE[0] else end
        end = min(end, END_CARD - 0.1) if t < END_CARD else end
        ev += split_line([(t, t + cut - 0.05, en1, fa1), (t + cut, end, en2, fa2)])
    else:
        ev.append(off_cards(e))
for t0, t1, en, fa in CAPTIONS:
    ev.append(caption(t0, t1, en, fa, y=330))
write(f"{OUT}/p01.ass", ev)
print(len(ev), "events")
