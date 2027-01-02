import fitz,sys,warnings
warnings.filterwarnings('ignore')
from PIL import Image
ep=int(sys.argv[1]); d=fitz.open(f'06_السكريبتات/الحلقة_{ep:02d}.pdf'); n=len(d); print(ep,n,'pages')
for k in range(0,n,4):
    I=[]
    for p in range(k,min(k+4,n)):
        x=d[p].get_pixmap(dpi=72); I.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
    c=Image.new('RGB',(sum(i.width for i in I),I[0].height),'white');x=0
    for i in I: c.paste(i,(x,0)); x+=i.width
    c.save(f'{sys.argv[2]}/c{ep:02d}_{k//4}.png')
