"""Det, der skal rettes i de klippede ting: kortere lynlaastap, ægte North Face paa de to, bid af isen, PRADA over butikken"""
import numpy as np,cv2,smaa
L=lambda n:smaa.saet(n).copy();G='gem/s_'
def ned(D,n,x,y,b,f=(1,1,1),a=1.):
    s=np.load(G+n+'.npy');z=b/s.shape[1];q=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);h,w=q.shape[:2];x=int(x-w/2);y=int(y-h/2);k=q[...,3:]*a;D[y:y+h,x:x+w,:3]=D[y:y+h,x:x+w,:3]*(1-k)+np.float32(f)*k
s=L('slaede');s=np.concatenate([s[:440],s[650:]]);np.save(G+'lift.npy',s);print('lift',s.shape)
ben=lambda q,a:q.__setitem__((...,slice(0,3)),q[...,:3]*(1+a*np.clip((np.linspace(0,1,q.shape[0])-.50)/.12,0,1))[:,None,None]+.010*np.clip((np.linspace(0,1,q.shape[0])-.50)/.12,0,1)[:,None,None].astype(np.float32))                # sorte bukser foran sort stof skal loeftes
d=L('duo');d[...,:3]*=1.9;ben(d,2.2);ned(d,'tnf',232,232,46,(.75,.75,.75));ned(d,'tnf',432,236,44,(.75,.75,.75));np.save(G+'duo2.npy',d)
b=L('blaest');b[...,:3]*=1.9;ben(b,1.0);np.save(G+'blaest2.npy',b)
for n in ('klatrer2','kvinde'):q=L(n);q[...,:3]*=1.8;np.save(G+n+'2.npy',q)
i=L('ispind');h,w=i.shape[:2]
import skia,tinglav as T
S,c=T.flade(w,h);c.save();c.translate(w*.5,h*.33);c.rotate(-90);T.tx(c,'SUCCES',0,26,74,'anton','#1f6fb0','m',ls=6,a=.8);c.restore();a=np.array(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[...,3].astype(np.float32)/255;dy=a-np.roll(a,2,0);i[...,:3]=i[...,:3]*(1-.72*a[...,None])+np.float32((.02,.10,.28))*.72*a[...,None]+np.clip(-dy,0,1)[...,None]*.25
np.save(G+'is1.npy',i);j=i.copy();y,x=np.mgrid[0:h,0:w].astype(np.float32);bid=np.zeros((h,w),np.float32)
for cx,cy,r in ((w*1.02,h*.00,62),(w*.80,h*.045,44),(w*1.03,h*.125,50),(w*.62,h*-.01,36)):bid=np.maximum(bid,np.clip(r-np.hypot(x-cx,y-cy),0,1))
ka=np.zeros_like(bid)
for cx,cy,r in ((w*1.02,h*.00,76),(w*.80,h*.045,58),(w*1.03,h*.125,63),(w*.62,h*-.01,49)):ka=np.maximum(ka,np.clip((r-np.hypot(x-cx,y-cy))/3,0,1))
n=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(h,w)).astype(np.float32),(0,0),2.);n/=n.std();k=(ka*(1-bid))[...,None];j[...,:3]=j[...,:3]*(1-k)+np.float32((.78,.90,1.))*(.9+.12*n[...,None])*k;j[...,3]*=1-bid;np.save(G+'is2.npy',j)
q=L('butik');h,w=q.shape[:2];ned(q,'prada',w*.5,h*.205,w*.56,(1.,.86,.62));np.save(G+'butik2.npy',q)
# stemplet: egen sort fod under haandtaget
s=L('stempel');print('stempel',s.shape,'butik',q.shape)
R=[]
for n in ('lift','duo2','is1','is2','butik2','hytte','stempel'):
    s=np.load(G+n+'.npy');z=600/s.shape[0];o=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);R.append(np.clip(o[...,:3],0,1)**(1/2.2)*o[...,3:]+(1-o[...,3:])*np.array([.35,.3,.4]))
cv2.imwrite('efter.jpg',(np.hstack(R)[...,::-1]*255).astype(np.uint8))
