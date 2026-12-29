"""baggrunden uden figuren: masken fyldes udefra og ind (push-pull), og får korn og bløde kanter"""
import cv2,numpy as np,sys
def fyld(g,m):
    g=g.astype(np.float32); w=(1-np.clip(m*1.0,0,1)).astype(np.float32); G=[g*w];WW=[w]
    while min(G[-1].shape)>4: G.append(cv2.resize(G[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); WW.append(cv2.resize(WW[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    u=G[-1]/np.maximum(WW[-1],1e-4)
    for a,b in zip(G[-2::-1],WW[-2::-1]): u=cv2.resize(u,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR); u=a+u*(1-b)
    return u
for n in sys.argv[1:]:
    g=cv2.imread(f'pl/{n}.png',0); m=cv2.imread(f'pl/{n}_m.png',0).astype(np.float32)/255; k=np.ones((3,3),np.uint8); M=cv2.GaussianBlur(cv2.dilate(m,k,iterations=26),(0,0),6); M[cv2.dilate(m,k,iterations=18)>.3]=1; u=fyld(g,M); u+=np.random.default_rng(1).normal(0,2.2,u.shape)*M; cv2.imwrite(f'pl/{n}_b.png',np.clip(u,0,255).astype(np.uint8))
