// اهالی شهر پرحرف. هر نفر: چهار سؤال، برای هر سؤال سه جواب از آسان به سخت، و یک سؤال آزاد آخرش.
// جواب: [انگلیسی، فارسی، واکنش ربات، فارسی واکنش]. متن انگلیسی ربات‌ها عوض شود، صدایش هم باید دوباره ساخته شود (README را ببین).
window.AHALI = [
{ id: 'mia', name: 'Mia', job: 'کافه‌چی', sign: 'THE BIG CUP', voice: 'af_bella',
  talk: [
    ["Hi! Welcome to the Big Cup. What can I get you?", 'سلام! به فنجون بزرگ خوش اومدی. چی برات بیارم؟', [
      ["A coffee, please.", 'یه قهوه، لطفاً.', "One coffee, coming right up!", 'یه قهوه، الان میاد!'],
      ["Can I have a tea with lemon?", 'می‌شه یه چای با لیمو بدی؟', "Lemon tea! Good for cold, cloudy mornings.", 'چای لیمو! برای صبح‌های سرد و ابری عالیه.'],
      ["I'll have whatever you recommend, as long as it's warm.", 'هر چی تو پیشنهاد بدی می‌خورم، فقط گرم باشه.', "Brave! Then you're getting my cinnamon cocoa.", 'چه شجاع! پس کاکائوی دارچینی خودم رو برات میارم.']]],
    ["How sweet do you like it?", 'چقدر شیرین دوست داری؟', [
      ["No sugar, thanks.", 'شکر نه، ممنون.', "Nice and simple. I like that.", 'ساده و خوب. خوشم اومد.'],
      ["Just a little, please.", 'فقط یه کم، لطفاً.', "A tiny spoon for you, then.", 'پس یه قاشق خیلی کوچولو.'],
      ["The sweeter, the better. I had a rough day.", 'هر چی شیرین‌تر بهتر. روز سختی داشتم.', "Oh no! Three sugars and a cookie, on the house.", 'ای وای! سه تا شکر و یه کلوچه، مهمون ما.']]],
    ["Is it for here or to go?", 'همین‌جا می‌خوری یا می‌بری؟', [
      ["For here.", 'همین‌جا.', "Great, sit by the window. You can see the turtle's head!", 'عالیه، کنار پنجره بشین. سر لاک‌پشت رو می‌بینی!'],
      ["To go, please. I'm in a hurry.", 'می‌برم. عجله دارم.', "No problem. Careful, the cup is hot.", 'مشکلی نیست. مراقب باش، لیوان داغه.'],
      ["I was hoping to sit outside, if there's a free table.", 'امیدوار بودم بیرون بشینم، اگه میز خالی باشه.', "There is! Just hold your cup when the turtle sneezes.", 'هست! فقط وقتی لاک‌پشت عطسه می‌کنه لیوانت رو بگیر.']]],
    ["That's four coins. How would you like to pay?", 'می‌شه چهار سکه. چطوری پرداخت می‌کنی؟', [
      ["Cash.", 'نقد.', "Thank you. Here's your change.", 'ممنون. این هم بقیه‌ی پولت.'],
      ["Can I pay by card?", 'می‌شه با کارت بدم؟', "Of course. Just tap it here.", 'البته. بزنش همین‌جا.'],
      ["I think I left my wallet at home. Could I pay you tomorrow?", 'فکر کنم کیف پولم رو خونه جا گذاشتم. می‌شه فردا بدم؟', "Ha! Everyone says that. Fine, but you owe me a story.", 'ها! همه همین رو می‌گن. باشه، ولی یه داستان بهم بدهکاری.']]]],
  free: ["So tell me, what do you usually drink in the morning?", 'خب بگو ببینم، صبح‌ها معمولاً چی می‌خوری؟', [
    ['coffee espresso latte', "Coffee people are my favorite people.", 'قهوه‌خورها رو از همه بیشتر دوست دارم.'],
    ['tea', "Tea in the morning? You and my grandma would be best friends.", 'صبح چای؟ تو و مامان‌بزرگم رفیق جون‌جونی می‌شدید.'],
    ['milk juice water', "Healthy choice! I should try that.", 'انتخاب سالمیه! من هم باید امتحانش کنم.']],
    ["Interesting! I'll put it on the menu.", 'جالبه! می‌ذارمش تو منو.']],
  again: ["You're back! A chat, or some words today?", 'برگشتی! امروز گپ بزنیم یا لغت‌بازی کنیم؟'],
  bye: ["Enjoy your drink, and come back soon!", 'نوش جان، زود برگرد!'] },

{ id: 'bruno', name: 'Bruno', job: 'نونوا', sign: 'DONUT WORRY', voice: 'am_fenrir',
  talk: [
    ["Good morning! Everything is fresh. What would you like?", 'صبح بخیر! همه‌چی تازه‌ست. چی می‌خوای؟', [
      ["Two donuts, please.", 'دو تا دونات، لطفاً.', "Two donuts! One for you, one for your other hand.", 'دو تا دونات! یکی برای خودت، یکی برای اون یکی دستت.'],
      ["What is the best thing here?", 'بهترین چیز این‌جا چیه؟', "The chocolate bread. People cross the clouds for it.", 'نون شکلاتی. مردم به خاطرش از روی ابرها رد می‌شن.'],
      ["Everything smells so good that I can't make up my mind.", 'همه‌چی این‌قدر بوی خوب می‌ده که نمی‌تونم تصمیم بگیرم.', "Take your time. Smelling is free.", 'عجله نکن. بو کردن مجانیه.']]],
    ["Are you allergic to anything? Nuts, milk, eggs?", 'به چیزی حساسیت داری؟ آجیل، شیر، تخم‌مرغ؟', [
      ["No, nothing.", 'نه، هیچی.', "Lucky you! You can eat the whole shop.", 'خوش به حالت! می‌تونی کل مغازه رو بخوری.'],
      ["Yes, I can't eat nuts.", 'آره، آجیل نمی‌تونم بخورم.', "Good that you told me. I'll use a clean knife.", 'خوب شد گفتی. از یه چاقوی تمیز استفاده می‌کنم.'],
      ["Not that I know of, but dairy doesn't agree with me.", 'تا جایی که می‌دونم نه، ولی لبنیات بهم نمی‌سازه.', "No milk, then. I have a lovely bread for you.", 'پس شیر نه. یه نون خوشمزه برات دارم.']]],
    ["Do you bake at home?", 'تو خونه چیزی می‌پزی؟', [
      ["No, never.", 'نه، هیچ‌وقت.', "Never? We have to change that!", 'هیچ‌وقت؟ باید یه فکری براش بکنیم!'],
      ["Sometimes I make cakes.", 'گاهی کیک درست می‌کنم.', "Cakes! I knew you were one of us.", 'کیک! می‌دونستم از خودمونی.'],
      ["I tried once, and the fire department had to come.", 'یه بار امتحان کردم، آتش‌نشانی مجبور شد بیاد.', "Every great baker starts with a small fire.", 'همه‌ی نونواهای بزرگ با یه آتیش کوچیک شروع کردن.']]],
    ["I need a new name for this cake. Any ideas?", 'یه اسم تازه برای این کیک می‌خوام. نظری داری؟', [
      ["Sweet Cloud.", 'ابر شیرین.', "Sweet Cloud. Yes! It's perfect.", 'ابر شیرین. آره! عالیه.'],
      ["How about Happy Turtle?", 'لاک‌پشت خوشحال چطوره؟', "The turtle will love it!", 'لاک‌پشت عاشقش می‌شه!'],
      ["Call it One More Bite, because nobody can stop.", 'بذار «یه لقمه‌ی دیگه»، چون هیچ‌کس نمی‌تونه نخوره.', "Genius! I'm writing it on the board right now.", 'نابغه‌ای! همین الان رو تابلو می‌نویسمش.']]]],
  free: ["What food from your country should I learn to make?", 'کدوم غذای کشورت رو یاد بگیرم درست کنم؟', [
    ['kebab kabob kebabs cabob', "Kebab? In a bakery? You know what, I'll try it!", 'کباب؟ تو نونوایی؟ می‌دونی چیه، امتحانش می‌کنم!'],
    ['rice', "Rice! I always burn the bottom. Wait, that's the best part?", 'برنج! من همیشه ته‌ش رو می‌سوزونم. صبر کن، بهترین جاش همونه؟'],
    ['bread', "Bread baked on hot stones? Teach me, please!", 'نونی که روی سنگ داغ می‌پزه؟ تو رو خدا یادم بده!'],
    ['stew soup herbs beans', "A stew with herbs! I can almost smell it.", 'خورش با سبزی! انگار بوش رو حس می‌کنم.']],
    ["I've never tried that. Write down the recipe for me!", 'تا حالا نخوردم. دستورش رو برام بنویس!']],
  again: ["My favorite customer! Talk, or words?", 'مشتری محبوبم! حرف بزنیم یا لغت؟'],
  bye: ["Take this one for the road. Bye!", 'این یکی هم برای تو راهت. خداحافظ!'] },

{ id: 'rosa', name: 'Rosa', job: 'میوه‌فروش', sign: 'FRESH FRUIT', voice: 'af_nova',
  talk: [
    ["Hello, hello! Look at these colors. What do you need today?", 'سلام، سلام! این رنگ‌ها رو ببین. امروز چی لازم داری؟', [
      ["Some apples.", 'چند تا سیب.', "Red or green? I'll give you both.", 'قرمز یا سبز؟ از هر دو بهت می‌دم.'],
      ["I'd like a kilo of oranges.", 'یه کیلو پرتقال می‌خوام.', "Good eye! They came this morning.", 'خوب چیزی دیدی! همین امروز صبح رسیدن.'],
      ["I'm looking for something sweet that isn't too expensive.", 'دنبال یه چیز شیرینم که خیلی گرون نباشه.', "Then take the cherries. Small price, big smile.", 'پس گیلاس ببر. قیمت کوچیک، لبخند بزرگ.']]],
    ["Do you want to taste one first?", 'می‌خوای اول یکی‌ش رو بچشی؟', [
      ["Yes, please!", 'آره، لطفاً!', "Here. Careful, it's juicy.", 'بیا. مراقب باش، آبداره.'],
      ["No, thank you. I trust you.", 'نه، ممنون. بهت اعتماد دارم.', "That's the nicest thing I've heard today.", 'این قشنگ‌ترین چیزی بود که امروز شنیدم.'],
      ["Only if you try it with me.", 'فقط اگه تو هم باهام امتحان کنی.', "Deal! Three, two, one, mmm!", 'قبوله! سه، دو، یک، به‌به!']]],
    ["How many people are you shopping for?", 'برای چند نفر خرید می‌کنی؟', [
      ["Just me.", 'فقط خودم.', "A small bag, then.", 'پس یه کیسه‌ی کوچیک.'],
      ["My family. We are four.", 'خونواده‌م. چهار نفریم.', "Four people? Take the big melon.", 'چهار نفر؟ اون خربزه بزرگه رو ببر.'],
      ["I'm having friends over tonight, so probably a dozen.", 'امشب مهمون دارم، پس احتمالاً ده دوازده نفر.', "A party! And nobody invited me?", 'مهمونی! و هیچ‌کس من رو دعوت نکرد؟']]],
    ["That will be ten coins.", 'می‌شه ده سکه.', [
      ["Okay, here you are.", 'باشه، بفرما.', "Thank you, my friend.", 'ممنون، رفیق.'],
      ["That's too expensive!", 'خیلی گرونه!', "Too expensive? Okay, okay. Eight.", 'گرونه؟ باشه، باشه. هشت تا.'],
      ["Could you give me a discount if I buy two bags?", 'اگه دو تا کیسه بخرم تخفیف می‌دی؟', "You are good at this! Two bags for fifteen.", 'کارت خوبه‌ها! دو تا کیسه، پونزده تا.']]]],
  free: ["What's your favorite fruit, and why?", 'میوه‌ی مورد علاقه‌ت چیه، و چرا؟', [
    ['watermelon melon', "Watermelon on a hot night. Nothing beats it.", 'هندونه تو یه شب گرم. هیچی به پاش نمی‌رسه.'],
    ['pomegranate pomegranates', "Pomegranate! It's like a box of little jewels.", 'انار! مثل یه جعبه جواهر ریزه.'],
    ['apple apples orange oranges banana bananas', "A classic. It never goes out of style.", 'کلاسیکه. هیچ‌وقت از مد نمی‌افته.'],
    ['cherry cherries grape grapes strawberry strawberries peach peaches', "Sweet and juicy. You have good taste!", 'شیرین و آبدار. خوش‌سلیقه‌ای!']],
    ["Good choice! I'll keep the best ones for you.", 'انتخاب خوبیه! بهترین‌هاش رو برات نگه می‌دارم.']],
  again: ["Hello again! Are you here for a chat, or for some words?", 'باز هم سلام! برای گپ اومدی یا برای لغت؟'],
  bye: ["See you soon! Bring your friends next time.", 'زود می‌بینمت! دفعه‌ی بعد دوستات رو هم بیار.'] },

{ id: 'page', name: 'Mr. Page', job: 'کتاب‌فروش', sign: 'BOOKS', voice: 'bm_george',
  talk: [
    ["Hello there. Are you looking for a book?", 'سلام. دنبال کتابی؟', [
      ["Yes, a funny one.", 'آره، یه کتاب خنده‌دار.', "Funny books are upstairs. You will hear the laughing.", 'کتاب‌های خنده‌دار طبقه‌ی بالان. صدای خنده رو می‌شنوی.'],
      ["I need a book for learning English.", 'یه کتاب برای یاد گرفتن انگلیسی می‌خوام.', "Then read one page every day. Just one.", 'پس هر روز یه صفحه بخون. فقط یکی.'],
      ["I'd like a story I can't put down until the very end.", 'داستانی می‌خوام که تا آخرش نتونم زمین بذارمش.', "Ah, a page turner. Be careful, you won't sleep tonight.", 'آها، از اون‌ها که ول نمی‌کنی. مراقب باش، امشب نمی‌خوابی.']]],
    ["What did you read last?", 'آخرین چیزی که خوندی چی بود؟', [
      ["I don't read much.", 'زیاد کتاب نمی‌خونم.', "Then we start with a thin one.", 'پس با یه نازکش شروع می‌کنیم.'],
      ["I read a book about history.", 'یه کتاب درباره‌ی تاریخ خوندم.', "History! It's gossip, but very old.", 'تاریخ! همون غیبته، فقط خیلی قدیمی.'],
      ["To be honest, the last thing I read was a menu.", 'راستش آخرین چیزی که خوندم منوی غذا بود.', "Ha! A short story with a happy ending.", 'ها! یه داستان کوتاه با پایان خوش.']]],
    ["Do you like paper books, or reading on your phone?", 'کتاب کاغذی دوست داری یا خوندن با گوشی؟', [
      ["Paper books.", 'کتاب کاغذی.', "Me too. You can't smell a phone.", 'من هم همین‌طور. گوشی رو که نمی‌شه بو کرد.'],
      ["My phone, because it's light.", 'گوشیم، چون سبکه.', "Fair enough. But please don't tell the books.", 'قبول. ولی به کتاب‌ها نگو.'],
      ["Either is fine, as long as I can read in bed.", 'فرقی نداره، فقط بتونم تو تخت بخونم.', "The best place to read, no doubt.", 'بی‌شک بهترین جا برای خوندنه.']]],
    ["How do you learn new words?", 'کلمه‌های جدید رو چطوری یاد می‌گیری؟', [
      ["I play games.", 'بازی می‌کنم.', "Then you are in the right city!", 'پس درست اومدی به این شهر!'],
      ["I write them down in a notebook.", 'تو یه دفتر می‌نویسمشون.', "Good. Your hand remembers what your head forgets.", 'خوبه. دستت چیزی رو یادش می‌مونه که سرت فراموش می‌کنه.'],
      ["I watch movies and pause whenever I hear something new.", 'فیلم می‌بینم و هر وقت چیز جدیدی می‌شنوم نگه‌ش می‌دارم.', "Clever! So one movie takes you three days.", 'زرنگی! پس یه فیلم سه روز طول می‌کشه.']]]],
  free: ["Tell me about a book or a movie you love.", 'از کتاب یا فیلمی که دوست داری برام بگو.', [
    ['love romance romantic', "A love story! I always cry at the end.", 'داستان عاشقانه! من همیشه آخرش گریه می‌کنم.'],
    ['funny comedy laugh', "Laughing is the best way to learn.", 'خندیدن بهترین راه یاد گرفتنه.'],
    ['scary horror ghost', "Scary! I keep those ones locked in a box.", 'ترسناک! اون‌ها رو تو یه صندوق قفل‌شده نگه می‌دارم.'],
    ['action war fight hero', "Lots of noise and running. I need tea after those.", 'کلی سروصدا و بدوبدو. بعدش چای لازم دارم.']],
    ["That sounds wonderful. I'll order a copy.", 'عالی به نظر میاد. یه نسخه سفارش می‌دم.']],
  again: ["Ah, welcome back. Shall we talk, or shall I test your words?", 'آه، خوش برگشتی. حرف بزنیم یا لغت‌هات رو امتحان کنم؟'],
  bye: ["Come back when you finish the last page.", 'صفحه‌ی آخر رو که تموم کردی برگرد.'] },

{ id: 'olive', name: 'Olive', job: 'مسئول هتل', sign: 'SLEEPY KEY HOTEL', voice: 'bf_emma',
  talk: [
    ["Good evening, and welcome to the Sleepy Key. Do you have a reservation?", 'عصر بخیر، به هتل کلید خواب‌آلود خوش اومدی. جا رزرو کردی؟', [
      ["No, I don't.", 'نه، نکردم.', "No problem. We have one room left.", 'مشکلی نیست. یه اتاق خالی داریم.'],
      ["Yes, it's under my name.", 'بله، به اسم خودمه.', "Let me check. Yes! I found you.", 'بذار نگاه کنم. آره! پیدات کردم.'],
      ["I booked online, but I never got a confirmation email.", 'اینترنتی رزرو کردم، ولی ایمیل تأییدش هیچ‌وقت نیومد.', "That happens up here. Clouds eat emails.", 'این بالا پیش میاد. ابرها ایمیل‌ها رو می‌خورن.']]],
    ["How many nights are you staying?", 'چند شب می‌مونی؟', [
      ["One night.", 'یه شب.', "Short and sweet.", 'کوتاه و شیرین.'],
      ["Three nights, please.", 'سه شب، لطفاً.', "Three nights. You'll love the breakfast.", 'سه شب. عاشق صبحونه‌ش می‌شی.'],
      ["I haven't decided yet. Is it possible to extend my stay?", 'هنوز تصمیم نگرفتم. می‌شه بعداً بیشترش کنم؟', "Of course. The turtle isn't going anywhere fast.", 'البته. لاک‌پشت که با عجله جایی نمی‌ره.']]],
    ["Would you like a room with a view?", 'اتاق با چشم‌انداز می‌خوای؟', [
      ["Yes, please.", 'بله، لطفاً.', "Then you'll wake up above the clouds.", 'پس بالای ابرها از خواب بیدار می‌شی.'],
      ["Is it more expensive?", 'گرون‌تره؟', "Only two coins more. The sunrise is free.", 'فقط دو سکه بیشتر. طلوع آفتابش مجانیه.'],
      ["I'd rather have a quiet room, since I'm a light sleeper.", 'ترجیح می‌دم اتاقم ساکت باشه، چون خوابم سبکه.', "The back rooms are quiet. Well, the turtle snores a little.", 'اتاق‌های پشتی ساکتن. البته لاک‌پشت یه کم خروپف می‌کنه.']]],
    ["Here is your key. Anything else?", 'این هم کلیدت. چیز دیگه‌ای لازم داری؟', [
      ["What time is breakfast?", 'صبحونه ساعت چنده؟', "From seven to ten. Don't miss the pancakes.", 'هفت تا ده. پنکیک‌ها رو از دست نده.'],
      ["Is there wifi in the room?", 'اتاق وای‌فای داره؟', "Yes. The password is slow turtle, all one word.", 'بله. رمزش اسلوترتله، سرهم.'],
      ["Could someone wake me up at six? I have an early flight.", 'می‌شه یکی ساعت شیش بیدارم کنه؟ پروازم صبح زوده.', "At six? I'll send the rooster. He's very reliable.", 'شیش؟ خروس رو می‌فرستم. خیلی کارش درسته.']]]],
  free: ["Where did you go on your last trip?", 'آخرین سفرت کجا رفتی؟', [
    ['sea beach ocean north', "The sea! Did you swim, or just eat?", 'دریا! شنا کردی یا فقط خوردی؟'],
    ['mountain mountains hiking village forest', "Fresh air and tall trees. I need that too.", 'هوای تازه و درخت‌های بلند. من هم لازمش دارم.'],
    ['nowhere home', "Home is a nice place too. But stay here a while.", 'خونه هم جای خوبیه. ولی یه کم این‌جا بمون.'],
    ['turkey istanbul dubai italy paris london germany france', "Lucky you! I've only seen it from above.", 'خوش به حالت! من فقط از بالا دیدمش.']],
    ["That sounds lovely. Did you take many photos?", 'چه خوب. عکس زیاد گرفتی؟']],
  again: ["Lovely to see you again! Would you like a chat, or some words?", 'چه خوب که دوباره دیدمت! گپ می‌خوای یا لغت؟'],
  bye: ["Sleep well. Sweet dreams!", 'خوب بخوابی. خواب‌های شیرین ببینی!'] },

{ id: 'nora', name: 'Dr. Nora', job: 'دکتر', sign: 'DOCTOR', voice: 'af_sarah',
  talk: [
    ["Come in, sit down. What's the problem?", 'بیا تو، بشین. مشکل چیه؟', [
      ["My head hurts.", 'سرم درد می‌کنه.', "A headache. Did you drink enough water today?", 'سردرد. امروز به اندازه‌ی کافی آب خوردی؟'],
      ["I have a cold and a sore throat.", 'سرما خوردم و گلوم درد می‌کنه.', "Open your mouth, please. Yes, it's a little red.", 'دهنت رو باز کن. آره، یه کم قرمزه.'],
      ["I've been feeling dizzy ever since I got up this morning.", 'از وقتی صبح بیدار شدم سرم گیج می‌ره.', "Well, we are on a flying turtle. But let's check.", 'خب، روی یه لاک‌پشت پرنده‌ایم. ولی بذار معاینه‌ت کنم.']]],
    ["How long have you felt like this?", 'چند وقته این‌جوری هستی؟', [
      ["Two days.", 'دو روز.', "Two days. That's not too bad.", 'دو روز. خیلی هم بد نیست.'],
      ["Since last week.", 'از هفته‌ی پیش.', "A whole week? You should have come earlier.", 'یه هفته‌ی کامل؟ باید زودتر می‌اومدی.'],
      ["It comes and goes, but it's worse at night.", 'میاد و می‌ره، ولی شب‌ها بدتره.', "Too much phone before bed, maybe?", 'شاید قبل خواب زیادی گوشی دستته؟']]],
    ["Do you sleep well?", 'خوب می‌خوابی؟', [
      ["Yes, I do.", 'آره.', "Good, that makes my job easy.", 'خوبه، کارم رو راحت می‌کنه.'],
      ["Not really. I go to bed late.", 'نه زیاد. دیر می‌خوابم.', "Go to bed one hour earlier. Start tonight.", 'یه ساعت زودتر بخواب. از همین امشب.'],
      ["I would, if my neighbors weren't so noisy.", 'می‌خوابیدم، اگه همسایه‌هام این‌قدر سروصدا نداشتن.', "Noisy neighbors! I have no medicine for that.", 'همسایه‌ی پرسروصدا! برای اون دارویی ندارم.']]],
    ["You need rest. Can you stay in bed for two days?", 'باید استراحت کنی. می‌تونی دو روز تو تخت بمونی؟', [
      ["Yes, of course.", 'بله، حتماً.', "The perfect patient! I'm so happy.", 'بیمار نمونه! چقدر خوشحالم.'],
      ["I can't. I have work.", 'نمی‌تونم. کار دارم.', "Work can wait. Your body can't.", 'کار می‌تونه صبر کنه. بدنت نه.'],
      ["Only if you write a note for my boss.", 'فقط اگه یه یادداشت برای رئیسم بنویسی.', "Here you are. Doctor's orders, no meetings.", 'بفرما. دستور دکتره، جلسه بی‌جلسه.']]]],
  free: ["What do you do to stay healthy?", 'برای سالم موندن چی‌کار می‌کنی؟', [
    ['walk walking run running gym exercise sport sports swim swimming football yoga', "Excellent! Moving is the best medicine.", 'عالیه! تحرک بهترین داروئه.'],
    ['sleep', "Sleep! So simple, and everyone forgets it.", 'خواب! این‌قدر ساده، و همه یادشون می‌ره.'],
    ['fruit fruits vegetables vegetable water eat food salad', "Good food is half the job.", 'غذای خوب نصف کاره.'],
    ['nothing', "At least you're honest. Start with a short walk.", 'حداقل راستش رو گفتی. با یه پیاده‌روی کوتاه شروع کن.']],
    ["Good. Keep doing it, little by little.", 'خوبه. کم‌کم ادامه بده.']],
  again: ["Hello again! Are we talking, or exercising your words today?", 'باز هم سلام! امروز حرف می‌زنیم یا لغت‌هات رو ورزش می‌دیم؟'],
  bye: ["Get well soon!", 'زود خوب شی!'] },

{ id: 'kiko', name: 'Kiko', job: 'مجری رادیو', sign: 'TURTLE RADIO', voice: 'am_puck',
  talk: [
    ["We're live on Turtle Radio! How are you feeling today?", 'روی آنتن رادیو لاک‌پشت هستیم! امروز چطوری؟', [
      ["I'm great!", 'عالی‌ام!', "Did you hear that, city? Great!", 'شنیدی شهر؟ عالیه!'],
      ["A little nervous.", 'یه کم استرس دارم.', "Don't be! Only ten thousand people are listening.", 'نداشته باش! فقط ده هزار نفر دارن گوش می‌دن.'],
      ["I've never been on the radio, so this is a dream come true.", 'تا حالا تو رادیو نبودم، رؤیام داره به حقیقت می‌پیونده.', "Stop it, I'm going to cry on air!", 'نگو، الان رو آنتن گریه‌م می‌گیره!']]],
    ["What kind of music do you like?", 'چه جور موسیقی‌ای دوست داری؟', [
      ["Pop music.", 'پاپ.', "Pop! Let's dance in the studio.", 'پاپ! بزن تو استودیو برقصیم.'],
      ["I listen to old songs.", 'آهنگ‌های قدیمی گوش می‌دم.', "Old songs never get old.", 'آهنگ‌های قدیمی هیچ‌وقت قدیمی نمی‌شن.'],
      ["It depends on my mood. When I'm sad, I play something loud.", 'بستگی به حالم داره. وقتی ناراحتم یه چیز پرسروصدا می‌ذارم.', "Loud and sad. That's my whole playlist!", 'بلند و غمگین. کل لیست پخش من همینه!']]],
    ["Can you sing?", 'بلدی آواز بخونی؟', [
      ["No, sorry!", 'نه، ببخشید!', "That's what they all say.", 'همه همین رو می‌گن.'],
      ["Only in the shower.", 'فقط زیر دوش.', "The shower has the best microphone in the world.", 'دوش حموم بهترین میکروفون دنیاست.'],
      ["I can, but I wouldn't do that to your listeners.", 'بلدم، ولی این کار رو با شنونده‌هات نمی‌کنم.', "Very kind of you. Thank you from all of us.", 'خیلی لطف داری. از طرف همه ممنون.']]],
    ["Say something to the whole city!", 'یه چیزی به کل شهر بگو!', [
      ["Hello, everybody!", 'سلام به همگی!', "Hello! They are all waving at you.", 'سلام! همه دارن برات دست تکون می‌دن.'],
      ["Have a wonderful day!", 'روز فوق‌العاده‌ای داشته باشید!', "The turtle is smiling right now.", 'لاک‌پشت الان داره لبخند می‌زنه.'],
      ["Be kind to each other, and never skip breakfast.", 'با هم مهربون باشید، و هیچ‌وقت صبحونه رو جا نندازید.', "Somebody put that on a poster!", 'یکی این رو بزنه رو پوستر!']]]],
  free: ["What makes you happy? You have the microphone.", 'چی خوشحالت می‌کنه؟ میکروفون دست توئه.', [
    ['family mother father sister brother friend friends', "People you love. That's the best answer tonight.", 'کسایی که دوستشون داری. بهترین جواب امشب بود.'],
    ['music song songs dance dancing sing', "Music! You just made my day.", 'موسیقی! روزم رو ساختی.'],
    ['food eat eating pizza chocolate coffee', "Food! The truest love of all.", 'غذا! واقعی‌ترین عشق دنیا.'],
    ['football game games play playing', "Play more! Life is short, and the turtle is slow.", 'بیشتر بازی کن! زندگی کوتاهه، لاک‌پشت هم آروم.'],
    ['money', "Honest! I like it.", 'روراستی! خوشم اومد.']],
    ["Beautiful. Ladies and gentlemen, a big hand!", 'چه قشنگ. خانم‌ها و آقایون، یه دست مرتب!']],
  again: ["Look who's here! Talk show, or word show?", 'ببین کی این‌جاست! برنامه‌ی گفت‌وگو یا برنامه‌ی لغت؟'],
  bye: ["That was amazing. You're a star!", 'فوق‌العاده بود. ستاره‌ای!'] },

{ id: 'finn', name: 'Captain Finn', job: 'ناخدا', sign: 'CAPTAIN', voice: 'bm_lewis',
  talk: [
    ["Ahoy! Is this your first time on a flying turtle?", 'آهای! اولین باره سوار لاک‌پشت پرنده می‌شی؟', [
      ["Yes, it is.", 'آره.', "Then hold on tight, and don't look down.", 'پس محکم بگیر، پایین رو هم نگاه نکن.'],
      ["No, I've been here before.", 'نه، قبلاً هم این‌جا بودم.', "An old sailor! Welcome back.", 'یه ملوان کارکشته! خوش برگشتی.'],
      ["It is, and I'm slightly afraid of heights.", 'آره، و یه کم از ارتفاع می‌ترسم.', "Slightly? That's fine. So is the turtle.", 'یه کم؟ اشکالی نداره. لاک‌پشت هم می‌ترسه.']]],
    ["Where do you want to go next?", 'دیگه کجا بریم؟', [
      ["To the sea.", 'به سمت دریا.', "The sea it is! Three days, if nobody hurries her.", 'پیش به سوی دریا! سه روز، اگه کسی هولش نکنه.'],
      ["Let's go to the mountains.", 'بریم کوهستان.', "Mountains ahead! Bring a warm coat.", 'کوه‌ها در پیشن! یه پالتوی گرم بیار.'],
      ["Somewhere I've never been, the farther the better.", 'یه جایی که تا حالا نرفتم، هر چی دورتر بهتر.', "Now that's how a captain talks!", 'یه ناخدا این‌جوری حرف می‌زنه!']]],
    ["Can you read a map?", 'نقشه بلدی بخونی؟', [
      ["Yes, I can.", 'آره، بلدم.', "Good. Because I can't.", 'خوبه. چون من بلد نیستم.'],
      ["A little. Which way is north?", 'یه کم. شمال کدوم طرفه؟', "North is where her nose points. Usually.", 'شمال همون‌جاست که دماغش نشون می‌ده. معمولاً.'],
      ["I'd be lost without my phone, to be honest.", 'راستش بدون گوشیم گم می‌شم.', "Same here. But don't tell the crew.", 'من هم همین‌طور. ولی به خدمه نگو.']]],
    ["A storm is coming! What do we do?", 'توفان داره میاد! چی‌کار کنیم؟', [
      ["Go down!", 'برو پایین!', "Down, girl! Easy, easy.", 'پایین، دختر خوب! آروم، آروم.'],
      ["Turn left, quickly!", 'بپیچ چپ، سریع!', "Left! Everybody hold your cups!", 'چپ! همه لیواناتون رو بگیرید!'],
      ["Stay calm, and wait until it passes.", 'آروم باش و صبر کن تا رد بشه.', "Wise words. You'll make a fine captain one day.", 'حرف عاقلانه‌ای بود. یه روز ناخدای خوبی می‌شی.']]]],
  free: ["If you could travel anywhere, where would you go?", 'اگه می‌تونستی هر جا سفر کنی، کجا می‌رفتی؟', [
    ['japan tokyo korea china', "The far east! She loves the fish there.", 'شرق دور! عاشق ماهی‌های اون‌جاست.'],
    ['italy rome paris france spain europe germany switzerland', "Europe! Small streets, big ice creams.", 'اروپا! کوچه‌های باریک، بستنی‌های بزرگ.'],
    ['iran tehran shiraz isfahan tabriz persia', "A beautiful place. The turtle always slows down over it.", 'جای قشنگیه. لاک‌پشت همیشه بالاش یواش می‌ره.'],
    ['america canada york australia', "That's a long way. Pack a lunch.", 'راهش دوره. ناهار بردار.'],
    ['space moon stars mars', "The moon? She's been asking me about it too.", 'ماه؟ خودش هم همه‌ش ازم درباره‌ش می‌پرسه.']],
    ["I'll draw it on my map. Thank you!", 'می‌کشمش رو نقشه‌م. ممنون!']],
  again: ["Ahoy again! A chat, or a few words for the road?", 'باز هم درود! یه گپ، یا چند تا لغت برای راه؟'],
  bye: ["Fair winds, my friend!", 'باد موافق، رفیق!'] },

{ id: 'dot', name: 'Dot', job: 'دختر گربه‌گم‌کرده', sign: '', voice: 'af_sky', pitch: 1.13,
  talk: [
    ["Excuse me! Have you seen my cat?", 'ببخشید! گربه‌ی من رو ندیدی؟', [
      ["No, sorry.", 'نه، متأسفم.', "Oh no. She's been gone all morning.", 'ای وای. از صبح نیستش.'],
      ["What does she look like?", 'چه شکلیه؟', "She's orange, and she has a very long tail.", 'نارنجیه، دمش هم خیلی درازه.'],
      ["I haven't, but I'd be happy to help you look for her.", 'نه، ولی با کمال میل کمکت می‌کنم دنبالش بگردی.', "Really? You're the best!", 'واقعاً؟ تو محشری!']]],
    ["Her name is Pickle. She hides when she's scared.", 'اسمش پیکله. وقتی می‌ترسه قایم می‌شه.', [
      ["Don't worry.", 'نگران نباش.', "Okay. I'll try.", 'باشه. سعی می‌کنم.'],
      ["Where did you see her last?", 'آخرین بار کجا دیدیش؟', "I'll tell you. Listen carefully!", 'الان می‌گم. خوب گوش کن!'],
      ["Cats usually come back when they get hungry.", 'گربه‌ها معمولاً وقتی گشنه‌شون بشه برمی‌گردن.', "But she ate my whole sandwich!", 'ولی کل ساندویچم رو خورد!']]]],
  clue: {
    mia: ["She was sitting next to the giant cup.", 'کنار اون فنجون غول‌پیکر نشسته بود.'],
    bruno: ["I saw her behind the shop with the big donut.", 'پشت مغازه‌ای دیدمش که دونات بزرگ داره.'],
    page: ["She likes quiet places with a lot of books.", 'جاهای ساکت و پر از کتاب رو دوست داره.'],
    olive: ["Somebody saw her near the golden key.", 'یکی نزدیک کلید طلایی دیدتش.'],
    finn: ["I think she went to look at the turtle's head.", 'فکر کنم رفته سر لاک‌پشت رو تماشا کنه.'] },
  wait: ["Please find Pickle! I'll wait right here.", 'تو رو خدا پیکل رو پیدا کن! همین‌جا منتظرم.'],
  found: ["Pickle! You found her! Thank you, thank you!", 'پیکل! پیداش کردی! مرسی، مرسی!'],
  free: ["Do you have a pet? Tell me about it!", 'حیوون خونگی داری؟ برام تعریف کن!', [
    ['cat cats kitten', "A cat! Pickle wants to be friends.", 'گربه! پیکل می‌خواد باهاش دوست شه.'],
    ['dog dogs puppy', "A dog! Pickle is a little scared of them.", 'سگ! پیکل یه کم ازشون می‌ترسه.'],
    ['bird birds parrot fish', "So cute! Pickle, don't even think about it.", 'چه بامزه! پیکل، حتی فکرش هم نکن.'],
    ['no don\'t', "That's okay. You can visit Pickle any time.", 'اشکالی نداره. هر وقت خواستی بیا پیش پیکل.']],
    ["That's so cool! I want to see it.", 'چه باحال! می‌خوام ببینمش.']],
  again: ["Hi again! Do you want to talk, or play with words?", 'باز هم سلام! می‌خوای حرف بزنیم یا با لغت‌ها بازی کنیم؟'],
  bye: ["Bye bye! Say goodbye, Pickle.", 'بای بای! خداحافظی کن، پیکل.'] },

{ id: 'gus', name: 'Old Gus', job: 'ماهیگیر ابرها', sign: '', voice: 'am_santa',
  talk: [
    ["Quiet, don't scare the clouds. Do you want to sit down?", 'یواش، ابرها رو نترسون. می‌خوای بشینی؟', [
      ["Thank you.", 'ممنون.', "Good. Sitting is half of fishing.", 'خوبه. نشستن نصف ماهیگیریه.'],
      ["What are you doing here?", 'این‌جا چی‌کار می‌کنی؟', "Fishing for clouds. The small ones taste better.", 'ابر می‌گیرم. کوچیک‌هاش خوشمزه‌ترن.'],
      ["Only for a minute. It's so peaceful out here.", 'فقط یه دقیقه. این‌جا چقدر آرومه.', "A minute becomes an hour. You'll see.", 'یه دقیقه می‌شه یه ساعت. حالا می‌بینی.']]],
    ["Nice weather today, isn't it?", 'هوا خوبه امروز، نه؟', [
      ["Yes, it's beautiful.", 'آره، قشنگه.', "The wind is soft, and the light is pink.", 'باد ملایمه، نور هم صورتی.'],
      ["It's a bit cold for me.", 'برای من یه کم سرده.', "Take my blanket. It smells like fish, though.", 'پتوی من رو بگیر. البته بوی ماهی می‌ده.'],
      ["I heard it might rain later this afternoon.", 'شنیدم شاید بعدازظهر بارون بیاد.', "Rain? We are above the rain, my friend!", 'بارون؟ ما بالای بارونیم، رفیق!']]],
    ["What did you do yesterday?", 'دیروز چی‌کار کردی؟', [
      ["I stayed home.", 'خونه موندم.', "Home is good. This is my home.", 'خونه خوبه. خونه‌ی من هم این‌جاست.'],
      ["I met some friends.", 'چند تا از دوستام رو دیدم.', "Friends are like clouds. They go, and they come back.", 'دوست‌ها مثل ابرن. می‌رن، ولی برمی‌گردن.'],
      ["I was so busy that I forgot to eat lunch.", 'این‌قدر سرم شلوغ بود که یادم رفت ناهار بخورم.', "Never forget lunch! Here, have half of mine.", 'ناهار رو هیچ‌وقت یادت نره! بیا، نصف مال من.']]],
    ["Do you want to hear a secret?", 'می‌خوای یه راز بشنوی؟', [
      ["Yes, tell me!", 'آره، بگو!', "The turtle can talk. But only when nobody is listening.", 'لاک‌پشت حرف می‌زنه. ولی فقط وقتی کسی گوش نمی‌ده.'],
      ["I can keep a secret.", 'من رازدارم.', "I have never caught a single cloud.", 'تا حالا حتی یه ابر هم نگرفتم.'],
      ["That depends. Will I get in trouble if I know it?", 'بستگی داره. اگه بدونم به دردسر می‌افتم؟', "Only a little. I ate the captain's cake.", 'فقط یه کم. کیک ناخدا رو من خوردم.']]]],
  free: ["What do you like to do on a quiet day?", 'تو یه روز آروم دوست داری چی‌کار کنی؟', [
    ['read reading book books', "A book and a soft wind. Perfect.", 'یه کتاب و یه نسیم ملایم. عالیه.'],
    ['sleep sleeping bed', "Sleeping! A fellow expert.", 'خوابیدن! پس همکاریم.'],
    ['walk walking nature park', "A slow walk. The turtle agrees with you.", 'یه پیاده‌روی آروم. لاک‌پشت هم باهات موافقه.'],
    ['movie movies film films series watch', "Movies! I always fall asleep in the middle.", 'فیلم! من همیشه وسطش خوابم می‌بره.'],
    ['cook cooking food', "Cook for two next time, and call me.", 'دفعه‌ی بعد برای دو نفر بپز، من رو هم صدا کن.']],
    ["That sounds just right.", 'خیلی خوب به نظر میاد.']],
  again: ["You came back. Good. Do you want to talk, or do you want words?", 'برگشتی. خوبه. می‌خوای حرف بزنیم یا لغت می‌خوای؟'],
  bye: ["Walk slowly, friend. There's no hurry here.", 'آروم برو، رفیق. این‌جا عجله‌ای نیست.'] },
];

// جمله‌هایی که همه‌ی ربات‌ها با صدای خودشان می‌گویند
window.OMUMI = {
  word: ["Let's play with words! You see it in Persian, you say it in English.", 'بیا کلمه‌بازی! فارسی‌ش رو می‌بینی، انگلیسی‌ش رو می‌گی.'],
  ask1: ["How do you say this in English?", 'این به انگلیسی چی می‌شه؟'],
  ask2: ["What's the English word for this?", 'کلمه‌ی انگلیسی این چیه؟'],
  ask3: ["And this one?", 'این یکی چی؟'],
  yes1: ["That's right!", 'درسته!'],
  yes2: ["Perfect!", 'عالی!'],
  yes3: ["Yes! Well done.", 'آره! آفرین.'],
  no: ["Not quite. Listen, and say it after me.", 'نه دقیقاً. گوش کن و بعد از من بگو.'],
  near: ["Almost! One more time.", 'نزدیک بود! یه بار دیگه.'],
  huh1: ["Sorry, could you say that again?", 'ببخشید، می‌شه دوباره بگی؟'],
  huh2: ["Hmm, the wind is loud. Once more, please?", 'اوم، صدای باد زیاده. یه بار دیگه، لطفاً؟'],
  hey: ["Excuse me! Can you help me with a word?", 'ببخشید! می‌شه تو یه کلمه کمکم کنی؟'],
  thx: ["Thank you! See you around.", 'ممنون! می‌بینمت.'],
  done: ["Great job! Come back for more words any time.", 'کارت عالی بود! هر وقت خواستی برای کلمه‌های بیشتر برگرد.'],
};

// کارت‌های حرف برای وقتی که با یک آدم واقعی حرف می‌زنی
window.KART = [
  ["What did you eat today?", 'امروز چی خوردی؟'], ["What time do you wake up?", 'ساعت چند بیدار می‌شی؟'], ["Do you like tea or coffee?", 'چای دوست داری یا قهوه؟'],
  ["What is your favorite color?", 'رنگ مورد علاقه‌ت چیه؟'], ["What do you do on weekends?", 'آخر هفته‌ها چی‌کار می‌کنی؟'], ["What food can you cook?", 'چه غذایی بلدی بپزی؟'],
  ["Tell me about your best friend.", 'از بهترین دوستت برام بگو.'], ["What movie did you watch last?", 'آخرین فیلمی که دیدی چی بود؟'], ["Do you like the sea or the mountains?", 'دریا رو دوست داری یا کوه؟'],
  ["Why are you learning English?", 'چرا انگلیسی یاد می‌گیری؟'], ["What was the best day of your life?", 'بهترین روز زندگیت کدوم بود؟'], ["If you had three wishes, what would they be?", 'اگه سه تا آرزو داشتی چی می‌خواستی؟'],
  ["What superpower would you like to have?", 'دوست داشتی چه قدرت ماورایی داشته باشی؟'], ["What makes you laugh?", 'چی می‌خندونتت؟'], ["Would you rather live in the past or in the future?", 'ترجیح می‌دی تو گذشته زندگی کنی یا آینده؟'],
  ["What is something you are really good at?", 'تو چه کاری واقعاً خوبی؟'], ["Describe your room to me.", 'اتاقت رو برام توصیف کن.'], ["What is the strangest food you have ever eaten?", 'عجیب‌ترین غذایی که خوردی چی بوده؟'],
  ["What would you do with a million dollars?", 'با یه میلیون دلار چی‌کار می‌کردی؟'], ["Tell me a funny story from school.", 'یه خاطره‌ی خنده‌دار از مدرسه بگو.'],
];
