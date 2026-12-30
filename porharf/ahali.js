// اهالی شهر پرحرف. هر نفر: چهار سؤال، برای هر سؤال سه جواب از آسان به سخت، و یک سؤال آزاد آخرش.
// جواب: [انگلیسی، فارسی، واکنش، فارسی واکنش]. متن انگلیسی عوض شود، صدایش هم باید دوباره ساخته شود (README را ببین).
window.AHALI = [
{ id: 'rahmat', at: 'chai', name: 'مش رحمت', job: 'چای‌خونه‌چی', voice: 'bm_george', pitch: .92,
  mehmoon: ["Tea for everyone! It's on my friend here!", 'چای برای همه! مهمونِ این رفیقمون!'],
  talk: [
    ["Welcome, welcome! Sit down. Tea?", 'خوش اومدی، خوش اومدی! بشین. چای می‌خوری؟', [
      ["Yes, please.", 'بله، لطفاً.', "Good answer. It's the only one I accept.", 'جواب خوبی بود. جز این هم قبول نمی‌کنم.'],
      ["Could I have it with saffron sugar?", 'می‌شه با نبات زعفرونی باشه؟', "Ah, someone with taste! Right away.", 'به‌به، یه آدم باسلیقه! الان می‌آرم.'],
      ["I've already had six glasses today, but who's counting?", 'امروز شیش تا استکان خوردم، ولی کی می‌شمره؟', "Nobody! Number seven is the lucky one.", 'هیچ‌کس! هفتمی شانس می‌آره.']]],
    ["How strong do you like it?", 'کم‌رنگ دوست داری یا پررنگ؟', [
      ["Not too strong.", 'خیلی پررنگ نباشه.', "Light as a morning in Shiraz, then.", 'پس کم‌رنگ، مثل صبحِ شیراز.'],
      ["Dark, like your moustache used to be.", 'پررنگ، مثل سیبیلِ جوونی‌هات.', "Ha! Careful, I still have the spoon.", 'ها! مواظب باش، قاشق هنوز دستمه.'],
      ["Strong enough to wake the neighbours.", 'اون‌قدر که همسایه‌ها رو بیدار کنه.', "Then don't tell Mister Masoud. He needs his sleep.", 'پس به آقا مسعود نگو. اون به خوابش احتیاج داره.']]],
    ["That will be nothing. You are my guest.", 'قابلی نداره. مهمون منی.', [
      ["No, no. Let me pay!", 'نه، نه. بذار حساب کنم!', "Very good! You know how this game works.", 'آفرین! بلدی این بازی چه‌جوریه.'],
      ["Thank you, that's very kind of you.", 'ممنون، خیلی لطف داری.', "Wait, you were supposed to say no first!", 'صبر کن، اول باید می‌گفتی نه!'],
      ["I insist. At least let me leave something for the cat.", 'اصرار دارم. لااقل بذار یه چیزی برای گربه بذارم.', "For the cat? How can I say no to that?", 'برای گربه؟ مگه می‌شه بگم نه؟']]],
    ["Do you play backgammon?", 'تخته‌نرد بازی می‌کنی؟', [
      ["No, teach me!", 'نه، یادم بده!', "Rule one: when you lose, blame the dice.", 'قانون اول: باختی، بنداز گردنِ تاس.'],
      ["A little. My uncle taught me.", 'یه کم. عموم یادم داده.', "Uncles teach you just enough to beat you.", 'عموها فقط اون‌قدری یادت می‌دن که خودشون ببرن.'],
      ["I haven't lost a game since I was ten.", 'از ده‌سالگی تا حالا یه دست هم نباختم.', "Big words! Pull up a chair, champion.", 'چه حرفِ گنده‌ای! صندلی رو بکش جلو، قهرمان.']]]],
  free: ["So tell me, my friend, what makes a good day for you?", 'خب بگو ببینم رفیق، یه روزِ خوب برای تو چه‌جوریه؟', [
    ['tea coffee food eat breakfast lunch dinner', "Food and tea! You will live a hundred years.", 'غذا و چای! صد سال عمر می‌کنی.'],
    ['friend friends family mother father', "Good people around you. That's real sugar.", 'آدم‌های خوب دور و برت. شیرینیِ واقعی همینه.'],
    ['sleep rest home bed', "Sleep! Mister Masoud would agree with you.", 'خواب! آقا مسعود هم باهات موافقه.']],
    ["I'll drink to that!", 'به افتخارش یه چای می‌خورم!']],
  again: ["You're back! The tea is still hot. Talk, or words?", 'برگشتی! چای هنوز داغه. گپ بزنیم یا لغت؟'],
  bye: ["Go safely, and don't be a stranger!", 'به سلامت، باز هم به ما سر بزن!'] },

{ id: 'abbas', at: 'nan', name: 'شاطر عباس', job: 'نونوا', voice: 'am_fenrir', pitch: .97,
  talk: [
    ["Hot bread! Hot sangak! How many would you like?", 'نون داغ! سنگک داغ! چند تا می‌خوای؟', [
      ["Two, please.", 'دو تا، لطفاً.', "Two! One of them never gets home.", 'دو تا! یکیش که هیچ‌وقت به خونه نمی‌رسه.'],
      ["One with sesame, if you have it.", 'یکی کنجدی، اگه داری.', "Shake it well, or your car will look like a field.", 'خوب بتکونش، وگرنه ماشینت می‌شه مزرعه.'],
      ["As many as I can carry without burning my fingers.", 'هر چند تا که بتونم ببرم و انگشتام نسوزه.', "So, zero! Everybody burns their fingers.", 'پس هیچی! همه انگشتاشون می‌سوزه.']]],
    ["There is a line, you know. Who is last?", 'صفه‌ها! نفرِ آخر کیه؟', [
      ["I'm last.", 'من آخرم.', "An honest person! Come to the front.", 'یه آدمِ راستگو! بیا جلو.'],
      ["That man said he'd be right back.", 'اون آقا گفت الان برمی‌گرده.', "He said that on Tuesday.", 'سه‌شنبه هم همین رو گفت.'],
      ["I only want one loaf, so could I skip the queue?", 'من فقط یه دونه می‌خوام، می‌شه خارج از صف بگیرم؟', "Everybody only wants one loaf, my friend.", 'همه فقط یه دونه می‌خوان، رفیق.']]],
    ["What do you eat with fresh bread?", 'با نونِ تازه چی می‌خوری؟', [
      ["Cheese and walnuts.", 'پنیر و گردو.', "A breakfast for kings.", 'صبحونه‌ی شاهانه‌ست.'],
      ["I eat it on the way home, with nothing.", 'تو راهِ خونه، خالی می‌خورمش.', "You and the whole city.", 'تو و همه‌ی شهر.'],
      ["My grandmother's stew, and there is never enough of it.", 'با آبگوشتِ مامان‌بزرگم، که هیچ‌وقت هم بس نیست.', "When is dinner? I'm asking for a friend.", 'شام کیه؟ برای یکی از دوستام می‌پرسم.']]],
    ["I wake up at three every morning. And you?", 'من هر روز ساعت سه‌ی صبح بیدار می‌شم. تو چی؟', [
      ["At eight.", 'ساعت هشت.', "Eight? That's lunchtime for me!", 'هشت؟ برای من که وقتِ ناهاره!'],
      ["I'm not a morning person.", 'من آدمِ صبحِ زود نیستم.', "Nobody is. The bread wakes me up.", 'هیچ‌کس نیست. من رو نون بیدار می‌کنه.'],
      ["I press the snooze button until my mum starts shouting.", 'اون‌قدر زنگ رو عقب می‌ندازم تا مامانم داد بزنه.', "Mothers are the best alarm clocks.", 'مامان‌ها بهترین ساعتِ زنگ‌دارن.']]]],
  free: ["What is the best thing you have ever eaten?", 'خوشمزه‌ترین چیزی که تو عمرت خوردی چی بوده؟', [
    ['kebab kabob kebabs cabob kebob', "Kebab without sangak is just sad meat.", 'کباب بدون سنگک فقط یه تیکه گوشتِ غمگینه.'],
    ['rice tahdig', "Tell the truth: you only want the crispy bottom.", 'راستش رو بگو: تو فقط ته‌دیگش رو می‌خوای.'],
    ['pizza burger pasta sandwich', "Good, but did it come off hot stones?", 'خوبه، ولی از روی سنگِ داغ دراومده بود؟'],
    ['mother mum mom grandmother', "A mother's food always wins.", 'غذای مامان همیشه اوله.']],
    ["Now I'm hungry. Look what you did!", 'حالا گشنه‌م شد. ببین چی کار کردی!']],
  again: ["Hello again! A chat, or some words?", 'باز هم سلام! گپ بزنیم یا لغت؟'],
  bye: ["Eat it while it's hot!", 'تا داغه بخورش!'] },

{ id: 'golab', at: 'miveh', name: 'گلی خانم', job: 'میوه‌فروش', voice: 'af_bella',
  talk: [
    ["Come closer! These pomegranates are red as rubies.", 'بیا جلوتر! این انارها مثل یاقوت سرخن.', [
      ["How much are they?", 'چندن؟', "Cheaper than rubies, don't worry.", 'نگران نباش، از یاقوت ارزون‌تره.'],
      ["Are they sweet or sour?", 'شیرینن یا ترش؟', "Like my husband: sour outside, sweet inside.", 'مثل شوهرم: بیرونش ترش، توش شیرین.'],
      ["They look too good to be true. Can I taste one?", 'زیادی خوبن، باورم نمی‌شه. می‌شه یکیش رو بچشم؟', "Taste one, buy five. That's the rule.", 'یکی بچش، پنج تا بخر. قانونش همینه.']]],
    ["Would you like a watermelon? I can knock on it for you.", 'هندونه می‌خوای؟ می‌تونم برات بزنم روش.', [
      ["Yes, a big one.", 'آره، یه بزرگش رو.', "Knock, knock. This one says: take me home!", 'تق تق. این یکی می‌گه: من رو ببر خونه!'],
      ["What does the sound tell you?", 'صداش بهت چی می‌گه؟', "Honestly? Nobody knows. We all pretend.", 'راستش؟ هیچ‌کس نمی‌دونه. همه ادا درمی‌آریم.'],
      ["Only if you promise it won't be white inside.", 'فقط اگه قول بدی توش سفید نباشه.', "If it's white, bring it back, and we'll cry together.", 'اگه سفید بود برش گردون، با هم گریه می‌کنیم.']]],
    ["One kilo, or two?", 'یه کیلو یا دو کیلو؟', [
      ["One kilo, please.", 'یه کیلو، لطفاً.', "Oh, it's a little more. Is that okay?", 'ای وای، یه کم بیشتر شد. اشکال نداره؟'],
      ["Half a kilo is enough for me.", 'نیم کیلو برام بسه.', "Half? What will your guests say?", 'نیم کیلو؟ جوابِ مهمون‌هات رو چی می‌دی؟'],
      ["Whatever fits in this bag without breaking it.", 'هر چی تو این کیسه جا بشه و پاره‌ش نکنه.', "I love a customer who dreams big.", 'عاشقِ مشتری‌ای‌ام که آرزوهاش بزرگه.']]],
    ["Do you want to bargain? Everybody bargains.", 'چونه می‌زنی؟ همه چونه می‌زنن.', [
      ["Can you make it cheaper?", 'می‌شه ارزون‌تر حساب کنی؟', "My children are hungry! Fine, ten percent.", 'بچه‌هام گشنه‌ن! باشه، ده درصد.'],
      ["No, the price is fair.", 'نه، قیمتش منصفانه‌ست.', "What? Are you ill? Sit down, have some water.", 'چی؟ حالت خوبه؟ بشین، یه کم آب بخور.'],
      ["I'll give you half, and that's my final offer.", 'نصفش رو می‌دم، حرفِ آخرم هم همینه.', "Walk away slowly. Slower. Okay, come back!", 'آروم برو. آروم‌تر. باشه، برگرد!']]]],
  free: ["If you were a fruit, which one would you be? And why?", 'اگه میوه بودی، کدوم میوه بودی؟ چرا؟', [
    ['watermelon melon', "A watermelon! Big heart, many seeds.", 'هندونه! دلِ بزرگ، تخمه‌ی زیاد.'],
    ['apple', "An apple! Honest, and a little round.", 'سیب! روراست، یه کم هم گرد.'],
    ['orange lemon', "Something with a bite! I like your style.", 'یه چیزِ تندوتیز! از سبکت خوشم اومد.'],
    ['banana', "A banana! So you're always in a good mood.", 'موز! پس همیشه سرحالی.'],
    ['pomegranate', "A pomegranate! A hundred secrets inside.", 'انار! صد تا راز تو خودت داری.']],
    ["I would put you right at the front of the shop.", 'می‌ذاشتمت درست جلوی مغازه.']],
  again: ["My favourite customer! Shall we talk, or play with words?", 'مشتریِ محبوبم! حرف بزنیم یا لغت‌بازی کنیم؟'],
  bye: ["Wash them before you eat them!", 'قبل از خوردن بشورشون!'] },

{ id: 'varagh', at: 'ketab', name: 'آقای ورّاق', job: 'کتاب‌فروش', voice: 'bm_fable', pitch: .97,
  talk: [
    ["Shh. The books are sleeping. How can I help you?", 'هیس. کتاب‌ها خوابن. چه کمکی از دستم برمی‌آد؟', [
      ["I want an easy book.", 'یه کتابِ آسون می‌خوام.', "This one has more pictures than words. I love it.", 'این یکی عکسش از نوشته‌ش بیشتره. عاشقشم.'],
      ["Do you have anything funny?", 'چیزِ خنده‌دار داری؟', "Yes. The prices.", 'آره. قیمت‌ها.'],
      ["I'm looking for a book that will change my life.", 'دنبالِ کتابی‌ام که زندگیم رو عوض کنه.', "Third shelf, next to the cookbooks.", 'طبقه‌ی سوم، کنارِ کتاب‌های آشپزی.']]],
    ["Do you finish every book you start?", 'هر کتابی رو شروع کنی تموم می‌کنی؟', [
      ["No, never.", 'نه، هیچ‌وقت.', "At last, an honest reader.", 'بالاخره یه کتاب‌خونِ راستگو.'],
      ["Only the good ones.", 'فقط خوب‌هاش رو.', "Life is short. That's the right way.", 'عمر کوتاهه. درستش همینه.'],
      ["I read the last page first, to see if it's worth it.", 'اول صفحه‌ی آخر رو می‌خونم ببینم می‌ارزه یا نه.', "You monster! Please don't tell the other books.", 'ای هیولا! به بقیه‌ی کتاب‌ها نگو.']]],
    ["Someone folded the corner of this page. Was it you?", 'یکی گوشه‌ی این صفحه رو تا کرده. کارِ تو بود؟', [
      ["No, it wasn't me.", 'نه، کارِ من نبود.', "Hmm. That's what they all say.", 'هوم. همه همین رو می‌گن.'],
      ["Sorry, I didn't have a bookmark.", 'ببخشید، چوب‌الف نداشتم.', "Here, take one. Never do that again.", 'بیا، این یکی مالِ تو. دیگه این کار رو نکن.'],
      ["I promise it was like that when I got here.", 'قول می‌دم وقتی اومدم همین‌جوری بود.', "I believe you. The book doesn't.", 'من باورت می‌کنم. کتاب نه.']]],
    ["Shall I read you some poetry?", 'می‌خوای یه کم شعر برات بخونم؟', [
      ["Yes, I love poetry.", 'آره، عاشقِ شعرم.', "Then let's ask Hafez about your future.", 'پس بیا از حافظ درباره‌ی آینده‌ت بپرسیم.'],
      ["Is it long?", 'طولانیه؟', "Only two lines. And three hours of explaining.", 'فقط دو خطه. سه ساعت هم توضیحشه.'],
      ["Only if you explain it, because my old Persian is rusty.", 'فقط اگه توضیحش بدی، چون فارسیِ قدیمم زنگ زده.', "Everyone's is. We just nod and say, wow.", 'مالِ همه زنگ زده. فقط سر تکون می‌دیم و می‌گیم به‌به.']]]],
  free: ["Tell me about a story or a film that you never forgot.", 'از یه داستان یا فیلمی بگو که هیچ‌وقت یادت نرفت.', [
    ['love romance romantic', "Ah, love! Page one is always the best.", 'آخ، عشق! صفحه‌ی اولش همیشه بهترینه.'],
    ['sad cry cried death died', "I keep tissues under the desk for that one.", 'برای همون زیرِ میزم دستمال‌کاغذی گذاشتم.'],
    ['funny comedy laugh', "Laughing is good for the spine. Books know that.", 'خنده برای ستونِ فقرات خوبه. کتاب‌ها می‌دونن.'],
    ['war hero king rostam', "Heroes! They never have to look for their keys.", 'قهرمان‌ها! هیچ‌وقت دنبالِ کلیدشون نمی‌گردن.']],
    ["You should write that down. I would sell it.", 'باید بنویسیش. خودم می‌فروشمش.']],
  again: ["Ah, my reader is back. A talk, or some words?", 'به‌به، کتاب‌خونم برگشت. گپ یا لغت؟'],
  bye: ["Close the door softly. Chapter two is asleep.", 'در رو آروم ببند. فصلِ دو خوابه.'] },

{ id: 'toranj', at: 'hotel', name: 'ترنج', job: 'مسئولِ مسافرخونه', voice: 'bf_emma',
  talk: [
    ["Good evening, and welcome to Hotel Toranj. Do you have a reservation?", 'شب بخیر، به مسافرخونه‌ی ترنج خوش اومدی. رزرو داری؟', [
      ["No, I don't.", 'نه، ندارم.', "No problem. We have one room, and one very loud rooster.", 'اشکالی نداره. یه اتاق داریم و یه خروسِ خیلی پرسروصدا.'],
      ["Yes, for two nights.", 'بله، برای دو شب.', "Lovely. The second night is quieter.", 'چه خوب. شبِ دوم ساکت‌تره.'],
      ["I booked online, but I can't find the email.", 'اینترنتی رزرو کردم، ولی ایمیلش رو پیدا نمی‌کنم.', "Don't worry, I can see it in your tired eyes.", 'نگران نباش، از چشم‌های خسته‌ت معلومه.']]],
    ["Would you like a view of the garden or the bazaar?", 'اتاقِ رو به باغ می‌خوای یا رو به بازار؟', [
      ["The garden, please.", 'باغ، لطفاً.', "Good choice. The birds start at five.", 'انتخابِ خوبیه. پرنده‌ها از ساعت پنج شروع می‌کنن.'],
      ["Which one is quieter?", 'کدومش ساکت‌تره؟', "The one that isn't next to Mister Masoud.", 'اونی که همسایه‌ی آقا مسعود نیست.'],
      ["The bazaar, as long as the window closes properly.", 'بازار، به شرطی که پنجره‌ش درست بسته بشه.', "Oh, it closes. Opening it is the problem.", 'بسته که می‌شه. باز کردنش مشکله.']]],
    ["Can I help you with your bags?", 'کمکت کنم چمدون‌ها رو ببری؟', [
      ["Yes, thank you.", 'بله، ممنون.', "Oh! What's in here, stones?", 'وای! این تو چیه، سنگ؟'],
      ["No, I can manage.", 'نه، خودم می‌تونم.', "The lift is broken, so good luck.", 'آسانسور خرابه، پس موفق باشی.'],
      ["Be careful with that one. It's full of pistachios for my aunt.", 'مواظبِ اون یکی باش. پر از پسته‌ست برای خاله‌م.', "I'll guard it with my life. Well, most of it.", 'با جونم مراقبشم. خب، مراقبِ بیشترش.']]],
    ["What time would you like breakfast?", 'صبحونه رو ساعت چند می‌خوای؟', [
      ["At ten.", 'ساعت ده.', "Ten it is. Eggs, or more eggs?", 'ده، چشم. تخم‌مرغ، یا باز هم تخم‌مرغ؟'],
      ["Is it included?", 'صبحونه با اتاقه؟', "Of course! Our guests are our crown.", 'معلومه! مهمون تاجِ سرِ ماست.'],
      ["Could you send it up to my room?", 'می‌شه بفرستیش بالا تو اتاقم؟', "Certainly. The rooster will bring it.", 'حتماً. خروسه برات می‌آره.']]]],
  free: ["Where did you go on your best trip?", 'بهترین سفرت کجا بوده؟', [
    ['sea beach north caspian kish', "The sea! I can almost smell the salt.", 'دریا! انگار بوی نمکش رو حس می‌کنم.'],
    ['shiraz isfahan esfahan yazd tabriz tehran mashhad kerman', "What a city! Did you take a hundred photos of old doors?", 'چه شهری! صد تا عکس از درهای قدیمی گرفتی؟'],
    ['mountain mountains desert nature village', "Fresh air and no signal. Perfect.", 'هوای تازه و بدونِ آنتن. عالیه.'],
    ['turkey istanbul italy france paris germany dubai london', "So far away! Did you miss the tea?", 'چه دور! دلت برای چای تنگ نشد؟']],
    ["I would love to go there one day.", 'دلم می‌خواد یه روز برم اون‌جا.']],
  again: ["Welcome back! A little chat, or some words?", 'خوش برگشتی! یه گپِ کوچولو یا لغت؟'],
  bye: ["Sleep well, and ignore the rooster!", 'خوب بخوابی، به خروسه هم محل نده!'] },

{ id: 'mina', at: 'matab', name: 'دکتر مینا', job: 'پزشک', voice: 'af_sarah',
  talk: [
    ["Hello. Please take a seat. What seems to be the problem?", 'سلام. بفرما بشین. مشکل چیه؟', [
      ["I have a headache.", 'سردرد دارم.', "Too much screen, not enough sleep. I know you.", 'گوشیِ زیاد، خوابِ کم. می‌شناسمت.'],
      ["I've had a cough for three days.", 'سه روزه سرفه می‌کنم.', "Did your mother say it's because of your wet hair?", 'مامانت گفت به‌خاطرِ موی خیسه؟'],
      ["I feel tired all the time, no matter how much I sleep.", 'هر چقدر هم می‌خوابم، همیشه خسته‌ام.', "Same here. Let's check us both.", 'من هم همین‌طور. بیا هر دومون رو معاینه کنیم.']]],
    ["How much water do you drink?", 'چقدر آب می‌خوری؟', [
      ["Not enough.", 'کم.', "And tea doesn't count, before you ask.", 'قبل از این‌که بپرسی: چای حساب نیست.'],
      ["About eight glasses a day.", 'حدودِ هشت لیوان در روز.', "Excellent! Please come and teach my other patients.", 'عالیه! بیا به بقیه‌ی مریض‌هام هم یاد بده.'],
      ["Does the ice in my lemonade count?", 'یخِ توی لیمونادم حسابه؟', "Nice try. No.", 'تلاشِ خوبی بود. نه.']]],
    ["Are you afraid of needles?", 'از آمپول می‌ترسی؟', [
      ["Yes, very much!", 'آره، خیلی!', "Don't worry, I'm only asking. For now.", 'نگران نباش، فقط پرسیدم. فعلاً.'],
      ["A little. Can I look away?", 'یه کم. می‌شه نگاه نکنم؟', "Of course. Look at the eye chart.", 'حتماً. به تابلوی بینایی نگاه کن.'],
      ["I'd rather eat ten lemons than get one injection.", 'ده تا لیمو بخورم بهتره تا یه آمپول بزنم.', "Everyone says that, until they see the lemons.", 'همه همین رو می‌گن، تا وقتی لیموها رو می‌بینن.']]],
    ["Do you exercise?", 'ورزش می‌کنی؟', [
      ["I walk every day.", 'هر روز پیاده‌روی می‌کنم.', "Great. Keep going, the garden is beautiful.", 'چه خوب. ادامه بده، باغ هم قشنگه.'],
      ["I'm going to start on Saturday.", 'از شنبه شروع می‌کنم.', "Ah, the famous Saturday. It never comes.", 'آخ، همون شنبه‌ی معروف. هیچ‌وقت نمی‌رسه.'],
      ["Only when Mister Masoud is chasing me.", 'فقط وقتی آقا مسعود دنبالمه.', "Then leave your heater on. Doctor's orders!", 'پس بخاری رو روشن بذار. دستورِ پزشکه!']]]],
  free: ["What do you do to feel better on a bad day?", 'وقتی روزت بده، چی کار می‌کنی حالت بهتر بشه؟', [
    ['music song songs listen', "Music! No side effects at all.", 'موسیقی! هیچ عوارضی هم نداره.'],
    ['sleep nap bed', "Sleep. The cheapest medicine.", 'خواب. ارزون‌ترین دارو.'],
    ['friend friends talk family', "Talking helps. That's why I have two chairs.", 'حرف زدن کمک می‌کنه. برای همینه که دو تا صندلی دارم.'],
    ['chocolate cake ice food eat', "Chocolate? I didn't hear that. Give me some.", 'شکلات؟ من چیزی نشنیدم. یه کم به من هم بده.'],
    ['walk run gym sport football', "Moving! Your heart says thank you.", 'تحرک! قلبت ازت ممنونه.']],
    ["That sounds healthy. Keep doing it.", 'به نظر سالم می‌آد. ادامه‌ش بده.']],
  again: ["Feeling better? A chat, or some words?", 'بهتری؟ گپ بزنیم یا لغت؟'],
  bye: ["Drink water, and get some sleep!", 'آب بخور، یه کم هم بخواب!'] },

{ id: 'reza', at: 'taxi', name: 'آقا رضا', job: 'راننده تاکسی', voice: 'am_michael',
  talk: [
    ["Taxi! Where to, boss?", 'تاکسی! کجا بریم، رئیس؟', [
      ["To the airport, please.", 'فرودگاه، لطفاً.', "The airport? In this traffic? See you next week.", 'فرودگاه؟ تو این ترافیک؟ هفته‌ی دیگه می‌رسیم.'],
      ["Just around the corner.", 'همین سرِ نبش.', "You could walk, but then who would I talk to?", 'پیاده هم می‌شه رفت، ولی اون‌وقت من با کی حرف بزنم؟'],
      ["Anywhere you like, as long as there's air conditioning.", 'هر جا دوست داری، فقط کولر داشته باشه.', "Air conditioning? Open the window, my friend.", 'کولر؟ شیشه رو بکش پایین، رفیق.']]],
    ["Do you know a shortcut?", 'میان‌بُر بلدی؟', [
      ["Yes, turn left here.", 'آره، این‌جا بپیچ چپ.', "Left? That's a wall. But I like your confidence.", 'چپ؟ اون‌جا دیواره. ولی از اعتمادبه‌نفست خوشم اومد.'],
      ["No, I'm new here.", 'نه، تازه اومدم این‌جا.', "Perfect. Then we'll get lost together.", 'عالیه. پس با هم گم می‌شیم.'],
      ["My phone says this road is closed until May.", 'گوشیم می‌گه این راه تا اردیبهشت بسته‌ست.', "Phones know roads. I know people.", 'گوشی‌ها راه رو بلدن. من آدم‌ها رو.']]],
    ["What do you think of my driving?", 'رانندگیم چطوره؟', [
      ["It's very good.", 'خیلی خوبه.', "Thank you! My mother closes her eyes.", 'ممنون! مامانم چشم‌هاش رو می‌بنده.'],
      ["Could you slow down, please?", 'می‌شه لطفاً آروم‌تر بری؟', "Slow down? We're parked!", 'آروم‌تر؟ ما که پارکیم!'],
      ["I've never held a door handle this tightly.", 'تا حالا دستگیره‌ی در رو این‌قدر محکم نگرفته بودم.', "That handle has seen many things.", 'اون دستگیره خیلی چیزها دیده.']]],
    ["That's twenty coins. Do you have change?", 'می‌شه بیست سکه. پولِ خرد داری؟', [
      ["Yes, here you are.", 'آره، بفرما.', "Real change! I haven't seen that in years.", 'پولِ خردِ واقعی! سال‌ها بود ندیده بودم.'],
      ["Twenty? Yesterday it was ten!", 'بیست؟ دیروز ده تا بود!', "Yesterday I was younger.", 'دیروز جوون‌تر بودم.'],
      ["Keep the change, you've been a wonderful listener.", 'بقیه‌ش مالِ خودت، شنونده‌ی فوق‌العاده‌ای بودی.', "Same time next week, then?", 'پس هفته‌ی دیگه همین ساعت؟']]]],
  free: ["Tell me, what annoys you most in a big city?", 'بگو ببینم، تو یه شهرِ بزرگ چی بیشتر از همه رو اعصابته؟', [
    ['traffic cars car', "Traffic! I've read three novels at one red light.", 'ترافیک! من پشتِ یه چراغ قرمز سه تا رمان خوندم.'],
    ['noise loud noisy', "Noise! What? I can't hear you!", 'سروصدا! چی؟ نمی‌شنوم چی می‌گی!'],
    ['pollution air dirty smoke', "True. I once saw a blue sky. In a photo.", 'راست می‌گی. من یه بار آسمونِ آبی دیدم. تو عکس.'],
    ['price prices expensive money', "Don't say prices in my taxi. It cries.", 'تو تاکسیِ من حرفِ قیمت نزن. گریه‌ش می‌گیره.'],
    ['people crowded crowd', "Too many people! Except you, of course.", 'آدمِ زیاد! البته به جز شما.']],
    ["You're right! I should be the mayor.", 'راست می‌گی! من باید شهردار می‌شدم.']],
  again: ["Hop in! A chat, or some words?", 'بپر بالا! گپ بزنیم یا لغت؟'],
  bye: ["Don't slam the door! Please!", 'در رو محکم نبند! جونِ من!'] },

{ id: 'masoud', at: 'masoud', name: 'آقا مسعود', job: 'صاحب‌خونه', voice: 'am_onyx', pitch: .97,
  hamsaye: ["So you're my new neighbour! Rule number one: don't touch my heater!", 'پس همسایه‌ی جدید تویی! قانونِ اول: به بخاریِ من دست نمی‌زنی!'],
  talk: [
    ["Who turned on the heater?! Was it you?", 'کی بخاری رو روشن کرد؟! تو بودی؟', [
      ["No, it wasn't me!", 'نه، من نبودم!', "Hmm. I'm watching you.", 'هوم. حواسم بهت هست.'],
      ["It was cold, so I turned it on.", 'سرد بود، برای همین روشنش کردم.', "Are you cold? Put on some socks!", 'سردته؟ جوراب بپوش!'],
      ["I only touched it, and it came on by itself.", 'فقط دستم خورد، خودش روشن شد.', "By itself! And does it pay the bill by itself too?", 'خودش! لابد قبضش رو هم خودش می‌ده؟']]],
    ["Do you know how much gas costs?", 'می‌دونی گاز چنده؟', [
      ["No. Is it expensive?", 'نه. گرونه؟', "Expensive? I sleep with my jacket on!", 'گرونه؟ من با کت می‌خوابم!'],
      ["Sorry, I'll turn it off now.", 'ببخشید، الان خاموشش می‌کنم.', "Good. Slowly. Don't break the button.", 'خوبه. یواش. دکمه‌ش رو نشکنی.'],
      ["Let me pay half of the bill this month.", 'بذار این ماه نصفِ قبض رو من بدم.', "Half? Come in, come in! Have a biscuit!", 'نصفش رو؟ بیا تو، بیا تو! بیسکویت بخور!']]],
    ["I was making a speech, and you broke my flow!", 'داشتم سخنرانی می‌کردم، شقشقه‌ی منو به هم ریختی!', [
      ["I'm so sorry!", 'خیلی ببخشید!', "Now I have to start again. Ahem. Heaters!", 'حالا باید از اول بگم. اِهِم. بخاری‌ها!'],
      ["What was it about?", 'درباره‌ی چی بود؟', "Slippers. It was going to be historic.", 'دمپایی. قرار بود تاریخی بشه.'],
      ["Please go on. I was all ears.", 'ادامه بدین. سراپا گوش بودم.', "Really? Nobody ever says that. Sit, sit!", 'واقعاً؟ هیچ‌کس این رو بهم نمی‌گه. بشین، بشین!']]],
    ["You see this slipper? What do you think it's for?", 'این دمپایی رو می‌بینی؟ فکر می‌کنی برای چیه؟', [
      ["For walking.", 'برای راه رفتن.', "For walking! Ha! You're funny.", 'برای راه رفتن! ها! بامزه‌ای.'],
      ["Please don't throw it at me!", 'تو رو خدا پرتش نکن طرفم!', "Relax. It only flies when the heater is on.", 'آروم باش. فقط وقتی بخاری روشنه پرواز می‌کنه.'],
      ["It's a work of art, and it belongs in a museum.", 'یه اثرِ هنریه، جاش تو موزه‌ست.', "Finally, someone with culture.", 'بالاخره یه آدمِ بافرهنگ.']]]],
  free: ["If you were the boss of this house, what would you change?", 'اگه تو رئیسِ این خونه بودی، چی رو عوض می‌کردی؟', [
    ['heater heat warm gas temperature', "Don't even look at the heater!", 'به بخاری نگاه هم نکن!'],
    ['slipper slippers shoes', "The slippers stay. They're family.", 'دمپایی‌ها می‌مونن. عضوِ خونواده‌ن.'],
    ['food eat fridge kitchen', "The fridge? Close it! The light is on!", 'یخچال؟ ببندش! چراغش روشن مونده!'],
    ['internet wifi phone tv television', "The internet? I pay for that too, you know!", 'اینترنت؟ پولِ اون رو هم من می‌دم‌ها!']],
    ["Let the experts weigh in, my friend.", 'بذار کارشناس‌ها نظر بدن، جانم.']],
  again: ["You again! Is the heater off? Fine. Talk, or words?", 'باز تو! بخاری خاموشه؟ خب. حرف یا لغت؟'],
  bye: ["And turn off the lights when you leave!", 'رفتی بیرون چراغ‌ها رو هم خاموش کن!'] },

{ id: 'gol', at: 'gol', name: 'گلنار', job: 'گربه‌ش گم شده', voice: 'af_jessica', pitch: 1.17,
  talk: [
    ["Hi! I'm Golnar. I'm seven and a half. What's your name?", 'سلام! من گلنارم. هفت سال و نیممه. اسمِ تو چیه؟', [
      ["Hi! Nice to meet you.", 'سلام! از آشناییت خوشحالم.', "You talk like my teacher. Nice to meet you too!", 'مثل معلمم حرف می‌زنی. من هم خوشحالم!'],
      ["You can call me captain.", 'می‌تونی بهم بگی کاپیتان.', "Okay, captain! I'm the captain too.", 'باشه کاپیتان! من هم کاپیتانم.'],
      ["It's a long story, but I can give you a hint.", 'داستانش درازه، ولی می‌تونم یه راهنمایی بکنم.', "I love hints! And stories! And ice cream!", 'عاشقِ راهنمایی‌ام! و قصه! و بستنی!']]],
    ["Do you like the swing or the slide?", 'تاب رو دوست داری یا سرسره رو؟', [
      ["The swing!", 'تاب!', "Me too! I can almost touch the clouds.", 'من هم! نزدیکه دستم به ابرها برسه.'],
      ["The slide, but it's too small for me.", 'سرسره، ولی برام کوچیکه.', "You're not too big. The slide is just shy.", 'تو بزرگ نیستی. سرسره خجالتیه.'],
      ["I haven't been on a swing since I was your age.", 'از وقتی هم‌سنِ تو بودم سوارِ تاب نشدم.', "That's the saddest thing I've ever heard.", 'غمگین‌ترین چیزیه که تا حالا شنیدم.']]],
    ["Why do grown-ups drink so much tea?", 'چرا بزرگ‌ترها این‌قدر چای می‌خورن؟', [
      ["Because they are tired.", 'چون خسته‌ن.', "They should have a nap. I have naps.", 'باید چرت بزنن. من چرت می‌زنم.'],
      ["Because they like talking.", 'چون حرف زدن رو دوست دارن.', "My grandma can talk for ten teas.", 'مامان‌بزرگم اندازه‌ی ده تا چای حرف می‌زنه.'],
      ["Nobody knows. It's one of life's great mysteries.", 'هیچ‌کس نمی‌دونه. یکی از رازهای بزرگِ زندگیه.', "I knew it!", 'می‌دونستم!']]],
    ["I'm a little sad today. I lost my cat, Pashmak.", 'امروز یه کم ناراحتم. گربه‌م، پشمک، گم شده.', [
      ["Oh no! I'll help you.", 'ای وای! کمکت می‌کنم.', "Really? You're the best!", 'واقعاً؟ تو بهترینی!'],
      ["What does he look like?", 'چه شکلیه؟', "He's orange, and he thinks he's a lion.", 'نارنجیه و فکر می‌کنه شیره.'],
      ["Don't worry, cats always come back when they're hungry.", 'نگران نباش، گربه‌ها گشنه‌شون که بشه برمی‌گردن.', "But he ate five breakfasts today!", 'ولی امروز پنج تا صبحونه خورده!']]]],
  clue: {
    chai: ["He loves warm things. Maybe he is near the tea house, next to the samovar.", 'عاشقِ چیزهای گرمه. شاید نزدیکِ چای‌خونه‌ست، پیشِ سماور.'],
    nan: ["This morning he smelled like bread. Look around the bakery!", 'امروز صبح بوی نون می‌داد. دور و برِ نونوایی رو بگرد!'],
    ketab: ["He likes quiet places with lots of paper. Try the bookshop.", 'جاهای ساکت و پر از کاغذ رو دوست داره. کتاب‌فروشی رو ببین.'],
    taxi: ["He likes to sleep under yellow cars. Go and look in the street.", 'دوست داره زیرِ ماشین‌های زرد بخوابه. برو تو خیابون رو نگاه کن.'],
    masoud: ["He always steals slippers. Somebody in the alley must be angry!", 'همیشه دمپایی می‌دزده. حتماً یکی تو کوچه عصبانیه!'] },
  wait: ["Please bring him back. He has a red collar with a little bell.", 'تو رو خدا بیارش. یه قلاده‌ی قرمز با یه زنگوله‌ی کوچیک داره.'],
  found: ["Pashmak! You found him! Look, he's so happy. Thank you, thank you!", 'پشمک! پیداش کردی! ببین چقدر خوشحاله. ممنون، ممنون!'],
  free: ["If Pashmak could talk, what would he say?", 'اگه پشمک حرف می‌زد، چی می‌گفت؟', [
    ['food eat hungry fish milk chicken', "Yes! He only thinks about food.", 'آره! همه‌ش تو فکرِ غذاست.'],
    ['love thank thanks', "Aww! I love him too.", 'آخی! من هم دوستش دارم.'],
    ['sleep tired bed', "He says that with his eyes every day.", 'هر روز با چشم‌هاش همین رو می‌گه.']],
    ["Ha ha! Look, he is nodding!", 'ها ها! ببین، داره سر تکون می‌ده!']],
  again: ["Hi, captain! Talk, or words?", 'سلام کاپیتان! حرف بزنیم یا لغت؟'],
  bye: ["Bye! Pashmak says bye too!", 'خداحافظ! پشمک هم خداحافظی می‌کنه!'] },

{ id: 'bibi', at: 'bibi', name: 'بی‌بی گل', job: 'مامان‌بزرگِ محله', voice: 'bf_isabella', pitch: .94,
  talk: [
    ["Come, my dear. Have you eaten?", 'بیا عزیزم. غذا خوردی؟', [
      ["Yes, thank you.", 'آره، ممنون.', "You look thin. Have some more.", 'لاغر شدی. یه کم دیگه بخور.'],
      ["Not yet, but I'm fine.", 'هنوز نه، ولی خوبم.', "Not yet? At this hour? Sit down!", 'هنوز نه؟ این وقتِ روز؟ بشین!'],
      ["I couldn't eat another bite, honestly.", 'راستش دیگه یه لقمه هم جا ندارم.', "Just some fruit, then. Fruit doesn't count.", 'پس یه کم میوه. میوه که حساب نیست.']]],
    ["Guess who this scarf is for.", 'حدس بزن این شال‌گردن رو برای کی می‌بافم.', [
      ["Is it for me?", 'برای منه؟', "It is now!", 'حالا دیگه آره!'],
      ["For your grandson?", 'برای نوه‌ت؟', "He has eleven already. He's hiding from me.", 'اون یازده تا داره. ازم قایم می‌شه.'],
      ["Judging by the size, it must be for a giraffe.", 'با این اندازه، حتماً برای زرافه‌ست.', "Cheeky! Fine, I'll stop at three metres.", 'ای شیطون! باشه، سه متر که شد ولش می‌کنم.']]],
    ["We had no phones when I was young. Do you know what we did?", 'جوون که بودم گوشی نداشتیم. می‌دونی چی کار می‌کردیم؟', [
      ["You talked to people.", 'با آدم‌ها حرف می‌زدین.', "Yes! On the roof, all night long.", 'آره! رو پشت‌بوم، تا خودِ صبح.'],
      ["You told each other stories.", 'برای هم قصه می‌گفتین.', "The same three stories. They got better every year.", 'همون سه تا قصه. هر سال هم بهتر می‌شد.'],
      ["You must have been bored to death!", 'حتماً از بی‌حوصلگی می‌مردین!', "Bored? I had seven brothers.", 'بی‌حوصلگی؟ من هفت تا برادر داشتم.']]],
    ["So, when are you getting married?", 'خب، کِی عروسی می‌کنی؟', [
      ["Not now!", 'الان نه!', "That's what my sister said. She's eighty.", 'خواهرم هم همین رو می‌گفت. الان هشتاد سالشه.'],
      ["I'm already married.", 'من ازدواج کردم.', "Wonderful! And why wasn't I invited?", 'به‌به! پس چرا من رو دعوت نکردی؟'],
      ["As soon as I find someone who cooks like you.", 'همین که یکی رو پیدا کنم که مثلِ تو آشپزی کنه.', "What a charmer! Take two more cookies.", 'ای زبون‌باز! دو تا کلوچه‌ی دیگه بردار.']]]],
  free: ["Tell me about your childhood, dear. What do you remember?", 'از بچگی‌هات بگو عزیزم. چی یادته؟', [
    ['grandmother grandma grandfather grandpa', "Grandmothers are the best. I'm not saying it because I am one.", 'مامان‌بزرگ‌ها بهترینن. برای این نمی‌گم که خودم یکی‌شونم.'],
    ['play played game games football ball', "We played until the street lights came on.", 'ما هم تا روشن شدنِ چراغ‌های کوچه بازی می‌کردیم.'],
    ['school teacher', "School! I still remember my teacher's ruler.", 'مدرسه! هنوز خط‌کشِ معلمم یادمه.'],
    ['summer holiday village garden', "Summers were longer then. I'm sure of it.", 'تابستون‌ها اون موقع طولانی‌تر بود. مطمئنم.']],
    ["What a sweet memory. Keep it safe.", 'چه خاطره‌ی شیرینی. خوب نگهش دار.']],
  again: ["My dear! Sit, sit. A chat, or some words?", 'عزیزم! بشین، بشین. گپ بزنیم یا لغت؟'],
  bye: ["Take a jacket, dear. It gets cold.", 'یه ژاکت بردار عزیزم. هوا سرد می‌شه.'] },
// اهالی محله‌های تازه
{ id: 'kami', at: 'kami', name: 'آشپز کامی', job: 'کباب‌پز', voice: 'am_puck', pitch: .95,
  talk: [
    ["Come in, come in! Can you smell that? What would you like?", 'بفرما تو، بفرما تو! بوش رو می‌شنوی؟ چی میل داری؟', [
      ["A kebab, please.", 'یه کباب، لطفاً.', "One kebab! Every good friendship starts like this.", 'یه کباب! هر رفاقتِ خوبی همین‌جوری شروع می‌شه.'],
      ["What is the best thing you make?", 'بهترین چیزی که درست می‌کنی چیه؟', "Everything! But my mother says the rice. So, the rice.", 'همه‌چی! ولی مامانم می‌گه برنج. پس، برنج.'],
      ["Whatever you would cook for your own family.", 'هر چی که برای خونواده‌ی خودت می‌پزی.', "For family? Then sit down. This will take a while.", 'برای خونواده؟ پس بشین. طول می‌کشه.']]],
    ["My name is Kami. I have cooked here for thirty years. Do you like to cook?", 'اسمم کامیه. سی ساله این‌جا آشپزی می‌کنم. تو آشپزی دوست داری؟', [
      ["No, I like to eat.", 'نه، خوردن رو دوست دارم.', "Perfect! I cook, you eat. We are a team.", 'عالی! من می‌پزم، تو می‌خوری. ما یه تیمیم.'],
      ["Yes, but I burn everything.", 'آره، ولی همه‌چی رو می‌سوزونم.', "Burnt food has more taste. That's what I tell people.", 'غذای سوخته مزه‌ش بیشتره. من به مردم همین رو می‌گم.'],
      ["I can make tea and one kind of egg.", 'چای بلدم و یه مدل تخم‌مرغ.', "Tea and an egg! Half the world lives on that.", 'چای و تخم‌مرغ! نصفِ دنیا با همین زنده‌ن.']]],
    ["Here you are! Careful, the plate is hot. How is it?", 'بفرما! مواظب باش، بشقابش داغه. چطوره؟', [
      ["It's delicious!", 'خوشمزه‌ست!', "Say it again, but louder. My brother lives next door.", 'یه بارِ دیگه بگو، بلندتر. داداشم همسایه‌ی بغلیه.'],
      ["It needs a little salt.", 'یه کم نمک می‌خواد.', "Salt! You have a brave mouth. Here.", 'نمک! چه زبونِ شجاعی داری. بیا.'],
      ["I can't talk right now, I'm too busy eating.", 'الان نمی‌تونم حرف بزنم، دارم می‌خورم.', "That's the best review I've ever had.", 'بهترین نظریه که تا حالا شنیده‌م.']]]],
  free: ["Tell me, what is the best meal you have ever eaten?", 'بگو ببینم، بهترین غذایی که تا حالا خورده‌ای چی بوده؟', [
    ['mother mom mum grandmother grandma home', "Home cooking! I can never win against that.", 'غذای خونگی! هیچ‌وقت حریفش نمی‌شم.'],
    ['kebab meat chicken', "Meat and fire! You came to the right place.", 'گوشت و آتیش! جای درستی اومدی.'],
    ['pizza pasta burger', "Not bad. But did it come with grilled tomato?", 'بد نیست. ولی گوجه‌ی کبابی هم داشت؟'],
    ['rice soup stew', "A warm plate, a warm heart. Beautiful.", 'بشقابِ گرم، دلِ گرم. چه قشنگ.']],
    ["Stop! Now I'm hungry, and I'm the cook!", 'بسه! گرسنه‌م شد، تازه خودم آشپزم!']],
  again: ["You're back! The grill missed you. Talk, or words?", 'برگشتی! دلِ منقل برات تنگ شده بود. گپ بزنیم یا لغت؟'],
  bye: ["Come back hungry!", 'گرسنه برگرد!'] },

{ id: 'nakhoda', at: 'nakhoda', name: 'ناخدا جاسم', job: 'ناخدا', voice: 'am_fenrir', pitch: .87,
  talk: [
    ["Ahoy, my friend! Welcome to the sea. Is this your first time here?", 'آهای رفیق! به دریا خوش اومدی. اولین باره می‌آی این‌جا؟', [
      ["Yes, it's beautiful!", 'آره، چقدر قشنگه!', "I know! I say good morning to it every day.", 'می‌دونم! هر روز بهش صبح به‌خیر می‌گم.'],
      ["No, I come here every summer.", 'نه، هر تابستون می‌آم.', "Then the sea knows your feet.", 'پس دریا پاهات رو می‌شناسه.'],
      ["I took a wrong turn at the kebab shop.", 'دمِ کبابی اشتباه پیچیدم.', "Ha! The best trips start with a wrong turn.", 'ها! بهترین سفرها با یه پیچِ اشتباهی شروع می‌شن.']]],
    ["I am Captain Jasem, and this white bird is Admiral. What did he take from you?", 'من ناخدا جاسمم، این پرنده‌ی سفید هم دریاسالاره. چی ازت برداشت؟', [
      ["My sandwich!", 'ساندویچم رو!', "He is a thief, but a very clean one.", 'دزده، ولی خیلی تمیز کار می‌کنه.'],
      ["Nothing yet.", 'هنوز هیچی.', "Wait five minutes. And hold your hat.", 'پنج دقیقه صبر کن. کلاهت رو هم بگیر.'],
      ["He only looked at me and shook his head.", 'فقط نگاهم کرد و سر تکون داد.', "That means he likes you. Or he is hungry.", 'یعنی ازت خوشش اومده. یا گرسنه‌ست.']]],
    ["My boat is ready, but between us, I don't like waves. Shall we go, or shall we drink tea?", 'قایقم حاضره، ولی بینِ خودمون بمونه، من از موج خوشم نمی‌آد. بریم یا چای بخوریم؟', [
      ["Tea, please.", 'چای، لطفاً.', "Good sailor! The best stories happen next to the boat.", 'آفرین ملوان! بهترین قصه‌ها کنارِ قایق اتفاق می‌افتن.'],
      ["Let's go! I'm not afraid.", 'بریم! من نمی‌ترسم.', "You are not afraid. I am. So, tea!", 'تو نمی‌ترسی، من می‌ترسم. پس، چای!'],
      ["We can drink tea on the boat, very close to the beach.", 'می‌تونیم تو قایق چای بخوریم، خیلی نزدیکِ ساحل.', "You should be the captain. Take my hat. No, give it back.", 'تو باید ناخدا باشی. کلاهم رو بگیر. نه، پسش بده.']]]],
  free: ["If you had a boat, where would you go?", 'اگه یه قایق داشتی، کجا می‌رفتی؟', [
    ['island islands', "An island! Take a book, and leave the phone with me.", 'جزیره! یه کتاب ببر، گوشیت رو هم بده من.'],
    ['fish fishing', "Fishing! The fish will be so happy to meet you. Or not.", 'ماهیگیری! ماهی‌ها از دیدنت خیلی خوشحال می‌شن. شاید هم نه.'],
    ['world everywhere around countries', "Around the world! Send me a postcard from the other side.", 'دورِ دنیا! از اون طرفش برام کارت‌پستال بفرست.'],
    ['home nowhere', "A boat that stays at home! Just like mine.", 'قایقی که خونه می‌مونه! عینِ مالِ من.']],
    ["A good plan! The wind heard you.", 'نقشه‌ی خوبیه! باد شنید چی گفتی.']],
  again: ["Ahoy again! Admiral said you would come. A story, or some words?", 'باز هم آهای! دریاسالار گفت می‌آی. قصه بگیم یا لغت؟'],
  bye: ["Fair winds, my friend! And hide your lunch!", 'بادِ موافق، رفیق! ناهارت رو هم قایم کن!'] },

{ id: 'poolad', at: 'poolad', name: 'مربی پولاد', job: 'مربیِ گل‌کوچیک', voice: 'am_michael', pitch: 1.07,
  talk: [
    ["Hey, you! You look fast. Do you play football?", 'هی، تو! تند به نظر می‌آی. فوتبال بازی می‌کنی؟', [
      ["Yes, I love it!", 'آره، عاشقشم!', "Finally! A player who knows which side is ours.", 'بالاخره! یه بازیکن که می‌دونه کدوم طرف مالِ ماست.'],
      ["Not really.", 'نه خیلی.', "Perfect! You will fit in my team very well.", 'عالیه! خیلی خوب تو تیمم جا می‌افتی.'],
      ["Only on my sofa, with a big bag of crisps.", 'فقط رو مبل، با یه بسته چیپسِ گنده.', "A professional viewer! We need fans too.", 'تماشاچیِ حرفه‌ای! طرفدار هم لازم داریم.']]],
    ["I'm Coach Poolad. My team has never won a game. Not one! What do you think?", 'من مربی پولادم. تیمم تا حالا یه بازی هم نبرده. یکی هم نه! نظرت چیه؟', [
      ["Don't give up!", 'تسلیم نشو!', "Never! I even bought new socks.", 'هیچ‌وقت! تازه جورابِ نو هم خریده‌م.'],
      ["Maybe you need more practice.", 'شاید تمرینِ بیشتر لازم دارین.', "Practice! That's what the other teams say too.", 'تمرین! تیم‌های دیگه هم همین رو می‌گن.'],
      ["Then nobody is afraid of you. Use it!", 'پس هیچ‌کس ازتون نمی‌ترسه. ازش استفاده کن!', "Oh! You think like a real coach. Do you want a whistle?", 'اوه! مثلِ یه مربیِ واقعی فکر می‌کنی. سوت می‌خوای؟']]],
    ["OK, warm up with me! Hands up, hands down! How do you feel?", 'خب، باهام گرم کن! دست‌ها بالا، دست‌ها پایین! چه حسی داری؟', [
      ["Great!", 'عالی!', "Great! Again! Now I'm tired. Stop!", 'عالی! دوباره! وای خسته شدم. بسه!'],
      ["People are looking at us.", 'مردم دارن نگاهمون می‌کنن.', "Good! Wave at them. That's exercise too.", 'خوبه! براشون دست تکون بده. اونم ورزشه.'],
      ["I think I've used all my energy for this week.", 'فکر کنم همه‌ی انرژیِ این هفته‌م تموم شد.', "Take an orange. Oranges fix everything.", 'یه پرتقال بردار. پرتقال همه‌چی رو درست می‌کنه.']]]],
  free: ["What do you do to feel strong and happy?", 'چی‌کار می‌کنی که حسِ قوی و خوشحال بودن داشته باشی؟', [
    ['run running walk walking', "Good legs, good day! Keep moving.", 'پای خوب، روزِ خوب! همین‌جوری ادامه بده.'],
    ['sleep rest', "Sleep is training with your eyes closed.", 'خواب، تمرین با چشمِ بسته‌ست.'],
    ['friends friend family', "A good team off the field. That's half of the game.", 'یه تیمِ خوب بیرونِ زمین. نصفِ بازی همینه.'],
    ['music dance dancing', "Dancing is running with style!", 'رقص، دویدنِ باکلاسه!']],
    ["I like it! I'll put it in our training plan.", 'خوشم اومد! می‌ذارمش تو برنامه‌ی تمرین.']],
  again: ["Champion! You came back! Shall we talk, or train with words?", 'قهرمان! برگشتی! گپ بزنیم یا با لغت تمرین کنیم؟'],
  bye: ["Good game! Drink some water!", 'بازیِ خوبی بود! آب بخور!'] },

{ id: 'niloofar', at: 'niloofar', name: 'خانم نیلوفر', job: 'مدیرِ شرکت', voice: 'af_alloy', pitch: 1,
  talk: [
    ["Good morning! You must be my ten o'clock. Are you here for the job?", 'صبح به‌خیر! حتماً قرارِ ساعتِ ده منی. برای کار اومدی؟', [
      ["Yes, I am.", 'آره.', "Lovely! You are the first person who came. And the last.", 'چه خوب! اولین کسی هستی که اومده. آخرینش هم هستی.'],
      ["What is the job, exactly?", 'کارش دقیقاً چیه؟', "Good question. We are still thinking about it.", 'سؤالِ خوبیه. هنوز داریم بهش فکر می‌کنیم.'],
      ["No, but I'll take it if it comes with free coffee.", 'نه، ولی اگه قهوه‌ش مجانی باشه قبول می‌کنم.', "It does! Welcome to the team.", 'مجانیه! به تیم خوش اومدی.']]],
    ["I'm Niloofar. This is Henry, our plant, and that's the printer. Don't look at it. Are you good with machines?", 'من نیلوفرم. این هنریه، گلدونمون. اونم پرینتره. نگاهش نکن. با دستگاه‌ها میونه‌ت خوبه؟', [
      ["Yes, quite good.", 'آره، خوبه.', "Wonderful! It bites on the left side.", 'محشره! از سمتِ چپ گاز می‌گیره.'],
      ["No, they hate me.", 'نه، ازم متنفرن.', "Then you and I will be great friends.", 'پس من و تو رفیق‌های خوبی می‌شیم.'],
      ["I can turn things off and on again.", 'می‌تونم چیزها رو خاموش و دوباره روشن کنم.', "That is ninety percent of the job!", 'نود درصدِ کار همینه!']]],
    ["Last question. Why should we choose you?", 'سؤالِ آخر. چرا باید تو رو انتخاب کنیم؟', [
      ["Because I work hard.", 'چون سخت کار می‌کنم.', "Good. Somebody here should.", 'خوبه. بالاخره یکی این‌جا باید این کار رو بکنه.'],
      ["Because I'm kind, and I learn fast.", 'چون مهربونم و زود یاد می‌گیرم.', "Kind and fast! That's rarer than gold.", 'مهربون و زودیادگیر! از طلا کمیاب‌تره.'],
      ["Because there's nobody else in the waiting room.", 'چون تو اتاقِ انتظار هیچ‌کسِ دیگه‌ای نیست.', "Honest, funny and right. You start on Monday!", 'راستگو، بامزه، تازه درست هم می‌گه. از دوشنبه شروع کن!']]]],
  free: ["Tell me about your dream job. What would you do all day?", 'از شغلِ رؤیاییت بگو. کلِ روز چی‌کار می‌کردی؟', [
    ['doctor nurse help people', "Helping people! The world needs more of you.", 'کمک به مردم! دنیا بیشتر از امثالِ تو لازم داره.'],
    ['travel traveling travelling world', "Paid to travel! If you find that job, call me.", 'پول بگیری که سفر کنی! اگه پیداش کردی، به منم زنگ بزن.'],
    ['teacher teach school', "A teacher! Long holidays and short coffee breaks.", 'معلم! تعطیلاتِ طولانی و زنگِ تفریحِ کوتاه.'],
    ['nothing sleep home', "Doing nothing is a full-time job. Ask my cousin.", 'هیچ کاری نکردن یه شغلِ تمام‌وقته. از پسرخاله‌م بپرس.']],
    ["Interesting! And here, that really means interesting.", 'جالبه! این‌جا این دفعه واقعاً یعنی جالبه.']],
  again: ["You're on time! Henry is impressed. Shall we chat, or work on some words?", 'سرِ وقت اومدی! هنری تحتِ تأثیر قرار گرفت. گپ بزنیم یا رو لغت کار کنیم؟'],
  bye: ["Thank you for coming in. No emails after six!", 'ممنون که اومدی. بعد از شش ایمیل تعطیل!'] },

{ id: 'mahtab', at: 'mahtab', name: 'مهتاب', job: 'مأمورِ ایستگاه', voice: 'af_aoede', pitch: 1,
  talk: [
    ["Welcome to the station! Where would you like to go today?", 'به ایستگاه خوش اومدی! امروز کجا می‌خوای بری؟', [
      ["To the sea, please.", 'دریا، لطفاً.', "The sea is ten minutes on foot. My train takes two hours.", 'دریا پیاده ده دقیقه‌ست. قطارِ من دو ساعت طولش می‌ده.'],
      ["When does the next train leave?", 'قطارِ بعدی کِی راه می‌افته؟', "That is a beautiful question. Nobody knows.", 'چه سؤالِ قشنگی. هیچ‌کس نمی‌دونه.'],
      ["Anywhere, as long as there's a window seat.", 'هر جا، به شرطی که صندلیِ کنارِ پنجره باشه.', "A real traveller! Platform two, my friend.", 'یه مسافرِ واقعی! سکوی دو، رفیق.']]],
    ["I'm Mahtab. I have worked here for eleven years, and I have never missed a train. Have you?", 'من مهتابم. یازده ساله این‌جا کار می‌کنم و هیچ‌وقت از قطار جا نموندم. تو چی؟', [
      ["Yes, many times.", 'آره، خیلی وقت‌ها.', "Don't worry. Here, the trains miss you.", 'نگران نباش. این‌جا قطارها از تو جا می‌مونن.'],
      ["No, I always come early.", 'نه، همیشه زود می‌آم.', "Early! Can I shake your hand?", 'زود! می‌شه باهات دست بدم؟'],
      ["I once missed it by ten seconds and waved at everyone.", 'یه بار با ده ثانیه تأخیر جا موندم و برای همه دست تکون دادم.', "They waved back, I hope! Trains are polite.", 'امیدوارم اون‌ها هم دست تکون داده باشن! قطارها مؤدبن.']]],
    ["Attention, please! ... Sorry, it's a habit. Is that bag yours?", 'توجه، لطفاً! ... ببخشید، عادته. اون ساک مالِ توئه؟', [
      ["Yes, it's mine.", 'آره، مالِ منه.', "Good. Please don't leave it alone. It gets sad.", 'خوبه. لطفاً تنهاش نذار. غصه‌ش می‌گیره.'],
      ["No, I came with empty hands.", 'نه، دستِ خالی اومدم.', "Light and free! That's the best way to travel.", 'سبک و آزاد! بهترین جورِ سفر همینه.'],
      ["I thought it was your lunch.", 'فکر کردم ناهارِ توئه.', "It IS my lunch! Give it back!", 'ناهارمه دیگه! پسش بده!']]]],
  free: ["What was the best trip of your life?", 'بهترین سفرِ زندگیت کدوم بوده؟', [
    ['family mother father parents', "A family trip! Loud, full and wonderful.", 'سفرِ خونوادگی! شلوغ، پُر و محشر.'],
    ['friends friend', "Friends make every road shorter.", 'رفیق هر راهی رو کوتاه‌تر می‌کنه.'],
    ['sea beach north mountain mountains', "Fresh air and a new view. I can hear it in your voice.", 'هوای تازه و منظره‌ی نو. از صدات معلومه.'],
    ['alone', "Alone! Then you know how to be your own good company.", 'تنها! پس بلدی هم‌سفرِ خوبِ خودت باشی.']],
    ["Lovely! I almost want to leave my chair.", 'چه خوب! نزدیکه از صندلیم پا شم.']],
  again: ["Attention, please! My favourite passenger is here! Talk, or words?", 'توجه، لطفاً! مسافرِ محبوبم رسید! گپ بزنیم یا لغت؟'],
  bye: ["Have a good trip, even if you're only going home!", 'سفر به‌خیر، حتی اگه فقط داری می‌ری خونه!'] },

{ id: 'bahram', at: 'bahram', name: 'بهرام خان', job: 'کارگردان', voice: 'bm_fable', pitch: 1.05,
  talk: [
    ["Stop! Don't move! The light on your face is perfect. Have you ever been in a film?", 'وایسا! تکون نخور! نورِ صورتت عالیه. تا حالا تو فیلم بوده‌ای؟', [
      ["No, never.", 'نه، هیچ‌وقت.', "Until today! You are now in scene four.", 'تا امروز! از الان تو صحنه‌ی چهاری.'],
      ["Only in my mother's videos.", 'فقط تو فیلم‌های مامانم.', "Mothers are the greatest directors. They never say cut.", 'مامان‌ها بزرگ‌ترین کارگردانن. هیچ‌وقت کات نمی‌دن.'],
      ["Can I move now? There's a camel behind you.", 'حالا می‌تونم تکون بخورم؟ یه شتر پشتِ سرته.', "He's the star. Please don't look him in the eyes.", 'اون ستاره‌ی فیلمه. لطفاً تو چشم‌هاش نگاه نکن.']]],
    ["I am Bahram, director, actor, genius. In my last film I was a dead man for three hours! Did you see it?", 'من بهرامم؛ کارگردان، بازیگر، نابغه. تو آخرین فیلمم سه ساعت مرده بودم! دیدیش؟', [
      ["Yes, you were great!", 'آره، عالی بودی!', "Thank you! I didn't blink for two days.", 'ممنون! دو روز پلک نزدم.'],
      ["No, sorry.", 'نه، ببخشید.', "Nobody did! It is very deep.", 'هیچ‌کس ندیده! خیلی عمیقه.'],
      ["I saw the beginning. Then I slept very well.", 'اولش رو دیدم. بعدش خیلی خوب خوابیدم.', "My films relax people. I should sell pillows.", 'فیلم‌هام مردم رو آروم می‌کنه. باید بالش بفروشم.']]],
    ["Now act with me! You are a king, and I am hungry. What do you say?", 'حالا باهام بازی کن! تو پادشاهی و من گرسنه‌م. چی می‌گی؟', [
      ["Give this man some food!", 'به این مرد غذا بدین!', "Oh, my king! And a drink too, perhaps?", 'اوه، پادشاهِ من! یه نوشیدنی هم، شاید؟'],
      ["Go home. I'm busy.", 'برو خونه. کار دارم.', "What a cold king! I'm crying. It's perfect!", 'چه پادشاهِ سنگدلی! دارم گریه می‌کنم. عالیه!'],
      ["Even a king has to wait for the kebab.", 'حتی پادشاه هم باید منتظرِ کباب بمونه.', "Cut! Wonderful! Write that down, somebody!", 'کات! محشر بود! یکی این رو بنویسه!']]]],
  free: ["Tell me about a film you will never forget.", 'از فیلمی بگو که هیچ‌وقت یادت نمی‌ره.', [
    ['love romantic romance', "Love! People, rain and bad umbrellas.", 'عشق! آدم‌ها، بارون و چترهای خراب.'],
    ['scary horror afraid ghost', "Scary! I leave the lights on for a week.", 'ترسناک! من یه هفته چراغ رو روشن می‌ذارم.'],
    ['funny comedy laugh laughed', "Making people laugh is the hardest job in the world.", 'خندوندنِ مردم سخت‌ترین کارِ دنیاست.'],
    ['action fight war hero', "Cars, fire and a clean white shirt. How do they do it?", 'ماشین، آتیش و یه پیرهنِ سفیدِ تمیز. چطور این کار رو می‌کنن؟']],
    ["I haven't seen it, but I'll say that I have.", 'ندیدمش، ولی می‌گم دیده‌م.']],
  again: ["My star is back! Shall we talk, or shall we practise some words?", 'ستاره‌م برگشت! گپ بزنیم یا لغت تمرین کنیم؟'],
  bye: ["And... cut! See you in part two!", 'و... کات! تو قسمتِ دو می‌بینمت!'] },

{ id: 'sarban', at: 'sarban', name: 'ساربان', job: 'شتردار', voice: 'bm_george', pitch: .85,
  talk: [
    ["Peace, traveller. You came a long way. Are you tired?", 'سلام، مسافر. راهِ درازی اومدی. خسته‌ای؟', [
      ["Yes, a little.", 'آره، یه کم.', "Sit. The sand is a big, warm chair.", 'بشین. ماسه یه صندلیِ بزرگِ گرمه.'],
      ["No, I took a taxi.", 'نه، با تاکسی اومدم.', "A taxi to the desert! The camels are laughing.", 'تاکسی تا کویر! شترها دارن می‌خندن.'],
      ["My legs are tired, but my eyes are not.", 'پاهام خسته‌ن، ولی چشم‌هام نه.', "You speak like my grandfather. That is a big compliment.", 'مثلِ بابابزرگم حرف می‌زنی. این تعریفِ بزرگیه.']]],
    ["This is Princess, and the sleepy one is Biscuit. Have you ever touched a camel?", 'این شاهزاده‌ست، اون خوابالوئه هم بیسکوییته. تا حالا به شتر دست زده‌ای؟', [
      ["No, can I?", 'نه، می‌تونم؟', "Slowly. First, let her smell your hand. Good.", 'آروم. اول بذار دستت رو بو کنه. خوبه.'],
      ["Yes, once, at a zoo.", 'آره، یه بار، تو باغ‌وحش.', "There, you visit them. Here, they visit you.", 'اون‌جا تو می‌ری دیدنشون. این‌جا اون‌ها می‌آن دیدنِ تو.'],
      ["I think she has just eaten my ticket.", 'فکر کنم همین الان بلیتم رو خورد.', "Then you have to stay for dinner.", 'پس باید برای شام بمونی.']]],
    ["Listen. ... Do you hear that?", 'گوش کن. ... می‌شنوی؟', [
      ["I hear nothing.", 'هیچی نمی‌شنوم.', "Yes. We have a lot of that here. It's free.", 'آره. از این این‌جا زیاد داریم. مجانیه.'],
      ["I can hear the wind.", 'صدای باد رو می‌شنوم.', "It is telling the hills to move over.", 'داره به تپه‌ها می‌گه برن اون‌ورتر.'],
      ["I can hear my own heart, and maybe a hungry camel.", 'صدای قلبِ خودم رو می‌شنوم، شاید هم یه شترِ گرسنه.', "Both are telling the truth.", 'هر دو راست می‌گن.']]]],
  free: ["What makes you feel peaceful?", 'چی بهت آرامش می‌ده؟', [
    ['music song songs', "Music is silence with a nice dress.", 'موسیقی سکوتیه که لباسِ قشنگ پوشیده.'],
    ['nature sea rain trees sky stars', "Then you already know the way out of the city.", 'پس راهِ بیرون رفتن از شهر رو بلدی.'],
    ['family friends mother people', "Good people are a kind of shade.", 'آدمِ خوب یه جور سایه‌ست.'],
    ['sleep bed home tea coffee', "A warm cup and a closed door. Yes.", 'یه لیوانِ گرم و یه درِ بسته. آره.']],
    ["Keep it close. Some people search all their life.", 'نزدیک نگهش دار. بعضی‌ها یه عمر دنبالش می‌گردن.']],
  again: ["The traveller returns. Sit down. Shall we talk, or shall we count some words?", 'مسافر برگشت. بشین. گپ بزنیم یا چند تا لغت بشمریم؟'],
  bye: ["Walk slowly. The way knows you now.", 'آروم برو. راه دیگه تو رو می‌شناسه.'] },
];

// دکان‌دارها: خوشامد، دو تا «درست»، دو تا «غلط»، حرف آخر وقتی خوب یا بد خریده‌ای
window.DOKAN = [
{ id: 'loghat', shop: 'لغت‌فروشی', name: 'آقای واژه‌پور', voice: 'bm_lewis', pitch: 1.02, say: {
  hi: ["Welcome! Fresh words, picked this morning!", 'خوش اومدی! لغتِ تازه، همین امروز صبح چیدم!'],
  yes1: ["Sold! That word is yours.", 'فروخته شد! این لغت مالِ توئه.'], yes2: ["Beautiful! Shall I wrap it for you?", 'به‌به! بپیچم براتون؟'],
  no1: ["Oh dear, wrong jar.", 'ای بابا، شیشه رو اشتباه برداشتی.'], no2: ["No, no. Smell it again.", 'نه، نه. دوباره بو کن.'],
  good: ["What a customer! Come back tomorrow.", 'چه مشتری‌ای! فردا هم بیا.'], bad: ["Words are like nuts. Some are hard to crack.", 'لغت مثل آجیله؛ بعضیاش سفته.'] } },
{ id: 'gerammar', shop: 'گرامرفروشی', name: 'اوستا قاعده', voice: 'am_michael', pitch: .93, say: {
  hi: ["Broken sentence? Bring it here, I'll fix it.", 'جمله‌ت خرابه؟ بیار این‌جا، درستش می‌کنم.'],
  yes1: ["Perfect fit!", 'جفتِ جفت شد!'], yes2: ["Tight and strong. Good work.", 'سفت و محکم. دمت گرم.'],
  no1: ["Careful, you broke a screw!", 'یواش، پیچش رو هرز کردی!'], no2: ["That part doesn't fit here.", 'این قطعه به این‌جا نمی‌خوره.'],
  good: ["You could work in my shop!", 'تو می‌تونی شاگردِ خودم بشی!'], bad: ["Don't worry. Even my hammer makes mistakes.", 'نگران نباش. چکشِ من هم اشتباه می‌زنه.'] } },
{ id: 'fel', shop: 'فعل‌فروشی', name: 'خانم بدوبدو', voice: 'af_bella', pitch: 1.05, say: {
  hi: ["Go, went, gone! No standing still in my shop.", 'بدو، دوید، دویده! تو مغازه‌ی من وایسادن نداریم.'],
  yes1: ["That's your size!", 'اندازه‌ی پاته!'], yes2: ["Run with it!", 'بپوش و بدو!'],
  no1: ["Ouch, wrong foot.", 'آخ، لنگه‌به‌لنگه پوشیدی.'], no2: ["Too tight. Try another pair.", 'تنگه. یه جفتِ دیگه امتحان کن.'],
  good: ["You're faster than my shoes!", 'تو از کفش‌های من هم تندتری!'], bad: ["Slow down. We'll run again tomorrow.", 'یواش‌تر. فردا دوباره می‌دویم.'] } },
{ id: 'emla', shop: 'املافروشی', name: 'خانم املایی', voice: 'af_sarah', pitch: 1.03, say: {
  hi: ["Good morning, class. Pencils ready?", 'صبح بخیر بچه‌ها. مدادها آماده‌ست؟'],
  yes1: ["A gold star for you!", 'یه ستاره‌ی طلایی گرفتی!'], yes2: ["Not one letter wrong.", 'یه حرفش هم اشتباه نبود.'],
  no1: ["Oh, my poor red pen!", 'طفلکی خودکارِ قرمزم!'], no2: ["Look closer. One letter is lying.", 'دقیق‌تر ببین. یکی از حرف‌ها داره دروغ می‌گه.'],
  good: ["Twenty out of twenty! Tell your mother.", 'بیستِ بیست! برو به مامانت بگو.'], bad: ["Write it ten times. I'm joking. Five.", 'ده بار بنویس. شوخی کردم. پنج بار.'] } },
{ id: 'jomle', shop: 'جمله‌فروشی', name: 'آقای فرشچی', voice: 'am_fenrir', pitch: .93, say: {
  hi: ["Every sentence is a carpet. Let's weave one.", 'هر جمله یه فرشه. بیا یکی ببافیم.'],
  yes1: ["What a weave! Look at those knots.", 'چه بافتی! گره‌هاش رو ببین.'], yes2: ["This one is worth a palace.", 'این یکی به یه قصر می‌ارزه.'],
  no1: ["The pattern is upside down, my friend.", 'نقشه‌ش برعکس شد، رفیق.'], no2: ["One knot is in the wrong place.", 'یه گره‌ش جابه‌جاست.'],
  good: ["I'll hang your carpet on my best wall.", 'فرشت رو می‌زنم به بهترین دیوارم.'], bad: ["A good carpet takes years. Come again.", 'فرشِ خوب سال‌ها کار می‌بره. باز هم بیا.'] } },
{ id: 'estelah', shop: 'اصطلاح‌فروشی', name: 'میرزا کنایه', voice: 'bm_george', say: {
  hi: ["Old sayings, older than my hat!", 'حرف‌های قدیمی، از کلاهم هم قدیمی‌تر!'],
  yes1: ["You hit the nail on the head!", 'زدی تو خال!'], yes2: ["That was easy as pie for you.", 'برات مثل آب خوردن بود.'],
  no1: ["You're barking up the wrong tree.", 'سوراخِ دعا رو گم کردی.'], no2: ["Close, but no cigar.", 'نزدیک بود، ولی نشد.'],
  good: ["You speak like my grandfather!", 'مثل پدربزرگم حرف می‌زنی!'], bad: ["Rome wasn't built in a day.", 'رم رو هم یه‌شبه نساختن.'] } },
{ id: 'harf', shop: 'حرف‌اضافه‌فروشی', name: 'خاله‌ریزه', voice: 'bf_emma', pitch: 1.05, say: {
  hi: ["In, on, at. Small things, big trouble!", 'چیزهای ریز، دردسرهای درشت!'],
  yes1: ["Right on the button!", 'صاف نشست سرِ جاش!'], yes2: ["Lovely! It matches perfectly.", 'به‌به! قشنگ سِت شد.'],
  no1: ["That button is from another shirt.", 'این دکمه مالِ یه پیرهنِ دیگه‌ست.'], no2: ["Oops, you dropped it.", 'اوه، از دستت افتاد.'],
  good: ["Such sharp eyes! Do you want a job?", 'چه چشمِ تیزی! کار نمی‌خوای؟'], bad: ["These little words fool everyone.", 'این کلمه‌های ریز همه رو گول می‌زنن.'] } },
{ id: 'talaffoz', shop: 'تلفظ‌فروشی', name: 'دی‌جی حنجره', voice: 'am_puck', pitch: 1.05, say: {
  hi: ["Check, check! One, two! Turn it up!", 'امتحان می‌کنیم! یک، دو! صداش رو زیاد کن!'],
  yes1: ["That was music!", 'این خودش آهنگ بود!'], yes2: ["Crystal clear!", 'صاف و زلال!'],
  no1: ["Too much noise on the line.", 'خط خیلی خش‌خش داشت.'], no2: ["Listen one more time, superstar.", 'یه بارِ دیگه گوش کن، ستاره.'],
  good: ["You're coming on tour with me!", 'با خودم می‌برمت کنسرت!'], bad: ["Even my cat sings off key.", 'گربه‌م هم خارج می‌خونه.'] } },
{ id: 'kolah', shop: 'کلاه‌فروشی', name: 'آقای کلاه‌دوز', voice: 'bm_lewis', pitch: .94, say: {
  hi: ["A head without a hat is a house without a roof!", 'سرِ بی‌کلاه، خونه‌ی بی‌سقفه!'],
  yes1: ["It was made for you!", 'انگار برای خودت دوختنش!'], no1: ["No credit, my friend. Not even for you.", 'نسیه نمی‌دیم رفیق. حتی شما!'],
  bye: ["Hold on to your hat!", 'کلاهت رو سفت بچسب!'] } },
{ id: 'pej', shop: 'پاتوق پیج', name: 'ادمین', voice: 'am_liam', pitch: 1.03, say: {
  hi: ["Hey! Welcome to our page. Your daily gift is ready.", 'سلام! به پیجمون خوش اومدی. هدیه‌ی امروزت آماده‌ست.'], hi2: ["Back again? I like you already!", 'باز اومدی؟ خوشم اومد ازت!'],
  gift: ["There you go! Come back tomorrow for more.", 'بفرما! فردا هم بیا، بازم دارم.'], fol: ["Follow us, and learn a new word every day.", 'فالومون کن و هر روز یه لغت تازه یاد بگیر.'],
  thx: ["You're one of us now. Here's a little thank you!", 'دیگه از خودمونی. این هم یه تشکرِ کوچیک!'], photo: ["Say cheese! This one is for your story.", 'بگو سیب! این یکی برای استوریته.'],
  no1: ["Sorry, I don't take likes. Only coins.", 'شرمنده، لایک قبول نمی‌کنم. فقط سکه.'], bye: ["See you on the page!", 'تو پیج می‌بینمت!'] } },
{ id: 'jooje', shop: 'جوجه‌فروشی', name: 'ننه جوجه', voice: 'bf_alice', pitch: .95, say: {
  hi: ["Pick one! They're small, but they eat a lot.", 'یکی رو بردار! کوچیکن، ولی خیلی می‌خورن.'], yes1: ["Be good to your new friend.", 'هوای رفیقِ تازه‌ت رو داشته باش.'],
  no1: ["Don't count your chickens before you have the coins!", 'تا سکه نداری، جوجه نشمار!'], bye: ["Quiet, children! Say goodbye.", 'ساکت بچه‌ها! خداحافظی کنین.'] } },
{ id: 'charkh', shop: 'چرخ‌فروشی', name: 'اوستا پنچری', voice: 'am_eric', pitch: .94, say: {
  hi: ["Walking is for people with no coins.", 'پیاده‌روی مالِ آدم‌های بی‌سکه‌ست.'], yes1: ["Drive safely. The brakes work, most of the time.", 'با احتیاط برون. ترمزش بیشترِ وقت‌ها می‌گیره.'],
  no1: ["With that money? I can sell you the bell.", 'با این پول؟ فقط زنگش رو می‌تونم بدم.'], bye: ["No refunds! Beep beep!", 'پس نمی‌گیریم! بوق بوق!'] } },
];

// فروشنده‌ها و میزبان‌های محله‌های تازه: هر کدام درباره‌ی کار خودش لغت می‌پرسد. لغت‌ها همه در بانک پس‌گردنی هستند و صدای تلفظ دارند.
window.MIZBAN = [
  { id: 'ghahve', name: 'آقا فنجون', job: 'لغت‌های قهوه و صبحونه', v: 'r1', words: 'coffee milk sugar cup hot cold drink breakfast bean morning awake sleepy friend chat table bill waiter cream bread butter jam egg honey glass spoon' },
  { id: 'saat', name: 'خانوم تیک‌تاک', job: 'لغت‌های ساعت و زمان', v: 'r2', words: 'clock watch time hour minute second early late morning noon evening midnight today tomorrow yesterday week month year calendar wait hurry always never often soon' },
  { id: 'adviye', name: 'عمو زعفرون', job: 'لغت‌های ادویه و آشپزی', v: 'r5', words: 'salt pepper sugar rice meat chicken onion garlic saffron cinnamon mint herb taste honey oil recipe sour sweet bitter spicy hungry cook boil fry bake' },
  { id: 'mes', name: 'اوستا چکش', job: 'لغت‌های ظرف و آشپزخونه', v: 'r3', words: 'pot pan bowl spoon fork knife plate cup kettle bottle glass kitchen metal copper gold silver iron tray oven dish wash clean heavy shine hammer' },
  { id: 'parche', name: 'خانوم قواره', job: 'لغت‌های لباس و پارچه', v: 'r4', words: 'cloth shirt dress skirt coat jacket scarf hat button needle thread cotton wool silk leather pocket sleeve belt sew wear pattern size tight loose' },
  { id: 'cheragh', name: 'آقا نورانی', job: 'لغت‌های نور و تاریکی', v: 'r1', words: 'lamp light candle dark bright switch shadow fire flame torch star moon night glow shine window sun sky sleep dream' },
  { id: 'sofal', name: 'اوستا کوزه', job: 'لغت‌های هنر و شکل‌ها', v: 'r5', words: 'clay cup vase bowl art artist paint brush shape round broken fragile museum pattern hand circle square design draw blue beautiful' },
  { id: 'khoshk', name: 'حاجی بادوم', job: 'لغت‌های آجیل و خرید', v: 'r3', words: 'nut almond walnut pistachio raisin fig seed snack salty bag weight price cheap expensive customer sell buy pay money' },
  { id: 'atr', name: 'یاسمن', job: 'لغت‌های گل و بو', v: 'r0', words: 'perfume smell flower rose garden soap fresh bottle gift beautiful nose skin breathe air spring summer leaf mint lemon' },
  { id: 'gelim', name: 'عمه گلیم', job: 'لغت‌های خونه و وسیله‌هاش', v: 'r2', words: 'carpet rug wool floor room wall pattern sofa chair table pillow curtain blanket bed furniture corner soft knot weave door window' },
  { id: 'asbab', name: 'عمو فرفره', job: 'لغت‌های بازی و اسباب‌بازی', v: 'r1', words: 'toy doll ball game puzzle kite balloon bear child play fun train drum dice box gift laugh win lose' },
  { id: 'belit', name: 'آقا بلیتی', job: 'لغت‌های فیلم و سینما', v: 'r3', words: 'ticket actor actress story scene camera hero funny scary sad screen seat dark music dance song voice fear love war' },
  { id: 'ghayegh', name: 'ننه مرغابی', job: 'لغت‌های آب و رودخونه', v: 'r2', words: 'boat river water swim swan duck fish bridge wave float wet deep rain cloud sunset sink cross stream lake' },
  { id: 'falak', name: 'آقا بالابالا', job: 'لغت‌های بالا و پایین و حس‌ها', v: 'r5', words: 'wheel high sky view scared brave turn slow fast ticket queue seat bottom dizzy cloud bird city far fall climb' },
  { id: 'pashmak', name: 'خانوم نبات', job: 'لغت‌های خوراکی و خنده', v: 'r4', words: 'sweet sugar candy pink stick sticky ice cream child cry smile laugh hungry dentist mouth tooth happy' },
  { id: 'balal', name: 'آقا ذغالی', job: 'لغت‌های مزرعه و سبزی', v: 'r3', words: 'corn salt butter fire hot burn smoke summer farm farmer yellow hungry eat vegetable potato tomato carrot cucumber' },
  { id: 'bastani', name: 'آقا یخی', job: 'لغت‌های تابستون و ساحل', v: 'r1', words: 'ice cold melt summer cream strawberry lemon taste spoon sweet beach sun hot sunburn shade sand sea wave shell' },
];

// رهگذرها: صداها و اسم‌ها (دو نفر با هر صدا). حرف‌هایشان همان OMUMI است
window.ROVLAR = [['r0', 'af_kore'], ['r1', 'am_puck'], ['r2', 'af_aoede'], ['r3', 'am_michael'], ['r4', 'af_nova'], ['r5', 'bm_daniel']];
window.ROVNAM = ['نازی', 'کامبیز', 'شیرین', 'فرهاد', 'لیلا', 'بهمن', 'سیما', 'کیوان', 'مهری', 'آرش', 'پری', 'جمشید'];

// جمله‌هایی که همه با صدای خودشان می‌گویند
window.OMUMI = {
  word: ["Let's play with words! You see it in Persian, you say it in English.", 'بیا کلمه‌بازی! فارسی‌ش رو می‌بینی، انگلیسی‌ش رو می‌گی.'],
  ask1: ["How do you say this in English?", 'این به انگلیسی چی می‌شه؟'],
  ask2: ["What's the English word for this?", 'کلمه‌ی انگلیسیِ این چیه؟'],
  ask3: ["And this one?", 'این یکی چی؟'],
  yes1: ["That's right!", 'درسته!'],
  yes2: ["Perfect!", 'عالی!'],
  yes3: ["Yes! Well done.", 'آره! آفرین.'],
  no: ["Not quite. Listen, and say it after me.", 'نه دقیقاً. گوش کن و بعد از من بگو.'],
  near: ["Almost! One more time.", 'نزدیک بود! یه بارِ دیگه.'],
  huh1: ["Sorry, could you say that again?", 'ببخشید، می‌شه دوباره بگی؟'],
  huh2: ["Hmm, the street is noisy. Once more, please?", 'هوم، خیابون شلوغه. یه بارِ دیگه، لطفاً؟'],
  hey: ["Excuse me! Can you help me with a word?", 'ببخشید! می‌شه تو یه کلمه کمکم کنی؟'],
  thx: ["Thank you! See you around.", 'ممنون! می‌بینمت.'],
  pej1: ["You're good at this! I learn a new word on our page every day.", 'کارت خیلی درسته! من هر روز یه لغت تازه از پیجمون یاد می‌گیرم.'],
  pej2: ["Nice one! Are you following our page yet?", 'دمت گرم! پیجمون رو فالو کردی؟'],
  done: ["Great job! Come back for more words any time.", 'کارت عالی بود! هر وقت خواستی برای کلمه‌های بیشتر برگرد.'],
};

// کارت‌های حرف برای وقتی که با یک آدم واقعی حرف می‌زنی
window.KART = [
  ["What did you eat today?", 'امروز چی خوردی؟'], ["What time do you wake up?", 'ساعت چند بیدار می‌شی؟'], ["Do you like tea or coffee?", 'چای دوست داری یا قهوه؟'],
  ["What is your favourite Persian food?", 'غذای ایرانیِ مورد علاقه‌ت چیه؟'], ["What do you do on weekends?", 'آخر هفته‌ها چی‌کار می‌کنی؟'], ["What food can you cook?", 'چه غذایی بلدی بپزی؟'],
  ["Tell me about your best friend.", 'از بهترین دوستت برام بگو.'], ["What movie did you watch last?", 'آخرین فیلمی که دیدی چی بود؟'], ["Do you like the sea or the mountains?", 'دریا رو دوست داری یا کوه؟'],
  ["Why are you learning English?", 'چرا انگلیسی یاد می‌گیری؟'], ["What was the best day of your life?", 'بهترین روز زندگیت کدوم بود؟'], ["If you had three wishes, what would they be?", 'اگه سه تا آرزو داشتی چی می‌خواستی؟'],
  ["What superpower would you like to have?", 'دوست داشتی چه قدرت ماورایی داشته باشی؟'], ["What makes you laugh?", 'چی می‌خندونتت؟'], ["Would you rather live in the past or in the future?", 'ترجیح می‌دی تو گذشته زندگی کنی یا آینده؟'],
  ["What is something you are really good at?", 'تو چه کاری واقعاً خوبی؟'], ["Describe your room to me.", 'اتاقت رو برام توصیف کن.'], ["What is the strangest food you have ever eaten?", 'عجیب‌ترین غذایی که خوردی چی بوده؟'],
  ["What would you do with a million dollars?", 'با یه میلیون دلار چی‌کار می‌کردی؟'], ["Tell me a funny story from school.", 'یه خاطره‌ی خنده‌دار از مدرسه بگو.'],
];
window.AHALI = window.AHALI.filter(a => !['niloofar', 'poolad', 'sarban'].includes(a.id)); // هنوز صدایشان آماده نیست
