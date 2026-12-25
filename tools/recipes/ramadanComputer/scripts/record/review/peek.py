"""Read web pages and show the text around a word: is the sentence really there? The jobs file = one line per page: name | url | word1 ;; word2
python record/review/peek.py jobs.txt"""
import sys, re, os, tempfile
sys.stdout.reconfigure(encoding="utf8")
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
OUT = os.path.join(tempfile.gettempdir(), "peek"); os.makedirs(OUT, exist_ok=True)
def go(line):
    n, u, q = [x.strip() for x in line.split(" | ", 2)]
    f = f"{OUT}/{n}.txt"
    if not os.path.exists(f) and u.split("?")[0].endswith(".pdf"):
        import pymupdf as fitz, urllib.request
        try:
            d = fitz.open(stream=urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=35).read(), filetype="pdf")
            t = " ".join(f"[p{i+1}] "+g.get_text() for i, g in enumerate(d))
        except Exception as e: t = "ERR "+str(e)[:200]
        if len(t) > 400: open(f, "w", encoding="utf8").write(t)
    elif not os.path.exists(f):
        with sync_playwright() as pw:
            b = pw.chromium.launch(channel="msedge"); p = b.new_page(viewport={"width": 1200, "height": 700})
            try:
                p.goto(u, timeout=40000, wait_until="domcontentloaded"); p.wait_for_timeout(2500)
                t = p.evaluate("()=>document.body?document.body.innerText:''")
            except Exception as e: t = "ERR "+str(e)[:200]
            b.close()
        if len(t) > 400: open(f, "w", encoding="utf8").write(t)
    else: t = open(f, encoding="utf8").read()
    t = " ".join(t.split()); r = [f"== {n} | {u} | {len(t)} chars" + ("" if len(t) > 400 else " | "+t[:300])]
    for x in q.split(" ;; "):
        hits = list(re.finditer(x, t, re.I))[:4]
        r.append(f"  [{x}] {len(hits)}")
        for h in hits: r.append("     ..."+t[max(0, h.start()-200):h.end()+260])
    return "\n".join(r)
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(go, [l for l in open(sys.argv[1], encoding="utf8").read().splitlines() if l.strip()]): print(r)
