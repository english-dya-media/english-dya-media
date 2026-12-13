# Lines of this series: (id, part, scene, speaker, display_en, fa, tts_text or None)
# ids: p<part>s<scene><letter>, e.g. "p1s2a". tts_text only when the voice needs a respelling of names.
LINES = [
 # ---------------------------------------------------------------- part 1 · The Teacher
 # s1 hook: night; a light rises from a deep well; a girl climbs out, a moon shining on her forehead (part 3)
 ("p1s1a",1,1,"GIRL_16","This light… is it coming from me?","این نور… از خودِ من است؟","This light... is it coming from me?"),
 # s3 the weaver's house in the morning: the mother braids the girl's hair
 ("p1s3a",1,3,"NARRATOR","Once upon a time, in an old town, there lived a weaver… his kind wife… and their little girl.",
  "روزی روزگاری، در شهری قدیمی، بافنده‌ای زندگی می‌کرد… با همسرِ مهربانش… و دخترِ کوچکشان.",
  "Once upon a time, in an old town, there lived a weaver... his kind wife... and their little girl."),
 ("p1s3b",1,3,"MOTHER","There. Now my little moon is ready for school.","تمام شد. حالا ماهِ کوچولوی من برای مکتب آماده است.",None),
 ("p1s3c",1,3,"GIRL","Mother, why do you always call me 'moon'?","مادر، چرا همیشه به من می‌گویی «ماه»؟","Mother, why do you always call me moon?"),
 ("p1s3d",1,3,"MOTHER","Because you light up my whole world.","چون تو همه‌ی دنیای مرا روشن می‌کنی.",None),
 ("p1s3e",1,3,"FATHER","Hurry, little one! Don't be late for school.","عجله کن، کوچولو! دیرت نشود.",None),
 # s4 the maktab: Molla Baji spoils the girl with sweets; her own daughter pouts
 ("p1s4a",1,4,"NARRATOR","Every morning, she went to the maktab… the little school of Molla Baji.",
  "هر صبح، او به مکتب می‌رفت… مکتب‌خانه‌ی کوچکِ ملاباجی.",
  "Every morning, she went to the mack-tab... the little school of Molla Baajee."),
 ("p1s4b",1,4,"MOLLA_BAJI","Ah, my best student! Come, sit next to me.","به‌به، بهترین شاگردم! بیا، کنارِ من بنشین.",None),
 ("p1s4c",1,4,"MOLLA_BAJI","Have a sweet, my dear. Have two!","یک نُقل بردار، عزیزم. دوتا بردار!",None),
 ("p1s4d",1,4,"STEPSISTER","Mother! Why does SHE get sweets? It's not fair!","مادر! چرا به او نقل می‌دهی؟ این انصاف نیست!",
  "Mother! Why does she get sweets? It's not fair!"),
 ("p1s4e",1,4,"MOLLA_BAJI_SHARP","Hush, you!","تو ساکت باش!","Hush, you!"),
 ("p1s4f",1,4,"MOLLA_BAJI","Tell me, sweetie… does your mother give you sweets like these?","بگو ببینم، شیرینم… مادرت هم از این نقل‌ها به تو می‌دهد؟",
  "Tell me, sweetie... does your mother give you sweets like these?"),
 ("p1s4g",1,4,"GIRL","No… but she gives me warm bread, and kisses.","نه… ولی به من نانِ گرم می‌دهد، و بوسه.","No... but she gives me warm bread, and kisses."),
 ("p1s4h",1,4,"MOLLA_BAJI","Bread? Poor thing! If I were your mother, I'd give you honey every day.",
  "نان؟ طفلکی! اگر من مادرت بودم، هر روز به تو عسل می‌دادم.","Bread? Poor thing! If I were your mother, I'd give you honey every day."),
 # s5 after the lesson: the secret game
 ("p1s5a",1,5,"NARRATOR","After the lesson, Molla Baji kept the girl behind.","بعد از درس، ملاباجی دختر را نگه داشت.",
  "After the lesson, Molla Baajee kept the girl behind."),
 ("p1s5b",1,5,"MOLLA_BAJI_W","Do you like games? I know a secret one.","بازی دوست داری؟ من یک بازیِ مخفی بلدم.",None),
 ("p1s5c",1,5,"GIRL","A secret game? Tell me!","بازیِ مخفی؟ بگو!",None),
 ("p1s5d",1,5,"MOLLA_BAJI_W","Tonight, ask your mother for vinegar… from the big jar.","امشب، از مادرت سرکه بخواه… از آن خمره‌ی بزرگ.",
  "Tonight, ask your mother for vinegar... from the big jar."),
 ("p1s5e",1,5,"MOLLA_BAJI_W","When she leans over the jar, shout 'Boo!' and close the lid.","وقتی روی خمره خم شد، بگو «پخ!» و درش را ببند.",
  "When she leans over the jar, shout boo! and close the lid."),
 ("p1s5f",1,5,"GIRL","And then?","بعدش چی؟",None),
 ("p1s5g",1,5,"MOLLA_BAJI_W","Then count to forty. Forty is a magic number!","بعد تا چهل بشمار. چهل عددِ جادویی است!",None),
 # s6 that night: the storeroom, the big jar; the lid, a splash, silence (nothing shown)
 ("p1s6a",1,6,"GIRL","Mother, can I have some vinegar? From the big jar?","مادر، کمی سرکه به من می‌دهی؟ از خمره‌ی بزرگ؟",None),
 ("p1s6b",1,6,"MOTHER","Vinegar? At this hour? All right, my moon. Bring the lamp.","سرکه؟ این وقتِ شب؟ باشد، ماهِ من. چراغ را بیاور.",
  "Vinegar? At this hour? All right, my moon. Bring the lamp."),
 ("p1s6c",1,6,"GIRL","Boo!","پخ!",None),
 ("p1s6d",1,6,"MOTHER","Oh!","وای!",None),
 ("p1s6e",1,6,"GIRL","One… two… three…","یک… دو… سه…","One... two... three..."),
 ("p1s6f",1,6,"GIRL","Mother…? Mother, it's only a game!","مادر…؟ مادر، فقط یک بازی بود!","Mother...? Mother, it's only a game!"),
 ("p1s6g",1,6,"NARRATOR","But her mother didn't answer. The jar was quiet… and her mother was gone.",
  "امّا مادرش جوابی نداد. خمره ساکت بود… و مادرش ناپدید شده بود.",
  "But her mother didn't answer. The jar was quiet... and her mother was gone."),
 # s7 the weaver marries the teacher; forty days later a yellow cow comes out of the storeroom
 ("p1s7a",1,7,"NARRATOR","The weaver was lonely. And every day, Molla Baji came… with honey and sweet words.",
  "بافنده تنها شده بود. و هر روز، ملاباجی می‌آمد… با عسل و حرف‌های شیرین.",
  "The weaver was lonely. And every day, Molla Baajee came... with honey and sweet words."),
 ("p1s7b",1,7,"MOLLA_BAJI","Your house needs a wife. And your girl needs a mother.","خانه‌ات زن می‌خواهد. دخترت هم مادر.",None),
 ("p1s7c",1,7,"FATHER","Maybe… you are right.","شاید… حق با تو باشد.","Maybe... you are right."),
 ("p1s7d",1,7,"NARRATOR","So the weaver married the teacher.","و این‌طور شد که بافنده با ملاباجی عروسی کرد.",None),
 ("p1s7e",1,7,"NARRATOR","Forty days passed. Then, one night…","چهل روز گذشت. تا این‌که یک شب…","Forty days passed. Then, one night..."),
 ("p1s7f",1,7,"GIRL_W","Those eyes… Mother? Is that you?","این چشم‌ها… مادر؟ تویی؟","Those eyes... Mother? Is that you?"),
 # ---------------------------------------------------------------- part 2 · The Yellow Cow
 # s1 hook: the storeroom that night (the end of part 1): the cow's face, glowing: she answers
 ("p2s1a",2,1,"COW","Yes, my moon. It's me… your mother.","بله، ماهِ من. منم… مادرت.","Yes, my moon. It's me... your mother."),
 # s3 the yard in the morning: the girl sweeps in her patched dress; Molla Baji and her daughter on the iwan; the father at his loom
 ("p2s3a",2,3,"NARRATOR","No one else could hear the cow speak… only the girl.","هیچ‌کس دیگر صدای گاو را نمی‌شنید… جز دختر.",
  "No one else could hear the cow speak... only the girl."),
 ("p2s3b",2,3,"NARRATOR","And her new mother was not sweet anymore.","و نامادری‌اش دیگر شیرین نبود.",None),
 ("p2s3c",2,3,"MOLLA_BAJI_SHARP","Faster, girl! This yard won't sweep itself!","تندتر، دختر! این حیاط خودش جارو نمی‌شود!",None),
 ("p2s3d",2,3,"STEPSISTER","Mother, look! She missed a spot!","مادر، ببین! این‌جا را جا انداخت!",None),
 ("p2s3e",2,3,"GIRL","I'm sorry… I'll sweep it again.","ببخشید… دوباره جارو می‌کنم.","I'm sorry... I'll sweep it again."),
 ("p2s3f",2,3,"NARRATOR","Her father saw everything… but he said nothing.","پدرش همه‌چیز را می‌دید… امّا چیزی نمی‌گفت.",
  "Her father saw everything... but he said nothing."),
 ("p2s3g",2,3,"MOLLA_BAJI","Now take that yellow cow to the meadow… and spin all this cotton.",
  "حالا آن گاوِ زرد را به چمنزار ببر… و همه‌ی این پنبه‌ها را بریس.","Now take that yellow cow to the meadow. And spin all of this cotton."),
 ("p2s3h",2,3,"GIRL","All of it? But it's a mountain!","همه‌اش را؟ ولی این یک کوه است!",None),
 ("p2s3i",2,3,"MOLLA_BAJI_SHARP","All of it, before sunset! No thread, no supper!","همه‌اش را، تا غروب! نخ نیاوری، شام نداری!",None),
 ("p2s3j",2,3,"STEPSISTER","No supper! No supper!","شام نداری! شام نداری!",None),
 # s4 the meadow by the stream: the mountain of cotton; the cow speaks; the thread
 ("p2s4a",2,4,"NARRATOR","So every day, the girl took the cow to the meadow by the stream.","پس هر روز، دختر گاو را به چمنزارِ کنارِ نهر می‌برد.",None),
 ("p2s4b",2,4,"GIRL","I'll never finish… never.","هیچ‌وقت تمامش نمی‌کنم… هیچ‌وقت.","I'll never finish... never."),
 ("p2s4c",2,4,"COW","Don't cry, my moon. Put the cotton in my mouth.","گریه نکن، ماهِ من. پنبه را بگذار توی دهانم.",None),
 ("p2s4d",2,4,"GIRL","In your mouth?","توی دهانت؟",None),
 ("p2s4e",2,4,"GIRL","Thread! Look… fine white thread!","نخ! نگاه کن… نخِ سفیدِ نازک!","Thread! Look... fine white thread!"),
 ("p2s4f",2,4,"COW","Take the thread, my moon. And tell no one.","نخ را بگیر، ماهِ من. و به هیچ‌کس نگو.",None),
 ("p2s4g",2,4,"NARRATOR","By sunset, the mountain of cotton was all thread.","تا غروب، آن کوهِ پنبه همه نخ شده بود.",None),
 # s5 home at dusk: Molla Baji looks at the thread
 ("p2s5a",2,5,"MOLLA_BAJI","All of it? So fine… like silk.","همه‌اش را؟ این‌قدر نازک… مثلِ ابریشم.","All of it? So fine... like silk."),
 ("p2s5b",2,5,"MOLLA_BAJI_SHARP","Who helped you?","کی کمکت کرد؟",None),
 ("p2s5c",2,5,"GIRL","Nobody… Only the cow was with me.","هیچ‌کس… فقط گاو پیشم بود.","Nobody... Only the cow was with me."),
 ("p2s5d",2,5,"MOLLA_BAJI","Then tomorrow… you will spin twice as much.","پس فردا… دو برابر می‌ریسی.","Then tomorrow, you will spin twice as much."),
 ("p2s5e",2,5,"MOLLA_BAJI_W","Only the cow, hmm? We'll see.","فقط گاو، ها؟ خواهیم دید.",None),
 # s6 years later (the girl is 16 now), a windy day: the old well
 ("p2s6a",2,6,"NARRATOR","Years went by. Then, one windy day…","سال‌ها گذشت. تا این‌که یک روزِ پرباد…","Years went by. Then, one windy day..."),
 ("p2s6b",2,6,"GIRL_16","No! Come back!","نه! برگرد!",None),
 ("p2s6c",2,6,"GIRL_16","It fell into the old well!","افتاد توی چاهِ قدیمی!",None),
 ("p2s6d",2,6,"GIRL_16","If I go home without it…","اگر بی آن برگردم خانه…","If I go home without it..."),
 ("p2s6e",2,6,"COW","Be careful, my moon! That well is very deep.","مواظب باش، ماهِ من! آن چاه خیلی عمیق است.",None),
 ("p2s6f",2,6,"GIRL_16","I have to get it back.","باید پسش بگیرم.",None),
 # s7 the bottom of the well: a little door; a voice behind it
 ("p2s7a",2,7,"NARRATOR","At the bottom of the well, there was no water… only a little door.","تهِ چاه، آبی نبود… فقط یک درِ کوچک.",
  "At the bottom of the well, there was no water... only a little door."),
 ("p2s7b",2,7,"GIRL_16_W","A door? Down here?","یک در؟ این پایین؟",None),
 ("p2s7c",2,7,"DIV","Who is knocking at my door?!","کیست که درِ خانه‌ی مرا می‌زند؟!","Who is knocking at my door?"),
 # ---------------------------------------------------------------- part 3 · The Div in the Well
 # s1 hook: the div's house by firelight: the old she-div bends her wild grey head down to the girl
 ("p3s1a",3,1,"DIV","Look in my hair, girl. Is it full of lice?","توی موهایم را نگاه کن، دختر. پر از شپش است؟",
  "Look in my hair, girl. Is it full of lice?"),
 # s3 the bottom of the well: the cow calls down from the bright opening far above; the little door opens: the old div
 ("p3s3a",3,3,"COW","My moon! Can you hear me?","ماهِ من! صدایم را می‌شنوی؟",None),
 ("p3s3b",3,3,"GIRL_16","Mother! Someone is behind this door!","مادر! پشتِ این در یک نفر هست!",None),
 ("p3s3c",3,3,"COW","Listen, my moon. Be polite to her… and do the opposite of what she says.",
  "گوش کن، ماهِ من. با او مؤدب باش… و برعکسِ هرچه گفت، عمل کن.","Listen, my moon. Be polite to her... and do the opposite of what she says."),
 ("p3s3d",3,3,"GIRL_16_W","Be polite… and do the opposite.","مؤدب باشم… و برعکسش را انجام بدهم.","Be polite... and do the opposite."),
 ("p3s3e",3,3,"DIV","Well, well… a girl in my well!","به‌به… یک دختر، توی چاهِ من!","Well, well... a girl, in my well!"),
 ("p3s3f",3,3,"GIRL_16","Hello, Grandmother. The wind took my cotton…","سلام، مادربزرگ. باد پنبه‌ام را برد…","Hello, Grandmother. The wind took my cotton..."),
 ("p3s3g",3,3,"DIV","Hmph! Polite, aren't you? Come in.","هوم! چه مؤدب! بیا تو.","Hmm! Polite, aren't you? Come in."),
 # s4 inside: the div's messy house; "Knock it down!"; she does the opposite: sweeps, washes, tidies
 ("p3s4a",3,4,"NARRATOR","Inside, the div's house was a terrible mess.","داخلِ خانه‌ی دیو، همه‌چیز به‌هم‌ریخته بود.",
  "Inside, the deev's house was a terrible mess."),
 ("p3s4b",3,4,"DIV","This is my house. Knock it down! Break everything!","این خانه‌ی من است. خرابش کن! همه‌چیز را بشکن!",None),
 ("p3s4c",3,4,"GIRL_16_W","The opposite…","برعکس…","The opposite..."),
 ("p3s4d",3,4,"NARRATOR","So the girl did the opposite. She swept, and washed, and tidied…","پس دختر برعکس عمل کرد. جارو کرد، شست، و مرتب کرد…",
  "So the girl did the opposite. She swept, and washed, and tidied..."),
 ("p3s4e",3,4,"DIV","What?! You didn't break anything!","چی؟! هیچ‌چیز را نشکستی!","What? You didn't break anything!"),
 ("p3s4f",3,4,"GIRL_16","I'm sorry, Grandmother. I cleaned it for you.","ببخشید، مادربزرگ. برایت تمیزش کردم.",None),
 ("p3s4g",3,4,"DIV","Hmph.","هوم.","Hmm."),
 # s5 by the hearth: the hair; the pearls; the cotton given back
 ("p3s5a",3,5,"DIV","Now, look in my hair. Is it full of lice?","حالا، توی موهایم را نگاه کن. پر از شپش است؟",None),
 ("p3s5b",3,5,"GIRL_16","No, Grandmother. It's full of pearls.","نه، مادربزرگ. پر از مروارید است.",None),
 ("p3s5c",3,5,"DIV","Pearls! Ha! You are a kind girl.","مروارید! ها! تو دخترِ مهربانی هستی.","Pearls! Ha ha! You are a kind girl."),
 ("p3s5d",3,5,"DIV","Here is your cotton. Now listen…","این هم پنبه‌ات. حالا گوش کن…","Here is your cotton. Now, listen..."),
 # s6 the div's instructions
 ("p3s6a",3,6,"DIV","On your way up, a yellow water will come. Don't touch it!","سرِ راهت، یک آبِ زرد می‌آید. به آن دست نزن!",None),
 ("p3s6b",3,6,"DIV","Then a white water will come. Wash your face in it.","بعد یک آبِ سفید می‌آید. صورتت را با آن بشوی.",None),
 ("p3s6c",3,6,"GIRL_16","Yellow: don't touch. White: wash my face.","زرد: دست نزنم. سفید: صورتم را بشویم.",
  "Yellow... don't touch. White... wash my face."),
 ("p3s6d",3,6,"GIRL_16","Thank you, Grandmother!","ممنونم، مادربزرگ!",None),
 # s7 the waters at the bottom of the well; the white water; she climbs out at night, shining; the cow
 ("p3s7a",3,7,"NARRATOR","First came the yellow water… but she didn't touch it.","اوّل آبِ زرد آمد… امّا او به آن دست نزد.",
  "First came the yellow water... but she didn't touch it."),
 ("p3s7b",3,7,"NARRATOR","Then came the white water… and she washed her face.","بعد آبِ سفید آمد… و او صورتش را شست.",
  "Then came the white water... and she washed her face."),
 ("p3s7c",3,7,"NARRATOR","When she climbed out of the well, it was night…","وقتی از چاه بالا آمد، شب شده بود…",
  "When she climbed out of the well, it was night..."),
 ("p3s7d",3,7,"GIRL_16","This light… is it coming from me?","این نور… از خودِ من است؟","This light... is it coming from me?"),
 ("p3s7e",3,7,"COW","My moon… now you shine like the moon in the sky.","ماهِ من… حالا مثلِ ماهِ آسمان می‌درخشی.",
  "My moon... now you shine like the moon in the sky."),
 # s8 home at night: the scarf pulled low; Molla Baji pulls it back
 ("p3s8a",3,8,"NARRATOR","She hid her shining face under her scarf…","او صورتِ درخشانش را زیرِ روسری‌اش پنهان کرد…",
  "She hid her shining face under her scarf..."),
 ("p3s8b",3,8,"MOLLA_BAJI_SHARP","Where were you all day? What are you hiding?","تمامِ روز کجا بودی؟ چه چیزی را قایم کرده‌ای؟",None),
 ("p3s8c",3,8,"MOLLA_BAJI_SHARP","Where did you get that?!","این را از کجا آورده‌ای؟!","Where did you get that?"),
]
# speaker -> (libritts speaker id, length_scale, semitone shift, volume). The narrator is the same in every series.
# Pick ids that fit each role and differ from the other roles of the same part; "_W" roles are whispers.
VOICES = {
 "NARRATOR": (90, 1.12, 0, 1.0),
 # part 1: the girl (849 two semitones up: a young girl, the voice of young Leyli; at 16 one semitone up), her mother (75: the warm mother
 # voice of the earlier series), her father (495: a soft, quiet man), Molla Baji (260: smooth and sweet; "_SHARP" a hard, quick snap,
 # "_W" her whisper), her spoiled daughter (165 four semitones up: a whiny little girl)
 "GIRL": (849, 1.1, 2, 0.95), "GIRL_W": (849, 1.2, 2, 0.75), "GIRL_16": (849, 1.12, 1, 1.2),
 "MOTHER": (75, 1.05, 0, 1.0), "FATHER": (495, 1.08, 0, 1.0),
 "MOLLA_BAJI": (260, 1.05, 0, 1.0), "MOLLA_BAJI_SHARP": (260, 0.9, -1, 1.0), "MOLLA_BAJI_W": (260, 1.12, 0, 1.0),
 "STEPSISTER": (165, 1.0, 4, 0.95),
 # part 2: the yellow cow speaks with her mother's voice (75, a little slower, a soft echo: see FX); the old she-div behind her door at the
 # bottom of the well (711, the old woman of Khosrow & Shirin, five semitones down and slowed, with a hollow echo)
 "COW": (75, 1.1, 0, 1.0), "GIRL_16_W": (849, 1.2, 1, 0.8),
 "DIV": (711, 1.3, -5, 1.15),
}
# per-line length factors (slower takes)
SPEED = {"p1s1a": 1.15, "p1s3d": 1.1, "p1s5e": 0.92, "p1s6e": 1.35, "p1s6g": 1.05, "p1s7e": 1.1, "p1s7f": 1.2,
         "p2s1a": 1.1, "p2s4b": 1.35, "p2s5a": 1.1, "p2s5e": 1.05, "p2s7b": 1.15, "p2s7c": 1.3, "p2s3g": 1.08, "p2s5d": 1.1, "p2s6a": 1.15,
         # part 3: the div speaks a little faster than behind her door (she is talking now, not booming); the white water and the light slower
         "p3s1a": 0.85, "p3s3e": 0.85, "p3s3g": 0.82, "p3s4b": 0.82, "p3s4e": 0.8, "p3s4g": 1.0, "p3s5a": 0.85, "p3s5c": 0.82, "p3s5d": 0.85,
         "p3s6a": 0.82, "p3s6b": 0.82, "p3s3d": 1.1, "p3s4c": 1.15, "p3s6c": 1.1, "p3s7b": 1.05, "p3s7c": 1.05, "p3s7d": 1.4, "p3s7e": 1.05,
         "p3s8a": 1.05, "p3s8c": 1.4}
# per-line ffmpeg filters
FX = {
 "p1s1a": "aecho=0.8:0.6:90:0.25",             # the girl's whisper rising from the well
 "p1s6f": "aecho=0.8:0.5:40:0.2",              # her small voice in the dark storeroom
 "p2s1a": "aecho=0.8:0.55:60:0.22",            # the cow's voice: soft magic
 "p2s4c": "aecho=0.8:0.55:60:0.22",
 "p2s4f": "aecho=0.8:0.55:60:0.22",
 "p2s6e": "aecho=0.8:0.55:60:0.22",
 "p2s4b": "vibrato=f=5.5:d=0.15",              # crying
 "p2s7b": "aecho=0.8:0.6:70:0.3",              # down in the well
 "p2s7c": "aecho=0.8:0.6:110:0.35",            # the div's voice behind the door
 # part 3: the cow far above (thin, a long echo down the shaft); voices at the bottom of the well; the div's room (a little reverb)
 "p3s3a": "lowpass=f=3000,aecho=0.8:0.6:130:0.38",
 "p3s3c": "lowpass=f=3000,aecho=0.8:0.6:130:0.38",
 "p3s3b": "aecho=0.8:0.6:70:0.3", "p3s3d": "aecho=0.8:0.6:70:0.26", "p3s3f": "aecho=0.8:0.6:70:0.28",
 "p3s3e": "aecho=0.8:0.55:70:0.25", "p3s3g": "aecho=0.8:0.55:70:0.25",
 "p3s1a": "aecho=0.8:0.5:45:0.16", "p3s4b": "aecho=0.8:0.5:45:0.16", "p3s4c": "aecho=0.8:0.5:45:0.12", "p3s4e": "aecho=0.8:0.5:45:0.16",
 "p3s4f": "aecho=0.8:0.5:45:0.12", "p3s4g": "aecho=0.8:0.5:45:0.16", "p3s5a": "aecho=0.8:0.5:45:0.16", "p3s5b": "aecho=0.8:0.5:45:0.12",
 "p3s5c": "aecho=0.8:0.5:45:0.16", "p3s5d": "aecho=0.8:0.5:45:0.16", "p3s6a": "aecho=0.8:0.5:45:0.16", "p3s6b": "aecho=0.8:0.5:45:0.16",
 "p3s6c": "aecho=0.8:0.5:45:0.12", "p3s6d": "aecho=0.8:0.5:45:0.12",
 "p3s7d": "aecho=0.8:0.6:90:0.25",             # the same words as the hook of part 1, at the rim of the well
 "p3s7e": "aecho=0.8:0.55:60:0.22",            # the cow's soft magic
}
