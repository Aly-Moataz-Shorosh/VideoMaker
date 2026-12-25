"""Arabic words on a drawing that he says for the first time only later in the same episode. python record/review/ar_first.py"""
import sys,re,importlib,html
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
from build import EPS
AR=re.compile("[\u0621-\u064a]+")
def norm(w):
    w=re.sub("[\u064b-\u0652\u0640]","",w); w=re.sub("[أإآ]","ا",w).replace("ى","ي").replace("ة","ه")
    for p in ("وال","بال","لل","فال","ال"):
        if w.startswith(p) and len(w)-len(p)>=3: w=w[len(p):]; break
    return w
def stem(w):
    w=norm(w)
    if len(w)>4 and w[0] in "وفبل": w=w[1:]
    return w[:-1] if len(w)>4 and w[-1] in "هي" else w
say=[]; draws=[]
for n in EPS:
    e=importlib.import_module(f"ep{n:02d}")
    for t,r in e.S:
        for x in r:
            k=len(say); say.append((n,x[0]))
            if len(x)>2: draws.append((k,n,x[0]," ".join(html.unescape(m) for m in re.findall(r"<text[^>]*>([^<]*)</text>",x[2]))))
first={}
for k,(n,s) in enumerate(say):
    for w in AR.findall(s):
        for q in {norm(w),stem(w)}: first.setdefault(q,k)
c=0
for k,n,s,lab in draws:
    late=[]
    for w in dict.fromkeys(AR.findall(lab)):
        a,b=norm(w),stem(w)
        if len(a)<3: continue
        f=min(first.get(a,10**6),first.get(b,10**6))
        if f>k and f<10**6 and say[f][0]==n: late.append(f"{w} (+{f-k})")      # said later in the same episode
    if late: c+=1; print(f"[{n}] {s[:95]}\n      {' · '.join(late)}")
print(c)
