from ting import *
def side(f):
    s=ny();c=s.getCanvas();f(c);return np.clip(blaek(arr(s),.4),0,255).astype(np.uint8)
def a(c):
    flaske(c,170,760,1.,[('JESU',-222,64),('BLOD',-160,64)],.0);flaske(c,390,760,.8,[('ONSDAG',-196,44)],.6);glas(c,600,760,1.2,.5);glas(c,800,760,.9,.6,rot=18);prop(c,960,640,1.1,20);praest(c,300,1500,1.,.0,0,.1);praest(c,790,1500,1.,1.,1,.4);rose(c,130,1650,.9,-20);rose(c,540,1640,1.1,15);pille(c,830,1750,1.1,-12)
def b(c):
    mand(c,330,520,.42);mand(c,800,520,.42,hrot=62,mund=1.);mand(c,330,1420,.42,haar=True,sp=False);mand(c,800,1420,.42,hrot=62,mund=1,niv=.82,t=.3);glorie(c,300,1200,130,0)
def d(c):
    flamme(c,160,500,360,190,.3,1);flamme(c,380,500,300,150,.5,2);splash(c,700,420,.35,14);boble(c,820,190,420,200,600,330,3);skr(c,'HOC EST CORPUS',820,205,54,B);lys(c,150,1150,.6,.3);lys(c,300,1150,.5,.7);lampe(c,540,800,.8,1);gardin(c,720,1040,480,1100,.3,2);haand(c,330,1500,1.1,ting=lambda c:glas(c,0,120,1.1,.5));saet(c,'plante',800,1750,.75);braedder(c,1650,1900,540,1200)
cv2.imwrite(KS+'/st/ting.jpg',cv2.resize(np.hstack([side(f) for f in(a,b,d)]),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA),[1,90])
