import soundfile as sf, numpy as np
y,sr=sf.read('song48.wav',dtype='float32')
P=0.5;S0=29.184;NB=112;TOT=round(NB*P*30)/30
n=int(round(TOT*sr));a=int(round(S0*sr));clip=y[a:a+n].copy()
w0,w1=54.85,55.25   # omkvædets 'vi har' = intro-linjens 'vi har' præcis 112 slag før
i0=int(w0*sr);sh=int(round(NB*P*sr))
rep=y[a+i0-sh:a+n-sh]
k=np.clip((np.arange(i0,n)/sr-w0)/(w1-w0),0,1);g=np.sin(k*np.pi/2)**2
clip[i0:n]=clip[i0:n]*(1-g)[:,None]+rep*g[:,None]
sf.write('klip_loop.wav',clip,sr)
d=np.abs(np.diff(clip[:,0]));print('n',n,'TOT',TOT,'seam',abs(clip[-1,0]-clip[0,0]),'typisk',np.percentile(d,99))
