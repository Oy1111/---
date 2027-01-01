"""Figurer og ting klippet fri af groent: lineaert RGB (premultipliceret ikke) + alfa. saet(navn) -> HxWx4 float32, beskaaret."""
import cv2,numpy as np,os,functools,sys
AI=os.path.dirname(os.path.abspath(__file__))+'/figurer/'
PERS={'duo','blaest','klatrer1','klatrer2','kvinde','holdet','hytte','butik','stempel'}
BESK=dict(duo=(0,0,1,.915),blaest=(0,0,1,1))
@functools.lru_cache(None)
def saet(n):
    f=f'gem/s_{n}.npy'
    if os.path.exists(f) and '--ny' not in sys.argv:return np.load(f)
    I=cv2.imread(AI+n+'.webp').astype(np.float32)[...,::-1]/255;h,w=I.shape[:2]
    if n in BESK:a=BESK[n];I=I[int(a[1]*h):int(a[3]*h),int(a[0]*w):int(a[2]*w)]
    r,g,b=I[...,0],I[...,1],I[...,2];gr=g-np.maximum(r,b);sat=gr/np.maximum(g,.02)
    al=1-np.clip((sat-.22)/.30,0,1);al=np.where(g<.05,np.where(sat>.45,0,al),al)
    al=cv2.GaussianBlur(al.astype(np.float32),(0,0),.8);al=np.clip((al-.25)/.6,0,1)
    if n in PERS:
        from rembg import remove,new_session
        m=remove((I[...,::-1]*255).astype(np.uint8),session=new_session('isnet-general-use'),only_mask=True).astype(np.float32)/255;al=np.clip((m-.35)/.4,0,1)*(1-np.clip((sat-.80)/.12,0,1)*(g>.35))
    k=(al>.5).astype(np.uint8);c,l,st,_=cv2.connectedComponentsWithStats(k);
    if c>1:
        st_=st[1:,4];beh=np.isin(l,1+np.where(st_>st_.max()*.02)[0]);al=al*cv2.dilate(beh.astype(np.uint8),np.ones((5,5)))
    if n in ('butik','hytte'):
        ko,_=cv2.findContours((al>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);fy=np.zeros(al.shape,np.uint8);cv2.drawContours(fy,[max(ko,key=cv2.contourArea)],-1,255,-1);al=np.maximum(al,cv2.erode(fy,np.ones((3,3))).astype(np.float32)/255)
    g2=np.minimum(g,np.maximum(r,b)*1.02);C=np.stack([r,g2*(.84 if n in ('butik','hytte','stempel') else 1),b],-1)**2.2
    ys,xs=np.where(al>.3);y0,y1,x0,x1=max(0,ys.min()-2),ys.max()+3,max(0,xs.min()-2),xs.max()+3
    o=np.dstack([C,al])[y0:y1,x0:x1].astype(np.float32);np.save(f,o);return o
if __name__=='__main__':
    L=[f[:-5] for f in sorted(os.listdir(AI)) if f.endswith('.webp')];R=[]
    for n in L:
        s=saet(n);z=500/s.shape[0];q=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);R.append(np.clip(q[...,:3],0,1)**(1/2.2)*q[...,3:]+(1-q[...,3:])*np.array([.55,.25,.5]));print(n,s.shape)
    cv2.imwrite('smaa.jpg',(np.hstack(R)[...,::-1]*255).astype(np.uint8))
