"""python3 proeve.py ud.jpg t1 t2 ... : faerdige billeder i halv stoerrelse"""
import sys,time
from film import billede
import cv2,numpy as np
ts=[float(x) for x in sys.argv[2:]];t0=time.time();O=[cv2.resize(np.clip(billede(t),0,255).astype(np.uint8),(432,768),interpolation=cv2.INTER_AREA) for t in ts];k=min(5,len(O))
for o,t in zip(O,ts): cv2.putText(o,'%.2f'%t,(8,760),0,.6,(90,220,255),2)
O+=[O[0]*0]*(-len(O)%k);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[i:i+k]) for i in range(0,len(O),k)]),[1,88]);print('%.2f s pr. billede'%((time.time()-t0)/len(ts)))
