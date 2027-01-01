# 22 takter af sangen med usynligt loop: slutningen krydsfader ind i lyden lige foer starten
import numpy as np,soundfile as sf,sys
x,sr=sf.read('lyd/sang.wav'); T0=10.735; SEK=22*2.5265; n0=int(T0*sr); n=int(round(1667/30*sr)); f=int(.035*sr)
y=x[n0:n0+n].copy(); k=np.linspace(0,1,f)[:,None]; y[-f:]=y[-f:]*np.cos(k*np.pi/2)+x[n0-f:n0]*np.sin(k*np.pi/2)
p=np.abs(y).max(); print('top foer',20*np.log10(p),'laengde',n/sr,'SEK',SEK); y=y*min(1,.89/p); sf.write('lyd/loop.wav',y,sr)
# 2 omgange til at hoere/maale sammenfoejningen
z=np.vstack([y,y]); d=np.abs(np.diff(z[:,0])); i=len(y); print('spring i samlingen',d[i-3:i+3].max(),'typisk 99 pct',np.percentile(d,99)); e=lambda a,b:np.sqrt((z[a:b]**2).mean()); print('rms foer/efter',[round(float(e(i+int(q*sr),i+int((q+.05)*sr))),3) for q in (-.15,-.1,-.05,0,.05,.1)]); o=x[n0-int(.15*sr):]; print('originalen     ',[round(float(np.sqrt((o[int(q*sr):int((q+.05)*sr)]**2).mean())),3) for q in (0,.05,.1,.15,.2,.25)])
