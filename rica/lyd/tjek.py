import soundfile as sf,numpy as np
from scipy.signal import resample_poly
f,sr=sf.read('sang48.wav',dtype='float64'); y,_=sf.read('loop.wav',dtype='float64')
SEG=[(19.757,44.62),(59.62,69.45),(79.45,99.757)]
x=np.concatenate([f[int(round(a*sr)):int(round(b*sr))] for a,b in SEG])*10**(-1/20); r=np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1)
i=np.argsort(-r)[:4000]; b=np.zeros(len(r)//2400+1); np.maximum.at(b,np.arange(len(r))//2400,r); j=np.argsort(-b)[:12]; print('hoejeste inter-sample toppe:',', '.join('%.2fs %.2f'%(k*.05,b[k]) for k in sorted(j)))
# forskel mellem loop og original (daempning) pr. 50 ms
e=lambda q:np.sqrt((q[:len(q)//2400*2400].reshape(-1,2400,2)**2).mean((1,2)))+1e-6; d=20*np.log10(e(y)/e(x)); k=np.argsort(d)[:10]; print('mest daempet:',', '.join('%.2fs %.1f dB'%(q*.05,d[q]) for q in sorted(k)))
dy=np.abs(np.diff(y,axis=0)).max(1)
for nm,t in (('A>B',24.863),('B>C',34.693),('aah ud',54.713),('loop',0.)):
    z=np.roll(dy,-int((t-.03)*sr))[:int(.06*sr)]; o=np.roll(dy,-int((t-.4)*sr))[:int(.8*sr)]; print(nm,'stoerste spring ved soemmen %.3f, naboer 99,9%%: %.3f'%(z.max(),np.percentile(o,99.9)))
# niveau i de sidste 0,6 s og de foerste 0,4 s
q=np.concatenate([y[-int(.6*sr):],y[:int(.5*sr)]]); print('niveau hen over loopet:',' '.join('%d'%round(20*np.log10(np.sqrt((q[int(a*sr):int((a+.05)*sr)]**2).mean())+1e-6)) for a in np.arange(0,1.1,.05)))
