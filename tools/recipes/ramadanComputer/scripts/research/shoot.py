"""Evidence screenshots for the guide: open each source, find the exact sentence, highlight it, save PNG + evidence.json."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf8")
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+"/shots",exist_ok=True)
E=[("E1","https://education.nationalgeographic.org/resource/condensation/","Condensation can also produce water droplets on the outside of soda cans or glasses of cold water")]
JS="""q=>{const n=s=>s.replace(/\\s+/g,' ');const w=document.createTreeWalker(document.body||document.documentElement,4);let t='',m=[];
while(w.nextNode()){const x=w.currentNode;const p=x.parentElement;if(!p||['SCRIPT','STYLE','NOSCRIPT'].includes(p.tagName)||!p.offsetParent)continue;
for(let i=0;i<x.data.length;i++){const c=/\\s/.test(x.data[i])?' ':x.data[i];if(c==' '&&t.endsWith(' '))continue;t+=c;m.push([x,i]);}}
const k=t.indexOf(n(q));if(k<0)return null;const a=m[k],b=m[k+n(q).length-1];const r=document.createRange();r.setStart(a[0],a[1]);r.setEnd(b[0],b[1]+1);
const e=r.startContainer.parentElement;e.scrollIntoView({block:'center'});
for(const x of document.querySelectorAll('body *')){const c=getComputedStyle(x);if((c.position=='fixed'||x.tagName=='DIALOG')&&!x.contains(e))x.style.setProperty('display','none','important')}   // cookie boxes are hidden, never accepted
for(let x=e;x&&x!=document.body;x=x.parentElement)if(x.scrollHeight>x.clientHeight+4&&/auto|scroll/.test(getComputedStyle(x).overflowY))x.scrollTop+=r.getBoundingClientRect().top-x.getBoundingClientRect().top-x.clientHeight/2;
window.scrollBy(0,r.getBoundingClientRect().top-innerHeight/2);
for(let i=0;i<15;i++){const c=r.getClientRects()[0];let x=document.elementFromPoint(c.left+c.width/2,c.top+c.height/2);if(!x||x.contains(e)||e.contains(x))break;while(x.parentElement&&!x.parentElement.contains(e))x=x.parentElement;x.style.setProperty('display','none','important')}   // whatever still covers the sentence
const st=document.createElement('style');st.textContent='::highlight(ev){background:#ffdc00;color:#000}';document.head.appendChild(st);CSS.highlights.set('ev',new Highlight(r));
return t.slice(Math.max(0,k-160),k+n(q).length+160)}"""
ONLY=set(sys.argv[2:])   # python shoot.py sheet.png [E8 E9 ...] = only these ids, the rest kept
# pages that refuse robots: the copy that was read (research/cache) is opened instead, the link stays the public one
LOCAL={}   # {"E7":"page.html"} in research/cache
# the site was down: the archived copy of the same page is photographed
VIEW={}    # {"E8":"https://web.archive.org/..."}
def go(j):
    i,u,q=j;loc=f"{H}/cache/{LOCAL[i]}" if i in LOCAL else None
    if (loc or u).endswith(".pdf"):   # a PDF: find the sentence, highlight it, picture of the page
        import fitz, urllib.request
        r={"id":i,"url":u,"quote":q,"found":False}
        try:
            d=fitz.open(loc) if loc else fitz.open(stream=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=40).read(),filetype="pdf")
            for n,g in enumerate(d):
                h=g.search_for(q)
                if h:
                    g.add_highlight_annot(h);y=max(0,h[0].y0-140);g.get_pixmap(dpi=140,clip=fitz.Rect(0,y,g.rect.width,y+g.rect.width*7/12)).save(f"{H}/shots/{i}.png")
                    t=" ".join(g.get_text().split());k=t.find(q);r.update(found=True,context=f"p.{n+1}: "+t[max(0,k-160):k+len(q)+160]);break
        except Exception as e: r["err"]=str(e)[:200]
        return r
    with sync_playwright() as pw:
        b=pw.chromium.launch(channel="msedge");p=b.new_page(viewport={"width":1200,"height":700})
        r={"id":i,"url":u,"quote":q}
        try:
            p.goto("file:///"+loc.replace("\\","/") if loc else VIEW.get(i,u),timeout=60000,wait_until="domcontentloaded");p.wait_for_timeout(2500)
            p.evaluate("()=>{for(const i of document.querySelectorAll('img[loading=lazy]'))i.loading='eager';document.documentElement.style.scrollBehavior='auto'}");p.wait_for_timeout(1200)   # pictures that load late push the sentence out of the frame (E534)
            r["context"]=p.evaluate(JS,q);r["found"]=bool(r["context"]);p.wait_for_timeout(int(os.environ.get("WAIT","500")))
            if r["found"]: p.evaluate(JS,q);p.wait_for_timeout(120)   # late images/ads move the page: go back to the sentence just before the picture
            p.screenshot(path=f"{H}/shots/{i}.png")
        except Exception as e: r["found"]=False;r["err"]=str(e)[:200]
        b.close();return r
with ThreadPoolExecutor(6) as ex: R=list(ex.map(go,[x for x in E if not ONLY or x[0] in ONLY]))
old={r["id"]:r for r in (json.load(open(H+"/evidence.json",encoding="utf8")) if ONLY else [])};old.update({r["id"]:r for r in R});A=[old[x[0]] for x in E if x[0] in old]
json.dump(A,open(H+"/evidence.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
for r in R: print(r["id"],r["found"],r.get("err",""),(r.get("context") or "")[:330])
from PIL import Image
import numpy as np
for r in R:   # the highlighted sentence must be SEEN in the picture (E534 was "found" and out of the frame)
    if os.path.exists(f"{H}/shots/{r['id']}.png"):
        a=np.asarray(Image.open(f"{H}/shots/{r['id']}.png").convert("RGB")).astype(int)
        if ((a[...,0]>205)&(a[...,1]>180)&(a[...,2]<140)&(a[...,0]-a[...,2]>70)).sum()<60: print("NO YELLOW LINE IN THE PICTURE:",r["id"])
ims=[Image.open(f"{H}/shots/{r['id']}.png").resize((480,280)) for r in R if os.path.exists(f"{H}/shots/{r['id']}.png")]
c=Image.new("RGB",(1920,280*(-(-len(ims)//4))),"white")
for k,i in enumerate(ims): c.paste(i,((k%4)*480,(k//4)*280))
c.save(sys.argv[1])
