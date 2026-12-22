import json,numpy as np
from PIL import Image
from comp import proj
w,h=Image.open('tex/s_langt.png').size;W=2.35*w/h;o={}
for f in range(462,486):
    t=f/30;q,z,_=proj(np.array([[-W/2,14,8.05],[W/2,14,8.05]]),t);o[f]=[float(q.mean(0)[0]),float(q.mean(0)[1]),float(np.linalg.norm(q[1]-q[0])*(1-120/w))]
json.dump(o,open('titel.json','w'));print(o[470],o[480])
