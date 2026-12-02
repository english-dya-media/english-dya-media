"""Subtitles and place captions of part 10 -> build/khosrow/out/p10.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p10_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.4, 15.4, "Mada'in · the king's palace", "مدائن · کاخِ شاه"), (29.1, 33.1, "The prison tower", "برجِ زندان"),
            (86.3, 89.3, "Khosrow's tomb", "آرامگاهِ خسرو"), (97.4, 101.4, "Mount Bisotun · Kermanshah", "کوهِ بیستون · کرمانشاه")]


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
    "p10s3a": ([4.82], [("Prince Shiruyeh wanted his father's throne…", "شاهزاده شیرویه تختِ پدرش را می‌خواست…"),
                        ("…and one night, his men took the palace.", "…و یک شب، مردانش کاخ را گرفتند.")]),
    "p10s3c": ([1.18], [("I am the king now.", "حالا من پادشاهم."), ("Take him to the prison.", "او را به زندان ببرید.")]),
    "p10s3d": ([1.41], [("Then take me too.", "پس مرا هم ببرید."), ("Where he goes, I go.", "هر جا او برود، من هم می‌روم.")]),
    "p10s3e": ([2.74], [("So the great king was locked in a dark prison…", "و این‌گونه، شاهِ بزرگ در زندانی تاریک حبس شد…"),
                        ("…and Shirin stayed beside him.", "…و شیرین کنارش ماند.")]),
    "p10s4a": ([1.82], [("You could be free, Shirin.", "تو می‌توانستی آزاد باشی، شیرین."), ("Why do you stay here?", "چرا این‌جا می‌مانی؟")]),
    "p10s4b": ([3.42], [("Once, on a snowy night…", "یک بار، در یک شبِ برفی…"), ("…I closed my gate to you.", "…دروازه‌ام را به رویت بستم.")]),
    "p10s4d": ([3.56], [("My grandfather promised me four gifts…", "پدربزرگم چهار هدیه به من وعده داده بود…"),
                        ("…and you were the best one.", "…و تو بهترینشان بودی.")]),
    "p10s4h": ([1.22], [("And you were my gift.", "و تو هم هدیه‌ی من بودی."), ("Sleep now, Khosrow… I'm here.", "حالا بخواب، خسرو… من کنارت هستم.")]),
    "p10s4e": ([2.93], [("That night, as they slept…", "آن شب، وقتی خواب بودند…"), ("…a dark shadow came through the door…", "…سایه‌ای تاریک از در وارد شد…")]),
    "p10s4g": ([2.38], [("In the morning, Shirin was alone.", "صبح که شد، شیرین تنها بود."), ("Khosrow was gone.", "خسرو رفته بود.")]),
    "p10s5a": ([2.25], [("Shirin, my father is gone.", "شیرین، پدرم رفته."), ("Now you will be my queen.", "حالا تو ملکه‌ی من می‌شوی.")]),
    "p10s5b": ([2.78], [("First, let me go to Khosrow's tomb…", "اول بگذار به آرامگاهِ خسرو بروم…"), ("…to say goodbye.", "…تا با او خداحافظی کنم.")]),
    "p10s5d": ([2.58], [("Shirin gave all her gold to the poor…", "شیرین همه‌ی طلاهایش را به فقیران بخشید…"),
                        ("…and went to the tomb in her finest clothes.", "…و با بهترین لباسش به آرامگاه رفت.")]),
    "p10s5e": ([1.17], [("She went inside…", "به درون رفت…"), ("…and the door closed behind her.", "…و در پشتِ سرش بسته شد.")]),
    "p10s6c": ([2.94, 5.33], [("This was the story of Khosrow and Shirin…", "این داستانِ خسرو و شیرین بود…"),
                              ("…as the poet Nizami told it…", "…همان‌طور که نظامیِ شاعر سروده است…"),
                              ("…more than eight hundred years ago.", "…بیش از هشتصد سال پیش.")]),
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
write(f"{OUT}/p10.ass", ev)
print(len(ev), "events")
