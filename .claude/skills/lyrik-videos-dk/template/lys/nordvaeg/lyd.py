"""55,5 s: hook + vers 1 (32 takter) + to takter af introen. Introen glider selv ind i hooket, saa loopet er sangens egen overgang."""
import soundfile as sf,numpy as np
y,sr=sf.read('sang.wav',always_2d=True);T=1.63264;A=12.80;N=1665/30
B=A+32*T;rest=N-32*T;i=lambda t:int(round(t*sr))
a=y[i(A):i(A)+i(32*T)+i(.05)].copy();b=y[i(A-rest)-i(.0):i(A)].copy();n=i(.05);k=np.linspace(0,1,n)[:,None]
o=np.zeros((i(N),2));o[:len(a)]=a;s=i(32*T);o[s:s+n]*=np.cos(k*np.pi/2);o[s+n:]=0;bb=b.copy();bb[:n]*=np.sin(k*np.pi/2);m=min(len(bb),len(o)-s);o[s:s+m]+=bb[:m]
q=i(.004);print('samling',np.abs(o[-1]-o[0]).max(),'maks',np.abs(o).max(),len(o)/sr);sf.write('lyd.wav',o,sr)
