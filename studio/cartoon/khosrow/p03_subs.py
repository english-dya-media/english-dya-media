"""Subtitles and place captions of part 3 -> build/khosrow/out/p03.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p03_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.4, 15.4, "Mada'in", "مدائن"), (36.2, 40.0, "The road to Mada'in", "راهِ مدائن"), (82.8, 86.6, "Armenia", "ارمنستان")]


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
    "p3s3a": ([1.15], [("In Mada'in…", "در مدائن…"), ("…jealous men told the king lies about his son.", "…مردانی حسود درباره‌ی پسرِ شاه به او دروغ گفتند.")]),
    "p3s3b": ([0.65], [("My king…", "پادشاها…"), ("…the prince wants your throne!", "…شاهزاده تختِ شما را می‌خواهد!")]),
    "p3s3c": ([1.05], [("My own son?", "پسرِ خودم؟"), ("Bring him to me!", "او را پیشِ من بیاورید!")]),
    "p3s3d": ([2.5], [("Prince, your father is angry.", "شاهزاده، پدرت خشمگین است."), ("Leave the city tonight.", "امشب از شهر برو.")]),
    "p3s3e": ([1.32], [("Then I'll go to Armenia…", "پس به ارمنستان می‌روم…"), ("…to Shirin.", "…پیشِ شیرین.")]),
    "p3s3f": ([2.9], [("If a girl comes here on a black horse…", "اگر دختری سوار بر اسبی سیاه به اینجا آمد…"), ("…take care of her.", "…از او مراقبت کنید.")]),
    "p3s4a": ([2.38], [("Shirin rode for many days.", "شیرین روزهای زیادی اسب راند."),
                       ("Tired and dusty, she stopped at a spring.", "خسته و خاک‌آلود، کنارِ چشمه‌ای ایستاد.")]),
    "p3s4b": ([1.65], [("Rest, Shabdiz.", "استراحت کن، شبدیز."), ("Drink… we're almost there.", "آب بخور… دیگر نزدیکیم.")]),
    "p3s4c": ([1.2], [("At that moment…", "در همان لحظه…"), ("…a young rider came down the hill…", "…سوارِ جوانی از تپه پایین آمد…")]),
    "p3s4d": ([0.92], [("Who is she…?", "او کیست…؟"), ("She's like the moon in the water.", "مثلِ ماه است در آب.")]),
    "p3s4e": ([0.97], [("Their eyes met…", "نگاهشان به هم افتاد…"), ("…but neither knew who the other was.", "…ولی هیچ‌کدام نمی‌دانست دیگری کیست.")]),
    "p3s4f": ([2.35], [("A stranger! Quick, Shabdiz…", "یک غریبه! زود باش، شبدیز…"), ("…let's go!", "…برویم!")]),
    "p3s5b": ([1.84, 3.1], [("Welcome, lady.", "خوش آمدید، بانو."), ("The prince told us about you…", "شاهزاده درباره‌ی شما به ما گفته بود…"),
                            ("…but he has gone away.", "…ولی او رفته است.")]),
    "p3s5e": ([1.02], [("To Armenia…?", "به ارمنستان…؟"), ("And I came all the way here!", "و من این همه راه را تا اینجا آمدم!")]),
    "p3s5g": ([2.5], [("Welcome, Prince of Iran.", "خوش آمدی، شاهزاده‌ی ایران."), ("My home is your home.", "خانه‌ی من خانه‌ی توست.")]),
    "p3s5h": ([1.6], [("Thank you, my queen.", "سپاسگزارم، ملکه."), ("But… where is Shirin?", "ولی… شیرین کجاست؟")]),
    "p3s5i": ([2.08], [("She rode away on Shabdiz…", "سوار بر شبدیز رفت…"), ("…and nobody knows where.", "…و هیچ‌کس نمی‌داند کجا.")]),
    "p3s6a": ([0.78, 2.82], [("My prince!", "شاهزاده‌ی من!"), ("The girl at the spring…", "آن دخترِ کنارِ چشمه…"), ("…was Shirin!", "…شیرین بود!")]),
    "p3s6b": ([0.78], [("Shirin?!", "شیرین؟!"), ("And I let her go…", "و من گذاشتم برود…")]),
    "p3s6c": ([1.75], [("She's in Mada'in now…", "او حالا در مدائن است…"), ("…in your palace.", "…در کاخِ تو.")]),
    "p3s6d": ([2.62], [("Then bring her back to me, Shapur.", "پس او را پیشِ من برگردان، شاپور."), ("Go!", "برو!")]),
    "p3s6e": ([1.2], [("Prince Khosrow!", "شاهزاده خسرو!"), ("Your father, the king… is dead.", "پدرتان، پادشاه… درگذشت.")]),
    "p3s6f": ([1.35], [("Iran needs a king.", "ایران پادشاه می‌خواهد."), ("Come back to Mada'in!", "به مدائن برگردید!")]),
    "p3s6h": ([2.98], [("So Khosrow rode back to Mada'in to be king…", "پس خسرو برای پادشاهی به مدائن برگشت…"),
                       ("…and once again, he missed Shirin.", "…و باز هم، شیرین را ندید.")]),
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
        ev += split_line([(bounds[k] if k == 0 else bounds[k], (bounds[k + 1] - 0.05) if k + 1 < len(texts) else bounds[k + 1], en, fa)
                          for k, (en, fa) in enumerate(texts)])
    else:
        ev.append(off_cards(e))
for t0, t1, en, fa in CAPTIONS:
    ev.append(caption(t0, t1, en, fa, y=330))
write(f"{OUT}/p03.ass", ev)
print(len(ev), "events")
