"""comp.py – ord + filmfinish oven på de renderede frames.
   comp.py stills UD t1 t2 …     |   comp.py video MAPPE a b (skriver MAPPE/00000.jpg …)"""
import cv2,numpy as np,sys,os,json,math,functools,random
from PIL import Image,ImageDraw,ImageFont
from words import L as LINES,beats,P0,BEAT0,DROP,LEAD
from pages import P as PAGES
TLOOP=55.5                          # 1332 billeder = 148 slag ved 160 bpm; billede 1332 = billede 0
def beats(a,b,P=.375,A=.04): k=math.ceil((a-A)/P-1e-9); return [A+P*i for i in range(k,math.ceil((b-A)/P-1e-9))]
cv2.setNumThreads(1); W,H,FPS=1080,1920,24; HERE=os.path.dirname(os.path.abspath(__file__)); f32=np.float32
def lin(t,a,b): return min(1.,max(0.,(t-a)/(b-a)))
def ss(x): return x*x*(3-2*x)
def outback(x,s=1.7): x=min(1,max(0,x))-1; return 1+x*x*((s+1)*x+s)
# ---------- teksturer ----------
@functools.lru_cache(None)
def noise_tex(h=700,w=1400,seed=3):
    r=np.random.default_rng(seed); o=np.zeros((h,w),f32)
    for s,a in((3,.35),(9,.35),(34,.5),(120,.5)): o+=a*cv2.resize(r.random((h//s+3,w//s+3)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC)
    return (o-o.mean())/o.std()
ANT,SCR='fonts/anton.ttf','fonts/playball.ttf'
@functools.lru_cache(None)
def fcap(path): f=ImageFont.truetype(path,1000); b=f.getbbox('H',anchor='ls'); return -b[1]/1000
@functools.lru_cache(None)
def alpha(text,path,cap,ss_=3,track=0.):
    """alfa + forskydning (x0,y0) af billedets hjørne i forhold til venstre grundlinje"""
    size=cap/fcap(path)*ss_; f=ImageFont.truetype(path,int(round(size))); pad=66*ss_
    if track: xs=[0.]; [xs.append(xs[-1]+f.getlength(c)+track*size) for c in text]; w=int(xs[-1]); b=f.getbbox(text,anchor='ls')
    else: b=f.getbbox(text,anchor='ls'); w=b[2]
    im=Image.new('L',(((w-min(0,b[0])+2*pad)//ss_+1)*ss_,((b[3]-b[1]+2*pad)//ss_+1)*ss_)); d=ImageDraw.Draw(im); ox,oy=pad-min(0,b[0]),pad-b[1]
    if track: [d.text((ox+x,oy),c,font=f,fill=255,anchor='ls') for c,x in zip(text,xs)]
    else: d.text((ox,oy),text,font=f,fill=255,anchor='ls')
    a=np.asarray(im,f32)/255; a=cv2.resize(a,(a.shape[1]//ss_,a.shape[0]//ss_),interpolation=cv2.INTER_AREA); return a,-ox/ss_,-oy/ss_,(w-min(0,b[0]))/ss_
def relief(a,s=1.7,k=.9):
    b=cv2.GaussianBlur(a,(0,0),s); gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3); return np.clip((gx*.55+gy*.85)*k,-1,1)
TONE={('cream','n'):(.925,.900,.850),('ink','n'):(.112,.104,.096)}
def shadow(a,tone):
    if tone=='cream': s=cv2.GaussianBlur(a,(0,0),15)*.62+cv2.GaussianBlur(a,(0,0),4)*.42; return np.clip(s,0,.86),7,12
    s=cv2.GaussianBlur(a,(0,0),13)*.36+cv2.GaussianBlur(a,(0,0),3.5)*.16; return np.clip(s,0,.6),9,17
@functools.lru_cache(None)
def sprite(text,kind,cap,tone,track=0.):
    path=ANT if kind in 'ng' else SCR; a,x0,y0,w=alpha(text,path,cap,3,track); h,wd=a.shape; sd=sum(map(ord,text)); nt=noise_tex(); oy,ox=(sd*37)%(nt.shape[0]-h) if nt.shape[0]>h else 0,(sd*91)%max(1,nt.shape[1]-wd); n=np.resize(nt[oy:oy+h,ox:ox+wd],(h,wd)) if nt[oy:oy+h,ox:ox+wd].shape!=(h,wd) else nt[oy:oy+h,ox:ox+wd]
    if kind in 'nw':
        c=np.array(TONE[(tone,'n')],f32)*(1.04 if kind=='w' else 1); rl=relief(a,1.8,.55); lum=1+(.030 if tone=='cream' else .10)*n; col=c[None,None]*lum[...,None]
        col=col+np.where(rl>0,rl*(.10 if tone=='cream' else .42),rl*(.42 if tone=='cream' else .10))[...,None]*np.array((1,.97,.92),f32)
    else:
        yy=(np.arange(h,dtype=f32)+y0+cap)/max(cap,1); g=np.stack([np.interp(yy,[-.2,.25,.55,.85,1.3],v) for v in (([1.,1.,.86,.96,.80],[.86,.82,.60,.73,.52],[.56,.48,.22,.38,.18]) if tone=='cream' else ([.58,.56,.42,.52,.36],[.38,.355,.235,.32,.20],[.11,.095,.03,.075,.02]))],1).astype(f32)
        rl=relief(a,1.3,.8); col=np.repeat(g[:,None],wd,1)*(1+.035*n)[...,None]+np.where(rl>0,rl*.40,rl*.34)[...,None]*np.array((1,.88,.62),f32)
    col=np.clip(col,0,1)*a[...,None]; s,dx,dy=shadow(a,tone); return dict(rgb=col[...,::-1].copy(),a=a,s=s,x0=x0,y0=y0,sdx=dx,sdy=dy,w=w)
# ---------- 3D-nøgleord ----------
@functools.lru_cache(None)
def kmeta(nm): return json.load(open(f'kw/{nm}/meta.json')) if os.path.exists(f'kw/{nm}/meta.json') else None
@functools.lru_cache(160)
def kimg(nm,fr,cap,tone):
    p=f'kw/{nm}/{fr}.png'; m=kmeta(nm)
    if not os.path.exists(p):
        c=sorted(x for x in os.listdir(f'kw/{nm}') if x.startswith(fr[0]) and x.endswith('.png'))
        if not c: return None
        p=f'kw/{nm}/'+min(c,key=lambda x:abs(int(x[1:3])-int(fr[1:3])))
    q=cv2.imread(p,-1).astype(f32)/255; c=q[...,:3]; sat=np.clip((c.max(2)-c.min(2))*5-.35,0,1)[...,None]
    if nm.endswith('light'): c=c*(sat+(1-sat)*np.array((1.06,1.13,1.17),f32))+(1-sat)*.02
    elif nm.endswith('dark'): c=c*(sat*1.10+(1-sat)*np.array((.60,.62,.64),f32))
    else: c=np.clip(c*1.04,0,1)**1.06
    q[...,:3]=np.clip(c,0,1)*q[...,3:]; k=cap/m['cap']; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA); q=np.clip(q,0,1); pad=40; q=cv2.copyMakeBorder(q,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0); a=q[...,3]
    if k>1: b=cv2.GaussianBlur(q,(0,0),1.1); q=np.clip(q+.45*(q-b),0,1); a=q[...,3]; q[...,:3]=np.minimum(q[...,:3],a[...,None])
    s,dx,dy=shadow(a,tone); return dict(rgb=q[...,:3].copy(),a=a.copy(),s=np.clip(s*1.15,0,.9),x0=-m['ox']*k-pad,y0=-(m['top']+m['cap'])*k-pad,sdx=dx+4,sdy=dy+6,w=m['W']*m['cap']*k)
def flip(s,tone):
    """samme ord i modsat tone (til delt sort/hvid tekst)"""
    if 'flip' in s: return s['flip']
    a=np.maximum(s['a'],1e-3)[...,None]; c=s['rgb']/a; sat=np.clip((c.max(2)-c.min(2))*5-.35,0,1)[...,None]; l=c.mean(2,keepdims=True)
    n=(.70+l*.75)*np.array((.90,.96,1.),f32) if tone=='ink' else np.clip((l-.78)*.5+.055,.03,.22)*np.array((.95,.98,1.),f32)
    s['flip']=np.clip(c*sat+n*(1-sat),0,1).astype(f32)*s['a'][...,None]; return s['flip']
KT={'KING':'gold','VON':'gold'}
def kname(word,tone): return word.replace("'","")+'_'+tone
# ---------- layout ----------
def place():
    out=[]
    for p in PAGES:
        y=p['y']; kt=p.get('kt') or ('dark' if p['tone']=='ink' else 'light')
        for q in p['rows']:
            Hc=q['H']; it=[]
            def build(sc):
                it.clear(); x=0
                for wi in q['w']:
                    tx,t,kd=LINES[wi[0]][wi[1]]
                    if kd=='K':
                        nm=kname(tx,KT.get(tx,kt)); m=kmeta(nm); w=(m['W']*Hc*sc) if m else len(tx)*.5*Hc*sc; it.append([wi,tx,t,'K',Hc*sc,x,w,nm]); x+=w+.17*Hc*sc
                    else:
                        cap=Hc*sc*(1. if kd=='n' else (1. if Hc<140 else .66)); w=sprite(tx,kd,round(cap),p['tone'])['w']; it.append([wi,tx,t,kd,round(cap),x,w,None]); x+=w+(.20*Hc*sc if Hc>=140 else .30*Hc*sc)
                return max(i[5]+i[6] for i in it)
            tw=build(1.)
            if tw>940: sc=940/tw; tw=build(sc)
            else: sc=1.
            hh=max(i[4] for i in it); base=y+hh
            for i in it: out.append(dict(id=i[0],text=i[1],t=i[2],kind=i[3],cap=i[4],x=W/2-tw/2+i[5],y=base,w=i[6],nm=i[7],out=p['out'],how=p.get('how','std'),tone=p['tone'],split=p.get('split',False),sk=p.get('sk','s'),dyb=p.get('dyb',1.)))
            y=base+(34 if Hc>=140 else 30)
    return out
WD=place()
# ---------- bevægelse pr. ord ----------
def mod(w,t):
    """(dx,dy,rot°,skala) ord-særlig bevægelse"""
    a=t-w['t']; tx=w['text']; e=lambda d: math.exp(-d*max(0,a))
    if tx=='DAMN': return (30*e(3.4)*math.sin(a*15.5)*(a>0),0,2.2*e(3.4)*math.sin(a*15.5)*(a>0),1)
    if tx=='CRAZY': k=1-outback(lin(a,-.10,.20),1.5); return (0,0,(-170 if w['t']>40 else -26)*k+(3.2*math.sin(a*9)*e(1.6) if a>.2 else 0),1+.10*k)
    if tx=='FAIR': return (0,10*e(3),-3.5+(9*e(3.2)*math.cos(a*11) if a>0 else 9),1)
    if tx=='HIT' and w['kind']=='K': return (-46*e(13)*(a>0),0,-3*e(9),1+.10*e(12))
    if tx=='PERSONAL': pu=max([math.exp(-9*(t-b)) for b in beats(49.5,50.6) if t>=b] or [0]); return (0,0,0,1+.055*pu)
    if tx=='HITS': return (0,-24*abs(math.sin(a*14))*e(5)*(a>0),0,1+.14*e(12))
    if tx=='SHIFT': return (150*(1-outback(lin(a,-.05,.16),1.4)),0,0,1)
    if tx=='LATE': return (-150*(1-outback(lin(a,-.05,.16),1.4)),0,0,1)
    if tx=="LYIN'": return (0,0,0,1+.06*e(9))
    if tx=='TURN': return (0,0,-14*(1-outback(lin(a,-.05,.18),2.2)),1)
    if tx=='MAKE' or tx=='IT' and w['t']>47: return (0,26*lin(a,.10,.4)**2*0,0,1)
    return (0,0,0,1)
def draw_list(t):
    """-> liste af (sprite, matrix, alfa, blur, gråning)"""
    D=[]; ST=[]
    for w in WD:
        t0=w['t']-LEAD
        if t<t0-(.13 if w['kind']=='K' else 0): continue
        dx,dy,ro,sc=mod(w,t); al=1.; bl=0.; gr=0.; cx,cy=w['w']/2,-w['cap']/2; wipe=None
        if w['kind']=='K':
            m=kmeta(w['nm'])
            if not m: continue
            if t>=w['out']:
                k=int((t-w['out'])*FPS+1e-6)
                if w['how']=='cut' or k>=m['no']: continue
                fr=f'o{k:02d}'; al=1. if k<m['no']-3 else (m['no']-k)/4
            else:
                k=int(math.floor((t-w['t']+.045)*FPS+1e-6))+m['t0']
                if k<0: continue
                fr=f"i{min(k,m['ni']-1):02d}"
            s=kimg(w['nm'],fr,round(w['cap']),w['tone'])
            if s is None: continue
        else:
            s=sprite(w['text'],w['kind'] if w['kind']=='n' else w['sk'],w['cap'],w['tone']); u=lin(t,t0,t0+(.15 if w['kind']=='n' else .13))
            if t>=w['out']:
                k=(t-w['out'])/.125
                if k>=1 or w['how']=='cut': continue
                al=(1-k)**1.2; dy-=30*k**1.4; bl=6*k; gr=.6*k
            elif w['kind']=='n': sc*=1+.34*(1-u)**2.6 if u<1 else 1; bl=max(0,3.4*(1-u*2.6)); al=min(1,.72+u*2)
            else: dy+=14*(1-u)**2; wipe=u if u<1 else None; al=min(1,.35+u*1.6)
        c,q=math.cos(math.radians(ro))*sc,math.sin(math.radians(ro))*sc; px,py=w['x']+cx+dx,w['y']+cy+dy
        M=np.array([[c,-q,px-c*(cx-s['x0'])+q*(cy-s['y0'])],[q,c,py-q*(cx-s['x0'])-c*(cy-s['y0'])],[0,0,1]],float); D.append((s,M,al,bl,gr,wipe,(w['tone'] if w['split'] else None),w['dyb']))
    return D
# ---------- kamera-uro ----------
SHK=[(2.62,5),(4.28,7),(5.97,8),(7.89,6),(10.53,8),(11.25,9),(11.96,8),(13.45,20),(13.60,12),(14.92,14),(16.28,5),(16.55,6),(17.28,10),(17.51,8),(17.68,11),(17.93,17),(19.45,9),(20.92,11),(22.53,5),(23.25,9),(23.66,9),(23.90,14),(24.39,11),(24.76,8),(25.50,14),(26.92,11),(27.74,5),(28.80,9),(28.93,10),(29.11,10),(29.29,10),(29.55,8),(30.70,5),(31.46,6),(31.75,6),(32.52,5),(33.69,6),(34.80,6),(35.61,8),(37.37,7),(38.50,9),(38.80,9),(40.30,16),(40.61,6),(43.20,8),(44.57,9),(46.02,14),(46.41,10),(47.48,7),(47.75,8),(48.07,22),(49.52,9),(49.97,7),(50.35,7),(52.30,9),(53.62,6),(53.80,7),(53.94,15)]
def nz1(x,s): i=math.floor(x); f=x-i; f=f*f*(3-2*f); h=lambda k: (math.sin(k*127.1+s*311.7)*43758.5453)%1*2-1; return h(i)*(1-f)+h(i+1)*f
def wobble(t):
    a=wob(t); u=ss(lin(t,TLOOP-.7,TLOOP))
    return a if u<=0 else a*(1-u)+wob(t-TLOOP)*u
def wob(t):
    drum=.35 if 36.1<t<48.04 or t<.39 else 1.; pu=max([math.exp(-7.5*(t-b)) for b in beats(t-.6,t+.001)] or [0]); dx=dy=0.
    for k,(T,A) in enumerate(SHK):
        a=t-T+.02
        if 0<=a<.6: e=A*math.exp(-8.5*a); dx+=e*math.sin(a*71+k*2.1)*.75; dy+=e*math.cos(a*83+k*1.3)
    f=round(t*FPS); dx+=1.5*nz1(f*.37,1)+.5*nz1(f*1.7,5); dy+=1.8*nz1(f*.33,2)+.6*nz1(f*1.9,6)-3.2*pu*drum; ro=.05*nz1(f*.21,3); sc=1.019+.0055*pu*drum; c,s=math.cos(math.radians(ro))*sc,math.sin(math.radians(ro))*sc
    return np.array([[c,-s,W/2+dx-c*W/2+s*H/2],[s,c,H/2+dy-s*W/2-c*H/2],[0,0,1]],float)
# ---------- tegn ----------
def blit(img,s,M,al,bl,gr,wipe,sp,dyb,lum,shadow_pass):
    h,w=s['a'].shape
    if shadow_pass: M=M.copy(); M[0,2]+=s['sdx']; M[1,2]+=s['sdy']
    c=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]],float); x0,y0=int(max(0,math.floor(c[0].min())-2)),int(max(0,math.floor(c[1].min())-2)); x1,y1=int(min(W,math.ceil(c[0].max())+3)),int(min(H,math.ceil(c[1].max())+3))
    if x1<=x0 or y1<=y0: return
    N=M.copy(); N[0,2]-=x0; N[1,2]-=y0; sz=(x1-x0,y1-y0); A=s['s'] if shadow_pass else s['a']; a=cv2.warpAffine(A,N[:2],sz,flags=cv2.INTER_LINEAR if shadow_pass else cv2.INTER_CUBIC)
    if bl>.3: a=cv2.GaussianBlur(a,(0,0),bl)
    k=al
    if wipe is not None: xx=(np.arange(sz[0],dtype=f32)+x0-c[0].min()-60)/max(1,c[0].max()-c[0].min()-120); k=al*np.clip((wipe*1.35-xx)/.35+.0,0,1)[None]
    R=img[y0:y1,x0:x1]
    if shadow_pass: R*=(1-np.clip(a*k*dyb*(.8 if sp else 1),0,.93))[...,None]; return
    c_=cv2.warpAffine(s['rgb'],N[:2],sz,flags=cv2.INTER_CUBIC)
    if sp:
        q=cv2.warpAffine(flip(s,sp),N[:2],sz,flags=cv2.INTER_CUBIC); m=np.clip((lum[y0:y1,x0:x1]-.40)/.07+.5,0,1); m=m if sp=='ink' else 1-m; c_=c_*m[...,None]+q*(1-m[...,None])
    if bl>.3: c_=cv2.GaussianBlur(c_,(0,0),bl)
    if gr: c_=c_*(1-gr)+(a*.45)[...,None]*gr
    kk=k if isinstance(k,float) or np.ndim(k)==0 else k[...,None]; a=np.clip(a,0,1); R*=1-np.clip(a*k,0,1)[...,None]; R+=np.clip(c_,0,1)*kk
# ---------- finish ----------
@functools.lru_cache(None)
def grains():
    o=[]
    for i in range(7):
        r=np.random.default_rng(90+i); g=r.normal(0,1,(H//2+60,W//2+60)).astype(f32); a=cv2.GaussianBlur(cv2.resize(g,(W+120,H+120),interpolation=cv2.INTER_CUBIC),(0,0),.6); b=cv2.GaussianBlur(r.normal(0,1,(H+120,W+120)).astype(f32),(0,0),.75); g=a/a.std()*.45+b/b.std()*.80; o.append(g)
    return o
@functools.lru_cache(None)
def vign(): y,x=np.mgrid[0:H,0:W].astype(f32); r=np.hypot((x-W/2)/(W*.78),(y-H*.50)/(H*.66)); return (1-.34*np.clip(r-.28,0,1)**1.7*1.55)[...,None].astype(f32)
def finish(I,f):
    r=random.Random(f*7+1); L_=I[...,0]*.11+I[...,1]*.59+I[...,2]*.30
    # halation + blød glød
    d=cv2.resize(I,(W//6,H//6),interpolation=cv2.INTER_AREA); l=d.max(2); hi=np.clip((l-.80)/.2,0,1)*np.clip((d[...,2]-d[...,0])*3+.22,0,1); h1=cv2.GaussianBlur(hi,(0,0),4.5); h2=cv2.GaussianBlur(hi,(0,0),17); g=cv2.resize(h1*.15+h2*.13,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; I=1-(1-np.clip(I,0,1))*(1-g*np.array((.30,.60,1.),f32))
    I=I+.36*(I-.44)*I*(1-I)*2.2   # let S-kurve
    I*=vign()*(1+.009*nz1(f*.83,9)+.004*nz1(f*2.1,4))
    # støv, hår, ridser
    for _ in range(r.choice((0,1,1,2,3))):
        x,y,q=r.randrange(W),r.randrange(H),r.uniform(.8,2.8); v=.10 if L_[y,x]>.45 else .85; cv2.ellipse(I,(x,y),(max(1,int(q*r.uniform(.7,1.8))),max(1,int(q))),r.uniform(0,180),0,360,(v,v,v),-1,cv2.LINE_AA)
    s=random.Random(f//2*13+5)
    if s.random()<.085:
        x,y=s.randrange(80,W-80),s.randrange(80,H-80); a=s.uniform(0,6.28); pt=[]; 
        for k in range(26): a+=s.uniform(-.34,.34); x+=4.6*math.cos(a); y+=4.6*math.sin(a); pt.append((x,y))
        cv2.polylines(I,[np.array(pt,np.float32).round().astype(np.int32)],False,(.12,.12,.12),1,cv2.LINE_AA)
    s=random.Random(f//9*31+7)
    if s.random()<.30: x=int(s.uniform(60,W-60)+2*nz1(f*.6,8)); I[:,x:x+1]+=.045; I[:,x+1:x+2]-=.03
    g=grains()[f%7]; oy,ox=r.randrange(0,118),r.randrange(0,118); g=g[oy:oy+H,ox:ox+W]
    if r.random()<.5: g=g[:,::-1]
    amp=.0155+.0115*np.clip(1-np.abs(L_-.42)*2.1,0,1); I=I+(g*amp)[...,None]*np.array((.94,1.,1.05),f32)
    return np.clip(.076+I*.924,0,1)*np.array((.972,.990,1.),f32)
def base_path(f,near=True):
    for q in ([0]+([-1,1,-2,2,-3,3,-4,4] if near else [])):
        for d in('block','stage','final'):
            for k in(('','w') if q==0 else ('',)):
                p=f'fr/{d}/{k}{f+q:05d}.jpg'
                if os.path.exists(p): return p
def load(f,still=None):
    p=still or base_path(f)
    if not p: return np.full((1280,720,3),.3,f32),None
    I=cv2.imread(p).astype(f32)/255
    if I.shape[1]!=720: I=cv2.resize(I,(720,1280),interpolation=cv2.INTER_CUBIC)
    return I,p
from outro import outro,maerke
# lille ansigtslys i efterbehandlingen: (t0,t1,scene,verdenspunkt,radius m,styrke)
FACE=[(36.72,39.08,'stage',(0.,-.13,1.835),.21,1.15),(29.45,34.30,'block',(7.60,-20.90,1.485),.18,1.05,.25),(29.45,32.65,'block',(7.57,-21.72,1.455),.17,.55,.12)]
@functools.lru_cache(None)
def cams(d): q=np.load(f'fr/cam_{d}.npz'); return {int(f):(np.linalg.inv(M),P) for f,M,P in zip(q['f'],q['M'],q['P'])}
def facelight(I,f):
    t=f/FPS
    for t0,t1,d,p,r,g,*fa in FACE:
        fa=fa[0] if fa else .06; k=ss(lin(t,t0,t0+fa))*(1-ss(lin(t,t1-fa,t1)))
        if k<=0 or f not in cams(d): continue
        Mi,P=cams(d)[f]; v=Mi@np.array([*p,1.]); z=-v[2]
        if z<.2: continue
        x=((P[0,0]*v[0]+P[0,2]*v[2])/z+1)*360; y=(1-(P[1,1]*v[1]+P[1,2]*v[2])/z)*640; R=r*P[1,1]*640/z; h,w=I.shape[:2]; q=w/720.; x*=q; y*=q; R*=q
        x0,x1,y0,y1=[int(np.clip(a,0,b)) for a,b in((x-3*R,w),(x+3*R,w),(y-3*R,h),(y+3*R,h))]
        if x1<=x0 or y1<=y0: continue
        gy,gx=np.mgrid[y0:y1,x0:x1].astype(f32); m=np.exp(-(((gx-x)/R)**2+((gy-y)/(R*1.15))**2)); zp=next((q_ for q_ in(f'fr/{d}/{e:05d}_z.exr' for e in(f,f-1,f+1)) if os.path.exists(q_)),None)
        if zp:   # kun figuren, ikke luften bag den
            import OpenEXR; Z=np.asarray(OpenEXR.File(zp).channels()['V'].pixels,f32); Z=cv2.resize(cv2.GaussianBlur((np.abs(np.minimum(Z,99.)-z)<.42).astype(f32),(0,0),1.6),(w,h),interpolation=cv2.INTER_LINEAR)[y0:y1,x0:x1]; m=m*Z
        I[y0:y1,x0:x1]*=(1+g*k*m)[...,None]
    return I
def frame(f,still=None,raw=False):
    t=f/FPS; I,p=load(f,still); I=facelight(I,f); G=wobble(t); S=np.array([[1.5,0,.25],[0,1.5,.25],[0,0,1]],float); I=cv2.warpAffine(I,(G@S)[:2],(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101); b=cv2.GaussianBlur(I,(0,0),1.5); I=np.clip(I+.38*(I-b),0,1)
    D=[(s,G@M,al,bl,gr,wi,sp,dy) for s,M,al,bl,gr,wi,sp,dy in draw_list(t)]; D+=[(s,G@M,al,bl,gr,wi,None,1.) for s,M,al,bl,gr,wi in outro(t,sprite)]; I=maerke(I,t,G,sprite)
    dk=ss(lin(t,22.0,22.3))*(1-ss(lin(t,23.85,24.05)))
    if dk>0: I*=(1-.60*dk*np.exp(-(((np.arange(H,dtype=f32)-330)/300)**4)))[:,None,None]
    lum=cv2.GaussianBlur(I[...,0]*.11+I[...,1]*.59+I[...,2]*.30,(0,0),4.) if any(d[6] for d in D) or 48.8<t<50.1 else None
    # lys dis bag blæk-tekst på urolig facade
    if 48.9<t<50.0:
        m=np.zeros((H,W),f32)
        for s,M,al,bl,gr,wi,sp,dy in D:
            q=s['s'].shape; m=np.maximum(m,cv2.warpAffine(cv2.GaussianBlur(s['a'],(0,0),15),M[:2],(W,H),flags=cv2.INTER_LINEAR)*al)
        m=np.clip(cv2.GaussianBlur(m,(0,0),16)*1.5,0,.72)*np.clip((lum-.18)/.25,0,1); I+=(np.array((.80,.835,.85),f32)-I)*m[...,None]
    for d in D: blit(I,*d,lum,True)
    for d in D: blit(I,*d,lum,False)
    I=finish(I,f); return (np.clip(I,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    os.chdir(HERE); mode,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
    if mode=='stills':
        for a in sys.argv[3:]:
            t=float(a); f=round(t*FPS); st=f'test/s_{t:05.2f}.jpg'; st=st if os.environ.get('STILL') and os.path.exists(st) else None; cv2.imwrite(f'{out}/{t:05.2f}.jpg',frame(f,st),[1,93])
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); step=int(sys.argv[5]) if len(sys.argv)>5 else 1; off=int(sys.argv[6]) if len(sys.argv)>6 else 0
        for f in range(a+off,b,step):
            if os.environ.get('SPRING') and os.path.exists(f'{out}/{f:05d}.jpg'): continue      # SPRING=1: spring færdige over
            cv2.imwrite(f'{out}/{f:05d}.jpg',frame(f),[1,96])
