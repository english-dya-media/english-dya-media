"""Subtitles and place captions of part 6 -> build/khosrow/out/p06.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p06_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(52.0, 56.0, "The hills near Shirin's palace", "تپه‌های نزدیکِ کاخِ شیرین"), (105.2, 109.2, "Mada'in · the bazaar", "مدائن · بازار")]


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
    "p6s3a": ([2.56], [("A few days later, Shapur came back…", "چند روز بعد، شاپور برگشت…"), ("…with his old friend, Farhad.", "…با دوستِ قدیمی‌اش، فرهاد.")]),
    "p6s3b": ([2.58], [("Farhad was as tall as a cypress…", "فرهاد به بلندیِ سرو بود…"), ("…and as strong as a mountain.", "…و به نیرومندیِ کوه.")]),
    "p6s3c": ([2.83, 5.1], [("My queen, this is Farhad.", "ملکه‌ی من، این فرهاد است."), ("We learned our art together…", "ما هنرمان را با هم…"),
                            ("…from the masters of China.", "…از استادانِ چین آموختیم.")]),
    "p6s3e": ([2.59, 5.07], [("Welcome, Master Farhad.", "خوش آمدی، استاد فرهاد."), ("Can you cut a channel through the rocks…", "می‌توانی جویی از میانِ صخره‌ها بکَنی…"),
                             ("…to bring my milk here?", "…تا شیرم به اینجا برسد؟")]),
    "p6s3g": ([1.47], [("Forgive me, my queen…", "مرا ببخش، ملکه‌ی من…"), ("…I heard only your voice.", "…من فقط صدای تو را شنیدم.")]),
    "p6s3h": ([2.16], [("But yes, I will do it.", "ولی بله، این کار را می‌کنم."), ("Give me one month.", "یک ماه به من فرصت بده.")]),
    "p6s4a": ([2.27], [("Farhad went up into the hills…", "فرهاد به تپه‌ها رفت…"), ("…and began to cut the rock.", "…و کندنِ صخره را شروع کرد.")]),
    "p6s5a": ([3.21], [("Master Farhad, you did it in one month!", "استاد فرهاد، در یک ماه تمامش کردی!"),
                       ("No one else could do this.", "هیچ‌کسِ دیگری از پسِ این کار برنمی‌آمد.")]),
    "p6s5b": ([2.13], [("Please, take my earrings…", "لطفاً گوشواره‌هایم را بگیر…"), ("…as my thanks.", "…به رسمِ تشکر.")]),
    "p6s5d": ([2.48], [("He laid the earrings at her feet…", "گوشواره‌ها را پیشِ پایش گذاشت…"), ("…and walked away into the mountains.", "…و رو به کوه‌ها رفت.")]),
    "p6s5e": ([3.39], [("From that day, he wandered the mountains…", "از آن روز، در کوه‌ها سرگردان بود…"),
                       ("…calling her name to the wind.", "…و نامِ او را به باد می‌سپرد.")]),
    "p6s6a": ([2.44], [("Have you heard? Farhad the stone-cutter…", "شنیدی؟ فرهادِ سنگ‌تراش…"), ("…loves Queen Shirin!", "…عاشقِ ملکه شیرین شده!")]),
    "p6s6b": ([2.17], [("They say he calls her name to the mountains…", "می‌گویند نامِ او را در کوه‌ها فریاد می‌زند…"), ("…day and night.", "…شب و روز.")]),
    "p6s6c": ([1.99], [("My king… the whole city is talking.", "شاها… همه‌ی شهر از آن حرف می‌زنند."),
                       ("A stone-cutter is in love with Shirin.", "یک سنگ‌تراش عاشقِ شیرین شده.")]),
    "p6s6d": ([1.17], [("A stone-cutter…?", "یک سنگ‌تراش…؟"), ("…In love with Shirin?", "…عاشقِ شیرین؟")]),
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
write(f"{OUT}/p06.ass", ev)
print(len(ev), "events")
