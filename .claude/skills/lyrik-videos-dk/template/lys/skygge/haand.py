"""HAENDER: en rigtig haand med 15 led. Stilling -> punkter -> omrids og tykkelse. Alt er tal, saa enhver haandstilling kan laves og glides til den naeste.
Haandens egne akser: x = mod tommelfingeren, y = mod fingerspidserne, z = ud af haandfladen. Laengde: 1 = fra haandled til langfingerens spids."""
import os,numpy as np,numba as nb,scipy.sparse as sp
H_=os.path.dirname(os.path.abspath(__file__));D=os.environ.get('HAAND',os.path.join(H_,'data'))
F=('Index','Middle','Ring','Pinky');f32=np.float32
def en(v): return v/np.linalg.norm(v)
def rot(ax,g):
    a=np.radians(g);x,y,z=en(np.array(ax,float));c,s=np.cos(a),np.sin(a);C=1-c;return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def euler(rx,ry,rz): return rot((0,0,1),rz)@rot((0,1,0),ry)@rot((1,0,0),rx)
def loop_del(P_n,T):
    """Loop-underdeling som matrix: glattere omrids. Giver (S,T2)"""
    E={};
    for a,b,c in T:
        for i,j,k in((a,b,c),(b,c,a),(c,a,b)): E.setdefault((min(i,j),max(i,j)),[]).append(k)
    r,c,v=[],[],[];nabo=[set() for _ in range(P_n)];rand=[[] for _ in range(P_n)]
    for (i,j),o in E.items():
        nabo[i].add(j);nabo[j].add(i)
        if len(o)==1: rand[i].append(j);rand[j].append(i)
    for i in range(P_n):
        if len(rand[i])==2: L=[(i,.75),(rand[i][0],.125),(rand[i][1],.125)]
        elif rand[i] or not nabo[i]: L=[(i,1.)]
        else: n=len(nabo[i]);b=(.625-(.375+.25*np.cos(2*np.pi/n))**2)/n;L=[(i,1-n*b)]+[(j,b) for j in nabo[i]]
        for j,w in L: r.append(i);c.append(j);v.append(w)
    id_={}
    for n,((i,j),o) in enumerate(E.items()):
        q=P_n+n;id_[(i,j)]=q
        for k,w in ([(i,.375),(j,.375),(o[0],.125),(o[1],.125)] if len(o)==2 else [(i,.5),(j,.5)]): r.append(q);c.append(k);v.append(w)
    e=lambda i,j:id_[(min(i,j),max(i,j))]
    T2=np.array([t for a,b,c_ in T for t in((a,e(a,b),e(c_,a)),(e(a,b),b,e(b,c_)),(e(c_,a),e(b,c_),c_),(e(a,b),e(b,c_),e(c_,a)))]);return sp.csr_matrix((v,(r,c)),(P_n+len(E),P_n)),T2
class Arm:
    def __init__(s,hvem='ham',side='R',dele=1,aerme=None,negle=None,smal=1.):
        q=np.load(f'{D}/arm_{hvem}_{side}.npz');P,T,W,B=q['P'],q['T'],q['W'],q['B'];n=[str(x).replace('Left','').replace('Right','') for x in q['navn']];s.n=n;pj={a:B[i][:3,3] for i,a in enumerate(n)}
        # svejs dobbelte punkter (UV-soemme), saa omridset bliver taet
        k=np.round(P,5);_,u,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();P,W=P[u],W[u];T=inv[T];T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
        o=pj['Hand'];y=en(pj['HandMiddle1']-o);x=pj['HandIndex1']-pj['HandPinky1'];x=en(x-y*(x@y));z=np.cross(x,y)
        if side=='L': pass
        R=np.stack([x,y,z]);P=(P-o)@R.T;pj={a:(v-o)@R.T for a,v in pj.items()}
        tip=lambda f:P[W[:,n.index(f'Hand{f}3')]>.6];s.led={}
        for f in F+('Thumb',):
            a,b,c=[pj[f'Hand{f}{i}'] for i in(1,2,3)];t=tip(f);d=en(c-b);e=c+d*np.percentile((t-c)@d,99.);m=t[(t-c)@d>np.percentile((t-c)@d,92)].mean(0);s.led[f]=(a,b,c,m if len(t) else e)
        L=np.linalg.norm(s.led['Middle'][3]);s.led={f:tuple(v/L for v in q_) for f,q_ in s.led.items()};s.P=P/L;s.W=W;s.T=T;s.side=side;s.albue=pj['ForeArm']/L
        # haandfladen skal vende mod +z: i hvile boejer fingrene lidt mod haandfladen
        a,b,c,m=s.led['Middle'];g=(m-c)-en(c-a)*((m-c)@en(c-a));s.spejl=1.
        if g[2]<0: s.P[:,2]*=-1;s.led={f:tuple(v*[1,1,-1] for v in q_) for f,q_ in s.led.items()};s.albue=s.albue*[1,1,-1];s.T=s.T[:,::-1];s.spejl=-1.
        nr=np.zeros_like(s.P);tn=np.cross(s.P[s.T[:,1]]-s.P[s.T[:,0]],s.P[s.T[:,2]]-s.P[s.T[:,0]])
        for k in range(3): np.add.at(nr,s.T[:,k],tn)
        nr/=np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-9);ud_=np.sign((nr*(s.P-s.P.mean(0))).sum(1).mean());s.P=s.P+nr*ud_*(.0085 if hvem=='ham' else -.001);s.hvem=hvem
        s.hvile={}
        for f,(a,b,c,m) in s.led.items():
            sg=[en(b-a),en(c-b),en(m-c)];h=np.cross(sg[0],sg[1])+np.cross(sg[1],sg[2]);kn=np.array([1.,0,0]) if f!='Thumb' else None
            if f=='Thumb': h=en(h) if np.linalg.norm(h)>.05 else np.array([0,0,1.])
            else: h=np.array([-1.,0,0])            # boejning mod haandfladen: y -> +z drejer om -x ... fortegnet faas nedenfor
            fr=[]
            for d in sg: q_=en(h-d*(h@d));fr.append(np.stack([q_,d,np.cross(q_,d)],1))
            s.hvile[f]=fr
        s.S=None
        for _ in range(dele): S,T2=loop_del(len(s.P) if s.S is None else s.S.shape[0],s.T);s.S=S if s.S is None else S@s.S;s.T=T2
        s.T=s.T.astype(np.int32);s.ekstra(aerme if aerme is not None else hvem=='ham',negle if negle is not None else hvem=='hun')
    def ekstra(s,aerme,negle):
        """aerme med manchet og folder (ham), negle (hende). Alt haenger fast i knoglerne"""
        P,T,W=[],[],[];o=0;n=s.n
        def til(p,t,k):
            nonlocal o;w=np.zeros((len(p),len(n)));w[:,n.index(k)]=1;P.append(p);T.append(t+o);W.append(w);o+=len(p)
        def roer(c,rx,rz,M):
            K=40;a=np.arange(K)/K*2*np.pi;p=np.concatenate([np.stack([cx+rx_*np.cos(a),np.full(K,y),cz+rz_*np.sin(a)],1) for (cx,y,cz),rx_,rz_ in zip(c,rx,rz)]);m=len(c);t=[]
            for i in range(m-1):
                for j in range(K): q=i*K+j;r=i*K+(j+1)%K;t+=[(q,r,q+K),(r,r+K,q+K)]
            return p,np.array(t)
        if aerme:
            y=np.linspace(-.42,-3.2,90);e=s.albue;r=np.random.default_rng(5);fo=np.interp(y,np.linspace(-3.2,-.42,30),r.normal(0,1,30));u=np.clip((-.42-y)/.9,0,1);man=(y>-.62)
            rx=.163+np.clip((-.60-y)/.05,0,1)*(.030+.10*u+.012*fo)+np.where(man,.003*np.cos(y*150),0)-.02*np.clip((y+.45)/.03,0,1);rz=rx*np.where(man,.86,.92);c=[(e[0]*(-yy/1.31)*1.,yy,e[2]*(-yy/1.31)) for yy in y];til(*roer(c,rx,rz,0),'ForeArm')
        if negle:
            for f in F+('Thumb',):
                a,b,c,m=s.led[f];d=en(m-c);l=np.linalg.norm(m-c);r=.030 if f!='Pinky' else .025;h=en(np.cross(d,[0,0,1.]));z=np.cross(h,d);y=np.linspace(-.10,.060,12);w=r*np.sqrt(np.clip(1-((y+.03)/.092)**2,0,1))+.002;K=14;an=np.arange(K)/K*2*np.pi;top=m-d*.02;p=np.concatenate([top+d*yy+h*(ww*np.cos(an))[:,None]+z*(ww*.5*np.sin(an)-.012)[:,None] for yy,ww in zip(y,w)]);t=[]
                for i in range(11):
                    for j in range(K): q=i*K+j;r_=i*K+(j+1)%K;t+=[(q,r_,q+K),(r_,r_+K,q+K)]
                til(p,np.array(t),f'Hand{f}3')
        s.eP,s.eT,s.eW=(np.concatenate(P),np.concatenate(T),np.concatenate(W)) if P else (np.zeros((0,3)),np.zeros((0,3),int),np.zeros((0,len(n))));s.T0=s.T;nb_=(s.S.shape[0] if s.S is not None else len(s.P));s.T=np.concatenate([s.T,s.eT+nb_]).astype(np.int32)
    def stil(s,p):
        """p = dict(Index=(spred,b1,b2,b3), ..., Thumb=(ud,op,rul,b2,b3), led=(boej,side)). Grader. Giver punkter i haandens akser"""
        n=s.n;R={};O={};I=np.eye(3)
        R['Hand'],O['Hand']=I,(np.zeros(3),np.zeros(3))
        for f in F:
            sp_,b1,b2,b3=p.get(f,(0,0,0,0));a,b,c,m=s.led[f];ud=np.array([np.sin(np.radians(sp_)),np.cos(np.radians(sp_)),0.]);h=np.cross(ud,[0,0,1.]);h=-en(h);pos=a;k=0.
            for i,(b_,(j0,j1)) in enumerate(zip((b1,b2,b3),((a,b),(b,c),(c,m)))):
                k+=b_;d=ud*np.cos(np.radians(k))+np.array([0,0,1.])*np.sin(np.radians(k));fr=np.stack([h,d,np.cross(h,d)],1);Rg=fr@s.hvile[f][i].T;nm=f'Hand{f}{i+1}';R[nm]=Rg;O[nm]=(j0,pos);pos=pos+Rg@(j1-j0)
        ud,op,rul,b2,b3=p.get('Thumb',(45,10,0,10,10));a,b,c,m=s.led['Thumb'];d=np.array([np.sin(np.radians(ud))*np.cos(np.radians(op)),np.cos(np.radians(ud))*np.cos(np.radians(op)),np.sin(np.radians(op))]);h0=en(np.cross(d,[0,0,1.]));h=rot(d,rul)@h0;pos=a;B=s.hvile['Thumb'];Rk=I
        for i,(b_,(j0,j1)) in enumerate(zip((0,b2,b3),((a,b),(b,c),(c,m)))):
            Rk=rot(h,-b_)@Rk;dd=Rk@d;hh=h;fr=np.stack([hh,dd,np.cross(hh,dd)],1);Rg=fr@s.tomrum(i).T;nm=f'HandThumb{i+1}';R[nm]=Rg;O[nm]=(j0,pos);pos=pos+Rg@(j1-j0)
        bo,si=p.get('led',(0,0));R['ForeArm']=rot((1,0,0),bo)@rot((0,0,1),si);O['ForeArm']=(np.zeros(3),np.zeros(3));R['Arm']=R['ForeArm'];O['Arm']=O['ForeArm']
        s.led_nu={k:(v[1],R[k]) for k,v in O.items()}
        def skin(P0,W0):
            P=np.zeros_like(P0)
            for i,nm in enumerate(n):
                w=W0[:,i]
                if len(w)==0 or w.max()<=0: continue
                Rg=R[nm];a,b=O[nm];P+=w[:,None]*((P0-a)@Rg.T+b)
            return P
        P=skin(s.P,s.W);P=s.S@P if s.S is not None else P;return np.concatenate([P,skin(s.eP,s.eW)]) if len(s.eP) else P
    def tomrum(s,i):
        """tommelfingerens hvileramme: haengselaksen er lodret paa dens egen boejning"""
        a,b,c,m=s.led['Thumb'];sg=[en(b-a),en(c-b),en(m-c)];d=sg[i];h0=en(np.cross(sg[0],[0,0,1.]));h=en(h0-d*(h0@d));return np.stack([h,d,np.cross(h,d)],1)
@nb.njit(fastmath=True,cache=True)
def _fyld(X,Y,Z,T,w,h,z0,z1):
    for t in range(T.shape[0]):
        a,b,c=T[t];xa,ya,xb,yb,xc,yc=X[a],Y[a],X[b],Y[b],X[c],Y[c];A=(xb-xa)*(yc-ya)-(xc-xa)*(yb-ya)
        if abs(A)<1e-6: continue
        i0=max(0,int(np.floor(min(xa,xb,xc)-.5)));i1=min(w-1,int(np.ceil(max(xa,xb,xc)-.5)));j0=max(0,int(np.floor(min(ya,yb,yc)-.5)));j1=min(h-1,int(np.ceil(max(ya,yb,yc)-.5)));q=1./A;za,zb,zc=Z[a],Z[b],Z[c]
        for j in range(j0,j1+1):
            y=j+.5
            for i in range(i0,i1+1):
                x=i+.5;u=((xb-x)*(yc-y)-(xc-x)*(yb-y))*q;v=((xc-x)*(ya-y)-(xa-x)*(yc-y))*q;r=1.-u-v
                if u>=-1e-4 and v>=-1e-4 and r>=-1e-4:
                    z=u*za+v*zb+r*zc
                    if z<z0[j,i]: z0[j,i]=z
                    if z>z1[j,i]: z1[j,i]=z
def omrids(P,T,w,h,ss=2):
    """punkter i billedpunkter (x,y,z) -> (maske 0-1, tykkelse, naermeste z). ss = overtegning"""
    import cv2
    z0=np.full((h*ss,w*ss),1e9,f32);z1=np.full((h*ss,w*ss),-1e9,f32);_fyld((P[:,0]*ss).astype(f32),(P[:,1]*ss).astype(f32),P[:,2].astype(f32),T,w*ss,h*ss,z0,z1);m=(z1>-1e8);t=np.where(m,z1-z0,0).astype(f32)
    if ss>1: return cv2.resize(m.astype(f32),(w,h),interpolation=cv2.INTER_AREA),cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA),z0
    return m.astype(f32),t,z0
def paa(P,x,y,st,rx=0,ry=0,rz=0,spejl=False):
    """haandens punkter til skaermen: haandled i (x,y), st = laengden i billedpunkter. rz>0 drejer med uret. rx vipper fremad, ry drejer om sin egen laengdeakse"""
    Q=P@euler(rx,ry,0).T;q=Q.copy();q[:,0]*=-1 if spejl else 1;q[:,1]*=-1;a=np.radians(rz);c,s=np.cos(a),np.sin(a);X=q[:,0]*c-q[:,1]*s;Y=q[:,0]*s+q[:,1]*c;return np.stack([X*st+x,Y*st+y,q[:,2]*st],1)
