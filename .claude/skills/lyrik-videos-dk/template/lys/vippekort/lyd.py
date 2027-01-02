"""udsnittet 22,5-78,75 s (30 hele takter a 1,875 s) strakt 0,03 % til 1688 billeder, med usynligt loop"""
import os,numpy as np,soundfile as sf
S=os.environ['S']+'/'; x,r=sf.read(S+'lyd/sang.wav'); T0=22.5; D=56.25; N=1688; n=int(round(N/30*r)); a=int(round(T0*r)); k=D*r/n
p=a+np.arange(n)*k; i=p.astype(int); f=(p-i)[:,None]; y=x[i]*(1-f)+x[i+1]*f
m=int(.035*r); w=np.linspace(0,1,m)[:,None]; y[-m:]=y[-m:]*np.cos(w*np.pi/2)+x[a-m:a]*np.sin(w*np.pi/2)
print('top',np.abs(x).max(),np.abs(y).max(),'laengde',len(y)/r,N/30); y=y*.80/max(np.abs(y).max(),1e-9); sf.write(S+'b/loop.wav',y,r,subtype='PCM_16')
print('hop ved loopet',np.abs(y[0]-y[-1]).max(),'typisk hop',np.abs(np.diff(y[:20000],axis=0)).max())
