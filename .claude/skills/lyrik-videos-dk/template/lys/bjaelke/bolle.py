# de seks boller klippet i papir: fire brune lag, glansen og birkes
from forb import *
I=cv2.imread('../ai/boller.png'); z=2; I=cv2.resize(I,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); q=rapper.fri(I); A=(q[...,3]>127).astype(np.uint8); hsv=cv2.cvtColor(I,cv2.COLOR_BGR2HSV)
n,L,St,Ce=cv2.connectedComponentsWithStats(A); U=[i for i in range(1,n) if St[i,4]>40000]; print(len(U),[St[i].tolist() for i in U])
F=[(150,92,48),(178,112,58),(202,138,76),(222,168,104),(236,194,134)]
for j,i in enumerate(U[:6]):
    x,y,w,h=St[i,:4]; m=(L==i); g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY); gs=cv2.medianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)),61).astype(np.float32); K=lambda k,e=2.2,mi=300: konturer(k.astype(np.uint8)*255,e,mi); r=w/2; cx,cy=x+w/2,y+h/2
    U_=[(K(cv2.medianBlur(m.astype(np.uint8)*255,31)>0,3.,900),F[0],0)]; v=gs[m]; P_=list(np.percentile(v,(18,46,74,94)))
    for a,(tr,f) in enumerate(zip(P_,F[1:])): U_.append((K(cv2.medianBlur((m&(gs>tr)).astype(np.uint8)*255,51)>0,4.5,2600),f,1+a))
    R=np.random.default_rng(j+3); fr=[]; G=[]
    for _ in range(400):
        a=R.uniform(0,6.3); d=r*.66*R.uniform(0,1)**.5; px,py=cx-r*.03+d*np.cos(a),cy-r*.14+d*np.sin(a)*.86
        if len(G)>=(26,14,26,20,14,26)[j] or any(np.hypot(px-u,py-v)<r*.19 for u,v in G): continue
        G.append((px,py)); b=R.uniform(0,3.1); e=r*.032; fr.append([[float(px+e*1.5*np.cos(q)*np.cos(b)-e*.8*np.sin(q)*np.sin(b)),float(py+e*1.5*np.cos(q)*np.sin(b)+e*.8*np.sin(q)*np.cos(b))] for q in np.arange(7)*6.283/7])
    U_.append((fr,(44,44,50),5.2)); json.dump(dict(lag=[(a,f,float(c)) for a,f,c in U_],s=1/r,dx=-float(cx),dy=-float(cy)),open(f'port/bolle{j}.json','w')); print(j,[len(u[0]) for u in U_])
