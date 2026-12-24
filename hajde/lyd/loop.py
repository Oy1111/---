"""loop.wav: 1640 billeder = 54,6667 s. Et eneste klip (66,12 -> 11,467, samme sted i takten). 'mig' bliver holdt ind i naeste omkvaed i sangen, saa her faar ordet lov at klinge ud (stemmesporet i en rumklang og to ekkoer paa slaget)."""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample,resample_poly,butter,sosfilt,fftconvolve
from scipy.ndimage import minimum_filter1d
from ordtid import S0,KLIP,TAKT,RING,UD      # foerst: ffmpeg -i hajde.mp3 full.wav, og stemmen skilt fra med sep.py
sr=48000;subprocess.run(['ffmpeg','-y','-loglevel','error','-i','hajde.mp3','-t','70','-ac','2','-ar',str(sr),'-c:a','pcm_f32le','sang48.wav'],check=True)
f,_=sf.read('sang48.wav',dtype='float64');s=lambda t:int(round(t*sr));q,vr=sf.read('vokal.wav',dtype='float64');g,_=sf.read('full.wav',dtype='float64');V=resample_poly(q[:70*vr],160,147,axis=0);G=resample_poly(g[:70*vr],160,147,axis=0)
a,b=s(63.),s(65.);d=max((float((f[a+k:b+k]*G[a:b]).sum()),k) for k in range(-1500,1501,3))[1];d=max((float((f[a+k:b+k]*G[a:b]).sum()),k) for k in range(d-3,d+4))[1];print('stemmespor forskudt',d);V=np.roll(V,d,axis=0)
N1=int(round(RING*sr));A=f[s(S0):s(KLIP)].copy();nB=N1-len(A);b0=s(S0)-nB;B=f[b0:s(S0)].copy();print('B starter',b0/sr,'takt-fejl',(KLIP-b0/sr)/TAKT-23)
n=s(.055);c=np.linspace(0,np.pi/2,n)[:,None];x=np.concatenate([A,B]);i=len(A);x[i-n:i]=A[-n:]*np.cos(c)+f[b0-n:b0]*np.sin(c)
# 'mig' klinger ud
r=np.random.default_rng(4);T=np.arange(s(2.2))/sr;ir=r.standard_normal((len(T),2))*np.exp(-T*4.2)[:,None]*np.minimum(1,T/.012)[:,None];ir=sosfilt(butter(2,[260,5200],'band',fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
u=V[s(65.60):s(KLIP)].copy();w=np.ones(len(u));k=s(.05);w[-k:]=np.cos(np.linspace(0,np.pi/2,k));w[:k]=np.sin(np.linspace(0,np.pi/2,k));u*=w[:,None];hal=np.stack([fftconvolve(u[:,j],ir[:,j]) for j in(0,1)],1)*.50
sl=V[s(65.84):s(KLIP)].copy();k=s(.04);sl[:k]*=np.linspace(0,1,k)[:,None];sl[-k:]*=np.linspace(1,0,k)[:,None];sl=sosfilt(butter(2,[320,3800],'band',fs=sr,output='sos'),sl,axis=0)
j0=s(65.60)-s(S0);t=np.zeros_like(x);t[j0:j0+len(hal)]+=hal[:len(t)-j0];w=np.zeros(len(x));w[i-n:i]=np.sin(np.linspace(0,np.pi/2,n))**2;w[i:]=1;t*=w[:,None]
for m,gg in((1,.34),(2,.15)): j=s(65.84)-s(S0)+s(m*TAKT/4);t[j:j+len(sl)]+=sl*gg
x+=t;e=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('niveau hen over klippet (50 ms):',' '.join('%d'%e(x[i+int(z*sr):i+int((z+.05)*sr)]) for z in np.arange(-.5,1.0,.05)))
N2=int(round(UD*sr));x=resample(x,N2,axis=0);print('top foer',np.abs(x).max(),'laengde',N2/sr)
x=x*10**(-1./20);LIM=10**(-1.2/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]]);top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1;g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()));r=np.random.default_rng(1);dd=(r.random(y.shape)-r.random(y.shape))/32768;y=np.clip(y+dd,-1,1);sf.write('loop.wav',y,sr,subtype='PCM_16')
dy=np.abs(np.diff(np.concatenate([y,y[:1]]),axis=0)).max(1);print('%.4f s = %.3f billeder'%(len(y)/sr,len(y)/sr*30))
from ordtid import v
for nm,t0 in(('loop',0.),('klip',v(KLIP))):
    z=np.roll(dy,-int((t0-.03)*sr))[:int(.06*sr)];o=np.roll(dy,-int((t0-.4)*sr))[:int(.8*sr)];print(nm,'stoerste spring %.3f, naboer 99,9%%: %.3f'%(z.max(),np.percentile(o,99.9)))
q=np.concatenate([y[-int(.5*sr):],y[:int(.6*sr)]]);print('niveau hen over loopet:',' '.join('%d'%e(q[int(z*sr):int((z+.05)*sr)]) for z in np.arange(0,1.1,.05)))
