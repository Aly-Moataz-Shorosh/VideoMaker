import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from ep import EP
import soundfile as sf,numpy as np,subprocess; from scipy.signal import butter,sosfilt
R=48000; S='G:/Temp/ram/snd/'; X=[sf.read(S+n+'.wav')[0] for n in ('intro_voices','intro_music','r-intro')]; n=min(map(len,X)); y=sum(x[:n] for x in X); p=np.abs(y).max(1); T=73.01; print('loudest',round(20*np.log10(p.max()),2),'at',round(p.argmax()/R-T,2),'over:',int((p>1).sum()))
hp=lambda q:sosfilt(butter(4,3000,'highpass',fs=R,output='sos'),q,axis=0); d=lambda q,a,b:20*np.log10(np.sqrt(np.mean(q[int(a*R):int(b*R)]**2))+1e-6)
f='projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/montage_work/shannon/intro_full_83s.mp4'; o=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','75.68','-t','3','-i',f,'-vn','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); Z=y[int(T*R):int((T+3)*R)].mean(1)
print('   second | before: all / cymbals | now: all / cymbals')
for t in (.1,.4,.5,.6,.65,.7,.8,.9,1.0,1.2,1.4,1.68,2.0): print(f'   +{t:.2f}   {d(o,t,t+.06):.0f} / {d(hp(o),t,t+.06):.0f}     {d(Z,t,t+.06):.0f} / {d(hp(Z),t,t+.06):.0f}')
