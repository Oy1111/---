"""Hoveder: stiliseret CC0-hoved -> original karakter med kasket, dreads, øjne, kæde."""
from kit import *

def deform(co,moves):
    """moves: (center, radius(3), delta) med blødt fald"""
    co=co.copy()
    for c,r,d in moves:
        c=np.array(c); r=np.array(r if hasattr(r,'__len__') else (r,)*3); q=((co-c)/r); w=np.clip(1-(q**2).sum(1),0,1)**2; co+=w[:,None]*np.array(d)
    return co
def scale_region(co,c,r,s):
    co=co.copy(); c=np.array(c); r=np.array(r); w=np.clip(1-(((co-c)/r)**2).sum(1),0,1)**2; co=co+(co-c)*(np.array(s)-1)*w[:,None]; return co

class Head:
    """bygger hoved i lokale koordinater (nakkebund ~z=-.04, isse .333, næse mod -y)"""
    def __init__(s,M,src=None,mood='sad',look=(0,0),ears=.62,jaw=1.,nose=1.08,lips=1.1,brow=1.,age=0.,name='head',subdiv=1,neck=True):
        O=hbm(['GEO-head_stylized']); h=O['GEO-head_stylized']; s.M=M; s.root=empty(name)
        eyes=[o for k,o in O.items() if 'eye' in k]; base=h.matrix_world.translation.copy()
        epos=[e.matrix_world.translation-base for e in eyes]
        co=get_co(h.data)
        # ører tættere på og mindre (kasket/dreads skal kunne sidde)
        for sx in (-1,1):
            m=(co[:,0]*sx>.098)&(co[:,2]>.06)&(co[:,2]<.235)&(co[:,1]>-.06); c=np.array([sx*.1,.0,.155]); w=np.clip((co[m,0]*sx-.098)/.02,0,1)[:,None]
            co[m]=co[m]+((c+(co[m]-c)*np.array([ears*.8,ears,ears]))-co[m])*w
        co=scale_region(co,(0,-.165,.135),(.045,.05,.04),(nose,1.02,1.))        # næse
        co=scale_region(co,(0,-.155,.088),(.055,.05,.032),(1.03,1.06,lips))      # læber
        mv=[]
        if mood in('sad','serious'):
            k=1. if mood=='sad' else .45
            for sx in (-1,1):
                mv+=[((sx*.036,-.15,.088),(.02,.03,.018),(0,.001,-.0055*k)),          # mundvige ned
                     ((sx*.02,-.155,.212),(.03,.04,.024),(0,-.002*k,.0075*k)),        # indre bryn op
                     ((sx*.068,-.13,.208),(.03,.05,.024),(0,0,-.0055*k))]             # ydre bryn ned
            mv+=[((0,-.165,.078),(.032,.03,.014),(0,-.0045*k,.002*k))]                # underlæbe frem
        elif mood=='hard':
            for sx in (-1,1): mv+=[((sx*.022,-.155,.208),(.03,.04,.022),(0,-.004,-.0075)),((sx*.036,-.15,.088),(.02,.03,.016),(0,0,-.0035))]
        elif mood=='grin':
            for sx in (-1,1): mv+=[((sx*.038,-.15,.088),(.022,.035,.018),(sx*.005,.003,.0085)),((sx*.066,-.13,.12),(.03,.04,.026),(0,-.005,.006))]
        if age>0:   # ældre: længere ansigt, smallere kinder, kraftigere kæbe
            z=co[:,2]; w=np.clip((.2-z)/.2,0,1)*np.clip((z+.02)/.05,0,1); co[:,2]-=w*.028*age
            for e in epos: pass
            co=scale_region(co,(0,-.05,.03),(.12,.16,.07),(1+.07*age,1.03,1.)); mv+=[((0,-.13,.028),(.05,.05,.04),(0,-.008*age,-.004*age))]
        co=deform(co,mv)
        if jaw!=1.: co=scale_region(co,(0,-.05,.05),(.13,.16,.09),(jaw,1.,1.))
        set_co(h.data,co); h.data.materials.append(M['skin']); h.data.polygons.foreach_set('use_smooth',[True]*len(h.data.polygons))
        h.parent=s.root; h.matrix_parent_inverse=Matrix(); h.location=(0,0,0); h.name=name+'_skin'
        if subdiv: u=h.modifiers.new('s','SUBSURF'); u.levels=subdiv; u.render_levels=subdiv
        s.skin=h; s.co=co; s.eyes=[]
        for e,p in zip(eyes,epos):
            e.parent=s.root; e.matrix_parent_inverse=Matrix(); e.location=p; e.rotation_mode='XYZ'; e.rotation_euler=(-look[1],0,-look[0]); e.name=name+'_eye'
            for x in ('eyew','iris','pupil'): e.data.materials.append(M[x])
            ec=get_co(e.data); rr=np.hypot(ec[:,0],ec[:,2]); f=(rr<.0245)&(ec[:,1]<0); RR=.0384; ec[f,1]=-np.sqrt(np.maximum(RR**2-rr[f]**2,0))-.0012*np.clip(1-(rr[f]/.0215)**2,0,1); set_co(e.data,ec)
            for q in e.data.polygons:
                c=q.center; r=math.hypot(c.x,c.z); q.material_index=(2 if r<.0088 else 1 if r<.0195 else 0) if c.y<0 else 0; q.use_smooth=True
            s.eyes.append(e)
        s.parts=[h]+s.eyes
    def add(s,o):
        o.parent=s.root; o.matrix_parent_inverse=Matrix(); s.parts.append(o); return o
    def bvh(s):
        from mathutils.bvhtree import BVHTree
        me=s.skin.data; return BVHTree.FromPolygons([tuple(v) for v in s.co],[tuple(p.vertices) for p in me.polygons])
    def lids(s,k,mat='skin'):
        """øjenlåg: halvkugle-skal over øjet; k=0 åben .. 1 lukket (kan animeres på rotation_euler[0])"""
        out=[]
        for e in s.eyes:
            V=[];F=[];n=18;m=9;r=.0402
            for i in range(m+1):
                th=math.pi*.5*i/m
                for j in range(n+1): a=math.pi*j/n; V.append((r*math.cos(a),-r*math.sin(a)*math.cos(th),r*math.sin(a)*math.sin(th)))
            for i in range(m):
                for j in range(n): q=i*(n+1)+j; F.append((q,q+1,q+n+2,q+n+1))
            o=mesh('lid',V,F,s.M[mat],True); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.0022; so.offset=1; o.location=e.location; s.add(o); o.rotation_euler=(R(-62)*(1-k)+R(8)*k,0,0); out.append(o)
        return out
    def squeeze(s,z0=.212,k=(.14,.17,.14)):
        co=get_co(s.skin.data); w=np.clip((co[:,2]-z0)/.03,0,1); c0=np.array([0,-.02,.2]); co=co+(c0-co)*np.array(k)*w[:,None]; set_co(s.skin.data,co)
    def cap(s,mat,back=False,tilt=0.,plain=True):
        """kasket: kuppel fra issen + skygge; ingen logoer"""
        V=[];F=[];n=48;m=16; cz=.205
        rx,ry,rz=.1225,.1385,.124
        # skjul panden/issen inde i kasketten
        co=get_co(s.skin.data); w=np.clip((co[:,2]-.212)/.03,0,1)*(1 if not back else 1); c0=np.array([0,-.02,.2]); co=co+(c0-co)*np.array([.14,.17,.14])*w[:,None]; set_co(s.skin.data,co)
        for i in range(m+1):
            th=math.pi/2*i/m
            for j in range(n):
                a=2*math.pi*j/n; e=.50+.10*math.sin(a); fr=max(0,-math.sin(a)); x=rx*math.cos(a)*math.cos(th)**e; y=-.022+ry*math.sin(a)*math.cos(th)**(e-.06*fr); z=cz+rz*math.sin(th)**(1.12-.18*fr)-.012*max(0,math.sin(a))*math.sin(th)
                seam=1-.008*max(0,1-abs(((a*6/(2*math.pi))%1)-.5)*-1)*0
                # paneler: let indsnævring ved 6 sømme
                u=(a*6/(2*math.pi))%1; g=math.exp(-((min(u,1-u))/.035)**2)*.0042*math.cos(th)
                V.append((x*(1-g/rx),y-(-.022)*0-g*math.sin(a),z))
        for i in range(m):
            for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        dome=mesh('capdome',V,F,mat,True); so=dome.modifiers.new('so','SOLIDIFY'); so.thickness=.006; so.offset=1
        # kant-bånd
        band=torus('capband',1,.0,mat); bpy.data.objects.remove(band)
        bp=[(rx*1.012*math.cos(2*math.pi*k/40),-.022+ry*1.012*math.sin(2*math.pi*k/40),cz+.004) for k in range(40)]; b1=curve('capband',bp,.0042,mat,cyclic=True)
        # skygge (brim)
        V=[];F=[];nu,nv=26,9
        for i in range(nu+1):
            a=math.pi*(.12+.76*i/nu)
            for j in range(nv+1):
                f=j/nv; ext=.118*(math.sin(math.pi*(i/nu))**.62)*f; x=(rx*1.0+ext*.42)*math.cos(a); y=-.022-(ry*1.0+ext)*math.sin(a)
                droop=.030*f**1.4*(abs(math.cos(a))**2)*1.6+.010*f; V.append((x,y,cz+.004-droop))
        for i in range(nu):
            for j in range(nv): q=i*(nv+1)+j; F.append((q,q+1,q+nv+2,q+nv+1))
        br=mesh('brim',V,F,mat,True); so=br.modifiers.new('so','SOLIDIFY'); so.thickness=.0055; so.offset=0; ss=br.modifiers.new('s','SUBSURF'); ss.levels=ss.render_levels=1
        btn=uvs('button',.0075,mat,(0,-.022,cz+rz+.002),scale=(1,1,.55))
        # syninger på skyggen
        P=[dome,b1,br,btn]
        for r_ in (.35,.6,.85):
            pts=[]
            for i in range(nu+1):
                a=math.pi*(.14+.72*i/nu); ext=.118*(math.sin(math.pi*(i/nu))**.62)*r_; dr=.030*r_**1.4*(abs(math.cos(a))**2)*1.6+.010*r_; pts.append(((rx+ext*.42)*math.cos(a),-.022-(ry+ext)*math.sin(a),cz+.0082-dr))
            P.append(curve('stitch',pts,.0008,mat))
        piv=empty('cap'); s.add(piv); th=R(-3)+tilt if not back else R(-7); rot=Euler((th,0,math.pi if back else 0)); piv.rotation_euler=rot; c0=Vector((0,-.022,.215)); piv.location=c0-rot.to_matrix()@c0+Vector((0,-.004 if not back else -.004,-.004))
        for o in P: o.parent=piv; o.matrix_parent_inverse=Matrix(); s.parts.append(o)
        s.capobj=piv; return piv
    def beanie(s,mat,fold=True):
        s.squeeze(.205,(.20,.22,.12))
        V=[];F=[];n=72;m=22;cz=.2;rx,ry,rz=.124,.140,.158
        for i in range(m+1):
            th=math.pi/2*i/m
            for j in range(n):
                a=2*math.pi*j/n; rib=1+.012*math.cos(j*math.pi)*math.cos(th); V.append((rx*rib*math.cos(a)*math.cos(th)**.8,-.02+ry*rib*math.sin(a)*math.cos(th)**.8,cz+rz*math.sin(th)))
        for i in range(m):
            for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        o=mesh('beanie',V,F,mat,True); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.008; so.offset=1; s.add(o)
        V=[];F=[];q=6
        for i in range(q+1):
            f=i/q; bul=math.sin(math.pi*f)*.007
            for j in range(n): a=2*math.pi*j/n; rib=1+.016*math.cos(j*math.pi); V.append(((rx+.008+bul)*rib*math.cos(a),-.02+(ry+.008+bul)*rib*math.sin(a),cz-.012+.052*f))
        for i in range(q):
            for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        b=mesh('fold',V,F,mat,True); so=b.modifiers.new('so','SOLIDIFY'); so.thickness=.006; so.offset=1; s.add(b); 
        for x in (o,b): x.rotation_euler=(R(-8),0,0)
        return o
    def dreads(s,mat,n=34,length=(.12,.2),r=.0088,seed=3,tips=None,top=False,front=True,rings=None,spread=1.,zroot=.232,skipface=.62):
        """tvundne dreads fra under kasketten; tips = guld-ringe på nogle"""
        rnd=random.Random(seed); out=[]
        roots=[]
        for k in range(n):
            a=2*math.pi*(k+rnd.uniform(-.25,.25))/n; f=-math.sin(a)          # f=1 lige foran
            if f>skipface and not top: continue
            roots.append((a,zroot+rnd.uniform(-.006,.006),1.))
            if rnd.random()<.75: roots.append((a+math.pi/n,zroot-.028+rnd.uniform(-.006,.006),.97))
        for a,z,m in roots:
            f=-math.sin(a); L=rnd.uniform(*length)*(1-.18*max(0,f)); x0=.116*m*math.cos(a); y0=-.02+.129*m*math.sin(a)
            pts=[];rad=[];N=14; ox,oy=math.cos(a),math.sin(a); sw=rnd.uniform(-.018,.018); bend=rnd.uniform(.6,1.2)
            for i in range(N+1):
                u=i/N; out_=(.030*math.sin(min(1,u*1.7)*math.pi/2)+.012*u)*spread*bend
                pts.append((x0+ox*out_+sw*u*u*(-oy)+.0025*math.sin(u*9+a*7),y0+oy*out_+sw*u*u*ox+.0025*math.cos(u*8+a*5),z-L*u+.012*math.sin(math.pi*min(1,u*2))))
                rad.append((1.05-.28*u)*(1+.13*math.sin(u*N*2.4+a*9)))
            rad[-1]*=.6
            # to tvundne strenge -> rebagtig dread
            o=twist('dread',pts,r,rad,mat,turns=L*42,seed=rnd.random()*6); s.add(o); out.append(o)
            if rings and rnd.random()<.33:
                i=int(N*rnd.uniform(.55,.85)); p=Vector(pts[i]); d=(Vector(pts[i+1])-Vector(pts[i-1])).normalized()
                t=ringtube('cuff',p,d,r*1.32,.016,rings); s.add(t)
        s.dread=out; return out
    def twists(s,mat,n=150,length=(.035,.06),r=.0075,seed=5):
        """hårkappe + korte twists over hele issen (fade i siderne)"""
        from mathutils.bvhtree import BVHTree
        rnd=random.Random(seed); co=get_co(s.skin.data); bv=s.bvh(); out=[]
        for i in range(n):
            u=(i+.5)/n; ph=math.acos(1-u*.92); a=i*2.399963; d=Vector((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph))); c=Vector((0,-.015,.195)); hit=bv.ray_cast(c+d*.4,-d)
            if hit[0] is None: continue
            p=hit[0]; nn=hit[1]
            if p.z<.225 and p.y<-.02: continue
            if p.z<.20 : continue
            if p.y<-.135 : continue
            L=rnd.uniform(*length); t=Vector((rnd.uniform(-.5,.5),rnd.uniform(-.5,.5),0)); dr=(nn*.9+t*.7+Vector((0,-.25 if p.y<-.05 else 0,0))).normalized(); pts=[]; rad=[]
            for k in range(6):
                q=k/5; pts.append(p+dr*L*q*(1-.15*q)+Vector((0,0,-.030*q*q)));rad.append(1.15-.45*q)
            s.add(twist('tw',pts,r,rad,mat,turns=1.6,seed=rnd.random()*6,k=9,sub=3))
    def beard(s,mat,style='goatee',t=.0034):
        """skæg som pålagt ler: område af huden, pustet op med blød kant"""
        me=apply_all(s.skin) if False else None
        o=s.skin.copy(); o.data=s.skin.data.copy(); link(o); o.parent=None; o.matrix_world=Matrix(); o.modifiers.clear(); u=o.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=2; me=apply_all(o); bpy.data.objects.remove(o)
        co=get_co(me); N=np.empty(len(co)*3); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3); x,y,z=np.abs(co[:,0]),co[:,1],co[:,2]
        chin=1-np.sqrt((x/.034)**2+((z-.034)/.030)**2+((y+.135)/.075)**2)                      # hage
        mus=np.minimum(1-np.abs(z-(.1050-.22*np.maximum(x-.020,0)))/.0062,(.037-x)/.014)*(y<-.125)
        side=np.minimum(1-np.abs(x-.041)/.0065,np.minimum((z-.045)/.01,(.092-z)/.01))*(y<-.10)
        jaw=np.minimum(np.minimum((.052+.62*np.maximum(x-.045,0)-z)/.022,(z+.012)/.016),(.02-y)/.02)*(x>.0)
        f={'goatee':np.maximum(np.maximum(chin,mus),side*.9),'full':np.maximum(np.maximum(np.maximum(chin,mus),side),jaw),'chin':chin,'must':mus}[style]
        # mund friholdes
        lip=1-np.sqrt((x/.036)**2+((z-.088)/.0125)**2); f=np.where((lip>0)&(y<-.12),-1,f); w=np.clip(f/.38,0,1); w=w*w*(3-2*w)
        nz=np.array([mnoise.noise(Vector((p[0]*230,p[1]*230,p[2]*120))) for p in co]); co2=co+N*(.0002+w*t*(1+.38*nz))[:,None]; keep=f>0.0; idx=-np.ones(len(co),int); k=np.where(keep)[0]; idx[k]=np.arange(len(k))
        F=[tuple(int(idx[i]) for i in p.vertices) for p in me.polygons if all(keep[i] for i in p.vertices)]; b=mesh('beard',co2[k],F,mat,True); s.add(b); return b
    def housependant(s,mat,p,sc=1.):
        """lille guldhus som vedhæng"""
        m=MB(); w,h,d=.020*sc,.022*sc,.005*sc
        o=MB(); V=[(-w,0),(w,0),(w,h),(w*1.25,h),(0,h*2.05),(-w*1.25,h),(-w,h)]; n=len(V); vv=[(x,-d,z) for x,z in V]+[(x,d,z) for x,z in V]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        a=mesh('house',vv,F,mat); b=a.modifiers.new('b','BEVEL'); b.width=.0018*sc; b.segments=2
        dk=mesh('door',[(-w*.28,-d*1.25,0.001),(w*.28,-d*1.25,0.001),(w*.28,-d*1.25,h*.62),(-w*.28,-d*1.25,h*.62)],[(0,1,2,3)],s.M['dark'])
        wi=[mesh('win',[(x-w*.16,-d*1.25,h*.95),(x+w*.16,-d*1.25,h*.95),(x+w*.16,-d*1.25,h*1.25),(x-w*.16,-d*1.25,h*1.25)],[(0,1,2,3)],s.M['dark']) for x in (0,)]
        ring=torus('ring',.006*sc,.0018*sc,mat,(0,0,h*2.05+.006*sc),(R(90),0,0),16,8)
        e=empty('pend'); s.add(e); e.location=p
        for x in [a,dk,ring]+wi: x.parent=e; x.matrix_parent_inverse=Matrix(); s.parts.append(x)
        e.location=Vector(p)-Vector((0,0,h*2.05+.010*sc)); return e
    def chain(s,mat,R0=(.105,.10),z=(-.012,-.10),link=.0135,wire=.0036,yc=-.022,n=None,front_drop=1.):
        """kæde om halsen: sammenhængende led langs en ellipse der hænger foran"""
        pts=[]; K=400
        for i in range(K):
            a=2*math.pi*i/K; f=(1-math.sin(a))/2 # f=1 foran (-y)
            x=R0[0]*math.cos(a)*(1+.05*f); y=yc+R0[1]*math.sin(a)*(1+.18*f); zz=z[0]+(z[1]-z[0])*f**2.2; pts.append(Vector((x,y,zz)))
        return s._links(pts,mat,link,wire,closed=True)
    def _links(s,pts,mat,link,wire,closed=False):
        objs=links(pts,mat,link,wire,closed); s.add(objs); return objs

def links(pts,mat,link,wire,closed=False,name='chain'):
    """flade 'cuban'-led samlet i ét mesh"""
    d=[0]
    P=pts+[pts[0]] if closed else pts
    for i in range(1,len(P)): d.append(d[-1]+(P[i]-P[i-1]).length)
    L=d[-1]; n=max(3,int(L/(link*1.02))); V=[];F=[]
    def at(x):
        x=min(max(x,0),L-1e-6); i=max(0,np.searchsorted(d,x)-1); u=(x-d[i])/(d[i+1]-d[i]+1e-9); return P[i].lerp(P[i+1],u)
    nu,nv=14,7
    for k in range(n):
        x=(k+.5)*L/n; c=at(x); t=(at(min(L,x+link*.4))-at(max(0,x-link*.4))).normalized(); up=Vector((0,-.3,1)); b=t.cross(up).normalized(); nn=b.cross(t).normalized()
        # led skiftevis kippet +/-35 grader om tangenten
        ang=R(42 if k%2 else -42); u1=b*math.cos(ang)+nn*math.sin(ang); u2=t.cross(u1); base=len(V)
        for i in range(nu):
            a=2*math.pi*i/nu; ex=link*.78*math.cos(a); ey=link*.5*math.sin(a); cen=c+t*ex+u1*ey; rad=(t*math.cos(a)*.5+u1*math.sin(a)*.78).normalized()
            for j in range(nv): q=2*math.pi*j/nv; V.append(cen+rad*wire*math.cos(q)+u2*wire*math.sin(q))
        for i in range(nu):
            for j in range(nv): F.append((base+i*nv+j,base+((i+1)%nu)*nv+j,base+((i+1)%nu)*nv+(j+1)%nv,base+i*nv+(j+1)%nv))
    return mesh(name,V,F,mat,True)
def frames(pts):
    T=[(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(i-1,0)])).normalized() for i in range(len(pts))]; n=T[0].orthogonal().normalized(); N=[n]
    for i in range(1,len(pts)): n=(n-T[i]*n.dot(T[i])).normalized(); N.append(n)
    return T,N
def twist(name,pts,r,rad,mat,turns=6,seed=0.,k=12,sub=5):
    """rør med to-strenget snoning"""
    # opsampling (catmull)
    P=[Vector(p) for p in pts]; Q=[];RR=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for j in range(sub):
            u=j/sub; Q.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)); RR.append(rad[i]*(1-u)+rad[i+1]*u)
    Q.append(P[-1]); RR.append(rad[-1]); T,N=frames(Q); V=[];F=[];n=len(Q)
    for i,q in enumerate(Q):
        B=T[i].cross(N[i]); ph=2*math.pi*turns*i/n+seed
        for j in range(k):
            a=2*math.pi*j/k; w=r*RR[i]*(.80+.26*abs(math.cos(a-ph))); V.append(q+(N[i]*math.cos(a)+B*math.sin(a))*w)
    for i in range(n-1):
        for j in range(k): F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    F.append(tuple(range(k))[::-1]); F.append(tuple((n-1)*k+j for j in range(k))); return mesh(name,V,F,mat,True)
def ringtube(name,c,d,r,h,mat):
    n=16; a0=d.orthogonal().normalized(); b0=d.cross(a0); V=[];F=[]
    prof=[(-.5,1.),(-.5,1.16),(-.3,1.24),(.3,1.24),(.5,1.16),(.5,1.)]
    for z,m in prof:
        for j in range(n): a=2*math.pi*j/n; V.append(c+d*h*z+(a0*math.cos(a)+b0*math.sin(a))*r*m)
    for i in range(len(prof)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    return mesh(name,V,F,mat,True)
def std_mats():
    return dict(mask=clay('mask',.012,.85,.6),skin=clay('skin',.082,.38,.26),eyew=flat('eyew',(.62,.61,.59),.16),iris=flat('iris',(.035,.03,.028),.12),pupil=flat('pupil',.003,.08),cloth=clay('cloth',.075,.72,.5),dark=clay('darkcloth',.022,.66,.45),light=clay('lightcloth',.30,.8,.45,tint=(1,.985,.96)),hair=clay('hair',.018,.5,.5),gold=gold())
if __name__=='__main__':
    sc=reset(); M=std_mats()
    H=Head(M,mood='sad',look=(R(0),R(10))); H.cap(M['dark']); H.dreads(M['hair'],rings=M['gold']); H.chain(M['gold'])
    ang=[0,38,90]; roots=[H.root]
    # tre visninger via tre kameraer -> kopier træet
    def dup(root,a,x):
        e=empty('e',(x,0,0)); e.rotation_euler=(0,0,a)
        def rec(o,p):
            n=o.copy(); link(n); n.parent=p; n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
            for c in o.children: rec(c,n)
        rec(root,e)
    dup(H.root,R(38),.46); dup(H.root,R(90),.95)
    area('k',(-.9,-1.3,1.1),(.3,0,.15),24,.6); area('r',(1.7,.9,.7),(.4,0,.15),20,.4); world(sc,s=.75)
    setup_render(sc,1600,760,16); camera(sc,(.46,-2.7,.15),(.46,0,.135),lens=62).data.sensor_fit='HORIZONTAL'
    shot(sc,'test/hero3.jpg')
