"""Build the catalog: python build.py  -> catalog.html + Computer_From_Scratch_Catalog_v1.pdf
Pages are fixed A4. A box's first page number is known before rendering, so every
'Box N · p.X' reference is exact. Overflowing pages are reported (fix = shorten or split)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *
import pages_a, pages_b  # noqa: F401  (registers pages)
from pages_a import PAGES

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PDF = os.path.join(HERE, "Computer_From_Scratch_Catalog_v1.pdf")

CSS = r"""
@page { size: A4; margin: 0 }
* { box-sizing: border-box }
body { margin: 0; font-family: 'Nunito', 'Segoe UI', sans-serif; color: #1d2430; font-size: 10.6pt; line-height: 1.38; -webkit-print-color-adjust: exact; print-color-adjust: exact }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fffdf8 }
.inner { position: absolute; left: 13mm; right: 13mm; top: 34mm; bottom: 17mm; overflow: hidden; display: flex; flex-direction: column; gap: 3.2mm }
.front .inner, .back .inner { top: 14mm }
.hdr { position: absolute; left: 0; right: 0; top: 0; height: 29mm; background: var(--soft); border-bottom: 3px solid var(--c) }
.hdr .num { position: absolute; left: 13mm; top: 5mm; width: 19mm; height: 19mm; border-radius: 6mm; background: var(--c); color: #fff; font: 800 26pt 'Baloo 2', sans-serif; display: flex; align-items: center; justify-content: center; box-shadow: 0 2px 0 #0002 }
.hdr .part { position: absolute; left: 36mm; top: 3.4mm; white-space: nowrap; font: 800 8.5pt 'Nunito'; letter-spacing: .12em; color: var(--c) }
.hdr .name { position: absolute; left: 36mm; top: 8mm; white-space: nowrap; font: 800 22pt/1.1 'Baloo 2', sans-serif }
.hdr .now { position: absolute; left: 36mm; top: 19.5mm; font-size: 9pt; color: #556 }
.strip { position: absolute; right: 13mm; top: 6mm; display: grid; grid-template-columns: repeat(10, 4.2mm); gap: 1mm }
.strip i { width: 4.2mm; height: 4.2mm; border-radius: 1.2mm; background: var(--sc); opacity: .28 }
.strip i.on { opacity: 1; outline: 2px solid #1d2430; outline-offset: 1px }
.strip i.done { opacity: .75 }
.stripcap { position: absolute; right: 13mm; top: 22mm; font: 800 7pt 'Nunito'; letter-spacing: .1em; color: #889 }
.ftr { position: absolute; left: 13mm; right: 13mm; bottom: 5mm; min-height: 9mm; display: flex; flex-wrap: wrap; align-items: center; gap: 1mm 2.5mm; padding-right: 10mm; font-size: 8pt; color: #667; border-top: 1px dashed #ccd }
.ftr .pn { position: absolute; right: 0; top: 2mm; font: 800 12pt 'Baloo 2'; color: #1d2430 }
.ftr .ub { font-weight: 800; letter-spacing: .06em; font-size: 7pt; color: #889 }
.ftr .u { white-space: nowrap }
.ref { display: inline-block; padding: 0 2mm; border-radius: 3mm; background: color-mix(in srgb, var(--c) 16%, white); border: 1px solid var(--c); font-weight: 800; font-size: 8pt; color: #1d2430 }
.ref.later { border-style: dashed }
h1, h2, h3 { font-family: 'Baloo 2', sans-serif; margin: 0 }
h3 { font-size: 13pt }
.lead { margin: 0; font-size: 11.2pt }
.lead.center { text-align: center }
.fig svg, svg.fig { width: 100%; height: auto; display: block }
.figure { margin: 0 auto; width: 100% }
.figure .cap, .cap { font-size: 8.6pt; color: #667; text-align: center; margin-top: 1mm }
.bbcard svg { width: 100%; max-width: 150mm; display: block; margin: 0 auto; height: auto }
.two { display: grid; gap: 4mm; align-items: start }
.two > .col { display: flex; flex-direction: column; gap: 2.5mm; min-width: 0 }
.note { border-radius: 4mm; padding: 2.6mm 3.6mm; background: #f3f5f9 }
.note .nt { font: 800 9.5pt 'Nunito'; letter-spacing: .03em; margin-bottom: 1mm }
.note.plain { background: #f2f4f8 }
.note.convince { background: #eaf7ff; border-left: 4px solid #2D7FF9 }
.note.buy { background: #fff3d6; border-left: 4px solid #F5A300 }
.note.code { background: #1d2430; color: #e8ecf3 }
.note.code .nt { color: #ffd23f }
.note pre { margin: 0; font: 8.3pt/1.35 Consolas, 'Courier New', monospace; white-space: pre-wrap }
.note.masri { background: #fff0f3; border-right: 4px solid #E8366F; font-family: 'Baloo Bhaijaan 2', 'Segoe UI', sans-serif; font-size: 11pt; line-height: 1.55 }
.note.masri .nt { color: #E8366F; font-family: 'Baloo Bhaijaan 2'; font-size: 11pt }
.word { position: relative; border: 2px solid #1d2430; border-radius: 4mm; padding: 3mm 3.5mm 2.5mm; background: #fff }
.word .wtag { position: absolute; top: -2.4mm; left: 3mm; background: #1d2430; color: #fff; font: 800 7pt 'Nunito'; letter-spacing: .12em; padding: .3mm 2mm; border-radius: 2mm }
.word .wen { font: 800 14pt 'Baloo 2' }
.word .wm { font-size: 9.6pt }
.word .war { font-family: 'Baloo Bhaijaan 2', 'Segoe UI'; font-size: 10.5pt; color: #555; margin-top: 1mm }
.qs { border-radius: 4mm; padding: 2.4mm 3.5mm; background: #f4efff }
.qs .qh { font: 800 7.5pt 'Nunito'; letter-spacing: .12em; color: #8B5CF6; margin-bottom: .8mm }
.qs .q { font-size: 9.5pt; margin: .6mm 0 }
.qs b { color: #6a3fe0 }
.parts { border: 2px dashed #c9ced8; border-radius: 4mm; padding: 2mm 3mm; display: flex; gap: 3mm; align-items: center }
.parts .ph { font: 800 8pt 'Nunito'; letter-spacing: .1em; color: #889; writing-mode: vertical-rl; transform: rotate(180deg) }
.plist { display: flex; flex-wrap: wrap; gap: 2mm 3mm; flex: 1 }
.part { display: grid; grid-template-columns: 11mm auto; grid-template-rows: auto auto; column-gap: 1.5mm; align-items: center; min-width: 30mm }
.part .pic { grid-row: span 2; width: 11mm }
.part .pic svg { width: 11mm; height: 11mm }
.part .pl { font-size: 8.4pt; line-height: 1.15 }
.part .re { font: 800 7pt 'Nunito'; color: #14A660; white-space: nowrap; margin-left: 1.5mm; vertical-align: middle }
.renote { flex-basis: 100%; font: 700 7.5pt 'Nunito'; color: #14A660 }
.hdr .now .after { margin-left: 3mm; padding: .3mm 2mm; border-radius: 3mm; background: #fff; border: 1.2px solid var(--c); color: #334; font-weight: 700; font-size: 8pt }
.part .qty { font: 800 11pt 'Baloo 2'; color: #F26B1D; line-height: 1 }
.steps { display: grid; gap: 3mm }
.steps.c1 { grid-template-columns: 1fr } .steps.c2 { grid-template-columns: 1fr 1fr } .steps.c4 { grid-template-columns: 1fr 1fr }
.step { position: relative; background: #fff; border: 1.5px solid #e1e4ea; border-radius: 4mm; padding: 2.2mm 3mm 2.2mm 11mm; min-height: 9mm }
.step .sn { position: absolute; left: 2mm; top: 2mm; width: 7mm; height: 7mm; border-radius: 50%; background: #1d2430; color: #fff; font: 800 10pt 'Baloo 2'; display: flex; align-items: center; justify-content: center }
.step .sfig:empty { display: none }
.step .sfig svg { width: 100%; height: auto; max-height: 52mm }
.step .st { font-size: 9.4pt }
.tt { border-collapse: collapse; font-size: 9pt; margin: 0 auto }
.tt th { background: #1d2430; color: #fff; padding: 1mm 2.4mm; font-weight: 800 }
.tt td { border-bottom: 1px solid #e3e6ec; padding: .7mm 2.4mm; text-align: center }
.tt td.v1 { color: #14A660; font-weight: 800 } .tt td.v0 { color: #aab }
.gname { text-align: center; font: 800 13pt 'Baloo 2'; color: #F26B1D }
.tip { display: flex; gap: 3mm; align-items: center; background: #fffbe8; border-radius: 4mm; padding: 1.5mm 3mm }
.tip .mas svg { width: 13mm; height: auto }
.tip .tb { font-size: 9.6pt }
.mascot { overflow: visible }
/* front */
.cover { background: radial-gradient(circle at 70% 30%, #fff4d6, #fffdf8 60%) }
.cover .inner { top: 16mm; gap: 0 }
.cover-top .kicker { font: 800 10pt 'Nunito'; letter-spacing: .2em; color: #F26B1D }
.cover-top h1 { font-size: 46pt; line-height: .95; margin-top: 3mm }
.cover-top h1 span { color: #2D7FF9 }
.cover-top .sub { font-size: 13pt; margin-top: 3mm; color: #445 }
.cover-mid { position: relative; margin-top: 6mm }
.cover-mid .tower { width: 135mm; display: block }
.cover-mascot { position: absolute; right: 2mm; bottom: 10mm; width: 50mm; text-align: center }
.cover-mascot .mascot { width: 34mm; height: auto }
.bubble { background: #fff; border: 2px solid #1d2430; border-radius: 5mm; padding: 2mm 3mm; font-size: 11pt; display: inline-block }
.cover-cats { display: flex; flex-wrap: wrap; gap: 2mm; margin-top: 8mm }
.cover-cats span { color: #fff; font: 800 10pt 'Nunito'; padding: 1.4mm 3.5mm; border-radius: 4mm }
.cover-foot { position: absolute; bottom: 0; left: 0; font: 800 9pt 'Nunito'; color: #889; letter-spacing: .08em }
.ftitle { font-size: 24pt }
.legend { background: #fff; border: 1.5px solid #e1e4ea; border-radius: 4mm; padding: 3mm }
.lh { font: 800 8pt 'Nunito'; letter-spacing: .12em; color: #889; margin-bottom: 1.5mm }
.legrow { display: flex; align-items: center; gap: 2mm; margin: 1mm 0; font-size: 9.6pt }
.legsw { width: 6mm; height: 6mm; border-radius: 2mm }
.map { display: flex; flex-direction: column; gap: 2.2mm }
.maprow { border-radius: 4mm; padding: 2mm 3mm }
.mapcat { font: 800 8.5pt 'Nunito'; letter-spacing: .1em; margin-bottom: 1.4mm }
.mapitems { display: flex; flex-wrap: wrap; gap: 1.8mm }
.mapbox { display: flex; align-items: center; gap: 1.5mm; background: #fff; border: 1.5px solid; border-radius: 3mm; padding: .8mm 2mm .8mm .8mm; font-size: 9pt }
.mn { color: #fff; font: 800 9pt 'Baloo 2'; border-radius: 2mm; min-width: 6mm; text-align: center }
.mp { color: #889; font-weight: 800; font-size: 8pt }
.mapground { text-align: center; font: 800 10pt 'Nunito'; letter-spacing: .1em; color: #F5A300; border-top: 3px solid #F5A300; padding-top: 1.5mm }
.rules { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm }
.rule { background: #fff0f0; border-radius: 4mm; padding: 3mm; font-size: 10.5pt }
.rule b:first-child { display: inline-flex; width: 7mm; height: 7mm; border-radius: 50%; background: #e23b3b; color: #fff; align-items: center; justify-content: center; margin-right: 2mm }
.recap { display: flex; flex-wrap: wrap; gap: 1.4mm; justify-content: center }
.rc { color: #fff; font: 800 7.6pt 'Nunito'; padding: .6mm 2mm; border-radius: 2.4mm }
.chklist { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm 6mm }
.chk { display: flex; align-items: center; gap: 2mm; font-size: 10.5pt; border-bottom: 1px dashed #dde; padding: 1mm 0 }
.cb { width: 5.5mm; height: 5.5mm; border: 2px solid #1d2430; border-radius: 1.4mm }
.cn { color: #fff; font: 800 9pt 'Baloo 2'; border-radius: 2mm; min-width: 7mm; text-align: center }
.cp { margin-left: auto; color: #99a; font-size: 8.5pt; font-weight: 800 }
.sign { margin-top: 4mm; font-size: 11pt }
.cred p { margin: 0 0 2.4mm; font-size: 10.4pt }
.endmascot { display: flex; align-items: center; gap: 4mm; justify-content: center; margin-top: 4mm }
.endmascot .mascot { width: 30mm; height: auto }
"""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Baloo+Bhaijaan+2:wght@500;700&family=Nunito:wght@400;700;800&display=block" rel="stylesheet">'


def assign_pages():
    """two passes: count how many sheets each entry makes, then number them."""
    FLAT.clear()
    reset_seen()
    for p in PAGES:
        CUR[0] = p["box"]
        body = p["make"]()
        bodies = body if isinstance(body, list) else [body]
        for k in range(len(bodies)):
            FLAT.append(dict(p, sub=k))
    PAGE_OF.clear()
    for i, p in enumerate(FLAT):
        p["n"] = i + 1
        if p["box"] and p["box"] not in PAGE_OF:
            PAGE_OF[p["box"]] = i + 1


FLAT = []


def header(bid):
    n, name, c, i, o = BOXES[bid]
    cn, col, soft = CATS[c]
    order = list(BOXES)
    me = order.index(bid)
    cells = "".join(
        f'<i class="{"on" if k == me else ("done" if k < me else "")}" style="--sc:{CATS[BOXES[b][2]][1]}"></i>'
        for k, b in enumerate(order))
    return (f'<div class="hdr"><div class="num">{n}</div><div class="part">PART {c} · {cn.upper()}</div>'
            f'<div class="name">{name}</div><div class="now">Now we are building: <b>{name}</b> <span class="after">{REUSE.get(bid, "")}</span></div>'
            f'<div class="strip">{cells}</div><div class="stripcap">YOU ARE HERE</div></div>')


def footer(p):
    us = []
    short = len(p["uses"]) > 3
    for b in p["uses"]:
        pg = PAGE_OF.get(b)
        n, name, c, *_ = BOXES[b]
        col = CATS[c][1]
        lab = f"Box {n}" if short else f"Box {n} {name}"
        if pg and pg < p["n"]:
            us.append(f'<span class="u"><span class="ref" style="--c:{col}">{lab}</span> ✓ p.{pg}</span>')
        else:
            us.append(f'<span class="u"><span class="ref later" style="--c:{col}">{lab}</span> → p.{pg}</span>')
    left = ('<span class="ub">BLACK BOXES USED HERE (✓ = explained before)</span> ' + " ".join(us)) if us else '<span class="ub">BUILD A COMPUTER FROM SCRATCH</span>'
    return f'<div class="ftr">{left}<span class="pn">{p["n"]}</span></div>'


def render_html():
    out = []
    cache = {}
    reset_seen()
    for p in FLAT:
        key = id(p["make"])
        if key not in cache:
            CUR[0] = p["box"]
            b = p["make"]()
            cache[key] = b if isinstance(b, list) else [b]
        body = cache[key][p["sub"]]
        if p["box"]:
            c = CATS[BOXES[p["box"]][2]]
            out.append(f'<section class="page box" style="--c:{c[1]};--soft:{c[2]}">{header(p["box"])}<div class="inner">{body}</div>{footer(p)}</section>')
        else:
            cls = p["kind"]
            ftr = "" if cls == "cover" else footer(p)
            out.append(f'<section class="page {cls}"><div class="inner">{body}</div>{ftr}</section>')
    return f'<!doctype html><html><head><meta charset="utf-8"><title>Build a Computer from Scratch — Catalog v1</title>{FONTS}<style>{CSS}</style></head><body>{"".join(out)}</body></html>'


def main():
    assign_pages()
    html = render_html()
    hp = os.path.join(HERE, "catalog.html")
    open(hp, "w", encoding="utf-8").write(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge")
        pg = br.new_page()
        pg.goto("file:///" + hp.replace("\\", "/"))
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        over = pg.evaluate("""() => [...document.querySelectorAll('.page')].map((p,i)=>{
            const inn=p.querySelector('.inner'); return [i+1, inn.scrollHeight-inn.clientHeight]}).filter(x=>x[1]>2)""")
        print("pages:", len(FLAT), "| overflow (page, px):", over)
        pg.pdf(path=OUT_PDF, format="A4", print_background=True, prefer_css_page_size=True)
        br.close()
    print("PDF:", OUT_PDF)


if __name__ == "__main__":
    main()
