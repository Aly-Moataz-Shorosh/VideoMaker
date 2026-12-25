"""On which PDF page is a script line? (for the ✓ in the notes file). The text of an Arabic PDF comes out reversed and with broken letters, so the pages of all the lines are found together, in order.
python record/review/page_of.py 13 "علبة أي لابتوب"   ·   from page_of import rowof, rowpages"""
import sys,os,importlib,functools,re
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
import fitz,unicodedata,re,glob,functools
M=str.maketrans("أإآٱىةؤئ","اااايهوي")
def N(t):
    t=unicodedata.normalize("NFKC",t); t=re.sub(r"[^\w]","",t).translate(M).replace("ـ","").replace("_","")
    return t.replace("لا","§").lower()
@functools.lru_cache(None)
def pages(n,pat="06_*/*_{:02d}.pdf"):
    return [N(g.get_text()) for g in fitz.open(glob.glob(pat.format(n))[0])]
def find(n,q):
    ws=[w for w in (N(w) for w in q.split()) if w]; r=[]
    for i,t in enumerate(pages(n)):
        pos=[]
        for w in ws:
            a=[m.start() for m in re.finditer(re.escape(w),t)]+[m.start() for m in re.finditer(re.escape(w[::-1]),t)]
            if not a: break
            pos.append(a)
        else:
            sp=min(max(min(p,key=lambda x:abs(x-b)) for p in pos)-min(min(p,key=lambda x:abs(x-b)) for p in pos) for b in pos[0]) if len(pos)>1 else 0
            r.append((sp,i+1))
    return sorted(r)

def find2(n,q):
    """like find, but a word that the PDF never gives back whole (ligature) is left out; returns (hits, words left out)"""
    def inpdf(w): v=N(w); return any(v in t or v[::-1] in t for t in pages(n))
    ws=q.split(); ok=[w for w in ws if inpdf(w)]; lost=[w for w in ws if w not in ok]
    return (find(n," ".join(ok)) if ok else []), lost, len(ok)
@functools.lru_cache(None)
def rows(n):
    m=importlib.import_module(f"ep{n:02d}"); return [(r[0],r[1]) for _,rs in m.S for r in rs]
@functools.lru_cache(None)
def rowpages(n):
    P=pages(n); R=rows(n); W=[[w for w in (N(x) for x in (a+" "+b).split()) if len(w)>2] for a,b in R]
    has=lambda w,t: w in t or w[::-1] in t
    sc=[[sum(has(w,t) for w in ws)/max(len(ws),1) for t in P] for ws in W]
    best=[[0]*len(P) for _ in R]; frm=[[0]*len(P) for _ in R]
    for i in range(len(R)):
        for p in range(len(P)):
            if i==0: best[i][p]=sc[i][p]; continue
            q=max(range(p+1),key=lambda q:(best[i-1][q],q)); best[i][p]=best[i-1][q]+sc[i][p]; frm[i][p]=q
    p=max(range(len(P)),key=lambda p:best[-1][p]); out=[p]
    for i in range(len(R)-1,0,-1): p=frm[i][p]; out.append(p)
    return [x+1 for x in out[::-1]]
def rowof(n,q):
    c=lambda s: re.sub(r"[*\s]+"," ",re.sub(r"\[E\d+\]","",s))
    return [i for i,(a,b) in enumerate(rows(n)) if c(q) in c(a) or c(q) in c(b)]
if __name__=="__main__":
    n=int(sys.argv[1])
    for k in rowof(n,sys.argv[2]): print(f"line {k+1} · page {rowpages(n)[k]} · {rows(n)[k][0][:110]}")
