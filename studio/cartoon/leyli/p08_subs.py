"""Subtitles and place captions of part 8 -> build/leyli/out/p08.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p08_audio import LINES, S, END_CARD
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
    "p8s1a": (1.32, [("I'm here, Leyli.", "من این‌جا هستم، لیلی."), ("Don't be afraid of the dark.", "از تاریکی نترس.")]),
    "p8s3a": (2.6, [("One morning, Majnun's old friend Zayd…", "یک روز صبح، زید، دوستِ قدیمیِ مجنون…"),
                    ("…came to him in the desert.", "…در بیابان پیشش آمد.")]),
    "p8s3b": (1.8, [("Zayd! My friend!", "زید! دوستِ من!"), ("Why is your face so sad?", "چرا این‌قدر غمگینی؟")]),
    "p8s3c": (1.2, [("Majnun…", "مجنون…"), ("…I don't know how to tell you this.", "…نمی‌دانم این را چطور به تو بگویم.")]),
    "p8s3d": (1.4, [("Leyli was very sick…", "لیلی خیلی بیمار بود…"), ("…and three nights ago, she died.", "…و سه شب پیش، از دنیا رفت.")]),
    "p8s3e": (3.2, [("That night, the moon was so sad…", "آن شب، ماه خیلی غمگین بود…"), ("…Now I know why.", "…حالا می‌فهمم چرا.")]),
    "p8s4a": (2.4, [("So Majnun walked to her grave…", "پس مجنون به سوی مزارِ لیلی رفت…"),
                    ("…and his gazelles walked with him.", "…و آهوهایش هم همراهش رفتند.")]),
    "p8s5b": (1.37, [("You must be Majnun.", "تو باید مجنون باشی."), ("She said you would come.", "گفته بود که می‌آیی.")]),
    "p8s5c": (1.12, [("Before she died…", "پیش از مرگش…"), ("…she asked me to tell you something.", "…از من خواست چیزی به تو بگویم.")]),
    "p8s5f": (1.4, [("Come home with me, Majnun.", "با من به خانه بیا، مجنون."), ("It's getting dark.", "هوا دارد تاریک می‌شود.")]),
    "p8s5g": (1.14, [("Go home, my friend.", "تو برو خانه، دوستِ من."), ("I'm staying here with her.", "من این‌جا پیشِ او می‌مانم.")]),
    "p8s6a": (2.85, [("Every day, I wrote your name in the sand…", "هر روز نامت را روی شن نوشتم…"),
                     ("…and every day, the wind took it away.", "…و هر روز، باد آن را با خود برد.")]),
    "p8s6b": (2.0, [("I'm tired, Leyli.", "خسته‌ام، لیلی."), ("Let me sleep here… beside you.", "بگذار این‌جا بخوابم… کنارِ تو.")]),
    "p8s6c": (1.58, [("He closed his eyes…", "چشم‌هایش را بست…"), ("…and he never opened them again.", "…و دیگر هرگز آن‌ها را باز نکرد.")]),
    "p8s6d": (3.0, [("For many days, his gazelles kept watch…", "تا روزهای زیادی، آهوهایش از او نگهبانی کردند…"),
                    ("…and let no one come near.", "…و نگذاشتند کسی نزدیک شود.")]),
    "p8s8a": (2.3, [("That night, Zayd saw them in a dream…", "آن شب، زید آن دو را در خواب دید…"),
                    ("…in a garden full of light.", "…در باغی پر از نور.")]),
    "p8s8d": (1.43, [("Their lives were short…", "عمرشان کوتاه بود…"),
                     ("…but their love has lived for more than a thousand years.", "…اما عشقشان بیش از هزار سال است که زنده مانده.")]),
}

ev = []
for i, ((lid, t), e) in enumerate(zip(LINES, sub_events(LINES))):
    if lid in SPLITS:
        cut, ((en1, fa1), (en2, fa2)) = SPLITS[lid]
        end = t + DUR[lid] + 0.45
        if i + 1 < len(LINES):
            end = min(end, LINES[i + 1][1] - 0.05)
        end = min(end, TITLE[0] - 0.1) if t < TITLE[0] else end
        end = min(end, END_CARD - 0.1) if t < END_CARD else end
        ev += split_line([(t, t + cut - 0.05, en1, fa1), (t + cut, end, en2, fa2)])
    else:
        ev.append(off_cards(e))
ev.append(caption(11.6, 15.4, "The desert", "بیابان", y=330))
ev.append(caption(51.4, 55.2, "Leyli's grave", "مزارِ لیلی", y=330))
ev.append(caption(122.0, 125.8, "Zayd's dream", "خوابِ زید", y=330))
write(f"{OUT}/p08.ass", ev)
print(len(ev), "events")
