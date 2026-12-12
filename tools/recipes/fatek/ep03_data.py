# «فاتك إيه؟» ep03 data (week 5 -> 11 Dec 2026, publish Sat 12 Dec). Anchors = words as Whisper wrote them in assets/voice/words_check.json
# ('word#n' = n-th occurrence of a word CONTAINING the text; '=word' = the word itself only). Built FROM script_v3.md (checklist 10a).
# Shot kinds: '<id>' = source shot (public ep03/page_<id>.png, made by prep_ep03.py), 'pub:<public path>' = any picture in public,
# 'clip:<public path>@<sec>' = video from <sec> at its anchor. Logos 'epNN:<f>' = public/projects/fatek/epNN/logos/<f>.
# Badges «من N أيام» counted to the publish day 12 Dec.
PUBLISH = '2026-12-12'
DATE = 'الحلقة 3 · 5 ← 11 ديسمبر 2026'
WEEK = 'EP 03 · 12 DEC 2026'
E3 = 'projects/fatek/ep03'
HOOK = [('OpenAI', 'OpenAI نزّلت model بيسمع ويشوف الفيديو بنفسه'), ('وفيلم', 'فيلم معمول بالـ AI كسب 200 ألف دولار')]
HOOK_CLIPS = [('OpenAI', f'{E3}/hook_astra.mp4'), ('وفيلم', f'{E3}/hook_prize.mp4')]
EP02_THUMB = 'pub:projects/fatek/ep02/ep02_thumb.jpg'
ITEMS = [
  dict(sec='S02', n=1, title='GPT-6.3 Astra', src='openai.com · cnbc.com · higgsfield.ai',
       shots=[('astra2', ''), (f'clip:{E3}/hook_astra.mp4@0', 'بيفهم'), ('astra2', 'وفيه')],
       logos=[('ep02:openai.svg', 'OpenAI'), ('ep01:higgsfield.png', 'هيكس')], badges=[('امبارح', 'نزلت')],
       facts=[('أسترا', 'GPT-6.3 Astra', 'الـ model الجديد من OpenAI'), ('بيفهم', 'بيفهم الصوت والحركة 🎬', 'مش بيحوّل الفيديو لكلام وصور'),
              ('persistent', 'persistent mode · Codex', 'يشتغل لوحده ساعات'), ('أضعاف', 'الـ usage × 3', 'Plus · Pro · Business'),
              ('هيكس', 'موجود على Higgsfield', 'من نفس اليوم')]),
  dict(sec='S03', n=2, title='YouTube والأغاني المعمولة بالـ AI', src='tubefilter.com · thenextweb.com',
       shots=[('ytmusic', ''), ('ytmusic2', '=بس')], logos=[('ep01:youtube.png', '=يوتيوب')], badges=[('من تمن أيام', 'قالت')],
       facts=[('بالكامل', 'أغنية AI بالكامل', 'مالهاش من فلوس Premium و YouTube Music'), ('البشر', 'الفلوس للفنانين البشر', ''),
              ('الإعلانات', 'بتكسب من الإعلانات عادي ✓', ''), ('كاتبه', 'كلام بني آدم + صوت AI = ؟', 'قولولي في الـ comments 👇')]),
  dict(sec='S04', n=3, title='تحديث: الفايزين في مسابقة Higgsfield', src='higgsfield.ai', winners=True,
       shots=[(EP02_THUMB, ''), ('hfwin', 'والنتيجة'), (f'clip:{E3}/win/01_clip.mp4@0', 'أنثروبي'), (f'clip:{E3}/win/02_clip.mp4@0', 'جوجلي'),
              (f'clip:{E3}/win/03_clip.mp4@0', 'والثالث'), (f'clip:{E3}/hook_prize.mp4@0', 'وحطت'), ('hfchg', 'ولو')],
       qrs=[('qr_ep02_hf.png', 'الحلقة')], logos=[('ep01:higgsfield.png', 'هيكسفيلد')], badges=[('من تمن أيام', 'والنتيجة')],
       facts=[('الحلقة', 'زي ما قلنا في الحلقة 2', '5 ديسمبر · الدقيقة 5:23'), ('أنثروبي', '🥇 ANTHROPY', '200 ألف دولار'),
              ('جوجلي', '🥈 Googly', '150 ألف دولار'), ('والثالث', '🥉 فيلم ساخر', '100 ألف دولار · And first place and $200,000 goes to…'),
              ('ريجا', 'الأول والتالت من ريجا', 'لاتفيا'), ('وحطت', 'الـ 20 فيلم الكسبانين', 'مقطع + QR لكل فيلم بعد الخبر ده'),
              ('Runtime', 'مسابقة Runtime', 'التقديم لحد 13 ديسمبر · 2 الضهر بتوقيت مصر')]),
  dict(sec='S05', n=4, title='YouTube و الـ dynamic thumbnails', src='9to5google.com',
       shots=[('thumbs', '')], logos=[('ep01:youtube.png', '=يوتيوب')], badges=[('من تلات أيام', 'بدأت')],
       facts=[('dynamic', 'dynamic thumbnails', ''), ('الحد', 'لحد 3 thumbnails', 'للفيديو الواحد'), ('يختار', 'YouTube يختار لكل مشاهد', 'الأنسب ليه'),
              ('الكمبيوتر', 'من الكمبيوتر بس 💻', 'فيديوهات طويلة · مش Shorts')]),
  dict(sec='S06', n=5, title='Nano Banana 3 و Canva Cora', src='blog.google · techcrunch.com',
       shots=[('nb3', ''), ('cora', 'Canva')], logos=[('ep02:google.svg', 'جوجل'), ('ep03:canva.svg', 'Canva')], badges=[('من أربع أيام', 'نزلت')],
       facts=[('banana', 'Nano Banana 3', 'أدق model صور عند Google'), ('تعدل', 'عدّل حاجة واحدة', 'والباقي يفضل زي ما هو'),
              ('layers', 'layers + upscale لحد 8K', ''), ('كورة', 'Canva Cora', 'assistant واحد'), ('بوسترات', 'بوسترات · مواقع · عروض', 'و charts · بدل agents كتير')]),
  dict(sec='S07', n=6, title='شخصية السنة + Claude Duet', src='thewrap.com · claude.com',
       shots=[('time', ''), ('duet', 'ديواء')], logos=[('ep01:anthropic.png', 'انثرابيك'), ('ep01:claude.svg', 'ديواء')], badges=[('من يومين', 'اختارت')],
       facts=[('داريو', 'Dario Amodei', 'شخصية السنة · TIME'), ('ديواء', 'Claude Duet', 'agent بيبدأ الشغل لوحده'), ('Waitlist', 'من غير waitlist ✓', 'Pro · Max · Ultra · Team'),
              ('أوروبا', 'ما عدا أوروبا وبريطانيا وسويسرا', 'EEA · UK · Switzerland'), ('مصر', 'متاح في مصر ✓', '')]),
  dict(sec='S08', n=7, title='تحديث: العربيات الصيني في أمريكا', src='moolenaar.house.gov',
       shots=[(EP02_THUMB, ''), ('carban', 'العربيات')], qrs=[('qr_ep02_car.png', 'قلنا')], badges=[('من تلات أيام', 'صوت')],
       facts=[('قلنا', 'زي ما قلنا في الحلقة 2', '5 ديسمبر · الدقيقة 6:16'), ('العربيات', 'عربيات متصلة بالنت', 'الصين · روسيا · دول تانية'),
              ('بالإجماع', 'النواب: بالإجماع ✓', ''), ('الشيوخ', 'الخطوة الجاية: مجلس الشيوخ', '')]),
  dict(sec='S09', n=8, title='تحديث: كورس الـ motion graphics', src='YouTube · Aly Shorosh',
       shots=[(f'pub:{E3}/crs_0cU2MTqc5VA.jpg', ''), (f'pub:{E3}/crs_EgZ5COFhud0.jpg', 'فيديوهات'), (f'pub:{E3}/crs_2scJ8ENJGqQ.jpg', 'لحد')],
       qrs=[('qr_course_pl.png', 'والQR')], logos=[('ep01:youtube.png', 'كرس')],
       facts=[('الموشن', 'كورس motion graphics', 'بالمصري · ببلاش'), ('وتلات', '3 فيديوهات نزلوا', 'يوم ويوم لأ'), ('والQR', 'الـ playlist كلها', 'امسح الـ QR')]),
]
# the 20 contest-winning films (shown after S04, 6 s each, own sound low): place -> Arabic label
PLACE = {'1st': 'المركز الأول', '2nd': 'المركز التاني', '3rd': 'المركز التالت', 'Audience Choice': 'اختيار الجمهور', 'World Concept': 'أحسن عالم',
         'Art Direction': 'أحسن Art Direction', 'Storytelling': 'أحسن حكاية', 'Wild Card': 'Wild Card', 'Character Performance': 'أحسن أداء'}
COUNTRY = {'Latvia': 'لاتفيا', 'Kazakhstan': 'كازاخستان', 'France': 'فرنسا', 'Spain': 'إسبانيا', 'Colombia - Venezuela': 'كولومبيا · فنزويلا',
           'Brazil': 'البرازيل', 'Hong Kong': 'هونج كونج', 'Indonesia': 'إندونيسيا'}
WIN_SEC = 6.0
