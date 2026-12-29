import numpy as np,soundfile as sf
x,sr=sf.read('tjep.wav'); s=lambda t:int(round(t*sr)); f=s(.012)
A=(17.94,63.54); B=(65.94,75.54)
a=x[s(A[0])-f:s(A[1])+f].copy(); b=x[s(B[0])-f:s(B[1])+f].copy()          # f ekstra i hver ende til krydsblødning
n=2*f; w=np.sin(np.linspace(0,np.pi/2,n))[:,None]; v=np.cos(np.linspace(0,np.pi/2,n))[:,None]
y=np.concatenate([a[:-n],a[-n:]*v+b[:n]*w,b[n:]])
# loop: halens sidste n blandes ind i begyndelsen
y[:n]=y[:n]*w+y[-n:]*v; y=y[:-n]; y=np.roll(y,-f,axis=0)
y*=.93
print(len(y)/sr, s(55.2)); L=s(55.2); y=y[:L] if len(y)>=L else np.pad(y,((0,L-len(y)),(0,0)))
sf.write('loop.wav',y,sr,subtype='PCM_16'); print('top',abs(y).max())
