import cv2,numpy as np
def st(m,n=1):
    k,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); o=np.argsort(-s[1:,4])[:n]+1; return np.isin(l,o)
# sommerfugl
I=cv2.imread('fo/monark.jpg'); h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
b=np.zeros(H.shape,bool); b[318:648,18:742]=1
o=((H<21)&(S>110)&(V>90))&b; m=(o|(V<88)|((S<90)&(V>120)))&b
pol=np.zeros(H.shape,np.uint8); cv2.fillPoly(pol,[np.array([(18,350),(60,345),(200,360),(300,400),(330,380),(255,325),(275,318),(355,378),(380,378),(440,318),(470,330),(405,385),(430,410),(560,360),(680,345),(742,360),(742,430),(690,540),(600,600),(520,620),(420,575),(380,560),(350,640),(320,640),(230,630),(130,560),(60,490),(18,410)])],1)
m=m&(pol>0); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); m=st(m); ff=(~m).astype(np.uint8); k,l,s,c=cv2.connectedComponentsWithStats(ff,connectivity=4); m=l!=np.argmax(s[1:,4])+1
o=o&m; o=cv2.morphologyEx(o.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))
cv2.imwrite('mk/sf_a.png',cv2.GaussianBlur(m.astype(np.uint8)*255,(0,0),1)); cv2.imwrite('mk/sf_h.png',cv2.GaussianBlur(o*255,(0,0),1))
bg=cv2.inpaint(I,cv2.dilate(m.astype(np.uint8),np.ones((13,13))),7,cv2.INPAINT_TELEA); cv2.imwrite('fo/monark_bag.jpg',bg)
# revne
I=cv2.imread('fo/revne.jpg',0); q=cv2.GaussianBlur(I,(0,0),1.6); bh=cv2.morphologyEx(q,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
hh,ww=I.shape; cost=255-np.clip(bh.astype(float)*4,0,255); lo,hi=590,800; C=cost[:,lo:hi].copy(); B=np.zeros(C.shape,int)
for y in range(1,hh):
    P=np.stack([np.pad(C[y-1],(3,3),constant_values=1e9)[3+d:3+d+hi-lo]+abs(d)*6 for d in (-3,-2,-1,0,1,2,3)]); j=P.argmin(0); C[y]+=P[j,np.arange(hi-lo)]; B[y]=j-3
x=int(C[-1].argmin()); pa=[x+lo]
for y in range(hh-1,0,-1): x=int(np.clip(x+B[y][x],0,hi-lo-1)); pa.append(x+lo)
pa=np.array(pa[::-1]); np.save('mk/revne.npy',pa); print('revne',pa[::80])
# spire: de groenne blade
I=cv2.imread('fo/spire.jpg'); h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]; b=np.zeros(H.shape,bool); b[60:250,290:610]=1; m=(H>22)&(H<48)&(S>70)&(V>95)&b; m=st(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7))),2)
cv2.imwrite('mk/spire_h.png',cv2.GaussianBlur(m.astype(np.uint8)*255,(0,0),1.2))
# tand
I=cv2.imread('fo/smil2.jpg'); 
# kram: baggrunden er en ensfarvet vaeg
v=cv2.VideoCapture('kl/kram2.mp4'); F=v.get(5); n=0
for i,t in enumerate(np.arange(1.2,3.4,.1)):
    v.set(1,int(t*F)); ok,I=v.read(); 
    if not ok: break
    J=cv2.resize(I,(540,960),interpolation=cv2.INTER_AREA); L=cv2.cvtColor(J,cv2.COLOR_BGR2LAB).astype(float); y,x=np.mgrid[0:960,0:540]; W=np.stack([np.ones_like(x),x,y,x*y/500,x*x/500,y*y/500],-1).astype(float); s=np.zeros((960,540),bool); s[:200]=1; s[:,515:]=1; s[200:330,300:]=1; s=s&(L[...,0]>120)
    co=np.linalg.lstsq(W[s],L[s],rcond=None)[0]; d=np.abs(L-W@co); e=d[...,0]*.35+(d[...,1]+d[...,2])*1.6; gc=np.where(e>26,1,np.where(e>9,3,2)).astype(np.uint8); gc[:90]=0
    cv2.grabCut(J,gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); m=((gc==1)|(gc==3)); m=st(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))),2); cv2.imwrite(f'mk/kram_{i:02d}.png',m.astype(np.uint8)*255); n=i+1
print('kram',n)
v=cv2.VideoCapture('kl/sommerfugl1.mp4'); o=[]
for t in (0.2,1,2,3,4,6): v.set(1,int(t*v.get(5))); ok,I=v.read(); o.append(cv2.resize(I,(480,int(480*I.shape[0]/I.shape[1]))) if ok else o[-1])
hmin=min(a.shape[0] for a in o); R1=np.hstack([a[:hmin] for a in o])
c=lambda a,s=(480,480): cv2.resize(a if a.ndim==3 else cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),s)
rv=cv2.cvtColor(cv2.imread('fo/revne.jpg',0),cv2.COLOR_GRAY2BGR); [cv2.circle(rv,(int(x),y),2,(0,0,255),-1) for y,x in enumerate(pa)]
sm=cv2.imread('fo/smil2.jpg')[420:1080,200:1540]
R2=np.hstack([c(cv2.imread('mk/sf_a.png')[300:660,:760]),c(cv2.imread('mk/sf_h.png')[300:660,:760]),c(bg[200:760,:760]),c(rv),c(cv2.imread('mk/spire_h.png')),c(sm)])
R3=np.hstack([c(cv2.imread(f'mk/kram_{i:02d}.png'),(270,480)) for i in range(0,min(n,20),2)]); w=R2.shape[1]
f=lambda a: np.hstack([a[:,:w],np.zeros((a.shape[0],max(0,w-a.shape[1]),3),np.uint8)])
cv2.imwrite('mk.jpg',np.vstack([f(R1),f(R2),f(R3)]),[1,85])
