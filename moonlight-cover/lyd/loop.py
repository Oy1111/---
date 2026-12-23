"""klipper 27 takter (119 bpm) af Moonlight: omkvaedets foerste halvdel + vers 1 fra 'Har ikk noget' + broen, som selv gaar over i omkvaedet, saa loopet er sangens egen overgang.
Det ene klip ligger midt i videoen lige foer 'Har ikk', praecis 27 takter tilbage i sangen. Skriver loop.wav (sang.mp3 laegges ved siden af)"""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample,resample_poly
from scipy.ndimage import minimum_filter1d
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','100','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64');s=lambda t:int(round(t*sr))
L27=27*240/119;N=1634;TOT=N/30;S0=64.36;C1=80.225;C2=C1-L27               # start i omkvaedet, klip ud, klip ind (vers)
n1=s(C1)-s(S0);n2=int(round(L27*sr))-n1;A=f[s(S0):s(S0)+n1].copy();B=f[s(C2):s(C2)+n2].copy()
# finjuster klippet: samme trommeslag i de to stykker
a=f[s(C1)-s(.9):s(C1)+s(.9)].mean(1);best=(-1,0)
for d in range(-s(.012),s(.012),2):
    b=f[s(C2)-s(.9)+d:s(C2)+s(.9)+d].mean(1);c=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
    if c>best[0]: best=(c,d)
print('bedste forskydning %.2f ms, lighed %.3f'%(best[1]/48,best[0]))
print('S0 %.3f  klip %.3f -> %.3f  slut %.4f (skal vaere S0)  i alt %.4f s = 27 takter'%(S0,C1,C2,C2+n2/sr,(n1+n2)/sr))
n=s(.150);w=np.linspace(0,np.pi/2,n)[:,None];A[-n:]=A[-n:]*np.cos(w)+f[s(C2)-n:s(C2)]*np.sin(w)
x=np.concatenate([A,B]);x=resample(x,int(round(TOT*sr)),axis=0)
print('top foer',np.abs(x).max());G=10**(-1.0/20);LIM=10**(-1.2/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])*G
top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1
g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16')
print('%.4f s'%(len(y)/sr),'top %.3f'%np.abs(y).max(),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
