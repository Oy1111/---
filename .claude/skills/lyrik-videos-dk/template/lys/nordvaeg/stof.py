"""Dunjakken regnet ud som rigtigt stof med luft i: hvert felt er syet fast i sømmene, stoffet er lidt for stort, og trykket puster det op. Folderne kommer af sig selv.
En enhed = ét dunfelt (baffle). y peger OP. Resultat: gem/<navn>.npz med punkterne (x,y,z) i et gitter."""
import numpy as np, numba as nb, sys, time, cv2
@nb.njit(fastmath=True,cache=True)
def led(P,M,dj,di,L,k,ks,start_j,step_j,start_i,step_i):
    nj,ni=M.shape
    for j in range(start_j,nj-max(dj,0),step_j):
        for i in range(start_i,ni,step_i):
            a=j+dj;b=i+di
            if b<0 or b>=ni or a>=nj:continue
            wa=M[j,i];wb=M[a,b];w=wa+wb
            if w==0:continue
            dx=P[a,b,0]-P[j,i,0];dy=P[a,b,1]-P[j,i,1];dz=P[a,b,2]-P[j,i,2]
            l=(dx*dx+dy*dy+dz*dz)**.5+1e-9;r=L[j,i];q=(l-r)/l*(k if l>r else ks)/w
            P[j,i,0]+=wa*q*dx;P[j,i,1]+=wa*q*dy;P[j,i,2]+=wa*q*dz
            P[a,b,0]-=wb*q*dx;P[a,b,1]-=wb*q*dy;P[a,b,2]-=wb*q*dz
@nb.njit(fastmath=True,cache=True)
def skub(P,Q,M,tryk,daemp):
    nj,ni=M.shape
    for j in range(1,nj-1):
        for i in range(1,ni-1):
            if M[j,i]==0:continue
            ax=P[j,i+1,0]-P[j,i-1,0];ay=P[j,i+1,1]-P[j,i-1,1];az=P[j,i+1,2]-P[j,i-1,2]
            bx=P[j+1,i,0]-P[j-1,i,0];by=P[j+1,i,1]-P[j-1,i,1];bz=P[j+1,i,2]-P[j-1,i,2]
            nx=ay*bz-az*by;ny=az*bx-ax*bz;nz=ax*by-ay*bx;l=(nx*nx+ny*ny+nz*nz)**.5+1e-12
            for c,n in ((0,nx),(1,ny),(2,nz)):
                v=(P[j,i,c]-Q[j,i,c])*daemp;Q[j,i,c]=P[j,i,c];P[j,i,c]+=v+tryk*n/l
            if P[j,i,2]<-.02:P[j,i,2]=-.02
def maal(R,dj,di,gx,gy):
    L=np.zeros(R.shape[:2],np.float32);nj,ni=L.shape
    a=R[:nj-dj] if dj else R;b=R[dj:] if dj else R
    if di>0:d=b[:,di:]-a[:,:ni-di];L[:nj-dj,:ni-di]=np.hypot(d[...,0]*gx,d[...,1]*gy)
    elif di<0:d=b[:,:di]-a[:,-di:];L[:nj-dj,-di:]=np.hypot(d[...,0]*gx,d[...,1]*gy)
    else:d=b-a;L[:nj-dj]=np.hypot(d[...,0]*gx,d[...,1]*gy)
    return L
def sy(form,bredde,rows,seed,gx=1.13,gy=1.26,tryk=1.,niv=(12,24,48,96),skridt=(900,500,320,200),kant=(1,1)):
    """form(u,v)->(x,y) med u 0..1 og v i felter 0..rows. bredde = ca. bredde i enheder."""
    rng=np.random.default_rng(seed);P=None
    for lv,(n,ns) in enumerate(zip(niv,skridt)):
        ni=int(round(bredde*n))+1;nj=int(round(rows*n))+1
        u,v=np.meshgrid(np.linspace(0,1,ni),np.linspace(0,rows,nj));x,y=form(u,v);R=np.stack([x,y],-1).astype(np.float32)
        M=np.ones((nj,ni),np.float32)
        for k in range(rows+1):M[int(round(k*n)) if k<rows else nj-1]=0
        if kant[0]:M[:,0]=0
        if kant[1]:M[:,-1]=0
        if P is None:
            P=np.zeros((nj,ni,3),np.float32);P[...,:2]=R
            s=np.abs(np.sin(np.pi*v));r=cv2.GaussianBlur(rng.normal(0,1,(nj,ni)).astype(np.float32),(0,0),1.3);r/=r.std()
            P[...,2]=.3*s+.03*r*(s>.01)
        else:
            P=cv2.resize(P,(ni,nj),interpolation=cv2.INTER_CUBIC)
            r=cv2.GaussianBlur(rng.normal(0,1,(nj,ni)).astype(np.float32),(0,0),1.6);r/=r.std();P[...,2]+=.0035*r*M
        f=M==0;P[f,0]=R[f,0];P[f,1]=R[f,1]
        sz=cv2.GaussianBlur(rng.normal(0,1,(1,ni)).astype(np.float32),(0,0),n*.05+.6)[0];P[f,2]=0
        Q=P.copy();h=1./n
        C=[(0,1,1.,1.),(1,0,1.,1.),(1,1,.35,.35),(1,-1,.35,.35)]
        Ls=[(dj,di,maal(R,dj,di,gx,gy),k,ks) for dj,di,k,ks in C]
        b=max(2,int(round(n*.045)));Lb=[(0,b,maal(R,0,b,gx,gy)),(b,0,maal(R,b,0,gx,gy))]
        t=time.time()
        for s in range(ns):
            skub(P,Q,M,np.float32(tryk*.020*h*(min(1,s/40) if lv==0 else 1)),np.float32(.96 if s<ns*.7 else .85))
            for dj,di,L,k,ks in Ls:
                for o in (0,1):
                    if dj==0:led(P,M,dj,di,L,k*.5*2,ks*.9,0,1,o,2)
                    else:led(P,M,dj,di,L,k,ks*.9,o,2,0,1)
            for dj,di,L in Lb:led(P,M,dj,di,L,0.,.10,0,1,0,1)
        print(f'  {n}/felt {ni}x{nj} {time.time()-t:.1f} s  hoejde {P[...,2].max():.3f}',flush=True)
    return P
if __name__=='__main__':
    t=time.time();P=sy(lambda u,v:(u*2.4,v),2.4,2,3,niv=(12,24,48,96))
    x,y,z=P[...,0],P[...,1],P[...,2];n=P.shape
    dz=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0));dz/=np.linalg.norm(dz,axis=-1,keepdims=True)
    l=np.array([-.5,.65,.55]);l/=np.linalg.norm(l);s=np.clip(dz@l,0,1);hv=l+[0,0,1];hv/=np.linalg.norm(hv);sp=np.clip(dz@hv,0,1)**30
    I=np.clip(40*s+130*sp+6,0,255).astype(np.uint8)[::-1];cv2.imwrite('proeve_stof.png',cv2.resize(I,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC));print(time.time()-t)
