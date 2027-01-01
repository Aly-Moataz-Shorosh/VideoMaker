"""apply edits by line index of the ORIGINAL episode (the numbers printed by v.py on the backup)"""
import ast,sys,re,importlib.util
R="E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/projects/2026-12-07 youtube ramadanComputer/knowledge/record"
sys.path.insert(0,R); sys.stdout.reconfigure(encoding='utf8')
import ed
q=lambda s:'"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
def rows(text):
    """every S row: (first line no, last line no, tuple node)"""
    t=ast.parse(text); out=[]
    for n in t.body:
        if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='S':
            for sec in n.value.elts:
                for r in sec.elts[1].elts: out.append(r)
    return out
class X(ed.Ep):
    def __init__(s,n):
        super().__init__(n); s.ch={}; s.ins={}; s.dr=set(); s.tx='\n'.join(s.t); s.r=rows(s.tx); s.lb=[l.encode('utf8') for l in s.t]; s.used=set()
        for r in s.r: assert r.lineno==r.end_lineno,(n,r.lineno)
        assert len({r.lineno for r in s.r})==len(s.r)
    def lit(s,i,k):
        e=s.r[i].elts[k]; return s.lb[e.lineno-1][e.col_offset:e.end_col_offset].decode('utf8')
    def val(s,i,k): 
        e=s.r[i].elts[k]; return e.value if isinstance(e,ast.Constant) else None
    def e(s,i,say=None,pic=None,draw=None): s.ch.setdefault(i,{}).update({k:v for k,v in ((0,say),(1,pic),(2,draw)) if v is not None}); return s
    def sub(s,i,k,a,b):
        c=s.ch.setdefault(i,{}); v=c.get(k) or s.val(i,k); assert v.count(a)==1,(s.n,i,k,v.count(a),a,v[:200]); c[k]=v.replace(a,b); return s
    def say(s,i,a,b): return s.sub(i,0,a,b)
    def pic(s,i,a,b): return s.sub(i,1,a,b)
    def add(s,i,say,pic,draw=None): s.ins.setdefault(i,[]).append((say,pic,draw)); return s     # after row i
    def drop_(s,*i): s.dr|=set(i); return s
    def apply(s):
        for i in range(len(s.r)):
            r=s.r[i]; ln=r.lineno-1; L=s.t[ln]; b=s.lb[ln]
            head=b[:r.col_offset].decode('utf8'); tail=b[r.end_col_offset:].decode('utf8')
            parts=[s.lit(i,k) for k in range(len(r.elts))]; c=s.ch.get(i,{})
            for k in (0,1):
                if k in c: parts[k]=q(c[k])
            if 2 in c: parts=parts[:2]+([c[2]] if c[2] else [])
            new=[] if i in s.dr else ['('+', '.join(parts)+')']
            for a,p,d in s.ins.get(i,[]): new.append('('+', '.join([q(a),q(p)]+([d] if d else []))+')')
            s.t[ln]=(head,new,tail)
        out=[]
        for l in s.t:
            if isinstance(l,str): out.append(l); continue
            head,new,tail=l
            if not new:
                if tail.strip().startswith(']'):   # the last row of a section left: its closing goes to the row before
                    out[-1]=out[-1].rstrip().rstrip(',')+tail
                elif head.strip(): raise SystemExit('dropping the first row of a section on one line')
                continue
            for k,x in enumerate(new): out.append((head if k==0 else ' ')+x+(tail if k==len(new)-1 else ','))
        s.t=out; return s
    def setline(s,name,value):
        i=next(i for i,l in enumerate(s.t) if l.startswith(name+' = ')); s.t[i]=f'{name} = {value}'; return s
    def reel(s,a,b): return s.rep(a,b)
    def cards(s,keep):
        """TRY keeps only the computer-screen cards"""
        x='\n'.join(s.t); t=ast.parse(x); n=next(n for n in t.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='TRY')
        L=x.split('\n'); B=[l.encode('utf8') for l in L]; old=[]
        for c in n.value.elts:
            if c.elts[0].value in keep:
                src=ast.get_source_segment(x,c); old.append(' '+src)
        miss=set(keep)-{c.elts[0].value for c in n.value.elts}; assert not miss,miss
        s.t=L[:n.lineno-1]+(['TRY = [']+[o+',' for o in old]+[']'] if old else ['TRY = []'])+L[n.end_lineno:]; return s
