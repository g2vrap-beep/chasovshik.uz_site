# -*- coding: utf-8 -*-
"""Собирает /uz/index.html и /en/index.html из русского ru/index.html.
Запуск из корня репозитория:  python3 tools/build_i18n.py
После любых правок русского текста в ru/index.html — добавить перевод сюда и перезапустить.
Названия услуг/цены для таблиц и калькулятора переводятся в js/data.js (window.I18N)."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (русский фрагмент, узбекский, английский) — точные подстроки index.html
T = [
# ---------- head ----------
('<title>Ремонт часов в Ташкенте — часовая мастерская CHASOVSHIK</title>',
 '<title>Toshkentda soat ta’mirlash — CHASOVSHIK soat ustaxonasi</title>',
 '<title>Watch Repair in Tashkent — CHASOVSHIK Watch Service</title>'),
('content="Ремонт швейцарских и японских часов в Ташкенте: репассаж, замена батарейки, стекла, браслета, полировка. Бесплатная диагностика, гарантия до года."',
 'content="Toshkentda Shveytsariya va Yaponiya soatlarini ta’mirlash: repassaj, batareya, oyna va bilaguzuk almashtirish, sayqallash. Bepul diagnostika, 1 yilgacha kafolat."',
 'content="Swiss and Japanese watch repair in Tashkent: full service, battery, crystal and bracelet replacement, polishing. Free diagnosis, up to 1-year warranty."'),
('content="ремонт часов Ташкент, часовая мастерская Ташкент, часовщик Ташкент, репассаж часов, замена батарейки в часах, замена стекла часов, полировка часов, ремонт механических часов, ремонт Rolex Ташкент, soat ta\'mirlash Toshkent"',
 'content="soat ta\'mirlash Toshkent, soat ta’miri, soat ustaxonasi Toshkent, soatsoz Toshkent, soat remont Toshkent, soat batareyasini almashtirish, soat oynasini almashtirish, soat sayqallash, mexanik soat ta\'miri, Rolex ta\'mirlash Toshkent"',
 'content="watch repair Tashkent, watchmaker Tashkent, watch service Tashkent, watch battery replacement Tashkent, watch crystal replacement, watch polishing, mechanical watch repair Uzbekistan, Rolex service Tashkent"'),
('<link rel="canonical" href="https://chasovshik.uz/ru/">',
 '<link rel="canonical" href="https://chasovshik.uz/uz/">',
 '<link rel="canonical" href="https://chasovshik.uz/en/">'),
('<meta name="geo.placename" content="Ташкент">', '<meta name="geo.placename" content="Toshkent">', '<meta name="geo.placename" content="Tashkent">'),
('<meta property="og:locale" content="ru_RU">',
 '<meta property="og:locale" content="uz_UZ">\n<meta property="og:locale:alternate" content="ru_RU">\n<meta property="og:locale:alternate" content="en_US">',
 '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="ru_RU">\n<meta property="og:locale:alternate" content="uz_UZ">'),
('<meta property="og:url" content="https://chasovshik.uz/ru/">', '<meta property="og:url" content="https://chasovshik.uz/uz/">', '<meta property="og:url" content="https://chasovshik.uz/en/">'),
('content="Ремонт часов в Ташкенте — CHASOVSHIK"', 'content="Toshkentda soat ta’mirlash — CHASOVSHIK"', 'content="Watch repair in Tashkent — CHASOVSHIK"'),
('content="Репассаж, ремонт, полировка, замена стекла, стрелок, батареек и браслетов. Бесплатная диагностика, гарантия до года."',
 'content="Repassaj, ta’mir, sayqallash, oyna, mil, batareya va bilaguzuk almashtirish. Bepul diagnostika, 1 yilgacha kafolat."',
 'content="Full service, repair, polishing, crystal, hands, battery and bracelet replacement. Free diagnosis, up to 1-year warranty."'),
('content="Часы CHASOVSHIK крупным планом"', 'content="CHASOVSHIK soati yaqindan"', 'content="CHASOVSHIK watch close-up"'),
('content="Репассаж, полировка, замена стекла и батареек. Бесплатная диагностика."',
 'content="Repassaj, sayqallash, oyna va batareya almashtirish. Bepul diagnostika."',
 'content="Servicing, polishing, crystal and battery replacement. Free diagnosis."'),
# ---------- header ----------
('aria-label="CHASOVSHIK — наверх"', 'aria-label="CHASOVSHIK — yuqoriga"', 'aria-label="CHASOVSHIK — back to top"'),
('aria-label="Разделы"', 'aria-label="Bo‘limlar"', 'aria-label="Sections"'),
('aria-label="Язык сайта"', 'aria-label="Sayt tili"', 'aria-label="Language"'),
('<a href="#prices">Цены</a>', '<a href="#prices">Narxlar</a>', '<a href="#prices">Prices</a>'),
('<a href="#calc">Рассчитать</a>', '<a href="#calc">Hisoblash</a>', '<a href="#calc">Calculator</a>'),
('<a href="#process">Как мы работаем</a>', '<a href="#process">Qanday ishlaymiz</a>', '<a href="#process">How we work</a>'),
('<a href="#contacts">Контакты</a>', '<a href="#contacts">Manzil</a>', '<a href="#contacts">Contact</a>'),
('data-place="header">Записаться</a>', 'data-place="header">Yozilish</a>', 'data-place="header">Book now</a>'),
# ---------- hero ----------
('aria-label="Мастерская CHASOVSHIK"', 'aria-label="CHASOVSHIK ustaxonasi"', 'aria-label="CHASOVSHIK workshop"'),
('aria-label="Часы CHASOVSHIK собираются из деталей и показывают время Ташкента"',
 'aria-label="CHASOVSHIK soati detallardan yig‘iladi va Toshkent vaqtini ko‘rsatadi"',
 'aria-label="A CHASOVSHIK watch assembles from its parts and shows Tashkent time"'),
('<h1>Время бесценно<span class="h1-sub">Ремонт часов в Ташкенте</span></h1>',
 '<h1>Vaqt bebaho<span class="h1-sub">Toshkentda soat ta’mirlash</span></h1>',
 '<h1>Time is priceless<span class="h1-sub">Watch repair in Tashkent</span></h1>'),
('Мастерская по ремонту швейцарских и японских часов в Ташкенте. Работаем больше 16 лет, у каждого мастера больше 10 лет опыта, на ремонт даём гарантию.',
 'Toshkentdagi Shveytsariya va Yaponiya soatlarini ta’mirlash ustaxonasi. 16 yildan ortiq ishlaymiz, har bir ustaning tajribasi 10 yildan ziyod, ta’mirga kafolat beramiz.',
 'A Tashkent workshop for Swiss and Japanese watch repair. Over 16 years in business, every watchmaker has more than 10 years of experience, and every repair comes with a warranty.'),
('data-place="hero">Написать в Telegram</a>', 'data-place="hero">Telegramga yozish</a>', 'data-place="hero">Message us on Telegram</a>'),
('Диагностика бесплатно, приезжайте с часами в любой день с 10 до 21.',
 'Diagnostika bepul — soatingiz bilan istalgan kuni 10:00 dan 21:00 gacha keling.',
 'Diagnosis is free. Bring your watch in any day from 10:00 to 21:00.'),
('aria-label="Что мы делаем с каждой деталью"', 'aria-label="Har bir detal bilan nima qilamiz"', 'aria-label="What we do with each part"'),
('Собрано. Идут точно.', 'Yig‘ildi. Aniq yuradi.', 'Assembled. Running true.'),
('<p>Сейчас в Ташкенте <time id="tk-time">--:--</time>. Ваши часы будут показывать так же.</p>',
 '<p>Toshkentda hozir <time id="tk-time">--:--</time>. Soatingiz ham aynan shunday ko‘rsatadi.</p>',
 '<p>It’s <time id="tk-time">--:--</time> in Tashkent now. Your watch will show the same.</p>'),
('<a class="btn" href="#prices">Посмотреть цены</a>', '<a class="btn" href="#prices">Narxlarni ko‘rish</a>', '<a class="btn" href="#prices">See prices</a>'),
('Листайте, мы соберём часы', 'Pastga suring — soatni yig‘amiz', 'Scroll and we’ll assemble the watch'),
# ---------- facts ----------
('aria-label="Коротко о мастерской"', 'aria-label="Ustaxona haqida qisqacha"', 'aria-label="The workshop at a glance"'),
('<li><b>16 лет</b> ремонтируем часы в Ташкенте</li>', '<li><b>16 yil</b> Toshkentda soat ta’mirlaymiz</li>', '<li><b>16 years</b> repairing watches in Tashkent</li>'),
('<li><b>10+ лет</b> опыта у каждого мастера</li>', '<li><b>10+ yil</b> har bir ustaning tajribasi</li>', '<li><b>10+ years</b> of experience for every watchmaker</li>'),
('<li><b>До 1 года</b> гарантии на работу</li>', '<li><b>1 yilgacha</b> ishga kafolat</li>', '<li><b>Up to 1 year</b> warranty on work</li>'),
('<li><b>Бесплатно</b> диагностика и кофе, пока ждёте</li>', '<li><b>Bepul</b> diagnostika va kutayotganingizda qahva</li>', '<li><b>Free</b> diagnosis, and coffee while you wait</li>'),
# ---------- prices ----------
('<h2>Цены на ремонт часов</h2>', '<h2>Soat ta’mirlash narxlari</h2>', '<h2>Watch repair prices</h2>'),
('Цены в сумах, это минимальная стоимость. Точную цену мастер назовёт после бесплатной диагностики, до начала работы, и без вашего согласия ничего делать не будет.',
 'Narxlar so‘mda, bu minimal narx. Aniq narxni usta bepul diagnostikadan so‘ng, ish boshlanishidan oldin aytadi va roziligingizsiz hech narsa qilmaydi.',
 'Prices are in Uzbek sum (UZS) and are starting prices. The watchmaker gives the exact price after a free diagnosis, before any work starts, and does nothing without your approval.'),
# ---------- calc ----------
('<h2>Сколько будет стоить</h2>', '<h2>Qancha turadi</h2>', '<h2>What it will cost</h2>'),
('Выберите механизм и услугу. Если не знаете, какой у вас механизм: кварцевые часы тикают раз в секунду, у механических секундная стрелка идёт плавно.',
 'Mexanizm va xizmatni tanlang. Mexanizm turini bilmasangiz: kvarsli soatning sekund mili sekundiga bir marta sakraydi, mexanik soatda esa ravon yuradi.',
 'Choose the movement and the service. Not sure which movement you have? On a quartz watch the seconds hand ticks once a second; on a mechanical watch it sweeps smoothly.'),
('<legend>Механизм</legend>', '<legend>Mexanizm</legend>', '<legend>Movement</legend>'),
('<span>Кварцевый</span>', '<span>Kvarsli</span>', '<span>Quartz</span>'),
('<span>Механический</span>', '<span>Mexanik</span>', '<span>Mechanical</span>'),
('<legend>Услуга</legend>', '<legend>Xizmat</legend>', '<legend>Service</legend>'),
('Отправить запрос в Telegram', 'So‘rovni Telegramga yuborish', 'Send request on Telegram'),
# ---------- about ----------
('<h2>CHASOVSHIK — время бесценно</h2>', '<h2>CHASOVSHIK — vaqt bebaho</h2>', '<h2>CHASOVSHIK — time is priceless</h2>'),
('Время бесценно, а эксклюзивные часы — его отражение. CHASOVSHIK — это мастерская, где возрождают точность, стиль и уникальность ваших часов. Мы специализируемся на ремонте и реставрации премиальных и редких часов, возвращая им первозданное великолепие и безупречную работу.',
 'Vaqt bebaho, eksklyuziv soatlar esa uning aksidir. CHASOVSHIK — soatingizning aniqligi, uslubi va betakrorligini qayta tiklaydigan ustaxona. Biz premium va noyob soatlarni ta’mirlash va restavratsiya qilishga ixtisoslashganmiz: ularga asl ko‘rinishi va benuqson ishini qaytaramiz.',
 'Time is priceless, and an exceptional watch is its reflection. CHASOVSHIK is a workshop that restores the precision, style and character of your watch. We specialise in repairing and restoring premium and rare watches, bringing back their original splendour and flawless running.'),
('Наши мастера — не просто часовщики, а настоящие хранители времени, владеющие искусством тонкой механики и реставрации. Каждая деталь, каждая шестерёнка проходят тщательную проверку и бережную обработку, чтобы ваши часы снова засияли и служили вам долгие годы.',
 'Ustalarimiz shunchaki soatsozlar emas, balki nozik mexanika va restavratsiya san’atini egallagan haqiqiy vaqt posbonlaridir. Har bir detal, har bir g‘ildirakcha sinchiklab tekshiriladi va ehtiyotkorlik bilan ishlov beriladi — soatingiz yana porlashi va uzoq yillar xizmat qilishi uchun.',
 'Our watchmakers are more than technicians: they are keepers of time, skilled in fine mechanics and restoration. Every part and every wheel is carefully inspected and treated, so your watch shines again and serves you for years to come.'),
('CHASOVSHIK — точность в деталях, мастерство в каждом движении.', 'CHASOVSHIK — detallarda aniqlik, har bir harakatda mahorat.', 'CHASOVSHIK — precision in detail, mastery in every movement.'),
('alt="Механизм часов крупным планом"', 'alt="Soat mexanizmi yaqindan"', 'alt="Close-up of a watch movement"'),
# ---------- brands ----------
('<h2 id="brands-h">Ремонтируем часы любых марок</h2>', '<h2 id="brands-h">Har qanday markadagi soatlarni ta’mirlaymiz</h2>', '<h2 id="brands-h">We repair watches of every brand</h2>'),
('Названия марок приведены для примера. CHASOVSHIK — независимая мастерская, не официальный сервис производителей.',
 'Markalar nomi misol tariqasida keltirilgan. CHASOVSHIK — mustaqil ustaxona, ishlab chiqaruvchilarning rasmiy servisi emas.',
 'Brand names are given as examples. CHASOVSHIK is an independent workshop, not an authorised service centre of the manufacturers.'),
# ---------- why ----------
('<h2>Почему нам доверяют часы</h2>', '<h2>Nega bizga soatlarini ishonishadi</h2>', '<h2>Why people trust us with their watches</h2>'),
('<dt>Каждый мастер делает только своё</dt><dd>Механизмами занимаются три мастера, корпусами — отдельный полировщик, стёклами — отдельный специалист. Никто не берётся за чужую работу.</dd>',
 '<dt>Har bir usta faqat o‘z ishini qiladi</dt><dd>Mexanizmlar bilan uchta usta shug‘ullanadi, korpuslar bilan — alohida sayqalchi, oynalar bilan — alohida mutaxassis. Hech kim boshqaning ishiga qo‘l urmaydi.</dd>',
 '<dt>Each watchmaker does only their own job</dt><dd>Three watchmakers handle movements, a dedicated polisher handles cases, and a separate specialist handles crystals. Nobody takes on someone else’s work.</dd>'),
('<dt>Швейцарские масла и инструмент</dt><dd>Смазываем механизмы швейцарскими маслами, работаем на профессиональном оборудовании.</dd>',
 '<dt>Shveytsariya moylari va asboblari</dt><dd>Mexanizmlarni Shveytsariya moylari bilan moylaymiz, professional uskunalarda ishlaymiz.</dd>',
 '<dt>Swiss oils and tools</dt><dd>We lubricate movements with Swiss oils and work on professional equipment.</dd>'),
('<dt>Детали напрямую</dt><dd>Заказываем запчасти у поставщиков без посредников, поэтому знаем, что ставим.</dd>',
 '<dt>Detallar to‘g‘ridan-to‘g‘ri</dt><dd>Ehtiyot qismlarni vositachilarsiz yetkazib beruvchilardan buyurtma qilamiz, shuning uchun nima o‘rnatayotganimizni bilamiz.</dd>',
 '<dt>Parts direct</dt><dd>We order parts straight from suppliers with no middlemen, so we know exactly what goes in.</dd>'),
('<dt>Проверка после ремонта</dt><dd>Перед выдачей мастер ещё раз проверяет часы, и только потом они возвращаются к вам.</dd>',
 '<dt>Ta’mirdan keyingi tekshiruv</dt><dd>Topshirishdan oldin usta soatni yana bir bor tekshiradi va shundan keyingina u sizga qaytadi.</dd>',
 '<dt>Checked after repair</dt><dd>Before handover the watchmaker checks the watch once more, and only then does it go back to you.</dd>'),
('<dt>Гарантия</dt><dd>180 дней на ремонт и репассаж, год на швейцарские батарейки Renata.</dd>',
 '<dt>Kafolat</dt><dd>Ta’mir va repassajga 180 kun, Shveytsariya Renata batareyalariga bir yil.</dd>',
 '<dt>Warranty</dt><dd>180 days on repairs and servicing, one year on Swiss Renata batteries.</dd>'),
('<dt>Цена до начала работы</dt><dd>Сначала диагностика и согласование, потом ремонт. Без вашего согласия цена не меняется.</dd>',
 '<dt>Narx ish boshlanishidan oldin</dt><dd>Avval diagnostika va kelishuv, keyin ta’mir. Roziligingizsiz narx o‘zgarmaydi.</dd>',
 '<dt>Price agreed before work</dt><dd>Diagnosis and approval first, then the repair. The price never changes without your consent.</dd>'),
# ---------- process ----------
('<h2>Как мы работаем</h2>', '<h2>Qanday ishlaymiz</h2>', '<h2>How we work</h2>'),
('<li><b>Приём</b>Приезжаете в мастерскую или отправляете часы доставкой.</li>',
 '<li><b>Qabul</b>Ustaxonaga kelasiz yoki soatni yetkazib berish xizmati orqali yuborasiz.</li>',
 '<li><b>Drop-off</b>Visit the workshop or send your watch by courier.</li>'),
('<li><b>Диагностика</b>Мастер вскрывает часы и находит причину. Бесплатно.</li>',
 '<li><b>Diagnostika</b>Usta soatni ochib, nosozlik sababini topadi. Bepul.</li>',
 '<li><b>Diagnosis</b>The watchmaker opens the watch and finds the cause. Free.</li>'),
('<li><b>Согласование</b>Называем точную цену и срок. Без вашего «да» не начинаем.</li>',
 '<li><b>Kelishuv</b>Aniq narx va muddatni aytamiz. Sizning «ha» deganingizsiz boshlamaymiz.</li>',
 '<li><b>Approval</b>We give you the exact price and timing. Nothing starts without your “yes”.</li>'),
('<li><b>Ремонт</b>Работу делает мастер, который отвечает именно за эту часть часов.</li>',
 '<li><b>Ta’mir</b>Ishni soatning aynan shu qismiga mas’ul usta bajaradi.</li>',
 '<li><b>Repair</b>The work is done by the watchmaker responsible for that exact part of the watch.</li>'),
('<li><b>Проверка</b>Перед выдачей часы проходят контроль.</li>',
 '<li><b>Tekshiruv</b>Topshirishdan oldin soat nazoratdan o‘tadi.</li>',
 '<li><b>Quality check</b>Before handover the watch goes through a final check.</li>'),
('<li><b>Выдача</b>Забираете часы с гарантией или получаете доставкой.</li>',
 '<li><b>Topshirish</b>Soatni kafolat bilan olib ketasiz yoki yetkazib berish orqali olasiz.</li>',
 '<li><b>Collection</b>Pick up your watch with a warranty, or have it delivered.</li>'),
# ---------- delivery / buyout ----------
('<h2>Не можете приехать</h2>', '<h2>Kela olmaysizmi?</h2>', '<h2>Can’t come in?</h2>'),
('Принимаем и возвращаем часы через BTS и Яндекс Доставку. Напишите нам, и администратор объяснит, как упаковать часы и куда отправить.',
 'Soatlarni BTS va Yandex Dostavka orqali qabul qilamiz va qaytaramiz. Bizga yozing — administrator soatni qanday qadoqlash va qayerga yuborishni tushuntiradi.',
 'We receive and return watches via BTS and Yandex Delivery. Message us and our administrator will explain how to pack the watch and where to send it.'),
('data-msg="Здравствуйте! Хочу отправить часы в ремонт доставкой."',
 'data-msg="Assalomu alaykum! Soatni ta’mirga yetkazib berish orqali yubormoqchiman."',
 'data-msg="Hello! I’d like to send my watch for repair by courier."'),
('>Договориться о доставке</a>', '>Yetkazib berishni kelishish</a>', '>Arrange delivery</a>'),
('<h2>Покупаем часы</h2>', '<h2>Soatlarni sotib olamiz</h2>', '<h2>We buy watches</h2>'),
('Выкупаем часы и берём на комиссию. Оцениваем только при личном визите: приносите часы, документы и коробку, если они сохранились.',
 'Soatlarni sotib olamiz va komissiyaga qabul qilamiz. Faqat shaxsan kelganingizda baholaymiz: soatni, saqlangan bo‘lsa, hujjatlari va qutisini olib keling.',
 'We buy watches outright and take them on consignment. Valuation is in person only: bring the watch, plus the papers and box if you still have them.'),
('>Позвонить и договориться</a>', '>Qo‘ng‘iroq qilib kelishish</a>', '>Call to arrange</a>'),
# ---------- FAQ ----------
('<h2>Вопросы о ремонте часов</h2>', '<h2>Soat ta’miri bo‘yicha savollar</h2>', '<h2>Watch repair FAQ</h2>'),
('<summary>Сколько стоит диагностика?</summary><p>Нисколько. Если откажетесь от ремонта, отдадим часы без оплаты.</p>',
 '<summary>Diagnostika qancha turadi?</summary><p>Hech narsa. Ta’mirdan voz kechsangiz, soatni to‘lovsiz qaytaramiz.</p>',
 '<summary>How much does a diagnosis cost?</summary><p>Nothing. If you decide against the repair, you get your watch back free of charge.</p>'),
('<summary>Как часто нужен репассаж?</summary><p>Механическим часам — раз в 3–5 лет, даже если они идут. Масла со временем густеют, и детали механизма начинают изнашиваться.</p>',
 '<summary>Repassaj qanchalik tez-tez kerak?</summary><p>Mexanik soatlarga har 3–5 yilda bir marta, hatto ular yurib turgan bo‘lsa ham. Vaqt o‘tishi bilan moylar quyuqlashadi va mexanizm detallari yeyila boshlaydi.</p>',
 '<summary>How often does a watch need a full service?</summary><p>Mechanical watches every 3–5 years, even if they are still running. Oils thicken over time and movement parts start to wear.</p>'),
('<summary>Сколько времени занимает ремонт?</summary><p>Батарейку и браслет обычно меняем, пока вы ждёте. Срок полировки, репассажа и ремонта механизма мастер назовёт после диагностики: он зависит от состояния часов и деталей.</p>',
 '<summary>Ta’mir qancha vaqt oladi?</summary><p>Batareya va bilaguzukni odatda siz kutib turganingizda almashtiramiz. Sayqallash, repassaj va mexanizm ta’miri muddatini usta diagnostikadan so‘ng aytadi: bu soat va detallarning holatiga bog‘liq.</p>',
 '<summary>How long does a repair take?</summary><p>Batteries and bracelets are usually done while you wait. For polishing, servicing and movement repair, the watchmaker gives a timeframe after diagnosis: it depends on the condition of the watch and its parts.</p>'),
('<summary>Почему цены «от»?</summary><p>Стоимость зависит от калибра, состояния и деталей. Минимальную цену видно на сайте, точную называем после диагностики, до начала работы.</p>',
 '<summary>Nega narxlar «...dan» deb ko‘rsatilgan?</summary><p>Narx kalibr, holat va detallarga bog‘liq. Minimal narx saytda ko‘rsatilgan, aniq narxni diagnostikadan so‘ng, ish boshlanishidan oldin aytamiz.</p>',
 '<summary>Why are prices shown as “from”?</summary><p>The cost depends on the calibre, condition and parts. The site shows the starting price; we give the exact price after diagnosis, before any work begins.</p>'),
('<summary>Вы работаете с дорогими швейцарскими часами?</summary><p>Да, это основная часть нашей работы, включая мануфактурные калибры.</p>',
 '<summary>Qimmatbaho Shveytsariya soatlari bilan ishlaysizmi?</summary><p>Ha, bu ishimizning asosiy qismi, jumladan manufaktura kalibrlari ham.</p>',
 '<summary>Do you work on expensive Swiss watches?</summary><p>Yes, that is the core of our work, including manufacture calibres.</p>'),
('<summary>Какие часы вы ремонтируете?</summary><p>Швейцарские и японские, механические и кварцевые: Rolex, Omega, TAG Heuer, Longines, Tissot, Breitling, Cartier, Seiko, Citizen, Casio и другие марки.</p>',
 '<summary>Qanday soatlarni ta’mirlaysiz?</summary><p>Shveytsariya va Yaponiya soatlari, mexanik va kvarsli: Rolex, Omega, TAG Heuer, Longines, Tissot, Breitling, Cartier, Seiko, Citizen, Casio va boshqa markalar.</p>',
 '<summary>Which watches do you repair?</summary><p>Swiss and Japanese, mechanical and quartz: Rolex, Omega, TAG Heuer, Longines, Tissot, Breitling, Cartier, Seiko, Citizen, Casio and other brands.</p>'),
('<summary>Сколько стоит заменить батарейку в часах?</summary><p>Обычная батарейка с установкой — от 50 000 сум. Швейцарская Renata — от 100 000 сум, с гарантией 1 год. Меняем, пока вы ждёте.</p>',
 '<summary>Soat batareyasini almashtirish qancha turadi?</summary><p>Oddiy batareya o‘rnatish bilan — 50 000 so‘mdan. Shveytsariya Renata batareyasi — 100 000 so‘mdan, 1 yil kafolat bilan. Siz kutib turganingizda almashtiramiz.</p>',
 '<summary>How much is a watch battery replacement?</summary><p>A standard battery, fitted, from 50 000 UZS. A Swiss Renata battery from 100 000 UZS, with a 1-year warranty. Done while you wait.</p>'),
('<summary>Можно ли заменить или отполировать стекло?</summary><p>Да, от 150 000 сум. Минеральные и сапфировые стёкла меняет отдельный мастер, который занимается только стёклами.</p>',
 '<summary>Oynani almashtirish yoki sayqallash mumkinmi?</summary><p>Ha, 150 000 so‘mdan. Mineral va safir oynalarni faqat oynalar bilan shug‘ullanadigan alohida usta almashtiradi.</p>',
 '<summary>Can the crystal be replaced or polished?</summary><p>Yes, from 150 000 UZS. Mineral and sapphire crystals are replaced by a dedicated specialist who works only on crystals.</p>'),
# ---------- contacts ----------
('<h2>Приезжайте</h2>', '<h2>Bizga keling</h2>', '<h2>Visit us</h2>'),
('<p class="addr">Ташкент, Мирабад Авеню, 66<br>внутри автомойки Blackstar</p>',
 '<p class="addr">Toshkent, Mirobod Avenyu, 66<br>Blackstar avtomoykasi ichida</p>',
 '<p class="addr">66 Mirabad Avenue, Tashkent<br>inside the Blackstar car wash</p>'),
('<p>Ежедневно с 10:00 до 21:00</p>', '<p>Har kuni 10:00 dan 21:00 gacha</p>', '<p>Open daily, 10:00 to 21:00</p>'),
('Пока мастер смотрит часы, угостим кофе или чаем.', 'Usta soatingizni ko‘rib chiqayotganda, sizni qahva yoki choy bilan siylaymiz.', 'While the watchmaker looks at your watch, we’ll make you a coffee or tea.'),
('>Открыть в Яндекс Картах</a>', '>Yandex Xaritalarda ochish</a>', '>Open in Yandex Maps</a>'),
('title="CHASOVSHIK.UZ на Яндекс Картах" src="https://yandex.uz/map-widget/v1/org/chasovshik_uz/70462933949/"',
 'title="CHASOVSHIK.UZ Yandex Xaritalarda" src="https://yandex.uz/map-widget/v1/org/chasovshik_uz/70462933949/?lang=uz_UZ"',
 'title="CHASOVSHIK.UZ on Yandex Maps" src="https://yandex.uz/map-widget/v1/org/chasovshik_uz/70462933949/?lang=en_US"'),
# ---------- footer / mobile bar ----------
('<p>Ремонт и обслуживание часов в Ташкенте</p>', '<p>Toshkentda soat ta’miri va xizmat ko‘rsatish</p>', '<p>Watch repair and servicing in Tashkent</p>'),
('aria-label="Быстрая связь"', 'aria-label="Tezkor aloqa"', 'aria-label="Quick contact"'),
('href="tel:+998958389999">Позвонить</a>', 'href="tel:+998958389999">Qo‘ng‘iroq</a>', 'href="tel:+998958389999">Call</a>'),
]

# названия услуг для JSON-LD (в таблицах — js/data.js)
SVC = {
 'Диагностика': ('Diagnostika', 'Diagnosis'),
 'Репассаж механизма': ('Mexanizm repassaji (to‘liq servis)', 'Full movement service'),
 'Ремонт часов': ('Soat ta’miri', 'Watch repair'),
 'Ремонт мануфактурных калибров': ('Manufaktura kalibrlarini ta’mirlash', 'Manufacture calibre repair'),
 'Ультразвуковая чистка': ('Ultratovushli tozalash', 'Ultrasonic cleaning'),
 'Полировка корпуса': ('Korpusni sayqallash', 'Case polishing'),
 'Родирование корпуса или браслета': ('Korpus yoki bilaguzukni rodiylash', 'Rhodium plating of case or bracelet'),
 'Замена ремешка или браслета': ('Tasma yoki bilaguzukni almashtirish', 'Strap or bracelet replacement'),
 'Ремонт браслета или застёжки': ('Bilaguzuk yoki qulfni ta’mirlash', 'Bracelet or clasp repair'),
 'Подгонка браслета по руке': ('Bilaguzukni qo‘lga moslash', 'Bracelet sizing'),
 'Замена или полировка стекла': ('Oynani almashtirish yoki sayqallash', 'Crystal replacement or polishing'),
 'Установка или замена стрелок и цифр': ('Millar va raqamlarni o‘rnatish yoki almashtirish', 'Hands and numerals fitting or replacement'),
 'Замена батарейки': ('Batareyani almashtirish', 'Battery replacement'),
 'Швейцарская батарейка Renata': ('Shveytsariya Renata batareyasi', 'Swiss Renata battery'),
}
BIZ = {
 'uz': dict(name='CHASOVSHIK — soat ta’mirlash',
            description='Toshkentdagi soat ustaxonasi: repassaj, mexanik va kvarsli soatlarni ta’mirlash, sayqallash, oyna, mil, batareya va bilaguzuk almashtirish. Bepul diagnostika.',
            street='Mirobod Avenyu, 66 (Blackstar avtomoykasi)', city='Toshkent', region='Mirobod tumani',
            catalog='Soat ta’mirlash xizmatlari', url='https://chasovshik.uz/uz/'),
 'en': dict(name='CHASOVSHIK — watch repair',
            description='Watch repair workshop in Tashkent: full service, mechanical and quartz watch repair, polishing, crystal, hands, battery and bracelet replacement. Free diagnosis.',
            street='66 Mirabad Avenue (Blackstar car wash)', city='Tashkent', region='Mirabad district',
            catalog='Watch repair services', url='https://chasovshik.uz/en/'),
}
LANGS = {'uz': 1, 'en': 2}


def ld_blocks(s):
    return list(re.finditer(r'<script type="application/ld\+json">\n(.*?)\n</script>', s, re.S))


def build(lang):
    i = LANGS[lang]
    s = open(os.path.join(ROOT, 'ru', 'index.html'), encoding='utf8').read()
    s = s.replace('<html lang="ru">', '<html lang="%s">' % lang, 1)
    miss = []
    for row in T:
        if row[0] not in s:
            miss.append(row[0][:70])
            continue
        s = s.replace(row[0], row[i])
    # переключатель языка
    s = s.replace(' aria-current="page">RU</a>', '>RU</a>')
    s = s.replace('lang="%s">%s</a>' % (lang, lang.upper()), 'lang="%s" aria-current="page">%s</a>' % (lang, lang.upper()))
    # шрифты: латиница вместо кириллицы в preload
    s = s.replace('-cyrillic-400-normal.woff2?v=2" as="font"', '-latin-400-normal.woff2?v=2" as="font"')
    # JSON-LD
    b = BIZ[lang]
    blocks = ld_blocks(s)
    biz = json.loads(blocks[0].group(1))
    biz['name'] = b['name']; biz['description'] = b['description']; biz['url'] = b['url']
    biz['inLanguage'] = lang
    biz['address']['streetAddress'] = b['street']; biz['address']['addressLocality'] = b['city']
    biz['address']['addressRegion'] = b['region']; biz['areaServed']['name'] = b['city']
    biz['hasOfferCatalog']['name'] = b['catalog']
    for it in biz['hasOfferCatalog']['itemListElement']:
        n = it['itemOffered']['name']
        it['itemOffered']['name'] = SVC[n][i - 1]
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', s)
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang,
           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}
    new = [json.dumps(biz, ensure_ascii=False, indent=1), json.dumps(faq, ensure_ascii=False, indent=1)]
    for blk, txt in reversed(list(zip(blocks, new))):
        s = s[:blk.start(1)] + txt + s[blk.end(1):]
    # проверка: не осталось ли кириллицы в видимом тексте
    vis = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    vis = re.sub(r'<script(?! type="application/ld).*?</script>', '', vis, flags=re.S)
    vis = re.sub(r'<style.*?</style>', '', vis, flags=re.S)
    left = sorted(set(m.strip() for m in re.findall(r'[^<>"]*[А-Яа-яЁё][^<>"]*', vis)))
    left = [l for l in left if l != 'Часовщик']
    os.makedirs(os.path.join(ROOT, lang), exist_ok=True)
    open(os.path.join(ROOT, lang, 'index.html'), 'w', encoding='utf8').write(s)
    return miss, left


if __name__ == '__main__':
    bad = False
    for lang in LANGS:
        miss, left = build(lang)
        print(lang, 'ok')
        for m in miss: print('  НЕТ В index.html:', m); bad = True
        for l in left: print('  кириллица:', l[:90]); bad = True
    sys.exit(1 if bad else 0)
