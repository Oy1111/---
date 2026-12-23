"""Outro på gaden: KING VON · LIL DURK og rækkerne LIKE / FØLG / SKRIV. Ikoner tegnes som former."""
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
ROWS=[('heart','LIKE','hvis den ramte'),('check','FØLG','for mere'),('bubble','SKRIV','hvad du synes')]
def out_(u): u=min(1,max(0,u)); v=u-1; return 1+v*v*(2.7*v+1.7)
def outro(t,sprite):
    D=[]
    if t<T0-.8: return D
    def add(s,x,y,t0,kind='n'):
        u=(t-t0)/.20
        if u<=0: return
        k=out_(u) if u<1 else 1.; sc=.72+.28*k; al=min(1,u*2.4); pu=0
        cx,cy=s['w']/2,-30; M=np.array([[sc,0,x+cx-sc*(cx-s['x0'])],[0,sc,y+cy-sc*(cy-s['y0'])+26*(1-min(1,u))**2],[0,0,1]],float); D.append((s,M,al,max(0,2.5*(1-u*2)),0,None))
    a=sprite('KING VON','n',58,'cream',.035); b=sprite('LIL DURK','n',58,'cream',.035); m=sprite('og','w',62,'cream'); tw=a['w']+m['w']+b['w']+2*26; x=540-tw/2; add(a,x,1318,T0-.36); add(m,x+a['w']+26,1318,T0-.36); add(b,x+a['w']+m['w']+52,1318,T0-.36)
    y=1410
    for i,(ic,n,s) in enumerate(ROWS):
        tt=T0+i*DT*.75; q=sprite(n,'n',66,'cream'); w=sprite(s,'s',52,'cream'); I=ik(ic,76); add(dict(I,y0=-40,w=76),196,y-71,tt); add(q,296,y,tt+.03); add(w,296+q['w']+24,y,tt+.09); y+=94
    w=sprite('og ønsk det næste nummer','s',45,'cream'); add(w,296,y-20,T0+3*DT*.75+.1)
    return D
