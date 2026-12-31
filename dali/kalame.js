/* =====================================================================
   کلمه‌های «دالی موشه»: پنجاه‌وهفت جا و هر جا شش چیزِ قایم‌شده
   هر کلمه: [مدل، انگلیسی، فارسی، جمله‌ی بامزه]
   k جورِ سؤال: the «Where's the…»، are جمع، my بدنِ موشی، name آدم‌ها، one رنگ، num عدد، sham شمع، who کار، adj حس و صفت، wx هوا، abc حرف، prep جا
   cover چیزی که رویش افتاده، bg پس‌زمینه
   ===================================================================== */
const JAHA = [
  { id: 'pets', fa: 'حیوون‌های خونه', en: 'My pets', say: 'Shh! My pets are hiding!', w: [
    ['cat', 'cat', 'گربه', 'The cat says meow!'], ['dog', 'dog', 'سگ', 'The dog says woof woof!'], ['rabbit', 'rabbit', 'خرگوش', 'The rabbit goes hop, hop, hop!'],
    ['bird', 'bird', 'پرنده', 'The bird says tweet, tweet!'], ['fish', 'fish', 'ماهی', 'The fish goes splash, splash!'], ['turtle', 'turtle', 'لاک‌پشت', 'The turtle is slow. So slow!']] },
  { id: 'farm', fa: 'مزرعه', en: 'The farm', say: "Let's go to the farm!", w: [
    ['cow', 'cow', 'گاو', 'The cow says moo!'], ['sheep', 'sheep', 'گوسفند', 'The sheep says baa!'], ['horse', 'horse', 'اسب', 'The horse goes clip, clop!'],
    ['duck', 'duck', 'اردک', 'The duck says quack, quack!'], ['chicken', 'chicken', 'مرغ', 'The chicken says cluck, cluck!'], ['donkey', 'donkey', 'الاغ', 'The donkey says hee-haw!']] },
  { id: 'fruit', fa: 'میوه‌ها', en: 'Fruit', say: 'Yum! Look at the fruit!', w: [
    ['apple', 'apple', 'سیب', 'Crunch! A red apple!'], ['banana', 'banana', 'موز', 'A yellow banana. Yum!'], ['orange', 'orange', 'پرتقال', 'A sweet, round orange!'],
    ['grapes', 'grapes', 'انگور', 'Little green grapes!', 'are'], ['watermelon', 'watermelon', 'هندونه', 'A big, big watermelon!'], ['strawberry', 'strawberry', 'توت‌فرنگی', 'A little red strawberry!']] },
  { id: 'body', fa: 'بدنِ موشی', en: 'My body', say: "Hello! It's me, Mooshi!", k: 'my', w: [
    ['eyes', 'eyes', 'چشم‌ها', 'Blink, blink! Two eyes!', 'myare'], ['nose', 'nose', 'دماغ', 'Achoo! My nose!'], ['ears', 'ears', 'گوش‌ها', 'Wiggle, wiggle! My ears!', 'myare'],
    ['mouth', 'mouth', 'دهن', 'Ahh! A big mouth!'], ['hands', 'hands', 'دست‌ها', 'Clap, clap! My hands!', 'myare'], ['tummy', 'tummy', 'شکم', 'Tickle, tickle! My tummy!'], ['feet', 'feet', 'پاها', 'Stomp, stomp! My feet!', 'myare']] },
  { id: 'toys', fa: 'اسباب‌بازی‌ها', en: 'Toys', say: 'Where are my toys?', w: [
    ['ball', 'ball', 'توپ', 'Bounce, bounce, bounce!'], ['doll', 'doll', 'عروسک', 'Hello, doll! Come and play!'], ['bear2', 'teddy bear', 'خرس عروسکی', 'A big hug for my teddy bear!'],
    ['robot', 'robot', 'ربات', 'The robot says beep, beep!'], ['blocks', 'blocks', 'مکعب‌ها', 'One, two, three blocks!', 'are'], ['kite', 'kite', 'بادبادک', 'The kite goes up, up, up!']] },
  { id: 'colors', fa: 'رنگ‌ها', en: 'Colors', say: 'So many colors!', k: 'one', w: [
    ['c_red', 'red', 'قرمز', 'Red, like an apple!'], ['c_blue', 'blue', 'آبی', 'Blue, like the sea!'], ['c_yellow', 'yellow', 'زرد', 'Yellow, like the sun!'],
    ['c_green', 'green', 'سبز', 'Green, like a frog!'], ['c_orange', 'orange', 'نارنجی', 'Orange, like a carrot!'], ['c_pink', 'pink', 'صورتی', 'Pink, like a flower!']] },
  { id: 'cars', fa: 'ماشین‌ها', en: 'Things that go', say: 'Beep, beep! Who is coming?', w: [
    ['car', 'car', 'ماشین', 'The car goes vroom, vroom!'], ['bus', 'bus', 'اتوبوس', 'The bus goes beep, beep!'], ['truck', 'truck', 'کامیون', 'The truck goes honk, honk!'],
    ['train', 'train', 'قطار', 'The train goes choo, choo!'], ['plane', 'plane', 'هواپیما', 'The plane flies up in the sky!'], ['boat', 'boat', 'قایق', 'The boat is on the water!']] },
  { id: 'jungle', fa: 'جنگل', en: 'The jungle', say: 'Shh! We are in the jungle!', w: [
    ['lion', 'lion', 'شیر', 'The lion says roar!'], ['elephant', 'elephant', 'فیل', 'The elephant is big. So big!'], ['monkey', 'monkey', 'میمون', 'The monkey likes bananas!'],
    ['giraffe', 'giraffe', 'زرافه', 'The giraffe is tall. So tall!'], ['bear', 'bear', 'خرس', 'The bear likes honey!'], ['zebra', 'zebra', 'گورخر', 'The zebra is black and white!']] },
  { id: 'food', fa: 'صبحونه', en: 'Breakfast', say: "Good morning! It's time for breakfast!", w: [
    ['bread', 'bread', 'نون', 'Warm bread. Yummy!'], ['milk', 'milk', 'شیر', 'White milk. Glug, glug, glug!'], ['egg', 'egg', 'تخم‌مرغ', 'Crack, crack! An egg!'],
    ['cheese', 'cheese', 'پنیر', 'Cheese! I love cheese!'], ['honey', 'honey', 'عسل', 'Sweet, sweet honey!'], ['tea', 'tea', 'چای', 'Hot tea. Be careful!']] },
  { id: 'numbers', fa: 'عددها', en: 'Numbers', say: "Let's count the chicks!", k: 'num', w: [
    ['n1', 'one', 'یک', 'One!'], ['n2', 'two', 'دو', 'One, two!'], ['n3', 'three', 'سه', 'One, two, three!'],
    ['n4', 'four', 'چهار', 'One, two, three, four!'], ['n5', 'five', 'پنج', 'One, two, three, four, five!'], ['n6', 'six', 'شش', 'One, two, three, four, five, six!']] },
  { id: 'clothes', fa: 'لباس‌ها', en: 'Clothes', say: "Let's get dressed!", w: [
    ['shirt', 'shirt', 'پیرهن', 'Put on your shirt!'], ['pants', 'pants', 'شلوار', 'One leg, two legs! Pants!', 'are'], ['dress', 'dress', 'لباسِ دامن‌دار', 'Turn around! A pretty dress!'],
    ['shoes', 'shoes', 'کفش‌ها', 'Put on your shoes!', 'are'], ['socks', 'socks', 'جوراب‌ها', 'Two warm socks!', 'are'], ['coat', 'coat', 'پالتو', "It's cold! Put on your coat!"]] },
  { id: 'family', fa: 'خانواده', en: 'My family', say: 'Knock, knock! Who is home?', k: 'name', w: [
    ['mom', 'Mom', 'مامان', 'I love you, Mom!'], ['dad', 'Dad', 'بابا', 'I love you, Dad!'], ['baby', 'baby', 'نی‌نی', 'Shh! The baby is sleeping!', 'the'],
    ['grandma', 'Grandma', 'مامان‌بزرگ', 'Hello, Grandma!'], ['grandpa', 'Grandpa', 'بابابزرگ', 'Hello, Grandpa!'], ['sister', 'sister', 'خواهر', 'My sister and I play together!', 'sis']] },
  { id: 'sea', fa: 'دریا', en: 'The sea', say: 'Splash! We are in the sea!', w: [
    ['whale', 'whale', 'نهنگ', 'The whale is very, very big!'], ['octopus', 'octopus', 'هشت‌پا', 'The octopus says hello, hello, hello!'], ['crab', 'crab', 'خرچنگ', 'The crab goes snap, snap!'],
    ['dolphin', 'dolphin', 'دلفین', 'The dolphin can jump! Jump!'], ['starfish', 'starfish', 'ستاره‌ی دریایی', 'A star in the sea! A starfish!'], ['shark', 'shark', 'کوسه', 'The shark has big teeth!']] },
  { id: 'bath', fa: 'حموم', en: 'Bath time', say: 'Bath time! Bubbles, bubbles!', w: [
    ['soap', 'soap', 'صابون', 'Wash, wash, wash your hands!'], ['towel', 'towel', 'حوله', 'Dry, dry, dry with a towel!'], ['toothbrush', 'toothbrush', 'مسواک', 'Brush, brush, brush your teeth!'],
    ['comb', 'comb', 'شونه', 'Comb, comb, comb your hair!'], ['sponge', 'sponge', 'لیف', 'Squeeze the sponge! Splash!'], ['shampoo', 'shampoo', 'شامپو', 'So many bubbles! Shampoo!']] },
  { id: 'garden', fa: 'باغچه', en: 'The garden', say: "Let's look in the garden!", w: [
    ['bee', 'bee', 'زنبور', 'The bee says buzz!'], ['butterfly', 'butterfly', 'پروانه', 'The butterfly can fly!'], ['ladybug', 'ladybug', 'کفشدوزک', 'The ladybug has black dots!'],
    ['snail', 'snail', 'حلزون', 'The snail is very slow!'], ['frog', 'frog', 'قورباغه', 'The frog says ribbit, ribbit!'], ['spider', 'spider', 'عنکبوت', 'The spider has eight legs!']] },
  { id: 'shapes', fa: 'شکل‌ها', en: 'Shapes', say: 'Yummy cookies! Look at the shapes!', w: [
    ['s_circle', 'circle', 'دایره', 'Round and round! A circle!'], ['s_square', 'square', 'مربع', 'One, two, three, four sides! A square!'], ['s_triangle', 'triangle', 'مثلث', 'One, two, three sides! A triangle!'],
    ['s_heart', 'heart', 'قلب', 'I love you! A heart!'], ['s_star', 'star', 'ستاره', 'Shine, shine! A star!'], ['s_moon', 'moon', 'ماه', 'Good night! A moon!']] },
  { id: 'party', fa: 'تولد', en: 'The birthday party', say: "Happy birthday! It's a party!", w: [
    ['cake', 'cake', 'کیک', 'Yummy, yummy cake!'], ['candle', 'candle', 'شمع', 'Blow the candle! Whoo!'], ['balloon', 'balloon', 'بادکنک', 'The balloon goes up, up, up!'],
    ['present', 'present', 'کادو', 'A present for you!'], ['icecream', 'ice cream', 'بستنی', 'Cold, cold ice cream!'], ['donut', 'donut', 'دونات', 'A round, pink donut!']] },
  { id: 'home', fa: 'خونه', en: 'My house', say: 'Welcome to my house!', w: [
    ['bed', 'bed', 'تخت', 'Time for bed. Good night!'], ['chair', 'chair', 'صندلی', 'Sit down on the chair!'], ['table', 'table', 'میز', 'Dinner is on the table!'],
    ['lamp', 'lamp', 'چراغ', 'Click! The lamp is on!'], ['clock', 'clock', 'ساعت', 'Tick, tock, tick, tock!'], ['door', 'door', 'در', 'Knock, knock! Open the door!']] },
  { id: 'sky', fa: 'آسمون', en: 'The sky', say: 'Look up! Look at the sky!', w: [
    ['sun', 'sun', 'خورشید', 'Good morning, sun!'], ['moon', 'moon', 'ماه', 'Good night, moon!'], ['star', 'star', 'ستاره', 'Twinkle, twinkle, little star!'],
    ['cloud', 'cloud', 'ابر', 'A soft, white cloud!'], ['rainbow', 'rainbow', 'رنگین‌کمون', 'Red, yellow, green, blue! A rainbow!'], ['rocket', 'rocket', 'موشک', 'Three, two, one, go!']] },
  { id: 'music', fa: 'سازها', en: 'Music', say: "Let's play music!", w: [
    ['drum', 'drum', 'طبل', 'Boom, boom, boom!'], ['guitar', 'guitar', 'گیتار', 'La, la, la! The guitar!'], ['piano', 'piano', 'پیانو', 'Listen to the piano!'],
    ['bell', 'bell', 'زنگوله', 'Ding, ding, ding!'], ['trumpet', 'trumpet', 'شیپور', 'Toot, toot, toot!'], ['whistle', 'whistle', 'سوت', 'Blow the whistle!']] },
  { id: 'snow', fa: 'برف‌بازی', en: 'Snow', say: "Brrr! It's cold! Look at the snow!", w: [
    ['snowman', 'snowman', 'آدم‌برفی', 'Hello, snowman!'], ['penguin', 'penguin', 'پنگوئن', 'The penguin loves the snow!'], ['hat', 'hat', 'کلاه', 'Put on your hat!'],
    ['scarf', 'scarf', 'شال‌گردن', 'A long, warm scarf!'], ['gloves', 'gloves', 'دستکش‌ها', 'Gloves for your hands!', 'are'], ['boots', 'boots', 'چکمه‌ها', 'Boots for your feet!', 'are']] },
  { id: 'actions', fa: 'ورزش', en: "Let's move", say: 'Stand up! Move with me!', k: 'who', w: [
    ['a_jump', 'jump', 'بپر', 'Jump, jump, jump!', '', 'jumping'], ['a_run', 'run', 'بدو', 'Run, run, run!', '', 'running'], ['a_dance', 'dance', 'برقص', 'Dance, dance, dance!', '', 'dancing'],
    ['a_sleep', 'sleep', 'بخواب', 'Shh! Go to sleep!', '', 'sleeping'], ['a_clap', 'clap', 'دست بزن', 'Clap, clap, clap!', '', 'clapping'], ['a_spin', 'spin', 'بچرخ', 'Spin, spin, spin!', '', 'spinning']] },
  { id: 'veg', fa: 'سبزی‌ها', en: 'Vegetables', say: "Let's make some soup!", w: [
    ['carrot', 'carrot', 'هویج', 'Crunch, crunch! A carrot!'], ['tomato', 'tomato', 'گوجه', 'A round, red tomato!'], ['corn', 'corn', 'بلال', 'Yellow corn. Yum, yum!'],
    ['potato', 'potato', 'سیب‌زمینی', 'A big, brown potato!'], ['cucumber', 'cucumber', 'خیار', 'A long, green cucumber!'], ['onion', 'onion', 'پیاز', 'Oh no! The onion makes me cry!']] },
  { id: 'school', fa: 'مهدکودک', en: 'My school', say: "It's time for school!", w: [
    ['book', 'book', 'کتاب', "Open the book. Let's read!"], ['pencil', 'pencil', 'مداد', 'Draw, draw, draw!'], ['bag', 'bag', 'کیف', 'Put it in the bag!'],
    ['scissors', 'scissors', 'قیچی', 'Snip, snip, snip!', 'are'], ['glue', 'glue', 'چسب', 'Sticky, sticky glue!'], ['brush', 'brush', 'قلم‌مو', 'Paint, paint, paint!']] },
  { id: 'feelings', fa: 'حس‌ها', en: 'How do you feel?', say: 'How are you today?', k: 'adj', w: [
    ['f_happy', 'happy', 'خوشحال', "I'm happy! Ha, ha, ha!"], ['f_sad', 'sad', 'ناراحت', "I'm sad. Boo hoo!"], ['f_angry', 'angry', 'عصبانی', "I'm angry! Grrr!"],
    ['f_sleepy', 'sleepy', 'خواب‌آلود', "I'm sleepy. Good night!"], ['f_scared', 'scared', 'ترسیده', "I'm scared! Oh no!"], ['f_hungry', 'hungry', 'گرسنه', "I'm hungry! Yum, yum!"]] },
  { id: 'eid', fa: 'عید نوروز', en: 'Happy Nowruz', say: 'Happy New Year! Happy Nowruz!', w: [
    ['flower', 'flower', 'گل', 'Smell the flower! Mmm!'], ['mirror', 'mirror', 'آینه', 'Who is in the mirror? Me!'], ['coin', 'coin', 'سکه', 'A shiny, gold coin!'],
    ['grass', 'grass', 'سبزه', 'Soft, green grass!'], ['egg2', 'egg', 'تخم‌مرغِ رنگی', 'A pretty egg!'], ['candy', 'candy', 'آب‌نبات', 'Sweet, sweet candy!']] },
];
/* ---------- سی‌ویک جای تازه ---------- */
JAHA.push(
  { id: 'kitchen', fa: 'آشپزخونه', en: 'The kitchen', say: "Let's cook! Come to the kitchen!", w: [
    ['spoon', 'spoon', 'قاشق', 'Open wide! Here comes the spoon!'], ['fork', 'fork', 'چنگال', 'A fork for my spaghetti!'], ['plate', 'plate', 'بشقاب', 'Put the food on the plate!'],
    ['cup', 'cup', 'فنجون', 'A cup of warm milk!'], ['pot', 'pot', 'قابلمه', 'Stir, stir, stir the pot!'], ['fridge', 'fridge', 'یخچال', "Brrr! It's cold in the fridge!"]] },
  { id: 'zoo', fa: 'باغ‌وحش', en: 'The zoo', say: 'Welcome to the zoo!', w: [
    ['tiger', 'tiger', 'ببر', 'The tiger has black stripes!'], ['panda', 'panda', 'پاندا', 'The panda eats and eats. Munch, munch!'], ['crocodile', 'crocodile', 'تمساح', 'Snap, snap, crocodile!'],
    ['hippo', 'hippo', 'اسب آبی', 'The hippo loves the water! Splash!'], ['snake', 'snake', 'مار', 'The snake is long. So long!'], ['kangaroo', 'kangaroo', 'کانگورو', 'Look! A baby kangaroo in the pocket!']] },
  { id: 'birds', fa: 'پرنده‌ها', en: 'Birds', say: 'Look up! So many birds!', w: [
    ['parrot', 'parrot', 'طوطی', 'The parrot says hello, hello, hello!'], ['owl', 'owl', 'جغد', 'The owl says hoo, hoo!'], ['flamingo', 'flamingo', 'فلامینگو', 'The flamingo stands on one leg!'],
    ['peacock', 'peacock', 'طاووس', 'Wow! The peacock has a pretty tail!'], ['swan', 'swan', 'قو', 'The white swan swims on the lake!'], ['chick', 'chick', 'جوجه', 'The chick says cheep, cheep, cheep!']] },
  { id: 'beach', fa: 'ساحل', en: 'The beach', say: 'Hooray! We are at the beach!', w: [
    ['bucket', 'bucket', 'سطل', 'Fill the bucket with sand!'], ['shovel', 'shovel', 'بیلچه', 'Dig, dig, dig with the shovel!'], ['shell', 'shell', 'صدف', 'I can hear the sea in the shell!'],
    ['sandcastle', 'sandcastle', 'قلعه‌ی شنی', "Let's build a sandcastle!"], ['sunglasses', 'sunglasses', 'عینک آفتابی', "It's so sunny! Put on your sunglasses!", 'are'], ['umbrella2', 'umbrella', 'چتر', 'Sit under the umbrella!']] },
  { id: 'space', fa: 'فضا', en: 'Space', say: 'Three, two, one! We are in space!', w: [
    ['astronaut', 'astronaut', 'فضانورد', 'The astronaut can walk on the moon!'], ['alien', 'alien', 'آدم‌فضایی', 'The alien says beep, boop, beep!'], ['planet', 'planet', 'سیاره', 'The planet has a pretty ring!'],
    ['earth', 'Earth', 'زمین', 'Earth is our home!', 'name'], ['ufo', 'spaceship', 'سفینه', 'The spaceship goes zoom!'], ['telescope', 'telescope', 'تلسکوپ', 'Look at the stars with a telescope!']] },
  { id: 'jobs', fa: 'شغل‌ها', en: 'People who help', say: 'Look! Who can help us?', w: [
    ['doctor', 'doctor', 'دکتر', 'The doctor helps me when I am sick!'], ['farmer', 'farmer', 'کشاورز', 'The farmer feeds the cows!'], ['chef', 'chef', 'آشپز', 'The chef makes yummy food!'],
    ['firefighter', 'firefighter', 'آتش‌نشان', 'Hooray for the brave firefighter!'], ['police', 'police officer', 'پلیس', 'Stop! Look! Thank you, police officer!'], ['teacher', 'teacher', 'معلم', 'Good morning, teacher!']] },
  { id: 'castle', fa: 'قصر', en: 'The castle', say: 'Welcome to the magic castle!', w: [
    ['king', 'king', 'پادشاه', 'The king says: more cake, please!'], ['queen', 'queen', 'ملکه', 'The queen waves hello!'], ['princess', 'princess', 'پرنسس', 'The princess loves to dance!'],
    ['dragon', 'dragon', 'اژدها', "Don't be scared! The dragon is nice!"], ['crown', 'crown', 'تاج', 'A shiny, gold crown!'], ['treasure', 'treasure', 'گنج', 'Wow! So much gold! A treasure!']] },
  { id: 'dino', fa: 'دایناسورها', en: 'Dinosaurs', say: 'Roar! The dinosaurs are here!', k: 'adj', w: [
    ['d_big', 'big', 'بزرگ', "I'm big! Boom, boom, boom!"], ['d_small', 'small', 'کوچولو', "I'm small. Look down here!"], ['d_tall', 'tall', 'قدبلند', "I'm tall! I can see the clouds!"],
    ['d_strong', 'strong', 'قوی', "I'm strong! One, two, up!"], ['d_old', 'old', 'پیر', "I'm old. I am one hundred!"], ['d_fast', 'fast', 'تند و سریع', "I'm fast! Zoom, zoom!"]] },
  { id: 'sports', fa: 'ورزشگاه', en: 'Sports', say: "Let's play sports! Go, go, go!", w: [
    ['soccer', 'soccer ball', 'توپِ فوتبال', 'Kick the soccer ball! Goal!'], ['basketball', 'basketball', 'توپِ بسکتبال', 'Bounce, bounce, throw!'], ['racket', 'racket', 'راکت', 'Hit the ball with the racket!'],
    ['skateboard', 'skateboard', 'اسکیت‌برد', 'I can ride my skateboard!'], ['medal', 'medal', 'مدال', 'Number one! A gold medal!'], ['trophy', 'trophy', 'جام', 'We win! A big, gold trophy!']] },
  { id: 'park', fa: 'پارک', en: 'The park', say: "Let's play in the park!", w: [
    ['slide', 'slide', 'سرسره', 'Down, down, down the slide!'], ['swing', 'swing', 'تاب', 'Up, up, up on the swing!'], ['seesaw', 'seesaw', 'الاکلنگ', 'Up and down, up and down! The seesaw!'],
    ['tree', 'tree', 'درخت', 'A tall, green tree!'], ['bench', 'bench', 'نیمکت', 'Sit down on the bench!'], ['scooter', 'scooter', 'اسکوتر', 'Push, push, push the scooter!']] },
  { id: 'build', fa: 'ساختمون‌سازی', en: "Let's build", say: "Let's build a big house!", w: [
    ['hammer', 'hammer', 'چکش', 'Bang, bang, bang!'], ['helmet', 'helmet', 'کلاه ایمنی', 'Put on your yellow helmet!'], ['brick', 'brick', 'آجر', 'One more brick! Up, up, up!'],
    ['digger', 'digger', 'بیل مکانیکی', 'The digger digs a big hole!'], ['ladder', 'ladder', 'نردبون', 'Climb up the ladder!'], ['saw', 'saw', 'اره', 'Cut the wood with a saw!']] },
  { id: 'weather', fa: 'آب‌وهوا', en: 'The weather', say: 'How is the weather today?', k: 'wx', w: [
    ['wx_sunny', 'sunny', 'آفتابی', "It's sunny! Let's go out!"], ['wx_rainy', 'rainy', 'بارونی', "It's rainy! Drip, drop, drip, drop!"], ['wx_windy', 'windy', 'بادی', "It's windy! Hold on to your hat!"],
    ['wx_snowy', 'snowy', 'برفی', "It's snowy! Let's make a snowman!"], ['wx_cloudy', 'cloudy', 'ابری', "It's cloudy. Where is the sun?"], ['wx_stormy', 'stormy', 'توفانی', "It's stormy! Boom, boom!"]] },
  { id: 'night', fa: 'وقتِ خواب', en: 'Bedtime', say: "It's bedtime! Let's get ready!", w: [
    ['pillow', 'pillow', 'بالش', 'A soft pillow for my head!'], ['blanket', 'blanket', 'پتو', 'A warm blanket. So cozy!'], ['pajamas', 'pajamas', 'لباس خواب', 'Put on your pajamas!', 'are'],
    ['slippers', 'slippers', 'دمپایی', 'Look! Bunny slippers!', 'are'], ['alarm', 'alarm clock', 'ساعتِ زنگ‌دار', 'Ring, ring! Wake up!'], ['toothpaste', 'toothpaste', 'خمیردندون', 'A little toothpaste on the brush!']] },
  { id: 'snack', fa: 'خوراکی‌فروشی', en: 'Snack time', say: 'Snack time! What do you want?', w: [
    ['cookie', 'cookie', 'بیسکویت', 'Crunch, crunch! A yummy cookie!'], ['choc', 'chocolate', 'شکلات', 'Mmm! I love chocolate!'], ['lollipop', 'lollipop', 'آب‌نبات چوبی', 'A sweet, pink lollipop!'],
    ['popcorn', 'popcorn', 'پف‌فیل', 'Pop, pop, pop! Popcorn!'], ['juice', 'juice', 'آب‌میوه', 'Orange juice! So good!'], ['pancakes', 'pancakes', 'پنکیک', 'Flip, flip! Hot pancakes!', 'are']] },
  { id: 'lunch', fa: 'ناهار', en: 'Lunch', say: 'Lunch is ready! Come and eat!', w: [
    ['rice', 'rice', 'برنج', 'Hot, white rice. Yum!'], ['soup', 'soup', 'سوپ', 'The soup is hot! Blow on it!'], ['kebab', 'kebab', 'کباب', 'Mmm! This kebab smells so good!'],
    ['salad', 'salad', 'سالاد', 'A big, green salad!'], ['pizza', 'pizza', 'پیتزا', 'One piece of pizza for you!'], ['water', 'water', 'آب', 'Glug, glug! Cold water!']] },
  { id: 'fruit2', fa: 'میوه‌فروشی', en: 'More fruit', say: "More fruit! Let's taste it!", w: [
    ['pineapple', 'pineapple', 'آناناس', 'The pineapple has green hair!'], ['peach', 'peach', 'هلو', 'A soft, sweet peach!'], ['lemon', 'lemon', 'لیمو', 'Ooh! The lemon is sour!'],
    ['pear', 'pear', 'گلابی', 'A sweet, green pear!'], ['cherry', 'cherries', 'گیلاس', 'Two little red cherries!', 'are'], ['pomegranate', 'pomegranate', 'انار', 'So many red seeds! A pomegranate!']] },
  { id: 'forest', fa: 'جنگلِ پاییزی', en: 'The forest', say: "Shh! Let's walk in the forest!", w: [
    ['fox', 'fox', 'روباه', 'The fox has a big, orange tail!'], ['squirrel', 'squirrel', 'سنجاب', 'The squirrel loves nuts!'], ['deer', 'deer', 'گوزن', 'The deer runs in the forest!'],
    ['hedgehog', 'hedgehog', 'جوجه‌تیغی', 'Ouch! The hedgehog is spiky!'], ['mushroom', 'mushroom', 'قارچ', 'A red mushroom with white dots!'], ['leaf', 'leaf', 'برگ', 'The leaf falls down, down, down!']] },
  { id: 'camp', fa: 'اردو', en: 'Camping', say: "Let's go camping!", w: [
    ['tent', 'tent', 'چادر', 'Come in! This is my tent!'], ['fire', 'fire', 'آتیش', 'Be careful! The fire is hot!'], ['flashlight', 'flashlight', 'چراغ‌قوه', 'Click! The flashlight is on!'],
    ['map', 'map', 'نقشه', 'Where are we? Look at the map!'], ['backpack', 'backpack', 'کوله‌پشتی', 'Put it on your back! A backpack!'], ['bottle', 'bottle', 'بطری', 'Cold water in the bottle!']] },
  { id: 'travel', fa: 'فرودگاه', en: 'The airport', say: 'We are going on a trip!', w: [
    ['suitcase', 'suitcase', 'چمدون', 'Pack, pack, pack the suitcase!'], ['ticket', 'ticket', 'بلیت', 'One ticket, please!'], ['passport', 'passport', 'پاسپورت', 'Here is my passport!'],
    ['camera', 'camera', 'دوربین', 'Smile! Click! Say cheese!'], ['helicopter', 'helicopter', 'هلیکوپتر', 'The helicopter goes round and round!'], ['taxi', 'taxi', 'تاکسی', 'Taxi! Taxi! Stop, please!']] },
  { id: 'wheels', fa: 'چرخ‌دارها', en: 'Wheels', say: 'Here they come! Look at the wheels!', w: [
    ['firetruck', 'fire truck', 'ماشینِ آتش‌نشانی', 'The red fire truck is here! Hurry, hurry!'], ['ambulance', 'ambulance', 'آمبولانس', 'The ambulance takes you to the doctor!'], ['policecar', 'police car', 'ماشینِ پلیس', 'The police car is blue and white!'],
    ['tractor', 'tractor', 'تراکتور', 'The green tractor works on the farm!'], ['motorcycle', 'motorcycle', 'موتور', 'Vroom, vroom! A motorcycle!'], ['bike', 'bike', 'دوچرخه', 'Ring, ring! Ride your bike!']] },
  { id: 'clinic', fa: 'دکتربازی', en: "Let's play doctor", say: "Teddy is sick! Let's help him!", w: [
    ['nurse', 'nurse', 'پرستار', 'The nurse is very kind!'], ['bandage', 'bandage', 'باند', 'All better! A bandage!'], ['medicine', 'medicine', 'دارو', 'Teddy takes his medicine. Good job!'],
    ['thermometer', 'thermometer', 'تب‌سنج', 'Are you hot? Look at the thermometer!'], ['stethoscope', 'stethoscope', 'گوشیِ دکتر', 'Boom, boom! I can hear your heart!'], ['tooth', 'tooth', 'دندون', 'A clean, white tooth!']] },
  { id: 'actions2', fa: 'کارهای هر روز', en: 'Every day', say: 'Good morning! What are you doing?', k: 'who', w: [
    ['a_eat', 'eat', 'غذا بخور', 'Eat, eat, eat! Yummy!', '', 'eating'], ['a_drink', 'drink', 'بنوش', 'Drink, drink, drink!', '', 'drinking'], ['a_read', 'read', 'کتاب بخون', 'Read, read, read a book!', '', 'reading'],
    ['a_sing', 'sing', 'آواز بخون', 'Sing, sing, sing a song!', '', 'singing'], ['a_paint', 'paint', 'نقاشی کن', 'Paint, paint, paint a picture!', '', 'painting'], ['a_swim', 'swim', 'شنا کن', 'Swim, swim, swim! Splash!', '', 'swimming']] },
  { id: 'colors2', fa: 'رنگ‌های بیشتر', en: 'More colors', say: 'Look! More colors!', k: 'one', w: [
    ['c_purple', 'purple', 'بنفش', 'Purple, like an eggplant!'], ['c_black', 'black', 'سیاه', 'Black, like the night!'], ['c_white', 'white', 'سفید', 'White, like the snow!'],
    ['c_brown', 'brown', 'قهوه‌ای', 'Brown, like a bear!'], ['c_gray', 'gray', 'خاکستری', 'Gray, like an elephant!'], ['c_gold', 'gold', 'طلایی', 'Gold, like a crown!']] },
  { id: 'numbers2', fa: 'شمع‌های تولد', en: 'Big numbers', say: "Let's count the candles!", k: 'sham', w: [
    ['n7', 'seven', 'هفت', 'Five, six, seven!'], ['n8', 'eight', 'هشت', 'Six, seven, eight!'], ['n9', 'nine', 'نه', 'Seven, eight, nine!'],
    ['n10', 'ten', 'ده', 'Eight, nine, ten!'], ['n11', 'eleven', 'یازده', 'Nine, ten, eleven!'], ['n12', 'twelve', 'دوازده', 'Ten, eleven, twelve!']] },
  { id: 'body2', fa: 'از سر تا پا', en: 'Head to toes', say: "Let's play! From head to toes!", k: 'my', w: [
    ['head', 'head', 'سر', 'Yes, yes, yes! Nod my head!'], ['cheeks', 'cheeks', 'لپ‌ها', 'Pink, pink! My cheeks!', 'myare'], ['whiskers', 'whiskers', 'سبیل‌ها', 'Tickle, tickle! My whiskers!', 'myare'],
    ['arms', 'arms', 'بازوها', 'Up, up! My arms!', 'myare'], ['tail', 'tail', 'دم', 'Look behind me! My tail!'], ['toes', 'toes', 'انگشت‌های پا', 'Wiggle, wiggle! My toes!', 'myare']] },
  { id: 'where', fa: 'جوجه کجاست؟', en: 'Where is it?', say: 'Where is the little chick?', k: 'prep', w: [
    ['p_in', 'in', 'توی', 'In! The chick is in the box!', '', 'in the box'], ['p_on', 'on', 'روی', 'On! The chick is on the box!', '', 'on the box'], ['p_under', 'under', 'زیرِ', 'Under! The chick is under the table!', '', 'under the table'],
    ['p_behind', 'behind', 'پشتِ', 'Behind! The chick is behind the tree!', '', 'behind the tree'], ['p_next', 'next to', 'کنارِ', 'Next to! The chick is next to the ball!', '', 'next to the ball'], ['p_between', 'between', 'بینِ', 'Between! The chick is between two flowers!', '', 'between the flowers']] },
);
const HARFFA = { a: 'اِی', b: 'بی', c: 'سی', d: 'دی', e: 'ای', f: 'اِف', g: 'جی', h: 'اِیچ', i: 'آی', j: 'جِی', k: 'کِی', l: 'اِل', m: 'اِم', n: 'اِن', o: 'اُو', p: 'پی', q: 'کیو', r: 'آر', s: 'اِس', t: 'تی', u: 'یو', v: 'وی', w: 'دابلیو', x: 'اِکس', y: 'وای', z: 'زی' };
const HARFW = { a: 'apple', b: 'ball', c: 'cat', d: 'dog', e: 'egg', f: 'fish', g: 'grapes', h: 'hat', i: 'ice cream', j: 'juice', k: 'kite', l: 'lion', m: 'moon', n: 'nest', o: 'orange', p: 'panda', q: 'queen', r: 'rabbit', s: 'sun', t: 'tiger', u: 'umbrella', v: 'vase', w: 'water', x: 'box', y: 'yogurt', z: 'zebra' };
[['abc1', 'abcdef', "Let's sing the ABC!"], ['abc2', 'ghijkl', 'More letters! Here we go!'], ['abc3', 'mnopqr', 'Letters, letters! Can you find them?'], ['abc4', 'stuvwx', 'Look! New letters!'], ['abc5', 'yzaeio', 'The last letters! Hooray!']].forEach(([id, L, say], i) => JAHA.push({ id, fa: 'الفبا ' + ['یک', 'دو', 'سه', 'چهار', 'پنج'][i], en: 'ABC', say, k: 'abc', w: [...L].map(c => ['l_' + c, c.toUpperCase(), HARFFA[c], c === 'x' ? 'Box ends with X!' : `${c.toUpperCase()} is for ${HARFW[c]}!`]) }));
/* ترتیبِ جاها: چیزهای آشنا اول، الفبا و رنگ و عدد لابه‌لا */
{ const T = 'pets farm fruit body toys colors cars jungle food numbers clothes family sea bath abc1 garden shapes party home zoo sky kitchen music snow actions abc2 veg school feelings birds park beach weather jobs colors2 abc3 snack wheels forest eid where night dino numbers2 lunch abc4 space castle sports clinic body2 fruit2 build travel abc5 actions2 camp'.split(' '); JAHA.sort((a, b) => T.indexOf(a.id) - T.indexOf(b.id)); }
/* شمردنی‌ها برای بازیِ «چند تا؟»: [مدل، جمع]. تعداد از جایش در فهرست می‌آید */
const JAM = { snowman: 'snowmen', tomato: 'tomatoes', potato: 'potatoes', fox: 'foxes', princess: 'princesses', sheep: 'sheep', fish: 'fish', deer: 'deer', baby: 'babies', strawberry: 'strawberries', butterfly: 'butterflies', starfish: 'starfish', octopus: 'octopuses', bus: 'buses', dress: 'dresses', brush: 'brushes', toothbrush: 'toothbrushes', candy: 'candies', leaf: 'leaves', tooth: 'teeth', trophy: 'trophies', peach: 'peaches', bench: 'benches', box: 'boxes', police: 'police officers', cherry: 0, medicine: 0, stethoscope: 0, toothpaste: 0, bread: 0, milk: 0, cheese: 0, honey: 0, tea: 0, soap: 0, shampoo: 0, glue: 0, sun: 0, moon: 0, corn: 0, rice: 0, soup: 0, salad: 0, water: 0, juice: 0, choc: 0, popcorn: 0, treasure: 0, fire: 0, earth: 0, mom: 0, dad: 0, grandma: 0, grandpa: 0, sister: 0, grass: 0, rainbow: 0, piano: 0, bed: 0, door: 0, slide: 0, swing: 0, seesaw: 0, tent: 0, fridge: 0, king: 0, queen: 0, wall: 0, sandcastle: 0, telescope: 0, thermometer: 0, umbrella2: 'umbrellas' };
const NUM = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten'], BIJAM = ['body', 'body2', 'colors', 'colors2', 'numbers', 'numbers2', 'actions', 'actions2', 'feelings', 'dino', 'weather', 'where', 'abc1', 'abc2', 'abc3', 'abc4', 'abc5'];
const SHOMAR = j => BIJAM.includes(j.id) ? [] : j.w.filter(w => JAM[w[0]] !== 0 && w[4] !== 'are').slice(0, 3).map((w, i) => { const n = [3, 5, 4][i], p = JAM[w[0]] || w[1] + 's'; return { w, n, en: `${NUM[n]} ${p}!` }; });
/* وقتی موشی گرسنه می‌شود: [مدل، چیزی که می‌گوید، فارسی] */
const GHAZA = [
  ['apple', 'an apple', 'یه سیب'], ['banana', 'a banana', 'یه موز'], ['cheese', 'some cheese', 'یه کم پنیر'], ['bread', 'some bread', 'یه کم نون'], ['carrot', 'a carrot', 'یه هویج'], ['cake', 'some cake', 'یه کم کیک'],
  ['milk', 'some milk', 'یه کم شیر'], ['egg', 'an egg', 'یه تخم‌مرغ'], ['orange', 'an orange', 'یه پرتقال'], ['strawberry', 'a strawberry', 'یه توت‌فرنگی'], ['corn', 'some corn', 'یه بلال'], ['donut', 'a donut', 'یه دونات'],
];
/* حرف‌های موشی، در همه‌ی جاها */
const HARF = {
  hello: ["Hello! I'm Mooshi! Let's play!", 'Hi! I am Mooshi! Come and play!'], again: ['Hello again!', 'Hi! You are back!'],
  peek: ['Peekaboo!', 'Peekaboo! I see you!', 'Boo! Here I am!'], tap: ['Who is hiding? Tap, tap!', 'Tap, tap! Who is there?', 'What is in here?'], more: ['One more!', 'Who is next?', "What's next?"],
  yay: ['Hooray! We found them all!', 'Yay! You found them all!'], find: ['Now, listen and tap!', 'Are you ready? Listen!'],
  good: ['Good job!', 'Very good!', 'Well done!', 'Super!', 'Yay!', 'Great!', 'Wonderful!', 'You are so smart!'], oops: ['Oh oh! Try again!', 'Hmm! Look again!', 'Listen again!'],
  hide: ['Shh! They are hiding again!', 'Hide and seek! One, two, three!'], ready: ['Ready or not, here I come!', "Okay! Let's find them!"],
  hungry: ["I'm hungry!", 'Oh! I am so hungry!'], yum: ['Yum, yum! Thank you!', 'Mmm! So yummy! Thank you!', 'Yummy! Thank you very much!'], nofood: ['No, thank you!', 'Not that one, please!'],
  stick: ['A sticker for you!', 'You got a sticker!'], dance: ["Let's dance!", 'Dance with me!'], bye: ['Bye-bye! See you soon!'], sleepy: ["I'm so sleepy! Good night!"], next: ["Let's go!", "Here we go!"], pick: ['Where do we go?', 'Pick a place!'],
  /* بازی‌های دورِ دو و سه */
  hobab: ['Look! So many bubbles!', 'Bubbles! Pop, pop, pop!'], badkonak: ['Look! Balloons! Pop them!', 'Wow! So many balloons!'], saye: ['Look at the shadows! Who is it?', 'Shadows! Can you find them?'], bing: ['Look! There it is!', 'Ta-da!'],
  count: ["Let's count! Tap, tap!", 'How many? Count with me!'], size: ['Big or little?', 'Look! Big and little!'], big: ['Where is the big one?', 'Find the big one!'], little: ['Where is the little one?', 'Find the little one!'], bigy: ['Yes! The big one!'], littley: ['Yes! The little one!'], bign: ['This one is big!'], littlen: ['This one is little!'],
  pairs: ['Find two the same!', 'Which two are the same?'], same: ['Yes! They are the same!', 'Hooray! The same!'], notsame: ['Not the same! Try again!', 'Oh! Not the same!'], tidy: ["It's clean-up time!", "Let's clean up! Help me!"], inbox: ['In the box!', 'Put it in the box!'], clean: ['All clean! Thank you!', 'So clean! Good job!'],
  close: ['Close your eyes! No peeking!', 'Shh! Close your eyes!'], open: ['Open your eyes!', 'Okay! Look!'], miss: ['Who is missing?', 'Look! Who is not here?'], jabe: ['What is in the magic box?', 'Shh! Something is in the box!'], sleeping: ['Shh! Mooshi is sleeping. Wake her up!'], wake: ['Good morning! I am awake!'],
  read: ['Read and tap!', 'Can you read it?'], spell: ["Let's spell it!", 'Put the letters in order!'],
  star1: ['One star! Hooray!'], star2: ['Two stars! Wow!'], star3: ['Three stars! You did it!'], again3: ["You know this place! Let's play again!"],
};
const ADADHA = NUM.slice(1).map(n => n + '!');
/* سؤال و جواب‌ها: [کجاست؟، پیداش کن، آره، این اونه]. هم بازی از این می‌خواند و هم برنامه‌ای که صدا را می‌سازد */
const Cap = s => s ? s[0].toUpperCase() + s.slice(1) : '';
const JOMLE = (en, k, ing) => ({
  the: [`Where's the ${en}?`, `Find the ${en}!`, `Yes! The ${en}!`, `That's the ${en}.`],
  are: [`Where are the ${en}?`, `Find the ${en}!`, `Yes! The ${en}!`, `Those are the ${en}.`],
  my: [`Where's my ${en}?`, `Touch my ${en}!`, `Yes! My ${en}!`, `That's my ${en}!`],
  myare: [`Where are my ${en}?`, `Touch my ${en}!`, `Yes! My ${en}!`, `Those are my ${en}!`],
  sis: [`Where's my ${en}?`, `Find my ${en}!`, `Yes! My ${en}!`, `That's my ${en}!`],
  name: [`Where's ${en}?`, `Find ${en}!`, `Yes! It's ${en}!`, `That's ${en}!`],
  one: [`Where's the ${en} one?`, `Find the ${en} one!`, `Yes! ${Cap(en)}!`, `That's ${en}.`],
  num: [en === 'one' ? 'Can you find one chick?' : `Can you find ${en} chicks?`, `Find number ${en}!`, `Yes! ${Cap(en)}!`, en === 'one' ? 'One chick.' : `${Cap(en)} chicks.`],
  who: [`Who is ${ing}?`, `Look! Who is ${ing}?`, `Yes! ${Cap(ing)}!`, `I'm ${ing}!`],
  adj: [`Who is ${en}?`, `Find the ${en} one!`, `Yes! ${Cap(en)}!`, `I'm ${en}!`],
  sham: [`Can you find ${en} candles?`, `Find number ${en}!`, `Yes! ${Cap(en)}!`, `${Cap(en)} candles.`],
  wx: [`Where is it ${en}?`, `Find the ${en} one!`, `Yes! It's ${en}!`, `It's ${en}!`],
  abc: [`Where's the letter ${en}?`, `Find the letter ${en}!`, `Yes! The letter ${en}!`, `That's the letter ${en}.`],
  prep: [`Who is ${ing}?`, `Find the chick ${ing}!`, `Yes! ${Cap(ing)}!`, `This one is ${ing}.`],
}[k]);
const KI = { a_jump: 'کی داره می‌پره؟', a_run: 'کی داره می‌دوه؟', a_dance: 'کی داره می‌رقصه؟', a_sleep: 'کی خوابیده؟', a_clap: 'کی داره دست می‌زنه؟', a_spin: 'کی داره می‌چرخه؟', f_happy: 'کی خوشحاله؟', f_sad: 'کی ناراحته؟', f_angry: 'کی عصبانیه؟', f_sleepy: 'کی خوابش میاد؟', f_scared: 'کی ترسیده؟', f_hungry: 'کی گرسنه‌ست؟', a_eat: 'کی داره غذا می‌خوره؟', a_drink: 'کی داره نوشیدنی می‌خوره؟', a_read: 'کی داره کتاب می‌خونه؟', a_sing: 'کی داره آواز می‌خونه؟', a_paint: 'کی داره نقاشی می‌کشه؟', a_swim: 'کی داره شنا می‌کنه؟', d_big: 'کی بزرگه؟', d_small: 'کی کوچولوئه؟', d_tall: 'کی قدش بلنده؟', d_strong: 'کی قویه؟', d_old: 'کی پیره؟', d_fast: 'کی تند می‌دوه؟', wx_sunny: 'کجا آفتابیه؟', wx_rainy: 'کجا بارون میاد؟', wx_windy: 'کجا باد میاد؟', wx_snowy: 'کجا برف میاد؟', wx_cloudy: 'کجا ابریه؟', wx_stormy: 'کجا توفانه؟', p_in: 'کی توی جعبه‌ست؟', p_on: 'کی روی جعبه‌ست؟', p_under: 'کی زیرِ میزه؟', p_behind: 'کی پشتِ درخته؟', p_next: 'کی کنارِ توپه؟', p_between: 'کی بینِ گل‌هاست؟' };
const FAQ = (id, fa, k) => KI[id] || (k === 'my' || k === 'myare' ? fa + (/ها$/.test(fa) ? 'ی من کو؟' : 'ِ من کو؟') : k === 'sis' ? fa + 'م کو؟' : k === 'one' ? fa + 'ه کو؟' : k === 'num' ? (fa === 'یک' ? 'یه' : fa + ' تا') + ' جوجه کو؟' : k === 'sham' ? fa + ' تا شمع کو؟' : k === 'abc' ? 'حرفِ «' + fa + '» کو؟' : fa + ' کو؟');
if (typeof module !== 'undefined') module.exports = { JAHA, GHAZA, HARF, JOMLE, Cap, SHOMAR, ADADHA };
