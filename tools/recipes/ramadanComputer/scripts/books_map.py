"""Sample of «خريطة الكتب» (the full one lives in the series' knowledge/10_المعرفة): who says what, how deep, how far to trust it, who else says it. python books_map.py = خريطة_الكتب.pdf (A4 landscape)"""
import os, html, sys
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf8"); H = os.path.dirname(os.path.abspath(__file__))
D = {1: ("للناس كلها", "#0F8A50"), 2: ("محتاج تركيز", "#C98500"), 3: ("كتاب جامعي", "#2468D8"), 4: ("بحث أو نص أصلي", "#7447DB")}
G = {"ok": ("متأكدين", "#0F8A50"), "mid": ("قوي، ولسه بيتراجع", "#C98500"), "open": ("لسه مفتوح", "#D42A5C"), "view": ("رأي", "#7447DB"), "try": ("محاولة", "#5B6472")}
# ---------- 1. the claims: (what we say, episode, who said it first, who else, who disagrees / what is open, grade)
C = [
("بنفتكر إننا فاهمين الحاجة، لحد ما نيجي نشرحها", "8", "دراسة جامعة Yale، 2002 (بحث أصلي)", "جامعة Waterloo، 2023: 3 تجارب جديدة. ومشرفة كتبها كملاحظة سنة 1943", "أول تجربة كانت على 16 طالب بس، وبعدها كبّروا العدد", "ok"),
("وصف الحاجة مش هو الحاجة", "8", "الإمام الغزالي، من حوالي 900 سنة", "Glashow (نوبل)، 2020. و Eddington، 1928. وموسوعة Stanford: مذهب اسمه Structural Realism", "فيه فلاسفة بيقولوا: مفيش غير الوصف أصلا", "view"),
]
# ---------- 2. the books: (year, title, author, about, depth 1-4, trust 1-3, read, who else, episodes, link)
B = [
("قديم: قبل 1900", [
("1854", "قوانين التفكير", "George Boole", "«و» و«أو» و«مش» بالحساب", 3, 3, "الفصول 1 و 3 و 11، أجزاء", "Shannon قلبه مفاتيح", "6 و 8", "gutenberg.org/ebooks/15114"),
]),
]
# ---------- 3. from his college folder: (what is there, the newer / stronger one, why, link)
L = [
("محاضرات الإلكترونيات: allaboutcircuits", "هو هو كتاب Kuphaldt", "قرينا منه 8 فصول، ومجاني كله", "ibiblio.org/kuphaldt"),
]
PICK = [("لو عايز تفهم الكهربا صح", "Kuphaldt، أول 3 فصول من الجزء الأول. مجاني")]
e = html.escape
def dep(n): t, c = D[n]; return f'<b class="tag" style="background:{c}">{t}</b>'
def tr(n): return f'<span class="dots">{"●" * n}<i>{"●" * (3 - n)}</i></span>'
def gr(k): t, c = G[k]; return f'<b class="tag" style="background:{c}">{t}</b>'
css = """@page{size:A4 landscape;margin:11mm 11mm 12mm}*{box-sizing:border-box}body{font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif;direction:rtl;margin:0;color:#1C2433;font-size:12.2px;line-height:1.5}
h1{font-size:30px;color:#D42A5C;margin:0 0 4px}h2{font-size:20px;color:#C2500E;margin:0 0 6px;break-after:avoid}h3{font-size:15px;color:#2468D8;margin:12px 0 4px;break-after:avoid}p{margin:0 0 6px;font-size:14px}
table{width:100%;border-collapse:collapse;margin-bottom:8px}th{background:#1C2433;color:#fff;font-size:12px;padding:4px 7px;text-align:right}td{border-bottom:1px solid #D9DEE7;padding:3.5px 7px;vertical-align:top}tr{break-inside:avoid}thead{display:table-header-group}
.tag{color:#fff;border-radius:9px;padding:1px 8px;font-size:10.5px;white-space:nowrap}.dots{color:#0F8A50;letter-spacing:1px;direction:ltr;unicode-bidi:isolate}.dots i{color:#D9DEE7;font-style:normal}.t{font-weight:700;font-size:13.2px}.a{color:#5B6472}.u{direction:ltr;unicode-bidi:isolate;color:#2468D8;font-size:10.5px;word-break:break-all}
.box{background:#F3F5FB;border-radius:12px;padding:10px 16px;margin:8px 0}.leg{display:flex;gap:26px;flex-wrap:wrap}.pick td{font-size:14px}.new{break-before:page;padding-top:6px}"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@400;500;700;800&display=block" rel="stylesheet">'
s = f'<!doctype html><meta charset=utf8>{FONTS}<style>{css}</style><h1>خريطة الكتب: مين بيقول إيه، ونصدقه قد إيه؟</h1><p>كل مصدر دخل السلسلة، وجنبه: بيتكلم عن إيه، وعمقه، ومصداقيته، وقرينا منه قد إيه، ومين تاني بيقول زيه. (29 ديسمبر 2026)</p>'
s += '<div class="box"><div class="leg"><div><b>العمق:</b> ' + " ".join(dep(i) for i in D) + f'</div><div><b>المصداقية:</b> {tr(3)} نص أصلي، أو كتاب جامعي، أو جهة رسمية &nbsp; {tr(2)} متخصص بيشرح أو بيحكي &nbsp; {tr(1)} دليل طريق بس، مبنستشهدش بيه</div></div></div>'
s += '<h2>لو هتقرا حاجة واحدة</h2><table class="pick">' + "".join(f'<tr><td class="t" style="width:32%">{e(a)}</td><td>{e(b)}</td></tr>' for a, b in PICK) + '</table>'
s += '<h2>أهم الكلام اللي بنقوله: مين قاله، ومين أكده، ومين مختلف معاه</h2><table><thead><tr><th style="width:20%">الكلام</th><th style="width:6%">الحلقة</th><th style="width:20%">أول مصدر</th><th style="width:24%">مين تاني بيقول زيه</th><th style="width:20%">مين مختلف، أو إيه اللي ناقص</th><th style="width:10%">الدرجة</th></tr></thead>'
s += "".join(f'<tr><td class="t">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td><td class="a">{e(x)}</td><td>{gr(g)}</td></tr>' for a, b, c, d, x, g in C) + '</table>'
for i, (era, R) in enumerate(B):
    s += f'<h2 class="{"new" if i == 0 else ""}">{"الكتب والأبحاث، من القديم للحديث" if i == 0 else ""}</h2>' if i == 0 else ""
    s += f'<h3>{e(era)}</h3><table><thead><tr><th style="width:7%">السنة</th><th style="width:18%">الكتاب</th><th style="width:20%">بيتكلم عن إيه</th><th style="width:9%">العمق</th><th style="width:7%">المصداقية</th><th style="width:11%">قرينا منه</th><th style="width:10%">زيه مين</th><th style="width:18%">الحلقات واللينك</th></tr></thead>'
    s += "".join(f'<tr><td>{e(y)}</td><td><span class="t">{e(t)}</span><br><span class="a">{e(w)}</span></td><td>{e(ab)}</td><td>{dep(dp)}</td><td>{tr(cr)}</td><td>{e(rd)}</td><td class="a">{e(ot)}</td><td>{e(ep)}<br><span class="u">{e(ln)}</span></td></tr>' for y, t, w, ab, dp, cr, rd, ot, ep, ln in R) + '</table>'
s += '<h2 class="new">من فولدر كليتك: عندك إيه، وإيه الأحدث أو الأقوى</h2><table><thead><tr><th style="width:26%">اللي عندك</th><th style="width:32%">الأحدث أو الأقوى</th><th style="width:26%">ليه</th><th style="width:16%">اللينك</th></tr></thead>' + "".join(f'<tr><td class="t">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td><span class="u">{e(d)}</span></td></tr>' for a, b, c, d in L) + '</table>'
open(H + "/خريطة_الكتب.html", "w", encoding="utf8").write(s)
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge"); g = b.new_page(); g.goto("file:///" + (H + "/خريطة_الكتب.html").replace("\\", "/")); g.evaluate("""async()=>{for(const w of [400,700,800])await document.fonts.load(w+' 12pt "Baloo Bhaijaan 2"','ابج abc');await document.fonts.ready}"""); g.wait_for_timeout(700)
    g.pdf(path=H + "/خريطة_الكتب.pdf", format="A4", landscape=True, print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>", footer_template='<div style="font-size:9px;width:100%;text-align:center;color:#5B6472"><span class="pageNumber"></span></div>'); b.close()
os.remove(H + "/خريطة_الكتب.html"); print("claims", len(C), "books", sum(len(r) for _, r in B), "college", len(L))
