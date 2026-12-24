"""synk.py vokal.wav [v] – sidste kontrol: ligger hvert nøgleord på vokalens anslag? (vokalspor fra 80,0 s i sangen; video t=0 er 96,0 s)"""
import sys,wave,numpy as np
from words import L
w=wave.open(sys.argv[1]); sr=w.getframerate(); x=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
n=1024; h=int(sr*.004); win=np.hanning(n); a0=int(15.5*sr); a1=int(71.5*sr); y=x[a0:a1]; T=(len(y)-n)//h; S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y,n)[::h][:T]*win,axis=1)); lg=np.log1p(80*S); fl=np.maximum(lg[3:]-lg[:-3],0).sum(1); fl=np.convolve(fl,np.ones(3)/3,'same'); t=(np.arange(len(fl))*h+1.5*h+n/2)/sr+15.5-16.
med=np.median(fl); o=[]
for l in L:
    for tx,tw,k in l:
        if k=='s': continue
        q=np.where(np.abs(t-tw)<.13)[0]; i=q[fl[q].argmax()]; o.append((tx,tw,round((t[i]-tw)*1000),round(float(fl[i]/med),1),k))
print('alle ord (normal+nøgle):',len(o),'median afvigelse ms',np.median([a[2] for a in o]),'| inden for 60 ms:',sum(abs(a[2])<=60 for a in o))
print('nøgleord:',' '.join(f"{a[0]}@{a[1]}:{a[2]:+d}" for a in o if a[4]=='K'))
if len(sys.argv)>2:
    e=np.sqrt((np.lib.stride_tricks.sliding_window_view(y,n)[::h][:T]**2).mean(1)); te=(np.arange(T)*h+n/2)/sr-.5
    for name,tw in [(a[0],a[1]) for a in o if a[4]=='K' and abs(a[2])>85]:
        q=np.where(np.abs(t-tw)<.22)[0]; pk=[i for i in q if fl[i]==fl[max(0,i-6):i+7].max() and fl[i]>1.6*med]; print(f"{name}@{tw}",' '.join(f"{t[i]-tw:+.3f}({fl[i]/med:.1f})" for i in pk),'| energi:',' '.join(f"{1000*e[np.argmin(np.abs(te-(tw+d)))]:.0f}" for d in np.arange(-.12,.161,.02)))
