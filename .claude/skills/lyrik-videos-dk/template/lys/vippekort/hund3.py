import cv2, numpy as np, json, skia, os, sys
S=os.environ['S']+'/'
A=cv2.imread(S+'ai/hund_a2.png'); h,w=A.shape[:2]; D=95
T=cv2.copyMakeBorder(A[:h-D],D,0,0,0,cv2.BORDER_REFLECT); g=cv2.GaussianBlur(T,(0,0),14).astype(np.float32); n=(T-cv2.GaussianBlur(T,(0,0),2.5).astype(np.float32)); m=np.clip((D+60-np.arange(h))/60,0,1)[:,None,None]; T=np.clip(T*(1-m)+(g+n)*m,0,255).astype(np.uint8)
def skilt(I, tekst=None, s=3):
    """et stort papskilt i snoren. tekst = to linjer"""
    b,hh=212,222; o=skia.Surface((b+80)*s,(hh+80)*s); c=o.getCanvas(); c.clear(0); c.scale(s,s); c.translate(40+b/2,40+hh/2); c.rotate(-1.6)
    p=skia.Paint(AntiAlias=True,Color=0xFFEDE6D6); r=skia.Rect.MakeXYWH(-b/2,-hh/2,b,hh); c.drawRoundRect(r,5,5,skia.Paint(AntiAlias=True,Color=0x99000000,ImageFilter=skia.ImageFilters.Blur(6,6))); c.translate(-3,-4); c.drawRoundRect(r,4,4,p)
    c.drawCircle(0,-hh/2+11,4.2,skia.Paint(AntiAlias=True,Color=0xFF3A2A20))
    if tekst:
        import lys
        for t,y,st in tekst:
            f=skia.Font(lys._tf('marker') if 'marker' in getattr(lys,'FONT',{}) else lys._tf('anton'),st); q=f.measureText(t)
            if q>b-22: f.setSize(st*(b-22)/q); q=b-22
            c.drawString(t,-q/2,y,f,skia.Paint(AntiAlias=True,Color=0xFF14110F))
    a=o.toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType).astype(np.float32); a=cv2.resize(a,(b+80,hh+80),interpolation=cv2.INTER_AREA); return a
def saet(I,a,cx,cy):
    O=I.astype(np.float32).copy(); hh,b=a.shape[:2]; x,y=int(cx-b/2),int(cy-hh/2); m=a[...,3:]/255; O[y:y+hh,x:x+b]=O[y:y+hh,x:x+b]*(1-m)+a[...,:3]*m; return np.clip(O,0,255).astype(np.uint8)
CX,CY=320,560+D+111
if __name__=='__main__':
    U=saet(T,skilt(T),CX,CY); cv2.imwrite(S+'ai/hund_a3.png',U); cv2.imwrite('z.jpg',U)
    p=json.load(open(S+'plan2.json')); q=dict(next(d for d in p if d['navn']=='hund_b2')); q.update(navn='hund_b3',seed=52,ref=[S+'ai/hund_a3.png',S+'ai/portraet.png'],prompt="Add the woman with the short dark brown bob and mustard yellow sweater from the second picture squatting on the floor to the right of the dog in the first picture, close to it, her head is at the same height as the dog's head, she holds a classic round black and white soccer ball in front of her chest with both hands and looks away to the right with pursed lips as if she whistles innocently. The top third of the picture stays empty green wall. Keep the dog, the blank sign, the smashed vase shards, the floor and the wall exactly identical. Amateur snapshot with direct on-camera flash on a 35mm compact camera, natural skin texture with pores, slight film grain, vertical composition, realistic photograph.")
    json.dump([q],open(S+'plan3.json','w'),indent=1,ensure_ascii=False)
