"""Overgangene: spraeng (papvaeggen gaar i stykker), svirp (hele gaarden suser rundt), flagvask (et kaempe papirflag traekkes forbi), konfetti (en vaeg af konfetti), zoomind, slag (pinden slaar billedet vaek), braend, lyn, riv, klip (snoren klippes, billedet falder), serpentin. a og b er billeder i lineaert lys, p gaar 0-1."""
from dele import *
def affin(I,z=1.,dx=0.,dy=0.,r=0.,cx=W/2,cy=H/2,bm=cv2.BORDER_REFLECT):
    c,s=math.cos(math.radians(r))*z,math.sin(math.radians(r))*z; M=np.float32([[c,-s,cx+dx-c*cx+s*cy],[s,c,cy+dy-s*cx-c*cy]]); M[:,2]*=SK; return cv2.warpAffine(I,M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=bm)
def rblur(I,dx,dy):
    n=max(abs(dx),abs(dy))*SK
    if n<3: return I
    q=2 if n>40 else 1; J=cv2.resize(I,(BW//q,BH//q),interpolation=cv2.INTER_AREA) if q>1 else I; L=max(3,int(n/q)); K=np.zeros((L|1,L|1),f32); c=(L|1)//2; m=max(abs(dx),abs(dy)); cv2.line(K,(int(round(c-dx/m*c)),int(round(c-dy/m*c))),(int(round(c+dx/m*c)),int(round(c+dy/m*c))),1.,1); K/=K.sum(); J=cv2.filter2D(J,-1,K,borderType=cv2.BORDER_REFLECT); return cv2.resize(J,(BW,BH),interpolation=cv2.INTER_LINEAR) if q>1 else J
@functools.lru_cache(8)
def _skaar(n,seed,cx,cy):
    r=np.random.default_rng(seed); a=r.uniform(0,2*pi,n); d=1150*r.random(n)**.75; P=np.stack([cx+d*np.cos(a),cy+d*np.sin(a)],1); q=8; X,Y=np.meshgrid((np.arange(W//q)+.5)*q,(np.arange(H//q)+.5)*q); u=stoej(512,31,5,6); gx=(u[(Y*.45).astype(int)%512,(X*.45).astype(int)%512]-.5)*150; gy=(u[(X*.45).astype(int)%512,(Y*.45+99).astype(int)%512]-.5)*150; D=np.stack([(X+gx-p[0])**2+(Y+gy-p[1])**2 for p in P]); L=np.argmin(D,0); return P,cv2.resize(L.astype(np.uint8),(BW,BH),interpolation=cv2.INTER_NEAREST)
def spraeng(a,b,p,x=W/2,y=H*.5,n=22,seed=2,kant=(.62,.50,.36),t=0.,**k):
    """billedet a er en papvaeg, der bliver slaaet i stykker; stykkerne flyver mod os, og b er bagved"""
    P,L=_skaar(n,seed,x,y); out=affin(b,1+.10*(1-ud3(p))).copy(); r=np.random.default_rng(seed); e=ud3(p*.9+.02) if p>0 else 0.; O=np.argsort(-np.hypot(P[:,0]-x,P[:,1]-y))
    for i in O:
        m=(L==i)
        if not m.any(): continue
        ys,xs=np.nonzero(m[::4,::4]); y0,y1,x0,x1=ys.min()*4,min(BH,ys.max()*4+5),xs.min()*4,min(BW,xs.max()*4+5); al=cv2.GaussianBlur(m[y0:y1,x0:x1].astype(f32),(0,0),.8); im=a[y0:y1,x0:x1]; ind=cv2.GaussianBlur(m[y0:y1,x0:x1].astype(f32),(0,0),5*SK+.5); kk=np.clip((ind-.5)*2,0,1)[...,None]; im=im*kk+np.array(kant,f32)*(1-kk); cx,cy=(x0+x1)/2/SK,(y0+y1)/2/SK; vx,vy=P[i,0]-x,P[i,1]-y; d=math.hypot(vx,vy)+60; vx,vy=vx/d,vy/d; q=p*(1.25-.45*min(1,d/1100)); s=1+1.5*q*r.uniform(.5,1.3); nx,ny=cx+vx*q*(900+500*r.random()),cy+vy*q*1000+900*q*q*r.uniform(.3,1); g=math.radians(r.uniform(-110,110)*q); f1=math.cos(q*r.uniform(1.,2.8)); f1=math.copysign(max(.12,abs(f1)),f1); c,s_=math.cos(g)*s,math.sin(g)*s; w_,h_=x1-x0,y1-y0; M=np.float32([[c,-s_*f1,0],[s_,c*f1,0]]); M[:,2]=np.array([nx,ny])*SK-M[:,:2]@np.array([w_/2,h_/2]); Q=cv2.warpAffine(np.dstack([im*(.55+.5*abs(f1)),al]).astype(f32),M,(BW,BH),flags=cv2.INTER_LINEAR); al_=Q[...,3:]; out*=1-al_; out+=Q[...,:3]*al_ if False else np.where(al_>0,Q[...,:3]*al_,0)
    return out
def svirp(a,b,p,dx=1.,dy=0.,**k):
    """hele gaarden suser forbi"""
    e=eq(p); v=(eq(min(1,p+.04))-eq(max(0,p-.04)))/.08; ox,oy=dx*W,dy*H; vand=abs(dx)>=abs(dy); d=dx if vand else dy; n=int(round((1-e if d>0 else e)*(BW if vand else BH))); A,B=[cv2.warpAffine(I,np.float32([[1,0,s*ox*SK],[0,1,s*oy*SK]]),(BW,BH),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT) for I,s in ((a,-e),(b,1-e))]; F,G=(A,B) if d>0 else (B,A); return rblur(np.concatenate([F[:,:n],G[:,n:]],1) if vand else np.concatenate([F[:n],G[n:]],0),ox*v*.030,oy*v*.030)
def zoomind(a,b,p,x=W/2,y=H/2,z=5.,**k):
    e=p*p*(3-2*p); z1=math.exp(math.log(z)*e); f=lambda q:affin(a,q,(W/2-x)*e,(H/2-y)*e,0,x,y); d=.07*math.sin(pi*p); n=3 if d*z1<.05 else 7; A=sum(f(z1*(1+d*(2*i/(n-1)-1))) for i in range(n))/n; m=sm(.45,.72,p); return A*(1-m)+affin(b,1+.35*(1-ud3(p)))*m if m>0 else A
def zoomud(a,b,p,z=1.9,**k):
    e=ud3(p); d=.05*(1-e); m=sm(0,.30,p); Bb=sum(affin(b,ln(z,1,e)*(1+d*i)) for i in (0,.5,1))/3; return affin(a,1-.0*p)*(1-m)+Bb*m if m<1 else Bb
def lyn(a,b,p,farve=(1.3,1.12,.80),styrke=2.6,**k):
    f=math.exp(-((p-.42)/.17)**2); I=a if p<.42 else b; g=I.mean(2,keepdims=True); return I*(1+f*styrke*.8)+np.array(farve,f32)*f*styrke*(.10+.9*np.minimum(g*2,1))
def flagvask(a,b,p,farve='#d8106f',ret=1,g=8.,t=0.,moe=0,**k):
    """et kaempe papirflag med huller i traekkes hen over linsen"""
    e=ln(p,eio(p),.45); br=W*1.75; xc=ln(-br*.62,W+br*.62,e) if ret>0 else ln(W+br*.62,-br*.62,e); I=(a if (p<.5) else b).copy(); X,Y=np.meshgrid((np.arange(BW,dtype=f32)+.5)/SK,(np.arange(BH,dtype=f32)+.5)/SK); r=math.radians(g); U=(X-xc)*math.cos(r)+(Y-H/2)*math.sin(r)+22*np.sin(Y*.0042+t*7); al=np.clip((br/2-np.abs(U))*SK/2,0,1); q=150.; u=np.mod(U,q)-q/2; v=np.mod(Y+30*np.sin(U*.004+t*5),q)-q/2; d=np.abs(u)+np.abs(v); hul=np.clip((21-d)*SK/2,0,1)+np.clip((np.hypot(np.abs(u)-q/2,np.abs(v)-q/2)*-1+13)*SK/2,0,1); kant=np.abs(np.abs(U)-br/2+58)<9; f=stoej(512,8,5,4)[(Y*.5).astype(int)%512,(X*.5+xc*.2).astype(int)%512]; l=(.86+.30*np.sin(U*.0062+Y*.0011+t*6)+.24*(f-.5)); L=np.array(hexf(farve),f32)*1.25; al=al*(1-np.minimum(hul,1)); I=rblur(I,(ret*150*math.sin(pi*p)),0) if False else I; sh=np.clip((br/2+70-np.abs(U))/90,0,1)*.45; I*=(1-sh*(1-al))[...,None]; return I*(1-al[...,None])+(l*(1-.35*kant))[...,None]*L*al[...,None]
def konfetti(a,b,p,t=0.,n=1500,seed=3,ret=1,farver=None,**k):
    """en vaeg af konfetti blaeser forbi linsen og daekker klippet"""
    r=np.random.default_rng(seed); I=(a if p<.5 else b).copy(); F=FL if farver is None else np.array([hexf(q) for q in farver],f32); z=r.uniform(.5,1.6,n); u=r.uniform(-.55,.55,n)+ln(-1.25,1.25,p)*1.0; X=W/2+ret*u*W*1.5*z**.3; Y=r.uniform(-80,H+80,n)+70*np.sin(p*5+r.uniform(0,6,n)); ro=r.uniform(0,6.28,n)+p*r.uniform(-7,7,n); L=r.uniform(90,190,n)*z*SK; f1=np.cos(p*r.uniform(4,10,n)+r.uniform(0,6,n)); P=np.zeros((n,16),f32); c,s=np.cos(ro),np.sin(ro); P[:,0]=X*SK-c*L/2; P[:,1]=Y*SK-s*L/2; P[:,2]=c; P[:,3]=s; P[:,4]=r.uniform(-.4,.4,n); P[:,5]=L; P[:,6]=P[:,7]=r.uniform(50,96,n)*z*SK*np.maximum(.35,np.abs(f1)); P[:,8:11]=F[r.integers(0,len(F),n)]*(.45+.75*np.abs(f1))[:,None]; P[:,11]=1; P[:,12]=.9; P[:,13]=r.random(n); P[:,15]=1; P=P[np.argsort(z)]; B=np.dstack([I,np.ones(I.shape[:2],f32)]).astype(f32); _strim(B,P,_crepe(),2*SK,5*SK,.3); return rblur(B[...,:3],ret*46*math.sin(pi*p),0)
def slag(a,b,p,t=0.,side=1,**k):
    """pinden fejer hen over billedet og slaar det gamle vaek; det nye ligger bagved"""
    e=eio(p); g=ln(-62,62,e)*side; hx,hy=W/2,H*1.32; X,Y=np.meshgrid((np.arange(BW,dtype=f32)+.5)/SK,(np.arange(BH,dtype=f32)+.5)/SK); r=math.radians(g); d=(X-hx)*math.cos(r)+(Y-hy)*math.sin(r); m=np.clip(-d*side*SK*.5+.5,0,1)[...,None]; A=affin(a,1+.10*p,side*150*ind2(p),0,side*9*ind2(p)); I=A*(1-m)+b*m; S=_pind(); n=14; B=lag()
    for j in range(n): q=math.radians(ln(-62,62,eio(kl(p+((j+.5)/n-.5)*.085)))*side); L=3000.; S.tegn(B,hx+math.sin(q)*L*.5,hy-math.cos(q)*L*.5,2.55,math.atan2(-math.cos(q),math.sin(q))+pi,1.,1.35,1./n,(1.,.95,.85),sum_=True)
    q=B[...,3:]; I=I*(1-np.minimum(q,1))+B[...,:3]; return I
def braend(a,b,p,t=0.,x=W*.5,y=H*.62,**k):
    """billedet braender vaek fra et punkt og udad"""
    q=2; X,Y=np.meshgrid((np.arange(BW//q)+.5)*q/SK,(np.arange(BH//q)+.5)*q/SK); n=stoej(512,17,5,4)[(Y*.42).astype(int)%512,(X*.42).astype(int)%512]; n2=stoej(512,5,6,14)[(Y*.6).astype(int)%512,(X*.6+40).astype(int)%512]; d=(np.hypot((X-x)*1.15,Y-y)+430*(n-.5)+90*(n2-.5)-ln(-260,1720,p**1.15)).astype(f32); d=cv2.resize(d,(BW,BH),interpolation=cv2.INTER_LINEAR); n2=cv2.resize(n2.astype(f32),(BW,BH)); m=np.clip(d*SK/2+.5,0,1)[...,None]; so=np.exp(-np.clip(d,0,None)/70)[...,None]; gl=np.exp(-np.abs(d-3)/8)*(.5+.9*n2); br=np.exp(-np.clip(d,0,None)/300)[...,None]; A=a*(1-.55*br*np.array([.35,.75,1.],f32))*(1-.96*so); I=A*m+b*(1-m); g=hslor(gl,20*SK); return I+np.array([6.,1.7,.22],f32)*gl[...,None]+np.array([1.9,.55,.09],f32)*g[...,None]*1.2
@functools.lru_cache(4)
def _rift(seed=2):
    r=np.random.default_rng(seed); n=BH; q=np.cumsum(r.standard_normal(n)); q=cv2.GaussianBlur(q[:,None].astype(f32),(1,0),sigmaX=1,sigmaY=26*SK)[:,0]; q=(q-np.linspace(q[0],q[-1],n)); q=q/np.abs(q).max()*120*SK; f=cv2.GaussianBlur(r.standard_normal((n,1)).astype(f32),(1,0),sigmaX=1,sigmaY=2.2*SK)[:,0]*9*SK; x0=BW*.52+(np.arange(n)-n/2)*-.16+q; return (x0+f).astype(f32),(x0+f*2.4+cv2.GaussianBlur(r.standard_normal((n,1)).astype(f32),(1,0),sigmaX=1,sigmaY=12*SK)[:,0]*40*SK+20*SK).astype(f32)
def riv(a,b,p,lys=.62,**k):
    """billedet er papir og bliver revet over"""
    x0,x1=_rift(); X=np.arange(BW,dtype=f32)[None]; e=p**1.7; out=b*(1-.55*(1-p))
    for s in (-1,1):
        m=(X<x0[:,None]) if s<0 else (X>=x0[:,None]); hv=((X>=x0[:,None])&(X<x1[:,None])) if s<0 else np.zeros((BH,BW),bool); al=(m|hv).astype(f32); im=np.where(hv[...,None],np.array([.86,.84,.80],f32)*lys,a); g=math.radians(s*e*17); c,q=math.cos(g),math.sin(g); cx,cy=W/2,H*1.15; M=np.float32([[c,-q,cx-c*cx+q*cy+s*e*W*.95],[q,c,cy-q*cx-c*cy+e*H*.20]]); M[:,2]*=SK; Q=cv2.warpAffine(np.dstack([im,al]).astype(f32),M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); sh=hslor(Q[...,3],26*SK)[...,None]; out=out*(1-.5*sh*(1-e)); out=out*(1-Q[...,3:])+Q[...,:3]*Q[...,3:]
    return out
def klip(a,b,p,t=0.,**k):
    """snoren bliver klippet: hele billedet falder ned og svinger ud, det nye er bagved"""
    q=kl((p-.10)/.90); e=q*q; g=-30*e; sh=.45*(1-e); out=b*(1-sh); c,s=math.cos(math.radians(g)),math.sin(math.radians(g)); cx,cy=40.,20.; M=np.float32([[c,-s,cx-c*cx+s*cy-180*e],[s,c,cy-s*cx-c*cy+H*1.5*e]]); M[:,2]*=SK; Q=cv2.warpAffine(np.dstack([a,np.ones((BH,BW),f32)]).astype(f32),M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); return out*(1-Q[...,3:])+rblur(Q[...,:3],0,e*60)*Q[...,3:] if q>0 else affin(a,1+.02*math.sin(p*30),0,0,.5*math.sin(p*40))
__all__=[n for n in dir() if not n.startswith('__')]
