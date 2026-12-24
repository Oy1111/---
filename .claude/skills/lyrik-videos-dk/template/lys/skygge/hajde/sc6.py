from sc5 import *
# ============================================================ 21 SLUTNINGEN: coverets solnedgang. Billederne skinner ind gennem ruderne. Én haand bliver til LIKE, FOELG og SKRIV
SKRIFT='caveat-700.ttf'
T_ART,T_TIT=48.40,48.40;T_L,T_F,T_S=50.18,51.37,52.55
def rudeM(i,j,kol=2,rk=3,spr=.035,x=540,y=960,b=960,h=1750,vip=-9.,sk=.14): return skraa(x,y,b,h,vip,sk),i/kol+spr/2,j/rk+spr*b/h/2,(i+1)/kol-spr/2,(j+1)/rk-spr*b/h/2
@R_(8)
def lysbillede(navn,x0,y0,b,h,i,j):
    """et billede, der skinner gennem én rude og ligger paa muren: (farve 0-1, maske)"""
    I=cv2.imread(navn)[y0:y0+h,x0:x0+b];I=lin(I)[...,::-1].copy();M,u0,v0,u1,v1=rudeM(i,j);q=f32([(M@np.array([u,v,1.]))[:2] for u,v in((u0,v0),(u1,v0),(u0,v1))]);T=cv2.getAffineTransform(f32([[0,0],[b,0],[0,h]]),q);k=max(1.,b/ (480*1.1));I=cv2.GaussianBlur(I,(0,0),.5*k) if k>1.2 else I
    F=cv2.warpAffine(I,T,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(np.ones((h,b),f32),T,(W,H),flags=cv2.INTER_LINEAR);return cv2.GaussianBlur(F,(0,0),1.5).astype(f32),cv2.GaussianBlur(m,(0,0),2.4)
LINK=HA+'/foto/';COVER=HA+'/foto/hajde.jpg'
RUDER=((LINK+'v2.jpg',470,112,414,498,0,1,48.40),(LINK+'v1.jpg',395,130,400,482,1,1,48.994),(LINK+'v3.jpg',372,112,412,496,0,2,49.588),(COVER,130,0,1245,1500,1,2,49.588))
@R_(1)
def blyant_():
    """en rigtig blyant: sekskantet, gul og sort, med spids"""
    L_b,b=620,34;px=2.
    def g(c):
        gr=lambda q:skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(b,0)],[skia.ColorSetRGB(*z) for z in q],[0,.30,.31,.68,.69,1.]);c.translate(4,4)
        c.drawRect(skia.Rect.MakeXYWH(0,0,b,26),skia.Paint(AntiAlias=True,Shader=gr([(232,150,160),(226,140,152),(206,112,126),(196,100,116),(150,68,84),(136,58,74)])))
        c.drawRect(skia.Rect.MakeXYWH(-1,26,b+2,34),skia.Paint(AntiAlias=True,Shader=gr([(250,250,250),(226,228,232),(196,200,206),(160,164,172),(110,114,122),(92,96,104)])));[c.drawLine(-1,y,b+1,y,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(120,60,62,68),StrokeWidth=2,Style=skia.Paint.kStroke_Style)) for y in(33,40,47,54)]
        c.drawRect(skia.Rect.MakeXYWH(0,60,b,L_b-60),skia.Paint(AntiAlias=True,Shader=gr([(252,206,66),(250,196,46),(238,170,22),(230,160,16),(178,116,8),(160,102,6)])))
        for a,z in((60,.31),(60,.69)): c.drawLine(b*z,60,b*z,L_b+8,skia.Paint(AntiAlias=True,Color=skia.ColorSetARGB(90,120,78,4),StrokeWidth=1.4,Style=skia.Paint.kStroke_Style))
        p_=skia.Path();p_.moveTo(0,L_b);p_.quadTo(b*.16,L_b+12,b*.31,L_b);p_.quadTo(b*.5,L_b+14,b*.69,L_b);p_.quadTo(b*.84,L_b+12,b,L_b);p_.lineTo(b/2+4,L_b+70);p_.lineTo(b/2-4,L_b+70);p_.close();c.drawPath(p_,skia.Paint(AntiAlias=True,Shader=gr([(236,196,146),(230,186,132),(222,174,118),(208,158,102),(176,126,76),(158,110,64)])));z=skia.Path();z.moveTo(b/2-5.5,L_b+62);z.lineTo(b/2+5.5,L_b+62);z.lineTo(b/2,L_b+86);z.close();c.drawPath(z,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(46,44,48)))
        c.save();c.translate(b*.40,380);c.rotate(90);f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/inter-600.ttf'),15);c.drawString('HB 2',0,0,f,skia.Paint(AntiAlias=True,Color=skia.ColorSetRGB(60,40,6)));c.restore()
    return rgba(b+8,L_b+100,g,1.)
@R_(4)
def foelgknap(ned,ok):
    """den roede foelg-knap som en rigtig knap af emalje paa muren"""
    n=250;y,x=np.mgrid[0:n,0:n].astype(f32);x-=n/2-.5;y-=n/2-.5;r=np.hypot(x,y);Hj=(20-10*ned)*blod_np((112-r)/22)+3*np.exp(-((r-84)/3.)**2)*-1;c_=lambda a:a
    def g(c):
        c.translate(n/2,n/2);z=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,StrokeWidth=19,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
        if ok: p_=skia.Path();p_.moveTo(-40,2);p_.lineTo(-12,31);p_.lineTo(43,-31);c.drawPath(p_,z)
        else: c.drawLine(-42,0,42,0,z);c.drawLine(0,-42,0,42,z)
    q,m=rgba(n,n,g,1.);Hj=Hj+2.2*m;Hj=cv2.GaussianBlur(Hj.astype(f32),(0,0),1.1);nx,ny=-cv2.Sobel(Hj,cv2.CV_32F,1,0,ksize=3)/8,-cv2.Sobel(Hj,cv2.CV_32F,0,1,ksize=3)/8;l=np.array(SOL);l=l/np.linalg.norm(l);nz=1/np.sqrt(nx*nx+ny*ny+1);nl=np.clip((nx*l[0]+ny*l[1]+l[2])*nz/l[2],0,2);h=l+[0,0,1];h=h/np.linalg.norm(h);sp=np.clip((nx*h[0]+ny*h[1]+h[2])*nz,0,1)**60;al=f32((.78,.022,.075))*(1-m[...,None])+f32((.88,.88,.88))*m[...,None];return (al*nl[...,None]+.16*sp[...,None]).astype(f32),np.clip(112.5-r,0,1).astype(f32)
_g21={}
def s21(t):
    S,A=vaeg('white_stucco',1.6);mo=blod(d_(t,53.55,54.30));Vv=vindue_()*palme(t-UD_,PALM1,16);V=Vv;st=640
    ud_=blod(d_(t,T_L-.22,T_L+.02));L3=None
    if t<T_L+.05:
        v3=np.repeat(V[...,None],3,2)
        for navn,x0,y0,b,h,i,j,t0 in RUDER:
            k=ud(d_(t,t0-.05,t0+.12))*(1-ud_)
            if k>0:
                F,m=lysbillede(navn,x0,y0,b,h,i,j);lg=1+.9*math.exp(-9*max(0,t-t0))*(t>t0-.02);pal=.30+.70*palme(t-UD_,PALM1,16)[...,None] if j==1 and i==1 else 1.;v3=v3*(1-m[...,None]*k)+(np.power(F,1.12)*1.55+.015)*pal*lg*m[...,None]*k
        V=v3
    # haanden: tommel, pegefinger, blyant
    ls=bl(SOLNED,MORGEN,mo);b=5*slag(t,SLAG,8)
    if t>T_L-.30 and t<54.2:
        ta=T_F-.30;tb=T_S-.34;hop=lambda T:22*math.exp(-7*(t-T))*math.sin(15*(t-T)) if t>T else 0
        kn=nogle(t,[(ta,(0,0)),(T_F-.03,(0,0))]);tom=(0,1330,0.);H1=han(TOMMEL,850,1300-1.2*b-hop(T_L),620,0,0,-88+6*math.sin(9*(t-T_L))*math.exp(-3*max(0,t-T_L)));H2=han(ved(PEG,led=(0,6)),KNX+392,KNY+446,640,0,0,-42)
        if t<ta: k=ud(d_(t,T_L-.30,T_L));h_=(H1[0],H1[1],H1[2]+900*(1-k),H1[3])+H1[4:]
        elif t<T_F: h_=frem(H1,H2,blod(d_(t,ta,T_F-.02)))
        elif t<T_F+.34: q=10*math.exp(-9*(t-T_F));h_=(H2[0],H2[1],H2[2]+q,H2[3]+q)+H2[4:]
        else: k=ind(d_(t,T_F+.34,T_F+.74));h_=(H2[0],H2[1],H2[2]+700*k,H2[3]+700*k)+H2[4:]
        if t<T_F+.76: V=V*(skygge([h_],s0=3.,s1=13.) if V.ndim==2 else skygge([h_],s0=3.,s1=13.)[...,None])
    if t>UD_-.46: a_,b_=moedes(t-UD_);V=V*skygge([a_,b_])
    sx,sy,_u=skriv(t)
    if sx is not None:
        hx_=np.array([sx,sy])+BL_*.40;V=V*skygge([han(BLYANT,hx_[0]+268,hx_[1]+236,640,0,72,-46,True)],s0=3.,s1=14.)
    _g21.update(V=V,ls=ls);fk=sum(d_(t,z[-1]-.05,z[-1]+.12) for z in RUDER)/4*(1-ud_);return lyset(S,A,V,ls,op=1-.34*min(1,fk*1.4))
KNX,KNY=404,1200
BLV=34.;BL_=np.array([math.sin(math.radians(BLV)),-math.cos(math.radians(BLV))])*640
SED=(556,1290,-5.)
@R_(1)
def ord_():
    """det skrevne ord som streger (skelettet af en haandskrift)"""
    f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/'+SKRIFT),196);o='hajde!';b=f.measureText(o);S_=skia.Surface(560,560);c=S_.getCanvas();c.clear(0);c.drawString(o,280-b/2,338,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));return S_.toarray()[...,3].astype(f32)/255,b
def skriv(t):
    """blyantens spids: (x, y, hvor langt ordet er skrevet 0-1)"""
    k=d_(t,T_S-.02,T_S+.80);ind_=1-ud(d_(t,T_S-.36,T_S-.02));ud_=ind(d_(t,53.62,54.02))
    if t<T_S-.36 or t>54.02: return None,None,k
    a,b=ord_();u=blod(k)*.35+.65*k;x=-b/2+b*u;y=22+30*math.sin(u*31)+10*math.sin(u*67);r=math.radians(SED[2]);X,Y=SED[0]+x*math.cos(r)-y*math.sin(r),SED[1]+x*math.sin(r)+y*math.cos(r);z=ind_+ud_+(.10*ud(d_(t,T_S+.80,T_S+1.0)));return X+560*z,Y+330*z,u if k<1 else 1.
def seddel_(u):
    """en gul seddel paa muren med ordet skrevet saa langt, som blyanten er naaet"""
    n=560;y,x=np.mgrid[0:n,0:n].astype(f32);v=y/n;F=f32((.94,.70,.13))*(.97-.10*v+.18*np.clip(v-.72,0,1)**1.1)[...,None]*(1-.03*stoej(n,n,4,7,2))[...,None];F*=(1-.10*np.exp(-((v-.13)/.05)**2))[...,None];a,b=ord_();m=a*np.clip(((-b/2+b*u+280)-x)/6+.5,0,1)*(.80+.20*stoej(n,n,3,9,2));F=F*(1-m[...,None]*.90)+f32((.035,.034,.042))*(m*.90)[...,None];return F.astype(f32),np.ones((n,n),f32)
def raekker():
    U=[];y=165
    for (o,t0),(u,t1),i in((('LIKE',T_L),('HVIS DEN RAMTE',T_L+.18),0),(('FØLG',T_F),('FOR MERE',T_F+.18),1),(('SKRIV',T_S),('HVAD DU SYNES',T_S+.24),2)):
        st=196;y+=KAP*st+(34 if i else 0);a=Linje([(o,t0)],y,st,53.80,f={o:ACC} if i==0 else {},farve=(0,0,0),venstre=88);a.hoej=1.;a.falm=.16;a.fra=t0-.20;b=Linje([(u,t1)],y-KAP*(st-84)/2,84,53.80,farve=(0,0,0),venstre=88+a.b+28);b.hoej=1.;b.falm=.16;b.fra=t1-.1;U+=[a,b]
    return U
def titel():
    U=[];a=Linje([('BENNY JAMZ',T_ART),('·',T_ART),('GILLI',T_ART+.10),('·',T_ART+.10),('KESI',T_ART+.20)],165+KAP*92,92,T_L-.18,farve=(0,0,0),max=900);b=Linje([('HAJDE',T_TIT)],0,430,T_L-.18,f={'HAJDE':ACC},farve=(0,0,0),max=900);b.hoej=1.0;b.y=a.y+34+KAP*b.st;b.hoej=min(1.25,(604-a.y-34)/(KAP*b.st));b.y=a.y+34+KAP*b.st*b.hoej
    for q in(a,b): q.falm=.14;q.fra=q.ord[0][1]-.20
    a.hoej=1.;return [a,b]
TIT,RAEK=titel(),raekker()
def tekst21(L,ls_,t):
    tekst(L,TIT,t);tekst(L,RAEK,t);V,ls=_g21['V'],_g21['ls'];v=V if V.ndim==2 else V.mean(2)
    kf=ud(d_(t,T_F-.42,T_F-.12))*(1-ind(d_(t,T_S-.70,T_S-.46)))
    if kf>0: ned=T_F<=t<T_F+.14;F,a=foelgknap(1. if ned else 0.,t>=T_F+.02);sk=.6+.4*kf;F,a=(F,a) if sk>.995 else (cv2.resize(F,None,fx=sk,fy=sk,interpolation=cv2.INTER_AREA),cv2.resize(a,None,fx=sk,fy=sk,interpolation=cv2.INTER_AREA));over(L,np.maximum(v,.25),ls,F,a*min(1,kf*2),KNX,KNY,mix(60,9 if ned else 16,kf))
    ks=ud(d_(t,T_S-.44,T_S-.16));ke=ind(d_(t,53.70,54.06))
    if ks>0 and ke<1:
        X,Y,u=skriv(t);F,a=seddel_(u);F,a=drejet(F,a,SED[2]+14*(1-ks)-26*ke,.94);over(L,np.clip(v,.0,1),ls,F,a*min(1,ks*3),SED[0]+240*ke,SED[1]+500*(1-ks)+1100*ke,mix(80,6,ks)+60*ke,moerk=.8)
        if X is not None:
            Fb,ab=blyant_();sb=.90;Fb,ab=drejet(Fb,ab,BLV,sb);r=math.radians(BLV);l_=(620+100)*.5*sb-8;over(L,np.clip(v+.25,0,1),ls,Fb,ab,X+math.sin(r)*l_,Y-math.cos(r)*l_,14.,moerk=.55)
    return L
