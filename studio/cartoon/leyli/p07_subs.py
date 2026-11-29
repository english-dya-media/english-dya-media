"""Subtitles and place captions of part 7 -> build/leyli/out/p07.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p07_audio import LINES, S, END_CARD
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
    "p7s1a": (1.0, [("When he comes…", "وقتی آمد…"), ("…tell him I kept my love to the end.", "…به او بگو تا آخر به عشقش وفادار ماندم.")]),
    "p7s3e": (2.62, [("Now she could cry in front of everyone…", "حالا می‌توانست جلوی همه گریه کند…"),
                     ("…and no one knew her tears were for Majnun.", "…و هیچ‌کس نمی‌دانست اشک‌هایش برای مجنون است.")]),
    "p7s3f": (2.3, [("Ibn Salam was a kind man.", "ابن‌سلام مردِ مهربانی بود."), ("May he rest in peace.", "خدا رحمتش کند.")]),
    "p7s4b": (2.8, [("The leaves turned yellow and fell…", "برگ‌ها زرد شدند و ریختند…"), ("…and Leyli grew weaker every day.", "…و لیلی هر روز ضعیف‌تر شد.")]),
    "p7s4c": (3.0, [("Leyli, my daughter, you're so pale.", "لیلی، دخترم، چقدر رنگت پریده."), ("Come inside. It's cold.", "بیا تو. هوا سرد است.")]),
    "p7s5d": (1.6, [("I love Majnun.", "من مجنون را دوست دارم."), ("I have loved him since we were children.", "از بچگی دوستش داشته‌ام.")]),
    "p7s5f": (1.35, [("Don't cry, Mother.", "گریه نکن، مادر."), ("Just promise me one thing.", "فقط یک قول به من بده.")]),
}

ev = []
for i, ((lid, t), e) in enumerate(zip(LINES, sub_events(LINES))):
    if lid in SPLITS:
        cut, ((en1, fa1), (en2, fa2)) = SPLITS[lid]
        end = t + DUR[lid] + 0.45
        if i + 1 < len(LINES):
            end = min(end, LINES[i + 1][1] - 0.05)
        end = min(end, TITLE[0] - 0.1) if t < TITLE[0] else end
        ev += split_line([(t, t + cut - 0.05, en1, fa1), (t + cut, end, en2, fa2)])
    else:
        ev.append(off_cards(e))
ev.append(caption(11.6, 15.4, "Leyli's tent", "چادرِ لیلی", y=330))
ev.append(caption(43.4, 47.2, "Leyli's garden, in autumn", "باغِ لیلی، پاییز", y=330))
ev.append(caption(105.6, 109.4, "The desert, that night", "بیابان، همان شب", y=330))
write(f"{OUT}/p07.ass", ev)
print(len(ev), "events")
