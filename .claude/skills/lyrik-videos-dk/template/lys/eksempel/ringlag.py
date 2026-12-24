"""lægger kransen og huen fra Blender ned i vandet efter dybden"""
import os,sys,numpy as np,cv2,OpenEXR
from lys import H,W,f32,bloed
UD=os.path.join(os.path.dirname(os.environ['LYS_HENT']),'ring')
def hent(i):
    f=f'{UD}/{i:03d}.exr'
    if not os.path.exists(f): return None
    I=Z=None
    with OpenEXR.File(f) as x:
        for d in x.parts:
            hele=lambda P,b=0.: P if P.shape[:2]==(H,W) else (lambda O,w:(O.__setitem__((slice(w[1],w[1]+P.shape[0]),slice(w[0],w[0]+P.shape[1])),P),O)[1])(np.full((H,W)+P.shape[2:],b,np.float32),[int(q) for q in d.header['dataWindow'][0]])
            C={k:np.asarray(v.pixels,np.float32) for k,v in d.channels.items()}
            for k,v in C.items():
                if 'Combined' in k and v.ndim==3: I=hele(v)
                if ('Depth' in k or k.endswith('Z')): Z=hele(v[...,0] if v.ndim==3 else v,1e4)
            if I is None and any('Combined' in k for k in C): I=hele(np.stack([next(v for k,v in C.items() if 'Combined' in k and k.endswith('.'+q)) for q in 'RGBA'],2))
    return I[...,:3].copy(),I[...,3].copy(),Z.copy()
def laeg(O,t,Zw,lys):
    q=hent(int(round(t*30)))
    if q is None: return O
    I,a,Z=q;Z=np.where(a>.02,Z,1e4);Z=cv2.erode(Z,np.ones((3,3),np.uint8));d=Zw-Z;v=np.clip(d/.030+.5,0,1);under=np.exp(-np.clip(-d,0,3)*5.5)*np.where(a>.02,1,0);k=v+(1-v)*under*.55;farve=I*v[...,None]+I*((1-v)*under*.55)[...,None]*np.float32((.16,.72,.68));A=a*k
    sh=cv2.warpAffine(a*np.clip(1-np.abs(d)*1.2,0,1),np.float32([[1,0,14],[0,1,26]]),(W,H));O=O*(1-.62*bloed(sh,16))[...,None];return O*(1-A[...,None])+farve
