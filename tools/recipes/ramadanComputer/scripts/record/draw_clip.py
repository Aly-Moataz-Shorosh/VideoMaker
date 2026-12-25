"""Ink far outside the frame of a drawing and words on top of words, in every drawing of every script. (Up to 3.5 units outside is fine since 2026-12-24: draw.py S() has overflow:visible, so the tail of ر or ي is printed in the empty margin.)
python record/draw_clip.py [N ...]   ->  only the count = clean. Run the 30 in 4-5 groups in parallel."""
import importlib, io, os, sys
sys.stdout.reconfigure(encoding="utf8"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from playwright.sync_api import sync_playwright
import build
PAD, W, PER = 40, 1200, 8      # 4 pixels = 1 unit of the drawing; 8 drawings a page: a screenshot over 16384 px is wrong
CSS = f"body{{margin:0;background:#fff}}.b{{width:{W}px;padding:{PAD}px}}.d{{display:block;width:{W}px;height:auto;overflow:visible;font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif}}.d text{{font-family:'Baloo Bhaijaan 2','Segoe UI Emoji',sans-serif}}"
JS = """()=>[...document.querySelectorAll('.b')].map(b=>{const s=b.querySelector('svg'),r=s.getBoundingClientRect(),v=s.viewBox.baseVal,k=r.width/v.width;
 const t=[...s.querySelectorAll('text')].filter(e=>!e.closest('[transform]')).map(e=>{const q=e.getBoundingClientRect(),z=parseFloat(e.getAttribute('font-size'))*k,m=(q.top+q.bottom)/2;return [e.textContent,q.left,m-z*.3,q.right,m+z*.3]});
 return {y:r.top+scrollY,x:r.left,w:r.width,h:r.height,t}})"""
def main(eps):
    n, out = 0, []
    with sync_playwright() as p:
        g = p.chromium.launch(channel="msedge").new_page(viewport={"width": W + 2 * PAD, "height": 900})
        for ep in eps:
            e = importlib.import_module(f"ep{ep:02d}"); A = [(x[0], x[2]) for _, r in e.S for x in r if len(x) > 2]; n += len(A)
            for i0 in range(0, len(A), PER):
                D = A[i0:i0 + PER]; g.set_content(f"<meta charset=utf8>{build.FONTS}<style>{CSS}</style>" + "".join(f"<div class=b>{d}</div>" for _, d in D)); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250)
                im = Image.open(io.BytesIO(g.screenshot(full_page=True))).convert("L")
                for (line, _), b in zip(D, g.evaluate(JS)):
                    x, y, w, h = round(b["x"]), round(b["y"]), round(b["w"]), round(b["h"]); m = PAD - 4; bad = []
                    for side, box in (("فوق", (x - m, y - m, x + w + m, y - 1)), ("تحت", (x - m, y + h + 1, x + w + m, y + h + m)), ("شمال", (x - m, y, x - 1, y + h)), ("يمين", (x + w + 1, y, x + w + m, y + h))):
                        if (q := im.crop(box).point(lambda v: 255 * (v < 170)).getbbox()) and (c := {"فوق": m - q[1], "تحت": q[3], "شمال": m - q[0], "يمين": q[2]}[side] / 4) > 3.5: bad.append(f"مقصوص من {side} {c:.1f}")      # units
                    T = b["t"]
                    for i in range(len(T)):
                        for j in range(i):
                            a, c = T[i], T[j]; ox, oy = min(a[3], c[3]) - max(a[1], c[1]), min(a[4], c[4]) - max(a[2], c[2])
                            if ox > 6 and oy > 12: bad.append(f"«{a[0]}» فوق «{c[0]}» {ox / 4:.0f}x{oy / 4:.0f}")
                    if bad: out.append(f"[{ep}] {line[:80]}\n      " + " · ".join(bad[:5]) + (f" · +{len(bad) - 5}" if len(bad) > 5 else ""))
    print("\n".join(out + [f"drawings: {n}, with a problem: {len(out)}"]))
main(list(map(int, sys.argv[1:])) or build.EPS)
