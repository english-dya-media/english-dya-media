/* =====================================================================
   محتوای «عمو زنجیرباف»: کلمه‌های هر حرف و همه‌ی حرف‌هایی که گفته می‌شود
   هم بازی این را می‌خواند و هم برنامه‌ای که صداها را می‌سازد (tools/lines_zanjir.js)
   کلمه: [مدل، انگلیسی، فارسی، نشان]. نشانِ * یعنی با صدای خودِ حرف شروع نمی‌شود (ice cream) و در «با صدای چی؟» نمی‌آید
   ===================================================================== */
const KALAME = {
  A: [['apple', 'apple', 'سیب'], ['ant', 'ant', 'مورچه'], ['crocodile', 'alligator', 'تمساح'], ['astronaut', 'astronaut', 'فضانورد']],
  B: [['ball', 'ball', 'توپ'], ['bear', 'bear', 'خرس'], ['banana', 'banana', 'موز'], ['bus', 'bus', 'اتوبوس'], ['butterfly', 'butterfly', 'پروانه']],
  C: [['cat', 'cat', 'گربه'], ['car', 'car', 'ماشین'], ['cake', 'cake', 'کیک'], ['cow', 'cow', 'گاو'], ['carrot', 'carrot', 'هویج']],
  D: [['dog', 'dog', 'سگ'], ['duck', 'duck', 'اردک'], ['doll', 'doll', 'عروسک'], ['donut', 'donut', 'دونات'], ['dinosaur', 'dinosaur', 'دایناسور']],
  E: [['egg', 'egg', 'تخم‌مرغ'], ['elephant', 'elephant', 'فیل'], ['letter', 'envelope', 'پاکتِ نامه'], ['eggplant', 'eggplant', 'بادمجون']],
  F: [['fish', 'fish', 'ماهی'], ['frog', 'frog', 'قورباغه'], ['flower', 'flower', 'گل'], ['foot', 'foot', 'پا'], ['fire', 'fire', 'آتیش']],
  G: [['goat', 'goat', 'بز'], ['grapes', 'grapes', 'انگور'], ['guitar', 'guitar', 'گیتار'], ['present', 'gift', 'کادو'], ['gloves', 'gloves', 'دستکش']],
  H: [['hat', 'hat', 'کلاه'], ['horse', 'horse', 'اسب'], ['hand', 'hand', 'دست'], ['house', 'house', 'خونه'], ['heart', 'heart', 'قلب']],
  I: [['igloo', 'igloo', 'خونه‌ی یخی'], ['ink', 'ink', 'جوهر'], ['icecream', 'ice cream', 'بستنی', '*'], ['island', 'island', 'جزیره', '*']],
  J: [['juice', 'juice', 'آب‌میوه'], ['jam', 'jam', 'مربا'], ['jellyfish', 'jellyfish', 'عروسِ دریایی'], ['jeans', 'jeans', 'شلوارِ جین']],
  K: [['kite', 'kite', 'بادبادک'], ['king', 'king', 'پادشاه'], ['key', 'key', 'کلید'], ['kangaroo', 'kangaroo', 'کانگورو']],
  L: [['lion', 'lion', 'شیر'], ['lemon', 'lemon', 'لیمو'], ['leaf', 'leaf', 'برگ'], ['ladybug', 'ladybug', 'کفشدوزک'], ['lamp', 'lamp', 'چراغ']],
  M: [['monkey', 'monkey', 'میمون'], ['moon', 'moon', 'ماه'], ['milk', 'milk', 'شیر'], ['mushroom', 'mushroom', 'قارچ'], ['mom', 'mom', 'مامان']],
  N: [['nose', 'nose', 'دماغ'], ['nest', 'nest', 'لونه'], ['nuts', 'nuts', 'آجیل'], ['nurse', 'nurse', 'پرستار']],
  O: [['octopus', 'octopus', 'هشت‌پا'], ['orange', 'orange', 'پرتقال'], ['olives', 'olives', 'زیتون']],
  P: [['pig', 'pig', 'خوک'], ['panda', 'panda', 'پاندا'], ['pizza', 'pizza', 'پیتزا'], ['penguin', 'penguin', 'پنگوئن'], ['pencil', 'pencil', 'مداد']],
  Q: [['queen', 'queen', 'ملکه'], ['quilt', 'quilt', 'لحافِ چهل‌تکه'], ['question', 'question', 'سؤال']],
  R: [['rabbit', 'rabbit', 'خرگوش'], ['robot', 'robot', 'ربات'], ['rainbow', 'rainbow', 'رنگین‌کمون'], ['rocket', 'rocket', 'موشک'], ['rose', 'rose', 'گلِ رز']],
  S: [['sun', 'sun', 'خورشید'], ['snake', 'snake', 'مار'], ['star', 'star', 'ستاره'], ['spider', 'spider', 'عنکبوت'], ['soap', 'soap', 'صابون']],
  T: [['tiger', 'tiger', 'ببر'], ['turtle', 'turtle', 'لاک‌پشت'], ['tomato', 'tomato', 'گوجه'], ['tent', 'tent', 'چادر'], ['tea', 'tea', 'چای']],
  U: [['umbrella2', 'umbrella', 'چتر'], ['uncle', 'uncle', 'عمو'], ['unicorn', 'unicorn', 'اسبِ تک‌شاخ', '*']],
  V: [['van', 'van', 'ون'], ['violin', 'violin', 'ویولن'], ['vase', 'vase', 'گلدون'], ['volcano', 'volcano', 'آتشفشان']],
  W: [['watermelon', 'watermelon', 'هندونه'], ['whale', 'whale', 'نهنگ'], ['worm', 'worm', 'کرم'], ['watch', 'watch', 'ساعتِ مچی'], ['window', 'window', 'پنجره']],
  X: [['xray', 'x-ray', 'عکسِ رادیولوژی', '*'], ['fox', 'fox', 'روباه', 'x'], ['box', 'box', 'جعبه', 'x']],
  Y: [['yoyo', 'yo-yo', 'یویو'], ['yarn', 'yarn', 'کاموا'], ['yogurt', 'yogurt', 'ماست'], ['c_yellow', 'yellow', 'زرد']],
  Z: [['zebra', 'zebra', 'گورخر'], ['zipper', 'zipper', 'زیپ'], ['zigzag', 'zigzag', 'زیگزاگ']],
};
const ALEF = [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'], SHOMARE = c => ALEF.indexOf(c.toUpperCase());
/* صدای هر حرف با نشانه‌های آوایی (برای ضبط)، و نوشته‌ی فارسی‌اش برای بزرگ‌ترها */
const AVA = { A: 'æ', B: 'b', C: 'k', D: 'd', E: 'ɛ', F: 'f', G: 'ɡ', H: 'h', I: 'ɪ', J: 'ʤ', K: 'k', L: 'l', M: 'm', N: 'n', O: 'ɑ', P: 'p', Q: 'kw', R: 'ɹ', S: 's', T: 't', U: 'ʌ', V: 'v', W: 'w', X: 'ks', Y: 'j', Z: 'z' };
const AVAFA = { A: 'اَ', B: 'ب', C: 'ک', D: 'د', E: 'اِ', F: 'ف', G: 'گ', H: 'ه', I: 'اِی کوتاه', J: 'ج', K: 'ک', L: 'ل', M: 'م', N: 'ن', O: 'آ', P: 'پ', Q: 'کْو', R: 'ر', S: 'س', T: 'ت', U: 'اَ کوتاه', V: 'و', W: 'وو', X: 'کْس', Y: 'ی', Z: 'ز' };
const NAMFA = { A: 'اِی', B: 'بی', C: 'سی', D: 'دی', E: 'ای', F: 'اِف', G: 'جی', H: 'اِیچ', I: 'آی', J: 'جِی', K: 'کِی', L: 'اِل', M: 'اِم', N: 'اِن', O: 'اُو', P: 'پی', Q: 'کیو', R: 'آر', S: 'اِس', T: 'تی', U: 'یو', V: 'وی', W: 'دابلیو', X: 'اِکس', Y: 'وای', Z: 'زی' };
/* حرف‌هایی که صدایشان به هم نزدیک است و نباید گزینه‌ی غلطِ هم باشند؛ و حرف‌هایی که شکلشان */
const HAMSEDA = { C: 'KQSX', K: 'CQX', Q: 'KC', G: 'J', J: 'G', S: 'CXZ', Z: 'SX', X: 'SKCZ', E: 'IA', I: 'EY', A: 'EUO', U: 'AO', O: 'AU', F: 'V', V: 'FW', W: 'V', B: 'P', P: 'B', D: 'T', T: 'D', M: 'N', N: 'M', Y: 'I' };
const HAMSHEKL = { b: 'dpq', d: 'bpq', p: 'bqd', q: 'pbdg', m: 'nw', n: 'mhu', u: 'nv', v: 'uwy', w: 'vm', i: 'jl', j: 'i', l: 'i', g: 'qy', y: 'gv', f: 't', t: 'f', a: 'd', o: 'ca', c: 'oe', e: 'c', h: 'n', B: 'PRD', P: 'BR', R: 'PBK', D: 'BO', O: 'QCGD', Q: 'OG', C: 'GO', G: 'CQO', E: 'F', F: 'EP', I: 'LT', L: 'I', M: 'NW', N: 'MZ', V: 'UWY', U: 'VJ', W: 'MV', X: 'YK', Y: 'XV', K: 'XR', Z: 'NS', S: 'Z', T: 'I', J: 'U' };
/* حرف‌هایی که همه‌جا گفته می‌شود. a عمو، z بچه‌حرف، b بز، h صدای معلم */
const HARF = {
  hello: [['a', "Hello! I'm your uncle! Come and play!"], ['a', "Hello, hello! Let's make a chain!"]], again: [['a', 'Hello again!'], ['a', 'Ho ho! You are back!']],
  dots: [['a', 'Follow the dots!'], ['a', 'Go on! You can do it!']], go: [['a', 'Put your finger here!'], ['a', 'Start here!']], bravo: [['a', 'Bravo!'], ['a', 'Very good!'], ['a', 'Well done!'], ['a', 'Wonderful!'], ['a', 'Ho ho! Great!'], ['a', 'You did it!']],
  yek: [['a', 'One, two, three! Whee!'], ['a', 'Ready? Up, up, up it goes!']], kooh: [['a', 'Behind the hills! Can you find it?'], ['a', 'Oh! Where did it go?']],
  baba: [['a', 'Knock, knock! Daddy is home!'], ['a', 'Look! Daddy is home!']], chi: [['a', 'What did Daddy bring?'], ['a', 'Open the boxes!']], yeki: [['a', 'One more!'], ['a', 'Open it! What is it?']],
  nokhod: [['a', 'Nuts and raisins! Tap the bowl!'], ['a', 'Snack time! Tap, tap, tap!']], yum: [['z', 'Yum, yum!'], ['z', 'Mmm! Yummy!'], ['z', 'More, please!']],
  seda: [['a', 'What sound? Listen!'], ['a', 'Shh! Listen to the sound!']], badi: [['a', 'What comes next?'], ['a', 'Who is next?']], dast: [['a', "Hold hands! Let's dance!"], ['a', 'Round and round we go!']],
  maman: [['z', 'Mommy! Where is my mommy?'], ['z', 'Mommy? Mommy?']], bia: [['h', 'Come here, my baby!'], ['h', 'Here I am, my little one!']], na: [['h', 'I am not your mommy.'], ['h', 'Not me, little one!']],
  bad: [['a', 'Look! Balloons! Pop them!'], ['a', 'Pop, pop, pop!']], boz: [['b', "I'm hungry! Baa!"], ['b', 'Cookies! I love cookies! Baa!']], bozyum: [['b', 'Yum! Thank you! Baa!'], ['b', 'So yummy! Baa!']], bozna: [['b', 'No, no! Not that one!'], ['b', 'Baa! Not this cookie!']],
  kaf: [['a', 'Bath time! Rub, rub, rub!'], ['a', 'So many bubbles! Who is it?']], lili: [['a', 'Hop, hop, hop! What is first?'], ['a', "Let's hop! One by one!"]], tamiz: [['z', "Ta-da! It's me!"], ['z', 'I am so clean!']],
  star1: [['a', 'One star! Bravo!']], star2: [['a', 'Two stars! Wow!']], star3: [['a', 'Three stars! You know it so well!']], next: [['a', "Let's make a new one!"], ['a', 'Come on! One more!']], pick: [['a', 'Pick a letter!'], ['a', 'Who do you want to see?']], sleepy: [['a', "I'm so sleepy. Good night!"]],
  avaz: [['a', "Let's sing the alphabet!"], ['a', 'Sing with me!']], hazer: [['a', 'Now you! Tap the letters!']], heyvan: [['a', 'And now, what sound?']],
};
/* آخرِ هر حلقه همه با هم صدای یک حیوان را درمی‌آورند: [صدا، جمله، فارسی] */
const HEYVANAT = [['moo', 'Like a cow! Moo!', 'گاو'], ['baa', 'Like a sheep! Baa!', 'گوسفند'], ['woof', 'Like a dog! Woof, woof!', 'سگ'], ['meow', 'Like a cat! Meow!', 'گربه'], ['quack', 'Like a duck! Quack, quack!', 'اردک'], ['ribbit', 'Like a frog! Ribbit, ribbit!', 'قورباغه'], ['roar', 'Like a lion! Roar!', 'شیر'], ['donkey', 'Like a donkey! Hee-haw!', 'الاغ'], ['elephant', 'Like an elephant!', 'فیل'], ['cluck', 'Like a chicken! Cluck, cluck!', 'مرغ']];
/* آوازِ الفبا: خطِ آخرش مالِ خودِ این بازی است */
const AVAZ_AKHAR = 'Clap your hands and sing with me!';
if (typeof module !== 'undefined') module.exports = { KALAME, ALEF, AVA, HARF, HEYVANAT, AVAZ_AKHAR };
