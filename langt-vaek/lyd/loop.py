import soundfile as sf,numpy as np
k,sr=sf.read('klip.wav',dtype='float32');f,_=sf.read('full.wav',dtype='float32')
T0=211.34;TOT=54.5;s=lambda t:int(round(t*sr))
# klip.wav har fade fra 54.3; søm: 52.94 (slag) -> stille optakt lige før hook-droppet
a,b=52.98,53.62;x=k[:s(TOT)].copy();tail=f[s(T0)-(s(TOT)-s(a)):s(T0)].copy();n=s(b)-s(a);w=np.linspace(0,np.pi/2,n)[:,None]
tail*=1.25
x[s(a):s(b)]=x[s(a):s(b)]*np.cos(w)+tail[:n]*np.sin(w);x[s(b):]=tail[n:]
# klip.wav har 12 ms fade-in fra T0: erstat med original, så sømmen er kontinuert
x[:s(.03)]=f[s(T0):s(T0)+s(.03)]
m=s(.03);g=np.linspace(1.25,1,m)[:,None];x[:m]*=g      # niveau glider på plads hen over 30 ms
pk=abs(x).max();lim=10**(-.8/20);y=np.where(abs(x)>.80,np.sign(x)*(.80+(lim-.80)*np.tanh((abs(x)-.80)/(lim-.80))),x)
sf.write('loop.wav',y,sr);print(len(y)/sr,pk,abs(y).max(),'spring ved søm',abs(y[-1]-y[0]))
sf.write('som.wav',np.vstack([y[-s(4):],y[:s(4)]]),sr)
