"""Subtitles and place captions of part 4 -> build/hasan/out/p04.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p04_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(60.9, 64.4, "Dawn", "سپیده‌دم"), (81.9, 85.4, "The king's palace", "قصرِ پادشاه")]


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
    "p4s3a": ([1.55], [("This? Oh, nothing…", "این؟ آه، چیزی نیست…"), ("…just a mosquito trap!", "…فقط یک تله‌ی پشه است!")]),
    "p4s3c": ([1.85], [("The div was big and strong…", "دیو بزرگ و قوی بود…"), ("…but Hasan was small and quick.", "…ولی حسن کوچک و فرز بود.")]),
    "p4s3d": ([1.9], [("Stop! One more step…", "ایست! یک قدم دیگر بیایی…"), ("…and I'll break it!", "…می‌شکنمش!")]),
    "p4s4a": ([3.2], [("No! Please! I'll give you gold…", "نه! خواهش می‌کنم! به تو طلا می‌دهم…"), ("…all my gold!", "…همه‌ی طلاهایم را!")]),
    "p4s4b": ([2.1], [("You stole the king's daughter…", "تو دخترِ پادشاه را دزدیدی…"), ("…and you wanted to squash me!", "…و می‌خواستی مرا له کنی!")]),
    "p4s4e": ([1.4, 3.4], [("The glass broke…", "شیشه شکست…"), ("…and the div turned into black smoke…", "…و دیو دودی سیاه شد…"),
                           ("…and the wind blew it away.", "…و باد آن را با خودش برد.")]),
    "p4s5c": ([2.05], [("They loaded a donkey with the div's gold…", "آن‌ها طلاهای دیو را بار الاغی کردند…"), ("…and went home.", "…و به خانه برگشتند.")]),
    "p4s5e": ([0.9], [("Mother, look!", "مادر، نگاه کن!"), ("I didn't come back with empty hands!", "دست‌خالی برنگشتم!")]),
    "p4s6b": ([1.38], [("Brave young man…", "جوانِ شجاع…"), ("…ask me for anything!", "…هر چه می‌خواهی از من بخواه!")]),
    "p4s6c": ([1.25], [("Your Majesty…", "قربان…"), ("…may I marry Chehel Gis?", "…اجازه می‌دهید با چهل‌گیس ازدواج کنم؟")]),
    "p4s6e": ([1.86], [("For seven days and seven nights,", "هفت شبانه‌روز"), ("they sang and danced.", "جشن گرفتند و آواز خواندند و رقصیدند.")]),
    "p4s6h": ([2.1], [("Hasan wasn't lazy any more…", "حسن دیگر تنبل نبود…"), ("…well, almost!", "…خب، تقریباً!")]),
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
write(f"{OUT}/p04.ass", ev)
print(len(ev), "events")
