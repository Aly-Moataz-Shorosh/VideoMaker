"""Small explaining drawings for the «المشاهد يشوف» column of the scripts. Every function returns one <svg class="d">.
Arabic sequences run RIGHT to LEFT. Circuits are electrically correct: a lamp here = LED + its resistor. python draw.py = contact sheet draw.html"""
import math, re
INK, R, B, G, O, Y, GY, LT, SK, V = "#1C2433", "#E23B3B", "#2468D8", "#0F8A50", "#F08A1D", "#FFC933", "#9AA3B2", "#EEF1F6", "#F6C9A0", "#7447DB"
ARA = re.compile("[\u0600-\u06ff]")


# ---------- primitives
def S(w, h, *b): return f'<svg class="d" viewBox="0 0 {w} {h}" style="aspect-ratio:{w}/{h};overflow:visible" xmlns="http://www.w3.org/2000/svg">{"".join(b)}</svg>'
def T(x, y, s, z=17, c=INK, w=700, a="middle"):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;"); d = "rtl" if ARA.search(s) else "ltr"
    if d == "rtl": a = {"start": "end", "end": "start"}.get(a, a)      # a = side on the PAPER: start = text begins at x and goes right
    return f'<text x="{x:g}" y="{y:g}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}" style="direction:{d};unicode-bidi:isolate">{s}</text>'
def L(*p, c=INK, w=3, d="", f="none"): return f'<polyline points="{" ".join(f"{x:g},{y:g}" for x, y in p)}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
def P(d, c=INK, w=3, f="none", o=""): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {o}/>'
def Q(x, y, w, h, f="#fff", c=INK, s=2.5, r=7): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{s}"/>'
def C(x, y, r, f="#fff", c=INK, s=2.5): return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{c}" stroke-width="{s}"/>'
def A(x1, y1, x2, y2, c=INK, w=3.5):
    a = math.atan2(y2 - y1, x2 - x1); k = 6 + w * 1.7; q = [(x2 - k * math.cos(a + s), y2 - k * math.sin(a + s)) for s in (-.5, .5)]
    return L((x1, y1), (x2 - 5 * math.cos(a), y2 - 5 * math.sin(a)), c=c, w=w) + f'<polygon points="{x2:g},{y2:g} {q[0][0]:.1f},{q[0][1]:.1f} {q[1][0]:.1f},{q[1][1]:.1f}" fill="{c}"/>'
def el(x, y, r=8): return C(x, y, r, B, "#fff", 1.2) + L((x - r * .5, y), (x + r * .5, y), c="#fff", w=2)
def plus(x, y, r=8): return C(x, y, r, R, "#fff", 1.2) + L((x - r * .5, y), (x + r * .5, y), c="#fff", w=2) + L((x, y - r * .5), (x, y + r * .5), c="#fff", w=2)
def bulb(x, y, on=1, r=17):
    """on = 0..1 brightness"""
    s = "".join(L((x + (r + 5) * math.cos(a), y + (r + 5) * math.sin(a)), (x + (r + 6 + 9 * on) * math.cos(a), y + (r + 6 + 9 * on) * math.sin(a)), c=O, w=3) for a in [k * math.pi / 4 for k in range(8)]) if on > .15 else ""
    f = f"rgb({int(226 + 29 * on)},{int(230 - 20 * on)},{int(238 - 190 * on)})"
    return s + C(x, y, r, f, INK, 2.5) + P(f"M{x-6},{y+5} L{x-3},{y-5} L{x},{y+3} L{x+3},{y-5} L{x+6},{y+5}", O if on > .15 else GY, 2)
def batt(x, y, h=54, w=34): return Q(x - w / 2, y - h / 2, w, h, "#2F3A4D", INK, 2, 5) + Q(x - 7, y - h / 2 - 7, 14, 7, O, INK, 2, 2) + Q(x - w / 2, y - h / 2, w, h * .32, O, INK, 2, 5) + T(x, y - h / 2 + 16, "+", 18, "#fff") + T(x, y + h / 2 - 7, "−", 18, "#fff")
def zig(x, y, l=44, c=INK): return L((x, y), *[(x + l * (i + .5) / 6, y + (-8 if i % 2 else 8)) for i in range(6)], (x + l, y), c=c)
def sw(x, y, on, l=44, lab="", c=INK): return C(x, y, 4, c, c) + C(x + l, y, 4, c, c) + L((x, y), (x + l, y) if on else (x + l * .82, y - 20), c=G if on else R, w=4) + (T(x + l / 2, y + 21, lab, 15, B) if lab else "")
def cloud(x, y, s, c=B, z=15): w = max(46, len(s) * 8.4 + 14); return Q(x - w / 2, y - 14, w, 25, "#fff", c, 2, 12) + T(x, y + 5, s, z, c)


# ---------- general: things in a row (right to left), boxes, big numbers, notebook
SYM = {"÷", "−", "←", "+", "=", "≠", "↔", "×", "؟", "→", "و"}      # «و» between two numbers that are not added: 33 + 2 = 0.33 is a wrong sum on screen
def flow(*it, z=38, note=""):
    """'🧲|label' items and symbols, first item on the RIGHT"""
    u = [.45 if i in SYM else 1 for i in it]; W = 300; k = (W - 8) / sum(u); x = W - 4; s = ""; h = 92 if any("|" in i for i in it) else 66
    for i, w in zip(it, u):
        m = x - w * k / 2; x -= w * k
        if i in SYM: s += T(m, 46, "⇄" if i == "↔" else i, 25, "#5B6472").replace('style="', "style=\"font-family:'Segoe UI Symbol',Arial;" if i in "↔≠" else 'style="'); continue
        a, _, b = i.partition("|"); n = len(a); q = z if n <= 2 else min(z, 1.65 * k * w / n) if a.isascii() else min(z, 1.75 * k * w / n)
        s += T(m, 34 + q * .36, a, round(q, 1), B if a.isascii() or ARA.search(a) else INK, 800)
        if b: s += T(m, 84, b, min(16, 2.05 * k * w / max(len(b), 1)))
    return S(W, h + (24 if note else 0), s, T(W / 2, h + 16, note, 16, R) if note else "")
def chain(*lab, hi=None, c=B):
    n = len(lab); w = (300 - 16 * (n - 1)) / n; s = ""
    for i, t in enumerate(lab):
        x = 300 - w - i * (w + 16); on = hi is None or i == hi
        s += Q(x + 2, 8, w - 4, 44, c if on else LT, c, 2.5, 9) + T(x + w / 2, 36, t, min(17, 1.8 * (w - 8) / max(len(t), 1)), "#fff" if on else INK)
        if i: s += A(x + w + 16, 30, x + w + 1, 30, INK, 3)
    return S(300, 60, s)
def into(r, m, l, res="", c=B):
    """right box and left box both go INTO the middle one, the result comes out under it. 'a|b' = two lines (chain() would draw AND going into NOT)"""
    w = 268 / 3; s = ""
    for i, t in enumerate((r, m, l)):
        x = 300 - w - i * (w + 16); a, _, b = t.partition("|"); z = lambda k, q: min(q, 1.8 * (w - 8) / max(len(k), 1))
        s += Q(x + 2, 8, w - 4, 44, c, c, 2.5, 9) + (T(x + w / 2, 27, a, z(a, 15), "#fff") + T(x + w / 2, 45, b, z(b, 13), "#fff") if b else T(x + w / 2, 36, a, z(a, 17), "#fff"))
    s += A(2 * w + 32, 30, 2 * w + 17, 30, INK, 3) + A(w, 30, w + 15, 30, INK, 3)
    return S(300, 100 if res else 60, s, A(150, 54, 150, 74, INK, 3) + T(150, 94, res, 18, G) if res else "")
def stack(*v):
    """drawings under each other in one"""
    s, y = "", 0
    for x in v: s += f'<g transform="translate(0 {y})">{x[x.index(">") + 1:-6]}</g>'; y += int(re.search(r'viewBox="0 0 \d+ (\d+)"', x).group(1))
    return S(300, y, s)
def tower(lab, hi=None, c=B, down=False):
    """first label = TOP floor"""
    s = ""; h = 27
    for i, t in enumerate(lab):
        on = hi is not None and i in (hi if isinstance(hi, (list, tuple, set, range)) else [hi])
        s += Q(60, 6 + i * h, 180, h - 3, c if on else LT, c, 2, 5) + T(150, 24 + i * h, t, 15, "#fff" if on else INK)
    return S(300, len(lab) * h + 10, s, A(30, 12, 30, len(lab) * h, R, 4) if down else "")
def notebook(*q):
    """('question', done 0/1)"""
    s = Q(20, 4, 260, 22 + 28 * len(q), "#FFFBEA", O, 2.5, 8) + "".join(C(268, 16 + 20 * i, 2.5, O, O) for i in range(max(1, (12 + 28 * len(q)) // 20)))
    for i, (t, d) in enumerate(q):
        y = 33 + 28 * i; z = min(17, 395 / max(len(t), 1)); s += T(256, y, t, z, GY if d else INK, 700, "end")
        if d: s += L((36, y - 5), (256, y - 5), c=R, w=2) + T(28, y + 1, "✓", 17, G, 800, "start")
    return S(300, 32 + 28 * len(q), s)
def big(t): return min(44, (165 if str(t).isascii() else 195) / max(len(str(t)), 1)) if len(str(t)) > 3 else 44
def nums(a, b, la="", lb="", bad=True): return S(300, 88, T(228, 34 + big(a) * .33, a, big(a), G, 800), A(172, 34, 130, 34, INK, 4), T(72, 34 + big(b) * .33, b, big(b), R if bad else G, 800), T(225, 78, la, 16), T(75, 78, lb, 16))
def phone(*ln, ok=None):
    s = Q(96, 4, 108, 128, "#fff", INK, 4, 14) + C(150, 121, 4, GY, GY, 1)
    for i, t in enumerate(ln): s += Q(104, 16 + i * 32, 92, 26, "#DDF3E4" if i % 2 else "#E3ECFC", "none", 0, 8) + T(150, 34 + i * 32, t, min(15, 150 / max(len(t), 1)))
    return S(300, 136, s, T(250, 78, "✓" if ok else "✗", 40, G if ok else R, 800) if ok is not None else "")
def tt(head, rows, hi=None, hide=False, w=None):
    """truth table; last column = result"""
    n = len(head); w = w or [54] * (n - 1) + [96]; W = sum(w); x0 = (300 - W) / 2; s = ""; h = 25
    rtl = bool(ARA.search(str(head[0]) or "".join(str(k[0]) for k in rows) + "".join(map(str, head))))
    for r, row in enumerate([head] + rows):
        x = x0; y = 4 + r * h
        for i, v in enumerate(row):
            last = i == n - 1; v = "؟" if hide and r and last else v
            f = B if not r else "#FFE08A" if str(v) in ("1", "آه") and all(str(k) in ("0", "1", "آه", "لأ", "؟") for k in row) else "#fff"
            xx = 300 - x - w[i] if rtl else x; s += Q(xx, y, w[i], h, f, O if hi == r else GY, 3 if hi == r else 1.2, 0) + T(xx + w[i] / 2, y + 18, v, min(16, 1.7 * w[i] / max(len(str(v)), 1)), "#fff" if not r else INK); x += w[i]
    return S(300, 8 + h * (len(rows) + 1), s)
def code(src, hi=(), out="", z=13):
    ln = src.strip("\n").split("\n"); h = z * 1.5; W = max(300, max(len(x) for x in ln + [out]) * z * .56 + 24); s = Q(2, 2, W - 4, h * len(ln) + 14 + (h + 6 if out else 0), "#182033", "#182033", 0, 8)
    for i, t in enumerate(ln):
        if i + 1 in hi: s += Q(6, 6 + h * i, W - 12, h, "#3A4A78", "none", 0, 3)
        s += f'<text x="14" y="{6 + h * (i + .72):.1f}" font-size="{z}" fill="#F2F5FB" xml:space="preserve" style="font-family:Consolas,monospace;direction:ltr;unicode-bidi:isolate">{t.replace("&", "&amp;").replace("<", "&lt;")}</text>'
    if out: s += f'<text x="14" y="{12 + h * (len(ln) + .72):.1f}" font-size="{z + 1}" font-weight="700" fill="{Y}" xml:space="preserve" style="font-family:Consolas,monospace;direction:ltr;unicode-bidi:isolate">{out.replace("<", "&lt;")}</text>'
    return S(round(W), round(h * len(ln) + 18 + (h + 6 if out else 0)), s)


# ---------- electricity
def ruler(st="still", lab=""):
    """still | jump | rub | wet | spoon | dry"""
    metal = st == "spoon"; ch = st == "dry"; s = L((20, 116), (280, 116), c=GY, w=4)      # no − on it before the two kinds have a name (note 49)
    s += (P("M70,38 L190,38", GY, 9) + f'<ellipse cx="215" cy="38" rx="28" ry="15" fill="#D5DAE3" stroke="{INK}" stroke-width="2.5"/>') if metal else Q(60, 28, 180, 20, "#FFE9B8", O) + "".join(L((72 + 14 * i, 28), (72 + 14 * i, 36 if i % 2 else 40), w=1.6) for i in range(12))
    if ch: s += "".join(el(90 + 40 * i, 47) for i in range(4))
    for i, x in enumerate((95, 125, 150, 178, 205)):
        y = (66 + 9 * (i % 3)) if st in ("jump", "dry") else 107; s += f'<rect x="{x-8}" y="{y-5}" width="15" height="10" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({(i * 31) % 50 - 20 if st in ("jump", "dry") else 0} {x} {y})"/>'
        if st in ("jump", "dry") and i % 2 == 0: s += L((x, y + 13), (x, y + 24), c=GY, w=2, d="3 4")
    if st == "rub": s += P("M120,16 Q150,4 182,18 L178,60 Q150,72 124,58 Z", INK, 2.5, "#B9C8E8") + A(196, 14, 232, 14, R) + A(106, 14, 70, 14, R)
    if st == "wet": s += T(42, 46, "💨", 30) + "".join(T(100 + 34 * i, 24, "💧", 14) for i in range(4))
    return S(300, 122 + (22 if lab else 0), s, T(150, 138, lab, 17, R if st in ("still", "spoon", "wet") else G) if lab else "")
def tapes(kind="same"):
    """only what we SEE: they push or they pull. The reason (same kind, two kinds) comes in the next lines: tapes2()"""
    d = 1 if kind == "same" else -1; s = L((60, 12), (240, 12), w=5)
    for q in (-1, 1):
        x = 150 + q * 26; e = x + q * d * (38 if d > 0 else 20); s += P(f"M{x},14 Q{x},62 {e},112", O, 13) + P(f"M{x},14 Q{x},62 {e},112", "#FFE9B8", 9)
        s += A(150 + q * 84, 70, 150 + q * 122, 70, R) if d > 0 else A(150 + q * 98, 70, 150 + q * 62, 70, G)
    return S(300, 146, s, T(150, 140, "بيزقوا بعض" if d > 0 else "بيشدوا بعض", 17, R if d > 0 else G))
def tapes2():
    """the two pictures together, and now the kinds: one colour, or two (no signs yet: the names come after it, note 49)"""
    s = ""
    for cx, d, c2, t, tc in ((225, 1, B, "نفس النوع: بيزقوا", R), (75, -1, R, "مختلفين: بيشدوا", G)):
        s += L((cx - 44, 10), (cx + 44, 10), w=4)
        for q, c in ((-1, B), (1, c2)):
            x = cx + q * 20; e = x + q * d * (24 if d > 0 else 14); s += P(f"M{x},12 Q{x},50 {e},90", O, 12) + P(f"M{x},12 Q{x},50 {e},90", "#FFE9B8", 8.5) + "".join(C(x + q * d * k, y, 6.5, c, "#fff", 1.2) for k, y in ((2, 38), (9 if d > 0 else 5.5, 62)))
            s += A(cx + q * 50, 56, cx + q * 70, 56, R, 3.5) if d > 0 else A(cx + q * 68, 56, cx + q * 46, 56, G, 3.5)
        s += T(cx, 112, t, 15, tc)
    return S(300, 118, s)
def signs(): return S(300, 60, plus(258, 30, 18), T(230, 38, "موجب", 23, R, 800, "end"), el(118, 30, 18), T(90, 38, "سالب", 23, B, 800, "end"))
def scope(op=0, wind=0, jar=1, out=1, rul=0, lab="", string=0):
    """the jar detector, built one part at a time"""
    s = ""; top = 14 if out else 52
    if jar: s += Q(98, 52, 104, 104, "#F1F7FF", B, 3, 12) + Q(94, 42, 112, 14, O, INK, 2.5, 4)
    s += L((150, top), (150, 92), c=O if string else GY, w=5, d="3 7" if string else "") + (C(150, top, 7, GY, INK, 2) if not string else "")
    a = 26 if op else 3; sk = 34 if wind else 0
    for q in (-1, 1): s += L((150 + q * 2, 92), (150 + q * a + sk, 140), c="#7E8897", w=7) + L((150 + q * 2, 92), (150 + q * a + sk, 140), c="#E3E8F0", w=4)
    if op: s += el(126, 140, 7) + el(174, 140, 7)
    if rul: s += Q(170 if rul == 1 else 226, 4, 110 if rul == 1 else 60, 16, "#FFE9B8", O) + "".join(el(x, 20, 7) for x in ((186, 210, 234) if rul == 1 else ())) + (A(140, 34, 140, 80, B, 3) if op else "")
    if wind: s += T(60, 116, "🌬️", 34)
    return S(300, 162 + (22 if lab else 0), s, T(150, 178, lab, 17, R if wind else INK) if lab else "")
def loop(kind="ok", lab="", item="", on=None, r="", hot=0):
    """one | ok | cut | flip | gap(item) | full : battery left, lamp right. The small zigzag = the resistor that always protects the lamp"""
    lit = {"one": 0, "ok": 1, "cut": 0, "flip": 0, "gap": 0, "full": 1}[kind] if on is None else on; c = R if lit else INK
    s = L((50, 32), (50, 20), (108, 20), c=c) + zig(108, 20, 44, c) + L((152, 20), (245, 20), (245, 48), c=c)
    if kind == "ok" or kind in ("flip", "full"): s += L((245, 84), (245, 112), (50, 112), (50, 92), c=c)
    if kind == "cut": s += L((245, 84), (245, 112), (175, 112)) + L((125, 112), (50, 112), (50, 92)) + T(150, 119, "✂️", 24)
    if kind == "gap": s += L((245, 84), (245, 112), (190, 112), c=c) + L((110, 112), (50, 112), (50, 92), c=c) + Q(110, 97, 80, 30, "#FFFBEA", O) + T(150, 118, item, 16)
    if kind in ("ok", "full") and lit: s += A(205, 20, 170, 20, R) + A(145, 112, 180, 112, R)      # electrons leave the − end
    if kind == "full": s += "".join(el(x, y, 6) for x, y in ((75, 20), (100, 112), (125, 112), (190, 112), (215, 112), (220, 20), (50, 105), (245, 34)))
    s += bulb(245, 66, lit) + (T(280, 72, "🔄", 22) if kind == "flip" else "") + batt(50, 62)
    if r: s += T(130, 46, r, 15, B)
    return S(300, 130 + (22 if lab else 0), s, T(150, 148, lab, 17, G if lit else R) if lab else "")
def dim3(): return S(300, 92, bulb(240, 32, 1), bulb(150, 32, .5), bulb(60, 32, .16), T(240, 82, "470", 16), T(150, 82, "1000", 16), T(60, 82, "10,000", 16))      # the unit comes later
def vir(names=1): return S(300, 100 if names else 78, T(250, 40, "💪", 34), T(150, 40, "🏃", 34), T(50, 40, "🚧", 34), T(250, 70, "بيزق", 16), T(150, 70, "ماشي", 16), T(50, 70, "بيزنق", 16), *((T(250, 92, "Voltage", 15, B), T(150, 92, "Current", 15, B), T(50, 92, "Resistance", 15, B)) if names else ()))
def meter(v, lab=""): return S(300, 112 + (0 if not lab else 22), Q(90, 4, 120, 104, Y, INK, 3, 12), Q(102, 16, 96, 40, "#DCEBD8", INK, 2.5, 5), T(150, 45, v, 26 if len(v) < 6 else 20, INK, 800), C(150, 82, 17), L((150, 82), (160, 70), w=4), T(150, 128, lab, 16) if lab else "")
def atoms(kind="free", lab=""):
    s = ""
    for i in range(5):
        for j in range(2):
            x, y = 42 + 54 * i, 32 + 50 * j; s += (C(x, y, 20, "none", GY, 1.5) if kind == "held" else "") + C(x, y, 11, "#F7B267", O, 2)
            if kind == "held": s += el(x + 20 * math.cos(i + 2 * j), y + 20 * math.sin(i + 2 * j), 6.5)
            elif kind == "free": s += el(x + 27, y + (9 if (i + j) % 2 else -9), 7) + (A(x + 34, y + (9 if (i + j) % 2 else -9), x + 47, y + (9 if (i + j) % 2 else -9), B, 2) if i < 4 else "")
    return S(300, 108 + (22 if lab else 0), s, T(150, 124, lab, 17) if lab else "")
def two(a="بيسلّف", b="قافل جيبه"): return S(300, 96, T(225, 50, "🤲", 44), T(75, 50, "🤐", 44), T(225, 84, a, 17, G), T(75, 84, b, 17, R))
def rubmove(): return S(300, 104, Q(30, 58, 240, 18, "#FFE9B8", O), P("M90,12 Q150,-2 210,12 L206,40 Q150,52 94,40 Z", INK, 2.5, "#B9C8E8"), "".join(el(x, y, 7) for x, y in ((120, 26), (180, 26), (110, 67), (150, 67), (190, 67))), A(150, 36, 150, 56, R, 3), T(150, 98, "الدعك نقل شوية Electrons", 16))
def battin(full=1):
    s = Q(70, 62, 74, 60, "#D9E8FF", B) + Q(156, 62, 74, 60, "#FFE9B8", O) + Q(145, 56, 10, 70, "#C9CFDA", GY, 1.5, 2)
    s += L((193, 62), (193, 24), (170, 24), c=R if full else INK) + L((130, 24), (107, 24), (107, 62), c=R if full else INK) + bulb(150, 24, full, 14)
    s += "".join(el(x, y, 7) for x, y in (((172, 84), (190, 76), (212, 86), (180, 106), (204, 108), (193, 44), (107, 46)) if full else ((86, 84), (104, 78), (126, 86), (92, 106), (118, 108))))
    return S(300, 158, f'<g transform="translate(0,9)">{s}</g>', T(193, 151, "بيسيب" if full else "خلص اللي عنده", 16, O if full else R), T(107, 151, "بياخد", 16, B))
def logic(kind, a=0, b=0, lab=""):
    """AND (one after the other) | OR (side by side) | NOT (button across the lamp, after the resistor)"""
    on = {"AND": a and b, "OR": a or b, "NOT": not a}[kind]; c = R if on else INK; s = ""
    if kind == "AND": s += L((40, 36), (40, 30), (64, 30), c=c) + sw(66, 30, a, 40, "A") + L((108, 30), (122, 30), c=c) + sw(124, 30, b, 40, "B") + L((166, 30), (174, 30), c=c) + zig(174, 30, 40, c) + L((214, 30), (258, 30), (258, 54), c=c)
    if kind == "OR": s += L((40, 36), (40, 30), (72, 30), c=c) + sw(74, 30, a, 50, "A") + L((126, 30), (150, 30), c=c) + L((60, 30), (60, 74), (72, 74), c=c) + sw(74, 74, b, 50, "B") + L((126, 74), (150, 74), (150, 30), c=c) + L((150, 30), (166, 30), c=c) + zig(166, 30, 40, c) + L((206, 30), (258, 30), (258, 54), c=c)
    if kind == "NOT": s += L((40, 36), (40, 30), (70, 30), c=R) + zig(70, 30, 44, R) + L((114, 30), (172, 30), c=R) + L((172, 30), (258, 30), (258, 54), c=c) + L((172, 30), (172, 50), c=R if a else INK) + C(172, 50, 4, INK) + C(172, 92, 4, INK) + L((172, 50), (172, 92) if a else (152, 84), c=G if a else R, w=4) + L((172, 92), (172, 118), c=R if a else INK) + T(136, 74, "زرار", 15, B)
    s += L((258, 88), (258, 118), (172, 118), c=c) + L((172, 118), (40, 118), (40, 96), c=R if on or kind == "NOT" else INK) + bulb(258, 71, 1 if on else 0) + batt(40, 68, 50, 30)
    return S(300, 126 + (22 if lab else 0), s, T(150, 144, lab, 17) if lab else "")
def compass(on=0): a = -1.5708 + (1.05 if on else 0); x, y = 40 * math.cos(a), 40 * math.sin(a); return S(300, 128, C(150, 60, 52, "#fff", INK, 4), L((150, 2), (150, 118), c=R if on else GY, w=7), f'<polygon points="{150+x:.1f},{60+y:.1f} {150-y*.2:.1f},{60+x*.2:.1f} {150+y*.2:.1f},{60-x*.2:.1f}" fill="{R}"/><polygon points="{150-x:.1f},{60-y:.1f} {150-y*.2:.1f},{60+x*.2:.1f} {150+y*.2:.1f},{60-x*.2:.1f}" fill="{B}"/>', C(150, 60, 4, INK), T(246, 66, "⚡" if on else "مفيش كهربا", 30 if on else 14))
def nail(on=1):
    c = R if on else INK; s = Q(66, 40, 150, 14, "#B8C0CC", INK, 2.5, 3) + Q(56, 32, 12, 30, "#B8C0CC") + "".join(P(f"M{84+13*i},56 q-6,-10 2,-20 q8,-6 9,2", c, 3.5) for i in range(8)) + L((84, 56), (84, 96), (118, 96), c=c) + L((186, 40), (196, 24), (246, 24), (246, 96), (180, 96), c=c)
    return S(300, 122 if on else 136, s, f'<g transform="rotate(90 150 96)">{batt(150, 96, 46, 28)}</g>', T(234, 58 if on else 128, "📎", 26), (T(28, 52, "🧲", 26) if on else ""))
def relay(on=0, a="الدايرة الصغيرة", b="الدايرة الكبيرة"):
    c = R if on else INK; y = 42 if on else 30; k = 60 if on else 47
    s = Q(4, 6, 140, 124, "#F4F6FA", B, 2, 10) + Q(158, 6, 138, 124, "#F4F6FA", O, 2, 10)
    s += L((28, 62), (28, 62), (28, 54), (46, 54), c=c) + Q(42, 58, 72, 9, "#B8C0CC", INK, 2, 2) + "".join(P(f"M{48+10*i},74 q-5,-10 1,-19 q7,-5 8,2", c, 3.2) for i in range(6)) + L((108, 54), (128, 54), (128, 118), (104, 118), c=c) + sw(62, 118, on, 40) + L((62, 118), (28, 118), (28, 110), c=c) + batt(28, 88, 42, 26)
    s += L((40, y), (200, y), c="#6E7888", w=8) + L((200, y), (200, k), c="#6E7888", w=5) + L((182, k), (218, k), c=c, w=6) + C(182, 64, 4, INK) + C(218, 64, 4, INK) + L((182, 64), (182, 116), (212, 116), c=c) + L((240, 116), (274, 116), (274, 110), c=c) + L((218, 64), (274, 64), (274, 66), c=c) + bulb(226, 108, on, 13) + batt(274, 90, 38, 24)
    return S(300, 152, s, T(74, 148, a, 15, B), T(227, 148, b, 15, O))
def oneway(): return S(300, 104, "".join(L((20, y), (280, y), w=3) + P(f"M130,{y-17} L130,{y+17} L166,{y} Z", INK, 2.5, "#FFE08A") + L((168, y - 17), (168, y + 17), w=5) for y in (28, 80)), A(40, 28, 104, 28, G, 5), A(190, 28, 262, 28, G, 5), T(284, 20, "✓", 22, G), A(262, 80, 194, 80, R, 5), T(108, 90, "✗", 30, R, 800))
def middle(): return S(300, 104, T(250, 48, "🤲", 38), T(150, 48, "🤔", 38), T(50, 48, "🤐", 38), T(250, 78, "نحاس", 16), T(150, 78, "؟", 20, O), T(50, 78, "بلاستيك", 16), T(250, 97, "سايب", 15, G), T(150, 97, "في النص", 15, O), T(50, 97, "ماسك", 15, R))
def dope(): return S(300, 112, Q(30, 10, 118, 70, "#D9E8FF", B), Q(152, 10, 118, 70, "#FFE3E3", R), "".join(el(x, y) for x, y in ((50, 28), (80, 44), (112, 26), (64, 64), (102, 62), (132, 50))), "".join(C(x, y, 8, "#fff", R, 2.5) for x, y in ((174, 30), (206, 50), (238, 28), (186, 64), (246, 62))), T(89, 102, "Electrons زيادة", 16, B), T(211, 102, "أماكن فاضية", 16, R))
def npn(): return S(300, 122, Q(26, 10, 104, 60, "#D9E8FF", B), Q(130, 10, 40, 60, "#FFE3E3", R), Q(170, 10, 104, 60, "#D9E8FF", B), A(150, 100, 150, 74, R, 4), T(78, 46, "ناحية", 17, B), T(222, 46, "ناحية", 17, B), T(150, 118, "الأوكرة", 17, R, 800))
def tdoor(on=0, hint=1):
    """hint 0 = only a closed door: no handle and no small electricity yet"""
    s = L((12, 104), (288, 104), c=GY, w=4) + Q(136, 14, 46, 90, "#fff" if on else "#D9A66B", INK, 3, 2)
    s += (P("M136,14 L110,26 L110,112 L136,104 Z", INK, 3, "#D9A66B") + A(284, 66, 24, 66, G, 9)) if on else (A(284, 66, 196, 66, GY, 9) + (C(144, 62, 4, INK) if hint else ""))
    if hint: s += T(66, 126, "كهربا صغيرة بتلف الأوكرة", 13, B) + A(92, 34, 112 if on else 134, 50, B, 3) + T(82, 32, "⚡", 18)
    return S(300, 132 if hint else 112, s, T(236, 40, "كهربا كبيرة", 15, G if on else GY))
def tran(on=1, finger=0):
    """+5V → resistor → lamp → collector, emitter → ground. base ← small current (switch or finger)"""
    c = R if on else INK; s = T(212, 16, "+5V", 15, R) + L((212, 20), (212, 30), c=c) + f'<g transform="rotate(90 212 30)">{zig(212, 30, 30, c)}</g>' + L((212, 60), (212, 66), c=c) + bulb(212, 84, on if not finger else .4, 15) + L((212, 100), (212, 112), (190, 124), c=c) + L((190, 112), (190, 154), w=6) + L((190, 142), (206, 152), c=c) + A(190, 142, 210, 154, c, 3) + L((210, 154), (210, 172), c=c) + L((196, 172), (224, 172), w=3) + L((202, 178), (218, 178), w=3) + C(200, 133, 32, "none", INK, 2.5)
    s += L((190, 133), (150, 133), c=B) + zig(106, 133, 44, B) + (T(82, 128, "👆", 30) + L((70, 96), (70, 104), c=B) + T(70, 90, "+5V", 15, R) if finger else L((106, 133), (92, 133), c=B) + f'<g transform="translate(150 0)">{sw(-100, 133, on, 40)}</g>' + L((50, 133), (30, 133), (30, 104), c=B) + T(30, 98, "+5V", 15, R))
    return S(300, 184, s, T(258, 138, "الباب", 15), T(120, 160, "الأوكرة", 15, B))
def nand(a=1, b=1):
    """+5V → 1k → OUT node → A → B → ground; the lamp hangs from OUT to ground"""
    lo = a and b; s = T(110, 16, "+5V", 15, R) + L((110, 20), (110, 30), c=R) + f'<g transform="rotate(90 110 30)">{zig(110, 30, 34, R)}</g>' + L((110, 64), (110, 78), c=R) + C(110, 78, 5, INK)
    for k, (v, n) in enumerate(((a, "A"), (b, "B"))):
        y = 86 + 44 * k; s += L((110, y - 8), (110, y), c=R if lo else INK) + C(110, y, 4, INK) + C(110, y + 28, 4, INK) + L((110, y), (110, y + 28) if v else (88, y + 22), c=G if v else R, w=5) + T(66, y + 22, f"{n} = {v}", 16, B) + L((110, y + 28), (110, y + 36), c=R if lo else INK)
    s += L((94, 168), (126, 168), w=3) + L((102, 174), (118, 174), w=3)
    s += L((110, 78), (168, 78), c=INK if lo else R) + zig(168, 78, 36, INK if lo else R) + L((204, 78), (224, 78), (224, 96), c=INK if lo else R) + bulb(224, 114, 0 if lo else 1) + L((224, 132), (224, 168), c=INK if lo else R) + L((208, 168), (240, 168), w=3) + L((216, 174), (232, 174), w=3)
    return S(300, 182, s, (A(134, 90, 134, 160, R, 4) if lo else ""), T(262, 160, "0" if lo else "1", 26, R if lo else G, 800))
def gsym(k, x, y, w=44, h=34, c=INK):
    """gate symbol, inputs left, output right. returns svg; out x = x+w+(8 if negated)"""
    n = k in ("NAND", "NOR", "NOT"); b = {"NAND": "AND", "NOR": "OR"}.get(k, k); m = y + h / 2; f = "#E3ECFC"
    s = P(f"M{x},{y} H{x+w-h/2} A{h/2},{h/2} 0 0 1 {x+w-h/2},{y+h} H{x} Z", c, 2.5, f) if b == "AND" else P(f"M{x},{y} L{x+w},{m} L{x},{y+h} Z", c, 2.5, f) if b == "NOT" else P(f"M{x},{y} Q{x+w*.6},{y} {x+w},{m} Q{x+w*.6},{y+h} {x},{y+h} Q{x+w*.28},{m} {x},{y} Z", c, 2.5, f) + (P(f"M{x-7},{y} Q{x+w*.28-7},{m} {x-7},{y+h}", c, 2.5) if b == "XOR" else "")
    return s + (C(x + w + 4, m, 4, "#fff", c, 2) if n else "")
def gates(*k):
    """each gate alone: a clear gap between them, or they look like one circuit"""
    n = len(k); c = 300 / min(n, 4); s = ""
    for i, g in enumerate(k):
        x = (i % 4) * c + c / 2 - 22; y = 10 + 66 * (i // 4); s += (L((x - 7, y + 17), (x, y + 17), w=2.5) if g == "NOT" else L((x - (12 if g == "XOR" else 7), y + 9), (x + 4, y + 9), w=2.5) + L((x - (12 if g == "XOR" else 7), y + 25), (x + 4, y + 25), w=2.5)) + gsym(g, x, y, 38) + L((x + 38 + (8 if g in ("NAND", "NOR", "NOT") else 0), y + 17), (x + 53, y + 17), w=2.5) + T(x + 20, y + 52, g, 15, B)
    return S(300, 70 + 66 * ((n - 1) // 4), s)
def fromnand(k="NOT"):
    if k == "NOT": return S(300, 72, L((60, 34), (100, 34), w=2.5), L((100, 20), (100, 48), w=2.5), L((100, 20), (124, 20), w=2.5), L((100, 48), (124, 48), w=2.5), gsym("NAND", 124, 12, 54, 44), L((186, 34), (236, 34), w=2.5), T(40, 40, "1", 22, G, 800), T(254, 40, "0", 22, R, 800), T(150, 70, "", 1))
    if k == "AND": return S(300, 72, L((22, 22), (50, 22), w=2.5), L((22, 46), (50, 46), w=2.5), gsym("NAND", 50, 12, 54, 44), L((112, 34), (150, 34), w=2.5), L((150, 20), (150, 48), w=2.5), L((150, 20), (170, 20), w=2.5), L((150, 48), (170, 48), w=2.5), gsym("NAND", 170, 12, 54, 44), L((232, 34), (262, 34), w=2.5), T(280, 40, "AND", 17, G))
    # XOR from 4 NAND
    s = L((20, 30), (180, 30), w=2.5) + L((20, 104), (180, 104), w=2.5) + L((44, 30), (44, 58), (62, 58), w=2.5) + L((44, 104), (44, 76), (62, 76), w=2.5) + C(44, 30, 3, INK) + C(44, 104, 3, INK) + gsym("NAND", 62, 50) + L((114, 67), (144, 67), w=2.5) + L((144, 46), (144, 88), w=2.5) + L((144, 46), (150, 46), w=2.5) + L((144, 88), (150, 88), w=2.5)
    s = L((14, 30), (150, 30), w=2.5) + L((14, 104), (150, 104), w=2.5) + L((40, 30), (40, 58), (58, 58), w=2.5) + L((40, 104), (40, 76), (58, 76), w=2.5) + C(40, 30, 3, INK) + C(40, 104, 3, INK) + gsym("NAND", 58, 50) + L((110, 67), (132, 67), w=2.5) + L((132, 46), (132, 88), w=2.5) + L((132, 46), (150, 46), w=2.5) + L((132, 88), (150, 88), w=2.5) + C(132, 67, 3, INK)
    s += gsym("NAND", 150, 21) + gsym("NAND", 150, 79) + L((202, 38), (212, 38), (212, 58), (224, 58), w=2.5) + L((202, 96), (212, 96), (212, 76), (224, 76), w=2.5) + gsym("NAND", 224, 50) + L((276, 67), (292, 67), w=2.5)
    return S(300, 122, s, T(8, 24, "A", 15, B, a="start"), T(8, 122, "B", 15, B, a="start"), T(280, 56, "XOR", 13, G))


# ---------- numbers
def hand(n, lab=True):
    """fingers = 1 2 4 8 16 from the thumb (left)"""
    s = P("M96,150 L96,96 Q98,84 112,84 L214,84 Q226,86 226,100 L222,150 Z", INK, 3, SK); X = [(82, 74, -34), (112, 40, 0), (142, 30, 0), (172, 36, 0), (202, 52, 0)]
    for i, (x, y, r) in enumerate(X):
        on = n >> i & 1; h = (96 - y) if on else 18; yy = 96 - h if i else 0
        s += (f'<g transform="rotate({r} 100 118)">' + Q(84, 62 if on else 96, 22, 56 if on else 22, SK, INK, 3, 11) + "</g>") if i == 0 else Q(x, yy, 24, h + 6, SK, INK, 3, 11)
        v = 1 << i; lx, ly = (46, 62) if i == 0 else (x + 12, y - 8)
        if lab: s += T(lx, ly if on or i == 0 else 72, v, 18, G if on else GY, 800)
    return S(300, 156, s, T(262, 120, f"= {n}", 27, R, 800))
def lamps(bits, vals=None, lab=""):
    n = len(bits); w = 288 / n; r = min(15, w * .4); s = ""
    for i, b in enumerate(bits):
        x = 6 + w * (i + .5); s += C(x, 22, r, Y if b == "1" else "#E3E8F0", INK, 2) + T(x, 28, b, 16, INK if b == "1" else "#5B6472")
        if vals: s += T(x, 56, vals[i], 14, B)
    h = 44 + (18 if vals else 0); return S(300, h + (22 if lab else 0), s, T(150, h + 14, lab, 17) if lab else "")
V8 = [128, 64, 32, 16, 8, 4, 2, 1]
def tree():
    s = ""
    for r, k in enumerate((1, 2, 3)):
        n = 2 ** k; w = 236 / n; y = 18 + 34 * r
        for i in range(n):
            for j in range(k): s += C(58 + w * (i + .5) + (j - (k - 1) / 2) * 9, y, 4.2, Y if i >> (k - 1 - j) & 1 else "#fff", INK, 1.5)
        s += T(26, y + 7, n, 22, R, 800)
    return S(300, 104, s)
def levels10(): return S(300, 70, "".join(C(24 + 28 * i, 26, 11, f"rgb({226 + 3 * i},{230 - 3 * i},{238 - 21 * i})") for i in range(10)), "".join(T(24 + 28 * i, 58, i, 16) for i in range(10)))
def chip(lab="74LS08", n=14, hi=()):
    h = n // 2; w = 220 / h; s = ""
    for i in range(h): s += Q(40 + w * i + w / 2 - 6, 84, 12, 16, O if i + 1 in hi else "#C9CFDA", INK, 1.5, 2) + Q(40 + w * i + w / 2 - 6, 10, 12, 16, O if n - i in hi else "#C9CFDA", INK, 1.5, 2) + T(40 + w * i + w / 2, 114, i + 1, 12, "#5B6472")
    return S(300, 118, s, Q(34, 24, 232, 62, "#20242C", "#000", 2, 5), P("M34,47 a8,8 0 0 1 0,16", "#777", 2, "#777"), T(150, 62, lab, 20, "#fff"))
def carries(a, b):
    """Binary: the 1 that leaves a column is written above the NEXT one. String is aligned with the digits (last char = first column)"""
    c, r = 0, [" "]
    for x, y in zip(reversed(a), reversed(b)): c = int(x) + int(y) + c >> 1; r.append("1" if c else " ")
    return "".join(reversed(r))
def col(a, b, o, carry="", lab=""):
    """carry = 1 (all of them, counted) or a string aligned with the digits"""
    carry = carries(a, b) if carry == 1 else carry
    n = max(len(a), len(b), len(o)); s = ""; g = lambda t, y, c: "".join(T(190 - 26 * i, y, ch, 28, c, 800) for i, ch in enumerate(reversed(t)))
    s += g(a, 48, INK) + g(b, 78, INK) + T(190 - 26 * n, 78, "+", 26, "#5B6472") + L((190 - 26 * n - 6, 88), (206, 88), w=3.5) + g(o, 116, G)
    if carry: s += "".join(T(190 - 26 * i, 20, ch, 17, R) for i, ch in enumerate(reversed(carry)) if ch != " ")
    return S(300, 122 + (24 if lab else 0), s, T(150, 140, lab, 16, G) if lab else "")
def addchain(a=3, b=5, step=2):
    """0 = the 4 boxes only | 1 = the two numbers go in, «؟» comes out | 2 = the answer"""
    s, c = "", 0
    for i in range(4):
        x, y = a >> i & 1, b >> i & 1; t = x + y + c; px = 232 - 70 * i
        s += (T(px + 14, 18, x, 18) + T(px + 40, 18, y, 18) if step else "") + L((px + 14, 23), (px + 14, 34), w=2.5) + L((px + 40, 23), (px + 40, 34), w=2.5) + Q(px, 34, 54, 36, "#E3ECFC", B) + T(px + 27, 58, "+", 24, B) + L((px + 27, 70), (px + 27, 82), w=2.5) + T(px + 27, 104, t & 1 if step == 2 else "؟", 24, G if step == 2 else GY, 800); c = t >> 1
        if i < 3: s += A(px, 52, px - 15, 52, R if c or step < 2 else GY, 3.5) + (T(px - 8, 44, "1", 13, R) if c and step == 2 else "")
    return S(300, 110, s)
def dial(n=12, start=7, back=3, fwd=9):
    f = lambda k, r: (150 + r * math.sin(2 * math.pi * k / n), 74 - r * math.cos(2 * math.pi * k / n)); s = C(150, 74, 66, "#fff", INK, 3)
    lab = range(1, 13) if n == 12 else range(n)
    for k in lab: x, y = f(k, 54); e = (start - back) % n; s += (C(x, y, 11, Y if k % n == start % n else "#BFEBCF", INK, 1.5) if k % n in (start % n, e) else "") + T(x, y + 5, k, 14 if n == 12 else 12)
    def arc(st, k, r, c): p = [f(st + k * i / 24, r) for i in range(25)]; return L(*p[:-1], c=c, w=3.5) + A(*p[-3], *p[-1], c, 3.5)
    return S(300, 148, s, arc(start, -back, 38, R), arc(start, fwd, 26, B), T(262, 60, f"ارجع {back}", 17, R), T(262, 96, f"قدّم {fwd}", 17, B))


# ---------- inside the computer
def fb(kind="hold"):
    k = kind == "hold"; c = G if k else R; s = Q(104, 14, 96, 54, "#E3ECFC", B, 3) + T(152, 47, "Relay", 20, B) + L((200, 40), (246, 40), c=c) + P("M226,40 L226,96 L76,96 L76,40 L98,40", c, 4.5) + A(84, 40, 102, 40, c, 4) + bulb(262, 40, 1 if k else .4, 14)
    return S(300, 130, s, T(152, 122, "إيدي بعيدة، ولسه ماسك" if k else "نفس السلك، في الخرم التاني", 16, c))
GNAME = "من صفر لـ AI"   # the game's name, not confirmed by Aly yet: change it here only, then python build.py

def orback(): return S(300, 124, L((58, 30), (128, 30), c=B), gsym("OR", 122, 18, 62, 46), L((184, 41), (252, 41), c=G), P("M222,41 L222,92 L84,92 L84,52 L112,52", G, 4.5), A(96, 52, 126, 52, G, 4), T(153, 47, "OR", 17, B, 800), bulb(267, 41, 1, 14), T(40, 36, "1", 22, G, 800), T(153, 116, "الخرج راجع لدخلها", 16, G))
def wave(n=5, lab="", stop=None):
    w = 270 / n; p = [(15, 48)]
    for i in range(n): x = 15 + w * i; p += [(x, 14), (x + w / 2, 14), (x + w / 2, 48), (x + w, 48)]
    return S(300, 58 + (22 if lab else 0), L(*p, c=R, w=4), T(150, 74, lab, 17) if lab else "")
def bus(names="ABCD", src=0, dst=1, val="5", clash=0):
    n = len(names); w = 280 / n; s = L((14, 100), (286, 100), c=R if clash else O, w=11); X = [10 + w * (i + .5) for i in range(n)]
    for i, x in enumerate(X):
        on = i in (src, dst) or clash; c = R if clash and i in (src, clash) else G if i in (src, dst) and not clash else GY
        s += Q(x - 23, 10, 46, 42, "#fff" if c == GY else "#FFFBEA", c, 3) + T(x, 38, names[i], 20)
        if i == src or i == clash and clash: s += A(x, 54, x, 92, c, 5)
        elif i == dst and not clash: s += A(x, 94, x, 57, c, 5)
        else: s += L((x, 54), (x, 94), c="#D5DAE3", w=2.5, d="3 5")
    return S(300, 132, s, T(150, 128, "اتنين اتكلموا مع بعض: خناقة" if clash else f"{names[src]} بيتكلم، و {names[dst]} بيسمع", 16, R if clash else INK))
def spag(n=7, lab=""):
    p = [(150 + 92 * math.cos(2 * math.pi * i / n - 1.57), 60 + 50 * math.sin(2 * math.pi * i / n - 1.57)) for i in range(n)]
    return S(300, 120 + (20 if lab else 0), "".join(L(p[i], p[j], c=(R, O, B, G, V)[(i + j) % 5], w=2) for i in range(n) for j in range(i)), "".join(Q(x - 13, y - 9, 26, 18, "#fff", INK, 2, 4) for x, y in p), T(150, 136, lab, 17, R) if lab else "")
def bld(fl, pc=None, hi=(), cols=1, lab=""):
    """fl = [(number, content)] ; pc = pointed flat"""
    n = len(fl); r = -(-n // cols); w = 200 if cols == 1 else (300 - 4 * cols) / cols; k0 = 32 if cols < 3 else 25; s = ""
    for i, (k, v) in enumerate(fl):
        x = (50 if cols == 1 else 2 + (w + 4) * (i // r)); y = 6 + 27 * (i % r); on = k == pc or k in hi
        s += Q(x, y, w, 25, "#FFE08A" if on else "#fff", INK, 2, 3) + Q(x, y, k0, 25, B, INK, 2, 3) + T(x + k0 / 2, y + 18, k, 15, "#fff") + T(x + k0 + (w - k0) / 2, y + 18, v, min(16, 1.8 * (w - k0 - 6) / max(1, len(str(v)))))
        if k == pc and cols == 1: s += T(274, y + 20, "👈", 22)
    return S(300, 12 + 27 * r + (22 if lab else 0), s, T(150, 28 + 27 * r, lab, 16) if lab else "")
def machine(on=(), full=0, **v):
    """blocks around the Bus. on = lit blocks; values by name. A letter pair like SW→A lights both"""
    N = [("SW", "المفاتيح", 10, 8, 104), ("A", "A", 186, 8, 104), ("ALU", "ALU", 186, 54, 104), ("B", "B", 186, 100, 104), ("OUT", "الخرج", 10, 100, 104)] + ([("RAM", "RAM", 10, 54, 104)] if full else [])
    s = Q(139, 6, 22, 130, O if on else "#F3D9BF", O, 2, 4) + T(150, 76, "", 12) + f'<g transform="rotate(-90 150 72)">{T(150, 78, "Bus", 16, "#fff" if on else O)}</g>'
    for k, t, x, y, w in N:
        l = k in on; val = v.get(k); s += Q(x, y, w, 36, "#FFE08A" if l else "#fff", G if l else GY, 3) + (T(x + w / 2, y + 25, t, 17) if val is None else T(x + (24 if len(t) < 4 else 30), y + 24, t, 14 if len(t) < 6 else 12, "#5B6472") + T(x + (72 if len(t) < 4 else 78), y + 26, val, 21, R, 800)) + L((x + w, y + 18), (139, y + 18), c=G if l else GY, w=4 if l else 2) if x < 100 else Q(x, y, w, 36, "#FFE08A" if l else "#fff", G if l else GY, 3) + (T(x + w / 2, y + 25, t, 17) if val is None else T(x + 22, y + 25, t, 14, "#5B6472") + T(x + 70, y + 26, val, 21, R, 800)) + L((x, y + 18), (161, y + 18), c=G if l else GY, w=4 if l else 2)
    if full: s += Q(90, 146, 200, 28, "#EADFFC" if "CTL" in on else "#fff", V, 3) + T(190, 166, "Gates بتضغط المفاتيح", 15, V) + Q(10, 146, 70, 28, "#FFE08A" if "PC" in on else "#fff", R, 3) + T(45, 166, f"العداد {v.get('PC', '')}".strip(), 14, R)
    return S(300, 180 if full else 142, s)
def split8(b, l, r): return S(300, 96, Q(20, 6, 128, 40, "#FFE08A", INK), Q(152, 6, 128, 40, "#D9E8FF", INK), T(84, 34, b[:4], 24, INK, 800), T(216, 34, b[4:], 24, INK, 800), T(84, 74, l, 16, O), T(216, 74, r, 16, B))
def cycle(hi=None, names=0):
    """hi = the step he is saying now: the steps after it have no name yet, and the way back comes at the end (hi None)"""
    s = ""
    for i, (t, e) in enumerate((("هات", "Fetch"), ("افهم", "Decode"), ("نفّذ", "Execute"))):
        x = 246 - 96 * i; on = hi is None or hi == i; new = hi is None or i <= hi
        s += C(x, 40, 34, B if on else LT if new else "#fff", B if new else "#D5DAE3", 3) + (T(x, 38 if names else 46, t, 18, "#fff" if on else INK) if new else "") + (T(x, 56, e, 12, "#fff" if on else INK) if names else "")
        if i < 2: s += A(x - 36, 40, x - 60, 40, INK if hi is None or i < hi else "#D5DAE3", 3)
    return S(300, 82, s) if hi is not None else S(300, 104, s, P("M54,76 Q54,96 80,96 L220,96 Q246,96 246,82", G, 3.5), A(246, 90, 246, 77, G, 3.5))
def vs(a, b, ta="", tb="", hi=()):
    """two columns of short lines; a = RIGHT (read first)"""
    n = max(len(a), len(b)); s = ""
    for x, q, t, c in ((152, a, ta, B), (4, b, tb, G)):
        s += Q(x, 24, 144, 8 + 23 * n, "#fff", c, 2.5) + T(x + 72, 17, t, 14, c) + "".join((Q(x + 4, 28 + 23 * i, 136, 22, "#FFE08A", "none", 0, 4) if i in hi else "") + T(x + 72, 45 + 23 * i, l, min(15, 235 / max(len(l), 1))) for i, l in enumerate(q))
    return S(300, 36 + 23 * n, s)
def strip(rng, top=100):
    s = ""
    for i, (a, b) in enumerate(rng): y = 6 + 22 * i; s += Q(10, y, 280, 15, "#EEF1F6", GY, 1, 3) + Q(10 + 280 * (a - 1) / top, y, max(5, 280 * (b - a + 1) / top), 15, Y, INK, 2, 3)
    return S(300, 28 + 22 * len(rng), s, T(12, 24 + 22 * len(rng), "1", 14, a="start"), T(288, 24 + 22 * len(rng), f"{top:,}", 14, a="end"))


# ---------- pictures, sound, net
SEV = ["00000000", "01111110", "00000110", "00001100", "00011000", "00011000", "00110000", "00000000"]
def shift(m, d=1): return ["0" * d + r[:-d] for r in m]
def grid(m, x, y, k, on=INK, hi=None, num=0):
    s = "".join(Q(x + k * j, y + k * i, k, k, on if c != "0" else "#fff", "#C3CAD6", 1, 0) + (T(x + k * (j + .5), y + k * (i + .72), c, k * .62, "#fff" if c != "0" else GY) if num else "") for i, r in enumerate(m) for j, c in enumerate(r))
    return s + (Q(x + k * hi[1], y + k * hi[0], k * 3, k * 3, "none", R, 4, 2) if hi else "")
def px(m=SEV, num=1, hi=None): return S(300, 142, grid(m, 84, 5, 16.5, INK, hi, num))
def px2(a=None, b=None, la="", lb=""): a = a or SEV; b = b or shift(SEV); return S(300, 156, grid(a, 160, 4, 16.5, num=1), grid(b, 8, 4, 16.5, num=1), T(226, 153, la, 15), T(74, 153, lb, 15))
def sound(n=17, lab=""):
    f = lambda i: (12 + 276 * i / 100, 48 - 34 * math.sin(i / 100 * 4 * math.pi) * (1 - i / 220)); return S(300, 96 + (22 if lab else 0), L((10, 48), (290, 48), c=GY, w=1.5), L(*[f(i) for i in range(101)], c=B, w=3), "".join(C(*f(100 * i / (n - 1)), 4.5, R, "#fff", 1) for i in range(n)), T(150, 112, lab, 16) if lab else "")
def turns(w=60, lab=""):
    s, x, k = "", 8, 0
    while x < 290: ww = min(w, 292 - x); s += Q(x, 8, ww, 34, (B, O)[k % 2], "none", 0, 2 if w > 8 else 0); x += ww; k += 1
    return S(300, 50 + (22 if lab else 0), s, T(150, 66, lab, 17) if lab else "")
def env(x, y, n, c=G): return Q(x - 18, y - 14, 36, 28, "#fff", c, 2.5, 3) + L((x - 18, y - 13), (x, y - 3), (x + 18, y - 13), c=c, w=2) + T(x, y + 10, n, 13, c, 800)
def packs(st="split"):
    if st == "split": return S(300, 92, Q(40, 6, 220, 28, "#E3ECFC", B), T(150, 26, "الفطار بعد خمس دقايق", 16), "".join(env(240 - 60 * i, 72, i + 1) for i in range(4)), "".join(A(240 - 60 * i, 38, 240 - 60 * i, 56, GY, 2.5) for i in range(4)))
    if st == "mixed": return S(300, 36, "".join(env(240 - 60 * i, 18, n, O) for i, n in enumerate((1, 3, 4, 2))))
    if st == "order": return S(300, 84, "".join(env(240 - 60 * i, 18, n, O) for i, n in enumerate((1, 3, 4, 2))), "".join(env(240 - 60 * i, 66, n) for i, n in enumerate((1, 2, 3, 4))), A(150, 34, 150, 50, INK, 3))
    if st == "lost": return S(300, 70, "".join(env(240 - 60 * i, 24, n) for i, n in enumerate((1, 2, 3, 4)) if n != 2), Q(162, 10, 36, 28, "none", R, 2.5, 3), T(180, 30, "؟", 18, R), T(150, 64, "مين ناقص؟", 16, R))
    N = {"أنا": (268, 58), "1": (196, 24), "2": (196, 94), "3": (108, 24), "4": (108, 94), "هو": (32, 58)}; bad = st == "closed"; s = ""
    for a, b in (("أنا", "1"), ("أنا", "2"), ("1", "3"), ("2", "4"), ("1", "4"), ("3", "هو"), ("4", "هو")): s += L(N[a], N[b], c=R if bad and (a, b) == ("1", "3") else "#B9C2D0", w=4, d="4 7" if bad and (a, b) == ("1", "3") else "")
    s += "".join(C(*p, 22 if not k.isdigit() else 15, "#E3ECFC" if not k.isdigit() else "#fff", B, 2.5) + T(p[0], p[1] + 6, "🚪" if k.isdigit() else k, 16) for k, p in N.items()) + (T(152, 32, "✗", 24, R, 800) + env(152, 60, 2, O) if bad else env(152, 24, 1))
    return S(300, 122, s)


# ---------- AI
def neuron(ins, lim=None, out=None, note=""):
    """ins = [(label, value, weight)] top to bottom, inputs on the RIGHT. lim None = only the importances and «؟»: no ×, no limit, no answer yet"""
    n = len(ins); s = ""; t = sum(v * w for _, v, w in ins); H = max(76, 58 * n - 16)
    for i, (l, v, w) in enumerate(ins): y = 21 + 58 * i; s += L((206, y), (146, H / 2), c=G if w > 0 else R, w=2 + abs(w) * 1.6) + Q(200, y - 17, 98, 34, "#FFE08A" if v else "#fff", INK) + T(249, y + 6, f"{l} = {v}", min(16, 165 / (len(l) + 4))) + cloud(172, y * .65 + H / 2 * .35, ("" if lim is None else "×") + (f"−{-w}" if w < 0 else str(w)), G if w > 0 else R)
    if lim is None: return S(300, H + 6, s, C(112, H / 2, 34, "#E3ECFC", B, 3), T(112, H / 2 + 10, "؟", 28, B, 800))
    ok = t >= lim if out is None else out; s += C(112, H / 2, 34, "#E3ECFC", B, 3) + T(112, H / 2 - 2, t if out is None else "؟", 20, B, 800) + T(112, H / 2 + 17, f"الحد {lim}", 13) + A(76, H / 2, 54, H / 2, INK, 4) + T(28, H / 2 + 8, "آه" if ok else "لأ", 24, G if ok else R, 800)
    return S(300, H + 6 + (22 if note else 0), s, T(150, H + 22, note, 16, R) if note else "")
def net(ls=(3, 4, 4, 2), lab=None, back=0):
    X = [270 - 240 * i / (len(ls) - 1) for i in range(len(ls))]; N = [[(x, 56 + (j - (n - 1) / 2) * 27) for j in range(n)] for x, n in zip(X, ls)]
    s = "".join(L(p, q, c="#C3CAD6", w=1.6) for a, b in zip(N, N[1:]) for p in a for q in b) + "".join(C(x, y, 10, (Y, "#D9E8FF", "#D9E8FF", "#D9E8FF", "#BFEBCF")[0 if i == 0 else 4 if i == len(N) - 1 else 1], INK, 2) for i, l in enumerate(N) for x, y in l)
    return S(300, 136, s, (A(40, 122, 262, 122, R, 4) if back else "".join(T(x, 130, t, 14) for x, t in zip((X[0], sum(X[1:-1]) / max(1, len(X) - 2), X[-1]), lab or ("داخل", "Layers", "طالع")))))
def hill(mode="good"):
    f = lambda x: 24 + 84 * (1 - ((x - 150) / 130) ** 2); s = P("M14," + f"{f(14):.0f} " + " ".join(f"L{x},{f(x):.1f}" for x in range(14, 288, 8)), G, 5) + ("" if mode == "fog" else T(150, 128, "أقل غلط", 15, G))
    pts = {"good": [30, 90, 128, 146], "small": [30, 36, 42, 48, 54], "big": [120, 192, 84, 236, 30], "fog": [48]}[mode]
    s += "".join(C(x, f(x) - 9, 9, R if i == len(pts) - 1 else "#F7B0B0", INK, 1.8) for i, x in enumerate(pts)) + "".join(P(f"M{a},{f(a)-20} Q{(a+b)/2},{min(f(a), f(b))-44} {b},{f(b)-20}", R, 2, o='stroke-dasharray="4 5"') for a, b in zip(pts, pts[1:]) if mode != "small")
    if mode == "fog": s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="#DDE3EC" opacity=".93"/>' for x, y in ((150, 82), (210, 60), (243, 88), (190, 100), (110, 104))) + A(62, f(48) - 4, 84, f(84) - 12, R, 4) + T(204, 82, "ضباب", 16, "#5B6472")
    return S(300, 134, s)
def rates():
    """the same hill three times: steps too small | right | too big"""
    s = ""
    for i, (p, t, c) in enumerate((((30, 52, 74), "صغير أوي", R), ((30, 90, 128, 146), "مظبوط", G), ((120, 192, 84, 236, 30), "كبير أوي", R))):
        X = lambda x: 204 - i * 100 + x * .31; H = lambda x: 20 + 46 * (1 - ((x - 150) / 130) ** 2)
        s += P("M" + " L".join(f"{X(x):.1f},{H(x):.1f}" for x in range(20, 282, 10)), G, 4) + "".join(P(f"M{X(a):.1f},{H(a)-9:.1f} Q{(X(a)+X(b))/2:.1f},{min(H(a), H(b))-20:.1f} {X(b):.1f},{H(b)-9:.1f}", R, 1.5, o='stroke-dasharray="3 3"') for a, b in zip(p, p[1:]))
        s += "".join(C(X(x), H(x) - 5, 4.5, R if k == len(p) - 1 else "#F7B0B0", INK, 1.4) for k, x in enumerate(p)) + T(204 - i * 100 + 46, 88, t, 14, c)
    return S(300, 94, s)
def fit(w=2, b=1, q="9", rule=False):
    """points 1→3, 2→5, 3→7 and a guess line w*x+b"""
    X = lambda x: 36 + 60 * x; Yy = lambda y: 122 - 10.5 * y; s = L((30, 6), (30, 122), (290, 122), c=GY, w=2) + L((X(0), Yy(b)), (X(4.1), Yy(w * 4.1 + b)), c=B, w=4)
    if rule:      # the second rule itself, computed: 2x + 1 + 15(x-1)(x-2)(x-3). It touches the 3 points and leaves the page after them
        k = [(X(x / 50), Yy(v)) for x in range(50, 170) if (v := 2 * x / 50 + 1 + 15 * (x / 50 - 1) * (x / 50 - 2) * (x / 50 - 3)) < 11]; s += L(*k, c=O, w=2.5, d="6 5") + A(k[-1][0] - .6, 12, k[-1][0], 1, O, 2)
    return S(300, 144, s, "".join(C(X(x), Yy(y), 7, R, "#fff", 1.5) + T(X(x), 140, x, 15) for x, y in ((1, 3), (2, 5), (3, 7))), T(X(4), 140, 4, 15), T(X(4) - 2, 14, q, 16, O, 800) if rule else T(X(4) - 14, 22, q, 21, G, 800))
def bars(v, lab, bad=False):
    n = len(v); w = 280 / n; m = max(v); s = ""
    for i, (a, t) in enumerate(zip(v, lab)): h = max(2.5, 74 * a / m); x = 290 - w * (i + 1); s += Q(x + w * .2, 98 - h, w * .6, h, R if bad else B, "none", 0, 3) + T(x + w / 2, 92 - h, f"{a:g}", 16) + T(x + w / 2, 116, t, 14)
    return S(300, 122, s)
def conv(pos=(2, 3), out="", m=None):
    """3x3 window with the filter -1 0 1: the number is computed, not typed"""
    m = m or ["00001111"] * 8; v = sum(int(m[pos[0] + i][pos[1] + j] != "0") * (j - 1) for i in range(3) for j in range(3))
    return S(300, 142, grid(m, 150, 5, 16.5, INK, pos, 1), A(146, 60, 108, 60, R, 4), T(60, 72, out or v, 34, G if v else GY, 800), T(60, 98, "اضرب واجمع", 15))
def filt(v=((-1, 0, 1),) * 3): return S(300, 100, "".join(Q(102 + 32 * j, 2 + 32 * i, 32, 32, "#BFEBCF" if c > 0 else "#FBD0D0" if c < 0 else "#fff", INK, 2, 2) + T(118 + 32 * j, 24 + 32 * i, f"{c}".replace("-", "−"), 18) for i, r in enumerate(v) for j, c in enumerate(r)))
def cards31():
    """5 magic cards to copy by hand: card k holds the numbers 1..31 whose bit k is 1. First number (red) = what you add"""
    s = ""
    for k in range(5):
        x = 242 - k * 60; s += Q(x, 4, 55, 148, "#fff", O, 2.5, 6)
        for j, v in enumerate(i for i in range(1, 32) if i >> k & 1): s += T(x + 16 + j % 2 * 23, 22 + j // 2 * 17.4, v, 13.5, R if not j else INK, 800 if not j else 600)
    return S(300, 156, s).replace('style="', 'style="max-height:170px;', 1)
def cards(*w, q=None):
    """first word on the right; q = [(word, share)] choices for the next word"""
    n = len(w) + (1 if q else 0); k = 292 / n; s = "".join(Q(300 - k * (i + 1), 8, k - 8, 36, "#FFFBEA", O) + T(300 - k * (i + .5) - 4, 32, t, min(18, 1.7 * k / max(len(t), 1))) for i, t in enumerate(w))
    if q: s += Q(4, 8, k - 8, 36, "#fff", R, 3) + T(k / 2, 33, "؟", 22, R, 800) + "".join(T(250, 74 + 28 * i, a, 17) + Q(196 - 150 * p, 60 + 28 * i, 150 * p, 18, G if i == 0 else GY, "none", 0, 4) + T(24, 75 + 28 * i, t, 16) for i, (a, p, t) in enumerate(q))
    return S(300, 52 + (28 * len(q) + 6 if q else 0), s)
def room(): return S(300, 104, Q(84, 6, 132, 90, "#F4F6FA", INK, 3), T(150, 54, "🧍📖", 34), T(150, 86, "مش عارف اللغة", 14, R), Q(236, 66, 44, 26, "#fff", B), T(258, 85, "؟", 17, B), A(234, 80, 206, 80, B, 3.5), Q(20, 66, 44, 26, "#fff", G), T(42, 85, "✓", 17, G), A(94, 80, 67, 80, G, 3.5))


# ---------- S3 (2026-12-22): every thing gets its name, and no tool before its reason
def field(lab=""):
    """charged ruler + the area around it: the paper inside is pulled, the paper outside is not"""
    s = "".join(f'<ellipse cx="178" cy="62" rx="{r}" ry="{r*.5:.0f}" fill="{B}" fill-opacity="{o}" stroke="{B}" stroke-width="1.8" stroke-dasharray="5 6"/>' for r, o in ((112, .06), (86, .08), (60, .1)))
    s += Q(130, 53, 96, 17, "#FFE9B8", O)
    pc = lambda x, y, a: f'<rect x="{x-8}" y="{y-5}" width="16" height="11" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({a} {x} {y})"/>'
    s += pc(196, 100, 18) + A(196, 91, 192, 75, G, 3) + pc(132, 97, -14) + A(134, 88, 141, 75, G, 3) + pc(26, 62, 0)
    return S(300, 142 + (20 if lab else 0), s, T(34, 88, "بعيدة", 14, R), T(160, 135, "جوه المجال", 15, G), T(150, 158, lab, 16) if lab else "")
def cup(n=3, spark=0):
    """small plastic cup, foil inside and outside: n charges held on the two sides"""
    s = P("M104,14 L118,112 L182,112 L196,14", "#8A93A3", 15) + P("M104,14 L118,112 L182,112 L196,14", "#EAF2FF", 9) + P("M96,36 L108,122 L192,122 L204,36", "#AEB6C2", 5) + P("M116,34 L127,103 L173,103 L184,34", "#AEB6C2", 5)
    for i in range(n): y = 48 + 19 * i; s += el(125 + 3 * i, y, 6) + el(175 - 3 * i, y, 6) + plus(92 + 3 * i, y + 4, 6) + plus(208 - 3 * i, y + 4, 6)
    s += T(262, 46, "فويل برا", 14) + L((232, 42), (212, 46), w=2) + T(38, 46, "فويل جوه", 14) + L((68, 42), (120, 40), w=2) + T(262, 96, "بلاستيك", 14, "#5B6472") + L((236, 92), (196, 88), c="#5B6472", w=2)
    if spark: s += P("M150,100 Q150,150 70,140 Q36,132 52,92 L70,84", O, 4) + T(78, 84, "⚡", 26)
    return S(300, 150 if spark else 132, s)
def card(title, *rows):
    """what we know so far: (emoji, text)"""
    h = 27; s = Q(14, 4, 272, 40 + h * len(rows), "#fff", B, 2.5, 10) + Q(14, 4, 272, 30, B, B, 2.5, 10) + T(150, 25, title, 17, "#fff", 800)
    for i, (e, t) in enumerate(rows): s += T(266, 58 + h * i, e, 19) + T(246, 58 + h * i, t, min(16.5, 380 / max(len(t), 1)), INK, 700, "end")
    return S(300, 48 + h * len(rows), s)
def lemon(kind="two"):
    """TWO lemons one behind the other, like the experiment (one alone is too weak for the clock). two = nail + copper | same = only nails: it stops | air = nothing between them"""
    on = kind == "two"; c = R if on else INK; cu, zn = "#E07B39", "#8791A1"; s = ""
    for x in (58, 152):
        s += f'<ellipse cx="{x}" cy="88" rx="43" ry="29" fill="#FFE45C" stroke="{INK}" stroke-width="2.5"/>' if kind != "air" else f'<rect x="{x - 40}" y="60" width="80" height="58" rx="10" fill="#F4F6FA" stroke="{GY}" stroke-width="2" stroke-dasharray="6 6"/>' + T(x, 113, "هوا", 13, GY)
        for d, m in ((-17, zn), (17, zn if kind == "same" else cu)): s += L((x + d, 48), (x + d, 95), c=m, w=8) + T(x + d * 1.4, 134, "مسمار" if m == zn else "نحاس", 12.5, INK if m == zn else cu)
    s += L((75, 48), (75, 34), (135, 34), (135, 48), c=c) + L((41, 48), (41, 12), (274, 12), (274, 50), c=c) + L((169, 48), (169, 24), (232, 24), (232, 50), c=c)
    s += Q(212, 50, 82, 48, "#2F3A4D", INK, 2.5, 8) + Q(219, 57, 68, 34, "#DCEBD8" if on else "#C9CFDA", INK, 1.5, 4) + T(253, 81, "12:07" if on else "", 21, INK, 800)
    return S(300, 158, s, T(253, 118, "شغالة" if on else "وقفت", 16, G if on else R), T(105, 153, {"two": "من غير بطارية", "same": "زي بعض", "air": "مفيش حاجة بينهم"}[kind], 15, G if on else R))
def board(on=1):
    """breadboard: every 5 holes in a row are joined by one metal strip underneath"""
    s = Q(24, 4, 252, 108, "#F7F4EA", INK, 2.5, 8); cs = (R, B, G)
    for r in range(3):
        y = 26 + 32 * r
        for g in (0, 1):
            x0 = 44 + g * 124; s += Q(x0 - 9, y - 9, 106, 18, cs[r] if (g, r) in ((0, 0), (1, 1)) and on else "#E3E7EE", "none", 0, 9) + "".join(Q(x0 + 22 * i - 5, y - 5, 10, 10, INK, INK, 0, 2) for i in range(5))
    s += L((44, 26), (20, 46), c=R, w=5) + L((88, 26), (88, 0), c=R, w=5)
    return S(300, 136, s, T(150, 131, "كل 5 خرام متوصلين من تحت", 15.5))
def gen(v="0.8 V", spin=1):
    """toy motor turned by hand -> the meter shows a push"""
    s = Q(186, 34, 84, 56, "#C9CFDA", INK, 2.5, 10) + L((270, 62), (290, 62), c="#6E7888", w=6) + L((186, 48), (128, 48), c=R if spin else INK) + L((186, 76), (128, 76), c=R if spin else INK) + T(228, 70, "🧲", 26)
    s += (P("M262,24 A34,34 0 0 1 296,50", R, 4) + A(292, 42, 297, 54, R, 3.5) if spin else "") + Q(34, 20, 94, 84, Y, INK, 2.5, 10) + Q(44, 30, 74, 32, "#DCEBD8", INK, 2, 4) + T(81, 53, v if spin else "0", 20, INK, 800) + C(81, 82, 12) + L((81, 82), (88, 74), w=3)
    return S(300, 126, s, T(228, 112, "بتلفّه بإيدك" if spin else "واقف", 15.5, G if spin else R), T(81, 122, "الزقة", 14))

# ---------- episode 1: counting, measuring, dividing, gears
def peb(big=0, small=0, lab=""):
    """stones: a big one stands for ten small ones"""
    st = lambda x, y, r, c, a: f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.78:g}" fill="{c}" stroke="{INK}" stroke-width="2.5" transform="rotate({a} {x} {y})"/>'
    n = big + small; w = 36 * big + 24 * small; x = 150 - w / 2; s = ""      # big ones on the LEFT, like the digits of the number
    for i in range(n):
        k = 36 if i < big else 24; x += k / 2; s += st(round(x, 1), 34, 15 if i < big else 9, "#8E97A6" if i < big else "#C9CFDA", (i * 37) % 50 - 25) + (T(x, 40, "10", 13, "#fff", 800) if i < big else ""); x += k / 2
    return S(300, 62 + (18 if lab else 0), s, T(150, 74, lab, 16) if lab else "")
def standin():
    """a stone stands for a sheep (the stone emoji is missing on Windows 10, so it is drawn)"""
    return S(300, 76, f'<ellipse cx="225" cy="32" rx="26" ry="19" fill="#C9CFDA" stroke="{INK}" stroke-width="3" transform="rotate(-12 225 32)"/>', T(150, 40, "=", 26, GY), T(75, 46, "🐑", 40), T(225, 72, "حجر", 15), T(75, 72, "خروف", 15))
def span2():
    """one cloth, two different hands"""
    s = ""
    for y, n, c, l in ((10, 4, B, "إيد كبيرة: 4"), (74, 6, O, "إيد صغيرة: 6")):
        s += Q(20, y, 260, 26, "#FBE3EC", INK, 2.5, 3) + "".join(L((20 + 260 * i / n, y), (20 + 260 * i / n, y + 26), c=c, w=3) + T(20 + 260 * (i + .5) / n, y + 19, i + 1, 15, c, 800) for i in range(n)) + T(150, y + 46, l, 16, c)
    return S(300, 126, s)
def rulers2(a=3, b=5, ans=True):
    """a normal ruler has its marks on one edge only: the 2nd lies ON the 1st, a bit lower, so both scales are readable; it starts at a, and its b is under a + b"""
    k = 25; X = lambda v: 24 + k * v; s = Q(12, 6, 276, 62, "#D9E8FF", B, 2.5, 4) + Q(X(a) - 12, 44, 276 - k * a, 46, "#FFE9B8", O, 2.5, 4)
    s += "".join(L((X(v), 6), (X(v), 16), w=2) + T(X(v), 36, v, 15, G if ans and v == a + b else INK, 800) for v in range(11))
    s += "".join(L((X(a + v), 44), (X(a + v), 54), w=2) + T(X(a + v), 74, v, 15, G if ans and v == b else INK, 800) for v in range(11 - a))
    s += C(X(a), 31, 11, "none", R, 3) + C(X(a), 69, 11, "none", R, 3)
    if ans: s += C(X(a + b), 31, 11, "none", G, 3) + C(X(a + b), 69, 11, "none", G, 3)
    return S(300, 114, s, T(150, 108, f"{a} + {b} = {a + b}" if ans else f"صفر التانية تحت الـ {a}", 17, G if ans else R, 800))
def plates(n=12, k=3):
    """n dates shared on k plates"""
    m = n // k; w = 292 / k; r = min(34, w / 2 - 3); s = ""
    for i in range(k):
        x = 4 + w * (i + .5); s += C(x, 40, r, "#fff", GY, 3) + C(x, 40, r - 6, "#F4F6FA", LT, 1.5)
        for j in range(m): a = 2 * math.pi * j / m; q = 0 if m == 1 else (r - 14 if m < 5 else r - 12); s += f'<ellipse cx="{x + q * math.cos(a):.1f}" cy="{40 + q * math.sin(a):.1f}" rx="6.5" ry="4.2" fill="#7A3E1D" stroke="{INK}" stroke-width="1.2"/>'
        s += T(x, 92, m, 18, G, 800)
    return S(300, 98, s)
def counter(v="0009", hi=(), lab=""):
    """hand tally counter"""
    n = len(v); s = Q(66, 26, 168, 62, "#C9CFDA", INK, 3, 20) + Q(222, 10, 26, 20, R, INK, 2.5, 5)
    for i, d in enumerate(v): s += Q(82 + 34 * i, 38, 32, 38, "#fff" if i not in hi else "#FFE08A", INK, 2.5, 3) + T(98 + 34 * i, 66, d, 26, INK, 800)
    return S(300, 94 + (20 if lab else 0), s, T(150, 108, lab, 16) if lab else "")
def gear(x, y, r, n=10, f="#D9E8FF", c=B, rot=0.0, long=None):
    p = []
    for i in range(n):
        a = rot + 2 * math.pi * i / n; e = r + (16 if i == long else 7); h = math.pi / n
        p += [(x + r * math.cos(a - h * .9), y + r * math.sin(a - h * .9)), (x + r * math.cos(a - h * .5), y + r * math.sin(a - h * .5)), (x + e * math.cos(a - h * .28), y + e * math.sin(a - h * .28)), (x + e * math.cos(a + h * .28), y + e * math.sin(a + h * .28)), (x + r * math.cos(a + h * .5), y + r * math.sin(a + h * .5))]
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{f}" stroke="{c}" stroke-width="2.5" stroke-linejoin="round"/>' + C(x, y, 4, INK, INK, 1)
def carry():
    """one long tooth: a full turn on the right moves the left wheel one step"""
    a = math.pi; lt = (212 - 50, 56)
    s = gear(212, 56, 36, 10, "#FFE9B8", O, a, 0) + gear(108, 56, 42, 10, "#D9E8FF", B, math.pi / 10) + C(212 - 45, 56, 10, "none", R, 3)
    return S(300, 132, s, T(212, 50, "آحاد", 14), T(108, 50, "عشرات", 14), T(212, 124, "لفة كاملة", 16, O, 800), T(100, 124, "خطوة واحدة", 16, B, 800))
def punch(p=(1, 0, 1, 1, 0, 0, 1, 0)):
    """a hole lifts its thread, no hole leaves it down"""
    s = Q(40, 4, 220, 40, "#F2DDB4", INK, 2.5, 3); X = lambda i: 60 + 26 * i
    for i, v in enumerate(p): s += C(X(i), 24, 7, INK if v else "#F2DDB4", INK if v else "#D8BE8B", 2) + L((X(i), 62 if v else 86), (X(i), 112), c=G if v else GY, w=5) + (A(X(i), 80, X(i), 52, G, 3.5) if v else "")
    return S(300, 136, s, T(150, 132, "خرم: الخيط يترفع", 16, G))
def engine(): return S(300, 90, Q(196, 30, 92, 50, "#FFE08A", INK, 2.5, 8), Q(104, 30, 80, 50, "#D9E8FF", INK, 2.5, 8), Q(12, 30, 80, 50, "#DDF3E4", INK, 2.5, 8), T(242, 61, "كروت أوامر", 15), T(144, 61, "يحسب", 17), T(52, 61, "يفتكر", 17), A(196, 55, 185, 55, INK, 3), A(104, 46, 93, 46, INK, 3), A(92, 66, 103, 66, INK, 3), T(150, 18, "كلها تروس", 16))

# ---------- 2026-12-24: Aly's edits, episode 1
def stone(x, y, r=9, big=0): return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{r}" ry="{r*.78:g}" fill="{"#8E97A6" if big else "#C9CFDA"}" stroke="{INK}" stroke-width="2.2"/>' + (T(x, y + r * .4, "10", r * .9, "#fff", 800) if big else "")
def sheep(x, y, k=1.0, f="#fff"):
    s = "".join(L((x + q * k, y + 8 * k), (x + q * k, y + 21 * k), w=3) for q in (-10, 11)) + "".join(C(x + a * k, y + b * k, 9 * k, f, INK, 2) for a, b in ((-13, 0), (-4, -8), (8, -8), (16, 1), (6, 6), (-6, 6)))
    return s + f'<ellipse cx="{x + 2 * k:g}" cy="{y - 1 * k:g}" rx="{15 * k:g}" ry="{9 * k:g}" fill="{f}"/><ellipse cx="{x - 23 * k:g}" cy="{y - 5 * k:g}" rx="{7 * k:g}" ry="{9 * k:g}" fill="{INK if f == "#fff" else "#F4F6FA"}" stroke="{INK}" stroke-width="2"/>'
def standin3():
    """any sheep (white, black, small) = the same stone"""
    s = sheep(248, 36, 1.15) + sheep(152, 38, 1, "#4B4038") + sheep(60, 46, .62) + "".join(L((x, 68), (x, 78), c=GY, w=2.5) + stone(x, 90, 13) for x in (248, 152, 60))
    return S(300, 126, s, T(150, 122, "الخروف بيتغير، والحجر هو هو", 15))
def three():
    """the same 3 stones stand for any 3 things"""
    s = "".join(stone(214 + 26 * i, 54, 11) for i in range(3)) + T(178, 60, "=", 24, GY)
    for i, (e, t) in enumerate((("🐑", "خرفان"), ("🌴", "بلح"), ("☀️", "أيام"))): s += "".join(T(128 - 27 * j, 28 + 34 * i, e, 20) for j in range(3)) + T(34, 28 + 34 * i, t, 14)
    return S(300, 108, s)
def glyph(x, y, tens, ones, order=""):
    """old Egyptian digits: an arch = 10, a stroke = 1. order = 'tuotu' to mix them (the value does not change)"""
    s = ""
    for k in order or "t" * tens + "u" * ones:
        if k == "t": s += P(f"M{x},{y+26} V{y+9} a8,8 0 0 1 16,0 V{y+26}", INK, 4); x += 25
        else: s += L((x + 3, y + 3), (x + 3, y + 26), w=4.5); x += 13
    return s
def say23(ask=0):
    """ask 0 = the stones and the Egyptian signs only; 1 = the same stones, and the three languages of the next line"""
    s = "".join(stone(100 + 36 * i, 16, 14, 1) for i in range(2)) + "".join(stone(166 + 22 * i, 18, 8) for i in range(3))
    if not ask: return S(300, 82, s, Q(78, 36, 144, 42, "#fff", GY, 1.5) + T(150, 74, "مصري قديم", 11, "#5B6472") + f'<g transform="translate(120 39) scale(.72)">{glyph(0, 0, 2, 3)}</g>')
    for x, t, l in ((203, "二十三", "صيني"), (103, "twenty-three", "إنجليزي"), (3, "تلاتة وعشرين", "عربي")): s += Q(x, 36, 94, 42, "#fff", GY, 1.5) + T(x + 47, 59, t, 14, B, 800) + T(x + 47, 74, l, 11, "#5B6472")
    return S(300, 82, s)
def place23():
    s = Q(154, 4, 142, 78, "#fff", G) + glyph(177, 14, 2, 3, "ututu") + T(225, 70, "لخبطناهم: لسه 23", 14, G) + Q(4, 4, 142, 78, "#fff", R) + T(110, 40, "23", 28, INK, 800) + A(88, 31, 62, 31, R) + T(38, 40, "32", 28, R, 800) + T(75, 70, "لخبطناهم: بقت 32", 14, R)
    return S(300, 88, s)
def zero3(full=0):
    s = "".join(Q(42 + 76 * i, 24, 66, 50, "#fff" if v or full else "#FFF3D6", B if v else R, 3) + T(75 + 76 * i, 60, v if v else ("0" if full else ""), 32, INK if v else R, 800) + T(75 + 76 * i, 17, l, 14) for i, (v, l) in enumerate((("2", "مية"), ("", "عشرة"), ("3", "واحد"))))
    return S(300, 100, s, T(150, 94, "203" if full else "مفيش ولا عشرة. نكتب إيه هنا؟", 15 if not full else 18, G if full else R, 800))
def swap10():
    """17 + 5: ten small stones become one big"""
    s = stone(284, 32, 14, 1) + "".join(stone(166 + 19 * (i % 6), 22 + 21 * (i // 6), 8) for i in range(12)) + f'<rect x="153" y="10" width="98" height="46" rx="16" fill="none" stroke="{R}" stroke-width="2.5" stroke-dasharray="6 5"/>'
    s += A(146, 32, 116, 32, INK, 4) + stone(24, 32, 14, 1) + stone(56, 32, 14, 1) + stone(82, 32, 8) + stone(102, 32, 8)
    return S(300, 84, s, T(222, 78, "17 + 5: كبير، و 12 صغيرين", 14), T(62, 78, "22", 18, G, 800))
def abacus(*vals):
    """each column: one bead worth 5 above the bar, four beads worth 1 below; a bead counts when it touches the bar"""
    n = len(vals); s = ""; w = 96
    for i, v in enumerate(vals):
        x0 = 300 - (300 - n * w - (n - 1) * 34) / 2 - w - i * (w + 34); s += Q(x0, 4, w, 104, "#FFF7E3", INK, 3, 6) + Q(x0, 38, w, 6, INK, INK, 0, 0)
        for j, d in enumerate((v // 10, v % 10)):
            x = x0 + 26 + 44 * j; s += L((x, 6), (x, 106), c=GY, w=2.5); f, o = d // 5, d % 5; bead = lambda y, on: f'<ellipse cx="{x}" cy="{y}" rx="15" ry="6.2" fill="{O if on else "#E7D3AE"}" stroke="{INK}" stroke-width="1.8"/>'
            s += bead(30 if f else 13, f) + "".join(bead(51 + 13 * k if k < o else 62 + 13 * k - 5, k < o) for k in range(4))
        s += T(x0 + w / 2, 126, v, 18, G if i == n - 1 and n > 1 else INK, 800)
        if i: s += A(x0 + w + 29, 56, x0 + w + 6, 56, INK, 3.5)
    return S(300, 132, s)
def cubit():
    s = Q(12, 26, 276, 30, "#E7C48E", INK, 2.5, 3)
    for i in range(1, 28): x = 12 + 276 * i / 28; s += L((x, 26), (x, 56 if i % 4 == 0 else 36), w=2.6 if i % 4 == 0 else 1.2)
    return S(300, 86, s, T(150, 18, "طول الدراع، من الكوع لطرف الصباع", 14), T(150, 78, "7 كفوف، و 28 صباع", 16, O, 800))
def units():
    s = "".join(Q(288 - w, 6 + 25 * i, w, 18, c, INK, 2, 3) + T(288 - w / 2, 20 + 25 * i, "1", 14, INK, 800) for i, (w, c) in enumerate(((150, "#D9E8FF"), (232, "#FFE9B8"), (186, "#DDF3E4"), (120, "#FBE3EC"))))
    return S(300, 126, s, T(150, 122, "كل مكان، والواحد بتاعه", 15, R))
def earth():
    s = C(210, 60, 52, "#D9E8FF", B, 3) + f'<ellipse cx="210" cy="60" rx="52" ry="14" fill="none" stroke="{B}" stroke-width="2" stroke-dasharray="5 5"/>' + P("M210,8 A52,52 0 0 1 262,60", R, 6) + T(210, 26, "", 10)
    return S(300, 122, s, T(74, 40, "من القطب لخط الاستواء", 13.5, R), T(74, 66, "÷ 10,000,000", 18, INK, 800), T(74, 96, "= 1 متر", 20, G, 800))
def rulersx(a=2, b=3, ans=True):
    """the same two rulers with 1 2 4 8 16 32 64 on them: steps add, so the numbers multiply"""
    k = 40; X = lambda v: 30 + k * v; s = Q(12, 6, 276, 40, "#D9E8FF", B, 2.5, 4) + Q(X(a) - 16, 46, 288 - X(a) + 16, 40, "#FFE9B8", O, 2.5, 4)
    s += "".join(L((X(v), 36), (X(v), 46), w=2) + T(X(v), 28, 2 ** v, 15, G if ans and v == a + b else INK, 800) for v in range(7)) + "".join(L((X(a + v), 46), (X(a + v), 56), w=2) + T(X(a + v), 74, 2 ** v, 15, G if ans and v == b else INK, 800) for v in range(7 - a))
    if ans: s += C(X(a + b), 23, 14, "none", G, 3) + C(X(a + b), 69, 14, "none", G, 3)
    else: s += C(X(a), 23, 14, "none", R, 3) + C(X(a), 69, 14, "none", R, 3)
    return S(300, 114, s, T(150, 108, "4 × 8 = 32" if ans else "الـ 1 تحت الـ 4", 17, G if ans else R, 800))
def steps235(): return S(300, 96, "".join(T(24 + 42 * v, 88, 2 ** v, 15, INK, 800) for v in range(7)), "".join(P(f"M{24+42*v},70 q21,-34 42,0", B if v < 2 else O, 4) for v in range(5)), T(66, 30, "خطوتين", 15, B, 800), T(171, 30, "3 خطوات", 15, O, 800))
def crank():
    s = Q(196, 34, 60, 44, "#FFE08A", INK, 2.5, 6) + T(226, 66, "3", 30, INK, 800) + C(150, 56, 20, "#D9E8FF", B, 3) + L((150, 56), (168, 26), w=6) + C(168, 24, 7, R, INK, 2) + P("M132,26 A34,34 0 0 0 132,86", R, 3.5) + T(92, 64, "×5", 22, R, 800) + A(70, 56, 54, 56, INK, 4) + T(28, 66, "15", 28, G, 800)
    return S(300, 112, s, T(226, 100, "اكتبها مرة", 14), T(140, 108, "كل لفة جمعة", 14))
W7 = ["11111", "00001", "00010", "00100", "00100"]
def weave7():
    s = ""
    for r, row in enumerate(W7):
        y = 6 + 23 * r; s += Q(158, y, 130, 20, "#F2DDB4", INK, 1.8, 3) + "".join(C(175 + 24 * c, y + 10, 6, INK if v == "1" else "#F2DDB4", INK if v == "1" else "#D8BE8B", 1.6) for c, v in enumerate(row)) + A(150, y + 10, 136, y + 10, GY, 2.5)
        s += "".join(Q(14 + 23 * c, y - 1.5, 23, 23, INK if v == "1" else "#fff", GY, 1, 0) for c, v in enumerate(row))
    return S(300, 142, s, T(223, 138, "5 كروت", 15), T(71, 138, "القماش", 15))
def thread2():
    dk, wh = lambda x: Q(x, 6, 30, 80, INK, INK, 1, 2), lambda x: Q(x - 35, 34, 100, 24, "#fff", GY, 2.5, 3)
    return S(300, 118, wh(210), dk(210), dk(60), wh(60), T(225, 110, "اترفع: الغامق باين", 14, G), T(75, 110, "فضل مكانه: الأبيض باين", 14))
def pens(p=(0, 0, 0, 1, 0)):
    """a card with holes comes down on 5 standing pens"""
    s = Q(54, 96, 192, 24, "#FFE08A", INK, 2.5, 5) + T(150, 114, "إسفنجة", 13)
    for i, v in enumerate(p): x = 78 + 36 * i; s += Q(x - 5, 22 if v else 62, 10, 74 if v else 34, G if v else GY, INK, 1.8, 3)
    s += Q(54, 48, 192, 14, "#F2DDB4", INK, 2.5, 3) + "".join(Q(78 + 36 * i - 8, 48, 16, 14, "#fff", INK, 1.5, 2) + Q(78 + 36 * i - 5, 22, 10, 42, G, INK, 1.8, 3) for i, v in enumerate(p) if v)
    return S(300, 146, s, T(150, 140, "قدامه خرم؟ عدّى وفضل واقف", 14, G))
def ladder1():
    """every machine of the episode = one step; the floors above are faint"""
    lab = ("حجر", "10 بواحد", "مسطرة", "ترس", "صندوق", "كارت"); s = ""
    for i, t in enumerate(lab): x = 252 - 40 * i; y = 116 - 17 * i; s += Q(x, y, 40, 138 - y, "#D9E8FF" if i % 2 else "#DDF3E4", INK, 2, 2) + T(x + 20, y + 14, t, 10 if len(t) < 7 else 8.5, INK, 800)
    s += "".join(L((50 - 14 * i, 34 - 9 * i), (50 - 14 * i, 25 - 9 * i), (36 - 14 * i, 25 - 9 * i), c=GY, w=2.5, d="4 4") for i in range(3))
    return S(300, 142, s, T(82, 16, "ولسه", 13, GY))
def maths(names=0): return tower(["تفاضل وتكامل", "احتمالات", "حساب مثلثات", "جبر", "هندسة"] * names + ["؟"] * (5 - 5 * names) + ["جمع وطرح وضرب وقسمة"], 5, G)      # the floors above have no name before he says it


# ---------- 2026-12-24: Aly's edits, episodes 2, 3 and 6
def over(svg, *b): return svg.replace("</svg>", "".join(b) + "</svg>")
def rul(x, y, w=110, n=4, h=16): return Q(x, y, w, h, "#FFE9B8", O) + "".join(el(x + w * (i + .5) / n, y + h, 6.5) for i in range(n))
def rubbed():
    """the same rubbing, thousands of years apart"""
    s = f'<ellipse cx="250" cy="36" rx="27" ry="21" fill="#E9962B" stroke="{INK}" stroke-width="2.5"/><ellipse cx="243" cy="29" rx="9" ry="5" fill="#FFD48A"/>' + Q(104, 28, 92, 17, "#FFE9B8", O) + "".join(L((114 + 12 * i, 28), (114 + 12 * i, 36), w=1.6) for i in range(7)) + T(50, 52, "🚪", 38)
    return S(300, 100, s, T(250, 78, "كهرمان زمان", 14), T(150, 78, "مسطرتنا", 14), T(50, 78, "أوكرة الباب", 14), T(150, 97, "حاجة اتدعكت في حاجة", 14, O, 800))
def load():
    s = T(232, 44, "🚚", 46) + rul(20, 24, 120, 4) + "".join(Q(196 + 18 * i, 60, 14, 11, "#C99A5B", INK, 1.6, 2) for i in range(4))
    return S(300, 104, s, T(232, 96, "عليها حمولة", 15), T(80, 96, "عليها شحنة", 15, B, 800))
def ball(st="pull"):
    """foil ball on a thread: pull | touch | push | tap | swing"""
    bx, c = {"pull": (128, G), "touch": (158, INK), "push": (70, R), "tap": (120, INK), "swing": (120, G)}[st]
    s = L((60, 8), (180, 8), w=4) + L((120, 8), (bx, 74), c=GY, w=2.5) + C(bx, 84, 13, "#D5DAE3", INK, 2.5)
    if st != "tap": s += rul(172, 76, 112, 4)
    if st in ("touch", "push"): s += el(bx, 84, 7)
    if st == "pull": s += A(134, 56, 160, 56, G)
    if st == "push": s += A(112, 56, 82, 56, R)
    if st == "tap": s += T(150, 104, "👆", 30) + el(172, 72, 6) + A(182, 72, 206, 72, B, 3) + T(248, 78, "خرجت عليا", 14, B)
    if st == "swing": s += T(48, 102, "👉", 32) + P("M78,46 Q120,30 162,46", G, 3, o='stroke-dasharray="6 6"') + A(158, 43, 166, 50, G, 3) + A(82, 43, 74, 50, G, 3)
    return S(300, 138, s, T(150, 132, {"pull": "بتتشد", "touch": "لمست", "push": "بتهرب!", "tap": "صباعي: فضيت", "swing": "رايحة جاية لوحدها"}[st], 16, c if c != INK else INK))
def pair(x, y, n, r=6): return "".join(plus(x + 15 * i, y, r) if i % 2 == 0 else el(x + 15 * i, y, r) for i in range(n))
def stuck():
    """the two tapes: stuck together = nothing, pulled apart = each one is charged"""
    s = P("M232,12 V104", O, 20) + P("M232,12 V104", "#FFE9B8", 15) + "".join(plus(227, 26 + 22 * i, 5.5) + el(238, 26 + 22 * i, 5.5) for i in range(4))
    for x, f, sx in ((106, plus, 1), (44, el, -1)): s += P(f"M{x},12 Q{x},60 {x - sx * 9},104", O, 12) + P(f"M{x},12 Q{x},60 {x - sx * 9},104", "#FFE9B8", 8) + "".join(f(x - sx * 2.6 * i, 28 + 22 * i, 5.5) for i in range(4))
    return S(300, 130, s, T(232, 126, "لازقين: مفيش", 15), T(75, 126, "مفصولين: بيشدوا", 15, G))
def neutral():
    b = lambda x, c, seq: Q(x, 8, 136, 54, "#fff", c, 2.5) + "".join((plus if k == "+" else el)(x + 22 + 23 * i, 35, 9) for i, k in enumerate(seq))
    return S(300, 90, b(158, GY, "+-+-+"[:4] + ""), b(6, B, "+----"), T(226, 82, "متعادلة: قد بعض", 15), T(74, 82, "مشحونة: نوع زاد", 15, B, 800))
def scope2(): return over(scope(1, rul=1), plus(136, 30, 7), plus(136, 48, 7))
def polar():
    """a neutral bit of paper near the ruler: the near side gets the other kind"""
    s = rul(80, 8, 140, 5) + Q(112, 62, 76, 40, "#fff", INK, 2.5, 3) + "".join(plus(126 + 24 * i, 72, 6) for i in range(3)) + "".join(el(126 + 24 * i, 93, 6) for i in range(3)) + A(96, 78, 96, 44, G, 4) + A(204, 78, 204, 44, G, 4)
    return S(300, 126, s, T(150, 122, "القريب عكسها، فبيتشد أكتر", 15, G))
def balloon():
    """rubbed side sticks to the wall, the other side falls"""
    s = ""
    for x0, ok in ((160, 1), (10, 0)):
        s += Q(x0 + 112, 4, 14, 104, "#C9CFDA", INK, 2, 2); cx, cy = x0 + (83 if ok else 62), 42 if ok else 62
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="28" ry="33" fill="#F7B2B2" stroke="{R}" stroke-width="2.5"/>' + P(f"M{cx},{cy+33} q-5,10 2,18", INK, 2)
        s += "".join(el(cx + (22 if ok else -22), cy - 14 + 14 * i, 6) for i in range(3)) + ("" if ok else A(x0 + 100, 30, x0 + 100, 74, R))
    return S(300, 132, s, T(222, 128, "الجنب المدعوك: مسك", 14, G), T(74, 128, "الجنب التاني: وقع", 14, R))
def flows():
    """same push, but only the wire is a way out"""
    s = L((225, 14), (225, 100), c="#E9A15B", w=16) + "".join(el(x, y, 6.5) for x, y in ((225, 20), (225, 40), (225, 64), (225, 92))) + A(252, 26, 252, 88, G, 4)
    s += Q(20, 44, 124, 22, "#FFE9B8", O) + "".join(el(34 + 19 * i, 55, 6.5) for i in range(6))
    return S(300, 130, s, T(225, 124, "زقة + سكة: مشيت", 14, G), T(82, 124, "زقة بس: واقفة", 14, R))
def donor():
    """rubbing moves charge: one gains what the other loses"""
    f = lambda x, y, p, m: "".join(plus(x + 15 * i, y, 5.5) for i in range(p)) + "".join(el(x + 15 * i, y + 15, 5.5) for i in range(m))
    s = Q(160, 6, 132, 42, "#B9C8E8", INK, 2) + Q(160, 62, 132, 42, "#FFE9B8", O, 2) + f(178, 19, 4, 4) + f(178, 75, 4, 4)
    s += Q(8, 6, 132, 42, "#B9C8E8", INK, 2) + Q(8, 62, 132, 42, "#FFE9B8", O, 2) + f(26, 19, 4, 2) + f(26, 75, 4, 6) + A(128, 40, 128, 74, B, 4)
    return S(300, 126, s, T(226, 122, "قبل: قد بعض", 14), T(74, 122, "بعد: نقصت هنا، زادت هنا", 13, B))
def door(n):
    """the outer foil becomes positive through the hand, step n of 4 (same drawing as note 33)"""
    from edits_pics import panel
    a = {1: (1, "برا متعادل", "4 موجب و 4 سالب", 0, 4), 2: (2, "حطيت سالب جوه", "بيزق السالب اللي برا", 4, 4, 1), 3: (3, "لقى سكة: إيدي", "3 منهم خرجوا", 4, 1, 0, 3), 4: (4, "نعد اللي فضل", "الموجب بقى أكتر", 4, 1)}[n]
    return panel(*a).replace("<svg ", '<svg class="d" style="aspect-ratio:336/238;max-height:none" ')
def volta():
    """two different metals with something wet between them, three times"""
    s = ""
    for i, (a, m, b) in enumerate((("معدن", "🐸", "معدن تاني"), ("معدن", "قماشة مبلولة", "معدن تاني"), ("مسمار", "ليمونة", "نحاس"))):
        y = 6 + 38 * i; s += Q(206, y, 88, 30, "#C9CFDA", INK, 2, 4) + T(250, y + 21, a, 14) + Q(102, y, 100, 30, ("#DDF3E4", "#D9E8FF", "#FFF3A8")[i], INK, 2, 4) + T(152, y + (24 if i == 0 else 21), m, 22 if i == 0 else 14) + Q(6, y, 92, 30, "#F0B48A", INK, 2, 4) + T(52, y + 21, b, 14)
    return S(300, 122, s)
def chem(k=1):
    """lemon cell in 3 steps: zinc dissolves and leaves its negatives | they crowd and push | they go round to the copper"""
    s = f'<ellipse cx="150" cy="88" rx="130" ry="38" fill="#FFE45C" stroke="{INK}" stroke-width="2.5"/>' + L((210, 26), (210, 104), c="#8791A1", w=15) + L((90, 26), (90, 104), c="#E07B39", w=15)
    if k == 3: s += L((210, 26), (210, 12), (90, 12), (90, 26), c=R, w=4) + "".join(el(x, 12, 6.5) for x in (190, 160, 130)) + A(118, 12, 102, 12, B, 3) + el(90, 44, 6) + plus(50, 88, 6) + A(60, 88, 78, 88, R, 2.5) + plus(238, 82, 6) + plus(250, 100, 6) + el(210, 40, 6)
    else: s += "".join(el(210, y, 6.5) for y in ((42, 60) if k == 1 else (30, 46, 62, 78))) + plus(236, 78, 7) + plus(246, 98, 7) + A(221, 88, 232, 84, R, 2.5) + (A(210, 26, 210, 8, B, 3.5) if k == 2 else "")
    return S(300, 152, s, T(246, 40, "زنك", 14), T(52, 40, "نحاس", 14), T(150, 147, {1: "الزنك بيدوب، والسالب بيفضل", 2: "السالب اتزحم، وبيزق بعضه", 3: "لقى سكة: السلك"}[k], 16, G if k == 3 else INK))
def series3(v="1.5", n=3):
    s = "".join(Q(204 - 84 * i, 26, 76, 32, "#2F3A4D", INK, 2, 5) + Q(204 - 84 * i, 26, 20, 32, O, INK, 2, 5) + Q(198 - 84 * i, 35, 6, 14, O, INK, 1.5, 1) + T(252 - 84 * i, 48, v, 16, "#fff") for i in range(n))
    return S(300, 92, s, T(162, 84, " + ".join([v] * n) + f" = {float(v) * n:g} V", 17, G, 800))
def needles(rule=0):
    """the same coil and compass, three resistors. rule = 1: the sentence under it, only when he says it"""
    s = ""
    for x, d, t in ((245, 6, "10kΩ"), (150, 38, "1kΩ"), (55, 62, "470Ω")):
        a = math.radians(-90 + d); s += C(x, 46, 36, "#fff", INK, 3) + L((x, 12), (x, 20), w=2) + L((x - 28 * math.cos(a), 46 - 28 * math.sin(a)), (x, 46), c=GY, w=5) + L((x, 46), (x + 28 * math.cos(a), 46 + 28 * math.sin(a)), c=R, w=5) + C(x, 46, 4, INK, INK, 1) + T(x, 102, t, 15)
    return S(300, 126 if rule else 106, s, T(150, 122, "ماشي أكتر = بتلف أكتر", 15, G) if rule else "")


def inside():
    """the loop is closed through the juice too: charged bits swim inside, electrons go round outside"""
    s = f'<ellipse cx="150" cy="98" rx="130" ry="40" fill="#FFE45C" stroke="{INK}" stroke-width="2.5"/>' + L((210, 40), (210, 114), c="#8791A1", w=15) + L((90, 40), (90, 114), c="#E07B39", w=15) + L((210, 40), (210, 18), (90, 18), (90, 40), c=R, w=4) + "".join(el(x, 18, 6.5) for x in (192, 162, 132)) + A(120, 18, 102, 18, B, 3)
    s += plus(186, 84, 6.5) + plus(160, 104, 6.5) + plus(134, 86, 6.5) + A(150, 124, 126, 124, G, 3)
    return S(300, 160, s, T(248, 54, "زنك", 14), T(50, 54, "نحاس", 14), T(150, 46, "برا: السلك", 14, R), T(150, 156, "جوه: العصير بيكمّل اللفة", 16, G))
def atom():
    """a neutral atom: the heart is +, the small ones round it are -, the same number"""
    s = "".join(f'<circle cx="150" cy="56" r="{r}" fill="none" stroke="{GY}" stroke-width="1.8" stroke-dasharray="5 5"/>' for r in (30, 50)) + C(150, 56, 16, "#FBD5D5", R, 2.5) + "".join(plus(x, y, 5) for x, y in ((144, 50), (156, 50), (144, 62), (156, 62)))
    s += "".join(el(150 + r * math.cos(a), 56 + r * math.sin(a), 6) for r, a in ((30, .6), (30, 3.7), (50, 2.2), (50, 5.4)))
    return S(300, 130, s, T(246, 60, "القلب: +", 15, R), T(54, 60, "حواليه: −", 15, B), T(150, 126, "4 و 4: متعادلة", 15))


if __name__ == "__main__":
    import os
    ALL = dict(si=standin(), pb=peb(0, 7), pb2=peb(2, 3, "23"), sp2=span2(), ru0=rulers2(3, 5, False), ru=rulers2(3, 5), pl=plates(12, 3), pl4=plates(12, 4), pl8=plates(24, 3), ct=counter("0009"), ct2=counter("0010", (2, 3), "لوحدها"), cr=carry(), pn=punch(), en=engine(), fld=field(), cp=cup(), cps=cup(3, 1), crd=card("اللي عرفناه", ("⚖️", "نوعين"), ("🧲", "بتشد وبتزق من بعيد: مجال")), lm=lemon(), lms=lemon("same"), lma=lemon("air"), brd=board(), gn=gen(), gn0=gen("0", 0), flow=flow("🧲|بيشد", "+", "📎|مشبك", "=", "👍|تمام"), num=flow("200|", "+", "100|", "=", "44|"), chain=chain("إيدك", "الزرار", "اللمبة"), tower=tower(["Python", "Machine Code", "ALU", "Gates", "Transistor", "رمل"], [0], down=True), notebook=notebook(("الشاشة قرت خطي إزاي؟", 0), ("إيه اللي اتنقل للمسطرة؟", 1)), nums=nums("94", "43", "قبل", "بعد"), phone=phone("نازل؟", "آه"), tt=tt(["A", "B", "تنور؟"], [["0", "0", "0"], ["0", "1", "0"], ["1", "0", "0"], ["1", "1", "1"]], 4), code=code("c = a + b\nprint(c)", (0,), "42"),
        r1=ruler("still", "مفيش"), r2=ruler("rub"), r3=ruler("jump", "نط"), r4=ruler("spoon", "المعلقة: مفيش"), r5=ruler("wet", "هوا رطب: مفيش"), t1=tapes(), t2=tapes("diff"), s1=scope(0, 0, 0, 0), s2=scope(1, 0, 0, 0), s3=scope(0, 1, 0, 0, lab="نفسي حركهم"), s4=scope(0, 0, 1, 0), s5=scope(0, 0, 1, 1), s6=scope(1, 0, 1, 1, 1), s7=scope(0, 0, 1, 1, 1, string=1, lab="خيط: مفيش"),
        l1=loop("one", "سلك واحد"), l2=loop("ok", "لفة"), l3=loop("cut"), l4=loop("flip"), l5=loop("gap", item="قلم رصاص", on=.6), l6=loop("full"), d3=dim3(), vir=vir(), me=meter("5.0 mA"), a1=atoms("free", "نحاس"), a2=atoms("held", "بلاستيك"), two=two(), rm=rubmove(), b1=battin(), b0=battin(0), an=logic("AND", 1, 1), an0=logic("AND", 1, 0), o1=logic("OR", 0, 1), n0=logic("NOT", 0), n1=logic("NOT", 1), c0=compass(), c1=compass(1), na=nail(), na0=nail(0), re0=relay(0), re1=relay(1),
        ow=oneway(), mid=middle(), dope=dope(), td0=tdoor(0), td1=tdoor(1), tr=tran(1), tr0=tran(0), trf=tran(1, 1), nd=nand(1, 1), nd0=nand(1, 0), ga=gates("AND", "OR", "NOT", "NAND", "NOR", "XOR"), f1=fromnand("NOT"), f2=fromnand("AND"), f3=fromnand("XOR"), h13=hand(13), h31=hand(31), la=lamps("01000001", V8), tree=tree(), lv=levels10(), chip=chip(hi=(1, 2, 3)), col=col("0011", "0101", "1000", 1), ac=addchain(), dl=dial(), dl16=dial(16, 7, 3, 13),
        fb=fb(), fb2=fb("buzz"), wv=wave(), bus=bus(), bus2=bus(clash=2), sp=spag(), bld=bld([(0, "LDA 14"), (1, "ADD 15"), (2, "OUT")], 1), bl2=bld([(i, i * 3) for i in range(16)], hi=(5,), cols=2), ma=machine(("SW", "A"), A=28), mf=machine(("RAM", "A", "PC"), 1, A=28, PC=1), sp8=split8("00011110", "هات", "شقة 14"), cy=cycle(), vs=vs(["LOAD a", "LOAD b", "ADD", "STORE c"], ["LDA a", "ADD b", "STA c"], "Python", "ماكينتنا"), st=strip([(1, 100), (51, 100), (51, 74), (63, 74)]),
        px=px(), px2=px2(la="7", lb="7 برضه"), so=sound(), tu=turns(), tu2=turns(5), pk=packs(), pk2=packs("route"), pk3=packs("closed"), pk4=packs("lost"), pk5=packs("order"), ne=neuron([("صاحبي", 1, 2), ("الحر", 1, -1)], 1), nt=net(), ntb=net(back=1), h1=hill(), h2=hill("small"), h3=hill("big"), h4=hill("fog"), fi=fit(), fi2=fit(0, 0, "0"), fi3=fit(more=((3, 11),), q="99؟"), ba=bars([27.7, .33, .005], ["البداية", "خطوة", "خطوتين"]), cv=conv(), cv0=conv((2, 0)), fl=filt(), ca=cards("انا", "رايح", q=[("البيت", .667, "2"), ("الشغل", .333, "1")]), ro=room())
    F = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@400;500;700;800&display=block" rel="stylesheet">'
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "draw.html"), "w", encoding="utf8").write(f'<meta charset="utf-8">{F}<style>body{{margin:8px;display:grid;grid-template-columns:repeat(7,1fr);gap:8px;font:11px sans-serif}}div{{border:1px solid #ddd;padding:4px}}.d{{width:100%;font-family:"Baloo Bhaijaan 2","Segoe UI Emoji",sans-serif}}</style>' + "".join(f"<div>{k}{v}</div>" for k, v in ALL.items()))
    print(len(ALL), "drawings")
