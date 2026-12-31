"""Mercedes-AMG-kabinen om natten som plade i tre lag. Kilder: brugerens foto (amg.png), AI-udgaven af det samme foto om natten i 9:16 (amg_nat.png) og et udsnit, hvor AI'en har fjernet rattet (nat_uden_rat.png).
Skriver npl/kabine.png (RGBA med ruderne skåret ud), npl/rat.png (rattet alene, med den ægte stjerne fra fotoet), npl/lys.png og npl/ratlys.png (det, der selv lyser). Alle mål er i 768 x 1344"""
import cv2,numpy as np,os
S=os.path.dirname(os.path.abspath(__file__))+'/'; os.makedirs(S+'npl',exist_ok=True); f32=np.float32; W2,H2=1536,2688
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
L=lambda f:cv2.imread(S+'pl2/'+f)[...,::-1].astype(f32)/255
def pol(P,bl=1.5):
    m=np.zeros((H2,W2),np.uint8); cv2.fillPoly(m,[np.round(np.float32(P)*2*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),bl).astype(f32)/255
z=lambda L:[(20+x/4,590+y/4) for x,y in L]
RUDE=[(-2,431),(30,427),(60,427),(100,428),(150,430),(200,432),(250,433),(280,434),(300,432),(320,435),(335,437),(344,433),(346,440),(344,465),(347,482),(355,494),(371,499),(373,510),(378,516),(430,518),(432,523),(440,526),(455,526),(463,521),(515,520),(521,517),(525,482),(521,474),(504,471),(515,460),(540,450),(570,442),(590,447),(620,450),(660,458),(720,461),(750,462),(756,464),(758,475),(750,495),(735,520),(715,545),(690,580),(665,605),(640,620),(634,622),(600,622),(540,617),(500,616),(460,616),(420,616),(380,616),(340,617),(300,620),(260,622),(200,628),(150,632),(100,634),(58,637),(48,632),(35,615),(20,590),(8,560),(-2,535)]
SIDE=[(770,560),(750,575),(730,600),(715,622),(713,628),(730,632),(770,638)]
YDRE=z([(690,72),(760,80),(840,105),(920,140),(990,190),(1060,245),(1120,315),(1165,390),(1195,470),(1212,560),(1217,640),(1205,730),(1180,810),(1150,890),(1105,965),(1050,1030),(990,1085),(920,1130),(840,1155),(720,1172),(600,1190),(500,1195),(430,1175),(360,1130),(300,1070),(240,1000),(180,920),(125,830),(85,740),(65,650),(65,570),(85,480),(120,390),(165,310),(230,240),(310,175),(400,125),(500,95),(600,77)])
HUL=[z([(235,592),(206,560),(225,500),(255,450),(290,400),(320,330),(370,280),(430,235),(500,205),(580,182),(660,174),(740,180),(820,197),(880,227),(930,267),(965,312),(990,352),(1040,397),(1090,442),(1110,490),(1103,545),(1050,545),(890,550),(870,530),(830,500),(780,480),(710,472),(640,480),(580,505),(535,540),(495,573),(400,573),(290,588)]),
z([(245,800),(395,782),(398,870),(410,915),(455,925),(505,900),(520,850),(560,880),(588,900),(583,1000),(590,1062),(480,1062),(400,1038),(340,993),(290,928),(255,860)]),
z([(828,858),(868,825),(880,855),(920,872),(965,855),(985,815),(1000,768),(1098,748),(1093,800),(1073,870),(1038,933),(980,988),(910,1028),(803,1048),(815,950)])]
I=L('amg_nat.png'); ren=I.copy()
if os.path.exists(S+'pl2/nat_uden_rat.png'):
    q=L('nat_uden_rat.png'); q=cv2.resize(q,(960,760),interpolation=cv2.INTER_AREA); k=cv2.GaussianBlur(cv2.dilate(pol(YDRE),np.ones((21,21),np.uint8)),(0,0),6)[1080:1840,:960,None]; ren[1080:1840,:960]=ren[1080:1840,:960]*(1-k)+q*k
yy,xx=np.mgrid[0:H2,0:W2].astype(f32)/2
def nat(I): g=np.minimum(I[...,1],np.maximum(I[...,0],I[...,2])*.98); I=np.dstack([I[...,0],g,I[...,2]]); l=(I@f32([.3,.59,.11]))[...,None]; return np.clip(l+(I-l)*1.10,0,1)
N=nat(ren)
# hullet over rammen (bilen er åben) bliver til et mørkt loft i samme stof som i den første AI-kabine
kant=np.interp(xx[0],[0,100,200,300,400,500,600,700,768],[301,303,308,313,320,329,340,353,360])[None]; hi=1-ss(-2.5,3,yy-kant); loft=nat(cv2.resize(L('kabine_ai.png')[0:900],(W2,760))); loft=cv2.GaussianBlur(loft,(0,0),2.); LL=np.zeros_like(N); LL[:760]=loft[:760]; N=N*(1-hi[...,None])+LL*hi[...,None]
N*=(1-.80*ss(1120,1340,yy))[...,None]; a=1-np.maximum(pol(RUDE),pol(SIDE))
# det, der selv lyser
foto=L('amg.png')          # brugerens foto i dobbelt mål (2028)
def flyt(x0,y0,x1,y1,X,Y,s,sy=None,rot=0.):
    """et udsnit af fotoet lagt ind, så midten af det er i (X, Y) i pladen"""
    cx,cy=(x0+x1)/2*2,(y0+y1)/2*2; k=s*768/1014; M=cv2.getRotationMatrix2D((cx,cy),rot,k); M[0,2]+=X*2-cx; M[1,2]+=Y*2-cy; m=np.zeros(foto.shape[:2],f32); m[y0*2:y1*2,x0*2:x1*2]=1; return cv2.warpAffine(foto,M,(W2,H2),flags=cv2.INTER_AREA),cv2.warpAffine(cv2.GaussianBlur(m,(0,0),2),M,(W2,H2))[...,None]
sk=pol([(356,666),(468,662),(490,796),(366,804)],1.5)[...,None]; b,bm=flyt(506,488,584,510,418,722,1.22); lb=(b@f32([.3,.59,.11]))[...,None]; N=N*(1-sk)+sk*np.array([.012,.010,.018],f32)
kl=pol([(100,640),(180,632),(262,640),(272,680),(268,706),(200,712),(120,708),(100,690)],3)[...,None]; mx=N.max(2,keepdims=True)
dy=sum(np.exp(-(np.hypot(xx-x,yy-y)/r)**4) for x,y,r in ((326,677,24),(492,669,20),(691,669,22),(28,703,26)))[...,None]
E_=np.clip(N-.10,0,1)*kl*1.5*ss(.12,.4,mx)+np.clip(N-.16,0,1)*dy*1.1+ss(.30,.75,lb)*bm*sk*np.array([.95,.93,.98],f32)
u=lambda I:(np.clip(I,0,1)*255+.5).astype(np.uint8); w=lambda f,I:cv2.imwrite(S+'npl/'+f,I[...,[2,1,0,3]] if I.shape[2]==4 else I[...,::-1])
w('kabine.png',u(np.dstack([N*a[...,None],a]))); w('lys.png',u(E_*a[...,None]))
rm=pol(YDRE,1.2)
for h in HUL: rm=rm*(1-pol(h,1.2))
R=nat(I); hub=np.exp(-(np.hypot(xx-186.5,yy-759.5)/30.5)**10)[...,None]; R=R*(1-hub)+cv2.GaussianBlur(R,(0,0),16)*hub*.85          # AI'ens stjerne ud, og den ægte fra fotoet ind
b,bm=flyt(248,485,316,553,186.5,759.5,1.235); lb=(b@f32([.3,.59,.11]))[...,None]; st=ss(.40,.70,lb)*bm*(np.hypot(xx-186.5,yy-759.5)<30)[...,None]; R=R*(1-st)+np.clip(b*1.02,0,1)*st*.94
w('rat.png',u(np.dstack([R*rm[...,None],rm]))); kn=sum(np.exp(-(np.hypot(xx-x,yy-y)/r)**4) for x,y,r in ((134,805,11),(251,794,11)))[...,None]; w('ratlys.png',u(np.clip(R-.18,0,1)*kn*1.4+st*b*.10)); print('ok')
