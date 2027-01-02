"""Note 168 (Aly, 1 Jan 2027; executed the same night): no experiment by his own hand, every one is SHOWN from a real video. In the scripts a clip is written [▶its name]; build.py turns it into the link with its seconds and prints the list of clips on the first page. Sound of the people in the clips is OFF (one of them says «electron» four episodes too early). Data: which video, which seconds, what is seen.
python record/instead.py frames = one real picture per video at the shown second (stream only, nothing downloaded) -> ../research/vid_frames/ | python record/instead.py = ../08_التعديلات/فيديوهات_بدل_التجارب.pdf
V rows: (episode, [TRY cards it replaces], title, youtube id, from, to, picture second, what we see, new?)   D = drawn motion, S = computer screen, X = leaves the script. check() = every TRY card of 2-30 has a replacement."""
import base64, importlib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf8")
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "guide", "lab")]
P = os.path.join(H, "..", "research", "vid_frames"); INFO = os.path.join(P, "info.json")
s = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))
V = [
(2, ["المسطرة والورق"], "المسطرة والورق", "PfjH6Drb_HY", "0:15", "0:46", "0:32", "من غير دعك: مفيش. بعد الدعك: الورق بينط. مسطرة زي بتاعتنا بالظبط.", 0),
(2, [], "الكهرمان", "gxpl2J6EdIk", "0:00", "0:58", "0:46", "كهرمان حقيقي بيشد فتافيت، من قريب أوي.", 1),
(2, ["المغناطيس والمسطرة"], "المغناطيس مبيشدش القش", "S8zGnwCQ3BM", "0:42", "1:05", "1:00", "نفس المقارنة بتاعتنا: القش لأ، والمسمار آه، ومن غير دعك.", 1),
(2, ["البلونة والحيطة"], "البلونة والحيطة", "ndySzQh2r5o", "0:00", "1:02", "0:55", "قبل الدعك: بتقع (0:05). بعد الدعك: بتمسك (0:49). أوضح من تجربتنا.", 1),
(2, ["الشريطين اللزق"], "الشريطين اللزق", "O7siDnbEuko", "0:27", "1:40", "1:23", "بيزقوا، وبعدها بيشدوا. وقبل الفصل: مفيش شد لإيده.", 0),
(2, [], "نوعين: إزاز وبلاستيك", "OViHNvouaw8", "0:23", "1:20", "0:38", "كورتين. الإزاز المدعوك بيخليهم يزقوا بعض، والبلاستيك برضه. ومكتوب موجب وسالب.", 1),
(2, ["الكشّاف", "مسطرتك سالب؟"], "الكشّاف", "HtYYJkrbXE4", "1:30", "4:36", "2:05", "من غير لمس: يفتح ويقفل. باللمس: يفضل فاتح. صباعه: قفل. وهو بيقول إنها سالب، فمش محتاجين نختبر مسطرتك.", 0),
(2, ["البلاستيك وصوفه، والإزاز وحريره"], "القماشة كمان اتشحنت", "TSBk-94B0OU", "3:18", "4:20", "3:50", "الصوف بيتشد لبلاستيكه، وبيزق الإزاز.", 1),
(2, ["الكوباية اللي بتحوّش"], "الكوباية اللي بتحوّش", "e2EWeOVCO5o", "0:36", "1:04", "0:39", "بيفكها قدامك: معدن، جواه بلاستيك، جواه معدن. الحيطة اللي في النص باينة.", 1),
(2, [], "نملاها", "spuXN0ccRQ8", "3:36", "4:20", "3:42", "ماسورة بتتدعك بمناديل، وتعدّي على مسمار الإزازة.", 1),
(2, [], "وتلسع في الضلمة", "spuXN0ccRQ8", "6:55", "7:42", "7:01", "النور مطفي، وصباع بيقرب: شرارة.", 1),
(2, ["حكاية طيارة البرق"], "طيارة البرق", "S8zGnwCQ3BM", "12:13", "13:30", "12:22", "متمثلة بكلام Franklin نفسه. والحكاية الصح في الفيديو اللي عندك من زمان (f0oc4gUCOQI).", 1),
(3, [], "ماكينة الدعك", "S8zGnwCQ3BM", "7:02", "7:48", "7:25", "كورة إزاز بتلف بدراع، والشرارة بتنط لإيد واحد.", 1),
(3, [], "موتور بيطلّع كهربا", "U3U0tNRQfZA", "1:30", "2:30", "2:20", "موتور بيلف موتور، والتاني بيطلّع رقم على الجهاز.", 0),
(3, [], "لمبة الأوضة بالبطيء", "9zE5EtHQk_g", "0:19", "1:31", "1:00", "بترعش. ولو عايز تفهّمها: e8-53CTysoM، من مرة في الثانية لحد 50.", 1),
(3, ["نفس السن: قريب وبعيد"], "السن: قريب وبعيد", "LkhjLTayEU8", "3:28", "4:03", "3:58", "النور بيقل كل ما السن يطول.", 0),
(3, ["إيدك ناشفة ومبلولة"], "إيد ناشفة ومبلولة", "Ymn-cDUOSuc", "0:58", "1:32", "1:24", "ناشفة: 950 ألف Ohm. مبلولة: 95 ألف. نزلت لعُشر الرقم.", 1),
(3, ["نتوقع الرقم، ونقيسه"], "نقيس اللي ماشي", "aX-1-WxWbEY", "0:17", "1:42", "1:15", "نفس الـ 1000 Ohm بتاعتنا: 1 Volt قال 1، و 5 قال 5.03، و 9 قال 9.09. غطّي الكلام الإنجليزي اللي تحت.", 1),
(4, ["اللمبة على البورد"], "اللمبة على البورد", "JIj1c3qkUDE", "0:55", "2:38", "2:37", "من أول حتة لحد ما نوّرت.", 0),
(4, ["نفس اللمبة و 3 Resistors"], "نفس اللمبة و 3 Resistors", "sz3Q5z4lbos", "0:43", "1:35", "1:31", "نفس اللمبة، و 3 مقاسات: النور بيعلى.", 0),
(4, ["الـ Resistor هنا ولا هنا"], "هنا ولا هنا؟", "NUKD9qESO58", "1:08", "2:00", "1:54", "قبل اللمبة وبعد اللمبة: نفس النور.", 1),
(4, ["مفتاحين ورا بعض، وبعدها جنب بعض"], "مفتاحين ورا بعض (AND)", "Pb3Utem3lsE", "2:07", "2:40", "2:37", "لازم الاتنين.", 0),
(4, [], "مفتاحين جنب بعض (OR)", "esMrulybe6Q", "2:24", "2:50", "2:34", "نفس المفتاحين، ونفس اللمبة: أي واحد يكفي.", 1),
(4, ["الزرار اللي بيطفي"], "الزرار اللي بيطفي (NOT)", "xn6tG_-CP70", "0:10", "0:50", "0:20", "منورة لوحدها، ولما يدوس تطفي.", 0),
(4, ["باب الميكروويف"], "باب الميكروويف", "ToAvMLo-fRU", "0:07", "0:30", "0:16", "شغال، فتح الباب، وقف. ومعاه رسمة المفاتيح.", 0),
(5, ["السلك والبوصلة"], "السلك والبوصلة", "pV0pmGNntnY", "0:41", "1:08", "0:54", "سلك فوق بوصلة، والإبرة لفّت.", 0),
(5, ["نرسم المجال"], "نرسم المجال", "NWUgK8W-4JM", "0:29", "1:20", "1:22", "نقطة نقطة بالبوصلة، لحد ما الشكل بان.", 0),
(5, ["مسمار بيبقى مغناطيس"], "المسمار بقى مغناطيس", "na_FpTXLFa8", "1:33", "2:13", "2:05", "لف سلك على مسمار، وشال المشابك.", 0),
(5, ["20 لفة و 40 لفة"], "لفات أكتر، مشابك أكتر", "-iB3_Sw8Gys", "0:40", "1:25", "1:10", "نفس المسمار، ولفات أكتر.", 0),
(5, ["جهاز قياس من بوصلة"], "جهاز قياس بإيديهم", "N5GiP0NXPkE", "4:03", "4:35", "4:14", "لفات حوالين مغناطيس، والمؤشر بيلف. قلب البطارية: لف الناحية التانية.", 1),
(5, ["الـ Relay"], "الـ Relay شغالة", "5eb48HfG34o", "2:10", "2:45", "2:30", "نفس الموديول، ولمبتين بيتبدلوا.", 0),
(6, ["السلكة اللي بقت أتقل"], "السلكة بقت أتقل", "pu2aDPeViyE", "0:07", "0:50", "0:31", "الرقم بيزيد وهي بتتحرق.", 0),
(6, ["اللبن بيرقص"], "اللبن بيرقص", "0WhW_60l5Ys", "0:00", "0:25", "0:12", "نقط الدهن بتترعش.", 0),
(6, ["أصغر فيلم في العالم"], "أصغر فيلم في العالم", "oSCX78-8-q0", "0:34", "1:22", "0:50", "فيلم IBM: كل نقطة حتة حقيقية.", 0),
(6, [], "الشعاع والشحنة", "7TLAaC8YtIA", "0:27", "1:27", "0:32", "الشعاع بيميل، ولما يقلبوا الطرفين بيميل العكس. من جامعة KU Leuven.", 1),
(6, ["كشاف الموبايل والمسطرة", "النور والمغناطيس"], "النور والمغناطيس: مفيش", "FF9i5qQhNyU", "4:09", "5:12", "4:58", "أقوى مغناطيس عنده جنب ليزر، وبيقول: المسار متغيرش خالص.", 1),
(6, ["الزنك والنور المخصوص"], "الزنك والنور المخصوص", "OUAplNaGD-c", "1:04", "1:45", "1:39", "لمبة عادية: مفيش. المخصوص: قفل.", 0),
(6, ["الكرتونة والبلي"], "الكرتونة والكور", "RszS2WlKscE", "2:42", "3:31", "3:21", "كور بتعدّي من تحت الكرتونة، وساعات واحدة ترجع. وعند 6:09 بيقلبها ويوريك اللي تحت.", 1),
(7, ["نبص جوه الباب بالملتيميتر"], "الباب على الجهاز", "mMXDa5hVzXA", "1:18", "1:55", "1:27", "من ناحية فيه رقم، ومن التانية مفيش.", 0),
(7, ["لمبتين عكس بعض", "اللمبة من الناحيتين"], "اقلبها، اللون يتغير", "iKdvDKA3xP8", "0:43", "1:07", "1:04", "لمبة جواها لونين: كل اتجاه بينوّر واحد.", 0),
(7, ["4 أبواب"], "4 أبواب", "cpHE5pnpvpI", "0:20", "0:45", "0:33", "الأبواب نفسها لمبات! الكهربا بتقلب كل ثانية، وكل مرة اتنين غير التانيين بينوروا.", 1),
(7, ["النور يطلّع كهربا"], "النور يطلّع كهربا", "nmAUUu7ex2c", "0:04", "0:45", "0:25", "نور على اللمبات: الرقم يعلى. شاله: ينزل.", 0),
(7, ["من الرمل للـ Chip"], "من الرمل للـ Chip", "Q5paWn7bFg4", "0:00", "2:30", "0:40", "فيلم Intel.", 0),
(8, [], "لفتين مش لامسين", "dKnXPqUnw4A", "0:00", "0:17", "0:05", "لمبة بتنوّر وهي مش لامسة حاجة. يقرّب، يبعد، يلف.", 1),
(8, ["السوستة: قبل وبعد"], "السوستة من قريب", "iVhSDhSa0pA", "0:00", "1:05", "0:31", "السنان وهي بتدخل في بعض، من قريب أوي.", 1),
(8, ["المفتاح الساكت", "العكس (NOT)"], "المفتاح الساكت، والعكس", "sTu3LwpF6XI", "2:28", "4:10", "3:18", "Ben Eater: يدوس، تطفي.", 0),
(8, ["صباعك بيشغّل اللمبة"], "صباعه بيشغّل اللمبة", "Ee2PjMmqgf0", "2:06", "2:32", "2:15", "لمسة صباع، واللمبة نوّرت.", 0),
(8, ["قياس الأوكرة واللمبة"], "قياس الأوكرة واللمبة", "nD7fYhdISGI", "0:41", "2:10", "2:05", "6.22 على 0.018: اللي ماشي أكبر 345 مرة.", 0),
(8, ["الصندوق المقفول"], "الصندوق المقفول", "hud8SPCcfu0", "0:39", "1:37", "0:50", "ولاد بيهزوا علب مقفولة ويخمّنوا. من متحف العلوم في لندن.", 0),
(9, ["اتنين Transistor ورا بعض", "رجعت AND: Transistor تالت"], "NAND من اتنين", "W1UHa_cB-cA", "2:46", "3:20", "3:10", "الأربع حالات. والـ AND في فيديو Ben Eater من 4:31.", 0),
(10, ["الكارت المخرّم"], "ماكينة بتقرا الكروت", "Uz9cM6TL6xA", "0:00", "0:31", "0:24", "لمبة بتنور مع كل خرم. ماكينة حقيقية، مش فويل وكارت.", 1),
(11, ["امتحان الـ Chip"], "امتحان الـ Chip", "SqQWDvRWeUA", "3:10", "3:50", "3:36", "نفس الـ Chip، والأربع حالات.", 0),
(11, ["الـ 7 من نور"], "العدسة بتصغّر وتقلب", "7D2QYJBzrh4", "0:51", "1:28", "1:20", "الشباك كله نزل صغير ومقلوب على الحيطة.", 1),
(13, ["سلك بيفتكر"], "Relay بتفتكر", "40GQiX3sVGo", "5:43", "6:40", "6:10", "داس وساب، وفضلت شغالة.", 0),
(13, ["نفس السلك بيزن"], "Relay بتزن", "WuG4nOyF99s", "1:19", "1:55", "1:36", "نفس الفكرة: بتقفل نفسها وتفتح نفسها.", 0),
(13, [], "الصدى", "PucbcYkarzQ", "0:03", "0:22", "0:04", "سقفة واحدة، والصدى بيفضل ثواني. بدل بير السلم.", 1),
(21, ["الكروت الملخبطة"], "الكروت الملخبطة", "KXJSjte_OAI", "2:00", "3:20", "2:57", "نفس اللعبة، وبيدوّر على 13 برضه!", 0),
(22, ["نقطة ميّه على الشاشة"], "نقطة ميّه على الشاشة", "CdR1BktyUB0", "0:00", "0:16", "0:06", "أحمر وأخضر وأزرق.", 0),
(22, ["الرز اللي بيرقص"], "الرز اللي بيرقص", "yKRd2r1ZT6M", "1:20", "1:45", "1:36", "الرز بينط من الصوت.", 0),
(24, ["الراديو سمع البطارية"], "الراديو سمع الشرارة", "izCV1WrPFds", "0:53", "1:08", "0:57", "شرارة صغيرة من بطارية وسلك، والراديو على AM بيسمعها.", 0),
(24, ["الريموت قدام الكاميرا"], "الريموت قدام الكاميرا", "FIZlLA7qzNA", "0:05", "0:37", "0:08", "نور الريموت باين في الكاميرا بس.", 1),
(24, ["الشوكولاتة والمسطرة"], "الشوكولاتة والمسطرة", "1v1ej3Qh4Oc", "0:29", "2:20", "1:19", "نفس حسبتنا بالرقم: 6 سنتي، في 2، في 2450 مليون.", 1),
(24, ["الصندوق بقفلين"], "الصندوق بقفلين", "U62S8SchxX4", "1:42", "3:08", "2:10", "نفس اللعبة على المسرح، وولد شايل الصندوق رايح جاي.", 1),
(24, ["4 ظروف في البيت"], "الظروف وهي ماشية", "AYdF7b3nMto", "4:08", "4:55", "4:25", "برسومات، ومعاهم اللي اخترع النت بيشرح. والظروف نفسها رسمة مني.", 0),
(27, ["خطوة كبيرة أوي"], "خطوة كبيرة أوي", "CpnN1iXCO38", "0:41", "1:11", "1:08", "خطوة صغيرة، ومظبوطة، وكبيرة أوي.", 0),
(28, ["الشباك على الورقة"], "الشباك وهو بيلف", "KuXjwB4LzSA", "8:55", "9:35", "9:02", "شباك 3 في 3 ماشي على مربعات الصورة. خد الحتة دي بس، اللي قبلها فيها زهر.", 0),
(29, ["خط إيدك"], "برنامج بيقرا ورقة", "S819McMI0NM", "0:22", "1:08", "0:58", "9 و 3 و 4 على ورق قدام كاميرا. وخطك انت: صوّرلي ورقة بـ 10 أرقام، وأنا أشغّل برنامجنا عليها وأسجل الشاشة.", 1),
(29, ["واحد ولا أربعة؟"], "واحد ولا كتير مع بعض؟", "Ge-g3xZ5bb8", "0:15", "1:33", "1:29", "مدفع ألوان بيرسم نقطة نقطة، وبعده 1100 مدفع مرة واحدة: الموناليزا في لحظة.", 1),
(30, ["الصندوق"], "محدش فتح الصندوق", "hud8SPCcfu0", "4:46", "5:18", "5:00", "«كان فيه إيه؟» والمدرّسة: «معرفش». ومفتحوش. نفس قفلتنا.", 0),
(30, ["3 كروت بترد"], "برنامج بيرد من غير ما يفهم", "4sngIh0YJtk", "0:17", "1:58", "0:45", "ELIZA القديم بيرد على واحدة بجد.", 1),
]
D = {  # drawn motion (mine, in the montage); the word that changes is in the note
2: [("المعلقة بمسّاكة", ""), ("نص بيشد ونص لأ", ""), ("السلك النحاس، والخيط الناشف والمبلول", ""), ("الولد المتعلق", "من رسمة الكتاب القديم.")],
3: [("مغناطيس وسلك ملفوف: واقف، وداخل، وخارج", ""), ("البلح والأطباق", ""), ("السلم اللي بيتملي", "")],
4: [("إنذار البيت", ""), ("الخزنة", "")],
5: [("الدومينو", "")],
6: [("العلب المقفولة", ""), ("الـ 28 قصّة", "")],
8: [("الصندوق: بيتدحرج وبيزحلق", ""), ("سلم الكهربا بيتملي", "")],
9: [("XOR على ورقة", "")],
10: [("العد على الإيد", "إيد مرسومة. وفيديو العد فيه رقم 4، فمينفعش للأطفال."), ("خدعة الـ 5 كروت", "الكروت نفسها هي اللعبة، فالمتفرج يلعبها.")],
11: [("Chip ميتة", "ملقتش فيديو. 4 حالات مرسومين، ودايرة خربانة على البرنامج.")],
13: [("الكوارتز على الـ Calculator", "")],
15: [("الساعة", ""), ("طرح بالـ Adder", ""), ("المسطرتين ورا الصفر", "")],
19: [("الشريط الملزوق", "")],
21: [("كوباية المحاولات", ""), ("", "الدايرة بالإيد وبالكوباية.")],
22: [("الـ 7 المتزحزحة", "")],
23: [("برنامجين على ورقتين", ""), ("الكشكول والفهرس", "")],
25: [("أنزل ولا لأ؟", ""), ("14 ولا 20؟", "")],
26: [("الزراير والمسطرة", ""), ("الغلط بالـ Calculator", "")],
27: [("الميل بالإيد", ""), ("الرغيفين، وحرف الطبق", ""), ("3 تروس", "")],
29: [("100 كارت", "")],
30: [("4 جمل على كروت", ""), ("كلمة «بالمفتاح»", ""), ("ورقة بسؤالين", ""), ("", "لعبة الكتاب.")],
}
S = {  # computer screen: our own simulator and Python, already built and tested
11: ["امتحان الـ Simulator", "العلبة المقفولة"], 12: ["جمع خانة واحدة", "جمع 4 خانات"], 14: ["البوّاب", "درج بيحفظ لما تقوله", "طريق واحد"], 15: ["الحاسبة، والـ 44"], 16: ["باب شقة 5", "اكتب واقرا", "الصباع اللي بيشاور"],
17: ["28 + 14 بإيدك", "الترتيب الغلط"], 18: ["لقطة الشاي", "6 شقق بإيدك", "نفس البرنامج، 100 بدل 14", "من غير «وقف»"], 19: ["3 × 4 على الماكينة", "3 × 50، و 4 × 3", "اللفة اللي مبتقفش"],
20: ["السطر اللي خرب الدنيا", "بالأسامي", "السطر والأوامر اللي تحته"], 21: ["اللعبة", "وقّعها", "سطرين مقلوبين", "النص كل مرة"], 22: ["2814", "المربعات والنقط"], 25: ["أوحش نصيحة", "AND و OR، والطبقتين"],
27: ["خطوة خطوة"], 28: ["في Photoshop", "مربع واحد", "نبدأ منين؟"], 29: ["حفظت ولا فهمت؟", "البيت"],
}
CH = [  # the sentences that change in the script, because the video shows something a little different (after «نفذ»)
("عام", "«أدعكها» و«أمسحها» و«نجرب» تبقى «بصوا بيعمل إيه»، ومعاها سؤال قبل النتيجة."),
(2, "البلونة: بدل «ألفّها فتقع»، تبقى «قبل الدعك بتقع، وبعد الدعك بتمسك»."),
(2, "«سالب» بقت على البلاستيك المدعوك اللي في الفيديو، مش على مسطرتك انت. والمعلقة ونص المسطرة: رسمة."),
(3, "المسمار اللي خسّ في يومين بقى زنك بيدوب قدام عينك. و«1.5 و 1.5» تبقى 1.5 و 1.6. والليمونة: «اتنين مع بعض 1.86»."),
(3, "حساب الـ 5 مللي يتغير على دايرة الفيديو (14.7)، أو يفضل 5 برسمة."),
(5, "الإزازة بقت كورة. والبوصلة: بدل الـ 3 Resistors، نقلب البطارية والمؤشر يقلب. و«20 و 40 لفة» تبقى «لفات أكتر»."),
(6, "كشاف الموبايل والمسطرة بقوا ليزر ومغناطيس. والشحنة جنب النور تفضل من المصدر."),
(8, "الصندوق: يفضل مقفول على ترابيزتك من غير ما تهزه. الصوتين (بتتدحرج، وبتزحلق) يتعملوا برسمة وصوت، والناس تخمّن. وولاد المتحف معاهم."),
(10, "الكارت والفويل بقوا ماكينة حقيقية بتقرا الخروم."), (13, "بير السلم بقى قاعة كبيرة."),
]
TITLES = {}
def check():
    bad = []
    for n in range(2, 31):
        m = importlib.import_module(f"ep{n:02d}"); TITLES[n] = m.T_; T = [t[0] for t in m.TRY]; txt = str(m.S); C = [v[2] for v in V if v[0] == n]; U = re.findall(r"\[▶([^\]]+)\]", txt)
        bad += [f"ep{n} screen cards differ: {set(T) ^ set(S.get(n, []))}"] if set(T) != set(S.get(n, [])) else []
        bad += [f"ep{n} clip never shown: {c}" for c in C if c not in U] + [f"ep{n} no such clip: {u}" for u in set(U) if u not in C] + [f"ep{n} two clips, one name: {c}" for c in set(C) if C.count(c) > 1]
    for v in V:
        if not s(v[4]) < s(v[5]): bad.append(f"times {v[2]}")
        if not s(v[4]) <= s(v[6]) <= s(v[5]) + 3: bad.append(f"result outside the clip: {v[0]} {v[2]}")
    print(f"videos {len(V)} ({len({v[3] for v in V})} different, {sum(v[8] for v in V)} new) · drawn {sum(map(len, D.values()))} · screen {sum(map(len, S.values()))} · problems {len(bad)}"); print("\n".join(bad)); return not bad

def info(i):
    for c in ("default", "web_embedded"):
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "--js-runtimes", "node", "--extractor-args", f"youtube:player_client={c}", "-f", "18/b[height<=480]/bv[height<=480]", "-J", f"https://www.youtube.com/watch?v={i}"], capture_output=True, timeout=70)
        try: d = json.loads(r.stdout)
        except Exception: continue
        if d: return dict(channel=d["channel"], title=d["title"], dur=d["duration"], cc=bool(d.get("license")), url=d.get("url") or d["requested_downloads"][0]["url"] if "url" in d else None)
def frames(only):
    os.makedirs(P, exist_ok=True); I = json.load(open(INFO, encoding="utf8")) if os.path.exists(INFO) else {}
    todo = [v for v in V if (v[3] in only if only else not os.path.exists(f"{P}/{v[3]}_{s(v[6])}.jpg") or v[3] not in I)]; ids = sorted({v[3] for v in todo}); U = {}
    with ThreadPoolExecutor(4) as x:
        for i, d in zip(ids, x.map(info, ids)):
            if d: U[i] = d.pop("url"); I[i] = d
            else: print("no info", i, flush=True)
        json.dump(I, open(INFO, "w", encoding="utf8"), ensure_ascii=False, indent=0)
        def one(v):
            if not U.get(v[3]): return f"{v[3]} no url"
            f = f"{P}/{v[3]}_{s(v[6])}.jpg"; r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(s(v[6])), "-i", U[v[3]], "-frames:v", "1", "-vf", "scale=440:248:force_original_aspect_ratio=increase,crop=440:248", "-q:v", "4", f], capture_output=True, timeout=60)
            return None if os.path.exists(f) else f"{v[3]} {v[6]} {r.stderr[-90:]}"
        for r in x.map(one, todo):
            if r: print(r, flush=True)
    print("frames", len(todo))

def pdf():
    import build
    from build import iso
    from playwright.sync_api import sync_playwright
    I = json.load(open(INFO, encoding="utf8")); col = lambda e: next(g[3] for g in build.GROUPS if g[1] <= e <= g[2])
    img = lambda v: "data:image/jpeg;base64," + base64.b64encode(open(f"{P}/{v[3]}_{s(v[6])}.jpg", "rb").read()).decode()
    ltr = lambda t: re.sub(r"(\d+) ([×+]) (\d+)", r'<bdi dir="ltr" style="unicode-bidi:isolate-override">\1 \2 \3</bdi>', re.sub(r'<bdi dir="ltr">(\d+)</bdi>', r"\1", t))
    def card(v):
        u = f"https://www.youtube.com/watch?v={v[3]}&t={s(v[4])}s"; d = I[v[3]]
        return f"""<a class="c" href="{u}"><div class="im"><img src="{img(v)}"><b class="t" dir="ltr">{v[4]} – {v[5]}</b>{'<i class="n">جديد</i>' if v[8] else ''}</div><h3>{iso(v[2])}</h3><p>{iso(v[7])}</p><div class="o"><bdi dir="ltr">{d['channel'].replace('&', '&amp;')}</bdi>{'<em>مسموح</em>' if d['cc'] else ''}</div></a>"""
    nv, nn, cc = len(V), sum(v[8] for v in V), sum(I[v[3]]["cc"] for v in V); b = f"""<h1>فيديوهات بدل التجارب</h1><p class="in">مفيش تجربة واحدة هتعملها بإيدك. كل صورة هنا من الفيديو نفسه، عند الثانية اللي هتتعرض. دوس على الصورة يفتح على طول.</p>
<div class="lg"><span style="background:#C8102E">🎬 {nv} لقطة فيديو، منهم {nn} جديدة</span><span style="background:#15294B">✏️ {sum(map(len, D.values()))} رسمة متحركة، عليّا أنا</span><span style="background:#1E7F5C">💻 {sum(map(len, S.values()))} من شاشة الكومبيوتر</span></div>
<div class="tip"><b>طريقة الكلام:</b> انت بتشغّل الفيديو، وتوقّفه قبل النتيجة بثانية، وتسأل الناس: «تتوقعوا إيه؟»، وبعدها تكمّل. كلام أصحاب الفيديوهات مقفول: واحد منهم بيقول اسم الـ Electron قبل وقته بأربع حلقات. وفي الأول جملة صريحة: «أنا جربتها في البيت، ومنفعتش معايا! غالبا من الرطوبة. فجبت لكم ناس نفعت معاهم.» وفي مدرّسة فيزيا حصل معاها نفس الكلام قدام فصلها، وقالت: الجو رطب.</div>
<div class="tip y"><b>قبل ما تنشر:</b> اسم القناة على الشاشة مع كل لقطة، واللقطة قصيرة وعليها كلامك. {cc} بس عليهم «<em>مسموح</em>» من صاحبهم رسمي (Creative Commons). الباقي حقوقهم لأصحابهم، فممكن يجيلك Claim. وفيلم 1968 بالذات ({sum(v[3] == "S8zGnwCQ3BM" for v in V)} لقطات في الحلقة 2) أصحابه كاتبين إيميل تبعت لهم عليه: footage@avgeeks.com</div>"""
    for n in range(2, 31):
        vs = [v for v in V if v[0] == n]; d, sc = D.get(n, []), S.get(n, [])
        if not (vs or d or sc): continue
        if not vs:
            b += f'<div class="r one" style="--c:{col(n)}"><i>{n}</i><b>{iso(TITLES[n])}</b> ' + ("✏️ " + " · ".join(ltr(iso(t or w)) for t, w in d) if d else "") + (" " if d and sc else "") + ("💻 " + " · ".join(ltr(iso(t)) for t in sc) if sc else "") + "</div>"; continue
        b += f'<section style="--c:{col(n)}"><h2><i>{n}</i>{iso(TITLES[n])}</h2>' + (f'<div class="g">{"".join(map(card, vs))}</div>' if vs else "")
        if d: b += '<div class="r"><b>✏️ رسمة:</b> ' + " · ".join(iso((f"<b>{t}</b>" if t else "") + ((": " if t else "") + w if w else "")) for t, w in d) + "</div>"
        if sc: b += '<div class="r g2"><b>💻 شاشة:</b> ' + " · ".join(ltr(iso(t)) for t in sc) + "</div>"
        b += "</section>"
    css = """@page{size:A4;margin:10mm 10mm 12mm}*{box-sizing:border-box}body{margin:0;font:400 10.6pt/1.4 'Baloo Bhaijaan 2','Nunito',sans-serif;color:#1C2433}h1{font-size:25pt;font-weight:800;color:#C8102E;margin:0;line-height:1.25}.in{font-size:12.5pt;margin:2px 0 7px}
.lg{display:flex;gap:8px;margin-bottom:8px}.lg span{color:#fff;border-radius:10px;padding:3px 12px;font-weight:700;font-size:11.5pt}.tip{background:#EAF1FB;border-radius:12px;padding:7px 14px;margin:6px 0;font-size:11.6pt}.tip.y{background:#FFF3D6}em{font-style:normal;background:#1E7F5C;color:#fff;border-radius:6px;padding:0 7px;font-size:8.8pt;font-weight:700}
section{margin-top:11px}h2{font-size:15pt;font-weight:800;margin:0 0 5px;color:var(--c);break-after:avoid}h2 i{display:inline-block;min-width:32px;height:32px;line-height:32px;border-radius:16px;background:var(--c);color:#fff;text-align:center;font-style:normal;margin-inline-end:8px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.c{display:block;color:inherit;text-decoration:none;break-inside:avoid;background:#F5F7FB;border-radius:10px;overflow:hidden;padding-bottom:4px}.im{position:relative}.im img{width:100%;display:block;aspect-ratio:2.13;object-fit:cover}.t{position:absolute;left:0;bottom:0;background:#15294Bee;color:#fff;font:800 9.6pt 'Nunito';padding:1px 7px;border-radius:0 8px 0 0}.n{position:absolute;right:0;top:0;background:#FFD23F;color:#1C2433;font-style:normal;font-weight:800;font-size:8.6pt;padding:0 7px;border-radius:0 0 0 8px}
.c h3{font-size:10.8pt;font-weight:800;margin:3px 7px 0;line-height:1.3;color:var(--c)}.c p{margin:1px 7px;font-size:9.5pt;line-height:1.33}.o{margin:2px 7px 0;font-size:8.2pt;color:#5A667C;display:flex;justify-content:space-between;gap:4px;align-items:center}.o bdi{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.r{background:#F0F2F7;border-radius:9px;padding:4px 11px;margin-top:6px;font-size:10.2pt;break-inside:avoid}.r.g2{background:#E7F4EE}.one i,.ch i{display:inline-block;min-width:25px;height:25px;line-height:25px;border-radius:13px;background:var(--c);color:#fff;text-align:center;font-style:normal;font-weight:800;margin-inline-end:7px;padding:0 5px}.one b{color:var(--c)}.ch div{display:flex;gap:3px;align-items:flex-start;padding:4px 0;border-bottom:1px solid #E6EAF0;font-size:11.6pt;break-inside:avoid}.ch i{flex:none}"""
    h = os.path.join(H, "instead.html"); o = os.path.abspath(os.path.join(H, "..", "11_الفيديوهات_اللي_هتشغّلها.pdf"))
    open(h, "w", encoding="utf8").write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>فيديوهات بدل التجارب</title>{build.FONTS}<style>{css}</style></head><body>{b}</body></html>')
    with sync_playwright() as pw:
        x = pw.chromium.launch(channel="msedge"); p = x.new_page(); p.goto("file:///" + h.replace("\\", "/")); p.wait_for_load_state("networkidle"); p.evaluate("document.fonts.ready")
        p.pdf(path=o, print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>", footer_template='<div style="width:100%;text-align:center;font-size:8pt;color:#667"><span class="pageNumber"></span></div>'); x.close()
    print(o)
if __name__ == "__main__":
    ok = check(); a = sys.argv[1:]
    if a[:1] == ["frames"]: frames(a[1:])
    elif a != ["check"]: assert ok; pdf()
