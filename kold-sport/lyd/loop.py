"""koer i en mappe med sangen som sang.wav (48 kHz stereo); skriver loop.wav. klipper 26 takter (113 bpm) af Kold Sport, laegger soemmen lige foer "Nej", tilpasser til hele billeder og begraenser toppene blidt"""
import soundfile as sf,numpy as np,sys
from scipy.signal import resample,resample_poly
from scipy.ndimage import minimum_filter1d
f,sr=sf.read('sang.wav',dtype='float64',frames=48000*90);s=lambda t:int(round(t*sr));T=240/113;S0=8.25;N=1657;TOT=N/30;D=26*T
x=f[s(S0):s(S0+D)].copy();L=.075;n=s(L);tail=f[s(S0)-n:s(S0)];w=np.linspace(0,np.pi/2,n)[:,None];x[-n:]=x[-n:]*np.cos(w)+tail*np.sin(w)
x=resample(x,int(round(TOT*sr)),axis=0)                                                           # 0,02 % langsommere, saa loopet er praecis 1657 billeder
G=10**(-.5/20);LIM=10**(-1.3/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]])*G;top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1;g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p];g=g[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1);d=(r.random(y.shape)-r.random(y.shape))/32768;sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16');print(len(y)/sr,'top %.3f'%np.abs(y).max(),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
