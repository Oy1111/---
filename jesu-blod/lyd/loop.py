"""56 s = 28 takter ved 120 slag i minuttet, ét stykke af sangen uden klip. De sidste 15 ms glider over i det, der ligger lige foer starten, saa loopet er uden knaek"""
import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
import subprocess;subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','130','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64');S0=67.522;s=lambda t:int(round(t*sr));N=s(56.)
x=f[s(S0):s(S0)+N].copy();n=s(.015);w=np.linspace(0,np.pi/2,n)[:,None];x[-n:]=x[-n:]*np.cos(w)+f[s(S0)-n:s(S0)]*np.sin(w)
print('top foer',np.abs(x).max());x=x*10**(-1.0/20);LIM=10**(-1.2/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])
top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1
g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16')
print('%.4f s'%(len(y)/sr),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
