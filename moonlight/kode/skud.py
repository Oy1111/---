"""skud: alle skuddene. Hvert skud har film(t), ord og evt. noget, der ligger oven paa maanen. Maanen selv styres samlet i bold.py"""
from grund import *
from grund import _mat
def O(k,a=0,b=None): return [(w[0],w[1]) for w in LYR[k]['ord'][a:b]]
T=lambda k,i:LYR[k]['ord'][i][1]
SK=[]
def loeft(L,maks=1505):
    d=max(0,max(w.y for w in L)-maks)
    for w in L: w.y-=d
    return L
class Skud:
    def __init__(s,navn,a,b,film,ordl=(),lys=(.72,.60,520),under=False,over=None,tekst=None,saer=None,ind=True,uden=False,zoom=(1.0,1.05),stoed=()):
        s.navn,s.a,s.b,s.film,s.ord,s.lys,s.under,s.over,s.tekst,s.saer,s.ind,s.uden,s.zoom,s.stoed=navn,a,b,film,list(ordl),lys,under,over,tekst,saer or {},ind,uden,zoom,list(stoed);SK.append(s)
    def tegn(s,t,bold=True):
        from bold import sted_bold,tegn_bold
        I=s.film(t);b=sted_bold(t)
        if s.lys: I=maaneskin(cv2.LUT(I,TONE),b.x,b.y,b.R,*s.lys)
        z=s.zoom[0]+(s.zoom[1]-s.zoom[0])*kl((t-s.a)/(s.b-s.a))+.012*slag(t,7);dx,dy=ryst(t,s.stoed);I=flyt(I,dx,dy,z)
        if s.under and bold and not s.uden: tegn_bold(I,t,b)
        if s.tekst: s.tekst(I,t,(b.x,b.y))
        else: skriv(I,s.ord,t,(b.x,b.y),s.a if s.ind else -9,dx*.6,dy*.6)
        if not s.under and bold and not s.uden: tegn_bold(I,t,b)
        if s.over: I2=s.over(I,t);I=I if I2 is None else I2
        return I
def skriv(I,L,t,lp,a=-9,dx=0,dy=0):
    for j,w in enumerate(L):
        u=ud((t-a+.10-.018*j)/.20,3) if a>-9 else 1
        w.tegn(I,t,lp,dx,dy+(1-u)*34,u)
def noegle(t,P):
    """bloed kurve gennem [(tid,vaerdi)]"""
    if t<=P[0][0]: return P[0][1]
    for (a,x),(b,y) in zip(P,P[1:]):
        if t<=b: return x+(y-x)*bl(a,b,t)
    return P[-1][1]
FF=cv2.LINE_AA
# ================================================================ omkvaed
# 1 · Vi danser kun i
f1=lambda t:10+t*24
def film1(t): return hd(klip('slør',f1(t),noegle(t,[(-.4,.55),(.4,.545),(1.0,.50),(1.6,.53)])),1.08)
def over1(I,t):
    if t<.30:                                                                              # kaempemaanen staar bag danseren
        m=klip('slør',f1(t),noegle(t,[(-.4,.55),(.4,.545),(1.0,.50),(1.6,.53)]),mk=True);a=1-bl(.16,.29,t);z=s1.zoom[0]+(s1.zoom[1]-s1.zoom[0])*kl((t-s1.a)/(s1.b-s1.a))+.012*slag(t,7);m=flyt(m,0,0,z);P=flyt(film1(t),0,0,z);laeg(I,P,m,0,0,a)
s1=Skud('danser',-.02,1.50,film1,loeft(saet(O('moon',0,4),[2,2],1385,900,[190,226],luft=1.0)),lys=(.80,.45,560),over=over1)
s1.saer={0:[(.02,540,690,430,0),(.285,None,None,None,None)]}
# 2 · moonlight
def film2(t): return hd(klip('vid',146+(t-1.5)*24*1.15,.545,.56,1.10),.92+.75*math.exp(-5*max(0,t-2.10))*(t>=2.08))
w2=saet(O('moon',4,5),[1],560,1010,240,x=540)
def bog(w,i): return w.x+laengde(w.t[:i],w.k,w.n)+laengde(w.t[i],w.k,w.n)/2
def tekst2(I,t,lp):
    w=w2[0];u=ud((t-1.42)/.2);w.tegn(I,t,lp,0,(1-u)*30,u,p=kl((t-1.61)/.62)*1.02);n=w.n;d=t-1.61;dy=n*.10*math.exp(-9*d)*math.sin(min(d,.35)*18+.5) if d>0 else 0
    from bold import ROT0
    for i,ti in ((1,1.61),(2,1.86)):
        if t>=ti: q=bag((t-ti)/.18,2.4);maane(I,bog(w,i),w.y-n*.232+dy,n*.262*q,rotm(0,.3*(t-ti)+i*.6,0)@ROT0,glo=.75)
    if t>2.08: e=math.exp(-4.5*(t-2.08));g=int(700);plus(I,skaer(g,1.6),(255,238,220),bog(w,5)-g,w.y-n*.75-g,.75*e)
s2=Skud('moonlight',1.50,2.62,film2,w2,lys=(.66,.62,560),tekst=tekst2,stoed=[(2.10,16)])
s2.saer={0:[(1.61,bog(w2[0],1),w2[0].y-w2[0].n*.60,None,None),(1.86,bog(w2[0],2),w2[0].y-w2[0].n*.60,None,None),(2.10,bog(w2[0],5),w2[0].y-w2[0].n*.80,None,None)]}
# 3 · Baby, jeg ringer foerst,
def film3(t): return blaa(klip('drej',2+(t-2.62)*24,.50,.52,1.04),.40,6,240)
w3=saet(O('ringer',0,3),[1,2],430,860,[200,206],luft=.98)+saet(O('ringer',3,4),[1],1500,780,236)
def over3(I,t):
    d=t-3.62
    if 0<=d<.6:                                                                            # ringetonen breder sig fra drejeskiven
        for k in range(3):
            r=(d-k*.10)*900
            if r>0: cv2.circle(I,(540,1070),int(60+r),(255,240,226),int(max(1,9*(1-d/.6))),FF)
s3=Skud('ringer',2.62,4.08,film3,w3,over=over3,stoed=[(3.62,10)])
s3.saer={2:[(3.41,None,None,None,None),(3.62,540,1070,86,None)]}
# 4 · naar du er derhjemm' (opkaldet deler skaermen)
def film4(t):
    I=blaa(klip('svar',20+(t-4.08)*24,.545,.44,1.0),.36,6,238)
    if t<5.75:
        J=film3(min(t,5.0) if t<5.0 else 5.0);k=noegle(t,[(4.08,1.0),(4.32,.36),(5.42,.34),(5.70,-.12)]);y0=int(H*(k+.17));y1=int(H*(k-.13));P=np.array([[0,0],[W,0],[W,y1],[0,y0]],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],255,FF);J=flyt(J,0,(k-1)*430);laeg(I,J,m,0,0);cv2.line(I,(0,y0),(W,y1),(255,250,244),16,FF)
    return I
w4=saet(O('ringer',4,7),[3],1150,900,190)+saet(O('ringer',7,8),[1],1508,880,236)
def tekst4(I,t,lp):
    skriv(I,w4,t,lp,4.10);w=w4[3];d=t-4.93
    if d>0:                                                                                # et tag over ordet: derhjemme
        n=w.n;x0,x1,y=w.x-20,w.x+w.b+20,w.y-n*.86;m=(x0+x1)/2;P=[(x0,y),(m,y-n*.86),(x1,y)];q=ud(d/.22,2)*2;Q=[P[0]]
        for i in range(2):
            u=kl(q-i)
            if u>0: a,b=P[i],P[i+1];Q.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))
        Q=np.int32(Q)
        if d>.16: c=ud((d-.16)/.12);hx=x1-(x1-m)*.42;hy=y-n*.86*.42;R=np.int32([(hx-22,hy+20),(hx-22,hy-70*c),(hx+26,hy-70*c),(hx+26,hy+50)]);cv2.fillPoly(I,[R],(52,26,14),FF);cv2.fillPoly(I,[np.int32([(hx-13,hy+10),(hx-13,hy-61*c),(hx+17,hy-61*c),(hx+17,hy+30)])],(244,226,206),FF)
        cv2.polylines(I,[Q],False,(52,26,14),44,FF);cv2.polylines(I,[Q],False,(250,240,230),24,FF)
s4=Skud('derhjemme',4.08,6.04,film4,w4,tekst=tekst4)
_w=w4[3];s4.saer={3:[(4.93,_w.x+_w.b*.25,_w.y-_w.n*.56,None,None),(5.16,_w.midt,_w.y-_w.n*1.78,None,None)]}
# 5 · Uh-na, baby, jeg lover
def film5(t): return hd(klip('smil',15+(t-6.04)*24,.565,.5,1.02),1.10)
s5=Skud('lover',6.04,7.80,film5,loeft(saet(O('lover',0,4),[2,2],1470,900,[190,206],luft=.98)),lys=(.84,.42,560))
# 6 · den maade, du baerer dig selv: holdningstavlen
def film6(t):
    I=np.zeros((H,W,3),np.uint8);A=klip('holdning',150,.245,.5,1,b=540);B=klip('holdning',168,.848,.5,1,b=900)
    q=noegle(t,[(7.8,0),(8.62,.0),(8.80,1.35),(9.06,1.0),(9.17,1.0),(9.24,-.28),(9.33,.08),(9.42,0)]);sh=.10*q;M=np.float32([[1,-sh,sh*H*.98],[0,1+.012*q,-20*q]]);B=cv2.warpAffine(B,M,(900,H),borderMode=cv2.BORDER_REPLICATE)[:,180:720]
    I[:,:540]=A;I[:,540:]=B;I=duo(I,22,205,1.05);cv2.line(I,(540,0),(540,H),(120,86,62),3);return I
s6=Skud('selv',7.80,9.36,film6,loeft(saet(O('lover',4,10),[2,2,2],1290,860,[170,196,200],luft=.98)),lys=(.62,.62,560),stoed=[(9.17,12)])
# 7 · Jeg' udenfor,
def film7(t): f=15+(t-9.36)*24*1.18;return hd(klip('spring',f,noegle(f,[(8,.33),(16,.40),(24,.50),(34,.60),(46,.79),(52,.84)]),.5,1.0),1.10)
s7=Skud('udenfor',9.36,10.60,film7,loeft(saet(O('sol',0,2),[1,1],1440,900,[160,230],luft=.98)))
# 8 · flyvende fra natten til
def film8(t): f=57+(t-10.60)*24*1.32;return hd(klip('spring',f,noegle(f,[(56,.62),(70,.52),(90,.40),(111,.40)]),.5,1.02),1.08)
w8=saet(O('sol',2,6),[1,3],1330,930,[250,190],luft=1.0)
def tekst8(I,t,lp):
    w=w8[0];d=max(0,t-10.69);u=ud((t-10.50)/.2);w.tegn(I,t,lp,8*math.sin(d*5),(1-u)*30-46*bl(0,.7,d)+10*math.sin(d*7),u,1,-.07*bl(0,.4,d)+.03*math.sin(d*6));skriv(I,w8[1:],t,lp,10.60)
s8=Skud('natten',10.60,12.00,film8,w8,tekst=tekst8)
# 9 · solen kalder om morgen' … Om morgen' (alarmen: UDSAET)
_so=[cv2.imread(KS+'/hent/nasa/%s.s.jpg'%n) for n in ('iss073e1068530','iss072e838362')]
SOLX,SOLY=352,850
def _udsnit(I,cx,cy,s): M=np.float32([[1/s,0,cx-W/2/s],[0,1/s,cy-H/2/s]]);return cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def film9(t):
    a=_so[0];s=1.02+.03*(t-12)/3;sx,sy=.0985*a.shape[1],.5575*a.shape[0]
    if t<15.12:
        I=_udsnit(a,sx-(SOLX-W/2)/s,sy-(SOLY-H/2)/s,s);b=noegle(t,[(12.0,.30),(12.36,.34),(12.46,1.05),(14.40,1.38),(14.66,.24),(15.2,.22)]);I=lysstyrke(I,b)
        if b>.5: g=900;plus(I,skaer(g,1.5),(90,170,255),SOLX-g,SOLY-g,.42*(b-.4))
        return I
    b=_so[1];s=1.0+.05*(t-15.12);I=_udsnit(b,.531*b.shape[1],.5*b.shape[0],s);k=bl(15.12,15.30,t);I=lysstyrke(I,1.1+.35*bl(15.3,15.9,t))
    if k<1: I=cv2.addWeighted(_udsnit(a,sx-(SOLX-W/2),sy-(SOLY-H/2),1.),.24*(1-k),I,k,0)
    g=1000;plus(I,skaer(g,1.4),(120,196,255),540-g,120-g,.9*bl(15.14,15.6,t));return I
w9=saet(O('sol',6,10),[1,1,2],1130,880,[236,216,186],luft=.98,farve='guld')
w9b=saet(O('morgen'),[2],1330,960,230,farve='guld')
def tekst9(I,t,lp):
    u=1-bl(14.42,14.62,t)
    if t<14.7:
        for j,w in enumerate(w9): v=ud((t-11.92-.02*j)/.2);w.tegn(I,t,lp,0,(1-v)*34+(1-u)*60,v*u)
        d=t-12.62
        if d>0:                                                                            # opkald fra solen
            q=bag(d/.26,1.6)*(1 if t<14.52 else 1-ind((t-14.52)/.2,2));z=1+.0*d;dx=5*math.sin(d*95)*(math.sin(d*2*math.pi/SL/2)>0)*(t<14.36);y0=250-(1-q)*620;x0=110+dx;b,h=860,452
            K=I[max(0,int(y0)):int(y0)+h]
            if y0+h>0: rund(I,x0,y0,b,h,44,(34,18,10),.88);ramme(I,x0,y0,b,h,44,(255,226,200));osd(I,'INDGÅENDE OPKALD',540+dx,y0+34,58,(255,226,200),1,False,'m');osd(I,'SOLEN',540+dx,y0+92,150,(150,222,255),1,False,'m');osd(I,'KL. 06:00',540+dx,y0+232,58,(255,240,226),1,False,'m')
            if y0+h>0:
                tr=1 if t>14.42 else 0;rund(I,x0+40,y0+318,372,100,30,(126,196,120),.95);osd(I,'SVAR',x0+226,y0+330,80,(24,30,14),1,False,'m');rund(I,x0+448,y0+318+8*tr,372,100,30,(255,250,244) if tr else (150,120,232),1.);osd(I,'UDSÆT',x0+634,y0+330+8*tr,80,(40,16,26),1,False,'m')
    if t>14.62:
        for j,w in enumerate(w9b): v=ud((t-14.72-.03*j)/.24);w.tegn(I,t,lp,0,(1-v)*34,v)
        if t<15.16: osd(I,'5 MIN SENERE ...',540,300,84,(255,240,226),bl(14.74,14.84,t),True,'m')
def rund(I,x,y,b,h,r,col,al):
    x,y,b,h=int(x),int(y),int(b),int(h);m=np.zeros((h,b),np.uint8);cv2.rectangle(m,(r,0),(b-r,h),255,-1);cv2.rectangle(m,(0,r),(b,h-r),255,-1)
    for a,c in ((r,r),(b-r-1,r),(r,h-r-1),(b-r-1,h-r-1)): cv2.circle(m,(a,c),r,255,-1,FF)
    laeg(I,col,m,x,y,al)
def ramme(I,x,y,b,h,r,col,l=5):
    x,y,b,h=int(x),int(y),int(b),int(h)
    for a,c,g in ((x+r,y+r,180),(x+b-r,y+r,270),(x+b-r,y+h-r,0),(x+r,y+h-r,90)): cv2.ellipse(I,(a,c),(r,r),g,0,90,col,l,FF)
    for p,q in (((x+r,y),(x+b-r,y)),((x+r,y+h),(x+b-r,y+h)),((x,y+r),(x,y+h-r)),((x+b,y+r),(x+b,y+h-r))): cv2.line(I,p,q,col,l,FF)
s9=Skud('sol',12.00,15.86,film9,w9+w9b,lys=None,tekst=tekst9,zoom=(1,1),stoed=[(12.40,14),(14.42,16),(15.16,18),(15.34,14)])
s9.saer={0:[(12.17,None,None,None,None,0.),(12.40,SOLX,SOLY,92,None,1.)],3:[(13.45,None,None,None,None,1.),(13.92,SOLX,SOLY,120,None,1.),(14.42,744,560,62,None,.85),(14.62,820,470,66,None,0.),(14.90,640,980,70,None,0.)],4:[(15.16,None,None,None,None,.6)],5:[(15.34,None,None,None,None,1.),(15.84,540,560,330,0,1.)]}
# ================================================================ vers
# 11 · Har ikk' noget rundt om haandleddet
URX,URY=sted('ur',.535,.47,.535,.5,1.0)
def film11(t): return duo(klip('ur',74+(t-15.86)*11,.535,.5,1.0),26,232,1.0)
w11=saet(O('haand',0,5),[3,2],395,900,[176,196],luft=1.0)+saet(O('haand',5,6),[1],1500,930,240)
def over11(I,t):
    if t>16.77:                                                                            # maanen er urskiven
        d=t-16.77
        from bold import sted_bold
        b=sted_bold(t);R=b.R
        for a,l,g in ((-.5+d*5.2,.50,13),(1.1+d*.45,.34,17)): cv2.line(I,(int(b.x),int(b.y)),(int(b.x+math.sin(a)*R*l),int(b.y-math.cos(a)*R*l)),(40,20,12),g,FF)
        cv2.circle(I,(int(b.x),int(b.y)),13,(40,20,12),-1,FF)
s11=Skud('haandled',15.86,17.34,film11,w11,lys=(.74,.55,560),over=over11,stoed=[(15.92,14),(16.77,18)])
s11.saer={5:[(16.77,URX,URY,178,None),(17.22,URX,URY,178,0)]}
# 12 · For jeg droemmer om,
def film12(t): return hd(klip('seng',26+(t-17.34)*24,.56,.46,1.06),1.12)
s12=Skud('droemmer',17.34,18.14,film12,loeft(saet(O('lomme',0,4),[2,2],1370,900,[190,200],luft=1.0)))
# 13 · oejne har fat i min lomm'
OX,OY=sted('oeje',.505,.695,.505,.5,1.0)
def film13(t): return duo(klip('oeje',196+(t-18.14)*28,.505,.5,1.0),30,225,1.05)
w13=saet(O('lomme',4,9),[1,4],400,900,[280,176],luft=1.12);w13b=saet(O('lomme',9,10),[1],1505,640,270)
LX,LY,LB,LH=170,1180,740,820
def _lomme():
    I=Image.new('RGBA',(LB+40,LH),(0,0,0,0));d=ImageDraw.Draw(I);P=[(20,20),(LB+20,20),(LB+20,LH),(20,LH)];d.polygon(P,fill=(48,66,98,255));A=np.asarray(I).astype(np.float32)
    r=np.random.default_rng(4);n=r.normal(0,1,(LH,LB+40));g=cv2.GaussianBlur(n.astype(np.float32),(0,0),.8)*26+cv2.GaussianBlur(n.astype(np.float32),(0,0),6,sigmaY=60)*160;y,x=np.mgrid[0:LH,0:LB+40];g+=7*np.sin((x+y*.5)*1.9);s=1-.28*np.abs((x-LB/2-20)/(LB/2))**3
    A[...,:3]=(A[...,:3]+g[...,None])*s[...,None];I=Image.fromarray(A.clip(0,255).astype(np.uint8),'RGBA');d=ImageDraw.Draw(I)
    d.rectangle([20,20,LB+20,96],fill=(60,80,114,255));
    for yy in (36,82):
        for xx in range(34,LB+10,30): d.line([(xx,yy),(xx+17,yy)],fill=(224,232,244,255),width=5)
    for xx in (42,LB-2):
        for yy in range(110,LH,30): d.line([(xx,yy),(xx,yy+17)],fill=(224,232,244,255),width=5)
    for xx in (42,LB-2): d.ellipse([xx-15,45,xx+15,75],fill=(196,206,222,255),outline=(20,28,48,255),width=4)
    a=np.asarray(I);return cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR),a[...,3]
_lm=_lomme()
def lommey(t): return LY+(1-bag((t-18.80)/.24,1.3))*620+ (14*math.exp(-9*(t-19.36))*math.sin((t-19.36)*26) if t>19.36 else 0)
def tekst13(I,t,lp):
    q=bag((t-18.20)/.25,1.6);maane(I,OX+(540-lp[0])*.10,OY-30+(400-lp[1])*.06,58*q,rotm(0,(t-18)*.8,0),glo=1.1,al=.92)
    skriv(I,w13,t,lp,18.14);y=lommey(t)-LY;laeg(I,(20,9,4),np.full((30,LB),255,np.uint8),LX,LY+y+6,.9)
def over13(I,t):
    y=lommey(t);laeg(I,_lm[0],_lm[1],LX-20,y-6);g=bl(19.34,19.46,t)*(.8+.2*slag(t,5))
    if g>0: plus(I,skaer(330,1.3),(255,226,196),540-330,y+150-330,.55*g)
    w13b[0].tegn(I,t,None,0,y-LY)
s13=Skud('oejne',18.14,19.91,film13,w13+w13b,lys=(.76,.5,560),tekst=tekst13,over=over13,stoed=[(18.38,8),(19.36,14)])
s13.saer={5:[(19.25,540,LY-40,74,None),(19.40,540,LY+130,74,0),(19.66,540,LY+130,74,0)]}
# 14 · Det' historier, de godt ved,
def film14(t): return hd(klip('folk',(t-19.91)*24*.66,noegle(t,[(19.9,.36),(21.3,.50)]),.5,1.08),1.05)
s14=Skud('historier',19.91,21.26,film14,loeft(saet(O('hist',0,5),[2,3],1440,920,[180,180],luft=1.02)))
# 15 · al' de ting vi har oplevet: seks minder
_ow=O('hist',5,11);FL=[('taage',150,.62,.5,1.0,1.,'b'),('natbil',190,.42,.5,1.0,1.,'b'),('kage',26,.5,.5,1.0,1.,'h'),('pels',20,.52,.38,1.15,1.,'h'),('line',120,.52,.5,1.0,1.,'d'),('spring',16,.42,.45,1.05,1.,'h')]
w15=[]
for j,(o,ti) in enumerate(_ow): n=min(170,100*470/laengde(o,'c',100));w15.append(Ord(o,ti,270+540*(j%2)-laengde(o,'c',n)/2,640*(j//2)+(560,560,215)[j//2],n))
def felt(j,t):
    n,i,cx,cy,z,f,g=FL[j];I=klip(n,i+(t-_ow[j][1])*INFO[n]['fps']*f,cx,cy,z,b=540,h=640);return hd(I,1.08) if g=='h' else duo(I,24,225) if g=='d' else blaa(I,.30,8,215)
def film15(t):
    I=np.full((H,W,3),(30,14,8),np.uint8)
    for j in range(6):
        d=t-_ow[j][1]+.09
        if d<=0: continue
        F=felt(j,t);x,y=540*(j%2),640*(j//2);u=ud(d/.17,2)
        if u<1: b=max(2,int(540*math.sin(u*math.pi/2)));F=cv2.convertScaleAbs(cv2.resize(F,(b,640),interpolation=cv2.INTER_AREA),alpha=.6+.4*u+.5*(1-u));xx=x+(540-b)//2;I[y:y+640,xx:xx+b]=F
        else: I[y:y+640,x:x+540]=F
    cv2.line(I,(540,0),(540,H),(250,240,230),8)
    for y in (640,1280): cv2.line(I,(0,y),(W,y),(250,240,230),8)
    return I
def tekst15(I,t,lp):
    for w in w15: u=ud((t-w.ti+.07)/.12);w.tegn(I,t,lp,0,0,u)
s15=Skud('oplevet',21.26,22.88,film15,w15,lys=(.70,.62,430),tekst=tekst15,zoom=(1,1))
# 16 · Jeg siger: "Khouya,
def film16(t): return hd(klip('bil',50+(t-22.88)*24,.745,.46,1.25),1.16)
s16=Skud('khouya',22.88,23.48,film16,loeft(saet(O('lang',0,3),[2,1],1340,900,[180,226],luft=1.04)))
# 17 · koer langsommer'
_l17=niv(4,235,.66)
def _lysere(I): return cv2.LUT(I,_l17)
def f17(t): u=kl((t-23.48)/.98);return 2+40*(1-(1-u)**2.6)
def film17(t):
    i=f17(t);a=int(i);A=raa('hjul',nr('hjul',a));I=_lysere(hd(klip('hjul',a,.42,.55,1.15),1.18));J=_lysere(hd(klip('hjul',a+1,.42,.55,1.15),1.18));I=cv2.addWeighted(I,1-(i-a),J,i-a,0);b=int(46*(1-kl((t-23.48)/.45))**2)
    return cv2.blur(I,(b*2+1,1)) if b>1 else I
w17a=saet(O('lang',3,4),[1],590,600,290);_l=O('lang',4,5)[0];_n=150;w17=[]
def tekst17(I,t,lp):
    skriv(I,w17a,t,lp,23.48);u=bl(23.81,24.30,t);b0=laengde(_l[0],'c',122);sp=noegle(t,[(23.8,0),(24.30,1)])*22;tot=b0+sp*(len(_l[0])-1);x=540-tot/2-14
    for j,c in enumerate(_l[0]):
        w=Ord(c,23.81+.052*j,x,1490,122);w.b=laengde(c,'c',122);v=ud((t-23.44)/.2);w.tegn(I,t,lp,0,(1-v)*30,v,p=kl((t-23.81-.042*j)/.10)*1.02);x+=laengde(_l[0][:j+1],'c',122)-laengde(_l[0][:j],'c',122)+sp
    d=t-23.60
    if d>0: osd(I,'TEMPO %d'%int(round(119-59*ud(d/.8,2))),540,200,120,(150,222,255) if int(d*8)%2 else (255,246,236),kl(d*8),True,'m')
s17=Skud('langsommer',23.48,24.44,film17,w17a,tekst=tekst17,zoom=(1.12,1.0))
_xb=laengde(_l[0],'c',122);LANG=[(23.81,540-_xb/2+10,1490-122*.56-52,None,None),(24.27,540+_xb/2+92,1490-122*.56-52,None,0)];s17.saer={0:[(23.57,None,None,None,None)]+LANG}
# 18 · Lige nu' klokken for mange for mig,
UX,UY=sted('skive2',.4845,.4845,.485,.5,1.0);UR=318
def film18(t): return blaa(klip('skive2',150+(t-24.44)*30*2,.485,.5,1.0),.62,10,235,.92)
w18=saet(O('klok',0,3),[2,1],310,900,[150,206],luft=.98)+saet(O('klok',3,7),[2,2],1478,860,[150,150],luft=.98)
_kt=[24.77]+[w.ti for w in w18[3:]]
def over18(I,t):
    from bold import sted_bold
    b=sted_bold(t)
    if t<24.74 or t>25.84: return
    R=b.R;d=t-24.77;rt=['XII','III','VI','IX']
    for h in range(60): a=h*math.pi/30;f=.86 if h%5==0 else .92;cv2.line(I,(int(b.x+math.sin(a)*R*f),int(b.y-math.cos(a)*R*f)),(int(b.x+math.sin(a)*R*.965),int(b.y-math.cos(a)*R*.965)),(36,18,10),max(2,int(R*(.026 if h%5==0 else .010))),FF)
    k=sum(1 for q in _kt if t>=q);l=max([q for q in _kt if t>=q] or [24.77]);st=(k-1+bag((t-l)/.13,2.2))*2*math.pi*.21;a2=d*15.0
    for a,l_,g,c in ((a2,.90,.036,(36,18,10)),(st,.60,.066,(36,18,10))): e=(int(b.x+math.sin(a)*R*l_),int(b.y-math.cos(a)*R*l_));s=(int(b.x-math.sin(a)*R*.12),int(b.y+math.cos(a)*R*.12));cv2.line(I,s,e,c,max(3,int(R*g)),FF)
    cv2.circle(I,(int(b.x),int(b.y)),max(3,int(R*.07)),(36,18,10),-1,FF)
@lru_cache(maxsize=60)
def _alfa_(q,n): f=font('c',n);b=int(f.getlength(q));I=Image.new('L',(b+4,int(n*1.1)));ImageDraw.Draw(I).text((2,-n*.18),q,font=f,fill=255);return np.asarray(I)
def tekst18(I,t,lp): pass
def alt18(I,t): over18(I,t);skriv(I,w18,t,(UX,UY),24.44)
s18=Skud('klokken',24.44,25.92,film18,w18,lys=(.60,.5,700),tekst=tekst18,over=alt18,stoed=[(24.77,16)])
s18.saer={2:[(24.77,UX,UY,UR,60),(25.84,UX,UY,UR,0)],3:[],4:[],5:[],6:[]}
# 19 · ved ikk' hva' du har taenkt dig"
def film19(t): return hd(klip('undrer',4+(t-25.92)*24,.535,.5,1.05),1.10)
def over19(I,t):                                                                             # tre maaner taenker: ...
    for k in range(3):
        d=t-26.72-.11*k
        if d>0: maane(I,400+140*k,232-34*abs(math.sin(d*7.2)),34*bag(d/.2,2.2),rotm(0,k*1.1+d,0),glo=1.)
s19=Skud('taenkt',25.92,27.20,film19,loeft(saet(O('klok',7,14),[3,2,2],1330,900,[170,170,186],luft=.96)),over=over19)
# 20 · Taend op en sang for mig,: maanen er pladen
PX,PY=sted('plade',.343,.487,.36,.5,1.0);_pm=np.median(np.stack([raa('plade',i)[...,1] for i in range(96,190,9)]),0).astype(np.uint8)
def _arm():
    M,s=matrix('plade',.36,.5,1.0,0,W,H);a=cv2.warpAffine(_pm,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);a=cv2.GaussianBlur(a,(0,0),1.6);a=np.clip((a.astype(np.float32)-116)/34,0,1);yy,xx=np.mgrid[0:H,0:W];r=np.hypot(xx-PX,yy-PY);n,L,S,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));k=np.zeros(n,bool);k[1:]=S[1:,4]>9000;a=a*cv2.dilate(k[L].astype(np.uint8),np.ones((5,5)));return (a*255).astype(np.uint8)
_am=None
def film20(t):
    I=klip('plade',100+(t-27.2)*30,.36,.5,1.0);y=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY);y=cv2.LUT(y,niv(34,214,.92));return cv2.LUT(cv2.merge([y,y,y]),DUO)
def over20(I,t):
    global _am
    if _am is None: _am=_arm()
    if t>27.76: laeg(I,s20_flyt(film20(t),t),s20_flyt(_am,t),0,0,kl((t-27.76)*20))
    skriv(I,w20,t,(PX,PY),27.20)
def s20_flyt(I,t): return flyt(I,0,0,1.0+.05*kl((t-27.20)/1.2)+.012*slag(t,7))
w20=saet(O('sang',0,2),[2],420,900,216)+saet(O('sang',2,6),[2,2],1375,840,[190,150],luft=.94)
s20=Skud('sang',27.20,28.40,film20,w20,lys=(.62,.7,620),tekst=lambda I,t,lp:None,over=over20)
s20.saer={3:[(27.81,PX,PY,262,40),(28.33,PX,PY,262,0)],4:[],5:[]}
# 21 · tanker kraever balance for mig
def film21(t): return duo(klip('line',104+(t-28.40)*30,.525,.5,1.0),34,214,1.0)
w21=saet(O('sang',6,8),[2],1010,900,170)+saet(O('sang',8,9),[1],1235,840,240)+saet(O('sang',9,11),[2],1520,520,150)
def tekst21(I,t,lp):
    skriv(I,w21[:2],t,lp,28.40);w=w21[2];d=t-29.18;r=.20*math.exp(-1.5*d)*math.sin(d*9.5) if d>0 else .04*math.sin((t-28.4)*4);v=ud((t-28.36)/.2);w.tegn(I,t,lp,0,(1-v)*30,v,1,r);skriv(I,w21[3:],t,lp,28.40)
s21=Skud('balance',28.40,29.94,film21,w21,lys=(.74,.55,520),tekst=tekst21)
_w=w21[2];s21.saer={2:[(29.18,_w.midt,_w.y+84,72,30),(29.56,_w.midt+20,_w.y+84,72,0)]}
# 22 · Men jeg aabner og vaelter: maanen er bowlingkuglen
KX=.30;KP={29:(.145,.87,.115),32:(.205,.71,.105),35:(.235,.625,.091),38:(.235,.555,.083),41:(.225,.50,.079),45:(.195,.455,.074),50:(.12,.45,.066)}
def f22(t): return noegle_lin(t,[(29.9,10),(30.70,27),(30.88,38.5),(31.06,45),(31.4,55)])
def noegle_lin(t,P): return float(np.interp(t,[p[0] for p in P],[p[1] for p in P]))
def film22(t): return blaa(klip('kegle',f22(t),KX,.5,1.0),.62,14,216,.95)
def kp(i): x,y,r=KP[i];a,b=sted('kegle',x,y,KX,.5,1.0);return a,b,r*640*(H/(.972*480))
w22=saet(O('vaelt',0,3),[2,1],1180,760,[176,190],luft=.98)+saet(O('vaelt',3,4),[1],1540,300,176,x=235)
_v=O('vaelt',4,5)[0];_vn=min(300,100*930/laengde(_v[0],'c',100));w22v=[];_x=540-laengde(_v[0],'c',_vn)/2
for j,c in enumerate(_v[0]): w22v.append(Ord(c,_v[1],_x+laengde(_v[0][:j],'c',_vn),400,_vn))
_r22=np.random.default_rng(3).uniform(-1,1,(9,3))
def tekst22(I,t,lp):
    skriv(I,w22,t,lp,29.94)
    for j,w in enumerate(w22v):
        d=t-30.86-.012*j;v=ud((t-29.90-.02*j)/.2);r=0;dx=dy=0
        if d>0: q=ud(d/.26,2);r=(1.25+.35*_r22[j,0])*(1 if _r22[j,1]>0 else -1)*q;dx=70*_r22[j,2]*q;dy=-150*math.sin(min(1,d/.30)*math.pi)*(.6+.4*abs(_r22[j,0]))+44*q
        w.tegn(I,t,lp,dx,(1-v)*30+dy,v,1,r,p=1 if t>=_v[1] else 0)
s22=Skud('vaelter',29.94,31.20,film22,w22,lys=(.76,.5,560),tekst=tekst22,stoed=[(30.88,34)])
s22.saer={3:[(30.66,None,None,None,None),(30.742,*kp(29),10),(30.782,*kp(32),0),(30.826,*kp(35),0),(30.874,*kp(38),0),(30.95,*kp(41),0),(31.06,*kp(45),0)]}
# 23 · Er jeg ikk' den samm' for dig?: spillekortet
def film23(t):
    A=hd(klip('spejl',85+(t-31.20)*13,.47,.44,1.10,b=W,h=H//2),1.12);I=np.empty((H,W,3),np.uint8);I[:H//2]=A;I[H//2:]=A[::-1,::-1];cv2.line(I,(0,H//2),(W,H//2),(250,240,230),8);return I
w23=saet(O('samm',0,3),[3],760,900,176)+saet(O('samm',3,5),[2],1030,960,232)+saet(O('samm',5,7),[2],1270,700,190)
def over23(I,t):
    from bold import sted_bold,tegn_bold
    b=sted_bold(t);k=ud((t-31.80)/.16)
    if k>0: tegn_bold(I,t,b._replace(x=W-b.x,y=H-b.y,R=b.R*k),spor=False)
s23=Skud('samme',31.20,32.51,film23,w23,over=over23,lys=(.80,.5,480))
# 24 · Pludselig, hun er blevet / 25 · bange for mig,
def film24(t): return duo(klip('skelet',11+(t-32.51)*24*1.1,.49,.5,1.0+.10*bl(32.5,33.3,t)),6,176,.92)
s24=Skud('skelet',32.51,33.28,film24,loeft(saet(O('bange',0,4),[1,3],1470,920,[216,190],luft=1.0)),lys=(.66,.55,600),zoom=(1.0,1.14))
def film25(t): return duo(klip('skrig2',11+(t-33.28)*24,noegle(t,[(33.3,.45),(34.0,.475)]),.5,1.0),6,190,.92)
w25=loeft(saet(O('bange',4,7),[1,2],1500,900,[290,176],luft=1.0))
def tekst25(I,t,lp):
    w=w25[0];d=t-33.39;u=ud((t-33.18)/.12);w.tegn(I,t,lp,(7*math.sin(t*88)) if d>0 else 0,(6*math.cos(t*103)) if d>0 else 0,u,1+.10*bl(0,.5,d));skriv(I,w25[1:],t,lp,33.28)
s25=Skud('bange',33.28,34.00,film25,w25,lys=(.70,.55,600),tekst=tekst25,zoom=(1.0,1.18),stoed=[(33.39,30)])
# 26 · hun siger: "Alting er aendret"
def film26(t): i=103+(t-34.89)*24;I=hd(klip('spejl',i,.462,.5,1.30),1.14);return cv2.add(I,(int(150*math.exp(-9*(t-34.89))),)*3+(0,)) if t>=34.885 else I
s26=Skud('aendret',34.00,35.27,film26,saet(O('bange',7,9),[2],1115,720,140)+loeft(saet(O('bange',9,12),[1,2],1420,900,[220,210],luft=1.0,skr='s',farve='fersk')),lys=(.84,.45,560),stoed=[(34.89,20)])
# 27 · Smutter jeg nu, bae, saa ved jeg, du' med mig
def film27(t): return hd(klip('par',46+(t-35.27)*24,.565,.46,1.12),1.22)
s27=Skud('smutter',35.27,37.31,film27,loeft(saet(O('smut'),[3,4,3],1300,920,[176,176,226],luft=1.02)),lys=(.80,.5,560),zoom=(1.0,1.08))
# 28 · Du ka' spil' dum, men jeg ved,
def film28(t): return blaa(klip('kaek',30+(t-37.31)*24,.49,.5,1.0),.42,8,236)
s28=Skud('dum',37.31,38.48,film28,loeft(saet(O('ender',0,7),[4,3],1480,920,[200,190],luft=1.0)))
# 29 · hvor du ender, + og hun siger: (iris lukker om maanen)
def film29(t): return hd(klip('vej2',2+(t-38.48)*24*2.2,.44,.5,1.04),1.16)
w29=saet(O('ender',7,10),[2,1],1130,900,[200,290],luft=.98);w29b=saet(O('ender',10,13),[3],1010,820,170)
def tekst29(I,t,lp):
    if t<39.42: skriv(I,w29,t,lp,38.48)
def over29(I,t):
    from bold import sted_bold,tegn_bold
    b=sted_bold(t);d=t-39.10
    if d>0:
        r=(1-ud(d/.26,2.2))*1700
        if t>40.12: r=ind((t-40.12)/.20,2.2)*1700
        J=film30(t) if t>40.12 else I
        if r<1690:
            m=np.zeros((H,W),np.uint8);cv2.circle(m,(int(b.x),int(b.y)),int(max(b.R*1.15,r)),255,-1,FF);K=np.full((H,W,3),(14,6,3),np.uint8)
            if t>39.36: K=maaneskin(K,b.x,b.y,b.R,.8,.6,300);skriv(K,w29b,t,(b.x,b.y),39.36)
            laeg(K,J,m,0,0);I[:]=K
            if r>b.R*1.2: cv2.circle(I,(int(b.x),int(b.y)),int(r)+5,(240,226,210),10,FF)
        elif t>40.12: I[:]=J
        tegn_bold(I,t,b)
s29=Skud('ender',38.48,40.20,film29,w29+w29b,tekst=tekst29,over=over29,zoom=(1.0,1.10))
# 30 · "Jeg' ikk', hva' du faar at vide"
def film30(t): return hd(klip('siger',30+(t-40.12)*24,.545,.5,1.05),1.10)
s30=Skud('vide',40.20,41.60,film30,loeft(saet(O('vide'),[2,3,2],1330,900,[180,190,206],luft=.96,skr='s',farve='fersk')),lys=(.84,.45,560),ind=False)
# ================================================================ bro
# 31 · Hun har haft sin' minder, det' fortiden, mmh: filmstrimlen spoler tilbage
RIL=[('siger',55,.54,.45,1.,'h'),('kaek',60,.5,.45,1.,'b'),('par',90,.56,.45,1.1,'h'),('spejl',120,.5,.5,1.,'h'),('skrig2',20,.47,.5,1.,'d'),('line',130,.5,.5,1.,'d'),('undrer',20,.52,.5,1.,'h'),('bil',60,.55,.5,1.,'h'),('kage',30,.5,.5,1.,'h'),('folk',8,.5,.55,1.,'h'),('oeje',230,.5,.5,1.,'d'),('seng',60,.5,.5,1.,'h'),('spring',22,.5,.5,1.,'h'),('smil',60,.55,.45,1.,'h'),('svar',60,.52,.45,1.,'b'),('vid',150,.5,.5,1.,'h'),('slør',34,.5,.5,1.,'h')]
FB,FH,FX=864,648,108;PIT=FH+34
@lru_cache(maxsize=80)
def _rude(j,i):
    n,a,cx,cy,z,g=RIL[j%len(RIL)];I=klip(n,a-i,cx,cy,z,b=FB,h=FH);I=duo(I,8 if g!='d' else 14,214,.95,SEP) if True else I;K=hd(klip(n,a-i,cx,cy,z,b=FB,h=FH)) if g=='h' else I;return cv2.addWeighted(I,.62,K,.38,0)
def rul31(t): return noegle_lin(t,[(41.6,0),(42.45,11.2),(42.95,14.0),(43.3,14.62),(44.5,15.05)])
def film31(t):
    s=rul31(t);v=(rul31(t+.017)-rul31(t-.017))/.034*PIT/30;I=np.full((H,W,3),(9,9,14),np.uint8);k0=int(math.floor(s))
    for k in range(k0-2,k0+3):
        y=int(H/2-FH/2+(s-k)*PIT)
        if y>H or y+FH<0: continue
        F=_rude(max(0,k),int(t*24)%9);a,b=max(0,y),min(H,y+FH);I[a:b,FX:FX+FB]=F[a-y:b-y]
    of=(s*PIT)%(PIT/4)
    for j in range(-1,int(H/(PIT/4))+2):
        y=int(j*PIT/4+of)
        for x in (26,W-26-56): cv2.rectangle(I,(x,y),(x+56,y+76),(196,220,238),-1);cv2.rectangle(I,(x,y),(x+56,y+76),(9,9,14),3)
    b=int(v*.55)
    if b>2: I=cv2.blur(I,(1,b))
    return I
w31=saet(O('fort',0,5),[3,2],1010,800,[176,190],luft=1.0)+saet(O('fort',5,8),[2,1],1370,800,[190,130],luft=1.0,st={2:('s','maane',1.)})
def tekst31(I,t,lp):
    skriv(I,w31,t,lp,41.60)
    if t<43.0 and int((t-41.6)*5)%2==0: osd(I,'◄◄ REW'.replace('◄',''),0,0,10,al=0);spoleikon(I,92,250);osd(I,'REW',232,236,110,(255,246,236),1,False)
def spoleikon(I,x,y):
    for k in range(2): P=np.int32([(x+k*62,y+42),(x+58+k*62,y),(x+58+k*62,y+84)]);cv2.fillPoly(I,[P],(255,246,236),FF)
s31=Skud('fortiden',41.60,44.38,film31,w31,lys=(.72,.6,520),tekst=tekst31,zoom=(1.0,1.04))
# 32 · Kender ikk' vores liv: noeglehullet
def _doer():
    r=np.random.default_rng(9);n=r.normal(0,1,(H,W)).astype(np.float32);g=cv2.GaussianBlur(n,(0,0),1.2,sigmaY=60)*190;D=np.float32((34,20,12))[None,None]+g[...,None]*np.float32((.9,.75,.6))*.5
    D=D.clip(0,255).astype(np.uint8);m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(540,700),(400,600),0,0,360,255,-1,FF);P=np.float32((96,70,50))[None,None]*(1.25-.5*(np.mgrid[0:H,0:W][0][...,None]/H))+cv2.GaussianBlur(n,(0,0),40,sigmaY=1.0)[...,None]*90;laeg(D,P.clip(0,255).astype(np.uint8),m,0,0)
    cv2.ellipse(D,(540,700),(400,600),0,0,360,(170,138,112),7,FF);cv2.ellipse(D,(540,700),(376,576),0,0,360,(52,32,20),5,FF)
    for y in (160,1240): cv2.circle(D,(540,y),26,(150,120,96),-1,FF);cv2.circle(D,(540,y),26,(48,30,20),4,FF);cv2.line(D,(523,y-10),(557,y+10),(48,30,20),6,FF)
    h=np.zeros((H,W),np.uint8);cv2.circle(h,(540,560),272,255,-1,FF);cv2.fillPoly(h,[np.int32([(450,690),(630,690),(742,1120),(338,1120)])],255,FF);k=cv2.dilate(h,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29)));laeg(D,(16,8,5),k,0,0);return D,h
_dr=None
def film32(t):
    global _dr
    if _dr is None: _dr=_doer()
    I=_dr[0].copy();F=np.zeros_like(I);F[270:1140,220:860]=_lysere(hd(klip('bil',104+(t-44.38)*24,.43,.42,1.12,b=640,h=870),1.2));laeg(I,F,_dr[1],0,0);e=cv2.GaussianBlur(cv2.subtract(cv2.dilate(_dr[1],np.ones((9,9))),_dr[1]),(0,0),4);return I
s32=Skud('liv',44.38,45.72,film32,loeft(saet(O('liv'),[2,2],1500,900,[180,206],luft=.96)),lys=(.86,.5,460),zoom=(1.0,1.10))
# 33 · For hun ved ikk', den her mand er paa forsiden, mmh
AB,AH=980,1500
def _avis():
    I=Image.new('RGB',(AB,AH),(226,229,232));d=ImageDraw.Draw(I);blk=(26,28,40);f=font('c',118);m='Måneposten';d.text(((AB-f.getlength(m))/2,26),m,font=f,fill=blk);d.line([(40,182),(AB-40,182)],fill=blk,width=5);d.line([(40,232),(AB-40,232)],fill=blk,width=3)
    g=font('o',42);d.text((46,184),'Nr. 119',font=g,fill=blk);s='NATUDGAVE';d.text(((AB-g.getlength(s))/2,184),s,font=g,fill=blk);s='Pris: 1 dans';d.text((AB-46-g.getlength(s),184),s,font=g,fill=blk)
    c=cv2.imread(KS+'/hent/yt_maxresdefault.jpg')[:,280:1000];c=cv2.resize(c,(600,600),interpolation=cv2.INTER_AREA);y=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32);y=np.clip((y-6)/150,0,1)**.70*255
    yy,xx=np.mgrid[0:600,0:600];r=(np.sin((xx+yy)*.78)*np.sin((xx-yy)*.78))*34;y=(y+r*(1-np.abs(y/127.5-1))).clip(0,255);ph=Image.fromarray(np.stack([y*.86+30,y*.87+30,y*.90+34],2).clip(0,255).astype(np.uint8));I.paste(ph,(40,620));d.rectangle([40,620,640,1220],outline=blk,width=4)
    d.text((40,1226),'D1ma set i måneskin sent i nat.',font=font('o',46),fill=blk)
    tx=('Månen blev i nat set hoppe fra ord til ord. Vidner fortæller, at de kun dansede i moonlight, og at ingen havde ur på. Solen ringede kl. 06:00, men blev udsat i fem minutter. Alle bedes køre langsommere. Baren melder om to gæster, der ikke vil hjem. '*4).split(' ');q=font('o',36)
    for x,y0,y1,b in ((664,616,1210,280),(40,1290,AH-34,286),(347,1290,AH-34,286),(654,1290,AH-34,286)):
        yk=y0
        while yk<y1-20 and tx:
            l=''
            while tx and q.getlength(l+tx[0]+' ')<b: l+=tx.pop(0)+' '
            d.text((x,yk),l,font=q,fill=(58,60,74));yk+=35
    a=cv2.cvtColor(np.asarray(I),cv2.COLOR_RGB2BGR).astype(np.float32);r=np.random.default_rng(2);n=cv2.GaussianBlur(r.normal(0,1,(AH,AB)).astype(np.float32),(0,0),1.1)*9;u=np.linspace(-1,1,AH)[:,None];a=a*(1-.10*np.exp(-(u/.02)**2))[...,None]+n[...,None];return a.clip(0,255).astype(np.uint8)
_av=None
def blaek(o,ti,x,y,n): w=Ord(o,ti,x,y,n);return w
_a=O('fors',4,10);w33=loeft(saet(O('fors',0,4),[2,2],1390,860,[190,216],luft=1.0));w33a=saet(_a,[3,3],414+190,900,[150,170],luft=.98,x=540);w33m=saet(O('fors',10,11),[1],1470,300,130,skr='s')
AX,AY=50,190
def film33(t):
    global _av
    if t<46.90: I=duo(klip('presse',242+(t-45.72)*30*1.6,.42,.5,1.0),14,196,.95)
    if t<46.90 and t>=46.22: I=duo(klip('presse',362+(t-46.22)*30*1.4,.30,.5,1.0),14,200,.95)
    if t<46.20: return I
    if _av is None: _av=_avis()
    u=kl((t-46.20)/.30)
    if t>=46.90: I=duo(klip('presse',381+(t-46.90)*30*1.1,.30,.5,1.0),14,200,.95)
    q=ud(u,2.4);z=max(.04,.04+.96*bag(u,1.1)) if u<1 else 1;r=(1-q)*-9.6;I=cv2.convertScaleAbs(cv2.GaussianBlur(I,(0,0),7) if u>=1 else I,alpha=1-.45*q);c,s=math.cos(r)*z,math.sin(r)*z;ox,oy=AB/2,AH/2;M=np.float32([[c,-s,AX+ox-c*ox+s*oy],[s,c,AY+oy-s*ox-c*oy]])
    A=cv2.warpAffine(_av,M,(W,H),flags=cv2.INTER_LINEAR);m=cv2.warpAffine(np.full((AH,AB),255,np.uint8),M,(W,H));sk=cv2.GaussianBlur(cv2.resize(m,(W//6,H//6)),(0,0),5);sk=cv2.resize(sk,(W,H));laeg(I,(6,3,2),sk,16,26,.75);laeg(I,cv2.transform(A,_mat(.6,(1.04,1.,.96),1.02)),m,0,0);return I
def tekst33(I,t,lp):
    if t<46.24: skriv(I,w33,t,lp,45.72)
    elif t>46.42:
        for w in w33a:
            U,S,SKG,GL,kt,asc=ordbillede(w.t,w.k,w.n,w.farve);h=SKG.shape[1];a=_alfa3(w.t,w.n,kt);d=t-w.ti;q=kl(d/max(.07,min(.24,w.slut-w.ti)));x=int(w.x-kt);y=w.y-asc-kt+(w.n*.08*math.exp(-9*d)*math.sin(min(d,.35)*18+.5) if d>0 else 0);laeg(I,(168,160,154),a,x,y,.75*kl((t-46.42)*8));g=(np.arange(h)-kt)/max(1,h-2*kt);m=np.clip((q*1.06-g)*(h/26)+.5,0,1) if q>0 else g*0;laeg(I,(38,20,14),(a*m[None]).astype(np.uint8),x,y)
        if t>47.5: skriv(I,w33m,t,lp,47.52)
@lru_cache(maxsize=40)
def _alfa3(t,n,p): from grund import _alfa;return _alfa(t,'c',n,p)
s33=Skud('forsiden',45.72,48.38,film33,w33+w33a+w33m,lys=(.76,.42,560),tekst=tekst33,zoom=(1.0,1.03),stoed=[(46.50,22)])
# 34 · Proever ikk' overdriv', (kagen) / man er vaek afhaengigt af aarstiden, mmh (aarstidshjulet)
def film34(t): return hd(klip('kage',noegle_lin(t,[(48.38,18),(49.05,46),(49.5,74),(49.75,83)]),.5,.5,1.03),1.04)
s34=Skud('overdriv',48.38,49.68,film34,loeft(saet(O('aar',0,3),[2,1],1450,900,[180,230],luft=1.02)),lys=(.86,.4,560),stoed=[(49.46,20)])
AAR=[('vinter',1900,.42,'v'),('foraar2',60,.5,'f'),('sommer',20,.5,'s'),('efteraar',70,.5,'e')]
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);HCX,HCY=540.,900.;_ang=np.arctan2(_xx-HCX,-(_yy-HCY));del _yy,_xx
def aarsbillede(k,t):
    n,i,cx,g=AAR[k];I=klip(n,i+(t-49.6)*INFO[n]['fps'],cx,.5,1.0)
    if g=='v': return duo(I,30,232,1.0)
    if g=='f': return cv2.addWeighted(cv2.transform(I,_mat(.95,(1.12,.94,1.0))),.8,duo(I,10,236,1.,ROSA),.2,0)
    if g=='s': return cv2.addWeighted(cv2.transform(I,_mat(1.05,(.90,.98,1.08))),.9,duo(I),.1,0)
    return cv2.addWeighted(cv2.transform(I,_mat(1.0,(.9,.92,1.04))),.88,duo(I),.12,0)
_at=[49.75,50.25,50.81,51.05]
def hjul(t):
    k=sum(1 for q in _at if t>=q-.05);l=max([q-.05 for q in _at if t>=q-.05] or [49.0]);return -(k-1+bag((t-l)/.20,1.5)-1)*math.pi/2 if k else 0
def film35(t):
    p=hjul(t)+ (-(t-51.62)**2*9 if t>51.62 else 0);a=np.mod((_ang-p)/(math.pi/2)+.5,4);k=a.astype(np.int32);I=np.empty((H,W,3),np.uint8)
    for j in range(4): m=(k==j);F=aarsbillede(j,t);I[m]=F[m]
    for j in range(4): b=p+math.pi/4+j*math.pi/2;cv2.line(I,(int(HCX),int(HCY)),(int(HCX+math.sin(b)*2400),int(HCY-math.cos(b)*2400)),(255,250,244),14,FF)
    return I
w35=saet(O('aar',3,6),[3],830,880,180)+saet(O('aar',6,8),[2],1040,930,200)+saet(O('aar',8,9),[1],1300,900,270)+saet(O('aar',9,10),[1],1450,300,120,skr='s')
s35=Skud('aarstiden',49.68,51.86,film35,w35,lys=(.80,.45,560),zoom=(1.0,1.05))
# 36 · Natten, det' vores tid + LIKE / FOELG / SKRIV
MX,MY,MR=540,500,400
_sky=None
def film36(t):
    I=hd(klip('city2',34+(t-51.86)*24,.52,.5,1.0),1.12);k=bl(54.14,54.42,t);return cv2.addWeighted(I,1-k,film1(t-TOT),k,0) if k>0 else I
def _bymaske():
    I=klip('city2',60,.52,.5,1.0);y=cv2.GaussianBlur(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),(0,0),4);y[:560]=0;f=np.where((y>58).any(0),(y>58).argmax(0),900).astype(np.float32);f=np.minimum(cv2.erode(f[None],np.ones((1,41)))[0],900);f=cv2.GaussianBlur(f[None],(0,0),6)[0];return (np.clip((np.arange(H)[:,None]-f[None]+10)/14,0,1)*255).astype(np.uint8)
IK={}
def ikon(k,n):
    if (k,n) in IK: return IK[k,n]
    q=4;I=Image.new('L',(n*q,n*q));d=ImageDraw.Draw(I);m=n*q
    if k=='h': T_=np.linspace(0,2*math.pi,200);x=16*np.sin(T_)**3;y=-(13*np.cos(T_)-5*np.cos(2*T_)-2*np.cos(3*T_)-np.cos(4*T_));d.polygon([(m/2+a*m/36,m/2+b*m/36) for a,b in zip(x,y)],fill=255)
    elif k=='p': d.ellipse([m*.06,m*.06,m*.94,m*.94],fill=255);d.rectangle([m*.44,m*.24,m*.56,m*.76],fill=0);d.rectangle([m*.24,m*.44,m*.76,m*.56],fill=0)
    else: d.rounded_rectangle([m*.05,m*.12,m*.95,m*.74],m*.2,fill=255);d.polygon([(m*.24,m*.70),(m*.52,m*.70),(m*.22,m*.96)],fill=255);[d.ellipse([m*(c-.06),m*.37,m*(c+.06),m*.49],fill=0) for c in (.29,.5,.71)]
    IK[k,n]=np.asarray(I.resize((n,n),Image.LANCZOS));return IK[k,n]
MENU=[('h','LIKE','hvis den ramte',(150,150,255)),('p','FØLG','for flere',(255,214,150)),('s','SKRIV','din score 1-100',(170,240,190))]
w36=saet(O('nat'),[1,3],560,860,[250,176],luft=.86,x=540)
def tekst36(I,t,lp):
    k=bl(54.12,54.40,t);al=1-k
    for j,w in enumerate(w36): u=ud((t-52.10-.02*j)/.2);w.tegn(I,t,(540,2400),0,(1-u)*34,u*al)
    if al<=0: return
    if al<1: K0=I.copy()
    for j,(k,o,u_,c) in enumerate(MENU):
        d=t-52.10-.20*j
        if d<=0: continue
        v=bag(d/.26,1.5);y=1062+j*148;x=132-(1-v)*980;h=134;pu=slag(t,6) if int((t-D0)/SL)%3==j else 0;rund(I,x,y,816,h,36,(38,18,10),.84*al);ramme(I,x,y,816,h,36,c if pu>.25 else (150,120,96),6);n=int(82+14*pu);laeg(I,c,ikon(k,n),x+74-n/2,y+h/2-n/2);osd(I,o,x+142,y+8,112,(255,250,244),1,False);osd(I,u_,x+142+laengde(o,'o',112)+24,y+46,56,(232,206,184),1,False)
    if 51.9<t: osd(I,'KARAOKE-SCORE %d'%int(100*ud((t-52.2)/1.7,2)),540,1514,80,(150,222,255),bl(52.2,52.4,t),True,'m')
    if al<1: cv2.addWeighted(I,al,K0,1-al,0,I)
def over36(I,t):
    k=bl(54.14,54.42,t)
    if k<=0: return
    u=t-TOT;cx=noegle(u,[(-.4,.55),(.4,.545)]);z=1.0+.012*slag(t,7);m=flyt(klip('slør',f1(u),cx,mk=True),0,0,z);P=flyt(cv2.LUT(film1(u),TONE),0,0,z);skriv(I,s1.ord,u,(540,690),s1.a);laeg(I,P,m,0,0,k)
s36=Skud('natten2',51.86,TOT-.02,film36,w36,lys=(.88,.35,700),under=True,tekst=tekst36,over=over36,zoom=(1.0,1.0))
s36.saer={0:[(52.50,MX,MY,MR,0),(53.90,MX,MY,MR,0),(54.42,540,690,430,0)],1:[],2:[],3:[]}
SKU=SK
