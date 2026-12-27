"""Where is Aly in the picture at every frame of his Premiere TIMELINE? So a motion clip can sit beside him, or behind him, without guessing.
Timeline frame (60 fps) -> the exact recording frame Premiere shows there -> RVM mask of his body. Reads his project and recording, writes only <out.npz>.
Usage: python tools/body_on_timeline.py <his.prproj> <recording.mp4> <first frame> <end frame> <out.npz> [x0 x1]
In code: m,x0 = masks("out.npz")  (n, 1080, x1-x0), 0..255
  beside him: touch(m,x0,(left,top,right,bottom)) must print 0 for the whole stretch (check the card at its biggest)
  behind him: multiply the clip's alpha of frame k by behind(m,x0,k); that clip is then tied to its exact second: if it moves, make it again
Checked 2026-12-27 on ep1 (V1 clips with no zoom / crop / speed). If he scales or moves a clip in Premiere, the mask must follow the same change first."""
import sys,subprocess,re,os,threading,gzip,numpy as np,xml.etree.ElementTree as ET
T=254016000000
def clips(p,track=0):
    r=ET.fromstring(gzip.decompress(open(p,"rb").read())); ob={e.get("ObjectID"):e for e in r if e.get("ObjectID")}; out=[]
    for i in r.findall("VideoClipTrack")[track].find("ClipTrack/ClipItems").iter("TrackItem"):
        e=ob[i.get("ObjectRef")]; ti=e.find("ClipTrackItem/TrackItem"); c=ob[ob[e.find(".//SubClip").get("ObjectRef")].find("Clip").get("ObjectRef")]
        out.append((int(ti.findtext("Start") or 0),int(ti.findtext("End")),int(c.findtext(".//InPoint") or 0)))
    return sorted(out)
def src(cl,f):                                  # timeline frame -> second in the recording, None on a gap
    t=f*(T//60); return next(((i+t-s)/T for s,e,i in cl if s<=t<e),None)
def body(project,rec,f0,f1,x0=0,x1=1920):
    import onnxruntime as ort
    cl=clips(project); want=[src(cl,f) for f in range(f0,f1)]; assert None not in want,"empty gap inside this stretch"
    assert max(want)-min(want)<(f1-f0)/60+30,"the stretch jumps far inside the recording: split it at the cut"
    a=max(min(want)-.35,0); n=int((max(want)-a)*60)+12; w=x1-x0
    p=subprocess.Popen(["ffmpeg","-hide_banner","-copyts","-ss","%.4f"%a,"-i",rec,"-frames:v",str(n),"-fps_mode","passthrough","-vf",f"crop={w}:1080:{x0}:0,showinfo,format=rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    err=[]; th=threading.Thread(target=lambda:err.append(p.stderr.read())); th.start()
    so=ort.SessionOptions(); so.intra_op_num_threads=8; s=ort.InferenceSession(os.path.join(os.path.dirname(os.path.abspath(__file__)),"models","rvm_mobilenetv3_fp32.onnx"),so,providers=["CPUExecutionProvider"])
    mem=[np.zeros([1,1,1,1],np.float32)]*4; M=[]
    while len(b:=p.stdout.read(w*1080*3))==w*1080*3:
        im=np.frombuffer(b,np.uint8).reshape(1080,w,3).astype(np.float32)/255
        _,ph,*mem=s.run(None,{"src":im.transpose(2,0,1)[None],**{f"r{i+1}i":mem[i] for i in range(4)},"downsample_ratio":np.array([.4],np.float32)}); M.append((ph[0,0]*255).astype(np.uint8))
    th.join(); pts=np.array([float(q) for q in re.findall(r"pts_time:([\d.]+)",err[0].decode("utf8","ignore"))])[:len(M)]
    idx=[int(np.where(pts<=t+.001)[0][-1]) for t in want]; gap=max(t-pts[i] for t,i in zip(want,idx)); assert gap<.035,"recording frame missing"
    return np.stack([M[i] for i in idx])
def masks(p): z=np.load(p); return z["m"],int(z["x0"])
def touch(m,x0,box): l,t,r,b=box; return int((m[:,t:b,max(l-x0,0):max(r-x0,0)]>40).any(0).sum())
def behind(m,x0,k): h=np.ones((1080,1920),np.float32); h[:,x0:x0+m.shape[2]]-=m[k]/255; return h
if __name__=="__main__":
    pr,rec,f0,f1,out=sys.argv[1:6]; x0,x1=map(int,sys.argv[6:8]) if len(sys.argv)>7 else (0,1920)
    m=body(pr,rec,int(f0),int(f1),x0,x1); np.savez_compressed(out,m=m,x0=x0); c=np.where((m>40).any((0,1)))[0]; print(len(m),"frames | his body x %d..%d over the whole stretch"%(x0+c.min(),x0+c.max()) if len(c) else "nobody in the picture")
