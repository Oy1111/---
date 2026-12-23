"""Outro på gaden: kunstnere + rækkerne LIKE / FOLLOW / COMMENT, vandmærket og rækkernes flugt, når kameraet dykker. Ikoner tegnes som former."""
import cv2,numpy as np,math,functools
f32=np.float32
T0=50.72; DT=.3727
def ikon(kind,s=92,ss=4):
    n=s*ss; m=np.zeros((n+2*40*ss,n+2*40*ss),np.uint8); o=40*ss; c=n/2+o
    if kind=='heart':
        p=[]; 
        for i in range(200): a=2*math.pi*i/200; p.append((c+16*math.sin(a)**3*n/34,c-n*.02-(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*n/34))
        cv2.fillPoly(m,[np.array(p,np.int32)],255,cv2.LINE_AA)
    if kind=='check':
        cv2.circle(m,(int(c),int(c)),int(n*.47),255,-1,cv2.LINE_AA); q=np.array([(-.22,.02),(-.06,.18),(.24,-.16)])*n+c; cv2.polylines(m,[q.astype(np.int32)],False,0,int(n*.105),cv2.LINE_AA)
    if kind=='bubble':
        x0,y0,x1,y1=o+n*.03,o+n*.10,o+n*.97,o+n*.76; r=n*.17; k=[(x0+r,y0,x1-r,y1),(x0,y0+r,x1,y1-r)]
        for a in k: cv2.rectangle(m,(int(a[0]),int(a[1])),(int(a[2]),int(a[3])),255,-1)
        for a in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)): cv2.circle(m,(int(a[0]),int(a[1])),int(r),255,-1,cv2.LINE_AA)
        cv2.fillPoly(m,[np.array([(o+n*.20,y1-3),(o+n*.46,y1-3),(o+n*.17,o+n*.99)],np.int32)],255,cv2.LINE_AA)
        for i in(-1,0,1): cv2.circle(m,(int(c+i*n*.21),int((y0+y1)/2)),int(n*.062),0,-1,cv2.LINE_AA)
    a=cv2.resize(m.astype(f32)/255,(m.shape[1]//ss,m.shape[0]//ss),interpolation=cv2.INTER_AREA); h,w=a.shape; yy=np.linspace(-.6,1.5,h,dtype=f32); g=np.stack([np.interp(yy,[-.2,.25,.55,.85,1.3],v) for v in([1.,1.,.86,.96,.80],[.86,.82,.60,.73,.52],[.56,.48,.22,.38,.18])],1).astype(f32)
    b=cv2.GaussianBlur(a,(0,0),1.6); rl=np.clip((cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)*.55+cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)*.85)*.8,-1,1); col=np.clip(np.repeat(g[:,None],w,1)+np.where(rl>0,rl*.4,rl*.34)[...,None],0,1)*a[...,None]
    s=np.clip(cv2.GaussianBlur(a,(0,0),13)*.6+cv2.GaussianBlur(a,(0,0),4)*.4,0,.85); return dict(rgb=col[...,::-1].copy(),a=a,s=s,x0=-40,y0=-40,sdx=6,sdy=11,w=s_(w-80))
def s_(x): return x
@functools.lru_cache(None)
def ik(k,s=92): return ikon(k,s)
SPROG='en'        # 'en' eller 'da': brug samme sprog som sangen
TEKST={'en':([('heart','LIKE','if it hit different'),('check','FOLLOW','for more'),('bubble','COMMENT','what you think')],'and request the next song','&'),
 'da':([('heart','LIKE','hvis den ramte'),('check','FØLG','for mere'),('bubble','SKRIV','hvad du synes')],'og ønsk det næste nummer','og')}
ROWS,SUB,OG=TEKST[SPROG]; NAVN='MUSICFRAMES'      # NAVN: vandmærket
def out_(u): u=min(1,max(0,u)); v=u-1; return 1+v*v*(2.7*v+1.7)
# ---------- layout ----------
CAP=49; ICO=60; GA=17; YR=1408; DY=87; TD=54.42      # TD: her dykker kameraet, og rækkerne ryger forbi med vejen
def ss(x): x=min(1,max(0,x)); return x*x*(3-2*x)
@functools.lru_cache(None)
def layout(sprite):
    n=lambda s: sprite(s,'n',CAP,'cream'); w=lambda s,c=.86: sprite(s,'s',round(CAP*c),'cream'); g=sprite(NAVN,'g',CAP,'cream',.012); R_=[]
    for ic,a,b in ROWS: R_.append((ic,n(a),w(b)))
    bred=[ICO+GA+a['w']+GA+b['w']+(g['w']+GA if q=='check' else 0) for q,a,b in R_]; x0=526-max(bred)/2; return R_,g,x0      # lidt til venstre: så ligger hele FOLLOW-rækken på den mørke vej
def navn_plads(sprite):
    R_,g,x0=layout(sprite); return x0+ICO+GA+R_[1][1]['w']+GA+g['w']/2,YR+DY,g       # midte-x, grundlinje, guld-ord
@functools.lru_cache(None)
def lcam(): q=np.load('fr/cam_loop.npz'); return {int(f):(np.linalg.inv(M),P,M) for f,M,P in zip(q['f'],q['M'],q['P'])}
def med_vejen(t,x,y):
    """hvor et punkt på vejen (skærmkoordinat ved dykkets start) er flyttet hen, og hvor meget større det er blevet"""
    C=lcam(); f0=min(C); f=min(max(C),max(f0,t*24)); Mi,P,M=C[f0]; X=np.array([(x/540-1+P[0,2])/P[0,0],(1-y/960+P[1,2])/P[1,1],-1.]); d=M[:3,:3]@X; o=M[:3,3]; k=-o[2]/d[2]; G=np.append(o+d*k,1.); z0=k
    a,b=C[int(f)],C[min(max(C),int(f)+1)]; u=f-int(f); out=[]
    for Mi,Q,_ in(a,b): v=Mi@G; z=-v[2]; out.append(((Q[0,0]*v[0]/z-Q[0,2]+1)*540,(1-(Q[1,1]*v[1]/z-Q[1,2]))*960,z,Q[0,0]/P[0,0]*z0/z) if z>.5 else None)
    if out[0] is None or out[1] is None: return None
    return [out[0][i]*(1-u)+out[1][i]*u for i in range(4)]
def outro(t,sprite):
    D=[]
    if t<T0-.8 or t>TD+.75: return D
    def add(s,x,y,t0,ly=None):
        u=(t-t0)/.20
        if u<=0: return
        k=out_(u) if u<1 else 1.; sc=.72+.28*k; al=min(1,u*2.4); bl=max(0,2.5*(1-u*2)); cx,cy=s['w']/2,-30; M=np.array([[sc,0,x+cx-sc*(cx-s['x0'])],[0,sc,y+cy-sc*(cy-s['y0'])+26*(1-min(1,u))**2],[0,0,1]],float)
        if t>TD:
            ly_=ly or y; p=med_vejen(t,540,ly_); q=med_vejen(t-1/24,540,ly_)
            if p is None or q is None: return
            al*=1-(ss((t-TD-.02)/.13) if ly_<YR+DY-5 else ss((t-TD-.16)/.22)); bl=min(9,abs(p[1]-q[1])*.09); M=np.array([[p[3],0,p[0]-540*p[3]],[0,p[3],p[1]-ly_*p[3]],[0,0,1]],float)@M
            if al<=.01 or p[1]-90*p[3]>2000: return
        D.append((s,M,al,bl,0,None))
    a=sprite('KING VON','n',58,'cream',.035); b=sprite('LIL DURK','n',58,'cream',.035); m=sprite(OG,'w',58,'cream'); tw=a['w']+m['w']+b['w']+2*24; x=540-tw/2; add(a,x,1318,T0-.36); add(m,x+a['w']+24,1318,T0-.36); add(b,x+a['w']+m['w']+48,1318,T0-.36)
    R_,g,x0=layout(sprite); xt=x0+ICO+GA; y=YR
    for i,(ic,n,w) in enumerate(R_):
        tt=T0+i*DT*.75; I=ik(ic,ICO); add(dict(I,y0=-40,w=ICO),x0,y-ICO*.93,tt,y); add(n,xt,y,tt+.03); add(w,xt+n['w']+GA+(g['w']+GA if ic=='check' else 0),y,tt+.09); y+=DY
    add(sprite(SUB,'s',42,'cream'),xt,y-22,T0+3*DT*.75+.1); return D
# ---------- vandmærke ----------
VX,VY,VC=540,1486,31      # midte-x, grundlinje, versalhøjde
@functools.lru_cache(None)
def vm(sprite):
    """MUSICFRAMES med billedramme-hjørner; (alfa, x0, y0) i forhold til midten af grundlinjen"""
    s=sprite(NAVN,'n',VC,'cream',.115); a=s['a'].copy(); h,w=a.shape; ss_=4; m=np.zeros((h*ss_,w*ss_),np.uint8); L=-s['x0']-17; Rr=-s['x0']+s['w']+17-.115*VC; T_=-s['y0']-VC-15; B=-s['y0']+15; e=13; th=2.7
    for x,y,dx,dy in((L,T_,1,1),(Rr,T_,-1,1),(L,B,1,-1),(Rr,B,-1,-1)):
        for (x1,y1),(x2,y2) in(((x,y),(x+dx*e,y+dy*th)),((x,y),(x+dx*th,y+dy*e))): cv2.rectangle(m,(round(min(x1,x2)*ss_),round(min(y1,y2)*ss_)),(round(max(x1,x2)*ss_),round(max(y1,y2)*ss_)),255,-1)
    return np.maximum(a,cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(f32)/255),s['x0']-(s['w']-.115*VC)/2,s['y0']
def maerke(I,t,G,sprite):
    """altid på samme plads; bliver til FOLLOW-rækkens guldord i outroen og går tilbage igen, før filmen looper"""
    H,W=I.shape[:2]; gx,gy,g=navn_plads(sprite); t1=T0+DT*.75+.02; u=(t-t1)/.30; mu=0. if u<=0 else (out_(u) if u<1 else 1.); mu*=1-ss((t-TD-.02)/.34); m1=min(1,max(0,mu)); cx,cy=VX+(gx-VX)*mu,VY+(gy-VY)*mu; dm=1-max(ss((t-44.40)/.10)*(1-ss((t-45.22)/.15)),0)
    def paa(a,s,rgb,x0,y0,k,al,dx=0,dy=0):
        nonlocal I
        M=G@np.array([[k,0,cx+k*x0],[0,k,cy+k*y0],[0,0,1]],float); h,w=a.shape; c=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]],float); x_,y_=max(0,int(c[0].min())-2),max(0,int(c[1].min())-2); x2,y2=min(W,int(c[0].max())+16),min(H,int(c[1].max())+20)
        if x2<=x_ or y2<=y_ or al<=.004: return
        N=M[:2].copy(); N[0,2]-=x_; N[1,2]-=y_; A=cv2.warpAffine(a,N,(x2-x_,y2-y_),flags=cv2.INTER_LINEAR); R_=I[y_:y2,x_:x2]; lu=cv2.GaussianBlur(R_[...,0]*.11+R_[...,1]*.59+R_[...,2]*.30,(0,0),26)[...,None]; q=np.clip((lu-.40)/.16,0,1); q=q*q*(3-2*q)
        if rgb is None:
            Sh=cv2.GaussianBlur(A,(0,0),5); Sh=cv2.warpAffine(Sh,np.float32([[1,0,2],[0,1,4]]),(x2-x_,y2-y_))[...,None]; R_*=1-Sh*al*.55*(1-q); col=np.array((.850,.900,.925),f32)*(1-q)+np.array((.075,.080,.088),f32)*q; R_[:]=R_*(1-A[...,None]*al)+col*A[...,None]*al
        else:
            N2=M[:2].copy(); N2[0,2]+=g['sdx']-x_; N2[1,2]+=g['sdy']-y_; R_*=1-(cv2.warpAffine(s,N2,(x2-x_,y2-y_),flags=cv2.INTER_LINEAR)*al)[...,None]; C=cv2.warpAffine(rgb,N,(x2-x_,y2-y_),flags=cv2.INTER_CUBIC); R_[:]=R_*(1-np.clip(A*al,0,1)[...,None])+np.clip(C,0,1)*al
    a,x0,y0=vm(sprite); paa(a,None,None,x0,y0,1+(CAP/VC-1)*mu,.66*dm*(1-m1)**1.2)
    if m1>0: paa(g['a'],g['s'],g['rgb'],g['x0']-g['w']/2,g['y0'],VC/CAP+(1-VC/CAP)*mu,min(1,m1*1.5))
    return I
