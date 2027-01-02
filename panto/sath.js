/* =====================================================================
   موضوع‌ها، سطح‌ها و مرحله‌های بازیِ تنهایی.
   دو بخش دارد: nm «نمایش» (موسیو ادا درمی‌آورد) و hd «حدسِ کلمه» (راهنماییِ نوشته روی تابلو؛ klid.js).
   هر بخش سه سطح و هر سطح ۳۰ مرحله است: ۲۴ مرحله‌ی موضوعی، و بعدِ هر چهارتا یک «اجرای بزرگ» که همان چهارتا را مرور می‌کند.
   ستاره‌ها با شماره‌ی مرحله ذخیره می‌شوند؛ ترتیبِ TARTIB و KLID را عوض نکن
   ===================================================================== */
/* موضوع‌های نمایش، به ترتیبِ MIM (هر کدام شش نمایش). no: جورِ سؤال، ax: [نمایش، لحظه] برای عکسش */
const MOZOO = [
  { name: 'صبح بخیر', dekor: 'sobh', no: 'kar', ax: [1, 1], rang: '#f0a03a' }, { name: 'آشپزخونه', dekor: 'ashpaz', no: 'kar', ax: [8, 2.3], rang: '#3f9a8a' }, { name: 'ورزشگاه', dekor: 'varzesh', no: 'kar', ax: [13, .9], rang: '#3a7ac8' }, { name: 'کنسرت', dekor: 'konsert', no: 'kar', ax: [18, 1], rang: '#7a3a9a' },
  { name: 'خیابون', dekor: 'khiaboon', no: 'kar', ax: [25, 1], rang: '#d8783a' }, { name: 'خونه‌تکونی', dekor: 'khane', no: 'kar', ax: [34, 3], rang: '#4a9a6a' }, { name: 'باغ‌وحش', dekor: 'jangal', no: 'hey', ax: [37, 3.9], rang: '#3f8a4a' }, { name: 'حال و هوا', dekor: 'hal', no: 'hal', ax: [47, .2], rang: '#d8447a' },
  { name: 'سرِ کار', dekor: 'kar', no: 'kie', ax: [49, 4.4], rang: '#c9602a' }, { name: 'سفر', dekor: 'safar', no: 'kar', ax: [57, 1], rang: '#2f7ab0' }, { name: 'شخصیت‌ها', dekor: 'ghese', no: 'kie', ax: [64, 2.6], rang: '#3a2a7a' }, { name: 'گیر افتادن', dekor: 'khande', no: 'kar', ax: [70, 1.5], rang: '#c4202f' },
  { name: 'کلاسِ درس', dekor: 'kelas', no: 'kar', ax: [73, 1], rang: '#2f8f6a' }, { name: 'پیشِ دکتر', dekor: 'doktor', no: 'kar', ax: [80, 1], rang: '#3aa0b0' }, { name: 'لبِ دریا', dekor: 'sahel', no: 'kar', ax: [88, 3], rang: '#2a9ad0' }, { name: 'جشنِ تولد', dekor: 'tavalod', no: 'kar', ax: [90, 2.2], rang: '#e05a9a' },
  { name: 'مزرعه', dekor: 'mazrae', no: 'kar', ax: [100, 1], rang: '#7a9a3a' }, { name: 'زمستون', dekor: 'barf', no: 'kar', ax: [103, 5.6], rang: '#5a8ac8' }, { name: 'حیاتِ وحش', dekor: 'jangal', no: 'hey', ax: [108, 1], rang: '#8a7a2a' }, { name: 'حسِ امروز', dekor: 'hal', no: 'hal', ax: [115, 2.9], rang: '#b0508a' },
  { name: 'شغلِ رؤیایی', dekor: 'kar', no: 'kie', ax: [121, 1], rang: '#b0482a' }, { name: 'المپیک', dekor: 'varzesh', no: 'kar', ax: [128, 1.6], rang: '#2f6fb0' }, { name: 'توی خونه', dekor: 'khane', no: 'kar', ax: [132, 5.9], rang: '#8a6a3a' }, { name: 'ای وای!', dekor: 'khande', no: 'kar', ax: [141, 2.6], rang: '#a02a5a' },
];
const SATH = [{ name: 'آسون', rang: '#14805f', rang2: '#0b5740' }, { name: 'متوسط', rang: '#d8641a', rang2: '#98420a' }, { name: 'سخت', rang: '#c4202f', rang2: '#85101e' }], BAKHSH = { nm: 'نمایش', hd: 'حدسِ کلمه' }, TEDAD = 30;
const TARTIB = [0, 1, 12, 6, 2, 15, 7, 3, 4, 16, 5, 18, 22, 14, 8, 17, 19, 13, 9, 21, 10, 20, 11, 23];
const bozorg = i => i % 5 === 4, jaye = i => i - floor((i + 1) / 5), mozooOf = (l, i) => TARTIB[(jaye(i) + 8 * l) % 24]; // jaye: چندمین مرحله‌ی موضوعی
/* دکورِ مرحله‌های حدسِ کلمه از روی بسته */
const DEKB = { kar: 'sobh', heyvan: 'jangal', shoghl: 'kar', varzesh: 'varzesh', hes: 'hal', ghaza: 'ashpaz', khane: 'khane', safar: 'safar', madrese: 'kelas', irani: 'khiaboon', gir: 'khande', shakhs: 'ghese', phrasal: 'kelas', estelah: 'khande' };
/* جورِ شش سؤالِ هر مرحله‌ی نمایش. p چهارگزینه، s هجی، o چیدنِ جمله، g جمله‌ی درست کدام است؛ در هر سطح سه‌بار سخت‌تر می‌شود */
const NOE = [[['pppppp', 'pppppppp'], ['ppsppp', 'ppsppspp'], ['psppsp', 'psppsppp']], [['psposp', 'psopspop'], ['posopo', 'opsopsop'], ['sopsos', 'sopsosop']], [['gsogso', 'gsogsogs'], ['osgosg', 'osgosgos'], ['sgosgo', 'sgosgosg']]];

/* ---------- ستاره‌ها ---------- */
const setOf = (j, l) => Store[j][l] || (Store[j][l] = []), starsOf = (j, l, i) => setOf(j, l)[i] || 0, opened = (j, l, i) => i === 0 || starsOf(j, l, i - 1) > 0 || starsOf(j, l, i) > 0;
const nextOf = (j, l) => { for (let i = 0; i < TEDAD; i++) if (!starsOf(j, l, i)) return i; return TEDAD - 1; }, sumOf = (j, l) => setOf(j, l).reduce((n, v) => n + (v || 0), 0), tamoom = (j, l) => { for (let i = 0; i < TEDAD; i++) if (!starsOf(j, l, i)) return false; return true; };

/* ---------- یک مرحله با سؤال‌هایش ---------- */
const namMarhale = (j, l, i) => bozorg(i) ? 'اجرای بزرگ' : j === 'nm' ? MOZOO[mozooOf(l, i)].name : KLID[l][jaye(i)].name;
/* آن‌هایی که قبلاً غلط گفته‌ای جلوتر می‌افتند */
const nutAval = (L, k) => { const S = new Map(L.map(q => [q, Store.nut.includes(k(q)) || !!(window.Daftar && typeof k(q) === 'string' && Daftar.has(k(q)))])); return shuffle(L).sort((a, b) => S.get(b) - S.get(a)); }; // غلط‌های همین‌جا، و کلمه‌هایی که در بازی‌های دیگر غلط گفته (lib/daftar.js)
function bechin(j, l, i) {
  const R = { j, l, i, fin: bozorg(i), name: namMarhale(j, l, i) }, d = [4, 3, 2, 1].map(k => i - k); let Q;
  if (j === 'nm') {
    R.dekor = R.fin ? 'sahne' : MOZOO[mozooOf(l, i)].dekor; const L = R.fin ? shuffle(d.flatMap(k => nutAval(MIM.filter(m => m.a === mozooOf(l, k)), m => m.n).slice(0, 2))) : shuffle(MIM.filter(m => m.a === mozooOf(l, i))), T = NOE[l][floor(i / 10)][R.fin ? 1 : 0]; Q = L.map((m, k) => ({ m, T: T[k % T.length] }));
  } else {
    R.dekor = R.fin ? 'sahne' : DEKB[KLID[l][jaye(i)].b] || 'sahne'; if (R.fin) { const W = d.map(k => nutAval(KLID[l][jaye(k)].L, q => q.w)), x = shuffle([0, 1, 2, 3]).slice(0, 2); Q = shuffle([...W.map(w => w[0]), ...x.map(k => W[k][1])]); } else Q = shuffle(KLID[l][jaye(i)].L); Q = Q.map(q => ({ q, T: 'k' }));
  }
  R.Q = Q; return R;
}
