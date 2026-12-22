import OpenEXR,numpy as np,cv2,sys,os
def load(fn):
    with OpenEXR.File(fn) as f:
        ch=f.parts[0].channels if len(f.parts)==1 else {k:v for p in f.parts for k,v in p.channels.items()}
        rgb=z=None
        for k,v in ch.items():
            p=v.pixels
            if 'Combined' in k and p.ndim==3: rgb=p[...,:3].astype(np.float32)
            if 'Depth' in k or k.endswith('Z'): z=(p if p.ndim==2 else p[...,0]).astype(np.float32)
        if rgb is None:
            g=lambda c:[v.pixels for k,v in ch.items() if 'Combined' in k and k.endswith('.'+c)][0].astype(np.float32);rgb=np.dstack([g('R'),g('G'),g('B')])
    return np.nan_to_num(rgb,posinf=50),np.nan_to_num(z,posinf=1e4)
C=lambda *a:np.array(a,np.float32)/255
# duotone-ramper: (sort, dyb, mellem, lys, hvid)
RP=dict(
 cover=(C(12,4,16),C(74,12,52),C(168,24,58),C(246,120,104),C(255,238,222)),
 ild=(C(12,5,8),C(82,14,16),C(204,52,18),C(255,152,48),C(255,240,204)),
 guld=(C(12,7,8),C(76,34,14),C(190,108,20),C(255,196,74),C(255,248,214)),
 blod=(C(10,3,6),C(80,5,14),C(186,14,20),C(255,88,60),C(255,226,206)),
 kold=(C(7,6,18),C(30,24,72),C(84,64,150),C(170,160,226),C(240,240,255)),
 groen=(C(5,9,12),C(10,46,42),C(38,122,72),C(176,214,110),C(250,250,214)),
 fest=(C(14,3,20),C(86,8,84),C(214,24,124),C(255,120,170),C(255,238,240)))
ST=[(0,'cover'),(17.45,'cover'),(17.75,'ild'),(26.3,'ild'),(26.8,'cover'),(36.3,'cover'),(36.95,'guld'),(39.8,'guld'),(40.7,'blod'),(42.5,'blod'),(43.1,'kold'),(44.35,'kold'),(45.3,'groen'),(49.2,'groen'),(49.5,'fest'),(50.9,'fest'),(51.7,'cover'),(60,'cover')]
def ramp(t):
    for (a,x),(b,y) in zip(ST,ST[1:]):
        if a<=t<b: k=(t-a)/(b-a);k=k*k*(3-2*k);return [p*(1-k)+q*k for p,q in zip(RP[x],RP[y])]
pos=np.array([0,.20,.48,.78,1.0],np.float32)
def kv(t,ks): return float(np.interp(t,[k[0] for k in ks],[k[1] for k in ks]))
FOG=[(0,.012),(14,.014),(15.5,.022),(17.5,.022),(18.2,.020),(26.8,.020),(27.2,.016),(36,.014),(42.8,.030),(45,.034),(49,.034),(49.5,.03),(51.5,.020),(52.9,.018),(53.6,.012)]
FOGI=[(0,.030),(15.2,.024),(17.5,.018),(17.8,.07),(20.1,.12),(26.6,.09),(27,.026),(31.9,.03),(36.4,.02),(38,.06),(41,.04),(43,.030),(45.4,.075),(48.8,.05),(48.95,.0),(49.45,.0),(49.65,.085),(51.5,.030),(53.6,.030)]
EXPO=[(0,1.8),(8.5,1.8),(9.8,1.5),(15.4,2.0),(17.5,1.7),(17.8,1.05),(26.6,1.05),(27.1,1.3),(36.4,1.2),(38,.95),(41.8,.9),(43,1.8),(46,1.6),(49.3,1.4),(49.6,1.35),(51.6,1.9),(52.8,2.0),(53.6,1.8)]
def grade(rgb,z,t,bw=None,zn=None):
    bw=bw if bw is not None else kv(t,[(0,.22),(8.2,.22),(9.8,.86),(52.9,.86),(53.7,.22)])
    H,W=z.shape;q=z if zn is None else zn   # dis i dybdens egen opløsning, så hus→himmel ikke giver en lys kant
    fog=1-np.exp(-np.clip(q-1.5,0,220)*kv(t,FOG));fog=np.where(q>600,.30,fog).astype(np.float32)
    if zn is not None: fog=cv2.GaussianBlur(cv2.resize(fog,(W,H),interpolation=cv2.INTER_LINEAR),(0,0),1.2)
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
    x=rgb*kv(t,EXPO)
    # dis der samler lys fra scenen (stor bloom ganget ind i disen)
    lo=cv2.resize(np.minimum(x,6),(W//8,H//8),interpolation=cv2.INTER_AREA);vol=cv2.resize(cv2.GaussianBlur(lo,(0,0),W/8/9),(W,H),interpolation=cv2.INTER_CUBIC)
    x=x*(1-fog*.82)[...,None]+(fog[...,None]*(kv(t,FOGI)+vol*.85))
    l=x@np.array([.30,.55,.15],np.float32)
    # bloom + halation
    hi=np.clip(l-.75,0,7);h2=cv2.resize(hi,(W//2,H//2),interpolation=cv2.INTER_AREA);b1=cv2.resize(cv2.GaussianBlur(h2,(0,0),W/2/170),(W,H));h4=cv2.resize(hi,(W//4,H//4),interpolation=cv2.INTER_AREA);b2=cv2.resize(cv2.GaussianBlur(h4,(0,0),W/4/42),(W,H));b3=cv2.resize(cv2.GaussianBlur(h4,(0,0),W/4/11),(W,H))
    l2=l+b1*.30+b2*.20+b3*.12
    tm=lambda v:1-np.exp(-1.28*np.clip(v,0,None)**.80)
    y=np.clip(tm(l2),0,1);R=ramp(t);duo=np.dstack([np.interp(y,pos,[r[c] for r in R]) for c in range(3)]).astype(np.float32)
    col=np.dstack([tm(x[...,c]+(b1*.3+b2*.2+b3*.12)) for c in range(3)]);col=np.clip(col,0,1)
    o=duo*bw+col*(1-bw);hal=np.clip(b2*.22+b1*.10,0,.5);o[...,0]+=hal*.42*(1-o[...,0]);o[...,1]+=hal*.10*(1-o[...,1])
    return np.clip(o,0,1)
if __name__=='__main__':
    d=sys.argv[1];out=[];
    for f in sorted(os.listdir(d)):
        if f.endswith('.exr') and 'tmp' not in f:
            if len(sys.argv)>3 and sys.argv[3] and str(int(f[:5])) not in sys.argv[3].split(','): continue
            t=int(f[:5])/30;rgb,z=load(f'{d}/{f}');im=(grade(rgb,z,t)[...,::-1]*255).astype(np.uint8);cv2.putText(im,f'{t:.2f}',(8,24),0,.7,(255,255,255),2);out.append(im)
    if not out: sys.exit('ingen billeder')
    n=int(sys.argv[4]) if len(sys.argv)>4 else 5
    while len(out)%n: out.append(np.zeros_like(out[0]))
    rows=[np.hstack(out[i:i+n]) for i in range(0,len(out),n)];s=np.vstack(rows);k=min(1,2000/s.shape[1]);cv2.imwrite(sys.argv[2],cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
