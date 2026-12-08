"""English script + Egyptian-Arabic subtitles for the explainer video «Computer From Scratch» (Aly 2026-12-08:
«فيديو يشرح الموضوع كله بانجليزي و ترجمة عربي و موشن جرافيك… دقيق و simulations و حلو»).
One scene per catalog level (L0..L29) + intro + outro. Every line: (english, arabic[, tts text when the voice must read it differently]).
Facts kept to the mechanics we build (no history trivia without a source)."""

# (scene id, world letter or '', level number or None, title, lines)
SCENES = [
 ("intro", "", None, "Computer From Scratch", [
  ("This is Bit. A tiny spark of electricity, with one big dream.", "ده Bit: شرارة كهربا صغيرة، عندها حلم كبير."),
  ("Bit wants to read the number you write by hand.", "Bit عايز يقرا الرقم اللي انت بتكتبه بإيدك."),
  ("To get there, we will build a computer from scratch, one black box at a time.", "وعلشان نوصل، هنبني كومبيوتر من الصفر، صندوق أسود ورا التاني."),
  ("Six worlds. Thirty levels. From electricity, all the way to artificial intelligence.", "6 عوالم و 30 مستوى: من الكهربا لحد الذكاء الاصطناعي."),
 ]),
 ("L0", "A", 0, "What am I made of?", [
  ("Level zero. What is Bit made of?", "المستوى صفر: Bit معمول من ايه؟"),
  ("Electricity is tiny charges, pushed around a closed loop.", "الكهربا شحنات صغيرة بتتزق وتلف في دايرة مقفولة."),
  ("The battery is the push. We call it voltage. The flow is the current.", "البطارية هي اللي بتزق، واسمها الجهد. والسريان اسمه التيار."),
  ("A multimeter lets us measure them.", "والملتيميتر بيخلينا نقيسهم."),
 ]),
 ("L1", "A", 1, "The road: a circuit", [
  ("Level one. Bit needs a road to run on: a circuit.", "المستوى 1: Bit محتاج طريق يجري فيه، اسمه الدايرة."),
  ("From plus, through the LED, through a resistor, back to minus. Light!", "من الموجب، للـ LED، للمقاومة، وراجع للسالب. نور!"),
  ("The resistor holds the current back, so the LED does not burn.", "المقاومة بتقلل التيار، علشان الـ LED ميتحرقش."),
  ("Open the loop anywhere, and everything stops.", "افتح الدايرة في أي حتة، وكله يقف."),
 ]),
 ("L2", "A", 2, "Switches & first gates", [
  ("Level two. A switch is a door. Open is zero. Closed is one.", "المستوى 2: المفتاح ده باب. مفتوح يبقى صفر، ومقفول يبقى واحد."),
  ("Two switches in a line: the light needs both. That is AND.", "مفتاحين ورا بعض: النور محتاج الاتنين. دي AND."),
  ("Side by side: either one is enough. That is OR.", "مفتاحين جنب بعض: أي واحد فيهم يكفي. دي OR."),
  ("A button that steals the current flips the answer. That is NOT.", "وزرار بيسرق التيار بيقلب الإجابة. دي NOT."),
  ("Rules like these are called logic gates.", "القواعد دي اسمها البوابات المنطقية."),
 ]),
 ("L3", "A", 3, "The relay", [
  ("Level three. Can electricity press a switch by itself?", "المستوى 3: الكهربا تقدر تدوس على مفتاح لوحدها؟"),
  ("A relay is a coil and a switch. Current makes a magnet, and the magnet pulls the switch. Click!", "الريليه = ملف + مفتاح. التيار بيعمل مغناطيس، والمغناطيس بيشد المفتاح. تِك!"),
  ("Now one circuit controls another. But it is slow, it is noisy, and it moves.", "كده دايرة بتتحكم في دايرة تانية. بس بطيء، وبيعمل صوت، وبيتحرك."),
 ]),
 ("L4", "B", 4, "A one-way street", [
  ("Level four. Welcome to the Sand Kingdom.", "المستوى 4: أهلا بيك في مملكة الرمل."),
  ("Silicon comes from sand. It is a semiconductor: not quite a conductor, not quite an insulator.", "السيليكون بييجي من الرمل. وهو شبه موصل: لا موصل أوي، ولا عازل أوي."),
  ("Add a pinch of other atoms, and we get a diode: a one-way street for current.", "ضيف عليه شوية ذرات تانية، يطلع الدايود: شارع اتجاه واحد للتيار."),
  ("An LED is a diode too. Turn it around, and it stays dark.", "والـ LED نفسه دايود. اقلبه، يفضل طافي."),
 ]),
 ("L5", "B", 5, "The transistor", [
  ("Level five. Bit's first superpower: the transistor.", "المستوى 5: أول قوة خارقة لـ Bit: الترانزستور."),
  ("A tiny current into the base lets a big current flow through. A switch with no moving parts.", "تيار صغير في الـ base بيفتح الطريق لتيار كبير. مفتاح من غير ولا حتة بتتحرك."),
  ("Take the output from above the transistor, and it flips the input: a NOT gate.", "ولو أخدنا الخرج من فوق الترانزستور، بيقلب الدخل: بوابة NOT."),
 ]),
 ("L6", "B", 6, "The gate family", [
  ("Level six. Bit meets the whole gate family.", "المستوى 6: Bit بيقابل عيلة البوابات كلها."),
  ("Transistors pull the output down, so the easiest gates come out flipped: NAND and NOR.", "الترانزستور بيشد الخرج لتحت، فأسهل بوابات بتطلع مقلوبة: NAND، NOR."),
  ("Add a NOT, and you get AND and OR back. Then XOR, and XNOR.", "ضيف NOT، ترجع AND، OR. وبعدهم XOR، XNOR."),
  ("Seven gates. Every digital device is built from rules like these.", "7 بوابات. وكل جهاز رقمي متبني من قواعد زي دي."),
 ]),
 ("L7", "B", 7, "Counting with 0 and 1", [
  ("Level seven. Counting with only zero and one.", "المستوى 7: العد بصفر وواحد بس."),
  ("Each place is worth double the one before it: one, two, four, eight, sixteen.", "كل خانة قيمتها ضعف اللي قبلها: 1، 2، 4، 8، 16."),
  ("Forty-two is thirty-two, plus eight, plus two.", "الـ 42 = 32 + 8 + 2."),
 ]),
 ("L8", "B", 8, "Chips", [
  ("Level eight. Many gates, squeezed into one little black bug: a chip.", "المستوى 8: بوابات كتير متزنقة في حشرة سودا صغيرة: الشيب."),
  ("This one, the 74LS08, has four AND gates inside. Same rules as the gate we built.", "الشيبة دي اسمها 74LS08، جواها 4 بوابات AND. نفس قاعدة البوابة اللي بنيناها.",
   "This one, the seventy-four L S zero eight, has four AND gates inside. Same rules as the gate we built."),
 ]),
 ("L9", "C", 9, "Adding", [
  ("Level nine. Number Mountain. Bit's first math: adding.", "المستوى 9: جبل الأرقام. أول حساب لـ Bit: الجمع."),
  ("XOR gives the sum bit. AND gives the carry. Chain them, and gates can add any numbers.", "الـ XOR بيدّي خانة المجموع، والـ AND بيدّي الشايل. ركّبهم ورا بعض، والبوابات تجمع أي أرقام."),
  ("Three plus five, in binary, equals eight.", "3 + 5 بالـ binary = 8."),
 ]),
 ("L10", "C", 10, "Subtract by adding", [
  ("Level ten. Subtract, with no minus button.", "المستوى 10: اطرح من غير زرار ناقص."),
  ("Flip every bit of the second number, add one, and just add.", "اقلب كل خانات الرقم التاني، وزوّد واحد، واجمع عادي."),
  ("Seven minus three becomes seven plus minus three. Drop the last carry, and you get four.", "7 − 3 بتبقى 7 + (−3). وشيل آخر شايل، تطلع 4."),
 ]),
 ("L11", "C", 11, "Memory", [
  ("Level eleven. Can electricity remember?", "المستوى 11: الكهربا تقدر تفتكر؟"),
  ("Feed two NOR gates back into each other. Press set, and the light turns on.", "وصّل بوابتين NOR كل واحدة راجعة على التانية. دوس set، النور يولّع."),
  ("Let go, and it stays on. That is memory. Press reset to forget.", "شيل صباعك، يفضل منوّر. دي الذاكرة. ودوس reset علشان ينسى."),
 ]),
 ("L12", "C", 12, "The clock", [
  ("Level twelve. Bit gets a heartbeat: the clock.", "المستوى 12: Bit بقى ليه نبض: الساعة."),
  ("A 555 timer turns on and off, again and again. Every part of the computer moves on a tick.", "شيبة 555 بتولّع وتطفي، تاني وتاني. وكل حتة في الكومبيوتر بتتحرك مع الدقة.",
   "A five five five timer turns on and off, again and again. Every part of the computer moves on a tick."),
  ("We slow it down, so we can watch every single step.", "بنبطّأها، علشان نشوف كل خطوة بعينينا."),
 ]),
 ("L13", "C", 13, "Registers & the bus", [
  ("Level thirteen. Drawers for numbers, and one road for all of them.", "المستوى 13: أدراج للأرقام، وطريق واحد للكل."),
  ("A register keeps one number. The bus is the shared road.", "الريجيستر بيحفظ رقم واحد. والـ bus هو الطريق المشترك."),
  ("Only one part may talk on the bus at a time. Everyone else listens.", "حتة واحدة بس تتكلم على الـ bus في نفس الوقت، والباقي بيسمع."),
 ]),
 ("L14", "C", 14, "The ALU", [
  ("Level fourteen. Bit's calculator: the ALU.", "المستوى 14: الحاسبة بتاعة Bit: الـ ALU."),
  ("It always shows A plus B. Flip one switch, and it shows A minus B.", "طول الوقت بتطلّع A + B. واقلب مفتاح واحد، تطلّع A − B."),
  ("Twenty-eight plus fourteen: forty-two. And a carry light, for answers too big for eight bits.", "28 + 14 = 42. ولمبة الشايل، للإجابة اللي أكبر من 8 خانات."),
  ("Clock, registers, ALU and lights: that is the Adding Machine we build by hand.", "الساعة، والريجيسترات، والـ ALU، واللمبات: دي ماكينة الجمع اللي بنبنيها بإيدينا."),
 ]),
 ("L15", "D", 15, "RAM", [
  ("Level fifteen. The Machine. A building with sixteen flats: RAM.", "المستوى 15: الماكينة. عمارة فيها 16 شقة: الـ RAM."),
  ("Each flat has a number, called its address, and keeps one byte.", "كل شقة ليها رقم اسمه العنوان، وبتحفظ byte واحد."),
  ("This part lives in a free simulator, and the box we talk about lights up.", "الجزء ده بنعمله في simulator مجاني، والصندوق اللي بنتكلم عنه بينوّر."),
 ]),
 ("L16", "D", 16, "The program counter", [
  ("Level sixteen. A finger that points: the program counter.", "المستوى 16: صباع بيشاور: عداد البرنامج."),
  ("It holds the address of the next line, and counts up after every instruction.", "بيشيل عنوان السطر الجاي، وبيعد واحد بعد كل أمر."),
 ]),
 ("L17", "D", 17, "Output", [
  ("Level seventeen. A window: eight lights show the answer in binary.", "المستوى 17: شباك: 8 لمبات بيوروا الإجابة بالـ binary."),
  ("The output register keeps the number, even when the bus changes.", "ريجيستر الخرج بيحفظ الرقم، حتى لو الـ bus اتغير."),
 ]),
 ("L18", "D", 18, "BOSS: you are the brain", [
  ("Boss level! You are the brain.", "مستوى الـ BOSS! انت المخ."),
  ("Seven switches decide who talks and who listens on each tick.", "7 مفاتيح بيقرروا مين يتكلم ومين يسمع في كل دقة."),
  ("Tick one: the switches go into A. Twenty-eight. Tick two: into B. Fourteen.", "الدقة 1: المفاتيح تدخل A: 28. الدقة 2: تدخل B: 14."),
  ("Tick three: the sum goes into A. Tick four: A goes to the output. Forty-two!", "الدقة 3: المجموع يدخل A. الدقة 4: A يروح للخرج: 42!"),
  ("In a real computer, a control unit flips these switches for you. That is microcode.", "في الكومبيوتر الحقيقي، وحدة التحكم بتقلب المفاتيح دي بدالك. ودي اسمها microcode."),
 ]),
 ("L19", "D", 19, "The first program", [
  ("Level nineteen. Bit runs its first program.", "المستوى 19: Bit بيشغّل أول برنامج."),
  ("Load the number in flat fourteen. Add the number in flat fifteen. Show it. Stop.", "هات الرقم اللي في شقة 14. زوّد عليه اللي في شقة 15. اعرضه. اقف."),
  ("In the simulator, the whole computer runs it alone. And real people built it on breadboards: Ben Eater, Mazen Gomaa, and Hussein Elsherbini.",
   "في الـ simulator الكومبيوتر كله بيشغّله لوحده. وفي ناس بنوه بجد على بريد بورد: Ben Eater، Mazen Gomaa، Hussein Elsherbini."),
 ]),
 ("L20", "D", 20, "Decide & repeat", [
  ("Level twenty. Bit learns to decide, and to repeat.", "المستوى 20: Bit بيتعلم ياخد قرار، ويكرر."),
  ("A jump sends the program counter back. A conditional jump only jumps when a flag is on.", "الـ jump بيرجّع عداد البرنامج لورا. والـ jump المشروط بينط بس لو في flag منوّر."),
  ("Three times four: add four, three times, then stop by itself. Twelve.", "3 × 4: زوّد 4 تلات مرات، وبعدين يقف لوحده: 12."),
 ]),
 ("L21", "E", 21, "Words instead of zeros", [
  ("Level twenty-one. Tower of Words. Nobody likes writing zeros and ones.", "المستوى 21: برج الكلمات. محدش بيحب يكتب أصفار وواحايد."),
  ("So every instruction gets a short name: LDA, ADD, JMP. An assembler turns the names back into numbers.", "فكل أمر بياخد اسم قصير: LDA، ADD، JMP. والـ assembler بيرجّع الأسامي أرقام.",
   "So every instruction gets a short name: L D A, add, jump. An assembler turns the names back into numbers."),
 ]),
 ("L22", "E", 22, "A tower of languages", [
  ("Level twenty-two. A tower of languages. Each one is easier, and each one is translated into the one below.", "المستوى 22: برج اللغات. كل لغة أسهل، وكل لغة بتتترجم للي تحتها."),
  ("One line of Python can become many lines of assembly.", "سطر Python واحد ممكن يبقى أسطر كتير assembly."),
 ]),
 ("L23", "E", 23, "The 5 moves", [
  ("Level twenty-three. The five moves of every program.", "المستوى 23: الخمس حركات بتوع أي برنامج."),
  ("A variable is a flat in RAM. Math is the ALU. An if is a conditional jump. A loop is a jump back. And a function is a black box you can call again.",
   "الـ variable = شقة في الـ RAM. الحساب = الـ ALU. الـ if = jump مشروط. الـ loop = jump لورا. والـ function = صندوق أسود تناديه تاني."),
  ("With these five moves, you can write a guess-the-number game.", "وبالخمس حركات دول، تقدر تكتب لعبة «خمّن الرقم»."),
 ]),
 ("L24", "F", 24, "A number machine", [
  ("Level twenty-four. The Mind Lab. A function is a number machine.", "المستوى 24: معمل العقل. الـ function = ماكينة أرقام."),
  ("Put in one, get three. Put in two, get five. Put in ten, get twenty-one. Can you guess the rule?", "تدخّل 1 يطلع 3. تدخّل 2 يطلع 5. تدخّل 10 يطلع 21. تقدر تخمّن القاعدة؟"),
  ("Times two, plus one.", "اضرب في 2، وزوّد 1."),
 ]),
 ("L25", "F", 25, "A neuron", [
  ("Level twenty-five. Bit grows its first brain cell: a neuron.", "المستوى 25: Bit بيطلّع أول خلية مخ: النيورون."),
  ("Multiply each input by a weight, add them up, and fire if the sum is big enough.", "اضرب كل دخل في وزن، واجمعهم، واضرب نار لو المجموع كبير كفاية."),
  ("With weights of one, and a threshold of two, it fires only when both inputs are one. That is AND, again!", "بأوزان 1، وحد 2، مش بيضرب غير لو الدخلين 1. دي AND تاني!"),
  ("Our Adding Machine can run it by hand: the carry light is the neuron firing.", "وماكينة الجمع بتاعتنا تقدر تشغّله بالإيد: لمبة الشايل هي النيورون وهو بيضرب."),
 ]),
 ("L26", "F", 26, "Learning", [
  ("Level twenty-six. Bit learns from its mistakes.", "المستوى 26: Bit بيتعلم من غلطه."),
  ("Guess. Measure the mistake. Nudge the weights a little. Repeat.", "خمّن. قيس الغلطة. زق الأوزان سنة صغيرة. وكرر."),
  ("Step by step, the mistake gets smaller.", "خطوة بخطوة، الغلطة بتصغر."),
 ]),
 ("L27", "F", 27, "A picture is numbers", [
  ("Level twenty-seven. Bit opens its eyes. A picture is a grid of numbers.", "المستوى 27: Bit بيفتح عينيه. الصورة = جدول أرقام."),
  ("This handwritten digit is eight by eight pixels. Each pixel is just a number for how dark it is.", "الرقم المكتوب بالإيد ده 8 × 8 بكسل. وكل بكسل مجرد رقم: قد ايه غامق."),
 ]),
 ("L28", "F", 28, "Filters (CNN)", [
  ("Level twenty-eight. Filters, like in Photoshop.", "المستوى 28: فلاتر، زي الفوتوشوب."),
  ("A small grid of weights slides over the picture, and lights up where it finds an edge.", "شبكة أوزان صغيرة بتتحرك على الصورة، وبتنوّر مكان ما تلاقي حافة."),
  ("A convolutional network learns its own filters: for edges, curves and loops.", "والـ CNN بيتعلم الفلاتر بتاعته لوحده: للحواف، والمنحنيات، والدواير."),
 ]),
 ("L29", "F", 29, "FINAL BOSS", [
  ("Final boss! Bit reads your handwriting.", "الـ FINAL BOSS! Bit بيقرا خط ايدك."),
  ("A small neural network, trained on handwritten digits, looks at a digit it has never seen…", "شبكة عصبية صغيرة، اتدربت على أرقام مكتوبة بالإيد، بتبص على رقم عمرها ما شافته…"),
  ("@ANSWER", "@ANSWER"),
 ]),
 ("outro", "", None, "Computer From Scratch", [
  ("From sand, to a spark, to a machine that reads. Every layer is a black box you now understand.", "من الرمل، لشرارة، لماكينة بتقرا. وكل طبقة بقت صندوق أسود انت فاهمه."),
  ("Computer From Scratch. Thirty levels, this Ramadan.", "كومبيوتر من الصفر: 30 مستوى، في رمضان."),
 ]),
]
