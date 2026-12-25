from studio import *
import scipy.ndimage as nd
G=lambda a,s:nd.gaussian_filter(a.astype(np.float32),s)
def sm(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
@ting
def ske():
    """spiseske i staal, 20 cm, skaftet mod hoejre"""
    s=60; W,H=int(20.4*s),int(5.2*s); X,Y=np.meshgrid((np.arange(W)+.5)/s-.2,(np.arange(H)+.5)/s-2.6)
    bl=6.6; u=np.clip(X/bl,0,1); wb=2.15*np.sqrt(np.clip(1-(2*u-1)**2,0,1))*(1-.16*(2*u-1)); wh=np.interp(X,[5.6,6.6,7.6,11,17,19.2,19.9],[1.5,.62,.40,.42,.86,1.02,.95]); en=np.clip((X-19)/.98,0,1); wh=wh*np.sqrt(np.clip(1-en**2.4,0,1)); hw=np.where(X<5.6,wb,np.maximum(np.where(X<bl,wb,0),wh*sm(5.2,6.6,X))); hw=G(hw,(0,6)); hw=np.where((X<0)|(X>19.97),0,hw)
    m=np.clip((hw-np.abs(Y))*s/2+.5,0,1)*(hw>.03); q=np.clip(np.abs(Y)/np.maximum(hw,.05),0,1)
    ryg=np.interp(X,[0,1.5,3.4,5.6,7.2,9,12,16,19.9],[1.15,.98,.92,1.25,2.0,2.3,2.1,1.35,.55]); skaal=1.28*np.sqrt(np.clip(1-(2*u-1)**2,0,1))*(1-q**2)*(X<bl); kant=.09*sm(.80,.95,q)*(X<bl)*(1-sm(.96,1.,q)); skaft=.20*(1-q**2)*sm(6.,7.5,X)-.06*sm(.0,.5,1-q)*0; rand=-.10*sm(.9,1,q)
    Z=ryg-skaal+kant+skaft+rand; Z=G(Z,2.0); Z+=.06-Z[m>.5].min(); hoejde(Z,W/s,mat((.74,.74,.75),.16,1.,bump=(9,.03,.02)),m,1); foto('ske',20.4,5.2,46)
@ting
def redningskrans(): hent('lifebuoy',79,rot=(90,0,0)); foto('redningskrans',84,84,10.5)
@ting
def krus():
    """oelkrus med hank og skum. Det laener sig lidt, saa man ser baade skummet og det gyldne oel gennem glasset"""
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); g=glas((.965,.985,.975)); L=[]; n=160; V=[];F=[]; pr=[(0,0),(4.3,0),(4.6,.4),(4.7,1.2),(4.68,11.6),(4.5,12.6),(4.42,12.9),(4.22,12.9),(4.12,12.5),(4.05,1.9),(3.7,1.3),(0,1.3)]
    for r,z in pr:                                                                          # facetter i glasset som paa et rigtigt oelkrus
        k=.13*math.exp(-((z-6.2)/4.6)**6) if r>4.4 else 0; V+=[((r-k*(.5+.5*math.cos(10*2*math.pi*i/n)))*math.cos(2*math.pi*i/n),(r-k*(.5+.5*math.cos(10*2*math.pi*i/n)))*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for j in range(len(pr)-1): F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); me.validate(); me.update(); L.append(ob(me,g))
    L.append(roer([(4.3,0,11.4),(5.7,0,11.9),(7.9,0,10.9),(8.3,0,7),(7.8,0,3.0),(5.6,0,2.0),(4.3,0,2.5)],.72,g))
    L.append(dreje([(0,1.22),(3.80,1.22),(4.13,1.92),(4.17,10.9),(0,10.9)],mat((.96,.44,.022),.12,trans=.12,ior=1.34,sss=.25)))   # oellet roerer glasset; ellers bliver lyset kastet tilbage, og man ser det ikke
    s=80; n=int(8.25*s); X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); r=np.hypot(X,Y); rg=np.random.default_rng(4); Z=10.9+2.0*np.sqrt(np.clip(1-r**2*.80,0,1)); B=np.zeros((n,n),np.float32)
    for R,k,d in ((15,120,.13),(9,700,.085),(5,3000,.05),(2.6,9000,.028)):
        q=np.zeros((n,n),np.float32); xi,yi=rg.integers(0,n,k),rg.integers(0,n,k)
        for x,y in zip(xi,yi): cv2.circle(q,(int(x),int(y)),int(max(1,R*rg.uniform(.6,1.3))),float(rg.uniform(.4,1)),-1,cv2.LINE_AA)
        B-=d*G(q,R*.16)
    q=G(rg.standard_normal((n,n)),30); B+=.30*q/q.std()*.6; L.append(hoejde(Z+B,8.25,mat((.90,.80,.60),.7,sss=.12),np.clip((1-r)*n/4,0,1),1))
    for o in L: o.parent=e
    e.rotation_euler=(math.radians(17),0,0); e.location=(-1.6,1.9,1.4); foto('krus',15.4,13.6,56)
