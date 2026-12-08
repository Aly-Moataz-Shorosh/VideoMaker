"""Shared catalog pieces: categories, box registry, page components, mascot, part icons."""
from svg import svg, rect, circ, line, text, poly, arrow, INK, SOFT

CATS = {
    "A": ("Electricity", "#F5A300", "#FFF4D6"),
    "B": ("Semiconductors", "#F26B1D", "#FFE6D6"),
    "C": ("Math & Memory", "#14A660", "#DDF5E8"),
    "D": ("The Computer", "#2D7FF9", "#DCEAFF"),
    "E": ("Programming", "#8B5CF6", "#ECE4FF"),
    "F": ("Artificial Intelligence", "#E8366F", "#FFE0EA"),
}

# id: (number, name, category, input, output)
BOXES = {
    "B0": (0, "Electricity", "A", "battery", "push on tiny charges"),
    "B1": (1, "Circuit & Breadboard", "A", "5 volts", "LED light"),
    "B2": (2, "Switch = 0 and 1", "A", "your finger", "light on / off"),
    "B3": (3, "Relay", "A", "small current", "a switch that clicks"),
    "B4": (4, "Diode", "B", "current", "one way only"),
    "B5": (5, "Transistor", "B", "tiny current", "big current on / off"),
    "B6": (6, "Logic Gates", "B", "0 / 1 inputs", "0 / 1 by a rule"),
    "B7": (7, "Binary", "B", "a number", "0s and 1s"),
    "B8": (8, "Chips (ICs)", "B", "pins in", "pins out"),
    "B9": (9, "Adder", "C", "two numbers", "their sum"),
    "B10": (10, "Subtract", "C", "two numbers", "the difference"),
    "B11": (11, "Memory (Latch)", "C", "a short 1", "a 1 that stays"),
    "B12": (12, "Clock", "C", "power", "tick, tick, tick"),
    "B13": (13, "Register & Bus", "D", "a number + 'save'", "the saved number"),
    "B14": (14, "ALU", "D", "A and B", "A+B or A−B"),
    "B15": (15, "RAM", "D", "an address", "the stored number"),
    "B16": (16, "Program Counter", "D", "tick", "next step number"),
    "B17": (17, "Display", "D", "binary", "a digit you can read"),
    "B18": (18, "Control Unit", "D", "an instruction", "small steps"),
    "B19": (19, "First Program", "D", "a program", "an answer"),
    "B20": (20, "Decisions & Loops", "D", "a flag", "jump or not"),
    "B21": (21, "Assembly", "E", "words like ADD", "machine numbers"),
    "B22": (22, "Languages", "E", "easy code", "machine code"),
    "B23": (23, "Python", "E", "python code", "actions"),
    "B24": (24, "Function", "F", "a number", "another number"),
    "B25": (25, "Neuron", "F", "numbers × weights", "a decision"),
    "B26": (26, "Learning", "F", "a mistake", "better weights"),
    "B27": (27, "Images are Numbers", "F", "a picture", "a grid of numbers"),
    "B28": (28, "CNN", "F", "an image", "patterns found"),
    "B29": (29, "Reads Your Handwriting", "F", "your drawing", "the digit 0–9"),
}

PAGE_OF = {}  # filled by build.py: box id -> first page number

# what happens to the parts after each box (one parts box for everything)
APART = "♻ take it apart after: the parts go back in the box"
KEEP = "📌 it stays: part of the computer"
REUSE = {"B0": "📖 nothing to build yet", "B7": "✏️ paper and pencil only",
         "B12": "📌 keep it: it becomes the computer's clock",
         "B25": "💻 your laptop + 📌 our computer"}
for _b in ("B1", "B2", "B3", "B4", "B5", "B6", "B8", "B9", "B10", "B11"):
    REUSE[_b] = APART
for _b in ("B13", "B14", "B15", "B16", "B17", "B18", "B19", "B20"):
    REUSE[_b] = KEEP
for _b in ("B21", "B22", "B23", "B24", "B26", "B27", "B28", "B29"):
    REUSE.setdefault(_b, "💻 on your laptop")

SEEN = {}     # part key -> box number where it was first used
CUR = [None]  # box being rendered (set by build.py)


def reset_seen():
    SEEN.clear()


def cat_of(bid):
    return CATS[BOXES[bid][2]]


def ref(bid, short=False):
    n, name, c, *_ = BOXES[bid]
    col = CATS[c][1]
    p = PAGE_OF.get(bid, "?")
    if short:
        return f'<span class="ref" style="--c:{col}">Box {n} · p.{p}</span>'
    return f'<span class="ref" style="--c:{col}">Box {n} “{name}” · p.{p}</span>'


# ---------------- components ----------------
def blackbox_card(bid):
    n, name, c, i, o = BOXES[bid]
    col = CATS[c][1]
    s = rect(2, 18, 150, 44, "#fff", "#c8ccd4", 1.5, 22) + text(77, 45, i, 13)
    s += arrow(156, 40, 196, 40, col, 3)
    s += rect(200, 4, 190, 72, "#161b24", col, 4, 14)
    s += text(295, 36, name, 15, "#fff", weight=800) + text(295, 58, "BLACK BOX", 10, col, weight=800)
    s += arrow(394, 40, 434, 40, col, 3)
    s += rect(438, 18, 160, 44, "#fff", "#c8ccd4", 1.5, 22) + text(518, 45, o, 13)
    s += text(77, 12, "IN", 9, SOFT, weight=800) + text(518, 12, "OUT", 9, SOFT, weight=800)
    return f'<div class="bbcard">{svg(600, 80, s)}</div>'


def parts(items, track=True):
    """items: (icon, label, qty). A part used in an earlier box gets a ♻ badge: take it from the box."""
    cells, again = "", False
    for i, lab, q in items:
        key = lab.split(" ")[0] if i in ("chip", "555", "eeprom") else i
        badge = ""
        if track and CUR[0]:
            if key in SEEN:
                badge, again = f'<span class="re">♻ Box {SEEN[key]}</span>', True
            else:
                SEEN[key] = BOXES[CUR[0]][0]
        cells += f'<div class="part"><div class="pic">{ICONS[i]()}</div><div class="pl">{lab}</div><div class="qty">×{q}{badge}</div></div>'
    return f'<div class="parts"><div class="ph">YOU NEED</div><div class="plist">{cells}</div></div>'


def steps(items, cols=2):
    cells = "".join(
        f'<div class="step"><div class="sn">{k+1}</div><div class="sfig">{fig}</div><div class="st">{t}</div></div>'
        for k, (fig, t) in enumerate(items))
    return f'<div class="steps c{cols}">{cells}</div>'


def box(kind, title, body, rtl=False):
    d = ' dir="rtl"' if rtl else ""
    return f'<div class="note {kind}"{d}><div class="nt">{title}</div><div class="nb">{body}</div></div>'


def masri(body):
    return box("masri", "بالمصري 🇪🇬", body, rtl=True)


def convince(body):
    return box("convince", "🔬 Convince me!", body)


def word(en, meaning, ar):
    return (f'<div class="word"><div class="wen">{en}</div><div class="wm">{meaning}</div>'
            f'<div class="war" dir="rtl">{ar}</div><div class="wtag">THE WORD</div></div>')


def questions(why=None, what=None, lost=None):
    q = ""
    if why:
        q += f'<div class="q"><b>Why?</b> {why}</div>'
    if what:
        q += f'<div class="q"><b>What does it mean?</b> {what}</div>'
    if lost:
        q += f'<div class="q"><b>I don\'t get it…</b> {lost}</div>'
    return f'<div class="qs"><div class="qh">ASK THE RIGHT QUESTION</div>{q}</div>'


def tip(body, mood="happy"):
    return f'<div class="tip"><div class="mas">{mascot(mood)}</div><div class="tb">{body}</div></div>'


def buy(body):
    return box("buy", "🛒 Close the box: buy it ready", body)


def truth(headers, rows):
    h = "".join(f"<th>{x}</th>" for x in headers)
    r = "".join("<tr>" + "".join(f'<td class="v{v}">{v}</td>' for v in row) + "</tr>" for row in rows)
    return f'<table class="tt"><tr>{h}</tr>{r}</table>'


def two(a, b, ratio="1fr 1fr"):
    return f'<div class="two" style="grid-template-columns:{ratio}"><div class="col">{a}</div><div class="col">{b}</div></div>'


def fig(s, cap=None, w=None):
    st = f' style="max-width:{w}"' if w else ""
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<div class="figure"{st}>{s}{c}</div>'


def h(t):
    return f'<h3>{t}</h3>'


# ---------------- mascot "Bit" (a little LED) ----------------
def mascot(mood="happy", col="#FF5A5F"):
    s = f'<path d="M20,52 L20,30 A20,20 0 0 1 60,30 L60,52 Z" fill="{col}" stroke="{INK}" stroke-width="2.5"/>'
    s += f'<ellipse cx="32" cy="24" rx="5" ry="8" fill="#fff" opacity=".55"/>'
    s += rect(14, 52, 52, 8, "#d9d9d9", INK, 2.5, 3)
    s += line(30, 60, 30, 76, INK, 3) + line(50, 60, 50, 80, INK, 3)
    s += circ(33, 36, 3.2, INK, INK, 0) + circ(47, 36, 3.2, INK, INK, 0)
    if mood == "happy":
        s += f'<path d="M33,44 Q40,51 47,44" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    elif mood == "think":
        s += line(35, 46, 45, 45, INK, 2.5)
    else:  # wow
        s += circ(40, 46, 3.5, INK, INK, 0)
    s += line(8, 18, 2, 12, "#FFB800", 3) + line(72, 18, 78, 12, "#FFB800", 3) + line(40, 4, 40, -3, "#FFB800", 3)
    return svg(80, 84, f'<g transform="translate(0,4)">{s}</g>', "mascot")


# ---------------- part icons (60x60) ----------------
def _ic(body):
    return svg(60, 60, body, "icon")


def ic_led(col="#e23b3b"):
    return _ic(f'<path d="M20,32 L20,18 A10,10 0 0 1 40,18 L40,32 Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
               + rect(16, 32, 28, 5, "#ddd", INK, 2, 1) + line(25, 37, 25, 56, "#888", 2.5) + line(35, 37, 35, 52, "#888", 2.5))


def ic_res():
    return _ic(line(2, 30, 58, 30, "#888", 2.5) + rect(14, 22, 32, 16, "#e8cf9a", "#8a6d3b", 2, 7)
               + rect(20, 22, 3, 16, "#a33", "#a33", 0, 0) + rect(28, 22, 3, 16, "#333", "#333", 0, 0) + rect(36, 22, 3, 16, "#c90", "#c90", 0, 0))


def ic_batt():
    return _ic(rect(8, 18, 40, 24, "#333", INK, 2, 4) + rect(8, 18, 14, 24, "#d4a017", INK, 2, 4) + rect(48, 25, 5, 10, "#888", INK, 1.5, 1)
               + text(36, 35, "+", 14, "#fff", weight=800))


def ic_wire():
    return _ic('<path d="M6,48 C20,4 40,60 54,12" fill="none" stroke="#2D7FF9" stroke-width="4" stroke-linecap="round"/>'
               '<path d="M6,56 C24,20 36,64 54,24" fill="none" stroke="#e23b3b" stroke-width="4" stroke-linecap="round"/>')


def ic_chip(lab="74LS"):
    s = rect(10, 16, 40, 28, "#2b2b2b", "#111", 1, 3)
    for i in range(4):
        s += rect(14 + i * 9, 10, 4, 6, "#bbb", "#888", 1, 0) + rect(14 + i * 9, 44, 4, 6, "#bbb", "#888", 1, 0)
    return _ic(s + text(30, 34, lab, 8, "#fff", weight=700))


def ic_btn():
    return _ic(rect(14, 22, 32, 24, "#333", INK, 2, 3) + circ(30, 34, 8, "#d33", INK, 2) + line(16, 46, 16, 54, "#888", 2) + line(44, 46, 44, 54, "#888", 2))


def ic_tr():
    return _ic('<path d="M16,34 L44,34 L44,18 A14,10 0 0 0 16,18 Z" fill="#222"/>' + line(22, 34, 22, 54, "#888", 2.5) + line(30, 34, 30, 54, "#888", 2.5) + line(38, 34, 38, 54, "#888", 2.5))


def ic_relay():
    return _ic(rect(10, 12, 40, 34, "#1f5fbf", INK, 2, 3) + text(30, 33, "5V", 11, "#fff", weight=700) + "".join(line(16 + i * 9, 46, 16 + i * 9, 54, "#888", 2) for i in range(4)))


def ic_diode():
    return _ic(line(2, 30, 58, 30, "#888", 2.5) + rect(18, 23, 24, 14, "#222", INK, 1, 6) + rect(34, 23, 4, 14, "#ddd", "#ddd", 0, 0))


def ic_cap():
    return _ic('<ellipse cx="30" cy="24" rx="14" ry="11" fill="#f2c14e" stroke="#111" stroke-width="2"/>' + line(24, 34, 24, 54, "#888", 2.5) + line(36, 34, 36, 54, "#888", 2.5))


def ic_board():
    s = rect(4, 12, 52, 36, "#f4f1ea", "#bdb5a3", 2, 4)
    for x in range(10, 54, 6):
        for y in (20, 26, 34, 40):
            s += rect(x, y, 2.5, 2.5, "#5b5548", "#5b5548", 0, 0)
    return _ic(s)


def ic_supply():
    return _ic(rect(10, 14, 40, 32, "#333", INK, 2, 4) + text(30, 35, "5V", 13, "#7CFC00", weight=800) + line(18, 46, 18, 56, "#d33", 3) + line(42, 46, 42, 56, "#33d", 3))


def ic_meter():
    return _ic(rect(14, 4, 32, 52, "#f2c14e", INK, 2, 5) + rect(19, 9, 22, 12, "#cfe8cf", INK, 1.5, 2) + text(30, 19, "5.0", 9, INK, weight=700) + circ(30, 36, 8, "#333", INK, 1.5))


def ic_seg():
    from svg import seven_seg
    return _ic(f'<g transform="translate(14,4) scale(.48)">{seven_seg("abcdefg")}</g>')


def ic_dip():
    s = rect(10, 20, 40, 20, "#d33", INK, 2, 3)
    for i in range(4):
        s += rect(14 + i * 9, 24, 5, 8, "#fff", INK, 1, 1)
    return _ic(s)


def ic_laptop():
    return _ic(rect(12, 12, 36, 24, "#333", INK, 2, 3) + rect(15, 15, 30, 18, "#9cd3ff", "#9cd3ff", 0, 1) + rect(6, 38, 48, 6, "#888", INK, 2, 2))


def ic_eeprom():
    return ic_chip("28C16")


def ic_555():
    return ic_chip("555")


ICONS = {"led": ic_led, "res": ic_res, "batt": ic_batt, "wire": ic_wire, "chip": ic_chip, "btn": ic_btn,
         "tr": ic_tr, "relay": ic_relay, "diode": ic_diode, "cap": ic_cap, "board": ic_board, "supply": ic_supply,
         "meter": ic_meter, "seg": ic_seg, "dip": ic_dip, "laptop": ic_laptop, "eeprom": ic_eeprom, "555": ic_555}
