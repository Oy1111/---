"""loop.wav: 1654 billeder = 55,1333 s = 125 slag ved 136 slag/min. Sangen 9,25-56,44 og saa introen 1,293-9,25. Loopet selv er sangens egen overgang fra intro til vers. Kun ét klip (videotid 47,18), hvor trommer og bas slipper: her klinger det sidste slag ud."""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample,resample_poly,butter,sosfilt,fftconvolve
from scipy.ndimage import minimum_filter1d
sr=48000;subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','66','-ac','2','-ar',str(sr),'-c:a','pcm_f32le','sang48.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-ar','44100','full.wav'],check=True)          # ordtiderne er maalt i den her udgave
f,_=sf.read('sang48.wav',dtype='float64');s=lambda t:int(round(t*sr));g44,_=sf.read('full.wav',dtype='float64');G=resample_poly(g44[:62*44100],160,147,axis=0)
a,b=s(30.),s(32.);d=max((float((f[a+k:b+k]*G[a:b]).sum()),k) for k in range(-2500,2501,5))[1];d=max((float((f[a+k:b+k]*G[a:b]).sum()),k) for k in range(d-5,d+6))[1];print('sang48 mod full.wav forskudt %d proever = %.4f s'%(d,d/sr))      # ordtiderne er maalt i full.wav
D=d;S0,X=9.25,56.44;BEAT=60/136.;RING=125*BEAT;UD=1654/30.;Y=X-RING;q=lambda t:s(t)+D
N1=int(round(RING*sr));A=f[q(S0):q(X)].copy();nB=N1-len(A);B=f[q(S0)-nB:q(S0)].copy();b0=q(S0)-nB;print('introen starter %.4f (skal vaere %.4f)'%((b0-D)/sr,Y))
n=s(.030);c=np.linspace(0,np.pi/2,n)[:,None];x=np.concatenate([A,B]);i=len(A);x[i-n:i]=A[-n:]*np.cos(c)+f[b0-n:b0]*np.sin(c)
# det sidste slag klinger ud ind over introen
r=np.random.default_rng(4);T=np.arange(s(2.6))/sr;ir=r.standard_normal((len(T),2))*np.exp(-T*3.1)[:,None]*np.minimum(1,T/.008)[:,None];ir=sosfilt(butter(2,[140,5200],'band',fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
u=f[q(56.05):q(X)].copy();k=s(.05);w=np.ones(len(u));w[:k]=np.sin(np.linspace(0,np.pi/2,k))**2;w[-k:]=np.cos(np.linspace(0,np.pi/2,k))**2;u*=w[:,None];hal=np.stack([fftconvolve(u[:,j],ir[:,j]) for j in(0,1)],1)*.42
j0=i-len(u);t=np.zeros_like(x);t[j0:j0+len(hal)]+=hal[:len(t)-j0];w=np.zeros(len(x));w[i-n:i]=np.sin(np.linspace(0,np.pi/2,n))**2;w[i:]=1;x+=t*w[:,None]
e=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('niveau hen over klippet (100 ms):',' '.join('%d'%e(x[i+int(z*sr):i+int((z+.1)*sr)]) for z in np.arange(-.8,2.4,.1)))
N2=int(round(UD*sr));x=resample(x,N2,axis=0);print('top foer',round(np.abs(x).max(),3),'laengde',N2/sr)
x=x*10**(-1./20);LIM=10**(-1.2/20);p=s(.5);y=np.concatenate([x[-p:],x,x[:p]]);top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1);top=np.maximum(top,np.roll(top,1));g=np.minimum(1,LIM/np.maximum(top,1e-9));k=s(.010)|1;g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()));r=np.random.default_rng(1);dd=(r.random(y.shape)-r.random(y.shape))/32768;y=np.clip(y+dd,-1,1);sf.write('loop.wav',y,sr,subtype='PCM_16')
dy=np.abs(np.diff(np.concatenate([y,y[:1]]),axis=0)).max(1);print('%.4f s = %.3f billeder'%(len(y)/sr,len(y)/sr*30))
for nm,t0 in(('loop',0.),('klip',(X-S0)*UD/RING)):
    z=np.roll(dy,-int((t0-.03)*sr))[:int(.06*sr)];o=np.roll(dy,-int((t0-.4)*sr))[:int(.8*sr)];print(nm,'stoerste spring %.3f, naboer 99,9%%: %.3f'%(z.max(),np.percentile(o,99.9)))
z=np.concatenate([y[-int(.5*sr):],y[:int(.6*sr)]]);print('niveau hen over loopet:',' '.join('%d'%e(z[int(v*sr):int((v+.05)*sr)]) for v in np.arange(0,1.1,.05)))
