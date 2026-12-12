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
V = f'{E3}/vid'                                    # official product videos (research/videos -> public by prep_media_ep03.py), Aly review 1 note 2
def full(name, sec, label):
    o = {'full': True, 'label': label}
    if name in ('ytmusic_fox32', 'car_moolenaar'): o['inset'] = True      # their own lower-third bar would sit under our captions
    return (f'clip:{V}/{name}.mp4@{sec}', o)
ITEMS = [
  dict(sec='S02', n=1, title='GPT-6.3 Astra', src='openai.com · cnbc.com · higgsfield.ai',
       shots=[(full('astra_intro', 5.5, 'الفيديو: OpenAI')[0], '', full('astra_intro', 5.5, 'الفيديو: OpenAI')[1]),
              (full('astra_made', 15, 'الفيديو: OpenAI · Astra بيتفرج على عزف بيانو وبيصححه')[0], 'بيفهم', full('astra_made', 15, 'الفيديو: OpenAI · Astra بيتفرج على عزف بيانو وبيصححه')[1]),
              (full('astra_made', 60, 'الفيديو: OpenAI')[0], 'persistent', full('astra_made', 60, 'الفيديو: OpenAI')[1]),
              ('astra2', 'واليوسج')],
       holds=[(f'{V}/astra_intro.mp4', 108, 6, 'الفيديو: OpenAI · Introducing GPT-6.3 Astra')],
       logos=[('ep02:openai.svg', 'OpenAI'), ('ep01:higgsfield.png', 'هيكس')], badges=[('امبارح', 'نزلت')],
       facts=[('أسترا', 'GPT-6.3 Astra', 'الـ model الجديد من OpenAI'), ('بيفهم', 'بيفهم الصوت والحركة 🎬', 'مش بيحوّل الفيديو لكلام وصور'),
              ('persistent', 'persistent mode · Codex', 'يشتغل لوحده ساعات'), ('أضعاف', 'الـ usage × 3', 'Plus · Pro · Business'),
              ('هيكس', 'موجود على Higgsfield', 'من نفس اليوم')]),
  dict(sec='S03', n=2, title='YouTube والأغاني المعمولة بالـ AI', src='tubefilter.com · thenextweb.com',
       shots=[(full('ytmusic_fox32', 36, 'الفيديو: FOX 32 Chicago')[0], '', full('ytmusic_fox32', 36, 'الفيديو: FOX 32 Chicago')[1]), ('ytmusic', 'اشتراكات'),
              (full('ytmusic_fox32', 71, 'الفيديو: FOX 32 Chicago')[0], 'للفنانين', full('ytmusic_fox32', 71, 'الفيديو: FOX 32 Chicago')[1]), ('ytmusic2', '=بس')], logos=[('ep01:youtube.png', '=يوتيوب')], badges=[('من تمن أيام', 'قالت')],
       facts=[('بالكامل', 'أغنية AI بالكامل', 'مالهاش من فلوس Premium و YouTube Music'), ('البشر', 'الفلوس للفنانين البشر', ''),
              ('الإعلانات', 'بتكسب من الإعلانات عادي ✓', ''), ('كاتبه', 'كلام بني آدم + صوت AI = ؟', 'قولولي في الـ comments 👇')]),
  dict(sec='S04', n=3, title='تحديث: الفايزين في مسابقتين من Higgsfield', src='higgsfield.ai', winners=True, festival=True,
       shots=[(EP02_THUMB, ''), ('hfwin', 'والنتيجة'), (f'clip:{E3}/win/01_clip.mp4@0', 'أنتروبي'), (f'clip:{E3}/win/02_clip.mp4@0', 'جوجلي'),
              (f'clip:{E3}/win/03_clip.mp4@0', 'ساخر'), ('hffest', 'وكمان'), ('hffest2', 'أكتوبر'), (f'clip:{E3}/fest/01_clip.mp4@0', 'لسنتماه'),
              (f'clip:{E3}/fest/02_clip.mp4@0', 'فوكوشيما'), (f'clip:{E3}/fest/03_clip.mp4@0', 'Field'), (f'clip:{E3}/hook_prize.mp4@0', 'وحطت'), ('hfchg', 'ولو')],
       qrs=[('qr_ep02_hf.png', 'الحلقة')], logos=[('ep01:higgsfield.png', 'هيكسفيلد')], badges=[('من تمن أيام', 'والنتيجة')],
       facts=[('الحلقة', 'زي ما قلنا في الحلقة 2', '5 ديسمبر · الدقيقة 5:23'), ('التالنت', 'Talent Contest', '2,642 فيلم'), ('أنتروبي', '🥇 ANTHROPY', '200 ألف دولار'),
              ('جوجلي', '🥈 Googly', '150 ألف دولار'), ('ساخر', '🥉 فيلم ساخر', '100 ألف دولار · And first place and $200,000 goes to…'),
              ('ريجا', 'الأول والتالت من ريجا', 'لاتفيا'), ('وكمان', 'Global Film Festival', 'اتعلنت آخر أكتوبر · 5,000 فيلم'),
              ('لسنتماه', '🥇 Listen to Meh', 'نص مليون دولار'), ('فوكوشيما', '🥈 Fukushima', '200 ألف دولار'), ('Field', '🥉 The Field Agent', '100 ألف دولار'),
              ('وحطت', 'الـ 34 فيلم الكسبانين', 'مقطع + QR لكل فيلم بعد الخبر ده'),
              ('Run', 'مسابقة Runtime', 'التقديم لحد 13 ديسمبر · 2 الضهر بتوقيت مصر')]),
  dict(sec='S05', n=4, title='YouTube و الـ dynamic thumbnails', src='9to5google.com',
       shots=[(full('thumbs_insider', 145, 'الفيديو: YouTube · Made on YouTube')[0], '', full('thumbs_insider', 145, 'الفيديو: YouTube · Made on YouTube')[1]),
              (full('thumbs_insider', 169.5, 'الفيديو: YouTube · Made on YouTube')[0], 'تحط', full('thumbs_insider', 169.5, 'الفيديو: YouTube · Made on YouTube')[1]),
              ('thumbs', 'الكمبيوتر')],
       holds=[(f'{V}/thumbs_insider.mp4', 145, 4.5, 'الفيديو: YouTube · Dynamic Thumbnails')], logos=[('ep01:youtube.png', '=يوتيوب')], badges=[('من تلات أيام', 'بدأت')],
       facts=[('dynamic', 'dynamic thumbnails', ''), ('الحد', 'لحد 3 thumbnails', 'للفيديو الواحد'), ('يختار', 'YouTube يختار لكل مشاهد', 'الأنسب ليه'),
              ('الكمبيوتر', 'من الكمبيوتر بس 💻', 'فيديوهات طويلة · مش Shorts')]),
  dict(sec='S06', n=5, title='Nano Banana 3 و Canva Cora', src='blog.google · techcrunch.com',
       shots=[(full('nb3_deepmind', 1, 'الفيديو: Google DeepMind')[0], '', full('nb3_deepmind', 1, 'الفيديو: Google DeepMind')[1]),
              (full('nb3_deepmind', 66.5, 'الفيديو: Google DeepMind · «غيّر الكلام اللي على العلبة لكوري»')[0], 'تعدل', full('nb3_deepmind', 66.5, 'الفيديو: Google DeepMind · «غيّر الكلام اللي على العلبة لكوري»')[1]),
              (full('nb3_gemini', 40, 'الفيديو: Google Gemini · layers')[0], 'وتقسمها', full('nb3_gemini', 40, 'الفيديو: Google Gemini · layers')[1]),
              ('nb3', 'وupscale'),
              (full('cora_canva', 20.5, 'الفيديو: Canva')[0], 'Canva', full('cora_canva', 20.5, 'الفيديو: Canva')[1]),
              (full('cora_canva', 44, 'الفيديو: Canva')[0], 'بوسترات', full('cora_canva', 44, 'الفيديو: Canva')[1]), ('cora', 'بدل')],
       holds=[(f'{V}/nb3_deepmind.mp4', 56.5, 5, 'الفيديو: Google DeepMind · Nano Banana 3'), (f'{V}/cora_canva.mp4', 49, 5, 'الفيديو: Canva · Cora')], logos=[('ep02:google.svg', 'جوجل'), ('ep03:canva.svg', 'Canva')], badges=[('من أربع أيام', 'نزلت')],
       facts=[('banana', 'Nano Banana 3', 'أدق model صور عند Google'), ('تعدل', 'عدّل حاجة واحدة', 'والباقي يفضل زي ما هو'),
              ('layers', 'layers + upscale لحد 8K', ''), ('كورة', 'Canva Cora', 'assistant واحد'), ('بوسترات', 'بوسترات · مواقع · عروض', 'و charts · بدل agents كتير')]),
  dict(sec='S07', n=6, title='شخصية السنة + Claude Duet', src='thewrap.com · claude.com',
       shots=[(full('time_dario', 0.5, 'الفيديو: TIME · Dario Amodei')[0], '', full('time_dario', 0.5, 'الفيديو: TIME · Dario Amodei')[1]), ('time', 'شخصية'),
              (full('duet_claude', 14.5, 'الفيديو: Claude')[0], 'ديواء', full('duet_claude', 14.5, 'الفيديو: Claude')[1]),
              (full('duet_claude', 20, 'الفيديو: Claude')[0], 'تطلب', full('duet_claude', 20, 'الفيديو: Claude')[1]),
              (full('duet_claude', 76, 'الفيديو: Claude')[0], 'Waitlist', full('duet_claude', 76, 'الفيديو: Claude')[1]), ('duet', 'أوروبا')],
       holds=[(f'{V}/duet_claude.mp4', 79, 5, 'الفيديو: Claude · Claude Duet')], logos=[('ep01:anthropic.png', 'انثرابيك'), ('ep01:claude.svg', 'ديواء')], badges=[('من يومين', 'اختارت')],
       facts=[('داريو', 'Dario Amodei', 'شخصية السنة · TIME'), ('ديواء', 'Claude Duet', 'agent بيبدأ الشغل لوحده'), ('Waitlist', 'من غير waitlist ✓', 'Pro · Max · Ultra · Team'),
              ('أوروبا', 'ما عدا أوروبا وبريطانيا وسويسرا', 'EEA · UK · Switzerland'), ('مصر', 'متاح في مصر ✓', '')]),
  dict(sec='S08', n=7, title='تحديث: العربيات الصيني في أمريكا', src='moolenaar.house.gov',
       shots=[(EP02_THUMB, ''), (full('car_moolenaar', 21, 'الفيديو: مجلس النواب الأمريكي · النائب John Moolenaar')[0], 'العربيات', full('car_moolenaar', 21, 'الفيديو: مجلس النواب الأمريكي · النائب John Moolenaar')[1]),
              ('carban', 'بالإجماع')],
       holds=[(f'{V}/car_moolenaar.mp4', 5.6, 8.3, 'الفيديو: مجلس النواب الأمريكي · النائب John Moolenaar',
               'بفخر بقف النهاردة علشان أدعم القانون المهم ده، اللي الحزبين متفقين عليه')], qrs=[('qr_ep02_car.png', 'قلنا')], badges=[('من تلات أيام', 'صوت')],
       facts=[('قلنا', 'زي ما قلنا في الحلقة 2', '5 ديسمبر · الدقيقة 6:16'), ('العربيات', 'عربيات متصلة بالنت', 'الصين · روسيا · دول تانية'),
              ('بالإجماع', 'النواب: بالإجماع ✓', ''), ('الشيوخ', 'الخطوة الجاية: مجلس الشيوخ', '')]),
  dict(sec='S09', n=8, title='تحديث: كورس الـ motion graphics', src='YouTube · Aly Shorosh',
       shots=[(f'pub:{E3}/crs_0cU2MTqc5VA.jpg', ''), (full('course_02', 116, 'من الكورس · الفيديو 2')[0], 'فيديوهات', full('course_02', 116, 'من الكورس · الفيديو 2')[1]),
              (f'pub:{E3}/crs_2scJ8ENJGqQ.jpg', 'لحد')],
       holds=[(f'{V}/course_02.mp4', 119, 5, 'من الكورس · الفيديو 2')],
       qrs=[('qr_course_pl.png', 'والQR')], logos=[('ep01:youtube.png', 'كرس')],
       facts=[('الموشن', 'كورس motion graphics', 'بالمصري · ببلاش'), ('وتلات', '3 فيديوهات نزلوا', 'يوم ويوم لأ'), ('والQR', 'الـ playlist كلها', 'امسح الـ QR')]),
]
# the 20 contest-winning films (shown after S04, 6 s each, own sound low): place -> Arabic label
PLACE = {'Aly': '', 'Honorable Mention': 'تنويه خاص', '1st': 'المركز الأول', '2nd': 'المركز التاني', '3rd': 'المركز التالت', 'Audience Choice': 'اختيار الجمهور', 'World Concept': 'أحسن عالم',
         'Art Direction': 'أحسن Art Direction', 'Storytelling': 'أحسن حكاية', 'Wild Card': 'Wild Card', 'Character Performance': 'أحسن أداء'}
COUNTRY = {'Latvia': 'لاتفيا', 'Kazakhstan': 'كازاخستان', 'France': 'فرنسا', 'Spain': 'إسبانيا', 'Colombia - Venezuela': 'كولومبيا · فنزويلا',
           'Brazil': 'البرازيل', 'Hong Kong': 'هونج كونج', 'Indonesia': 'إندونيسيا',
           'KR': 'كوريا', 'korea': 'كوريا', 'Sénégal': 'السنغال', 'Turkey': 'تركيا', 'Japan': 'اليابان', 'Barcelona': 'برشلونة', 'Philippines': 'الفلبين', 'Egypt': 'مصر'}
NO_COUNTRY = ('World',)                 # profile says «World» = no country
WIN_SEC = 6.0

# note 5 (Aly 2026-12-12 «و ممكن تزود voice over»): presenter line over the product video (one TTS call, assets/voice/vo)
VO = {'astra_intro': 'vo_astra', 'thumbs_insider': 'vo_thumbs', 'nb3_deepmind': 'vo_nb3', 'cora_canva': 'vo_cora', 'duet_claude': 'vo_duet'}
