"""The standing card of the miniature desk separator (Blender texture). python desk_card.py <folder with the two fonts> <out .png>"""
from playwright.sync_api import sync_playwright
H='''<html dir=rtl><style>@font-face{font-family:S;src:url(file:///%s/TS-Safaa-Bold.otf)}@font-face{font-family:C;src:url(file:///%s/Cairo.ttf)}
body{margin:0;width:1380px;height:900px;background:#EEF3F3;display:flex;align-items:center;justify-content:center;gap:50px;border:0}
.n{font:900 350px/0.8 C;color:#DD5510;margin-top:-40px}.t{font:700 102px/1.35 S;white-space:nowrap;color:#0A1316}.l{position:absolute;inset:34px;border:7px solid #0A1316}</style>
<div class=l></div><div class=n>2</div><div class=t>من الحجارة<br>للتروس</div></html>'''
import sys; F=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); g=b.new_page(viewport=dict(width=1380,height=900)); open(sys.argv[2]+'.html','w',encoding='utf8').write(H%(F,F)); g.goto('file:///'+sys.argv[2]+'.html'); g.wait_for_timeout(600); g.screenshot(path=sys.argv[2]); b.close()
