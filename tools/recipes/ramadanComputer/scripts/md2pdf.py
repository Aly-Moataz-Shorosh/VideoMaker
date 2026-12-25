"""md -> styled Arabic (RTL) PDF, for anything Aly reads (Aly 2026-12-08: no .md files to read).
Usage: python md2pdf.py file1.md [file2.md ...]   -> file1.pdf beside each md (Playwright + Edge)."""
import os
import re
import sys

import markdown

CSS = """
@page { size: A4; margin: 14mm 13mm 16mm 13mm }
body { direction: rtl; font-family: 'Baloo Bhaijaan 2', 'Nunito', sans-serif; font-size: 11pt; line-height: 1.7; color: #1d2430 }
h1 { font-size: 22pt; color: #1d2430; border-bottom: 4px solid #F26B1D; padding-bottom: 2mm; margin: 0 0 4mm }
h2 { font-size: 16pt; color: #fff; background: #2D7FF9; border-radius: 3mm; padding: 1mm 4mm; margin: 7mm 0 3mm; break-after: avoid }
h3 { font-size: 13pt; color: #2D7FF9; margin: 5mm 0 2mm; break-after: avoid }
p, li { text-align: start }
.ltr { direction: ltr; unicode-bidi: isolate }
blockquote { margin: 3mm 0; padding: 2mm 4mm; background: #FFF6E5; border-inline-start: 4px solid #F2A41D; border-radius: 2mm }
blockquote p { margin: 1mm 0 }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 9.5pt; line-height: 1.45; break-inside: auto }
tr { break-inside: avoid }
th { background: #1d2430; color: #fff; padding: 1.5mm 2mm; text-align: start }
td { border-bottom: 1px solid #dfe3ea; padding: 1.5mm 2mm; vertical-align: top; text-align: start }
tr:nth-child(even) td { background: #F6F8FB }
code { direction: ltr; unicode-bidi: isolate; font-family: Consolas, monospace; font-size: 9pt; background: #EEF1F6; border-radius: 1mm; padding: 0 1mm }
code.check { background: #FFE3E3; color: #C62828; font-family: inherit; font-weight: 700 }
pre { direction: ltr; background: #1d2430; color: #e8edf5; padding: 3mm; border-radius: 2mm; font-size: 9pt; white-space: pre-wrap; overflow-wrap: anywhere }
pre code { background: none; color: inherit }
hr { border: none; border-top: 2px dashed #cfd5df; margin: 6mm 0 }
strong { color: #000 }
a { color: #2D7FF9 }
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@500;700&family=Nunito:wght@400;700&display=block" rel="stylesheet">'


LATIN = re.compile(r"(?<![&#\w])[A-Za-z0-9][A-Za-z0-9 +\-−=×÷/.:·,µΩ%'’_→]*[A-Za-z0-9%Ω]|(?<![&#\w])[A-Za-z0-9](?![\w;])")


def iso(html):
    """wrap every Latin/number run (outside tags, code and pre) in an LTR isolate, so 3 + 5 = 8 never flips."""
    out, skip = [], 0
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            t = part[1:].split()[0].rstrip(">").lower() if len(part) > 2 else ""
            if t in ("code", "pre"):
                skip += 1
            elif t in ("/code", "/pre"):
                skip -= 1
            out.append(part)
        elif skip or not part.strip():
            out.append(part)
        else:
            out.append(LATIN.sub(lambda m: f'<span class="ltr">{m.group(0)}</span>', part))
    return "".join(out)


def to_html(md_text, title):
    body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    body = body.replace("<code>[تأكد]</code>", '<code class="check">تأكد</code>')
    body = re.sub(r"<code>\[(تأكد[^<]*)\]</code>", r'<code class="check">\1</code>', body)
    body = iso(body)
    return f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title>{FONTS}<style>{CSS}</style></head><body>{body}</body></html>'


def main(paths):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge")
        pg = br.new_page()
        for p in paths:
            p = os.path.abspath(p)
            base = os.path.splitext(p)[0]
            html = to_html(open(p, encoding="utf-8").read(), os.path.basename(base))
            hp = base + ".tmp.html"
            open(hp, "w", encoding="utf-8").write(html)
            pg.goto("file:///" + hp.replace("\\", "/"))
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.pdf(path=base + ".pdf", format="A4", print_background=True,
                   display_header_footer=True, header_template="<span></span>",
                   footer_template='<div style="width:100%;text-align:center;font-size:8pt;color:#889"><span class="pageNumber"></span> / <span class="totalPages"></span></div>')
            os.remove(hp)
            print("PDF:", base + ".pdf")
        br.close()


if __name__ == "__main__":
    main(sys.argv[1:])
