"""Tingene til Ledningen: iPod, oerepropper (L og R), jackstik, paere, ringe i hvidguld, jeansknap og nitte. Fotograferet i seks lys i kuffert/st/studio.py.
Koer:  ROD=arbejdsmappe python3 ting_l.py ipod prop_l prop_r ...      -> ROD/ud/<navn>.npz"""
import sys,os,math,numpy as np
HER=os.path.dirname(os.path.realpath(__file__)); ST=os.path.join(HER,'..','..','kuffert','st'); sys.path.insert(0,ST)
import studio as st
from studio import *
import skia
st.HER=os.environ['ROD']                                    # her ligger hdri.npy
TTF=os.path.join(HER,'..','..','..','ting','ttf')
D=math.radians
def tekstur(w,h,ppc,fn,bund=0):
    S=skia.Surface(int(w*ppc),int(h*ppc)); c=S.getCanvas(); c.clear(bund); c.scale(ppc,ppc); fn(c); return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType).astype(np.float32)/255
def pn(f,b=0): p=skia.Paint(AntiAlias=True,Color=f); (p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(b),p.setStrokeCap(skia.Paint.kRound_Cap)) if b else None; return p
def skr(n,s): f=skia.Font(skia.Typeface.MakeFromFile(f'{TTF}/{n}.ttf'),s); f.setSubpixel(True); f.setLinearMetrics(True); f.setHinting(skia.FontHinting.kNone); return f          # lineære mål: ellers sidder bogstaverne skævt, når skriften er under 1 enhed
def flyt(o,x=0,y=0,z=0,rot=(0,0,0)): o.location=(x,y,z); o.rotation_euler=[D(a) for a in rot]; return o
def rund_plade(w,h,r,z0,z1,m,b=.12):
    """afrundet plade med bloed kant (form set oppefra, w x h, hjoerne r)"""
    import bmesh; bm=bmesh.new(); V=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)): V+=[bm.verts.new((cx+r*math.cos(D(a0+90*i/14)),cy+r*math.sin(D(a0+90*i/14)),z0)) for i in range(15)]
    f=bm.faces.new(V); q=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',(v.co.x,v.co.y,z1)) for v in q['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); o=ob(me,m); k=o.modifiers.new('b','BEVEL'); k.width=b; k.segments=6; k.limit_method='ANGLE'; k.angle_limit=D(50); o.modifiers.new('n','WEIGHTED_NORMAL'); return o
SKAERM=(0.,2.62,5.0,3.72)                                                       # midte x, y og stoerrelse i cm: den levende skaerm tegnes bagefter
@ting
def ipod():
    hv=mat((.86,.86,.85),.16,coat=.6); kr=mat((.8,.8,.82),.12,1.)
    rund_plade(6.18,10.35,.78,0,.62,kr,.25); rund_plade(6.14,10.31,.76,.55,1.02,hv,.16)
    g=mat((.004,.004,.005),.5); rund_plade(SKAERM[2]+.22,SKAERM[3]+.22,.10,.99,1.05,g,.012).location=(SKAERM[0],SKAERM[1],0)
    y=-2.05; hj=mat((.70,.705,.715),.42); dreje([(.78,1.012),(.80,1.03),(1.0,1.034),(1.9,1.034),(2.02,1.03),(2.05,1.012)],hj).location=(0,y,0); dreje([(0,1.018),(.60,1.022),(.72,1.03),(.745,1.012)],hv).location=(0,y,0)
    def tr(c):
        hvid=0xFFFFFFFF; f=skr('inter-900',.42); c.translate(2.1,2.1); b=f.measureText('MENU'); c.drawString('MENU',-b/2,-1.33,f,pn(hvid))
        def tri(x,y,r,s=1): p=skia.Path(); p.moveTo(x-s*r*.5,y-r*.55); p.lineTo(x-s*r*.5,y+r*.55); p.lineTo(x+s*r*.5,y); p.close(); c.drawPath(p,pn(hvid))
        for s in (-1,1): tri(s*1.32,0,.30,s); tri(s*1.58,0,.30,s); c.drawRect(skia.Rect.MakeLTRB(*sorted((s*1.72,s*1.78)),0,0).makeOutset(0,.16) if 0 else skia.Rect.MakeXYWH(min(s*1.73,s*1.79),-.16,.06,.32),pn(hvid))
        tri(-.12,1.47,.30); c.drawRect(skia.Rect.MakeXYWH(.09,1.32,.07,.30),pn(hvid)); c.drawRect(skia.Rect.MakeXYWH(.22,1.32,.07,.30),pn(hvid))
    plade(4.2,4.2,bmat(tekstur(4.2,4.2,160,tr),.45),z=1.037,x=0,y=y)
    foto('ipod',7.0,11.2,120)
def _prop(b):
    """klassisk hvid oereprop: hovedet vender op mod os, skaftet ligger nedad"""
    hv=mat((.87,.87,.86),.22,coat=.4); gr=mat((.10,.10,.105),.5,.6)
    dreje([(0,0),(.55,.05),(.80,.35),(.86,.62),(.84,.80),(.76,.92),(.68,.955),(.655,.93),(.65,.90)],hv)
    def net(c):
        c.drawColor(0xFF3A3A3E)
        for i in range(-14,15):
            for j in range(-14,15): c.drawCircle(.7+i*.082+(j%2)*.041,.7+j*.071,.024,pn(0xFF050506))
    a=tekstur(1.4,1.4,260,net); P=[(0,1.02),(.3,1.0),(.5,.955),(.655,.90)]; me=dreje(P,None,96); u=me.data.uv_layers.new(); [setattr(u.data[l.index],'uv',(.5+me.data.vertices[l.vertex_index].co.x/1.4,.5+me.data.vertices[l.vertex_index].co.y/1.4)) for l in me.data.loops]; me.data.materials.append(bmat(a,.38,.7))
    roer([(0,-.55,.52),(0,-.95,.44),(0,-1.5,.38),(0,-2.2,.34),(0,-3.1,.32)],.27,hv,radier=[1.25,1.08,1.,.98,.94]); o=dreje([(0,0),(.30,0),(.315,.04),(.315,.30),(.29,.36),(.17,.62),(.13,.95),(.12,.95)],mat((.80,.80,.79),.4)); flyt(o,0,-3.05,.32,(90,0,0))
    f=skr('inter-900',.40); w=f.measureText(b); plade(.6,.6,bmat(tekstur(.6,.6,300,lambda c:c.drawString(b,.3-w/2,.44,f,pn(0xFF55565A))),.5),z=.655,y=-1.72)
    foto('prop_'+b.lower(),2.2,5.4,200,cy=-1.55)
@ting
def prop_l(): _prop('L')
@ting
def prop_r(): _prop('R')
@ting
def jack():
    hv=mat((.87,.87,.86),.25,coat=.4); ch=mat((.86,.85,.82),.14,1.); so=mat((.02,.02,.02),.4)
    o=dreje([(0,-.0),(.13,0),(.17,.35),(.36,.75),(.39,.95),(.39,2.05),(.36,2.12),(.0,2.12)],hv); flyt(o,0,-2.1,.4,(-90,0,0)); o=dreje([(.0,0),(.24,0),(.24,.12),(.175,.14),(.175,.55)],ch); flyt(o,0,.0,.4,(-90,0,0))
    for a,b,m,r in ((.55,.60,so,.176),(.60,.86,ch,.175),(.86,.91,so,.176),(.91,1.14,ch,.175)): flyt(dreje([(r,a),(r,b)],m),0,0,.4,(-90,0,0))
    flyt(dreje([(.175,1.14),(.176,1.18),(.12,1.25),(.13,1.33),(.17,1.40),(.10,1.55),(0,1.58)],ch),0,0,.4,(-90,0,0)); foto('jack',1.4,4.6,170,cy=-.25)
@ting
def paere():
    """glaspaere paa hoejkant (fatningen nedad paa billedet). Traaden kommer fra ledningen"""
    P=[(1.32,0),(1.36,.35),(1.42,.8),(1.62,1.5),(2.05,2.4),(2.55,3.3),(2.9,4.2),(3.02,5.05),(2.92,5.95),(2.55,6.75),(1.95,7.4),(1.2,7.82),(.5,7.98),(0,8.0)]
    from scipy.interpolate import PchipInterpolator as Q
    s=np.linspace(0,1,len(P)); z=np.linspace(0,1,70); r_=Q(s,[p[0] for p in P])(z); h_=Q(s,[p[1] for p in P])(z); P=list(zip(r_,h_)); IN=[(max(0,r-.06),h) for r,h in P[::-1]]
    o=dreje(P+IN,glas((.99,.99,1.),0.,1.48),160,lukket=True); flyt(o,0,-2.6,3.02,(-90,0,0))
    me=mat((.72,.70,.64),.24,1.,bump=(30,.05,.01)); K=[(0,-2.62),(.35,-2.6),(.5,-2.45),(.95,-2.2),(1.22,-2.1)]
    for i in range(int(2.0/.05)): z_=-2.1+i*.05; K.append((1.27+.075*math.cos(2*math.pi*z_/.36),z_))
    K+=[(1.36,-.05),(1.38,.12),(1.30,.2)]; flyt(dreje(K,me),0,-2.6,3.02,(-90,0,0)); flyt(dreje([(0,-2.66),(.38,-2.63),(.42,-2.5)],mat((.35,.30,.22),.4,1.)),0,-2.6,3.02,(-90,0,0))
    g=glas((.95,1.,.98),.0,1.5); flyt(dreje([(0,0),(.5,0),(.42,.6),(.28,1.6),(.32,2.05),(.0,2.1)],g),0,-2.55,3.02,(-90,0,0))
    foto('paere',6.8,11.6,110,cy=.0)
def _ring(navn,sten):
    from mathutils import Matrix
    hg=mat((.82,.82,.84),.07,1.); R=1.0; e=bpy.data.objects.new('e',None); st.sc.collection.objects.link(e); L=[]
    n=128; prof=[(R+.02,-.17),(R+.10,-.19),(R+.17,-.13),(R+.185,0),(R+.17,.13),(R+.10,.19),(R+.02,.17),(R-.0,0)]; L.append(dreje(prof,hg,n,lukket=True))
    di=glas((1,1,1),0.,2.2); 
    def brillant(r,x,y,z,ax):
        V=[(0,0,-.62*r)]; k=16; ring=lambda rr,zz,o=0:[(rr*math.cos(2*math.pi*(i+o)/k),rr*math.sin(2*math.pi*(i+o)/k),zz) for i in range(k)]; V+=ring(.98*r,-.03*r)+ring(r,0)+ring(r,.03*r)+ring(.80*r,.20*r,.5)+ring(.56*r,.33*r); F=[(0,1+(i+1)%k,1+i) for i in range(k)]
        for q in range(4): a=1+q*k; F+=[(a+i,a+(i+1)%k,a+k+(i+1)%k,a+k+i) for i in range(k)]
        F.append(tuple(1+4*k+i for i in range(k))); me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); me.update(); o=ob(me,di,False); o.matrix_world=Matrix.Translation((x,y,z))@ax; return o
    if sten:                                                                                                   # én stor sten med fire kloer
        ax=Matrix.Rotation(D(90),4,'Y'); L.append(brillant(.52,R+.62,0,0,ax)); 
        for a in (45,135,225,315): y,z=.40*math.cos(D(a)),.40*math.sin(D(a)); L.append(roer([(R+.12,y*.3,z*.3),(R+.35,y*.8,z*.8),(R+.62,y*1.12,z*1.12),(R+.78,y*.92,z*.92)],.055,hg))
    else:
        for i in range(30): a=2*math.pi*i/30; ax=Matrix.Rotation(a,4,'Z')@Matrix.Rotation(D(90),4,'Y'); L.append(brillant(.10,(R+.19)*math.cos(a),(R+.19)*math.sin(a),0,ax))
    for o in L: o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4)
    e.rotation_euler=(D(-64),0,0)
    if sten:                                                                                                   # stenen oeverst
        e.rotation_euler=(Matrix.Rotation(D(-60),4,'X')@Matrix.Rotation(D(-84),4,'Z')).to_euler()
    bpy.context.view_layer.update(); e.location.z=2.0; foto(navn,3.4,3.4,230,bord=True)
@ting
def ring_a(): _ring('ring_a',True)
@ting
def ring_b(): _ring('ring_b',False)
def _praeg(navn,r,kant,txt,midt,f,ru=.34):
    n=620; ppc=n/(2*r)
    def t(c):
        c.translate(r,r); ff=skr('inter-900',r*.21); s=txt; W_=sum(ff.measureText(q) for q in s)+.03*r*len(s); a=-W_/2/(r*.66)
        for q in s: b=ff.measureText(q); a+=(b/2)/(r*.66); c.save(); c.rotate(math.degrees(a)); c.drawString(q,-b/2,-r*.62,ff,pn(0xFFFFFFFF)); c.restore(); a+=(b/2+.03*r)/(r*.66)
        fm=skr('alfa-slab-one',r*.52); b=fm.measureText(midt); c.drawString(midt,-b/2,r*.19,fm,pn(0xFFFFFFFF)); c.drawCircle(0,0,r*.50,pn(0xFFFFFFFF,r*.022))
    T=tekstur(2*r,2*r,ppc,t)[...,3]; n=T.shape[0]; y,x=(np.mgrid[0:n,0:n]+.5)/ppc-r; q=np.hypot(x,y); import cv2 as cv
    Z=kant*np.sqrt(np.clip(1-(q/r)**6,0,1))+.045*r*cv.GaussianBlur(T,(0,0),1.4)-.10*r*np.exp(-((q-r*.86)/(r*.045))**2); m=mat(f,ru,1.,bump=(16,.12,.02)); hoejde(Z.astype(np.float32),2*r,m,maske=(q<r*.995).astype(np.float32)); foto(navn,2*r+.3,2*r+.3,170)
@ting
def knap(): _praeg('knap',.92,.34,'MUSIC ALL OVER HER BODY · ','FA',(.62,.33,.17))
@ting
def nitte(): _praeg('nitte',.50,.20,'','',(.66,.35,.18))
if __name__=='__main__':
    for n in sys.argv[1:]: st.nulstil(); BYG[n]()
