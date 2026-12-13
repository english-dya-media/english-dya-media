"""Subtitles and place captions of part 4 -> build/mahpishani/out/p04.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p04_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(45.4, 49.2, "The div's house, under the well", "خانه‌ی دیو، تهِ چاه")]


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
    "p4s3a": ([1.7], [("An old div gave it to me…", "یک دیوِ پیر این را به من داد…"), ("…at the bottom of the well.", "…تهِ چاه.")]),
    "p4s3c": ([1.2], [("Daughter! Tomorrow,", "دخترم! فردا،"), ("you are going down that well.", "تو می‌روی تهِ آن چاه.")]),
    "p4s4a": ([1.45], [("So the next morning,", "پس صبحِ فردا،"), ("the stepsister climbed down the old well.", "دخترِ نامادری از چاهِ قدیمی پایین رفت.")]),
    "p4s5a": ([1.56], [("Hmph. This is my house.", "هوم. این خانه‌ی من است."), ("Knock it down! Break everything!", "خرابش کن! همه‌چیز را بشکن!")]),
    "p4s5c": ([2.9], [("And she did. She broke the pots, the jars…", "و همین کار را کرد. کوزه‌ها، خمره‌ها…"), ("…everything.", "…همه‌چیز را شکست.")]),
    "p4s5d": ([1.7], [("Now, look in my hair.", "حالا، توی موهایم را نگاه کن."), ("Is it full of lice?", "پر از شپش است؟")]),
    "p4s5e": ([1.8], [("Ew! Yes! It's full of lice!", "ایش! آره! پر از شپش است!"), ("Disgusting!", "حال‌به‌هم‌زن!")]),
    "p4s5f": ([1.45, 3.05], [("Hmph.", "هوم."), ("On your way up, a yellow water will come.", "سرِ راهت، یک آبِ زرد می‌آید."),
                             ("Don't touch it.", "به آن دست نزن.")]),
    "p4s5g": ([1.62], [("Then a white water will come.", "بعد یک آبِ سفید می‌آید."), ("Wash your face in it.", "صورتت را با آن بشوی.")]),
    "p4s6a": ([0.9], [("Gold water!", "آبِ طلا!"), ("She wants to keep it for herself!", "می‌خواهد آن را برای خودش نگه دارد!")]),
    "p4s6b": ([1.0], [("She didn't listen…", "او گوش نکرد…"), ("…and washed her face in the yellow water.", "…و صورتش را با آبِ زرد شست.")]),
    "p4s8a": ([1.5], [("That yellow cow…", "آن گاوِ زرد…"), ("…she is the one who helps that girl.", "…اوست که به آن دختر کمک می‌کند.")]),
    "p4s8b": ([1.75], [("Oh… I'm so sick…", "آخ… خیلی مریضم…"), ("Only the yellow cow's meat can cure me.", "فقط گوشتِ گاوِ زرد مرا خوب می‌کند.")]),
    "p4s8c": ([1.9], [("The cow? …If it will make you well…", "گاو؟ …اگر حالت را خوب می‌کند…"), ("…all right.", "…باشد.")]),
    "p4s9b": ([1.45], [("Don't be sad, my moon.", "غصه نخور، ماهِ من."), ("Don't eat my meat.", "از گوشتِ من نخور.")]),
    "p4s9c": ([1.77], [("Keep my bones in a jar,", "استخوان‌هایم را توی یک کوزه بگذار،"), ("and bury them under the tree.", "و زیرِ درخت چالشان کن.")]),
    "p4s9d": ([2.8], [("In the morning, the yellow cow was taken away…", "صبح، گاوِ زرد را بردند…"),
                      ("…and the girl did as her mother said.", "…و دختر همان کاری را کرد که مادرش گفته بود.")]),
    "p4s10a": ([2.6], [("Then one day, the king held a great festival…", "تا این‌که یک روز، پادشاه جشنِ بزرگی گرفت…"),
                       ("…and every girl in town was invited.", "…و همه‌ی دخترهای شهر دعوت بودند.")]),
    "p4s10b": ([1.25], [("Sort the rice from the lentils…", "برنج‌ها را از عدس‌ها جدا کن…"), ("…before we come back!", "…تا برگردیم!")]),
    "p4s10d": ([1.1], [("Before night?", "تا شب؟"), ("It's impossible…", "غیرممکن است…")]),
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
