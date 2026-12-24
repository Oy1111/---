"""tegner oversigt.jpg: LYS_ROD=mappe python3 oversigt.py ud.jpg   (kræver teksturerne fra hajde/opsaet.sh)"""
from tingene import *
def rude(navn,L):
    I=fremkald(L,0.,vig=.35,korn=.03,gloed=.05);I=cv2.resize(I,(270,480),interpolation=cv2.INTER_AREA);J=np.full((512,270,3),.06,f32);J[:480]=I;J=(J[...,::-1]*255).astype(np.uint8).copy();q=np.zeros((32,270,3),np.uint8)+16
    S_=skia.Surface(270,32);c=S_.getCanvas();c.clear(0xFF101010);f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/anton.ttf'),17);b=f.measureText(navn);c.drawString(navn,135-b/2,22,f,skia.Paint(AntiAlias=True,Color=0xFFEFE8D8));J[480:]=S_.toarray()[...,:3];return J
def vaeg_(n='white_stucco',g=1.6,**k): S,A=vaeg(n,g,**k);return S.copy(),A.copy()
R=[]
def h(navn,L,ls=MORGEN,V=None): S,A=vaeg_();V=vindue_() if V is None else V;R.append(rude(navn,lyset(S,A,V*skygge(L),ls)))
def ting(navn,F,a,ls=DAG,y=960,hoejde=12.,S=None,sk=1.):
    S,A=vaeg_();V=vindue_()*palme(0.,((-70,300,980,20,46,1),(1140,1760,900,-150,-30,4)),16)
    if sk!=1: F,a=cv2.resize(F,None,fx=sk,fy=sk,interpolation=cv2.INTER_AREA),cv2.resize(a,None,fx=sk,fy=sk,interpolation=cv2.INTER_AREA)
    paa_mur(S,A,V,F,a,540,y,hoejde);R.append(rude(navn,lyset(S,A,V,ls)))
G=dict(ord=[('x',0)])
for navn,s in (('AABEN',AABEN),('SLAP',SLAP),('FLAD',FLAD),('NAEVE',NAEVE),('PEG',PEG),('TOMMEL',TOMMEL),('RINGF',RINGF),('LILLE',LILLE),('KNIB',KNIB),('BLYANT',BLYANT),('tale(1)',tale(1)),('ben(30)',ben(30))):
    z=han(s,540,1560,820,0,90 if navn.startswith('tale') else 0,0) if not navn.startswith('ben') else han(s,540,560,820,0,90,180);h('han('+navn+', …)',[z])
h('fugl(.3, …)',fugl(.3,540,1200,620));h('hund(1, …)',hund(1.,620,1350,860))
S,A=vaeg_();q,T=hoved('hun','ponytail01',470,1180,560,90,ned=3.6);R.append(rude("hoved('hun', 'ponytail01')",lyset(S,A,vindue_()*flade_skygge(q,T,3.2),SOLNED)))
S,A=vaeg_();q,T=hoved('ham','short02',610,1180,560,-90,ned=3.6);R.append(rude("hoved('ham', 'short02')",lyset(S,A,vindue_()*flade_skygge(q,T,3.2),GYLDEN)))
def lys_(navn,V,ls=DAG): S,A=vaeg_();R.append(rude(navn,lyset(S,A,V,ls)))
lys_('vindue_()',vindue_(),MORGEN);lys_('palme(t, blade)',palme(0.,((-70,300,980,20,46,1),(1140,1760,900,-150,-30,4),(-90,1520,760,-28,30,7)),16));lys_('persienne(t)',np.clip(persienne(0.,.95),0,1),VARM);lys_('loevlys(t)',np.clip(loevlys(2.)*.9,0,1));lys_('vandlys(t)',np.clip(.05+.62*vandlys(3.,1.5),0,1.4));lys_('disko(t)',disko(1.),((1.5,1.0,.9),(.40,.30,.36)));lys_('tremmer(.7)',tremmer(.7));lys_('kirkerude()',kirkerude(),((1.72,1.56,1.38),(.30,.285,.33)))
ting('kontakt(1)',*kontakt(1),sk=1.6);ting('termo(.7)',*termo(.7),sk=1.);ting('aarside(2020)',*aarside(2020));ting('plaster()',*plaster(),sk=1.1,hoejde=5.);ting('krone_(620)',*krone_(620),hoejde=30.);ting('foelgknap(0, True)',*foelgknap(0.,True),sk=1.7,hoejde=20.);ting('seddel_(1)',*seddel_(1.),hoejde=8.);ting('blyant_()',*blyant_(),hoejde=18.)
for i,(F,a) in enumerate((guldring(420,140,120,True),)): ting('guldring(…)',F,a)
F,a=ur_(-1);ting('ur_(-1)',F,a,sk=1.6);F,a=hylde();ting('hylde()',F,a);S,A=mursten();R.append(rude('mursten()',lyset(S,A,vindue_(),DAG)))
n=12;R+=[np.full_like(R[0],16)]*(-len(R)%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,86]);print(len(R))
