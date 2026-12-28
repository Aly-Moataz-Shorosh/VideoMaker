import warnings; warnings.filterwarnings('ignore')
import sys,subprocess,numpy as np,torch,torchaudio.compliance.kaldi as K,onnxruntime as ort; sys.stdout.reconfigure(encoding='utf-8')
s=ort.InferenceSession('wesp.onnx',providers=['CPUExecutionProvider']); inp=s.get_inputs()[0].name
def E(f,a,d):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f,'-t',str(d),'-ac','1','-ar','16000','-af','highpass=f=200,lowpass=f=3400','-f','f32le','-'],capture_output=True).stdout,np.float32); w=torch.from_numpy(x.copy())[None]*32768
    f=K.fbank(w,num_mel_bins=80,frame_length=25,frame_shift=10,dither=0.,sample_frequency=16000,window_type='hamming',use_energy=False); f=(f-f.mean(0,keepdim=True))[None].numpy(); v=s.run(None,{inp:f})[0].flatten(); return v/np.linalg.norm(v)
L={'talk1941 the sentence':('../ein.m4a',474,8.6),'talk1941 A':('../ein.m4a',20,40),'talk1941 B':('../ein.m4a',280,40),'talk1941 C':('../ein.m4a',400,60),'AIP E=mc2':('voice1.mp3',0,60),'AIP Jews 1940s':('voice2.mp3',0,60),'Shannon':('G:/Temp/ram/ppl/shannon.wav',0,3),'Hopper':('G:/Temp/ram/ppl/hop2.wav',0,3.2),'Jobs':('G:/Temp/ram/ppl/jobs.wav',0,4.3),'Vsauce':('G:/Temp/ram/ppl/v_teach.wav',0,5.2),'suaal A':('../suaal.m4a',557,40),'suaal B':('../suaal.m4a',3600,40),'suaal sentence':('../suaal.m4a',6343,9),'waleed':('G:/Temp/ram/ppl/waleed.wav',0,4.4)}
V={k:E(*q) for k,q in L.items()}
for a in ('talk1941 the sentence','talk1941 A','talk1941 C','AIP E=mc2','AIP Jews 1940s','suaal sentence'): print(f'{a:22s}',' | '.join(f'{b} {float(V[a]@V[b]):.2f}' for b in V if b!=a))
