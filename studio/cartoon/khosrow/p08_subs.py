"""Subtitles and place captions of part 8 -> build/khosrow/out/p08.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p08_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.8, 15.8, "Mada'in · the king's palace", "مدائن · کاخِ شاه"), (28.0, 32.0, "Mount Bisotun", "کوهِ بیستون"),
            (62.8, 66.8, "Shirin's palace", "قصرِ شیرین"), (87.4, 91.4, "Mada'in", "مدائن")]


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
    "p8s3a": ([2.36], [("Khosrow's men found an old woman…", "مردانِ خسرو پیرزنی پیدا کردند…"), ("…who would say anything for gold.", "…که برای طلا هر حرفی می‌زد.")]),
    "p8s3c": ([1.3], [("Go to Bisotun.", "به بیستون برو."), ("Tell the stone-cutter… that Shirin is dead.", "به آن سنگ‌تراش بگو… که شیرین مرده است.")]),
    "p8s4a": ([2.68], [("The old woman climbed the mountain, slowly…", "پیرزن آهسته از کوه بالا رفت…"), ("…with her stick.", "…با عصایش.")]),
    "p8s4d": ([2.27], [("Shirin? Haven't you heard?", "شیرین؟ مگر نشنیده‌ای؟"), ("Shirin is dead.", "شیرین مرده است.")]),
    "p8s4f": ([2.06], [("Farhad's pick fell from his hand…", "کلنگ از دستِ فرهاد افتاد…"), ("…and the mountain went silent.", "…و کوه خاموش شد.")]),
    "p8s4g": ([2.43], [("And there, on Bisotun…", "و همان‌جا، روی بیستون…"), ("…Farhad's story came to an end.", "…داستانِ فرهاد به پایان رسید.")]),
    "p8s5a": ([3.0], [("My queen… the stone-cutter, Farhad…", "ملکه‌ی من… فرهادِ سنگ‌تراش…"), ("…is gone.", "…دیگر نیست.")]),
    "p8s5b": ([1.55], [("He gave me everything…", "او همه چیزش را به من داد…"), ("…and I gave him nothing.", "…و من هیچ چیز به او ندادم.")]),
    "p8s5d": ([2.17], [("I hear your stone-cutter is gone.", "شنیده‌ام سنگ‌تراشت رفته."),
                       ("Don't cry for him… the world is full of stone-cutters.", "برایش گریه نکن… دنیا پر از سنگ‌تراش است.")]),
    "p8s6a": ([2.83], [("Not long after, in Mada'in…", "چندی بعد، در مدائن…"), ("…Queen Maryam fell ill… and passed away.", "…ملکه مریم بیمار شد… و از دنیا رفت.")]),
    "p8s6c": ([1.24], [("I hear your queen is gone.", "شنیده‌ام ملکه‌ات رفته."), ("Don't cry for her… the world is full of queens.", "برایش گریه نکن… دنیا پر از ملکه است.")]),
    "p8s6d": ([1.02], [("My own words…", "حرف‌های خودم…"), ("…she sent my own words back to me.", "…حرف‌های خودم را برایم پس فرستاده.")]),
    "p8s6e": ([1.45], [("And one snowy night…", "و یک شبِ برفی…"), ("…Khosrow rode to Shirin's palace.", "…خسرو به سوی قصرِ شیرین تاخت.")]),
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
write(f"{OUT}/p08.ass", ev)
print(len(ev), "events")
