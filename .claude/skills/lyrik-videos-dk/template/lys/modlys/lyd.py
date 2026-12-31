"""ENTRÉ: 25 takter (108 BPM) = 55,56 s fra lige før 'Notifikationer' til pausen efter andet omkvæd. Strakt 0,02 % til 1667 billeder"""
import numpy as np, soundfile as sf, scipy.signal as ss
T0=8.72; B=4*60/108; N=1667; FPS=30
x,sr=sf.read('w/sang.wav'); i=int(round(T0*sr)); n=int(round(25*B*sr)); f=int(.24*sr)
q=x[i:i+n].copy(); w=np.linspace(0,1,f)[:,None]; q[-f:]=q[-f:]*np.cos(w*np.pi/2)+x[i-f:i]*np.sin(w*np.pi/2)
L=int(round(N/FPS*sr)); u=np.linspace(0,n-1,L); q=np.stack([np.interp(u,np.arange(n),q[:,c]) for c in (0,1)],1)
print('top',np.abs(q).max(),'længde',L/sr,'spring i loop',np.abs(q[-1]-q[0]).max(),'typisk',np.abs(np.diff(q,axis=0)).mean()); sf.write('entre.wav',q.astype(np.float32),sr,subtype='PCM_16')
# takt-sammenligning: er samlingen på gitteret?
