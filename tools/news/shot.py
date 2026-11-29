"""Render a local HTML design page to PNG with real Chrome (Arabic shaping correct).
Usage: python tools/news/shot.py <page.html> <out.png> [w=1920] [h=1080]"""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
src, out = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1920
h = int(sys.argv[4]) if len(sys.argv) > 4 else 1080
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    pg = b.new_page(viewport={'width': w, 'height': h})
    pg.goto(src.as_uri())
    pg.wait_for_timeout(600)
    pg.screenshot(path=out)
    b.close()
print('ok', out)
