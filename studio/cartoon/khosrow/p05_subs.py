"""Subtitles and place captions of part 5 -> build/khosrow/out/p05.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p05_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(15.8, 19.8, "Rome", "روم"), (64.2, 68.2, "Armenia", "ارمنستان"), (89.8, 93.8, "Near Mada'in", "نزدیکِ مدائن")]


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
    "p5s3a": ([2.15], [("Khosrow rode west for many weeks…", "خسرو هفته‌ها به سوی غرب اسب راند…"), ("…to Rome.", "…تا به روم رسید.")]),
    "p5s3b": ([1.62], [("So Bahram took your throne?", "پس بهرام تختت را گرفته؟"), ("I will give you an army.", "به تو سپاه می‌دهم.")]),
    "p5s3c": ([1.03], [("And one more gift…", "و یک هدیه‌ی دیگر…"), ("…my daughter, Maryam.", "…دخترم، مریم.")]),
    "p5s3e": ([1.49], [("Promise me, Khosrow…", "به من قول بده، خسرو…"), ("…no other wife. Ever.", "…هیچ همسرِ دیگری نگیری. هرگز.")]),
    "p5s3g": ([1.04], [("But in his heart…", "اما در دلش…"), ("…he was thinking of Shirin.", "…به شیرین فکر می‌کرد.")]),
    "p5s4a": ([1.36], [("With the Roman army…", "با سپاهِ روم…"), ("…Khosrow marched back to Iran.", "…خسرو به ایران برگشت.")]),
    "p5s4b": ([1.31, 2.35], [("Soldiers of Iran!", "سربازانِ ایران!"), ("I am your king.", "من شاهِ شما هستم."), ("Come back to me!", "به سوی من برگردید!")]),
    "p5s4c": ([3.44], [("One by one, Bahram's soldiers came back to their king…", "یکی‌یکی، سربازانِ بهرام نزدِ شاهشان برگشتند…"),
                       ("…and Bahram fled to the east.", "…و بهرام به شرق گریخت.")]),
    "p5s4d": ([1.51], [("Khosrow was king again…", "خسرو دوباره شاه شد…"), ("…and Maryam was his queen.", "…و مریم ملکه‌اش.")]),
    "p5s5a": ([1.32], [("In Armenia…", "در ارمنستان…"), ("…old Mahin Banu passed away…", "…مهین‌بانوی پیر از دنیا رفت…")]),
    "p5s5c": ([2.29], [("My queen, news from Mada'in.", "ملکه‌ی من، از مدائن خبر آمده."), ("Khosrow is king again…", "خسرو دوباره شاه شده…")]),
    "p5s5e": ([1.02], [("Married…?", "ازدواج کرده…؟"), ("So he has forgotten me.", "پس مرا فراموش کرده.")]),
    "p5s5f": ([1.52], [("I will leave Armenia…", "از ارمنستان می‌روم…"),
                       ("…and live near him, even if he never comes.", "…و نزدیکِ او زندگی می‌کنم، حتی اگر هرگز سراغم نیاید.")]),
    "p5s6a": ([3.56], [("So Shirin came to live alone near Mada'in…", "پس شیرین تنها، نزدیکِ مدائن، ساکن شد…"),
                       ("…in a small palace on a hot, dry plain.", "…در کاخی کوچک در دشتی گرم و خشک.")]),
    "p5s6b": ([5.08], [("Shapur, my shepherds bring me milk from the far hills every day.", "شاپور، چوپان‌هایم هر روز از تپه‌های دور برایم شیر می‌آورند."),
                       ("It's so far!", "راه خیلی دور است!")]),
    "p5s6c": ([3.0], [("Then we need a stone channel…", "پس یک جوی سنگی لازم داریم…"), ("…from the hills to your palace.", "…از تپه‌ها تا کاخِ تو.")]),
    "p5s6d": ([1.2], [("Through the rocks?", "از میانِ صخره‌ها؟"), ("Who can cut stone like that?", "چه کسی می‌تواند این‌طور سنگ ببُرد؟")]),
    "p5s6e": ([2.97], [("I know a man who cuts stone like wax.", "مردی را می‌شناسم که سنگ را مثلِ موم می‌بُرد."), ("His name is Farhad.", "اسمش فرهاد است.")]),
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
write(f"{OUT}/p05.ass", ev)
print(len(ev), "events")
