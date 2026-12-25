import sys
from PIL import Image
try:
    import fitz
    D=fitz.open(sys.argv[1]); n=len(D)
    def pg(i,s): x=D[i].get_pixmap(matrix=fitz.Matrix(s,s)); return Image.frombytes("RGB",(x.width,x.height),x.samples)
except ImportError:
    import pypdfium2 as P
    D=P.PdfDocument(sys.argv[1]); n=len(D)
    def pg(i,s): return D[i].render(scale=s).to_pil()
out,cols,s=sys.argv[2],int(sys.argv[3]),float(sys.argv[4])
I=[pg(int(k)-1,s) for k in sys.argv[5:]]
w,h=I[0].size; r=-(-len(I)//cols)
S=Image.new("RGB",(w*cols+8*(cols-1),h*r+8*(r-1)),"#888")
for k,i in enumerate(I): S.paste(i,((k%cols)*(w+8),(k//cols)*(h+8)))
S.save(out); print(S.size,n)
