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
 # ---------------------------------------------------------------- part 4 · The Stepsister
 # s1 hook: the yard at dusk: the stepsister (16) pulls back her scarf, proud… and a donkey's tail flops down from her forehead
 ("p4s1a",4,1,"STEPSISTER_16","Mother, look! Do I shine like the moon?","مادر، ببین! من هم مثلِ ماه می‌درخشم؟",None),
 # s3 the yard at night, where part 3 ended: the girl tells the truth; Molla Baji's plan
 ("p4s3a",4,3,"GIRL_16","An old div gave it to me… at the bottom of the well.","یک دیوِ پیر این را به من داد… تهِ چاه.",
  "An old deev gave it to me... at the bottom of the well."),
 ("p4s3b",4,3,"MOLLA_BAJI_W","A div… who gives moons?","دیوی… که ماه می‌بخشد؟","A deev... who gives moons?"),
 ("p4s3c",4,3,"MOLLA_BAJI","Daughter! Tomorrow, you are going down that well.","دخترم! فردا، تو می‌روی تهِ آن چاه.",None),
 ("p4s3d",4,3,"STEPSISTER_16","Me? Down a dirty old well?","من؟ تهِ یک چاهِ کثیفِ قدیمی؟",None),
 ("p4s3e",4,3,"MOLLA_BAJI","Do you want a moon on your forehead, or not?","ماه روی پیشانی‌ات می‌خواهی، یا نه؟",None),
 ("p4s3f",4,3,"STEPSISTER_16","A moon? …Yes!","ماه؟ …آره!","A moon? ... Yes!"),
 # s4 the next morning: down the well; the little door
 ("p4s4a",4,4,"NARRATOR","So the next morning, the stepsister climbed down the old well.","پس صبحِ فردا، دخترِ نامادری از چاهِ قدیمی پایین رفت.",None),
 ("p4s4b",4,4,"STEPSISTER_16","Ugh! It's dark and dirty down here!","اَه! این پایین تاریک و کثیف است!",None),
 ("p4s4c",4,4,"STEPSISTER_16","Hey! Old div! Open this door!","آهای! دیوِ پیر! این در را باز کن!","Hey! Old deev! Open this door!"),
 ("p4s4d",4,4,"DIV","Who is banging on my door?!","کیست که این‌طور به درِ من می‌کوبد؟!","Who is banging on my door?"),
 ("p4s4e",4,4,"STEPSISTER_16","Me! Now give me a moon!","من! حالا یک ماه به من بده!",None),
 # s5 the div's house (clean since part 3): "Knock it down!" — and she does; the hair; the rules
 ("p4s5a",4,5,"DIV","Hmph. This is my house. Knock it down! Break everything!","هوم. این خانه‌ی من است. خرابش کن! همه‌چیز را بشکن!",
  "Hmm. This is my house. Knock it down! Break everything!"),
 ("p4s5b",4,5,"STEPSISTER_16","Fine!","باشه!",None),
 ("p4s5c",4,5,"NARRATOR","And she did. She broke the pots, the jars… everything.","و همین کار را کرد. کوزه‌ها، خمره‌ها… همه‌چیز را شکست.",
  "And she did. She broke the pots, the jars... everything."),
 ("p4s5d",4,5,"DIV","Now, look in my hair. Is it full of lice?","حالا، توی موهایم را نگاه کن. پر از شپش است؟",None),
 ("p4s5e",4,5,"STEPSISTER_16","Ew! Yes! It's full of lice! Disgusting!","ایش! آره! پر از شپش است! حال‌به‌هم‌زن!",None),
 ("p4s5f",4,5,"DIV","Hmph. On your way up, a yellow water will come. Don't touch it.","هوم. سرِ راهت، یک آبِ زرد می‌آید. به آن دست نزن.",
  "Hmm. On your way up, a yellow water will come. Don't touch it."),
 ("p4s5g",4,5,"DIV","Then a white water will come. Wash your face in it.","بعد یک آبِ سفید می‌آید. صورتت را با آن بشوی.",None),
 ("p4s5h",4,5,"STEPSISTER_16","Yeah, yeah.","باشه، باشه.",None),
 # s6 the shaft: the yellow water
 ("p4s6a",4,6,"STEPSISTER_16","Gold water! She wants to keep it for herself!","آبِ طلا! می‌خواهد آن را برای خودش نگه دارد!",None),
 ("p4s6b",4,6,"NARRATOR","She didn't listen… and washed her face in the yellow water.","او گوش نکرد… و صورتش را با آبِ زرد شست.",
  "She didn't listen... and washed her face in the yellow water."),
 # s7 home at dusk: the donkey's tail
 ("p4s7a",4,7,"MOLLA_BAJI","My daughter! Show me your moon!","دخترم! ماهت را نشانم بده!",None),
 ("p4s7b",4,7,"STEPSISTER_16","Mother, look! Do I shine like the moon?","مادر، ببین! من هم مثلِ ماه می‌درخشم؟",None),
 ("p4s7c",4,7,"MOLLA_BAJI_SHARP","Aaah! A donkey's tail!","وای! دُمِ خر!","Ahhh! A donkey's tail!"),
 ("p4s7d",4,7,"STEPSISTER_16","A WHAT?!","یک چی؟!","A what?!"),
 # s8 the plot: Molla Baji blames the cow; in bed she pretends to be ill; the weak father
 ("p4s8a",4,8,"MOLLA_BAJI_W","That yellow cow… she is the one who helps that girl.","آن گاوِ زرد… اوست که به آن دختر کمک می‌کند.",
  "That yellow cow... she is the one who helps that girl."),
 ("p4s8b",4,8,"MOLLA_BAJI_ILL","Oh… I'm so sick… Only the yellow cow's meat can cure me.","آخ… خیلی مریضم… فقط گوشتِ گاوِ زرد مرا خوب می‌کند.",
  "Oh... I'm so sick... Only the yellow cow's meat can cure me."),
 ("p4s8c",4,8,"FATHER","The cow? …If it will make you well… all right.","گاو؟ …اگر حالت را خوب می‌کند… باشد.",
  "The cow? ... If it will make you well... all right."),
 # s9 the cow's goodbye at night; the morning after (the cow is led away, not shown); the jar under the tree
 ("p4s9a",4,9,"GIRL_16","Mother! They want to take you away!","مادر! می‌خواهند تو را ببرند!",None),
 ("p4s9b",4,9,"COW","Don't be sad, my moon. Don't eat my meat.","غصه نخور، ماهِ من. از گوشتِ من نخور.",None),
 ("p4s9c",4,9,"COW","Keep my bones in a jar, and bury them under the tree.","استخوان‌هایم را توی یک کوزه بگذار، و زیرِ درخت چالشان کن.",None),
 ("p4s9d",4,9,"NARRATOR","In the morning, the yellow cow was taken away… and the girl did as her mother said.",
  "صبح، گاوِ زرد را بردند… و دختر همان کاری را کرد که مادرش گفته بود.",
  "In the morning, the yellow cow was taken away... and the girl did as her mother said."),
 # s10 the king's festival; the rice and the lentils
 ("p4s10a",4,10,"NARRATOR","Then one day, the king held a great festival… and every girl in town was invited.",
  "تا این‌که یک روز، پادشاه جشنِ بزرگی گرفت… و همه‌ی دخترهای شهر دعوت بودند.",
  "Then one day, the king held a great festival... and every girl in town was invited."),
 ("p4s10b",4,10,"MOLLA_BAJI_SHARP","Sort the rice from the lentils before we come back!","تا برگردیم، برنج‌ها را از عدس‌ها جدا کن!",None),
 ("p4s10c",4,10,"STEPSISTER_16","Every grain! Ha!","تک‌تکِ دانه‌ها را! ها!","Every grain! Ha ha!"),
 ("p4s10d",4,10,"GIRL_16","Before night? It's impossible…","تا شب؟ غیرممکن است…","Before night? It's impossible..."),
 # ---------------------------------------------------------------- part 5 · The Shoe
 # s1 hook: the family rooster on the oven's lid in the yard, crowing the truth
 ("p5s1a",5,1,"ROOSTER","Cock-a-doodle-doo! The moon is in the oven!","قوقولی‌قوقو! ماه توی تنور است!","Cock a doodle doo! The moon is in the oven!"),
 # s3 the heap of rice and lentils (where part 4 ended): her mother's voice from the tree; the hen and her chicks sort the grains
 ("p5s3a",5,3,"COW","Don't cry, my moon.","گریه نکن، ماهِ من.",None),
 ("p5s3b",5,3,"GIRL_16","Mother…?","مادر…؟","Mother...?"),
 ("p5s3c",5,3,"NARRATOR","Then a little hen and her chicks came… and grain by grain, they sorted it all.",
  "آن‌وقت یک مرغِ کوچک با جوجه‌هایش آمد… و دانه به دانه، همه را جدا کردند.",
  "Then a little hen and her chicks came... and grain by grain, they sorted it all."),
 ("p5s3d",5,3,"GIRL_16","Thank you, little ones!","ممنونم، کوچولوها!",None),
 ("p5s3e",5,3,"COW","Now, go to the jar under the tree.","حالا، برو سراغِ کوزه‌ی زیرِ درخت.",None),
 # s4 the jar under the pomegranate tree: a dress like the night sky and a pair of golden shoes
 ("p5s4a",5,4,"GIRL_16","A dress… and golden shoes!","یک لباس… و کفش‌های طلایی!","A dress... and golden shoes!"),
 ("p5s4b",5,4,"COW","Go to the festival, my moon. But come home before them.","برو به جشن، ماهِ من. امّا پیش از آن‌ها به خانه برگرد.",None),
 # s5 the king's festival at night
 ("p5s5a",5,5,"NARRATOR","At the king's festival, everyone turned to look… The girl shone like the moon.",
  "در جشنِ پادشاه، همه برگشتند و نگاه کردند… دختر مثلِ ماه می‌درخشید.",
  "At the king's festival, everyone turned to look... The girl shone like the moon."),
 ("p5s5b",5,5,"MOLLA_BAJI","Who is that girl?","آن دختر کیست؟",None),
 ("p5s5c",5,5,"STEPSISTER_16","She looks like… no. It can't be her!","شبیهِ… نه. امکان ندارد خودش باشد!","She looks like... no. It can't be her!"),
 ("p5s5d",5,5,"GIRL_16_W","I must go home… before them!","باید به خانه بروم… پیش از آن‌ها!","I must go home... before them!"),
 # s6 the stream at night: a shoe slips off; home before them
 ("p5s6a",5,6,"GIRL_16","My shoe!","کفشم!",None),
 ("p5s6b",5,6,"GIRL_16","No time!","وقت نیست!",None),
 ("p5s6c",5,6,"MOLLA_BAJI_SHARP","You… sorted it ALL?!","تو… همه‌اش را جدا کردی؟!","You... sorted it all?!"),
 # s7 the next morning: the king's son at the stream; the queen's search
 ("p5s7a",5,7,"NARRATOR","The next morning, the king's son came to the stream… but his horse would not drink.",
  "صبحِ روزِ بعد، پسرِ پادشاه کنارِ نهر آمد… امّا اسبش آب نمی‌خورد.",
  "The next morning, the king's son came to the stream... but his horse would not drink."),
 ("p5s7b",5,7,"PRINCE","A golden shoe… Who does it belong to?","یک لنگه کفشِ طلایی… مالِ کیست؟","A golden shoe... Who does it belong to?"),
 ("p5s7c",5,7,"NARRATOR","So the queen went from house to house… and tried the shoe on every girl.",
  "پس ملکه خانه به خانه رفت… و کفش را پای همه‌ی دخترها امتحان کرد.",
  "So the queen went from house to house... and tried the shoe on every girl."),
 # s8 the yard: the girl hidden in the cold oven; the stepsister tries the shoe
 ("p5s8a",5,8,"MOLLA_BAJI_SHARP","The queen is coming! Quick… into the oven!","ملکه دارد می‌آید! زود… برو توی تنور!","The queen is coming! Quick... into the oven!"),
 ("p5s8b",5,8,"MOLLA_BAJI_W","And not a sound!","و صدایت درنیاید!",None),
 ("p5s8c",5,8,"STEPSISTER_16","It fits! It fits perfectly!","اندازه است! کاملاً اندازه است!",None),
 ("p5s8d",5,8,"QUEEN","No. It does not. Is there no other girl here?","نه. اندازه نیست. دخترِ دیگری این‌جا نیست؟",None),
 ("p5s8e",5,8,"MOLLA_BAJI","No other girl, Your Majesty!","هیچ دخترِ دیگری نیست، علیاحضرت!",None),
 # s9 the rooster tells; the oven is opened; the shoe fits
 ("p5s9a",5,9,"ROOSTER","Cock-a-doodle-doo! The moon is in the oven!","قوقولی‌قوقو! ماه توی تنور است!","Cock a doodle doo! The moon is in the oven!"),
 ("p5s9b",5,9,"MOLLA_BAJI_SHARP","Shoo! Silly bird!","کیش! پرنده‌ی احمق!",None),
 ("p5s9c",5,9,"QUEEN","Open the oven.","تنور را باز کنید.",None),
 ("p5s9d",5,9,"NARRATOR","And the golden shoe fit her… perfectly.","و کفشِ طلایی… درست اندازه‌ی پایش بود.","And the golden shoe fit her... perfectly."),
 # s10 the wedding; the stepmother and her daughter walk away
 ("p5s10a",5,10,"NARRATOR","And so the girl with the moon on her forehead married the king's son.",
  "و این‌طور شد که دختری که ماه روی پیشانی‌اش بود، با پسرِ پادشاه عروسی کرد.",None),
 ("p5s10b",5,10,"NARRATOR","And Molla Baji and her daughter? They walked away… in shame.","و ملاباجی و دخترش؟ سرافکنده رفتند…",
  "And Molla Baajee and her daughter? They walked away... in shame."),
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
 # part 4: the stepsister at 16 (165 as when she was a child, two semitones up instead of four: still whiny); Molla Baji pretending to be
 # ill (260 slowed, a weak tremble: see FX)
 "STEPSISTER_16": (165, 1.0, 2, 1.0), "MOLLA_BAJI_ILL": (260, 1.2, 0, 1.0),
 # part 5: the king's son (620: a young, gentle man), the queen his mother (240 a semitone down, a little slow: dignified), the family's
 # rooster (270 five semitones up and quick: a cocky little crower)
 "PRINCE": (620, 1.05, 0, 1.0), "QUEEN": (240, 1.1, -1, 1.0), "ROOSTER": (270, 0.95, 5, 1.05),
}
# per-line length factors (slower takes)
SPEED = {"p1s1a": 1.15, "p1s3d": 1.1, "p1s5e": 0.92, "p1s6e": 1.35, "p1s6g": 1.05, "p1s7e": 1.1, "p1s7f": 1.2,
         "p2s1a": 1.1, "p2s4b": 1.35, "p2s5a": 1.1, "p2s5e": 1.05, "p2s7b": 1.15, "p2s7c": 1.3, "p2s3g": 1.08, "p2s5d": 1.1, "p2s6a": 1.15,
         # part 3: the div speaks a little faster than behind her door (she is talking now, not booming); the white water and the light slower
         "p3s1a": 0.85, "p3s3e": 0.85, "p3s3g": 0.82, "p3s4b": 0.82, "p3s4e": 0.8, "p3s4g": 1.0, "p3s5a": 0.85, "p3s5c": 0.82, "p3s5d": 0.85,
         "p3s6a": 0.82, "p3s6b": 0.82, "p3s3d": 1.1, "p3s4c": 1.15, "p3s6c": 1.1, "p3s7b": 1.05, "p3s7c": 1.05, "p3s7d": 1.4, "p3s7e": 1.05,
         "p3s8a": 1.05, "p3s8c": 1.4,
         # part 4: the div as in part 3; the stepsister quick and bossy; the cow's goodbye slow
         "p4s4d": 0.85, "p4s5a": 0.82, "p4s5d": 0.85, "p4s5f": 0.82, "p4s5g": 0.82, "p4s3a": 1.05, "p4s3b": 1.1, "p4s3f": 1.1,
         "p4s7d": 1.1, "p4s8a": 1.05, "p4s8c": 1.1, "p4s9b": 1.08, "p4s9c": 1.08, "p4s10d": 1.15,
         # part 5: her mother's voice slow and soft; the narrator's last lines unhurried
         "p5s3a": 1.12, "p5s3b": 1.2, "p5s3e": 1.08, "p5s4a": 1.1, "p5s4b": 1.06, "p5s5d": 1.0, "p5s6c": 1.1, "p5s7b": 1.08, "p5s8b": 1.05,
         "p5s9d": 1.12, "p5s10a": 1.05, "p5s10b": 1.08}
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
 # part 4: the bottom of the well; the div's door; her house; the shaft; the cow; Molla Baji's fake illness (a weak tremble)
 "p4s4b": "aecho=0.8:0.6:70:0.3", "p4s4c": "aecho=0.8:0.6:70:0.3", "p4s4e": "aecho=0.8:0.6:70:0.28",
 "p4s4d": "aecho=0.8:0.6:110:0.32",
 "p4s5a": "aecho=0.8:0.5:45:0.16", "p4s5b": "aecho=0.8:0.5:45:0.12", "p4s5d": "aecho=0.8:0.5:45:0.16", "p4s5e": "aecho=0.8:0.5:45:0.12",
 "p4s5f": "aecho=0.8:0.5:45:0.16", "p4s5g": "aecho=0.8:0.5:45:0.16", "p4s5h": "aecho=0.8:0.5:45:0.12",
 "p4s6a": "aecho=0.8:0.6:70:0.26",
 "p4s9b": "aecho=0.8:0.55:60:0.22", "p4s9c": "aecho=0.8:0.55:60:0.22",
 "p4s8b": "vibrato=f=5:d=0.22",
 "p4s9a": "vibrato=f=5.5:d=0.12",              # the girl near tears
 # part 5: her mother's voice from the jar under the tree (the cow's soft magic); the girl's breathless whisper at the festival
 "p5s3a": "aecho=0.8:0.55:60:0.22", "p5s3e": "aecho=0.8:0.55:60:0.22", "p5s4b": "aecho=0.8:0.55:60:0.22",
 "p5s3b": "vibrato=f=5.5:d=0.1",
}
