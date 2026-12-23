import numpy as np,soundfile as sf,librosa
a,sr=sf.read('full.wav',dtype='float32');m=a.mean(1);y=librosa.resample(m,orig_sr=sr,target_sr=22050);sr=22050
hop=128;S=np.abs(librosa.stft(y,n_fft=1024,hop_length=hop));f=librosa.fft_frequencies(sr=sr,n_fft=1024);fr=sr/hop
B=dict(kick=(30,120),snare=(180,2500),hat=(6000,11000),alle=(30,11000));E={}
for k,(lo,hi) in B.items():
    b=np.log1p(20*S[(f>=lo)&(f<hi)]);o=np.maximum(0,np.diff(b,axis=1)).mean(0);o=o-np.convolve(o,np.ones(172)/172,'same');E[k]=np.maximum(o,0)
for k,o in E.items():
    n=len(o);F=np.fft.rfft(o,2*n);ac=np.fft.irfft(F*np.conj(F))[:n];ac/=ac[0]
    lo,hi=int(.3*fr),int(4*fr);p=[i for i in range(lo,hi) if ac[i]==ac[max(0,i-20):i+21].max()];p=sorted(p,key=lambda i:-ac[i])[:9];print(k,[(round(i/fr,4),round(float(ac[i]),3)) for i in p])
np.savez('on.npz',**E,fr=fr)
