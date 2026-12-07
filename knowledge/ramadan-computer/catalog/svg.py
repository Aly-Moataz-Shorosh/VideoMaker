"""Drawing helpers for the build catalog (plain SVG strings, no deps)."""
INK = "#1d2430"
SOFT = "#7a8494"


def svg(w, h, body, cls="fig"):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def line(x1, y1, x2, y2, c=INK, w=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def poly(pts, c=INK, w=2, fill="none"):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return f'<polyline points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def rect(x, y, w, h, fill="#fff", c=INK, sw=2, r=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'


def circ(x, y, r, fill="#fff", c=INK, sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'


def text(x, y, s, size=13, c=INK, anchor="middle", weight=400, family=None):
    f = f' font-family="{family}"' if family else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{f}>{s}</text>'


def arrow(x1, y1, x2, y2, c=INK, w=2):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    l = 9
    p1 = (x2 - l * math.cos(a - 0.45), y2 - l * math.sin(a - 0.45))
    p2 = (x2 - l * math.cos(a + 0.45), y2 - l * math.sin(a + 0.45))
    return line(x1, y1, x2, y2, c, w) + f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'


def dot(x, y, c=INK):
    return f'<circle cx="{x}" cy="{y}" r="3.5" fill="{c}"/>'


# ---------------- schematic symbols ----------------
def res_h(x, y, l=60, label=""):
    """horizontal resistor from x to x+l at height y (zigzag)."""
    a = x + l * 0.2
    b = x + l * 0.8
    n = 6
    pts = [(x, y), (a, y)]
    for i in range(n):
        pts.append((a + (b - a) * (i + 0.5) / n, y + (-7 if i % 2 == 0 else 7)))
    pts += [(b, y), (x + l, y)]
    return poly(pts) + (text(x + l / 2, y - 12, label, 11) if label else "")


def res_v(x, y, l=60, label=""):
    a = y + l * 0.2
    b = y + l * 0.8
    n = 6
    pts = [(x, y), (x, a)]
    for i in range(n):
        pts.append((x + (-7 if i % 2 == 0 else 7), a + (b - a) * (i + 0.5) / n))
    pts += [(x, b), (x, y + l)]
    return poly(pts) + (text(x + 12, y + l / 2 + 4, label, 11, anchor="start") if label else "")


def led_v(x, y, l=50, color="#e23b3b"):
    """LED pointing down (anode at top y, cathode at y+l)."""
    m = y + l / 2
    s = line(x, y, x, m - 9) + line(x, m + 9, x, y + l)
    s += f'<polygon points="{x-10},{m-9} {x+10},{m-9} {x},{m+9}" fill="{color}" stroke="{INK}" stroke-width="2"/>'
    s += line(x - 10, m + 9, x + 10, m + 9)
    s += arrow(x + 12, m - 4, x + 24, m - 14, color, 1.5) + arrow(x + 14, m + 4, x + 26, m - 6, color, 1.5)
    return s


def diode_h(x, y, l=50):
    m = x + l / 2
    s = line(x, y, m - 9, y) + line(m + 9, y, x + l, y)
    s += f'<polygon points="{m-9},{y-10} {m-9},{y+10} {m+9},{y}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    s += line(m + 9, y - 10, m + 9, y + 10)
    return s


def battery_v(x, y, l=60, label="5V"):
    """battery vertical: + at top."""
    m = y + l / 2
    s = line(x, y, x, m - 6) + line(x, m + 6, x, y + l)
    s += line(x - 16, m - 6, x + 16, m - 6, w=3) + line(x - 8, m + 6, x + 8, m + 6, w=3)
    s += text(x - 22, m - 4, "+", 13, anchor="end") + text(x + 22, m + 4, label, 11, anchor="start")
    return s


def switch_h(x, y, l=60, closed=False, label=""):
    s = line(x, y, x + l * 0.3, y) + line(x + l * 0.7, y, x + l, y)
    s += dot(x + l * 0.3, y) + dot(x + l * 0.7, y)
    if closed:
        s += line(x + l * 0.3, y, x + l * 0.7, y - 3)
    else:
        s += line(x + l * 0.3, y, x + l * 0.66, y - 16)
    return s + (text(x + l / 2, y - 20, label, 11) if label else "")


def gnd(x, y):
    return line(x, y, x, y + 8) + line(x - 12, y + 8, x + 12, y + 8) + line(x - 7, y + 13, x + 7, y + 13) + line(x - 2, y + 18, x + 2, y + 18)


def vcc(x, y, label="+5V"):
    return line(x, y, x, y - 8) + line(x - 10, y - 8, x + 10, y - 8) + text(x, y - 13, label, 11)


def npn(x, y, label=""):
    """NPN with base at (x-30,y), collector up at (x+14,y-30), emitter down at (x+14,y+30)."""
    s = circ(x + 4, y, 22, "#fff")
    s += line(x - 30, y, x - 6, y) + line(x - 6, y - 13, x - 6, y + 13, w=3)
    s += line(x - 6, y - 6, x + 14, y - 20) + line(x + 14, y - 20, x + 14, y - 30)
    s += arrow(x - 6, y + 6, x + 12, y + 19) + line(x + 12, y + 19, x + 14, y + 30)
    if label:
        s += text(x + 30, y + 4, label, 11, anchor="start")
    return s


def cap_v(x, y, l=40, label=""):
    m = y + l / 2
    s = line(x, y, x, m - 4) + line(x, m + 4, x, y + l)
    s += line(x - 12, m - 4, x + 12, m - 4, w=3) + line(x - 12, m + 4, x + 12, m + 4, w=3)
    return s + (text(x + 16, m + 4, label, 11, anchor="start") if label else "")


# ---------------- logic gate symbols (inputs on left, output on right) ----------------
def gate(kind, x, y, label=None, w=60, h=44):
    """x,y = top-left. inputs at (x-20, y+h*0.3) and (x-20, y+h*0.7); output at (x+w+20(+bubble), y+h/2)."""
    k = kind.upper()
    neg = k in ("NAND", "NOR", "NOT")
    base = {"NAND": "AND", "NOR": "OR", "NOT": "BUF"}.get(k, k)
    s = ""
    my = y + h / 2
    if base == "AND":
        s += f'<path d="M{x},{y} H{x+w*0.5} A{h/2},{h/2} 0 0 1 {x+w*0.5},{y+h} H{x} Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        tip = x + w * 0.5 + h / 2
    elif base in ("OR", "XOR"):
        s += f'<path d="M{x},{y} Q{x+w*0.55},{y} {x+w},{my} Q{x+w*0.55},{y+h} {x},{y+h} Q{x+w*0.25},{my} {x},{y} Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        if base == "XOR":
            s += f'<path d="M{x-8},{y} Q{x+w*0.25-8},{my} {x-8},{y+h}" fill="none" stroke="{INK}" stroke-width="2"/>'
        tip = x + w
    else:  # BUF / NOT triangle
        s += f'<polygon points="{x},{y} {x+w*0.8},{my} {x},{y+h}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        tip = x + w * 0.8
    if neg:
        s += circ(tip + 5, my, 5)
        tip += 10
    s += line(tip, my, tip + 18, my)
    if base == "BUF":
        s += line(x - 20, my, x, my)
    else:
        s += line(x - 20, y + h * 0.3, x + (8 if base in ("OR", "XOR") else 0), y + h * 0.3)
        s += line(x - 20, y + h * 0.7, x + (8 if base in ("OR", "XOR") else 0), y + h * 0.7)
    s += text(x + w * 0.38, my + 4, label if label is not None else k, 10, SOFT, weight=700)
    return s


# ---------------- breadboard (build pictures) ----------------
BB_ROWS = ["T+", "T-", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "B+", "B-"]


def bb_xy(col, row, ox=30, oy=20, p=14):
    x = ox + col * p
    ys = {"T+": 0, "T-": 1, "a": 3, "b": 4, "c": 5, "d": 6, "e": 7,
          "f": 9.2, "g": 10.2, "h": 11.2, "i": 12.2, "j": 13.2, "B+": 15.2, "B-": 16.2}
    return x, oy + ys[row] * p


def breadboard(cols, items, title=None, p=14):
    W = 30 + cols * p + 30
    H = 20 + 17.6 * p + 30
    s = rect(8, 6, W - 16, H - 16, "#f4f1ea", "#c9c2b3", 1.5, 8)
    s += rect(16, 20 + 8.05 * p - 5, W - 32, 10, "#e6e0d3", "#e6e0d3", 0, 3)
    for r, c in (("T+", "#d33"), ("T-", "#33d"), ("B+", "#d33"), ("B-", "#33d")):
        _, y = bb_xy(0, r)
        s += line(22, y + (-6 if r.endswith("+") else 6), W - 22, y + (-6 if r.endswith("+") else 6), c, 1.2)
        s += text(14, y + 4, r[1], 10, c, weight=700)
    for col in range(1, cols + 1):
        for r in BB_ROWS:
            if r in ("T+", "T-", "B+", "B-") and col % 6 == 0:
                continue
            x, y = bb_xy(col, r)
            s += f'<rect x="{x-2.6}" y="{y-2.6}" width="5.2" height="5.2" fill="#5b5548" rx="1"/>'
        if col % 5 == 0 or col == 1:
            x, y = bb_xy(col, "a")
            s += text(x, y - 7, str(col), 7, SOFT)
    for r in "abcdefghij":
        x, y = bb_xy(0, r)
        s += text(x + 4, y + 3, r, 8, SOFT)
    for it in items:
        s += _bb_item(it)
    return svg(W, H, s)


def _bb_item(it):
    k = it[0]
    if k == "wire":
        (c1, r1), (c2, r2), col = it[1], it[2], it[3]
        x1, y1 = bb_xy(c1, r1)
        x2, y2 = bb_xy(c2, r2)
        mx, my = (x1 + x2) / 2, min(y1, y2) - 10 if abs(x2 - x1) > 30 else (y1 + y2) / 2
        return f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>' + dot(x1, y1, col) + dot(x2, y2, col)
    if k == "res":
        (c1, r1), (c2, r2), lab = it[1], it[2], it[3]
        x1, y1 = bb_xy(c1, r1)
        x2, y2 = bb_xy(c2, r2)
        s = line(x1, y1, x2, y2, "#9aa0a8", 2)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        vert = abs(y2 - y1) > abs(x2 - x1)
        if vert:
            s += rect(mx - 5, my - 12, 10, 24, "#e8cf9a", "#8a6d3b", 1.2, 4)
        else:
            s += rect(mx - 12, my - 5, 24, 10, "#e8cf9a", "#8a6d3b", 1.2, 4)
        s += text(mx + (12 if vert else 0), my + (3 if vert else -9), lab, 9, INK, "start" if vert else "middle", 700)
        return s
    if k == "led":
        (c1, r1), (c2, r2), col = it[1], it[2], it[3]
        x1, y1 = bb_xy(c1, r1)
        x2, y2 = bb_xy(c2, r2)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 12
        s = line(x1, y1, mx - 3, my, "#9aa0a8", 2) + line(x2, y2, mx + 3, my, "#9aa0a8", 2)
        s += circ(mx, my - 2, 8, col, INK, 1.2) + text(x1, y1 + 14, "+", 10, "#d33", weight=700)
        return s
    if k == "chip":
        c0, n, lab = it[1], it[2], it[3]
        half = n // 2
        x1, y1 = bb_xy(c0, "e")
        x2, y2 = bb_xy(c0 + half - 1, "f")
        s = rect(x1 - 6, y1 - 2, x2 - x1 + 12, y2 - y1 + 4, "#2b2b2b", "#111", 1, 2)
        s += f'<path d="M{x1-6},{(y1+y2)/2-5} A5,5 0 0 1 {x1-6},{(y1+y2)/2+5}" fill="#777"/>'
        s += text((x1 + x2) / 2, (y1 + y2) / 2 + 4, lab, 9, "#fff", weight=700)
        return s
    if k == "btn":
        (c1, r1) = it[1]
        x, y = bb_xy(c1, r1)
        x2, _ = bb_xy(c1 + 2, r1)
        return rect(x - 4, y - 4, x2 - x + 8, 22, "#333", "#111", 1, 3) + circ((x + x2) / 2, y + 7, 6, "#c44", "#111", 1)
    if k == "tr":
        (c1, r1), lab = it[1], it[2]
        x, y = bb_xy(c1, r1)
        x2, _ = bb_xy(c1 + 2, r1)
        s = f'<path d="M{x-5},{y-4} L{x2+5},{y-4} L{x2+5},{y-14} A{(x2-x)/2+5},10 0 0 0 {x-5},{y-14} Z" fill="#222"/>'
        return s + text((x + x2) / 2, y - 26, lab, 9, INK, weight=700)
    if k == "label":
        (c1, r1), lab = it[1], it[2]
        x, y = bb_xy(c1, r1)
        col = it[3] if len(it) > 3 else "#b5179e"
        return text(x, y, lab, 10, col, weight=700)
    if k == "power":  # little supply drawn left of the board
        return ""
    return ""


# ---------------- DIP pinout ----------------
def dip(n, label, pins, w=None):
    """pins = list of n labels (pin1..pinN). Drawn notch-left."""
    half = n // 2
    p = 34
    W = half * p + 80
    H = 190
    x0, y0 = 40, 60
    s = rect(x0, y0, half * p, 70, "#2b2b2b", "#111", 1, 4)
    s += f'<path d="M{x0},{y0+28} A7,7 0 0 1 {x0},{y0+42}" fill="#888"/>'
    s += text(x0 + half * p / 2, y0 + 40, label, 14, "#fff", weight=700)
    for i in range(half):
        # bottom: pins 1..half left->right
        x = x0 + p / 2 + i * p
        s += rect(x - 5, y0 + 70, 10, 12, "#c0c4ca", "#888", 1, 1)
        s += text(x, y0 + 97, str(i + 1), 10, SOFT, weight=700)
        s += f'<text x="{x}" y="{y0+110}" font-size="10" fill="{INK}" text-anchor="end" transform="rotate(-55 {x} {y0+110})">{pins[i]}</text>'
        # top: pins n..half+1 left->right
        pn = n - i
        s += rect(x - 5, y0 - 12, 10, 12, "#c0c4ca", "#888", 1, 1)
        s += text(x, y0 - 18, str(pn), 10, SOFT, weight=700)
        s += f'<text x="{x}" y="{y0-32}" font-size="10" fill="{INK}" text-anchor="start" transform="rotate(-55 {x} {y0-32})">{pins[pn-1]}</text>'
    return svg(W, H + 40, f'<g transform="translate(0,20)">{s}</g>')


# ---------------- misc diagrams ----------------
def blackbox(inp, name, out, color="#333", w=560):
    s = rect(190, 20, 180, 70, "#111", color, 3, 10)
    s += text(280, 52, name, 15, "#fff", weight=700) + text(280, 72, "black box", 10, "#aaa")
    s += rect(10, 35, 150, 40, "#fff", SOFT, 1.5, 8) + text(85, 60, inp, 12)
    s += rect(400, 35, 150, 40, "#fff", SOFT, 1.5, 8) + text(475, 60, out, 12)
    s += arrow(160, 55, 188, 55) + arrow(372, 55, 398, 55)
    s += text(85, 28, "INPUT", 10, SOFT, weight=700) + text(475, 28, "OUTPUT", 10, SOFT, weight=700)
    return svg(w, 100, s, "fig bb")


def seven_seg(on="abcdefg", w=80):
    segs = {"a": (12, 6, 44, 8), "d": (12, 94, 44, 8), "g": (12, 50, 44, 8),
            "f": (4, 12, 8, 36), "b": (56, 12, 8, 36), "e": (4, 56, 8, 36), "c": (56, 56, 8, 36)}
    s = rect(0, 0, 68, 108, "#111", "#111", 0, 6)
    for k, (x, y, ww, hh) in segs.items():
        s += f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="3" fill="{"#ff3b30" if k in on else "#3a1513"}"/>'
    return s
