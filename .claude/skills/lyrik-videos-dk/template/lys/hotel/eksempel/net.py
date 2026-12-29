import sys; sys.path[:0]=['hotel/eksempel']; from portraet import net
import cv2,numpy as np
S='/tmp/claude-0/s/151904670543/scratchpad/'; k=S+'kundo/knh8b-SxulA-'; f=S+'fri/k_knh8b-SxulA-'
hue=[(640,0),(634,110),(640,215),(690,145),(800,130),(960,150),(1080,175),(1200,230),(1256,262),(1250,130),(1220,0)]
A=net(k+'maxres3.jpg',f+'maxres3.png',600,-400,680,gamma=.72,hvid=90,sort=.5,fyld=hue,skarp=1.)
B=net(k+'maxresdefault.jpg',None,430,-245,460,gamma=.95,hvid=99.7,skarp=1.)
C=net(k+'maxres1.jpg',None,430,-255,480,gamma=.95,hvid=99.7,skarp=1.)
for Q,r0 in((A,37),(B,34),(C,34)): Q[:r0+6]*=np.clip((np.arange(r0+6)-r0)/6,0,1)[:,None]
np.savez(S+'net.npz',smil=A,haender=B,vink=C)
def v(Q): q=np.repeat(np.repeat(np.clip(Q,0,1)**(1/2.2)*255,9,0),9,1).astype(np.uint8); q[::9]=0; q[:,::9]=0; q[1::9]=0; q[:,1::9]=0; return q
cv2.imwrite(S+'kilde/net.jpg',np.hstack([v(q) for q in (A,B,C)]))
