"""THE SYSTEM 3:00-4:00 sped up into the monitor (9.2 s): every text line, number, name, picture blurred; flat UI stays sharp.
Frames are never written unblurred to disk."""
import cv2, numpy as np, subprocess, sys
SRC='input/THE SYSTEM.mp4'; A,B=180.0,240.0; N=276; W,H=960,540
def detect(g, full, fullc=None):
    """inverse mask: EVERYTHING with detail (text, numbers, names, pictures, chart labels) is blurred;
    flat areas stay sharp, and so do big solid coloured shapes (chart bars, panels) with no writing inside"""
    gr=cv2.morphologyEx(full,cv2.MORPH_GRADIENT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
    edge=(gr>8).astype(np.uint8)*255
    m=cv2.dilate(edge,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)))
    if fullc is not None:
        hsv=cv2.cvtColor(fullc,cv2.COLOR_BGR2HSV); col=((hsv[...,1]>45)&(hsv[...,2]>60)).astype(np.uint8)
        n,lab,st,_=cv2.connectedComponentsWithStats(col)
        keep=np.zeros_like(col)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if a<2500 or w<40 or h<14: continue
            sh=(lab[y:y+h,x:x+w]==i).astype(np.uint8)
            inner=cv2.erode(sh,np.ones((5,5),np.uint8))
            if inner.sum()<1500: continue
            if (edge[y:y+h,x:x+w][inner>0]>0).mean()>0.004: continue      # writing inside -> stays blurred
            keep[y:y+h,x:x+w]|=cv2.dilate(sh,np.ones((5,5),np.uint8))
        # text right next to a bar is still blurred: keep only the shape itself, then re-add text halos
        txt=cv2.dilate(cv2.bitwise_and(edge,255-cv2.dilate(keep*255,np.ones((7,7),np.uint8))),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)))
        m=np.where(keep>0,txt,m)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
cap=cv2.VideoCapture(SRC); fps=cap.get(cv2.CAP_PROP_FPS)
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','../../motion-library/public/projects/mylife/system_sel.mp4'],stdin=subprocess.PIPE)
frames=[]; masks=[]
for k in range(N):
    t=A+(B-A)*k/N; cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=cap.read()
    fo=f; full=cv2.cvtColor(cv2.resize(f,(1920,1080)),cv2.COLOR_BGR2GRAY); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA); frames.append(f); masks.append(detect(None,full,cv2.resize(fo,(1920,1080))))
cov=[]
for k,f in enumerate(frames):
    m=masks[k].copy()
    for j in (k-2,k-1,k+1,k+2):
        if 0<=j<N: m=cv2.bitwise_or(m,masks[j])        # neighbours: nothing slips while it scrolls
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    px=cv2.resize(cv2.resize(f,(W//12,H//12),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)
    bl=cv2.GaussianBlur(px,(0,0),6)
    m=(m>0).astype(np.uint8)*255; mm=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.0; mm=np.maximum(mm,(m[...,None]>0)*1.0)
    o=(f*(1-mm)+bl*mm).astype(np.uint8); cov.append(m.mean()/255)
    og=cv2.cvtColor(cv2.resize(o,(1920,1080)),cv2.COLOR_BGR2GRAY)
    left=cv2.morphologyEx(og,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>24
    left=cv2.resize(left.astype(np.uint8),(W,H))>0; left&=(m==0)
    if left.mean()>0.0005: print('frame',k,'sharp detail left %.4f'%left.mean())
    # residual check: anything still text-like?
    out.stdin.write(o.tobytes())
out.stdin.close(); out.wait(); print('done, blurred share avg %.2f min %.2f max %.2f'%(np.mean(cov),min(cov),max(cov)))
