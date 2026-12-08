"""One-image map of the whole build: every step, a DRAWING of what it produces, and where its parts go next.
python map.py  ->  ../02_خريطة_الخطوات.png  (+ map.html)
Drawings reuse the catalog figures (pages_a / pages_b), so map and catalog always match."""
import os
import re
from kit import CATS, BOXES
from svg import breadboard, seven_seg, rect, circ, text, arrow
import pages_a as A
import pages_b as B

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 3600, 2780
INK = "#1d2330"
OUT = []


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def T(x, y, t, size=22, col=INK, weight=400, anchor="start", fam="Nunito", rtl=False):
    d = ' direction="rtl"' if rtl else ""
    OUT.append(f'<text x="{x}" y="{y}" font-family="&quot;{fam}&quot;" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}"{d}>{esc(t)}</text>')


def R(x, y, w, h, fill="#fff", stroke=INK, sw=3, r=18, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def C(x, y, r, fill, stroke=INK, sw=3):
    OUT.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def ARROW(pts, col=INK, sw=5, dash=None, head=True):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    mk = f' marker-end="url(#h{col[1:]})"' if head else ""
    OUT.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{da}{mk}/>')


def EMB(figs, x, y, w, h, gap=14):
    """place one or more catalog SVG figures side by side inside the box (keeps their shape)."""
    n = len(figs)
    fw = (w - gap * (n - 1)) / n
    for k, f in enumerate(figs):
        if not f.lstrip().startswith("<svg"):
            f = f'<svg viewBox="0 0 {VB[0]} {VB[1]}" xmlns="http://www.w3.org/2000/svg">{f}</svg>'
        f = re.sub(r"<svg\b", f'<svg x="{x + k * (fw + gap):.1f}" y="{y}" width="{fw:.1f}" height="{h}" preserveAspectRatio="xMidYMid meet"', f, count=1)
        OUT.append(f)


VB = (500, 150)  # coordinate box for the small drawings made here


def col_of(n):
    return CATS[BOXES[f"B{n}"][2]][1]


def soft_of(n):
    return CATS[BOXES[f"B{n}"][2]][2]


def chip(x, y, label, col, w=None, fs=19):
    w = w or (len(label) * fs * 0.62 + 26)
    R(x, y, w, fs + 16, col, col, 0, (fs + 16) / 2)
    T(x + w / 2, y + fs + 4, label, fs, "#fff", 800, "middle")
    return w


# ---------------- small drawings made for the map ----------------
DIG = {"0": "abcdef", "1": "bc", "2": "abdeg", "3": "abcdg", "4": "bcfg", "5": "acdfg", "6": "acdefg", "7": "abc", "8": "abcdefg", "9": "abcdfg", " ": ""}


def digits(s, x, y, scale=0.5):
    out = ""
    for k, ch in enumerate(s):
        out += f'<g transform="translate({x + k * 74 * scale},{y}) scale({scale})">{seven_seg(DIG[ch])}</g>'
    return out


def mini(chips, leds="", led_col="#e23b3b", extra="", leds2="", led2_col="#2D7FF9"):
    """a module as it will look on the breadboard: chips in a row + its LEDs (1 = on)."""
    s = rect(2, 2, 496, 146, "#fbfbf7", "#c9ced8", 2, 10)
    for r in range(6):
        for c in range(40):
            s += f'<circle cx="{14 + c * 12}" cy="{82 + r * 10}" r="1.6" fill="#d6dae2"/>'
    x = 14
    for lab in chips:
        w = max(62, len(lab) * 8.2 + 18)
        s += rect(x, 16, w, 42, "#22262e", "#22262e", 0, 4)
        s += f'<circle cx="{x + 7}" cy="22" r="2.4" fill="#555"/>'
        s += text(x + w / 2, 43, lab, 13, "#fff", weight=800)
        x += w + 10
    def row(bits, col, y):
        out = ""
        for k, b in enumerate(bits):
            on = b == "1"
            out += circ(24 + k * 22, y, 7.5, col if on else "#f1f2f5", col, 2)
            if on:
                out += f'<circle cx="{24 + k * 22}" cy="{y}" r="13" fill="{col}" opacity=".18"/>'
        return out
    if leds:
        s += row(leds, led_col, 100)
    if leds2:
        s += row(leds2, led2_col, 128)
    return s + extra


def dipsw(x, y, n):
    s = rect(x, y, n * 16 + 10, 34, "#d93636", "#a82020", 2, 4)
    for k in range(n):
        up = k % 3 == 0
        s += rect(x + 7 + k * 16, y + (6 if up else 16), 10, 12, "#fff", "#fff", 0, 2)
    return s


def wave(x, y):
    pts = []
    for k in range(4):
        pts += [(x + k * 34, y + 24), (x + k * 34, y), (x + k * 34 + 17, y), (x + k * 34 + 17, y + 24)]
    return '<polyline points="' + " ".join(f"{a},{b}" for a, b in pts) + '" fill="none" stroke="#14A660" stroke-width="3"/>'


def lap_code(lines, title="python"):
    s = rect(30, 6, 440, 132, "#1e2230", "#1e2230", 0, 10) + rect(30, 6, 440, 22, "#2c3244", "#2c3244", 0, 10)
    for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        s += circ(46 + k * 16, 17, 5, c, c, 0)
    s += text(250, 22, title, 12, "#9aa3b8", weight=700)
    for k, (ln, col) in enumerate(lines):
        s += text(46, 50 + k * 22, ln, 15, col, "start", 700, "Consolas, monospace")
    return s


def asm_fig():
    s = rect(10, 30, 170, 90, "#ECE4FF", "#8B5CF6", 3, 12) + text(95, 70, "LDA 14", 26, INK, weight=800, family="Consolas, monospace")
    s += text(95, 102, "you write", 13, "#8B5CF6", weight=800)
    s += arrow(190, 75, 280, 75, "#8B5CF6", 4)
    s += rect(290, 30, 200, 90, "#fff", INK, 3, 12) + text(390, 70, "0001 1110", 26, INK, weight=800, family="Consolas, monospace")
    s += text(390, 102, "the computer reads", 13, SOFTC, weight=800)
    return s


SOFTC = "#7a8494"


def final_fig():
    s = rect(20, 10, 130, 130, "#fff", INK, 3, 12) + '<path d="M55,45 Q85,20 108,45 Q116,68 85,77 Q120,86 108,116 Q85,138 55,116" fill="none" stroke="#1d2430" stroke-width="8" stroke-linecap="round"/>'
    s += arrow(160, 75, 215, 75, "#E8366F", 4) + rect(222, 40, 120, 70, "#E8366F", INK, 2.5, 12) + text(282, 82, "CNN", 20, "#fff", weight=800)
    s += arrow(348, 75, 400, 75, "#E8366F", 4) + circ(448, 75, 42, "#ffd23f", INK, 3) + text(448, 92, "3", 44, INK, weight=800)
    return s


def b8_board():
    return breadboard(16, [("chip", 5, 14, "74LS08"), ("wire", (1, "T+"), (1, "B+"), "#e23b3b"), ("wire", (2, "T-"), (2, "B-"), "#2D7FF9"),
                           ("wire", (5, "a"), (5, "T+"), "#e23b3b"), ("wire", (11, "j"), (11, "B-"), "#2D7FF9"), ("wire", (5, "i"), (5, "B+"), "#F5A300"),
                           ("wire", (6, "i"), (6, "B+"), "#F5A300"), ("wire", (7, "j"), (13, "j"), "#14A660"), ("led", (13, "g"), (15, "g"), "#ff3b30"),
                           ("res", (15, "j"), (15, "B-"), "470")])


def meter_fig():
    s = rect(60, 50, 120, 54, "#F5A300", INK, 3, 8) + rect(180, 64, 12, 26, INK, INK, 0, 3) + text(120, 85, "AA  1.5V", 16, INK, weight=800)
    s += f'<path d="M192,77 C240,77 250,40 300,40" fill="none" stroke="#e23b3b" stroke-width="4"/><path d="M60,77 C20,77 20,130 120,130 C220,130 250,110 300,110" fill="none" stroke="{INK}" stroke-width="4"/>'
    s += rect(300, 10, 130, 130, "#ffd23f", INK, 3, 14) + rect(318, 26, 94, 44, "#cfe3c8", INK, 2, 6) + text(365, 58, "1.50", 24, INK, weight=800, family="Consolas, monospace")
    s += circ(365, 105, 20, "#333", INK, 2) + text(365, 112, "V", 16, "#fff", weight=800)
    return s


# ---------------- cards ----------------
STATUS = {"apart": ("♻", "#14A660"), "paper": ("✏️", "#8a93a6"), "measure": ("📏", "#8a93a6")}


def card(n, x, y, w, h, figs, build, parts, status, note=None):
    col = col_of(n)
    R(x, y, w, h, "#fff", col, 4, 20)
    OUT.append(f'<rect x="{x}" y="{y}" width="16" height="{h}" rx="8" fill="{col}"/>')
    C(x + 56, y + 46, 30, col, INK, 0)
    T(x + 56, y + 57, str(n), 30, "#fff", 800, "middle", "Baloo 2")
    T(x + 100, y + 56, BOXES[f"B{n}"][1], 30, INK, 800, fam="Baloo 2")
    lab, sc = STATUS[status]
    C(x + w - 40, y + 44, 24, "#fff", sc, 3)
    T(x + w - 40, y + 53, lab, 24, sc, 800, "middle")
    R(x + 30, y + 80, w - 50, 174, "#FAFBFD", "#eceef3", 2, 12)
    EMB(figs, x + 40, y + 86, w - 70, 162)
    yy = y + 288
    T(x + 34, yy, "BUILD", 16, col, 800)
    for k, ln in enumerate(build):
        T(x + 108, yy + k * 27, ln, 21, INK, 700 if k == 0 else 400)
    T(x + 34, y + 342, "PARTS", 16, "#8a93a6", 800)
    T(x + 108, y + 342, parts, 19, "#556")
    if note:
        T(x + 108, y + 368, note, 17, col, 800)


def module(x, y, w, h, title, step, chips_txt, role, drawing):
    col, soft = col_of(step), soft_of(step)
    R(x, y, w, h, soft, col, 4, 16)
    T(x + 22, y + 44, title, 30, INK, 800, fam="Baloo 2")
    chip(x + w - 128, y + 14, f"STEP {step}", col, 112, 18)
    T(x + 22, y + 80, chips_txt, 19, "#334")
    T(x + 22, y + 108, role, 19, col, 800)
    EMB([drawing], x + 16, y + 122, w - 32, h - 134)


def lap(n, x, y, w, h, build, figs, star=False):
    col = col_of(n)
    R(x, y, w, h, "#FFF0F5" if star else "#fff", col, 6 if star else 3, 16)
    C(x + 40, y + 40, 24, col, INK, 0)
    T(x + 40, y + 49, str(n), 24, "#fff", 800, "middle", "Baloo 2")
    T(x + 76, y + 50, BOXES[f"B{n}"][1], 26, INK, 800, fam="Baloo 2")
    for k, ln in enumerate(build):
        T(x + 22, y + 86 + k * 26, ln, 20, INK if k == 0 else "#445", 700 if k == 0 else 400)
    EMB(figs, x + 20, y + 124, w - 40, h - 134)


def build_svg():
    OUT.clear()
    cols = {INK, "#14A660", "#F26B1D", "#2D7FF9", "#E8366F", "#8B5CF6", "#F5A300", "#8a93a6"}
    defs = "".join(
        f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        for c in cols)
    OUT.append(f"<defs>{defs}</defs>")
    OUT.append(f'<rect width="{W}" height="{H}" fill="#FFFDF7"/>')

    T(40, 78, "BUILD A COMPUTER FROM SCRATCH · the map of every step", 54, INK, 800, fam="Baloo 2")
    T(W - 40, 78, "خريطة كل خطوة: بنبني ايه، شكله ايه، والقطع بتروح فين", 40, "#556", 700, "end", "Baloo Bhaijaan 2")

    # ---------------- zone 1: the parts box
    R(30, 130, 390, 2470, "#F3F5F9", INK, 4, 26)
    T(225, 190, "🧰 ONE PARTS BOX", 34, INK, 800, "middle", "Baloo 2")
    T(225, 228, "شنطة قطع واحدة", 26, "#556", 700, "middle", "Baloo Bhaijaan 2")
    kit = [("THE COMPUTER KIT", None), ("(Ben Eater's list)", None), ("14 breadboards + wire", 1), ("resistors · capacitors", 1), ("LEDs ×85 · 7-segment ×4", 1),
           ("555 timer ×4", 1), ("74LS gates: 00 02 04", 1), ("   08 32 86 107", 1), ("74LS138 139 157", 1), ("74LS161 173 245", 1), ("74LS273 283", 1),
           ("74189 RAM ×2", 1), ("28C16 EEPROM ×3", 1), ("switches + buttons", 1)]
    y = 290
    for t, b in kit:
        if b is None:
            big = t.startswith("THE")
            T(60, y, t, 22 if big else 19, INK if big else "#8a93a6", 800 if big else 700)
            y += 32
        else:
            C(66, y - 7, 6, "#2D7FF9", INK, 0)
            T(84, y, t, 21, "#334")
            y += 34
    y += 30
    R(52, y, 346, 430, "#fff", "#F26B1D", 3, 16, "10 8")
    T(72, y + 40, "SMALL EXTRAS", 22, "#F26B1D", 800)
    for k, t in enumerate(["multimeter", "5V power supply", "3 × NPN transistor", "2 × relay + 2 × 1N4007", "Arduino Nano + 2 × 74HC595", "   (+ 1 small breadboard)", "spares: 3 LEDs, 1 × 74LS08"]):
        T(80, y + 82 + k * 44, t, 21, "#334")
    y += 470
    T(225, y + 40, "Steps 0–11 borrow from here", 21, "#14A660", 800, "middle")
    T(225, y + 72, "and give everything back ♻", 21, "#14A660", 800, "middle")
    T(225, y + 118, "Steps 12–20 take parts", 21, "#2D7FF9", 800, "middle")
    T(225, y + 150, "out for good 📌", 21, "#2D7FF9", 800, "middle")

    # ---------------- zone 2: experiments 0–11
    gx, gy, cw, chh, gapx, gapy = 520, 200, 500, 380, 26, 26
    T(gx, 168, "STEPS 0–11 · LEARN BY BUILDING", 32, INK, 800, fam="Baloo 2")
    T(gx + 2 * cw + gapx, 168, "نبني، نفهم، نفك", 26, "#556", 700, "end", "Baloo Bhaijaan 2")
    exps = [
        (0, [meter_fig()], ["a battery measured: 1.5 V", "nothing to build yet"], "multimeter, 2 × AA", "measure"),
        (1, [A.bb_led(), A.sch_led()], ["your first light", "5V → 470Ω → LED → ground"], "board, LED, 470Ω, 5V", "apart"),
        (2, [A.sch_series(), A.sch_parallel()], ["in a line = AND", "side by side = OR"], "2 buttons, LED, 470Ω", "apart"),
        (3, [A.relay_fig()], ["AND from 2 clicking relays", "electricity moves a switch"], "2 relays, 2 × 1N4007, LED", "apart"),
        (4, [A.valve_fig()], ["a one-way light", "flip the diode: it stops"], "1N4007 (from step 3), LED", "apart"),
        (5, [A.bb_transistor(), A.sch_not()], ["a transistor switch", "+ the first NOT gate"], "1 NPN, 10k, 1k, LED", "apart"),
        (6, [A.sch_nand(), A.sch_nor()], ["NAND, take apart, then NOR", "(same 2 transistors)"], "2 NPN, 10k, 1k, 2 buttons", "apart"),
        (7, [A.binary_fig()], ["count to 31 on one hand", "binary table 0–15"], "paper and pencil", "paper"),
        (8, [b8_board()], ["a 74LS08 chip lights an LED", "4 AND gates in one chip"], "74LS08, LED, 470Ω", "apart"),
        (9, [A.half_adder()], ["half adder: 1 + 1 = 10", "SUM + CARRY lights"], "74LS86, 74LS08, 2 buttons", "apart"),
        (10, [A.wheel()], ["A − B with XOR flips", "(two's complement)"], "74LS86 + the adder", "apart"),
        (11, [A.sr_latch()], ["SR latch: the light stays on", "= 1 bit of memory"], "74LS02, 2 buttons, LED", "apart"),
    ]
    notes = {9: "idea → ALU (step 14)", 10: "idea → ALU (step 14)", 11: "idea → registers (step 13)", 3: "relays → drawer", 8: "chips → step 13+"}
    for k, (n, f, b, p, s) in enumerate(exps):
        x = gx + (k % 2) * (cw + gapx)
        y = gy + (k // 2) * (chh + gapy)
        card(n, x, y, cw, chh, f, b, p, s, notes.get(n))
    for k in range(6):
        y = gy + k * (chh + gapy) + chh / 2
        ARROW([(426, y - 14), (510, y - 14)], "#14A660", 5)
        ARROW([(510, y + 14), (430, y + 14)], "#14A660", 5, "3 9")
    T(470, gy - 6, "borrow", 18, "#14A660", 800, "middle")

    # ---------------- zone 3: the computer (steps 12–20)
    bx, by, bw, bh = 1600, 200, 1240, 1980
    T(bx, 168, "STEPS 12–20 · THE COMPUTER", 32, INK, 800, fam="Baloo 2")
    T(bx + bw, 168, "📌 كله بيفضل", 26, "#2D7FF9", 700, "end", "Baloo Bhaijaan 2")
    R(bx, by, bw, bh, "#EEF1F6", INK, 4, 26)
    busx = bx + bw / 2 - 30
    R(busx, by + 40, 60, bh - 80, "#FFD23F", INK, 3, 10)
    OUT.append(f'<text x="{busx + 30}" y="{by + bh / 2}" font-family="&quot;Baloo 2&quot;" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" transform="rotate(-90 {busx + 30} {by + bh / 2})">BUS · 8 wires · step 13</text>')
    mw, mh = 560, 290
    lx, rx = bx + 26, busx + 60 + 24
    left = [("Clock", 12, "555 ×3 · 74LS04 · 08 · 32", "ticks: auto or one-step button",
             mini(["555", "555", "555", "74LS04", "74LS08", "74LS32"], "1", "#2D7FF9", wave(330, 90))),
            ("Program counter", 16, "74LS161 · 74LS245", "which line are we on?",
             mini(["74LS161", "74LS245"], "0011", "#14A660")),
            ("Address reg. (MAR)", 15, "74LS173 · 74LS157 · DIP-4", "which RAM flat?",
             mini(["74LS173", "74LS157"], "1110", "#F5A300", dipsw(330, 88, 4))),
            ("RAM · 16 bytes", 15, "74189 ×2 · 74LS157 · 04 · 245 · DIP-8", "the program + the data",
             mini(["74189", "74189", "74LS157", "74LS04", "74LS245"], "00011110", "#e23b3b", dipsw(330, 88, 8))),
            ("Instruction reg. (IR)", 13, "74LS173 ×2 · 74LS245", "the order we are doing now",
             mini(["74LS173", "74LS173", "74LS245"], "0001", "#2D7FF9", "", "1110", "#F5A300")),
            ("Control unit", 18, "74LS161 · 138 · 28C16 ×2 (microcode)", "the conductor: who talks, who listens",
             mini(["74LS161", "74LS138", "28C16", "28C16", "74LS04"], "0100000100000000", "#2D7FF9"))]
    right = [("Register A", 13, "74LS173 ×2 · 74LS245", "holds one number",
              mini(["74LS173", "74LS173", "74LS245"], "00101010")),
             ("ALU", 14, "74LS283 ×2 · 74LS86 ×2 · 74LS245", "A + B  or  A − B",
              mini(["74LS283", "74LS283", "74LS86", "74LS86", "74LS245"], "00101010")),
             ("Register B", 13, "74LS173 ×2", "the second number",
              mini(["74LS173", "74LS173"], "00001110")),
             ("Flags", 20, "74LS173 + zero check", "carry? zero? → decisions",
              mini(["74LS173", "zero check"], "01", "#F26B1D", text(26, 136, "C", 13, INK, weight=800) + text(48, 136, "Z", 13, INK, weight=800))),
             ("Output + display", 17, "74LS273 · 28C16 · 555 · 107 · 139", "shows 42 on 4 digits",
              mini(["74LS273", "28C16", "555", "74LS107", "74LS139"], "", "#e23b3b", digits("  42", 160, 70, 0.6)))]
    stp = (bh - 60) / 6
    for i, (t, s, c, r, d) in enumerate(left):
        y = by + 30 + i * stp + (stp - mh) / 2
        module(lx, y, mw, mh, t, s, c, r, d)
        ARROW([(lx + mw, y + 60), (busx, y + 60)], INK, 4, head=False)
    stp2 = (bh - 60) / 5
    for i, (t, s, c, r, d) in enumerate(right):
        y = by + 30 + i * stp2 + (stp2 - mh) / 2
        module(rx, y, mw, mh, t, s, c, r, d)
        ARROW([(busx + 60, y + 60), (rx, y + 60)], INK, 4, head=False)

    py = by + bh + 30
    for k, (num, title, l1, l2, shown) in enumerate([(19, "First program", "LDA · ADD · OUT · HLT", "28 + 14  →  shows 42", "  42"),
                                                     (20, "Decisions & loops", "+ the Flags board · JZ · JC", "3 × 4 by adding  →  shows 12", "  12")]):
        x = bx + k * (bw / 2 + 10)
        w = bw / 2 - 10
        R(x, py, w, 170, "#DCEAFF", "#2D7FF9", 4, 18)
        C(x + 46, py + 46, 28, "#2D7FF9", INK, 0)
        T(x + 46, py + 56, str(num), 28, "#fff", 800, "middle", "Baloo 2")
        T(x + 86, py + 56, title, 30, INK, 800, fam="Baloo 2")
        T(x + 26, py + 104, l1, 21, INK, 700)
        T(x + 26, py + 138, l2, 21, "#2D7FF9", 800)
        EMB([f'<svg viewBox="0 0 300 90">{rect(0, 0, 300, 90, "#111", "#111", 0, 10)}{digits(shown, 10, 10, 0.65)}</svg>'], x + w - 220, py + 70, 200, 80)
        ARROW([(x + 150, py), (x + 150, by + bh + 4)], "#2D7FF9", 4)

    ay = py + 200
    R(bx, ay, bw, 140, "#FFF4D6", "#F26B1D", 3, 18, "12 8")
    T(bx + 26, ay + 44, "🔧 EEPROM programmer (a tool, not part of the computer)", 24, "#F26B1D", 800)
    T(bx + 26, ay + 82, "laptop → Arduino Nano + 2 × 74HC595 → burns the 3 × 28C16", 20, "#445")
    T(bx + 26, ay + 112, "display table (step 17) + microcode (step 18)", 20, "#445")
    EMB([f'<svg viewBox="0 0 330 100">{rect(10, 20, 80, 52, "#2c3244", INK, 2, 6)}{rect(0, 72, 100, 10, "#9aa3b8", INK, 2, 3)}{arrow(105, 50, 145, 50, INK, 3)}'
         f'{rect(150, 25, 80, 50, "#1c6fb8", INK, 2, 6)}{text(190, 56, "Nano", 14, "#fff", weight=800)}{arrow(235, 50, 268, 50, INK, 3)}'
         f'{rect(272, 30, 56, 40, "#22262e", "#22262e", 0, 4)}{text(300, 55, "28C16", 11, "#fff", weight=800)}</svg>'], bx + bw - 360, ay + 14, 330, 112)

    # ---------------- zone 4: the laptop (21–29)
    zx, zw = 2890, 680
    T(zx, 168, "STEPS 21–29 · ON YOUR LAPTOP", 32, INK, 800, fam="Baloo 2")
    T(zx + zw, 168, "💻", 30, INK, 700, "end")
    code = [("def assemble(lines):", "#c3e88d"), ("  op = OPS[word] * 16", "#89ddff"), ("print(assemble(prog))", "#ffcb6b"), ("['00011110', ...]", "#f78c6c")]
    labs = [(21, ["words instead of 0s and 1s", "LDA, ADD, JMP… you translate by hand"], [asm_fig()]),
            (22, ["the language tower", "machine → assembly → C → Python"], [B.stairs()]),
            (23, ["an assembler for OUR computer", "← Python prints the bits for our RAM"], [lap_code(code)]),
            (24, ["a number machine: y = w·x + b", "+ its graph"], [B.machine_fig()]),
            (25, ["an AND neuron, in Python", "← and on our computer (13 of 16 bytes)"], [B.neuron_fig()]),
            (26, ["a neuron that learns", "guess → mistake → nudge the weights"], [B.hill_fig()]),
            (27, ["your digit as 28 × 28 numbers", "= 784 pixels (MNIST)"], [B.pixel_fig()]),
            (28, ["a small CNN (PyTorch)", "filters that find edges"], [B.conv_fig()]),
            (29, ["🏆 FINAL: draw a digit", "→ the machine says 0–9"], [final_fig()])]
    lg = 18
    lh = (2410 - 8 * lg) / 9
    lpos = {}
    for i, (n, b, f) in enumerate(labs):
        y = 200 + i * (lh + lg)
        lap(n, zx, y, zw, lh, b, f, star=(n == 29))
        lpos[n] = y
        if i:
            ARROW([(zx + zw - 40, y - lg + 2), (zx + zw - 40, y - 2)], col_of(n), 3)
    for n in (23, 25):
        ARROW([(zx - 4, lpos[n] + 80), (bx + bw + 8, lpos[n] + 80)], col_of(n), 4)
    ARROW([(bx + bw, by + 30), (zx - 8, 230)], "#8B5CF6", 4)

    ly = H - 70
    R(30, ly - 50, W - 60, 90, "#fff", "#d5d9e2", 2, 20)
    items = [("♻ take apart: parts go back in the box", "#14A660"), ("📌 stays inside the computer", "#2D7FF9"),
             ("💻 on the laptop, no parts", "#8B5CF6"), ("idea → = the idea carries on", "#14A660"), ("STEP N = where it is built", INK)]
    x = 60
    for t, c in items:
        T(x, ly + 6, t, 24, c, 800)
        x += len(t) * 13.5 + 90
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(OUT)}</svg>'


FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Baloo+Bhaijaan+2:wght@500;700&family=Nunito:wght@400;700;800&display=block" rel="stylesheet">'


def main():
    svgs = build_svg()
    html = (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>html,body{{margin:0}} svg{{font-family:Nunito}}</style></head>'
            f'<body>{svgs}</body></html>')
    hp = os.path.join(HERE, "map.html")
    open(hp, "w", encoding="utf-8").write(html)
    out = os.path.join(os.path.dirname(HERE), "02_خريطة_الخطوات.png")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge")
        pg = br.new_page(viewport={"width": W, "height": H})
        pg.goto("file:///" + hp.replace("\\", "/"))
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        pg.screenshot(path=out, full_page=False)
        br.close()
    print("PNG:", out)


if __name__ == "__main__":
    main()
