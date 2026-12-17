"""Sound of the whole FINAL timeline (voice untouched, only gain): voice + song + low bed + sfx -> work/mix.wav, work/sfx.wav ; then pilot windows."""
import subprocess, glob, numpy as np, wave, sys
SR=48000; FPS=30; F0,SONG,SRC=2978,314,8298; TOT=(SRC+SONG)/FPS; N=int(TOT*SR)
LIB='../../motion-library/public/sfx/'
def load(p,a=0,d=None):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def fade(x,i,o):
    i,o=int(i*SR),int(o*SR); x=x.copy()
    if i: x[:i]*=np.linspace(0,1,i)[:,None]
    if o: x[-o:]*=np.linspace(1,0,o)[:,None]
    return x
def put(dst,x,t):
    s=int(round(t*SR)); 
    if s<0: x=x[-s:]; s=0
    e=min(len(dst),s+len(x)); dst[s:e]+=x[:e-s]
db=lambda v:10**(v/20)
tl=lambda s:s if s<F0/FPS else s+SONG/FPS          # source second -> timeline second
sg=lambda s:F0/FPS+s                                 # song second -> timeline second
voice=np.zeros((N,2),np.float32); v=load('input/EDITED.mp4'); k=int(F0/FPS*SR); g=int(.004*SR)
put(voice,fade(v[:k],0,.004),0); put(voice,fade(v[k:],.004,0),(F0+SONG)/FPS)
song=np.zeros((N,2),np.float32); put(song,fade(load(glob.glob('input/Ahmed*.mp4')[0],99.75,SONG/FPS),.05,.35),F0/FPS)
# bed: 8.5 dB steps under him; gone before the song, back after it
bed=np.zeros((N,2),np.float32); b=load('assets/suno/story_bed_8a34.mp3'); L=len(b)/SR-3; t=0
while t<TOT: put(bed,fade(b,1.5 if t else .4,3),t); t+=L
env=np.ones(N); T=np.arange(N)/SR
env*=np.interp(T,[0,97.6,99.1,sg(0),sg(10.2),sg(12.2),TOT],[1,1,0,0,0,1,1]); bed*=env[:,None].astype(np.float32)
sfx=np.zeros((N,2),np.float32)
def fx(n,t,gain,a=0,d=None,fi=0,fo=.03):
    p=n if '/' in n else LIB+n+'.wav'; x=load(p,a,d); pk=np.abs(x).max()+1e-9; put(sfx,fade(x/pk*db(gain+9),fi,min(fo,len(x)/SR/2)),t)
exec(open('work/sfx_plan.py',encoding='utf8').read(),globals())
out=voice*db(0)+song*db(-.5)+bed*db(-13)+sfx
G=db(-6.5); out*=G
pk=np.abs(out).max(); print('peak dB',20*np.log10(pk))
if pk>db(-1): # soft knee only on rare peaks
    m=np.abs(out); th=db(-3); over=m>th; out[over]=np.sign(out[over])*(th+(db(-1)-th)*np.tanh((m[over]-th)/(db(-1)-th)))
def save(p,x):
    w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
save('work/mix.wav',out); save('work/sfx.wav',sfx*G)
gap=np.zeros((int(.4*SR),2),np.float32); W=[(0,450),(2884,3292),(4084,4617)]; parts=[]
for i,(a,e) in enumerate(W):
    parts.append(fade(out[int(a/FPS*SR):int(e/FPS*SR)],.02,.03)); 
    if i<len(W)-1: parts.append(gap)
save('work/pilot/pilot.wav',np.concatenate(parts))
