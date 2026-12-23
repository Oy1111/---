"""hjaelpere til scenerne: kamera, flok, skilte, gnister, plask - og alle overgange (i lineaert lys)"""
from teg import *
from txt import *
from lys import _lige,_glat
SN=lambda t,n,ph=0.:math.sin(2*math.pi*n*t/TOT+ph)          # svingning, der gaar op i loopet
def kam(t,x=0.,y=.62,z=-1.55,yaw=0.,pitch=3.5,roll=0.,f=1250.,u=1.,b=.010):
    return Kam(x+.012*SN(t,11)*u,y+.008*SN(t,15,1.)*u,z,yaw+.28*SN(t,8)*u,pitch+.16*SN(t,10,2.)*u,roll+.40*SN(t,7,.5)*u,f*(1+b*slag(t,7.)))
K2=[(0.,'skumring'),(1.0,'skumring'),(4.4,'nat'),(21.95,'nat'),(22.35,'daggry'),(22.70,'dag'),(23.02,'dag'),(23.30,'skumring'),(23.62,'nat'),(52.9,'nat'),(54.35,'skumring'),(54.7,'skumring')]
def doegn(t):
    for (a,p),(b,q) in zip(K2,K2[1:]):
        if a<=t<b: return tid(p,q,bl(t,a,b))
    return tid('skumring')
STJ=lambda t:2*math.pi*t/TOT*0+t*.0045                      # himlen drejer ganske langsomt
def ny(k,t,tm=None,spor=.0,drej=None,**kw):
    L=Lag(k);L.tm=tm or doegn(t);L.kw=dict(spor=spor,drej=STJ(t) if drej is None else drej,**kw);return L
def vug(t,j=0.,a=.010): return a*SN(t,31,j*1.7)+a*.6*SN(t,47,j*2.9)
def helt(L,t,x=0.,z=.35,st=.46,ret=160.,y=0.,g=1.,**k):
    s=slag(t,8.);L.anden(x,z,st,ret=ret+3*SN(t,17),y=y+(vug(t) if y==0 else 0),hero=True,g=g*(1+.22*s),sq=1+.035*s if k.get('rot',0)==0 else 1.,**k)
def flok(L,t,P,g=1.,**k):
    """P: liste af (x,z,ret,st)"""
    s=slag(t,8.)
    for j,(x,z,r,st) in enumerate(P): L.anden(x+.03*SN(t,9,j*1.3),z+.02*SN(t,12,j),st,ret=r+8*SN(t,10,j*2.2),y=vug(t,j),g=g*(.86+.22*s*(1 if j%2 else .5)+.12*math.sin(j*5.1)),**k)
def tilf(n,s,x0,x1,z0,z1,st=.36,ret=None,afs=.36,mid=0.,midk=0.):
    """tilfaeldige pladser paa vandet uden at staa oven i hinanden; midk = fri rende i midten"""
    r=R_(s);P=[]
    for _ in range(n*60):
        x,z=r.uniform(x0,x1),r.uniform(z0,z1)
        if abs(x-midt(z))>bredde(z,1.9)-.28 or abs(x-mid)<midk: continue
        if all((x-a[0])**2+(z-a[1])**2*.8>afs**2 for a in P): P.append((x,z,r.uniform(0,360) if ret is None else ret+r.uniform(-24,24),st*r.uniform(.92,1.08)))
        if len(P)>=n: break
    return P
def ved(k,px,py,Z): return k.C+k.w*Z+k.r*((px-k.cx)*Z/k.f)-k.u*((py-k.cy)*Z/k.f)      # pixel + afstand -> verden
def paa(x,z,st,fx_,fy,y=0.): return x+(fx_-.5)*1.38*st,y+((.785-fy)*1.40-.12)*st,z-.02     # sted paa andens udklip (brøkdel af billedet) -> verden (kamera mod +z)
def mod(k,x,z): return math.degrees(math.atan2(k.x-x,k.z-z))%360                               # retning, saa anden ser lige paa kameraet
# ---------- tekst og skilte i verden ----------
def tekst3(L,s,x,y,z,h,f='lille',col=VARM,b=1.,bag=True,spejl=True,mel=.02,lys=.0,rot=0.):
    """lysende tekst i rummet, h = versalhoejde i meter, midt i (x,y)"""
    px,py,k=L.k.pr(x,y,z)
    if k<=0 or b<=0: return
    hp=h*k;st=hp/cap(f);n='bag' if bag else 'fr';c=L.F[n].c;L.F[n].n+=1;c.save();c.translate(px,py);c.rotate(-L.k.roll+rot);skriv(c,s,0,hp/2,f,st,pn(col,1.5*b),mel);c.restore()
    if spejl:
        qx,qy,k2=L.k.pr(x,-y,z);c=L.F['sp'].c;L.F['sp'].n+=1;c.save();c.translate(qx,qy);c.scale(1,-1);skriv(c,s,0,hp/2,f,st,pn(col,1.7*b),mel);c.restore()
    if lys: L.lampe(x,y,z,col,lys,.4)
@functools.lru_cache(64)
def _plade(navn): a=PLADER[navn]();a=a.astype(np.float32)/255.;al=a[...,3:];r=np.clip(a[...,:3],0,1)**2.2;return billed(np.dstack([r*al/Q8*2,al])),a.shape[1]/a.shape[0]
PLADER={}
def plade_(w,h):
    """dekorator: funktionen tegner paa et almindeligt sRGB-laerred"""
    def d(f):
        def g():
            S=skia.Surface(w,h);S.getCanvas().clear(skia.Color4f(0,0,0,0));f(S.getCanvas(),w,h);return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        PLADER[f.__name__]=g;return f
    return d
def F_(r,g,b,a=1.,w=0): q=skia.Paint(AntiAlias=True);q.setColor4f(skia.Color4f(r,g,b,a));(q.setStyle(skia.Paint.kStroke_Style),q.setStrokeWidth(w)) if w else None;return q
def skilt(L,navn,x,y,z,b,lys=.5,rot=0.,sx=1.,spejl=True,dybde=0.,a=1.,M=None,sq=1.,klip=True):
    """et fysisk skilt/papir med bredde b meter, midt i (x,y,z), belyst med 'lys' (0-2)"""
    im,ar=_plade(navn);px,py,k=L.k.pr(x,y,z)
    if k<=0: return
    w=b*k;h=w/ar*sq
    def m(c,sp):
        c.save();vx,vy,_=L.k.pr(x,0,z)
        if klip and not sp: c.clipRect(skia.Rect.MakeLTRB(-99,-9999,W+99,vy+1))
        if sp: c.translate(px,vy);c.scale(1,-1);c.translate(-px,-vy)
        c.translate(px,py);c.rotate(rot-L.k.roll);c.scale(sx,1.);r=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);v=lys*(.8 if sp else 1.)
        q=skia.Paint();e=[v/2,0,0,0,0, 0,v/2*.86,0,0,0, 0,0,v/2*.66,0,0, 0,0,0,a,0];q.setColorFilter(skia.ColorFilters.Matrix(e));c.drawImageRect(im,r,SM,q);c.restore()
    if spejl: m(L.F['sp'].c,True);L.F['sp'].n+=1
    D=math.hypot(x-L.k.x,z-L.k.z);L.ting.append((D+dybde,lambda:m(L.F['an'].c,False)));L.F['an'].n+=1
# ---------- ting af lys ----------
def ringe(L,x,z,t,t0,n=3,v=.95,col=VARM,a=1.,d=.75,w=.012):
    """plask: ringe, der loeber ud paa vandet"""
    for i in range(n):
        q=t-t0-i*.10
        if 0<q<d: r=.06+v*q*(1-.25*q/d);b=bue(0,0,r,None,0,360,48);L.rum(np.stack([x+b[:,0],0*b[:,0]+.002,z+b[:,1]],-1),w*(1-q/d*.5),col,a*(1-q/d)**1.4,vand=True)
def spr(L,x,y,z,t,t0,n=26,v=1.6,col=VARM,s=1,d=.55,op=.5,w=.007,g=3.2,a=1.):
    """gnister eller draaber, der flyver ud og falder (lange streger, som i en langtidseksponering)"""
    q=t-t0
    if not 0<q<d*1.5: return
    r=R_(s)
    for i in range(n):
        th=r.uniform(0,2*math.pi);k=r.uniform(.35,1.)*v;vx=k*math.cos(th);vy=k*(abs(math.sin(th))*.9+op);vz=r.uniform(-.5,.5)*k;li=d*r.uniform(.6,1.25)
        if q>li: continue
        u=np.linspace(max(0.,q-.085-.05*q),q,7);X=x+vx*u;Y=y+vy*u-.5*g*u*u;Z=z+vz*u;m=Y>0
        if m.sum()>2: L.rum(np.stack([X,Y,Z],-1)[m],w,col,a*(1-q/li)**.7*r.uniform(.6,1.3))
def staaluld(L,x,y,z,r,t,t0,t1,s=1,n=70,col=(1.,.50,.14),a=1.,grav=1.9):
    """brændende staaluld svinget i en cirkel: gnister slynges tangentielt ud og falder"""
    if t<t0: return
    R=R_(s);th=2*math.pi*3.1
    for i in range(n):
        f=R.uniform(t0,t1);q=t-f;li=R.uniform(.25,.62)
        if not 0<q<li: continue
        v=th*(f-t0)+R.uniform(-.06,.06);k=R.uniform(.9,2.3);cx,sx=math.cos(v),math.sin(v);u=np.linspace(max(0,q-.13),q,8);X=x+r*cx-k*sx*u;Y=y+r*sx+k*cx*u-.5*grav*u*u;m=Y>.0
        if m.sum()>2: L.rum(np.stack([X,Y,z+0*X],-1)[m],.0062,col,a*(1-q/li)**.8*1.3)
    p=lin(t,t0,t1);v1=th*(t1-t0)*p;b=np.linspace(max(0,v1-6.3),v1,60);af=1-lin(t,t1,t1+.35)
    if af>0: L.rum(np.stack([x+r*np.cos(b),y+r*np.sin(b),z+0*b],-1),.017,col,1.2*a*af);L.lampe(x,y,z,col,2.2*a*af,.6)
    if t<t1: L.gnist(x+r*math.cos(v1),y+r*math.sin(v1),z,.05,col,a,bag=True)
def lysboble(L,T,txt,x,y,z,st,t,t0,h=.10,col=VARM,t1=99.,dx=0.,hold=.11,b=1.2,f='lille'):
    """taleboble, der popper op. Fladen bag teksten er moerk, saa den kan laeses"""
    if not t0<=t<t1+.2: return
    q=back(lin(t,t0,t0+.16),2.2)*(1-ind(t,t1,t1+.18,2));
    if q<=.02: return
    P=T.st[0];L.fyld(np.stack([x+st*q*P[:,0],y+st*q*P[:,1],0*P[:,0]+z],-1),.78*min(1,q));L.tegn(T,x,y,z-.01,st*q,p=ud(t,t0,t0+hold),w=.016,col=col,lys=.45,hoved=False,bag=False);tekst3(L,txt,x+dx*st*q,y+.17*st*q,z-.01,h*st*q,f,hvidt(col,.3),b*lin(t,t0+.04,t0+.10),bag=False)
def om_midt(T,cx,cy,x,y,st,rot):
    """placering, saa tegningen drejer om (cx,cy) i stedet for foden"""
    c,s=math.cos(rot),math.sin(rot);return x-st*(cx*c-cy*s),y-st*(cx*s+cy*c)
def linspr(L,x0,x1,y,z,t,t0,n=60,v=2.,col=VARM,s=1,d=.5,g=2.4,w=.0075,a=1.):
    """gnister fra en snor eller kant, der springer: de starter spredt langs linjen"""
    q=t-t0
    if not 0<q<d*1.4: return
    R=R_(s)
    for i in range(n):
        f=R.random();x=ln(x0,x1,f);th=R.uniform(0,2*math.pi);k=R.uniform(.25,1.)*v;li=d*R.uniform(.5,1.2)
        if q>li: continue
        u=np.linspace(max(0,q-.08),q,6);X=x+k*math.cos(th)*u;Y=y+k*math.sin(th)*u-.5*g*u*u;m=Y>0
        if m.sum()>2: L.rum(np.stack([X,Y,z+.3*R.uniform(-1,1)*u],-1)[m],w,col,a*(1-q/li)**.7*R.uniform(.6,1.3),bag=bool(i%2))
def ringspr(L,x,y,z,r,t,t0,n=60,v=1.3,col=VARM,s=1,d=.45,g=2.6,w=.007,a=1.):
    """draaber fra en ring, der brister: de starter paa kanten og flyver udad"""
    q=t-t0
    if not 0<q<d*1.4: return
    R=R_(s)
    for i in range(n):
        th=R.uniform(0,2*math.pi);k=R.uniform(.3,1.)*v;li=d*R.uniform(.6,1.2)
        if q>li: continue
        u=np.linspace(max(0,q-.09),q,6);e=r+k*u*(1-.35*u/li);X=x+e*math.cos(th)+.12*k*math.sin(th*3)*u;Y=y+e*math.sin(th)-.5*g*u*u;m=Y>0
        if m.sum()>2: L.rum(np.stack([X,Y,0*X+z],-1)[m],w,col,a*(1-q/li)**.7*R.uniform(.6,1.3),bag=bool(i%2))
# ---------- overgange (A, B er lineaert lys, p 0-1) ----------
GX,GY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def _skal(I,s,cx,cy,v=0.,kant=cv2.BORDER_REFLECT_101): M=cv2.getRotationMatrix2D((cx,cy),v,s);return cv2.warpAffine(I,M,(I.shape[1],I.shape[0]),flags=cv2.INTER_LINEAR,borderMode=kant)
def _straal(I,s,v,cx,cy,n=5):
    """radialt/spiral-sloer: halve oploesning, gentagen midling"""
    J=cv2.resize(I,(W//2,H//2),interpolation=cv2.INTER_AREA)
    for i in range(n): f=.5**(i+1);J=.5*(J+_skal(J,s**f,cx/2,cy/2,v*f))
    return cv2.resize(J,(W,H),interpolation=cv2.INTER_LINEAR)
def ov_zoom(A,B,p,cx=540,cy=1000):
    if p<.5: q=p/.5;return _straal(_skal(A,1+.5*q*q,cx,cy),1+1.3*q,0,cx,cy)*(1+.5*q)
    q=(1-p)/.5;return _straal(_skal(B,1+.22*q,cx,cy),1+.8*q*q+.001,0,cx,cy)*(1+.5*q)
def ov_spiral(A,B,p,cx=540,cy=960,r=1.):
    if p<.5: q=p/.5;return _straal(_skal(A,1+.35*q*q,cx,cy,50*q*q*r),1+.25*q,70*q*r,cx,cy)*(1+.35*q)
    q=(1-p)/.5;return _straal(_skal(B,1+.35*q*q,cx,cy,-50*q*q*r),1+.25*q+.001,-60*q*r,cx,cy)*(1+.35*q)
def _skub(I,d,ak,k):
    M=np.float32([[1,0,d if ak==0 else 0],[0,1,d if ak==1 else 0]]);J=cv2.warpAffine(I,M,(W,H),borderMode=cv2.BORDER_REFLECT_101);k=max(1,int(k)|1);return cv2.blur(cv2.blur(J,(k,1) if ak==0 else (1,k)),(max(1,k//2|1),1) if ak==0 else (1,max(1,k//2|1)))
def ov_pisk(A,B,p,r=1,ak=0):
    """kameraet pisker til siden (ak 0) eller op/ned (ak 1): lysene bliver til streger"""
    L_=W if ak==0 else H
    if p<.5: q=p/.5;return _skub(A,-r*L_*.75*q**2.2,ak,L_*.55*q)*(1+.25*q)
    q=(1-p)/.5;return _skub(B,r*L_*.75*q**2.2,ak,L_*.55*q)*(1+.25*q)
def _poly(P,bl_=0.):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(np.asarray(P)*8).astype(np.int32)],255,cv2.LINE_AA,3);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),bl_) if bl_>0 else m
def ov_lukker(A,B,p,n=7):
    """kameraets lukker: bladene lukker sig og aabner paa den naeste scene"""
    q=1-abs(p-.5)/.5;I=A if p<.5 else B;r=1150*(1-q)**1.15-6;rot=.9*q+(0 if p<.5 else .5)
    if r<=2: return I*0+np.array([.002,.0016,.0012],np.float32)
    a=np.arange(n)/n*2*np.pi+rot;m=_poly(np.stack([540+r*np.cos(a),960+r*np.sin(a)],-1),1.2);o=I*m[...,None]
    K=np.zeros((H,W),np.uint8)
    for v in a: x,y=540+r*math.cos(v),960+r*math.sin(v);d=v+math.pi/2+math.pi/n+.25;cv2.line(K,(int(x),int(y)),(int(x+2600*math.cos(d-math.pi)),int(y+2600*math.sin(d-math.pi))),255,3,cv2.LINE_AA)
    bl=(1-m)*(.010+.006*np.sin(np.arctan2(GY-960,GX-540)*n/2+rot*3)**2);return o+(bl+K.astype(np.float32)/255*(1-m)*.10)[...,None]*np.array([1.,.86,.68],np.float32)
def ov_stang(A,B,p,r=1):
    """en LED-stang fejer hen over billedet og fremkalder den naeste scene"""
    x=ln(-40,W+40,p if r>0 else 1-p);m=np.clip((x-GX)/6*r+.5,0,1)[...,None];o=A*(1-m)+B*m*(1+1.6*np.exp(-np.clip((x-GX)*r,0,None)/110)[...,None]);d=np.abs(GX-x);l=np.exp(-(d/5.)**2)*(6*(.45+.55*(np.sin(GY*2*np.pi/26)>-.2)))+np.exp(-d/60.)*.35;return o+l[...,None]*np.array([1.,.84,.60],np.float32)
def ov_ring(A,B,p,cx=540,cy=900,col=(1.,.52,.16)):
    """ringen af ild vokser, og den naeste scene er inde i den"""
    r=1250*p**1.7+4;d=np.hypot(GX-cx,GY-cy);w=np.arctan2(GY-cy,GX-cx);u=6*np.sin(w*9+p*20)+4*np.sin(w*17-p*31);m=np.clip((r+u-d)/5+.5,0,1)[...,None];o=A*(1-m)+B*m;l=np.exp(-((d-r-u)/7)**2)*5+np.exp(-np.abs(d-r)/46)*.8*(.6+.4*np.sin(w*41+d*.05));return o+(l*(1-p*.6))[...,None]*np.array(col,np.float32)
def ov_blitz(A,B,p):
    """blitz: et øjeblik overeksponeret (varmt, ikke helt hvidt), saa fremkaldes den naeste"""
    w=np.array([1.,.80,.52],np.float32)
    if p<.22: return A*(1+3*(p/.22)**2)+.24*(p/.22)**2*w
    q=(p-.22)/.78;return B*(1+3.2*(1-q)**3)+.26*(1-q)**4*w
def ov_flad(A,B,p,P,c,z=2.6): return ov_motiv(A,B,p,P,c[0],c[1],z,0)
def ov_dobbelt(A,B,p): a=math.cos(p*math.pi/2)**.8;b=math.sin(p*math.pi/2)**.8;return np.maximum(A*a,B*b)+.25*np.minimum(A*a,B*b)
def ov_draabe(A,B,p,cx=540,cy=1250):
    """en draabe: ringen paa vandet bryder lyset, og bag den ligger den naeste scene"""
    r=1500*p**1.25;d=np.hypot(GX-cx,(GY-cy));u=(d-r)/62;b=np.exp(-u*u)*np.cos(u*2.4)*46*(1-p*.5);X=GX+(GX-cx)/np.maximum(d,1)*b;Y=GY+(GY-cy)/np.maximum(d,1)*b;A=cv2.remap(A,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);B=cv2.remap(B,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);m=np.clip((r-d)/16+.5,0,1)[...,None];return A*(1-m)+B*m+(np.exp(-(u*1.6)**2)*.16*(1-p))[...,None]*np.array([1.,.84,.6],np.float32)
def ov_laek(A,B,p,r=1):
    """lys, der er sluppet ind i kameraet: en varm flaade gaar over filmen"""
    x=ln(-.5,1.5,p if r>0 else 1-p)*W;s=GX+GY*.16-150+70*np.sin(GY/310.);d=(s-x)/330;l=np.exp(-d*d)*1.15+np.exp(-((s-x-120)/90)**2)*.6;m=np.clip((x-s)/160*r+.5,0,1)[...,None];return A*(1-m)+B*m+l[...,None]*np.array([1.,.34,.06],np.float32)
def ov_loeb(A,B,p,sd=1.):
    """hele billedet loeber ned som vaad maling af lys"""
    q=.5+.26*np.sin(GX*.013+sd)+.17*np.sin(GX*.037+sd*2)+.035*np.sin(GX*.081+sd*3);e=np.clip(p*1.9-q*.9,0,1.2);f=e*e*(3-2*np.minimum(e,1));Y=GY-f*(H+260);J=cv2.remap(A,GX,np.maximum(Y,0),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=np.clip(Y/10+.5,0,1)[...,None];k=(np.exp(-(Y/26)**2)*(f>0.01)*1.5)[...,None]*np.array([1.,.74,.40],np.float32);return J*m+B*(1-m)+k
def ov_dyk(A,B,p):
    """kameraet dykker: vandlinjen loeber op over linsen og ned igen"""
    q=math.sin(math.pi*p);h=H*(1.08-1.25*q);y=h+22*np.sin(GX*.012+p*9)+11*np.sin(GX*.031-p*14);I=A if p<.5 else B;b=(GX*0+np.sin(GY*.02+p*22)*14);J=cv2.remap(cv2.blur(I,(9,9)),GX+b,GY+b*.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);dy=np.clip((GY-y)/900,0,1)[...,None];U=J*np.array([.42,.40,.30],np.float32)*(1-.75*dy)+np.array([.012,.011,.007],np.float32);m=np.clip((GY-y)/5+.5,0,1)[...,None];return I*(1-m)+U*m+(np.exp(-((GY-y)/7)**2)*.42)[...,None]*np.array([1.,.86,.62],np.float32)
def ov_motiv(A,B,p,P,cx,cy,z=7.,rot=0.):
    """kameraet flyver ind gennem et motiv: inden for omridset P (px) ligger den naeste scene"""
    e=p*p*(3-2*p);s=math.exp(math.log(z)*e**1.35);J=_skal(A,s,cx,cy,rot*e,cv2.BORDER_REPLICATE);Q=(np.asarray(P,float)-[cx,cy]);c_,s_=math.cos(math.radians(-rot*e)),math.sin(math.radians(-rot*e));Q=np.stack([Q[:,0]*c_-Q[:,1]*s_,Q[:,0]*s_+Q[:,1]*c_],-1)*s+[cx,cy]
    tx_,ty_=540-cx,960-cy;Q=Q+[tx_*e*.0,ty_*e*.0];m=(_poly(np.clip(Q,-9000,9000),1.5)*min(1.,p*6))[...,None];b=_skal(B,1.28-.28*e,540,960);return J*(1-m)+b*m
def ov_boerste(A,B,p,s=1):
    """den naeste scene males ind med en bred lysboerste"""
    n=5;m=np.zeros((H,W),np.float32);k=np.zeros((H,W),np.float32)
    for i in range(n):
        q=lin(p,i*.15,i*.15+.38)
        if q<=0: continue
        yc=H*(i+.5)/n;h=H/n*.66;r=1 if (i+s)%2 else -1;x=q*(W+260)-130;x=x if r>0 else W-x;yy=GY-yc-60*np.sin(GX/420+i);fi=np.sin(GY*.42+i)*2+np.sin(GY*.17+i*2)*5+np.sin(GY*.041+i*3)*17;a=np.clip(((x-GX)*r+fi)/14+.5,0,1)*np.clip((h-np.abs(yy)+fi*.3)/10+.5,0,1);m=np.maximum(m,a);k=np.maximum(k,np.exp(-(((x-GX)*r+fi)/26)**2)*np.clip((h-np.abs(yy)+fi*.3)/18,0,1)*(q<1))
    m=np.maximum(m,lin(p,.88,1.))[...,None];return A*(1-m)+B*m+(k*.85+cv2.GaussianBlur(k,(0,0),24)*.35)[...,None]*np.array([1.,.80,.50],np.float32)
def ov_and(A,B,p,r=1):
    """en and svoemmer helt taet forbi linsen"""
    a=np.load(AND+'/and_10_090.npy');al=a[...,9].astype(np.float32)/255;S=2650;x0=ln(-S*.98,W+S*.02,p);x0=x0 if r>0 else W-x0-S;M=np.float32([[S/460*(1 if r>0 else -1),0,x0 if r>0 else x0+S],[0,S/460,H*.62-S*.52]]);D=(a[...,3:6].astype(np.float32)/255)**2*4*.42+(a[...,0:3].astype(np.float32)/255)**2*.05;q=np.dstack([cv2.GaussianBlur(D,(0,0),3.),cv2.GaussianBlur(al,(0,0),3.)]);q=cv2.warpAffine(q,M,(W,H));m=np.clip(((x0+S*.45-GX)*r)/60+.5,0,1)[...,None] if r>0 else np.clip((GX-(x0+S*.55))/60+.5,0,1)[...,None];return (A*(1-m)+B*m)*(1-q[...,3:])+q[...,:3]
