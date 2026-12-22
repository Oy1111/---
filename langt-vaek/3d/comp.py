import numpy as np,cv2,sys,os,math
cv2.setNumThreads(1)
from post import load,grade,kv
W,H=1080,1920;CAM=np.load('cam.npy');SRC=os.environ.get('SRC','ren')
def cam(t): i=t*60;a=int(min(max(i,0),len(CAM)-2));k=i-a;c=CAM[a]*(1-k)+CAM[a+1]*k;return c[:3],c[3:12].reshape(3,3),c[12]
def proj(P,t):
    C,R,l=cam(t);q=(P-C)@R;z=-q[:,2];f=l/36*H;zz=np.maximum(z,.02);return np.stack([W/2+f*q[:,0]/zz,H/2-f*q[:,1]/zz],1),z,f
rng=np.random.default_rng(11)
def box(n): return rng.random((n,3)),rng.random((n,4))
SY=dict(rain=box(2600),ash=box(3200),emb=box(1500),coin=box(1700),conf=box(900),mote=box(500))
def wrap(p0,vel,sw,t,B,C,off):
    p=p0*B+vel*t+sw;return (p-(C+off-B/2))%B+(C+off-B/2)
def sample(z,xy):
    x=np.clip(xy[:,0]/W*z.shape[1],0,z.shape[1]-1).astype(int);y=np.clip(xy[:,1]/H*z.shape[0],0,z.shape[0]-1).astype(int);return z[y,x]
def ln(im,a,b,c,w): cv2.line(im,(int(a[0]*16),int(a[1]*16)),(int(b[0]*16),int(b[1]*16)),tuple(float(v) for v in c),max(1,int(round(w))),cv2.LINE_8,4)
def particles(z,t):
    """lineært HDR-lag i 1080p"""
    add=np.zeros((H,W,3),np.float32);C,R,l=cam(t);fw=-R[:,2];dt=1/60
    def sysm(key,B,vel,sway,amt,size,colf,streak=1.,n_near=.35,grav=None):
        p0,r=SY[key];n=int(len(p0)*min(1,amt))
        if n<=0: return
        p0,r=p0[:n],r[:n];B=np.array(B,float);off=fw*B[0]*.42;v=np.array(vel)*(0.7+.6*r[:,:1])
        def pos(tt): s=np.stack([np.sin(tt*(1+r[:,1]*2)+r[:,2]*6.3),np.cos(tt*(1.2+r[:,2]*2)+r[:,1]*6.3),np.sin(tt*1.7+r[:,3]*6.3)*.4],1)*sway;return p0*B+v*tt+s
        base=pos(t);w=(base-(C+off-B/2))%B+(C+off-B/2);d=w-base
        a,za,f=proj(pos(t-dt*streak/2)+d,t-dt*streak/2);b,zb,_=proj(pos(t+dt*streak/2)+d,t+dt*streak/2)
        ok=(za>n_near)&(zb>n_near)&(b[:,0]>-60)&(b[:,0]<W+60)&(b[:,1]>-60)&(b[:,1]<H+60)&(w[:,2]>.02)
        ok&=sample(z,(a+b)/2)>za
        fade=np.clip((za-n_near)/.5,0,1)*np.clip((B[0]*.9-za)/(B[0]*.3),0,1)
        colf(add,a,b,za,f,r,ok,fade,size)
    def simple(col,bl=1.):
        def g(im,a,b,z_,f,r,ok,fade,size):
            for i in np.nonzero(ok)[0]:
                s=size*(.5+r[i,3])*f/z_[i];w=max(1.,s);e=min(1.,s)*fade[i];ln(im,a[i],b[i]+(.01,.01),np.array(col)*e*(.4+r[i,1]*1.2),min(w,16))
        return g
    # støvregn
    ra=kv(t,[(8.3,0),(9.3,1),(17.4,1),(17.9,0),(26.8,0),(27.3,.8),(36.4,.8),(37,0),(42.6,0),(43,.6),(44.6,.6),(45.4,0),(51,0),(51.8,.8),(52.9,.8),(53.4,0)])
    if ra>0: sysm('rain',(9,9,9),(.25,.1,-7.5),0,ra,.0022,simple((.50,.42,.46)),1.6,1.6)
    # aske + gløder
    aa=kv(t,[(17.6,0),(18.6,.25),(20.7,.35),(21.0,1),(23.0,.8),(26.7,.25),(27.4,0)])
    def ash(im,a,b,z_,f,r,ok,fade,size):
        for i in np.nonzero(ok)[0]:
            s=size*(.4+r[i,3]*1.3)*f/z_[i];sp=abs(math.cos(t*(2+r[i,0]*4)+r[i,1]*6));c=(a[i]+b[i])/2;k=fade[i]*(.5+.6*r[i,2])*(1 if s<9 else .5)
            if s<1.3: ln(im,a[i],b[i]+(.01,0),np.array((.75,.62,.52))*k*s/1.3,1);continue
            s=min(s,26);cv2.ellipse(im,(int(c[0]),int(c[1])),(int(max(1,s)),int(max(1,s*(.25+.6*sp)))),r[i,1]*360+t*80*(r[i,2]-.5),0,360,tuple(float(v) for v in np.array((1.25,.98,.80))*k),-1)
    if aa>0: sysm('ash',(6.5,6.5,7),(.15,-.1,-.85),.25,aa,.0125,ash,.6)
    ea=kv(t,[(17.6,0),(17.8,.4),(20.0,.55),(20.2,.8),(20.9,.45),(23.5,.45),(26.6,.6),(30,.35),(34,.2),(36.4,0),(39.6,0),(40.0,.8),(41.3,.9),(42.4,1),(43,0)])
    if ea>0: sysm('emb',(8,8,7),(.3,.2,1.1 if t<36 else 1.6),.30,ea,.0042,simple((9.,3.2,.7) if t<36 else (8.,1.6,.5)),1.5)
    # guldregn: mønter
    ga=kv(t,[(37.55,0),(37.9,1),(39.6,.9),(40.2,0),(44.75,0),(44.95,.7),(45.9,.6),(46.5,0)])
    def coin(im,a,b,z_,f,r,ok,fade,size):
        o=np.nonzero(ok)[0]
        for i in o[np.argsort(-z_[o])]:
            s=size*(.8+.5*r[i,3])*f/z_[i];ph=t*(7+9*r[i,0])+r[i,1]*6.3;sp=abs(math.cos(ph));gl=max(0,math.cos(ph*1.+.4))**10;c=(a[i]+b[i])/2;k=fade[i]
            col=np.array((1.35,.80,.20))*(.30+.55*sp)*k+np.array((9.,6.4,2.6))*gl*k
            if s<1.6: ln(im,a[i],b[i]+(.01,0),col*min(1,s/1.6)*1.4,1);continue
            s=min(s,60);an=r[i,2]*180;x=(int(c[0]),int(c[1]));A=(int(s),int(max(1,s*sp)));tu=lambda q:tuple(float(v) for v in q)
            cv2.ellipse(im,x,A,an,0,360,tu(col),-1)
            if s>5: cv2.ellipse(im,x,(int(s*.78),int(max(1,s*sp*.78))),an,0,360,tu(col*.62),max(1,int(s*.07)))
    if ga>0: sysm('coin',(5.5,6,7.5),(.05,.0,-3.3),.04,ga,.021,coin,1.,.6)
    # konfetti
    ca=kv(t,[(49.55,0),(49.62,1),(51.2,.7),(52.4,0)])
    def conf(im,a,b,z_,f,r,ok,fade,size):
        for i in np.nonzero(ok)[0]:
            s=min(22,size*(.6+r[i,3])*f/z_[i]);sp=math.cos(t*(5+8*r[i,0])+r[i,1]*6);c=(a[i]+b[i])/2;an=t*(3+4*r[i,2])+r[i,1]*6;col=np.array([(3.,.5,1.4),(2.6,2.2,2.4),(1.,.5,2.8)][int(r[i,2]*2.99)])*(.25+.9*max(0,sp))*fade[i]
            u=np.array((math.cos(an),math.sin(an)))*s;v=np.array((-math.sin(an),math.cos(an)))*s*.55*abs(sp)
            cv2.fillConvexPoly(im,np.int32(np.array([c-u-v,c+u-v,c+u+v,c-u+v])),tuple(float(q) for q in col))
    if ca>0: sysm('conf',(7,8,7),(.0,.0,-1.05),.22,ca,.012,conf)
    ma=kv(t,[(8.5,0),(9.5,.6),(17,.6),(26.5,.4),(36,.6),(43,.8),(45,1),(49,1),(49.4,0),(51,0),(52,1),(52.9,1),(53.5,0)])
    if ma>0: sysm('mote',(6,6,5),(.08,.05,.05),.25,ma,.0032,simple((.9,.75,.7) if not 44.5<t<49 else (1.1,1.5,.6)),1.)
    return add
DLP=((-2.6,64.6,4.6),(2.6,65.0,4.6),(-2.4,73,4.8),(2.4,73.4,4.8))
def beams(t):
    e=kv(t,[(49.5,0),(49.62,1),(50.9,1),(52.2,0)])
    if e<=0: return None
    s=4;im=np.zeros((H//s,W//s,3),np.float32);bt=.801496;pu=.45+.75*math.exp(-((t-49.61)%bt)/.25);ball=np.array((0,68.6,3.75))
    L=[]
    for i,p in enumerate(DLP):
        g=np.array((1.8*math.sin(t*2.1+i*1.7),68.5+1.5*math.cos(t*1.7+i),.1));L.append((np.array(p),g,.05,.75,((1,.3,.7),(.6,.4,1),(1,.45,.5),(1,.7,.9))[i],.50*pu))
    for i in range(16):
        a=i/16*2*math.pi+t*.9;d=np.array((math.cos(a),math.sin(a)*.8,(-.75,-.35,.15,-.55)[i%4]));L.append((ball+d*.42,ball+d*6.5,.02,.22,(1,.75,.95),.22*pu))
    for p,g,r0,r1,c,k in L:
        q,z,f=proj(np.stack([p,g]),t)
        if (z<.4).any(): continue
        d=q[1]-q[0];n=np.array((-d[1],d[0]))/(np.linalg.norm(d)+1e-6);w0,w1=r0*f/z[0],r1*f/z[1];lay=np.zeros(im.shape[:2],np.float32);N=14
        for j in range(N):
            u,v=j/N,(j+1)/N;A,B=q[0]+d*u,q[0]+d*v;wa,wb=w0+(w1-w0)*u,w0+(w1-w0)*v;cv2.fillConvexPoly(lay,np.int32(np.array([A-n*wa,A+n*wa,B+n*wb,B-n*wb])/s),float(k*e*(1-u)**1.3))
        lay=cv2.GaussianBlur(lay,(0,0),2.2);im+=lay[...,None]*np.array(c,np.float32)
    return cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
_c={}
def src(i):
    if i not in _c:
        if len(_c)>5: _c.pop(next(iter(_c)))
        _c[i]=load(f'{SRC}/{i:05d}.exr')
    return _c[i]
has=lambda i:os.path.exists(f'{SRC}/{i:05d}.exr')
gr=lambda x:(np.clip(1-np.exp(-1.6*np.maximum(x@np.array([.3,.55,.15],np.float32),0)**.6),0,1)*255).astype(np.uint8)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def warp(im,fl,k):
    h,w=fl.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(im,xx+fl[...,0]*k,yy+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
STATIK=((25.9,27.1),(30.5,31.8),(42.5,43.1))   # hurtige ryk i en stille gade: flow regnes fra kamera + dybde
def camflow(z,i):
    h,w=z.shape;t=i/30;C,R,l=cam(t);f=l/36*h;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);zz=np.clip(z,.05,2000)
    q=np.stack([(xx+.5-w/2)/f*zz,-(yy+.5-h/2)/f*zz,-zz],-1).reshape(-1,3);P=C+q@R.T;o=[]
    for d in (-.5/30,.5/30):
        xy,_,_=proj(P,t+d);o.append(xy.reshape(h,w,2)*(w/W))
    return np.clip(o[1]-o[0],-160,160).astype(np.float32)
CUTS=()   # ingen klip
def frame(i,last=1634):
    a=i
    while a>0 and not has(a): a-=1
    b=i
    while b<last and not has(b): b+=1
    if not has(b): b=a
    if a==i or a==b:
        rgb,z=src(a)
        nb=i+1 if has(i+1) else i+2 if has(i+2) else None
        fl=DIS.calc(gr(rgb),gr(src(nb)[0]),None)/(nb-i) if nb else None
    else:
        k=(i-a)/(b-a);A,za=src(a);B,zb=src(b);ga,gb=gr(A),gr(B);f=DIS.calc(ga,gb,None);g=DIS.calc(gb,ga,None)
        wa,wb=warp(A,f,-k),warp(B,g,-(1-k));ea=np.abs(warp(gr(A).astype(np.float32),f,-k)-warp(gr(B).astype(np.float32),g,-(1-k)))
        rgb=wa*(1-k)+wb*k;z=np.minimum(warp(za,f,-k),warp(zb,g,-(1-k)));fl=f/(b-a)
    st=any(x<=i/30<=y for x,y in STATIK)
    if st: fl=camflow(z,i)
    if fl is not None:   # bevægelsesuskarphed, 200° lukker
        m=np.percentile(np.hypot(fl[...,0],fl[...,1]),90)
        if m>1.2:
            fl=cv2.GaussianBlur(fl,(0,0),2 if st else 4);n=int(min(33 if st else 11,3+m//(1.6 if st else 3)));acc=0
            for q in np.linspace(-.28,.28,n): acc=acc+warp(rgb,fl,float(q))
            rgb=acc/n
    return rgb,z
eio_=lambda k:k*k*(3-2*k)
def up(rgb):
    l=np.log1p(np.maximum(rgb,0));l=cv2.resize(l,(W,H),interpolation=cv2.INTER_CUBIC);l=l+.55*(l-cv2.GaussianBlur(l,(0,0),2.0));return np.expm1(np.maximum(l,0))
pre_up=up
def full(i):
    t=i/30;rgb,z=frame(i);rgb=up(rgb)
    if i>=1625 and os.path.exists(f'pre/{i:05d}.exr'):   # loop-søm: gaden ved y=80 toner over i gaden ved y=0
        q=eio_((i-1624)/11);A,B=load(f'pre/{i:05d}.exr');rgb=rgb*(1-q)+pre_up(A)*q;z=z*(1-q)+B*q
    zz=np.exp(cv2.resize(np.log(np.clip(z,.05,1000)),(W,H),interpolation=cv2.INTER_LINEAR));p=particles(z,t);
    p=cv2.GaussianBlur(p,(0,0),.9);rgb=rgb+p;b=beams(t)
    if b is not None: rgb=rgb+b
    im=grade(rgb,zz,t,zn=z)
    # rgb-shift ud mod kanten (blød)
    o=im.copy()
    for c,s in ((0,1.0022),(2,.9978)):
        M=np.array([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)]],np.float32);o[...,c]=cv2.warpAffine(im[...,c],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o,z
if __name__=='__main__':
    out=sys.argv[1];a,b,s=map(int,sys.argv[2:5]);os.makedirs(out,exist_ok=True)
    for i in range(a,b,s):
        fn=f'{out}/{i:05d}.jpg'
        if os.path.exists(fn) and '-f' not in sys.argv: continue
        im,z=full(i);cv2.imwrite(fn+'.tmp.jpg',(im[...,::-1]*255+.5).astype(np.uint8),[1,94]);os.replace(fn+'.tmp.jpg',fn)
        # nær-maske til tekst bag figurer (afstand kodet logaritmisk)
        cv2.imwrite(f'{out}/{i:05d}.z.png',cv2.resize((np.clip(np.log2(np.maximum(z,.25))+2,0,8.5)*30).astype(np.uint8),(540,960),interpolation=cv2.INTER_LINEAR))
