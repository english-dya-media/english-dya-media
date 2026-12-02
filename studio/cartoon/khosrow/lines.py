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
 # ---- part 2 · Three Portraits (Nizami: Shapur reaches Armenia and learns that Shirin and her companions go out to the meadows; he paints
 # Khosrow's likeness and fixes it to a tree where they rest; Shirin sees it and is struck; the companions take it for the work of spirits and
 # hide it; it happens again the next day, and the third time Shirin finds it herself; she asks for the painter; Shapur comes, tells her who
 # the young man is, gives her Khosrow's ring and tells her to ride Shabdiz to Mada'in; before dawn she rides away alone). Hook: day three.
 ("p2s1a",2,1,"SHIRIN","Who are you…? Why can't I forget your face?","تو کیستی…؟ چرا نمی‌توانم چهره‌ات را فراموش کنم؟",
  "Who are you? Why can't I forget your face?"),
 ("p2s3a",2,3,"NARRATOR","Shapur rode for many days… to the green hills of Armenia.","شاپور روزهای زیادی اسب راند… تا به تپه‌های سبزِ ارمنستان رسید.",
  "Shaapoor rode for many days, to the green hills of Armenia."),
 ("p2s3b",2,3,"NARRATOR","Every morning, Princess Shirin came to this meadow with her ladies.","هر صبح، شاهزاده شیرین با ندیمه‌هایش به این چمنزار می‌آمد.",
  "Every morning, Princess Sheereen came to this meadow, with her ladies."),
 ("p2s3c",2,3,"SHAPUR_W","Now, my little painting… go and do your work.","حالا، نقاشیِ کوچکِ من… برو و کارت را بکن.",
  "Now, my little painting. Go, and do your work."),
 ("p2s3d",2,3,"LADY_A","Look! There's a painting on the tree!","نگاه کنید! یک نقاشی روی درخت است!",None),
 ("p2s3e",2,3,"SHIRIN","Who is this young man? His face is like the sun…","این مردِ جوان کیست؟ چهره‌اش مثلِ خورشید است…",
  "Who is this young man? His face, is like the sun."),
 ("p2s3f",2,3,"LADY_B","My lady, it's magic! Don't look at it!","بانوی من، این جادوست! نگاهش نکنید!",None),
 ("p2s3g",2,3,"LADY_A","Quick, take it down! Forget it, Princess.","زود، پایینش بیاور! فراموشش کنید، بانو.",
  "Quick, take it down! Forget it, Princess."),
 ("p2s3h",2,3,"SHIRIN","Forget it…? How can I?","فراموشش کنم…؟ چطور می‌توانم؟","Forget it? How can I?"),
 ("p2s4a",2,4,"NARRATOR","The next morning, the painting was there again… on another tree.","صبحِ روزِ بعد، نقاشی دوباره آنجا بود… روی درختی دیگر.",
  "The next morning, the painting was there again. On another tree."),
 ("p2s4b",2,4,"LADY_A","Again?! Hide it, quick… before she sees it!","باز هم؟! زود قایمش کن… قبل از اینکه ببیند!","Again? Hide it, quick! Before she sees it!"),
 ("p2s4c",2,4,"NARRATOR","On the third morning, Shirin went to the tree alone.","صبحِ روزِ سوم، شیرین تنها به سراغِ درخت رفت.",
  "On the third morning, Sheereen went to the tree, alone."),
 ("p2s4d",2,4,"SHIRIN","This time, nobody will take you away from me.","این بار، هیچ‌کس تو را از من نمی‌گیرد.",
  "This time, nobody will take you away from me."),
 ("p2s4e",2,4,"SHIRIN","Who painted this? Come out! I won't hurt you.","چه کسی این را کشیده؟ بیرون بیا! کاری به کارت ندارم.",
  "Who painted this? Come out! I won't hurt you."),
 ("p2s4f",2,4,"SHAPUR","I did, Princess. My name is Shapur.","من کشیدم، بانو. اسمم شاپور است.","I did, Princess. My name is Shaapoor."),
 ("p2s5a",2,5,"SHIRIN","Then tell me, Shapur. Who is he?","پس بگو، شاپور. او کیست؟","Then tell me, Shaapoor. Who is he?"),
 ("p2s5b",2,5,"SHAPUR","He is Khosrow, the prince of Iran… and he loves you.","او خسرو است، شاهزاده‌ی ایران… و تو را دوست دارد.",
  "He is Khosro, the prince of Iran. And he loves you."),
 ("p2s5c",2,5,"SHIRIN","Loves me? But he has never seen me!","مرا دوست دارد؟ ولی او هرگز مرا ندیده!",None),
 ("p2s5d",2,5,"SHAPUR","I told him about you. Now he dreams of you every night.","من از تو برایش گفتم. حالا هر شب خوابت را می‌بیند.",
  "I told him about you. Now, he dreams of you every night."),
 ("p2s5e",2,5,"SHAPUR","This is his ring. He sends it to you… with his heart.","این انگشترِ اوست. آن را برایت فرستاده… همراه با دلش.",
  "This is his ring. He sends it to you, with his heart."),
 ("p2s5f",2,5,"SHIRIN","What should I do?","چه کار کنم؟",None),
 ("p2s5g",2,5,"SHAPUR","Come to Mada'in. Ride Shabdiz… nobody can catch him.","به مدائن بیا. سوارِ شبدیز شو… هیچ‌کس به گردش نمی‌رسد.",
  "Come to Madaa-een. Ride Shabdeez. Nobody can catch him."),
 ("p2s6a",2,6,"SHIRIN","Forgive me, Aunt… I have to go.","مرا ببخش، عمه‌جان… باید بروم.","Forgive me, Aunt. I have to go."),
 ("p2s6b",2,6,"SHIRIN","Shabdiz… take me to Mada'in. Run like the wind!","شبدیز… مرا به مدائن ببر. مثلِ باد بتاز!",
  "Shabdeez. Take me to Madaa-een. Run, like the wind!"),
 ("p2s6c",2,6,"NARRATOR","Before the sun came up, Shirin was gone… alone, on the fastest horse in the world.",
  "پیش از طلوعِ آفتاب، شیرین رفته بود… تنها، سوار بر تندروترین اسبِ دنیا.",
  "Before the sun came up, Sheereen was gone. Alone, on the fastest horse in the world."),
 ("p2s6d",2,6,"NARRATOR","And at that same hour, far away… Khosrow was riding out of Mada'in.","و در همان ساعت، دورتر… خسرو از مدائن بیرون می‌رفت.",
  "And at that same hour, far away, Khosro was riding out of Madaa-een."),
 # ---- part 3 · The Spring (Nizami: jealous men make King Hormoz believe his son wants the throne; the old counsellor Bozorg-Omid tells
 # Khosrow to leave Mada'in for a while; Khosrow tells his servants that if a girl comes on a black horse they must take care of her, and
 # rides towards Armenia; Shirin, tired from the road, stops at a spring to wash; Khosrow passes and sees her from far away; their eyes
 # meet, she rides on and neither knows the other; she reaches Mada'in and he is gone; he reaches Armenia, where Mahin Banu welcomes him;
 # Shapur returns: the girl at the spring was Shirin; Khosrow sends him to bring her back; then news comes that Hormoz is dead, and
 # Khosrow must go back to Mada'in to be king). Hook: the spring.
 ("p3s3a",3,3,"NARRATOR","In Mada'in, jealous men told the king lies about his son.","در مدائن، مردانی حسود درباره‌ی پسرِ شاه به او دروغ گفتند.",
  "In Madaa-een, jealous men told the king lies about his son."),
 ("p3s3b",3,3,"COURTIER","My king… the prince wants your throne!","پادشاها… شاهزاده تختِ شما را می‌خواهد!","My king. The prince wants your throne!"),
 ("p3s3c",3,3,"HORMOZ","My own son? Bring him to me!","پسرِ خودم؟ او را پیشِ من بیاورید!",None),
 ("p3s3d",3,3,"COUNSELLOR","Prince, your father is angry. Leave the city tonight.","شاهزاده، پدرت خشمگین است. امشب از شهر برو.",
  "Prince, your father is angry. Leave the city, tonight."),
 ("p3s3e",3,3,"KHOSROW","Then I'll go to Armenia… to Shirin.","پس به ارمنستان می‌روم… پیشِ شیرین.","Then I'll go to Armenia. To Sheereen."),
 ("p3s3f",3,3,"KHOSROW","If a girl comes here on a black horse… take care of her.","اگر دختری سوار بر اسبی سیاه به اینجا آمد… از او مراقبت کنید.",
  "If a girl comes here on a black horse, take care of her."),
 ("p3s4a",3,4,"NARRATOR","Shirin rode for many days. Tired and dusty, she stopped at a spring.","شیرین روزهای زیادی اسب راند. خسته و خاک‌آلود، کنارِ چشمه‌ای ایستاد.",
  "Sheereen rode for many days. Tired and dusty, she stopped at a spring."),
 ("p3s4b",3,4,"SHIRIN","Rest, Shabdiz. Drink… we're almost there.","استراحت کن، شبدیز. آب بخور… دیگر نزدیکیم.","Rest, Shabdeez. Drink. We're almost there."),
 ("p3s4c",3,4,"NARRATOR","At that moment, a young rider came down the hill…","در همان لحظه، سوارِ جوانی از تپه پایین آمد…",
  "At that moment, a young rider came down the hill."),
 ("p3s4d",3,4,"KHOSROW","Who is she…? She's like the moon in the water.","او کیست…؟ مثلِ ماه است در آب.","Who is she? She's like the moon, in the water."),
 ("p3s4e",3,4,"NARRATOR","Their eyes met… but neither knew who the other was.","نگاهشان به هم افتاد… ولی هیچ‌کدام نمی‌دانست دیگری کیست.",
  "Their eyes met. But neither knew who the other was."),
 ("p3s4f",3,4,"SHIRIN","A stranger! Quick, Shabdiz… let's go!","یک غریبه! زود باش، شبدیز… برویم!","A stranger! Quick, Shabdeez! Let's go!"),
 ("p3s4g",3,4,"KHOSROW","Wait…! She's gone.","صبر کن…! رفت.","Wait! She's gone."),
 ("p3s5a",3,5,"NARRATOR","Shirin reached Mada'in…","شیرین به مدائن رسید…","Sheereen reached Madaa-een."),
 ("p3s5b",3,5,"MAID","Welcome, lady. The prince told us about you… but he has gone away.","خوش آمدید، بانو. شاهزاده درباره‌ی شما به ما گفته بود… ولی او رفته است.",
  "Welcome, lady. The prince told us about you. But he has gone away."),
 ("p3s5c",3,5,"SHIRIN","Gone? Where?","رفته؟ کجا؟",None),
 ("p3s5d",3,5,"MAID","To Armenia.","به ارمنستان.",None),
 ("p3s5e",3,5,"SHIRIN","To Armenia…? And I came all the way here!","به ارمنستان…؟ و من این همه راه را تا اینجا آمدم!",
  "To Armenia? And I came all the way here!"),
 ("p3s5f",3,5,"NARRATOR","And Khosrow reached Armenia.","و خسرو به ارمنستان رسید.","And Khosro reached Armenia."),
 ("p3s5g",3,5,"MAHIN_BANU","Welcome, Prince of Iran. My home is your home.","خوش آمدی، شاهزاده‌ی ایران. خانه‌ی من خانه‌ی توست.",None),
 ("p3s5h",3,5,"KHOSROW","Thank you, my queen. But… where is Shirin?","سپاسگزارم، ملکه. ولی… شیرین کجاست؟","Thank you, my queen. But, where is Sheereen?"),
 ("p3s5i",3,5,"MAHIN_BANU","She rode away on Shabdiz… and nobody knows where.","سوار بر شبدیز رفت… و هیچ‌کس نمی‌داند کجا.",
  "She rode away on Shabdeez. And nobody knows where."),
 ("p3s6a",3,6,"SHAPUR","My prince! The girl at the spring… was Shirin!","شاهزاده‌ی من! آن دخترِ کنارِ چشمه… شیرین بود!",
  "My prince! The girl at the spring, was Sheereen!"),
 ("p3s6b",3,6,"KHOSROW","Shirin?! And I let her go…","شیرین؟! و من گذاشتم برود…","Sheereen? And I let her go."),
 ("p3s6c",3,6,"SHAPUR","She's in Mada'in now… in your palace.","او حالا در مدائن است… در کاخِ تو.","She's in Madaa-een now. In your palace."),
 ("p3s6d",3,6,"KHOSROW","Then bring her back to me, Shapur. Go!","پس او را پیشِ من برگردان، شاپور. برو!","Then bring her back to me, Shaapoor. Go!"),
 ("p3s6e",3,6,"MESSENGER","Prince Khosrow! Your father, the king… is dead.","شاهزاده خسرو! پدرتان، پادشاه… درگذشت.",
  "Prince Khosro! Your father, the king, is dead."),
 ("p3s6f",3,6,"MESSENGER","Iran needs a king. Come back to Mada'in!","ایران پادشاه می‌خواهد. به مدائن برگردید!","Iran needs a king. Come back to Madaa-een!"),
 ("p3s6g",3,6,"KHOSROW","My father…","پدرم…","My father."),
 ("p3s6h",3,6,"NARRATOR","So Khosrow rode back to Mada'in to be king… and once again, he missed Shirin.",
  "پس خسرو برای پادشاهی به مدائن برگشت… و باز هم، شیرین را ندید.",
  "So Khosro rode back to Madaa-een, to be king. And once again, he missed Sheereen."),
 # ---- part 4 · The Rebel General (Nizami: Khosrow is crowned in Mada'in; the general Bahram Chubin rebels and the army goes over to him;
 # Khosrow leaves the throne by night and goes to Armenia (the plain of Mughan); Shapur has brought Shirin home to Armenia; out hunting,
 # Khosrow meets Shirin and her ladies riding; Mahin Banu welcomes him with feasts and warns Shirin not to give herself to him before
 # marriage; days of hunting, feasts and polo, Shirin and her ladies playing too; Khosrow asks for her love; Shirin answers that a king
 # whose throne is in Bahram's hands should not spend his days in feasting: win back your kingdom first, then come as a husband; hurt,
 # Khosrow rides away to Rome to ask the emperor for an army). Hook: the polo game.
 ("p4s3a",4,3,"NARRATOR","In Mada'in, Khosrow was crowned King of Iran.","در مدائن، خسرو تاج بر سر گذاشت و شاهِ ایران شد.",
  "In Madaa-een, Khosro was crowned King of Iran."),
 ("p4s3b",4,3,"NARRATOR","But the great general Bahram Chubin wanted the throne for himself.","اما سردارِ بزرگ، بهرامِ چوبین، تخت را برای خودش می‌خواست.",
  "But the great general, Bahraam Choobeen, wanted the throne for himself."),
 ("p4s3c",4,3,"BAHRAM","Khosrow is just a boy. The army is with me… and soon, the throne!","خسرو فقط یک پسربچه است. سپاه با من است… و به‌زودی، تخت هم!",
  "Khosro is just a boy. The army is with me. And soon, the throne!"),
 ("p4s3d",4,3,"COUNSELLOR","My king, Bahram is coming with a great army.","پادشاها، بهرام با سپاهی بزرگ می‌آید.",
  "My king, Bahraam is coming, with a great army."),
 ("p4s3e",4,3,"KHOSROW","And my soldiers are leaving me… I can't fight him. Not now.","و سربازانم مرا تنها می‌گذارند… نمی‌توانم با او بجنگم. نه حالا.",
  "And my soldiers are leaving me. I can't fight him. Not now."),
 ("p4s3f",4,3,"COUNSELLOR","Then go, my king. Stay alive… and come back.","پس برو، پادشاها. زنده بمان… و برگرد.",
  "Then go, my king. Stay alive. And come back."),
 ("p4s3g",4,3,"NARRATOR","That night, the young king rode away from Mada'in… to Armenia.","آن شب، شاهِ جوان از مدائن بیرون رفت… به سوی ارمنستان.",
  "That night, the young king rode away from Madaa-een. To Armenia."),
 ("p4s4a",4,4,"NARRATOR","Shapur had already taken Shirin home to Armenia.","شاپور پیش از آن، شیرین را به ارمنستان برگردانده بود.",
  "Shaapoor had already taken Sheereen home, to Armenia."),
 ("p4s4b",4,4,"NARRATOR","One morning, the king went hunting in the green hills…","یک روز صبح، شاه در تپه‌های سبز به شکار رفت…",None),
 ("p4s4c",4,4,"KHOSROW","That black horse…! The girl from the spring!","آن اسبِ سیاه…! دخترِ کنارِ چشمه!",None),
 ("p4s4d",4,4,"SHIRIN","The man in the painting…? Are you Khosrow?","مردِ توی نقاشی…؟ تو خسروی؟","The man in the painting? Are you Khosro?"),
 ("p4s4e",4,4,"KHOSROW","I am. And you are Shirin… at last!","هستم. و تو شیرینی… بالاخره!","I am. And you are Sheereen. At last!"),
 ("p4s4f",4,4,"NARRATOR","Mahin Banu welcomed the king with a great feast.","مهین‌بانو با جشنی بزرگ از شاه پذیرایی کرد.",
  "Maheen Baanoo welcomed the king, with a great feast."),
 ("p4s4g",4,4,"MAHIN_BANU","Be careful, my dear. If he loves you, he must marry you first.","مراقب باش، عزیزم. اگر دوستت دارد، اول باید با تو ازدواج کند.",
  "Be careful, my dear. If he loves you, he must marry you first."),
 ("p4s4h",4,4,"SHIRIN","Don't worry, Aunt. I won't forget.","نگران نباش، عمه‌جان. فراموش نمی‌کنم.",None),
 ("p4s5a",4,5,"NARRATOR","There were hunts and feasts every day… and one day, a game of polo.","هر روز شکار بود و جشن… و یک روز، بازیِ چوگان.",
  "There were hunts and feasts every day. And one day, a game of polo."),
 ("p4s5b",4,5,"LADY_A","Go, my lady! Hit it!","برو، بانوی من! بزن!",None),
 ("p4s5c",4,5,"KHOSROW","Who taught you to play like that?","چه کسی این‌طور بازی کردن را یادت داد؟",None),
 ("p4s5d",4,5,"SHIRIN","Nobody! Now catch me, if you can!","هیچ‌کس! حالا اگر می‌توانی، به من برس!",None),
 ("p4s6a",4,6,"KHOSROW","Shirin, I love you. Why do you keep me waiting?","شیرین، دوستت دارم. چرا مرا منتظر نگه می‌داری؟",
  "Sheereen, I love you. Why do you keep me waiting?"),
 ("p4s6b",4,6,"SHIRIN","I love you too. But you play polo… while Bahram sits on your throne!","من هم دوستت دارم. ولی تو چوگان بازی می‌کنی… و بهرام روی تختِ تو نشسته!",
  "I love you too. But you play polo, while Bahraam sits on your throne!"),
 ("p4s6c",4,6,"SHIRIN","Go and win back your throne. Then ask for my hand… and I'll be your wife.","برو و تختت را پس بگیر. بعد از من خواستگاری کن… و من همسرت می‌شوم.",
  "Go, and win back your throne. Then ask for my hand. And I'll be your wife."),
 ("p4s6d",4,6,"KHOSROW","Then I'll go to Rome. The emperor will give me an army!","پس به روم می‌روم. امپراتور به من سپاه می‌دهد!",None),
 ("p4s6e",4,6,"NARRATOR","The next morning, Khosrow rode away to Rome…","صبحِ روزِ بعد، خسرو به سوی روم رفت…","The next morning, Khosro rode away, to Rome."),
 ("p4s6f",4,6,"SHIRIN","Come back to me, Khosrow… as a king.","پیشم برگرد، خسرو… مثلِ یک پادشاه.","Come back to me, Khosro. As a king."),
 ("p4s6g",4,6,"NARRATOR","But in Rome, he would meet another princess…","اما در روم، با شاهزاده‌خانمِ دیگری آشنا می‌شد…",None),
 # ---- part 5 · Maryam (Nizami: Khosrow goes to Rome; the emperor (Caesar) gives him an army and his daughter Maryam as his wife; Maryam
 # will not let him take another wife; with the Roman army Khosrow comes back, Bahram's army leaves him and Bahram flees to the east;
 # Khosrow is king again with Maryam as his queen; in Armenia Mahin Banu dies (only told) and Shirin becomes queen; she hears that
 # Khosrow has married; in time she leaves her kingdom and lives alone near Mada'in in a palace on a hot, dry plain; milk is brought to her
 # from far pastures, and Shapur speaks of Farhad, a master who cuts stone). Hook: Maryam's promise.
 ("p5s3a",5,3,"NARRATOR","Khosrow rode west for many weeks… to Rome.","خسرو هفته‌ها به سوی غرب اسب راند… تا به روم رسید.",
  "Khosro rode west for many weeks. To Rome."),
 ("p5s3b",5,3,"CAESAR","So Bahram took your throne? I will give you an army.","پس بهرام تختت را گرفته؟ به تو سپاه می‌دهم.",
  "So Bahraam took your throne? I will give you an army."),
 ("p5s3c",5,3,"CAESAR","And one more gift… my daughter, Maryam.","و یک هدیه‌ی دیگر… دخترم، مریم.","And one more gift. My daughter, Maryam."),
 ("p5s3d",5,3,"MARYAM","I will be your wife, King of Iran.","من همسرِ تو می‌شوم، شاهِ ایران.",None),
 ("p5s3e",5,3,"MARYAM","Promise me, Khosrow… no other wife. Ever.","به من قول بده، خسرو… هیچ همسرِ دیگری نگیری. هرگز.",
  "Promise me, Khosro. No other wife. Ever."),
 ("p5s3f",5,3,"KHOSROW","…I promise.","…قول می‌دهم.","I promise."),
 ("p5s3g",5,3,"NARRATOR","But in his heart, he was thinking of Shirin.","اما در دلش، به شیرین فکر می‌کرد.",
  "But in his heart, he was thinking of Sheereen."),
 ("p5s4a",5,4,"NARRATOR","With the Roman army, Khosrow marched back to Iran.","خسرو با سپاهِ روم به ایران برگشت.",
  "With the Roman army, Khosro marched back to Iran."),
 ("p5s4b",5,4,"KHOSROW","Soldiers of Iran! I am your king. Come back to me!","سربازانِ ایران! من شاهِ شما هستم. به سوی من برگردید!",None),
 ("p5s4c",5,4,"NARRATOR","One by one, Bahram's soldiers came back to their king… and Bahram fled to the east.",
  "یکی‌یکی، سربازانِ بهرام نزدِ شاهشان برگشتند… و بهرام به شرق گریخت.",
  "One by one, Bahraam's soldiers came back to their king. And Bahraam fled, to the east."),
 ("p5s4d",5,4,"NARRATOR","Khosrow was king again… and Maryam was his queen.","خسرو دوباره شاه شد… و مریم ملکه‌اش.",
  "Khosro was king again. And Maryam was his queen."),
 ("p5s5a",5,5,"NARRATOR","In Armenia, old Mahin Banu passed away…","در ارمنستان، مهین‌بانوی پیر از دنیا رفت…",
  "In Armenia, old Maheen Baanoo passed away."),
 ("p5s5b",5,5,"NARRATOR","…and Shirin became Queen of Armenia.","…و شیرین ملکه‌ی ارمنستان شد.","And Sheereen became Queen of Armenia."),
 ("p5s5c",5,5,"LADY_A","My queen, news from Mada'in. Khosrow is king again…","ملکه‌ی من، از مدائن خبر آمده. خسرو دوباره شاه شده…",
  "My queen, news from Madaa-een. Khosro is king again."),
 ("p5s5d",5,5,"LADY_A","…and he has married the emperor's daughter.","…و با دخترِ امپراتورِ روم ازدواج کرده.","And he has married the emperor's daughter."),
 ("p5s5e",5,5,"SHIRIN","Married…? So he has forgotten me.","ازدواج کرده…؟ پس مرا فراموش کرده.","Married? So he has forgotten me."),
 ("p5s5f",5,5,"SHIRIN","I will leave Armenia… and live near him, even if he never comes.","از ارمنستان می‌روم… و نزدیکِ او زندگی می‌کنم، حتی اگر هرگز سراغم نیاید.",
  "I will leave Armenia. And live near him. Even if he never comes."),
 ("p5s6a",5,6,"NARRATOR","So Shirin came to live alone near Mada'in, in a small palace on a hot, dry plain.",
  "پس شیرین تنها، نزدیکِ مدائن، در کاخی کوچک در دشتی گرم و خشک ساکن شد.",
  "So Sheereen came to live alone near Madaa-een, in a small palace on a hot, dry plain."),
 ("p5s6b",5,6,"SHIRIN","Shapur, my shepherds bring me milk from the far hills every day. It's so far!",
  "شاپور، چوپان‌هایم هر روز از تپه‌های دور برایم شیر می‌آورند. راه خیلی دور است!",
  "Shaapoor, my shepherds bring me milk from the far hills every day. It's so far!"),
 ("p5s6c",5,6,"SHAPUR","Then we need a stone channel… from the hills to your palace.","پس یک جوی سنگی لازم داریم… از تپه‌ها تا کاخِ تو.",
  "Then we need a stone channel. From the hills, to your palace."),
 ("p5s6d",5,6,"SHIRIN","Through the rocks? Who can cut stone like that?","از میانِ صخره‌ها؟ چه کسی می‌تواند این‌طور سنگ ببُرد؟",None),
 ("p5s6e",5,6,"SHAPUR","I know a man who cuts stone like wax. His name is Farhad.","مردی را می‌شناسم که سنگ را مثلِ موم می‌بُرد. اسمش فرهاد است.",
  "I know a man, who cuts stone like wax. His name is, Farhaad."),
 # ---- part 6 · Farhad (Nizami: Shapur brings Farhad, a master of stone and building who had learned his art with Shapur from the masters
 # of China; he is a giant in strength; Shirin speaks to him from behind a curtain and her sweet voice takes his heart and his senses; she
 # asks for a channel to bring the milk from the pastures; in one month he cuts it through the rock with a pool at its end where the milk
 # flows; Shirin comes to see it, praises him and gives him her earrings, worth a fortune; he lays them at her feet and goes away into the
 # desert and the mountains, lost in love; the story spreads; Khosrow hears it, his jealousy wakes and he sends for Farhad). Hook: the
 # earrings.
 ("p6s3a",6,3,"NARRATOR","A few days later, Shapur came back… with his old friend, Farhad.","چند روز بعد، شاپور برگشت… با دوستِ قدیمی‌اش، فرهاد.",
  "A few days later, Shaapoor came back. With his old friend, Farhaad."),
 ("p6s3b",6,3,"NARRATOR","Farhad was as tall as a cypress… and as strong as a mountain.","فرهاد به بلندیِ سرو بود… و به نیرومندیِ کوه.",
  "Farhaad was as tall as a cypress. And as strong as a mountain."),
 ("p6s3c",6,3,"SHAPUR","My queen, this is Farhad. We learned our art together… from the masters of China.",
  "ملکه‌ی من، این فرهاد است. ما هنرمان را با هم… از استادانِ چین آموختیم.",
  "My queen, this is Farhaad. We learned our art together, from the masters of China."),
 ("p6s3d",6,3,"NARRATOR","Shirin spoke to him from behind a silk curtain.","شیرین از پشتِ پرده‌ای ابریشمی با او سخن گفت.",
  "Sheereen spoke to him, from behind a silk curtain."),
 ("p6s3e",6,3,"SHIRIN","Welcome, Master Farhad. Can you cut a channel through the rocks… to bring my milk here?",
  "خوش آمدی، استاد فرهاد. می‌توانی جویی از میانِ صخره‌ها بکَنی… تا شیرم به اینجا برسد؟",
  "Welcome, Master Farhaad. Can you cut a channel through the rocks, to bring my milk here?"),
 ("p6s3f",6,3,"SHIRIN","Master Farhad…? Did you hear me?","استاد فرهاد…؟ صدایم را شنیدی؟","Master Farhaad? Did you hear me?"),
 ("p6s3g",6,3,"FARHAD","Forgive me, my queen… I heard only your voice.","مرا ببخش، ملکه‌ی من… من فقط صدای تو را شنیدم.",
  "Forgive me, my queen. I heard only your voice."),
 ("p6s3h",6,3,"FARHAD","But yes, I will do it. Give me one month.","ولی بله، این کار را می‌کنم. یک ماه به من فرصت بده.",
  "But yes. I will do it. Give me one month."),
 ("p6s4a",6,4,"NARRATOR","Farhad went up into the hills… and began to cut the rock.","فرهاد به تپه‌ها رفت… و کندنِ صخره را شروع کرد.",
  "Farhaad went up into the hills. And began to cut the rock."),
 ("p6s4b",6,4,"NARRATOR","Day and night, his pick rang on the stone.","شب و روز، صدای کلنگش در سنگ می‌پیچید.",None),
 ("p6s4c",6,4,"NARRATOR","And in one month… the channel was ready.","و در یک ماه… جوی آماده شد.","And in one month, the channel was ready."),
 ("p6s4d",6,4,"SHEPHERD","Come on, pour the milk in!","زود باش، شیر را توی جوی بریز!",None),
 ("p6s4e",6,4,"LADY_A","Look, my queen! The milk is coming… like a river!","نگاه کنید، ملکه‌ی من! شیر دارد می‌آید… مثلِ رود!",
  "Look, my queen! The milk is coming. Like a river!"),
 ("p6s5a",6,5,"SHIRIN","Master Farhad, you did it in one month! No one else could do this.",
  "استاد فرهاد، در یک ماه تمامش کردی! هیچ‌کسِ دیگری از پسِ این کار برنمی‌آمد.",
  "Master Farhaad, you did it in one month! No one else could do this."),
 ("p6s5b",6,5,"SHIRIN","Please, take my earrings… as my thanks.","لطفاً گوشواره‌هایم را بگیر… به رسمِ تشکر.","Please, take my earrings. As my thanks."),
 ("p6s5c",6,5,"FARHAD","I did not do it for gold, my queen.","من این کار را برای طلا نکردم، ملکه‌ی من.",None),
 ("p6s5d",6,5,"NARRATOR","He laid the earrings at her feet… and walked away into the mountains.",
  "گوشواره‌ها را پیشِ پایش گذاشت… و رو به کوه‌ها رفت.","He laid the earrings at her feet. And walked away, into the mountains."),
 ("p6s5e",6,5,"NARRATOR","From that day, he wandered the mountains… calling her name to the wind.",
  "از آن روز، در کوه‌ها سرگردان بود… و نامِ او را به باد می‌سپرد.","From that day, he wandered the mountains. Calling her name to the wind."),
 ("p6s6a",6,6,"MAID","Have you heard? Farhad the stone-cutter loves Queen Shirin!","شنیدی؟ فرهادِ سنگ‌تراش عاشقِ ملکه شیرین شده!",
  "Have you heard? Farhaad the stone-cutter, loves Queen Sheereen!"),
 ("p6s6b",6,6,"MERCHANT","They say he calls her name to the mountains… day and night.","می‌گویند شب و روز… نامِ او را در کوه‌ها فریاد می‌زند.",
  "They say he calls her name to the mountains. Day and night."),
 ("p6s6c",6,6,"COURTIER","My king… the whole city is talking. A stone-cutter is in love with Shirin.",
  "شاها… همه‌ی شهر از آن حرف می‌زنند. یک سنگ‌تراش عاشقِ شیرین شده.",
  "My king. The whole city is talking. A stone-cutter, is in love with Sheereen."),
 ("p6s6d",6,6,"KHOSROW","A stone-cutter…? In love with Shirin?","یک سنگ‌تراش…؟ عاشقِ شیرین؟","A stone-cutter? In love with Sheereen?"),
 ("p6s6e",6,6,"KHOSROW","Bring this Farhad to me.","این فرهاد را پیشِ من بیاورید.","Bring this Farhaad to me."),
 # ---- part 7 · Bisotun (Nizami: Khosrow, jealous, takes counsel; Farhad is brought before him; gold does not tempt him; their famous
 # questions and answers: «بگفت از کجایی؟ بگفت از دار ملک آشنایی / بگفت آنجا به صنعت در چه کوشند؟ بگفت انده خرند و جان فروشند …
 # بگفتا عشق شیرین بر تو چون است؟ بگفت از جان شیرینم فزون است … بگفتا در غمش می‌ترسی از کس؟ بگفت از محنت هجران او بس»; Khosrow
 # cannot win him, so he asks him to cut a road through Mount Bisotun, and Farhad accepts on one condition: that the king leave Shirin
 # to him; Khosrow agrees, sure it cannot be done; Farhad cuts the mountain day and night and carves Shirin's image, and Khosrow's on
 # Shabdiz, in the rock; Shirin rides to Bisotun and gives him milk; on her way back her horse stumbles and Farhad lifts horse and rider
 # onto his shoulders and carries them to her palace; Khosrow hears of it, and his counsellors advise him to send Farhad false news).
 # Hook: the questions and answers.
 ("p7s3a",7,3,"NARRATOR","So Farhad was brought before the king.","پس فرهاد را پیشِ شاه آوردند.","So Farhaad was brought before the king."),
 ("p7s3b",7,3,"KHOSROW","Take this gold, stone-cutter… and forget Shirin.","این طلا را بگیر، سنگ‌تراش… و شیرین را فراموش کن.",
  "Take this gold, stone-cutter. And forget Sheereen."),
 ("p7s3c",7,3,"FARHAD","Keep your gold, my king. My heart is not for sale.","طلایت مالِ خودت، شاها. دلِ من فروشی نیست.",
  "Keep your gold, my king. My heart, is not for sale."),
 ("p7s3d",7,3,"KHOSROW","Where are you from?","اهلِ کجایی؟",None),
 ("p7s3e",7,3,"FARHAD","From the land of friendship.","از سرزمینِ آشنایی.",None),
 ("p7s3f",7,3,"KHOSROW","And what do people do there?","و مردمِ آنجا چه کار می‌کنند؟",None),
 ("p7s3g",7,3,"FARHAD","They buy sorrow… and pay with their lives.","غم می‌خرند… و جان می‌فروشند.","They buy sorrow. And pay with their lives."),
 ("p7s3h",7,3,"KHOSROW","How much do you love Shirin?","شیرین را چقدر دوست داری؟","How much do you love Sheereen?"),
 ("p7s3i",7,3,"FARHAD","More than my own sweet life.","بیشتر از جانِ شیرینم.",None),
 ("p7s3j",7,3,"KHOSROW","I am the king! Aren't you afraid of me?","من شاهم! از من نمی‌ترسی؟",None),
 ("p7s3k",7,3,"FARHAD","I'm afraid of only one thing… being far from her.","من فقط از یک چیز می‌ترسم… دوری از او.",
  "I'm afraid of only one thing. Being far from her."),
 ("p7s3m",7,3,"KHOSROW","Then do something for me. Cut a road through Mount Bisotun.","پس کاری برایم بکن. از دلِ کوهِ بیستون راهی بکَن.",
  "Then, do something for me. Cut a road, through Mount Beesotoon."),
 ("p7s3n",7,3,"FARHAD","I will… but then you must leave Shirin to me.","می‌کنم… ولی آن‌وقت باید شیرین را به من واگذاری.",
  "I will. But then, you must leave Sheereen to me."),
 ("p7s3o",7,3,"KHOSROW","…Agreed.","…قبول.","Agreed."),
 ("p7s3p",7,3,"KHOSROW_W","Nobody can cut that mountain.","هیچ‌کس نمی‌تواند آن کوه را ببُرد.",None),
 ("p7s4a",7,4,"NARRATOR","Farhad climbed Mount Bisotun… and began to cut.","فرهاد از کوهِ بیستون بالا رفت… و کندن را شروع کرد.",
  "Farhaad climbed Mount Beesotoon. And began to cut."),
 ("p7s4b",7,4,"NARRATOR","Day and night he worked… and the road grew longer and longer.","شب و روز کار کرد… و راه درازتر و درازتر شد.",
  "Day and night he worked. And the road grew longer, and longer."),
 ("p7s4c",7,4,"NARRATOR","And on the rock, he carved pictures… of Shirin, and of Khosrow.","و روی صخره، نقش‌هایی کَند… از شیرین، و از خسرو.",
  "And on the rock, he carved pictures. Of Sheereen. And of Khosro."),
 ("p7s4d",7,4,"FARHAD","Shirin… for you, this stone is as soft as wax.","شیرین… به خاطرِ تو، این سنگ مثلِ موم نرم است.",
  "Sheereen. For you, this stone is as soft as wax."),
 ("p7s5a",7,5,"NARRATOR","One day, Shirin rode to the mountain… with a bowl of milk.","یک روز، شیرین با کاسه‌ای شیر به کوه آمد…",
  "One day, Sheereen rode to the mountain. With a bowl of milk."),
 ("p7s5b",7,5,"FARHAD","My queen…? Here, on this mountain?","ملکه‌ی من…؟ اینجا، روی این کوه؟","My queen? Here, on this mountain?"),
 ("p7s5c",7,5,"SHIRIN","You work so hard, Farhad. Drink… it's milk from your channel.","خیلی سخت کار می‌کنی، فرهاد. بنوش… شیرِ جوی خودت است.",
  "You work so hard, Farhaad. Drink. It's milk, from your channel."),
 ("p7s5d",7,5,"FARHAD","No milk was ever so sweet.","هیچ شیری تا حالا این‌قدر شیرین نبوده.",None),
 ("p7s5e",7,5,"NARRATOR","But on the way down, her horse slipped on the rocks…","اما در راهِ برگشت، پای اسبش روی سنگ‌ها لغزید…",
  "But on the way down, her horse slipped on the rocks."),
 ("p7s5f",7,5,"SHIRIN","Oh! Farhad!","آه! فرهاد!","Oh! Farhaad!"),
 ("p7s5g",7,5,"NARRATOR","Farhad lifted the horse and the queen onto his shoulders… and carried them all the way home.",
  "فرهاد اسب و ملکه را روی شانه‌هایش گذاشت… و تمامِ راه را تا خانه برد.",
  "Farhaad lifted the horse and the queen onto his shoulders. And carried them, all the way home."),
 ("p7s6a",7,6,"COURTIER","My king, the road through Bisotun grows every day… and the queen goes to see him!",
  "شاها، راهِ بیستون هر روز جلوتر می‌رود… و ملکه به دیدنش می‌رود!",
  "My king, the road through Beesotoon grows every day. And the queen, goes to see him!"),
 ("p7s6b",7,6,"KHOSROW","If he finishes that road… I lose Shirin.","اگر آن راه را تمام کند… شیرین را از دست می‌دهم.",
  "If he finishes that road, I lose Sheereen."),
 ("p7s6c",7,6,"COURTIER","There is a way, my king… send him false news.","راهی هست، شاها… برایش خبری دروغ بفرستید.",
  "There is a way, my king. Send him, false news."),
 # ---- part 8 · The False News (Nizami: Khosrow's counsellors find an old woman who will carry a lie for gold; she climbs Bisotun and tells
 # Farhad that Shirin is dead; Farhad's heart breaks and his story ends there on the mountain (never shown, never described); Shirin weeps
 # for him; Khosrow writes her a letter of "comfort" full of cold words (the world has many like him); then Maryam falls ill and dies (only
 # told), and Shirin answers him with the same kind of letter; at last, on a winter night, Khosrow rides to Shirin's palace). Hook: the lie.
 ("p8s3a",8,3,"NARRATOR","Khosrow's men found an old woman… who would say anything for gold.","مردانِ خسرو پیرزنی پیدا کردند… که برای طلا هر حرفی می‌زد.",
  "Khosro's men found an old woman. Who would say anything, for gold."),
 ("p8s3b",8,3,"OLD_WOMAN","Gold, my king? For gold, I'll say anything you like.","طلا، شاها؟ برای طلا، هر چه بخواهید می‌گویم.",None),
 ("p8s3c",8,3,"KHOSROW","Go to Bisotun. Tell the stone-cutter… that Shirin is dead.","به بیستون برو. به آن سنگ‌تراش بگو… که شیرین مرده است.",
  "Go to Beesotoon. Tell the stone cutter that Sheereen is dead."),
 ("p8s4a",8,4,"NARRATOR","The old woman climbed the mountain, slowly, with her stick.","پیرزن آهسته، با عصایش، از کوه بالا رفت.",None),
 ("p8s4b",8,4,"OLD_WOMAN","Young man! Why do you work so hard?","جوان! چرا این‌قدر سخت کار می‌کنی؟",None),
 ("p8s4c",8,4,"FARHAD","For Shirin. This road is for her.","برای شیرین. این راه برای اوست.","For Sheereen. This road, is for her."),
 ("p8s4d",8,4,"OLD_WOMAN","Shirin? Haven't you heard? Shirin is dead.","شیرین؟ مگر نشنیده‌ای؟ شیرین مرده است.","Sheereen? Haven't you heard? Sheereen, is dead."),
 ("p8s4e",8,4,"FARHAD","Dead…? No… Shirin…","مرده…؟ نه… شیرین…","Dead? No. Sheereen."),
 ("p8s4f",8,4,"NARRATOR","Farhad's pick fell from his hand… and the mountain went silent.","کلنگ از دستِ فرهاد افتاد… و کوه خاموش شد.",
  "Farhaad's pick fell from his hand. And the mountain went silent."),
 ("p8s4g",8,4,"NARRATOR","And there, on Bisotun, Farhad's story came to an end.","و همان‌جا، روی بیستون، داستانِ فرهاد به پایان رسید.",
  "And there, on Beesotoon, Farhaad's story came to an end."),
 ("p8s5a",8,5,"LADY_A","My queen… the stone-cutter, Farhad… is gone.","ملکه‌ی من… فرهادِ سنگ‌تراش… دیگر نیست.","My queen. The stone-cutter, Farhaad. Is gone."),
 ("p8s5b",8,5,"SHIRIN","He gave me everything… and I gave him nothing.","او همه چیزش را به من داد… و من هیچ چیز به او ندادم.",
  "He gave me everything. And I gave him nothing."),
 ("p8s5c",8,5,"NARRATOR","Then a letter came from Khosrow.","بعد نامه‌ای از خسرو رسید.","Then a letter came, from Khosro."),
 ("p8s5d",8,5,"KHOSROW","I hear your stone-cutter is gone. Don't cry for him… the world is full of stone-cutters.",
  "شنیده‌ام سنگ‌تراشت رفته. برایش گریه نکن… دنیا پر از سنگ‌تراش است.",
  "I hear your stone cutter is gone. Don't cry for him. The world is full of stone cutters."),
 ("p8s5e",8,5,"SHIRIN","How cold your heart is, Khosrow.","چه دلِ سردی داری، خسرو.","How cold your heart is, Khosro."),
 ("p8s6a",8,6,"NARRATOR","Not long after, in Mada'in, Queen Maryam fell ill… and passed away.","چندی بعد، در مدائن، ملکه مریم بیمار شد… و از دنیا رفت.",
  "Not long after, in Madaa-een, Queen Maryam fell ill. And passed away."),
 ("p8s6b",8,6,"NARRATOR","And now it was Shirin who wrote a letter.","و این بار، شیرین بود که نامه نوشت.","And now, it was Sheereen who wrote a letter."),
 ("p8s6c",8,6,"SHIRIN","I hear your queen is gone. Don't cry for her… the world is full of queens.","شنیده‌ام ملکه‌ات رفته. برایش گریه نکن… دنیا پر از ملکه است.",
  "I hear your queen is gone. Don't cry for her. The world is full of queens."),
 ("p8s6d",8,6,"KHOSROW","My own words… she sent my own words back to me.","حرف‌های خودم… حرف‌های خودم را برایم پس فرستاده.",
  "My own words. She sent my own words, back to me."),
 ("p8s6e",8,6,"NARRATOR","And one snowy night, Khosrow rode to Shirin's palace.","و یک شبِ برفی، خسرو به سوی قصرِ شیرین تاخت.",
  "And one snowy night, Khosro rode to Sheereen's palace."),
 # ---- part 9 · The Snowy Night (Nizami: on a winter night Khosrow comes to Shirin's castle; she has the gate shut and speaks to him from
 # the roof: he married Maryam, then went after Shakar of Isfahan, and now comes to her in secret; she will be his wife by law, before
 # everyone, or nothing; they quarrel in the snow and he leaves angry; she weeps, then rides secretly to his camp; at his feast the
 # musicians Barbad (for Khosrow) and Nakisa (for Shirin) sing each one's heart to the other (music only here, no lyrics); she comes out,
 # they make peace; they marry in Mada'in; she counsels him and he becomes a just king; years later his son Shiruyeh (Maryam's son)
 # grows up dark and ambitious). Hook: "No gate is closed to me!" — "This gate is."
 ("p9s3a",9,3,"NARRATOR","Shirin saw Khosrow riding through the snow… and she closed her gate.","شیرین دید که خسرو از میانِ برف می‌آید… و دروازه‌اش را بست.",
  "Sheereen saw Khosro riding through the snow. And she closed her gate."),
 ("p9s3b",9,3,"KHOSROW","Shirin! It's me, Khosrow! Open the gate!","شیرین! منم، خسرو! دروازه را باز کن!","Sheereen! It's me, Khosro! Open the gate!"),
 ("p9s3c",9,3,"SHIRIN","Why now, Khosrow? Why tonight?","چرا حالا، خسرو؟ چرا امشب؟","Why now, Khosro? Why tonight?"),
 ("p9s3d",9,3,"KHOSROW","It's cold, and the snow is deep. Let me in.","هوا سرد است و برف سنگین. بگذار بیایم تو.",None),
 ("p9s3e",9,3,"SHIRIN","You married Maryam… and then you found Shakar, in Isfahan.","تو با مریم ازدواج کردی… و بعد هم شکر را در اصفهان پیدا کردی.",
  "You married Maryam. And then, you found Shakar, in Isfahaan."),
 ("p9s3f",9,3,"SHIRIN","And now you remember Shirin?","و حالا یادِ شیرین افتاده‌ای؟","And now, you remember Sheereen?"),
 ("p9s3g",9,3,"KHOSROW","I never stopped loving you, Shirin.","من هیچ‌وقت از دوست داشتنت دست نکشیدم، شیرین.","I never stopped loving you, Sheereen."),
 ("p9s3h",9,3,"SHIRIN","Then don't come to me in secret, like a thief.","پس پنهانی، مثلِ یک دزد، سراغم نیا.","Then don't come to me in secret, like a thief."),
 ("p9s3i",9,3,"SHIRIN","Come as a husband… in the light of day.","مثلِ یک همسر بیا… در روشنایی روز.","Come as a husband. In the light of day."),
 ("p9s3j",9,3,"KHOSROW","I am the king! No gate is closed to me!","من پادشاهم! هیچ دروازه‌ای به رویم بسته نیست!",None),
 ("p9s3k",9,3,"SHIRIN","This gate is.","این دروازه بسته است.","This gate, is."),
 ("p9s3l",9,3,"KHOSROW","Then keep your gate… and your pride!","پس دروازه‌ات را نگه دار… و غرورت را هم!","Then keep your gate. And your pride!"),
 ("p9s3m",9,3,"NARRATOR","Khosrow rode away in anger… and Shirin cried until morning.","خسرو با خشم رفت… و شیرین تا صبح گریه کرد.",
  "Khosro rode away in anger. And Sheereen cried until morning."),
 ("p9s4a",9,4,"NARRATOR","Shirin couldn't sleep. In secret, she rode after him to his camp.","شیرین خوابش نمی‌برد. پنهانی، به دنبالش تا اردوگاهش رفت.",
  "Sheereen couldn't sleep. In secret, she rode after him, to his camp."),
 ("p9s4b",9,4,"NARRATOR","In the king's tent, his musician Barbad played the song of Khosrow's heart…",
  "در خیمه‌ی شاه، نوازنده‌اش باربد، آهنگِ دلِ خسرو را نواخت…","In the king's tent, his musician, Barbad, played the song of Khosro's heart."),
 ("p9s4c",9,4,"NARRATOR","…and close by, Nakisa answered with the song of Shirin's heart.","…و همان نزدیکی، نکیسا با آهنگِ دلِ شیرین جواب داد.",
  "And close by, Nakeesa answered, with the song of Sheereen's heart."),
 ("p9s4d",9,4,"KHOSROW","That song… Shirin? Is it you?","این آهنگ… شیرین؟ تویی؟","That song. Sheereen? Is it you?"),
 ("p9s4e",9,4,"SHIRIN","Yes, Khosrow. It's me.","آری، خسرو. منم.","Yes, Khosro. It's me."),
 ("p9s4f",9,4,"KHOSROW","Forgive me. I'll come to you as a husband… before the whole world.","مرا ببخش. مثلِ یک همسر به سراغت می‌آیم… در برابرِ همه‌ی دنیا.",
  "Forgive me. I'll come to you as a husband. Before the whole world."),
 ("p9s4g",9,4,"SHIRIN","Then my gate is open… forever.","پس دروازه‌ی من باز است… برای همیشه.","Then my gate is open. Forever."),
 ("p9s5a",9,5,"NARRATOR","So in Mada'in, Khosrow and Shirin were married at last… and the whole city celebrated.",
  "و این‌گونه در مدائن، خسرو و شیرین سرانجام با هم ازدواج کردند… و همه‌ی شهر جشن گرفت.",
  "So in Madaa-een, Khosro and Sheereen were married at last. And the whole city celebrated."),
 ("p9s5b",9,5,"NARRATOR","Shirin was the queen now… and the king's wisest adviser.","حالا شیرین ملکه بود… و داناترین مشاورِ شاه.",
  "Sheereen was the queen now. And the king's wisest adviser."),
 ("p9s5c",9,5,"SHIRIN","Listen to your people, Khosrow. A fair king is never forgotten.","به مردمت گوش بده، خسرو. پادشاهِ عادل هرگز فراموش نمی‌شود.",
  "Listen to your people, Khosro. A fair king is never forgotten."),
 ("p9s5d",9,5,"KHOSROW","With you beside me… I'll be that king.","با تو در کنارم… همان پادشاه خواهم بود.","With you beside me. I'll be that king."),
 ("p9s6a",9,6,"NARRATOR","Years passed. But in the dark corners of the palace… someone was watching.","سال‌ها گذشت. اما در گوشه‌های تاریکِ کاخ… کسی تماشا می‌کرد.",
  "Years passed. But in the dark corners of the palace, someone was watching."),
 ("p9s6b",9,6,"NARRATOR","Khosrow's own son… Shiruyeh.","پسرِ خودِ خسرو… شیرویه.","Khosro's own son. Sheeroo-yeh."),
 ("p9s6c",9,6,"SHIRUYEH_W","One day, that throne will be mine.","یک روز، آن تخت مالِ من می‌شود.",None),
 # ---- part 10 · Shiruyeh (Nizami: Khosrow, old and wise now, is overthrown by his son Shiruyeh and shut in a prison; Shirin stays with him
 # and comforts him; one night a man sent by Shiruyeh comes into the cell and Khosrow's life ends there (never shown: a shadow, a lamp going
 # out); Shiruyeh asks Shirin to be his wife; she agrees on a condition, gives her wealth to the poor, dresses in her finest clothes and goes
 # into Khosrow's tomb, and the door closes: she stays with him forever (nothing shown or described); Nizami ends on faithful love). The
 # old king's four gifts of part 1 return. Hook: "Shiruyeh… my own son?" — "I am the king now."
 ("p10s3a",10,3,"NARRATOR","Prince Shiruyeh wanted his father's throne… and one night, his men took the palace.",
  "شاهزاده شیرویه تختِ پدرش را می‌خواست… و یک شب، مردانش کاخ را گرفتند.",
  "Prince Sheeroo-yeh wanted his father's throne. And one night, his men took the palace."),
 ("p10s3b",10,3,"KHOSROW_OLD","Shiruyeh… my own son?","شیرویه… پسرِ خودم؟","Sheeroo-yeh. My own son?"),
 ("p10s3c",10,3,"SHIRUYEH","I am the king now. Take him to the prison.","حالا من پادشاهم. او را به زندان ببرید.",None),
 ("p10s3d",10,3,"SHIRIN","Then take me too. Where he goes, I go.","پس مرا هم ببرید. هر جا او برود، من هم می‌روم.",None),
 ("p10s3e",10,3,"NARRATOR","So the great king was locked in a dark prison… and Shirin stayed beside him.",
  "و این‌گونه، شاهِ بزرگ در زندانی تاریک حبس شد… و شیرین کنارش ماند.",
  "So the great king was locked in a dark prison. And Sheereen stayed beside him."),
 ("p10s4a",10,4,"KHOSROW_OLD","You could be free, Shirin. Why do you stay here?","تو می‌توانستی آزاد باشی، شیرین. چرا این‌جا می‌مانی؟",
  "You could be free, Sheereen. Why do you stay here?"),
 ("p10s4b",10,4,"SHIRIN","Once, on a snowy night, I closed my gate to you.","یک بار، در یک شبِ برفی، دروازه‌ام را به رویت بستم.",
  "Once, on a snowy night, I closed my gate to you."),
 ("p10s4c",10,4,"SHIRIN","I will never close it again.","دیگر هرگز آن را نمی‌بندم.",None),
 ("p10s4d",10,4,"KHOSROW_OLD","My grandfather promised me four gifts… and you were the best one.","پدربزرگم چهار هدیه به من وعده داده بود… و تو بهترینشان بودی.",
  "My grandfather promised me four gifts. And you, were the best one."),
 ("p10s4h",10,4,"SHIRIN","And you were my gift. Sleep now, Khosrow… I'm here.","و تو هم هدیه‌ی من بودی. حالا بخواب، خسرو… من کنارت هستم.",
  "And you were my gift. Sleep now, Khosro. I'm here."),
 ("p10s4e",10,4,"NARRATOR","That night, as they slept, a dark shadow came through the door…","آن شب، وقتی خواب بودند، سایه‌ای تاریک از در وارد شد…",None),
 ("p10s4f",10,4,"NARRATOR","…and the lamp went out.","…و چراغ خاموش شد.","And the lamp, went out."),
 ("p10s4g",10,4,"NARRATOR","In the morning, Shirin was alone. Khosrow was gone.","صبح که شد، شیرین تنها بود. خسرو رفته بود.",
  "In the morning, Sheereen was alone. Khosro was gone."),
 ("p10s5a",10,5,"SHIRUYEH","Shirin, my father is gone. Now you will be my queen.","شیرین، پدرم رفته. حالا تو ملکه‌ی من می‌شوی.",
  "Sheereen, my father is gone. Now you will be my queen."),
 ("p10s5b",10,5,"SHIRIN","First, let me go to Khosrow's tomb… to say goodbye.","اول بگذار به آرامگاهِ خسرو بروم… تا با او خداحافظی کنم.",
  "First, let me go to Khosro's tomb. To say goodbye."),
 ("p10s5c",10,5,"SHIRUYEH","Go, then. And come back to me.","پس برو. و پیشِ من برگرد.",None),
 ("p10s5g",10,5,"NARRATOR","But Shirin had already made her choice.","اما شیرین تصمیمش را گرفته بود.","But Sheereen had already made her choice."),
 ("p10s5d",10,5,"NARRATOR","Shirin gave all her gold to the poor… and went to the tomb in her finest clothes.",
  "شیرین همه‌ی طلاهایش را به فقیران بخشید… و با بهترین لباسش به آرامگاه رفت.",
  "Sheereen gave all her gold to the poor. And went to the tomb, in her finest clothes."),
 ("p10s5e",10,5,"NARRATOR","She went inside… and the door closed behind her.","به درون رفت… و در پشتِ سرش بسته شد.","She went inside. And the door closed behind her."),
 ("p10s5f",10,5,"NARRATOR","And Shirin stayed with Khosrow… forever.","و شیرین برای همیشه کنارِ خسرو ماند.","And Sheereen stayed with Khosro. Forever."),
 ("p10s6a",10,6,"NARRATOR","Thrones fall, and kings are forgotten.","تخت‌ها فرو می‌ریزند و پادشاهان فراموش می‌شوند.",None),
 ("p10s6b",10,6,"NARRATOR","But a faithful heart… is remembered forever.","اما دلِ وفادار… برای همیشه به یاد می‌ماند.","But a faithful heart. Is remembered forever."),
 ("p10s6c",10,6,"NARRATOR","This was the story of Khosrow and Shirin, as the poet Nizami told it, more than eight hundred years ago.",
  "این داستانِ خسرو و شیرین بود، همان‌طور که نظامیِ شاعر بیش از هشتصد سال پیش سروده است.",
  "This was the story of Khosro and Sheereen. As the poet Nezaami told it, more than eight hundred years ago."),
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
 # part 2 (median pitch of the raw takes: 590 ≈ 223 Hz with a wide, lively range, clear: Shirin; 60 ≈ 255 Hz, quick and bright: her
 # cheerful lady; 240 ≈ 210 Hz, softer: her worried lady; Shapur whispering when he hangs the painting)
 "SHIRIN": (590, 1.08, 0, 1.0), "LADY_A": (60, 1.02, 0, 0.95), "LADY_B": (240, 1.08, 0, 0.95), "SHAPUR_W": (270, 1.15, 0, 0.7),
 # part 3 (360 ≈ 122 Hz, sly: the jealous courtier; 680 one semitone down, an old warm voice: the counsellor Bozorg-Omid; 650 ≈ 223 Hz: a
 # maid of the palace in Mada'in; 75 ≈ 227 Hz, warm and dignified, a little slower: Mahin Banu; 550 one semitone up, breathless: the
 # messenger)
 "COURTIER": (360, 1.08, 0, 1.0), "COUNSELLOR": (680, 1.12, -1, 1.0), "MAID": (650, 1.02, 0, 0.95), "MAHIN_BANU": (75, 1.12, -1, 1.0),
 "MESSENGER": (550, 1.02, 1, 1.0),
 # part 4 (49 ≈ 98 Hz, deep and loud, one semitone down: the rebel general Bahram Chubin)
 "BAHRAM": (49, 1.05, -1, 1.0),
 # part 5 (300 two semitones down, gentle and dignified: the Roman emperor; 260 ≈ 176 Hz, a low, cool woman, a little slower: Maryam)
 "CAESAR": (300, 1.12, -2, 1.0), "MARYAM": (260, 1.1, 0, 1.0),
 # part 6 (Farhad speaks for the first time: 380 one semitone down, deep, slow and gentle, without the echo of the hook; 519 one semitone
 # up, young and lively: a shepherd; the palace maid of part 3 gossiping in the bazaar of Mada'in; 690 ≈ 134 Hz: a merchant)
 "SHEPHERD": (519, 1.05, 1, 1.0), "MERCHANT": (690, 1.05, 0, 1.0),
 # part 7 (Khosrow's voice whispering to himself: "Nobody can cut that mountain.")
 "KHOSROW_W": (805, 1.15, 0, 0.75),
 # part 8 (711 ≈ 179 Hz, a low woman's voice, one semitone down, slow, with a slight tremble (FX): the old woman who carries the lie)
 "OLD_WOMAN": (711, 1.15, -1, 1.0),
 # part 9 (147 ≈ 122 Hz, a young man's voice with the flattest pitch of the candidates (≈ 2 semitones of spread): Khosrow's son Shiruyeh,
 # cold; here a murmur to himself (_W), in part 10 his full voice; the musicians Barbad and Nakisa only play)
 "SHIRUYEH": (147, 1.15, 0, 1.0), "SHIRUYEH_W": (147, 1.2, 0, 0.8),
 # part 10 (Khosrow old: his own voice 805, one semitone down and a little slower)
 "KHOSROW_OLD": (805, 1.15, -1, 1.0),
}
# slower takes for learners (per-line length factors, see voices.py)
SPEED = {lid: 1.2 for lid, part, *_ in LINES if part == 1}
SPEED.update({"p1s1a": 1.35, "p1s3f": 1.35, "p1s4b": 1.3, "p1s4d": 1.3, "p1s4e": 1.3, "p1s4f": 1.3, "p1s6a": 1.35, "p1s5g": 1.3})
# per-line ffmpeg filters (voices.py): the voice in the dream, and Farhad's call echoing off the mountain
FX = {"p1s1a": "aecho=0.8:0.6:220:0.3", "p1s4b": "aecho=0.8:0.88:70:0.16", "p1s4c": "aecho=0.8:0.88:70:0.16", "p1s4d": "aecho=0.8:0.88:70:0.16",
      "p1s4e": "aecho=0.8:0.88:70:0.16"}
# part 2: slower takes for learners
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 2})
SPEED.update({"p2s1a": 1.35, "p2s3e": 1.3, "p2s3h": 1.4, "p2s4d": 1.3, "p2s5b": 1.3, "p2s5c": 1.25, "p2s5e": 1.3, "p2s5f": 1.35,
              "p2s6a": 1.4, "p2s6b": 1.25, "p2s3d": 1.1, "p2s4b": 1.1})
# part 3: slower takes for learners
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 3})
SPEED.update({"p3s4d": 1.35, "p3s4e": 1.3, "p3s5c": 1.3, "p3s5e": 1.3, "p3s5h": 1.3, "p3s6b": 1.35, "p3s6g": 1.5, "p3s6e": 1.25, "p3s4g": 1.3,
              "p3s4f": 1.1, "p3s3b": 1.15})
FX.update({"p3s6e": "volume=1.1"})
# part 4: slower takes for learners
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 4})
SPEED.update({"p4s4c": 1.3, "p4s4d": 1.3, "p4s4e": 1.3, "p4s4h": 1.3, "p4s6a": 1.3, "p4s6f": 1.4, "p4s5b": 1.05, "p4s5d": 1.1, "p4s3c": 1.15,
              "p4s6d": 1.15, "p4s5c": 1.35})
# part 5: slower takes for learners
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 5})
SPEED.update({"p5s3e": 1.3, "p5s3f": 1.5, "p5s5e": 1.35, "p5s3d": 1.25, "p5s6d": 1.25, "p5s4b": 1.1})
# part 6: slower takes for learners (Farhad slow and gentle)
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 6})
SPEED.update({"p6s3g": 1.3, "p6s3h": 1.3, "p6s5c": 1.4, "p6s3f": 1.3, "p6s5b": 1.3, "p6s6d": 1.3, "p6s6e": 1.3, "p6s4d": 1.05,
              "p6s4e": 1.1, "p6s6a": 1.1})
FX.update({"p6s3g": "atempo=0.8", "p6s3h": "atempo=0.82", "p6s5c": "atempo=0.78", "p6s6e": "atempo=0.88"})   # Farhad slower (380 speaks fast)
# part 7: slower takes for learners (the questions and answers slow and clear; Farhad slower, as in part 6)
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 7})
SPEED.update({"p7s3d": 1.35, "p7s3e": 1.35, "p7s3f": 1.3, "p7s3h": 1.3, "p7s3i": 1.35, "p7s3o": 1.5, "p7s3p": 1.25, "p7s5b": 1.3, "p7s5d": 1.3,
              "p7s5f": 1.1, "p7s6b": 1.3, "p7s3j": 1.15})
FX.update({lid: "atempo=0.8" for lid, part, scene, spk, *_ in LINES if part == 7 and spk == "FARHAD"})
FX.update({"p7s3e": "atempo=0.74", "p7s3i": "atempo=0.76", "p7s3g": "atempo=0.78"})
SPEED.update({"p7s3d": 1.5})
# part 8: slower takes for learners; the old woman's voice trembles a little; Farhad slower, as in parts 6-7
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 8})
SPEED.update({"p8s4e": 1.5, "p8s5e": 1.3, "p8s4c": 1.3, "p8s6d": 1.25, "p8s5b": 1.3})
FX.update({lid: "vibrato=f=5.5:d=0.12" for lid, part, scene, spk, *_ in LINES if part == 8 and spk == "OLD_WOMAN"})
FX.update({lid: "atempo=0.8" for lid, part, scene, spk, *_ in LINES if part == 8 and spk == "FARHAD"})
FX.update({"p8s4e": "atempo=0.72"})
# part 9: slower takes for learners (the quarrel at the gate clear and a little slow; the short answers slower still)
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 9})
SPEED.update({"p9s3k": 1.45, "p9s3c": 1.3, "p9s3f": 1.3, "p9s3g": 1.3, "p9s3i": 1.3, "p9s4d": 1.3, "p9s4e": 1.35, "p9s4g": 1.35,
              "p9s5d": 1.3, "p9s6b": 1.3, "p9s6c": 1.25, "p9s3j": 1.1, "p9s3l": 1.15, "p9s4f": 1.45, "p9s3d": 1.3})
# part 10: slower takes for learners (the last words slow and clear)
SPEED.update({lid: 1.2 for lid, part, *_ in LINES if part == 10})
SPEED.update({"p10s3b": 1.35, "p10s3d": 1.3, "p10s4c": 1.35, "p10s4f": 1.4, "p10s5c": 1.25, "p10s5f": 1.4, "p10s6a": 1.3, "p10s6b": 1.4,
              "p10s4g": 1.3, "p10s4a": 1.25, "p10s4h": 1.3})
