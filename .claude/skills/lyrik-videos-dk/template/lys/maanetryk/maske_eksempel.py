"""EKSEMPEL: sådan blev de sidste masker rettet med polygoner (brøker af billedet). Kør først flod() i maske.py, se resultatet med net over, og skær så resten til her"""
from maske import *
exec(open('m6.py').read().split("I=stor('blomme')")[0].split("R=[]",1)[1].join(["R=[]",""])) if 0 else None
R=[]
def ud(n,I,F): cv2.imwrite(f'm/{n}.png',F); R.append((n,I,F))
P=lambda q,w,h:np.int32([[x*w,y*h] for x,y in q])
def ren(F,mi,hul=40):
    k,C,st,_=cv2.connectedComponentsWithStats(F)
    for i in range(1,k):
        if st[i,4]<mi: F[C==i]=0
    k,C,st,_=cv2.connectedComponentsWithStats(255-F)
    for i in range(1,k):
        if st[i,4]<hul: F[C==i]=255
    return F
def sub(n,ud_=(),ind=(),navn=None,mindst=300):
    I=cv2.imread(f'raa/{n}.jpg'); F=cv2.imread(f'm/{n}.png',0); z=F.shape[0]/I.shape[0]; I=cv2.resize(I,(F.shape[1],F.shape[0]),interpolation=cv2.INTER_AREA); h,w=F.shape
    for q in ud_: cv2.fillPoly(F,[P(q,w,h)],0)
    for q in ind: cv2.fillPoly(F,[P(q,w,h)],255)
    ud(navn or n,I,ren(F,mindst))
# goyu: himlen går helt ned til tagene
I,z=hent('goyu2'); h,w=I.shape[:2]; L=cv2.cvtColor(cv2.bilateralFilter(I,7,25,5),cv2.COLOR_BGR2LAB).astype(int); F=cv2.imread('m/goyu2.png',0); Z=np.zeros((h,w),np.uint8); cv2.fillPoly(Z,[P([(.10,.15),(.66,.15),(.66,.27),(.62,.30),(.585,.37),(.575,.52),(.545,.515),(.52,.485),(.47,.475),(.43,.455),(.39,.44),(.35,.455),(.29,.47),(.28,.42),(.22,.27),(.12,.235)],w,h)],255); himl=(Z>0)&~((L[...,0]<104)&(L[...,2]>119))&~(L[...,0]<62); F[himl]=0; F=cv2.morphologyEx(F,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); ud('goyu2',I,ren(F,500,120))
v=lambda q:[(.18+.082*(x-612)/73.6,.16+.79*y/900) for x,y in q]
sub('vaagn',[v([(738,200),(775,222),(768,262),(775,288),(800,287),(826,268),(818,296),(790,319),(745,334),(737,336)])])
sub('hannya',[[(0,0),(.45,0),(.33,.055),(.24,.10),(.165,.16),(.10,.28),(.06,.38),(0,.5)],[(.15,0),(.45,0),(.40,.07),(.2,.19),(.14,.19)]])
sub('hotei',[[(.7,.26),(1,.26),(1,.33),(.7,.33)],[(.945,0),(1,0),(1,1),(.945,1)],[(0,.9),(.05,.9),(.05,1),(0,1)]])
sub('ugle',[[(.70,.36),(.62,.50),(.57,.545),(.66,.60),(.80,.60),(.95,.5),(.95,.3)],[(.5,.565),(.60,.615),(.58,.66),(.45,.66),(.3,.6),(.36,.53)]],[[(.44,.285),(.5,.265),(.62,.285),(.675,.315),(.685,.35),(.665,.385),(.645,.42),(.60,.47),(.5,.45),(.45,.40)]])
sub('gotobei2',[[(.66,.20),(1,.20),(1,.33),(.90,.31),(.78,.27),(.66,.245)],[(.94,0),(1,0),(1,1),(.94,1)],[(0,0),(.03,0),(.03,1),(0,1)]])
sub('sekka',[[(0,0),(1,0),(1,.018),(0,.018)],[(0,0),(.006,0),(.006,1),(0,1)]])
# tre ansigter hver for sig
a=cv2.imread('m/ansigt.png',0); hele=np.ones_like(a)
for navn,q in (('ansigtA',[(.02,.30),(.10,.27),(.30,.26),(.40,.29),(.42,.38),(.38,.44),(.45,.47),(.46,.56),(.40,.60),(.02,.60)]),('ansigtB',[(.42,.02),(.62,.0),(.88,.0),(.865,.10),(.855,.25),(.87,.30),(.9,.37),(.80,.40),(.65,.33),(.52,.335),(.44,.31),(.43,.26),(.5,.22),(.49,.1)]),('ansigtC',[(.58,.64),(.68,.60),(.86,.60),(.92,.66),(.90,.76),(.96,.83),(.97,.93),(.60,.94),(.60,.84),(.56,.76)])):
    m=np.zeros_like(a); cv2.fillPoly(m,[P(q,a.shape[1],a.shape[0])],255); I,_=hent('ansigt'); I=cv2.resize(I,(a.shape[1],a.shape[0])); ud(navn,I,ren(np.minimum(a,m),300,300))
# gæssene alene, kragen alene, græsset alene
I=cv2.resize(cv2.imread('raa/gaes.jpg'),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); h,w=I.shape[:2]; L=cv2.cvtColor(cv2.bilateralFilter(I,7,25,5),cv2.COLOR_BGR2LAB).astype(int); Z=np.zeros((h,w),np.uint8); cv2.fillPoly(Z,[P([(.42,.60),(.52,.54),(.66,.51),(.60,.47),(.60,.43),(.64,.40),(.58,.30),(.72,.28),(.78,.17),(.93,.20),(.95,.27),(.80,.36),(.66,.50),(.76,.48),(.78,.56),(.70,.60),(.62,.68),(.56,.77),(.45,.80),(.45,.75),(.55,.70)],w,h)],255); F=((L[...,2]<118)|(L[...,0]<120)).astype(np.uint8)*255; F[Z==0]=0; F=cv2.morphologyEx(F,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); ud('gaes',I,ren(F,2500,900))
I,z=hent('krage',1800); h,w=I.shape[:2]; L=cv2.cvtColor(cv2.bilateralFilter(I,7,25,5),cv2.COLOR_BGR2LAB).astype(int); F=(L[...,0]<108).astype(np.uint8)*255; Z=np.zeros((h,w),np.uint8); cv2.fillPoly(Z,[P([(.40,.35),(.50,.12),(.54,.06),(.62,.04),(.68,.25),(.72,.42),(.78,.30),(.9,.18),(1,.24),(1,.45),(.80,.52),(.80,.62),(.86,.66),(.84,.90),(.5,.90),(.40,.75)],w,h)],255); F[Z==0]=0; F=cv2.morphologyEx(F,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); ud('krage',I,ren(F,260,500))
I=cv2.resize(cv2.imread('raa/graes.jpg'),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); h,w=I.shape[:2]; L=cv2.cvtColor(cv2.bilateralFilter(I,5,12,4),cv2.COLOR_BGR2LAB)[...,0].astype(np.float32); q=L-cv2.GaussianBlur(L,(0,0),22); F=((q>6)|(q<-14)).astype(np.uint8)*255; F[:int(.02*h)]=0; F[int(.975*h):]=0; F[:,:int(.015*w)]=0; F[:,int(.985*w):]=0; ud('graes',I,ren(F,140,20))
vis(R,'mark7.jpg',7,420)
