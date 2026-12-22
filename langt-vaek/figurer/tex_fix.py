import cv2,numpy as np
D='mhdeb/usr/share/makehuman/data/clothes/'
for n in (2,4):
    p=f'{D}male_casualsuit0{n}/male_casualsuit0{n}_diffuse.png';im=cv2.imdecode(np.fromfile(p+'.org',np.uint8),cv2.IMREAD_UNCHANGED);k=2048/700
    a=im[...,:3].astype(np.float32);S=lambda v:int(v*k);cx=S(392 if n==2 else 390);cy=S(118 if n==2 else 116);r=S(46)
    src=a[S(172):S(172)+2*r,cx-r:cx+r].copy();m=np.zeros((2*r,2*r,1),np.float32);cv2.circle(m,(r,r),S(42),1,-1);m=cv2.GaussianBlur(m,(0,0),5)[...,None]
    a[cy-r:cy+r,cx-r:cx+r]=a[cy-r:cy+r,cx-r:cx+r]*(1-m)+src*m
    g=a.mean(2,keepdims=True);yy=np.arange(2048)[:,None,None]/k;xx=np.arange(2048)[None,:,None]/k
    shirt=(yy<286)|((xx>514)&(yy<660)&(yy>424)&(n==2))
    hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV);org=((hsv[...,0]<25)&(hsv[...,1]>120))[...,None]
    base=np.array([196,214,222]) if n==2 else np.array([44,40,120]);st=np.array([40,34,60]) if n==2 else np.array([200,215,225])
    lum=np.clip(g/92,.55,1.35);c=base*lum;stripe=((yy>118)&(yy<132))|((yy>140)&(yy<147));c=np.where(stripe&(xx<500),st*lum,c);c=np.where(org,st*1.0,c)
    im[...,:3]=np.clip(np.where(shirt,c,a),0,255).astype(np.uint8);cv2.imencode('.png',im)[1].tofile(p)
