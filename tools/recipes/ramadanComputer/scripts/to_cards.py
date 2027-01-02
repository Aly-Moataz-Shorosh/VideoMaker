"""conv(n, '''CARDS source''') : the old episode keeps its head, TRY, PROMO, reel and sources; S becomes cards"""
import sys,re,importlib,subprocess
sys.path.insert(0,'record')
A='archive/before_note_174/record'
def conv(n,src):
    old=open(f'{A}/ep{n:02d}.py',encoding='utf8').read()
    code=f"import sys,json;sys.path.insert(0,'record');import importlib;m=importlib.import_module('ep{n:02d}');R=[r[0] for _,x in m.S for r in x];print(json.dumps([[next((a for a in R if k in a),k),p] for k,p in m.REEL],ensure_ascii=False))"
    r=subprocess.run([sys.executable,'-X','utf8','-c',code],capture_output=True,encoding='utf8'); assert r.returncode==0,r.stderr[-500:]
    import json; reel=json.loads(r.stdout.strip().split('\n')[-1])
    reel=[(re.sub(r'^(فاكرين [^؟]*؟ |نرجع [^:.]*[:.] )','',a),b) for a,b in reel]
    i=old.index('\nS = ['); head=old[:i]; tail=old[old.index('\nREEL_TEXT'):]
    head=head.replace('from draw import *','from draw import *\nfrom card import K, sec, make',1)
    j=tail.index('\nREEL = ['); k=tail.index('\nSRC = ['); rest=tail[k:]
    own='' if 'REEL_OWN' in old else '\nREEL_OWN = "كل لقطة هنا متصورة أصلا في الحلقة."'
    new=head+'\nCARDS = [\n'+src.strip('\n')+'\n]\nS = make(CARDS)'+own+tail[:j]+'\nREEL = '+repr(reel)+rest
    p=f'record/ep{n:02d}.py'; compile(new,p,'exec'); open(p,'w',encoding='utf8',newline='\n').write(new)
    r=subprocess.run([sys.executable,'-X','utf8','-c',f"import sys,re;sys.path.insert(0,'record');import ep{n:02d} as m;R=[x for _,c in m.S for x in c];print({n},len(R),'cards',sum(len(x[0].split()) for x in R),'words')"],capture_output=True,encoding='utf8')
    print(r.stdout.strip() or r.stderr[-600:])
