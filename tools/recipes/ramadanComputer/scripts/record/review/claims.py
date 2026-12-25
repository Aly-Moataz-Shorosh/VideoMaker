"""Every spoken line that has a source, next to the original sentence of the source. Read them one by one: does the sentence say THIS, or something near it?
python record/review/claims.py 7 8"""
import sys; sys.stdout.reconfigure(encoding="utf8")
import sys,importlib,re,json
sys.path.insert(0,"record"); ev=json.load(open("research/evidence.json",encoding="utf8"))
if isinstance(ev,list): ev={x.get("id") or x.get("e"):x for x in ev}
sh=open("research/shoot.py",encoding="utf8").read(); i=sh.index("E=["); g={}; exec(sh[i:sh.index("LOCAL=",i)].split("\nJS=")[0],g); Q={a:(u,q) for a,u,q in g["E"]}
for n in map(int,sys.argv[1:]):
    e=importlib.import_module(f"ep{n:02d}"); print(f"##### {n}")
    for s,r in e.S:
        for x in r:
            m=re.findall(r"E\d+",x[1])
            if m:
                print("*",x[0])
                for k in m: print("    ",k,Q.get(k,("?","?"))[0][:90],"|",Q.get(k,("?","(not in shoot.py list) "+str(ev.get(k))[:300]))[1])
