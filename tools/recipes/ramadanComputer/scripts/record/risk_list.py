"""python record/risk_list.py = ../11_التجارب_اللي_لازم_تتجرب.pdf: one list of every experiment to try by hand, episode by episode (data: risk.py; pages: the finished PDFs, so run build.py first)"""
import importlib, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "guide", "lab")]
import risk, build
from build import iso
from changed import pages, W
from playwright.sync_api import sync_playwright
ONLY = lambda n: [x for x in risk.of(n) if x[0] == "r"]
EP = [n for n in sorted(risk.RISK) if ONLY(n)]; ALL = [x for n in EP for x in ONLY(n)]; r = len(ALL)
b = f"""<h1>التجارب اللي لازم تتجرب بإيدك</h1><p class="in">دول بس اللي نتيجتهم مش مضمونة، ومفيش فيديو بيعمل نفس التجربة دي. أي تجربة تانية صوّرها على طول. جرّب تجربة الحلقة قبل تصويرها، مش كلهم مرة واحدة.</p>
<div class="lg"><span class="r">⚠️ {r} تجربة في {len(EP)} حلقة</span></div>"""
for n in EP:
    m = importlib.import_module(f"ep{n:02d}"); P = pages(n); lo = next(i for i, p in enumerate(P) if {'العمود', 'الكبير', 'الصغير'} <= p); A = [x[0] for s in m.S for x in s[1]]; b += f'<section><h2><i>{n}</i>{iso(m.T_)}</h2><table><tr><th></th><th>التجربة</th><th>ممكن يحصل إيه</th><th>ساعتها تعمل إيه</th><th>صفحة</th></tr>'
    for lv, t, K, bad, plan in ONLY(n):
        w = W(next(a for a in A if K[0] in a) + ' ' + bad + ' ' + plan); q = [len(w & p) if lo <= i < len(P) - 1 else -1 for i, p in enumerate(P)]; assert max(q) >= .55 * len(w), (n, t, max(q), len(w)); b += f'<tr class="{lv}"><td class="k"><u></u></td><td class="t">{"⚠️" if lv == "r" else "👌"} {iso(t)}</td><td>{iso(bad)}</td><td>{iso(plan)}</td><td class="p">{q.index(max(q)) + 1}</td></tr>'
    b += "</table></section>"
css = """@page{size:A4;margin:11mm 11mm 13mm}*{box-sizing:border-box}body{margin:0;font:400 11.6pt/1.45 'Baloo Bhaijaan 2','Nunito',sans-serif;color:#1C2433}h1{font-size:25pt;font-weight:800;color:#C8102E;margin:0;line-height:1.3}.in{font-size:13pt;margin:2px 0 8px}
.lg{display:flex;gap:10px;margin-bottom:8px}.lg span{border-radius:10px;padding:3px 14px;font-weight:800;font-size:13.5pt}.lg .r{background:#C8102E;color:#fff}.lg .y{background:#FFD23F}
h2{font-size:15.5pt;font-weight:800;margin:12px 0 4px;break-after:avoid;color:#15294B}h2 i{display:inline-block;min-width:34px;height:34px;line-height:34px;border-radius:17px;background:#15294B;color:#fff;text-align:center;font-style:normal;margin-inline-end:9px}
table{width:100%;border-collapse:collapse}th{background:#15294B;color:#fff;text-align:start;font-size:10.5pt;padding:2px 8px}td{padding:5px 8px;border-bottom:2px solid #fff;vertical-align:top}tr{break-inside:avoid}tr:first-child{break-after:avoid}section{break-inside:avoid}tr.r td{background:#FFECEE}tr.y td{background:#FFF9E0}.k{width:34px}u{display:block;width:21px;height:21px;border:3px solid #15294B;border-radius:5px;background:#fff;margin-top:2px}.t{width:23%;font-weight:800;font-size:12.4pt}tr.r .t{color:#C8102E}td:nth-child(3){width:32%}.p{text-align:center;font-weight:700;width:44px}"""
h = os.path.join(H, "risk_list.html"); o = os.path.abspath(os.path.join(H, "..", "11_التجارب_اللي_لازم_تتجرب.pdf"))
open(h, "w", encoding="utf8").write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">{build.FONTS}<style>{css}</style></head><body>{b}</body></html>')
with sync_playwright() as pw:
    x = pw.chromium.launch(channel="msedge"); p = x.new_page(); p.goto("file:///" + h.replace("\\", "/")); p.wait_for_load_state("networkidle"); p.evaluate("document.fonts.ready")
    p.pdf(path=o, print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>", footer_template='<div style="width:100%;text-align:center;font-size:8pt;color:#667"><span class="pageNumber"></span></div>'); x.close()
print(o, len(ALL), "experiments", r, "red")
