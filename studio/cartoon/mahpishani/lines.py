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
}
# per-line length factors (slower takes)
SPEED = {"p1s1a": 1.15, "p1s3d": 1.1, "p1s5e": 0.92, "p1s6e": 1.35, "p1s6g": 1.05, "p1s7e": 1.1, "p1s7f": 1.2}
# per-line ffmpeg filters
FX = {
 "p1s1a": "aecho=0.8:0.6:90:0.25",             # the girl's whisper rising from the well
 "p1s6f": "aecho=0.8:0.5:40:0.2",              # her small voice in the dark storeroom
}
