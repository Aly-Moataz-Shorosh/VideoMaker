"""Equations written as plain text: the Arabic direction can turn them around. Fix = backticks. python record/review/eqs.py"""
import sys,re,importlib
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
OP=re.compile(r"[=÷×+−<>→←]")
for n in range(0,31):
    try: ep=importlib.import_module(f"ep{n:02d}")
    except Exception as e: continue
    T=[("NEED",ep.NEED)]+[("CTX",x) for x in ep.CTX]
    for t in ep.TRY: T+=[("TRY",t[0]),("TRY",t[1]),("TRYwarn",t[3])]+[("TRYvid",v[1]) for v in t[2]]
    for name,rows in ep.S:
        for r in rows: T+=[("say",r[0]),("see",r[1])]
    for r in ep.REEL: T+=[("reel",r[1])]
    for a,b in ep.SRC: T.append(("src",b))
    for k,x in T:
        x=re.sub(r"\[E\d+\]","",x or "")
        if OP.search(x):
            for m in OP.finditer(x):
                s=max(0,m.start()-28); print(f"{n:02d} {k:7}", x[s:m.end()+28].replace("\n"," ")); break
