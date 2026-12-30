/* =====================================================================
   دستورهای بیرون خونه. هر خط: [انگلیسی، فارسی، سختی، وسیله یا کار، جا یا ۱/۰]
   اگر آخری عدد باشد یعنی روشن/خاموش یا باز/بسته، اگر اولی 'no' باشد یعنی دست نزن، وگرنه وسیله را ببر آن‌جا
   ===================================================================== */
const PLACE = (id, say, L) => {
  SAYS[id] = [['to' + id, ...say]];
  CMDS[id] = L.map(([en, fa, l, a, b]) => a === 'no' ? ['no-' + b, en, fa, ['no', b], l] : typeof b === 'number' ? [a + b, en, fa, ['set', a, b], l] : [a + '-' + b, en, fa, ['put', a, b], l]);
};
PLACE('yard', ['Now, let\'s go to the yard!', 'حالا بریم تو حیاط!'], [
  ['Open the gate.', 'در حیاط رو باز کن.', 1, 'gate', 1], ['Close the gate.', 'در حیاط رو ببند.', 1, 'gate', 0],
  ['Turn on the fountain.', 'فواره رو روشن کن.', 1, 'fountain', 1], ['Turn off the fountain.', 'فواره رو خاموش کن.', 1, 'fountain', 0],
  ['Put the watermelon in the pond.', 'هندونه رو بذار تو حوض.', 1, 'watermelon', 'pond'], ['Put the duck in the pond.', 'اردک رو بذار تو حوض.', 1, 'duck', 'pond'],
  ['Hang up the shirt.', 'پیرهن رو آویزون کن.', 1, 'shirt', 'line'], ['Water the flowers.', 'به گل‌ها آب بده.', 1, 'can', 'flowers'],
  ['Give the ball to the cat.', 'توپ رو بده به گربه.', 1, 'ball', 'cat'], ['Give the bread to Dad.', 'نون رو بده به بابا.', 1, 'bread', 'dad'],
  ['Give the ice cream to Dad.', 'بستنی رو بده به بابا.', 1, 'icecream', 'dad'], ['Put the hat on Dad\'s head.', 'کلاه رو بذار رو سر بابا.', 1, 'hat', 'head'],
  ['Hang up the towel.', 'حوله رو آویزون کن.', 2, 'towel', 'line'], ['Hang up the socks.', 'جوراب‌ها رو آویزون کن.', 2, 'socks', 'line'],
  ['Feed the fish with the bread.', 'با نون به ماهی‌ها غذا بده.', 2, 'bread', 'pond'], ['Throw the ball into the pond.', 'توپ رو بنداز تو حوض.', 2, 'ball', 'pond'],
  ['Give the watermelon to Dad.', 'هندونه رو بده به بابا.', 2, 'watermelon', 'dad'], ['Give the umbrella to Dad.', 'چتر رو بده به بابا.', 2, 'umbrella', 'dad'],
  ['Give the ice cream to the cat.', 'بستنی رو بده به گربه.', 2, 'icecream', 'cat'], ['Put the hat on the cat.', 'کلاه رو بذار رو سر گربه.', 2, 'hat', 'cat'],
  ['Don\'t open the gate!', 'در حیاط رو باز نکن!', 2, 'no', 'gate'], ['Don\'t touch the watermelon!', 'به هندونه دست نزن!', 2, 'no', 'watermelon'],
  ['Put the watermelon on Dad\'s head.', 'هندونه رو بذار رو سر بابا.', 3, 'watermelon', 'head'], ['Hang up the umbrella.', 'چتر رو آویزون کن.', 3, 'umbrella', 'line'],
  ['Put the cat in the pond.', 'گربه رو بذار تو حوض.', 3, 'cat', 'pond'], ['Throw the shoe into the pond.', 'کفش رو بنداز تو حوض.', 3, 'shoe', 'pond'],
  ['Put the towel on Dad\'s head.', 'حوله رو بذار رو سر بابا.', 3, 'towel', 'head'], ['Hang up the shoe.', 'کفش رو آویزون کن.', 3, 'shoe', 'line'],
]);
PLACE('beach', ['Now, let\'s go to the beach!', 'حالا بریم لب دریا!'], [
  ['Open the umbrella.', 'سایه‌بون رو باز کن.', 1, 'shade', 1], ['Close the umbrella.', 'سایه‌بون رو ببند.', 1, 'shade', 0],
  ['Turn on the radio.', 'رادیو رو روشن کن.', 1, 'radio', 1], ['Turn off the radio.', 'رادیو رو خاموش کن.', 1, 'radio', 0],
  ['Open the cooler.', 'درِ یخدون رو باز کن.', 1, 'cooler', 1], ['Close the cooler.', 'درِ یخدون رو ببند.', 1, 'cooler', 0],
  ['Put the boat in the water.', 'قایق رو بذار تو آب.', 1, 'boat', 'sea'], ['Put the flag on the sandcastle.', 'پرچم رو بذار رو قلعه‌ی شنی.', 1, 'flag', 'castle'],
  ['Give the ice cream to Dad.', 'بستنی رو بده به بابا.', 1, 'icecream', 'dad'], ['Put the hat on Dad\'s head.', 'کلاه رو بذار رو سر بابا.', 1, 'hat', 'head'],
  ['Give the ball to the cat.', 'توپ رو بده به گربه.', 1, 'ball', 'cat'], ['Put the juice in the cooler.', 'آبمیوه رو بذار تو یخدون.', 1, 'juice', 'cooler'],
  ['Throw the ball into the sea.', 'توپ رو بنداز تو دریا.', 2, 'ball', 'sea'], ['Put the swim ring in the water.', 'تیوپ رو بذار تو آب.', 2, 'ring', 'sea'],
  ['Put the shell on the sandcastle.', 'صدف رو بذار رو قلعه‌ی شنی.', 2, 'shell', 'castle'], ['Put the towel on the chair.', 'حوله رو بذار رو صندلی.', 2, 'towel', 'chair'],
  ['Give the sunscreen to Dad.', 'ضدآفتاب رو بده به بابا.', 2, 'sunscreen', 'dad'], ['Give the corn to Dad.', 'بلال رو بده به بابا.', 2, 'corn', 'dad'],
  ['Give the camera to Dad.', 'دوربین رو بده به بابا.', 2, 'camera', 'dad'], ['Put the glasses on the cat.', 'عینک رو بزن به گربه.', 2, 'glasses', 'cat'],
  ['Don\'t touch the sandcastle!', 'به قلعه‌ی شنی دست نزن!', 2, 'no', 'castle'], ['Don\'t open the cooler!', 'درِ یخدون رو باز نکن!', 2, 'no', 'cooler'],
  ['Put the bucket on Dad\'s head.', 'سطل رو بذار رو سر بابا.', 3, 'bucket', 'head'], ['Put the bucket on the sandcastle.', 'سطل رو بذار رو قلعه‌ی شنی.', 3, 'bucket', 'castle'],
  ['Put the cat on the chair.', 'گربه رو بذار رو صندلی.', 3, 'cat', 'chair'], ['Throw the shoe into the sea.', 'کفش رو بنداز تو دریا.', 3, 'shoe', 'sea'],
  ['Put the shovel in the cooler.', 'بیلچه رو بذار تو یخدون.', 3, 'shovel', 'cooler'], ['Put the shell on Dad\'s head.', 'صدف رو بذار رو سر بابا.', 3, 'shell', 'head'],
]);
PLACE('picnic', ['Now, let\'s go on a picnic!', 'حالا بریم پیک‌نیک!'], [
  ['Light the fire.', 'آتیش رو روشن کن.', 1, 'fire', 1], ['Put out the fire.', 'آتیش رو خاموش کن.', 1, 'fire', 0],
  ['Open the trunk.', 'صندوق‌عقب رو باز کن.', 1, 'trunk', 1], ['Close the trunk.', 'صندوق‌عقب رو ببند.', 1, 'trunk', 0],
  ['Open the tent.', 'درِ چادر رو باز کن.', 1, 'tent', 1], ['Close the tent.', 'درِ چادر رو ببند.', 1, 'tent', 0],
  ['Put the kebab on the grill.', 'کباب رو بذار رو منقل.', 1, 'kebab', 'fire'], ['Give the kebab to Dad.', 'کباب رو بده به بابا.', 1, 'kebab', 'dad'],
  ['Give the tea to Dad.', 'چایی رو بده به بابا.', 1, 'tea', 'dad'], ['Put the watermelon in the river.', 'هندونه رو بذار تو رودخونه.', 1, 'watermelon', 'river'],
  ['Put the ball in the trunk.', 'توپ رو بذار تو صندوق‌عقب.', 1, 'ball', 'trunk'], ['Give the bread to the cat.', 'نون رو بده به گربه.', 1, 'bread', 'cat'],
  ['Put the corn on the grill.', 'بلال رو بذار رو منقل.', 2, 'corn', 'fire'], ['Put the blanket in the tent.', 'پتو رو بذار تو چادر.', 2, 'blanket', 'tent'],
  ['Put the pillow in the tent.', 'بالش رو بذار تو چادر.', 2, 'pillow', 'tent'], ['Put the juice in the river.', 'آبمیوه رو بذار تو رودخونه.', 2, 'juice', 'river'],
  ['Put the kite in the trunk.', 'بادبادک رو بذار تو صندوق‌عقب.', 2, 'kite', 'trunk'], ['Throw away the corn.', 'بلال رو بنداز دور.', 2, 'corn', 'bin'],
  ['Throw away the juice.', 'آبمیوه رو بنداز دور.', 2, 'juice', 'bin'], ['Give the kebab to the cat.', 'کباب رو بده به گربه.', 2, 'kebab', 'cat'],
  ['Give the kite to Dad.', 'بادبادک رو بده به بابا.', 2, 'kite', 'dad'], ['Don\'t touch the kebab!', 'به کباب دست نزن!', 2, 'no', 'kebab'],
  ['Put the tomato on the grill.', 'گوجه رو بذار رو منقل.', 2, 'tomato', 'fire'], ['Don\'t open the trunk!', 'صندوق‌عقب رو باز نکن!', 3, 'no', 'trunk'],
  ['Put the pillow on Dad\'s head.', 'بالش رو بذار رو سر بابا.', 3, 'pillow', 'head'], ['Put the watermelon in the trunk.', 'هندونه رو بذار تو صندوق‌عقب.', 3, 'watermelon', 'trunk'],
  ['Put the cat in the tent.', 'گربه رو بذار تو چادر.', 3, 'cat', 'tent'], ['Put the shoe on the grill.', 'کفش رو بذار رو منقل.', 3, 'shoe', 'fire'],
  ['Put the tomato on Dad\'s head.', 'گوجه رو بذار رو سر بابا.', 3, 'tomato', 'head'],
]);
PLACE('shop', ['Now, let\'s go shopping!', 'حالا بریم خرید!'], [
  ['Open the freezer.', 'درِ فریزر رو باز کن.', 1, 'freezer', 1], ['Close the freezer.', 'درِ فریزر رو ببند.', 1, 'freezer', 0],
  ['Turn on the fan.', 'پنکه رو روشن کن.', 1, 'fan', 1], ['Turn off the fan.', 'پنکه رو خاموش کن.', 1, 'fan', 0],
  ['Ring the bell.', 'زنگ رو بزن.', 1, 'bell', 1], ['Give the coin to the shopkeeper.', 'سکه رو بده به مغازه‌دار.', 1, 'coin', 'seller'],
  ['Put the milk in the cart.', 'شیر رو بذار تو چرخ خرید.', 1, 'milk', 'cart'], ['Put the bread in the cart.', 'نون رو بذار تو چرخ خرید.', 1, 'bread', 'cart'],
  ['Put the juice in the cart.', 'آبمیوه رو بذار تو چرخ خرید.', 1, 'juice', 'cart'], ['Put the ice cream in the freezer.', 'بستنی رو بذار تو فریزر.', 1, 'icecream', 'freezer'],
  ['Give the apple to Dad.', 'سیب رو بده به بابا.', 1, 'apple', 'dad'], ['Give the milk to the cat.', 'شیر رو بده به گربه.', 1, 'milk', 'cat'],
  ['Weigh the tomato.', 'گوجه رو وزن کن.', 2, 'tomato', 'scale'], ['Weigh the carrot.', 'هویج رو وزن کن.', 2, 'carrot', 'scale'],
  ['Weigh the watermelon.', 'هندونه رو وزن کن.', 2, 'watermelon', 'scale'], ['Put the eggs in the cart.', 'تخم‌مرغ رو بذار تو چرخ خرید.', 2, 'egg', 'cart'],
  ['Put the cheese back on the shelf.', 'پنیر رو برگردون تو قفسه.', 2, 'cheese', 'shelf'], ['Put the juice back on the shelf.', 'آبمیوه رو برگردون تو قفسه.', 2, 'juice', 'shelf'],
  ['Put the bread back on the shelf.', 'نون رو برگردون تو قفسه.', 2, 'bread', 'shelf'], ['Give the chocolate to Dad.', 'شکلات رو بده به بابا.', 2, 'choc', 'dad'],
  ['Give the banana to the shopkeeper.', 'موز رو بده به مغازه‌دار.', 2, 'banana', 'seller'], ['Don\'t touch the chocolate!', 'به شکلات دست نزن!', 2, 'no', 'choc'],
  ['Don\'t open the freezer!', 'درِ فریزر رو باز نکن!', 2, 'no', 'freezer'], ['Hide the chocolate in the cart.', 'شکلات رو تو چرخ خرید قایم کن.', 2, 'choc', 'cart'],
  ['Weigh the cat.', 'گربه رو وزن کن.', 3, 'cat', 'scale'], ['Put the cat in the cart.', 'گربه رو بذار تو چرخ خرید.', 3, 'cat', 'cart'],
  ['Put the watermelon on Dad\'s head.', 'هندونه رو بذار رو سر بابا.', 3, 'watermelon', 'head'], ['Put the carrot on Dad\'s head.', 'هویج رو بذار رو سر بابا.', 3, 'carrot', 'head'],
]);
PLACE('airport', ['Now, let\'s go to the airport!', 'حالا بریم فرودگاه!'], [
  ['Start the belt.', 'نوار رو راه بنداز.', 1, 'belt', 1], ['Stop the belt.', 'نوار رو نگه دار.', 1, 'belt', 0],
  ['Open the suitcase.', 'چمدون رو باز کن.', 1, 'case', 1], ['Close the suitcase.', 'چمدون رو ببند.', 1, 'case', 0],
  ['Give the passport to the officer.', 'پاسپورت رو بده به مأمور.', 1, 'passport', 'officer'], ['Give the ticket to Dad.', 'بلیت رو بده به بابا.', 1, 'ticket', 'dad'],
  ['Put the phone in the tray.', 'گوشی رو بذار تو سینی.', 1, 'phone', 'tray'], ['Put the keys in the tray.', 'کلیدها رو بذار تو سینی.', 1, 'keys', 'tray'],
  ['Pack the shirt.', 'پیرهن رو بذار تو چمدون.', 1, 'shirt', 'case'], ['Put the hat on Dad\'s head.', 'کلاه رو بذار رو سر بابا.', 1, 'hat', 'head'],
  ['Put the laptop in the tray.', 'لپ‌تاپ رو بذار تو سینی.', 1, 'laptop', 'tray'], ['Give the ticket to the officer.', 'بلیت رو بده به مأمور.', 2, 'ticket', 'officer'],
  ['Put the coin in the tray.', 'سکه رو بذار تو سینی.', 2, 'coin', 'tray'], ['Put the shoe in the tray.', 'کفش رو بذار تو سینی.', 2, 'shoe', 'tray'],
  ['Pack the camera.', 'دوربین رو بذار تو چمدون.', 2, 'camera', 'case'], ['Pack the socks.', 'جوراب‌ها رو بذار تو چمدون.', 2, 'socks', 'case'],
  ['Pack the teddy bear.', 'خرسی رو بذار تو چمدون.', 2, 'bear', 'case'], ['Throw away the water bottle.', 'بطری آب رو بنداز دور.', 2, 'bottle', 'bin'],
  ['Give the water bottle to Dad.', 'بطری آب رو بده به بابا.', 2, 'bottle', 'dad'], ['Put the headphones on Dad\'s head.', 'هدفون رو بذار رو سر بابا.', 2, 'headphones', 'head'],
  ['Don\'t touch the passport!', 'به پاسپورت دست نزن!', 2, 'no', 'passport'], ['Don\'t open the suitcase!', 'چمدون رو باز نکن!', 2, 'no', 'case'],
  ['Put the cat in the suitcase.', 'گربه رو بذار تو چمدون.', 3, 'cat', 'case'], ['Put the cat in the tray.', 'گربه رو بذار تو سینی.', 3, 'cat', 'tray'],
  ['Hide the chocolate in the suitcase.', 'شکلات رو تو چمدون قایم کن.', 3, 'choc', 'case'], ['Give the chocolate to the officer.', 'شکلات رو بده به مأمور.', 3, 'choc', 'officer'],
  ['Put the teddy bear in the tray.', 'خرسی رو بذار تو سینی.', 3, 'bear', 'tray'], ['Put the shoe on Dad\'s head.', 'کفش رو بذار رو سر بابا.', 3, 'shoe', 'head'],
]);
PLACE('bath', ['Now, the bathroom!', 'حالا نوبتِ حمومه!'], [
  ['Turn on the shower.', 'دوش رو باز کن.', 1, 'shower', 1], ['Turn off the shower.', 'دوش رو ببند.', 1, 'shower', 0],
  ['Open the toilet lid.', 'درِ توالت رو باز کن.', 1, 'lid', 1], ['Close the toilet lid.', 'درِ توالت رو ببند.', 1, 'lid', 0],
  ['Flush the toilet.', 'سیفون رو بکش.', 1, 'flush', 1], ['Put the duck in the bathtub.', 'اردک رو بذار تو وان.', 1, 'duck', 'tub'],
  ['Put the toothbrush in the cup.', 'مسواک رو بذار تو لیوان.', 1, 'toothbrush', 'mug'], ['Hang up the towel.', 'حوله رو آویزون کن.', 1, 'towel', 'rack'],
  ['Give the soap to Dad.', 'صابون رو بده به بابا.', 1, 'soap', 'dad'], ['Put the socks in the washing machine.', 'جوراب‌ها رو بنداز تو ماشین لباسشویی.', 1, 'socks', 'washer'],
  ['Turn on the washing machine.', 'ماشین لباسشویی رو روشن کن.', 2, 'washer', 1], ['Turn off the washing machine.', 'ماشین لباسشویی رو خاموش کن.', 2, 'washer', 0],
  ['Put the shirt in the washing machine.', 'پیرهن رو بنداز تو ماشین لباسشویی.', 2, 'shirt', 'washer'], ['Clean the mirror with the sponge.', 'آینه رو با اسفنج تمیز کن.', 2, 'sponge', 'mirror'],
  ['Put the toothpaste in the cup.', 'خمیردندون رو بذار تو لیوان.', 2, 'toothpaste', 'mug'], ['Put the comb in the cup.', 'شونه رو بذار تو لیوان.', 2, 'comb', 'mug'],
  ['Throw away the toilet paper.', 'دستمال توالت رو بنداز دور.', 2, 'paper', 'bin'], ['Give the shampoo to Dad.', 'شامپو رو بده به بابا.', 2, 'shampoo', 'dad'],
  ['Give the towel to Dad.', 'حوله رو بده به بابا.', 2, 'towel', 'dad'], ['Put the boat in the bathtub.', 'قایق رو بذار تو وان.', 2, 'boat', 'tub'],
  ['Don\'t open the toilet lid!', 'درِ توالت رو باز نکن!', 2, 'no', 'lid'], ['Don\'t touch the soap!', 'به صابون دست نزن!', 2, 'no', 'soap'],
  ['Put the duck on Dad\'s head.', 'اردک رو بذار رو سر بابا.', 3, 'duck', 'head'], ['Put the toilet paper on Dad\'s head.', 'دستمال توالت رو بذار رو سر بابا.', 3, 'paper', 'head'],
  ['Put the sponge on Dad\'s head.', 'اسفنج رو بذار رو سر بابا.', 3, 'sponge', 'head'], ['Put the phone in the washing machine.', 'گوشی رو بنداز تو ماشین لباسشویی.', 3, 'phone', 'washer'],
  ['Put the shoe in the bathtub.', 'کفش رو بذار تو وان.', 3, 'shoe', 'tub'], ['Throw away the comb.', 'شونه رو بنداز دور.', 3, 'comb', 'bin'],
]);
PLACE('school', ['Now, let\'s go to school!', 'حالا بریم مدرسه!'], [
  ['Open the window.', 'پنجره رو باز کن.', 1, 'window', 1], ['Close the window.', 'پنجره رو ببند.', 1, 'window', 0],
  ['Turn on the fan.', 'پنکه رو روشن کن.', 1, 'fan', 1], ['Turn off the fan.', 'پنکه رو خاموش کن.', 1, 'fan', 0],
  ['Ring the bell.', 'زنگ رو بزن.', 1, 'bell', 1], ['Spin the globe.', 'کره‌ی زمین رو بچرخون.', 1, 'globe', 1],
  ['Put the pencil in the bag.', 'مداد رو بذار تو کیف.', 1, 'pencil', 'bag'], ['Put the book on the desk.', 'کتاب رو بذار رو میز.', 1, 'book', 'desk'],
  ['Put the apple on the desk.', 'سیب رو بذار رو میز.', 1, 'apple', 'desk'], ['Give the pencil to Dad.', 'مداد رو بده به بابا.', 1, 'pencil', 'dad'],
  ['Clean the board with the eraser.', 'تخته رو با پاک‌کن پاک کن.', 1, 'eraser', 'board'], ['Give the ball to the cat.', 'توپ رو بده به گربه.', 1, 'ball', 'cat'],
  ['Put the ruler in the bag.', 'خط‌کش رو بذار تو کیف.', 2, 'ruler', 'bag'], ['Put the scissors on the shelf.', 'قیچی رو بذار تو قفسه.', 2, 'scissors', 'shelf'],
  ['Put the glue on the shelf.', 'چسب رو بذار تو قفسه.', 2, 'glue', 'shelf'], ['Put the book in the bag.', 'کتاب رو بذار تو کیف.', 2, 'book', 'bag'],
  ['Give the ruler to Dad.', 'خط‌کش رو بده به بابا.', 2, 'ruler', 'dad'], ['Give the glasses to Dad.', 'عینک رو بده به بابا.', 2, 'glasses', 'dad'],
  ['Throw away the banana.', 'موز رو بنداز دور.', 2, 'banana', 'bin'], ['Throw away the glue.', 'چسب رو بنداز دور.', 2, 'glue', 'bin'],
  ['Don\'t touch the scissors!', 'به قیچی دست نزن!', 2, 'no', 'scissors'], ['Don\'t open the window!', 'پنجره رو باز نکن!', 2, 'no', 'window'],
  ['Put the book on Dad\'s head.', 'کتاب رو بذار رو سر بابا.', 3, 'book', 'head'], ['Put the apple on Dad\'s head.', 'سیب رو بذار رو سر بابا.', 3, 'apple', 'head'],
  ['Hide the chocolate in the bag.', 'شکلات رو تو کیف قایم کن.', 3, 'choc', 'bag'], ['Put the shoe on the desk.', 'کفش رو بذار رو میز.', 3, 'shoe', 'desk'],
  ['Put the cat on the desk.', 'گربه رو بذار رو میز.', 3, 'cat', 'desk'], ['Throw away the ruler.', 'خط‌کش رو بنداز دور.', 3, 'ruler', 'bin'],
]);
PLACE('party', ['Now, the birthday party!', 'حالا نوبتِ جشن تولده!'], [
  ['Light the candles.', 'شمع‌ها رو روشن کن.', 1, 'candles', 1], ['Blow out the candles.', 'شمع‌ها رو فوت کن.', 1, 'candles', 0],
  ['Turn on the music.', 'آهنگ رو روشن کن.', 1, 'music', 1], ['Turn off the music.', 'آهنگ رو خاموش کن.', 1, 'music', 0],
  ['Pop the balloon.', 'بادکنک رو بترکون.', 1, 'balloon', 1], ['Open the door.', 'در رو باز کن.', 1, 'door', 1], ['Close the door.', 'در رو ببند.', 1, 'door', 0],
  ['Put the party hat on Dad\'s head.', 'کلاه تولد رو بذار رو سر بابا.', 1, 'partyhat', 'head'], ['Put the party hat on the cat.', 'کلاه تولد رو بذار رو سر گربه.', 1, 'partyhat', 'cat'],
  ['Give the present to Dad.', 'کادو رو بده به بابا.', 1, 'present', 'dad'], ['Give the popcorn to Dad.', 'پاپ‌کورن رو بده به بابا.', 1, 'popcorn', 'dad'],
  ['Put the plate on the table.', 'بشقاب رو بذار رو میز.', 1, 'plate', 'table'], ['Put the present on the table.', 'کادو رو بذار رو میز.', 2, 'present', 'table'],
  ['Put the juice on the table.', 'آبمیوه رو بذار رو میز.', 2, 'juice', 'table'], ['Put the fork on the table.', 'چنگال رو بذار رو میز.', 2, 'fork', 'table'],
  ['Give the camera to Dad.', 'دوربین رو بده به بابا.', 2, 'camera', 'dad'], ['Give the ice cream to the cat.', 'بستنی رو بده به گربه.', 2, 'icecream', 'cat'],
  ['Hide the present under the table.', 'کادو رو زیر میز قایم کن.', 2, 'present', 'below'], ['Put the ball under the table.', 'توپ رو بذار زیر میز.', 2, 'ball', 'below'],
  ['Don\'t touch the present!', 'به کادو دست نزن!', 2, 'no', 'present'], ['Don\'t open the door!', 'در رو باز نکن!', 2, 'no', 'door'],
  ['Give the candle to Dad.', 'شمع رو بده به بابا.', 2, 'candle', 'dad'], ['Put the cake on Dad\'s head.', 'کیک رو بذار رو سر بابا.', 3, 'cake', 'head'],
  ['Put the popcorn on Dad\'s head.', 'پاپ‌کورن رو بذار رو سر بابا.', 3, 'popcorn', 'head'], ['Give the cake to the cat.', 'کیک رو بده به گربه.', 3, 'cake', 'cat'],
  ['Put the shoe on the table.', 'کفش رو بذار رو میز.', 3, 'shoe', 'table'], ['Put the cat under the table.', 'گربه رو بذار زیر میز.', 3, 'cat', 'below'],
]);
/* حرف بابا وقتی چیزی به او می‌دهند */
const DAD_GIVE = {
  apple: 'به‌به! مرسی باباجان!', banana: 'مرسی! پوستش رو نندازی زمین!', cup: 'دستت درد نکنه!', tea: 'آخیش! چایی می‌چسبه!', glasses: 'آخیش! حالا شد!', book: 'بازم درس؟!', keys: 'کجا بودن اینا؟!', phone: 'بَه! گوشیم!', umbrella: 'مگه داره بارون میاد؟', choc: 'هیس! به مامان نگو!', bear: 'این چیه؟! خب… باشه.',
  watermelon: 'به شرط چاقو؟!', bread: 'نون تازه! به‌به!', icecream: 'آخ آخ، دندونم!', corn: 'بلالیه بلال!', kebab: 'به این میگن کباب!', sunscreen: 'من که سوختم رفت!', camera: 'بگو سیب!', kite: 'بچه که بودم، سلطانش بودم!', ticket: 'صندلیِ دمِ پنجره‌ست؟', bottle: 'سلام بر حسین!', soap: 'یعنی بو میدم؟!', shampoo: 'برای کدوم مو؟!', towel: 'بی‌زحمت روتو بکن اون‌ور!', pencil: 'چشم، مشقم رو می‌نویسم!', ruler: 'خانم معلم، نزن!', present: 'برای من؟! وای!', popcorn: 'فیلمش کو؟', candle: 'چند سالم شد مگه؟!',
};
const DAD_EAT = { apple: 1, banana: 1, choc: 1, bread: 1, icecream: 1, corn: 1, kebab: 1, popcorn: 1, watermelon: 1, tea: 2, cup: 2, bottle: 2, juice: 2 }; // ۱ می‌خورد، ۲ می‌نوشد
