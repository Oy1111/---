# filmen klar: beskaaret, saa forsvindingspunktet ligger i (540, 1090), gjort sort-hvid med coverets roede, og gemt som billeder. python3 forb.py A B C ...
import sys,os,cv2,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from plan import *
cv2.setNumThreads(1); VX,VY=540,1090; f32=np.float32
def sm(x,a,b): q=np.clip((x-a)/(b-a),0,1); return q*q*(3-2*q)
def grad(I,gain,gam,mode):
    I=I.astype(f32)/255; Y=I@f32((.11,.56,.33)); mx=I.max(2); mn=I.min(2); d=mx-mn+1e-4; B,G,R=I[...,0],I[...,1],I[...,2]
    sat=d/(mx+1e-3); h=np.where(mx==R,((G-B)/d)%6,np.where(mx==G,(B-R)/d+2,(R-G)/d+4))*60; hr=np.minimum(h,360-h)
    m=np.zeros_like(Y) if mode=='n' else (1-sm(hr,15,27))*sm(sat,.38,.62)*sm(mx,.12,.30) if mode!='R' else (1-sm(hr,7,14))*sm(sat,.55,.75)*sm(mx,.34,.55); m=cv2.GaussianBlur(m,(0,0),2.)
    k=np.clip((Y*gain),0,None)**gam; k=k/(1+.28*k)*1.18; k=np.clip((k-.018)/(1-.018),0,1); O=np.repeat(k[...,None],3,2)
    v=np.clip(mx*1.25,0,1)[...,None]; rod=np.concatenate([.10*v+.5*(v**6),.07*v+.5*(v**6),v],2); O=O*(1-m[...,None])+rod*m[...,None]
    if mode=='rg':
        m=(1-sm(hr,9,20))*sm(sat,.50,.80)*sm(mx,.45,.72); m=cv2.GaussianBlur(m,(0,0),5.); O=np.repeat(k[...,None],3,2); O=O*(1-m[...,None])+rod*m[...,None]
        mg=sm(h,120,145)*(1-sm(h,195,215))*sm(sat,.14,.34)*sm(mx,.2,.4); mg=cv2.GaussianBlur(mg,(0,0),3.)[...,None]; gr=np.concatenate([.42*v+.4*v**6,v,.10*v+.5*v**6],2); O=O*(1-mg)+gr*mg
    return (np.clip(O,0,1)*255+.5).astype(np.uint8)
def uden_visker(c,n,a,b_,ts,ks,fps):
    """billeder, hvor bilens egen visker er i vejen, bliver byttet ud med det samme stykke lidt foer eller efter (sneen er alligevel ny hvert billede)"""
    G=[]; c.set(1,0)
    for i in range(n):
        if not c.grab(): break
        G.append(cv2.resize(cv2.cvtColor(c.retrieve()[1],cv2.COLOR_BGR2GRAY),(54,96),interpolation=cv2.INTER_AREA))
    G=np.array(G); md=np.median(G[::7],0); fr=((G<.62*md)&(md>70)).mean((1,2)); d=fr>np.median(fr)+.010; d=np.convolve(d,np.ones(3),'same')>0; ud={}; i=0
    while i<len(d):
        if d[i]:
            e=i
            while e<len(d) and d[e]: e+=1
            for o in sorted(range(-60,61),key=abs):
                if i+o>=0 and e+o<=len(d) and not d[i+o:e+o].any(): [ud.__setitem__(j,j+o) for j in range(i,e)]; break
            else: print('ingen plads',i,e)
            i=e
        else: i+=1
    print('visker i',int(d.sum()),'af',len(d)); return ud
def lav(s):
    navn,tid,(vx,vy),hh,gain,gam,sp,mode=FILM[s]; a,b_=ramme_omr(s); ud=f'film/s_{s}'; os.makedirs(ud,exist_ok=True); c=cv2.VideoCapture(f'film/raa/{navn}.mp4'); fps=c.get(5); n=int(c.get(7)); w0,h0=int(c.get(3)),int(c.get(4))
    k=hh/h0; x0=(1-vx if sp else vx)*w0*k-VX; y0=vy*hh-VY; M=f32([[k,0,-x0],[0,k,-y0]]); ts,ks=zip(*tid); pos=-1; I=None; taeller=0; OM=uden_visker(c,n,a,b_,ts,ks,fps) if s in 'DJ' else {}; pos=-99
    for i in range(a,b_):
        j=int(np.clip(round(np.interp(i/FPS,ts,ks)*fps),0,n-1)); j=OM.get(j,j); f=f'{ud}/{i+100:04d}.jpg'
        if os.path.exists(f) and '--ny' not in sys.argv: continue
        if j<pos or j-pos>60: c.set(1,max(0,j-1)); c.grab(); pos=j-1
        while pos<j: c.grab(); pos+=1; I=None
        if I is None: ok,I=c.retrieve()
        if not ok: print('FEJL',s,i,j); break
        J=I[:,::-1] if sp else I
        if k<.7: J=cv2.resize(J,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); M2=M*f32([[2,2,1]]); 
        else: M2=M
        O=cv2.warpAffine(J,M2,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); 
        if k>1.15: O=cv2.addWeighted(O,1.35,cv2.GaussianBlur(O,(0,0),2.2),-.35,0)
        O=grad(O,gain,gam,mode); top=int(np.ceil(max(0,-y0)))
        if top>2:                                                                     # over filmens kant: himlen fortsaetter op
            r=cv2.GaussianBlur(cv2.blur(O[top+2:top+26].mean(0,keepdims=True).astype(f32),(161,1)),(0,0),40)[0]; q=np.linspace(0,1,top+40)[:,None,None]; F=(r[None]*(.55+.45*q)); al=np.clip((np.arange(top+40)-top)/40,0,1)[:,None,None]; O[:top+40]=(F*(1-al)+O[:top+40]*al).astype(np.uint8)
        if s in BUND: yb=BUND[s]; q=cv2.GaussianBlur(O[yb-9:yb].astype(f32).mean(0,keepdims=True),(0,0),sigmaX=3); yy=np.arange(yb,1920).astype(f32)[:,None]; xx=540+(np.arange(1080,dtype=f32)[None]-540)*(yb-VY)/(yy-VY); O[yb:]=np.clip(cv2.remap(q,np.broadcast_to(xx,(1920-yb,1080)).astype(f32),np.zeros((1920-yb,1080),f32),cv2.INTER_LINEAR)*np.linspace(1,.8,1920-yb)[:,None,None],0,255).astype(np.uint8)
        cv2.imwrite(f,O,[1,93]); taeller+=1
    print(s,navn,a,b_,taeller,flush=True)
for s in [x for x in sys.argv[1:] if x in FILM]: lav(s)
