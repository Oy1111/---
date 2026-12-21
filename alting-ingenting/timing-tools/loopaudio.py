# klip + sømløs loop-lyd: de sidste ~0,14 s erstattes af lyden lige før klippets start (80 slag tidligere = samme slag-fase)
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
P=0.6818;S0=42.9574;NB=80;TOT=round(NB*P*30)/30
n=int(round(TOT*sr));a=int(round(S0*sr));clip=y[a:a+n].copy()
w0,w1=TOT-.16,TOT-.03   # i halen af det udholdte "ingenting" (vokal til ~97,75); erstatningen er slutningen af "…for tit" lige før "Hun"
i0=int(w0*sr);sh=n   # præcis klip-længden før (ikke 80 slag), så sidste sample går direkte over i første
rep=y[a+i0-sh:a+n-sh]
k=np.clip((np.arange(i0,n)/sr-w0)/(w1-w0),0,1);g=np.sin(k*np.pi/2)**2
clip[i0:n]=clip[i0:n]*(1-g)[:,None]+rep*g[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'typisk p99',np.percentile(d,99),'median',np.median(d))
