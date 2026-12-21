# Spor 6: klip fra sangens start (S0=0) på 96 slag (106 BPM, 0,566 s) + sømløs loop-lyd.
# Sangen fader ud fra 49,5 s med ~1,04 dB/s (målt pr. slag mod intro-beatet, fejl ±1,5 dB).
# Halen løftes med den omvendte kurve, så niveauet ved sømmen er som i starten. Sømmen er et
# slag-skel (klippet starter på slag 2 i en takt, slutter efter 96 slag = samme fase), så der
# laves kun en kort equal-power-overblænding (12 ms) mod de første samples, TIDSVENDT
# (y[m..1]), så halens sidste sample er y[1] og næste sample (loopets start) er y[0].
# Fejl før: overblænding mod y[:m] endte på y[m-1] og gav et klik ved sømmen.
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
TOT=1630/30;n=int(round(TOT*sr));clip=y[:n].copy()
t=np.arange(n)/sr;g=10**(1.04*np.maximum(0,t-49.5)/20);clip*=g[:,None]
m=int(.012*sr);k=np.linspace(0,1,m);w=np.sin(k*np.pi/2)
clip[n-m:]=clip[n-m:]*np.cos(k*np.pi/2)[:,None]+y[m:0:-1]*w[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'p99',np.percentile(d,99),'median',np.median(d))
def db(a,b):s=clip[int(a*sr):int(b*sr)].mean(1);return 20*np.log10(np.sqrt((s**2).mean()))
print('niveau 0-2.26',round(db(0,2.264),1),'44.7-47',round(db(44.7,46.97),1),'52.07-54.33',round(db(TOT-2.264,TOT),1))
