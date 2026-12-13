"""Subtitles and place captions of part 3 -> build/mahpishani/out/p03.ass (title/end cards and the header are overlays, see assemble.py)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import series; series.from_folder(__file__)
from paths import OUT
from subs import sub_events, caption, write, ts, SUB_Y, rtl, DUR
from p03_audio import LINES, S, END_CARD
TITLE = (S["s2"], S["s3"])
CAPTIONS = [(40.7, 44.6, "The div's house, under the well", "خانه‌ی دیو، تهِ چاه")]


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
    "p3s1a": ([1.8], [("Look in my hair, girl.", "توی موهایم را نگاه کن، دختر."), ("Is it full of lice?", "پر از شپش است؟")]),
    "p3s3c": ([2.98], [("Listen, my moon. Be polite to her…", "گوش کن، ماهِ من. با او مؤدب باش…"),
                       ("…and do the opposite of what she says.", "…و برعکسِ هرچه گفت، عمل کن.")]),
    "p3s3f": ([1.15], [("Hello, Grandmother.", "سلام، مادربزرگ."), ("The wind took my cotton…", "باد پنبه‌ام را برد…")]),
    "p3s4b": ([1.43], [("This is my house.", "این خانه‌ی من است."), ("Knock it down! Break everything!", "خرابش کن! همه‌چیز را بشکن!")]),
    "p3s4d": ([1.58], [("So the girl did the opposite.", "پس دختر برعکس عمل کرد."), ("She swept, and washed, and tidied…", "جارو کرد، شست، و مرتب کرد…")]),
    "p3s4f": ([1.68], [("I'm sorry, Grandmother.", "ببخشید، مادربزرگ."), ("I cleaned it for you.", "برایت تمیزش کردم.")]),
    "p3s5a": ([1.55], [("Now, look in my hair.", "حالا، توی موهایم را نگاه کن."), ("Is it full of lice?", "پر از شپش است؟")]),
    "p3s5b": ([1.1], [("No, Grandmother.", "نه، مادربزرگ."), ("It's full of pearls.", "پر از مروارید است.")]),
    "p3s6a": ([2.11], [("On your way up, a yellow water will come.", "سرِ راهت، یک آبِ زرد می‌آید."), ("Don't touch it!", "به آن دست نزن!")]),
    "p3s6b": ([1.5], [("Then a white water will come.", "بعد یک آبِ سفید می‌آید."), ("Wash your face in it.", "صورتت را با آن بشوی.")]),
    "p3s6c": ([1.57], [("Yellow: don't touch.", "زرد: دست نزنم."), ("White: wash my face.", "سفید: صورتم را بشویم.")]),
    "p3s7a": ([1.55], [("First came the yellow water…", "اوّل آبِ زرد آمد…"), ("…but she didn't touch it.", "…امّا او به آن دست نزد.")]),
    "p3s7b": ([1.56], [("Then came the white water…", "بعد آبِ سفید آمد…"), ("…and she washed her face.", "…و او صورتش را شست.")]),
    "p3s7c": ([1.6], [("When she climbed out of the well,", "وقتی از چاه بالا آمد،"), ("it was night…", "شب شده بود…")]),
    "p3s7e": ([0.83], [("My moon…", "ماهِ من…"), ("…now you shine like the moon in the sky.", "…حالا مثلِ ماهِ آسمان می‌درخشی.")]),
    "p3s8b": ([1.07], [("Where were you all day?", "تمامِ روز کجا بودی؟"), ("What are you hiding?", "چه چیزی را قایم کرده‌ای؟")]),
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
