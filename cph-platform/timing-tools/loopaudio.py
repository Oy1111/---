# klip + sømløs loop-lyd: de sidste ~0,35 s erstattes af lyden lige før klippets start (96 slag tidligere = samme slag-fase)
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
P=0.5883;S0=9.3885;NB=96;TOT=round(NB*P*30)/30
n=int(round(TOT*sr));a=int(round(S0*sr));clip=y[a:a+n].copy()
w0,w1=65.50-S0,65.62-S0   # efter "fucked" (slut 65,57), før "For" (65,61) i næste linje
i0=int(w0*sr);sh=int(round(NB*P*sr))
rep=y[a+i0-sh:a+n-sh]
k=np.clip((np.arange(i0,n)/sr-w0)/(w1-w0),0,1);g=np.sin(k*np.pi/2)**2
clip[i0:n]=clip[i0:n]*(1-g)[:,None]+rep*g[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'typisk p99',np.percentile(d,99),'median',np.median(d))
