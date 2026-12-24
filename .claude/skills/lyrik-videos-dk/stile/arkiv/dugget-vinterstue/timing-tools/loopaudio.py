# klip + sømløs loop-lyd: de sidste ~0,2 s crossfades (equal-power) med lyden lige før klippets start.
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
S0=6.836;TOT=1636/30
n=int(round(TOT*sr));a=int(round(S0*sr));clip=y[a:a+n].copy()
w0,w1=TOT-.22,TOT-.03   # halen af "(skal ogs' bli')" (vokal slutter ~61,35 i mp3) → introens beat lige før "Det må ha' krævet"
i0=int(w0*sr);sh=n
rep=y[a+i0-sh:a+n-sh]
k=np.clip((np.arange(i0,n)/sr-w0)/(w1-w0),0,1);g=np.sin(k*np.pi/2)**2
clip[i0:n]=clip[i0:n]*np.sqrt(1-g)[:,None]+rep*np.sqrt(g)[:,None]
# AAC får et klik (overshoot til 1,8) i første frame, når lyden starter midt i en bølge på fuld styrke:
# -1,6 dB og en 6 ms fade-in fra 0 fjerner det (dippet ved loopet er for kort til at høre)
clip*=10**(-1.6/20);m=int(.006*sr);clip[:m]*=(0.5-0.5*np.cos(np.pi*np.arange(m)/m))[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'typisk p99',np.percentile(d,99),'median',np.median(d))
