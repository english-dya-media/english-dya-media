"""Subtitles and place captions of part 1 -> build/hasan/out/p01.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p01_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.8, 15.8, "A village in old Iran", "دهکده‌ای در ایرانِ قدیم"), (101.2, 105.0, "The dark forest", "جنگلِ تاریک")]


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
    "p1s3a": ([2.5], [("Once upon a time, in a little village…", "روزی روزگاری، در دهکده‌ای کوچک…"),
                      ("…there lived a poor old woman… and her son, Hasan.", "…پیرزنِ فقیری زندگی می‌کرد… با پسرش، حسن.")]),
    "p1s3c": ([2.85], [("And Hasan loved one thing more than anything…", "و حسن یک چیز را از همه‌چیز بیشتر دوست داشت…"),
                       ("…sleeping by the warm oven.", "…خوابیدن کنارِ تنورِ گرم.")]),
    "p1s3d": ([1.6], [("Hasan! The sun is up!", "حسن! آفتاب درآمده!"), ("Get up and do some work!", "بلند شو یک کاری بکن!")]),
    "p1s3i": ([1.9], [("I know. Whirr, whirr…", "می‌دانم. ویززز، ویززز…"), ("That sound helps me sleep.", "این صدا خوابم را بهتر می‌کند.")]),
    "p1s4a": ([3.05], [("Every day, his mother asked for help…", "هر روز مادرش از او کمک می‌خواست…"),
                       ("…and every day, Hasan had an excuse.", "…و هر روز حسن یک بهانه داشت.")]),
    "p1s4e": ([1.1], [("In this cold?", "توی این سرما؟"), ("My head is bald, Mother! It will freeze!", "سرم کچل است، مادر! یخ می‌زند!")]),
    "p1s4g": ([2.05], [("I can eat… and I can sleep.", "می‌توانم غذا بخورم… و بخوابم."), ("I'm very good at both!", "در هر دو هم استادم!")]),
    "p1s5d": ([2.15], [("Here. The last bread in the house…", "بیا. آخرین نانِ خانه…"), ("…an egg, and a piece of cheese.", "…یک تخم‌مرغ، و یک تکه پنیر.")]),
    "p1s5f": ([2.3], [("It's not breakfast. It's for the road.", "صبحانه نیست. توشه‌ی راه است."), ("Go and find work!", "برو کار پیدا کن!")]),
    "p1s6a": ([1.45], [("So Hasan walked, and walked…", "پس حسن راه افتاد… و رفت و رفت…"), ("…farther than ever before.", "…دورتر از همیشه.")]),
    "p1s6b": ([2.45], [("My feet hurt… my stomach is empty…", "پاهایم درد می‌کند… شکمم خالی است…"),
                       ("…and this forest is so dark.", "…و این جنگل چقدر تاریک است.")]),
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
write(f"{OUT}/p01.ass", ev)
print(len(ev), "events")
