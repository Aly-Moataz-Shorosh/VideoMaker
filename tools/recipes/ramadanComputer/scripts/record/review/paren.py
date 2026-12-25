"""Code, brackets and quotes glued to English words in plain text: the Arabic direction moves the bracket to the wrong side. Fix = backticks. python record/review/paren.py -> prints nothing"""
import sys,re,importlib
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
BAD=re.compile(r"[A-Za-z0-9_][(\[\"]|[)\]\"][A-Za-z0-9_]|\"[A-Za-z0-9]|[A-Za-z0-9]\"|\([0-9A-Za-z+−][^)]*[=+÷×][^)]*\)|[A-Za-z]+\.[a-z]+\(")
for n in range(0,31):
    try: ep=importlib.import_module(f"ep{n:02d}")
    except Exception: continue
    T=[("NEED",ep.NEED)]+[("CTX",x) for x in ep.CTX]
    for t in ep.TRY: T+=[("TRY",t[0]),("TRY",t[1]),("TRYwarn",t[3])]+[("TRYvid",v[1]) for v in t[2]]
    for name,rows in ep.S:
        for r in rows: T+=[("say",r[0]),("see",r[1])]
    for r in ep.REEL: T+=[("reel",r[1])]
    for a,b in ep.SRC: T.append(("src",b))
    for k,x in T:
        x=re.sub(r"\[E\d+\]","",x or ""); y=re.sub(r"`[^`]+`","§",x)
        for m in BAD.finditer(y): s=max(0,m.start()-30); print(f"{n:02d} {k:7}",y[s:m.end()+40])
import pages
for i,p in enumerate(pages.P):
    y=re.sub(r"`[^`]+`","§",str(p))
    for m in BAD.finditer(y): s=max(0,m.start()-30); print("pages",i,y[s:m.end()+40])
