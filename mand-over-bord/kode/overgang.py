"""Overgangene: boelge, lampe, svirp, drej, serviet, seddel, riv, roeg, vin, lyn, zoom, vend. a og b er billeder i lineaert lys, p gaar 0-1."""
from grund import *
eio=lambda p:p*p*(3-2*p)
def eq(p): return 16*p**5 if p<.5 else 1-(-2*p+2)**5/2                                     # hurtig midte
def skub(I,dx,dy,z=1.,r=0.,bm=cv2.BORDER_REFLECT): 
    M=Kam(W/2,H/2,z,r).M.copy(); M[0,2]+=dx; M[1,2]+=dy; M[:,2]*=SK; return cv2.warpAffine(I,M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=bm)
def rblur(I,dx,dy):
    """hurtigt sloer langs en retning (flytter fire gange)"""
    n=max(abs(dx),abs(dy))
    if n<4: return I
    q=2 if n>40 else 1; J=cv2.resize(I,(BW//q,BH//q),interpolation=cv2.INTER_AREA) if q>1 else I; x,y=dx*SK/q,dy*SK/q; J=ryst_blur(J,x,y) if max(abs(x),abs(y))<48 else ryst_blur(ryst_blur(J,x*.5,y*.5),x*.5,y*.5); return cv2.resize(J,(BW,BH),interpolation=cv2.INTER_LINEAR) if q>1 else J
def svirp(a,b,p,dx=1.,dy=0.,**k):
    """bordet rulles forbi: a ud, b ind"""
    e=eq(p); v=(eq(min(1,p+.04))-eq(max(0,p-.04)))/.08; ox,oy=dx*W,dy*H; vand=abs(dx)>=abs(dy); d=dx if vand else dy; n=int(round((1-e if d>0 else e)*(BW if vand else BH)))
    A,B=[cv2.warpAffine(I,np.float32([[1,0,s*ox*SK],[0,1,s*oy*SK]]),(BW,BH),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT) for I,s in ((a,-e),(b,1-e))]; F,G=(A,B) if d>0 else (B,A)
    return rblur(np.concatenate([F[:,:n],G[:,n:]],1) if vand else np.concatenate([F[:n],G[n:]],0),ox*v*.030,oy*v*.030)
def drej(a,b,p,ret=1,g=70,**k):
    """hele bordet drejer rundt"""
    e=eq(p); v=min(1.,(eq(min(1,p+.05))-eq(max(0,p-.05)))/.1/3.); I,r,z=(a,-ret*g*e*2,1+.35*e*2) if p<.5 else (b,ret*g*(1-e)*2,1+.35*(1-e)*2); d=v*15; return sum(skub(I,0,0,z*(1+.02*i),r+ret*d*i/3) for i in (-1,0,1))/3
def zoomind(a,b,p,x=W/2,y=H/2,z=5.,**k):
    e=p*p*(3-2*p); q=2; z1=math.exp(math.log(z)*e); f=lambda I,x,y,z:cv2.warpAffine(I,Kam(x,y,z).M*np.array([[1,1,SK],[1,1,SK]]),(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); d=.10*math.sin(pi*p); u=(1-e); fx,fy=ln(x,W/2,e),ln(y,H/2,e); K=lambda z:Kam((W/2-W/2/z+0) if 0 else x+(W/2-x)/z,y+(H/2-y)/z,z).M*np.array([[1,1,SK],[1,1,SK]]); A=sum(cv2.warpAffine(a,K(z1*(1+d*i)),(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT) for i in (0,.5,1))/3; z2=ln(.45,1,ud3(p)) if 0 else 1+.35*(1-e); Bb=skub(b,0,0,z2); m=sm(.42,.72,p); return A*(1-m)+Bb*m
def zoomud(a,b,p,z=1.9,**k):
    e=ud3(p); A=skub(a,0,0,1-.30*eio(min(1,p*1.6))); d=.06*(1-e); Bb=sum(skub(b,0,0,ln(z,1,e)*(1+d*i)) for i in (0,.5,1))/3; m=sm(.0,.30,p); return A*(1-m)+Bb*m
def lyn(a,b,p,farve=(.75,.88,1.25),styrke=3.2,**k):
    f=math.exp(-((p-.42)/.17)**2)+.45*math.exp(-((p-.80)/.09)**2); I=a if p<.42 else b; g=I.mean(2,keepdims=True); return I*(1+f*styrke*.8)+np.array(farve,f32)*f*styrke*(.10+.9*np.minimum(g*2,1))
def daek(a,b,p,T='x',sk=3.,rot=(8,-6),fra=(1.7,.1),til=(-1.7,-.1),lampe=None,**k):
    """en stor ting (serviet, seddel, aeske) glider hen over linsen og daekker klippet"""
    e=ln(p,eio(p),.35); x,y=ln(fra[0],til[0],e)*W+W/2,ln(fra[1],til[1],e)*H+H/2; v=((til[0]-fra[0])*W,(til[1]-fra[1])*H); B=Billede(0.,Kam(),lampe or Lampe(540,700,styrke=2.0)); I=(a if p<.5 else b).copy(); T=ting(T) if isinstance(T,str) else T; B.ting=[(T,x,y,sk,ln(rot[0],rot[1],e),140.,1.,None,1.,(v[0]*.03,v[1]*.03),1.,False,0.)]; S=B._skygger(); I*=.30+.70*S; B._tegn(I,B.ting[0]); return I
def _front(p,ret,t,q=4,bred=620.):
    """afstand fra boelgens forkant (enheder, + = allerede skyllet)"""
    x,y=np.meshgrid((np.arange(W//q)+.5)*q,(np.arange(H//q)+.5)*q); a=math.radians(ret); c,s=math.cos(a),math.sin(a); u=(x-W/2)*c+(y-H/2)*s; v=-(x-W/2)*s+(y-H/2)*c; L=abs(c)*W/2+abs(s)*H/2; n=stoej(512,41,3,3); g=n[(v*.22+90).astype(int)%512,int(40+t*30)%512]; fr=ln(-L-160,L+bred+160,p)+90*np.sin(v*.0052+1.3+t*2)+150*(g-.5); return (fr-u).astype(f32),x,y
def skyl(a,b,p,t=0.,ret=-90.,bred=900.,farve=(.80,.88,.92),lys=.52,ud=None,ton=(.80,.45,.32),**k):
    """en boelge skyller hen over bordet: skum foran, vand bagved, og det nye billede kommer frem under skummet"""
    d,x,y=_front(p,ret,t,4,bred); d=cv2.resize(d,(BW,BH),interpolation=cv2.INTER_LINEAR); F=skumtex(); n=F.shape[0]; X,Y=np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK); r=math.radians(ret); sx,sy=math.cos(r)*p*900,math.sin(r)*p*900; T=cv2.remap(F,(np.mod((X-sx)/900.*n,n)).astype(f32),np.mod((Y-sy)/900.*n,n).astype(f32),cv2.INTER_LINEAR); T=.6*T+.4*cv2.remap(F,(np.mod((Y-sy*.8)/330.*n,n)).astype(f32),np.mod((X-sx*.8)/330.*n,n).astype(f32),cv2.INTER_LINEAR)
    rho=np.where(d<0,0,np.where(d<70,d/70*1.35,1.35*np.clip(1-(d-70)/bred,0,1)**1.25)); f=np.clip((T-(1-rho))/.20+.25*(rho>.02),0,1)*np.minimum(1,rho*6); f=(f*f*(3-2*f))[...,None].astype(f32); w=np.clip(d/60,0,1)[...,None]; v=(np.exp(-np.clip(d,0,None)/ (bred*.55))*(d>0))[...,None]; I=a*(1-w)+b*w; I=I*(1-v*np.array(ton,f32)); g=cv2.GaussianBlur((d<0).astype(f32)*0+np.exp(-np.abs(d+36)/40).astype(f32),(0,0),4*SK)[...,None]; I=I*(1-.45*g*(d[...,None]<0)); sh=(.72+.5*T)[...,None]; return I*(1-f)+np.array(farve,f32)*lys*sh*f
def flod(a,b,p,t=0.,ret=90.,farve=(.36,.006,.014),**k):
    """vinen loeber ud over hele bordet og traekker sig vaek igen"""
    q=p*2 if p<.5 else (p-.5)*2; d,x,y=_front(eio(q)*.92+.04,ret,t,4,0.); d=cv2.resize(d,(BW,BH),interpolation=cv2.INTER_LINEAR); I=a if p<.5 else b; m=(np.clip(d/6,0,1) if p<.5 else 1-np.clip(d/6,0,1))[...,None]; k=np.exp(-(np.abs(d)/16)**1.5)[...,None]; X,Y=np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK); n=stoej(512,9,3,3)[((Y*.25+t*160).astype(int))%512,((X*.25).astype(int))%512][...,None]; V=np.array(farve,f32)*(.55+.9*n)+.05*k; hi=np.exp(-((d-22)/7)**2)[...,None]*.55; return I*(1-m)+(V+hi*np.array([1,.62,.45],f32))*m
def roeg(a,b,p,t=0.,farve=(.62,.60,.58),**k):
    s=math.sin(pi*p); X,Y=np.meshgrid((np.arange(W//4)+.5)*4,(np.arange(H//4)+.5)*4); n1=stoej(512,51,5,3); u=(X*.30+60*np.sin(Y*.004+t*3)).astype(int)%512; v=(Y*.24+t*420).astype(int)%512; n=n1[v,u]; n=.6*n+.4*stoej(512,52,5,4)[(Y*.4+t*620).astype(int)%512,(X*.45+50).astype(int)%512]; d=np.clip((n-(1-1.48*s))/.46,0,1); d=cv2.GaussianBlur(d.astype(f32),(0,0),3); d=cv2.resize(d,(BW,BH),interpolation=cv2.INTER_LINEAR)[...,None]; g=cv2.resize(cv2.GaussianBlur(n.astype(f32),(0,0),4),(BW,BH),interpolation=cv2.INTER_LINEAR)[...,None]; m=sm(.36,.64,p); I=a*(1-m)+b*m; return I*(1-d)+np.array(farve,f32)*(.45+.55*d)*(.30+1.05*g)*d
@mem(4)
def _rift(seed=2,ret=0):
    """et flaaet snit ned gennem billedet: afstand fra riften + hvid papirkant"""
    r=np.random.default_rng(seed); n=BH; q=np.cumsum(r.standard_normal(n)); q=cv2.GaussianBlur(q[:,None].astype(f32),(1,0),sigmaX=1,sigmaY=26*SK)[:,0]; q=(q-np.linspace(q[0],q[-1],n)); q=q/np.abs(q).max()*120*SK; f=cv2.GaussianBlur(r.standard_normal((n,1)).astype(f32),(1,0),sigmaX=1,sigmaY=2.2*SK)[:,0]*9*SK; x0=BW*.52+(np.arange(n)-n/2)*-.16+q; return (x0+f).astype(f32),(x0+f*2.4+cv2.GaussianBlur(r.standard_normal((n,1)).astype(f32),(1,0),sigmaX=1,sigmaY=12*SK)[:,0]*40*SK+20*SK).astype(f32)
def riv(a,b,p,lys=.62,**k):
    """billedet er papir og bliver revet over; det naeste ligger bagved"""
    x0,x1=_rift(); X=np.arange(BW,dtype=f32)[None]; e=p**1.7; out=b*(1-.55*(1-p)); r=1-kl(p*3.2); top=BH*(1.15-3.6*p*1.25)
    ys=np.arange(BH,dtype=f32)[:,None]; revet=sm(top-60*SK,top+60*SK,ys) if p<.36 else np.ones((BH,1),f32)
    for s in (-1,1):
        m=(X<x0[:,None]) if s<0 else (X>=x0[:,None]); hv=((X>=x0[:,None])&(X<x1[:,None])) if s<0 else np.zeros((BH,BW),bool); al=(m|hv).astype(f32); im=np.where(hv[...,None],np.array([.86,.84,.80],f32)*lys,a); M=Kam(W/2,H*1.15,1.,s*e*17).M.copy(); M[0,2]+=s*e*W*.95; M[1,2]+=H*.65+e*H*.20; M[:,2]*=SK; q=cv2.warpAffine(np.dstack([im,al]).astype(f32),M,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); sh=cv2.GaussianBlur(cv2.resize(q[...,3],(BW//4,BH//4)),(0,0),7*SK+1); sh=cv2.resize(sh,(BW,BH))[...,None]; out=out*(1-.5*sh*(1-e)); out=out*(1-q[...,3:])+q[...,:3]*q[...,3:]
    return out
def vend(a,b,p,hav_=None,**k):
    """bordet vender om paa den anden side; havet ses bagved"""
    e=eq(p); g=e*180; I=a if g<90 else b; Hm=homo(W/2,H/2,0,g if g<90 else g-180,0,2300.); s=1-.20*math.sin(pi*e); Z=np.array([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)],[0,0,1.]]); HH=_w(Z@Hm); m=np.ones((BH,BW),f32); q=cv2.warpPerspective(np.dstack([I,m]),HH,(BW,BH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); l=1-.55*math.sin(pi*e); bg=np.full_like(a,.004) if hav_ is None else hav_; return bg*(1-q[...,3:])+q[...,:3]*l
def cirkel(a,b,p,x=W/2,y=H/2,T=None,ring_=None,**k):
    """b vokser frem inde i en ring"""
    e=ud3(p); R=ln(0,1500,e*e); X,Y=np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK); d=R-np.hypot(X-x,Y-y); m=np.clip(d*SK+.5,0,1)[...,None].astype(f32); return a*(1-m)*(1-.5*np.exp(-np.clip(-d,0,None)/60)[...,None])+b*m
def snefog(a,b,p,t=0.,farve=(.80,.86,.96),**k):
    s=math.sin(pi*p)**.8; X,Y=np.meshgrid((np.arange(W//3)+.5)*3,(np.arange(H//3)+.5)*3); out=0
    for i,(z,v) in enumerate(((.9,1500),(.55,2300),(.34,3300))): n=stoej(512,60+i,6,24); out=np.maximum(out,np.clip((n[((Y*z-t*v*z*.5)+X*.22).astype(int)%512,((X*z)+t*300).astype(int)%512]-(.98-.62*s))/.16,0,1)*(1-.2*i))
    d=cv2.resize(cv2.GaussianBlur(out.astype(f32),(0,0),1.4),(BW,BH),interpolation=cv2.INTER_LINEAR)[...,None]; m=sm(.40,.60,p); I=a*(1-m)+b*m; w=.55*s; return (I*(1-w)+np.array(farve,f32)*.42*w)*(1-d)+np.array(farve,f32)*.62*d
def bladvend(a,b,p,t=0.,g=-9.,papir_=(.80,.79,.74),**k):
    """arket bliver bladret om: folden loeber skraat hen over billedet, bagsiden er blankt papir"""
    e=eio(p); xc=ln(W+190,-190,e); X,Y=np.meshgrid((np.arange(BW)+.5)/SK,(np.arange(BH)+.5)/SK); r=math.radians(g); d=(X-xc)*math.cos(r)+(Y-H/2)*math.sin(r)                            # d>0: bladet er loeftet vaek
    ud=(W+190-xc)*.98; bag=((d<0)&(d>-ud*.92))[...,None]; w=np.clip(-d/max(ud*.92,1),0,1); q=np.clip(-d/70,0,1); sh=(.50+.62*np.sin(np.clip(q,0,1)*pi*.62))*(1-.10*w); skyg=np.exp(-np.clip(d,0,None)/90)*(d>0); I=np.where((d<0)[...,None],a*(1-.42*np.exp(-np.clip(-d-ud*.92,0,None)/60)*(-d>ud*.92))[...,None],b*(1-.62*skyg)[...,None]); l=.30+1.1*np.clip(a.mean(2,keepdims=True)*0+float(np.percentile(a.mean(2)[::8,::8],70)),0,.7); return np.where(bag,np.array(papir_,f32)*l*sh[...,None],I).astype(f32)

__all__=[n for n in dir() if not n.startswith('__')]
