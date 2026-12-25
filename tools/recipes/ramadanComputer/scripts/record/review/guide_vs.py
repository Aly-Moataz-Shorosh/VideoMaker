"""Every number and English word of the one-page guide (record/pages.py) must exist in the script of the same episode. python record/review/guide_vs.py"""
import sys,re,importlib
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
import pages
for n,p in pages.P.items():
    ep=importlib.import_module(f"ep{n:02d}")
    S=" ".join(str(v) for _,q in ep.S for l in q for v in l)+" "+ep.NEED+" "+" ".join(ep.CTX)+" "+str(ep.TRY)
    s=re.sub(r"[,،]","",S)
    parts=[("idea",p["idea"]),("what",p["what"]),("end",p["end"]),("later",p["later"] or ""),("note",p["note"] or "")]+[("say",a+" || "+b) for a,b in p["say"]]+[("reel",str(p["reel"][0]))]
    for k,t in parts:
        u=re.sub(r"\(الحلقة \d+\)|الحلقة \d+","",t)
        nums=[x for x in re.findall(r"\d[\d,\.]*\d|\d",u)]
        bad=[x for x in nums if x.replace(",","") not in s]
        eng=[w for w in re.findall(r"[A-Za-z][A-Za-z\-]{2,}",u) if w.lower() not in S.lower()]
        if bad or eng: print(f"{n:02d} {k:5} {bad} {eng} :: {t[:150]}")
