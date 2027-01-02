"""Aly's edits as numbered PDFs. The only source = section S6 of ../review_scripts_notes.md (his words, the numbered list "note.item | episode | what", wording, sources).
python record/edits.py = check + build ../08_التعديلات/ (~20 s) | … new = only «التعديلات_الجديدة» (notes after CLOSED, ~5 s) | … check = numbers only | … open = what is still not done | … show 22 51 = these notes as text (the notes file is 240 KB: never read it whole)
python record/edits.py add "5 (الشرط الأول)" "كلامه بالحرف" "هيتعمل إيه" "6: هيتعمل إيه في الحلقة 6"   = writes a new note in its 3 places (row, items, wording) with the next number. A rule for all = "عام (الـ 30)"
then … how 51 "- «الجملة الجديدة.» ⟦اللي على الشاشة⟧" "- …" = its wording (again = replaces it) | … src 51 "المعلومة" "https://… (E323)" "the exact sentence" | … vid 51 <youtube id> <second> "what to watch" | after he says «نفذ»: … go 51 52 | after looking at the page in the PDF: … done 51.1 "الحلقة 5 ص 4"
Status of a note: «مستني «نفذ»» → «✔ نفذ». Items: [ ] = not done yet · [h] = only he can do it (hand test, screenshot) · [x] = done, needs ✓ + page in the line · [-] = cancelled by Aly, needs «اتلغت» in the line"""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding="utf8")
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from edits_pics import PICS
from build import iso, FONTS, CSS, GROUPS, E, host
OUT, MD = os.path.join(H, "..", "08_التعديلات"), os.path.join(H, "../review_scripts_notes.md")
CLOSED = 178     # notes 1-178 are executed (128-167: 1 Jan 2027, 168-178: 2 Jan); later notes also get their own small PDF:
NEW = "التعديلات_الجديدة"
T = open(MD, encoding="utf8").read(); T = T[T.index("\n## S6"):]
cells = lambda l: [c.strip() for c in l.strip().strip("|").split(" | ")]

NOTES = {int(c[0]): dict(place=c[1], say=" | ".join(c[2:-1]), st=c[-1]) for c in map(cells, re.findall(r"(?m)^\| \d+ \|.*$", T[:T.index("### قايمة التنفيذ")]))}
ITEMS = [dict(n=int(a), k=int(b), ep=e.strip(), what=w.strip(), done=x == "x", off=x == "-", hand=x == "h") for x, a, b, e, w in re.findall(r"(?m)^- \[( |x|-|h)\] (\d+)\.(\d+) \| ([^|]+) \| (.+)$", T)]
SRC = [dict(n=int(c[0]), what=c[1], link=c[2], q=c[3]) for c in map(cells, re.findall(r"(?m)^\| \d+ \|.*$", T[T.index("**المصادر (النص"):]))]
VID = [(int(n), v, int(s), w) for n, v, s, w in re.findall(r"(?m)^- \[v\] (\d+) \| (\S+) \| (\d+) \| (.+)$", T)]
WAIT = {n for n, x in NOTES.items() if x["st"].startswith("مستني")}     # written down, but he has not said «نفذ» yet
free = lambda i: not (i["done"] or i["off"] or i["hand"])     # still to do
HOW, ORDER, cur = {}, {}, None      # wording blocks by note number, new order by episode
for l in T[T.index("### اقتراحات لصفوف S6"):T.index("**الفيديوهات (")].split("\n")[1:]:
    m = re.match(r"\*\*(إضافة على )?صف (\d+)(?: و (\d+))?", l)
    if l.startswith("**ترتيب"): cur = [ORDER.setdefault(int(re.search(r"\d+", l).group()), [])]
    elif m: cur = [HOW.setdefault(int(x), []) for x in m.groups()[1:] if x]
    if cur and l.strip() and l.strip() != "---": [c.append(l) for c in cur]

def check():
    bad = []
    if sorted(NOTES) != list(range(1, len(NOTES) + 1)): bad.append("note numbers have a gap")
    for n, x in NOTES.items():
        ks = [i["k"] for i in ITEMS if i["n"] == n]
        if ks != list(range(1, len(ks) + 1)) or not ks: bad.append(f"note {n}: items {ks}")
        if not x["place"].startswith("عام") and n not in HOW: bad.append(f"note {n}: no wording")
    bad += [f"item {i['n']}.{i['k']}: no such note" for i in ITEMS if i["n"] not in NOTES]
    bad += [f"item {i['n']}.{i['k']}: [x] without ✓ and its place" for i in ITEMS if i["done"] and "✓" not in i["what"]]
    bad += [f"item {i['n']}.{i['k']}: [x] but he has not said «نفذ» on note {i['n']}" for i in ITEMS if i["done"] and i["n"] in WAIT]
    bad += [f"item {i['n']}.{i['k']}: [-] without his decision (اتلغت)" for i in ITEMS if i["off"] and "اتلغت" not in i["what"]]
    raw = len(re.findall(r"(?m)^- \[", T)) - len(VID)
    if raw != len(ITEMS): bad.append(f"{raw - len(ITEMS)} list lines not readable")
    print(f"notes {len(NOTES)} · items {len(ITEMS)} · done {sum(i['done'] for i in ITEMS)} · by his hand {sum(i['hand'] for i in ITEMS)} · cancelled {sum(i['off'] for i in ITEMS)} · open {sum(map(free, ITEMS))} · sources {len(SRC)}"); print("\n".join(bad) or "numbers: clean"); return not bad

def add(place, say, *todo):
    """a new note goes into the file at once: its row, its numbered items and an empty wording block"""
    assert re.match(r"(\d+|عام)", place), "the place starts with the episode number, or with عام"
    n, ep, one = len(NOTES) + 1, re.match(r"\d+|عام", place).group(), lambda s: " / ".join(x.strip() for x in s.replace("|", "/").splitlines() if x.strip())
    its = [re.match(r"(?:(\d+|عام): )?(.+)", one(i)).groups() for i in todo or ["لسه متكتبش هيتعمل إيه بالظبط"]]
    new = [("\n\n### قايمة التنفيذ", f"\n| {n} | {one(place)} | «{one(say)}» | مستني «نفذ» |"), ("\n\n### اقتراحات لصفوف S6", "".join(f"\n- [ ] {n}.{k} | {e or ep} | {w}" for k, (e, w) in enumerate(its, 1)))]
    if ep != "عام": new.append(("\n**الفيديوهات (", f"\n**صف {n} ({m.group(1) if (m := re.search(r'[(](.+)[)]', one(place))) else 'الحلقة ' + ep}):** لسه\n"))
    save([(before, x + before) for before, x in new]); print(f"note {n} is in the file: " + " ".join(f"{n}.{k}" for k in range(1, len(its) + 1)), flush=True)
def how(n, *lines): save([("\n".join(HOW[int(n)]), "\n".join([re.match(r"\*\*.*?\*\*", HOW[int(n)][0]).group(), *lines]))])
def src_(n, what, link, q): save([(T, T.rstrip("\n") + f'\n| {n} | {what} | {link} | "{q}" |\n')])
def vid(n, i, s, w): save([(x := "\n\n**المصادر (النص", f"\n- [v] {n} | {i} | {s} | {w}{x}")])
def go(*ns): save([(x := re.search(rf"(?m)^\| {n} \|.*\| مستني «نفذ» \|$", T).group(), x.replace("| مستني «نفذ» |", "| ✔ نفذ |")) for n in ns])
def done(item, page): save([(x := re.search(rf"(?m)^- \[[ h]\] {re.escape(item)} \|.*$", T).group(), "- [x]" + x[5:] + f" ✓ {page}")])
def save(changes):
    """section S6 with these exact changes, each found once; same line endings, through a temporary file"""
    raw, s = open(MD, "rb").read(), T
    for old, new in changes: assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
    with open(MD + ".tmp", "w", encoding="utf8", newline="\r\n" if b"\r\n" in raw else "\n") as f: f.write(raw.decode("utf8").replace("\r\n", "\n")[:-len(T)] + s)
    os.replace(MD + ".tmp", MD)
def show(n):
    print(f"\n##### {n} | {NOTES[n]['place']} | {NOTES[n]['st']}", NOTES[n]["say"], *(f"[{'x' if i['done'] else '-' if i['off'] else 'h' if i['hand'] else ' '}] {n}.{i['k']} | {i['ep']} | {i['what']}" for i in ITEMS if i["n"] == n),
          *HOW.get(n, []), *(f"▶ {v} {s}s {w}" for m, v, s, w in VID if m == n), *(f"{s['what']} | {s['link']} | {s['q']}" for s in SRC if s["n"] == n), sep="\n")

CLEAN = [("Monnier, Petit & Tardy", "Monnier و Petit و Tardy"), ("Takács", "Takacs"), ("Blažek", "Blazek"), (r"`record/pages\.py`", "دليل التسجيل"), (r"`E:/root/FCI-H[^`]*`", "ملفك في فولدر الكلية"), (r"\bصف (?=\d)", "ملاحظة ")]
def txt(s):
    for a, b in CLEAN: s = re.sub(a, b, s)
    s = re.sub(r"https?://[^\s|)،]+", lambda m: f"<a href='{m.group(0)}'>{host(m.group(0))}</a>", s)
    s = re.sub(r"⟦(.+?)⟧", lambda m: f"<span class='vis'>على الشاشة: {m.group(1)}</span>", s)
    return re.sub(r"[\U00013000-\U0001342F]+", lambda m: f"<span class='eg1'>{m.group()}</span>", iso(s))
def wording(ls):
    o, tb = [], []
    def flush():
        if tb: o.append("<table class='tt'>" + "".join("<tr>" + "".join(f"<t{'h' if i == 0 else 'd'}>{txt(c)}</t{'h' if i == 0 else 'd'}>" for c in cells(r)) + "</tr>" for i, r in enumerate(tb) if "---" not in r) + "</table>"); tb.clear()
    for l in ls:
        if l.startswith("|"): tb.append(l); continue
        flush(); m = re.match(r"(\d+)\. (.+)", l)
        if m: o.append(f"<div class='li'><i>{m.group(1)}</i><div>{txt(m.group(2))}</div></div>")
        elif l.startswith("- ⚠") or l.startswith("- **⚠"): o.append(f"<div class='wn'>{txt(l[2:].replace('⚠', '').strip())}</div>")
        elif l.startswith("- ") and "⟦" in l: o.append(f"<div class='li'><i></i><div>{txt(l[2:])}</div></div>")
        elif l.startswith("- "): o.append(f"<div class='bl'>{txt(l[2:])}</div>")
        else: o.append(f"<div class='pr'>{txt(re.sub(r'^(\*\*(?:إضافة على )?صف [^*]*\*\*):?', '', l.strip()).strip(' :'))}</div>")
    flush(); return "".join(o).replace("<div class='pr'></div>", "")
def src(s):
    ln = re.sub(r"\bE\d+\b", lambda m: E.get(m.group(), m.group()), (lambda l: re.sub(r" ?\(E\d+\)|\bE\d+: ?(?=http)", "", l) if "http" in l else l)(re.sub(r" ?\(?موجود\)?", "", s["link"])).replace("(E", " E"))
    return f"<div class='sr'><b>{txt(s['what'])}</b> <span>{txt(ln)}</span><q dir='auto'>{s['q'].replace('&', '&amp;').strip(chr(34)).replace('" · "', ' · ')}</q></div>"
def todo(it, ep=False):
    return "".join(f"<div class='td{' ok' if i['done'] else ' off' if i['off'] else ' hd' if i['hand'] else ' wt'}'><u></u><b>{i['n']}.{i['k']}</b><span>{(f'<em>حلقة {i[chr(101) + chr(112)]}</em> ' if ep and i['ep'] != 'عام' else '') + ('<em class=hb>بإيدك</em> ' if i['hand'] else '' if i['done'] or i['off'] else f"<em class=wb>{'مستني «نفذ»' if i['n'] in WAIT else 'لسه'}</em> ") + txt(i['what'])}</span></div>" for i in it)
def vids(n):
    v = [f"<div class='sr' style='font-size:10.6pt'>" + (f"<a href='https://www.youtube.com/watch?v={i}&t={s}s'>▶ {txt(w)}</a>" if i != "-" else f"✘ {txt(w)}") + "</div>" for m, i, s, w in VID if m == n]
    return f"<span class='lb'>الفيديوهات</span>{''.join(v)}" if v else ""
def where(p): return re.sub(r"^(\d+) \((.+)\)$", r"الحلقة \1: \2", p) if " " in p else f"الحلقة {p}"
def card(n, it=None):
    x, s = NOTES[n], [r for r in SRC if r["n"] == n]; it = it or [i for i in ITEMS if i["n"] == n]; gen = x["place"].startswith("عام")
    return f"""<div class="cd"><div class="ch"><b>{n}</b><h3>{txt(where(x['place']))}</h3></div><div class="say"><span class="lb">كلامك</span>{txt(x['say'])}</div>
<span class="lb">{'هيتعمل' if n in WAIT else 'اتعمل'} إيه</span>{todo(it, True)}{f'<span class="lb">الصيغة</span>{PICS.get(n, chr(32))}{wording(HOW[n])}' if n in HOW else ''}{vids(n)}{f'<span class="lb">المصادر</span>{"".join(map(src, s))}' if s else ''}</div>"""

CSS2 = """body{font-size:12pt}section{break-after:page}.cv h1{font-size:27pt}.cv>p{margin:2px 0 10px}a{color:#1D5FC2;text-decoration:none}bdi,q{overflow-wrap:anywhere}
.cd{margin:0 0 20px;padding-top:12px;border-top:3px solid var(--c)}.ch{display:flex;gap:10px;align-items:center;break-after:avoid}.ch>b,.nn{flex:none;min-width:38px;height:38px;border-radius:19px;padding:0 6px;background:var(--c);color:#fff;font:800 15pt/38px 'Nunito';text-align:center}
.ch h3{font-size:14pt;font-weight:800;color:var(--c);line-height:1.3}.say{background:#F4F6FA;border-radius:12px;padding:7px 14px;margin:7px 0 8px;break-inside:avoid}.lb{margin-top:7px;break-after:avoid}
.td{display:flex;gap:9px;align-items:baseline;padding:2.5px 0;break-inside:avoid;line-height:1.4}.td u{flex:none;width:13px;height:13px;border:2px solid var(--c);border-radius:4px;transform:translateY(2px)}.td.ok u{background:var(--c)}.td.ok span{color:#6A7486}
.td.hd u{border-color:#E08A00;background:#FFE2AE}.td.wt u{border-color:#C9184A}.td em.hb{background:#FFE2AE;color:#6B4200}.td em.wb{background:#FFD9E2;color:#8E1035}.td.off span{color:#8A94A6;text-decoration:line-through}.td.off u{border-style:dashed;border-color:#8A94A6}.td>b{flex:none;min-width:42px;font:800 11pt 'Nunito';color:var(--c)}.td em{font-style:normal;font-size:10pt;background:#EEF1F6;border-radius:6px;padding:0 6px}
.li{display:flex;gap:9px;padding:4px 0;break-inside:avoid}.li i{flex:none;font:700 10pt/22px 'Nunito';color:#7A8598;min-width:16px}.li>div,.td span,.bl,.pr{min-width:0}.vis{display:block;color:#5A667C;font-size:10.4pt;line-height:1.45}
.bl{font-size:11pt;color:#3A465C;padding:2px 12px 2px 0;margin:2px 0;border-inline-start:3px solid #DDE2EA;padding-inline-start:10px;break-inside:avoid}.wn{background:#FFF3D6;border-radius:9px;padding:4px 12px;margin:4px 0;font-size:11pt;break-inside:avoid}.pr{padding:3px 0}.pr:has(+.li){break-after:avoid}
.tt th,.tt td{font-size:10.8pt;padding:4px 7px}.tt tr{break-inside:avoid}.eg1{font-family:'Segoe UI Historic';font-size:15pt;line-height:1;unicode-bidi:isolate;direction:ltr}.sr{font-size:9.6pt;line-height:1.4;padding:3px 0;border-bottom:1px solid #E6EAF0;break-inside:avoid}.sr q{display:block;color:#5A667C;quotes:none}
.all td{font-size:11pt;padding:5px 7px;line-height:1.4}.all tr{break-inside:avoid}.all th{font-size:11pt}.od .li{font-size:12.6pt;padding:2.5px 0}.od .li i{color:var(--c);font-weight:800;font-size:12pt}.g2{columns:2;column-gap:26px}.g2 .td{font-size:10.8pt}.eg{margin:12px 0 2px;color:var(--c);font-weight:800;font-size:13.5pt;break-after:avoid;column-span:none}"""

def pdf(name, body):
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader
    os.makedirs(OUT, exist_ok=True); out = os.path.abspath(os.path.join(OUT, name + ".pdf")); f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf8")
    f.write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{name}</title>{FONTS}<style>{CSS}{CSS2}</style></head><body>{body}</body></html>'); f.close()
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge"); p = b.new_page(viewport={"width": 695, "height": 1000}); p.goto("file:///" + f.name.replace("\\", "/"))
        for _ in range(3):   # the font comes from the net: try again, and stop instead of printing with another font
            n = p.evaluate("""async()=>{let k=0;for(const [f,t] of [['Baloo Bhaijaan 2','ابج'],['Nunito','123']])for(const w of [400,700,800])k+=(await document.fonts.load(w+' 12pt "'+f+'"',t).catch(()=>[])).length;await document.fonts.ready;return k}""")
            if n >= 6: break
            p.wait_for_timeout(3000); p.reload()
        assert n >= 6, f"fonts not loaded ({n}): check the internet and run again"
        p.emulate_media(media="print")
        wide = p.evaluate("()=>{const r=document.body.getBoundingClientRect();return [...document.querySelectorAll('body *')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&(q.left<r.left-1||q.right>r.right+1)}).map(e=>e.className+': '+e.textContent.slice(0,40)).slice(0,5)}")
        p.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>",
              footer_template='<div style="width:100%;text-align:center;font-size:8pt;color:#667"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'); b.close()
    os.unlink(f.name); print(name, len(PdfReader(out).pages), "pages", "· overflow:" + str(wide) if wide else "· no overflow")

col = lambda e: next(g[3] for g in GROUPS if g[1] <= e <= g[2])
def main(only_new=False):
    J, new = [], [n for n in NOTES if n > CLOSED]; put = lambda *a: J.append(a)
    main_ep = lambda n: 0 if NOTES[n]["place"].startswith("عام") else int(m.group()) if (m := re.search(r"\d+", NOTES[n]["place"])) else 0
    ep_items = lambda e: [i for i in ITEMS if i["ep"] == str(e)]
    eps = sorted({int(i["ep"]) for i in ITEMS if i["ep"].isdigit()}); own = {e: [n for n in NOTES if main_ep(n) == e] for e in eps}
    lost = [n for n in NOTES if n in HOW and main_ep(n) and main_ep(n) not in own]; assert not lost, f"notes {lost} have wording but no PDF shows them"
    big = [e for e in eps if len(own[e]) > 1]; small = [e for e in eps if e not in big]; done = sum(i["done"] for i in ITEMS)
    row = lambda n, x: f"<tr><td><b>{n}</b></td><td>{txt(where(x['place']))}</td><td>{txt(x['say'])}</td><td style='white-space:nowrap'>{sum(i['done'] for i in ITEMS if i['n'] == n)} من {sum(i['n'] == n for i in ITEMS)}</td></tr>"
    by = "".join(f"<div class='eg'>{t}</div>{todo(it)}" for t, it in [(f"الحلقة {e}", ep_items(e)) for e in eps] + [("عام، ومراجعة الآخر", ep_items("عام"))])
    if new: put(NEW, f"""<section class="cv" style="--c:#15294B"><h1>التعديلات الجديدة</h1><p>من رقم {new[0]} لرقم {new[-1]}. مستني «نفذ»: {sum(n in WAIT for n in new)} ملاحظات، فيهم {sum(free(i) and i['n'] in WAIT and i['n'] in new for i in ITEMS)} حاجة. خلصوا: {sum(not any(free(i) for i in ITEMS if i['n'] == n) for n in new)}.</p>{"".join(card(n) for n in new)}</section>""")
    put("00_كل_التعديلات_بالأرقام", f"""<section class="cv" style="--c:#15294B"><h1>كل التعديلات بالأرقام</h1><p>{len(NOTES)} ملاحظة قلتها، متكسرين لـ {len(ITEMS)} حاجة للتنفيذ. اتنفذ منهم: {done}. بإيدك انت (تجارب وصورة): {sum(i['hand'] for i in ITEMS)}. لسه متعملش: {sum(free(i) and i['n'] not in WAIT for i in ITEMS)}. اتلغى بقرارك: {sum(i['off'] for i in ITEMS)}. من 1 لـ {CLOSED} قلت عليهم «نفذ» يوم 24 ديسمبر.{f" ومستني «نفذ» على: {' و '.join(map(str, sorted(WAIT)))}." if WAIT else ""}</p>
<table class="all"><tr><th>رقم</th><th>المكان</th><th>كلامك</th><th>اتنفذ</th></tr>{"".join(row(n, x) for n, x in NOTES.items())}</table></section>
<section style="--c:#15294B"><h2>قايمة التنفيذ</h2><p>كل مربع حاجة واحدة. الرقم الأول رقم ملاحظتك. وبعد ✓ مكانها في الـ PDF.</p><div class="g2">{by}</div></section>""")
    for e in big:
        o = f"<span class='lb'>ترتيب الحلقة الجديد (الأرقام بين القوسين = أرقام الملاحظات)</span><div class='od'>{wording(ORDER[e][1:])}</div>" if e in ORDER else ""
        put(f"تعديلات_الحلقة_{e:02d}", f"""<section class="cv" style="--c:{col(e)}"><h1>تعديلات الحلقة {e}</h1><p>{len(own[e])} ملاحظة، و {len(ep_items(e))} حاجة في الحلقة دي. اتنفذ منهم: {sum(i['done'] for i in ep_items(e))}. بإيدك: {sum(i['hand'] for i in ep_items(e))}.</p>{o}{"</section><section style='--c:" + col(e) + "'>" if o else ""}{"".join(card(n) for n in own[e])}</section>""")
    put("تعديلات_باقي_الحلقات", f"""<section class="cv" style="--c:#15294B"><h1>تعديلات باقي الحلقات</h1><p>حلقات فيها تعديل صغير، علشان تفضل ماشية مع اللي اتغير في 1 و 2.</p>{"".join(f"<div style='--c:{col(e)}'><div class='eg'>الحلقة {e}</div>{todo(ep_items(e))}</div>" for e in small)}
<div class='eg'>قواعد عامة، ومراجعة الآخر</div>{todo(ep_items("عام"))}</section>""" + "".join(f"<section style='--c:{col(e)}'>{''.join(card(n) for n in own[e])}</section>" for e in small if own[e]) + "".join(f"<section style='--c:#15294B'>{card(n)}</section>" for n in NOTES if not main_ep(n) and n in HOW))
    with ThreadPoolExecutor(3) as x: list(x.map(lambda a: pdf(*a), [j for j in J if not only_new or j[0] == NEW]))
    if only_new and not new: print(f"no notes after {CLOSED}")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and (f := dict(add=add, how=how, src=src_, vid=vid, go=go, done=done).get(a[0])): f(*a[1:]); sys.exit(subprocess.run([sys.executable, __file__, "check"]).returncode)
    ok = check()
    if "open" in a:
        for t, f in (("WAITING FOR «نفذ»", lambda i: free(i) and i["n"] in WAIT), ("NOT DONE YET", lambda i: free(i) and i["n"] not in WAIT), ("BY HIS HAND", lambda i: i["hand"])): print(t, *(f"{i['n']}.{i['k']} | {i['ep']} | {i['what']}" for i in ITEMS if f(i)), sep="\n")
    if a[:1] == ["show"]: [show(int(n)) for n in a[1:]]
    if not a or a == ["new"]: assert ok, "fix the numbers first"; main(bool(a))
