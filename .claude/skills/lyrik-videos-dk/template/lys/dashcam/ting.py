# tingene ude paa vejen og paa ruden. Alt er sort-hvidt med coverets roede, undtagen sedlerne i scene H
from kerne import *
import faelles as FA, maerker as MA, seddel as SE
BL=lambda f,a=1.,st=0.,slor=0.:FA.P(f,a,streg=st,slor=slor)
HV,SO,RO,GR='#f4f5f5','#0d0e10','#e3141c','#34383e'
def skr(c,s,x,y,st,f=HV,font='overpass-800',just='m',maks=None,sp=0.):
    F=skia.Font(TF(font),st); b=F.measureText(s)
    if maks and b>maks: st*=maks/b; F=skia.Font(TF(font),st); b=F.measureText(s)
    F.setSubpixel(True); c.drawString(s,x-(b/2 if just=='m' else b if just=='h' else 0),y,F,BL(f)); return b
RR_=lambda x,y,w,h,r:skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
def slid(w,h,seed=1,st=.16):
    """lidt snavs, saa skiltet ikke er en ren flade"""
    q=LY.stoej(w,h,90,seed,4); k=LY.stoej(w,h,9,seed+5,2); y=np.linspace(0,1,h)[:,None]; return 1-st*(.6*q+.4*k)*(.6+.8*y)
def skilt(w,h,fn,seed=1,st=.16,s=1.):
    c,a=tegn(w,h,fn,s); c=c*slid(a.shape[1],a.shape[0],seed,st)[...,None]; return pyr((c.astype(f32),a))
def bund(c,w,h,f=GR,kant=HV,r=26,k=9): c.drawRRect(RR_(0,0,w,h,r),BL(f)); c.drawRRect(RR_(12,12,w-24,h-24,r-8),BL(kant,1,k))
def pil(c,x,y,s,rot=0.,f=HV):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(*q) for i,q in enumerate(((0,-50),(38,-8),(38,16),(12,-10),(12,50),(-12,50),(-12,-10),(-38,16),(-38,-8)))]; p.close(); c.drawPath(p,BL(f)); c.restore()
@functools.lru_cache(None)
def portal(navn,nr='',pr=0.): 
    def g(c): bund(c,900,440); skr(c,navn,450,250,210,maks=800); pil(c,450,345,1.25,180 if navn!='HOBBY' else 45) ; 
    return skilt(900,440,g,len(navn))
@functools.lru_cache(None)
def lampe(tegn_,on):
    """vognbanesignal: roedt kryds eller hvid pil i lysdioder"""
    def g(c):
        c.drawRRect(RR_(0,0,300,300,18),BL('#08090a')); c.drawRRect(RR_(4,4,292,292,16),BL('#2a2d31',1,6)); n=17; d=270/n
        for i in range(n):
            for j in range(n):
                u,v=(i+.5)/n*2-1,(j+.5)/n*2-1
                if tegn_=='x': p=abs(abs(u)-abs(v))<.20 and max(abs(u),abs(v))<.86
                else: p=(abs(u)<.16 and -.85<v<.45) or (v>-.05 and abs(abs(u)-(.80-v)*1.0)<.20 and v<.9 and abs(u)<.82)
                x,y=15+(i+.5)*d,15+(j+.5)*d; c.drawCircle(x,y,d*.38,BL(('#ff1c22' if tegn_=='x' else '#ffffff') if p and on else '#15171a'))
    c,a=tegn(300,300,g); return pyr((c,a))
# ------------------------------------------------------------------ byskiltet med den roede streg
@functools.lru_cache(None)
def byskilt(navn,ud_=True):
    def g(c):
        c.drawRRect(RR_(0,0,900,520,34),BL(HV)); c.drawRRect(RR_(12,12,876,496,26),BL(SO,1,10)); r=np.random.default_rng(4); x=250; p=skia.Path(); p.moveTo(x,205)
        for b_,h in ((60,60),(46,100),(70,76),(30,140),(64,90),(80,56),(52,110),(60,66)): p.lineTo(x,205-h); p.lineTo(x+b_/2,205-h-22); p.lineTo(x+b_,205-h); x+=b_
        p.lineTo(x,205); p.close(); c.drawPath(p,BL(SO)); skr(c,navn,450,425,210,SO,maks=780)
        if ud_: c.save(); c.clipRRect(RR_(17,17,866,486,22),True); c.drawLine(10,512,890,8,BL(RO,1,46)); c.restore()
    return skilt(900,520,g,9)
# ------------------------------------------------------------------ forbudstavlerne
@functools.lru_cache(None)
def forbud(t):
    def g(c):
        c.drawCircle(300,300,298,BL(HV)); c.drawCircle(300,300,252,BL(RO,1,72)); c.save()
        if t=='snak':
            p=skia.Path(); p.addRRect(RR_(165,195,270,165,70)); c.drawPath(p,BL(SO)); q=skia.Path(); q.moveTo(215,340); q.lineTo(200,420); q.lineTo(290,352); q.close(); c.drawPath(q,BL(SO)); [c.drawCircle(235+65*i,278,16,BL(HV)) for i in range(3)]
        elif t=='stik':                                                                # en haand, der peger: en stikker
            c.drawRRect(RR_(128,262,232,52,26),BL(SO)); c.drawRRect(RR_(290,232,120,170,40),BL(SO)); [c.drawRRect(RR_(262,308+i*32,90,30,15),BL(SO)) for i in range(3)]; c.drawRRect(RR_(300,196,40,90,20),BL(SO)); c.drawRect(skia.Rect.MakeXYWH(415,240,46,154),BL(SO)); [c.drawLine(264,309+i*32,350,309+i*32,BL(HV,1,4)) for i in range(3)]
        elif t=='lav':                                                                 # fri hoejde 0,6 m
            skr(c,'0,6 m',300,340,118,SO,maks=330)
            for s in (1,-1): p=skia.Path(); y=300-s*128; p.moveTo(300,y+s*44); p.lineTo(300-42,y-s*14); p.lineTo(300+42,y-s*14); p.close(); c.drawPath(p,BL(SO))
        elif t=='mund':                                                                # en aaben mund, der raaber
            p=skia.Path(); p.moveTo(135,290); p.cubicTo(200,170,260,196,300,222); p.cubicTo(340,196,400,170,465,290); p.cubicTo(420,430,350,462,300,462); p.cubicTo(250,462,180,430,135,290); c.drawPath(p,BL(SO)); q=skia.Path(); q.moveTo(178,292); q.cubicTo(230,250,270,256,300,264); q.cubicTo(330,256,370,250,422,292); q.cubicTo(390,390,340,412,300,412); q.cubicTo(260,412,210,390,178,292); c.drawPath(q,BL(HV)); q=skia.Path(); q.moveTo(206,312); q.lineTo(394,312); q.cubicTo(370,384,335,398,300,398); q.cubicTo(265,398,230,384,206,312); c.drawPath(q,BL(SO))
        if t!='lav': c.drawLine(300-178,300-178,300+178,300+178,BL(RO,1,46))
        c.restore()
    return skilt(600,600,g,len(t)+2)
# ------------------------------------------------------------------ reklameskiltet med de fire
def _foto(f,x0,y0,b,eks=1.):
    I=cv2.imread(f).astype(f32)/255; h,w=I.shape[:2]; x0,y0,b=int(x0*w),int(y0*h),int(b*w); J=I[y0:y0+int(b*1.25),x0:x0+b]; J=cv2.resize(J,(360,450),interpolation=cv2.INTER_AREA); g=J@f32((.11,.56,.33)); lo,hi=np.percentile(g,(1,99)); return np.clip((g-lo)/(hi-lo),0,1)**(1/eks)
@functools.lru_cache(None)
def reklame():
    R=f'{ROD}/rap/'; F=[('BRANCO',_foto(R+'branco/foto-01.jpg',.36,.22,.32,1.1)),('STEPZ',_foto(R+'stepz/foto-01.jpg',.24,.06,.56,1.25)),('GILLI',_foto(R+'gilli/foto-01.jpg',.24,.08,.52,1.15)),('BENNY JAMZ',_foto(R+'benny_jamz/foto-01.jpg',.30,.10,.34,1.1))]
    def g(c):
        c.drawRect(skia.Rect.MakeWH(1500,900),BL('#0c0c0d'))
        for i,(n,G) in enumerate(F):
            im=skia.Image.fromarray(np.dstack([(np.repeat(G[...,None],3,2)*255).astype(np.uint8),np.full(G.shape,255,np.uint8)]).copy(),colorType=skia.kRGBA_8888_ColorType,copy=True); x=14+i*370; c.drawImageRect(im,skia.Rect.MakeXYWH(x,14,362,520),skia.SamplingOptions(skia.FilterMode.kLinear)); c.drawRect(skia.Rect.MakeXYWH(x,468,362,66),BL('#000000',.72)); skr(c,n,x+181,518,44,HV,'anton')
        c_=cv2.imread(f'{ROD}/link/cover_uden_kant.jpg'); h,w=c_.shape[:2]; J=c_[int(.345*h):int(.635*h),int(.10*w):int(.90*w)]; J=cv2.resize(J,None,fx=1480/J.shape[1],fy=1480/J.shape[1],interpolation=cv2.INTER_CUBIC); J=np.dstack([J[...,::-1],np.full(J.shape[:2],255,np.uint8)]); im=skia.Image.fromarray(J.copy(),colorType=skia.kRGBA_8888_ColorType,copy=True); hh=1480*J.shape[0]/J.shape[1]; c.save(); c.clipRect(skia.Rect.MakeXYWH(0,540,1500,360)); c.drawImage(im,10,718-hh/2); c.restore()
    return skilt(1500,900,g,3,.06)
# ------------------------------------------------------------------ lystavlen og DIN FART
def _dioder(G,farve,d=10,sluk=.018):
    """et raster af lysdioder: G = 0-1 pr. diode"""
    h,w=G.shape; k=_diode(d); O=np.kron(G,np.ones((d,d),f32))*np.tile(k,(h,w)); B=np.tile(k,(h,w))*sluk; return (O[...,None]*f32(farve)+B[...,None]).astype(f32)
@functools.lru_cache(4)
def _diode(d): y,x=np.mgrid[0:d,0:d].astype(f32)+.5; r=np.hypot(x-d/2,y-d/2)/(d/2); return np.clip((.82-r)*3.,0,1)**.8
@functools.lru_cache(40)
def tavletekst(linjer,w=124,h=46):
    S=skia.Surface(w*4,h*4); c=S.getCanvas(); c.clear(0xFF000000); n=len(linjer); st=h*4*.86/max(n,1) if n>1 else h*4*.72
    for i,l in enumerate(linjer): skr(c,l,w*2,(i+.5)*h*4/n+st*.36,st,HV,'overpass-800',maks=w*4*.94)
    g=cv2.resize(S.toarray()[...,0].astype(f32)/255,(w,h),interpolation=cv2.INTER_AREA); return np.clip(g*1.5-.2,0,1)
def lystavle(linjer,farve=(1.,.10,.07),st=4.5):
    G=tavletekst(tuple(linjer)) if linjer else np.zeros((46,124),f32); C=_dioder(G,f32(farve)*st); h,w=C.shape[:2]; P=np.zeros((h+60,w+60,3),f32)+.012; P[30:30+h,30:30+w]=C; return pyr((P,np.ones(P.shape[:2],f32)))
def smil(t,k,tal='06',hop_=0.):
    """DIN FART-tavlen: tal og et ansigt i lysdioder. k = 0 sur, 1 stort grin. Kun smilet er roedt"""
    n=64; y,x=np.mgrid[0:n,0:n].astype(f32); u=(x-31.5)/30; v=(y-31.5-hop_)/30; r=np.hypot(u,v); G=np.clip(1-abs(r-.94)/.075,0,1); aab=.10+.0*k; lk=.5+.5*math.cos(hop_)
    for s in (-1,1):
        e=np.hypot((u-s*.36)/.13,(v+.28)/(.20)); G=np.maximum(G,(e<1).astype(f32)) if k<.6 else np.maximum(G,((np.abs(np.hypot((u-s*.36)/.24,(v+.16)/.26)-1)<.26)&(v<-.16)).astype(f32))
    M=np.zeros_like(G); c=mix(-.42,.62,k); ym=.34-c*.10+c*.9*(.25-u*u); tyk=.075
    if k<.7: M=((np.abs(v-ym)<tyk)&(abs(u)<.52)).astype(f32)
    else: yb=.12+.66*np.sqrt(np.clip(1-(u/.60)**2,0,1))*A_(k,.6,1.); M=((v>.10)&(v<yb)&(abs(u)<.60)).astype(f32); M*=1-.0*M; T_=((v>.17)&(v<.27)&(abs(u)<.54)); M=np.where(T_,0,M); G=np.maximum(G,T_.astype(f32))
    d=9; A=_dioder(G,(1.9,1.9,1.9),d)+_dioder(M,(2.6,.10,.10),d,0.); return A
@functools.lru_cache(200)
def _dinfart(tal,kq,hq):
    def g(c): c.drawRRect(RR_(0,0,760,1060,40),BL(HV)); c.drawRRect(RR_(14,14,732,1032,30),BL(SO,1,10)); skr(c,'DIN FART',380,140,140,SO,maks=640); c.drawRRect(RR_(60,190,640,810,22),BL('#050506'))
    c,a=tegn(760,1060,g); c=c*slid(760,1060,7,.12)[...,None]*.55; F=smil(0,kq/20,hop_=hq/4); h=F.shape[0]; c[420:420+h,92:92+h]=F; G=tavletekst((tal,),60,24); D=_dioder(G,(1.9,1.9,1.9),9); c[200:200+D.shape[0],110:110+D.shape[1]]=D; return pyr((c.astype(f32),a))
def dinfart(tal,k,h=0.): return _dinfart(tal,int(round(k*20)),int(round(h*4)))
# ------------------------------------------------------------------ vejviseren med to arme
@functools.lru_cache(None)
def gaffel():
    def g(c):
        bund(c,900,620); p=skia.Path(); p.moveTo(450,590); p.lineTo(450,420); p.cubicTo(450,340,250,360,250,265); c.drawPath(p,BL(HV,1,40)); p=skia.Path(); p.moveTo(450,420); p.cubicTo(450,340,650,360,650,265); c.drawPath(p,BL(HV,1,40)); pil(c,250,235,1.5); pil(c,650,235,1.5); skr(c,'GØR NOGET',232,135,92,maks=390); skr(c,'STRESS',668,135,92,'#ff2a30',maks=330)
    return skilt(900,620,g,6)
@functools.lru_cache(None)
def service(navn,ikon):
    def g(c):
        bund(c,900,440); c.save(); c.translate(185,220); 
        if ikon=='hjerte': p=skia.Path(); p.moveTo(0,95); p.cubicTo(-150,-10,-110,-120,-40,-112); p.cubicTo(-10,-108,0,-80,0,-66); p.cubicTo(0,-80,10,-108,40,-112); p.cubicTo(110,-120,150,-10,0,95); c.drawPath(p,BL(RO))
        elif ikon=='plus': c.drawCircle(0,0,104,BL(RO)); c.drawLine(-56,0,56,0,BL(HV,1,24)); c.drawLine(0,-56,0,56,BL(HV,1,24))
        else: p=skia.Path(); p.addRRect(RR_(-112,-96,224,152,46)); p.moveTo(-60,40); p.lineTo(-74,112); p.lineTo(8,48); p.close(); c.drawPath(p,BL(RO)); [c.drawCircle(-54+54*i,-20,14,BL(HV)) for i in range(3)]
        c.restore(); skr(c,navn,340,290,200,just='v',maks=500)
    return skilt(900,440,g,len(navn)+20)
# ------------------------------------------------------------------ sedler paa ruden
@functools.lru_cache(None)
def seddelbil(v,farve=False):
    """sedlen gjort klar til filmen: tusindlappen er roed i den sort-hvide verden, og i scene H har de alle deres egen farve"""
    a=FA.til_np(SE.billede(v)).copy(); al=a[...,3:]; c=a[...,:3]/np.maximum(al,1e-3); g=c@f32((.3,.59,.11)); g=(np.clip((g-.15)/.80,0,1)**1.55)[...,None]; f=f32(FA.rgb({1000:'#e0121c',500:'#2a6fd6',200:'#25b04a',100:'#ffb010',50:'#8d4fe0'}[v]))
    lys=f*.25+(1-f*.25)*1.; k=np.where(g<.5,g*2*f*.92+.02,f*.92+(g*2-1)*(np.minimum(1,f*.5+.55)-f*.92)); k=k*.93+c*.07; a[...,:3]=np.clip(k,0,1)*al; im=FA.fra_np(np.clip(a,0,1)); return im
def sk_lag(fn):
    S=skia.Surface(W,H); c=S.getCanvas(); c.clear(0); fn(c); a=S.toarray(colorType=skia.kRGBA_8888_ColorType); al=a[...,3]; ys=np.flatnonzero(al.any(1)); 
    if len(ys)==0: return None
    xs=np.flatnonzero(al.any(0)); y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; a=a[y0:y1,x0:x1]; return LUT[a[...,:3]],a[...,3].astype(f32)/255,x0,y0
def paa(L,q,lys=1.,skygge=0.,a=1.):
    if q is None: return L
    c,al,x0,y0=q; h,w=al.shape
    if skygge: m=30; G=np.pad(al,m); G=LY.bloed(G,14); ya,xa=max(0,y0-m+10),max(0,x0-m+8); yb,xb=min(H,y0+h+m+10),min(W,x0+w+m+8); L[ya:yb,xa:xb]*=(1-skygge*a*G[ya-(y0-m+10):yb-(y0-m+10),xa-(x0-m+8):xb-(x0-m+8)])[...,None]
    k=(al*a)[...,None]; L[y0:y0+h,x0:x0+w]=L[y0:y0+h,x0:x0+w]*(1-k)+c*k*f32(lys); return L
class Klaebet:
    """en seddel, der blaeser ind og klasker paa ruden praecis til tiden t0, flagrer i kanten, og bliver skubbet vaek af viskeren"""
    def __init__(s,t0,x,y,b,rz,v=1000,fra=(-500,900),seed=0): s.t0,s.x,s.y,s.b,s.rz,s.v,s.fra,s.seed=t0,x,y,b,rz,v,fra,seed
    def tegn(s,c,t,th=None,op=True,farve=False):
        k=A_(t,s.t0-.16,s.t0)
        if k<=0: return
        x,y,b,rz=s.x,s.y,s.b,s.rz; f=(1-k); kw=dict(rx=0.,ry=0.,boej=.040+.016*math.sin(17*t+s.seed*2.1),fase=1.9*s.seed+1.1*math.sin(11*t+s.seed)+2.2*t,boelger=.9+.15*(s.seed%3),vrid=.10*math.sin(13*t+s.seed*1.7)+.06*(-1)**s.seed)
        if k<1: x+=s.fra[0]*f**1.4; y+=s.fra[1]*f**1.4; b*=1+.9*f; rz+=170*f; kw.update(rx=70*f,ry=-120*f,boej=.05)
        else: q=math.exp(-16*(t-s.t0)); b*=1+.05*q
        if th is not None:                                                            # viskeren tager den med
            vx,vy=x-PIV[0],y-PIV[1]; r=math.hypot(vx,vy); v0=math.degrees(math.atan2(-vy,-vx)); m=math.degrees(b*.34/r); fang=(th+m>v0) if op else (th-m<v0)
            if fang: v1=th+m if op else th-m; rz+=(v1-v0)*1.25; x=PIV[0]-r*math.cos(math.radians(v1)); y=PIV[1]-r*math.sin(math.radians(v1)); kw['boej']=.05
        if x<-500 or x>1600 or y<-500: return
        FA.buet(c,seddelbil(s.v),x,y,b*SE.BR.get(s.v,1.),bag=seddelbil(s.v),rz=rz,lys=(-.75,-.35,.60),amb=.34,n=(26,5),**kw)
