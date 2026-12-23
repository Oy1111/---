"""tempo.py SANG.mp3 START LÆNGDE – præcist tempo og de længder, hvor klippet kan loope.
Beat-trackere rammer ofte 0,5-1 % ved siden af, og så driver loopet. Her måles tempoet på gentagelser 16-128 slag væk (kun numpy + ffmpeg)."""
import sys,subprocess,numpy as np
SR=22050; H=110; p,S0,LW=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
n=1024; W=np.lib.stride_tricks.sliding_window_view(x,n)[::H]; F=np.concatenate([np.abs(np.fft.rfft(W[i:i+4000]*np.hanning(n),axis=1)).astype(np.float32) for i in range(0,len(W),4000)]); f=np.fft.rfftfreq(n,1/SR); FPS=SR/H
B=np.stack([np.log1p(40*F[:,(f>=a)&(f<b)].mean(1)) for a,b in((30,130),(130,400),(400,1200),(1200,3500),(3500,7000),(7000,11000))],1)
O=np.maximum(B[2:]-B[:-2],0).sum(1); a=max(0,int((S0-12)*FPS)); b=min(len(O),int((S0+LW+12)*FPS)); o=O[a:b]; o=o-o.mean(); N=len(o); A=np.fft.irfft(np.abs(np.fft.rfft(o,2*N))**2)[:N]/np.arange(N,0,-1)
def top(g,pct): lo,hi=int(g*(1-pct)),min(N-2,int(g*(1+pct))+1); k=lo+int(A[lo:hi].argmax()); d=A[k-1]-2*A[k]+A[k+1]; return k+(.5*(A[k-1]-A[k+1])/d if d else 0),A[k]
P=max((A[int(FPS*60/q)],FPS*60/q) for q in np.arange(70,180,.25))[1]      # groft slag
for m,pct in((4,.04),(16,.012),(32,.006),(64,.003),(96,.002),(128,.0015)):
    if P*m*1.01<N*.92: P=top(P*m,pct)[0]/m
P/=FPS; fas=np.arange(0,P,.005); t0=max(((O[((S0+q+np.arange(int(LW/P))*P)*FPS).round().astype(int).clip(0,len(O)-1)]).sum(),q) for q in fas)[1]
print(f'tempo {60/P:.2f} bpm, et slag = {P:.5f} s, første slag {(t0+(n/2+1.5*H)/SR)%P:.2f} s efter klippets start')
E_=B-B.mean(0); lig=lambda a,b,d: float((lambda u,v:(u*v).sum()/np.sqrt((u*u).sum()*(v*v).sum()+1e-9))(E_[int(a*FPS):int((a+d)*FPS)],E_[int(b*FPS):int(b*FPS)+int((a+d)*FPS)-int(a*FPS)]))
print('længder der går op (lighed = hvor godt musikken efter klippet svarer til musikken fra klippets start; over 0,6 er godt):')
for k in range(int((LW-4)/P/2)*2,int((LW+4)/P)+2,2):
    if S0+k*P+4<len(x)/SR: print(f'  {k*P:7.3f} s  {k:4d} slag  {k/4:6.1f} takter  lighed {lig(S0,S0+k*P,4):.2f}')
