"""Subtitles and place captions of part 2 -> build/mahpishani/out/p02.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p02_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(43.7, 47.7, "The meadow by the stream", "چمنزارِ کنارِ نهر")]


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
    "p2s3a": ([2.0], [("No one else could hear the cow speak…", "هیچ‌کس دیگر صدای گاو را نمی‌شنید…"), ("…only the girl.", "…جز دختر.")]),
    "p2s3f": ([1.55], [("Her father saw everything…", "پدرش همه‌چیز را می‌دید…"), ("…but he said nothing.", "…امّا چیزی نمی‌گفت.")]),
    "p2s3g": ([1.8], [("Now take that yellow cow to the meadow…", "حالا آن گاوِ زرد را به چمنزار ببر…"),
                      ("…and spin all this cotton.", "…و همه‌ی این پنبه‌ها را بریس.")]),
    "p2s3i": ([1.4], [("All of it, before sunset!", "همه‌اش را، تا غروب!"), ("No thread, no supper!", "نخ نیاوری، شام نداری!")]),
    "p2s4a": ([1.1], [("So every day…", "پس هر روز…"), ("…the girl took the cow to the meadow by the stream.", "…دختر گاو را به چمنزارِ کنارِ نهر می‌برد.")]),
    "p2s4c": ([1.27], [("Don't cry, my moon.", "گریه نکن، ماهِ من."), ("Put the cotton in my mouth.", "پنبه را بگذار توی دهانم.")]),
    "p2s4e": ([1.0], [("Thread! Look…", "نخ! نگاه کن…"), ("…fine white thread!", "…نخِ سفیدِ نازک!")]),
    "p2s4f": ([1.42], [("Take the thread, my moon.", "نخ را بگیر، ماهِ من."), ("And tell no one.", "و به هیچ‌کس نگو.")]),
    "p2s4g": ([0.95], [("By sunset…", "تا غروب…"), ("…the mountain of cotton was all thread.", "…آن کوهِ پنبه همه نخ شده بود.")]),
    "p2s5d": ([0.8], [("Then tomorrow…", "پس فردا…"), ("…you will spin twice as much.", "…دو برابر می‌ریسی.")]),
    "p2s6e": ([1.45], [("Be careful, my moon!", "مواظب باش، ماهِ من!"), ("That well is very deep.", "آن چاه خیلی عمیق است.")]),
    "p2s7a": ([1.35], [("At the bottom of the well…", "تهِ چاه…"), ("…there was no water… only a little door.", "…آبی نبود… فقط یک درِ کوچک.")]),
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
