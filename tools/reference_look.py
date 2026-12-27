"""Colour look from a reference picture (dark, teal-green shadows, warm skin) as a 3D LUT (.cube) for Lumetri > Creative > Look, or tools/premiere_layers.py "adjust".
Usage: python tools/reference_look.py <out.cube>
Skin is split from the background by Lab a (redness): in Premiere's picture of Ramadan ep1 the wall is a < 1, skin a > 7. Skin keeps its own hue; only the background goes teal.
The lightness curves are smooth and never steeper than about 1 on the wall's range: a steep part drew wavy contours on the bright wall (2026-12-27)."""
import sys,numpy as np,cv2
def smooth(xs,ys):                              # monotone cubic (Fritsch-Carlson), no kinks
    x,y=np.array(xs,float),np.array(ys,float); h=np.diff(x); d=np.diff(y)/h; m=np.r_[d[0],[0 if a*b<=0 else 2*a*b/(a+b) for a,b in zip(d[:-1],d[1:])],d[-1]]
    def f(q):
        i=np.clip(np.searchsorted(x,q,"right")-1,0,len(h)-1); t=(q-x[i])/h[i]; return (2*t**3-3*t**2+1)*y[i]+(t**3-2*t**2+t)*h[i]*m[i]+(3*t**2-2*t**3)*y[i+1]+(t**3-t**2)*h[i]*m[i+1]
    return f
BG=smooth([0,10,20,30,45,60,75,88,95,100],[1.5,6,12,18.5,28.5,38.5,48.5,58.5,70,88]); SK=smooth([0,10,25,45,60,75,88,100],[1.5,6,18,35,48.5,62,76,93])
TA=smooth([0,10,30,50,75,100],[-1.5,-4,-8.5,-10.5,-11,-5]); TB=smooth([0,10,30,50,75,100],[-1.2,-1.4,-1.2,-.6,.6,.8]); ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def grade(rgb):                                 # float RGB 0..1, any shape (...,3)
    L,a,b=cv2.cvtColor(rgb.astype(np.float32).reshape(-1,1,3),cv2.COLOR_RGB2LAB).reshape(-1,3).astype(float).T
    skin=ss(a,1.8,6.5)*ss(b,-2,5)*ss(L,8,34); L3=BG(L)*(1-skin)+SK(L)*skin
    a2=(a*.6+TA(L3))*(1-skin)+a*.93*skin; b2=(b*.38+TB(L3))*(1-skin)+b*.93*skin
    return cv2.cvtColor(np.stack([L3,a2,b2],1).astype(np.float32).reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(rgb.shape).clip(0,1)
if __name__=="__main__":
    n=33; g=np.linspace(0,1,n); B,G,R=np.meshgrid(g,g,g,indexing="ij"); t=grade(np.stack([R,G,B],-1).reshape(-1,3))
    with open(sys.argv[1],"w",newline="\n") as f: f.write('TITLE "reference_look"\nLUT_3D_SIZE %d\n'%n); f.writelines("%.6f %.6f %.6f\n"%tuple(q) for q in t)
