"""Review B29 (Aly 2026-12-06): hand-edited SCRIPTS of the best shorts — each short self-contained, no filler, the example to its
final result. PIECES2[pid] = [(a, b), ...] MP3 seconds; overrides mc_plan.PIECES (make_mc still keeps whole sentences inside a range,
drops filler-only lines and cuts in the quiet valley). S(first words, last words, near) = cut INSIDE long transcript sentences at word
level (transcript words, the spelling as Whisper wrote it). TITLE2 = new band titles. NOTES = what was cut / added and why."""
import re
from pick_windows import W

_n = lambda s: re.sub(r'[.,،?؟!:]', '', s).strip()
_WN = [(_n(w), a, b) for w, a, b in W]


def S(first, last, near, span=200):
    """(start of `first`, end of `last`) — the first match of `first` within ±30 s of `near`, `last` after it within `span` s."""
    f, l = _n(first).split(), _n(last).split()
    for i, (w, a, b) in enumerate(_WN):
        if abs(a - near) > 30 or [x[0] for x in _WN[i:i + len(f)]] != f: continue
        for j in range(i, len(_WN)):
            if _WN[j][1] - a > span: break
            if [x[0] for x in _WN[j - len(l) + 1:j + 1]] == l: return (round(a, 2), round(_WN[j][2], 2))
    raise ValueError(f'not found: {first} .. {last} @ {near}')


PIECES2, TITLE2, NOTES, PILLS2, LIST2 = {}, {}, {}, {}, {}
R = lambda a, b: (a, b, 'raw')   # keep whole: a result playing in silence, a quiet click path

# 07 — interface: missing panel -> Window menu -> move / float panels -> SAVE your own workspace (+ reset)
PIECES2['07'] = [(2705.2, 2783.7), (2787.7, 2807.7), (2914.7, 2972.0)]
NOTES['07'] = 'cut the Color-workspace detour (2809-2888); added the result: saving his own workspace «Test علي» + reset'

# 08 — import: drag & drop / right-click Import -> preview (double click) -> into the timeline -> why it looks small (resolution)
PIECES2['08'] = [(3667.9, 3749.4), (3750.5, 3782.5), (3816.2, 3825.3)]
TITLE2['08'] = 'دخّل أي فيديو للبرنامج'
NOTES['08'] = 'added the result (footage panel, into the timeline) + the answer to «ليه هو صغير؟» (640x360, resolution)'

# 09 — timeline + layers: layer columns -> TRIM (drag the edges) -> result -> slide the layer -> eye / speaker toggles
PIECES2['09'] = [(4065.0, 4094.9), S('دلوقتي هنخش على تريم', 'هادوس عليهم وشد', 4110), (4141.4, 4155.0),
                 S('تمام قدر احركه', 'مش هيبدأ من الاول الدخان', 4158), S('عندي Layers', 'Audio بس', 4620)]
NOTES['09'] = 'cut the «عرفنا وعرفنا» recap; added the trim result, sliding the layer, and the eye / speaker switches'

# 10 — anchor point: why it shrank from the middle -> the point = centre of rotation/scale -> move it (Pan Behind) -> rotate around it
#      -> Ctrl + double-click puts it back in the middle
PIECES2['10'] = [(4313.2, 4319.1), (4321.3, 4339.6), (4443.3, 4489.9), (4491.4, 4507.7), (4509.9, 4516.2),
                 S('عايز اجابها في النص', 'جابها اللي في النص بالزبط', 4548)]
NOTES['10'] = 'added the start (what the anchor point is) and the Ctrl+double-click tip; cut «بقول تفاصيل اكتر وانا في البيت»'

# 11 — keyframe: animation = values between two keyframes -> the bee: stopwatch at 0 s -> move at 1 s (auto keyframe) -> 2 s at the flower -> play
PIECES2['11'] = [S('فالانيميشن بيجي نتاج', 'والاندينج كيفريم', 5151), (5221.1, 5229.6), (5241.3, 5254.6),
                 S('هادوس على علامة الستوب', 'فهو ده الكيفريم', 5256), S('طيب انا ده عايز احركها', 'هو الوحده عمل لي كيفريم', 5300),
                 S('هاجي مقل الثانية اتنين', 'هاجي مقل الثانية اتنين', 5345), R(5348.1, 5359.8)]
NOTES['11'] = 'starts on the definition (not mid-sentence), cut the Manial/Dokki aside; ends on the bee reaching the flower'

# 13 — B2: ONE recording: path keyframes -> the bee faces one way -> Layer > Transform > Auto-Orient > Along Path -> fix rotation -> it turns right
PIECES2['13'] = [(6532.8, 6535.2), (6543.5, 6546.4), (6553.1, 6577.0), (6579.8, 6637.5), (6642.5, 6652.0), R(6655.6, 6669.0)]
NOTES['13'] = 'B2: whole example from the FIRST recording only (no jump to the ep 5 recording), ends on the bee turning along the path'

# 14 — render: comp -> Add to Render Queue -> destination -> QuickTime -> Render -> why so long = WORK AREA -> drag it to 6 s -> render again
PIECES2['14'] = [S('لما احنا كده خلصنا', 'هنعمل الكلام ده ازاي', 7322), (7330.2, 7407.7), S('في الاوتبوت موديول', 'وادوس كويك تايم', 7420),
                 (7458.2, 7461.0), (7464.5, 7468.9), S('ليه كل ده? عشان الورك اريا', 'هي مسافة العمل', 7520), (7557.5, 7566.1),
                 (7568.0, 7573.3), (7592.1, 7604.3)]
NOTES['14'] = 'cut the H.264 ramble; added the work-area problem + its fix and the final 6 s render playing'

# 15 — raster vs vector: zoom = squares vs shapes -> gradients need pixels -> Photoshop = raster, Illustrator = vector -> icons / logos never pixelate
PIECES2['15'] = [S('لو انتوا بصيتوا', 'هتفضل لونها اسود', 9300), S('الديجيتال بينتنج الرسم الديجيتال', 'لحد مخش على اللون اللي بعده', 9370),
                 S('الفيكتور ما ينفعش', 'مفيش اصلا بيكسلز', 9390), S('الفرق بينهم ان الفوتشوب برنامج', 'والاستريتور برنامج أساسه فيكتور', 9436),
                 S('ببساطة هو بيعمل أي حاجة', 'بالبيكسلات', 9545), S('الاليستريتور بيعمل ايه', 'مش هتبكسل', 9600), (9638.2, 9657.1)]
NOTES['15'] = 'starts on the V/S zoom (old start was mid-sentence «عالبليليست»), the difference first, then what each program is for'

# 16 (+17 merged, B18/B19) — cut the tree in Photoshop (Object Selection -> Select Inverse -> Delete; Smart Object -> Rasterize) -> the tree alone
#      -> into After Effects as a Composition: every layer separate -> the layer-size problem -> Retain Layer Sizes -> each layer its real size
PIECES2['16'] = [S('عندنا مثلا صورة الشجرة', 'عايز تقصها', 11041), S('هتلاقي هنا ايه حاجة اسمها', 'هدون دايس عليها', 11050),
                 (11068.3, 11099.6), S('لو هو انت عملت كده وقال لك', 'rasterize layer', 11105), (11121.6, 11125.9),
                 S('كده بقى تدار تحرك الشجرة', 'تقدر تحطها في اي حتة', 11145), (11893.6, 11903.7),
                 S('عمل لي كومبيزيجن اسمه سين وان', '4 layers', 11910), (11948.5, 11953.8),
                 S('بصوا حجمها كله بيبقى', 'retain layer size', 11971), S('دلوقتي عندنا كل layer بحجمها', 'وحرق زي ما انا عايز', 12020)]
TITLE2['16'] = 'من صورة واحدة لطبقات بتتحرك'
NOTES['16'] = 'B18/B19: 16 + 17 merged; cut «مش موضوعنا Smart Object» + the moustache aside; ends on every layer at its real size, ready to animate'

# 18 — Illustrator layers: a circle + a rectangle on Layer 1 still move alone -> sub-layers -> vectors from Freepik -> download -> every
#      detail its own sub-layer -> hide the background, move the tail alone
PIECES2['18'] = [S('تعالوا بقا نجرب شكل نعمل دايرة', 'وحركتها', 12500), (12535.2, 12545.6), (12547.8, 12582.6),
                 S('طب تنجمع صور الفيكتور منين', 'للسكول', 12605), (12660.2, 12672.3), S('بصوا هو الموضوع ايه', 'دي العين وهكزا', 12711),
                 S('فالموضوع كل ايدي احنا هنخفي', 'ونحرك ديل وحدها', 12755)]
TITLE2['18'] = 'كل حتة في الفيكتور تتحرك لوحدها'   # C6: the video has no Artboards, it is sub-layers
NOTES['18'] = 'cut «مش عايزكوا تعرفوا اكتر» + the garbled EPS lines; added Freepik + a downloaded vector split into its sub-layers'

# 19 — B20 (not a copy of 15): in After Effects a raster pixelates -> the vector sheep pixelates too! -> the Continuously Rasterize star -> sharp
#      at any zoom -> use it only on what you scale (it costs speed)
PIECES2['19'] = [S('لو انا جيت هنا ومسكت الراجل', 'بصوا باكسل ازاي', 13315), (13327.3, 13364.4), (13367.3, 13412.6),
                 S('طيب هل بقى انه معاني', 'يعني ما تباكسلش', 13430)]
NOTES['19'] = 'B20: no raster-vs-vector theory (that is 15); only the After Effects star switch, its result and when to use it'

# 20 — mood board: the bee + flower picture that does not match -> why -> what a mood board is (mood, colours, shapes) -> fix: matching bee + flower
PIECES2['20'] = [S('المود بورد ايه', 'هوريكو ثانية', 13545), (13565.9, 13575.2), S('رأيي ان هما', 'بقت وردة جد ونحلة جد', 13580),
                 S('فكده انا زبطت الماتيريالز', 'فدي نقطة مهمة جدا', 13706)]
NOTES['20'] = 'cut the break / next-topic talk at the end; ends on the matching pair (the fixed picture)'

# 21 — three balls, same 2 keyframes, different motion -> keyframe TYPES: Linear (same speed), Easy Ease (speeds up / brakes), Hold (jumps)
#      -> apply: right click > Keyframe Assistant > Easy Ease -> Toggle Hold Keyframe
PIECES2['21'] = [(13852.6, 13864.7), (13889.1, 13900.2), S('الكيف ريم ده اسمه linear', 'من أول لحظة لآخر اللحظة', 13910),
                 S('الكرة التانية بدأت لسه', 'وفي نفس السانية وقفوا الاتنين', 13990), S('طب لو بصينا على الكرة التالتة', 'فجأة اتحركت ووصلت', 14010),
                 S('التالتة دي اسمها إيه هولد', 'واظهر لي هناك', 14035), (14056.6, 14090.1), S('بقى مختلف مختلف', 'toggle hold option', 14092),
                 R(14124.1, 14131.0)]
PILLS2['21'] = [(13910, 'Linear'), (13983, 'Easy Ease'), (14034, 'Hold'), (14078, 'Keyframe Assistant › Easy Ease'), (14105, 'Toggle Hold Keyframe')]
NOTES['21'] = 'starts on the three balls (the question), each type explained then applied; cut the Bezier/auto list'

# 22 — B3/B4: speed graph: Linear = flat line, Hold = 0, Easy Ease = a hill -> drag the handles -> slow then fast -> the REVERSE applied
PIECES2['22'] = [(14924.2, 14944.6), (14984.2, 14996.4), (15010.7, 15028.1), (15031.9, 15092.6),
                 S('تعالوا بقى نعمل العكس', 'ايز ايز اصلا', 15099)]
NOTES['22'] = 'B4: ends on the last graph APPLIED (starts fast, brakes) with the ball playing; B3 = zoom never on the webcam (make_mc)'

# 23 — value graph: X and Y lines -> read the numbers on the ball -> Easy Ease on X -> drag -> Y too -> the ball falls and rises softly
PIECES2['23'] = [S('الـ X هنخليه بالأحمر', 'تحركت على الزمن قدقيه', 15400), (15497.1, 15546.5), (15555.6, 15591.3), R(15593.8, 15604.3)]
NOTES['23'] = 'added the hand-drawn X/Y explanation first; ends on the result playing'

# 24 — motion blur: the ball moves with no feeling of speed -> the Motion Blur switch (layer + comp) -> faster -> real blur
PIECES2['24'] = [(15705.3, 15713.1), S('احساس بالسرعة', 'طب ازاي اعمل الحوار ده', 15716), S('فيه هنا حاجة اسمها', 'موشن بلور', 15730),
                 (15741.5, 15764.0), R(15767.1, 15776.9)]
PILLS2['24'] = [(15742, 'Motion Blur')]
NOTES['24'] = 'starts on the problem (no feeling of speed), ends on the blurred fast move'

# 25 — Arabic text: After Effects writes Arabic letters apart (default) -> Edit › Preferences › Type › South Asian and Middle Eastern -> OK
#      -> new text layer = correct Arabic (the menu clicks are quiet -> kept whole)
PIECES2['25'] = [R(17294.8, 17339.5), (17340.7, 17349.4)]
PILLS2['25'] = [(17311, 'Edit › Preferences › Type'), (17326.5, 'South Asian and Middle Eastern')]
TITLE2['25'] = 'افتر افكتس مش بيكتب عربي؟'
NOTES['25'] = 'the menu path was spoken (Whisper had lost it): kept the quiet clicks whole + the path as labels; cut the fill/stroke part'

# 27 — text on a path: the question -> Pen tool on the text layer -> a mask = the path (not rendered) -> Text › Path Options › Mask 1
#      -> First Margin -> keyframes (faster / slower) -> the word runs along the curve
PIECES2['27'] = [(17972.0, 17998.1), S('واعمل كده وادوس انتر', 'عملنا حاجة اسمها ماسك', 17999),
                 S('المهم ان احنا لما ندوس على layer', 'فهديجي عند تيكست', 18020), (18033.8, 18063.5),
                 S('فطبعا بنقدر تغيرها', 'ابطأ', 18135), R(18157.0, 18166.0)]
PILLS2['27'] = [(17985, 'Pen Tool'), (18037.5, 'Path Options › Mask 1'), (18055, 'First Margin')]
NOTES['27'] = 'cut «فكك من ماسك يعني ايه» + the font trouble; ends on the animated text running on the path'

# 28 — B21 (hook kept = his question, v1): change «علي معتز» into «شرش» mid-video: opacity way = not practical -> Source Text (hold
#      keyframes) -> a new word per keyframe -> many words / fonts in a row
PIECES2['28'] = [(18260.6, 18280.0), S('ده مش عملي', 'الالايمنت صعب ده مش صح', 18300), S('فالتكست ايه صفاته ازاي', 'هولد اوبشن', 18364),
                 (18382.7, 18402.9), (18403.8, 18415.0), S('فيا بشا علي', 'ورا بعده', 18418)]
PILLS2['28'] = [(18364, 'Source Text')]
NOTES['28'] = 'B21: the same hook as v1; body = the opacity way (why not), then Source Text to the result; cut the rulers/guides talk'

# 29 — Typewriter: Effects › Typewriter (drag & drop) -> it types the name -> faster = move the keyframes -> wait, then delete (copy the
#      keyframe) -> change «معتز» to «شرش» with Source Text WHILE it is hidden -> types the new name
PIECES2['29'] = [S('هننجي افكتس طايب رايتر', 'بالكتب', 18805), S('طايب رايتر افكت بيكتب الكلام', 'وكتب اسمي على طول', 18826),
                 S('لو جيت هنا مثلا والعبت', 'دي الانيميشن نزل', 18880), (18925.2, 18947.5), (18948.0, 18951.3),
                 S('لعب في ايه بقى السورس كنترول', 'فهقوم غيرها للشرش', 18957), S('فبدل ما تتغير من معتاز', 'وحطه هنا بالزبط', 19015),
                 R(19059.9, 19077.0)]
PILLS2['29'] = [(18801, 'Effects › Typewriter'), (18960, 'Source Text')]
TITLE2['29'] = 'اسمك يتكتب ويتمسح ويتغير'
NOTES['29'] = 'starts on applying the preset; cut «مش مهم رينج سيلكتور» + the wrong keyframe fix; ends on معتز -> شرش typed'

# 31 — wave of colour over the letters: Animate › Fill Color -> Offset -100 -> 0 colours letter by letter (not wanted) -> Start / End / Offset
#      -> a 3-letter window -> Smooth 100 % -> Offset keyframes -> the colour runs across the word
PIECES2['31'] = [(19906.5, 19916.0), (19926.2, 19942.9), (19958.1, 19974.5), (19985.7, 20005.2), (20006.0, 20013.3),
                 S('طيب بقى نشوف لو انا زودت ال start', 'لو قللت ال end', 20026), (20042.3, 20060.0), (20144.4, 20155.4), (20164.9, 20169.7),
                 (20184.5, 20191.6), (20209.1, 20221.6), (20226.4, 20235.2), (20237.6, 20255.1), R(20257.0, 20269.0)]
PILLS2['31'] = [(19930, 'Animate › Fill Color'), (19962, 'Range Selector › Offset'), (20026, 'Start / End'), (20165, 'Advanced › Smoothness')]
NOTES['31'] = 'added the setup (fill colour animator) so the short stands alone; ends on the colour wave playing'

# 32 — B22 (hook kept = v1): Parent: the pick whip -> the bee follows «French» -> a Null Object = an empty layer -> parent everything to it
#      -> move / scale / rotate the null = all move together, each one still animates alone
PIECES2['32'] = [S('البرنت عايز تخلي layer تدبع', 'ابنها وابوها في نفس الوقت', 20891), (20910.3, 20930.7),
                 S('فدلوقتي برضو نفس الموضوع', 'ولا حاجة مفيش', 20933), S('من اكتر الحاجات المهمة', 'نل اوبجيكت بتدوش عليها', 20965),
                 S('طب ده ممكن استخدمه في ايه', 'في نفس الوقت', 21018), (21024.7, 21048.0),
                 S('البرنت بتاعها نل object', 'كله بيصغر مع بعضه', 21050), R(21141.1, 21152.0)]
PILLS2['32'] = [(20912, 'Parent Pick Whip'), (20945, 'Null Object')]
NOTES['32'] = 'B22: v1 hook kept; added the parent basics + what a null is; ends on the whole group turning with the null'

# 33 — shape layer = drawing ORDERS, not a picture: open it (Contents › Rectangle) -> build one by hand: New › Shape Layer -> Add › Rectangle
#      -> Add › Fill / Stroke -> Roundness -> Polystar (points) -> any geometric shape
PIECES2['33'] = [S('خلينا نمسك مسلا دا ونفتحه', 'مش صورة متصورة', 22182), S('ده معنا ان احنا نقدر نبنيها يدويا', 'بس هو فوضي', 22222),
                 S('هتلاقي فيه علامة اد', 'الاشكال الاساسية بتاعتنا', 22250), S('طب لما دست اد', 'الراودنس', 22278),
                 S('خلينا نحط بولي ستار', 'نقدر نزود عدادها', 22320), S('تعمل مسلس مسلا بوليجون', 'بتترسم هنا', 22383)]
PILLS2['33'] = [(22190, 'Contents › Rectangle'), (22225, 'Layer › New › Shape Layer'), (22270, 'Add'), (22290, 'Fill + Stroke'), (22323, 'Polystar')]
TITLE2['33'] = 'الـ Shape أوامر مش صورة'
NOTES['33'] = 'the old pieces were the garbled «موسيقى» lines; new script = building a shape layer by hand to the finished shapes'

# 34 — Morph: what morphing is -> works only on FREE shapes -> square + circle -> Convert To Bezier Path -> copy the square path -> keyframe
#      -> copy the circle path -> paste at a later time -> the square turns into the circle
PIECES2['34'] = [S('يعني تحول شكل لشكل آخر', 'نعمل ده ازاي', 22541), S('فأنا أريد دائرة تتحول', 'مش شكل حر', 22643),
                 S('هنمسك الشكل الحر بتاعنا اللي هو المورف', 'convert to be z path', 22700), S('فاول ما هدوس عليه', 'للشكل الحر اللي هنا', 22729),
                 S('فبعدها هقوم عامل keyframe', 'واخدها ctrl c واجي هنا', 22760), S('وهدوس كنترول في', 'باس جديد', 22781),
                 S('فأنا هقوم عمل delete', 'هتلاقي إن هو بقى دائرة', 22815), S('هتيجي هنا تمشي', 'اربعة فيرتكس باردو', 22827)]
PILLS2['34'] = [(22541, 'Morph'), (22720, 'Convert To Bezier Path'), (22745, 'Ctrl+C / Ctrl+V Path')]
NOTES['34'] = 'old piece = theory only; new = the whole square -> circle example to the morph playing'

# 35 — order of Fill / Stroke inside a shape layer: what is under applies to everything above -> move the fill up = only the boy -> two strokes
#      -> put the fill INSIDE the square group = only the square
PIECES2['35'] = [S('اللي حصل كلادي اللون والستروك', 'بقى عبارة عن استروك بس', 23462), (23485.4, 23527.9), (23620.0, 23653.5),
                 S('طب ماذا لو أنا عايز أعمل الاستروك', 'عند اللغدر بس', 23665)]
NOTES['35'] = 'cut the stroke-making struggle (23528-23620); the rule, then the explained result, then the group fix'

# 36 — B9 hook = his «180 درجة» Mercadia event video (shown on screen, ep 16) -> B7/B8 body: Repeater on a star -> copies + offset ->
#      repeater of the repeater = a grid -> twist all at once (one shape layer)
PIECES2['36'] = [S('خلينا نبدأ بالريبيتر', 'هتعمل ايه', 24135), (24144.5, 24147.6), (24154.9, 24167.5), (24168.2, 24206.9), (24210.2, 24221.6),
                 (24222.7, 24243.4), (24247.0, 24267.2), S('فدلوقتي انت عملت الجرد', 'عندك نجوم كتير', 24300),
                 S('احنا كده عملنا ريبيتر', 'هيلعب فيهم كلهم', 24320)]
PILLS2['36'] = [(24140, 'Add › Repeater'), (24175, 'Copies'), (24212, 'Transform › Position'), (24255, 'Repeater × Repeater = Grid'), (24322, 'Twist')]
NOTES['36'] = ('B8 no second explainer; B9 hook = «180 درجة» / Mercadia video from ep 16; body extended to the grid + twist. B7 square -> '
               'circle: NOT in ep 16 (only in ep 15 = Morph short 34) -> asked Aly')

# 38 — B10: Track Matte: ALPHA = the boy shows only inside the layer above (the rectangle) -> LUMA = he shows only under the WHITE of the layer
#      above -> black / white -> a gradient -> he fades out as if walking into a dark door
PIECES2['38'] = [(25640.0, 25669.9), (25671.0, 25680.0), S('هيظهر ازاي', 'اللير اللي فوقيك', 25681), (25715.2, 25718.7),
                 S('لو جعلنا ده اسود', 'الانير جرادينت', 25748), S('فالمرة دي الولد ظهر', 'في الشاشة نفسها', 25790),
                 S('هتلاقية بقى ده يختفي', 'من غير ما يكون في باب', 25860)]
PILLS2['38'] = [(25648, 'Alpha Matte'), (25716, 'Luma Matte'), (25775, 'Gradient Ramp')]
NOTES['38'] = 'B10: continued into Luma Matte (black / white -> gradient) to the fade-into-a-door result'

# 39 — masks: cut a part of the picture -> move the mask (double click) -> many masks -> Feather -> Expansion -> Invert / Subtract
PIECES2['39'] = [(26275.3, 26279.3), (26280.5, 26305.1), (26312.4, 26337.9), (26341.8, 26348.4), (26351.5, 26387.4), (26388.9, 26412.4)]
PILLS2['39'] = [(26282, 'Mask'), (26343, 'Mask Feather'), (26383, 'Mask Expansion'), (26404, 'Invert / Subtract')]
NOTES['39'] = 'starts on what a mask is; cut the Africa-map search that never finishes'

# 42 — Puppet Pin: pins on the man -> move a pin = the arm / leg moves -> keyframes made automatically -> play -> real uses: the tree, the wing
PIECES2['42'] = [S('واحنا بنعمل موشن جافيك', 'علشان نقدر اه نعمله', 28065), (28088.3, 28135.2), (28161.2, 28167.3), R(28168.7, 28190.0),
                 S('حركة تعبانة خالص بس تقدر', 'زي شجرة أو غيره', 28209), (28237.9, 28253.4), S('بصوا حركة الجناح ازاي', 'ما هي بسيطة', 28300)]
PILLS2['42'] = [(28095, 'Puppet Pin Tool')]
NOTES['42'] = 'cut the «مش تعمل لا اسودة» stumble; ends on the real uses (tree + wing) after his own test move'

# 43 — DUIK: what it does (rig: nulls as handles + bending arms in one click) -> the rigged character: lift the hand, the arm bends -> his own
#      DUIK character (layers named in Photoshop: L / R) -> free plugin to try
PIECES2['43'] = [(28568.6, 28582.1), (28608.6, 28659.3), (28661.8, 28693.9), S('الفكرة ان كان عندي كنت عامل كاراكتر', 'بنفس الاسماء', 28711),
                 (28766.2, 28786.4)]
PILLS2['43'] = [(28570, 'DUIK'), (28630, 'Null = Handle'), (28772, 'L / R names')]
NOTES['43'] = 'starts on what DUIK does (was mid-sentence), adds his own rigged character + the naming rule'

# 44 — motion reference: animators film themselves and draw / animate on top (2D + 3D, fewer frames) -> Adobe Character Animator (talks with you)
#      -> today: AI avatars (his weekly news twin, HeyGen)
PIECES2['44'] = [S('كانوا بيجيبوا فيديو ويحطوا', 'animation character', 29196), (29208.5, 29214.5), (29219.7, 29234.8), (29236.5, 29241.0),
                 S('بصده هو بيصور نفسه', 'يقلل بقى الفريم بتاعه', 29243), S('طريقة على كانت عمل برنامج اسمه ادوبي', 'روشة جدا', 29265),
                 S('دلوقتي انت في عصر الاي', 'عملت له افاتر جواه', 29345), S('هتجد عندي افاترز', 'هتعمل منه الفيديو', 29392)]
NOTES['44'] = 'cut the character search; reference video -> Character Animator -> AI avatar, each with the picture on screen'

# 45 — chroma key: why cut the background -> green screen vs rotoscoping -> Keylight: pick the green = gone -> any colour (pink, blue, ...)
PIECES2['45'] = [(29849.9, 29858.4), (29859.3, 29864.2), (29865.2, 29923.8), (29935.8, 29952.7), (29956.2, 29960.4)]
PILLS2['45'] = [(29870, 'Keylight')]
NOTES['45'] = 'added the colour example (pink / blue gone too) after the green result'

# 46 — B11: ROTOSCOPING first (explainer at the start: the outline drawn on every frame) -> what it is used for: colour fixes frame by frame in
#      his own colouring work (media company) -> draw ON the video with the Brush tool, frame after frame (Ctrl + arrow)
# C10-C12 (review 3): the Brush-tool drawing at the end is OUT; the start = short 57 from its 0:37 (double click -> Roto Brush -> Alt removes
#      -> it follows the next frames -> back in the comp, his text BEHIND him); then «is it only for cutting out?» -> his colour work frame by frame
PIECES2['46'] = [(30141.9, 30162.1), (30168.4, 30192.4), S('خلينا بقى نرجع للكمبزيشن', 'اول سانيتين بس', 30240),
                 S('وانا عايز التيكست دي تظهر', 'بتكلم والتيكست وراي', 30270),
                 S('هل هو بيستخدم فقط عشان', 'تعمل كاله الكوريكشن', 30385), S('الحاجات دي انا عملتها بروتوسكوب', 'فريم فريم', 30416),
                 (30439.0, 30446.4), (30447.4, 30484.8), (30486.3, 30519.0)]
TITLE2['46'] = 'الروتوسكوب: فريم فريم'
PILLS2['46'] = [(30144.5, 'Roto Brush Tool'), (30148, 'Alt = remove'), (30186, 'Next frames'), (30418, 'Rotoscoping')]
SCENE_MP3 = {'46': 30385.5}   # the frame-by-frame explainer opens where the rotoscoping talk starts (not over the Roto Brush work)
NOTES['46'] = 'C10-C12: short 57 from 0:37 first (Roto Brush to the cut-out result), then rotoscoping + his colour work; Brush-tool part cut'

# 57 — B12 NEW: Roto Brush Tool: double click the clip -> Roto Brush (green) -> paint on the hyena = selected -> Alt = remove -> it follows the
#      next frames (fix a bad frame) -> back in the comp: cut out -> his own text BEHIND him (the montage trick)
PIECES2['57'] = [S('الطريقة التانية هي الروتوسكوبينج', 'الطريقة التانية هي الروتوسكوبينج', 30040), (30067.8, 30069.5), (30072.2, 30085.6),
                 S('انا عايز الروت', 'روتو براش طول', 30089), S('فهاجي هلاقيه لونه اخضر', 'سياليه معمولة كده', 30096), (30141.9, 30162.1),
                 (30168.4, 30192.4), S('خلينا بقى نرجع للكمبزيشن', 'اول سانيتين بس', 30240), S('وانا عايز التيكست دي تظهر', 'بتكلم والتيكست وراي', 30270)]
PILLS2['57'] = [(30090, 'Roto Brush Tool'), (30148, 'Alt = remove'), (30186, 'Next frames')]
NOTES['57'] = 'B12: new short; ends on the cut-out him with the text behind him'

# 47 — 3D in After Effects: the camera moves (keyframes) -> camera options: zoom, Depth of Field, focus distance on the flag, aperture ->
#      a focus pull (keyframes) -> a 3D Spot light -> Cast Shadows on -> the flag's shadow shows
PIECES2['47'] = [(31221.6, 31235.6), (31329.95, 31335.4), (31336.0, 31346.0), (31348.7, 31353.1), (31362.8, 31365.6), (31430.8, 31451.6),
                 (31454.2, 31472.4), (31473.8, 31512.7), (31580.7, 31582.1), (31617.5, 31626.9), (31671.7, 31678.4)]
PILLS2['47'] = [(31222, 'Camera'), (31338, 'Depth of Field'), (31342, 'Focus Distance'), (31480, 'New › Light'), (31581, 'Cast Shadows')]
NOTES['47'] = 'starts on the camera move (was mid focus-pull); added DOF settings + cast shadows result; cut the orientation struggle'

# 48 — 3D beyond the camera: the question -> After Effects 2026 has REAL 3D models now -> before: Element 3D (Video Copilot) -> Cinema 4D
#      (Cineware) -> or fake 3D with position / scale only
PIECES2['48'] = [(31679.6, 31689.4), (31690.1, 31707.5), (31709.1, 31739.1), (31739.7, 31755.0), (31769.6, 31808.3), (31811.7, 31860.9)]
PILLS2['48'] = [(31700, 'After Effects 2026 = 3D'), (31745, 'Element 3D'), (31815, 'Cinema 4D')]
NOTES['48'] = 'starts on the question «is this the only 3D?»; the three ways in order'

# 49 — B24 lip sync (one of the most important): 12 mouth pictures, one per frame -> a Null + Slider (a number that does nothing) -> link the
#      mouth's Time Remap to the slider (expression pick whip) -> keyframe the slider = he talks -> the man talks -> ON THE WORDS: Rhubarb
#      Lip Sync -> his toothpaste ad: the mouth moves exactly with the voice
PIECES2['49'] = [(32718.1, 32737.7), (32836.4, 32844.1), (32846.3, 32861.0), (32914.7, 32934.1), (32938.6, 32947.6), (33030.0, 33041.6),
                 (33340.1, 33348.0), (33353.1, 33359.7), R(33364.7, 33368.6), (33465.1, 33469.5), (33470.4, 33480.5), R(33540.1, 33571.2)]
PILLS2['49'] = [(32720, '12 mouth shapes'), (32840, 'Null + Slider Control'), (32916, 'Time Remap ← Slider'), (33477, 'Rhubarb Lip Sync')]
NOTES['49'] = ('B24: whole example: mouths -> slider -> time remap link -> the man talks -> on the exact words (Rhubarb) -> his ad where the '
               'mouth moves with the sound; cut the 2-minute random() expression struggle')

# 52 — the motion-video workflow in 5 steps, his own 2019 process video, and where to learn it (Behance case studies)
PIECES2['52'] = [(34344.5, 34365.4), (34525.8, 34529.0), R(34533.0, 34557.0), (34600.7, 34608.0), (34614.7, 34627.3), (34635.4, 34641.3)]
PILLS2['52'] = [(34350, '1 فكرة'), (34352.5, '2 Mood board'), (34355.9, '3 Storyboard'), (34360.5, '4 Animation'), (34362.8, '5 Premiere + SFX'),
                (34603.6, 'Behance case study'), (34618, 'Ae + Ps + Ai')]
TITLE2['52'] = 'فيديو موشن من الصفر: 5 خطوات'
NOTES['52'] = ('self-contained: the 5 steps said whole, his 2019 process video plays (his voice), then the tip: every Behance project shows '
               'how it was made + which programs; cut the playlist / students / garbled parts')

# 53 — B26: numbered plugin list on the artboard, the one he talks about lit
PIECES2['53'] = [(34684.4, 34692.0), (34698.9, 34707.5), (34715.1, 34725.7), (34742.5, 34746.7), (34770.3, 34773.4),
                 (34804.7, 34808.9), (34823.0, 34834.5), (34834.8, 34840.2),
                 R(34844.55, 34847.92), (34851.2, 34857.6, 'mute'), R(34868.33, 34870.5)]   # C13: + Animation Composer: his line, its presets
#   on screen (the English promo MUTED: Content ID), «بيوفر لك وقت رهيب»
MUTE2 = {'53': [(34851.2, 34857.6)]}
# CAPFIX2: misheard caption words -> the right word ('' = drop): 42 hook «بس دلوقتي السماعة متسنترة ...»
CAPFIX2 = {'58': [('دلتة', 'دلوقتي'), ('متسنطرة', 'متسنترة'), ('تحطوف', '')]}
# LISTEND2: MP3 second where a whole-short list ends, so the screen is big for what follows (C13: the Animation Composer demo)
LISTEND2 = {'53': 34844.55}
LIST2['53'] = [(34701.6, 'DUIK'), (34702.9, 'RubberHose'), (34703.7, "Joysticks 'n Sliders"), (34706.2, 'Newton'),
               (34835.3, 'Element 3D'), (34837.6, 'Animation Composer', 'إفكتات وعناوين وانتقالات جاهزة.. تسحبها وخلاص')]
TITLE2['53'] = '6 بلاجنز لافتر افكتس'
NOTES['53'] = ('B26: list 1-6 from the first second, each lit when he names it, ✓ after; no Red Giant promo audio (Content ID), '
               'no "مش فاكرها" Real Lens Flares part; C13: + Animation Composer (his line, the presets muted, «بيوفر وقت»)')

# 54 — B13: Content-Aware Fill the RIGHT way (mask keyframed on the stone + mask mode Subtract) to the final result
PIECES2['54'] = [(34961.0, 34971.9), (34973.2, 34978.5), (34982.3, 34985.1), (35025.4, 35029.9), (35030.2, 35031.5),
                 (35044.6, 35053.5), (35071.6, 35078.4), (35079.4, 35091.3), R(35091.3, 35092.8)]
PILLS2['54'] = [(34974.5, 'Window › Content-Aware Fill'), (34978, 'Mask'), (35026, 'Keyframe the mask'),
                (35030.7, 'Generate Fill Layer'), (35048, 'Mask: Subtract')]
TITLE2['54'] = 'امسح أي حاجة من الفيديو'
NOTES['54'] = ('B13: what it is -> the panel -> mask on the stone -> mask keyframed to follow it -> Generate Fill -> Subtract (fills from '
               'around) -> layer off = the stone is gone; the first failed try is not shown')

# 55 — B15: 3D Camera Tracker, then the picture stuck on a building, and the result on ANOTHER building at the end
PIECES2['55'] = [(35475.7, 35480.0), (35482.5, 35499.4), (35509.7, 35524.6), (35526.2, 35546.4), (35602.2, 35608.6), (35621.4, 35623.3),
                 (35626.1, 35648.9), (35650.0, 35656.0), (35671.6, 35689.3), (35723.7, 35725.5), (35737.9, 35746.3), R(35746.3, 35748.0)]
PILLS2['55'] = [(35483.7, 'Track Camera'), (35486.6, 'Analyze'), (35511.4, 'Create Camera'), (35531, 'Text → 3D Layer'),
                (35633.7, 'Orientation'), (35740.4, 'Mask')]
TITLE2['55'] = 'تركيب صورة على مبنى متصوّر'
NOTES['55'] = ('B15: camera (3D) tracking: Track Camera -> analyse dots -> Create Camera -> text as 3D layer moves by itself -> a picture '
               'stuck on a building from a phone shot -> a 2nd video, the picture on ANOTHER building + mask so it hides behind it (end)')

# 30 — B5/B6: Text Animator from the empty text to the last result (letters fall in, turn green, then word by word); no 2nd explainer
PIECES2['30'] = [(19404.8, 19418.9), (19439.1, 19451.9), (19471.8, 19484.2), (19557.6, 19566.4), (19595.5, 19602.7), (19603.4, 19612.2),
                 (19650.1, 19656.4), (19659.9, 19669.4), R(19669.4, 19672.1), (19672.1, 19680.3), (19741.2, 19753.5), (19772.2, 19776.2),
                 (19780.9, 19789.3), R(19789.3, 19791.5), (19791.5, 19801.7), (19802.6, 19806.5), (19808.2, 19829.0)]
PILLS2['30'] = [(19447, 'Animate'), (19480, 'Position → Animator 1'), (19598.2, 'Range Selector'), (19604, 'Offset'),
                (19652, 'Offset 100 → 0'), (19747.6, 'Add › Property › Fill Color'), (19816, 'Based On: Words')]
NOTES['30'] = ('B5/B6: one recording only: Animate -> Position animator -> Range Selector Offset keyframes -> letters fall in (played) -> '
               'add Fill Color (green) -> played -> Based On Words -> played (end)')


# 58 — C14 NEW (review 3): STABILIZE: an earbuds ad, the bud must stay in the middle of every shot -> track it (a lost track = fix it by hand,
#      the shaky camera confused it) -> Stabilize moves the whole video -> empty edges -> Warp Stabilizer fills them -> Apply = the bud centred
#      but the video slides -> the easy fix = scale the video up -> the bud stays dead centre (end)
PIECES2['58'] = [(35750.9, 35761.0), (35766.9, 35774.4), (35778.3, 35811.0), (35811.9, 35835.6), (35853.0, 35870.4), (35906.2, 35924.0)]
PILLS2['58'] = [(35773.5, 'Track Motion'), (35806.9, 'Stabilize Motion'), (35830.0, 'Warp Stabilizer'), (35854.7, 'Apply'), (35912.6, 'Scale')]
TITLE2['58'] = 'ثبّت حاجة في نص الكادر'
NOTES['58'] = 'C14: new short from ep 25 (stabilizer), hook = the result «السماعة متسنترة بالظبط», ends on the centred bud'

# ---------- review 3 (Aly 2026-12-06, sheet review_shorts_v2_notes.md C1-C14) ----------
# HOOK2: hand hooks (several ranges allowed) — 29 (C8) = the typed result «اتمسحت.. شرش ظهرت»; 36 (C9) = ep 16 31:58 his «START COURSE'19»
#        video made with repeaters + 32:08 «ده shape layer… ريبيت تاني» + 32:23 «كلها shape layers»; 58 (C14) = the centred bud
HOOK2 = {'29': [(19063.86, 19066.45)], '36': [(24986.3, 25007.95), (25011.45, 25012.85)], '58': [(35920.55, 35923.95)]}
# ZMODE: 'cursor' = the box follows the mouse + halo + click rings (C2 03, C4 04, C5 11, and the new 58); 'still' = nothing moves (C7 12)
ZMODE = {'09': 'cursor', '10': 'cursor', '19': 'cursor', '58': 'cursor', '20': 'still'}
# KEEP2: a source region (x0, y0, x1, y1) the mouse box must always include (C5 11 = the viewport stays visible)
KEEP2 = {'19': (470, 125, 1520, 690)}
# FOCUS2: windows in SHORT seconds with a fixed box (sx, sy, sw) + gold boxes / an anchor ring (C3: «اتصغّرت» -> the Anchor Point + Position
#         rows and the point itself on the layer; C5: 1:19 the click on the star switch with the viewer still in the box)
FOCUS2 = {'10': [dict(a=4.0, b=18.6, key=(105, 0, 1385), boxes=[(112, 809, 300, 34)], ring=(530, 122, 1495, 662))],
          '19': [dict(a=77.2, b=84.0, key=(150, 0, 1385), boxes=[(281, 842, 30, 20)])]}
