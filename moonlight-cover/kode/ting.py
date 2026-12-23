"""ting og steder i blyant: stjerner, bakker, graes, gravsten, kors, hegn, traeer"""
from figur import *
_r=np.random.default_rng(7);STJ=np.stack([_r.uniform(-300,1400,340),_r.uniform(-300,1500,340),_r.uniform(.5,1.,340)**4*2.6+.7,_r.uniform(0,6.28,340)],1)
def stjerner(C,t,al=1.,y1=1300,skift=(0,0),fra=0,til=340):
    for x,y,r,f in STJ[fra:til]:
        x,y=x+skift[0],y+skift[1]
        if y>y1: continue
        X,Y=C.m((x,y))
        if not(2<X<C.W-3 and 2<Y<C.H-3): continue
        v=(.35+.30*math.sin(t*2.2+f*3))*al*min(1.,r/1.6);i,j=int(X),int(Y);q=max(int(r),1);C.I[j:j+q,i:i+q]=np.maximum(C.I[j:j+q,i:i+q],v)
        if r>2.4: C.linje([(x-9,y),(x+10,y)],1.4,v*.7);C.linje([(x,y-9),(x,y+10)],1.4,v*.7)
def kant(P,n=8): return kurve(P,n)
def bakke(C,P,v=.16,bund=2100,al=1.,vin=62,taet=.62,lys=.55,graes=0,sd=1,t=0.,gh=26,toning=520):
    """bakke: skraveret flade under kurven P med en lys kant af maaneskin og graesstraa"""
    K=kant(P);Q=np.vstack([K,[(K[-1][0],bund),(K[0][0],bund)]]);y=K[:,1].min();C.flad(Q,.012);C.skrav(Q,v,vin,taet,al,grad=(540,y,1.25,540,y+toning,.10))
    C.linje(K,5,lys*.62,.8,sd)
    if graes:
        r=np.random.default_rng(sd);S=r.uniform(0,1,graes);D=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))];D/=D[-1]
        for s_ in S:
            x=np.interp(s_,D,K[:,0]);y=np.interp(s_,D,K[:,1])+r.uniform(-2,14);h=gh*r.uniform(.5,1.35);b=r.uniform(-.5,.5)+.13*math.sin(t*2+x*.01);C.linje([(x,y),(x+b*h*.45,y-h*.6),(x+b*h*1.1,y-h)],2.6,lys*r.uniform(.45,1.15),1.,r.uniform(0,9))
def gravsten(C,x,y,b,h,v=0.,slags=0,tx=None,sd=0.,al=.8):
    """(x,y) = midt i bunden"""
    with C.k(1.,x,y,v):
        if slags==0: P=[(-b/2,6),(-b/2,-h+b/2)]+[(-math.cos(a)*b/2,-h+b/2-math.sin(a)*b/2) for a in np.linspace(.15,2.99,12)]+[(b/2,-h+b/2),(b/2,6)];C.form(P,R=b*.13,al=al,sd=sd,v=80,ao=12,loft=1.1)
        elif slags==1: w=b*.16;P=[(-w,6),(-w,-h*.52),(-b/2,-h*.52),(-b/2,-h*.74),(-w,-h*.74),(-w,-h),(w,-h),(w,-h*.74),(b/2,-h*.74),(b/2,-h*.52),(w,-h*.52),(w,6)];C.form(P,R=w*.9,al=al,sd=sd,v=85,ao=10)
        else: P=[(-b/2,6),(-b/2,-h*.80),(-b*.30,-h),(b*.30,-h),(b/2,-h*.80),(b/2,6)];C.form(P,R=b*.12,al=al,sd=sd,v=75,ao=12)
        C.form([(-b*.66,14),(-b*.62,-4),(b*.62,-4),(b*.66,14)],R=7,al=al*.8,sd=sd+2,v=0,ao=8)
        if tx:
            from tekst import maske
            M,_,p,w=maske(tx,int(b*.40),0);X,Y=C.m((0,-h*.56));I=C.I;z=C.z
            if z>.3:
                m=cv2.resize(M,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);h_,b_=m.shape;x0,y0=int(X-b_/2),int(Y-h_/2);a,c=max(x0,0),max(y0,0);d,e=min(x0+b_,C.W),min(y0+h_,C.H)
                if d>a and e>c: q=m[c-y0:e-y0,a-x0:d-x0];I[c:e,a:d]*=1-.85*q
def trae(C,x,y,h,t=0.,sd=3,al=.8,dyb=5,vip=1.):
    """noegent trae, der ligner knogler"""
    r=np.random.default_rng(sd)
    def g(p,v,l,w,d):
        n=max(4,6-d//2);P=[np.array(p,float)];a=v
        for k in range(n): a+=r.normal(0,.16)+(-.04*(v+1.57));P.append(P[-1]+np.array([math.cos(a),math.sin(a)])*l/n+np.array([math.sin(t*1.3+d)*.6*d*vip,0]))
        C.kaede(kurve(P,3),np.linspace(w,w*.62,(len(P)-1)*3+1),al,sd+d,6 if d<3 else 3)
        if d<dyb:
            for q in range(2 if d else 3): g(P[-1-(q%2)],a+r.uniform(.28,.75)*(1 if q%2 else -1)*(1 if q<2 else .3),l*r.uniform(.62,.80),w*.62,d+1)
    g((x,y),-1.57,h*.34,h*.030,0)
def ornament(C,x,y,s,v=0.,fl=1,al=.7):
    """kroellet smedejern"""
    with C.k(s,x,y,v):
        P=[];h=0.;p=np.array([0.,0.])
        for k in range(40): u=k/39;h+=.17+.30*u*u;p=p+np.array([math.cos(h),fl*math.sin(h)])*(.16-.10*u);P.append(p.copy())
        C.kaede(P,np.linspace(.06,.035,40),al,1,4)
def kiste(b,h,sk=.24):
    """omrids af en ligkiste set oppefra, midte i (0,0)"""
    return [(-b*.30,-h/2),(b*.30,-h/2),(b/2,-h/2+h*sk),(b*.30,h/2),(-b*.30,h/2),(-b/2,-h/2+h*sk)]
