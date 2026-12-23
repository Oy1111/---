"""nabobilleder ved hvert klip: python3 klip.py ud.png fra til"""
import sys
from samlet import *
a,b=int(sys.argv[2]),int(sys.argv[3]);
for q,f in SCENER[a:b]:
    i0=int(math.ceil(q*FPS-.5));r=[]
    for i in range(i0-3,i0+4):
        d=cv2.resize(u8(billede(i%N)),(180,320),interpolation=cv2.INTER_AREA).copy();cv2.putText(d,('%.2f %s'%((i%N)/FPS,f.__name__)) if i==i0 else '%.2f'%((i%N)/FPS),(4,12),0,.36,(255,255,0) if i!=i0 else (0,255,255),1);r.append(d)
    cv2.imwrite(sys.argv[1]+'_%02d.png'%SCENER.index((q,f)),np.hstack(r)[:,:,::-1])
