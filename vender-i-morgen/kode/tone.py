import os;os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np,numba as nb
def exr(p):
    import OpenEXR
    with OpenEXR.File(p) as f:
        c=f.channels()
        for k in('RGB','RGBA'):
            if k in c: return np.asarray(c[k].pixels)[:,:,:3].astype(np.float32)
        return np.stack([np.asarray(c[[q for q in c if q.split('.')[-1]==x][0]].pixels) for x in'RGB'],-1).astype(np.float32)
# AgX (Benjamin Wrensch' kompakte udgave): filmagtig tonekurve, hvor staerkt lys mister farve i stedet for at braende ud
_A=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]],np.float32)
_B=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]],np.float32)
@nb.njit(parallel=True,fastmath=True,cache=True)
def agx(x,ev=0.,kon=1.12,mat=1.10):
    h,w,_=x.shape;o=np.empty((h,w,3),np.float32);g=2.**ev
    for i in nb.prange(h):
        for j in range(w):
            r=max(x[i,j,0],0.)*g;gg=max(x[i,j,1],0.)*g;b=max(x[i,j,2],0.)*g;v0=0.;v=[0.,0.,0.]
            for k in range(3):
                t=_A[k,0]*r+_A[k,1]*gg+_A[k,2]*b;t=np.log2(max(t,1e-10));t=(min(max(t,-12.47393),4.026069)+12.47393)/16.5
                t2=t*t;t4=t2*t2;t=15.5*t4*t2-40.14*t4*t+31.96*t4-6.868*t2*t+.4298*t2+.1191*t-.00232;v[k]=max(t,0.)**kon
            l=.2126*v[0]+.7152*v[1]+.0722*v[2]
            for k in range(3): v[k]=l+(v[k]-l)*mat
            for k in range(3): o[i,j,k]=min(max(_B[k,0]*v[0]+_B[k,1]*v[1]+_B[k,2]*v[2],0.),1.)
    return o                       # allerede i skaerm-gamma (2.2)
