# Gilli – Ung Entreprenør: klip S0=61,52 s + 112 slag (120 BPM) = 56,0 s, sømløs loop-lyd.
# Sømmen ligger på et slag (start og slut i samme fase). De sidste 12 ms overblændes (equal power)
# ind i lyden LIGE FØR klippets start, y[S0-m:S0], så halens sidste sample er y[S0-1] og næste
# sample (loopets start) er y[S0]: lyden fortsætter, som om sangen spillede videre ind i klippet.
# brug: python3 loopaudio.py song48.wav ud.wav
import soundfile as sf, numpy as np, sys
y,sr=sf.read(sys.argv[1],dtype='float32')
S0=int(round(61.52*sr));TOT=1680/30;n=int(round(TOT*sr));clip=y[S0:S0+n].copy()
m=int(.012*sr);k=np.linspace(0,1,m)
clip[n-m:]=clip[n-m:]*np.cos(k*np.pi/2)[:,None]+y[S0-m:S0]*np.sin(k*np.pi/2)[:,None]
sf.write(sys.argv[2],clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'p99',np.percentile(d,99),'median',np.median(d))
