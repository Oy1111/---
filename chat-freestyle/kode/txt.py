"""teksten: ordene fejes frem af en LED-stang praecist paa ordet og loeber ned i vandet bagefter"""
from lys import *
TF={k:skia.Typeface.MakeFromFile(os.path.join(HER,'ttf',f+'.ttf')) for k,f in dict(stor='lilita-one',lille='dosis',smal='saira-extra-condensed-900',maskin='share-tech-mono-400',sans='archivo-900',let='inter-600',haand='caveat-700',skilt='barlow-condensed-800',os='oswald-700').items()}
@functools.lru_cache(4000)
def fo(f,s): q=skia.Font(TF[f],s);q.setEdging(skia.Font.Edging.kAntiAlias);q.setSubpixel(True);return q
@functools.lru_cache(64)
def cap(f): return -fo(f,1000.).getBounds([fo(f,1000.).unicharToGlyph(ord('H'))])[0].top()/1000
@functools.lru_cache(4000)
def bred(s,f,st): return fo(f,st).measureText(s)
def skriv(c,s,x,y,f,st,p,mel=0.,mid=True):
    """tekst med grundlinje y; mid: centreret om x"""
    F=fo(f,st);w=bred(s,f,st)+mel*st*(len(s)-1);X=x-w/2 if mid else x
    if mel==0: c.drawString(s,X,y,F,p);return w
    for q in s: c.drawString(q,X,y,F,p);X+=bred(q,f,st)+mel*st
    return w
TY,TH=112,816;_TS=Flade(W,TH);_a=np.ones((7,96,4),np.float32);_a[...,:3]*=np.array([.66,.98,1.12,1.12,.98,.66,.42])[:,None,None]*(1+.035*np.sin(np.arange(96)/96*2*np.pi*3)+.03*np.sin(np.arange(96)/96*2*np.pi*7+1))[None,:,None];MOEN=billed(_a)
def _maling(col,b,a=1.):
    q=skia.Paint(AntiAlias=True);q.setShader(MOEN.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear)));q.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(col[0]*b/Q8,col[1]*b/Q8,col[2]*b/Q8,1.),None,skia.BlendMode.kModulate) if 0 else skia.ColorFilters.Matrix([col[0]*b/Q8,0,0,0,0, 0,col[1]*b/Q8,0,0,0, 0,0,col[2]*b/Q8,0,0, 0,0,0,1,0]));q.setAlphaf(a);return q
@nb.njit(cache=True,fastmath=True)
def _loeb(a,o,e,sd,f):
    """vaskes vaek: hver soejle loeber nedad som lys i vand"""
    h,w,_=a.shape
    for i in range(w):
        q=.5+.28*math.sin(i*.021+sd)+.22*math.sin(i*.063+sd*2.1)+.12*math.sin(i*.171+sd*3.3);s=int(e*e*(60+190*q));L=1+e*(26+150*q);k=math.exp(-1/L);vi=max(0.,1-e*(1.0+.55*(1-q)));g0=g1=g2=g3=0.
        dx=int(e*9*math.sin(i*.031+sd))
        x=min(max(i+dx,0),w-1)
        for j in range(h):
            y=j-s
            if y>=0: r0=a[y,x,0];r1=a[y,x,1];r2=a[y,x,2];r3=a[y,x,3]
            else: r0=r1=r2=r3=0.
            g0=g0*k+r0*(1-k);g1=g1*k+r1*(1-k);g2=g2*k+r2*(1-k);g3=g3*k+r3*(1-k)
            m=e*1.5;o[j,i,0]+=(r0*(1-e)+g0*m)*vi;o[j,i,1]+=(r1*(1-e)+g1*m)*vi;o[j,i,2]+=(r2*(1-e)+g2*m)*vi;o[j,i,3]+=(r3*(1-e)+g3*m)*vi
CREME=(.95,.76,.50);GULT=(1.,.34,.012)
def raekke(c,t,t0,ords,y,h,mb=960,x=W/2,fra=None,f=None,col=None):
    f=f or('stor' if h>=125 else 'lille');st=h/cap(f);ws=[o[0].upper() for o in ords];sp=st*(.21 if f=='stor' else .24);B=[bred(w,f,st) for w in ws];GL=[0. if len(o)>3 and o[3] else sp for o in ords[1:]]+[0.];tot=sum(B)+sum(GL);k=min(1.,mb/tot);st*=k;h*=k;X=x-tot*k/2
    for w,o,b,gl in zip(ws,ords,B,GL):
        b*=k;s=o[1]-.045;d=.075+.045*min(1.,b/420);p=(t-s)/d;cl=o[2] if len(o)>2 and o[2] else (col or(GULT if f=='stor' else CREME));yb=y+h/2
        if t>=(t0 if fra is None else fra)-.001 and p<1: q=_maling(CREME,.13,1.);c.save();c.clipRect(skia.Rect.MakeLTRB(X+max(p,0)*b,y-h*1.2,X+b+40,y+h*1.2));q.setAlphaf(.16);c.drawString(w,X,yb,fo(f,st),q);c.restore()
        if p>0:
            q=min(p,1.);l=.92+1.7*math.exp(-max(0.,t-s-d)/.10)*(1 if p>=1 else 1)
            c.save()
            if p<1: c.clipRect(skia.Rect.MakeLTRB(X-20,y-h*1.3,X+q*(b+8)-2,y+h*1.3))
            c.drawString(w,X,yb,fo(f,st),_maling(cl,l));c.restore()
            if p<1.6:
                a=1. if p<1 else 1-(p-1)/.6;bx=X+q*(b+8);ha=h*.66;c.drawLine(bx,y-ha,bx,y+ha,pn(HVID,3.2*a,max(3.,h*.030),plus=False,al=a))
                for j in range(9): c.drawCircle(bx,y-ha+2*ha*j/8,max(3.4,h*.034),pn((1,1,.95),7*a,plus=True))
        X+=b+gl*k
UDT=.24
def tekstlag(TX,t):
    """alle aktive blokke -> (h,W,4) lineaert lys, eller None"""
    o=None
    for n,(a,b,R,*kw) in enumerate(TX):
        kw=kw[0] if kw else {};ud_=kw.get('ud',UDT)
        if not a-.001<=t<b+ud_: continue
        _TS.ryd();c=_TS.c;c.translate(0,-TY)
        for r in R: raekke(c,t,a,*r[:3],**(r[3] if len(r)>3 else {}))
        q=_TS.arr();q[...,:3]*=Q8
        if t>=b: z=np.zeros_like(q);_loeb(q,z,(t-b)/ud_,n*1.7,0.);q=z
        o=q if o is None else np.maximum(o,q) if 0 else o*(1-np.clip(q[...,3:],0,1))+q
    return None if o is None else (o,TY)
