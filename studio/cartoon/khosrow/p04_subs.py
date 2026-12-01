"""Subtitles and place captions of part 4 -> build/khosrow/out/p04.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p04_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(11.2, 15.2, "Mada'in", "مدائن"), (49.6, 53.6, "Armenia", "ارمنستان")]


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
    "p4s3a": ([0.95], [("In Mada'in…", "در مدائن…"), ("…Khosrow was crowned King of Iran.", "…خسرو تاج بر سر گذاشت و شاهِ ایران شد.")]),
    "p4s3b": ([2.96], [("But the great general Bahram Chubin…", "اما سردارِ بزرگ، بهرامِ چوبین…"),
                       ("…wanted the throne for himself.", "…تخت را برای خودش می‌خواست.")]),
    "p4s3c": ([1.75, 2.85], [("Khosrow is just a boy.", "خسرو فقط یک پسربچه است."), ("The army is with me…", "سپاه با من است…"),
                             ("…and soon, the throne!", "…و به‌زودی، تخت هم!")]),
    "p4s3d": ([2.67], [("My king, Bahram is coming…", "پادشاها، بهرام می‌آید…"), ("…with a great army.", "…با سپاهی بزرگ.")]),
    "p4s3e": ([1.9], [("And my soldiers are leaving me…", "و سربازانم مرا تنها می‌گذارند…"), ("I can't fight him. Not now.", "نمی‌توانم با او بجنگم. نه حالا.")]),
    "p4s3f": ([1.6], [("Then go, my king.", "پس برو، پادشاها."), ("Stay alive… and come back.", "زنده بمان… و برگرد.")]),
    "p4s3g": ([3.9], [("That night, the young king rode away from Mada'in…", "آن شب، شاهِ جوان از مدائن بیرون رفت…"),
                      ("…to Armenia.", "…به سوی ارمنستان.")]),
    "p4s4a": ([2.96], [("Shapur had already taken Shirin home…", "شاپور پیش از آن، شیرین را برگردانده بود…"), ("…to Armenia.", "…به ارمنستان.")]),
    "p4s4b": ([0.95], [("One morning…", "یک روز صبح…"), ("…the king went hunting in the green hills…", "…شاه در تپه‌های سبز به شکار رفت…")]),
    "p4s4c": ([1.6], [("That black horse…!", "آن اسبِ سیاه…!"), ("The girl from the spring!", "دخترِ کنارِ چشمه!")]),
    "p4s4d": ([1.5], [("The man in the painting…?", "مردِ توی نقاشی…؟"), ("Are you Khosrow?", "تو خسروی؟")]),
    "p4s4e": ([2.06], [("I am. And you are Shirin…", "هستم. و تو شیرینی…"), ("…at last!", "…بالاخره!")]),
    "p4s4f": ([2.05], [("Mahin Banu welcomed the king…", "مهین‌بانو از شاه پذیرایی کرد…"), ("…with a great feast.", "…با جشنی بزرگ.")]),
    "p4s4g": ([1.66], [("Be careful, my dear.", "مراقب باش، عزیزم."), ("If he loves you, he must marry you first.", "اگر دوستت دارد، اول باید با تو ازدواج کند.")]),
    "p4s5a": ([3.47], [("There were hunts and feasts every day…", "هر روز شکار بود و جشن…"), ("…and one day, a game of polo.", "…و یک روز، بازیِ چوگان.")]),
    "p4s5d": ([1.02], [("Nobody!", "هیچ‌کس!"), ("Now catch me, if you can!", "حالا اگر می‌توانی، به من برس!")]),
    "p4s6a": ([1.6], [("Shirin, I love you.", "شیرین، دوستت دارم."), ("Why do you keep me waiting?", "چرا مرا منتظر نگه می‌داری؟")]),
    "p4s6b": ([1.4, 3.26], [("I love you too.", "من هم دوستت دارم."), ("But you play polo…", "ولی تو چوگان بازی می‌کنی…"),
                            ("…while Bahram sits on your throne!", "…و بهرام روی تختِ تو نشسته!")]),
    "p4s6c": ([2.36, 4.11], [("Go and win back your throne.", "برو و تختت را پس بگیر."), ("Then ask for my hand…", "بعد از من خواستگاری کن…"),
                             ("…and I'll be your wife.", "…و من همسرت می‌شوم.")]),
    "p4s6d": ([1.35], [("Then I'll go to Rome.", "پس به روم می‌روم."), ("The emperor will give me an army!", "امپراتور به من سپاه می‌دهد!")]),
    "p4s6e": ([1.2], [("The next morning…", "صبحِ روزِ بعد…"), ("…Khosrow rode away to Rome…", "…خسرو به سوی روم رفت…")]),
    "p4s6f": ([1.84], [("Come back to me, Khosrow…", "پیشم برگرد، خسرو…"), ("…as a king.", "…مثلِ یک پادشاه.")]),
    "p4s6g": ([0.76], [("But in Rome…", "اما در روم…"), ("…he would meet another princess…", "…با شاهزاده‌خانمِ دیگری آشنا می‌شد…")]),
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
write(f"{OUT}/p04.ass", ev)
print(len(ev), "events")
