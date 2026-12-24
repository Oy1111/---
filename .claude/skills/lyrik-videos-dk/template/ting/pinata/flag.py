"""Papirflagene (papel picado): et ord pr. flag, skaaret i crepepapir. Bogstaverne er ridset paa forhaand, og paa ordet falder de ud, saa lyset kommer igennem."""
from .frynse import *
STEN='big-shoulders-stencil-display'
PAP=dict(pink='#d8106f',lilla='#6a1fd0',blaa='#1348dc',groen='#0a9440',roed='#dc1f2c',orange='#ea5a00',tyrk='#00919f',vin='#8e0f3c',nat='#1b1f63',sort='#17141c')
@functools.lru_cache(None)
def _folder(w,h,seed):
    """krølle og folder i papiret: lys omkring 1"""
    r=np.random.default_rng(seed); n=stoej(512,seed%9+3,6,5); q=cv2.resize(n[:max(8,int(h*.7))%512+1 if False else 400,:400],(w,h),interpolation=cv2.INTER_CUBIC); q=1+(q-q.mean())*.34; u=(np.arange(w)+.5)/w; v=(np.arange(h)+.5)/h; f=np.ones((h,w),f32)
    for z,n_,ax in ((u[None],3,1),(v[:,None],3,0)):
        k=z*n_; b=np.floor(k); d=k-b; f=f*(1+.075*np.where(b%2==0,d-.5,.5-d)); f=f*(1-.16*np.exp(-(np.minimum(d,1-d)*(w if ax else h)/n_/2.2)**2))
    return (q*f).astype(f32)
def _bolle(g,z,skrift,fs,plads):
    """Å (og É, Á ...) bliver lidt lavere, saa hele bollen kan vaere under flagets overkant. Ellers staar der AH i stedet for ÅH"""
    hoej=-g.computeTightBounds().top()
    if hoej<=plads or z not in 'ÅÁÄÉÍÓÖÚÜ': return g
    b,_w=sti('AAAEIOOUU'['ÅÁÄÉÍÓÖÚÜ'.index(z)],skrift,fs); ch=-b.computeTightBounds().top(); r=skia.Path(); r.addRect(skia.Rect.MakeLTRB(-9999,-9999,9999,-ch-1)); r=skia.Op(g,r,skia.PathOp.kIntersect_PathOp); u=skia.Path(); u.addPath(b,skia.Matrix.Scale(1,(plads-(hoej-ch))/ch)); u.addPath(r,skia.Matrix.Translate(0,hoej-plads)); return u
class Flag:
    def __init__(s,ord_,farve='pink',fs=150,hoej=None,m=30,moe=0,seed=1,skrift=STEN,af=2.,b=None,tegn_=None,top=30,bund=64):
        s.ord=ord_; s.farve=hexf(PAP.get(farve,farve)); p,tw=sti(ord_,skrift,fs,af) if ord_ else (None,0.); cap=sti('H',skrift,fs)[0].computeTightBounds(); ch=cap.height(); s.b=b or max(tw+2*m,120.); s.h=hoej or ch+top+bund+34; s.fs=fs; w,h=max(1,int(round(s.b*SK))),max(1,int(round(s.h*SK))); s.w_,s.h_=w,h; n=max(2,int(round(s.b/62))); r=s.b/n/2; yb=s.h-r-2
        def form_(c):
            q=skia.Path(); q.moveTo(0,0); q.lineTo(s.b,0); q.lineTo(s.b,yb)
            for i in range(n): q.arcTo(skia.Rect.MakeXYWH(s.b-(i+1)*2*r,yb-r,2*r,2*r),0,180,False)
            q.close(); c.drawPath(q,pn())
            ud=pn(); ud.setBlendMode(skia.BlendMode.kClear); H_=s.h
            for i in range(n):                                                    # moenster forneden
                x=(i+.5)*2*r; y=yb-r*.10
                if moe%3==0: [c.drawOval(skia.Rect.MakeXYWH(x-5+9*math.cos(a)*1.35,y-5+9*math.sin(a)*1.35,10,10),ud) for a in (0,pi/2,pi,3*pi/2)]
                elif moe%3==1: c.save(); c.translate(x,y); c.rotate(45); c.drawRect(skia.Rect.MakeXYWH(-9,-9,18,18),ud); c.restore()
                else: c.drawCircle(x,y,9.5,ud); [c.drawCircle(x+18*math.cos(a),y+18*math.sin(a),3.6,ud) for a in np.arange(6)*pi/3]
            q=int((yb-r-top)//25)
            for i in range(q):                                                    # rad af smaa huller i siderne
                y=top+10+i*25
                for x in (12,s.b-12):
                    if moe%2: c.drawCircle(x,y,4.4,ud)
                    else: c.save(); c.translate(x,y); c.rotate(45); c.drawRect(skia.Rect.MakeXYWH(-4.4,-4.4,8.8,8.8),ud); c.restore()
        s.a=lav(s.b,s.h,form_,SK)[...,3][:h,:w].copy(); s.L=_folder(w,h,seed); s.seed=seed; s.x0=(s.b-tw)/2; s.y0=top+ch+4+(s.h-top-bund-ch-34)/2; s.cov=np.zeros((h,w),f32); s.idx=np.zeros((h,w),np.uint8); s.bog=[]; s.n=len(ord_)
        if tegn_ is not None: s.cov=lav(s.b,s.h,tegn_,SK)[...,3][:h,:w].copy(); s.n=1; s.bog=[(0,0,s.b,s.h)]
        elif ord_:
            x=s.x0
            for i,z in enumerate(ord_):
                g,gw=sti(z,skrift,fs); g=_bolle(g,z,skrift,fs,s.y0-11); a=lav(s.b,s.h,lambda c:(c.translate(x,s.y0),c.drawPath(g,pn())),SK)[...,3][:h,:w]; m_=a>s.cov; s.idx[m_]=i; s.cov=np.maximum(s.cov,a); bb=g.computeTightBounds(); s.bog.append((x+bb.left(),s.y0+bb.top(),x+bb.right(),s.y0+bb.bottom())); x+=gw+af
        k=cv2.GaussianBlur(s.cov,(0,0),1.1*SK+.3); s.rids=np.clip(4*k*(1-k),0,1)**2.2           # ridset omrids
        s.sprite=[]
        for i,(x0,y0,x1,y1) in enumerate(s.bog):
            a0,b0,a1,b1=max(0,int(x0*SK)-2),max(0,int(y0*SK)-2),min(w,int(x1*SK)+3),min(h,int(y1*SK)+3); q=s.cov[b0:b1,a0:a1]*(s.idx[b0:b1,a0:a1]==i); s.sprite.append((np.dstack([np.repeat(s.L[b0:b1,a0:a1,None],3,2)*np.array(s.farve,f32),q]).astype(f32),(x0+x1)/2,(y0+y1)/2))
        s.s_=np.ascontiguousarray(np.dstack([s.L,s.a,s.cov,s.rids]).astype(f32))
    def tegn(s,I,x,y,t,tid=0.,lys=None,rul=0.,vind=1.,glo=(1.9,1.72,1.36),sk=1.,trin=.018,skyg=0.,fald=True,al=1.,ton_=1.,loeft=0.,braend=None):
        """(x,y) = midt paa oversiden (snoren). tid = hvornaar ordet bliver sunget (None = aldrig, eller en liste med en tid pr. del). glo = lyset gennem hullerne (eller et pr. del). braend = 0-1, hvor meget af flaget der er braendt vaek nedefra"""
        lys=lys or dict(sc=(1.5,1.4,1.2),am=(.45,.5,.6),bag=.3); h=s.h*sk; ex,ey=abs(math.sin(rul))*h*1.15,abs(math.sin(rul))*s.b*sk*.55; pad=20+ey; w_,h_=int((s.b*sk+90+2*ex)*SK),int((h+80+2*ey)*SK); ox,oy=int(round((x-w_/SK/2)*SK)),int(round((y-pad)*SK))
        if ox>=BW or oy>=BH or ox+w_<=0 or oy+h_<=0: return I
        X=((np.arange(w_,dtype=f32)+.5)/SK-w_/SK/2)[None]; Y=((np.arange(h_,dtype=f32)+.5)/SK-pad)[:,None]; co,si=math.cos(rul),math.sin(rul); U=X*co+Y*si; V=-X*si+Y*co; v=np.clip(V/h,0,1.1); fs=s.seed*1.31
        A=11*vind*sk; sv=A*v**1.35*(.62*math.sin(t*2.3+fs)+.38*np.sin(t*3.9+fs*2+U/h*2.6)); lf=.10*vind*(1+math.sin(t*1.7+fs*3))*.5+loeft; U=(U-sv)/sk+s.b/2; Vv=V/sk*(1+lf*v*.55); uu=np.broadcast_to(U*SK-.5,(h_,w_)).astype(f32); vv=np.broadcast_to(Vv*SK-.5,(h_,w_)).astype(f32); S=cv2.remap(s.s_,uu,vv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); id_=cv2.remap(s.idx,uu,vv,cv2.INTER_NEAREST) if s.n>1 else np.zeros((h_,w_),np.uint8)
        L,a,cov,rid=S[...,0],S[...,1],S[...,2],S[...,3]; n=max(1,s.n)
        if isinstance(tid,(list,tuple)): T=[(9e9 if z is None else z) for z in tid]; T+=[T[-1]+trin*(i+1) for i in range(n-len(T))]
        else: T=[(9e9 if tid is None else tid)+i*trin for i in range(n)]
        on=np.array([sm(0,.034,t-z) for z in T],f32); gl=np.array(glo,f32); gl=np.repeat(gl[None],n,0) if gl.ndim==1 else np.concatenate([gl,np.repeat(gl[-1:],max(0,n-len(gl)),0)])[:n]
        vk=getattr(s,'visk',None)                                                  # nogle dele bliver skaaret frem oppefra og ned i stedet for paa én gang
        hul=cov*(on[id_] if vk is None else np.clip((t-np.array(T,np.float64)[id_]-np.array(vk,f32)[id_]*np.clip(V/h,0,1))/.04,0,1).astype(f32)); lysn=1+(.24*min(1.4,vind)*np.sin(U/s.b*7.5+v*2.2-t*3.1+fs)*v**.7+.13*np.sin(v*5.2-t*2.4+fs)); bag=lys.get('bag',0); sc,am=np.array(lys['sc'],f32),np.array(lys['am'],f32); F=np.array(s.farve,f32); F2=F**.82                  # lys igennem papiret giver en klarere farve
        K=(F*(1-bag*.6)+F2*bag*.6)*((am*.95+sc*.52)*(1-bag)+(am*.8+sc*.95)*bag)*ton_; pa=(L*lysn*(1-.42*rid*(1-hul)))[...,None]*K
        if braend is not None:                                                    # ild aeder sig op nedefra: glødende kant, sort bag
            nz=stoej(512,17,5,4)[(np.clip(V/sk,0,2000)*.9).astype(int)%512,(np.clip(U,0,3000)*.9).astype(int)%512]; d=(1.18-1.42*braend)-(V/h+.34*(nz-.5)); al_b=np.clip(d*h*SK/3+.5,0,1); gk=np.exp(-np.clip(d,0,9)*h/16)*(d>-.02); sort=np.exp(-np.clip(d,0,9)*h/46); pa=pa*(1-.93*sort[...,None])+np.array([5.2,1.35,.16],f32)*(gk*(.6+.6*nz))[...,None]; a=a*al_b; hul=hul*al_b
        if skyg>0:
            y0,y1,x0,x1=max(0,oy),min(BH,oy+h_),max(0,ox),min(BW,ox+w_); sh=np.zeros(I.shape[:2],f32); sh[y0:y1,x0:x1]=(a*(1-hul))[y0-oy:y1-oy,x0-ox:x1-ox]; r=slice(max(0,y0-20),min(BH,y1+90)); z=cv2.warpAffine(sh[r],np.float32([[1,0,18*SK],[0,1,34*SK]]),(BW,r.stop-r.start)); I[r]*=1-hslor(z,14*SK)[...,None]*skyg
        m=max(1,int(round(2.4*SK))); kant=hul*(1-np.pad(hul,((m,0),(m,0)))[:-m,:-m])                 # papirets tykkelse i oeverste venstre kant
        G=gl[id_]*(1-.62*kant[...,None])+(K*.33)*kant[...,None]; al_h=(hul*.985*al)[...,None]; al_p=(a*(1-hul)*.993*al)[...,None]; top=np.exp(-np.clip(V,0,None)/sk/7)*(V>0)*.30; pa=pa*(1-top[...,None]); A_=1-(1-al_h)*(1-al_p); R_=(G*al_h)*(1-al_p)+pa*al_p; over(I,np.concatenate([R_/np.maximum(A_,1e-4),A_],2).astype(f32),ox,oy)
        if fald:
            for i,(im,cx,cy) in enumerate(s.sprite):
                ta=t-T[i]
                if 0<ta<1.4 and im.shape[0]>2 and im.shape[1]>2 and i not in getattr(s,'bliver',()): s._fald(I,im,x+((cx-s.b/2)*co-cy*si)*sk,y+((cx-s.b/2)*si+cy*co)*sk,ta,i,sk,K)
        return I
    def _fald(s,I,im,x,y,ta,i,sk,K):
        """bogstavet daler ned og flagrer"""
        r=np.random.default_rng(s.seed*31+i); vx=r.uniform(-70,70); e=1-math.exp(-2.2*ta); yy=y+980*ta*ta+430*ta; xx=x+vx*e*1.6+26*math.sin(ta*7+i)*ta; a=r.uniform(-1,1)*2.6*ta+.25*math.sin(ta*8+i); f1=math.cos(ta*r.uniform(5,9)*(1 if i%2 else -1)); f1=math.copysign(max(abs(f1),.16),f1); z=sk*(1+.16*math.sin(min(ta*5,pi)))
        if yy>H+120: return
        h,w=im.shape[:2]; c,q=math.cos(a),math.sin(a); m=[[c*z,-q*z*f1],[q*z,c*z*f1]]; R=math.hypot(w,h)*z*.62+3; ox,oy=int(xx*SK-R),int(yy*SK-R); n=int(2*R)+2; M=np.float32([[m[0][0],m[0][1],xx*SK-ox-m[0][0]*w/2-m[0][1]*h/2],[m[1][0],m[1][1],yy*SK-oy-m[1][0]*w/2-m[1][1]*h/2]]); al=cv2.warpAffine(im[...,3],M,(n,n),flags=cv2.INTER_LINEAR); u=np.linspace(-1,1,n)[None]; l=(.62+.55*abs(f1))*(1+.12*u); over(I,np.dstack([np.repeat(np.repeat(l,n,0)[...,None],3,2)*np.array(K,f32),al]).astype(f32),ox,oy)
def snoren(I,x0,y0,x1,y1,haeng=26,b=5.,lys=1.,farve='#efe6d2'):
    """snoren, flagene haenger i"""
    n=26; u=np.linspace(0,1,n+1); X=ln(x0,x1,u); Y=ln(y0,y1,u)+haeng*4*u*(1-u); P=np.zeros((n,16),f32); d=np.hypot(np.diff(X),np.diff(Y)); P[:,0]=X[:-1]*SK; P[:,1]=Y[:-1]*SK; P[:,2]=np.diff(X)/d; P[:,3]=np.diff(Y)/d; P[:,5]=(d+1.5)*SK; P[:,6]=P[:,7]=b*SK; P[:,8:11]=np.array(hexf(farve),f32)*lys; P[:,11]=.8; P[:,12]=1.; P[:,13]=.3; P[:,15]=1.; B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); _strim(B,P,_crepe(),0.,3*SK,.35); I[...]=B[...,:3]; return I
class Raekke:
    """en snor med flag: ord = [(tekst, tid), ...]. passer selv stoerrelsen, saa raekken fylder bredden"""
    def __init__(s,ord_,y,farver=('pink','lilla','blaa','groen','roed'),bred=990,fs=190,hoej=None,mel=10,haeng=30,seed=1,skrift=STEN,m=30,min_=130,x=W/2,bund=64):
        s.y,s.x,s.haeng,s.bred=y,x,haeng,bred; T=[(o_[0].upper() if o_[0]!=o_[0].upper() else o_[0],o_[1]) for o_ in ord_]; br=lambda f:sum(max(bred_(q,skrift,f)+2*m,min_) for q,_ in T)+mel*(len(T)-1)
        while br(fs)>bred and fs>40: fs-=2
        s.fs=fs; s.F=[Flag(q,farver[i%len(farver)],fs,hoej,m,moe=seed+i,seed=seed*7+i,skrift=skrift,b=max(bred_(q,skrift,fs)+2*m,min_),bund=bund) for i,(q,_) in enumerate(T)]; s.T=[z for _,z in T]; tot=sum(f.b for f in s.F)+mel*(len(T)-1); q=x-tot/2; s.X=[]
        for f in s.F: s.X.append(q+f.b/2); q+=f.b+mel
        s.h=s.F[0].h
    def snory(s,x): u=kl((x+60)/(W+120)); return s.y+s.haeng*4*u*(1-u)
    def tegn(s,I,t,lys=None,vind=1.,dy=0.,rul=0.,dx=0.,sving=0.,**k):
        """sving = flagene svinger efter et ryk (radianer)"""
        lm=float(np.mean(np.array((lys or dict(sc=(1.5,)*3,am=(.5,)*3))['sc'])*.5+np.array((lys or dict(am=(.5,)*3))['am'])*.6)); snoren(I,-60+dx,s.y+dy,W+60+dx,s.y+dy,s.haeng,5.,lm)
        for i,(f,x,z) in enumerate(zip(s.F,s.X,s.T)): f.tegn(I,x+dx,s.snory(x)+dy-3,t,z,lys,rul=rul+sving*(1+.12*math.sin(i*2.1))+.018*vifte(t,i+s.y*.01)*vind,vind=vind,**k)
        return I
bred_=bred
__all__=[n for n in dir() if not n.startswith('__')]
