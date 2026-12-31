import soundfile as sf,numpy as np
from scipy.signal import resample
x,sr=sf.read('fuld.wav');P=2.85725;D=lambda k:.097+k*P-.010;s=lambda t:int(round(t*sr));f=s(.05);k=np.sqrt(np.linspace(0,1,f))[:,None]
a0,a1,b0,b1=D(8),D(24),D(28),D(31);n1=s(a1)-s(a0);n2=s(b1)-s(b0);y=np.concatenate([x[s(a0):s(a0)+n1],x[s(b0):s(b0)+n2]])
y[n1-f:n1]=x[s(a1)-f:s(a1)]*k[::-1]+x[s(b0)-f:s(b0)]*k
y[-f:]=x[s(b0)+n2-f:s(b0)+n2]*k[::-1]+x[s(a0)-f:s(a0)]*k
N=s(54.3);y=resample(y,N);y*=min(1,.985/np.abs(y).max());sf.write('../ud/lyd.wav',y,sr,subtype='PCM_16');print(len(y)/sr,a0,a1,b0,b1,'skala',54.3/(19*P),'spring',np.abs(y[-1]-y[0]).max(),np.percentile(np.abs(np.diff(y[:,0])),99.9))
