"""bg = den flade bund, som hænger sammen med frøene. Resten er figuren"""
import cv2,numpy as np,sys
def hent(n,maxh=1600,fil=None):
    I=cv2.imread(fil or f'raa/{n}.jpg'); z=min(1,maxh/I.shape[0]); return cv2.resize(I,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),z
def flod(n,froe,tol=14,luk=3,mur=(),ud=(),ind=(),maxh=1600,mindst=400,fil=None,lab=(1,1.4,1.4)):
    """froe = [(x,y) som brøk], mur = streger [(x,y),...], ud = polygoner der altid er bund, ind = polygoner der altid er figur"""
    I,z=hent(n,maxh,fil); h,w=I.shape[:2]; G=cv2.bilateralFilter(I,7,22,5); L=cv2.cvtColor(G,cv2.COLOR_BGR2LAB).astype(np.float32)
    P=lambda q:np.int32([[x*w,y*h] for x,y in q]); B=np.zeros((h,w),np.uint8); W=np.zeros((h,w),np.uint8)
    for m in mur: cv2.polylines(W,[P(m)],False,255,2)
    for x,y in froe:
        cx,cy=int(x*w),int(y*h); ref=np.median(L[max(0,cy-4):cy+5,max(0,cx-4):cx+5].reshape(-1,3),0); d=np.sqrt((((L-ref)*lab)**2).sum(2)); ok=((d<tol)&(W==0)).astype(np.uint8)
        k,C=cv2.connectedComponents(ok,connectivity=4); c=C[max(0,cy-3):cy+4,max(0,cx-3):cx+4]; c=c[c>0]
        if len(c): B|=(C==np.bincount(c).argmax()).astype(np.uint8)*255
        else: print('froe uden bund',n,x,y)
    for q in ud: cv2.fillPoly(B,[P(q)],255)
    F=255-B
    for q in ind: cv2.fillPoly(F,[P(q)],255)
    if luk: F=cv2.morphologyEx(F,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(luk,luk)))
    k,C,st,_=cv2.connectedComponentsWithStats(F); 
    for i in range(1,k):
        if st[i,4]<mindst: F[C==i]=0
    k,C,st,_=cv2.connectedComponentsWithStats(255-F)
    for i in range(1,k):
        if st[i,4]<60: F[C==i]=255
    return I,F
def vis(L,ud,kol=5,hh=760):
    T=[]
    for n,I,F in L:
        O=I.copy(); O[F<128]=(O[F<128]*.25+np.array([200,60,200])*.75).astype(np.uint8); z=hh/O.shape[0]; q=cv2.resize(O,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); cv2.putText(q,n,(6,26),0,.8,(0,0,255),2); T.append(q)
    R=[]
    for i in range(0,len(T),kol): R.append(np.hstack(T[i:i+kol]))
    w=max(r.shape[1] for r in R); cv2.imwrite(ud,np.vstack([np.hstack([r,np.zeros((r.shape[0],w-r.shape[1],3),np.uint8)]) for r in R]))
