# every overlay clip on the timeline: how its transparency is stored, and whether the export shows the black striped blocks
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys,glob,struct,subprocess,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.'); from tracks import tracks
P=glob.glob('../../../../projects/2026-12-07*/input/' + EP + '/' + EP + ' montage*.prproj')[-1]; D=tracks(P); V=sys.argv[1]
def kind(f):
    if f[-3:].lower() not in('mov',): return f[-3:]
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:v','-c','copy','-frames:v','1','-f','data','-'],capture_output=True).stdout
    if p[4:8]!=b'icpf': return p[:8].hex() if p else 'none'
    return {0:'no alpha',1:'alpha 8',2:'alpha 16'}[p[8+17]&15]
def blocks(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-vf','format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'uint8').reshape(1080,1920)[:1072].reshape(67,16,240,8).mean(3).astype(int)   # rows of 16, columns of 8
    dark=(a<12).sum(1); top=a.max(1); return int(((dark>=12)&(dark<16)&(top>30)&(np.partition(a,-3,axis=1)[:,-3,:]<14)).sum())
C=[(k,a,b,n,f) for k in ('V2','V5','V6','V7') for a,b,i,n,f in D.get(k,[])]
K={f:None for *_,f in C}
with ThreadPoolExecutor(10) as p:
    for f,x in zip(K,p.map(kind,K)): K[f]=x
    T=[(j,a+(b-a)*q) for j,(k,a,b,n,f) in enumerate(C) for q in (.2,.4,.6,.8)]; R=list(p.map(lambda x:blocks(x[1]),T))
S={}
for (j,t),r in zip(T,R): S.setdefault(j,[]).append(r)
from collections import Counter
cnt=Counter()
for j,(k,a,b,n,f) in enumerate(C):
    bad=max(S[j])>25; cnt[(K[f],bad)]+=1; print(f'{k} {int(a//60):02d}:{a%60:05.2f}-{int(b//60):02d}:{b%60:05.2f} {n:26s} {K[f]:9s} blocks {S[j]} {"<<<" if bad else ""}')
print(cnt); json.dump([(c[0],c[1],c[2],c[3],K[c[4]],S[j]) for j,c in enumerate(C)],open('C:/Users/alymo/AppData/Local/Temp/claude/s/775713200618/scratchpad/glitch.json','w'))
