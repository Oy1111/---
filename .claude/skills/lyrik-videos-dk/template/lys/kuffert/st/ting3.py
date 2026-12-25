from ting2 import *
from scipy import ndimage as nd
@ting
def noegle():
    """Mercedes-noeglen: sort blank krop, krom og stjernen"""
    s=110; W_,H_=4.3,8.6; w,h=int(W_*s),int(H_*s)
    def krop(c,p): c.drawPath(form(),p)
    def form():
        p=skia.Path(); p.moveTo(236,20); p.cubicTo(380,20,432,70,436,170); p.cubicTo(446,420,436,640,418,790); p.cubicTo(406,890,340,926,236,926); p.cubicTo(132,926,66,890,54,790); p.cubicTo(36,640,26,420,36,170); p.cubicTo(40,70,92,20,236,20); return p
    A=tx(w,h,lambda c:krop(c,P((1,1,1))))[...,3]; d=nd.distance_transform_edt(A>.5)/s
    def farve(c):
        krop(c,P((.012,.012,.014))); c.save(); c.clipPath(form(),True); c.drawRect(skia.Rect.MakeXYWH(0,0,w,250),P((.80,.81,.83))); c.drawPath(form(),P((.80,.81,.83),1,34)); c.restore()
        for i,y in enumerate((372,540,708)): c.drawRoundRect(skia.Rect.MakeXYWH(116,y-66,240,132),50,50,P((.03,.03,.034)))
        for y,k in ((372,1),(708,0)):
            c.drawRoundRect(skia.Rect.MakeXYWH(206,y-8,60,46),8,8,P((.95,.95,.95))); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(214,y-46,44,60),180 if k else 200,180); c.drawPath(q,P((.95,.95,.95),1,9))
        q=skia.Path(); q.moveTo(190,556); q.lineTo(282,556); q.lineTo(276,532); q.lineTo(248,528); q.lineTo(230,508); q.lineTo(204,528); q.lineTo(192,534); q.close(); c.drawPath(q,P((.95,.95,.95),1,7))
    def krom(c):
        c.save(); c.clipPath(form(),True); c.drawRect(skia.Rect.MakeXYWH(0,0,w,250),P((1,1,1))); c.drawPath(form(),P((1,1,1),1,34)); c.restore(); LG(c,'mercedes-stjerne',236,136,196,farve='#ffffff')
    stj=tx(w,h,lambda c:LG(c,'mercedes-stjerne',236,136,196,farve='#ffffff'))[...,3]; sk=tx(w,h,lambda c:c.drawCircle(236,136,104,P((1,1,1))))[...,3]; kn=tx(w,h,lambda c:[c.drawRoundRect(skia.Rect.MakeXYWH(116,y-66,240,132),50,50,P((1,1,1))) for y in (372,540,708)])[...,3]
    f=tx(w,h,farve); f[...,:3]=f[...,:3]*(1-sk[...,None])+np.array([.012,.012,.014],np.float32)*sk[...,None]; f[...,:3]=f[...,:3]*(1-stj[...,None])+.86*stj[...,None]; km=np.clip(tx(w,h,krom)[...,3]*(1-sk)+stj,0,1)
    Z=1.15*np.sqrt(np.clip(1-(1-np.clip(d/1.0,0,1))**2,0,1)); Z=G(Z,3)-.10*G(sk,2.5)+.14*np.clip(G(stj,2.2)*1.4,0,1)-.05*G(kn,4)+.02*G(kn,1.2); hoejde(Z+.05,W_,bmat(f,.16,rumap=np.where(km>.5,.17,np.where(kn>.5,.74,.50)).astype(np.float32),metalmap=km,coat=0.,alfa=False),A,1); st=mat((.80,.80,.82),.15,1.)
    r=dreje([(1.25+.13*math.cos(a),.13*math.sin(a)) for a in np.linspace(0,2*math.pi,14)],st,72); r.location=(0,5.0,.45); r.rotation_euler=(.22,0,0); foto('noegle',4.8,13.2,70)
@ting
def hus():
    g=mat((.008,.30,.055),.24,coat=.5,sss=.05); V=[(-5,-6,0),(5,-6,0),(5,6,0),(-5,6,0),(-5,-6,4.6),(5,-6,4.6),(5,6,4.6),(-5,6,4.6),(-5.7,-6.7,4.3),(5.7,-6.7,4.3),(5.7,6.7,4.3),(-5.7,6.7,4.3),(0,-6.7,8.8),(0,6.7,8.8)]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(8,9,12),(10,11,13),(9,10,13,12),(11,8,12,13),(8,11,10,9)]; me=bpy.data.meshes.new('h'); me.from_pydata(V,[],F); me.update(); o=ob(me,g,False); b=o.modifiers.new('b','BEVEL'); b.width=.35; b.segments=5; b.limit_method='ANGLE'; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); k=kasse(1.9,1.9,3.2,g,.3); k.location=(2.7,3.0,7.6)
    hv=mat((.86,.84,.76),.35,coat=.3); L=[o,k]
    for w,h,x,y,z in ((2.0,3.2,0,-6.05,1.6),(1.8,1.7,-3.1,-6.05,2.5),(1.8,1.7,3.1,-6.05,2.5),(1.7,1.6,0,-6.75,6.0)): q=kasse(w,.30,h,hv,.06); q.location=(x,y,z); L.append(q)
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); [setattr(q,'parent',e) for q in L]; e.rotation_euler=(D(-36),D(-13),0); e.location=(.6,-3.0,5.2); foto('hus',17,18.5,42)
@ting
def klokke():
    me=mat((.86,.62,.22),.13,1.); dreje([(0,0),(5.0,0),(5.15,.15),(5.15,.75),(4.9,1.05),(0,1.05)],mat((.012,.012,.012),.3,coat=.5)); dreje([(4.75,1.15),(4.8,1.25)]+[(4.62*math.cos(a)**.8,1.3+3.3*math.sin(a)**.9) for a in np.linspace(0,math.pi/2,40)],me); dreje([(0,4.6),(.5,4.6),(.5,5.3),(1.0,5.35),(1.12,5.6),(1.0,5.95),(.5,6.15),(0,6.2)],me,64); foto('klokke',10.8,10.8,60)
@ting
def snemand():
    sn=mat((.90,.93,.97),.85,sss=.35,bump=(4,.55,.12)); ko=mat((.012,.012,.012),.7,bump=(5,.5,.1)); L=[(0,-2.5,2.35),(0,.9,1.8),(0,3.55,1.32)]
    for x,y,r in L: kugle(r,sn,x=x,y=y,z=r*.72,s=(1,1,.86))
    for x,y in ((-.45,3.95),(.45,3.95)): kugle(.17,ko,x=x,y=y,z=1.98)
    for a in np.linspace(-1,1,6): kugle(.10,ko,x=.62*a,y=3.05-.24*(1-a*a),z=2.02)
    for y in (1.6,.9,.2): kugle(.17,ko,x=0,y=y,z=2.82-.05*abs(y-.9))
    o=dreje([(0,0),(.24,0),(.03,1.5),(0,1.52)],mat((.95,.28,.015),.55),32); o.location=(0,3.62,1.95); o.rotation_euler=(D(20),D(62),0)
    r=mat((.62,.012,.02),.85,bump=(14,.6,.1)); s=dreje([(1.12+.30*math.cos(a),.36*math.sin(a)) for a in np.linspace(0,2*math.pi,18)],r,72); s.location=(0,2.42,1.25); s.rotation_euler=(D(90),0,0); q=kasse(.62,2.1,.28,r,.12); q.location=(.95,1.5,2.35); q.rotation_euler=(.25,.12,-.25)
    h=mat((.016,.016,.018),.6); o=lig(dreje([(0,0),(1.75,0),(1.75,.16),(1.12,.2),(1.06,1.9),(1.12,2.0),(0,2.0)],h),1.1,y=4.45); 
    for sx in (-1,1): roer([(sx*1.5,1.2,1.4),(sx*2.4,1.7,1.7),(sx*3.4,2.4,1.5)],.10,mat((.16,.08,.03),.9)); roer([(sx*2.8,2.0,1.65),(sx*3.0,2.6,1.6)],.07,mat((.16,.08,.03),.9))
    foto('snemand',7.6,12.4,58)
@ting
def myg():
    """en myg set oppefra, hovedet opad. 10 cm lang i studiet"""
    br=mat((.075,.045,.028),.42,bump=(14,.5,.05)); lys=mat((.62,.52,.36),.5); sor=mat((.02,.014,.010),.45)
    kugle(1.02,br,y=.7,z=2.2,s=(.80,1.12,.92)); kugle(.52,sor,y=2.2,z=2.0); [kugle(.30,mat((.05,.10,.04),.12,coat=.8),x=sx*.33,y=2.38,z=2.12) for sx in (-1,1)]
    for i in range(8): y=-.5-.62*i; r=.62*(1-(i/8.4)**2.4)+.12; kugle(r,br,y=y,z=2.0-.10*i,s=(1,.62,.9)); kugle(r*.985,lys,y=y+.27,z=2.0-.10*i,s=(1.0,.20,.9))
    roer([(0,2.6,1.9),(0,3.4,1.3),(0,4.9,.15)],.075,sor); 
    for sx in (-1,1): roer([(sx*.15,2.6,2.0),(sx*.5,3.3,2.0),(sx*.62,4.2,1.7)],.035,sor); [roer([(sx*(.3+.06*k),2.9+.32*k,2.0),(sx*(.75+.1*k),3.3+.32*k,2.1)],.014,sor) for k in range(4)]
    B=[((.7,1.3),(3.0,3.2),(4.6,4.9)),((.8,.7),(3.9,1.3),(5.6,2.9)),((.7,.1),(3.2,-1.9),(5.2,-5.2))]
    for sx in (-1,1):
        for a,b,c in B: roer([(sx*a[0],a[1],1.8),(sx*b[0]*.55,(a[1]+b[1])/2,2.9),(sx*b[0],b[1],3.3),(sx*(b[0]+c[0])/2,(b[1]+c[1])/2,1.6),(sx*c[0],c[1],.08),(sx*(c[0]+.5),c[1]*1.05,.05)],.10,sor,radier=[1.5,1.25,1,.8,.6,.4])
    s=90; w,h=int(2.1*s),int(6.4*s)
    def vinge(c):
        p=skia.Path(); p.moveTo(95,10); p.cubicTo(170,120,186,330,150,480); p.cubicTo(130,560,80,574,56,520); p.cubicTo(10,400,20,170,95,10); c.drawPath(p,P((.86,.84,.76),.34)); c.clipPath(p,True)
        for q in ((90,150,120),(96,120,86),(100,90,60),(100,60,40)): v=skia.Path(); v.moveTo(95,10); v.cubicTo(q[0],150,q[1],300,q[2],560); c.drawPath(v,P((.10,.06,.03),.85,4))
        for y in (200,330,430): c.drawLine(30,y,170,y+26,P((.10,.06,.03),.6,3))
        c.drawPath(p,P((.10,.06,.03),.9,8))
    t=tx(w,h,vinge)
    for sx in (-1,1): o=plade(2.1,6.4,bmat(t if sx>0 else t[:,::-1],.18,coat=.6)); o.rotation_euler=(D(6),D(-8*sx),D(sx*(180-26))); o.location=(sx*1.85,-1.55,3.0)
    foto('myg',12.4,12.4,62)
@ting
def stetoskop():
    g=mat((.02,.022,.026),.32,coat=.4); st=mat((.82,.83,.85),.12,1.); roer([(0,-1,.5),(0,-4,.5),(1.5,-8,.5),(6,-10,.5),(9,-7,.5),(8.5,-3.4,.6)],.42,g)
    for s in (-1,1): roer([(0,-1,.5),(s*.6,1.2,.5),(s*3.4,4,.5),(s*4.4,7.2,.5)],.40,g); roer([(s*4.4,7.0,.5),(s*4.6,9.5,.5),(s*3.7,12.2,.5),(s*1.9,13.2,.5)],.22,st); kugle(.46,g,x=s*1.6,y=13.3,z=.5)
    for z0,r,h,m in ((0,2.3,.6,st),(.6,1.0,.7,st),(1.2,1.9,.35,st)): o=dreje([(0,0),(r,0),(r+.08,.08),(r+.08,h-.08),(r,h),(0,h)],m); o.location=(8.5,-2.4,z0)
    o=dreje([(0,0),(1.62,0),(1.62,.05),(0,.05)],mat((.10,.10,.11),.35)); o.location=(8.5,-2.4,1.56); foto('stetoskop',22,26,34)
@ting
def pen():
    b=mat((.006,.03,.18),.18,coat=.7); s=mat((.82,.83,.85),.15,1.); L=[((0,0),(.05,.02),(.09,.5),(.22,1.6)),]; o=lig(dreje([(0,0),(.05,.02),(.10,.5),(.24,1.6),(.30,1.9)],s,48),.5,y=-7); lig(dreje([(.30,1.88),(.42,2.3),(.46,4),(.46,8.2)],b,48),.5,y=-7); lig(dreje([(.46,8.2),(.49,8.25),(.49,8.7),(.46,8.75)],s,48),.5,y=-7); lig(dreje([(.46,8.75),(.45,13),(.36,13.6),(0,13.7)],b,48),.5,y=-7); lig(dreje([(0,13.6),(.2,13.6),(.2,14.3),(0,14.4)],s,32),.5,y=-7); q=kasse(.28,4.4,.12,s,.05); q.location=(0,4.0,1.05); foto('pen',1.6,15.2,60)
@ting
def stempel():
    t=mat((.42,.13,.035),.35,coat=.5,bump=(2.2,.2,.1)); k=kasse(9.2,3.6,1.6,t,.35); k.location=(0,0,.9); g=kasse(9.0,3.4,.4,mat((.55,.01,.012),.7),.05); g.location=(0,0,.15); dreje([(0,1.6),(.95,1.6),(.8,2.2),(.62,3.4),(.75,4.6),(1.35,5.6),(1.62,6.6),(1.45,7.5),(.8,8.0),(0,8.1)],t,96); foto('stempel',10,4.6,60)
@ting
def rat():
    t=mat((.30,.10,.03),.35,coat=.45,bump=(1.4,.25,.1)); me=mat((.80,.55,.20),.2,1.); R=12.5
    for r,q in ((R,1.15),(8.2,.75)): o=dreje([(r+q*math.cos(a),q*.8*math.sin(a)) for a in np.linspace(0,2*math.pi,20)],t,200); o.location=(0,0,1.4)
    o=dreje([(R-.55,2.25),(R+.55,2.25),(R+.55,2.4),(R-.55,2.4)],me,200)
    for i in range(8):
        a=2*math.pi*i/8; o=dreje([(0,0),(.55,0),(.55,3),(.75,3.6),(.52,4.4),(.52,9.5),(.85,10.4),(.85,13.8),(.5,14.2),(.62,14.6),(.82,16.2),(.62,18),(.3,18.5),(0,18.6)],t,32); o.rotation_euler=(0,math.pi/2,a); o.location=(0,0,1.5)
        k=kugle(.42,me,x=R*math.cos(a),y=R*math.sin(a),z=2.35,s=(1,1,.5))
    dreje([(0,.4),(3.2,.4),(3.3,.7),(3.3,2.6),(3.0,2.95),(1.6,3.1),(1.5,3.6),(1.2,3.9),(0,4.0)],me,128); foto('rat',38.4,38.4,22)
@ting
def kapsel():
    n=21; V=[];F=[]; pr=[(0,.62),(1.25,.62),(1.38,.56),(1.46,.40),(1.62,.0)]; N_=252
    for j,(r,z) in enumerate(pr): V+=[((r+(.055*math.cos(n*2*math.pi*i/N_) if j>=3 else 0))*math.cos(2*math.pi*i/N_),(r+(.055*math.cos(n*2*math.pi*i/N_) if j>=3 else 0))*math.sin(2*math.pi*i/N_),z) for i in range(N_)]
    for j in range(len(pr)-1): F+=[(j*N_+i,(j+1)*N_+i,(j+1)*N_+(i+1)%N_,j*N_+(i+1)%N_) for i in range(N_)]
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); me.validate(); ob(me,mat((.0,.115,.06),.3,.5,coat=.4)); s=tx(260,260,lambda c:(c.drawCircle(130,130,112,P((.95,.93,.85),1,5)),LG(c,'tuborg',130,130,196))); plade(2.6,2.6,bmat(s,.3),z=.632); foto('kapsel',3.5,3.5,64)
def _sko(navn,sp):
    """Nike-sko set lige oppefra, taaen opad. sp=-1 venstre, 1 hoejre"""
    s=46; W_,H_=12.4,30.4; w,h=int(W_*s),int(H_*s); X,Y=np.meshgrid(((np.arange(w)+.5)/s-W_/2)*sp,H_/2-(np.arange(h)+.5)/s); v=Y+15.
    vk=[0,.35,1.2,3,6,9.5,12.5,16,20,23.5,26.2,28.2,29.4,30.0]; inn=np.interp(v,vk,[1.0,2.3,3.1,3.65,3.75,3.35,3.1,3.6,4.55,4.75,4.2,3.0,1.7,.0]); yd=np.interp(v,vk,[1.0,2.3,3.1,3.7,3.95,4.1,4.3,4.75,5.05,4.7,3.75,2.4,1.2,.0]); ce=np.interp(v,vk,[0,0,0,0,0,.05,.1,.1,.0,-.15,-.35,-.5,-.6,-.65]); inn,yd,ce=[G(q,(10,0)) for q in (inn,yd,ce)]; x=X-ce; hw=np.where(x<0,inn,yd); hw=np.where((v<0)|(v>30),0,hw); q=np.abs(x)/np.maximum(hw,.02); ud=(hw-np.abs(x)); A=np.clip(ud*s/2+.5,0,1)*(hw>.05)
    op=np.sqrt((x/2.45)**2+((v-7.0)/4.9)**2); ind=np.clip((ud-.55)/.25,0,1)                                     # aabningen og overlaederet
    top=np.interp(v,[0,3,7,11,14,18,22,26,29,30],[8.2,8.6,7.9,8.2,8.4,7.0,5.4,4.6,3.6,2.6]); Z=2.5*np.clip(ud/.12,0,1)+ind*(top-2.5)*np.sqrt(np.clip(1-np.clip(q*1.02,0,1)**2.6,0,1)); hul=1-sm(.90,1.02,op); Z=Z*(1-hul)+hul*3.0; krave=np.exp(-((op-1.12)/.12)**2)*(v<13); Z+=.45*krave
    tun=(np.abs(x)<1.75-.03*(v-11))&(v>10.2)&(v<21.5); tm=G(tun.astype(np.float32),4); Z=Z*(1-tm)+tm*(np.interp(v,[10,11,14,18,21.5],[8.6,9.0,8.3,6.9,5.5])-.12*x*x); al=np.full((h,w,3),.86,np.float32); al[ud<.5]=(.90,.90,.88)
    def lap(m,z,c): 
        nonlocal Z; m=G(m.astype(np.float32),1.2); Z+=z*G(m,2.); al[:]=al*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
    sort=(.012,.012,.014); roed=(.60,.010,.018); oeje=(np.abs(np.abs(x)-2.25)<.62)&(v>12.2)&(v<21.8); lap(oeje,.22,sort); lap((v>22.2+.09*x*x)&(v<23.0+.09*x*x)&(ud>.6),.14,(.80,.80,.80)); lap((v<4.2-.12*x*x)&(ud>.6)&(hul<.2),.18,roed); lap(hul>.55,0,(.05,.05,.055)); lap((hul>.8)&(op<.80),0,(.10,.10,.11))
    for i in range(5):
        for j in range(-3,4):
            if abs(j)+i<=5: lap(np.hypot(x+.15-.62*j,v-(24.2+.62*i))<.11,-.10,(.15,.15,.15))
    for i in range(6):                                                                                        # snoerebaand
        v0=12.9+1.55*i; d=np.abs(v-v0-.05*x*x*0-.12*np.sin(x*1.2+i)); m=(np.abs(x)<2.25)&(d<.36); r_=np.sqrt(np.clip(1-(d/.36)**2,0,1)); zz=np.interp(v0,[10,14,18,21.5],[9.0,8.8,7.5,6.0]); Z=np.where(m,np.maximum(Z,zz+.42*r_-.10*x*x*.5),Z); al[m]=(.90,.90,.88)
    # det rigtige swoosh paa begge sider + Nike paa saal og pløs
    def ln_(c):
        for sg in (-1,1):
            c.save(); c.translate(w/2+sp*sg*3.55*s,h/2+(15-13.6)*s); c.rotate(-90 if sp*sg>0 else -90); c.scale(1,(1 if sp*sg>0 else -1)*.62); LG(c,'nike',0,0,430,farve='#b00a14'); c.restore()
        LG(c,'nike',w/2,h/2+(15-6.2)*s,150,farve='#f2f2f2')
    t=tx(w,h,ln_); a=t[...,3:]*(ud>.42)[...,None]; al=al*(1-a)+(t[...,:3]**2.2)*a; Z+=.12*G(a[...,0],1.5)*(op>1.05); Z=G(Z,1.3)
    f=np.dstack([np.clip(al,0,1)**(1/2.2),np.ones((h,w),np.float32)]); hoejde(Z+.03,W_,bmat(f,.42,alfa=False,coat=.15),A,1); foto(navn,12.6,30.6,30)
@ting
def sko_v(): _sko('sko_v',-1)
@ting
def sko_h(): _sko('sko_h',1)
@ting
def peger():
    """en haand set fra haandryggen, pegefingeren strakt frem (opad i billedet), de andre fingre krummet. MakeHuman (CC0)"""
    from mathutils import Vector,Quaternion; import addon_utils,bmesh; addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
    from bl_ext.user_default.mpfb.services.humanservice import HumanService; from bl_ext.user_default.mpfb.services.targetservice import TargetService
    M=TargetService.get_default_macro_info_dict(); M.update(gender=1.,age=.5,muscle=.62,weight=.48,height=.6,proportions=.6); M['race']=dict(asian=.1,caucasian=.7,african=.2)
    b=HumanService.create_human(mask_helpers=True,detailed_helpers=True,extra_vertex_groups=True,feet_on_ground=True,scale=.1,macro_detail_dict=M); TargetService.bake_targets(b); rig=HumanService.add_builtin_rig(b,'mixamo'); B_={q.name.split(':')[-1]:q for q in rig.data.bones if 'RightHand' in q.name}; h0=B_['RightHand'].head_local.copy(); m1=B_['RightHandMiddle1'].head_local.copy(); i1,p1=B_['RightHandIndex1'].head_local.copy(),B_['RightHandPinky1'].head_local.copy()
    op=(m1-h0).normalized(); tv=(i1-p1).normalized(); n=op.cross(tv).normalized(); tv=n.cross(op).normalized(); di=lambda f,k:(B_['RightHand%s%d'%(f,k)].tail_local-B_['RightHand%s%d'%(f,k)].head_local).normalized()
    kr=sum(di(f,3).dot(n)-di(f,1).dot(n) for f in ('Index','Middle','Ring','Pinky')); fl=1 if kr>0 else -1                      # +n er haandfladen, naar fl=1
    bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='POSE')
    def drej(navn,akse,g): pb=rig.pose.bones['mixamorig:'+navn]; q=pb.bone.matrix_local.to_3x3().inverted()@akse; pb.rotation_mode='QUATERNION'; pb.rotation_quaternion=pb.rotation_quaternion@Quaternion(q,math.radians(g))
    test=Quaternion(tv,math.radians(10))@op; kn=1 if test.dot(n)*fl>0 else -1                                                 # fortegnet, der krummer ind mod haandfladen
    boj=dict(Index=(4,6,5),Middle=(62,88,48),Ring=(68,90,50),Pinky=(70,88,48))
    for f,g in boj.items():
        for k in (1,2,3): v=math.degrees(math.asin(max(-1,min(1,di(f,k).dot(n))))); w=0 if k==1 else math.degrees(math.asin(max(-1,min(1,di(f,k-1).dot(n))))); drej('RightHand%s%d'%(f,k),tv,(v-w)*.8*(1 if f=='Index' else .3)+kn*g[k-1])
    drej('RightHandThumb1',n,-6*1); drej('RightHandThumb2',op,-kn*0); drej('RightHandThumb2',n,26); drej('RightHandThumb3',n,30)
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(b.evaluated_get(dg),depsgraph=dg); V=np.array([v.co for v in me.vertices]); rel=V-np.array(h0); lang=rel@np.array(op); ude=np.linalg.norm(rel-lang[:,None]*np.array(op),axis=1); ok=(lang>-.26)&(ude<.14)&(lang<.30); up=-fl*np.array(n); hoj=np.cross(np.array(op),up)                                   # x mod hoejre, y langs fingeren, z op mod kameraet
    P=np.stack([rel@hoj,rel@np.array(op),rel@up],1)*100
    for i,v in enumerate(me.vertices): v.co=P[i]
    bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(~ok)[0]],context='VERTS'); bm.to_mesh(me); bm.free()
    for q in (b,rig): q.hide_render=True
    o=bpy.data.objects.new('haand',me); bpy.context.scene.collection.objects.link(o); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); P=np.array([v.co for v in me.vertices]); z0=P[(P[:,1]>0)][:,2].min(); tip=P[P[:,1].argmax()]; print('spids',tip.round(1),'z0',z0)
    im=bpy.data.images.load(os.path.join(os.environ.get('MHDATA','/usr/share/makehuman/data'),'skins','textures','young_lightskinned_male_diffuse.png')); m=mat((.8,.6,.5),.46,sss=.22); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.32,.16); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.6; T=m.node_tree; Q=T.nodes['Principled BSDF']; t=node(m,'ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'; T.links.new(t.outputs[0],Q.inputs['Base Color']); bw=node(m,'ShaderNodeRGBToBW'); T.links.new(t.outputs[0],bw.inputs[0]); bu=node(m,'ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.11; T.links.new(bw.outputs[0],bu.inputs['Height']); T.links.new(bu.outputs[0],Q.inputs['Normal']); me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index',[0]*len(me.polygons))
    q=P[(P[:,1]>-9)&(P[:,1]<-3)]; cx,cz=(q[:,0].min()+q[:,0].max())/2,(q[:,2].min()+q[:,2].max())/2; rx,rz=(q[:,0].max()-q[:,0].min())/2,(q[:,2].max()-q[:,2].min())/2; vs=[];fs=[]; NA,NV=220,70
    for j in range(NV):
        u=j/(NV-1); L=-3.2-22*u; ind=max(0,1-u*9); rib=u<.27
        for i in range(NA): a=2*math.pi*i/NA; w=1.16+.18*min(1,u*3)+(.022*math.cos(a*44) if rib else .035*math.sin(a*3+u*17)*min(1,(u-.27)*5)+.02*math.sin(a*5-u*23))-.10*ind**2; vs.append((cx+rx*w*math.cos(a),L,cz+rz*w*math.sin(a)))
    for j in range(NV-1):
        for i in range(NA): k=(i+1)%NA; fs.append((j*NA+i,j*NA+k,(j+1)*NA+k,(j+1)*NA+i))
    ms=bpy.data.meshes.new('a'); ms.from_pydata(vs,[],fs); a=ob(ms,mat((.018,.019,.024),.92,sheen=.35,bump=(14,.5,.08))); so=a.modifiers.new('t','SOLIDIFY'); so.thickness=.4
    dy=tip[1]-16.5; [setattr(q_,'location',(1.2-tip[0]*.5,-dy-1.0,-z0+.3)) for q_ in (o,a)]; foto('peger',21,34,44)
# ---------- scannede ting
def _scan(navn,model,cm,w,h,ppc,rot=(0,0,0),fil=None): BYG[navn]=lambda: (hent(model,cm,rot,fil),foto(navn,w,h,ppc))
_scan('kompas','seadogs_compass',15,16.5,16.5,34); _scan('lommeur','vintage_pocket_watch',14,12,15,44,(-90,0,0)); _scan('lighter','vintage_lighter',8,9,9,60,(-90,0,0)); _scan('megafon','Megaphone_01',34,36,36,22); _scan('lampe','hanging_industrial_lamp',44,46,46,13); _scan('spand','wooden_bucket_01',30,32,32,24); _scan('konkylie','lambis_shell',16,17,17,34); _scan('clip','clipboard',32,33,33,26); _scan('hat','fishermans_hat',30,31,31,22); _scan('stage','brass_candleholders',9,10,10,46,(0,0,0),'holder_01'); _scan('stage2','brass_candleholders',9,10,10,46,(0,0,0),'holder_02'); _scan('stage3','brass_candleholders',9,10,10,46,(0,0,0),'holder_03'); _scan('kniv','fish_knife',26,27,27,34); _scan('lup','magnifying_glass_01',24,25,25,32); _scan('boeje','ocean_buoy',24,25,25,24)
