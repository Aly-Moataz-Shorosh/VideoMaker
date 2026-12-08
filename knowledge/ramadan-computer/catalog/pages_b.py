"""Part D (the computer), E (programming), F (AI) + back pages."""
from svg import *
from kit import *
from pages_a import P, PAGES

BLUE = "#2D7FF9"


def mod(x, y, w, h, name, sub="", col=BLUE, fill="#DCEAFF"):
    return rect(x, y, w, h, fill, col, 2.5, 10) + text(x + w / 2, y + h / 2 + (0 if sub else 5), name, 13, INK, weight=800) + (text(x + w / 2, y + h / 2 + 18, sub, 10, SOFT) if sub else "")


def bus_fig():
    s = rect(20, 30, 520, 90, "#ffd23f", INK, 3, 18) + rect(20, 100, 520, 20, "#e0b000", INK, 0, 0)
    for i in range(8):
        x = 40 + i * 62
        on = i in (4, 5, 7)
        s += rect(x, 44, 48, 40, "#fff8d6" if not on else "#2D7FF9", INK, 2, 6) + text(x + 24, 70, "1" if on else "0", 16, "#fff" if on else SOFT, weight=800)
    s += circ(90, 126, 16, "#333", INK, 2) + circ(470, 126, 16, "#333", INK, 2)
    s += text(280, 18, "THE BUS: 8 seats = 8 wires = 1 byte", 13, INK, weight=800)
    return svg(560, 150, s)


@P("B13", uses=["B11", "B12", "B7"])
def b13():
    p173 = ["M (out en)", "N (out en)", "1Q", "2Q", "3Q", "4Q", "CLK", "GND", "G1 (load)", "G2 (load)", "4D", "3D", "2D", "1D", "CLR", "VCC"]
    p245 = ["DIR", "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "GND", "B8", "B7", "B6", "B5", "B4", "B3", "B2", "B1", "OE", "VCC"]
    return f"""
{blackbox_card("B13")}
<p class="lead">A <b>register</b> = 8 flip-flops side by side: it saves one byte when you say <b>“load”</b> and the clock ticks.
All registers talk over one shared road of 8 wires: the <b>bus</b>. Only <b>one</b> part may talk on the bus at a time.</p>
{fig(bus_fig())}
{two(fig(dip(16, "74LS173 · 4-bit register", p173), "Two of these = one 8-bit register."), fig(dip(20, "74LS245 · bus gate", p245), "It connects a register to the bus, or cuts it off."))}
{two(box("plain", "Three states", "A normal output is 0 or 1. A <b>tri-state</b> output has a third mood: <b>disconnected</b> (like it is not there). That is how 6 parts share one bus without fighting."),
 steps([("", "Build register A: two 74LS173 + 8 LEDs to see what is inside."), ("", "Inputs from the bus, outputs to a 74LS245 → bus."), ("", "Same for register B and the Instruction register (IR).")], 1))}
{two(word("Bus", "From Latin <i>omnibus</i>: “for everyone”. One road that everybody rides.", "أتوبيس: طريق واحد الكل بيركبه، بس واحد بس اللي يتكلم في نفس الوقت."),
 masri("الريجيستر = درج صغير بيحفظ رقم واحد. والبص = الأتوبيس اللي بينقل الأرقام بين الأدراج. القاعدة الذهبية: واحد بس يحط رقم على البص، والباقي يسمعوا. لو اتنين اتكلموا مع بعض = لخبطة وسخونية."))}
"""


def alu_fig():
    s = mod(20, 20, 150, 60, "Register A", "74LS173 ×2") + mod(20, 170, 150, 60, "Register B", "74LS173 ×2")
    s += mod(260, 170, 120, 60, "XOR ×8", "flip if SUB", "#14A660", "#DDF5E8")
    s += mod(260, 70, 150, 70, "ADDER", "74LS283 ×2", "#14A660", "#DDF5E8")
    s += arrow(170, 50, 258, 90) + arrow(170, 200, 258, 200) + arrow(320, 170, 320, 142)
    s += arrow(410, 105, 470, 105) + mod(470, 75, 110, 60, "to the bus", "74LS245")
    s += text(320, 268, "SUB line → also the carry-in (+1)", 11, "#e23b3b", weight=700) + line(380, 240, 380, 258, "#e23b3b", 2)
    s += mod(470, 170, 110, 60, "Flags", "Z = zero? C = carry?", "#F26B1D", "#FFE6D6") + arrow(400, 140, 470, 190, "#F26B1D")
    return svg(600, 280, s)


@P("B14", uses=["B9", "B10", "B13"])
def b14():
    return f"""
{blackbox_card("B14")}
<p class="lead">The <b>ALU</b> is the calculator of the computer. It always looks at register A and register B and shows <b>A+B</b>, or <b>A−B</b> when the SUB line is on.
It also raises two little <b>flags</b>: “the answer is zero” and “there was a carry”.</p>
{fig(alu_fig())}
{two(convince("Put 7 in A and 3 in B (with switches). See <b>10</b> on the ALU lights. Flip SUB: <b>4</b>. Put 3 and 3, SUB: zero, and the Z flag lights up."),
 word("ALU", "<b>A</b>rithmetic <b>L</b>ogic <b>U</b>nit.", "وحدة الحساب والمنطق: الآلة الحاسبة اللي جوه."))}
{two(questions(why="Why keep flags? So the computer can later <b>decide</b>: “if the answer was zero, jump…” (Box 20).", lost="Nothing new here! It is Box 9 (adder) + Box 10 (subtract trick) + Box 13 (registers & bus) joined together."),
 masri("الـ ALU مش صندوق جديد في الحقيقة: هو تجميعة صناديق قفلناها قبل كده. وده جمال الطريقة: الحاجات الكبيرة بتطلع من حاجات صغيرة فهمناها."))}
"""


def ram_fig():
    s = ""
    vals = ["0001 1110", "0010 1111", "1110 0000", "1111 0000"] + ["…"] * 9 + ["", "0001 1100", "0000 1110"]
    for i in range(16):
        y = 10 + (15 - i) * 17
        s += rect(150, y, 170, 15, "#DCEAFF" if i < 4 or i > 13 else "#f4f6fa", BLUE, 1.2, 3)
        s += text(140, y + 12, f"#{i:>2}  {i:04b}", 10, SOFT, "end", 700) + text(235, y + 12, vals[i], 10, INK, weight=700)
    s += f'<path d="M140,4 L235,-30 L330,4" fill="none" stroke="{INK}" stroke-width="2"/>'
    s += text(400, 120, "16 flats,", 13, anchor="start", weight=800) + text(400, 140, "each holds 1 byte", 13, anchor="start") + text(400, 175, "address = flat number", 12, BLUE, "start", 700)
    return svg(560, 290, f'<g transform="translate(0,20)">{s}</g>')


@P("B15", uses=["B13", "B7"])
def b15():
    return f"""
{blackbox_card("B15")}
<p class="lead">Registers hold 1 number each. To hold a <b>program</b> we need many numbers: <b>RAM</b>. Think of a building with 16 flats.
Each flat has a number (the <b>address</b>) and holds one byte. Give an address → get what is inside.</p>
{fig(ram_fig(), "Our RAM: 16 addresses × 8 bits. (The first 4 lines are a real program, see Box 19.)")}
{two(box("plain", "The parts", "<b>MAR</b> (Memory Address Register): holds which flat we want (74LS173).<br><b>RAM</b>: two 74189 chips (16 × 4 bits each).<br><b>Program mode</b>: two 74LS157 let you pick the address and data with <b>DIP switches</b>, by hand."),
 convince("Set address 0101 on the switches, data 0010 1010, press <b>write</b>. Go to another address and come back: it is still <b>42</b>."))}
{two(word("RAM", "<b>R</b>andom <b>A</b>ccess <b>M</b>emory: you can jump to any flat directly, in any order.", "ذاكرة وصول عشوائي: تروح لأي شقة على طول، من غير ما تعدي على اللي قبلها."),
 masri("⚠️ الشيب 74189 بيطلّع البيانات مقلوبة (0 بدل 1)، فبنحط بعده بوابات NOT (74LS04). ولو ملقتهوش في مصر، في بديل بس التصميم بيتغير شوية: قولّي الأول."))}
"""


@P("B16", uses=["B12", "B13", "B7"])
def b16():
    s = ""
    for i, t in enumerate(["step 0", "step 1", "step 2", "step 3"]):
        s += rect(20 + i * 130, 30, 110, 60, "#DCEAFF", BLUE, 2.5, 10) + text(75 + i * 130, 66, t, 14, weight=800)
        if i < 3:
            s += arrow(132 + i * 130, 60, 148 + i * 130, 60)
    s += f'<path d="M490,95 Q260,170 60,95" fill="none" stroke="#e23b3b" stroke-width="2.5" stroke-dasharray="6 5"/>' + text(275, 150, "JUMP: load a new number (Box 20)", 12, "#e23b3b", weight=700)
    return f"""
{blackbox_card("B16")}
<p class="lead">A program is a list of instructions in RAM: 0, 1, 2, 3… Something must remember <b>“where are we in the recipe?”</b> That is the <b>program counter</b>: a counter that adds 1 after each instruction.</p>
{fig(svg(560, 170, s))}
{two(fig(dip(16, "74LS161 · 4-bit counter", ["CLR", "CLK", "A", "B", "C", "D", "ENP", "GND", "LOAD", "ENT", "QD", "QC", "QB", "QA", "RCO", "VCC"])),
 box("plain", "3 control lines", "<b>CE</b> count enable: go to the next step.<br><b>CO</b> counter out: put my number on the bus.<br><b>J</b> jump: take a new number from the bus."), "1.2fr 1fr")}
{two(convince("Clock on, CE on: 4 LEDs count 0000, 0001, 0010… up to 1111 and back to 0. Watch binary counting live."),
 masri("عداد البرنامج زي صباعك وانت بتقرا وصفة أكل: بيشاور على السطر اللي عليه الدور. بعد كل سطر بينزل للي بعده. والـ jump = تنط بصباعك لسطر تاني."))}
{word("Program", "From Greek: “written before” (a plan written in advance).", "برنامج: خطة مكتوبة قبل التنفيذ.")}
"""


def segs_fig():
    digs = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcfgd"}
    s = ""
    for i, (k, on) in enumerate(digs.items()):
        s += f'<g transform="translate({10+i*58},10) scale(.7)">{seven_seg(on)}</g>'
    return svg(590, 95, s)


@P("B17", uses=["B7", "B13", "B12"])
def b17():
    return f"""
{blackbox_card("B17")}
<p class="lead">Reading 0010 1010 is hard for people. We want to see <b>42</b>. A <b>7-segment display</b> draws digits with 7 little bars (a–g).</p>
{fig(segs_fig(), "Each digit = which of the 7 bars are on.")}
{two(box("plain", "The clever part: a table in a chip", "An <b>EEPROM</b> is memory you can write once and it keeps it without power. We fill it like a <b>table</b>: address = the number, data = which bars to light. Number in → picture out. This is our first “software” living inside hardware!"),
 truth(["number", "bars (gfedcba)"], [[0, "0111111"], [1, "0000110"], [2, "1011011"], [3, "1001111"], ["…", "…"]]))}
{two(parts([("seg","7-segment (common cathode)",4),("eeprom","28C16 EEPROM",1),("555","555 (fast scan)",1),("chip","74LS107, 74LS139",2),("chip","74LS273 (output register)",1)]),
 masri("الـ 4 أرقام مش بينوروا مع بعض: بننوّر رقم رقم بسرعة جدا (الـ 555 + 74LS107 + 74LS139)، وعينك بتشوفهم منورين كلهم. وعلشان نكتب الجدول في الـ EEPROM هنستخدم Arduino Nano كمبرمج."))}
{word("Lookup table", "Instead of calculating, just <b>look up</b> the answer in a table.", "جدول بتدور فيه على الإجابة بدل ما تحسبها: زي جدول الضرب.")}
"""


def fde_fig():
    s = ""
    for i, (t, d, col) in enumerate((("FETCH", "bring the instruction from RAM", BLUE), ("DECODE", "what does it mean?", "#8B5CF6"), ("EXECUTE", "do the small steps", "#14A660"))):
        x = 20 + i * 195
        s += rect(x, 20, 170, 80, col, INK, 2.5, 40) + text(x + 85, 58, t, 16, "#fff", weight=800) + text(x + 85, 80, d, 10, "#fff")
        if i < 2:
            s += arrow(x + 172, 60, x + 193, 60)
    s += f'<path d="M500,102 Q300,170 100,102" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 5"/>' + text(300, 160, "again, forever", 12, weight=700)
    return svg(600, 175, s)


@P("B18", uses=["B13", "B15", "B16", "B17"])
def b18():
    rows = [["fetch 1", "CO · MI", "counter → address"], ["fetch 2", "RO · II · CE", "RAM → instruction register, count +1"],
            ["LDA 1", "IO · MI", "address part → MAR"], ["LDA 2", "RO · AI", "RAM → register A"],
            ["ADD 2", "RO · BI", "RAM → register B"], ["ADD 3", "EO · AI · FI", "sum → A, save flags"]]
    return f"""
{blackbox_card("B18")}
<p class="lead">An instruction like <b>ADD 15</b> is not one action. It is a small <b>recipe</b> of switch moves: “RAM, talk! Register B, listen!”
The <b>control unit</b> turns each instruction into these tiny steps, one per clock tick.</p>
{fig(fde_fig())}
{two(truth(["step", "lines ON", "what happens"], rows),
 box("plain", "How", "The top 4 bits of the instruction (the <b>opcode</b>) + a step counter (74LS161 + 74LS138) make an address. Two <b>EEPROMs</b> hold the table: for this instruction at this step, which control lines are on. This table is called <b>microcode</b>."), "1.5fr 1fr")}
{two(box("plain", "The 16 control lines", "HLT halt · MI MAR in · RI RAM in · RO RAM out · IO instr out · II instr in · AI A in · AO A out · EO sum out · SU subtract · BI B in · OI output in · CE count · CO counter out · J jump · FI flags in"),
 masri("وحدة التحكم = المايسترو. الأمر «اجمع» بيتكسر لخطوات صغيرة: «يا RAM اتكلمي، يا B اسمع، يا ALU طلّع النتيجة، يا A احفظ». وكل التفاصيل دي محفوظة في جدول جوه EEPROM. ده أهم صندوق في الكومبيوتر، وأصعبهم: خد وقتك."))}
{word("Instruction / Opcode", "Operation code: the number that says which operation.", "كود العملية: رقم معناه «اجمع» أو «اطرح» أو «نط».")}
"""


def computer_fig():
    s = rect(285, 10, 30, 330, "#ffd23f", INK, 2.5, 6) + text(300, 360, "BUS", 12, weight=800)
    left = [("Clock", "B12"), ("Program counter", "B16"), ("MAR", "B15"), ("RAM", "B15"), ("Instruction reg.", "B13"), ("Control unit", "B18")]
    right = [("Register A", "B13"), ("ALU + flags", "B14"), ("Register B", "B13"), ("Output", "B17"), ("Display", "B17")]
    for i, (n, b) in enumerate(left):
        y = 15 + i * 55
        s += mod(40, y, 200, 44, n, f"Box {BOXES[b][0]} · p.{PAGE_OF.get(b,'?')}") + line(240, y + 22, 285, y + 22, INK, 2)
    for i, (n, b) in enumerate(right):
        y = 15 + i * 62
        s += mod(360, y, 200, 46, n, f"Box {BOXES[b][0]} · p.{PAGE_OF.get(b,'?')}") + line(315, y + 23, 360, y + 23, INK, 2)
    return svg(600, 370, s)


@P("B19", uses=["B13", "B14", "B15", "B16", "B17", "B18", "B12"])
def b19():
    prog = [["0", "LDA 14", "0001 1110", "A ← RAM[14]"], ["1", "ADD 15", "0010 1111", "A ← A + RAM[15]"], ["2", "OUT", "1110 0000", "show A"], ["3", "HLT", "1111 0000", "stop"],
            ["14", "28", "0001 1100", "data"], ["15", "14", "0000 1110", "data"]]
    return f"""
{blackbox_card("B19")}
{fig(computer_fig(), "Every closed box, sitting on the bus. That is the whole computer.", w="82%")}
{two(truth(["addr", "instruction", "switches", "meaning"], prog),
 steps([("", "Program mode. For each line: set address + data switches, press <b>write</b>."), ("", "Run mode, press <b>reset</b>, start the clock."), ("", "Watch: the display says <b>42</b>. 🎉")], 1), "1.45fr 1fr")}
{two(box("plain", "🐞 Tester's checklist", "1. Power + ground on every chip?<br>2. Step <b>one tick</b> at a time.<br>3. At each step: which LEDs <b>should</b> be on? Which are?<br>4. First difference = the bug is in that module.<br>5. Fix one thing, test again."),
 masri("أول تشغيل نادرا ما بيشتغل من أول مرة، وده طبيعي جدا. هنا عقلية الـ QC بتاعتك هي البطل: خطوة خطوة، تقارن المتوقع بالحقيقي، وأول اختلاف هو مكان الغلطة. المشكلة تقريبا دايما سلكة واحدة."))}
{word("Debug", "Remove the <b>bug</b>. Engineers used “bug” for faults long before computers.", "تشيل «الحشرة» = الغلطة. ⚠️ قصة الحشرة الحقيقية في الكومبيوتر محتاجة مصدر قبل ما تتقال.")}
"""


@P("B20", uses=["B19", "B14", "B16"])
def b20():
    mult = [["0", "LDA 14", "A ← product"], ["1", "ADD 13", "+ x"], ["2", "STA 14", "save product"], ["3", "LDA 12", "A ← y"], ["4", "SUB 15", "y − 1"], ["5", "STA 12", "save y"],
            ["6", "JZ 8", "y = 0? → go to 8"], ["7", "JMP 0", "again"], ["8", "LDA 14", ""], ["9", "OUT", "show 12"], ["10", "HLT", "stop"],
            ["12", "4", "y"], ["13", "3", "x"], ["14", "0", "product"], ["15", "1", "one"]]
    return f"""
{blackbox_card("B20")}
<p class="lead">So far the computer follows the list from top to bottom. The magic word is <b>JUMP</b>: go to another line.
<b>JZ</b> jumps only if the Zero flag is on. <b>JC</b> only if Carry is on. Now the computer can <b>decide</b> and <b>repeat</b>.</p>
{two(truth(["code", "name", "does"], [["0000", "NOP", "nothing"], ["0001", "LDA a", "A ← RAM[a]"], ["0010", "ADD a", "A ← A + RAM[a]"], ["0011", "SUB a", "A ← A − RAM[a]"], ["0100", "STA a", "RAM[a] ← A"], ["0101", "LDI n", "A ← n"], ["0110", "JMP a", "go to a"], ["0111", "JC a", "go if carry"], ["1000", "JZ a", "go if zero"], ["1110", "OUT", "show A"], ["1111", "HLT", "stop"]]),
 truth(["addr", "code", "note"], mult) + '<div class="cap">3 × 4: our computer has no multiply… so it <b>adds 3, four times</b>.</div>', "1fr 1.1fr")}
{two(convince("Run it step by step. Watch y go 4, 3, 2, 1, 0 and the product go 3, 6, 9, <b>12</b>. A loop!"),
 masri("الكومبيوتر بتاعنا مش بيعرف يضرب! فعلمناه يضرب بالجمع المتكرر. افتكر الحتة دي كويس: الذكاء الاصطناعي في الآخر بيعمل ضرب وجمع… ملايين المرات."))}
{tip("With jumps + flags, this tiny machine can (with enough memory and time) compute anything a big computer can. Scientists call this <b>Turing complete</b>.", "wow")}
"""

# =====================================================================
# PART E — PROGRAMMING
# =====================================================================


@P("B21", uses=["B20"])
def b21():
    return f"""
{blackbox_card("B21")}
<p class="lead">Typing <b>0010 1111</b> is painful. Let us give each opcode a short <b>word</b>: ADD, SUB, JMP… That is <b>assembly language</b>.
A program called an <b>assembler</b> turns the words back into numbers.</p>
{two(truth(["you write", "machine reads"], [["LDA 14", "0001 1110"], ["ADD 15", "0010 1111"], ["OUT", "1110 0000"], ["HLT", "1111 0000"]]),
 steps([("", "Find the word in the table (Box 20): ADD = <b>0010</b>."), ("", "Write the address in binary: 15 = <b>1111</b>."), ("", "Glue them: <b>0010 1111</b>. You are a human assembler!")], 1))}
{two(convince("Write the multiply program (Box 20) in words first, then translate it by hand. Then flip the switches. Same program, but now you can <b>read</b> it."),
 word("Assembly", "To <b>assemble</b>: put parts together into one thing.", "تجميع: بنجمّع الأمر من كلمة + عنوان."))}
{masri("لغة الآلة = أرقام بس، والكومبيوتر مش بيفهم غيرها. الأسمبلي = نفس الأوامر بالظبط بس بكلمات علشان احنا نفتكرها. مفيش ولا أمر جديد: بس اتغير الشكل علشان يناسب الإنسان. ده كمان صندوق أسود: الكلمة بتدخل، الرقم بيطلع.")}
"""


def stairs():
    steps_ = [("Electricity", "#F5A300"), ("Gates", "#F26B1D"), ("Machine code", BLUE), ("Assembly", "#8B5CF6"), ("C", "#8B5CF6"), ("Python", "#8B5CF6"), ("AI", "#E8366F")]
    s = ""
    for i, (t, c) in enumerate(steps_):
        x = 20 + i * 82
        y = 220 - i * 30
        s += rect(x, y, 82, 240 - y, c, INK, 2, 4) + text(x + 41, y + 20, t, 11, "#fff", weight=800)
    s += mascot_inline()
    return svg(620, 250, s)


def mascot_inline():
    return ""


@P("B22", uses=["B21"])
def b22():
    return f"""
{blackbox_card("B22")}
<p class="lead">Each language is a black box standing on the one below it. Higher = closer to people, more words, less work for you.
Lower = closer to the wires.</p>
{fig(stairs(), "The ladder of languages.")}
{two(box("code", "Same idea, 3 languages", "<pre>; assembly          // C              # Python\nLDA 14              a = 28;          a = 28\nADD 15              a = a + 14;      a = a + 14\nOUT                 print(a);        print(a)</pre>"),
 box("plain", "Two kinds of translators", "<b>Compiler</b>: translates the whole program first, then runs it (C).<br><b>Interpreter</b>: reads and runs line by line (Python)."))}
{two(questions(why="Why so many languages? Each one is good at something: speed, ease, phones, the web, AI…", what="“High level” = far from the wires, close to human words."),
 masri("كل لغة برمجة في الآخر بتتترجم لأرقام زي اللي كتبناها بإيدينا على المفاتيح. يعني بايثون مش سحر: تحتها أسمبلي، وتحتها بوابات، وتحتها ترانزستورات، وتحتها رمل وكهربا."))}
"""


@P("B23", uses=["B22", "B15", "B20"])
def b23():
    code = """OPS = {"NOP": 0, "LDA": 1, "ADD": 2, "SUB": 3, "STA": 4, "LDI": 5,
       "JMP": 6, "JC": 7, "JZ": 8, "OUT": 14, "HLT": 15}

def assemble(lines):
    out = []
    for line in lines:
        parts = line.split()
        if parts[0].isdigit():          # plain data, like "28"
            out.append(int(parts[0]))
            continue
        op = OPS[parts[0]]
        arg = int(parts[1]) if len(parts) > 1 else 0
        out.append(op * 16 + arg)       # opcode in the top 4 bits
    return [format(b, "08b") for b in out]

print(assemble(["LDA 14", "ADD 15", "OUT", "HLT"]))"""
    return f"""
{blackbox_card("B23")}
<p class="lead">Python reads almost like English. And every idea in it is something we <b>already built</b>:</p>
{truth(["Python", "what it really is", "built in"], [["x = 5", "a flat in RAM holds 5", "Box 15"], ["x + y", "the adder", "Box 9"], ["if x == 0:", "a jump if the Zero flag is on", "Box 20"], ["while …:", "a jump back up", "Box 20"], ["def f(x):", "a black box: in → out!", "the whole method"]])}
{box("code", "Build it: an assembler for OUR computer, in Python", f"<pre>{code}</pre>")}
{two(convince("Run it. It prints the same 0s and 1s you flipped by hand in Box 19. Now a big computer writes programs for our little computer."),
 word("Algorithm", "From the name of the Muslim scholar <b>al-Khwārizmī</b> (9th century).", "الخوارزمية: من اسم الخوارزمي. ⚠️ نتأكد بمصدر قبل الفيديو."))}
{masri("دي أحلى لحظة: لغة عالية (بايثون) بتكتب لغة الآلة لكومبيوتر احنا بنيناه بإيدينا. الدايرة اتقفلت. والـ function في بايثون = صندوق أسود بالظبط: بيدخله حاجة ويطلع حاجة، ومحدش محتاج يشوف جواه.")}
"""

# =====================================================================
# PART F — AI
# =====================================================================


def machine_fig():
    s = f'<path d="M60,20 L140,20 L120,60 L80,60 Z" fill="#FFE0EA" stroke="{INK}" stroke-width="2.5"/>' + text(100, 15, "3", 18, "#E8366F", weight=800)
    s += rect(50, 60, 100, 70, "#E8366F", INK, 2.5, 10) + text(100, 100, "× 2 + 1", 16, "#fff", weight=800)
    s += arrow(100, 132, 100, 165) + text(100, 188, "7", 20, "#E8366F", weight=800)
    # graph
    s += line(230, 180, 470, 180) + line(240, 190, 240, 20)
    s += line(240, 165, 440, 35, "#E8366F", 3)
    for xv in range(0, 5):
        s += dot(240 + xv * 45, 165 - xv * 2 * 13, "#E8366F")
    s += text(470, 198, "x", 12) + text(228, 20, "y", 12) + text(350, 60, "y = w·x + b", 14, "#E8366F", weight=800)
    return svg(500, 205, s)


@P("B24", uses=["B9", "B20", "B23"])
def b24():
    return f"""
{blackbox_card("B24")}
<p class="lead">From 1 + 1 to the heart of AI, in 3 steps: <b>adding</b> → <b>multiplying</b> (adding many times, Box 20) → a <b>function</b>: a machine that turns a number into another number by a rule.</p>
{fig(machine_fig(), "A function machine, and its picture: a straight line.")}
{two(convince("Game: I put in 1 → 3, 2 → 5, 3 → 7. What is the rule? (× 2 + 1). You just <b>learned a rule from examples</b>. That is exactly what AI does."),
 box("plain", "Two magic numbers", "<b>w</b> (weight): how much x matters. Steeper line.<br><b>b</b> (bias): where the line starts.<br>Change w and b → change the rule."))}
{two(word("Function", "From Latin <i>functio</i>: doing a job.", "دالّة: آلة بتعمل وظيفة واحدة: رقم داخل، رقم خارج."),
 masri("الدالة = صندوق أسود بالظبط بس بالأرقام. والذكاء الاصطناعي كله في الآخر = دالة ضخمة جدا فيها ملايين الأوزان (w). واحنا مش بنكتب الأوزان دي بإيدينا: الآلة بتدور عليها لوحدها من الأمثلة."))}
"""


def neuron_fig():
    s = circ(60, 50, 24, "#fff", INK, 2.5) + text(60, 56, "x₁", 15, weight=800) + circ(60, 150, 24, "#fff", INK, 2.5) + text(60, 156, "x₂", 15, weight=800)
    s += line(84, 55, 236, 95, "#E8366F", 4) + line(84, 145, 236, 105, "#E8366F", 4)
    s += text(150, 62, "× w₁", 13, "#E8366F", weight=800) + text(150, 150, "× w₂", 13, "#E8366F", weight=800)
    s += circ(270, 100, 38, "#E8366F", INK, 2.5) + text(270, 98, "Σ", 22, "#fff", weight=800) + text(270, 118, "add", 10, "#fff")
    s += arrow(308, 100, 360, 100) + rect(362, 76, 110, 48, "#FFE0EA", INK, 2.5, 10) + text(417, 98, "≥ threshold?", 11, weight=700) + text(417, 114, "→ 1 else 0", 11)
    s += arrow(472, 100, 510, 100) + text(530, 106, "out", 13, weight=800)
    return svg(560, 200, s)


@P("B25", uses=["B24", "B6", "B20"])
def b25():
    prog = [["0", "LDA 13", "A ← x₁"], ["1", "ADD 14", "+ x₂"], ["2", "SUB 15", "− threshold"], ["3", "JC 7", "≥ 0 ? fire!"], ["4", "LDI 0", ""], ["5", "OUT", "show 0"], ["6", "HLT", ""], ["7", "LDI 1", ""], ["8", "OUT", "show 1"], ["9", "HLT", ""], ["13–15", "x₁, x₂, 2", "inputs + threshold"]]
    return [f"""
{blackbox_card("B25")}
<p class="lead">A <b>neuron</b> takes some numbers, multiplies each by its <b>weight</b>, adds everything, and says <b>1</b> if the total is big enough.
Wait… that is a <b>logic gate</b> that has knobs!</p>
{fig(neuron_fig())}
{two(truth(["x₁", "x₂", "sum (w=1,1)", "≥ 2 ?"], [[0, 0, 0, 0], [0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 2, 1]]) + '<div class="gname">= AND (Box 6!)</div><div class="cap">Change the threshold to 1 and the same neuron becomes OR.</div>',
 questions(lost="Can one neuron do XOR (Box 6)? Try. You can't! XOR needs <b>two layers</b> of neurons. That is why networks are “deep”.") +
 word("Neuron", "Named after the nerve cells in our brain (Greek <i>neuron</i>: nerve).", "خلية عصبية: اسمها من خلايا المخ، بس هي في الآخر ضرب وجمع ومقارنة."))}
""", f"""
<h3>Run a neuron on the computer we built</h3>
{two(truth(["addr", "code", "note"], prog) + '<div class="cap">JC jumps when A − 2 did not go below zero (the carry flag stays on).</div>',
 convince("Put x₁ = 1, x₂ = 1 in addresses 13 and 14. Run: the display shows <b>1</b>. Change one of them to 0: <b>0</b>. Your breadboard computer just ran a tiny piece of AI.") +
 box("convince", "🧩 Your turn", "Give x₁ a weight of <b>2</b>: our computer can't multiply… so add x₁ <b>twice</b> (like Box 20). Now x₁ alone is enough to fire!"), "1fr 1fr")}
{masri("الخلية العصبية = بوابة منطقية بس بمفاتيح (الأوزان). بدل ما نبني بوابة AND بالأسلاك، بنختار أرقام. ولو غيرنا الأرقام بقت OR. يعني «التعلم» = إننا نلاقي الأرقام الصح. والحلو إن الكومبيوتر اللي بنيناه بإيدينا يقدر يشغّلها.")}
"""]


def hill_fig():
    s = f'<path d="M20,40 Q150,260 300,180 Q420,120 560,60" fill="#FFE0EA" stroke="{INK}" stroke-width="3"/>'
    pts = [(60, 95), (100, 140), (140, 168), (180, 182)]
    for i, (x, y) in enumerate(pts):
        s += circ(x, y - 12, 10, "#E8366F" if i == len(pts) - 1 else "#f7a8bf", INK, 2)
        if i < len(pts) - 1:
            s += arrow(x + 8, y - 12, pts[i + 1][0] - 10, pts[i + 1][1] - 14, INK, 2)
    s += text(400, 40, "fog: you only feel the slope", 13, SOFT, weight=700) + text(190, 235, "lowest mistake", 13, "#E8366F", weight=800)
    s += text(40, 230, "← weight →", 12, SOFT)
    return svg(580, 250, s)


@P("B26", uses=["B25", "B24"])
def b26():
    code = """w1, w2, t = 0.0, 0.0, 0.5            # start with random-ish knobs
data = [((0,0),0), ((0,1),0), ((1,0),0), ((1,1),1)]   # teach AND
for round in range(20):
    for (x1, x2), target in data:
        out = 1 if x1*w1 + x2*w2 >= t else 0
        error = target - out            # +1, 0 or -1
        w1 += 0.1 * error * x1          # nudge the knobs
        w2 += 0.1 * error * x2
        t  -= 0.1 * error
print(w1, w2, t)"""
    return f"""
{blackbox_card("B26")}
<p class="lead">How do we find the right weights? We don't. The machine <b>guesses</b>, checks the <b>mistake</b>, and nudges the weights a little. Again and again.
It is like walking <b>down a hill in fog</b>: you can't see the bottom, but you feel which way is down.</p>
{fig(hill_fig(), "Gradient descent: small steps downhill = smaller mistake each time.", w="85%")}
{box("code", "Teach one neuron the AND gate (Python)", f"<pre>{code}</pre>")}
{two(convince("Run it and print the error each round: 3 mistakes… 2… 1… <b>0</b>. Nobody told it “AND”. It learned from 4 examples."),
 masri("التعلم = غلطة ← تعديل صغير ← غلطة أصغر. الـ slope (الميل) بيقولك ترجع الوزن لورا ولا لقدام. وفي الشبكات الكبيرة الغلطة بتترجع من الآخر للأول وتتوزع على كل الأوزان: ده اسمه backpropagation."))}
{two(word("Gradient", "From Latin <i>gradus</i>: a step. How steep the hill is.", "انحدار/ميل: الأرض نازلة ناحية فين وقد ايه."),
 questions(why="Why small steps? Big steps can jump over the bottom of the hill and never land."))}
"""


def pixel_fig():
    import random
    seven = ["000000000000", "011111111110", "011111111110", "000000011100", "000000111000", "000000110000",
             "000001110000", "000001100000", "000011100000", "000011000000", "000011000000", "000000000000"]
    s = ""
    for r, row in enumerate(seven):
        for c, v in enumerate(row):
            g = 235 if v == "1" else 20
            s += f'<rect x="{10+c*18}" y="{10+r*18}" width="17" height="17" fill="rgb({g},{g},{g})"/>'
    s += arrow(240, 118, 290, 118, "#E8366F", 3)
    for r, row in enumerate(seven[1:8]):
        s += text(300, 40 + r * 22, " ".join("255" if v == "1" else " 0 " for v in row[3:9]), 12, INK, "start", family="Consolas,monospace")
    return svg(560, 230, s)


@P("B27", uses=["B7", "B24"])
def b27():
    return f"""
{blackbox_card("B27")}
<p class="lead">Zoom into any photo until you see squares: <b>pixels</b>. Each pixel is just a number: 0 = black, 255 = white.
So a picture is a <b>table of numbers</b>, and numbers are what our neurons eat.</p>
{fig(pixel_fig(), "A hand-written 7, as light and as numbers.")}
{two(box("plain", "MNIST: the famous digit set", "70,000 small pictures of hand-written digits, each 28 × 28 pixels = <b>784 numbers</b>. Each one has its answer (0–9). It is the “hello world” of AI."),
 box("plain", "A first network", "784 inputs → 64 neurons → 10 outputs (one per digit). The biggest output wins. Train it with Box 26's idea. It gets most digits right!"))}
{two(convince("Open any image in Photoshop, zoom 3200%, and use the colour picker on one square: it shows a number. You have been editing numbers your whole life."),
 masri("الصورة عند الكومبيوتر = جدول أرقام. كل مربع صغير = رقم من 0 لـ 255. فلما الآلة «بتشوف» صورة، هي في الحقيقة بتقرا جدول. وده بيخلي كل اللي اتعلمناه عن الدوال والأوزان ينفع على الصور."))}
{word("Pixel", "<b>Pic</b>ture <b>el</b>ement: the smallest piece of a picture.", "بكسل: أصغر حتة في الصورة.")}
"""


def conv_fig():
    img = [[0, 0, 0, 9, 9, 9], [0, 0, 0, 9, 9, 9], [0, 0, 0, 9, 9, 9], [0, 0, 0, 9, 9, 9], [0, 0, 0, 9, 9, 9]]
    k = [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]
    s = ""
    for r in range(5):
        for c in range(6):
            v = img[r][c]
            s += rect(10 + c * 30, 20 + r * 30, 30, 30, "#fff" if v else "#333", "#999", 1, 0) + text(25 + c * 30, 40 + r * 30, str(v), 11, "#333" if v else "#fff")
    s += rect(70, 20, 90, 90, "none", "#E8366F", 4, 2)
    s += text(100, 175, "image", 12, weight=700) + text(250, 90, "×", 26, weight=800)
    for r in range(3):
        for c in range(3):
            s += rect(280 + c * 30, 35 + r * 30, 30, 30, "#FFE0EA", "#E8366F", 1.5, 0) + text(295 + c * 30, 55 + r * 30, str(k[r][c]), 12, weight=800)
    s += text(325, 145, "kernel (edge finder)", 11, "#E8366F", weight=700) + text(395, 90, "=", 26, weight=800)
    out = [[0, 27, 27, 0], [0, 27, 27, 0], [0, 27, 27, 0]]
    for r in range(3):
        for c in range(4):
            v = out[r][c]
            s += rect(420 + c * 30, 35 + r * 30, 30, 30, "#ffd23f" if v else "#fff", "#999", 1, 0) + text(435 + c * 30, 55 + r * 30, str(v), 11)
    s += text(480, 145, "the edge lights up!", 11, "#F26B1D", weight=800)
    return svg(560, 185, s)


@P("B28", uses=["B27", "B25", "B26"])
def b28():
    code = """model = nn.Sequential(
    nn.Conv2d(1, 8, 3), nn.ReLU(), nn.MaxPool2d(2),   # 28→26→13
    nn.Conv2d(8, 16, 3), nn.ReLU(), nn.MaxPool2d(2),  # 13→11→5
    nn.Flatten(), nn.Linear(16 * 5 * 5, 10))          # 10 digits"""
    return f"""
{blackbox_card("B28")}
<p class="lead">You know Photoshop filters like <b>emboss</b> or <b>find edges</b>? They slide a tiny grid of numbers (a <b>kernel</b>) over the image. That is a <b>convolution</b>.
A <b>CNN</b> is a network that <b>learns its own filters</b>: first edges, then curves, then whole digits.</p>
{fig(conv_fig(), "Multiply the 3×3 window by the kernel, add it up, write one number. Slide. Repeat.")}
{two(box("plain", "The layers", "<b>Convolution</b>: find small patterns.<br><b>ReLU</b>: keep the positive, drop the rest.<br><b>Pooling</b>: shrink the picture, keep the strongest.<br><b>Dense</b>: the final neurons vote 0–9."),
 buy("We built neurons and learning by hand. Now we close that box and use <b>PyTorch</b>, a free library that does the same math, very fast.") ) }
{box("code", "A small CNN in PyTorch", f"<pre>{code}</pre>")}
{two(word("Convolution", "From Latin <i>convolvere</i>: to roll together.", "التفاف/لف: الشبكة بتلف بالفلتر على الصورة كلها."),
 masri("الـ CNN = فلاتر فوتوشوب بتتعلم لوحدها. احنا مش بنقولها «دوري على الحواف»: هي بتكتشف إن الحواف مفيدة علشان تعرف الأرقام. وده ليه أحسن بكتير من الشبكة العادية في الصور."))}
"""


@P("B29", uses=["B28", "B19", "B25"])
def b29():
    s = rect(20, 20, 150, 150, "#fff", INK, 3, 12) + f'<path d="M60,60 Q95,30 120,60 Q130,85 95,95 Q135,105 120,140 Q95,165 60,140" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
    s += arrow(180, 95, 240, 95, "#E8366F", 4) + rect(250, 55, 140, 80, "#E8366F", INK, 2.5, 14) + text(320, 92, "CNN", 18, "#fff", weight=800) + text(320, 114, "black box", 10, "#fff")
    s += arrow(392, 95, 450, 95, "#E8366F", 4) + circ(500, 95, 46, "#ffd23f", INK, 3) + text(500, 112, "3", 46, INK, weight=800)
    llm = text(300, 222, "The cat sat on the  ___ ?   →   “mat” (most likely next word)", 14, "#8B5CF6", weight=800)
    return f"""
{blackbox_card("B29")}
{fig(svg(600, 240, s + llm), "Draw a digit → the network guesses it. And a chatbot (LLM) is the same idea, scaled up: it guesses the next word.")}
<div class="recap">{"".join(f'<span class="rc" style="background:{CATS[BOXES[b][2]][1]}">{BOXES[b][0]} {BOXES[b][1]}</span>' for b in BOXES)}</div>
<p class="lead center">From a battery to a machine that reads your handwriting: <b>30 boxes</b>. None of them was magic. Each one was small enough to understand.</p>
{two(box("plain", "🏆 Final challenge", "Draw 10 digits on paper, take a photo, shrink to 28×28, and let your network read them. Score: how many did it get right? Share your score!"),
 masri("الرسالة الأهم للصغير قبل الكبير: مفيش حاجة صعبة، في حاجة ناقصها صندوق قبلها. أي علم في الدنيا بيتبني طوبة طوبة. ولو فهمت الصندوق الأول، تقدر توصل للأخير."))}
{tip("Ask the 3 questions about everything you learn next: <b>Why? What does it mean? I don't get it.</b> They are the real tool of this catalog.", "wow")}
"""

# =====================================================================
# BACK PAGES
# =====================================================================


@P(kind="back")
def shopping():
    rows = [["Breadboard (BB830 type)", 14], ["22 AWG solid wire", "1 kit"], ["Resistors 1k / 10k / 100k / 470Ω / 1M", "10 / 9 / 1 / 24 / 1"], ["1MΩ potentiometer", 1],
            ["Capacitors 0.01µF / 0.1µF / 1µF", "6 / 16 / 1"], ["555 timer", 4], ["74LS00 / 02 / 04 / 08 / 32", "2 / 1 / 5 / 3 / 1"], ["74LS86 / 107 / 138 / 139", "2 / 1 / 1 / 1"],
            ["74LS157 / 161 / 173", "4 / 2 / 8"], ["74189 (RAM) / 74LS245 / 74LS273 / 74LS283", "2 / 6 / 1 / 2"], ["28C16 EEPROM", 3],
            ["Toggle switch / tact switch / DIP-8 / DIP-4", "3 / 3 / 1 / 1"], ["LEDs red / yellow / green / blue", "44 / 8 / 12 / 21"], ["7-segment, common cathode", 4]]
    extra = [["Multimeter", 1], ["5V supply (USB breadboard module or 5V charger)", 1], ["NPN transistors (2N2222 / BC547)", "3"], ["5V relays + 1N4007 diodes", "2 + 2"],
             ["Arduino Nano + 2× 74HC595 + 1 small breadboard (EEPROM programmer)", "1 + 2 + 1"], ["Spares that burn easily: LEDs, 74LS08", "3 + 1"]]
    return f"""
<h2 class="ftitle">Shopping list</h2>
{two('<div class="lh">THE COMPUTER</div>' + truth(["part", "qty"], rows), '<div class="lh">SMALL EXTRAS (not in the kit)</div>' + truth(["part", "qty"], extra) +
 box("plain", "♻ The experiments borrow from the kit", "Boxes 1–11 take parts from the computer list, on one breadboard, then go back in the box. Box 12's clock is the first piece you keep.") +
 box("plain", "Where the list comes from", "The computer list follows Ben Eater's 8-bit breadboard computer (eater.net/8bit/parts), read on 7 Dec 2026. His page says the whole build costs roughly $250–300 depending on shipping.") +
 tip("Order the kit early: some chips (74LS173, 28C16) are hard to find.", "think"), "1.2fr 1fr")}
"""


@P(kind="back")
def challenge():
    items = "".join(f'<div class="chk"><span class="cb"></span><span class="cn" style="background:{CATS[BOXES[b][2]][1]}">{BOXES[b][0]}</span>{BOXES[b][1]}<span class="cp">p.{PAGE_OF.get(b,"?")}</span></div>' for b in BOXES)
    return f"""
<h2 class="ftitle">Your challenge card</h2>
<p class="lead">Tick a box only when <b>you</b> built it and it <b>works</b>. No skipping: every box stands on the ones before it.</p>
<div class="chklist">{items}</div>
<div class="sign">Builder: ____________________ &nbsp;&nbsp; Started: ________ &nbsp;&nbsp; Finished: ________</div>
"""


@P(kind="back")
def credits():
    return f"""
<h2 class="ftitle">Credits &amp; where to learn more</h2>
<div class="cred">
<p><b>The computer design</b> follows the famous “SAP” (Simple As Possible) computer from the book <i>Digital Computer Electronics</i> (Malvino &amp; Brown), as built on breadboards by <b>Ben Eater</b>: eater.net/8bit</p>
<p><b>From NAND to a full computer:</b> Nand2Tetris, nand2tetris.org</p>
<p><b>The whole story in a book:</b> Charles Petzold, <i>Code: The Hidden Language of Computer Hardware and Software</i></p>
<p><b>Neural networks, visually:</b> 3Blue1Brown, 3blue1brown.com/topics/neural-networks</p>
<p><b>Digits from scratch in Python:</b> Michael Nielsen, <i>Neural Networks and Deep Learning</i>, neuralnetworksanddeeplearning.com</p>
<p><b>Hand-written digits data:</b> MNIST (Yann LeCun, Corinna Cortes, Christopher Burges)</p>
</div>
{box("plain", "Version 1 notes", "This is a learning draft. Before it is printed or sold: (1) every build is tested on a real breadboard and photographed, (2) full wire-by-wire Module Sheets are added for Boxes 13–20, (3) every history fact and word origin gets a checked source.")}
{masri("ده كتالوج نسخة أولى علشان تفهم الصورة كلها. قبل ما يتباع: كل تجربة تتبني وتتجرب بجد ونصورها، ونضيف خرايط الأسلاك الكاملة للموديولات، ونوثّق كل معلومة تاريخية وكل أصل كلمة بمصدر.")}
<div class="endmascot">{mascot("happy")}<div class="bubble">Now go build it!</div></div>
"""
