from film import *
from scB import _draaber
# ---------- faelles smaating
class Tusch:
    """krog: ord skrevet med pen eller tusch oven paa en flade, fra venstre mod hoejre. ord = [(tekst,tid,x,y,st,skrift,farve,varighed,just,rot)]"""
    def __init__(s,F,L,ru=None):
        s.L=[]; s.ru=ru; k=F.k
        for q in L:
            tx,t0,x,y,st,fn,fa,du=q[:8]; just=q[8] if len(q)>8 else -1; rot=q[9] if len(q)>9 else 0.
            def f(c): c.translate(x-F.x0,y-F.y0); c.rotate(rot); skriv(c,tx,0,0,fn,st,pn((1,1,1)),just)
            a=lav(F.x1-F.x0,F.y1-F.y0,f,k)[...,3]; a=a[:F.h,:F.w]; ys,xs=np.where(a>.02)
            if len(ys): z=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); u=np.linspace(0,1,z[1].stop-z[1].start)[None]; s.L.append((t0,du,a[z],z,np.array(fa,f32),u,xs.min()/k+F.x0,xs.max()/k+F.x0,ys.max()/k+F.y0))
    def til(s,t):
        def f(alb,n,ru,emi):
            for t0,du,a,z,fa,u,_,_,_ in s.L:
                p=kl((t-t0+.03)/max(du,1e-3))
                if p>0: m=(a*np.clip((p*1.15-u)/.12,0,1))[...,None]; alb[z]=alb[z]*(1-m*.94)+fa*m*.94
        return f
def pen_ved(L,t,hvile=(1400,1500)):
    """hvor pennens spids er: foelger det ord, der bliver skrevet"""
    p=hvile
    for i,(t0,du,_,_,_,_,x0,x1,y) in enumerate(L):
        if t>=t0-.03: k=kl((t-t0+.03)/max(du,1e-3)); p=(ln(x0,x1,k),y-26-34*abs(math.sin(k*pi*3.2)))
        else:
            if i: q=L[i-1]; e=eio(kl((t-q[0]-q[1])/max(.05,t0-q[0]-q[1]))); p=(ln(q[7],x0,e),ln(q[8]-20,y-30,e)-60*math.sin(pi*e))
            break
    return p
@mem(4)
def rulle(v=500,px=74):
    """en seddel rullet til et roer: det midterste af sedlen lagt om en cylinder"""
    im=skialin(SE.billede(v)); h=int(px*5.6); a=cv2.resize(im,(int(h*im.shape[1]/im.shape[0]),h),interpolation=cv2.INTER_AREA); u=np.linspace(-1,1,px); x0=a.shape[1]*.44; X=(x0+np.arcsin(u*.999)*px/2).astype(f32); X=np.repeat(X[None],h,0); Y=np.repeat(np.arange(h,dtype=f32)[:,None],px,1); q=cv2.remap(a,X,Y,cv2.INTER_LINEAR); q[...,3]=1; e=(np.abs(Y-0)<1.5*px/74); k=int(px*.62); q[:,k:k+max(1,px//40)]=q[:,k:k+max(1,px//40)]*.6; q[...,3]=1
    m=np.zeros((h+px//3,px,4),f32); m[px//6:px//6+h]=q; yy,xx=np.mgrid[0:px//3,0:px]; el=((xx-px/2+.5)/(px/2))**2+((yy-px/6)/(px/6))**2; top=(el<1); m[:px//3][top]=(.05,.045,.05,1); ring=(el<1)&(((xx-px/2+.5)/(px/2*.84))**2+((yy-px/6)/(px/6*.70))**2>1); m[:px//3][ring]=(.62,.60,.70,1); bund=m[-px//3:]; el2=((xx-px/2+.5)/(px/2))**2; r=px/40./2; z=np.sqrt(np.clip(r*r-((np.arange(px)-px/2+.5)/40.)**2,0,None)); Z=np.repeat((z+r)[None],m.shape[0],0).astype(f32); return papir(m,40,Z,.02)
# ---------- 16: pillerne virker ikke
@mem(1)
def _f16():
    F=bordF(oy=400,ox=4200); plet(F,820,980,125,.3,9); Skrift(F,[[('JEG',o('piller')),('VED',o('piller',1)),('DE',o('piller',2))],[('PILLER',o('piller',3),'blod')],[('SLET',o('piller',4)),('IKKE',o('piller',5),'guld')],[('KAN',o('piller',6)),('BRUGES',o('piller',7))]],y=95,b=940,maxs=230,mel=.15); return F
@mem(1)
def _piller():
    r=np.random.default_rng(16); L=[]
    for i in range(26): a=math.radians(r.uniform(-34,30)); d=r.uniform(240,820)*(.55+.45*r.random()); L.append((['pille_a','pille_b','pille_c'][i%3],r.uniform(0,.42),a,d,r.uniform(0,360),r.uniform(.8,1.5)))
    return L
@scene(26.20,daek,.34,T='lampe',sk=4.1,rot=(-8,14),fra=(1.1,-1.3),til=(-1.0,1.4))
def s16(t):
    t0=o('piller',3); B=Sc(t,kam(t,1.02+.04*kl((t-26.2)/2),540,960,.8,5*puls(t,t0,.08)),lamp(t,x=540,y=950,styrke=2.35)); B.flade(_f16()); ud=kl((t-27.86)/.50); s=rul(t,1.); gx,gy,gr=glid(t,26.24,.40,(-560,1850,20),(212,1340,64),lambda k:tilb(k,.9)); vip=ud3(kl((t-t0+.12)/.16)); gr=ln(gr-38,gr+20,vip)
    for n,dt,a,d,rr,g in _piller():
        q=(t-t0-dt)/.55
        if q<=0: continue
        e=1-(1-kl(q))**2.4; x,y=gx+150+math.cos(a)*d*e,gy-20+math.sin(a)*d*e+40; sl=34*g*(math.sin(2*pi*t/(4*SLAG)+.6)-math.sin(2*pi*(t0+dt)/(4*SLAG)+.6))*kl(q-.6); x+=sl+ud**2.4*1500*g; rul_=rr+(1-e)*420+sl*3.0+ud**2*900; v=(1-kl(q))**1.4*d*2.4/.55*.5/FPS*2; vx=ud**1.4*2.4*1500*g/.50/FPS*.55; B.saet(n,x,y,.62,rul_,0,blur=(v*math.cos(a)+vx,v*math.sin(a)) if v+vx>7 else None)
    B.saet('pilleglas',gx+ud**3*60,gy,.96,gr+3*s)
    if t>26.55: lx,ly,lr=glid(t,t0-.10,.45,(gx+120,gy-200,0),(870,1660,200)); B.saet('laag',lx+ud**2.2*900,ly,.95,lr+ud*300,0)
    return B.lys()
# ---------- 17: sne
@mem(1)
def _f17():
    F=bordF(oy=1700,ox=4300); Skrift(F,[[('GIV',o('sne')),('MIG',o('sne',1)),('LIDT',o('sne',2))]],y=100,b=900,maxs=170); Skrift(F,[[('JEG',o('sne',4)),('KAN',o('sne',5)),("SNUS'",o('sne',6),'gin')]],y=655,b=930,maxs=190); return F
@mem(1)
def _sne17(): return snelag(_f17(),4,[(90,560),(650,850)])
@mem(1)
def _ord17(): return Hoejt(_f17(),[[('SNE',o('sne',3))]],y=262,b=900,maxs=345,af=6,hoej=17,skraa=34,ujaevn=.30,vokse=.16,farve=(.80,.85,.94))
class Stribe:
    """krog: en stribe sne, der bliver suget op fra venstre"""
    def __init__(s,F,y=1300,x0=120,x1=960,b=40):
        X,Y=F.felt(); n=stoej(512,88,5,5)[(Y*1.4).astype(int)%512,(X*.8).astype(int)%512]; s.X=X; d=b*(1+.7*(n-.5))-np.abs(Y-y-14*np.sin(X*.006)); s.a=np.clip(d/7,0,1)*np.clip((X-x0)/20,0,1)*np.clip((x1-X)/20,0,1); h=16*np.sqrt(np.clip(d/b,0,1))+(n-.5)*7; h=cv2.GaussianBlur((h*s.a).astype(f32),(0,0),1.6*F.k); s.gy,s.gx=np.gradient(h*F.k)
    def til(s,x):
        def f(alb,n,ru,emi): m=np.clip((s.X-x)/14,0,1)*1.; a=(s.a*m)[...,None]; alb[:]=alb*(1-a)+np.array([.80,.84,.93],f32)*a; n[...,0]-=s.gx*m; n[...,1]-=s.gy*m; ru[:]=ru*(1-a[...,0])+.9*a[...,0]
        return f
@mem(1)
def _str17(): return Stribe(_f17())
@scene(28.37,snefog,.46)
def s17(t):
    ts=o('sne',6); k=eio(kl((t-ts+.04)/.86)); x=ln(120,1020,k); B=Sc(t,kam(t,1.02+.04*kl((t-28.4)/2.1),540,960,-.6),lamp(t,x=540,y=700,styrke=1.65)); B.l.kold=(.22,.40,.72); B.flade(_f17()); B.krog+=[_sne17()(.10+.62*ud3(kl((t-28.3)/1.3))),_ord17().til(t),_str17().til(x if t>ts-.04 else 60)]; dx,_=rulx(t,6)
    B.saet('snemand',835+dx*.5,1590,.62*(1 if SK>0 else 1),8+3*math.sin(2*pi*t/(2*SLAG)))
    if t>ts-.34: q=glid(t,ts-.34,.30,(-260,1750,-60),(120,1300,-38)); rx,ry,rr=(q if t<ts-.04 else (x,1300+14*math.sin(x*.006),-38+4*math.sin(t*40)*(k<1))); a=math.radians(rr); L=205; ry+=4*math.sin(t*46)*(0<k<1); B.saet(rulle(),rx-math.sin(a)*L*-1*1.0*.0+math.sin(-a)*L*-1,ry+math.cos(a)*L,1.0,rr,26.)
    snefald(B,t,46,.95,1); I=B.lys()
    if 0<k<1: I=_draaber(I,B,[(x+30*math.cos(i*1.9+t*30)+26,1300+26*math.sin(i*2.7+t*37),x+10,1300,5,.8) for i in range(7)],(.62,.66,.75))
    return I
# ---------- 18: fingeren i posen
PX,PY,PB,PH_=540,1010,560,640
@mem(1)
def _pose():
    """lynlåspose af plast: foran (blank film) og bagved (moerkere), med sne i bunden"""
    w,h=PB,PH_; s=.7 if SK<.7 else 1.
    H_,W_=int(h*s),int(w*s); X,Y=np.meshgrid(np.arange(W_)/s,np.arange(H_)/s); q=_glid(H_,W_,30*s,18,1.)*.5+_glid(H_,W_,11*s,19,1.)*.22; u=X*.9+Y*.35; fold=np.sin(u*.022+q*1.7); z=(.32*fold+.22*q).astype(f32); gy,gx=np.gradient(z*40*s); hi=np.clip((np.abs(gx*.9+gy*.55)-.16)/.32,0,1)**2; kant=np.minimum.reduce([X,w-X,h-Y]); ka=np.exp(-((kant-9)/5)**2)
    n=stoej(512,120,5,5)[(Y*.7).astype(int)%512,(X*.7).astype(int)%512]; r=np.random.default_rng(8).random((H_,W_)); y0=h*.50+70*(X/w-.5)**2*4*-1+60*(n-.5)*2+30*np.sin(X*.012); sn=np.clip((Y-y0)/10,0,1)*np.clip((kant-14)/8,0,1)
    al=np.clip(.10+.62*hi+.50*ka,0,.95); rgb=np.ones((H_,W_,3),f32)*np.array([.86,.90,.95]); film=np.dstack([rgb,al]).astype(f32)
    def lyn(c): c.drawRect(skia.Rect.MakeXYWH(0,46,w,16),pn((.10,.35,.80),.9)); c.drawRect(skia.Rect.MakeXYWH(0,72,w,12),pn((.75,.85,.95),.75)); c.drawRect(skia.Rect.MakeXYWH(0,0,w,46),pn((1,1,1),.20))
    L=lav(w,h,lyn,s); L=cv2.resize(L,(W_,H_)); film[...,:3]=film[...,:3]*(1-L[...,3:])+L[...,:3]*L[...,3:]; film[...,3]=np.maximum(film[...,3],L[...,3]); bag=np.dstack([np.ones((H_,W_,3),f32)*np.array([.55,.60,.66]),np.full((H_,W_),.26,f32)+.35*ka]).astype(f32); sne=np.dstack([np.ones((H_,W_,3),f32)*np.array([.95,.97,1.])*(.90+.10*r[...,None]),sn]).astype(f32); zs=(.9*np.sqrt(np.clip(np.clip((Y-y0)/130,0,1)*np.clip((kant-10)/60,0,1),0,1))+.10*(n-.5)*3+.03*r).astype(f32); f=lambda im,z_,t_:papir(im,40*s,z_,t_); return f(bag,z*.3,.02),f(sne,zs,.05),f(film,z,.9),s
@mem(1)
def _f18():
    F=bordF(oy=1200,ox=5300); Skrift(F,[[('JEG',o('posen')),('STIKKER',o('posen',1))],[('FINGEREN',o('posen',2),'guld')],[('I',o('posen',3)),('POSEN',o('posen',4),'gin')]],y=105,b=940,maxs=230,mel=.15); return F
@scene(30.52,zoomind,.36,x=835,y=1500,z=4.5)
def s18(t):
    t0=o('posen',4); B=Sc(t,kam(t,1.02+.04*kl((t-30.5)/2.1),540,960,.8,8*puls(t,t0,.08)),lamp(t,x=560,y=900,styrke=2.0)); B.l.kold=(.20,.38,.68); B.flade(_f18()); bag,sne,film,s=_pose(); dx,_=rulx(t,6); g=lambda q:(400+dx*.6-16*puls(q,t0,.14),1200,90-2+1.4*math.sin(2*pi*q/(4*SLAG))+2.4*math.sin((q-t0)*30)*puls(q,t0,.12)); px,py,pr=g(t); kl_=1.06*(1+.02*puls(t,t0,.12)); sk=.72*44/ting('peger').ppc
    p1=tilb((t-o('posen',1)+.12)/.42,.8); p2=eio(kl((t-t0+.13)/.15)); e=(t>t0+.1)*kl((t-t0-.1)/.3); tip=ln(ln(1560,810,p1),300,p2)+12*math.sin(t*8)*(1-p2)*(t>31.0)+26*math.sin(2*pi*(t-t0)/(2*SLAG))*e; ty=1190+14*math.sin(t*5.1)*(1-p2)+24*math.cos(2*pi*(t-t0)/(2*SLAG))*e; rr=-90+4*math.sin(t*3.1)*(1-p2)+4*math.sin(2*pi*(t-t0)/(2*SLAG)+1)*e; a=math.radians(rr); L=700*.72; x,y=tip-math.sin(a)*L,ty+math.cos(a)*L; bl=(-120,0) if 0<p2<1 else (-60,0) if 0<p1<.9 and t<o('posen',1)+.25 else None
    B.saet(bag,px,py,kl_/s,pr,2.,skygge=.35); B.saet('peger',x,y,sk,rr,34.,blur=bl); B.saet(sne,px,py,kl_/s,pr,8.,skygge=.0); B.saet(film,px,py,kl_/s,pr,40.,skygge=.30)
    I=B.lys(); return _draaber(I,B,spray(t,t0,650,1190,30,(200,1200),.45,0,70,18,(5,12),.012,300),(.80,.84,.92),.8)
# ---------- 19: sikke et sus
@mem(1)
def _f19():
    F=bordF(kant=True,oy=120); Skrift(F,[[('JEG',o('sus')),('TÆNKER,',o('sus',1))],[('"SIKKE',o('sus',2)),('ET',o('sus',3))],[('SUS"',o('sus',4),'gin',.13)]],y=130,b=960,maxs=440,mel=.13); return F
BLAES=[(lambda:seddel(1000,1),32.95,240,1180,-10,.74),(lambda:seddel(500,2),33.10,820,1240,22,.74),(lambda:_ark(),33.05,300,1500,8,.34),(lambda:seddel(1000,4),33.35,760,1560,-26,.74),(lambda:seddel(100,3),33.55,330,1330,30,.74),(lambda:_kopi(2),33.75,760,1400,12,.42),(lambda:moent(20,220),33.92,250,1640,0,.62),(lambda:seddel(1000,0),33.95,800,1690,14,.74)]
@scene(32.73,lyn,.28,farve=(.60,.80,1.25),styrke=3.0)
def s19(t):
    f=.35+.65*eio(kl((t-32.9)/1.0)); ts=o('sus',4); ry=5*f+9*puls(t,ts,.12); B=Sc(t,kam(t,.80+.02*f,540,975,1.6*math.sin(t*5.1)*f,ry,.012),lamp(t,ax=420*f+150,ay=130,per=4,styrke=3.0,h=1050)); B.flade(_f19()); sp=lambda q:120*(q-32.7)+430*max(0,q-33.0)**1.7; B.saet('rat',540,1475,.56,sp(t))
    for T,t0,x,y,r,s in BLAES:
        d=max(0,t-t0); T_=T(); sk_=s/(1 if not hasattr(T_,'sk0') else T_.sk0); 
        if d>.75: continue
        z=260*math.sin(min(1,d*2.2)*pi/2); X,Y=x+140*d*math.sin(x),y+2600*d*d+90*d; ro_=r+260*d*(-1)**int(x); fl=6*math.sin(t*34+x)*(d<=0)*f; B.saet(T_,X,Y,sk_,ro_+fl,z+abs(fl)*2,blur=None if d<=0 else (0,min(90,5200*d/FPS*.6)))
    off=(0,620*(t-32.7)+1500*max(0,t-32.9)**1.5); return vid(B,ax=-7*f+2.0*math.sin(t*9)*f,ay=rul(t,4)+2.4*math.sin(t*11.3)*f,fart_=1.15*f,off=off,hv=dict(uro=1.0+.25*f))
from scB import _ark
from scA import _kopi
# ---------- 20: myggen
@mem(1)
def _f20():
    F=bordF(oy=300,ox=6100); Skrift(F,[[('SOM',o('myg')),('MYGGEN',o('myg',1),'guld')],[('JEG',o('myg',2)),('KLAR',o('myg',3)),('TIL',o('myg',4))],[('AT',o('myg',5)),('STIKKE',o('myg',6),'blod')],[('I',o('myg',7)),('DE',o('myg',8)),('HOES',o('myg',9),'blod')]],y=95,b=940,maxs=185,mel=.17); return F
def _mygsti(t):
    """myggens bane: (x,y,z,rot)"""
    P=[(34.60,-160,1500,700),(35.00,820,1010,620),(35.33,300,1280,560),(35.62,880,1420,520),(35.86,520,1050,360),(36.05,452,1412,0)]
    if t>=P[-1][0]: return (*P[-1][1:3],0.,-18)
    for a,b in zip(P,P[1:]):
        if a[0]<=t<=b[0]:
            i=P.index(a); p0=P[max(0,i-1)]; p3=P[min(len(P)-1,i+2)]; u=(t-a[0])/(b[0]-a[0]); q=[.5*((2*a[j])+(-p0[j]+b[j])*u+(2*p0[j]-5*a[j]+4*b[j]-p3[j])*u*u+(-p0[j]+3*a[j]-3*b[j]+p3[j])*u**3) for j in (1,2,3)]; return (q[0]+14*math.sin(t*61),q[1]+14*math.cos(t*53),max(0,q[2]),0)
    return (*P[0][1:4],0)
@scene(34.74,svirp,.24,dx=-1,dy=.08)
def s20(t):
    t0=o('myg',6); B=Sc(t,kam(t,1.02+.05*kl((t-34.7)/2.3),540,960,-.8,3*puls(t,t0,.1)),lamp(t,x=560,y=950,styrke=2.2)); B.flade(_f20()); dx=lambda q:rulx(q,5)[0]; ryk=puls(t,t0+.03,.10); B.ind(haand('ryg'),lambda q:(lambda a:(a[0]+dx(q)+10*math.sin(q*55)*puls(q,t0+.03,.12),a[1]+5*math.sin(2*pi*q/(4*SLAG)),a[2]))(glid(q,34.80,.55,(560,2900,2),(560,1980,-6),ud5)),sk=1.30)
    x,y,z,r=_mygsti(t); a=_mygsti(t-.012); b=_mygsti(t+.012); vx,vy=b[0]-a[0],b[1]-a[1]
    if z>0 and math.hypot(vx,vy)>1: r=math.degrees(math.atan2(vx,-vy))
    if t>=t0: r=-18+3*math.sin(t*20)*(t<t0+.3); y+=dx(t)*0
    B.saet('myg',x+(dx(t) if t>=t0 else 0),y,.62,r,z,blur=(vx*.8,vy*.8) if math.hypot(vx,vy)*B.kam.z>8 else None,skygge=.9); I=B.lys(); L=[]
    for i in range(46):                                                                        # den prikkede bane efter myggen
        q=t-i*.022-.03; q=round(q/.022)*.022
        if 34.6<q<min(t,t0): X,Y,Z,_=_mygsti(q); L.append((X,Y-Z*.0,X+.5,Y-Z*.0,8,(1-i/46)*.8))
    return straaler(I,B,L,(1.,.86,.55),.9)
# ---------- 21: stik, stik, stik
@mem(1)
def _hud():
    """hud taet paa: porer, fine furer, haar"""
    F=Flade(-70,-80,1150,2000); X,Y=F.felt(); n1=stoej(1024,160,5,4); n2=stoej(1024,161,6,30); s=lambda n,k,a=0:cv2.remap(n,np.mod(X*k+a,1024).astype(f32),np.mod(Y*k+a*.7,1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); q=s(n1,.8); m=s(n2,1.1,300); F.alb[:]=np.array([.60,.285,.165],f32)*(.86+.28*q[...,None])*np.stack([np.ones_like(q),.92+.16*q,.90+.2*q],2)*(.94+.12*m[...,None])
    from scipy.spatial import cKDTree
    r=np.random.default_rng(21); P=r.uniform((-90,-100),(1170,2020),(12500,2)); k=F.k; sm_=.5; g=np.meshgrid((np.arange(int(F.w*sm_))+.5)/k/sm_+F.x0,(np.arange(int(F.h*sm_))+.5)/k/sm_+F.y0); d,_=cKDTree(P).query(np.stack([g[0].ravel(),g[1].ravel()],1),k=2,workers=2); e=(d[:,1]-d[:,0]).reshape(g[0].shape).astype(f32); d0=d[:,0].reshape(g[0].shape).astype(f32); h=-1.5*np.exp(-(e/2.6)**2)-1.0*np.exp(-(d0/2.2)**2); h=cv2.resize(h,(F.w,F.h),interpolation=cv2.INTER_CUBIC)+5.*(q-.5)+2.2*(m-.5); h=cv2.GaussianBlur(h.astype(f32),(0,0),1.1*k); gy,gx=np.gradient(h*k); F.n[...,0]=-gx*.75; F.n[...,1]=-gy*.75; F.alb*=(1-.10*np.exp(-(cv2.resize(e,(F.w,F.h))/2.6)**2))[...,None]; F.ru[:]=.50+.1*q
    def haar(c):
        for i in range(70):
            x,y=r.uniform(-40,1120),r.uniform(-40,1960); a=math.radians(r.uniform(40,80)); L=r.uniform(50,120); p=skia.Path(); p.moveTo(x,y); p.quadTo(x+math.cos(a)*L*.5+14,y+math.sin(a)*L*.5,x+math.cos(a+.35)*L,y+math.sin(a+.35)*L); c.drawPath(p,pn((1,1,1),.75,2.2))
    a=lav(F.x1-F.x0,F.y1-F.y0,lambda c:(c.translate(-F.x0,-F.y0),haar(c)),k)[...,3][:F.h,:F.w]; F.alb*=(1-.72*a)[...,None]; return F
STK=((o('stik3'),388,430,300),(o('stik3',1),678,770,300),(o('stik3',2),420,1130,330))
@mem(1)
def _ord21(): F=_hud(); return [Hoejt(F,[[('STIK,' if i<2 else 'STIK',t0)]],x=x,y=y-130,b=620,maxs=255,af=3,hoej=17,skraa=40,farve=(.74,.085,.06),ru=.30,halo=(.70,.15,.10),hr=54,vokse=.13,bloed=True,rot=(-5,4,-3)[i]) for i,(t0,x,y,_) in enumerate(STK)]
@mem(1)
def _tus21(): return Tusch(_hud(),[('i',o('stik3',3),96,1500,216,'permanent-marker-400',lin((.03,.07,.30)),.12),('de',o('stik3',4),206,1500,216,'permanent-marker-400',lin((.03,.07,.30)),.16),('hoes',o('stik3',5),500,1500,216,'permanent-marker-400',lin((.45,.02,.06)),.30)])
@scene(37.06,zoomind,.34,x=452,y=1412,z=6.)
def s21(t):
    B=Sc(t,kam(t,1.03+.05*kl((t-37.1)/2.1),540,960,1.2,sum(8*puls(t,q[0],.07) for q in STK)),lamp(t,x=430,y=720,h=820,styrke=2.5)); B.l.fald=1.6; B.flade(_hud()); B.krog+=[w.til(t) for w in _ord21()]+[_tus21().til(t)]; P=[(36.9,650,1400)]+[(q[0],q[1]+(60 if i<2 else 40),q[2]-150) for i,q in enumerate(STK)]+[(37.95,1300,300)]; x,y,z,r=P[0][1],P[0][2],0,180
    for a,b in zip(P,P[1:]):
        if a[0]<=t<b[0] or (b is P[-1] and t>=b[0]):
            d=b[0]-a[0]; h=.10 if b is not P[-1] else .18; u=eio(kl((t-a[0]-h)/max(.05,d-h))); x,y=ln(a[1],b[1],u),ln(a[2],b[2],u)-60*math.sin(pi*u); z=330*math.sin(pi*u) if b is not P[-1] else 900*u; r=math.degrees(math.atan2(b[1]-a[1],-(b[2]-a[2])))*min(1,u*4) if u>0 else ln(180,170,0)
            if u>0 and u<1: r=math.degrees(math.atan2(b[1]-a[1],-(b[2]-a[2]+1e-3)))
            elif u<=0: r=180
    if t<38.1: B.saet('myg',x,y-90 if z==0 else y,.80,r,z,skygge=1.)
    I=B.lys(); L=[]
    for t0,X,Y,_ in STK: L+=spray(t,t0,X,Y,14,(200,900),.30,None,180,int(t0*100),(4,8),.016)
    return _draaber(I,B,L,(.62,.05,.04))
# ---------- 22: journalen
JW,JH=940,1430
@mem(1)
def _journal():
    s=.62 if SK<.7 else 1.
    def f(c):
        c.clear(skia.Color(247,246,240)); g=pn((.30,.42,.50),.85,2.4); c.drawRect(skia.Rect.MakeXYWH(0,0,JW,14),pn((.05,.38,.50))); skriv(c,'JOURNAL',54,104,'inter-900',62,pn((.05,.30,.42)),-1); skriv(c,'NATVAGTEN',JW-54,78,'inter-600',26,pn((.25,.33,.38)),1); skriv(c,'kl. 03.00',JW-54,112,'inter-600',26,pn((.25,.33,.38)),1); c.drawLine(54,138,JW-54,138,g)
        for i in range(4): c.drawLine(54,420+i*252,JW-54,420+i*252,pn((.30,.42,.50),.45,2))
        for i,(x,q) in enumerate(((54,'Henvendelse'),)): skriv(c,q,x,182,'inter-600',27,pn((.35,.43,.48)),-1)
        c.drawRect(skia.Rect.MakeXYWH(54,1200,JW-108,170),pn((.30,.42,.50),.6,2.4)); skriv(c,'Medicin',72,1236,'inter-600',26,pn((.35,.43,.48)),-1); skriv(c,'2 glas vand og en ske',74,1322,'caveat-700',76,pn((.06,.12,.40),.88),-1)
    H_,W_=int(JH*s),int(JW*s); X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(-1,1,H_)); T=tegnting(JW,JH,f,s,40,(1.0*np.clip(X+Y-1.25,0,1)**1.6*2.2+_glid(H_,W_,80*s,22,.05)).astype(f32),.05); T.s=s; return T
@mem(1)
def _ink22(): b=lin((.05,.10,.44)); f='caveat-700'; return Blaek(JW,JH,_journal().s,[('Jeg beder',o('dok'),62,396,262,f,b,.44),('doktoren',o('dok',2),62,646,270,f,b,.46),("stil'",o('dok',3),66,896,262,f,b,.20),('DIAGNOSE',o('dok',4),58,1112,150,'permanent-marker-400',lin((.70,.03,.05)),.46)])
@mem(1)
def _f22(): return bordF(oy=900,ox=6900)
def _penj(t,x0,y0,s,r):
    """pennen foelger skriften paa papiret (blad med midte x0,y0)"""
    L=_ink22().L; sj=_journal().s; Q=[(q[0],q[1],None,None,None,None,q[3][2]/sj,q[3][3]/sj,q[3][1]/sj) for q in L]; x,y=pen_ved(Q,t); a=math.radians(r); u,v=(x-JW/2)*s,(y-JH/2)*s; return x0+u*math.cos(a)-v*math.sin(a),y0+u*math.sin(a)+v*math.cos(a)
@scene(39.25,daek,.34,T=lambda t:medalb(_journal(),_journal().alb),sk=lambda t:2.45/_journal().s,rot=(9,-5),fra=(-1.9,.3),til=(1.9,-.3))
def s22(t):
    B=Sc(t,kam(t,1.02+.04*kl((t-39.3)/2.2),540,960,-.8,7*puls(t,o('dok',4),.09)),lamp(t,x=560,y=860,styrke=1.75)); B.flade(_f22()); dx,_=rulx(t,6); r=-1.6; x0,y0=512+dx,985; B.saet('clip',x0+10,y0+28,1.42*26/ting('clip').ppc,r); T=_journal(); B.saet(medalb(T,_ink22().paa(T.alb,t)),x0,y0,1/T.s,r,16.); bp=1+.02*puls(t%SLAG,0,.1); B.saet('stetoskop',850+dx*1.4,1640+6*math.sin(t*2),.90*bp,14,flip=True); px,py=_penj(t,x0,y0,1.,r)
    if t<41.40: a=math.radians(28+5*math.sin(t*9)); L=455*.90; k=ind3((t-41.2)/.2); B.saet('pen',px+math.sin(a)*L+k*900,py-math.cos(a)*L-k*600,.90,math.degrees(a)+180-180,34.)
    return B.lys()
# ---------- 23: en mindre psykose
@mem(1)
def _recept():
    s=.62 if SK<.7 else 1.
    def f(c):
        c.clear(skia.Color(248,246,238)); c.drawRect(skia.Rect.MakeXYWH(0,0,JW,14),pn((.05,.38,.50))); skriv(c,'UDTALELSE',54,96,'inter-900',52,pn((.05,.30,.42)),-1); skriv(c,'side 2',JW-54,92,'inter-600',26,pn((.25,.33,.38)),1); c.drawLine(54,126,JW-54,126,pn((.30,.42,.50),.85,2.4))
        for i in range(9): c.drawLine(54,330+i*128,JW-54,330+i*128,pn((.30,.42,.50),.35,2))
        skriv(c,'Dr. Bølge',JW-70,1370,'reenie',92,pn((.05,.08,.30),.9),1)
    H_,W_=int(JH*s),int(JW*s); X,Y=np.meshgrid(np.linspace(-1,1,W_),np.linspace(-1,1,H_)); T=tegnting(JW,JH,f,s,40,(1.2*np.clip(-X+Y-1.3,0,1)**1.6*2.2+_glid(H_,W_,80*s,23,.05)).astype(f32),.05); T.s=s; return T
@mem(1)
def _ink23(): b=lin((.05,.10,.44)); f='caveat-700'; return Blaek(JW,JH,_recept().s,[('Han siger,',o('psyk'),60,306,220,f,b,.34),('"du har',o('psyk',2),60,520,220,f,b,.30),('nok en',o('psyk',4),60,730,220,f,b,.30),('mindre',o('psyk',6)-.05,622,728,90,f,b,.10)])
@mem(2)
def _stemp(del_):
    """det kaempestore PSYKOSE-stempel: slidt roedt tryk, skraat hen over hele arket"""
    s=.62 if SK<.7 else 1.; w,h=1240,560
    def f(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(26,26,w-52,h-52),34,34,pn((1,1,1),1,24)); q,b=sti('PSYKOSE','archivo-900',250,0); m=skia.Matrix(); k=(w-130)/b; m.setScale(k,k*1.28); q.transform(m); bb=q.getBounds(); c.translate(w/2-(bb.left()+bb.right())/2,h/2-(bb.top()+bb.bottom())/2); c.drawPath(q,pn((1,1,1)))
    a=lav(w,h,f,s)[...,3]; H_,W_=a.shape; X,Y=np.meshgrid(np.arange(W_)/s,np.arange(H_)/s); n=stoej(512,231,6,8)[(Y*.55).astype(int)%512,(X*.55).astype(int)%512]; r=cv2.GaussianBlur(np.random.default_rng(3).random((H_,W_)).astype(f32),(0,0),1.1); a=a*np.clip((n+.45*(r-.5)*6-.20)/.14,0,1)*.94; im=np.dstack([np.ones((H_,W_,3),f32)*np.array([.80,.03,.05]),a]).astype(f32); T=papir(im,40*s,None,.01,skygge=0.); T.s=s; return T
@scene(41.48,bladvend,.38)
def s23(t):
    t0=o('psyk',7); st=puls(t,t0,.13); B=Sc(t,kam(t,1.02+.03*kl((t-41.5)/1.4)+.10*ud3(kl((t-t0)/.10))*0+.045*puls(t,t0,.2),540,960,.8+1.4*puls(t,t0,.16)*math.sin(t*50),26*puls(t,t0,.12)),lamp(t,x=560,y=860,styrke=1.75)); B.flade(_f22()); dx,_=rulx(t,6); x0,y0=512+dx,985; B.saet('clip',x0+10,y0+28,1.42*26/ting('clip').ppc,-1.6); T=_recept(); B.saet(medalb(T,_ink23().paa(T.alb,t)),x0,y0,1/T.s,-1.6,16.); B.saet('stetoskop',850+dx*1.4,1640,.90,14,flip=True)
    if t>=t0-.01: q=_stemp(0); B.saet(q,530+dx,1130,.80/q.s,-12,17.,skygge=0.)
    k=kl((t-t0+.15)/.15); u=eio(kl((t-t0-.10)/.30)); e=k*k
    if t>t0-.15 and u<1: z=ln(1300,0,e)+2400*u*u; B.saet('stempel',ln(1560,530,e)+260*u,ln(2000,1130,e)-120*u,1.68,ln(20,-12,e)+10*u,z,blur=None if k>=1 else (-70*k,-60*k))
    I=B.lys(); return I
