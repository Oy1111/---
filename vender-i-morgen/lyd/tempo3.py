import numpy as np
z=np.load('on.npz');fr=float(z['fr'])
def lines(o,a,b,k=7,lo=1.0,hi=9.5):
    s=o[int(a*fr):int(b*fr)];s=(s-s.mean())*np.hanning(len(s));N=2**19;F=abs(np.fft.rfft(s,N));f=np.fft.rfftfreq(N,1/fr)
    m=(f>lo)&(f<hi);F=F[m];f=f[m];F/=F.max();out=[]
    for i in np.argsort(-F):
        if all(abs(f[i]-g)>1.6/(b-a) for g,_ in out): out.append((f[i],F[i]))
        if len(out)>=k: break
    return [(round(float(g),3),round(float(v),2)) for g,v in out]
for nm in('snare','kick','hat'):
    print('==',nm)
    for a,b in((0,141),(20,60),(78,96),(94,110),(108,126),(78,126)): print((a,b),lines(z[nm],a,b))
