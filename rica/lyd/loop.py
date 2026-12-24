"""55,000 s = 22 takter (88 slag) ved praecis 96 slag i minuttet: Gillis vers + de foerste to takter af "Aah mami" (19,757-44,62), omkvaedet (59,62-69,45) og Kesis vers (79,45-99,757).
Klippene ligger 15 og 10 s fra hinanden, altsaa paa samme sted i takten. I de sidste 0,28 s er det naeste "Aah" taget ud af stemmen (stemmesporet er skilt fra med sep.py). Slutningen glider over i det, der ligger lige foer starten."""
import soundfile as sf,numpy as np,subprocess
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sang.mp3','-t','102','-ac','2','-ar','48000','-c:a','pcm_f32le','sang48.wav'],check=True)
f,sr=sf.read('sang48.wav',dtype='float64'); s=lambda t:int(round(t*sr))
v,vr=sf.read('vokal.wav',dtype='float64'); v=v if v.ndim>1 else np.repeat(v[:,None],2,1); g,_=sf.read('full.wav',dtype='float64'); g=g if g.ndim>1 else np.repeat(g[:,None],2,1)
V=resample_poly(v[:int(101*vr)],160,147,axis=0) if vr==44100 else v; G=resample_poly(g[:int(101*vr)],160,147,axis=0) if vr==44100 else g
a,b=s(98.),s(99.7); r=[(float((f[a+d:b+d]*G[a:b]).sum()),d) for d in range(-2400,2401,1 if False else 8)]; d=max(r)[1]; d=max((float((f[a+q:b+q]*G[a:b]).sum()),q) for q in range(d-8,d+9))[1]
k=(f[a+d:b+d]*G[a:b]).sum()/(G[a:b]**2).sum(); print('stemmespor forskudt',d,'styrke %.3f'%k); n0=min(len(V),len(f)); VV=np.zeros_like(f); i=np.arange(max(0,d),min(len(f),len(V)+d)); VV[i]=V[i-d]*k
w=np.zeros(len(f)); t0,t1=s(99.470),s(99.757)+600; w[t0:t1]=1; n=s(.018); w[t0:t0+n]=np.sin(np.linspace(0,np.pi/2,n))**2; h=f.copy(); h[t0:t1]-=VV[t0:t1]*w[t0:t1,None]
SEG=[(19.757,44.62),(59.62,69.45),(79.45,99.757)]; ud=[]
for j,(x,y) in enumerate(SEG):
    q=h[s(x):s(y)].copy(); nx=SEG[(j+1)%3][0]; n=s(.014); c=np.linspace(0,np.pi/2,n)[:,None]; q[-n:]=q[-n:]*np.cos(c)+f[s(nx)-n:s(nx)]*np.sin(c); ud.append(q)
x=np.concatenate(ud); N=55*sr; print('laengde',len(x),'skal vaere',N); x=x[:N] if len(x)>=N else np.concatenate([x,np.zeros((N-len(x),2))])
print('top foer',np.abs(x).max()); x=x*10**(-1.0/20); LIM=10**(-1.2/20); p=s(.5); y=np.concatenate([x[-p:],x,x[:p]])
top=np.abs(resample_poly(y,4,1,axis=0)).max(1).reshape(-1,4).max(1); top=np.maximum(top,np.roll(top,1)); g=np.minimum(1,LIM/np.maximum(top,1e-9)); k=s(.010)|1
g=minimum_filter1d(g,k); hh=np.hanning(k); hh/=hh.sum(); g=np.convolve(g,hh,'same'); y=(y*g[:,None])[p:-p]
print('mest daempet %.1f dB, over 0,5 dB i %.1f %% af tiden'%(20*np.log10(g.min()),100*(g<.944).mean()))
r=np.random.default_rng(1); dd=(r.random(y.shape)-r.random(y.shape))/32768; sf.write('loop.wav',np.clip(y+dd,-1,1),sr,subtype='PCM_16')
print('%.4f s, %.3f billeder'%(len(y)/sr,len(y)/sr*30),'soem-spring %.4f normalt %.4f'%(np.abs(y[0]-y[-1]).max(),np.percentile(np.abs(np.diff(y,axis=0)),99)))
# beatet hen over soemmene: lagen mellem de to stykker maalt paa hoejt hvaes
import scipy.signal as ss
o=ss.butter(4,3000,'high',fs=sr,output='sos'); m=np.abs(ss.sosfilt(o,y.mean(1))); e=np.convolve(m,np.ones(240)/240,'same')
for nm,q in (('A>B',24.863),('B>C',34.693),('C>A',0.)): print(nm,'slag omkring:',' '.join('%.3f'%((q0-(.3))%.625) for q0 in [ (np.argmax(np.roll(e,-s(q+z-.05))[:s(.25)])/sr+q+z-.05) for z in (-.863+.3+.0,.137+.3)]))
