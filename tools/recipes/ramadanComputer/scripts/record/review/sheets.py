"""The pages of the script PDFs, 4 on a sheet. python record/review/sheets.py <out folder> 7 8"""
import fitz,sys,glob
from PIL import Image
out=sys.argv[1]
for n in map(int,sys.argv[2:]):
    d=fitz.open(glob.glob(f"06_*/*_{n:02d}.pdf")[0]); I=[]
    for g in d:
        p=g.get_pixmap(dpi=78); I.append(Image.frombytes("RGB",(p.width,p.height),p.samples))
    for k in range(0,len(I),4):
        q=I[k:k+4]; c=Image.new("RGB",(sum(i.width for i in q)+6*(len(q)-1),max(i.height for i in q)),"#888"); a=0
        for i in q: c.paste(i,(a,0)); a+=i.width+6
        c.save(f"{out}/e{n:02d}_{k//4}.png")
    print(n,len(I),end=" | ")
