"""One-image map of the whole build: every step, what it produces, and where its parts go next.
python map.py  ->  ../02_خريطة_الخطوات.png  (+ map.html)"""
import os
from kit import CATS, BOXES

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 3300, 2160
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


def ARROW(pts, col=INK, sw=5, dash=None, head=True, both=False):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    mk = f' marker-end="url(#h{col[1:]})"' if head else ""
    if both:
        mk += f' marker-start="url(#t{col[1:]})"'
    OUT.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{da}{mk}/>')


def CURVE(x1, y1, x2, y2, col, sw=5, dash=None, bend=0.5):
    mx = x1 + (x2 - x1) * bend
    da = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{da} marker-end="url(#h{col[1:]})"/>')


def col_of(n):
    return CATS[BOXES[f"B{n}"][2]][1]


def soft_of(n):
    return CATS[BOXES[f"B{n}"][2]][2]


def chip(x, y, label, col, w=None, fs=19):
    w = w or (len(label) * fs * 0.62 + 26)
    R(x, y, w, fs + 16, col, col, 0, (fs + 16) / 2)
    T(x + w / 2, y + fs + 4, label, fs, "#fff", 800, "middle")
    return w


STATUS = {"apart": ("♻ take apart", "#14A660"), "paper": ("✏️ paper only", "#8a93a6"), "measure": ("📏 just measure", "#8a93a6")}


def card(n, x, y, w, h, build, parts, status, note=None):
    col, soft = col_of(n), soft_of(n)
    R(x, y, w, h, "#fff", col, 4, 20)
    OUT.append(f'<rect x="{x}" y="{y}" width="16" height="{h}" rx="8" fill="{col}"/>')
    C(x + 56, y + 46, 30, col, INK, 0)
    T(x + 56, y + 57, str(n), 30, "#fff", 800, "middle", "Baloo 2")
    T(x + 100, y + 56, BOXES[f"B{n}"][1], 30, INK, 800, fam="Baloo 2")
    yy = y + 98
    T(x + 34, yy, "BUILD", 16, col, 800)
    for k, ln in enumerate(build):
        T(x + 108, yy + k * 28, ln, 22, INK, 700 if k == 0 else 400)
    yy += len(build) * 28 + 10
    if parts:
        T(x + 34, yy, "PARTS", 16, "#8a93a6", 800)
        T(x + 108, yy, parts, 20, "#556")
    lab, sc = STATUS[status]
    sw = len(lab) * 12 + 30
    R(x + 30, y + h - 54, sw, 36, "#fff", sc, 3, 18)
    T(x + 30 + sw / 2, y + h - 29, lab, 19, sc, 800, "middle")
    if note:
        T(x + w - 22, y + h - 18, note, 18, col, 800, "end")


def module(x, y, w, h, title, step, chips_txt, role):
    col, soft = col_of(step), soft_of(step)
    R(x, y, w, h, soft, col, 4, 16)
    T(x + 22, y + 44, title, 30, INK, 800, fam="Baloo 2")
    chip(x + w - 128, y + 14, f"STEP {step}", col, 112, 18)
    T(x + 22, y + 82, chips_txt, 19, "#334")
    T(x + 22, y + 112, role, 19, col, 800)


def lap(n, x, y, w, h, build, star=False):
    col = col_of(n)
    R(x, y, w, h, "#FFF0F5" if star else "#fff", col, 6 if star else 3, 16)
    C(x + 40, y + 40, 24, col, INK, 0)
    T(x + 40, y + 49, str(n), 24, "#fff", 800, "middle", "Baloo 2")
    T(x + 76, y + 50, BOXES[f"B{n}"][1], 26, INK, 800, fam="Baloo 2")
    for k, ln in enumerate(build):
        T(x + 22, y + 88 + k * 27, ln, 20, INK if k == 0 else "#445", 700 if k == 0 else 400)


def build_svg():
    OUT.clear()
    # arrow heads for every colour used
    cols = {INK, "#14A660", "#F26B1D", "#2D7FF9", "#E8366F", "#8B5CF6", "#F5A300", "#8a93a6"}
    defs = "".join(
        f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        f'<marker id="t{c[1:]}" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        for c in cols)
    OUT.append(f"<defs>{defs}</defs>")
    OUT.append(f'<rect width="{W}" height="{H}" fill="#FFFDF7"/>')

    # ---------------- title
    T(40, 78, "BUILD A COMPUTER FROM SCRATCH · the map of every step", 54, INK, 800, fam="Baloo 2")
    T(W - 40, 78, "خريطة كل خطوة: بنبني ايه، والقطع بتروح فين", 40, "#556", 700, "end", "Baloo Bhaijaan 2")

    # ---------------- zone 1: the parts box
    R(30, 130, 390, 1880, "#F3F5F9", INK, 4, 26)
    T(225, 190, "🧰 ONE PARTS BOX", 34, INK, 800, "middle", "Baloo 2")
    T(225, 228, "شنطة قطع واحدة", 26, "#556", 700, "middle", "Baloo Bhaijaan 2")
    kit = [("THE COMPUTER KIT", None), ("(Ben Eater's list)", None), ("14 breadboards + wire", 1), ("resistors · capacitors", 1), ("LEDs ×85 · 7-segment ×4", 1),
           ("555 timer ×4", 1), ("74LS gates: 00 02 04", 1), ("   08 32 86 107", 1), ("74LS138 139 157", 1), ("74LS161 173 245", 1), ("74LS273 283", 1),
           ("74189 RAM ×2", 1), ("28C16 EEPROM ×3", 1), ("switches + buttons", 1)]
    y = 290
    for t, b in kit:
        if b is None:
            T(60, y, t, 22 if t.startswith("THE") else 19, INK if t.startswith("THE") else "#8a93a6", 800 if t.startswith("THE") else 700)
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
    gx, gy, cw, chh, gapx, gapy = 520, 200, 470, 250, 26, 26
    T(gx, 168, "STEPS 0–11 · LEARN BY BUILDING", 32, INK, 800, fam="Baloo 2")
    T(gx + 2 * cw + gapx, 168, "نبني، نفهم، نفك", 26, "#556", 700, "end", "Baloo Bhaijaan 2")
    exps = [
        (0, ["a battery measured: 1.5 V", "nothing to build yet"], "multimeter, 2 × AA", "measure"),
        (1, ["your first light", "5V → 470Ω → LED → ground"], "board, LED, 470Ω, 5V", "apart"),
        (2, ["2 buttons: in a line = AND", "side by side = OR"], "2 buttons, LED, 470Ω", "apart"),
        (3, ["AND from 2 clicking relays", "electricity moves a switch"], "2 relays, 2 × 1N4007, LED", "apart"),
        (4, ["a one-way light", "flip the diode: it stops"], "1N4007 (from step 3), LED", "apart"),
        (5, ["a transistor switch", "+ the first NOT gate"], "1 NPN, 10k, 1k, LED", "apart"),
        (6, ["NAND, take apart, then NOR", "(same 2 transistors)"], "2 NPN, 10k, 1k, 2 buttons", "apart"),
        (7, ["count to 31 on one hand", "binary table 0–15"], "paper and pencil", "paper"),
        (8, ["a 74LS08 chip lights an LED", "4 AND gates in one chip"], "74LS08, LED, 470Ω", "apart"),
        (9, ["half adder: 1 + 1 = 10", "SUM + CARRY lights"], "74LS86, 74LS08, 2 buttons", "apart"),
        (10, ["A − B with XOR flips", "(two's complement)"], "74LS86 + the adder", "apart"),
        (11, ["SR latch: the light stays on", "= 1 bit of memory"], "74LS02, 2 buttons, LED", "apart"),
    ]
    notes = {9: "idea → ALU (step 14)", 10: "idea → ALU (step 14)", 11: "idea → registers (step 13)", 3: "relays → drawer", 8: "chips → step 13+"}
    pos = {}
    for k, (n, b, p, s) in enumerate(exps):
        x = gx + (k % 2) * (cw + gapx)
        y = gy + (k // 2) * (chh + gapy)
        card(n, x, y, cw, chh, b, p, s, notes.get(n))
        pos[n] = (x, y)
    # borrow / return arrows between the parts box and the grid
    for k in range(6):
        y = gy + k * (chh + gapy) + chh / 2
        ARROW([(426, y - 14), (510, y - 14)], "#14A660", 5)
        ARROW([(510, y + 14), (430, y + 14)], "#14A660", 5, "3 9")
    T(470, gy - 6, "borrow", 18, "#14A660", 800, "middle")

    # ---------------- zone 3: the computer (steps 12–20)
    bx, by, bw, bh = 1530, 200, 1000, 1290
    T(bx, 168, "STEPS 12–20 · THE COMPUTER", 32, INK, 800, fam="Baloo 2")
    T(bx + bw, 168, "📌 كله بيفضل", 26, "#2D7FF9", 700, "end", "Baloo Bhaijaan 2")
    R(bx, by, bw, bh, "#EEF1F6", INK, 4, 26)
    # bus
    busx = bx + bw / 2 - 30
    R(busx, by + 40, 60, bh - 80, "#FFD23F", INK, 3, 10)
    OUT.append(f'<text x="{busx + 30}" y="{by + bh / 2}" font-family="&quot;Baloo 2&quot;" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" transform="rotate(-90 {busx + 30} {by + bh / 2})">BUS · 8 wires · step 13</text>')
    mw, mh = 420, 132
    lx, rx = bx + 26, busx + 60 + 24
    left = [("Clock", 12, "555 ×3 · 74LS04 · 08 · 32", "ticks: auto or one-step button"),
            ("Program counter", 16, "74LS161 · 74LS245", "which line are we on?"),
            ("Address reg. (MAR)", 15, "74LS173 · 74LS157 · DIP-4", "which RAM flat?"),
            ("RAM · 16 bytes", 15, "74189 ×2 · 74LS157 · 04 · 245 · DIP-8", "the program + the data"),
            ("Instruction reg. (IR)", 13, "74LS173 ×2 · 74LS245", "the order we are doing now"),
            ("Control unit", 18, "74LS161 · 138 · 28C16 ×2 (microcode)", "the conductor: who talks, who listens")]
    right = [("Register A", 13, "74LS173 ×2 · 74LS245", "holds one number"),
             ("ALU", 14, "74LS283 ×2 · 74LS86 ×2 · 74LS245", "A + B  or  A − B"),
             ("Register B", 13, "74LS173 ×2", "the second number"),
             ("Flags", 20, "74LS173 + zero check", "carry? zero? → decisions"),
             ("Output + display", 17, "74LS273 · 28C16 · 555 · 107 · 139", "shows 42 on 4 digits")]
    mpos = {}
    step = (bh - 60) / 6
    for i, (t, s, c, r) in enumerate(left):
        y = by + 30 + i * step + (step - mh) / 2
        module(lx, y, mw, mh, t, s, c, r)
        ARROW([(lx + mw, y + mh / 2), (busx, y + mh / 2)], INK, 4, head=False)
        mpos[t] = (lx, y)
    step2 = (bh - 60) / 5
    for i, (t, s, c, r) in enumerate(right):
        y = by + 30 + i * step2 + (step2 - mh) / 2
        module(rx, y, mw, mh, t, s, c, r)
        ARROW([(busx + 60, y + mh / 2), (rx, y + mh / 2)], INK, 4, head=False)
        mpos[t] = (rx, y)

    # programs (no new hardware, except flags)
    py = by + bh + 30
    R(bx, py, 485, 150, "#DCEAFF", "#2D7FF9", 4, 18)
    C(bx + 46, py + 46, 28, "#2D7FF9", INK, 0)
    T(bx + 46, py + 56, "19", 28, "#fff", 800, "middle", "Baloo 2")
    T(bx + 86, py + 56, "First program", 30, INK, 800, fam="Baloo 2")
    T(bx + 26, py + 100, "LDA · ADD · OUT · HLT", 22, INK, 700)
    T(bx + 26, py + 132, "28 + 14  →  the display shows 42", 22, "#2D7FF9", 800)
    R(bx + 515, py, 485, 150, "#DCEAFF", "#2D7FF9", 4, 18)
    C(bx + 561, py + 46, 28, "#2D7FF9", INK, 0)
    T(bx + 561, py + 56, "20", 28, "#fff", 800, "middle", "Baloo 2")
    T(bx + 601, py + 56, "Decisions & loops", 30, INK, 800, fam="Baloo 2")
    T(bx + 541, py + 100, "+ the Flags board · JZ · JC", 22, INK, 700)
    T(bx + 541, py + 132, "3 × 4 by adding  →  shows 12", 22, "#2D7FF9", 800)
    ARROW([(bx + 242, py), (bx + 242, by + bh + 4)], "#2D7FF9", 4)
    ARROW([(bx + 757, py), (bx + 757, by + bh + 4)], "#2D7FF9", 4)

    # Arduino programmer (a tool beside the computer)
    ay = py + 180
    R(bx, ay, bw, 110, "#FFF4D6", "#F26B1D", 3, 18, "12 8")
    T(bx + 26, ay + 44, "🔧 EEPROM programmer (a tool, not part of the computer)", 24, "#F26B1D", 800)
    T(bx + 26, ay + 82, "laptop → Arduino Nano + 2 × 74HC595 → burns the 3 × 28C16: display table (17) + microcode (18)", 20, "#445")

    T(gx, gy + 6 * (chh + gapy) + 30, "“idea → ALU” = the idea moves on, the parts go back ♻", 21, "#14A660", 800)

    # ---------------- zone 4: the laptop (21–29)
    zx, zw = 2580, 690
    T(zx, 168, "STEPS 21–29 · ON YOUR LAPTOP", 32, INK, 800, fam="Baloo 2")
    T(zx + zw, 168, "💻", 30, INK, 700, "end")
    labs = [(21, ["words instead of 0s and 1s", "LDA, ADD, JMP… you translate by hand"]),
            (22, ["the language tower", "machine → assembly → C → Python"]),
            (23, ["an assembler for OUR computer", "← Python prints the bits for our RAM"]),
            (24, ["a number machine: y = w·x + b", "+ its graph"]),
            (25, ["an AND neuron, in Python", "← and on our computer (13 of 16 bytes)"]),
            (26, ["a neuron that learns", "guess → mistake → nudge the weights"]),
            (27, ["your digit as 28 × 28 numbers", "= 784 pixels (MNIST)"]),
            (28, ["a small CNN (PyTorch)", "filters that find edges"]),
            (29, ["🏆 FINAL: draw a digit", "→ the machine says 0–9"])]
    lh, lg = 176, 18
    lpos = {}
    for i, (n, b) in enumerate(labs):
        y = 200 + i * (lh + lg)
        lap(n, zx, y, zw, lh, b, star=(n == 29))
        lpos[n] = y
        if i:
            ARROW([(zx + zw - 40, y - lg + 2), (zx + zw - 40, y - 2)], col_of(n), 3)
    # laptop → computer links
    for n in (23, 25):
        ARROW([(zx - 4, lpos[n] + 100), (bx + bw + 8, lpos[n] + 100)], col_of(n), 4)
    # computer done → laptop part
    ARROW([(bx + bw, by + 60), (zx - 8, 240)], "#8B5CF6", 4)

    # ---------------- legend
    ly = H - 70
    R(30, ly - 50, W - 60, 90, "#fff", "#d5d9e2", 2, 20)
    items = [("♻ take apart: parts go back in the box", "#14A660"), ("📌 stays inside the computer", "#2D7FF9"),
             ("💻 on the laptop, no parts", "#8B5CF6"), ("idea → = the idea carries on", "#14A660"), ("STEP N = where it is built", INK)]
    x = 60
    for t, c in items:
        T(x, ly + 6, t, 24, c, 800)
        x += len(t) * 13.5 + 70
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(OUT)}</svg>'


FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Baloo+Bhaijaan+2:wght@500;700&family=Nunito:wght@400;700;800&display=block" rel="stylesheet">'


def main():
    svgs = build_svg()
    html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>html,body{{margin:0}}</style></head><body>{svgs}</body></html>'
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
