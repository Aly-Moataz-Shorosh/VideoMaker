# spray-grain shading textures (stippled ramps) + paper + film grain for the 'story' look
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
out=Path('../../motion-library/public/projects/mylife/tex'); out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(7)
COL=dict(navy='07063A',royal='1B36C4',blue='2F6BE8',sky='7CCBFF',cream='FFF0D2',peach='FF9C8A',pink='F9BBD0',coral='EE5B4A',violet='7A63D6',teal='1FD1A8',amber='FFB23E')
def rgb(h): return [int(h[i:i+2],16) for i in (0,2,4)]
def stipple(r):
    n=rng.random(r.shape); n2=np.kron(rng.random((r.shape[0]//2+1,r.shape[1]//2+1)),np.ones((2,2)))[:r.shape[0],:r.shape[1]]
    d=np.maximum((n<r**1.35)*1.0,(n2<r**1.7)*1.0)
    a=Image.fromarray((255*(0.74*d+0.26*r)).astype('uint8')).filter(ImageFilter.GaussianBlur(0.55))
    return np.asarray(a)
for s in (256,512,1024):
    yy,xx=np.mgrid[0:s,0:s]/(s-1)
    lin=np.clip(yy,0,1); rad=np.clip(1-np.hypot(xx-.5,yy-.5)*2,0,1)
    for k,r in (('lin',lin),('rad',rad)):
        a=stipple(r)
        for c,h in COL.items():
            im=np.zeros((s,s,4),'uint8'); im[...,:3]=rgb(h); im[...,3]=a
            Image.fromarray(im).save(out/f'{k}_{c}_{s}.png')
# paper: soft fibres, neutral grey (multiply/overlay), and 3 film-grain frames
for i in range(4):
    n=rng.normal(0,1,(960,540)); n=np.asarray(Image.fromarray(n.astype('float32')).resize((1080,1920),Image.BICUBIC))
    f=rng.normal(0,1,(1920,1080))
    g=np.clip(128+ 26*f+ 20*n,0,255).astype('uint8')
    Image.fromarray(g).save(out/f'grain{i}.png')
big=np.asarray(Image.fromarray(rng.normal(0,1,(60,34)).astype('float32')).resize((1080,1920),Image.BICUBIC))
mid=np.asarray(Image.fromarray(rng.normal(0,1,(480,270)).astype('float32')).resize((1080,1920),Image.BICUBIC))
Image.fromarray(np.clip(128+14*big+9*mid,0,255).astype('uint8')).save(out/'paper.png')
print(len(list(out.iterdir())))
