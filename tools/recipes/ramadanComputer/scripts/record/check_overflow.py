import sys
sys.stdout.reconfigure(encoding="utf8")
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="msedge"); p=b.new_page(viewport={"width":695,"height":1006})
    for f in sys.argv[1:]:
     p.goto("file:///"+f.replace("\\","/")); p.wait_for_timeout(1500)
     print("@"+f+"\n" if len(sys.argv)>2 else "",end="")
     print(p.evaluate("""()=>{const o=[];
      document.querySelectorAll('td,th,pre,header,p,li,.chip,b').forEach(e=>{if(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&getComputedStyle(e).display!='inline')o.push(e.tagName+' '+(e.scrollWidth-e.clientWidth)+' '+e.innerText.slice(0,60))});
      document.querySelectorAll('.sc header').forEach(h=>{const a=h.children[1].getBoundingClientRect(),c=h.children[2].getBoundingClientRect();if(c.right>a.left-2)o.push('HEADER '+h.innerText.slice(0,40))});
      return o.length+' problems\\n'+o.slice(0,20).join('\\n')}"""))
    b.close()
