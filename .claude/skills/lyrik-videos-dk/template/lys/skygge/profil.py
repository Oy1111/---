"""hoved og skuldre fra figurerne som skygger. profil(hvem, haar, drej) -> punkter og trekanter i hovedhoejder: (0,0) = midt i hovedet, 1 = hagen til issen. drej=90 = lige fra siden"""
import numpy as np,functools
from haand import D,rot,euler,omrids,loop_del,f32
@functools.lru_cache(16)
def _fig(hv):
    q=np.load(f'{D}/fig_{hv}.npz');navn=[str(x) for x in q['navn']];B=q['B'];d={}
    for k in q['dele']: k=str(k);d[k.split('.')[0]]=(q['P_'+k].astype(float),q['T_'+k],q['W_'+k])
    return navn,B,d
@functools.lru_cache(64)
def profil(hv,haar,toej=True,ned=2.4):
    navn,B,d=_fig(hv);h=B[navn.index('Head')][:3,3];P,T,W=d['krop'];w=W[:,navn.index('Head')];hp=P[w>.8];top=hp[:,1].max();fr=hp[:,2].max();ha=h[1]-.0;Lh=(top-ha)
    c=np.array([h[0],(top+ha)/2+.02*Lh,h[2]+.35*Lh*0]);U=[];TT=[];o=0
    for k,(P,T,W) in d.items():
        if k.startswith('haar_') and k!='haar_'+haar: continue
        if k.startswith('toej_') and not toej: continue
        q=(P-c)/Lh;ok=q[:,1]>-ned
        # ikke arme: skaer ved skulderen
        t=T[ok[T].all(1)]
        if k=='krop':
            _,u,inv=np.unique(np.round(q,5),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();q=q[u];t=inv[t];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];n=len(q);S,t=loop_del(n,t);q=S@q
        U.append(q);TT.append(t+o);o+=len(q)
    return np.concatenate(U),np.concatenate(TT).astype(np.int32)
def hoved(hv,haar,x,y,st,drej=90,nik=0,rul=0,toej=True,ned=2.4):
    """punkter paa skaermen. st = hovedets hoejde i billedpunkter. drej 90 = kigger mod hoejre, -90 = mod venstre"""
    P,T=profil(hv,haar,toej,ned);w=np.clip((P[:,1:2]+.75)/.5,0,1);R=rot((1,0,0),nik)@rot((0,0,1),rul);n=np.array([0,-.55,0]);Q=(P-n)@R.T+n;P=P*(1-w)+Q*w;P=P@rot((0,1,0),drej).T;return np.stack([P[:,0]*st+x,-P[:,1]*st+y,P[:,2]*st],1),T
