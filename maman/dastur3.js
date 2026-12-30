/* =====================================================================
   دستورهای ۳۹ جای تازه، فشرده. هر جا:
   SPOT(کلید، اسم، انگلیسی، «حالا بریم…»، چیزها، جمله‌های خودمونی، دستورهای ساده، معمولی، عجیب)
   چیزها:  کلید: 'انگلیسی|فارسی|رها کردن|ضربه'
     رها کردن: in توی، on روی، to به کسی، - هیچ        (= اول انگلیسی یعنی بدون the)
     ضربه:     op باز/بسته، od درِ… باز/بسته، sw روشن/خاموش، st راه بنداز/نگه دار، x یک‌باره (جمله لازم دارد)
   دستورها: وسیله>جا ، چیز+ ، چیز- ، چیز! (یک‌باره) ، no:چیز
   اگر جمله‌ای در «خودمونی»ها نباشد از روی همین‌ها ساخته می‌شود
   ===================================================================== */
const SPOTS = {}, BODY = new Set(['dummy', 'man', 'snowman', 'scarecrow', 'camel', 'donkey']), RIDE = new Set(['bus', 'wagon', 'tractor', 'carousel', 'rover', 'donkey', 'camel', 'sled']);
const SPOT = (id, name, en, say, Z, own, ...L) => {
  const z = {}, C = CMDS[id] = [], dot = (s, k = '.') => s + k; for (const k in Z) { const [e, f, d = '-', t = ''] = Z[k].split('|'); z[k] = { en: e.replace('=', ''), fa: f, the: e[0] === '=' ? e.slice(1) : 'the ' + e, d, t }; } SPOTS[id] = { name, en, Z: z }; SAYS[id] = [['to' + id, ...say.split('|')]];
  const ON = { op: ['Open', 'باز کن', 'Close', 'ببند', 'open', 'باز نکن'], sw: ['Turn on', 'روشن کن', 'Turn off', 'خاموش کن', 'turn on', 'روشن نکن'], st: ['Start', 'راه بنداز', 'Stop', 'نگه دار', 'start', 'راه ننداز'] }; ON.od = ON.op;
  L.forEach((s, i) => s.trim().split(/\s+/).forEach(w => {
    const l = i + 1, my = own[w] && own[w].split('|'); let m;
    if ((m = /^no:(\w+)$/.exec(w))) { const a = m[1], q = z[a], v = q && ON[q.t]; C.push(['no-' + a, ...(my || (v ? [`Don't ${v[4]} ${q.the}!`, `${q.t === 'od' ? 'درِ ' : ''}${q.fa} رو ${v[5]}!`] : [`Don't touch ${q ? q.the : 'the ' + ITEMS[a].en}!`, `به ${q ? q.fa : ITEMS[a].fa} دست نزن!`])), ['no', a], l]); }
    else if ((m = /^(\w+)([+\-!])$/.exec(w))) { const a = m[1], q = z[a], v = ON[q.t], k = m[2] === '-' ? 2 : 0; C.push([a + (k ? 0 : 1), ...(my || [dot(`${v[k]} ${q.the}`), dot(`${q.t === 'od' ? 'درِ ' : ''}${q.fa} رو ${v[k + 1]}`)]), ['set', a, k ? 0 : 1], l]); }
    else {
      const [a, b] = w.split('>'), I = a === 'cat' ? { en: 'cat', fa: 'گربه' } : ITEMS[a], q = z[b], n = 'the ' + I.en, f = I.fa + ' رو '; if (!my && !q && !/^(dad|head|cat|bin)$/.test(b)) throw new Error(id + ' ' + w);
      const T = q && q.fa, W = BODY.has(b) && (/^(hat|crown|helmet|bucket)$/.test(a) ? f + 'بذار رو سر ' + T + '.' : a === 'scarf' ? f + 'بنداز گردن ' + T + '.' : a === 'glasses' ? f + 'بزن به چشم ' + T + '.' : /^(shoe|socks)$/.test(a) ? f + 'پای ' + T + ' کن.' : '') || (RIDE.has(b) && /^(cat|bear)$/.test(a) ? f + 'سوار ' + T + ' کن.' : b === 'wagon' ? f + 'بذار تو قطار.' : '');
      const t = my || (b === 'dad' ? [`Give ${n} to Dad.`, f + 'بده به بابا.'] : b === 'head' ? [`Put ${n} on Dad's head.`, f + 'بذار رو سر بابا.'] : b === 'cat' ? CAT_WEARS.has(a) ? [`Put ${n} on the cat.`, f + (a === 'glasses' ? 'بزن به چشم گربه.' : 'بذار رو سر گربه.')] : [`Give ${n} to the cat.`, f + 'بده به گربه.'] : b === 'bin' ? [`Throw away ${n}.`, f + 'بنداز دور.'] : q.d === 'to' ? [`Give ${n} to ${q.the}.`, f + 'بده به ' + q.fa + '.'] : q.d === 'on' ? [`Put ${n} on ${q.the}.`, W || f + 'بذار رو ' + q.fa + '.'] : [`Put ${n} in ${q.the}.`, f + 'بذار تو ' + q.fa + '.']);
      C.push([a + '-' + b, ...t, ['put', a, b], l]);
    }
  }));
};
const CAT_WEARS = new Set(['hat', 'glasses', 'partyhat', 'crown', 'helmet']); // چیزهایی که گربه سرش می‌کند
const BIN = 'trash can|سطل آشغال|in', BELL = { 'bell!': 'Ring the bell.|زنگ رو بزن.', 'no:bell': 'Don\'t ring the bell!|زنگ رو نزن!' };

/* ---------- شهر ---------- */
SPOT('bakery', 'نونوایی', 'The bakery', 'Now, let\'s go to the bakery!|حالا بریم نونوایی!',
  { oven: 'oven|تنور|in|sw', mixer: 'mixer|خمیرگیر|in|sw', baker: 'baker|نونوا|to', basket: 'basket|سبد|in', shelf: 'shelf|قفسه|on' },
  { 'egg>mixer': 'Break the egg into the mixer.|تخم‌مرغ رو بشکن تو خمیرگیر.', 'bread>oven': 'Bake the bread.|نون رو بپز.' },
  'oven+ oven- mixer+ mixer- bread>oven bread>basket coin>baker donut>dad cake>shelf milk>cat',
  'egg>mixer milk>mixer donut>shelf honey>shelf bread>dad plate>baker honey>basket no:oven no:cake',
  'bread>head shoe>oven shoe>mixer donut>head cake>baker cat>basket');
SPOT('restaurant', 'رستوران', 'The restaurant', 'Now, let\'s eat at the restaurant!|حالا بریم رستوران!',
  { table: 'table|میز|on', waiter: 'waiter|گارسون|to', stove: 'stove|اجاق گاز|on|sw', candle: 'candle|شمع|-|x', bell: 'bell|زنگ|-|x', bin: BIN },
  { ...BELL, 'candle+': 'Light the candle.|شمع رو روشن کن.', 'candle-': 'Blow out the candle.|شمع رو فوت کن.', 'fish>stove': 'Cook the fish.|ماهی رو بپز.', 'burger>waiter': 'Give the burger back to the waiter.|همبرگر رو پس بده به گارسون.', 'shoe>stove': 'Cook the shoe.|کفش رو بپز.', 'cup>waiter': 'Give the cup back to the waiter.|فنجون رو پس بده به گارسون.' },
  'candle+ candle- stove+ stove- bell! plate>table pizza>table burger>dad fish>cat spoon>table',
  'fork>table fish>stove burger>waiter pizza>dad burger>bin cup>waiter pizza>bin no:pizza no:bell',
  'pizza>head burger>cat shoe>stove spoon>waiter shoe>table cat>table');
SPOT('bazaar', 'بازار', 'The bazaar', 'Now, let\'s go to the bazaar!|حالا بریم بازار!',
  { lantern: 'lantern|فانوس|-|sw', carpet: 'carpet|فرش|-|x', seller: 'seller|فروشنده|to', basket: 'basket|سبد|in', donkey: 'donkey|الاغ|on' },
  { 'carpet+': 'Roll out the carpet.|فرش رو پهن کن.', 'carpet-': 'Roll up the carpet.|فرش رو جمع کن.', 'carrot>donkey': 'Give the carrot to the donkey.|هویج رو بده به الاغ.', 'pot>seller': 'Give the pot back to the seller.|قابلمه رو پس بده به فروشنده.' },
  'lantern+ lantern- carpet+ carpet- coin>seller pomegranate>basket carrot>donkey tea>dad nuts>dad garlic>basket',
  'pot>seller honey>basket nuts>basket watermelon>donkey hat>donkey pomegranate>dad honey>seller no:nuts no:lantern',
  'cat>donkey pot>head garlic>dad garlic>cat shoe>seller watermelon>basket');
SPOT('toys', 'اسباب‌بازی‌فروشی', 'The toy store', 'Now, let\'s go to the toy store!|حالا بریم اسباب‌بازی‌فروشی!',
  { train: 'train|قطار|on|st', toybox: 'toy box|جعبه‌ی اسباب‌بازی|in|od', shelf: 'shelf|قفسه|on', drum: 'drum|طبل|-|x', cashier: 'cashier|صندوق‌دار|to' },
  { 'drum!': 'Hit the drum.|طبل رو بزن.', 'no:drum': 'Don\'t hit the drum!|طبل رو نزن!', 'coin>cashier': 'Pay the cashier.|پول رو بده به صندوق‌دار.' },
  'train+ train- toybox+ toybox- drum! robot>toybox ball>toybox bear>shelf coin>cashier ball>cat toycar>dad',
  'toycar>shelf rocket>shelf duck>toybox balloon>dad robot>cashier bear>train present>cashier no:drum no:robot',
  'cat>train robot>head toycar>head cat>toybox rocket>cat balloon>cat');
SPOT('clothes', 'لباس‌فروشی', 'The clothing store', 'Now, let\'s buy some clothes!|حالا بریم لباس بخریم!',
  { fitting: 'fitting room|اتاق پرو|-|x', rack: 'rack|رگال|on', dummy: 'mannequin|مانکن|on', cashier: 'cashier|صندوق‌دار|to', bag: 'shopping bag|کیسه‌ی خرید|in' },
  { 'fitting+': 'Open the curtain.|پرده رو باز کن.', 'fitting-': 'Close the curtain.|پرده رو ببند.', 'no:fitting': 'Don\'t open the curtain!|پرده رو باز نکن!', 'coat>rack': 'Hang up the coat.|کت رو آویزون کن.', 'shirt>rack': 'Hang up the shirt.|پیرهن رو آویزون کن.', 'umbrella>rack': 'Hang up the umbrella.|چتر رو آویزون کن.', 'scarf>dummy': 'Put the scarf on the mannequin.|شال‌گردن رو بنداز گردن مانکن.', 'glasses>dummy': 'Put the glasses on the mannequin.|عینک رو بزن به چشم مانکن.', 'card>cashier': 'Pay with the card.|با کارت پول رو بده.' },
  'fitting+ fitting- coat>rack shirt>rack hat>dummy scarf>dummy socks>bag card>cashier shoe>bag glasses>dad coat>dad',
  'shirt>bag scarf>dad scarf>bag umbrella>rack glasses>dummy hat>cat umbrella>cashier no:dummy no:fitting',
  'socks>dummy shoe>head cat>bag socks>cashier glasses>cat shoe>dummy');
SPOT('barber', 'آرایشگاه', 'The barbershop', 'Now, let\'s get a haircut!|حالا بریم آرایشگاه!',
  { dryer: 'hair dryer|سشوار|-|sw', radio: 'radio|رادیو|-|sw', man: 'customer|مشتری|on', barber: 'barber|آرایشگر|to', basket: 'basket|سبد|in' },
  { 'comb>man': 'Comb his hair.|موهاش رو شونه کن.', 'scissors>man': 'Cut his hair.|موهاش رو کوتاه کن.', 'shampoo>man': 'Wash his hair.|موهاش رو بشور.', 'glasses>man': 'Put the glasses on the customer.|عینک رو بزن به چشم مشتری.', 'tea>man': 'Give the tea to the customer.|چایی رو بده به مشتری.' },
  'dryer+ dryer- radio+ radio- comb>man scissors>man scissors>barber towel>basket tea>dad hat>head coin>barber',
  'shampoo>man comb>barber soap>basket glasses>man tea>man shampoo>dad comb>basket no:scissors no:dryer',
  'hat>man shampoo>head comb>cat towel>head soap>cat');
SPOT('street', 'خیابون', 'The street', 'Now, let\'s go out on the street!|حالا بریم خیابون!',
  { traffic: 'traffic light|چراغ راهنما|-|x', bus: 'bus|اتوبوس|on|x', police: 'police officer|پلیس|to', mailbox: 'mailbox|صندوق پست|in', horn: 'horn|بوق|-|x', dog: 'dog|سگ|to', bin: BIN },
  { 'traffic+': 'Turn the light green.|چراغ راهنما رو سبز کن.', 'traffic-': 'Turn the light red.|چراغ راهنما رو قرمز کن.', 'bus+': 'Open the bus door.|درِ اتوبوس رو باز کن.', 'bus-': 'Close the bus door.|درِ اتوبوس رو ببند.', 'no:bus': 'Don\'t open the bus door!|درِ اتوبوس رو باز نکن!', 'horn!': 'Honk the horn.|بوق بزن.', 'no:horn': 'Don\'t honk the horn!|بوق نزن!', 'letter>mailbox': 'Mail the letter.|نامه رو پست کن.', 'banana>mailbox': 'Mail the banana.|موز رو پست کن.', 'phone>mailbox': 'Mail the phone.|گوشی رو پست کن.', 'helmet>dog': 'Put the helmet on the dog.|کلاه ایمنی رو بذار رو سر سگ.' },
  'traffic+ traffic- bus+ bus- horn! letter>mailbox bone>dog map>dad icecream>dad banana>bin',
  'map>police phone>police umbrella>dad icecream>dog icecream>bin helmet>head umbrella>police no:horn no:bus',
  'cat>bus banana>mailbox icecream>police phone>mailbox helmet>dog letter>dog');
SPOT('hospital', 'بیمارستان', 'The hospital', 'Now, let\'s go to the hospital!|حالا بریم بیمارستان!',
  { xray: 'X-ray machine|دستگاه عکس‌برداری|-|sw', cabinet: 'cabinet|کمد|in|od', nurse: 'nurse button|زنگ پرستار|-|x', patient: 'patient|مریض|to', leg: 'leg|پای مریض|on', doctor: 'doctor|دکتر|to' },
  { 'nurse!': 'Call the nurse.|پرستار رو صدا کن.', 'no:nurse': 'Don\'t call the nurse!|پرستار رو صدا نکن!', 'bandage>leg': 'Put the bandage on his leg.|باند رو ببند به پاش.', 'socks>leg': 'Put the socks on his foot.|جوراب‌ها رو پاش کن.', 'pillow>patient': 'Put the pillow under his head.|بالش رو بذار زیر سرش.', 'cat>patient': 'Put the cat on the patient.|گربه رو بذار رو مریض.' },
  'xray+ xray- cabinet+ cabinet- nurse! pills>patient rose>patient bandage>cabinet apple>patient pills>cabinet',
  'bandage>leg juice>patient pillow>patient phone>doctor pills>dad juice>doctor apple>doctor no:pills no:nurse',
  'socks>doctor bandage>head cat>patient pills>cat socks>leg rose>head');
SPOT('bank', 'بانک', 'The bank', 'Now, let\'s go to the bank!|حالا بریم بانک!',
  { safe: 'safe|گاوصندوق|in|od', siren: 'alarm|دزدگیر|-|sw', number: 'number machine|دستگاه نوبت|-|x', atm: 'cash machine|خودپرداز|in', teller: 'teller|کارمند بانک|to', guard: 'guard|نگهبان|to' },
  { 'number!': 'Take a number.|نوبت بگیر.', 'card>atm': 'Put the card in the cash machine.|کارت رو بذار تو خودپرداز.', 'crown>safe': 'Hide the crown in the safe.|تاج رو تو گاوصندوق قایم کن.' },
  'safe+ safe- siren+ siren- number! coin>safe card>atm coin>teller pencil>dad tea>guard',
  'crown>safe card>teller letter>teller keys>guard keys>safe pencil>teller card>dad no:safe no:coin',
  'banana>atm cat>safe banana>teller crown>head shoe>safe letter>atm');
SPOT('post', 'پست‌خونه', 'The post office', 'Now, let\'s go to the post office!|حالا بریم پست‌خونه!',
  { box: 'box|جعبه|in|od', truck: 'truck|کامیون پست|in|od', stamp: 'stamp|مهر|-', scale: 'scale|ترازو|on', clerk: 'clerk|کارمند پست|to' },
  { 'letter>stamp': 'Stamp the letter.|نامه رو مهر بزن.', 'map>stamp': 'Stamp the map.|نقشه رو مهر بزن.', 'phone>stamp': 'Stamp the phone.|گوشی رو مهر بزن.', 'letter>scale': 'Weigh the letter.|نامه رو وزن کن.', 'present>scale': 'Weigh the present.|کادو رو وزن کن.', 'bear>scale': 'Weigh the teddy bear.|خرسی رو وزن کن.', 'cat>scale': 'Weigh the cat.|گربه رو وزن کن.' },
  'box+ box- truck+ truck- letter>stamp letter>clerk book>box present>truck letter>scale bear>box',
  'present>scale scissors>clerk glue>clerk book>truck map>stamp pencil>dad letter>dad glue>box no:box no:letter',
  'cat>box phone>stamp cat>truck present>head bear>scale cat>scale');
SPOT('library', 'کتابخونه', 'The library', 'Now, let\'s go to the library!|حالا بریم کتابخونه!',
  { computer: 'computer|کامپیوتر|-|sw', window: 'window|پنجره|-|op', shelf: 'shelf|قفسه|on', librarian: 'librarian|کتابدار|to', table: 'table|میز|on', cart: 'cart|چرخ کتاب|on' },
  { 'book>librarian': 'Give the book back to the librarian.|کتاب رو پس بده به کتابدار.' },
  'computer+ computer- window+ window- book>shelf book>librarian book>cart glasses>librarian pencil>table map>table headphones>dad',
  'laptop>table map>shelf letter>librarian candle>table tea>librarian pencil>librarian map>cart no:computer no:book',
  'book>cat cat>shelf laptop>head candle>shelf cat>cart headphones>cat');
SPOT('garage', 'تعمیرگاه', 'The garage', 'Now, let\'s fix the car!|حالا بریم تعمیرگاه!',
  { gate: 'garage door|درِ گاراژ|-|op', hood: 'hood|کاپوت|-|op', lift: 'lift|جک|-|x', car: 'car|ماشین|on', mechanic: 'mechanic|مکانیک|to', toolbox: 'toolbox|جعبه‌ابزار|in' },
  { 'lift+': 'Raise the car.|ماشین رو ببر بالا.', 'lift-': 'Lower the car.|ماشین رو بیار پایین.', 'sponge>car': 'Wash the car with the sponge.|ماشین رو با اسفنج بشور.', 'wrench>car': 'Fix the car with the wrench.|ماشین رو با آچار درست کن.', 'hammer>car': 'Hit the car with the hammer.|با چکش بزن به ماشین.' },
  'gate+ gate- hood+ hood- lift+ lift- wrench>toolbox hammer>toolbox wrench>mechanic keys>dad tea>mechanic',
  'sponge>car wrench>car flashlight>mechanic rope>toolbox flashlight>dad keys>mechanic sponge>toolbox no:hood no:gate',
  'hammer>car banana>toolbox cat>car banana>mechanic sponge>head rope>cat');
SPOT('site', 'ساختمون‌سازی', 'The building site', 'Now, let\'s build a house!|حالا بریم خونه بسازیم!',
  { crane: 'hook|قلاب|-|x', mixer: 'cement mixer|بتن‌ساز|in|sw', barrow: 'wheelbarrow|فرغون|in', worker: 'worker|کارگر|to', wall: 'wall|دیوار|on' },
  { 'crane+': 'Raise the hook.|قلاب رو ببر بالا.', 'crane-': 'Lower the hook.|قلاب رو بیار پایین.', 'brush>wall': 'Paint the wall.|دیوار رو رنگ کن.', 'hammer>wall': 'Hit the wall with the hammer.|با چکش بزن به دیوار.', 'ruler>wall': 'Measure the wall with the ruler.|دیوار رو با خط‌کش اندازه بگیر.', 'helmet>worker': 'Put the helmet on the worker.|کلاه ایمنی رو بذار رو سر کارگر.' },
  'crane+ crane- mixer+ mixer- brick>wall brick>barrow helmet>head hammer>worker bottle>dad brush>wall',
  'shovel>barrow helmet>worker ruler>wall burger>worker bucket>barrow shovel>worker bottle>worker no:mixer no:brick',
  'hammer>wall brick>mixer burger>mixer cat>barrow brick>head bucket>head');
SPOT('hotel', 'هتل', 'The hotel', 'Now, let\'s stay at a hotel!|حالا بریم هتل!',
  { elevator: 'elevator|آسانسور|in|od', bell: 'bell|زنگ|-|x', desk: 'receptionist|مسئول پذیرش|to', cart: 'luggage cart|چرخ چمدون|on' },
  { ...BELL, 'keys>desk': 'Give the keys back to the receptionist.|کلیدها رو پس بده به مسئول پذیرش.' },
  'elevator+ elevator- bell! suitcase>cart passport>desk keys>dad suitcase>elevator coat>cart hat>cart camera>dad',
  'keys>desk card>desk umbrella>cart towel>desk coat>elevator passport>dad umbrella>elevator no:elevator no:bell',
  'cat>elevator cat>cart suitcase>head shoe>desk towel>elevator hat>cat');

/* ---------- تفریح ---------- */
SPOT('park', 'پارک', 'The park', 'Now, let\'s go to the park!|حالا بریم پارک!',
  { sprinkler: 'sprinkler|آب‌پاش چمن|-|sw', swing: 'swing|تاب|-|x', slide: 'slide|سرسره|on', bench: 'bench|نیمکت|on', dog: 'dog|سگ|to', pond: 'pond|برکه|in' },
  { 'swing!': 'Push the swing.|تاب رو هل بده.', 'no:swing': 'Don\'t push the swing!|تاب رو هل نده!', 'ball>dog': 'Throw the ball to the dog.|توپ رو بنداز برای سگ.', 'bread>pond': 'Feed the ducks.|به اردک‌ها غذا بده.', 'hat>dog': 'Put the hat on the dog.|کلاه رو بذار رو سر سگ.', 'shoe>pond': 'Throw the shoe into the pond.|کفش رو بنداز تو برکه.' },
  'sprinkler+ sprinkler- swing! bone>dog ball>dog bread>pond ball>slide book>bench icecream>dad kite>dad',
  'hat>bench hat>dog banana>dad balloon>dad shoe>dog banana>slide bread>bench no:swing no:icecream',
  'cat>slide cat>bench shoe>pond icecream>slide book>dog banana>head');
SPOT('funfair', 'شهربازی', 'The amusement park', 'Now, let\'s go to the amusement park!|حالا بریم شهربازی!',
  { wheel: 'Ferris wheel|چرخ‌وفلک|-|st', popper: 'popcorn machine|دستگاه پاپ‌کورن|-|sw', carousel: 'carousel|اسبِ چرخون|on|st', striker: 'bell|زنگ|-', clown: 'clown|دلقک|to' },
  { 'hammer>striker': 'Hit the bell with the hammer.|با چکش بزن به زنگ.', 'partyhat>clown': 'Put the party hat on the clown.|کلاه تولد رو بذار رو سر دلقک.' },
  'wheel+ wheel- popper+ popper- ticket>clown balloon>dad popcorn>dad icecream>cat hammer>striker bear>carousel',
  'carousel+ carousel- coin>clown donut>dad balloon>clown partyhat>clown donut>clown no:wheel no:balloon',
  'cat>carousel donut>head popcorn>clown hammer>clown bear>head icecream>carousel');
SPOT('cinema', 'سینما', 'The movie theater', 'Now, let\'s watch a movie!|حالا بریم سینما!',
  { movie: 'movie|فیلم|-|x', curtain: 'curtain|پرده|-|op', seat: 'seat|صندلی|on', usher: 'usher|مأمور سالن|to', bin: BIN },
  { 'movie+': 'Start the movie.|فیلم رو شروع کن.', 'movie-': 'Stop the movie.|فیلم رو قطع کن.', 'no:movie': 'Don\'t start the movie!|فیلم رو شروع نکن!' },
  'movie+ movie- curtain+ curtain- ticket>usher popcorn>dad popcorn>seat juice>seat glasses>dad choc>dad',
  'flashlight>usher phone>usher hat>seat phone>bin popcorn>bin choc>usher flashlight>seat no:movie no:phone',
  'cat>seat popcorn>head glasses>cat juice>head popcorn>usher hat>usher');
SPOT('concert', 'کنسرت', 'The concert', 'Now, let\'s go to a concert!|حالا بریم کنسرت!',
  { spotlight: 'spotlight|نورافکن|-|sw', volume: 'speaker|بلندگو|-|x', drums: 'drums|درام|-|x', piano: 'piano|پیانو|on|x', singer: 'singer|خواننده|to', case: 'guitar case|جعبه‌ی گیتار|in|od' },
  { 'volume+': 'Turn up the music.|صدای آهنگ رو زیاد کن.', 'volume-': 'Turn down the music.|صدای آهنگ رو کم کن.', 'drums!': 'Play the drums.|درام بزن.', 'no:drums': 'Don\'t play the drums!|درام نزن!', 'piano!': 'Play the piano.|پیانو بزن.', 'shoe>singer': 'Throw the shoe at the singer.|کفش رو پرت کن طرف خواننده.' },
  'spotlight+ spotlight- volume+ volume- drums! piano! mic>singer guitar>singer guitar>case rose>singer mic>dad',
  'case+ case- headphones>dad bottle>singer mic>case candle>piano rose>piano no:drums no:guitar',
  'guitar>head shoe>singer cat>piano mic>cat candle>singer headphones>singer');
SPOT('gym', 'باشگاه', 'The gym', 'Now, let\'s work out at the gym!|حالا بریم باشگاه!',
  { treadmill: 'treadmill|تردمیل|on|sw', locker: 'locker|کمد|in|od', punch: 'punching bag|کیسه بوکس|-|x', hoop: 'basket|سبد بسکتبال|in', trainer: 'trainer|مربی|to', mat: 'mat|تشک|on' },
  { 'punch!': 'Punch the bag.|به کیسه مشت بزن.', 'no:punch': 'Don\'t punch the bag!|به کیسه مشت نزن!', 'ball>hoop': 'Throw the ball into the basket.|توپ رو بنداز تو سبد.', 'shoe>hoop': 'Throw the shoe into the basket.|کفش رو بنداز تو سبد.', 'watermelon>hoop': 'Throw the watermelon into the basket.|هندونه رو بنداز تو سبد.' },
  'treadmill+ treadmill- locker+ locker- punch! dumbbell>dad dumbbell>mat ball>hoop towel>trainer shoe>locker bottle>dad',
  'whistle>trainer towel>locker rope>trainer dumbbell>trainer rope>mat bottle>locker ball>mat no:treadmill no:punch',
  'cat>treadmill watermelon>hoop dumbbell>head shoe>hoop watermelon>trainer cat>mat');
SPOT('pool', 'استخر', 'The swimming pool', 'Now, let\'s go swimming!|حالا بریم استخر!',
  { slide: 'water slide|سرسره‌ی آبی|on|sw', shower: 'shower|دوش|-|sw', pool: 'pool|استخر|in', guard: 'lifeguard|ناجی|to', chair: 'chair|صندلی|on' },
  { 'ball>pool': 'Throw the ball into the pool.|توپ رو بنداز تو استخر.', 'shoe>pool': 'Throw the shoe into the pool.|کفش رو بنداز تو استخر.', 'cat>pool': 'Throw the cat into the pool.|گربه رو بنداز تو استخر.' },
  'slide+ slide- shower+ shower- ring>pool duck>pool ball>pool sunscreen>dad towel>chair whistle>guard',
  'ring>guard boat>pool sunscreen>guard glasses>guard duck>slide ring>slide towel>dad glasses>chair no:slide no:ring',
  'cat>slide ring>head shoe>pool duck>guard cat>pool boat>head');
SPOT('stadium', 'زمین فوتبال', 'The soccer field', 'Now, let\'s play soccer!|حالا بریم فوتبال!',
  { lights: 'lights|نورافکن‌ها|-|sw', pole: 'flag|پرچم|-|x', goal: 'goal|دروازه|in', referee: 'referee|داور|to', bench: 'bench|نیمکت|on' },
  { 'pole+': 'Raise the flag.|پرچم رو ببر بالا.', 'pole-': 'Lower the flag.|پرچم رو بیار پایین.', 'ball>goal': 'Kick the ball into the goal.|توپ رو شوت کن تو دروازه.', 'shoe>goal': 'Kick the shoe into the goal.|کفش رو شوت کن تو دروازه.', 'watermelon>goal': 'Kick the watermelon into the goal.|هندونه رو شوت کن تو دروازه.', 'socks>referee': 'Throw the socks at the referee.|جوراب‌ها رو پرت کن طرف داور.' },
  'lights+ lights- pole+ pole- ball>goal whistle>referee ball>referee bottle>bench shirt>bench shoe>dad',
  'shirt>dad bottle>referee bandage>referee glasses>referee socks>bench ball>bench bandage>dad no:ball no:lights',
  'shoe>goal cat>goal ball>head socks>referee watermelon>goal cat>bench');
SPOT('zoo', 'باغ‌وحش', 'The zoo', 'Now, let\'s go to the zoo!|حالا بریم باغ‌وحش!',
  { cage: 'cage|قفس|in|od', hose: 'water|آب|-|x', lion: 'lion|آقا شیره|to', monkey: 'monkey|میمون|to', elephant: 'elephant|فیل|to' },
  { 'hose+': 'Turn on the water.|آب رو باز کن.', 'hose-': 'Turn off the water.|آب رو ببند.', 'hat>monkey': 'Put the hat on the monkey.|کلاه رو بذار رو سر میمون.', 'glasses>monkey': 'Put the glasses on the monkey.|عینک رو بزن به چشم میمون.', 'hat>lion': 'Put the hat on the lion.|کلاه رو بذار رو سر آقا شیره.', 'glasses>elephant': 'Put the glasses on the elephant.|عینک رو بزن به چشم فیل.', 'cat>elephant': 'Put the cat on the elephant.|گربه رو بذار رو فیل.' },
  'cage+ cage- hose+ hose- banana>monkey apple>elephant milk>lion bone>lion camera>dad carrot>elephant',
  'fish>cat popcorn>monkey hat>monkey glasses>monkey fish>lion banana>elephant apple>monkey no:cage no:banana',
  'cat>cage hat>lion glasses>elephant camera>monkey cat>elephant popcorn>lion');
SPOT('circus', 'سیرک', 'The circus', 'Now, let\'s go to the circus!|حالا بریم سیرک!',
  { spotlight: 'spotlight|نورافکن|-|sw', hoop: 'ring|حلقه|-|x', cannon: 'cannon|توپ جنگی|in|x', seal: 'seal|فوک|to', master: 'ringmaster|مجری سیرک|to', magic: 'magic hat|کلاه شعبده|in' },
  { 'hoop+': 'Light the ring on fire.|حلقه رو آتیش بزن.', 'hoop-': 'Put out the fire.|آتیش رو خاموش کن.', 'cannon!': 'Fire the cannon.|با توپ شلیک کن.', 'no:cannon': 'Don\'t fire the cannon!|شلیک نکن!', 'cake>master': 'Throw the cake at the ringmaster.|کیک رو پرت کن طرف مجری سیرک.' },
  'spotlight+ spotlight- hoop+ hoop- cannon! ball>seal fish>seal duck>magic balloon>dad whistle>master',
  'scarf>magic rope>master egg>magic ball>master balloon>seal scarf>dad fish>cat no:cannon no:duck',
  'cat>magic cake>master egg>head cat>cannon cake>cannon rope>seal');
SPOT('museum', 'موزه', 'The museum', 'Now, let\'s go to the museum!|حالا بریم موزه!',
  { coffin: 'mummy\'s coffin|تابوت مومیایی|in|od', painting: 'painting|تابلو|-|x', dino: 'dinosaur|دایناسور|to', guard: 'guard|نگهبان|to', case: 'glass case|ویترین|in' },
  { 'coffin+': 'Open the coffin.|درِ تابوت رو باز کن.', 'coffin-': 'Close the coffin.|درِ تابوت رو ببند.', 'no:coffin': 'Don\'t open the coffin!|درِ تابوت رو باز نکن!', 'painting!': 'Fix the painting.|تابلو رو صاف کن.', 'no:painting': 'Don\'t touch the painting!|به تابلو دست نزن!', 'brush>dino': 'Clean the dinosaur with the brush.|دایناسور رو با قلم‌مو تمیز کن.', 'crown>dino': 'Put the crown on the dinosaur.|تاج رو بذار رو سر دایناسور.', 'glasses>dino': 'Put the glasses on the dinosaur.|عینک رو بزن به چشم دایناسور.', 'cat>dino': 'Put the cat on the dinosaur.|گربه رو بذار رو دایناسور.' },
  'coffin+ coffin- painting! ticket>guard crown>case bone>dino camera>dad coin>case map>dad flashlight>guard',
  'map>case camera>guard brush>dino crown>dino glasses>dino flashlight>dad no:coffin no:crown no:painting',
  'crown>head banana>case cat>dino banana>guard bone>head cat>coffin');

/* ---------- سفر ---------- */
SPOT('train', 'ایستگاه قطار', 'The train station', 'Now, let\'s take the train!|حالا بریم سوار قطار بشیم!',
  { door: 'train door|درِ قطار|-|op', barrier: 'gate|راه‌بند|-|x', horn: 'horn|بوق قطار|-|x', wagon: 'train|قطار|on', conductor: 'conductor|مأمور قطار|to', bench: 'bench|نیمکت|on', bin: BIN },
  { 'barrier+': 'Raise the gate.|راه‌بند رو ببر بالا.', 'barrier-': 'Lower the gate.|راه‌بند رو بیار پایین.', 'horn!': 'Blow the train horn.|بوق قطار رو بزن.', 'no:horn': 'Don\'t blow the horn!|بوق رو نزن!' },
  'door+ door- barrier+ barrier- horn! ticket>conductor suitcase>wagon map>dad burger>dad umbrella>bench bear>wagon',
  'hat>bench phone>conductor suitcase>bench umbrella>wagon juice>bin juice>dad map>conductor no:door no:horn',
  'cat>wagon burger>conductor cat>bench phone>bin hat>conductor bear>bin');
SPOT('plane', 'توی هواپیما', 'On the plane', 'Now, let\'s fly!|حالا بریم پرواز کنیم!',
  { shade: 'window shade|کرکره‌ی پنجره|-|op', overbin: 'overhead bin|جابار بالای سر|in|od', call: 'call button|دکمه‌ی مهماندار|-|x', belt: 'seat belt|کمربند|-|x', seat: 'seat|صندلی|on', tray: 'tray table|میز تاشو|on', crew: 'flight attendant|مهماندار|to' },
  { 'call!': 'Press the call button.|دکمه‌ی مهماندار رو بزن.', 'no:call': 'Don\'t press the button!|دکمه رو نزن!', 'belt+': 'Fasten the seat belt.|کمربند رو ببند.', 'belt-': 'Unfasten the seat belt.|کمربند رو باز کن.' },
  'shade+ shade- overbin+ overbin- call! belt+ belt- suitcase>overbin juice>dad headphones>dad pillow>seat burger>tray',
  'juice>tray laptop>tray cup>crew blanket>seat laptop>overbin passport>crew book>seat no:call no:shade',
  'cat>overbin pillow>head cat>seat burger>crew blanket>head book>cat');
SPOT('ship', 'کشتی دزدان دریایی', 'The pirate ship', 'Now, let\'s sail with the pirates!|حالا بریم کشتی دزدان دریایی!',
  { anchor: 'anchor|لنگر|-|x', chest: 'treasure chest|صندوق گنج|in|od', helm: 'wheel|سکان|-|x', cannon: 'cannon|توپ جنگی|in|x', pirate: 'pirate|دزد دریایی|to', parrot: 'parrot|طوطی|to' },
  { 'anchor+': 'Drop the anchor.|لنگر رو بنداز.', 'anchor-': 'Raise the anchor.|لنگر رو بکش بالا.', 'helm!': 'Turn the wheel.|سکان رو بچرخون.', 'cannon!': 'Fire the cannon.|با توپ شلیک کن.', 'no:cannon': 'Don\'t fire the cannon!|شلیک نکن!', 'hat>parrot': 'Put the hat on the parrot.|کلاه رو بذار رو سر طوطی.', 'crown>pirate': 'Put the crown on the pirate.|تاج رو بذار رو سر دزد دریایی.' },
  'anchor+ anchor- chest+ chest- helm! cannon! coin>chest map>pirate nuts>parrot rope>pirate fish>cat',
  'crown>chest hat>parrot coin>parrot banana>parrot shovel>pirate bottle>pirate map>chest no:cannon no:chest',
  'crown>pirate cat>chest fish>pirate banana>cannon shovel>head cat>cannon');
SPOT('desert', 'کویر', 'The desert', 'Now, let\'s go to the desert!|حالا بریم کویر!',
  { tent: 'tent|چادر|in|op', well: 'well|چاه|in|x', palm: 'palm tree|درخت خرما|-|x', lamp: 'magic lamp|چراغ جادو|-|x', camel: 'camel|شتر|on' },
  { 'well+': 'Pull up the bucket.|سطل رو بکش بالا.', 'well-': 'Lower the bucket.|سطل رو بفرست پایین.', 'palm!': 'Shake the palm tree.|درخت خرما رو تکون بده.', 'lamp!': 'Rub the magic lamp.|دست بکش رو چراغ جادو.', 'carrot>camel': 'Give the carrot to the camel.|هویج رو بده به شتر.', 'bottle>camel': 'Give the water to the camel.|آب رو بده به شتر.', 'watermelon>well': 'Throw the watermelon into the well.|هندونه رو بنداز تو چاه.', 'hat>well': 'Throw the hat into the well.|کلاه رو بنداز تو چاه.', 'glasses>camel': 'Put the glasses on the camel.|عینک رو بزن به چشم شتر.' },
  'tent+ tent- well+ well- palm! lamp! carrot>camel bottle>dad blanket>tent tea>dad bottle>camel',
  'blanket>camel hat>camel watermelon>camel umbrella>dad scarf>camel watermelon>tent scarf>tent no:lamp no:tent',
  'cat>camel glasses>camel watermelon>well hat>well scarf>head umbrella>well');
SPOT('snow', 'روز برفی', 'The snowy day', 'Now, let\'s play in the snow!|حالا بریم برف‌بازی!',
  { snower: 'snow machine|دستگاه برف|-|sw', fire: 'fire|آتیش|-|x', sled: 'sled|سورتمه|on|x', snowman: 'snowman|آدم‌برفی|on', penguin: 'penguin|پنگوئن|to', igloo: 'igloo|خونه‌ی یخی|in' },
  { 'fire+': 'Light the fire.|آتیش رو روشن کن.', 'fire-': 'Put out the fire.|آتیش رو خاموش کن.', 'sled!': 'Push the sled.|سورتمه رو هل بده.', 'no:sled': 'Don\'t push the sled!|سورتمه رو هل نده!', 'carrot>snowman': 'Give the snowman a carrot nose.|هویج رو بذار جای دماغ آدم‌برفی.', 'scarf>penguin': 'Put the scarf on the penguin.|شال‌گردن رو بنداز گردن پنگوئن.', 'hat>penguin': 'Put the hat on the penguin.|کلاه رو بذار رو سر پنگوئن.', 'tea>snowman': 'Give the tea to the snowman.|چایی رو بده به آدم‌برفی.' },
  'snower+ snower- fire+ fire- sled! carrot>snowman scarf>snowman hat>snowman fish>penguin tea>dad coat>dad',
  'shovel>dad blanket>sled glasses>snowman scarf>penguin blanket>igloo shovel>sled coat>igloo no:sled no:carrot',
  'cat>sled cat>igloo icecream>penguin icecream>dad hat>penguin tea>snowman');
SPOT('forest', 'جنگل', 'The forest', 'Now, let\'s go camping in the forest!|حالا بریم جنگل!',
  { lantern: 'lantern|فانوس|-|sw', fire: 'fire|آتیش|-|x', backpack: 'backpack|کوله‌پشتی|in|op', grizzly: 'bear|خرس|to', squirrel: 'squirrel|سنجاب|to', hive: 'beehive|کندوی زنبور|-' },
  { 'fire+': 'Light the fire.|آتیش رو روشن کن.', 'fire-': 'Put out the fire.|آتیش رو خاموش کن.', 'hat>grizzly': 'Put the hat on the bear.|کلاه رو بذار رو سر خرس.', 'blanket>grizzly': 'Put the blanket on the bear.|پتو رو بنداز رو خرس.', 'hat>squirrel': 'Put the hat on the squirrel.|کلاه رو بذار رو سر سنجاب.' },
  'lantern+ lantern- fire+ fire- honey>grizzly flashlight>dad map>backpack rope>backpack nuts>squirrel bottle>backpack',
  'backpack+ backpack- fish>grizzly map>dad flashlight>backpack hat>grizzly blanket>grizzly no:hive no:honey',
  'cat>backpack flashlight>grizzly hat>squirrel honey>head fish>squirrel shoe>grizzly');
SPOT('farm', 'مزرعه', 'The farm', 'Now, let\'s go to the farm!|حالا بریم مزرعه!',
  { barn: 'barn|طویله|in|od', tractor: 'tractor|تراکتور|on|st', cow: 'cow|گاو|to', chicken: 'chicken|مرغ|to', scarecrow: 'scarecrow|مترسک|on', basket: 'basket|سبد|in' },
  { 'bucket>cow': 'Milk the cow.|شیرِ گاو رو بدوش.', 'scarf>scarecrow': 'Put the scarf on the scarecrow.|شال‌گردن رو بنداز گردن مترسک.', 'hat>cow': 'Put the hat on the cow.|کلاه رو بذار رو سر گاو.' },
  'barn+ barn- tractor+ tractor- hay>cow corn>chicken egg>basket hat>scarecrow milk>cat hay>barn',
  'tomato>basket scarf>scarecrow bucket>cow corn>cow hay>tractor corn>basket milk>dad no:tractor no:egg',
  'cat>tractor hat>cow egg>head cat>barn hay>head bucket>scarecrow');
SPOT('roof', 'پشت‌بوم', 'The rooftop', 'Now, let\'s go up to the roof!|حالا بریم پشت‌بوم!',
  { cooler: 'air cooler|کولر آبی|-|sw', coop: 'pigeon house|کفترخونه|in|od', dish: 'satellite dish|دیش|-|x', bed: 'bed|رختخواب|on', neighbor: 'neighbor|همسایه|to' },
  { 'dish!': 'Turn the satellite dish.|دیش رو بچرخون.', 'corn>coop': 'Feed the pigeons.|به کفترها دون بده.', 'ball>neighbor': 'Throw the ball to the neighbor.|توپ رو بنداز برای همسایه.', 'shoe>neighbor': 'Throw the shoe at the neighbor.|کفش رو پرت کن طرف همسایه.' },
  'cooler+ cooler- coop+ coop- dish! pillow>bed blanket>bed corn>coop bread>neighbor kite>dad',
  'ball>neighbor tea>neighbor watermelon>neighbor bread>coop ball>bed tea>dad kite>neighbor no:dish no:coop',
  'shoe>neighbor cat>coop watermelon>bed cat>neighbor blanket>head pillow>neighbor');

/* ---------- خیال و قصه ---------- */
SPOT('space', 'کره‌ی ماه', 'The Moon', 'Now, let\'s fly to the Moon!|حالا بریم کره‌ی ماه!',
  { pod: 'spaceship|سفینه|in|od', rover: 'rover|ماه‌نورد|on|st', launch: 'rocket|موشک|-|x', alien: 'alien|آدم‌فضایی|to', crater: 'crater|گودال|in' },
  { 'launch!': 'Launch the rocket.|موشک رو پرتاب کن.', 'no:launch': 'Don\'t launch the rocket!|موشک رو پرتاب نکن!', 'helmet>alien': 'Put the helmet on the alien.|کلاه ایمنی رو بذار رو سر آدم‌فضایی.' },
  'pod+ pod- rover+ rover- launch! star>pod pizza>alien helmet>head camera>dad robot>pod star>alien',
  'map>alien bottle>alien helmet>alien robot>rover flag>crater star>crater flag>dad no:launch no:pod',
  'cat>pod cat>rover pizza>crater star>head guitar>alien guitar>rover');
SPOT('castle', 'قصر', 'The castle', 'Now, let\'s visit the king\'s castle!|حالا بریم قصر پادشاه!',
  { bridge: 'bridge|پل|-|x', torch: 'torch|مشعل|-|x', trumpet: 'trumpet|شیپور|-|x', king: 'king|پادشاه|to', dragon: 'dragon|اژدها|to', knight: 'knight|شوالیه|to' },
  { 'bridge+': 'Lower the bridge.|پل رو بیار پایین.', 'bridge-': 'Raise the bridge.|پل رو ببر بالا.', 'torch+': 'Light the torch.|مشعل رو روشن کن.', 'torch-': 'Put out the torch.|مشعل رو خاموش کن.', 'trumpet!': 'Blow the trumpet.|شیپور بزن.', 'no:trumpet': 'Don\'t blow the trumpet!|شیپور نزن!', 'crown>king': 'Put the crown on the king.|تاج رو بذار رو سر پادشاه.', 'pot>knight': 'Put the pot on the knight.|قابلمه رو بذار رو سر شوالیه.', 'crown>dragon': 'Put the crown on the dragon.|تاج رو بذار رو سر اژدها.', 'cat>dragon': 'Put the cat on the dragon.|گربه رو بذار رو اژدها.' },
  'bridge+ bridge- torch+ torch- trumpet! crown>king letter>king apple>dragon pizza>dragon rose>king keys>knight',
  'cake>king letter>knight rose>knight bone>dragon keys>king apple>king letter>dad no:trumpet no:crown',
  'crown>cat crown>dragon cat>dragon cake>knight pot>knight rose>dragon');
SPOT('ghost', 'خونه‌ی ارواح', 'The haunted house', 'Now, the haunted house!|حالا بریم خونه‌ی ارواح!',
  { door: 'door|در|-|op', pumpkin: 'pumpkin|کدو|-|x', cauldron: 'cauldron|دیگ جادوگر|in', ghost: 'ghost|روح|to', witch: 'witch|جادوگر|to', bones: 'skeleton|اسکلت|to' },
  { 'pumpkin+': 'Light the pumpkin.|کدو رو روشن کن.', 'pumpkin-': 'Put out the pumpkin.|کدو رو خاموش کن.', 'hat>bones': 'Put the hat on the skeleton.|کلاه رو بذار رو سر اسکلت.', 'glasses>bones': 'Put the glasses on the skeleton.|عینک رو بزن به چشم اسکلت.' },
  'door+ door- pumpkin+ pumpkin- spider>cauldron mouse>cauldron garlic>ghost flashlight>dad bone>bones book>witch',
  'candle>ghost socks>cauldron hat>bones garlic>cauldron mouse>cat spider>witch candle>witch no:door no:cauldron',
  'spider>head cat>cauldron socks>ghost mouse>dad glasses>bones spider>dad');
SPOT('deep', 'زیر دریا', 'Under the sea', 'Now, let\'s dive under the sea!|حالا بریم زیر دریا!',
  { clam: 'clam|صدف غول‌پیکر|in|op', sub: 'submarine|زیردریایی|in|st', octopus: 'octopus|هشت‌پا|to', shark: 'shark|کوسه|to', mermaid: 'mermaid|پری دریایی|to' },
  { 'hat>octopus': 'Put the hat on the octopus.|کلاه رو بذار رو سر هشت‌پا.', 'glasses>octopus': 'Put the glasses on the octopus.|عینک رو بزن به چشم هشت‌پا.', 'crown>mermaid': 'Put the crown on the mermaid.|تاج رو بذار رو سر پری دریایی.' },
  'clam+ clam- sub+ sub- shell>clam fish>shark comb>mermaid camera>dad shell>mermaid hat>octopus',
  'coin>clam crown>mermaid glasses>octopus fish>octopus bottle>sub camera>sub fish>cat no:clam no:shark',
  'shoe>shark cat>sub cat>shark guitar>octopus shoe>octopus comb>shark');

/* ---------- جشن‌ها ---------- */
SPOT('yalda', 'شب یلدا', 'Yalda night', 'Now, it\'s Yalda night!|حالا شب یلداست!',
  { samovar: 'samovar|سماور|-|sw', candles: 'candles|شمع‌ها|-|x', table: 'table|کرسی|on', grandma: '=Grandma|مامان‌بزرگ|to', grandpa: '=Grandpa|بابابزرگ|to' },
  { 'candles+': 'Light the candles.|شمع‌ها رو روشن کن.', 'candles-': 'Blow out the candles.|شمع‌ها رو فوت کن.', 'blanket>grandma': 'Put the blanket on Grandma.|پتو رو بنداز رو مامان‌بزرگ.' },
  'samovar+ samovar- candles+ candles- watermelon>table pomegranate>table nuts>table tea>grandma book>grandpa glasses>grandpa',
  'nuts>dad blanket>grandma pomegranate>grandma cake>table tea>grandpa nuts>grandpa cake>grandma no:samovar no:nuts',
  'cat>table watermelon>head socks>grandpa cat>grandma pomegranate>head socks>table');
SPOT('nowruz', 'عید نوروز', 'Nowruz', 'Happy Nowruz! Let\'s set the table!|عید شما مبارک! بیا سفره بچینیم!',
  { tv: 'TV|تلویزیون|-|sw', window: 'window|پنجره|-|op', table: 'table|سفره‌ی هفت‌سین|on', fishbowl: 'fishbowl|تنگ ماهی|in', uncle: '=Uncle Nowruz|عمو نوروز|to' },
  { 'bread>fishbowl': 'Feed the goldfish.|به ماهی قرمز غذا بده.' },
  'tv+ tv- window+ window- sprouts>table apple>table garlic>table coin>table egg>table bread>fishbowl present>uncle',
  'candle>table book>table nuts>dad egg>uncle nuts>uncle present>dad apple>uncle no:fishbowl no:sprouts',
  'sprouts>head cat>table coin>fishbowl garlic>uncle sprouts>cat candle>fishbowl');
SPOT('wedding', 'عروسی', 'The wedding', 'Now, let\'s go to the wedding!|حالا بریم عروسی!',
  { music: 'music|آهنگ|-|sw', choc: 'chocolate fountain|آبشار شکلات|in|sw', photo: 'camera|دوربین عکاسی|-|x', bride: 'bride|عروس|to', groom: 'groom|داماد|to', table: 'table|میز|on' },
  { 'photo!': 'Take a photo.|عکس بگیر.', 'no:photo': 'Don\'t take a photo!|عکس نگیر!', 'banana>choc': 'Dip the banana in the chocolate.|موز رو بزن تو شکلات.', 'shoe>choc': 'Dip the shoe in the chocolate.|کفش رو بزن تو شکلات.', 'crown>bride': 'Put the crown on the bride.|تاج رو بذار رو سر عروس.', 'cake>groom': 'Throw the cake at the groom.|کیک رو پرت کن طرف داماد.' },
  'music+ music- choc+ choc- photo! rose>bride band>groom band>bride coat>groom cake>table present>table',
  'rose>groom banana>choc crown>bride present>groom rose>table coat>dad present>bride no:photo no:cake',
  'cake>groom cat>bride shoe>choc rose>head cat>table banana>bride');

/* ---------- حرف‌های بابا برای وسیله‌های تازه ---------- */
Object.assign(DAD_GIVE, {
  donut: 'رژیم از شنبه!', pizza: 'سس نداره؟!', burger: 'دو نونه‌ست؟', nuts: 'پسته‌هاش کو؟!', pomegranate: 'کی حال داره دونش کنه؟!', toycar: 'همیشه یکی می‌خواستم!', balloon: 'آخ جون! بادکنک!', coat: 'خوش‌تیپ شدم؟', scarf: 'گرم شدم، دستت درد نکنه!', map: 'ما الان کجای نقشه‌ایم؟', helmet: 'امنِ امن!', pills: 'من که سالمم!', card: 'رمزش چنده؟', letter: 'خدا کنه قبض نباشه!', dumbbell: 'آخ، کمرم!', mic: 'یک، دو، سه، امتحان می‌کنیم!', flashlight: 'مگه برق رفته؟!', headphones: 'چی؟ نمی‌شنوم!', shoe: 'لنگه‌ش کو؟!', shirt: 'شماره‌ی ۱۰ منم!', bandage: 'من که چیزیم نشده!', garlic: 'امشب کسی نیاد نزدیکم!', shovel: 'یعنی من پارو کنم؟!', mouse: 'وای! موش!', spider: 'یا خدا! بردارش!', milk: 'سبیلم سفید شد!', juice: 'خنک شدم!', flag: 'ایران! ایران!', coin: 'بالاخره یه درآمدی!', rose: 'عزیزمی!', rope: 'مگه می‌خوایم فرار کنیم؟', bone: 'مگه من سگم؟!', honey: 'شیرینِ شیرین!',
});
Object.assign(DAD_EAT, { donut: 1, pizza: 1, burger: 1, nuts: 1, pomegranate: 1, honey: 1, cake: 1, tomato: 1, carrot: 1, milk: 2, pills: 2 });
