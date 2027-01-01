# maaler hele filmen: antal billeder, glimt pr. sekund (graensen er 3), loop, og springet i lyden. glimt.py film.mp4
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]); m=[]
while c.grab(): I=cv2.resize(c.retrieve()[1],(54,96),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m.append(((I**2.2)@np.float32((.0722,.7152,.2126))))
m=np.array(m); print('billeder',len(m))
def glimt(x):
    n=[]; ret=0; lo=hi=x[0]
    for i,v in enumerate(x):
        lo,hi=min(lo,v),max(hi,v)
        if ret>=0 and v<hi-.10 and v<.8: n.append(i); ret=-1; lo=hi=v
        elif ret<=0 and v>lo+.10 and lo<.8: n.append(i); ret=1; lo=hi=v
    return n
F=np.zeros((32,18,len(m)),int)
for y in range(32):
    for x in range(18): F[y,x,glimt(m[:,y*3+1,x*3+1])]=1
b=[(F[:,:,i:i+30].sum(2)>=7).mean() for i in range(len(m)-30)]
print('stoerste andel af billedet med mere end 3 glimt paa et sekund: %.3f ved %.2f s (graensen er .25)'%(max(b),np.argmax(b)/30))
print('loop: forskel sidste->foerste %.4f, typisk %.4f, stoerste uden for skift ~%.4f'%(np.abs(m[-1]-m[0]).mean(),np.median(np.abs(np.diff(m,axis=0)).mean((1,2))),np.percentile(np.abs(np.diff(m,axis=0)).mean((1,2)),90)))
