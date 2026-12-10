"""Subtitles and place captions of part 1 -> build/mahpishani/out/p01.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p01_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(12.0, 16.0, "An old town in Iran", "شهری قدیمی در ایران"), (33.8, 37.8, "The maktab, a school for girls", "مکتب‌خانه‌ی دخترانه")]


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
    "p1s3a": ([3.0], [("Once upon a time, in an old town, there lived a weaver…", "روزی روزگاری، در شهری قدیمی، بافنده‌ای زندگی می‌کرد…"),
                      ("…his kind wife… and their little girl.", "…با همسرِ مهربانش… و دخترِ کوچکشان.")]),
    "p1s4a": ([2.0], [("Every morning, she went to the maktab…", "هر صبح، او به مکتب می‌رفت…"),
                      ("…the little school of Molla Baji.", "…مکتب‌خانه‌ی کوچکِ ملاباجی.")]),
    "p1s4f": ([1.06], [("Tell me, sweetie…", "بگو ببینم، شیرینم…"), ("…does your mother give you sweets like these?", "…مادرت هم از این نقل‌ها به تو می‌دهد؟")]),
    "p1s4h": ([1.17], [("Bread? Poor thing!", "نان؟ طفلکی!"), ("If I were your mother, I'd give you honey every day.", "اگر من مادرت بودم، هر روز به تو عسل می‌دادم.")]),
    "p1s5d": ([2.3], [("Tonight, ask your mother for vinegar…", "امشب، از مادرت سرکه بخواه…"), ("…from the big jar.", "…از آن خمره‌ی بزرگ.")]),
    "p1s5e": ([2.04], [("When she leans over the jar, shout 'Boo!'", "وقتی روی خمره خم شد، بگو «پخ!»"), ("…and close the lid.", "…و درش را ببند.")]),
    "p1s5g": ([1.15], [("Then count to forty.", "بعد تا چهل بشمار."), ("Forty is a magic number!", "چهل عددِ جادویی است!")]),
    "p1s6a": ([1.6], [("Mother, can I have some vinegar?", "مادر، کمی سرکه به من می‌دهی؟"), ("From the big jar?", "از خمره‌ی بزرگ؟")]),
    "p1s6b": ([1.9], [("Vinegar? At this hour?", "سرکه؟ این وقتِ شب؟"), ("All right, my moon. Bring the lamp.", "باشد، ماهِ من. چراغ را بیاور.")]),
    "p1s6g": ([1.59], [("But her mother didn't answer.", "امّا مادرش جوابی نداد."), ("The jar was quiet… and her mother was gone.", "خمره ساکت بود… و مادرش ناپدید شده بود.")]),
    "p1s7a": ([1.23, 3.43], [("The weaver was lonely.", "بافنده تنها شده بود."), ("And every day, Molla Baji came…", "و هر روز، ملاباجی می‌آمد…"),
                             ("…with honey and sweet words.", "…با عسل و حرف‌های شیرین.")]),
    "p1s7b": ([1.11], [("Your house needs a wife.", "خانه‌ات زن می‌خواهد."), ("And your girl needs a mother.", "دخترت هم مادر.")]),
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
