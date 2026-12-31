"""Udsnit + loop: fra lige foer hook 2 til taktstregen foer naeste linje i vers 2. python3 lyd.py sang.wav ud.wav"""
import soundfile as sf, numpy as np, sys
from scipy.signal import resample
x,sr=sf.read(sys.argv[1]); a,b=56.88,110.701; FR=1615; s=lambda t:int(round(t*sr)); n=s(b-a); f=s(.035)
y=x[s(a):s(a)+n].copy(); k=np.sqrt(np.linspace(0,1,f))[:,None]; y[-f:]=y[-f:]*k[::-1]+x[s(a)-f:s(a)]*k            # det, der ligger lige foer starten, glider ind i slutningen
M=s(FR/30); y=resample(y,M); y*=min(1,.985/np.abs(y).max()); sf.write(sys.argv[2],y,sr,subtype='PCM_16'); print('sek',len(y)/sr,'strakt',M/n,'spring',np.abs(y[-1]-y[0]).max(),'normalt',np.percentile(np.abs(np.diff(y[:,0])),99))
