"""de fysiske skilte: emalje, pap, messing og papir med lille rigtig tekst"""
from fx import *
def _r(x,y,w,h): return skia.Rect.MakeXYWH(x,y,w,h)
def _slid(c,w,h,s,n=60,a=.10):
    r=R_(s)
    for i in range(n):
        x,y=r.uniform(0,w),r.uniform(0,h);p=F_(*((0,0,0) if i%2 else (1,1,1)),a*r.uniform(.3,1),r.uniform(.6,2.4));p.setBlendMode(skia.BlendMode.kSrcATop);c.drawLine(x,y,x+r.uniform(-26,26),y+r.uniform(-7,7),p)
def _pap(c,w,h,col=(.62,.47,.31),s=3):
    c.drawRoundRect(_r(3,3,w-6,h-6),7,7,F_(*col))
    for i in range(0,w,9): c.drawLine(i,3,i,h-3,F_(0,0,0,.045,2))
    _slid(c,w,h,s,40,.08)
@plade_(860,300)
def oesterbro(c,w,h):
    c.drawRoundRect(_r(4,4,w-8,h-8),18,18,F_(.93,.92,.88));c.drawRoundRect(_r(16,16,w-32,h-32),10,10,F_(.055,.13,.34));c.drawRoundRect(_r(26,26,w-52,h-52),7,7,F_(.93,.92,.88,1,4));skriv(c,'ØSTERBRO',w/2,176,'skilt',158,F_(.96,.95,.91),.02);skriv(c,'2100 KØBENHAVN Ø',w/2,240,'skilt',46,F_(.93,.92,.88),.10)
    for x in(44,w-44): c.drawCircle(x,h/2,9,F_(.75,.74,.70));c.drawCircle(x,h/2,3,F_(.3,.3,.3))
    _slid(c,w,h,1)
@plade_(720,360)
def wendelbo(c,w,h):
    p=F_(1,1,1);p.setShader(skia.GradientShader.MakeLinear([(0,0),(w,h)],[skia.Color4f(.95,.78,.42).toColor(),skia.Color4f(.66,.47,.18).toColor(),skia.Color4f(.97,.83,.50).toColor()]));c.drawRoundRect(_r(4,4,w-8,h-8),22,22,p);c.drawRoundRect(_r(20,20,w-40,h-40),12,12,F_(.25,.15,.04,.8,4));skriv(c,'WENDELBO',w/2,168,'os',124,F_(.17,.10,.03),.02);skriv(c,'+ hele chatten',w/2,232,'os',48,F_(.22,.13,.04),.02);skriv(c,'ring på to gang gang',w/2,298,'let',36,F_(.25,.15,.05))
    for x,y in((40,40),(w-40,40),(40,h-40),(w-40,h-40)): c.drawCircle(x,y,8,F_(.35,.22,.08))
    _slid(c,w,h,2,80)
@plade_(760,300)
def topdir(c,w,h):
    p=F_(1,1,1);p.setShader(skia.GradientShader.MakeLinear([(0,0),(w,h)],[skia.Color4f(.97,.80,.44).toColor(),skia.Color4f(.68,.49,.20).toColor(),skia.Color4f(.98,.85,.52).toColor()]));c.drawRoundRect(_r(4,4,w-8,h-8),12,12,p);c.drawRoundRect(_r(16,16,w-32,h-32),8,8,F_(.25,.15,.04,.8,3));skriv(c,'CEO',w/2,90,'let',44,F_(.2,.12,.04),.12);skriv(c,'TOPDIREKTØR',w/2,190,'os',104,F_(.17,.10,.03),.02);skriv(c,'RAP RAP A/S',w/2,252,'let',42,F_(.2,.12,.04),.12);_slid(c,w,h,4,80)
def _navn(n):
    def f(c,w,h): c.drawRoundRect(_r(4,4,w-8,h-8),34,34,F_(.96,.94,.88));c.drawRoundRect(_r(4,4,w-8,150),34,34,F_(.78,.16,.09));c.drawRect(_r(4,90,w-8,72),F_(.78,.16,.09));skriv(c,'HEJ!',w/2,94,'sans',84,F_(.98,.96,.90),.04);skriv(c,'mit navn er',w/2,142,'let',40,F_(.98,.96,.90));skriv(c,n,w/2,310,'haand',190,F_(.08,.07,.09));_slid(c,w,h,len(n),30,.06)
    f.__name__='navn_'+n.lower();plade_(640,370)(f)
_navn('Wendel');_navn('Lars')
@plade_(520,300)
def hater(c,w,h): _pap(c,w,h);skriv(c,'HATER',w/2,190,'haand',172,F_(.10,.06,.04));c.drawLine(70,232,450,222,F_(.10,.06,.04,1,9))
@plade_(520,300)
def fan(c,w,h):
    _pap(c,w,h,(.90,.84,.70),5);skriv(c,'FAN',190,204,'haand',220,F_(.80,.13,.07));p=skia.Path();x,y,s=405,150,62;p.moveTo(x,y+s);p.cubicTo(x-s*1.9,y-s*.2,x-s*.9,y-s*1.3,x,y-s*.4);p.cubicTo(x+s*.9,y-s*1.3,x+s*1.9,y-s*.2,x,y+s);c.drawPath(p,F_(.80,.13,.07))
@plade_(560,300)
def roerikke(c,w,h): c.drawRoundRect(_r(4,4,w-8,h-8),10,10,F_(.95,.93,.87));c.drawRoundRect(_r(16,16,w-32,h-32),6,6,F_(.75,.12,.07,1,8));skriv(c,'MÅ IKKE',w/2,132,'skilt',112,F_(.12,.10,.09),.02);skriv(c,'RØRES',w/2,240,'skilt',122,F_(.75,.12,.07),.03);_slid(c,w,h,6,30,.07)
@plade_(330,330)
def ryd(c,w,h): c.drawRect(_r(6,6,w-12,h-12),F_(.97,.83,.34));c.drawRect(_r(6,6,w-12,46),F_(.90,.74,.26));skriv(c,'husk:',w/2,130,'haand',86,F_(.12,.10,.10));skriv(c,'ryd op',w/2,226,'haand',112,F_(.12,.10,.10));c.drawLine(80,250,250,242,F_(.12,.10,.10,1,6))
@plade_(660,880)
def bladet(c,w,h):
    """sladderbladet: roed bjaelke og hvid titel, men med en and paa forsiden"""
    c.drawRect(_r(0,0,w,h),F_(.93,.88,.76));a=np.load(AND+'/and_10_345.npy').astype(np.float32)/255;al=a[...,9:];I=np.clip(a[...,3:6]**2*4*.55+a[...,0:3]**2*.35,0,1)**(1/2.2);g=np.dstack([I*al,al]);im=skia.Image.fromarray((g*255).astype(np.uint8)[...,[0,1,2,3]].copy(),colorType=skia.kRGBA_8888_ColorType)
    p=F_(1,1,1);p.setShader(skia.GradientShader.MakeLinear([(0,170),(0,h)],[skia.Color4f(.55,.70,.74).toColor(),skia.Color4f(.88,.86,.72).toColor()]));c.drawRect(_r(0,150,w,h-150),p);c.drawImageRect(im,_r(120,190,560,560),skia.SamplingOptions(skia.FilterMode.kLinear),None)
    c.drawRect(_r(0,0,w,196),F_(.82,.06,.05));skriv(c,'SE',122,150,'sans',150,F_(1,1,1),-.03);skriv(c,'og',276,146,'os',74,F_(1,1,1));skriv(c,'HØR',482,150,'sans',150,F_(1,1,1),-.03);c.drawRect(_r(0,h-214,w,214),F_(.99,.85,.10));skriv(c,'AND SET I Å!',w/2,h-122,'sans',84,F_(.06,.05,.05),-.02);skriv(c,'Hele chatten taler ud',w/2,h-58,'let',44,F_(.06,.05,.05))
    c.save();c.translate(118,566);c.rotate(-11);c.drawCircle(0,0,98,F_(.82,.06,.05));skriv(c,'NY',0,-14,'sans',62,F_(1,1,1));skriv(c,'REKORD!',0,32,'sans',34,F_(1,1,1));c.restore();skriv(c,'kr. 28,00',w-92,226,'let',28,F_(.1,.1,.1));_slid(c,w,h,8,50,.05)
@plade_(300,170)
def sub(c,w,h): c.drawRoundRect(_r(3,3,w-6,h-6),16,16,F_(.96,.90,.76));c.drawCircle(34,h/2,11,F_(.2,.14,.08));skriv(c,'SUB',176,118,'sans',98,F_(.78,.13,.07))
@plade_(560,560)
def salatf(c,w,h):
    c.drawCircle(w/2,h/2,272,F_(.95,.93,.88));c.drawCircle(w/2,h/2,240,F_(.80,.10,.06,1,52));skriv(c,'SALAT',w/2,h/2+46,'skilt',150,F_(.13,.30,.10),.01);c.save();c.translate(w/2,h/2);c.rotate(45);c.drawRect(_r(-230,-24,460,48),F_(.80,.10,.06));c.restore();_slid(c,w,h,9,30,.06)
if __name__=='__main__':
    o=[]
    for n in PLADER: a=PLADER[n]().astype(np.float32);b=(a[...,:3]+40*(1-a[...,3:]/255));k=330/max(b.shape[:2]);b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);z=np.full((340,340,3),40,np.float32);z[5:5+b.shape[0],5:5+b.shape[1]]=b;o.append(z)
    while len(o)%6: o.append(np.full((340,340,3),40,np.float32))
    cv2.imwrite('../q/skilte.jpg',np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)])[...,::-1],[1,92])
