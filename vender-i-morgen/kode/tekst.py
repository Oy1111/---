"""tekst: overlay som i referencerne (lille linje + kaempe noegleord, ord for ord), display-tekst og tryk"""
from kerne import *
CREME=(.965,.945,.905);SORT=(.055,.052,.050);ACC=(1.,.355,.115);GRAA=(.62,.61,.59)
lina=lambda c:np.float32([x**2.2 for x in c])
FP=dict(anton='ttf/anton.ttf',sofia='ttf/sofia.ttf',barlow='ttf/barlow.ttf',barlow9='ttf/barlow9.ttf',barlow5='ttf/barlow5.ttf',league='ttf/league.ttf',shoulders='ttf/shoulders.ttf',seg='ttf/dseg7bi.ttf',segn='ttf/dseg7b.ttf')
@functools.lru_cache(None)
def face(n): return skia.Typeface.MakeFromFile(K+FP[n])
@functools.lru_cache(4096)
def fnt(n,s): f=skia.Font(face(n),s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);f.setHinting(skia.FontHinting.kNone);return f
@functools.lru_cache(4096)
def bred(t,n,s,sp=0): return fnt(n,s).measureText(t)+sp*max(0,len(t)-1)
@functools.lru_cache(512)
def versal(n): r=skia.Rect();fnt(n,1000).measureText('H',bounds=r);return -r.top()/1000
def farve(c,a=1.): return skia.Color4f(c[0],c[1],c[2],a)
def maling(c,a=1.,blur=0,**k):
    p=skia.Paint(AntiAlias=True,**k);p.setColor4f(farve(c,a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def skriv(c,t,x,y,n,s,p,sp=0,just=0):
    """x: midte (just=0), venstre (-1) eller hoejre (1)"""
    f=fnt(n,s);w=bred(t,n,s,sp);x-=w/2 if just==0 else 0 if just<0 else w
    if not sp: c.drawString(t,x,y,f,p);return
    for ch in t: c.drawString(ch,x,y,f,p);x+=f.measureText(ch)+sp
def passe(t,n,maxb,maxh=1e9):
    s=200*maxb/max(1,bred(t,n,200));return min(s,maxh/versal(n))
class Lag:
    """et gennemsigtigt teksttaeppe i skaermens stoerrelse; tegnes ovenpaa det faerdige billede"""
    def __init__(s,w=W,h=H): s.w,s.h=w,h;s.S=skia.Surface(w,h);s.c=s.S.getCanvas();s.c.clear(0);s.brugt=False
    def arr(s): a=np.asarray(s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType));return a
    def ovenpaa(s,img):
        if not s.brugt: return img
        a=np.ndarray((s.h,s.w,4),np.uint8);s.S.readPixels(skia.ImageInfo.Make(s.w,s.h,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,s.w*4,0,0);ys=np.where(a[:,:,3].any(1))[0]
        if len(ys)==0: return img
        y0,y1=ys[0],ys[-1]+1;_over(img[y0:y1],a[y0:y1]);return img
    def ord(s,t,tx,t0,x,y,str_,n='anton',f=CREME,just=0,spoeg=.20,fra=None,til=None,pop=.10,skygge=.60,sp=0,skaev=0,roere=0.,ud=.10):
        """et ord: staar svagt fra 'fra', slaar ind paa t0, vaek ved til"""
        if til is not None and t>=til+ud: return
        af=1. if til is None else 1-lin(t,til,til+ud);fra=t0 if fra is None else fra
        if t<fra: return
        s.brugt=True;c=s.c;vh=versal(n)*str_;w=bred(tx,n,str_,sp);x-=0 if just==0 else -w/2 if just<0 else w/2
        if t<t0-.001: a=spoeg*lin(t,fra,fra+.10)*af;k=1.
        else: q=min(1,(t-t0)/.13);a=(.55+.45*min(1,(t-t0)/.05))*af;k=1+pop*(1-back(q,2.2)) if pop else 1.
        c.save();c.translate(x,y-vh/2);c.scale(k,k)
        if roere and t>=t0: r=rng(round(t*FPS),x);z=roere*math.exp(-(t-t0)/.28);c.translate(*(r.normal(0,1,2)*z));c.rotate(float(r.normal(0,.10)*z*.25))
        if skaev: c.skew(-skaev,0)
        if skygge and t>=t0-.001: skriv(c,tx,0,vh/2+str_*.035,n,str_,maling((0,0,0),skygge*a,blur=max(3,str_*.075)),sp);skriv(c,tx,0,vh/2+2,n,str_,maling((0,0,0),skygge*.55*a,blur=2.5),sp)
        skriv(c,tx,0,vh/2,n,str_,maling(f,a),sp);c.restore()
    def linje(s,t,O,y,str_,n='anton',maxb=940,x=W/2,mel=.24,f=CREME,**k):
        """O: [(ord,tid[,farve])]. Hele linjen staar svagt fra foerste ord"""
        tot=sum(bred(o[0],n,str_) for o in O)+mel*str_*(len(O)-1)
        if tot>maxb: str_*=maxb/tot;tot=maxb
        xx=x-tot/2;fra=k.pop('fra',O[0][1]-.06)
        for o in O: w=bred(o[0],n,str_);s.ord(t,o[0],o[1],xx+w/2,y,str_,n,f=o[2] if len(o)>2 else f,fra=fra,**k);xx+=w+mel*str_
        return str_
@nb.njit(fastmath=True,cache=True)
def _over(img,a):
    h,w,_=img.shape
    for i in range(h):
        for j in range(w):
            q=a[i,j,3]
            if q:
                k=1-q/255.
                for c in range(3): img[i,j,c]=img[i,j,c]*k+a[i,j,c]/255.
class Blok:
    """tekstblok med faste linjer: hver linje = ([(ord,tid[,farve])],stoerrelse,farve[,skrift]). y0 = versalernes overkant i foerste linje"""
    def __init__(s,G,t,L,y0=170,gab=30,x=W/2,maxb=940,til=None,mel=.24,**k):
        y=y0
        for q in L:
            O,st,f=q[:3];n=q[3] if len(q)>3 else 'anton';tot=sum(bred(o[0],n,st) for o in O)+mel*st*(len(O)-1);st=min(st,st*maxb/tot);y+=versal(n)*st;ex=dict(q[4]) if len(q)>4 else {};G.linje(t,O,y,st,n,maxb,x,mel,f,til=til,**{**k,**ex});y+=gab
        s.y=y-gab
# ---------- tegn til en flade: returnerer lineaer farve + alfa ----------
def flade_tegn(w,h,fn):
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);fn(c);a=np.ndarray((h,w,4),np.uint8);S.readPixels(skia.ImageInfo.Make(w,h,skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),a,w*4,0,0);return lut(a[:,:,:3]),a[:,:,3].astype(np.float32)/255.
_L=(np.arange(256)/255.)**2.2
def lut(a): return _L.astype(np.float32)[a]
# ---------- LED-prikker og 7-segment ----------
@functools.lru_cache(512)
def prikker(tekst,kol=64,raek=16,n='barlow9',st=19,px=10,ghost=True):
    """matrix-display: teksten samples ned til prikker. Returnerer lysstyrke raek*px x kol*px"""
    S=skia.Surface(kol*4,raek*4);c=S.getCanvas();c.clear(0);s=st*4;w=bred(tekst,n,s);k=min(1,(kol*4-8)/max(1,w));f=skia.Font(face(n),s);f.setScaleX(k);c.drawString(tekst,(kol*4-w*k)/2,raek*2+versal(n)*s/2,f,maling((1,1,1)));a=np.ndarray((raek*4,kol*4,4),np.uint8);S.readPixels(skia.ImageInfo.Make(kol*4,raek*4,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,kol*16,0,0);b=cv2.resize(a[:,:,0],(kol,raek),interpolation=cv2.INTER_AREA).astype(np.float32)/255;b=np.clip((b-.38)*4,0,1)
    y,x=np.mgrid[0:px,0:px]+.5;d=np.clip((px*.41-np.hypot(x-px/2,y-px/2))+.5,0,1);return (np.kron(b+(.007 if ghost else 0),d)).astype(np.float32)
@functools.lru_cache(512)
def syvseg(tekst,w=640,h=224,n='segn',st=None,ghost=.012):
    st=st or min(h*.72/versal('segn') if 0 else h*.74,w*.92/max(.01,bred(tekst.replace('1','8'),n,1000)/1000));S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);f=fnt(n,st);W8=bred(tekst.replace('1','8'),n,st);x=(w-W8)/2
    for ch in tekst:
        cw=f.measureText('8' if ch.isdigit() or ch in' !-' else ch)
        if ch.isdigit() or ch in ' !-': c.drawString('8',x,h/2+st/2,f,maling((1,1,1),ghost))
        if ch!=' ': c.drawString(ch,x+cw-f.measureText(ch) if ch.isdigit() else x,h/2+st/2,f,maling((1,1,1)))
        x+=cw
    a=np.ndarray((h,w,4),np.uint8);S.readPixels(skia.ImageInfo.Make(w,h,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),a,w*4,0,0);return a[:,:,0].astype(np.float32)/255
LED=(1.,.30,.07)
def display(img,quad,m,farve_=LED,st=2.6):
    """lysende display paa pladen"""
    c=lina(farve_)*st;src=m[...,None]*c;return paa(img,quad,src.astype(np.float32),None,'lys')
if __name__=='__main__':
    a=[]
    for t in('I MORGEN','BALLADE','VÆLG PROGRAM','STABILT'): a.append(np.pad(prikker(t),((4,4),(0,0))))
    for t in('23:05','00:00','06:12','1400'): a.append(syvseg(t))
    z=np.vstack(a);im=np.repeat(z[...,None],3,2)*A3(1,.4,.12);L=Lag();t=1.
    L.linje(t,[('HVOR',.1),('VI',.2),('IKKE',.4),('VIDSTE',1.5)],300,96);L.linje(t,[('SIDEN',.5)],420,96);L.ord(t,'BARNDOM',.7,540,720,passe('BARNDOM','anton',940,300),f=ACC)
    L.linje(t,[('SMÅ ORD I BARLOW',.1)],900,90,n='barlow9');L.linje(t,[('SMÅ ORD I SOFIA ÆØÅ',.1)],1010,110,n='sofia');L.linje(t,[('LEAGUE GOTHIC ÆØÅ',.1)],1120,130,n='league');L.linje(t,[('BIG SHOULDERS ÆØÅ',.1)],1240,110,n='shoulders')
    g=np.full((H,W,3),.30,np.float32);L.ovenpaa(g);g=cv2.resize(g,None,fx=.5,fy=.5);im=cv2.resize(im,None,fx=.8,fy=.8);h=max(g.shape[0],im.shape[0]);cv2.imwrite(PL+'tekst.png',(np.hstack([np.pad(x,((0,h-x.shape[0]),(0,0),(0,0))) for x in(g,im)])[:,:,::-1].clip(0,1)*255).astype(np.uint8))
