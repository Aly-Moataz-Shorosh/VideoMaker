"""Splits every script line above 40 words at the end of an idea (no word is lost). Run from the knowledge folder: python split_long_lines.py --dry, then without --dry"""
import sys,re,importlib
sys.path.insert(0,'record'); sys.stdout.reconfigure(encoding='utf8')
from ed import Ep
W=lambda s:len(re.sub(r'\[▶[^\]]+\]|\*\*|`','',s).split())
DRY='--dry' in sys.argv; tot=0
for n in range(2,31):
    m=importlib.import_module(f'ep{n:02d}'); e=Ep(n); keys=[k for k,_ in m.REEL]; c=0
    for _,rs in m.S:
        for r in rs:
            s=r[0]
            if W(s)<=40: continue
            best=None
            for x in re.finditer(r'(?<!\.)[.!؟»](?=\s)',s):
                a,b=s[:x.end()],s[x.end():].strip()
                if a.count('**')%2 or a.count('`')%2 or a.count('«')!=a.count('»'): continue
                if any(k in s and k not in a and k not in b for k in keys): continue
                sc=abs(W(a)-W(b))+(6 if x[0]=='؟' else 0)
                if best is None or sc<best[0]: best=(sc,a,b)
            if not best or min(W(best[1]),W(best[2]))<8: print('NO SPLIT',n,s[:60]); continue
            _,a,b=best; c+=1
            if DRY: print(f'[{n}] …{a[-45:]} ‖ {b[:45]}…'); continue
            i=e.i(s); q='"'
            new='("'+b+'", "نفس الصورة")'
            e.after(s,new); e.rep('("'+s+'"','("'+a+'"')
    tot+=c
    if not DRY and c: print(n,c,end=' | '); e.save()
print('split',tot)
