"""Front pages + Part A (electricity), B (semiconductors), C (math & memory)."""
from svg import *
from kit import *


def P(box=None, uses=(), kind="box"):
    def deco(f):
        PAGES.append({"box": box, "uses": list(uses), "make": f, "kind": kind})
        return f
    return deco


PAGES = []

# =====================================================================
# FRONT
# =====================================================================


@P(kind="cover")
def cover():
    # tower of 30 boxes
    s = ""
    order = list(BOXES)
    for i, bid in enumerate(order):
        n, name, c, *_ = BOXES[bid]
        col, soft = CATS[c][1], CATS[c][2]
        row = i // 5
        x = 40 + (i % 5) * 92
        y = 520 - row * 84
        s += rect(x, y, 84, 74, col, INK, 2.5, 12)
        s += text(x + 42, y + 44, str(n), 26, "#fff", weight=800)
    s += text(270, 40, "", 10)
    tower = svg(540, 610, s, "tower")
    return f"""
<div class="cover-top">
  <div class="kicker">BUILD-IT-YOURSELF CHALLENGE</div>
  <h1>Build a Computer<br><span>from Scratch</span></h1>
  <div class="sub">From a battery… to a machine that reads your handwriting.<br>30 black boxes. One box at a time.</div>
</div>
<div class="cover-mid">{tower}<div class="cover-mascot">{mascot("wow")}<div class="bubble">Hi, I'm <b>Bit</b>!<br>Let's build it<br>together.</div></div></div>
<div class="cover-cats">{"".join(f'<span style="background:{c[1]}">{k} · {c[0]}</span>' for k, c in CATS.items())}</div>
<div class="cover-foot">Aly Shorosh · Build Catalog v1 · 2026</div>"""


@P(kind="front")
def how_to():
    leg = "".join(
        f'<div class="legrow"><div class="legsw" style="background:{c[1]}"></div><b>Part {k}</b> · {c[0]}</div>'
        for k, c in CATS.items())
    bb = blackbox_card("B5")
    return f"""
<h2 class="ftitle">How this catalog works</h2>
<p class="lead">You will build a real computer, piece by piece. Every piece is a <b>black box</b>:
something goes <b>in</b>, something comes <b>out</b>. First we open the box and build it with our own hands.
When we understand it, we <b>close the box</b>, buy it ready-made, and use it to build the next, bigger box.</p>
{bb}
{two(f'<div class="legend"><div class="lh">6 PARTS, 6 COLOURS</div>{leg}</div>',
 '<div class="legend"><div class="lh">ON EVERY PAGE</div>'
 '<div class="legrow">⬛ <b>Black box</b>: what goes in, what comes out</div>'
 '<div class="legrow">📦 <b>You need</b>: the parts, with how many</div>'
 '<div class="legrow">① ② ③ <b>Steps</b>: build it, one step at a time</div>'
 '<div class="legrow">🔬 <b>Convince me!</b>: a test to see it with your eyes</div>'
 '<div class="legrow">🔤 <b>The word</b>: what the name really means</div>'
 '<div class="legrow">❓ <b>Ask the right question</b>: Why? What does it mean?</div>'
 '<div class="legrow">🇪🇬 <b>بالمصري</b>: the hard idea, in Egyptian Arabic</div>'
 '<div class="legrow">🛒 <b>Close the box</b>: buy it ready and move on</div>'
 '<div class="legrow">♻ <b>Take it apart</b>: the parts go back in your box. <b>“♻ Box 1”</b> beside a part = you already have it from Box 1</div>'
 '<div class="legrow">📌 <b>It stays</b>: this one is part of the final computer</div></div>')}
{tip("When a page uses a box from before, it tells you its page: <b>“Box 5 · p.14”</b>. Lost? Go back to that page. Missing pieces are the #1 reason people get confused.")}
{masri("الفكرة كلها: أي حاجة معقدة (حتى طيارة) هي صناديق جوه صناديق. افهم الصندوق مرة واحدة، وبعدين اقفله واستخدمه من غير ما تفكر في اللي جواه. ولو حاجة مش داخلة دماغك، غالبا في صندوق قبلها انت مش فاهمه: ارجع له.")}
"""


@P(kind="front")
def tower_map():
    rows = ""
    for k, (cn, col, soft) in CATS.items():
        items = "".join(
            f'<div class="mapbox" style="border-color:{col}"><span class="mn" style="background:{col}">{BOXES[b][0]}</span>'
            f'<span class="mname">{BOXES[b][1]}</span><span class="mp">p.{PAGE_OF.get(b,"?")}</span></div>'
            for b in BOXES if BOXES[b][2] == k)
        rows = f'<div class="maprow" style="background:{soft}"><div class="mapcat" style="color:{col}">PART {k} · {cn}</div><div class="mapitems">{items}</div></div>' + rows
    return f"""
<h2 class="ftitle">The Tower: every box, every page</h2>
<p class="lead">Read it from the <b>bottom</b> up. Each box stands on the boxes under it.</p>
<div class="map">{rows}</div>
<div class="mapground">⚡ START HERE: a battery and a light</div>
"""


@P(kind="front")
def toolbox():
    return f"""
<h2 class="ftitle">Your toolbox &amp; 4 safety rules</h2>
{parts([("board","The computer kit (shopping list, at the end)","1"),("supply","5V power supply","1"),("meter","Multimeter","1"),("tr","NPN transistors","3"),("relay","5V relays","2"),("diode","Diode 1N4007","2"),("laptop","A computer (for Part E–F)","1")], track=False)}
{box("plain", "♻ One parts box for everything", "You do <b>not</b> buy separate parts for the experiments. Boxes 1–11 <b>borrow</b> parts from the computer kit on <b>one</b> breadboard. When a box is done, take it apart and put the parts back. The first thing you keep is the clock (Box 12): it becomes part of the computer.")}
<div class="rules">
 <div class="rule"><b>1</b> Only <b>5 volts</b>. Never the wall socket. Never.</div>
 <div class="rule"><b>2</b> Power <b>off</b> while you move wires.</div>
 <div class="rule"><b>3</b> A chip is <b>hot</b>? Unplug fast: something is wired wrong.</div>
 <div class="rule"><b>4</b> Kids: build with a grown-up the first time.</div>
</div>
{tip("Use wire colours with a meaning and keep them: <b style='color:#d33'>red</b> = +5V, <b style='color:#33d'>blue/black</b> = ground (0V). Future you will say thank you.", "happy")}
{masri("مش محتاج تشتري قطع للتجارب لوحدها: كل تجربة بتستلف من شنطة الكومبيوتر، ولما تخلص تفكها وترجّع القطع. الزيادات بس: ملتيميتر، 5 فولت، ريليهين، دايودين، وكام ترانزستور. القايمة الكاملة في آخر الكتالوج.")}
"""

# =====================================================================
# PART A — ELECTRICITY
# =====================================================================


def water_fig():
    s = rect(20, 30, 120, 150, "#dff0ff", INK, 2.5, 8) + rect(22, 70, 116, 108, "#5aa9f0", "#5aa9f0", 0, 6)
    s += text(80, 22, "HIGH water = HIGH voltage", 12, INK, weight=700)
    s += rect(140, 150, 230, 22, "#9ad0ff", INK, 2.5, 4) + text(255, 200, "the pipe = the wire", 12)
    s += rect(370, 140, 40, 42, "#f2c14e", INK, 2.5, 4) + text(390, 128, "narrow part", 11) + text(390, 200, "= resistance", 12, weight=700)
    s += rect(410, 154, 120, 14, "#9ad0ff", INK, 2.5, 4)
    for x in (170, 220, 270, 320):
        s += arrow(x, 161, x + 26, 161, "#1565c0", 2.5)
    s += text(255, 140, "flow = current", 12, "#1565c0", weight=700)
    s += circ(560, 161, 26, "#ffe066", INK, 2.5) + text(560, 166, "💡", 18) + text(560, 210, "the work", 12)
    return svg(600, 220, s)


@P("B0", kind="box")
def b0():
    return f"""
{blackbox_card("B0")}
{two(word("Electricity", "From the Greek word <i>ēlektron</i>: amber (a yellow stone that pulls light things when you rub it).", "كلمة «كهرباء» برده جاية من الكهرمان: «كاه رُبا» يعني اللي بيشد القش. اللغتين وصلوا لنفس الحجر!"),
 box("plain", "In one sentence", "Electricity is tiny charges (<b>electrons</b>) being <b>pushed</b> through a path. The push is <b>voltage</b>. How many flow is <b>current</b>. What slows them is <b>resistance</b>."), "1fr 1fr")}
{fig(water_fig(), "Think of water: the tank height pushes, the pipe carries, the narrow part slows it down.")}
{truth(["Name", "Like water…", "Unit", "Letter"], [["Voltage", "how hard it pushes", "volt (V)", "V"], ["Current", "how much flows", "ampere (A)", "I"], ["Resistance", "how narrow the pipe is", "ohm (Ω)", "R"]])}
{two(convince("Put the multimeter on <b>V⎓</b>. Touch red to + and black to − of a battery. It says about <b>1.5</b>. Two batteries in a line? About <b>3</b>. The pushes add up!"),
 questions(why="Why do we need a full loop? Because the charges must go back home, or they stop.", what="“5 volts” = how strong the push is."))}
{masri("الكهربا مش حاجة بتتصنع من العدم: الإلكترونات موجودة أصلا في السلك. البطارية بس بتزقهم. الفولت = قوة الزقة، والأمبير = عدد اللي بيعدوا في الثانية، والمقاومة = الزحمة.")}
"""


def bb_anatomy():
    items = [("wire", (3, "a"), (3, "e"), "#14A660"), ("label", (3, "a"), "", "#14A660"),
             ("wire", (2, "T+"), (11, "T+"), "#e23b3b"), ("wire", (2, "T-"), (11, "T-"), "#2D7FF9")]
    return breadboard(14, items)


def bb_led():
    items = [("res", (3, "T+"), (3, "c"), "470Ω"), ("led", (3, "e"), (6, "e"), "#ff3b30"),
             ("wire", (6, "b"), (6, "T-"), "#2D7FF9"), ("label", (1, "T+"), "+5V", "#d33"), ("label", (1, "T-"), "", "#33d")]
    return breadboard(10, items)


def sch_led():
    s = battery_v(40, 40, 80) + line(40, 40, 40, 20) + line(40, 20, 130, 20) + res_h(130, 20, 70, "470Ω")
    s += line(200, 20, 260, 20) + led_v(260, 20, 80) + line(260, 100, 260, 140) + line(260, 140, 40, 140) + line(40, 120, 40, 140)
    return svg(320, 160, s)


@P("B1", uses=["B0"])
def b1():
    return [f"""
{blackbox_card("B1")}
{parts([("board","Breadboard",1),("supply","5V supply or 2×AA",1),("res","Resistor 470Ω",1),("led","LED",1),("wire","Wires",2)])}
{two(fig(bb_anatomy(), "Inside a breadboard: each little column of 5 holes (a–e) is one metal strip. The long rails (+ and −) go all the way."),
 box("plain", "Breadboard?", "A board with hidden metal strips. Push a leg into a hole and it touches the strip. <b>No soldering</b>: you can change your mind 1000 times.") + word("Breadboard", "Long ago people built circuits on a real wooden <b>bread</b> board, with nails!", "لوح تقطيع العيش. زمان كانوا بيبنوا الدواير عليه بمسامير بجد."), "1.25fr 1fr")}
{tip("Hold the board so the <b>red + rail is on top</b>. Every picture in this catalog uses the same view.")}
""", f"""
<h3>Build your first circuit</h3>
{steps([(bb_led(),"Put the <b>470Ω</b> resistor from the <b>+</b> rail to column 3. Put the LED: <b>long leg</b> in column 3, short leg in column 6. A blue wire from column 6 to the <b>−</b> rail. Power on: it lights!"),
        (sch_led(), "The same circuit drawn as a <b>map</b> (a schematic). A loop: + → resistor → LED → back to −.")])}
{two(convince("Take the resistor out and put a wire instead, for <b>one</b> second only. The LED shines too bright and can burn. The resistor protects it."),
 questions(why="Why 470Ω? An LED needs only about 2V and a small current. The resistor eats the rest.", lost="Turn the LED the other way. It stays dark. Remember this: it will be a whole box (Box 4)."))}
{masri("البريد بورد جواه شرايح معدن مستخبية: كل 5 خرم في عمود واحد متوصلين ببعض. والصفين الطوال اللي فوق وتحت (+ و −) هما الكهربا. الدايرة لازم تبقى لفة كاملة: من + ولحد −، ولو اتقطعت في أي حتة النور يطفي.")}
{box("convince", "🧩 Your turn", "Add a <b>second LED</b> so both light up. Try two ways: one after the other (in a line), and side by side. Which way is brighter? Why?")}
"""]


def sch_series(closed=(False, False)):
    s = battery_v(30, 50, 70) + line(30, 50, 30, 30) + line(30, 30, 60, 30) + switch_h(60, 30, 60, closed[0], "A") + switch_h(120, 30, 60, closed[1], "B")
    s += line(180, 30, 230, 30) + led_v(230, 30, 70) + line(230, 100, 230, 140) + line(230, 140, 30, 140) + line(30, 120, 30, 140)
    return svg(290, 160, s)


def sch_parallel():
    s = battery_v(30, 60, 70) + line(30, 60, 30, 30) + line(30, 30, 80, 30) + line(80, 30, 80, 70)
    s += switch_h(80, 30, 70, False, "A") + line(80, 70, 80, 70) + switch_h(80, 80, 70, False, "B") + line(80, 30, 80, 80)
    s += line(150, 30, 150, 80) + line(150, 30, 210, 30) + led_v(210, 30, 80) + line(210, 110, 210, 150) + line(210, 150, 30, 150) + line(30, 130, 30, 150)
    return svg(270, 170, s)


@P("B2", uses=["B1"])
def b2():
    return [f"""
{blackbox_card("B2")}
<p class="lead">A switch has only two moods: <b>open</b> (no flow) or <b>closed</b> (flow). Call them <b>0</b> and <b>1</b>.
That is the whole secret of computers: millions of tiny switches.</p>
{parts([("btn","Push buttons",2),("led","LED",1),("res","Resistor 470Ω",1),("wire","Wires",4)])}
{two(fig(sch_series(), "Switches in a LINE (series)") + truth(["A","B","Light"],[[0,0,0],[0,1,0],[1,0,0],[1,1,1]]) + '<div class="gname">= AND</div>',
     fig(sch_parallel(), "Switches SIDE BY SIDE (parallel)") + truth(["A","B","Light"],[[0,0,0],[0,1,1],[1,0,1],[1,1,1]]) + '<div class="gname">= OR</div>')}
""", f"""
<h3>Build it on the breadboard</h3>
{steps([(breadboard(12, [("wire", (2, "T+"), (2, "a"), "#e23b3b"), ("btn", (2, "e")), ("label", (3, "g"), "A"), ("wire", (4, "a"), (6, "a"), "#14A660"),
                          ("btn", (6, "e")), ("label", (7, "g"), "B"), ("led", (8, "c"), (10, "c"), "#ff3b30"), ("res", (10, "T-"), (10, "a"), "470")]),
  "<b>In a line (AND):</b> +5V → button A → green wire → button B → LED → 470Ω → ground. A button across the middle gap joins its left column to its right column when pressed."),
 ("", "<b>Side by side (OR):</b> put both buttons between +5V and the same LED column. Each button is its own path.<br><br>Press, let go, press both. Fill the truth table yourself before you look at the page before!")])}
{convince("Build both with 2 buttons. The light in the line circuit only turns on when you press <b>A and B</b>. In the side-by-side circuit: <b>A or B</b> is enough. We just did logic… with no electronics at all!")}
{two(word("Logic", "From Greek <i>logos</i>: word, reason.", "منطق: الكلمة نفسها بتقول إن الدايرة بتاخد «قرار» بقاعدة."),
 questions(what="1 = there is flow (pressed). 0 = no flow.", why="Why only two values? Because ON/OFF is easy to tell apart, even if the battery is a bit weak."))}
{masri("الجدول ده اسمه truth table: بيكتب كل الاحتمالات. مفتاحين ورا بعض = لازم الاتنين يتقفلوا (AND). مفتاحين جنب بعض = واحد كفاية (OR). احفظ الشكل ده لأنه هيرجع تاني بالترانزستور.")}
{box("convince", "🧩 Your turn", "Can you make a light that is <b>ON</b> when nobody presses, and goes <b>OFF</b> when you press? (Hint: put the button <b>next to</b> the LED, not before it.) That is a <b>NOT</b>.")}
"""]


def relay_fig():
    s = rect(30, 70, 60, 90, "#c9772b", INK, 2.5, 8)
    for y in range(78, 156, 10):
        s += line(30, y, 90, y + 4, "#7a4416", 2)
    s += text(60, 185, "coil (magnet)", 12, weight=700)
    s += poly([(110, 60), (110, 150)], INK, 4) + poly([(110, 60), (220, 40)], "#666", 6)
    s += text(165, 30, "iron arm", 12, weight=700) + circ(224, 40, 6, "#f2c14e")
    s += circ(230, 72, 7, "#f2c14e") + text(270, 76, "contact", 12, anchor="start", weight=700)
    s += arrow(160, 60, 160, 88, "#e23b3b", 3) + text(172, 112, "pulls down → click!", 12, "#e23b3b", "start", 700)
    return svg(360, 200, s)


@P("B3", uses=["B2"])
def b3():
    return f"""
{blackbox_card("B3")}
<p class="lead">A switch you press with your finger is slow. What if <b>electricity</b> could press the switch? That is a <b>relay</b>:
a small electric magnet pulls a metal arm and closes a switch. <b>Click!</b></p>
{parts([("relay","Relay 5V",2),("diode","Diode 1N4007",2),("btn","Push buttons",2),("led","LED",1),("res","Resistor 470Ω",1)])}
{two(fig(relay_fig(), "Current in the coil → magnet → the arm moves → the second circuit closes."),
 steps([("", "Button → relay <b>coil</b> → ground. Put the diode across the coil (stripe to +)."), ("", "+5V → relay <b>switch</b> (COM → NO) → LED → resistor → ground."), ("", "Press: <b>click</b>, light on. One circuit controls another!"), ("", "Two relays with switches in a line = an <b>AND</b> you press with electricity.")], 1), "1.1fr 1fr")}
{two(convince("Listen. Each click is one bit changing. The first big computers in the 1940s were rooms full of clicking relays."),
 questions(why="Why the diode? When the coil turns off, it kicks back a spike that can hurt your parts.", lost="NC = Normally Closed (closed when resting). NO = Normally Open. Use NC and you get a <b>NOT</b>: press → light goes off!"))}
{two(word("Relay", "Like a <b>relay race</b>: one runner passes the job to the next.", "تتابع: دايرة بتسلّم الشغل لدايرة تانية."),
 masri("الريليه = مفتاح بيقفله مغناطيس كهربي. يعني كهربا بتشغّل كهربا. المشكلة: بطيء (حركة معدن)، وكبير، وبيتكتك. فاحتاجنا مفتاح من غير أي حركة… وده الترانزستور."))}
{tip("“The first relay computers…”: before saying dates in a video, check them with a source. ✔", "think")}
"""

# =====================================================================
# PART B — SEMICONDUCTORS
# =====================================================================


def valve_fig():
    s = rect(20, 60, 400, 50, "#9ad0ff", INK, 2.5, 6)
    s += f'<path d="M200,62 L240,85 L200,108" fill="none" stroke="{INK}" stroke-width="5"/>'
    s += arrow(60, 85, 150, 85, "#14A660", 4) + text(105, 50, "this way: OK", 13, "#14A660", weight=800)
    s += arrow(380, 85, 290, 85, "#e23b3b", 4) + text(335, 50, "back: blocked", 13, "#e23b3b", weight=800)
    s += text(220, 140, "a one-way door for current", 13, weight=700)
    s += diode_h(150, 175, 140) + text(160, 200, "anode +", 11) + text(285, 200, "cathode − (stripe)", 11)
    return svg(440, 210, s)


def doping_fig():
    s = ""
    for k, (x, lab, col, sign) in enumerate(((30, "N-type", "#2D7FF9", "−"), (200, "P-type", "#e23b3b", "+"))):
        s += rect(x, 20, 150, 100, "#eef2f7", INK, 2.5, 6) + text(x + 75, 140, lab, 13, col, weight=800)
        for i in range(3):
            for j in range(2):
                s += circ(x + 30 + i * 45, 50 + j * 40, 12, "#fff", col, 2) + text(x + 30 + i * 45, 55 + j * 40, sign, 14, col, weight=800)
    s += text(190, 170, "silicon + a pinch of something = extra − or missing − (“holes” +)", 11)
    return svg(380, 180, s)


@P("B4", uses=["B1"])
def b4():
    return f"""
{blackbox_card("B4")}
<p class="lead">Metal lets current pass (a <b>conductor</b>). Plastic blocks it (an <b>insulator</b>). <b>Silicon</b>, made from sand, is in the middle: a <b>semi</b>-conductor.
Add a pinch of other atoms (<b>doping</b>) and we can control it. Join two types and we get a <b>diode</b>: a one-way door.</p>
{two(fig(doping_fig(), "N-type has extra electrons (−). P-type has “holes” (+)."), fig(valve_fig()), "1fr 1.15fr")}
{parts([("diode","Diode 1N4007 (the one from Box 3)",1),("led","LED",1),("res","Resistor 470Ω",1)])}
{two(convince("You already built one! An <b>LED</b> is a Light-Emitting <b>Diode</b>. Remember Box 1: turned the wrong way, it stayed dark. Now put a normal diode in the LED circuit: one way the light works, the other way it does not."),
 questions(what="Semi-conductor = “half” conductor.", why="Why does a computer need one-way parts? To control where current may go, like traffic signs."))}
{two(word("Semiconductor", "<i>semi</i> = half. Half conductor, half insulator.", "شبه موصل: مش موصل ومش عازل. وده اللي بيخليه نتحكم فيه."),
 masri("السيليكون بيتعمل من الرمل. لوحده مش بيوصّل كويس. لما نضيف عليه ذرات تانية بكميات صغيرة جدا (doping) يبقى فيه إلكترونات زيادة (N) أو أماكن فاضية (P). لما نلزقهم في بعض يبقى عندنا دايود: باب بيفتح في اتجاه واحد."))}
"""


def tap_fig():
    s = rect(20, 40, 280, 40, "#9ad0ff", INK, 2.5, 6) + rect(140, 10, 40, 30, "#ccc", INK, 2.5, 4)
    s += line(160, 10, 160, -10 + 12, INK, 4) + rect(150, 0, 20, 10, "#e23b3b", INK, 2, 3)
    s += arrow(40, 60, 120, 60, "#1565c0", 4) + arrow(200, 60, 280, 60, "#1565c0", 4)
    s += text(160, 105, "a tiny push on the handle controls a big flow", 12, weight=700)
    return svg(320, 115, s)


def bb_transistor():
    items = [("tr", (4, "c"), "NPN"), ("res", (2, "a"), (4, "a"), ""), ("label", (2, "T+"), "", "#d33"),
             ("wire", (2, "T+"), (1, "b"), "#e23b3b"), ("btn", (0, "e")),
             ("res", (5, "T+"), (5, "a"), "470"), ("led", (8, "b"), (8, "e"), "#ff3b30"),
             ("wire", (6, "d"), (6, "T-"), "#2D7FF9")]
    return breadboard(10, items)


def sch_transistor():
    s = vcc(150, 30) + res_v(150, 30, 50, "470Ω") + led_v(150, 80, 50) + line(150, 130, 150, 140)
    s += npn(136, 170, "C top / E bottom") + line(150, 200, 150, 215) + gnd(150, 215)
    s += switch_h(10, 170, 50, False, "in") + res_h(60, 170, 46, "10k")
    return svg(300, 245, s)


def sch_not():
    s = vcc(160, 30) + res_v(160, 30, 50, "1k") + line(160, 80, 160, 140) + dot(160, 100) + line(160, 100, 230, 100)
    s += text(240, 104, "OUT", 12, anchor="start", weight=800)
    s += npn(146, 170) + line(160, 200, 160, 215) + gnd(160, 215) + text(20, 166, "IN", 12, anchor="start", weight=800) + res_h(50, 170, 66, "10k")
    return svg(300, 245, s)


@P("B5", uses=["B4", "B3"])
def b5():
    return f"""
{blackbox_card("B5")}
<p class="lead">A transistor is a relay with <b>no moving parts</b>. A tiny current into the <b>base</b> (B) opens a big path from <b>collector</b> (C) to <b>emitter</b> (E).
No click, super small, and it can switch <b>billions</b> of times a second.</p>
{two(fig(tap_fig()), word("Transistor", "<b>Trans</b>fer + Res<b>istor</b>: a resistor that changes when you push the base.", "مقاومة بتتغير: من غير زقة = مقفولة، بزقة صغيرة = مفتوحة."), "1.2fr 1fr")}
{parts([("tr","NPN transistor (2N2222 / BC547)",1),("res","10kΩ + 470Ω + 1kΩ",3),("led","LED",1),("btn","Button",1)])}
{steps([(sch_transistor(), "<b>Switch:</b> +5V → 470Ω → LED → transistor C. Transistor E → ground. Button → 10k → base. Press: light on!"),
        (sch_not(), "<b>NOT gate:</b> move the output up to the collector, with a 1k pull-up. Input 1 → output 0. Input 0 → output 1. Our first gate!")])}
{two(convince("Touch the base wire with your wet finger (still only 5V, safe). The light turns on a little: your skin lets a tiny current in. Tiny in → big out."),
 masri("الترانزستور ده أول صندوق أسود بنقبله: مش هنصنعه بإيدينا (محتاج مصنع)، بس فهمنا هو بيعمل ايه: صمام، زقة صغيرة بتفتح طريق كبير. ⚠️ ترتيب الرجول (E B C) بيختلف من موديل للتاني: بص في الـ datasheet قبل ما تركّب."))}
{tip("From here on, the transistor is a <b>closed box</b>. We will never draw its inside again: only <b>in → out</b>.", "happy")}
"""


def sch_nand():
    s = vcc(150, 26) + res_v(150, 26, 44, "1k") + line(150, 70, 150, 92) + dot(150, 80) + line(150, 80, 220, 80) + text(228, 84, "OUT", 12, anchor="start", weight=800)
    s += npn(136, 122) + npn(136, 192) + line(150, 152, 150, 162) + line(150, 222, 150, 232) + gnd(150, 232)
    s += text(70, 118, "A", 13, weight=800) + line(78, 122, 106, 122) + text(70, 188, "B", 13, weight=800) + line(78, 192, 106, 192)
    return svg(300, 260, s)


def sch_nor():
    s = vcc(170, 26) + res_v(170, 26, 44, "1k") + line(170, 70, 170, 90) + line(110, 90, 230, 90) + dot(170, 90)
    s += line(230, 90, 260, 90) + text(266, 94, "OUT", 12, anchor="start", weight=800)
    s += line(110, 90, 110, 110) + line(196, 90, 196, 110)
    s += npn(96, 140) + npn(182, 140) + line(110, 170, 110, 185) + line(196, 170, 196, 185) + line(110, 185, 196, 185) + gnd(150, 185)
    s += text(40, 144, "A", 13, weight=800) + line(48, 140, 66, 140) + text(140, 120, "B", 13, weight=800) + line(140, 128, 152, 140)
    return svg(320, 215, s)


def gate_table():
    s = ""
    for i, (k, rule) in enumerate((("NOT", "flips it"), ("AND", "both 1"), ("OR", "any 1"), ("NAND", "NOT AND"), ("NOR", "NOT OR"), ("XOR", "different"))):
        x = 20 + (i % 3) * 200
        y = 20 + (i // 3) * 90
        s += gate(k, x + 30, y, None, 54, 40) + text(x + 80, y + 66, f"{k}: {rule}", 12, weight=700)
    return svg(620, 200, s)


@P("B6", uses=["B5", "B2"])
def b6():
    return [f"""
{blackbox_card("B6")}
<p class="lead">Put transistors in a <b>line</b> or <b>side by side</b>, exactly like the switches in Box 2, and you get <b>logic gates</b>.
A gate looks at its inputs (0/1) and answers with one output by a fixed rule.</p>
{two(fig(sch_nand(), "NAND: two transistors in a line. Output is 0 only when A AND B are 1.") + truth(["A","B","NAND"],[[0,0,1],[0,1,1],[1,0,1],[1,1,0]]),
     fig(sch_nor(), "NOR: two transistors side by side. Output is 1 only when nobody is 1.") + truth(["A","B","NOR"],[[0,0,1],[0,1,0],[1,0,0],[1,1,0]]))}
{parts([("tr","NPN transistors",2),("res","1kΩ + 10kΩ",3),("btn","Buttons",2),("led","LED",1)])}
{tip("Only <b>2 transistors</b> at a time: build NAND, test it, take it apart, then build NOR with the <b>same</b> parts.", "think")}
""", f"""
{fig(gate_table(), "The gate family. From now on we draw gates with these shapes, not with transistors.")}
{two(convince("<b>NAND alone can build everything</b>. NAND with both inputs joined = NOT. NAND then NOT = AND. Try it on the breadboard!"),
 questions(what="Gate = a door: lets the 1 pass, or not, by a rule.", lost="Go back to Box 2 and compare: line = AND, side by side = OR. Same idea, faster switches."))}
{masri("البوابة = صندوق صغير: بيدخله 0 و 1، ويطلع منه 0 أو 1 حسب قاعدة ثابتة. والـ NAND لوحدها تقدر تبني أي بوابة تانية… وأي كومبيوتر في الدنيا! يعني الكومبيوتر كله في الآخر NAND كتير جدا.")}
{box("convince", "🧩 Your turn", "Build <b>XOR</b> (“one or the other, not both”) using only NAND gates. You need 4. Draw it first, then build it. (XOR is the star of Box 9!)")}
{tip("Shapes to remember: flat back = <b>AND</b>, curved back = <b>OR</b>, little circle = <b>NOT</b> (flip the answer).", "happy")}
"""]


def binary_fig(n=13):
    s = ""
    vals = [128, 64, 32, 16, 8, 4, 2, 1]
    bits = [(n >> (7 - i)) & 1 for i in range(8)]
    for i, (v, b) in enumerate(zip(vals, bits)):
        x = 20 + i * 70
        s += circ(x + 25, 40, 22, "#ffd23f" if b else "#e9ecef", INK, 2.5) + text(x + 25, 47, "💡" if b else "", 16)
        s += text(x + 25, 90, str(v), 15, INK, weight=800) + text(x + 25, 118, str(b), 22, "#F26B1D" if b else SOFT, weight=800)
    s += text(300, 150, f"8 + 4 + 1 = {n}   →   0000 1101", 16, INK, weight=800)
    return svg(600, 160, s)


@P("B7", uses=["B2"])
def b7():
    return f"""
{blackbox_card("B7")}
<p class="lead">Our gates only know 0 and 1. So how do we write <b>13</b>? We use places, like normal numbers. But each place is worth <b>double</b> the one on its right: 1, 2, 4, 8, 16…</p>
{fig(binary_fig(13), "8 lamps can show any number from 0 to 255.")}
{two(truth(["Decimal","Binary"],[[0,"0000"],[1,"0001"],[2,"0010"],[3,"0011"],[4,"0100"],[5,"0101"],[8,"1000"],[15,"1111"]]),
 convince("Count on <b>one hand</b>: thumb = 1, index = 2, middle = 4, ring = 8, little = 16. Fingers up = 1. You can count to <b>31</b> on one hand!") + word("Bit", "<b>bi</b>nary digi<b>t</b>. 8 bits = 1 <b>byte</b>.", "بِت = خانة واحدة 0 أو 1. والبايت = 8 خانات."), "1fr 1.6fr")}
{two(questions(why="Why not 10 values like our numbers? Ten levels of voltage are easy to mix up. Two levels (on/off) are almost impossible to mix up.", what="Binary = “made of two”."),
 masri("في العشري كل خانة بعشرة أضعاف اللي جنبها (آحاد، عشرات، مئات). في الثنائي كل خانة بالضعف بس: 1، 2، 4، 8… وعلشان تعرف الرقم: اجمع الخانات اللي فيها 1."))}
"""


@P("B8", uses=["B6", "B7"])
def b8():
    p08 = ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND", "3Y", "3A", "3B", "4Y", "4A", "4B", "VCC"]
    p04 = ["1A", "1Y", "2A", "2Y", "3A", "3Y", "GND", "4Y", "4A", "5Y", "5A", "6Y", "6A", "VCC"]
    bbt = breadboard(16, [("chip", 5, 14, "74LS08"), ("wire", (1, "T+"), (1, "B+"), "#e23b3b"), ("wire", (2, "T-"), (2, "B-"), "#2D7FF9"),
                          ("wire", (5, "a"), (5, "T+"), "#e23b3b"), ("wire", (11, "j"), (11, "B-"), "#2D7FF9"),
                          ("wire", (5, "i"), (5, "B+"), "#F5A300"), ("wire", (6, "i"), (6, "B+"), "#F5A300"),
                          ("wire", (7, "j"), (13, "j"), "#14A660"), ("led", (13, "g"), (15, "g"), "#ff3b30"), ("res", (15, "j"), (15, "B-"), "470")])
    return f"""
{blackbox_card("B8")}
<p class="lead">A <b>chip</b> (IC) is many gates already built inside a small black body. The <b>74LS08</b> has 4 AND gates. Its <b>datasheet</b> is the contract: which pin is in, which is out.</p>
{two(fig(dip(14, "74LS08 · 4× AND", p08), "Notch on the LEFT: pin 1 is bottom-left, then count around, anti-clockwise.", w="80%"),
     fig(dip(14, "74LS04 · 6× NOT", p04), "Same family, different inside. Always check the pinout!", w="80%"))}
{steps([(bbt, "Chip across the gap, notch left. Pin 14 → +5V (red), pin 7 → ground (blue). Pins 1 and 2 → +5V (yellow: A=1, B=1). Pin 3 → green wire → LED → 470Ω → ground. Then move the yellow wires to ground to test the other rows."),
        ("", "<b>Test it like a tester:</b> try all 4 rows of the AND truth table. Write the result. All 4 OK? The chip works. ✔<br><br>Put a <b>0.1µF capacitor</b> between VCC and GND near every chip. It keeps the power calm.")])}
{two(buy("Next to your transistor AND gate, put a 74LS08: <b>same truth table</b>. From now on gates are closed boxes. We just plug chips in."),
 masri("⚠️ في شيبس LS: الرجل اللي مش متوصلة بحاجة بتتقري 1 مش 0! فكل دخل لازم يتوصل يا +5V يا أرضي (بمقاومة 1k للأرضي مع الزرار).") +
 word("Integrated circuit (IC)", "Many parts <b>integrated</b> (joined) on one piece of silicon.", "دايرة متجمعة: آلاف الترانزستورات في علبة واحدة."))}
"""

# =====================================================================
# PART C — MATH & MEMORY
# =====================================================================


def half_adder():
    s = text(20, 54, "A", 14, weight=800) + text(20, 124, "B", 14, weight=800)
    s += line(30, 50, 80, 50) + line(30, 120, 80, 120) + line(60, 50, 60, 140) + line(70, 120, 70, 70)
    s += line(80, 50, 100, 50) + gate("XOR", 120, 32, None, 60, 40) + line(80, 120, 100, 120)
    s += line(60, 140, 100, 140) + line(70, 70, 100, 70)
    s += gate("AND", 120, 102, None, 60, 44)
    s += text(222, 56, "SUM", 13, "#14A660", "start", 800) + text(222, 128, "CARRY", 13, "#F26B1D", "start", 800)
    return svg(300, 160, s)


def adder_chain():
    s = ""
    for i in range(4):
        x = 30 + i * 140
        s += rect(x, 40, 100, 60, "#DDF5E8", "#14A660", 2.5, 10) + text(x + 50, 76, "Full adder", 12, weight=700)
        s += text(x + 30, 28, f"A{3-i}", 11) + text(x + 70, 28, f"B{3-i}", 11) + arrow(x + 30, 30, x + 30, 40) + arrow(x + 70, 30, x + 70, 40)
        s += arrow(x + 50, 100, x + 50, 126) + text(x + 50, 142, f"S{3-i}", 12, weight=800)
        if i < 3:
            s += arrow(x + 140, 70, x + 102, 70, "#F26B1D", 2.5)
    s += text(300, 172, "the carry ← travels to the left, like in school", 12, "#F26B1D", weight=700)
    return svg(600, 180, s)


@P("B9", uses=["B6", "B7", "B8"])
def b9():
    p283 = ["S2", "B2", "A2", "S1", "A1", "B1", "C0 (in)", "GND", "C4 (out)", "S4", "B4", "A4", "S3", "A3", "B3", "VCC"]
    return [f"""
{blackbox_card("B9")}
<p class="lead">Add two bits: 0+0=0, 0+1=1, 1+1=<b>10</b> (that is 2: write 0, carry 1). Look at the table: <b>Sum</b> is an XOR and <b>Carry</b> is an AND. Gates can do math!</p>
{two(fig(half_adder(), "Half adder: 1 XOR + 1 AND") + truth(["A","B","Carry","Sum"],[[0,0,0,0],[0,1,0,1],[1,0,0,1],[1,1,1,0]]),
 parts([("chip","74LS86 (XOR)",1),("chip","74LS08 (AND)",1),("btn","Buttons",2),("led","LEDs",2),("res","470Ω / 1k",4)]) +
 convince("Build it. Press A and B together: the SUM light goes <b>off</b> and the CARRY light goes <b>on</b>. 1 + 1 = 10. The chip just did school math."), "1fr 1fr")}
{steps([("", "74LS86 + 74LS08 on the board, power on pins 14 and 7 of both."), ("", "Button A → pin 1 of both chips. Button B → pin 2 of both. (1k pull-downs!)"), ("", "XOR pin 3 → LED “SUM”. AND pin 3 → LED “CARRY”.")], 1)}
""", f"""
{fig(adder_chain(), "Two half adders + one OR = a full adder (it also takes the carry coming in). Chain 4 of them = add 4-bit numbers.")}
{two(buy("The <b>74LS283</b> is 4 full adders in one chip. Two of them = an 8-bit adder for our computer.") + fig(dip(16, "74LS283", p283), w="100%"),
 word("Carry", "What you carry to the next column.", "«الواحد الشايل» اللي بنشيله في الجمع.") +
 masri("الجمع بالثنائي زي جمع المدرسة بالظبط: بنجمع الخانة، ولو طلع أكبر من خانة بنشيل واحد على اللي بعدها. والفكرة الحلوة: الـ XOR بيطلّع الناتج، والـ AND بيطلّع الشايل."))}
{box("convince", "🧩 Your turn", "Two 74LS283 chips side by side: connect C4 of the first to C0 of the second. Now add <b>100 + 55</b> in binary with switches. Do you see <b>155</b> (1001 1011)?")}
"""]


def wheel():
    import math
    s = circ(150, 150, 120, "#fff", INK, 2.5)
    for i in range(16):
        a = -math.pi / 2 + i * 2 * math.pi / 16
        x, y = 150 + 100 * math.cos(a), 150 + 100 * math.sin(a)
        neg = i >= 8
        lab = str(i - 16) if neg else str(i)
        s += text(x, y + 5, lab, 13, "#e23b3b" if neg else INK, weight=800)
        s += text(150 + 140 * math.cos(a), 150 + 140 * math.sin(a) + 4, format(i, "04b"), 9, SOFT)
    s += text(150, 155, "4 bits", 13, SOFT, weight=700)
    return svg(300, 300, s)


@P("B10", uses=["B9"])
def b10():
    return f"""
{blackbox_card("B10")}
<p class="lead">We only have an adder. Can it subtract? Yes, with a trick: <b>7 − 3 = 7 + (−3)</b>.
We just need a way to write <b>−3</b> in binary. The trick is called <b>two's complement</b>.</p>
{two(fig(wheel(), "A number circle with 4 bits. Going one step back from 0000 gives 1111. So 1111 means −1."),
 steps([("", "Write 3: <b>0011</b>"), ("", "Flip every bit: <b>1100</b>"), ("", "Add 1: <b>1101</b> = −3"), ("", "Now add: 0111 (7) + 1101 = <b>1</b>0100 → drop the extra 1 → <b>0100 = 4</b> ✔")], 1), "1fr 1fr")}
{two(box("plain", "In the chip", "An <b>XOR</b> gate with one input on 1 <b>flips</b> a bit, and with 0 leaves it alone. So: 8 XORs (two 74LS86) flip B when the line <b>SUBTRACT</b> is 1, and that same line gives the “+1” as the adder's carry-in."),
 convince("Try on paper: 5 − 5. You get 0000 with an extra 1 falling off. Then try 3 − 5: you get 1110 = −2 on the circle."))}
{masri("الفكرة إن مفيش دايرة طرح أصلا! بنقلب البتات ونزود واحد، فالرقم بيبقى بالسالب، وبعدين نجمع عادي. يعني آلة جمع بس، بشوية ذكاء، بقت بتطرح. ودي فكرة الصندوق الأسود: ما غيرناش الـ adder، غيرنا اللي داخل له.")}
"""


def sr_latch():
    s = text(20, 44, "R (reset)", 12, anchor="start", weight=800) + text(20, 174, "S (set)", 12, anchor="start", weight=800)
    s += line(20, 52, 140, 52) + gate("NOR", 160, 40, None, 60, 44) + line(20, 182, 140, 182) + gate("NOR", 160, 160, None, 60, 44)
    # outputs
    s += line(248, 62, 330, 62) + text(336, 66, "Q", 15, "#14A660", "start", 800) + line(248, 182, 330, 182) + text(336, 186, "Q̄", 15, SOFT, "start", 800)
    # cross
    s += poly([(290, 62), (290, 110), (120, 140), (120, 190), (140, 190)], "#F26B1D", 2.5)
    s += poly([(300, 182), (300, 130), (130, 100), (130, 70), (140, 70)], "#2D7FF9", 2.5)
    s += dot(290, 62) + dot(300, 182)
    return svg(380, 220, s)


@P("B11", uses=["B6", "B8"])
def b11():
    return f"""
{blackbox_card("B11")}
<p class="lead">Until now, when you let go of the button, the light goes off. A computer must <b>remember</b>.
The trick: connect a gate's output <b>back</b> into the other gate's input. The circuit holds itself!</p>
{two(fig(sr_latch(), "SR latch: two NOR gates feeding each other (feedback)."),
 parts([("chip","74LS02 (NOR)",1),("btn","Buttons",2),("res","1k pull-down",2),("led","LED",1)]) +
 steps([("", "S → pin 5, R → pin 2."), ("", "Pin 1 (Q) → pin 6. Pin 4 (Q̄) → pin 3."), ("", "Q → LED → 470Ω → ground.")], 1), "1.15fr 1fr")}
{two(convince("Press <b>S</b>: the light turns on… and <b>stays on</b> after you let go. Press <b>R</b>: off, and stays off. This little circuit is <b>1 bit of memory</b>."),
 truth(["S","R","Q"],[[1,0,"1 (set)"],[0,1,"0 (reset)"],[0,0,"keeps it"],[1,1,"⚠ not allowed"]]))}
{two(box("plain", "Better memory: the flip-flop", "Add two gates and a <b>clock</b> input, and the latch only listens at the exact moment the clock ticks. That is a <b>D flip-flop</b>: “D” = data. We need a clock… that is the next box!"),
 word("Latch", "Like the latch on a door: it clicks and stays.", "سقاطة الباب: تقفل وتفضل مقفولة."))}
{masri("السر هنا الـ feedback: البوابة الأولى بتقول للتانية «انا 1»، والتانية بترد «وأنا 0 علشانك»، فيفضلوا ماسكين بعض. ده معنى إن الكهربا «تفتكر». كل الذاكرة في الكومبيوتر مبنية من فكرة زي دي.")}
"""


def sch_555():
    s = rect(150, 40, 110, 150, "#2b2b2b", "#111", 1, 6) + text(205, 120, "555", 18, "#fff", weight=800)
    pins = {8: (150, 60, "8 VCC"), 7: (150, 95, "7 DIS"), 6: (150, 130, "6 THR"), 2: (150, 165, "2 TRIG"),
            4: (260, 60, "4 RESET"), 3: (260, 95, "3 OUT"), 5: (260, 130, "5 CTRL"), 1: (260, 165, "1 GND")}
    for k, (x, y, lab) in pins.items():
        left = x == 150
        s += text(x + (6 if left else -6), y + 4, lab, 10, "#ddd", "start" if left else "end")
    s += vcc(60, 30) + line(60, 30, 60, 60) + line(60, 60, 150, 60) + res_v(100, 60, 35, "1k") + line(100, 95, 150, 95)
    s += res_v(100, 95, 35, "100k + pot") + line(100, 130, 150, 130) + line(120, 130, 120, 165) + line(120, 165, 150, 165)
    s += line(110, 165, 110, 175) + cap_v(110, 175, 30, "1µF") + gnd(110, 205)
    s += line(260, 60, 300, 60) + line(300, 60, 300, 20) + text(305, 24, "+5V", 10, anchor="start")
    s += line(260, 95, 330, 95) + text(336, 99, "CLOCK", 12, "#14A660", "start", 800)
    s += line(260, 130, 290, 130) + cap_v(290, 130, 30, "0.01µF") + gnd(290, 160)
    s += line(260, 165, 270, 165) + gnd(270, 165)
    return svg(400, 230, s)


def square():
    s = poly([(10, 60), (40, 60), (40, 20), (90, 20), (90, 60), (140, 60), (140, 20), (190, 20), (190, 60), (240, 60), (240, 20), (290, 20), (290, 60), (320, 60)], "#14A660", 3)
    s += text(65, 12, "tick", 11) + text(165, 12, "tick", 11) + text(265, 12, "tick", 11)
    return svg(330, 70, s)


@P("B12", uses=["B5", "B11"])
def b12():
    return f"""
{blackbox_card("B12")}
<p class="lead">A computer does one tiny step at a time. Who says <b>“now!”</b>? The <b>clock</b>: a circuit that turns on and off by itself, forever.
Every part listens to the same tick, like musicians following a drummer.</p>
{two(fig(sch_555(), "A 555 timer in “astable” mode (it never rests)."),
 parts([("555","555 timer",1),("res","1k, 100k",2),("cap","1µF, 0.01µF",2),("res","1MΩ potentiometer",1),("led","LED",1)]) + fig(square(), "The output: a square wave."), "1.25fr 1fr")}
{steps([("", "Chip across the gap. Pin 8 and pin 4 → +5V. Pin 1 → ground."), ("", "1k from +5V to pin 7. 100k + the pot from pin 7 to pin 6. Join pin 6 and pin 2."), ("", "1µF from pin 6/2 to ground. 0.01µF from pin 5 to ground."), ("", "Pin 3 → LED → 470Ω → ground. It blinks! Turn the pot: faster / slower.")], 4)}
{two(convince("Speed ≈ 1.44 ÷ ((R1 + 2×R2) × C). With 1k, 100k and 1µF that is about <b>7 ticks a second</b>. Turn the pot to 1M: under 1 tick a second, slow enough to watch every step."),
 word("Hertz (Hz)", "Ticks per second. Named after the scientist Heinrich <b>Hertz</b>.", "هيرتز = عدد النبضات في الثانية. كومبيوترك فيه مليارات (GHz)."))}
{masri("الساعة دي قلب الكومبيوتر. احنا هنخليها بطيئة جدا قصدا، علشان نشوف كل خطوة بعينينا. وكمان هنضيف زرار «خطوة واحدة»: كل ضغطة = تكّة. ده أحسن سلاح وانت بتدوّر على غلطة.")}
{tip("Our computer's clock uses 3 small 555 circuits: auto ticks, a one-tick button, and a switch to choose. Build the blinking one first.", "think")}
"""
