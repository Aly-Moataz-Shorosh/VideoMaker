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
def abacus(*vals):
    """each column: one bead worth 5 above the bar, four beads worth 1 below; a bead counts when it touches the bar"""
    n = len(vals); q = max(len(str(v)) for v in vals); s = ""; w = 8 + 40 * q
    for i, v in enumerate(vals):
        x0 = 300 - (300 - n * w - (n - 1) * 34) / 2 - w - i * (w + 34); s += Q(x0, 4, w, 104, "#FFF7E3", INK, 3, 6) + Q(x0, 38, w, 6, INK, INK, 0, 0)
        for j, d in enumerate(map(int, str(v).zfill(q))):
            x = x0 + 24 + 40 * j; s += L((x, 6), (x, 106), c=GY, w=2.5); f, o = d // 5, d % 5; bead = lambda y, on: f'<ellipse cx="{x}" cy="{y}" rx="15" ry="6.2" fill="{O if on else "#E7D3AE"}" stroke="{INK}" stroke-width="1.8"/>'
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
def ladder1():
    """every machine of the episode = one step; the floors above are faint"""
    lab = ("حجر", "10 بواحد", "مسطرة", "ترس", "صندوق", "كارت"); s = ""
    for i, t in enumerate(lab): x = 252 - 40 * i; y = 116 - 17 * i; s += Q(x, y, 40, 138 - y, "#D9E8FF" if i % 2 else "#DDF3E4", INK, 2, 2) + T(x + 20, y + 14, t, 10 if len(t) < 7 else 8.5, INK, 800)
    s += "".join(L((50 - 14 * i, 34 - 9 * i), (50 - 14 * i, 25 - 9 * i), (36 - 14 * i, 25 - 9 * i), c=GY, w=2.5, d="4 4") for i in range(3))
    return S(300, 142, s, T(82, 16, "ولسه", 13, GY))

# ---------- 2026-12-26: Aly's edits 51-72, episode 1
def hand12():
    """the thumb counts the 3 bones of the 4 fingers: 12 on one hand"""
    s = P("M92,128 L92,92 L212,92 L212,128 Q212,150 190,150 L112,150 Q92,150 92,128 Z", INK, 3, SK) + f'<g transform="rotate(-30 92 120)">{Q(38, 104, 60, 24, SK, INK, 3, 12)}</g>'
    for i, h in enumerate((24, 28, 26, 20)):
        x = 93 + 30 * i
        for k in range(3): y = 92 - h * (k + 1); s += Q(x, y, 28, h, SK, INK, 2.2, 5 if k < 2 else 10) + T(x + 14, y + h / 2 + 5, 3 * i + 3 - k, 14, G if k == 0 else INK, 800)
    return S(300, 154, s, T(256, 60, "3، 6، 9، 12", 15, G), T(256, 84, "على إيد واحدة", 14))
def nine():
    """9 small stones and one more: the small box goes back to 0 and the big one gets 1"""
    box = lambda x, a, b: Q(x, 58, 34, 38, "#fff", O, 2.5, 4) + Q(x + 36, 58, 34, 38, "#fff", B, 2.5, 4) + T(x + 17, 86, a, 24, O, 800) + T(x + 53, 86, b, 24, B, 800)
    s = "".join(stone(192 + 19 * (i % 5), 18 + 19 * (i // 5), 8) for i in range(9)) + box(196, "", 9) + A(172, 77, 132, 77, INK, 4) + T(152, 64, "+1", 17, R, 800) + stone(51, 28, 15, 1) + box(34, 1, 0)
    return S(300, 122, s, T(249, 114, "صغيرين", 13, B), T(210, 114, "كبار", 13, O), T(87, 114, "صغيرين", 13, B), T(46, 114, "كبار", 13, O))
def ops():
    s = "".join(stone(232 + 20 * (i % 3), 24 + 17 * (i // 3), 9) for i in range(9)) + A(212, 42, 180, 42, INK, 4)
    return S(300, 84, s, "".join(Q(134 - 42 * i, 24, 36, 36, "#E3ECFC", B, 2.5, 8) + T(152 - 42 * i, 50, t, 25, B, 800) for i, t in enumerate("+−×÷")))
def herd(a, b, minus=False):
    """a stones, then b more (or b thrown away)"""
    n = a if minus else a + b; w = 25; s = ""; x0 = 150 + (w * (n - 1) + (0 if minus else 16)) / 2
    for i in range(n):
        x = x0 - w * i - (0 if minus or i < a else 16); out = minus and i >= a - b
        s += stone(x, 26, 10) + (L((x - 9, 14), (x + 9, 38), c=R, w=3.5) if out else "")
    return S(300, 76, s, T(150, 68, f"{a} {'−' if minus else '+'} {b} = {a - b if minus else a + b}", 21, G, 800))
def manyplates():
    s = "".join(C(284 - 27 * c, 14 + 25 * r, 11, "#fff", GY, 2) + "".join(f'<ellipse cx="{284 - 27 * c + q:g}" cy="{14 + 25 * r + u:g}" rx="2.8" ry="1.9" fill="#7A3E1D"/>' for q, u in ((-4, 2), (4, 2), (0, -4))) for r in range(3) for c in range(11))
    return S(300, 104, s, T(150, 97, "250 طبق: 3، 6، 9...", 17, R, 800))
def sharejoke(ns=(1, 1, 10)):
    s = ""
    for i, m in enumerate(ns):
        x = 250 - 100 * i; s += C(x, 40, 34, "#fff", R if m > 1 else GY, 3)
        for j in range(m): a = 2 * math.pi * j / m; q = 0 if m == 1 else 22; s += f'<ellipse cx="{x + q * math.cos(a):.1f}" cy="{40 + q * math.sin(a):.1f}" rx="6" ry="4" fill="#7A3E1D" stroke="{INK}" stroke-width="1.2"/>'
        s += T(x, 94, m, 18, R if m > 1 else INK, 800)
    return S(300, 100, s)
def years150():
    """today back to 1875 = two lives of 75, one after the other"""
    s = L((286, 46), (14, 46), w=4) + "".join(L((x, 38), (x, 54), w=4) for x in (286, 154, 22)) + "".join(P(f"M{x-6},34 Q{x-66},4 {x-126},34", c, 4) + T(x - 66, 14, "75 سنة", 15, c, 800) for x, c in ((286, B), (154, O)))
    return S(300, 82, s, T(270, 74, "النهارده", 14), T(154, 74, "جد، وقبله جد", 13), T(30, 74, "1875", 16, R, 800))
def natmech():
    """the same step of 9 to 10: by hand with stones, and by the wheels"""
    cnt = lambda x, v: "".join(Q(x + 22 * i, 56, 21, 28, "#fff", INK, 2, 3) + T(x + 10.5 + 22 * i, 77, d, 19, INK, 800) for i, d in enumerate(v))
    s = Q(154, 4, 142, 112, "#F1FAF4", G, 2.5, 10) + Q(4, 4, 142, 112, "#EEF4FF", B, 2.5, 10) + T(225, 26, "طبيعي", 16, G, 800) + T(75, 26, "ميكانيكي", 16, B, 800)
    s += "".join(stone(246 + 14 * (i % 3), 50 + 13 * (i // 3), 5.6) for i in range(9)) + A(232, 63, 212, 63, INK, 3) + stone(186, 63, 14, 1) + T(260, 106, "9", 16) + T(186, 106, "10", 16) + cnt(94, "09") + A(88, 70, 66, 70, INK, 3) + cnt(16, "10") + gear(77, 102, 6, 8)
    return S(300, 120, s)
SEV3 = (["11111", "00001", "00010", "00100", "00100"], ["11111", "00001", "01110", "00100", "00100"], ["11110", "00010", "00010", "00100", "01000"])
def grid5(m, x, y, k, on=INK, off="#fff"): return "".join(Q(x + k * c, y + k * r, k, k, on if v == "1" else off, GY, 1, 0) for r, row in enumerate(m) for c, v in enumerate(row))
def sevens3(): return S(300, 112, "".join(grid5(m, 212 - 100 * i, 6, 15) + T(249 - 100 * i, 104, t, 14, O, 800) for i, (m, t) in enumerate(zip(SEV3, ("واحد", "والتاني", "والتالت")))))
def stencil(done=0):
    """a card with holes over the squares; done = the card is lifted"""
    x, y, k = (196, 18, 17); s = Q(x - 14, y - 13, 113, 111, "#F2DDB4", INK, 2.5, 5) + grid5(W7, x, y, k, "#fff", "#F2DDB4") + "".join(Q(x + k * c, y + k * r, k, k, "#fff", INK, 2, 1) for r, row in enumerate(W7) for c, v in enumerate(row) if v == "1")
    s += A(172, 60, 142, 60, INK, 4) + (grid5(W7, 30, 18, 17) if done else grid5(["00000"] * 5, 30, 18, 17) + T(72, 70, "؟", 34, R))
    return S(300, 138, s, T(238, 132, "لوّن مكان الخروم", 14), T(72, 132, "نشيل الورقة", 14))
def inkpress():
    """imagined: ink drops through the holes, one person turns the handle; only the card changes"""
    s = Q(150, 8, 118, 28, "#D9E8FF", B, 2.5, 6) + T(209, 28, "حبر", 15, B, 800) + "".join(L((168 + 21 * i, 40), (168 + 21 * i, 50), c=B, w=3.5) for i in range(5)) + Q(150, 54, 118, 12, "#F2DDB4", INK, 2.2, 2) + "".join(Q(162 + 21 * i, 54, 12, 12, "#fff", INK, 1.6, 1) for i in (0, 2, 4))
    s += Q(150, 82, 118, 9, "#fff", INK, 2, 1) + "".join(Q(162 + 21 * i, 82, 12, 9, INK, INK, 1, 0) for i in (0, 2, 4)) + gear(118, 58, 20, 10, "#FFE9B8", O) + L((118, 58), (90, 34), w=5) + C(88, 32, 7, R, INK, 2)
    return S(300, 122, s, grid5(W7, 14, 52, 8.5) + T(36, 114, "7", 15), T(209, 114, "غيّر الورقة بس", 14, G), T(112, 114, "لفة دراع", 14, R))
def fourcards():
    """the real cards of Babbage's book: four places, the different one says which operation"""
    s = ""
    for i, (t, o) in enumerate((("+", 3), ("−", 2), ("×", 1), ("÷", 0))):
        x = 6 + 74 * i; s += T(x + 33, 26, t, 26, B, 800) + Q(x, 36, 66, 24, "#F2DDB4", INK, 2.2, 2) + "".join(C(x + 10 + 15.3 * k, 48, 5.4, "#fff" if k == o else INK, INK, 2) for k in range(4))
    return S(300, 86, s, T(150, 80, "المكان المختلف هو اللي بيقول: اعمل إيه", 13.5))
def strip50():
    d = "31415926535897932384626433832795028841971693993751"; s = "".join(Q(4, 6 + 27 * r, 292, 21, "#FFF7E3", INK, 1.8, 2) + "".join(T(12 + 11.5 * i, 22 + 27 * r, ch, 12.5, INK, 800) for i, ch in enumerate(d[25 * r:25 * r + 25])) for r in range(2))
    return S(300, 82, s, T(150, 78, "رقم واحد، 50 خانة", 15, R, 800))
def gapstep():
    """the ladder with one step missing"""
    s = ""
    for i in range(6): x = 232 - 38 * i; y = 92 - 15 * i; s += Q(x, y, 38, 112 - y, "#fff" if i == 3 else "#DDF3E4", R if i == 3 else INK, 2.5, 2).replace("/>", ' stroke-dasharray="6 5"/>' if i == 3 else "/>")
    return S(300, 118, s, A(118, 12, 134, 38, R, 3.5), T(172, 14, "ناقصة سلمة", 15, R, 800))
def ladders3():
    s = ""
    for i, (t, c) in enumerate((("الكهربا", O), ("البرمجة", B), ("الرياضة", G))):
        x0 = 204 - 100 * i; s += "".join(Q(x0 + 74 - 15 * k, 78 - 12 * k, 15, 90 - 78 + 12 * k, c if k < 2 else LT, GY if k > 1 else INK, 1.6, 1) for k in range(6)) + T(x0 + 48, 108, t, 14, c, 800)
    return S(300, 114, s)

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
    return S(300, 132, s, T(222, 128, "الجنب المدعوك: مسك", 14, G), T(74, 128, "الجنب التاني: أضعف بكتير", 13, R))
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

# ---------- 2026-12-29: notes 73-126
def sq(n=3, line=None, walk=None, q="", low=0):
    """squares paper with buttons at 1→3, 2→5, 3→7. walk=(x, y): right, then up. line=(w, b): a ruler. low=1: a second ruler asleep on the ground"""
    X = lambda x: 40 + 56 * x; Yy = lambda y: 150 - 14 * y; s = "".join(L((X(i), Yy(0)), (X(i), Yy(10)), c="#DDE3EC", w=1.4) for i in range(5)) + "".join(L((X(0), Yy(j)), (X(4), Yy(j)), c="#DDE3EC", w=1.4) for j in range(11))
    s += L((X(0), Yy(10)), (X(0), Yy(0)), (X(4), Yy(0)), c=GY, w=2.5) + "".join(T(X(i), 168, i, 15) for i in range(5)) + "".join(T(26, Yy(j) + 5, j, 13) for j in (1, 3, 5, 7, 9))
    if low: s += L((X(0), Yy(0) - 5), (X(4), Yy(0) - 5), c=O, w=9) + L((X(0), Yy(0) - 5), (X(4), Yy(0) - 5), c="#FFE9B8", w=5)
    if line: w, b = line; s += L((X(0), Yy(b)), (X(4.25), Yy(w * 4.25 + b)), c=O, w=11) + L((X(0), Yy(b)), (X(4.25), Yy(w * 4.25 + b)), c="#FFE9B8", w=7)
    s += "".join(C(X(x), Yy(y), 8, R, "#fff", 2) + C(X(x) - 2, Yy(y), 1.4, "#fff", "#fff", 0) + C(X(x) + 2, Yy(y), 1.4, "#fff", "#fff", 0) for x, y in ((1, 3), (2, 5), (3, 7))[:n])
    if walk: x, y = walk; s += A(X(0), Yy(0), X(x), Yy(0), B, 4) + A(X(x), Yy(0), X(x), Yy(y) + 10, G, 4)
    if q: s += L((X(4), Yy(0)), (X(4), Yy(9)), c=G, w=2, d="5 5") + C(X(4), Yy(9), 13, "#fff", G, 3) + T(X(4), Yy(9) + 6, q, 17, G, 800)
    return S(300, 174, s)
def debts():
    """five slips «you owe 5», taken away: you are better off by 25"""
    s = "".join(Q(242 - 58 * i, 10, 50, 40, "#FFF3D6", INK, 2, 3) + T(267 - 58 * i, 36, "عليك 5", 13) + L((246 - 58 * i, 46), (288 - 58 * i, 14), c=R, w=3) for i in range(5))
    return S(300, 86, s, T(150, 78, "5 ديون اتشالوا: بقيت أحسن بـ 25", 16, G, 800))
def sixes(): return S(300, 74, T(150, 36, "27.666666666666...", 27, INK, 800), L((108, 48), (108, 6), c=R, w=3, d="6 4"), T(150, 68, "حوالي 27.67", 17, G, 800))
def loaves():
    """two loaves cut in quarters: 8 pieces"""
    s = ""
    for k, x in enumerate((216, 84)):
        s += C(x, 50, 44, "#F2DDB4", "#B9812F", 3) + L((x, 6), (x, 94), c="#B9812F", w=3) + L((x - 44, 50), (x + 44, 50), c="#B9812F", w=3)
        s += "".join(T(x + dx * 19, 50 + dy * 19 + 7, 4 * k + i + 1, 20, INK, 800) for i, (dx, dy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1))))
    return S(300, 122, s, T(150, 116, "رغيفين، بالربع: يكفوا 8", 16, G, 800))
def gears3(ans=1):
    """30, 15 and 5 teeth: one turn on the right = 2 turns = 6 turns"""
    s = gear(244, 52, 42, 30, "#FFE9B8", O) + gear(144, 52, 21, 15, "#D9E8FF", B, .13) + gear(54, 52, 9, 5, "#DDF3E4", G, .2)
    for x, t, c in ((244, "لفة واحدة", O), (144, "لفتين", B), (54, "6 لفات" if ans else "؟", G)): s += T(x, 122, t, 16 if t != "؟" else 20, c, 800)
    s += A(192, 58, 175, 58, INK, 3) + A(112, 58, 74, 58, INK, 3) + T(183, 40, "×2", 16, INK, 800) + T(93, 40, "×3", 16, INK, 800)
    return S(300, 128, s)
def rim():
    """a ruler on the edge of a plate: a gap from far, no gap when you go close"""
    s = C(222, 104, 62, "#fff", GY, 4) + C(222, 104, 50, "#F4F6FA", LT, 2) + Q(152, 28, 140, 12, "#FFE9B8", O, 2, 2) + C(222, 42, 13, "none", R, 3)
    s += f'<clipPath id="rimc"><circle cx="78" cy="62" r="52"/></clipPath><g clip-path="url(#rimc)">' + Q(20, 4, 120, 56, "#FFE9B8", O, 3, 0) + P("M20,63 Q78,60 136,63 L136,120 L20,120 Z", GY, 4, "#fff") + "</g>" + C(78, 62, 52, "none", R, 3.5)
    return f'<svg class="d" viewBox="0 0 300 152" style="aspect-ratio:300/152;overflow:hidden" xmlns="http://www.w3.org/2000/svg">' + s + Q(150, 118, 150, 40, "#fff", "#fff", 0, 0) + T(222, 142, "من بعيد: فيه فراغ", 15) + T(78, 142, "من قريب: لازقة", 15, G) + "</svg>"
def who2():
    """who is the other one? both tapes pulled off the table (same colour) | one tape pulled off the other (two colours)"""
    s = Q(160, 92, 136, 12, "#C99A5B", INK, 2, 2) + L((150, 6), (150, 128), c=LT, w=2)
    for x in (200, 256): s += P(f"M{x},84 Q{x - 3},56 {x},22", O, 13) + P(f"M{x},84 Q{x - 3},56 {x},22", "#FFE9B8", 9) + "".join(C(x - 1.5, y, 5.5, B, "#fff", 1.2) for y in (36, 54, 72)) + A(x + 17, 74, x + 17, 34, INK, 3)
    for x, c, q in ((96, B, 1), (54, R, -1)): s += P(f"M{x - q * 8},96 Q{x},60 {x},22", O, 13) + P(f"M{x - q * 8},96 Q{x},60 {x},22", "#FFE9B8", 9) + "".join(C(x - q * k, y, 5.5, c, "#fff", 1.2) for k, y in ((0, 36), (1, 54), (3, 72)))
    s += A(112, 58, 136, 58, INK, 3) + A(38, 58, 14, 58, INK, 3)
    return S(300, 130, s, T(228, 124, "التاني: الترابيزة", 15), T(75, 124, "التاني: أخوه", 15))
def tape3():
    """a tape from the table is the judge: it pushes one of the pair and pulls the other"""
    s = L((40, 10), (260, 10), w=4)
    for x, e, c in ((236, 256, B), (150, 150, B), (64, 84, R)): s += P(f"M{x},12 Q{x},52 {e},98", O, 13) + P(f"M{x},12 Q{x},52 {e},98", "#FFE9B8", 9) + "".join(C(x + (e - x) * k, y, 6, c, "#fff", 1.2) for k, y in ((.08, 34), (.3, 56), (.62, 78)))
    s += A(200, 56, 220, 56, R, 4) + A(100, 56, 122, 56, G, 4)
    return S(300, 126, s, T(150, 120, "من الترابيزة", 14), T(244, 120, "زقّه", 16, R, 800), T(74, 120, "شدّه", 16, G, 800))
def nos(svg):
    """the same drawing before we know WHO moves: no + and no −, only yellow bits (charge) and grey bits (metal)"""
    svg = re.sub(r'<circle cx="([^"]+)" cy="([^"]+)" r="([^"]+)" fill="#2468D8" stroke="#fff" stroke-width="1.2"/><polyline [^>]*?stroke="#fff"[^>]*?/>', lambda m: C(float(m[1]), float(m[2]), float(m[3]), Y, INK, 1.6), svg)
    svg = re.sub(r'<circle cx="([^"]+)" cy="([^"]+)" r="([^"]+)" fill="#E23B3B" stroke="#fff" stroke-width="1.2"/>(?:<polyline [^>]*?stroke="#fff"[^>]*?/>){2}', lambda m: C(float(m[1]), float(m[2]), float(m[3]) * .8, "#8791A1", INK, 1.4), svg)
    return svg.replace("والسالب بيفضل", "والشحنة بتفضل").replace("السالب اتزحم، وبيزق بعضه", "الشحنة اتزحمت، وبتزق بعضها").replace("لقى سكة", "لقت سكة")
def rul10(v=1.5, n=2, strips=(), lab="", ask=0):
    """a ruler with 10 small steps between every two numbers, and a finger on v. strips = papers laid one after the other"""
    k = 268 / n; X = lambda a: 16 + k * a; s = Q(8, 40, 284, 46, "#FFE9B8", O, 2.5, 4)
    for i in range(10 * n + 1): s += L((X(i / 10), 40), (X(i / 10), 58 if i % 10 == 0 else 53 if i % 5 == 0 else 48), w=2.4 if i % 10 == 0 else 1.4)
    s += "".join(T(X(i), 78, i, 17, INK, 800, "middle" if 0 < i < n else "start" if i == 0 else "end") for i in range(n + 1)); a = 0
    for i, p in enumerate(strips): s += Q(X(a) + 1, 14, k * p - 2, 22, ("#BFEBCF", "#D9E8FF", "#FBD0D0")[i % 3], INK, 2, 2) + T(X(a + p / 2), 31, p, 15); a += p
    if not strips: s += A(X(v), 8, X(v), 36, R, 4) + T(X(v) + (30 if v < n * .75 else -30), 24, v, 22, R, 800)
    else: s += A(X(a), 112, X(a), 90, R, 4) + T(X(a) - 30, 110, "؟" if ask else f"{a:g}", 21, R, 800)
    return S(300, (116 if strips else 90) + (22 if lab else 0), s, T(150, 108, lab, 16) if lab and not strips else "")
def coins():
    """six coins touching: hit the first, only the last one leaves"""
    s = "".join(C(214 - 30 * i, 44, 15, "#FFE08A", O, 2.5) + T(214 - 30 * i, 49, "1", 14, O, 800) for i in range(5)) + C(34, 44, 15, "#FFE08A", O, 2.5) + T(34, 49, "1", 14, O, 800)
    s += T(268, 54, "👈", 30) + A(76, 44, 54, 44, G, 4) + L((20, 62), (285, 62), c=GY, w=3)
    return S(300, 92, s, T(254, 86, "خبطت الأول", 14), T(48, 86, "طلع الأخير", 14, G))
def probes():
    """both leads on one side = 0, one on each side = 1.5"""
    s = ""
    for x, v, t, c in ((228, "1.5", "ناحية وناحية", G), (76, "0", "الاتنين على ناحية", R)):
        s += batt(x, 84, 58, 34) + Q(x - 30, 4, 60, 30, "#DCEBD8", INK, 2.5, 5) + T(x, 26, v, 19, INK, 800)
        s += L((x + 20, 34), (x + 36, 44), (x + 36, 50), (x + 5, 50), c=R, w=3) + (L((x - 20, 34), (x - 40, 50), (x - 40, 122), (x, 122), (x, 114), c=INK, w=3) if v != "0" else L((x - 20, 34), (x - 36, 44), (x - 36, 50), (x - 5, 50), c=INK, w=3))
        s += T(x, 144, t, 14, c)
    return S(300, 148, s)
def same2():
    """the current before the lamp and after it: the same number"""
    s = L((60, 96), (60, 40), (110, 40), c=R) + L((190, 40), (240, 40), (240, 96), c=R) + L((60, 96), (110, 96), c=R) + L((190, 96), (240, 96), c=R)
    s += Q(110, 24, 80, 32, "#DCEBD8", INK, 2.5, 5) + Q(110, 80, 80, 32, "#DCEBD8", INK, 2.5, 5) + T(150, 46, "نفس الرقم", 15) + T(150, 102, "نفس الرقم", 15) + bulb(240, 68, 1) + batt(60, 68, 50, 32)
    return S(300, 122, s, T(150, 16, "قبل اللمبة", 14, B), T(150, 74, "بعد اللمبة", 14, B))
def boxes4(ans=0):
    """four closed boxes, only their weights are known"""
    s = ""
    for i, w in enumerate((10, 15, 25, 30)):
        x = 228 - 74 * i; s += Q(x, 12, 62, 40, "#E0B880", INK, 2.5, 4) + L((x, 24), (x + 62, 24), c="#B9812F", w=2) + T(x + 31, 45, "؟" if not ans else f"{w // 5} × 5", 19 if not ans else 15, INK, 800) + T(x + 31, 78, w, 21, B, 800)
    return S(300, 88 + (22 if ans else 0), s, T(150, 104, "البلية الواحدة: 5", 17, G, 800) if ans else "")
def tube(mode="light"):
    """light = torch and magnet: the light goes straight | beam = the ray in the tube bends with a magnet | plus = it bends to the + and away from the −"""
    if mode == "light": return S(300, 112, T(268, 58, "🔦", 34), L((236, 47), (52, 47), c=Y, w=9), Q(34, 14, 14, 66, "#C9CFDA", INK, 2, 2), T(146, 30, "🧲", 30), T(150, 104, "النور: ولا اتهز", 16, R))
    s = P("M36,20 H250 A30,30 0 0 1 250,80 H36 A30,30 0 0 1 36,20 Z", INK, 3, "#F1F7FF")
    s += P("M278,50 H160 Q90,50 34,36" if mode == "plus" else "M278,50 H160 Q90,50 34,70", G, 6)
    if mode == "plus": s += Q(90, 2, 92, 13, "#FBD5D5", R, 2.5, 3) + T(136, 14, "+", 18, R, 800) + Q(90, 85, 92, 13, "#D9E8FF", B, 2.5, 3) + T(136, 98, "−", 18, B, 800)
    else: s += T(120, 44, "🧲", 30)
    return S(300, 126, s, T(150, 120, "مال على الـ +، وبعد عن الـ −" if mode == "plus" else "الشعاع: مال!", 16, G))
def glitter():
    """the cup stops, the water goes on: what is loose keeps moving"""
    s = Q(98, 12, 104, 84, "#EAF2FF", INK, 3, 10) + "".join(f'<circle cx="{150 + r * math.cos(a):.1f}" cy="{54 + r * .7 * math.sin(a):.1f}" r="3.4" fill="{c}"/>' for r, a, c in ((36, .3, O), (36, 1.6, R), (36, 2.9, B), (36, 4.2, G), (36, 5.4, V), (20, .9, R), (20, 2.6, O), (20, 4.6, B)))
    s += P("M112,40 Q150,4 188,40", G, 3.5) + A(184, 34, 190, 44, G, 3.5) + T(58, 60, "✋", 34)
    return S(300, 124, s, T(150, 118, "الكوباية وقفت، والميّه مكمّلة", 16, G))
def coilstop():
    """a spinning coil stops at once and the meter jumps, with no battery"""
    s = "".join(f'<ellipse cx="208" cy="48" rx="{52 - 5 * i}" ry="{38 - 4 * i}" fill="none" stroke="#E07B39" stroke-width="3.5"/>' for i in range(4)) + "".join(el(208 + 45 * math.cos(a), 48 + 32 * math.sin(a), 5.5) for a in (.4, 1.7, 3.1, 4.5)) + T(208, 60, "✋", 30)
    s += L((160, 62), (112, 62), c=INK) + L((170, 76), (112, 76), c=INK) + Q(14, 18, 98, 70, Y, INK, 3, 10) + P("M28,72 A36,36 0 0 1 98,72", INK, 2.5, "#fff") + L((63, 72), (86, 46), c=R, w=4) + C(63, 72, 4, INK, INK, 1)
    return S(300, 120, s, T(208, 114, "لفة سلك وقفت فجأة", 14), T(63, 114, "طلّع رقم!", 15, R, 800))
def sure(p=.92, lab="متأكدين أوي"):
    """how sure are we: the gauge of episode 1"""
    X = lambda a, r: (150 + r * math.cos(math.pi * (1 - a)), 92 - r * math.sin(math.pi * (1 - a))); s = ""
    for a, b, c in ((0, .33, "#FBD0D0"), (.33, .66, "#FFE9B8"), (.66, 1, "#BFEBCF")): s += f'<path d="M{X(a, 78)[0]:.1f},{X(a, 78)[1]:.1f} A78,78 0 0 1 {X(b, 78)[0]:.1f},{X(b, 78)[1]:.1f} L{X(b, 48)[0]:.1f},{X(b, 48)[1]:.1f} A48,48 0 0 0 {X(a, 48)[0]:.1f},{X(a, 48)[1]:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    s += L((150, 92), X(p, 62), c=R, w=5) + C(150, 92, 7, INK, INK, 1) + T(36, 108, "تخمين", 14, R) + T(264, 108, "متأكدين", 14, G)
    return S(300, 126, s, T(150, 120, lab, 16, G if p > .6 else O, 800))
def shake():
    """electrons are held up by the atoms and leave them some of their energy: the atoms tremble"""
    s = ""
    for i in range(5):
        x = 36 + 57 * i; s += "".join(P(f"M{x + q * 17},{22} q{q * 6},10 0,20 q{-q * 6},10 0,20", R, 2.5) for q in (-1, 1)) + C(x, 42, 12, "#F28B50", R, 2.5)
        if i < 4: s += el(x + 28, 42 + (13 if i % 2 else -13), 6.5)
    return S(300, 98, s, T(150, 92, "الـ Atoms بترتعش: سخونة", 16, R))
def pencil():
    """the same lead: wires near = bright, wires far = dim"""
    s = ""
    for y, a, b, on in ((36, 196, 236, 1), (100, 74, 236, .28)): s += Q(60, y - 5, 190, 10, "#4A5262", INK, 1.5, 3) + P(f"M{a},{y - 5} V{y - 26} H26 V{y - 8}", R, 3) + P(f"M{b},{y - 5} V{y - 26} H280 V{y + 4}", R, 3) + bulb(26, y, on, 12)
    return S(300, 122, s, T(216, 62, "قريبين", 14, G), T(156, 122, "بعاد: السكة أطول، بتزنق أكتر", 14, R))
def house(kind="row"):
    """two lamps, one taken out: one behind the other = both off, side by side = the other stays on"""
    if kind == "row": s = L((40, 44), (40, 16), (96, 16)) + L((124, 16), (176, 16)) + L((204, 16), (262, 16), (262, 100), (40, 100), (40, 80)) + bulb(110, 24, 0, 14) + Q(174, 8, 32, 32, "#fff", R, 2.5, 6) + T(190, 32, "✋", 18)
    else: s = L((40, 44), (40, 16), (262, 16), (262, 34), c=R) + L((262, 66), (262, 100), (40, 100), (40, 80), c=R) + L((160, 16), (160, 40)) + L((160, 72), (160, 100)) + bulb(262, 50, 1, 14) + Q(144, 40, 32, 32, "#fff", R, 2.5, 6) + T(160, 64, "✋", 18)
    return S(300, 128, s, batt(40, 62, 40, 30), T(150, 124, "ورا بعض: الاتنين طفوا" if kind == "row" else "جنب بعض: التانية ولا هنا", 16, R if kind == "row" else G))
def mags(k="flip"):
    """flip = pull, then push | cut = every half has two ends again"""
    m = lambda x, y, w, r: Q(x, y, w / 2, 24, "#E23B3B" if r else "#2468D8", INK, 2, 2) + Q(x + w / 2, y, w / 2, 24, "#2468D8" if r else "#E23B3B", INK, 2, 2)
    if k == "flip": return S(300, 104, m(160, 8, 56, 1), m(236, 8, 56, 1), T(226, 26, "", 10), T(226, 56, "شدوا بعض", 15, G), m(8, 8, 56, 1), m(84, 8, 56, 0), A(66, 72, 40, 72, R, 3.5), A(82, 72, 108, 72, R, 3.5), T(74, 56, "قلبت واحد: زقوا", 15, R), T(150, 26, "", 10))
    return S(300, 104, m(166, 20, 128, 1), A(158, 32, 132, 32, INK, 4), m(70, 20, 56, 1), m(4, 20, 56, 1), T(230, 70, "ناحيتين", 15), T(65, 70, "كل نص: ناحيتين تاني", 15, R), T(150, 98, "مفيش ناحية لوحدها", 15, INK, 800))
def needle():
    """a rubbed needle on a cork turns by itself"""
    s = f'<ellipse cx="150" cy="60" rx="92" ry="42" fill="#D9EEFF" stroke="{INK}" stroke-width="3"/><ellipse cx="150" cy="60" rx="22" ry="14" fill="#C99A5B" stroke="{INK}" stroke-width="2"/>' + L((150, 94), (150, 30), c="#8791A1", w=5) + P("M146,40 L150,24 L154,40 Z", R, 2, R) + P("M196,44 Q206,60 192,78", G, 3) + A(195, 74, 188, 82, G, 3)
    return S(300, 128, s, T(150, 13, "شمال", 15, R), T(150, 124, "لفّت لوحدها، وبترجع كل مرة", 16, G))
def wavepen():
    """a pen going up and down in its place, somebody pulls the paper: the wave draws itself"""
    s = Q(14, 14, 226, 84, "#fff", GY, 2, 2) + "".join(L((14, y), (240, y), c="#E8ECF2", w=1.2) for y in (35, 56, 77)) + L(*[(20 + x, 56 - 30 * math.sin((214 - x) / 17)) for x in range(0, 215, 3)], c=B, w=4)
    s += T(248, 52, "✏️", 28) + A(276, 56, 276, 22, G, 3.5) + A(276, 56, 276, 90, G, 3.5) + A(120, 112, 60, 112, O, 4)
    return S(300, 136, s, T(186, 117, "اللوح بيتسحب", 14, O), T(272, 112, "بيترجّ", 14, G))
def acdc():
    s = L(*[(166 + x, 40 - 24 * math.sin(x / 9)) for x in range(0, 125, 3)], c=B, w=4) + L((166, 40), (291, 40), c=GY, w=1.5, d="4 4") + L((14, 22), (134, 22), c=G, w=4) + L((14, 40), (134, 40), c=GY, w=1.5, d="4 4")
    return S(300, 118, s, T(228, 88, "AC", 21, B, 800), T(228, 110, "الحيطة: رايحة جاية", 14), T(74, 88, "DC", 21, G, 800), T(74, 110, "البطارية: اتجاه واحد", 14))
def trafo():
    """two coils that do not touch: many turns 220, few turns 5"""
    s = "".join(f'<ellipse cx="200" cy="{16 + 9 * i}" rx="30" ry="6" fill="none" stroke="#E07B39" stroke-width="3"/>' for i in range(8)) + "".join(f'<ellipse cx="92" cy="{34 + 12 * i}" rx="30" ry="6" fill="none" stroke="#E07B39" stroke-width="3"/>' for i in range(3))
    s += "".join(P(f"M{x},{y} q-7,8 0,16 q7,8 0,16", B, 2.5) for x, y in ((156, 30), (140, 30)))
    return S(300, 126, s, T(264, 54, "220", 24, R, 800), T(32, 54, "5", 26, G, 800), T(202, 104, "لفات كتير", 14), T(92, 104, "لفات أقل", 14), T(148, 122, "ومش لامسين بعض", 14, B))
def watt52():
    """5 rows of 2 dates = 10 Watt"""
    s = "".join(f'<ellipse cx="{x}" cy="{15 + 16 * i}" rx="13" ry="6" fill="#7A3E1D" stroke="{INK}" stroke-width="1.2"/>' for i in range(5) for x in (186, 220))
    return S(300, 118, s, Q(162, 3, 82, 89, "none", O, 2.5, 6), T(272, 52, "5 V", 17, B), T(203, 112, "2 A", 17, B), T(82, 58, "10 Watt", 25, G, 800))
def drift():
    """charges in the wall wire stay in their place and shake"""
    s = Q(10, 24, 280, 34, "#F2C9A5", "#E07B39", 2.5, 16) + "".join(el(42 + 54 * i, 41, 8) + A(42 + 54 * i - 11, 14, 42 + 54 * i - 24, 14, B, 2.4) + A(42 + 54 * i + 11, 14, 42 + 54 * i + 24, 14, B, 2.4) for i in range(5))
    return S(300, 88, s, T(150, 82, "في مكانهم، بيترجّوا رايح جاي", 16))
def bridge():
    """four one-way doors: whatever side the battery is on, the lamp gets one direction"""
    N = {"l": (70, 62), "r": (170, 62), "t": (120, 16), "b": (120, 108)}; s = ""
    for a, b, hot in (("l", "t", 1), ("r", "t", 0), ("b", "l", 0), ("b", "r", 1)):
        (x1, y1), (x2, y2) = N[a], N[b]; mx, my = (x1 + x2) / 2, (y1 + y2) / 2; g = math.degrees(math.atan2(y2 - y1, x2 - x1)); c = R if hot else GY
        s += L((x1, y1), (x2, y2), c=c) + f'<g transform="translate({mx:.1f},{my:.1f}) rotate({g:.1f})">' + P("M-9,-11 L-9,11 L9,0 Z", c, 2.5, "#FFE08A" if hot else "#fff") + L((10, -11), (10, 11), c=c, w=4) + "</g>"
    s += L(N["t"], (120, 6), (250, 6), (250, 42), c=R) + L((250, 80), (250, 120), (120, 120), N["b"], c=R) + bulb(250, 61, 1, 15) + L(N["l"], (30, 62), c=R) + L(N["r"], (196, 62), c=R) + T(16, 70, "⇄", 24, B) + T(205, 70, "⇄", 22, B)
    return S(300, 146, s, T(150, 142, "أقلب زي ما أنا عايز: منورة", 16, G))
def smooth():
    """after the four doors: bumps. after the cup: almost a line"""
    s = P("M160,70 " + " ".join(f"L{160 + x},{70 - 46 * abs(math.sin(x / 14)):.1f}" for x in range(0, 133, 3)), B, 4) + P("M8,28 Q30,40 34,28 Q56,40 60,28 Q82,40 86,28 Q108,40 112,28 L120,33", G, 4) + L((8, 70), (120, 70), c=GY, w=1.5, d="4 4") + L((160, 70), (292, 70), c=GY, w=1.5, d="4 4") + A(154, 40, 130, 40, INK, 3.5)
    return S(300, 100, s, T(226, 94, "بعد الأبواب", 15), T(64, 94, "بعد الكوباية", 15, G))
def amp():
    """a tiny wave on the handle, the same shape comes out big"""
    w = lambda x0, n, a, c: P("M" + " L".join(f"{x0 + x},{50 - a * math.sin(x / 7) * (1 - .4 * math.sin(x / 19)):.1f}" for x in range(0, n, 2)), c, 3.5)
    return S(300, 120, w(214, 76, 6, B), A(208, 50, 190, 50, INK, 3), Q(130, 26, 58, 48, "#D9E8FF", B, 2.5, 8), T(159, 57, "🚪", 26), A(126, 50, 108, 50, INK, 3), w(12, 92, 30, G), T(252, 114, "صوتك", 15, B), T(58, 114, "السماعة", 15, G))
def holes(bits="01101"):
    """a card with holes between two foils: a hole = the foils touch = the lamp is on"""
    s = Q(20, 44, 260, 20, "#F2DDB4", INK, 2, 2); X = lambda i: 46 + 52 * i
    for i, b in enumerate(bits): s += (Q(X(i) - 11, 44, 22, 20, "#fff", INK, 2, 10) + L((X(i), 38), (X(i), 70), c="#AEB6C2", w=6) if b == "1" else "") + bulb(X(i), 16, int(b), 9) + T(X(i), 102, b, 22, G if b == "1" else GY, 800)
    return S(300, 130, s, L((20, 38), (280, 38), c="#AEB6C2", w=5), L((20, 70), (280, 70), c="#AEB6C2", w=5), T(150, 125, "خرم: الفويل لمس الفويل = 1", 15, G))
def litho():
    """light through the picture, a lens makes it small"""
    s = T(284, 50, "🔦", 26, a="end") if 0 else T(272, 58, "🔦", 30) + P("M252,48 L206,14 L206,82 Z", "#FFE9A8", 1, "#FFF3C9") + Q(172, 8, 34, 80, INK, INK, 1, 3) + T(189, 62, "7", 40, Y, 800)
    s += P("M172,16 L112,34 L112,62 L172,80 Z", "#FFE9A8", 1, "#FFF3C9") + f'<ellipse cx="112" cy="48" rx="9" ry="34" fill="#D9EEFF" stroke="{B}" stroke-width="2.5"/>' + P("M112,30 L38,44 L38,52 L112,66 Z", "#FFE9A8", 1, "#FFF3C9") + Q(22, 26, 14, 44, "#C9CFDA", INK, 2, 2) + T(29, 53, "7", 13, R, 800)
    return S(300, 110, s, T(190, 106, "الرسمة", 14), T(112, 106, "عدسة", 14), T(30, 106, "صغيرة أوي", 14, R))
def halves(): return S(300, 96, T(150, 24, "32,768 ÷ 2 = 16,384", 20, INK, 800), T(150, 52, "ونقسم على 2 كمان 14 مرة", 17, B, 800), T(150, 88, "1", 32, G, 800))
def rulneg(start=None, back=0):
    """two rulers back to back, zero in the middle. start=3, back=5: a finger walks back to −2"""
    X = lambda v: 150 + 26 * v; s = Q(150, 44, 142, 40, "#FFE9B8", O, 2.5, 3) + Q(8, 44, 142, 40, "#D9E8FF", B, 2.5, 3) + "".join(L((X(v), 44), (X(v), 56), w=2) + T(X(v), 75, str(abs(v)) if v >= 0 else f"−{-v}", 14.5, INK, 800) if v else Q(140, 60, 20, 20, "#fff", R, 2, 10) + T(150, 75, "0", 15, R, 800) for v in range(-5, 6))
    if start is not None:
        s += "".join(P(f"M{X(start - i):.0f},40 Q{X(start - i - .5):.0f},{14} {X(start - i - 1):.0f},38", R, 2.4) for i in range(back)) + C(X(start), 41, 5, B, INK, 1.5) + C(X(start - back), 41, 7, R, INK, 1.5)
    return S(300, 112, s, T(150, 106, f"{start} − {back} = −{back - start}" if start is not None else "ورا الصفر: نفس الخطوات", 17, INK, 800))
def tape4(ring=1):
    """a paper tape with 4 orders: from top to bottom, or glued into a loop"""
    W = ("هات", "اجمع", "احفظ", "اعرض")
    if not ring: return S(300, 74, "".join(Q(228 - 72 * i, 14, 68, 36, "#FFF8E3", INK, 2, 2) + T(262 - 72 * i, 38, w, 17) for i, w in enumerate(W)), T(150, 70, "وبعدها؟ خلص", 14, R))
    s = Q(26, 10, 248, 104, "#FFF8E3", INK, 2.5, 34) + Q(80, 42, 140, 40, "#fff", INK, 2.5, 16)
    for w, x, y in (("هات", 150, 32), ("اجمع", 247, 68), ("احفظ", 150, 104), ("اعرض", 53, 68)): s += T(x, y, w, 16)
    s += Q(96, 11, 9, 31, "#9BD0F5", B, 1.5, 1) + P("M112,62 A38,14 0 0 1 186,58", G, 4) + A(182, 54, 188, 66, G, 4)
    return S(300, 140, s, T(150, 135, "لزقنا أوله في آخره", 14, G))
def cupvar():
    """tries = tries − 1 : take what is in the cup, take one away, put the rest back"""
    def cup7(x, n, c): return P(f"M{x - 34},22 L{x - 26},92 L{x + 26},92 L{x + 34},22", INK, 3, "#EAF2FF") + "".join(C(x - 15 + 15 * (i % 3), 84 - 13.5 * (i // 3), 5.6, O, INK, 1.4) for i in range(n)) + Q(x - 38, 24, 76, 18, "#FFF8E3", INK, 1.8, 2) + T(x, 38, "محاولات", 12.5) + T(x, 114, n, 20, c, 800)
    return S(300, 120, cup7(246, 7, INK), cup7(54, 6, G), A(196, 60, 106, 60, INK, 4), C(150, 34, 7, O, INK, 1.4), A(150, 30, 150, 8, R, 3), T(150, 84, "شيل واحدة", 14, R))
def eq2(): return S(300, 104, T(226, 52, "=", 52, B, 800), T(74, 52, "==", 52, G, 800), T(226, 90, "حُط", 18, B), T(74, 90, "قد بعض؟", 18, G), L((150, 8), (150, 96), c=LT, w=2))
def cards25():
    """25 cards, the middle one was asked and leaves: 12 and 12"""
    X = lambda i: 286 - 11.4 * i; s = "".join(Q(X(i) - 4.5, 14 if i != 12 else 2, 9, 26, "#fff" if i != 12 else R, INK, 1.4, 1.5) for i in range(25))
    return S(300, 74, s, T(218, 64, "12", 20, B, 800), T(82, 64, "12", 20, B, 800), T(150, 64, "سألت عنه", 13.5, R))
def index(cut=0):
    """the first page of a copybook: name, starts where, how long. cut = the line is struck, the page is still written"""
    s = Q(158, 6, 136, 98, "#fff", INK, 2.5, 4) + T(226, 26, "الفهرس", 15, B, 800) + T(284, 52, "صورة العيد", 14, GY if cut else INK, 700, "end") + T(226, 74, "صفحة 5 · طولها 3", 13, GY if cut else INK) + T(284, 97, "أغنية", 13, "#5B6472", 700, "end") + (L((166, 60), (288, 60), c=R, w=3) if cut else "")
    s += Q(8, 6, 118, 98, "#fff", INK, 2.5, 4) + T(67, 26, "صفحة 5", 14, INK, 800) + T(67, 74, "🖼️", 38) + (A(154, 54, 130, 54, INK, 3) if not cut else T(142, 60, "؟", 22, R, 800))
    return S(300, 130, s, T(150, 125, "اتشطب من الفهرس، والصفحة لسه مكتوبة" if cut else "اسم، وبيبدأ فين، وطوله قد إيه", 15, R if cut else G))
def locks():
    """the box goes and comes with two padlocks: no key travels"""
    s = ""
    for i, (a, b, t) in enumerate(((1, 0, "قفلي"), (1, 1, "قفلي وقفلك"), (0, 1, "قفلك بس"), (0, 0, "فتحت"))):
        x = 262 - 75 * i; s += Q(x - 27, 34, 54, 38, "#E0B880", INK, 2.5, 3) + L((x - 27, 45), (x + 27, 45), c="#B9812F", w=2)
        for on, dx, c in ((a, -11, R), (b, 11, B)):
            if on: s += P(f"M{x + dx - 5},45 v-6 a5,5 0 0 1 10,0 v6", INK, 2.4) + Q(x + dx - 8, 45, 16, 14, c, INK, 1.6, 2)
        s += T(x, 92, t, 13) + (A(x - 30, 52, x - 45, 52, INK, 3) if i < 3 else T(x, 66, "✉️", 20))
    return S(300, 116, s, T(150, 112, "ولا مفتاح اتنقل", 15, G))
def choco():
    """melted spots 6 cm apart = half a wave"""
    s = Q(20, 20, 260, 44, "#6B3A1E", INK, 2.5, 5) + "".join(L((20 + 37 * i, 20), (20 + 37 * i, 64), c="#53290F", w=2) for i in range(1, 7))
    s += "".join(f'<ellipse cx="{x}" cy="42" rx="17" ry="13" fill="#D89A62" stroke="#F2C9A5" stroke-width="2"/>' for x in (66, 150, 234)) + A(108, 78, 68, 78, R, 3) + A(108, 78, 148, 78, R, 3) + L((66, 60), (66, 84), c=R, w=1.6) + L((150, 60), (150, 84), c=R, w=1.6)
    s += L(*[(66 + x, 10 - 8 * math.cos(math.pi * x / 84)) for x in range(-42, 211, 4)], c=B, w=2.6)
    return S(300, 122, s, T(108, 98, "6 سنتي", 15, R, 800), T(150, 118, "نص موجة: 6. الموجة كلها: 12", 14, B))
def mix(first="mul"):
    """2 + 3 × 4 with dates: 2 alone and 3 plates of 4 = 14. (2 + 3) × 4: 5 plates of 4 = 20"""
    dt = lambda x, y: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="4" fill="#7A3E1D" stroke="{INK}" stroke-width="1.1"/>'
    pl = lambda x, r=25: C(x, 36, r, "#fff", GY, 2.6) + "".join(dt(x + dx * 9, 36 + dy * 8) for dx in (-1, 1) for dy in (-1, 1))
    if first == "mul": return S(300, 108, dt(268, 30), dt(284, 42), T(240, 44, "+", 24, "#5B6472"), *(pl(202 - 60 * i, 27) for i in range(3)), T(38, 46, "14", 27, G, 800), T(276, 82, "2", 17), T(142, 82, "4 + 4 + 4 = 12", 16), T(142, 104, "2 + 3 × 4 = 14", 17, B, 800))
    return S(300, 108, *(pl(270 - 47 * i, 22) for i in range(5)), T(28, 46, "20", 25, G, 800), T(165, 78, "5 أطباق، في كل واحد 4", 15), T(165, 102, "(2 + 3) × 4 = 20", 17, B, 800))
def pct(bad=6):
    """100 sheets, some of them wrong"""
    s = "".join(Q(196 + 9.6 * (i % 10), 4 + 9.6 * (i // 10), 8, 8, R if i >= 100 - bad else "#BFEBCF", INK, .8, 1) for i in range(100))
    return S(300, 104, s, T(98, 46, f"{100 - bad}%", 40, G, 800), T(98, 84, "من كل مية", 16))
def twins():
    """64 neurons that start equal stay one neuron. mixed start = 64 different ones"""
    c = ("#E23B3B", "#2468D8", "#0F8A50", "#F08A1D", "#FFC933", "#7447DB", "#2BB3C0", "#C2417C"); s = ""
    for x0, same in ((166, 1), (10, 0)): s += "".join(C(x0 + 8 + 15.5 * (i % 8), 10 + 10.5 * (i // 8), 4.4, GY if same else c[(i * 5 + i // 8 * 3) % 8], INK, .8) for i in range(64))
    return S(300, 140, s, T(228, 108, "بدأوا زي بعض", 14), T(228, 134, "18", 24, R, 800), T(72, 108, "بدأوا ملخبطين", 14), T(72, 134, "94", 24, G, 800))
def relu():
    """two straight steps become one. A bend at zero stops them from melting together"""
    s = L((14, 76), (128, 76), c=GY, w=2) + L((71, 8), (71, 92), c=GY, w=2) + L((20, 76), (71, 76), (122, 14), c=G, w=5) + C(71, 76, 5, R, INK, 1.5) + T(71, 112, "كسرة عند الصفر", 14, G)
    s += Q(236, 8, 56, 30, "#D9E8FF", B, 2, 5) + T(264, 29, "× 2", 17) + A(234, 23, 222, 23, INK, 3) + Q(162, 8, 58, 30, "#D9E8FF", B, 2, 5) + T(191, 29, "× 3", 17) + T(228, 60, "=", 22) + Q(192, 66, 72, 30, "#FBD5D5", R, 2, 5) + T(228, 87, "× 6", 18, R, 800) + T(228, 112, "طبقتين بقوا واحدة", 14, R)
    return S(300, 118, s)
def hundred():
    """100 cards, one of them matters: the machine that always says fine gets 99"""
    s = "".join(Q(20 + 13 * (i % 20), 6 + 15 * (i // 20), 11, 13, "#fff" if i != 47 else R, INK, 1.2, 1.5) for i in range(100))
    return S(300, 112, s, T(150, 102, "قالت على كله: سليم. 99 صح", 16, INK, 800))
def share10():
    """100 dates on 10 plates, not equally"""
    v = (99, 0, 0, 0, 0, 0, 1, 0, 0, 0); s = ""
    for i, a in enumerate(v): x = 18 + 29.3 * i; s += C(x, 34, 13, "#fff", GY, 2) + T(x, 39, a, 13, G if a > 50 else INK, 800) + T(x, 68, i, 16, B, 800)
    return S(300, 94, s, T(150, 90, "100 بلحة، ومش بالتساوي", 15))
def four(): 
    """20 sums: one pair of hands, or four at the same time"""
    s = T(232, 40, "✍️", 34) + "".join(T(46 + 38 * (i % 2), 24 + 30 * (i // 2), "✍️", 24) for i in range(4))
    return S(300, 104, s, T(232, 72, "واحد: 20", 15), T(232, 96, "دقيقة", 17, R, 800), T(66, 76, "4 مع بعض: 5 و 5 و 5 و 5", 13), T(66, 98, "ربع دقيقة", 17, G, 800))
def emb(car=0):
    """words as places on paper: how much you eat it, how much it moves. car=1: it lands beside the cat, two questions are not enough"""
    s = L((40, 8), (40, 124), (292, 124), c=GY, w=2.5) + A(196, 142, 286, 142, G, 2.6) + T(120, 147, "بيتاكل", 14, G) + A(14, 60, 14, 12, B, 2.6) + T(18, 76, "بيتحرك", 11, B)
    for x, y, e, w in ((252, 88, "🍎", "تفاحة"), (206, 96, "🍲", "كشري"), (72, 34, "🐈", "قطة"), (112, 28, "🐕", "كلب")) + (((158, 34, "🚗", "عربية؟!"),) if car else ()): s += T(x, y, e, 21) + T(x, y + 14, w, 11.5, R if e == "🚗" else INK)
    s += f'<ellipse cx="92" cy="33" rx="43" ry="25" fill="none" stroke="{O}" stroke-width="2" stroke-dasharray="5 4"/><ellipse cx="230" cy="92" rx="46" ry="25" fill="none" stroke="{O}" stroke-width="2" stroke-dasharray="5 4"/>'
    return S(300, 152, s)
def att():
    """the same word «بالمفتاح»: the word before it decides"""
    s = ""
    for y, ws, k, e in ((36, ("قفلت", "الباب", "بالمفتاح", "وحطيته في"), 1, "جيبي"), (108, ("طفيت", "النور", "بالمفتاح", "اللي في"), 1, "الحيطة")):
        X = (278, 228, 170, 106)
        for i, w in enumerate(ws): s += Q(X[i] - (22, 23, 31, 29)[i], y - 15, (44, 46, 62, 58)[i], 24, "#FFE08A" if i == k else "#fff", INK, 1.6, 4) + T(X[i], y + 2, w, 13)
        s += Q(6, y - 15, 58, 24, "#DDF3E4", G, 2, 4) + T(35, y + 2, e, 15, G, 800) + P(f"M{X[1]},{y - 16} Q{(X[1] + 35) / 2},{y - 42} 40,{y - 18}", R, 4.5) + A(44, y - 21, 37, y - 16, R, 4) + P(f"M{X[2]},{y - 16} Q{(X[2] + 40) / 2},{y - 28} 56,{y - 17}", GY, 1.6)
    return S(300, 126, s)
def order3():
    s = ""
    for y, ws in ((8, ("القطة", "أكلت", "السمكة")), (58, ("السمكة", "أكلت", "القطة"))):
        for i, w in enumerate(ws): x = 232 - 88 * i; s += Q(x - 38, y, 76, 34, "#fff", INK, 2, 4) + T(x - 4, y + 23, w, 16) + C(x + 34, y + 4, 9, O, INK, 1.4) + T(x + 34, y + 9, i + 1, 13, "#fff", 800)
    return S(300, 98, s)
def boxroll():
    """the same closed box, tilted two ways: the thing inside rolls one way and slides the other. We do not see it: only «؟»"""
    def one(x, lab, c, roll): 
        b = f'<g transform="rotate(-11 {x} 46)">' + Q(x - 56, 20, 112, 52, "#E9D3B0", INK, 3, 5) + L((x - 56, 38), (x + 56, 38), c="#C9A874", w=6) + T(x + 4, 62, "؟", 25, c, 800) + (P(f"M{x-14},63 A15,15 0 1 1 {x-16},46", c, 3.2) + A(x - 20, 52, x - 13, 43, c, 3) if roll else A(x + 34, 66, x + 12, 66, c, 3.5) + A(x - 14, 66, x - 38, 66, c, 3.5)) + "</g>"
        return b + T(x, 112, lab, 17, c, 800)
    return S(300, 122, one(224, "من هنا: بتتدحرج", G, 1), one(76, "من هنا: بتزحلق", R, 0))
def years(k=7):
    """above the line = what people built, under it = what they understood. k = how many are out so far"""
    I = [(275, "1749", "⚡", "مانعة|صواعق", 0), (227, "1831", "🌀", "مولّد", 0), (187, "1879", "💡", "لمبة", 0), (154, "1897", "🔵", "Electron", 1), (108, "1911", "🔴", "القلب", 1), (69, "1926", "〰", "الكم", 1), (30, "1947", "⬛", "Transistor", 0)]
    s = L((294, 82), (6, 82), c=INK, w=4) + T(118, 36, "عملنا", 19, G, 800) + T(236, 134, "فهمنا", 19, B, 800)
    for x, y, e, t, d in I[:k]:
        c = B if d else G; a = t.split("|"); z = 11.5 if len(t) > 9 and len(a) < 2 else 13
        s += C(x, 82, 6, c, "#fff", 2) + T(x, 101 if not d else 71, y, 12.5, INK, 800)
        s += T(x, 113, e, 20) + T(x, 133, t, 12.5 if t == "Electron" else 14, c, 800) if d else T(x, 63, e, 20) + "".join(T(x, 40 - 15 * (len(a) - 1 - i), q, z, c, 800) for i, q in enumerate(a))
    return S(300, 142, s)
def fall():
    """if the planet picture were right, the electron would lose energy and spiral into the heart"""
    p = [(150 + (74 - 60 * i / 46) * math.cos(.3 + i * .32), 62 + (52 - 41 * i / 46) * math.sin(.3 + i * .32)) for i in range(47)]
    return S(300, 146, f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="none" stroke="{GY}" stroke-width="2.4" stroke-dasharray="6 5"/>', C(150, 62, 12, "#FBD5D5", R, 2.5), plus(150, 62, 7), el(*p[0], 8), el(*p[20], 6.5), el(*p[36], 5.5), T(150, 140, "لو كوكب: لازم يقع", 17, R, 800))
def laststep():
    """energy as steps: the electron stands on the last one, there is nothing lower to fall to"""
    s = "".join(Q(40 + 58 * i, 30 + 22 * i, 58, 92 - 22 * i, "#EEF1F6" if i < 3 else "#DDF3E4", INK, 2.5, 2) for i in range(4))
    return S(300, 150, s, el(243, 85, 10), T(110, 20, "طاقة أكتر", 14, GY), T(150, 143, "آخر سلمة: مفيش تحتها", 16, G, 800))
def through():
    """marbles under a board: most go straight, one comes back, so something small sits in the middle"""
    s = Q(92, 8, 116, 92, "#E9D3B0", INK, 3, 5) + T(150, 60, "؟", 34, INK, 800)
    for y in (20, 38, 72, 90): s += L((286, y), (212, y), c=G, w=3.5) + A(88, y, 20, y, G, 3.5)
    s += L((286, 50), (212, 50), c=R, w=4) + A(212, 60, 278, 66, R, 4)
    return S(300, 126, s, T(52, 121, "أغلبه عدّى", 15, G, 800), T(250, 121, "واحدة رجعت", 15, R, 800))
def fieldmap():
    """the compass is moved step by step and an arrow is drawn each time: the arrows make loops from one side to the other"""
    s = Q(108, 62, 84, 24, "#FBD5D5", INK, 2.5, 3) + Q(108, 62, 42, 24, "#D9E8FF", INK, 2.5, 3)
    for k, (rx, ry) in enumerate(((62, 34), (92, 56))):
        for sg in (-1, 1):
            n = 6 + 2 * k
            for i in range(n):
                a, b = math.pi * (i + .16) / n, math.pi * (i + .84) / n; f = lambda t: (150 + rx * math.cos(t), 74 + sg * ry * math.sin(t) + sg * 10)
                s += A(*f(a), *f(b), G, 2.6)
    return S(300, 172, s, T(150, 168, "كل سهم: الإبرة بصّت فين", 15, G, 800))
def twopart():
    """an extra electron never comes alone: its atom has one more + in the heart, so the piece stays neutral"""
    s = "".join(C(x, 40, 17, "#FBD5D5", R, 2.5) + plus(x, 40, 8) + el(x + (30 if i % 2 else -30), 40 + (15 if i % 2 else -13), 7) for i, x in enumerate((236, 150, 64)))
    return S(300, 92, s, T(150, 86, "كل − زيادة، قصاده +: متعادلة", 15.5, INK, 800))
def script_paper():
    """a sheet with handwriting: we do not know who wrote it, we know somebody did"""
    s = f'<g transform="rotate(-3 212 62)">' + Q(148, 6, 134, 112, "#FFFBEA", INK, 2.5, 4) + "".join(P(f"M270,{26 + 17 * i} " + " ".join(f"q-6,{-7 if j % 2 else 8} -12,0" for j in range(9 - (i % 3))), INK, 2.2) for i in range(5)) + "</g>"
    return S(300, 126, s, T(66, 40, "مين كاتبها؟", 17, INK), T(66, 62, "معرفش", 17, R, 800), T(66, 92, "حد كتبها؟", 17, INK), T(66, 114, "أكيد", 17, G, 800))
def swing():
    """a bottle on a thread, let go at the nose without a push: it comes back almost to the same place, never past it"""
    def b(a, o=1):
        x, y = 146 + 102 * math.sin(a), 6 + 102 * math.cos(a)
        return f'<g opacity="{o}">' + L((146, 6), (x, y), c=GY, w=2.2) + f'<g transform="rotate({-math.degrees(a):.1f} {x:.1f} {y:.1f})">' + Q(x - 8, y, 16, 28, "#BFE0F7", INK, 2.2, 4) + Q(x - 4, y - 7, 8, 8, B, INK, 2, 2) + "</g></g>"
    arc = lambda r, a1, a2: L(*[(146 + r * math.sin(a1 + (a2 - a1) * i / 20), 6 + r * math.cos(a1 + (a2 - a1) * i / 20)) for i in range(21)], c=G, w=2.6, d="7 6")
    head = C(262, 66, 24, SK, INK, 2.5) + P("M240,58 L230,70 L241,74", INK, 2.5, SK) + C(251, 58, 2.6, INK, INK) + P("M246,80 q6,5 12,2", INK, 2.2)
    return S(300, 176, Q(118, 0, 56, 7, INK, INK, 1, 2), arc(142, -.78, .5), b(-.8, .45), b(0, .45), b(.72), head, T(146, 172, "ترجع لحد مكانها، ومتعديهوش", 16.5, G, 800))
def colourfall():
    """the bigger the fall, the bluer the light"""
    s = ""
    for x, h, c, t in ((250, 26, R, "أحمر"), (150, 42, G, "أخضر"), (50, 60, B, "أزرق")):
        y = 86 - h; s += L((x + 40, y), (x + 4, y), c=INK, w=4) + L((x + 40, 86), (x + 4, 86), c=INK, w=4) + el(x + 22, y - 9, 8) + A(x + 22, y + 3, x + 22, 80, GY, 3) + P(f"M{x},{(y + 86) / 2:.0f} q-5,-9 -10,0 t-10,0 t-10,0 t-8,0", c, 3.4) + T(x, 110, t, 17, c, 800)
    return S(300, 118, s)


# ---------- round 3 of note 127 (29 Dec 2026)
def zipper():
    """left = closed (the teeth hold each other), the slider in the middle, right = open"""
    s = L((8, 40), (150, 40), c=GY, w=9) + L((8, 74), (150, 74), c=GY, w=9) + L((188, 40), (292, 14), c=GY, w=9) + L((188, 74), (292, 100), c=GY, w=9)
    s += "".join(Q(12 + 18 * i, 42, 9, 20, B, INK, 1.4, 3) for i in range(8)) + "".join(Q(21 + 18 * i, 52, 9, 20, O, INK, 1.4, 3) for i in range(7))
    s += "".join(Q(196 + 17 * i, 41 - 4.2 * i, 9, 15, B, INK, 1.4, 3) + Q(204 + 17 * i, 59 + 4.2 * i, 9, 15, O, INK, 1.4, 3) for i in range(5))
    s += Q(146, 30, 44, 54, "#D7DCE5", INK, 3, 9) + Q(160, 84, 16, 24, "#D7DCE5", INK, 2.5, 6)
    return S(300, 134, s, T(72, 128, "ماسكين في بعض", 14, G), T(250, 128, "سايبين", 14, R))
def zipteeth():
    """every tooth = a hook and a hollow; the slider tilts them so the hook gets in"""
    def t(x, y, c, up): return Q(x, y, 46, 17, c, INK, 2, 5) + (C(x + 40, y + (17 if up else 0), 6, c, INK, 2) if up else C(x + 6, y, 6, c, INK, 2))
    s = "".join(t(96, 8 + 38 * i, "#A9C6FF", 1) for i in range(3)) + "".join(t(122, 27 + 38 * i, "#FFD79A", 0) for i in range(2))
    return S(300, 122, L((92, 4), (92, 112), c=GY, w=8), L((172, 4), (172, 112), c=GY, w=8), s, T(236, 46, "خطّاف", 17, B), A(208, 42, 180, 42, B, 3), T(42, 74, "حفرة", 17, O), A(66, 70, 88, 70, O, 3))
def hands2():
    """a circle by hand, everybody different; round a cup, all the same"""
    w = lambda x, y, k: P("M" + " L".join(f"{x + (17 + 3.2 * math.sin(3 * a + k) + 2 * math.cos(5 * a + 2 * k)) * math.cos(a):.1f},{y + (17 + 3.2 * math.sin(3 * a + k) + 2 * math.cos(5 * a + 2 * k)) * math.sin(a):.1f}" for a in [j * math.pi / 14 for j in range(29)]), R, 2.6)
    return S(300, 100, "".join(w(178 + 46 * i, 36, 1.3 * i) for i in range(3)), "".join(C(30 + 42 * i, 36, 17, "none", G, 2.8) for i in range(3)), T(224, 88, "بالإيد", 17, R), T(72, 88, "بالكوباية", 17, G))
def rope():
    """the woven program: wire through the ring = 1, wire outside = 0"""
    b = "10110"; s = ""; p = [(8, 46)]
    for i, v in enumerate(b): x = 40 + 55 * i; s += f'<ellipse cx="{x}" cy="46" rx="13" ry="22" fill="none" stroke="{INK}" stroke-width="5"/>'; p += [(x - 20, 46 if v == "1" else 86), (x + 20, 46 if v == "1" else 86)]; s += T(x, 118, v, 22, G if v == "1" else R, 800)
    return S(300, 124, L(*p, (292, 46), c=O, w=4), s)
def cylinder():
    """Banu Musa: pins on a turning cylinder lift the keys of a flute"""
    s = Q(40, 52, 220, 44, "#E9C28F", INK, 3, 20) + "".join(C(64 + 26 * i, 60 + 14 * ((i * 2) % 3), 4.5, INK, INK) for i in range(8)) + Q(30, 8, 240, 15, "#D9E8FF", INK, 2.5, 7) + "".join(C(62 + 26 * i, 15.5, 4, "#fff", INK, 2) for i in range(8)) + "".join(L((62 + 26 * i, 24), (62 + 26 * i, 48), c=GY, w=2.5) for i in range(8))
    return S(300, 122, s, T(150, 118, "غيّر مكان المسامير = لحن تاني", 15, B))
def tline(*it, hi=None):
    """how long people needed: years on one line, old on the RIGHT. it = "1600|Gilbert" ... , hi = the index that is lit"""
    n = len(it); s = L((292, 34), (8, 34), c=INK, w=4)
    for i, q in enumerate(it):
        y, t = (q.split("|") + [""])[:2]; x = 268 - i * (236 / max(n - 1, 1)); on = hi is None or i == hi; c = G if on else GY
        s += C(x, 34, 8 if on else 6, c, "#fff", 2) + T(x, 18, y, 14 if n < 6 else 12.5, c, 800) + "".join(T(x, 56 + 15 * k, w, 12.5 if n < 6 else 11, INK if on else GY) for k, w in enumerate(t.split("/")))
    return S(300, 78, s)
def floats():
    """a rubbed plastic ring floats over a rubbed balloon"""
    s = C(150, 96, 34, "#CDE9C9", G, 3) + P("M150,130 l-5,8 h10 Z", G, 2, "#CDE9C9") + f'<ellipse cx="150" cy="24" rx="46" ry="12" fill="none" stroke="{B}" stroke-width="5"/>'
    s += "".join(el(x, y, 6.5) for x, y in ((134, 78), (150, 72), (166, 78))) + "".join(el(x, y, 6.5) for x, y in ((112, 30), (150, 36), (188, 30))) + "".join(A(x, 58, x, 43, R, 3) for x in (132, 168))
    return S(300, 144, s, T(58, 28, "طايرة", 17, R, 800), T(56, 100, "بلونة", 15))
def gray(kind="wire"):
    """charge travels along a wire: the paper jumps at the far end. wire | cord (pack-thread, it also works) | thread (silk: nothing)"""
    ok = kind != "thread"; cord = kind == "cord"; s = Q(214, 14, 80, 16, "#FFE9B8", O) + "".join(el(x, 30, 6.5) for x in (226, 250, 274))
    s += L((214, 26), (60, 26), (60, 66), c="#B89B6A" if cord else "#C8773B" if ok else GY, w=3.5 if cord else 6 if ok else 3, d="7 2" if cord else "" if ok else "3 7") + C(60, 74, 9, "#C8773B" if ok else "#fff", INK, 2)
    s += "".join(f'<rect x="{x}" y="{y}" width="14" height="9" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate({r} {x} {y})"/>' for x, y, r in (((36, 92, 12), (58, 90, -10), (78, 95, 18)) if ok else ((36, 112, 0), (56, 112, 0), (76, 112, 0))))
    if ok: s += A(60, 112, 60, 96, G, 3) + A(190, 44, 110, 44, B, 3)
    return S(300, 126, s, T(180, 78, "الشد وصل الطرف التاني!" if ok else "مفيش", 14.5 if ok else 17, G if ok else R, 800))
def boyline():
    """the hanging boy, 1730: the tube near his feet, the bits jump to his face"""
    s = L((20, 8), (280, 8), w=4) + L((96, 8), (96, 44), c=B, w=2.5, d="4 4") + L((190, 8), (190, 44), c=B, w=2.5, d="4 4") + C(68, 48, 14, SK, INK, 2.5) + Q(82, 38, 92, 20, "#B9C8E8", INK, 2.5, 8) + Q(172, 40, 52, 14, "#7E8897", INK, 2.5, 6)
    s += Q(236, 40, 58, 14, "#EAF4FF", B, 2.5, 6) + "".join(plus(x, 60, 6) for x in (248, 266, 284)) + "".join(f'<rect x="{x}" y="{y}" width="12" height="8" fill="{Y}" stroke="{INK}" stroke-width="1.6" transform="rotate({r} {x} {y})"/>' for x, y, r in ((50, 80, 14), (68, 76, -8), (80, 86, 20))) + A(68, 100, 68, 90, G, 3)
    return S(300, 126, s, T(266, 82, "إزاز مدعوك", 13, B), T(76, 120, "الورق نط لوشه", 14, G, 800), T(146, 28, "حرير", 13, B))
def nodoor(k=1):
    """the cup without saying WHO moved: 1 = inside is full, 2 = my hand is an open door, both ways give the same end, 3 = the end"""
    s = Q(196, 8, 34, 96, "#D5DAE3", INK, 2.5, 4) + Q(160, 8, 30, 96, "#E4F0FF", B, 2, 4) + Q(118, 8, 36, 96, "#D5DAE3", INK, 2.5, 4) + "".join(el(213, y, 7) for y in (22, 44, 66, 88))
    if k == 1: s += "".join(plus(127, y, 6) + el(145, y, 6) for y in (22, 44, 66, 88))
    if k == 2: s += "".join(plus(136, y, 7) for y in (22, 88)) + Q(16, 40, 60, 32, SK, INK, 2.5, 12) + A(112, 48, 82, 48, B, 3) + el(98, 34, 6) + A(82, 66, 112, 66, R, 3) + plus(98, 80, 6)
    if k == 3: s += "".join(plus(136, y, 7) for y in (22, 44, 66, 88))
    t = {1: ("جوه: زحمة من نوع واحد", INK), 2: ("يا ده خرج، يا عكسه دخل", O), 3: ("والنتيجة واحدة: برا بقى العكس", G)}[k]
    return S(300, 146, s, T(213, 120, "جوه", 13), T(136, 120, "برا", 13), T(46, 90, "إيدي", 13) if k == 2 else "", T(150, 142, t[0], 15.5, t[1], 800))
def crowd(jar=0):
    """same amount, two sizes: small = crowded = strong push, big = calm. jar = Faraday's 8 and 15 jars"""
    D = ((0, 0), (15, 12), (3, 26), (18, 34), (7, 46), (22, 56))
    s = Q(214, 14, 48, 74, "#F1F7FF", B, 3, 6) + "".join(el(226 + x, 22 + y, 6) for x, y in D) + Q(34, 14, 130, 74, "#F1F7FF", B, 3, 6) + "".join(el(48 + x, 22 + y, 6) for x, y in ((0, 6), (44, 0), (90, 12), (16, 44), (62, 34), (100, 52)))
    a, b = ("8 برطمانات", "15 برطمان") if jar else ("حاجة صغيرة", "حاجة كبيرة")
    return S(300, 136, s, T(238, 106, a, 14), T(99, 106, b, 14), T(238, 126, "زقة عالية", 15, R, 800), T(99, 126, "زقة نص تقريبا" if jar else "زقة هادية", 15, G, 800), T(189, 56, "=", 24, INK, 800))
def ratio(k=0):
    """3 g of carbon with 4 or with 8 of oxygen, never in between. k=1 = the pieces that explain it"""
    s = ""
    for y, o, n in ((26, 4, 1), (76, 8, 2)):
        if not k: s += Q(214, y - 16, 66, 32, "#59616F", INK, 2, 4) + T(247, y + 7, "3", 20, "#fff", 800) + T(196, y + 7, "+", 22) + Q(180 - o * 16, y - 16, o * 16, 32, "#FBD5D5", R, 2, 4) + T(180 - o * 8, y + 7, o, 20, R, 800)
        else: s += C(230, y, 17, "#59616F", INK, 2.5) + "".join(C(230 - 30 * (i + 1), y, 15, "#FF9C9C", R, 2.5) for i in range(n)) + T(74, y + 6, "حتة وحتة" if n == 1 else "حتة وحتتين", 16, G, 800)
    return S(300, 122, s, T(247, 114, "كربون" if not k else "", 14), T(110, 114, "أكسجين. عمرها ما كانت 5 ولا 6" if not k else "مفيش نص حتة", 14.5, R, 800))
def zincuv(neg=1):
    """zinc plate on the detector under a special light: negative leaves (the foil closes), positive stays"""
    s = Q(86, 40, 78, 9, "#9FB0C6", INK, 2.5, 2) + L((125, 49), (125, 84), c=GY, w=5) + Q(82, 74, 86, 66, "none", B, 3, 10)
    a = 5 if neg else 24
    for q in (-1, 1): s += L((125, 84), (125 + q * a, 126), c="#7E8897", w=6)
    s += T(238, 34, "💡", 30) + "".join(L((220 - i * 8, 36 + i * 9), (176 - i * 8, 40 + i * 2), c=V, w=3, d="6 5") for i in range(2))
    s += ("".join(el(x, y, 7) + A(x, y - 9, x - 4, y - 24, B, 2.5) for x, y in ((100, 32), (122, 32), (146, 32)))) if neg else "".join(plus(x, 30, 7) for x in (98, 114, 130, 146)) + plus(108, 116, 7) + plus(142, 116, 7)
    return S(300, 166, s, T(46, 116, "قفل!" if neg else "لسه فاتح", 16, R if neg else G, 800), T(150, 160, "عليه سالب: هرب مع النور" if neg else "عليه موجب: ولا حاجة خرجت", 15.5, B if neg else R, 800), T(246, 62, "نور مخصوص", 12.5, V))
def blue(k=1):
    """the chemistry before the battery: 1 = nail in blue water gets a copper coat, 2 = copper in zinc water: nothing, 3 = we separate them: only my wire is left"""
    cup_ = lambda x, f: P(f"M{x-34},22 L{x-28},98 H{x+28} L{x+34},22", INK, 3, f)
    if k < 3:
        s = cup_(214, "#BFE0FF") + L((214, 6), (214, 84), c="#8E9AAE", w=9) + L((214, 44), (214, 84), c="#B5532A", w=11) + cup_(86, "#F2F5F9") + L((86, 6), (86, 84), c="#C8773B", w=9)
        return S(300, 142, s, T(214, 116, "زنك في ميّة نحاس", 13.5), T(86, 116, "نحاس في ميّة زنك", 13.5), T(214, 136, "اتلبّس نحاس!", 15, G, 800), T(86, 136, "ولا حاجة", 15, R, 800))
    s = Q(24, 42, 252, 62, "#FFF6C9", INK, 3, 10) + L((222, 26), (222, 92), c="#8E9AAE", w=12) + L((78, 26), (78, 92), c="#C8773B", w=12) + L((222, 26), (222, 10), (78, 10), (78, 26), w=3.5) + "".join(el(x, 10, 7) for x in (196, 150, 104)) + A(136, 24, 112, 24, B, 3)
    return S(300, 146, s, T(222, 122, "زنك: بيسيب", 14, B, 800), T(78, 122, "نحاس: عنده اللي بياخد", 13.5, R, 800), T(150, 143, "مفيش سكة غير السلك بتاعي", 15.5, G, 800))
def pile(n=3):
    """coins and foil and wet card, one floor on another: every floor lifts the same step again"""
    s = ""
    for i in range(n): y = 112 - i * 34; s += Q(176, y - 8, 90, 9, "#C8773B", INK, 2, 3) + Q(176, y - 18, 90, 9, "#BFE0FF", B, 2, 3) + Q(176, y - 28, 90, 9, "#C9CFDA", INK, 2, 3)
    for i in range(n): x = 128 - i * 40; y = 112 - i * 34; s += L((x + 20, y), (x - 20, y), (x - 20, y - 34), c=G, w=4) + el(x + 8, y - 9, 7)
    return S(300, 138, s, T(221, 134, f"{n} أدوار", 15), T(70, 134, "كل دور يرفع كمان سلمة", 14.5, G, 800))
def scale2():
    """measuring = a balance: the unknown push on one side, known steps on the other, until nothing moves"""
    s = L((40, 52), (260, 52), w=5) + L((150, 52), (150, 92), w=5) + Q(118, 90, 64, 9, INK, INK, 2, 3) + batt(224, 26, 40, 26) + "".join(Q(56 + 22 * i, 30, 19, 20, "#DDF3E4", G, 2, 3) for i in range(3)) + T(188, 32, "؟", 20, R, 800)
    return S(300, 144, s, T(224, 74, "المجهول", 14, R), T(80, 74, "زقات معروفة", 14, G), T(150, 118, "محدش اتحرك؟ يبقوا قد بعض", 15, INK, 800), T(150, 138, "نعد المعروف: ده الرقم", 14.5, G, 800))
def apple():
    """1 volt = every heap of charge can lift this apple 1 metre"""
    s = L((290, 118), (10, 118), w=3)
    for x, h, v, t in ((254, 14, "1.5", "بطارية"), (196, 26, "5", "شاحن"), (70, 104, "220", "الحيطة")): s += L((x, 118), (x, 118 - h), c=G if v != "220" else R, w=5) + T(x, 118 - h - 2, "🍎", 17) + T(x, 136, v, 16, INK, 800) + T(x, 152, t, 12.5)
    s += P("M118,118 L126,34 H138 L146,118 Z", GY, 2.5, "#EEF1F6") + L((132, 34), (132, 26), c=GY, w=3)
    return S(300, 158, s, T(132, 136, "187", 14, GY, 800), T(132, 152, "برج القاهرة", 11.5, GY))
def bubbles(on=1):
    """two wires in water: gas on both. Lift one wire and BOTH stop"""
    s = P("M70,34 L78,122 H222 L230,34", INK, 3, "#E4F0FF") + L((190, 8), (190, 104), w=5) + L((110, 8), (110, 104) if on else (110, 26), w=5)
    if on: s += "".join(C(x, y, r, "#fff", B, 2) for x, y, r in ((178, 92, 5), (202, 80, 6), (180, 66, 6), (203, 54, 5), (178, 46, 5), (202, 98, 5), (100, 90, 5), (121, 70, 6), (100, 52, 5)))
    return S(300, 146, s, T(150, 142, "فقاقيع عند الاتنين" if on else "شلت واحد: الاتنين وقفوا", 15.5, G if on else R, 800), T(214, 20, "−", 18, B, 800), T(88, 20, "+", 18, R, 800))
def bird2():
    """both legs of the lamp on one wire = the bird. One leg on each side = it lights"""
    s = L((288, 60), (166, 60), c="#C8773B", w=7) + bulb(226, 24, 0, 13) + L((219, 35), (214, 58), w=3) + L((233, 35), (238, 58), w=3)
    s += L((134, 34), (12, 34), c="#C8773B", w=7) + L((134, 92), (12, 92), c="#7E8897", w=7) + bulb(72, 63, 1, 13) + L((72, 49), (72, 36), w=3) + L((72, 77), (72, 90), w=3)
    return S(300, 126, s, T(227, 86, "الرجلين على نفس السلك", 12.5), T(227, 106, "مطفية: زي العصفور", 14, R, 800), T(73, 112, "بين ناحيتين: نوّرت", 14, G, 800))
def glow():
    """how the lamp was invented: a thin wire glows and burns in air, in an empty glass it stays"""
    z = lambda x, c: P(f"M{x-24},70 L{x-24},46 " + " ".join(f"L{x-20+i*8},{38 if i % 2 else 54}" for i in range(6)) + f" L{x+24},46 L{x+24},70", c, 4)
    s = z(224, O) + T(224, 28, "🔥", 24) + z(84, O) + C(84, 48, 42, "none", B, 3) + "".join(L((84 + 47 * math.cos(a), 48 + 47 * math.sin(a)), (84 + 56 * math.cos(a), 48 + 56 * math.sin(a)), c=Y, w=4) for a in (math.pi, -math.pi * .75, -math.pi / 2, -math.pi / 4, 0))
    return S(300, 132, s, T(224, 106, "في الهوا: نوّر واتحرق", 14, R, 800), T(84, 106, "من غير هوا: فضل منوّر", 14, G, 800), T(150, 128, "وأهي لمبة", 15, INK, 800))
def lead2(k=0):
    """a piece of pencil lead cut and covered = a resistor"""
    s = Q(176, 26, 112, 10, "#444B57", INK, 2, 3) + A(164, 31, 136, 31, INK, 4) + L((14, 31), (40, 31)) + L((104, 31), (130, 31)) + Q(38, 17, 68, 28, "#F2DDB4", INK, 2.5, 12) + "".join(Q(x, 17, 8, 28, c, c, 0, 0) for x, c in ((54, "#E8C21A"), (68, "#7A3FA0"), (82, "#7A4A21")))
    return S(300, 72, s, T(232, 60, "سن قلم", 14), T(72, 64, "Resistor", 14, B, 800))
def depth(*lab, hi=0):
    """a staircase going down on the right-to-left: every step deeper, the lit one is where this person needs to stand"""
    n = len(lab); s = ""; w = 268 / n
    for i, t in enumerate(lab): x = 284 - w * (i + 1); y = 14 + i * 24; on = i == hi; s += Q(x, y, w, 118 - y, "#DDF3E4" if on else "#F4F6FA", G if on else GY, 2.5, 3) + T(x + w / 2, y + 17, t, 12.5 if n > 3 else 14, G if on else INK, 800)
    return S(300, 122, s)
def loop0(kind="ok", **k):
    """the same loop before the resistor is invented: a plain wire, no zigzag"""
    s = loop(kind, **k)
    for c in (R, INK): s = s.replace(zig(108, 20, 44, c), L((108, 20), (152, 20), c=c))
    return s
def unk(svg, **lab):
    """a drawing from before we know WHO moves: yellow bits, no + and no −, and no arrow that says from where to where. lab: old words -> new words"""
    svg = nos(svg); bar = r'<polyline points="[^"]*" fill="none" stroke="(?:#2468D8|%s)"[^>]*/><polygon points="[^"]*" fill="(?:#2468D8|%s)"/>' % (G, G); svg = re.sub(bar, "", svg)
    for a, b in lab.get("w", {}).items(): assert a in svg, a; svg = svg.replace(a, b)
    return svg
def gearrow():
    """15 machines in a row beside a man, and the same job in one phone"""
    s = "".join(Q(66 + 15 * i, 16, 13, 50, "#FFE9B8" if i % 2 else "#D9E8FF", INK, 1.6, 2) + C(72.5 + 15 * i, 32, 4, "#fff", INK, 1.4) + C(72.5 + 15 * i, 50, 4, "#fff", INK, 1.4) for i in range(15))
    s += C(54, 46, 3.4, INK, INK, 1) + L((54, 50), (54, 59), w=2.4) + L((54, 59), (50, 66), w=2) + L((54, 59), (58, 66), w=2) + L((292, 74), (66, 74), c=G, w=2.5) + Q(10, 34, 20, 32, INK, INK, 1, 4) + Q(12.5, 38, 15, 23, "#DCEBD8", INK, 1, 2) + T(20, 54, "7", 14, INK, 800)
    return S(300, 112, s, T(180, 92, "15 ماكينة: أكتر من 100 متر", 14.5, G), T(180, 109, "تقرا 7 واحدة في 113 يوم", 14.5, R), T(22, 92, "موبايل", 12.5))
def gaps():
    """the table of the elements with one empty place that was waited for"""
    s = ""
    for r in range(4):
        for c in range(7):
            x, y = 262 - 40 * c, 6 + 21 * r; on = (r, c) == (2, 3); s += Q(x - 4, y, 36, 19, "#FFF3A6" if on else "#EEF1F6", O if on else GY, 3 if on else 1.2, 3) + (T(x + 14, y + 15, "؟", 16, R, 800) if on else "")
    return S(300, 112, s, T(150, 108, "هنا فيه عنصر، لسه محدش لقاه", 15, O))
def syl():
    """two true sentences give a third one"""
    return S(300, 118, Q(30, 4, 240, 26, "#E3ECFC", B, 2, 7), T(150, 22, "كل العصافير ليها ريش", 15), Q(30, 36, 240, 26, "#E3ECFC", B, 2, 7), T(150, 54, "ده عصفور", 15), A(150, 64, 150, 82, G, 3.5), Q(30, 86, 240, 28, "#DDF3E4", G, 2.5, 7), T(150, 105, "يبقى ليه ريش", 16, G, 800))
def whohow(k=0):
    """everything we built on one line of years, the last place empty until we catch it"""
    return tline("1800|بطارية", "1827|قانون أوم", "1831|مولّد", "1879|لمبة", "1897|Electron" if k else "؟|مين ماشي؟", hi=4)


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
def _gauge(x, y, a):
    """a small meter: a = needle -1 … 1"""
    return Q(x - 34, y - 30, 68, 46, "#F7F8FB", INK, 2.5, 8) + f'<path d="M{x-22},{y+6} A22,22 0 0 1 {x+22},{y+6}" fill="none" stroke="{GY}" stroke-width="3"/>' + L((x, y + 8), (x + 21 * a, y - 14 + 6 * abs(a)), c=R, w=3.5)
def magcoil(st="still"):
    """a magnet beside a coil: still = the meter says nothing, in / out = it is pushed one way, then the other way"""
    s = "".join(f'<ellipse cx="{150 + 13 * i}" cy="62" rx="9" ry="34" fill="none" stroke="#C8773B" stroke-width="5"/>' for i in range(5)) + L((150, 96), (150, 112), c="#C8773B", w=4) + L((202, 96), (202, 112), c="#C8773B", w=4) + L((150, 112), (246, 112), c="#C8773B", w=4) + L((246, 112), (246, 88), c="#C8773B", w=4)
    x = {"still": 66, "in": 84, "out": 50}[st]; s += Q(x - 34, 50, 34, 24, R, INK, 2, 3) + Q(x, 50, 34, 24, B, INK, 2, 3)
    if st == "in": s += A(44, 36, 104, 36, G, 4)
    if st == "out": s += A(104, 36, 44, 36, G, 4)
    s += _gauge(256, 60, {"still": 0, "in": .9, "out": -.9}[st])
    return S(300, 140, s, T(150, 134, {"still": "واقف: مفيش", "in": "داخل: زقة!", "out": "خارج: زقة بالعكس!"}[st], 16, R if st == "still" else G, 800))
def steps3(*lab, done=0):
    """a staircase that is being built: the steps up to `done` are full, right to left"""
    n = len(lab); w = 292 / n; s = ""
    for i, t in enumerate(lab):
        h = 26 + 74 * (i + 1) / n; x = 296 - w * (i + 1); on = i < done
        s += Q(x, 118 - h, w - 4, h, "#D9F2E1" if on else "#F1F3F7", G if on else GY, 2.5, 4) + T(x + w / 2 - 2, 112 - h + 24, t, min(15, 1.75 * w / max(len(t), 1)), INK if on else "#8791A1", 800)
    return S(300, 122, s)
def halfwet():
    """one ruler, one half wiped with a wet towel: only the dry half still pulls"""
    s = rul(20, 20, 260, 0) + "".join(el(x, 30, 6.5) for x in (36, 62, 88, 114)) + T(216, 18, "💧💧💧", 15)
    s += "".join(Q(x, y, 14, 9, "#fff", INK, 2) for x, y in ((40, 62), (66, 56), (92, 64))) + A(74, 88, 74, 74, G, 4) + "".join(Q(x, 96, 14, 9, "#fff", INK, 2) for x in (186, 212, 238)) + L((14, 108), (286, 108), c=GY, w=3)
    return S(300, 132, s, T(80, 128, "لسه بيشد", 14, G, 800), T(222, 128, "مات", 14, R, 800))
