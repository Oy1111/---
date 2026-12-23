"""tegnemotoren: hvid blyant og hvid maling paa sort papir som paa coveret. Alt skrives i én lysstyrke-flade I (0-1). Hver form har runding, lys kant, blyantstreger paa langs og en moerk skygge ud paa det, der ligger bag"""
import numpy as np,numba as nb,cv2,math,os,json
cv2.setNumThreads(1)
HER=os.path.dirname(os.path.abspath(__file__));KS=os.environ.get('KS',os.path.join(HER,'..'));FT=os.environ.get('FT',HER+'/ttf/')
W,H,FPS,N=1080,1920,30,1634;TOT=N/FPS;SL=TOT/108;D0=.085
kl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
def gl(x,a=0.,b=1.): u=kl((x-a)/(b-a));return u*u*(3-2*u)
def lin(x,a=0.,b=1.): return kl((x-a)/(b-a))
ud=lambda x,p=3.:1-(1-kl(x))**p
ind=lambda x,p=3.:kl(x)**p
def fj(x,d=5.5,w=11.): return 0. if x<=0 else 1-math.exp(-d*x)*math.cos(w*x)
def slag(t,k=7.): return math.exp(-k*(((t-D0)/SL)%1)*SL)
def takt(t,k=4.): return math.exp(-k*(((t-D0)/(4*SL))%1)*4*SL)
mix=lambda a,b,u:a+(b-a)*u
def ryst(t,L,f=9.): return sum(a*math.exp(-f*(t-q)) for q,a in L if 0<=t-q<.7)
F32=np.float32
# ---------------------------------------------------------------- papir og blyant
def _tex():
    r=np.random.default_rng(5);k=np.fft.rfft
    def bl(a,s,ax):
        n=a.shape[ax];f=np.fft.rfftfreq(n);g=np.exp(-2*(np.pi*f*s)**2);sh=[1,1];sh[ax]=len(g);return np.fft.irfft(np.fft.rfft(a,axis=ax)*g.reshape(sh),n,axis=ax)
    nm=lambda a:((a-a.mean())/a.std()*.19+.5).clip(0,1).astype(F32)
    a_=lambda q:(q-q.mean())/q.std();s=nm(a_(bl(bl(r.random((512,2048)),15,1),.95,0))+.75*a_(bl(bl(r.random((512,2048)),5.5,1),.7,0))+.55*a_(bl(bl(r.random((512,2048)),3.2,1),3.2,0)));t=nm(bl(bl(r.random((1024,1024)),.85,0),.85,1)+.8*bl(bl(r.random((1024,1024)),2.6,0),2.6,1))
    return s,t
STR,TAND=_tex()
@nb.njit(inline='always',fastmath=True)
def _streg(S,u,v):
    """blyantstreger: u paa langs (px), v paa tvaers (px)"""
    u=u*.9;v=v*1.15;ui=int(math.floor(u));vi=int(math.floor(v));fu=u-ui;fv=v-vi;a=S[vi&511,ui&2047];b=S[vi&511,(ui+1)&2047];c=S[(vi+1)&511,ui&2047];d=S[(vi+1)&511,(ui+1)&2047];return (a*(1-fu)+b*fu)*(1-fv)+(c*(1-fu)+d*fu)*fv
@nb.njit(inline='always',fastmath=True)
def _lys(nx,ny,nz,lx,ly,lz,tex):
    """coverets lys: bloed runding fra maanen og en lys kant, der er staerkest paa maanens side"""
    d=nx*lx+ny*ly+nz*lz;d=d if d>0 else 0.;e=(1-nz-.30)/.70;e=e if e>0 else 0.;e=e*e*(3-2*e);q=math.sqrt(lx*lx+ly*ly)+1e-6;s=.5+.5*(nx*lx+ny*ly)/q
    k=(.46-nz)/.36;k=0. if k<0 else 1. if k>1 else k;return (.035+.80*d**1.3+e*(.05+.55*s*s))*(.70+.60*tex)+k*k*(.05+.46*s*s)*(.80+.40*tex)
@nb.njit(fastmath=True,cache=True)
def _knogle(I,S,x0,y0,x1,y1,k0,ra,rb,k1,lx,ly,lz,al,sd,ao,mid):
    H_,W_=I.shape;dx=x1-x0;dy=y1-y0;L=math.sqrt(dx*dx+dy*dy)+1e-6;dx/=L;dy/=L;m=int(max(k0,k1,ra,rb)+ao+3);n0=int(k0)+3;nn=int(L+k0+k1)+8;w=np.empty(nn)
    for i in range(nn):
        u=i-n0;s=ra+(rb-ra)*min(max(u/L,0.),1.) if 0<=u<=L else 0.
        t=u/L;s=s*(1-.10*math.sin(min(max(t,0.),1.)*math.pi));a=k0*k0-u*u;b=k1*k1-(u-L)**2;a=math.sqrt(a) if a>0 else 0.;b=math.sqrt(b) if b>0 else 0.;h=max(a,b);g=max(4.0,.62*(k0 if u<L*.5 else k1))
        w[i]=max(s,h)+max(g-abs(s-h),0.)**2/(4*g)*(1. if min(s,h)>0 else 0.)
    ya=max(int(min(y0,y1)-m),0);yb=min(int(max(y0,y1)+m)+1,H_);xa=max(int(min(x0,x1)-m),0);xb=min(int(max(x0,x1)+m)+1,W_)
    for y in range(ya,yb):
        for x in range(xa,xb):
            px=x+.5-x0;py=y+.5-y0;u=px*dx+py*dy;v=-px*dy+py*dx;f=u+n0;i=int(math.floor(f))
            if u<-k0-ao or u>L+k1+ao: continue
            if i<1 or i>=nn-2: ww=0.;dw=0.
            else: g=f-i;ww=w[i]*(1-g)+w[i+1]*g;dw=(w[i+1]-w[i-1])*.5
            av=abs(v);q=ww-av
            if q<=-.5 or ww<=.3:
                if ao>0:
                    uc=min(max(u,0.),L);dd=math.sqrt((u-uc)**2+v*v)-max(ww,min(k0,ra) if u<L*.5 else min(k1,rb));z=1-max(dd,0.)/ao
                    if z>0: I[y,x]*=1-.80*z*z
                continue
            a=min(q+.5,1.);nv=v/ww;nv=min(max(nv,-.999),.999);nz=math.sqrt(1-nv*nv);dw=min(max(dw,-2.5),2.5);r=1/math.sqrt(1+dw*dw);nu=-dw*r;nv*=r;nz*=r
            te=_streg(S,u+sd*331.7,v+sd*97.3);en=2*u/L-1;i_=_lys(nu*dx-nv*dy,nu*dy+nv*dx,nz,lx,ly,lz,te)*al*(1-mid+mid*min(en*en,1.));ka=min(q/2.4,1.);i_*=.12+.88*ka
            I[y,x]=I[y,x]*(1-a)+i_*a
@nb.njit(fastmath=True,cache=True)
def _kaede(I,S,P,R,lx,ly,lz,al,sd,ao,B):
    """roer gennem punkterne P med radius R (ribben, haar, grene, ledninger). B = lysstyrke pr. punkt"""
    H_,W_=I.shape;n=len(P)
    if ao>0:
        for k in range(n-1):
            x0,y0=P[k];x1,y1=P[k+1];dx=x1-x0;dy=y1-y0;L2=dx*dx+dy*dy+1e-9;m=max(R[k],R[k+1])+ao+1
            for y in range(max(int(min(y0,y1)-m),0),min(int(max(y0,y1)+m)+1,H_)):
                for x in range(max(int(min(x0,x1)-m),0),min(int(max(x0,x1)+m)+1,W_)):
                    px=x+.5-x0;py=y+.5-y0;u=min(max((px*dx+py*dy)/L2,0.),1.);d=math.sqrt((px-u*dx)**2+(py-u*dy)**2)-(R[k]+(R[k+1]-R[k])*u);z=1-max(d,0.)/ao
                    if z>0:
                        g=1-.62*z*z*(.55 if n>3 else 1.)
                        I[y,x]*=g
    s=0.
    for k in range(n-1):
        x0,y0=P[k];x1,y1=P[k+1];dx=x1-x0;dy=y1-y0;L2=dx*dx+dy*dy+1e-9;L=math.sqrt(L2);m=max(R[k],R[k+1])+1.5
        for y in range(max(int(min(y0,y1)-m),0),min(int(max(y0,y1)+m)+1,H_)):
            for x in range(max(int(min(x0,x1)-m),0),min(int(max(x0,x1)+m)+1,W_)):
                px=x+.5-x0;py=y+.5-y0;u=(px*dx+py*dy)/L2
                if (u<0 and k>0) or (u>1 and k<n-2 and u>1+R[k+1]/L): continue
                u=min(max(u,0.),1.);ex=px-u*dx;ey=py-u*dy;d=math.sqrt(ex*ex+ey*ey);r=R[k]+(R[k+1]-R[k])*u;q=r-d
                if q<=-.5: continue
                a=min(q+.5,1.);z=min(d/max(r,.3),.999);nz=math.sqrt(1-z*z);c=z/(d+1e-6);sg=1. if -ex*dy+ey*dx>0 else -1.;te=_streg(S,s+u*L+sd*331.7,sg*d+sd*97.3);i_=_lys(ex*c,ey*c,nz,lx,ly,lz,te)*al*(B[k]+(B[k+1]-B[k])*u)*(.15+.85*min(q/min(2.2,r*.5+.2),1.))
                I[y,x]=I[y,x]*(1-a)+i_*a
        s+=L
@nb.njit(fastmath=True,cache=True)
def _kugle(I,S,cx,cy,rx,ry,c,s,lx,ly,lz,al,sd,ao):
    H_,W_=I.shape;m=max(rx,ry)+ao+2
    for y in range(max(int(cy-m),0),min(int(cy+m)+1,H_)):
        for x in range(max(int(cx-m),0),min(int(cx+m)+1,W_)):
            px=x+.5-cx;py=y+.5-cy;u=(px*c+py*s)/rx;v=(-px*s+py*c)/ry;d=math.sqrt(u*u+v*v);q=(1-d)*min(rx,ry)
            if q<=-.5:
                if ao>0:
                    z=1+q/ao
                    if z>0: I[y,x]*=1-.80*z*z
                continue
            a=min(q+.5,1.);d=min(d,.999);nz=math.sqrt(1-d*d);nu=u*min(rx,ry)/rx;nv=v*min(rx,ry)/ry;g=math.sqrt(nu*nu+nv*nv+1e-9);z=math.sqrt(1-nz*nz);nu*=z/g;nv*=z/g
            te=_streg(S,(u*rx)+sd*331.7,v*ry+sd*97.3);i_=_lys(nu*c-nv*s,nu*s+nv*c,nz,lx,ly,lz,te)*al*(.12+.88*min(q/2.4,1.));I[y,x]=I[y,x]*(1-a)+i_*a
@nb.njit(fastmath=True,cache=True)
def _flade(I,S,M,NX,NY,x0,y0,lx,ly,lz,al,sd,ca,sa,br,AL):
    """form med runding (NX,NY) lagt i billedet. ca,sa = blyantens retning"""
    H_,W_=I.shape;h,w=M.shape
    for j in range(max(0,-y0),min(h,H_-y0)):
        for i in range(max(0,-x0),min(w,W_-x0)):
            a=M[j,i]
            if a<=.003: continue
            nx=NX[j,i];ny=NY[j,i];nz=1/math.sqrt(1+nx*nx+ny*ny);te=_streg(S,(i*ca+j*sa)+sd*331.7,(-i*sa+j*ca)*br+sd*97.3);i_=_lys(nx*nz,ny*nz,nz,lx,ly,lz,te)*al*AL[j,i];I[y0+j,x0+i]=I[y0+j,x0+i]*(1-a)+i_*a
class Lys:
    """maanen som lampe: sted paa skaermen (z = hvor langt foran), styrke"""
    def __init__(s,x=200.,y=200.,z=700.,g=1.,ao=1.): s.x,s.y,s.z,s.g,s.ao=x,y,z,g,ao
    def mod(s,x,y,z=0.): a,b,c=s.x-x,s.y-y,s.z-z;q=1/math.sqrt(a*a+b*b+c*c);return a*q,b*q,c*q
def knogle(I,l,p,q,k0,ra,rb,k1,al=1.,sd=0.,ao=12.,mid=.22): x,y,z=l.mod((p[0]+q[0])/2,(p[1]+q[1])/2);_knogle(I,STR,float(p[0]),float(p[1]),float(q[0]),float(q[1]),float(k0),float(ra),float(rb),float(k1),x,y,z,al*l.g,float(sd),float(ao)*l.ao,float(mid))
def kaede(I,l,P,R,al=1.,sd=0.,ao=10.,B=None):
    P=np.asarray(P,np.float64);R=np.broadcast_to(np.asarray(R,np.float64),(len(P),)).copy();B=np.ones(len(P)) if B is None else np.asarray(B,np.float64);m=P.mean(0);x,y,z=l.mod(m[0],m[1]);_kaede(I,STR,P,R,x,y,z,al*l.g,float(sd),float(ao)*l.ao,B)
def kugle(I,l,x,y,rx,ry=None,v=0.,al=1.,sd=0.,ao=12.): a,b,c=l.mod(x,y);v=math.radians(v);_kugle(I,STR,float(x),float(y),float(rx),float(ry or rx),math.cos(v),math.sin(v),a,b,c,al*l.g,float(sd),float(ao)*l.ao)
def kurve(P,n=10,luk=False):
    P=np.asarray(P,np.float64);m=len(P);Q=np.vstack([P[-1],P,P[0],P[1%m]]) if luk else np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);u=np.linspace(0,1,n,endpoint=False)[:,None];O=[]
    for i in range(1,len(Q)-2): a,b,c,d=Q[i-1:i+3];O.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    if not luk: O.append(P[-1:])
    return np.concatenate(O)
_fc={}
def form(I,l,P,R=26.,al=1.,sd=0.,v=90.,ao=14.,hul=(),br=1.,loft=1.,grad=None,noegle=None):
    """flade med rund kant (R = kantens bredde): poleret form af et omrids. hul = omrids, der skaeres ud. v = blyantens retning. grad = (x0,y0,a0,x1,y1,a1) lysstyrke hen over formen"""
    P=np.asarray(P,np.float64);ao=ao*l.ao;mg=int(ao)+3;x0,y0=int(math.floor(P[:,0].min()))-mg,int(math.floor(P[:,1].min()))-mg;x1,y1=int(math.ceil(P[:,0].max()))+mg,int(math.ceil(P[:,1].max()))+mg;HH,WW=I.shape;x0,y0=max(x0,-160),max(y0,-160);x1,y1=min(x1,WW+160),min(y1,HH+160)
    if x1<=x0 or y1<=y0: return
    M=np.zeros((y1-y0,x1-x0),np.uint8);sh=lambda Q:[np.round((np.asarray(Q)-[x0,y0])*16).astype(np.int32)];cv2.fillPoly(M,sh(P),255,cv2.LINE_AA,4)
    for h in hul: cv2.fillPoly(M,sh(h),0,cv2.LINE_AA,4)
    d=cv2.distanceTransform((M>127).astype(np.uint8),cv2.DIST_L2,5);R=max(R,2.);e=np.clip(1-d/R,0,1);hg=np.sqrt(np.clip(1-e*e,0,1))*R*loft;hg=cv2.GaussianBlur(hg,(0,0),max(1.,R*.07));NX=-cv2.Sobel(hg,cv2.CV_32F,1,0,ksize=3)/8;NY=-cv2.Sobel(hg,cv2.CV_32F,0,1,ksize=3)/8
    if ao>0:
        u=cv2.distanceTransform((M<=127).astype(np.uint8),cv2.DIST_L2,3);z=np.clip(1-u/ao,0,1);z*=z;a,b,c,g=max(x0,0),max(y0,0),min(x1,WW),min(y1,HH)
        if c>a and g>b: I[b:g,a:c]*=1-.80*z[b-y0:g-y0,a-x0:c-x0]
    AL=.15+.85*np.clip(d/2.4,0,1)
    if grad is not None: gx0,gy0,a0,gx1,gy1,a1=grad;q=(gx1-gx0)**2+(gy1-gy0)**2;yy,xx=np.mgrid[y0:y1,x0:x1].astype(F32);u=np.clip(((xx-gx0)*(gx1-gx0)+(yy-gy0)*(gy1-gy0))/q,0,1);AL=AL*(a0+(a1-a0)*u*u*(3-2*u))
    m=P.mean(0);x,y,z=l.mod(m[0],m[1]);v=math.radians(v);_flade(I,STR,M.astype(F32)/255,NX.astype(F32),NY.astype(F32),x0,y0,x,y,z,al*l.g,float(sd),math.cos(v),math.sin(v),float(br),AL.astype(F32))
# ---------------------------------------------------------------- hovedet: coverets maske-kranie
@nb.njit(inline='always',fastmath=True)
def _ss(a,b,x): u=(x-a)/(b-a);u=0. if u<0 else 1. if u>1 else u;return u*u*(3-2*u)
@nb.njit(inline='always',fastmath=True)
def _oej2(x,y,sg):
    """omridset af oejenhulen (hesteskoen paa coveret): rund foroven, smal forneden, skraat udad"""
    x=x*sg-.405;y=y-.36;c,s=.985,.174;x,y=x*c+y*s,-x*s+y*c;r1,r2,h=.285,.165,.50;y+=.22;b=(r1-r2)/h;a=math.sqrt(1-b*b);ax=abs(x);k=-ax*b+y*a
    if k<0: return math.sqrt(ax*ax+y*y)-r1
    if k>a*h: return math.sqrt(ax*ax+(y-h)**2)-r2
    return ax*a+y*b-r1
@nb.njit(inline='always',fastmath=True)
def _hoved(x,y,z,gab,tom=False):
    """afstand til kraniet, og hvad det er: 0 knogle, 1 oejeaeble/laag, 2 riller under masken"""
    n=_ss(.05,1.15,y);wx=.99-.36*n;wz=1.03-.27*n;ry=1.17 if y<0 else 1.34;k=math.sqrt((x/wx)**2+(y/ry)**2+(z/wz)**2);d=(k-1)*.66
    d=max(d,(y-1.02+.10*abs(x))*.9);o=_oej2(x,y,1. if x>0 else -1.);h=max(o,.40-z);a=-h;q=max(.055-abs(d-a),0.)/.055;d=max(d,a)+q*q*.055*.25;m=0
    sg=1. if x>0 else -1.;ex=x*sg-.385;ey=y-.40;ez=z-.44;e=(math.sqrt((ex/.225)**2+(ey/.43)**2+(ez/.30)**2)-1)*.20
    if e<d and not tom: d=e;m=1
    if y>.70:
        L=1.42+.42*gab;th=math.atan2(x,z);r=math.sqrt((x/.47)**2+((z-.02)/.40)**2);f=(r-1-.085*math.cos(th*17))*.36;f=max(f,y-L);f=max(f,.72-y)
        if f<d: d=f;m=2
    return d,m
@nb.njit(fastmath=True,cache=True)
def _kranie(I,S,cx,cy,s,ro,ya,pi,lid,gx,gy,gab,lx,ly,lz,al,sd,ao,vred,tom):
    H_,W_=I.shape;cr,sr=math.cos(ro),math.sin(ro);cy_,sy_=math.cos(ya),math.sin(ya);cp,sp=math.cos(pi),math.sin(pi);m=s*(1.95+.45*gab);kx,ky=lx*cr+ly*sr,-lx*sr+ly*cr
    for Y in range(max(int(cy-m),0),min(int(cy+m)+1,H_)):
        for X in range(max(int(cx-m),0),min(int(cx+m)+1,W_)):
            px=(X+.5-cx)/s;py=(Y+.5-cy)/s;x=px*cr+py*sr;y=-px*sr+py*cr
            if x*x/1.5+((y-.2)/1.75)**2>1.25: continue
            z=1.35;hit=False;mi=9.;mm=0
            for _ in range(46):
                # kamera -> hoved: foerst nik (pi), saa drej (ya)
                y1=y*cp-z*sp;z1=y*sp+z*cp;x2=x*cy_-z1*sy_;z2=x*sy_+z1*cy_;d,mm=_hoved(x2,y1,z2,gab,tom)
                if d<mi: mi=d
                if d<.0035: hit=True;break
                z-=max(d*.92,.004)
                if z<-1.5: break
            if not hit:
                q=1-mi*s/ao if ao>0 else 0.
                if q>0: I[Y,X]*=1-.80*q*q
                continue
            e=.006;dx=_hoved(x2+e,y1,z2,gab,tom)[0]-_hoved(x2-e,y1,z2,gab,tom)[0];dy=_hoved(x2,y1+e,z2,gab,tom)[0]-_hoved(x2,y1-e,z2,gab,tom)[0];dz=_hoved(x2,y1,z2+e,gab,tom)[0]-_hoved(x2,y1,z2-e,gab,tom)[0];g=1/math.sqrt(dx*dx+dy*dy+dz*dz+1e-12);dx*=g;dy*=g;dz*=g
            a=dx*cy_+dz*sy_;c=-dx*sy_+dz*cy_;nx=a;ny=dy*cp+c*sp;nz=-dy*sp+c*cp;nz=min(max(nz,0.),1.)
            te=_streg(S,y1*s*1.0+x2*s*.35+sd*331.7,x2*s+sd*97.3);A=1.
            if mm==0:
                sg=1. if x2>0 else -1.;o=_oej2(x2,y1,sg)
                if z2>.1:
                    if o>-.01 and o<.052: A=1.+1.15*(1-abs(o-.018)/.034 if abs(o-.018)<.034 else 0.)                 # den hvide kant om oejenhulen
                    elif o<=-.01: A=.20
                if y1>.93: A*=.75
                i=_lys(nx,ny,nz,kx,ky,lz,te)*A
                if z2>.1 and 0<=o<.045: i+=.16*(1-o/.045)
            elif mm==1:
                sg=1. if x2>0 else -1.;ex=x2*sg-.385;ey=y1-.40;o=_oej2(x2,y1,sg);k=(ex/.225)**2;ll=.17-.44*lid+.05*k+vred*ex*.9;lb=.185+.10*max(lid-.6,0.)-.03*k;dyb=.30+.70*_ss(.0,.10,-o)
                if ey<ll-.012: i=_lys(nx,ny,nz,kx,ky,lz,te)*.92*dyb*(1.45 if ey>ll-.035 else 1.)
                elif ey>lb+.012: i=_lys(nx,ny,nz,kx,ky,lz,te)*1.30*dyb
                elif lid<.05: i=.01
                else:
                    pxx=ex*sg-gx*.085;pyy=ey+.02-gy*.13;r=math.sqrt(pxx*pxx+pyy*pyy);i=(.62+.30*nz)*dyb*(.85+.3*te)
                    if ey<ll+.05: i*=.45
                    if r<.082: i=.015
                    if (pxx+.028)**2+(pyy+.030)**2<.00055: i=1.
            else:
                th=math.atan2(x2,z2);f=.5+.5*math.cos(th*17);i=_lys(nx,ny,nz,kx,ky,lz,te)*(.22+.95*f*f)*(.10+.90*_ss(1.0,1.16,y1))*(1-_ss(1.22+.42*gab,1.42+.42*gab,y1))*.85
            q=mi if hit else 0.;I[Y,X]=i*al
def kranie(I,l,x,y,s,ro=0.,ya=0.,pi=0.,lid=0.,blik=(0.,0.),gab=0.,al=1.,sd=0.,ao=18.,vred=0.,tom=False):
    """(x,y) = midten af kraniet, s = halv bredde i px, ro/ya/pi = haeld, drej, nik i grader, lid 0-1 = hvor aabne oejnene er, blik = (-1..1), gab = hvor meget 'munden' straekker sig"""
    a,b,c=l.mod(x,y);R=math.radians;_kranie(I,STR,float(x),float(y),float(s),R(ro),R(ya),R(pi),float(lid),float(blik[0]),float(blik[1]),float(gab),a,b,c,al*l.g,float(sd),float(ao)*l.ao,float(vred),bool(tom))
# ---------------------------------------------------------------- faerdigt billede
_P=[(0.,(13,13,14)),(.10,(26,28,31)),(.25,(52,58,64)),(.45,(98,107,117)),(.65,(146,157,169)),(.85,(198,208,220)),(1.,(236,241,247))]
LUT=np.stack([np.interp(np.linspace(0,1,1024),[p[0] for p in _P],[p[1][k] for p in _P]) for k in (2,1,0)],1).astype(F32)
@nb.njit(fastmath=True,cache=True)
def _faerdig(I,T,L,G,O,ox,oy,neg,vig):
    h,w=I.shape
    for y in range(h):
        for x in range(w):
            i=I[y,x];t=T[(y+oy)&1023,(x+ox)&1023];i=i*(1+.55*(t-.5)*(1.25-min(i,1.)))+(t-.5)*.016+G[y,x];i*=1-vig*(((x-540)/900.)**2+((y-960)/1500.)**2)*.55
            i=min(max(i,0.),1.);i=i if neg<=0 else i*(1-neg)+(.985-i*1.02+(t-.5)*.05)*neg;k=min(max(i,0.),1.)*1023;j=int(k);f=k-j;q=min(j+1,1023)
            for c in range(3): O[y,x,c]=L[j,c]*(1-f)+L[q,c]*f+.5
def faerdig(I,n,glo=None,neg=0.,vig=1.):
    """lysstyrke -> coverets farver: papirets tand, svag dis og moerke hjoerner. glo = lysende dis (halv stoerrelse eller fuld). neg = 1 giver sort blyant paa hvidt papir"""
    r=np.random.default_rng(300+(n//4)%5);O=np.empty((H,W,3),np.uint8);G=np.zeros_like(I) if glo is None else glo if glo.shape==I.shape else cv2.resize(glo,(W,H),interpolation=cv2.INTER_LINEAR);_faerdig(I,TAND,LUT,G.astype(F32),O,int(r.integers(1024)),int(r.integers(1024)),float(neg),float(vig));return O
def ny(v=0.): return np.full((H,W),v,F32)
# ---------------------------------------------------------------- arket: billede, lampe, dis og kamera i ét
from contextlib import contextmanager
@nb.njit(fastmath=True,cache=True)
def _maane(I,S,K,cx,cy,r,ro,fx,fz,al,bag,ao,lc=1.,ls=0.,kun=False):
    H_,W_=I.shape;n=K.shape[0];c,s=math.cos(ro),math.sin(ro);m=r+ao+2
    for y in range(max(int(cy-m),0),min(int(cy+m)+1,H_)):
        for x in range(max(int(cx-m),0),min(int(cx+m)+1,W_)):
            px=(x+.5-cx)/r;py=(y+.5-cy)/r;d=math.sqrt(px*px+py*py);q=(1-d)*r
            if q<=-.5: continue
            a=min(q+.5,1.);u=px*c+py*s;v=-px*s+py*c;fi=(u*.499+.5)*(n-1);fj_=(v*.499+.5)*(n-1);i=min(max(int(fi),0),n-2);j=min(max(int(fj_),0),n-2);gx=fi-i;gy=fj_-j
            k=(K[j,i]*(1-gx)+K[j,i+1]*gx)*(1-gy)+(K[j+1,i]*(1-gx)+K[j+1,i+1]*gx)*gy;nz=math.sqrt(max(1-d*d,0.));L=(px*lc+py*ls)*fx+nz*fz;L=min(max(L*2.6+.12,0.),1.)
            if kun: a*=min(L*4.,1.)
            te=_streg(S,x*.94-y*.34,x*.34+y*.94);w=k*(.80+.40*te)*(.62+.38*nz**.6)*al*(bag+(1-bag)*L);e=max(1-abs(q-2.2)/2.6,0.)*.30*al*L;I[y,x]=I[y,x]*(1-a)+(w+e)*a
MKORT=None
def maanekort():
    global MKORT
    if MKORT is None: MKORT=cv2.imread(HER+'/../dele/maane.png',0).astype(F32)/255
    return MKORT
class Ark:
    """I = lysstyrke, G = dis (1/6 stoerrelse), l = lampe. Kamera: with C.k(zoom,x,y,vinkel): alt indeni tegnes i den verden"""
    def __init__(s,l=None,v=0.,b=W,h=H): s.W,s.H=b,h;s.I=np.full((h,b),v,F32);s.G=np.zeros((h//6,b//6),F32);s.l=l or Lys();s.a,s.b,s.x,s.y=1.,0.,0.,0.;s.z=1.;s.v=0.;s.neg=0.;s.vig=1.
    def m(s,p): return (s.a*p[0]-s.b*p[1]+s.x,s.b*p[0]+s.a*p[1]+s.y)
    def mm(s,P): P=np.asarray(P,np.float64);return np.stack([s.a*P[:,0]-s.b*P[:,1]+s.x,s.b*P[:,0]+s.a*P[:,1]+s.y],1)
    @contextmanager
    def k(s,z=1.,x=0.,y=0.,v=0.,c=(0.,0.)):
        """verden: punktet c ligger i (x,y) i den ydre verden, zoomet z og drejet v grader"""
        g=(s.a,s.b,s.x,s.y,s.z,s.v);r=math.radians(v);p,q=z*math.cos(r),z*math.sin(r);a,b=s.a*p-s.b*q,s.a*q+s.b*p;X,Y=s.m((x,y));s.x,s.y=X-(a*c[0]-b*c[1]),Y-(b*c[0]+a*c[1]);s.a,s.b=a,b;s.z*=z;s.v+=v
        try: yield s
        finally: s.a,s.b,s.x,s.y,s.z,s.v=g
    @contextmanager
    def kam(s,z=1.,x=540.,y=960.,v=0.,tx=540.,ty=960.):
        """kamera: (x,y) i verden kommer til (tx,ty) paa skaermen"""
        with s.k(z,tx,ty,v,(x,y)): yield s
    def knogle(s,p,q,k0,ra,rb,k1,al=1.,sd=0.,ao=12.,mid=.22): z=s.z;knogle(s.I,s.l,s.m(p),s.m(q),k0*z,ra*z,rb*z,k1*z,al,sd,ao,mid)
    def kaede(s,P,R,al=1.,sd=0.,ao=10.,B=None): kaede(s.I,s.l,s.mm(P),np.asarray(R,np.float64)*s.z,al,sd,ao,B)
    def kugle(s,x,y,rx,ry=None,v=0.,al=1.,sd=0.,ao=12.): X,Y=s.m((x,y));kugle(s.I,s.l,X,Y,rx*s.z,(ry or rx)*s.z,v+s.v,al,sd,ao)
    def form(s,P,R=26.,al=1.,sd=0.,v=90.,ao=14.,hul=(),br=1.,loft=1.,grad=None):
        g=grad and s.m(grad[:2])+(grad[2],)+s.m(grad[3:5])+(grad[5],);form(s.I,s.l,s.mm(P),R*s.z,al,sd,v+s.v,ao,[s.mm(h) for h in hul],br,loft,g)
    def kranie(s,x,y,r,ro=0.,**k): X,Y=s.m((x,y));kranie(s.I,s.l,X,Y,r*s.z,ro+s.v,**k)
    def maane(s,x,y,r,ro=-18.,fase=1.,al=1.,bag=.10,glo=.16,ao=0.,lv=0.,kun=False):
        """fase 1 = fuld, 0 = ny; lyset kommer fra venstre"""
        X,Y=s.m((x,y));R=r*s.z;w=math.pi*(1-fase);_maane(s.I,STR,maanekort(),X,Y,R,math.radians(ro+s.v),-math.sin(w),math.cos(w),al*.98,bag,ao,math.cos(math.radians(lv)),math.sin(math.radians(lv)),bool(kun))
        if glo: s.dis(x,y,r*2.1,glo*al)
    def dis(s,x,y,r,a,ry=None):
        """lysende dis (bloed plet)"""
        X,Y=s.m((x,y));_dis(s.G,X/6,Y/6,r*s.z/6,(ry or r)*s.z/6,a)
    def moerk(s,x,y,rx,ry,a):
        """bloed skygge: goer det, der ligger bagved, moerkere"""
        X,Y=s.m((x,y));_skygge(s.I,X,Y,rx*s.z,ry*s.z,a)
    def flad(s,P,v,al=1.):
        """ensfarvet flade (sort hul, vindue) med skarp kant"""
        P=s.mm(P);x0,y0=np.floor(P.min(0)).astype(int)-1;x1,y1=np.ceil(P.max(0)).astype(int)+2;x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,s.W),min(y1,s.H)
        if x1>x0 and y1>y0: M=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(M,[np.round((P-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);m=M.astype(F32)*(al/255);s.I[y0:y1,x0:x1]=s.I[y0:y1,x0:x1]*(1-m)+v*m
    def skrav(s,P,v=.3,vin=35.,taet=.5,al=1.,grad=None,br=1.):
        """blyantskravering i en flade: moerk papirbund med lyse streger. taet 0-1"""
        P=s.mm(P);x0,y0=np.floor(P.min(0)).astype(int)-1;x1,y1=np.ceil(P.max(0)).astype(int)+2;x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,s.W),min(y1,s.H)
        if x1<=x0 or y1<=y0: return
        M=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(M,[np.round((P-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);g=np.array(s.m(grad[:2])+(grad[2],)+s.m(grad[3:5])+(grad[5],),np.float64) if grad else np.array([0,0,1,0,1,1.]);w=math.radians(vin+s.v);_skrav(s.I,STR,M,x0,y0,float(v),math.cos(w),math.sin(w),float(taet),float(al),g,float(br))
    def kegle(s,x,y,v,b0,b1,L,a,st=.5):
        """lyskegle fra (x,y) i retning v (90 = ned), bredde b0 -> b1 over laengden L. lyset laegges oveni"""
        X,Y=s.m((x,y));w=math.radians(v+s.v);_kegle(s.I,STR,X,Y,math.cos(w),math.sin(w),b0*s.z,b1*s.z,L*s.z,float(a),float(st))
    def linje(s,P,b=2.,v=.7,al=1.,sd=0.):
        """blyantslinje med ujaevn kant"""
        P=s.mm(P);_linje(s.I,STR,P,float(max(b*s.z,.8)),float(v),float(al),float(sd))
    def faerdig(s,n): return faerdig(s.I,n,cv2.GaussianBlur(s.G,(0,0),5),s.neg,s.vig)
@nb.njit(fastmath=True,cache=True)
def _dis(G,x,y,rx,ry,a):
    h,w=G.shape
    for j in range(max(int(y-ry),0),min(int(y+ry)+1,h)):
        for i in range(max(int(x-rx),0),min(int(x+rx)+1,w)):
            d=((i-x)/rx)**2+((j-y)/ry)**2
            if d<1: G[j,i]+=a*(1-d)**2
@nb.njit(fastmath=True,cache=True)
def _skygge(I,x,y,rx,ry,a):
    h,w=I.shape
    for j in range(max(int(y-ry),0),min(int(y+ry)+1,h)):
        for i in range(max(int(x-rx),0),min(int(x+rx)+1,w)):
            d=((i-x)/rx)**2+((j-y)/ry)**2
            if d<1: I[j,i]*=1-a*(1-d)**2*(3-2*(1-d)) if False else 1-a*(1-d)*(1-d)
@nb.njit(fastmath=True,cache=True)
def _skrav(I,S,M,x0,y0,v,c,s,tt,al,g,br):
    h,w=M.shape;q=(g[3]-g[0])**2+(g[4]-g[1])**2
    for j in range(h):
        for i in range(w):
            m=M[j,i]
            if m==0: continue
            x=i+x0;y=j+y0;te=_streg(S,x*c+y*s,(-x*s+y*c)*br);u=((x-g[0])*(g[3]-g[0])+(y-g[1])*(g[4]-g[1]))/q;u=0. if u<0 else 1. if u>1 else u;k=g[2]+(g[5]-g[2])*u;e=(te-(1-tt)*.8)*2.2;e=0. if e<0 else 1. if e>1 else e
            a=m/255.*al;I[y,x]=I[y,x]*(1-a)+a*v*k*(.10+.90*e)
@nb.njit(fastmath=True,cache=True)
def _linje(I,S,P,b,v,al,sd):
    H_,W_=I.shape;s=0.
    for k in range(len(P)-1):
        x0,y0=P[k];x1,y1=P[k+1];dx=x1-x0;dy=y1-y0;L2=dx*dx+dy*dy+1e-9;L=math.sqrt(L2);m=b+2
        for y in range(max(int(min(y0,y1)-m),0),min(int(max(y0,y1)+m)+1,H_)):
            for x in range(max(int(min(x0,x1)-m),0),min(int(max(x0,x1)+m)+1,W_)):
                px=x+.5-x0;py=y+.5-y0;u=(px*dx+py*dy)/L2
                if (u<0 and k>0) or u>1: 
                    if not(u>1 and k==len(P)-2): continue
                u=min(max(u,0.),1.);d=math.sqrt((px-u*dx)**2+(py-u*dy)**2);te=_streg(S,(s+u*L)*1.6+sd*331.7,(px*dy-py*dx)/L*1.5+sd*97.3);r=b*.5*(.72+.56*te);a=min(max(r-d+.5,0.),1.)*al*min(1.,.45+1.0*te);I[y,x]=max(I[y,x],I[y,x]*(1-a)+v*a) if v>.5 else I[y,x]*(1-a)+v*a
        s+=L

# ---------------------------------------------------------------- faerdige lag: tegnes én gang, flyttes med kameraet
_sp={}
def lag(navn,fn,b,h,l=None,z=1.):
    """tegner fn(ark) paa sort og paa hvid bund: forskellen er dækningen (ogsaa skyggerne kommer med). z = oploesning"""
    if navn not in _sp:
        O=[]
        for v in (0.,1.):
            A=Ark(l,v,int(b*z),int(h*z))
            with A.k(z): fn(A)
            O.append(A.I)
        _sp[navn]=(O[0],np.clip(O[1]-O[0],0,1),z)
    return _sp[navn]
@nb.njit(fastmath=True,cache=True)
def _laeg(I,F,B,al,ly):
    for y in range(I.shape[0]):
        for x in range(I.shape[1]):
            b=1-(1-B[y,x])*al;I[y,x]=I[y,x]*b+F[y,x]*al*ly
def laeg(C,navn,x,y,z=1.,v=0.,c=(0.,0.),al=1.,ly=1.):
    """laegger laget, saa lagets punkt c ligger i (x,y)"""
    F,B,q=_sp[navn]
    with C.k(z,x,y,v,c): M=np.float32([[C.a/q,-C.b/q,C.x],[C.b/q,C.a/q,C.y]])
    fl=cv2.INTER_AREA if C.z*z/q<.55 else cv2.INTER_LINEAR;f=cv2.warpAffine(F,M,(C.W,C.H),flags=cv2.INTER_LINEAR,borderValue=0);b=cv2.warpAffine(B,M,(C.W,C.H),flags=cv2.INTER_LINEAR,borderValue=1);_laeg(C.I,f,b,float(al),float(ly))

@nb.njit(fastmath=True,cache=True)
def _kegle(I,S,x0,y0,c,s,b0,b1,L,a,st):
    for y in range(I.shape[0]):
        for x in range(I.shape[1]):
            px=x+.5-x0;py=y+.5-y0;u=px*c+py*s
            if u<=0 or u>=L: continue
            w=-px*s+py*c;b=b0+(b1-b0)*u/L;q=1-abs(w)/b
            if q<=0: continue
            q=min(q*2.6,1.);q=q*q*(3-2*q);f=1-u/L;I[y,x]+=a*q*(.25+.75*f)*min(u/40,1.)*(1-st+2*st*_streg(S,u*.5,w*6/b*40))
