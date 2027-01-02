"""Small files Aly records from: 05 = one easy page per episode (pages.py) · 06_السكريبتات/الحلقة_NN.pdf = full script with drawings + experiment videos (epNN.py) · 07 = map of the 30 (map30.py).
python build.py = everything | python build.py 2 3 = these scripts only | python build.py pages | python build.py map"""
import glob, importlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf8")
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from pages import P, GROUPS
import risk, instead
import card as gcard
E = {r["id"]: r["url"] for r in json.load(open(os.path.join(H, "../research/evidence.json"), encoding="utf8"))}
LAT = re.compile(r"(?<![&#\w])[+−]?[A-Za-zÀ-ÿ0-9](?:[A-Za-zÀ-ÿ0-9 +\-−=×÷/µΩ%'’_→>]|[.,:](?=[A-Za-z0-9]))*[A-Za-z0-9%Ω]|(?<![&#\w])[+−]?[A-Za-z0-9](?![\w;])")
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@400;500;700;800&family=Nunito:wght@400;700;800&display=block" rel="stylesheet">'

def iso(t):
    t = t.replace("&", "&amp;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"`(.+?)`", r'<code dir="ltr">\1</code>', t)
    out, code = [], 0
    for p in re.split(r"(<[^>]+>)", t):
        if p.startswith("<"): code += p.startswith("<code") - p.startswith("</code"); out.append(p)
        else: out.append(p if code else LAT.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', p))
    return re.sub(r"(^|[\s«>])و (?=<bdi)", r"\1و&nbsp;", "".join(out))   # «و 5» never splits at the end of a line

def host(u): return re.sub(r"^www\.", "", u.split("/")[2])
def links(x):
    a = [f'<a href="https://www.youtube.com/watch?v={x["vid"][0]}">▶ {iso(x["vid"][1])}</a>'] if x["vid"] else []
    a += [f'<a href="{E[s]}">مصدر: <bdi dir="ltr">{host(E[s])}</bdi>{" (%d)" % (i + 1) if len(x["src"]) > 1 else ""}</a>' for i, s in enumerate(x["src"])]
    return f'<div class="ln">{"".join(a)}</div>' if a else ""

CSS = """
@page{size:A4;margin:13mm 13mm 15mm}*{box-sizing:border-box}body{margin:0;font:400 12.6pt/1.5 'Baloo Bhaijaan 2','Nunito',sans-serif;color:#1C2433;background:#fff}
section{break-after:page}section:last-child{break-after:auto}h1,h2,h3,p{margin:0}b{font-weight:700}code{font:700 .95em 'Nunito';background:#EEF1F6;border-radius:5px;padding:0 5px}
.hd{display:flex;align-items:center;gap:14px;margin-bottom:12px}.no{flex:none;width:58px;height:58px;border-radius:50%;background:var(--c);color:#fff;font:800 24pt/58px 'Nunito';text-align:center}
.hd h2{font-weight:800;font-size:21pt;line-height:1.25;color:var(--c)}
.lb{display:block;font-weight:800;font-size:12pt;color:var(--c);margin-bottom:1px}
.idea{background:#F4F6FA;border-radius:14px;padding:10px 16px;font-size:14pt;line-height:1.55;margin-bottom:10px}
.what{padding:0 16px;margin-bottom:12px}.ln{display:flex;flex-wrap:wrap;gap:3px 18px;font-size:10pt;margin-top:2px}.ln a{color:#1D5FC2;text-decoration:none}
table{width:100%;border-collapse:collapse;margin-bottom:10px}th{text-align:start;font-weight:800;font-size:12pt;color:var(--c);border-bottom:2.5px solid var(--c);padding:0 8px 2px}
td{padding:5px 8px;border-bottom:1px solid #DDE2EA;vertical-align:top}td.v{width:38%;color:#4A566B;font-size:11.4pt}
.g{display:grid;grid-template-columns:1fr 1fr;gap:9px 22px}.g>div{min-width:0}.w{display:grid;grid-template-columns:1fr;gap:0}.w span b{color:var(--c)}
.reel{border:2.5px solid var(--c);border-radius:14px;padding:7px 14px}.nt{background:#FFF3D6;border-radius:10px;padding:5px 14px;margin-top:9px;font-size:11.6pt}
.cv h1{font-weight:800;font-size:31pt;line-height:1.2;color:#15294B}.cv>p{font-size:14pt;margin:4px 0 14px}.st{counter-reset:s;margin:0 0 16px;padding:0;list-style:none}
.st li{counter-increment:s;display:flex;gap:12px;font-size:14pt;padding:4px 0}.st li:before{content:counter(s);flex:none;width:30px;height:30px;border-radius:50%;background:#15294B;color:#fff;font:800 13pt/30px 'Nunito';text-align:center}
.who{display:block;margin-top:3px;font-size:10.4pt;line-height:1.4;color:#6B4200;background:#FFF3D6;border-radius:7px;padding:1px 9px;width:fit-content}
.gr{break-inside:avoid;margin-bottom:9px}.gr h3{color:var(--c);font-weight:800;font-size:13.5pt}.gr div{display:grid;grid-template-columns:1fr 1fr;gap:0 22px;font-size:12pt}
.sc h3{color:var(--c);font-weight:800;font-size:15pt;margin:0 0 2px;padding-top:12px;break-after:avoid}.sc tr{break-inside:avoid}.sc td{padding:6px 8px;font-size:15pt;line-height:1.5}.e{color:#1D5FC2;text-decoration:none;font-size:9pt;white-space:nowrap}.sc td.v{width:37%;font-size:11pt;line-height:1.45;padding-top:9px}
.d{display:block;width:100%;height:auto;max-height:122px;font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif;margin:0 0 3px}.d text{font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif}
.cx{display:grid;gap:5px;margin-bottom:12px}.cx div{background:#F4F6FA;border-radius:12px;padding:6px 14px;font-size:12.6pt}.cx b.k{color:var(--c)}
.gm{background:#EAF6EE;border-radius:12px;padding:7px 14px;margin-top:9px!important;font-size:12.4pt}.ty{border:2px solid #DDE2EA;border-radius:14px;padding:7px 14px;margin-bottom:8px;break-inside:avoid;font-size:12.4pt}.ty .ln{font-size:11.4pt}.ty .wr{font-weight:700}.ty.r .wr{color:#B3261E}
.rk{border-radius:9px;padding:5px 11px 6px;margin:0 0 6px;font-size:11.4pt;line-height:1.45;color:#fff}.rk span{display:block}.rk .rt{display:block;font-size:14pt;font-weight:800}.rk.r{background:#C8102E}.rk.lv-y{background:#FFF3C4;color:#3A2A00}.rk.lv-g{background:#DDF3E4;color:#0B5A2E}.rk.s{padding:1px 11px}.rk.s .rt{font-size:11.4pt}
tr.r>td{background:#FFECEE}tr.r>td:first-child{border-inline-start:9px solid #C8102E}.ty.r{border:4px solid #C8102E;background:#FFF5F6}.ty.lv-g{border-color:#8FD3A8}
.top{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;border:3px solid #C8102E;border-radius:13px;padding:7px 13px;margin:0 0 11px;font-size:13pt}.top span{border-radius:9px;padding:2px 11px;font-weight:800}.top .r{background:#C8102E;color:#fff}.top .y{background:#FFD23F;color:#3A2A00}
.cl{color:#C8102E;font-weight:800;text-decoration:none}.clt td{font-size:11.6pt!important;padding:4px 7px!important;line-height:1.4!important}.clt td a{color:#C8102E;font-weight:800;text-decoration:none}.clt td:nth-child(2),.clt td:nth-child(3){white-space:nowrap}.tipv{background:#FFF3D6;border-radius:10px;padding:5px 13px;font-size:12pt;margin:3px 0 6px}.tipd{background:#F4F6FA;border-radius:10px;padding:5px 13px;font-size:11.6pt;margin:6px 0}.sc td.v code{display:inline-block;max-width:100%}.sr{columns:2;column-gap:26px}.s3{columns:3;column-gap:16px}.s3 .ln{font-size:8.2pt!important;gap:0 6px!important;line-height:1.32!important}.sr .ln{break-inside:avoid;gap:0 10px;font-size:9.4pt;margin-top:1px;line-height:1.4}
""" + gcard.CSS + """"""

def page(n):
    x = P[n]; c = next(g[3] for g in GROUPS if g[1] <= n <= g[2])
    words = "".join(f"<span><b>{iso(a)}</b>: {iso(b)}</span>" for a, b in x["words"])
    end = f"<div><span class='lb'>آخر جملة</span>{iso(x['end'])}</div>" + (f"<div><span class='lb'>أسئلة لبعدين</span>{iso(x['later'])}</div>" if x["later"] else "<div></div>")
    return f"""<section style="--c:{c}"><div class="hd"><div class="no">{n}</div><h2>{iso(x['t'])}</h2></div>
<div class="idea"><span class="lb">افهمها الأول</span>{iso(x['idea'])}</div>
<div class="what"><span class="lb">هو إيه أصلا؟</span>{iso(x['what'])}{links(x)}</div>
<div class="g"><div><span class="lb">محتاج</span>{iso(x['need'])}</div><div class="w"><span class="lb">الكلام الإنجليزي</span>{words}</div>{end}</div>
<div class="reel" style="margin-top:10px"><span class="lb">الريل</span><b>أول لقطة:</b> {iso(x['reel'][0])}<br><b>أول جملة، مكتوبة على الشاشة:</b> {iso(x['reel'][1])}</div>
{f'<div class="nt"><b>خد بالك:</b> {iso(x["note"])}</div>' if x['note'] else ''}</section>"""

def cover():
    g = "".join(f'<div class="gr" style="--c:{c}"><h3>{iso(t)}</h3><div>' + "".join(f"<span><b>{n}.</b> {iso(P[n]['t'])}</span>" for n in range(a, b + 1)) + "</div></div>" for t, a, b, c in GROUPS)
    return f"""<section class="cv" style="--c:#15294B"><h1>دليل التسجيل</h1><p>كومبيوتر من الصفر. كل حلقة في صفحة واحدة. افتح صفحة حلقة النهارده بس، وسيب الباقي.</p>
<ol class="st"><li><span>اقرا <b>«افهمها الأول»</b> لحد ما تقدر تحكيها لصاحبك من غير ما تبص.</span></li><li><span>افتح لينكات الفيديوهات مرة، واعرف هتوقّف كل واحد فين.</span></li>
<li><span>سجّل شاشة الكومبيوتر، لو الحلقة فيها برنامج.</span></li><li><span>سجّل وانت باصص على <b>كروت السكريبت</b> (06): الصورة والعنوان بس، والكلام كلامك انت. غلطت؟ اسكت ثانيتين وعيد الجملة.</span></li><li><span>الريل بيتقص من نفس التصوير ونفس الصوت. مفيش تسجيل زيادة.</span></li></ol>{g}</section>"""

CLIP = {}   # the clips of the episode being built: name -> row of instead.V
def clip(m):   # [▶name] in a picture = the link to the clip, with its seconds
    v = CLIP[m[1]]; return f'<a class="cl" href="https://www.youtube.com/watch?v={v[3]}&t={instead.s(v[4])}s">▶ {m[1]} <bdi dir="ltr" style="white-space:nowrap">{v[4]}–{v[5]}</bdi></a>'
def onscreen(t):
    t = re.sub(r"\[▶([^\]]+)\]", clip, t); seen = {}; t = re.sub(r" ?\[(E\d+)\]", lambda m: m[0] if seen.setdefault(E[m[1]], m[1]) == m[1] else "", t)   # the same page twice = written once
    return re.sub(r" ?\[(E\d+)\]", lambda m: f' <a class="e" href="{E[m[1]]}">مصدر: {host(E[m[1]])}</a>', t)   # [E123] in a picture = the source written small on screen
WHO = re.compile(r" ?\{([^:{}]+): ([^{}]+)\}")   # {القائل: name, book} in a picture = who said it, small under the sentence, so Aly can name them while reading (never on screen, never spoken unless he wants)
def who(t):
    assert "{" not in WHO.sub("", t), "speaker without a label: " + t
    return "".join(f'<span class="who"><b>{iso(l)}:</b> {iso(w)}</span>' for l, w in WHO.findall(t))
def warn(K, bad, plan, lv):
    if lv != "r": return f'<div class="rk lv-{lv} s"><b class="rt">{risk.TAG[lv]}</b><span><b>لو عاندت معاك:</b> {iso(plan)}</span></div>'
    return f'<div class="rk {lv}"><b class="rt">{risk.TAG[lv]}</b><span><b>ممكن يحصل:</b> {iso(bad)}</span><span><b>ساعتها:</b> {iso(plan)}</span></div>'
def mark(say, R):   # the experiment's first line carries the whole warning, its other lines only the coloured edge + the tag
    for lv, t, K, bad, plan in R:
        if lv != "r": continue
        if K[0] in say: return lv, warn(K, bad, plan, lv)
        if any(k in say for k in K[1:]): return lv, f'<div class="rk {lv} s"><b class="rt">⚠️ لسه نفس التجربة: {iso(t)}</b></div>'
    return "", ""
def rows(r, R=()): return "".join(f"<tr class='{mark(x[0], R)[0]}'><td>{mark(x[0], R)[1]}{iso(x[0])}{who(x[1])}</td><td class='v'>{x[2] if len(x) > 2 else ''}{iso(onscreen(WHO.sub('', x[1])))}</td></tr>" for x in r)
def yt(v, t): return f'<a href="https://www.youtube.com/watch?v={v}">▶ {iso(t)}</a>'
def promo(ep):   # PROMO = (why, plan B, what is missing): a missing part ending in "و" is joined to the link line
    link, m = "لازم لينكها العام يبقى جاهز قبل النشر", ep.PROMO[2] if len(ep.PROMO) > 2 else ""
    return m + link if m.endswith("و") else m or link

def reel(ep):
    """reel lines are picked from the episode itself, so nothing extra is recorded"""
    if hasattr(ep, "REEL_OWN"): return ep.REEL      # filmed alone: full sentences, not picked from the episode
    A = [x for _, r in ep.S for x in r]; out = []
    for k, pic in ep.REEL:
        h = [x[0] for x in A if k in x[0]]; assert len(h) == 1, (ep.N, len(h), k); out.append((h[0], pic))
    return out

HELP = {False: """<p style="font-size:12pt"><b>العمود الكبير:</b> كلامك. <b>العمود الصغير:</b> اللي على الشاشة. <b>مصدر:</b> يتكتب صغير على الشاشة مع الجملة. <b>القائل:</b> صاحب الكلام أو التجربة، لو حبيت تذكر اسمه. مش جزء من كلامك. النقط (...) يعني اسكت لحظة. أي كلمة مش شبهك غيّرها.</p>""", True: '<p style="font-size:12.4pt"><b>كل كارت خطوة:</b> بص على الصورة والعنوان، واشرحها بطريقتك. 🕰️ حصلت إمتى. <b>«»</b> مقولة وصاحبها. ▶ لقطة تشغّلها.</p>'}
def script(ep):
    n = ep.N; c = next(g[3] for g in GROUPS if g[1] <= n <= g[2]); w = ("معانا من قبل", "هنكسب النهارده", "والحلقة الجاية محتاجاه ليه")
    cx = "".join(f'<div><b class="k">{a}:</b> {iso(b)}</div>' for a, b in zip(w, ep.CTX))
    for p in risk.check(n, ep) if n > 1 else []: print("RISK", p)   # a changed line lost its experiment mark
    CLIP.clear(); CLIP.update({v[2]: v for v in instead.V if v[0] == n})
    R = risk.of(n); RT = {x[1]: x for x in R}; plain = lambda s: re.sub(r"\s*لسه متجربتش (?:بالإيد|في Photoshop)[.،:]?\s*", " ", s).strip()
    calm = lambda s: re.sub(r"[^.؟!]*جرّب[^.؟!]*قبل التصوير[^.؟!]*[.؟!]\s*", "", s).strip()   # a card that is not red never says "try it before filming"
    card = lambda t, st, vs, wr: f'<div class="ty {RT[t][0] if t in RT and RT[t][0] == "r" else "lv-" + RT[t][0] if t in RT else ""}">{warn((), RT[t][3], RT[t][4], RT[t][0]) if t in RT else ""}<b>{iso(t)}</b><br>{iso(st)}' + (f"<br><span class=wr>{iso(wr)}</span>" if wr else "") + f'<div class="ln">{"".join(yt(*v) for v in vs)}</div></div>'
    T = [(t, st, vs, plain(wr) if t in RT and RT[t][0] == "r" else calm(plain(wr)) if t in RT else wr) for t, st, vs, wr in ep.TRY]; names = [x[0] for x in T]
    T += [(x[1], "الطريقة مكتوبة في السكريبت نفسه، عند نفس العلامة.", [], "") for x in R if x[1] not in names and x[0] == "r"]
    T.sort(key=lambda x: {"r": 0}.get(RT[x[0]][0], 1) if x[0] in RT else 1)   # the ones to try first come first
    ty = "".join(card(*x) for x in T)
    order = re.findall(r"\[▶([^\]]+)\]", str(ep.S)); mine = sorted(CLIP.values(), key=lambda v: order.index(v[2]))   # in the order they are shown
    cl = "".join(f'<tr><td><a href="https://www.youtube.com/watch?v={v[3]}&t={instead.s(v[4])}s">▶ {iso(v[2])}</a></td><td><bdi dir="ltr">{v[4]} – {v[5]}</bdi></td><td><bdi dir="ltr"><b>{v[6]}</b></bdi></td><td>{iso(v[7])}</td></tr>' for v in mine)
    vt = f'<h3>الفيديوهات اللي هتشغّلها ({len(mine)})</h3><p class="tipv"><b>وقّف قبل النتيجة بثانية، واسأل: تتوقعوا إيه؟</b> اللقطات كلها من غير كلام أصحابها، واسم القناة صغير على الشاشة. سيب الصوت بس لما يكون مكتوب «سيب الصوت».</p><table class="clt"><tr><th>الفيديو</th><th>من – لـ</th><th>النتيجة عند</th><th>بيوري إيه</th></tr>{cl}</table>' if mine else ""
    dr = [t or w for t, w in instead.D.get(n, [])]; vt += f'<p class="tipd"><b>✏️ رسومات متحركة، عليّا أنا:</b> {iso(" · ".join(dr))}</p>' if dr else ""
    nr = sum(x[0] == "r" for x in R)
    top = f'<div class="top"><b>قبل ما تصوّر الحلقة دي:</b><span class="r">⚠️ {nr} {"تجربة واحدة لازم تجربها" if nr == 1 else "لازم تجربهم"} بإيدك</span></div>'.replace("⚠️ 1 تجربة", "⚠️ تجربة") if nr else ""
    G_ = hasattr(ep, "CARDS"); body = gcard.html(ep.CARDS, iso, onscreen) if G_ else "".join(f"<h3>{iso(t)}</h3><table>{rows(r, R)}</table>" for t, r in ep.S)
    G = {}   # several lines from the same page = one row: labels, then the link once
    for s, t in ep.SRC: G.setdefault(E[s], []).append(iso(t))
    src = "".join(f'<div class="ln"><span>{" · ".join(t)}</span><a href="{u}"><bdi dir="ltr">{host(u)}</bdi></a></div>' for u, t in G.items())
    gm = f'<p class="gm"><b>🎮 اللعبة:</b> {iso(ep.PROMO[0])}<br>{iso(promo(ep))}. ولو لسه: {iso(ep.PROMO[1])}.</p>' if hasattr(ep, "PROMO") else ""
    hd = lambda t: f'<div class="hd"><div class="no">{n}</div><h2>{iso(t)}</h2></div>'
    return f"""<section class="sc" style="--c:{c}">{hd(ep.T_)}{top}<div class="cx">{cx}</div>{"<h3>الحلقة كلها في صفحة</h3>" + gcard.ladder(ep.CARDS, iso) if G_ else ""}{"" if G_ else vt}{"<h3>على شاشة الكومبيوتر</h3>" + ty if ty else ""}<p style="margin-top:8px"><b>محتاج:</b> {iso(ep.NEED)}</p>{gm}</section>
<section class="sc" style="--c:{c}">{hd("السكريبت")}{HELP[G_]}{top}{body}</section>
<section class="sc" style="--c:#D42A5C">{hd(f"ريل الحلقة {n}")}<div class="idea" style="font-size:12.6pt">{iso(getattr(ep, "REEL_OWN", "كل جملة هنا مسجلة أصلا في الحلقة. بنقصها ونرتبها بس."))} <b>مكتوب على الشاشة من أول لحظة:</b> {iso(ep.REEL_TEXT)}</div>
<table>{rows(reel(ep))}</table>{vt if G_ else ""}{f"<h3>المصادر</h3><div class='sr{" s3" if len(ep.SRC) > 56 else ""}'>{src}</div>" if src else ""}</section>"""

def tail(path):
    """how far down (pt) the text goes on the last page of the script itself (the reel page comes after it)"""
    import pymupdf
    return max([b[3] for b in pymupdf.open(path)[-2].get_text("blocks") if b[3] < 800] or [0])

def build(name, title, body, fit, sub=""):
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader
    hp = os.path.join(H, name + ".html"); os.makedirs(os.path.join(H, "..", sub), exist_ok=True); out = os.path.abspath(os.path.join(H, "..", sub, title + ".pdf"))
    open(hp, "w", encoding="utf8").write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title>{FONTS}<style>{CSS}</style></head><body>{body}</body></html>')
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge"); p = b.new_page(viewport={"width": 695, "height": 1000}); p.goto("file:///" + hp.replace("\\", "/"))
        n = p.evaluate("""async()=>{const F=[['Baloo Bhaijaan 2','ابج'],['Baloo Bhaijaan 2','abc'],['Nunito','123']];let k=0;
          for(const [f,t] of F)for(const w of [400,700,800])k+=(await document.fonts.load(w+' 12pt "'+f+'"',t)).length;await document.fonts.ready;return k}""")
        assert n >= 9, f"fonts not loaded ({n})"
        p.emulate_media(media="print")
        if fit:
            print("zoom", p.evaluate("""()=>[...document.querySelectorAll('section')].map((s,i)=>{const M=1002,h=()=>s.getBoundingClientRect().height;let z=1;while(h()>M&&z>.8){z-=.01;s.style.zoom=z}
              if(z==1){while(h()<M*.96&&z<1.12){z+=.01;s.style.zoom=z}if(h()>M){z-=.01;s.style.zoom=z}}return i+':'+z.toFixed(2)+(h()>M?' TOO LONG':'')}).join('  ')"""))
        pdf = lambda: p.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>",
              footer_template='<div style="width:100%;text-align:center;font-size:8pt;color:#667"><span class="pageNumber"></span></div>')
        if sub: p.evaluate("()=>{const s=document.querySelector('section');let z=1;while(s.getBoundingClientRect().height>985&&z>.82){z-=.01;s.style.zoom=z}}")
        pdf()
        if sub and tail(out) < 260:   # the script ends with a row or two alone on a page -> a little smaller until that page is gone
            n0 = len(PdfReader(out).pages)
            for z in (.98, .96, .94, .92, 1):
                p.evaluate("z=>{document.querySelectorAll('section')[1].style.zoom=z}", z); pdf()
                if len(PdfReader(out).pages) < n0: break
            print("zoom", z, end=" ")
        b.close()
    print(out, len(PdfReader(out).pages), "pages")

EPS = sorted(int(re.search(r"ep(\d+)\.py$", f)[1]) for f in glob.glob(os.path.join(H, "ep*.py")))
if __name__ == "__main__":
    a = sys.argv[1:]; ns = [int(x) for x in a if x.isdigit()] or ([] if a else EPS)
    for n in ns: build(f"ep{n:02d}_script", f"الحلقة_{n:02d}", script(importlib.import_module(f"ep{n:02d}")), False, "06_السكريبتات")
    if not a or "pages" in a: build("record", "05_دليل_التسجيل", cover() + "".join(page(n) for n in EPS), True)
    if (not a or "map" in a) and os.path.exists(os.path.join(H, "map30.py")): import map30; build("map30", "07_خريطة_السلسلة", map30.html(iso, GROUPS), False)
