import numpy as np
z=np.load('on.npz');fr=float(z['fr'])
def ac(o):
    n=len(o);F=np.fft.rfft(o-o.mean(),2*n);a=np.fft.irfft(F*np.conj(F))[:n];a/=a[0];return a*n/(n-np.arange(n))
A={k:ac(z[k]) for k in('kick','snare','hat','alle')}
# lange lags: gentagelse af loopet
for k in A:
    a=A[k];r=[]
    for lo,hi in((3,8),(8,16),(16,32),(32,64)):
        i0,i1=int(lo*fr),int(hi*fr);s=a[i0:i1];t=np.argsort(-s)[:400];pk=[]
        for i in t:
            if all(abs(i-j)>30 for j in pk): pk.append(i)
            if len(pk)>=4: break
        r.append([(round((i+i0)/fr,3),round(float(s[i]),2)) for i in pk])
    print(k,r)
# kam: P mellem .40 og .50 (og .8-1.0), sum af ac ved multipla
for k in('kick','snare','alle'):
    a=A[k];best=[]
    for P in np.arange(.40,1.0,.0002):
        i=np.arange(1,int(30/P));l=i*P*fr;v=np.interp(l,np.arange(len(a)),a);best.append((v.mean(),P))
    best.sort(reverse=True);o=[]
    for v,P in best:
        if all(abs(P-q)>.006 for _,q in o): o.append((round(float(v),3),round(P,4)))
        if len(o)>=8: break
    print(k,o)
