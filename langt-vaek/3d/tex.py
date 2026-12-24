from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np,math
import os;S=os.environ.get('ARBEJDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';T=S+'w/tex/';ft=lambda n,s:ImageFont.truetype(T+n+'.ttf',s)
rng=np.random.default_rng(4)
def grain(im,a=8):
    x=np.asarray(im).astype(np.float32);x+=rng.normal(0,a,x.shape[:2])[...,None];return Image.fromarray(np.clip(x,0,255).astype(np.uint8))
# polaroids
def pol(src,out,txt=True):
    p=Image.open(S+f'bl/{src}.png').convert('RGB').crop((95,150,805,860))
    x=np.asarray(p).astype(np.float32)/255;x=x**.72*1.25;x=x*np.array([1.08,1.0,.84])+np.array([.05,.035,.03]);yy,xx=np.mgrid[-1:1:x.shape[0]*1j,-1:1:x.shape[1]*1j];x*=(1-.35*(xx**2+yy**2)**1.2)[...,None]
    lk=np.exp(-((xx-1)**2+(yy+.4)**2)*2.2)[...,None]*np.array([.5,.2,.05]);x=x+lk
    p=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8))
    W,H=1000,1220;c=Image.new('RGB',(W,H),(236,230,216));c.paste(p.resize((880,880),Image.LANCZOS),(60,64))
    if txt:
        d=ImageDraw.Draw(c);d.text((500,1080),'os to · 1988',font=ft('Reenie',190),fill=(38,30,52),anchor='mm')
    c=grain(c,6);c.save(T+out+'.jpg',quality=93)
for a in 'ab': pol('foto_'+a,'pol_'+a)
# urskive
def dial():
    N=1024;im=Image.new('RGB',(N,N),(255,250,238));d=ImageDraw.Draw(im);c=N/2
    for i in range(60):
        a=i*math.pi/30;r0=c*.93;r1=c*(.80 if i%5==0 else .88);w=26 if i%5==0 else 8
        d.line([(c+r0*math.sin(a),c-r0*math.cos(a)),(c+r1*math.sin(a),c-r1*math.cos(a))],fill=(14,12,14),width=w)
    im.save(T+'ur.png')
dial()
# skilte (hvid paa sort -> emission)
def sign(t,out,font='Solway800',s=220,pad=60,stroke=0):
    f=ft(font,s);b=f.getbbox(t);w,h=b[2]-b[0]+2*pad,b[3]-b[1]+2*pad;im=Image.new('L',(w,h),0);ImageDraw.Draw(im).text((pad-b[0],pad-b[1]),t,font=f,fill=255);im.save(T+out+'.png');print(out,w,h)
for t,o,f in (('neonlys','s_neonlys','Solway800'),('KIOSK','s_kiosk','Anton'),('BODEGA','s_bodega','Anton'),('GRILL','s_grill','Anton'),('RAMMER','s_rammer','Solway800'),('FRISØR','s_frisor','Anton'),('HJEM','s_hjem','Anton'),('langt væk','s_langt','Solway800'),('ukendt kunstner','s_uk','Solway800')): sign(t,o,f)
# SAVNET-plakater
def poster(out,face,big,small,tear=0):
    W,H=700,990;c=Image.new('RGB',(W,H),(226,220,206));d=ImageDraw.Draw(c)
    d.text((W/2,92),big,font=ft('Anton',150),fill=(18,14,16),anchor='mm')
    if face is not None: f=face.resize((560,600));c.paste(f,(70,180))
    d.text((W/2,850),small,font=ft('Courier700',58),fill=(18,14,16),anchor='mm');d.text((W/2,920),'RING HVIS DU SER HAM',font=ft('Courier700',38),fill=(18,14,16),anchor='mm')
    x=np.asarray(c).astype(np.float32);n=rng.normal(0,1,(H//30,W//30));n=np.asarray(Image.fromarray(n.astype(np.float32)).resize((W,H),Image.BICUBIC));x*=(1+.07*n)[...,None];c=grain(Image.fromarray(np.clip(x,0,255).astype(np.uint8)),7);c.save(T+out+'.jpg',quality=92)
import os
fa=Image.open(S+'bl/portraet.png').convert('L').convert('RGB') if os.path.exists(S+'bl/portraet.png') else None
poster('pl_savnet',fa,'SAVNET','siden 1988')
poster('pl_hvor',fa,'HVOR ER DU?','min ven')
g=Image.new('RGB',(560,600),(30,26,30));ImageDraw.Draw(g).text((280,300),'?',font=ft('Solway800',420),fill=(226,220,206),anchor='mm');poster('pl_q',g,'SAVNET','siden 1988')
# koncert/løsrevne plakater som fyld
for k,(a,b) in enumerate((('LOPPEMARKED','søndag 10-15'),('VÆRELSE SØGES','max 3.500'),('CYKEL TILLØB','spørg i kiosken'))):
    W,H=700,990;col=[(200,190,170),(150,140,130),(90,84,88)][k];c=Image.new('RGB',(W,H),col);d=ImageDraw.Draw(c);d.text((W/2,300),a.replace(' ','\n'),font=ft('Anton',118 if len(a)<12 and ' ' not in a else 150),fill=(20,16,18),anchor='mm',align='center');d.text((W/2,760),b,font=ft('Courier700',56),fill=(20,16,18),anchor='mm');grain(c,8).save(T+f'pl_{k}.jpg')
# "had" håndskrift: rækkefølge-kort (x-reveal)
def had():
    W,H=1400,1800;m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
    r=[('rim med had',150),('rim med had',400),('rim med had',650)]
    for t,y in r: d.text((W/2,y+80),t,font=ft('Caveat700',300),fill=255,anchor='mm')
    d.text((W/2,1300),'HAD',font=ft('Caveat700',680),fill=255,anchor='mm');m=m.filter(ImageFilter.GaussianBlur(2.2));m.save(T+'had.png')
had()
# rækkefølge-kort
o=np.zeros((1800,1400),np.float32);xx=np.linspace(0,1,1400)[None]
for k,(a,b) in enumerate(((0,335),(335,585),(585,860),(860,1800))): o[a:b]=([.0,.16,.32,.48][k]+xx*([.16,.16,.16,.50][k]))
Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(T+'had_o.png')
