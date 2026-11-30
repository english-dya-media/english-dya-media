"""Subtitles and place captions of part 2 -> build/khosrow/out/p02.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p02_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(12.2, 16.0, "Armenia", "ارمنستان"), (105.6, 109.4, "That night", "همان شب"), (124.2, 128.0, "Mada'in", "مدائن")]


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
    "p2s1a": ([1.82], [("Who are you…?", "تو کیستی…؟"), ("Why can't I forget your face?", "چرا نمی‌توانم چهره‌ات را فراموش کنم؟")]),
    "p2s3a": ([1.7], [("Shapur rode for many days…", "شاپور روزهای زیادی اسب راند…"), ("…to the green hills of Armenia.", "…تا به تپه‌های سبزِ ارمنستان رسید.")]),
    "p2s3b": ([0.95, 3.7], [("Every morning…", "هر صبح…"), ("…Princess Shirin came to this meadow…", "…شاهزاده شیرین به این چمنزار می‌آمد…"),
                            ("…with her ladies.", "…با ندیمه‌هایش.")]),
    "p2s3c": ([1.93], [("Now, my little painting…", "حالا، نقاشیِ کوچکِ من…"), ("…go and do your work.", "…برو و کارت را بکن.")]),
    "p2s3e": ([1.58], [("Who is this young man?", "این مردِ جوان کیست؟"), ("His face is like the sun…", "چهره‌اش مثلِ خورشید است…")]),
    "p2s3f": ([1.75], [("My lady, it's magic!", "بانوی من، این جادوست!"), ("Don't look at it!", "نگاهش نکنید!")]),
    "p2s3g": ([1.27], [("Quick, take it down!", "زود، پایینش بیاور!"), ("Forget it, Princess.", "فراموشش کنید، بانو.")]),
    "p2s4a": ([1.2, 3.05], [("The next morning…", "صبحِ روزِ بعد…"), ("…the painting was there again…", "…نقاشی دوباره آنجا بود…"),
                            ("…on another tree.", "…روی درختی دیگر.")]),
    "p2s4b": ([0.69], [("Again?!", "باز هم؟!"), ("Hide it, quick… before she sees it!", "زود قایمش کن… قبل از اینکه ببیند!")]),
    "p2s4c": ([1.5], [("On the third morning…", "صبحِ روزِ سوم…"), ("…Shirin went to the tree alone.", "…شیرین تنها به سراغِ درخت رفت.")]),
    "p2s4d": ([1.07], [("This time…", "این بار…"), ("…nobody will take you away from me.", "…هیچ‌کس تو را از من نمی‌گیرد.")]),
    "p2s4e": ([2.15], [("Who painted this? Come out!", "چه کسی این را کشیده؟ بیرون بیا!"), ("I won't hurt you.", "کاری به کارت ندارم.")]),
    "p2s4f": ([1.5], [("I did, Princess.", "من کشیدم، بانو."), ("My name is Shapur.", "اسمم شاپور است.")]),
    "p2s5a": ([2.26], [("Then tell me, Shapur.", "پس بگو، شاپور."), ("Who is he?", "او کیست؟")]),
    "p2s5b": ([3.17], [("He is Khosrow, the prince of Iran…", "او خسرو است، شاهزاده‌ی ایران…"), ("…and he loves you.", "…و تو را دوست دارد.")]),
    "p2s5c": ([0.92], [("Loves me?", "مرا دوست دارد؟"), ("But he has never seen me!", "ولی او هرگز مرا ندیده!")]),
    "p2s5d": ([1.48], [("I told him about you.", "من از تو برایش گفتم."), ("Now he dreams of you every night.", "حالا هر شب خوابت را می‌بیند.")]),
    "p2s5e": ([1.4], [("This is his ring.", "این انگشترِ اوست."), ("He sends it to you… with his heart.", "آن را برایت فرستاده… همراه با دلش.")]),
    "p2s5g": ([1.44], [("Come to Mada'in.", "به مدائن بیا."), ("Ride Shabdiz… nobody can catch him.", "سوارِ شبدیز شو… هیچ‌کس به گردش نمی‌رسد.")]),
    "p2s6a": ([1.8], [("Forgive me, Aunt…", "مرا ببخش، عمه‌جان…"), ("…I have to go.", "…باید بروم.")]),
    "p2s6b": ([3.04], [("Shabdiz… take me to Mada'in.", "شبدیز… مرا به مدائن ببر."), ("Run like the wind!", "مثلِ باد بتاز!")]),
    "p2s6c": ([2.95], [("Before the sun came up, Shirin was gone…", "پیش از طلوعِ آفتاب، شیرین رفته بود…"),
                       ("…alone, on the fastest horse in the world.", "…تنها، سوار بر تندروترین اسبِ دنیا.")]),
    "p2s6d": ([2.57], [("And at that same hour, far away…", "و در همان ساعت، دورتر…"), ("…Khosrow was riding out of Mada'in.", "…خسرو از مدائن بیرون می‌رفت.")]),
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
write(f"{OUT}/p02.ass", ev)
print(len(ev), "events")
