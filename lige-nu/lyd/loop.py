"""klipper 20 takter (87 bpm) af Lige Nu: omkvaedets foerste 4 takter + verslinje 5-20. Starten er sangens egen overgang fra 'Peter Pan goer' til omkvaedet, saa loopet er helt naturligt.
Det ene klip ligger inde i videoen, lige foer 'Saa vi bestiller', praecis 20 takter tilbage i sangen. Skriver loop.wav (sang.mp3 laegges ved siden af)"""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample,resample_poly
from scipy.ndimage import minimum_filter1d
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','140','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64');s=lambda t:int(round(t*sr))
T8=8*60/174;S0=121.700;C2=77.386;C1=C2+20*T8;N=1655;TOT=N/30                 # T8 = en takt ved 87 bpm
def x_(a,n): return f[s(a):s(a)+n].copy()
n1=s(C1)-s(S0);n2=int(round(20*T8*sr))-n1;A=x_(S0,n1);B=x_(C2,n2)             # B slutter praecis ved S0
print('S0 %.3f  klip %.3f -> %.3f  slut %.4f (skal vaere S0)  i alt %.4f s = 20 takter'%(S0,C1,C2,C2+n2/sr,(n1+n2)/sr))
n=s(.018);w=np.linspace(0,np.pi/2,n)[:,None];A[-n:]=A[-n:]*np.cos(w)+f[s(C2)-n:s(C2)]*np.sin(w)
x=np.concatenate([A,B]);x=resample(x,int(round(TOT*sr)),axis=0)
G=10**(-1.6/20);LIM=10**(-1.3/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])*G
top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1
g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16')
print('%.4f s'%(len(y)/sr),'top %.3f'%np.abs(y).max(),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
