# Klipper fotos ud (ISNet baggrundsfjerning) og giver dem en hvid sakse-kant som et klistermærke.
# Brug: python3 udklip.py   (kræver rembg + isnet-general-use.onnx i U2NET_HOME)
import os,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage
from skimage import measure
# modeller: isnet-general-use.onnx fra github.com/danielgatis/rembg/releases (sæt U2NET_HOME til mappen)
from rembg import remove,new_session
D=os.path.dirname(os.path.abspath(__file__))+'/../assets/'
SRC2=os.environ.get('UDKLIP_SRC','')  # ekstra kildemappe (valgfri)
OUT=D+'cut/';os.makedirs(OUT,exist_ok=True)
S=new_session('isnet-general-use')
def src(n):
    p=D+n+'.jpg'
    return Image.open(p if os.path.exists(p) else SRC2+n+'.jpg').convert('RGB')
def cutout(im):
    r=remove(im,session=S,post_process_mask=True)
    return np.array(r)[:,:,3].astype(np.float32)/255
def poly_mask(im,pts):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(x,y) for x,y in pts],fill=255)
    return np.array(m).astype(np.float32)/255
def keep_big(a,frac=.04,xr=None):
    b=a>.5;lab,n=ndimage.label(b)
    if n==0:return a
    sz=ndimage.sum(b,lab,range(1,n+1));keep=np.zeros(n+1,bool)
    for i in range(n):
        if sz[i]<sz.max()*frac:continue
        if xr is not None:
            ys,xs=np.where(lab==i+1);cx=xs.mean()/a.shape[1]
            if not(xr[0]<=cx<=xr[1]):continue
        keep[i+1]=True
    m=keep[lab];m=ndimage.binary_dilation(m,iterations=3)
    return a*m
def sticker(name,im,a,border=13,maxs=760,seed=1,frame=None):
    ys,xs=np.where(a>.35);pad=border+6
    x0,y0=max(0,xs.min()-pad),max(0,ys.min()-pad);x1,y1=min(im.width,xs.max()+pad),min(im.height,ys.max()+pad)
    # læg plads til kanten, også ud over billedets rand
    arr=np.array(im).astype(np.float32);H,W=a.shape
    P=pad
    A=np.zeros((H+2*P,W+2*P),np.float32);A[P:P+H,P:P+W]=a
    C=np.zeros((H+2*P,W+2*P,3),np.float32);C[P:P+H,P:P+W]=arr
    x0+=0;y0+=0;x1+=2*P;y1+=2*P
    A=A[y0:y1,x0:x1];C=C[y0:y1,x0:x1]
    sc=min(1,maxs/max(A.shape))
    if sc<1:
        nw,nh=int(A.shape[1]*sc),int(A.shape[0]*sc)
        A=np.array(Image.fromarray((A*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS)).astype(np.float32)/255
        C=np.array(Image.fromarray(C.astype(np.uint8)).resize((nw,nh),Image.LANCZOS)).astype(np.float32)
    # kant: afstand fra figuren + lavfrekvent støj = klippet med saks i hånden
    rng=np.random.default_rng(seed)
    d=ndimage.distance_transform_edt(A<.5)
    nz=ndimage.gaussian_filter(rng.standard_normal(A.shape),18);nz/=np.abs(nz).max()+1e-6
    bw=border*(1+.28*nz)
    edge=np.clip((bw-d)+.5,0,1)
    edge=ndimage.gaussian_filter(edge,.6)
    out=np.zeros(A.shape+(4,),np.float32)
    paper=np.array([246,243,236],np.float32)
    al=A[...,None]
    out[...,:3]=C*al+paper*(1-al)
    out[...,3]=np.maximum(edge,A)*255
    img=Image.fromarray(np.clip(out,0,255).astype(np.uint8),'RGBA')
    img.save(OUT+name+'.png')
    return img,(x0-P,y0-P),sc,A
meta={}
def go(name,**k):
    im=k.pop('im',None) or src(k.pop('src',name))
    if 'crop' in k:
        c=k.pop('crop');w,h=im.size;im=im.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    if 'poly' in k:a=poly_mask(im,k.pop('poly'))
    else:a=cutout(im)
    a=keep_big(a,xr=k.pop('xr',None))
    img,off,sc,A=sticker(name,im,a,**k)
    meta[name]={'w':img.width,'h':img.height,'off':[int(off[0]),int(off[1])],'sc':float(sc),'src':list(im.size)}
    print(name,img.size,flush=True)
    return img,off,sc,A
only=sys.argv[1:]
JOBS=[
 ('baby',{}),('sutsko',{}),('espresso',{}),('karate',{'crop':(.22,0,.855,1)}),('barnevogn',{}),('kage',{}),
 ('mormor',{}),('tekande',{}),('strik',{}),('ulv',{'crop':(0,0,1,.86)}),('motorsav',{}),('engel',{}),('kranie',{}),
 ('haandjern',{}),('koed',{'crop':(.22,0,1,1)}),('kniv',{}),('slagterblok',{}),('ups',{}),('sko',{}),('vest',{}),
 ('pistol',{}),('riffel',{}),('skive',{}),('saks',{'border':9}),
 ('doer',{'poly':[(158,300),(166,240),(190,175),(230,120),(285,85),(345,66),(400,62),(455,66),(515,85),(570,120),(610,175),(632,240),(640,300),(640,862),(600,866),(600,1004),(30,1004),(40,866),(158,862)]}),
 ('basar',{'poly':[(8,318),(70,300),(200,296),(400,290),(560,286),(805,292),(810,440),(790,470),(700,486),(560,492),(540,470),(420,500),(300,505),(200,520),(130,560),(40,580),(10,560)]}),
]
for n,k in JOBS:
    if only and n not in only:continue
    r=go(n,**dict(k))
    if n=='baby':
        img,off,sc,A=r
        cs=measure.find_contours(A,.5);c=max(cs,key=len)
        step=max(1,len(c)//140);c=c[::step]
        meta['baby']['contour']=[[round(float(p[1]),1),round(float(p[0]),1)] for p in c]
mp=D+'cut/meta.json'
old=json.load(open(mp)) if os.path.exists(mp) else {}
old.update(meta);json.dump(old,open(mp,'w'))
