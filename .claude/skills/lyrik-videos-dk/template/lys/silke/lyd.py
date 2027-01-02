"""udsnittet af sangen med usynligt loop: de sidste 35 ms glider over i det, der ligger lige foer starten"""
import numpy as np,soundfile as sf
import os; S=os.environ['S']+'/'; x,r=sf.read(S+'lyd/fuld.wav'); T0=33.635; N=1662; n=int(round(N/30*r)); a=int(round(T0*r)); y=x[a:a+n].copy(); f=int(.035*r); w=np.linspace(0,1,f)[:,None]; y[-f:]=y[-f:]*np.cos(w*np.pi/2)+x[a-f:a]*np.sin(w*np.pi/2)
print('top',np.abs(y).max(),'laengde',len(y)/r); y=y/max(np.abs(y).max(),1e-9)*.95; sf.write(S+'b/loop.wav',y,r,subtype='PCM_16')
print('hop ved loopet',np.abs(y[0]-y[-1]).max(),'typisk hop',np.abs(np.diff(y[:20000],axis=0)).max())
