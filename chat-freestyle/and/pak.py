"""EXR-lag -> npy (uint8, kvadratrod): D 0-2, G 3-5, K 6-8, alfa 9. Farverne loeftes fra orange til badeandsgul"""
import sys,os,glob,numpy as np;from ark import laes
os.makedirs('pak',exist_ok=True)
def gul(c):
    r,g,b=c[...,2],c[...,1],c[...,0];q=g/np.maximum(r,1e-4);nq=np.clip(.05+1.85*q,0,.62);neu=np.clip((b/np.maximum(r,1e-4)-.22)/.25,0,1);g2=r*nq*(1-neu)+g*neu;b2=np.minimum(b*1.1+.010*r,r)*(1-neu)+b*neu;return np.stack([r,g2,b2],-1)
for f in sorted(glob.glob('r/*_G.exr')):
    n=os.path.basename(f)[:-6];u=f'pak/{n}.npy'
    if os.path.exists(u) or not os.path.exists(f'r/{n}_K.exr') or not os.path.exists(f'r/{n}_D.exr'): continue
    try: D,G,K=(laes(f'r/{n}_{q}.exr') for q in 'DGK')
    except Exception as e: print('venter',n);continue
    al=D[...,3:].clip(0,1);d,g,k=gul(D[...,:3]),gul(G[...,:3]),gul(K[...,:3]);d=d*np.array([1.,.90,.76]);k=k*np.array([1.,.86,.60])
    np.save(u,(np.dstack([np.sqrt(np.clip(d/2,0,1)),np.sqrt(np.clip(g/4,0,1)),np.sqrt(np.clip(k/2,0,1)),al])*255+.5).astype(np.uint8))
print(len(glob.glob('pak/*.npy')),'udklip')
