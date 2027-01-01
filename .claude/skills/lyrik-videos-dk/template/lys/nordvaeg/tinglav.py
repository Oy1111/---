"""Ting tegnet i skia med rigtige maerker -> gem/s_<navn>.npy (lineaert RGB + alfa)"""
import sys,math,numpy as np,cv2,skia,os
sys.path.insert(0,(os.environ.get('SKILL') or '/home/user/---/.claude/skills/lyrik-videos-dk')+'/template/ting')
import maerker,udklip,seddel,papirer
TT=(os.environ.get('SKILL') or '/home/user/---/.claude/skills/lyrik-videos-dk')+'/template/ting/ttf/'
F={k:skia.Typeface.MakeFromFile(TT+v) for k,v in dict(anton='anton.ttf',barlow='barlow-condensed-800.ttf',barlow6='barlow-condensed-600.ttf',over='overpass-800.ttf',inter='inter-600.ttf',inter9='inter-900.ttf',hand='reenie.ttf',cour='courier-prime-700.ttf').items()}
def P(f='#000000',a=1.,st=0,sl=0,sh=None):
    p=skia.Paint(AntiAlias=True);f=f.lstrip('#');p.setColor(skia.Color(int(f[:2],16),int(f[2:4],16),int(f[4:6],16),int(a*255)))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if sl:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sl))
    if sh:p.setShader(sh)
    return p
def tx(c,s,x,y,st,f='barlow',farve='#111111',m='v',ls=0,a=1.,maks=None):
    ft=skia.Font(F[f],st);ft.setEdging(skia.Font.Edging.kAntiAlias);ft.setSubpixel(True);w=ft.measureText(s)+ls*(len(s)-1)
    if maks and w>maks:return tx(c,s,x,y,st*maks/w,f,farve,m,ls*maks/w,a)
    x-=dict(v=0,m=w/2,h=w)[m]
    if not ls:c.drawString(s,x,y,ft,P(farve,a))
    else:
        for ch in s:c.drawString(ch,x,y,ft,P(farve,a));x+=ft.measureText(ch)+ls
    return w
def flade(w,h):S=skia.Surface(w,h);c=S.getCanvas();c.clear(0);return S,c
def gem(navn,S,stoej=.03,seed=1):
    a=np.array(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)/255;al=a[...,3:]
    C=np.clip(a[...,:3],0,1)**2.2
    if stoej:r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(0,1,C.shape[:2]).astype(np.float32),(0,0),2.2);C*=(1+stoej*n/n.std())[...,None]
    o=np.dstack([np.clip(C,0,1),al]).astype(np.float32);ys,xs=np.where(al[...,0]>.05);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];np.save(f'gem/s_{navn}.npy',o);return o
GUL='#f7c600'
def pil(navn,store,lille,tid='',op=False,w=1000,h=230,ikon=None):
    """gult vandreskilt som i Alperne: sted til venstre, tid til hoejre, spids i den ene ende"""
    S,c=flade(w+40,h+40);c.translate(20,20);q=skia.Path();q.moveTo(8,0);q.lineTo(w-95,0);q.lineTo(w,h/2);q.lineTo(w-95,h);q.lineTo(8,h);q.quadTo(0,h,0,h-8);q.lineTo(0,8);q.quadTo(0,0,8,0);q.close()
    g=skia.GradientShader.MakeLinear([(0,0),(0,h)],[0xFFFFD21A,0xFFEFB800]);c.drawPath(q,P(sh=g));c.drawPath(q,P('#1a1400',.9,st=7));x=42
    if ikon:x+=ikon(c,42,h/2)
    tx(c,store,x,h*.66 if not lille else h*.56,118 if lille else 140,'barlow','#15120a',maks=w-190-x-(190 if tid else 0))
    if lille:tx(c,lille,x+3,h*.84,50,'barlow6','#15120a',maks=w-170-x)
    if tid:tx(c,tid,w-120,h*.56,84,'barlow','#15120a','h')
    for X in (24,w-110):c.drawCircle(X,24,8,P('#8d8d8d'));c.drawCircle(X,h-24,8,P('#8d8d8d'));c.drawCircle(X-2,22,3,P('#ffffff',.8))
    return gem(navn,S)
def hjerte(c,x,y,k=1.):
    q=skia.Path();q.moveTo(0,38);q.cubicTo(-70,-8,-42,-62,0,-26);q.cubicTo(42,-62,70,-8,0,38);c.save();c.translate(x+52,y-4);c.scale(1.35*k,1.35*k);c.drawPath(q,P('#e2231a'));c.restore();return 128
def plus(c,x,y):c.drawCircle(x+50,y,48,P('#15120a'));c.drawLine(x+50,y-24,x+50,y+24,P('#f7c600',st=11));c.drawLine(x+26,y,x+74,y,P('#f7c600',st=11));return 128
def boble(c,x,y):
    c.drawRoundRect(skia.Rect.MakeXYWH(x,y-46,104,76),22,22,P('#15120a'));q=skia.Path();q.moveTo(x+22,y+22);q.lineTo(x+20,y+54);q.lineTo(x+52,y+24);q.close();c.drawPath(q,P('#15120a'))
    for i in range(3):c.drawCircle(x+28+i*24,y-8,7.5,P('#f7c600'))
    return 132
if __name__=='__main__':
    pil('k_katalog','HEL\' KATALOGET','','');pil('k_mil','½ MIL','en halv million','1 UGE');pil('k_like','LIKE','hvis den varmer',ikon=hjerte);pil('k_foelg','FØLG','for mere',ikon=plus);pil('k_skriv','SKRIV','hvad du synes',ikon=boble)
    # topskilt: 7100
    S,c=flade(900,520);c.translate(20,20);g=skia.GradientShader.MakeLinear([(0,0),(0,470)],[0xFFFFD21A,0xFFEFB800]);c.drawRoundRect(skia.Rect.MakeWH(850,470),22,22,P(sh=g));c.drawRoundRect(skia.Rect.MakeXYWH(14,14,822,442),14,14,P('#15120a',st=8));tx(c,'VEJLE',425,140,118,'barlow','#15120a','m',ls=12);tx(c,'FRA BARNSBEN',425,430,58,'barlow6','#15120a','m',ls=8);[c.drawCircle(x,y,10,P('#8d8d8d')) for x in (40,810) for y in (40,430)];gem('k_top',S)
    # ensrettet
    S,c=flade(460,680);c.translate(20,20);c.drawRoundRect(skia.Rect.MakeWH(420,640),26,26,P('#ffffff'));c.drawRoundRect(skia.Rect.MakeXYWH(12,12,396,616),18,18,P('#0a4fa3'));q=skia.Path();q.moveTo(210,60);q.lineTo(350,230);q.lineTo(262,230);q.lineTo(262,560);q.lineTo(158,560);q.lineTo(158,230);q.lineTo(70,230);q.close();c.drawPath(q,P('#ffffff'));gem('k_ens',S)
    # pause
    S,c=flade(520,520);c.translate(20,20);c.drawCircle(240,240,238,P('#ffffff'));c.drawCircle(240,240,226,P('#0a4fa3'));c.drawRoundRect(skia.Rect.MakeXYWH(150,120,60,240),12,12,P('#ffffff'));c.drawRoundRect(skia.Rect.MakeXYWH(270,120,60,240),12,12,P('#ffffff'));gem('k_pause',S)
    # Krak-nål
    S,c=flade(420,620);c.translate(10,10);q=skia.Path();q.moveTo(200,590);q.cubicTo(170,470,8,360,8,200);q.cubicTo(8,90,95,8,200,8);q.cubicTo(305,8,392,90,392,200);q.cubicTo(392,360,230,470,200,590);q.close();c.drawPath(q,P(sh=skia.GradientShader.MakeRadial((140,120),420,[0xFFFF7A2A,0xFFF25500,0xFFA83200],[0,.45,1])));c.drawCircle(200,200,118,P('#ffffff'));im=skia.Image.open('figurer/krak.png');c.save();r=skia.Path();r.addCircle(200,200,112);c.clipPath(r,True);c.drawImageRect(im,skia.Rect.MakeXYWH(62,62,276,276),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));c.restore();c.drawOval(skia.Rect.MakeXYWH(70,36,120,60),P('#ffffff',.25,sl=12));gem('naal',S,0)
    # kontrakten: en lang bane papir
    S,c=flade(900,2300);c.translate(10,10);c.drawRect(skia.Rect.MakeWH(880,2280),P('#f3efe4'));tx(c,'KONTRAKT',440,250,190,'anton','#15130f','m',ls=6);c.drawLine(90,310,790,310,P('#15130f',st=6));r=np.random.default_rng(3)
    for i in range(22):y=400+i*58;c.drawLine(90,y,90+700*(1. if i%6!=5 else .55),y,P('#8c877a',.85,st=9))
    tx(c,'§ 1   NORTH FACE, NÅR DET\' KOLDT',90,1800,62,'barlow','#15130f',maks=700);tx(c,'§ 2   NORTH FACE, NÅR DET\' VARMT',90,1880,62,'barlow','#15130f',maks=700);c.drawLine(90,2150,620,2150,P('#15130f',st=4));tx(c,'underskrift',90,2205,44,'barlow6','#6b6659')
    gem('kontrakt',S,.02)
    for v in (1000,500,200):
        im=seddel.billede(v);S,c=flade(im.width(),im.height());c.drawImage(im,0,0);o=gem(f'sd{v}',S,0);print(v,o.shape)
    im=seddel.bagside(1000);S,c=flade(im.width(),im.height());c.drawImage(im,0,0);gem('sd1000b',S,0)
    S,c=flade(1000,1600);udklip.ur(c,500,800,900,(10,9),sek=20,skygge=None);o=gem('ur',S,0);print('ur',o.shape)
    S,c=flade(1100,800);udklip.kort(c,550,400,1000,0,'danske-bank');o=gem('kort',S,0);print('kort',o.shape)
    im=papirer.giro(7100.,besked=('Familien','januar'));S,c=flade(im.width(),im.height());c.drawImage(im,0,0);o=gem('giro',S,0);print('giro',o.shape)
    S,c=flade(1000,700);maerker._saet if 0 else None;maerker.logo(c,'prada',500,350,900,farve=(1,1,1),skygge=None);o=gem('prada',S,0);print('prada',o.shape)
    S,c=flade(1000,560);maerker.logo(c,'the-north-face',500,280,960,farve=(1,1,1),skygge=None);gem('tnf',S,0)
    # seddelbundt set fra siden: papirkanter og banderole
    S,c=flade(1040,330);c.translate(20,20);r=np.random.default_rng(5);c.drawRoundRect(skia.Rect.MakeWH(1000,270),6,6,P('#b9a9a4'))
    for i in range(90):
        y=i*3.;q=r.uniform(.72,1.05);a=r.choice(['#c98f86','#d9cfc8','#e6dfd8','#b7776e','#cfc2ba']);f=''.join(f'{min(255,int(int(a[k:k+2],16)*q)):02x}' for k in (1,3,5));d=r.uniform(-5,5);c.drawRect(skia.Rect.MakeXYWH(4+d,y,992,3.2),P('#'+f))
    c.drawRect(skia.Rect.MakeXYWH(390,-2,220,274),P('#efe9dc'));c.drawRect(skia.Rect.MakeXYWH(390,-2,220,274),P('#8a8272',.5,st=3));tx(c,'1000 KR',500,120,62,'barlow','#8d2f2a','m');tx(c,'100.000',500,190,56,'barlow','#222222','m');gem('bundt',S,0)
    S,c=flade(80,1640);c.drawRoundRect(skia.Rect.MakeXYWH(10,10,60,1620),8,8,P(sh=skia.GradientShader.MakeLinear([(10,0),(70,0)],[0xFF3A3F46,0xFFC9CED6,0xFF8B9199,0xFF2A2E34],[0,.3,.6,1])));gem('pael',S,.05)
    N=['k_katalog','k_mil','k_like','k_foelg','k_skriv','k_top','k_ens','k_pause','naal','kontrakt','sd1000','sd1000b','sd500','ur','kort','giro','prada','tnf','bundt'];R=[]
    for n in N:
        s=np.load(f'gem/s_{n}.npy');z=min(310/s.shape[1],310/s.shape[0]);q=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);I=np.full((320,320,3),.25,np.float32);h,w=q.shape[:2];I[5:5+h,5:5+w]=np.clip(q[...,:3],0,1)**(1/2.2)*q[...,3:]+.25*(1-q[...,3:]);R.append(I)
    while len(R)%7:R.append(R[0]*0)
    cv2.imwrite('ting.jpg',(np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])[...,::-1]*255).astype(np.uint8))
    for e in (1,2,3):
        S,c=flade(330,140);c.translate(8,8);c.drawRoundRect(skia.Rect.MakeWH(310,120),12,12,P('#10151c'));c.drawRoundRect(skia.Rect.MakeXYWH(6,6,298,108),9,9,P('#e9edf2',st=4));tx(c,f'{e}. SAL',155,88,82,'barlow','#e9edf2','m');gem(f'sal{e}',S,0)
    S,c=flade(900,320);c.translate(20,20);c.drawRoundRect(skia.Rect.MakeXYWH(10,10,840,260),18,18,P('#e8571a',st=18));tx(c,'BETALT',430,222,230,'anton','#e8571a','m',ls=12);o=gem('betalt',S,0);r=np.random.default_rng(2);n=cv2.GaussianBlur(r.normal(0,1,o.shape[:2]).astype(np.float32),(0,0),2);o[...,3]*=np.clip(1.1+.55*n/n.std(),0,1)**.8;np.save('gem/s_betalt.npy',o)
