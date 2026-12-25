"""A drawing on a line that ASKS must not answer it. Prints every such line with its drawing and the next line. python record/review/qdraw.py [N ...]"""
import sys; sys.stdout.reconfigure(encoding="utf8")
import sys,re,io
sys.path.insert(0,"record")
from build import EPS
for n in (list(map(int,sys.argv[1:])) or EPS):
    L=io.open(f"record/ep{n:02d}.py",encoding="utf8",newline="").read().split("\n")
    rows=[i for i,l in enumerate(L) if l.startswith('    ("') or l.startswith(' ("')]
    for k,i in enumerate(rows):
        m=re.match(r'\s+\("((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"(.*)',L[i])
        if not m: continue
        sp,vis,rest=m.groups(); rest=rest.strip().lstrip(",").strip()
        if len(rest)<6 or rest in("),",")","]),"): continue
        last=sp.rstrip(' .!…"')
        if "؟" in sp[-45:] or re.search("توقعوا|خمنوا|فكروا",sp):
            nx=re.match(r'\s+\("((?:[^"\\]|\\.)*)"',L[rows[k+1]]) if k+1<len(rows) else None
            print(f"[{n}] {sp}\n     شاشة: {vis}\n     رسمة: {rest[:230]}\n     اللي بعده: {(nx.group(1) if nx else '')[:110]}")
