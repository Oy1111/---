"""klipper udsnittet, laegger loop-soemmen paa et taktslag og begraenser toppene blidt: full_r.wav -> loop.wav"""
import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
f,sr=sf.read('full_r.wav',dtype='float64');s=lambda t:int(round(t*sr))
S0=79.97;N=1657;TOT=N/30                                              # 1657 billeder
x=f[s(S0):s(S0)+int(round(TOT*sr))].copy()
# soem: de sidste 0,62 s toner over i de 0,62 s, der ligger lige foer udsnittet i sangen
L=.62;n=s(L);n2=s(.40);tail=f[s(S0)-n:s(S0)].copy();w=np.linspace(0,np.pi/2,n2)[:,None];seg=x[-n:].copy();seg[:n2]=seg[:n2]*np.cos(w)+tail[:n2]*np.sin(w);seg[n2:]=tail[n2:];x[-n:]=seg
# sand top-begraenser: 4x oversampling, 10 ms fremsyn, koerer rundt i loopet, saa soemmen er ens paa begge sider
G=10**(-.5/20);LIM=10**(-1.3/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])*G;top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1;g=minimum_filter1d(g,k);h=np.hanning(k+2)[1:-1];g=np.convolve(np.pad(g,k//2,'edge'),h/h.sum(),'valid');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, daempet over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16');print(len(y)/sr,'top',round(float(np.abs(y).max()),3),'soem-spring',round(float(np.abs(y[0]-y[-1]).max()),4),'normalt',round(float(np.percentile(np.abs(np.diff(y,axis=0)),99)),4))
