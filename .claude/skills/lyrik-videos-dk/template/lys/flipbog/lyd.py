# lyden: omkvaed 2 (8 takter) + de sidste 10 takter af verset = 18 takter = 55,742 s. Klippet midt i er uden stemme, og slutningen glider ind i stilheden foer omkvaedet
import numpy as np, soundfile as sf
M,sr=sf.read('lyd/sang44.wav',dtype='float32'); A,_=sf.read('lyd/acc.wav',dtype='float32')
n=min(len(M),len(A)); M=M[:n]; A=A[:n]
S16=.096775; T0=48.4815; L=S16*576; HOP=S16*192
N=int(round(1672/30*sr)); t=np.arange(N)/sr
def hent(X,tt): i=np.clip((tt*sr).round().astype(int),0,n-1); return X[i]
def k(a,b): return np.clip((t-a)/(b-a),0,1)[:,None]
kl=73.47-T0                                   # sidste ord "overleve" er ude, "Det" er ikke begyndt
s1=hent(M,T0+t); s2=hent(M,T0+HOP+t); a2=hent(A,T0+HOP+t)
u=k(kl-.012,kl+.012); stemme=k(92.42-HOP-T0-.03,92.42-HOP-T0+.03)
O=s1*(1-u)+(a2*(1-stemme)+s2*stemme)*u
e=122.62-HOP-T0; ned=k(e-.03,e+.03)           # "oest" er sunget faerdig: stemmen vaek, og saa lyden lige foer omkvaedet
O=O*(1-ned)+hent(A,T0+HOP+t)*ned
f=k(N/sr-.09,N/sr-.005); O=O*(1-f)+hent(M,T0-N/sr+t)*f
O=np.clip(O/np.abs(O).max()*.97,-1,1); sf.write('lyd/klip.wav',O,sr)
r=lambda a,b: round(float(np.sqrt((O[int(a*sr):int(b*sr)]**2).mean())),3)
print('laengde',N/sr,'klip ved',round(kl,2),'slut ved',round(e,2)); print('rundt om klippet',[r(kl+d,kl+d+.05) for d in np.arange(-.3,.6,.05)]); print('slut->start',[r(N/sr-.3+d,N/sr-.25+d) for d in np.arange(0,.3,.05)],[r(d,d+.05) for d in np.arange(0,.3,.05)])
