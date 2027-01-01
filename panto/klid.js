/* =====================================================================
   راهنمایی‌های «حدسِ کلمه»: سه سطح، هر سطح ۲۴ مرحله‌ی موضوعی، هر کدام پنج کلمه (هر پنجمین مرحله‌ی بازی مرورِ چهار تای قبلی است و این‌جا نیست).
   # بسته|اسمِ مرحله|نمایشِ روی بلیت[@لحظه] ؛ بعد هر خط یک کلمه:  کلمه|ایموجی|راهنماییِ ۱ انگلیسی|فارسی|راهنماییِ ۲|فارسی|راهنماییِ ۳|فارسی   (از کلی به خیلی واضح)
   کلمه باید عینِ همان چیزی باشد که در BASTE (kalame.js) هست؛ معنیِ فارسی و صدایش از همان‌جا می‌آید. راهنمایی نباید خودِ کلمه را داشته باشد.
   ستاره‌ها با شماره‌ی مرحله ذخیره می‌شوند؛ جای مرحله‌ها را عوض نکن
   ===================================================================== */
const KLID0 = `
# heyvan|حیوون‌های آشنا|39
a cat|🐱|Many people have one at home.|خیلی‌ها یکی توی خونه دارن.|It sleeps a lot and likes fish.|خیلی می‌خوابه و ماهی دوست داره.|It says “meow”.|می‌گه «میو».
a dog|🐶|It is a good friend for people.|دوستِ خوبِ آدم‌هاست.|It likes to run after a ball.|دوست داره دنبالِ توپ بدوه.|It says “woof, woof”.|می‌گه «هاپ هاپ».
a fish|🐟|It has no legs.|پا نداره.|It can be orange or silver.|می‌تونه نارنجی یا نقره‌ای باشه.|It lives in water and swims.|توی آب زندگی می‌کنه و شنا می‌کنه.
a bird|🐦|It makes a small house in a tree.|روی درخت یه خونه‌ی کوچیک می‌سازه.|It sings in the morning.|صبح‌ها آواز می‌خونه.|It has wings and it can fly.|بال داره و پرواز می‌کنه.
a mouse|🐭|It is very small and gray.|خیلی کوچیک و خاکستریه.|It loves cheese.|عاشقِ پنیره.|Cats run after it.|گربه‌ها دنبالش می‌کنن.
# ghaza|صبحونه|11@1.1
an egg|🥚|It is white or brown outside.|بیرونش سفید یا قهوه‌ایه.|It is yellow in the middle.|وسطش زرده.|It comes from a chicken.|از مرغ میاد.
bread|🍞|We eat it every day.|هر روز می‌خوریمش.|You can put butter or jam on it.|روش کره یا مربا می‌زنی.|You buy it from the baker.|از نونوایی می‌خریش.
tea|🍵|It is a hot drink.|یه نوشیدنیِ داغه.|Iranians drink it all day.|ایرونی‌ها کلِ روز می‌خورنش.|It comes in a small glass, with sugar.|توی استکان با قند میاد.
milk|🥛|It is a white drink.|یه نوشیدنیِ سفیده.|Babies need it.|بچه‌کوچولوها لازمش دارن.|It comes from cows.|از گاو میاد.
cheese|🧀|It is white or yellow.|سفید یا زرده.|It is on every pizza.|روی هر پیتزایی هست.|We make it from milk, and mice love it.|از شیر درست می‌شه و موش‌ها عاشقشن.
# khane|توی اتاق|132
a door|🚪|Every room has one.|هر اتاقی یکی داره.|You can open it and close it.|باز و بسته‌اش می‌کنی.|Knock, knock! Who is there?|تق تق! کیه؟
a window|🪟|It is made of glass.|از شیشه‌ست.|You open it for fresh air.|بازش می‌کنی تا هوا بیاد.|You look outside through it.|ازش بیرون رو نگاه می‌کنی.
a bed|🛏️|It is big and soft.|بزرگ و نرمه.|You don't want to leave it in the morning.|صبح‌ها دلت نمیاد ولش کنی.|You sleep on it.|روش می‌خوابی.
a lamp|💡|It can be on a table or in the street.|هم روی میز هست، هم توی خیابون.|You need it at night.|شب‌ها لازمش داری.|It gives light.|نور می‌ده.
a chair|🪑|It has four legs, but it can't walk.|چهار تا پا داره، ولی راه نمی‌ره.|It is next to the table.|کنارِ میزه.|You sit on it.|روش می‌شینی.
# hes|حالت چطوره؟|47@.2
happy|😊|It is a good feeling.|یه حسِ خوبه.|You feel it on your birthday.|روزِ تولدت این حس رو داری.|You smile and laugh.|لبخند می‌زنی و می‌خندی.
sad|😢|It is not a good feeling.|حسِ خوبی نیست.|Your team lost the game.|تیمت بازی رو باخته.|You want to cry.|دلت می‌خواد گریه کنی.
angry|😠|Your face is red.|صورتت قرمز شده.|Someone took your parking space!|یکی جای پارکت رو گرفته!|You want to shout.|دلت می‌خواد داد بزنی.
tired|😫|You worked all day.|کلِ روز کار کردی.|You don't want to go out.|حوصله‌ی بیرون رفتن نداری.|You need to rest.|باید استراحت کنی.
sick|🤒|You can't go to school today.|امروز نمی‌تونی بری مدرسه.|Your head is hot.|سرت داغه.|You need a doctor.|دکتر لازم داری.
# shoghl|آدم‌های شهر|120
a doctor|🩺|This person wears white at work.|سرِ کار سفید می‌پوشه.|You go there when you are sick.|وقتی مریضی می‌ری پیشش.|This person gives you medicine.|برات دوا می‌نویسه.
a teacher|📚|This person asks many questions.|خیلی سؤال می‌پرسه.|This person writes on a board.|روی تخته می‌نویسه.|This person helps students learn.|به دانش‌آموزها درس می‌ده.
a nurse|💉|This person helps sick people.|به مریض‌ها کمک می‌کنه.|This person works in a hospital, day and night.|شب و روز توی بیمارستانه.|Not a doctor, but works with doctors.|دکتر نیست، ولی با دکترها کار می‌کنه.
a police officer|👮|This person wears a uniform and a hat.|یونیفرم و کلاه داره.|Bad people run away from this person.|آدم‌بدها از دستش فرار می‌کنن.|You call 110 and this person comes.|زنگ می‌زنی ۱۱۰، میاد.
a student|🎒|This person has a lot of homework.|کلی مشق داره.|This person has many books and a bag.|کلی کتاب و یه کیف داره.|This person learns at school.|توی مدرسه درس می‌خونه.
# varzesh|تکون بخور|16@.9
swim|🏊|You do it in summer.|تابستون‌ها این کار رو می‌کنی.|You need a pool or the sea.|استخر یا دریا لازم داری.|Fish do it very well.|ماهی‌ها خیلی خوب بلدن.
run|🏃|It is good for your heart.|برای قلبت خوبه.|You do it when the bus is leaving!|وقتی اتوبوس داره می‌ره لازمت می‌شه!|It is like walking, but faster.|مثلِ راه رفتنه، ولی تندتر.
walk|🚶|Babies learn it when they are one.|بچه‌ها یه‌سالگی یادش می‌گیرن.|You do it in the park with a friend.|با دوستت توی پارک این کار رو می‌کنی.|You use your feet, but you don't run.|با پاهات می‌ری، ولی نمی‌دوی.
jump|🤸|Frogs and rabbits do it.|قورباغه و خرگوش این کار رو می‌کنن.|Children do it on the bed.|بچه‌ها روی تخت این کار رو می‌کنن.|Your feet leave the ground.|پاهات از زمین جدا می‌شه.
dance|💃|You do it at a wedding.|توی عروسی این کار رو می‌کنی.|You need music.|آهنگ لازم داری.|Move your body to the song!|با آهنگ خودت رو تکون بده!
# ghaza|خوشمزه‌ها|95
pizza|🍕|It is round and hot.|گرد و داغه.|It comes from Italy.|مالِ ایتالیاست.|It has cheese on top, and you cut it into slices.|روش پنیر داره و قاچ‌قاچش می‌کنی.
ice cream|🍦|We love it in summer.|تابستون‌ها عاشقشیم.|It is sweet and very cold.|شیرین و خیلی سرده.|Eat it fast, or it melts!|زود بخورش، وگرنه آب می‌شه!
a sandwich|🥪|You can eat it with your hands.|با دست می‌خوریش.|Many people take it to work or school.|خیلی‌ها می‌برنش سرِ کار یا مدرسه.|It has two pieces of bread.|دو تا تیکه نون داره.
chocolate|🍫|It is brown and sweet.|قهوه‌ای و شیرینه.|Children love it.|بچه‌ها عاشقشن.|It melts in your hand.|توی دستت آب می‌شه.
cake|🎂|It is sweet and soft.|شیرین و نرمه.|We eat it at parties.|توی جشن‌ها می‌خوریمش.|It has candles on your birthday.|روزِ تولدت روش شمعه.
# heyvan|مزرعه|96@4.6
a horse|🐴|It is big, strong and fast.|بزرگ و قوی و تنده.|It eats grass and carrots.|علف و هویج می‌خوره.|You can ride it.|می‌تونی سوارش بشی.
a cow|🐮|It lives on a farm and eats grass.|توی مزرعه‌ست و علف می‌خوره.|It gives us milk.|به ما شیر می‌ده.|It says “moo”.|می‌گه «ما».
a duck|🦆|It likes water.|آب دوست داره.|It can walk, swim and fly.|هم راه می‌ره، هم شنا می‌کنه، هم پرواز.|It says “quack, quack”.|می‌گه «کواک کواک».
a chicken|🐔|It is a bird, but it can't fly well.|پرنده‌ست، ولی خوب پرواز نمی‌کنه.|Its babies are small and yellow.|بچه‌هاش کوچیک و زردن.|It gives us eggs.|برامون تخم می‌ذاره.
a sheep|🐑|It lives on a farm with many friends.|با کلی رفیق توی مزرعه‌ست.|Its coat is white and soft.|تنش سفید و نرمه.|It gives us wool.|به ما پشم می‌ده.
# kar|صبحِ زود|3@1.1
wake up|⏰|It is the first thing you do every day.|اولین کارِ هر روزته.|It is very hard on Saturday mornings.|شنبه‌صبح‌ها خیلی سخته.|The alarm rings and you open your eyes.|ساعت زنگ می‌زنه و چشم‌هات رو باز می‌کنی.
brush your teeth|🪥|You do it in the morning and at night.|صبح و شب این کار رو می‌کنی.|It takes two minutes.|دو دقیقه طول می‌کشه.|You need toothpaste.|خمیردندون لازم داری.
wash your hands|🧼|You do it before you eat.|قبل از غذا این کار رو می‌کنی.|You need soap and water.|آب و صابون لازم داری.|Now your fingers are clean.|حالا انگشت‌هات تمیزه.
eat breakfast|🍳|Don't leave home before you do it.|قبل از این کار از خونه نرو.|Bread, cheese and tea…|نون و پنیر و چایی…|It is the first meal of the day.|اولین وعده‌ی غذای روزه.
get dressed|👕|You do it after a shower.|بعدِ دوش این کار رو می‌کنی.|You open your closet first.|اول درِ کمد رو باز می‌کنی.|You put on your shirt and pants.|پیراهن و شلوارت رو می‌پوشی.
# khane|آشپزخونه|6
a spoon|🥄|It is small and it is in the kitchen.|کوچیکه و توی آشپزخونه‌ست.|You use it for soup.|سوپ رو با این می‌خوری.|Its best friend is the fork.|رفیقِ فابریکش چنگاله.
a knife|🔪|Be careful with it!|مواظبش باش!|It is long and made of metal.|دراز و فلزیه.|You cut food with it.|باهاش غذا رو می‌بُری.
a cup|☕|You hold it in your hand.|توی دستت می‌گیریش.|It breaks when it falls.|اگه بیفته می‌شکنه.|You drink tea or coffee from it.|توش چایی یا قهوه می‌خوری.
a broom|🧹|It has a long stick.|یه دسته‌ی بلند داره.|You clean the floor with it.|باهاش زمین رو تمیز می‌کنی.|Witches fly on it!|جادوگرها باهاش پرواز می‌کنن!
a clock|🕰️|It has hands, but no arms.|عقربه داره؛ به انگلیسی بهش می‌گن «دست»!|It says “tick-tock”.|می‌گه «تیک‌تاک».|It tells you the time.|ساعت رو بهت می‌گه.
# shakhs|قصه‌ها|49@4.4
a king|👑|He lives in a palace.|توی قصر زندگی می‌کنه.|He is a very important man.|آدمِ خیلی مهمیه.|His wife is a queen.|زنش ملکه‌ست.
a queen|👸|She has a crown.|تاج داره.|She is in chess, and she is very strong.|توی شطرنجه و خیلی قویه.|She is the wife of a king.|زنِ پادشاهه.
a princess|🏰|She lives in a castle.|توی قلعه زندگی می‌کنه.|Her father is a king.|باباش پادشاهه.|Cinderella and Snow White|سیندرلا و سفیدبرفی
a dragon|🐉|It is not a real animal.|حیوونِ واقعی نیست.|It looks like a big snake with wings.|مثلِ یه مارِ گنده‌ی بال‌داره.|Fire comes out of its mouth.|از دهنش آتیش میاد.
a giant|🦶|He lives in old stories.|توی قصه‌های قدیمیه.|His shoes are bigger than your bed.|کفشش از تختِ تو بزرگ‌تره.|He is a very, very tall man.|یه مردِ خیلی خیلی قدبلنده.
# shoghl|هنرمندها|50@.8
a singer|🎤|People love this person's voice.|مردم عاشقِ صداشن.|This person stands on a stage.|روی صحنه وایمیسته.|This person has a microphone and many fans.|میکروفون داره و کلی طرفدار.
a dancer|💃|This person needs music to work.|برای کارش آهنگ لازم داره.|This person moves very well.|خیلی قشنگ حرکت می‌کنه.|Ballet, hip hop, salsa…|باله، هیپ‌هاپ، سالسا…
a painter|🎨|This person uses a lot of colors.|کلی رنگ استفاده می‌کنه.|This person has a brush.|قلم‌مو داره.|Van Gogh and Picasso|ون‌گوگ و پیکاسو
a clown|🤡|This person is very funny.|خیلی بامزه‌ست.|This person has a red nose.|دماغش قرمزه.|This person works in a circus.|توی سیرک کار می‌کنه.
a football player|⚽|This person runs a lot at work.|سرِ کار خیلی می‌دوه.|There are ten more people on the team.|ده نفرِ دیگه هم توی تیمشن.|Messi and Ronaldo|مسی و رونالدو
# hes|دلم می‌خواد…|119@5
hungry|😋|You look in the fridge again and again.|هی درِ یخچال رو باز می‌کنی.|Your stomach makes noise.|شکمت صدا می‌ده.|You want to eat.|دلت غذا می‌خواد.
thirsty|🥤|You ran a lot in the sun.|توی آفتاب کلی دویدی.|Your mouth is dry.|دهنت خشکه.|You want water.|آب می‌خوای.
cold|🥶|It is winter and you have no coat.|زمستونه و کاپشن نداری.|Your hands are like ice.|دست‌هات مثلِ یخه.|You need a blanket.|پتو لازم داری.
hot|🥵|It is summer in Ahvaz.|تابستونِ اهوازه.|You open all the windows.|همه‌ی پنجره‌ها رو باز می‌کنی.|You need a fan and some ice.|پنکه و یخ لازم داری.
sleepy|😴|It is late at night.|آخرِ شبه.|You can't keep your eyes open.|چشم‌هات باز نمی‌مونه.|You want to go to bed.|می‌خوای بری توی تخت.
# safar|بزن بریم سفر|55
pack a suitcase|🧳|You do it before a trip.|قبل از سفر این کار رو می‌کنی.|It is always too heavy!|همیشه زیادی سنگین می‌شه!|You put your clothes in a big bag.|لباس‌هات رو می‌ذاری توی یه کیفِ بزرگ.
buy a ticket|🎫|You do it before a trip or a film.|قبل از سفر یا سینما این کار رو می‌کنی.|You pay money for a small paper.|برای یه کاغذِ کوچیک پول می‌دی.|Without it, you can't get on the train.|بی‌اون سوارِ قطارت نمی‌کنن.
fly in an airplane|✈️|You do it to go very far.|برای رفتن به جای خیلی دور این کار رو می‌کنی.|You go to the airport first.|اول می‌ری فرودگاه.|You are above the clouds.|بالای ابرهایی.
take a photo|📷|Tourists do it all the time.|توریست‌ها همه‌اش این کار رو می‌کنن.|Say “cheese”!|بگو «سیب»!|You need a camera or a phone.|دوربین یا گوشی لازم داری.
swim in the sea|🏖️|Many Iranians go north to do it.|خیلی‌ها برای این کار می‌رن شمال.|The water is salty.|آبش شوره.|Watch out for big waves!|مواظبِ موج‌های بزرگ باش!
# ghaza|سرِ سفره|8@2.3
an apple|🍎|It is a fruit.|یه میوه‌ست.|It is red, green or yellow.|قرمز، سبز یا زرده.|It fell on Newton's head.|افتاد روی سرِ نیوتون.
a banana|🍌|It is a long fruit.|یه میوه‌ی درازه.|It is yellow and soft.|زرد و نرمه.|Monkeys love it.|میمون‌ها عاشقشن.
rice|🍚|It is small and white.|ریز و سفیده.|People in Iran and China eat it a lot.|توی ایران و چین خیلی می‌خورنش.|We eat it with kebab.|با کباب می‌خوریمش.
soup|🍲|It is hot, and it is not a drink.|داغه و نوشیدنی هم نیست.|You eat it when you are sick.|وقتی مریضی می‌خوریش.|You need a bowl and a spoon for it.|براش کاسه و قاشق لازم داری.
a carrot|🥕|It grows under the ground.|زیرِ خاک درمیاد.|It is long and orange.|دراز و نارنجیه.|Rabbits love it.|خرگوش‌ها عاشقشن.
# heyvan|جنگل|113
a monkey|🐒|It lives in trees.|روی درخت زندگی می‌کنه.|It has a long tail and it is funny.|دمِ دراز داره و بامزه‌ست.|It loves bananas.|عاشقِ موزه.
an elephant|🐘|It is very, very big.|خیلی خیلی بزرگه.|It has big ears.|گوش‌های بزرگی داره.|It has a long nose.|دماغش خیلی درازه.
a lion|🦁|It is a big cat, but not a pet.|یه گربه‌ی بزرگه، ولی خونگی نیست.|It has a lot of hair around its face.|دورِ صورتش پر از موئه.|It is the king of the jungle.|سلطانِ جنگله.
a snake|🐍|It is long and thin.|دراز و باریکه.|It says “sss”.|می‌گه «سسس».|It has no legs and it can bite.|پا نداره و نیش می‌زنه.
a bear|🐻|It is big and brown, or white.|بزرگ و قهوه‌ایه، یا سفید.|It sleeps all winter.|کلِ زمستون رو می‌خوابه.|It loves honey.|عاشقِ عسله.
# varzesh|توپ و چرخ|89@1.5
play football|⚽|Two teams do it on grass.|دو تا تیم روی چمن این کار رو می‌کنن.|You can't use your hands.|با دست نمی‌شه.|You kick the ball and score a goal.|شوت می‌کنی و گل می‌زنی.
ride a bike|🚲|You sit, but you move fast.|نشستی، ولی تند می‌ری.|Wear a helmet!|کلاهِ ایمنی بذار!|It has two wheels and no engine.|دو تا چرخ داره و موتور نداره.
play basketball|🏀|Tall people are good at it.|قدبلندها توش خوبن.|The ball is orange.|توپش نارنجیه.|You throw the ball into a high ring.|توپ رو می‌ندازی توی حلقه‌ی بالا.
play tennis|🎾|Two or four people do it.|دونفره یا چهارنفره‌ست.|The ball is small and yellow.|توپش کوچیک و زرده.|You hit the ball over a net.|توپ رو از روی تور رد می‌کنی.
jump rope|🤾|Boxers do it every day.|بوکسورها هر روز این کار رو می‌کنن.|You do it in one place, again and again.|یه جا وایمیستی و هی تکرارش می‌کنی.|A long string goes over your head and under your feet.|یه بند از بالای سرت و زیرِ پات رد می‌شه.
# khane|دمِ دست|135@3
a phone|📱|It is always in your hand.|همیشه دستته.|It rings.|زنگ می‌خوره.|You call your friends with it.|باهاش به دوست‌هات زنگ می‌زنی.
a key|🔑|It is small and made of metal.|کوچیک و فلزیه.|You can't find it when you are late!|وقتی دیرت شده پیداش نمی‌کنی!|It opens the door.|در رو باز می‌کنه.
a book|📖|It has many pages.|کلی صفحه داره.|A library is full of them.|کتابخونه پر ازشه.|You read it.|می‌خونیش.
an umbrella|☂️|You open it outside, not at home.|بیرون بازش می‌کنی، نه توی خونه.|You hold it over your head.|بالای سرت می‌گیریش.|You need it when it rains.|وقتی بارون میاد لازمته.
a mirror|🪞|It is on the wall in the bathroom.|روی دیوارِ دستشوییه.|It is made of glass.|از شیشه‌ست.|You see your face in it.|صورتت رو توش می‌بینی.
# shoghl|کار و بار|97
a cook|👨‍🍳|This person works in a hot room.|توی یه جای داغ کار می‌کنه.|This person has a big white hat.|کلاهِ سفیدِ بلند داره.|This person makes food in a restaurant.|توی رستوران غذا درست می‌کنه.
a baker|🥐|This person starts work very early.|کارش رو خیلی زود شروع می‌کنه.|This person's hands are always white.|دست‌هاش همیشه سفیده.|This person makes bread.|نون درست می‌کنه.
a farmer|🌾|This person works outside.|بیرون کار می‌کنه.|This person has cows and chickens.|گاو و مرغ داره.|This person grows vegetables.|سبزیجات می‌کاره.
a waiter|🍽️|This person walks all day at work.|سرِ کار همه‌اش راه می‌ره.|This person asks, “Tea or coffee?”|می‌پرسه: «چای یا قهوه؟»|This person brings your food in a restaurant.|توی رستوران غذات رو میاره.
a taxi driver|🚕|This person sits all day at work.|کلِ روز نشسته کار می‌کنه.|This person knows all the streets.|همه‌ی خیابون‌ها رو بلده.|You pay, and this person takes you home.|پول می‌دی و می‌رسوندت خونه.
# madrese|سرِ کلاس|72@5
raise your hand|🙋|You do it in class before you speak.|سرِ کلاس قبل از حرف زدن این کار رو می‌کنی.|It means “I know!”|یعنی «من بلدم!»|Your arm goes up.|دستت می‌ره بالا.
ask a question|❓|You do it when you don't know.|وقتی نمی‌دونی این کار رو می‌کنی.|Who? What? Why?|کی؟ چی؟ چرا؟|Then the teacher gives you the answer.|بعدش معلم جواب می‌ده.
draw a picture|🖍️|You need a pencil and paper.|مداد و کاغذ لازم داری.|Children do it, then they show their mom.|بچه‌ها می‌کشن و به مامانشون نشون می‌دن.|A house, a tree, a sun…|خونه، درخت، خورشید…
do homework|📝|Students do it after school.|دانش‌آموزها بعدِ مدرسه این کار رو می‌کنن.|Nobody does it on Friday morning!|هیچ‌کس جمعه‌صبح سراغش نمی‌ره!|The teacher checks it the next day.|معلم فرداش نگاهش می‌کنه.
be quiet|🤫|You do it in a library.|توی کتابخونه این کار رو می‌کنی.|Shhh!|هیس!|Don't talk.|حرف نزن.
# kar|تا شب|133
cook dinner|🍲|You do it in the kitchen.|توی آشپزخونه این کار رو می‌کنی.|You do it in the evening.|عصر این کار رو می‌کنی.|You make food for the family.|برای خانواده غذا درست می‌کنی.
wash the dishes|🫧|You do it after you eat.|بعدِ غذا این کار رو می‌کنی.|Nobody likes to do it!|هیچ‌کس دوستش نداره!|Now the plates are clean.|حالا بشقاب‌ها تمیزن.
watch TV|📺|You do it on the sofa.|روی مبل این کار رو می‌کنی.|You need a remote control.|کنترل لازم داری.|Films, football, the news…|فیلم، فوتبال، اخبار…
read a book|📖|You do it in a quiet place.|یه جای ساکت این کار رو می‌کنی.|You turn the pages.|ورق می‌زنی.|Harry Potter has seven of them!|هری پاتر هفت تا ازش داره!
go to sleep|😴|You do it at night.|شب‌ها این کار رو می‌کنی.|First, turn off the light.|اول چراغ رو خاموش کن.|Close your eyes. Good night!|چشم‌هات رو ببند. شب بخیر!
# safar|توی خیابون|25
drive a car|🚗|You must be 18 to do it.|باید هجده سالت باشه.|Stop when the light is red!|چراغ که قرمز شد وایسا!|You sit behind a wheel.|پشتِ فرمون می‌شینی.
take a taxi|🚕|You do it when you are late.|وقتی دیرت شده این کار رو می‌کنی.|It is yellow or green.|زرده یا سبز.|You pay the driver at the end.|آخرش به راننده پول می‌دی.
cross the street|🚸|Look left and right first.|اول چپ و راست رو نگاه کن.|Wait for the green light.|صبر کن تا چراغ سبز بشه.|Now you are on the other side.|حالا اون طرفی.
wait for the bus|🚌|You do it every morning.|هر روز صبح کارته.|You look at your watch.|ساعتت رو نگاه می‌کنی.|You stand at the stop and nothing comes!|توی ایستگاه وایسادی و هیچی نمیاد!
read a map|🗺️|You do it in a new city.|توی یه شهرِ جدید این کار رو می‌کنی.|Where is north?|شمال کدوم طرفه؟|You look at a big paper to find the way.|به یه کاغذِ بزرگ نگاه می‌کنی تا راه رو پیدا کنی.
# shakhs|ترسناک و باحال|61
a ghost|👻|You can't touch it.|نمی‌تونی بهش دست بزنی.|It is white and it flies in old houses.|سفیده و توی خونه‌های قدیمی می‌چرخه.|It says “boo!”|می‌گه «پِخ!»
a robot|🤖|It works, but it never gets tired.|کار می‌کنه ولی خسته نمی‌شه.|It is made of metal.|از فلزه.|It is a machine that walks and talks.|یه ماشینه که راه می‌ره و حرف می‌زنه.
a pirate|🏴‍☠️|He lives on a ship.|روی کشتی زندگی می‌کنه.|He looks for gold.|دنبالِ طلا می‌گرده.|He has one eye and a parrot.|یه چشم داره و یه طوطی.
a witch|🧙‍♀️|She has a black hat and a black cat.|کلاهِ سیاه و گربه‌ی سیاه داره.|She makes strange soup in a big pot.|توی دیگِ گنده سوپِ عجیب می‌پزه.|She flies on a broom.|با جارو پرواز می‌کنه.
a superhero|🦸|Nobody knows the real name.|هیچ‌کس اسمِ واقعیش رو نمی‌دونه.|This person helps people and can fly.|به مردم کمک می‌کنه و پرواز بلده.|Batman and Superman|بتمن و سوپرمن
# phrasal|دوتیکه‌های راحت|134@6.5
turn on|💡|You do it when the room is dark.|وقتی اتاق تاریکه این کار رو می‌کنی.|Press the button and the TV starts.|دکمه رو بزن، تلویزیون شروع می‌شه.|The opposite ends with “off”.|برعکسش با off تموم می‌شه.
turn off|📴|You do it before you sleep.|قبل از خواب این کار رو می‌کنی.|Press the button and the TV stops.|دکمه رو بزن، تلویزیون ساکت می‌شه.|The opposite ends with “on”.|برعکسش با on تموم می‌شه.
sit down|🪑|You are tired of standing.|از وایسادن خسته شدی.|The teacher says it to the class.|معلم به کلاس می‌گه.|Take a chair, please.|بفرما، صندلی.
put on|🧥|It is cold. Do it before you go out.|هوا سرده. قبلِ بیرون رفتن این کار رو بکن.|You do it with shoes, a hat or a coat.|با کفش و کلاه و کاپشن این کار رو می‌کنی.|The opposite is “take off”.|برعکسش take off ئه.
come in|👋|Someone knocks at your door.|یکی درِ خونه‌ات رو می‌زنه.|You say it and you smile.|اینو می‌گی و لبخند می‌زنی.|Don't stand outside, please!|بیرون واینسا، بفرما!
`;
const KLID1 = `
# heyvan|گنده‌ها|37@3.9
a giraffe|🦒|It eats leaves from tall trees.|برگِ درخت‌های بلند رو می‌خوره.|It is yellow with brown spots.|زرده با خال‌های قهوه‌ای.|It has a very long neck.|گردنش خیلی درازه.
a crocodile|🐊|It lives in rivers and waits quietly.|توی رودخونه بی‌صدا منتظر می‌مونه.|It is green and has a long mouth.|سبزه و دهنِ درازی داره.|It has many sharp teeth. Don't swim there!|پر از دندونِ تیزه. اون‌جا شنا نکن!
a shark|🦈|It never stops swimming.|هیچ‌وقت شنا کردنش تموم نمی‌شه.|Surfers are afraid of it.|موج‌سوارها ازش می‌ترسن.|It is a big fish with sharp teeth.|یه ماهیِ گنده با دندون‌های تیزه.
a camel|🐫|It can live without water for many days.|چند روز بی‌آب دووم میاره.|People ride it in the desert.|توی کویر سوارش می‌شن.|It has a hump on its back.|پشتش کوهان داره.
a kangaroo|🦘|It lives in Australia.|توی استرالیا زندگی می‌کنه.|It jumps everywhere, and it can box.|همه‌جا می‌پره و بوکس هم بلده.|It carries its baby in a pocket.|بچه‌اش رو توی جیبش می‌ذاره.
# ghaza|میوه‌فروشی|98@5
a lemon|🍋|It is small and yellow.|کوچیک و زرده.|You put it in tea or on fish.|می‌ریزیش توی چایی یا روی ماهی.|It is a very sour fruit.|یه میوه‌ی خیلی ترشه.
watermelon|🍉|It is very heavy.|خیلی سنگینه.|Iranians eat it on Yalda night.|ایرونی‌ها شبِ یلدا می‌خورنش.|It is green outside and red inside.|بیرونش سبزه و توش قرمز.
grapes|🍇|They are small and always in a group.|کوچیکن و همیشه دسته‌جمعی.|They are green, red or black.|سبز، قرمز یا سیاهن.|Dry them and you get raisins.|خشکشون کنی می‌شن کشمش.
a pineapple|🍍|It is hard to open.|باز کردنش سخته.|It has a green crown on its head.|یه تاجِ سبز روی سرشه.|Is it OK on pizza? People fight about it!|روی پیتزا خوبه یا نه؟ سرش دعواست!
a coconut|🥥|It grows on a tall tree near the sea.|روی درختِ بلندِ کنارِ دریا درمیاد.|It is brown and hard outside, white inside.|بیرونش قهوه‌ای و سفته، توش سفید.|You can drink the water inside it.|آبِ توش رو می‌شه خورد.
# shoghl|کمک!|83@3
a dentist|🦷|Most people don't like to visit this person.|بیشترِ مردم دوست ندارن برن پیشش.|“Open wide, please!”|«دهنت رو باز کن!»|This person takes care of your teeth.|مراقبِ دندون‌هاته.
a firefighter|🚒|This person has a big red truck.|یه کامیونِ گنده‌ی قرمز داره.|This person saves people and cats.|آدم‌ها و گربه‌ها رو نجات می‌ده.|Smoke, water and a long ladder|دود، آب و نردبونِ بلند
a soldier|🪖|This person has very short hair.|موهاش خیلی کوتاهه.|This person says “Yes, sir!”|می‌گه «بله قربان!»|This person is in the army.|توی ارتشه.
a mechanic|🔧|This person's hands are always black with oil.|دست‌هاش همیشه روغنیه.|You go there when you hear a strange noise.|وقتی یه صدای عجیب میاد می‌ری پیشش.|This person repairs cars.|ماشین تعمیر می‌کنه.
a postman|📬|Dogs don't like him very much.|سگ‌ها زیاد ازش خوششون نمیاد.|He knows every address in town.|همه‌ی آدرس‌های شهر رو بلده.|He brings letters to your door.|نامه میاره دمِ خونه.
# hes|حالِ خوب|93@3.6
proud|🏅|Your child won a prize.|بچه‌ات جایزه برده.|You tell everyone about it.|به همه تعریفش می‌کنی.|Your head is high and you feel big.|سرت بالاست و حسِ بزرگی داری.
excited|🤩|Tomorrow you are going on a trip.|فردا می‌ری سفر.|You can't sleep, but you are not worried.|خوابت نمی‌بره، ولی نگران نیستی.|“I can't wait!”|«دیگه طاقت ندارم!»
brave|🦁|Firefighters are like this.|آتش‌نشان‌ها این‌جوری‌ان.|You do something dangerous to help.|برای کمک یه کارِ خطرناک می‌کنی.|You are not afraid.|نمی‌ترسی.
curious|🧐|Children are like this all day.|بچه‌ها کلِ روز این‌جوری‌ان.|You ask “why?” a lot.|هی می‌پرسی «چرا؟»|You want to know everything.|می‌خوای همه‌چی رو بدونی.
relaxed|😌|You are on holiday, near the sea.|تعطیلاتی، کنارِ دریا.|You have no stress.|هیچ استرسی نداری.|Your body is soft and your mind is quiet.|بدنت شُله و فکرت آروم.
# khane|برقی‌ها|32
a vacuum cleaner|🔌|It makes a loud noise.|صدای بلندی داره.|Cats are afraid of it.|گربه‌ها ازش می‌ترسن.|It eats the dust on the carpet.|خاکِ روی فرش رو می‌خوره.
a washing machine|🧺|It has a round window.|یه پنجره‌ی گرد داره.|It turns and turns and shakes.|هی می‌چرخه و می‌لرزه.|Dirty clothes go in, clean clothes come out.|لباسِ کثیف می‌ره تو، تمیز میاد بیرون.
a fridge|🧊|It works day and night.|شب و روز کار می‌کنه.|There are magnets on its door.|روی درش آهن‌ربا چسبیده.|It keeps food cold.|غذا رو خنک نگه می‌داره.
a hairdryer|💨|You use it after a shower.|بعدِ حموم لازمت می‌شه.|It looks like a gun.|شبیهِ تفنگه.|Hot wind comes out of it.|ازش بادِ داغ میاد.
a fan|🌀|It is busy in summer.|تابستون‌ها سرش شلوغه.|It turns very fast.|خیلی تند می‌چرخه.|It makes wind and keeps you cool.|باد درست می‌کنه و خنکت می‌کنه.
# varzesh|هوای آزاد|104
ski|⛷️|You can do it only in winter.|فقط زمستون می‌شه.|Dizin is a good place for it.|دیزین جای خوبیه براش.|You go down a snowy mountain very fast.|خیلی تند از کوهِ برفی میای پایین.
climb a mountain|🏔️|You start early and take water with you.|صبحِ زود راه می‌افتی و آب می‌بری.|People do it on Damavand.|روی دماوند این کار رو می‌کنن.|You go up and up, to the top.|هی می‌ری بالا تا قله.
ride a horse|🏇|Cowboys do it.|کابوی‌ها این کار رو می‌کنن.|You sit on a saddle.|روی زین می‌شینی.|It has four legs, and it runs with you.|چهار تا پا داره و باهات می‌دوه.
score a goal|🥅|The whole stadium shouts.|کلِ استادیوم داد می‌زنه.|The keeper is not happy.|دروازه‌بان خوشحال نیست.|The ball is in the net. One–nil!|توپ توی توره. یک–هیچ!
row a boat|🚣|Your arms get very tired.|دست‌هات خیلی خسته می‌شه.|You do it on a lake.|روی دریاچه این کار رو می‌کنی.|You need two long pieces of wood.|دو تا چوبِ دراز لازم داری.
# heyvan|ریزه‌میزه‌ها|109@1.5
a butterfly|🦋|It loves flowers.|عاشقِ گل‌هاست.|It was a caterpillar before.|قبلاً کرم بوده.|It has big colorful wings.|بال‌های بزرگِ رنگی داره.
a spider|🕷️|It is small, but many people scream.|کوچیکه، ولی خیلی‌ها جیغ می‌زنن.|It has eight legs.|هشت تا پا داره.|It makes a web and waits for flies.|تار می‌بافه و منتظرِ مگس می‌مونه.
a squirrel|🐿️|It runs up and down trees.|تند تند از درخت بالا و پایین می‌ره.|It has a big soft tail.|یه دمِ بزرگِ نرم داره.|It hides nuts for the winter.|برای زمستون گردو و فندق قایم می‌کنه.
a crab|🦀|It lives on the beach.|توی ساحل زندگی می‌کنه.|It walks sideways.|کج‌کج راه می‌ره.|It has two big claws.|دو تا چنگالِ بزرگ داره.
a mosquito|🦟|You hear it, but you can't see it.|صداش میاد، ولی نمی‌بینیش.|It comes at night in summer.|شب‌های تابستون میاد.|It drinks your blood, and then you scratch.|خونت رو می‌خوره، بعد تو می‌خارونی.
# safar|دردسرِ سفر|57
miss the train|🚆|You ran, but it was too late.|دویدی، ولی دیر شده بود.|You are alone on the platform with your bag.|با کیفت تنها روی سکویی.|It left without you.|بدونِ تو رفت.
get lost|🧭|You passed this shop three times!|سه بار از جلوی این مغازه رد شدی!|Your phone has no battery.|گوشیت شارژ نداره.|You don't know where you are.|نمی‌دونی کجایی.
ask for directions|🗺️|Some men don't like to do it!|بعضی مردها از این کار خوششون نمیاد!|“Excuse me, how can I get to…?”|«ببخشید، چطوری برم…؟»|You stop someone and they show you the way.|یکی رو نگه می‌داری و راه رو نشونت می‌ده.
change a flat tire|🛞|It happens on the road, at the worst time.|توی جاده پیش میاد، بدترین موقع.|Your hands get black.|دست‌هات سیاه می‌شه.|The wheel has no air.|چرخ باد نداره.
stand in line|🧍|You do it at the bank or the bakery.|توی بانک یا نونوایی این کار رو می‌کنی.|Someone always tries to go first.|همیشه یکی می‌خواد جلو بزنه.|You wait behind other people.|پشتِ بقیه منتظر می‌مونی.
# ghaza|فست‌فود|119@1
spaghetti|🍝|It comes from Italy.|مالِ ایتالیاست.|It is long and thin, like string.|مثلِ نخ دراز و باریکه.|You turn your fork to eat it.|چنگالت رو می‌چرخونی تا بخوریش.
a hamburger|🍔|You need two hands and a big mouth.|دو تا دست و یه دهنِ گنده می‌خواد.|It often comes with fries and cola.|معمولاً با سیب‌زمینی و نوشابه میاد.|It is meat in a round piece of bread.|گوشت توی نونِ گرده.
French fries|🍟|They are long, thin and salty.|دراز و باریک و شورن.|They are best with ketchup.|با کچاپ بهترن.|They are made from potatoes.|از سیب‌زمینی درست می‌شن.
popcorn|🍿|It makes a lot of noise when you cook it.|موقعِ درست کردن کلی سروصدا می‌کنه.|It is white and light.|سفید و سبکه.|You eat it at the cinema.|توی سینما می‌خوریش.
pancakes|🥞|They are flat and round.|صاف و گردن.|Americans eat them for breakfast.|آمریکایی‌ها صبحونه می‌خورنش.|You put honey or syrup on them.|روش عسل یا شیره می‌ریزی.
# shoghl|دست‌به‌کارها|34@3
a hairdresser|💇|This person talks a lot at work.|سرِ کار خیلی حرف می‌زنه.|You sit in front of a big mirror.|جلوی یه آینه‌ی بزرگ می‌شینی.|“Short, or just a little?” Snip, snip!|«کوتاه، یا فقط یه ذره؟» قیچ قیچ!
a carpenter|🪚|This person works with wood.|با چوب کار می‌کنه.|Pinocchio's father had this job.|بابای پینوکیو همین‌کاره بود.|This person makes tables and doors.|میز و در می‌سازه.
a gardener|🌷|This person's best friends are flowers.|بهترین دوست‌هاش گل‌ها هستن.|This person works outside with water and soil.|بیرون با آب و خاک کار می‌کنه.|This person looks after plants and grass.|به گل و چمن می‌رسه.
a fisherman|🎣|He gets up very early and waits a lot.|خیلی زود پا می‌شه و کلی منتظر می‌مونه.|He has a boat and a big net.|قایق و یه تورِ بزرگ داره.|He sells what he catches in the sea.|هر چی از دریا بگیره می‌فروشه.
a cashier|🧾|This person sits near the door of a shop.|نزدیکِ درِ مغازه می‌شینه.|“Do you need a bag?”|«کیسه می‌خواین؟»|You give your money to this person.|پولت رو می‌دی به این.
# shakhs|نیمه‌شب|143
a vampire|🧛|He sleeps in a box in the day.|روزها توی یه جعبه می‌خوابه.|You can't see him in the mirror.|توی آینه دیده نمی‌شه.|He has long teeth and drinks blood.|دندون‌های دراز داره و خون می‌خوره.
a mummy|🏺|It is very, very old.|خیلی خیلی قدیمیه.|It comes from Egypt.|مالِ مصره.|It is covered in white bandages.|دورش باندِ سفید پیچیده‌ان.
an alien|👽|Nobody knows if it is real.|هیچ‌کس نمی‌دونه واقعیه یا نه.|It is often green, with big eyes.|معمولاً سبزه، با چشم‌های گنده.|It comes from another planet.|از یه سیاره‌ی دیگه میاد.
a spy|🕵️|Even his wife doesn't know his job.|حتی زنش هم نمی‌دونه کارش چیه.|He has many names and passports.|کلی اسم و پاسپورت داره.|James Bond, 007|جیمز باند، ۰۰۷
a knight|🛡️|He is from old times.|مالِ قدیم‌هاست.|His clothes are made of metal.|لباسش از فلزه.|He has a horse and a sword.|اسب و شمشیر داره.
# kar|کارهای خونه|30
water the plants|🪴|Do it two or three times a week.|هفته‌ای دو سه بار انجامش بده.|Not too much, or they die.|زیادیش خرابشون می‌کنه.|The flowers are thirsty.|گل‌ها تشنه‌شونه.
charge your phone|🔋|You do it every night.|هر شب این کار رو می‌کنی.|Only 2% left!|فقط دو درصد مونده!|You need a cable and a plug.|سیم و پریز لازم داری.
feed the cat|🐈|If you don't, it won't stop crying.|اگه نکنی، ول کن نیست.|You open a small can.|یه قوطیِ کوچیک باز می‌کنی.|It says “meow” near its bowl.|کنارِ کاسه‌اش می‌گه «میو».
take a nap|😴|You do it in the afternoon.|بعدازظهر این کار رو می‌کنی.|Only twenty minutes, on the sofa.|فقط بیست دقیقه، روی مبل.|It is a short sleep.|یه خوابِ کوتاهه.
tie your shoes|👟|Children learn it when they are five or six.|بچه‌ها پنج شش سالگی یادش می‌گیرن.|If you don't, you may fall.|اگه نکنی، ممکنه بخوری زمین.|You bend down and make a bow.|خم می‌شی و پاپیون می‌زنی.
# khane|جعبه‌ابزار|33
a hammer|🔨|Thor has one.|ثور یکی داره.|Watch your fingers!|مواظبِ انگشت‌هات باش!|You hit nails with it.|باهاش میخ می‌کوبی.
scissors|✂️|They are sharp, and they have two parts.|تیزن و دو تیکه‌ان.|Rock, paper, …|سنگ، کاغذ، …|You cut paper with them.|باهاش کاغذ می‌بُری.
a ladder|🪜|Some people don't walk under it.|بعضی‌ها از زیرش رد نمی‌شن.|It has many steps, but you can carry it.|کلی پله داره، ولی می‌شه جابه‌جاش کرد.|You climb it to reach high places.|ازش می‌ری بالا تا دستت برسه.
a drill|🛠️|Your neighbor uses it on Friday morning!|همسایه‌ات جمعه‌صبح روشنش می‌کنه!|It is electric and very loud.|برقیه و خیلی پرسروصداست.|It makes holes in the wall.|دیوار رو سوراخ می‌کنه.
an iron|👔|It is hot and heavy.|داغ و سنگینه.|Don't leave it on the shirt!|روی پیراهن ولش نکن!|It makes your clothes smooth.|لباس‌هات رو صاف می‌کنه.
# heyvan|عجیب‌ها|111
a penguin|🐧|It is a bird, but it can't fly.|پرنده‌ست، ولی پرواز بلد نیست.|It lives on ice.|روی یخ زندگی می‌کنه.|It looks like it is wearing a suit.|انگار کت‌وشلوار پوشیده.
a turtle|🐢|It can live for more than 100 years.|بیشتر از صد سال عمر می‌کنه.|It is never in a hurry.|هیچ‌وقت عجله نداره.|It carries its house on its back.|خونه‌اش رو روی پشتش می‌بره.
an octopus|🐙|It lives in the sea and has no bones.|توی دریاست و استخون نداره.|It can change its color.|می‌تونه رنگش رو عوض کنه.|It has eight arms.|هشت تا دست داره.
an owl|🦉|It sleeps in the day and works at night.|روزها می‌خوابه و شب‌ها کار می‌کنه.|It can turn its head almost all the way around.|سرش رو تقریباً دورِ کامل می‌چرخونه.|It is a bird with big round eyes.|یه پرنده‌ست با چشم‌های گرد و گنده.
a parrot|🦜|It is very colorful.|خیلی رنگیه.|Pirates like to have one.|دزدهای دریایی دوستش دارن.|It is a bird that can repeat your words.|پرنده‌ایه که حرفت رو تکرار می‌کنه.
# hes|حالِ گرفته|44
nervous|😬|You have a job interview in five minutes.|پنج دقیقه‌ی دیگه مصاحبه‌ی کاری داری.|Your hands are wet, and your heart beats fast.|دست‌هات عرق کرده و قلبت تند می‌زنه.|You bite your nails.|ناخن‌هات رو می‌جوی.
jealous|😒|Your friend got a new phone, and you didn't.|دوستت گوشیِ نو خریده، تو نه.|Your smile is not real.|لبخندت واقعی نیست.|You want what they have.|چیزی که اون داره رو می‌خوای.
confused|😕|You read it three times.|سه بار خوندیش.|“Wait… what?”|«وایسا… چی؟»|You don't understand anything.|هیچی نمی‌فهمی.
lonely|🥺|It is your birthday, and nobody called.|تولدته و هیچ‌کس زنگ نزده.|The house is too quiet.|خونه زیادی ساکته.|You are by yourself, and you feel sad.|تکی و دلت گرفته.
lazy|🦥|The remote is far, so you watch a bad film.|کنترل دوره، پس همون فیلمِ بد رو می‌بینی.|You say “I'll do it tomorrow.”|می‌گی «فردا انجامش می‌دم.»|You don't like to work or move.|نه کار دوست داری، نه تکون خوردن.
# madrese|زنگِ آخر|77@3.4
take a test|📝|You studied all night for it.|کلِ شب براش درس خوندی.|No phones and no talking!|نه گوشی، نه حرف!|You answer questions, and then you get a grade.|به سؤال‌ها جواب می‌دی، بعد نمره می‌گیری.
take notes|🗒️|You do it when the teacher is talking.|وقتی معلم حرف می‌زنه این کار رو می‌کنی.|Your friend will want a copy later.|بعداً دوستت می‌خواد از روش بنویسه.|You write the important things.|چیزهای مهم رو می‌نویسی.
sharpen a pencil|✏️|You do it over the trash can.|بالای سطلِ آشغال این کار رو می‌کنی.|You turn it, and it gets shorter.|می‌چرخونیش و کوتاه‌تر می‌شه.|Now it writes well again.|حالا دوباره خوب می‌نویسه.
get a good grade|💯|Your mother puts it on the fridge.|مامانت می‌زندش روی یخچال.|You worked hard for it.|براش زحمت کشیدی.|A+! Twenty out of twenty!|بیست از بیست!
ring the bell|🔔|Everybody in school waits for it.|همه توی مدرسه منتظرشن.|Someone does it at the end of class.|یکی آخرِ کلاس این کار رو می‌کنه.|“Ding, ding!” Now go home!|«دینگ دینگ!» حالا برو خونه!
# ghaza|تند و تیز|46@4
an onion|🧅|It has many layers.|لایه‌لایه‌ست.|It is in almost every Iranian food.|تقریباً توی همه‌ی غذاهای ایرونی هست.|It makes you cry when you cut it.|موقعِ خرد کردن اشکت رو درمیاره.
garlic|🧄|It is small and white, but very strong.|کوچیک و سفیده، ولی خیلی قویه.|Don't eat it before a date!|قبل از قرار نخورش!|Vampires hate it.|خون‌آشام‌ها ازش بدشون میاد.
hot pepper|🌶️|It is red or green, and thin.|قرمز یا سبزه و باریک.|You need water after you eat it.|بعدش آب لازم داری.|Your mouth is on fire!|دهنت آتیش می‌گیره!
honey|🍯|It is sweet and never goes bad.|شیرینه و هیچ‌وقت خراب نمی‌شه.|Bears love it.|خرس‌ها عاشقشن.|Bees make it.|زنبورها درستش می‌کنن.
chewing gum|🫧|You put it in your mouth, but you don't eat it.|می‌ذاریش توی دهنت، ولی نمی‌خوریش.|Don't put it under the table!|نچسبونش زیرِ میز!|You can make a bubble with it.|باهاش می‌شه بادکنک درست کرد.
# shoghl|جلوی چشم|123@2.6
a photographer|📸|This person tells you to smile.|بهت می‌گه لبخند بزن.|This person goes to every wedding.|توی همه‌ی عروسی‌ها هست.|“Ready? One, two, three… click!”|«آماده؟ یک، دو، سه… چیلیک!»
a pilot|👨‍✈️|This person's office is very high.|دفترِ کارش خیلی بالاست.|This person wears a hat and sunglasses.|کلاه و عینک‌آفتابی داره.|This person flies airplanes.|هواپیما می‌رونه.
a magician|🎩|This person has secrets and never tells.|یه رازهایی داره و هیچ‌وقت نمی‌گه.|This person works with cards and scarves.|با کارت و دستمال کار می‌کنه.|A rabbit comes out of the hat!|یه خرگوش از کلاهش درمیاد!
a judge|⚖️|Everyone stands up when this person comes in.|وقتی میاد تو همه بلند می‌شن.|This person has a small wooden hammer.|یه چکشِ چوبیِ کوچیک داره.|This person decides who goes to prison.|تصمیم می‌گیره کی بره زندان.
a model|👗|This person walks, stops and turns.|راه می‌ره، وایمیسته و می‌چرخه.|You see this person in magazines.|توی مجله‌ها می‌بینیش.|This person wears new clothes for a show.|لباس‌های جدید رو توی شو می‌پوشه.
# safar|خوش‌گذرونی|84
go fishing|🎣|You sit for hours and say nothing.|ساعت‌ها می‌شینی و هیچی نمی‌گی.|You need a long stick and a worm.|یه چوبِ دراز و یه کرم لازم داری.|Later you say, “It was THIS big!”|بعداً می‌گی «این‌قدر بود!»
put up a tent|⛺|You do it in the forest before night.|توی جنگل، قبل از شب این کار رو می‌کنی.|There is always one extra piece!|همیشه یه تیکه اضافه میاد!|You make a small house of cloth.|یه خونه‌ی کوچیکِ پارچه‌ای درست می‌کنی.
build a sandcastle|🏖️|Children do it on the beach.|بچه‌ها لبِ دریا این کار رو می‌کنن.|You need a bucket and some water.|سطل و یه کم آب لازم داری.|Then a wave comes, and it is gone!|بعد یه موج میاد و تمام!
get sunburned|🦞|You forgot your cream at home.|کرمت رو خونه جا گذاشتی.|Now you are as red as a tomato.|حالا مثلِ گوجه قرمزی.|You stayed on the beach too long.|زیادی لبِ ساحل موندی.
look at the stars|✨|You do it at night, far from the city.|شب‌ها، دور از شهر این کار رو می‌کنی.|You lie on your back.|به پشت دراز می‌کشی.|Make a wish!|یه آرزو کن!
# irani|نوروز|31@2
jump over a fire|🔥|We do it on the last Wednesday of the year.|چهارشنبه‌ی آخرِ سال این کار رو می‌کنیم.|Be careful with your pants!|مواظبِ شلوارت باش!|You run, and the flames are under you.|می‌دوی و از روی شعله‌ها می‌پری.
paint eggs|🥚|Children do it before Nowruz.|بچه‌ها قبلِ عید این کار رو می‌کنن.|You need a brush and colors.|قلم‌مو و رنگ لازم داری.|Then they go on the Haft-sin table.|بعدش می‌رن سرِ هفت‌سین.
drink doogh|🥛|You do it with kebab.|با کباب این کار رو می‌کنی.|Then you want to sleep!|بعدش خوابت می‌گیره!|It is white, salty and made from yogurt.|سفید و شوره و از ماسته.
count your Eid money|💵|Children do it again and again.|بچه‌ها هی تکرارش می‌کنن.|The bills are new and smell good.|اسکناس‌هاش نو و خوش‌بوئن.|Grandpa gave it to you at Nowruz.|بابابزرگ عید بهت داده.
open a pistachio|🥜|You do it with your nails or your teeth.|با ناخن یا دندون این کار رو می‌کنی.|Some of them are closed and make you angry!|بعضی‌هاش بسته‌ست و اعصابت رو خرد می‌کنه!|It is a small green nut from Kerman.|یه مغزِ سبزِ کوچیکه، مالِ کرمان.
# khane|دورِ خونه|136@1
a sofa|🛋️|It is in the living room.|توی پذیراییه.|Coins and remotes disappear in it.|سکه و کنترل توش گم می‌شه.|Three people sit on it and watch TV.|سه نفر روش می‌شینن و تلویزیون می‌بینن.
a curtain|🪟|You open it in the morning and close it at night.|صبح بازش می‌کنی و شب می‌بندیش.|It is made of cloth.|از پارچه‌ست.|It covers the window.|جلوی پنجره رو می‌گیره.
a candle|🕯️|It gets shorter when it works.|هر چی کار کنه کوتاه‌تر می‌شه.|You need it when the power goes out.|وقتی برق می‌ره لازمش داری.|You blow it out on your birthday.|روزِ تولدت فوتش می‌کنی.
a toothbrush|🪥|You have one, and you never share it.|یکی داری و به هیچ‌کس نمی‌دیش.|It stands in a cup in the bathroom.|توی دستشویی، توی لیوان وایساده.|You use it with paste, morning and night.|صبح و شب با خمیر لازمش داری.
a remote control|📺|Families fight over it.|خانواده‌ها سرش دعوا می‌کنن.|It has many buttons.|کلی دکمه داره.|You change the channel with it.|باهاش کانال رو عوض می‌کنی.
# shakhs|تکون نمی‌خورن!|60
a statue|🗿|Birds sit on its head.|پرنده‌ها روی سرش می‌شینن.|It is made of stone or metal.|از سنگ یا فلزه.|It looks like a person, but it never moves.|شبیهِ آدمه، ولی تکون نمی‌خوره.
a snowman|⛄|He is afraid of the sun.|از آفتاب می‌ترسه.|He has a carrot nose.|دماغش هویجه.|Children make him in winter.|بچه‌ها زمستون درستش می‌کنن.
a scarecrow|🌾|He stands in a field all year.|کلِ سال توی مزرعه وایساده.|He wears old clothes and a hat.|لباسِ کهنه و کلاه داره.|Birds are afraid of him.|پرنده‌ها ازش می‌ترسن.
a mermaid|🧜‍♀️|She has long hair and sings.|موهای بلند داره و آواز می‌خونه.|She lives under the sea.|زیرِ دریا زندگی می‌کنه.|She is half woman, half fish.|نصفش زنه، نصفش ماهی.
a genie|🧞|He sleeps for a thousand years.|هزار سال می‌خوابه.|He lives in a lamp.|توی چراغ زندگی می‌کنه.|He gives you three wishes.|سه تا آرزوت رو برآورده می‌کنه.
# phrasal|دوتیکه‌ها|137@1.2
throw away|🗑️|You do it with old and broken things.|با چیزهای کهنه و شکسته این کار رو می‌کنی.|Your mother never lets you do it!|مامانت هیچ‌وقت نمی‌ذاره این کار رو بکنی!|Put it in the trash.|بندازش توی آشغال.
look for|🔍|You lost your keys.|کلیدت رو گم کردی.|You check under the sofa and in your bag.|زیرِ مبل و توی کیفت رو می‌گردی.|You try to find something.|سعی می‌کنی یه چیزی رو پیدا کنی.
hurry up|🏃|We are late!|دیرمون شده!|The taxi is outside.|تاکسی دمِ دره.|Be quick! Go faster!|زود باش! تندتر!
try on|👗|You do it in a shop, before you pay.|توی مغازه قبل از پول دادن این کار رو می‌کنی.|“Is this too small for me?”|«این برام کوچیک نیست؟»|You wear it for a minute, in front of a mirror.|یه دقیقه می‌پوشیش، جلوی آینه.
give back|↩️|You do it with your friend's book.|با کتابِ دوستت این کار رو می‌کنی.|Some people forget to do it!|بعضی‌ها یادشون می‌ره!|It isn't yours, so you return it.|مالِ تو نیست، پس برش می‌گردونی.
# estelah|اصطلاح‌های راحت|117
piece of cake|🍰|We say it about a very easy thing.|درباره‌ی یه چیزِ خیلی راحت می‌گیم.|“The test was a …!”|«امتحان … بود!»|It is sweet, with candles on top.|شیرینه و روش شمع می‌ذارن.
time flies|⏳|We say it when the weekend is over.|وقتی تعطیلات تموم شد می‌گیم.|Your baby brother is 20 now!|داداش‌کوچولوت الان بیست‌سالشه!|The clock has wings.|ساعت بال درآورده.
give me a hand|🤝|You say it when a box is too heavy.|وقتی جعبه خیلی سنگینه می‌گی.|It means “help me”.|یعنی «کمکم کن».|You don't really want their fingers!|واقعاً انگشت‌هاش رو نمی‌خوای!
I'm all ears|👂|You say it when you want to hear a story.|وقتی می‌خوای یه ماجرا رو بشنوی می‌گی.|It means “I'm listening”.|یعنی «دارم گوش می‌دم».|You have two, but now your whole body is…|دو تا داری، ولی الان کلِ بدنت…
sleep like a log|🪵|The phone rang ten times, and you didn't hear it.|گوشی ده بار زنگ خورد، نشنیدی.|You don't move until morning.|تا صبح تکون نمی‌خوری.|In bed, you are just a piece of wood.|مثلِ یه تیکه چوب توی تختی.
`;
const KLID2 = `
# heyvan|کمیاب‌ها|110@4
a hedgehog|🦔|It turns into a ball when it is afraid.|وقتی می‌ترسه خودش رو گلوله می‌کنه.|It comes out at night to eat insects.|شب‌ها میاد بیرون حشره بخوره.|Its back is full of needles. Sonic is one.|پشتش پر از سوزنه. سونیک هم یکی‌شونه.
a sloth|🦥|It comes down from its tree once a week.|هفته‌ای یه بار از درختش میاد پایین.|It always looks like it is smiling.|انگار همیشه داره لبخند می‌زنه.|It is the slowest animal in the world.|کندترین حیوونِ دنیاست.
an ostrich|🪶|Its eye is bigger than its brain.|چشمش از مغزش بزرگ‌تره.|It can run faster than a cyclist.|از دوچرخه‌سوار تندتر می‌دوه.|It is the biggest bird, but it can't fly.|بزرگ‌ترین پرنده‌ست، ولی پرواز بلد نیست.
a jellyfish|🪼|It has no brain, no heart and no bones.|نه مغز داره، نه قلب، نه استخون.|It looks like a soft umbrella in the water.|مثلِ یه چترِ نرمه توی آب.|If you touch it, it burns your skin.|بهش دست بزنی، پوستت می‌سوزه.
a flamingo|🦩|It often stands on one leg.|معمولاً روی یه پا وایمیسته.|Its color comes from the shrimps it eats.|رنگش از میگوهاییه که می‌خوره.|It is a tall pink bird.|یه پرنده‌ی قدبلندِ صورتیه.
# ghaza|شبِ یلدا|107@5
pomegranate|🔴|Your fingers turn red when you open it.|بازش کنی انگشت‌هات قرمز می‌شه.|Iran grows some of the best ones, in Saveh.|بهترین‌هاش مالِ ساوه‌ست.|It is full of hundreds of small red seeds.|پر از صدها دونه‌ی ریزِ قرمزه.
sunflower seeds|🌻|You can't stop after you start.|شروع کنی، دیگه نمی‌تونی ول کنی.|You leave a mountain of shells.|یه کوه پوست به جا می‌ذاری.|Van Gogh painted the big yellow plant.|ون‌گوگ گلِ زردِ بزرگش رو کشیده.
walnuts|🌰|They look like a small brain.|شبیهِ یه مغزِ کوچیکن.|You need them for fesenjan.|برای فسنجون لازمشون داری.|You break the hard shell to eat them.|پوستِ سفتش رو می‌شکنی تا بخوریش.
pickles|🥒|They stay in a jar for months.|ماه‌ها توی شیشه می‌مونن.|They are in every sausage sandwich.|توی هر ساندویچِ سوسیسی هستن.|They are vegetables in vinegar and salt.|سبزیجاتی‌ان توی سرکه و نمک.
barbecue|🍖|The neighbors can smell it.|همسایه‌ها بوش رو می‌فهمن.|Iranians do it in every park on Friday.|ایرونی‌ها جمعه‌ها توی هر پارکی راهش می‌ندازن.|Meat over hot coals, outside.|گوشت روی زغالِ داغ، توی هوای آزاد.
# hes|دلِ پر|43
homesick|🏡|You live abroad and miss your mother's food.|خارج زندگی می‌کنی و دلت غذای مامانت رو می‌خواد.|You look at old photos of your street.|عکس‌های قدیمیِ کوچه‌تون رو نگاه می‌کنی.|You want to go back to your family.|دلت می‌خواد برگردی پیشِ خانواده‌ات.
heartbroken|💔|You listen to sad songs all night.|کلِ شب آهنگِ غمگین گوش می‌دی.|Even ice cream doesn't help.|حتی بستنی هم فایده نداره.|The person you love left you.|کسی که دوستش داری ولت کرده.
guilty|😔|You ate your brother's cake, and he is looking for it.|کیکِ داداشت رو خوردی و داره دنبالش می‌گرده.|You can't look into anyone's eyes.|نمی‌تونی توی چشمِ کسی نگاه کنی.|You know that you did something wrong.|می‌دونی که کارِ بدی کردی.
grateful|🙏|A stranger found your wallet and brought it back.|یه غریبه کیفِ پولت رو پیدا کرد و آورد.|You don't know how to pay them back.|نمی‌دونی چطوری جبران کنی.|You want to say “thank you” a thousand times.|می‌خوای هزار بار بگی «ممنون».
hopeful|🌅|The doctor says there is a good chance.|دکتر می‌گه شانسِ خوبی هست.|Things are bad, but you see a small light.|اوضاع خرابه، ولی یه نورِ کوچیک می‌بینی.|You believe tomorrow will be better.|باور داری فردا بهتر می‌شه.
# shoghl|جون‌برکف‌ها|120@3
a surgeon|🏥|This person's hands must never shake.|دستش هیچ‌وقت نباید بلرزه.|This person wears a mask, gloves and green clothes.|ماسک و دستکش و لباسِ سبز داره.|This person operates on people.|مردم رو عمل می‌کنه.
an astronaut|👨‍🚀|This person's food floats in the air.|غذاش توی هوا معلقه.|This person trains for years for one trip.|برای یه سفر سال‌ها تمرین می‌کنه.|Neil Armstrong walked on the Moon.|نیل آرمسترانگ روی ماه راه رفت.
a lifeguard|🛟|This person sits on a high chair all summer.|کلِ تابستون روی یه صندلیِ بلند می‌شینه.|This person has a whistle and very good eyes.|سوت داره و چشم‌های تیز.|This person jumps in if you are drowning.|اگه داری غرق می‌شی می‌پره تو آب.
a detective|🔎|This person notices what others don't.|چیزهایی رو می‌بینه که بقیه نمی‌بینن.|“Where were you last night at nine?”|«دیشب ساعتِ نُه کجا بودی؟»|Sherlock Holmes|شرلوک هولمز
a stuntman|🎬|You see him in films, but never his face.|توی فیلم‌ها می‌بینیش، ولی صورتش رو نه.|He falls from buildings for money.|برای پول از ساختمون می‌افته.|He does the dangerous scenes for the actor.|صحنه‌های خطرناک رو جای بازیگر بازی می‌کنه.
# khane|گوشه‌کنار|134@1
a smoke alarm|🚨|You forget it is there until it screams.|یادت می‌ره هست، تا وقتی جیغ بزنه.|It is on the ceiling.|روی سقفه.|It goes off when your toast burns.|وقتی نونت می‌سوزه صداش درمیاد.
a light switch|🔘|You look for it in the dark with your hand.|توی تاریکی با دست دنبالش می‌گردی.|It is on the wall, near the door.|روی دیواره، نزدیکِ در.|Click! Now you can see.|تِق! حالا می‌بینی.
a doorbell|🔔|Children push it and run away.|بچه‌ها می‌زننش و در می‌رن.|The dog goes crazy when it hears it.|سگه وقتی می‌شنوه دیوونه می‌شه.|Ding-dong! Someone is here.|دینگ‌دونگ! یکی اومده.
a plug|🔌|Americans and Iranians have different ones.|مالِ آمریکایی‌ها با مالِ ما فرق داره.|It has two or three metal legs.|دو سه تا پایه‌ی فلزی داره.|You push it into the wall to get electricity.|می‌زنیش به دیوار تا برق بیاد.
a leaking tap|💧|It keeps you awake at night.|شب‌ها نمی‌ذاره بخوابی.|Drip… drip… drip…|چیک… چیک… چیک…|It is closed, but water still comes out.|بسته‌ست، ولی بازم آب میاد.
# phrasal|دوتیکه‌های سخت|139@1
break down|🚗|It always happens far from the city.|همیشه دور از شهر پیش میاد.|There is smoke, and then silence.|دود می‌کنه، بعد ساکت می‌شه.|Your car stops working on the road.|ماشینت وسطِ راه از کار می‌افته.
give up|🏳️|Champions never do it.|قهرمان‌ها هیچ‌وقت این کار رو نمی‌کنن.|People do it with smoking, too.|سیگار رو هم همین‌جوری می‌ذارن کنار.|“It's too hard. I don't want to try anymore.”|«خیلی سخته. دیگه نمی‌خوام تلاش کنم.»
show off|😎|He leaves his new car key on the table.|سوئیچِ ماشینِ نوش رو می‌ذاره روی میز.|Everybody must see the new watch.|همه باید ساعتِ جدیدش رو ببینن.|You want people to say “wow”.|می‌خوای همه بگن «اوه!».
run out of|⛽|It happens with milk, money and patience.|با شیر و پول و حوصله پیش میاد.|The box is empty.|جعبه خالیه.|There was a little. Now there is nothing left.|یه کم مونده بود. حالا هیچی نمونده.
look after|👶|Babysitters do it for money.|پرستارِ بچه برای پول این کار رو می‌کنه.|My neighbor does it with my cat when I travel.|وقتی سفرم، همسایه با گربه‌ام این کار رو می‌کنه.|It means “take care of”.|یعنی «مراقبت کردن از».
# safar|فرودگاه|56@1.4
go through airport security|🛂|You take off your belt and your watch.|کمربند و ساعتت رو درمیاری.|No water and no scissors in your bag!|نه آب، نه قیچی توی کیفت!|You walk under a machine. Beep!|از زیرِ یه دستگاه رد می‌شی. بیب!
fasten your seat belt|💺|A small light tells you to do it.|یه چراغِ کوچیک بهت می‌گه این کار رو بکنی.|Click! It can save your life.|تِق! می‌تونه جونت رو نجات بده.|You do it before the plane takes off.|قبل از بلند شدنِ هواپیما این کار رو می‌کنی.
airplane turbulence|🌪️|Your coffee jumps out of the cup.|قهوه‌ات از لیوان می‌پره بیرون.|Everyone holds the seat and prays.|همه صندلی رو می‌چسبن و دعا می‌کنن.|You are in the sky, and everything shakes.|توی آسمونی و همه‌چی می‌لرزه.
jet lag|🥱|It is 3 a.m. and you want lunch.|سه‌ی صبحه و دلت ناهار می‌خواد.|You flew from Tehran to New York yesterday.|دیروز از تهران رفتی نیویورک.|Your body is still in the old time zone.|بدنت هنوز به ساعتِ قبلیه.
lose your passport|😱|Your heart stops for a second.|یه لحظه قلبت وایمیسته.|Now you have to go to the embassy.|حالا باید بری سفارت.|You can't find the small book you need to travel.|دفترچه‌ای که برای سفر لازمه پیدا نمی‌شه.
# shakhs|چه آدمی!|28
an invisible man|🕶️|He goes to the cinema for free.|سینما رو مجانی می‌ره.|You see his hat and glasses, but not his face.|کلاه و عینکش رو می‌بینی، صورتش رو نه.|Nobody can see him.|هیچ‌کس نمی‌بیندش.
a spoiled child|🧸|“I want it! I want it NOW!”|«می‌خوامش! همین الان می‌خوامش!»|This person cries on the floor of the shop.|کفِ مغازه می‌خوابه و گریه می‌کنه.|The parents always say yes.|مامان‌باباش همیشه می‌گن باشه.
a know-it-all|🤓|This person corrects your grammar at parties.|توی مهمونی گرامرت رو درست می‌کنه.|This person never says “I'm not sure”.|هیچ‌وقت نمی‌گه «مطمئن نیستم».|This person thinks they have every answer.|فکر می‌کنه جوابِ همه‌چی رو داره.
a nosy aunt|👀|“How much do you earn? When will you marry?”|«چقدر درمیاری؟ کی ازدواج می‌کنی؟»|She opens every door in your house.|همه‌ی درهای خونه‌ات رو باز می‌کنه.|Your mother's sister wants to know everything.|خواهرِ مامانت می‌خواد از همه‌چی سر دربیاره.
a grumpy neighbor|😠|He keeps your ball when it falls in his yard.|توپت بیفته توی حیاطش، پسش نمی‌ده.|He knocks on the wall when you laugh.|وقتی می‌خندی می‌کوبه به دیوار.|He lives next door, always in a bad mood.|دیواربه‌دیوارته و همیشه بداخلاقه.
# heyvan|خاص‌ها|112@.35
a gorilla|🦍|It is very strong, but it only eats plants.|خیلی قویه، ولی فقط گیاه می‌خوره.|It hits its chest with its hands.|با دست می‌کوبه روی سینه‌اش.|King Kong is one.|کینگ‌کونگ یکی از همین‌هاست.
a bat|🦇|It sleeps upside down.|سروته می‌خوابه.|It finds its way with sound, not light.|راهش رو با صدا پیدا می‌کنه، نه نور.|It flies, but it is not a bird. It lives in caves.|پرواز می‌کنه ولی پرنده نیست. توی غاره.
a snail|🐌|It leaves a wet line behind it.|پشتِ سرش یه خطِ خیس می‌ذاره.|You see it in the garden after the rain.|بعدِ بارون توی باغچه می‌بینیش.|It is very slow and carries its shell.|خیلی کنده و صدفش رو می‌بره.
a dinosaur|🦖|You can only see its bones in a museum.|فقط استخون‌هاش رو توی موزه می‌بینی.|It disappeared 66 million years ago.|۶۶ میلیون سال پیش ناپدید شد.|T-Rex is the most famous one.|تی‌رکس معروف‌ترینشونه.
a seal|🦭|It is slow on land, but great in water.|روی خشکی کنده، توی آب عالی.|It lives on ice, and polar bears hunt it.|روی یخه و خرس‌های قطبی شکارش می‌کنن.|In shows, it balances a ball on its nose.|توی نمایش‌ها توپ رو روی دماغش نگه می‌داره.
# estelah|اصطلاحِ ناب ۱|67@2
spill the beans|🫘|It was a surprise party. Now it isn't.|قرار بود سورپرایز باشه. دیگه نیست.|It means “tell the secret”.|یعنی «راز رو لو دادن».|Small brown food falls on the floor.|یه خوراکیِ ریزِ قهوه‌ای می‌ریزه زمین.
hold your horses|🐎|You are going too fast.|داری زیادی تند می‌ری.|It means “wait a minute”.|یعنی «یه دقیقه صبر کن».|A cowboy stops his animals.|یه کابوی حیوون‌هاش رو نگه می‌داره.
hit the road|🛣️|The bags are in the car.|کیف‌ها توی ماشینه.|It means “start the trip”.|یعنی «راه افتادن».|Don't really punch the street!|واقعاً به خیابون مشت نزن!
hit the sack|🛏️|You are very tired, and it is midnight.|خیلی خسته‌ای و نصفِ شبه.|It means “go to bed”.|یعنی «رفتن توی رختخواب».|You punch a big bag.|به یه کیسه‌ی گنده مشت می‌زنی.
under the weather|🤧|You say it on the phone to your boss.|صبح پای تلفن به رئیست می‌گی.|It means “a little sick”.|یعنی «یه کم مریض».|Rain, clouds, wind… and you are below them.|بارون، ابر، باد… و تو زیرشونی.
# ghaza|رستوران|48
lobster|🦞|It was food for poor people 200 years ago.|دویست سال پیش غذای فقیرها بود.|It turns red when you cook it.|بپزیش قرمز می‌شه.|It is an expensive sea animal with two big claws.|یه حیوونِ گرونِ دریاییه با دو تا چنگالِ بزرگ.
sushi|🍣|Some people are afraid to try it.|بعضی‌ها می‌ترسن امتحانش کنن.|You eat it with two sticks and green paste.|با دو تا چوب و خمیرِ سبز می‌خوریش.|It is rice and raw fish from Japan.|برنج و ماهیِ خامه، مالِ ژاپن.
cotton candy|🍭|It looks like a pink cloud on a stick.|مثلِ یه ابرِ صورتی روی چوبه.|You buy it at the amusement park.|توی شهربازی می‌خریش.|It is only sugar and air, and it is very sticky.|فقط شکر و هواست و خیلی می‌چسبه.
whipped cream|🍓|It comes in a can, like a spray.|مثلِ اسپری توی قوطیه.|It sits on top of coffee and strawberries.|می‌شینه روی قهوه و توت‌فرنگی.|It is white, light and sweet, and made from milk.|سفید و سبک و شیرینه و از شیره.
fried eggs|🍳|Students live on them.|دانشجوها با همین زنده‌ان.|They are ready in three minutes.|سه‌دقیقه‌ای آماده‌ست.|They look like two yellow suns in a pan.|مثلِ دو تا خورشیدِ زردن توی تابه.
# varzesh|هیجانی|129@2
surf|🏄|You wait for the perfect one, then stand up.|منتظرِ بهترینش می‌مونی، بعد بلند می‌شی.|People do it in Hawaii and Chabahar.|توی هاوایی و چابهار این کار رو می‌کنن.|You ride the waves on a board.|روی تخته سوارِ موج می‌شی.
skydive|🪂|You pay a lot to be scared for one minute.|کلی پول می‌دی تا یه دقیقه بترسی.|Don't forget to pull the string!|یادت نره نخ رو بکشی!|You jump out of a plane.|از هواپیما می‌پری بیرون.
play chess|♟️|It is a war without noise.|یه جنگِ بی‌سروصداست.|Two people think for hours and don't move.|دو نفر ساعت‌ها فکر می‌کنن و تکون نمی‌خورن.|Checkmate!|کیش و مات!
take a penalty kick|🥅|One player against one keeper.|یه بازیکن، یه دروازه‌بان.|The whole country holds its breath.|کلِ کشور نفسش رو حبس می‌کنه.|From 11 meters: left or right?|از یازده‌متری: چپ یا راست؟
get a red card|🟥|It can happen after two yellows.|بعدِ دو تا زرد هم پیش میاد.|Zidane, World Cup final, 2006|زیدان، فینالِ جامِ جهانیِ ۲۰۰۶|The referee sends you off the field.|داور از زمین بیرونت می‌کنه.
# shoghl|کاربلدها|125@3
a tailor|🧵|This person knows the size of your arms.|اندازه‌ی دستت رو بلده.|This person has a tape around the neck.|متر دورِ گردنشه.|This person makes suits.|کت‌وشلوار می‌دوزه.
a plumber|🚰|You call this person when the floor is wet.|وقتی کفِ خونه خیس شد زنگ می‌زنی بهش.|Super Mario has this job.|سوپرماریو همین‌کاره‌ست.|This person fixes pipes and toilets.|لوله و توالت درست می‌کنه.
a referee|🟨|Half the people are always angry with this person.|همیشه نصفِ مردم از دستش عصبانی‌ان.|This person runs, but never kicks the ball.|می‌دوه، ولی به توپ نمی‌زنه.|Yellow card! Red card!|کارتِ زرد! کارتِ قرمز!
a beekeeper|🐝|This person wears a white suit and a net on the face.|لباسِ سفید و تورِ صورت داره.|This person calms thousands of workers with smoke.|با دود هزاران کارگرش رو آروم می‌کنه.|This person sells honey.|عسل می‌فروشه.
an archaeologist|🏺|This person works with a small brush, very slowly.|با یه قلم‌موی کوچیک، خیلی یواش کار می‌کنه.|This person loves broken pots.|عاشقِ کوزه‌های شکسته‌ست.|This person digs up old cities. Indiana Jones!|شهرهای قدیمی رو از خاک درمیاره. ایندیانا جونز!
# phrasal|دوتیکه‌های سخت‌تر|14@2.8
work out|🏋️|People promise to do it in January.|مردم اولِ سال قولش رو می‌دن.|You need sports clothes and a bottle of water.|لباسِ ورزشی و یه بطری آب لازم داری.|You do it at the gym.|توی باشگاه این کار رو می‌کنی.
put off|📅|“I'll start on Saturday.”|«از شنبه شروع می‌کنم.»|Lazy people are very good at it.|تنبل‌ها توش استادن.|You move it to another day.|می‌ندازیش برای یه روزِ دیگه.
tell off|☝️|Your mother does it when your shoes are dirty.|مامانت وقتی کفشت کثیفه این کار رو می‌کنه.|My teacher did it to me because I was late.|معلمم چون دیر رسیدم این کار رو باهام کرد.|You speak angrily to someone who did something wrong.|با کسی که کارِ بدی کرده با عصبانیت حرف می‌زنی.
make up|💐|First you fight, then you do this.|اول دعوا می‌کنین، بعد این.|Flowers can help.|گل هم کمک می‌کنه.|“I'm sorry.” “Me too.” Friends again!|«ببخشید.» «منم همین‌طور.» دوباره دوست!
get over|🌤️|It takes time after a sad goodbye.|بعدِ یه خداحافظیِ غمگین زمان می‌بره.|You do it with a cold or a bad day, too.|با سرماخوردگی یا یه روزِ بد هم می‌شه.|You feel better and you move on.|حالت بهتر می‌شه و رد می‌شی.
# irani|تعارف|5@1.6
refuse food politely|🙅|You do it three times, then you say yes.|سه بار این کار رو می‌کنی، بعد می‌گی باشه.|Your stomach says yes, but your mouth says no.|شکمت می‌گه آره، دهنت می‌گه نه.|“No, thank you. I just ate!”|«نه ممنون، تازه خوردم!»
burn wild rue|🧿|We do it against the evil eye.|برای چشم‌زخم این کار رو می‌کنیم.|Small seeds on the fire: pop, pop!|دونه‌های ریز روی آتیش: ترق تروق!|Smoke goes around your head.|دودش رو دورِ سرت می‌چرخونن.
kiss on both cheeks|😘|Left, right… and sometimes left again!|چپ، راست… گاهی هم دوباره چپ!|Iranians do it to say hello.|ایرونی‌ها برای سلام کردن این کار رو می‌کنن.|Now there is lipstick on your face.|حالا صورتت رژِ لبیه.
nap after lunch|😴|All of Iran is quiet from two to four.|از دو تا چهار کلِ ایران ساکته.|Your father does it in front of the TV.|بابات جلوی تلویزیون این کار رو می‌کنه.|Rice and kebab make your eyes heavy.|چلوکباب پلک‌هات رو سنگین می‌کنه.
pretend you're not home|🚪|You turn off the TV and don't move.|تلویزیون رو خاموش می‌کنی و تکون نمی‌خوری.|The bell rings again and again.|هی زنگِ در رو می‌زنن.|“Shhh! Maybe they will go away.”|«هیس! شاید برن.»
# hes|اعصاب ندارم|42@3.2
suspicious|🤨|Your friend is being too nice today.|دوستت امروز زیادی مهربونه.|“Hmm… what did you do?”|«هوم… چی‌کار کردی؟»|You don't trust this person.|به این آدم اعتماد نداری.
impatient|😤|You press the elevator button ten times.|دکمه‌ی آسانسور رو ده بار می‌زنی.|You shout at the microwave: “Come on!”|سرِ مایکروویو داد می‌زنی «زود باش!»|You hate waiting.|از منتظر موندن متنفری.
annoyed|🙄|Someone is chewing loudly next to you.|یکی بغلت داره ملچ‌ملوچ می‌کنه.|You are not very angry, just a little.|خیلی عصبانی نیستی، فقط یه کم.|You roll your eyes.|چشم‌هات رو می‌چرخونی.
overwhelmed|🤯|Three exams, a sick child and a broken car.|سه تا امتحان، بچه‌ی مریض، ماشینِ خراب.|You don't know where to start.|نمی‌دونی از کجا شروع کنی.|It is too much for you.|دیگه از توانت بیرونه.
exhausted|😩|You moved to a new house today.|امروز اسباب‌کشی داشتی.|You fall asleep with your shoes on.|با کفش خوابت می‌بره.|It is more than “tired”. You have no energy left.|از «خسته» بیشتره. هیچ انرژی‌ای نمونده.
# khane|انباری|142@3
a tape measure|📏|It is longer than it looks.|از چیزی که به نظر میاد درازتره.|It jumps back into its box.|خودش می‌پره توی جعبه‌اش.|You use it before you buy a sofa.|قبل از خریدنِ مبل لازمش داری.
a mousetrap|🪤|It works only once a night.|شبی فقط یه بار کار می‌کنه.|There is cheese on it. Don't touch!|روش پنیره. دست نزن!|Snap! Poor Jerry!|تَق! بیچاره جری!
a fly swatter|🪰|Your grandmother is a champion with it.|مامان‌بزرگت قهرمانشه.|It looks like a flat plastic hand.|مثلِ یه دستِ صافِ پلاستیکیه.|You kill noisy insects with it.|باهاش حشره‌های وزوزو رو می‌کشی.
a typewriter|📃|Authors loved it before computers.|نویسنده‌ها قبل از کامپیوتر عاشقش بودن.|If you make a mistake, start again!|اگه اشتباه کنی، از اول!|Clack, clack, ding! It prints letters on paper.|تق تق دینگ! حرف‌ها رو می‌زنه روی کاغذ.
a magnet|🧲|One side loves you, the other side hates you.|یه طرفش می‌چسبه، اون یکی طرفش در می‌ره.|You bring one home from every trip.|از هر سفری یکی میاری خونه.|It pulls metal and sticks to the fridge.|آهن رو می‌کشه و به یخچال می‌چسبه.
# estelah|اصطلاحِ ناب ۲|122@.8
cost an arm and a leg|💸|We say it about a new iPhone.|درباره‌ی آیفونِ نو می‌گیم.|It means “be very expensive”.|یعنی «خیلی گرون بودن».|You pay with two parts of your body.|با دو تا از اعضای بدنت پولش رو می‌دی.
once in a blue moon|🌕|My brother cleans his room like this.|داداشم اتاقش رو این‌جوری تمیز می‌کنه.|It means “very rarely”.|یعنی «سالی یه بار».|Look at the night sky. What color is it?|آسمونِ شب رو نگاه کن. چه رنگیه؟
on cloud nine|☁️|She said yes!|بله رو گفت!|It means “very, very happy”.|یعنی «خیلی خیلی خوشحال».|You are in the sky, between eight and ten.|توی آسمونی، بینِ هشت و ده.
pull someone's leg|🦵|“You won a million dollars!” “Really?” “No!”|«یه میلیون دلار بردی!» «جدی؟» «نه!»|It means “joke with somebody”.|یعنی «سرِ کار گذاشتنِ یکی».|You take a person's foot and…|پای یکی رو می‌گیری و…
cry over spilled milk|🥛|The vase is broken. It's too late now.|گلدون شکسته. دیگه دیره.|Be sad about something you can't change.|غصه خوردن برای چیزی که عوض نمی‌شه.|The glass fell, and the floor is white.|لیوان افتاد و زمین سفید شد.
# safar|جاده|24
stuck in traffic|🚦|You left early, but you are still late.|زود راه افتادی، ولی بازم دیرت شده.|People sell you flowers and water here.|این‌جا گل و آب بهت می‌فروشن.|Hemmat highway at six p.m.|اتوبانِ همت، شیشِ عصر
get a speeding ticket|📸|A camera took your photo, but not for Instagram.|دوربین ازت عکس گرفت، ولی نه برای اینستا.|Now you must pay.|حالا باید پول بدی.|You were driving 150 in a 110 zone.|جای ۱۱۰ تا داشتی ۱۵۰ تا می‌رفتی.
hitchhike|👍|It is cheap, but it can be dangerous.|ارزونه، ولی ممکنه خطرناک باشه.|You meet strangers this way.|این‌جوری با غریبه‌ها آشنا می‌شی.|You stand by the road with your thumb up.|کنارِ جاده شستت رو بالا می‌گیری.
get carsick|🤢|Don't look at your phone on the Chalus road!|توی جاده‌چالوس گوشیت رو نگاه نکن!|“Stop, please. Now!”|«نگه دار، لطفاً. همین الان!»|Your stomach feels bad on a road with many turns.|توی جاده‌ی پرپیچ حالِ دلت بد می‌شه.
take the wrong bus|🚌|You were looking at your phone.|سرت توی گوشی بود.|“Wait… this isn't my street!”|«وایسا… این‌جا که محله‌ی ما نیست!»|You wanted number 5, but you are on number 15.|شماره‌ی ۵ می‌خواستی، سوارِ ۱۵ شدی.
# madrese|شبِ امتحان|75@1
cheat on a test|🤫|You write small letters on your hand.|ریزریز روی دستت می‌نویسی.|If the teacher sees you, you get zero.|معلم ببینه، صفر می‌گیری.|You look at your friend's answers.|جواب‌های دوستت رو نگاه می‌کنی.
daydream|💭|Your body is in class, but your mind is in Bali.|بدنت سرِ کلاسه، ولی فکرت توی بالی.|The teacher asks you something. “Huh?”|معلم یه چیزی می‌پرسه. «ها؟»|You look out of the window and imagine things.|از پنجره بیرون رو نگاه می‌کنی و خیال می‌بافی.
pull an all-nighter|🌙|You need coffee, a lot of it.|قهوه لازم داری، کلی.|You see the sun come up with your book open.|کتاب‌به‌دست طلوعِ آفتاب رو می‌بینی.|You stay awake until morning to study.|تا صبح بیدار می‌مونی درس می‌خونی.
learn by heart|🧠|Actors do it with their lines.|بازیگرها با دیالوگ‌هاشون این کار رو می‌کنن.|You repeat it until you don't need the paper.|این‌قدر تکرار می‌کنی تا کاغذ لازم نشه.|It means “memorize”.|یعنی «حفظ کردن».
graduate|🎓|Your parents cry and take photos.|مامان‌بابات گریه می‌کنن و عکس می‌گیرن.|You throw your hat in the air.|کلاهت رو می‌ندازی هوا.|You finish university.|دانشگاه رو تموم می‌کنی.
# shoghl|با مردم|124@1
a flight attendant|🛫|Breakfast in Tehran, lunch in Dubai. Every day!|صبحونه تهرانه، ناهار دبی.|This person shows you the exits with both hands.|با دو دست درهای خروج رو نشونت می‌ده.|“Chicken or fish?” says this person in the plane.|توی هواپیما می‌گه «مرغ یا ماهی؟»
a fortune teller|🔮|This person says you will travel soon.|می‌گه به‌زودی می‌ری سفر.|This person looks into your coffee cup.|توی فنجونِ قهوه‌ات رو نگاه می‌کنه.|This person says they can see your future.|می‌گه آینده‌ات رو می‌بینه.
a news reporter|🎙️|This person stands in a storm to say there is a storm.|توی توفان وایمیسته تا بگه توفانه.|This person asks politicians hard questions.|از سیاستمدارها سؤالِ سخت می‌پرسه.|“Back to you in the studio!”|«برمی‌گردیم به استودیو!»
a real estate agent|🏠|This person calls every small room “cozy”.|به هر اتاقِ کوچیکی می‌گه «دنج».|This person has a hundred keys.|صد تا کلید داره.|This person helps you rent or buy a house.|کمکت می‌کنه خونه اجاره کنی یا بخری.
an orchestra conductor|🎼|This person makes no sound, but leads the music.|خودش صدایی درنمیاره، ولی آهنگ رو رهبری می‌کنه.|This person's back is to the audience.|پشتش به تماشاچی‌هاست.|This person waves a thin stick in front of violins.|جلوی ویولن‌ها یه چوبِ باریک تکون می‌ده.
# gir|ضایع شدم|70@1.5
text the wrong person|📱|You feel cold and hot at the same time.|همزمان یخ می‌کنی و داغ می‌شی.|You try to delete it before they read it.|سعی می‌کنی قبل از خوندنش پاکش کنی.|You wrote “I love you” to your boss.|برای رئیست نوشتی «دوستت دارم».
laugh at the wrong time|🤭|The more you stop it, the worse it gets.|هر چی جلوش رو بگیری، بدتر می‌شه.|Everybody is serious, and they all look at you.|همه جدی‌ان و نگاهت می‌کنن.|Ha ha ha… in the middle of a funeral.|هاهاها… وسطِ مجلسِ ختم.
push a door that says pull|🚪|People in the café are watching you.|آدم‌های کافه دارن نگاهت می‌کنن.|You try harder, but it doesn't open.|زورِ بیشتری می‌زنی، ولی باز نمی‌شه.|Read the sign!|تابلوش رو بخون!
hold in a sneeze|🤧|Your eyes are full of water.|چشم‌هات پر از اشکه.|You press your nose with a finger.|با انگشت دماغت رو فشار می‌دی.|Ah… ah… no, not in the library!|هَپـ… هَپـ… نه، توی کتابخونه نه!
look busy when the boss comes|💻|Your fingers start to type very fast.|انگشت‌هات یهو تند تند تایپ می‌کنن.|You close the game and open Excel.|بازی رو می‌بندی و اکسل رو باز می‌کنی.|Quick! The manager is here!|زود باش! مدیر اومد!
# phrasal|دوتیکه‌های ناب|140@1.2
look forward to|🤗|You do it all week because of Friday.|کلِ هفته به خاطرِ جمعه این کار رو می‌کنی.|You write it at the end of an email.|آخرِ ایمیل می‌نویسیش.|You are happy about something in the future.|برای یه چیزی توی آینده ذوق داری.
get away|💨|The police came, but it was too late.|پلیس اومد، ولی دیر شده بود.|Jerry always does it, and Tom is angry.|جری همیشه این کار رو می‌کنه و تام عصبانیه.|You escape.|فرار می‌کنی.
freak out|😱|There is a cockroach in your shoe.|یه سوسک توی کفشته.|“Oh my God! Oh my God!”|«وای خدا! وای خدا!»|You lose control because you are very scared.|از ترس کنترلت رو از دست می‌دی.
dress up|🤵|You do it for a wedding.|برای عروسی این کار رو می‌کنی.|No jeans, please!|شلوارِ جین نه، لطفاً!|You wear your best clothes.|بهترین لباست رو می‌پوشی.
zip up|🧥|You forgot to do it, and everyone is laughing.|یادت رفته این کار رو بکنی و همه می‌خندن.|Jackets, jeans and bags need it.|کاپشن و جین و کیف لازمش دارن.|It is cold. Close your jacket to the top!|سرده. کاپشنت رو تا بالا ببند!
# estelah|اصطلاحِ ناب ۳|65
kill two birds with one stone|🪨|You walk to work: you save money and get fit.|پیاده می‌ری سرِ کار: هم پولت می‌مونه، هم لاغر می‌شی.|It means “get double results from a single action”.|یعنی «با یه کار به دو تا نتیجه رسیدن».|A hunter with very good luck|یه شکارچیِ خیلی خوش‌شانس
beat around the bush|🌳|Just say it! Do you need money?|خب بگو دیگه! پول لازم داری؟|It means “not say the main thing”.|یعنی «حرفِ اصلی رو نزدن».|You hit a small green tree from every side.|دورتادورِ یه درختچه رو می‌زنی.
throw in the towel|🥊|It comes from boxing.|از بوکس میاد.|It means “give up”.|یعنی «تسلیم شدن».|Something white lands in the ring.|یه چیزِ سفید می‌افته وسطِ رینگ.
when pigs fly|🐷|“Will he pay you back?” “Yes, …!”|«پولت رو پس می‌ده؟» «آره، …!»|It means “never”.|یعنی «هیچ‌وقت، وقتِ گلِ نی».|Pink farm animals with wings|حیوون‌های صورتیِ مزرعه، با بال
a fish out of water|🐟|You wore a suit, and everyone is in shorts.|تو کت‌وشلوار پوشیدی، بقیه شلوارک.|It means “someone in the wrong place”.|یعنی «وصله‌ی ناجور».|It can't breathe on the beach.|لبِ ساحل نمی‌تونه نفس بکشه.
`;
/* KLID[سطح] = ۲۴ مرحله: { b: بسته، name, L: [کلمه‌ها] }؛ هر کلمه همان شیءِ BASTE است به‌علاوه‌ی em و r: [[انگلیسی، فارسی] ×۳] */
const KLID = [KLID0, KLID1, KLID2].map(s => s.trim().split('\n# ').map(t => { const [h, ...R] = t.replace(/^# /, '').split('\n'), [b, name, x] = h.split('|'), B = BASTE.find(q => q.id === b); return { b, name, ax: x.includes('@') ? x.split('@').map(Number) : [+x, 1], B, L: R.filter(Boolean).map(r => { const [w, em, ...c] = r.split('|'), q = B.L.find(x => x.w === w); return { ...q, em, r: [[c[0], c[1]], [c[2], c[3]], [c[4], c[5]]] }; }) }; }));
