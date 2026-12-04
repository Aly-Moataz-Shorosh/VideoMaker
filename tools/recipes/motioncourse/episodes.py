"""Motion course — the 25 topic videos: thumbnail words + picture, YouTube titles, description, pinned comment (Aly 2026-12-04
«اعملي ال thumnail و ال title and description for all episodes»). Template = video 10 v7 left1 (his selfie LEFT, calm; words + topic
panel RIGHT, vivid; Higgsfield draws everything incl. the 25-diamond strip with the number). Cuts = topic_split.py (G).
EP[n] = (white line, gold title, programs, picture inside the glass panel, [3 titles], about (1-2 lines), pinned comment, hashtags)."""

# topic starts inside the 9:58:44 file (seconds). Video starts are exact (topic_split.py); the rest = transcript line where
# the topic starts (tools: D:/Temp snap), else the minute mark of الـ56_موضوع.md.
TOPICS = [
 (1, 0, 'تاريخ الجرافيك وخريطة مجالاته'), (1, 841, 'الموشن جرافيك يعني إيه + أمثلة'), (1, 1252, 'قواعد التصميم'),
 (1, 1378, 'البرامج والمراجع'),
 (2, 1464, 'الريزوليوشن والـ Aspect Ratio والطبقات والفريم ريت'),
 (3, 2573, 'واجهة After Effects'), (3, 3140, 'إعداد الـ Composition'), (3, 3478, 'الاستيراد والـ Preview'),
 (3, 3773, 'التايم لاين والطبقات'), (3, 4264, 'الترانسفورم والـ Anchor Point'),
 (4, 4734, 'مشروع النحلة: الكي فريمز'), (4, 6337, 'الـ Motion Path والـ Auto-Orient والـ Motion Blur'),
 (5, 7318, 'الرندر'), (5, 7620, 'FFmpeg'), (5, 8040, 'تاسك العربية + المراجعة'),
 (6, 8659, 'تجميع الماتريال: Raster و Vector'),
 (7, 9808, 'فوتوشوب للموشن'),
 (8, 12044, 'اليستريتور للموشن'),
 (9, 13515, 'المود بورد والألوان'), (9, 13780, 'أنواع الكي فريم'),
 (10, 14489, 'الـ Graph Editor'), (10, 15600, 'Motion Blur'), (10, 15840, 'الخلاصة والتاسك'),
 (11, 16055, 'أنواع الطبقات والكتابة بالعربي'), (11, 17400, 'Effects & Presets'),
 (12, 17941, 'Source Text والـ Guides والكتابة على مسار'), (12, 18522, 'Typewriter والـ Range Selector'),
 (13, 19123, 'مراجعة تاسك الطلبة'), (13, 19200, 'Text Animators'),
 (14, 20648, 'Parenting والـ Null Object'),
 (15, 21350, 'Solid و Shape والـ Pen Tool'), (15, 22134, 'Auto Trace والمورف'),
 (16, 23068, 'Groups و Fill/Stroke و Gradient'), (16, 24120, 'Repeater والـ Path Operations'), (16, 24540, 'تفكيك شغل حقيقي: الأشكال'),
 (17, 25537, 'Track Mattes'), (17, 26303, 'Masks'),
 (18, 26700, 'تفكيك فيديو هاري بوتر 2013 وغيره'),
 (19, 27609, 'الصوت والـ Waveform'), (19, 27810, 'السرعة والـ Time Remapping'),
 (20, 28064, 'Puppet و Rig و DUIK و RubberHose'), (20, 29049, 'قوانين الأنيميشن والريفرنس والـ AI'),
 (21, 29849, 'الكروما بالـ Keylight'), (21, 30040, 'Roto Brush و Mocha'), (21, 30547, 'الرسم على الفيديو Paint'),
 (22, 30814, 'طبقات 3D وكاميرا وإضاءة'), (22, 31740, 'برامج وبلاجنز الـ 3D'), (22, 32400, 'Precompose والـ Media Encoder'),
 (23, 32646, 'Lip Sync بالـ Expressions'),
 (24, 33720, 'Blending Modes'), (24, 34020, 'Layer Styles'), (24, 34320, 'خطوات صناعة فيديو موشن + شغل الطلبة'),
 (24, 34680, 'البلاجنز'),
 (25, 34916, 'Content-Aware Fill'), (25, 35099, 'Tracking والـ 3D Camera Tracker'), (25, 35801, 'Stabilizer'),
]
END = 35924.84
STARTS = {v: min(t for vv, t, _ in TOPICS if vv == v) for v in range(1, 26)}

AE, PS, AI = 'after-effects', 'photoshop', 'illustrator'
EP = {
 1: ('يعني إيه أصلا؟ وجه منين؟', 'الموشن جرافيك', [AE],
     'a prehistoric cave wall with a hand-painted hunting scene on the left half of the panel that turns, towards the right, into a glowing '
     'branching map of the graphics fields: four glowing branches with simple icons (a poster for design, a play button for motion, '
     'a 3D cube, a game controller); the cute cartoon bee flies from the cave painting along a golden motion path into the glowing map',
     ['يعني إيه موشن جرافيك؟ من رسمة الكهف لحد After Effects | كورس الموشن جرافيك 1',
      'الموشن جرافيك يعني إيه وبيتعمل بإيه؟ أول فيديو في الكورس المجاني',
      'قبل ما تفتح After Effects: الجرافيك جه منين والموشن يعني إيه؟'],
     'أول فيديو في كورس الموشن جرافيك المجاني: الجرافيك بدأ إزاي من رسمة على حيطة كهف، ومجالاته النهاردة، والموشن جرافيك يعني إيه بأمثلة، وقواعد التصميم اللي بتريّح العين، والبرامج اللي هنشتغل بيها.',
     'إنت داخل الكورس ده علشان إيه؟ شغل، فريلانس، ولا هواية؟ اكتبلي وأنا هرد عليك.',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #تصميم_جرافيك'),
 2: ('لازم تعرفهم قبل ما تبدأ', 'FPS + Resolution', [AE],
     'on the left half a photo of an eagle zoomed in so much that its eye breaks into big square pixels, on the right half a flip book '
     'whose pages fan out one after another like film frames; the cute cartoon bee flies through the fanned pages leaving a trail of frames',
     ['يعني إيه Resolution و Frame Rate؟ المصطلحات اللي لازم تعرفها | كورس الموشن جرافيك 2',
      'الفريم ريت والريزوليوشن والـ Aspect Ratio ببساطة',
      'ليه الفيديو 24 أو 30 فريم؟ مصطلحات الموشن جرافيك في 18 دقيقة'],
     'المصطلحات اللي هتقابلك في كل مشروع: Compositing، والريزوليوشن يعني إيه، والـ Aspect Ratio، والطبقات، والفريم ريت وليه الفيديو بيبقى 24 أو 30 فريم في الثانية.',
     'إنت بتصدّر فيديوهاتك كام فريم في الثانية؟ 24 ولا 30 ولا 60؟ وليه؟',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #FrameRate'),
 3: ('أول مرة تفتح البرنامج؟', 'واجهة After Effects', [AE],
     'a clean glowing After Effects-like workspace built from three glass panels (a project panel on the left, a big composition viewer '
     'in the middle, a timeline with coloured layer bars at the bottom), each panel lit with its own soft colour; the cute cartoon bee '
     'stands on the viewer pointing at the panels like a tour guide',
     ['واجهة After Effects من الصفر وأول Composition | كورس الموشن جرافيك 3',
      'أول مرة تفتح After Effects؟ ابدأ من هنا',
      'After Effects للمبتدئين: الواجهة والتايم لاين والـ Anchor Point'],
     'أول مرة نفتح After Effects مع بعض: الواجهة والبانلز، وإزاي تعمل Composition بالمقاس والسرعة والمدة، والاستيراد والـ Preview، والتايم لاين والطبقات، وخصائص الترانسفورم والـ Anchor Point.',
     'عندك After Effects متسطب؟ اكتبلي نسختك كام، وقولي لو قابلتك أي مشكلة في التسطيب.',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #تعلم_افتر_افكتس'),
 4: ('أول أنيميشن ليك', 'الكي فريمز', [AE],
     'the cute cartoon bee flying along a curved dotted golden motion path between two big glowing keyframe diamonds, small dots along '
     'the path showing every frame, its head turned in the flying direction, a soft motion-blur trail behind its wings',
     ['أول أنيميشن ليك في After Effects: النحلة والكي فريمز | كورس الموشن جرافيك 4',
      'يعني إيه Keyframe؟ اعمل أول حركة في After Effects',
      'حرّك نحلة على مسار: Keyframes و Motion Path و Motion Blur'],
     'مشروع النحلة من أوله لآخره: يعني إيه كي فريم، وإزاي البرنامج بيملا الطريق بين نقطتين، والـ Motion Path، والـ Auto-Orient علشان النحلة تبص في اتجاه طيرانها، والـ Motion Blur.',
     'عملت النحلة؟ ارفع الفيديو بتاعك في أي مكان وحط اللينك هنا وأنا هشوفه.',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #Keyframes'),
 5: ('خلصت؟ طلّعه فيديو', 'الرندر + FFmpeg', [AE],
     'a glowing render queue bar filling up with golden light, at its end a shiny MP4 video file card popping out with sparkles, and next to '
     'it a small black terminal window with one glowing green command line made of dots and dashes (no readable words); the cute cartoon '
     'bee carries the finished video file',
     ['إزاي تصدّر فيديو من After Effects؟ الرندر + FFmpeg | كورس الموشن جرافيك 5',
      'After Effects مش بيطلع MP4؟ الحل في سطر FFmpeg واحد',
      'الرندر والتصدير في After Effects وتحويل الصيغ بـ FFmpeg'],
     'خلصت الفيديو وعايز تسيفه؟ الرندر في After Effects، وليه مش بيطلع MP4 على طول، وإزاي تحوّل أي صيغة بسطر واحد في FFmpeg، وبعدها أول تاسك والمراجعة عليه لايف.',
     'إنت بتصدّر من After Effects إزاي؟ Render Queue ولا Media Encoder ولا FFmpeg؟',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #FFmpeg'),
 6: ('ليه الصورة بتبوظ لما تكبرها؟', 'Raster + Vector', [PS, AI],
     'the same round golden logo shown twice side by side and both scaling up: the left one breaking into big blocky pixels (raster), '
     'the right one staying perfectly smooth and sharp with vector anchor points and handles on its edge (vector); the cute cartoon bee '
     'holds a big magnifying glass between them',
     ['Raster ولا Vector؟ ليه الصورة بتبوظ لما تكبرها | كورس الموشن جرافيك 6',
      'الفرق بين الراستر والفيكتور وإزاي تجمع ماتريال الموشن',
      'قبل ما تحرك: جمّع ماتريالك صح (Raster و Vector)'],
     'السيشن التانية بتبدأ هنا: إزاي تجمّع الماتريال بتاعك، والفرق بين الراستر اللي بيتبكسل لما تكبّره والفيكتور اللي بيفضل حاد مهما كبّرت، وإمتى تستخدم كل واحد.',
     'إنت بتجيب صورك وأيقوناتك منين؟ اكتب أحسن موقع تعرفه علشان الكل يستفيد.',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #فيكتور'),
 7: ('جهّز صورتك للحركة', 'فوتوشوب للموشن', [PS, AE],
     'one landscape picture (a man, a tree and a sunset sky) splitting into three separate floating glass layers in depth, like an exploded '
     'view, each layer with a glowing edge; the cute cartoon bee pulls the front layer forward',
     ['فوتوشوب للموشن جرافيك: قطّع صورتك طبقات علشان تتحرك | كورس الموشن جرافيك 7',
      'إزاي تجهّز ملف فوتوشوب لـ After Effects؟',
      'فوتوشوب قبل After Effects: الطبقات اللي بتخلي الصورة تتحرك'],
     'إزاي تجهّز صورتك في فوتوشوب علشان تتحرك في After Effects: تقطّع الصورة طبقات، وتكمّل اللي ورا العناصر، وتسمّي وتنظّم الطبقات، وتدخّل الملف للبرنامج صح.',
     'إنت شغال فوتوشوب من زمان ولا لسه بادئ؟ وإيه أكتر أداة بتستخدمها؟',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #فوتوشوب #Photoshop #كورس_مجاني'),
 8: ('غيّر اللون مرة يتغير في الاتنين', 'اليستريتور للموشن', [AI, AE],
     'a cute flat vector sheep drawn on an Illustrator-like art board on the left, a glowing golden arrow to an After Effects-like viewer '
     'on the right showing the same sheep; the sheep turns red in both at the same time; the cute cartoon bee holds a colour swatch',
     ['اليستريتور للموشن جرافيك: جهّز رسمك لـ After Effects | كورس الموشن جرافيك 8',
      'إزاي تنقل ملف اليستريتور لـ After Effects طبقات؟',
      'اليستريتور + After Effects: غيّر اللون مرة واحدة يتغير في الاتنين'],
     'مرحلة اليستريتور: إزاي تجهّز الرسم طبقات، وتنقله لـ After Effects وهو لسه فيكتور، وأي لون تغيّره في اليستريتور يتغير في After Effects على طول.',
     'اليستريتور ولا فوتوشوب: إنت بتجهّز ملفات الموشن بتاعتك بأنهي واحد؟',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #اليستريتور #Illustrator #كورس_مجاني'),
 9: ('ابدأ صح قبل ما تحرك', 'أنواع الكي فريم', [AE],
     'on the left a mood board pinned with small pictures and a row of colour swatches, on the right three glowing balls racing on three '
     'lanes with three keyframe shapes next to them: a diamond (linear), an hourglass (ease) and a square (hold); the cute cartoon bee '
     'rides the middle ball',
     ['المود بورد وأنواع الكي فريم: Linear و Ease و Hold | كورس الموشن جرافيك 9',
      'الفرق بين Linear و Ease و Hold في After Effects',
      'اعمل مود بورد قبل أي فيديو موشن + أنواع الكي فريم'],
     'قبل ما تحرك أي حاجة: المود بورد يعني إيه وإزاي تحدد الألوان وشكل الفيديو، وبعدين أنواع الكي فريم: Linear السرعة الثابتة، و Ease اللي بيبدأ هادي ويقف هادي، و Hold اللي بيقفز.',
     'بتعمل مود بورد قبل ما تبدأ ولا بتدخل على البرنامج على طول؟',
     '#موشن_جرافيك #افتر_افكتس #AfterEffects #MotionGraphics #كورس_مجاني #MoodBoard'),
 10: None,   # done: output/thumb_sample_video10_v7_left1.jpg (the template)
 11: ('العربي بيطلع مقلوب؟', 'الكتابة بالعربي', [AE],
      'a big glowing 3D Arabic word «موشن» standing correctly connected from right to left, a blinking text cursor beside it, and around it '
      'a fan of small glowing effect preset tiles (glow, blur, colour, light) flying out of a library panel; the cute cartoon bee drags '
      'one effect tile onto the word',
      ['الكتابة بالعربي في After Effects من غير ما تتقلب + Effects & Presets | كورس الموشن جرافيك 11',
       'العربي بيطلع مقلوب في After Effects؟ الحل هنا',
       'أنواع الطبقات والكتابة بالعربي و Effects & Presets'],
      'أنواع الطبقات في After Effects، وإزاي تكتب بالعربي صح والحروف متتقطعش ومتتقلبش، وبعدها مكتبة Effects & Presets: تسحب التأثير على الطبقة وخلاص.',
      'العربي اتقلب معاك قبل كده في After Effects؟ قولي حصل في أنهي نسخة.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #الكتابة_بالعربي #كورس_مجاني #MotionGraphics'),
 12: ('الكلام يمشي على أي مسار', 'الكتابة على مسار', [AE],
      'a line of glowing golden letters flowing along a curved neon path drawn with the pen tool, and next to it the same letters appearing '
      'one by one like an old typewriter with a blinking cursor; the cute cartoon bee pulls the first letter along the path',
      ['الكتابة على مسار و Typewriter في After Effects | كورس الموشن جرافيك 12',
       'خلي الكلام يمشي على مسار + تأثير الآلة الكاتبة',
       'Source Text والـ Typewriter والـ Range Selector ببساطة'],
      'الكتابة اللي بتمشي على مسار انت بترسمه، والـ Source Text اللي بيغيّر الكلام مع الوقت، والـ Guides، وتأثير الآلة الكاتبة Typewriter بالـ Range Selector.',
      'جرب تكتب اسمك على مسار دايرة وابعتلي النتيجة.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #Typography #كورس_مجاني #MotionGraphics'),
 13: ('كل حرف يتحرك لوحده', 'Text Animators', [AE],
      'the glowing letters of the word «MOTION» each jumping, rotating and scaling separately in a wave, each letter a different moment of '
      'the animation with small golden motion arcs; the cute cartoon bee juggles one letter',
      ['Text Animators في After Effects: حرّك كل حرف لوحده | كورس الموشن جرافيك 13',
       'الكلمة تبان حية: Text Animators من الصفر',
       'إزاي تحرك كل حرف لوحده في After Effects؟'],
      'مراجعة شغل الطلبة، وبعدها الـ Text Animator: إزاي تحرّك كل حرف لوحده (مكان، لفة، حجم، شفافية) فالكلمة تبان حية.',
      'إيه أكتر Text Animation شفته في إعلان أو فيلم وعايز تعرف اتعمل إزاي؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #KineticTypography #كورس_مجاني #TextAnimation'),
 14: ('حرّك الأب والابن يمشي وراه', 'Parenting + Null', [AE],
      'the cute cartoon bee flying, with glowing spiral pick-whip lines linking its two wings and its sting to its body, and a small empty '
      'square null object above it linked to the bee by the same glowing line, like puppet strings',
      ['Parenting والـ Null Object في After Effects | كورس الموشن جرافيك 14',
       'اربط الطبقات ببعض: الأب يتحرك والابن يمشي وراه',
       'يعني إيه Null Object؟ وإمتى تستخدم Parent؟'],
      'الـ Parent بيربط طبقة بطبقة: الأب يتحرك والابن يمشي وراه. وإزاي الـ Null Object يبقى مقبض واحد بيحرك حاجات كتير مرة واحدة، على مثال النحلة.',
      'استخدمت Null Object قبل كده؟ في إيه؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #Parenting #كورس_مجاني #MotionGraphics'),
 15: ('ارسم جوه After Effects', 'Shape Layers', [AE],
      'a glowing pen tool drawing a smooth bezier shape with anchor points and handles, and next to it a circle morphing step by step '
      'into a star (three in-between stages shown); the cute cartoon bee holds the pen tool',
      ['Shape Layers في After Effects: الـ Pen Tool والمورف | كورس الموشن جرافيك 15',
       'ارسم أشكال فيكتور جوه After Effects وحوّل شكل لشكل',
       'الشيب لير من الصفر: Pen Tool و Auto Trace و Morph'],
      'الشيب ليرز: أشكال فيكتور بترسمها بالقلم جوه After Effects، والـ Solid، والـ Auto Trace، والمورف: شكل بيتحول لشكل تاني بنعومة.',
      'إيه الشكل اللي عايز تعمله مورف؟ اكتبه وأنا أقولك تبدأ إزاي.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #ShapeLayers #كورس_مجاني #Morph'),
 16: ('نقش كامل من شكل واحد', 'الـ Repeater', [AE],
      'one golden petal repeated around a centre into a big glowing mandala flower pattern with a gradient fill and a bright outline, '
      'the copies fanning out in a circle; the cute cartoon bee sits in the middle of the pattern',
      ['الـ Repeater والـ Shape Layers المتقدم + تفكيك شغل حقيقي | كورس الموشن جرافيك 16',
       'نقش كامل من شكل واحد بالـ Repeater في After Effects',
       'Fill و Stroke و Gradient و Repeater: وبعدين أفكك شغلي الحقيقي'],
      'الشيب ليرز متقدم: الـ Groups، والحشو والحدود والتدرج وترتيبهم، والـ Repeater اللي بيطلّع نقش كامل من شكل واحد، والـ Path Operations، وبعدها بفتح شغل حقيقي ليا وأوريك اتعمل إزاي.',
      'عايزني أفكك أنهي نوع شغل في فيديو جاي؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #ShapeLayers #كورس_مجاني #MotionDesign'),
 17: ('اظهر اللي انت عايزه بس', 'Track Mattes + Masks', [AE],
      'big bold letters with a colourful moving landscape visible only inside the letters (a track matte), and next to it a round mask '
      'cutting a glowing circle out of a picture with a dotted mask path; the cute cartoon bee peeks through the circle',
      ['Track Mattes و Masks في After Effects | كورس الموشن جرافيك 17',
       'اظهر جزء من الفيديو بس: الماسك والـ Track Matte',
       'فيديو جوه الكلام: Track Matte و Masks ببساطة'],
      'الـ Track Matte: طبقة بتحدد فين اللي تحتها يبان (زي فيديو جوه الكلام)، والماسك: تقص جزء من الطبقة وتحرّك القص كمان.',
      'جرب تحط فيديو جوه اسمك بالـ Track Matte وقولي طلع معاك ولا لأ.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #TrackMatte #كورس_مجاني #Masks'),
 18: ('اتعمل إزاي؟ من 2013', 'تفكيك هاري بوتر', [AE],
      'an exploded view of a magical video shot: a green-screen layer, a mask layer and a layer of glowing spell sparks from a magic wand '
      'floating apart in depth inside the panel; the cute cartoon bee holds a tiny magic wand with sparks (no logos, no real actors)',
      ['تفكيك فيديو هاري بوتر اللي عملته سنة 2013 | كورس الموشن جرافيك 18',
       'إزاي عملت تعويذة هاري بوتر في After Effects؟ تفكيك خطوة بخطوة',
       'كروما وماسكات وتركيب: تفكيك شغل حقيقي من 2013'],
      'بفتح فيديو عملته سنة 2013 وأفككه قدامك: الكروما والماسكات والتركيب، وإزاي كل حاجة فيه اتعملت بالأدوات اللي اتعلمناها.',
      'إيه المشهد اللي نفسك تعمله في After Effects؟ اكتبه وممكن يبقى فيديو جاي.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #VFX #كورس_مجاني #هاري_بوتر'),
 19: ('الحركة على الصوت', 'Time Remapping', [AE],
      'a big glowing audio waveform with tall peaks, the cute cartoon bee bouncing on the peaks, and a glowing stopwatch with a speed '
      'curve beside it, part of the curve slow and part fast',
      ['الصوت والـ Time Remapping في After Effects | كورس الموشن جرافيك 19',
       'خلي الحركة على الصوت + بطّأ وسرّع الفيديو',
       'Time Remapping ببساطة: تتحكم في الوقت جوه After Effects'],
      'الصوت جوه After Effects: تشوف الموجة وتظبط الحركة عليها، وبعدها السرعة والـ Time Remapping: تبطّأ وتسرّع وتوقف الفيديو.',
      'بتظبط الحركة على المزيكا بودنك ولا بتبص على الموجة؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #TimeRemapping #كورس_مجاني #MotionGraphics'),
 20: ('حرّك شخصية زي الكرتون', 'تحريك الشخصيات', [AE],
      'a friendly flat cartoon character with long bendy rubber-hose arms and legs, yellow puppet pins on its joints and thin glowing rig '
      'lines between them, mid-walk; the cute cartoon bee pulls one of the pins',
      ['تحريك الشخصيات في After Effects: Puppet و DUIK و RubberHose | كورس الموشن جرافيك 20',
       'حرّك شخصية كرتون في After Effects من غير برامج تانية',
       'Character Animation للمبتدئين: Puppet Tool والريج والبلاجنز'],
      'تحريك الشخصيات: الـ Puppet Tool، والريج يعني إيه، وبلاجنز زي DUIK و RubberHose، وإزاي تجيب ريفرنس للحركة، والـ AI بيساعدك فين.',
      'عايز تحرك شخصية من رسمك؟ ابعت لينك الرسمة وقولي عايزها تعمل إيه.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #CharacterAnimation #كورس_مجاني #DUIK'),
 21: ('شيل الخلفية الخضرا', 'كروما + روتو', [AE],
      'a split panel: on the left the cute cartoon bee in front of a bright green screen, on the right the same bee cut out cleanly and '
      'placed over a glowing city at night, a dotted roto outline around it and a glowing paint brush stroke drawn on the frame',
      ['الكروما والروتو والرسم على الفيديو في After Effects | كورس الموشن جرافيك 21',
       'شيل الخلفية الخضرا بالـ Keylight + Roto Brush',
       'افصل أي حاجة من الفيديو: Keylight و Roto Brush و Paint'],
      'الكروما بالـ Keylight: تشيل الخلفية الخضرا، والـ Roto Brush و Mocha: تفصل الحاجة من غير شاشة خضرا، والرسم على الفيديو فريم بفريم بالـ Paint.',
      'عندك جرين سكرين في البيت؟ ولو مفيش، بتعمل إيه؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #كروما #GreenScreen #كورس_مجاني'),
 22: ('عمق حقيقي جوه After Effects', 'الـ 3D', [AE],
      'a waving Egyptian flag (red, white and black stripes with the golden eagle) as a 3D layer in perspective, a glowing virtual camera '
      'icon and a spotlight cone lighting it, 3D axis arrows (red, green, blue) on it; the cute cartoon bee operates the camera',
      ['الـ 3D في After Effects: كاميرا وإضاءة + Media Encoder | كورس الموشن جرافيك 22',
       'اعمل عمق حقيقي في After Effects: طبقات 3D وكاميرا ونور',
       '3D جوه After Effects من غير برامج 3D'],
      'تحوّل الطبقات 3D وتحط كاميرا ونور فالصورة يبقى ليها عمق، وبرامج وبلاجنز الـ 3D لو عايز أكتر، والـ Precompose، والرندر بالـ Media Encoder.',
      'إنت عايز تتعلم Blender ولا Cinema 4D ولا كفاية 3D جوه After Effects؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #3D #كورس_مجاني #MediaEncoder'),
 23: ('البق بيتحرك لوحده على الصوت', 'Lip Sync', [AE],
      'a friendly flat cartoon character face with a row of mouth shapes (closed, open, wide, round) next to it, a glowing audio waveform '
      'feeding into the mouth, and a small glowing code bracket icon { } (no readable code); the cute cartoon bee holds a microphone',
      ['Lip Sync بالـ Expressions في After Effects | كورس الموشن جرافيك 23',
       'خلي بق الشخصية يتحرك لوحده على الصوت',
       'Lip Sync أوتوماتيك بسطر Expression واحد'],
      'الـ Lip Sync: إزاي بق الشخصية يتحرك لوحده على الصوت بسطر Expression، من غير ما تعمل كي فريم لكل حرف.',
      'عايز Expressions تانية تسهّل شغلك؟ اكتب الحاجة اللي بتتعبك وأنا أقولك لو ليها Expression.',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #LipSync #Expressions #كورس_مجاني'),
 24: ('اللمسة اللي بتفرق', 'التشطيب', [AE, PS],
      'two glowing picture layers blending together with a colourful light-leak blend, a shiny title card with a soft drop shadow, glow and '
      'outline, and a small glowing plugin box opening with sparkles; the cute cartoon bee polishes the title card with a cloth',
      ['التشطيب في After Effects: Blending Modes و Layer Styles والبلاجنز | كورس الموشن جرافيك 24',
       'اللمسة الأخيرة: Blending Modes و Layer Styles',
       'خطوات صناعة فيديو موشن من الفكرة للتسليم + البلاجنز'],
      'التشطيب: الـ Blending Modes وطريقة دمج الصورة اللي فوق مع اللي تحت، والـ Layer Styles زي فوتوشوب بالظبط، وخطوات صناعة فيديو موشن من الفكرة للتسليم، وشغل الطلبة، والبلاجنز اللي بتوفر وقت.',
      'إيه أكتر Blending Mode بتستخدمه؟ Screen ولا Add ولا Overlay؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #BlendingModes #كورس_مجاني #MotionGraphics'),
 25: ('امسح أي حاجة من الفيديو', 'Tracking + Stabilizer', [AE],
      'a video frame of a street with a glowing tracking crosshair and small tracking points on a moving sign, a golden label sticking to '
      'the sign, and on the other side an object dissolving into sparkles while the background fills in (content-aware fill); the cute '
      'cartoon bee holds a steady camera gimbal',
      ['Content-Aware Fill و Tracking و Stabilizer في After Effects | كورس الموشن جرافيك 25',
       'امسح أي حاجة من الفيديو + لزّق كلام في حاجة بتتحرك',
       'التراكينج وتثبيت الفيديو المهزوز في After Effects'],
      'آخر فيديو في الكورس: Content-Aware Fill تمسح حاجة من الفيديو والبرنامج يملا مكانها، والتراكينج والـ 3D Camera Tracker تلزّق كلام في حاجة بتتحرك، والـ Stabilizer يثبّت الفيديو المهزوز.',
      'خلصت الكورس؟ اكتبلي أكتر فيديو استفدت منه، وعايز كورس إيه بعد كده؟',
      '#موشن_جرافيك #افتر_افكتس #AfterEffects #Tracking #كورس_مجاني #MotionGraphics'),
}


def mmss(s):
    s = int(round(s)); return '%d:%02d' % (s // 60, s % 60) if s < 3600 else '%d:%02d:%02d' % (s // 3600, s % 3600 // 60, s % 60)


def chapters(v):
    s0 = STARTS[v]; return [(mmss(t - s0), lab) for vv, t, lab in TOPICS if vv == v]


def length(v):
    e = STARTS[v + 1] if v < 25 else END; return e - STARTS[v]
