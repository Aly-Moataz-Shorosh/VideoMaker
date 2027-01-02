"""python clips.py KEEP  : for an episode keep only these clips; 'name<5' takes the clip from episode 5"""
import sys,re
p='record/instead.py'
def keep(n,names):
    L=open(p,encoding='utf8').read().split('\n'); want=[x.split('<') for x in names]; got=set(); out=[]; first=None
    row=lambda l: re.match(r'\((\d+), (\[.*?\]), "([^"]+)", "([^"]{11})"',l)
    move=[]
    for l in L:
        m=row(l)
        if m and int(m[1])==n:
            if first is None: first=len(out)
            if [m[3]] in want: got.add(m[3]); out.append(l)
            continue
        if m and [m[3],m[1]] in want: got.add(m[3]); move.append(l.replace(f'({m[1]}, {m[2]}',f'({n}, []',1)); continue
        out.append(l)
    out[first:first]=move
    miss=[w for w in want if w[0] not in got]; assert not miss,miss
    open(p,'w',encoding='utf8',newline='').write('\n'.join(out))
def drawn(n,items):
    t=open(p,encoding='utf8').read(); v='['+', '.join(f'("{a}", "")' for a in items)+']'
    i=t.index('\nD = ') if '\nD = ' in t else t.index('D = {')
    m=re.search(rf'(?m)^(\s*){n}: \[',t[i:])
    if m:
        a=i+m.start(); b=t.index('],',a)+1 if t.find('],',a)>0 else t.index(']',a)+1
        t=t[:a]+f'{m[1]}{n}: {v}'+t[b:]
    open(p,'w',encoding='utf8',newline='').write(t)
