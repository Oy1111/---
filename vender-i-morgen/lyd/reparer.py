"""reparerer de beskadigede mp3-pakker i udsnittet: python3 reparer.py -> full_r.wav (float32)"""
import soundfile as sf,numpy as np
from scipy.signal import butter,sosfiltfilt,fftconvolve
b,sr=sf.read('full_f.wav',dtype='float32');x=b.astype(np.float64).copy();S0=79.97;I=lambda t:int(round((S0+t)*sr))
def vindue(n,a,f):                                                     # 1 inde, 0 ude, bloed kant paa f proever
    w=np.ones(n);k=.5-.5*np.cos(np.pi*(np.arange(f)+.5)/f)
    if a[0]: w[:f]=k
    if a[1]: w[-f:]=k[::-1]
    return w
def side(t0,t1,niv=0.,f=3.):
    """sidesignalet er oedelagt: lad kun midten blive"""
    i,j=I(t0),I(t1);w=vindue(j-i,(1,1),int(f*sr/1000));M=(x[i:j,0]+x[i:j,1])/2;S=(x[i:j,0]-x[i:j,1])/2;S=S*(1-w)+S*niv*w;x[i:j,0]=M+S;x[i:j,1]=M-S
def kanal(t0,t1,fra,til,f=2.):
    i,j=I(t0),I(t1);w=vindue(j-i,(1,1),int(f*sr/1000));x[i:j,til]=x[i:j,til]*(1-w)+x[i:j,fra]*w
side(21.997,22.034);side(37.103,37.136)
def daemp(t0,t1,hz,g,f=5.):
    i,j=I(t0),I(t1);p=2000;h=sosfiltfilt(butter(4,hz,'hp',fs=sr,output='sos'),x[i-p:j+p],axis=0)[p:-p];x[i:j]-=h*(1-g)*vindue(j-i,(1,1),int(f*sr/1000))[:,None]
daemp(37.099,37.133,2500,.38)
kanal(34.815,34.829,1,0)
# ---- 6.754-6.914: stoejudbrud (35 ms), derefter en venstre kanal i stykker og ingen diskant
def ar_udfyld(y,a,b,orden=140,kant=1300):
    """udfylder y[a:b] saa et linearet forudsigelsesfilter passer baade forfra og bagfra (mindste kvadrater)"""
    s0,s1=a-kant,b+kant;v=y[s0:s1].copy();u=np.arange(a-s0,b-s0);v[u]=np.linspace(v[u[0]-1],v[u[-1]+1],len(u));n=len(v);kendt=np.ones(n,bool);kendt[u]=False
    for _ in range(4):
        X=np.lib.stride_tricks.sliding_window_view(v,orden+1);ok=np.ones(len(X),bool) if _ else np.array([kendt[k:k+orden+1].all() for k in range(len(X))])
        P=X[ok];A_=P[:,:-1][:,::-1];c=np.linalg.solve(A_.T@A_+1e-6*np.trace(A_.T@A_)/orden*np.eye(orden),A_.T@P[:,-1]);h=np.concatenate([[1.],-c])
        F=np.zeros((n-orden,n))
        for k in range(n-orden): F[k,k:k+orden+1]=h[::-1]
        U=F[:,u];z=-F[:,kendt]@v[kendt];v[u]=np.linalg.lstsq(U,z,rcond=1e-8)[0]
    return v[u]
A,B,C,D=I(6.7535),I(6.7905),I(6.8235),I(6.9135);q=6;f=int(.003*sr);ms=lambda t:int(t*sr/1000)
y=x[A-ms(400):D+ms(400)].copy();o=A-ms(400);a,b_,c,d=A-o,B-o,C-o,D-o
y[a:b_]=np.linspace(0,1,b_-a)[:,None]*(y[b_+2,1]-y[a-1])+y[a-1]                    # hoejre er god igen fra B
k=np.clip((np.arange(len(y))-(c-ms(4)))/ms(8),0,1)[:,None];k=k*k*(3-2*k);ve=np.where(np.arange(len(y))<a,0,1)[:,None]
y[:,0:1]=np.where(np.arange(len(y))[:,None]<b_,y[:,0:1],y[:,1:2]*(1-k)+y[:,0:1]*k)   # venstre laaner hoejre indtil C
lp=butter(6,3000,'lp',fs=sr,output='sos');L=np.stack([sosfiltfilt(lp,y[:,j]) for j in(0,1)],1);Hh=y-L
from scipy.signal import resample_poly
for j in(0,1):
    l=resample_poly(L[:,j],1,q);aa,bb=a//q-1,b_//q+2;l[aa:bb]=ar_udfyld(l,aa,bb);u=resample_poly(l,q,1)[:len(L)];w=np.zeros(len(L));w[a:b_]=1;w=np.convolve(w,np.hanning(ms(4)|1)/np.hanning(ms(4)|1).sum(),'same');L[:,j]=L[:,j]*(1-w)+u*w
# diskant: spejling af de sidste 150 ms foer hullet (blid og uden ny ansats)
n=d-a;sp=Hh[a-n:a][::-1].copy();r=lambda s:np.sqrt((s**2).mean());w=np.ones(n);w[:f]=np.linspace(0,1,f);w[-ms(6):]=np.linspace(1,0,ms(6));w=w[:,None]
bl=(np.arange(n)>=(b_-a))[:,None];Hh[a:d]=Hh[a:d]*(1-w)+sp*w
x[A-ms(6):D+ms(6)]=(L+Hh)[a-ms(6):d+ms(6)]
sf.write('full_r.wav',x.astype(np.float32),sr,subtype='FLOAT')
for t in(6.80,22.02,34.83,37.12): z=x[I(t-.05):I(t+.05)];print(t,'top nu',round(float(np.abs(z).max()),2))
