"""Subtitles and place captions of part 9 -> build/khosrow/out/p09.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p09_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.2, 15.2, "Shirin's palace · a winter night", "قصرِ شیرین · یک شبِ زمستانی"), (69.0, 73.0, "Khosrow's camp", "اردوگاهِ خسرو"),
            (103.4, 107.4, "Mada'in", "مدائن"), (123.6, 127.6, "Mada'in · years later", "مدائن · سال‌ها بعد")]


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
    "p9s3a": ([1.94], [("Shirin saw Khosrow riding through the snow…", "شیرین دید که خسرو از میانِ برف می‌آید…"),
                       ("…and she closed her gate.", "…و دروازه‌اش را بست.")]),
    "p9s3d": ([2.34], [("It's cold, and the snow is deep.", "هوا سرد است و برف سنگین."), ("Let me in.", "بگذار بیایم تو.")]),
    "p9s3e": ([2.56], [("You married Maryam…", "تو با مریم ازدواج کردی…"), ("…and then you found Shakar, in Isfahan.", "…و بعد هم شکر را در اصفهان پیدا کردی.")]),
    "p9s3h": ([2.24], [("Then don't come to me in secret…", "پس پنهانی سراغم نیا…"), ("…like a thief.", "…مثلِ یک دزد.")]),
    "p9s3j": ([1.74], [("I am the king!", "من پادشاهم!"), ("No gate is closed to me!", "هیچ دروازه‌ای به رویم بسته نیست!")]),
    "p9s3m": ([1.78], [("Khosrow rode away in anger…", "خسرو با خشم رفت…"), ("…and Shirin cried until morning.", "…و شیرین تا صبح گریه کرد.")]),
    "p9s4a": ([1.43], [("Shirin couldn't sleep.", "شیرین خوابش نمی‌برد."), ("In secret, she rode after him to his camp.", "پنهانی، به دنبالش تا اردوگاهش رفت.")]),
    "p9s4b": ([4.09], [("In the king's tent, his musician Barbad…", "در خیمه‌ی شاه، نوازنده‌اش باربد…"),
                       ("…played the song of Khosrow's heart…", "…آهنگِ دلِ خسرو را نواخت…")]),
    "p9s4c": ([3.43], [("…and close by, Nakisa answered…", "…و همان نزدیکی، نکیسا جواب داد…"), ("…with the song of Shirin's heart.", "…با آهنگِ دلِ شیرین.")]),
    "p9s4f": ([3.27], [("Forgive me. I'll come to you as a husband…", "مرا ببخش. مثلِ یک همسر به سراغت می‌آیم…"),
                       ("…before the whole world.", "…در برابرِ همه‌ی دنیا.")]),
    "p9s5a": ([2.6, 4.9], [("So in Mada'in, Khosrow and Shirin…", "و این‌گونه در مدائن، خسرو و شیرین…"), ("…were married at last…", "…سرانجام با هم ازدواج کردند…"),
                           ("…and the whole city celebrated.", "…و همه‌ی شهر جشن گرفت.")]),
    "p9s5b": ([1.71], [("Shirin was the queen now…", "حالا شیرین ملکه بود…"), ("…and the king's wisest adviser.", "…و داناترین مشاورِ شاه.")]),
    "p9s5c": ([2.1], [("Listen to your people, Khosrow.", "به مردمت گوش بده، خسرو."), ("A fair king is never forgotten.", "پادشاهِ عادل هرگز فراموش نمی‌شود.")]),
    "p9s6a": ([1.97, 3.64], [("Years passed.", "سال‌ها گذشت."), ("But in the dark corners of the palace…", "اما در گوشه‌های تاریکِ کاخ…"),
                             ("…someone was watching.", "…کسی تماشا می‌کرد.")]),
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
write(f"{OUT}/p09.ass", ev)
print(len(ev), "events")
