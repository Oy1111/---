"""klipper 33 takter (145 bpm) af Chat Freestyle: omkvaed + vers + omkvaed, og slutter med breaket og droppet lige foer omkvaedet, saa loopet er sangens egen overgang. Skriver loop.wav"""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample,resample_poly
from scipy.ndimage import minimum_filter1d
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64');s=lambda t:int(round(t*sr));T=4*60/145;P=.0188;D=lambda k:P+k*T          # D(k) = taktslag nr. k
S0=D(9)-.640;CUT=D(40)+T/2;IND=D(7)+T/2;N=1639;TOT=N/30                                                       # D(9)=14.915 omkvaed 1; klip paa 3-slaget i sidste takt -> 3-slaget i breaket (samme sted i takten)
print('S0 %.3f  klip %.3f -> %.3f  slut %.3f  laengde %.4f = %.3f takter'%(S0,CUT,IND,S0,CUT-S0+S0-IND,(CUT-IND)/T))
def x_(a,b): return f[s(a):s(a)+int(round((b-a)*sr))].copy()
A=x_(S0,CUT);B=x_(IND,S0);n=s(.012);w=np.linspace(0,np.pi/2,n)[:,None]
A[-n:]=A[-n:]*np.cos(w)+f[s(IND)-n:s(IND)]*np.sin(w)                                                           # kort krydsfade lige foer slaget
x=np.concatenate([A,B]);x=resample(x,int(round(TOT*sr)),axis=0)
G=10**(-1.0/20);LIM=10**(-1.3/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])*G;top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1;g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p];g=g[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16');print('%.4f s'%(len(y)/sr),'top %.3f'%np.abs(y).max(),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
