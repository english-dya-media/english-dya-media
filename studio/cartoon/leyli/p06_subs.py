"""Subtitles and place captions of part 6 -> build/leyli/out/p06.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p06_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])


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
    "p6s3b": (2.7, [("Majnun, my love…", "مجنون، عشقِ من…"), ("I heard about your father. I cried for him too.", "خبرِ پدرت را شنیدم. من هم برایش گریه کردم.")]),
    "p6s4d": (2.3, [("Old man, bring him to the palm grove.", "پیرمرد، او را به نخلستان بیاور."), ("I must see him… just once.", "باید ببینمش… فقط یک بار.")]),
    "p6s5a": (3.0, [("At sunset, in a quiet palm grove,", "هنگامِ غروب، در نخلستانی آرام،"), ("they saw each other again.", "دوباره همدیگر را دیدند.")]),
    "p6s6b": (2.7, [("Peace be with you! I am Salam, from Baghdad.", "سلام بر تو! من سلام هستم، از بغداد."), ("I know your poems by heart!", "شعرهایت را از بَرم!")]),
    "p6s7c": (2.2, [("Ibn Salam was sick with fever…", "ابن‌سلام تب داشت…"), ("…and now he has died.", "…و حالا از دنیا رفته.")]),
}

ev = []
for i, ((lid, t), e) in enumerate(zip(LINES, sub_events(LINES))):
    if lid in SPLITS:
        cut, ((en1, fa1), (en2, fa2)) = SPLITS[lid]
        end = t + DUR[lid] + 0.45
        if i + 1 < len(LINES):
            end = min(end, LINES[i + 1][1] - 0.05)
        ev += split_line([(t, t + cut - 0.05, en1, fa1), (t + cut, end, en2, fa2)])
    else:
        ev.append(off_cards(e))
ev.append(caption(45.2, 49.2, "Leyli's garden", "باغِ لیلی", y=330))
ev.append(caption(99.8, 103.8, "Salam of Baghdad", "سلامِ بغدادی", y=330))
ev.append(caption(116.3, 120.0, "Ibn Salam's house, at night", "خانه‌ی ابن‌سلام، شب", y=330))
write(f"{OUT}/p06.ass", ev)
print(len(ev), "events")
