"""Glance cards (note 174, 2 Jan 2027): one step = one number + one big picture + a few words. He looks at it while filming and talks in his own words.
sec("title", K(...), K(...)) ; K("headline", "short line", …, f=drawing or [drawings], p="[▶clip] [E12]", h="1729: …", q=("the quote", "who", "year"), w="warning", no="+" (no number, belongs to the card before it))
S = make(CARDS) gives the same rows as before, so every old check still works. Limits: headline 9 words, a line 15 words, 4 lines."""
import re
W = lambda s: len(re.sub(r"\[[^\]]*\]|\*\*", "", s).split())
def K(t, *l, f=(), p="", h="", q=None, w="", no=""):
    assert W(t) <= 10, ("headline too long", t); assert len(l) <= 4, ("more than 4 lines", t)
    for x in l: assert W(x) <= 17, (W(x), x)
    return dict(t=t, l=l, f=[f] if isinstance(f, str) and f else list(f), p=p, h=h, q=q, w=w, no=no)
def sec(t, *c): return (t, list(c))
def row(c):
    say = c["t"] + ("" if c["t"][-1] in ".؟!:…" else ".") + " " + " ".join(c["l"])
    if c["q"]: say += f" «{c['q'][0]}»"
    pic = " ".join(x for x in (c["p"], c["h"], c["w"]) if x)
    if c["q"]: pic += f" {{القائل: {c['q'][1]}" + (f"، {c['q'][2]}" if c["q"][2] else "") + "}"
    return (say.strip(), pic or "الصورة اللي في الكارت", *(["".join(c["f"])] if c["f"] else []))
def make(C): return [(t, [row(c) for c in cs]) for t, cs in C]
CSS = """
.gk{break-inside:avoid}.gs{break-inside:avoid;break-after:avoid;font-weight:800;font-size:17pt;color:#fff;background:var(--c);border-radius:12px;padding:3px 16px;margin:12px 0 7px}
.gc{break-inside:avoid;display:grid;grid-template-columns:44px minmax(0,1fr) 44%;gap:0 11px;align-items:center;border:2px solid #DDE2EA;border-radius:15px;padding:8px 11px;margin-bottom:8px}
.gc.nf{grid-template-columns:44px minmax(0,1fr)}.gc.two{grid-template-columns:44px minmax(0,1fr)}.gc.two .fg{grid-column:1/-1;display:flex;gap:10px;justify-content:center;margin-top:5px}.gc.two .fg>*{flex:1;max-width:48%}
.gn{width:42px;height:42px;border-radius:50%;background:var(--c);color:#fff;font:800 18pt/42px 'Nunito';text-align:center;align-self:start}.gn.p{background:#E7EBF2;color:#6B7689}
.gt{font-weight:800;font-size:17.5pt;line-height:1.28;color:#15294B}.gl{margin:3px 0 0;padding:0;list-style:none}.gl li{font-size:14.2pt;line-height:1.42;padding-inline-start:15px;position:relative}.gl li:before{content:"";position:absolute;inset-inline-start:0;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--c)}
.gc .d{max-height:168px;margin:0}.gf{overflow-wrap:anywhere;font-size:10.6pt;line-height:1.45;color:#4A566B;margin-top:4px}.gh{display:inline-block;background:#F1ECFF;color:#4B2E9E;border-radius:8px;padding:1px 9px;font-size:11pt;margin-top:4px}
.gq{background:#FFF3D6;border-inline-start:6px solid #E0A100;border-radius:10px;padding:5px 12px;margin-top:5px}.gq i{display:block;font-style:normal;font-weight:700;font-size:15.5pt;line-height:1.4}.gq b{font-size:11.5pt;color:#6B4200}
.gw{display:inline-block;background:#C8102E;color:#fff;border-radius:8px;padding:1px 10px;font-weight:700;font-size:11.5pt;margin-top:4px}
.lad{columns:2;column-gap:20px;margin-top:6px}.lad div{break-inside:avoid;font-size:11.8pt;line-height:1.5}.lad h4{margin:6px 0 1px;font-size:13pt;color:var(--c);break-after:avoid}.lad b{font-family:'Nunito';color:var(--c)}
"""
TOK = r"(?:\*\*)?(?:\d+(?:[.,]\d+)*|[A-Za-z])(?:\*\*)?"
MATH = re.compile(rf"(?<![\w.]){TOK}(?: ?[+\-−×÷=] ?{TOK})+(?![\w])")
def ltr(t): return MATH.sub(lambda m: f'<bdi dir="ltr">{m[0]}</bdi>', t)   # 7 - 3 is read from the left, also inside an Arabic line
def numbers(cs):
    n = 0
    for c in cs:
        if c["no"] == "+": yield "", c
        else: n += 1; yield n, c
def html(C, iso0, onscreen):
    iso = lambda x: iso0(ltr(x)); o = []
    for t, cs in C:
        o.append(f'<div class="gk"><div class="gs">{iso(t)}</div>')
        for k, (n, c) in enumerate(numbers(cs)):
            two = len(c["f"]) > 1; fg = f'<div class="fg">{"".join(c["f"])}</div>' if c["f"] else ""
            b = f'<div class="gt">{iso(c["t"])}</div>' + (f'<ul class="gl">{"".join(f"<li>{iso(x)}</li>" for x in c["l"])}</ul>' if c["l"] else "")
            if c["q"]: b += f'<div class="gq"><i>«{iso(c["q"][0])}»</i><b>{iso(c["q"][1])}{"، " + iso(c["q"][2]) if c["q"][2] else ""}</b></div>'
            if c["h"]: b += f'<div class="gh">🕰️ {iso(re.sub(r" ?.E[0-9]+.", "", c["h"]))}</div> '
            if c["w"]: b += f'<div class="gw">⛔ {iso(re.sub(r" ?.E[0-9]+.", "", c["w"]))}</div>'
            p = c["p"] + " " + " ".join(re.findall(r"\[E\d+\]", c["h"] + c["w"]))
            if p.strip(): b += f'<div class="gf">{iso0(onscreen(p.strip()))}</div>'
            o.append(f'<div class="gc{" two" if two else "" if fg else " nf"}"><div class="gn{"" if n else " p"}">{n or "+"}</div><div>{b}</div>{fg}</div>' + ("</div>" if k == 0 else ""))
    return "".join(o)
def ladder(C, iso0):
    """the whole episode on its first page: only the numbered headlines"""
    iso = lambda x: iso0(ltr(x)); return '<div class="lad">' + "".join(f"<h4>{iso(t)}</h4>" + "".join(f"<div><b>{n or '+'}</b> {iso(c['t'])}</div>" for n, c in numbers(cs)) for t, cs in C) + "</div>"
