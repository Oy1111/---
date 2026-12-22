import soundfile as sf,numpy as np
f,sr=sf.read('full.wav',dtype='float32');i,_=sf.read('inst.wav',dtype='float32')
T0=211.34;P=.400748;CUT=228.05;J=4*P
s=lambda t:int(round(t*sr))
A=f[s(T0):s(CUT+.3)].copy();B=f[s(CUT+J):s(265.30)].copy()
n=s(.3);w=np.sin(np.linspace(0,np.pi/2,n))[:,None];A[-n:]=A[-n:]*np.cos(np.linspace(0,np.pi/2,n))[:,None]+B[:n]*w
x=np.vstack([A,B[n:]])
C=i[s(265.30-180-.12):s(265.30-180+4)].copy();m=s(.12);k=np.linspace(0,1,m)[:,None]
x[-m:]=x[-m:]*(1-k)+C[:m]*k;x=np.vstack([x,C[m:]])[:s(55.0)]
x[:s(.012)]*=np.linspace(0,1,s(.012))[:,None]
e=s(.7);x[-e:]*=(np.cos(np.linspace(0,np.pi,e))[:,None]+1)/2
sf.write('klip.wav',x,sr);print(len(x)/sr,abs(x).max())
