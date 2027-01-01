"""خريطة الكتب (note 127, 29 Dec 2026): who says what, how deep, how far to trust it, who else says it. python books_map.py = خريطة_الكتب.pdf (A4 landscape)"""
import os, html, sys
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf8"); H = os.path.dirname(os.path.abspath(__file__))
D = {1: ("للناس كلها", "#0F8A50"), 2: ("محتاج تركيز", "#C98500"), 3: ("كتاب جامعي", "#2468D8"), 4: ("بحث أو نص أصلي", "#7447DB")}
G = {"ok": ("متأكدين", "#0F8A50"), "mid": ("قوي، ولسه بيتراجع", "#C98500"), "open": ("لسه مفتوح", "#D42A5C"), "view": ("رأي", "#7447DB"), "try": ("محاولة", "#5B6472")}
# ---------- 1. the claims: (what we say, episode, who said it first, who else, who disagrees / what is open, grade)
C = [
("بنفتكر إننا فاهمين الحاجة، لحد ما نيجي نشرحها", "8", "دراسة جامعة Yale، 2002 (بحث أصلي)", "جامعة Waterloo، 2023: 3 تجارب جديدة. ومشرفة كتبها كملاحظة سنة 1943", "أول تجربة كانت على 16 طالب بس، وبعدها كبّروا العدد", "ok"),
("وصف الحاجة مش هو الحاجة", "8", "الإمام الغزالي، من حوالي 900 سنة", "Glashow (نوبل)، 2020. و Eddington، 1928. وموسوعة Stanford: مذهب اسمه Structural Realism", "فيه فلاسفة بيقولوا: مفيش غير الوصف أصلا", "view"),
("الـ Electron: بيعمل إيه؟ معروف بدقة تخوّف", "8", "قياس 2022 (بحث أصلي)", "الحساب على الورق اتعمل لوحده، وطلع نفس الرقم", "رقم بيدخل في الحسبة اتقاس مرتين، وبينهم فرق صغير لسه بيتراجع", "ok"),
("الـ Electron: هو إيه نفسه؟ منعرفش", "8", "رد قسم الفيزيا في جامعة Illinois", "مجلة Quanta سألت 12 متخصص. و Rovelli. و Feynman قال نفس الكلام على الطاقة", "واحد واخد نوبل، جيرارد ات هوفت، شايف إننا هنفهم في يوم", "open"),
("مش كورة. حاجة شبه موجة في مجال", "6 و 8", "كتاب OpenStax الجامعي", "Strassler، 2025. و Carroll، 2024. ومحاضرات Tong في Cambridge", "Arkani-Hamed بيقول إن «المجال» نفسه حيلة مفيدة. متفقين على الحساب، مش على المعنى", "mid"),
("الترابيزة نفسها ماسكة في بعضها بالكهربا", "8", "محاضرات Tong في Cambridge، نسخة أكتوبر 2026", "كتاب OpenStax الجامعي. ومشرفة قالها سنة 1945 بكلمة أوسع: المادة مؤلفة من كهرباء", "جوه القلب نفسه فيه قوة تانية هي اللي ماسكاه", "ok"),
("مشرفة: الشحنة موجة", "8", "بحثه سنة 1930، من ورق المحكّمين نفسه", "محدش", "Dirac رفضه، والعلم مشي سكة تانية. فبنقوله كمحاولة بس", "try"),
("الدعك بينقل الشحنة. بس ليه بالظبط؟", "2 و 4", "بحث 2025", "أبحاث 2026 لسه بتدوّر على السبب", "Electrons؟ ولا حتت صغيرة من المادة نفسها؟ كل فريق معاه تجارب", "open"),
("اللي في كل موبايل، شارك في اختراعه محمد عطا الله من بورسعيد", "8", "قاعة مشاهير المخترعين في أمريكا", "متحف تاريخ الكومبيوتر. وجامعة Purdue اللي درس فيها", "", "ok"),
("زويل شاف الـ Atoms وهي بتتحرك", "6", "بيان جايزة نوبل، 1999", "محاضرته هو في نوبل", "", "ok"),
("ميكروسكوب 2024 بيمسك حركة الـ Electrons", "6", "جامعة Arizona، أصحاب الشغل", "بحثهم في مجلة Science Advances", "لسه محتاج فريق تاني يعيده. علشان كده بنقول «قالوا إنه»", "mid"),
("«و» و«أو» و«مش» ليهم حساب", "5 و 8", "كتاب Boole، 1854", "رسالة Shannon، 1937، قلبته مفاتيح", "", "ok"),
("الحاجة متبقاش موجودة ومش موجودة", "8", "أرسطو", "Boole، 1854. وموسوعة Stanford", "فيه منطق حديث بيستحمل تناقض محدود، وأغلب الناس مش معاه", "ok"),
("«أقدر» غير «أعرف»", "8", "مشرفة، 1945", "تفرقة قديمة عند الفلاسفة: أعرف إن، وأعرف إزاي", "Chang (Cambridge، 2022) شايف العكس: المعرفة نفسها أولها إنك تقدر", "view"),
("العلم مش السكة الوحيدة للمعرفة", "8", "الشيخ سلامة العزامي، 1939", "مشرفة، 1943. و Eddington، 1928", "فيه اللي بيقول: مفيش معرفة غير بالتجربة", "view"),
("«ده مش سؤال، دي جملة»: حكاية Dirac", "8", "Gamow، 1966 (كان يعرفه)", "كاتب سيرته Farmelo، وسأل صاحبه: Dirac قال آه حصلت", "المكان بيختلف من راوي لراوي، فمش بنقوله", "ok"),
("كومبيوتر بيفتكر بالصدى", "13", "متحف تاريخ الكومبيوتر", "صفحة EDSAC، 1949", "", "ok"),
("بنو موسى: لحن مكتوب بمسامير", "18", "متحف ZKM في ألمانيا", "بحث في Cambridge، 2017", "الآلة نفسها ضاعت. اللي بنشوفه إعادة بناء من الكتاب", "ok"),
("مسألة المفاتيح والشروط بقى ليها طريقة أسرع", "21", "مجلة Quanta، ديسمبر 2026", "OpenAI و Anthropic وصلوا لها كل واحدة لوحدها. وأبحاث على arXiv بنت عليها", "السؤال الكبير (P و NP) لسه مفتوح", "ok"),
("برنامج القمر متغزول بالإيد", "23", "مجلة IEEE Spectrum", "فيلم من سنة 1965 موصوف في نفس المقال", "", "ok"),
("الضوء هزة كهربا ومغناطيس", "24", "ورقة Maxwell، 1865", "Hertz أثبتها بتجربة. ومحاضرات Tong", "Maxwell افترض مادة بتشيل الهزة (الأثير)، ودي طلعت مش موجودة", "ok"),
("الكندي عدّ الحروف قبل الكل", "30", "رسالته نفسها، حوالي سنة 850", "عدّينا إحنا 130 ألف حرف: نفس السبعة. وكتاب The Code Book", "", "ok"),
("الـ AI: كلمة جاية، وبعدها أمثلة، وبعدها مسائل ليها إجابة", "30", "كتاب Stanford، أغسطس 2026", "Google. وبحث 2025 في مجلة Nature", "", "ok"),
("بيألّف علشان زي طالب بيخمّن", "30", "بحث 2025، من OpenAI و Georgia Tech", "كتاب Stanford بيوصف نفس العيب: واثق وهو غلطان", "ده تفسير من كذا تفسير", "mid"),
("بينفع ليه مع حاجات مشافهاش؟", "29 و 30", "بحث 2016", "كتاب Prince الجامعي، طبعة 2026: فهمنا لسه محدود", "", "open"),
("برهان من الـ AI لمسألة من سنة 1859", "30", "إعلان نوفمبر 2026", "برنامج مراجعة قال صح. ومجلتين: Scientific American و Quanta", "معهد Clay لسه معترفش بيه، والبشر لسه بيقروه. وده شغل Claude، من Anthropic، اللي عاملاني: فخد التأكيد من المجلات مش مني. وراجعه قبل التسجيل", "mid"),
]
# ---------- 2. the books: (year, title, author, about, depth 1-4, trust 1-3, read, who else, episodes, link)
B = [
("قديم: قبل 1900", [
("820 تقريبا", "الجبر والمقابلة", "الخوارزمي", "حل المسائل بخطوات، ومقدمة عن أنواع العلما", 4, 3, "المقدمة", "مشرفة شرحها", "21", "ar.wikisource.org"),
("850 تقريبا", "رسالة في استخراج المعمّى", "الكندي", "إزاي تفك كلام متشفّر بعدّ الحروف", 4, 3, "الرسالة كلها", "The Code Book", "30", "ar.wikisource.org"),
("1100 تقريبا", "المقصد الأسنى، والمنقذ من الضلال", "الإمام الغزالي", "الاسم والصفة والماهية. والشك لحد ما وقف", 4, 3, "الأجزاء اللي بنستخدمها", "Glashow بيقول نفس التفرقة", "8", "ar.wikisource.org"),
("1600", "في المغناطيس", "William Gilbert", "أول حد فرّق بين الكهرمان والمغناطيس", 4, 3, "الأجزاء اللي بنستخدمها", "Franklin بنى عليه", "2", "gutenberg.org/ebooks/33810"),
("1747 لـ 1750", "جوابات الكهربا", "Benjamin Franklin", "موجب وسالب، والعنكبوت، ومانعة الصواعق، وشكه في كلامه", 2, 3, "الجوابات 2 و 3 و 4 كاملين", "Faraday", "2 و 3 و 4 و 8", "gutenberg.org/ebooks/45515"),
("1833", "أبحاث في الكهربا، السلسلة 3", "Michael Faraday", "كل أنواع الكهربا حاجة واحدة", 3, 3, "السلسلة 3 كاملة", "كل كتاب جامعي بعده", "3 و 4 و 6", "gutenberg.org"),
("1843", "ملاحظات على ماكينة Babbage", "Ada Lovelace", "البرنامج، والتكرار، وحدود الماكينة", 3, 3, "أهم 5 ملاحظات", "Turing رد عليها سنة 1950", "19 و 22 و 25 و 30", "fourmilab.ch/babbage"),
("1854", "قوانين التفكير", "George Boole", "«و» و«أو» و«مش» بالحساب", 3, 3, "الفصول 1 و 3 و 11، أجزاء", "Shannon قلبه مفاتيح", "6 و 8", "gutenberg.org/ebooks/15114"),
("1864", "صفحات من حياة فيلسوف", "Charles Babbage", "حكايته مع الماكينة، وأسئلة الناس", 1, 3, "الأجزاء اللي بنستخدمها", "", "17", "gutenberg.org/ebooks/57532"),
("1865 و 1882", "ورقته عن المجال، وسيرة حياته", "James Clerk Maxwell", "الضوء كهربا ومغناطيس. وطفل بيسأل: إزاي بالظبط؟", 4, 3, "الأجزاء اللي بنستخدمها", "Hertz و Tong", "24", "gutenberg.org/ebooks/79044"),
]),
("من 1900 لـ 2000", [
("1939", "فرقان القرآن، والبراهين الساطعة", "الشيخ سلامة العزامي", "العقيدة، ولكل سؤال أداته، ومين اللي نسأله", 3, 3, "بتمعّن", "مشرفة قال حتتين زيه من ناحية الفيزيا", "8 و 30", "archive.org/details/Forqane"),
("1943", "مطالعات علمية", "علي مصطفى مشرفة", "العلم للناس: النور، والذرة، والخوارزمي، وابن الهيثم", 1, 3, "كله، 23 فصل", "Gamow بنفس الروح", "3 و 4 و 8 و 30", "safahat.org/books/28471509"),
("1945", "الذرة والقنابل الذرية", "علي مصطفى مشرفة", "الذرة من جوه، وحكاية اكتشافها", 2, 3, "كله", "OpenStax، بأرقام أحدث", "4 و 30", "safahat.org/books/60714615"),
("1945", "نحن والعلم، والعلم والحياة", "علي مصطفى مشرفة", "ليه العلم؟ والعلم والدين والشباب", 1, 3, "الاتنين كاملين", "Chang، من زاوية تانية", "3 و 8", "safahat.org/books/41613081"),
("1945", "النظرية النسبية الخاصة", "علي مصطفى مشرفة", "الزمان والمكان، ومعنى الوجود والمعرفة", 3, 3, "الـ 51 صفحة اللي بالكلام. المعادلات لأ", "Carroll، بلغة دلوقتي", "معرفة", "archive.org/details/ktp2019-bk8743"),
("1937 و 1948", "رسالة المفاتيح، ونظرية الاتصال", "Claude Shannon", "المنطق بالمفاتيح، ومعنى الـ Bit", 4, 3, "المقدمة وأول 4 أجزاء", "Boole قبله", "6 و 10 و 30", "people.math.harvard.edu/~ctm"),
("1945", "أول وصف للـ EDVAC", "von Neumann", "الأوامر والأرقام في مكان واحد", 4, 3, "الأجزاء 1 لـ 5", "", "10 و 12 و 17 و 18", "archive.org"),
("1950", "الحساب والذكاء", "Alan Turing", "ينفع الماكينة تفكر؟", 2, 3, "أغلبها", "Searle رد عليه سنة 1980", "25 و 26 و 28 و 30", "academic.oup.com/mind"),
("1963", "محاضرات Feynman", "Richard Feynman", "الفيزيا كلها، بأحسن شرح لطلبة", 3, 3, "أجزاء", "Tong، أحدث وأصعب", "3 و 8", "feynmanlectures.caltech.edu"),
("1966", "30 سنة هزّت الفيزيا", "George Gamow", "حكايات العلما اللي عملوا ميكانيكا الكم", 1, 2, "حكايات Dirac", "Farmelo راجع الحكاية", "8", "archive.org"),
]),
("حديث: من 2000 لـ 2026", [
("مستمر", "دروس في الدواير الكهربية", "Tony Kuphaldt", "من البطارية لحد الـ CPU. ومحاضرات كليتك كانت بتوصّل له!", 3, 2, "8 فصول كاملة", "OpenStax", "3 لـ 23", "ibiblio.org/kuphaldt"),
("2002", "وهم الفهم العميق", "Rozenblit و Keil", "ليه بنفتكر إننا فاهمين", 4, 3, "التجربة الأولى والنقاش", "تجارب 2023", "8", "pmc.ncbi.nlm.nih.gov/articles/PMC3062901"),
("2020", "إيه هو الجسيم؟", "مجلة Quanta", "12 متخصص، و 7 أوصاف", 2, 3, "كله", "Strassler و Carroll", "8", "quantamagazine.org"),
("2022", "Realism for Realistic People", "Hasok Chang", "العلم حاجة بنعملها، مش حقيقة نهائية معانا", 3, 3, "المقدمة", "Rovelli قريب منه", "8 (معرفة)", "cambridge.org"),
("2024", "Charge", "Frank Close", "الشحنة نفسها: ليه الـ Atom متعادلة بالظبط؟", 2, 3, "عروض عنه بس. الكتاب نفسه لأ", "سؤال «فيه شحنة ليه؟» عندنا", "2 و 8", "بفلوس"),
("2024", "Waves in an Impossible Sea", "Matt Strassler", "إحنا والترابيزة موجات في مجالات. أقرب حد لروح مشرفة", 1, 3, "مقالين له، وعرض للكتاب", "Carroll", "4 و 8", "مقالاته مجانية: profmattstrassler.com"),
("2024", "Quanta and Fields", "Sean Carroll", "المجالات، والـ Spin، من غير هروب من المعادلات", 2, 3, "أجزاء من حلقته عن الكتاب", "Strassler و Tong", "4 و 8", "preposterousuniverse.com، حلقة 275"),
("أكتوبر 2026", "محاضرات الكهربا والمغناطيس", "David Tong", "كورس Cambridge كامل", 3, 3, "المقدمة وأول جزء", "Feynman", "2 و 8 و 24", "davidtong.org"),
("2025", "DeepSeek-R1", "فريق DeepSeek", "الـ AI بيتعلم من الإجابة الصح", 4, 3, "الملخص", "كتاب Stanford", "30", "arxiv.org/abs/2501.12948"),
("2025", "Why Language Models Hallucinate", "Kalai وزملاؤه", "ليه بيألّف: زي طالب بيخمّن", 4, 2, "الملخص والمقدمة", "", "30", "arxiv.org/abs/2509.04664"),
("فبراير 2026", "Understanding Deep Learning", "Simon Prince", "الـ AI من الصفر، وفصل كامل عن اللي مش مفهوم", 3, 3, "الفصل 20، أجزاء", "بحث 2016", "25 لـ 30", "udlbook.github.io/udlbook"),
("أغسطس 2026", "Speech and Language Processing", "Jurafsky و Martin", "إزاي الماكينة بتتعامل مع الكلام", 3, 3, "الفصل 1 و 8، أجزاء", "", "30", "web.stanford.edu/~jurafsky/slp3"),
]),
]
# ---------- 3. from his college folder: (what is there, the newer / stronger one, why, link)
L = [
("محاضرات الإلكترونيات: allaboutcircuits", "هو هو كتاب Kuphaldt", "قرينا منه 8 فصول، ومجاني كله", "ibiblio.org/kuphaldt"),
("Owen Bishop، الطبعة 2", "Kuphaldt، أو OpenStax", "الاتنين مجانيين وأعمق", "openstax.org"),
("Mano، Digital Design، الطبعة 5", "الطبعة 6 من نفس الكتاب. والأقرب لسلسلتنا: Nand2Tetris، الطبعة 2 (2021)", "بيبني كومبيوتر من NAND لحد لعبة، زينا بالظبط", "nand2tetris.org"),
("Mano، Computer System Architecture، الطبعة 3", "Patterson و Hennessy، طبعة RISC-V التانية (2020). وللناس: Code، طبعة 2 (2022)", "Code أحسن شرح مبسّط لنفس سلّم السلسلة", "codehiddenlanguage.com"),
("Silberschatz، نظم التشغيل، الطبعة 9", "Operating Systems: Three Easy Pieces، نسخة 1.10 (2023)", "مجاني، وبيشرح بالحكايات", "pages.cs.wisc.edu/~remzi/OSTEP"),
("Luger، الذكاء الاصطناعي، الطبعة 6 (2009)", "Russell و Norvig، الطبعة 4. وللـ AI بتاع دلوقتي: Prince، 2026", "كتاب Luger قبل الـ AI الحالي كله", "udlbook.github.io/udlbook"),
("Jurafsky، مسودة أكتوبر 2019", "نفس الكتاب، مسودة أغسطس 2026", "اتكتب من أول وجديد حوالين الـ LLM. مجاني", "web.stanford.edu/~jurafsky/slp3"),
("Introduction to Algorithms، الطبعة 2", "الطبعة 4 (2022)", "للحلقة 21، والخوارزميات عموما", "mitpress.mit.edu"),
]
PICK = [("لو عايز روح مشرفة دلوقتي", "Waves in an Impossible Sea، لـ Strassler. ومقالاته مجانية"), ("لو عايز تفهم الكهربا صح", "Kuphaldt، أول 3 فصول من الجزء الأول. مجاني"), ("لو عايز السلسلة كلها في كتاب", "Code، لـ Petzold، الطبعة 2"), ("لو عايز بالعربي", "مطالعات علمية، لمشرفة. 23 مقال قصير، ومجاني"), ("لو عايز الـ AI", "أول فصل من كتاب Stanford، أغسطس 2026. مجاني")]
e = html.escape
def dep(n): t, c = D[n]; return f'<b class="tag" style="background:{c}">{t}</b>'
def tr(n): return f'<span class="dots">{"●" * n}<i>{"●" * (3 - n)}</i></span>'
def gr(k): t, c = G[k]; return f'<b class="tag" style="background:{c}">{t}</b>'
css = """@page{size:A4 landscape;margin:11mm 11mm 12mm}*{box-sizing:border-box}body{font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif;direction:rtl;margin:0;color:#1C2433;font-size:12.2px;line-height:1.5}
h1{font-size:30px;color:#D42A5C;margin:0 0 4px}h2{font-size:20px;color:#C2500E;margin:0 0 6px;break-after:avoid}h3{font-size:15px;color:#2468D8;margin:12px 0 4px;break-after:avoid}p{margin:0 0 6px;font-size:14px}
table{width:100%;border-collapse:collapse;margin-bottom:8px}th{background:#1C2433;color:#fff;font-size:12px;padding:4px 7px;text-align:right}td{border-bottom:1px solid #D9DEE7;padding:3.5px 7px;vertical-align:top}tr{break-inside:avoid}thead{display:table-header-group}
.tag{color:#fff;border-radius:9px;padding:1px 8px;font-size:10.5px;white-space:nowrap}.dots{color:#0F8A50;letter-spacing:1px;direction:ltr;unicode-bidi:isolate}.dots i{color:#D9DEE7;font-style:normal}.t{font-weight:700;font-size:13.2px}.a{color:#5B6472}.u{direction:ltr;unicode-bidi:isolate;color:#2468D8;font-size:10.5px;word-break:break-all}
.box{background:#F3F5FB;border-radius:12px;padding:10px 16px;margin:8px 0}.leg{display:flex;gap:26px;flex-wrap:wrap}.pick td{font-size:14px}.new{break-before:page;padding-top:6px}"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@400;500;700;800&display=block" rel="stylesheet">'
s = f'<!doctype html><meta charset=utf8>{FONTS}<style>{css}</style><h1>خريطة الكتب: مين بيقول إيه، ونصدقه قد إيه؟</h1><p>كل مصدر دخل السلسلة، وجنبه: بيتكلم عن إيه، وعمقه، ومصداقيته، وقرينا منه قد إيه، ومين تاني بيقول زيه. (29 ديسمبر 2026)</p>'
s += '<div class="box"><div class="leg"><div><b>العمق:</b> ' + " ".join(dep(i) for i in D) + f'</div><div><b>المصداقية:</b> {tr(3)} نص أصلي، أو كتاب جامعي، أو جهة رسمية &nbsp; {tr(2)} متخصص بيشرح أو بيحكي &nbsp; {tr(1)} دليل طريق بس، مبنستشهدش بيه</div></div></div>'
s += '<h2>لو هتقرا حاجة واحدة</h2><table class="pick">' + "".join(f'<tr><td class="t" style="width:32%">{e(a)}</td><td>{e(b)}</td></tr>' for a, b in PICK) + '</table>'
s += '<h2>أهم الكلام اللي بنقوله: مين قاله، ومين أكده، ومين مختلف معاه</h2><table><thead><tr><th style="width:20%">الكلام</th><th style="width:6%">الحلقة</th><th style="width:20%">أول مصدر</th><th style="width:24%">مين تاني بيقول زيه</th><th style="width:20%">مين مختلف، أو إيه اللي ناقص</th><th style="width:10%">الدرجة</th></tr></thead>'
s += "".join(f'<tr><td class="t">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td><td class="a">{e(x)}</td><td>{gr(g)}</td></tr>' for a, b, c, d, x, g in C) + '</table>'
for i, (era, R) in enumerate(B):
    s += f'<h2 class="{"new" if i == 0 else ""}">{"الكتب والأبحاث، من القديم للحديث" if i == 0 else ""}</h2>' if i == 0 else ""
    s += f'<h3>{e(era)}</h3><table><thead><tr><th style="width:7%">السنة</th><th style="width:18%">الكتاب</th><th style="width:20%">بيتكلم عن إيه</th><th style="width:9%">العمق</th><th style="width:7%">المصداقية</th><th style="width:11%">قرينا منه</th><th style="width:10%">زيه مين</th><th style="width:18%">الحلقات واللينك</th></tr></thead>'
    s += "".join(f'<tr><td>{e(y)}</td><td><span class="t">{e(t)}</span><br><span class="a">{e(w)}</span></td><td>{e(ab)}</td><td>{dep(dp)}</td><td>{tr(cr)}</td><td>{e(rd)}</td><td class="a">{e(ot)}</td><td>{e(ep)}<br><span class="u">{e(ln)}</span></td></tr>' for y, t, w, ab, dp, cr, rd, ot, ep, ln in R) + '</table>'
s += '<h2 class="new">من فولدر كليتك: عندك إيه، وإيه الأحدث أو الأقوى</h2><p>فتّشنا 1,626 ملف (قراية بس، مفيش حاجة اتلمست). دول اللي يخصوا السلسلة.</p><table><thead><tr><th style="width:26%">اللي عندك</th><th style="width:32%">الأحدث أو الأقوى</th><th style="width:26%">ليه</th><th style="width:16%">اللينك</th></tr></thead>' + "".join(f'<tr><td class="t">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td><span class="u">{e(d)}</span></td></tr>' for a, b, c, d in L) + '</table>'
s += '<div class="box"><b>حاجات اتغيرت بعد الكتب القديمة، وراعيناها:</b><br>عمر الأرض عند مشرفة 2000 مليون سنة، ودلوقتي حوالي 4500 مليون. &nbsp;·&nbsp; الهيليوم اتشاف في الشمس سنة 1868، مش 1869. &nbsp;·&nbsp; «الكتلة بتزيد مع السرعة» طريقة كلام قديمة. &nbsp;·&nbsp; غلطة Kelvin في عمر الأرض سببها الأساسي إن جوه الأرض بيتحرك، مش الإشعاع (بحث 2007). &nbsp;·&nbsp; الأثير اللي كان بيشيل الضوء طلع مش موجود.</div>'
open(H + "/خريطة_الكتب.html", "w", encoding="utf8").write(s)
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge"); g = b.new_page(); g.goto("file:///" + (H + "/خريطة_الكتب.html").replace("\\", "/")); g.evaluate("""async()=>{for(const w of [400,700,800])await document.fonts.load(w+' 12pt "Baloo Bhaijaan 2"','ابج abc');await document.fonts.ready}"""); g.wait_for_timeout(700)
    g.pdf(path=H + "/خريطة_الكتب.pdf", format="A4", landscape=True, print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>", footer_template='<div style="font-size:9px;width:100%;text-align:center;color:#5B6472"><span class="pageNumber"></span></div>'); b.close()
os.remove(H + "/خريطة_الكتب.html"); print("claims", len(C), "books", sum(len(r) for _, r in B), "college", len(L))
