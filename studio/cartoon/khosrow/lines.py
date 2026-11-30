# Lines of this series: (id, part, scene, speaker, display_en, fa, tts_text or None)
# ids: p<part>s<scene><letter>, e.g. "p1s2a". tts_text only when the voice needs a respelling of names.
# Names for the voice: Khosrow "Khosro", Shirin "Sheereen", Shapur "Shaapoor", Anushirvan "Anoosheervaan", Mahin Banu "Maheen Baanoo",
# Shabdiz "Shabdeez", Mada'in "Madaa-een", Farhad "Farhaad".
LINES = [
 # ---- part 1 · Shapur the Painter (Nizami: young Khosrow, son of King Hormoz and grandson of Anushirvan; his men damage a farmer's field
 # and vines and his father punishes him; he asks his father's pardon humbly; that night his grandfather Anushirvan comes to him in a dream
 # and promises him four gifts for his patience: a sweet beloved (Shirin), the black horse Shabdiz, the throne Taqdis and the musician
 # Barbad; his friend Shapur, a painter who has travelled everywhere, tells him of Mahin Banu, queen of Armenia, of her niece Shirin and
 # of the horse Shabdiz; Khosrow falls in love with what he hears and sends Shapur to Armenia). Hook: Farhad on Mount Bisotun (part 7).
 ("p1s1a",1,1,"FARHAD","For you, Shirin… I will cut this mountain!","به خاطرِ تو، شیرین… این کوه را می‌بُرم!",
  "For you, Sheereen... I will cut this mountain!"),
 ("p1s3a",1,3,"NARRATOR","Fourteen hundred years ago, in the city of Mada'in…","هزار و چهارصد سال پیش، در شهرِ مدائن…",
  "Fourteen hundred years ago, in the city of Madaa-een..."),
 ("p1s3b",1,3,"NARRATOR","…lived a young prince named Khosrow.","…شاهزاده‌ی جوانی به نامِ خسرو زندگی می‌کرد.","lived a young prince, named Khosro."),
 ("p1s3c",1,3,"NARRATOR","His father was King Hormoz… and his grandfather was the great Anushirvan.",
  "پدرش هرمزشاه بود… و پدربزرگش، انوشیروانِ بزرگ.","His father was King Hormoz. And his grandfather, was the great Anoosheervaan."),
 ("p1s3d",1,3,"FARMER","My king! The prince's horse ate my field… and his men took my grapes!",
  "پادشاها! اسبِ شاهزاده کشتزارم را خورد… و همراهانش انگورهایم را چیدند!","My king! The prince's horse ate my field. And his men took my grapes!"),
 ("p1s3e",1,3,"HORMOZ","Khosrow! Is this true?","خسرو! این راست است؟","Khosro! Is this true?"),
 ("p1s3f",1,3,"KHOSROW","It's true, Father. I was wrong… I'm sorry.","راست است، پدر. اشتباه کردم… متأسفم.","It's true, Father. I was wrong. I'm sorry."),
 ("p1s3g",1,3,"HORMOZ","Then pay him for everything. A king must be fair to everyone.","پس تاوانِ همه را به او بده. پادشاه باید با همه عادل باشد.",None),
 ("p1s4a",1,4,"NARRATOR","That night, Khosrow had a dream.","آن شب، خسرو خوابی دید.","That night, Khosro had a dream."),
 ("p1s4b",1,4,"ANUSHIRVAN","Khosrow, my child. You said sorry like a true king.","خسرو، فرزندم. مثلِ یک پادشاهِ واقعی عذر خواستی.",
  "Khosro, my child. You said sorry, like a true king."),
 ("p1s4c",1,4,"ANUSHIRVAN","So I bring you four gifts.","پس چهار هدیه برایت آورده‌ام.",None),
 ("p1s4d",1,4,"ANUSHIRVAN","A wife, sweet as sugar… a black horse, faster than the wind…","همسری شیرین چون شکر… اسبی سیاه، تندتر از باد…",
  "A wife, sweet as sugar. A black horse, faster than the wind."),
 ("p1s4e",1,4,"ANUSHIRVAN","…a throne of gold… and a musician whose songs will touch your heart.","…تختی از طلا… و نوازنده‌ای که آوازش به دلت می‌نشیند.",
  "A throne of gold. And a musician, whose songs will touch your heart."),
 ("p1s4f",1,4,"KHOSROW","Grandfather…? Wait!","پدربزرگ…؟ صبر کن!","Grandfather? Wait!"),
 ("p1s5a",1,5,"NARRATOR","Khosrow had a friend, Shapur: a painter who had seen the whole world.","خسرو دوستی داشت به نامِ شاپور؛ نقاشی که همه‌ی دنیا را دیده بود.",
  "Khosro had a friend, Shaapoor. A painter, who had seen the whole world."),
 ("p1s5b",1,5,"KHOSROW","Shapur, I saw a wife in my dream… sweet as sugar. Is she real?","شاپور، در خواب همسری دیدم… شیرین چون شکر. واقعاً هست؟",
  "Shaapoor, I saw a wife in my dream. Sweet as sugar. Is she real?"),
 ("p1s5c",1,5,"SHAPUR","Sweet as sugar? I know her! Her name is Shirin.","شیرین چون شکر؟ می‌شناسمش! اسمش شیرین است.",
  "Sweet as sugar? I know her! Her name is, Sheereen."),
 ("p1s5d",1,5,"SHAPUR","Her aunt, Mahin Banu, is the queen of Armenia.","عمه‌اش، مهین‌بانو، ملکه‌ی ارمنستان است.",
  "Her aunt, Maheen Baanoo, is the queen of Armenia."),
 ("p1s5e",1,5,"SHAPUR","Her face is like the moon… and her hair is long and black, like the night.","صورتش مثلِ ماه است… و موهایش بلند و سیاه، مثلِ شب.",
  "Her face is like the moon. And her hair is long and black, like the night."),
 ("p1s5f",1,5,"SHAPUR","And she rides a black horse, Shabdiz… faster than the wind!","و سوارِ اسبی سیاه می‌شود به نامِ شبدیز… تندتر از باد!",
  "And she rides a black horse, Shabdeez. Faster than the wind!"),
 ("p1s5g",1,5,"KHOSROW","A black horse…? Then my dream was true!","اسبی سیاه…؟ پس خوابم راست بود!","A black horse? Then my dream was true!"),
 ("p1s6a",1,6,"KHOSROW","I have never seen her… but I already love her.","هرگز او را ندیده‌ام… ولی همین حالا دوستش دارم.",
  "I have never seen her. But I already love her."),
 ("p1s6b",1,6,"KHOSROW","Shapur, go to Armenia. Go and bring me her heart.","شاپور، به ارمنستان برو. برو و دلش را برایم بیاور.",
  "Shaapoor, go to Armenia. Go, and bring me her heart."),
 ("p1s6c",1,6,"SHAPUR","With my brushes, my prince… I can do anything.","با قلم‌موهایم، شاهزاده‌ی من… هر کاری از دستم برمی‌آید.",
  "With my brushes, my prince, I can do anything."),
 ("p1s6d",1,6,"NARRATOR","The next morning, Shapur rode to Armenia… with his brushes and a clever plan.",
  "صبحِ روزِ بعد، شاپور با قلم‌موهایش و نقشه‌ای زیرکانه راهیِ ارمنستان شد.",
  "The next morning, Shaapoor rode to Armenia. With his brushes, and a clever plan."),
]
# speaker -> (libritts speaker id, length_scale, semitone shift, volume). The narrator is the same in every series.
# Pick ids that fit each role and differ from the other roles of the same part; "_W" roles are whispers.
VOICES = {
 "NARRATOR": (90, 1.12, 0, 1.0),
 # part 1 (805, noble and sure: young Khosrow; 270 ≈ 149 Hz, quick and cheerful: Shapur the painter; 720 ≈ 95 Hz, slow and deep: King
 # Hormoz; 200 ≈ 112 Hz, quiet and old, one semitone down, with an echo (FX): Anushirvan in the dream; 660 two semitones down: the farmer;
 # 380 ≈ 89 Hz, deep, one semitone down, with an echo off the rock: Farhad on Bisotun)
 "KHOSROW": (805, 1.08, 0, 1.0), "SHAPUR": (270, 1.0, 0, 1.0), "HORMOZ": (720, 1.12, 0, 1.0), "ANUSHIRVAN": (200, 1.15, -1, 0.9),
 "FARMER": (660, 1.05, -2, 1.0), "FARHAD": (380, 1.1, -1, 1.0),
}
# slower takes for learners (per-line length factors, see voices.py)
SPEED = {lid: 1.2 for lid, part, *_ in LINES if part == 1}
SPEED.update({"p1s1a": 1.35, "p1s3f": 1.35, "p1s4b": 1.3, "p1s4d": 1.3, "p1s4e": 1.3, "p1s4f": 1.3, "p1s6a": 1.35, "p1s5g": 1.3})
# per-line ffmpeg filters (voices.py): the voice in the dream, and Farhad's call echoing off the mountain
FX = {"p1s1a": "aecho=0.8:0.6:220:0.3", "p1s4b": "aecho=0.8:0.88:70:0.16", "p1s4c": "aecho=0.8:0.88:70:0.16", "p1s4d": "aecho=0.8:0.88:70:0.16",
      "p1s4e": "aecho=0.8:0.88:70:0.16"}
