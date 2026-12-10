"""Subtitles and place captions of part 3 -> build/hasan/out/p03.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p03_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(16.8, 20.4, "The tower room", "اتاقِ بالای برج"), (99.6, 103.4, "The great plane tree", "درختِ چنارِ کهن")]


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
    "p3s3a": ([1.4], [("When the div went out to hunt,", "وقتی دیو به شکار رفت،"),
                      ("Hasan climbed the long stair… up to the tower.", "حسن از آن پله‌های بلند بالا رفت… تا بالای برج.")]),
    "p3s3e": ([2.05], [("The div stole me from my father's garden…", "دیو مرا از باغِ پدرم دزدید…"), ("…a year ago.", "…یک سال پیش.")]),
    "p3s3f": ([2.2], [("Chehel Gis… Forty Braids?", "چهل‌گیس؟ یعنی چهل‌تا گیس؟"), ("Did you count them?", "شمرده‌ای؟")]),
    "p3s3i": ([1.1], [("No sword can hurt him.", "هیچ شمشیری به او کارگر نیست."),
                      ("Many heroes tried… and ran away!", "خیلی از پهلوان‌ها امتحان کردند… و فرار کردند!")]),
    "p3s3j": ([2.0], [("His life isn't in his body…", "جانش در تنش نیست…"), ("…It's in a glass bottle!", "…در یک شیشه است!")]),
    "p3s3m": ([1.2], [("Then he'll tell you…", "پس به تو می‌گوید…"), ("…if you ask him sweetly!", "…اگر با زبانِ خوش بپرسی!")]),
    "p3s4d": ([0.98], [("But I'm afraid.", "ولی می‌ترسم."), ("What if someone finds your glass bottle?", "اگر کسی شیشه‌ی عمرت را پیدا کند چه؟")]),
    "p3s4f": ([1.5], [("It's in a little box…", "در یک صندوقچه است…"),
                      ("…under the roots of the big plane tree!", "…زیرِ ریشه‌های درختِ چنارِ بزرگ!")]),
    "p3s4i": ([2.45], [("Tonight I hunt in the far mountains.", "امشب در کوه‌های دور شکار می‌کنم."),
                       ("I'll be back at sunrise!", "طلوعِ آفتاب برمی‌گردم!")]),
    "p3s5a": ([1.85], [("That night, when the div was gone,", "آن شب، وقتی دیو رفت،"),
                       ("Hasan took a shovel… and ran to the plane tree.", "حسن یک بیل برداشت… و به طرفِ درختِ چنار دوید.")]),
    "p3s5b": ([1.2], [("Dig, Hasan, dig!", "بکن، حسن، بکن!"), ("If Mother could see me now…", "کاش مادرم الان مرا می‌دید…")]),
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
write(f"{OUT}/p03.ass", ev)
print(len(ev), "events")
