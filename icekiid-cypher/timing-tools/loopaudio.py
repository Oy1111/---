# Icekiid – Cypher: klip fra mp3'ens start (S0=0, "Er du dum" starter 0,07 s) på 168 dobbelt-slag à 186 BPM = 54,2 s
# (= 21 takter à 93 BPM, 1626 frames). Sømmen ligger i samme slag-fase i begge ender, og klippet slutter i pausen
# lige efter "bror" (53,8) og før "Nu vil de" (54,64). Kun en kort equal-power-overblænding (12 ms) mod de første
# samples, TIDSVENDT (y[m..1]), så halens sidste sample er y[1], og næste sample (loopets start) er y[0].
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
TOT=1626/30;n=int(round(TOT*sr));clip=y[:n].copy()
m=int(.012*sr);k=np.linspace(0,1,m);w=np.sin(k*np.pi/2)
clip[n-m:]=clip[n-m:]*np.cos(k*np.pi/2)[:,None]+y[m:0:-1]*w[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'p99',np.percentile(d,99),'median',np.median(d))
def db(a,b):s=clip[int(a*sr):int(b*sr)].mean(1);return 20*np.log10(np.sqrt((s**2).mean()))
print('niveau start 0-0.5',round(db(0,.5),1),'slut',round(db(TOT-.5,TOT),1))
