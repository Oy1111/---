import cv2,sys,numpy as np
# flimmer i en film eller en enkelt del: flimmer.py film.mp4 [delens foerste billede]. Skriver alle steder over .12 (graensen er .25), samme maal som ../dashcam/glimt.py
c=cv2.VideoCapture(sys.argv[1]); o=int(sys.argv[2]) if len(sys.argv)>2 else 0; m=[]
while c.grab(): I=cv2.resize(c.retrieve()[1],(54,96),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m.append(((I**2.2)@np.float32((.0722,.7152,.2126))))
m=np.array(m)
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
b=np.array([(F[:,:,i:i+30].sum(2)>=7).mean() for i in range(max(1,len(m)-30))])
i=0
while i<len(b):
    if b[i]>.12: j=i+int(np.argmax(b[i:i+40])); print('%.3f ved %.2f s'%(b[j],(j+o)/30)); i=j+40
    else: i+=1
print('stoerst %.3f'%b.max())
