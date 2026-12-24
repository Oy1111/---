from sc1 import *
# ============================================================ 5 VED HVAD HUN FÅR: et rigtigt Rolex-ur glider ind paa skyggens haandled
@R_(3)
def ur_(gl):
    g=lambda c:udklip.ur(c,130,240,214,tid=(10,9),sek=None,glans=gl if gl>=0 else None,skygge=None);return rgba(260,480,g,2.)
def s05(t):
    S,A=vaeg('beige_wall_001',1.4,maet=.12);S,A=S.copy(),A.copy();V=np.clip(persienne(t,.95,15,14.,8.),0,1)*blod_np((gitter()[0]+260)/420);f=O('faar',5);ind_=bølge(t,10.98,11.50)
    arm_=p((5,8,10,6),(0,10,12,7),(-5,12,13,8),(-11,14,14,9),(34,14,0,8,10),led=(0,0));b=3*slag(t,SLAG,8);hx_,hy=742+760*(1-ind_),1290+b;st=820
    V=V*skygge([hun(ved(arm_,led=(0,0)),hx_,hy,st,0,0,-93)],s0=3.,s1=10.)
    k=nogle(t,[(11.72,0.),(f-.03,1.)]);k=blod(k);ux=mix(-190,800,k);uy=mix(1210,1292+b,k)
    if t>11.70:
        pinch=p((0,40,44,18),(-1,48,46,20),(-2,54,48,22),(-3,60,50,24),(18,58,0,4,14));vaek=bølge(t,f+.02,f+.34)
        V=V*skygge([han(pinch,ux-330-720*vaek,uy+70+60*vaek,560,0,90,72,True)],s0=4.,s1=14.)
        gl=d_(t,f+.02,f+.62);F,a=ur_(round(gl*16)/16 if 0<gl<1 else -1);h,w=a.shape;lukket=bølge(t,f-.10,f+.02);yy=(np.arange(h)-h/2)/2.;gr=mix(240.,124.,lukket);m=np.clip((gr-np.abs(yy))/3+.5,0,1);sh=1-lukket*.92*np.clip((np.abs(yy)-92)/32,0,1)**1.6
        F=cv2.resize(F*sh[:,None,None],(w//2,h//2),interpolation=cv2.INTER_AREA);a=cv2.resize(a*m[:,None],(w//2,h//2),interpolation=cv2.INTER_AREA);r=mix(-9.,-3.,k)+2*math.sin(18*(t-f))*math.exp(-9*max(0,t-f))*(t>f);F,a=drejet(F,a,r);V=V.copy();paa_mur(S,A,V,np.minimum(F*1.25,1.6),a,ux,uy,mix(46.,9.,k),moerk=.95)
    return lyset(S,A,V,VARM,eks=.98,op=1.04)
# ============================================================ 6 VARM BLOD I OVNEN: ovnens lys gennem risten, termometret stiger, og fingeren braender sig
@R_(1)
def plade_():
    def g(c):
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(6,6,268,888),30,30);c.drawRRect(r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(280,900)],[skia.ColorSetRGB(247,244,236),skia.ColorSetRGB(226,221,210)])));c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(120,116,110),StrokeWidth=4,Style=skia.Paint.kStroke_Style))
        for y in(36,864): c.drawCircle(140,y,11,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(150,147,142)));c.drawLine(132,y-4,148,y+4,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(70,68,66),StrokeWidth=3,Style=skia.Paint.kStroke_Style))
        f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),34);s=skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22))
        for i in range(26):
            y=744-i*24.8;l=46 if i%5==0 else 24;c.drawLine(168,y,168+l,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22),StrokeWidth=4 if i%5==0 else 2.4,Style=skia.Paint.kStroke_Style));c.drawLine(112,y,112-l*.6,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(24,22,22),StrokeWidth=3 if i%5==0 else 2,Style=skia.Paint.kStroke_Style))
            if i%5==0: q=str(i*10);c.drawString(q,78-f.measureText(q),y+12,f,s)
        c.drawString('°C',206,94,f,s)
        c.save();c.translate(140-62,820);c.scale(.124,.124);maerker._flad(c,'ikea') if 'ikea' in maerker.BIB else None;c.restore()
    return rgba(280,900,g,1.)
def termo(k,gloed=0.):
    F,a=plade_();F=F.copy();S_=skia.Surface(280,900);c=S_.getCanvas();c.clear(0);L=lambda q,x0=118,x1=162:skia.GradientShader.MakeLinear([skia.Point(x0,0),skia.Point(x1,0)],[skia.ColorSetARGB(*z) for z in q]);rr=lambda x,y,b,h,r:skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,b,h),r,r)
    c.drawRRect(rr(122,92,36,700,18),skia.Paint(AntiAlias=True,Shader=L([(255,150,152,158),(255,232,235,238),(255,196,200,204),(255,120,122,128)])));top=mix(744,112,k)
    c.drawRRect(rr(130,top,20,776-top,9),skia.Paint(AntiAlias=True,Shader=L([(255,120,6,18),(255,226,24,46),(255,190,12,34),(255,90,2,12)],130,150)));c.drawCircle(140,780,34,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(128,768),44,[skia.ColorSetRGB(255,70,86),skia.ColorSetRGB(196,10,32),skia.ColorSetRGB(92,2,14)])))
    c.drawRRect(rr(127,96,6,680,3),skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(170,255,255,255)));c.drawCircle(127,766,7,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(200,255,255,255)))
    q=S_.toarray(colorType=skia.kRGBA_8888_ColorType).astype(f32)/255;al=q[...,3:];F=F*(1-al)+np.power(q[...,:3]/np.maximum(al,1e-3),2.2)*al;return F,a
def s06(t):
    S,A=fliser(4);S,A=S.copy(),A.copy();o=[O('ovn',i) for i in range(5)];k=nogle(t,[(13.2,.10),(o[0],.16),(o[0]+.16,.30),(o[1],.32),(o[1]+.18,.48),(o[2],.50),(o[2]+.40,.74),(o[4]-.02,.78),(o[4]+.14,.99)]);v=bølge(t,13.15,13.9)*.55+.45*bølge(t,o[4]-.12,o[4]+.10)
    fl=1+.035*math.sin(23*t)+.03*math.sin(37*t+1)
    x,y=gitter()
    def rist(c):
        c.translate(540,1130);c.rotate(-4);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-520,-1010,1040,1990),80,80),P());z=P(0.)
        for i in range(9): c.drawRect(skia.Rect.MakeXYWH(-700,-900+i*226,1400,30),z)
    R=gobo(rist,11.)*(.50+.50*blod_np((y-100)/1300));V=R;F,a=termo(k);ry=2.2*math.sin(30*(t-o[4]))*math.exp(-6*max(0,t-o[4])) if t>o[4] else 0
    F,a=drejet(F,a,ry,.93);V=V.copy()
    # fingeren roerer kuglen og braender sig
    tb=o[4]+.02;kf=nogle(t,[(13.9,620.),(o[4]-.10,8.),(tb,0.),(tb+.12,250.),(tb+.5,300.),(15.7,760.)]);ry_=16*math.sin(46*(t-tb))*math.exp(-3.2*(t-tb)) if t>tb+.05 else 0;st=560;q=np.radians(-52);tx,ty=np.sin(q),-np.cos(q);px,py=552,1330
    paa_mur(S,A,V,F,a,540,1432,18.);S_h=skygge([hun(ved(PEG,led=(0,6)),px-tx*(st*.87+kf),py-ty*(st*.87+kf)+ry_,st,0,0,-52+ry_*.7)],s0=3.,s1=15.);V=V*S_h
    ls=bl(VARM,((2.35,.70,.34),(.52,.30,.26)),v);E=None;L=lyset(S,A,V,ls,eks=fl)
    # varmeflimmer
    if v>.3:
        n=stoej(W//4,H//4+240,16,9,2);j=int((t*260)%240);q=cv2.resize(n[j:j+H//4]-.5,(W,H),interpolation=cv2.INTER_CUBIC)*4.5*v;L=cv2.remap(L,(x-.5+q).astype(f32),(y-.5+q*.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return L
# ============================================================ 7 BAR' SOV: fingeren slukker paa kontakten. I MORGEN: solen staar op hen over vaeggen
@R_(4)
def kontakt(tr):
    n=460;y,x=np.mgrid[0:n,0:n].astype(f32);x-=n/2;y-=n/2
    def rr(b,r): qx=np.abs(x)-b+r;qy=np.abs(y)-b+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    d=rr(212,16);i=rr(160,9);sm=lambda q,a,b:blod_np((q-a)/(b-a));hj_=14*(1-sm(d,-7,1))-13*np.exp(-(i/3.2)**2)+7*(1-sm(i,-9,-1));tilt=(1 if tr else -1)*.085*(i<-2);nx,ny=-cv2.Sobel(hj_.astype(f32),cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(hj_.astype(f32),cv2.CV_32F,0,1,ksize=3)/8+tilt*np.where(np.abs(y)<400,1,1);l=np.array(SOL);l=l/np.linalg.norm(l);nz=1/np.sqrt(nx*nx+ny*ny+1);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2.2);gap=1-.80*np.exp(-(i/2.6)**2);f=.80*nl*gap
    F=np.repeat(f[...,None],3,2)*f32((1,.992,.97));F+=.10*np.clip(1-np.abs(y+(150 if tr else -150))/12,0,1)[...,None]*(i<-6)[...,None];return F.astype(f32),np.clip(.5-d,0,1).astype(f32)
def s07(t):
    S,A=vaeg('painted_plaster_wall',1.3,dx=.35,dy=.2);S,A=S.copy(),A.copy();so=O('sov',1)+.03;mo=O('sov',5);sl=1. if t<so else 0.;dag=blod(d_(t,mo-.20,mo+.62))
    F,a=kontakt(int(t>=so-.02));V0=np.full((H,W),1.,f32)*himmel(1.,.72,1.1,.80)[...,0];V0=V0.copy();SN,AN=S.copy(),A.copy();paa_mur(S,A,V0,F,a,540,1240,15.)
    k=nogle(t,[(15.60,330.),(so-.10,18.),(so,0.),(so+.10,0.),(so+.42,420.)]);st=640;q=np.radians(-38);tx,ty=np.sin(q),-np.cos(q);Hs=skygge([han(ved(PEG,led=(0,8)),536-tx*(st*.88+k),1300-ty*(st*.88+k),st,0,0,-38)],s0=3.+.02*k,s1=16.)
    if sl: return lyset(S,A,V0*Hs,((1.40,1.16,.86),(.34,.33,.35)))
    # nat: maanelys i vinduet; saa kommer solen oppefra
    x,y=gitter();maane=vindue_(600,1250,760,1180,2,2,.045,11.,-.16,11.);L=lyset(S,A,maane*(.35+.65*Hs),NAT)
    if dag>0:
        ys=mix(-1500,0,ud(d_(t,mo-.20,mo+.55)));w=vindue(540,1000+ys,1010,1900,2,3,.03,-8.,.13,9.)*palme(t,PALM1,18);sol=bl(((1.75,.92,.50),(.10,.085,.11)),((1.56,1.30,1.0),(.38,.40,.47)),bølge(t,mo+.05,mo+.60));Vd=w.copy();q=skygge_af(cv2.copyMakeBorder(a,1010,H-1010-460,310,W-310-460,cv2.BORDER_CONSTANT),15,13,4.,.9);L2=lyset(S,A,Vd*np.where(cv2.copyMakeBorder(a,1010,H-1010-460,310,W-310-460,cv2.BORDER_CONSTANT)>.5,1,q),sol);L=L*(1-dag)+L2*np.clip(dag*1.4,0,1)
    efter=math.exp(-(t-so)*16);return L+lyset(S,A,V0*Hs,((1.40,1.16,.86),(.34,.33,.35)))*efter*.5
def tekst07(L,ls,t):
    """i moerket er bogstaverne lys, og i solen er de maling"""
    mo=O('sov',5)
    for q in ls:
        o0=q.ord[0][0]
        if o0=='VI': k=bølge(t,mo-.02,mo+.34);tekst(L,[q],t,lysfarve=(.62*(1-k),.78*(1-k),1.10*(1-k)));tekst(L,[q],t,styrke=k,venter=0) if k>0 else None
        else: tekst(L,[q],t)
    return L
