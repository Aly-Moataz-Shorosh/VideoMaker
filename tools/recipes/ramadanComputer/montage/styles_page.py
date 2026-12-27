"""Aly's page "styles of episode 1" (RTL PDF, landscape): python styles_page.py <pictures folder> <fonts folder> <out .pdf>"""
import sys, os, subprocess, glob
P, F, OUT = (os.path.abspath(a) for a in sys.argv[1:4]); u = lambda p: 'file:///' + p.replace('\\', '/').replace(' ', '%20')
# number, name, reference video, what I saw in it, what it does here, where in the episode, pictures
S = [
 (1, 'الانترو', '<bdi>The Suspects</bdi> + <bdi>John Lewis</bdi>', 'ورق رمادي متني بيتبدّل مع فيلم أسود، الصورة بتتقطّع شرايح، وكل لقطة بتدخل من ضبابية.', 'واحد للسلسلة كلها: حجر، طين، نسيج، كهربا، وبعدين الاسم واللوجو. «رمضان 2027» صغيرة تحت.', 'أول كل حلقة', 'i1 i2 i3'),
 (2, 'الكاميرا تخرج برّة', '<bdi>VOX</bdi> + <bdi>Magnates</bdi>', 'الكاميرا بترجع لورا فيبان إن اللقطة صورة على حيطة، وتتحرك لحاجات متعلّقة جنبها وترجع.', 'للمعلومة الجانبية: أصل كلمة، حاجة ورثناها، تشابه بين حضارات. مش لقلب الشرح.', 'علامة 7. وينفع في 8 و24', 'v1 v2'),
 (3, 'التعريفات', '<bdi>SHIFTS</bdi> + <bdi>Dostoevsky</bdi>', 'أشكال بسيطة حوافيها مرشوشة، لونين تلاتة، وحركة ناعمة من شكل لشكل.', 'شكل واحد ثابت لكل مصطلح تفكير: تجريد، تغليف، تعقيد.', 'علامات 3 إلى 5، و57، و69', 'a1 a2'),
 (4, 'كارت التصحيح', 'طلبك في ملف التعليمات', '', 'ورقة بتدخل جنبك، الغلط يتشطب، والصح يتحط في دايرة. نفس الشكل في كل تصحيح.', 'علامات 6 و15', 'f1'),
 (5, 'حاجات 3D في أوضتك', 'خواطر + 1001 اختراع', 'المجسم واقف جنب المتكلم وكأنه في نفس المكان، وإيده بتعدّي قدامه.', 'رف وحجارة وراك، والعدّاد فوقهم بيتغيّر مع كل حجر.', 'علامات 9 إلى 11، و13، و31', 's1 s2'),
 (6, 'الفاصل', 'INHERITED', 'لقطة قريبة قوي على حاجات صغيرة، والكاميرا بتعدّي عليها لحد الكارت.', 'مكتب عليه حاجات الجزء اللي فات واللي جاي، ورقم الجزء واسمه.', 'بين كل جزء والتاني', 'p1 p2'),
 (7, 'القصة المرسومة', '<bdi>UBC</bdi> + <bdi>Dostoevsky</bdi>', 'ألوان دافية وبنفسجي بملمس فرشاة، وناس صغيرة، والكاميرا بتعدّي من مشهد لمشهد.', 'الشخصية الحقيقية صورة قديمة مقصوصة، والباقي رسم.', 'علامة 25. وينفع في 50 و58 و74', 'k1 k2'),
 (8, 'الشرح 3D', 'الموتور + <bdi>iPhone 17</bdi>', 'خلفية فاضية، حاجة واحدة في النص، نور بيمشي على المعدن، وأسماء على خطوط رفيعة.', 'الترس بيتبني قدامك: دايرة، بتلف، سنان، وبعدين زقّة بزقّة والعدّاد جنبه.', 'علامات 33 إلى 38، و46 إلى 56', 'g1 g2'),
 (9, 'سؤال للدفتر', '<bdi>TRUMP</bdi> + <bdi>Castro</bdi>', 'أسود، والكلام بيتكتب حرف حرف وبينوّر، وعلامات حمرا.', 'أي سؤال هنسيبه لحلقة جاية. الـ 8 دي خطك إنت، والأرقام هي اللي الشاشة قرتها منه.', 'علامة 77', 'q1'),
 (10, 'الاوترو', 'COYOTE VS. ACME', 'حبر أحمر على ورق قديم، شخصيات سودا بملمس طباعة، والدنيا بتجري وراهم.', 'حجر بيجري ورا ترس، وبعدين الترس يجري وراه. حساباتك، المصادر في أول كومنت، واللعبة.', 'آخر كل حلقة', 'o1 o2'),
]
img = lambda n, c='': f'<img class="{c}" src="{u(os.path.join(P, n + ".jpg"))}">'
def card(s):
    n, name, ref, saw, does, where, pics = s; pics = pics.split()
    return f'''<section class="c"><div class="t"><div class="n">{n}</div><h2>{name}</h2><p class="r">المرجع: {ref}</p>{f"<p><b>شفت في الفيديو:</b> {saw}</p>" if saw else ""}<p><b>عندنا:</b> {does}</p><p class="w">{where}</p></div><div class="g k{len(pics)}">{"".join(img(p) for p in pics)}</div></section>'''
pages = ''.join(f'<div class="page">{card(a)}{card(b)}</div>' for a, b in zip(S[::2], S[1::2]))
H = f'''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:Safaa;src:url("{u(os.path.join(F, 'TS-Safaa-Bold.otf'))}")}} @font-face{{font-family:Cairo;src:url("{u(os.path.join(F, 'Cairo.ttf'))}");font-weight:200 1000}}
@page{{size:297mm 210mm;margin:0}} *{{box-sizing:border-box;-webkit-print-color-adjust:exact}} body{{margin:0;font-family:Cairo;color:#10201F;background:#F3F6F6;font-size:13.5pt;line-height:1.65}}
.page{{width:297mm;height:210mm;padding:12mm 14mm;page-break-after:always;overflow:hidden;display:flex;flex-direction:column;gap:7mm}} .page:last-child{{page-break-after:auto}}
h1{{font-family:Safaa;font-size:34pt;margin:0;line-height:1.3;color:#12323A}} h2{{font-family:Safaa;font-size:20pt;margin:0 0 1mm;line-height:1.35;color:#12323A}} .t h2{{padding-left:13mm}} p{{margin:0 0 1.6mm}}
.c{{flex:1;display:flex;gap:8mm;background:#fff;border-radius:4mm;padding:6mm 7mm;min-height:0}} .t{{width:92mm;flex:none;position:relative}} .n{{position:absolute;left:0;top:0;font-weight:900;font-size:26pt;line-height:1;color:#C8761A}}
.r{{color:#4E686B;font-size:11.5pt}} .w{{display:inline-block;background:#12323A;color:#F3F6F6;border-radius:2mm;padding:.6mm 3.4mm;font-size:11.5pt;font-weight:700}}
.g{{flex:1;display:grid;gap:3mm;align-content:center;min-width:0}} .g img{{width:100%;border-radius:2mm;display:block}} .k2{{grid-template-columns:1fr 1fr}} .k1{{justify-items:center}} .k1 img{{width:118mm}} .k3{{grid-template-columns:1fr 1fr}} .k3 img:first-child{{grid-column:1/3;width:46%;margin:auto}} .k3 img{{width:86%;margin:auto}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:6mm}} .two img{{width:100%;border-radius:2mm;display:block}} .cap{{font-weight:800;font-size:12pt;margin-top:1mm}} .cols{{display:grid;grid-template-columns:1fr 1fr;gap:9mm}} ul{{margin:0;padding-right:6mm}} li{{margin-bottom:1.5mm}} .s{{font-size:11pt;color:#3C5558}} </style>
<div class="page"><div><h1>ستايلات الحلقة 1</h1><p>كومبيوتر من الصفر. الفيديو اللي مع الصفحة دي فيه العشر أمثلة بالترتيب ده وبنفس الأرقام. «علامة 7» يعني الـ <bdi>marker</bdi> رقم 7 على التايم لاين بتاعك.</p></div>
<div class="two"><div>{img('raw')}<p class="cap">لقطتك زي ما اتصورت</p></div><div>{img('graded')}<p class="cap">بعد الألوان</p></div></div>
<div class="cols"><div><h2>اللي اتغيّر في لقطاتك</h2><ul><li>الأطراف أغمق شوية فتبان إنت الأول، والدهب والأحمر أنضف.</li><li>لا فيه قص ولا نور متركّب، وملامحك وتفاصيل وشك زي ما هي.</li><li>طبقتين فوق الحلقة كلها في <bdi>Premiere</bdi>، وتقدر تطفيهم من علامة العين.</li></ul></div>
<div><h2>للتصوير الجاي</h2><ul><li>ابعد عن الحيطة متر ونص أو أكتر. ده أكتر حاجة بتدي عمق.</li><li>نور واحد كبير وناعم من الجنب، ولمبة دافية صغيرة وراك.</li><li>الكاميرا الأساسية في الموبايل مش الواسعة، والتعريض وتوازن الأبيض مقفولين.</li><li>سرعة الغالق 1/50 عشان نور البيت ميرعّش.</li></ul></div></div></div>
{pages}
<div class="page"><h1>اللي لسه ناقص</h1><div class="cols"><div><h2>من طلباتك ومتعملش لسه</h2><ul><li>الجمل المشهورة في الانترو: جملة <bdi>Vsauce</bdi>، وجملة <bdi>connect the dots</bdi>، وبيت الشعر. محتاج أدوّر على الفيديوهات الأصلية الأول.</li><li>مشهد راعي الغنم بالـ AI (علامة 2): هقولك السعر قبل أي تجربة.</li><li>باقي العلامات الـ 77: بعد ما تختار الستايلات.</li><li>صورة جدك الله يرحمه (علامة 40): شفت إنك حطيتها في الفولدر، ومستخدمتهاش في أي مثال.</li><li>جملة الكتاب في الاوترو: كتبت «ممكن»، فسايبها لحد ما تقرر.</li></ul></div>
<div><h2>في After Effects</h2><p>كارت التصحيح موجود كملف تعدّل فيه الكلام والألوان بنفسك: <bdi>correction_card.aep</bdi> في فولدر <bdi>assets/templates</bdi>.</p><h2>مصادر الصور</h2><p class="s">كلها ملكية عامة من <bdi>Wikimedia Commons</bdi>: لوح <bdi>Plimpton 322</bdi>، رسمة جاكار (<bdi>Conquy</bdi>)، كومبيوتر <bdi>ENIAC</bdi> (الجيش الأمريكي)، الخديوي إسماعيل (مكتبة الكونجرس).</p><p class="s">«ورثناها من البابليين»: موقع MacTutor، جامعة سانت أندروز.</p><p class="s">1875: اتفاقية المتر، أرشيف الخارجية الأمريكية (FRUS).</p>
<h2>شفتها إزاي</h2><p class="s">اللي عنده فيديو في صفحته شفته وهو بيتحرك. المشاريع دي مفيهاش فيديو، فشفت الصور المتحركة بس: <bdi>CANCER</bdi>، <bdi>TRUMP</bdi>، <bdi>NBC</bdi>، <bdi>Retratos</bdi>، <bdi>Elusive beauty</bdi>. الموتور والماكينة صور ثابتة بس. مشروع <bdi>Fujifilm</bdi>: شفت أول فيديو من تلاتة.</p></div></div></div></html>'''
h = os.path.join(P, 'page.html'); open(h, 'w', encoding='utf-8').write(H)
exe = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe') if os.path.exists(p))
os.makedirs(os.path.dirname(OUT), exist_ok=True); subprocess.run([exe, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + os.path.join(P, '_prof'), '--virtual-time-budget=6000', '--print-to-pdf=' + OUT, u(h)], check=True, capture_output=True); print('pdf', os.path.getsize(OUT) // 1024, 'KB')
