from syn import *
import syn,importlib
M={}
def f(m,n):
    if m not in M:M[m]=importlib.import_module(m)
    return getattr(M[m],n)
# (start i sangen, modul, scene, fremkald-tal)
S_=[(14.73,'s1','s_penge',{}),(18.10,'s2','s_slik',{}),(20.68,'s1','s_vase',{}),(23.05,'s1','s_lige',{}),(24.16,'s1','s_se',{}),(26.60,'s2','s_sige',{}),(28.70,'s2','s_hele',{}),(30.74,'s2','s_bedrag',dict(korn=.02,vig=.5)),(33.66,'s2','s_oejne',{}),(35.46,'s2','s_barn',{}),(38.52,'s2','s_invit',{}),(40.94,'s3','s_imit',{}),(42.88,'s3','s_laenge',{}),(45.28,'s3','s_bar',{}),(46.60,'s3','s_sand',{}),(49.90,'s3','s_why',{}),(51.45,'s3','s_domino',{}),(53.70,'s3','s_110',{}),(56.16,'s4','s_stik',{}),(58.72,'s4','s_mig',{}),(61.20,'s4','s_start',{}),(63.66,'s4','s_maske',{}),(66.12,'s4','s_mare',{}),(67.92,'s4','s_slut',{})]
def scene(s):
    i=max(k for k,q in enumerate(S_) if s>=q[0]-1e-6);return i,S_[i]
# overgangen IND i hver scene (nummer i S_)
OV={1:('whip',{}),2:('taend',{}),3:('flis',{}),4:('zoom',dict(x=330,y=1160,z=2.2)),5:('blink',{}),6:('skyd',dict(r=(0,1))),7:('zoom',dict(z=.5)),8:('striber',{}),9:('zoom',dict(x=540,y=1230,z=2.0)),10:('iris',dict(x=555,y=140,r0=70)),11:('drej',{}),12:('op',{}),13:('taend',{}),14:('ingen',{}),15:('skyd',dict(r=(-1,0))),16:('drej',dict(r=-1)),17:('taage',{}),18:('iris',dict(x=800,y=1285,r0=40)),19:('sluk',{}),20:('iris',dict(x=540,y=1180,r0=20)),21:('ingen',{}),22:('whip',dict(r=-1)),23:('ingen',{})}
import overgang as O
def raa(i,s):a,m,n,k=S_[i];return f(m,n)(s)
def film(s,t):
    i,(a,m,n,k)=scene(s);L=raa(i,s);ty,p=OV.get(i,('ingen',{}));d=O.EFTER_.get(ty,0)
    if d and s<a+d:L=O.efter(ty,(s-a+1/60)/d,L,lambda:raa(i-1,a-1/30).copy(),p)
    if i+1<len(S_):
        ty,p=OV[i+1];d=O.FOER.get(ty,0);b=S_[i+1][0]
        if d and s>b-d:kk=kl((s-b+d)/d);L=O.foer(ty,kk,L,p);L=L*mix(1.,top(400,660,.9),min(1,2*kk)) if ty=='zoom' else L
    I=fremkald(np.ascontiguousarray(L.astype(f32)),t,**{**dict(eks=1.25,korn=.05,vig=.7,tone=((.004,.008,.016),(0,0,0))),**k});I=skrift(I,syn.TXT,s,falm=.10)
    for g in syn.EFTER:I=g(I,s)
    return vandmaerke(maerkat(I,'POV: intet her er, hvad det ligner',t,til=4.1))
