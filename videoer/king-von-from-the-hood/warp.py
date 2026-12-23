"""warp.py MAPPE a b – ulige frames ved 3D-reprojektion af naboen (dybde + kamera): kameraet kører på enere, figurerne på toere.
   Skriver MAPPE/wNNNNN.jpg + MAPPE/warp_a.json (ok = andel gyldige pixels).   warp.py test MAPPE f f f sammenligner med ægte renders."""
import cv2,numpy as np,sys,os,json,OpenEXR
cv2.setNumThreads(1); f32=np.float32; W,H=720,1280
C={}
def cam(d):
    if d not in C: q=np.load(f'fr/cam_{d}.npz'); C[d]={int(f):(M,np.linalg.inv(M),P) for f,M,P in zip(q['f'],q['M'],q['P'])}
    return C[d]
def dust(z,c,near):
    """fjerner løse støvkorn fra dybden, men rører ikke tynde stænger og ledninger (de er lange, støv er små pletter)"""
    def smaa(m):
        n,L,S,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); ok=(S[:,4]<=46)&(S[:,2]<=11)&(S[:,3]<=11); ok[0]=False; return ok[L]
    z=np.where(smaa((z<c*.97)&(near>z*1.06)),c,z).astype(f32)
    return z
def zread(p):
    q=OpenEXR.File(p).channels(); z=np.asarray(q['V'].pixels if 'V' in q else list(q.values())[0].pixels,f32); z=np.ascontiguousarray(np.minimum(z if z.ndim==2 else z[...,0],4000.),dtype=f32); k5=np.ones((5,5),np.uint8); c=cv2.erode(cv2.dilate(z,k5),k5); near=cv2.erode(c,np.ones((9,9),np.uint8)); return dust(z,c,near)
GX,GY=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32))
def to_view(P,z,X,Y):
    nx=(X+.5)/W*2-1; ny=1-(Y+.5)/H*2; return z*(nx+P[0,2])/P[0,0],z*(ny+P[1,2])/P[1,1],-z
def tf(M,v): return [M[i,0]*v[0]+M[i,1]*v[1]+M[i,2]*v[2]+M[i,3] for i in range(3)]
def to_px(P,v):
    z=-v[2]; z=np.where(np.abs(z)<1e-6,1e-6,z); nx=(P[0,0]*v[0]+P[0,2]*v[2])/z; ny=(P[1,1]*v[1]+P[1,2]*v[2])/z; return (nx+1)*W/2-.5,(1-ny)*H/2-.5,z
def splat(z,ca,ct):
    v=to_view(ca[2],z,GX,GY); u,w,zz=to_px(ct[2],tf(ct[1],tf(ca[0],v))); u=u.ravel(); w=w.ravel(); zz=zz.ravel(); k=(zz>.02)&(u>-1)&(u<W)&(w>-1)&(w<H); u,w,zz=u[k],w[k],zz[k]; o=np.argsort(-zz,kind='stable'); u,w,zz=u[o],w[o],zz[o]
    D=np.zeros((H+2)*(W+2),f32); x0=np.floor(u).astype(np.int32)+1; y0=np.floor(w).astype(np.int32)+1
    idx=np.stack([y0*(W+2)+x0,y0*(W+2)+x0+1,(y0+1)*(W+2)+x0,(y0+1)*(W+2)+x0+1],1).clip(0,len(D)-1); D[idx.ravel()]=np.repeat(zz,4); return D.reshape(H+2,W+2)[1:-1,1:-1]
def samp(I,z,zmax,znear,cs,ct,D):
    v=to_view(ct[2],D,GX,GY); u,w,zz=to_px(cs[2],tf(cs[1],tf(ct[0],v))); u=u.astype(f32); w=w.astype(f32); c=cv2.remap(I,u,w,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); zs=cv2.remap(zmax,u,w,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=-1.); zn=cv2.remap(znear,u,w,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=0.); ok=(zs>0)&(zz>0)&(zz<zs*1.04+.03)&(u>-.5)&(u<W-.5)&(w>-.5)&(w<H-.5); return c,ok,ok&(zn>zz*.94-.03)
def fillh(D):
    m=D<=0
    if m.any():
        big=np.where(m,1e9,D).astype(f32); e=cv2.erode(big,np.ones((3,3),np.uint8)); q=m&(e<1e8); D=np.where(q,e,D)
    return D
def mid(d,f,A,B,zA,zB,fa=None,fb=None):
    c=cam(d); ca,cb,ct=c[f-1 if fa is None else fa],c[f+1 if fb is None else fb],c[f]; k3=np.ones((3,3),np.uint8); za=cv2.erode(zA,k3); zb=cv2.erode(zB,k3)
    DA=fillh(splat(za,ca,ct)); DB=fillh(splat(zb,cb,ct)); D=np.where(DA>0,DA,DB); hole=D<=0; D=cv2.medianBlur(np.where(hole,30.,D).astype(f32),3)
    a,b=A.astype(f32),B.astype(f32); k9=np.ones((9,9),np.uint8); Ia,oa,na=samp(a,zA,cv2.dilate(zA,k3),cv2.erode(zA,k9),ca,ct,D); Ib,ob,nb=samp(b,zB,cv2.dilate(zB,k3),cv2.erode(zB,k9),cb,ct,D); oa&=~hole; ob&=~hole
    # ren A > ren B > A ved kant > B ved kant
    wa=np.where(oa&na,1.,np.where(ob&nb,0.,np.where(oa,1.,np.where(ob,0.,.5)))).astype(f32); wb=cv2.GaussianBlur(wa,(0,0),.7); wa=np.where(oa&ob&na&nb,wb,wa)[...,None]
    M=Ia*wa+Ib*(1-wa); ok=oa|ob
    # ring om silhuetter, hvor begge naboer har kant-rester: udfyld fra ren baggrund lige ved siden af
    cl=((oa&na)|(ob&nb))&~hole; un=~cl
    if un.any():
        w=(cl&(D>.9*cv2.dilate(D,np.ones((11,11),np.uint8)))).astype(f32); den=cv2.GaussianBlur(w,(0,0),2.6); num=cv2.GaussianBlur(M*w[...,None],(0,0),2.6); g=un&(den>.03); M[g]=num[g]/den[g][:,None]
    q=dict(ok=float(ok.mean()),a=float(oa.mean())); 
    # blød kant (anti-aliasing) langs silhuetterne
    Dm=cv2.medianBlur(D,3); e=(cv2.dilate(Dm,k3)>cv2.erode(Dm,k3)*1.05+.03).astype(f32); e=cv2.GaussianBlur(e,(0,0),.8)[...,None]; M=M*(1-e)+cv2.GaussianBlur(M.astype(f32),(0,0),.75)*e
    dd=cv2.GaussianBlur(np.abs(Ia-Ib).mean(2)*(oa&ob),(0,0),3); q['dif']=float(np.percentile(dd,99)); return np.clip(M+.5,0,255).astype(np.uint8),q
def load(d,f): return cv2.imread(f'fr/{d}/{f:05d}.jpg'),(zread(f'fr/{d}/{f:05d}_z.exr') if os.path.exists(f'fr/{d}/{f:05d}_z.exr') else None)
if __name__=='__main__':
    if sys.argv[1]=='test':
        d=sys.argv[2]
        for f in map(int,sys.argv[3:]):
            A,zA=load(d,f-1); B,zB=load(d,f+1); M,q=mid(d,f,A,B,zA,zB); cv2.imwrite(f'test/w{f:05d}.jpg',M,[1,97]); print(f,{k:round(v,3) for k,v in q.items()})
    else:
        d,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R={}
        for f in range(a|1,b,2):
            if f-1 not in cam(d) or f+1 not in cam(d): continue
            A,zA=load(d,f-1); B,zB=load(d,f+1)
            if A is None or B is None or zA is None or zB is None: continue
            M,q=mid(d,f,A,B,zA,zB); cv2.imwrite(f'fr/{d}/w{f:05d}.jpg',M,[1,97]); R[f]=q
        json.dump(R,open(f'fr/{d}/warp_{a}.json','w'))
