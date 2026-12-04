/* CHASOVSHIK.UZ — все цены и контакты меняются только здесь.
   Цены в сумах, «от». null = услуга не применяется. */
window.SITE = {
  phone: '+998 95 838 99 99',
  phoneHref: 'tel:+998958389999',
  telegram: 'chasovshikuz_mirobod',       // username менеджера в Telegram (без @)
  instagram: 'https://www.instagram.com/chasovshik.uz/',
  map: 'https://yandex.uz/maps/org/chasovshik_uz/70462933949/',
  address: 'Ташкент, Мирабад Авеню, 66 — внутри автомойки Blackstar',
  hours: 'Ежедневно с 10:00 до 21:00'
};

/* group: раздел тарифа; q — кварц, m — механика; w — гарантия */
window.PRICES = [
  { id: 'diag',     group: 'Механизм', name: 'Диагностика',                       q: 0,      m: 0,      w: '' },
  { id: 'repass',   group: 'Механизм', name: 'Репассаж механизма',                q: 400000, m: 700000, w: '180 дней' },
  { id: 'repair',   group: 'Механизм', name: 'Ремонт часов',                      q: 400000, m: 600000, w: '180 дней' },
  { id: 'manuf',    group: 'Механизм', name: 'Ремонт мануфактурных калибров',     q: null,   m: 800000, w: '180 дней' },
  { id: 'clean',    group: 'Механизм', name: 'Ультразвуковая чистка',             q: 150000, m: 150000, w: '' },

  { id: 'polish',   group: 'Корпус и браслет', name: 'Полировка корпуса',          q: 600000, m: 600000, w: '' },
  { id: 'rhodium',  group: 'Корпус и браслет', name: 'Родирование корпуса или браслета', q: 800000, m: 800000, w: '' },
  { id: 'strap',    group: 'Корпус и браслет', name: 'Замена ремешка или браслета', q: 250000, m: 250000, w: '' },
  { id: 'braceRep', group: 'Корпус и браслет', name: 'Ремонт браслета или застёжки', q: 100000, m: 100000, w: '' },
  { id: 'fit',      group: 'Корпус и браслет', name: 'Подгонка браслета по руке',  q: 50000,  m: 50000,  w: '' },

  { id: 'glass',    group: 'Стекло и циферблат', name: 'Замена или полировка стекла', q: 150000, m: 150000, w: '' },
  { id: 'hands',    group: 'Стекло и циферблат', name: 'Установка или замена стрелок и цифр', q: 100000, m: 100000, w: '' },

  { id: 'batt',     group: 'Батарейки', name: 'Замена батарейки',                    q: 50000,  m: null,   w: '' },
  { id: 'renata',   group: 'Батарейки', name: 'Швейцарская батарейка Renata',        q: 100000, m: null,   w: '1 год' }
];

/* Подписи этапов сборки в hero: какая деталь — какая услуга */
window.STAGES = [
  { title: 'Механизм',  service: 'Репассаж механизма',          price: 'repass' },
  { title: 'Циферблат', service: 'Установка стрелок и цифр',    price: 'hands' },
  { title: 'Корпус',    service: 'Ультразвуковая чистка',       price: 'clean' },
  { title: 'Браслет',   service: 'Замена и подгонка браслетов', price: 'fit' },
  { title: 'Безель',    service: 'Полировка корпуса и безеля',  price: 'polish' },
  { title: 'Стекло',    service: 'Замена стекла',               price: 'glass' }
];

/* Язык страницы: ru (корень), uz (/uz/), en (/en/) */
window.LANG = (document.documentElement.lang || 'ru').slice(0, 2);

/* Переводы названий услуг, разделов и этапов. Русский — в PRICES/STAGES выше. */
window.I18N = {
  uz: {
    group: { 'Механизм': 'Mexanizm', 'Корпус и браслет': 'Korpus va bilaguzuk', 'Стекло и циферблат': 'Oyna va siferblat', 'Батарейки': 'Batareyalar' },
    name: {
      diag: 'Diagnostika', repass: 'Mexanizm repassaji (to‘liq servis)', repair: 'Soat ta’miri',
      manuf: 'Manufaktura kalibrlarini ta’mirlash', clean: 'Ultratovushli tozalash',
      polish: 'Korpusni sayqallash', rhodium: 'Korpus yoki bilaguzukni rodiylash',
      strap: 'Tasma yoki bilaguzukni almashtirish', braceRep: 'Bilaguzuk yoki qulfni ta’mirlash',
      fit: 'Bilaguzukni qo‘lga moslash', glass: 'Oynani almashtirish yoki sayqallash',
      hands: 'Millar va raqamlarni o‘rnatish yoki almashtirish', batt: 'Batareyani almashtirish',
      renata: 'Shveytsariya Renata batareyasi'
    },
    w: { '180 дней': '180 kun', '1 год': '1 yil' },
    stage: [
      ['Mexanizm', 'Mexanizm repassaji'], ['Siferblat', 'Millar va raqamlarni o‘rnatish'],
      ['Korpus', 'Ultratovushli tozalash'], ['Bilaguzuk', 'Bilaguzukni almashtirish va moslash'],
      ['Bezel', 'Korpus va bezelni sayqallash'], ['Oyna', 'Oynani almashtirish']
    ],
    free: 'bepul', from: function (n) { return n + '\u00a0so‘mdan'; }, short: function (n) { return n + '\u00a0dan'; },
    th: ['Xizmat', 'Kvars', 'Mexanik', 'Kafolat'],
    kindLabel: { q: ', kvarsli soat', m: ', mexanik soat' }, kindMsg: { q: 'kvarsli', m: 'mexanik' },
    noteFree: 'Ta’mir kerak bo‘lmasa ham, to‘lov olinmaydi.',
    noteBatt: 'Narxga batareya va ish kiradi.',
    noteDiag: 'Aniq narxni bepul diagnostikadan so‘ng aytamiz.',
    noteW: function (w) { return ' Kafolat ' + w + '.'; },
    calcMsg: function (name, k) { return 'Assalomu alaykum! Aniq narxni bilmoqchiman: ' + name + ', ' + k + ' soat. Markasi va modeli: '; },
    tgDefault: 'Assalomu alaykum! Soat ta’miri haqida bilmoqchiman.',
    tagline: 'VAQT BEBAHO',
    cookie: 'Sayt cookie-fayllar, Yandex Metrika va Meta Pixel’dan foydalanadi: tashriflarni hisoblaymiz va saytni qulayroq qilamiz. Ism, telefon kabi shaxsiy ma’lumotlar to‘planmaydi.', cookieOk: 'Tushunarli'
  },
  en: {
    group: { 'Механизм': 'Movement', 'Корпус и браслет': 'Case and bracelet', 'Стекло и циферблат': 'Crystal and dial', 'Батарейки': 'Batteries' },
    name: {
      diag: 'Diagnosis', repass: 'Full movement service', repair: 'Watch repair',
      manuf: 'Manufacture calibre repair', clean: 'Ultrasonic cleaning',
      polish: 'Case polishing', rhodium: 'Rhodium plating of case or bracelet',
      strap: 'Strap or bracelet replacement', braceRep: 'Bracelet or clasp repair',
      fit: 'Bracelet sizing', glass: 'Crystal replacement or polishing',
      hands: 'Hands and numerals fitting or replacement', batt: 'Battery replacement',
      renata: 'Swiss Renata battery'
    },
    w: { '180 дней': '180 days', '1 год': '1 year' },
    stage: [
      ['Movement', 'Full movement service'], ['Dial', 'Hands and numerals fitting'],
      ['Case', 'Ultrasonic cleaning'], ['Bracelet', 'Bracelet replacement and sizing'],
      ['Bezel', 'Case and bezel polishing'], ['Crystal', 'Crystal replacement']
    ],
    free: 'free', from: function (n) { return 'from\u00a0' + n + '\u00a0UZS'; }, short: function (n) { return 'from\u00a0' + n; },
    th: ['Service', 'Quartz', 'Mechanical', 'Warranty'],
    kindLabel: { q: ', quartz watch', m: ', mechanical watch' }, kindMsg: { q: 'quartz', m: 'mechanical' },
    noteFree: 'Free of charge, even if no repair is needed.',
    noteBatt: 'The price includes the battery and labour.',
    noteDiag: 'We’ll give you the exact price after a free diagnosis.',
    noteW: function (w) { return ' Warranty: ' + w + '.'; },
    calcMsg: function (name, k) { return 'Hello! I’d like an exact price: ' + name + ', ' + k + ' watch. Brand and model: '; },
    tgDefault: 'Hello! I’d like to ask about a watch repair.',
    tagline: 'TIME IS PRICELESS',
    cookie: 'This site uses cookies, Yandex Metrica and Meta Pixel to count visits and improve the site. We don’t collect personal data such as your name or phone number.', cookieOk: 'Got it'
  },
  ru: {
    free: 'бесплатно', from: function (n) { return 'от\u00a0' + n + '\u00a0сум'; }, short: function (n) { return 'от\u00a0' + n; },
    th: ['Услуга', 'Кварц', 'Механика', 'Гарантия'],
    kindLabel: { q: ', кварцевые часы', m: ', механические часы' }, kindMsg: { q: 'кварцевые', m: 'механические' },
    noteFree: 'Без оплаты, даже если ремонт не понадобится.',
    noteBatt: 'Цена включает батарейку и работу.',
    noteDiag: 'Точную цену назовём после бесплатной диагностики.',
    noteW: function (w) { return ' Гарантия ' + w + '.'; },
    calcMsg: function (name, k) { return 'Здравствуйте! Хочу узнать точную цену: ' + name.toLowerCase() + ', ' + k + ' часы. Марка и модель: '; },
    tgDefault: 'Здравствуйте! Хочу узнать про ремонт часов.',
    tagline: 'ВРЕМЯ БЕСЦЕННО',
    cookie: 'Сайт использует cookie, Яндекс Метрику и Meta Pixel: считаем посещения и делаем сайт удобнее. Имя, телефон и другие личные данные не собираем.', cookieOk: 'Понятно'
  }
};
window.T = window.I18N[window.LANG] || window.I18N.ru;

/* применяем перевод к PRICES и STAGES (группа остаётся ключом для логики в g0) */
(function () {
  var t = window.T;
  window.PRICES.forEach(function (p) {
    p.g0 = p.group;
    if (t.group) p.group = t.group[p.group] || p.group;
    if (t.name && t.name[p.id]) p.name = t.name[p.id];
    if (t.w && p.w) p.w = t.w[p.w] || p.w;
  });
  if (t.stage) window.STAGES.forEach(function (s, i) { s.title = t.stage[i][0]; s.service = t.stage[i][1]; });
})();

function _num(v) { return String(v).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0'); }
window.fmtPrice = function (v) {
  if (v === 0) return window.T.free;
  if (v == null) return '—';
  return window.T.from(_num(v));
};
window.fmtShort = function (v) {
  if (v === 0) return window.T.free;
  if (v == null) return '—';
  return window.T.short(_num(v));
};
window.priceOf = function (id) {
  var p = window.PRICES.find(function (x) { return x.id === id; });
  if (!p) return '';
  var v = p.q == null ? p.m : (p.m == null ? p.q : Math.min(p.q, p.m));
  return window.fmtPrice(v);
};
