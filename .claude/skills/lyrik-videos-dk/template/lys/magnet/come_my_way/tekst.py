"""TEKSTEN: ren Anton i creme oeverst. Naar et ord lander, skubber det spaanerne vaek, saa bordet staar sort bag bogstaverne."""
from sc_e import *
import film as F_
from lys import _ordlag
GAB=24;Y0=150.
@functools.lru_cache(4096)
def _top(o,st): r=skia.Rect();skia.Font(tf('anton'),st).measureText(o,skia.TextEncoding.kUTF8,r);return -r.top()
FLYT={('free',5):-.03,('sthlm',0):.03,('auto',6):-.04,('oeje',7):-.03,('push',2):-.02,('hold',3):-.03,('k4',5):-.02,('k6',9):-.02}
def OT(k,i): return O(k,i)+FLYT.get((k,i),0.)
LINJER=[];BLOK=[]
def blok(k,rk,til,falm=.10,y=Y0,mx=930,rens={}):
    """rk = [(ordnumre eller [(ord, tid)], stoerrelse[, 's'])]. 's' = noegleordet slaar i"""
    U=[]
    for r in rk:
        o=[(rens.get(i,LI[k]['ord'][i][0].upper()),OT(k,i)) for i in r[0]] if isinstance(r[0],tuple) else r[0];q=Linje(o,0,r[1],til,max=mx,ind='slag' if len(r)>2 else 'ton');y+=(GAB if U else 0)+max(_top(w,q.st) for w,_ in o);q.y=y;q.falm=falm;q.k=k;U.append(q)
    t0=min(q.ord[0][1] for q in U)
    for q in U: q.fra=max(q.ord[0][1]-.25,t0-.06)
    LINJER.extend(U);BLOK.append((k,U,til,falm))
blok('dag',[((0,1),135),((2,),262,'s')],.95,.09);blok('dag',[((3,4),135),((5,),322,'s')],1.80,.08)
blok('boom',[((0,1),130),((2,3),250,'s'),((4,5),170)],3.56,.09)
blok('doe',[((0,1,2,3),140),((4,5,6),190,'s'),((7,8),160)],5.32,.09)
blok('free',[((0,),170),((1,),290,'s')],6.02);blok('free',[((2,3),170),((4,5),260,'s')],7.00,.07)
blok('sthlm',[((0,1,2),150),((3,),300,'s')],7.83,.08);blok('sthlm',[((4,5,6),170),((7,8),250,'s')],8.87,.09)
blok('henny',[((0,1,2),200)],9.51,.08);blok('henny',[((3,4),130),((5,),300,'s'),((6,7),130)],10.67,.09)
blok('empati',[((0,),230,'s'),((1,2),150),((3,4),190)],12.39,.09)
blok('koer',[((0,1,2),150),((3,4,5),170),((6,7),230,'s')],14.09,.08)
blok('dobbelt',[((0,1),150),((2,),230,'s'),([('FORDOBLING',TD[2]+.02)],230,'s')],15.05,.09)
blok('skole',[((0,),150),((1,),230,'s')],15.75,.08);blok('skole',[((2,3,4),160),((5,6),130),((7,),290,'s')],16.91,.09)
blok('auto',[((0,),230,'s')],17.72,.08);blok('auto',[((1,2,3),170),((4,5,6),210)],18.68,.06)
blok('oeje',[((0,1,2),170),((3,4),170),((5,6,7),200)],20.44,.05)
blok('63',[((0,),200),((1,),200),((2,3,4),170)],22.17,.08)
blok('push',[((0,1),170),((2,),400,'s')],22.88,.06)
blok('vaek',[((0,1),140),((2,),330,'s'),((3,),170)],23.67,.08)
blok('hmar',[((0,1,2),180),((3,4),290,'s')],24.82,.08)
blok('rum',[((0,1,2),250,'s')],25.70,.08);blok('rum',[((3,4),160),((5,),360,'s')],26.42,.05)
blok('stars',[((0,1,2,3),150),((4,),390,'s')],27.88,.09)
blok('hold',[((0,1),170),((2,3),240,'s')],29.71,.07)
blok('sexy',[((0,1),150),((2,3),160),((4,5),270,'s')],31.60,.08)
blok('drip',[((0,1,2),130),((3,4),190,'s'),((5,6),150)],33.13,.08)
blok('best',[((0,),180),((1,),180),((2,3),180,'s')],34.52,.08,rens={3:'BESTIES'})
blok('k1',[((0,1),170),((2,),380,'s')],35.37,.07);blok('k1',[((3,),330,'s'),((4,5,6,7),130)],36.72,.08)
blok('k2',[((0,1,2),150),((3,4,5),215,'s'),((6,7,8,9),130)],38.91,.08)
blok('k3',[((0,),330,'s'),((1,2,3,4),130)],40.24,.07)
blok('k4',[((0,1,2),150),((3,),300,'s'),((4,5),150)],41.36,.06)
blok('k5',[((0,),215),((1,2),290,'s')],42.44,.07);blok('k5',[((3,),330,'s'),((4,5,6,7),130)],43.77,.07)
blok('k6',[((0,1,2),150),((3,4,5),215,'s'),((6,7,8,9),130)],45.79,.04)
blok('k7',[((0,),250,'s'),((1,2),170),((3,4),170)],47.23,.07)
blok('o1',[([('D1MA',47.92),('·',48.02),('VC BARRE',48.10)],74)],49.42,.14,y=70.)
blok('o2',[((0,1,2),150),((3,4,5),215,'s'),((6,7,8),150),([('(AY,',51.80),('MARTIN!',51.92),("WHAT'S",52.22),('UP?)',52.36)],74)],52.74,.09)
blok('o3',[((0,),250,'s'),((1,2,3,4),130)],54.58,.14)
# ------------------------------------------------------------------ ordene skubber spaanerne
PAD=78;S0_=24.
@functools.lru_cache(600)
def _ofelt(o,st,i):
    a,_,_,bund_=_ordlag(o,st,i,.55,'anton',0.);A=cv2.copyMakeBorder(a,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT,value=0);h,w=A.shape;m=cv2.resize(A,(w//3,h//3),interpolation=cv2.INTER_AREA);m=cv2.morphologyEx((m>.4).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)));s=(cv2.distanceTransform(1-m,cv2.DIST_L2,5)-cv2.distanceTransform(m,cv2.DIST_L2,5))*3;g=cv2.GaussianBlur(s,(0,0),2.2);gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3);l=np.hypot(gx,gy)+1e-6;return s.astype(f32),gx/l,gy/l,a.shape[1],bund_
@R1
def _ordpladser():
    U=[]
    for q in LINJER:
        x=q.x-q.b/2
        for i,(o,t0) in enumerate(q.ord): b=bredde(o,q.st,q.font,q.sp);U.append((q,i,o,t0,x+b/2));x+=b+q.mellem
    return U
def skrub(x,y,a,z,to,al,t):
    A=[]
    for q,i,o,t0,cx in _ordpladser():
        if t0-.05<t<q.til+q.falm+.14: k=ud(d_(t,t0-.045,t0+.085))*(1-blod(d_(t,q.til,q.til+q.falm+.12)));A.append((q,i,o,t0,cx,k))
    if not A: return x,y,a,z,to,al
    x,y,a,z,to=x.copy(),y.copy(),a.copy(),z.copy(),to.copy();al=np.broadcast_to(al,(N,)).astype(f32).copy()
    for q,i,o,t0,cx,k in A:
        if k<=.002: continue
        S,gx,gy,ww,bu=_ofelt(o,float(round(q.st,2)),i);X0,Y0_=cx-ww/2-PAD,q.y-bu-PAD;u=(x-X0)/3;v=(y-Y0_)/3;h,w=S.shape;m=np.flatnonzero((u>1)&(u<w-2)&(v>1)&(v<h-2))
        if not len(m): continue
        ui,vi=u[m].astype(np.int32),v[m].astype(np.int32);s=S[vi,ui];R=8+.055*q.st;R2=min(PAD-8.,R*2.7);n=s<-S0_;al[m[n]]*=1-k;b=(s>=-S0_)&(s<R2);mb=m[b];sb=s[b];d=(R+(R2-R)*(sb+S0_)/(R2+S0_)-sb)*k;p,r=gx[vi[b],ui[b]],gy[vi[b],ui[b]];x[mb]+=p*d;y[mb]+=r*d;w_=k*np.clip(1-(sb+S0_)/(R2+S0_)*.7,0,1);a[mb]=bland_vinkel(a[mb],np.arctan2(r,p)+1.5708+.22*SP().va[mb],w_*.85);z[mb]+=math.sin(math.pi*d_(t,t0-.045,t0+.20))*55*SP().u[mb]
    return x,y,a,z,to,al
F_.SKRUB.append(skrub)
def _tekst(I,t):
    for q in LINJER:
        if q.fra-.02<=t<=q.til+q.falm: skrift(I,[q],t,falm=q.falm)
F_.TXT.append(_tekst)
if __name__=='__main__':
    fejl=0
    for j,(k,U,til,fa) in enumerate(BLOK):
        nt=min(q.ord[0][1] for q in BLOK[j+1][1]) if j+1<len(BLOK) else UD_+OT('dag',0);sid=max(t for q in U for _,t in q.ord);fri=til+fa*.4-sid;luft=nt-(til+fa);m='' if luft>=.045 and fri>=.20 else '   <--';fejl+=bool(m)
        print('%-8s bund %4d  sidste ord frit %.2f  luft til naeste %.2f%s   %s'%(k,max(q.y for q in U),fri,luft,m,' / '.join('%s(%d)'%(' '.join(o for o,_ in q.ord),q.st) for q in U)))
    print('at se paa:',fejl)
