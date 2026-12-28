"""python see.py out.png "expr" "expr" ... = the drawings big, 3 in a row"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *
from playwright.sync_api import sync_playwright
F = '<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@400;500;700;800&display=block" rel="stylesheet">'
h = f'<meta charset="utf-8">{F}<style>body{{margin:8px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;font:11px sans-serif;background:#fff}}div{{border:1px solid #ddd;padding:6px}}.d{{width:100%;font-family:"Baloo Bhaijaan 2","Segoe UI Emoji",sans-serif}}</style>' + "".join(f"<div>{eval(e)}</div>" for e in sys.argv[2:])
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge"); g = b.new_page(viewport={"width": 1260, "height": 300}); g.set_content(h); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1], full_page=True); b.close()
