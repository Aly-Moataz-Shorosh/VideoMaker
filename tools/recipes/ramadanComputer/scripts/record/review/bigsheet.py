"""Every drawing BIG next to its line, 12 on a sheet (small pages hide mistakes). python record/review/bigsheet.py <out folder> 7 8"""
import sys, importlib, re, os
sys.path.insert(0, "record")
from playwright.sync_api import sync_playwright
out = sys.argv[1]; os.makedirs(out, exist_ok=True); eps = list(map(int, sys.argv[2:])); PER = 12
css = "body{margin:0;background:#fff;font-family:'Segoe UI',Tahoma;direction:rtl}.w{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:10px;width:1420px;box-sizing:border-box}.c{border:1.5px solid #B9C2D0;border-radius:8px;padding:6px}.t{font-size:15px;line-height:1.35;color:#222;margin-bottom:4px}.t b{color:#B3261E}.d{display:block;width:100%;height:auto;max-height:300px;font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif}.d text{font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif}"
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge"); g = b.new_page(viewport={"width": 1420, "height": 1000})
    for n in eps:
        e = importlib.import_module(f"ep{n:02d}"); rows = []; k = 0
        for _, r in e.S:
            for x in r:
                k += 1
                if len(x) > 2: rows.append((k, x[0], x[1], x[2]))
        for j in range(0, len(rows), PER):
            h = "".join(f"<div class='c'><div class='t'><b>{n}.{k}</b> {a[:230]}</div>{d}<div class='t' style='color:#667'>{v[:90]}</div></div>" for k, a, v, d in rows[j:j + PER])
            g.set_content(f"<meta charset=utf8><style>{css}</style><div class=w>{h}</div>"); g.wait_for_timeout(250)
            g.screenshot(path=f"{out}/d{n:02d}_{j // PER}.png", full_page=True)
        print(n, len(rows), end=" | ", flush=True)
    b.close()
