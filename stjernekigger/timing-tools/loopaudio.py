import soundfile as sf, numpy as np
y,sr=sf.read('song48.wav',dtype='float32')
P=60/77;S0=37.398;NB=72;TOT=round(NB*P*30)/30
n=int(round(TOT*sr));a=int(round(S0*sr));clip=y[a:a+n].copy()
w0,w1=55.62,55.98
i0=int(w0*sr);sh=int(round(NB*P*sr))
rep=y[a+i0-sh:a+n-sh]
k=np.clip((np.arange(i0,n)/sr-w0)/(w1-w0),0,1);g=np.sin(k*np.pi/2)**2
clip[i0:n]=clip[i0:n]*(1-g)[:,None]+rep*g[:,None]
sf.write('klip_loop.wav',clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'typisk',np.percentile(d,99))
