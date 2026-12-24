"""49,48-55,08: LIKE / FOELG / SKRIV kommer hans vej som staalplader, de sidste sedler, og loopet tilbage til foerste billede"""
from sc_d import *
MS=(880.,1085.,205.);PL=[(868.,O('o2',3)+.02),(1085.,O('o2',6)+.02),(1302.,O('o2',8)+.02)]
@functools.lru_cache(3)
def plade(i):
    """staalplade med roedt emaljeret ikon, ordet og en lille linje"""
    w,h=1300,390;m=form(w,h,lambda c:c.drawRoundRect(skia.Rect.MakeXYWH(8,8,w-16,h-16),60,60,P_(1.)));o,u=(('LIKE','hvis den ramte'),('FØLG','for mere'),('SKRIV','hvad du synes'))[i]
    def tx(c): skrift_i(c,o,400,222,200,'anton',midt=False,sp=5);skrift_i(c,u,406,318,74,'inter-600',midt=False)
    def ik(c):
        if i==0: c.drawPath(hjertesti(205,205,230),P_(1.))
        elif i==1: c.drawCircle(205,195,92,ST(1.,26));c.drawLine(155,195,255,195,ST(1.,28));c.drawLine(205,145,205,245,ST(1.,28))
        else:
            c.drawRoundRect(skia.Rect.MakeXYWH(105,110,200,150),44,44,P_(1.));q=skia.Path();q.moveTo(140,240);q.lineTo(132,312);q.lineTo(208,250);q.close();c.drawPath(q,P_(1.))
            for x in(158,205,252): c.drawCircle(x,185,14,P_(0.))
    T=metal(m,16,'staal',grav=form(w,h,tx),dybde=.8,seed=60+i);g=form(w,h,ik);e=cv2.GaussianBlur(g,(0,0),5);d=(cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5)+cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5))*.022;y,x=np.mgrid[0:h,0:w].astype(f32);gl=np.exp(-(((x-165)/60)**2+((y-140)/22)**2));R=f32((.60,.010,.010))*(1.-np.clip(d,-.6,.6))[...,None]+(gl*.35)[...,None];T.I=(T.I*(1-g[...,None])+R*g[...,None]).astype(f32);return T
@billede('slut')
def _():
    m=np.zeros((H,W),f32)
    for y,_ in PL: m=np.maximum(m,((np.abs(XX-330)<315)&(np.abs(YY-y)<96)).astype(f32))
    return kantpels(m,16.,.75,.03,.0045,seed=55,antal=.30)
skift('slut',49.60,.46,'fej',fra=(-200.,300.),til=(1300.,1300.),spred=110.,zoom=(1.,1.03))
UDE=(54.42,54.80)
def _ms(t): e=blod(d_(t,49.52,49.86));q=ind(d_(t,*UDE));r=sum(math.exp(-9*(t-a))*math.sin(30*(t-a)) for _,a in PL if t>a)*7;return MS[0]+(1-e)*640+q*1500+r,MS[1]+10*math.sin(t*2.2),90+3*math.sin(t*2.7),MS[2],.34
magnet(49.50,54.86,_ms,R=150.,kraft=.25,lag=5)
@over(49.60,54.86,0)
def _(L,t):
    q=ind(d_(t,*UDE));q1=ind(d_(t-1/30,*UDE))
    for i,(y,t0) in enumerate(PL):
        if t<t0-.34: continue
        k=d_(t,t0-.34,t0);e=k*k*(1.5-.5*k);k1=d_(t-1/30,t0-.34,t0);e1=k1*k1*(1.5-.5*k1);b=math.exp(-8*(t-t0))*math.sin(28*(t-t0)) if t>t0 else 0;pu=slag(t,SLAG,8.) if t>t0+.1 else 0;D=(-1150,-350),(-1150,120),(-1150,420);x=330+D[i][0]*(1-e)+9*b+q*1500+4*math.sin(t*2.7+i)*.5;laeg_ting(L,plade(i),x,y+D[i][1]*(1-e)+10*math.sin(t*2.2)*.5,632*(1+.018*pu),v=-22*(1-e)*(1 if i!=2 else -1)+1.4*b,z=.06+.45*(1-e),vel=(-D[i][0]*(e-e1)+(q-q1)*1500,0));glimt(L,x-250+470*((i*.37)%1),y-70,150,.7*math.exp(-6*(t-t0))*(t>=t0),0)
for _,q in PL: stoed(q,15,0.)
for q in(50.07,): lampe(q,q+.01,1.,1.)
# de sidste sedler og moenter: "La-Lacag they come my way"
TE=[O('o3',0)+.03,O('o3',0)+.30,O('o3',1)+.02,O('o3',2)+.02,O('o3',3)+.02,O('o3',4)+.02]
SE=[(790,790,-58,1000,430),(905,1400,64,500,420),(690,1490,98,200,400),(960,770,-100,1000,430),(560,1500,120,100,390),(820,1520,75,1000,440)]
@over(52.60,54.86,-1)
def _(L,t):
    q=ind(d_(t,*UDE))
    def fn(c):
        for i,((x,y,rz,v,b),t0) in enumerate(zip(SE,TE)):
            if t<t0-.42: continue
            k=d_(t,t0-.42,t0);e=k*k*(1.5-.5*k);sg=(-1,1)[i%2];w=math.atan2(y-MS[1],x-MS[0])+.6*(1-e)*sg;D=1400*(1-e);fl=6*math.sin(t*8+i);seddel.en(c,x+math.cos(w)*D+q*1500,y+math.sin(w)*D,b*(1+.35*(1-e)),v,rx=22+fl+260*(1-e)*sg,ry=18+fl+300*(1-e),rz=rz+130*(1-e)*sg,boej=.055+.03*math.sin(t*7+i),fase=i+t*6,n=(16,4),amb=.74)
    skialag(L,fn,z=.12,lys=1.10,skyg=.85)
for q in TE[::2]: stoed(q,9)
@liv('slut')
def _(X,t):
    if t<49.6: return
    ringe(X,t,560.,1085.,[a for _,a in PL],2300.,130.,70.,100.)
