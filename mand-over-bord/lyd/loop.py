"""56,73 s = 26 takter (104 slag) ved 110 slag i minuttet: omkvaed 1 (74,197-87,288) + 100,379-144,015. Klippet imellem er samme beat 6 takter senere, saa det ikke hoeres.
De sidste 15 ms glider over i det, der ligger lige foer starten. Til sidst straekkes 6 ms, saa laengden er praecis 1702 billeder ved 30 fps."""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','160','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64'); B=60/110; S0=74.197; K=S0+24*B; J=S0+48*B; E=J+80*B; s=lambda t:int(round(t*sr))
n=s(.012); w=np.linspace(0,np.pi/2,n)[:,None]
a=f[s(S0):s(K)].copy(); b=f[s(J):s(E)].copy(); a[-n:]=a[-n:]*np.cos(w)+f[s(J)-n:s(J)]*np.sin(w); x=np.concatenate([a,b])
n=s(.015); w=np.linspace(0,np.pi/2,n)[:,None]; x[-n:]=x[-n:]*np.cos(w)+f[s(S0)-n:s(S0)]*np.sin(w)
N=int(round(1702/30*sr)); q=np.arange(N)*len(x)/N; i=q.astype(int); u=(q-i)[:,None]; p=lambda k:x[(i+k)%len(x)]
x=((-u**3+2*u*u-u)*p(-1)+(3*u**3-5*u*u+2)*p(0)+(-3*u**3+4*u*u+u)*p(1)+(u**3-u*u)*p(2))/2
print('top foer',np.abs(x).max()); x=x*10**(-1.0/20); LIM=10**(-1.2/20); p=s(.5); y=np.concatenate([x[-p:],x,x[:p]])
top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1); top=np.maximum(top,np.roll(top,1)); g=np.minimum(1,LIM/np.maximum(top,1e-9)); k=s(.010)|1
g=minimum_filter1d(g,k); h=np.hanning(k); h/=h.sum(); g=np.convolve(g,h,'same'); y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1); d=(r.random(y.shape)-r.random(y.shape))/32768; sf.write('loop.wav',np.clip(y+d,-1,1),sr,subtype='PCM_16')
print('%.4f s, %.3f billeder'%(len(y)/sr,len(y)/sr*30),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
