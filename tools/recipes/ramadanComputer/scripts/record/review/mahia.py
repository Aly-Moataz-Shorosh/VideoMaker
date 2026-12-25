"""All the «هو إيه أصلا؟» parts: lines, words, share of the episode, sources. The agreed form = 2-3 lines + a source or a video, then back to the story. python record/review/mahia.py"""
import sys; sys.stdout.reconfigure(encoding="utf8")
import sys,importlib,re
sys.path.insert(0,"record")
from build import EPS
for n in EPS:
    e=importlib.import_module(f"ep{n:02d}"); secs=[s for s,_ in e.S]; tot=sum(len(x[0].split()) for _,r in e.S for x in r)
    k=[i for i,s in enumerate(secs) if "أصلا" in s]
    print(f"\n######## {n} {e.T_}  | sections: {' · '.join(secs)}")
    for i in k:
        r=e.S[i][1]; w=sum(len(x[0].split()) for x in r); src=re.findall(r"E\d+"," ".join(x[1] for x in r))
        print(f"  >> «{secs[i]}» lines {len(r)} · words {w} of {tot} ({100*w//tot}%) · place {i+1}/{len(secs)} · sources {src}")
        for x in r: print("     -",x[0],"⟦"+x[1]+"⟧")
    if not k: print("  >> NONE with أصلا")
