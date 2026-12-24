"""Festen: slik med de rigtige maerker, danske sedler og moenter, konfetti, pinden, snoren og selve ophaenget. Alt er regnet ud fra tiden, saa hvert billede kan laves alene."""
from .flag import *
# ---------- smaa billeder, der kan flyve
@njit(fastmath=True,cache=True)
def _saet(I,S,ia,ib,ic,id_,cx,cy,R,al,lr,lg,lb):
    h,w,_=S.shape; H_,W_,_2=I.shape
    for y in range(max(0,int(cy-R)),min(H_,int(cy+R)+2)):
        for x in range(max(0,int(cx-R)),min(W_,int(cx+R)+2)):
            dx=x+.5-cx; dy=y+.5-cy; u=ia*dx+ib*dy+w*.5-.5; v=ic*dx+id_*dy+h*.5-.5
            if u<0 or v<0 or u>=w-1 or v>=h-1: continue
            a=int(u); b=int(v); fu=u-a; fv=v-b; q0=(1-fu)*(1-fv); q1=fu*(1-fv); q2=(1-fu)*fv; q3=fu*fv; A=(S[b,a,3]*q0+S[b,a+1,3]*q1+S[b+1,a,3]*q2+S[b+1,a+1,3]*q3)*al
            if A<=.003: continue
            z=1-A; I[y,x,0]=I[y,x,0]*z+(S[b,a,0]*q0+S[b,a+1,0]*q1+S[b+1,a,0]*q2+S[b+1,a+1,0]*q3)*al*lr; I[y,x,1]=I[y,x,1]*z+(S[b,a,1]*q0+S[b,a+1,1]*q1+S[b+1,a,1]*q2+S[b+1,a+1,1]*q3)*al*lg; I[y,x,2]=I[y,x,2]*z+(S[b,a,2]*q0+S[b,a+1,2]*q1+S[b+1,a,2]*q2+S[b+1,a+1,2]*q3)*al*lb
@njit(fastmath=True,cache=True)
def _laegtil(I,S,ia,ib,ic,id_,cx,cy,R,al,lr,lg,lb):
    """som _saet, men lagt til (til sloering: summen af n delbilleder med vaegten 1/n)"""
    h,w,_=S.shape; H_,W_,_2=I.shape
    for y in range(max(0,int(cy-R)),min(H_,int(cy+R)+2)):
        for x in range(max(0,int(cx-R)),min(W_,int(cx+R)+2)):
            dx=x+.5-cx; dy=y+.5-cy; u=ia*dx+ib*dy+w*.5-.5; v=ic*dx+id_*dy+h*.5-.5
            if u<0 or v<0 or u>=w-1 or v>=h-1: continue
            a=int(u); b=int(v); fu=u-a; fv=v-b; q0=(1-fu)*(1-fv)*al; q1=fu*(1-fv)*al; q2=(1-fu)*fv*al; q3=fu*fv*al
            I[y,x,0]+=(S[b,a,0]*q0+S[b,a+1,0]*q1+S[b+1,a,0]*q2+S[b+1,a+1,0]*q3)*lr; I[y,x,1]+=(S[b,a,1]*q0+S[b,a+1,1]*q1+S[b+1,a,1]*q2+S[b+1,a+1,1]*q3)*lg; I[y,x,2]+=(S[b,a,2]*q0+S[b,a+1,2]*q1+S[b+1,a,2]*q2+S[b+1,a+1,2]*q3)*lb; I[y,x,3]+=S[b,a,3]*q0+S[b,a+1,3]*q1+S[b+1,a,3]*q2+S[b+1,a+1,3]*q3
class Sprite:
    """im: float RGBA sRGB. b = bredden i enheder ved stoerrelse 1"""
    def __init__(s,im,b):
        q=im.astype(f32).copy(); q[...,:3]=til_lin(q[...,:3])*q[...,3:]; q=np.pad(q,((3,3),(3,3),(0,0))); s.p=[np.ascontiguousarray(q)]; s.b=b*q.shape[1]/(q.shape[1]-6); s.h=s.b*q.shape[0]/q.shape[1]
        while min(s.p[-1].shape[:2])>28: z=s.p[-1]; s.p.append(np.ascontiguousarray(cv2.resize(z,(max(2,z.shape[1]//2),max(2,z.shape[0]//2)),interpolation=cv2.INTER_AREA)))
    def tegn(s,I,x,y,k=1.,rot=0.,fx=1.,fy=1.,al=1.,lys=(1,1,1),sum_=False):
        """fx, fy = forkortning (cos til drejning i rummet)"""
        m=s.b*k*SK
        if m<1.2: return I
        fx=math.copysign(max(abs(fx),.05),fx); fy=math.copysign(max(abs(fy),.05),fy); i=int(kl(math.floor(math.log2(max(1e-6,s.p[0].shape[1]/max(m,1)))+.35),0,len(s.p)-1)); S=s.p[i]; z=S.shape[1]/m; c,q=math.cos(rot),math.sin(rot); R=math.hypot(s.b*abs(fx),s.h*abs(fy))*k*SK*.5+1; (_laegtil if sum_ else _saet)(I,S,c*z/fx,q*z/fx,-q*z/fy,c*z/fy,x*SK,y*SK,R,al,*[float(v) for v in lys]); return I
    def skyg(s,I,x,y,k=1.,rot=0.,a=.4,slor_=14.,fx=1.,fy=1.):
        R=int((math.hypot(s.b,s.h)*k*.5+slor_*3)*SK)+2; L=np.zeros((2*R,2*R,4),f32); ox,oy=int(x*SK)-R,int(y*SK)-R; s.tegn(L,x-ox/SK,y-oy/SK,k,rot,fx,fy); q=hslor(L[...,3],slor_*SK)*a; return over(I,np.dstack([np.zeros_like(L[...,:3]),q]).astype(f32),ox,oy)
def _forl(x0,y0,x1,y1,F,S=None): return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[skia.Color(*[int(255*q) for q in (z if not isinstance(z,str) else [int(z[i:i+2],16)/255 for i in (1,3,5)])]) for z in F],S)
def _rad(x,y,r,F,S=None): return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[skia.Color(*[int(255*q) for q in z]) for z in F],S)
def _h(f): return tuple(int(f[i:i+2],16)/255 for i in (1,3,5))
def _moerk(f,k): return tuple(kl(q*k) for q in (f if not isinstance(f,str) else _h(f)))
def _lyst(f,k): return tuple(ln(q,1,k) for q in (f if not isinstance(f,str) else _h(f)))
@functools.lru_cache(None)
def bolsje(f1='#e8203a',f2='#ffffff'):
    def g(c):
        for s_ in (-1,1):                                                         # de snoede ender
            for j,(a,l) in enumerate(((-26,1.),(-9,.86),(9,1.02),(26,.9))):
                p=skia.Path(); p.moveTo(140+s_*46,60); r=math.radians(a); r2=math.radians(a+15); p.lineTo(140+s_*(46+72*l*math.cos(r)),60+72*l*math.sin(r)); p.lineTo(140+s_*(46+70*l*math.cos(r2)),60+70*l*math.sin(r2)); p.close(); c.drawPath(p,pn(_moerk(f1,.72+.13*(j%3)) if j%2 else _lyst(f1,.12)))
        c.save(); c.clipPath((lambda p:(p.addOval(skia.Rect.MakeXYWH(82,18,116,84)),p)[1])(skia.Path()),True); c.drawRect(skia.Rect.MakeWH(280,120),pn(f1))
        for i in range(-3,9): p=skia.Path(); x=70+i*30; p.moveTo(x,130); p.cubicTo(x+30,90,x-6,40,x+36,-10); p.lineTo(x+50,-10); p.cubicTo(x+8,40,x+44,90,x+14,130); p.close(); c.drawPath(p,pn(f2))
        q=skia.Paint(AntiAlias=True); q.setShader(_rad(120,38,92,[(1,1,1,.42),(1,1,1,0),(0,0,0,.42)],[0,.42,1])); c.drawRect(skia.Rect.MakeWH(280,120),q); c.restore(); c.drawOval(skia.Rect.MakeXYWH(104,26,42,15),pn((1,1,1),.75,0,2.5)); c.drawOval(skia.Rect.MakeXYWH(150,84,26,6),pn((1,1,1),.35,0,2))
    return Sprite(lav(280,120,g,1.6),150)
@functools.lru_cache(None)
def chupa(f='#ff2f6e',f2='#ffd21c'):
    def g(c):
        c.drawRoundRect(skia.Rect.MakeXYWH(140,196,18,240),8,8,pn((.96,.96,.95))); q=skia.Paint(AntiAlias=True); q.setShader(_forl(140,0,158,0,[(1,1,1,0),(0,0,0,.28)])); c.drawRoundRect(skia.Rect.MakeXYWH(140,196,18,240),8,8,q)
        for a in (-34,-14,8,28): c.save(); c.translate(149,212); c.rotate(a); p=skia.Path(); p.moveTo(-5,0); p.lineTo(-17,56); p.lineTo(0,49); p.lineTo(17,56); p.lineTo(5,0); p.close(); c.drawPath(p,pn(_moerk(f,.86) if a%4 else _lyst(f,.16))); c.restore()
        c.drawCircle(149,118,104,pn(f)); c.save(); p=skia.Path(); p.addCircle(149,118,104); c.clipPath(p,True)
        for i in range(8): c.drawCircle(149+50*math.cos(i*pi/4+pi/8),116+50*math.sin(i*pi/4+pi/8),34,pn(f2))
        c.drawCircle(149,116,60,pn(f2)); logo(c,'chupa-chups',149,116,154,skygge=None); q=skia.Paint(AntiAlias=True); q.setShader(_rad(110,72,190,[(1,1,1,.38),(1,1,1,0),(0,0,0,.5)],[0,.35,1])); c.drawRect(skia.Rect.MakeWH(300,240),q); c.restore(); c.save(); c.translate(100,62); c.rotate(-38); c.drawOval(skia.Rect.MakeXYWH(-34,-10,68,20),pn((1,1,1),.8,0,3)); c.restore()
    return Sprite(lav(298,440,g,1.5),190)
@functools.lru_cache(None)
def mm(f='#e2231a'):
    def g(c):
        q=skia.Paint(AntiAlias=True); q.setShader(_rad(62,52,112,[(*_lyst(f,.35),1),(*_h(f),1),(*_moerk(f,.45),1)],[0,.42,1])); c.drawCircle(80,80,74,q); skriv(c,'m',80,108,'inter-900',92,pn((1,1,1),.95)); c.save(); c.translate(50,40); c.rotate(-34); c.drawOval(skia.Rect.MakeXYWH(-24,-8,48,16),pn((1,1,1),.75,0,3)); c.restore()
    return Sprite(lav(160,160,g,1.4),84)
@functools.lru_cache(None)
def kitkat():
    def g(c):
        p=skia.Path(); n=14; p.moveTo(6,16)
        for i in range(n): p.lineTo(6+(0 if i%2 else 9),16+(i+1)*118/n)
        p.lineTo(394,134)
        for i in range(n): p.lineTo(394-(0 if i%2 else 9),134-(i+1)*118/n)
        p.close(); c.drawPath(p,pn('#e4161f')); c.save(); c.clipPath(p,True)
        for x in (12,20,28,372,380,388): c.drawLine(x,0,x,150,pn((0,0,0),.22,2.4))
        logo(c,'kitkat',200,75,262,skygge=None); q=skia.Paint(AntiAlias=True); q.setShader(_forl(0,14,0,136,[(1,1,1,.36),(1,1,1,.03),(0,0,0,.04),(0,0,0,.38)],[0,.28,.62,1])); c.drawRect(skia.Rect.MakeWH(400,150),q); c.restore()
    return Sprite(lav(400,150,g,1.4),240)
@functools.lru_cache(None)
def bjoern(f='#e8242c'):
    """vingummibjoern"""
    def g(c):
        F=_h(f); p=skia.Path(); [p.addCircle(*q) for q in ((60,46,30),(37,24,13),(83,24,13),(60,104,40),(26,88,15),(94,88,15),(38,146,19),(82,146,19))]; p=skia.Simplify(p) if hasattr(skia,'Simplify') else p; c.saveLayerAlpha(None,232); q=skia.Paint(AntiAlias=True); q.setShader(_rad(52,60,120,[(*_lyst(F,.42),1),(*F,1),(*_moerk(F,.62),1)],[0,.5,1])); c.drawPath(p,q); c.restore()
        for x,y,r in ((49,42,3.4),(71,42,3.4)): c.drawCircle(x,y,r,pn(_moerk(F,.4)))
        c.drawOval(skia.Rect.MakeXYWH(53,51,14,9),pn(_moerk(F,.55),.7)); c.drawCircle(60,104,24,pn(_moerk(F,.7),.35,3)); [c.drawOval(skia.Rect.MakeXYWH(x,y,w,h),pn((1,1,1),.6,0,2)) for x,y,w,h in ((42,24,20,8),(34,80,16,24),(28,136,12,8),(30,14,8,5))]
    return Sprite(lav(120,170,g,1.5),74)
@functools.lru_cache(None)
def haribo():
    def g(c):
        p=skia.Path(); n=22; p.moveTo(10,18)
        for i in range(n): p.lineTo(10+(i+1)*280/n,18-(7 if i%2==0 else 0))
        p.lineTo(286,392)
        for i in range(n): p.lineTo(286-(i+1)*272/n,392+(7 if i%2==0 else 0))
        p.close(); q=skia.Paint(AntiAlias=True); q.setShader(_forl(0,0,300,400,['#ffdf3a','#f6b400','#ffd21c','#d99100'],[0,.35,.7,1])); c.drawPath(p,q); c.save(); c.clipPath(p,True)
        for y in (26,34,374,382): c.drawLine(0,y,300,y,pn((.5,.3,0),.35,2.4))
        logo(c,'haribo',150,104,232,skygge=None)
        for x,y,f,r in ((82,250,'#e8242c',-12),(150,270,'#2fa84a',6),(214,246,'#ffffff',14),(116,330,'#ff8a1c',10),(186,336,'#ffe03a',-8)): c.save(); c.translate(x,y); c.rotate(r); c.scale(.62,.62); c.translate(-60,-85); F=_h(f); P_=skia.Path(); [P_.addCircle(*q) for q in ((60,46,30),(37,24,13),(83,24,13),(60,104,40),(26,88,15),(94,88,15),(38,146,19),(82,146,19))]; c.drawPath(P_,pn((0,0,0),.25,0,5)); c.drawPath(P_,pn(_moerk(F,.88))); c.drawCircle(60,104,24,pn(_lyst(F,.3),.6)); c.drawOval(skia.Rect.MakeXYWH(42,24,20,8),pn((1,1,1),.7)); c.drawCircle(49,42,4,pn(_moerk(F,.3))); c.drawCircle(71,42,4,pn(_moerk(F,.3))); c.restore()
        q=skia.Paint(AntiAlias=True); q.setShader(_forl(0,0,300,120,[(1,1,1,.05),(1,1,1,.42),(1,1,1,0),(0,0,0,.12),(1,1,1,.16),(0,0,0,.18)],[0,.22,.4,.62,.8,1])); c.drawRect(skia.Rect.MakeWH(300,400),q); c.restore()
    return Sprite(lav(300,404,g,1.3),200)
@functools.lru_cache(None)
def moent(v=20):
    import udklip; return Sprite(lav(220,220,lambda c:udklip.moent(c,v,110,110,204),1.4),92*{20:1.,10:.88,5:1.02,2:.9,1:.76}[v])
@functools.lru_cache(None)
def seddel(v=500,i=0):
    """dansk seddel, der boejer. otte forskellige stillinger, aldrig fladt forfra"""
    import seddel as sd; r=np.random.default_rng(i*13+v); k=dict(rx=float(r.uniform(18,42)*r.choice([-1,1])),ry=float((r.uniform(18,44)+(180 if i%3==2 else 0))*r.choice([-1,1])),rz=0.,boej=float(r.uniform(.06,.11)*r.choice([-1,1])),fase=float(r.uniform(0,6)),vrid=float(r.uniform(-.3,.3)))
    im=lav(620,420,lambda c:sd.en(c,310,210,470,v,**k),1.3); y,x=np.nonzero(im[...,3]>.05); im=im[y.min():y.max()+1,x.min():x.max()+1]; return Sprite(im,im.shape[1]/1.3*.62)
F_B=(('#e8203a','#ffffff'),('#12a86b','#ffffff'),('#ff7a1a','#ffe9c4'),('#1f6fe8','#ffffff'),('#d81b8c','#ffd9ef'),('#ffc21c','#ffffff'))
@functools.lru_cache(None)
def slik(art):
    """en blanding: 'blandet', 'penge', 'chupa', 'mm', 'bjoern'"""
    B=[bolsje(*q) for q in F_B]; M=[mm(f) for f in ('#e2231a','#ffc20e','#2f9e44','#1c6dd0','#f26a1b','#5a3320')]; G=[bjoern(f) for f in ('#e8242c','#2fa84a','#ffb01c','#ff7a1c','#f6e6b8')]; C=[chupa('#ff2f6e'),chupa('#f58a1f'),chupa('#7b3fe0'),chupa('#1fa463')]
    if art=='penge': return [seddel(v,i) for i,v in enumerate((500,1000,200,500,100,1000,200,500))]+[moent(20),moent(10),moent(5),moent(2)]
    if art=='chupa': return C+B[:2]
    if art=='mm': return M
    if art=='bjoern': return G
    if art=='blandet': return B+[C[0],C[1],C[2],kitkat(),haribo()]+M[:4]+G[:4]
    raise KeyError(art)
# ---------- en piñata springer: konfetti og slik
def knald(I,t,t0,x,y,n=420,kraft=1.,seed=1,slik_='blandet',ns=16,farver=None,lys=None,tyng=1750.,op=-520.,mod=.8,bred=1.,sl=1.,kun=None,gulv=None):
    """tegner alt, der floejt ud af piñataen i (x,y) til tiden t0. gulv = hoejde (enheder), hvor slikket bliver liggende"""
    ta=t-t0
    if ta<=0 or ta>5: return I
    r=np.random.default_rng(seed); L=lys or LYS; sc,am=np.array(L['sc'],f32),np.array(L['am'],f32)
    if kun!='slik' and n>0:
        F=FL if farver is None else np.array([hexf(q) for q in farver],f32); a=r.uniform(0,2*pi,n); v=(300+1500*r.random(n)**1.5)*kraft; vx,vy=np.cos(a)*v*bred,np.sin(a)*v+op*kraft*r.uniform(.2,1.4,n); k=r.uniform(2.2,3.6,n); e=(1-np.exp(-k*ta))/k; vt=r.uniform(210,430,n); X=x+vx*e+34*np.sin(ta*r.uniform(3,7,n)+r.uniform(0,6,n))*min(1,ta*2); Y=y+vy*e+vt*(ta-e); z=r.uniform(-.4,1.,n)*mod; S=1+z*(1-np.exp(-2.4*ta))*1.1; X=W/2+(X-W/2)*S**.6; Y=H*.45+(Y-H*.45)*S**.6; w=r.uniform(5,15,n)*np.where(r.random(n)<.5,-1,1); ph=r.uniform(0,6.28,n); f1=np.cos(ta*w+ph); ro=r.uniform(0,2*pi,n)+ta*r.uniform(-4,4,n); Lk=r.uniform(16,34,n)*S*SK*min(1.,.4+ta*9); wk=r.uniform(9,17,n)*S*SK*np.maximum(np.abs(f1),.14); l=(.38+.62*np.abs(f1))[:,None]; C=F[r.integers(0,len(F),n)]; hv=(np.abs(np.sin(ta*w+ph+.6))**12)[:,None]*.55
        P=np.zeros((n,16),f32); c_,s_=np.cos(ro),np.sin(ro); P[:,0]=X*SK-c_*Lk/2; P[:,1]=Y*SK-s_*Lk/2; P[:,2]=c_; P[:,3]=s_; P[:,4]=r.uniform(-.5,.5,n); P[:,5]=Lk; P[:,6]=P[:,7]=np.maximum(wk,1.3*SK); P[:,8:11]=C*(sc*.62*l+am*.8)+hv*sc*.4; P[:,11]=1; P[:,12]=.9; P[:,13]=r.random(n); P[:,14]=0; P[:,15]=1.; ok=(Y<H+60)&(Y>-80)&(X>-60)&(X<W+60); P=P[ok]; z=z[ok]
        if len(P): B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); _strim(B,P[np.argsort(z)],_crepe(),0.,0.,0.); I[...]=B[...,:3]
    if kun!='konfetti' and ns>0:
        S_=slik(slik_); r=np.random.default_rng(seed+77); m=np.array(sc*.40+am*.62)
        for i in range(ns):
            s=S_[i%len(S_)]; a=r.uniform(0,2*pi); v=r.uniform(200,900)*kraft; vx,vy=math.cos(a)*v*bred,math.sin(a)*v*.7+op*1.25*kraft*r.uniform(.4,1.3); k=.55; w=r.uniform(-7,7); r0=r.uniform(0,6.28); zv=r.uniform(-.1,.9)*mod; w2=r.uniform(3,8); ph=r.uniform(0,6); g_=tyng*r.uniform(.9,1.1); yg=None if gulv is None else gulv+r.uniform(-60,150)
            def sted(q): e=(1-math.exp(-k*q))/k; z=1+zv*(1-math.exp(-2*q)); return W/2+(x+vx*e-W/2)*z**.5,y+vy*e+g_*.5*q*q*.93,z
            X,Y,z=sted(ta); d=1.; w_=w
            if yg is not None and Y>yg:
                lo,hi=0.,ta
                for _ in range(18):
                    md=(lo+hi)/2
                    if sted(md)[1]>yg: hi=md
                    else: lo=md
                h_=ta-hi; X0,_y,z=sted(hi); vx_=(X0-sted(hi-.02)[0])/.02; X=X0+vx_*.10*(1-math.exp(-h_*6)); Y=yg-abs(math.sin(min(h_*11,2*pi)))*46*math.exp(-h_*6); r0=r0+w*hi+w*.12*(1-math.exp(-h_*7)); w_=0.
            if Y>H+260 or X<-260 or X>W+260: continue
            f1=math.cos(ta*w2+ph) if w_ else .92; f1=math.copysign(max(.30,abs(f1)),f1) if s.b<250 else f1; l=m*(.80+.35*abs(f1)); Xp,Yp,_z=sted(ta-.012) if w_ else (X,Y,z); fart=math.hypot(X-Xp,Y-Yp); nb=1 if fart<9 else 3
            for j in range(nb): u=(j/(nb-1)-.5)*1.3 if nb>1 else 0.; s.tegn(I,X+(X-Xp)*u,Y+(Y-Yp)*u,z*sl*min(1.,.35+ta*8),r0+w_*(ta+u*.012),f1 if w_ else 1.,1.,1. if nb==1 else (1.,.5,.34)[j],l)
    return I
def drys(I,t,n=46,seed=3,lys=None,fart=1.,farver=None):
    """konfetti, der bliver ved med at dale stille i luften"""
    r=np.random.default_rng(seed); F=FL if farver is None else np.array([hexf(q) for q in farver],f32); L=lys or LYS; vt=r.uniform(130,320,n)*fart; z=r.uniform(.45,1.35,n); Y=np.mod(r.uniform(0,H+160,n)+vt*z*t,H+160)-80; X=r.uniform(-40,W+40,n)+38*np.sin(t*r.uniform(1.4,3,n)+r.uniform(0,6,n)); f1=np.cos(t*r.uniform(3,9,n)+r.uniform(0,6,n)); ro=r.uniform(0,6.28,n)+t*r.uniform(-2,2,n); Lk=r.uniform(16,30,n)*z*SK; P=np.zeros((n,16),f32); c,s=np.cos(ro),np.sin(ro); P[:,0]=X*SK; P[:,1]=Y*SK; P[:,2]=c; P[:,3]=s; P[:,4]=.3; P[:,5]=Lk; P[:,6]=P[:,7]=np.maximum(r.uniform(9,15,n)*z*SK*np.maximum(np.abs(f1),.15),1.2*SK); P[:,8:11]=F[r.integers(0,len(F),n)]*(np.array(L['sc'],f32)*.55*(.4+.6*np.abs(f1))[:,None]+np.array(L['am'],f32)*.8); P[:,11]=1; P[:,12]=.95; P[:,13]=r.random(n); P[:,15]=1; B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); _strim(B,P,_crepe(),0.,0.,0.); I[...]=B[...,:3]; return I
# ---------- pinden
@functools.lru_cache(None)
def _pind(f=('#ff2f8e','#ffc91f','#10b8c9')):
    def g(c):
        c.save(); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(10,40,1180,46),22,22); c.clipPath(p,True); [c.drawPath((lambda q:(q.moveTo(i*44-60,30),q.lineTo(i*44-10,30),q.lineTo(i*44+36,96),q.lineTo(i*44-14,96),q.close(),q)[-1])(skia.Path()),pn(f[i%len(f)])) for i in range(30)]; q=skia.Paint(AntiAlias=True); q.setShader(_forl(0,40,0,86,[(1,1,1,.35),(1,1,1,0),(0,0,0,.10),(0,0,0,.5)],[0,.3,.6,1])); c.drawRect(skia.Rect.MakeWH(1200,130),q); c.restore()
        r=np.random.default_rng(2)
        for j in range(46): x=20+r.uniform(-6,16); a=r.uniform(-1.2,1.2)+pi; l=r.uniform(46,84); c.drawLine(x,63,x+math.cos(a)*l,63+math.sin(a)*l,pn(_moerk(f[j%len(f)],r.uniform(.75,1.05)),1,7))
    im=lav(1200,130,g,1.2); return Sprite(np.pad(im,((0,0),(100,0),(0,0))),1200*(im.shape[1]+100)/im.shape[1])
def pind(I,t,t0,x,y,side=1,op=.17,ned=.34,lys=None,k=1.,vink=-22.,sving=95.,laengde=.92,rek=24.):
    """pinden kommer ind fra siden (1 = hoejre) og rammer (x,y) til tiden t0. vink = haandens retning set fra slaget (grader, minus = nedefra)"""
    u=t-t0
    if u<-op or u>ned: return I
    S=_pind(); m=np.array((lys or LYS)['sc'])*.42+np.array((lys or LYS)['am'])*.62; L=1100*k*laengde
    def v(q): return sving*(1-kl(1+q/op)**2.4) if q<0 else -rek*ud3(q/.09) if q<.09 else ln(-rek,sving*1.2,ind2((q-.09)/(ned-.09)))
    r=math.radians(vink); hx,hy=x+side*L*math.cos(r),y-L*math.sin(r)            # haanden, uden for billedet
    dv=abs(v(u+.010)-v(u-.010)); n=int(kl(dv/1.1,1,26)); B=lag() if n>1 else I
    for j in range(n):
        q=u+((j+.5)/n-.5)*.020 if n>1 else u; a=r+math.radians(v(q)); dx,dy=-side*math.cos(a),math.sin(a); mx,my=hx+dx*L*.5,hy+dy*L*.5; S.tegn(B,mx,my,k*laengde,math.atan2(-dy,-dx),1.,1.,1./n,m,sum_=n>1)
    if n>1: q=B[...,3:]; I*=1-np.minimum(q,1); I+=B[...,:3]
    return I
def slagglimt(I,t,t0,x,y,k=1.):
    """et kort hvidt slagmaerke, hvor pinden rammer"""
    u=(t-t0)/.12
    if u<0 or u>1: return I
    r=np.random.default_rng(int(t0*100)); n=13; a=np.arange(n)/n*2*pi+r.uniform(-.15,.15,n); r0=(40+150*ud3(u))*k; l=(150*(1-u)+20)*k*r.uniform(.6,1.2,n); P=np.zeros((n,16),f32); P[:,0]=(x+np.cos(a)*r0)*SK; P[:,1]=(y+np.sin(a)*r0)*SK; P[:,2]=np.cos(a); P[:,3]=np.sin(a); P[:,5]=l*SK; P[:,6]=20*k*(1-u)*SK+1; P[:,7]=2*SK; P[:,8:11]=(2.2,2.,1.6); P[:,11]=1; P[:,12]=1; P[:,13]=.5; P[:,14]=1; P[:,15]=1; B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); _strim(B,P,_crepe(),0.,0.,0.); I[...]=B[...,:3]; return I
# ---------- piñataen i sin snor
class Haeng:
    """en piñata i en snor: pendul, spin og slag. slag = [(tid, styrke -1..1 (retning), lx, ly)]"""
    def __init__(s,F,x,y,sk=1.,L=1500.,slag=(),th=0.,spin=0.,vug=.035,fase=0.,brud=None,om=None,kraft=1.,krog=None,snor_=True,seed=5,mod=.35): s.F,s.x,s.y,s.sk,s.L,s.slag,s.th,s.spin,s.vug,s.fase,s.brud,s.om,s.kraft,s.krog,s.snor_,s.seed,s.mod=F,x,y,sk,L,list(slag),th,spin,vug,fase,brud,om,kraft,krog if krog is not None else (0.,-F.h/2+14),snor_,seed,mod
    def tilstand(s,t):
        w=math.sqrt(2300/s.L)*1.9; a=s.vug*math.sin(w*t+s.fase); da=s.vug*w*math.cos(w*t+s.fase); th=s.th+s.spin*t+.05*math.sin(t*.9+s.fase)
        for q in s.slag:
            u=t-q[0]
            if u>0: e=math.exp(-1.5*u); a+=.17*q[1]*e*math.sin(w*1.35*u); da+=.17*q[1]*w*1.35*e*math.cos(w*1.35*u); th+=q[1]*.62*(1-math.exp(-3.2*u))*math.cos(min(u,3)*1.9)*math.exp(-.7*u)
        return a,da,th
    def sted(s,t):
        a,da,th=s.tilstand(t); px,py=s.x,s.y-s.L; return px+s.L*math.sin(a),py+s.L*math.cos(a),a,da,th
    def tegn(s,I,t,lys=None,skyg=0.,vind=1.,dx=0.,dy=0.,sk=1.,lag_=None,ek=1.,drul=0.):
        X,Y,a,da,th=s.sted(t); k=s.sk*sk; X+=dx; Y+=dy; B=lag() if lag_ is None else lag_; kx,ky=s.krog; c_,s_=math.cos(-a),math.sin(-a); hx,hy=X+(kx*c_-ky*s_)*k,Y+(kx*s_+ky*c_)*k; sl=[(q[0],q[2] if len(q)>2 else 0.,q[3] if len(q)>3 else 0.,abs(q[1])) for q in s.slag if 0<t-q[0]<1.2]; m=float(np.mean(np.array((lys or LYS)['sc'])*.45+np.array((lys or LYS)['am'])*.6)); br=s.brud is not None and t>=s.brud
        if s.snor_ and hy>0: tp=(s.x+(hx-s.x)*max(0,(0-(s.y-s.L))/(hy-(s.y-s.L)))+dx,-30.); f=0 if not br else min(1.,(t-s.brud)*6); snor(B,tp[0],tp[1],ln(hx,tp[0],f*.3),ln(hy,-60,f*.7)+math.sin((t-(s.brud or 0))*30)*20*f*math.exp(-(t-(s.brud or 0))*6),5.5,lys=m)
        sl_=dict(lys=lys,vind=vind,slag=sl,inerti=-da*.45,ton=(ek,)*3)
        if not br: tegn(B,s.F,X,Y,k,th=th,rul=-a+drul,t=t,**sl_)
        elif t-s.brud<1.7: tegn(B,s.F,X,Y,k,th=th,rul=-a,t=t,brud=eksplosion(s.F,t-s.brud,s.om or (0,0),s.kraft,seed=s.seed,mod=s.mod),**sl_)
        if lag_ is not None: return B
        if skyg>0: skygge(I,B[...,3],50,70,30,skyg)
        over(I,B); return I
__all__=[n for n in dir() if not n.startswith('__')]
